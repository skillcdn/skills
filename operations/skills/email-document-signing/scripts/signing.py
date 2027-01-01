#!/usr/bin/env python3
"""Keeps the record of a document signed by email reply, checks each reply, and makes and checks the sealed copy.

Usage:  python signing.py check   [--mail <test.eml>]            the tools, and what the receiving mail host writes on a test message
        python signing.py open    <record.json>                 binds the document to its number: its SHA-256 and pages
        python signing.py ask     <record.json> <signer> [--again]    prints the request to send to that signer, or the message that asks once more
        python signing.py sent    <record.json> <signer> <sent.eml>    reads the copy of the request that was sent
        python signing.py reply   <record.json> <signer> <reply.eml> [--read "<what its other words say>"]
        python signing.py confirm <record.json> <signer> --how "<the other way it was confirmed>" --at "<day time>"
        python signing.py make    <record.json> [--out <folder>] [--png]   the pages, the certificate, the original attached
        python signing.py seal    <record.json>                 a time stamp over the whole file (sends a hash, no content)
        python signing.py hand    <record.json> <signer>        prints the message that brings the signer the sealed copies
        python signing.py verify  <sealed.pdf> [--record <record.json>] [--sha <SHA-256>]

The record (references/record.md gives its shape) is written by the commands; <signer> is the signer's `as` in it.
A reply counts only when every test holds: it is from the signer's one address; the receiving mail host itself found it
authentic for that address's domain; it answers the request that was sent; the signer's own words, not the text quoted
under them, carry this document's number, no number that was not asked, and the signing sentence; it came after the request.
A mark drawn on the PDF is no signature. Documents sent in one message have a record each, in one folder, named in `together`.
Exit: 0 done, accepted, or intact; 1 refused, broken, or a step out of order, with the reason, and a refused reply is
kept in the record; 2 a wrong command line; 3 the tests hold and the reply says more than the sentence, in its words, in
or under the quote, in its subject, in one of its versions or in a file: read it, then run again with --read.
Needs Python 3 alone for ask, sent, reply and confirm; open needs PyMuPDF; make needs it and Playwright with a Chrome or
Edge; seal and verify need it and pyHanko.
"""
import argparse
import datetime
import difflib
import email
import email.policy
import email.utils
import hashlib
import html
import json
import os
import re
import sys
import unicodedata

TSA = "http://timestamp.digicert.com"
CLOCKS = datetime.timedelta(minutes=2)  # what two machines' clocks may differ by
TEXT = {
    "en": dict(
        statement="I have read document {number} ({title}) and agree to it. I sign it electronically with this reply. {name}",
        consents="I have read document {number} ({title}) and agree to it. I marked each consent in it myself. I sign it electronically with this reply. {name}",
        subject="Signature request: {title} ({number})", all=", each of the {n} sentences", mixed=", and for {numbers} only the approval that it goes out",
        approve="I have read document {number} ({title}) and approve it for signature. {name}",
        ask_approve="{name},\n\nAttached, before it goes out for signature:\n\n{files}\n\nPlease read it to the end. To approve it, press reply on this message, from this "
                    "address, and write the following in the reply itself{all}:\n\n{statement}\n\nTo change something, say so in place of those words. Nothing goes out until "
                    "you send them.\n\n{sender}\n", subject_approve="Approval request: {title} ({number})",
        ask="{name},\n\nAttached for your signature:\n\n{files}\n\nPlease read it to the end. To sign, press reply on this message, from this address, and "
            "write the following in the reply itself{all}:\n\n{statement}\n\nThose words in the reply are the signature{mixed}. Please do not write or draw anything "
            "on the PDF, and do not send it back. To change something, or not to sign, reply and say so in place of those words. Nothing is signed "
            "until you send them.\n\nWhen everyone has signed, each of you receives the signed copy. Its certificate shows all of you the address each signer signed from and how we confirmed "
            "that it was them.\n\n{sender}\n",
        again="{name},\n\nThank you for your reply. It does not count as a signature yet, because the signature is the sentence itself, in a reply from this address. "
              "Nothing is needed on the file.\n\nPlease press reply on this message and send just the following{all}, as it stands and with no attachment:\n\n{statement}\n\n"
              "To change something, or not to sign, say so in place of those words.\n\n{sender}\n",
        remind="{name},\n\nA reminder of our request of {at}, which still waits for your reply. The document is attached to that message.\n\nOnce you have read it to the end, press "
               "reply on this message, from this address, and send the following{all}, as it stands and with no attachment:\n\n{statement}\n\n"
               "To change something, or not to sign, say so in place of those words.\n\n{sender}\n",
        file="{title}, document {number}\nSHA-256 of the file: {sha}",
        subject_hand="Signed copy: {numbers}",
        hand="{name},\n\nEveryone has signed. The signed copy is attached:\n\n{files}\n\nThe certificate at the end of each file says who signed, from which account, when, and how it was "
             "confirmed.\n\nTo see that a file is unchanged: the signature panel of a PDF reader on a computer shows the time stamp, the file attached inside the PDF is the original "
             "that was read before signing, and the SHA-256 of the file is the value above. A phone may show neither the panel nor the attachment.\n\nPlease keep the file as it is, "
             "with this message: a copy that is edited and saved, or printed to a new PDF, loses the seal.\n\n{sender}\n",
        cert="Certificate of electronic signature", no="Document {number}", h=["1. Document", "2. Signers", "3. What was done", "4. How to check this copy"],
        doc=["Document", "Pages", "SHA-256 of the original"], who=["Role", "Name", "Account", "How it was confirmed", "Signed at"], log=["Time", "What", "How"],
        reply="Reply from the account by email", end="{names} signed the document above electronically.", also=" and ",
        notes=["Each signer agreed, by a reply from the account above, to the document of this number and to signing it electronically.",
               "The original each signer received is attached to this PDF. The SHA-256 of that file is the value above.",
               "This PDF is sealed with a time stamp ({tsa}). A change made after the seal shows when the PDF's signature is checked.",
               "The messages themselves are kept by {org}. Times are in {zone}."],
        filled="The pages before this certificate are the original with its signature fields filled in; nothing else in them differs.",
        asked="Sent the request to {name}", signed="{name} signed", asked_approve="Asked {name} to approve", signed_approve="{name} approved", confirmed="{name} confirmed", mail="Email", mark=["(signed electronically)", "(to be signed electronically)"]),
    "ko": dict(
        statement="{number} 문서({title})를 읽고 그 내용에 동의하며, 이 회신으로 전자서명합니다. {name}",
        consents="{number} 문서({title})를 읽고 그 내용에 동의하며, 동의 여부는 항목마다 제가 직접 골랐고, 이 회신으로 전자서명합니다. {name}",
        subject="서명 요청: {title} ({number})", all="{n}개 문장을 모두 ", mixed=" {numbers} 문서의 문장은 서명이 아니라 서명을 진행해도 된다는 승인입니다.",
        approve="{number} 문서({title})를 읽었으며, 이 문서로 서명을 진행하는 것을 승인합니다. {name}",
        ask_approve="{name} 님,\n\n서명을 요청하기 전에 확인하실 문서를 첨부하여 보내 드립니다.\n\n{files}\n\n문서를 끝까지 읽고, 승인하려면 이 메일에 이 주소로 회신하면서 본문에 다음과 같이 "
                    "{all}그대로 적어 주세요.\n\n{statement}\n\n고칠 내용이 있으면 문장 대신 그렇게 적어 주세요. 회신하기 전에는 서명을 요청하지 않습니다.\n\n{sender}\n",
        subject_approve="승인 요청: {title} ({number})",
        ask="{name} 님,\n\n서명하실 문서를 첨부하여 보내 드립니다.\n\n{files}\n\n문서를 끝까지 읽고, 서명하려면 이 메일에 이 주소로 회신하면서 본문에 다음과 같이 {all}그대로 "
            "적어 주세요.\n\n{statement}\n\n회신 본문에 적은 이 문장이 서명입니다.{mixed} PDF에는 아무것도 쓰거나 그리지 말고, 파일을 다시 첨부하지 않아도 됩니다. 고칠 내용이 있거나 "
            "서명하지 않으려면 문장 대신 그렇게 적어 주세요. 회신하기 전에는 서명한 것이 되지 않습니다.\n\n모두 서명하면 서명본을 각자에게 보내 드립니다. "
            "서명본의 확인서에는 서명한 분마다 메일 주소와 본인 확인 방법이 적히며, 서명본을 받는 분은 누구나 이 내용을 볼 수 있습니다.\n\n{sender}\n",
        again="{name} 님,\n\n회신해 주셔서 감사합니다. 서명은 이 주소에서 보내는 회신 본문의 문장이라서, 보내 주신 메일로는 아직 서명이 되지 않았습니다. 파일에는 아무것도 하지 않으셔도 됩니다."
              "\n\n이 메일에 답장을 눌러 파일 없이 아래 문장만 모두 그대로 적어 보내 주세요.\n\n{statement}\n\n고칠 내용이 있거나 서명하지 않으려면 문장 대신 그렇게 적어 주세요.\n\n{sender}\n",
        remind="{name} 님,\n\n{at}에 보내 드린 요청에 아직 회신이 없어 다시 알려 드립니다. 문서는 그 메일에 첨부되어 있습니다.\n\n문서를 끝까지 읽으신 뒤, 이 메일에 이 주소로 회신하면서 "
               "본문에 아래 문장을 {all}그대로 적어 주세요. 파일은 첨부하지 않으셔도 됩니다.\n\n{statement}\n\n고칠 내용이 있거나 서명하지 않으려면 문장 대신 그렇게 적어 주세요.\n\n{sender}\n",
        file="{title}, 문서 번호 {number}\n파일의 SHA-256: {sha}",
        subject_hand="서명본 전달: {numbers}",
        hand="{name} 님,\n\n서명이 모두 끝나 서명본을 첨부하여 보내 드립니다.\n\n{files}\n\n파일 끝의 전자서명 확인서에 누가 어느 계정에서 언제 서명했고 본인 확인을 어떻게 했는지 적혀 있습니다."
             "\n\n파일이 바뀌지 않았는지는 이렇게 확인하실 수 있습니다. 컴퓨터의 PDF 프로그램에서는 서명 패널에 시각 도장이 보이고, PDF의 첨부 파일에는 서명하기 전에 읽으신 원본이 들어 있습니다. "
             "파일의 SHA-256이 위 값과 같으면 보내 드린 그대로입니다. 휴대폰에서는 서명 패널과 첨부 파일이 보이지 않을 수 있습니다.\n\n받으신 파일을 이 메일과 함께 그대로 보관해 주세요. "
             "고쳐서 저장하거나 인쇄해서 새로 만든 PDF에서는 봉인이 사라집니다.\n\n{sender}\n",
        cert="전자서명 확인서", no="문서 번호 {number}", h=["1. 문서", "2. 서명한 사람", "3. 진행 기록", "4. 이 서명본을 확인하는 방법"],
        doc=["문서 이름", "쪽수", "원본의 SHA-256"], who=["구분", "성명", "서명 계정", "본인 확인", "서명 시각"], log=["시각", "내용", "방법"],
        reply="해당 계정에서 보낸 이메일 회신", end="{names} 위 문서에 전자서명하였음을 확인합니다.", also=", ",
        notes=["서명한 사람은 위 계정에서 보낸 회신으로 이 번호의 문서에 동의하고 전자서명으로 서명하는 데 동의하였다.",
               "서명한 사람이 받은 원본은 이 PDF에 첨부 파일로 들어 있으며, 그 파일의 SHA-256은 위 값과 같다.",
               "이 PDF는 시각 도장({tsa})으로 봉인하였다. 봉인한 후에 수정하면 PDF의 서명 검증에서 드러난다.",
               "주고받은 메일의 원본은 {org}에서 보관한다. 시각은 {zone} 기준이다."],
        filled="이 확인서 앞의 쪽은 원본의 서명란에 성명과 서명 시각을 적은 것이며, 그 밖의 내용은 원본과 같다.",
        asked="{name}에게 서명 요청", signed="{name} 서명", asked_approve="{name}에게 승인 요청", signed_approve="{name} 승인", confirmed="{name} 본인 확인", mail="이메일", mark=["(전자서명)", "(전자서명 예정)"]),
}
CSS = """
* { box-sizing: border-box; }
body { margin: 0; font-family: %LATIN%'Malgun Gothic', 'Apple SD Gothic Neo', 'Noto Sans KR', 'Noto Sans CJK KR', Arial, sans-serif; color: #111;
       font-size: 9.4pt; line-height: 1.55; word-break: keep-all; overflow-wrap: break-word; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
h1 { text-align: center; font-size: 17pt; margin: 0 0 1.5mm; } .no { text-align: center; color: #333; margin: 0 0 6mm; }
h2 { font-size: 10.4pt; margin: 6mm 0 1.6mm; break-after: avoid; }
table { width: 100%; border-collapse: collapse; font-size: 8.8pt; line-height: 1.45; } tr { break-inside: avoid; }
th, td { border: .2mm solid #888; padding: 1.5mm 2.2mm; text-align: left; vertical-align: middle; } th { background: #f3f3f3; font-weight: 600; text-align: center; }
.sha { font-size: 8.2pt; } ol { margin: 0; padding-left: 5mm; } li { margin-bottom: 1mm; } .t { white-space: nowrap; }
.end { text-align: center; margin-top: 9mm; font-size: 10.4pt; break-inside: avoid; } .end b { display: block; margin-top: 3mm; font-size: 12.5pt; }
"""


