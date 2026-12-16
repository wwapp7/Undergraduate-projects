![R Markdown](../../.github/badges/r-markdown.svg) ![Nonparametric Statistics](../../.github/badges/nonparametric-statistics.svg) ![Goodness-of-Fit](../../.github/badges/goodness-of-fit.svg) ![Monte Carlo](../../.github/badges/monte-carlo.svg) ![Statistical Power](../../.github/badges/statistical-power.svg) ![Chi-Squared Test](../../.github/badges/chi-squared-test.svg) ![Kolmogorov–Smirnov Test](../../.github/badges/kolmogorov-smirnov-test.svg)

# Project 1: Goodness-of-fit tests – simulation studies

[View the full interactive HTML report](https://wwapp7.github.io/Undergraduate-projects/Non-parametric%20methods/Projekt%201%20-%20Testy%20zgodno%C5%9Bci%20rozk%C5%82ad%C3%B3w/Testy-zgodnosci-rozkladow.html)

A set of Monte Carlo simulation studies in R Markdown. It compares the power and the type I error of normality tests, the chi-squared goodness-of-fit test and the two-sample Kolmogorov–Smirnov test.

The report is written in Polish.

## Studies

| # | Topic | Tests |
|---|---|---|
| 1 | Power of normality tests for Student's t data | Shapiro–Wilk, Kolmogorov, Pearson's chi-squared |
| 2 | Power of normality tests for Student's t data | Kolmogorov, Lilliefors, Anderson–Darling |
| 3 | Power of normality tests for Student's t data | Jarque–Bera, Shapiro–Wilk, Lilliefors |
| 4 | Type I error of the chi-squared test vs the number of classes | Pearson's chi-squared |
| 5 | Power for chi-squared samples with different degrees of freedom | Two-sample Kolmogorov–Smirnov |
| 6 | Power for normal samples with different standard deviations | Two-sample Kolmogorov–Smirnov |
| 7 | Power for normal samples with different means | Two-sample Kolmogorov–Smirnov |
| 8 | Type I error for skewed distributions | Two-sample Kolmogorov–Smirnov |

Each study varies the sample size and the parameters of the generating distribution, with 1,000 replications per setting and a fixed random seed.

## Key findings

- **Shapiro–Wilk and Anderson–Darling** are the most powerful normality tests against Student's t. **Jarque–Bera** joins them for samples of 100 or more but is undersized for small samples. The Kolmogorov test with known parameters is the weakest.
- The **chi-squared test** with equiprobable classes keeps the nominal 5% level regardless of the number of classes, sample size or degrees of freedom.
- The **two-sample Kolmogorov–Smirnov test** detects differences in location, scale and shape. It is conservative for small samples (about 1% rejections at n = 10 instead of 5%) and approaches the nominal level as the sample size grows.

## Data Sources

No external datasets are used in this project.

All observations are generated programmatically in R
from specified probability distributions using Monte
Carlo simulation.

Fixed random seeds are used to ensure reproducibility.
All numerical results, tables and visualisations are
generated as part of the project's statistical experiments.

## Running the report

Install the required packages:

```r
install.packages(c("ggplot2", "dplyr", "tidyr", "knitr", "kableExtra",
                   "nortest", "tseries", "rmdformats", "svglite"))
```

Then open `Testy-zgodnosci-rozkladow.Rmd` in RStudio and click **Knit**, or run:

```r
rmarkdown::render("Testy-zgodnosci-rozkladow.Rmd")
```

All simulations run in about a minute and a half. The rendered report is an HTML page with a light and dark mode, collapsible code and a table of contents.

## Course

Non-parametric methods (Metody nieparametryczne), AGH University of Krakow, Faculty of Management, May 2024

## Author

Wiktor Wójcik
