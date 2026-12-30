---
name: email-document-signing
description: "Collects signatures on a PDF by email (a contract, an agreement, a consent) with no paid e-signature service, and returns a signed copy with a certificate page, sealed with a time stamp. Use when a user says \"get this contract signed by email\", \"get this signed without DocuSign\", \"send this agreement out for signature\", \"collect their electronic signatures on this PDF\", \"check whether this reply counts as a signature\" or \"has this signed PDF been changed\". Gives the document a number and a hash, has the sender's own responsible person sign first, sends each signer the file with the sentence to reply with, holds each reply to its address, its mail authentication, the request it answers, the number and the words, confirms the person by another way, then binds, seals and verifies the copy and hands it to every side. Never signs for anyone, and each message is sent only on the user's word. Employment papers come from html-employment-contract-from-terms; any final PDF will do. Nothing is spent."
license: MIT
compatibility: Needs a mailbox the agent or the user sends from, whose messages can be had as raw .eml files, and a shell with Python 3 (pyHanko, PyMuPDF, Playwright with Chrome or Edge) for the certificate, the seal and the check; without the shell the replies are checked by hand and the copy is not sealed.
metadata:
  author: skillcdn
  version: "1.0"
  tools: email
skillcdn:
  translations:
    ko:
      title: 이메일로 받는 PDF 전자서명
      description: 계약서, 약정서, 동의서 같은 PDF에 유료 전자서명 서비스 없이 이메일로 서명을 받아, 전자서명 확인서가 붙고 시각 도장으로 봉인된 서명본을 드립니다. "이 계약서 이메일로 서명받아 줘", "유료 서비스 없이 전자서명 받아 줘", "이 약정서 서명 요청 보내 줘", "이 회신이면 서명한 걸로 봐도 돼?", "이 서명본 바뀐 데 없는지 확인해 줘"라고 할 때 쓰세요. 문서에 번호와 해시를 붙이고, 보내는 쪽 책임자가 먼저 서명하고, 서명할 분마다 회신할 문장과 함께 파일을 보내고, 회신의 주소와 메일 인증, 답장 관계, 문서 번호, 문장을 모두 확인하고, 다른 경로로 본인인지 한 번 더 확인한 뒤 묶고 봉인하고 검증해 모두에게 드립니다. 누구도 대신 서명하지 않으며, 메일은 한 통씩 확인을 받고 보냅니다. 근로계약 문서는 html-employment-contract-from-terms가 만들고, 다른 최종 PDF도 됩니다. 비용은 들지 않습니다.
---
# A PDF signed by email, with a certificate and a seal

A final PDF and the people who sign it go in.
Out come the signed copy, one PDF with the document, a certificate page and the original attached, sealed with a time stamp from a public service; the record of who signed what and when; and the messages themselves, kept.
A picture of a signature shows only that someone had the picture.
What holds is what was sent, to whom, what came back from that account, and that nothing changed since: so each step here is bound to one file by its hash, each reply is tested before it counts, and the certificate says only what was done.

## How the user is involved

- **Questions:** one message, for what the request leaves open: "Who signs, for which side, in which order (name, role, email address each signs from)?
  Who on your side is responsible for this document and signs first?
  Which mailbox do the requests go out from, one that is no signer's own, and who sends, you or I?
  How can I confirm each signer another way: a phone number you already have, a messenger, in person?
  Is the document final?"
- **Checkpoints:** each message before it goes: the recipient, the subject, the text and the file, and "OK" sends that one.
  The bound pages before the seal.
  The final messages with the signed copy, again one by one.
- **Go-ahead:** when the user says to go ahead alone, the pages are looked at and sealed without a stop.
  Each message that leaves is still confirmed, unless the user's word named the messages themselves ("send the requests to these two and the copies after").
  Nobody's signature is ever part of a go-ahead.
- **Changes mid-run:** any change to the document, a comma included, ends the record: the changed file takes a new number and every signer is asked again.
  A changed signer or address is a new request.

## Requirements

| What | Used for |
|---|---|
| A mailbox that sends the requests and receives the replies: a mail tool the agent has, or the user's own mail program | Sending with an attachment; the sent copy and each reply as the raw message with its headers. Where the tool gives only the text, the user downloads the message ("Show original", then download, in Gmail; saving as .eml elsewhere). It is no signer's own address, since mail to oneself carries no result to test: someone with one mailbox sends from it and signs from a second address of theirs, a free one too |
| A shell with Python 3 and, in it, pyHanko, PyMuPDF and Playwright, and Chrome or Edge | `scripts/signing.py` keeps the record, tests the replies, makes the certificate, seals and verifies. [record.md](references/record.md) says how it is run and what is done without it |
| The network, once, for the seal | A public RFC 3161 time-stamp service. It receives a hash of the file and nothing of its content |

