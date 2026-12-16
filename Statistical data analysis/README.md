![R Markdown](../.github/badges/r-markdown.svg)
![Plotly](../.github/badges/plotly.svg)
![Linear Ordering](../.github/badges/linear-ordering.svg)
![Cluster Analysis](../.github/badges/cluster-analysis.svg)
![Dimensionality Reduction](../.github/badges/dimensionality-reduction.svg)
![Multidimensional Scaling](../.github/badges/multidimensional-scaling.svg)

# Statistical data analysis

Two projects from the *Statistical data analysis* course. Both study the same question: how attractive are the labour markets of Poland's 20 most populous cities? Each project uses a different family of multivariate methods. The analyses are written in R Markdown and published as interactive HTML reports.

The reports are written in Polish.

## Projects

| | Project | Methods | Report |
|---|---|---|---|
| 1 | [Linear ordering and cluster analysis](https://github.com/wwapp7/Undergraduate-projects/tree/main/Statistical%20data%20analysis/Projekt%201%20-%20Porza%CC%A8dkowanie%20liniowe%20oraz%20analiza%20skupien%CC%81) | Hellwig's method, TOPSIS, standardised sums, average ranks, Kendall's W, Local Outlier Factor, Ward's clustering, k-means | [View report](https://wwapp7.github.io/Undergraduate-projects/Statistical%20data%20analysis/Projekt%201%20-%20Porza%CC%A8dkowanie%20liniowe%20oraz%20analiza%20skupien%CC%81/Porzadkowanie-liniowe-oraz-analiza-skupien.html) |
| 2 | [Multidimensional scaling](https://github.com/wwapp7/Undergraduate-projects/tree/main/Statistical%20data%20analysis/Projekt%202%20-%20Skalowanie%20wielowymiarowe) | Classical MDS, Sammon mapping, non-metric MDS, STRESS | [View report](https://wwapp7.github.io/Undergraduate-projects/Statistical%20data%20analysis/Projekt%202%20-%20Skalowanie%20wielowymiarowe/Skalowanie-wielowymiarowe.html) |

### Project 1: Linear ordering and cluster analysis

The project ranks the cities' labour markets with four linear ordering methods and groups them with hierarchical and k-means clustering. **Kraków** comes first in every ranking, and the four rankings agree strongly (Kendall's W = 0.93). **Warszawa, Kraków and Gdańsk** form a separate group in both clustering methods.

### Project 2: Multidimensional scaling

The project reduces 8 indicators to 1, 2 and 3 dimensions with three MDS techniques, then measures how well each preserves the distances between cities. **Sammon mapping** fits best in every number of dimensions. **Warszawa** stands out from all other cities, and **Kraków, Wrocław, Gdańsk and Katowice** form the most compact group.

## Data

Both projects use indicators for 2022 from the [Local Data Bank (BDL)](https://bdl.stat.gov.pl/bdl/start) of Statistics Poland (GUS). Examples are:

- average gross salary;
- long-term unemployment;
- job offers;
- newly registered and deregistered businesses;
- net migration;
- investment;
- university graduates.

Each project keeps its own data file in `data/dane.xlsx`.

## Structure

```
Statistical data analysis/
├── Projekt 1 - Porządkowanie liniowe oraz analiza skupień/
│   ├── data/dane.xlsx
│   ├── Porzadkowanie-liniowe-oraz-analiza-skupien.Rmd
│   ├── Porzadkowanie-liniowe-oraz-analiza-skupien.html
│   └── README.md
└── Projekt 2 - Skalowanie wielowymiarowe/
    ├── data/dane.xlsx
    ├── Skalowanie-wielowymiarowe.Rmd
    ├── Skalowanie-wielowymiarowe.html
    └── README.md
```

## Running the reports

Install the packages used by both projects:

```r
install.packages(c("readxl", "dplyr", "tidyr", "ggplot2", "ggrepel", "psych", "knitr",
                   "kableExtra", "dbscan", "MASS", "plotly", "rmdformats", "svglite"))
```

Then open the `.Rmd` file of a project in RStudio and click **Knit**. Details are in each project's README.

## Course

Statistical data analysis (Statystyczna analiza danych), AGH University of Krakow, Faculty of Management, October-December 2024

## Author

Wiktor Wójcik
