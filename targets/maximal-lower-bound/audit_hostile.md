# Hostile audit — target `maximal-lower-bound`, claims M1 and M2 of `constructor_A.md`

Role: hostile auditor (first audit of these claims), 2026-12-06.

**Version audited:** `constructor_A.md` at commit `8fb68fd` (658 lines, sha256 prefix `816cf2c34de233e9`). The code in `code_A/` was read but not reused.

**Read:** `ROLES.md`, `NOTE.md`, the source TeX `data/src/P107/main.tex` (Paata Ivanisvili, B. Jaye, F. Nazarov, arXiv:1602.05895: definitions, Theorem 2, Corollary 1, the $\lambda$-density lemma, Remark 1, the question), and `constructor_A.md` with `code_A/`.

**Not read:** `constructor_B.md`, `code_B/`, `literature.md`. Novelty is not assessed here; that belongs to the literature role.

## Verdicts

| Claim | Statement | Verdict |
|---|---|---|
| **M1** | $c_1(p)=\inf_{0\le f\ne0}\lVert Mf\rVert_p^p/\lVert f\rVert_p^p=\frac p{p-1}$ on $\mathbb R$ for every $1<p<\infty$ (Thm I.8) | **VALID** |
| **M2** | $c_2(p)=\frac p{p-1}$ for the strong maximal function on $\mathbb R^2$, for every $1<p<\infty$ (Thm II.8) | **VALID** |
| Cor. II.9 | $c_{n_1+n_2}\le c_{n_1}c_{n_2}$, hence $c_n(p)\le(\frac p{p-1})^{\lceil n/2\rceil}$ | VALID (given M1 and M2) |

**No fatal error found.** I tried to break every step named in the task. These are: control of $M_S$ by $T$ for rectangles of arbitrary aspect ratio, the localization lemma, the density lemmas, the off-hull region, the order of limits, integrability, and the use of indicator test functions. Each step survives a line-by-line check and independent numerics. The numerics include an exhaustive 2D brute force over all pixel rectangles and a continuous brute force using independent polygon clipping.

The remarks in §4 are non-blocking: none changes a statement used for M1 or M2. One remark concerns the tag of the separate ledger item A12 ($n\ge3$).

---

## 1. M1, line by line

| Step | What was checked | Status |
|---|---|---|
| Lemma I.1, $M=\max(M_L,M_R)$ | Convex-combination identity for $a<x<b$; endpoint cases; closed vs. open intervals give the same values. | correct |
| Lemma I.2, rising sun | Openness; $G(+\infty)=-\infty$ and $G(-\infty)=+\infty$ under (H); step 1 (max on $[x,\infty)$ attained at $x^*\ge b$, hence $b<\infty$ and $G<G(b)$ on $(a,b)$); step 2 ($a>-\infty$); step 3 ($G(a)=G(b)$). Countable union gives $\int_Ug=s\lvert U\rvert$. | correct |
| Cor. I.3 | $E\subset U$ up to a null set (density points), so $\lvert E\rvert=s\lvert U\rvert$. Equality for $0<s<1$ needs $0<\lvert E\rvert<\infty$, which holds. | correct |
| Lemma I.4 (Lerner) | Layer cake plus Tonelli; measurability from openness of level sets; $M_Rf\ge f$ a.e. Infinite values are harmless. | correct |
| Lemma I.5 | $F_{i+1}$ construction, symmetry $F_i=L_i-F_i$, $d_i=(1+\frac1{2m})^{-i}$, $\lvert H_i\rvert=2^{K-i}L_i=\lvert E\rvert/d_i$. Gaps of order $j$ have length $L_j/m$ with order-$j$ neighbours. $\mathrm{conv}\,C\setminus C$ is the union of lower-order gaps; hull endpoints $0,L_j$ lie in $F_j$. | correct |
| Lemma I.6 | (i): strict inequality because $h<(1+\frac1m)L_j$ for $x>\alpha$. (ii): $E$ is closed, so $H_i\setminus\partial E=\mathrm{int}E\ \cup$ open gaps of order $\le i-1$; $d$ is decreasing, so $\rho d_j\ge\rho d_{i-1}=t_i>s$. | correct |
| Prop. I.7 | Inclusion–exclusion with finite measures. On $[t_{i+1},t_i)$: $\lvert E\rvert/d_i\ge\rho\lvert E\rvert/s$ because $s\ge\rho d_i$. The intervals $[t_{i+1},t_i)$ partition $[\rho d_K,1)$. | correct |
| Thm I.8 | $2\theta^{p-1}+(2-\rho)(1-\theta^{p-1})=(2-\rho)+\rho\theta^{p-1}$; $\rho\theta^{p-1}\le d_K^{p-1}$; $\log(1+x)\ge\frac x{1+x}$ gives $d_K\le e^{-K/(2m+1)}$. Levels $s\ge1$ contribute nothing since $M1_E\le1$. | correct |
| Limit / quantifiers | $c_1(p)\le\lVert M1_E\rVert_p^p/\lvert E\rvert$ for every admissible $E$, since $1_E\in L^p$, $1_E\ge0$, $1_E\ne0$. Then $m\to\infty$ and $K/m\to\infty$. There is no interchange of limits. The lower bound (Lerner) holds for all $f\ge0$. | correct |
| Prop. I.9, Remark I.10 | $\int_{(-\infty,\beta]}(M_R1_E)^p=\lVert M_R1_E\rVert_p^p$ because $M_R1_E=0$ on $(\beta,\infty)$; the left tail gives $\lvert E\rvert d^{p-1}/(p-1)$. So $(p-1)K/m\to\infty$ is necessary. That $m\to\infty$ is also necessary is correctly tagged [numerical]. | correct |

