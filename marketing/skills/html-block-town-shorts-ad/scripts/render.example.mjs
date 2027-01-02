// Draws a block-town film in a headless browser: its frames from stage.js and scenes.js, its words from film.json.
// Copy it into the film's folder as render.mjs and run it there, after `cut.py plan`:
//   node render.mjs words          every caption, title and card of film.json -> build/words/<n>.png, transparent
//   node render.mjs looks          the frames the plan names for the two review sheets -> build/looks/<frame>.jpg
//   node render.mjs looks 12,40    those frames alone
//   node render.mjs frames         every frame -> build/frames/<frame>.jpg
// PLAYWRIGHT_FROM  a package.json of a project that has playwright-core, to borrow it; else this folder's own
// PAGES            how many pages draw at once, default 3
import http from "node:http";
import { createRequire } from "node:module";
import { existsSync, mkdirSync, readdirSync, readFileSync, rmSync, statSync, writeFileSync } from "node:fs";
import { homedir } from "node:os";
import { dirname, extname, join, normalize } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const require = createRequire(process.env.PLAYWRIGHT_FROM || join(here, "package.json"));
const { chromium } = require("playwright-core");
const [mode, only] = process.argv.slice(2);
const film = JSON.parse(readFileSync(join(here, "film.json"), "utf8"));

// One page for the picture, served with the film's own folder: a module does not load from a file address.
// The film's font is ready before the scenes are built, so a sign or a phone screen drawn with "64px Film" has it.
const PAGE = `<!doctype html><meta charset="utf-8"><style>@font-face{font-family:Film;src:url("/${film.font}")} body{margin:0;background:#000}</style>
<script type="importmap">{"imports":{"three":"/node_modules/three/build/three.module.js","three/addons/":"/node_modules/three/examples/jsm/"}}</script>
<script type="module">
try {
  await document.fonts.load("64px Film");
  const { film } = await import("/stage.js");
  const { default: shots } = await import("/scenes.js");
  window.draw = film(await (await fetch("/build/plan.json")).json(), shots);
} catch (error) {
  window.wrong = String(error);
}
</script>`;
// The look of the words, at the size of the 1080x1920 frame. The outline is drawn behind the fill, so it does not thin it.
const WORDS = `<!doctype html><meta charset="utf-8"><style>
@font-face { font-family: Film; src: url("/${film.font}"); }
* { margin: 0; box-sizing: border-box; } body { width: 1080px; background: transparent; font-family: Film; word-break: keep-all; }
div { width: 1080px; padding: 10px 70px 14px; text-align: center; font-size: 86px; line-height: 1.16; color: #fff;
  -webkit-text-stroke: 16px #000; paint-order: stroke fill; }
i { font-style: normal; color: ${film.accent}; } small { font-size: 60px; }
.title { font-size: 86px; line-height: 1.08; padding: 0 70px; -webkit-text-stroke: 0; }
.quote { color: ${film.accent}; }
.end { font-size: 168px; line-height: 1; }
</style><div></div>`;
const html = (text) => text.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/\*(.+?)\*/g, "<i>$1</i>")
  .replace(/~(.+?)~/g, "<small>$1</small>").replace(/\n/g, "<br>");

const TYPES = { ".js": "text/javascript", ".json": "application/json", ".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg" };
const server = http.createServer((request, answer) => {
  const path = normalize(decodeURIComponent(request.url.split("?")[0]));
  if (path === "/" || path === "/words") return answer.writeHead(200, { "content-type": "text/html" }).end(path === "/" ? PAGE : WORDS);
  if (path === "/favicon.ico") return answer.writeHead(204).end();
  const file = join(here, path);
  if (!file.startsWith(here) || !existsSync(file)) return answer.writeHead(404).end();
  answer.writeHead(200, { "content-type": TYPES[extname(file)] || "application/octet-stream" }).end(readFileSync(file));
}).listen(0, "127.0.0.1");
await new Promise((ready) => server.on("listening", ready));
const base = `http://127.0.0.1:${server.address().port}`;

