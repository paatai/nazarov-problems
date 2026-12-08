# Hostile audit, phase 2 — barker-larman-planar (N116 = P137-Q5)

Auditor role: hostile referee (`targets/ROLES.md`). File audited: `constructor_A_phase2.md`, md5 `53b93d99176e955640b95812deec20ec`
(verified), commit `ca0f9d46` (verified; the file is unchanged since that commit). Code audited: `code_A/rigorous_defect.py`,
`code_A/crosscheck_random.py`, `code_A/hp_gn.py`, `code_A/hp_cauchy.py`, `code_A/jac_*.py`, `code_A/normal_form_check.py`, and the
coefficient files `code_A/hp_gn_coeffs_d{δ}_M256.txt` with their logs `..._M256_rigorous_N{N}.txt`.
Scratch code and outputs of this audit: `code_hostile_phase2/` (all small `.txt`/`.py`).

Definitions used (NOTE §2, `constructor_A.md` §1): $L_\theta=\{\langle x,u(\theta)\rangle=1\}$, $\ell_K(\theta)=$ length of $K\cap L_\theta$,
$R=R_{\pi/2}$, $\ell_{RK}(\theta)=\ell_K(\theta-\pi/2)$, which equals $\ell_K(\theta+\pi/2)$ when $K=-K$.

Status: complete (2026-12-08). Verdicts and recommendation: §9.

## 1. Reproduction of the certificates of Theorem 3

The unmodified script `code_A/rigorous_defect.py` was rerun at 512 bits on copies of the six coefficient files
(`code_hostile_phase2/rerun/`, driver `run_all.sh`; the script writes its log next to its input, so the copies keep the
constructor's logs untouched). Settings exactly as in the Thm 3 table.

| δ | N | (s,t) | rerun log vs stored log | RESULT (rerun) |
|---|---|---|---|---|
| 0.08 | 600 | (0.2, 0.25) | identical except timing lines | 2.43760e-90 |
| 0.12 | 600 | (0.18, 0.25) | identical except timing lines | 2.78304e-86 |
| 0.20 | 700 | (0.15, 0.25) | identical except timing lines | 1.79466e-72 |
| 0.25 | 700 | (0.12, 0.25) | identical except timing lines | 1.81530e-59 |
| 0.30 | 1800 | (0.04, 0.15) | identical except timing lines | 2.86034e-56 |
| 0.35 | 3000 | (0.02, 0.15) | identical except timing lines | 9.78997e-48 |

Run times 24–157 s per body (constructor: 24–124 s). The echoed coefficient lists in the logs are the files' decimal strings, and the
files contain only even $k$ (checked), so nothing is silently dropped by the reader.

### 1.1 Independent evaluation (no code shared with `code_A/`)
`code_hostile_phase2/indep_checks.py` → `indep_d{δ}.txt`. It uses (i) exact rational arithmetic on the decimal strings for
$\sum_k|c_k|$ and for the Lipschitz constants $S_j=\sum_kk^j|c_k|$; (ii) a grid of 20001 points on $[0,\pi/2]$ plus the Lipschitz bounds
$|\rho'|\le S_1$ and $|f'|\le2S_0S_1+3S_1S_2+S_0S_3$ for $f=\rho^2+2\rho'^2-\rho\rho''$ (binary64 grid values with a $10^{-9}$ allowance —
a cross-check, not an interval proof); (iii) $\ell_K$ computed from a *different* equation: on $L_\theta$ the point $u(\theta)+s\,v(\theta)$ has
modulus $\sqrt{1+s^2}$ and polar angle $\theta\mp\arctan s$, so the chord ends are the roots $s_\pm>0$ of $\sqrt{1+s^2}=\rho(\theta\mp\arctan s)$
(220 digits, bisection then Newton), and $D(\theta)=\ell_K(\theta)-\ell_K(\theta-\pi/2)$ is formed from the definition
$\ell_{RK}(\theta)=\ell_K(\theta-\pi/2)$, without using central symmetry.

| δ | $\sum\lvert c_k\rvert$ (exact) | min ρ ≥ | max ρ ≤ | min f ≥ | ρ(0)−ρ(π/2) | max of $\lvert D\rvert$ at 200 random θ | certified node max |
|---|---|---|---|---|---|---|---|
| 0.08 | 1.4979951 | 1.33797 | 1.49797 | 1.4016 | 0.159990157258 | 2.67e-91 | 2.72e-91 |
| 0.12 | 1.5427255 | 1.30263 | 1.54265 | 1.1559 | 0.239995232479 | 3.06e-87 | 3.10e-87 |
| 0.20 | 1.6380923 | 1.23723 | 1.63747 | 0.7406 | 0.400205040355 | 1.96e-73 | 1.97e-73 |
| 0.25 | 1.7021142 | 1.20010 | 1.69958 | 0.5237 | 0.499431162796 | 1.93e-60 | 1.99e-60 |
| 0.30 | 1.7740988 | 1.16923 | 1.75772 | 0.5119 | 0.588431942039 | 2.82e-57 | 2.84e-57 |
| 0.35 | 1.8443317 | 1.13630 | 1.82485 | 0.3048 | 0.688465523394 | 9.05e-49 | 9.21e-49 |

