"""
Word templates for the Tradie Paperwork Pack (Australia).

Builds four blank templates and, from the same code, four filled-in examples:

  01-Quote.docx
  02-Tax-Invoice-GST-Registered.docx
  03-Invoice-Not-GST-Registered.docx
  04-Variation-Form.docx

The Word helpers follow products/architect-kit/build_templates.py: fixed table layout,
widths set on both the cells and the column grid, and widths that add up to 17 cm.

The templates carry no header, footer or branding, because buyers send these documents
to their own customers. Run through build.py, which also checks the results.
"""

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_ROW_HEIGHT_RULE, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

INK = RGBColor(0x1B, 0x26, 0x38)
GREY = RGBColor(0x5B, 0x66, 0x76)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
INK_HEX, TINT_HEX, LINE_HEX = "1B2638", "EEF1F5", "7F8894"
PAGE_WIDTH_CM = 17.0  # A4 minus 2 cm margins each side
RIGHT = WD_ALIGN_PARAGRAPH.RIGHT
ITEM_ROWS = 8
BOX = "☐"  # empty tick box


# ---------------------------------------------------------------- helpers

def new_document():
    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    section.left_margin = section.right_margin = Cm(2)
    section.top_margin, section.bottom_margin = Cm(1.5), Cm(1.4)
    normal = doc.styles["Normal"]
    normal.font.name = "Arial"
    normal.font.size = Pt(9.5)
    normal.paragraph_format.space_after = Pt(0)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.line_spacing = 1.1
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
    # python-docx starts every document with one empty paragraph: remove it
    body = doc.element.body
    for par in list(body.findall(qn("w:p"))):
        body.remove(par)
    return doc


def gap(doc, points=7):
    """A thin empty paragraph between tables (Word joins tables that touch)."""
    par = doc.add_paragraph()
    fmt = par.paragraph_format
    fmt.space_after = fmt.space_before = Pt(0)
    fmt.line_spacing = Pt(points)
    par.add_run("").font.size = Pt(1)
    # Without this the empty paragraph falls back to the 9.5 pt default height
    mark = par._p.get_or_add_pPr()
    rpr = OxmlElement("w:rPr")
    size = OxmlElement("w:sz")
    size.set(qn("w:val"), "2")
    rpr.append(size)
    mark.append(rpr)
    return par


def shade(cell, hex_colour):
    props = cell._tc.get_or_add_tcPr()
    shading = OxmlElement("w:shd")
    shading.set(qn("w:val"), "clear")
    shading.set(qn("w:color"), "auto")
    shading.set(qn("w:fill"), hex_colour)
    props.append(shading)


def border(cell, sides="tblr", colour=LINE_HEX, size=4):
    """Draws single lines on the named sides of a cell (t, b, l, r)."""
    props = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    for key, tag in (("t", "top"), ("l", "left"), ("b", "bottom"), ("r", "right")):
        if key in sides:
            edge = OxmlElement(f"w:{tag}")
            edge.set(qn("w:val"), "single")
            edge.set(qn("w:sz"), str(size))
            edge.set(qn("w:space"), "0")
            edge.set(qn("w:color"), colour)
            borders.append(edge)
    props.append(borders)


def table(doc, widths_cm, rows, grid=True):
    """A fixed-layout table. Widths must add up to the page width."""
    assert abs(sum(widths_cm) - PAGE_WIDTH_CM) < 0.01, f"widths add to {sum(widths_cm)}"
    tbl = doc.add_table(rows=rows, cols=len(widths_cm))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tbl._tbl.tblPr.append(layout)
    # A little air above and below the text in every cell
    margins = OxmlElement("w:tblCellMar")
    for side, twips in (("top", 40), ("left", 100), ("bottom", 40), ("right", 100)):
        edge = OxmlElement(f"w:{side}")
        edge.set(qn("w:w"), str(twips))
        edge.set(qn("w:type"), "dxa")
        margins.append(edge)
    tbl._tbl.tblPr.append(margins)
    # Word reads cell widths, LibreOffice and Google Docs read the column grid: set both
    for column, width in zip(tbl.columns, widths_cm):
        column.width = Cm(width)
    for row in tbl.rows:
        for cell, width in zip(row.cells, widths_cm):
            cell.width = Cm(width)
            if grid:
                border(cell)
    return tbl


