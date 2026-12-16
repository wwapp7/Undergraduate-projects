![Python](../../.github/badges/python.svg) ![R Markdown](../../.github/badges/r-markdown.svg) ![Optimization](../../.github/badges/optimization.svg) ![Travelling Salesman Problem](../../.github/badges/travelling-salesman-problem.svg) ![Metaheuristics](../../.github/badges/metaheuristics.svg) ![Algorithm Benchmarking](../../.github/badges/algorithm-benchmarking.svg)

# Travelling Salesman Problem – Comparison of Optimisation Algorithms

[View the full PDF report](Problem-komiwojazera.pdf)

A comparison of seven heuristics and metaheuristics for the symmetric Travelling Salesman Problem on three classic TSPLIB instances. Every algorithm was run over a grid of its parameters, and all saved tours were re-verified against the distance matrices. Solution quality is measured as the gap to the known optimum.

## Instances

| Cities | TSPLIB instance | Optimal tour length |
|---|---|---|
| 48 | att48 | 10 628 |
| 76 | pr76 | 108 159 |
| 127 | bier127 | 118 282 |

## Data Sources and Licensing

The benchmark instances originate from
[TSPLIB](https://comopt.ifi.uni-heidelberg.de/software/TSPLIB95/),
maintained at Heidelberg University.

The following symmetric TSP instances are used:

- `att48` – 48 cities
- `pr76` – 76 cities
- `bier127` – 127 cities

The benchmark distance matrices are not redistributed
within this repository due to unconfirmed redistribution rights.

Instructions for obtaining and preparing the benchmark
data are available in the [data directory](data/README.md).

The results stored in `wyniki/` were generated as part
of the authors' computational experiments.

**Reference:** Reinelt, G. (1991). TSPLIB – A Traveling
Salesman Problem Library. ORSA Journal on Computing,
3(4), 376–384.

## Algorithms

| Algorithm | File | Parameters studied |
|---|---|---|
| Excel Solver (evolutionary) | – | starting tour |
| Nearest neighbour | `algorytmy/nn.py` | starting city (all cities tested) |
| Multi-start hill climbing | `algorytmy/wspinaczka.py` | move type (swap / insert / invert), number of starts, iterations |
| Simulated annealing | `algorytmy/wyzarzanie.py` | move type, initial temperature, cooling rate, neighbours per iteration, starting tour |
| Tabu search | `algorytmy/tabu.py` | move type, tabu list length, stopping criterion, starting tour |
| Genetic algorithm | `algorytmy/genetyczny.py` | generations, population size, mutation probability, selection (tournament / roulette), crossover (PMX / OX) |
| Genetic algorithm with modifications | `algorytmy/genetyczny_z_modyfikacjami.py`, `algorytmy/genetyczny_warianty.py` | three crossover modifications (see below) |
| Ant colony optimisation | `algorytmy/mrowkowy.py` | number of ants, iterations, evaporation rate ρ |

## Best results (gap to the optimum)

| Algorithm | 48 cities | 76 cities | 127 cities |
|---|---|---|---|
| Excel Solver | 0.24% | 1.28% | 14.92% |
| Nearest neighbour | 13.02% | 21.04% | 13.26% |
| Multi-start hill climbing | 0.09% | 0.32% | 3.22% |
| **Simulated annealing** | **0.00%** | **0.00%** | **0.03%** |
| Tabu search | 0.00% | 0.95% | 0.39% |
| Genetic algorithm (basic version) | 2.69% | 5.35% | 5.84% |
| GA with all modifications (parameter sweep)¹ | 0.40% | 0.41% | – |
| Ant colony optimisation | 4.03% | 8.64% | 11.88% |
| GA with all modifications (variant analysis, small budget) | 3.78% | 5.66% | 7.12% |

¹ Recorded lengths, which are upper bounds (see *Notes on the data*). The parameter sweep covered only 48 and 76 cities.

Main conclusions:

- The **move type** mattered most for the local-search methods: *invert* (a 2-opt-like segment reversal) was clearly the best and *swap* the worst.
- **Simulated annealing** reached the optimum for att48 and pr76, but only with slow cooling and many neighbours per iteration, which made the runs long.
- **Ant colony optimisation** depended strongly on the evaporation rate ρ. The initial pheromone (1) is orders of magnitude larger than a single deposit Q/L. With low ρ, the colony keeps sampling tours almost only by distance for over 100 iterations, while with ρ ≥ 0.5 it starts learning within a few iterations. The simple variant used here (α = β = 1, no elitist ants, no local search) stayed well behind the local-search methods.
- The **basic genetic algorithm** started mostly from nearest-neighbour tours and almost never improved on them. It had no elitism, and its crossover destroyed good sub-tours.

## Genetic algorithm modifications

The weak point of the basic genetic algorithm was its crossover, so three modifications of this step were studied:

1. **Parent reversal (M1):** after selection, each parent is reversed with probability 50%.
2. **City synchronisation (M2):** after drawing the crossover segment [a, b], the first parent is rotated until both parents have the same city at position b + 1.
3. **Repeated crossover (M3):** if neither child beats the better parent, crossover is repeated (up to a limit), and the two best children of all those created are returned.

Two complementary studies were run:

- a **variant analysis** (`genetyczny_warianty.py`), which compares the version without modifications, each modification alone and all three combined. It uses fixed parameters (population 100, 1 000 generations, tournament selection, both crossovers, a limit of 5 crossover attempts) on all three instances, with 10 seeded repetitions;
- a **parameter sweep** of the algorithm with all three modifications (`genetyczny_z_modyfikacjami.py`), run over a full parameter grid for 48 and 76 cities. In this implementation synchronisation is applied only in PMX, and the limit is 10 attempts.

Median gap to the optimum in the variant analysis:

| Crossover | Variant | 48 cities | 76 cities | 127 cities | Relative run time |
|---|---|---|---|---|---|
| OX | baseline | 82.6% | 159.0% | 163.7% | 1.0× |
| OX | 1. parent reversal | 86.9% | 163.8% | 170.5% | 1.0× |
| OX | 2. city synchronisation | 99.4% | 172.4% | 176.8% | 1.1× |
| OX | 3. repeated crossover | **4.0%** | **7.9%** | 16.8% | 4.1× |
| OX | all three | 11.6% | 38.1% | 52.2% | 4.5× |
| PMX | baseline | 39.8% | 70.3% | 94.5% | 1.0× |
| PMX | 1. parent reversal | 44.4% | 83.2% | 120.7% | 1.1× |
| PMX | 2. city synchronisation | 18.1% | 53.2% | 78.2% | 1.1× |
| PMX | 3. repeated crossover | 28.2% | 56.8% | 86.8% | 4.2× |
| PMX | all three | 5.4% | 11.1% | **10.7%** | 5.7× |

- **Repeated crossover** was the most effective single modification. It works as strong selection pressure at the offspring level, but it costs about 4× more run time.
- **City synchronisation** helped PMX, which places cities by position, but hurt OX, which preserves relative order.
- **Parent reversal** on its own did not help: in the symmetric TSP a reversed tour has the same length.
- **With PMX, the modifications complemented each other:** all three together beat every single modification by a wide margin. With OX, repeated crossover alone was best, because the other two modifications hurt this operator.

## Notes on the data

- **GA fitness function:** in `genetyczny.py` and `genetyczny_z_modyfikacjami.py` the fitness function counts the closing edge (last city → first city) twice. The scripts are kept exactly as they were run. For the basic version, tour lengths were recomputed from the saved tours (`odleglosc`), and the recorded value is kept in `odleglosc_zapisana`. The parameter sweep did not save tours, so its recorded lengths are upper bounds. `genetyczny_warianty.py` uses the correct tour length.
- **Ant colony optimisation:** `mrowkowy.py` uses NumPy throughout. The heuristic information 1/d is computed once, the pheromone × heuristic weights once per iteration, and the next city is drawn with `random.choices()`. Tour lengths and pheromone evaporation and deposit are vectorised, and the deposit includes the closing edge of each tour. Pheromone starts at 1 and Q = 1. The grid was run with 3 seeded repetitions per combination.
- **Simulated annealing (48 cities):** 63 runs have a recorded length but no saved tour, so they could not be verified.
- **Run times** were measured on different laptops under different conditions and should be treated as indicative only.

## Repository structure

```
Projekt 1 - Problem komiwojażera/
├── Problem-komiwojazera.Rmd          # analysis report (R Markdown → PDF)
├── Problem-komiwojazera.pdf          # rendered report
├── wciecia.lua                       # Pandoc filter: paragraph indentation
├── requirements.txt
├── algorytmy/
│   ├── nn.py                         # nearest neighbour
│   ├── wspinaczka.py                 # multi-start hill climbing
│   ├── wyzarzanie.py                 # simulated annealing
│   ├── tabu.py                       # tabu search
│   ├── genetyczny.py                 # genetic algorithm (basic version)
│   ├── genetyczny_z_modyfikacjami.py # GA with all three modifications (parameter sweep)
│   ├── genetyczny_warianty.py        # GA with switchable modifications (variant analysis)
│   └── mrowkowy.py                   # ant colony optimisation
├── data/
│   ├── Dane_TSP_48.xlsx              # distance matrices
│   ├── Dane_TSP_76.xlsx
│   └── Dane_TSP_127.xlsx
├── wyniki/                           # results of all runs (CSV)
│   ├── solver.csv
│   ├── nn.csv
│   ├── wspinaczka.csv
│   ├── wyzarzanie.csv
│   ├── tabu.csv
│   ├── GA_podstawowy.csv
│   ├── GA_modyfikacje_warianty.csv
│   ├── GA_modyfikacje_siatka.csv
│   └── mrowkowy.csv
└── img/logo_agh.png                  # title-page logo
```

Each results file contains the parameters of a run, the tour length (`odleglosc`), the run time and, where available, the tour itself (`trasa`, 1-indexed cities). The column `trasa_zgodna` shows whether the recomputed tour length matches the recorded one.

## Running the code

Each file in `algorytmy/` implements one algorithm as a function, together with a `wczytaj_dane()` helper that reads a distance matrix. For example:

```bash
pip install -r requirements.txt
cd algorytmy
```

```python
from mrowkowy import wczytaj_dane, algorytm_mrowkowy

odleglosci = wczytaj_dane("../data/Dane_TSP_48.xlsx")
dlugosc, trasa, czas = algorytm_mrowkowy(odleglosci, liczba_mrowek=100, liczba_iteracji=100, rho=0.5)
```

## Rendering the report

The report needs R with the packages `rmarkdown`, `knitr`, `dplyr`, `tidyr`, `readr`, `readxl`, `ggplot2`, `kableExtra`, `scales`, `patchwork`, `forcats` and `stringr`. It also needs XeLaTeX with the [Eisvogel](https://github.com/Wandmalfarbe/pandoc-latex-template) Pandoc template and the Times New Roman font.

```r
rmarkdown::render("Problem-komiwojazera.Rmd")
```
## Course

Computational Intelligence (Inteligencja obliczeniowa), AGH University of Krakow, Faculty of Management, January 2025

## Authors

Katarzyna Wróbel, Mateusz Włoczek, Wiktor Wójcik