class Stop(Exception):
    """A step that cannot go on; the reason is what the person reads."""


def nfc(s):
    return unicodedata.normalize("NFC", s or "")


def flat(s):
    return " ".join(re.sub(r"[\u200b\u2060\ufeff]", "", nfc(s)).replace("\u00a0", " ").split()).casefold()


def tight(s):
    """The characters alone: a mail program breaks a long line where it likes, inside a Korean word too."""
    return flat(s).replace(" ", "")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def file_bytes(path):
    try:
        with open(path, "rb") as f:
            return f.read()
    except OSError as err:
        raise Stop(f"{path}: cannot be read: {err.strerror}")


class Record:
    def __init__(self, path):
        self.path, self.dir = path, os.path.dirname(os.path.abspath(path))
        try:
            self.d = json.loads(file_bytes(path).decode("utf-8"))
        except ValueError as err:
            raise Stop(f"{path}: not JSON: {err}")
        lacks = [k for k in ("number", "title", "lang", "organization", "original", "receivedBy", "zone", "signers") if not self.d.get(k)]
        if lacks:
            raise Stop(f"{path}: no {', '.join(lacks)}")
        for s in self.d["signers"]:
            if not all(s.get(k) for k in ("as", "role", "name", "address")):
                raise Stop(f"{path}: a signer has as, role, name and address: {json.dumps(s, ensure_ascii=False)}")
        if len({s["address"].casefold() for s in self.d["signers"]}) < len(self.d["signers"]):
            raise Stop("two signers have one address: a reply from it would not say which of them signed")
        if "consents" in self.d:
            raise Stop("consents stands at the signer who marked them, as approves does: nobody else says that they did")
        if all(s.get("approves") for s in self.d["signers"]):
            raise Stop("nobody in the record signs the document: `approves` is for someone of the sender's side who only lets it go out")
        self.w = TEXT.get(self.d["lang"], TEXT["en"])

    def at(self, name):
        return os.path.join(self.dir, name)

    def stem(self):
        """The number as a file name can hold it: HR/2027/3 becomes HR-2027-3."""
        return re.sub(r'[\\/:*?"<>|\s]+', "-", self.d["number"])

    def save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.d, f, ensure_ascii=False, indent=2)
            f.write("\n")

    def signer(self, key):
        for s in self.d["signers"]:
            if s["as"] == key:
                return s
        raise Stop(f"no signer {key}: {', '.join(s['as'] for s in self.d['signers'])}")

    def zone(self):
        try:
            from zoneinfo import ZoneInfo
            return ZoneInfo(self.d["zone"])
        except Exception:
            raise Stop(f"zone {self.d['zone']}: a name such as Asia/Seoul or America/Chicago (on Windows, with the package tzdata)")

    def time(self, when):
        return when.astimezone(self.zone()).strftime("%Y-%m-%d %H:%M:%S")

    def moment(self, at):
        return datetime.datetime.strptime(at, "%Y-%m-%d %H:%M:%S").replace(tzinfo=self.zone())

    def request_set(self):
        """The records of the documents sent in one message with this one, this one among them, in the order they are named."""
        names = [n for n in self.d.get("together", []) if os.path.basename(n) != os.path.basename(self.path)]
        if any(os.path.dirname(n) for n in names):
            raise Stop("together: the records of one message stand in one folder, with one mail folder")
        return sorted([self] + [Record(self.at(n)) for n in names], key=lambda r: r.d["number"])

    def log(self, by, at, what, how):
        self.d.setdefault("log", []).append({"by": by, "at": at, "what": what, "how": how})
        self.d["log"].sort(key=lambda e: e["at"])

    def bound(self):
        """The document's bytes, held to the hash its number was given for."""
        if not self.d.get("sha256"):
            raise Stop("the document has no hash yet: run open")
        data = file_bytes(self.at(self.d["original"]))
        if sha(data) != self.d["sha256"]:
            raise Stop(f"{self.d['original']} changed after {self.d['number']} was given to it: a changed document takes a new number and a new record")
        return data

    def statement(self, s):
        usual = self.w["approve"] if s.get("approves") else self.d.get("statement") or self.w["consents" if s.get("consents") else "statement"]
        return (s.get("statement") or usual).format(number=self.d["number"], title=self.d["title"], name=s["name"])


