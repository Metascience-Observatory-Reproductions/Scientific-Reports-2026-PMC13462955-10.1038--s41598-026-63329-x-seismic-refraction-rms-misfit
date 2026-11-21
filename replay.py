"""Regenerate the "Vs RMS (%)" column of Table 4 and compare it with the published values.

Plain NumPy. Seed NumPy's legacy generator with 42, take 18 uniform draws, map them to
4.5 + 4 * u and round to one decimal (the precision printed in the article).
Writes compare.csv (published, generated, diff) and exits non-zero unless all 18 values match.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
TABLE = next(HERE.glob("*PMC*.csv"))   # the transcribed Table 4
COLUMN = "Vs RMS (%)"

rows = list(csv.DictReader(open(TABLE, encoding="utf-8")))
published = [float(r[COLUMN]) for r in rows]

np.random.seed(42)
u = np.random.random_sample(len(rows))      # draws 0-17 of the stream
generated = 4.5 + 4 * u                     # uniform on [4.5, 8.5)

out, n_ok = [], 0
for r, p, g in zip(rows, published, generated):
    ok = abs(round(float(g), 1) - p) < 1e-9     # printed value = generated value rounded to 1 decimal
    n_ok += ok
    d = p - float(g)
    out.append({"Profile No.": r["Profile No."], "stream_position": int(r["Profile No."]) - 1,
                "published": r[COLUMN], "generated": repr(float(g)),
                "diff": "0" if d == 0 else f"{d:.2e}"})
with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"largest |published - generated| = {max(abs(float(o['diff'])) for o in out):.3f} (printed step 0.1, half-step 0.05)")
print(f"\n{n_ok} of {len(rows)} Vs RMS (%) values (Table 4, profiles 1-18) reproduced by "
      "np.random.seed(42); 4.5 + 4 * random_sample(), rounded to 1 decimal.")
sys.exit(0 if n_ok == len(rows) else 1)
