import React from "react";
import { useCurrentFrame, useVideoConfig, interpolate, Easing } from "remotion";
import { WoodblockOffset } from "./components/WoodblockOffset";
import { PaperGrainOverlay } from "./components/PaperGrainOverlay";

interface Frame1MapProps {
  isDashed?: boolean; // Mặc định nét đứt theo yêu cầu
}

// Phép chiếu Equirectangular dịch tâm Thái Bình Dương (lon0 = 150E)
// Canvas: 2800 x 1080 | Kinh độ: 35E -> 260E (100W) | Vĩ độ: 45N -> 50S
const lonToX = (lon: number) => {
  const normLon = lon < 0 ? lon + 360 : lon; // Chuyển kinh độ Tây sang [180..360]
  return Math.round(60 + ((normLon - 35) / 225) * 2680);
};
const latToY = (lat: number) => Math.round(60 + ((45 - lat) / 95) * 960);

// Tọa độ địa lý thực tế các điểm mốc chính
const MILESTONES = [
  { id: "taiwan", label: "Taiwan", lon: 121.0, lat: 23.7, triggerSec: 0.4, lx: 1110, ly: 235, w: 170, h: 52 },
  { id: "isea", label: "Island Southeast Asia", lon: 118.0, lat: -1.5, triggerSec: 1.9, lx: 630, ly: 440, w: 390, h: 52, leaderTo: [1015, 530] },
  { id: "madagascar", label: "Madagascar", lon: 46.9, lat: -18.8, triggerSec: 4.1, lx: 115, ly: 775, w: 245, h: 52 },
  { id: "melanesia", label: "Melanesia", lon: 160.0, lat: -9.5, triggerSec: 3.1, lx: 1510, ly: 495, w: 215, h: 48 },
  { id: "polynesia", label: "Polynesia", lon: 185.0, lat: -14.0, triggerSec: 3.8, lx: 1825, ly: 540, w: 210, h: 48 },
  { id: "rapanui", label: "Rapa Nui (Easter Island)", lon: -109.3, lat: -27.1, triggerSec: 4.8, lx: 2230, ly: 685, w: 450, h: 52 },
];

