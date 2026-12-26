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
  duration_sec?: number;
}

export interface LandmassItem {
  id: string;
  name?: string;
  size?: "large" | "small";
  coords: [number, number][]; // [lon, lat]
}

export interface MilestoneItem {
  id: string;
  label: string;
  lon: number;
  lat: number;
  trigger_sec?: number;
  triggerSec?: number;
  sub_label?: boolean;
  label_box?: { x: number; y: number; w: number; h: number };
  labelOffset?: [number, number];
  labelBoxSize?: [number, number];
  leader_to?: [number, number];
  useLeader?: boolean;
}

export interface RouteItem {
  id: string;
  is_dashed?: boolean;
  isDashed?: boolean;
  start_sec?: number;
  startSec?: number;
  end_sec?: number;
  endSec?: number;
  waypoints: [number, number][]; // [lon, lat]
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
    ink_black?: string;
    charcoal?: string;
    vermilion: string;
    ochre: string;
    indigo: string;
    shell_white?: string;
    shellWhite?: string;
  };
  strokes: {
    primary: number;
    detail: number;
  };
  woodblock?: {
    offset_x?: number;
    offset_y?: number;
    paper_grain_opacity?: number;
    paper_grain_step?: number;
  };
  woodblockOffset?: {
    x?: number;
    y?: number;
  };
  sea_pattern?: {
    tile_size?: number;
    stroke_width?: number;
    color_key?: string;
  };
  seaHatch?: {
    tileSize?: number;
    strokeWidth?: number;
    color?: string;
  };
  layout?: {
    frame_margin?: number;
    label_safe_padding?: number;
  };
  canvas?: {
    viewportWidth?: number;
    viewportHeight?: number;
    frameMargin?: number;
  };
  typography?: {
    heading_family?: string;
    label_family?: string;
    headingFont?: string;
    labelFont?: string;
    title_size?: number;
    titleSize?: number;
    label_size?: number;
    labelSize?: number;
    sub_label_size?: number;
  };
  motion?: {
    fps?: number;
    easing?: [number, number, number, number];
    ink_stamp_frames?: number;
    inkStampFrames?: number;
    ink_stamp_start_scale?: number;
    inkStampInitialScale?: number;
    dash_pattern?: string;
    dashPattern?: string;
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
  const x =
    margin + ((normLon - proj.lon_min) / (proj.lon_max - proj.lon_min)) * usableW;
  const y =
    margin + ((proj.lat_max - lat) / (proj.lat_max - proj.lat_min)) * usableH;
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
  const paper = pal.paper;
  const inkBlack = pal.ink_black ?? pal.charcoal ?? "#231F20";
  const vermilion = pal.vermilion;
  const indigo = pal.indigo;
  const shellWhite = pal.shell_white ?? pal.shellWhite ?? "#F8F3E8";

  const primaryStroke = tokens.strokes.primary;
  const detailStroke = tokens.strokes.detail;

  const margin =
    tokens.layout?.frame_margin ?? tokens.canvas?.frameMargin ?? 60;

  const offsetX =
    tokens.woodblock?.offset_x ?? tokens.woodblockOffset?.x ?? 4;
  const offsetY =
    tokens.woodblock?.offset_y ?? tokens.woodblockOffset?.y ?? 4;

  const hatchTileSize =
    tokens.sea_pattern?.tile_size ?? tokens.seaHatch?.tileSize ?? 48;
  const hatchStrokeWidth =
    tokens.sea_pattern?.stroke_width ?? tokens.seaHatch?.strokeWidth ?? 3;
  const hatchColor = tokens.seaHatch?.color ?? indigo;

  const grainOpacity = tokens.woodblock?.paper_grain_opacity ?? 0.08;
  const grainStep = tokens.woodblock?.paper_grain_step ?? 16;

  const bezierTuple = tokens.motion?.easing ?? [0.42, 0, 0.58, 1];
  const easingFn = Easing.bezier(
    bezierTuple[0],
    bezierTuple[1],
    bezierTuple[2],
    bezierTuple[3]
  );

  const stampFrames =
    tokens.motion?.ink_stamp_frames ?? tokens.motion?.inkStampFrames ?? 7;
  const stampStartScale =
    tokens.motion?.ink_stamp_start_scale ??
    tokens.motion?.inkStampInitialScale ??
    1.05;
  const dashPattern =
    tokens.motion?.dash_pattern ?? tokens.motion?.dashPattern ?? "16,12";

  const headingFont =
    tokens.typography?.heading_family ??
    tokens.typography?.headingFont ??
    "Georgia, serif";
  const labelFont =
    tokens.typography?.label_family ??
    tokens.typography?.labelFont ??
    "Georgia, serif";
  const titleSize =
    tokens.typography?.title_size ?? tokens.typography?.titleSize ?? 44;
  const labelSize =
    tokens.typography?.label_size ?? tokens.typography?.labelSize ?? 34;
  const subLabelSize = tokens.typography?.sub_label_size ?? 28;

  const proj = mapData.projection;
  const canvasW = proj.canvas_width;
  const canvasH = proj.canvas_height;
  const cam = mapData.camera ?? {};

  // Camera Pan (lướt ngang trên canvas rộng)
  const panStartFrame = (cam.pan_start_sec ?? 0) * fps;
  const panEndFrame = (cam.pan_end_sec ?? 0) * fps;
  const panTargetX = cam.pan_target_x ?? 0;

  const panX =
    panEndFrame > panStartFrame
      ? interpolate(frame, [panStartFrame, panEndFrame], [0, panTargetX], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
          easing: easingFn,
        })
      : panTargetX;

  // Camera Zoom-out toàn cảnh cuối cảnh (nếu có cấu hình)
  const zoomStartFrame = (cam.zoom_out_start_sec ?? 0) * fps;
  const zoomEndFrame = (cam.zoom_out_end_sec ?? 0) * fps;
  const zoomTargetScale = cam.zoom_out_scale ?? 1.0;

  const zoomScale =
    zoomEndFrame > zoomStartFrame
      ? interpolate(frame, [zoomStartFrame, zoomEndFrame], [1.0, zoomTargetScale], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
          easing: easingFn,
        })
      : zoomTargetScale;

  // Khi zoom-out từ 1.0 về 0.6857 trên canvas 2800x1080 để lọt vào viewport 1920x1080
  const zoomOffsetY =
    zoomEndFrame > zoomStartFrame
      ? interpolate(frame, [zoomStartFrame, zoomEndFrame], [0, 168], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
          easing: easingFn,
        })
      : 0;

  const inkStampStyle = (
    triggerSec: number,
    originX?: number,
    originY?: number
  ): React.CSSProperties => {
    const startF = Math.round(triggerSec * fps);
    const opacity = interpolate(frame, [startF, startF + 4], [0, 1], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
    const scale = interpolate(
      frame,
      [startF, startF + stampFrames],
      [stampStartScale, 1.0],
      {
        extrapolateLeft: "clamp",
        extrapolateRight: "clamp",
        easing: easingFn,
      }
    );
    return {
      opacity,
      transform: `scale(${scale})`,
      transformOrigin:
        originX !== undefined && originY !== undefined
          ? `${originX}px ${originY}px`
          : "center center",
    };
  };

  const titleStyle = inkStampStyle(0.1, 96, 96);

  return (
    <AbsoluteFill style={{ backgroundColor: paper, overflow: "hidden" }}>
      <div
        style={{
          width: canvasW,
          height: canvasH,
          position: "relative",
          transformOrigin: "top left",
          transform: `translate3d(${panX}px, ${zoomOffsetY}px, 0) scale(${zoomScale})`,
        }}
      >
        <svg
          xmlns="http://www.w3.org/2000/svg"
          viewBox={`0 0 ${canvasW} ${canvasH}`}
          width={canvasW}
          height={canvasH}
          style={{ position: "absolute", top: 0, left: 0 }}
        >
          <defs>
            {/* Gạch xiên biển 3px với khoảng cách thoáng để giảm nhấp nháy moiré */}
            <pattern
              id={`sea_hatch_${mapData.id}`}
              width={hatchTileSize}
              height={hatchTileSize}
              patternUnits="userSpaceOnUse"
            >
              <line
                x1={0}
                y1={hatchTileSize}
                x2={hatchTileSize}
                y2={0}
                stroke={hatchColor}
                strokeWidth={hatchStrokeWidth}
              />
            </pattern>

            {/* Vân giấy dó nhẹ đồng nhất toàn khung */}
            <pattern
              id={`paper_grain_${mapData.id}`}
              width={grainStep}
              height={grainStep}
              patternUnits="userSpaceOnUse"
            >
              <circle
                cx={grainStep / 2}
                cy={grainStep / 2}
                r={1}
                fill={inkBlack}
                fillOpacity={grainOpacity}
              />
            </pattern>

            {/* Mask vẽ tuyến dần theo thời gian */}
            <mask id={`route_mask_${mapData.id}`}>
              <rect x={0} y={0} width={canvasW} height={canvasH} fill="black" />
              <g
                fill="none"
                stroke="white"
                strokeWidth={primaryStroke * 2}
                strokeLinecap="round"
                strokeLinejoin="round"
              >
                {mapData.routes.map((rt) => {
                  const sSec = rt.start_sec ?? rt.startSec ?? 0;
                  const eSec = rt.end_sec ?? rt.endSec ?? sSec + 1;
                  const dashOffset = interpolate(
                    frame,
                    [sSec * fps, eSec * fps],
                    [1, 0],
                    {
                      extrapolateLeft: "clamp",
                      extrapolateRight: "clamp",
                      easing: easingFn,
                    }
                  );
                  const d = buildPolylinePath(rt.waypoints, proj, margin);
                  return (
                    <path
                      key={`mask_${rt.id}`}
                      d={d}
                      pathLength={1}
                      strokeDasharray={1}
                      strokeDashoffset={dashOffset}
                    />
                  );
                })}
              </g>
            </mask>
          </defs>

          {/* Nền giấy và vùng biển */}
          <rect x={0} y={0} width={canvasW} height={canvasH} fill={paper} />
          <rect
            x={margin}
            y={margin}
            width={canvasW - margin * 2}
            height={canvasH - margin * 2}
            fill={`url(#sea_hatch_${mapData.id})`}
            stroke={inkBlack}
            strokeWidth={primaryStroke}
          />

          {/* Lớp fill đất liền lệch khớp mộc bản */}
          <g
            transform={`translate(${offsetX}, ${offsetY})`}
            fill={shellWhite}
          >
            {mapData.landmasses.map((lm) => (
              <path
                key={`fill_${lm.id}`}
                d={buildPolygonPath(lm.coords, proj, margin)}
              />
            ))}
          </g>

          {/* Lớp nét bờ biển: đảo lớn dùng nét chính 8px, đảo nhỏ dùng nét chi tiết 3px */}
          <g
            fill="none"
            stroke={inkBlack}
            strokeLinecap="round"
            strokeLinejoin="round"
          >
            {mapData.landmasses.map((lm) => {
              const sw = lm.size === "small" ? detailStroke : primaryStroke;
              return (
                <path
                  key={`stroke_${lm.id}`}
                  id={`land_${lm.id}`}
                  d={buildPolygonPath(lm.coords, proj, margin)}
                  strokeWidth={sw}
                />
              );
            })}
          </g>

          {/* Các tuyến đường chính màu đỏ son */}
          <g
            mask={`url(#route_mask_${mapData.id})`}
            fill="none"
            stroke={vermilion}
            strokeWidth={primaryStroke}
            strokeLinecap="round"
            strokeLinejoin="round"
          >
            {mapData.routes.map((rt) => {
              const dashed =
                rt.is_dashed ?? rt.isDashed ?? mapData.isDashed ?? true;
              return (
                <path
                  key={rt.id}
                  id={rt.id}
                  d={buildPolylinePath(rt.waypoints, proj, margin)}
                  strokeDasharray={dashed ? dashPattern : undefined}
                />
              );
            })}
          </g>

          {/* Đường dẫn ngắn 3px & vòng tròn mốc 3px (chỉ hiện khi tuyến vẽ tới) */}
          {mapData.milestones.map((ms) => {
            const [cx, cy] = projectCoord(ms.lon, ms.lat, proj, margin);
            const trig = ms.trigger_sec ?? ms.triggerSec ?? 0;
            const stamp = inkStampStyle(trig, cx, cy);

            let leaderLine: React.ReactNode = null;
            if (ms.leader_to && ms.label_box) {
              const lb = ms.label_box;
              const lx = lb.x + lb.w / 2;
              const ly = ms.leader_to[1] < lb.y ? lb.y : lb.y + lb.h;
              leaderLine = (
                <line
                  x1={lx}
                  y1={ly}
                  x2={ms.leader_to[0]}
                  y2={ms.leader_to[1]}
                  stroke={inkBlack}
                  strokeWidth={detailStroke}
                />
              );
            }

            return (
              <g key={`ms_${ms.id}`} style={stamp}>
                {leaderLine}
                <circle
                  cx={cx}
                  cy={cy}
                  r={7}
                  fill={paper}
                  stroke={inkBlack}
                  strokeWidth={detailStroke}
                />
              </g>
            );
          })}

          {/* Lớp vân giấy phủ toàn bề mặt */}
          <rect
            x={margin}
            y={margin}
            width={canvasW - margin * 2}
            height={canvasH - margin * 2}
            fill={`url(#paper_grain_${mapData.id})`}
            pointerEvents="none"
          />
        </svg>

        {/* Các hộp nhãn địa danh (đồng bộ thời điểm xuất hiện với mốc tương ứng) */}
        {mapData.milestones.map((ms) => {
          if (!ms.label_box) return null;
          const trig = ms.trigger_sec ?? ms.triggerSec ?? 0;
          const fSize = ms.sub_label ? subLabelSize : labelSize;
          return (
            <div
              key={`lbl_${ms.id}`}
              style={{
                position: "absolute",
                left: ms.label_box.x,
                top: ms.label_box.y,
                width: ms.label_box.w,
                height: ms.label_box.h,
                backgroundColor: paper,
                border: `${detailStroke}px solid ${inkBlack}`,
                display: "flex",
                alignItems: "center",
                paddingLeft: 12,
                paddingRight: 12,
                boxSizing: "border-box",
                fontFamily: labelFont,
                fontSize: fSize,
                fontWeight: "bold",
                color: inkBlack,
                whiteSpace: "nowrap",
                ...inkStampStyle(trig),
              }}
            >
              {ms.label}
            </div>
          );
        })}
      </div>

      {/* Tiêu đề khung bản đồ */}
      <div
        style={{
          position: "absolute",
          left: 96,
          top: 96,
          backgroundColor: paper,
          border: `${primaryStroke}px solid ${inkBlack}`,
          padding: "10px 22px",
          fontFamily: headingFont,
          fontSize: titleSize,
          fontWeight: "bold",
          color: inkBlack,
          ...titleStyle,
        }}
      >
        {mapData.title}
      </div>
    </AbsoluteFill>
  );
};