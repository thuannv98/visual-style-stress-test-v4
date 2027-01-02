// data/timed is written by scripts/retime.py: the beats, moved onto the recorded narration.
import React from "react";
import { Composition } from "remotion";
import type { MapData, StyleTokens } from "./MapScene";
import type { SceneData } from "./IllustrationScene";
import { Probe } from "./Probe";
import tokens from "../config/style-tokens.json";
import austronesiaMap from "../data/map_austronesia.json";
import zhengHeMap from "../data/map_zheng_he.json";
import beat02 from "../data/timed/beat02.json";
import beat05 from "../data/timed/beat05.json";
import beat16Route from "../data/timed/beat16_route.json";
import beat07 from "../data/timed/beat07.json";
import beat08 from "../data/timed/beat08.json";
import beat20 from "../data/timed/beat20.json";
import beat22 from "../data/timed/beat22.json";
import beat26 from "../data/timed/beat26.json";
import beat10 from "../data/timed/beat10.json";
import beat24 from "../data/timed/beat24.json";
import beats from "../data/timed/beats.json";
import scenes from "../data/scenes.json";
import teethBeats from "../data/teeth_beats.json";
import teethScenes from "../data/teeth_scenes.json";
import betelScenes from "../data/betel_scenes.json";
import betelBeats from "../data/betel_beats.json";

// Maps that an illustrated scene can show part-way through, by file name.
const sceneMaps: Record<string, MapData> = Object.fromEntries(
  Object.entries({ beat16_route: beat16Route, beat07, beat08, beat20, beat22, beat26 }).map(([k, v]) => [k, v as unknown as MapData]),
);
const withMap = (s: SceneData): SceneData => (s.map ? { ...s, map: { ...s.map, data: sceneMaps[s.map.file] } } : s);

// Remotion types composition props as Record<string, unknown>.
const ProbedScene = Probe as unknown as React.FC<Record<string, unknown>>;

const fps = tokens.motion.fps;
const frame1Duration = Math.round((austronesiaMap.camera?.duration_sec ?? 7.0) * fps);
const zhengHeDuration = Math.round((zhengHeMap.camera?.duration_sec ?? 5.0) * fps);

export const Root = () => {
  return (
    <>
      <Composition
        id="Frame1"
        component={ProbedScene}
        durationInFrames={frame1Duration}
        fps={fps}
        width={tokens.canvas.viewportWidth}
        height={tokens.canvas.viewportHeight}
        defaultProps={{ mapData: austronesiaMap as unknown as MapData, tokens: tokens as unknown as StyleTokens, probe: false }}
      />
      <Composition
        id="ZhengHeDemo"
        component={ProbedScene}
        durationInFrames={zhengHeDuration}
        fps={fps}
        width={tokens.canvas.viewportWidth}
        height={tokens.canvas.viewportHeight}
        defaultProps={{ mapData: zhengHeMap as unknown as MapData, tokens: tokens as unknown as StyleTokens, probe: false }}
      />
      <Composition
        id="Beat02"
        component={ProbedScene}
        durationInFrames={Math.round(beat02.camera.duration_sec * fps)}
        fps={fps}
        width={tokens.canvas.viewportWidth}
        height={tokens.canvas.viewportHeight}
        defaultProps={{ mapData: beat02 as unknown as MapData, tokens: tokens as unknown as StyleTokens, probe: false }}
      />
      <Composition
        id="Beat05"
        component={ProbedScene}
        durationInFrames={Math.round(beat05.camera.duration_sec * fps)}
        fps={fps}
        width={tokens.canvas.viewportWidth}
        height={tokens.canvas.viewportHeight}
        defaultProps={{ mapData: beat05 as unknown as MapData, tokens: tokens as unknown as StyleTokens, probe: false }}
      />
      <Composition
        id="Beat24"
        component={ProbedScene}
        durationInFrames={Math.round(beat24.camera.duration_sec * fps)}
        fps={fps}
        width={tokens.canvas.viewportWidth}
        height={tokens.canvas.viewportHeight}
        defaultProps={{ mapData: beat24 as unknown as MapData, tokens: tokens as unknown as StyleTokens, probe: false }}
      />
      <Composition
        id="Beat10"
        component={ProbedScene}
        durationInFrames={Math.round(beat10.camera.duration_sec * fps)}
        fps={fps}
        width={tokens.canvas.viewportWidth}
        height={tokens.canvas.viewportHeight}
        defaultProps={{ mapData: beat10 as unknown as MapData, tokens: tokens as unknown as StyleTokens, probe: false }}
      />
      {([...scenes, ...teethScenes, ...betelScenes, ...betelBeats, ...teethBeats, ...beats] as unknown as SceneData[]).map(withMap).map((scene) => (
        <Composition
          key={scene.id}
          id={scene.id}
          component={ProbedScene}
          durationInFrames={Math.round((scene.duration_sec ?? 5) * fps)}
          fps={fps}
          width={tokens.canvas.viewportWidth}
          height={tokens.canvas.viewportHeight}
          defaultProps={{ scene, tokens: tokens as unknown as StyleTokens, probe: false }}
        />
      ))}
    </>
  );
};
