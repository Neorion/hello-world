"""
Packages the Tradie Paperwork Pack (Australia) for sale.

Usage:  python3 products/tradie-pack/package.py
Run it after build.py.

It makes:
  dist/tradie-pack/Tradie-Paperwork-Pack-Australia.zip   the file to upload to Gumroad
  site/tradie-pack/img/cover.png, sample-1..4.png        images for the sales page and the listing

and checks that the ZIP holds exactly the files it should and that each one opens.
"""

import io
import subprocess
import sys
import zipfile
from pathlib import Path

from docx import Document
from openpyxl import load_workbook
from PIL import Image, ImageChops
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent.parent
DIST = ROOT / "dist" / "tradie-pack"
WORK = DIST / "_build"
IMG = ROOT / "site" / "tradie-pack" / "img"
GUIDE = "Tradie-Paperwork-Pack-Guide.pdf"
ZIP = DIST / "Tradie-Paperwork-Pack-Australia.zip"

TEMPLATES = [
    "01-Quote.docx",
    "02-Tax-Invoice-GST-Registered.docx",
    "03-Invoice-Not-GST-Registered.docx",
    "04-Variation-Form.docx",
    "05-Job-Pricing-Calculator.xlsx",
    "06-Customer-Message-Scripts.docx",
    "06-Customer-Message-Scripts.txt",
]
EXAMPLES = [
    "01-Quote-EXAMPLE.pdf",
    "02-Tax-Invoice-GST-Registered-EXAMPLE.pdf",
    "03-Invoice-Not-GST-Registered-EXAMPLE.pdf",
    "04-Variation-Form-EXAMPLE.pdf",
]

LICENCE = """TRADIE PAPERWORK PACK (AUSTRALIA) - READ ME FIRST

Thank you for buying this pack.

START HERE
  1. Open Tradie-Paperwork-Pack-Guide.pdf and read "Start here" and Chapter 1.
  2. The "templates" folder holds the files you will use:
       01-Quote.docx
       02-Tax-Invoice-GST-Registered.docx     use this if you are registered for GST
       03-Invoice-Not-GST-Registered.docx     use this if you are not
       04-Variation-Form.docx
       05-Job-Pricing-Calculator.xlsx
       06-Customer-Message-Scripts.docx and .txt
     They are standard .docx and .xlsx files, the formats used by Microsoft Word
     and Excel, Google Docs and Sheets, LibreOffice and Apple Pages. They were
     built and checked in LibreOffice. Look over each file the first time you
     open it in another program.
  3. The "examples" folder shows each Word template filled in. The business and
     customer in the examples are made up.

WHAT IS NOT IN THE PACK
  No contracts, no completion or compliance certificates, and no safety documents
  such as a SWMS. The quote template is not a building contract.

LICENCE
  This is a single-user licence.

  You may:
    - use the templates, calculator and scripts in your own business;
    - edit them, add your own details and logo, and send the documents you make
      to your own customers.

  You may not:
    - resell, redistribute or publish the pack or the blank templates, in whole
      or in part;
    - upload them to any marketplace, file-sharing service or public website;
    - share your copy with another business. Each business needs its own copy.

GENERAL INFORMATION ONLY
  This pack is general information for Australian trade businesses. It is not
  legal, tax or financial advice. Rules differ by state and territory and by
  trade, and they change. Licensing rules and the rules for home building
  contracts on larger jobs are set by each state and territory and are not
  covered. Check with the ATO, your state or territory regulator, or an
  accountant before you rely on anything in it. You are responsible for the
  documents you send and the prices you charge.
"""


def check(ok, label):
    print(("PASS  " if ok else "FAIL  ") + label)
    return ok


def page_png(pdf, page, name, dpi):
    subprocess.run(["pdftoppm", "-r", str(dpi), "-f", str(page), "-l", str(page), "-png", "-singlefile",
                    str(pdf), str(IMG / name)], check=True, capture_output=True)


