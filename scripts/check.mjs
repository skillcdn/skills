// Validates that this repository is in the SkillCDN Format. No dependencies: runs as `node scripts/check.mjs`.
//
// The format is specified in the SkillCDN repository (docs/specs/skill-repo.md). This script enforces its
// required points as far as they are mechanical, plus what this repository asks on top:
//   1. The root has a SKILLCDN.md, and so does every area. A manifest's front-matter has a `description`;
//      its `documents` entries are directories next to it; its `exclude` entries are plain paths that exist;
//      its `language` and `translations` are well formed; its body starts with a level-one heading.
//   2. Every SKILL.md has front-matter with a valid `name` and `description`, the name equals its directory,
//      the body starts with a level-one heading, and what SkillCDN adds under `skillcdn` (the files that
//      come with the skill, the translations) points at what exists and is well formed. An included file
//      outside the skill is a shared page: a document under docs/ of the repository or of the skill's own
//      area, named from the repository root, which the indexer inlines with the skill on every mount.
//   3. Every skill lives at <area>/skills/<name>, under an area manifest; none at the root.
//   4. A skill links inside its own directory, or into any document directory of the repository, the root's
//      or an area's, because one person runs the skills of every area together; it may be mounted alone, so
//      its workflow and rules stay inside. A served document links only to what an agent can reach through the mount:
//      skills, manifests, document directories, and the README of a served folder. A link or an include that
//      starts with `/` is resolved from the repository root, as the indexer resolves it.
//   5. No rendered media or binaries but the pack's picture and the four pictures of its listing; JSON
//      parses; text carries no control or invisible characters, and a character that NFKC normalization
//      turns into another names its code point (Markdown) or is an escape.
//   6. Every area is listed in the root README, every skill in its area's README and every document set in
//      the README of its docs/ directory: a thing is listed once, where its folder is. Every
//      area with skills is one plugin in .claude-plugin/marketplace.json, which lists beside the areas only
//      the pack's own plugin (guide/listing/plugin), and, where docs/pack/jobs.md exists, every skill has a
//      section in it (the jobs index an agent searches first).
//   7. An area with skills says what they do in the first sentence of its description, and a skill what comes
//      out from what in its own, each within the length of one row of a listing. That an area's sentence names
//      only jobs a skill of the area does today is read in review (guide/finding.md): no script can tell a
//      job that is planned from one that is done.
//   8. A file an agent is handed whole at the start of every session there (AGENTS.md, AGENTS.override.md,
//      CLAUDE.md, at the root or in a folder) stays within 200 lines and 12 KiB, and is noted over 8 KiB;
//      the AGENTS.md files from the root down to a folder stay within 32 KiB together, where Codex stops
//      joining them. What does not fit moves to a page the file links, with when to read it.
//   9. Prose is written one sentence per line (guide/agreement/docs.md, "Lines and tables"): a line of prose
//      stays within 400 characters, and a row of a table, which cannot be broken, within 800, with a note of
//      how many rows pass the 500 a new row is written within. Front matter and
//      fenced code are not measured, and neither are the files of item 8, whose lines are counted, the license,
//      and a skill's assets, which are data.
//  10. Where guide/roadmap.md says how many rows of a stage's page stand at each status, the page's own
//      table says the same: the count is said twice, so it is held here.
// Hidden entries (any path segment starting with a dot) are ignored, as the indexer ignores them; the
// marketplace is the one hidden file this repository maintains by hand, so it is checked on its own.
//
// The indexer's own verdict, with the same parser and the same limits, comes from the skillcdn command:
// `npx @skillcdn/cli@latest check` in this directory (Node.js 24 or newer).

import { readdirSync, readFileSync, statSync } from "node:fs";
import { basename, dirname, join, relative, resolve, sep } from "node:path";
import { fileURLToPath } from "node:url";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const errors = [];
const toPosix = (path) => relative(root, path).split(sep).join("/");
const fail = (file, message) => errors.push(`${toPosix(file) || "."}: ${message}`);
const inside = (path, dir) => path === dir || path.startsWith(dir + sep);
const isDirectory = (path) => {
  try {
    return statSync(path).isDirectory();
  } catch {
    return false;
  }
};
const exists = (path) => {
  try {
    statSync(path);
    return true;
  } catch {
    return false;
  }
};

