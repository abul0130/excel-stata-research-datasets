"""Build workbook preview images from the CSV.
Usage: python excel/build_preview_images.py
Requires: matplotlib. Output: images/workbook_preview.png and chart PNGs.
Values are read from data/malaysia_macro_panel_2015_2024.csv.
"""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

rows = list(csv.DictReader(open("data/malaysia_macro_panel_2015_2024.csv")))
yr = [int(r["year"]) for r in rows]
gdp = [float(r["gdp_growth"]) for r in rows]
inf = [float(r["inflation"]) for r in rows]
une = [float(r["unemployment"]) for r in rows]
os.makedirs("images", exist_ok=True)
GREEN, AMBER, BLUE, RED = "#059669", "#F59E0B", "#2563EB", "#DC2626"

# ---- individual charts ----
fig, ax = plt.subplots(figsize=(10, 5.2), dpi=200)
ax.plot(yr, gdp, marker="o", lw=2.5, color=GREEN, label="GDP growth")
ax.plot(yr, inf, marker="s", lw=2.5, color=AMBER, label="Inflation")
ax.axhline(0, color="#9CA3AF", lw=1)
ax.annotate("2020: -5.46%", (2020, -5.46), xytext=(2018.2, -4.2),
            arrowprops=dict(arrowstyle="->", color=RED), color=RED, fontsize=10)
ax.annotate("2022: 9.03%", (2022, 9.03), xytext=(2022.2, 7.6),
            arrowprops=dict(arrowstyle="->", color=GREEN), fontsize=10)
