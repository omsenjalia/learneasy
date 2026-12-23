#!/usr/bin/env python3
"""Generate Hindi and Gujarati topic pages from the checked English pages.

Machine translation is a draft, so every generated file carries
`translation_status: ai-draft`. Formulae, code, Mermaid diagrams, MDX
components, file paths and technical symbols are protected from translation.
The fixed section headings below match scripts/check-content.mjs exactly.
"""
from __future__ import annotations

import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOTS = ROOT / "docs"
I18N = ROOT / "i18n"
LOCALES = ("hi", "gu")
SEP = " ZZQQSEPZZ "

REQUIRED = {
    "hi": {
        "What you'll learn": "आप क्या सीखेंगे",
        "Why it matters": "यह क्यों ज़रूरी है",
        "Before you start": "शुरू करने से पहले",
        "The core idea": "मुख्य विचार",
        "Step by step": "कदम दर कदम",
        "Worked examples": "हल किए गए उदाहरण",
        "See it": "इसे देखें",
        "Common mistakes": "आम गलतियाँ",
        "Exam alert": "परीक्षा अलर्ट",
        "Quick recap": "झटपट दोहराव",
        "Practice questions": "अभ्यास प्रश्न",
        "Sources": "स्रोत",
    },
    "gu": {
        "What you'll learn": "તમે શું શીખશો",
        "Why it matters": "આ કેમ મહત્વનું છે",
        "Before you start": "શરૂ કરતાં પહેલાં",
        "The core idea": "મુખ્ય વિચાર",
        "Step by step": "પગલું પગલું",
        "Worked examples": "ઉકેલેલા ઉદાહરણો",
        "See it": "તેને જુઓ",
        "Common mistakes": "સામાન્ય ભૂલો",
        "Exam alert": "પરીક્ષા ચેતવણી",
        "Quick recap": "ઝડપી પુનરાવર્તન",
        "Practice questions": "અભ્યાસ પ્રશ્નો",
        "Sources": "સ્રોત",
    },
}

LABELS = {
    "hi": {
        "Definition": "परिभाषा", "Exam alert": "परीक्षा अलर्ट",
        "Common mistake": "आम गलती", "Shortcut": "शॉर्टकट",
        "Note": "नोट", "Extra": "अतिरिक्त", "Important": "महत्वपूर्ण",
    },
    "gu": {
        "Definition": "વ્યાખ્યા", "Exam alert": "પરીક્ષા ચેતવણી",
        "Common mistake": "સામાન્ય ભૂલ", "Shortcut": "શોર્ટકટ",
        "Note": "નોંધ", "Extra": "વધારાનું", "Important": "મહત્વપૂર્ણ",
    },
}

PROTECT = re.compile(
    r"(?P<math>\$[^$\n]+\$)"
    r"|(?P<code>`[^`\n]+`)"
    r"|(?P<tag><[^>\n]+>)"
    r"|(?P<img>!\[[^\]]*\]\([^)\n]+\))"
    r"|(?P<link>\[[^\]\n]+\]\([^)\n]+\))"
    # Tutorial numbers must stay exactly as printed in the source PDF.
    r"|(?P<qlabel>Q\d+(?:\([a-z]\))?)"
    # Keep step markers at the start of the line instead of letting the
    # translation service move them into the middle of a sentence.
    r"|(?P<steplabel>\*\*Step\s+\d+[.:]\s*)"
)


