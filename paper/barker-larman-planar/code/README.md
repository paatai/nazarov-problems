# Code and data for "The planar Barker–Larman problem: rigidity near odd discs and rigorous near-counterexamples"

Curated by Paata Ivanisvili.

This directory reproduces the computer-assisted Theorem D of the paper (Section 6) and the independent second
certificate of Section 6.4. Every file is smaller than 1 MB.

## Contents

- `data/hp_gn_coeffs_d{δ}_M{M}.txt`, δ ∈ {0.08, 0.12, 0.2, 0.25, 0.3, 0.35}, M ∈ {128, 256}: the twelve bodies
  K_{δ,M} = {t u(φ) : 0 ≤ t ≤ ρ(φ)}, ρ(φ) = Σ_k c_k cos(kφ). Two comment lines (`#`) are followed by lines `k c_k`
  for k = 0, 2, …, M. The coefficients are exact decimal numbers with 92 (M = 128) or 148 (M = 256) significant digits;
  c_2 is the binary64 number nearest to δ. The theorem is about these exact decimals.
- `rigorous_defect.py`: the certification program of Section 6.3 (ball arithmetic in Arb through python-flint). It
  proves, for one body, the bounds of Steps 2–7: inradius and strict convexity (Lemma 6.2), outer radius, the radial gap
  ρ(0) − ρ(π/2), the node enclosures (Lemmas 6.3 and 6.4), the strip bound (Lemma 6.5) and the interpolation bound
  (Lemma 6.6). If any check fails it raises `RuntimeError("certificate refused: …")` and certifies nothing.
  Usage: `python3 rigorous_defect.py COEFFS.txt N s t prec_bits OUT.txt`.
- `run_certificates.sh`: reruns all twelve certificates with the parameters (N, s, t, precision) of Tables 2 and 3 of
  the paper, in two lanes (at most two cores), each run under `timeout 900 nice -n 10`. It writes
  `logs/<coefficient file>_rigorous_N<N>.txt` and the wall times `logs/run_times.txt`, and prints the twelve `RESULT`
  lines.
- `logs/`: the logs of the last rerun (UTC start and end in `started_at.txt` and `finished_at.txt`).
- `independent/`: the independent certificate of Section 6.4 for the two bodies with δ = 0.08 (Taylor models of degree
  29 with Lagrange remainder on 1609 intervals of half-width 2^-12 covering [0, π/4]).
  - `blcert.py`: shared routines (coefficient loader; power series of the chord function by series reversion).
  - `global_checks.py`: the global properties (min ρ, max ρ, convexity, sup|α'|, gap), in Arb and in mpmath intervals.
  - `certify.py` (Arb, 400 bits) and `certify_iv.py` (mpmath interval arithmetic, 400 bits): the bound for sup|D|.
  - `run_independent.sh [iv]`: runs the global checks and `certify.py` for M = 256 and M = 128 (two lanes, each step
    under `timeout 900 nice -n 10`); with the argument `iv` it also runs `certify_iv.py`. Logs go to
    `independent/logs/`.
  - `crosscheck_iv.py`, `points_arb.py`: optional point evaluations of D by two different formulas. They are not used
    by the drivers or by the proof.

## Software

Python 3.12.3, python-flint 0.9.0 (FLINT 3.6.0, which contains Arb), NumPy 2.5.5 (floating-point starting values only),
mpmath 1.3.0 (independent check only). Linux, x86-64. The scripts set single-threaded BLAS.

## Run times (two cores, `nice -n 10`)

`bash run_certificates.sh` (2026-12-09, 00:40:18–00:43:18 UTC, about 3 minutes in total):

| body | N | (s, t) | bits | wall time |
|---|---|---|---|---|
| δ = 0.08, M = 256 | 600 | (0.2, 0.25) | 512 | 24.1 s |
| δ = 0.12, M = 256 | 600 | (0.18, 0.25) | 512 | 24.2 s |
| δ = 0.2, M = 256 | 700 | (0.15, 0.25) | 512 | 27.1 s |
| δ = 0.25, M = 256 | 700 | (0.12, 0.25) | 512 | 27.8 s |
| δ = 0.3, M = 256 | 1800 | (0.04, 0.15) | 512 | 57.5 s |
| δ = 0.35, M = 256 | 3000 | (0.02, 0.15) | 512 | 108.0 s |
| δ = 0.08, M = 128 | 480 | (0.15, 0.25) | 320 | 7.5 s |
| δ = 0.12, M = 128 | 480 | (0.15, 0.25) | 320 | 7.6 s |
| δ = 0.2, M = 128 | 380 | (0.15, 0.25) | 320 | 6.6 s |
| δ = 0.25, M = 128 | 440 | (0.1, 0.25) | 320 | 7.2 s |
| δ = 0.3, M = 128 | 1100 | (0.04, 0.15) | 320 | 12.9 s |
| δ = 0.35, M = 128 | 1900 | (0.02, 0.15) | 320 | 23.9 s |

`bash independent/run_independent.sh iv` (2026-12-09, 00:10:49–00:24:54 UTC, about 14 minutes).

## Expected results

The `RESULT` lines of `logs/` give the bounds ε_{δ,M} of Table 1 of the paper after rounding up, for example
`sup_theta |ell_K - ell_RK| <= [2.43760e-90 +/- 6.23e-97]` for δ = 0.08, M = 256. The two reruns made for the paper
(the second with the final version of `rigorous_defect.py`, whose changes were comments only) reproduced every logged
bound of the original certificates digit for digit; only the timing fields differ. The independent check gives
sup|D| ≤ 2.7214517·10^-91 (Arb) and ≤ 2.721449962·10^-91 (mpmath) for δ = 0.08, M = 256, and ≤ 3.7629181·10^-58 and
≤ 3.762917996·10^-58 for M = 128; each value is the larger of the two `SUMMARY` bounds (parts 0 and 1) in
`independent/logs/cert_*.txt` for that body and library.

Checksums of all files are in `MD5SUMS` (`md5sum -c MD5SUMS` from this directory).
