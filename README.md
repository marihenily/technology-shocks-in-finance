# Software Jobs at Banks and FinTechs

*Working paper*

After ChatGPT, did banks and FinTechs keep growing while adding fewer developers?

I've started with employment histories. For each workplace and month, I compare the share of lower-level starts in software with the corresponding share in other jobs. I then ask whether that gap changed more at FinTechs than at banks after ChatGPT became publicly available.

Next I'll link employers to financial accounts to see whether developer headcount and revenue moved together within the same firms.

## Plot the staffing estimates

[plot_staffing.py](plot_staffing.py) reads estimates and clustered standard errors from a CSV and draws approximate 95% confidence intervals. The [example CSV](example_staffing.csv) uses simulated numbers. Re-estimating the models requires the employment data and estimation code.

```bash
python3 -m pip install matplotlib
python3 plot_staffing.py example_staffing.csv staffing.png
```
