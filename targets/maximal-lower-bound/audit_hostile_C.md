# Hostile audit — target `maximal-lower-bound`, claim C: $c_n(p)=p/(p-1)$ in every dimension

Role: hostile auditor, 2026-12-06.

**Version audited:** `constructor_C.md` (round 2) at commit `2c3aaf1` (516 lines, sha256 prefix `cdd4d15332869dff`), with `code_C/`.

**Read:** `ROLES.md`, `NOTE.md`, `AUDIT.md` (M1 and M2 verified), `constructor_C.md` and `code_C/`. For the imported inputs I also read:
- from `constructor_A.md`: Lemmas I.5–I.6, Proposition I.7, Theorem I.8, Lemmas II.5–II.6, and the off-hull estimate in the proof of Theorem II.8;
- IJN's definition of $M_{\mathcal Q}$ and Corollary 1 (`data/src/P107/main.tex`, lines 218–253);
- `blind_reconstruction.md` §6, for context.

**Not read:** `blind_reconstruction_C.md`, which was written concurrently; leaving it unread keeps this audit independent.

**Code:** all my code is new, in `/tmp/audit_C/`, and is not saved in the repository. C's code was read, and was run only for the cross-checks in §3.1; none of my numbers depends on it.

## Verdicts

| Claim | Statement | Verdict |
|---|---|---|
| **Route (i)** | §§3–7 (Theorems 7.1, 7.2, Remark 7.3): the $n$-dimensional Swiss cheese $E(n;m,k,N)$ has $\lVert M_S\chi_E\rVert_p^p/\lvert E\rvert\to\frac p{p-1}$, hence $c_n(p)=\frac p{p-1}$ for every $n\ge1$, $1<p<\infty$ | **VALID** |
| **Route (ii)** | §9 (Lemmas 9.1–9.4, Theorem 9.5): diagonal slabs over constructor A's 1D set give $c_n(p)\le\frac p{p-1}$ for every $n\ge2$ | **VALID** |
| C10 (non-attainment) | Remark 8.3 | conditional on constructor B's unaudited Proposition 4.1, exactly as C tags it; not assessed further |

**No fatal error was found, and no fix is required.** I attacked every point named in the task:
- Lemma 4.1 for boxes of arbitrary aspect ratio, including boxes long in several directions;
- cell-boundary effects, and boxes that meet many cells;
- the hierarchy of scales;
- how the integrated bound on $M_S$ is obtained;
- the order of limits;
- route (ii)'s new lemmas: localization, $T_n\le nM$, and the $n$-dimensional hull estimate.

Every displayed inequality and constant in §§1–7 and §9 was re-derived by hand. The hypotheses of every cited result were checked against its source.

The independent numerics found no violation. They used:
- an exact evaluator of $M_S$ on 3D pixel sets, validated against brute force;
- an exhaustive per-line test of Lemma 4.1 (every pixel line, every interval, up to $P=512$, $k=4$);
- Monte Carlo ratios on 15 Swiss-cheese configurations ($k=2,3,4$; $m=2,\dots,5$; $P\le512$);
- exact-kernel estimates of $T_3$ for route (ii).

The remarks in §5 are non-blocking. They concern presentation and C's numerics, and none changes a statement used in either proof.

---

## 1. Route (i), step by step

