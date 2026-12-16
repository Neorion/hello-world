"""
Packages the Solution Architect Interview Kit for sale.

Usage:  python3 products/architect-kit/package.py
Run it after build_guide.py and build_templates.py.

It makes:
  dist/architect-kit/Solution-Architect-Interview-Kit.zip   the file to upload to the checkout platform
  site/architect-kit/img/cover.png, sample-1..3.png          images for the sales page and the listing

and checks that the ZIP contains exactly the files it should.
"""

import subprocess
import sys
import zipfile
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent.parent
DIST = ROOT / "dist" / "architect-kit"
IMG = ROOT / "site" / "architect-kit" / "img"
GUIDE = DIST / "Solution-Architect-Interview-Kit.pdf"
ZIP = DIST / "Solution-Architect-Interview-Kit.zip"

TEMPLATES = [
    "01-Solution-Design-Document.docx",
    "02-Architecture-Decision-Record.docx",
    "03-Requirements-Checklist.docx",
    "04-Options-Matrix.xlsx",
    "05-Project-Story-Worksheet.docx",
]

# A phrase that appears on each page we want to show as a sample on the sales page
SAMPLE_PHRASES = ["Step 1. Clarify the problem", "Availability in hours and minutes", "The sizing, done aloud"]

LICENCE = """THE SOLUTION ARCHITECT INTERVIEW KIT - LICENCE

Thank you for buying this kit.

You may:
  - use the guide and templates yourself, for interview preparation and in your own work,
    including paid work for an employer or clients;
  - edit the templates and keep documents you create with them.

You may not:
  - resell, redistribute or publish the guide or the blank templates, in whole or in part;
  - upload them to any marketplace, file-sharing service or public repository;
  - share your copy with other people. Each person needs their own copy.

The kit is general career guidance. It does not guarantee any outcome and is not legal,
financial or employment advice.

START HERE
  1. Open Solution-Architect-Interview-Kit.pdf and read the "Start here" page.
  2. The five templates are in the "templates" folder. The Word files open in Microsoft Word,
     Google Docs and LibreOffice. The spreadsheet opens in Excel, Google Sheets and LibreOffice.
"""


def main():
    missing = [p for p in [GUIDE] + [DIST / "templates" / t for t in TEMPLATES] if not p.exists()]
    if missing:
        sys.exit("Missing files, build them first: " + ", ".join(str(m.relative_to(ROOT)) for m in missing))

    expected = ["Solution-Architect-Interview-Kit.pdf", "READ-ME-FIRST.txt"] + [f"templates/{t}" for t in TEMPLATES]
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(GUIDE, "Solution-Architect-Interview-Kit.pdf")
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