Check before the first message: `python signing.py check` tries the tools.
Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

## Inputs

| Input | Source |
|---|---|
| The PDF | The user, or the skill that made it: employment papers come from [html-employment-contract-from-terms](/people/skills/html-employment-contract-from-terms/SKILL.md). Final, with no blank left to fill and no box left to tick: what a signer must fill in is asked of them before |
| The signers | Each one's name as the document has it, role, and the address they sign from: one that is theirs alone, a work account or a private one the user knows to be theirs; for someone being hired a private one, and none an earlier employer keeps. A shared address (`info@`) signs for nobody |
| The sender's own responsible person | Whoever may bind the organization, by the records or the user's word. They reply first even where the document needs only the other side's signature: then the reply is an approval, and the certificate is made without them (record.md "Signers") |
| The document number | The organization's own scheme where it has one, by its records; else `<short name>-<year>-<three digits>`, the next one free in its register |
| The time zone, the language | Where the organization is; the document's |
| A copy with its signature fields filled | Optional, from whoever made the document, after the last reply |

## Workflow

### Phase 1: Frame

Produces the **frame**.
Read [electronic-signature.md](references/electronic-signature.md) before this phase, and look up what it names for this kind of document and place: some papers cannot be signed this way at all, and one that cannot is said now, with the way it can.
Read the PDF to its end: the names, blanks, tick boxes, dates and the number of pages; a document that is not final goes back.

- A date printed on it is the day on which all should reply, since the certificate gives the times as they were: plan for that day, or have the document made again before it is bound.
- A box already ticked is asked about: the signer chose it, or the document goes back.

Look at the domains the replies will come from before anyone is asked, the sender's own first, by [replies.md](references/replies.md) "Before the first request": mail that passes neither DMARC nor DKIM for its domain fails every time.
The one test message it asks for is shown for approval with the questions, goes out before the first request, is saved as `mail/test.eml` in the record's folder (phase 2), which is made now for it, and read by `check --mail`.
Ask what is missing.

### Phase 2: Bind

Produces the **record**, `signing.json` (`<number>.json` where there are several), in a folder of its own beside the document, with the PDF copied into it and a `mail` folder for the messages.
Read [record.md](references/record.md) before this phase and write the record as it says.
Several documents for one signer may go in one message and be signed by one reply: a record each, in the one folder, which holds the mail once for all of them; each keeps its own number, certificate and seal.
Where the document carries its number, it is printed there before this step; then run `open`, which writes the hash.
From here on the file does not change.

### Phase 3: The sender's side signs

Produces the first **reply**.

1. `ask` prints the request to the responsible person; show it (checkpoint), and send it, or have the user send it, as printed, with the file attached and to that one address.
   They read the document itself: this is the last look before it goes out.
2. Save the sent copy as a raw message into `mail/`, and run `sent`, which finds the wrong recipient, the wrong file or a missing sentence before anyone signs it.
3. When the reply is there, phase 4.

Where the responsible person is the user, they reply from their own mailbox like any signer; their word in this conversation is no signature.

### Phase 4: Test the reply

Produces a **signature**, or a refusal with its reason.
Read [replies.md](references/replies.md) before this phase.
Save the reply as a raw message and run `reply`: every test holds, or nobody has signed.

- Exit 1: say which test failed and what to do, by replies.md "When a reply is refused".
  The PDF sent back with a signature drawn on it is one of these: the sentence is the signature, and the signer is asked for it once, kindly.
  The signer is asked again (`ask --again` prints the text); a test is never set aside because the person is known.
- Exit 3: the reply says more than the sentence, in its own words, in or under the quoted request, in its subject, its HTML version or a file.
  Read it as the other side would later: a condition, a change, a question or a date of its own makes it an answer and no signature, and goes to the user; a greeting or a signature block does not, and the command is run again with what the words say.

### Phase 5: Confirm the person

Produces the **confirmation**.
An account can be used by someone else, so ask the signer another way (a call to a number the user had before, the messenger, in person) whether they signed document <number> at <time>, and record it with `confirm`: how and when, as it happened.
The other way is never one the reply itself brought.
The user makes the call where the agent cannot, after `reply` has accepted: the number and the time are what the call asks about.
A call made before that holds only where it came after this reply and asked about its time and each document in it.
Where the signer is the user, this conversation is another way if it does not run through that mailbox: they say that the reply was theirs, and when they say it.
Someone who only approves needs no confirmation.
The next signer may be asked meanwhile; all are confirmed before phase 7.
Where no other way exists, the certificate names the email alone, and the delivery says so.

### Phase 6: The other signers