# messages ------------------------------------------------------------------------------------------------------
def message(path):
    msg = email.message_from_bytes(file_bytes(path), policy=email.policy.default)
    try:
        sender = msg.get("From")
    except ValueError as err:
        raise Stop(f"{path}: its From cannot be read as an address ({err}): it counts for nobody")
    if not sender:
        raise Stop(f"{path}: not a mail message as it arrived (a raw .eml with its headers is needed, not a copy of its text)")
    return msg


def addresses(msg, *fields):
    try:
        return [a.casefold() for _, a in email.utils.getaddresses([str(v) for f in fields for v in msg.get_all(f, [])]) if a]
    except ValueError as err:
        raise Stop(f"its {', '.join(fields)} cannot be read as addresses ({err}): it counts for nobody")


def ids(text):
    return re.findall(r"<[^<>\s]+>", str(text or ""))


def contents(msg):
    """(texts, files) of a message, however deep they stand: {"plain": its lines, "html": its lines}, each kind joined in the
    order of the parts, and (name, bytes, whether it is a PDF) for all that is no text of the message itself."""
    texts, files = {}, []

    def go(part):
        kind = part.get_content_type()
        if kind.startswith("multipart/") and isinstance(part.get_payload(), list):
            for x in part.get_payload():
                go(x)
            return
        name = part.get_filename()
        if kind in ("text/plain", "text/html") and not name and part.get_content_disposition() != "attachment":
            data = part.get_payload(decode=True) or b""
            try:
                text = data.decode(part.get_content_charset() or "utf-8", "replace")
            except LookupError:
                text = data.decode("utf-8", "replace")
            texts.setdefault(kind[5:], []).extend(lines_of(text, kind == "text/html"))
        else:
            data = part.as_bytes() if kind == "message/rfc822" else part.get_payload(decode=True) or b""
            files.append((name or f"a part with no name ({kind})", data, kind == "application/pdf" or (name or "").casefold().endswith(".pdf") or data[:5] == b"%PDF-"))

    go(msg)
    return texts, files


def lines_of(part_text, is_html):
    if is_html:
        part_text = re.sub(r"(?is)<(style|script|head)\b.*?</\1>", "", part_text)
        part_text = re.sub(r"(?is)<(s|strike|del)\b[^>]*>.*?</\1>|<(\w+)\b[^>]*line-through[^>]*>.*?</\2>", " [words struck out] ", part_text)
        part_text = re.sub(r"(?i)<blockquote\b[^>]*>|<div[^>]+(?:gmail_quote|divRplyFwdMsg|appendonsend|yahoo_quoted)[^>]*>|<hr\b[^>]*>", "\n> \n", part_text)
        part_text = html.unescape(re.sub(r"(?s)<[^>]+>", " ", re.sub(r"(?i)<br\s*/?>|</p>|</div>|</blockquote>", "\n", part_text)))
    return nfc(part_text).replace("\r\n", "\n").replace("\r", "\n").split("\n")


DATE_LABEL, SUBJECT_LABEL = r"Sent|Date|보낸 ?날짜|날짜", r"Subject|제목"
LABEL = rf"\s*\**\s*(From|To|Cc|Bcc|{DATE_LABEL}|{SUBJECT_LABEL}|보낸 ?사람|받는 ?사람|참조)\s*\**\s*:\s*(.*)"
PREFIX = r"(?:\s*(?:re|fwd?|aw|sv|회신|답장|전달)\s*(?:\[\d+\])?\s*:)*\s*"
QUOTE_WORDS = set("original message forwarded wrote on at 원본 메시지 메일 전달된 작성 님이 님".split())
DATE_WORDS = set(("jan feb mar apr may jun jul aug sep sept oct nov dec january february march april june july august september october november december "
                  "mon tue wed thu fri sat sun monday tuesday wednesday thursday friday saturday sunday am pm at "
                  "gmt utc est edt cst cdt mst mdt pst pdt bst cet cest kst "
                  "년 월 일 시 분 초 오전 오후 화 수 목 금 토 월요일 화요일 수요일 목요일 금요일 토요일 일요일").split())


def tokens(text):
    return re.findall(r"[^\W\d_]+|\d+", flat(text))


class Quote:
    """What a reply may repeat of the request without saying anything: its lines, whole or wrapped by a mail program, and the
    line or the headers a program sets above them, made of the request's own names, addresses, subject and dates."""

    def __init__(self, request, also, sentences, names):
        texts, files = contents(request)
        self.subject = tight(str(request.get("Subject", "")))
        lines = [x for x in map(tight, (texts.get("plain") or texts.get("html") or []) + [y for x in also for y in x.split("\n")]) if x] + [tight(f"<{name}>") for name, _, _ in files] + ([self.subject] if self.subject else [])
        self.text, self.starts, self.ends, self.sentences, self.at = "", [], set(), sentences, 0
        for x in lines:
            self.starts.append(len(self.text))
            self.text += x
            self.ends.add(len(self.text))
        self.names = {t for v in [*names, *(str(v) for h in ("From", "To", "Cc") for v in request.get_all(h, []))] for t in tokens(v) if not t.isdigit()}
        year = re.search(r"\b(\d{4})\b", str(request.get("Date", "")))
        self.year = int(year.group(1)) if year else 0

    def has(self, line, after, start=False):
        """Whether the line is the request's own: a whole line of it, or a piece that the next line goes on from."""
        for at in ([] if start else [self.at]) + self.starts:
            if self.text.startswith(line, at):
                end = at + len(line)
                if after and self.text.startswith(after, end) or not start and end in self.ends:
                    self.at = end
                    return True
        return False

    def dates(self, words):
        return all(w in DATE_WORDS or w.isdigit() and (len(w) <= 2 or len(w) == 4 and (abs(int(w) - self.year) <= 1 or re.fullmatch(r"[01]\d[0134][05]", w))) for w in words)

    def frame(self, lines, i, begun):
        """How many lines from i on a mail program set above the quote, saying nothing of its own."""
        bare = [re.sub(r"^[>\s]+", "", x) for x in lines[i:i + 4]]
        if re.fullmatch(r"[-_=\s]+", bare[0]):
            return 1 if begun or re.fullmatch(r"\s*_{8,}\s*", bare[0]) else 0
        if re.match(r"-{2,}", bare[0]) and set(tokens(bare[0])) <= QUOTE_WORDS:
            return 1
        head = re.fullmatch(LABEL, bare[0], re.I)
        if head and (begun or re.match(r"\**(From|보낸)", bare[0], re.I) and any(re.match(rf"\s*\**\s*({DATE_LABEL})\s*\**\s*:", x, re.I) for x in bare[1:])):
            label, value = head.groups()
            if re.fullmatch(SUBJECT_LABEL, label, re.I):
                value = tight(re.sub(PREFIX, "", flat(value), count=1))
                return 1 if self.subject.startswith(value) or self.has(value, tight(bare[1]) if len(bare) > 1 else "") else 0
            if re.fullmatch(DATE_LABEL, label, re.I):
                return 1 if self.dates(tokens(value)) and any(re.fullmatch(LABEL, x, re.I) for x in bare[1:]) else 0
            return 1 if set(tokens(value)) <= self.names else 0
        for n in (1, 2, 3):
            one = " ".join(bare[:n])
            if re.match(r"(On\b|\d{4}\b|\d{4}년)", one) and re.search(r"(wrote|작성)\s*:?\s*$", one):
                return n if self.dates([w for w in tokens(one) if w not in self.names | QUOTE_WORDS]) else 0
        return 0


