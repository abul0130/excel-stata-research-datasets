
# Cleaning and Validation Rules

## Structure
- One row per unit-year (here country-year). The key is `country_code + year`; duplicate keys stop the pipeline.
- Tidy format: each variable one column, each observation one row, each value one cell.
- File names carry coverage: `malaysia_macro_panel_2015_2024.csv`.

## Naming
- Lowercase snake_case, Stata-legal, 32 characters or fewer, no spaces or symbols.
- Names describe content, not source table position (`gdp_growth`, not `col_4`).

## Values
- Reproduced as published. Stored values are never rounded; rounding is display-only.
- Units in the dictionary and the variable label, never mixed within a column.
- Percentages stored as percent (5.11 means 5.11%), stated in every label.

## Missing values
- **Blanks stay blank.** No imputation, interpolation, zero-filling or last-value-carried-forward.
- Missing counts are reported in Excel (COUNTBLANK checks) and Stata (`misstable summarize`) before any analysis.
- A blank means "not published / not disclosed", and the dictionary says so per variable.

## Validation gates (all must pass)
1. Row count equals expected unit-years.
2. Year range matches stated coverage.
3. No duplicate keys.
4. Values inside plausible economic ranges; failures are investigated, never winsorised away silently.
5. Missing-value audit printed and read before estimation.

## Provenance
- Every variable: source institution, series code, access date, licence.
- Raw downloads kept unchanged; cleaning happens in code (Excel formulas / Stata do-file), never by hand-editing values.