Every number agrees with the constructor's (columns 2–6 within the Lipschitz slack of my grid; the claimed bounds
$\max\rho\le\sum|c_k|\le1.4980,\ 1.5428,\ 1.6381,\ 1.7022,\ 1.7741,\ 1.8444$ hold, the closest margin being $1.2\cdot10^{-6}$ at δ = 0.3), and
the random-point maxima of $|D|$ sit just below the certified node maxima, as they should for a function whose sup is attained near
the nodes' scale. Also $\ell_K(\theta+\pi)=\ell_K(\theta)$ to all 220 digits (central symmetry), and $\ell_K\approx2.0016$–$2.032$ (the
disc $\sqrt2B$ has $\ell\equiv2$).

All stored logs of the truncation tables of §1b (δ = 0.2, M = 32–256; δ = 0.3, M = 128–256) and of Thm 2 (M = 128) were read; every
RESULT line agrees with the number printed in `constructor_A_phase2.md`. Thm 1 and its δ-family table (the five double-precision
$M=32$ bodies, 128 bits, $N=300$, $(s,t)=(0.1,0.25)$) were rerun in a temporary directory: all five RESULT lines and all intermediate
bounds agree digit for digit with `code_A/coeffs_p1_q4_s4_M32_R3_d{δ}_rigorous_N300.txt` ($8.88\cdot10^{-14}$, $6.03\cdot10^{-15}$,
$2.18\cdot10^{-14}$, $4.63\cdot10^{-14}$, $1.78\cdot10^{-12}$); the only textual difference is one header comment of the script, edited
after those logs were written.

### 1.2 Negative tests (perturbed inputs; `code_hostile_phase2/perturb/`, logs `stdout_P*.txt`)
All on the δ = 0.08 body, 512 bits, N = 600, (s,t) = (0.2, 0.25) unless stated.

| test | change | expected | certified bound obtained |
|---|---|---|---|
| P1 | $c_2\mathrel{+}=10^{-60}$ (exact decimal) | rises to the $10^{-61}$–$10^{-60}$ level | $6.16\cdot10^{-61}$ (node max $6.9\cdot10^{-62}$) |
| P2 | $c_{256}\mathrel{+}=10^{-85}$ | rises to about $10^{-85}$–$10^{-84}$ | $5.11\cdot10^{-84}$ |
| P3 | free $R$-odd modes $c_6,c_{10},\dots,c_{254}$ set to 0 | large (fixed-$w$ body, $v$ not re-solved) | $7.11\cdot10^{-6}$ |
| P8 | $c_4\mathrel{+}=10^{-3}$ | large | $9.97\cdot10^{-3}$ |
| P4 | $s=0.22$ (needs $0.22+0.0416\le0.25$) | strip condition fails | condition printed `False`, `AssertionError`, no RESULT |
| P5 | $N=100$ | aliasing tail $4Me^{-0.4\cdot101}/(1-e^{-0.4})$ dominates | $1.56\cdot10^{-16}$ |
| P6 | audit copy `rd_shift.py`: $D=\ell(\theta)-\ell(\theta+\pi/2+10^{-30})$ | about $\lvert\ell'\rvert\cdot10^{-30}$ | $7.69\cdot10^{-32}$ |
| P7 | 128-bit arithmetic | precision floor, enclosure still valid | $5.07\cdot10^{-35}$ (midpoints $4.7\cdot10^{-37}$) |

The certificate reacts to every perturbation in the expected direction and size, refuses to certify when the strip hypothesis of
Lemma 2 fails, and degrades honestly when the node count or the precision is too low. `code_hostile_phase2/arb_parse_test.py`
confirms that `arb(str)` returns a ball containing the exact decimal value (at 128 and 512 bits), so the certified bodies are exactly
the decimal-coefficient bodies of the files.

## 2. Line-by-line audit of `code_A/rigorous_defect.py`

- **Input.** `.txt` path: every line `k c_k` with $k$ even is parsed by `arb(c_k)` *after* `ctx.prec` is set, i.e. an enclosure of the
  exact decimal (tested above). Zero coefficients are skipped (`float(v) != 0.0`); a nonzero coefficient below $10^{-308}$ would be
  silently dropped, but the smallest one present is $\approx10^{-81}$, so this does not occur. The float copy `cf` is used only for
  starting values.
- **(i)–(iii).** 4000 balls with centres $\mathrm{fl}((i+\frac12)/4000)\cdot\frac\pi2$ and radii $\frac{0.5}{4000}\cdot\frac\pi2\cdot(1+10^{-7})$ cover
  $[0,\pi/2]$ with overlap far larger than the float error of the centres. $\rho,\rho',\rho''$ are evaluated on each ball, so the lower
  bounds hold on whole intervals, not just at nodes. $\rho$ is even and $\pi$-periodic and $f=\rho^2+2\rho'^2-\rho\rho''$ is invariant under
  $\varphi\mapsto-\varphi$ and $\varphi\mapsto\varphi+\pi$, so $[0,\pi/2]$ suffices. $f>0$ with $\rho>0$ is positive curvature of the polar curve
  $\rho(\varphi)u(\varphi)$; a closed curve that winds once around $0$ with positive curvature bounds a strictly convex body. Correct.
