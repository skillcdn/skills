// Renders every slide of the served page (?slide=N) to a PNG at the canvas size, in ./out next to this file.
// Usage: node export.example.mjs
//   BASE     the served page, default http://localhost:8787/
//   SLIDES   how many slides, default 7
//   PREFIX   file name prefix, default "slide"  ->  out/slide-01.png ...
//   WIDTH, HEIGHT  the canvas, default 1080 x 1350
//   PLAYWRIGHT_FROM  a package.json of a project that has playwright-core installed, to borrow it;
//                    else playwright-core is resolved from this folder (npm install playwright-core).
// A slide that asked for a stylesheet or a font that did not arrive gets no PNG and a `fonts` line, and the run
// ends with exit code 1. Text drawn in another font than the first its CSS names is said in a `note` line.
// A video slide (its picture is an img with data-video, the clip's path from this folder; the img shows the
// poster) also gets out/<prefix>-NN.mp4, the clip where the picture is with everything the slide draws over
// it, and out/video/<prefix>-NN.jpg, one frame a second of that mp4. It takes ffmpeg and video.example.mjs
// beside this file; without ffmpeg the PNG with the poster stands and a line says so.
import { createRequire } from "node:module";
import { mkdirSync, rmSync } from "node:fs";
import { homedir } from "node:os";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const require = createRequire(process.env.PLAYWRIGHT_FROM || join(here, "package.json"));
const { chromium } = require("playwright-core");

const base = process.env.BASE || "http://localhost:8787/";
const count = Number(process.env.SLIDES) || 7;
const prefix = process.env.PREFIX || "slide";
const width = Number(process.env.WIDTH) || 1080;
const height = Number(process.env.HEIGHT) || 1350;
const outDir = join(here, "out");
mkdirSync(outDir, { recursive: true });

// Chrome on macOS keeps its app data under this folder, so it does not wait for an on-screen approval in an account with no screen.
function browserEnv() {
  if (process.platform !== "darwin" || process.env.CFFIXED_USER_HOME) return undefined;
  const home = join(homedir(), ".cache", "chrome-devtools-mcp", "home");
  mkdirSync(home, { recursive: true, mode: 0o700 });
  return { ...process.env, CFFIXED_USER_HOME: home };
}

async function launch() {
  const env = browserEnv();
  // An installed browser by channel first; playwright-core's own Chromium last, where one is installed.
  for (const channel of ["chrome", "msedge", "chromium"]) {
    try {
      return await chromium.launch(channel === "chromium" ? { env } : { channel, env });
    } catch {
      // try the next one
    }
  }
  throw new Error("no Chromium-family browser found: install Chrome or Edge, or run npx playwright install chromium");
}

const lost = new Map(); // address -> how a stylesheet or a font of the load at hand failed, or its answer of 400 or more
const sheetOrFont = (request) => ["stylesheet", "font"].includes(request.resourceType());

async function open(page, query) {
  lost.clear();
  await page.goto(`${base}${query}`, { waitUntil: "networkidle" });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
}

