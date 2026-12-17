![R](../../.github/badges/r.svg) ![Shiny](../../.github/badges/shiny.svg) ![bslib](../../.github/badges/bslib.svg) ![Interactive Dashboards](../../.github/badges/interactive-dashboards.svg) ![Cluster Analysis](../../.github/badges/cluster-analysis.svg) ![NbClust](../../.github/badges/nbclust.svg) ![Silhouette Analysis](../../.github/badges/silhouette-analysis.svg)

# Time Series Clustering – Shiny App

An interactive R Shiny dashboard that groups stocks by how similarly their prices moved in 2022. It uses hierarchical clustering on the correlation of daily returns, and NbClust to suggest how many groups the data supports.

The app's interface is in Polish.

<img width="1362" height="611" alt="image" src="https://github.com/user-attachments/assets/75500ec0-4a67-4ba2-9c31-a14b7ce44b2c" />


## Features

- Pick any subset of 8 S&P 500 stocks (at least 4).
- Choose the linkage method: complete, Ward D, Ward D2, single, average, McQuitty, median or centroid.
- **Dendrogram** with branches coloured by cluster.
- **Suggested number of clusters**: 18 NbClust indices each vote for a number of clusters, and the most common answer is highlighted. If no index returns a valid vote, the app reports that there is no recommendation instead of showing a number.
- **Cluster quality**: the mean silhouette width of the current partition, from −1 to 1.
- **Cluster table**: each stock's group, 2022 return and annualised volatility.
- **Cluster chart**: prices indexed to 100 on the first trading day of 2022. Stocks in the selected group are coloured and the rest are shown in grey for context.
- Dark theme built with `bslib` (Bootstrap 5).

<img width="1205" height="247" alt="image" src="https://github.com/user-attachments/assets/471dbe37-2167-4662-af24-69c076a6c907" />


## Method

1. Daily closing prices are converted to log returns, `r_t = ln(P_t / P_{t-1})`.
   Correlating raw prices would make any two stocks that trended the same way look related.
2. The distance between two stocks is `d = √((1 − ρ) / 2)`, where `ρ` is the Pearson correlation of their returns.
   It ranges from 0 (identical movement) to 1 (opposite movement). It is a proper metric, proportional to the Euclidean distance between the standardised return series.
3. `hclust` builds the dendrogram with the chosen linkage method, and `cutree` splits it into *k* groups.
   Ward D, median and centroid linkage assume squared Euclidean distances, so they receive `d²`. All other methods, including Ward D2, receive `d`.
4. NbClust evaluates *k* = 2 … *n* − 1 with the same distance matrix as `hclust`. Each index votes for one *k*.
5. The silhouette width (`cluster::silhouette`) is computed on `d` for every linkage method and measures how well the stocks fit their assigned groups.

<img width="686" height="200" alt="image" src="https://github.com/user-attachments/assets/b31fd9da-b758-4c04-aa8f-2f764d87b10c" />


## Data Sources and Licensing

Historical daily stock quotations were obtained from
[Stooq](https://stooq.pl/).

- **Frequency:** Daily
- **Observation period:** 3 January – 30 December 2022

The analysis covers the following eight S&P 500 companies:

| Ticker | Company |
|---|---|
| AVGO | Broadcom |
| AZO | AutoZone |
| BKNG | Booking Holdings |
| CMG | Chipotle Mexican Grill |
| FICO | Fair Isaac |
| MTD | Mettler-Toledo International |
| NVR | NVR |
| TDG | TransDigm Group |

The original market data are not redistributed
within this repository due to potential redistribution
restrictions.

Instructions for obtaining the required datasets are
available in the [data directory](data/README.md).

Daily log returns, correlation matrices, cluster assignments,
silhouette scores and visualisations are calculated
by the Shiny application.

**Attribution:** Stooq – historical stock quotations.
Own calculations and visualisations based on Stooq data.

## Project structure

```
.
├── app.R
├── data/
│   └── README.md
├── README.md
└── .gitignore
```

The required CSV files must be obtained separately.
See [Data Acquisition Instructions](data/README.md)
before running the application.

## Running locally

Requires R 4.1 or newer.

```r
install.packages(c("shiny", "bslib", "readr", "dplyr", "tidyr",
                   "ggplot2", "NbClust", "cluster", "DT"))
shiny::runApp()
```

Run it from the project folder. In RStudio you can also open `app.R` and click **Run App**.

## Course

Programming in R (Programowanie w R), AGH University of Krakow, Faculty of Management, January 2024

## Author

Wiktor Wójcik