def write(cell, text, bold=False, size=9.5, colour=None, align=None, italic=False, new=False):
    """Writes text into a cell. new=True starts another paragraph in the same cell."""
    par = cell.add_paragraph() if new else cell.paragraphs[0]
    if align is not None:
        par.alignment = align
    if text:
        run = par.add_run(text)
        run.bold, run.italic = bold, italic
        run.font.size = Pt(size)
        if colour is not None:
            run.font.color.rgb = colour
    return par


def min_height(row, cm):
    row.height = Cm(cm)
    row.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST


def label_cell(cell, text):
    shade(cell, TINT_HEX)
    write(cell, text, bold=True, size=8.5, colour=INK)


def head_cell(cell, text, align=None):
    shade(cell, INK_HEX)
    write(cell, text, bold=True, size=8.5, colour=WHITE, align=align)


def header_block(doc, title, business, meta):
    """Business details on the left, document title and numbers on the right."""
    tbl = table(doc, [10.0, 7.0], 1, grid=False)
    left, right = tbl.rows[0].cells
    write(left, business["name"], bold=True, size=14, colour=INK)
    for line in business["lines"]:
        write(left, line, size=9.5, new=True)
    write(right, title, bold=True, size=20, colour=INK, align=RIGHT)
    for label, value in meta:
        par = write(right, f"{label}: ", bold=True, size=9.5, align=RIGHT, new=True)
        par.add_run(value).font.size = Pt(9.5)
    gap(doc, 9)


def two_boxes(doc, left_label, left_lines, right_label, right_lines, height=1.9):
    tbl = table(doc, [8.5, 8.5], 2)
    label_cell(tbl.cell(0, 0), left_label)
    label_cell(tbl.cell(0, 1), right_label)
    min_height(tbl.rows[1], height)
    for cell, lines in ((tbl.cell(1, 0), left_lines), (tbl.cell(1, 1), right_lines)):
        for i, line in enumerate(lines):
            write(cell, line, new=i > 0)
    gap(doc)


def box(doc, label, lines, height):
    """A labelled box with grid lines, for free text."""
    tbl = table(doc, [PAGE_WIDTH_CM], 2)
    label_cell(tbl.cell(0, 0), label)
    min_height(tbl.rows[1], height)
    for i, line in enumerate(lines):
        write(tbl.cell(1, 0), line, new=i > 0)
    gap(doc)


def items_table(doc, headers, widths, items, rows=ITEM_ROWS):
    """Line items. The first column (description) is the wide one; the rest are right-aligned."""
    tbl = table(doc, widths, 1 + rows)
    for col, text in enumerate(headers):
        head_cell(tbl.cell(0, col), text, align=None if col == 0 else RIGHT)
    for r in range(rows):
        min_height(tbl.rows[r + 1], 0.66)
        values = items[r] if r < len(items) else [""] * len(headers)
        for col, text in enumerate(values):
            cell = tbl.cell(r + 1, col)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            write(cell, text, align=None if col == 0 else RIGHT)
    return tbl


def totals(doc, rows, strong_last=True, label_width=3.8, value_width=2.8):
    """Totals block, right-hand side of the page, under the last two item columns."""
    spare = PAGE_WIDTH_CM - label_width - value_width
    tbl = table(doc, [spare, label_width, value_width], len(rows), grid=False)
    for r, (label, value) in enumerate(rows):
        last = strong_last and r == len(rows) - 1
        min_height(tbl.rows[r], 0.62)
        for cell in (tbl.cell(r, 1), tbl.cell(r, 2)):
            border(cell)
            if last:
                shade(cell, TINT_HEX)
        for cell in (tbl.cell(r, 1), tbl.cell(r, 2)):
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        write(tbl.cell(r, 1), label, bold=last)
        write(tbl.cell(r, 2), value, bold=last, align=RIGHT)
    gap(doc)


