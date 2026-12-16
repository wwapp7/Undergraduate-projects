![Python](../../.github/badges/python.svg) ![CustomTkinter](../../.github/badges/customtkinter.svg) ![Matplotlib](../../.github/badges/matplotlib.svg) ![Desktop Applications](../../.github/badges/desktop-applications.svg) ![Exchange Rates](../../.github/badges/exchange-rates.svg) ![NBP API](../../.github/badges/nbp-api.svg) ![Trend Detection](../../.github/badges/trend-detection.svg)

# Currency trend checker

<img width="921" height="631" alt="image" src="https://github.com/user-attachments/assets/c05ca3a2-b05d-473d-aaa6-c2fd32cc7492" />


A Python desktop app that fetches a currency's last 100 exchange rates from the National Bank of Poland (NBP) API. It plots them and checks whether the currency is in an uptrend or a downtrend against PLN.

## How trend detection works

1. Starting from the most recent rate, the program works backwards and finds the successive **peaks and troughs** (local extremes).
2. An **uptrend** means each peak and trough is higher than the one before it. A **downtrend** means each one is lower.
3. The program counts how many consecutive extremes confirm the trend and marks the date the trend started on the chart.
4. A trend is only reported if at least as many peaks and troughs confirm it as the slider is set to (default 4, i.e. two peaks and two troughs).

## Supported currencies

USD, EUR, GBP, CZK, AUD, HUF (average rates from NBP table A).

## Getting started

You need Python 3.9 or newer with tkinter. On Linux you may need to install the `python3-tk` package.

```bash
pip install -r requirements.txt
python main.py
```

The user interface is in Polish.

## Project structure

| File | Contents |
|------|----------|
| `main.py` | GUI (customtkinter) and fetching data from the NBP API |
| `chart.py` | Chart rendering (matplotlib) |
| `trend.py` | Algorithm that finds the peaks, troughs and trend |

## Data source

[NBP Web API](https://api.nbp.pl/en.html), table A of average exchange rates.

## Course

Scripting languages (Języki skryptowe), AGH University of Krakow, Faculty of Management, June 2023

## Author

Wiktor Wójcik
