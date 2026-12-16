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
| [Projekt 1 - Problem komiwojażera](https://github.com/wwapp7/Undergraduate-projects/tree/main/Computational%20intelligence/Projekt%201%20-%20Problem%20komiwoja%C5%BCera) | Travelling Salesman Problem on three TSPLIB instances (48, 76 and 127 cities) | Nearest neighbour, multi-start hill climbing, simulated annealing, tabu search, genetic algorithm (with three crossover modifications), ant colony optimisation, Excel Solver | [PDF](Projekt%201%20-%20Problem%20komiwoja%C5%BCera/Problem-komiwojazera.pdf) |
| [Projekt 2 - Sieć neuronowa MNIST](https://github.com/wwapp7/Undergraduate-projects/tree/main/Computational%20intelligence/Projekt%202%20-%20Sie%C4%87%20neuronowa%20MNIST) | Handwritten digit recognition with a neural network written from scratch | Feed-forward network in NumPy, hyperparameter grid (576 trained networks), ANOVA of the results | [PDF](Projekt%202%20-%20Sie%C4%87%20neuronowa%20MNIST/Siec-neuronowa-MNIST.pdf) |

## Highlights

- **TSP:** simulated annealing found the optimal tours for att48 and pr76 and came within 0.03% of the optimum for bier127. The three genetic-algorithm modifications cut the median gap to the optimum several-fold. A variant analysis measured the effect of each modification on its own.
- **MNIST:** a single-hidden-layer network trained with MSE and plain gradient descent reached 95.9% test accuracy. Training set size explained half of the variance in accuracy.

## Tools

- **Python** (NumPy, pandas) for the algorithm implementations and experiments.
- **R Markdown** (ggplot2, kableExtra) for the analysis, rendered to PDF with XeLaTeX and the Eisvogel template.

Both reports are written in Polish. Each project folder has its own README with details, the folder structure and instructions for running the code.

## Course

Computational Intelligence (Inteligencja obliczeniowa), AGH University of Krakow, Faculty of Management, January 2025

## Authors

Katarzyna Wróbel, Mateusz Włoczek, Wiktor Wójcik