def signature_table(doc, parties):
    """One row per person signing: name, signature, date."""
    tbl = table(doc, [6.0, 7.5, 3.5], len(parties) * 2)
    for i, (who, name, date) in enumerate(parties):
        top, bottom = tbl.rows[i * 2], tbl.rows[i * 2 + 1]
        for cell, text in zip(top.cells, (f"{who} name", "Signature", "Date")):
            label_cell(cell, text)
        min_height(bottom, 1.1)
        write(bottom.cells[0], name)
        write(bottom.cells[2], date)


def note(doc, text, bold=False, size=9, after=3):
    par = doc.add_paragraph()
    par.paragraph_format.space_after = Pt(after)
    run = par.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    return par


def heading(doc, text):
    par = doc.add_paragraph()
    par.paragraph_format.space_after = Pt(3)
    run = par.add_run(text)
    run.bold = True
    run.font.size = Pt(8.5)
    run.font.color.rgb = INK
    return par


# ---------------------------------------------------------------- content

BLANK_BUSINESS = {
    "name": "[Your business name]",
    "lines": ["ABN [your ABN]", "Licence no. [your licence number]",
              "[Phone]  |  [Email]", "[Business address]"],
}
BLANK_BUSINESS_NO_GST = BLANK_BUSINESS

# The example business is made up. The ABN and licence number are deliberately not real.
EXAMPLE_BUSINESS = {
    "name": "Example Carpentry (sample only)",
    "lines": ["ABN 00 000 000 000", "Licence no. 000000",
              "0491 570 156", "1 Sample Street, Sampletown"],
}

QUOTE_TERMS = [
    "1. This quote is valid for {valid} days from the date above.",
    "2. Deposit: {deposit} payable on acceptance. Balance: payable {balance}.",
    "3. This quote covers only the work listed above. Anything not listed is not included.",
    "4. Any change to the work will be priced and agreed in writing, as a variation, before "
    "that work starts.",
    "5. The price is based on what could be seen when the job was inspected. If a hidden "
    "problem is found, we will stop and talk through the options with you before going further.",
]


def build_quote(path, example=False):
    doc = new_document()
    if example:
        business = EXAMPLE_BUSINESS
        meta = [("Quote no.", "Q-0142"), ("Date", "3 March 2027"), ("Valid until", "2 April 2027")]
        customer = ["Sam Customer", "12 Sample Road, Sampletown", "0491 570 157"]
        site = ["12 Sample Road, Sampletown (back deck)", "Inspected 1 March 2027"]
        scope = ["Replace the rotted section of the back deck (about 6 square metres), including "
                 "two joists, and rebuild the three steps to the lawn. Match the existing board "
                 "width and finish with one coat of decking oil."]
        items = [
            ["Remove and dispose of damaged boards, joists and steps", "1", "$340.00", "$340.00"],
            ["Supply and fit 2 treated pine joists", "2", "$95.00", "$190.00"],
            ["Supply and lay hardwood decking boards (square metres)", "6", "$210.00", "$1,260.00"],
            ["Build 3 steps with treated pine stringers and hardwood treads", "1", "$680.00", "$680.00"],
            ["Stainless steel screws and fixings", "1", "$120.00", "$120.00"],
            ["Sand and apply one coat of decking oil to new work", "1", "$230.00", "$230.00"],
        ]
        total_rows = [("Subtotal (ex GST)", "$2,820.00"), ("GST (10%)", "$282.00"),
                      ("Total (inc GST)", "$3,102.00")]
        excluded = ["Repairs to any framing not listed above. Oiling or staining the existing "
                    "deck. Handrails. Council or other approvals."]
        fill = {"valid": "30", "deposit": "$310.00", "balance": "within 7 days of the invoice date"}
        signer = [("Customer", "", "")]
    else:
        business = BLANK_BUSINESS
        meta = [("Quote no.", "[number]"), ("Date", "[date]"), ("Valid until", "[date]")]
        customer = ["[Customer name]", "[Customer address]", "[Phone or email]"]
        site = ["[Site address, if different]", "[Date inspected]"]
        scope = ["[Describe the work in plain words: what will be done, where, with what "
                 "materials, and to what finish.]"]
        items = []
        total_rows = [("Subtotal (ex GST)", ""), ("GST (10%)", ""), ("Total (inc GST)", "")]
        excluded = ["[List what this quote does not cover.]"]
        fill = {"valid": "[30]", "deposit": "[amount: check your state's deposit limit]", "balance": "[on completion / within 7 days of the invoice date]"}
        signer = [("Customer", "", "")]

    header_block(doc, "QUOTE", business, meta)
    two_boxes(doc, "CUSTOMER", customer, "SITE", site, height=1.6)
    box(doc, "SCOPE OF WORK", scope, 1.9)
    items_table(doc, ["Description", "Qty", "Unit price", "Amount"], [10.4, 1.4, 2.4, 2.8], items)
    totals(doc, total_rows)
    if not example:
        # On the page itself, so a business that is not registered cannot miss it
        note(doc, "[Not registered for GST? Delete the Subtotal and GST rows above, change the last "
                  "label to Total, and type No GST has been charged in place of this note. "
                  "Registered for GST? Delete this note.]", after=6)
    box(doc, "NOT INCLUDED", excluded, 1.2)
    heading(doc, "TERMS")
    for line in QUOTE_TERMS:
        note(doc, line.format(**fill), after=2)
    gap(doc, 5)
    heading(doc, "ACCEPTANCE")
    note(doc, "I accept this quote and the terms above.", after=4)
    signature_table(doc, signer)
    doc.save(path)


