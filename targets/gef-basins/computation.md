# gef-basins — COMPUTATION report: Monte Carlo study of the Morse–Smale structure of $U=\log|f|-|z|^2/2$

All statements below are **[numerical]**: evidence, not proof. Code and data: `targets/gef-basins/code_comp/`
(Section 9). Errors are 1σ unless stated otherwise. For rare events, intervals are exact Poisson 95% intervals; for an
event never observed, the "95% bound" is $3.0/\text{exposure}$.

## 0. Summary

Two independent runs of 4000 GEF samples each (seeds 100000–103999 and 200000–203999), pooled; Palm statistics are taken in the
window $|z|<12$, and the loop / double-edge search also covers every saddle in $|z|<18.5$ whose four separatrices are resolved.

| quantity | estimate | theory / claim |
|---|---|---|
| intensity of zeros | 0.31832 ± 0.00005 | $1/\pi=0.31831$ |
| intensity of saddles | 0.42438 ± 0.00011 | $4/(3\pi)=0.42441$ |
| intensity of maxima | 0.10608 ± 0.00010 | $1/(3\pi)=0.10610$ |
| $\mathbb E S$ (Palm, zeros) | 2.6668 ± 0.0006 | $8/3=2.6667$ (C3) |
| $\mathbb E N$ (Palm, zeros), direct | 2.6668 ± 0.0006 ($S\ne N$ at 1 of 1,152,023 window zeros) | NSV: $8/3$; NOTE Thm B: $<8/3$ |
| $8/3-\mathbb E N$ from the rate of double edges | $2.1\times10^{-6}$ (95%: $0.26$–$7.7\times10^{-6}$) | NOTE Thm B: $>0$ |
| **double edges** (two saddles joining the same two zeros) | **2** among 2,506,802 resolved saddles: $8.0\times10^{-7}$ per saddle (95%: $0.97$–$29\times10^{-7}$) | C4: $>0$ |
| **loop saddles** | **0** among the same 2,506,802; 95% bound $1.2\times10^{-6}$ per saddle | C4: $>0$ |
| $\mathbb E^0_{\max}\deg$ | 8.0003 ± 0.0054 | 8 (C3) |
| $\mathbb E^0_{\max}M$ | 7.9226 ± 0.0051 (direct); $8-\mathbb E(\deg-M)=7.9223\pm0.0005$ | NOTE Thm B: $<8$ |
| $\mathbb P^0(M<\deg)$ | 0.0675 ± 0.0004 | |
| maxima of degree 1 / degree 2 | 0 / 1 among 383,906 window maxima (the degree-2 one is a lens; 2 lens maxima seen in all) | |
| pendant zeros $\mathbb P(S=1)$; bridges per saddle | 0.02536 ± 0.00015; 0.01946 ± 0.00012 | |

Main conclusions.

1. C1 and C3 are confirmed to the stated precision (relative errors $1.6\times10^{-4}$ for zeros, $2.6\times10^{-4}$ for
   saddles, $10^{-3}$ for maxima, $2\times10^{-4}$ for $\mathbb E S$, $7\times10^{-4}$ for $\mathbb E\deg$).
2. **Double edges exist, but they are very rare.** Two were found, at seeds 201963 and 203040 (Section 6). Both are robust to
   changes of window and tolerances, and both were confirmed by an independent computation (direct series summation,
   30-digit Newton, a high-order integrator). Both have the same shape: a **thin lens**. Its face is the face of a maximum of
   degree 2, lying between two zeros about 2.5 apart and bounded by two saddles. The saddle–maximum–saddle triple is
   nearly collinear and nearly degenerate ($|\det\operatorname{Hess}|\le0.023$ at all three points; saddle–maximum distances
   0.04–0.09), i.e. it sits close to a cusp. The rate is $\approx8\times10^{-7}$ per saddle. Hence $\mathbb P(N_0<S_0)\approx
   2\times10^{-6}$ and $8/3-\mathbb E N\approx2\times10^{-6}$. A targeted hunt found no further lens near 2246 near-degenerate
   maxima; including it gives $1.2\times10^{-6}$ (Section 6.3). Either value is far below the statistical error of any direct
   estimate of $\mathbb E N$ ($6\times10^{-4}$ here), which is why $\mathbb E N$ and $\mathbb E S$ agree to all digits in the
   table.
   **Loop saddles and degree-1 maxima were never observed.**
3. An **explicit lens** in closed form (Section 6.4): $g(z)=(z^2-1)\exp(0.51z^2+0.58z^4+0.23z^6)$. In it, the saddles $\pm0.2393\,i$
   both join the zeros $-1$ and $+1$, and the maximum at 0 has degree 2. All the critical points involved are non-degenerate
   and the separatrices end at the zeros, so this is an open condition. The margin is small, though: the lens survives all 20
   random non-symmetric perturbations of size $10^{-4}$ but none of 20 at size $3\times10^{-3}$ (Section 6.4). This matches
   the GEF rate: lenses need a near-cusp configuration.