| Step | What was checked | Status |
|---|---|---|
| Lemma 1.1 | IJN's family (Corollary 1) consists of all parallelepipeds with sides parallel to $n$ fixed independent vectors, i.e. $\{B(R)\}$. $M_Bf=(M_S(f\circ B))\circ B^{-1}$, and both norms scale by $\lvert\det B\rvert^{1/p}$. | correct |
| Lemmas 2.1, 2.2 | The classical 1D bound, and slicing: $M_Sf(x_1,x')\ge M[f(\cdot,x')](x_1)$ for a.e. $x'$, by letting the cross-section of $I_1\times R'$ shrink. | correct |
| §3, Lemma 3.1 | $1/\ell_i\in\mathbb N$ and $g_i/\ell_{i+1}=N_{i+1}$. Nesting (a). The line property (b) holds in every direction: along the line, $a_q$ runs through all residues mod $m$, and exactly one gives $\sum a\equiv0$. $\lvert E_i\rvert=(1-\rho)^i$. $Q_0=E\sqcup A_1\sqcup\dots\sqcup A_k$ with $\lvert A_i\rvert=\rho(1-\rho)^{i-1}$. My independent builder reproduces all of this. | correct |
| Lemma 4.1 | See §1.1. | correct |
| Corollary 4.2 | (a): $A^{(0)}_\emptyset=E$. (b): $S$ is a union of level-$(i+1)$ cells and $E\cap S=\emptyset$, so $E\subset A^{(i)}_S$. If $R\not\subset S$, some $y\in R$ has a coordinate $y_j\notin[s_j,s_j+g_i)$, so $w_j\ge\lvert y_j-x_j\rvert\ge d_H(x)$; this also covers boxes that only touch the far faces of the half-open $S$. Then take $q$ along a longest side. | correct |
| Prop. 5.1 | (B1) is Corollary 4.2(b) together with $M_S\le1$. (B2): $w_j\ge\lvert I_j\rvert+X_j$, so $\lvert R\cap Q_0\rvert/\lvert R\rvert\le W$. With $q=\arg\max_jX_j$ (not the longest side; this is where the free choice of $q$ is used), $\lambda_0\prod_{l\ne q}\lvert I_l\rvert/\lvert R\rvert\le\lambda_0\frac{1+X_q}{w_q}W\le\lambda_0(1+\frac1r)W$. | correct |
| Prop. 6.1 (C1) | $F^p-D^p\le p\min\{1,u/d\}$ (mean value theorem, $F\le1$). $\lvert\{d<t\}\cap S\rvert\le2ntg^{n-1}$. The layer cake gives $ug^{n-1}[2n+2+2n\log\frac g{2u}]\le4n\varphi(\frac ug)\lvert S\rvert$, using $2n+2\le4n$ and $0<\log\frac g{2u}<\log\frac gu$. The case $u\ge g/2$ uses $\varphi(\frac12)\ge\frac12$. | correct |
| (C2) | $\sum_iD_i^p\lvert A_i\rvert=\lvert E\rvert\frac\rho{1-\rho}\sum_{s<k}(1-\rho)^{(p-1)s}$, and $1-(1-\rho)^{p-1}\ge(p-1)\rho(1-\rho)^{p-1}$ for every $p>1$ (mean value theorem; both $p<2$ and $p\ge2$ hold). | correct |
| (C3) | The shell $\{0<\max_jX_j<r_0\}$ has measure $(1+2r_0)^n-1\le2n3^{n-1}r_0$, and $\int_{\mathbb R^n\setminus Q_0}W^p=(\frac{p+1}{p-1})^n-1$. | correct |
| Theorem 7.1 | (C2) plus (C3), divided by $\lvert E\rvert$. It is a non-asymptotic inequality, valid for every parameter choice. | correct |
| Theorem 7.2 | See §1.3. | correct |
| Remark 7.3 | Here $k=j^2$, which gives $e^{-2j}\le\delta_j\le e^{-j}$ and so $\lvert E_j\rvert\to0$. This is essential: with $k=j$ the far-field term $\lvert E\rvert^{p-1}K_{n,p}$ would not vanish. Also $\lambda_0(1+\frac1{r_0})\le\frac8{N\delta_j}\le8e^{2j-j^3}\le e^{-2j}$ for $j\ge3$, $\bar\theta\le16np\,e^{2pj}(1+j^3)e^{-j^3}$, and the third term is $2n3^{n-1}/j$. | correct |
| Remarks 8.1–8.3 | The product identity, the generalization to Latin patterns, and the non-attainment chain (conditional). | correct (8.3 conditional, as tagged) |

### 1.1 Lemma 4.1 and the targeted questions

