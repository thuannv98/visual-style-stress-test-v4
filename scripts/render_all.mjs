/** Renders the stills, the 360 px phone checks and the Frame 1 video into out/. */
import { bundle } from "@remotion/bundler";
import { renderMedia, renderStill, selectComposition } from "@remotion/renderer";
import path from "node:path";

const browserExecutable = process.env.BROWSER || undefined;
const serveUrl = await bundle({ entryPoint: path.resolve("remotion/index.ts"), publicDir: path.resolve("frames") });
const stills = [["Frame1", 95, "frame1_mid"], ["Frame1", 240, "frame1_end"], ["ZhengHeDemo", 149, "demo_zheng_he"],
  ["Frame2", 0, "frame2_ship"], ["Frame3", 0, "frame3_exam"], ["Frame4", 0, "frame4_borobudur"], ["CharacterSheet", 0, "character_sheet"]];
for (const [id, frame, name] of stills) {
  const composition = await selectComposition({ serveUrl, id, browserExecutable });
  await renderStill({ serveUrl, composition, frame, output: `out/${name}.png`, browserExecutable, overwrite: true });
  await renderStill({ serveUrl, composition, frame, output: `out/phone/${name}_360.png`, scale: 360 / 1920, browserExecutable, overwrite: true });
  console.log("out/" + name + ".png");
}
const composition = await selectComposition({ serveUrl, id: "Frame1", browserExecutable });
await renderMedia({ serveUrl, composition, codec: "h264", outputLocation: "out/frame1_austronesia.mp4", browserExecutable, overwrite: true });
console.log("out/frame1_austronesia.mp4");