def payment_box(doc, lines):
    box(doc, "HOW TO PAY", lines, 1.7)


def build_tax_invoice(path, example=False):
    doc = new_document()
    if example:
        business = EXAMPLE_BUSINESS
        meta = [("Invoice no.", "INV-0317"), ("Date issued", "19 March 2027"), ("Due date", "26 March 2027")]
        bill = ["Sam Customer", "12 Sample Road, Sampletown"]
        job = ["12 Sample Road, Sampletown (back deck)", "Quote Q-0142, variation V-01",
               "Work completed 18 March 2027"]
        items = [
            ["Remove and dispose of damaged boards, joists and steps", "1", "$340.00", "$34.00", "$374.00"],
            ["Supply and fit 2 treated pine joists", "2", "$95.00", "$19.00", "$209.00"],
            ["Supply and lay hardwood decking boards (square metres)", "6", "$210.00", "$126.00", "$1,386.00"],
            ["Build 3 steps with treated pine stringers and hardwood treads", "1", "$680.00", "$68.00", "$748.00"],
            ["Stainless steel screws and fixings", "1", "$120.00", "$12.00", "$132.00"],
            ["Sand and apply one coat of decking oil to new work", "1", "$230.00", "$23.00", "$253.00"],
            ["Variation V-01: replace one extra rotted joist", "1", "$160.00", "$16.00", "$176.00"],
        ]
        total_rows = [("Subtotal (ex GST)", "$2,980.00"), ("GST (10%)", "$298.00"),
                      ("Total (inc GST)", "$3,278.00"), ("Less deposit paid", "$310.00"),
                      ("Amount due", "$2,968.00")]
        pay = ["Bank transfer to: Example Carpentry   BSB 000-000   Account 00000000",
               "Reference: INV-0317",
               "Please pay by 26 March 2027. Thank you for your business."]
    else:
        business = BLANK_BUSINESS
        meta = [("Invoice no.", "[number]"), ("Date issued", "[date]"), ("Due date", "[date]")]
        bill = ["[Customer name]", "[Customer ABN, if the customer is a business]", "[Customer address]"]
        job = ["[Site address]", "[Quote or job number]", "[Date work was completed]"]
        items = []
        total_rows = [("Subtotal (ex GST)", ""), ("GST (10%)", ""), ("Total (inc GST)", ""),
                      ("Less deposit paid", ""), ("Amount due", "")]
        pay = ["Bank transfer to: [account name]   BSB [000-000]   Account [number]",
               "PayID: [phone, email or ABN]      Reference: [invoice number]",
               "Please pay by [date]. Thank you for your business."]

    header_block(doc, "TAX INVOICE", business, meta)
    two_boxes(doc, "BILL TO", bill, "JOB", job, height=1.5)
    items_table(doc, ["Description", "Qty", "Price (ex GST)", "GST", "Amount (inc GST)"],
                [8.2, 1.2, 2.6, 2.0, 3.0], items)
    totals(doc, total_rows, label_width=4.6, value_width=3.0)
    payment_box(doc, pay)
    doc.save(path)


