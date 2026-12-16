![Python](../../.github/badges/python.svg) ![NumPy](../../.github/badges/numpy.svg) ![R Markdown](../../.github/badges/r-markdown.svg) ![Deep Learning](../../.github/badges/deep-learning.svg) ![Neural Networks](../../.github/badges/neural-networks.svg) ![Image Classification](../../.github/badges/image-classification.svg) ![MNIST](../../.github/badges/mnist.svg)

# Handwritten Digit Recognition – Neural Network on MNIST

[View the full PDF report](Siec-neuronowa-MNIST.pdf)

A study of how the hyperparameters of a simple feed-forward neural network, written from scratch in NumPy, affect its accuracy in recognising handwritten digits from the MNIST dataset. A total of 576 networks were trained, and their results were analysed in an R Markdown report.

## Network

The network is implemented without any deep-learning framework:

| Component | Setting |
|---|---|
| Input layer | 784 neurons (one per pixel, scaled to [0, 1]) |
| Hidden layer | 1 layer, 10 / 20 / 30 / 50 neurons, ReLU / sigmoid / tanh |
| Output layer | 10 neurons, tanh (predicted digit = neuron with the highest output) |
| Loss | Mean squared error (instead of the usual softmax + cross-entropy) |
| Training | Per-sample gradient descent, learning rate 0.1 |
| Metric | Accuracy on the test set |

## Experiment

All combinations of the parameters below were tested, and each combination was repeated three times (192 configurations × 3 = 576 networks):

| Parameter | Values |
|---|---|
| Training set size (class-balanced) | 1 000, 10 000, 28 000, 56 000 |
| Hidden neurons | 10, 20, 30, 50 |
| Epochs | 10, 20, 30, 50 |
| Hidden activation | ReLU, sigmoid, tanh |

## Key findings

- **The best configuration** (28 000 training examples, 50 neurons, 30 epochs, ReLU) reached **95.89%** mean test accuracy. This is comparable to the simple fully connected networks reported in the literature (92–97.65%), despite using MSE and plain gradient descent.
- **Training set size** was by far the most important factor, explaining about 50% of the variance in accuracy (η²). It was followed by the number of hidden neurons (14%) and the number of epochs (4%).
- **10 hidden neurons** were a bottleneck. Accuracy improved steadily up to 50 neurons.
- **The best activation function depended on the other parameters.** ReLU won most configurations for medium-sized training sets, but it became unstable with 56 000 examples: with per-sample updates and a fixed learning rate of 0.1, its mean accuracy dropped from 92.8% to 84.7%. Sigmoid learned more slowly but was the most stable, and it was the best choice for the largest training set.

## Repository structure

```
Projekt 2 - Sieć neuronowa MNIST/
├── Siec-neuronowa-MNIST.Rmd     # analysis report (R Markdown → PDF)
├── Siec-neuronowa-MNIST.pdf     # rendered report
├── siec_neuronowa.py            # network implementation (NumPy)
├── wciecia.lua                  # Pandoc filter: paragraph indentation
├── requirements.txt
├── img/logo_agh.png             # title-page logo
└── wyniki/
    └── SiecNeuronowa_wyniki.csv # results of all 576 trained networks
```

### Results file columns

| Column | Description |
|---|---|
| `powtorzenie` | repetition number (1–3) |
| `liczba_danych_treningowych` | training set size |
| `liczba_warstw_ukrytych` | number of hidden layers (always 1) |
| `liczba_neuronow` | neurons in the hidden layer |
| `liczba_epok` | number of epochs |
| `funkcja_aktywacji` | hidden-layer activation (`relu`, `sigmoid`, `tanh`) |
| `dokladnosc` | test-set accuracy in % |

## Running the network

The dataset is not included in the repository (≈55 MB). Download `mnist-original.mat` from [Kaggle – MNIST original](https://www.kaggle.com/datasets/avnishnish/mnist-original) and place it next to `siec_neuronowa.py`.

```bash
pip install -r requirements.txt
python siec_neuronowa.py
```

The script trains a single example configuration (50 hidden neurons, tanh, 30 epochs) and prints the test-set accuracy. To reproduce other configurations, change the layer sizes, activation functions, number of epochs and training-set fraction at the bottom of the file. Training uses per-sample updates in pure NumPy, so larger configurations take a long time.

## Rendering the report

The report is written in R Markdown and rendered to PDF with XeLaTeX and the [Eisvogel](https://github.com/Wandmalfarbe/pandoc-latex-template) Pandoc template. You need the following:

- R with the packages `rmarkdown`, `knitr`, `dplyr`, `tidyr`, `readr`, `ggplot2`, `kableExtra`, `scales`, `patchwork` and `forcats`;
- a LaTeX distribution with XeLaTeX and `eisvogel.latex` installed in Pandoc's templates directory;
- the Times New Roman font.

```r
rmarkdown::render("Siec-neuronowa-MNIST.Rmd")
```

## Course 

Computational Intelligence (Inteligencja obliczeniowa), AGH University of Krakow, Faculty of Management, January 2025

## Authors

Katarzyna Wróbel, Mateusz Włoczek, Wiktor Wójcik
