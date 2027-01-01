# The record and the helper

The shape of a record (`signing.json`, or `<number>.json` where several documents go together), the commands of `scripts/signing.py` in the order of a run, and what is done where the helper cannot run.
[record.example.json](../assets/record.example.json) is a record as it is written before the first command.

## What is written by hand

| Key | Says |
|---|---|
| `number`, `title` | The document number (in the names of the files, `-` stands for what a file name cannot hold; with a year or a longer prefix, since one as short as `B-12` is taken for an address in a signature block), and the document's name as the messages and the certificate give it |
| `lang` | `en` or `ko`: the words of the messages and the certificate. For another language give `statement`, write the messages by hand in it as [readers.md](/docs/writing/readers.md) "The language" says, and say that the certificate is in English |
| `organization`, `sender` | Whose certificate it is; the name that closes the messages |
| `original` | The PDF, beside the record |
| `receivedBy` | The mail host that receives the replies, as it names itself at the start of the `Authentication-Results` header of a message in that mailbox: `mx.google.com` at Gmail and Google Workspace; `no-id` where the header begins with the results themselves, as Exchange Online writes it (read, not run) |
| `zone` | The time zone of every time in the record: `Asia/Seoul`, `America/Chicago` |
| `signers` | In the order they sign, each with `as` (a short key: `company`, `employee`), `role`, `name`, `address`; `"approves": true` for one who only lets the document go out; `"consents": true` for one who marked the consents in it, whose sentence then says so |
| `together` | Optional: the record files of the documents that go in the same message, all in this folder, with the same signers |
| `statement` | Optional: the signing sentence, with `{number}`, `{title}` and `{name}`, where the usual one does not fit. A signer may have one of their own; whoever only approves keeps the usual one for that |
| `effect` | Optional: one more line for the certificate, where a clause of the document itself or a provision read that day says that it is signed electronically |
| `page` | `A4` or `Letter`, the document's |
| `filled` | Later: the copy with its signature fields filled. A field is a blank (`____`, `(서명 또는 인)`, `(서명)`, `(인)`, `(signature)`, `__년 __월 __일`), the mark of one still to sign (`(to be signed electronically)`, `(전자서명 예정)`), or the place after a label and its colon. It takes the signer's name, `(signed electronically)` or `(전자서명)`, and the time of the reply as the record has it, to the second, the minute or the day (`2027-03-02 14:13`) |
| `tsa` | Optional: another time-stamp service, by address |

The commands write the rest (`sha256`, `pages`, each signer's `request`, `reply` and `confirmed`, `log`, `refused`, `toRead`, `unsealed`, `sealed`); none of it is edited by hand.

## Signers

- The responsible person of the sender's side is the first signer.
- Where the document has no place for the organization's signature (a pledge only the employee signs), they are still first, with `approves`: the request asks for an approval, the reply is tested the same way, and the certificate names only those who sign.
- One person who signs for two sides signs twice, from two addresses, or the paper is signed by hand.
- Several documents for one signer are a record each.
  They may go in one message: name the records in each other's `together`, `open` each, `ask` from any of them, and save that message and its reply once in the shared `mail` folder.
  `sent` and `reply` are then run for each record on the same two files: the message asks for a sentence for each document, and a document whose sentence is missing is not signed while the others are; a number nobody asked for refuses the reply for all of them.
  `confirm`, `make`, `seal` and `verify` are run for each.

## The commands

`python signing.py <command> signing.json ...`

| Command | Does |
|---|---|
| `check --mail <test.eml>` | With no record: tries the tools, and says what the receiving host wrote on the test message and the name for `receivedBy` |
| `open` | Writes the PDF's hash and page count. Refuses a file that changed after it was given its number |
| `ask <signer>` | Prints the recipient, the subject, the file and the text of the request. Refuses while an earlier signer has not signed, in any document of the message. `--again` prints the message that asks once more, or the reminder where no reply came, with the sentences and no file |
| `sent <signer> <file.eml>` | Reads the copy from the sent folder: one recipient, copies counted, the right file by its hash, the sentence, the Message-ID the reply must name. Refuses, as `ask` does, while an earlier signer has not signed, and refuses a request that went out more than two minutes (two clocks) before they had: it is sent anew |
| `reply <signer> <file.eml>` | The tests of [replies.md](replies.md). `--read "<what the other words say>"` after they were read |
| `confirm <signer> --how "..." --at "2027-03-02 14:13"` | The confirmation by another way, after the reply, with the seconds only where they are known. `--how` is printed on the certificate, which every signer gets: who asked and by which way ("phone call by A. Kim to a number known before"), never the number itself |
| `make --png` | The bound file with the certificate, and a picture of each page; of a filled copy, what each field became, and the original's picture of each page that is drawn otherwise |
| `seal` | The time stamp, on a new file `<number>-signed.pdf` |
| `hand <signer>` | Prints the message that brings a signer the sealed copies, after holding each against its recorded hash |
| `verify <signed.pdf> --record signing.json` | The one seal, who issued it, that nothing was added, the attached original and the pages against it, the whole file's hash; of a changed copy, page by page, what differs from the record's own. `--sha <value>` for someone who has the hash alone |

Exit 0 is done; 1 is refused or out of order, with the reason; 2 a wrong command line; 3 the reply must be read.

- It needs a Python with `pyhanko`, `pymupdf` and `playwright`, in a virtual environment of the run's where none is there (`python3 -m venv`, then `pip install`, said in a line before it is done); on Windows `tzdata` as well.
  The certificate is printed by the Chrome or Edge already installed.
- The default service is `http://timestamp.digicert.com`, public and without an account (answered 2026-12).
  Another is named in `tsa` before `make`, because the certificate names it.
- The stamp's certificate must lead to a root in the Python's own list (`certifi`): `verify` says so in "stamp's issuer".
- Whether a PDF reader shows the stamp as trusted depends on that reader's own list; it was not looked at in Adobe Acrobat.

## Without the helper

The tests, the order and the sentences are the same, done by hand, and the delivery says what is missing:

- The hash: `shasum -a 256 <file>` on a Mac or Linux, `Get-FileHash` on Windows.
- The requests: the text of [replies.md](replies.md) "The request".
- The reply: each test of replies.md, read in the message's raw source.
- The certificate: a page with the same four parts (the document with its hash, the signers with address, way and time, the steps with their times, how to check), from the messages alone.
- With no seal, the copy is a PDF with its hash told to each signer in the final message: a change shows against the hash and not in the file.
