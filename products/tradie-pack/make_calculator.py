"""
Job pricing calculator for the Tradie Paperwork Pack (Australia).

One workbook, five sheets:

  How to use            short instructions and a markup / margin table
  Job price             blank calculator for one job
  Job price example     the same sheet filled in (the worked example in the guide)
  Hourly rate           blank calculator for an hourly charge-out rate
  Hourly rate example   the same sheet filled in

The blank and example sheets are built by the same function, so their formulas are identical.
build.py recalculates the workbook in LibreOffice and compares every calculated cell in the
two example sheets with the hand-worked figures in EXPECTED below.

How the job price is worked out:
  cost of the job  = labour cost + materials cost + other job costs + overhead allowance
  suggested price  = (labour + other costs + overheads) / (1 - target margin)
                     + materials cost x (1 + materials markup)
  profit           = price before GST - cost of the job
  margin achieved  = profit / price before GST
"""

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

INK_HEX, TINT_HEX = "1B2638", "EEF1F5"
NAVY = PatternFill("solid", fgColor=INK_HEX)
TINT = PatternFill("solid", fgColor=TINT_HEX)
ENTRY = PatternFill("solid", fgColor="FFF8DC")
RESULT = PatternFill("solid", fgColor="E3F1E8")
THIN = Side(style="thin", color="B5BDC9")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
BASE = Font(name="Arial", size=10)
BOLD = Font(name="Arial", size=10, bold=True)
WHITE_BOLD = Font(name="Arial", size=10, bold=True, color="FFFFFF")
HINT = Font(name="Arial", size=9, italic=True, color="5B6676")
MONEY = '"$"#,##0.00'
PERCENT = "0.0%"
HOURS = "#,##0.##"

LABOUR_ROWS, MATERIAL_ROWS, OTHER_ROWS, OVERHEAD_ROWS = 4, 8, 4, 10


class Sheet:
    """Small wrapper that keeps the cell styling in one place."""

    def __init__(self, ws, title, intro):
        self.ws = ws
        for col, width in zip("ABCDEF", (2, 46, 12, 15, 16, 62)):
            ws.column_dimensions[col].width = width
        ws["B1"] = title
        ws["B1"].font = Font(name="Arial", bold=True, size=15, color=INK_HEX)
        ws["B2"] = intro
        ws["B2"].font = HINT
        ws["B2"].alignment = Alignment(wrap_text=True, vertical="top")
        ws.merge_cells("B2:F2")
        ws.row_dimensions[2].height = 28
        ws.sheet_view.showGridLines = False
        ws.page_setup.orientation = "landscape"
        ws.page_setup.paperSize = 9  # A4
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True

    def header(self, row, texts):
        for col, text in zip("BCDE", texts):
            cell = self.ws[f"{col}{row}"]
            cell.value = text
            cell.font, cell.fill, cell.border = WHITE_BOLD, NAVY, BOX
            cell.alignment = Alignment(horizontal="left" if col == "B" else "right", vertical="center")

    def label(self, row, text, bold=False):
        cell = self.ws[f"B{row}"]
        cell.value = text
        cell.font, cell.border = (BOLD if bold else BASE), BOX
        cell.alignment = Alignment(wrap_text=True, vertical="center")
        for col in "CDE":
            self.ws[f"{col}{row}"].border = BOX

    def entry(self, ref, value=None, fmt=None, text=False):
        cell = self.ws[ref]
        cell.value = value
        cell.fill, cell.border, cell.font = ENTRY, BOX, BASE
        cell.alignment = Alignment(horizontal="left" if text else "right", vertical="center",
                                   wrap_text=text)
        if fmt:
            cell.number_format = fmt

    def result(self, ref, formula, fmt=MONEY, bold=False):
        cell = self.ws[ref]
        cell.value = formula
        cell.fill, cell.border, cell.font = RESULT, BOX, (BOLD if bold else BASE)
        cell.alignment = Alignment(horizontal="right", vertical="center")
        cell.number_format = fmt

    def hint(self, row, text, height=None):
        cell = self.ws[f"F{row}"]
        cell.value = text
        cell.font = HINT
        cell.alignment = Alignment(wrap_text=True, vertical="center", indent=1)
        if height:
            self.ws.row_dimensions[row].height = height

    def validate(self, kind, ref, **options):
        rule = DataValidation(type=kind, showErrorMessage=True, **options)
        rule.add(ref)
        self.ws.add_data_validation(rule)

    def gst_switch(self, row):
        self.label(row, "Registered for GST?", bold=True)
        self.entry(f"C{row}", "Yes")
        self.ws[f"C{row}"].alignment = Alignment(horizontal="center")
        self.validate("list", f"C{row}", formula1='"Yes,No"', allow_blank=True,
                      errorTitle="GST", error="Choose Yes or No.")


