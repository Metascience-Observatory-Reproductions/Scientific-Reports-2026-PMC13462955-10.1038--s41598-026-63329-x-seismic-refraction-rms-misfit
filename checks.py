"""Consistency checks on Table 4 that need no generator beyond NumPy's seed(42) stream.

Run:  python checks.py     (needs numpy; reads the transcribed table and screen/)
"""
import csv
import json
from pathlib import Path

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(next(HERE.glob("*PMC*.csv")), encoding="utf-8")))
names = [k for k in rows[0] if k != "Profile No."]
cols = {k: np.array([float(r[k]) for r in rows]) for k in names}
vs, vp = cols["Vs RMS (%)"], cols["Vp RMS (%)"]
g = 4.5 + 4 * np.random.RandomState(42).random_sample(18)

print("1. Transcription")
odd = [f"profile {r['Profile No.']} {k} = '{r[k]}'" for r in rows for k in names if r[k].endswith('.') or r[k] == '38']
print(f"   {len(rows)} profiles x {len(names)} value columns, as printed. Cells kept verbatim: " + ", ".join(odd))
whole = [(r["Profile No."], r["Vs RMS (%)"], g[i]) for i, r in enumerate(rows) if "." not in r["Vs RMS (%)"]]
print("   Vs RMS (%) cells printed without a decimal: "
      + ", ".join(f"profile {p} '{t}' (generated {x:.3f})" for p, t, x in whole)
      + "; Vp RMS (%): " + ", ".join(f"profile {r['Profile No.']} '{r['Vp RMS (%)']}'" for r in rows if "." not in r["Vp RMS (%)"]))

pdf = HERE / "sources" / "10.1038--s41598-026-63329-x.pdf"
try:
    import fitz   # PyMuPDF, optional
    lines = [l.strip() for l in fitz.open(pdf)[8].get_text().splitlines()]
    start = lines.index("1", max(i for i, l in enumerate(lines) if l == "Depth to the Top of"))
    end = next(i for i, l in enumerate(lines) if l.startswith("Table 4."))
    cells = [l.replace("\u2212", "-") for l in lines[start:end] if l]
    want = [c for r in rows for c in [r["Profile No."]] + [r[k] for k in names]]
    print(f"   PDF page 9 text: {len(cells)} cells after the header, identical to the transcription: {cells == want}")
except Exception as e:   # no PyMuPDF or no sources/ copy of the PDF
    print(f"   (PDF comparison skipped: {type(e).__name__})")

print("\n2. Vs RMS (%) against the paper's text, 'average dispersion-curve RMS misfit of 6.36 ± 1.26%'")
print(f"   printed values:           mean {vs.mean():.3f}, SD {vs.std():.3f} (population) / {vs.std(ddof=1):.3f} (sample)")
print(f"   unrounded generated:      mean {g.mean():.3f}, SD {g.std():.3f} (population) / {g.std(ddof=1):.3f} (sample)")
print(f"   range of printed values {vs.min()} to {vs.max()}; range of the recipe 4.5 to 8.5")

print("\n3. Vp RMS (%) against 'average RMS travel-time misfit of 3.93 ± 0.58%'")
print(f"   printed values: mean {vp.mean():.3f}, SD {vp.std():.3f} (population) / {vp.std(ddof=1):.3f} (sample); all in {vp.min()} to {vp.max()}")

print("\n4. Control: the same recipe with other seeds (4.5 + 4 u, round to 1 decimal, 18 draws from position 0)")
best = (0, None)
dist = np.zeros(19, int)
for s in range(10000):
    m = int((np.round(4.5 + 4 * np.random.RandomState(s).random_sample(18), 1) == vs).sum())
    dist[m] += 1
    if m > best[0] and s != 42:
        best = (m, s)
print(f"   seed 42: {int((np.round(g, 1) == vs).sum())} of 18; of seeds 0-9999 the most matching values for any other seed: "
      f"{best[0]} of 18 (seed {best[1]})")

print("\n5. Every numeric column against the seed-42 stream (best |Pearson r| over every 18-draw window, positions 0-19982)")
u = np.random.RandomState(42).random_sample(20000)
z = np.random.RandomState(42).standard_normal(20000)
for k in names:
    y = cols[k] - cols[k].mean()
    res = []
    for label, s in (("uniform", u), ("normal", z)):
        W = sliding_window_view(s, 18)
        Wc = W - W.mean(1, keepdims=True)
        r = (Wc @ y) / np.sqrt((Wc ** 2).sum(1) * (y ** 2).sum())
        j = int(np.argmax(np.abs(r)))
        res.append(f"{label} {abs(r[j]):.3f} at {j}")
    print(f"   {k:34s} " + "; ".join(res))

print("\n6. Vp RMS (%) versus Vs RMS (%) across profiles")
print(f"   Pearson r = {np.corrcoef(vp, vs)[0, 1]:.3f}")

print("\n7. Independent rngdetect screen of the whole table (screen/)")
d = json.load(open(HERE / "screen" / "table4_all.csv.screen.json"))
print(f"   {d['n_sequences']} sequences tested (default matchers plus --deep, CPU), {len(d['hits'])} hit: "
      + "; ".join(f"column '{h['family']}', {h['generator']}, seed {h['seed']}, positions {h['offset']}-{h['offset'] + h['n'] - 1}" for h in d["hits"]))
