"""
Builds the five editable templates that ship with the Solution Architect Interview Kit.

Usage:  python3 products/architect-kit/build_templates.py
Output: dist/architect-kit/templates/

  01-Solution-Design-Document.docx
  02-Architecture-Decision-Record.docx
  03-Requirements-Checklist.docx
  04-Options-Matrix.xlsx
  05-Project-Story-Worksheet.docx
"""

from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "dist" / "architect-kit" / "templates"

INK = RGBColor(0x14, 0x21, 0x3D)
ACCENT = RGBColor(0x1F, 0x5F, 0xD1)
GREY = RGBColor(0x6B, 0x75, 0x85)
INK_HEX, TINT_HEX = "14213D", "F3F6FB"
PAGE_WIDTH_CM = 17.0  # A4 minus 2 cm margins each side


# ---------------------------------------------------------------- Word helpers

def new_document(title_in_header):
    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    section.left_margin = section.right_margin = Cm(2)
    section.top_margin, section.bottom_margin = Cm(2), Cm(1.8)

    normal = doc.styles["Normal"]
    normal.font.name = "Arial"
    normal.font.size = Pt(10)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.15
    # Make East Asian text use the same font, otherwise Word may substitute
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")

    for name, size, colour, before, after in (
        ("Title", 24, INK, 0, 4),
        ("Heading 1", 15, INK, 14, 5),
        ("Heading 2", 11.5, ACCENT, 12, 4),
    ):
        style = doc.styles[name]
        style.font.name = "Arial"
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = colour
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True
        # Heading styles point at the theme font by default, which would override Arial
        fonts = style.element.rPr.rFonts
        fonts.set(qn("w:eastAsia"), "Arial")
        for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            if fonts.get(qn(attr)) is not None:
                del fonts.attrib[qn(attr)]

    header_par = section.header.paragraphs[0]
    run = header_par.add_run(title_in_header)
    run.font.size, run.font.color.rgb = Pt(8), GREY
    # No footer: documents made from these templates may be shown to an employer or an
    # interviewer, so they carry no branding. The licence is in READ-ME-FIRST.txt.
    return doc


def guidance(doc, text):
    """Grey italic helper text the buyer replaces with their own."""
    par = doc.add_paragraph()
    run = par.add_run(text)
    run.italic = True
    run.font.color.rgb = GREY
    return par


def shade(cell, hex_colour):
    props = cell._tc.get_or_add_tcPr()
    shading = OxmlElement("w:shd")
    shading.set(qn("w:val"), "clear")
    shading.set(qn("w:color"), "auto")
    shading.set(qn("w:fill"), hex_colour)
    props.append(shading)


def table(doc, headers, rows, widths_cm, body_height_cm=None, grey_body=True):
    """A bordered table with a dark header row. `rows` is a list of lists of text.
    Widths must add up to the page width so the table never runs off the page."""
    assert abs(sum(widths_cm) - PAGE_WIDTH_CM) < 0.01, f"widths add to {sum(widths_cm)}"
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.style = "Table Grid"
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tbl._tbl.tblPr.append(layout)

    # Word reads cell widths, LibreOffice and Google Docs read the column grid: set both
    for column, width in zip(tbl.columns, widths_cm):
        column.width = Cm(width)
    for col, (text, width) in enumerate(zip(headers, widths_cm)):
        cell = tbl.cell(0, col)
        cell.width = Cm(width)
        shade(cell, INK_HEX)
        run = cell.paragraphs[0].add_run(text)
        run.bold = True
        run.font.size = Pt(8.5)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        cell.paragraphs[0].paragraph_format.space_after = Pt(2)
    # Repeat the header row if the table continues on another page
    marker = OxmlElement("w:tblHeader")
    marker.set(qn("w:val"), "true")
    tbl.rows[0]._tr.get_or_add_trPr().append(marker)

    for r, row in enumerate(rows, start=1):
        if body_height_cm:
            tbl.rows[r].height = Cm(body_height_cm)
        for col, (text, width) in enumerate(zip(row, widths_cm)):
            cell = tbl.cell(r, col)
            cell.width = Cm(width)
            par = cell.paragraphs[0]
            par.paragraph_format.space_after = Pt(2)
            if text:
                run = par.add_run(text)
                run.font.size = Pt(9)
                if grey_body and text.startswith("e.g."):
                    run.italic = True
                    run.font.color.rgb = GREY
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return tbl