def trim(path, pad=24, keep=0.572):
    """Cuts the white border off a rendered spreadsheet page."""
    image = Image.open(path).convert("RGB")
    box = ImageChops.difference(image, Image.new("RGB", image.size, "white")).getbbox()
    box = (max(box[0] - pad, 0), max(box[1] - pad, 0), min(box[2] + pad, image.width), min(box[3] + pad, image.height))
    image = image.crop(box)
    # Keep the label and number columns; the notes column is too small to read on a phone
    image.crop((0, 0, int(pad + (image.width - 2 * pad) * keep + pad), image.height)).save(path)


def main():
    sources = {GUIDE: DIST / GUIDE}
    sources.update({f"templates/{t}": DIST / "templates" / t for t in TEMPLATES})
    sources.update({f"examples/{e}": DIST / "examples" / e for e in EXAMPLES})
    missing = [name for name, path in sources.items() if not path.exists()]
    if missing or not (WORK / "pdf").exists():
        sys.exit("Run build.py first. Missing: " + ", ".join(missing or ["dist/tradie-pack/_build/pdf"]))

    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("READ-ME-FIRST.txt", LICENCE.replace("\n", "\r\n"))
        for name, path in sources.items():
            zf.write(path, name)

    results = []
    expected = sorted(["READ-ME-FIRST.txt"] + list(sources))
    with zipfile.ZipFile(ZIP) as zf:
        names = sorted(zf.namelist())
        results.append(check(names == expected and zf.testzip() is None,
                             f"ZIP holds exactly the {len(expected)} expected files and none are corrupt"))
        opened = True
        try:
            for name in names:
                data = io.BytesIO(zf.read(name))
                if name.endswith(".docx"):
                    Document(data)
                elif name.endswith(".xlsx"):
                    load_workbook(data)
                elif name.endswith(".pdf"):
                    PdfReader(data).pages[0]
        except Exception as error:  # any failure to open is a failed check
            opened = False
            print(f"      {name}: {error}")
        results.append(check(opened, "every Word, Excel and PDF file in the ZIP opens"))
        readme = zf.read("READ-ME-FIRST.txt").decode("utf-8")
        needed = ["single-user licence", "in your own business", "resell, redistribute", "not\r\n  legal, tax",
                  "No contracts"]
        results.append(check(all(n in readme for n in needed),
                             "READ-ME-FIRST.txt has the licence, the limits and the general information statement"))
        results.append(check(not any("_build" in n or "EXAMPLE.docx" in n for n in names),
                             "no working files in the ZIP"))

    # Sales page images, taken from the built files so they always match the product
    IMG.mkdir(parents=True, exist_ok=True)
    pdf = WORK / "pdf"
    page_png(DIST / GUIDE, 1, "cover", 110)
    page_png(pdf / "01-Quote-EXAMPLE.pdf", 1, "sample-1", 90)
    page_png(pdf / "02-Tax-Invoice-GST-Registered-EXAMPLE.pdf", 1, "sample-2", 90)
    page_png(pdf / "06-Customer-Message-Scripts.pdf", 1, "sample-3", 90)
    calculator = pdf / "05-Job-Pricing-Calculator.pdf"
    texts = [(p.extract_text() or "") for p in PdfReader(str(calculator)).pages]
    wanted = [n + 1 for n, t in enumerate(texts) if "What you make at this price" in t and "$478.00" in t]
    if wanted:
        page_png(calculator, wanted[0], "sample-4", 110)
        trim(IMG / "sample-4.png")
    images = ["cover.png", "sample-1.png", "sample-2.png", "sample-3.png", "sample-4.png"]
    results.append(check(bool(wanted) and all((IMG / i).exists() for i in images),
                         "cover and four sample images written to site/tradie-pack/img"))

    pages = len(PdfReader(str(DIST / GUIDE)).pages)
    print(f"\n{ZIP.relative_to(ROOT)}  ({ZIP.stat().st_size / 1024:.0f} KB, {len(expected)} files, guide is {pages} pages)")
    if not all(results):
        sys.exit(1)


if __name__ == "__main__":
    main()
