
"""Build the Excel validation workbook.
Usage: python excel/build_validation_workbook.py
Requires: openpyxl.
Output: data/malaysia_macro_panel_2015_2024.xlsx
Sheets: Data, Dictionary, Checks (all checks are live formulas).
"""
import csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

rows = list(csv.DictReader(open("data/malaysia_macro_panel_2015_2024.csv")))
wb = Workbook()
ws = wb.active
ws.title = "Data"
headers = list(rows[0].keys())
ws.append(headers)
for c in ws[1]:
    c.font = Font(bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor="059669")
for r in rows:
    ws.append([r["country"], r["country_code"], int(r["year"]),
               float(r["gdp_growth"]), float(r["inflation"]),
               float(r["unemployment"])])
ws.freeze_panes = "A2"
ws.auto_filter.ref = f"A1:F{len(rows) + 1}"

dic = wb.create_sheet("Dictionary")
for row in csv.reader(open("data/data_dictionary.csv")):
    dic.append(row)

chk = wb.create_sheet("Checks")
n = len(rows) + 1
chk.append(["Check", "Formula result", "Expected", "Pass?"])
checks = [
    ("Row count", f"=COUNTA(Data!A2:A{n})", 10),
    ("First year", f"=MIN(Data!C2:C{n})", 2015),
    ("Last year", f"=MAX(Data!C2:C{n})", 2024),
    ("Missing GDP growth", f"=COUNTBLANK(Data!D2:D{n})", 0),
    ("Missing inflation", f"=COUNTBLANK(Data!E2:E{n})", 0),
    ("Missing unemployment", f"=COUNTBLANK(Data!F2:F{n})", 0),
    ("Mean GDP growth %", f"=ROUND(AVERAGE(Data!D2:D{n}),2)", None),
    ("Mean inflation %", f"=ROUND(AVERAGE(Data!E2:E{n}),2)", None),
    ("Mean unemployment %", f"=ROUND(AVERAGE(Data!F2:F{n}),2)", None),
]
for name, formula, expected in checks:
    chk.append([name, formula, expected,
                f'=IF(C{chk.max_row + 1}="","info",IF(B{chk.max_row + 1}=C{chk.max_row + 1},"PASS","FAIL"))'])
wb.save("data/malaysia_macro_panel_2015_2024.xlsx")
print("Workbook written with live validation checks.")
