# Malaria studies in Africa
Damilare Keshinro · Clinical research analytics · Python, SQLite and JavaScript

**How many distinct malaria-related studies listed an African research location, and how much would summing country counts overstate that number?**

Open index.html offline. Select a year range and study type, then select a country or region to see the underlying records. Download CSV exports only the current table. Registry links require internet access.

## Findings

Of 627 matches with start dates in 2015–2024, 351 (56.0%) listed an African location. These comprised 272 interventional and 79 observational studies across 34 African countries. Burkina Faso led with 52 studies, followed by Kenya with 50 and Mali with 44.

The country totals add to 466. Using that figure as a study count would overstate the total by 115 (32.8%). Only 48 studies account for the entire difference. For example, [NCT05842954](https://clinicaltrials.gov/study/NCT05842954) contributed 12 African country entries and one distinct study.

The distinction changes the year comparison. In 2021, 51 studies generated 63 African country entries. In 2024, just 34 generated 61. A report showing only country entries would obscure the difference in study volume.

**Reporting recommendation** — use unique registry IDs for annual study volume and study–country pairs for geographic reach. Keep both measures visible. Twenty-five studies listed sites both within and outside Africa, so regional totals also overlap.

## Method and limitations

The [ClinicalTrials.gov API](https://clinicaltrials.gov/data-api/api) snapshot from 21 December 2026 uses the condition search malaria and the study start date range 2015-01-01 through 2024-12-31. Start year may differ from registration year. Search matches can include multiple conditions. This independent analysis uses selected public fields. No employer records were used. See [data terms](https://clinicaltrials.gov/about-site/terms-conditions).

The SQL removes repeated locations within each study and country, then joins to the full study list to retain 42 records without country information. Restricting the denominator to the 585 records with country information would raise the African share to 60.0%. The dashboard uses all 627. Country grouping is explicit in build.py.

A listed site does not establish where participants lived or how many enrolled. Assessing representation would require enrollment by location and a relevant population or disease burden comparison. The registry can change over time.

## Reproduction

Run `python build.py` in this directory with Python 3.11+ and the standard library. It rebuilds the offline dashboard and six CSV tables from snapshot.json using analysis.sql. Independent Python sets check the SQL summary and country totals. For a live refresh run `python fetch.py` in a separate copy first, then rebuild and review the country mapping and findings. This narrative describes the original snapshot.
