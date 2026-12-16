"""
Builds the whole Tradie Paperwork Pack (Australia) and checks it.

Usage:  python3 products/tradie-pack/build.py
Then:   python3 products/tradie-pack/package.py

It makes, in dist/tradie-pack/:
  templates/   four Word templates, the calculator, the message scripts (Word and text)
  examples/    a filled-in PDF of each of the four Word templates
  Tradie-Paperwork-Pack-Guide.pdf
  _build/      working files: PDFs and PNGs of every page, for looking at (not shipped)

Every check prints a PASS or FAIL line. The script exits with an error if any check fails.
The checks cannot see: after a change, look at the PNG files in dist/tradie-pack/_build/png/.
"""

import re
import shutil
import subprocess
import sys
from pathlib import Path

from docx import Document
from openpyxl import load_workbook
from pypdf import PdfReader

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))

import make_calculator as calc  # noqa: E402
import make_docs  # noqa: E402
import messages  # noqa: E402

DIST = ROOT / "dist" / "tradie-pack"
TEMPLATES = DIST / "templates"
EXAMPLES = DIST / "examples"
WORK = DIST / "_build"
GUIDE = DIST / "Tradie-Paperwork-Pack-Guide.pdf"
CALCULATOR = "05-Job-Pricing-Calculator.xlsx"
SCRIPTS_DOCX = "06-Customer-Message-Scripts.docx"
SCRIPTS_TXT = "06-Customer-Message-Scripts.txt"
GUIDE_PAGES = (12, 20)

failures = []


def check(ok, label):
    print(("PASS  " if ok else "FAIL  ") + label)
    if not ok:
        failures.append(label)
    return ok


def soffice(target_format, out_dir, files):
    """Converts files with headless LibreOffice. Spreadsheets are recalculated on the way."""
    out_dir.mkdir(parents=True, exist_ok=True)
    profile = WORK / "lo-profile"
    result = subprocess.run(
        ["soffice", "--headless", f"-env:UserInstallation=file://{profile}",
         "--convert-to", target_format, "--outdir", str(out_dir)] + [str(f) for f in files],
        capture_output=True, text=True, timeout=600)
    if result.returncode != 0:
        sys.exit("LibreOffice failed: " + result.stderr)


def pages(pdf):
    return len(PdfReader(str(pdf)).pages)


def pdf_text(pdf):
    return "\n".join((p.extract_text() or "") for p in PdfReader(str(pdf)).pages)


def docx_text(path):
    """All text in a Word file: body paragraphs, table cells, headers and footers."""
    doc = Document(str(path))
    parts = [p.text for p in doc.paragraphs]
    for tbl in doc.tables:
        for row in tbl.rows:
            for cell in row.cells:
                parts.append(cell.text)
    return "\n".join(parts)


def header_footer_text(path):
    doc = Document(str(path))
    found = []
    for section in doc.sections:
        for part in (section.header, section.footer):
            found += [p.text for p in part.paragraphs if p.text.strip()]
    return found


def close(a, b, tolerance):
    return isinstance(a, (int, float)) and abs(a - b) <= tolerance


# ---------------------------------------------------------------- build

def build_files():
    if WORK.exists():
        shutil.rmtree(WORK)
    for folder in (TEMPLATES, EXAMPLES):
        if folder.exists():
            shutil.rmtree(folder)
        folder.mkdir(parents=True)
    example_docx = WORK / "examples-docx"
    example_docx.mkdir(parents=True)

    blanks, examples = make_docs.build_all(TEMPLATES, example_docx)
    messages.build_docx(TEMPLATES / SCRIPTS_DOCX)
    messages.build_txt(TEMPLATES / SCRIPTS_TXT)
    calc.build_calculator(TEMPLATES / CALCULATOR)

    pdf_dir = WORK / "pdf"
    soffice("pdf", pdf_dir, blanks + examples + [TEMPLATES / SCRIPTS_DOCX, TEMPLATES / CALCULATOR])
    for example in examples:
        shutil.copy(pdf_dir / (example.stem + ".pdf"), EXAMPLES / (example.stem + ".pdf"))
    soffice("xlsx", WORK / "recalc", [TEMPLATES / CALCULATOR])

    # The same workbook with the example's GST switch set to No, to test the switch
    no_gst = WORK / "no-gst" / CALCULATOR
    no_gst.parent.mkdir()
    wb = load_workbook(TEMPLATES / CALCULATOR)
    wb["Job price example"][f"C{calc.J['gst']}"] = "No"
    wb["Hourly rate example"][f"C{calc.H['gst']}"] = "No"
    wb.save(no_gst)
    soffice("xlsx", WORK / "no-gst-recalc", [no_gst])

    png_dir = WORK / "png"
    png_dir.mkdir()
    for pdf in sorted(pdf_dir.glob("*.pdf")):
        subprocess.run(["pdftoppm", "-r", "100", "-png", str(pdf), str(png_dir / pdf.stem)],
                       check=True, capture_output=True)
    return blanks, examples, pdf_dir


