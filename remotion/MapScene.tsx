import React from "react";
import "@fontsource/gelasio/700.css";
import {
  AbsoluteFill,
  Easing,
  interpolate,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

export interface ProjectionConfig {
  type?: string;
  central_meridian?: number;
  lon_min: number;
  lon_max: number;
  lat_min: number;
  lat_max: number;
  canvas_width: number;
  canvas_height: number;
  /** Gap above and below the map frame, when the map is a strip. Left out: the frame margin. */
  frame_top?: number;
  frame_bottom?: number;
}

export interface CameraConfig {
  pan_start_sec?: number;
  pan_end_sec?: number;
  /** Where the pan begins. Canvas pixels; 0 is the left edge, negative is further right. */
  pan_from_x?: number;
  pan_target_x?: number;
  zoom_out_start_sec?: number;
  zoom_out_end_sec?: number;
  zoom_out_scale?: number;
  zoom_out_translate_x?: number;
  zoom_out_translate_y?: number;
  duration_sec?: number;
}

export interface LandmassItem {
  id: string;
  name?: string;
  size?: "large" | "small";
  coords: [number, number][];
}

export interface MilestoneItem {
  id: string;
  label: string;
  lon: number;
  lat: number;
  trigger_sec?: number;
  sub_label?: boolean;
  /** Canvas pixels, used while the camera is at scale 1. */
  label_box?: LabelBox;
  /** Draw a line from the label to the milestone. */
  leader?: boolean;
  /** Turn the island clay red: the focal point. */
  lit?: boolean;
  /** Set false for a label that marks no single place. */
  ring?: boolean;
}

/** A bar that measures the longitude between two places. */
export interface SpanConfig {
  from_lon: number;
  to_lon: number;
  lat: number;
  start_sec: number;
  end_sec: number;
  out_sec?: number;
}

export interface LabelBox {
  x: number;
  y: number;
  w: number;
  h: number;
}

/** What to show once the pull-back has stopped. Screen pixels. */
export interface OverviewConfig {
  title?: { x: number; y: number };
  labels: Record<string, LabelBox>;
}

export interface RouteItem {
  id: string;
  is_dashed?: boolean;
  start_sec?: number;
  end_sec?: number;
  /** A small canoe that travels at the head of the line. */
  marker?: "canoe";
  /** The canoe is there from this second, waiting. Left out: from start_sec. */
  marker_sec?: number;
  /** Black instead of red, for lines that are not the focal point. */
  quiet?: boolean;
  /** The line fades back from this second. */
  dim_sec?: number;
  /** The line fades away completely, ending at this second. */
  out_sec?: number;
  waypoints: [number, number][];
}

export interface MapData {
  id: string;
  title: string;
  projection: ProjectionConfig;
  camera?: CameraConfig;
  isDashed?: boolean;
  landmasses: LandmassItem[];
  milestones: MilestoneItem[];
  routes: RouteItem[];
  overview?: OverviewConfig;
  span?: SpanConfig;
}

export interface StyleTokens {
  palette: {
    paper: string;
    ink_black: string;
    vermilion: string;
    ochre: string;
    indigo: string;
    shell_white: string;
  };
  strokes: { primary: number; detail: number };
  woodblock: {
    offset_x: number;
    offset_y: number;
    paper_grain_opacity: number;
    paper_grain_step: number;
  };
  sea_pattern: { tile_size: number; stroke_width: number; color_key: string };
  layout: { frame_margin: number; label_safe_padding: number };
  canvas: { viewportWidth: number; viewportHeight: number; frameMargin: number };
  typography: {
    heading_family: string;
    label_family: string;
    title_size: number;
    label_size: number;
    sub_label_size: number;
  };
  motion: {
    fps: number;
    easing: [number, number, number, number];
    ink_stamp_frames: number;
    ink_stamp_start_scale: number;
    dash_pattern: string;
  };
}

export interface MapSceneProps {
  mapData: MapData;
  tokens: StyleTokens;
}

function projectCoord(
  lon: number,
  lat: number,
  proj: ProjectionConfig,
  margin: number
): [number, number] {
  const normLon = lon < 0 && proj.lon_max > 180 ? lon + 360 : lon;
  const usableW = proj.canvas_width - margin * 2;
  const top = proj.frame_top ?? margin;
  const usableH = proj.canvas_height - top - (proj.frame_bottom ?? margin);
  const x = margin + ((normLon - proj.lon_min) / (proj.lon_max - proj.lon_min)) * usableW;
  const y = top + ((proj.lat_max - lat) / (proj.lat_max - proj.lat_min)) * usableH;
  return [Number(x.toFixed(1)), Number(y.toFixed(1))];
}

function buildPolygonPath(coords: [number, number][], proj: ProjectionConfig, margin: number): string {
  if (!coords.length) return "";
  const pts = coords.map(([lon, lat]) => projectCoord(lon, lat, proj, margin));
  return `M ${pts.map(([x, y]) => `${x},${y}`).join(" L ")} Z`;
}

function buildPolylinePath(waypoints: [number, number][], proj: ProjectionConfig, margin: number): string {
  if (!waypoints.length) return "";
  const pts = waypoints.map(([lon, lat]) => projectCoord(lon, lat, proj, margin));
  return `M ${pts.map(([x, y]) => `${x},${y}`).join(" L ")}`;
}

/** The point a share t (0 to 1) of the way along a line, by length. */
function pointAlong(pts: [number, number][], t: number): [number, number] {
  const seg = pts.slice(1).map((p, i) => Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1]));
  let left = seg.reduce((a, b) => a + b, 0) * t;
  for (let i = 0; i < seg.length; i++) {
    if (left <= seg[i]) {
      const k = seg[i] ? left / seg[i] : 0;
      return [pts[i][0] + (pts[i + 1][0] - pts[i][0]) * k, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * k];
    }
    left -= seg[i];
  }
  return pts[pts.length - 1];
}