- **Nodes.** $\theta_j=\pi j/n$, $n=2N+1$, enclosed as balls. Midpoint Newton (8 steps at 512 bits) gives a centre $p$; then the interval
  Newton test $p-g(p,\Theta_j)/g_\varphi(\Phi,\Theta_j)\subset\operatorname{int}\Phi$, $\Phi=p\pm2^{-474}$, is evaluated with the *ball* $\Theta_j$, so for
  every $\theta\in\Theta_j$ (in particular the exact node) the root in $\Phi$ exists, is unique, and lies in the returned ball. A zero
  derivative enclosure would make the test fail, not pass. Correct.
- **Branch check.** `assert 0 < θ−a < π/2` and `0 < b−θ < π/2` (ball comparisons, true only if the whole ball qualifies). Any root
  with $\theta-\varphi\in(0,\pi/2)$ satisfies $\theta-\varphi=\arccos(1/\rho(\varphi))=\alpha(\varphi)$, i.e. it is the unique real fixed point of the
  contraction of Lemma 2, hence the geometric chord end. Correct. (Robustness only: these checks, and the final `assert cond`, are
  `assert` statements and would be skipped under `python -O`; replace by explicit `raise`. The logs were produced without `-O`, as
  the printed `True` flags and my reruns show.)
- **$\ell$ formula.** The point of $L_\theta$ at polar angle $\varphi=\theta-\arctan s$ is $u(\theta)+s\,v(\theta)$, so the chord has length
  $\tan(\theta-a)+\tan(b-\theta)$: this is $\ell_K(\theta)=\operatorname{length}(K\cap L_\theta)$ exactly as in NOTE §2. $D(\theta)=\ell_K(\theta)-\ell_K(\theta+\pi/2)$
  equals $\ell_K-\ell_{RK}$ because $\ell_{RK}(\theta)=\ell_K(\theta-\pi/2)$ and $\ell_K$ is $\pi$-periodic for $K=-K$ (checked numerically too, §1.1).
- **Strip boxes.** $300\times n_y$ boxes; real centres $\pi(2i+1)/600$ (balls) with radius $\frac\pi{600}\cdot1.001$, imaginary centres
  (floats) with radius $\frac{t}{n_y}\cdot1.001$. They cover $[0,\pi]\times[-t,t]$, a full period of the $\pi$-periodic functions
  $\rho,\alpha,E$. On each box: $|\rho|$ lower bound, $\operatorname{Re}(1-\rho^{-2})$ lower bound, $|\alpha'|=|\rho'|/|\rho^2\sqrt{1-\rho^{-2}}|$ upper bound,
  $|\operatorname{Im}\arccos(1/\rho)|$ upper bound and $|E|=|\rho\sqrt{1-\rho^{-2}}|$ upper bound, all with acb ball functions. Since
  $|1/\rho|\le1/1.12496<0.89$ on $U$ in every case (the smallest $|\rho|$ over the six logs), no acb call is near a branch cut of
  $\arccos$ (cuts on $|z|\ge1$ real) or of $\sqrt{1-\rho^{-2}}$ (cut where $\rho^{-2}\ge1$). The decision
  `s + sup|Im α| <= t` uses the float values $s,t$ consistently with the later tail formula. Correct.
- **Combination.** $\Lambda=2+H_N$ in ball arithmetic; tail $=4Mq^{N+1}/(1-q)$, $q=e^{-2s}$, $M=4\sup_U|E|$; result
  $\Lambda\cdot\max_j|D(\theta_j)|+$ tail, upper endpoint. Matches Lemmas 1–2. Correct.
- **Float steps that could affect a conclusion:** none found. Floats enter only through starting values (`froot`), box centres/radii
  (with explicit overlap margins), and printed diagnostics.

