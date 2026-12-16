// From the repository root run node video/three/bakeoff_render.mjs
// --stills only renders the eight references and sheets. --sheets reuses the PNGs.
import { chromium } from "playwright";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "../../build/bakeoff3d");
const out = path.join(root, "three");
fs.mkdirSync(out, { recursive: true });
process.env.TMP = process.env.TEMP = process.env.TMPDIR = out;
const stills = { cold_car: [1, 77, 153], cold_red: [1, 40, 80, 150, 208] };
const viewport = { width: 1920, height: 1080 };
const args = ["--allow-file-access-from-files", "--enable-gpu", "--ignore-gpu-blocklist",
  "--use-angle=d3d11", "--disable-gpu-vsync", "--force-high-performance-gpu"];
const pad = frame => String(frame).padStart(4, "0");
const filename = (shot, frame) => shot + "_f_" + pad(frame) + ".png";
const ffmpeg = process.env.FFMPEG || "ffmpeg";
const digest = png => createHash("sha256").update(png).digest("hex");

async function comparisons(page) {
  let available = true;
  try {
    execFileSync(ffmpeg, ["-version"], { stdio: "ignore" });
  } catch (e) {
    if (e.code !== "ENOENT") throw e;
    available = false;
    console.warn("ffmpeg unavailable. Using canvas for the side-by-side JPEGs.");
  }
  for (const [shot, frames] of Object.entries(stills)) {
    for (const frame of frames) {
      const name = filename(shot, frame);
      const inputs = [path.join(root, "blender", name), path.join(out, name)];
      const jpg = path.join(root, "compare_" + shot + "_" + pad(frame) + ".jpg");
      if (available) {
        execFileSync(ffmpeg, ["-v", "error", "-y", "-i", inputs[0], "-i", inputs[1],
          "-filter_complex", "hstack=inputs=2", "-frames:v", "1", "-q:v", "2", "-pix_fmt", "yuvj444p", jpg]);
      } else {
        const data = await page.evaluate(async urls => {
          const canvas = document.createElement("canvas");
          canvas.width = 3840;
          canvas.height = 1080;
          const ctx = canvas.getContext("2d");
          for (const [i, url] of urls.entries()) {
            const img = new Image();
            img.src = url;
            await img.decode();
            ctx.drawImage(img, i * 1920, 0);
          }
          return canvas.toDataURL("image/jpeg", 0.98).split(",")[1];
        }, inputs.map(p => pathToFileURL(p).href));
        fs.writeFileSync(jpg, Buffer.from(data, "base64"));
      }
    }
  }
}

const browser = await chromium.launch({ args });
try {
  const page = await browser.newPage({ viewport, deviceScaleFactor: 1 });
  const errors = [];
  page.on("pageerror", e => { console.error(e); errors.push(e.message); });
  page.on("console", msg => {
    if (msg.type() === "error") errors.push(msg.text());
    if (["warning", "error"].includes(msg.type())) console.error(msg.text());
  });
  async function render(shot, frame) {
    await page.evaluate(([id, f]) => window.__seek(id, f), [shot, frame]);
    const png = await page.screenshot({ type: "png", timeout: 60000 });
    if (errors.length) throw new Error(errors[0]);
    if (png.readUInt32BE(16) !== viewport.width || png.readUInt32BE(20) !== viewport.height)
      throw new Error("Unexpected capture dimensions");
    fs.writeFileSync(path.join(out, filename(shot, frame)), png);
    return png;
  }

  if (!process.argv.includes("--sheets")) {
    await page.goto(pathToFileURL(path.join(here, "bakeoff.html")).href);
    await page.waitForFunction(() => window.__ready, null, { timeout: 60000 });
    const gpu = await page.evaluate(() => window.__gpu);
    console.log(gpu);
    const referenceHashes = new Map();
    for (const [shot, frames] of Object.entries(stills)) {
      for (const frame of frames) {
        const start = performance.now();
        const png = await render(shot, frame);
        if (shot === "cold_red") referenceHashes.set(frame, digest(png));
        console.log(filename(shot, frame), ((performance.now() - start) / 1000).toFixed(3), "s");
      }
    }
    if (!process.argv.includes("--stills")) {
      const count = JSON.parse(fs.readFileSync(path.join(root, "export/cold_red.json"))).frames.length;
      const seconds = [];
      const start = performance.now();
      for (let frame = 1; frame <= count; frame++) {
        const before = performance.now();
        await render("cold_red", frame);
        seconds.push((performance.now() - before) / 1000);
        if (frame % 20 === 0) console.log(frame, "/", count, ((performance.now() - start) / 1000).toFixed(1), "s");
      }
      const total = (performance.now() - start) / 1000;
      const mismatches = stills.cold_red.filter(f =>
        digest(fs.readFileSync(path.join(out, filename("cold_red", f)))) !== referenceHashes.get(f));
      const timing = {
        shot: "cold_red", frames: count, ...viewport, gpu, args, chromium: browser.version(),
        measured: "Warm single-page seek, PNG screenshot and file write. Excludes startup, reference pass and sheets.",
        total_seconds: total, seconds_per_frame: total / count, frame_seconds: seconds,
        repeated_frames: stills.cold_red, png_mismatches: mismatches,
      };
      fs.writeFileSync(path.join(out, "timing.json"), JSON.stringify(timing, null, 2) + "\n");
      console.log(total.toFixed(3), "s total,", (total / count).toFixed(4), "s/frame");
      if (mismatches.length) throw new Error("Non-repeatable frames " + mismatches.join(", "));
    }
  } else {
    await page.goto(pathToFileURL(path.join(root, "export/cold_red.json")).href);
  }
  await comparisons(page);
} finally {
  await browser.close();
}