def own_words(lines, quote):
    """The reply's new words above what it quotes, and whatever new words stand under or inside the quote."""
    own, under, begun, i = [], [], False, 0
    quote.at = 0
    while i < len(lines):
        line = lines[i]
        begun = begun or bool(re.match(r"\s*>", line))
        bare = re.sub(r"^[>\s]+", "", line)
        said = tight(bare)
        after = next((x for x in (tight(re.sub(r"^[>\s]+", "", y)) for y in lines[i + 1:]) if x), "")
        framed = quote.frame(lines, i, begun) if said else 0
        if framed:
            begun, i = True, i + framed
            continue
        if said and begun:
            if not quote.has(said, after):
                under.append(bare)
        elif said and not any(said in q for q in quote.sentences) and quote.has(said, after, start=True):
            begun = True  # a quote with no mark: two lines of the request, one after the other
        elif not begun:
            own.append(line)
        i += 1
    return "\n".join(own).strip(), "\n".join(under).strip()


def outside_quotes(value):
    """A header's words with what stands in quotation marks and in comments taken out: a sender chooses those words."""
    out, depth, quoted, skip = "", 0, False, False
    for ch in str(value):
        if skip:
            skip = False
        elif ch == "\\":
            skip = True
        elif ch == '"':
            quoted = not quoted
            out += " " if not depth else ""
        elif quoted:
            continue
        elif ch in "()":
            depth = max(0, depth + (1 if ch == "(" else -1))
            out += " "
        elif not depth:
            out += ch
    return "" if quoted or depth else out  # one left open could hide what follows it


def result_header(value):
    """(who wrote it, its results); Exchange Online writes them with no name before them, which is no-id here."""
    value = outside_quotes(value)
    first, _, rest = value.partition(";")
    return ("no-id", value) if "=" in first else (first.split()[0].casefold() if first.split() else "", rest)


def authenticated(msg, host, domain):
    """What the receiving host found. Only the topmost header of its own is read: one lower down may have come with the message."""
    above = []
    for value in msg.get_all("Authentication-Results", []):
        name, rest = result_header(value)
        if name != host.casefold() or name == "no-id" and above:  # one with no name is the host's only at the top
            above.append(name or "no name")
            continue
        found = {}
        for part in rest.split(";"):
            m = re.match(r"\s*(dmarc|dkim|spf)\s*=\s*(\w+)", part, re.I)
            if m:
                d = re.search(r"header\.(?:from|d|i)\s*=\s*@?([\w.-]*@)?([\w.-]+)", part, re.I)
                found.setdefault(m.group(1).lower(), []).append((m.group(2).lower(), d.group(2).casefold() if d else ""))
        said = ("; ".join(f"{k}={r}{' ' + d if d else ''}" for k, v in found.items() for r, d in v) or "nothing") + (f" (under a header of {', '.join(above)}: see that this host stands behind it)" if above else "")
        dmarc = found.get("dmarc", [])
        if dmarc:
            return all(r == "pass" for r, _ in dmarc) and any(d == domain for _, d in dmarc), said
        return any(r == "pass" and d == domain for r, d in found.get("dkim", [])), said
    return False, f"no result written by {host}"


def arrived(msg):
    for value in msg.get_all("Received", []):
        try:
            when = email.utils.parsedate_to_datetime(str(value).rsplit(";", 1)[1].strip())
            return when if when.tzinfo else when.replace(tzinfo=datetime.timezone.utc)
        except (IndexError, TypeError, ValueError):
            continue
    return None


def numbers_like(number, text):
    """Every token of the text shaped as this document number is (letters stay letters, digits digits)."""
    shape = re.sub(r"\d+", lambda _: r"\d+", re.escape(nfc(number)))
    return set(re.findall(r"(?<![A-Za-z0-9])" + shape + r"(?![A-Za-z0-9])", nfc(text), re.I))


# commands ------------------------------------------------------------------------------------------------------
def cmd_check(a):
    import fitz  # noqa: F401
    import pyhanko  # noqa: F401
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = launch(p)
        browser.close()
    print("ok      the tools: pyHanko, PyMuPDF, Playwright and a browser that starts")
    if not a.mail:
        return 0
    msg = message(a.mail)
    host = next((result_header(v)[0] for v in msg.get_all("Authentication-Results", [])), None)
    if not host:
        print("REFUSED the test message carries no Authentication-Results: it was sent to oneself, or saved from the sent folder. Send it between two mailboxes")
        return 1
    good, said = authenticated(msg, host, addresses(msg, "From")[0].rsplit("@", 1)[-1])
    print(f"{'ok     ' if good else 'REFUSED'} {addresses(msg, 'From')[0]}: {said}\nreceivedBy: {host}")
    return 0 if good else 1


def cmd_open(r, a):
    import fitz
    data = file_bytes(r.at(r.d["original"]))
    if r.d.get("sha256") and r.d["sha256"] != sha(data):
        r.bound()
    with fitz.open(stream=data, filetype="pdf") as pdf:
        if pdf.embfile_count():
            raise Stop(f"{r.d['original']} carries files of its own: have it made without them, since the signed copy carries one, the original")
        r.d["sha256"], r.d["pages"] = sha(data), pdf.page_count
    r.save()
    print(f"{r.d['number']}: {r.d['original']}, {r.d['pages']} pages, SHA-256 {r.d['sha256']}")
    return 0


def signed_before(docs):
    """(name, when they replied) of everyone who signs before this signer, in any document of the message: nobody is asked before all of them have."""
    out = []
    for x, y in docs:
        for before in x.d["signers"][:x.d["signers"].index(y)]:
            if not before.get("reply"):
                raise Stop(f"{before['name']} ({before['role']}) signs {x.d['number']} before {y['name']} and has not: the request waits for that signature")
            out.append((before["name"], x.moment(before["reply"]["at"])))
    return out


def once_more(r, s, docs):
    """What goes out after a request: to someone whose reply was no signature, and to someone who has not replied."""
    every = r.w["all"].format(n=len(docs)) if len(docs) > 1 else ""
    return [r.w[k].format(name=s["name"], statement="\n".join(x.statement(y) for x, y in docs), all=every, at=s["request"]["at"][:16],
                          sender=r.d.get("sender") or r.d["organization"]) for k in ("again", "remind")]


