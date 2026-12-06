# gef-basins — COMPUTATION report: Monte Carlo study of the Morse–Smale structure of $U=\log|f|-|z|^2/2$

All statements below are **[numerical]**: evidence, not proof. Code and data: `targets/gef-basins/code_comp/`
(Section 9). Errors are 1σ unless stated otherwise; "95% bound" for an event never observed is the one-sided Poisson bound
$3.0/\text{exposure}$.

## 0. Summary

| quantity | estimate | theory / claim |
|---|---|---|
| intensity of zeros | 0.31826 ± 0.00007 | $1/\pi=0.31831$ |
| intensity of saddles | 0.42426 ± 0.00016 | $4/(3\pi)=0.42441$ |
| intensity of maxima | 0.10605 ± 0.00014 | $1/(3\pi)=0.10610$ |
| $\mathbb E S$ (Palm, zeros) | 2.6669 ± 0.0008 | $8/3=2.6667$ (C3) |
| $\mathbb E N$ (Palm, zeros) | 2.6669 ± 0.0008 (**$N=S$ at every one of 575,910 zeros**) | NSV: $8/3$; NOTE Thm B: $<8/3$ |
| loop saddles | **0** of 767,726 saddles with all 4 separatrices resolved; 95% bound $3.9\times10^{-6}$ per saddle | C4: $>0$ |
| double edges (two saddles joining the same two zeros) | **0** (same exposure; same bound) | C4: $>0$ |
| $\mathbb E^0_{\max}\deg$ | 8.001 ± 0.008 | 8 (C3) |
| $\mathbb E^0_{\max}M$ | 7.923 ± 0.007 (direct); $8-\mathbb E(\deg-M)=7.9223\pm0.0007$ | NOTE Thm B: $<8$ |
| $\mathbb P^0(M<\deg)$ | 0.0673 ± 0.0006 | |
| maxima of degree 1 or 2 | **0** of 191,895 (95% bound $1.6\times10^{-5}$); minimum degree observed 3 | |
| pendant zeros $\mathbb P(S=1)$ | 0.02545 ± 0.00021 | |

Main conclusions.

1. C1 and C3 are confirmed to the stated precision (relative errors $2\times10^{-4}$ for zeros, $4\times10^{-4}$ for saddles,
   $1.3\times10^{-3}$ for maxima, $3\times10^{-4}$ for $\mathbb E S$, $10^{-3}$ for $\mathbb E\deg$).
2. **No loop saddle and no double edge was ever observed** in the GEF (Section 4.3; with the second independent run, Section 7,
   the exposure doubles), nor in any designed configuration we tried (Section 6). Hence $\mathbb E N=\mathbb E S$ in our data. If
   $\mathbb E N<8/3$, the deficit is at most of order $10^{-5}$ (Section 4.3). The numerics do **not** support the first half
   of C4 ($\mathbb P(N_0<S_0)>0$). They do not exclude it either: such configurations may be large-deviation events with
   probability below $10^{-6}$ per saddle.
3. **$\mathbb E^0_{\max}M<8$ holds by a wide margin, through a mechanism that is not in NOTE §3: bridges.** A bridge is a saddle
   whose two *ascending* separatrices end at the same maximum $m$ (a "dual loop"). Its descending separatrices go to two distinct
   zeros $a\ne b$, and the boundary walk of the face of $m$ traverses the edge $a$–$b$ twice, so $b$ occupies two sectors at $m$
   and $M(m)<\deg(m)$. In 97.5% of cases one endpoint is a **pendant zero** ($S(a)=1$, its basin enclosed by the dual loop).
   Measured identity: **$\deg(m)-M(m)=\#\{\text{bridges at }m\}$ at all 12,938 maxima tested** (0 exceptions). An explicit,
   robust (hyperbolic) model is $g(z)=z\,e^{\beta z}$, $\beta>0$ (Section 5).