const MANIFEST_FILE = "SKILLCDN.md";
const NAME_RE = /^[a-z0-9]+(-[a-z0-9]+)*$/;
const LANGUAGE_TAG_RE = /^[a-z]{2,3}(-[A-Za-z0-9]{2,8}){0,3}$/;
const README_RE = /^readme\.(md|markdown|mdx)$/i;
const FRONT_MATTER_MAX = 16_384;
const MANIFEST_MAX = 262_144;
const DESCRIPTION_MAX = 1024;
// The first sentence of a description is what is read of it alone: an area's is the area's whole line wherever
// the pack's kinds of work are listed, and an agent decides from it whether a job has a skill there; a skill's is
// its row in the READMEs' tables, and the most of it a search result shows. Its bound is the one the format
// already gives it: `skillcdn catalog` holds a row to 200 characters and cuts what is longer (a search result
// keeps 160 of the description, SkillCDN 0.6.4). A sentence that lost its end and ran on into "Use when" is over
// it as well, wherever the two sentences together are.
const FIRST_SENTENCE_MAX = 200;
const SKILL_NAME_MAX = 64;
const SKILL_TITLE_MAX = 200;
const COMPATIBILITY_MAX = 500;
const REPO_NAME_MAX = 100;
const DOCUMENTS_MAX = 20;
const EXCLUDE_MAX = 100;
const INCLUDE_MAX = 20;
const TRANSLATIONS_MAX = 32;
// What SkillCDN refuses as text no reader sees (`hasForbiddenCodePoint` of @skillcdn/core, 0.9.0): C0 and C1
// controls (except tab, LF, CR), the separators of lines and paragraphs, the interlinear annotation marks, every
// character Unicode says a reader is shown nothing for (Default_Ignorable_Code_Point: the soft hyphen, the fillers,
// zero-width and directional marks, the BOM, the tag characters and the rest), and a variation selector that follows
// another or nothing.
// The ranges are built from code points on purpose: some editing tools decode escape sequences in source files, and
// an invisible character in this file is exactly what the check exists to catch. A property is named in words.
const cp = (n) => String.fromCodePoint(n);
const range = (a, b) => `${cp(a)}-${cp(b)}`;
const INVISIBLE_RE = new RegExp(
  `[${range(0x00, 0x08)}${cp(0x0b)}${cp(0x0c)}${range(0x0e, 0x1f)}${range(0x7f, 0x9f)}${range(0x2028, 0x2029)}${range(0xfff9, 0xfffb)}]` +
    String.raw`|(?!\p{Variation_Selector})\p{Default_Ignorable_Code_Point}|(?:^|\p{Variation_Selector})\p{Variation_Selector}`,
  "u",
);
const TEXT_RE = /\.(md|markdown|mdx|json|ya?ml|mjs|js|py|html|css|txt)$/i;
const MARKDOWN_RE = /\.(md|markdown|mdx)$/i;
const INCLUDABLE_RE = /\.(md|markdown|mdx|json)$/i;
const MEDIA_RE = /\.(mp4|mov|mkv|webm|wav|mp3|m4a|aac|flac|png|jpe?g|gif|webp|avif|bmp|ico|heic|tiff?|pdf|zip)$/i;
// The pack's own picture, named by the root manifest's `image` and shown by the explorer and
// the page of the address (AGENTS.md, rule 3). Kept small, since every clone and every page load carries it.
const PACK_PICTURE = "assets/banner.webp";
const PACK_PICTURE_MAX_BYTES = 200 * 1024;
// And the four pictures the pack is listed with in the directories of AI apps (guide/listing/README.md): SkillCDN's
// symbol as the package @skillcdn/brand gives it, three with the portable files, which go to a directory as one ZIP,
// and one of them again as the icon of the plugin's folder, which a directory reads by its path. The same bound holds
// each. The icon stands in a hidden folder, which the walk below leaves out, so it is measured on its own.
const LISTING_PLUGIN = "guide/listing/plugin";
const LISTING_PORTABLE = "guide/listing/chatgpt";
const LISTING_ICON = `${LISTING_PLUGIN}/.claude-plugin/icon.png`;
const LISTING_PICTURES = new Set(["icon.png", "logo.png", "logo-dark.png"].map((name) => `${LISTING_PORTABLE}/assets/${name}`));
const SECRET_RE = /(^|\/)(\.env(\..*)?|.*\.(pem|key|p12|pfx))$/;

function walk(dir, out = []) {
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    const path = join(dir, entry.name);
    if (entry.isSymbolicLink()) {
      fail(path, "symbolic links are not allowed");
    } else if (entry.name.startsWith(".") || entry.name === "node_modules") {
      // Hidden: never served, never checked.
    } else if (entry.isDirectory()) {
      walk(path, out);
    } else {
      out.push(path);
    }
  }
  return out;
}

// A quoted scalar as YAML reads it, so that a length is the one the indexer measures: a double-quoted value with
// its escapes resolved (JSON's escapes are the ones these files use), a single-quoted one with '' as one quote.
function unquote(value) {
  const v = value.trim();
  if (v.length > 1 && v.startsWith('"') && v.endsWith('"')) {
    try {
      return JSON.parse(v);
    } catch {
      return v.slice(1, -1);
    }
  }
  if (v.length > 1 && v.startsWith("'") && v.endsWith("'")) return v.slice(1, -1).replaceAll("''", "'");
  return v;
}

