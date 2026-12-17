import argparse
import os
import subprocess
import sys
from pathlib import Path

KATALOG = Path(__file__).resolve().parent
EKSPERYMENTY = [
    "eksperyment_nn.py",
    "eksperyment_mrowkowy.py",
    "eksperyment_wspinaczka.py",
    "eksperyment_tabu.py",
    "eksperyment_wyzarzanie.py",
    "eksperyment_ga.py",
]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Uruchamia po kolei wszystkie eksperymenty")
    parser.add_argument("--procesy", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    parser.add_argument("--od-nowa", action="store_true",
                        help="przenosi istniejące wyniki do wyniki/archiwum i liczy wszystko od początku")
    args = parser.parse_args()
    for plik in EKSPERYMENTY:
        print(f"===== {plik} =====", flush=True)
        polecenie = [sys.executable, str(KATALOG / plik), "--procesy", str(args.procesy)]
        if args.od_nowa:
            polecenie.append("--od-nowa")
        subprocess.run(polecenie, check=True)