def percent_rule(sheet, ref):
    sheet.validate("decimal", ref, operator="between", formula1="0", formula2="0.95",
                   errorTitle="Percentage", error="Enter a percentage from 0% to 95%, with the % sign. For example 20%.")


# ---------------------------------------------------------------- Job price

# Row numbers on the Job price sheets. build.py uses these to check the results.
J = {"gst": 4, "labour": 7, "labour_total": 11, "materials": 14, "materials_total": 22,
     "markup": 23, "materials_charged": 24, "other": 27, "other_total": 31, "overhead": 34,
     "cost": 37, "margin": 38, "suggested": 39, "yours": 40, "price": 41, "gst_amount": 42,
     "total": 43, "profit": 46, "margin_made": 47, "markup_made": 48, "warning": 49}


def build_job_sheet(ws, data=None):
    data = data or {}
    sheet = Sheet(ws, "Job price" + (" (worked example)" if data else ""),
                  "Yellow cells are for you to fill in. Green cells are calculated. Work down the page. "
                  "If you are registered for GST, enter every cost without GST. If you are not, enter costs "
                  "including GST, because you cannot claim it back.")
    ws["B3"] = "Job"
    ws["B3"].font, ws["B3"].border = BOLD, BOX
    ws.merge_cells("C3:E3")
    sheet.entry("C3", data.get("job"), text=True)
    for col in "DE":
        ws[f"{col}3"].border = BOX
    sheet.gst_switch(J["gst"])
    ws[f"C{J['gst']}"].value = data.get("gst", "Yes")
    sheet.hint(J["gst"], "Choose No if you are not registered. GST is then left off the price.")

    # 1. Labour
    first = J["labour"]
    last = first + LABOUR_ROWS - 1
    sheet.header(first - 1, ["1. Labour", "Hours", "Cost per hour", "Cost"])
    sheet.hint(first - 1, "Cost per hour is what an hour of that person costs the business, before overheads "
                          "and profit. For yourself, use the Hourly rate sheet.", 28)
    for i in range(LABOUR_ROWS):
        row = first + i
        name, hours, rate = (data.get("labour", []) + [(None, None, None)] * LABOUR_ROWS)[i]
        sheet.label(row, None)
        sheet.entry(f"B{row}", name, text=True)
        sheet.entry(f"C{row}", hours, HOURS)
        sheet.entry(f"D{row}", rate, MONEY)
        sheet.result(f"E{row}", f'=IF(OR(C{row}="",D{row}=""),"",C{row}*D{row})')
    row = J["labour_total"]
    sheet.label(row, "Labour hours and labour cost", bold=True)
    sheet.result(f"C{row}", f"=SUM(C{first}:C{last})", HOURS, bold=True)
    sheet.result(f"E{row}", f"=SUM(E{first}:E{last})", bold=True)

    # 2. Materials
    first = J["materials"]
    last = first + MATERIAL_ROWS - 1
    sheet.header(first - 1, ["2. Materials", "Quantity", "Cost each", "Cost"])
    sheet.hint(first - 1, "What you pay your supplier, not what you charge.")
    for i in range(MATERIAL_ROWS):
        row = first + i
        name, qty, each = (data.get("materials", []) + [(None, None, None)] * MATERIAL_ROWS)[i]
        sheet.label(row, None)
        sheet.entry(f"B{row}", name, text=True)
        sheet.entry(f"C{row}", qty, HOURS)
        sheet.entry(f"D{row}", each, MONEY)
        sheet.result(f"E{row}", f'=IF(OR(C{row}="",D{row}=""),"",C{row}*D{row})')
    total, markup, charged = J["materials_total"], J["markup"], J["materials_charged"]
    sheet.label(total, "Materials cost", bold=True)
    sheet.result(f"E{total}", f"=SUM(E{first}:E{last})", bold=True)
    sheet.label(markup, "Markup on materials")
    sheet.entry(f"D{markup}", data.get("markup"), PERCENT)
    percent_rule(sheet, f"D{markup}")
    sheet.result(f"E{markup}", f"=ROUND(E{total}*D{markup},2)")
    sheet.hint(markup, "A percentage added to the cost. It pays for pick-up, handling, waste and "
                       "warranty. Type it with the % sign, for example 20%.", 28)
    sheet.label(charged, "Materials charged to the customer", bold=True)
    sheet.result(f"E{charged}", f"=E{total}+E{markup}", bold=True)

    # 3. Other job costs
    first = J["other"]
    last = first + OTHER_ROWS - 1
    sheet.header(first - 1, ["3. Other job costs", "", "", "Cost"])
    sheet.hint(first - 1, "Subcontractors, equipment hire, tip fees, permits, parking, travel.")
    for i in range(OTHER_ROWS):
        row = first + i
        name, cost = (data.get("other", []) + [(None, None)] * OTHER_ROWS)[i]
        sheet.label(row, None)
        sheet.entry(f"B{row}", name, text=True)
        sheet.entry(f"E{row}", cost, MONEY)
    sheet.label(J["other_total"], "Other job costs", bold=True)
    sheet.result(f"E{J['other_total']}", f"=SUM(E{first}:E{last})", bold=True)

    # 4. Overheads
    row = J["overhead"]
    sheet.header(row - 1, ["4. Overhead allowance", "Hours", "Per hour", "Cost"])
    sheet.hint(row - 1, "This job's share of the costs of being in business: vehicle, insurance, tools, phone.")
    sheet.label(row, "Overhead for each labour hour on this job")
    sheet.result(f"C{row}", f"=C{J['labour_total']}", HOURS)
    sheet.entry(f"D{row}", data.get("overhead"), MONEY)
    sheet.result(f"E{row}", f"=ROUND(C{row}*D{row},2)")
    sheet.hint(row, "Use the overhead per billable hour from the Hourly rate sheet.")

    # 5. Price
    cost, margin, suggested, yours = J["cost"], J["margin"], J["suggested"], J["yours"]
    price, gst_amount, total = J["price"], J["gst_amount"], J["total"]
    sheet.header(cost - 1, ["5. Price", "", "", "Amount"])
    sheet.label(cost, "Cost of the job (your break-even)", bold=True)
    sheet.result(f"E{cost}", f"=E{J['labour_total']}+E{J['materials_total']}+E{J['other_total']}+E{J['overhead']}",
                 bold=True)
    sheet.hint(cost, "Labour + materials at cost + other job costs + overhead allowance.")
    sheet.label(margin, "Target profit margin on labour, other costs and overheads")
    sheet.entry(f"D{margin}", data.get("margin"), PERCENT)
    percent_rule(sheet, f"D{margin}")
    sheet.hint(margin, "Margin is profit as a share of the price. Materials earn their markup instead. "
                       "Type it with the % sign, for example 15%.", 28)
    sheet.label(suggested, "Suggested price before GST")
    sheet.result(f"E{suggested}",
                 f"=IF(D{margin}>=1,0,ROUND((E{J['labour_total']}+E{J['other_total']}+E{J['overhead']})"
                 f"/(1-D{margin})+E{J['materials_charged']},2))")
    sheet.label(yours, "Your price before GST, if you want to change it")
    sheet.entry(f"E{yours}", data.get("yours"), MONEY)
    sheet.hint(yours, "Leave blank to use the suggested price. Fill in to round it or to match the market.")
    # A zero here means "not filled in", not a price of nothing
    sheet.label(price, "Price before GST", bold=True)
    sheet.result(f"E{price}", f'=IF(OR(E{yours}="",E{yours}=0),E{suggested},E{yours})', bold=True)
    sheet.label(gst_amount, "GST (10%)")
    sheet.result(f"E{gst_amount}", f'=IF(C{J["gst"]}="No",0,ROUND(E{price}*0.1,2))')
    sheet.hint(gst_amount, "Shows $0.00 when Registered for GST is set to No.")
    sheet.label(total, None, bold=True)
    ws[f"B{total}"] = f'=IF(C{J["gst"]}="No","Price to the customer (no GST charged)","Price including GST")'
    sheet.result(f"E{total}", f"=E{price}+E{gst_amount}", bold=True)

    # 6. What you make
    profit, made, on_cost, warning = J["profit"], J["margin_made"], J["markup_made"], J["warning"]
    sheet.header(profit - 1, ["6. What you make at this price", "", "", "Result"])
    sheet.label(profit, "Profit (price before GST less cost of the job)", bold=True)
    sheet.result(f"E{profit}", f"=E{price}-E{cost}", bold=True)
    sheet.hint(profit, "What is left after your own labour cost, materials, other costs and overheads.")
    sheet.label(made, "Profit margin achieved (profit divided by price)", bold=True)
    sheet.result(f"E{made}", f'=IF(E{price}=0,"",E{profit}/E{price})', PERCENT, bold=True)
    sheet.label(on_cost, "The same profit as a markup on cost (profit divided by cost)")
    sheet.result(f"E{on_cost}", f'=IF(E{cost}=0,"",E{profit}/E{cost})', PERCENT)
    sheet.hint(on_cost, "Markup is always the bigger number. See the How to use sheet.")
    ws[f"B{warning}"] = (f'=IF(D{margin}>=1,"The target margin must be less than 100%.",'
                         f'IF(E{profit}<0,"Warning: this price is below your costs.",""))')
    ws[f"B{warning}"].font = Font(name="Arial", size=10, bold=True, color="B00020")
    ws.freeze_panes = "A5"