def field_table(doc, labels, label_width=4.5):
    """Two-column label / value table for document details."""
    tbl = doc.add_table(rows=len(labels), cols=2)
    tbl.style = "Table Grid"
    tbl.autofit = False
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tbl._tbl.tblPr.append(layout)
    tbl.columns[0].width, tbl.columns[1].width = Cm(label_width), Cm(PAGE_WIDTH_CM - label_width)
    for r, label in enumerate(labels):
        left, right = tbl.cell(r, 0), tbl.cell(r, 1)
        left.width, right.width = Cm(label_width), Cm(PAGE_WIDTH_CM - label_width)
        shade(left, TINT_HEX)
        run = left.paragraphs[0].add_run(label)
        run.bold = True
        run.font.size = Pt(9)
        for cell in (left, right):
            cell.paragraphs[0].paragraph_format.space_after = Pt(2)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def answer_box(doc, height_cm, hint=""):
    """An empty bordered box to write in."""
    tbl = doc.add_table(rows=1, cols=1)
    tbl.style = "Table Grid"
    tbl.autofit = False
    cell = tbl.cell(0, 0)
    cell.width = Cm(PAGE_WIDTH_CM)
    tbl.rows[0].height = Cm(height_cm)
    if hint:
        run = cell.paragraphs[0].add_run(hint)
        run.italic = True
        run.font.size = Pt(9)
        run.font.color.rgb = GREY
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def page_break(doc):
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


# ---------------------------------------------------------------- 01 Solution Design Document

