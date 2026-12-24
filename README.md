# Software Jobs at Banks and FinTechs

*Working paper by Mariia Iankelevich*

After ChatGPT’s release, did the share of junior roles among software job starts fall more at fintechs than at banks?

I built a panel of employment histories for 2,441 employers in 32 European countries. From December 2022 onwards, the junior share of software starts fell **9.69 percentage points more at fintechs**. Some of that difference also appeared in other jobs at the same workplaces.

[Compare software with other jobs](https://marihenily.github.io/marihenily/#finance) · [Run the example on simulated data](#run-the-staffing-model-on-simulated-data)

## What changes when we include other jobs?

Imagine a workplace where 4 of 10 software starts and 3 of 10 other starts are junior. The gap that month is 40% − 30% = 10 percentage points. I calculate this gap for each workplace and month, then compare how it changed at fintechs and banks.

In the paper the relative change was −9.69 points in software and −2.88 in other jobs. Subtracting the second estimate from the first gives **−6.81 percentage points**. This is the triple difference reported in Table 2. All three estimates use the same observations and weights.

The regressions include the 1,040 employers with qualifying observations, covering 15,641 workplace-months and 95.2% of recorded software starts. I cluster standard errors by parent company.

## Employment patterns

![Monthly shares of junior starts in software and other jobs at banks and fintechs, 2021–2025](software_staffing_shares.png)

*Figure 2 from the working paper, based on licensed Revelio employment histories. Junior roles are levels 1 and 2. The denominator includes starts with a known level. Both occupation groups use the same workplaces and weights within each sector and month. The figure shows the monthly shares before regression adjustments.*

## What would change my interpretation?

A recorded start can be a new hire, a move within the firm or a profile update. I want to separate internal moves from changes of employer. I also want to include months in which a firm recorded no software starts. The current comparison requires at least one start of known rank in each group.

I observe the release of ChatGPT. I do not observe when each employer began using AI. A change in financing conditions could also have affected software teams differently at banks and fintechs.

## Run the staffing model on simulated data

The [Python example](estimate_staffing.py) creates fictional workplaces from 2021 to 2023. I gave software starts at fintechs a **positive five-point shift** after the release so you can check what the model picks up. Sampling variation affects the estimate. The example uses an unweighted regression. Recreating the paper’s estimates requires the licensed records, weights and original analysis code.

```sh
python3 -m pip install numpy pandas scipy statsmodels matplotlib
python3 estimate_staffing.py
```

With the supplied seed I get about +3.78 percentage points across 3,388 simulated workplace-months. Change the shift in `simulate_counts()` from 0.05 to zero and run the script again to see what remains.

The regression includes workplace, country-by-calendar-month, sector-by-month-of-year and starting-size-by-calendar-month fixed effects. The script clusters standard errors by simulated parent group.

## Plot the staffing estimates

[plot_staffing.py](plot_staffing.py) reads a CSV of estimates and clustered standard errors and draws approximate 95% confidence intervals. The [example CSV](example_staffing.csv) contains simulated values.

```sh
python3 plot_staffing.py example_staffing.csv staffing.png
```

[Research portfolio](https://marihenily.github.io/marihenily/) · [Master’s thesis on location and funding in Spanish fintech](https://hdl.handle.net/2445/227055)
