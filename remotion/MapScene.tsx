import React from "react";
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
  label_box?: { x: number; y: number; w: number; h: number };
  leader_to?: [number, number];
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

  const titleTop = interpolate(zoomMix, [0, 1], [96, 24]);
  const titleLeft = interpolate(zoomMix, [0, 1], [96, Math.round((viewportW - 560) / 2)]);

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
              width={tokens.sea_pattern.tile_size}
              height={tokens.sea_pattern.tile_size}
              patternUnits="userSpaceOnUse"
            >
              <line
                x1={0}
                y1={tokens.sea_pattern.tile_size}
                x2={tokens.sea_pattern.tile_size}
                y2={0}
                stroke={pal.indigo}
                strokeWidth={compHatchStroke}
              />
            </pattern>
            <pattern
              id={`paper_grain_${mapData.id}`}
              width={tokens.woodblock.paper_grain_step}
              height={tokens.woodblock.paper_grain_step}
              patternUnits="userSpaceOnUse"
            >
              <circle
                cx={tokens.woodblock.paper_grain_step / 2}
                cy={tokens.woodblock.paper_grain_step / 2}
                r={1}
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

          <g transform={`translate(${tokens.woodblock.offset_x}, ${tokens.woodblock.offset_y})`} fill={pal.shell_white}>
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
                strokeDasharray={rt.is_dashed ?? mapData.isDashed ? tokens.motion.dash_pattern : undefined}
              />
            ))}
          </g>

          {mapData.milestones.map((ms) => {
            const [cx, cy] = projectCoord(ms.lon, ms.lat, proj, margin);
            const stamp = inkStampStyle(ms.trigger_sec ?? 0);
            const isOverview = zoomMix > 0.5;
            const overviewIds = tokens.motion?.overview_labels ?? ["ms_taiwan", "ms_madagascar", "ms_rapanui"];
            const isLabelVisible = !isOverview || overviewIds.includes(ms.id);
            const ovBox = isOverview ? tokens.motion?.overview_label_boxes?.[ms.id] : undefined;
            const lb = ovBox ?? ms.label_box;
            const leaderTarget = ovBox?.leader_to ?? ms.leader_to;
            const leaderLine =
              isLabelVisible && leaderTarget && lb ? (
                <line
                  x1={lb.x + lb.w / 2}
                  y1={leaderTarget[1] < lb.y ? lb.y : lb.y + lb.h}
                  x2={leaderTarget[0]}
                  y2={leaderTarget[1]}
                  stroke={pal.ink_black}
                  strokeWidth={compDetailStroke}
                />
              ) : null;
            return (
              <g key={`ms_${ms.id}`} style={stamp}>
                {leaderLine}
                <circle cx={cx} cy={cy} r={7 / zoomScale} fill={pal.paper} stroke={pal.ink_black} strokeWidth={compDetailStroke} />
              </g>
            );
          })}

          <rect x={margin} y={margin} width={canvasW - margin * 2} height={canvasH - margin * 2} fill={`url(#paper_grain_${mapData.id})`} pointerEvents="none" />
        </svg>

        {mapData.milestones.map((ms) => {
          const isOverview = zoomMix > 0.5;
          const overviewIds = tokens.motion?.overview_labels ?? ["ms_taiwan", "ms_madagascar", "ms_rapanui"];
          if (isOverview && !overviewIds.includes(ms.id)) return null;
          const ovBox = isOverview ? tokens.motion?.overview_label_boxes?.[ms.id] : undefined;
          const lb = ovBox ?? ms.label_box;
          if (!lb) return null;
          const baseSize = ms.sub_label ? tokens.typography.sub_label_size : tokens.typography.label_size;
          const screenFontSize = isOverview ? Math.max(36, baseSize) : baseSize;
          const invScaleStyle: React.CSSProperties = isOverview
            ? { transform: `scale(${(1 / zoomScale).toFixed(3)})`, transformOrigin: "top left" }
            : {};
          return (
            <div
              key={`lbl_${ms.id}`}
              style={{
                position: "absolute",
                left: lb.x,
                top: lb.y,
                minWidth: lb.w,
                height: lb.h,
                backgroundColor: pal.paper,
                border: `${compDetailStroke}px solid ${pal.ink_black}`,
                display: "inline-flex",
                alignItems: "center",
                justifyContent: "center",
                paddingLeft: 14,
                paddingRight: 14,
                boxSizing: "border-box",
                fontFamily: tokens.typography.label_family,
                fontSize: screenFontSize,
                fontWeight: "bold",
                color: pal.ink_black,
                whiteSpace: "nowrap",
                ...inkStampStyle(ms.trigger_sec ?? 0),
                ...invScaleStyle,
              }}
            >
              {ms.label}
            </div>
          );
        })}
      </div>

      <div
        style={{
          position: "absolute",
          left: titleLeft,
          top: titleTop,
          backgroundColor: pal.paper,
          border: `${primaryStroke}px solid ${pal.ink_black}`,
          padding: "10px 22px",
          fontFamily: tokens.typography.heading_family,
          fontSize: tokens.typography.title_size,
          fontWeight: "bold",
          color: pal.ink_black,
          whiteSpace: "nowrap",
          ...inkStampStyle(0.1),
        }}
      >
        {mapData.title}
      </div>
    </AbsoluteFill>
  );
};
