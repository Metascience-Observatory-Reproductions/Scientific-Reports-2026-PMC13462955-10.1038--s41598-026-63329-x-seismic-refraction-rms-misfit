# Reproducing data in "Identification of soil characteristics using Vp & Vs tomograms for hazard assessment: case study from Ain Sokhna area, Egypt" with a random number generator

**Summary**

- The 18 values of the **Vs "RMS (%)"** column of Table 4 (one per seismic profile) are reproduced, at the printed one-decimal precision, by `4.5 + 4 * u` rounded to 1 decimal, where `u` are the first 18 uniform draws after `np.random.seed(42)`.
- Table 4 presents them as the RMS error of the inversion for each of 18 field profiles. The paper does not say the values were simulated or randomly generated, and its data availability statement reads "Data will be made available on request."
- The other nine value columns of Table 4, including the neighbouring Vp RMS (%) column, are not reproduced by any generator in the screen.
- The paper's text quotes "6.36 ± 1.26%" as the average Vs misfit across the eighteen profiles; this equals the mean and standard deviation of the printed one-decimal column, not of the unrounded draws (6.37 ± 1.25).

## Paper

El-khteeb A, Mabrouk WM, El Hameedy MA, Metwally AMH. "Identification of soil characteristics using Vp & Vs tomograms for hazard assessment: case study from Ain Sokhna area, Egypt". *Scientific Reports* 2026; 16: 24937.
DOI: [10.1038/s41598-026-63329-x](https://doi.org/10.1038/s41598-026-63329-x) · Europe PMC: [PMC13462955](https://europepmc.org/article/PMC/PMC13462955)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

Table 4 (page 9) lists, for each of 18 profiles, the Vp and Vs of three layers, two RMS columns and the depths to the tops of the second and third layers. Caption: "The velocity parameters for the first, second, and third layers and their RMS error, together with the depths to the tops of the second and third layers, were determined for each of the 18 seismic refraction profiles."

- Methods ("Data and methods"): "The field survey involved 18 seismic refraction profiles (Fig. 2) covering a total length of approximately 3150 m along the Cairo-Suez Road in the Ain Sokhna area."
- "Data processing": "All seismic data acquired in the Ain Sokhna survey were processed using the SeisImager/2D and Zond software". The same section quotes the averages of the two RMS columns: "yielding an average RMS travel-time misfit of 3.93 ± 0.58% across the eighteen profiles" (Vp) and "The inversion produced an average dispersion-curve RMS misfit of 6.36 ± 1.26%" (Vs).
- Data availability: "Data will be made available on request."
- The article does not mention simulation, random numbers or a seed for any value in Table 4.

## Finding

```python
import numpy as np

np.random.seed(42)
u = np.random.random_sample(18)        # stream positions 0-17
vs_rms = np.round(4.5 + 4 * u, 1)      # Table 4, Vs RMS (%), profiles 1-18, printed to 1 decimal
print(vs_rms)
```

- **Range and distribution:** uniform on [4.5, 8.5). The printed values run from 4.6 to 8.4.
- **Stream positions:** the first 18 draws, position 0 for profile 1, position 17 for profile 18, in table order. The recipe uses the *rounded* constants 4.5 and 4; an unconstrained fit of the 18 values gives 4.474 + 4.028 u (`screen/`), and the rounded constants reproduce every printed digit.
- **Derived columns:** none found. The generated values are used unrounded and rounded once, for printing.
- The paper does not say the values were simulated.
- Whole numbers print without a decimal, as in "6" and "8" for profiles 1 and 8, which the recipe generates as 5.998 and 7.965 (rounded 6.0 and 8.0).

`python replay.py` (NumPy only) prints the summary line below; `octave --no-gui --quiet replay.m` prints the same with `rng(42)` instead of `np.random.seed(42)`:

```
18 of 18 Vs RMS (%) values (Table 4, profiles 1-18) reproduced by np.random.seed(42); 4.5 + 4 * random_sample(), rounded to 1 decimal.
```

## Published vs generated values

All 18 values (`compare.csv` has the exact generated numbers and the differences; the largest |published − generated| is 0.049, below the half-step 0.05).

<table>
<tr><th rowspan="2">Profile No.</th><th rowspan="2">stream position</th><th colspan="3">Vs RMS (%)</th></tr>
<tr><th>published</th><th>generated, rounded as printed</th><th>generated, unrounded</th></tr>
<tr><td>1</td><td>0</td><td>6</td><td>6.0</td><td>5.9982</td></tr>
<tr><td>2</td><td>1</td><td>8.3</td><td>8.3</td><td>8.3029</td></tr>
<tr><td>3</td><td>2</td><td>7.4</td><td>7.4</td><td>7.4280</td></tr>
<tr><td>4</td><td>3</td><td>6.9</td><td>6.9</td><td>6.8946</td></tr>
<tr><td>5</td><td>4</td><td>5.1</td><td>5.1</td><td>5.1241</td></tr>
<tr><td>6</td><td>5</td><td>5.1</td><td>5.1</td><td>5.1240</td></tr>
<tr><td>7</td><td>6</td><td>4.7</td><td>4.7</td><td>4.7323</td></tr>
<tr><td>8</td><td>7</td><td>8</td><td>8.0</td><td>7.9647</td></tr>
<tr><td>9</td><td>8</td><td>6.9</td><td>6.9</td><td>6.9045</td></tr>
<tr><td>10</td><td>9</td><td>7.3</td><td>7.3</td><td>7.3323</td></tr>
<tr><td>11</td><td>10</td><td>4.6</td><td>4.6</td><td>4.5823</td></tr>
<tr><td>12</td><td>11</td><td>8.4</td><td>8.4</td><td>8.3796</td></tr>
<tr><td>13</td><td>12</td><td>7.8</td><td>7.8</td><td>7.8298</td></tr>
<tr><td>14</td><td>13</td><td>5.3</td><td>5.3</td><td>5.3494</td></tr>
<tr><td>15</td><td>14</td><td>5.2</td><td>5.2</td><td>5.2273</td></tr>
<tr><td>16</td><td>15</td><td>5.2</td><td>5.2</td><td>5.2336</td></tr>
<tr><td>17</td><td>16</td><td>5.7</td><td>5.7</td><td>5.7170</td></tr>
<tr><td>18</td><td>17</td><td>6.6</td><td>6.6</td><td>6.5990</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Transcription.** 18 profiles × 10 value columns as printed; the 198 cells of the PDF's page 9 text equal the transcription (when PyMuPDF and the PDF in `sources/` are present). Two cells of the First Layer Vs column are kept as printed: profile 7 "383." and profile 9 "38".
2. **The text's Vs average matches the printed column.** Printed values: mean 6.361, SD 1.263 (population) or 1.299 (sample); text: "6.36 ± 1.26%". Unrounded draws: mean 6.374, SD 1.254 (population), which would round to 6.37 ± 1.25.
3. **Other seeds.** The same recipe with each of the seeds 0–9999 matches at most 4 of the 18 values for any seed other than 42 (seed 141); seed 42 matches 18.
4. **Other columns against the seed-42 stream.** For each of the other nine value columns, the best |Pearson r| over every 18-draw window of 20,000 uniform draws and of 20,000 standard normals is 0.761–0.878, far below the 1.000 of Vs RMS (%) at position 0.
5. **Vp RMS (%) vs Vs RMS (%).** Across profiles, Pearson r = −0.169.
6. **Independent screen.** `rngdetect screen --deep` (CPU, all indexed generators and seeds) of all 28 sequences formed from Table 4 gave one hit: column "Vs RMS (%)", `numpy_legacy:uniform`, seed 42, positions 0–17 (`screen/table4_all.csv.screen.json`).

## Not explained

- **Vp RMS (%)** (3.0 to 4.9) and the other eight value columns of Table 4 are not reproduced by the screen or by the seed-42 stream (items 4 and 6). They may be measured, or come from a generator the screen does not index.
- **Vp average in the text.** The text gives "3.93 ± 0.58%". The printed Vp RMS column has mean 3.933 and SD 0.597 (population) or 0.615 (sample): the mean agrees, the SD does not.
- **Label of the Vs column.** The caption calls the columns the "RMS error" of "seismic refraction profiles"; the text calls the Vs average a "dispersion-curve RMS misfit" from MASW, a different measurement from the refraction tomography of the Vp column. Table 3's separate "Mean Relative Uncertainty (%)" of Vs, 4.51%, is a different quantity and cannot be tested here.
- **Stream positions 18 onward** are unused by anything found.
- **How the values reached the table.** A match does not say. Tables 5 and 7 and the screen of the article XML (7 tables, 96 sequences) gave no hit.

## Technical notes

- `numpy_legacy:uniform` is `np.random.RandomState(seed).random_sample()`, MATLAB's `rng(seed); rand` stream (MT19937, 53-bit doubles from two 32-bit words each). Positions 0–17 are the first 18 doubles.
- The detector's own estimate for the 18-value match is `log10_chance` = −12.5 (`screen/table4_all.csv.screen.json`).

## Open checks

- The authors' inversion output (SeisImager/2D and Zond reports) for the 18 profiles would show the RMS values the software produced.
- Earlier versions of this work (a thesis, preprint or conference paper by the authors) were not searched for beyond the article's own reference list; none was compared.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access PDF screen, 2026-11-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | https://pmc-oa-opendata.s3.amazonaws.com/PMC13462955.1/PMC13462955.1.pdf [page 9], column 'p9 col@x425 y79' | `np.random.seed(42)`, then `4.5 + 4 * np.random.random_sample(18)` | `rng(42)`, then `4.5 + 4 * rand(18, 1)` | 0–17 | 18 of 18 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `Scientific-Reports-2026-PMC13462955-10.1038--s41598-026-63329-x-seismic-refraction-rms-misfit.csv` | Table 4, all 18 profiles and 10 value columns, transcribed with the paper's column names |
| `replay.py` | regenerates the Vs RMS (%) column with NumPy and compares every cell; writes `compare.csv` |
| `replay.m`, `mt19937_seed42_state.txt` | the same recipe in MATLAB or GNU Octave (the state file is `RandomState(42)`'s, for Octave) |
| `checks.py` | supporting observations (items 1-7) |
| `compare.csv` | `published`, `generated` (exact) and `diff` for each of the 18 values |
| `screen/` | the input table and the output of an independent `rngdetect screen` of every column of Table 4 |
| `requirements.txt` | `numpy`, `scipy` (`pymupdf` is optional, for the PDF comparison in `checks.py`) |
| `sources/` | the article PDF and XML (open access, not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "Open access funding provided by The Science, Technology & Innovation Funding Authority (STDF) in cooperation with The Egyptian Knowledge Bank (EKB). No funding was received for this work."
