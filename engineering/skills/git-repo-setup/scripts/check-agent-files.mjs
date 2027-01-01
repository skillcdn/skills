#!/usr/bin/env node
// The size check of the files an agent is handed without asking: every AGENTS.md and CLAUDE.md, the rules under the
// root's .claude/rules/, and docs/architecture.md. Run from the repository's root, before the rest of the check.
// No dependency. Usage: node scripts/check-agent-files.mjs
import { execFileSync } from "node:child_process";
import { existsSync, readFileSync, statSync } from "node:fs";
import { posix } from "node:path";

const WARN = 8192, FAIL = 12288, LINES = 200, JOINED = 32768, DEEP = 4;
const REMEDY = "move the gotchas first, then what serves one part of the work only, whole, to a page the file's last table names with when to read it";

// The files git tracks or would add; a path gone from the disk, a folder (a submodule) and a path under a fixtures/
// folder, which is data, are skipped.
const listed = new Set(execFileSync("git", ["ls-files", "-z", "--cached", "--others", "--exclude-standard"], { encoding: "utf8" })
  .split("\0")
  .filter((p) => p && existsSync(p) && statSync(p).isFile() && !p.split("/").includes("fixtures")));
const handed = (p) => /(^|\/)(AGENTS|CLAUDE)\.md$/.test(p) || /^\.claude\/rules\/.+\.md$/.test(p) || p === "docs/architecture.md";
const files = [...listed].filter(handed);
const linesOf = (text) => (text === "" ? 0 : text.split("\n").length - (text.endsWith("\n") ? 1 : 0));

// What a file imports: `@<path>` outside a code span or a fenced block, which Claude Code reads as the file's own,
// the path taken from the importing file's folder and a space in it written with a backslash before it.
const named = (file) => {
  const prose = readFileSync(file, "utf8")
    .replace(/^[ \t>]*(`{3,}|~{3,})[\s\S]*?^[ \t>]*\1[ \t]*$/gm, "")
    .replace(/(`+)[^\n]*?\1/g, "");
  return [...prose.matchAll(/(?<![\w@/.\\-])@((?:\\ |[^\s\\`"'<>()[\]{}|,;])+)/gu)]
    .map(([, path]) => posix.normalize(posix.join(posix.dirname(file), path.replace(/\\ /g, " ").replace(/[.:!?]+$/, ""))));
};
// A file is measured with what it imports, four imports deep at the most and level by level, so that a file is met
// at its nearest: moving a part out and importing it back shortens nothing. A file that is measured itself is not
// counted twice, and one git does not list is not counted.
const imports = (file) => {
  const seen = new Set([file]), found = [];
  for (let depth = 1, level = [file]; depth <= DEEP && level.length; depth += 1) {
    const next = [];
    for (const from of level) {
      for (const path of named(from)) {
        if (seen.has(path) || !listed.has(path) || handed(path)) continue;
        seen.add(path);
        next.push(path);
      }
    }
    found.push(...next);
    level = next;
  }
  return found;
};

const own = new Map(), bytes = new Map();
let failures = 0, largest = null;
const say = (kind, file, measure, bound) => console.error(`${kind}  ${file}: ${measure}, over ${bound}: ${REMEDY}`);
for (const file of files) {
  const buffer = readFileSync(file);
  const imported = imports(file).map((path) => readFileSync(path));
  const size = imported.reduce((sum, b) => sum + b.length, buffer.length);
  const lines = imported.reduce((sum, b) => sum + linesOf(b.toString("utf8")), linesOf(buffer.toString("utf8")));
  const withIt = imported.length ? ` with what it imports (${imports(file).join(", ")})` : "";
  own.set(file, buffer.length);
  bytes.set(file, size);
  if (!largest || size > bytes.get(largest)) largest = file;
  if (size > FAIL) { failures += 1; say("error  ", file, `${size} bytes${withIt}`, `${FAIL} bytes`); }
  else if (size > WARN) say("warning", file, `${size} bytes${withIt}`, `${WARN} bytes`);
  if (lines > LINES) { failures += 1; say("error  ", file, `${lines} lines${withIt}`, `${LINES} lines`); }
}
// An AGENTS.md is read with those of the folders above it, and Codex joins no more past 32,768 bytes: each by its
// own bytes, since an import is Claude Code's to read.
for (const file of files.filter((p) => /(^|\/)AGENTS\.md$/.test(p))) {
  const folders = file.split("/").slice(0, -1);
  let joined = 0;
  for (let depth = 0; depth <= folders.length; depth += 1) joined += own.get([...folders.slice(0, depth), "AGENTS.md"].join("/")) ?? 0;
  if (joined > JOINED) { failures += 1; say("error  ", file, `${joined} bytes with the AGENTS.md of the folders above it`, `${JOINED} bytes`); }
}
if (failures) process.exit(1);
console.log(largest ? `agent files: ${files.length} within their bounds, the largest ${largest} at ${bytes.get(largest)} bytes` : "agent files: none");