// The indexer reads front-matter with a real YAML parser. A plain (unquoted) scalar that YAML cannot parse
// is reported and the skill is not served: a colon followed by a space, or a value that starts with an
// indicator character. A space followed by a hash opens a comment, and the value is served cut there.
function checkPlainScalar(file, key, raw) {
  const v = raw.trim();
  if (!v) return;
  const q = v[0];
  const quoted = q === '"' || q === "'";
  // The line's own test lets a selector pass after the space or the quote before a value; the indexer reads the
  // value, which the selector then opens.
  if (/^\p{Variation_Selector}/u.test(quoted ? v.slice(1) : v)) fail(file, `${key}: a value cannot open with a variation selector`);
  if (quoted) {
    if (v.length < 2 || !v.endsWith(q)) fail(file, `${key}: unbalanced quotes`);
    return;
  }
  if (/[[\]{}&*!|>%@`]/.test(q)) fail(file, `${key}: a value starting with "${q}" must be quoted`);
  if (v.includes(": ") || v.endsWith(":")) fail(file, `${key}: a plain value cannot contain ": " (rephrase or quote it); the indexer would skip the file and say so`);
  if (v.includes(" #")) fail(file, `${key}: a plain value cannot contain " #" (quote it); YAML reads the rest of the line as a comment`);
}

// Minimal front-matter reader: nested mappings by indentation, and sequences of scalars. This is
// deliberately not a YAML parser; manifests here keep their front-matter simple enough for one, and the
// indexer's failsafe-schema parser accepts the same subset. Returns null after reporting a line it cannot read.
function parseFrontMatter(text, file) {
  if (!text.startsWith("---\n")) {
    fail(file, "no front-matter (file must start with ---)");
    return null;
  }
  const end = text.indexOf("\n---", 4);
  if (end < 0) {
    fail(file, "unterminated front-matter");
    return null;
  }
  const block = text.slice(4, end);
  if (block.length > FRONT_MATTER_MAX) fail(file, `front-matter longer than ${FRONT_MATTER_MAX} characters`);
  const lines = block
    .split("\n")
    .filter((raw) => raw.trim() && !raw.trimStart().startsWith("#"))
    .map((raw) => ({ indent: raw.length - raw.trimStart().length, text: raw.trim() }));
  let index = 0;
  let broken = false;
  const cannotRead = (line) => {
    if (!broken) fail(file, `cannot read front-matter line: ${line.text}`);
    broken = true;
  };

  // Reads the block whose lines sit at `indent`, a sequence of scalars or a mapping, stopping at the
  // first line that sits further left.
  function readBlock(indent, path) {
    const first = lines[index];
    if (first.text.startsWith("- ")) {
      const items = [];
      while (index < lines.length && lines[index].indent === indent) {
        const line = lines[index];
        if (!line.text.startsWith("- ")) {
          cannotRead(line);
          return null;
        }
        const raw = line.text.slice(2);
        checkPlainScalar(file, `${path} item`, raw);
        items.push(unquote(raw));
        index += 1;
      }
      if (index < lines.length && lines[index].indent > indent) {
        cannotRead(lines[index]);
        return null;
      }
      return items;
    }
    const mapping = {};
    while (index < lines.length && lines[index].indent === indent) {
      const line = lines[index];
      const m = /^([A-Za-z][\w-]*):(?:\s+(.*))?$/.exec(line.text);
      if (!m) {
        cannotRead(line);
        return null;
      }
      const [, key, value] = m;
      const keyPath = path ? `${path}.${key}` : key;
      if (key in mapping) fail(file, `duplicate front-matter key: ${keyPath}`);
      index += 1;
      if (value !== undefined && value !== "") {
        checkPlainScalar(file, keyPath, value);
        mapping[key] = unquote(value);
      } else if (index < lines.length && lines[index].indent > indent) {
        const nested = readBlock(lines[index].indent, keyPath);
        if (nested === null) return null;
        mapping[key] = nested;
      } else {
        mapping[key] = "";
      }
    }
    if (index < lines.length && lines[index].indent > indent) {
      cannotRead(lines[index]);
      return null;
    }
    return mapping;
  }

  if (lines.length === 0) return { fields: {}, body: text.slice(end + 4) };
  if (lines[0].indent !== 0) {
    cannotRead(lines[0]);
    return null;
  }
  const fields = readBlock(0, "");
  return fields === null ? null : { fields, body: text.slice(end + 4) };
}

const isMapping = (value) => typeof value === "object" && value !== null && !Array.isArray(value);

// The first sentence of a description, as SkillCDN reads it for a row of `skillcdn catalog` and a line of the
// pack's kinds (`firstSentence` of @skillcdn/core, 0.6.4): it ends at a mark followed by a space and a capital,
// a digit, a quote, a parenthesis or a letter of a script that has no capitals, at a full-width mark, or at the
// end, so that a mark inside a name or a version ends nothing. The full-width marks are built from code points.
const SENTENCE_END_RE = new RegExp(`[.!?](?=\\s+["'(\\p{Lu}\\p{N}\\p{Lo}]|\\s*$)|[${cp(0x3002)}${cp(0xff01)}${cp(0xff1f)}]`, "u");
function firstSentence(description) {
  const flat = description.replaceAll(/\s+/g, " ").trim();
  const end = SENTENCE_END_RE.exec(flat);
  return end === null ? flat : flat.slice(0, end.index + 1);
}

function checkDescription(file, description) {
  if (typeof description !== "string" || !description.trim()) fail(file, "front-matter needs a `description`");
  else if (description.length > DESCRIPTION_MAX) fail(file, `description longer than ${DESCRIPTION_MAX} characters`);
}

// `translations`: a language tag to the fields people see in that language. `rules` says which fields a
// translation may carry and how long each may be.
function checkTranslations(file, value, rules) {
  if (value === undefined) return;
  if (!isMapping(value)) {
    fail(file, "`translations` must be a mapping from language tags");
    return;
  }
  const tags = Object.keys(value);
  if (tags.length > TRANSLATIONS_MAX) fail(file, `more than ${TRANSLATIONS_MAX} translations`);
  for (const tag of tags) {
    if (!LANGUAGE_TAG_RE.test(tag)) fail(file, `translations: "${tag}" is not a language tag such as ko or pt-BR`);
    const entry = value[tag];
    if (!isMapping(entry)) {
      fail(file, `translations.${tag}: must be a mapping with ${Object.keys(rules).join(" and ")}`);
      continue;
    }
    let usable = 0;
    for (const [field, max] of Object.entries(rules)) {
      const text = entry[field];
      if (text === undefined) continue;
      if (typeof text !== "string" || !text) fail(file, `translations.${tag}.${field}: must be text`);
      else if (text.length > max) fail(file, `translations.${tag}.${field}: longer than ${max} characters`);
      else usable += 1;
    }
    if (usable === 0) fail(file, `translations.${tag}: translates nothing; expected ${Object.keys(rules).join(" or ")}`);
  }
}

// A path a manifest names, relative to its own directory: no absolute path, drive, backslash or `..`.
// Returns the cleaned path, or null after reporting.
function manifestPath(file, key, entry) {
  const clean = String(entry).trim().replace(/\/+$/, "");
  if (clean === "" || clean.startsWith("/") || clean.includes("\\") || /^[A-Za-z]:/.test(clean) || clean.split("/").includes("..")) {
    fail(file, `${key}: must be a relative path inside the manifest's directory: ${entry}`);
    return null;
  }
  return clean;
}

// A repository manifest (the root's or an area's). Returns its directory, its description, the absolute
// paths of the document directories it declares (or the default `docs` next to it, when that exists), and
// the absolute paths it excludes.
function checkManifest(file) {
  const dir = dirname(file);
  const result = { dir, documentDirs: [], excluded: [] };
  const text = readFileSync(file, "utf8");
  if (text.length > MANIFEST_MAX) fail(file, `manifest longer than ${MANIFEST_MAX} characters`);
  const parsed = parseFrontMatter(text, file);
  if (!parsed) return result;
  const { fields, body } = parsed;
  result.description = fields.description;
  if (typeof fields.name === "string" && fields.name.length > REPO_NAME_MAX) fail(file, `name longer than ${REPO_NAME_MAX} characters`);
  checkDescription(file, fields.description);
  if (fields.language !== undefined && !LANGUAGE_TAG_RE.test(fields.language)) fail(file, `language: "${fields.language}" is not a language tag such as en or pt-BR`);
  checkTranslations(file, fields.translations, { name: REPO_NAME_MAX, description: DESCRIPTION_MAX });
  if (!/^\s*# /.test(body)) fail(file, "body should start with a level-one heading: the rules for the skills below it");

  if (fields.documents === undefined) {
    const dflt = join(dir, "docs");
    if (isDirectory(dflt)) result.documentDirs.push(dflt);
  } else if (!Array.isArray(fields.documents)) {
    fail(file, "`documents` must be a sequence of directories");
  } else {
    if (fields.documents.length > DOCUMENTS_MAX) fail(file, `more than ${DOCUMENTS_MAX} document directories`);
    for (const entry of fields.documents) {
      const clean = manifestPath(file, "documents", entry);
      if (clean === null) continue;
      const abs = resolve(dir, clean);
      if (!isDirectory(abs)) fail(file, `documents entry is not a directory (the indexer would report it): ${entry}`);
      else result.documentDirs.push(abs);
    }
  }

  if (fields.exclude !== undefined) {
    if (!Array.isArray(fields.exclude)) {
      fail(file, "`exclude` must be a sequence of file or directory paths");
    } else {
      if (fields.exclude.length > EXCLUDE_MAX) fail(file, `more than ${EXCLUDE_MAX} excluded paths`);
      for (const entry of fields.exclude) {
        if (/[*?[\]{}]/.test(entry) || String(entry).startsWith("!")) {
          fail(file, `exclude: no globs or negation, only exact files or subtrees: ${entry}`);
          continue;
        }
        const clean = manifestPath(file, "exclude", entry);
        if (clean === null) continue;
        const abs = resolve(dir, clean);
        if (!exists(abs)) fail(file, `exclude: no such path (a typo would withhold nothing): ${entry}`);
        else result.excluded.push(abs);
      }
    }
  }
  return result;
}

// What SkillCDN adds under `skillcdn`: the files that come with the skill, and the translations.
function checkSkillcdnBlock(file, value) {
  if (value === undefined) return;
  if (!isMapping(value)) {
    fail(file, "`skillcdn` must be a mapping");
    return;
  }
  const dir = dirname(file);
  const include = value.include ?? [];
  if (!Array.isArray(include)) {
    fail(file, "`skillcdn.include` must be a sequence of file paths");
  } else {
    if (include.length > INCLUDE_MAX) fail(file, `skillcdn.include: more than ${INCLUDE_MAX} files`);
    for (const entry of include) {
      // A plain relative path names one of the skill's own files. A path from the repository root (a leading
      // `/`, as a link is written) names a shared page: a document of the repository or of the skill's own
      // area, which the indexer inlines with the skill on every mount (the spec's shared pages, ADR-0044).
      const shared = typeof entry === "string" && entry.startsWith("/");
      const segments = typeof entry === "string" ? entry.slice(shared ? 1 : 0).split("/") : [""];
      const abs = shared ? resolve(root, entry.slice(1)) : resolve(dir, String(entry));
      if (typeof entry !== "string" || entry.includes("\\") || segments.some((s) => s === "" || s === "." || s === ".." || s.startsWith("."))) {
        fail(file, `skillcdn.include: a plain relative path inside the skill, or a shared page from the repository root (\`/docs/<family>/<topic>.md\`): ${entry}`);
      } else if (!INCLUDABLE_RE.test(entry) || /(^|\/)SKILL\.md$/.test(entry)) {
        fail(file, `skillcdn.include: only a Markdown or JSON file can come with the skill: ${entry}`);
      } else if (shared && (!sharedDocumentDirs(dir).some((d) => inside(abs, d)) || isExcluded(abs) || skillDirs.some((d) => inside(abs, d)))) {
        fail(file, `skillcdn.include: a shared page is a document under docs/ of the repository or of the skill's own area; the indexer drops anything else: ${entry}`);
      } else if (!exists(abs)) {
        fail(file, `skillcdn.include: no such file: ${entry}`);
      }
    }
  }
  checkTranslations(file, value.translations, { title: SKILL_TITLE_MAX, description: DESCRIPTION_MAX });
}

function checkSkill(file, text) {
  if (text.length > MANIFEST_MAX) fail(file, `manifest longer than ${MANIFEST_MAX} characters`);
  const parsed = parseFrontMatter(text, file);
  if (!parsed) return;
  const { fields, body } = parsed;
  const { name } = fields;
  if (typeof name !== "string" || !name) {
    fail(file, "front-matter needs a `name`");
  } else {
    if (name.length > SKILL_NAME_MAX) fail(file, `name longer than ${SKILL_NAME_MAX} characters`);
    if (!NAME_RE.test(name)) fail(file, `name must be lowercase letters, digits and single hyphens: ${name}`);
    const dir = dirname(file);
    if (dir !== root && name !== basename(dir)) fail(file, `name "${name}" differs from its directory`);
  }
  checkDescription(file, fields.description);
  const jobs = typeof fields.description === "string" ? firstSentence(fields.description) : "";
  if (jobs.length > FIRST_SENTENCE_MAX) {
    fail(
      file,
      `description: the first sentence is ${jobs.length} characters, over the ${FIRST_SENTENCE_MAX} of a row of the READMEs' tables; say what comes out from what, and move how it is made after the sentence that begins "Use when"`,
    );
  }
  // The indexer ignores a `compatibility` it cannot take (the Agent Skills limit), and says so only in its own check.
  const { compatibility } = fields;
  if (compatibility !== undefined && (typeof compatibility !== "string" || !compatibility.trim() || compatibility.length > COMPATIBILITY_MAX)) {
    fail(file, `compatibility: 1 to ${COMPATIBILITY_MAX} characters of text; the indexer ignores anything else`);
  }
  checkSkillcdnBlock(file, fields.skillcdn);
  if (!/^\s*# /.test(body)) fail(file, "body should start with a level-one heading");
}

// A character that compatibility normalization (NFKC) turns into another. A host may normalize a skill before its
// model reads it (Claude Code does, for a skill taken through the skills extension, 2026-12), and then a circled
// number reads as a digit and a range in a pattern ends elsewhere. Such a character names its code point on the
// same line of Markdown (the circled one, U+2460), and is an escape in code and data. The ellipsis becomes three
// dots, and a modern Hangul letter the same letter of another block, so both are left alone; that a model reads
// the jamo alike was not tested. The rule reads a character at a time: letters that join only in sequence are not seen.
const nfkcKept = (c) => c === cp(0x2026) || (c >= cp(0x3131) && c <= cp(0x3163));
function nfkcUnnamed(line, markdown) {
  for (const c of line) {
    if (c.normalize("NFKC") === c || nfkcKept(c)) continue;
    const point = `U+${c.codePointAt(0).toString(16).toUpperCase().padStart(4, "0")}`;
    if (!markdown || !line.toUpperCase().includes(point)) return point;
  }
  return null;
}

function checkText(file, text) {
  const markdown = MARKDOWN_RE.test(file);
  text.split("\n").forEach((line, i) => {
    if (INVISIBLE_RE.test(line)) fail(file, `line ${i + 1}: control or invisible character`);
    if (line.endsWith("\r")) fail(file, `line ${i + 1}: CRLF line ending`);
    const point = nfkcUnnamed(line, markdown);
    if (point) {
      fail(file, `line ${i + 1}: ${point} becomes another character under NFKC; ${markdown ? "name its code point on the line" : "write it as an escape"}`);
    }
  });
}

// The nearest ancestor directory that holds a SKILL.md, or null when the file is not inside a skill.
function skillRootOf(file) {
  let dir = dirname(file);
  for (;;) {
    if (exists(join(dir, "SKILL.md"))) return dir;
    if (dir === root) return null;
    dir = dirname(dir);
  }
}

function listedIn(catalog, needle) {
  try {
    return readFileSync(catalog, "utf8").includes(needle);
  } catch {
    return false;
  }
}

// 9. One sentence per line. A line break inside a paragraph is a space to every reader of Markdown, so a page
// renders as it did; a search answers with the sentence, an edit quotes one sentence and a diff shows the one
// that changed. The bounds are SkillCDN's own for its documents (its scripts/check-doc-lines.mjs, which also
// breaks paragraphs that were written long, with a Markdown parser this script does not have).
const PROSE_LINE_MAX = 400;
const TABLE_ROW_MAX = 800;
// A row a search returns whole is quoted or left out whole: a new row is written within this, and the rows past it
// are counted in a note, which the count of a page rewritten brings down.
const TABLE_ROW_AIM = 500;
const longRows = new Map();
const LINES_LEFT_OUT_RE = /(^|\/)(AGENTS|AGENTS\.override|CLAUDE|LICENSE)\.md$|\/assets\//;
// Without a parser: front matter is the block between the first line's `---` and the next, a fence opens and
// closes on a run of one marker wherever it is indented, a row is a line that begins with a bar, and every
// other line is prose, a heading and an item of a list among it.
function checkLineLengths(file, text) {
  const lines = text.split("\n");
  let i = 0;
  if (lines[0]?.trimEnd() === "---") {
    i = 1;
    while (i < lines.length && !/^(---|\.\.\.)\s*$/.test(lines[i])) i += 1;
    i += 1;
  }
  let fence;
  for (; i < lines.length; i += 1) {
    const line = lines[i];
    const opening = /^[ \t>]*(`{3,}|~{3,})/.exec(line);
    if (fence) {
      if (opening && opening[1][0] === fence[0] && opening[1].length >= fence.length && !line.slice(opening[0].length).trim()) fence = undefined;
      continue;
    }
    if (opening) {
      fence = opening[1];
      continue;
    }
    const characters = [...line].length;
    if (/^[ \t>]*\|/.test(line)) {
      if (characters > TABLE_ROW_MAX) {
        fail(file, `line ${i + 1}: a table row of ${characters} characters, over the ${TABLE_ROW_MAX} allowed; a cell keeps a clause, and the rest stands under the table in a list keyed by the row`);
      } else if (characters > TABLE_ROW_AIM) longRows.set(file, (longRows.get(file) ?? 0) + 1);
    } else if (characters > PROSE_LINE_MAX) {
      fail(file, `line ${i + 1}: ${characters} characters of prose, over the ${PROSE_LINE_MAX} allowed; write one sentence per line, and break a longer sentence where a clause ends`);
    }
  }
}

// The layout: every manifest, every skill, and what an agent can reach through the mount.

const rootManifest = join(root, MANIFEST_FILE);
if (!exists(rootManifest)) fail(rootManifest, "missing: a repository in the SkillCDN Format has a SKILLCDN.md at its root");
const files = walk(root);
const manifestFiles = files.filter((f) => basename(f) === MANIFEST_FILE);
const manifests = manifestFiles.map(checkManifest);
const areaDirs = manifests.map((m) => m.dir).filter((d) => d !== root);
const documentDirs = manifests.flatMap((m) => m.documentDirs);
const excluded = manifests.flatMap((m) => m.excluded);
const skillDirs = files.filter((f) => basename(f) === "SKILL.md").map(dirname);
const rootReadme = join(root, "README.md");
const jobsIndex = join(root, "docs", "pack", "jobs.md");

const isExcluded = (abs) => excluded.some((e) => inside(abs, e));
// Discoverable through browse_repo and search_repo: the manifests, the skills and the declared document directories.
const isDiscoverable = (abs) =>
  !isExcluded(abs) && (manifestFiles.includes(abs) || skillDirs.some((d) => inside(abs, d)) || documentDirs.some((d) => inside(abs, d)));
// A folder is exposed when it is the root, holds a manifest, or lies on the path to a skill or a document.
const isExposedDir = (dir) =>
  !isExcluded(dir) &&
  (dir === root || manifests.some((m) => m.dir === dir) || skillDirs.some((d) => inside(d, dir)) || documentDirs.some((d) => inside(d, dir) || inside(dir, d)));
// The README of an exposed folder is readable on demand, as an optional overview.
const isOverview = (abs) => README_RE.test(basename(abs)) && isExposedDir(dirname(abs));
const isReachable = (abs) => isDiscoverable(abs) || isOverview(abs) || (isDirectory(abs) && isExposedDir(abs));

// The document directories a skill may include a page from: the repository's and its own area's, which the
// indexer inlines with the skill (a sibling area's page it drops). A link may go into any document directory;
// a skill mounted alone, installed as a plugin or copied says in its Requirements where its pages are, and a
// link into another area's documents is noted at the end of the run, as the indexer's check prints shared pages.
const sharedDocumentDirs = (skillRoot) =>
  manifests.filter((m) => m.dir === root || inside(skillRoot, m.dir)).flatMap((m) => m.documentDirs);
const crossAreaLinks = [];

// A fenced code block is code, not links, for the indexer as for a renderer: a template of a file another
// repository holds shows its links there. The fence closes on a run of the same marker at least as long.
function withoutFencedCode(text) {
  let fence;
  return text
    .split("\n")
    .map((line) => {
      const opening = /^ {0,3}(`{3,}|~{3,})/.exec(line);
      if (fence) {
        if (opening && opening[1][0] === fence[0] && opening[1].length >= fence.length && !line.slice(opening[0].length).trim()) fence = undefined;
        return "";
      }
      if (opening) {
        fence = opening[1];
        return "";
      }
      return line;
    })
    .join("\n");
}

function checkLinks(file, text) {
  const dir = dirname(file);
  const skillRoot = skillRootOf(file);
  // A manifest or a document under a declared directory is read through the mount, where only what is
  // served can be followed. READMEs and guide pages are for the git host and may link anywhere inside.
  const servedDocument = !skillRoot && isDiscoverable(file);
  const re = /\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)/g;
  for (const m of withoutFencedCode(text).matchAll(re)) {
    const target = m[1];
    if (/^([a-z][a-z0-9+.-]*:|#)/i.test(target)) continue;
    const path = target.split("#")[0];
    if (!path) continue;
    // A leading `/` means the repository root, for the indexer and for the git host alike.
    const decoded = decodeURIComponent(path);
    const abs = decoded.startsWith("/") ? resolve(root, decoded.slice(1)) : resolve(dir, decoded);
    if (!inside(abs, root)) {
      fail(file, `link escapes the repository: ${target}`);
    } else if (skillRoot && !inside(abs, skillRoot) && !documentDirs.some((d) => inside(abs, d)) && !skillDirs.some((d) => inside(abs, d))) {
      // A skill may be mounted alone: its workflow and rules stay inside its directory. From outside it links
      // documents, from any area, by the phase that reads them, and another skill of the pack it runs before or
      // after itself, which the format takes as that skill's own file, its rules not applying to this one.
      fail(file, `link leaves the skill, the document directories (docs/ of the repository or of any area) and the pack's other skills: ${target}`);
    } else if (skillRoot && !inside(abs, skillRoot) && exists(abs) && !skillDirs.some((d) => inside(abs, d)) && !sharedDocumentDirs(skillRoot).some((d) => inside(abs, d))) {
      // A page of another area's documents: read through the repository connection only, never included.
      crossAreaLinks.push(`${toPosix(file)} -> ${target}`);
    } else if (servedDocument && !isReachable(abs)) {
      fail(file, `link leaves what an agent can reach through the mount (skills, manifests, document directories, the README of a served folder): ${target}`);
    } else if (!exists(abs)) {
      fail(file, `broken link: ${target}`);
    }
  }
}

for (const file of files) {
  const rel = toPosix(file);
  if (MEDIA_RE.test(rel)) {
    if (rel !== PACK_PICTURE && !LISTING_PICTURES.has(rel)) {
      fail(file, `rendered media and images must not be committed (but the pack's own picture, ${PACK_PICTURE}, the listing's three under ${LISTING_PORTABLE}/assets and its icon, ${LISTING_ICON})`);
    } else if (statSync(file).size > PACK_PICTURE_MAX_BYTES) {
      fail(file, `${rel === PACK_PICTURE ? "the pack's picture" : "a picture of the listing"} must be at most ${PACK_PICTURE_MAX_BYTES / 1024} KiB`);
    }
  }
  if (SECRET_RE.test(rel)) fail(file, "looks like a secret or environment file");
  if (!TEXT_RE.test(rel)) continue;
  const text = readFileSync(file, "utf8");
  checkText(file, text);
  if (MARKDOWN_RE.test(rel)) checkLinks(file, text);
  if (MARKDOWN_RE.test(rel) && !LINES_LEFT_OUT_RE.test(`/${rel}`)) checkLineLengths(file, text);
  if (rel.endsWith("SKILL.md")) checkSkill(file, text);
  if (rel.endsWith(".json")) {
    try {
      JSON.parse(text);
    } catch (e) {
      fail(file, `invalid JSON: ${e.message}`);
    }
  }
}

// Placement: every skill at <area>/skills/<name>, under an area manifest; nothing under a root skills/.
for (const skillDir of skillDirs) {
  const parent = dirname(skillDir);
  if (basename(parent) !== "skills" || !areaDirs.includes(dirname(parent))) fail(skillDir, "a skill lives at <area>/skills/<name>, under an area with a SKILLCDN.md");
  if (isExcluded(skillDir)) fail(skillDir, "skill inside an excluded path would not be served");
}
if (isDirectory(join(root, "skills"))) fail(join(root, "skills"), "skills live under an area: <area>/skills/<name>");

// Catalogs: areas and their skills, then document sets.
const areaSkillCount = (area) => skillDirs.filter((d) => dirname(d) === join(area, "skills")).length;
for (const area of areaDirs) {
  const name = basename(area);
  if (dirname(area) !== root) fail(area, "an area is a directory at the repository root");
  if (!NAME_RE.test(name)) fail(area, `area directory must be lowercase letters, digits and single hyphens: ${name}`);
  if (!exists(join(area, "README.md"))) fail(area, "area without a README.md catalog");
  if (!listedIn(rootReadme, `](${name}/)`)) fail(area, "area without a row that links it in the root README.md");
  const skills = join(area, "skills");
  if (!isDirectory(skills)) continue;
  // The area's line in a listing of the pack's kinds of work. A description that is missing or blank is
  // reported with its manifest; an area with no skill yet has no line to hold.
  const { description } = manifests.find((m) => m.dir === area);
  const jobs = typeof description === "string" && areaSkillCount(area) > 0 ? firstSentence(description) : "";
  if (jobs.length > FIRST_SENTENCE_MAX) {
    fail(
      join(area, MANIFEST_FILE),
      `description: the first sentence is ${jobs.length} characters, over the ${FIRST_SENTENCE_MAX} an area's line in a listing holds; name the kinds of work the area's skills do today rather than each skill, and end the sentence before "Use when"`,
    );
  }
  for (const entry of readdirSync(skills, { withFileTypes: true })) {
    if (!entry.isDirectory() || entry.name.startsWith(".")) continue;
    const item = join(skills, entry.name);
    if (!exists(join(item, "SKILL.md"))) fail(item, "skill directory without SKILL.md");
    if (!listedIn(join(area, "README.md"), `${entry.name}/`)) fail(item, `skill not listed in ${toPosix(area)}/README.md`);
    if (exists(jobsIndex) && !listedIn(jobsIndex, `${entry.name}/`)) fail(item, "skill has no section in docs/pack/jobs.md, the jobs index");
  }
}
let documentSets = 0;
for (const dir of documentDirs) {
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    if (!entry.isDirectory() || entry.name.startsWith(".")) continue;
    documentSets += 1;
    const item = join(dir, entry.name);
    if (!listedIn(join(dir, "README.md"), `${entry.name}/`)) fail(item, `document set not listed in ${toPosix(dir)}/README.md`);
  }
}

// What the walk leaves out is committed all the same: a picture in a hidden folder is refused as anywhere
// else, but for the listing's icon, which is held to the same bound. `.data` is the ignored folder of a local run.
function hiddenMedia(dir, inHidden = false, out = []) {
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    if ([".git", ".data", "node_modules"].includes(entry.name) || entry.isSymbolicLink()) continue;
    const path = join(dir, entry.name);
    const hidden = inHidden || entry.name.startsWith(".");
    if (entry.isDirectory()) hiddenMedia(path, hidden, out);
    else if (hidden && MEDIA_RE.test(entry.name)) out.push(path);
  }
  return out;
}
for (const file of hiddenMedia(root)) {
  if (toPosix(file) !== LISTING_ICON) fail(file, `rendered media and images must not be committed (the listing's icon is ${LISTING_ICON})`);
  else if (statSync(file).size > PACK_PICTURE_MAX_BYTES) fail(file, `a picture of the listing must be at most ${PACK_PICTURE_MAX_BYTES / 1024} KiB`);
}

// The Claude Code marketplace: one plugin per area with skills, named after the area, sourcing its folder; and the
// pack's own plugin, its connection, under the name its own manifest gives it.
function checkMarketplace() {
  const file = join(root, ".claude-plugin", "marketplace.json");
  if (!exists(file)) {
    fail(file, "missing: one Claude Code plugin per area with skills");
    return;
  }
  const text = readFileSync(file, "utf8");
  checkText(file, text);
  let data;
  try {
    data = JSON.parse(text);
  } catch (e) {
    fail(file, `invalid JSON: ${e.message}`);
    return;
  }
  if (!isMapping(data)) {
    fail(file, "must be an object with name, owner and plugins");
    return;
  }
  if (typeof data.name !== "string" || !NAME_RE.test(data.name)) fail(file, "name must be lowercase letters, digits and single hyphens");
  if (!isMapping(data.owner) || typeof data.owner.name !== "string" || !data.owner.name) fail(file, "owner.name is required");
  if (!Array.isArray(data.plugins)) {
    fail(file, "`plugins` must be an array");
    return;
  }
  const listed = new Set();
  const listing = resolve(root, LISTING_PLUGIN);
  let listingListed = false;
  for (const plugin of data.plugins) {
    if (!isMapping(plugin)) {
      fail(file, "each plugin is an object with name and source");
      continue;
    }
    const label = typeof plugin.name === "string" ? plugin.name : "?";
    if (typeof plugin.name !== "string" || !NAME_RE.test(plugin.name)) fail(file, `plugin "${label}": name must be lowercase letters, digits and single hyphens`);
    if (typeof plugin.source !== "string" || !plugin.source.startsWith("./")) {
      fail(file, `plugin "${label}": source must be a relative path such as ./marketing`);
      continue;
    }
    const abs = resolve(root, plugin.source);
    if (abs === listing) {
      let own;
      try {
        own = JSON.parse(readFileSync(join(listing, ".claude-plugin", "plugin.json"), "utf8")).name;
      } catch {
        fail(file, `plugin "${label}": ${LISTING_PLUGIN}/.claude-plugin/plugin.json is missing or is not JSON; without the listing, take the entry out`);
        continue;
      }
      if (plugin.name !== own) fail(file, `plugin "${label}": name differs from the one its own manifest gives it, ${own}`);
      if (listingListed) fail(file, `plugin "${label}": the pack's own plugin listed twice`);
      listingListed = true;
      continue;
    }
    if (!areaDirs.includes(abs)) {
      fail(file, `plugin "${label}": source is neither an area (a root directory with a SKILLCDN.md) nor the pack's own plugin (./${LISTING_PLUGIN}): ${plugin.source}`);
      continue;
    }
    if (plugin.name !== basename(abs)) fail(file, `plugin "${label}": name differs from its area directory ${basename(abs)}`);
    if (listed.has(abs)) fail(file, `plugin "${label}": area listed twice`);
    listed.add(abs);
    if (areaSkillCount(abs) === 0) fail(file, `plugin "${label}": the area has no skills yet; add the entry with its first skill`);
  }
  for (const area of areaDirs) {
    if (areaSkillCount(area) > 0 && !listed.has(area)) fail(file, `area with skills is not a plugin: ${toPosix(area)}`);
  }
  if (exists(listing) && !listingListed) fail(file, `the pack's own plugin is not listed: ./${LISTING_PLUGIN}`);
}
checkMarketplace();

// 8. The files an agent is handed whole, kept short enough to be read and followed.
const AGENT_FILES = new Set(["AGENTS.md", "AGENTS.override.md", "CLAUDE.md"]);
const AGENT_FILE_NOTE_BYTES = 8 * 1024;
const AGENT_FILE_MAX_BYTES = 12 * 1024;
const AGENT_FILE_MAX_LINES = 200;
const AGENT_CHAIN_MAX_BYTES = 32 * 1024;
const agentFileNotes = [];
const agentFileSizes = new Map();
for (const file of files.filter((f) => AGENT_FILES.has(basename(f)))) {
  const text = readFileSync(file, "utf8");
  const bytes = Buffer.byteLength(text);
  const lines = text.replace(/\n$/, "").split("\n").length;
  agentFileSizes.set(file, bytes);
  const move = "move a part to a page it links, with when to read it (guide/agreement/docs.md)";
  if (bytes > AGENT_FILE_MAX_BYTES) fail(file, `${bytes} bytes, over the ${AGENT_FILE_MAX_BYTES} a file handed to every session may hold; ${move}`);
  else if (bytes > AGENT_FILE_NOTE_BYTES) agentFileNotes.push(`${toPosix(file)}: ${bytes} bytes, over the ${AGENT_FILE_NOTE_BYTES} it should stay under; ${move}`);
  if (lines > AGENT_FILE_MAX_LINES) fail(file, `${lines} lines, over the ${AGENT_FILE_MAX_LINES} allowed; ${move}`);
}
for (const file of agentFileSizes.keys()) {
  if (basename(file) !== "AGENTS.md") continue;
  let total = 0;
  for (let dir = dirname(file); ; dir = dirname(dir)) {
    total += agentFileSizes.get(join(dir, "AGENTS.md")) ?? 0;
    if (dir === root || !inside(dir, root)) break;
  }
  if (total > AGENT_CHAIN_MAX_BYTES) fail(file, `${total} bytes with the AGENTS.md of the folders above it, over the ${AGENT_CHAIN_MAX_BYTES} read together`);
}

const ROADMAP_STATUSES = ["done", "next", "candidate"];
const roadmapIndex = join(root, "guide", "roadmap.md");
if (exists(roadmapIndex)) {
  for (const stage of readFileSync(roadmapIndex, "utf8").matchAll(/^\[[^\]]*\]\((roadmap\/[^)\s]+)\): (\d+ (?:done|next|candidate)[^.\n]*)/gm)) {
    const page = join(root, "guide", stage[1]);
    if (!exists(page)) continue;
    const rows = {};
    for (const line of readFileSync(page, "utf8").split("\n")) {
      if (!line.startsWith("|")) continue;
      const status = line.trim().replace(/\|$/, "").split("|").at(-1).trim();
      if (ROADMAP_STATUSES.includes(status)) rows[status] = (rows[status] ?? 0) + 1;
    }
    const said = {};
    for (const count of stage[2].matchAll(/(\d+) (done|next|candidate)/g)) said[count[2]] = Number(count[1]);
    for (const status of ROADMAP_STATUSES) {
      if ((said[status] ?? 0) !== (rows[status] ?? 0)) fail(roadmapIndex, `${stage[1]} has ${rows[status] ?? 0} row(s) ${status}, and this page says ${said[status] ?? 0}`);
    }
  }
}

if (errors.length) {
  console.error(`${errors.length} problem(s):\n${errors.map((e) => `  - ${e}`).join("\n")}`);
  process.exit(1);
}
if (crossAreaLinks.length) {
  console.log(`note: ${crossAreaLinks.length} link(s) from a skill into another area's documents, read through the repository connection only:\n${crossAreaLinks.map((l) => `  - ${l}`).join("\n")}`);
}
if (agentFileNotes.length) console.log(`note: a file handed to every session is growing long:\n${agentFileNotes.map((l) => `  - ${l}`).join("\n")}`);
if (longRows.size) {
  const rows = [...longRows.values()].reduce((sum, n) => sum + n, 0);
  console.log(`note: ${rows} table row(s) in ${longRows.size} file(s) pass the ${TABLE_ROW_AIM} characters a new row is written within; a page rewritten brings its own under it`);
}
console.log(`ok: ${areaDirs.length} area(s), ${skillDirs.length} skill(s), ${documentSets} document set(s), ${files.length} file(s) checked`);
