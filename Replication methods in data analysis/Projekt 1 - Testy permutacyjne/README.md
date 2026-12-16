![R Markdown](../../.github/badges/r-markdown.svg) ![Resampling](../../.github/badges/resampling.svg) ![Permutation Tests](../../.github/badges/permutation-tests.svg) ![Hypothesis Testing](../../.github/badges/hypothesis-testing.svg) ![Correlation Analysis](../../.github/badges/correlation-analysis.svg)

# Permutation Tests – Counties of the Masovian and Silesian Voivodeships

[View the full PDF report](Testy-permutacyjne.pdf)

Permutation tests compared with classical statistical tests on county-level data from two Polish voivodeships. The first part compares the distributions of four variables between the voivodeships: means, variances, skewness and kurtosis. The second part tests the significance of linear correlations between the variables within each voivodeship.

## Data

The data come from the Local Data Bank of Statistics Poland (GUS BDL) and cover 42 counties of the Masovian and 36 counties of the Silesian Voivodeship. All variables are per 1 000 inhabitants:

- road accidents;
- passenger cars;
- crimes recorded by the police;
- trailers and semi-trailers.

Five counties with outliers were removed (Mysłowice, Katowice, Dąbrowa Górnicza, grodziski, łosicki). The cleaning step is done in the code, so 73 counties remain: 40 Masovian and 33 Silesian.

## Methods

- **Two-group comparison:** Welch's t-test and the F-test are compared with permutation tests (1 000 random splits into groups of 40 and 33). Skewness and kurtosis, which have no standard classical tests, are compared with permutation tests: skewness via the absolute difference between the groups, kurtosis via the absolute ratio. For kurtosis, as for the F-test, ratios further from 1 in either direction count as more extreme.
- **Correlation:** Pearson's correlation test (`cor.test`) is compared with a two-sided permutation test (1 000 permutations), separately for each voivodeship.

## Key findings

- The means of all four variables differ significantly between the voivodeships. Variances differ for accidents, cars and trailers. For crimes the result is borderline: the permutation test gives p = 0.058 and the F-test p = 0.044. Skewness and kurtosis do not differ significantly.
- Permutation tests and classical tests lead to the same decisions for correlations in both voivodeships. The strongest relationship in both is the positive correlation between cars and trailers per 1 000 inhabitants (r = 0.59 and 0.63).

## Repository structure

```
Projekt 1 - Testy permutacyjne/
├── Testy-permutacyjne.Rmd     # report (R Markdown → PDF)
├── Testy-permutacyjne.pdf     # rendered report
├── wciecia.lua                # Pandoc filter: paragraph indentation
├── data/Dane_powiaty.xlsx     # raw data for all 78 counties
└── img/logo_agh.png           # title-page logo
```

## Rendering the report

The report needs R with the packages `rmarkdown`, `knitr`, `dplyr`, `tidyr`, `readxl`, `ggplot2`, `kableExtra`, `scales` and `e1071`. It also needs XeLaTeX with the [Eisvogel](https://github.com/Wandmalfarbe/pandoc-latex-template) Pandoc template and the Times New Roman font.

```r
rmarkdown::render("Testy-permutacyjne.Rmd")
```

## Course

Replication Methods in Data Analysis (Metody replikacyjne w analizie danych) AGH University of Krakow, Faculty of Management, May 2024

## Authors

Wiktor Kostera, Filip Regulski, Wiktor Wójcik, Wojciech Kantor
