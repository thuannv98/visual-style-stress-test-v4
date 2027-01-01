/** Contact sheets: node scripts/contact.mjs <every Nth frame> <out folder> <composition>... Needs BUNDLE. */
import { renderFrames, selectComposition } from "@remotion/renderer";
import fs from "node:fs";
const [every, out, ...ids] = process.argv.slice(2);
const browserExecutable = process.env.BROWSER || undefined;
for (const id of ids) {
  const dir = `${out}/${id}`;
  fs.rmSync(dir, { recursive: true, force: true });
  fs.mkdirSync(dir, { recursive: true });
  const composition = await selectComposition({ serveUrl: process.env.BUNDLE, id, browserExecutable });
  await renderFrames({ serveUrl: process.env.BUNDLE, composition, inputProps: composition.props, browserExecutable, outputDir: dir, imageFormat: "jpeg", scale: 0.25, everyNthFrame: Number(every), concurrency: 2, onStart: () => {}, onFrameUpdate: () => {} });
}