// document.fonts.ready resolves for a font that failed too, so what each shown text was drawn in is asked of the
// browser. A note where the first family of its stack drew none of its letters, or some and the rest fell to another
// font (letters it lacks, a hanja say), where bold text is drawn from a family with no bold face, thickened, and where
// a linked face did not load though no request failed (a file that is no font, a local() font this computer lacks).
async function fontNotes(page, cdp) {
  const { texts, broken } = await page.evaluate(() => {
    const bare = (s) => s.trim().replace(/^["']|["']$/g, "");
    const heaviest = {}; // declared family -> its heaviest weight
    for (const f of document.fonts) {
      const weight = Math.max(...f.weight.split(" ").map((w) => ({ normal: 400, bold: 700 })[w] || Number(w)));
      heaviest[bare(f.family)] = Math.max(heaviest[bare(f.family)] || 0, weight);
    }
    const shown = [...document.querySelectorAll("body, body *")].filter((el) => el.getClientRects().length
      && getComputedStyle(el).visibility !== "hidden" && [...el.childNodes].some((n) => n.nodeType === 3 && n.data.trim()));
    const broken = [...document.fonts].filter((f) => f.status === "error").map((f) => `"${bare(f.family)}" ${f.weight}`);
    const texts = shown.map((el, i) => {
      el.setAttribute("data-font-look", i);
      const { fontFamily, fontWeight } = getComputedStyle(el);
      const first = bare(fontFamily.split(",")[0]);
      return { first, weight: Number(fontWeight), heaviest: heaviest[first] };
    });
    return { texts, broken };
  });
  const generic = /^(serif|sans-serif|monospace|cursive|fantasy|system-ui|math|emoji|ui-.*|-apple-system|BlinkMacSystemFont)$/i;
  const notes = new Set(broken.map((face) => `the linked face ${face} did not load: the browser could not read a font for it`));
  const { root } = await cdp.send("DOM.getDocument");
  for (const [i, { first, weight, heaviest }] of texts.entries()) {
    if (generic.test(first)) continue;
    // An element the page's own script has replaced since is passed over.
    const { fonts } = await cdp.send("DOM.querySelector", { nodeId: root.nodeId, selector: `[data-font-look="${i}"]` })
      .then(({ nodeId }) => cdp.send("CSS.getPlatformFontsForNode", { nodeId })).catch(() => ({ fonts: [] }));
    // A linked font is known by being the page's own, since the name inside its file may be another.
    const others = fonts.filter((f) => (heaviest ? !f.isCustomFont : f.familyName.toLowerCase() !== first.toLowerCase()));
    if (others.length) notes.add(`"${first}" drew ${others.length === fonts.length ? "none" : "not all"} of its text: ${others.map((f) => f.familyName).join(", ")} did`);
    if (weight >= 600 && heaviest < 600) notes.add(`"${first}" is linked up to weight ${heaviest}: text at ${weight} is that face, thickened`);
  }
  await page.evaluate(() => document.querySelectorAll("[data-font-look]").forEach((el) => el.removeAttribute("data-font-look")));
  return notes;
}

let missed = 0;
// A slide whose stylesheet or font did not arrive keeps no file, an older export's neither, so that none stands in for it.
function refused(n, name) {
  if (!lost.size) return false;
  for (const [url, how] of lost) console.log(`fonts  slide ${n}: did not arrive (${how}): ${url}`);
  for (const file of [`${name}.png`, `${name}.mp4`, `video/${name}.jpg`, `phone/${name}.png`]) rmSync(join(outDir, file), { force: true });
  console.log(`fonts  slide ${n}: not exported, and no file of it is left in out/, an older export's neither`);
  missed += 1;
  return true;
}

const clipBox = { x: 0, y: 0, width, height };
const browser = await launch();
const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 1 });
page.on("response", (response) => {
  if (sheetOrFont(response.request()) && response.status() >= 400) lost.set(response.url(), response.status());
});
page.on("requestfailed", (request) => {
  if (sheetOrFont(request) && !lost.has(request.url())) lost.set(request.url(), request.failure()?.errorText || "failed");
});
const cdp = await page.context().newCDPSession(page);
for (const call of ["DOM.enable", "CSS.enable", "Network.enable"]) await cdp.send(call);
await cdp.send("Network.setCacheDisabled", { cacheDisabled: true }); // so that every slide's load asks for its files again
const told = new Set();
for (let n = 1; n <= count; n++) {
  const name = `${prefix}-${String(n).padStart(2, "0")}`;
  await open(page, `?slide=${n}`);
  const png = join(outDir, `${name}.png`);
  if (refused(n, name)) continue;
  for (const line of await fontNotes(page, cdp)) {
    if (!told.has(line)) console.log(`note   slide ${n}: ${line}`);
    told.add(line); // once a run
  }
  await page.screenshot({ path: png, clip: clipBox });
  console.log("wrote", png);
  const video = await page.evaluate(() => {
    const img = document.querySelector(".stage .slide img[data-video]");
    if (!img) return null;
    const b = img.getBoundingClientRect();
    return { clip: img.dataset.video, focus: getComputedStyle(img).objectPosition, rect: { x: b.left, y: b.top, w: b.width, h: b.height } };
  });
  if (!video) continue;
  const { composeSlide, sheet, hasFfmpeg } = await import("./video.example.mjs").catch(() => ({ hasFfmpeg: () => false }));
  if (!hasFfmpeg()) {
    console.log(`video  slide ${n}: no ffmpeg, or video.example.mjs is not beside this script; the PNG with the poster stands`);
    continue;
  }
  // Everything the slide draws over its picture, on a transparent ground.
  const overlay = join(outDir, `.overlay-${name}.png`);
  await open(page, `?slide=${n}&overlay=1`);
  if (refused(n, name)) continue;
  await page.screenshot({ path: overlay, omitBackground: true, clip: clipBox });
  const mp4 = join(outDir, `${name}.mp4`);
  const made = composeSlide({ clip: join(here, video.clip), base: png, overlay, rect: video.rect, focus: video.focus, out: mp4 });
  rmSync(overlay);
  mkdirSync(join(outDir, "video"), { recursive: true });
  sheet(mp4, join(outDir, "video", `${name}.jpg`), { step: 1, width: 360, cols: 4 });
  console.log(`wrote ${mp4} (${made.duration?.toFixed(1)}s${made.audio ? ", SOUND LEFT IN" : ""}) and out/video/${name}.jpg`);
}
await browser.close();
if (missed) {
  console.log(`${missed} of ${count} slide(s) not exported for their fonts: mend the page and run again`);
  process.exitCode = 1;
}