def build_sdd():
    doc = new_document("Solution Design Document")
    doc.add_paragraph("Solution Design Document", style="Title")
    guidance(doc, "Replace the grey text throughout with your own. Delete any section that does not "
                  "apply: a short document that is read is worth more than a complete one that is not.")
    field_table(doc, ["Solution name", "Version and status", "Author", "Date", "Reviewers",
                      "Approver", "Related documents"])

    doc.add_paragraph("1. Purpose and scope", style="Heading 1")
    doc.add_paragraph("1.1 Purpose", style="Heading 2")
    guidance(doc, "Two or three sentences. What is this solution for, and what decision is this document "
                  "asking its readers to make or accept?")
    doc.add_paragraph("1.2 In scope", style="Heading 2")
    guidance(doc, "List what this design covers.")
    doc.add_paragraph("1.3 Out of scope", style="Heading 2")
    guidance(doc, "List what it deliberately does not cover, and where that is handled instead. "
                  "This section prevents more arguments than any other.")

    doc.add_paragraph("2. Business context", style="Heading 1")
    doc.add_paragraph("2.1 Problem and drivers", style="Heading 2")
    guidance(doc, "What problem is being solved, for whom, and why now? Include any deadline and what happens "
                  "if nothing is done.")
    doc.add_paragraph("2.2 Goals and measures of success", style="Heading 2")
    table(doc, ["Goal", "How it will be measured", "Target"],
          [["e.g. Orders continue during warehouse system outages", "e.g. Orders accepted while warehouse is offline", "e.g. 100%"],
           ["", "", ""], ["", "", ""]], [7.0, 6.5, 3.5])
    doc.add_paragraph("2.3 Stakeholders", style="Heading 2")
    table(doc, ["Name or role", "Interest in this solution", "Involvement"],
          [["e.g. Head of Operations", "e.g. Runs the service once live", "e.g. Approves operational design"],
           ["", "", ""], ["", "", ""]], [5.0, 7.5, 4.5])

    doc.add_paragraph("3. Requirements", style="Heading 1")
    doc.add_paragraph("3.1 Key functional requirements", style="Heading 2")
    guidance(doc, "Only the requirements that shape the architecture. Link to the full list elsewhere.")
    table(doc, ["Ref", "Requirement", "Priority"],
          [["F1", "", ""], ["F2", "", ""], ["F3", "", ""], ["F4", "", ""]], [1.5, 12.5, 3.0])
    doc.add_paragraph("3.2 Quality attributes", style="Heading 2")
    guidance(doc, "State each as a number that can be tested. Mark whether it is confirmed or assumed.")
    table(doc, ["Attribute", "Requirement", "Measure", "Confirmed or assumed"],
          [["Availability", "e.g. 99.9% during trading hours", "e.g. Monthly uptime report", ""],
           ["Recovery (RTO / RPO)", "", "", ""],
           ["Performance", "", "", ""],
           ["Scale and growth", "", "", ""],
           ["Security", "", "", ""],
           ["Compliance", "", "", ""],
           ["Operability", "", "", ""]], [3.5, 5.5, 4.5, 3.5])
    doc.add_paragraph("3.3 Constraints", style="Heading 2")
    guidance(doc, "Things the design must work within: deadline, budget, mandated technology, systems that "
                  "cannot change, skills available.")
    doc.add_paragraph("3.4 Assumptions", style="Heading 2")
    guidance(doc, "What you have taken to be true without confirmation. For each, say who can confirm it and "
                  "what changes if it is wrong.")

    doc.add_paragraph("4. Current state", style="Heading 1")
    guidance(doc, "A short description and a diagram of what exists today, and what is wrong with it. "
                  "Skip for an entirely new solution.")

    doc.add_paragraph("5. Solution overview", style="Heading 1")
    doc.add_paragraph("5.1 Summary", style="Heading 2")
    guidance(doc, "One paragraph a business sponsor could read. What the solution is, how it meets the goals, "
                  "and the main trade-off accepted.")
    doc.add_paragraph("5.2 Context diagram", style="Heading 2")
    guidance(doc, "Insert a diagram: the solution as one box, with the people and systems it interacts with "
                  "and what flows between them.")
    answer_box(doc, 6.0, "Diagram")
    doc.add_paragraph("5.3 Design principles", style="Heading 2")
    guidance(doc, "Three to five principles that guided the choices, each with a reason. "
                  "For example: \"Order capture must never depend on the warehouse system being available.\"")

    doc.add_paragraph("6. Solution design", style="Heading 1")
    doc.add_paragraph("6.1 Components", style="Heading 2")
    guidance(doc, "Insert a component diagram, then describe each component.")
    table(doc, ["Component", "Responsibility", "Technology", "New, changed or existing"],
          [["", "", "", ""], ["", "", "", ""], ["", "", "", ""], ["", "", "", ""]], [3.5, 6.5, 3.5, 3.5])
    doc.add_paragraph("6.2 Data", style="Heading 2")
    guidance(doc, "The main data held, which system owns each item, how sensitive it is, how long it is kept "
                  "and how it moves between components.")
    table(doc, ["Data", "System of record", "Classification", "Retention"],
          [["", "", "", ""], ["", "", "", ""], ["", "", "", ""]], [4.5, 5.0, 3.5, 4.0])
    doc.add_paragraph("6.3 Integration", style="Heading 2")
    table(doc, ["Interface", "From", "To", "Method and frequency", "Owner"],
          [["", "", "", "e.g. API, real time", ""], ["", "", "", "e.g. File, nightly", ""], ["", "", "", "", ""]],
          [4.0, 2.75, 2.75, 4.5, 3.0])
    doc.add_paragraph("6.4 Infrastructure and deployment", style="Heading 2")
    guidance(doc, "Where it runs, how environments are laid out, how it scales, and how releases are deployed "
                  "and rolled back. Insert a deployment diagram.")
    doc.add_paragraph("6.5 Security", style="Heading 2")
    guidance(doc, "How users and services are identified, who can reach what, how data is protected in transit "
                  "and at rest, where the trust boundaries are, and the main threats considered.")
    doc.add_paragraph("6.6 Operations", style="Heading 2")
    guidance(doc, "Monitoring and alerting, backup and recovery, support model, and how the design meets the "
                  "availability and recovery requirements in section 3.2.")

    doc.add_paragraph("7. Options considered", style="Heading 1")
    guidance(doc, "The realistic alternatives and why they were not chosen. Use the Options Matrix "
                  "spreadsheet for the comparison and summarise it here.")
    table(doc, ["Option", "Summary", "Why chosen or rejected"],
          [["A (recommended)", "", ""], ["B", "", ""], ["C", "", ""]], [3.5, 6.5, 7.0])

    doc.add_paragraph("8. Key decisions", style="Heading 1")
    guidance(doc, "One line per significant decision, each linked to its decision record.")
    table(doc, ["Ref", "Decision", "Main trade-off accepted", "Record"],
          [["D1", "", "", "ADR-001"], ["D2", "", "", ""], ["D3", "", "", ""]], [1.5, 6.5, 6.5, 2.5])

    doc.add_paragraph("9. Risks, issues and dependencies", style="Heading 1")
    table(doc, ["Ref", "Description", "Likelihood", "Impact", "Response", "Owner"],
          [["R1", "", "", "", "", ""], ["R2", "", "", "", "", ""], ["R3", "", "", "", "", ""]],
          [1.3, 5.2, 2.2, 2.0, 4.0, 2.3])

    doc.add_paragraph("10. Delivery approach", style="Heading 1")
    guidance(doc, "Phases and what each delivers, the migration and cut-over approach, how it will be tested "
                  "(including performance, failover and security), and what must be true before go-live.")

    doc.add_paragraph("11. Cost", style="Heading 1")
    guidance(doc, "Give ranges and state the assumptions behind them.")
    table(doc, ["Item", "One-off cost", "Running cost per year", "Assumptions"],
          [["Build and migration", "", "", ""], ["Infrastructure and platform", "", "", ""],
           ["Licences and subscriptions", "", "", ""], ["Support and operations", "", "", ""]],
          [4.5, 3.0, 3.5, 6.0])

    doc.add_paragraph("12. Open questions", style="Heading 1")
    table(doc, ["Question", "Owner", "Needed by"], [["", "", ""], ["", "", ""], ["", "", ""]], [10.5, 3.5, 3.0])

    doc.save(OUT / "01-Solution-Design-Document.docx")