function isDot(lm: LandmassItem): boolean {
  const lats = lm.coords.map((c) => c[1]);
  return Math.max(...lats) - Math.min(...lats) < 1.5;
}

function nearestLand(lands: LandmassItem[], lon: number, lat: number): LandmassItem {
  const wrap = (v: number) => (v < 0 ? v + 360 : v);
  const far = (lm: LandmassItem) =>
    lm.coords.reduce((s, [x, y]) => s + Math.hypot(wrap(x) - wrap(lon), y - lat), 0) / lm.coords.length;
  return lands.reduce((a, b) => (far(b) < far(a) ? b : a));
}

export const MapScene: React.FC<MapSceneProps> = ({ mapData, tokens }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const pal = tokens.palette;
  const primaryStroke = tokens.strokes.primary;
  const detailStroke = tokens.strokes.detail;
  const viewportW = tokens.canvas.viewportWidth;
  const viewportH = tokens.canvas.viewportHeight;
  const margin = tokens.layout.frame_margin;

  const [b1, b2, b3, b4] = tokens.motion.easing;
  const easingFn = Easing.bezier(b1, b2, b3, b4);

  const proj = mapData.projection;
  const canvasW = proj.canvas_width;
  const canvasH = proj.canvas_height;
  const frameTop = proj.frame_top ?? margin;
  const frameH = canvasH - frameTop - (proj.frame_bottom ?? margin);
  const cam = mapData.camera ?? {};

  const panStartFrame = (cam.pan_start_sec ?? 3.4) * fps;
  const panEndFrame = (cam.pan_end_sec ?? 5.2) * fps;
  const panTargetX = cam.pan_target_x ?? 0;
  const panFromX = cam.pan_from_x ?? 0;

  const zoomStartFrame = (cam.zoom_out_start_sec ?? 0) * fps;
  const zoomEndFrame = (cam.zoom_out_end_sec ?? 0) * fps;
  const zoomTargetScale = cam.zoom_out_scale ?? 1.0;
  const hasZoomOut = zoomEndFrame > zoomStartFrame && zoomTargetScale !== 1.0;

  const zoomScale = hasZoomOut
    ? interpolate(frame, [zoomStartFrame, zoomEndFrame], [1.0, zoomTargetScale], {
        extrapolateLeft: "clamp",
        extrapolateRight: "clamp",
        easing: easingFn,
      })
    : 1.0;

  const zoomMix = hasZoomOut
    ? interpolate(frame, [zoomStartFrame, zoomEndFrame], [0, 1], {
        extrapolateLeft: "clamp",
        extrapolateRight: "clamp",
        easing: easingFn,
      })
    : 0;

  const panX =
    panEndFrame > panStartFrame
      ? interpolate(frame, [panStartFrame, panEndFrame], [panFromX, panTargetX], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
          easing: easingFn,
        })
      : panTargetX;

  const fitTranslateX = cam.zoom_out_translate_x ?? (viewportW - canvasW * zoomScale) / 2;
  const fitTranslateY = cam.zoom_out_translate_y ?? (viewportH - canvasH * zoomScale) / 2;

  const translateX = panX * (1 - zoomMix) + fitTranslateX * zoomMix;
  const translateY = fitTranslateY * zoomMix;

  const compPrimaryStroke = Number((primaryStroke / zoomScale).toFixed(2));
  const compDetailStroke = Number((detailStroke / zoomScale).toFixed(2));
  const compHatchStroke = Number((tokens.sea_pattern.stroke_width / zoomScale).toFixed(2));
  // Hatch, grain and dashes keep their screen size, like the strokes, so nothing gets denser on pull-back.
  // Drawn as whole lines: a repeating tile left a small break in every line.
  const hatchTile = tokens.sea_pattern.tile_size / zoomScale;
  const [hx1, hy1, hx2, hy2] = [margin, frameTop, canvasW - margin, frameTop + frameH];
  let hatchPath = "";
  for (let c = Math.ceil((hx1 + hy1) / hatchTile) * hatchTile; c < hx2 + hy2; c += hatchTile) {
    const xa = Math.max(hx1, c - hy2);
    const xb = Math.min(hx2, c - hy1);
    if (xb > xa) hatchPath += `M${xa.toFixed(1)} ${(c - xa).toFixed(1)}L${xb.toFixed(1)} ${(c - xb).toFixed(1)}`;
  }
  const grainStep = tokens.woodblock.paper_grain_step / zoomScale;
  const dashPattern = tokens.motion.dash_pattern
    .split(",")
    .map((v) => Number(v) / zoomScale)
    .join(",");

  const inkStampStyle = (triggerSec: number): React.CSSProperties => {
    const startF = Math.round(triggerSec * fps);
    const opacity = interpolate(frame, [startF, startF + 4], [0, 1], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
    const scale = interpolate(
      frame,
      [startF, startF + tokens.motion.ink_stamp_frames],
      [tokens.motion.ink_stamp_start_scale, 1.0],
      { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: easingFn }
    );
    return { opacity, transform: `scale(${scale})` };
  };

  // Three label states, so no label is ever caught mid-zoom at an unreadable size:
  // camera (scale 1) -> nothing while pulling back -> overview (screen-space boxes).
  const state = !hasZoomOut || frame < zoomStartFrame ? "camera" : frame < zoomEndFrame ? "moving" : "overview";
  const overviewSec = zoomEndFrame / fps;
  const labels = mapData.milestones.flatMap((ms) => {
    const box = state === "camera" ? ms.label_box : state === "overview" ? mapData.overview?.labels[ms.id] : undefined;
    if (!box) return [];
    const [cx, cy] = projectCoord(ms.lon, ms.lat, proj, margin);
    return [
      {
        ms,
        x: state === "camera" ? box.x + panX : box.x,
        y: box.y,
        w: box.w,
        h: box.h,
        px: translateX + cx * zoomScale,
        py: translateY + cy * zoomScale,
        leader: ms.leader ?? (state === "overview" && ms.ring !== false),
        stampSec: state === "camera" ? ms.trigger_sec ?? 0 : Math.max(overviewSec, zoomTargetScale > 1 ? ms.trigger_sec ?? 0 : 0),
      },
    ];
  });

  // The title leaves before the camera moves and returns in the empty strip above the overview.
  const moves = panEndFrame > panStartFrame && panTargetX !== panFromX;
  const titleOut = moves
    ? interpolate(frame, [panStartFrame - 8, panStartFrame], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })
    : 1;
  const titlePos = state === "overview" ? mapData.overview?.title ?? { x: 96, y: 24 } : { x: 96, y: 96 };
  const titleStyle: React.CSSProperties =
    state === "overview" ? inkStampStyle(overviewSec) : { ...inkStampStyle(0.1), ...(titleOut < 1 ? { opacity: titleOut } : {}) };

  const span = mapData.span;
  const spanBox = span && {
    x1: projectCoord(span.from_lon, span.lat, proj, margin)[0],
    x2: projectCoord(span.to_lon, span.lat, proj, margin)[0],
    y: projectCoord(span.from_lon, span.lat, proj, margin)[1],
    t: interpolate(frame, [span.start_sec * fps, span.end_sec * fps], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: easingFn }),
    opacity: span.out_sec === undefined ? 1 : interpolate(frame, [span.out_sec * fps, span.out_sec * fps + 15], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
  };

  return (
    <AbsoluteFill style={{ backgroundColor: pal.paper, overflow: "hidden" }}>
      <div
        style={{
          width: canvasW,
          height: canvasH,
          position: "relative",
          transformOrigin: "top left",
          transform: `translate3d(${translateX}px, ${translateY}px, 0) scale(${zoomScale})`,
        }}
      >
        <svg xmlns="http://www.w3.org/2000/svg" viewBox={`0 0 ${canvasW} ${canvasH}`} width={canvasW} height={canvasH}>
          <defs>
            <pattern
              id={`paper_grain_${mapData.id}`}
              width={grainStep}
              height={grainStep}
              patternUnits="userSpaceOnUse"
            >
              <circle
                cx={grainStep / 2}
                cy={grainStep / 2}
                r={1 / zoomScale}
                fill={pal.ink_black}
                fillOpacity={tokens.woodblock.paper_grain_opacity}
              />
            </pattern>
            <mask id={`route_mask_${mapData.id}`}>
              <rect x={0} y={0} width={canvasW} height={canvasH} fill="black" />
              <g fill="none" stroke="white" strokeWidth={compPrimaryStroke * 2.5} strokeLinecap="round" strokeLinejoin="round">
                {mapData.routes.map((rt) => {
                  const sSec = rt.start_sec ?? 0;
                  const eSec = rt.end_sec ?? sSec + 1;
                  const dashOffset = interpolate(frame, [sSec * fps, eSec * fps], [1, 0], {
                    extrapolateLeft: "clamp",
                    extrapolateRight: "clamp",
                    easing: easingFn,
                  });
                  return (
                    <path
                      key={`mask_${rt.id}`}
                      d={buildPolylinePath(rt.waypoints, proj, margin)}
                      pathLength={1}
                      strokeDasharray={1}
                      strokeDashoffset={dashOffset}
                    />
                  );
                })}
              </g>
            </mask>
          </defs>

          <rect x={0} y={0} width={canvasW} height={canvasH} fill={pal.paper} />
          <rect
            x={margin}
            y={frameTop}
            width={canvasW - margin * 2}
            height={frameH}
            fill="none"
            stroke={pal.ink_black}
            strokeWidth={compPrimaryStroke}
          />
          <path data-hatch={hatchTile * zoomScale} d={hatchPath} fill="none" stroke={pal[tokens.sea_pattern.color_key as "indigo"]} strokeWidth={compHatchStroke} />

          <g transform={`translate(${tokens.woodblock.offset_x / zoomScale}, ${tokens.woodblock.offset_y / zoomScale})`} fill={pal.shell_white}>
            {mapData.landmasses.map((lm) => (
              <path key={`fill_${lm.id}`} d={buildPolygonPath(lm.coords, proj, margin)} />
            ))}
            {mapData.milestones
              .filter((ms) => ms.lit)
              .map((ms) => {
                const lm = nearestLand(mapData.landmasses, ms.lon, ms.lat);
                return (
                  <path
                    key={`lit_${ms.id}`}
                    d={buildPolygonPath(lm.coords, proj, margin)}
                    fill={pal.vermilion}
                    style={{ opacity: inkStampStyle(ms.trigger_sec ?? 0).opacity }}
                  />
                );
              })}
          </g>

          <g fill="none" stroke={pal.ink_black} strokeLinecap="round" strokeLinejoin="round">
            {mapData.landmasses.map((lm) => (
              <path
                key={`stroke_${lm.id}`}
                id={`land_${lm.id}`}
                d={buildPolygonPath(lm.coords, proj, margin)}
                strokeWidth={lm.size === "small" ? compDetailStroke : compPrimaryStroke}
              />
            ))}
          </g>

          <g mask={`url(#route_mask_${mapData.id})`} fill="none" stroke={pal.vermilion} strokeWidth={compPrimaryStroke} strokeLinecap="round" strokeLinejoin="round">
            {mapData.routes.map((rt) => (
              <path
                key={rt.id}
                id={rt.id}
                d={buildPolylinePath(rt.waypoints, proj, margin)}
                stroke={rt.quiet ? pal.ink_black : undefined}
                opacity={rt.out_sec !== undefined ? interpolate(frame, [(rt.out_sec - 1.4) * fps, rt.out_sec * fps], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) : rt.dim_sec === undefined ? 1 : interpolate(frame, [rt.dim_sec * fps, rt.dim_sec * fps + 12], [1, 0.3], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })}
                strokeDasharray={rt.is_dashed ?? mapData.isDashed ? dashPattern : undefined}
              />
            ))}
          </g>

          {spanBox && spanBox.t > 0 && (
            <g style={{ opacity: spanBox.opacity }} stroke={pal.ink_black} strokeWidth={detailStroke} strokeLinecap="round">
              <rect x={spanBox.x1} y={spanBox.y - 16} width={(spanBox.x2 - spanBox.x1) * spanBox.t} height={32} fill={pal.ochre} />
              <line x1={spanBox.x1} y1={spanBox.y - 40} x2={spanBox.x1} y2={spanBox.y + 28} strokeWidth={primaryStroke} />
              {spanBox.t === 1 && <line x1={spanBox.x2} y1={spanBox.y - 40} x2={spanBox.x2} y2={spanBox.y + 28} strokeWidth={primaryStroke} />}
            </g>
          )}

          {mapData.milestones.map((ms) => {
            const [cx, cy] = projectCoord(ms.lon, ms.lat, proj, margin);
            // a lit island that is big enough to see needs no ring; on red it would read as a hole
            if (ms.ring === false || (ms.lit && nearestLand(mapData.landmasses, ms.lon, ms.lat).coords.length > 8 && !isDot(nearestLand(mapData.landmasses, ms.lon, ms.lat)))) return null;
            return (
              <g key={`ms_${ms.id}`} style={{ opacity: inkStampStyle(ms.trigger_sec ?? 0).opacity }}>
                <circle cx={cx} cy={cy} r={(ms.lit ? 13 : 8) / zoomScale} fill={ms.lit ? pal.vermilion : pal.paper} stroke={pal.ink_black} strokeWidth={compDetailStroke} />
              </g>
            );
          })}

          {mapData.routes
            .filter((rt) => rt.marker)
            .map((rt) => {
              const start = rt.start_sec ?? 0;
              const t = interpolate(frame, [start * fps, (rt.end_sec ?? start + 1) * fps], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: easingFn });
              const [cx, cy] = pointAlong(rt.waypoints.map(([lon, lat]) => projectCoord(lon, lat, proj, margin)), t);
              return (
                <g key={`marker_${rt.id}`} transform={`translate(${cx} ${cy}) scale(${1 / zoomScale})`} style={{ opacity: inkStampStyle(rt.marker_sec ?? start).opacity }} stroke={pal.ink_black} strokeWidth={detailStroke} strokeLinejoin="round" strokeLinecap="round">
                  <path d="M4 -8 L10 -82 Q-34 -62 -40 -92 Q-34 -34 4 -8 Z" fill={pal.ochre} />
                  <path d="M-46 -16 Q-30 -6 0 -6 Q30 -6 46 -16 Q34 12 0 12 Q-34 12 -46 -16 Z" fill={pal.shell_white} />
                </g>
              );
            })}

          <rect x={margin} y={frameTop} width={canvasW - margin * 2} height={frameH} fill={`url(#paper_grain_${mapData.id})`} pointerEvents="none" />
        </svg>
      </div>

      <svg width={viewportW} height={viewportH} style={{ position: "absolute", inset: 0 }}>
        {labels
          .filter((l) => l.leader)
          .map((l) => {
            // from the nearest point of the box to just short of the milestone ring
            const sx = Math.min(Math.max(l.px, l.x + 24), l.x + l.w - 24);
            const sy = l.py < l.y ? l.y : l.py > l.y + l.h ? l.y + l.h : l.y + l.h / 2;
            const ex = l.py >= l.y && l.py <= l.y + l.h ? (l.px < l.x ? l.x : l.x + l.w) : sx;
            const d = Math.hypot(l.px - ex, l.py - sy) || 1;
            return (
              <line
                key={`leader_${l.ms.id}`}
                x1={ex}
                y1={sy}
                x2={l.px - ((l.px - ex) / d) * 10}
                y2={l.py - ((l.py - sy) / d) * 10}
                stroke={pal.ink_black}
                strokeWidth={detailStroke}
                strokeLinecap="round"
                style={{ opacity: inkStampStyle(l.stampSec).opacity }}
              />
            );
          })}
      </svg>

      {labels.map((l) => (
        <div
          key={`lbl_${l.ms.id}`}
          style={{
            position: "absolute",
            left: l.x,
            top: l.y,
            minWidth: l.w,
            height: l.h,
            backgroundColor: pal.paper,
            border: `${detailStroke}px solid ${pal.ink_black}`,
            display: "inline-flex",
            alignItems: "center",
            justifyContent: "center",
            paddingLeft: 14,
            paddingRight: 14,
            boxSizing: "border-box",
            fontFamily: tokens.typography.label_family,
            fontSize: l.ms.sub_label ? tokens.typography.sub_label_size : tokens.typography.label_size,
            fontWeight: "bold",
            color: pal.ink_black,
            whiteSpace: "pre",
            lineHeight: 1.1,
            textAlign: "center",
            ...inkStampStyle(l.stampSec),
          }}
        >
          {l.ms.label}
        </div>
      ))}

      {mapData.title && state !== "moving" && (
      <div
        style={{
          position: "absolute",
          left: titlePos.x,
          top: titlePos.y,
          backgroundColor: pal.paper,
          border: `${primaryStroke}px solid ${pal.ink_black}`,
          padding: "10px 22px",
          fontFamily: tokens.typography.heading_family,
          fontSize: tokens.typography.title_size,
          fontWeight: "bold",
          color: pal.ink_black,
          whiteSpace: "nowrap",
          ...titleStyle,
        }}
      >
        {mapData.title}
      </div>
      )}
    </AbsoluteFill>
  );
};
