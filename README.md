# STRΔIN

Healthcare capacity and supply analytics, built by Team Syntax Terrors (Adrien Oke, Joshua Onyeka, Chidi Mathias) for the 10Alytics Global Hackathon 2026, Health track, under SDG 12.

STRΔIN is a dashboard for a body that compares health systems across countries. It ranks 212 regions in 32 countries on how far they have recovered since the pandemic and what their spending buys, flags the regions under the most strain, and gives each flagged region a first action.

## Why it exists

Health systems left the pandemic with longer waits, tired staff and bigger budgets. The people who direct money, beds and staff still have no single view of which systems recovered and which are spending more for the same results, so resources keep flowing by habit. STRΔIN puts recovery, outcomes and spending on one screen and orders the work.

## What the data says

The figures below come from the provided case study dataset, which is simulated. They describe the dataset, not the real world.

UK elective waits rose from 7.8 weeks in 2019 to 15.5 weeks in 2024, and UK spending rose every year over the same period, from $4,437 to $5,307 per person. Even so, UK spending per person stayed below the EU member mean in every year from 2018 to 2024: $4,781 against $5,537 on average, and $5,307 against $6,126 in 2024. Finland recovered best of the 32 countries on our Recovery Score (88.5 against the UK's 36.4) while spending $5,810 per person, close to the UK figure. Among comparable high-income systems, money did not decide recovery.

Emergency department performance was worst in the recovery phase, at 65.1% of patients seen within four hours, below the acute pandemic phase at 77.4%. ICU occupancy recovered fully over the same period. Staff burnout peaked in 2022 at 72.3, a year after the acute phase.

Elective waits show the same shape. In 2024 the worst quarter of regions averages 16.0 weeks against a median of 11.5, a gap of 4.5 weeks. The worst quarter of regions kept patients in hospital 11.3 days on average in 2024, against a median of 6.5 days. That gap, 4.8 bed-days per stay, is the largest waste figure in the data. Closing half of it would free 2.4 bed-days per stay.

The full findings, method and verification are in docs/analysis-report.md. The board summary is docs/executive-summary.md, and the gains are worked out in docs/impact-assessment.md.

## The scores

Recovery Score (0 to 100) is a percentile rank across the 212 regions, built from how close each region's 2024 waits and ED performance sit to its own 2019 levels. A score of 100 means closest to its own 2019 level among the regions. It is a relative rank, not proof of full recovery. The score measures distance from 2019 in either direction, so a region that improved beyond its 2019 level is scored the same as one that fell equally far short; 15 regions finish 2024 with waits below their 2019 level.

Outcome Score (0 to 100) is a percentile rank of 2024 waits, ED performance, length of stay and readmissions. Efficiency Score divides the Outcome Score by spending relative to the 2024 median of $5,711 per person. Very low spending inflates Efficiency, so the dashboard always shows it next to Outcome.

## The models

Two models sit behind the dashboard. An ARIMA model forecasts UK elective waits to 2026 from the quarterly series. Its holdout error was 3.1%, and the forecast stays flat at about 14 to 15 weeks, which we report as no recovery in the forecast rather than a precise prediction. A K-Means clustering groups the 212 regions into four strain types: Recovered (77 regions; the group's high mean spend is pulled up by the United States), Spending without recovery (67), Strained and starved (52), and Bed-blocked (16, every region in Japan and South Korea, where stays average 16.8 days). The grouping is soft, so a type is a starting label for a conversation, not a verdict.

Each red-flag region also gets a first action from fixed rules applied in a fixed order: basic capacity funding where spending is below $1,000 per person, a length-of-stay programme where stays sit in the worst quarter, ED flow work where the ED gap is the largest, a backlog programme where waits drive the gap, and retention work where vacancies and burnout are both high. The rules run in the analysis notebook, in the same fixed order.

## Run it

The project uses uv. From the repo root:

```bash
uv sync
uv run streamlit run app.py
```

The dashboard opens on the Board page and has three pages: Board (headline scores, red-flag regions, first actions), Evidence (the five analysis areas from the challenge brief, cut by country, phase and year) and Analyst (quarterly trends, country rankings, region drill, workforce, forecast and disease trends). It reads the CSV files in data/ and the score tables, and it needs no account, no API key and no network connection.

To rebuild every number from the raw data, run the notebook:

```bash
uv run jupyter nbconvert --to notebook --execute analysis/strain_analysis.ipynb --output strain_analysis.ipynb --output-dir analysis
```

The notebook writes analysis/outputs/results.json and the score tables in data/. Every figure in the dashboard and the docs traces back to that run. A requirements.txt is included for hosts that do not use uv; it is generated from pyproject.toml with `uv export`.

## How we checked it

- Every headline number was recomputed from the raw CSVs independently of the notebook.
- The rendered dashboard was checked value by value: each tile, table cell, chart series and delta colour was read back out of Streamlit and compared against a fresh recomputation, 219 displayed values across the three pages, no mismatches.
- Replayable from this repo: re-running the notebook regenerates analysis/outputs/results.json and the score tables byte for byte, so the pipeline is deterministic rather than approximately repeatable.

The quartiles behind the waste figures are taken across the 212 regions, each averaged over its four quarters in 2024, so "the worst quarter of regions" is 53 regions, not 53 region-quarters.

## What is in the repo

- app.py, the Streamlit dashboard (Board, Evidence and Analyst pages)
- analysis/strain_analysis.ipynb, the executed analysis notebook
- analysis/outputs/results.json, the figures the dashboard reads
- data/, the provided dataset, its data dictionary, and the computed score tables
- docs/, the executive summary, impact assessment and analysis report

## Data note

The organisers provided the dataset for this case study, and its data dictionary states that the data is simulated. Country attributes such as WHO region, income group and population come from public sources. Cite nothing in this repo as real-world evidence.

## License

MIT