---

## 2. M2, line by line, with the questions raised in the task

### 2.1 Is $M_S$ of a diagonal-strip set really controlled by $T$? (Lemma II.1)
Yes. For $G(x,y)=g(y-x)$ the identity $M_SG(x_0,y_0)=Tg(y_0-x_0)$ is exact.

- Each rectangle $\lambda\times\mu$ gives the density of $\sigma+\lambda U+\mu V$ with $\sigma=y_1-x_2$.
- Containment of the point is equivalent to $u_0\in[\sigma,\sigma+\lambda+\mu]$. Both directions were checked, including the converse construction with $c\in[u_0-\sigma-\mu,u_0-\sigma]\cap[0,\lambda]$.
- **Long, thin rectangles in either axis direction.** A $\lambda\times\mu$ rectangle with $\lambda\gg\mu$ is the trapezoid with ramps $\mu$ and plateau height $1/\lambda$, i.e. essentially a 1D window of length $\lambda$. Since $\mathcal A$ is symmetric in $(\lambda,\mu)$, both orientations give the same family, and $T$ takes the supremum over all $\lambda,\mu>0$. No rectangle is missing and no trapezoid is spurious.
- For the truncated set, $F_n\le G$ pointwise, so $M_SF_n\le Tg(u)$ everywhere. No equality is needed.
- Remark II.10(b) (direction $g(y-\lambda x)$) was also checked: it gives the kernel of $\sigma+\lambda XU+YV$.

Numerical checks: the exhaustive 2D brute force (§3.1) reproduces the discrete trapezoid operator exactly. The continuous brute force (§3.2) samples rectangles of aspect ratio up to $10^8$ and reproduces $T(u)$ to six digits.

