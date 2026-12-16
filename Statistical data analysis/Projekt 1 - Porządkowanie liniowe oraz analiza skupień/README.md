![R Markdown](../../.github/badges/r-markdown.svg) ![Linear Ordering](../../.github/badges/linear-ordering.svg) ![TOPSIS](../../.github/badges/topsis.svg) ![Hellwig’s Method](../../.github/badges/hellwig-s-method.svg) ![Cluster Analysis](../../.github/badges/cluster-analysis.svg) ![Ward’s Method](../../.github/badges/ward-s-method.svg) ![K-means](../../.github/badges/k-means.svg)

# Project 1: Linear ordering and cluster analysis of labour markets in Poland's 20 largest cities

[View the full interactive HTML report](https://wwapp7.github.io/Undergraduate-projects/Statistical%20data%20analysis/Projekt%201%20-%20Porza%CC%A8dkowanie%20liniowe%20oraz%20analiza%20skupien%CC%81/Porzadkowanie-liniowe-oraz-analiza-skupien.html)

A multivariate statistical analysis project in R Markdown. It ranks the labour markets of the 20 most populous Polish cities using four linear ordering methods, then groups the cities with hierarchical and k-means clustering.

The report is written in Polish.

## Key findings

- **Kraków** comes first in all four rankings. It is followed in the overall ranking by **Gdańsk**, **Warszawa**, **Poznań** and **Wrocław**.
- **Radom**, **Sosnowiec** and **Częstochowa** are at the bottom of every ranking.
- The four rankings agree strongly (Kendall's W = 0.93, p < 0.001).
- TOPSIS differs the most from the other methods. Its vector normalisation implicitly gives the largest weight to net migration and public transport stop density, so Rzeszów climbs to 4th place in TOPSIS.
- Clustering consistently separates **Warszawa, Kraków and Gdańsk** from the rest. A second stable group contains Wrocław, Poznań, Lublin, Katowice, Rzeszów, Kielce and Gliwice.
- The two methods disagree only on Łódź and Olsztyn. K-means gives the more homogeneous top group, so it is the preferred partition.

## Methods

- Variable selection: coefficient of variation (threshold 0.1) and Spearman correlation (threshold |ρ| < 0.9)
- Outlier capping at Q1 − 1.5 · IQR and Q3 + 1.5 · IQR
- Linear ordering:
  - Hellwig's method
  - TOPSIS
  - standardised sums
  - average ranks
- Agreement between rankings: Kendall's W and Kendall's tau
- Outlier detection before clustering: Local Outlier Factor
- Clustering: Ward's hierarchical clustering and k-means (3 groups)

## Data

All 12 indicators come from the [Local Data Bank (BDL)](https://bdl.stat.gov.pl/bdl/start) of Statistics Poland (GUS) and cover 2022. They are stored in `data/dane.xlsx`. Each indicator is described in the report.

## Running the report

Install the required packages:

```r
install.packages(c("readxl", "dplyr", "tidyr", "ggplot2", "psych", "knitr",
                   "kableExtra", "dbscan", "rmdformats", "svglite"))
```

Then open `Rynki-pracy-w-miastach.Rmd` in RStudio and click **Knit**, or run:

```r
rmarkdown::render("Porzadkowanie-liniowe-oraz-analiza-skupien.Rmd")
```

The rendered report is an HTML page with a light and dark mode, collapsible code and a table of contents. Formulas are rendered as MathML, so they display without an internet connection.

## Course

Statistical data analysis (Statystyczna analiza danych), AGH University of Krakow, Faculty of Management, October 2024

## Author

Wiktor Wójcik