4. **$\mathbb E^0_{\max}M<8$ holds by a wide margin ($8-\mathbb EM=0.0777\pm0.0005$), through a mechanism that is not in
   NOTE §3: bridges.** A bridge is a saddle whose two *ascending* separatrices end at the same maximum $m$ (a "dual loop").
   Its descending separatrices go to two distinct zeros $a\ne b$, and the boundary walk of the face of $m$ traverses the edge
   $a$–$b$ twice, so $M(m)<\deg(m)$. In 97.5% of cases one endpoint is a **pendant zero** ($S(a)=1$). Measured identity:
   $\deg(m)-M(m)=\#\{\text{bridges at }m\}$ at all 12,938 maxima tested. An explicit robust (hyperbolic) model is
   $g(z)=z\,e^{\beta z}$, $\beta>0$ (Section 5). Lenses do not lower $M$.
5. Tails: $N\le6$ at every zero; $\mathbb P(N>4)=2.97(5)\times10^{-3}$, $\mathbb P(N>5)=1.7(4)\times10^{-5}$ (faster than
   exponential). $\mathbb P(M>10)=0.1885(7)$, $\mathbb P(M>15)=0.0170(2)$, $\mathbb P(M>20)=7.1(4)\times10^{-4}$. The ratio
   $\mathbb P(M>m+1)/\mathbb P(M>m)$ falls slowly, from 0.56 to 0.49 over $m=15..20$. $\max M=26$, $\max\deg=31$.

## 1. Model, conventions, reproducibility

