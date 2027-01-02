/** Renders the stills, the 360 px phone checks and the videos into out/. Name compositions to render only those. */
import { bundle } from "@remotion/bundler";
import { renderMedia, renderStill, selectComposition } from "@remotion/renderer";
import path from "node:path";

const browserExecutable = process.env.BROWSER || undefined;
// BUNDLE: an existing `remotion bundle` folder, so parallel runs do not fight over the webpack cache
const serveUrl = process.env.BUNDLE ?? (await bundle({ entryPoint: path.resolve("remotion/index.ts"), publicDir: path.resolve("frames") }));
const stills = [["Frame1", 95, "frame1_mid"], ["Frame1", 240, "frame1_end"], ["ZhengHeDemo", 149, "demo_zheng_he"],
  ["Frame2", 0, "frame2_ship"], ["Frame3", 0, "frame3_exam"], ["Frame4", 0, "frame4_borobudur"], ["CharacterSheet", 0, "character_sheet"],
  ["Teeth01", 0, "teeth01"], ["Teeth02", 0, "teeth02"], ["Teeth03", 0, "teeth03"], ["Teeth04", 0, "teeth04"], ["Teeth05", 0, "teeth05"], ["Teeth06", 0, "teeth06"], ["Teeth07", 0, "teeth07"], ["Teeth08", 0, "teeth08"], ["Teeth09", 0, "teeth09"], ["Teeth10", 0, "teeth10"], ["Teeth11", 0, "teeth11"], ["Teeth12", 0, "teeth12"], ["Teeth13", 0, "teeth13"], ["Teeth14", 0, "teeth14"], ["Teeth15", 0, "teeth15"], ["Teeth16", 0, "teeth16"], ["Teeth17", 0, "teeth17"], ["Teeth18", 0, "teeth18"], ["Teeth19", 0, "teeth19"], ["Teeth20", 0, "teeth20"], ["Teeth21", 0, "teeth21"], ["Teeth22", 0, "teeth22"], ["Teeth23", 0, "teeth23"], ["Teeth24", 0, "teeth24"],
  ["Beat02", 450, "beat02"], ["Beat11", 200, "beat11_float"], ["Beat11", 440, "beat11"], ["Beat16", 400, "beat16"], ["Beat17", 150, "beat17_day"], ["Beat17", 330, "beat17_night"],
  ["Beat16b", 250, "beat16b_map"], ["Beat16b", 450, "beat16b"], ["Beat17b", 150, "beat17b_day"], ["Beat17b", 330, "beat17b_night"], ["Beat23", 585, "beat23_end"],
  ["Beat07", 280, "beat07"], ["Beat08", 460, "beat08"], ["Beat20", 370, "beat20"], ["Beat21", 400, "beat21"], ["Beat22", 430, "beat22"], ["Beat23", 460, "beat23"], ["Beat26", 570, "beat26"],
  ["Beat04", 380, "beat04"], ["Beat06", 270, "beat06"], ["Beat09", 420, "beat09"], ["Beat10", 250, "beat10"], ["Beat18", 340, "beat18"], ["Beat19", 150, "beat19"], ["Beat24", 330, "beat24"], ["Beat25", 270, "beat25"], ["Beat27", 60, "beat27_wake"], ["Beat27", 420, "beat27_hand"],
  ["Beat01", 200, "beat01"], ["Beat03", 255, "beat03"], ["Beat05", 270, "beat05"], ["Beat12", 530, "beat12"], ["Beat13", 200, "beat13"], ["Beat14", 150, "beat14_birds"], ["Beat14", 400, "beat14_cloud"], ["Beat15", 310, "beat15"]];
const videos = [["Frame1", "frame1_austronesia"], ["Beat02", "beat02"], ["Beat11", "beat11"], ["Beat16", "beat16"], ["Beat17", "beat17"], ["Beat16b", "beat16b"], ["Beat17b", "beat17b"],
  ["Beat07", "beat07"], ["Beat08", "beat08"], ["Beat20", "beat20"], ["Beat21", "beat21"], ["Beat22", "beat22"], ["Beat23", "beat23"], ["Beat26", "beat26"],
  ["Beat04", "beat04"], ["Beat06", "beat06"], ["Beat09", "beat09"], ["Beat10", "beat10"], ["Beat18", "beat18"], ["Beat19", "beat19"], ["Beat24", "beat24"], ["Beat25", "beat25"], ["Beat27", "beat27"],
  ["Beat01", "beat01"], ["Beat03", "beat03"], ["Beat05", "beat05"], ["Beat12", "beat12"], ["Beat13", "beat13"], ["Beat14", "beat14"], ["Beat15", "beat15"]];
// the tooth-blackening scenes, moving
for (let i = 1; i <= 24; i++) videos.push([`Anim${String(i).padStart(2, "0")}`, `anim${String(i).padStart(2, "0")}`]);
for (let i = 1; i <= 19; i++) { const n = String(i).padStart(2, "0"); stills.push([`Betel${n}`, 0, `betel${n}`]); }
stills.push(["Betel14b", 0, "betel14b"], ["Betel18b", 0, "betel18b"]);
// the betel scenes, moving
for (let i = 1; i <= 19; i++) { const n = String(i).padStart(2, "0"); videos.push([`BetelMove${n}`, `betelmove${n}`]); }
const only = process.argv.slice(2);
const wanted = ([id]) => !only.length || only.includes(id);
for (const [id, frame, name] of stills.filter(wanted)) {
  const composition = await selectComposition({ serveUrl, id, browserExecutable });
  await renderStill({ serveUrl, composition, frame, output: `out/${name}.png`, browserExecutable, overwrite: true });
  await renderStill({ serveUrl, composition, frame, output: `out/phone/${name}_360.png`, scale: 360 / 1920, browserExecutable, overwrite: true });
  console.log("out/" + name + ".png");
}
for (const [id, name] of videos.filter(wanted)) {
  const composition = await selectComposition({ serveUrl, id, browserExecutable });
  await renderMedia({ serveUrl, composition, codec: "h264", outputLocation: `out/${name}.mp4`, browserExecutable, overwrite: true });
  console.log(`out/${name}.mp4`);
}
