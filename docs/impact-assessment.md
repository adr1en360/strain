# Impact Assessment: Health Recovery and Efficiency Board

Team Syntax Terrors, 10Alytics Global Hackathon 2026, Health track.
Built following the impact-quantification skill process. All figures from `analysis/strain_analysis.ipynb` on the provided simulated dataset.

## Headline Estimate

Impact type: efficiency gain and waste reduction (SDG 12: responsible use of resources in healthcare operations).

Three measured gaps, each expressed in the dataset's own units. No patient volumes exist in the data, so no totals in patients or dollars are claimed.

| Action | Measured gap | Gain if 25% closes | Gain if 50% closes (planning case) | Gain if 75% closes | Unit |
|---|---|---|---|---|---|
| Bring UK elective waits to the 2024 EU mean | 4.0 | 1.0 | 2.0 | 3.0 | weeks saved per elective patient |
| Bring worst-quartile regions' waits to the global median | 4.5 | 1.1 | 2.2 | 3.4 | weeks saved per elective patient in those regions |
| Bring worst-quartile regions' length of stay to the global median | 4.8 | 1.2 | 2.4 | 3.6 | bed-days saved per hospital stay |

The gaps are measured exactly from the data. A gain can never exceed its gap, so gains are stated as shares of the gap an intervention closes: 25%, 50% and 75%. The 50% share is the planning case used in the dashboard and the deck. The shares are stated assumptions, not measurements; no intervention closes a whole gap, and the table never claims one does.

## How the Estimate Was Built

- UK waits 2024: 15.5 weeks. EU member mean 2024: 11.5 weeks. Gap: 4.0 weeks. UK spending rose from $4,437 (2019) to $5,307 (2024) per capita over the same period, and among the 19 high-income countries in the data, spending and Recovery Score correlate weakly (0.22), so funding size alone does not explain the gap.
- 2024 waits across the 212 regions (each region averaged over its four quarters): median 11.5 weeks, worst-quartile mean 16.0 weeks. Gap: 4.5 weeks.
- 2024 length of stay across the 212 regions: median 6.5 days, worst-quartile mean 11.3 days. Gap: 4.8 days per stay. Bed-days are the clearest waste unit in the data: every excess day is a bed, meals, laundry, energy and staff time spent on a patient who, at median performance, would have gone home.
- Environmental link (SDG 12): shorter stays and fewer 30-day readmissions mean fewer bed-days and fewer repeat episodes for the same outcome. The dataset has no emissions column, so no carbon figure is claimed. The claim is resource use per outcome, measured in bed-days and weeks.

## Key Assumptions and Sensitivities

- Benchmark assumption: the median and the EU mean are achievable targets because real systems in the same dataset already perform at that level. Sensitivity: high. If the median itself is a poor target, the gaps shrink.
- Means are simple averages across regions, not population-weighted. Sensitivity: medium. Population weighting could move country figures; the UK vs EU direction is large (4.0 weeks) and unlikely to flip.
- Closing a gap is assumed possible in part, not in full. Gains are therefore stated at 25%, 50% and 75% closure shares, and the 50% share is the planning case.
- Efficiency Score caveat: low-income countries top the efficiency ranking (Ethiopia, Uganda, Malawi, Rwanda, India) because their spending is very low, not because their outcomes are best. Impact claims use the wait and stay gaps, never the efficiency ranking alone.

## What Is Not Included

- No money savings total. The data has spending per capita but no patient volumes, so a dollar total would be invented.
- No carbon or emissions estimate. No emissions data was provided.
- No supply or procurement savings figure. The dataset has no stock, expiry or procurement columns; procurement waste is addressed only through the spending-efficiency finding.
- The cancer incidence gap (high-income 688 vs low-income 68 per 100k, 2024) is excluded. It is treated as a detection and reporting artefact of the simulated data, not an impact opportunity.

## Recommended Action

1. Target elective-wait recovery in the worst-recovery systems first (UK recovery rank 22 of 32, efficiency rank 19 of 32, on our scores), using the EU mean as the benchmark.
2. Fix ED flow before adding ICU beds: ICU occupancy recovered (72.2% post-pandemic vs 72.3% pre), ED performance did not (70.3% vs 81.1%).
3. Retention before recruitment: headcount rose slightly while vacancies and burnout rose with it (correlation 0.58), so the binding constraint is keeping staff, not only hiring.