### 2.2 Lemma II.2 ($T=\max(M,K_L,K_R)$)
Checked, with $\lambda\ge\mu$ WLOG by symmetry:
- **Plateau:** every window $[c,c+\lambda]$ contains $u$.
- **Left ramp:** windows with $c\le u$ contain $u$ because $c+\lambda\ge\sigma+\mu>u$; the remaining windows average to $\mathcal A(g;u,\lambda,\mu')\le K_Lg(u)$.
- **Right ramp:** symmetric, giving a kernel that ends at $u$.

Numerically, the direct 3-parameter supremum (computed without using this lemma) equals $\max(M,K_L,K_R)$ to relative $10^{-16}$ after refinement (§3.3).

### 2.3 Localization (Lemma II.3)
Checked:
- Normalization $g\le1_{[0,w]}$ by homogeneity. Jacobian of $(x,y)\mapsto(u,t)$ is 1, so $\|F_n\|_p^p=n\|g\|_p^p$.
- **Slab:** contributes at most $(n+2R)\|Tg\|_p^p$, which is finite since $Tg\le\frac32Mg$.
- **Reflection:** $\iota(x,y)=(n-y,n-x)$ maps axis-parallel rectangles to axis-parallel rectangles, preserves $u$, sends $t\mapsto n-t$, and fixes $F_n$.
- **Envelope $\Gamma$:**
  - The section argument is right: for every $x$-section, $Y\ge\ell(x)+\beta$, hence $\ell/Y\le w/(w+\beta)$, then average over $x$.
  - The third bound uses $\lvert Q\cap D_n\rvert\le w(n+\frac w2)$, with $X\ge\alpha$ and $Y\ge\beta$.
- **Covering:** $\Omega_-\subset\mathrm I\cup\mathrm{II}\cup\mathrm{III}$ uses $R>w/4$; checked.
- **Integrals:**
  - Regions I and II are $O(n^{2-p})$, $O(\log n)$ or $O(1)$ for $p<2$, $p=2$, $p>2$.
  - Region III splits at $\beta=n+w$; the far piece is exactly $\frac{w^p(n+w)^{2-p}}{2(p-1)^2}$.
  - All are $o(n)$ for every fixed $p>1$.
- **Why this is not a hidden gap.** For a band parallel to an axis, the end effects are $\Theta(n)$: thin rectangles aligned with the band see its end with decay only on scale $n$, which is why products give $(p/(p-1))^2$. For a diagonal band, any axis-parallel rectangle reaching from beyond an end into the band must be fat, so the decay happens on the width scale $w$. This is what $\Gamma$ encodes.
- The numerics (§3.1) confirm the pointwise envelope at every off-slab pixel, sublinear growth of the off-slab sum, and $O(1/n)$ convergence of the 2D ratio to $\|T^{\rm disc}g\|_p^p/\|g\|_p^p$.

### 2.4 Lemma II.4 ($Mg\le Tg\le\frac32Mg$)
Formula $(*)$ checked: $\mathcal A=\frac1{ab}[\int_b^{a+b}F-\int_0^aF]\le s(1+\frac a{2b})\le\frac32s$ for $a\le b$. The sharpness example $g_\varepsilon$ was checked by hand: $F(v)\le v$, with value $\frac32-\frac\varepsilon2$.

### 2.5 Density lemmas II.5 and II.6, and their sharpness
- **$\psi$:** continuous because $\rho d_i(L_{i+1}-L_i)=2^i$; slopes $1>\rho d_0>\rho d_1>\dots$, so $\psi$ is concave.
- **Lemma II.5 induction:** two-sided case $\psi(u)+\psi(v)\le2\psi(\frac{u+v}2)\le\psi(u+v+\gamma)$. Here $h(y)=\psi(2y+\gamma)-2\psi(y)$ is nonincreasing and $h(L_{K-1})=0$.
- **Lemma II.6(a):** all three ranges of $w$ checked, including $\rho'\psi((1+\frac1m)L_{K-1})=2^{K-1}$.
- **Lemma II.6(b):** correct, with one cosmetic wording gap (§4, remark 1).
- **Exhaustive numerics** over all intervals $[a_i,b_j]$ of $E_{m,K}$, with $m\in\{0.25,0.5,1,2,3,4,9,16,64\}$ and $K=7$–$9$:
  - $\max_I\lvert E\cap I\rvert/\psi(\lvert I\rvert)=1.000000000000$, attained, so Lemma II.5 is sharp.
  - $\min_w\varphi_K(w)/\psi(w)=(m+1)/(m+2)$ exactly, so Lemma II.6(a) is sharp.
  - $2\cdot10^6$ random intervals never exceed $1+1.1\cdot10^{-8}$ (rounding).

### 2.6 Lemma II.7 ($T1_E\le(1+\eta_m)M1_E$ on the hull)
- Facts (U), (Z), (L) and (L$_j$) are correct. For (L) the interval used is $[x,\beta+\ell]$ and $|E\cap[x,\beta+\ell]|\ge\varphi_j(\ell)$.
- **The case split is exhaustive.** If $b\le mr$, then $a\le b\le mr<r+L_j$, so Case 3 needs $b>mr$.
- **Case 1:** $\mathcal A\le q(r/2)$ and $M\ge\rho'\rho\,q(mr)$, with exponent $2+\log_2(2m)$.
- **Case 2:** window bound $D(w)\le q(b)[1+\frac rb+(1-\rho')\frac wb]$. It uses $F(w+b)\le q(b)(w+b)$, and $F(w)\ge\rho'q(b)(w-r)$ since $w-r\le a-r\le L_j$ and $w-r<b$.
- **Case 3:** $\mathcal A\le d_j$ and $M\ge\rho'\rho d_j$.
- Reflection reduces $K_R$ to $K_L$.
- **Numerics (§3.3).** The supremum of $T/M$ on the hull saturates in the gap order $j$, at $\approx1+0.37\,\ln m/m$, far below $1+\eta_m$. So the $O(\log m/m)$ rate looks genuine, and the proven constant is generous but correct.

### 2.7 Off the hull: does $T\le\frac32M$ suffice?
**Yes.** The factor $(3/2)^p$ multiplies a quantity that vanishes in the limit.

- **Derivation.** $\lvert\{M1_E>s\}\setminus H\rvert\le\frac{2\lvert E\rvert}s-\lvert A_s\rvert-\lvert H_i\rvert\le\frac{2(1-\rho)\lvert E\rvert}s$ on $[t_{i+1},t_i)$.
  - This uses two different facts: the inclusion–exclusion identity with $\lvert A_s\rvert\ge\lvert H_i\rvert$, and $H_i\setminus\partial E\subset\{M1_E>s\}\cap H$. There is no double counting.
  - The far field below $\rho d_K$ costs $2\lvert E\rvert/s$.
- **Resulting bound:** $\int_{\mathbb R\setminus H}(M1_E)^p\le\frac{2p}{p-1}\lvert E\rvert(\frac1{m+1}+d_K^{p-1})$. With $K=m^2$ this is $o(\lvert E\rvert)$.
- **Numerics (§3.4):**
  - The per-level bound is attained at $s=\rho d_K$ but never violated.
  - The actual off-hull mass is $\approx2d_K^{p-1}/(p-1)\cdot\lvert E\rvert$, close to its lower bound. For example, at $p=2$, $m=2$, $K=20$ it is $0.0256\lvert E\rvert$.
  - The maximum of $T/M$ off the hull is $\approx1.2065<\frac32$, approaching the single-strip value $\frac{1+\sqrt2}2$.

### 2.8 Assembly, order of limits, integrability, test functions
- **Order of limits.** Lemma II.3 sends $n\to\infty$ for each fixed $(m,K)$ and gives $c_2(p)\le\|T1_E\|_p^p/\lvert E\rvert$. Then $m\to\infty$ with $K=m^2$ (integer $m$). Every inequality is for a fixed set, so no limits are interchanged.
- **Integrability.** $F_n\in L^p$; $M_SF_n$ is lower semicontinuous and in $L^p$ (explicit bounds in Lemma II.3); $T1_E\le\frac32M1_E\in L^p$. The set $\partial E$ excluded in Lemma II.7 is finite.
- **Test functions.** $c_2$ is an infimum over all $0\le f\in L^p$, so any admissible test function bounds it from above; $F_n=1_{E}(y-x)1[0\le x+y\le2n]$ qualifies. The lower bound $c_2\ge\frac p{p-1}$ is IJN Corollary 1; the direct Fubini argument in §II.0 was also checked.
- **Theorem II.8 constants.** The displayed bound equals $(1+\eta_m)^p\cdot$[Thm I.8 bound] plus $(3/2)^p\cdot$[the off-hull bound above]. It tends to $\frac p{p-1}$.

### 2.9 Corollary II.9
$M_S(f_1\otimes f_2)=M_Sf_1\otimes M_Sf_2$ for nonnegative $f_i$, because rectangles in $\mathbb R^{n_1+n_2}$ are products and suprema of products of nonnegative factors over independent families factor. The discrete version was verified to $9\cdot10^{-16}$ (§3.1). Hence $c_{n_1+n_2}\le c_{n_1}c_{n_2}$, and $c_n\le(\frac p{p-1})^{\lceil n/2\rceil}$ follows from M1 and M2.

---

## 3. Independent numerics [numerical; evidence only]

The code was written from scratch for this audit (Python with numpy, scipy and numba) in a scratch directory outside the repository, `/tmp/audit_hostile/`. The core kernels are listed in the Appendix. Nothing below is needed for the proofs. The asymptotic regime ($d_K\to0$ with $m\to\infty$, i.e. $2^{m^2}$ intervals) is out of numerical reach. The numerics test each lemma and each pointwise bound separately, and the 2D reduction directly.

### 3.1 Direct 2D brute force on pixel grids
The discrete strong maximal function was computed over **all** integer rectangles containing each pixel, of every aspect ratio from $1\times N$ to $N\times1$. The algorithm is exact and $O(N^4)$: for each row pair, take the 1D uncentred maximal function of the column sums over all intervals, then a suffix-max painting.

- **Sanity check.** For a random product $f_1\otimes f_2$: $\max\lvert M_S(f_1\otimes f_2)-Mf_1\otimes Mf_2\rvert=8.9\cdot10^{-16}$.
- **Pointwise reduction.** Set: $E_{2,2}$ at 4 px/unit (width 25 px, $\lvert E\rvert=16$ px); strip lengths $n=24,48,96,160$. The discrete operator $T^{\rm disc}$ (exact discrete analogue of Lemma II.1) was computed independently.
  - $\max(M_SF_n-T^{\rm disc}(u))=0$ at every pixel of every grid.
  - $M_SF_n=T^{\rm disc}(u)$ exactly in the middle of the band (max difference $0$ at $n=160$).
- **Localization with a growing grid.** Set: $E_{1,2}$ (width 9 px, $\lvert E\rvert=4$); grid $\approx[-n-20,\,n+29]^2$, so the off-slab regions I, II and III lie inside the grid. 1D limits $\|T^{\rm disc}g\|_p^p/\|g\|_p^p$: $4.4612$ ($p=1.5$), $2.4541$ ($p=2$), $1.5032$ ($p=3$).

| $n$ | grid $N$ | ratio $p=2$ | off-slab sum $p=2$ | $\Gamma_d$-sum $p=2$ | ratio $p=3$ | off-slab $p=3$ | off-slab $p=1.5$ | $\max_{\rm off}(M_SF-\Gamma_d)$ |
|---|---|---|---|---|---|---|---|---|
| 32 | 113 | 2.7561 | 16.43 | 262.3 | 1.5606 | 1.26 | 62.5 | −0.085 |
| 64 | 177 | 2.6195 | 24.39 | 371.0 | 1.5336 | 1.58 | 104.3 | −0.055 |
| 128 | 305 | 2.5435 | 34.88 | 519.1 | 1.5189 | 1.83 | 175.0 | −0.032 |
| 256 | 561 | 2.5022 | 47.21 | 698.4 | 1.5112 | 1.99 | 286.3 | −0.018 |

How to read this table:
- **Rate.** The ratio minus its limit halves with each doubling of $n$ (0.302, 0.165, 0.090, 0.048 at $p=2$; 0.057, …, 0.008 at $p=3$), i.e. $O(1/n)$, as Lemma II.3 predicts.
- **Off-slab growth.**
  - At $p=1.5$ the sum grows by $\times1.67$, $\times1.68$, $\times1.64$ per doubling. Linear growth would be $\times2$. The envelope sum grows identically; this is the pre-asymptotic form of $n^{2-p}$.
  - At $p=2$ the increments are logarithmic in type.
  - At $p=3$ the sum is bounded.
- **Envelope.** The discrete envelope $\Gamma_d=\min\{1,\frac W{W+\max(\alpha,\beta)},\frac{W\cdot\#\text{cols}}{(\alpha+1)(\beta+1)}\}$ holds at every off-slab pixel.
- **$p=1.5$ ratio.** It dips below the full-line limit because the finite grid cuts off the slow $\lvert u\rvert^{-p}$ tail of $T$ inside the slab (worth $\approx0.48$ at $N=561$). This is a grid artefact, not a contradiction.
- **Pre-asymptotic warning.** With the wider set $E_{2,2}$ (width 25 px) and $n\le96$, the off-slab sums grow fast (18.8, 57.5, 156.9 at $p=2$). This is because $n\lesssim4w$, where $\Gamma\approx1$ on the corner regions; it is consistent with $\Gamma$. Only runs with $n\gg w$ test the $o(n)$ claim, and those confirm it.

### 3.2 Continuous brute force at single points
Set: $E_{2,3}$ strips, truncated to $n=400$.
- Rectangle areas are computed by Sutherland–Hodgman clipping against the four half-planes of each strip piece, which is independent of the trapezoid formula.
- Search: $4\cdot10^5$ random rectangles containing $P$, with log-uniform sides in $[10^{-4},10^4]$ (aspect ratios up to $10^8$), then coordinate refinement.

Results:
- **On the slab** ($t=n/2$), at $u=1.15,\ 3.125,\ 6.5625$ (gaps of orders 0, 1, 2), at $u=-0.7$, and at $u=L_K+2,\ L_K+15$: the 2D supremum equals $T(u)$ to six digits (e.g. $0.966543$, $0.742268$, $0.892704$, $0.710059$, $0.529421$, $0.305929$), and exceeds $M(u)$.
- **Off the slab:** at six points in regions I, II and III, the supremum is below $\Gamma(\alpha,\beta)$ (e.g. $0.0168\le0.0567$ at $(200,-260)$).

### 3.3 One-dimensional operator $T$ on $E_{m,K}$
- **Trapezoid formula.** It agrees with direct $1500^2$-node quadrature of rectangle averages of $1_E(y-x)$ (aspect ratios up to $\sim10^3$) to $4.3\cdot10^{-5}$.
- **Single strip.** The direct 3-parameter supremum reproduces $T1_{[0,1]}(-r)=\frac{2r+1}{2r^2+2r+1}$ (ledger A15, "=") at $r=0.1,\dots,5$. The maximum of $T/M$ is $1.20711$ at $r=1/\sqrt2$.
- **Lemma II.2.** Direct 3-parameter supremum minus $\max(M,K_L,K_R)$: relative $\le6\cdot10^{-16}$ after refinement at the five worst points out of 360 ($E_{1,5}$). Coarse runs give $\le1.5\cdot10^{-7}$ ($E_{2,4}$, $E_{4,5}$).
- **Lemma II.7 and Lemma II.4.** $T/M$ sampled at 26 log-spaced positions in 4 random gaps of every order, plus 200-point adversarial scans of the worst gap and 120 off-hull points from $10^{-4}$ to $10^3L_K$.

| $m$ ($K$) | 1 (6) | 2 (11) | 4 (6) | 8 (5) | 16 (10) | 64 (10) | 256 (9) | 1024 (3)* |
|---|---|---|---|---|---|---|---|---|
| $\sup T/M$ on hull | 1.2071 | 1.1980 | 1.1536 | 1.0983 | 1.0674 | 1.0242 | 1.0079 | 1.0015 |
| proven $1+\eta_m$ | 10.13 | 4.88 | 2.70 | 1.80 | 1.395 | 1.106 | 1.030 | 1.008 |
| $\max T/M$ off hull (bound 1.5) | 1.2071 | 1.1964 | 1.1848 | 1.1943 | 1.2001 | 1.2033 | 1.2065 | 1.2057 |

Notes on this table:
- **Saturation.** For $m=16,64,256$ the per-order maxima rise up to order $j\approx3$–$6$ and then decrease slowly. So the supremum is reached and $(\sup T/M-1)\,m/\ln m\approx0.39,\ 0.37,\ 0.37$. *For $m=1024$, $K=3$ is too small to reach saturation, so that value is a lower estimate.
- **Constructor's values.** $\|T1_E\|_p^p/\lvert E\rvert$ for $E_{2,4}$ by the direct supremum is $4.988$, $3.007$, $2.077$ at $p=1.5,2,3$, against the constructor's $4.991$, $3.008$, $2.079$ (Table II.1).

### 3.4 M1: exact level sets
The level sets of $M1_E$ were computed exactly on every gap (suffix minima and prefix maxima of the rising-sun thresholds). This was cross-checked against direct $x$-quadrature: $1.807916$ vs $1.807918$ on the hull for $(m,K,p)=(1,7,3)$.

- **Ratio bounds.** For all 24 combinations $p\in\{1.5,2,3\}$, $(m,K)\in\{(2,10),(2,16),(2,20),(4,16),(4,20),(8,18),(8,22),(16,20)\}$, $\|M1_E\|_p^p/\lvert E\rvert$ lies in [Prop. I.9 lower bound, Thm I.8 middle expression]. Example: $p=2$, $m=4$, $K=20$ gives $2.2759\in[2.0948,2.5214]$.
- **Per-level inequalities.**
  - Prop. I.7, $\lvert\{M1_E>s\}\rvert\le2\lvert E\rvert/s-\lvert E\rvert/d_i$: maximum ratio exactly $1.000000$ (attained), never exceeded.
  - The off-hull level bound of Thm II.8: maximum ratio $1.000000$ (attained at $s=\rho d_K$), never exceeded.
  - Far field: $\le0.9997$.
- **Off-hull mass.** It always lies between $2d_K^{p-1}/(p-1)$ and the Thm II.8 bound. Example: $p=2$, $(2,20)$ gives $0.02562\in[0.02306,1.379]$.
- **Constructor's Table I.2.** Reproduced: $(4,10),p=2$: $2.4464$ vs $2.446$; $(9,12),p=3$: $1.6897$ vs $1.690$.

---

## 4. Non-blocking remarks

1. **Lemma II.6(b), proof, wording.** The step "$(2+\frac1m)^{i_2-i_1-1}<\ell_2/\ell_1$ gives $i_2-i_1-1<\log_2(\ell_2/\ell_1)$" uses $2^e\le(2+\frac1m)^e$, which holds only for $e\ge0$. For $e<0$ the conclusion is trivial, since $e<0\le\log_2(\ell_2/\ell_1)$. Add this sentence. The lemma is correct; random tests give a worst ratio of 0.993 of the bound.
2. **Ledger A12 ($n\ge3$).** The tag says "conditional on (L$_n$)". However, the $n$-dimensional analogue of Lemma II.7 (window starts spread over length $\le(n-1)b$ with a non-uniform mixing density; Case 3 with $b>L_j/(n-1)$) is only sketched in §II.7. The tag should read: *conditional on (L$_n$) and on a written proof of the $n$-dimensional hull estimate for $T_n$*. This does not affect M1, M2 or Cor. II.9.
3. **Theorem II.8.** $K=m^2$ requires $m\in\mathbb N$; this is implicit.
4. **Quantitative remark.** The proven $1+\eta_m=(1+\frac2m)(1+\frac1{2m})^{3+\log_2m}$ overshoots the observed $\sup_HT/M$ by a factor of about 10 in $\eta$, but the $\log m/m$ order appears genuine (§3.3). As the constructor states, the $p$-dependence of the rate is poor ($m\gg p\log m$ and $m\gg(3/2)^p$). Neither point matters for the limit.
5. **Cosmetic.** In Lemma II.3, the reduction "by symmetry, $\alpha\ge\beta$" relies on $\Gamma$ being symmetric in $(\alpha,\beta)$, which it is.

---

## Appendix: core code (scratch copy in `/tmp/audit_hostile/`, not committed)

<details><summary>Exact discrete strong maximal function (all rectangles), O(N^4), numba</summary>

```python
@njit(cache=True, parallel=True)
def strong_max(f, nchunk):
    Nx, Ny = f.shape
    Mall = np.zeros((nchunk, Nx, Ny))
    for c in prange(nchunk):
        Vs = np.zeros((Ny + 1, Nx)); col = np.zeros(Nx); P = np.zeros(Nx + 1)
        smax = np.zeros(Nx + 1); V = np.zeros(Nx)
        for j1 in range(c, Ny, nchunk):
            col[:] = 0.0
            for j2 in range(j1, Ny):
                for i in range(Nx):
                    col[i] += f[i, j2]
                h = j2 - j1 + 1
                for i in range(Nx):
                    P[i + 1] = P[i] + col[i]
                V[:] = 0.0
                for i1 in range(Nx):                      # all x-intervals [i1,i2]
                    smax[Nx] = -1.0
                    for i2 in range(Nx - 1, i1 - 1, -1):
                        v = (P[i2 + 1] - P[i1]) / ((i2 - i1 + 1) * h)
                        smax[i2] = max(v, smax[i2 + 1])   # best interval [i1, i2'>=i]
                    for i in range(i1, Nx):
                        V[i] = max(V[i], smax[i])
                Vs[j2, :] = V
            Vs[Ny, :] = 0.0
            for j2 in range(Ny - 1, j1 - 1, -1):          # rows j1..j2' with j2' >= j
                Vs[j2, :] = np.maximum(Vs[j2, :], Vs[j2 + 1, :])
            for j in range(j1, Ny):
                Mall[c, :, j] = np.maximum(Mall[c, :, j], Vs[j, :])
    return Mall.max(axis=0)
```
</details>

<details><summary>Discrete trapezoid operator (exact analogue of Lemma II.1)</summary>

For $f[i,j]=g[j-i]$, the average over $[i_1,i_2]\times[j_1,j_2]$ is $\frac1{\lambda\mu}\sum_{a<\lambda,b<\mu}g[\sigma+a+b]$, with $\sigma=j_1-i_2$ and containment $\iff u\in[\sigma,\sigma+\lambda+\mu-2]$. The double sum is a second difference of the twice-summed $g$. The supremum over $\sigma$ in a window of width $\lambda+\mu-1$ is a sliding maximum (block prefix/suffix maxima). All $1\le\mu\le\lambda\le L_{\max}$ are enumerated.
</details>

<details><summary>1D trapezoid averages and T (no use of Lemma II.2)</summary>

```python
# Psi_x'' = 1_E(x + .), Psi_x(0) = Psi_x'(0) = 0, built from prefix sums of component lengths and
# first moments on each side of x (local coordinates, no cancellation from far mass).
def trap(arr, sig, lam, mu):   # = int 1_E(x + sig + lam U + mu V)
    return (psi(arr, sig+lam+mu) - psi(arr, sig+lam) - psi(arr, sig+mu) + psi(arr, sig)) / (lam*mu)
# T(x) = sup over lam, mu > 0 (log-grid 70x70) and theta in [0,1] (33 values), sigma = -theta(lam+mu),
# followed by 14 rounds of 7x7x7 zoom refinement from the 6 best grid points.
# K_L: theta = 0;  K_R: theta = 1;  M: exact via component endpoints (brute force over [a_i, b_j]
# cross-checked).
```
</details>

Scripts (scratch): `h1d.py` (1D tools), `strong2d.py` (2D brute force, discrete $T$), `test1d_basic.py`, `test_dec_e15.py`, `test_lemmas.py`, `test_hull.py`, `test2d.py`, `test2d_local.py`, `test2d_local2.py`, `cont_points.py`, `m1_check.py`, `level_check.py`, `table_check.py`. Run times range from seconds to about 13 minutes each.
