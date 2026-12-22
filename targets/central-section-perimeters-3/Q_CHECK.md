Curated by Paata Ivanisvili

# N114: independent interval verification of (Q0), (Q1), (Q2) of Theorem 9 (NOTE_A4.md)

22 December 2026, first version 11:28 PT, this version 11:42 PT. The program `code_Q2/qcheck.cpp` was written from the text of Sections 4 and 5 of `NOTE_A4.md` only; no part of the author's programs was used (from `code_A4/` I took the numbers of the certificates and of the tables, and the order of the coefficients). It uses no library for interval arithmetic or elementary functions.

**Not checked here:** Proposition 3 and Theorem 9 themselves, and the lower planar bound. So this file does not prove N114.

## 1. Result

Notation: NOTE_A4, Sections 4, 5; $\beta(\nu)$ as in (6.1); $M_*=\sqrt{\pi^2/4-1}$; $\Omega(\mu_*)$ is the set of all $(\rho,X)$ with $\mu_*\le\rho\le M_*$, $0<X\le\rho^2/\mu_*^2-1$ and, if $\rho\ge1$, also $X\le\rho^2/\beta(\rho)^2$ (ERRATA_A4, item 2; I have checked the proof of this bound and of (6.1)).
$U$ is the exact planar upper bound: $U(\rho_0,x)=\min_{0.3\le\lambda\le4}\tilde u(\lambda;\rho_0,x)$, where $\tilde u$ is the bound of Theorem U in `PLANAR_UPPER.md` (case (a) or (b); $+\infty$ if neither applies). $\tilde u$ is continuous (the two cases agree if $\Sigma=2A$), so $U$ is continuous, and $a(S)\le U$ is proved.

    10|> **Theorem Q (computer-assisted, interval arithmetic).** For each line of the table and for all $(\rho,X)\in\Omega(\mu_*)$, $\beta\in\mathbb R$, the left sides of (Q0), (Q1), (Q2), with the given certificate, this $U$ and this $L$, are at least the given numbers.

| certificate (`code_Q2/`) | $\mu_*$ | $L(\rho_0)$ | (Q0) | (Q1) | (Q2) |
|---|---|---|---|---|---|
| `certificate_Q_author.txt` (= `code_A4/certificate_Q.txt`, 31 numbers) | 0.62 | `lower_table_62.txt` $-\,0.02$ (= $L$ of PLANAR_INTERFACE.md, version 2) | 0.0021 | 0.0020 | 0.0073 |
| `certificate_56a.txt` (41 numbers, own linear program) | **0.56** | `lower_target_56.txt` $-\,0.04$ | 0.0020 | 0.0020 | 0.0071 |
| `certificate_56b.txt` (66 numbers, own linear program) | **0.56** | `lower_target_56.txt` $-\,0.06$ | 0.0020 | 0.0020 | 0.0058 |
| `certificate_56c.txt` (66 numbers) | **0.56** | `lower_target_56.txt` $-\,0.08$ | 0.0020 | 0.0020 | 0.0028 |
| `certificate_56d.txt` (66 numbers) | **0.56** | `lower_target_56.txt` $-\,0.10$ | 0.0002 | 0.0002 | 0.0002 |

The tables are interpolated linearly in $\rho_0$ (constant outside their nodes). The numbers 0.0020 and 0.0002 are not the true minima: they are the levels at which a cell is accepted. $N$ decreases if $U$ increases, and here $U\le U_{\rm table}+0.01$ (`PLANAR_UPPER.md`, Proposition I). So my check of the first line does not contain the author's check with $U_{\rm table}+0.01$; but for Theorem 9 one function $U$ with (P) is enough.
The old `certificate.txt` with the old `lower_table.txt` $-\,0.04$ also passes ($\ge0.004$), but that table is not a lower bound (ERRATA, item 1), so this has no value.

    20|**Consequence.** In the last four lines $\mu_*=0.56$ is the proved a priori bound ([A2], (1.4)). So Lemma M is not needed. If Proposition 3 and Theorem 9 are correct (the hostile audit `audit_hostile_A4.md` finds them valid, with changes in the text of the approximation step), N114 follows from the single statement

