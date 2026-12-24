// Renders every look-*.html in a folder at a desktop width and a phone width with a headless Chromium
// (playwright-core, launched as docs/browser/headless.md says) and tiles the desktop screens into one
// contact sheet, out/sheet.png, the name under each, two per row at a third of their size.
// Usage: node shoot.example.mjs <folder> [desktop width] [desktop height] [--no-phone]   (defaults 1440 by
// 900; the phone width is 390 by 844). A slide or a post passes its own size and --no-phone, since it has
// no phone screen. The browser is an installed Chrome, then Edge, then Playwright's own Chromium.
//   PLAYWRIGHT_FROM  a package.json of a project that has playwright-core installed, to borrow it;
//                    else playwright-core is resolved from this folder (npm install playwright-core).
import { createRequire } from "node:module";
import { mkdirSync, readdirSync, writeFileSync } from "node:fs";
import { homedir } from "node:os";
import { basename, dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const require = createRequire(process.env.PLAYWRIGHT_FROM || join(here, "package.json"));
let chromium;
try {
  ({ chromium } = require("playwright-core"));
} catch {
  console.log("playwright-core is not installed where this script looks: run npm install playwright-core in this script's folder, or set PLAYWRIGHT_FROM to the package.json of a project that has it.");
  console.log("usage: node shoot.example.mjs <folder> [desktop width] [desktop height] [--no-phone]");
  process.exit(2);
}

const args = process.argv.slice(2).filter((a) => !a.startsWith("--"));
if (!args.length) {
  console.log("usage: node shoot.example.mjs <folder> [desktop width] [desktop height] [--no-phone]");
  process.exit(1);
}
const folder = resolve(args[0]);
const width = Number(args[1]) || 1440;
const height = Number(args[2]) || 900;
const phone = !process.argv.includes("--no-phone"); // a page gets a phone screen; a slide or a post at its own size passes --no-phone
const looks = readdirSync(folder).filter((f) => /^look-.*\.html$/.test(f)).sort();
const names = looks.map((f) => basename(f, ".html"));
const out = join(folder, "out");
mkdirSync(out, { recursive: true });

// Chrome on macOS keeps its app data under this folder, so it does not wait for an on-screen approval in an account with no screen.
function browserEnv() {
  if (process.platform !== "darwin" || process.env.CFFIXED_USER_HOME) return undefined;
  const home = join(homedir(), ".cache", "chrome-devtools-mcp", "home");
  mkdirSync(home, { recursive: true, mode: 0o700 });
  return { ...process.env, CFFIXED_USER_HOME: home };
}

async function launch() {
  const env = browserEnv();
  for (const channel of ["chrome", "msedge", "chromium"]) {
    try { return await chromium.launch(channel === "chromium" ? { env } : { channel, env }); } catch {}
  }
  throw new Error("no Chromium-family browser found: install Chrome or Edge, or run npx playwright install chromium (a download; ask first)");
}

async function open(page, file) {
  await page.goto(pathToFileURL(file).href, { waitUntil: "networkidle" });
  await page.evaluate("document.fonts.ready");
  await page.waitForTimeout(300);
}

const browser = await launch();
try {
  for (const [w, h, tag] of [[width, height, "desktop"], ...(phone ? [[390, 844, "phone"]] : [])]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    const page = await ctx.newPage();
    for (const [i, look] of looks.entries()) {
      await open(page, join(folder, look));
      await page.screenshot({ path: join(out, `${names[i]}-${tag}.png`), clip: { x: 0, y: 0, width: w, height: h } });
      console.log("wrote", names[i], tag);
    }
    await ctx.close();
  }
  const tw = Math.floor(width / 3), th = Math.floor(height / 3);
  const tiles = names.map((n) => `<figure><img src="out/${n}-desktop.png"><figcaption>${n}</figcaption></figure>`).join("");
  const sheet = join(folder, "sheet.html");
  writeFileSync(sheet, "<!doctype html><meta charset='utf-8'><style>body{margin:0;background:#777;padding:16px;font:14px sans-serif;color:#eee}"
    + `.g{display:grid;grid-template-columns:repeat(2,${tw}px);gap:16px}figure{margin:0}img{display:block;width:${tw}px;height:${th}px;object-fit:cover}`
    + `figcaption{padding:6px 0}</style><div class='g'>${tiles}</div>`);
  const ctx = await browser.newContext({ viewport: { width: tw * 2 + 48, height: 400 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  await open(page, sheet);
  await page.screenshot({ path: join(out, "sheet.png"), fullPage: true });
  console.log("wrote sheet");
} finally {
  await browser.close();
}