def build_guide():
    result = subprocess.run([sys.executable, str(ROOT / "tools" / "build_guide.py"), "products/tradie-pack"],
                            cwd=ROOT, capture_output=True, text=True)
    lines = [line for line in result.stdout.splitlines() if line.startswith(("PASS", "FAIL"))]
    for line in lines:
        print(line.replace("PASS  ", "PASS  guide: ").replace("FAIL  ", "FAIL  guide: "))
    if result.returncode != 0 or not lines:
        failures.append("guide build")
        print("FAIL  guide: build_guide.py did not finish cleanly\n" + result.stdout + result.stderr)
    subprocess.run(["pdftoppm", "-r", "70", "-png", str(GUIDE), str(WORK / "png" / "guide")],
                   check=True, capture_output=True)


# ---------------------------------------------------------------- checks

def check_word(blanks, examples, pdf_dir):
    for path in blanks + examples:
        count = pages(pdf_dir / (path.stem + ".pdf"))
        check(count == 1, f"{path.name}: exactly one page in LibreOffice ({count})")
    scripts_pages = pages(pdf_dir / SCRIPTS_DOCX.replace(".docx", ".pdf"))
    check(2 <= scripts_pages <= 8, f"{SCRIPTS_DOCX}: {scripts_pages} pages")

    for path in blanks + examples + [TEMPLATES / SCRIPTS_DOCX]:
        extra = header_footer_text(path)
        check(not extra, f"{path.name}: no header, footer or branding" + (f" -> {extra}" if extra else ""))

    for path in blanks + examples:
        doc = Document(str(path))
        problems = []
        for tbl in doc.tables:
            widths = [c.width.cm for c in tbl.rows[0].cells]
            if abs(sum(widths) - 17.0) > 0.02:
                problems.append(f"widths add to {sum(widths):.2f} cm")
            grid = [int(g.get(make_docs.qn("w:w"))) / 567 for g in tbl._tbl.tblGrid]
            if any(abs(a - b) > 0.02 for a, b in zip(widths, grid)):
                problems.append("cell widths and column grid disagree")
            if tbl.cell(0, 0).text == "Description":
                if widths[0] < 2.5 * max(widths[1:]):
                    problems.append("description column is not the wide one")
        check(not problems, f"{path.name}: table widths are set, add to 17 cm, description column is wide"
              + (f" -> {problems}" if problems else ""))

    for path in examples:
        text = docx_text(path)
        check("[" not in text, f"{path.name}: no placeholders left in the example")

    # Tax invoice: what the ATO says a tax invoice must show
    text = docx_text(TEMPLATES / "02-Tax-Invoice-GST-Registered.docx")
    needed = {
        "says it is a tax invoice": "TAX INVOICE",
        "seller's identity": "[Your business name]",
        "seller's ABN": "ABN [your ABN]",
        "date issued": "Date issued",
        "description, quantity, price and GST on each line":
            "Description\nQty\nPrice (ex GST)\nGST\nAmount (inc GST)",
        "GST total": "GST (10%)",
        "total including GST": "Total (inc GST)",
        "buyer's identity (sales of $1,000 or more)": "[Customer name]",
        "buyer's ABN (sales of $1,000 or more)": "[Customer ABN",
    }
    missing = [name for name, phrase in needed.items() if phrase not in text]
    check(not missing, "tax invoice has every item a tax invoice must show, including for $1,000 or more"
          + (f" -> missing {missing}" if missing else ""))

    # Invoice for unregistered businesses
    for path in (TEMPLATES / "03-Invoice-Not-GST-Registered.docx",
                 WORK / "examples-docx" / "03-Invoice-Not-GST-Registered-EXAMPLE.docx"):
        text = docx_text(path)
        gst_lines = [line for line in text.splitlines() if "GST" in line]
        ok = ("tax invoice" not in text.lower() and len(gst_lines) == 1
              and gst_lines[0].startswith("No GST has been charged.") and "ABN" in text)
        check(ok, f"{path.name}: not called a tax invoice, shows no GST, says no GST has been charged")

    # Quote and variation contents
    text = docx_text(TEMPLATES / "01-Quote.docx")
    parts = ["ABN", "Licence no.", "CUSTOMER", "SITE", "SCOPE OF WORK", "Description", "NOT INCLUDED",
             "valid for", "Deposit", "Balance", "variation", "I accept this quote", "Signature"]
    missing = [p for p in parts if p not in text]
    check(not missing, "quote has business details, scope, items, exclusions, validity, payment terms, acceptance"
          + (f" -> missing {missing}" if missing else ""))
    doc = Document(str(TEMPLATES / "01-Quote.docx"))
    item_tables = [t for t in doc.tables if t.cell(0, 0).text == "Description"]
    check(len(item_tables[0].rows) - 1 == make_docs.ITEM_ROWS, f"quote has {make_docs.ITEM_ROWS} line item rows")

    text = docx_text(TEMPLATES / "04-Variation-Form.docx")
    parts = ["DESCRIPTION OF THE CHANGE", "REASON", "Effect on price", "Effect on time",
             "will not start until the customer has signed", "Customer name", "Signature"]
    missing = [p for p in parts if p not in text]
    check(not missing, "variation form has the change, price effect, time effect and signature before work"
          + (f" -> missing {missing}" if missing else ""))
    boxes = text.count(make_docs.BOX)
    rendered = pdf_text(pdf_dir / "04-Variation-Form.pdf").count(make_docs.BOX)
    check(boxes == 4 and rendered == 4, f"variation form has 4 tick boxes and all 4 come through to the PDF as boxes")


