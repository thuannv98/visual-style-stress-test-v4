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
  /** The single label that may be red. */
  focal?: boolean;
  /** Seconds. Left out: visible from the start, or until the end. */
  in?: number;
  out?: number;
}

/** One moving or appearing piece of a scene. Times in seconds, distances in pixels. */
export interface SceneLayer {
  svg: string;
  in?: number;
  out?: number;
  /** Pixels drawn beyond the frame on every side, so a moving layer has no bare edge. */
  pad?: number;
  /** Slow rise and fall with the swell. */
  bob?: { dy: number; rot?: number; period: number; phase?: number; origin?: [number, number] };
  /** Constant drift, repeating every `every` pixels. */
  drift?: { perSec: number; every: number };
}

export interface SceneData {
  id: string;
  /** File stem in frames/, giving <svg>_fill.svg and <svg>_line.svg. */
  svg?: string;
  /** Used instead of svg when parts of the scene move. Back to front. */
  layers?: SceneLayer[];
  duration_sec?: number;
  /** A map shown for part of the scene, under the scene's own labels. `data` is filled in by Root from data/<file>.json. */
  map?: { file: string; in: number; out: number; data?: MapData };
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
  const shown = (l: { in?: number; out?: number }) =>
    Math.min(l.in === undefined ? 1 : clamp((sec - l.in) * 7.5), l.out === undefined ? 1 : clamp((l.out - sec) * 7.5));
  const move = (l: SceneLayer): string | undefined => {
    const t = Math.floor(sec * 10) / 10; // drawn in steps, 10 a second, like the figures
    if (l.bob) {
      const a = Math.sin((2 * Math.PI * t) / l.bob.period + (l.bob.phase ?? 0));
      const [ox, oy] = l.bob.origin ?? [960, 800];
      const turn = l.bob.rot ? `translate(${ox}px, ${oy}px) rotate(${(a * l.bob.rot).toFixed(3)}deg) translate(${-ox}px, ${-oy}px)` : "";
      return `translateY(${(a * l.bob.dy).toFixed(1)}px) ${turn}`;
    }
    return l.drift ? `translateX(${((t * l.drift.perSec) % l.drift.every).toFixed(1)}px)` : undefined;
  };
  return (
    <AbsoluteFill style={{ backgroundColor: pal.paper }}>
      {(scene.layers ?? [{ svg: scene.svg! }]).map((l) => {
        const opacity = shown(l);
        // the edge strips below would travel with a moving layer, so only still layers get them
        const still = !l.bob && !l.drift;
        const art: React.CSSProperties = l.pad ? { position: "absolute", left: -l.pad, top: -l.pad, maxWidth: "none" } : layer;
        return (
          <div key={l.svg + (l.in ?? "")} style={{ ...layer, opacity, transform: move(l) }}>
            {/* The shifted colour block would leave a bare 4 px strip at the left and top edges. */}
            {still &&
              ["inset(0 calc(100% - 8px) 0 0)", "inset(0 0 calc(100% - 8px) 0)"].map((clipPath) => (
                <Img key={clipPath} src={staticFile(`${l.svg}_fill.svg`)} style={{ ...layer, clipPath }} />
              ))}
            <Img src={staticFile(`${l.svg}_fill.svg`)} style={{ ...art, transform: `translate(${wb.offset_x}px, ${wb.offset_y}px)` }} />
            <Img src={staticFile(`${l.svg}_line.svg`)} style={art} />
          </div>
        );
      })}
      {scene.map?.data && (
        <Sequence from={Math.round(scene.map.in * fps)} durationInFrames={Math.round((scene.map.out - scene.map.in) * fps)} style={{ opacity: shown(scene.map) }}>
          <MapScene mapData={scene.map.data} tokens={tokens} />
        </Sequence>
      )}
      <svg style={layer}>
        <defs>
          <pattern id="grain" width={step} height={step} patternUnits="userSpaceOnUse">
            <circle cx={step / 2} cy={step / 2} r={1} fill={pal.ink_black} fillOpacity={wb.paper_grain_opacity} />
          </pattern>
        </defs>
        <rect width="100%" height="100%" fill="url(#grain)" />
        {scene.labels.map((l) => {
          if (!l.to) return null;
          const [tx, ty] = l.to;
          const above = ty > l.y + l.h;
          const below = ty < l.y;
          const x1 = above || below ? Math.min(Math.max(tx, l.x + 20), l.x + l.w - 20) : tx < l.x ? l.x : l.x + l.w;
          const y1 = above ? l.y + l.h : below ? l.y : l.y + l.h / 2;
          return (
            <g key={l.id} opacity={shown(l)} stroke={pal.ink_black} strokeWidth={strokes.detail} strokeLinecap="round">
              <line x1={x1} y1={y1} x2={tx} y2={ty} />
              <circle cx={tx} cy={ty} r={6} fill={pal.paper} />
            </g>
          );
        })}
      </svg>
      {scene.labels.map((l) => (
        <div
          key={l.id}
          style={{
            opacity: shown(l),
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
            backgroundColor: pal.paper,
            border: `${strokes.detail}px solid ${pal.ink_black}`,
            fontFamily: type.label_family,
            fontWeight: "bold",
            fontSize: type.sub_label_size,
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
