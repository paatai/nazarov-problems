Curated by Paata Ivanisvili

# Hostile audit A of `targets/local-asymmetry-sharp/constructor_A.md` (N081 and N083(a))

- **File audited:** `constructor_A.md`, md5 `9eef120d2e0b8f190ec599116855df35` (checked before and after the audit), 445 lines, and
  `code_A/check_similarity.py`.
- **Independence.** I had not seen the work before. I did not read any `blind_*` file or `AUDIT.md` in this folder and did not contact the
  reconstructor. "NPS" is arXiv:math/0402412v2 (read in full, TeX source), "NS04" is arXiv:math/0410341v1 (read in full).
- **Method.** Every line of §§2–7 was re-derived by hand; every numerical constant and every radius was recomputed (`code_audit_A/constants.py`); the
  new analytic ingredient was tested with independent code in the extremal case of its hypothesis (`code_audit_A/extremal_phi.py`); the growth step
  (7.1)–(7.2) was tested on a model (`code_audit_A/growth_step.py`), and the counting argument as an abstract problem (`code_audit_A/cells_tree.py`).
  Numerics are evidence only. The constructor's script was rerun and reproduces the numbers quoted in §1 of the file.

## 1. Verdict

| item | verdict |
|---|---|
| Theorem 1 (divergence form) | **VALID** |
| Theorem 2 (Schrödinger form) | **VALID** |
| Theorem 3 = conjecture of N081 | **VALID** |
| Theorem 4 (lower bound growing with $R\sqrt\lambda$) | **VALID** |
| Corollary 5 (i) | **VALID** |
| Corollary 5 (ii) | **VALID WITH FIXES** (F1, one word; uses item (D) of the N083 sheet, whose hypotheses cover the use) |

No fatal error and no gap was found. N081 is answered completely and positively, and N083(a) is answered completely. The fixes F1–F5 (§7) are one
missing word, three credits or references, and one optional clarification; none touches a proof. The audit also produced a stronger form of Theorem 4,
with $\log^2$ in place of $\log$ (Remark R1, §8). It is not part of the audited file and needs its own check before it is used.

## 2. Theorems 1 and 2 (§§3–5 of the file)

**Lemma 1.** With $P=\varphi^2\nabla u$, $\operatorname{div}P=0$, the field $(-P_2,P_1)$ is curl free, so $v$ exists with $v_x=-\varphi^2u_y$, $v_y=\varphi^2u_x$; since
$P$ is continuous, the mollified potentials converge in $C^1_{loc}$ and $v\in C^1$. Recomputed: $v_x+iv_y=i\varphi^2(u_x+iu_y)$, hence
$2\bar\partial(iV/\varphi)=-\varphi(u_x+iu_y)-2iV\bar\partial\varphi/\varphi^2$, which cancels the gradient term of $2\bar\partial(\varphi u)$, and
$\bar\partial g=\frac{\bar\partial\varphi}\varphi(\varphi u-iV/\varphi)=b\bar g$. Signs are right; $|b|=\frac12|\nabla\log\varphi|\le\frac14$. Only $C^1$ regularity is used.

**Lemma 2.** $|s|\le\frac1\pi\cdot\frac14\cdot2\pi=\frac12$; the rearrangement bound $\int_{\mathbb D}|z-w|^{-1}dA(w)\le2\pi$ holds for all $z\in\mathbb C$. The limit in
the weak formulation is legitimate: $s_\varepsilon\to s$ uniformly, $\bar\partial s_\varepsilon=b_1*\rho_\varepsilon\to b_1$ in $L^1$, $g$ is bounded on $\operatorname{supp}\eta$. At zeros of
$g$ both $gb_1$ and $b\bar g$ vanish, so nothing is lost there. $b$ is bounded on all of $\mathbb D$ by (H), so $s$ is defined by an integral over the whole disc.

