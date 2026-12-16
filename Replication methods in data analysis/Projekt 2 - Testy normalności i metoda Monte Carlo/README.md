![R Markdown](../../.github/badges/r-markdown.svg) ![Monte Carlo](../../.github/badges/monte-carlo.svg) ![Normality Tests](../../.github/badges/normality-tests.svg) ![Distribution Fitting](../../.github/badges/distribution-fitting.svg) ![Hypothesis Testing](../../.github/badges/hypothesis-testing.svg)

# Normality Tests and the Monte Carlo Method

[View the full PDF report](Testy-normalnosci-i-Monte-Carlo.pdf)

Descriptive statistics and normality tests for four county-level variables from two Polish voivodeships. A gamma distribution is then fitted to the least normal variable, and Monte Carlo simulation is used to find empirical critical values of the two-sample t-test.

## Data

The data are the same as in project 1: counties of the Masovian (40) and Silesian (33) voivodeships after removing outliers, from the Local Data Bank of Statistics Poland (GUS BDL). The variables are road accidents, passenger cars, crimes recorded by the police, and trailers and semi-trailers, all per 1 000 inhabitants.

## Methods

- **Descriptive statistics and histograms** for each variable and voivodeship: mean, standard deviation, skewness and kurtosis (kurtosis relative to the normal distribution).
- **Normality tests:** Shapiro–Wilk, Kolmogorov–Smirnov and Jarque–Bera.
- **Gamma fit** (maximum likelihood, `fitdistrplus`) to trailers and semi-trailers per 1 000 inhabitants, checked with the Kolmogorov–Smirnov test.
- **Monte Carlo:** 10 000 pairs of samples (40 and 33 observations) drawn from the fitted gamma distribution. The 2.5% and 97.5% quantiles of the pooled-variance t statistic are compared with the critical values of Student's t distribution with 71 degrees of freedom.

## Key findings

- Normality is not rejected for most variables. The exception is trailers and semi-trailers, where the Shapiro–Wilk test rejects normality in both voivodeships (p = 0.017 and 0.010).
- The gamma distribution fits this variable well (Kolmogorov–Smirnov p = 0.99).
- The empirical critical values (−1.99; 2.02) are almost identical to the theoretical ones (±1.99), so the t-test is robust to this departure from normality. The test statistic (t = 7.35) is in the critical region either way: Masovian counties have significantly more trailers per 1 000 inhabitants.

## Repository structure

```
Projekt 2 - Testy normalności i metoda Monte Carlo/
├── Testy-normalnosci-i-Monte-Carlo.Rmd   # report (R Markdown → PDF)
├── Testy-normalnosci-i-Monte-Carlo.pdf   # rendered report
├── wciecia.lua                           # Pandoc filter: paragraph indentation
├── data/Dane_powiaty.xlsx                # raw data for all 78 counties
└── img/logo_agh.png                      # title-page logo
```

## Rendering the report

The report needs R with the packages `rmarkdown`, `knitr`, `dplyr`, `tidyr`, `readxl`, `ggplot2`, `kableExtra`, `scales`, `e1071`, `tseries` and `fitdistrplus`. It also needs XeLaTeX with the [Eisvogel](https://github.com/Wandmalfarbe/pandoc-latex-template) Pandoc template and the Times New Roman font.

```r
rmarkdown::render("Testy-normalnosci-i-Monte-Carlo.Rmd")
```

## Course

Replication Methods in Data Analysis (Metody replikacyjne w analizie danych) AGH University of Krakow, Faculty of Management, June 2024

## Authors

Wiktor Kostera, Filip Regulski, Wiktor Wójcik, Wojciech Kantor
