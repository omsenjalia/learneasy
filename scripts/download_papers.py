#!/usr/bin/env python3
"""Download BVM question papers for LearnEasy's theory subjects.

Reads the links in ref/Exam Papers.pdf, saves each exam's subject list to
ref/exam-papers/index/, and each matching paper to ref/exam-papers/summer|winter/.
Papers under the codes used before 2024 go to ref/exam-papers/older/.
Safe to run again: files already downloaded are skipped.
"""
import io, re, time, urllib.request
from pathlib import Path
from urllib.parse import quote, unquote, urljoin, urlsplit, urlunsplit
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "ref" / "exam-papers"
CODES = ["101HS", "102ES", "105BS", "112SB", "113ES"]
# IT semester 2 codes from the 2018-19 scheme (BVM IT syllabus). BS112/BS102 is the old
# Maths-II and shares only the Matrices chapter. Old web programming had no theory paper.
OLD_CODES = ["HS101", "ES101", "ES109", "BS112", "BS102"]


def links(source):
    for page in PdfReader(source).pages:
        for ref in page.get("/Annots") or []:
            uri = ref.get_object().get("/A", {}).get("/URI")
            if uri:
                yield str(uri)


def download(url, path):
    if path.exists():
        return
    p = urlsplit(url)
    url = urlunsplit((p.scheme, p.netloc, quote(p.path, safe="/%"), p.query, ""))
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=90) as response:
        data = response.read()
    if not data.startswith(b"%PDF"):
        raise ValueError("the website did not return a PDF")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    time.sleep(1)


def main():
    failed, empty, total = [], [], 0
    for url in links(ROOT / "ref" / "Exam Papers.pdf"):
        m = re.search(r"(Summer|Winter) (\d{4}) Exam\.pdf", unquote(url), re.I)
        if not m:
            continue
        season, year = m[1].lower(), m[2]
        index = OUT / "index" / f"{season}-{year}.pdf"
        print(f"{season} {year}")
        try:
            download(url, index)
            found = 0
            for link in links(io.BytesIO(index.read_bytes())):
                link = urljoin(url, link)
                name = unquote(urlsplit(link).path).rsplit("/", 1)[-1].upper()
                for code in CODES + OLD_CODES:
                    if re.search(rf"(?<![A-Z0-9]){code}(?![A-Z0-9])", name.replace("_", " ")):
                        try:
                            folder = "older" if code in OLD_CODES else season
                            download(link, OUT / folder / f"{code}-{season}-{year}.pdf")
                            found += 1
                            print(f"  got {code}")
                        except Exception as error:
                            failed.append(f"{code} {season} {year}: {error}")
            total += found
            if not found:
                empty.append(f"{season} {year}")
        except Exception as error:
            failed.append(f"{season} {year} list: {error}")
    print(f"\n{total} papers saved in {OUT}")
    if empty:
        print("No matching papers found for:", ", ".join(empty))
    for line in failed:
        print("FAILED", line)


if __name__ == "__main__":
    main()