class Translator:

    def __init__(self, locale: str, single: bool = False):
        self.locale = locale
        self.single = single
        self.pending: dict[str, str] = {}
        self.results: dict[str, str] = {}
        self.stashes: dict[str, str] = {}

    def fetch(self, chunks: list[str]) -> list[str]:
        url = (
            "https://clients5.google.com/translate_a/t"
            "?client=dict-chrome-ex&sl=en&tl=" + self.locale + "&q="
            + urllib.parse.quote(SEP.join(chunks))
        )
        for attempt in range(4):
            try:
                with urllib.request.urlopen(url, timeout=30) as response:
                    data = json.loads(response.read().decode("utf-8"))
                if data and isinstance(data[0], list):
                    text = "".join(part[0] for part in data[0])
                else:
                    text = "".join(data)
                parts = text.split(SEP)
                if len(parts) == len(chunks):
                    return [part.strip() for part in parts]
            except Exception as exc:  # noqa: BLE001 - network retry
                if attempt == 3:
                    raise RuntimeError(f"translation request failed: {exc}") from exc
                wait = 20 * (attempt + 1) if "429" in str(exc) else 3 * (attempt + 1)
                time.sleep(wait)
            time.sleep(1.2)
        raise RuntimeError("translation response did not match the request")

    def translate(self, text: str) -> str:
        """Queue a segment and return a placeholder to be filled after batching."""
        text = text.strip()
        if not text or text.isdigit():
            return text
        if self.single:
            return self.fetch([text])[0].strip()
        if text not in self.pending:
            self.pending[text] = f"ZZSEG{len(self.pending)}ZZ"
        return self.pending[text]

    def flush(self):
        items = list(self.pending)
        batches: list[list[str]] = []
        current: list[str] = []
        size = 0
        for item in items:
            if current and (size + len(item) > 800 or len(current) >= 20):
                batches.append(current)
                current, size = [], 0
            current.append(item)
            size += len(item)
        if current:
            batches.append(current)
        for batch in batches:
            try:
                translated = self.fetch(batch)
            except RuntimeError:
                translated = []
            if len(translated) != len(batch):
                translated = [self.fetch([item])[0] for item in batch]
            for original, value in zip(batch, translated):
                self.results[self.pending[original]] = value.strip()
        print(f"  {self.locale}: translated {len(items)} distinct text segment(s)", flush=True)

    def stash(self, text: str) -> str:
        token = f"ZZTOK{len(self.stashes)}ZZ"
        self.stashes[token] = text
        return token

    def translate_line(self, text: str) -> str:
        """Translate prose but keep spaces around maths/markup placeholders.

        Machine translation sometimes drops a space between two adjacent maths
        tokens (for example `$+$ $-$ $+` becomes `$+$$-$$+$`), which breaks the
        strict KaTeX build. Keeping the boundary spaces avoids that.
        """
        pieces = re.split(r"(ZZTOK\d+ZZ)", text)
        out: list[str] = []
        for piece in pieces:
            if not piece:
                continue
            if piece.startswith("ZZTOK"):
                out.append(self.stashes.get(piece, piece))
                continue
            lead = piece[:len(piece) - len(piece.lstrip())]
            trail = piece[len(piece.rstrip()):]
            core = piece.strip()
            out.append(lead + (self.translate(core) if core else "") + trail)
        return "".join(out)

    def resolve(self, text: str) -> str:
        # Stashes can contain segment tokens and vice versa, so resolve both
        # repeatedly until no placeholder remains.
        for _ in range(4):
            for token, value in self.stashes.items():
                text = text.replace(token, value)
            for token, value in self.results.items():
                text = text.replace(token, value)
        return text


def protected(line: str, locale: str, tr: Translator) -> str:
    """Translate prose in one line while protecting markup and maths."""
    stash = tr.stash

    def protect_match(match: re.Match[str]) -> str:
        if match.group("link"):
            whole = match.group(0)
            label = match.group("link")[1:whole.index("](")]
            path = whole[whole.index("](") + 2:-1]
            return stash("[" + tr.translate(label) + "](" + path + ")")
        if match.group("img"):
            whole = match.group(0)
            alt = match.group("img")[2:-1].split("](")[0]
            path = whole[whole.index("](") + 2:-1]
            return stash("![" + tr.translate(alt) + "](" + path + ")")
        return stash(match.group(0))

    work = PROTECT.sub(protect_match, line)
    # Admonition labels: keep the keyword, translate the bracketed label.
    def adm(match: re.Match[str]) -> str:
        keyword, label = match.group(1), match.group(2)
        mapped = LABELS[locale].get(label, tr.translate(label))
        return stash(f":::{keyword}[{mapped}]")

    work = re.sub(r":::(info|warning|danger|tip|note)(?:\[([^\]]+)\])?", adm, work)
    leading = re.match(r"^\s*", work).group(0)
    body = work[len(leading):]
    if body:
        body = tr.translate_line(body)
    return leading + body