def check_calculator():
    path = WORK / "recalc" / CALCULATOR
    wb = load_workbook(path, data_only=True)
    formulas = load_workbook(TEMPLATES / CALCULATOR)
    check(wb.sheetnames == calc.SHEETS, "calculator has the five sheets in order")

    def compare(sheet, expected, label):
        wrong = []
        for ref, want in expected.items():
            got = wb[sheet][ref].value
            tolerance = 0.000002 if want < 1 else 0.006 if want < 1000 else 0.011
            if not close(got, want, tolerance):
                wrong.append(f"{ref}: sheet {got}, by hand {want}")
        check(not wrong, f"{label}: {len(expected)} calculated cells match the hand calculation"
              + (f" -> {wrong}" if wrong else ""))

    compare("Job price example", calc.EXPECTED_JOB, "job price example")
    compare("Hourly rate example", calc.EXPECTED_RATE, "hourly rate example")

    # Every formula cell in the examples is covered by a hand figure (text formulas aside)
    for sheet, expected in (("Job price example", calc.EXPECTED_JOB), ("Hourly rate example", calc.EXPECTED_RATE)):
        uncovered = []
        for row in formulas[sheet].iter_rows():
            for cell in row:
                is_formula = isinstance(cell.value, str) and cell.value.startswith("=")
                value = wb[sheet][cell.coordinate].value
                if is_formula and isinstance(value, (int, float)) and cell.coordinate not in expected:
                    uncovered.append(cell.coordinate)
        check(not uncovered, f"{sheet}: every calculated number has a hand-worked figure to compare"
              + (f" -> not covered {uncovered}" if uncovered else ""))

    job = wb["Job price example"]
    check(abs(job["E47"].value) > 0.01 and job["E46"].value > 0,
          "job price example: profit and margin are not zero")
    labour_and_other = calc.EXPECTED_JOB["E11"] + calc.EXPECTED_JOB["E31"] + calc.EXPECTED_JOB["E34"]
    check(job["E39"].value - calc.EXPECTED_JOB["E24"] > labour_and_other,
          "job price example: profit is added to labour and overheads, not only to materials")

    first = None
    for row in wb["How to use"].iter_rows():
        for cell in row:
            if cell.value == "Markup on cost":
                first = cell.row + 1
    got = [wb["How to use"][f"C{first + i}"].value for i in range(len(calc.MARKUPS))]
    ok = all(close(g, w, 0.000002) for g, w in zip(got, calc.EXPECTED_MARGINS))
    check(ok, "markup to margin table matches the hand calculation")

    # Blank sheets: no errors, and every calculated cell is blank or zero (52 weeks is a fixed number)
    for sheet in ("Job price", "Hourly rate"):
        bad = []
        for row in formulas[sheet].iter_rows():
            for cell in row:
                if not (isinstance(cell.value, str) and cell.value.startswith("=")):
                    continue
                value = wb[sheet][cell.coordinate].value
                is_label = cell.column_letter == "B"
                if isinstance(value, str) and value.startswith("#"):
                    bad.append(f"{cell.coordinate}={value}")
                elif not is_label and value not in (None, "", 0) and not (
                        sheet == "Hourly rate" and cell.coordinate == f"E{calc.H['working_weeks']}" and value == 52):
                    bad.append(f"{cell.coordinate}={value}")
        check(not bad, f"blank {sheet} sheet: calculated cells are blank or zero, no errors"
              + (f" -> {bad}" if bad else ""))
    errors = []
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for cell in row:
                if isinstance(cell.value, str) and cell.value.startswith(("#", "Err:")):
                    errors.append(f"{ws.title}!{cell.coordinate}")
    check(not errors, "no error values anywhere in the workbook" + (f" -> {errors}" if errors else ""))

    # GST switch
    off = load_workbook(WORK / "no-gst-recalc" / CALCULATOR, data_only=True)
    job, rate = off["Job price example"], off["Hourly rate example"]
    ok = (job["E42"].value == 0 and close(job["E43"].value, 2820.00, 0.006)
          and "no GST" in job["B43"].value and rate["E41"].value == 0
          and close(rate["E42"].value, 109.4474, 0.006))
    check(ok, "GST switch set to No: GST is zero and the price is unchanged")
    check(close(wb["Job price example"]["E42"].value, 282.00, 0.006)
          and wb["Job price example"]["B43"].value == "Price including GST",
          "GST switch set to Yes: GST is 10% of the price")

    # The super example must use the current rate
    check(calc.RATE_EXAMPLE["super"] == 0.12 and formulas["Hourly rate"][f"D{calc.H['super']}"].value is None,
          "super: example uses 12%, blank sheet has no default")