$f(z)=\sum_{n\ge0}\xi_n z^n/\sqrt{n!}$ with $\xi_n$ i.i.d. standard complex Gaussian ($\mathbb E|\xi_n|^2=1$),
$U=\log|f|-|z|^2/2$, $\nabla U=\overline{f'/f}-z$, $h=f'/f$, $D:=\det\operatorname{Hess}U=1-|h'|^2$ at critical points
(saddle iff $|h'|>1$). $S(a)$, $N(a)$, $\deg(m)$, $M(m)$ are as in NOTE §3. A *double edge* is a pair of zeros $a\ne b$ joined by
at least two saddles; a *lens* is a double edge whose two saddles bound the face of one maximum of degree 2. A *bridge* is a
saddle whose two ascending separatrices end at the same maximum. A *pendant zero* is a zero with $S(a)=1$. Its unique saddle is
necessarily a bridge, because the boundary of $B(a)$ then consists of the two ascending separatrices of that saddle, and they
must close up at one maximum.

**Seeds.** Sample `seed` uses `numpy.random.default_rng(seed).standard_normal(2K)` $=x$, $\xi_n=(x_{2n}+ix_{2n+1})/\sqrt2$,
$n<K$ (prefix-consistent in $K$; $K=871$ for the runs, all omitted terms $<e^{-52}$ times the peak term on $|z|\le22.6$).
Coordinates below are in the plane of that sample.

## 2. Methods

* **Local patches.** For every $w\in\mathbb Z[i]$ with $|w|\le R+2$, $\tilde f_w(z)=f(w+z)e^{-z\bar w-|w|^2/2}$ (so
  $U(w+z)=\log|\tilde f_w(z)|-|z|^2/2$ exactly). The series is summed around its dominant index $\approx|w|^2$ in log form
  with adaptive stopping. 36 Taylor coefficients come from a 64-point DFT on $|z|=1.5$; points are evaluated in the patch of
  the nearest lattice point ($|z|\le0.71$).
* **Zeros:** eigenvalues of the degree-24 companion matrix per cell, then Newton. **Critical points:** real 2-D Newton from
  36 starts per cell, a partner search around points with $|D|<0.2$, and an index check in every cell (winding of $f$ =
  #zeros, winding of $F=f'-\bar z f$ = #saddles − #maxima), with re-search in failing cells.
* **Separatrices:** started from $s\pm10^{-6}v$ ($v$ an eigenvector) and integrated with adaptive Dormand–Prince 5(4) in
  arc length (local error $10^{-10}$, step $\le0.05$). Integration stops on entering a *capture disk*: a disk around a zero
  (radius ≤ 0.3) or a maximum (≤ 0.02) on whose boundary the flow was verified to point inward. The second run records the
  exact crossing point of the capture circle, which gives the cyclic order of arrivals at every zero and maximum. The minimum
  distance of each separatrix to every other saddle is recorded, to detect near saddle–saddle connections.
* **Windows.** Points are computed in $|z|\le20.25$, and separatrices are traced from all saddles with $|s|<18.5$. Palm
  statistics use zeros, saddles and maxima in $|z|<12$ (margin 6.5). The loop / double-edge search (second run) uses every
  saddle in $|s|<18.5$ with four resolved separatrices; the first run searched the window only.
* **Estimators.** Palm means are ratio estimators $\sum_i X_i/\sum_i Y_i$ over samples $i$ (e.g. $\mathbb E S=\sum S/\sum
  \#\text{zeros}$). Errors are delta-method errors from the between-sample variance: points within one sample are
  correlated, while samples are independent.

Run 1: 4000 samples, 1346 s on 6 cores. Run 2: 4000 samples, 3575 s on 6 cores of a shared machine (slower tracer with exact
capture-circle crossings, plus the planar checks of Section 3).

## 3. Validation

| check | result |
|---|---|
| patch values vs 60-digit evaluation (2 samples, $|z|\le18.5$) | rel. error ≤ $1.7\times10^{-13}$ (median $3\times10^{-14}$); $|\nabla U|$ error ≤ $9.3\times10^{-13}$ |
| zero / critical point positions vs high-precision Newton | ≤ $1.8\times10^{-14}$ / ≤ $7.2\times10^{-15}$; $D$ ≤ $1.1\times10^{-13}$ |
| stationarity of patches: $\mathbb E|b_n|^2n!$ | 0.92–1.03 (expected 1) |
| separatrix endpoints with tolerance $10^{-13}$, $\varepsilon=10^{-8}$, step ≤ 0.01 (570 saddles) | all 2280 endpoints identical |
| basin areas by flow assignment of a 0.04-grid (2 samples, 23 basins) | mean 3.1408 (sd 0.0046) and 3.1400 (sd 0.0095); $\pi$=3.1416, spread consistent with pixelisation |
| basin adjacency on the grid vs saddle graph | 0 missing, 0 unexplained |
| window winding of $f$ = #zeros, of $F$ = #saddles − #maxima (8000 samples) | exact in every sample |
| per-cell index check (after re-search) | 0 failing cells (16 failing before re-search, all repaired) |
| truncation flags / capture-disk failures / unresolved window saddles | 0 / 0 / 0 |
| Euler: $\#z-\#s+\#m$ in window (pooled) | mean 0.008 ± 0.036 (boundary noise, sd 3.2) |
| $\sum_{a}S(a)-2\#\text{saddles}$ in window | mean 0.06 ± 0.07 |
| $\sum_m\deg(m)-2\#\text{saddles}$ in window | mean −0.04 ± 0.19 |
| Palm law of $D$ at critical points, density $\frac35\cdot 8|D|/(3-D)^3$, $D<1$ | $\chi^2=53.6$, 59 dof (1,919,769 points); maxima fraction 0.19998 (theory 0.2); $\mathbb P(|D|<0.1)$ = 0.00180 vs 0.00178 |
| rotation invariance: angle of the descending direction (12 bins) | $\chi^2=14.0$, 11 dof |
| radial uniformity (4 equal-area annuli, pooled) | deviations ≤ 0.18% (zeros, saddles), ≤ 0.47% (maxima) |
| closeness to saddle–saddle connections | min over 6.1M window separatrices of the distance to another saddle: $1.8\times10^{-6}$ (≫ integration error); counts per half-decade from $10^{-6}$: 1, 1, 4, 8, 27, 109, 469, 2008 — roughly linear in the distance, no accumulation at 0 (consistent with C2) |
| edge lengths vs margin 6.5 | zero–saddle edges ≤ 2.70; maximum–saddle edges ≤ 8.15, fraction > 6: $1.8\times10^{-4}$, so the possible bias of $\mathbb E\deg$ is < 0.0013 |
| planar cyclic order (run 2): around each window zero, consecutive (counterclockwise) separatrix arrivals must agree on the maximum whose face lies between them; around each window maximum, the zero labels on the two sides of the arrivals must balance (necessary for them to chain into one cycle) | 1 zero and 1 maximum fail at $R=19$. Both are window-margin effects: an ascending separatrix of length ≈ 8 from near $|z|=12.5$ leaves the traced disk. Both pass when recomputed with $R=24$ (`check_cyc.py`, seeds 202871, 201709) |
| $M$ from the sectors around each maximum vs $M$ from the saddle list (run 2) | identical at all 192,011 window maxima; $M>\deg$ never |

## 4. Results (pooled, 8000 samples)

### 4.1 Intensities — see Section 0. Ratios: saddles/zeros 1.33319 ± 0.00038 (4/3), maxima/zeros 0.33325 ± 0.00033 (1/3).

The two runs agree: zeros 0.31826(7) / 0.31837(7); saddles 0.42426(16) / 0.42449(16); maxima 0.10605(14) / 0.10611(14);
$\mathbb E S$ 2.6669(8) / 2.6667(8); $\mathbb E\deg$ 8.0011(76) / 7.9996(76); $\mathbb E(\deg-M)$ 0.0777(7) / 0.0777(7); bridges per
saddle 0.01955(17) / 0.01938(17).

### 4.2 $S$ and $N$ at zeros (Palm)

$\mathbb E S=2.6668\pm0.0006$; independently, $2\,\#\text{saddles}/\#\text{zeros}=2.6664\pm0.0008$. $\operatorname{Var}S=0.483$.
$S(a)=N(a)$ at all but one of the 1,152,023 window zeros. The exception is zero $a$ of the lens at seed 203040: its partner $b$
lies outside the window, so the window sum of $S-N$ is 1. The distributions of $S$ and $N$ therefore coincide to the shown
precision:

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | ≥7 |
|---|---|---|---|---|---|---|---|
| $\mathbb P(N=n)$ | 0.02536(15) | 0.38438(44) | 0.49134(48) | 0.09594(27) | 0.00296(5) | $1.7(4)\times10^{-5}$ | 0 of 1,152,023 |
| $\mathbb P(N>n)$ | 0.9746(2) | 0.5903(4) | 0.0989(3) | $2.97(5)\times10^{-3}$ | $1.7(4)\times10^{-5}$ | 0 | |

$\log\mathbb P(N=n)$ for $n=4,5,6$ is $-2.34,-5.82,-10.96$. The second difference is $-1.7\pm0.2$, i.e. roughly Gaussian decay
in $n$.

### 4.3 Loop saddles, double edges, and the deficit $8/3-\mathbb E N$

* Exposure: 767,726 resolved window saddles (run 1) plus 1,739,076 resolved saddles in $|s|<18.5$ (run 2), i.e. 2,506,802.
* **Loop saddles: 0** (95% bound $1.2\times10^{-6}$ per saddle).
* **Double edges: 2** (seeds 201963 and 203040, both in run 2; one in the window). The rate is $8.0\times10^{-7}$ per saddle
  (95%: $9.7\times10^{-8}$–$2.9\times10^{-6}$), i.e. $1.06\times10^{-6}$ per zero. Each double edge lowers $N$ by one at each
  of its two zeros, so $\mathbb P(N_0<S_0)\approx\mathbb E(S-N)\approx2.1\times10^{-6}$ (95%: $2.6\times10^{-7}$–$7.7\times10^{-6}$).
  Undetected loops could add at most $\approx3\times10^{-6}$ (95%).
* Hence $\mathbb E N=8/3-\delta$ with $\delta\approx2\times10^{-6}$, and $\delta<1.1\times10^{-5}$ at about 95%. The deficit is
  positive (by the examples) but about 300 times smaller than the statistical error of the direct estimate of $\mathbb E N$.
  The targeted hunt of Section 6.3 found no further lens; folding it in under a mild assumption gives
  $\delta\approx1.2\times10^{-6}$ (95%: $1.5\times10^{-7}$–$4.3\times10^{-6}$).
* Both double edges are thin lenses (Section 6). No double edge enclosing other zeros or maxima was found.
* Contrast with the dual (maximum–saddle) graph: bridges (dual loops) occur at $1.946(12)\%$ of saddles, and about half of all
  saddles belong to a dual multi-edge (two maxima joined by ≥ 2 saddles; 54.1% in run 1). The zero–saddle graph is simple
  except at the $10^{-6}$ level.

### 4.4 Maxima: $\deg$ and $M$ (Palm over maxima)

$\mathbb E\deg=8.0003\pm0.0054$ ($\operatorname{Var}=10.18$); $\mathbb E M=7.9226\pm0.0051$ ($\operatorname{Var}=9.18$);
$\mathbb E(\deg-M)=0.0777\pm0.0005$. With the exact $\mathbb E\deg=8$ as control variate, $\mathbb E M=7.9223\pm0.0005$, i.e.
$8-\mathbb E M>150\sigma$. Histogram of $\deg-M$: 0: 357,986; 1: 22,584; 2: 2848; 3: 413; 4: 64; 5: 10; 6: 1.

| $k$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\mathbb P(\deg=k)$ | $2.6\times10^{-6}$ (1 max) | .0395 | .0772 | .1112 | .1320 | .1355 | .1237 | .1051 | .0819 | .0611 | .0427 | .0297 | .0209 | .0141 |

(errors 0.0003–0.0006; $\deg\in[2,31]$, $M\in[2,26]$; no maximum of degree 1 among 383,906; the single degree-2 maximum is the
lens maximum of seed 203040, and the lens maximum of seed 201963 lies outside the window.)

| $m$ | 5 | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
|---|---|---|---|---|---|---|---|---|
| $\mathbb P(M>m)$ | 0.7721(7) | 0.3803(8) | 0.1885(7) | 0.0795(5) | 0.0296(3) | $9.58(16)\times10^{-3}$ | $2.79(8)\times10^{-3}$ | $7.1(4)\times10^{-4}$ |
| $\mathbb P(\deg>m)$ | 0.7721(7) | 0.3809(8) | 0.1939(7) | 0.0901(5) | 0.0394(3) | 0.0159(2) | $6.12(13)\times10^{-3}$ | $2.23(8)\times10^{-3}$ |

## 5. Bridges and pendant zeros: the mechanism behind $\mathbb E M<8$

* Rates (pooled): pendant zeros $\mathbb P(S=1)=0.02536(15)$; bridges $0.01946(12)$ per saddle $=0.0259$ per zero. Per unit
  area, $\mathbb E(\deg-M)\cdot\frac1{3\pi}=0.00824$ vs bridges $0.00826$.
* Identity check (`verify_bridges.py`, 600 further samples, window 8, separatrices traced to radius 15.5): at **all 12,938**
  maxima whose saddles are fully resolved, $\deg(m)-M(m)$ equals the number of bridges at $m$. Bridges per maximum: 0: 12,111;
  1: 720; 2: 92; 3: 14; 4: 1. Of the 950 bridges, 926 (97.5%) have a pendant endpoint; the rest enclose a larger tree.
* Three clean GEF examples (pendant zero $a$, bridge saddle $s$, other zero $b$, maximum $m$; "sep." = minimum distance of the
  separatrices of $s$ to any other saddle):

| seed | $a$ | $s$ ($D_s$) | $b$ | $m$ ($D_m$) | sep. |
|---|---|---|---|---|---|
| 100014 | (−8.18486, 0.48993) | (−8.47595, 0.94788) (−35.3) | (−8.83610, 1.42121) | (−9.05032, −0.90261) (0.911) | 0.94 |
| 100012 | (−7.13325, 3.71360) | (−6.90036, 4.36671) (−9.22) | (−6.72633, 5.17463) | (−8.77175, 3.64321) (0.943) | 0.80 |
| 100001 | (−6.44752, −7.84834) | (−5.94186, −8.53467) (−2.09) | (−5.35568, −9.42249) | (−7.83887, −5.90368) (0.898) | 0.73 |

  Picture of the first: `code_comp/results/pendant_example.png`. The orange basin of $a$ is enclosed by the two red ascending
  separatrices of $s$, both ending at $m$; blue lines are descending separatrices. About 7400 pendant zeros occur per run;
  40 per run are stored with coordinates in `results/mc_main_examples.json` and `results/mc_v2_examples.json`.
* **Explicit robust model** (`pendant_model.py`): $g(z)=z\,e^{\beta z}$, $U=\log|z|+\beta x-|z|^2/2$, $\beta>0$. The critical
  points solve $x^2-\beta x-1=0$, $y=0$: a saddle $s=(\beta-\sqrt{\beta^2+4})/2$ ($|h'|=s^{-2}>1$) and a maximum
  $m=(\beta+\sqrt{\beta^2+4})/2$ ($|h'|=m^{-2}<1$); there are no others. Direct ODE integration for
  $\beta\in\{0.3,0.6,1,1.5,2.5\}$ gives the following. Both ascending separatrices of $s$ end at $m$. The closed curve they
  form winds once around 0 and encloses area $3.14156$ ($\pi$ up to the stopping tolerance). The descending separatrices go to
  0 and to $-\infty$. $D_s=-0.82,-2.26,-5.85,-15.0,-65.0$ and $D_m=0.45,0.69,0.85,0.94,0.98$, so the configuration is
  hyperbolic. In a $C^2$-close GEF sample (support theorem) the outer descending separatrix ends at some zero $b\ne0$ (it
  cannot enter the enclosed basin of 0). The face of the maximum near $m$ then traverses the edge $0$–$b$ twice, so $M<\deg$
  there. This is the configuration suggested in NOTE C4 ($g=z e^{P}$ with $P$ linear). It gives the $M$-half of C4 with a
  large margin (all $|D|\ge0.45$ for $\beta\ge0.3$).

## 6. Double edges (lenses)

### 6.1 The two GEF examples

Coordinates in the plane of the sample; $D=\det\operatorname{Hess}U$; "sep." = minimum distance of the four separatrices of the
saddle to any other saddle.

| | seed 201963 | seed 203040 |
|---|---|---|
| zero $a$ | (−5.641852856920, −15.525672158799) | (5.626927682919, 9.346405754114) |
| zero $b$ | (−3.522284738779, −14.039181314129) | (7.121136864078, 11.183965783218) |
| saddle $s_1$ ($D$) | (−4.760226417864, −14.756922830000) (−0.02218) | (6.134059096860, 10.165271222417) (−0.01916) |
| saddle $s_2$ ($D$) | (−4.700756974638, −14.904910842298) (−0.02246) | (6.210555327373, 10.112142531795) (−0.02122) |
| lens maximum $m$ ($D$), degree | (−4.723376067047, −14.840218430033) (0.01132), deg 2 | (6.170922415414, 10.142109315619) (0.01003), deg 2 |
| other maxima of $s_1$, $s_2$ ($D$, degree) | (−5.85818, −13.70205) (0.744, 7); (−5.67904, −16.87711) (0.993, 5) | (3.74660, 10.21413) (0.887, 9); (7.96238, 8.93300) (0.851, 8) |
| $\lvert s_1-m\rvert$, $\lvert s_2-m\rvert$, angle $s_1 m s_2$ | 0.091, 0.069, 175° | 0.044, 0.050, 175° |
| $\lvert a-b\rvert$ | 2.59 | 2.37 |
| face of $m$: angles at $a$, $b$; area $=(\theta_a+\theta_b)/2$ | 0.23, 0.61; 0.42 | 0.08, 0.51; 0.29 (mean face area $3\pi=9.42$) |
| sep. | 0.089–0.159 | 0.054–0.093 |

**Checks.** Each example was recomputed with traced radius $R\in\{19,24\}$ and with two tolerance sets ($\varepsilon=10^{-6}$,
local error $10^{-10}$, step 0.05; and $\varepsilon=10^{-8}$, $10^{-13}$, step 0.01): identical endpoints and identical faces
(`inspect_double.py` → `results/double_<seed>.json`). An independent verification (`verify_double.py` →
`results/double_<seed>_independent.json`) uses no patches: direct summation of the series with $K=1100$, critical points and
zeros refined by Newton in 30-digit arithmetic (residuals $<2\times10^{-29}$; positions agree with the pipeline values to all
supplied digits, shifts $\le3\times10^{-10}$, limited by the rounding of the inputs), and all eight separatrices re-traced with
DOP853 (relative tolerance $10^{-11}$, step ≤ 0.005). For both $s_1$ and $s_2$, the two descending separatrices end at $a$
and at $b$; one ascending separatrix ends at $m$, the other at the outer maximum.

**Picture:** `code_comp/results/lens_example.png` (seed 201963; inset zoom on $s_1,m,s_2$). The basins of $a$ (orange) and $b$
(blue) share one boundary curve $m_{\rm up}$–$s_1$–$m$–$s_2$–$m_{\rm down}$ made of four ascending separatrices (red). The lens
face is the thin strip between the descending separatrices (blue) of $s_1$ and of $s_2$.

### 6.2 Mechanism

In both examples the triple $s_1,m,s_2$ lies on the common boundary ridge of $B(a)$ and $B(b)$. Along the ridge, $U$ has two
minima ($s_1,s_2$) around a maximum ($m$), with all three $|D|\le0.023$. This is the unfolding of a cusp, where three critical
points are born together. The descending separatrices of both saddles leave the ridge on either side, almost parallel, and
fall into the same two zeros, while the young maximum keeps a face of degree 2. By contrast, maxima born at a *fold* (a single
saddle–maximum pair with small $|D|$) are not lenses: among 215 GEF saddles with $|D_s|<0.15$ (`young_pairs.py`), the young
maximum always had degree ≥ 3 (mean 5.7). The new maximum inherits at least two ascending separatrices that had already merged
along the ridge. Near-cusp triples are much rarer than near-folds, which is consistent with a rate of $10^{-6}$.

### 6.3 Targeted hunt

`lens_hunt.py` traces only the saddles within 0.6 of a near-degenerate maximum ($D_m<0.1$), in fresh samples (seeds
500000–509999, $R=14$, maxima in $|z|<12$; 1304 s on 6 cores). The search region held 1,920,056 saddles and 480,422 maxima.
Of these maxima, 2246 have $D_m<0.1$, with 2290 saddles within 0.6 of them (2288 resolved). Result: **no double edge and no
loop**. Since there are only 2290 nearby saddles for 2246 near-degenerate maxima, at most about 2% of those maxima belong to a
near-cusp triple, which is the configuration both GEF lenses come from.

Assume every lens has a maximum with $D_m<0.1$ and both saddles within 0.6 of it. This holds for both GEF lenses
($D_m\approx0.01$, distances ≤ 0.09) and for every designed lens. Then the hunt adds 1.92M saddles of exposure, and the
combined rate is 2 lenses in 4.43M saddles: $4.5\times10^{-7}$ per saddle (95%: $5.5\times10^{-8}$–$1.6\times10^{-6}$).
This gives $8/3-\mathbb E N\approx1.2\times10^{-6}$ (95%: $1.5\times10^{-7}$–$4.3\times10^{-6}$), or about $4\times10^{-4}$
lenses per near-degenerate maximum. At the uniform-run rate, 1.5 lenses were expected in the hunt; finding none has probability
0.21, so the two estimates are consistent.

### 6.4 An explicit lens in closed form

`lens_model.py`, `search_lens.py`: $g(z)=(z^2-X^2)e^{P(z)}$ with $P$ real and even. On the imaginary axis,
$u(y)=U(iy)=\log(y^2+X^2)-(\tfrac12+p_2)y^2+p_4y^4-p_6y^6$. The coefficients $p_2,p_4,p_6$ are solved for so that $u$ has a
maximum at 0 (curvature $c_0$), minima (saddles of $U$) at $\pm y_1$ and maxima at $\pm y_2$. By the symmetries
$z\mapsto\bar z$ and $z\mapsto-\bar z$, the saddles $\pm iy_1$ both join $-X$ and $+X$ iff the descending separatrix of
$iy_1$ that leaves to the right ends at $+X$. Of 1026 admissible designs on a grid, 204 succeed. All of them have
$c_0\in\{-0.01,-0.02\}$, i.e. a nearly degenerate central maximum ($D_0\le0.04$); with larger $|c_0|$ the separatrices escape
to infinity.

Example (rounded coefficients, verified directly): **$g(z)=(z^2-1)\exp(0.51z^2+0.58z^4+0.23z^6)$**.

* Critical points near the lens: maximum $0$ ($D=0.0396$); saddles $\pm0.239286\,i$ ($D=-0.0872$); maxima $\pm0.95075\,i$
  ($D=0.902$). Further saddles at $(\pm0.8495,\pm0.2909)$ ($D=-135.5$, satellites of the zeros) and $(\pm0.1180,\pm1.0131)$
  ($D=-2.67$).
* Separatrices (DOP853, relative tolerance $10^{-12}$, step ≤ 0.005): the two descending separatrices of $0.2393i$ end at
  $-1$ and $+1$, and so do those of $-0.2393i$, so this is a double edge. One ascending separatrix of each ends at 0 and the other at
  $\pm0.95075i$. No other saddle sends a separatrix to 0, so $\deg(0)=2$ and the face of 0 is a lens. The descending
  separatrices stay at distance ≥ 0.0745 from all other critical points.
* Robustness: random non-symmetric perturbations $P\to P+\sum_{k\le4}c_kz^k$, $\pm1\to\pm1+\eta_\pm$, with i.i.d. complex
  Gaussian $c_k,\eta_\pm$ of size $\epsilon$. The double edge persists in 20/20 trials at $\epsilon=10^{-4}$, 16/20 at
  $3\times10^{-4}$, 7/20 at $10^{-3}$, 0/20 at $3\times10^{-3}$. Up to $10^{-3}$ the triple usually survives, and the
  failure mode is that one descending separatrix misses a zero. Among 19 other designs (the best per $X$ and $c_0$), the most
  robust keep the lens in 7/10 trials at $10^{-3}$ (`results/lens_model_robust.json`). So the lens is an open condition with
  a small radius, like the GEF examples.

## 7. Other targeted searches (no loop, no double edge)

All use the same tracer and count only saddles with four resolved separatrices.

1. **Hole + dipole** (`search_configs.py`). A polynomial with zeros on the triangular lattice of density $1/\pi$ in $|z|<14$,
   none in $|z|<r_h$, plus zeros at $\pm d$; $r_h\in\{2,2.5,3,3.5\}$, $d\in[1.2,2.7]$, two orientations, 36 configurations.
   0 loops, 0 double edges. A single central maximum appears whose face wraps around the hole, and the inserted zeros attach
   outward through bridges.
2. **Perturbed lattices** (`search_lattice.py`). Zeros = triangular lattice (density $1/\pi$) plus i.i.d. complex Gaussian
   displacements of size $\sigma$; 60 samples per $\sigma$.

| $\sigma$ | resolved saddles | loops | double edges | $\mathbb E S$ | $\mathbb P(S=1)$ | $\mathbb E\deg$ | maxima/zeros |
|---|---|---|---|---|---|---|---|
| 0.3 | 11,414 | 0 | 0 | 2.70 | 0.087 | 7.8 | 0.26 |
| 0.6 | 9,922 | 0 | 0 | 2.39 | 0.117 | 12.7 | 0.14 |
| 1.0 | 9,171 | 0 | 0 | 2.30 | 0.144 | 15.8 | 0.11 |
| 1.5 | 8,404 | 0 | 0 | 2.21 | 0.183 | 19.2 | 0.08 |
| 2.5 | 7,674 | 0 | 0 | 2.12 | 0.238 | 24.0 | 0.05 |

   More disorder gives fewer maxima, larger faces and more pendant zeros, but no loop or double edge (46,585 saddles; the
   exposure is far too small for a $10^{-6}$ effect). At $\sigma\ge1.5$, planar consistency fails at 32 and 88 nodes, where
   faces (mean degree 19–24) extend beyond the traced region. These failures do not affect the loop/double counts.
3. **Tilted GEF** ($f e^{-\bar v z}$, $|v|=1,2$) and **Poisson zeros**: maxima become very rare (huge faces, many escaping
   separatrices); no loops or double edges.
4. **Near-degenerate saddle–maximum pairs** (`young_pairs.py`, 1500 samples): see Section 6.2.

## 8. What the numerics do and do not show

**They show (with the stated precision):**

* the intensities (C1), $\mathbb E S=8/3$ and $\mathbb E^0\deg=8$ (C3);
* $\mathbb E^0M<8$ by more than 150σ, caused exactly by bridges (pendant zeros in 97.5% of cases), which are common (2.5% of
  zeros) and robust;
* double edges occur in the GEF. There are two verified examples with coordinates (Section 6.1) and an explicit closed-form
  lens (Section 6.4). They are thin near-cusp lenses at a rate of $\approx8\times10^{-7}$ per saddle, so $8/3-\mathbb E N
  \approx2\times10^{-6}$ (95%: $2.6\times10^{-7}$–$7.7\times10^{-6}$, plus at most $3\times10^{-6}$ from undetected loops).
  With the targeted hunt (no further lens in 1.92M more saddles' worth of near-degenerate maxima), the estimates are
  $4.5\times10^{-7}$ per saddle and $1.2\times10^{-6}$ for the deficit;
* loop saddles and degree-1 maxima were never seen (2.5M saddles, 384k window maxima).

**They do not show:**

* any rigorous statement. In particular the two GEF lenses and the explicit lens are numerical, with margins in $D$ of
  0.01–0.09. The explicit lens survives coefficient perturbations up to about $10^{-4}$, which is small but far above the
  numerical error ($\le10^{-12}$). The robustness radius of the GEF lenses, whose $|D|$ is smaller, was not measured;
* that loops have probability zero, or that fat double edges (enclosing other critical points) are absent;
* the precise rate of lenses: it rests on 2 events, so the 95% interval runs from 8 times below to 3.6 times above the point
  estimate;
* anything beyond the window and truncation checks listed in Section 3.

**Suggestions for the other roles.**

(i) For $\mathbb E^0_{\max}M<8$, use the bridge/pendant configuration ($g=z e^{\beta z}$, Section 5): it needs no double
adjacency and has large margins. NOTE §3 should list bridges as a third way to get $M<\deg$.

(ii) For $\mathbb E N_0<8/3$, a robust double edge is enough: by the support theorem it occurs with positive probability, and
by stationarity it has positive density. Two candidates:

* $g(z)=(z^2-1)\exp(0.51z^2+0.58z^4+0.23z^6)$ (Section 6.4). $P$ is real and even, so $U$ is symmetric under
  $z\mapsto\bar z$ and $z\mapsto-\bar z$, and the saddles lie exactly on the imaginary axis. The double edge then follows from
  one ODE trajectory of an elementary function: the descending separatrix of the non-degenerate saddle $0.2393i$ running to
  the simple zero $+1$. This suits an interval-arithmetic proof. The price is the small perturbation radius ($\sim10^{-4}$).
* The GEF samples 201963 and 203040 (explicit polynomials of degree 870).

Expect any quantitative bound on $8/3-\mathbb E N_0$ to be tiny ($\sim10^{-6}$).

## 9. Files (`targets/gef-basins/code_comp/`)

| file | content |
|---|---|
| `gefms.py` | core library (patches, zeros, critical points, index checks, capture disks, tracers) |
| `pipeline.py` | one sample → structure; graph statistics; planar consistency checks |
| `validate.py` | single-sample validation → `results/validation.json` |
| `run_mc.py` | parallel Monte Carlo driver (`python3 run_mc.py 4000 100000 6 main 19 18.5 12`; run 2: `... 200000 6 v2 19 18.5 12 v2`) |
| `analyze.py` | estimators and error bars (`python3 analyze.py main v2`) → `results/summary_<tags>.json` |
| `check_cyc.py` | recompute a sample with larger radius, planar checks |
| `inspect_double.py`, `verify_double.py` | double-edge checks (pipeline at two radii/tolerances; independent series + 30-digit Newton + DOP853) → `results/double_<seed>.json`, `results/double_<seed>_independent.json` |
| `lens_faces.py` | lens geometry (angles, face areas, spacings) → `results/lens_faces.json` |
| `lens_hunt.py` | targeted search near near-degenerate maxima → `results/lens_hunt_h1.json` |
| `search_lens.py`, `lens_model.py` | explicit lens designs, verification and perturbation tests → `results/search_lens_quick.json`, `results/lens_model_scan.json`, `results/lens_model.json`, `results/lens_model_robust.json` |
| `make_lens_figure.py` | `results/lens_example.png` |
| `verify_bridges.py` | identity $\deg-M=\#$bridges → `results/bridges_check.json` |
| `pendant_model.py` | explicit model $z e^{\beta z}$ → `results/pendant_model.json` |
| `search_configs.py`, `search_lattice.py` | designed configurations → `results/search_hole_dipole.json`, `results/lattice_s*.json` |
| `young_pairs.py` | near-degenerate pairs → `results/young_pairs.json` |
| `make_figure.py` | `results/pendant_example.png` |
| `results/mc_main.npz`, `results/mc_v2.npz` (+ `_examples.json`) | per-sample totals and histograms of the two runs, stored examples |
