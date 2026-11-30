# Executive Summary: Health Recovery and Efficiency

Team Syntax Terrors (Adrien Oke, Joshua Onyeka, Chidi Mathias), 10Alytics Global Hackathon 2026, Health track.
All figures are from the provided simulated dataset (32 countries, 212 regions, 2018-2024). They describe the dataset, not the real world.

## Situation

The board asked how health systems absorbed the pandemic shock, who recovered, and who uses resources efficiently. We analysed the full provided dataset, built Recovery and Efficiency scores for all 212 regions, and packaged the results in a dashboard that ranks systems and names the first action for each.

## Key findings (conclusion first, then evidence)

1. **Money alone did not decide recovery.** UK elective waits rose from 7.8 weeks (2019) to 15.5 (2024) and are still the story of non-recovery, while UK spending rose every year, $4,437 to $5,307 per person. Finland, the best recovery of all 32 countries on our score (88.5 against the UK's 36.4), spent $5,810 per person, close to the UK figure. Across the 19 high-income countries in the data, spending and Recovery Score correlate at 0.22 (country level, 19 countries: weak, positive, and not separable from zero at that count). Among comparable high-income systems, the gap is management and flow, not budget size. **The UK is not out-spending its peers:** its health spending per person sits below the EU member mean in every year from 2018 to 2024, $4,781 against $5,537 on average (0.86x), and $5,307 against $6,126 in 2024. Germany, Sweden, Norway and Finland are back within 0.1 weeks of 2019. The EU mean fell from 19.2 weeks (2021) to 11.5 (2024). On our scores the UK ranks 22 of 32 on recovery and 19 of 32 on efficiency. An ARIMA forecast on the UK series (holdout error 3.1%) shows no return to 2019 levels by 2026.
2. **Emergency care broke after the pandemic, not during it.** ED 4-hour performance by phase: 81.1% pre-pandemic, 77.4% acute, 65.1% recovery, 70.3% post-pandemic. ICU occupancy, in contrast, fully recovered (72.3% pre, 72.2% post), and its only statistical anomaly in 28 quarters is 2020 Q2. The bottleneck moved from intensive care to the front door.
3. **Burnout peaked a year late and tracks vacancies.** The global burnout index peaked in 2022 at 72.3, after the acute phase ended. Vacancy and burnout move together (correlation 0.58). UK vacancies hit 16.7% in 2022 and were still 13.6% in 2024, while doctor headcount barely moved (2.89 to 3.07 per 1,000) and nurse headcount rose modestly (8.16 to 8.77 per 1,000). Headcount grew and vacancies still stayed high, so the strain is retention, not headcount alone.
4. **The waste is measurable in bed-days and weeks.** In 2024 the worst quartile of regions averaged 11.3 days per stay against a median of 6.5, an excess of 4.8 bed-days per stay. The same quartile averaged 16.0 weeks of elective wait against a median of 11.5. Worst single region: South Africa Region 03, 22.5 weeks.
5. **Chronic disease rose everywhere, and one pattern is fake.** Cardiovascular and diabetes prevalence rose in every WHO region from 2018 to 2024 (Europe: cardio 10.32% to 11.21%, diabetes 6.16% to 6.85%). The 10x cancer incidence gap between high-income (688 per 100k) and low-income (68) countries is a detection artefact of the simulated data and is reported as a non-finding, as the brief allows.

## Recommendations

1. **Target non-recoverers first.** The board directs elective-recovery support to the lowest Recovery Score systems, benchmarked to the EU mean. Expected outcome: the measured UK gap to the EU mean is 4.0 weeks per elective patient; closing half of it saves 2.0 weeks (1.0 at a quarter closure, 3.0 at three quarters).
2. **Fix ED flow before ICU capacity.** ICU recovered on its own; ED did not. Investment goes to front-door flow, not beds.
3. **Fund retention before recruitment.** Vacancy and burnout are the binding constraint, and headcount already rose without relieving either.

## Decision needed

Adopt the Recovery and Efficiency Board as the board's quarterly review tool, with the red-flag region list (worst 10 by 2024 waits) as the standing first agenda item.

## Key risk / caveat

All data is simulated. Every figure must carry that label, and no figure may be quoted as real-world evidence. Means are simple averages, not population-weighted. The dataset contains no supply, procurement or emissions columns, so those brief areas are covered by proxies (spending efficiency, bed-days) and the limit is stated, not hidden.