`crosscheck_random.py` (non-rigorous; arb midpoints, bisection starts) is a sensible spot check and its maxima (Thm 3, last bullet)
agree with my independent evaluation (§1.1). `hp_gn.py` (Levenberg–Marquardt) and `hp_cauchy.py` only *produce* and *describe* the
coefficients; no rigorous claim depends on them except $\sum|c_k|$, which I recomputed exactly (§1.1). `jac_*.py` and
`normal_form_check.py` support claims tagged [numerical]/[heuristic] only; I read them (the matrix is $J_{m'm}=\delta_{m'm}+
\widehat{e^{2im'\arctan r}}(m'-m)$, which equals Prop 7's $\delta_{m'm}-\widehat{e^{im'A(u)}}(m'-m)$ for $m'\equiv2\bmod4$). Spot rerun:
`jac_foldfree.py` on the stored δ = 0.2 body, $k=1$, $N_t=40,80,160$, grid 8192 (`code_hostile_phase2/jac_foldfree_spot_d0.2_k1.txt`)
reproduces the stored line `code_A/jac_foldfree_d0.2.txt` digit for digit (0.6331, 0.5050, 0.4861). The off-diagonal row-$\ell^1$ maxima
4.59, 6.50, 8.97, 12.53 quoted in §3(c) are those of `code_A/jac_spectrum_d0.2.txt`.

## 3. Mathematics of the certificate

### 3.1 Lemma 1 (trigonometric interpolation) — VALID
- Aliasing: on $n=2N+1$ nodes each mode $e^{ikt}$, $|k|>N$, is reproduced by its alias $e^{i\tilde kt}$, $|\tilde k|\le N$, so
  $|f-I_nf|\le2\sum_{|k|>N}|\hat f_k|$. Shifting the contour to $\operatorname{Im}t=\mp s''$ and letting $s''\uparrow s'$ (continuity on the closed
  strip) gives $|\hat f_k|\le Me^{-s'|k|}$; the geometric sum is $4Me^{-s'(N+1)}/(1-e^{-s'})$. Correct.
- Lebesgue factor: $|L_j|\le1$ and, from $\sin(\tau/2)\ge\tau/\pi$ on $[0,\pi]$, $|L_j|\le\pi/(n|\tau|)$. The two nodes nearest $t$ give at most
  $2$; the other $2N-1$ nodes, the $k$-th one on each side at distance $\ge kh$, give at most $2\sum_{k\le N}1/(2k)=H_N$. So $2+H_N$ is a
  valid (not sharp) bound. Correct.
- Use: $f(t)=D(t/2)$ is $2\pi$-periodic (the identity $D(\theta+\pi)=D(\theta)$ continues off $\mathbb R$), holomorphic on $|\operatorname{Im}t|<2s$,
  and its nodes $t_j=2\pi j/n$ are the script's $\theta_j=\pi j/n$, all $n$ of them (no symmetry reduction, checked in the loop).

### 3.2 Lemma 2 (continuation of the chord ends) — VALID
- For $|\operatorname{Im}\theta|\le s$ the maps $\varphi\mapsto\theta\mp\alpha(\varphi)$ send the closed convex strip $U$ into itself
  ($|\operatorname{Im}|\le s+\sup_U|\operatorname{Im}\alpha|\le t$) and are $\lambda$-Lipschitz there (mean-value inequality on segments). Banach's theorem
  gives a unique fixed point in $U$; the iterates from a constant start are holomorphic in $\theta$ and converge uniformly, so
  $a(\theta),b(\theta)$ are holomorphic on the open strip and continuous on the closed one.
- Branches: $|1/\rho|<1$ on $U$ keeps $1/\rho$ off the cuts $(-\infty,-1]\cup[1,\infty)$ of the principal $\arccos$;
  $\operatorname{Re}(1-\rho^{-2})>0$ keeps $\sqrt{1-\rho^{-2}}$ on its principal sheet, and $\alpha'=\rho'/(\rho^2\sqrt{1-\rho^{-2}})$ uses the same branches.
  On $\mathbb R$, $\rho>1$ and $\alpha\in(0,\pi/2)$; a geometric chord end ($\theta-a\in(0,\pi/2)$, $\rho(a)\cos(\theta-a)=1$) satisfies $\theta-a=\alpha(a)$,
  so it is the fixed point. Uniqueness in $U$ even makes the convexity argument for uniqueness of the real roots unnecessary.
- $E=\rho\sqrt{1-\rho^{-2}}=\tan\alpha$ on $\mathbb R$, so $\ell_K=E(a)+E(b)$ there and the right side is the continuation;
  $|D|\le4\sup_U|E|$ on the closed strip. Correct.
- Margins in the six $M=256$ logs (rerun, §1):

| δ | $(s,t)$ | $\sup_U\lvert\operatorname{Im}\alpha\rvert\le$ | $t-s-\sup\lvert\operatorname{Im}\alpha\rvert$ | $\lambda\le$ | $\min_U\lvert\rho\rvert\ge$ | $\min_U\operatorname{Re}(1-\rho^{-2})\ge$ |
|---|---|---|---|---|---|---|
| 0.08 | (0.2, 0.25) | 0.04163 | 0.0083 | 0.1306 | 1.3286 | 0.4335 |
| 0.12 | (0.18, 0.25) | 0.05958 | 0.0104 | 0.2000 | 1.2892 | 0.3984 |
| 0.20 | (0.15, 0.25) | 0.09725 | 0.0027 | 0.3531 | 1.2164 | 0.3241 |
| 0.25 | (0.12, 0.25) | 0.12447 | 0.0055 | 0.4797 | 1.1745 | 0.2750 |
| 0.30 | (0.04, 0.15) | 0.10433 | 0.0056 | 0.5346 | 1.1598 | 0.2566 |
| 0.35 | (0.02, 0.15) | 0.12354 | 0.0064 | 0.6363 | 1.1249 | 0.2097 |

  (Upper bounds rounded up, lower bounds and margins rounded down, from the printed balls.) The tightest margin (0.0027 at
  δ = 0.2) comes from a ball upper bound, hence is genuine; test P4 (§1.2) shows that the script refuses when the condition fails.

### 3.3 Theorem 3: from the computed numbers to the statement — VALID
For each δ the chain is complete:
1. $\rho\ge\min\rho$ on all of $\mathbb R$ (interval enclosures on $[0,\pi/2]$, evenness, $\pi$-periodicity), so $1.3379B\subset K$ at δ = 0.08 and
   $B\subset\operatorname{int}K$ in all six cases.
2. $\max\rho\le\sum_k|c_k|$, so $K\subset1.498B$ (δ = 0.08). This bound is *not* produced by `rigorous_defect.py`; the only code in
   `code_A/` that computes it is `hp_cauchy.py` (160-digit floats). I recomputed all six sums in exact rational arithmetic (§1.1); they
   are below the printed bounds by at least $1.2\cdot10^{-6}$. Correct.
3. Curvature numerator $>0$ on intervals covering a period, $\rho>0$: the polar curve is a closed curve of turning number one with positive
   curvature, hence bounds a strictly convex set. Only even $k$ occur, so $K=-K$.
4. $\rho(0)-\rho(\pi/2)$ is a ball, so $\|\rho_K-\rho_{R_{\pi/2}K}\|_\infty\ge0.15999$ and $K\ne R_{\pi/2}K$.
5. Defect: $\ell$ is exactly the chord length of NOTE §2 (§2 above); node values are enclosed by interval Newton with ball nodes;
   Lemma 2 gives the strip bound on $|\operatorname{Im}\theta|\le s$, which is exactly the strip Lemma 1 needs; Lemma 1 bounds
   $\sup_{\theta\in\mathbb R}|D|$. Nothing is inferred from a finite sample.

The only external trust is in the arb/acb ball library (python-flint 0.9), which is standard. Cosmetic fixes, not affecting
validity: (T-a) replace the `assert` checks by explicit `raise`; (T-b) let the script print the enclosure of $\sum|c_k|$, so that every
clause of the theorem comes from one certified log; (T-c) define "ε-counterexample" where it is first used (a pair
$(K,R_{\pi/2}K)$ with $\|\ell_K-\ell_{RK}\|_\infty\le\varepsilon$ and radial gap $\ge c$), or say "ε-approximate counterexample", so that it is not read
as a counterexample.

### 3.4 Theorems 1–2, the truncation tables, Corollaries 1–2 — VALID
Thm 1 and its family table were rerun (identical); Thm 2 and the §1b tables use the same code path (logs read, consistent).
Corollaries 1–2 follow at once: both $K$ and $R_{\pi/2}K$ lie in the stated class (all conditions are rotation invariant; the tightest
case is δ = 0.25 with $\min\rho\ge1.20012$, curvature numerator $\ge0.52416$), and $\omega$ nondecreasing lets one evaluate it at the
certified bound instead of the true defect. Arithmetic checked: $0.15999/2.4376\cdot10^{-90}=6.56\cdot10^{88}$,
$0.15999/(2.4376\cdot10^{-90})^{1/2}=1.02\cdot10^{44}$, $0.15999/(2.4376\cdot10^{-90})^{1/4}=4.05\cdot10^{21}$; for the logarithmic modulus
$\max_\delta\,\mathrm{gap}\cdot\ln(1/\varepsilon)=0.49943\cdot135.25=67.5$ (δ = 0.25; δ = 0.2 gives 66.1). The $e^{-c/\delta}$ bounds of §5
($c>16.5,23.6,33.0,38.3,37.8$) and the splitting-scale distances of §4b (14, 46, 42, 44, 38 orders) are also arithmetically right.

## 4. Proposition 11 (compactness reduction) — VALID; the record needs a wording fix
Proof checked step by step.
- Blaschke selection in $R_0B$; the limit is a centrally symmetric convex body with $r_0B\subset K_\infty\subset R_0B$ (closed conditions).
- If $B(p,r)\subset L$, then $hB\subset(h/r)(L-p)$ and, by convexity, $L+hB\subset p+(1+h/r)(L-p)$; so $\rho_{K,p}\le(1+h/r)\rho_{L,p}$ and
  $|\rho_{K,p}-\rho_{L,p}|\le(R/r)h$. Correct.
- $u(\theta)\in\operatorname{int}K$, $B(u(\theta),r_0-1)\subset K\subset B(u(\theta),R_0+1)$, and $\ell_K(\theta)$ is the sum of the two radial values about
  $u(\theta)$ in the directions $\pm u(\theta)^\perp$; hence the constant $2(R_0+1)/(r_0-1)$ ($=30$). With $p=0$ the gap passes to the limit
  and forces $K_\infty\ne R_{\pi/2}K_\infty$ (central symmetry gives $\rho_{RK}(0)=\rho_K(\pi/2)$). $R_{\pi/2}$ is a $d_H$-isometry, so
  $\varepsilon(K_\infty)\le\varepsilon(K_n)+60\,d_H(K_n,K_\infty)$. Correct.

Remarks.
- Sharper form: $\varepsilon$ is 60-Lipschitz on the compact space $(\mathcal C,d_H)$, so the infimum is a minimum. Either some $K\in\mathcal C$ has
  $\varepsilon(K)=0$, or $\eta(r_0,R_0,c):=\min_{\mathcal C}\varepsilon>0$; Thm 3 gives $\eta(1.2,2,0.15999)\le2.44\cdot10^{-90}$ etc. This is the cleanest
  statement of the rigorous content.
- Scope of the "iff": it concerns pairs of the special form $(K,R_{\pi/2}K)$ with $K\in\mathcal C(r_0,R_0,c)$. The coordinator's line in
  `AUDIT.md` ("a counterexample exists iff the minimum of the chord defect over a compact class of bodies is zero") must say so;
  general pairs $(K_1,K_2)$ need the same statement for a compact class of pairs (same proof).
- "No finite computation can show this" should read "no finite list of ε-bodies can show this": a computer-assisted existence proof
  is itself a finite computation.
- Novelty: routine (Blaschke selection plus a Lipschitz estimate), and it duplicates `audit_hostile.md` §5.3, as the file says.

## 5. §2, structure of the linearisation
- **Prop 7 — VALID.** $\Pi_{\rm odd}=\frac12(1-R^*)$ and $R^{*2}=1$ on $\pi$-periodic functions give $\Pi_{\rm odd}R^*=-\Pi_{\rm odd}$; with
  $\sigma=R\psi'$ the first form becomes the second. The matrix agrees with the one coded in `jac_*.py`.
- **Prop 8 — VALID WITH FIXES.** The transposition argument is right: $\langle(g\circ\psi')\psi'',\varphi\rangle=\langle g,\varphi\circ\psi'^{-1}\rangle$, and
  invariance under $\psi$ follows from $R$-oddness. Fixes: (i) "$\mathrm{Fix}(\psi')=\sigma^{-1}(u^{-1}(0))$ equals the crossing set" needs
  $u^{-1}(0)=w^{-1}(0)$, e.g. $v=wg$ with $|g|<1$ ($u=w(1+g)$); state it. (ii) The annihilator is computed for unconstrained $h$; normalisations
  such as fixed $c_2$ change it by a finite-dimensional space; say so. (iii) The names $\psi'$ (a map, not a derivative) and $\psi''$ (its
  derivative) invite misreading; rename, e.g. $\psi_-$ and $\psi_-'$.
- **Prop 9 — VALID.** (a) The sign-alternation argument is correct (strictness comes from $\ell_K=\ell_{K'}$); I rederived
  $\int_0^\pi sf=-4\,\mathrm{sgn}(w'(x_0))(\partial^{-1}f)(x_0)$ with $\partial^{-1}f$ the $R$-odd antiderivative. (b) $\det DT_\ell=-1$, the tangent-frame
  determinant is $d_k=-2w'(x_k)$, and $w'(x_{k+1})=-w'(x_k)$ by $R$-oddness; the identity follows. (c) I redid the algebra:
  $(DFh)(x_0)=\frac12(\lambda-\lambda^{-1})\big[h_v(x_0)+\frac{1-\lambda}{1+\lambda}h_w(x_0)\big]$, and $\frac{1-\lambda}{1+\lambda}=-\frac{v'}{w'}$ is equivalent to
  $(1-v')^2-w'^2=1$. (d) follows. Wording fixes: §0 says the fold "is caused by an area identity". The cokernel element $\mathrm{sign}(w)$
  comes from the sign alternation (a), which does not use (b); the area identity is what makes the augmentation by $c=0$ fail (c)–(d).
  Also "fold" is loose: what is proved is that $DF$ is never onto at an exact solution (range in the closed hyperplane $H_1$).
  Attribution: $\det DT_\ell=-1$ is the area-preservation mechanism of Barker–Larman's Lemma 2 (credited there to C. A. Rogers),
  already noted in the first-pass record; cite it at (b).
- **Prop 10 — VALID as a conditional statement.** The step $H_1=DF(\ker Dc)\oplus\mathrm{span}\,DFk_1\Rightarrow DF(\ker Dc)=H_2$ (needs
  $\lambda\ne1$) and $\partial^{-1}H_2=w^2\cdot\{R\text{-odd}\}$ are right for smooth functions. Fix: division by $w^2$ costs two derivatives
  ($q\in H^{k+1}$ with double zeros gives $q/w^2\in H^{k-1}$), so "onto the $R$-odd functions" and (H$_{\rm lin}$) must be stated with matching
  Sobolev indices; this is the derivative loss $d$ that L\*$_1$ has to absorb.
- **§4b reformulation [proved] — VALID** (immediate from the definitions). The expansion and the splitting scale are heuristic and
  correctly tagged.
- **Reporting (not on the audit list).** §0 item 3 states "(H$_{\rm lin}$) holds in $L^2$ and $H^1$ with a uniform constant". The data
  do not show this: at δ = 0.2 ($L^2$: $s_2$ 0.3418 → 0.3365 from $N_t=640$ to 1280; $H^1$: 0.406 → 0.394 from 320 to 640) and at
  δ = 0.02 the minimum is still decreasing, as §5 "Against" itself says. Write "is consistent with … up to 1280 target modes".

## 6. §3, impossibility of a standard radii-polynomial proof — VALID WITH FIXES
§3 is a theorem about one scheme: a fixed-space Newton–Kantorovich / radii-polynomial argument for $F(u)=\Pi_{\rm odd}\ell_K$ in Fourier
coordinates, with $Z_2$ defined through the Lipschitz bound $\|A(DF(x)-DF(\bar x))\|\le Z_2r$ and an approximate inverse that is a
finite block plus a diagonal tail. For that scheme:
- **(a) is proved after one correction.** For $X=L^2$, $H^k$ or polynomially weighted $\ell^1$: composition operators with
  $\sigma_1\ne\sigma_2$ differ by a norm bounded below (plane waves $e^{iN\theta}$ suffice for the family $\sigma_u,\sigma_{u+\epsilon h}$; for general
  pairs use wave packets localised where $\sigma_1\ne\sigma_2$). "No finite $Z_2$ exists, whatever $A$ is" is false as written: for a
  finite-rank smoothing $A$, $u\mapsto A\,DF(u)$ *is* norm continuous. Correct statement: for every injective $A$ with
  $\|I-A\,DF(\bar x)\|<1$ (such $A$ is an isomorphism) one has $\|A(DF(x)-DF(\bar x))\|\ge\|DF(x)-DF(\bar x)\|/\|A^{-1}\|\not\to0$. In analytic
  spaces $A_\tau$ (exponentially weighted $\ell^1$, the usual setting of radii-polynomial proofs) the claim is vacuous: $C_\sigma$ is not
  bounded on $A_\tau$ unless $\sigma$ maps the strip into itself, so $DF(u)\notin L(X,X)$ at all; that case belongs to (b). Also, (a) excludes
  only the Lipschitz form of $Z_2$; the variant that bounds $\sup_{B_r}\|I-A\,DF(x)\|<1$ directly is not excluded by (a) without a
  quantitative lower bound on the jump.
- **(b)** The loss of strip width under composition is proved; that it defeats analytic Newton schemes is heuristic and is tagged so.
- **(c)** The Parseval identity (row $\ell^2$ mass $1$) is proved. The conclusion "any approximate inverse that is diagonal beyond a
  finite block has $\|I-A\,DF\|\ge1$ already on the tail rows" is not proved: in $\ell^2$ one row gives
  $\min_a\big(|1-a(1-d)|^2+|a|^2(1-|d|^2)\big)=\frac{1-|d|^2}{|1-d|^2+1-|d|^2}\to\frac12$ ($d=\widehat{e^{im'A}}(0)\to0$), i.e. only
  $\|I-A\,DF\|\gtrsim2^{-1/2}$. In $\ell^1$ (column sums) the claim is plausible from stationary-phase sizes of the entries but needs that
  argument. Tag the sentence [heuristic] or prove it.
- **(d)** Correct, from Prop 9.
- **§0 item 4** ("No standard radii-polynomial CAP exists for this equation [proved]") overstates. Replace by: "The fixed-space
  radii-polynomial scheme for the ℓ-form, with a Lipschitz $Z_2$ bound and a block-plus-diagonal approximate inverse, cannot be
  set up [proved for the $Z_2$ step; the tail estimate is heuristic]." Other formulations — the $G$-form, the invariant-graph or
  splitting formulation of §4b, FIO-type approximate inverses, a posteriori Nash–Moser — are not excluded, as §3's last paragraph
  in effect says. The ledger entry "[failed] Route (1) with a finite block plus diagonal tail" is correctly scoped.

## 7. Description of the remaining gap (L\*$_1$, L\*$_2$) — VALID WITH FIXES
The description is honest and mostly accurate. Fixes:
- (L-a) §0: "Equivalently, by Prop 11, we need any argument … that the defect infimum over $\mathcal C$ is 0" should read "Alternatively".
  $\inf_{\mathcal C}\varepsilon=0$ is equivalent to the one-body form of L\* in $\mathcal C$, not to L\*$_1$, which is only sufficient (with more).
- (L-b) §5, second bullet: Hamilton's theorem is qualitative. It needs a smooth tame *family* of right inverses (not only a tame
  right inverse at each point) and yields local surjectivity on a neighbourhood whose size it does not make explicit. So "provided the
  defect is small enough" cannot be checked against Thm 3 without the explicit constants of the third bullet; L\*$_1$ alone does not
  give L\* at the computed bodies.
- (L-c) The base point $(\bar g,\bar w)$: for an approximate solution $\bar v$ does not vanish exactly at the zeros of $\bar w$, so
  $\bar g=\bar v/\bar w$ is defined only after an $O(\varepsilon)$ projection of $\bar v$ onto $\{c=0\}$ (and after passing from the polar
  coefficients to tangent-length coordinates). State it.
- (L-d) L\*$_2$ "holds for the 13 values $M=32,\dots,256$": for finitely many $M$ any $C$ works; say that the certified defects fit
  $Cq^M$ with $q\approx e^{-0.6}$.
- Observation (not a fix): a route without explicit constants exists. If L\*$_1$ held uniformly for small δ with constants
  polynomial in $1/\delta$, the formal solutions to all orders (Prop 5c, defect $O(\delta^n)$) plus Nash–Moser with parameters would give
  L\* for small δ. The numerics ($s_2\approx1.65\delta$) are consistent with polynomial constants. This seems more realistic than a
  computer-assisted Nash–Moser proof at δ = 0.08.

## 8. Meaning and novelty of Theorem 3
- **What it proves.** For six explicit analytic, strictly convex, centrally symmetric bodies, the pair $(K,R_{\pi/2}K)$ has radial gap
  $\approx2\delta$ (0.16–0.69) and chord functions that agree to within $2.4\cdot10^{-90}$ to $9.8\cdot10^{-48}$, for every θ. With Prop 11:
  $\min_{\mathcal C}\varepsilon$ is below these numbers in the stated classes. With Cor 2: no stability estimate for (BL) near $\sqrt2B$ in the
  stated class can have $\omega(2.44\cdot10^{-90})<0.16$; Hölder-type stability with any reasonable constant is excluded.
- **What it does not prove.** That (BL) fails; that an exact solution exists near these bodies (there is no a posteriori theorem);
  that $\min_{\mathcal C}\varepsilon=0$; logarithmic stability is not excluded ($C\ge67.5$ only).
- **Evidence value.** The geometric decrease in $M$, the Cauchy coefficients and the passage below the heuristic splitting scale
  $e^{-3\pi/(4\delta^2)}$ by 38–46 orders at δ = 0.2–0.35 are what an exactly solvable problem would show. They are equally compatible with
  an obstruction below the levels reached, or at a scale the heuristic misses. The headline value $2.4\cdot10^{-90}$ (δ = 0.08) is the
  *least* informative: the heuristic splitting scale there is $\approx10^{-160}$, far below it (§4b admits this). I would call the evidence
  "substantial" rather than "very strong".
- **Novelty.** NOTE §3 lists no planar numerical or validated work; the nearest items are higher-dimensional (an approximate
  counterexample in $\mathbb R^4$, an unrefereed $\mathbb R^3$ counterexample preprint). A web search during this audit found nothing newer on
  the planar problem. Rigorous planar ε-approximate counterexamples and the quantitative negative stability of Cor 2: NEW AS FAR
  AS WE CAN TELL (the uncertified near-counterexamples were already recorded as such in phase 1). Prop 11: routine. Props 7–9: new as far
  as we can tell, with the attribution note of §5. §3: applies classical facts about composition operators.

## 9. Verdicts and recommendation

| item | verdict |
|---|---|
| Theorem 3 (and Thms 1–2, the §1b tables) | **VALID** — certificate trustworthy; reproduced exactly; independent evaluation and negative tests agree. Cosmetic fixes T-a, T-b, T-c. |
| Lemma 1, Lemma 2 | **VALID** |
| Corollaries 1–2 | **VALID** |
| Proposition 11 | **VALID** (proof); the record's "iff" must name the class and the form $(K,R_{\pi/2}K)$ (§4) |
| §2: Props 7, 9 | **VALID** (wording: origin of the fold; attribution of the area identity) |
| §2: Prop 8 | **VALID WITH FIXES**: hypothesis $u^{-1}(0)=w^{-1}(0)$; normalisations; notation |
| §2: Prop 10 | **VALID** as a conditional result; state the Sobolev indices |
| §3 | **VALID WITH FIXES**: a theorem about the fixed-space Lipschitz-$Z_2$ scheme for the ℓ-form only; "whatever $A$ is" → injective $A$ with $\lVert I-A\,DF\rVert<1$; analytic spaces belong to (b); the "$\ge1$" of (c) is heuristic (row argument gives $2^{-1/2}$ in $\ell^2$); §0 item 4 overstates |
| L\*$_1$ / L\*$_2$ description | **VALID WITH FIXES**: L-a to L-d |
| Reporting | §0 item 3 overstates (H$_{\rm lin}$); "very strong" evidence → "substantial"; δ = 0.08 headline is the least informative |

**Overall.** No fatal error. Theorem 3 is a correct computer-assisted theorem and its certificate is trustworthy: every hypothesis
of the two lemmas is checked on boxes covering the needed strip, the sup over all θ follows rigorously from the nodes, the body is the
exact decimal one, and nothing depends on an unchecked floating-point step. The structural results are correct, with minor fixes. The
impossibility result of §3 is correct only as a statement about the specific scheme. L\* remains unproved; N116 remains STILL OPEN.

**Recommendation for the record.** Record Thms 1–3, the §1b tables and Cors 1–2 as [computer-assisted proof, rigorous], hostile
phase-2 audit VALID (reproduced bit for bit). Record Prop 11 as proved (routine) and qualify the `AUDIT.md` "iff" as in §4; Props 7–9 as
proved, Prop 10 as conditional on (H$_{\rm lin}$), §3 as "proved for the fixed-space Lipschitz-$Z_2$ scheme on the ℓ-form", and
(H$_{\rm lin}$), L\*$_1$, L\*$_2$, L\* as [to prove]. The target stays PARTIAL. The headline should quote the δ = 0.2–0.35 results and
Cor 2, not only $2.4\cdot10^{-90}$.