def source_texts():
    """Everything a buyer can read, by source, for the wording checks."""
    texts = {}
    for path in sorted((HERE / "content").glob("*.md")):
        texts[f"guide/{path.name}"] = path.read_text(encoding="utf-8")
    for path in sorted(TEMPLATES.glob("*.docx")):
        texts[path.name] = docx_text(path)
    for path in sorted((WORK / "examples-docx").glob("*.docx")):
        texts[path.name] = docx_text(path)
    texts[SCRIPTS_TXT] = (TEMPLATES / SCRIPTS_TXT).read_text(encoding="utf-8")
    wb = load_workbook(TEMPLATES / CALCULATOR)
    texts[CALCULATOR] = "\n".join(str(c.value) for ws in wb.worksheets for row in ws.iter_rows()
                                  for c in row if isinstance(c.value, str) and not c.value.startswith("="))
    for name in ("LISTING.md", "product.json"):
        if (HERE / name).exists():
            texts[name] = (HERE / name).read_text(encoding="utf-8")
    site = ROOT / "site" / "tradie-pack" / "index.html"
    if site.exists():
        # Only the visible words: styles and scripts are not what a buyer reads
        html = re.sub(r"<(style|script)\b.*?</\1>", " ", site.read_text(encoding="utf-8"), flags=re.S)
        html = re.sub(r"<link\b[^>]*>", " ", html)
        texts["site/index.html"] = re.sub(r"<[^>]+>", " ", html)
    return texts


