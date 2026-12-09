# code_A — constructor A, cantor-sums-measure (N190)

All scripts use Python 3 with numpy; `tgfp.py` also needs numba. Runs used at most 2 cores at `nice -n 10`.
Notation: $S(\rho)=C_a+\rho C_b$ with $C_a=\{(1-a)\sum\omega_ja^j\}$ (see `../NOTE.md` §2).
Tags as in `../constructor_A.md`. Only `verify_cert.py` produces a proof; every other script is a search or numerical evidence.

| file | purpose | status |
|---|---|---|
| `verify_cert.py` | exact-rational (`fractions.Fraction`) check of condition (V) for a JSON certificate; independent of the search code | proof tool |
| `cert_02826_03755.json` | certificate for $(a,b)=(\frac{1413}{5000},\frac{751}{2000})$: $\rho\in[\frac34,\frac32]$, 2000 cells, moves (1,1),(2,2),(2,3),(3,4),(4,5) | input to the proof |
| `verify_02826_03755.txt` | output: 1,209,834 child images, 0 cells failing (V); cell containing $\rho=1$ has $F=[0.01,1.989974]$ | [proved] (Thm 3.1) |
| `verify_box.py` | exact-rational check of (V) simultaneously for all $(a,b)$ in a box (termwise monotone bounds on $t_u$, $s_v$, $a^n$; enlarged child ρ-ranges) | proof tool |
| `cert_02826_03755_m6.json`, `verify_02826_03755_m6.txt` | family for $(\frac{1413}{5000},\frac{751}{2000})$ searched with child margin $10^{-6}$; exact check at the centre (0 failures) | input to the proof |
| `verify_box_02826_03755.txt` | output of `verify_box.py cert_02826_03755_m6.json 1/10000000`: box half-width $10^{-7}$, 1,208,881 child images, 0 failures | [proved] (Thm 3.3) |
| `box_probe.py`, `box_probe.txt`, `box_probe_m6.txt` | float check of (V) for the same family at perturbed $(a,b)$ (box corners); the margin-$10^{-12}$ family breaks at $10^{-6}$, the margin-$10^{-6}$ family survives $\pm3\cdot10^{-7}$ | [numerical] |
| `batch_certs.txt` | the same pipeline on neighbouring rational pairs and on pairs along the curve $\log b/\log a\approx\frac{31}{40}$ (which certify, which collapse) | [proved] for the certified pairs, [failed] for the rest |
| `cert_0283_0375.json`, `verify_0283_0375.txt` | certificate and exact check for $(\frac{283}{1000},\frac38)$ | [proved] |
| `make_cert.py` | runs the search (`gfp2.run`) and exports the family as a JSON certificate (floats written with `repr`, read back exactly) | search |
| `summarize_batch.py` | turns the batch logs of `make_cert.py` + `verify_cert.py` into `batch_certs.txt` | helper |
| `gfp2.py` | uniform-cell greatest-fixed-point search for a self-covering family (vectorised numpy; start $[\delta_0,1+\rho-\delta_0]$, child margin, pruning) | search |
| `batch_gfp.py`, `gfp_runs.txt` | the search on ten pairs: sweeps until convergence or until empty, and mean total length per sweep | [numerical] / [failed] |
| `q_margin_run.txt` | log of the $(\frac14,\frac13)$ search with endpoint margin $\delta_0=0.01$ (empty after 8 sweeps) | [failed] |
| `gfp.py` | first search (grid interpolation in $\rho$); superseded by `gfp2.py`, and memory-hungry at 20000 grid points | [failed], kept for the record |
| `tgfp.py` | slope-tracking prototype (pieces affine in $\rho$ on each cell, numba kernels); exact on the thick pair $(0.35,0.4)$, but slivers proliferate on $(0.3,0.36)$; unfinished | [failed] prototype |
| `outer.py` | outer approximations $U_{n,m}(\rho)\supset S(\rho)$ with merging after each digit (`python outer.py a b rho n m [minlen]`) | [numerical], upper bounds only |
| `explore_components.py` | first naive version of `outer.py` | superseded |
| `partb.py`, `partb_out.json`, `partb_out.txt` | part (b): balanced outer measures, 12-adic covering numbers (upper and lower) and $L^2$ energies for $C_{1/4}+\lambda C_{1/3}$, generic $\lambda$ and exact-coincidence $\lambda_{\rm NPS}=3^m/4^n$; 800-point scan | [numerical] |
| `region.py`, `region_table.txt` | plot data for the $(a,b)$ square: dimension curve, thickness curve, resonant measure-zero arcs, explicit points | data |

## Precision notes
- **Certificates.** The search runs in IEEE double precision. Child images are shrunk by $10^{-12}$ and components shorter than
  $10^{-6}$ are pruned. The proof does not rely on any of this: `verify_cert.py` reads $a,b$ as exact fractions and the cell
  edges and interval endpoints as exact binary rationals. It then recomputes in exact arithmetic the child ranges
  $\kappa Q_i$, the cells they meet, the intersections $G$, all child images and their union, and checks (V). A family that
  passes is a proof by the criterion of `constructor_A.md` §2, whatever rounding happened during the search.
- **Empty families** pass (V) vacuously and are reported as failures. A certificate must have every cell non-empty.
- **Outer approximations and covering numbers** are computed in double precision. Translations are sums of at most 30 terms,
  so rounding is near $10^{-15}$, far below the scales used ($12^{-6}\approx3\cdot10^{-7}$). These numbers are evidence only.

## Reproduce
```
python3 make_cert.py 1413/5000 751/2000 3/4 3/2 2000 1e-6 300 "1,1;2,2;2,3;3,4;4,5" 1e-12 0.01 cert_02826_03755.json
python3 verify_cert.py cert_02826_03755.json            # about 15 s
python3 partb.py partb_out.json > partb_out.txt         # about 25 s
python3 batch_gfp.py > gfp_runs.txt                     # about 20 min
python3 region.py > region_table.txt
```
