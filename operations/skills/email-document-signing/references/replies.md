# The request and the reply

What the message to a signer carries, how a reply is tested and why each test is there, and what to do with one that fails.

## The request

One message goes to one recipient, with the PDF attached and not a link to it; several documents go in one only as [record.md](record.md) "Signers" says.
It says which document, that it is for signature, the sentence to reply with, the number and the SHA-256 of the file, and that a change or a refusal is answered in place of the sentence.
A request for a signature adds that a signed copy follows, and that everyone who gets it reads on its certificate each signer's address and how they were confirmed.
It says plainly that the sentence in the body of the reply is the signature and that nothing is written or drawn on the PDF: an empty signature box invites a signer to draw in it on a phone and send the file back.
It does not press: no deadline nobody set, no "as agreed", no word on what is in the document.

The signing sentence, in the helper's words:

- English: `I have read document <number> (<title>) and agree to it. I sign it electronically with this reply. <name>`
- Korean: `<number> 문서(<title>)를 읽고 그 내용에 동의하며, 이 회신으로 전자서명합니다. <name>`

It carries the number, the agreement to the document, the agreement to sign electronically, and the name, because each is something a law or a dispute asks for.
Where the document has consents, the sentence of whoever marked them says so too (`consents` at that signer in the record); for points confirmed one by one, `statement` holds a sentence of its own.

## Before the first request

Each address that will reply needs a domain whose mail can be told from a forgery.
For the sender's own domain see to it before anyone is asked; for a signer's own small domain look, and ask for another address where it has none.
A large mail provider's address has all three.
Where there is no `dig`, as on Windows, `nslookup -type=TXT <name>` shows the same lines.

| Record | Look | Enough |
|---|---|---|
| SPF | `dig +short TXT <domain>`, the line with `v=spf1` | It names the service that sends the domain's mail |
| DKIM | The `DKIM-Signature` header of a message from that address, `d=` | `d=` is the domain itself and not the mail service's; where it is the service's, the key is made in the mail service's administration and put in the domain's DNS |
| DMARC | `dig +short TXT _dmarc.<domain>`, `v=DMARC1` | `p=none` is enough for the receiving host to write a result |

Then one message from the responsible person's address to the mailbox that will receive the replies, saved raw as `mail/test.eml`: its `Authentication-Results` must pass the test "Authenticity" below, and the name at its start is the record's `receivedBy` (`check --mail` reads both).
A message someone sends to themselves shows no result, so the test, like the requests, goes between two mailboxes, and the requests go out from one that is no signer's own; SKILL.md "Questions" says what someone with one mailbox does.

## The tests

All of them hold, or it is no signature:

| Test | Holds when | Because |
|---|---|---|
| Address | `From` is exactly the signer's address | A name beside another address is the easiest thing to write |
| Authenticity | The receiving host's own `Authentication-Results`, the topmost with its name, says `dmarc=pass` for the address's domain and nothing else of DMARC, or where it says nothing of DMARC `dkim=pass` for that domain | `From` can be forged. SPF alone speaks of the sending server, and a header of that name lower down may have come with the message |
| Answers the request | `In-Reply-To` or `References` names the request's Message-ID. A second reply may answer the signer's own first one: `In-Reply-To` then names that, and `References` still holds the request | It is the answer to this file, not a sentence from another day |
| Document number | The signer's own words name this number, and no other of its kind but one asked for in the same message | The quoted request below them always names it |
| Signing sentence | It stands in the signer's own words above the quoted request, compared with all spaces and line breaks taken out | Mail programs break the line, inside a word too. The quoted request holds the sentence, and "I can't sign this" above it is a refusal |
| Time | The receiving host took it after the request went out | |
| Used once | The message has not counted for another signer | |

New words under the quote or inside it are read as well, since a condition is often written there: the helper holds each line against the request's own text and shows what is not in it.
It also shows a subject that is not the request's, an HTML version that says something else than the plain one, and any file.
It does not see words in a picture or a form field of an HTML reply: look at such a reply once as the mail program shows it.
Where another host's header stands above the receiving one's, it says so: see that this host is the mailbox's own.
The time of signing is the time the receiving host took the message, not the `Date` the sender's program wrote.

By hand, in the raw source: Gmail's "Show original" lists SPF, DKIM and DMARC at the top, from the same header.
A forwarded copy, a screenshot and text pasted into a chat have none of this, and are not tested: ask for the message.

## When a reply is refused

| It failed | Say to the user, and do |
|---|---|
| Address | Which address it came from. If it is the signer's other one, the user confirms that with them, the record takes the new address, and the request is sent there again |
| Authenticity | What the host found. A small domain with no DKIM fails every time: use another address of the signer's, or paper. A failed reply that names the request came from someone who has seen it: the user asks the signer by another way, before anything else is sent, whether it was theirs, from another program or service. If it was not, that mailbox is not used until the signer has it back |
| Answers the request | They wrote a new message: ask them to press reply on the request itself |
| Number, sentence | Which number or words were there. Ask again, in the thread, for the sentence as it stands, above the quoted message |
| No sentence, and the PDF came back drawn on or saved anew | Its SHA-256 is not the document's, and a mark on a file says neither who made it nor what they agreed to. Ask once, kindly, with the text of `ask --again`: thanks, that the signature is the sentence itself and nothing is needed on the file, the sentence, and no attachment |
| Time, used once | A wrong file was saved: look at the mailbox again |

- A refused reply is kept with the record, which lists it with its reason; it is not on the certificate.
- Where several replies came, test each, and ask again once for all that was wrong with them.
- A message that only asks again carries no file and is not recorded.
  It answers the request, or a reply of theirs that answers it, and never a message they wrote anew: only then does the next reply still hold the request in its `References`.
  A request sent anew, with the file, is recorded with `sent` again, and the reply is held to the newest one.
- A reply that signs and adds a condition is an offer to change the document.
  It goes to the user with its words; the answer is a new version with a new number, or the signer's plain sentence.
- A signer who says no has answered: tell the user, and stop asking.
