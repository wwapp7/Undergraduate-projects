![Python](../../.github/badges/python.svg) ![NumPy](../../.github/badges/numpy.svg) ![R Markdown](../../.github/badges/r-markdown.svg) ![Deep Learning](../../.github/badges/deep-learning.svg) ![Neural Networks](../../.github/badges/neural-networks.svg) ![Image Classification](../../.github/badges/image-classification.svg) ![MNIST](../../.github/badges/mnist.svg) ![14 Tests Passed](../../.github/badges/14-tests-passed.svg) [![CI](https://github.com/wwapp7/Undergraduate-projects/actions/workflows/mnist.yml/badge.svg?branch=main)](https://github.com/wwapp7/Undergraduate-projects/actions/workflows/mnist.yml)

# Handwritten Digit Recognition – Neural Network on MNIST

[View the full PDF report](Siec-neuronowa-MNIST.pdf)

A study of how the hyperparameters of a simple feed-forward neural network, written from scratch in NumPy, affect its accuracy in recognising handwritten digits from the MNIST dataset. A total of 576 networks were trained, and their results were analysed in an R Markdown report.

## My contribution

- Wrote all of the code, including the neural network implemented from scratch in NumPy and the training experiment
- Wrote the descriptions (except for the literature review) and visualised the results
- Prepared the final report in R Markdown

## Network

The network is implemented without any deep-learning framework:

| Component | Setting |
|---|---|
| Input layer | 784 neurons (one per pixel, scaled to [0, 1]) |
| Hidden layer | 1 layer, 10 / 20 / 30 / 50 neurons, ReLU / sigmoid / tanh |
| Output layer | 10 neurons, tanh (predicted digit = neuron with the highest output) |
| Loss | Mean squared error (instead of the usual softmax + cross-entropy) |
| Training | Per-sample gradient descent, learning rate 0.1 |
| Metric | Accuracy: validation set for the analysis and model selection, official MNIST test set for the final estimate |

## Experiment

The data were split into three disjoint parts:

- **test set:** the official MNIST test set (10 000 images), the same for all networks;
- **validation set:** 4 000 images (400 per digit) taken from the official training part;
- **training sets:** drawn from the remaining 56 000 images, keeping the class proportions.

The analysis of hyperparameter effects and the selection of the best configuration are based exclusively on validation accuracy. Test accuracy was recorded for each trained network but was not used for hyperparameter selection.

The final reported test accuracy corresponds to the configuration selected on the validation set. All combinations of the parameters below were tested, and each combination was repeated three times with fixed seeds (192 configurations × 3 = 576 networks):

| Parameter | Values |
|---|---|
| Training set size | 1 000, 10 000, 28 000, 56 000 |
| Hidden neurons | 10, 20, 30, 50 |
| Epochs | 10, 20, 30, 50 |
| Hidden activation | ReLU, sigmoid, tanh |

## Key findings

<img width="688" height="649" alt="Average validation accuracy (across three repetitions) for all parameter combinations" src="https://github.com/user-attachments/assets/a7d08538-4178-4d66-b1e7-ff7cccbfe27a" />


- **The best configuration** on the validation set (56 000 training examples, 50 neurons, 50 epochs, sigmoid) reached **95.3%** mean validation accuracy and **95.2%** mean test accuracy. This is comparable to the simple fully connected networks reported in the literature (92–97.65%), despite using MSE and plain gradient descent.
- **Training set size** was the most important factor, explaining about 30% of the variance in validation accuracy (η²). It was followed by the number of hidden neurons (20%) and the activation function (20%). The number of epochs explained only 2%, but more epochs reduced the number of failed runs.
- **10 hidden neurons** were a bottleneck. Accuracy improved steadily up to 50 neurons.
- **Sigmoid was the best activation function** in all 64 combinations of training set size, neurons and epochs, and it gave the most repeatable results. ReLU was the least stable: with per-sample updates and a fixed learning rate of 0.1, many ReLU networks failed to learn, especially with 10 hidden neurons. Tanh was in between.

## Repository structure

```
Projekt 2 - Sieć neuronowa MNIST/
├── data/
│   └── README.md                # how to obtain needed data
├── Siec-neuronowa-MNIST.Rmd     # analysis report (R Markdown → PDF)
├── Siec-neuronowa-MNIST.pdf     # rendered report
├── siec_neuronowa.py            # network implementation and data split (NumPy)
├── eksperyment_mnist.py         # trains all 576 networks in parallel
├── tests/
│   └── test_siec.py             # unit tests (unittest)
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
| `ziarno` | random seed of the run |
| `liczba_danych_treningowych` | training set size |
| `liczba_warstw_ukrytych` | number of hidden layers (always 1) |
| `liczba_neuronow` | neurons in the hidden layer |
| `liczba_epok` | number of epochs |
| `funkcja_aktywacji` | hidden-layer activation (`relu`, `sigmoid`, `tanh`) |
| `dokladnosc_walidacyjna` | validation-set accuracy in % |
| `dokladnosc_testowa` | test-set accuracy in % |
| `czas_s` | training and evaluation time in seconds |

## Data Sources and Licensing

The project uses the MNIST Database of Handwritten Digits,
originally developed by Yann LeCun, Corinna Cortes and
Christopher J. C. Burges.

- **Dataset:** MNIST
- **Download:** [MNIST original – Kaggle](https://www.kaggle.com/datasets/avnishnish/mnist-original)
- **Original dataset license:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)

The dataset is not redistributed within this repository. It can be downloaded automatically from OpenML or obtained manually using the instructions in `data/README.md`.

The results stored in `wyniki/SiecNeuronowa_wyniki.csv` were generated by the neural network experiments conducted as part of this project.

The dataset license is separate from the licensing status of the project's source code and report.

## Running the network

The dataset is not included in the repository (≈55 MB). Download `mnist-original.mat` from [Kaggle – MNIST original](https://www.kaggle.com/datasets/avnishnish/mnist-original) and place it in a `data/` folder next to `siec_neuronowa.py`. If the file is missing, the scripts download MNIST with scikit-learn instead.

```bash
pip install -r requirements.txt
python siec_neuronowa.py
python eksperyment_mnist.py
```

- **`siec_neuronowa.py`** trains a single example configuration (56 000 training examples, 50 hidden neurons, tanh, 30 epochs) and prints its validation and test accuracy.
- **`eksperyment_mnist.py`** trains all 576 networks in parallel (`--procesy N` sets the number of processes) and writes `wyniki/SiecNeuronowa_wyniki.csv`. Results are appended as they come in, so an interrupted run resumes where it stopped. The full experiment takes about 1.5–2 hours on a 12-core laptop.

## Unit Testing and Continuous Integration

The project includes 14 automated unit tests implemented using
Python's built-in `unittest` framework.

The tests cover:

- Derivatives of the activation functions and the MSE loss, checked against finite differences
- Forward propagation, compared with a direct matrix computation
- Backpropagation, verified with a numerical gradient check for ReLU, sigmoid and tanh
- Loss reduction during training
- Data split: the test set is the official MNIST test part, the validation set is balanced, and the training, validation and test sets are disjoint
- Stratified sampling of the training sets
- Reproducibility with fixed random seeds (data split, initial weights, trained weights and accuracy)
- Consistency of batch accuracy with per-sample predictions

The data-split tests replace the MNIST loader with a small synthetic dataset, so the test suite does not need to download MNIST.

| Metric | Result |
| :--- | ---: |
| Total tests | 14 |
| Passed | 14 |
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
- Executing the unit test suite.

The workflow runs automatically when changes affecting
the project are pushed to the main branch or submitted
through a pull request targeting the main branch.
It can also be triggered manually.

[View CI workflow and test results](https://github.com/wwapp7/Undergraduate-projects/actions/workflows/mnist.yml)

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