**What the induction actually proves.** Steps 3–5 of C's proof never use the box. For every axis-parallel line $L$, every interval $I\subset L\cap Q_0$, every $0\le i\le k$ and every union $G$ of level-$(i+1)$ cells, they prove
$$\lvert I\cap A^{(i)}_G\rvert\ \le\ D_i\,\lvert I\setminus G\rvert+\lambda_i.\tag{4.1$'$}$$
The induction step on a single line reads
$$\lvert I\cap A^{(i-1)}_G\rvert=\lvert I\cap A^{(i)}_{G\cup P_i}\rvert\le D_i\lvert I\setminus(G\cup P_i)\rvert+\lambda_i\le D_i\big[(1-\rho)\lvert I\setminus G\rvert+2\rho\ell_i\big]+\lambda_i\le D_{i-1}\lvert I\setminus G\rvert+\lambda_{i-1}.$$
Lemma 4.1 for a box $R$ and a direction $q$ is the integral of (4.1′) over the lines in direction $q$ that cross $R\cap Q_0$.

- **Boxes of arbitrary aspect ratio, and boxes long in several directions.** (4.1′) holds on every line in every direction, so Lemma 4.1 holds for every $q$ simultaneously. Nothing about the shape of $R$ is used anywhere.
  - Choosing $q$ along the longest side gives the error $\lambda_i\prod_{l\ne q}\lvert I_l\rvert\le\lambda_i\lvert R\rvert/w_{\max}$.
  - Other long sides only enlarge the cross-section over which the per-line error is integrated, and the factor $\prod_{l\ne q}\lvert I_l\rvert$ already accounts for that.
  - The only geometric input is $w_{\max}\ge d_H(x)$ for a box that leaves the hole, so integrating along the longest side is valid for every shape.
- **Cell boundaries, and boxes meeting many cells.** Fix one line, in the step from $i$ to $i-1$.
  - The level-$i$ cells are consecutive segments of length $\ell_i$. Each lies inside $G$ or is disjoint from it, because $G$ is a union of level-$i$ cells.
  - A full segment not in $G$ loses exactly $g_i=\rho\ell_i$ to $P_i$, by the line property and $P_i\cap C=H(C)$.
  - Only the at most two segments containing an endpoint of $I$ can be partial. Each costs at most $\rho\ell_i$, because $\lvert\sigma\rvert\le(1-\rho)\lvert\sigma\rvert+\rho\ell_i$.
  - So the cost per line is $2\rho\ell_i$, however many cells the line crosses. Parts of $R$ outside $Q_0$ are discarded through $J=R\cap Q_0$.
  - $G\cup P_i$ is a union of level-$(i+1)$ cells by Lemma 3.1(a); for $i=k$ it is a union of level-$k$ subcubes, by the stated convention. And $A^{(i-1)}_G=A^{(i)}_{G\cup P_i}$.
- **The hierarchy of scales.** Each finer level $j>i$ costs at most $2\rho\ell_j$ per line, so $\lambda_i=2\rho\sum_{j>i}\ell_j\le4\rho\ell_{i+1}$, since $mN_j\ge2$ gives geometric decay.
  - On a level-$i$ hole $S$, $E\subset A^{(i)}_S$. This is the Swiss cheese of levels $i+1,\dots,k$ with $S$ removed, and its density at scales $\gg\ell_{i+1}$ is $D_i$.
  - The hole has side $g_i=N_{i+1}\ell_{i+1}$, so the error relative to the hole size is $\lambda_i/g_i\le4\rho/N_{i+1}$.
  - Scale separation controls the error, not the dimension and not the shape of the box.

**Numerical check (§3.2).** I tested (4.1′) exhaustively in 8 configurations, up to $P=512$ and $k=4$: every pixel line in all three directions, every interval, with $G=\emptyset$, with $G$ equal to each active hole met by the line, and with random $G$. There is no violation. The largest share of $\lambda_i$ used is $(m-1)/(2m)$, at the finest level.

**An effect that does occur, and that Lemma 4.1 controls.** On holes, $M_S$ can exceed the best of the three axis-line maximal functions.
- For $m\ge3$, slab-shaped boxes, long in two directions $q,q'$, reach the three non-hole neighbours $a+e_q$, $a+e_{q'}$, $a+e_q+e_{q'}$ of a hole subcube $a$ at once. These have index sums $\equiv1,1,2\pmod m$.
- The gain is up to 30% at deep hole points in my runs (§3.3). For $m=2$ it is impossible, since $a+e_q+e_{q'}$ is a hole, and the ratio tends to 1 as $N$ grows.
- Even so, $M_S$ stays below $D_i+\lambda_i/d_H$ everywhere, and below $D_i$ at deep points. That is all the proof uses.

### 1.2 How the bound on $\int(M_S\chi_E)^p$ is obtained: no $n$-dimensional rising sun

Route (i) uses no level-set, covering, rising-sun or inclusion–exclusion argument for $M_S$. It integrates four explicit pointwise majorants:

| Region | Majorant |
|---|---|
| $E$ | 1 (B0) |
| each active level-$i$ hole | $\min\{1,D_i+\lambda_i/d_H\}$ (B1) |
| the shell $\{0<\max_jX_j<r_0\}$ | 1 |
| beyond the shell | $(\lvert E\rvert+\lambda_0(1+1/r_0))W$ (B2) |

The one-dimensional "level structure" reappears algebraically through $Q_0=E\sqcup A_1\sqcup\dots\sqcup A_k$, $\lvert A_i\rvert=\rho(1-\rho)^{i-1}$ and $D_i=(1-\rho)^{k-i}$, which give $\sum_iD_i^p\lvert A_i\rvert/\lvert E\rvert\le(1-\rho)^{-p}/(p-1)$. One-dimensional theory enters only the lower bound, through Lemma 2.2.

### 1.3 Order of limits

- Theorem 7.1 is non-asymptotic.
- Theorem 7.2 fixes $\varepsilon$ and chooses, in order, $(m,\eta)$, then $k$, then $r_0$, then $N$; each depends only on the earlier choices.
- I re-derived $\lambda_0\le\frac4{mN}$, $\lambda_i/g_i<\frac4N$, $\bar\theta\le\eta$, that the third term equals $\varepsilon/4$, $\lambda_0(1+\frac1{r_0})\le\delta$, and that the fourth term is $\le\varepsilon/4$. The total is $\le\frac p{p-1}+\frac34\varepsilon$.
- No limits are exchanged anywhere.
- Remark 7.3 gives one explicit sequence. Its explicit bound does tend to $p/(p-1)$, but slowly, at rate $O(1/j)$, because the shell term is $2n3^{n-1}/j$ (§3.6).

---

## 2. Route (ii), step by step

| Step | What was checked | Status |
|---|---|---|
| Lemma 9.1 | The push-forward of the uniform law on $\prod[a_i,a_i+\lambda_i]$ under $s(y)=\sum y_i$. Conversely, the admissible corners form a box on which $\sum a_i$ fills $[s(x)-\Lambda,s(x)]\ni\sigma$. The equality $M_SG=T_ng\circ s$ holds at every point. | correct |
| Lemma 9.2 (P1), (P2) | $F_N\le G$. The $y_j$-sections of $S_N$ have length $\le w$. $b_i-a_i\ge\beta_i+\alpha_i$, and $\beta\mapsto\beta/(\beta+\alpha)$ is monotone. Uses $\lVert g\rVert_\infty=1$, so $F_N\le1_{S_N}$. | correct |
| Step 1 | Substituting $x=Ny$ gives $\int_{Q_N}\phi(u(x))dx=N^{n-1}\int\phi(u)h_n(\frac n2+\frac uN)du$. Also $h_n\le h_n(\frac n2)$, and $\kappa_N\to h_n(\frac n2)>0$ because $h_n$ is continuous for $n\ge2$. | correct |
| Step 2 | $\int1[\alpha>A_0](\frac w{w+\alpha})^p=\frac{2w^p}{p-1}(w+A_0)^{1-p}$ and $\int(\frac N{N+\alpha})^p=N\frac{p+1}{p-1}$. Total $O(N^{n-1-(p-1)/2})=o(N^{n-1})$. | correct |
| Step 3 | $Mg(u)\le\frac w{w+d}$, since $0\le g\le1$ vanishes off $[0,w]$, and $T_n\le nM$. $\Phi>\tau$ forces $d<D_\tau$. For $\tau\le1$ we have $w\le D_\tau$, so the $x_{j'}$-interval has length $\le3D_\tau$. The count is $n\cdot2A_0\cdot3D_\tau(N+2A_0)^{n-2}$ and $\int_0^1\tau^{-1/p}d\tau=\frac p{p-1}$, so the total is $O(N^{n-3/2})$. The second coordinate $j'$ needs $n\ge2$, which holds. | correct |
| Lemma 9.3 | The density of $\mu$ is $\le1/b$: it is a uniform law of length $b$ convolved with a probability law. Its support is $[\sigma,\sigma+\Lambda]\ni u$, so $\int g\,d\mu\le\frac\Lambda b\,Mg(u)\le nMg(u)$. The lower bound $Mg\le T_ng$ is never used. | correct |
| Lemma 9.4 | See §2.1. | correct |
| Theorem 9.5 | *On $H$:* Lemma 9.4 and A's Theorem I.8, with $(2-\rho)+\rho(\rho d_K)^{p-1}\le1+\frac1{m+1}+d_K^{p-1}$ for $\rho=\frac m{m+1}$. *Off $H$:* $T_n\le nM$ and A's off-hull estimate $\int_{\mathbb R\setminus H}(M1_E)^p\le\frac{2p}{p-1}\lvert E\rvert[\frac1{m+1}+d_K^{p-1}]$, from the proof of Theorem II.8, which uses only Proposition I.7 and Lemma I.6. *Limit:* with $K=m^2$, $d_K\le e^{-m^2/(2m+1)}\le e^{-m/3}$, and $\eta_{m,n}\to0$. | correct |
| Order of limits | $N\to\infty$ happens inside Lemma 9.2 for a fixed $g$. Then $m\to\infty$ only selects the test function $g=1_{E_{m,m^2}}$. No limits are exchanged. | correct |

### 2.1 Lemma 9.4, the new $n$-dimensional hull estimate

- **Reduction.** Reduce to a gap $(\alpha,\beta)$ of order $j$, with $r=\beta-x\le x-\alpha$, using the reflection $y\mapsto L_K-y$. The reflection preserves $E$, gap orders, $M$ and $\mathcal K_n$. Hence $r\le L_j/(2m)$, and in particular $mr<L_j$.
- **(U).** Conditioning on $V=\sum_{i\ge2}\lambda_iU_i$ leaves a uniform window of length $b=\max\lambda_i$.
  - A's Lemma II.5 holds for every interval, including $\lvert I\rvert\ge L_K$, where $\psi(\lvert I\rvert)\ge2^K=\lvert E\rvert$.
  - So $\mu(E)\le q(b)$.
- **(S).** $\mu(E)>0$ forces the support to meet $E$, so $\Lambda\ge r$ and $b\ge r/n$. This is the only place $n$ enters, and it produces the $\log_2(mn)$.
- **(L).** A's Lemma II.6(a) applies for $0<\ell\le L_j$.
- **Case $b\le mr$.** $\mu(E)\le q(r/n)$ and $M1_E\ge\frac m{m+2}q(mr)$. A's Lemma II.6(b) holds for all $0<\ell_1\le\ell_2$, with no upper restriction, and here $\ell_2/\ell_1=mn$.
- **Case $mr<b\le L_j$.** The ratio is $\le1+\frac2m$.
- **Case $b>L_j$.** $q(b)\le q(L_j)=d_j$ and $M1_E\ge\frac m{m+2}d_j$.

All correct. For $n=2$ the constant reduces to A's $1+\eta_m$.

---

## 3. Independent numerics

All computations are in $n=3$ and use my own code.

### 3.1 Exact $M_S$ on 3D pixel sets

**Method.** Two facts reduce $M_S$ to a finite maximum:
- **Corner boxes suffice.** Cut any box through $z$ at $z$ into $2^3$ boxes that have $z$ as a corner. Its average is a convex combination of their averages, so $M_S(z)$ is the maximum over boxes with a corner at $z$.
- **Far corners can sit on grid points.** Within one pixel interval, the average is a linear-fractional, hence monotone, function of each far coordinate. So each far coordinate can be moved to a grid point without lowering the average.

So $M_S(z)=\max_{c\in\{0,\dots,P\}^3}\mathrm{mass}([z,c])/\mathrm{vol}([z,c])$. Each mass is written as a sum of nonnegative terms (integer pixel counts times fractional lengths), so there is no cancellation. The cost is $(P+1)^3$ operations per point.

**Validation.**

| Check | Result |
|---|---|
| Product sets $A_1\times A_2\times A_3$ against $\prod_jM\chi_{A_j}$ | max error $2.2\cdot10^{-16}$ |
| Brute force over all boxes with faces on grid planes or through $z$ (small $P$) | max difference $2.4\cdot10^{-13}$ |
| Random boxes containing $z$ | no average exceeds $M_S(z)$ (largest difference $-3.6\cdot10^{-12}$) |
| C's `ms3d.ms_points` on identical sets (C's `swiss_nd.build` and mine give the same set), 6,000 uniform level-1 hole points for $(m,N)=(2,(1,2,2)),(2,(1,8)),(3,(1,6))$ | agreement to $\le2.4\cdot10^{-9}$ |
| C's code at points within $10^{-9}$ of a grid plane | wrong; see §5, remark 6 |

### 3.2 Lemma 4.1, per line, exhaustive

Each line is a 0/1 sequence. Both sides of (4.1′) are piecewise linear in the endpoints of $I$, so integer endpoints are exhaustive.
- $G=\emptyset$ and random $G$ are handled by a maximum-subarray scan.
- $G=S$ is handled by the best suffix ending at $S$ plus the best prefix starting after $S$.
- Random $G$ is a union of level-$(i+1)$ cells with density 0.3, two draws per level.

"Usage" is the largest value of $(\lvert I\cap A^{(i)}_G\rvert-D_i\lvert I\setminus G\rvert)/\lambda_i$; the lemma says it is $\le1$. In every row the three choices of $G$ give the same maximum.

| $m$ | $N$ | $P$ | lines (3 directions) | max usage at levels $i=0,1,\dots,k-1$ | violations |
|---|---|---|---|---|---|
| 2 | (1,64) | 256 | 196,608 | 0.125, 0.250 | 0 |
| 3 | (1,16) | 144 | 62,208 | 0.222, 0.333 | 0 |
| 4 | (1,16) | 256 | 196,608 | 0.281, 0.375 | 0 |
| 5 | (1,10) | 250 | 187,500 | 0.320, 0.400 | 0 |
| 2 | (1,8,8) | 512 | 786,432 | 0.0625, 0.125, 0.250 | 0 |
| 2 | (2,8,4) | 512 | 786,432 | 0.0625, 0.125, 0.250 | 0 |
| 3 | (1,2,4) | 216 | 139,968 | 0.148, 0.222, 0.333 | 0 |
| 2 | (1,4,4,2) | 512 | 786,432 | 0.031, 0.0625, 0.125, 0.250 | 0 |

The maximum is $(m-1)/(2m)$ at level $k-1$ and shrinks by a factor $1-\rho$ per coarser level. This matches C's random-box Table 10.2, and the constant 2 in $\lambda_i$ is never approached.

### 3.3 Pointwise bounds (B1), (B2) with exact $M_S$

**Sampling.** Per level, 300 points uniform in the active holes (250 for $k=4$), plus 120 "deep" points with $d_H>g_i/4$. For (B2), points outside $Q_0$ with $\max X_j\ge0.05$.

**Columns.**
- "Nontrivial" counts the sampled hole points where the (B1) bound is $<1$.
- "Max ratio" is the maximum of $M_S/$(B1) over all sampled hole points of all levels. Values printed as 1.0000 by the driver are 0.99995–0.999996, at points where the bound is the trivial 1.
- The deep-point columns refer to level 1. "Line" is the largest of the three axis-line maximal functions through the point.
- "Aspect" is the median aspect ratio (longest/shortest side) of the optimal box at level-1 points.

| $m$ | $N$ | $P$ | $\lvert E\rvert$ | nontrivial | max ratio | deep: max $M_S$ vs $D_1$ | deep: max $M_S$/line | aspect | max $M_S/$(B2) |
|---|---|---|---|---|---|---|---|---|---|
| 2 | (1,4) | 16 | 1/4 | 0 | 0.9999 | 0.443 vs 0.5 | 1.100 | 20 | 0.182 |
| 2 | (1,8) | 32 | 1/4 | 154 | 0.9994 | 0.420 vs 0.5 | 1.051 | 43 | 0.190 |
| 2 | (1,16) | 64 | 1/4 | 248 | 0.9993 | 0.410 vs 0.5 | 1.025 | 87 | 0.195 |
| 2 | (1,32) | 128 | 1/4 | 328 | 0.9999 | 0.405 vs 0.5 | 1.012 | 202 | 0.198 |
| 2 | (1,64) | 256 | 1/4 | 369 | 0.99995 | 0.402 vs 0.5 | 1.006 | 373 | 0.199 |
| 2 | (2,32) | 256 | 1/4 | 322 | 0.997 | 0.404 vs 0.5 | 1.012 | 177 | 0.330 |
| 3 | (1,28) | 252 | 4/9 | 312 | 0.99996 | 0.635 vs 0.667 | 1.299 | 5.6 | 0.397 |
| 4 | (1,16) | 256 | 9/16 | 243 | 0.999996 | 0.740 vs 0.75 | 1.279 | 1.8 | 0.526 |
| 5 | (1,10) | 250 | 16/25 | 196 | 0.999996 | 0.795 vs 0.8 | 1.178 | 1.8 | 0.611 |
| 2 | (1,2,2) | 32 | 1/8 | 0 | 0.9995 | 0.285 vs 0.25* | 1.219 | 17 | 0.087 |
| 2 | (1,4,4) | 128 | 1/8 | 21 | 0.9993 | 0.225 vs 0.25 | 1.118 | 57 | 0.099 |
| 2 | (1,8,8) | 512 | 1/8 | 367 | 0.999996 | 0.211 vs 0.25 | 1.048 | 174 | 0.105 |
| 2 | (1,16,4) | 512 | 1/8 | 280 | 0.99996 | 0.206 vs 0.25 | 1.024 | 341 | 0.108 |
| 3 | (1,4,4) | 432 | 8/27 | 57 | 0.99995 | 0.425 vs 0.444 | 1.288 | 12 | 0.290 |
| 2 | (1,4,4,2) | 512 | 1/16 | 50 | 0.9989 | 0.111 vs 0.125 | 1.109 | 111 | 0.052 |

\* At $N=(1,2,2)$ the (B1) bound is the trivial 1 at every sampled point, so exceeding $D_1$ there is allowed.

**What the table shows.**
- No point violates (B1) or (B2).
- For $m=2$, as $N_2$ grows from 4 to 64:
  - at deep points $M_S$ approaches the one-dimensional profile value $D_1\cdot\frac{g}{g+g/4}=0.4$;
  - the gain over axis lines falls like $1/N$, from 1.100 to 1.006;
  - the optimal boxes are thin rods whose aspect ratio grows like $N_2$.
- For $m\ge3$, slab-shaped boxes beat lines by 18–30% (§1.1), but $M_S$ stays below $D_1$.

### 3.4 Ratios $\lVert M_S\chi_E\rVert_p^p/\lvert E\rvert$ at $p=2$

**Method.**
- **Interior:** $\int_E(M_S)^p=\lvert E\rvert$ (since $M_S=1$ on $E$), plus stratified Monte Carlo over the active holes, with the 300 uniform points per level of §3.3. Standard error $\le0.05$ in every row.
- **Exterior:** importance sampling with density $\propto\prod_j(1+X_j)^{-3/2}$; 1,500 points (1,000 for $k=3$, 800 for $k=4$).

**Reference values.**
- The "level model" is $1+\sum_iD_i^p\lvert A_i\rvert/\lvert E\rvert$, i.e. $M_S=D_i$ on the level-$i$ holes. At finite $N$ it is a reference value, not a bound.
- The "far field" is $\lvert E\rvert^{p-1}K_{3,p}$.
- "1D" is the exact ratio of the 1D Swiss cheese $E(1;m,k,N)$.
- "Product" is the exact ratio of $E(1;m,k,N)^3$, which is $(\text{1D total})^3$.

| $m$ | $N$ | interior | level model | 1D interior | exterior | far field | total | product | $\frac p{p-1}$ |
|---|---|---|---|---|---|---|---|---|---|
| 2 | (1,4) | 2.335 | 2.5 | 1.875 | 8.31 ± 0.40 | 6.5 | 10.65 | 20.78 | 2 |
| 2 | (1,8) | 2.224 | 2.5 | 1.895 | 8.20 ± 0.39 | 6.5 | 10.43 | 19.85 | 2 |
| 2 | (1,16) | 2.195 | 2.5 | 1.906 | 7.94 ± 0.36 | 6.5 | 10.13 | 19.39 | 2 |
| 2 | (1,32) | 2.187 | 2.5 | 1.911 | 8.11 ± 0.44 | 6.5 | 10.29 | 19.17 | 2 |
| 2 | (1,64) | 2.154 | 2.5 | 1.914 | 7.73 ± 0.31 | 6.5 | 9.88 | 19.06 | 2 |
| 2 | (2,32) | 2.223 | 2.5 | 1.959 | 6.76 ± 0.21 | 6.5 | 8.98 | 17.40 | 2 |
| 3 | (1,28) | 1.786 | 1.833 | 1.621 | 13.14 ± 0.44 | 11.56 | 14.93 | 20.52 | 2 |
| 4 | (1,16) | 1.569 | 1.583 | 1.472 | 15.56 ± 0.49 | 14.63 | 17.13 | 21.72 | 2 |
| 5 | (1,10) | 1.444 | 1.450 | 1.382 | 17.75 ± 0.51 | 16.64 | 19.19 | 22.58 | 2 |
| 2 | (1,2,2) | 3.040 | 2.75 | 2.094 | 4.20 ± 0.23 | 3.25 | 7.24 | 20.09 | 2 |
| 2 | (1,4,4) | 2.769 | 2.75 | 2.134 | 3.63 ± 0.16 | 3.25 | 6.40 | 17.62 | 2 |
| 2 | (1,8,8) | 2.580 | 2.75 | 2.136 | 4.16 ± 0.30 | 3.25 | 6.74 | 16.56 | 2 |
| 2 | (1,16,4) | 2.723 | 2.75 | 2.168 | 4.24 ± 0.22 | 3.25 | 6.96 | 16.88 | 2 |
| 3 | (1,4,4) | 2.074 | 2.056 | 1.822 | 8.48 ± 0.36 | 7.70 | 10.55 | 17.47 | 2 |
| 2 | (1,4,4,2) | 3.237 | 2.875 | 2.336 | 2.19 ± 0.15 | 1.625 | 5.43 | 17.27 | 2 |

At $p=1.5$ and $p=3$ the interior shows the same pattern relative to the level model. For example, at $(2,(1,64))$: interior 2.384 vs 2.707 at $p=1.5$, and 1.878 vs 2.250 at $p=3$. The exterior is within 0.6–5% of the far field at $p=1.5$.

**Agreement with C.** My numbers agree with C's Tables 10.3–10.5 within Monte Carlo error. For example, at $(2,(1,8))$, $p=2$, I get interior 2.224 vs C's 2.24 ± 0.03, exterior 8.20 ± 0.39 vs 8.4 ± 0.7, and product 19.85 vs 19.9. The one exception is a 50-point entry in C's Table 10.4 (§5, remark 5).

### 3.5 Route (ii): $T_3/M$ on constructor A's set $E_{m,K}$

**Method.**
- Kernel masses $\mu(E)$ are computed exactly, using the CDF of a sum of uniforms, $\frac1{n!\prod\lambda}\sum_T(-1)^{\lvert T\rvert}(t-\lambda_T)_+^n$.
- $T_n$ is estimated from below by a structured grid over $(b,\lambda_i/b,\theta)$, followed by Powell refinement, with $\sigma=u-\theta\Lambda$ so that $u$ always lies in the support.
- Points: 40 per row, in gaps of all orders, biased toward gap ends and centres.
- Checks: the single-strip closed form $T_21_{[0,1]}(-r)=\frac{2r+1}{2r^2+2r+1}$ is reproduced to $3\cdot10^{-16}$, and Monte Carlo box averages of $1_E(x_1+x_2+x_3)$ match the kernel within 2.3 standard errors.

| $m$ | $K$ | max $T_3/M$ on hull (C) | max $T_2/M$ (C) | proven $1+\eta_{m,3}$ | max $T_3/M$ off hull (C) |
|---|---|---|---|---|---|
| 2 | 6 | 1.3235 (1.320) | 1.199 (1.199) | 5.564 | 1.324 (1.322) |
| 4 | 6 | 1.2138 (1.219) | 1.152 (1.145) | 2.896 | 1.313 (1.364) |
| 8 | 5 | 1.1520 (1.151) | 1.100 (1.100) | 1.863 | 1.337 (1.370) |
| 16 | 5 | 1.0932 (1.093) | 1.066 (1.067) | 1.421 | 1.349 (1.362) |
| 32 | 4 | 1.0563 (—) | 1.039 (—) | 1.214 | 1.356 (—) |
| 64 | 4 | **1.0306** (1.019) | 1.024 (1.018) | 1.111 | 1.359 (1.387) |

The off-hull bound is $\le3$ by Lemma 9.3.

The $m=64$ value 1.0306 comes from the kernel $\lambda=(0.3599,0.3599,0.3599)$ at the centre $u=8.2529$ of an order-3 gap. There the exact mass is 0.99905, Monte Carlo with $4\cdot10^6$ samples gives 0.99904 ± 0.00002, and $M1_E(u)=0.96935$. Every observed value is below the proven constant.

### 3.6 The proven bound along Remark 7.3

This is Theorem 7.1's right-hand side for $E_j=E(n;\,j,\,j^2,\,\lceil e^{j^3}\rceil)$ with $r_0=\delta_j/j$, evaluated exactly in logarithms:

| $n$ | $p$ | $\frac p{p-1}$ | $j=3$ | $j=10$ | $j=30$ | $j=100$ | $j=1000$ |
|---|---|---|---|---|---|---|---|
| 2 | 1.5 | 3 | 12.55 | 4.666 | 3.504 | 3.150 | 3.015 |
| 2 | 2 | 2 | 7.458 | 3.435 | 2.470 | 2.140 | 2.014 |
| 2 | 3 | 1.5 | 6.690 | 2.886 | 1.954 | 1.635 | 1.514 |
| 3 | 1.5 | 3 | 42.67 | 9.381 | 4.904 | 3.570 | 3.057 |
| 3 | 2 | 2 | 21.93 | 7.635 | 3.870 | 2.560 | 2.056 |
| 3 | 3 | 1.5 | 20.69 | 7.086 | 3.354 | 2.055 | 1.556 |

The bound converges, at rate $O(1/j)$; it is dominated by the shell term $2n3^{n-1}/j$. C does not claim rates.

### 3.7 What the numerics do and do not show

**They show that:**
- the per-line Lemma 4.1 holds exactly, with at most $(m-1)/(2m)$ of the error budget used;
- (B1) and (B2) hold at every sampled point;
- boxes long in several directions do beat axis lines on holes for $m\ge3$, but never beat $D_i+\lambda_i/d_H$;
- as $N$ grows, the interior ratio settles at or below the level model, and the box-versus-line gain at deep points tends to 1 ($m=2$);
- as $m$ grows, interior/level model tends to 1 from below (0.86, 0.97, 0.99, 0.996 for $m=2,3,4,5$);
- the 3D Swiss cheese beats the product set by a factor of 1.2–3.2 at $p=2$, with the largest factor at $k=4$;
- the route (ii) constants hold with room to spare.

**They do not show** the total ratio approaching $p/(p-1)$. At feasible resolutions $\lvert E\rvert\ge1/16$, and the exterior term (about $\lvert E\rvert^{p-1}K_{3,p}$) dominates, as C says. Reaching the asymptotic regime needs $m\to\infty$, $k\gg m$ and $N\to\infty$ simultaneously, with $P=N_1m^k\prod_{i\ge2}N_i$ pixels per side. The level model itself tends to $p/(p-1)$ only as $m\to\infty$; for $k=\infty$ it equals $1+\frac{\rho/(1-\rho)}{1-(1-\rho)^{p-1}}$, which is $\frac{2m-1}{m-1}$ at $p=2$. The convergence rests on the proof, i.e. on Theorem 7.1's explicit bound (§3.6), which these checks support term by term.

---

## 4. Answers to the task's questions

1. **Lemma 4.1 for boxes of arbitrary aspect ratio.**
   - Valid. The proof is a statement about each axis-parallel line, (4.1′), integrated by Fubini in any direction $q$. Integrating along the longest side is legitimate for every box shape, including boxes long in several directions.
   - Boundary effects cost at most two partial cells per line per level, independent of the number of cells met.
   - The hierarchy enters only through $\lambda_i\le4\rho\ell_{i+1}$ against $d_H$, which is of order $g_i=N_{i+1}\ell_{i+1}$.
   - Exhaustive check: no violation.
2. **The level-set estimate for $M_S$.** None is used. There is no $n$-dimensional rising sun or inclusion–exclusion argument; route (i) integrates explicit pointwise majorants (§1.2).
3. **Order of limits.** Theorem 7.1 is non-asymptotic. Theorem 7.2 chooses the parameters sequentially, and Remark 7.3 is explicit. In route (ii), $N\to\infty$ happens inside Lemma 9.2 for a fixed $g$, and $m$ only selects $g$. No limits are exchanged anywhere.
4. **Route (ii)'s new lemmas.**
   - Lemma 9.2: correct. Truncating to a cube decouples the coordinates in (P2), and the far and near regions are $o(N^{n-1})$.
   - Lemma 9.3: correct.
   - Lemma 9.4: correct. The only $n$-dependence is (S), giving $\log_2(mn)$.
   - Theorem 9.5: correct.
5. **Numerics.** No contradiction with any claim; see §3.7 for what they do and do not show.

---

## 5. Non-blocking remarks (no fix required)

1. **Presentation of Lemma 4.1.** Stating it per line, as (4.1′), makes the independence from the box shape obvious, and gives the box version for every $q$ by Fubini. Optional.
2. **Wording in §0 and Remark 8.1.** "Boxes gain nothing beyond $\lambda_i/w_{\max}$" is right as a statement about box density compared with $D_i$. It is not right as a comparison with axis lines.
   - For $m\ge3$, $M_S$ exceeds the best axis-line maximal function by up to 30% at deep hole points, through slab-shaped boxes (§1.1 and §3.3).
   - For every $m$, the 3D interior ratio is above the 1D one: by 4.5–45% in §3.4, compared with C's "7–38%". Part of the reason is that a 3D hole has non-hole neighbours across several faces, so the nearest one is closer on average.
   - Both effects stay within $D_i+\lambda_i/d_H$, which is all the proof needs, and both shrink relative to $D_i$ as $m\to\infty$.
3. **Remark 8.2.** "The only property of the hole pattern used is Lemma 3.1(b)": the proof also uses that holes are whole subcubes, for $d_H$ in Corollary 4.2(b) and for the slab count in (C1). This is harmless for every Latin pattern of subcubes.
4. **Lemma 9.4, case $b>L_j$.** The factor $\rho'$ is not needed. Since $\varphi_j(L_j)=2^j$, $M1_E\ge\frac m{m+1}d_j$, so the ratio is $\le1+\frac1m$.
5. **Table 10.4.** The entries for small configurations are 50-point Monte Carlo estimates without error bars.
   - For $(2,(1,2,2))$, C reports 2.89; I get $3.04\pm0.04$ (300 points per level).
   - C's level-1 mean of $M_S^2$ is $0.0860\pm0.0063$ from 50 points. On the identical set, 2,000 points give $0.1121\pm0.0028$, and 50-point batch means range over 0.083–0.162.
   - No claim depends on this entry.
6. **C's `ms3d.py` is "exact up to rounding" only away from grid planes.**
   - `ms_point` divides differences of floating-point prefix sums by box widths that can be arbitrarily small.
   - At points within $10^{-9}$ of a grid plane it returns wrong values, e.g. 1.029, or 1030 at distance $10^{-12}$, where the exact value is 1. I tested this on $(2,(1,8))$ with 400 points per distance.
   - At distance $\ge10^{-6}$ it is accurate to $2.4\cdot10^{-6}$, and at generic points to $2.4\cdot10^{-9}$ (§3.1).
   - Uniform random points essentially never land within $10^{-9}$ of a grid plane, so no reported number is affected. A nonnegative-term evaluation (§3.1) removes the issue.
7. **Table 10.6 reports lower estimates.**
   - At $m=64$, $K=4$, the observed hull maximum is at least 1.0306 (§3.5), not 1.019.
   - The sentence "the proven $\eta_{m,3}$ is 4.5–14 times the observed excess" should read about 3.6–14.
   - This is still below $1+\eta_{64,3}=1.111$.
8. **Rate (informational).** Along Remark 7.3 the explicit bound is $\frac p{p-1}+O(1/j)$, and the shell term $2n3^{n-1}/j$ dominates the constant (§3.6).
   - With $r_0=\delta_j/j^2$, that term becomes $2n3^{n-1}/j^2$, and the other terms still vanish for $N=\lceil e^{j^3}\rceil$, since $8je^{4j-j^3}\le1$ for $j\ge3$.
   - The bound would then be $\frac p{p-1}+\frac p{(p-1)j}+O(j^{-2})$, where the remaining $1/j$ comes from $(1-\frac1j)^{-p}$.
   - C claims no rate.