export const Frame1Map: React.FC<Frame1MapProps> = ({ isDashed = true }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const ease = Easing.bezier(0.42, 0, 0.58, 1);

  // Camera lướt chậm từ trái sang phải (0 -> -880px trong 5.5s, <= 8%/5s quy đổi viewport)
  const panX = interpolate(frame, [0.5 * fps, 5.5 * fps], [0, -880], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: ease,
  });

  // Tuyến 1: Đài Loan -> Đông Nam Á (0.4s -> 1.9s)
  const mainProgress = interpolate(frame, [0.4 * fps, 1.9 * fps], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: ease,
  });

  // Nhánh Tây: ĐNA -> Madagascar (khởi phát 2.0s -> 4.1s)
  const westBranchProgress = interpolate(frame, [2.0 * fps, 4.1 * fps], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: ease,
  });

  // Nhánh Đông: ĐNA -> Rapa Nui (so lệch nhịp +0.4s: khởi phát 2.4s -> 4.8s)
  const eastBranchProgress = interpolate(frame, [2.4 * fps, 4.8 * fps], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: ease,
  });

  // Hiệu ứng "Dập mực" (Ink Stamp: scale 1.05 -> 1 trong 7 khung)
  const inkStampStyle = (startSec: number, originX?: number, originY?: number): React.CSSProperties => {
    const sf = startSec * fps;
    const opacity = interpolate(frame, [sf, sf + 4], [0, 1], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
    const scale = interpolate(frame, [sf, sf + 7], [1.05, 1], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
      easing: ease,
    });
    return {
      opacity,
      transform: `scale(${scale})`,
      transformOrigin: originX !== undefined ? `${originX}px ${originY}px` : "center center",
    };
  };

  // Đường bờ biển Natural Earth 110m rút gọn (Equirectangular 150E)
  const landPaths = [
    // Lục địa Đông Á & Đông Nam Á (Bán đảo Đông Dương & Mã Lai)
    "M 860,60 L 1140,60 L 1110,165 L 1065,235 L 1015,275 L 945,285 L 925,355 L 885,405 L 915,485 L 885,495 L 855,415 L 820,375 L 775,445 L 730,360 L 730,60 Z",
    // Đài Loan (Taiwan)
    "M 1078,255 L 1094,250 L 1096,292 L 1080,295 Z",
    // Quần đảo Philippines (Luzon & Mindanao)
    "M 1075,335 L 1105,342 L 1112,395 L 1085,402 L 1082,370 Z",
    "M 1108,425 L 1138,430 L 1135,468 L 1105,462 Z",
    // Sumatra
    "M 815,470 L 845,460 L 920,555 L 892,575 Z",
    // Java
    "M 915,595 L 1015,608 L 1010,628 L 910,614 Z",
    // Borneo
    "M 965,470 L 1042,462 L 1062,515 L 1025,558 L 962,542 Z",
    // Sulawesi
    "M 1078,498 L 1118,492 L 1122,518 L 1098,528 L 1108,560 L 1078,560 L 1074,524 Z",
    // New Guinea
    "M 1225,548 L 1365,575 L 1395,615 L 1315,618 L 1235,582 Z",
    // Úc (Australia)
    "M 1115,695 L 1245,665 L 1345,685 L 1385,825 L 1255,875 L 1095,825 L 1085,755 Z",
    // Madagascar (Hình dạng tự nhiên theo Natural Earth)
    "M 192,685 L 222,665 L 235,705 L 218,795 L 185,815 L 178,745 Z",
    // Quần đảo Thái Bình Dương (Melanesia, Polynesia, Rapa Nui)
    "M 1535,560 L 1565,568 L 1560,586 L 1530,578 Z",
    "M 1835,610 L 1860,615 L 1855,632 L 1830,626 Z",
    "M 2500,775 L 2522,780 L 2518,796 L 2496,791 Z",
  ];

  const ptTaiwan = [lonToX(121.0), latToY(23.7)];
  const ptIsea = [lonToX(118.0), latToY(-1.5)];
  const ptMadagascar = [lonToX(46.9), latToY(-18.8)];
  const ptMelanesia = [lonToX(160.0), latToY(-9.5)];
  const ptPolynesia = [lonToX(185.0), latToY(-14.0)];
  const ptRapaNui = [lonToX(-109.3), latToY(-27.1)];

  return (
    <div style={{ width: 1920, height: 1080, backgroundColor: "#EFE6D2", position: "relative", overflow: "hidden" }}>
      {/* Khung nhìn chuyển động ngang (Camera Pan) */}
      <div style={{ width: 2800, height: 1080, transform: `translateX(${panX}px)`, position: "relative" }}>
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2800 1080" width="2800" height="1080">
          <defs>
            {/* Gạch xiên biển chuẩn 3px thực tế (không scale biến dạng) */}
            <pattern id="indigo_sea_hatch" width="24" height="24" patternUnits="userSpaceOnUse">
              <line x1="0" y1="24" x2="24" y2="0" stroke="#2D4A7C" strokeWidth="3" />
            </pattern>

            <mask id="route_reveal_mask">
              <rect x="0" y="0" width="2800" height="1080" fill="black" />
              <g fill="none" stroke="white" strokeWidth="16" strokeLinecap="round" strokeLinejoin="round">
                <path
                  d={`M ${ptTaiwan[0]},${ptTaiwan[1]} L ${ptIsea[0]},${ptIsea[1]}`}
                  pathLength={1}
                  strokeDasharray={1}
                  strokeDashoffset={mainProgress}
                />
                <path
                  d={`M ${ptIsea[0]},${ptIsea[1]} Q 760,680 480,695 T ${ptMadagascar[0]},${ptMadagascar[1]}`}
                  pathLength={1}
                  strokeDasharray={1}
                  strokeDashoffset={westBranchProgress}
                />
                <path
                  d={`M ${ptIsea[0]},${ptIsea[1]} Q 1340,510 ${ptMelanesia[0]},${ptMelanesia[1]} T ${ptPolynesia[0]},${ptPolynesia[1]} Q 2180,660 ${ptRapaNui[0]},${ptRapaNui[1]}`}
                  pathLength={1}
                  strokeDasharray={1}
                  strokeDashoffset={eastBranchProgress}
                />
              </g>
            </mask>
          </defs>

          {/* Biển gạch chàm 3px */}
          <rect x="60" y="60" width="2680" height="960" fill="url(#indigo_sea_hatch)" stroke="#231F20" strokeWidth="8" />

          {/* Lớp Fill đất liền lệch khớp mộc bản 4px */}
          <WoodblockOffset isFill={true} offsetX={4} offsetY={4}>
            <g fill="#F8F3E8">
              {landPaths.map((d, idx) => (
                <path key={idx} d={d} />
              ))}
            </g>
          </WoodblockOffset>

          {/* Lớp Nét đất liền 8px */}
          <g fill="none" stroke="#231F20" strokeWidth="8" strokeLinecap="round" strokeLinejoin="round">
            {landPaths.map((d, idx) => (
              <path key={idx} id={`land_${idx}`} d={d} />
            ))}
          </g>

          {/* Tuyến đường Đỏ son (8px, nét đứt mặc định) */}
          <g
            mask="url(#route_reveal_mask)"
            fill="none"
            stroke="#C8372D"
            strokeWidth="8"
            strokeLinecap="round"
            strokeLinejoin="round"
            strokeDasharray={isDashed ? "16,12" : "none"}
          >
            <path id="route_main" d={`M ${ptTaiwan[0]},${ptTaiwan[1]} L ${ptIsea[0]},${ptIsea[1]}`} />
            <path id="route_west" d={`M ${ptIsea[0]},${ptIsea[1]} Q 760,680 480,695 T ${ptMadagascar[0]},${ptMadagascar[1]}`} />
            <path id="route_east" d={`M ${ptIsea[0]},${ptIsea[1]} Q 1340,510 ${ptMelanesia[0]},${ptMelanesia[1]} T ${ptPolynesia[0]},${ptPolynesia[1]} Q 2180,660 ${ptRapaNui[0]},${ptRapaNui[1]}`} />
          </g>

          {/* Đường dẫn ngắn 3px cho nhãn tránh đè tuyến */}
          <line x1="1020" y1="466" x2="1045" y2="515" stroke="#231F20" strokeWidth="3" />

          {/* Vòng tròn mốc 3px: Chỉ hiện bằng hiệu ứng Dập mực khi tuyến vẽ tới */}
          {MILESTONES.map((m) => {
            const cx = lonToX(m.lon);
            const cy = latToY(m.lat);
            return (
              <g key={m.id} style={inkStampStyle(m.triggerSec, cx, cy)}>
                <circle cx={cx} cy={cy} r="7" fill="#EFE6D2" stroke="#231F20" strokeWidth="3" />
              </g>
            );
          })}
        </svg>

        {/* Các nhãn địa danh nằm gọn trong vùng an toàn & đồng bộ nhịp dập mực */}
        {MILESTONES.map((m) => (
          <div
            key={m.id}
            style={{
              position: "absolute",
              left: m.lx,
              top: m.ly,
              backgroundColor: "#EFE6D2",
              border: "3px solid #231F20",
              padding: "4px 12px",
              fontFamily: "Georgia, serif",
              fontSize: 36,
              fontWeight: "bold",
              color: "#231F20",
              ...inkStampStyle(m.triggerSec),
            }}
          >
            {m.label}
          </div>
        ))}
      </div>

      {/* Tiêu đề chính cố định trên khung hình (Đen than #231F20) */}
      <div
        style={{
          position: "absolute",
          left: 96,
          top: 96,
          backgroundColor: "#EFE6D2",
          border: "8px solid #231F20",
          padding: "12px 24px",
          fontFamily: "Georgia, serif",
          fontSize: 44,
          fontWeight: "bold",
          color: "#231F20",
          ...inkStampStyle(0.1),
        }}
      >
        Austronesian Expansion
      </div>

      <PaperGrainOverlay />
    </div>
  );
};