def cmd_ask(r, a):
    r.bound()
    s = r.signer(a.signer)
    docs = [(x, x.signer(a.signer)) for x in r.request_set()]
    if all(y.get("reply") for _, y in docs):
        raise Stop(f"{s['name']} has replied for {'each of these documents' if len(docs) > 1 else 'this document'} already, at {s['reply']['at']}")
    docs = [(x, y) for x, y in docs if not y.get("reply")]
    for x, y in docs:
        x.bound()
        if y["address"].casefold() != s["address"].casefold():
            raise Stop(f"{y['name']} has another address in {x.d['number']}: one message goes to one address")
    signed_before(docs)
    approves = [x.d["number"] for x, y in docs if y.get("approves")]
    kind = "_approve" if len(approves) == len(docs) else ""
    subject = r.w["subject" + kind]
    subject = subject.format(title=docs[0][0].d["title"], number=docs[0][0].d["number"]) if len(docs) == 1 else subject.split("{")[0] + ", ".join(x.d["number"] for x, _ in docs)
    files = "\n\n".join(r.w["file"].format(title=x.d["title"], number=x.d["number"], sha=x.d["sha256"]) for x, _ in docs)
    lines = "\n".join(x.statement(y) for x, y in docs)
    every = r.w["all"].format(n=len(docs)) if len(docs) > 1 else ""
    mixed = r.w["mixed"].format(numbers=", ".join(approves)) if approves and not kind else ""
    if a.again:
        if not s.get("request"):
            raise Stop(f"{s['name']} has not been asked yet: run ask without --again")
        wrote = any(e["signer"] == s["as"] for x, _ in docs for e in x.d.get("refused", []) + x.d.get("toRead", []))
        print(f"To: {s['address']}\nAnswer: the request in the thread, or a reply of theirs that answers it, with no file\n\n"
              + once_more(r, s, docs)[0 if wrote else 1])
        return 0
    print(f"To: {s['address']}\nSubject: {subject}\n" + "".join(f"Attach: {x.at(x.d['original'])}\n" for x, _ in docs) + "\n"
          + r.w["ask" + kind].format(name=s["name"], files=files, statement=lines, all=every, mixed=mixed, sender=r.d.get("sender") or r.d["organization"]))
    return 0


def cmd_sent(r, a):
    r.bound()
    s, msg, problems = r.signer(a.signer), message(a.file), []
    if s.get("reply"):
        raise Stop(f"{s['name']} already {'approved' if s.get('approves') else 'signed'} at {s['reply']['at']}, by the request recorded before that")
    earlier = signed_before([(x, y) for x in r.request_set() for y in [x.signer(a.signer)] if not y.get("reply")])
    went, (texts, files) = addresses(msg, "To", "Cc", "Bcc"), contents(msg)
    if went != [s["address"].casefold()]:
        problems.append(f"it went to {', '.join(went) or 'nobody'}, not to {s['address']} alone")
    if r.d["sha256"] not in [sha(data) for _, data, _ in files]:
        problems.append(f"the file attached to it is not {r.d['original']} (its SHA-256 differs, or nothing is attached)")
    if not ids(msg.get("Message-ID")):
        problems.append("it has no Message-ID: use the copy in the mailbox's sent folder, not the draft")
    if not any(tight(r.statement(s)) in tight(" ".join(x)) for x in texts.values()):
        problems.append("it does not carry the signing sentence the reply is held to")
    when = email.utils.parsedate_to_datetime(str(msg["Date"])) if msg.get("Date") else None
    if when is None:
        problems.append("it has no date")
    else:
        when = when if when.tzinfo else when.replace(tzinfo=datetime.timezone.utc)
        for name, at in earlier:
            if when < at - CLOCKS:
                problems.append(f"it went out at {r.time(when)}, before {name} signed at {r.time(at)}: send the request anew, and record that one")
    if problems:
        raise Stop("not the request:\n  - " + "\n  - ".join(problems))
    if s.get("request"):
        r.d["log"] = [e for e in r.d.get("log", []) if e != s["request"].get("logged")]
    entry = {"by": s["as"], "at": r.time(when), "what": r.w["asked_approve" if s.get("approves") else "asked"].format(name=s["name"]), "how": r.w["mail"]}
    s["request"] = {"messageId": ids(msg["Message-ID"])[0], "at": entry["at"], "file": os.path.relpath(a.file, r.dir), "sha256": sha(file_bytes(a.file)), "logged": entry}
    r.log(**entry)
    r.save()
    known = {x.d.get("sha256") for x in r.request_set()}
    for name, data, _ in files:
        if sha(data) not in known:
            print(f"note: {name} went with it and is no document of this request, or one whose record was not opened yet: the signer must not take it for one of these")
    print(f"request to {s['name']} recorded: {s['request']['messageId']}, {entry['at']}")
    return 0


def cmd_reply(r, a):
    r.bound()
    s, msg = r.signer(a.signer), message(a.file)
    if not s.get("request"):
        raise Stop(f"no request to {s['name']} is recorded: run sent with the copy of the request first")
    if s.get("reply"):
        raise Stop(f"{s['name']} already {'approved' if s.get('approves') else 'signed'} at {s['reply']['at']}")
    asked_for, sheets = message(r.at(s["request"]["file"])), r.request_set()
    one_request, address, statement = [x.statement(x.signer(a.signer)) for x in sheets], s["address"].casefold(), r.statement(s)
    names = [str(v) for x in sheets for y in x.d["signers"] for v in (y["name"], y["address"])] + [r.d["organization"], r.d.get("sender", "")]
    quote = Quote(asked_for, once_more(r, s, [(x, x.signer(a.signer)) for x in sheets]), [tight(x) for x in one_request], names)
    (texts, files), said_in = contents(msg), {}
    for kind, lines in texts.items():
        own, under = own_words(lines, quote)
        rest = tight(own)
        for line in one_request:
            rest = rest.replace(tight(line), "")
        said_in[kind] = {"own": own, "under": under, "rest": "" if rest == tight(s["name"]) else rest, "signs": tight(statement) in tight(own)}  # the signer's own name alone says nothing more
    first = next((x for x in said_in.values() if x["signs"]), next(iter(said_in.values()), {"own": "", "under": "", "rest": "", "signs": False}))
    words, written = first["own"], first["signs"]
    sender = addresses(msg, "From")
    authentic, said = authenticated(msg, r.d["receivedBy"], address.rsplit("@", 1)[-1])
    if not authentic and sender != [address] and len(sender) == 1 and authenticated(msg, r.d["receivedBy"], sender[0].rsplit("@", 1)[-1])[0]:
        said += "; no forgery, it is authentic for its own domain, which is not the signer's"
    answers = set(ids(msg.get("In-Reply-To")) + ids(msg.get("References")))
    seen = numbers_like(r.d["number"], words) | ({r.d["number"]} if written and r.d["number"] in statement else set())
    others = {n for n in seen if n.casefold() not in {nfc(x.d["number"]).casefold() for x in sheets}}
    figures = others if written and not re.search(r"[^\W\d_]", r.d["number"]) else set()  # a number of digits alone looks like a phone number too: read, not refused
    others = others - figures
    named = nfc(r.d["number"]).casefold() in {n.casefold() for n in seen}
    when, asked = arrived(msg), r.moment(s["request"]["at"])
    used = [x["name"] for x in r.d["signers"] if x is not s and x.get("reply", {}).get("messageId") in ids(msg.get("Message-ID"))]
    tests = [
        ("address", sender == [address], f"from {', '.join(sender)}; the signer's address is {address}"),
        ("authenticity", authentic, f"{r.d['receivedBy']} found: {said}"),
        ("answers the request", s["request"]["messageId"] in answers, "its In-Reply-To and References " + ("name the request" if s["request"]["messageId"] in answers else "do not name the request")),
        ("document number", named and not others, "the signer's own words name " + (", ".join(sorted(seen)) or "no document number") + f"; the document is {r.d['number']}"),
        ("signing sentence", written, "written as asked" if written else "not in the signer's own words above the quoted request"),
        ("time", when is not None and when >= asked - CLOCKS, f"arrived {r.time(when) if when else 'at no time the headers give'}; asked {s['request']['at']}"),
        ("used once", not used, f"already counted for {', '.join(used)}" if used else "first use"),
    ]
    for name, ok, why in tests:
        print(f"{'ok     ' if ok else 'REFUSED'} {name}: {why}")
    failed = [name for name, ok, _ in tests if not ok]
    marked = [name for name, data, is_pdf in files if is_pdf and sha(data) not in {x.d.get("sha256") for x in sheets}]
    if marked and not written:
        print(f"note: {', '.join(marked)} came back and is not the file that was sent: drawn on, or saved anew. A mark on the file is no signature. "
              "Ask once, kindly, in the same thread, for the sentence alone in the reply, with no file.")
    if failed:
        entry = {"signer": s["as"], "file": os.path.relpath(a.file, r.dir), "sha256": sha(file_bytes(a.file)), "why": failed}
        r.d["refused"] = [x for x in r.d.get("refused", []) if (x["signer"], x["sha256"]) != (entry["signer"], entry["sha256"])] + [entry]
        r.save()
        print(f"not a signature: {', '.join(failed)}. Nobody has signed by this reply.")
        return 1
    asked_subject, subject = flat(str(asked_for.get("Subject", ""))), re.sub(PREFIX, "", flat(str(msg.get("Subject", ""))), count=1)
    more = []
    if not asked_subject.startswith(subject):
        more.append(f"Subject: {msg['Subject']}")
    if first["rest"]:
        more.append(words)
    if first["under"]:
        more.append(f"--- under or inside the quoted request:\n{first['under']}")
    for kind, x in said_in.items():
        if x is not first and (tight(x["rest"]), tight(x["under"]), x["signs"]) != (tight(first["rest"]), tight(first["under"]), written):
            more.append(f"--- its {kind} version says something else:\n" + "\n".join(y for y in (x["own"], x["under"]) if y))
    if files:
        more.append("--- attached: " + ", ".join(name + (" (a PDF that is not the file that was sent)" if name in marked else "") for name, _, _ in files))
    if figures:
        more.append(f"--- {', '.join(sorted(figures))} has the shape of a document number: another document, or a phone number?")
    unread = {"signer": s["as"], "file": os.path.relpath(a.file, r.dir), "sha256": sha(file_bytes(a.file))}
    r.d["toRead"] = [x for x in r.d.get("toRead", []) if x != unread]
    if more and not a.read:
        r.d["toRead"].append(unread)
        r.save()
        print("the reply says more than the sentence:\n---\n" + "\n".join(more) + "\n---")
        print("Read it. A condition, a change or a doubt makes it no signature. Words that change nothing (a greeting, a signature block): run again with --read \"<what they say>\".")
        return 3
    if not r.d["toRead"]:
        del r.d["toRead"]
    entry = {"by": s["as"], "at": r.time(when), "what": r.w["signed_approve" if s.get("approves") else "signed"].format(name=s["name"]), "how": r.w["mail"]}
    s["reply"] = {"messageId": (ids(msg.get("Message-ID")) or [""])[0], "at": entry["at"], "file": os.path.relpath(a.file, r.dir), "sha256": sha(file_bytes(a.file)), "authenticity": said, **({"alsoSays": a.read} if a.read else {})}
    r.log(**entry)
    r.save()
    print(f"accepted: {s['name']} {'approved' if s.get('approves') else 'signed'} {r.d['number']} at {entry['at']} ({r.d['zone']})")
    return 0