def build_plain_invoice(path, example=False):
    doc = new_document()
    if example:
        business = EXAMPLE_BUSINESS
        meta = [("Invoice no.", "INV-0058"), ("Date issued", "19 March 2027"), ("Due date", "26 March 2027")]
        bill = ["Sam Customer", "12 Sample Road, Sampletown"]
        job = ["12 Sample Road, Sampletown (side gate)", "Quote Q-0031",
               "Work completed 18 March 2027"]
        items = [
            ["Remove old side gate and posts, take away", "1", "$120.00", "$120.00"],
            ["Supply and set 2 treated pine posts in concrete", "2", "$110.00", "$220.00"],
            ["Build and hang timber gate, 1.8 m high", "1", "$520.00", "$520.00"],
            ["Latch, hinges and drop bolt", "1", "$85.00", "$85.00"],
        ]
        total_rows = [("Total", "$945.00"), ("Less deposit paid", "$0.00"), ("Amount due", "$945.00")]
        name = "Example Carpentry"
        pay = ["Bank transfer to: Example Carpentry   BSB 000-000   Account 00000000",
               "Reference: INV-0058",
               "Please pay by 26 March 2027. Thank you for your business."]
    else:
        business = BLANK_BUSINESS_NO_GST
        meta = [("Invoice no.", "[number]"), ("Date issued", "[date]"), ("Due date", "[date]")]
        bill = ["[Customer name]", "[Customer address]"]
        job = ["[Site address]", "[Quote or job number]", "[Date work was completed]"]
        items = []
        total_rows = [("Total", ""), ("Less deposit paid", ""), ("Amount due", "")]
        name = "[Your business name]"
        pay = ["Bank transfer to: [account name]   BSB [000-000]   Account [number]",
               "PayID: [phone, email or ABN]      Reference: [invoice number]",
               "Please pay by [date]. Thank you for your business."]

    header_block(doc, "INVOICE", business, meta)
    two_boxes(doc, "BILL TO", bill, "JOB", job, height=1.5)
    items_table(doc, ["Description", "Qty", "Unit price", "Amount"], [10.4, 1.4, 2.4, 2.8], items)
    totals(doc, total_rows)
    note(doc, f"No GST has been charged. {name} is not registered for GST.", bold=True, size=9.5, after=6)
    payment_box(doc, pay)
    doc.save(path)


