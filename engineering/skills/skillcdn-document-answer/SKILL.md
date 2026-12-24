---
name: skillcdn-document-answer
description: Answers a question from a pack of documents served through SkillCDN (a handbook, a manual, an archive), every citation verified against its section, and keeps the answer as a note when asked. Use when a user asks "what does the handbook say about this", "answer this from our documents", "is this true according to the manual", "which document covers this", "compile what our documents say about this", "research this in our documents and keep the note", or puts a question to any document pack. To turn documents into a pack first, use skillcdn-document-pack. Frames the question in the pack's words, reads the maps, searches by words and by meaning, reads the sections a result names by offset and limit, re-reads every cited section to check each quote word for word, drops what does not hold, and says plainly what the pack does not say; a reference across documents is searched until no new section turns up, and a kept answer is committed to the pack's repository as a note the next search finds. Nothing is spent.
license: MIT
compatibility: Needs the SkillCDN connection to the pack (the MCP tools browse_repo, search_repo and read_repo_file) or the skillcdn command with the pack's address or directory; to keep an answer as a note, a shell with git in a checkout of the pack's repository. Works in any agent that can call MCP tools or run a shell; an answer that is not kept needs no file tool.
metadata:
  author: skillcdn
  version: "2.0"
  tools: skillcdn
skillcdn:
  include:
    - /engineering/docs/skillcdn/searching.md
  translations:
    ko:
      title: 문서 팩에서 인용을 검증한 답과 조사 노트
      description: SkillCDN으로 서빙되는 문서 팩(핸드북, 매뉴얼, 규정집, 아카이브)에서 질문에 답합니다. 인용은 모두 인용한 섹션을 다시 읽어 검증하고, 팩이 말하지 않는 것은 그렇다고 분명히 말하며, 원하면 답을 팩에 조사 노트로 남깁니다. "핸드북에 이건 뭐라고 돼 있어", "우리 문서에서 답 찾아줘", "매뉴얼대로면 이게 맞아?", "규정 어디에 있어", "우리 문서에서 이 주제를 다 모아서 정리해줘", "우리 문서에서 이걸 조사해서 노트로 남겨줘"라고 하거나, 어떤 문서 팩에든 질문할 때 쓰세요. 문서를 먼저 팩으로 만들 때는 skillcdn-document-pack을 쓰세요. 질문을 팩의 말로 바꾸고, 지도를 읽고, 단어로, 배포가 의미 검색을 하면 의미로도 검색하고, 결과가 가리키는 섹션을 오프셋과 길이로 읽고, 답을 쓴 뒤 인용한 섹션을 모두 다시 읽어 한 글자씩 맞는지 확인하고 맞지 않는 것은 뺀 다음, 인용마다 경로, 제목, 오프셋과 길이를 달아 답합니다. 여러 문서를 가로지르는 참고 자료는 새 섹션이 더 나오지 않을 때까지 검색하고, 남겨 달라고 한 답은 다음 검색이 찾도록 팩의 저장소에 조사 노트로 커밋합니다. 비용이 들지 않습니다.
---
# An answer from a pack of documents, with every citation checked

A question goes in, with a pack of documents served through SkillCDN; an answer comes out that leads with the answer itself, then the quotes that support it, each with the path, the heading path and the offset and limit of the section it was read from, and then what the pack does not say.
Every quote is checked once more against the section before the answer is sent, so that a reader who opens the citation finds the words.
Nothing is spent, and nothing is written into the pack unless the user asks for the answer to be kept: then it is committed to the pack's repository as a research note, which the next search finds (phase 7).

## How the user is involved

- **Questions:** one at most, at the start and only when the request leaves it open: which pack, when more than one is connected and the question does not say, asked as "Which pack is this for: <the connected packs, by name>?".
- **Checkpoints:** none for an answer; nothing waits for a reply.
  An answer that is kept has one: the note as it will be committed, skipped when the user said to go ahead alone; a push follows the agreement of the repository it lands in, and the user's word where it has none.
  The answer leads; under it one line says how it was reached (the sets the maps named, the searches, the sections read, the quotes that held and any dropped), which is all the rules served with this skill ask of a run with no stop.
  A scope the pack cannot settle (two documents contradict each other, the question is wider than the pack) is said in the answer, with both readings quoted.
