# What the files contain

All four CSVs contain aggregate regression output. Coefficients and standard errors are in percentage points. A negative coefficient means a downward shift at fintechs relative to banks. The outcome is the junior share in software minus the junior share in other jobs, except where the file reports each group separately. The denominator for each share consists of starts with a known rank.

## Where the estimates come from

- *Software Jobs at Banks and FinTechs After the Release of ChatGPT* (December 2026), Tables 1–2 and Figure 2, gives the sample counts, the three main results and the monthly shares.
- *Generative AI as a Technology Shock: Revenue Growth and Software Teams at Banks and FinTechs* (December 2026), Table 1, Figure 2 and the accompanying analysis archive, supplies the full-precision regression output. The underlying employment histories are from the June 2026 Revelio snapshot.
- *Generative AI as a Technology Shock: Software Jobs at Banks and FinTechs* (extended abstract, 7 December 2026), Table 2, columns 1, 3 and 5, supplies three additional estimates and parent-clustered standard errors rounded to two decimals.

## Full-period models

[estimates.csv](estimates.csv) reports changes from January 2021–November 2022 to December 2022–December 2025, except for the shorter window. The `source` column identifies the analysis archive or the extended abstract.

For a workplace-month with S software and O other starts of known rank, the main model gives the observation weight S × O / (S + O). It includes fixed effects for workplace, country by calendar month, sector by month of year, and January 2022 workplace size group by calendar month. I cluster standard errors by parent company.

- `software` and `other` use the respective shares. `main` uses their difference as the outcome. The same observations and weights make the coefficient subtraction exact up to floating-point rounding. Use the directly estimated standard error of the difference because the two shares are correlated.
- `trend` adds a linear trend for fintechs over the whole period. `short` restricts the data to December 2021–November 2023.
- `team` requires observed software employment in January 2022 within the original roster. The prefix `team_` applies that screen to another model.
- `no_size` omits the initial-size controls. `non_it` uses comparison jobs with a known O*NET occupation outside computer and mathematical occupations and excludes software testing.
- `title` classifies only job titles with clear junior or senior wording in each group. This changes the definition and the sample.

## Timing

The timing files label the original employer list `original` and the January 2022 software-team sample `team`. The two models use different time windows. Their coefficients are estimated separately.

- [annual.csv](annual.csv) uses the year ending in November 2022 as its reference. January–November 2021 is an earlier comparison. The three full years after the release end in November 2025.
- [monthly.csv](monthly.csv) uses twelve calendar-month references and includes December 2025. A blank coefficient and standard error mark a reference period in either file.
- [contrasts.csv](contrasts.csv) reports the average of years two and three minus year one, with the standard error calculated using the joint covariance matrix. It also reports the joint Wald test that the eleven earlier monthly coefficients are zero.

Intervals use the estimate plus or minus 1.96 times its clustered standard error. Each interval concerns one estimate. For the three rounded rows, the interval endpoints are approximate. The files allow the point contrasts and intervals to be checked. The joint Wald statistic and the standard error for the contrast across years require covariance information outside these files.

[Return to the study](../README.md)
