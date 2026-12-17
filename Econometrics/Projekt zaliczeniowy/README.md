![R Markdown](../../.github/badges/r-markdown.svg) ![Econometrics](../../.github/badges/econometrics.svg) ![Regression](../../.github/badges/regression.svg) ![Variable Selection](../../.github/badges/variable-selection.svg) ![Model Diagnostics](../../.github/badges/model-diagnostics.svg)

# Determinants of Unemployment in Polish Counties

[View the full PDF report](Analiza-bezrobocia.pdf)

An econometric study of how selected factors affect registered unemployment in Polish counties (*powiaty*). The data come from Statistics Poland (GUS) and cover all 380 counties in 2016. Starting from a linear model with four explanatory variables, the study selects variables with Hellwig's method and backward elimination, then fits and fully verifies a log-log model.

## Data Sources and Licensing

The analysis uses county-level statistical data obtained
from the [Local Data Bank (BDL) of Statistics Poland (GUS)](https://bdl.stat.gov.pl/bdl/start).

- **Reference year:** 2016
- **Geographical coverage:** 380 Polish counties
- **Data file:** `data/dane_powiaty_2016.csv`
- **Data license:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

The original data were processed as part of the econometric
analysis, including the construction of population-adjusted
indicators, logarithmic transformations and observation selection.

**Attribution:** Statistics Poland (GUS), Local Data Bank,
2016. Own calculations and visualisations based on GUS data.

## Variables

All variables except wages are expressed per 10,000 inhabitants.

| Symbol | Variable |
|---|---|
| Y | Registered unemployed persons |
| X1 | Women (derived from the feminisation ratio) |
| X2 | Marriages contracted |
| X3 | Average gross monthly wage (PLN) |
| X4 | Entities in the REGON business register |

## Workflow

1. Descriptive statistics, scatter plots and the correlation matrix.
2. Linear model with X1–X4 (R² = 0.224; X1 insignificant; non-normal residuals; RESET rejects the functional form).
3. Variable selection: Hellwig's method picks {X3, X4}, while backward elimination keeps {X2, X3, X4}. The latter is used.
4. Final log-log model of ln Y on ln X2, ln X3 and ln X4, estimated after removing 33 high-leverage counties (h > 2k/n), which leaves n = 347.
5. Verification of the final model:
   - R² and the catalysis effect;
   - Doornik–Hansen normality test;
   - t and F significance tests;
   - omitted-variable test for X1;
   - leverage and influence;
   - runs test;
   - RESET;
   - White's test;
   - Chow test;
   - VIF;
   - coincidence.
6. Interpretation of the elasticities and a 95% prediction interval.

## Main results

| | Coefficient | p-value |
|---|---|---|
| const | 20.49 | < 0.001 |
| ln X2 | −1.091 | < 0.001 |
| ln X3 | −0.632 | 0.020 |
| ln X4 | −0.756 | < 0.001 |

- R² = 0.234: the model explains only a small part of the variation in unemployment.
- The final model passes all specification tests at α = 0.05: normality, RESET, the runs test (residuals ordered by fitted values), White's test and the Chow test. VIF values are below 1.5.
- A 1% increase in marriages, wages or registered businesses is associated with a 1.09%, 0.63% and 0.76% decrease in unemployment, respectively.
- X2 acts as a catalyst. It is negatively correlated with X3 and X4 and barely correlated with Y, so its significance largely comes from the catalysis effect.

## Limitations

- The analysis is based on cross-sectional data from 2016.
- The final model explains a relatively small proportion
  of the variation in county-level unemployment.
- Removing high-leverage observations may affect the
  generalisability of the estimated relationships.
- The estimated relationships should not be interpreted
  as causal effects.

## Files

| File | Contents |
|---|---|
| `Analiza-bezrobocia.Rmd` | Full analysis and report source (R Markdown → PDF) |
| `Analiza-bezrobocia.pdf` | Rendered report |
| `data/dane_powiaty_2016.csv` | Raw county data: unemployed, feminisation ratio, marriages, average wage, REGON entities per 10,000 inhabitants, population |

## Reproducing the Report

Install the required R packages:

```r
install.packages(c(
  "rmarkdown", "dplyr", "tidyr", "ggplot2",
  "kableExtra", "lmtest", "car"
))
```

The report also requires XeLaTeX and the Eisvogel
Pandoc template.

On macOS, XQuartz may be required for the Cairo
graphics device.

To render the report, run:

```r
rmarkdown::render("Analiza-bezrobocia.Rmd")
```

## Course
Econometrics (Ekonometria), AGH University of Krakow, Faculty of Management, June 2024

## Author 

Wiktor Wójcik
