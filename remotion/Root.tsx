import { Composition } from "remotion";
import { MapScene } from "./MapScene";
import tokens from "../config/style-tokens.json";
import austronesiaMap from "../data/map_austronesia.json";
import zhengHeMap from "../data/map_zheng_he.json";

const fps = tokens.motion?.fps ?? 30;
const frame1Duration = Math.round(
  (austronesiaMap.camera?.duration_sec ?? 7.0) * fps
);
const zhengHeDuration = Math.round(
  (zhengHeMap.camera?.duration_sec ?? 5.0) * fps
);

export const Root: React.FC = () => {
  return (
    <>
      <Composition
        id="Frame1"
        component={MapScene}
        durationInFrames={frame1Duration}
        fps={fps}
        width={1920}
        height={1080}
        defaultProps={{
          mapData: austronesiaMap,
          tokens,
        }}
      />
      <Composition
        id="ZhengHeDemo"
        component={MapScene}
        durationInFrames={zhengHeDuration}
        fps={fps}
        width={1920}
        height={1080}
        defaultProps={{
          mapData: zhengHeMap,
          tokens,
        }}
      />
    </>
  );
};