// Holds guide/listing, what the pack is listed with in the directories of AI apps, to what those
// directories take: each folder holds the files of its directory and no other, what is one fact
// is the same in both manifests and the marketplace, each directory's words are within its limits
// and the listing's own name no price, one directory's words say what the connection does and
// what it leaves to others, the use cases and the review cases name tools the pack's address has
// and skills the pack holds, the pictures are square PNGs, the icon of a size a directory takes,
// and the repository's marketplace lists the plugin under its own name. What is asked of words is
// asked of their forms, a net and no proof, so a person reads a listing's words before they are
// submitted. A directory's own validation, at its portal, is the last word; this keeps an edit
// from breaking what is known of it.
//
//     node --test guide/listing/listing.test.mjs        (from the repository's root; Node.js 24)
import assert from "node:assert/strict";
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { test } from "node:test";

const LISTING = "guide/listing";
// What Claude's directory is given, by this repository and this path: a submission names it.
const CLAUDE = `${LISTING}/plugin`;
// The portable files (Agent Plugins), which go to the other directory as one ZIP.
const PORTABLE = `${LISTING}/chatgpt`;
const ADDRESS = "https://skillcdn.ai/gh/skillcdn/skills";
const TOOLS = ["browse_repo", "search_repo", "load_skill", "read_repo_file"];
// The pictures of the listing, SkillCDN's symbol as @skillcdn/brand gives it (AGENTS.md, rule 3).
const PICTURES = ["./assets/icon.png", "./assets/logo.png", "./assets/logo-dark.png"];
const ICON = "./.claude-plugin/icon.png";

const read = (file) => readFileSync(file, "utf8").replace(/\r\n/g, "\n");
const json = (file) => JSON.parse(read(file));
const length = (text) => [...text].length;
const filesOf = (folder, under = "") =>
  readdirSync(join(folder, under), { withFileTypes: true })
    .flatMap((entry) => (entry.isDirectory() ? filesOf(folder, `${under}${entry.name}/`) : [`${under}${entry.name}`]))
    .sort();

const portable = json(`${PORTABLE}/plugin.json`);
const claude = json(`${CLAUDE}/.claude-plugin/plugin.json`);
const marketplace = json(".claude-plugin/marketplace.json");
const openai = portable.extensions["com.openai"];
const face = openai.interface;
const listingPage = read(`${LISTING}/README.md`);
const pluginPage = read(`${CLAUDE}/README.md`);
// The words a form at Claude's portal takes, kept in the listing's page, each in a block of its name.
const block = (name) => {
  const found = new RegExp(`\`\`\`text ${name}\\n([\\s\\S]*?)\\n\`\`\``).exec(listingPage);
  assert.ok(found, `the listing's page has the block ${name}`);
  return found[1];
};
const connection = {
  line: block("claude-one-line"),
  description: block("claude-description"),
  cases: block("claude-use-cases").split("\n"),
};
const entry = marketplace.plugins.find((plugin) => plugin.source === `./${CLAUDE}`);
// What Claude's directory and Claude Code show of the listing, in the listing's own words.
const pagesProse = pluginPage.replace(/```[\s\S]*?```/g, "").replace(/^- "[^"]*"$/gm, "");
const claudeSaid = [claude.description, entry?.description ?? "", connection.line, connection.description, pagesProse];

// A word that sells: a listing that is there to advertise is refused. A request a person types, a
// starter prompt or a use case, is no word of the listing's own, and may name what the person's
// own product sells at.
const PRICES = /\b(free(?! to\b)|pric(e|es|ed|ing)|costs?|discounts?|trial|subscriptions?|paid|cheap(er|est)?)\b|[$\u20ac\u00a3\u20a9]\s?\d/i;
// An app of another directory, which one directory's words do not name: a product's name however it is
// cased, and the one that is also a common word only as a name.
const OTHER_APPS = /\b(Chat ?GPT|Codex|OpenAI|Gemini|Copilot)\b|\bCursor\b/;
const namesOtherApp = (words) => OTHER_APPS.test(words) || /\b(chat ?gpt|codex|openai|gemini|copilot)\b/i.test(words);

