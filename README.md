# STRΔIN

Healthcare capacity and supply analytics, built by Team Syntax Terrors (Adrien Oke, Joshua Onyeka, Chidi Mathias) for the 10Alytics Global Hackathon 2026, Health track, under SDG 12.

STRΔIN is a dashboard for a body that compares health systems across countries. It ranks 212 regions in 32 countries on how far they have recovered since the pandemic and what their spending buys, flags the regions under the most strain, and gives each flagged region a first action.

## Why it exists

Health systems left the pandemic with longer waits, tired staff and bigger budgets. The people who direct money, beds and staff still have no single view of which systems recovered and which are spending more for the same results, so resources keep flowing by habit. STRΔIN puts recovery, outcomes and spending on one screen and orders the work.

## What the data says

The figures below come from the provided case study dataset, which is simulated. They describe the dataset, not the real world.

UK elective waits rose from 7.8 weeks in 2019 to 15.5 weeks in 2024, and UK spending rose every year over the same period, from $4,437 to $5,307 per person. Finland recovered best of the 32 countries on our Recovery Score (88.5 against the UK's 36.4) while spending $5,810 per person, close to the UK figure. Among comparable high-income systems, money did not decide recovery.

Emergency department performance was worst in the recovery phase, at 65.1% of patients seen within four hours, below the acute pandemic phase at 77.4%. ICU occupancy recovered fully over the same period. Staff burnout peaked in 2022 at 72.3, a year after the acute phase.

The worst quarter of regions kept patients in hospital 11.2 days on average in 2024, against a median of 6.4 days. That gap, 4.8 bed-days per stay, is the largest waste figure in the data. Closing half of it would free 2.4 bed-days per stay.

The full findings, method and verification are in docs/analysis-report.md. The board summary is docs/executive-summary.md, and the gains are worked out in docs/impact-assessment.md.

## The scores

Recovery Score (0 to 100) is a percentile rank across the 212 regions, built from how close each region's 2024 waits and ED performance sit to its own 2019 levels. A score of 100 means closest to its own 2019 level among the regions. It is a relative rank, not proof of full recovery.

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

The dashboard opens on the Board page. It reads the CSV files in data/ and the score tables, and it needs no account, no API key and no network connection.

To rebuild every number from the raw data, run the notebook:

```bash
uv run jupyter nbconvert --to notebook --execute analysis/strain_analysis.ipynb --output strain_analysis.ipynb --output-dir analysis
```

The notebook writes analysis/outputs/results.json and the score tables in data/. Every figure in the dashboard and the docs traces back to that run. A requirements.txt is included for hosts that do not use uv; it is generated from pyproject.toml with `uv export`.

## What is in the repo

- app.py, the Streamlit dashboard (Board and Analyst pages)
- analysis/strain_analysis.ipynb, the executed analysis notebook
- data/, the provided dataset, its data dictionary, and the computed score tables
- docs/, the executive summary, impact assessment and analysis report

## Data note

The organisers provided the dataset for this case study, and its data dictionary states that the data is simulated. Country attributes such as WHO region, income group and population come from public sources. Cite nothing in this repo as real-world evidence.

## License

MIT
