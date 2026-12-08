# Software Jobs at Banks and FinTechs

*Working paper by Mariia Iankelevich*

After ChatGPT, did banks and FinTechs keep growing while adding fewer developers?

I've started with employment histories. For each workplace and month, I compare the share of lower-level starts in software with the corresponding share in other jobs. I then ask whether that gap changed more at FinTechs than at banks after ChatGPT became publicly available.

I designed the study, built the employment panel, and estimated the models.

## Employment patterns

![Monthly lower-level shares in software and other jobs at banks and FinTechs, 2021–2025](software_staffing_shares.png)

*Figure 2 from the December working paper. The panels show the monthly share of recorded starts at Revelio levels 1–2 among starts with a known level. Both occupation groups use the same workplaces and weights within each sector and month. The dashed line marks the public release of ChatGPT. The shares are shown before regression adjustments.*

Next I'll link employers to financial accounts to see whether developer headcount and revenue moved together within the same firms.

## Run the staffing model on simulated data

[estimate_staffing.py](estimate_staffing.py) generates job-start counts and builds a workplace-by-month panel. It keeps months with starts in both job groups and calculates the difference between their lower-level shares in percentage points. The coefficient on `fintech_after` compares the change in this gap at FinTechs with the change at banks from December 2022 onward.

The model includes workplace, country-by-calendar-month, sector-by-month-of-year, and starting-size-by-calendar-month fixed effects. Standard errors are clustered by parent group. The printed estimate and interval come from simulated counts. A full rerun of the paper requires the licensed employment records and the original analysis code.

```bash
python3 -m pip install numpy pandas scipy statsmodels
python3 estimate_staffing.py
```

## Plot the staffing estimates

[plot_staffing.py](plot_staffing.py) reads estimates and clustered standard errors from a CSV and draws approximate 95% confidence intervals. The [example CSV](example_staffing.csv) uses simulated numbers.

```bash
python3 -m pip install matplotlib
python3 plot_staffing.py example_staffing.csv staffing.png
```