**(3.1), (3.2), $G(0)=0$.** $\operatorname{Re}g=\varphi u$, so $\varphi u=e^{\operatorname{Re}s}|G|\cos(\arg G+\operatorname{Im}s)$ and $\frac\pi3+\frac12=1.5472<1.5708$. $G(0)=0$ needs
$u(0)=0$, $v(0)=0$ and $\kappa=0$, as stated. The half-plane version of the area theorem (NPS Theorem 2.3) would not be enough here; the sector version
is essential, and this is the point where the argument differs from anything in NPS.

**Unique continuation.** $u=0$ on a disc gives $v=\mathrm{const}$ there, so $g$ with the right $\kappa$, hence $G$, vanishes on the disc; correct.

**Lemma 3.** Scaling: with $\tilde\varphi=\varphi(x+R\cdot)/\varphi(x)$ the conjugate function is $(v(x+R\cdot)-v(x))/\varphi(x)^2$ and $\tilde g=g_x/\varphi(x)$; (H) is preserved because
$R\le1$. Caccioppoli with $\eta$ ($|\nabla\eta|\le8$), $|\nabla v|=\varphi^2|\nabla u|$, Poincaré on $\frac58\mathbb D$, Lemma 2 for $v-\bar v$ and the mean value property on $D(z,\frac18)$,
$|z|\le\frac12$: all constants are absolute. The step $|\bar v|\le CM$ at $z=0$ uses $v(0)=0$. Uses of the lemma: $(x,R)=(0,1)$, $(0,\frac45s_b)$, $(x,\frac43t)$,
$(x,24t)$ with $|x|\le\frac34$; in each case $R\le1-|x|$, and the radii $R/2$ and $3R/4$ are the ones used.

**(O1), (O2).** Passing a circle that carries $m$ zeros changes $2\pi n$ by $2\pi m$ and the oscillation by at most $\pi m$; correct. (O2) is correct for arcs
traversed counterclockwise, including the full circle.

**Lemma 4.** Step 1: $\omega\ge M/4$ and $\omega\ge2\pi$ give $m\ge M/(16\pi)$ full periods; the image of the arc meets the periodic union of intervals of length $2\gamma$ in measure
$2\gamma m$; so $\iint_{E_+}|\nabla\arg f|\ge\delta\gamma M/(8\pi)$. Upper bound: $M(\mathsf a/\delta+\sqrt{\mathsf a/\pi})$. With $X=\mathsf a/\delta^2<\gamma^2/1600$ the sum is
$<0.0151\gamma<\gamma/(8\pi)=0.0398\gamma$. Step 2: on each of the $k+1$ annuli between consecutive $\rho_j$ the function $\Omega$ at most doubles (also for $j=0$, where it is constant),
so Step 1 applies on slightly smaller annuli; Cauchy–Schwarz gives the factor $1/(k+1)$. The dependence $\gamma^2$ instead of the $\gamma$ of NS04 is irrelevant, since
$\gamma=\frac\pi3$ is fixed. This is NPS Lemma 2.6 with a sector and with the monotone $\Omega$ of NS04.

**Lemma 5.** Checked: $|B_j(z_0)|\le\frac{16}{19}$, $1/\log\frac{19}{16}=5.82\le6$, Harnack factors $2$ and $5$, $|\nabla p|\le\frac2\rho p$ with $\rho=\frac18$, oscillation $\le80L$,
at most $2\pi$ of extra oscillation per zero, $80+24\pi=155.4\le160$. **Lemma 6.** Correct ($2r_a\cdot2\Omega/r_0\le2\Omega$, Bernstein–Walsh for the polynomial part).

**Theorem 1.** $\{|z|<\frac14,u>0\}\supset\{r_0<|z|<r_1,|\arg G|<\frac\pi3\}$, $\Omega(r_0)\ge2\pi$ because $G(0)=0$, $\Omega(r_1)\le160\log(M_G(\frac12)/M_G(\frac18))\le C(1+\beta)$. Correct. The
alternative through NS04 Theorem 1.5 is also correct (in NS04 the radius $r$ in the displayed formula is a misprint; the proof is for $r=1$).

