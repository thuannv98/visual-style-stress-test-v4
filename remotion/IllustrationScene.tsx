import React from "react";
import "@fontsource/gelasio/700.css";
import { AbsoluteFill, Img, staticFile } from "remotion";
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
}

export interface SceneData {
  id: string;
  /** File stem in frames/, giving <svg>_fill.svg and <svg>_line.svg. */
  svg: string;
  labels: SceneLabel[];
}

export interface SceneProps {
  scene: SceneData;
  tokens: StyleTokens;
}

/** Prints the colour block, shifted, then the line block, then the text. No text lives in the art. */
export const IllustrationScene: React.FC<SceneProps> = ({ scene, tokens }) => {
  const { palette: pal, strokes, woodblock: wb, typography: type } = tokens;
  const step = wb.paper_grain_step;
  const layer: React.CSSProperties = { position: "absolute", left: 0, top: 0, width: "100%", height: "100%" };
  return (
    <AbsoluteFill style={{ backgroundColor: pal.paper }}>
      {/* The shifted colour block would leave a bare 4 px strip at the left and top edges. */}
      {["inset(0 calc(100% - 8px) 0 0)", "inset(0 0 calc(100% - 8px) 0)"].map((clipPath) => (
        <Img key={clipPath} src={staticFile(`${scene.svg}_fill.svg`)} style={{ ...layer, clipPath }} />
      ))}
      <Img src={staticFile(`${scene.svg}_fill.svg`)} style={{ ...layer, transform: `translate(${wb.offset_x}px, ${wb.offset_y}px)` }} />
      <Img src={staticFile(`${scene.svg}_line.svg`)} style={layer} />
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
            <g key={l.id} stroke={pal.ink_black} strokeWidth={strokes.detail} strokeLinecap="round">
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
            whiteSpace: "nowrap",
          }}
        >
          {l.text}
        </div>
      ))}
    </AbsoluteFill>
  );
};
