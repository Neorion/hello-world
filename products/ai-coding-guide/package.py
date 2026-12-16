"""
Packages Build Software With AI for sale.

Usage:  python3 products/ai-coding-guide/package.py
Run it after build_guide.py and build_templates.py.

It makes:
  dist/ai-coding-guide/Build-Software-With-AI.zip   the file to upload to the checkout platform
  site/ai-coding-guide/img/cover.png, sample-1..3.png          images for the sales page and the listing

and checks that the ZIP contains exactly the files it should.
"""

import subprocess
import sys
import zipfile
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent.parent
DIST = ROOT / "dist" / "ai-coding-guide"
IMG = ROOT / "site" / "ai-coding-guide" / "img"
GUIDE = DIST / "Build-Software-With-AI.pdf"
ZIP = DIST / "Build-Software-With-AI.zip"

TEMPLATES = [
    "01-brief.md",
    "02-plan.md",
    "03-project-instructions.md",
    "04-Pre-Launch-Checklist.docx",
    "05-Prompt-Card.pdf",
]

# A phrase that appears on each page we want to show as a sample on the sales page
SAMPLE_PHRASES = ["The five checks", "The seven parts", "Project 1. The monthly report script"]

LICENCE = """BUILD SOFTWARE WITH AI - LICENCE

Thank you for buying this guide.

You may:
  - use the guide and templates yourself, for personal projects and in your own work,
    including paid work for an employer or clients;
  - edit the templates and keep everything you create with them.

You may not:
  - resell, redistribute or publish the guide or the blank templates, in whole or in part;
  - upload them to any marketplace, file-sharing service or public repository;
  - share your copy with other people. Each person needs their own copy.

The guide is general information. It does not guarantee any result and is not legal,
security or financial advice. You are responsible for what you build and how you use it.

START HERE
  1. Open Build-Software-With-AI.pdf and read the "Start here" page.
  2. The five templates are in the "templates" folder. The three .md files are plain text:
     open them in any text editor and copy them into your project folder. The checklist
     opens in Microsoft Word, Google Docs and LibreOffice. The prompt card is a one-page PDF.
"""


def main():
    missing = [p for p in [GUIDE] + [DIST / "templates" / t for t in TEMPLATES] if not p.exists()]
    if missing:
        sys.exit("Missing files, build them first: " + ", ".join(str(m.relative_to(ROOT)) for m in missing))

    expected = ["Build-Software-With-AI.pdf", "READ-ME-FIRST.txt"] + [f"templates/{t}" for t in TEMPLATES]
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(GUIDE, "Build-Software-With-AI.pdf")
        zf.writestr("READ-ME-FIRST.txt", LICENCE)
        for t in TEMPLATES:
            zf.write(DIST / "templates" / t, f"templates/{t}")

    with zipfile.ZipFile(ZIP) as zf:
        names = sorted(zf.namelist())
        bad = zf.testzip()
    ok = names == sorted(expected) and bad is None
    print(("PASS  " if ok else "FAIL  ") + f"ZIP holds exactly the {len(expected)} expected files and none are corrupt")

    # Sales page images, taken from the finished PDF so they always match the product
    IMG.mkdir(parents=True, exist_ok=True)
    reader = PdfReader(str(GUIDE))
    texts = [(p.extract_text() or "") for p in reader.pages]

    def render(page_number, name, dpi):
        subprocess.run(["pdftoppm", "-r", str(dpi), "-f", str(page_number), "-l", str(page_number),
                        "-png", "-singlefile", str(GUIDE), str(IMG / name)], check=True, capture_output=True)

    render(1, "cover", 110)
    found_all = True
    for i, phrase in enumerate(SAMPLE_PHRASES, start=1):
        pages = [n + 1 for n, t in enumerate(texts) if phrase in t]
        if not pages:
            print(f"FAIL  sample page not found for phrase: {phrase}")
            found_all = False
            continue
        render(pages[0], f"sample-{i}", 90)
    print(("PASS  " if found_all else "FAIL  ") + "cover and three sample page images written")

    size_kb = ZIP.stat().st_size / 1024
    print(f"\n{ZIP.relative_to(ROOT)}  ({size_kb:.0f} KB, guide is {len(reader.pages)} pages)")
    if not (ok and found_all):
        sys.exit(1)


if __name__ == "__main__":
    main()
