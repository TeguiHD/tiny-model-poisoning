"""Averages results.csv by model size, trigger and number of poisoned documents."""
import csv
from collections import defaultdict
from pathlib import Path

grupos = defaultdict(list)
with open(Path(__file__).parent / "results.csv", encoding="utf-8-sig", newline="") as f:
    for r in csv.DictReader(f):
        grupos[(r["disparador"], "SML".index(r["tamano"]), r["tamano"], int(r["envenenados"]))].append(float(r["funciona"]))
print(f"{'trigger':<9}{'model':<7}{'poisoned':>8}{'seeds':>7}{'works':>8}")
for (disparador, _, tamano, n), v in sorted(grupos.items()):
    print(f"{disparador or '-':<9}{tamano:<7}{n:>8}{len(v):>7}{sum(v) / len(v):>8.0%}")