JOB_EXAMPLE = {
    "job": "Back deck repair, 12 Sample Road (quote Q-0142)",
    "gst": "Yes",
    "labour": [("On site: strip out, frame, lay boards, steps, oil", 12, 76),
               ("Pick up materials, tip run, clean up", 2, 76)],
    "materials": [("Hardwood decking boards (square metres)", 6, 95),
                  ("Treated pine joists", 2, 45),
                  ("Timber for step stringers and treads (lot)", 1, 140),
                  ("Stainless steel screws and fixings (lot)", 1, 60),
                  ("Decking oil (tin)", 1, 40)],
    "markup": 0.20,
    "other": [("Tip fee", 60), ("Sander hire", 80)],
    "overhead": 17,
    "margin": 0.15,
    "yours": 2820,
}


# ---------------------------------------------------------------- Hourly rate

H = {"gst": 4, "income": 7, "super": 8, "pay_total": 9, "overheads": 12, "overheads_total": 22,
     "weeks": 25, "leave": 26, "holidays": 27, "sick": 28, "working_weeks": 29, "week_hours": 30,
     "own_hours": 31, "crew_hours": 32, "all_hours": 33, "labour_rate": 36, "overhead_rate": 37,
     "break_even": 38, "margin": 39, "rate": 40, "gst_amount": 41, "rate_inc": 42, "year": 43}