def cmd_confirm(r, a):
    s = r.signer(a.signer)
    if not a.how or not a.at:
        raise Stop("--how and --at say how and when the person confirmed, as it happened")
    if not s.get("reply"):
        raise Stop(f"{s['name']} has not signed yet: what is confirmed is the signature")
    if not re.fullmatch(r"\d{4}-\d\d-\d\d \d\d:\d\d(:\d\d)?", a.at):
        raise Stop("--at is a day and a time as they were told, 2027-03-02 14:13, with the seconds only where they are known")
    if a.at[:16] < s["reply"]["at"][:16]:
        raise Stop(f"{s['name']} replied at {s['reply']['at']}: what is confirmed at {a.at} was not signed yet")
    r.d["log"] = [e for e in r.d.get("log", []) if not (e["by"] == s["as"] and e["what"] == r.w["confirmed"].format(name=s["name"]))]
    s["confirmed"] = {"how": a.how, "at": a.at}
    r.log(s["as"], a.at, r.w["confirmed"].format(name=s["name"]), a.how)
    r.save()
    print(f"recorded: {s['name']} confirmed by {a.how} at {a.at}")
    return 0


def certificate(r):
    d, w, e = r.d, r.w, lambda s: html.escape(str(s))
    sign = [s for s in d["signers"] if not s.get("approves")]
    done = [x for x in d["log"] if x["by"] in {s["as"] for s in sign}]
    head = lambda cells: "<tr>" + "".join(f"<th>{c}</th>" for c in cells) + "</tr>"
    who = "".join(f"<tr><td>{e(s['role'])}</td><td>{e(s['name'])}</td><td>{e(s['address'])}</td><td>{e(w['reply'])}"
                  + (f"<br>{e(s['confirmed']['how'])}" if s.get("confirmed") else "") + f"</td><td class='t'>{e(s['reply']['at'])}</td></tr>" for s in sign)
    log = "".join(f"<tr><td class='t'>{e(x['at'])}</td><td>{e(x['what'])}</td><td>{e(x['how'])}</td></tr>" for x in done)
    names = ", ".join(s["name"] for s in sign[:-1]) + (w["also"] if len(sign) > 1 else "") + sign[-1]["name"]
    if d["lang"] == "ko":
        last = ord(names[-1]) - 0xAC00
        names += "이(가)" if not 0 <= last < 11172 else "이" if last % 28 else "가"
    notes = "".join(f"<li>{e(n.format(tsa=d.get('tsa') or TSA, org=d['organization'], zone=d['zone']))}</li>" for n in w["notes"][:2] + ([w["filled"]] if d.get("filled") else []) + w["notes"][2:] + ([d["effect"]] if d.get("effect") else []))
    return (f"<!doctype html><html lang='{d['lang']}'><head><meta charset='utf-8'><style>{CSS.replace('%LATIN%', '' if d['lang'] == 'ko' else 'Helvetica, Arial, ')}</style></head><body><h1>{w['cert']}</h1><p class='no'>{e(w['no'].format(number=d['number']))}</p>"
            f"<h2>{w['h'][0]}</h2><table><colgroup><col style='width:24%'><col></colgroup><tr><th>{w['doc'][0]}</th><td>{e(d['title'])}</td></tr><tr><th>{w['doc'][1]}</th><td>{d['pages']}</td></tr>"
            f"<tr><th>{w['doc'][2]}</th><td class='sha'>{d['sha256']}</td></tr></table>"
            f"<h2>{w['h'][1]}</h2><table>{head(w['who'])}{who}</table><h2>{w['h'][2]}</h2><table>{head(w['log'])}{log}</table>"
            f"<h2>{w['h'][3]}</h2><ol>{notes}</ol><p class='end'>{e(w['end'].format(names=names))}<b>{e(d['organization'])}</b></p></body></html>")


BLANK = r"_{2,}|\((?:서명 ?또는 ?인|서명|인|signature)\)|(?:_+ ?)?년 ?(?:_+ ?)?월 ?(?:_+ ?)?일(?= |$)"  # beside the marks a document signed electronically carries


def signed_by(r):
    """(whether a text is nothing but the signers' names, the times their replies came), from the record."""
    names = sorted((tight(s["name"]) for s in r.d["signers"]), key=len, reverse=True)

    def named(text):
        text = tight(text)
        for name in names:
            text = text.replace(name, "")
        return not text

    return named, [s["reply"]["at"] for s in r.d["signers"] if s.get("reply")]


def differs(original, filled, named, times):
    """(what the pages say otherwise than the original, what became of its signature fields): a blank gives way, and a mark
    comes, or, where a blank gave way, beside a mark or after a label and its colon, a signer's name and the time the reply came."""
    loose = lambda x: r"\s*".join(map(re.escape, "".join(x.split())))
    marks = [(BLANK + "|" + "|".join(loose(w["mark"][1]) for w in TEXT.values()), "[blank]"), ("|".join(loose(w["mark"][0]) for w in TEXT.values()), "[signed]")]
    parts = "|".join(map(re.escape, sorted({t[:n] for t in times for n in (10, 16, 19)}, key=len, reverse=True) + ["[blank]", "[signed]"]))

    def words(pages):
        text = nfc(" ".join(w[4] for page in pages for w in page.get_text("words")))
        for pattern, sign in marks:
            text = re.sub(pattern, f" {sign} ", text, flags=re.I)
        return text.split()

    old, new, wrong, fields = words(original), words(filled), [], []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if op != "equal":
            lost, came = " ".join(old[i1:i2]), " ".join(new[j1:j2])
            right = not lost.replace("[blank]", "").strip() and (not came or "[blank]" in lost or "[signed]" in came or i1 and old[i1 - 1].endswith(":")) and all(named(x) for x in re.split(parts, came))
            (fields if right else wrong).append(f"\"{lost}\" became \"{came}\"")
    return wrong, fields


