#!/usr/bin/env node
// The size check of the files an agent is handed without asking: every AGENTS.md and CLAUDE.md, the rules under the
// root's .claude/rules/, and docs/architecture.md. Run from the repository's root, before the rest of the check.
// No dependency. Usage: node scripts/check-agent-files.mjs
import { execFileSync } from "node:child_process";
import { existsSync, readFileSync } from "node:fs";

const WARN = 8192, FAIL = 12288, LINES = 200, JOINED = 32768;
const REMEDY = "move the gotchas first, then what serves one part of the work only, whole, to a page the file's last table names with when to read it";

// What git tracks or would add; a path gone from the disk and one under a fixtures/ folder, which is data, are skipped.
const listed = execFileSync("git", ["ls-files", "-z", "--cached", "--others", "--exclude-standard"], { encoding: "utf8" })
  .split("\0")
  .filter((p) => p && existsSync(p) && !p.split("/").includes("fixtures"));
const files = [...new Set(listed)].filter((p) =>
  /(^|\/)(AGENTS|CLAUDE)\.md$/.test(p) || /^\.claude\/rules\/.+\.md$/.test(p) || p === "docs/architecture.md");

const bytes = new Map();
let failures = 0, largest = null;
const say = (kind, file, measure, bound) => console.error(`${kind}  ${file}: ${measure}, over ${bound}: ${REMEDY}`);
for (const file of files) {
  const buffer = readFileSync(file);
  const text = buffer.toString("utf8");
  const lines = text === "" ? 0 : text.split("\n").length - (text.endsWith("\n") ? 1 : 0);
  bytes.set(file, buffer.length);
  if (!largest || buffer.length > bytes.get(largest)) largest = file;
  if (buffer.length > FAIL) { failures += 1; say("error  ", file, `${buffer.length} bytes`, `${FAIL} bytes`); }
  else if (buffer.length > WARN) say("warning", file, `${buffer.length} bytes`, `${WARN} bytes`);
  if (lines > LINES) { failures += 1; say("error  ", file, `${lines} lines`, `${LINES} lines`); }
}
// An AGENTS.md is read with those of the folders above it, and Codex joins no more past 32,768 bytes.
for (const file of files.filter((p) => /(^|\/)AGENTS\.md$/.test(p))) {
  const folders = file.split("/").slice(0, -1);
  let joined = 0;
  for (let depth = 0; depth <= folders.length; depth += 1) joined += bytes.get([...folders.slice(0, depth), "AGENTS.md"].join("/")) ?? 0;
  if (joined > JOINED) { failures += 1; say("error  ", file, `${joined} bytes with the AGENTS.md of the folders above it`, `${JOINED} bytes`); }
}
if (failures) process.exit(1);
console.log(largest ? `agent files: ${files.length} within their bounds, the largest ${largest} at ${bytes.get(largest)} bytes` : "agent files: none");
