/**
 * Checks what is really on screen, frame by frame, in Chrome.
 *   node scripts/check_motion.mjs [composition] [everyNthFrame]
 * Set BROWSER to use an installed Chrome.
 */
import { bundle } from "@remotion/bundler";
import { renderFrames, selectComposition } from "@remotion/renderer";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const id = process.argv[2] ?? "Frame1";
const every = Number(process.argv[3] ?? 5);
const browserExecutable = process.env.BROWSER || undefined;
const tokens = JSON.parse(fs.readFileSync("config/style-tokens.json", "utf8"));
const MIN_FONT = tokens.typography.min_font_size ?? 36;
const GAP = tokens.layout.label_min_gap ?? 12;
const EDGE = tokens.layout.label_safe_padding ?? 24;
const HOLD = 1.5;

// BUNDLE: an existing `remotion bundle` folder, so parallel runs do not fight over the webpack cache
const serveUrl = process.env.BUNDLE ?? (await bundle({ entryPoint: path.resolve("remotion/index.ts"), publicDir: path.resolve("frames") }));
const inputProps = { probe: true };
const base = await selectComposition({ serveUrl, id, inputProps, browserExecutable });
const composition = { ...base, props: { ...base.props, probe: true } };
const out = fs.mkdtempSync(path.join(os.tmpdir(), "probe-"));
const seen = new Map();
await renderFrames({
  serveUrl, composition, inputProps: composition.props, browserExecutable, outputDir: out, imageFormat: "jpeg",
  everyNthFrame: every, onStart: () => {}, onFrameUpdate: () => {},
  onBrowserLog: (l) => {
    if (l.text.startsWith("PROBE")) {
      const d = JSON.parse(l.text.slice(5));
      seen.set(d.frame, d);
    }
  },
});
fs.rmSync(out, { recursive: true, force: true });

const gap = (a, b) => Math.hypot(Math.max(a[0] - b[2], 0, b[0] - a[2]), Math.max(a[1] - b[3], 0, b[1] - a[3]));
const toBox = (b, [x, y]) => Math.hypot(Math.max(b[0] - x, 0, x - b[2]), Math.max(b[1] - y, 0, y - b[3]));
if (!seen.size) throw new Error(`${id}: không đo được khung hình nào`);
const { width: W, height: H, fps } = composition;
const fails = new Map(); // message key -> frames
const fail = (k, frame, v) => {
  const e = fails.get(k) ?? { frames: [], worst: v };
  e.frames.push(frame);
  if (v !== undefined && (e.worst === undefined || v < e.worst)) e.worst = v;
  fails.set(k, e);
};

const frames = [...seen.values()].sort((a, b) => a.frame - b.frame);
for (const f of frames) {
  for (const l of f.labels) l.text = l.text.replace(/\n/g, " ");
  const visible = f.labels.filter((l) => l.opacity > 0.05);
  const title = f.title && f.title.opacity > 0.05 ? f.title : null;
  const on = visible.filter((l) => l.box[2] > 0 && l.box[0] < W && l.box[3] > 0 && l.box[1] < H);
  on.forEach((l, i) => {
    if (l.font < MIN_FONT - 0.2) fail(`CỠ CHỮ: '${l.text}' dưới ${MIN_FONT} px`, f.frame, l.font);
    if (l.text.split(/\s+/).length > 6) fail(`SỐ TỪ: '${l.text}' quá 6 từ`, f.frame);
    if (title && gap(l.box, title.box) < GAP) fail(`TIÊU ĐỀ: chạm hoặc che '${l.text}'`, f.frame, gap(l.box, title.box));
    for (const m of on.slice(i + 1)) if (gap(l.box, m.box) < GAP) fail(`NHÃN CHẠM NHÃN: '${l.text}' và '${m.text}'`, f.frame, gap(l.box, m.box));
    for (const r of f.routes) {
      const d = Math.min(...r.pts.map((p) => toBox(l.box, p))) - r.stroke / 2;
      if (d < GAP) fail(`NHÃN CHẠM TUYẾN: '${l.text}' và ${r.id}`, f.frame, d);
    }
    for (const c of f.land) if (c.pts.some((p) => toBox(l.box, p) === 0)) fail(`NHÃN ĐÈ BỜ BIỂN: '${l.text}' và ${c.id}`, f.frame);
    if (f.border) {
      const [x1, y1, x2, y2] = f.border;
      const inside = Math.min(l.box[0] - x1, l.box[1] - y1, x2 - l.box[2], y2 - l.box[3]);
      // a label may sit wholly above or below a strip map, but must keep the same distance from its border
      const d = Math.max(inside, y1 - l.box[3], l.box[1] - y2);
      if (d < EDGE) fail(`VIỀN KHUNG: '${l.text}' cách viền dưới ${EDGE} px`, f.frame, d);
    }
  });
}

const tiles = frames.map((f) => f.hatch).filter(Boolean);
const spread = Math.max(...tiles) / Math.min(...tiles);
if (tiles.length && spread > 1.05) fail(`GẠCH BIỂN: khoảng cách trên màn hình đổi ${spread.toFixed(2)} lần khi zoom`, 0);
const last = frames.at(-1);
const settled = frames.filter((f) => f.scale === last.scale);
const zooms = last.scale < frames[0].scale; // a pull-back must hold; a push-in may keep going
const hold = (base.durationInFrames - settled[0].frame) / fps;
if (zooms && hold < HOLD - 0.01) fail(`GIỮ TOÀN CẢNH: ${hold.toFixed(1)} giây, cần ít nhất ${HOLD}`, last.frame);

console.log(`\n=== KIỂM TRA CHUYỂN ĐỘNG: ${id}, ${frames.length} khung hình đo trên Chrome, mỗi ${every} khung ===`);
const groups = ["CỠ CHỮ", "SỐ TỪ", "TIÊU ĐỀ", "NHÃN CHẠM NHÃN", "NHÃN CHẠM TUYẾN", "NHÃN ĐÈ BỜ BIỂN", "VIỀN KHUNG", "GẠCH BIỂN", "GIỮ TOÀN CẢNH"];
for (const g of groups) {
  const hit = [...fails].filter(([k]) => k.startsWith(g + ":"));
  console.log(`  [${hit.length ? "TRƯỢT" : "ĐẠT"}] ${g}`);
  for (const [k, e] of hit) {
    const t = (n) => (n / fps).toFixed(1);
    const w = e.worst === undefined ? "" : `, tệ nhất ${e.worst.toFixed(0)} px`;
    console.log(`      ${k} (${t(e.frames[0])} đến ${t(e.frames.at(-1))} giây${w})`);
  }
}
if (zooms) console.log(`  Giữ toàn cảnh: ${hold.toFixed(1)} giây`);
console.log(fails.size ? "=> TRƯỢT" : "=> ĐẠT");
process.exit(fails.size ? 1 : 0);