# ---------------------------------------------------------------- 02 Architecture Decision Record

def build_adr():
    doc = new_document("Architecture Decision Record")
    doc.add_paragraph("Architecture Decision Record", style="Title")
    guidance(doc, "One record per decision. Keep it to a page. A worked example follows on the next page.")
    field_table(doc, ["Record number and title", "Status (proposed, accepted, superseded)", "Date",
                      "Decision makers", "Consulted"], label_width=6.5)

    doc.add_paragraph("Context", style="Heading 1")
    guidance(doc, "What situation makes this decision necessary? Include the requirement or constraint that "
                  "is driving it. Facts only, no solution yet.")
    doc.add_paragraph("Decision drivers", style="Heading 1")
    guidance(doc, "The three or four things that matter most in making this choice, in order of importance.")
    doc.add_paragraph("Options considered", style="Heading 1")
    table(doc, ["Option", "Advantages", "Disadvantages"],
          [["1.", "", ""], ["2.", "", ""], ["3.", "", ""]], [4.0, 6.5, 6.5], body_height_cm=1.6)
    doc.add_paragraph("Decision", style="Heading 1")
    guidance(doc, "\"We will ...\" One or two sentences stating the choice, then the reason it was preferred.")
    doc.add_paragraph("Consequences", style="Heading 1")
    guidance(doc, "What becomes easier. What becomes harder or is given up. What follow-up work this creates.")
    doc.add_paragraph("Review trigger", style="Heading 1")
    guidance(doc, "What would have to change for this decision to be reopened?")

    page_break(doc)
    doc.add_paragraph("Worked example", style="Title")
    field_table(doc, ["Record number and title", "Status", "Date", "Decision makers", "Consulted"],
                label_width=6.5)
    # Fill the example's field values
    values = ["ADR-004: Decouple order capture from the warehouse system with a queue", "Accepted",
              "(date)", "Solution architect, engineering lead", "Warehouse systems team, operations"]
    for row, value in zip(doc.tables[-1].rows, values):
        row.cells[1].paragraphs[0].add_run(value).font.size = Pt(9)

    doc.add_paragraph("Context", style="Heading 1")
    doc.add_paragraph("The order service currently calls the warehouse system directly to reserve stock "
                      "when an order is placed. The warehouse system slows down sharply during sales events "
                      "and is taken offline for maintenance several times a year. When it is slow or "
                      "unavailable, customers cannot complete orders. The business requires that orders are "
                      "accepted at all times.")
    doc.add_paragraph("Decision drivers", style="Heading 1")
    for line in ("Orders must be accepted when the warehouse system is slow or offline.",
                 "The warehouse system cannot be changed within this project.",
                 "The team is small, so added operational work must be modest."):
        doc.add_paragraph(line, style="List Number")
    doc.add_paragraph("Options considered", style="Heading 1")
    table(doc, ["Option", "Advantages", "Disadvantages"],
          [["1. Keep the direct call, add retries and a timeout",
            "Smallest change. Stock is confirmed before the customer sees a confirmation.",
            "Orders still fail during outages. Retries add load to an already slow system."],
           ["2. Place a queue between the order service and the warehouse system",
            "Orders are accepted regardless of warehouse availability. Smooths peaks in load.",
            "Stock is confirmed after the order is taken. Needs handling for duplicates and for orders "
            "that cannot be fulfilled."],
           ["3. Keep a local copy of stock levels in the order service",
            "Fast stock checks with no call to the warehouse.",
            "Two sources of stock data to keep in step. Still needs a queue for reservations."]],
          [4.0, 6.5, 6.5], grey_body=False)
    doc.add_paragraph("Decision", style="Heading 1")
    doc.add_paragraph("We will place a durable queue between the order service and the warehouse system "
                      "(option 2). It is the only option that meets the requirement to accept orders during "
                      "warehouse outages without changing the warehouse system.")
    doc.add_paragraph("Consequences", style="Heading 1")
    for line in ("Orders are accepted during warehouse slowdowns and maintenance.",
                 "Stock becomes eventually consistent: an order may be accepted for an item that has just "
                 "sold out. A back-order and customer notification process is required.",
                 "The warehouse consumer must be safe to run twice for the same order.",
                 "Queue depth and message age must be monitored and alerted on."):
        doc.add_paragraph(line, style="List Bullet")
    doc.add_paragraph("Review trigger", style="Heading 1")
    doc.add_paragraph("Reopen if the warehouse system is replaced, or if back-orders exceed an agreed "
                      "share of orders.")
    doc.save(OUT / "02-Architecture-Decision-Record.docx")


