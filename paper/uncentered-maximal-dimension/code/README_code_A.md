# code_A — numerics for uncentered-maximal-dimension (N029 = P107-Q1)

All runs used one thread (`OMP_NUM_THREADS=1`) at `nice -n 10`, at most two processes at a time. Python 3 with numpy/scipy (HiGHS LP/MILP
through `scipy.optimize`). Section numbers refer to the original write-up, `targets/uncentered-maximal-dimension/constructor_A.md`.

| File | Purpose | Output |
|---|---|---|
| `ball_common.py` | exact cap and lens volumes of Euclidean balls in $\mathbb R^n$ (regularised incomplete beta); marginal law of one coordinate | — |
| `ball_indicator.py` | ball basis, $f=1_{B(0,1)}$: level sets $B(0,R_t)$, $R_t=\sup\{a+r:\text{density}>t\}$, ratio $\int pt^{p-1}R_t^n$ (§6.1) | `ball_indicator.json`, `_stdout.txt` |
| `ball_slab.py` | ball basis, slab $1_{[0,1]}(x_1)$ per unit cross-section: $R_t$ from the exact Beta marginal, ratio, limit constant $C(p)$ (§6.2) | `ball_slab.json`, `_stdout.txt` |
| `cube_products.py` | cube basis, products $g^{\otimes n}$: $\rho(g)=\sup_s\|m_sg\|_p^p/\|g\|_p^p$ for indicator, Gaussian, $e^{-|y|}$ (§6.3) | `cube_products.json` |
| `fpl_lp_2d.py` | (FPL)/(PL) for 33 planar voxel sets ($24\times24$): LP over grid squares inside $V$ touching $\partial V$, MILP for exact partitions (§6.4) | `fpl_lp_2d.json`, `_stdout.txt` |
| `fpl_lp_nd.py` | same in $d=2,3$: 10 large planar sets ($48^2$), 10 sets in $10^3$, 300 random planar ($14^2$), 100 random 3D ($7^3$) (§6.4) | `fpl_lp_nd.json` (per family: count, worst excess, partition found), `_stdout.txt` |
| `kls_local_vs_global.py` | KLS set $[0,1]^2\setminus[\frac12,1]^2$: lower bounds for $t\lvert\{M1_E>t\}\rvert/\lvert E\rvert$, local vs global square operator (§6.5) | `kls_local_vs_global.json`, `_stdout.txt` |
| `lambda_newton.py` | question (b): $\kappa_n(\lambda)$ for $f=\min(1,\lvert x\rvert^{2-n})$; for $n=3$ the full ratio $\|M_\lambda f\|_p/\|f\|_p$ (§6.6) | `lambda_newton.json` |
| `crosspolytope_cube.py` | cube basis, $f=1_{\{\lVert x\rVert_1\le1\}}$: corner-cube density threshold $\rho^*=1/(1+\min\phi)=1.3107$ and Monte Carlo check ($n=100,400,1600$) (§4.4) | `crosspolytope_cube.json` |
| `check_lens.py` | validation of `lens_frac`: closed forms ($n=1,2,3$, 2000 random triples each) and Monte Carlo ($n=10$, $2\cdot10^5$ points) | `check_lens.json` |

Reproduce: `python3 <script>.py` in this folder (`ball_indicator.py` and `ball_slab.py` accept a list of dimensions as arguments).

Precision notes.
- Lens volumes: maximal absolute error against the closed forms is $5\cdot10^{-14}$ ($n=1,2,3$); Monte Carlo in $n=10$ agrees within one
  standard error in all five tested configurations (`check_lens.json`).
- $R_t$ is computed by bisection in the centre offset $a$ (the density $|B(ae_1,r)\cap B|/|B(ae_1,r)|$ is non-increasing in $a$, by
  Brunn–Minkowski for two symmetric bodies) and a 120-point grid plus bounded search in the radius $r$. The computed $R_t$ are therefore
  lower bounds, up to the search tolerance.
- Level-set integrals use the variable $L=-\log t$ and the trapezoid rule. At $n=1$ (exact value $\frac{p+1}{p-1}$) the ball-indicator
  run gives $5.0008/3.0002/1.6705$ for $p=1.5/2/4$, i.e. quadrature error $\le0.25\%$. For the slab the integrand has a boundary layer
  at $t\to1$; the grid is log-refined there (a first run with a uniform grid was 1.3% low; the stored json is from the refined run). At
  $n=800$ the slab ratio divided by $\sqrt{n+2}$ is within $0.3\%$ of the limit constant $C(p)$, which is computed by a separate
  one-dimensional quadrature.
- LP (§6.4): the admissible cubes are all grid-aligned cubes inside $V$ that share at least a corner point with a voxel outside $V$;
  these are admissible in the continuum statement. "excess" $=$ LP optimum$/|V|-1$; $|{\rm excess}|\le9\cdot10^{-15}$ in every case.
  The MILP (equality constraints, 0/1 variables, time limit 30 s in `fpl_lp_nd.py` and 60 s in `fpl_lp_2d.py`) was run on all 53
  structured sets and on every tenth random set (93 runs in total); every run returned an exact partition (solver status optimal).
- `kls_local_vs_global.py` maximises over a finite grid of squares (sides and positions), so the computed level sets are subsets of the
  true ones; the reported ratios are lower bounds up to the sample-grid quadrature ($h=1/64$ local, $h=1/32$ global).
- No file exceeds 40 KB; no arrays are stored.
