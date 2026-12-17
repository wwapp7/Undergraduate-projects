![Python](../.github/badges/python.svg)
![NumPy](../.github/badges/numpy.svg)
![R Markdown](../.github/badges/r-markdown.svg)
![Optimization](../.github/badges/optimization.svg)
![Deep Learning](../.github/badges/deep-learning.svg)
![Metaheuristics](../.github/badges/metaheuristics.svg)
![Neural Networks](../.github/badges/neural-networks.svg)

# Computational Intelligence

Projects completed for the **Computational Intelligence** (*Inteligencja obliczeniowa*) course at the AGH University of Krakow, Faculty of Management (Computer Science and Econometrics, 5th semester, January 2025).

| Project | Topic | Methods | Report |
|---|---|---|---|
| [Projekt 1 - Problem komiwojażera](https://github.com/wwapp7/Undergraduate-projects/tree/main/Computational%20intelligence/Projekt%201%20-%20Problem%20komiwoja%C5%BCera) | Travelling Salesman Problem on three TSPLIB instances (48, 76 and 127 cities) | Nearest neighbour, multi-start hill climbing, simulated annealing, tabu search, genetic algorithm (with three crossover modifications), ant colony optimisation, Excel Solver; seeded, reproducible experiment scripts and unit tests | [PDF](Projekt%201%20-%20Problem%20komiwoja%C5%BCera/Problem-komiwojazera.pdf) |
| [Projekt 2 - Sieć neuronowa MNIST](https://github.com/wwapp7/Undergraduate-projects/tree/main/Computational%20intelligence/Projekt%202%20-%20Sie%C4%87%20neuronowa%20MNIST) | Handwritten digit recognition with a neural network written from scratch | Feed-forward network in NumPy, hyperparameter grid (576 trained networks), train / validation / test split, ANOVA of the results | [PDF](Projekt%202%20-%20Sie%C4%87%20neuronowa%20MNIST/Siec-neuronowa-MNIST.pdf) |

## Highlights

- **TSP:** simulated annealing reached the optimum for att48, matched the published TSPLIB reference value for pr76 to the reported precision, and came within 0.01% of the reference value for bier127. Genetic algorithm crossover modifications substantially reduced the median gap, with a variant analysis measuring the individual effect of each modification.
- **TSP reproducibility:** every randomised run has its own fixed seed, so the experiment can be repeated with identical results. Tabu search, nearest neighbour and ant colony optimisation reproduce the original results exactly. A bug in the genetic algorithm's fitness function, which counted the closing edge twice, was fixed and covered by unit tests. Speed-ups that keep the results identical made the slowest algorithms 20–30× faster.
- **MNIST:** a single-hidden-layer network trained with MSE and plain gradient descent reached 95.2% accuracy on the official MNIST test set. The hyperparameter analysis and the choice of the configuration used a separate validation set, and the test set was used only for the final estimate. Training set size, the number of hidden neurons and the activation function had the strongest effect on accuracy. Sigmoid was the most accurate and stable activation function, while ReLU often failed to learn with per-sample updates.

## Tools

- **Python** (NumPy, pandas) for the algorithm implementations and the parallel experiment scripts.
- **unittest** for the tests of tour lengths and crossover operators.
- **R Markdown** (ggplot2, kableExtra) for the analysis, rendered to PDF with XeLaTeX and the Eisvogel template.

Both reports are written in Polish. Each project folder has its own README with details, the folder structure and instructions for running the code and the experiments.

## Course

Computational Intelligence (Inteligencja obliczeniowa), AGH University of Krakow, Faculty of Management, January 2025

## Authors

Katarzyna Wróbel, Mateusz Włoczek, Wiktor Wójcik
