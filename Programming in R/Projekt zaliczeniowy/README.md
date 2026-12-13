# Time Series Clustering – Shiny App

An interactive R Shiny dashboard that groups stocks by how similarly their prices moved in 2022. It uses hierarchical clustering on the correlation of daily returns, and NbClust to suggest how many groups the data supports.

The app's interface is in Polish.

<!-- SCREENSHOT 1: whole app right after launch (all 8 stocks checked, method "Complete", 3 clusters). Browser window about 1440 px wide. Save as docs/screenshots/dashboard.png -->
![Dashboard](docs/screenshots/dashboard.png)

## Features

- Pick any subset of 8 S&P 500 stocks (at least 4).
- Choose the linkage method: complete, Ward D, Ward D2, single, average, McQuitty, median or centroid.
- **Dendrogram** with branches coloured by cluster.
- **Suggested number of clusters**: 18 NbClust indices each vote for a number of clusters, and the most common answer is highlighted.
- **Cluster quality**: the mean silhouette width of the current partition, from −1 to 1.
- **Cluster table**: each stock's group, 2022 return and annualised volatility.
- **Cluster chart**: prices indexed to 100 on the first trading day of 2022. Stocks in the selected group are coloured and the rest are shown in grey for context.
- Dark theme built with `bslib` (Bootstrap 5).

<!-- SCREENSHOT 2: bottom row of the app (table "Przydział spółek do grup" + chart "Kurs spółek z grupy") with "Grupa 2" selected in the dropdown. Save as docs/screenshots/groups.png -->
![Cluster table and chart](docs/screenshots/groups.png)

## Method

1. Daily closing prices are converted to log returns, `r_t = ln(P_t / P_{t-1})`.
   Correlating raw prices would make any two stocks that trended the same way look related.
2. The distance between two stocks is `(1 − ρ) / 2`, where `ρ` is the Pearson correlation of their returns.
   It ranges from 0 (identical movement) to 1 (opposite movement).
3. `hclust` builds the dendrogram with the chosen linkage method, and `cutree` splits it into *k* groups.
4. NbClust evaluates *k* = 2 … *n* − 1 with the same distance matrix. Each index votes for one *k*.
5. The silhouette width (`cluster::silhouette`) measures how well the stocks fit their assigned groups.

<!-- SCREENSHOT 3 (optional): switch the method to "Ward D2" and set 4 clusters, then take a screenshot of the "Dendrogram" card only. Save as docs/screenshots/dendrogram.png -->
![Dendrogram](docs/screenshots/dendrogram.png)

## Data

The `data/` folder holds daily quotes from 3 January to 30 December 2022 (Stooq CSV format: `Data, Otwarcie, Najwyzszy, Najnizszy, Zamkniecie, Wolumen`) for:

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

These are S&P 500 companies with some of the highest per-share prices at the time. Source: [stooq.pl](https://stooq.pl).

## Project structure

```
.
├── app.R
├── data/
│   ├── avgo_us_d.csv
│   └── ...
├── README.md
└── .gitignore
```

## Running locally

Requires R 4.1 or newer.

```r
install.packages(c("shiny", "bslib", "readr", "dplyr", "tidyr",
                   "ggplot2", "NbClust", "DT"))
shiny::runApp()
```

Run it from the project folder. In RStudio you can also open `app.R` and click **Run App**.

## Author

Wiktor Wójcik
