![R Markdown](../../.github/badges/r-markdown.svg) ![Nonparametric Statistics](../../.github/badges/nonparametric-statistics.svg) ![Welch’s t-test](../../.github/badges/welch-s-t-test.svg) ![Mann–Whitney U](../../.github/badges/mann-whitney-u.svg) ![Pearson Correlation](../../.github/badges/pearson-correlation.svg) ![Spearman Correlation](../../.github/badges/spearman-correlation.svg)

# Project 2: Two-sample and correlation tests – simulation studies

[View the full interactive HTML report](https://wwapp7.github.io/Undergraduate-projects/Non-parametric%20methods/Projekt%202%20-%20Testy%20dla%20dw%C3%B3ch%20pr%C3%B3b%20i%20testy%20korelacji/Testy-dla-dwoch-prob-i-korelacji.html)

A set of Monte Carlo simulation studies in R Markdown. It compares parametric tests with their non-parametric counterparts: Welch's t-test with the Mann–Whitney test, and Pearson's with Spearman's correlation tests.

The report is written in Polish.

## Studies

| # | Topic | Tests |
|---|---|---|
| 1 | Power for normal samples with different means and variances | t-test, Mann–Whitney |
| 2 | Type I error and empirical critical values for unequal variances | t-test, Mann–Whitney |
| 3 | Normal vs standardised chi-squared samples | t-test, Mann–Whitney |
| 4 | Chi-squared samples with different degrees of freedom and the effect of standardisation | t-test, Mann–Whitney |
| 5 | Type I error for independent normal variables | Pearson, Spearman |
| 6 | Type I error for independent chi-squared variables | Pearson, Spearman |
| 7 | Type I error for independent heavy-tailed (Student's t) variables | Pearson, Spearman |
| 8 | Type I error for chi-squared and negated chi-squared variables | Pearson, Spearman |

Each study varies the sample size and the parameters of the generating distributions, with 1,000 replications per setting and a fixed random seed.

## Key findings

- For normal data with equal variances, the two tests have similar power, and the **t-test** is slightly more powerful for large samples.
- **Welch's t-test** keeps the nominal 5% level whenever the means are equal, even with unequal variances or skewed data.
- The **Mann–Whitney test** is not a test of equal means. With equal means but unequal variances or different shapes, it can reject up to about six times more often than the nominal level. Its empirical critical values exceed 1.96 accordingly.
- **Standardising** the data does not affect the t-test. It brings the Mann–Whitney test back to the nominal level when the distributions differ mainly in variance, but not when they differ in skewness.
- **Pearson's and Spearman's** correlation tests keep the nominal level for independent variables from all the distributions studied.

## Data Sources

No external datasets are used in this project.

All samples are generated programmatically in R from
specified probability distributions to evaluate the
statistical properties of parametric and non-parametric tests.

Fixed random seeds are used to ensure reproducibility.

All simulation results and visualisations are generated
as part of the project's analysis.

## Running the report

Install the required packages:

```r
install.packages(c("ggplot2", "dplyr", "tidyr", "knitr", "kableExtra",
                   "rmdformats", "svglite"))
```

Then open `Testy-dla-dwoch-prob-i-korelacji.Rmd` in RStudio and click **Knit**, or run:

```r
rmarkdown::render("Testy-dla-dwoch-prob-i-korelacji.Rmd")
```

All simulations run in about a minute and a half. The rendered report is an HTML page with a light and dark mode, collapsible code and a table of contents.

## Course

Non-parametric methods (Metody nieparametryczne), AGH University of Krakow, Faculty of Management, May 2024

## Author

Wiktor Wójcik
