import React, { useLayoutEffect, useRef } from "react";
import { continueRender, delayRender, useCurrentFrame } from "remotion";
import { IllustrationScene, type SceneProps } from "./IllustrationScene";
import { MapScene, type MapSceneProps } from "./MapScene";

// the hair spaces set around an ʻokina are not part of the label
const plain = (d: HTMLElement) => d.textContent!.replace(/\u200A/g, "");

/**
 * A map or an illustrated scene, plus an optional measurement of what the browser really laid out.
 * With probe=true every frame logs one line of JSON for scripts/check_motion.mjs.
 * It finds labels by their text, so it also works on older versions of MapScene.
 */
export const Probe: React.FC<(MapSceneProps | SceneProps) & { probe?: boolean }> = ({ probe, ...props }) => {
  const frame = useCurrentFrame();
  const map = "mapData" in props ? props.mapData : null;
  const names = map ? map.milestones.map((m) => m.label) : "scene" in props ? [...props.scene.labels.map((l) => l.text), ...(props.scene.map?.data?.milestones.map((m) => m.label) ?? [])] : [];
  const key = names.join("|");
  const ref = useRef<HTMLDivElement>(null);

  useLayoutEffect(() => {
    const root = ref.current;
    if (!probe || !root) return;
    const handle = delayRender("probe");
    document.fonts.load("700 38px Gelasio").then(() => document.fonts.ready).then(() => {
      const box = (e: Element) => {
        const r = e.getBoundingClientRect();
        return [r.left, r.top, r.right, r.bottom];
      };
      const text = Array.from(root.querySelectorAll("div")).filter((d) => d.children.length === 0 && d.textContent);
      const read = (d: HTMLElement) => {
        const cs = getComputedStyle(d);
        const b = box(d);
        // real glyph size on screen, whatever mix of parent transforms produced it
        return { text: plain(d), box: b, font: parseFloat(cs.fontSize) * ((b[3] - b[1]) / d.offsetHeight), opacity: Number(cs.opacity) };
      };
      const sample = (sel: string, step: number) =>
        Array.from(root.querySelectorAll<SVGPathElement>(sel)).map((p) => {
          const m = p.getScreenCTM()!;
          const n = p.getTotalLength();
          const pts: number[][] = [];
          for (let i = 0; i <= n; i += step) {
            const q = p.getPointAtLength(i);
            pts.push([Math.round(q.x * m.a + m.e), Math.round(q.y * m.d + m.f)]);
          }
          return { id: p.id, stroke: parseFloat(getComputedStyle(p).strokeWidth) * m.a, pts };
        });
      const border = Array.from(root.querySelectorAll("rect")).find((r) => r.getAttribute("stroke"));
      const hatch = root.querySelector("[data-hatch]");
      const scale = border ? border.getScreenCTM()!.a : 1;
      // eslint-disable-next-line no-console
      console.log(
        "PROBE" +
          JSON.stringify({
            frame,
            labels: text.filter((d) => names.includes(plain(d))).map(read),
            title: text.filter((d) => map && d.textContent === map.title).map(read)[0] ?? null,
            routes: sample('path[id^="route_"]', 8),
            land: sample('path[id^="land_"]', 10),
            border: border ? box(border) : [0, 0, 1920, 1080],
            hatch: hatch ? Number(hatch.getAttribute("data-hatch")) : null,
            scale,
          })
      );
      continueRender(handle);
    });
  }, [frame, probe, map, key]);

  return (
    <div ref={ref}>
      {"mapData" in props ? <MapScene {...props} /> : <IllustrationScene {...props} />}
    </div>
  );
};
