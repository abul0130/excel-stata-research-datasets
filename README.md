# Excel and Stata Research Datasets

Cleaned, validated and prepared research datasets for econometric analysis, with a reproducible Excel-to-Stata workflow, by **Abul Hosen** (Bachelor of Finance (Islamic Finance), Albukhary International University, Kedah, Malaysia).

## Workbook preview

![Excel workbook preview](images/workbook_preview.png)

The workbook opens on a **Dashboard** sheet (KPI cards, GDP growth vs inflation line chart, unemployment bar chart - all live formulas), followed by **Data**, **Validation** (PASS/FAIL checks) and **Dictionary** sheets.

![GDP growth vs inflation](images/chart_gdp_inflation.png)

![Unemployment](images/chart_unemployment.png)

## What this project shows
- The full data-preparation pipeline used in applied finance research: raw source values, cleaning rules, validation checks, data dictionary, Stata do-file, descriptive statistics.
- A worked example panel: Malaysia macroeconomic indicators, 2015-2024 (GDP growth, inflation, unemployment), sourced from the World Bank.
- The same structure scales to the large multi-country, multi-year panels used in Islamic banking and fintech research: one row per unit-year, documented variables, blanks left blank.

## Repository contents
| Path | Contents |
|---|---|
| `data/malaysia_macro_panel_2015_2024.csv` | Cleaned analysis-ready panel (10 rows, 6 variables) |
| `data/data_dictionary.csv` | Variable labels, units, source codes, missing-value policy |
| `stata/01_import_clean_validate.do` | Imports CSV, labels variables, validates, saves .dta |
| `stata/02_descriptive_statistics.do` | Summary statistics, correlations, missing-value audit |
| `data/malaysia_macro_panel_2015_2024.xlsx` | Excel workbook: Dashboard, Data, Validation, Dictionary |
| `images/workbook_preview.png` | Workbook preview image shown above |
| `excel/build_validation_workbook.py` | Builds the Excel workbook (live formulas, charts) |
| `excel/build_preview_images.py` | Builds the preview and chart images from the CSV |
| `docs/cleaning_and_validation_rules.md` | Every cleaning and validation rule, with rationale |
| `docs/reproducibility_checklist.md` | Step-by-step rerun instructions |

## Cleaning rules (summary)
1. One row per country-year; duplicates are an error, never silently dropped.
2. Variable names: lowercase, no spaces, Stata-legal (32 characters or fewer).
3. Values reproduced as published; rounding only for display, never in stored data.
4. **Missing values stay blank.** No imputation, no interpolation, no zero-filling, no carrying values across years.
5. Every variable carries its source and source code in the data dictionary.
6. Validation must pass before analysis: row count, year range, duplicate keys, plausible ranges, missing counts reported.

## How to reproduce
Excel: `python excel/build_validation_workbook.py` creates the workbook with Dashboard, Data, Validation and Dictionary sheets; every KPI and check cell is a live formula. `python excel/build_preview_images.py` rebuilds the preview images.
Stata: run `stata/01_import_clean_validate.do`, then `stata/02_descriptive_statistics.do`. The do-files use relative paths and log every command.

## Data sources
World Bank, World Development Indicators (CC BY 4.0), accessed 24 December 2026:
`NY.GDP.MKTP.KD.ZG`, `FP.CPI.TOTL.ZG`, `SL.UEM.TOTL.ZS`. Values as published, two decimals.

## Limitations
- The example panel is deliberately small and complete so every check can be verified by eye; the workflow, not the sample size, is the deliverable.
- Unemployment is a modeled ILO estimate. Source revisions after access date will change values; the access date is recorded for that reason.

## Author
Abul Hosen — finance student and research intern. GitHub: https://github.com/abul0130