# ---------------------------------------------------------------- 03 Requirements checklist

CHECKLIST = [
    ("Business and scope", [
        "What problem is being solved, and for whom?",
        "Why now? Is there a fixed date, and what happens if it is missed?",
        "How will success be measured?",
        "What is explicitly out of scope?",
        "What exists today, and what is wrong with it?",
        "Who is accountable for the outcome, and who approves the design?",
    ]),
    ("Users and usage", [
        "Who are the users (internal, customers, partners, other systems)?",
        "How many are there now, and how many are expected in three years?",
        "Where are they located, and on what devices and networks?",
        "When do they use it (hours, days, seasons)?",
        "What are the most frequent and the most important things they do?",
    ]),
    ("Scale and performance", [
        "What are the transaction or event volumes per day, on average and at peak?",
        "What causes peaks, and how predictable are they?",
        "How much data is held now, and how fast does it grow?",
        "For which actions is someone waiting, and what response time is acceptable?",
        "Which work can be done later, in the background?",
    ]),
    ("Availability and recovery", [
        "What does an hour of downtime cost the business? A day?",
        "During which hours must it be available? Is there a maintenance window?",
        "What is the availability target, and how is it measured?",
        "After a disaster, how quickly must it be back (RTO)?",
        "How much recent data can be lost (RPO)?",
        "Which functions must keep working if a dependency is down?",
    ]),
    ("Data", [
        "What are the main kinds of data, and which system owns each?",
        "How sensitive is each (public, internal, personal, regulated)?",
        "Where must data be stored, and where must it not be?",
        "How long must it be kept, and when must it be deleted?",
        "How accurate and how fresh must it be?",
        "Is it acceptable for two users to briefly see different answers?",
        "Is there existing data to migrate, and what state is it in?",
        "Who needs reports or analysis, and how current must they be?",
    ]),
    ("Security and compliance", [
        "How will users be identified? Is there an existing identity provider?",
        "What roles exist, and what should each be able to do?",
        "Which laws, regulations or standards apply?",
        "What must be recorded for audit, and for how long?",
        "Who is likely to attack it, and what would they want?",
        "Are there requirements for encryption, key ownership or network isolation?",
        "Does any third party handle the data?",
    ]),
    ("Integration", [
        "Which systems must it exchange data with?",
        "For each: what data, in which direction, how often, and by what method?",
        "Which of those systems can be changed, and which cannot?",
        "Who owns each of them, and are those teams available?",
        "What happens if an integrated system is slow or unavailable?",
        "Are there existing integration standards or platforms to use?",
    ]),
    ("Operations", [
        "Who will run and support it, during which hours?",
        "How will they know it is unhealthy before users do?",
        "How often will it be released, and how is a release rolled back?",
        "What environments are needed (development, test, production)?",
        "What skills does the operating team already have?",
    ]),
    ("Delivery constraints", [
        "What is the deadline, and how firm is it?",
        "What technologies or platforms are mandated or prohibited?",
        "What skills does the delivery team have?",
        "Which decisions have already been made?",
        "What is most likely to change after go-live, and how often will it be released?",
        "What other projects does this depend on, or compete with?",
    ]),
    ("Cost", [
        "What is the budget to build, and to run each year?",
        "Who pays as usage grows?",
        "Are there existing licences or agreements that should be used?",
        "What would the business give up to reduce cost?",
    ]),
]


