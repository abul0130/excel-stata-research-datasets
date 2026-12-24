"""Build the Excel validation workbook.
Usage: python excel/build_validation_workbook.py
Requires: openpyxl.
Output: data/malaysia_macro_panel_2015_2024.xlsx
Sheets: Dashboard, Data, Validation, Dictionary.
All KPIs and checks are live formulas linked to the Data sheet.
"""
import csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule, ColorScaleRule
from openpyxl.chart import LineChart, BarChart, Reference
from openpyxl.utils import get_column_letter

GREEN, DARK, LIGHT, GREY = "059669", "064E3B", "ECFDF5", "F3F4F6"
thin = Border(*[Side(style="thin", color="D1D5DB")] * 4)
title_font = Font(bold=True, size=16, color=DARK)
head_font = Font(bold=True, color="FFFFFF")
head_fill = PatternFill("solid", fgColor=GREEN)

rows = list(csv.DictReader(open("data/malaysia_macro_panel_2015_2024.csv")))
n = len(rows) + 1  # last data row
wb = Workbook()

# ---------- Data ----------
ws = wb.active
ws.title = "Data"
headers = list(rows[0].keys())
ws.append(headers)
for c in ws[1]:
    c.font, c.fill = head_font, head_fill
    c.alignment = Alignment(horizontal="center")
for r in rows:
    ws.append([r["country"], r["country_code"], int(r["year"]),
               float(r["gdp_growth"]), float(r["inflation"]),
               float(r["unemployment"])])
for row in ws.iter_rows(min_row=2, max_row=n, max_col=6):
    for c in row:
        c.border = thin
        c.alignment = Alignment(horizontal="center")
    for c in row[3:]:
        c.number_format = '0.00"%"'
widths = [14, 14, 10, 14, 12, 15]
for i, w in enumerate(widths, 1):
    ws.column_dimensions[get_column_letter(i)].width = w
ws.freeze_panes = "A2"
ws.auto_filter.ref = f"A1:F{n}"
ws.conditional_formatting.add(f"D2:D{n}", CellIsRule(
    operator="lessThan", formula=["0"],
    font=Font(color="B91C1C", bold=True),
    fill=PatternFill("solid", fgColor="FEE2E2")))
ws.conditional_formatting.add(f"E2:F{n}", ColorScaleRule(
    start_type="min", start_color="ECFDF5",
    end_type="max", end_color="6EE7B7"))
ws.sheet_properties.pageSetUpPr.fitToPage = True
ws.page_setup.orientation = "landscape"
ws.page_setup.fitToWidth = 1

# ---------- Dashboard ----------
db = wb.create_sheet("Dashboard", 0)
db.sheet_properties.pageSetUpPr.fitToPage = True
db.page_setup.orientation = "landscape"
db.page_setup.fitToWidth = 1
db.page_setup.fitToHeight = 1
for col, w in zip("ABCDEFGH", [18, 18, 18, 18, 18, 18, 18, 18]):
    db.column_dimensions[col].width = w
db.merge_cells("A1:H1")
db["A1"] = "Malaysia Macroeconomic Panel 2015-2024"
db["A1"].font = title_font
db.merge_cells("A2:H2")
db["A2"] = ("Excel dashboard | GDP growth, inflation, unemployment | "
            "World Bank WDI, accessed 24 December 2026")
db["A2"].font = Font(italic=True, color="6B7280")

kpis = [("2024 GDP growth", f"=Data!D{n}"),
        ("2024 inflation", f"=Data!E{n}"),
        ("2024 unemployment", f"=Data!F{n}"),
        ("Mean GDP growth", f"=AVERAGE(Data!D2:D{n})")]
for i, (label, formula) in enumerate(kpis):
    col = get_column_letter(1 + i * 2)
    nxt = get_column_letter(2 + i * 2)
    db.merge_cells(f"{col}4:{nxt}4")
    db.merge_cells(f"{col}5:{nxt}5")
    lab, val = db[f"{col}4"], db[f"{col}5"]
    lab.value, val.value = label, formula
    lab.font = Font(bold=True, size=10, color="FFFFFF")
    lab.fill = head_fill
    lab.alignment = Alignment(horizontal="center")
    val.font = Font(bold=True, size=18, color=DARK)
    val.fill = PatternFill("solid", fgColor=LIGHT)
    val.alignment = Alignment(horizontal="center")
    val.number_format = '0.00"%"'
db.row_dimensions[5].height = 30

db.merge_cells("A7:H7")
db["A7"] = ("Reading the dashboard: GDP collapsed in 2020 (-5.46%) and "
            "rebounded in 2022 (9.03%); inflation peaked in 2017 and 2022; "
            "unemployment peaked in 2021 (4.64%). All values are live "
            "formulas from the Data sheet - change the data and the "
            "dashboard updates.")
