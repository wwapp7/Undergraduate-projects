![R Markdown](../.github/badges/r-markdown.svg)
![Resampling](../.github/badges/resampling.svg)
![Monte Carlo](../.github/badges/monte-carlo.svg)
![Permutation Tests](../.github/badges/permutation-tests.svg)
![Bootstrap](../.github/badges/bootstrap.svg)
![Normality Tests](../.github/badges/normality-tests.svg)
![Confidence Intervals](../.github/badges/confidence-intervals.svg)

# Replication Methods in Data Analysis

Projects completed for the **Replication Methods in Data Analysis** (*Metody replikacyjne w analizie danych*) course at the AGH University of Krakow, Faculty of Management (Computer Science and Econometrics, 4th semester, May–June 2024).

| Project | Methods | Report |
|---|---|---|
| [Projekt 1 - Testy permutacyjne](Projekt%201%20-%20Testy%20permutacyjne) | Permutation tests for comparing two groups (means, variances, skewness, kurtosis) and for the significance of correlations, compared with classical tests | [PDF](Projekt%201%20-%20Testy%20permutacyjne/Testy-permutacyjne.pdf) |
| [Projekt 2 - Testy normalności i metoda Monte Carlo](Projekt%202%20-%20Testy%20normalnos%CC%81ci%20i%20metoda%20Monte%20Carlo) | Descriptive statistics, normality tests (Shapiro–Wilk, Kolmogorov–Smirnov, Jarque–Bera), gamma distribution fit, Monte Carlo critical values of the t-test | [PDF](Projekt%202%20-%20Testy%20normalnos%CC%81ci%20i%20metoda%20Monte%20Carlo/Testy-normalnosci-i-Monte-Carlo.pdf) |
| [Projekt 3 - Bootstrapowe przedziały ufności](Projekt%203%20-%20Bootstrapowe%20przedzia%C5%82y%20ufnos%CC%81ci) | Bootstrap confidence intervals for the ratio of variances: normal approximation, percentile, basic and studentised, compared with the F-test interval | [PDF](Projekt%203%20-%20Bootstrapowe%20przedzia%C5%82y%20ufnos%CC%81ci/Bootstrapowe-przedzialy-ufnosci.pdf) |

## Data

All three projects use the same data from the Local Data Bank of Statistics Poland (GUS BDL): four variables per 1 000 inhabitants for the counties of the Masovian and Silesian voivodeships. The variables are road accidents, passenger cars, crimes recorded by the police, and trailers and semi-trailers. Five counties with outliers are removed in project 1, which leaves 40 Masovian and 33 Silesian counties for all analyses.

## Tools

The projects are written in **R Markdown** (`dplyr`, `ggplot2`, `kableExtra`, `e1071`, `tseries`, `fitdistrplus`) and rendered to PDF with XeLaTeX and the Eisvogel template. Each project folder is self-contained: it holds the data, the `.Rmd` source and the rendered report.

All reports are written in Polish. Each project folder has its own README with details and instructions for rendering the report.

## Course

Replication Methods in Data Analysis (Metody replikacyjne w analizie danych) AGH University of Krakow, Faculty of Management, May–June 2024

## Authors

Wiktor Kostera, Filip Regulski, Wiktor Wójcik, Wojciech Kantor
