// Holds guide/listing/plugin, what the pack is listed with in the directories of AI apps, to what
// those directories take: the two manifests say the same, the words are within the directories'
// limits and name no price, the review cases are as many as a review asks for and name tools the
// pack's address has and skills the pack holds, the pictures the manifests name are square PNGs,
// the icon of a size a directory takes, and the repository's marketplace lists the plugin under
// its own name. A directory's own validation, at its portal, is the last word; this keeps an edit
// from breaking what is known of it.
//
//     node --test guide/listing/listing.test.mjs        (from the repository's root; Node.js 24)
import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { test } from "node:test";

const ROOT = "guide/listing/plugin";
const ADDRESS = "https://skillcdn.ai/gh/skillcdn/skills";
const TOOLS = ["browse_repo", "search_repo", "load_skill", "read_repo_file"];
// The pictures of the listing, SkillCDN's symbol as @skillcdn/brand gives it: the three the check allows here (AGENTS.md, rule 3).
const PICTURES = ["./assets/icon.png", "./assets/logo.png", "./assets/logo-dark.png"];

const read = (file) => readFileSync(file, "utf8").replace(/\r\n/g, "\n");
const json = (file) => JSON.parse(read(join(ROOT, file)));
const length = (text) => [...text].length;

const portable = json("plugin.json");
const claude = json(".claude-plugin/plugin.json");
const openai = portable.extensions["com.openai"];
const face = openai.interface;

test("the portable manifest holds the keys its schema allows and names itself as the schema asks", () => {
  const allowed = ["$schema", "name", "version", "description", "author", "homepage", "repository", "license", "keywords", "extensions"];
  assert.deepEqual(Object.keys(portable).filter((key) => !allowed.includes(key)), []);
  assert.equal(portable.$schema, "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json");
  assert.match(portable.name, /^[a-z0-9]+(-[a-z0-9]+)*$/);
  assert.ok(portable.name.length <= 64);
  assert.match(portable.version, /^\d+\.\d+\.\d+$/);
  assert.ok(length(portable.description) <= 1024);
  assert.ok(portable.keywords.length <= 25);
  assert.deepEqual(Object.keys(portable.author).filter((key) => !["name", "email", "url"].includes(key)), []);
});

test("the two manifests say the same of the plugin", () => {
  for (const key of ["name", "version", "description", "author", "homepage", "repository", "license", "keywords"]) {
    assert.deepEqual(claude[key], portable[key], key);
  }
  assert.equal(claude.displayName, face.displayName);
  assert.equal(claude.supportUrl, face.supportURL);
  assert.equal(claude.privacyPolicyUrl, face.privacyPolicyURL);
  assert.equal(claude.termsOfServiceUrl, face.termsOfServiceURL);
});

