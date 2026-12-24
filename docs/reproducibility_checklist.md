
# Reproducibility Checklist

1. Clone the repository; work from the repository root so relative paths resolve.
2. Excel: run `python excel/build_validation_workbook.py`; open the workbook and confirm every Checks row reads PASS.
3. Stata: run `stata/01_import_clean_validate.do`; confirm the log shows no assertion failures and read the missing-value audit.
4. Run `stata/02_descriptive_statistics.do`; compare summary statistics with the Excel Checks means.
5. To extend: add rows to the CSV (new years or countries), update the expected row count and year range in both the do-file and the Checks sheet, rerun. Leave unpublished values blank.
6. Record the new access date in the README whenever source data is refreshed; World Bank series are revised.
