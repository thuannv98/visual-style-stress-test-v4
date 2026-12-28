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
}

export interface CameraConfig {
  pan_start_sec?: number;
  pan_end_sec?: number;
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
  const usableH = proj.canvas_height - margin * 2;
  const x = margin + ((normLon - proj.lon_min) / (proj.lon_max - proj.lon_min)) * usableW;
  const y = margin + ((proj.lat_max - lat) / (proj.lat_max - proj.lat_min)) * usableH;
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
  const cam = mapData.camera ?? {};

  const panStartFrame = (cam.pan_start_sec ?? 3.4) * fps;
  const panEndFrame = (cam.pan_end_sec ?? 5.2) * fps;
  const panTargetX = cam.pan_target_x ?? 0;

  const zoomStartFrame = (cam.zoom_out_start_sec ?? 0) * fps;
  const zoomEndFrame = (cam.zoom_out_end_sec ?? 0) * fps;
  const zoomTargetScale = cam.zoom_out_scale ?? 1.0;
  const hasZoomOut = zoomEndFrame > zoomStartFrame && zoomTargetScale < 1.0;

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
      ? interpolate(frame, [panStartFrame, panEndFrame], [0, panTargetX], {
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
  const hatchTile = tokens.sea_pattern.tile_size / zoomScale;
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
        leader: ms.leader || state === "overview",
        stampSec: state === "camera" ? ms.trigger_sec ?? 0 : overviewSec,
      },
    ];
  });

  // The title leaves before the camera moves and returns in the empty strip above the overview.
  const moves = panEndFrame > panStartFrame && panTargetX !== 0;
  const titleOut = moves
    ? interpolate(frame, [panStartFrame - 8, panStartFrame], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })
    : 1;
  const titlePos = state === "overview" ? mapData.overview?.title ?? { x: 96, y: 24 } : { x: 96, y: 96 };
  const titleStyle: React.CSSProperties =
    state === "overview" ? inkStampStyle(overviewSec) : { ...inkStampStyle(0.1), ...(titleOut < 1 ? { opacity: titleOut } : {}) };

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
              id={`sea_hatch_${mapData.id}`}
              width={hatchTile}
              height={hatchTile}
              patternUnits="userSpaceOnUse"
            >
              <line
                x1={0}
                y1={hatchTile}
                x2={hatchTile}
                y2={0}
                stroke={pal.indigo}
                strokeWidth={compHatchStroke}
              />
            </pattern>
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
            y={margin}
            width={canvasW - margin * 2}
            height={canvasH - margin * 2}
            fill={`url(#sea_hatch_${mapData.id})`}
            stroke={pal.ink_black}
            strokeWidth={compPrimaryStroke}
          />

          <g transform={`translate(${tokens.woodblock.offset_x / zoomScale}, ${tokens.woodblock.offset_y / zoomScale})`} fill={pal.shell_white}>
            {mapData.landmasses.map((lm) => (
              <path key={`fill_${lm.id}`} d={buildPolygonPath(lm.coords, proj, margin)} />
            ))}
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
                strokeDasharray={rt.is_dashed ?? mapData.isDashed ? dashPattern : undefined}
              />
            ))}
          </g>

          {mapData.milestones.map((ms) => {
            const [cx, cy] = projectCoord(ms.lon, ms.lat, proj, margin);
            return (
              <g key={`ms_${ms.id}`} style={{ opacity: inkStampStyle(ms.trigger_sec ?? 0).opacity }}>
                <circle cx={cx} cy={cy} r={8 / zoomScale} fill={pal.paper} stroke={pal.ink_black} strokeWidth={compDetailStroke} />
              </g>
            );
          })}

          <rect x={margin} y={margin} width={canvasW - margin * 2} height={canvasH - margin * 2} fill={`url(#paper_grain_${mapData.id})`} pointerEvents="none" />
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
            whiteSpace: "nowrap",
            ...inkStampStyle(l.stampSec),
          }}
        >
          {l.ms.label}
        </div>
      ))}

      {state !== "moving" && (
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
