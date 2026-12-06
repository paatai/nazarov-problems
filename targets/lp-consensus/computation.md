# lp-consensus — computation report (COMPUTATION role)

Target: Question 6.1 of Amir–Nazarov–Peres (arXiv:2508.19411; TeX in `data/src/P142/`), ledger items L1/L2 of `NOTE.md`.
Every statement in this file is **[numerical]** (Monte Carlo evidence, not proof) unless tagged otherwise; heuristic
explanations are tagged **[heuristic]**. Time unit: one step = one vertex update; tables report $\tau/N$ ("rounds"),
$N=|V|$. Error bars are $\pm1$ standard error. Code: `code_comp/` (§6).

## 0. Bottom line

1. **Star example of NOTE §2 (L1) confirmed** for $n\le10^5$ leaves, $R=10^4$ runs per point:
   * $\mathbb E\tau_2/N$ is within about 1% of 1 for $n\ge300$, and $1.040\pm0.011$ at $n=100$ in the $\epsilon=n^{-1/2}/4$
     version (§3);
   * $\mathbb E\tau_{p_2}/\mathbb E\tau_2=0.62(7)+0.503(10)\ln n$ for $(\epsilon=\frac14,\,p_2=1+3\ln n)$ and
     $1.22(9)+0.522(12)\ln n$ for $(p_2=3,\,\epsilon=n^{-1/2}/4)$ (WLS fits, $\chi^2=2.2/5$ and $3.7/5$);
   * at $n=10^5$ the ratios are $6.34\pm0.09$ and $7.19\pm0.10$.