def build_checklist():
    doc = new_document("Requirements and Quality Attributes Checklist")
    doc.add_paragraph("Requirements and Quality Attributes Checklist", style="Title")
    guidance(doc, "Ask these before designing. Record the answer and whether it is confirmed (C) or an "
                  "assumption (A). Assumptions are fine as long as they are written down and someone is "
                  "named to confirm them.")
    field_table(doc, ["Solution or project", "Completed by", "Date"])
    total = 0
    for heading, questions in CHECKLIST:
        doc.add_paragraph(heading, style="Heading 1")
        table(doc, ["Question", "Answer", "C / A"],
              [[q, "", ""] for q in questions], [7.5, 8.0, 1.5], body_height_cm=1.0)
        total += len(questions)
    doc.save(OUT / "03-Requirements-Checklist.docx")
    return total


# ---------------------------------------------------------------- 05 Project story worksheet

def build_story_worksheet():
    doc = new_document("Project Story Worksheet")
    doc.add_paragraph("Project Story Worksheet", style="Title")
    guidance(doc, "One copy per story. Prepare three: your strongest design, one that went wrong, and one "
                  "where people were the hard part. Use bullet points, not sentences, and practise telling "
                  "it aloud in under three minutes.")
    field_table(doc, ["Story name", "Type (strongest / went wrong / people)", "My role", "When, and for how long"],
                label_width=6.5)

    parts = [
        ("1. Context", "The organisation, the problem, why it mattered.", 1.7),
        ("2. Constraints", "The numbers and limits that shaped the design.", 1.7),
        ("3. Options", "The two or three approaches seriously considered.", 2.0),
        ("4. Decision", "What was chosen, why, and what was given up. What was mine?", 2.3),
        ("5. Outcome", "What happened, with a number.", 1.5),
        ("6. Hindsight", "What I would do differently, and why.", 1.5),
    ]
    for title, hint, height in parts:
        doc.add_paragraph(title, style="Heading 2")
        answer_box(doc, height, hint)

    page_break(doc)
    doc.add_paragraph("The numbers", style="Heading 1")
    guidance(doc, "Write these down now. Numbers you have to invent on the spot sound invented.")
    table(doc, ["Measure", "Value"],
          [["Users or customers", ""], ["Volumes (per day, at peak)", ""], ["Data size", ""],
           ["Team size", ""], ["Duration", ""], ["Cost to build / to run, if known", ""],
           ["Availability or performance achieved", ""], ["Business result", ""]], [8.0, 9.0], body_height_cm=0.8)

    doc.add_paragraph("Follow-up questions to rehearse", style="Heading 1")
    guidance(doc, "Tick each one when you can answer it aloud in under a minute.")
    for q in ("Why that option and not the other one?",
              "What was the hardest technical problem, and how was it solved?",
              "Who disagreed with the design, and what happened?",
              "How did you know it was working after go-live?",
              "What happened when it failed?",
              "How much did it cost to run, and what drove that?",
              "What did security or compliance require, and how was that met?",
              "What would break first if usage grew tenfold?",
              "What technical debt did you knowingly take on?",
              "If you started again today, what would you change?",
              "What did you personally learn?",
              "Can you draw it in under three minutes?"):
        par = doc.add_paragraph()
        par.paragraph_format.space_after = Pt(3)
        par.add_run("☐  ").font.size = Pt(12)
        par.add_run(q)
    doc.add_paragraph("Confidentiality check", style="Heading 1")
    doc.add_paragraph("Before using this story, remove anything that belongs to an employer or client: "
                      "names where sensitive, exact figures, security detail and commercial terms.")
    doc.save(OUT / "05-Project-Story-Worksheet.docx")


# ---------------------------------------------------------------- 04 Options matrix (spreadsheet)

CRITERIA_ROWS = 8          # rows 6..13
FIRST, LAST = 6, 6 + CRITERIA_ROWS - 1
OPTION_COLS = ["D", "E", "F", "G"]


