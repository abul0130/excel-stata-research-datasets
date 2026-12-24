
* ============================================================
* 02_descriptive_statistics.do
* Descriptive statistics for the validated panel.
* Run after 01_import_clean_validate.do, from repository root.
* ============================================================
clear all
set more off
capture log close
log using "stata/02_descriptive_statistics.log", replace text

use "data/malaysia_macro_panel_2015_2024.dta", clear

* --- Coverage ------------------------------------------------
tabulate year
count
* --- Summary statistics --------------------------------------
summarize gdp_growth inflation unemployment, detail
* --- Correlations (pairwise, with observation counts) --------
pwcorr gdp_growth inflation unemployment, sig obs
* --- Turning points ------------------------------------------
sort gdp_growth
list year gdp_growth in 1/2
list year gdp_growth in -2/-1
* --- Missing-value audit -------------------------------------
misstable summarize
misstable patterns

log close
* End of 02_descriptive_statistics.do
