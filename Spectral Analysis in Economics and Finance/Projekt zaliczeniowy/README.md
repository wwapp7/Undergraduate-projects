![R Markdown](../../.github/badges/r-markdown.svg) ![Time Series](../../.github/badges/time-series.svg) ![Spectral Analysis](../../.github/badges/spectral-analysis.svg) ![Periodogram](../../.github/badges/periodogram.svg) ![Seasonality](../../.github/badges/seasonality.svg)

# Spectral analysis of the mean daily temperature in Delhi

[View the full interactive HTML report](https://wwapp7.github.io/Undergraduate-projects/Spectral%20Analysis%20in%20Economics%20and%20Finance/Projekt%20zaliczeniowy/Analiza-spektralna.html)

A spectral analysis project in R Markdown. It looks for cycles in the mean daily temperature recorded in Delhi in 2013–2016. It uses raw and smoothed periodograms before and after removing the seasonal component.

The report is written in Polish.

## Methods

- **Outlier check:** a box plot, plus Rosner's test on the remainder of the classical decomposition. The test assumes normality, so it is run on the deseasonalised series rather than on the raw one.
- **Periodograms:** a raw (naive) periodogram, and periodograms smoothed with three windows: Daniell m = 3, Daniell m = 6 and modified Daniell m = (2, 2). The strongest local peaks are converted to periods in days.
- **Seasonal filtering:** a classical additive decomposition with a 365-day period. The remainder is then analysed with the same periodograms.

## Key findings

| Peak | Period (days) | Interpretation |
|---|---|---|
| 1 | 365.25 | Annual cycle |
| 2 | 182.6 | Second harmonic of the annual cycle (about 10× weaker) |

- **Annual cycle:** it is the only clear cycle in the data.
- **Half-year peak:** this is not a separate cycle. It appears because the yearly temperature curve is not a sine wave: temperature rises quickly in spring, flattens and dips slightly during the monsoon (July–September), and then falls in autumn and winter.
- **Remainder:** after removing the trend and the annual cycle, no dominant periodicity is left. The spectrum of the remainder is concentrated at low frequencies (lag-1 autocorrelation 0.73). This reflects warm or cold spells that last several days, not another cycle.
- **No outliers:** Rosner's test finds none.

## Data

The data come from the [Daily Climate time series data](https://www.kaggle.com/datasets/sumanthvrao/daily-climate-time-series-data) dataset on Kaggle. It covers 1 461 days, from 1 January 2013 to 31 December 2016, and is stored in `data/DaneProjekt.csv`. Only the `meantemp` column (mean daily temperature in °C) is used.

## Running the report

Install the required packages:

```r
install.packages(c("dplyr", "tidyr", "ggplot2", "knitr", "kableExtra", "EnvStats",
                   "rmdformats", "svglite"))
```

Then open `Analiza-spektralna.Rmd` in RStudio and click **Knit**, or run:

```r
rmarkdown::render("Analiza-spektralna.Rmd")
```

The rendered report is an HTML page with a light and dark mode, collapsible code and a table of contents.

## Course

Spectral Analysis in Economics and Finance (Analiza Spektralna w Ekonomii i Finansach), AGH University of Krakow, Faculty of Management, January 2025

## Author

Wiktor Wójcik