// Chrome on macOS keeps its app data under this folder, so it does not wait for an on-screen approval in an account with no screen.
function browserEnv() {
  if (process.platform !== "darwin" || process.env.CFFIXED_USER_HOME) return undefined;
  const home = join(homedir(), ".cache", "chrome-devtools-mcp", "home");
  mkdirSync(home, { recursive: true, mode: 0o700 });
  return { ...process.env, CFFIXED_USER_HOME: home };
}
async function launch() {
  const args = ["--enable-gpu", "--ignore-gpu-blocklist", "--enable-unsafe-swiftshader", ...(process.platform === "darwin" ? ["--use-angle=metal"] : [])];
  for (const channel of ["chrome", "msedge", "chromium"]) {
    try {
      return await chromium.launch({ args, env: browserEnv(), ...(channel === "chromium" ? {} : { channel }) });
    } catch {
      // try the next one
    }
  }
  throw new Error("no Chromium-family browser found: install Chrome or Edge, or run npx playwright install chromium");
}
const browser = await launch();
let faults = 0;
const fault = (what) => { faults++; console.error(`! ${what}`); };
async function open(path) {
  const page = await browser.newPage({ viewport: { width: 1080, height: 800 } });
  page.on("pageerror", (error) => fault(error.message));
  page.on("console", (line) => line.type() === "error" && fault(line.text()));
  await page.goto(base + path);
  return page;
}

function readPlan() {
  const made = join(here, "build/plan.json");
  const voices = existsSync(join(here, "voice")) ? readdirSync(join(here, "voice")).filter((name) => !name.startsWith(".")) : [];
  const sources = ["film.json", ...voices.map((name) => join("voice", name))];
  const newer = existsSync(made) ? sources.find((name) => statSync(join(here, name)).mtimeMs > statSync(made).mtimeMs) : "film.json";
  if (newer) throw new Error(`${newer} is newer than build/plan.json: run cut.py plan, then this again`);
  return JSON.parse(readFileSync(made, "utf8"));
}
// cut.py refuses a folder that has no copy of the plan it is cutting by, so one is left only when all of it was drawn.
function keepPlan(folder, plan) {
  if (!faults) writeFileSync(join(folder, "plan.json"), JSON.stringify(plan));
}

async function words() {
  const plan = readPlan();
  const folder = join(here, "build/words");
  rmSync(folder, { recursive: true, force: true });
  mkdirSync(folder, { recursive: true });
  const page = await open("/words");
  const loaded = await page.evaluate(() => document.fonts.load("88px Film").then((faces) => faces.length, () => 0));
  if (!loaded) throw new Error(`the font ${film.font} did not load: the words would be drawn in another face`);
  for (const [n, word] of plan.words.entries()) {
    const broke = await page.evaluate(([kind, text]) => {
      const div = document.querySelector("div");
      div.className = kind;
      div.innerHTML = text;
      const height = div.clientHeight;
      div.style.whiteSpace = "nowrap";
      const one = div.clientHeight;
      div.style.whiteSpace = "";
      const range = document.createRange();
      range.selectNodeContents(div);
      const { paddingLeft, paddingRight } = getComputedStyle(div);
      const room = div.clientWidth - parseFloat(paddingLeft) - parseFloat(paddingRight);
      // the browser broke a line film.json did not break, or one long word runs past the sides
      return height !== one || div.scrollWidth > div.clientWidth || range.getBoundingClientRect().width > room + 1;
    }, [word.kind, html(word.text)]);
    if (broke) fault(`too wide for its lines, shorten it or break it with \\n: ${word.text.replaceAll("\n", " / ")}`);
    await page.locator("div").screenshot({ path: join(folder, `${n}.png`), omitBackground: true });
  }
  keepPlan(folder, plan);
  console.log(`${plan.words.length} words`);
}

async function pictures(name, pick) {
  const plan = readPlan();
  const frames = pick(plan);
  const folder = join(here, name);
  rmSync(folder, { recursive: true, force: true });
  mkdirSync(folder, { recursive: true });
  const count = Math.min(Number(process.env.PAGES) || 3, frames.length);
  const began = Date.now();
  await Promise.all(Array.from({ length: count }, async (_, k) => {
    const page = await open("/");
    await page.waitForFunction("window.draw || window.wrong", null, { timeout: 30000 });
    const wrong = await page.evaluate("window.wrong");
    if (wrong) throw new Error(wrong);
    for (let i = k; i < frames.length && !faults; i += count) {
      const data = await page.evaluate((frame) => window.draw(frame), frames[i]);
      writeFileSync(join(folder, `${frames[i]}.jpg`), Buffer.from(data.split(",")[1], "base64"));
    }
  }));
  keepPlan(folder, plan);
  console.log(`${frames.length} frames in ${((Date.now() - began) / 1000).toFixed(1)} s`);
}

try {
  if (mode === "words") await words();
  else if (mode === "looks") await pictures("build/looks", (plan) =>
    only ? only.split(",").map(Number) : [...new Set([...plan.looks, ...plan.beats.flatMap(([, run]) => run)])]);
  else if (mode === "frames") await pictures("build/frames", (plan) => Array.from({ length: plan.frames }, (_, i) => i));
  else throw new Error("say words, looks or frames");
} catch (error) {
  fault(error.message);
}
await browser.close();
server.close();
process.exit(faults ? 1 : 0);