db["A7"].alignment = Alignment(wrap_text=True, vertical="top")
db.row_dimensions[7].height = 42

line = LineChart()
line.title = "GDP growth vs inflation (%)"
line.y_axis.title = "%"
line.x_axis.title = "Year"
line.height, line.width = 7.5, 14
line.add_data(Reference(ws, min_col=4, min_row=1, max_row=n), titles_from_data=True)
line.add_data(Reference(ws, min_col=5, min_row=1, max_row=n), titles_from_data=True)
line.set_categories(Reference(ws, min_col=3, min_row=2, max_row=n))
for s, colour in zip(line.series, [GREEN, "F59E0B"]):
    s.graphicalProperties.line.solidFill = colour
    s.graphicalProperties.line.width = 32000
    s.smooth = True
    s.marker.symbol = "circle"
db.add_chart(line, "A9")

bar = BarChart()
bar.title = "Unemployment (%)"
bar.y_axis.title = "%"
bar.height, bar.width = 7.5, 14
bar.add_data(Reference(ws, min_col=6, min_row=1, max_row=n), titles_from_data=True)
bar.set_categories(Reference(ws, min_col=3, min_row=2, max_row=n))
bar.series[0].graphicalProperties.solidFill = "2563EB"
bar.legend = None
db.add_chart(bar, "E9")

db.merge_cells("A25:H25")
db["A25"] = ("Source: World Bank World Development Indicators "
             "(NY.GDP.MKTP.KD.ZG, FP.CPI.TOTL.ZG, SL.UEM.TOTL.ZS), "
             "CC BY 4.0. Missing values stay blank; no imputation.")
db["A25"].font = Font(size=9, color="6B7280")

# ---------- Validation ----------
chk = wb.create_sheet("Validation")
chk.append(["Check", "Formula result", "Expected", "Pass?"])
for c in chk[1]:
    c.font, c.fill = head_font, head_fill
checks = [
    ("Row count", f"=COUNTA(Data!A2:A{n})", 10),
    ("First year", f"=MIN(Data!C2:C{n})", 2015),
    ("Last year", f"=MAX(Data!C2:C{n})", 2024),
    ("Duplicate years", f"={len(rows)}-SUMPRODUCT(1/COUNTIF(Data!C2:C{n},Data!C2:C{n}))", 0),
    ("Missing GDP growth", f"=COUNTBLANK(Data!D2:D{n})", 0),
    ("Missing inflation", f"=COUNTBLANK(Data!E2:E{n})", 0),
    ("Missing unemployment", f"=COUNTBLANK(Data!F2:F{n})", 0),
    ("Mean GDP growth %", f"=ROUND(AVERAGE(Data!D2:D{n}),2)", None),
    ("Mean inflation %", f"=ROUND(AVERAGE(Data!E2:E{n}),2)", None),
    ("Mean unemployment %", f"=ROUND(AVERAGE(Data!F2:F{n}),2)", None),
    ("Min GDP growth %", f"=MIN(Data!D2:D{n})", None),
    ("Max GDP growth %", f"=MAX(Data!D2:D{n})", None),
]
for name, formula, expected in checks:
    r = chk.max_row + 1
    chk.append([name, formula, expected,
                f'=IF(C{r}="","info",IF(B{r}=C{r},"PASS","FAIL"))'])
for row in chk.iter_rows(min_row=2, max_row=chk.max_row, max_col=4):
    for c in row:
        c.border = thin
for col, w in zip("ABCD", [26, 16, 12, 10]):
    chk.column_dimensions[col].width = w
chk.conditional_formatting.add(f"D2:D{chk.max_row}", CellIsRule(
    operator="equal", formula=['"PASS"'],
    font=Font(color="065F46", bold=True),
    fill=PatternFill("solid", fgColor="D1FAE5")))
chk.conditional_formatting.add(f"D2:D{chk.max_row}", CellIsRule(
    operator="equal", formula=['"FAIL"'],
    font=Font(color="B91C1C", bold=True),
    fill=PatternFill("solid", fgColor="FEE2E2")))
chk.freeze_panes = "A2"

# ---------- Dictionary ----------
dic = wb.create_sheet("Dictionary")
for row in csv.reader(open("data/data_dictionary.csv")):
    dic.append(row)
for c in dic[1]:
    c.font, c.fill = head_font, head_fill
for row in dic.iter_rows(min_row=2, max_row=dic.max_row, max_col=dic.max_column):
    for c in row:
        c.border = thin
        c.alignment = Alignment(wrap_text=True, vertical="top")
for i in range(1, dic.max_column + 1):
    dic.column_dimensions[get_column_letter(i)].width = 24
dic.freeze_panes = "A2"

wb.active = wb["Dashboard"]
wb.save("data/malaysia_macro_panel_2015_2024.xlsx")
print("Workbook written: Dashboard, Data, Validation, Dictionary.")
