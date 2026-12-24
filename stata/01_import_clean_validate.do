
* ============================================================
* 01_import_clean_validate.do
* Import, clean, label and validate the Malaysia macro panel.
* Author: Abul Hosen. Source: World Bank WDI, accessed 24 Dec 2026.
* Run from the repository root.
* ============================================================
clear all
set more off
capture log close
log using "stata/01_import_clean_validate.log", replace text

* --- Import -------------------------------------------------
import delimited "data/malaysia_macro_panel_2015_2024.csv", ///
    varnames(1) encoding(utf8) clear

* --- Clean --------------------------------------------------
* Trim string fields; numeric fields import as numeric.
replace country = strtrim(country)
replace country_code = strtrim(country_code)
destring year gdp_growth inflation unemployment, replace force

* --- Labels -------------------------------------------------
label variable country      "Country name"
label variable country_code "ISO3 country code"
label variable year         "Calendar year"
label variable gdp_growth   "GDP growth (annual %)"
label variable inflation    "Inflation, consumer prices (annual %)"
label variable unemployment "Unemployment (% of labor force, ILO modeled)"

* --- Validation (must all pass) -----------------------------
* 1. Expected row count and year coverage
assert _N == 10
assert year >= 2015 & year <= 2024
* 2. No duplicate country-year keys
duplicates report country_code year
assert r(unique_value) == _N
* 3. Plausible ranges (fail loudly, never winsorise silently)
assert gdp_growth > -20 & gdp_growth < 20 if !missing(gdp_growth)
assert inflation  > -10 & inflation  < 30 if !missing(inflation)
assert unemployment >= 0 & unemployment < 40 if !missing(unemployment)
* 4. Missing-value audit: report, never impute
misstable summarize

* --- Panel declaration and save -----------------------------
encode country_code, gen(country_id)
xtset country_id year
sort country_code year
compress
save "data/malaysia_macro_panel_2015_2024.dta", replace

log close
* End of 01_import_clean_validate.do