2. **Fixed $(p_1,p_2,\epsilon)$ (L2): two families with growing ratio.**
   * **Broom** (constructor A's family, re-simulated independently and extended to all four parameter sets; hub with $n$
     bristles, a $\rho$-fraction of them at 1, plus a handle path of length $\lceil\sqrt n\rceil$): the ratio grows like a
     power of $n$:

     | $(p_1,p_2,\epsilon)$ | $\rho$, hub$_0$ | largest $n$ | ratio there | fitted ratio exponent | fitted exponent of $\mathbb E\tau_{p_2}/N$ |
     |---|---|---|---|---|---|
     | $(2,3,\frac14)$ | 0.22, 0.22 | 64000 | $828\pm135$ | $0.791\pm0.013$ | $0.930\pm0.014$ |
     | $(2,3,\frac14)$ | 0.22, 0 (Theorem B profile) | 64000 | $263\pm95$ | $0.694\pm0.025$ | $0.856\pm0.026$ |
     | $(2,3,0.1)$ | 0.07, 0.07 | 16000 | $722\pm44$ | $0.778\pm0.013$ | $0.961\pm0.014$ |
     | $(1.5,4,\frac14)$ | 0.30, 0 | 64000 | $90\pm19$ | $0.448\pm0.020$ | $0.607\pm0.021$ |
     | $(2,10,\frac14)$ | 0.20, 0.20 | $10^6$ | $24.6\pm3.1$ ($17.5\pm1.1$ at $n=64000$) | $0.126\pm0.008$ ($n\le64000$; poor fit) | $0.296\pm0.012$ ($n\le64000$) |

     Exponents are WLS fits of $\log$ (ratio) or $\log(\mathbb E\tau_{p_2}/N)$ against $\log n$ over $n=250$–$64000$
     ($250$–$16000$ for $(2,3,0.1)$). $\mathbb E\tau_{p_1}/N\approx\ln n+O(1)$ in all rows. The exponents of
     $\mathbb E\tau_{p_2}/N$ are close to $2/(p_2-1)$, which is $1$ for $p_2=3$, $0.67$ for $p_2=4$ and $0.22$ for $p_2=10$
     [heuristic: lifetime of the hub's $p_2$-"lock"]. For $(2,10,\frac14)$ the growth is slow but persists up to $n=10^6$.
   * **Broadcast tree** $[M,K,A]$ (found here; root at 1, $M$ hubs, $K$ children per hub, $A$ pendant anchors per child):
     ratio $\approx \ln M+O(1)$, with $\tau_{p_1}$ **equal to the root's first update time in every one of the 2000–2800 runs
     per parameter set**, so $\mathbb E\tau_{p_1}=N$:

     | $(p_1,p_2,\epsilon)$ | $K,A$ | ratio at $M=10$ | ratio at largest $M$ ($n$) | fit ratio $=a+b\ln M$ |
     |---|---|---|---|---|
     | $(2,3,\frac14)$ | 6, 10 | $3.02\pm0.09$ | $11.18\pm0.50$ at $M=10^4$ ($n=670001$) | $b=1.13\pm0.04$ |
     | $(1.5,4,\frac14)$ | 8, 0 | $6.13\pm0.23$ | $16.86\pm0.97$ at $M=3\cdot10^4$ ($n=270001$) | $b=1.43\pm0.07$ |
     | $(2,10,\frac14)$ | 50, 0 | $7.67\pm0.31$ | $18.28\pm1.11$ at $M=10^4$ ($n=510001$) | $b=1.56\pm0.10$ |
     | $(2,3,0.1)$ | 30, 5 | $5.93\pm0.21$ | $26.62\pm1.30$ at $M=3000$ ($n=543001$) | $b=3.41\pm0.12$ |

     [heuristic] At fixed $(K,A)$ the growth must eventually stop, because some hub creeps above $\epsilon$ under $p_1$ before
     $T_s$. With anchors no such run occurred up to $M=10^4$, while the control with $A=0$ saturates already at $M\approx10$
     (§4.2). A rigorous unbounded version needs $A\to\infty$ slowly.
3. **Most promising family for an unbounded ratio at fixed $(p_1,p_2,\epsilon)$: the broom** (polynomial growth, already
   $\approx 800$ at $n=6.4\cdot10^4$ for $(2,3,\frac14)$). For large $p_2$ (here $p_2=10$) both families grow slowly: broom
   $17.5\to24.6$ over $n=6.4\cdot10^4\to10^6$; broadcast tree $18.3$ at $n=5.1\cdot10^5$.
4. **Reverse direction** (context): $\mathbb E\tau_{p_1}\gg\mathbb E\tau_{p_2}$ happens polynomially, e.g. double stars with two
   clusters: $\mathbb E\tau_2/\mathbb E\tau_3=5.1$ ($a=b=64$) and $10.9$ ($a=b=256$), consistent with $\sqrt a$. For
   $(1.5,4,\frac14)$, $\mathbb E\tau_{1.5}/\mathbb E\tau_4$ is $392$ ($a=b=64$) and $4194$ ($a=b=256$), growing like
   $a^{1.7}$ (heuristic $a^{5/3}$), and $4404$ on a 45-vertex dumbbell (§4.4).
5. A screening survey of the requested families at small sizes ($n\le2047$, $R\le100$, §4.3) found no other mechanism. Its
   largest forward ratios ($6.0$, $10.8$, $52$ and $10.3$ for the four parameter sets) come from brooms with fractional
   bristles (lock type), and from stars of stars with the root or a hub at 1 or $K_{a,b}$ with one vertex at 1 (broadcast
   type). No other family exceeded $4.1$.

## 1. Model and implementation

* Dynamics exactly as in `main.tex` (eq. (pdef) and the definition of $\tau_p(\epsilon)$): discrete time $t=1,2,\dots$; at each
  step one vertex $v$, uniform over all of $V$, is replaced by $\arg\min_y\sum_{w\sim v}|f(w)-y|^p$; all steps count;
  $\tau_p(\epsilon)=\min\{t\ge0:\max f_t-\min f_t\le\epsilon\}$.
* $p$-mean: degree 1 copies the neighbour; degree 2 takes the midpoint (exact for every $p$); $p=2$ is the arithmetic mean.
  Otherwise the values are normalised to $[0,1]$ and the root of $\psi'(y)=\sum_i \mathrm{sgn}(y-b_i)|y-b_i|^{p-1}$ is found
  by safeguarded Newton inside the bracket $[0,1]$ (bisection fallback): Newton on $\psi'$ for $p\le4$, and on
  $\varphi(y)=\|(y-b)_+\|_{p-1}-\|(b-y)_+\|_{p-1}$ (almost linear for large $p$) for $p>4$. It stops when the Newton step is
  $\le10^{-15}$ (for $p<2$, where $\psi''$ blows up at the data points, only after a sign change within $4\cdot10^{-15}$ is
  confirmed) or when the bracket is shorter than $10^{-14}$.
* $\tau$: running argmax and argmin with an $O(N)$ rescan only when the extreme vertex is updated. Ties: $0/1$ profiles
  produce exact ties (e.g. the $1.5$-mean of $\{1,0,0\}$ is exactly $1/5$), so the test is
  $\mathrm{osc}\le\epsilon(1+10^{-10})$.
* RNG: xoshiro256** seeded per replicate by splitmix64. There is exactly one draw per step, so runs with the same seed
  have identical vertex sequences for every $p$. All $p_1$/$p_2$ comparisons use common seeds, and the ratio SE is the
  paired ratio-estimator SE $\mathrm{sd}(t_2-rt_1)/(\sqrt R\,\overline{t_1})$.
* Stars use an exact-in-law grouped simulation (leaves with the same value history are exchangeable).

## 2. Validation

* $p$-mean against a 50-digit mpmath bisection: 350 tests, $p\in\{1.1,1.3,1.5,1.9,2,2.1,2.5,3,4,7,10,21.7,35.5,100\}$,
  $3\le k<40$ values, five input types (uniform, one outlier, two clusters with near-duplicates, heavy-tailed, tiny range),
  with and without integer weights, two initial guesses. Worst error $8.9\cdot10^{-15}\times$ range. Tiny-range inputs:
  absolute error $\le5.6\cdot10^{-17}$, the rounding limit of $v-\min v$. Closed form $1/(1+(k-1)^{1/(p-1)})$ for one outlier,
  $k\le100001$: error $\le1.4\cdot10^{-14}$.
* $\tau$ detection agrees with brute-force recomputation of the oscillation after every step on 60 random runs.
* Paths and cycles (maximum degree 2): trajectories and $\tau$ are identical for $p\in\{1.5,2,3,10\}$.
* Exact truncated expectations $\mathbb E[\min(\tau,T+1)]$, $T=8,9$, computed by enumerating all update sequences, on four
  tiny graphs (star $K_{1,3}$ with an outlier; $P_4$ split in halves; a 4-vertex diamond; $K_{1,4}$ with two marked leaves),
  $p\in\{1.5,2,3,10\}$, $\epsilon\in\{0.25,0.1\}$, against $10^6$ Monte Carlo runs each: 32 comparisons, $z\in[-2.68,2.11]$,
  rms $1.15$.
* Grouped star simulation against the generic simulation ($10^5$ runs each, 12 cases): $|z|\le1.89$, rms $0.88$.
* Independent cross-check against constructor A's broom code (`code_A/sims.py`; different code base and RNG), with the
  numba cache redirected so nothing was written there. $\rho=0.22$, hub$_0=0$:

  | case | runs per code | this code | constructor A's code |
  |---|---|---|---|
  | $n=4000$, $p=2$ | 4000 | $7.354\pm0.020$ | $7.349\pm0.020$ |
  | $n=1000$, $p=2$ | 4000 | $5.980\pm0.020$ | $5.973\pm0.020$ |
  | $n=250$, $p=3$ | 20000 | $26.36\pm0.19$, $26.38\pm0.19$ (two seed bases) | $26.08\pm0.18$ (consecutive seeds), $26.54\pm0.19$ (random seeds) |

  The $p=2$ value at $n=4000$ also matches the coupon-collector estimate $\ln(0.22n)+\gamma=7.36$ [heuristic].

## 3. Task 2: the star example of NOTE §2

$K_{1,n}$, $N=n+1$, one leaf at 1 and everything else at 0. Grouped exact-in-law simulation, $R=10^4$ runs per point, $p_1=2$
and $p_2$ on common seeds.

Case A: $\epsilon=\frac14$, $p_2=1+3\ln n$.

| $n$ (leaves) | $p_2$ | $\mathbb E\tau_2/N$ | $\mathbb E\tau_{p_2}/N$ | ratio | ratio$/\ln n$ | $P(\tau_{p_2}>3N)$ |
|---|---|---|---|---|---|---|
| 100 | 14.82 | 0.9928 ± 0.0099 | 2.931 ± 0.026 | 2.952 ± 0.039 | 0.641 | 0.498 |
| 300 | 18.11 | 0.9912 ± 0.0098 | 3.427 ± 0.031 | 3.457 ± 0.046 | 0.606 | 0.493 |
| 1000 | 21.72 | 0.9916 ± 0.0099 | 4.077 ± 0.037 | 4.112 ± 0.055 | 0.595 | 0.503 |
| 3000 | 25.02 | 0.9897 ± 0.0098 | 4.635 ± 0.042 | 4.683 ± 0.063 | 0.585 | 0.503 |
| 10000 | 28.63 | 0.9953 ± 0.0100 | 5.265 ± 0.048 | 5.290 ± 0.072 | 0.574 | 0.506 |
| 30000 | 31.93 | 0.9859 ± 0.0098 | 5.769 ± 0.054 | 5.852 ± 0.079 | 0.568 | 0.501 |
| 100000 | 35.54 | 1.0094 ± 0.0101 | 6.400 ± 0.060 | 6.340 ± 0.087 | 0.551 | 0.502 |

Fit: ratio $=0.625(\pm0.071)+0.503(\pm0.010)\ln n$, $\chi^2=2.2/5$.

Case B: $p_2=3$, $\epsilon=n^{-1/2}/4$.

| $n$ (leaves) | $\epsilon$ | $\mathbb E\tau_2/N$ | $\mathbb E\tau_3/N$ | ratio | ratio$/\ln n$ | $P(\tau_3>3N)$ |
|---|---|---|---|---|---|---|
| 100 | 0.025 | 1.0403 ± 0.0113 | 3.740 ± 0.035 | 3.595 ± 0.051 | 0.781 | 0.505 |
| 300 | 0.01443 | 0.9952 ± 0.0099 | 4.215 ± 0.040 | 4.235 ± 0.058 | 0.742 | 0.494 |
| 1000 | 0.007906 | 1.0112 ± 0.0102 | 4.848 ± 0.046 | 4.794 ± 0.066 | 0.694 | 0.497 |
| 3000 | 0.004564 | 1.0038 ± 0.0099 | 5.510 ± 0.051 | 5.489 ± 0.075 | 0.686 | 0.505 |
| 10000 | 0.0025 | 1.0115 ± 0.0100 | 6.017 ± 0.057 | 5.948 ± 0.082 | 0.646 | 0.497 |
| 30000 | 0.001443 | 0.9982 ± 0.0099 | 6.627 ± 0.062 | 6.639 ± 0.091 | 0.644 | 0.503 |
| 100000 | 0.0007906 | 1.0073 ± 0.0102 | 7.238 ± 0.068 | 7.186 ± 0.099 | 0.624 | 0.502 |

Fit: ratio $=1.220(\pm0.088)+0.522(\pm0.012)\ln n$, $\chi^2=3.7/5$.

Observations. $\mathbb E\tau_2/N$ is within about 1% of 1 except case B at $n=100$ ($1.040\pm0.011$). There $\epsilon n=2.5$,
and if the marked leaf waits about 3 rounds, the centre's repeated averaging with leaves that copied it creeps above
$\epsilon$ [heuristic]. This is consistent with NOTE §2's $(1+o(1))N$. $P(\tau_{p_2}>3N)=0.50$: the centre updates before the marked leaf with
probability $\frac12$, and then a coupon-collector pass is needed. The slope $\approx\frac12$ per unit of $\ln n$ matches
$\mathbb E\tau_{p_2}\approx N(\frac12\ln n+O(1))$ [heuristic]. NOTE §2's lower bound $0.19N\ln n$ is conservative but has the
right order. (In case A, $v_{\min}\to1/(1+e^{1/3})=0.4174$.)

## 4. Task 3: fixed $(p_1,p_2,\epsilon)\in\{(2,3,\frac14),(1.5,4,\frac14),(2,10,\frac14),(2,3,0.1)\}$

### 4.1 Broom (constructor A's Theorem B family, extended)

$\mathrm{Br}_n$: hub $o$, $n$ bristles, handle $o-z_1-\dots-z_L$ with $L=\lceil\sqrt n\rceil$, $N=n+L+1$. Profile:
$\lceil\rho n\rceil$ bristles at 1, hub at hub$_0$, everything else 0. $\rho$ satisfies $M_{p_1}(\rho)<\epsilon<M_{p_2}(\rho)$,
where $M_p(\rho)=1/(1+((1-\rho)/\rho)^{1/(p-1)})$ is the hub's "lock" value. Code: `broom.py`.

$(2,3,\frac14)$, $\rho=0.22$ (locks: $p_1$ 0.2200, $p_2$ 0.3469), hub$_0=0.22$:

| $n$ | $L$ | $R$ | $\mathbb E\tau_2/N$ | $\mathbb E\tau_3/N$ | min / median / max of $\tau_3/N$ | ratio |
|---|---|---|---|---|---|---|
| 250 | 16 | 200 | 4.94 ± 0.14 | 49.9 ± 1.8 | 3.0 / 52.0 / 111.3 | 10.1 ± 0.3 |
| 1000 | 32 | 200 | 5.79 ± 0.09 | 175.6 ± 5.1 | 4.5 / 180.2 / 329.0 | 30.3 ± 0.8 |
| 4000 | 64 | 100 | 7.46 ± 0.14 | 688.4 ± 25.8 | 5.9 / 756.9 / 1093.8 | 92.3 ± 3.3 |
| 16000 | 127 | 40 | 8.43 ± 0.15 | 2215.4 ± 146.8 | 21.3 / 2435.5 / 3828.0 | 262.9 ± 17.6 |
| 64000 | 253 | 12 | 10.37 ± 0.47 | 8586.1 ± 1159.4 | 312.2 / 9994.1 / 12773.7 | 828.1 ± 134.6 |

Log-log fits: $\mathbb E\tau_3/N\sim n^{0.930(14)}$ ($\chi^2=3.7/3$); ratio $\sim n^{0.791(13)}$ ($\chi^2=0.5/3$).

$(2,3,\frac14)$, $\rho=0.22$, hub$_0=0$ (exactly the profile of Theorem B):

| $n$ | $L$ | $R$ | $\mathbb E\tau_2/N$ | $\mathbb E\tau_3/N$ | min / median / max of $\tau_3/N$ | ratio |
|---|---|---|---|---|---|---|
| 250 | 16 | 400 | 4.69 ± 0.07 | 27.1 ± 1.3 | 2.2 / 12.6 / 103.2 | 5.8 ± 0.3 |
| 1000 | 32 | 400 | 5.96 ± 0.07 | 78.9 ± 4.5 | 3.8 / 20.6 / 290.8 | 13.2 ± 0.7 |
| 4000 | 64 | 200 | 7.54 ± 0.10 | 314.7 ± 24.2 | 5.1 / 156.7 / 1062.1 | 41.7 ± 3.2 |
| 16000 | 127 | 60 | 8.56 ± 0.14 | 875.6 ± 151.8 | 6.7 / 17.1 / 3304.2 | 102.3 ± 17.8 |
| 64000 | 253 | 16 | 10.47 ± 0.37 | 2757.8 ± 998.2 | 9.1 / 123.6 / 10371.8 | 263.3 ± 95.4 |

Log-log fits: $\mathbb E\tau_3/N\sim n^{0.856(26)}$ ($\chi^2=5.0/3$); ratio $\sim n^{0.694(25)}$ ($\chi^2=5.2/3$). Constructor A's
30-run values ($n=1000$: 79.5; $4000$: 191; $16000$: 1076) agree within their (large, bimodal) sampling error; see the
high-statistics cross-check in §2.

$(2,3,0.1)$, $\rho=0.07$ (locks 0.0700, 0.2153), hub$_0=0.07$:

| $n$ | $L$ | $R$ | $\mathbb E\tau_2/N$ | $\mathbb E\tau_3/N$ | min / median / max of $\tau_3/N$ | ratio |
|---|---|---|---|---|---|---|
| 250 | 16 | 200 | 3.64 ± 0.09 | 95.1 ± 3.0 | 2.1 / 97.0 / 178.7 | 26.1 ± 0.7 |
| 1000 | 32 | 200 | 4.85 ± 0.10 | 348.1 ± 9.9 | 3.8 / 374.4 / 622.1 | 71.8 ± 2.0 |
| 4000 | 64 | 100 | 6.23 ± 0.11 | 1325.6 ± 57.3 | 4.9 / 1510.7 / 2245.8 | 212.7 ± 9.1 |
| 16000 | 127 | 30 | 7.36 ± 0.21 | 5318.0 ± 313.8 | 19.3 / 5658.4 / 7372.4 | 722.1 ± 44.1 |

Log-log fits: $\mathbb E\tau_3/N\sim n^{0.961(14)}$ ($\chi^2=1.3/2$); ratio $\sim n^{0.778(13)}$ ($\chi^2=7.2/2$).

$(1.5,4,\frac14)$, $\rho=0.3$ (locks 0.1552, 0.4299), hub$_0=0$:

| $n$ | $L$ | $R$ | $\mathbb E\tau_{1.5}/N$ | $\mathbb E\tau_4/N$ | min / median / max of $\tau_4/N$ | ratio |
|---|---|---|---|---|---|---|
| 250 | 16 | 200 | 4.83 ± 0.08 | 39.5 ± 1.7 | 2.9 / 39.4 / 104.1 | 8.2 ± 0.3 |
| 1000 | 32 | 200 | 6.16 ± 0.08 | 88.9 ± 4.6 | 4.2 / 86.0 / 242.2 | 14.4 ± 0.7 |
| 4000 | 64 | 100 | 7.76 ± 0.18 | 250.2 ± 18.0 | 7.2 / 254.4 / 945.6 | 32.2 ± 2.1 |
| 16000 | 127 | 40 | 9.30 ± 0.25 | 403.7 ± 55.4 | 7.5 / 331.5 / 1246.9 | 43.4 ± 5.6 |
| 64000 | 253 | 12 | 10.73 ± 0.34 | 970.3 ± 204.1 | 8.9 / 1072.2 / 1977.3 | 90.4 ± 19.4 |

Log-log fits: $\mathbb E\tau_4/N\sim n^{0.607(21)}$ ($\chi^2=8.2/3$); ratio $\sim n^{0.448(20)}$ ($\chi^2=7.5/3$).

$(2,10,\frac14)$, $\rho=0.2$ (locks 0.2000, 0.4616), hub$_0=0.2$:

| $n$ | $L$ | $R$ | $\mathbb E\tau_2/N$ | $\mathbb E\tau_{10}/N$ | min / median / max of $\tau_{10}/N$ | ratio |
|---|---|---|---|---|---|---|
| 250 | 16 | 200 | 4.39 ± 0.09 | 43.2 ± 1.0 | 2.6 / 42.4 / 89.8 | 9.8 ± 0.2 |
| 1000 | 32 | 200 | 5.79 ± 0.09 | 74.5 ± 2.2 | 5.2 / 66.2 / 184.0 | 12.9 ± 0.3 |
| 4000 | 64 | 100 | 7.29 ± 0.13 | 107.1 ± 4.3 | 52.5 / 92.5 / 281.3 | 14.7 ± 0.4 |
| 16000 | 127 | 40 | 8.65 ± 0.23 | 141.5 ± 9.5 | 74.4 / 121.7 / 304.2 | 16.4 ± 0.8 |
| 64000 | 253 | 12 | 9.85 ± 0.37 | 170.5 ± 19.5 | 100.8 / 162.7 / 326.6 | 17.3 ± 1.5 |
| 64000 (new seeds) | 253 | 24 | 9.81 ± 0.25 | 172.2 ± 14.6 | 100.8 / 156.0 / 394.1 | 17.5 ± 1.1 |
| 256000 | 506 | 16 | 11.33 ± 0.33 | 225.0 ± 15.4 | 130.7 / 218.1 / 411.9 | 19.9 ± 1.1 |
| 1000000 | 1000 | 6 | 13.56 ± 0.45 | 333.5 ± 51.3 | 230.1 / 280.0 / 535.5 | 24.6 ± 3.1 |

Log-log fits ($n\le64000$, first five rows): $\mathbb E\tau_{10}/N\sim n^{0.296(12)}$ ($\chi^2=23.9/3$); ratio $\sim n^{0.126(8)}$
($\chi^2=18.1/3$). Over $n=64000\to10^6$ the local exponent of $\mathbb E\tau_{10}/N$ is $\approx0.24$.

Remarks.
* hub$_0=0$ (Theorem B's profile) gives bimodal $p_2$ times: a late first hub update lets many 1-bristles copy 0, and those
  runs are fast. Starting the hub at $\rho$ removes the fast runs and raises the ratio.
* **For $p_1<2$ the hub must not start at $\rho$.** With $(1.5,4,\frac14)$, $\rho=0.3$, hub$_0=0.3$, bristles that copy the
  hub's initial 0.3 form a cluster, and the $1.5$-mean "sticks" to it: the $p_1$ hub locks at $0.287>\frac14$ instead of
  $M_{1.5}(0.3)=0.155$, and $p_1$ then also has to wait for the handle. Result: $\mathbb E\tau_{1.5}/N=58.5\pm2.3$,
  $240\pm9$, $738\pm60$ against $\mathbb E\tau_4/N=62.9$, $164$, $445$ ($n=250,1000,4000$), i.e. ratios $1.07$, $0.69$, $0.60$.
  With hub$_0=0$ the construction works (table above).
* The fitted exponents of $\mathbb E\tau_{p_2}/N$ ($0.93$–$0.96$ for $p_2=3$, $0.61$ for $p_2=4$, $0.30$ for $p_2=10$) are near
  $2/(p_2-1)$ [heuristic: the handle drags the lock by a fraction $\asymp n^{-1/(p_2-1)}$ of the hub–$z_1$ gap per hub update].
  This matches constructor A's guess $\mathbb E\tau_3\asymp Nn$ (ratio $\asymp n/\ln n$) for $p_2=3$.
* $(2,10,\frac14)$ is the weak case: ratio $9.8\to17.5$ over $n=250\to64000$, decelerating (log-log $\chi^2=18/3$). The
  extension to $n=2.56\cdot10^5$ and $10^6$ gives $19.9\pm1.1$ and $24.6\pm3.1$. So the growth continues, with
  $\mathbb E\tau_{10}/N$ rising at local exponent $\approx0.24$ (heuristic $2/9$) and $\mathbb E\tau_2/N\approx\ln n+O(1)$.

### 4.2 Broadcast tree $[M,K,A]$ (new family; ratio $\approx\ln M$)

Rooted tree: root $\to$ $M$ hubs $\to$ $K$ children per hub $\to$ $A$ pendant anchors per child ($A=0$: children are leaves),
$n=1+M(1+K+KA)$. Profile: root $=1$, everything else 0. $K$ is chosen so that a hub updated while the root is still 1 and
its subtree is still 0 gets $1/(1+K^{1/(p-1)})$, which is above $\epsilon$ for $p_2$ and below it for $p_1$ (amplitudes in
the tables). Code: `broadcast.py`.

Mechanism [heuristic]. Let $T_s$ be the root's first update ($\mathbb E T_s=N$). Under $p_1$ every value is below
$\epsilon$ after $T_s$, so $\tau_{p_1}=T_s$, provided no hub "creeps" above $\epsilon$ before $T_s$; the anchors suppress
creeping. Under $p_2$ every hub updated before $T_s$ is "polluted" (value $>\epsilon$, while untouched subtrees stay 0) and
needs its own update after $T_s$, a coupon-collector pass over about $M(1-e^{-T_s/N})$ hubs. Hence
$\mathbb E\tau_{p_2}/N\approx\ln M+\gamma$ and the ratio is $\approx\ln M+0.577$. The fitted slopes $b>1$ come from extra
$p_2$-only pollution: leaf children copy polluted hubs when $A=0$, and for $(2,3,0.1)$ whole hub subtrees heat up when $T_s$
is late and then cool slowly through the root.

$(2,3,\frac14)$, $K=6$, $A=10$ (hub amplitudes: $p_1$ 0.1429, $p_2$ 0.2899):

| $M$ | $n$ | $R$ | $\mathbb E\tau_2/n$ | $\mathbb E\tau_3/n$ | ratio | $\ln M+0.577$ | $P(\tau_2=T_s)$ |
|---|---|---|---|---|---|---|---|
| 10 | 671 | 400 | 0.987 ± 0.047 | 2.98 ± 0.10 | 3.02 ± 0.09 | 2.88 | 1.000 |
| 30 | 2011 | 400 | 0.955 ± 0.053 | 4.00 ± 0.13 | 4.19 ± 0.14 | 3.98 | 1.000 |
| 100 | 6701 | 400 | 0.988 ± 0.049 | 5.46 ± 0.14 | 5.52 ± 0.18 | 5.18 | 1.000 |
| 300 | 20101 | 400 | 0.943 ± 0.047 | 6.75 ± 0.15 | 7.16 ± 0.24 | 6.28 | 1.000 |
| 1000 | 67001 | 400 | 1.041 ± 0.047 | 8.06 ± 0.16 | 7.74 ± 0.23 | 7.48 | 1.000 |
| 3000 | 201001 | 200 | 0.928 ± 0.065 | 9.42 ± 0.26 | 10.15 ± 0.50 | 8.58 | 1.000 |
| 10000 | 670001 | 200 | 1.002 ± 0.067 | 11.21 ± 0.31 | 11.18 ± 0.50 | 9.79 | 1.000 |

Fit: ratio $=0.39(15)+1.129(37)\ln M$, $\chi^2=8.7/5$.

$(1.5,4,\frac14)$, $K=8$, $A=0$ (amplitudes 0.0154, 0.3333):

| $M$ | $n$ | $R$ | $\mathbb E\tau_{1.5}/n$ | $\mathbb E\tau_4/n$ | ratio | $\ln M+0.577$ | $P(\tau_{1.5}=T_s)$ |
|---|---|---|---|---|---|---|---|
| 10 | 91 | 400 | 1.053 ± 0.051 | 6.46 ± 0.16 | 6.13 ± 0.23 | 2.88 | 1.000 |
| 30 | 271 | 400 | 0.974 ± 0.047 | 8.25 ± 0.17 | 8.47 ± 0.31 | 3.98 | 1.000 |
| 100 | 901 | 400 | 1.071 ± 0.053 | 10.21 ± 0.15 | 9.53 ± 0.37 | 5.18 | 1.000 |
| 300 | 2701 | 400 | 1.043 ± 0.053 | 11.77 ± 0.16 | 11.29 ± 0.45 | 6.28 | 1.000 |
| 1000 | 9001 | 400 | 0.980 ± 0.046 | 13.21 ± 0.16 | 13.48 ± 0.51 | 7.48 | 1.000 |
| 3000 | 27001 | 400 | 0.971 ± 0.049 | 14.47 ± 0.15 | 14.90 ± 0.63 | 8.58 | 1.000 |
| 10000 | 90001 | 200 | 1.050 ± 0.063 | 16.35 ± 0.22 | 15.58 ± 0.76 | 9.79 | 1.000 |
| 30000 | 270001 | 200 | 1.044 ± 0.071 | 17.60 ± 0.23 | 16.86 ± 0.97 | 10.89 | 1.000 |

Fit: ratio $=3.08(31)+1.434(65)\ln M$, $\chi^2=7.3/6$.

$(2,10,\frac14)$, $K=50$, $A=0$ (amplitudes 0.0196, 0.3930):

| $M$ | $n$ | $R$ | $\mathbb E\tau_2/n$ | $\mathbb E\tau_{10}/n$ | ratio | $\ln M+0.577$ | $P(\tau_2=T_s)$ |
|---|---|---|---|---|---|---|---|
| 10 | 511 | 400 | 1.030 ± 0.052 | 7.90 ± 0.18 | 7.67 ± 0.31 | 2.88 | 1.000 |
| 30 | 1531 | 400 | 0.930 ± 0.046 | 10.34 ± 0.15 | 11.11 ± 0.47 | 3.98 | 1.000 |
| 100 | 5101 | 400 | 1.009 ± 0.046 | 12.19 ± 0.13 | 12.08 ± 0.47 | 5.18 | 1.000 |
| 300 | 15301 | 400 | 0.958 ± 0.045 | 13.48 ± 0.12 | 14.06 ± 0.58 | 6.28 | 1.000 |
| 1000 | 51001 | 400 | 1.088 ± 0.055 | 15.33 ± 0.13 | 14.09 ± 0.62 | 7.48 | 1.000 |
| 3000 | 153001 | 200 | 0.907 ± 0.062 | 16.27 ± 0.16 | 17.94 ± 1.10 | 8.58 | 1.000 |
| 10000 | 510001 | 200 | 0.972 ± 0.066 | 17.77 ± 0.18 | 18.28 ± 1.11 | 9.79 | 1.000 |

Fit: ratio $=4.61(46)+1.556(101)\ln M$, $\chi^2=16.0/5$. Here $\mathbb E\tau_{10}/n$ alone, the ratio's dominant part, has
much smaller errors and increases by $1.2$–$1.9$ per factor 3 in $M$.

$(2,3,0.1)$, $K=30$, $A=5$ (amplitudes 0.0323, 0.1544):

| $M$ | $n$ | $R$ | $\mathbb E\tau_2/n$ | $\mathbb E\tau_3/n$ | ratio | $\ln M+0.577$ | $P(\tau_2=T_s)$ |
|---|---|---|---|---|---|---|---|
| 10 | 1811 | 400 | 0.882 ± 0.048 | 5.23 ± 0.28 | 5.93 ± 0.21 | 2.88 | 1.000 |
| 30 | 5431 | 400 | 1.015 ± 0.052 | 9.38 ± 0.38 | 9.25 ± 0.28 | 3.98 | 1.000 |
| 100 | 18101 | 400 | 1.040 ± 0.053 | 13.82 ± 0.43 | 13.28 ± 0.40 | 5.18 | 1.000 |
| 300 | 54301 | 400 | 0.943 ± 0.048 | 16.96 ± 0.44 | 17.98 ± 0.60 | 6.28 | 1.000 |
| 1000 | 181001 | 200 | 1.038 ± 0.083 | 21.72 ± 0.61 | 20.91 ± 1.18 | 7.48 | 1.000 |
| 3000 | 543001 | 200 | 0.943 ± 0.063 | 25.10 ± 0.57 | 26.62 ± 1.30 | 8.58 | 1.000 |

Fit: ratio $=-2.08(42)+3.408(118)\ln M$, $\chi^2=4.6/4$.

Control, $(2,3,\frac14)$, $K=6$, $A=0$ (no anchors):

| $M$ | $n$ | $R$ | $\mathbb E\tau_2/n$ | $\mathbb E\tau_3/n$ | ratio | $P(\tau_2=T_s)$ |
|---|---|---|---|---|---|---|
| 10 | 71 | 400 | 1.605 ± 0.116 | 5.40 ± 0.15 | 3.36 ± 0.19 | 0.807 |
| 100 | 701 | 400 | 3.477 ± 0.235 | 9.33 ± 0.16 | 2.68 ± 0.15 | 0.625 |
| 1000 | 7001 | 400 | 5.118 ± 0.308 | 12.18 ± 0.16 | 2.38 ± 0.12 | 0.500 |
| 10000 | 70001 | 200 | 7.281 ± 0.491 | 15.22 ± 0.23 | 2.09 ± 0.11 | 0.375 |

(Full table, $M=10,30,\dots,10^4$, in `results/broadcast_2_3_0.25_A0.json`; fit slope $-0.16\pm0.02$.)

$\mathbb E\tau_{p_1}/n$ is consistent with 1 in every anchored or $p_1$-creep-free row, as it must be when $\tau_{p_1}=T_s$.
Since $\mathbb E T_s=N$ exactly, $\mathbb E\tau_{p_2}/n$ is a lower-variance estimate of the ratio in those rows.

Saturation at fixed $(K,A)$ [heuristic]. If $T_s$ is long, a hub can creep above $\epsilon$ under $p_1$ too, and with $M$
hubs the luckiest one does so earlier, so at fixed $(K,A)$ the ratio is bounded as $M\to\infty$. The control
$(2,3,\frac14)$, $K=6$, $A=0$ shows this. There a hub needs only one round of its 6 leaf-children copying $1/7$ to reach
$(1+6/7)/7=0.265>\frac14$, and $P(\tau_{p_1}=T_s)$ falls from $0.81$ ($M=10$) to $0.375$ ($M=10^4$), $\mathbb E\tau_{p_1}/n$
grows like $\ln M$, and the ratio decreases from $3.4$ to $2.1$. With $A=10$ anchors, creeping needs many coordinated updates
and $P(\tau_{p_1}=T_s)=1$ in all 2400 runs up to $M=10^4$. A provably unbounded version should let $A$ grow slowly with $M$,
e.g. $A\asymp\ln M$.

### 4.3 Screening survey (all requested families, small sizes)

Families and profiles (`survey.py`, $n\le2047$):
* stars $K_{1,m}$, $m\in\{16,64,256,1024\}$: centre, one leaf, $m/8$, $m/4$ or $m/2$ leaves at 1;
* double stars $a=b\in\{16,64,256\}$: hub, hub plus its leaves, or one leaf at 1;
* brooms (path of $L$ vertices ending in a hub with $M$ bristles; $(L,M)\in\{(10,50),(30,100),(100,100)\}$): tip, hub, all
  bristles, or 7%, 22%, 30% of the bristles at 1;
* $K_{a,b}$ with $(a,b)\in\{(2,50),(5,50),(10,100),(30,30)\}$: one vertex of either side, or the small side, at 1;
* complete binary trees of depth 6, 8, 10: root, one leaf, or the left subtree at 1;
* stars of stars with branchings $[8,8],[30,6],[100,6],[30,30],[10,6,10],[30,6,10],[8,8,8]$: root, one hub, one deepest
  leaf, or one hub's leaves at 1;
* lollipops ($K_m$ plus a path; $(m,L)=(10,20),(30,50)$), spiders, dumbbells;
* random graphs (giant component of $G(500,c/500)$ with $c=1.5,4$; preferential attachment with $m=1,2$; random
  3-regular): the max-degree vertex, a random vertex, a BFS ball of 10%, or a BFS half at 1.

All other values are 0. Paths and cycles are omitted ($p$-independent, §2). Each cell uses $R=100$ runs on common seeds,
reduced for very slow cells under a step budget; cells whose 4-run pilot hit the step cap are listed as censored. This is
a screen: small sizes, about 10% errors.

Largest forward ratios $\mathbb E\tau_{p_2}/\mathbb E\tau_{p_1}$:

| set | top cells (family, parameters, profile, $n$: ratio) | best cell of any other family |
|---|---|---|
| $(2,3,\frac14)$ | broom $L=30,M=100$, 22% bristles, 130: $6.0\pm0.8$; star of stars $8\times8$, root, 73: $4.5\pm0.4$; $10\times6\times10$, one hub, 671: $4.2\pm0.4$; $30\times6\times10$, root, 2011: $4.1\pm0.3$ | $K_{10,100}$, one small-side vertex: $3.8\pm0.4$ |
| $(2,10,\frac14)$ | star of stars $30\times30$, root, 931: $10.8\pm1.0$; $30\times6\times10$, root, 2011: $9.3\pm0.7$; broom $L=30,M=100$, 22%, 130: $8.9\pm0.6$; broom $L=100,M=100$, 22%, 200: $8.9\pm0.5$ | $K_{10,100}$, one small-side vertex: $5.0\pm0.3$ |
| $(2,3,0.1)$ | broom $L=100,M=100$, 7%, 200: $52\pm6$; broom $L=30,M=100$, 7%, 130: $23\pm7$; star of stars $30\times30$, root, 931: $11.8\pm2.0$; broom $L=10,M=50$, 7%, 60: $9.8\pm0.7$ | $K_{30,30}$, one big-side vertex: $4.6\pm0.3$ |
| $(1.5,4,\frac14)$ | broom $L=100,M=100$, 30% bristles, 200: $10.3\pm1.0$; star of stars $8\times8\times8$, one hub, 585: $9.8\pm0.4$; $100\times6$, root, 701: $9.4\pm0.8$; broom $L=30,M=100$, 30%, 130: $9.0\pm0.7$ | $K_{10,100}$, one small-side vertex: $4.6\pm0.4$ |

One cell was censored: for $(1.5,4,\frac14)$ the depth-10 binary tree with the left subtree at 1. All four $p_1$ pilot runs
exceeded $5\cdot10^7$ steps, while $\tau_4\approx7.65\cdot10^5$; this is a reverse-direction cell (§4.4).

Every large forward ratio in the screen comes from one of the two mechanisms of §4.1–4.2. The broadcast mechanism appears
in the star of stars with the root or a hub at 1 and in $K_{a,b}$ with one vertex at 1: a single source is adjacent to many
vertices whose $p_2$-response to it exceeds $\epsilon$ while the $p_1$-response does not. In $K_{a,b}$ these "hubs" are the
vertices of the opposite side. For example, in $K_{10,100}$ under $p=10$ the big-side response is
$1/(1+9^{1/9})=0.44>\frac14$, while under $p=2$ it is $0.1$. The ratio $5.0\pm0.3$ there is close to $\ln100+\gamma=5.2$.
The brooms with fractional bristles use the lock mechanism. Stars, double stars, binary trees, lollipops, spiders, dumbbells
and the random graphs never exceeded $4.1$ in any set. The largest of these, $3.6\pm0.2$ for $(1.5,4)$ on a random 3-regular
graph with one vertex at 1, is again of broadcast type: each neighbour's 4-mean of $\{1,0,0\}$ is $0.44>\frac14$, while its
1.5-mean is $0.2$.

### 4.4 Reverse direction ($\mathbb E\tau_{p_1}\gg\mathbb E\tau_{p_2}$)

Here the larger exponent is much faster. The largest reverse ratios in the screen come from bottlenecks between two
clusters:

| family, profile | $n$ | $(2,3,\frac14)$ | $(2,10,\frac14)$ | $(2,3,0.1)$ | $(1.5,4,\frac14)$ |
|---|---|---|---|---|---|
| double star $a=b=16$, hub and its leaves at 1 | 34 | 2.47 | 3.26 | 2.63 | 36.6 |
| double star $a=b=64$, same | 130 | 5.07 | 8.46 | 5.51 | 392 |
| double star $a=b=256$, same | 514 | 10.9 | 24.2 | 11.6 | 4194 ($R=13$) |
| double star $a=b=256$, hub only at 1 | 514 | 8.64 | 14.0 | 10.1 | 3281 ($R=14$) |
| binary tree depth 6, left subtree at 1 | 127 | 2.74 | 4.57 | 2.81 | 52.7 |
| binary tree depth 8, same | 511 | 4.72 | 10.6 | 4.83 | 399 ($R=14$) |
| binary tree depth 10, same | 2047 | 8.59 | 26.5 | 8.73 | $>65$ (censored) |
| dumbbell $m=20$, $L=5$, one clique at 1 | 45 | 10.0 | 30.4 | 10.0 | 4404 ($R=33$) |
| preferential attachment $m=1$, $n=500$, BFS half at 1 | 500 | 4.46 | 7.39 | 4.75 | 319 ($R=30$) |
| broom $L=100$, $M=100$, all bristles at 1 | 200 | 9.9 | 43.5 | 3.7 | 46.2 |

Entries are $\mathbb E\tau_{p_1}/\mathbb E\tau_{p_2}$, from $R=100$ runs unless stated. Relative errors are $\le2.3\%$ in
the two-cluster rows (double star with hub and leaves, binary tree, dumbbell, preferential attachment). There the times
are nearly deterministic: a slow, law-of-large-numbers relaxation across the bottleneck. The hub-only double star rows
have errors of 5–16%, and the broom rows 8–12%.

[heuristic] On a double star the information crosses the bridge at rate $\asymp a^{-1/(p-1)}$ per hub update, since a hub
of degree $a+1$ moves a fraction $\approx1/(1+a^{1/(p-1)})$ of the gap toward its single far neighbour. This predicts a
reverse ratio $\asymp a^{1/(p_1-1)-1/(p_2-1)}$: $a^{1/2}$ for $(2,3)$ (observed growth factors $2.05$ and $2.15$ per factor
4, i.e. exponent $0.52$–$0.55$) and $a^{8/9}$ for $(2,10)$ (observed exponent $0.69$–$0.76$ and increasing). For
$(1.5,4)$ it predicts $a^{5/3}$, and the observed growth factors are $10.7$ and $10.7$ per factor 4 (exponent $1.71$). So numerically
the reverse ratio grows polynomially at fixed $(p_1,p_2,\epsilon)$, most steeply for $p_1<2$. There a vertex of degree $d$
with a single dissenting neighbour moves only a fraction $\approx d^{-1/(p_1-1)}$ ($=d^{-2}$ at $p_1=1.5$) of the gap.

### 4.5 What the numerics do not show

* They do not prove unboundedness. For $(2,3,\cdot)$ and $(1.5,4,\frac14)$ the broom data cover $n\le6.4\cdot10^4$ (or
  $1.6\cdot10^4$) with a few dozen runs at the largest sizes. The power-law fits have acceptable $\chi^2$, but the exponents
  are effective exponents over 2.5 decades.
* For $(2,10,\frac14)$ both families grow slowly: broom $17.5\to24.6$ over $n=6.4\cdot10^4\to10^6$ (6–24 runs per point),
  broadcast tree $18.3\pm1.1$ at $n=5.1\cdot10^5$. The data cannot separate $\ln n$ growth from a small power. For the
  broom, the slow but steady rise of $\mathbb E\tau_{10}/N$ (local exponent $\approx0.24$, close to the heuristic $2/9$)
  argues against saturation.
* Broadcast tree at fixed $(K,A)$: the observed $\ln M$ law must break down at very large $M$ (§4.2). The data only show
  that no breakdown occurs up to $M=10^4$.
* Broom with hub$_0=0$: the $p_2$ time distribution is bimodal and heavy-tailed, so the means at $n\ge16000$ (16–60 runs)
  have 15–35% errors.
* Exact expectations were used only for validation (truncated, tiny graphs). All ratios are Monte Carlo.

### 4.6 Notes for the theory roles

* Broom, $(2,3,\frac14)$: $\mathbb E\tau_3/N$ grows with fitted exponent $0.93$ (hub$_0=\rho$). This supports constructor A's
  conjecture that the ratio is $\asymp n/\ln n$; Theorem B proves $\gtrsim\sqrt n/\ln n$.
* For $p_1<2$, the "sticky" behaviour of the $p_1$-mean at existing clusters can break the $p_1$ side of a construction
  (§4.1). A proof of the general case (§3.7 of `constructor_A.md`) should start the hub at 0 (or below the $p_1$ lock)
  when $p_1<2$.
* The broadcast tree gives a second, simpler mechanism (one clock for $p_1$ against a coupon collector for $p_2$), with
  $\tau_{p_1}=T_s$ exactly in all runs. It yields only $\ln n$ and needs $A\to\infty$ for a proof.

## 5. Survey and reverse-direction data files

`code_comp/results/survey_*.json`, `survey_log*.txt` (every cell: $\mathbb E\tau_{p_1}$, $\mathbb E\tau_{p_2}$, ratio, SE, $R$;
censored cells with pilot values).

## 6. Files and reproduction

All under `targets/lp-consensus/code_comp/` (run from that directory; `NUMBA_NUM_THREADS` sets parallel replicates).

* `lpdyn.py`: simulator (RNG, $p$-mean solver, generic CSR dynamics `run_once`/`run_many`, trajectory and snapshot
  helpers, grouped star simulation, graph constructors, statistics).
* `validate.py`: `python3 validate.py pmean tau deg2 exact star` (§2).
* `star_example.py`: `python3 star_example.py 10000` (§3).
* `broom.py`: e.g. `python3 broom.py 2_3_0.25 250,1000,4000,16000,64000 200,200,100,40,12 rho` (§4.1).
* `broadcast.py`: e.g. `python3 broadcast.py 2_3_0.25 10,30,100,300,1000,3000,10000 400 200 3000` (§4.2).
* `survey.py`: `python3 survey.py SET[,SET...] R [filter]` (§4.3). Optional environment variables: `SURVEY_TPILOT` (pilot
  step cap, default $2\cdot10^8$) and `SURVEY_BUDGET` (steps per cell, default $3\cdot10^9$). Runs used:
  * `python3 survey.py 2_3_0.25 100`, run before the fractional-bristle broom profiles existed; those cells come from
    `python3 survey.py 2_3_0.25 100 broom` → `survey_2_3_0.25_broom.json`;
  * `python3 survey.py 2_10_0.25,2_3_0.1 100`;
  * `SURVEY_TPILOT=5e7 SURVEY_BUDGET=6e8 python3 survey.py 1.5_4_0.25 100`.
* `summarize.py`: prints the markdown tables of this file from `results/*.json`.
* `results/`: JSON outputs and logs of every run quoted here.
