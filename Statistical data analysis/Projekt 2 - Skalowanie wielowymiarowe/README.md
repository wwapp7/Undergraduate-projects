![R Markdown](../../.github/badges/r-markdown.svg) ![Plotly](../../.github/badges/plotly.svg) ![Dimensionality Reduction](../../.github/badges/dimensionality-reduction.svg) ![Multidimensional Scaling](../../.github/badges/multidimensional-scaling.svg) ![Sammon Mapping](../../.github/badges/sammon-mapping.svg) ![Non-metric MDS](../../.github/badges/non-metric-mds.svg)

# Project 2: Multidimensional scaling of labour markets in Poland's 20 largest cities

[View the full interactive HTML report](https://wwapp7.github.io/Undergraduate-projects/Statistical%20data%20analysis/Projekt%202%20-%20Skalowanie%20wielowymiarowe/Skalowanie-wielowymiarowe.html)

A multivariate statistical analysis project in R Markdown. It reduces 8 labour market indicators of the 20 most populous Polish cities to 1, 2 and 3 dimensions with three multidimensional scaling (MDS) techniques. It then compares how well each one preserves the original distances between cities.

The report is written in Polish.

## Key findings

- **Sammon mapping** fits the data best in every number of dimensions. It is the only method to reach "fair" quality (STRESS < 0.1) in 3 dimensions.
- **Non-metric MDS**, after rescaling its configuration, beats classical MDS in every number of dimensions but stays behind Sammon mapping.
- **One dimension** is not enough for any method (STRESS > 0.38).
- **Classical MDS on Euclidean distances** gives exactly the same coordinates as principal component analysis.
- **Warszawa** stands out from all other cities. The most distant pair is Warszawa and Sosnowiec, and the closest pair is Toruń and Kielce.
- **Kraków, Wrocław, Gdańsk and Katowice** form the most compact group of similar cities.

| Method | 1 dimension | 2 dimensions | 3 dimensions |
|---|---|---|---|
| Classical MDS | 0.466 | 0.254 | 0.159 |
| Sammon mapping | 0.385 | 0.173 | 0.096 |
| Non-metric MDS | 0.433 | 0.206 | 0.124 |

*STRESS values (lower is better).*

## Methods

- Descriptive statistics, outlier detection with box plots, Spearman correlation
- Standardisation and Euclidean distance matrix, relative distance heat map
- Classical MDS (`cmdscale`), Sammon mapping (`MASS::sammon`) and non-metric MDS (`MASS::isoMDS`)
- Fit assessed with a custom STRESS function and heat maps of distance errors
- Comparison of city positions across methods in 1, 2 and 3 dimensions (interactive 3D plots)

## Data Sources and Licensing

All eight socioeconomic indicators used in this analysis
were obtained from the [Local Data Bank (BDL) of Statistics Poland (GUS)](https://bdl.stat.gov.pl/bdl/start).

- **Reference year:** 2022
- **Geographical coverage:** 20 largest cities in Poland
- **Data file:** `data/dane.xlsx`
- **Data license:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

The original data were processed for the purposes of
multidimensional scaling and comparative statistical analysis.

Detailed definitions of the indicators are provided in the report.

**Attribution:** Statistics Poland (GUS), Local Data Bank,
2022. Own calculations and visualisations based on GUS data.

## Running the report

Install the required packages:

```r
install.packages(c("readxl", "dplyr", "tidyr", "ggplot2", "ggrepel", "psych", "knitr",
                   "kableExtra", "MASS", "plotly", "rmdformats", "svglite"))
```

Then open `Skalowanie-wielowymiarowe.Rmd` in RStudio and click **Knit**, or run:

```r
rmarkdown::render("Skalowanie-wielowymiarowe.Rmd")
```

The rendered report is an HTML page with a light and dark mode, collapsible code, a table of contents and interactive 3D plots. Formulas are rendered as MathML, so they display without an internet connection.

## Course

Statistical data analysis (Statystyczna analiza danych), AGH University of Krakow, Faculty of Management, December 2024

## Author

Wiktor Wójcik