`ask`, `sent`, `reply` and `confirm` again for each, in the order of the record; `ask` refuses while someone before them has not signed.
A signer who does not answer is reminded once on the user's word, in the same thread (`ask --again`); the wait is said, with what is still open.

### Phase 7: Bind, look, seal, verify

Produces the **signed copy**.

1. Where a filled copy can be made, give its maker the times in the record, for those who signed and not for who only approved.
   It is made from a copy of the document's own file, put in the folder and named as `filled`: the helper holds it word by word against the original, and nothing may differ but what record.md "What is written by hand" lets into a signature field.
2. `make --png` joins the pages, the certificate and the original as an attachment.
   Look at every page: the certificate's names, addresses, times and steps are what happened, with no seal or signature picture.
   For a filled copy it names the pages drawn otherwise than in the original: look at each beside the original's picture, since a cover over a price changes no word.
   Show it (checkpoint), and say that its line on the seal comes true with the next step.
3. `seal`, then `verify` with the record: every line says ok, or the copy is not delivered.

### Phase 8: Hand over and keep

Produces the **delivery**.
Each person in the record, whoever only approved too, gets the signed copy, by a message shown and confirmed like the requests: `hand` prints it, with the SHA-256 of each sealed copy and the way to check it, for all documents that went together.
Keep together, where the organization keeps its contracts: the signed copy, the original, the record, the messages (these last ones as sent, too), and a line in its register (number, title, signers, date, file), for as long as electronic-signature.md's third question found.
The unsealed file and the page pictures are handed to nobody.
Tell the user: what was signed by whom and when, how each was confirmed, the copy's path and hash, what a seal shows and does not (that nothing changed since that time, not who signed), and that this is no legal advice.

## Checking a copy that exists

"Has this been changed" and "does this reply count" are runs of their own: `verify` on the PDF, with the record or the SHA-256 told at the handover where there is one; or phase 4 on the reply with the request it answers.
Ask for the record, or for the message the copy came with, which gives the SHA-256, where neither is at hand.
Say what was tested and what could not be: without the record or the hash, an intact seal says that the content is as it was at the stamp's time, and not that this is the copy that was sealed here, since anyone can stamp a file they made.

For a copy that came back changed, `verify` the organization's own signed copy first, then run `verify <the copy that came> --record signing.json`: it says page by page whether the words differ, or the picture alone.
Tell the user whether the terms changed, and that the file does not show who changed it, when or why.
Offer a message to whoever holds it with the own copy attached and its SHA-256, and keep the changed file apart, with who sent it and when.

## Verdicts

| Result | Verdict |
|---|---|
| All tests of a reply hold, its other words change nothing, the person confirmed another way | Accept |
| The PDF comes back drawn on, with no sentence | Not counted: ask once, kindly, for the sentence alone, with no file |
| All tests hold, no other way to confirm | Accept with a change: the certificate and the delivery say email alone |
| One test fails, whichever | Refuse, say why, ask again |
| The certificate says something nobody did, or a time that is not the message's | Redo from the record; never edited by hand |
| `verify` says NOT INTACT of a copy that came back, and the own copy is intact | The copy is not used: the own copy is sent again as it is, with no new seal and no new signature |
| `verify` says NOT INTACT of the own copy | An unchanged copy is looked for among those handed over, by its SHA-256; with none, the broken file is moved aside and the bound one sealed again as a new copy with its own time and hash, and everyone in the record is told |

## Hard rules

1. The signer signs.
   No reply is written, sent or edited for them, none is taken from a general "go ahead", and no picture of a signature or seal is placed.
2. The document is fixed by its hash before the first request, and a changed file is another document with another number.
3. The sender's responsible person signs before the other side is asked, so that nobody signs an offer the organization has not made.
4. A reply counts only when every test holds, and only the sentence in its own words signs: nothing drawn or typed on a file does.
   The result written by the receiving mail host counts, not what the message says of itself.
5. The certificate states what was done and when, from the messages and the record, and claims no more: no "certified", no "legally valid", no step that was skipped.
6. Every message that leaves is the user's to confirm, one by one.
7. The messages are kept as they came: they are the evidence, and the certificate is only their summary.

## Terminology

- **Record**: `signing.json`, written by the helper: the document, the signers, the requests, the replies, the confirmations, the log.
- **Request, reply**: the message that carries the file and the signing sentence, and the signer's answer to it.
- **Signing sentence**: what the signer writes, with the number and their name; it also carries their agreement to sign electronically.
- **Authentication result**: what the mail host that received the reply found about its sender (DKIM, DMARC), in a header of its own.
- **Certificate**: the page after the document that says who signed, from where, when and how it was confirmed.
- **Seal**: a time stamp (RFC 3161) over the whole PDF.
- **Filled copy**: the same document with names and times in its signature fields.