- **Several questions:** a request that holds two (a rule, and a claim about it) gets a frame per question in the order asked, each with its own searches, and one answer that takes them in that order; a question that comes later is answered as it comes.
  The sections read for an earlier question are candidates for the next, and a citation reused says so; a section read for a later question that answers what an earlier answer called not stated corrects that answer in one line.

## Requirements

| What | Used for |
|---|---|
| The SkillCDN connection to the pack, or the `skillcdn` command (`skillcdn browse`, `skillcdn find`, `skillcdn file` with the pack's address, or its directory written as a path, `./<name>`) | Reading the maps, searching, reading sections by offset and limit, re-reading a cited section. The connection's instructions name the pack and its language. |
| Only to keep an answer: a shell with git in a checkout of the pack's repository | Writing and committing the note ([notes.md](references/notes.md)). Without it the note is delivered as text, with where it would go. |
| A pack token, where a deployment reads its own directory with a token only | A token for the pack, which its operator or the person's account page gives, presented as `Authorization: Bearer <token>`; without it the connection asks for one (`401`) and the REST route answers as if the pack were absent. |

Check it before the first message.
Without a connection or the command, stop and say what to connect: the pack's address at a deployment, or the command on a directory.
Links that start with `/` are files of the pack this skill is from, which is not the pack the question is put to: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`, never through the connection to the pack under question.

## Inputs

| Input | Source |
|---|---|
| The question | The user's words. A claim to check ("is it true that ...") is answered true where a section states it or a rule of the pack covers the case in the pack's own words, false where a section states the contrary (another and only another, or the case excluded), true with the condition where a section adds one to the case asked (a second approver above a limit), and not stated otherwise; a section about the case outranks a general rule, and both are quoted. A term the user uses that the pack names differently is read as the pack's term only where the pack itself equates them, and the answer says which reading it took; a word translated into the pack's language is no such reading, and the answer gives the pack's word beside the user's. |
| The pack | The connection the request names, or the only one connected; the folder the connection mounts, when it is to one folder of a repository rather than to its root. Connected to a deployment's root (an address with no pack in it) rather than to a pack, `search_packs` names the packs that match and the document that speaks of the thing, and the pack is the one the user then connects, where the search inside it finds the passage; a result ending `Ranked by meaning alone this time` is asked again. One that opens `No close match for "…" across <n> packs` found no pack that speaks of the thing: say so rather than connect the nearest. Without a connection, `npx @skillcdn/cli@latest search <words>` does the same. |
| The language of the pack | What the connection's instructions say (`Written in ko`), else the language of the maps; the search and the quotes are in that language. |
| Whether it is kept | The request ("keep it", "write it up", "for the next time"), or the user's word after the answer. Never kept unasked. |
| Everything else | Derived: which document sets the question concerns, how many sections to read, whether an earlier question's sections serve, what a note is called. |

A reference to compile (everything the pack says about one subject) is a question too, searched as phase 3 says of it.

## Workflow

The answer is built from sections read, never from a result's excerpt alone.

### Phase 1: Frame

Produces the **frame**: the question in one line, the shape of its answer (a number, a rule, a procedure, a list, a yes or no), and the words it is likely written with in the pack's language, translated where the user's language differs, with the pack's own term where the question uses a synonym ([searching.md](/engineering/docs/skillcdn/searching.md) "Words");
the terms the maps use are added in phase 2, before the first search.

### Phase 2: Map

Produces the **map reading**: the page the connection's instructions tell an agent to start at, where they name one (`Start here, before a task: read_repo_file <path>.`), read first; the document sets the instructions name, or `browse_repo` on the root lists; and the `README.md` of each set the question could concern, read whole (the folder's overview that `browse_repo` names;
a set without one is listed with `browse_repo`, and the pack's root `README.md`, where the connection names one, is read as its map);
a document of many sections that the question is about is outlined with `browse_repo` on its path, whose first page also names the original the document was made from and its pictures with their words; a question about the pack itself is answered from its manifest, `SKILLCDN.md` at the root of what the connection mounts,
and what it was made from by the maps and the `Original:` line of each document's outline, cited by path alone where there is no heading.
The frame's words are revised with the terms the maps use (the heading a map promised, the term a description defines).
The first search takes one set, with `path`, when the maps put the question in one set, and the whole pack when they do not; a scoped search that finds nothing is run again over the whole pack with the same words before anything else, and that run is not one of the three searches.
Where the pack has a notes set and the first search is scoped to another, the notes set is searched with the same words too, outside the three as well: a note on the question names the sections to read.

### Phase 3: Search

Produces the **candidates**: the sections a search named, with their path, heading path, offset and limit, in the order of the search.

1. `search_repo` with the frame's words, at the scope phase 2 set.
   Where it names a close match, read that section (phase 4) before any other search.
   A second search is made only where the first named no close match, or the sections read left the frame unanswered or answered in part:
   in the agent's own words for the thing, a short phrase rather than the pack's terms, where the result's last line says the ranking was by words and meaning, since a search by meaning finds a section near in meaning without the pack's word;
   with other words of the pack's where it says by words alone this time, counts the documents embedded so far, or is no ranking line at all, which is a search by words;
   and in the agent's own words for what the number names where it says a query of numbers and names was matched as written, the document whose heading names them standing first ([searching.md](/engineering/docs/skillcdn/searching.md) "What a search does").
   Each is one of the three searches.
2. A search finds nothing when no section it names bears on the frame: a search ranked by meaning always returns its nearest sections, so the heading path and the excerpt say so for a section far from the frame, and a section near it is read (phase 4's read of it) before it is dismissed; a search whose sections were read and gave no answer has found nothing.
   A search that finds nothing changes one thing at a time, in the order searching.md "When a search finds nothing" gives.
   Three searches, counting those of step 1, and the outline of the document that should hold it, that find nothing mean the pack does not say it: the nearest passage any search returned becomes the candidate, is read in phase 4 and checked in phase 5 like any citation, and phase 6 says what was tried.
3. A reference to compile does not stop at the first section found, and the three searches do not bound it: search each word the maps and the sections read use for the subject, until a search names no section that bears on the subject and was not read, and say in the answer which words were searched.
   A search by meaning always returns its nearest sections: one far from the subject by its heading path and excerpt does not count, and phase 4's stop at the first section that answers does not hold for a reference, whose every candidate on the subject is read.

### Phase 4: Read

Produces the **evidence**: the passages read, each quoted with its path, heading path, offset and limit.

1. Read each candidate with `read_repo_file` at its offset and limit; read the neighbouring section where the passage defers to it, and follow a link to another document of the pack where the passage points there, by the section the references after the page name for it, at its offset and limit, rather than the file.
   A result marked `(made from other documents: quote what it points to)` is a note or a glossary: the sections its quotes link to are the candidates, read and cited in its place.
2. Stop when a section answers the whole frame and no other candidate's heading path or excerpt speaks of the same case.
   One that does is read too, since it may be the section about the case where the first was the general rule, or say otherwise.
   Stop too when every candidate is read; a candidate whose heading path and excerpt are far from the frame is passed over unread.
   A claim to check, and a rule about money, access or safety, is read in a second candidate where a search named one, and the answer says so where no other section read says the same; candidates all read with no answer send the search back to phase 3 for its next change.
3. A passage that describes a figure or transcribes a scanned page is the converting agent's words:
   where the answer hangs on it, the answer says so and names the original the document's outline gives, with where its bytes are and the place in words (the page where the document gives one, else the heading the figure stands under), since the original is a download the tools do not read ([searching.md](/engineering/docs/skillcdn/searching.md), "Reading what was found").

### Phase 5: Draft and verify

Read [answer.example.md](assets/answer.example.md) before this phase.
Produces the **draft** and the **verification**: the answer in the frame's shape with its quotes, then every quote re-read.

1. Draft: the answer first, in the user's language; then each quote in the pack's language, with its citation, and under a quote in another language than the user's its translation, marked as one.
   Before the first draft, read the writing set's [facts.md](/docs/writing/facts.md) (quotes, claims, a rule about money, access or safety, and what the source does not say).
2. Verify: for every citation, read the cited section once more at its path, offset and limit.
   Where the read returns another section (the pack moved between calls, which the `Source` line says), find the section by its heading through the document's outline and re-cite it first.
   Then find the quoted words in the section word for word; a table is quoted as its row's cells in order, with ` | ` between them and a link's words without its destination, and checked cell by cell.
   A quote that is not there as written is corrected to the words that are, or dropped with its claim, and the answer says in one line that a quote was dropped, without its claim.
   Nothing that failed the check stays in the answer.

### Phase 6: Answer

Produces the **answer**, as [answer.example.md](assets/answer.example.md) shapes it: the answer in two or three sentences; the citations, each as the quote with `path`, the heading path and `offset`/`limit` (`docs/billing.md, Billing > Late fees, offset 1200 limit 800`), so that a reader with the connection opens the section in one call;
where two documents disagree, both quoted and said so; what the pack does not say, and the nearest passage where the question is outside the pack; and one line on what to do next where the pack names it.
The commit of the check's read, from its `Source` line, is named once, because offsets belong to it; a citation checked at another commit names its own, and a directory read with the command, whose `Source` line names no commit of its own, is named as the directory.
A reference to compile has, in place of the one list of sources, a heading for each part the subject falls into, each statement there followed by its quote and citation; every other line of the example stays where its case arose.
An answer or a reference is delivered in the reply itself, which is the document; a reference is written to a file as well where the host writes files, unless it is kept, the note then being the file.

### Phase 7: Keep, when the user asked

Read [notes.md](references/notes.md) before this phase.
Produces the **note**: the verified answer as a document of the pack's notes set, where the user asked for it to be kept and a checkout of the pack's repository that they may commit to is at hand.

1. Search the notes set, scoped with `path`, for a note on the question: one that exists is updated, never doubled.
2. Write the note as notes.md shapes it, from the quotes that passed phase 5, and add its line to the set's map; a set that is new is entered as notes.md "The map and the manifest" says.
3. Where the shell has npm, run `npx @skillcdn/cli@latest check` at the checkout's root until it prints `ok: no index diagnostics`: it names a quote that is not in its section, has no link, or links a file or a section that is not there.
4. Checkpoint, skipped on a go-ahead: the note as it will be committed.
   Commit as the repository's agreement says, and push only as it allows.
   Without a checkout, deliver the note as text and say where it would go.

## Verdicts

| Result | Verdict |
|---|---|
| A quote that the re-read does not find word for word | Corrected to the section's words, or dropped with its claim; never sent as it was |
| A citation whose offset returns another section | Re-cited from the document's outline by its heading |
| A result marked as made from other documents | A pointer: the section its quote links to is read and cited; the note itself is never cited |
| Two documents that answer differently | Both quoted, the difference said; no choice made without saying so |
| Three searches and an outline that find nothing | The pack does not say it; the nearest passage read, checked and quoted so that the user sees where the pack stops, what was tried listed, and where else to look when the pack names it |
| A question wider than the pack | The part the pack answers, answered; the rest named as not in the pack |
| A note the check names a quote of | The quote corrected from its section, or dropped with its claim; never committed as it was |
| A claim to check | True, false, true with the condition, "the documents differ" with both quoted, or "not stated by the pack" with the nearest passage, as the question's row of Inputs says |

## Hard rules

1. Every citation is read twice: once to find it, once to check its words before the answer is sent.
   An excerpt in a search result is a pointer, never evidence.
2. The pack is the source.
   What it does not say is said to be not said; nothing is filled in from memory or from outside the pack unless the user asks for it, and the answer then marks it as outside the pack.
3. Search in the pack's language, with its words; three searches and an outline that find nothing end the search, and the answer says what was tried; a reference's searches go on as phase 3 says.
4. Sections are read by their offset and limit; a whole document is read only when it is a map or the question is about the document.
5. Nothing is spent, and nothing is written into the pack unless the user asked for the answer to be kept.
   A note holds the question, the answer and the sources, and nothing private that the question or the user's context carried; it is shown before it is committed unless the user said to go ahead, and pushed only as the repository's agreement allows.
6. Two documents that disagree are both quoted; the agent does not choose between them without saying so.

## Terminology

| Term | Meaning |
|---|---|
| Pack | A repository, or a folder of one, served through SkillCDN as one unit; a document pack holds mostly documents. |
| Map | The connection's instructions or `browse_repo` on the root, which name the document sets, and the `README.md` of a set, one line per document. Read before searching. |
| Section | The text under one heading, to the next; what a search result names, with its heading path, offset and limit. |
| Frame | The question in one line, the shape of its answer, and the words it is likely written with. |
| Evidence | A passage read, quoted with its path, heading path, offset and limit. |
| Note | A kept answer: the question, its answer and its sources, a derived document of the pack's notes set. |
| Verification | The second read of every cited section, in which each quote is found word for word or dropped. |
