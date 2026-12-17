# Data Availability

Historical stock quotations were obtained from
[Stooq](https://stooq.pl/).

To run the application on real data, obtain daily quotations covering
3 January – 30 December 2022 in accordance with
the provider's terms of use.

Use the following filenames:

| Ticker | Required filename |
|---|---|
| AVGO | `avgo_us_d.csv` |
| AZO | `azo_us_d.csv` |
| BKNG | `bkng_us_d.csv` |
| CMG | `cmg_us_d.csv` |
| FICO | `fico_us_d.csv` |
| MTD | `mtd_us_d.csv` |
| NVR | `nvr_us_d.csv` |
| TDG | `tdg_us_d.csv` |

Place all eight CSV files in this directory.

Once the datasets are available, run the Shiny application
from the project directory.

## Demo data

If any of the files above is missing, the application uses the synthetic
prices in `demo/ceny_demo.csv` instead. They can be regenerated with:

```r
source("data/demo/generuj_dane_demo.R")
```

The demo data are simulated and are not real market quotations.
