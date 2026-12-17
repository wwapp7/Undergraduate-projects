# Data – TSPLIB distance matrices

The project uses three symmetric instances from [TSPLIB](https://comopt.ifi.uni-heidelberg.de/software/TSPLIB95/), maintained at Heidelberg University:

| File | Instance | Cities | Distance type |
|---|---|---|---|
| `Dane_TSP_48.xlsx` | `att48` | 48 | pseudo-Euclidean (`ATT`, integer) |
| `Dane_TSP_76.xlsx` | `pr76` | 76 | Euclidean (`EUC_2D`), not rounded |
| `Dane_TSP_127.xlsx` | `bier127` | 127 | Euclidean (`EUC_2D`), not rounded |

The distance matrices are not redistributed in this repository because their redistribution rights have not been confirmed. Generate them with:

```bash
python3 data/przygotuj_dane.py
```

The script:

1. downloads `att48`, `pr76` and `bier127` from TSPLIB, falling back to a [GitHub mirror](https://github.com/mastqe/tsplib) if the TSPLIB server is unavailable;
2. computes the full distance matrices from the city coordinates. `att48` uses the TSPLIB pseudo-Euclidean formula. For `pr76` and `bier127`, Euclidean distances are **not** rounded to integers, as in the original experiment;
3. checks the length of the tour 1, 2, …, n against the value used in the project;
4. saves `Dane_TSP_<n>.xlsx` in this folder. The first row and first column hold the city numbers.

If you have already downloaded the `.tsp` (or `.tsp.gz`) files, generate the matrices offline:

```bash
python3 data/przygotuj_dane.py --z-katalogu path/to/tsp/files
```

The generated matrices are identical to the ones used in the experiment (every off-diagonal entry matches exactly). With them, the experiment scripts reproduce the saved results in `wyniki/` exactly.

**Reference:** Reinelt, G. (1991). TSPLIB – A Traveling Salesman Problem Library. *ORSA Journal on Computing*, 3(4), 376–384.
