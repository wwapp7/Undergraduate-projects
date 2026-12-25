![Python](../../.github/badges/python.svg) ![R Markdown](../../.github/badges/r-markdown.svg) ![Optimization](../../.github/badges/optimization.svg) ![Travelling Salesman Problem](../../.github/badges/travelling-salesman-problem.svg) ![Metaheuristics](../../.github/badges/metaheuristics.svg) ![Algorithm Benchmarking](../../.github/badges/algorithm-benchmarking.svg) ![13 Tests Passed](../../.github/badges/13-tests-passed.svg) [![CI](https://github.com/wwapp7/Undergraduate-projects/actions/workflows/tsp.yml/badge.svg?branch=main)](https://github.com/wwapp7/Undergraduate-projects/actions/workflows/tsp.yml)

# Travelling Salesman Problem – Comparison of Optimisation Algorithms

[View the full PDF report](Problem-komiwojazera.pdf)

A comparison of seven heuristics and metaheuristics for the symmetric Travelling Salesman Problem on three classic TSPLIB instances. Every algorithm was run over a grid of its parameters, and all saved tours were re-verified against the distance matrices. Every randomised run uses its own fixed seed, so the whole experiment (except Excel Solver) can be reproduced exactly with the scripts in `algorytmy/`. Solution quality is measured as the percentage gap to the published TSPLIB reference optimal tour length.

## My contribution

- Implemented tabu search and the basic genetic algorithm (without modifications), and described their results
- Fixed the fitness function, which counted the last edge of the route twice
- Prepared the final report in R Markdown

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

The benchmark distance matrices are not redistributed
within this repository due to unconfirmed redistribution rights.

The required matrices can be generated automatically using
the provided `data/przygotuj_dane.py` script.

See [Data Acquisition and Preparation](data/README.md)
for detailed instructions.

For `pr76` and `bier127`, Euclidean distances are not rounded
to integers in order to reproduce the original experiment.
Therefore, the published TSPLIB optimal tour lengths are
used as reference values rather than guaranteed exact optima
for these distance matrices.

The results stored in `wyniki/` were generated as part
of the authors' computational experiments.

**Reference:** Reinelt, G. (1991). TSPLIB – A Traveling
Salesman Problem Library. *ORSA Journal on Computing*,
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

## Best Results (Gap to the TSPLIB Reference Value)

<img width="691" height="412" alt="Comparison of TSP optimisation algorithms" src="https://github.com/user-attachments/assets/24762273-80e2-4a80-8e26-098baa6ca684" />

*Best and median percentage gaps from reference optimal tour lengths across three TSPLIB instances. Lower values indicate better performance.*


| Algorithm | 48 cities | 76 cities | 127 cities |
|---|---|---|---|
| Excel Solver | 0.24% | 1.28% | 14.92% |
| Nearest neighbour | 13.02% | 21.04% | 13.26% |
| Multi-start hill climbing | 0.00% | 0.60% | 3.37% |
| **Simulated annealing** | **0.00%** | **0.00%** | **0.01%** |
| Tabu search | 0.00% | 0.95% | 0.39% |
| Genetic algorithm (basic version) | 6.04% | 16.55% | 14.72% |
| GA with all modifications (parameter sweep)¹ | 0.09% | 0.00% | – |
| Ant colony optimisation | 4.03% | 8.64% | 11.88% |
| GA with all modifications (variant analysis, small budget) | 3.78% | 5.66% | 7.12% |

¹ The parameter sweep covered only 48 and 76 cities.

Main conclusions:

- The **move type** mattered most for the local-search methods: *invert* (a 2-opt-like segment reversal) was clearly the best and *swap* the worst.
- **Simulated annealing** reached the optimum for att48 and matched the published TSPLIB reference value for pr76 to the reported precision.
- **Ant colony optimisation** depended strongly on the evaporation rate ρ. The initial pheromone (1) is orders of magnitude larger than a single deposit Q/L. With low ρ, the colony keeps sampling tours almost only by distance for over 100 iterations, while with ρ ≥ 0.5 it starts learning within a few iterations. The simple variant used here (α = β = 1, no elitist ants, no local search) stayed well behind the local-search methods.
- The **basic genetic algorithm** (random initial population) performed worst: the median gap was 150–300%, and even its best runs were only on a par with nearest neighbour. It had no elitism, roulette selection exerted almost no selection pressure, and its crossover destroyed good sub-tours.

## Genetic algorithm modifications

The weak point of the basic genetic algorithm was its crossover, so three modifications of this step were studied:

1. **Parent reversal (M1):** after selection, each parent is reversed with probability 50%.
2. **City synchronisation (M2):** after drawing the crossover segment [a, b], the first parent is rotated until both parents have the same city at position b + 1.
3. **Repeated crossover (M3):** if neither child beats the better parent, crossover is repeated (up to a limit), and the two best children of all those created are returned.

Two complementary studies were run:

- a **variant analysis** (`genetyczny_warianty.py`), which compares the version without modifications, each modification alone and all three combined. It uses fixed parameters (population 100, 1 000 generations, tournament selection, both crossovers, a limit of 5 crossover attempts) on all three instances, with 10 seeded repetitions;
- a **parameter sweep** of the algorithm with all three modifications (`genetyczny_z_modyfikacjami.py`), run over a full parameter grid for 48 and 76 cities. In this implementation synchronisation is applied only in PMX, and the limit is 10 attempts.

<img width="700" height="438" alt="Impact of genetic algorithm crossover modifications" src="https://github.com/user-attachments/assets/0a335c4a-36c3-4de6-ba7e-5487d7d92a8e" />

*Distribution of percentage gaps for individual and combined crossover modifications using OX and PMX operators across three TSPLIB instances.*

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

## Reproducibility

- **Seeds:** every run of a randomised algorithm has its own seed derived from its parameters, so results do not depend on the order of runs or the number of processes. Starting tours for tabu search and simulated annealing are stored in `algorytmy/trasy_startowe.py`.
- **Exact reproduction of the original runs:** nearest neighbour (251/251 runs), ant colony optimisation (576/576) and tabu search (480/480) give exactly the same tour lengths and tours as the original experiment. This was verified when the experiment was re-run: with `--od-nowa`, the scripts move the previous results to `wyniki/archiwum/` and compare the new results with them.
- **Re-run experiments:** the original hill climbing, simulated annealing and genetic algorithm runs were not seeded, so these grids were re-run with fixed seeds (3 repetitions per combination; 1 for the GA parameter sweep). Simulated annealing uses the original starting tours, including one recovered from the original results. Hill climbing and simulated annealing results are statistically consistent with the original ones. The basic GA results differ substantially, because the original runs partly started from nearest-neighbour tours, while the code in this repository starts from a random population.
- **GA fitness fix:** the original `genetyczny.py` and `genetyczny_z_modyfikacjami.py` counted the closing edge of a tour twice. This was fixed before the re-run, and `tests/test_genetyczny.py` checks the tour length. The original code and results are available in the repository history.
- **Speed-ups without changing results:** the distance matrix is read from plain Python lists instead of a pandas DataFrame, and the GA crossover operators use sets instead of list scans. With the same seed, the optimised code returns exactly the same tours as the original logic, which the unit tests verify. Hill climbing, simulated annealing and tabu search run 20–30× faster, and the GA 3–14× faster.
- **Ant colony optimisation:** `mrowkowy.py` uses NumPy throughout. The heuristic information 1/d is computed once, the pheromone × heuristic weights once per iteration, and the next city is drawn with `random.choices()`. Tour lengths and pheromone evaporation and deposit are vectorised, and the deposit includes the closing edge of each tour. Pheromone starts at 1 and Q = 1.
- **Run times** were measured with several runs in parallel, and Excel Solver and the GA variant analysis were run on other computers, so they should be treated as indicative only.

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
│   ├── mrowkowy.py                   # ant colony optimisation
│   ├── trasy_startowe.py             # starting tours for tabu search and simulated annealing
│   ├── wspolne.py                    # shared code of the experiment scripts
│   ├── eksperyment_*.py              # one experiment script per algorithm
│   └── uruchom_wszystko.py           # runs all experiment scripts one after another
├── tests/                            # unit tests (unittest)
├── data/
│   ├── README.md                     # how to obtain and prepare the distance matrices
│   └── przygotuj_dane.py             # downloads TSPLIB instances and generates the matrices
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

Each results file contains the parameters of a run, its seed (`ziarno`) for randomised algorithms, the tour length (`odleglosc`), the run time and the tour itself (`trasa`, 1-indexed cities). The column `trasa_zgodna` shows whether the recomputed tour length matches the recorded one.

## Running the Code

Run the following commands from the project directory to install dependencies and generate the required distance matrices.

See [Data Acquisition and Preparation](data/README.md) for further details.

```bash
python3 -m pip install -r requirements.txt
python3 data/przygotuj_dane.py
```

Each experiment script runs the full parameter grid of one algorithm in parallel and writes its CSV file to `wyniki/`. Results are appended as they come in, so an interrupted script resumes where it stopped. Each script accepts two options:

- `--procesy N` sets the number of processes. The default is all cores but one.
- `--od-nowa` moves the existing results to `wyniki/archiwum/` and starts from scratch.

```bash
python3 algorytmy/eksperyment_nn.py --od-nowa
python3 algorytmy/eksperyment_mrowkowy.py --od-nowa
python3 algorytmy/eksperyment_wspinaczka.py
python3 algorytmy/eksperyment_tabu.py
python3 algorytmy/eksperyment_wyzarzanie.py
python3 algorytmy/eksperyment_ga.py
```

`python3 algorytmy/uruchom_wszystko.py` runs all of them one after another with the same options. On a 12-core laptop the whole experiment takes about 6–7 hours, mostly for the genetic algorithm and the slow-cooling simulated annealing runs.

Each algorithm can also be used on its own, for example:

```python
import sys
sys.path.insert(0, "algorytmy")
from mrowkowy import wczytaj_dane, algorytm_mrowkowy

odleglosci = wczytaj_dane("data/Dane_TSP_48.xlsx")
dlugosc, trasa, czas = algorytm_mrowkowy(odleglosci, liczba_mrowek=100, liczba_iteracji=100, rho=0.5)
```

## Unit Testing and Continuous Integration

The project includes 13 automated unit tests implemented using
Python's built-in `unittest` framework.

The tests cover:

- Distance matrix consistency
- Tour length calculations
- Reproducibility with fixed random seeds
- Validation of initial tours
- Reproduction of Tabu Search results
- OX and PMX crossover operators, including modified variants
- Roulette wheel selection

| Metric | Result |
| :--- | ---: |
| Total tests | 13 |
| Passed | 13 |
| Failed | 0 |
| Skipped | 0 |
| Pass rate | 100% |

### Running tests locally

To run all tests from the project directory:

```bash
python3 -m unittest discover -s tests -v
```

### Continuous Integration

GitHub Actions automates the testing process by:

- Configuring the Python environment.
- Installing the required dependencies.
- Preparing the TSPLIB distance matrices.
- Executing the unit test suite.

The workflow runs automatically when changes affecting
the project are pushed to the main branch or submitted
through a pull request targeting the main branch.
It can also be triggered manually.

[View CI workflow and test results](https://github.com/wwapp7/Undergraduate-projects/actions/workflows/tsp.yml)

## Rendering the report

The report needs R with the packages `rmarkdown`, `knitr`, `dplyr`, `tidyr`, `readr`, `readxl`, `ggplot2`, `kableExtra`, `scales`, `patchwork`, `forcats` and `stringr`. It also needs XeLaTeX with the [Eisvogel](https://github.com/Wandmalfarbe/pandoc-latex-template) Pandoc template and the Times New Roman font.

```r
rmarkdown::render("Problem-komiwojazera.Rmd")
```
## Course

Computational Intelligence (Inteligencja obliczeniowa), AGH University of Krakow, Faculty of Management, January 2025

## Authors

Katarzyna Wróbel, Mateusz Włoczek, Wiktor Wójcik