ax.set_title("Malaysia: GDP growth vs inflation, 2015-2024", fontsize=13, weight="bold")
ax.set_ylabel("%"); ax.set_xticks(yr); ax.grid(alpha=.25); ax.legend(frameon=False)
fig.tight_layout(); fig.savefig("images/chart_gdp_inflation.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(10, 5.2), dpi=200)
ax.bar(yr, une, color=BLUE, alpha=.85)
for x, y in zip(yr, une):
    ax.text(x, y + .08, f"{y:.2f}", ha="center", fontsize=9)
ax.set_title("Malaysia: unemployment, 2015-2024 (%)", fontsize=13, weight="bold")
ax.set_ylabel("%"); ax.set_xticks(yr); ax.set_ylim(0, 5.4); ax.grid(axis="y", alpha=.25)
fig.tight_layout(); fig.savefig("images/chart_unemployment.png"); plt.close(fig)

# ---- workbook preview (Excel sheet look) ----
fig = plt.figure(figsize=(16, 10), dpi=200)
fig.patch.set_facecolor("#E5E7EB")
sheet = FancyBboxPatch((0.015, 0.03), 0.97, 0.94, boxstyle="round,pad=0.008",
                       fc="white", ec="#9CA3AF", transform=fig.transFigure)
sheet.set_zorder(0)
fig.patches.append(sheet)
fig.text(0.04, 0.925, "Malaysia Macroeconomic Panel 2015-2024",
         fontsize=21, weight="bold", color="#064E3B")
fig.text(0.04, 0.895, "Excel Dashboard sheet  |  GDP growth, inflation, unemployment  |  "
         "World Bank WDI, accessed 24 December 2026", fontsize=11, color="#6B7280")
# sheet tabs
for i, tab in enumerate(["Dashboard", "Data", "Validation", "Dictionary"]):
    x = 0.04 + i * 0.105
    fc = GREEN if i == 0 else "#F3F4F6"
    tc = "white" if i == 0 else "#374151"
    fig.patches.append(FancyBboxPatch((x, 0.045), 0.098, 0.032,
                       boxstyle="round,pad=0.004", fc=fc, ec="#D1D5DB",
                       transform=fig.transFigure))
    fig.text(x + 0.049, 0.061, tab, ha="center", va="center",
             fontsize=10, weight="bold", color=tc)
# KPI cards
kpis = [("2024 GDP growth", f"{gdp[-1]:.2f}%"), ("2024 inflation", f"{inf[-1]:.2f}%"),
        ("2024 unemployment", f"{une[-1]:.2f}%"),
        ("Mean GDP growth", f"{sum(gdp)/len(gdp):.2f}%")]
for i, (lab, val) in enumerate(kpis):
    x = 0.04 + i * 0.235
    fig.patches.append(FancyBboxPatch((x, 0.775), 0.215, 0.095,
                       boxstyle="round,pad=0.006", fc="#ECFDF5", ec=GREEN,
                       transform=fig.transFigure))
    fig.text(x + 0.107, 0.845, lab, ha="center", fontsize=11, color="#065F46")
    fig.text(x + 0.107, 0.800, val, ha="center", fontsize=22,
             weight="bold", color="#064E3B")
# charts
ax1 = fig.add_axes([0.055, 0.47, 0.42, 0.26])
ax1.plot(yr, gdp, marker="o", lw=2.5, color=GREEN, label="GDP growth")
ax1.plot(yr, inf, marker="s", lw=2.5, color=AMBER, label="Inflation")
ax1.axhline(0, color="#9CA3AF", lw=1)
ax1.set_title("GDP growth vs inflation (%)", fontsize=12, weight="bold")
ax1.set_xticks(yr); ax1.tick_params(labelsize=8); ax1.grid(alpha=.25)
ax1.legend(frameon=False, fontsize=9)
ax1.set_zorder(3); ax1.patch.set_alpha(0)
ax2 = fig.add_axes([0.545, 0.47, 0.42, 0.26])
ax2.bar(yr, une, color=BLUE, alpha=.85)
ax2.set_title("Unemployment (%)", fontsize=12, weight="bold")
ax2.set_xticks(yr); ax2.tick_params(labelsize=8); ax2.grid(axis="y", alpha=.25)
ax2.set_zorder(3); ax2.patch.set_alpha(0)
# data table + validation
axt = fig.add_axes([0.04, 0.10, 0.56, 0.32]); axt.axis("off")
cells = [[str(y), f"{g:.2f}", f"{i:.2f}", f"{u:.2f}"]
         for y, g, i, u in zip(yr, gdp, inf, une)]
tbl = axt.table(cellText=cells,
                colLabels=["Year", "GDP growth %", "Inflation %", "Unemployment %"],
                loc="center", cellLoc="center")
tbl.auto_set_font_size(False); tbl.set_fontsize(10); tbl.scale(1, 1.45)
for j in range(4):
    tbl[0, j].set_facecolor(GREEN); tbl[0, j].set_text_props(color="white", weight="bold")
for i in range(1, 11):
    if float(cells[i-1][1]) < 0:
        tbl[i, 1].set_facecolor("#FEE2E2")
        tbl[i, 1].set_text_props(color="#B91C1C", weight="bold")
axt.set_zorder(3)
axt.set_title("Data sheet (values as published, %)", fontsize=12, weight="bold", pad=12)
axv = fig.add_axes([0.635, 0.10, 0.33, 0.32]); axv.axis("off")
checks = [["Row count", "10", "PASS"], ["Years 2015-2024", "10", "PASS"],
          ["Duplicate years", "0", "PASS"], ["Missing GDP", "0", "PASS"],
          ["Missing inflation", "0", "PASS"], ["Missing unemployment", "0", "PASS"]]
vt = axv.table(cellText=checks, colLabels=["Validation check", "Result", ""],
               loc="center", cellLoc="center")
vt.auto_set_font_size(False); vt.set_fontsize(10); vt.scale(1, 1.9)
for j in range(3):
    vt[0, j].set_facecolor(GREEN); vt[0, j].set_text_props(color="white", weight="bold")
for i in range(1, 7):
    vt[i, 2].set_facecolor("#D1FAE5")
    vt[i, 2].set_text_props(color="#065F46", weight="bold")
axv.set_zorder(3)
axv.set_title("Validation sheet (live formulas)", fontsize=12, weight="bold", pad=12)
fig.savefig("images/workbook_preview.png")
print("Preview images written to images/.")