test("each folder holds the files of its directory, and nothing of the other format", () => {
  // A directory refuses a submission for a file it does not take, the other format's among them.
  assert.deepEqual(filesOf(CLAUDE), [".claude-plugin/icon.png", ".claude-plugin/plugin.json", ".mcp.json", "README.md"]);
  assert.deepEqual(filesOf(PORTABLE), ["assets/icon.png", "assets/logo-dark.png", "assets/logo.png", "mcp.json", "plugin.json"]);
  // The ZIP is the portable folder and nothing of the other.
  assert.ok(listingPage.includes(`HEAD:${PORTABLE}\n`), "the listing's page packs the portable folder");
});

test("the portable manifest holds the keys its schema allows and names itself as the schema asks", () => {
  const allowed = ["$schema", "name", "version", "description", "author", "homepage", "repository", "license", "keywords", "extensions"];
  assert.deepEqual(Object.keys(portable).filter((key) => !allowed.includes(key)), []);
  assert.equal(portable.$schema, "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json");
  assert.match(portable.name, /^[a-z0-9]+(-[a-z0-9]+)*$/);
  assert.ok(portable.name.length <= 64);
  assert.ok(length(portable.description) <= 1024);
  assert.ok(portable.keywords.length <= 25);
  assert.deepEqual(Object.keys(portable.author).filter((key) => !["name", "email", "url"].includes(key)), []);
});

test("what is one fact is the same in both manifests and in the marketplace", () => {
  for (const key of ["name", "author", "homepage", "repository", "license", "keywords"]) {
    assert.deepEqual(claude[key], portable[key], key);
  }
  assert.equal(claude.displayName, face.displayName);
  assert.equal(claude.supportUrl, face.supportURL);
  assert.equal(claude.privacyPolicyUrl, face.privacyPolicyURL);
  assert.equal(claude.termsOfServiceUrl, face.termsOfServiceURL);
  // The publisher is one organization under one name, wherever a directory shows it.
  assert.equal(face.developerName, portable.author.name);
  assert.deepEqual(marketplace.owner, portable.author);
  assert.match(portable.author.url, /^https:\/\/[^\s@]+$/);
  // A version and a description are each listing's own: a directory reviews what it was given.
  assert.match(claude.version, /^\d+\.\d+\.\d+$/);
  assert.match(portable.version, /^\d+\.\d+\.\d+$/);
});

test("the words are within what the directories take", () => {
  assert.ok(length(face.displayName) <= 30, "the name, at most 30");
  assert.ok(length(face.shortDescription) <= 30, "the subtitle, at most 30");
  assert.ok(length(face.longDescription) <= 4000, "the portable description, at most 4,000");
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
  // The form of a connection at Claude: a line of 200 and a description of 2,000, which may count a line's end as two.
  assert.ok(length(connection.line) > 0 && length(connection.line) <= 200, `the one line, at most 200: ${length(connection.line)}`);
  const long = length(connection.description) + (connection.description.match(/\n/g) ?? []).length;
  assert.ok(long <= 2000, `the description of a connection, at most 2,000 with each line's end counted twice: ${long}`);
  assert.ok(connection.cases.length >= 3, "three use cases at the least");
});

test("the listing's own words name no price, and a request a person types is not read for one", () => {
  const portableSaid = [face.displayName, face.shortDescription, face.longDescription, portable.description, ...face.capabilities];
  for (const words of [...portableSaid, ...claudeSaid]) assert.doesNotMatch(words, PRICES);
  assert.doesNotMatch(face.displayName, /\b(MCP|plugin|server|official)\b/i);
  // What sells is told from what a person's own product sells at, which a request may name.
  assert.match("Try it on a trial, at a discount.", PRICES);
  assert.match("Only $8 a month.", PRICES);
  assert.doesNotMatch("Feel free to ask in your own words.", PRICES);
  // A request is not among the words read: what a person's own product sells at is theirs to name.
  const requests = [...face.defaultPrompt, ...connection.cases];
  for (const words of [...portableSaid, ...claudeSaid]) for (const request of requests) assert.ok(!words.includes(request), request);
});

