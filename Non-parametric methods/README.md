![R Markdown](../.github/badges/r-markdown.svg)
![Nonparametric Statistics](../.github/badges/nonparametric-statistics.svg)
![Hypothesis Testing](../.github/badges/hypothesis-testing.svg)
![Goodness-of-Fit](../.github/badges/goodness-of-fit.svg)
![Correlation Analysis](../.github/badges/correlation-analysis.svg)
![Monte Carlo](../.github/badges/monte-carlo.svg)

# Non-parametric methods

Two projects from the *Non-parametric methods* course. Both are sets of Monte Carlo simulation studies. Each one checks how a statistical test behaves when its assumptions hold or are violated: how often it rejects a true null hypothesis (type I error) and how well it detects a false one (power). The analyses are written in R Markdown and published as HTML reports.

The reports are written in Polish.

## Projects

| | Project | Tests | Report |
|---|---|---|---|
| 1 | Goodness-of-fit tests | Shapiro–Wilk, Kolmogorov, Lilliefors, Anderson–Darling, Jarque–Bera, chi-squared, two-sample Kolmogorov–Smirnov | [View report](https://wwapp7.github.io/Undergraduate-projects/Non-parametric%20methods/Projekt%201%20-%20Testy%20zgodno%C5%9Bci%20rozk%C5%82ad%C3%B3w/Testy-zgodnosci-rozkladow.html) |
| 2 | Two-sample and correlation tests | Welch's t-test, Mann–Whitney, Pearson and Spearman correlation tests | [View report](https://wwapp7.github.io/Undergraduate-projects/Non-parametric%20methods/Projekt%202%20-%20Testy%20dla%20dw%C3%B3ch%20pr%C3%B3b%20i%20testy%20korelacji/Testy-dla-dwoch-prob-i-korelacji.html) |

### Project 1: Goodness-of-fit tests

The project contains eight studies on normality tests, the chi-squared goodness-of-fit test and the two-sample Kolmogorov–Smirnov test. **Shapiro–Wilk and Anderson–Darling** turn out to be the most powerful normality tests against Student's t data. The **chi-squared test** keeps its nominal level, and the **Kolmogorov–Smirnov test** is conservative for small samples.

### Project 2: Two-sample and correlation tests

The project contains eight studies comparing parametric tests with their non-parametric counterparts. **Welch's t-test** keeps its nominal level whenever the means are equal. The **Mann–Whitney test** also reacts to differences in variance and shape, so it can reject far more often than expected. **Pearson's and Spearman's** correlation tests behave correctly for independent data from normal, skewed and heavy-tailed distributions.

## Methodology

- Every setting is replicated 1,000 times at a significance level of 0.05, with a fixed random seed.
- Results are shown as rejection rates against sample size (log scale), with one panel per parameter value.
- Type I error plots include a band of ±1.96 Monte Carlo standard errors around 0.05. Values inside the band are consistent with a correctly sized test.

## Structure

```
Non-parametric methods/
├── Projekt 1 - Testy zgodności rozkładów/
│   ├── Testy-zgodnosci-rozkladow.Rmd
│   ├── Testy-zgodnosci-rozkladow.html
│   └── README.md
└── Projekt 2 - Testy dla dwóch prób i testy korelacji/
    ├── Testy-dla-dwoch-prob-i-korelacji.Rmd
    ├── Testy-dla-dwoch-prob-i-korelacji.html
    └── README.md
```

## Running the reports

Install the packages used by both projects:

```r
install.packages(c("ggplot2", "dplyr", "tidyr", "knitr", "kableExtra",
                   "nortest", "tseries", "rmdformats", "svglite"))
```

Then open the `.Rmd` file of a project in RStudio and click **Knit**. The data are generated during rendering, so no data files are needed. Details are in each project's README.

## Course

Non-parametric methods (Metody nieparametryczne), AGH University of Krakow, Faculty of Management, May 2024

## Author

Wiktor Wójcik
