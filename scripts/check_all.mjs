/** Runs check_motion.mjs on every composition, two at a time. BROWSER sets the Chrome to use. */
import { spawn } from "node:child_process";

const jobs = [["Frame1", 5], ["ZhengHeDemo", 5], ["Frame2", 150], ["Frame3", 150], ["Frame4", 150], ["CharacterSheet", 150]];
let failed = 0;
const run = async () => {
  for (let job; (job = jobs.shift()); ) {
    await new Promise((done) => {
      const p = spawn("node", ["scripts/check_motion.mjs", ...job.map(String)]);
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
