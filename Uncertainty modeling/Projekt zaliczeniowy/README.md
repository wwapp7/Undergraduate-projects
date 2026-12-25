![Python](../../.github/badges/python.svg) ![NumPy](../../.github/badges/numpy.svg) ![R Markdown](../../.github/badges/r-markdown.svg) ![Scientific Computing](../../.github/badges/scientific-computing.svg) ![Ray Tracing](../../.github/badges/ray-tracing.svg) ![Affine Arithmetic](../../.github/badges/affine-arithmetic.svg) ![Octrees](../../.github/badges/octrees.svg)

# Ray Tracing of Implicit Surfaces with Revised Affine Arithmetic

[View the full PDF report](Sledzenie-promieni-RAA.pdf)

An implementation and comparison of three ray-tracing algorithms for procedurally defined implicit surfaces *f(x, y, z) = 0*. All three use revised affine arithmetic (RAA) to reliably discard ray segments without an intersection and to quickly narrow down segments that may contain one. The project follows the method of Fryazinov, Pasko and Comninos (2009), [*Fast Reliable Ray-tracing of Procedurally Defined Implicit Surfaces Using Revised Affine Arithmetic*](https://www.researchgate.net/publication/220868862).

| Sphere | Torus | Tanglecube |
|---|---|---|
| ![Sphere](wyniki/sfera_algorytm_I.png) | ![Torus](wyniki/torus_algorytm_I.png) | ![Tanglecube](wyniki/tanglecube_algorytm_I.png) |

## My contribution

- Wrote all of the code: revised affine arithmetic, the three intersection algorithms and the comparison
- Described how algorithms II and III work
- Prepared the final report in R Markdown

## Algorithms

| Algorithm | Function in `main.py` | Idea |
|---|---|---|
| I – recursive | `ray_intersect` | The ray parameter interval is written as an affine form, *f* is evaluated in RAA, the interval is discarded or pruned with the linear model of *f*, and then bisected recursively (left half first). |
| II – cell culling | `ray_intersect_with_cell_culling` | The scene box is split into an octree. Cells where *f* cannot vanish are discarded, children are visited in the order the ray enters them, and algorithm I runs inside the leaf cells. This is a single-ray, object-space variant of the screen-space culling from the paper. |
| III – GPU-style iterative | `ray_intersect_gpu` | The same search as algorithm I, but without recursion: a fixed 32-level stack and a bit mask navigate the binary subdivision tree. |

The affine form is stored as `[x0, x1, e]`: the central value, the coefficient of the single noise symbol, and the accumulated error.

## Results

Each surface was rendered at 220 × 220 px with every algorithm (ε = 10⁻⁵; octree depth 4 for algorithm II):

| Surface | Algorithm | Hit pixels | Max \|Δt\| vs I | RAA evaluations | Time [s] |
|---|---|---|---|---|---|
| Sphere | I / II / III | 18 924 / 18 924 / 18 924 | – / 1.4e-5 / 1.1e-5 | 275 420 / 912 679 / 341 044 | 4.5 / 16.6 / 5.5 |
| Torus | I / II / III | 20 868 / 20 868 / 20 868 | – / 1.3e-5 / 5.0e-6 | 622 398 / 2 054 963 / 622 412 | 11.9 / 43.3 / 12.2 |
| Tanglecube | I / II / III | 19 645 / 19 645 / 19 645 | – / 1.0e-5 / 5.0e-6 | 639 069 / 957 777 / 639 069 | 15.9 / 26.2 / 16.2 |

- All three algorithms hit exactly the same pixels, and every hit lies within about 10⁻⁵ of the surface.
- On 1 000 random rays aimed at the unit sphere, all three agreed with the analytic solution: no missed or false intersections, and a maximum error in *t* below 10⁻⁵.
- Algorithms I and III cost about the same. Algorithm II needs 1.5–3.3× more evaluations. Its cell test treats *x*, *y* and *z* as independent, so it reduces to interval arithmetic and gives wide bounds.

## Files

| File | Contents |
|---|---|
| `main.py` | RAA operations and the three algorithms; running it traces a single test ray through the unit sphere |
| `ray.py` | Ray class (origin and normalised direction) |
| `demo.py` | Renders the three surfaces with all algorithms, runs the accuracy test, and writes the results to `wyniki/` |
| `wyniki/` | Rendered images (`*_algorytm_*.png`), `renderowanie.csv` and `test_sfera.csv` |
| `Sledzenie-promieni-RAA.Rmd` | Report source (R Markdown → PDF); it reads the files from `wyniki/` |

## Data Sources

No external datasets are required for this project.

The implicit surfaces, test rays, rendered images and
numerical benchmark results are generated programmatically
by the project's Python scripts.

The numerical methods are based on the work of Fryazinov,
Pasko and Comninos (2009), which is referenced in the report.

All experimental results presented in this project were
generated as part of the authors' computational experiments.

## Running

```bash
pip install -r requirements.txt
python main.py
python demo.py
```

`demo.py` takes about 1.5 minutes on two cores. To rebuild the report, you need R with `rmarkdown`, `dplyr`, `tidyr`, `ggplot2` and `kableExtra`, the [Eisvogel](https://github.com/Wandmalfarbe/pandoc-latex-template) LaTeX template and XeLaTeX.

## Course 

Uncertainty Modelling (Modelowanie niepewności), AGH University of Krakow, Faculty of Management, May 2025

## Authors

Kinga Maciasz, Wiktor Wójcik