**Lemma 7, Theorem 2.** $\partial_z\mathsf G=-\frac1{4\pi}\frac{1-|w|^2}{(1-z\bar w)(z-w)}$ and $|1-z\bar w|\ge1-|w|$ give $|\nabla_z\mathsf G|\le\frac1{\pi|z-w|}$; the numbers
$\frac1{32},\frac1{31},\frac8{31},\frac4{15}$ are right. $\operatorname{div}(\varphi\nabla F-F\nabla\varphi)=\varphi\Delta F-F\Delta\varphi$ holds for $C^1$ functions with bounded Laplacians. After
division by $\varphi_0(0)$ hypothesis (H) holds. $\beta\le3\beta(F)$ because $\frac3{32}<\frac18$. NPS Lemma 3.3 has no gradient bound; Lemma 7 supplies it. So Theorem 2 is NPS
Theorem 3.2 without $\sqrt{\log\log}$, for $\varepsilon_0=\frac18$ and even for bounded measurable $q$.

## 3. Theorem 3 (§6): the passage to surfaces

- **(F1)** Radial segments and minimizing geodesics give $\overline{B(p,\tau/\sqrt2)}\subset\psi_p(\{|z|\le\tau\})\subset\overline{B(p,\sqrt2\tau)}$, also about points $\psi_p(z')$ with $|z'|+\tau<R_0$. No
  orientability is needed (charts are used one at a time).
- **(F2)** NPS Theorem 4.1 reads "For any metric disc $D\subset S$, $\beta(D,f_\lambda)\le a_1\sqrt\lambda$", and (1.6) says "for any metric disc $D\subset S$ and any $\lambda$"; by the footnote on p. 2 of NPS all
  radii are below the injectivity radius. The proof there assumes $\lambda\ge2$. So the use for all radii $<\operatorname{inj}(S)$ and all $\lambda\ge3$ is covered. (Only $\log\beta\le C\log\lambda$
  is needed for Theorem 3, so even a polynomial bound for $\beta$ would do.)
- **(F4)** Barta's inequality with $J_0$: $\lambda\le2j_{0,1}^2/\tau^2$ for every $\tau<6\lambda^{-1/2}/\sqrt2$, that is $\lambda\le0.643\lambda$; contradiction. Correct.
- **Step 1.** $0\le q\le R'^2\lambda\le\frac1{16}$; $M_F(\frac34)\le m(p,\frac34R')$, $M_F(\frac18)\ge m(p,\frac{R'}{16})$; four doublings. Correct.
- **Step 2.** Case I: either $f>0$ on $B(y,\frac R4)$ or, by connectedness, there is a zero $p$ in it and $B(p,\frac R4)\subset D$. Case II: $\Lambda\ge24$ gives $\sigma_1<\frac R4$, and
  $\Lambda\ge\operatorname{inj}(S)\lambda_1^{1/2}$ gives $\lambda>\lambda_1$; packing and disjointness are right. For $3\le\lambda\le\lambda_1$ only Case I occurs, so small eigenvalues need no separate
  argument. All constants depend on $g$ only.

Theorem 3 is literally the conjecture box of the N081 sheet, and Theorem 2 is the companion form.

## 4. Theorem 4 (§7)

- **Step 1, (7.1).** $r_1-r_0>\frac3{32}$; $r_a=\frac1{32}\le\frac12r_0$. $m(p,s_a\sigma)\le M_{F_p}(\sqrt2s_a)=M_{F_p}(\frac1{32})$ and $M_{F_p}(\frac35s_b)\le m(p,0.849\,s_b\sigma)$. The chain
  $I_p\le C+C\Omega(r_0)$, $\Omega(r_1)\ge\frac14\Omega(r_0)2^{c_0/\mathsf a_p}$, $\Omega(r_1)\le C(1+E_p)$ is correct, with absolute constants.
- **Step 2, (7.2).** The chain of $1536=\frac34t^{-1}$ steps of length $\le t$ gives a point $x$ with $M_F(x,2t)\ge e^WM_F(x,t)$. *Zero near $x$:* if $F\ne0$ on $D(x,8t)$, then $\arg G'$ stays in an interval of length
  $\pi+1$, so $|\nabla\log|G'||\le\frac{\pi+1}{6t}$ on $D(x,2t)$, and $M_F(x,2t)\le e^{5/2}M_F(x,t)$ because $g_x(x)=F(x)$; contradiction for $W>\frac52$. Correct. *Three circles:* radii
  $\frac23t<9t<12t$, Lemma 3 with $R=\frac43t$ and $R=24t$, $D(z',t)\subset D(x,9t)$, $D(x,18t)\subset D(z',26t)$, $\frac34+34t<1$, $26t=0.0127<\frac1{64}$. All inclusions, also those between chart discs at $p$ and metric
  discs at $p'$, are right. $d(p,p')\le1.067\sigma$.
- **Step 3, (7.4)** and **Step 4, (7.5)–(7.6).** $\ell(Q)$ is a supremum over a nonempty set of numbers in $[0,H]$; $p(Q)$ is chosen once for each cell; $Q^+$ is well defined because it is the cell of the point $p'$ given
  by (7.4) for $p=p(Q)$. The loss of $1$ is absorbed since $c_0/(4\mathsf a_Q)\ge2$. The overlap bound $25C_g/c_g$ is right.
- **Step 5.** (i) is right. (ii): $d(p(Q_i),y)\le(6.5+i)\lambda^{-1/2}$, so the path stays in $\mathsf B$ for $n=\lfloor\rho\rfloor-7\ge\rho/2$ steps; $\ell$ increases strictly along the path, so its cells are distinct;
  $\sum_{i<n}\frac{c_0}{4\mathsf a_{Q_i}}\le H$; at least $\frac n2$ of the cells have $\mathsf a_Q\ge\frac{c_0n}{8H}$. Cells counted in disjoint discs are distinct because $p(Q)$ is a function of $Q$. The change of variables
  in the distribution function and $\log\frac K{64}\ge\frac17\log K$ ($K\ge128$) are right. The bounds $\mathsf a_p\le\mathsf a_*$ are used only for zeros in $B(x,\frac R2)$, where they are assumed.
- **Step 6.** Right; $\log K_*\ge\frac13\log\min(K,\log\lambda)$ covers the range $(\log\lambda)^{1/3}\le K\le\log\lambda$ and beyond.

*Quantifiers.* $c_0,C_2,C_3,C_4,\mathsf a_*$ are absolute; $C_5,b_1,b,\lambda_0$ depend on $g$ only.

## 5. Corollary 5

(i) For $r_i\sqrt{\lambda_i}\ge1$ and $\lambda_i\ge\lambda_0$, Theorem 4 gives $\min(r_i\sqrt{\lambda_i},\log\lambda_i)\le e^{C/b-1}$; correct. The hypothesis of Theorem 4 holds for discs centred at zeros: if $f\le0$ near a zero, then
$\Delta f=-\lambda f\ge0$ there and the strong maximum principle gives $f\equiv0$ near the zero.

(ii) Item (D) of the N083 sheet reads: "Let $k\ge1$ and $0<c<j_{k,1}$. There is $n_0(k,c)$ such that for every $n\ge n_0(k,c)$ and every $r\in(0,c/n]$ there is $u\in\mathcal H_n$, depending on $n$ and $r$, with
$u\not\equiv0$, $u(\mathbf n)=0$ and $\operatorname{ratio}(u,B(\mathbf n,r))\le4.04k/\log n\le8.1k/\log\lambda_n$" (Theorem B$_k$ of the paper). Given $\sup_ir_i\sqrt{\lambda_i}=c$, choose $k$ with $j_{k,1}>c$; then
$r_i\le c/\sqrt{\lambda_i}<c/n_i$, so (D) applies for all large $i$ with the constant $8.1k$, uniformly in $r_i$ (also when $r_i\sqrt{\lambda_i}\to0$). The finitely many other $i$ only change $C$. The
hypotheses cover what is used. For $n_i=0$ there is no eigenfunction with a zero, and $\log\lambda_i$ is not defined: fix F1.

## 6. Attempts to break the statements

1. **Extremal $\varphi$** (`extremal_phi.py`). $\varphi=e^{x/2}$ has $|\nabla\log\varphi|=\frac12$ everywhere; then $\varphi u=w$ with $\Delta w=\frac14w$, and there is a closed formula for $v$. Tested: double exponentials with rates $1,2,3$ in
   four directions and with both signs, random solutions, a monomial. Result: $\sup|s|\le0.22$; $G$ passes the Cauchy integral test (relative error at most $7\cdot10^{-5}$, mostly about $10^{-6}$), while $g$ fails it
   ($5\cdot10^{-3}$ to $7\cdot10^{-2}$); no grid point violates (3.2); the constant of Lemma 3 is below $1$; $\operatorname{area}\cdot\log(3+\beta)$ in Theorem 1 stays between $0.148$ and $0.40$.
2. **NPS Theorem 1.5, harmonic polynomials $\operatorname{Re}P_N$.** For $q=0$, Theorem 2 gives $\operatorname{Area}\{\operatorname{Re}P_N>0\}\ge c/\log N$, which matches NPS Theorem 6.1. The examples of NPS Theorem 1.5 have $R\ll\lambda^{-1/2}$, where
   Theorem 4 says nothing and Theorem 3 is matched.
3. **Items (A)–(D′) of the N083 sheet.** (D) has ratio $\le8.1k(c)/\log\lambda_n$ with $k(c)$ of order $c$, above the bound $b(1+\log c)/\log\lambda_n$. (D′) has $K=c_n\to\infty$ slowly with ratio $\le4.04k_n/\log n$ and
   $c_n=j_{k_n,1}-1\ge k_n-1$; the lower bound is of order $\log k_n/\log n$. No contradiction. The recorded ball-arithmetic data for $n=2000$ ($k=1$, $c=3.6$: fraction $0.177$; $k=2$, $c=5.05$: fraction $0.369$) give
   $\operatorname{ratio}\cdot\log\lambda_n/(1+\log c)=1.2$ and $2.1$.
4. **$R\sqrt\lambda$ of order $\log\lambda$.** There Theorem 4 gives a ratio of order at least $\log\log\lambda/\log\lambda$. No example in the literature or on the sheet comes near this (the upper bound in (D) is trivial there), and the
   mechanism is consistent: on a path of $C\log\lambda$ steps some $\mathsf a_p$ must be of order one. For $R\sqrt\lambda\gg\log\lambda$ the bound saturates, as it must for this method.
5. **Heuristic model.** A vein of width $w$ carries the growth $\exp\exp(c\,\ell/w)$ along its length $\ell$, so $\int ds/w\le C\log\lambda$ on every path. For $k$ straight veins of length $K$ this gives the ratio
   $K/\log\lambda$, as in (D). Tree-like networks with thin side branches do better in this model, but not better than Theorem 4 or R1 allow; see `cells_tree.py`.
6. **Small and constant $q$; the growth step.** For $q\to0$ everything reduces to the harmonic case; for constant $q=\frac18$ the formulas for $v$ and $b$ in the constructor's script are right and its output was reproduced. On the harmonic model
   $F=\operatorname{Re}(e^{e^{Rz}}-e)$, $R=1,\dots,8$ (`growth_step.py`), $\log_2(1+E_p)-\log_2(1+I_p)$ grows linearly in $1/\mathsf a_p$, as (7.1) requires, and $\log_2(1+E_p)-\log_2(1+I_{p'})\le2.6$ for the zero $p'$ next to the maximum point, as (7.2)
   requires; for $R\ge6$ this zero is within $8t$ of the maximum point.
7. **Conflict with other claims?** Kukavica–Xu (arXiv:2611.33801, unrefereed) construct potentials of size $M\to\infty$ in a fixed disc with vanishing order $\sim\sqrt{M\log M}$. Here the potential is at most $\frac18$ after rescaling, a
   positive solution with bounded logarithmic gradient exists in the whole disc, and the disc is simply connected, so $v$ is single valued. A loss $\sqrt{\log M}$ in the doubling exponent would not even change
   Theorem 3, because only $\log\beta$ enters. No conflict.

## 7. Fixes

- **F1** (Corollary 5(ii)): write "for degrees $n_i\ge1$ with $n_i\to\infty$".
- **F2** (credit, §9 and sheet): the function $\varphi^2u+iv$, the equation $\bar\partial(\varphi^2u+iv)=(\bar\partial\log\varphi)(h+\bar h)$, $h=\varphi^2u+iv$, for a positive solution $\varphi$ with a bound for $\nabla\log\varphi$, and the similarity principle for it are in C. Kenig, L. Silvestre,
  J.-N. Wang, *On Landis' conjecture in the plane*, Comm. Partial Differential Equations 40 (2015), no. 4, 766–789, arXiv:1404.2496, §2, (2.10)–(2.16) (used later by Davey–Kenig–Wang and Davey). The function $g$ of Lemma 1 is theirs
  divided by $\varphi$. Cite it next to Bers and Vekua. Done in the sheet patch.
- **F3** (N083 sheet): with Theorem 3 the last open point on the sheet, "a matching lower bound $a(c)/\log n$ on caps $B(x,c/n)$ centred at zeros, or a lower bound that grows with $c$", is answered in both parts; the patch says so in (G).
- **F4** (N081 sheet, "Previous results"): the sector theorem NS04, Theorem 1.5, was missing among the known results on harmonic and analytic functions. Added in the patch.
- **F5** (optional, §2 and §6): say that the charts $\psi_p$ are chosen once and for all, one for each $p$, so that $\mathsf a_p$ and $E_p$ are well defined functions of $p$.

## 8. Remarks

**R1 (a stronger form of Step 5, found in this audit; claimed here, to be checked by somebody else before use).** *In Theorem 4 the factor $1+\log\min(R\sqrt\lambda,\log\lambda)$ can be replaced by $1+\log^2\min(R\sqrt\lambda,\log\lambda)$.* It suffices to
show (for $K<2^9$ Theorem 3 is enough), for $2^9\le K\le(\log\lambda)^{1/3}$ and $\lambda\ge\lambda_0'(g)$, that $\operatorname{Area}(\{f>0\}\cap B(x,K\lambda^{-1/2}))\ge b(g)\frac{(\log K)^2}{\log\lambda}R^2$; Step 6 is then unchanged ($\log^2K_*\ge\frac19\log^2\min(K,\log\lambda)$), and case (i) only needs
$(\log\lambda)^{1/3}\ge(\log\log\lambda)^2$. In case (ii) keep the notation of Steps 4 and 5.

- *Windows.* Let $J$ be the largest integer with $2^{J+1}+7\le K/4$. For $y\in B(x,\frac R4)$ let $Q_0(y),Q_1(y),\dots$ be the path of Step 5; it is defined, and $p(Q_i(y))\in B(x,\frac R2)$, for $i\le2^{J+1}$. For $4\le j\le J$ put
  $\Delta_j(y)=\ell(Q_{2^{j+1}}(y))-\ell(Q_{2^j}(y))>0$. Then $\sum_j\Delta_j(y)\le H$. By (7.5), $\sum_{2^j\le i<2^{j+1}}\frac{c_0}{4\mathsf a_{Q_i}}\le\Delta_j(y)$, so at least $2^{j-1}$ of these $2^j$ distinct cells have
  $\mathsf a_{Q_i}\ge\frac{c_02^j}{8\Delta_j(y)}$, and their points $p(Q_i)$ lie in $B(y,3\cdot2^j\lambda^{-1/2})$.
- *Averaging over starting points.* Let $Y$ be a maximal $\lambda^{-1/2}$-separated subset of $B(x,\frac R4)$, so $|Y|\ge c(g)K^2$, and $\bar\Delta_j=|Y|^{-1}\sum_{y\in Y}\Delta_j(y)$; then $\sum_j\bar\Delta_j\le H$. For each $j$ at least half of the $y\in Y$ have
  $\Delta_j(y)\le2\bar\Delta_j$. Among them choose a maximal subset with pairwise distances $\ge6\cdot2^j\lambda^{-1/2}$; it has at least $c(g)K^24^{-j}$ elements, and the discs $B(y,3\cdot2^j\lambda^{-1/2})$ about them are disjoint. Hence at least
  $n_j:=c_1(g)K^22^{-j}$ cells $Q\in\mathcal Q$ satisfy $\mathsf a_Q\ge\tau_j:=\frac{c_02^j}{16\bar\Delta_j}$.
- *Rearrangement.* Let $a^*(r)$, $r>0$, be the decreasing rearrangement of $(\mathsf a_Q)_{Q\in\mathcal Q}$. Then $a^*\ge\tau_j$ on $(0,n_j]$, and the intervals $(\frac12n_j,n_j]=(n_{j+1},n_j]$ are disjoint. So
$$\sum_{Q\in\mathcal Q}\mathsf a_Q\ \ge\ \sum_{j=4}^J\frac{n_j}2\,\tau_j\ =\ \frac{c_0c_1}{32}\,K^2\sum_{j=4}^J\frac1{\bar\Delta_j}\ \ge\ \frac{c_0c_1}{32}\,K^2\,\frac{(J-3)^2}H\ \ge\ c(g)\,\frac{K^2(\log K)^2}{\log\lambda},$$
  by Cauchy–Schwarz, and (7.6) finishes the proof. $\square$

The gain comes from the fact that one path has to pay for all scales out of the same budget $H$. For the abstract cell problem (a forest of arrows on an $N\times N$ grid with $\sum1/\mathsf a\le H$ on every path) the order $N^2(\log N)^2/H$ is attained by a
dyadic tree whose trunks of length $s$ have $\mathsf a\approx s\log N/H$; numerically $H\sum\mathsf a/(N^2\log^2N)$ falls from $1.95$ to $1.19$ for $N=8,\dots,1024$ (`cells_tree.py`). So counting alone gives nothing better than $\log^2$, and $(\log K)^2/\log\lambda$ is a
natural guess for the true order. If R1 is confirmed, replace $\log\min$ by $\log^2\min$ in item (F), $\log^+c$ by $(\log^+c)^2$ in (G), $e^{C/b}$ by $e^{\sqrt{C/b}}$ in (G), and $c\log K$ by $c(\log K)^2$ in "Still open".

**R2.** In Theorem 3 the Donnelly–Fefferman bound can be weakened to $\log\beta\le C\log\lambda$. In Theorem 4 the same is true, since only $\ell\le C\log\lambda$ is used.

**R3 (N082 sheet).** Yes, one sentence should change, because the sheet presents the removal of $\sqrt{\log\log\lambda}$ as the consequence of an affirmative answer. Suggested addition at the end of the paragraph "Still open" (and "would also remove" instead of
"would already remove" in the header line): "The factor $\sqrt{\log\log\lambda}$ has since been removed without any map $h$, by the similarity principle for $\varphi u+iv/\varphi$ (problem N081); (Q2-int) and (Q2-Lip) remain open as questions about the factorization itself."
In "Consequence of a positive answer" one may add "(N081 has meanwhile been settled in another way)". The verified results (1)–(5) on that sheet are not affected.

## 9. Literature check

**Why NPS did not see this.** NPS follow Nadirashvili (1991): a quasiconformal map carries $\{F>0\}$ exactly onto $\{U>0\}$, $U$ harmonic, so that the half-plane theorem (NPS Theorem 2.3) suffices. The similarity principle leaves the plane
unchanged but rotates the phase by up to $\frac12$, and then the half-plane theorem is not enough; one needs the theorem for a sector of opening less than $\pi$. That version was posted by Nazarov and Sodin in October 2004, four months after version 2
of NPS, in a paper on entire functions that does not discuss eigenfunctions. The other ingredient, $\bar\partial\log\varphi$ with a gradient bound for $\varphi$, is standard but is not in NPS (their Lemma 3.3 has no gradient bound). So the short proof is
plausible as an overlooked combination, and it is correct.

**Read.** NPS and NS04 in full; Kenig–Silvestre–Wang (arXiv:1404.2496) §2; Logunov–Malinnikova–Nadirashvili–Nazarov (arXiv:2007.07034), the section on quasiconformal maps; Logunov–Malinnikova (arXiv:1908.01639) §§2–3; Muirhead–Wigman
(arXiv:2604.22567v2), introduction and acknowledgements; Kukavica–Xu (arXiv:2611.33801), introduction and outline; Z. Wang (arXiv:2609.11444), introduction.

**Searched (21 December 2026).** OpenAlex, works citing NPS: 52 records, all titles read. arXiv API: 31 queries, among them "similarity principle" with eigenfunctions, nodal, planar, elliptic, Landis; "generalized analytic functions", "pseudoanalytic",
"Vekua equation", "Bers–Vekua" with nodal or eigenfunctions; "local asymmetry", "quasi-symmetry", "sign distribution", "sign and area" with eigenfunctions; Yau's conjecture on surfaces; the authors Logunov–Nazarov. Six web searches (removal of the double
logarithm; quasi-symmetry on smooth surfaces; the similarity principle and nodal sets; the scale question of NPS §7.2). zbMATH Open and a second citation index were tried, but almost all requests timed out, so nothing is claimed from them.

**Findings.**
- *Similarity principle for $\operatorname{div}(\varphi^2\nabla u)=0$:* KNOWN. Bers 1953, Vekua 1962; in exactly this form (up to division by $\varphi$) Kenig–Silvestre–Wang 2015, §2, for Landis' conjecture; no statement about signs or areas there.
- *Sector theorem (Lemmas 4–6, Theorem 1 with $\varphi\equiv1$):* KNOWN. NS04, Theorem 1.5 and its Main Lemma; NPS §2 for the half-plane.
- *Theorem 1 for $\varphi\not\equiv1$, Theorems 2 and 3:* NEW AS FAR AS WE CAN TELL. All later sources that quote the asymmetry theorem quote it with the double logarithm: Mangoubi (2008), the 2018 review, §3.7 ("The extra factor of $\log\log\lambda$ is the price
  payed for using quasiconformal mappings"), Muirhead–Wigman ("sharp up to the factor $\sqrt{\log\log\lambda_j}$").
- *Theorem 4 and Corollary 5:* NEW AS FAR AS WE CAN TELL. No paper was found on the scale question of NPS §7.2 except Muirhead–Wigman (random eigenfunctions) and this project's own item (D).
- *Not seen:* the paper of Logunov and Nazarov cited as "to appear" by Muirhead–Wigman. According to them it extends quasi-symmetry at a fixed scale to smooth closed surfaces, which is a different statement.
- *Related, no overlap and no conflict:* Wang's preprint (harmonic functions, dimension $n\ge3$; it says that nothing is asserted for variable coefficients); two unrefereed 2026 preprints that claim the upper bound in Yau's conjecture on smooth surfaces,
  closed and with boundary (they bound the average doubling exponent at the wavelength scale; the text of the first and the abstract of the second contain no asymmetry statement and no use of the similarity principle); Kukavica–Xu (see §6, item 7).

## 10. Files of this audit

`code_audit_A/`: `constants.py` (every constant and radius), `extremal_phi.py` (§§3 and 5 for $\varphi=e^{x/2}$), `growth_step.py` (model for (7.1)–(7.2)), `cells_tree.py` (abstract counting problem), their outputs `out_*.txt`, and the two sheet patches
`n081_sheet.diff` and `n083_sheet.diff`. The patches were made against the current sheets, apply with `patch -p1` from the repository root, and the patched sheets compile (5 pages each) without undefined references and without overfull boxes; tested on a copy.
They state "verified", so they should be applied only after the blind reconstruction has also succeeded.