4. Tails: $N\le 6$ at every zero; $\mathbb P(N>4)=2.94(7)\times10^{-3}$, $\mathbb P(N>5)=2.1(6)\times10^{-5}$ (super-exponential
   decay). $\mathbb P(M>10)=0.188$, $\mathbb P(M>15)=0.0173$, $\mathbb P(M>20)=7.0\times10^{-4}$, with the ratio
   $\mathbb P(M>m+1)/\mathbb P(M>m)$ falling slowly from 0.55 to 0.48 over $m=15..20$; $\max M=25$, $\max\deg=29$.

## 1. Model, conventions, reproducibility

$f(z)=\sum_{n\ge0}\xi_n z^n/\sqrt{n!}$ with $\xi_n$ i.i.d. standard complex Gaussian ($\mathbb E|\xi_n|^2=1$),
$U=\log|f|-|z|^2/2$, $\nabla U=\overline{f'/f}-z$, $h=f'/f$, $\det\operatorname{Hess}U=1-|h'|^2$ at critical points (saddle iff
$|h'|>1$). $S(a)$, $N(a)$, $\deg(m)$, $M(m)$ are exactly as in NOTE §3. A *bridge* is a saddle whose two ascending separatrices
end at the same maximum. A *pendant zero* is a zero with $S(a)=1$; its unique saddle is necessarily a bridge, because the
boundary of $B(a)$ is then made of the two ascending separatrices of that saddle, and they must close up at one maximum.

**Seeds.** Sample `seed` uses `numpy.random.default_rng(seed).standard_normal(2K)` $=x$, $\xi_n=(x_{2n}+ix_{2n+1})/\sqrt2$,
$n<K$ (prefix-consistent in $K$; $K=871$ for the main runs, all omitted terms $<e^{-52}$ times the peak term on $|z|\le22.6$).
Coordinates below are in the plane of that sample.

## 2. Methods

* **Local patches.** For every $w\in\mathbb Z[i]$ with $|w|\le R+2$, $\tilde f_w(z)=f(w+z)e^{-z\bar w-|w|^2/2}$ (so
  $U(w+z)=\log|\tilde f_w(z)|-|z|^2/2$ exactly). The series is summed around its dominant index $\approx|w|^2$ in log form
  with adaptive stopping. 36 Taylor coefficients come from a 64-point DFT on $|z|=1.5$; points are evaluated in the patch of
  the nearest lattice point ($|z|\le0.71$).
* **Zeros:** eigenvalues of the degree-24 companion matrix per cell + Newton. **Critical points:** real 2-D Newton from 36
  starts per cell, partner search around points with $|\det\operatorname{Hess}|<0.2$, and an index check in every cell
  (winding of $f$ = #zeros, winding of $F=f'-\bar z f$ = #saddles − #maxima), with re-search in failing cells.
* **Separatrices:** from $s\pm10^{-6}v$ ($v$ = eigenvector), adaptive Dormand–Prince 5(4) in arc length (local error
  $10^{-10}$, step $\le0.05$), stopped on entering a *capture disk*. A capture disk is a disk around a zero (radius ≤ 0.3) or a
  maximum (≤ 0.02) on whose boundary the flow was verified to point inward. Spatial hashing is used; the minimum distance of
  each separatrix to every other saddle is recorded (to detect near saddle–saddle connections).
* **Windows.** Main runs: points computed in $|z|\le20.25$, separatrices traced from all saddles with $|s|<18.5$, statistics
  (Palm averages) over zeros, saddles and maxima in $|z|<12$ (margin 6.5; edge-length data in Section 3 show it suffices).
* **Estimators.** Palm means are ratio estimators $\sum_i X_i/\sum_i Y_i$ over samples $i$ (e.g. $\mathbb E S=\sum S/\sum
  \#\text{zeros}$), with delta-method errors from the between-sample variance (points within one sample are correlated;
  samples are independent). Window counts have mean exactly equal to the Palm expectation by stationarity.

Main run: 4000 samples, seeds 100000–103999, $R=19$; 1346 s wall time on 6 cores.

## 3. Validation

| check | result |
|---|---|
| patch values vs 60-digit evaluation (2 samples, $|z|\le18.5$) | rel. error ≤ $1.7\times10^{-13}$ (median $3\times10^{-14}$); $|\nabla U|$ error ≤ $9.3\times10^{-13}$ |
| zero / critical point positions vs high precision Newton | ≤ $1.8\times10^{-14}$ / ≤ $7.2\times10^{-15}$; $\det\operatorname{Hess}$ ≤ $1.1\times10^{-13}$ |
| stationarity of patches: $\mathbb E|b_n|^2n!$ | 0.92–1.03 (expected 1) |
| separatrix endpoints with tolerance $10^{-13}$, $\varepsilon=10^{-8}$, step ≤ 0.01 (570 saddles) | all 2280 endpoints identical |
| basin areas by flow assignment of a 0.04-grid (2 samples, 23 basins) | mean 3.1408 (sd 0.0046) and 3.1400 (sd 0.0095); $\pi$=3.1416, spread consistent with pixelisation of the boundaries |
| basin adjacency on the grid vs saddle graph | 0 missing, 0 unexplained |
| window winding of $f$ = #zeros, of $F$ = #saddles − #maxima (4000 samples) | exact in every sample |
| per-cell index check (after re-search) | 0 failing cells (7 failing cells before re-search, all repaired) |
| truncation flags / capture-disk failures / unresolved window saddles | 0 / 0 / 0 |
| Euler: $\#z-\#s+\#m$ in window | mean 0.020 ± 0.050 (boundary noise, sd 3.2) |
| $\sum_{a}S(a)-2\#\text{saddles}$ in window | mean 0.11 ± 0.10 |
| $\sum_m\deg(m)-2\#\text{saddles}$ in window | mean −0.02 ± 0.28 |
| Palm law of $D=\det\operatorname{Hess}$ at critical points, density $\frac35\cdot 8|D|/(3-D)^3$, $D<1$ | $\chi^2=62.5$, 59 dof (959,621 points); maxima fraction 0.19997 (theory 0.2); $\mathbb P(|D|<0.1)$ = 0.00184 vs 0.00178 |
| rotation invariance: angle of the descending direction (12 bins) | $\chi^2=14.7$, 11 dof |
| radial uniformity (4 equal-area annuli) | deviations ≤ 0.26% (zeros, saddles), ≤ 0.7% (maxima) |
| closeness to saddle–saddle connections | min over 3.07M window separatrices of the distance to another saddle: $2.7\times10^{-5}$ (≫ integration error); counts per half-decade ($10^{-5}$ … $10^{-2}$): 2, 4, 12, 52, 245, 997 — no accumulation at 0 (consistent with C2) |
| edge lengths vs margin 6.5 | zero–saddle edges ≤ 2.70; maximum–saddle edges ≤ 8.0, fraction > 6: $1.7\times10^{-4}$, so the possible bias of $\mathbb E\deg$ is < 0.0013 |

## 4. Results (main run)

### 4.1 Intensities — see Section 0. Ratios: saddles/zeros 1.33307 ± 0.00053 (4/3), maxima/zeros 0.33320 ± 0.00046 (1/3).

### 4.2 $S$ and $N$ at zeros (Palm)

$\mathbb E S=2.6669\pm0.0008$; independently $2\,\#\text{saddles}/\#\text{zeros}=2.6661\pm0.0011$. $\operatorname{Var}S=0.482$.
**$S(a)=N(a)$ for all 575,910 window zeros**, so $\mathbb E N=\mathbb E S$ and the distributions coincide:

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | ≥7 |
|---|---|---|---|---|---|---|---|
| $\mathbb P(N=n)$ | 0.02545(21) | 0.38389(61) | 0.49193(69) | 0.09579(38) | 0.00292(7) | $2.1(6)\times10^{-5}$ | 0 of 575,910 |
| $\mathbb P(N>n)$ | 0.9745(2) | 0.5907(6) | 0.0987(4) | $2.94(7)\times10^{-3}$ | $2.1(6)\times10^{-5}$ | 0 | |

$\log\mathbb P(N=n)$ for $n=4,5,6$ is $-2.35,-5.84,-10.8$; the second difference is about $-1.4$, i.e. roughly Gaussian
decay in $n$.

### 4.3 Loop saddles, double edges, and the deficit $8/3-\mathbb E N$

Loop saddles: 0. Saddles in a double edge: 0. Exposure: 767,726 window saddles, all with four resolved separatrices; 95%
bounds: $3.9\times10^{-6}$ per saddle, $1.7\times10^{-6}$ per unit area, $5.2\times10^{-6}$ for $\mathbb P(S\ne N)$ per zero. Since
$\mathbb E N=8/3-\mathbb E(S-N)$ and $S\le6$ at every observed zero, $8/3-\mathbb E N\lesssim6\times5.2\times10^{-6}\approx3\times
10^{-5}$ (95%), *assuming* events with $S\neq N$ have $S-N\le6$. Pooled with the second run: Section 7.

Contrast with the dual (maximum–saddle) graph: bridges (dual loops) occur at $1.955(17)\%$ of saddles, and $54.1\%$ of saddles
belong to a dual multi-edge (two maxima joined by ≥ 2 saddles). The zero–saddle graph, by contrast, was always simple.

### 4.4 Maxima: $\deg$ and $M$ (Palm over maxima)

$\mathbb E\deg=8.0011\pm0.0076$ ($\operatorname{Var}=10.19$); $\mathbb E M=7.9234\pm0.0072$ ($\operatorname{Var}=9.19$);
$\mathbb E(\deg-M)=0.0777\pm0.0007$, so with the exact $\mathbb E\deg=8$ as control variate $\mathbb E M=7.9223\pm0.0007$, i.e.
$8-\mathbb E M>100\sigma$. Histogram of $\deg-M$: 0: 178,985; 1: 11,209; 2: 1449; 3: 211; 4: 37; 5: 4.

| $k$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\mathbb P(\deg=k)$ | .0398 | .0767 | .1109 | .1321 | .1362 | .1229 | .1058 | .0821 | .0614 | .0424 | .0293 | .0208 | .0142 |

(errors 0.0005–0.0008; $\deg\in[3,29]$, $M\in[3,25]$; no maximum of degree 1 or 2 among 191,895.)

| $m$ | 5 | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
|---|---|---|---|---|---|---|---|---|
| $\mathbb P(M>m)$ | 0.7726(10) | 0.3808(11) | 0.1882(9) | 0.0795(6) | 0.0298(4) | $9.6(2)\times10^{-3}$ | $2.84(12)\times10^{-3}$ | $7.0(6)\times10^{-4}$ |
| $\mathbb P(\deg>m)$ | 0.7726(10) | 0.3814(11) | 0.1936(9) | 0.0898(7) | 0.0398(5) | 0.0161(3) | $6.24(18)\times10^{-3}$ | $2.35(11)\times10^{-3}$ |

## 5. Bridges and pendant zeros: the mechanism behind $\mathbb E M<8$

* Rates: pendant zeros $\mathbb P(S=1)=0.02545(21)$; bridges $0.01955(17)$ per saddle $=0.0261$ per zero. Per unit area:
  $\mathbb E(\deg-M)\cdot\frac1{3\pi}=0.00824$ vs bridges $0.00829$.
* Identity check (`verify_bridges.py`, 600 further samples, window 8, separatrices traced to radius 15.5): for **all 12,938**
  maxima whose saddles are fully resolved, $\deg(m)-M(m)$ equals the number of bridges at $m$. Bridges per maximum: 0: 12,111;
  1: 720; 2: 92; 3: 14; 4: 1. Of the 950 bridges, 926 (97.5%) have a pendant endpoint; the rest enclose a larger tree.
* Three clean GEF examples (pendant zero $a$, bridge saddle $s$, other zero $b$, maximum $m$; $D=\det\operatorname{Hess}$;
  "sep." = minimum distance of the separatrices of $s$ to any other saddle):

| seed | $a$ | $s$ ($D_s$) | $b$ | $m$ ($D_m$) | sep. |
|---|---|---|---|---|---|
| 100014 | (−8.18486, 0.48993) | (−8.47595, 0.94788) (−35.3) | (−8.83610, 1.42121) | (−9.05032, −0.90261) (0.911) | 0.94 |
| 100012 | (−7.13325, 3.71360) | (−6.90036, 4.36671) (−9.22) | (−6.72633, 5.17463) | (−8.77175, 3.64321) (0.943) | 0.80 |
| 100001 | (−6.44752, −7.84834) | (−5.94186, −8.53467) (−2.09) | (−5.35568, −9.42249) | (−7.83887, −5.90368) (0.898) | 0.73 |

  Picture of the first one: `code_comp/results/pendant_example.png`. The orange basin of $a$ is enclosed by the two red
  ascending separatrices of $s$, both ending at $m$; blue lines are descending separatrices. 7386 pendant zeros were seen in the
  main run; 40 are stored with coordinates in `results/mc_main_examples.json`.
* **Explicit robust model** (`pendant_model.py`): $g(z)=z\,e^{\beta z}$, $U=\log|z|+\beta x-|z|^2/2$, $\beta>0$. The critical
  points solve $x^2-\beta x-1=0$, $y=0$: a saddle $s=(\beta-\sqrt{\beta^2+4})/2$ ($|h'|=s^{-2}>1$) and a maximum
  $m=(\beta+\sqrt{\beta^2+4})/2$ ($|h'|=m^{-2}<1$); there are no others. Direct ODE integration for
  $\beta\in\{0.3,0.6,1,1.5,2.5\}$ shows the following. Both ascending separatrices of $s$ end at $m$. The closed curve they
  form winds once around 0 and encloses area $3.14156$ ($\pi$ up to the stopping tolerance). The descending separatrices go
  to 0 and to $-\infty$. $D_s=-0.82,-2.26,-5.85,-15.0,-65.0$ and $D_m=0.45,0.69,0.85,0.94,0.98$, so the configuration is
  hyperbolic. In a $C^2$-close GEF sample (support theorem) the outer descending separatrix ends at some zero $b\ne0$ (it
  cannot enter the enclosed basin of 0). The face of the maximum near $m$ then traverses the edge $0$–$b$ twice, so
  $M<\deg$ there. This is the configuration suggested in NOTE C4 ($g=z e^{P}$ with $P$ linear). It gives the $M$-half of
  C4, but it gives no loop or double edge.

## 6. Targeted searches for loop saddles / double edges

All searches use the same tracer and count only saddles with four resolved separatrices.

1. **Hole + dipole** (`search_configs.py`). Polynomial with zeros on the triangular lattice of density $1/\pi$ in $|z|<14$,
   none in $|z|<r_h$, plus zeros at $\pm d$. Grid: $r_h\in\{2,2.5,3,3.5\}$, $d\in[1.2,2.7]$, two lattice orientations,
   36 configurations. Result: 0 loops, 0 double edges near the centre. The hoped-for "lens" (maximum between the two zeros,
   saddles above and below joining them) never forms. Instead a single central maximum appears whose face wraps around the
   hole, and the inserted zeros attach outward (e.g. $r_h=3$, $d=1.8$: saddles at $\pm2.32$ join $\pm1.8$ to the lattice zeros
   $\pm3.81$, and both of their ascending separatrices go to the central maximum, i.e. they are bridges).
2. **Perturbed lattices** (`search_lattice.py`). Zeros = triangular lattice (density $1/\pi$, spacing 1.905) + i.i.d. complex
   Gaussian displacements of size $\sigma$ (bounded potential fluctuations, unlike Poisson zeros). 60 samples per $\sigma$.

| $\sigma$ | resolved saddles | loops | double edges | $\mathbb E S$ | $\mathbb P(S=1)$ | $\mathbb E\deg$ | maxima/zeros |
|---|---|---|---|---|---|---|---|
| 0.3 | 11,414 | 0 | 0 | 2.70 | 0.087 | 7.8 | 0.26 |
| 0.6 | 9,922 | 0 | 0 | 2.39 | 0.117 | 12.7 | 0.14 |
| 1.0 | 9,171 | 0 | 0 | 2.30 | 0.144 | 15.8 | 0.11 |
| 1.5 | 8,404 | 0 | 0 | 2.21 | 0.183 | 19.2 | 0.08 |
| 2.5 | 7,674 | 0 | 0 | 2.12 | 0.238 | 24.0 | 0.05 |

   More disorder gives fewer maxima, larger faces and more pendant zeros, but never a loop or a double edge (46,585 saddles in
   total). Planar consistency failures at $\sigma\ge1.5$ (32 and 88 nodes) occur where faces (mean degree 19–24) extend beyond
   the traced region. They do not affect the loop/double counts, which use resolved saddles only.
3. **Tilted GEF** ($f e^{-\bar v z}$, $|v|=1,2$) and **Poisson zeros**: maxima become very rare (huge faces, many escaping
   separatrices); no loops or double edges; not useful.
4. **Near-degenerate saddle–maximum pairs** (`young_pairs.py`, 1500 GEF samples, window 7). A heuristic says a saddle–maximum
   pair born at a fold on a ridge should create a degree-1 face (loop) or a degree-2 face (lens). We collected all 215
   saddles with $|D_s|<0.15$; 213 are joined to the nearest maximum. The young maximum has degree 3–13 (histogram from 3: 32,
   51, 32, 32, 25, 17, 14, 5, 3, 2, 2; mean 5.7, versus 8 overall). There is no loop and no lens. The youngest pair
   ($D=\mp0.0065$, distance 0.008, seed 300863) has degree 8. Interpretation: folds occur on ridges along which ascending
   separatrices of several saddles have already merged, and the new maximum inherits at least two of them.

## 7. Second independent run (replication and planar consistency)

(Filled in below after completion.)

## 8. What the numerics do and do not show

**They show (with the stated precision):** the intensities (C1), $\mathbb E S=8/3$ and $\mathbb E^0\deg=8$ (C3);
$\mathbb E^0M<8$ by more than 100σ, caused exactly by bridges (pendant zeros in 97.5% of cases), which are common (2.5% of
zeros) and robust; loops and double edges are absent from about $1.5\times10^6$ GEF saddles (Section 7) and from every
designed configuration, so $\mathbb E N$ agrees with $8/3$ to within $\sim10^{-5}$ (deficit) and $\pm0.0008$ (statistical).

**They do not show:** that loops or double edges have probability zero (they could be rare large-deviation configurations,
e.g. requiring zero-free holes, with probability $\ll10^{-6}$ per saddle); any rigorous statement; anything beyond the window
and truncation checks listed. Window effects were checked through the margins and identities in Section 3.

**Suggestions for the other roles.** (i) For $\mathbb E^0_{\max}M<8$, use the bridge/pendant configuration
($g=z e^{\beta z}$, Section 5): it needs no loop or double adjacency. NOTE §3 should list bridges as a third way to get
$M<\deg$. (ii) For $\mathbb E N_0<8/3$ an explicit robust loop or lens is required, and the numerics give no example. It may
be worth trying to prove the opposite: that the zero–saddle graph is a.s. simple (no loops, no double edges), equivalently that
every face has at least three distinct zeros. Together with C2 and C3 this would give $\mathbb E N_0=8/3$ exactly.

## 9. Files (`targets/gef-basins/code_comp/`)

| file | content |
|---|---|
| `gefms.py` | core library (patches, zeros, critical points, index checks, capture disks, tracers) |
| `pipeline.py` | one sample → structure; graph statistics; planar consistency checks |
| `validate.py` | single-sample validation → `results/validation.json` |
| `run_mc.py` | parallel Monte Carlo driver (`python3 run_mc.py 4000 100000 6 main 19 18.5 12`; `... v2` mode) |
| `analyze.py` | estimators and error bars → `results/summary_<tags>.json` |
| `verify_bridges.py` | identity $\deg-M=\#$bridges → `results/bridges_check.json` |
| `pendant_model.py` | explicit model $z e^{\beta z}$ → `results/pendant_model.json` |
| `search_configs.py`, `search_lattice.py` | designed configurations → `results/search_hole_dipole.json`, `results/lattice_s*.json` |
| `young_pairs.py` | near-degenerate pairs → `results/young_pairs.json` |
| `make_figure.py` | `results/pendant_example.png` |
| `results/mc_main.npz`, `results/mc_v2.npz` | per-sample totals and histograms of the two runs |