def drawn_otherwise(a, b):
    """{number: whether its words differ too} of the pages whose picture is not the same in both, and how to say them."""
    look = lambda page: page.get_pixmap(dpi=200).samples
    pages = {i + 1: a[i].get_text() != b[i].get_text() for i in range(min(len(a), len(b))) if look(a[i]) != look(b[i])}
    return pages, ", ".join(f"{i}{'' if words else ' (where no field was filled)'}" for i, words in pages.items())


def cmd_make(r, a):
    import fitz
    data = r.bound()
    waiting = [s["name"] for s in r.d["signers"] if not s.get("reply")]
    if waiting:
        raise Stop(f"not everyone has signed: {', '.join(waiting)}")
    for s in r.d["signers"]:
        for kind in ("request", "reply"):
            if sha(file_bytes(r.at(s[kind]["file"]))) != s[kind]["sha256"]:
                raise Stop(f"{s[kind]['file']} is not the message that was recorded")
        if not s.get("confirmed") and not s.get("approves"):
            print(f"note: {s['name']} was confirmed by the email alone, and the certificate says no more")
    original, out, other = fitz.open(stream=data, filetype="pdf"), fitz.open(stream=data, filetype="pdf"), {}
    if r.d.get("filled"):
        out = fitz.open(r.at(r.d["filled"]))
        wrong, fields = differs(original, out, *signed_by(r))
        if out.page_count != original.page_count:
            wrong.insert(0, f"{out.page_count} pages, and the original has {original.page_count}")
        if not wrong and not fields:
            raise Stop(f"{r.d['filled']}: no signature field is filled in it: leave filled out of the record, and the pages go in as they were sent")
        if wrong:
            raise Stop(f"{r.d['filled']} is not the signed document with its signature fields filled:\n  - " + "\n  - ".join(wrong)
                       + f"\nIn place of a blank, or after a label and its colon, it takes the signer's name, {r.w['mark'][0]} and the time of the reply, {signed_by(r)[1][-1]}, and nothing else.")
        other, told = drawn_otherwise(original, out)
        print(f"{r.d['filled']}, its fields:\n  - " + "\n  - ".join(fields))
    pdf = print_pdf(certificate(r), r.d.get("page", "A4"), f"{r.w['cert']}, {r.d['number']}")
    out.insert_pdf(fitz.open(stream=pdf, filetype="pdf"))
    out.embfile_add("original", data, filename=f"{r.stem()}-original.pdf", desc="The document as it was sent to each signer")
    out.set_metadata({"title": f"{r.d['title']} {r.d['number']}", "author": r.d["organization"]})
    folder = a.out or r.dir
    os.makedirs(folder, exist_ok=True)
    stem = os.path.join(folder, f"{r.stem()}-unsealed")
    out.save(stem + ".pdf", garbage=3, deflate=True)
    r.d["unsealed"] = {"file": os.path.relpath(stem + ".pdf", r.dir), "sha256": sha(file_bytes(stem + ".pdf"))}
    r.save()
    print("pdf:", stem + ".pdf", f"({out.page_count} pages); look at every page, then seal it")
    if a.png:
        for i, page in enumerate(out, 1):
            page.get_pixmap(dpi=110).save(f"{stem}-{i}.png")
        for i in other:
            original[i - 1].get_pixmap(dpi=110).save(f"{stem}-original-{i}.png")
        print(f"png: {stem}-1.png to -{out.page_count}.png")
    if other:
        print(f"page {told} is drawn otherwise than in the original, which a cover or a line can do too: look at each beside the original's"
              + (f", {stem}-original-<page>.png" if a.png else " (--png gives both)"))
    return 0


def launch(p):
    env = None
    if sys.platform == "darwin" and not os.environ.get("CFFIXED_USER_HOME"):  # a home of its own, so that Chrome does not wait for an approval on a screen nobody sees
        home = os.path.join(os.path.expanduser("~"), ".cache", "chrome-devtools-mcp", "home")
        os.makedirs(home, mode=0o700, exist_ok=True)
        env = {**os.environ, "CFFIXED_USER_HOME": home}
    for channel in ("chrome", "msedge", None):
        try:
            return p.chromium.launch(timeout=30000, env=env, **({"channel": channel} if channel else {}))
        except Exception:
            continue
    raise Stop("no Chrome, Edge or Chromium could be launched to print the certificate")


def print_pdf(page_html, size, foot):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = launch(p)
        tab = browser.new_page()
        tab.set_content(page_html)
        side = "17mm"
        footer = (f"<div style='width:100%;font-size:7.5px;color:#777;padding:0 {side};display:flex;justify-content:space-between;font-family:Arial,Malgun Gothic,Apple SD Gothic Neo,Noto Sans KR'>"
                  f"<span>{html.escape(foot)}</span><span><span class='pageNumber'></span> / <span class='totalPages'></span></span></div>")
        pdf = tab.pdf(format=size, print_background=True, display_header_footer=True, header_template="<span></span>", footer_template=footer,
                      margin=dict(top="17mm", bottom="17mm", left=side, right=side))
        browser.close()
    return pdf


def cmd_seal(r, a):
    from pyhanko.pdf_utils.incremental_writer import IncrementalPdfFileWriter
    from pyhanko.sign import signers, timestamps
    made = r.d.get("unsealed")
    if not made:
        raise Stop("nothing to seal: run make, and look at every page")
    source, tsa = r.at(made["file"]), r.d.get("tsa") or TSA
    target = source.replace("-unsealed.pdf", "-signed.pdf")
    if sha(file_bytes(source)) != made["sha256"]:
        raise Stop(f"{made['file']} changed after it was made: run make again")
    if os.path.exists(target):
        raise Stop(f"{target} is already there: a sealed copy is never written over")
    with open(source, "rb") as f:
        try:
            sealed = signers.PdfTimeStamper(timestamps.HTTPTimeStamper(tsa)).timestamp_pdf(IncrementalPdfFileWriter(f), "sha256").getvalue()
        except Exception as err:  # the service did not answer, or refused: nothing is written
            raise Stop(f"no time stamp from {tsa}: {err}; name another public RFC 3161 service as tsa in the record, and run make again, since the certificate names it")
    with open(target, "wb") as o:
        o.write(sealed)
    r.d["sealed"] = {"file": os.path.relpath(target, r.dir), "sha256": sha(sealed)}
    r.save()
    print(f"sealed: {target}\nSHA-256 of the sealed copy: {sha(sealed)}")
    return 0


def cmd_hand(r, a):
    s, docs = r.signer(a.signer), r.request_set()
    for x in docs:
        if not x.d.get("sealed"):
            raise Stop(f"{x.d['number']} has no sealed copy yet: run seal")
        if sha(file_bytes(x.at(x.d["sealed"]["file"]))) != x.d["sealed"]["sha256"]:
            raise Stop(f"{x.d['sealed']['file']} is not the copy that was sealed")
    files = "\n\n".join(r.w["file"].format(title=x.d["title"], number=x.d["number"], sha=x.d["sealed"]["sha256"]) for x in docs)
    print(f"To: {s['address']}\nSubject: {r.w['subject_hand'].format(numbers=', '.join(x.d['number'] for x in docs))}\n" + "".join(f"Attach: {x.at(x.d['sealed']['file'])}\n" for x in docs) + "\n"
          + r.w["hand"].format(name=s["name"], files=files, sender=r.d.get("sender") or r.d["organization"]))
    return 0