test("the words are within what the directories take", () => {
  assert.ok(length(face.displayName) <= 30, "the name, at most 30");
  assert.ok(length(face.shortDescription) <= 30, "the subtitle, at most 30");
  // 4,000 at one directory; 2,000 at the other, whose form is given the same text and may count a line's end as two.
  const long = length(face.longDescription) + (face.longDescription.match(/\n/g) ?? []).length;
  assert.ok(long <= 2000, `the description, at most 2,000 with each line's end counted twice: ${long}`);
  assert.ok(length(face.developerName) <= 80);
  assert.ok(face.capabilities.length <= 20);
  for (const capability of face.capabilities) assert.ok(length(capability) <= 120, capability);
  assert.ok(face.defaultPrompt.length <= 3);
  assert.equal(new Set(face.defaultPrompt).size, face.defaultPrompt.length);
  for (const prompt of face.defaultPrompt) {
    assert.ok(length(prompt) <= 128, prompt);
    assert.ok(!prompt.includes("\n") && !prompt.includes("@"), prompt);
  }
  for (const [locale, words] of Object.entries(openai.publication.translations)) {
    assert.ok(length(words.subtitle) <= 30, `${locale}: the subtitle, at most 30`);
    assert.ok(length(words.description) <= 4000, `${locale}: the description`);
  }
  for (const key of ["websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"]) {
    assert.match(face[key], /^https:\/\/[^\s@]+$/, key);
  }
  for (const key of ["documentationUrl", "supportUrl", "privacyPolicyUrl", "termsOfServiceUrl"]) {
    assert.match(claude[key], /^https:\/\/[^\s@]+$/, key);
  }
  // The one line of a connection at Claude, kept in the listing's own page.
  const line = /one line of a connection at Claude \| here: `([^`]+)`/.exec(read("guide/listing/README.md"))?.[1] ?? "";
  assert.ok(length(line) > length(face.shortDescription) && length(line) <= 200, `the one line, at most 200: ${length(line)}`);
});

test("the words name no price, and say that the connection only reads and that the AI does the work", () => {
  const said = [face.displayName, face.shortDescription, face.longDescription, portable.description, ...face.capabilities, ...face.defaultPrompt].join("\n");
  assert.doesNotMatch(said, /\b(free|pric(e|es|ing)|costs?|discounts?|trial|subscriptions?)\b/i);
  assert.doesNotMatch(face.displayName, /\b(MCP|plugin|server|official)\b/i);
  assert.match(face.longDescription, /read-only/);
  assert.match(face.longDescription, /no SkillCDN account and no sign-in/);
  assert.match(face.longDescription, /your AI reads them and does the work/);
  assert.match(face.longDescription, /until you say yes/);
});

test("a review is given five cases that pass and three that do not, each naming the pack's own tools", () => {
  const { positive, negative } = openai.review.test_cases;
  assert.equal(positive.length, 5);
  assert.equal(negative.length, 3);
  for (const one of positive) {
    assert.ok(one.description && one.prompt && one.expected_behavior, one.description);
    assert.ok(length(one.description) <= 4000);
    for (const tool of one.tools_triggered.split(",")) {
      assert.ok(TOOLS.includes(tool.trim()), `${one.description}: ${tool}`);
    }
  }
  for (const one of negative) {
    assert.ok(one.description && one.prompt && one.expected_behavior, one.description);
  }
  assert.equal(openai.review.commerce, false);
});

test("a skill or a page a review case names is in the pack, and the jobs index names the skill", () => {
  const jobs = read("docs/pack/jobs.md");
  const cases = [...openai.review.test_cases.positive, ...openai.review.test_cases.negative];
  const named = cases.flatMap((one) => [...one.expected_behavior.matchAll(/\b([a-z]+\/skills\/[a-z0-9-]+|docs\/[a-z-]+\/[a-z-]+\.md)\b/g)].map((match) => match[1]));
  assert.ok(named.length >= 4, "the cases name the first page and the skills they expect");
  for (const path of named) {
    assert.ok(existsSync(path.endsWith(".md") ? path : join(path, "SKILL.md")), path);
    if (!path.endsWith(".md")) assert.ok(jobs.includes(path), `the jobs index names ${path}`);
  }
});

test("both connections name the pack's address alone, each in its format's words", () => {
  const agentPlugins = json("mcp.json");
  assert.equal(agentPlugins.$schema, "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json");
  // The address asks for no sign-in, and a package for the directory says so on the server's entry.
  assert.deepEqual(agentPlugins.mcpServers, {
    [portable.name]: { type: "streamable-http", url: ADDRESS, extensions: { "com.openai": { auth: { type: "none" } } } },
  });
  assert.deepEqual(json(".mcp.json").mcpServers, { [portable.name]: { type: "http", url: ADDRESS } });
});

test("the pictures the manifests name are the three in the plugin's folder, each a square PNG, and no skill is named", () => {
  assert.deepEqual([face.composerIcon, face.logo, face.logoDark].sort(), [...PICTURES].sort());
  assert.equal(claude.icon, face.logo);
  assert.equal(openai.onboardingSkill, undefined);
  const page = read("guide/listing/README.md");
  for (const picture of PICTURES) {
    assert.ok(page.includes(picture.slice(2)), `the listing's page says where ${picture} comes from`);
    const bytes = readFileSync(join(ROOT, picture));
    assert.equal(bytes.subarray(0, 8).toString("hex"), "89504e470d0a1a0a", `${picture} is a PNG`);
    assert.equal(bytes.subarray(12, 16).toString("latin1"), "IHDR", picture);
    const [width, height] = [bytes.readUInt32BE(16), bytes.readUInt32BE(20)];
    assert.equal(width, height, `${picture} is square`);
    // What Claude's directory takes as a plugin's icon.
    if (picture === claude.icon) assert.ok(width >= 512 && width <= 2048, `${picture}: ${width} pixels a side`);
  }
});

test("the repository's marketplace lists the plugin under its own name, and its page has the line that installs it", () => {
  const market = JSON.parse(read(".claude-plugin/marketplace.json"));
  const entries = market.plugins.filter((plugin) => plugin.source === `./${ROOT}`);
  assert.equal(entries.length, 1);
  assert.equal(entries[0].name, claude.name);
  assert.ok(read(join(ROOT, "README.md")).includes(`/plugin install ${claude.name} --marketplace skillcdn/skills`));
});

test("the plugin's own page has the words a directory asks of it", () => {
  const page = read(join(ROOT, "README.md")).replace(/```[\s\S]*?```/g, "");
  assert.ok(page.split(/\s+/).filter((word) => /\w/.test(word)).length >= 40);
  assert.ok(read(join(ROOT, "README.md")).includes(ADDRESS));
  for (const prompt of face.defaultPrompt.slice(0, 2)) assert.ok(page.includes(prompt), prompt);
});