def build_matrix_sheet(ws, title, criteria, option_names, scores):
    navy = PatternFill("solid", fgColor=INK_HEX)
    tint = PatternFill("solid", fgColor=TINT_HEX)
    entry = PatternFill("solid", fgColor="FFF8DC")
    result = PatternFill("solid", fgColor="E3F1E8")
    thin = Side(style="thin", color="C9D0DA")
    box = Border(left=thin, right=thin, top=thin, bottom=thin)
    white_bold = Font(name="Arial", bold=True, color="FFFFFF", size=10)
    base = Font(name="Arial", size=10)
    bold = Font(name="Arial", bold=True, size=10)

    for col, width in zip("ABCDEFG", (4, 38, 11, 16, 16, 16, 16)):
        ws.column_dimensions[col].width = width

    ws["B1"] = title
    ws["B1"].font = Font(name="Arial", bold=True, size=16, color=INK_HEX)
    ws["B2"] = ("Yellow cells are for you to fill in. Green cells are calculated. "
                "Weight: how much the criterion matters (any scale, e.g. 1 to 5). "
                "Score: how well the option meets it, 1 (poorly) to 5 (very well).")
    ws["B2"].font = Font(name="Arial", italic=True, size=9, color="5B6676")
    ws["B2"].alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells("B2:G2")
    ws.row_dimensions[2].height = 30

    ws["B3"] = "Decision being made:"
    ws["B3"].font = bold
    ws.merge_cells("C3:G3")
    ws["C3"].fill = entry
    ws["C3"].border = box
    ws["C3"].font = base

    headers = ["#", "Criterion", "Weight"] + option_names
    for col, text in zip("ABCDEFG", headers):
        cell = ws[f"{col}5"]
        cell.value = text
        cell.font, cell.fill, cell.border = white_bold, navy, box
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[5].height = 32
    for col in OPTION_COLS:      # option names are editable
        ws[f"{col}5"].fill = PatternFill("solid", fgColor="2B3A5E")

    for i in range(CRITERIA_ROWS):
        row = FIRST + i
        ws[f"A{row}"] = i + 1
        ws[f"A{row}"].font, ws[f"A{row}"].fill, ws[f"A{row}"].border = base, tint, box
        ws[f"A{row}"].alignment = Alignment(horizontal="center")
        name, weight = criteria[i] if i < len(criteria) else (None, None)
        ws[f"B{row}"] = name
        ws[f"C{row}"] = weight
        for col in "BC" + "".join(OPTION_COLS):
            cell = ws[f"{col}{row}"]
            cell.fill, cell.border, cell.font = entry, box, base
            if col != "B":
                cell.alignment = Alignment(horizontal="center")
        for col, column_scores in zip(OPTION_COLS, scores):
            if i < len(column_scores):
                ws[f"{col}{row}"] = column_scores[i]

    weights = f"$C${FIRST}:$C${LAST}"
    total_row, rank_row, share_row = LAST + 2, LAST + 3, LAST + 4
    ws[f"B{total_row}"] = "Weighted score (out of 5)"
    ws[f"B{rank_row}"] = "Rank (1 = best)"
    ws[f"B{share_row}"] = "Criteria scored"
    for row in (total_row, rank_row, share_row):
        ws[f"B{row}"].font = bold
    totals = f"$D${total_row}:$G${total_row}"
    for col in OPTION_COLS:
        scores_range = f"{col}{FIRST}:{col}{LAST}"
        # Weighted average over the criteria that have both a weight and a score,
        # so a half-filled column is not unfairly penalised or shown as zero.
        ws[f"{col}{total_row}"] = (
            f'=IF(SUMPRODUCT({weights}*({scores_range}<>""))=0,"",'
            f'SUMPRODUCT({weights}*{scores_range})/SUMPRODUCT({weights}*({scores_range}<>"")))')
        ws[f"{col}{rank_row}"] = f'=IF({col}{total_row}="","",RANK({col}{total_row},{totals}))'
        ws[f"{col}{share_row}"] = f'=COUNT({scores_range})&" of "&COUNT({weights})'
        for row in (total_row, rank_row, share_row):
            cell = ws[f"{col}{row}"]
            cell.fill, cell.border = result, box
            cell.font = bold if row != share_row else base
            cell.alignment = Alignment(horizontal="center")
        ws[f"{col}{total_row}"].number_format = "0.00"

    # Highlight the winner
    ws.conditional_formatting.add(
        f"D{rank_row}:G{rank_row}",
        CellIsRule(operator="equal", formula=["1"], fill=PatternFill("solid", bgColor="1C7A4A"),
                   font=Font(bold=True, color="FFFFFF")))

    note_row = share_row + 2
    ws[f"B{note_row}"] = ("Check: if changing one weight by a point changes the winner, the options are close "
                          "and the decision rests on that criterion. Say so when you present it.")
    ws[f"B{note_row}"].font = Font(name="Arial", italic=True, size=9, color="5B6676")
    ws[f"B{note_row}"].alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells(f"B{note_row}:G{note_row}")
    ws.row_dimensions[note_row].height = 30

    whole = DataValidation(type="whole", operator="between", formula1="1", formula2="5",
                           showErrorMessage=True, errorTitle="Score", error="Enter a whole number from 1 to 5.")
    whole.add(f"D{FIRST}:G{LAST}")
    positive = DataValidation(type="decimal", operator="greaterThanOrEqual", formula1="0",
                              showErrorMessage=True, errorTitle="Weight", error="Enter a number of 0 or more.")
    positive.add(f"C{FIRST}:C{LAST}")
    ws.add_data_validation(whole)
    ws.add_data_validation(positive)
    ws.freeze_panes = "C6"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.sheet_properties.pageSetUpPr.fitToPage = True


