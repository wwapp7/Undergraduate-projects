![R Markdown](../../.github/badges/r-markdown.svg) ![Monte Carlo](../../.github/badges/monte-carlo.svg) ![Central Limit Theorem](../../.github/badges/central-limit-theorem.svg) ![Hypothesis Testing](../../.github/badges/hypothesis-testing.svg) ![Stock Returns](../../.github/badges/stock-returns.svg)

# Probability Theory and Mathematical Statistics – course project

[View the full interactive HTML report](https://wwapp7.github.io/Undergraduate-projects/Probability%20Theory%20and%20Mathematical%20Statistics/Projekt%20zaliczeniowy/Projekt-RPiSM.html)

A three-part project in R Markdown that combines Monte Carlo simulation with statistical inference on real market data. Each part shows how conclusions depend on sample size.

The report is written in Polish.

## Part 1: Distribution of the sample mean

A simulation of the central limit theorem for log-normal data with σ = 1/8, 1 and 10 and sample sizes from 5 to 1,000 (300 sample means each). It also covers the squared data, which follow a log-normal distribution with parameter 2σ. For each setting, the simulated mean, standard deviation, skewness and kurtosis of the sample mean are compared with their exact theoretical values.

- For σ = 1/8, the sampling distribution of the sample mean is already approximately normal at n = 5.
- For σ = 1, normality is rejected up to n ≈ 100. Skewness falls at the theoretical rate 1/√n.
- For σ = 10, a single observation dominates every sample. Convergence would need about 10⁴³ observations.
- Squaring the data slows convergence dramatically: for σ = 1, even n = 1,000 is not enough.

## Part 2: Weekly stock returns

An analysis of weekly log returns of two mWIG40 companies, 11 bit studios and Comarch, over 2022–2023. The analysis is repeated on the 35 most recent weeks.

- **Tests:**
  - Shapiro–Wilk and Lilliefors normality tests;
  - a z-test for two means;
  - Levene's test for variances;
  - a two-proportion z-test for the share of up weeks.
- **Normality:** 11 bit studios returns are consistent with a normal distribution. Comarch returns are not (positive skewness, excess kurtosis 1.94).
- **Comparison:** no significant differences between the companies in means, variances or the share of up weeks.
- **Smaller sample:** with only 35 weeks, the normality conclusion for Comarch changes, which illustrates the lower power of small samples.

## Part 3: Maximum likelihood estimators of the beta distribution

A simulation study of the MLEs of both beta shape parameters (α, β ∈ {1, 2, 10}, n from 5 to 1,000, 300 replications each), with bias, standard deviation and RMSE tables.

- The estimators are strongly biased upwards for small samples: at n = 5 the mean estimate can be several times the true value.
- RMSE decreases at the rate 1/√n, with an estimated log-log slope of about −0.54.
- The sampling distribution is heavily right-skewed for small n and becomes approximately normal only at n ≈ 1,000.

## Data Sources and Licensing

The project combines synthetic data generated through
Monte Carlo simulations with historical financial market data.

Historical weekly stock quotations were obtained from
[Stooq](https://stooq.pl/).

| Company | Ticker | Period |
|---|---|---|
| 11 bit studios | 11B | 2022–2023 |
| Comarch | CMR | 2022–2023 |

The original financial data are not redistributed
within this repository due to potential redistribution
restrictions.

Instructions for obtaining the data are available
in the [data directory](data/README.md).

The data used in Parts 1 and 3 are generated programmatically
in R. All statistical results and visualisations are
produced as part of the project's analysis.

## Running the report

Install the required packages:

```r
install.packages(c("dplyr", "tidyr", "ggplot2", "knitr", "kableExtra", "moments",
                   "nortest", "car", "EnvStats", "rmdformats", "svglite"))
```

Then open `Projekt-RPiSM.Rmd` in RStudio and click **Knit**, or run:

```r
rmarkdown::render("Projekt-RPiSM.Rmd")
```

Rendering takes about 20 seconds. The report is an HTML page with a light and dark mode, collapsible code and a table of contents. Formulas are rendered as MathML, so they display without an internet connection.

## Course

Probability Theory and Mathematical Statistics (Rachunek prawdopodobieństwa i statystyka matematyczna), AGH University of Krakow, Faculty of Management, January 2024

## Authors

Wiktor Wójcik
