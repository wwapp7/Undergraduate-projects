![R Markdown](../../.github/badges/r-markdown.svg) ![Financial Risk](../../.github/badges/financial-risk.svg) ![Value at Risk](../../.github/badges/value-at-risk.svg) ![Expected Shortfall](../../.github/badges/expected-shortfall.svg) ![EWMA](../../.github/badges/ewma.svg) ![Backtesting](../../.github/badges/backtesting.svg)

# Quantitative measures of market risk: EUR/PLN

[View the full interactive HTML report](https://wwapp7.github.io/Undergraduate-projects/Quantitative%20measures%20of%20market%20risk/Projekt%20zaliczeniowy/Ilosciowe-miary-ryzyka.html)

A market risk project in R Markdown. It estimates the daily 99% Value at Risk (VaR) and Expected Shortfall (ES) of the EUR/PLN exchange rate with three methods. It then backtests the VaR forecasts over 2015–2016.

The report is written in Polish.

## Methods

- **Historical simulation:** an empirical quantile of losses over a rolling 500-day window.
- **Weighted historical simulation:** exponentially decaying weights (q = 0.995), with a weight correction for ES.
- **EWMA (filtered historical simulation):** past losses are rescaled by the ratio of current to past EWMA volatility (λ = 0.94, RiskMetrics).
- **Backtests:**
  - Kupiec's unconditional coverage test;
  - a binomial test;
  - Christoffersen's independence test;
  - the combined conditional coverage test.

Every forecast uses only data available before the forecast day, so the backtests are out of sample.

## Key findings

Backtest period: 2015–2016, 517 trading days, 5.2 VaR exceedances expected.

| Method | Exceedances | Kupiec p-value | Christoffersen p-value |
|---|---|---|---|
| Historical | 7 | 0.443 | 0.076 |
| Weighted historical | 6 | 0.721 | 0.052 |
| EWMA | 3 | 0.298 | 0.851 |

- **No method is rejected:** all three pass the coverage tests (Kupiec and binomial) and Christoffersen's test at the 5% level.
- **Weighted historical simulation** comes closest to the expected number of exceedances.
- **Both historical methods** have two exceedances on consecutive days, so their independence p-values are borderline.
- **EWMA** adapts fastest to changes in volatility and
provides the least evidence of serial dependence
in VaR exceedances.

## Data Sources and Licensing

Historical EUR/PLN exchange rate quotations were obtained
from [Stooq](https://stooq.pl/q/?s=eurpln).

- **Instrument:** EUR/PLN
- **Frequency:** Daily
- **Observation period:** 2011–2018

The original financial market data are not redistributed
within this repository due to potential redistribution
restrictions.

Instructions for obtaining the data are available
in the [data directory](data/README.md).

Returns, Value at Risk estimates, Expected Shortfall estimates,
backtesting results and visualisations were calculated
as part of this project.

**Attribution:** Stooq – historical EUR/PLN quotations.
Own calculations based on Stooq data.

## Running the report

The package versions used to render the report are recorded in `renv.lock`. To restore the same environment, open R in the project folder and run:

```r
install.packages("renv")
renv::restore()
```

When R is started in the project folder, `.Rprofile` activates the project library automatically. The report was rendered with R 4.3.1.

Then open `Ilosciowe-miary-ryzyka.Rmd` in RStudio and click **Knit**, or run:

```r
rmarkdown::render("Ilosciowe-miary-ryzyka.Rmd")
```

The rendered report is an HTML page with a light and dark mode, collapsible code and a table of contents.

## Course

Quantitative measures of market risk (Ilościowe miary ryzyka rynkowego), AGH University of Krakow, Faculty of Management, January 2025

## Author

Wiktor Wójcik