def cmd_verify(a):
    import fitz
    fitz.TOOLS.mupdf_display_errors(False)
    r, results, attached = Record(a.record) if a.record else None, [], None
    try:
        results += seal_tests(a.source)
    except Exception as err:
        results.append(("seal", False, f"cannot be read ({type(err).__name__}): the file is damaged, or has no seal"))
    try:
        with fitz.open(a.source) as pdf:
            names = pdf.embfile_names()
            attached = pdf.embfile_get(names[0]) if len(names) == 1 else None
            if attached is None:
                results.append(("original", False, f"{len(names)} files are attached, and it is one: the original"))
            else:
                original = fitz.open(stream=attached, filetype="pdf")
                before, last = [pdf[i] for i in range(min(len(original), len(pdf)))], " ".join(pdf[i].get_text() for i in range(len(original), len(pdf)))
                stated = sha(attached) in "".join(last.split())
                results.append(("original", stated, f"the attached file's SHA-256 is {sha(attached)}, " + ("as the certificate says" if stated else "and the certificate does not say so")))
                told = {tight(x) for x in last.split()}  # with no record, the certificate tells who signed and when
                wrong, fields = differs(original, before, *(signed_by(r) if r else (lambda x: all(tight(y) in told for y in x.split()), re.findall(r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\d", last))))
                other, pages = drawn_otherwise(original, before)
                if len(before) < len(original):
                    wrong.append("pages of the original are missing")
                if other and not fields and not wrong:
                    wrong.append(f"page {', '.join(map(str, other))} has the original's words and is drawn otherwise")
                results.append(("pages", not wrong, "; ".join(wrong) if wrong else "their words are the attached original's" + (f" with its signature fields filled: {'; '.join(fields)}. Look at page {pages} beside the original's: a cover shows only there" if fields else "")))
    except Exception as err:
        results.append(("original", False, f"the PDF cannot be read: {err}"))
    known = a.sha
    if r:
        known = known or r.d.get("sealed", {}).get("sha256")
        same = attached is not None and sha(attached) == r.d.get("sha256")
        results.append(("the record's original", same, "the attached file is the one each signer received" if same else "the attached file is not the one in the record"))
    mine = sha(file_bytes(a.source))
    if known:
        results.append(("whole file", mine == known.lower(), f"SHA-256 {mine}" + ("" if mine == known.lower() else f", and the sealed copy's was {known}")))
    for name, ok, why in results:
        print(f"{'ok    ' if ok else 'BROKEN'} {name}: {why}")
    ok = all(x[1] for x in results)
    print(("intact" if ok else "NOT INTACT: do not rely on this copy") + ("" if known or not ok else f"; SHA-256 {mine}, not held against anything (" + ("the record has no sealed copy yet" if r else "give --record or --sha") + ")"))
    own = r.d.get("sealed") if r and not ok else None
    if own and os.path.realpath(r.at(own["file"])) != os.path.realpath(a.source):
        if not os.path.exists(r.at(own["file"])) or sha(file_bytes(r.at(own["file"]))) != own["sha256"]:
            print(f"the record's own copy {own['file']} is missing or changed too: verify it first")
        else:
            print(f"beside the record's own copy {own['file']}, which is as it was sealed:")
            for line in beside(a.source, r.at(own["file"])):
                print(f"  {line}")
    return 0 if ok else 1


def beside(path, own):
    """What a changed copy shows a reader that the sealed one does not, page by page."""
    import fitz
    out = []
    try:
        with fitz.open(path) as a, fitz.open(own) as b:
            if a.page_count != b.page_count:
                out.append(f"{a.page_count} pages here, {b.page_count} there")
            for i in range(min(a.page_count, b.page_count)):
                here, there = a[i].get_text().split(), b[i].get_text().split()
                looks = [p[i].get_pixmap(dpi=200).samples for p in (a, b)]
                if here != there:
                    parts = [(" ".join(there[x:y]), " ".join(here[u:v])) for op, x, y, u, v in difflib.SequenceMatcher(None, there, here, autojunk=False).get_opcodes() if op != "equal"]
                    out.append(f"page {i + 1}: the words differ, " + "; ".join(f"'{x[:80]}' is now '{y[:80]}'" for x, y in parts[:5]) + (f"; and {len(parts) - 5} more" if len(parts) > 5 else ""))
                elif looks[0] != looks[1]:
                    out.append(f"page {i + 1}: the same words, drawn differently: look at both pages")
                else:
                    out.append(f"page {i + 1}: the same words and the same picture")
            for i in range(min(len(a), len(b)), max(len(a), len(b))):
                one = a if len(a) > len(b) else b
                out.append(f"page {i + 1}: only {'here' if one is a else 'there'}, '{' '.join(one[i].get_text().split())[:200]}'")
    except Exception as err:  # a damaged file may not open at all
        out.append(f"cannot be compared: {err}")
    return out


def seal_tests(path):
    import logging
    logging.getLogger("pyhanko").setLevel(logging.CRITICAL)  # what it would say is in the lines below
    import certifi
    from asn1crypto import pem, x509
    from pyhanko.pdf_utils.reader import PdfFileReader
    from pyhanko.sign.validation import SignatureCoverageLevel, validate_pdf_timestamp
    from pyhanko_certvalidator import ValidationContext
    roots = [x509.Certificate.load(b) for _, _, b in pem.unarmor(file_bytes(certifi.where()), multiple=True)]
    with open(path, "rb") as f:
        stamps = PdfFileReader(f).embedded_timestamp_signatures
        if not stamps:
            return [("seal", False, "there is no time stamp")]
        st = validate_pdf_timestamp(stamps[-1], ValidationContext(trust_roots=roots, allow_fetching=False))
        # the space kept for the stamp is not covered by it: what follows the stamp there is zeros and nothing else
        start, length, after, tail = stamps[-1].sig_object["/ByteRange"]
        f.seek(start + length)
        hole = f.read(after - start - length)
        der = bytes.fromhex(re.sub(rb"[<>\s]", b"", hole).decode("ascii"))
        size = 2 + (der[1] & 0x7F) + int.from_bytes(der[2:2 + (der[1] & 0x7F)], "big") if der[1] & 0x80 else 2 + der[1]
        clean = hole[:1] == b"<" and hole[-1:] == b">" and not any(der[size:])
    many = [("one stamp", False, f"{len(stamps)} time stamps, and it is sealed once: a copy stamped again after it was sealed, or changed before the last of them")] if len(stamps) > 1 else []
    return many + [("seal", st.intact and st.valid and clean, f"{'the content is as it was sealed' if st.intact and st.valid and clean else 'the content is not what was sealed'}, {st.timestamp:%Y-%m-%d %H:%M:%S %Z}"),
            ("stamp's issuer", bool(st.trusted), "its certificate leads to a known root" if st.trusted else "its certificate leads to no known root" if st.intact and st.valid else "not judged, since the stamp does not fit this file"),
            ("nothing added", st.coverage == SignatureCoverageLevel.ENTIRE_FILE, "the seal covers the whole file" if st.coverage == SignatureCoverageLevel.ENTIRE_FILE else "something was added after the seal")]


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("open", "ask", "sent", "reply", "confirm", "make", "seal", "hand"):
        p = sub.add_parser(name)
        p.add_argument("record")
        if name in ("ask", "sent", "reply", "confirm", "hand"):
            p.add_argument("signer")
        if name in ("sent", "reply"):
            p.add_argument("file")
        p.add_argument("--read"), p.add_argument("--how"), p.add_argument("--at"), p.add_argument("--out")
        p.add_argument("--png", action="store_true"), p.add_argument("--again", action="store_true")
    sub.add_parser("check").add_argument("--mail")
    p = sub.add_parser("verify")
    p.add_argument("source"), p.add_argument("--record"), p.add_argument("--sha")
    a = ap.parse_args(argv)
    try:
        if a.cmd in ("check", "verify"):
            return globals()["cmd_" + a.cmd](a)
        return globals()["cmd_" + a.cmd](Record(a.record), a)
    except Stop as why:
        print(why)
        return 1
    except ImportError as err:
        print(f"{err.name} is not in this Python: pip install pyhanko pymupdf playwright, in a virtual environment")
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