> (P-lower) $a(S)>L_{56}(\rho_0)-e$ for all $\rho_0\in[0.56,M_*]$ and all $S\in\mathcal S(\rho_0)$ with $\mu_*=0.56$; $L_{56}$ = `lower_target_56.txt`; $e=0.08$ or $e=0.10$.

*Status of (P-lower).* The program `code_PL/lower.cpp` of `PLANAR_LOWER.md` has $\mu_*$ as a parameter. Compiled with `-DMUSTAR=0.56` it accepts my input `lower_cells_56.txt` ($L_{56}-0.08$) on all $219$ cells, with the smallest slack $0.021$, in about one minute (`run_lower_56.out`). So with $e=0.08$ and `certificate_56c.txt` there is room on both sides: $0.021$ in the lower bound and $0.002$ in (Q). I have neither checked the reduction in `PLANAR_LOWER.md` (written for $\mu_*=0.62$; its Section 1 uses $\mu_*$ only through the bounds $|t|\le t_m$ and $\beta'\le\mu_*$) nor this program; both need a second reader.

*Independent evidence (floating point):* a direct search over origin-symmetric convex polygons with at most 14 vertices, with all constraints of the class (`search_lower.cpp`, 39 values of $\rho_0$, some thousand local optimizations each) found $\min_S a(S)-L_{56}\ge-0.011$; the smallest value is at $\rho_0=1.14$, $a=-1.8418$. So the true room in (P-lower) with $e=0.08$ is about $0.07$. (At $\rho_0=0.56,0.57$ the search found no admissible polygon.) A search is no proof.
The curve for $\mu_*=0.56$, $\rho_0=1.13$ with $a=-1.8196$ in `audit_hostile_A4.md`, Section 6 (and `counterexample_L.txt`) is not convex: its point $E=(0.6875,0)$ lies inside the chord from $A_0=(0,1.13)$ to $-W=(1.0324,-0.5066)$, which meets the axis at $0.7128$; the turn of $+2.9^\circ$ is hidden by edges of length $10^{-4}$. The search gives $-1.7741$ at this $\rho_0$. This does not affect the gap G1 in that audit.

*From the inequalities to Theorem 9.* All margins are positive. So (Q) remains true if $U$ is replaced by $U+\varepsilon$ with a small $\varepsilon>0$ (then $a(S)<U+\varepsilon$ strictly), and in a neighbourhood of $\Omega(\mu_*)$, which is what the approximation argument for non-smooth $K$ uses.

## 2. Files and commands

    30|`g++ -O3 -march=native -frounding-math -ffp-contract=off -o qcheck qcheck.cpp`; `./qcheck certificate table e mu 0 1 0.002` proves the inequalities for $L$ = table $-\,e$ with the acceptance level $0.002$ ($0.0002$ for the last line); `run_all.sh` does this for the lines of Section 1 (outputs `run_*.out`, 3–20 seconds each).
Certificate: a line with the variable ($y=\log\rho$ or $w=\rho-1$) and the degrees, then $\mu$, $h$, $g_j$, $F$, $e$ as polynomials in this variable and in $X/(1+X)$. The numbers that count are the doubles nearest to the printed decimals.

## 3. Method

**3.1 Reformulation.** Since $\widehat z$ has mean zero and $L$ does not depend on $\varphi$, $N(z)=-\frac1\pi\int_0^\pi W\,(\widehat z)_-\,d\varphi=\frac1\pi\int_0^\pi\min(0,W\widehat z)\,d\varphi$, where $W=U-L$ and $t_-=\max(-t,0)$. It decreases if $W$ increases. For $W\ge0$ and $\varphi\in[0,\frac\pi2]$ the reflection $\varphi\mapsto\pi-\varphi$ changes only the sign of $\widehat{z_{12}}$; so $\beta\in[0,\frac\pi2]$ is enough.

**3.2 Interpolation.** Coordinates $y=\log\rho$, $v=\log(1+X)$. Let $f$ be a $C^2$ function on a box with sides $h_i$, and $\mathcal If$ the multilinear interpolation of its values at the corners. Then $f\ge\mathcal If-\sum_i\frac{h_i^2}8\sup(\partial_i^2f)^+$, and $\min(0,f)\ge\mathcal I(\min(0,f))-\sum_i\frac{h_i^2}8\sup(\partial_i^2f)^+$.
We use this on the boxes ($y$-cell) × ($v$-cell) × ($\varphi$-cell) for $l$ and for $W\widehat z$; in $\varphi$ the integral of the error is at most $\frac{h^3}{12}\sup(\partial_\varphi^2)^+$. So on every cell
    40|$$l+N(z)\ \ge\ \min_{\text{corners}}\Big(l-\tfrac1\pi\sum_k\text{trapezoidal weights}\cdot W\,(\widehat z)_-\Big)-(\text{remainder}),$$
with a remainder from interval bounds of the second derivatives. The integrals use 256 nodes on $[0,\frac\pi2]$. If the result is below the acceptance level, the cell is divided into four.

**3.3 The functions of $\psi$.** All $z_\bullet$ are sums of (function of $y$) × (basic function of $(v,\psi)$), for example $s^2/C$, $c^2W_0^j$, $\gamma_jc^2$ with $W_0=Xc^2/C^2$, $\xi^2/C^2=W_0$, $C^{-2}=1-W_0$. For the centre $v_c$ of a $v$-cell every basic function $b$ is expanded in $\delta=v-v_c$ up to $\delta^8$ at the points $\psi_k=\pi k/128$ (interval power series), and the Fourier coefficients of each order are computed by the trapezoidal rule; 48 frequencies are kept. Errors: let $|\delta|\le R$, $|\mathrm{Im}\,2\psi|\le\eta$, $\kappa=\frac{1+\cosh\eta}2$, and $E=e^{v_c+\delta}$. With $2\psi=\vartheta+i\eta'$ and $u=\cos\vartheta\cosh\eta'\in[-\cosh\eta,\cosh\eta]$,
$$\mathrm{Re}\,C^2=\tfrac12\big[(1-u)+(1+u)\,\mathrm{Re}\,E\big]+\tfrac12\,\mathrm{Im}\,E\,\sin\vartheta\sinh\eta'\ \ge\ m_2>0,$$
where $m_2$ is computed from the two ends $u=\pm\cosh\eta$ and from $e^{v_c}(1-R)(1-\frac{R^2}2)\le\mathrm{Re}\,E\le e^{v_c+R}$, $|\mathrm{Im}\,E|\le Re^{v_c+R}$. So $b$ is analytic there, $|C|\ge\sqrt{m_2}$, $\mathrm{Re}\,C>0$, $|1+C|\ge1$, $|c^2|,|s^2|\le\kappa$, $|sc|\le\frac12\cosh\eta$, $|W_0|\le1+\frac1{m_2}$, and $|b|\le M$ with an explicit $M$. The coefficient of $\delta^n\cos2m\psi$ is at most $2MR^{-n}e^{-m\eta}$.
With $(R,e^{-\eta})=(0.02,\frac12)$ this bounds aliasing and the omitted frequencies, with $(0.3,0.8)$ the omitted powers of $\delta$. The derivatives of $\widehat b$ in $v$ and $\varphi$ over a cell are enclosed by the values at the nodes plus sums of absolute values of the higher coefficients.

**3.4 The function $U$.** In each box one number $\lambda$ is used, for which $\Sigma>2A$ is proved at the largest admissible slope $x^2=X\cos^2\varphi$ of the box, hence for all smaller ones. $W$ is replaced by the multilinear interpolation of the upper bounds of $\lambda\pi-2\rho\ln\Sigma(\lambda,x)-L$ at the corners, plus the interpolation error. With $t=x^2$: $\partial_t\Sigma=\frac\lambda{\sqrt{1+t}}S(\theta)$, $\theta=\frac{\lambda^2t}{1+t}$, $S(\theta)=\sum\frac{\theta^n}{(2n+1)!}$, $\partial_t^2\Sigma\le\lambda^3S'(\theta)$, and $-\partial^2(\lambda\pi-2\rho\ln\Sigma)\le2\rho\,(\partial^2\Sigma)^+/\Sigma$ in $v$ and $\varphi$, $=2\rho\ln\Sigma$ in $y$.
$L$ is linear in $\rho_0$ between its nodes, the cells respect the nodes, and as a function of $y$ it is concave where it decreases; so its interpolation in $y$ lies below it.

    50|**3.5 (Q0).** The term $(1+\mu)(\rho-1)^2/X$ is included in the interpolation, with $\partial_y^2(\rho-1)^2=2\rho(2\rho-1)$ and $\partial_v^2\frac1X=\frac{(1+X)(2+X)}{X^3}$; alternatively (near $X=0$) it is replaced by its minimum over the cell. The better one of the two bounds is taken.

**3.6 (Q1).** For fixed $(\rho,X)$ and every measurable set $T$ the function $l_\beta+\frac1\pi\int_TW\widehat{z_\beta}$ is $a_T+b_T\cos2\beta+c_T\sin2\beta$. The left side of (Q1) is the minimum over $T$; so between two nodes $\beta_k$ with distance $h=\frac\pi{256}$ it is at least the smaller one of the two values minus $\frac{h^2}8\cdot4\sup_T\sqrt{b_T^2+c_T^2}$.

**3.7 Region and rounding.** All cells that meet $\Omega(\mu_*)$ are treated (also those that are only partly inside; then the inequality is proved on the whole cell). $\beta(\rho)$ on $[\rho_1,\rho_2]$ is bounded below by $b(\rho_2)\cos\alpha(\rho_1)$. The rounding mode is "upward" during the whole run; an interval $[p,q]$ is stored as $(-p,q)$; $\exp,\cos,\sin$ are Taylor polynomials with remainder, $\log$ is verified by $\exp$ and $1-\frac1r\le\log r\le r-1$, $\sqrt{\ }$ is the IEEE operation. In the inner loop over $\beta$ and $\varphi$ only upper bounds of positive quantities are added.

## 4. Tests (no part of the proof)

1. *The formulas.* An implementation of Section 4 in Python (`qf.py`) gives for the old certificate the minima that the author's program found: (Q1) $0.0039$ at $\rho=1.136$, $X=3.115$; (Q2) $0.0078$ at $\rho=1.136$, $X=0.902$. A second one (`lp.py`, used for the linear program) is used in the next test.
2. *End to end* (`test_endtoend.py`). At about $22\,000$ random points of random cells (all five certificates) the floating point values of the left sides are above the certified bound of the cell. The smallest differences are $0.00005$ (Q0), $0.0002$ (Q1), $0.00004$ (Q2), the medians $0.0002$–$0.003$. So the bounds are not violated, and they are not far from the values.
3. *Enclosures* (`test_enclosures.py`, `.out`). $159\,498$ comparisons with 30-digit arithmetic (values, first and second derivatives of the $\widehat b$ and of the means at random points of four $v$-cells; the bounds $M$ at random points of the two complex domains): no violation; $|b|/M$ comes up to $0.995$.

## 5. Open points for a second reader

The proof of 3.2–3.4 and the program (about 330 lines). The most delicate places in the program are `build` (remainders `r0`, `r1`, `r2`, `rp1`, `rp2`) and the block "second derivatives of W*zhat" in `test`.
