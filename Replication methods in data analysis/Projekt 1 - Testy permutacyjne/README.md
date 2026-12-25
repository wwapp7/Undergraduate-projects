![R Markdown](../../.github/badges/r-markdown.svg) ![Resampling](../../.github/badges/resampling.svg) ![Permutation Tests](../../.github/badges/permutation-tests.svg) ![Hypothesis Testing](../../.github/badges/hypothesis-testing.svg) ![Correlation Analysis](../../.github/badges/correlation-analysis.svg)

# Permutation Tests – Counties of the Masovian and Silesian Voivodeships

[View the full PDF report](Testy-permutacyjne.pdf)

Permutation tests compared with classical statistical tests on county-level data from two Polish voivodeships. The first part compares the distributions of four variables between the voivodeships: means, variances, skewness and kurtosis. The second part tests the significance of linear correlations between the variables within each voivodeship.

## My contribution

- Found and prepared the data
- Fixed the permutation test of correlation, which was one-sided and gave wrong results for negative correlations
- Prepared the final report in R Markdown

## Data Sources and Licensing

The analysis uses county-level data obtained from the
[Local Data Bank (BDL) of Statistics Poland (GUS)](https://bdl.stat.gov.pl/bdl/start).

- **Geographical coverage:** Masovian and Silesian voivodeships
- **Original sample:** 78 counties
- **Final sample:** 73 counties after outlier removal
- **Data file:** `data/Dane_powiaty.xlsx`
- **Data license:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

The dataset contains the following indicators per
1,000 inhabitants:

- Road accidents
- Passenger cars
- Crimes recorded by the police
- Trailers and semi-trailers

The original data were processed for statistical analysis,
including the removal of selected outlying observations.

**Attribution:** Statistics Poland (GUS), Local Data Bank.
Own calculations and visualisations based on GUS data.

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