def build_variation(path, example=False):
    doc = new_document()
    tick = "☒"  # crossed box, used only in the filled-in example
    if example:
        business = EXAMPLE_BUSINESS
        meta = [("Variation no.", "V-01"), ("Date", "11 March 2027")]
        customer = ["Sam Customer", "12 Sample Road, Sampletown"]
        job = ["Quote Q-0142 dated 3 March 2027", "Back deck repair"]
        asked = f"{BOX} Customer      {BOX} The business      {tick} Found on site      {BOX} Other"
        change = ["Replace one extra joist under the middle of the deck. Supply and fit one "
                  "treated pine joist to match the two already quoted."]
        reason = ["When the old boards were lifted, a third joist was found to be rotted. "
                  "It could not be seen at the inspection. Photos sent to the customer on 11 March."]
        price_rows = [("Job price before this variation", "$3,102.00"),
                      ("This variation (add or deduct)", "add $176.00"),
                      ("New job price", "$3,278.00")]
        gst_line = "Prices include GST."
        time_rows = [("Extra time needed", "Half a day"), ("New expected finish date", "18 March 2027")]
        pay_line = "This variation will be added to the final invoice."
        signers = [("Customer", "", ""), ("Business", "", "")]
    else:
        business = BLANK_BUSINESS
        meta = [("Variation no.", "[number]"), ("Date", "[date]")]
        customer = ["[Customer name]", "[Site address]"]
        job = ["[Quote or job number, and its date]", "[Short name of the job]"]
        asked = f"{BOX} Customer      {BOX} The business      {BOX} Found on site      {BOX} Other"
        change = ["[Describe exactly what will be added, removed or done differently.]"]
        reason = ["[Why the change is needed. Mention any photos sent.]"]
        price_rows = [("Job price before this variation", ""),
                      ("This variation (add or deduct)", ""),
                      ("New job price", "")]
        gst_line = "[Prices include GST. / No GST has been charged.]"
        time_rows = [("Extra time needed", ""), ("New expected finish date", "")]
        pay_line = "This variation will be [added to the final invoice / invoiced when the variation work is done]."
        signers = [("Customer", "", ""), ("Business", "", "")]

    header_block(doc, "VARIATION", business, meta)
    two_boxes(doc, "CUSTOMER", customer, "ORIGINAL JOB", job, height=1.1)

    tbl = table(doc, [4.2, 12.8], 1)
    label_cell(tbl.cell(0, 0), "CHANGE ASKED FOR BY")
    write(tbl.cell(0, 1), asked, size=10.5)
    for cell in tbl.rows[0].cells:
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    min_height(tbl.rows[0], 0.8)
    gap(doc)

    box(doc, "DESCRIPTION OF THE CHANGE", change, 3.2)
    box(doc, "REASON", reason, 2.0)

    tbl = table(doc, [11.0, 6.0], 1 + len(price_rows))
    head_cell(tbl.cell(0, 0), "Effect on price")
    head_cell(tbl.cell(0, 1), "Amount", align=RIGHT)
    for r, (label, value) in enumerate(price_rows, start=1):
        last = r == len(price_rows)
        min_height(tbl.rows[r], 0.62)
        for cell in tbl.rows[r].cells:
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        write(tbl.cell(r, 0), label, bold=last)
        write(tbl.cell(r, 1), value, bold=last, align=RIGHT)
    gap(doc, 4)
    note(doc, gst_line + "  " + pay_line, after=6)

    tbl = table(doc, [11.0, 6.0], 1 + len(time_rows))
    head_cell(tbl.cell(0, 0), "Effect on time")
    head_cell(tbl.cell(0, 1), "", align=RIGHT)
    for r, (label, value) in enumerate(time_rows, start=1):
        min_height(tbl.rows[r], 0.62)
        for cell in tbl.rows[r].cells:
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        write(tbl.cell(r, 0), label)
        write(tbl.cell(r, 1), value, align=RIGHT)
    gap(doc, 9)

    heading(doc, "AGREEMENT")
    note(doc, "I agree to this change, its price and its effect on time. Work on this variation "
              "will not start until the customer has signed below.", after=4)
    signature_table(doc, signers)
    doc.save(path)


TEMPLATES = [
    ("01-Quote.docx", build_quote),
    ("02-Tax-Invoice-GST-Registered.docx", build_tax_invoice),
    ("03-Invoice-Not-GST-Registered.docx", build_plain_invoice),
    ("04-Variation-Form.docx", build_variation),
]


def build_all(template_dir, example_dir):
    """Writes the blank templates and the filled-in examples. Returns both lists of paths."""
    blanks, examples = [], []
    for name, builder in TEMPLATES:
        blank = template_dir / name
        builder(blank, example=False)
        blanks.append(blank)
        filled = example_dir / name.replace(".docx", "-EXAMPLE.docx")
        builder(filled, example=True)
        examples.append(filled)
    return blanks, examples
