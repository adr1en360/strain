# 10Alytics Health: EDA and Time-Series Report

Team Syntax Terrors. Ran Sun 29 Nov 2026.
Script: `~/workspace/10alytics-health/analysis/health_analysis.py` (reproducible, every number below comes from it).
Outputs: `~/workspace/10alytics-health/analysis/outputs/` (results.json, region_scores_2024.csv, country_scores_2024.csv, global_quarterly_series.csv, uk_waits_forecast.csv).

**All figures are simulated data** (per DATA_DICTIONARY.md). Findings are about the dataset, which is what the brief asks for. They must not be cited as real-world evidence.
Method: means are simple averages across regions and quarters as stored, not population-weighted.

## 1. EDA (programmatic-eda + data-quality-audit processes)

- Grain confirmed: fact table is one row per region per quarter. 212 regions x 28 quarters = 5,936 rows. Exact match.
- Nulls: 0 in the fact table (all 17 columns), 0 in workforce (1,484 rows). All columns pass the 5% WARN threshold.
- Duplicates: perf_id unique. No duplicate (system_id, date_id) pairs.
- Referential integrity: every fact system_id exists in health_system. The country on every fact row matches the country of its region (the dictionary's inactive-relationship warning is safe to follow).
- Regions per country: 17 countries have 8 regions, 13 have 4, 2 have 12 (UK, US). Matches the dictionary.
- Range checks: 0 violations. All percentage columns sit inside 0-100, waits and spending are never negative.
- Outliers (IQR): flagged values are structural, not errors. They come from pooling very different countries: cancer incidence 15.6% flagged (income-group gap, see caveat), beds_per_1000 14.5%, length of stay 7.6%. No outliers were removed.
- Correlations above 0.8: beds_per_1000 with avg_length_of_stay_days (0.88) and cardiovascular prevalence with cancer incidence (0.87). Both are country-level structure, not data errors. ID columns correlate with each other by construction and are excluded from interpretation.

## 2. Time series (time-series-analysis process)

Global quarterly series, 2018 Q1 to 2024 Q4 (28 points):

| Metric | ADF p-value | Seasonal strength | First year mean | Last year mean |
|---|---|---|---|---|
| Elective waits (weeks) | 0.046 | 0.04 (none) | 9.0 | 11.7 |
| ED 4-hour performance (%) | <0.001 | 0.33 (weak) | 81.2 | 71.5 |
| ICU occupancy (%) | 0.006 | 0.03 (none) | 71.9 | 71.8 |

- No meaningful seasonality in any series. The pandemic phases, not the calendar, drive the movement.
- Anomaly detection (3 SD from rolling median): one anomaly, ICU occupancy in 2020 Q2, the first acute pandemic quarter. No anomalies in waits or ED.
- ICU recovered fully by the last year (71.8 vs 71.9 at the start). ED did not (71.5 vs 81.2). Waits ended higher than they started (11.7 vs 9.0).

## 3. Forecast: UK elective waits

ARIMA(1,1,1) on the UK quarterly series. Holdout validation (last 6 quarters): MAPE 3.1%.
Forecast: waits stay flat at about 14.4 to 14.8 weeks through 2025-2026. 2026 Q4 point estimate 14.4 weeks, 95% interval 8.3 to 20.6 weeks.
Reading: on current trend there is no return to the 2019 level of 7.8 weeks. The interval is wide, so the honest claim is "no recovery in the forecast", not a precise 2026 number.

## 4. Verification of the first pass (28 Nov)

Every first-pass headline was recomputed from the raw CSVs and matched exactly:
UK waits 7.8 (2019), 13.8 (2021), 15.5 (2024). EU waits 19.2 (2021), 11.5 (2024). UK spend $4,437 (2019), $5,307 (2024). Germany, Sweden, Norway, Finland waits change 2019 to 2024: +0.1 weeks each. Denmark +0.3. ED by phase: pre 81.1%, acute 77.4%, recovery 65.1%, post 70.3%. ICU acute 81.8% vs pre 72.3%. Burnout peak 2022 at 72.3. Vacancy-burnout correlation 0.58. Spend-waits correlation across countries in 2024: -0.58.