def build_matrix():
    wb = Workbook()
    blank = wb.active
    blank.title = "Matrix"
    default_criteria = [("Meets the key requirements", 5), ("Delivery risk", 4), ("Cost over three years", 4),
                        ("Fit with team skills", 3), ("Operational effort", 3), ("Security and compliance", 3),
                        ("Room to grow and change", 2), (None, None)]
    build_matrix_sheet(blank, "Options and Trade-off Matrix", default_criteria,
                       ["Option A", "Option B", "Option C", "Option D"], [[], [], [], []])

    example = wb.create_sheet("Worked example")
    build_matrix_sheet(
        example, "Worked example: one view of the customer (guide, Chapter 6, Scenario 2)",
        [("Delivered within six months", 5), ("Disruption to the acquired team", 4),
         ("Data freshness", 2), ("Cost over three years", 3),
         ("Operational effort", 3), ("Useful for later consolidation", 3), (None, None), (None, None)],
        ["Migrate into one CRM now", "Two-way sync", "Live query of both", "Read-only hub"],
        [[1, 1, 5, 2, 4, 5], [2, 4, 4, 2, 1, 1], [3, 5, 5, 4, 3, 1], [5, 5, 3, 3, 3, 4]])
    example["C3"] = "How to give account managers a single view of each customer after the acquisition"

    notes = wb.create_sheet("How to use")
    notes.column_dimensions["A"].width = 110
    lines = [
        ("How to use this matrix", True),
        ("1. Write the decision at the top. A matrix compares answers to one question.", False),
        ("2. List the criteria that matter for this decision. Replace the suggested ones. Five to seven is enough.", False),
        ("3. Agree the criteria and weights with the decision-maker BEFORE scoring. Otherwise the weights get adjusted to fit a favourite.", False),
        ("4. Rename the options in the dark header cells. Include 'do nothing' if it is a real choice.", False),
        ("5. Score each option from 1 to 5 against each criterion. Be able to justify every score in one sentence.", False),
        ("6. For criteria where less is better (cost, risk, effort), score the BETTER outcome higher: low cost = 5.", False),
        ("7. Read the weighted score and rank. Then test it: change the most debatable weight by one point and see whether the winner changes.", False),
        ("", False),
        ("What the numbers mean", True),
        ("Weighted score = sum of (weight x score) divided by sum of weights, counted only over criteria that have a score.", False),
        ("It is a weighted average, so it is always between 1 and 5.", False),
        ("'Criteria scored' shows how many criteria each option has been scored on. Compare options only when these match: an option with a criterion left blank is not judged on the same basis as the others.", False),
        ("", False),
        ("A caution", True),
        ("A weighted score makes a judgement look like a calculation. Use it to structure the discussion and to show your reasoning, not to replace it.", False),
    ]
    for i, (text, is_heading) in enumerate(lines, start=1):
        cell = notes[f"A{i}"]
        cell.value = text
        cell.font = Font(name="Arial", bold=is_heading, size=12 if is_heading else 10,
                         color=INK_HEX if is_heading else "000000")
        cell.alignment = Alignment(wrap_text=True, vertical="top")
    wb.save(OUT / "04-Options-Matrix.xlsx")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    build_sdd()
    build_adr()
    count = build_checklist()
    build_matrix()
    build_story_worksheet()
    print(f"Templates written to {OUT.relative_to(ROOT)} (checklist has {count} questions)")