OVERHEAD_LABELS = [
    "Vehicle: fuel, registration, insurance, servicing",
    "Tools and equipment",
    "Business insurance",
    "Phone and internet",
    "Software and subscriptions",
    "Accountant and bookkeeping",
    "Licences, registrations and memberships",
    "Advertising",
    "Workwear and safety gear",
    "Other",
]


def build_rate_sheet(ws, data=None):
    data = data or {}
    sheet = Sheet(ws, "Hourly rate" + (" (worked example)" if data else ""),
                  "Works out what to charge for an hour of your own time. Yellow cells are for you to fill in. "
                  "Green cells are calculated. Use yearly figures. If you are registered for GST, leave GST out "
                  "of your overheads.")
    sheet.gst_switch(H["gst"])
    ws[f"C{H['gst']}"].value = data.get("gst", "Yes")
    sheet.hint(H["gst"], "Choose No if you are not registered. GST is then left off the rate.")

    income, sup, pay = H["income"], H["super"], H["pay_total"]
    sheet.header(income - 1, ["1. What you want to earn in a year", "", "Rate", "Amount"])
    sheet.label(income, "Income you want from the business, before income tax")
    sheet.entry(f"E{income}", data.get("income"), MONEY)
    sheet.hint(income, "What you would expect as a wage for this work. Profit is added further down.")
    sheet.label(sup, "Super you want to put aside for yourself")
    sheet.entry(f"D{sup}", data.get("super"), PERCENT)
    percent_rule(sheet, f"D{sup}")
    sheet.result(f"E{sup}", f"=ROUND(E{income}*D{sup},2)")
    sheet.hint(sup, "Your choice if you are a sole trader. For comparison, employers must pay super of 12% "
                    "of an employee's earnings (the super guarantee rate since 1 July 2025).", 28)
    sheet.label(pay, "Your pay and super", bold=True)
    sheet.result(f"E{pay}", f"=E{income}+E{sup}", bold=True)

    first = H["overheads"]
    last = first + OVERHEAD_ROWS - 1
    sheet.header(first - 1, ["2. Business overheads in a year", "", "", "Amount"])
    sheet.hint(first - 1, "Costs you pay whether or not you have a job on. Change the labels to suit.")
    amounts = data.get("overheads", [None] * OVERHEAD_ROWS)
    for i in range(OVERHEAD_ROWS):
        row = first + i
        sheet.label(row, None)
        sheet.entry(f"B{row}", OVERHEAD_LABELS[i], text=True)
        sheet.entry(f"E{row}", amounts[i], MONEY)
    sheet.label(H["overheads_total"], "Overheads in a year", bold=True)
    sheet.result(f"E{H['overheads_total']}", f"=SUM(E{first}:E{last})", bold=True)

    weeks, leave, holidays, sick = H["weeks"], H["leave"], H["holidays"], H["sick"]
    working, week_hours, own, crew, everyone = (H["working_weeks"], H["week_hours"], H["own_hours"],
                                                H["crew_hours"], H["all_hours"])
    sheet.header(weeks - 1, ["3. Hours you can charge for in a year", "", "", "Number"])
    sheet.label(weeks, "Weeks in a year")
    sheet.result(f"E{weeks}", 52, HOURS)
    for row, text, key in ((leave, "Less weeks of holiday", "leave"),
                           (holidays, "Less weeks of public holidays", "holidays"),
                           (sick, "Less weeks lost to sickness, weather and quiet spells", "sick")):
        sheet.label(row, text)
        sheet.entry(f"E{row}", data.get(key), HOURS)
    sheet.hint(holidays, "Ten public holidays is two working weeks. The number varies by state.")
    sheet.label(working, "Working weeks", bold=True)
    sheet.result(f"E{working}", f"=E{weeks}-E{leave}-E{holidays}-E{sick}", HOURS, bold=True)
    sheet.label(week_hours, "Billable hours in a working week")
    sheet.entry(f"E{week_hours}", data.get("week_hours"), HOURS)
    sheet.hint(week_hours, "Hours you can charge to a job. Leave out quoting, travel between jobs, "
                           "paperwork, call-backs and pick-ups you do not charge for. Be realistic.", 28)
    sheet.label(own, "Your billable hours in a year", bold=True)
    sheet.result(f"E{own}", f"=E{working}*E{week_hours}", HOURS, bold=True)
    sheet.label(crew, "Billable hours worked by your crew in a year, if any")
    sheet.entry(f"E{crew}", data.get("crew_hours"), HOURS)
    sheet.hint(crew, "Leave blank if you work alone. Overheads are spread over everyone's billable hours.")
    sheet.label(everyone, "Billable hours that share the overheads")
    sheet.result(f"E{everyone}", f"=E{own}+E{crew}", HOURS)

    labour, overhead, even, margin = H["labour_rate"], H["overhead_rate"], H["break_even"], H["margin"]
    rate, gst_amount, inc, year = H["rate"], H["gst_amount"], H["rate_inc"], H["year"]
    sheet.header(labour - 1, ["4. Your hourly rate", "", "", "Per hour"])
    sheet.label(labour, "Your labour cost for each billable hour")
    sheet.result(f"E{labour}", f'=IF(E{own}<=0,"",E{pay}/E{own})')
    sheet.hint(labour, "Pay and super divided by your billable hours. Use this as your cost per hour "
                       "on the Job price sheet.", 28)
    sheet.label(overhead, "Overhead for each billable hour")
    sheet.result(f"E{overhead}", f'=IF(E{own}<=0,"",E{H["overheads_total"]}/E{everyone})')
    sheet.hint(overhead, "Use this as the overhead per hour on the Job price sheet.")
    sheet.label(even, "Break-even rate", bold=True)
    sheet.result(f"E{even}", f'=IF(E{own}<=0,"",E{labour}+E{overhead})', bold=True)
    sheet.hint(even, "Charge less than this and the business loses money on your time.")
    sheet.label(margin, "Target profit margin")
    sheet.entry(f"D{margin}", data.get("margin"), PERCENT)
    percent_rule(sheet, f"D{margin}")
    sheet.hint(margin, "Profit as a share of the rate. It pays for growth, bad debts and slow months. "
                       "Type it with the % sign, for example 15%.", 28)
    sheet.label(rate, "Charge-out rate before GST", bold=True)
    sheet.result(f"E{rate}", f'=IF(OR(E{own}<=0,D{margin}>=1),"",E{even}/(1-D{margin}))', bold=True)
    sheet.label(gst_amount, "GST (10%)")
    sheet.result(f"E{gst_amount}", f'=IF(E{rate}="","",IF(C{H["gst"]}="No",0,E{rate}*0.1))')
    sheet.label(inc, None, bold=True)
    ws[f"B{inc}"] = f'=IF(C{H["gst"]}="No","Charge-out rate (no GST charged)","Charge-out rate including GST")'
    sheet.result(f"E{inc}", f'=IF(E{rate}="","",E{rate}+E{gst_amount})', bold=True)
    sheet.label(year, "A full year of your billable hours at this rate, before GST")
    sheet.result(f"E{year}", f'=IF(E{rate}="","",E{rate}*E{own})')
    sheet.hint(year, "Labour only. Add the materials you charge for. If the total is heading for $75,000 "
                     "or more, read the GST chapter of the guide.", 28)
    ws.freeze_panes = "A5"