test("each directory's description says that the connection only reads, with no sign-in, and that the AI does the work", () => {
  // Each in a form of words this test knows: a true sentence it refuses is reworded, or its form is added here.
  const says = {
    "it only reads": /\bread-only\b|\bonly reads?\b/,
    "no sign-in": /\bno sign-in\b/i,
    "the AI does the work": /\b(your AI|Claude) (reads them and does the work|does the work|uses the tools available in the conversation)\b/,
    "nothing is spent or published unasked": /\buntil you say yes\b|\bask you before anything is spent, posted or published\b/,
  };
  for (const [what, form] of Object.entries(says)) {
    assert.match(face.longDescription, form, `the portable description: ${what}`);
    assert.match(connection.description, form, `the description of a connection: ${what}`);
  }
  // The short ones and the plugin's page say the first two at the least.
  for (const words of [claude.description, entry.description, portable.description, pagesProse]) {
    assert.match(words, says["it only reads"], words.slice(0, 60));
    assert.match(words, says["no sign-in"], words.slice(0, 60));
  }
});

test("one directory's words tell what the connection returns from what is done with it, and name no other directory's app", () => {
  // The connection returns text; what a skill's steps make is made by the AI's own tools or by another service.
  for (const words of [connection.description, pagesProse]) {
    assert.match(words, /returns text/, "says that the connection returns text");
    assert.match(words, /makes no file, picture, video or sound/, "says what the connection does not make");
    assert.match(words, /generated by Higgsfield/, "names the service a video is generated by");
    assert.match(words, /pixel art by PixelLab/, "names the service pixel art is generated by");
    assert.match(words, /your own account there/, "says whose account that is");
  }
  for (const words of [claude.description, entry.description]) {
    assert.match(words, /returns text/, words.slice(0, 60));
    assert.match(words, /separate service and your own account there/, words.slice(0, 60));
  }
  assert.match(connection.description.split("\n\n")[0], /require a separate service and account/, "the first paragraph says what takes more");
  const asked = [...pluginPage.matchAll(/^- "([^"]+)"$/gm)].map((question) => question[1]);
  for (const words of [...claudeSaid, ...connection.cases, ...asked]) {
    assert.ok(!namesOtherApp(words), `names another directory's app: ${words.slice(0, 60)}`);
  }
  assert.ok(namesOtherApp("Ask chatgpt for it.") && !namesOtherApp("Move the cursor."));
  // Each description is written for its own app: no paragraph of one stands in the other, a line that
  // only opens a list being no paragraph of either's own.
  const theirs = new Set(face.longDescription.split("\n\n"));
  for (const paragraph of [...connection.description.split("\n\n"), ...pagesProse.split("\n\n")]) {
    if (length(paragraph) < 60) continue;
    assert.ok(!theirs.has(paragraph.trim()), `copied: ${paragraph.slice(0, 60)}`);
  }
  assert.notEqual(claude.description, portable.description);
});

test("the use cases of a connection are the first questions of the plugin's page, each with a skill that is in the pack", () => {
  const asked = [...pluginPage.matchAll(/^- "([^"]+)"$/gm)].map((question) => question[1]);
  assert.deepEqual(asked.slice(0, connection.cases.length), connection.cases);
  const jobs = read("docs/pack/jobs.md");
  const named = /^Their skills: ([^\n]+)\.$/m.exec(listingPage)?.[1] ?? "";
  const skills = [...named.matchAll(/`([a-z]+\/skills\/[a-z0-9-]+)`/g)].map((match) => match[1]);
  assert.equal(skills.length, connection.cases.length, "a skill for each use case");
  for (const path of skills) {
    assert.ok(existsSync(join(path, "SKILL.md")), path);
    assert.ok(jobs.includes(path), `the jobs index names ${path}`);
  }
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
  // A starter prompt is one a review runs, so that what a person first asks is known to work.
  const run = positive.map((one) => one.prompt);
  for (const prompt of face.defaultPrompt) assert.ok(run.includes(prompt), prompt);
});