def translate_file(source: Path, locale: str, tr: Translator) -> str:
    raw = source.read_text(encoding="utf-8")
    end = raw.index("\n---", 3)
    front = raw[3:end].strip().splitlines()
    body = raw[end + 4:].lstrip("\n")

    out: list[str] = []
    for line in front:
        if line.startswith("title:"):
            title = line.split(":", 1)[1].strip().strip('"')
            out.append('title: "' + tr.translate(title).replace('"', "'") + '"')
        elif line.startswith("sources:"):
            out.append(line)
        else:
            out.append(line)
    out.append("translation_status: ai-draft")

    lines = body.split("\n")
    result: list[str] = []
    i = 0
    in_code = False
    in_math = False
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("```"):
            in_code = not in_code
            result.append(line)
            i += 1
            continue
        if in_code:
            result.append(line)
            i += 1
            continue
        dollars = line.count("$$")
        if in_math:
            result.append(line)
            if dollars:
                in_math = False
            i += 1
            continue
        if dollars:
            # A line with two delimiters is a complete display formula.
            # A single delimiter starts a multi-line display block.
            if dollars == 1:
                in_math = True
            result.append(line)
            i += 1
            continue
        if not line.strip():
            result.append(line)
            i += 1
            continue
        if line.startswith("## "):
            heading = line[3:].strip()
            mapped = REQUIRED[locale].get(heading)
            result.append("## " + (mapped or tr.translate(heading)))
            i += 1
            continue
        result.append(protected(line, locale, tr))
        i += 1

    return "---\n" + "\n".join(out) + "\n---\n\n" + "\n".join(result)


def main():
    args = sys.argv[1:]
    locales = list(LOCALES)
    if "--locale" in args:
        index = args.index("--locale")
        locales = [args[index + 1]]
        del args[index:index + 2]
    if args:
        sources = [(ROOT / p).resolve() for p in args]
    else:
        sources = sorted(p for p in DOCS.rglob("*.mdx")
                         if "demo" not in p.parts and "components" not in p.parts)
    print(f"Generating translations for {len(sources)} English topic(s).", flush=True)
    for locale in locales:
        tr = Translator(locale)
        planned = []
        for source in sources:
            raw = source.read_text(encoding="utf-8")
            if re.search(r"^status:\s*(draft|published|checked)", raw, re.M) is None:
                continue
            if "status: draft" in raw or "draft: true" in raw:
                continue
            planned.append(source)
        generated = []
        for source in planned:
            relative = source.relative_to(DOCS)
            target = I18N / locale / "docusaurus-plugin-content-docs" / "current" / relative
            generated.append((target, translate_file(source, locale, tr)))
            print(" ", target.relative_to(ROOT), flush=True)
        tr.flush()
        for target, content in generated:
            resolved = tr.resolve(content)
            if "ZZTOK" in resolved or "ZZSEG" in resolved:
                # The translation service occasionally rewrites a token. Retry
                # this file one segment at a time so no placeholder can leak.
                source = DOCS / target.relative_to(
                    I18N / locale / "docusaurus-plugin-content-docs" / "current"
                )
                single_tr = Translator(locale, single=True)
                resolved = translate_file(source, locale, single_tr)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(resolved, encoding="utf-8")
    print("Translation drafts written.", flush=True)


if __name__ == "__main__":
    main()