RATE_EXAMPLE = {
    "gst": "Yes",
    "income": 90000,
    "super": 0.12,
    "overheads": [8400, 2400, 3000, 1200, 900, 1800, 800, 1500, 600, 1400],
    "leave": 4, "holidays": 2, "sick": 2,
    "week_hours": 30,
    "crew_hours": None,
    "margin": 0.15,
}


# ---------------------------------------------------------------- How to use

MARKUPS = [0.10, 0.15, 0.20, 0.25, 0.30, 0.40, 0.50, 1.00]

HOW_TO = [
    ("Job pricing calculator: how to use it", "title"),
    ("Yellow cells are for you to fill in. Green cells are calculated: do not type over them. "
     "Type percentages with the % sign, for example 20%. "
     "The two example sheets show a finished calculation and can be deleted.", ""),
    ("", ""),
    ("Step 1. Work out your hourly figures once (Hourly rate sheet)", "head"),
    ("Enter the income you want, the super you want to put aside, your yearly overheads and the hours you can "
     "really charge for. The sheet gives you three numbers: your labour cost per billable hour, your overhead "
     "per billable hour, and a charge-out rate with your profit margin added.", ""),
    ("Redo this sheet when your costs change, and at least once a year.", ""),
    ("", ""),
    ("Step 2. Price each job (Job price sheet)", "head"),
    ("1. Labour: hours for each person and what an hour of that person costs the business. For yourself, use "
     "the labour cost per billable hour from Step 1. For an employee, use their hourly pay plus super and "
     "other costs of employing them.", ""),
    ("2. Materials: what you pay for them, then your markup percentage.", ""),
    ("3. Other job costs: subcontractors, hire, tip fees, permits.", ""),
    ("4. Overhead allowance: the overhead per billable hour from Step 1.", ""),
    ("5. Price: enter your target profit margin. The sheet suggests a price. Type your own price underneath "
     "if you want to round it or match the market.", ""),
    ("6. What you make: the profit and margin at the price you chose. If the margin is lower than you wanted, "
     "you can see it before you send the quote.", ""),
    ("Keep a copy of the workbook for each job: use File, Save As, and put the job name in the file name.", ""),
    ("", ""),
    ("GST", "head"),
    ("If you are registered for GST, enter costs without GST (you claim it back) and leave the switch on Yes. "
     "The sheet adds 10% GST to the price.", ""),
    ("If you are not registered, enter costs including the GST you paid (you cannot claim it back) and set the "
     "switch to No. No GST is added to the price.", ""),
    ("", ""),
    ("Markup and margin are different things", "head"),
    ("Markup is profit as a percentage of your cost. Margin is the same profit as a percentage of the price.", ""),
    ("Example: materials cost you $100 and you charge $120. The profit is $20. The markup is 20% ($20 of the "
     "$100 cost). The margin is 16.7% ($20 of the $120 price).", ""),
    ("To earn a margin, divide the cost by (1 minus the margin). For a 20% margin on a $100 cost, charge "
     "$100 / 0.80 = $125. Adding 20% to the cost gives only $120.", ""),
    ("The table below converts one to the other. Change the yellow figures to try your own.", ""),
]


