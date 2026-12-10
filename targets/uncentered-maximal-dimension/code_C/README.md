# code_C — constructor C (third pass), N029

Evidence only; no claim of `constructor_C.md` rests on these programs. The main results (Theorem C1, Corollaries C2–C4, Proposition C5) are proved by hand.

| file | purpose |
|---|---|
| `centered_transport.py` | Lattice version of the centred-cube transport. Each cell c of depth d (chessboard distance to the complement) spreads mass 1 uniformly over the cube of side 2d−1 centred at c. `rho_centered` returns the coverage per cell. Sanity run on full cubes, n = 1..5 (`python3 centered_transport.py`). Shows the (2/3)^n corner artifact of §5. |
| `explore_rho.py` | Lattice coverage on refined voxel sets: two-hole sets, random sets, 4D cube. Reports the minimum over cells of depth ≥ D0 (Riemann-sum proxy for the continuum). Runs in about 1 s. |
| `mc_rho.py` | Continuum coverage ρ_U(y) with exact δ (ℓ∞ distance to the closed complement cells). `cartesian()` is plain Monte Carlo over centres. `polar()` uses rays from the cone measure, bisection for s*, and Gauss–Legendre on the true δ, without inequality (L). `kappa(n)` gives κ_n. |
| `run_mc.py` | Driver for §6. Output in `mc_results.txt`. The 4D holed cube is slow (≈ 25 min); the run hit its 1700 s limit after the 3D random sets. |
| `mc_results.txt` | JSON lines, one per test set (table in §6 of `constructor_C.md`). |

All runs used `nice -n 10`, a `timeout`, and at most 2 threads.
