# Software Jobs at Banks and FinTechs

*Mariia Iankelevich · Working paper · European employment histories, 2021–2025*

After ChatGPT’s release, the junior share of software job starts fell **9.69 percentage points more at fintechs than at banks**. A funding squeeze at fintechs could have produced a pattern like that even if no programmer had ever used ChatGPT.

So I looked at the other jobs people started in the same workplaces and months. The junior share fell more at fintechs there too, by 2.88 points.

Subtracting that decline leaves **−6.81 percentage points** for software (95% confidence interval −11.70 to −1.92). Allowing fintechs a separate trend brings the estimate closer to zero. I can observe the release date of ChatGPT, but the employment records don’t tell me when firms began using it.

[Compare the two groups](https://marihenily.github.io/marihenily/#finance) · [Check the numbers](#check-the-numbers) · [Data and definitions](results/README.md)

## When did the gap widen?

Imagine a workplace with 4 junior roles among 10 software starts and 3 among 10 other starts. Its gap is 40% − 30% = 10 percentage points. I follow that gap over time and compare the change at fintechs with the change at banks.

![Estimated change in the gap at fintechs relative to banks. From the pre-release baseline the gap fell by 3.68 points in year one, 10.72 in year two and 8.32 in year three. The interval for year one includes zero.](annual.png)

Each dot compares a period with December 2021 through November 2022. The line shows its 95% confidence interval. A negative value means the gap shifted down more at fintechs. The average of years two and three was **5.84 points below year one** (95% interval −10.95 to −0.72 for the signed change). These annual estimates come from a separate model. The full-period estimate also includes December 2025.

<details>
<summary>Did the sectors already differ before the release?</summary>

![Monthly event study from January 2021 to December 2025. All 11 pre-release estimates have intervals spanning zero. The shaded period supplies the reference months.](monthly.png)

The monthly model compares each month with the last occurrence of the same calendar month before December 2022. For example, March 2021 and March 2023 both use March 2022 as their reference. The shaded year supplies the baseline, so it has no estimated points.

The 11 earlier coefficients have a joint Wald statistic of 11.69 on 11 degrees of freedom (p = 0.388). The intervals are wide enough to accommodate substantial differences in earlier trends. The data do not pinpoint the month the decline began.

[Monthly estimates](results/monthly.csv) · [Joint tests and annual contrasts](results/contrasts.csv)

</details>

## Trends and job titles

![The main estimate is minus 6.81 points. With a separate fintech trend it is minus 2.96, and using job titles it is plus 1.48. Both of the latter intervals span zero.](sensitivity.png)

- **Trends.** If the two sectors were already moving apart, a comparison around the release could pick up that longer change. A separate linear trend for fintechs gives −2.96 points (−9.12 to +3.20).
- **Job level.** The main measure uses Revelio ranks 1 and 2. Counting clear junior and senior wording in job titles gives +1.48 points (−2.81 to +5.77). The sample also falls from 15,641 to 7,455 workplace-months, so this comparison changes two things at once.
- **Selection.** Requiring a software team in January 2022 gives −6.62 points. The original employer list partly depends on starts in July 2023–June 2024. The team restriction still begins with that list.

A recorded start can be a new hire, a move within the firm or a profile update. I would separate changes of employer from internal moves and keep first appearances in the records as a third group. Another check would follow a roster fixed before the release and count months with any junior software start, including workplaces that stop adding developers.

## The workplaces in the comparison

I followed 1,850 banks and 591 fintechs across 32 European countries. A workplace is an employer in one country. To calculate both shares, I need a start of known rank in each group at the same workplace that month. This leaves 639 banks and 401 fintechs, covering 98.5% of recorded software starts at banks and 85.3% at fintechs. The regressions use 15,641 workplace-months and 824 parent-company clusters.

<details>
<summary>See the monthly shares before regression adjustments</summary>

![Monthly shares of junior starts in software and other jobs at banks and fintechs, 2021–2025](software_staffing_shares.png)

Within each sector and month both series use the same workplaces and weights. The workplaces can change across months. The junior share in other jobs was already lower at fintechs before the release.

</details>

## Check the numbers

The [aggregate estimates](results/) come from my analysis of licensed employment histories. With Python 3.9 or later you can check the subtraction, rebuild the confidence intervals and compare the annual and monthly samples.

```sh
python3 check_results.py
python3 -m unittest -v
```

To redraw the three coefficient charts, install Matplotlib and run the plotting script.

```sh
python3 -m pip install "matplotlib>=3.6"
python3 plot_results.py
```

The licensed records stay outside this repository. Re-estimating the regressions requires those records and the original analysis pipeline.

Could a financing shock have produced a similar pattern? [Try a separate teaching example](https://marihenily.github.io/marihenily/methods/#causality) where two explanations fit the same observations.

## Run the staffing model on simulated data

[estimate_staffing.py](estimate_staffing.py) creates fictional workplaces. I gave software starts at fintechs a positive five-point shift so you can check whether the regression detects it. The example uses an unweighted regression. With the supplied seed I get about +3.78 points across 3,388 simulated workplace-months. Try setting the shift to zero in `simulate_counts()`.

```sh
python3 -m pip install numpy pandas scipy statsmodels matplotlib
python3 estimate_staffing.py
```

## Plot the staffing estimates

[plot_staffing.py](plot_staffing.py) accepts a CSV of estimates and clustered standard errors. The file [example_staffing.csv](example_staffing.csv) contains simulated values for testing the plot.

```sh
python3 plot_staffing.py example_staffing.csv staffing.png
```

[Research portfolio](https://marihenily.github.io/marihenily/) · [Master’s thesis on location and funding in Spanish fintech](https://hdl.handle.net/2445/227055)
