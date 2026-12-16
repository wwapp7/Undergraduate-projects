![R Markdown](../../.github/badges/r-markdown.svg) ![Resampling](../../.github/badges/resampling.svg) ![Bootstrap](../../.github/badges/bootstrap.svg) ![Confidence Intervals](../../.github/badges/confidence-intervals.svg)

# Bootstrap Confidence Intervals for the Ratio of Variances

[View the full PDF report](Bootstrapowe-przedzialy-ufnosci.pdf)

Four bootstrap methods for building a confidence interval for the ratio of variances of a variable in two groups, compared with the classical F-based interval. The data are four county-level variables from the Masovian and Silesian voivodeships.

## Data

The data are the same as in projects 1 and 2: counties of the Masovian (40) and Silesian (33) voivodeships after removing outliers, from the Local Data Bank of Statistics Poland (GUS BDL). The variables are road accidents, passenger cars, crimes recorded by the police, and trailers and semi-trailers, all per 1 000 inhabitants.

## Methods

Bootstrap samples are drawn with replacement separately in each voivodeship (B = 1 000), and a 95% interval for the ratio Var(Masovian) / Var(Silesian) is built with each method:

1. **Normal approximation:** θ̂₀ ± 1.96 · SE.
2. **Percentile interval:** the 2.5% and 97.5% bootstrap quantiles.
3. **Basic bootstrap:** the bootstrap quantiles reflected around θ̂₀.
4. **Studentised (bootstrap-t):** a nested bootstrap with 100 inner resamples estimates the standard error of each bootstrap replicate.
5. **Classical** interval from the F distribution (`var.test`), for comparison.

## Results

| Interval | Accidents | Cars | Crimes | Trailers |
|---|---|---|---|---|
| Normal approximation | (0.94; 5.13) | (0.45; 3.66) | (0.14; 0.87) | (1.00; 5.66) |
| Percentile | (1.76; 5.80) | (1.11; 4.31) | (0.27; 0.97) | (1.94; 6.28) |
| Basic bootstrap | (0.27; 4.31) | (−0.20; 3.00) | (0.04; 0.75) | (0.39; 4.73) |
| Studentised | (1.31; 5.46) | (0.88; 3.97) | (0.26; 1.03) | (1.78; 6.06) |
| Classical (F-test) | (1.53; 5.88) | (1.04; 3.98) | (0.26; 0.98) | (1.68; 6.45) |

- The bootstrap distribution of the variance ratio is strongly right-skewed: the Shapiro–Wilk p-value is close to 0 for every variable.
- The percentile and studentised intervals are closest to the classical one, because they account for this asymmetry.
- The basic and normal-approximation intervals ignore the skewness and shift to the left. The basic interval for cars even has a negative lower bound, which is impossible for a variance ratio.

## Repository structure

```
Projekt 3 - Bootstrapowe przedziały ufności/
├── Bootstrapowe-przedzialy-ufnosci.Rmd   # report (R Markdown → PDF)
├── Bootstrapowe-przedzialy-ufnosci.pdf   # rendered report
├── wciecia.lua                           # Pandoc filter: paragraph indentation
├── data/Dane_powiaty.xlsx                # raw data for all 78 counties
└── img/logo_agh.png                      # title-page logo
```

## Rendering the report

The report needs R with the packages `rmarkdown`, `knitr`, `dplyr`, `tidyr`, `readxl`, `ggplot2`, `kableExtra`, `scales` and `e1071`. It also needs XeLaTeX with the [Eisvogel](https://github.com/Wandmalfarbe/pandoc-latex-template) Pandoc template and the Times New Roman font. The nested bootstrap takes a few seconds per variable.

```r
rmarkdown::render("Bootstrapowe-przedzialy-ufnosci.Rmd")
```

## Course

Replication Methods in Data Analysis (Metody replikacyjne w analizie danych) AGH University of Krakow, Faculty of Management, June 2024

## Authors

Wiktor Kostera, Filip Regulski, Wiktor Wójcik, Wojciech Kantor