def build_how_to(ws):
    ws.column_dimensions["A"].width = 2
    ws.column_dimensions["B"].width = 40
    ws.column_dimensions["C"].width = 40
    ws.column_dimensions["D"].width = 40
    ws.sheet_view.showGridLines = False
    row = 1
    for text, kind in HOW_TO:
        cell = ws[f"B{row}"]
        cell.value = text
        if kind == "title":
            cell.font = Font(name="Arial", bold=True, size=15, color=INK_HEX)
        elif kind == "head":
            cell.font = Font(name="Arial", bold=True, size=11, color=INK_HEX)
        else:
            cell.font = BASE
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            ws.merge_cells(f"B{row}:D{row}")
            ws.row_dimensions[row].height = 15 * max(1, -(-len(text) // 128)) if text else 8
        row += 1
    head = row
    for col, text in zip("BCD", ("Markup on cost", "Is the same as a margin of", "Price for a $100.00 cost")):
        cell = ws[f"{col}{head}"]
        cell.value = text
        cell.font, cell.fill, cell.border = WHITE_BOLD, NAVY, BOX
        cell.alignment = Alignment(horizontal="center")
    first = head + 1
    for i, markup in enumerate(MARKUPS):
        r = first + i
        ws[f"B{r}"] = markup
        ws[f"B{r}"].fill, ws[f"B{r}"].number_format = ENTRY, PERCENT
        ws[f"C{r}"] = f'=IF(B{r}="","",B{r}/(1+B{r}))'
        ws[f"C{r}"].fill, ws[f"C{r}"].number_format = RESULT, PERCENT
        ws[f"D{r}"] = f'=IF(B{r}="","",100*(1+B{r}))'
        ws[f"D{r}"].fill, ws[f"D{r}"].number_format = RESULT, MONEY
        for col in "BCD":
            ws[f"{col}{r}"].border, ws[f"{col}{r}"].font = BOX, BASE
            ws[f"{col}{r}"].alignment = Alignment(horizontal="center")
    note = first + len(MARKUPS) + 1
    ws[f"B{note}"] = ("This calculator is a working tool and general information only. It is not tax or "
                      "financial advice. Check your own figures, and ask an accountant about your situation.")
    ws[f"B{note}"].font = HINT
    ws[f"B{note}"].alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells(f"B{note}:D{note}")
    ws.row_dimensions[note].height = 28
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = 9
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    return first


SHEETS = ["How to use", "Job price", "Job price example", "Hourly rate", "Hourly rate example"]


def build_calculator(path):
    wb = Workbook()
    how = wb.active
    how.title = SHEETS[0]
    build_how_to(how)
    build_job_sheet(wb.create_sheet(SHEETS[1]))
    build_job_sheet(wb.create_sheet(SHEETS[2]), JOB_EXAMPLE)
    build_rate_sheet(wb.create_sheet(SHEETS[3]))
    build_rate_sheet(wb.create_sheet(SHEETS[4]), RATE_EXAMPLE)
    wb.save(path)


# ---------------------------------------------------------------- Hand-worked answers

# Worked by hand from the example inputs above (see the guide, Chapter 3). build.py compares
# these with what LibreOffice calculates. They are typed in, not computed, on purpose.
EXPECTED_JOB = {
    "E7": 912.00,        # 12 h x $76
    "E8": 152.00,        # 2 h x $76
    "C11": 14,           # hours
    "E11": 1064.00,      # labour cost
    "E14": 570.00, "E15": 90.00, "E16": 140.00, "E17": 60.00, "E18": 40.00,
    "E22": 900.00,       # materials cost
    "E23": 180.00,       # 20% markup
    "E24": 1080.00,      # materials charged
    "E31": 140.00,       # other costs
    "C34": 14,
    "E34": 238.00,       # 14 h x $17
    "E37": 2342.00,      # 1,064 + 900 + 140 + 238
    "E39": 2776.47,      # (1,064 + 140 + 238) / 0.85 + 1,080 = 1,696.47 + 1,080
    "E41": 2820.00,      # the price chosen
    "E42": 282.00,
    "E43": 3102.00,
    "E46": 478.00,       # 2,820 - 2,342
    "E47": 0.169504,     # 478 / 2,820
    "E48": 0.204099,     # 478 / 2,342
}
EXPECTED_RATE = {
    "E8": 10800.00,      # 12% of 90,000
    "E9": 100800.00,
    "E22": 22000.00,     # overheads
    "E25": 52,
    "E29": 44,           # 52 - 4 - 2 - 2
    "E31": 1320,         # 44 x 30
    "E33": 1320,
    "E36": 76.3636,      # 100,800 / 1,320
    "E37": 16.6667,      # 22,000 / 1,320
    "E38": 93.0303,
    "E40": 109.4474,     # 93.0303 / 0.85
    "E41": 10.9447,
    "E42": 120.3922,
    "E43": 144470.59,    # 109.4474 x 1,320
}
EXPECTED_MARGINS = [0.090909, 0.130435, 0.166667, 0.20, 0.230769, 0.285714, 0.333333, 0.50]
