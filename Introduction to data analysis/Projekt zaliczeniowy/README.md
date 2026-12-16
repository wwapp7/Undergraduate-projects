![R Markdown](../../.github/badges/r-markdown.svg) ![Economic Analysis](../../.github/badges/economic-analysis.svg) ![Exploratory Data Analysis](../../.github/badges/exploratory-data-analysis.svg) ![Financial Crisis](../../.github/badges/financial-crisis.svg)

# Impact of the 2008–2009 financial crisis on selected countries

[View the full interactive HTML report](https://wwapp7.github.io/Undergraduate-projects/Introduction%20to%20data%20analysis/Projekt%20zaliczeniowy/Wplyw-kryzysu-z-lat-2008-2009.html)

A data analysis project in R Markdown. It compares GDP per capita, unemployment, foreign direct investment and income inequality in 2007 (before the crisis) and 2010 (after its sharpest phase), and checks whether the impact of the crisis depended on a country's level of economic development.

The report is written in Polish.

## Research questions

1. How did GDP per capita, unemployment, foreign direct investment and the Gini coefficient change between 2007 and 2010?
2. Did the impact of the crisis differ between less, moderately and highly developed economies?
3. Is it more meaningful to compare countries by continent or by level of development?

## Key findings

- **Highly developed economies were hit the hardest**: GDP per capita fell and unemployment rose in most of them.
- **Less developed economies** saw their GDP per capita grow over the same period, while unemployment did not change systematically.
- **Foreign direct investment** (as % of GDP) fell in all groups, most clearly in moderately and highly developed economies.
- Changes in GDP per capita and in unemployment are strongly negatively correlated, in line with Okun's law.
- Gapminder's Gini coefficient is largely interpolated, so it cannot show the short-term impact of the crisis on inequality.

## Methods

- Data cleaning: harmonising country names between datasets, parsing Gapminder's number formats (`k` suffix, typographic minus sign)
- Descriptive statistics, coefficient of variation and interquartile range by group
- Classification of countries by GDP per capita
- Paired Wilcoxon signed-rank tests for 2007 vs 2010 changes
- Spearman rank correlation

## Data Sources and Licensing

The socioeconomic indicators used in this project were
obtained from [Gapminder](https://www.gapminder.org/data/).

The analysis compares observations from 2007 and 2010.

| Indicator | Data file |
|---|---|
| GDP per capita, inflation-adjusted USD | `gdppercapita_us_inflation_adjusted.csv` |
| Unemployment rate, age 15+ | `aged_15plus_unemployment_rate_percent.csv` |
| Foreign direct investment, net inflows (% of GDP) | `foreign_direct_investment_net_inflows_percent_of_gdp.csv` |
| Gini coefficient | `gini_2100.csv` |

Country and continent classifications are obtained from
the [gapminder R package](https://cran.r-project.org/package=gapminder)
developed by Jennifer Bryan.

Gapminder data remain subject to the applicable licenses
and attribution requirements of their original data providers.

**Attribution:** Free data from Gapminder.
Own calculations and visualisations based on Gapminder data.

Additional information:

- [Gapminder data and attribution](https://www.gapminder.org/data/)
- [Gapminder data documentation](https://www.gapminder.org/data/documentation/)
- [Gini coefficient methodology](https://www.gapminder.org/data/documentation/gini/)

## Running the report

Install the required packages:

```r
install.packages(c("gapminder", "dplyr", "tidyr", "readr", "ggplot2", "psych",
                   "knitr", "kableExtra", "rmdformats", "svglite"))
```

Then open `Wplyw-kryzysu-z-lat-2008-2009.Rmd` in RStudio and click **Knit**, or run:

```r
rmarkdown::render("Wplyw-kryzysu-z-lat-2008-2009.Rmd")
```

The rendered report is an HTML page with a light and dark mode, collapsible code and a table of contents.

## Course

Introduction to data analysis (Wstęp do analizy danych), AGH University of Krakow, Faculty of Management, December 2023

## Author

Wiktor Wójcik
