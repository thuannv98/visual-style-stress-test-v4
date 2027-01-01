import React from "react";
import "@fontsource/gelasio/700.css";
import { AbsoluteFill, Img, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { MapScene, type MapData } from "./MapScene";
import type { StyleTokens } from "./MapScene";

export interface SceneLabel {
  id: string;
  text: string;
  x: number;
  y: number;
  w: number;
  h: number;
  /** Screen point the leader line ends at. */
  to?: [number, number];
  /** Set false when the line ends on a silhouette or outline, where a dot would read as a hole. */
  dot?: boolean;
  /** Type size, for a sign that stands alone. Never below the minimum. */
  size?: number;
  /** A pale sign without a box, for something uncertain. */
  faint?: boolean;
  /** The single label that may be red. */
  focal?: boolean;
  /** Seconds the fade takes at either end. Left out: a 4-frame stamp. */
  fade?: number;
  /** Appear or leave at once, for a cut. */
  hardIn?: boolean;
  hardOut?: boolean;
  /** Seconds. Left out: visible from the start, or until the end. */
  in?: number;
  out?: number;
}

/** One moving or appearing piece of a scene. Times in seconds, distances in pixels. */
export interface SceneLayer {
  svg: string;
  in?: number;
  out?: number;
  fade?: number;
  /** Appear or leave at once, for a cut. */
  hardIn?: boolean;
  hardOut?: boolean;
  /** Drawings shown one after another, 10 a second, from this second. The last one stays. */
  cels?: { order: string[]; start: number };
  /** Pixels drawn beyond the frame on every side, so a moving layer has no bare edge. */
  pad?: number;
  /** Slow rise and fall with the swell. */
  bob?: { dy: number; rot?: number; period: number; phase?: number; rotPhase?: number; origin?: [number, number] };
  /** Constant drift, repeating every `every` pixels. Sideways unless axis is y. */
  drift?: { perSec: number; every: number; axis?: "y"; from?: number };
  /** Travel in a straight line between two offsets, starting and ending at these seconds. */
  slide?: { from: [number, number]; to: [number, number]; start: number; end: number; ease?: boolean };
  /** Travel through keyed offsets: [second, x, y], eased between keys. */
  path?: [number, number, number][];
  /** Uncover the layer from one x to another, as a line being drawn. */
  wipe?: { from: number; to: number; start: number; end: number };
  /** Show only this part of the frame: x, y, width, height. */
  clip?: [number, number, number, number];
}

/** With a list, each camera takes over at its `at` second, as a cut. */
export interface SceneCamera { at?: number; in: number; out: number; from?: number; scale: number; focus: [number, number] }

export interface SceneData {
  id: string;
  /** File stem in frames/, giving <svg>_fill.svg and <svg>_line.svg. */
  svg?: string;
  /** Used instead of svg when parts of the scene move. Back to front. */
  layers?: SceneLayer[];
  duration_sec?: number;
  /** A map shown for part of the scene, under the scene's own labels. `data` is filled in by Root from data/<file>.json. */
  map?: { file: string; in: number; out: number; behind?: boolean; data?: MapData };
  /** Slow push toward a point that stays where it is. Line widths do not grow. */
  camera?: SceneCamera | SceneCamera[];
  labels: SceneLabel[];
}

export interface SceneProps {
  scene: SceneData;
  tokens: StyleTokens;
}

const clamp = (v: number) => Math.max(0, Math.min(1, v));

/** Prints the colour block, shifted, then the line block, then the text. No text lives in the art. */
export const IllustrationScene: React.FC<SceneProps> = ({ scene, tokens }) => {
  const { palette: pal, strokes, woodblock: wb, typography: type } = tokens;
  const step = wb.paper_grain_step;
  const layer: React.CSSProperties = { position: "absolute", left: 0, top: 0, width: "100%", height: "100%", transformOrigin: "0 0" };
  const { fps } = useVideoConfig();
  const sec = useCurrentFrame() / fps;
  // appears like a stamp over 4 frames; leaves the same way
  const shown = (l: { in?: number; out?: number; fade?: number; hardIn?: boolean; hardOut?: boolean }) => {
    const rate = l.fade ? 1 / l.fade : 7.5;
    const on = (t: number, hard?: boolean) => (hard ? Number(t > -1e-6) : clamp(t * rate));
    return Math.min(l.in === undefined ? 1 : on(sec - l.in, l.hardIn), l.out === undefined ? 1 : on(l.out - sec - (l.hardOut ? 1e-5 : 0), l.hardOut));
  };
  const { width: W, height: H } = useVideoConfig();
  const cam = Array.isArray(scene.camera) ? scene.camera.filter((c, i) => i === 0 || (c.at ?? 0) <= sec + 1e-6).slice(-1)[0] : scene.camera;
  const ease = (p: number) => (p < 0.5 ? 4 * p ** 3 : 1 - (2 - 2 * p) ** 3 / 2);
  const zoom = cam ? (cam.from ?? 1) + (cam.scale - (cam.from ?? 1)) * ease(clamp((sec - cam.in) / (cam.out - cam.in))) : 1;
  const [fx, fy] = cam?.focus ?? [0, 0];
  const view = ([x, y]: [number, number]): [number, number] => [fx + (x - fx) * zoom, fy + (y - fy) * zoom];
  // Zoom by drawing the image larger, not by a transform: the browser then keeps every line at its own width.
  const place = (pad = 0): React.CSSProperties => {
    const [left, top] = view([-pad, -pad]);
    return { position: "absolute", left, top, width: (W + 2 * pad) * zoom, height: (H + 2 * pad) * zoom, maxWidth: "none" };
  };
  const move = (l: SceneLayer): string | undefined => {
    const t = Math.floor(sec * 10 + 1e-6) / 10; // drawn in steps, 10 a second, like the figures
    if (l.slide) {
      const { from, to, start, end } = l.slide;
      const k = clamp((t - start) / (end - start));
      const p = l.slide.ease ? ease(k) : k;
      return `translate(${((from[0] + (to[0] - from[0]) * p) * zoom).toFixed(1)}px, ${((from[1] + (to[1] - from[1]) * p) * zoom).toFixed(1)}px)`;
    }
    if (l.path) {
      const k = l.path;
      const i = Math.max(0, k.findIndex((_, j) => j === k.length - 1 || k[j + 1][0] > t));
      const [a, b] = [k[i], k[Math.min(i + 1, k.length - 1)]];
      const p = b[0] > a[0] ? ease(clamp((t - a[0]) / (b[0] - a[0]))) : 0;
      return `translate(${((a[1] + (b[1] - a[1]) * p) * zoom).toFixed(1)}px, ${((a[2] + (b[2] - a[2]) * p) * zoom).toFixed(1)}px)`;
    }
    if (l.bob) {
      const at = (phase: number) => Math.sin((2 * Math.PI * t) / l.bob!.period + phase);
      const phase = l.bob.phase ?? 0;
      const [ox, oy] = view(l.bob.origin ?? [960, 800]);
      const deg = at(l.bob.rotPhase ?? phase) * (l.bob.rot ?? 0);
      const turn = l.bob.rot ? `translate(${ox}px, ${oy}px) rotate(${deg.toFixed(3)}deg) translate(${-ox}px, ${-oy}px)` : "";
      return `translateY(${(at(phase) * l.bob.dy * zoom).toFixed(1)}px) ${turn}`;
    }
    return l.drift ? `translate${l.drift.axis === "y" ? "Y" : "X"}(${((((l.drift.from ?? 0) + t * l.drift.perSec) % l.drift.every) * zoom).toFixed(1)}px)` : undefined;
  };
  const map = scene.map?.data && (
    <Sequence from={Math.round(scene.map.in * fps)} durationInFrames={Math.round((scene.map.out - scene.map.in) * fps)} style={{ opacity: scene.map.behind ? 1 : shown(scene.map) }}>
      <MapScene mapData={scene.map.data} tokens={tokens} />
    </Sequence>
  );
  return (
    <AbsoluteFill style={{ backgroundColor: pal.paper }}>
      {scene.map?.behind && map}
      {(scene.layers ?? [{ svg: scene.svg! }]).map((l) => {
        const opacity = shown(l);
        const cel = l.cels && Math.floor((sec - l.cels.start) * 10 + 1e-6);
        const src = l.cels ? l.cels.order[Math.max(0, Math.min(l.cels.order.length - 1, cel!))] : l.svg;
        // the edge strips below would travel with a moving layer, so only still layers get them
        const still = !l.bob && !l.drift && !l.slide && !l.path && !l.pad;
        const art = place(l.pad);
        const edge = l.wipe && l.wipe.from + (l.wipe.to - l.wipe.from) * clamp((sec - l.wipe.start) / (l.wipe.end - l.wipe.start));
        const [cx, cy, cw, ch] = l.wipe ? [Math.min(l.wipe.from, edge!), 0, Math.abs(edge! - l.wipe.from), H] : l.clip ?? [0, 0, W, H];
        return (
          <div key={l.svg + (l.in ?? "") + (l.out ?? "")} style={{ ...layer, opacity, clipPath: (l.clip || l.wipe) && `inset(${cy}px ${W - cx - cw}px ${H - cy - ch}px ${cx}px)` }}>
          <div style={{ ...layer, transform: move(l) }}>
            {/* The shifted colour block would leave a bare 4 px strip at the left and top edges. */}
            {still &&
              ["inset(0 calc(100% - 8px) 0 0)", "inset(0 0 calc(100% - 8px) 0)"].map((clipPath) => (
                <Img key={clipPath} src={staticFile(`${src}_fill.svg`)} style={{ ...art, clipPath }} />
              ))}
            <Img src={staticFile(`${src}_fill.svg`)} style={{ ...art, transform: `translate(${wb.offset_x}px, ${wb.offset_y}px)` }} />
            <Img src={staticFile(`${src}_line.svg`)} style={art} />
          </div>
          </div>
        );
      })}
      {!scene.map?.behind && map}
      <svg style={layer}>
        <defs>
          <pattern id="grain" width={step} height={step} patternUnits="userSpaceOnUse">
            <circle cx={step / 2} cy={step / 2} r={1} fill={pal.ink_black} fillOpacity={wb.paper_grain_opacity} />
          </pattern>
        </defs>
        <rect width="100%" height="100%" fill="url(#grain)" />
        {scene.labels.map((l) => {
          if (!l.to) return null;
          const [tx, ty] = view(l.to);
          const above = ty > l.y + l.h;
          const below = ty < l.y;
          const x1 = above || below ? Math.min(Math.max(tx, l.x + 20), l.x + l.w - 20) : tx < l.x ? l.x : l.x + l.w;
          const y1 = above ? l.y + l.h : below ? l.y : l.y + l.h / 2;
          return (
            <g key={l.id} opacity={shown(l)} stroke={pal.ink_black} strokeWidth={strokes.detail} strokeLinecap="round">
              <line x1={x1} y1={y1} x2={tx} y2={ty} />
              {l.dot !== false && <circle cx={tx} cy={ty} r={6} fill={pal.paper} />}
            </g>
          );
        })}
      </svg>
      {scene.labels.map((l) => (
        <div
          key={l.id}
          style={{
            opacity: shown(l) * (l.faint ? 0.45 : 1),
            position: "absolute",
            left: l.x,
            top: l.y,
            minWidth: l.w,
            height: l.h,
            boxSizing: "border-box",
            display: "inline-flex",
            alignItems: "center",
            justifyContent: "center",
            padding: "0 14px",
            backgroundColor: l.faint ? undefined : pal.paper,
            border: l.faint ? undefined : `${strokes.detail}px solid ${pal.ink_black}`,
            fontFamily: type.label_family,
            fontWeight: "bold",
            fontSize: Math.max(l.size ?? 0, type.sub_label_size),
            color: l.focal ? pal.vermilion : pal.ink_black,
            whiteSpace: "pre",
            lineHeight: 1.1,
            textAlign: "center",
          }}
        >
          {l.text.replace(/ʻ/g, "\u200Aʻ\u200A")}
        </div>
      ))}
    </AbsoluteFill>
  );
};
