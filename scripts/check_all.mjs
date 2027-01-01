/** Runs check_motion.mjs on every composition, two at a time. BROWSER sets the Chrome to use. */
import { bundle } from "@remotion/bundler";
import { spawn } from "node:child_process";
import path from "node:path";

const jobs = [["Frame1", 5], ["ZhengHeDemo", 15], ["Beat02", 15], ["Beat11", 15], ["Beat16", 15], ["Beat17", 15], ["Beat16b", 10], ["Beat17b", 15],
  ["Beat07", 15], ["Beat08", 15], ["Beat20", 15], ["Beat21", 15], ["Beat22", 15], ["Beat23", 30], ["Beat26", 30],
  ["Beat04", 15], ["Beat06", 15], ["Beat09", 15], ["Beat10", 10], ["Beat18", 15], ["Beat19", 15], ["Beat24", 10], ["Beat25", 15], ["Beat27", 30],
  ["Beat01", 10], ["Beat03", 10], ["Beat05", 10], ["Beat12", 15], ["Beat13", 10], ["Beat14", 10], ["Beat15", 10], ...Array.from({ length: 24 }, (_, i) => [`Anim${String(i + 1).padStart(2, "0")}`, 10]), ["Teeth01", 150], ["Teeth02", 150], ["Teeth03", 150], ["Teeth04", 150], ["Teeth05", 150], ["Teeth06", 150], ["Teeth07", 150], ["Teeth08", 150], ["Teeth09", 150], ["Teeth10", 150], ["Teeth11", 150], ["Teeth12", 150], ["Teeth13", 150], ["Teeth14", 150], ["Teeth15", 150], ["Teeth16", 150], ["Teeth17", 150], ["Teeth18", 150], ["Teeth19", 150], ["Teeth20", 150], ["Teeth21", 150], ["Teeth22", 150], ["Teeth23", 150], ["Teeth24", 150],
  ["Frame2", 150], ["Frame3", 150], ["Frame4", 150], ["CharacterSheet", 150]];
// One build for all runs: separate builds at the same time break each other's cache.
const BUNDLE = process.env.BUNDLE ?? (await bundle({ entryPoint: path.resolve("remotion/index.ts"), publicDir: path.resolve("frames") }));
let failed = 0;
const run = async () => {
  for (let job; (job = jobs.shift()); ) {
    await new Promise((done) => {
      const p = spawn("node", ["scripts/check_motion.mjs", ...job.map(String)], { env: { ...process.env, BUNDLE } });
      let out = "";
      p.stdout.on("data", (d) => (out += d));
      p.stderr.on("data", (d) => (out += d));
      p.on("close", (code) => {
        const at = out.indexOf("===");
        console.log(at < 0 ? `${job[0]}: LỖI\n${out}` : out.slice(at));
        if (code) failed++;
        done();
      });
    });
  }
};
await Promise.all([run(), run()]);
process.exit(failed ? 1 : 0);