test("a skill or a page a review case names is in the pack, and the jobs index names the skill", () => {
  const jobs = read("docs/pack/jobs.md");
  const cases = [...openai.review.test_cases.positive, ...openai.review.test_cases.negative];
  const named = cases.flatMap((one) => [...one.expected_behavior.matchAll(/\b([a-z]+\/skills\/[a-z0-9-]+|docs\/[a-z-]+\/[a-z-]+\.md)\b/g)].map((match) => match[1]));
  assert.ok(named.length >= 4, "the cases name the skills and the pages they expect");
  for (const path of named) {
    assert.ok(existsSync(path.endsWith(".md") ? path : join(path, "SKILL.md")), path);
    if (!path.endsWith(".md")) assert.ok(jobs.includes(path), `the jobs index names ${path}`);
  }
});

test("both connections name the pack's address alone, each in its format's words", () => {
  const agentPlugins = json(`${PORTABLE}/mcp.json`);
  assert.equal(agentPlugins.$schema, "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json");
  // The address asks for no sign-in, and a package for the directory says so on the server's entry.
  assert.deepEqual(agentPlugins.mcpServers, {
    [portable.name]: { type: "streamable-http", url: ADDRESS, extensions: { "com.openai": { auth: { type: "none" } } } },
  });
  assert.deepEqual(json(`${CLAUDE}/.mcp.json`).mcpServers, { [claude.name]: { type: "http", url: ADDRESS } });
});

test("the pictures the manifests name are there, each a square PNG, Claude's icon the portable logo, and no skill is named", () => {
  assert.deepEqual([face.composerIcon, face.logo, face.logoDark].sort(), [...PICTURES].sort());
  assert.equal(claude.icon, ICON);
  assert.equal(openai.onboardingSkill, undefined);
  const square = (file) => {
    const bytes = readFileSync(file);
    assert.equal(bytes.subarray(0, 8).toString("hex"), "89504e470d0a1a0a", `${file} is a PNG`);
    assert.equal(bytes.subarray(12, 16).toString("latin1"), "IHDR", file);
    const [width, height] = [bytes.readUInt32BE(16), bytes.readUInt32BE(20)];
    assert.equal(width, height, `${file} is square`);
    return width;
  };
  for (const picture of PICTURES) {
    assert.ok(listingPage.includes(picture.slice(2)), `the listing's page says where ${picture} comes from`);
    square(join(PORTABLE, picture));
  }
  // What Claude's directory takes as a plugin's icon, where its portal looks for one: a copy, never redrawn.
  const side = square(join(CLAUDE, ICON));
  assert.ok(side >= 512 && side <= 2048, `${ICON}: ${side} pixels a side`);
  assert.ok(readFileSync(join(CLAUDE, ICON)).equals(readFileSync(join(PORTABLE, face.logo))), "the icon is the portable logo, byte for byte");
});

test("the repository's marketplace lists the plugin under its own name, and its page has the line that installs it", () => {
  const entries = marketplace.plugins.filter((plugin) => plugin.source === `./${CLAUDE}`);
  assert.equal(entries.length, 1);
  assert.equal(entries[0].name, claude.name);
  assert.equal(entries[0].license, claude.license);
  assert.ok(pluginPage.includes(`/plugin install ${claude.name} --marketplace skillcdn/skills`));
});

test("the plugin's own page has the words a directory asks of it", () => {
  const page = pluginPage.replace(/```[\s\S]*?```/g, "");
  assert.ok(page.split(/\s+/).filter((word) => /\w/.test(word)).length >= 40);
  assert.ok(pluginPage.includes(ADDRESS));
});
