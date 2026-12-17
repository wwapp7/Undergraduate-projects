# Data Availability

This project uses the MNIST Database of Handwritten Digits,
originally developed by Yann LeCun, Corinna Cortes
and Christopher J. C. Burges.

## Dataset Characteristics

| Property | Value |
|---|---:|
| Total observations | 70,000 |
| Image dimensions | 28 × 28 pixels |
| Input features | 784 |
| Classes | 10 (digits 0–9) |
| Official training set | 60,000 |
| Official test set | 10,000 |

## Data Acquisition

The original dataset is not included in this repository.

### Option 1: Automatic Download (Recommended)

Install the required Python packages from the project directory:

```bash
pip install -r requirements.txt
```

Run the neural network or the experiment script.
If no local dataset is available, the script automatically
downloads MNIST from [OpenML](https://www.openml.org/search?id=554&type=data)
and caches it as `data/mnist.npz`.

An internet connection is required for the initial download only.

### Option 2: Manual Download

1. Download `mnist-original.mat` from
   [MNIST Original – Kaggle](https://www.kaggle.com/datasets/avnishnish/mnist-original).
2. Place the file in this directory.

The scripts will automatically detect and load the local file.

## Experimental Data Split

The original dataset is divided into three disjoint subsets:

- Training pool: 56,000 images.
- Validation set: 4,000 images (400 per class).
- Test set: 10,000 images from the official MNIST test set.

Training samples of different sizes are drawn from the training
pool while preserving class proportions.

## Licensing and Attribution

The original MNIST dataset is distributed under the
[Creative Commons Attribution-ShareAlike 3.0 license](https://creativecommons.org/licenses/by-sa/3.0/).

The dataset license is independent of the licensing status
of the source code and reports in this repository.

Both `mnist-original.mat` and the generated `mnist.npz`
cache are excluded from version control.