def check_wording():
    texts = source_texts()

    def offenders(pattern, only=None, flags=re.I):
        hits = []
        for name, text in texts.items():
            if only and not only(name):
                continue
            found = re.findall(pattern, text, flags)
            if found:
                hits.append(f"{name}: {sorted(set(map(str, found)))[:3]}")
        return hits

    hits = offenders(r"[—–]")
    check(not hits, "no em or en dashes" + (f" -> {hits}" if hits else ""))
    hits = offenders(r"[\w.]+@[\w.]+|www\.|https?://|\b[\w-]+\.(?:com|net|org|au|io|co)\b")
    check(not hits, "no email addresses or web addresses" + (f" -> {hits}" if hits else ""))
    hits = offenders(r"\b11(?:\.5)?\s?%|\b2\s?%")
    check(not hits, "no out-of-date super rate and no percentage fee" + (f" -> {hits}" if hits else ""))
    is_document = lambda name: name.endswith((".docx", ".txt"))  # noqa: E731
    hits = offenders(r"late fee|interest|penalt|debt collect|legal action|court|solicitor|lawyer", only=is_document)
    check(not hits, "templates and scripts: no late fees, interest, threats or legal claims"
          + (f" -> {hits}" if hits else ""))
    hits = offenders(r"\d+\s?% of (?:tradies|businesses|invoices|customers)|studies show|research shows|"
                     r"on average|in my experience|guarantee[ds]? (?:you|results|income)")
    check(not hits, "no statistics, claimed experience or promises of results" + (f" -> {hits}" if hits else ""))
    hits = offenders(r"\b(?:color|center|organize|license number|labor)\b", flags=0)
    check(not hits, "Australian spelling" + (f" -> {hits}" if hits else ""))

    check(messages.MESSAGE_COUNT == 22, f"message scripts: {messages.MESSAGE_COUNT} messages")
    titles = [title for _, items in messages.GROUPS for title, _, _ in items]
    guide = texts["guide/06-getting-paid.md"]
    wrong = [f"{n} {t}" for n, t in re.findall(r"\| (\d+) ([^|]+?) \|\s*$", guide, re.M)
             if int(n) > len(titles) or titles[int(n) - 1] != t]
    check(not wrong and len(re.findall(r"\| \d+ [^|]+? \|\s*$", guide, re.M)) == 5,
          "guide refers to the message scripts by their right numbers" + (f" -> {wrong}" if wrong else ""))

    # Scope statements that must be in the guide
    start = texts["guide/00-start-here.md"]
    needed = ["not legal, tax or financial advice", "differ by state and territory and by trade",
              "set by each state and territory and are not covered", "the ATO, your state or territory regulator, "
              "or an accountant", "No contracts", "No completion or compliance certificates", "No safety documents"]
    missing = [n for n in needed if n not in start]
    check(not missing, "guide states its limits and what is not included" + (f" -> missing {missing}" if missing else ""))

    # Numbers in the guide's worked example must be the calculator's
    pricing = texts["guide/03-pricing.md"]
    figures = ["$1,064.00", "$900.00", "$1,080.00", "$140.00", "$238.00", "$2,342.00", "$2,776.47", "$2,820.00",
               "$282.00", "$3,102.00", "$478.00", "17.0%", "$76.36", "$16.67", "$93.03", "$109.45", "$120.39", "1,320"]
    missing = [f for f in figures if f not in pricing]
    check(not missing, "guide's worked example uses the calculator's figures" + (f" -> missing {missing}" if missing else ""))


def check_guide():
    count = pages(GUIDE)
    check(GUIDE_PAGES[0] <= count <= GUIDE_PAGES[1], f"guide is {count} pages (wanted {GUIDE_PAGES[0]} to {GUIDE_PAGES[1]})")
    for name, path in (("LISTING.md", HERE / "LISTING.md"), ("sales page", ROOT / "site" / "tradie-pack" / "index.html")):
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        claimed = set(re.findall(r"(\d+)[- ]pages?\b", text))
        check(claimed == {str(count)}, f"{name}: page count matches the guide ({count})"
              + ("" if claimed == {str(count)} else f" -> says {sorted(claimed)}"))
        claimed = set(re.findall(r"(\d+) (?:short |ready-to-send |customer )?messages", text))
        check(claimed == {str(messages.MESSAGE_COUNT)}, f"{name}: message count matches ({messages.MESSAGE_COUNT})"
              + ("" if claimed == {str(messages.MESSAGE_COUNT)} else f" -> says {sorted(claimed)}"))
    return count


def main():
    blanks, examples, pdf_dir = build_files()
    build_guide()
    check_word(blanks, examples, pdf_dir)
    check_calculator()
    check_wording()
    guide_pages = check_guide()

    print()
    for path in blanks + [TEMPLATES / SCRIPTS_DOCX]:
        print(f"  {path.relative_to(ROOT)}: {pages(pdf_dir / (path.stem + '.pdf'))} page(s)")
    print(f"  {(TEMPLATES / CALCULATOR).relative_to(ROOT)}: {len(calc.SHEETS)} sheets")
    print(f"  {(TEMPLATES / SCRIPTS_TXT).relative_to(ROOT)}: {messages.MESSAGE_COUNT} messages")
    for path in sorted(EXAMPLES.glob("*.pdf")):
        print(f"  {path.relative_to(ROOT)}: {pages(path)} page(s)")
    print(f"  {GUIDE.relative_to(ROOT)}: {guide_pages} pages")
    print(f"\nLook at the page images in {(WORK / 'png').relative_to(ROOT)}/ before you ship a change.")
    if failures:
        print(f"\n{len(failures)} check(s) FAILED")
        sys.exit(1)
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
