Curated by Paata Ivanisvili

# Hostile audit A — target `bandlimited-upper-tail` (N095(b): the upper tail for the band-limited ensembles on $\mathbb S^m$ and $\mathbb T^m$)

**Audited file:** `targets/bandlimited-upper-tail/constructor_A.md`, md5 `d018b14e4decde1e2e9014baf87298d5`, 502 lines (checked 12:33 PT, unchanged at the end), and `code_A/` (rerun, output identical).
**Audit:** 2026-12-21, 12:33–12:57 PT. All times PT. Numbering "§", "Lemma" etc. without a label refers to the audited file.
**Read:** `targets/ROLES.md`, `AUDIT.md` of this target; in full [TU], [KU] (both version 2, with their `AUDIT.md`); [KL] §§6, 8–10; [BV] §§1.1–1.3, 2.2–2.5 and its `AUDIT.md`; [BL] §§1.2–2, 11, 12.1 and its `AUDIT.md`; [CB] only through what [KU] quotes (its Lemma H is the case $a=\frac12$ of [KU] Lemma H$_a$, whose proof I read; Jensen's formula and the discretization step were redone); the N095 sheet (md5 `64b907cdb3c24497d3d75b40a71531dd`, 996 lines) and the parts of the N094 sheet on item (7). **Not opened:** `blind_statements_A.md`, `blind_reconstruction_A.md`, `code_blind_A/`. No git write command was used.

## 1. Verdict

**VALID WITH FIXES.** I found no gap in the mathematics. Theorem B$_T$ and Theorems A$_S$/B$_S$ ($m=2$ and $m\ge3$), both speeds, the two-sided forms and the statements on nodal domains are correct as proved. All required fixes (F1–F6) are in the **proposed sheet text** of §17; the exact replacement text is in §8 below, and `code_audit_A/sheet_item24.diff` contains it as one patch that applies to the current sheet and compiles.

| Fix | Grade | What |
|---|---|---|
| F1 | must fix (credit) | §17 claims as new the "kernel bounds uniform up to the antipode". They are a published theorem: Narcowich–Petrushev–Ward, SIAM J. Math. Anal. 38 (2006), Theorem 3.5 ($0\le\theta\le\pi$). The credit also omits item (14), from which the smooth split with a shell and the tube integral are taken. |
| F2 | must fix (accuracy) | "this gives the Chernoff bounds for complex suprema used in (10)": item (10) uses Borell–TIS bounds ([KU] Lemma N (N2)). The Chernoff bounds are those of (14) and *replace* the bounds of (10). |
| F3 | must fix (accuracy) | "with its invariant measure" does not define the measure. There are many $O(m+1)$-invariant measures on the complexified sphere; the canonical $SO(m+1,\mathbb C)$-invariant one differs from the one used when $m\ge3$. The stated constant $e^{2\beta}\omega_m\beta^mT^{-m}$ is for $d\mathrm{vol}(x)\,db$. |
| F4 | must fix (accuracy) | "the shell has variance at most $4m\omega/(1-\alpha^m)$" holds only for the variance relative to $f_T$ and only up to $o(1)$ as $T\to\infty$ (Lemmas S(f), S$_S$(d) are limsup statements; likewise "shell of small variance" on $\mathbb S^m$ means small relative to $f_T$, whose variance is $\asymp T^m$). At fixed $T$ it is false: on $\mathbb T^2$ with $\alpha=\frac12$, $T=1$, the band is $\{|k|=1\}$ and the shell is the whole field. |
| F5 | must fix (scope) | The item title and "Still open" say "flat tori". Only $\mathbb R^m/2\pi\mathbb Z^m$ is treated. |
| F6 | must fix (consistency) | §17 does not update the sheet's header summary (lines 37–63) and the "Answer" box (lines 134–153), which summarize the results on part (b). The header does not mention the lower tail (19) either; S5 adds both. |

Wording corrections to the report itself (W1–W5, none affects a proof) are in §7.

## 2. Claim by claim

| Claim | Verdict | How checked |
|---|---|---|
| Theorem B$_T$, $N$ at speed $L$ (every $m\ge2$, $0<\alpha<1$) | VALID | Every section of [TU] reread with $\Lambda=A_\alpha$; the five changed steps re-derived (§3.1) |
| Theorem B$_T$, $N^{\ge\delta}$ at speed $L^{m/(m-1)}$ | VALID | Same; faces use only sub-vectors of $(F,\nabla F)$ |
| (AT$_{\mathbb C}$), (G), Lemma 3.5 | VALID | (G) re-proved from Laplace's integral; Jacobian and imaginary part checked numerically |
| Lemma K$_S$, Lemma S$_S$ | VALID | [BV] Lemma 2.5 reread; every estimate of S$_S$(b)–(d) redone; numerics up to the antipode |
| Lemma 5.1, Lemma Q$_S$, Corollaries Q4$_S$, Q5$_S$ | VALID | Second proof of the diagonal form without Schur's lemma (§3.3); quadrature on $\mathbb S^2$, $\mathbb S^3$ |
| Lemma D$_S$, §7, Propositions E$_S$, J$_S$ | VALID | Constants and separations redone; $\lambda_{\min}$ computed with exact antipodal pairs |
| Theorem A$_S$/B$_S$, $m=2$: $N$ at speed $T$ | VALID | Assembly (10.1$_S$), (E1)–(E7) and the parameter order redone |
| Theorem B$_S$, $m=2$: $N^{\ge\delta}$ at speed $T^2$ | VALID | (E3) replaced by exponential moments; measurability argument correct |
| Theorems A$_S$/B$_S$, $m\ge3$: speeds $T$ and $T^{m/(m-1)}$ | VALID | Every item of [KU] 12.1–12.8 compared; (12.1$_S$)–(12.4$_S$), (E1$_k$), (s1$_m$), (s1$'_m$) recomputed |
| Two-sided forms with (19) | VALID | [BL] Theorem 3(a): speed $D_T\asymp T^m\ge cT$ |
| Nodal domains: $\Omega=N+1$ on $\mathbb S^m$; $N+1-m\le\Omega\le N+1$ on $\mathbb T^m$ (a.s.) | VALID | [BL] Lemma 12.1; on $\mathbb T^m$ even $\Omega\in\{N,N+1\}$ (O2) |
| Remark 13.1 (full speed for $m\ge3$) | VALID as a conditional statement | Lemma U$_S^{(k)}$ is open and tagged so |
| Literature: NEW AS FAR AS WE CAN TELL | CONFIRMED for the theorems; credit needs F1 | §5 |
| Sheet text of §17 | needs F1–F6 | §8 |

## 3. Line-by-line check

### 3.1 Part I (annulus on $\mathbb T^m$)
Where [TU] uses the shape of the band, and what replaces it:
- *Dimension.* The cube-counting bound (1.1$_\alpha$) is correct and gives $V_L/D\le A_{m,\alpha}$ only for $L\ge L_1$. This is carried consistently: every "for all $L\ge1$" of [TU] that uses $A_m$ becomes "for $L\ge L_1$", and $L<L_0$ is absorbed into $C$. The restriction $\Lambda_L\ne\varnothing$ is needed (for $\alpha=0.99$, $L=1.5$, $m=2$ the band is empty) and is stated.
- *NS16.* $(\rho1)$–$(\rho3)$ are clear; $(\rho4)$ from the sphere $\{|\lambda|=1/2\pi\}$ in the support. Gradient covariance: $\frac1m|A_\alpha|^{-1}\int|\xi|^2=\frac{1-\alpha^{m+2}}{(m+2)(1-\alpha^m)}$, as stated. Riemann sums converge uniformly on compacts of $\mathbb C^m$ since $\partial A_\alpha$ is null. A limit along every sequence $L_n\to\infty$ is a limit.
- *Split.* $\psi_\omega$ is smooth because it vanishes near $0$; $\psi_\omega(k/L)\ne0$ forces $k\in\Lambda_L$, so S(c) is exact in law for every $L$. Lemma S(a), (b), (d), (e), (g) use only that $q_\omega$ is Schwartz.
- *Shell.* The four-ball count gives $\big((\alpha+2\omega)^m-\alpha^m+1-(1-2\omega)^m\big)/(1-\alpha^m)\le4m\omega/(1-\alpha^m)$ in the limit. Correct (limsup only, see F4).
- *Tube form.* Parseval in $x$ and $|k/L|_\infty\le1$: any frequency set in the unit ball will do.
- *Lemma D, Lemma B.* $\Sigma_\infty>0$ because $\psi_*=1$ on an open shell. $\Lambda_L$ spans $\mathbb R^m$ by $k-\sigma_lk=2k_le_l$ and permutations; this replaces $\pm e_l\in\Lambda_L$ and makes every sub-vector $(F,\nabla_PF)$ nondegenerate.
- *Faces.* The restriction of $F$ to a coordinate subtorus has a projected spectrum with multiplicities. It never enters: densities on faces are densities of sub-vectors (Cauchy interlacing), and suprema on faces are bounded by suprema on polydiscs of $\mathbb C^m$.
- *Not needed:* Lemma G and Remark 6.2 of [TU].

### 3.2 §3
$\sum_{\ell\le L}d_\ell=\binom{L+m}m+\binom{L+m-1}m$, $\ell\le\tau_\ell\le\ell+m$, and $D_T/V_T\to(2\pi)^{-m}|A_\alpha|<1$ are correct. On $z\cdot z=1$, $z\cdot\bar z=|a|^2+|b|^2=1+2|b|^2$. (AT$_{\mathbb C}$) follows by uniqueness on the maximal totally real set $\mathbb S^m\times\mathbb S^m$.
**(G).** The report's proof is right: in (18.5.11) all coefficients $\frac{(\lambda)_j(\lambda)_{\ell-j}}{j!(\ell-j)!}$ are positive for $\lambda=\frac{m-1}2>0$, the identity is polynomial, and $\cosh((\ell-2j)\sigma)\le\cosh(\ell\sigma)$. *Second proof:* for $\lambda>0$ (DLMF (18.10.4) with $\alpha=\lambda-\frac12$), $G_\ell(\cosh\sigma)=c_\lambda\int_0^\pi(\cosh\sigma+\sinh\sigma\cos\phi)^\ell(\sin\phi)^{2\lambda-1}d\phi$ with total mass one, and the integrand is at most $e^{\ell|\sigma|}$. So $G_\ell(z\cdot\bar z)\le e^{2\ell\operatorname{arcsinh}|b|}\le e^{2\ell|b|}$, for every $\ell\ge0$ and every $m\ge2$.
**Lemma 3.5.** At $\eta=0$ the differential of $\Theta\circ\kappa_0$ is block diagonal with blocks $I$ and $E^{\mathsf T}Dg$, so $J=J_g^2$ there; compactness gives $c_J'$. Statement (c) has the powers of $T$ on the correct side: $\kappa^*\mu=T^{-2m}J\,dA$.

### 3.3 §5 (the tube form)
Invariance of $\mu$ and $U_\beta$ under $O(m+1)$: $\Theta$ intertwines $z\mapsto Rz$ with $(x,b)\mapsto(Rx,Rb)$. Lemma 5.1 is correct: the exponents at $t=1$ are $0$ and $1-\frac m2\le0$, with a logarithm for $m=2$, so the bounded zonal solution is unique. Schur's lemma is applied to the operator $A$ with $\mathfrak B(Y,Y')=\langle AY,Y'\rangle$, which commutes with the unitary action; this is legitimate for a sesquilinear form.
**Second proof, without irreducibility.** Let $Y\in H_\ell$, $Y'\in H_{\ell'}$ be real and $k(x,y)=\int_{SO(m+1)}Y(Rx)Y'(Ry)\,dR$. It depends on $x\cdot y$ only, lies in $H_\ell$ as a function of $x$ and in $H_{\ell'}$ as a function of $y$. By uniqueness of the zonal harmonic, $k=c\,G_\ell(x\cdot y)=c'G_{\ell'}(x\cdot y)$. So $k=0$ if $\ell\ne\ell'$, and for $\ell=\ell'$ the value at $x=y$ gives $k=|\mathbb S^m|^{-1}\langle Y,Y'\rangle G_\ell(x\cdot y)$. Extend to complex points, take $x=z$, $y=\bar z$, and integrate over $U$ with the invariant measure:
$$\int_UY\,\overline{Y'}\,d\mu=\delta_{\ell\ell'}\,\beta_\ell\,\langle Y,Y'\rangle,\qquad\beta_\ell=|\mathbb S^m|^{-1}\int_UG_\ell(z\cdot\bar z)\,d\mu .$$
This is the diagonal form with the entry given by the report's trace identity. It covers $\ell=0$ and all small degrees, hence $\alpha=0$.
**Size.** $\Phi_{U_{\beta/T}}=\sum_\ell T^{2m}s_\ell\beta_\ell\sum_k\zeta_{\ell,k}^2$ with $T^{2m}s_\ell\beta_\ell\le b=T^ms_{\max}e^{2\beta}\omega_m\beta^m\le A_Se^{2\beta}\omega_m\beta^m=O(1)$. There are about $T$ degrees of multiplicity $d_\ell\asymp T^{m-1}$, so $\operatorname{tr}\asymp T^m$ for the whole tube, and $\operatorname{tr}B_U=\mathbb E\Phi_U$ is of the order of the number of cells for a union of cell tubes. At fixed $\theta\le1/(4b)$ the exponent has the order claimed. For $U\subset U_{\beta/T}$, $0\preceq B_U\preceq B_{U_{\beta/T}}$ gives eigenvalues in $[0,b]$.
**Q4$_S$, Q5$_S$.** Constants recomputed: the mean is $c_J't_*^2/8$; the images of $D(0,\rho+1)$ have projections within $(\pi+1)\sqrt m(\rho+1)/T$ of the centres, so $D_Q$ separates them; $\beta=2\sqrt m(\rho+1)$, $\beta_5=4\sqrt m$; the two provisos give the stated exponents.

### 3.4 §4 (the split)
- *Kernel up to the antipode.* In [BV] Lemma 2.5 the multiplier is split at Fourier frequency $S=Td/2$. The part with $\hat g_1$ in $[-S,S]$ has kernel supported in $\{d\le S/T\}$, half the distance, so only times $\le d/2\le\pi/2$ occur; the rest is $O(S^{-N})$ in the weighted sup norm, uniformly. No statement about geodesics is used, so the antipode is not special. The audits of [BV] confirm this lemma. For $\alpha=0$ the profile vanishes near $0$ and is still even and smooth.
- *(b)* $\chi_\rho(x,y)\ne0$ gives chordal distance $<2\rho/T$, geodesic distance $<\pi\rho/T$. Independence at distance $>2\pi\rho/T$ is exact.
- *(c)* $\partial_u$ of $T^2|\psi(u)-z|^2/\rho^2$ is at most $2T|\psi(u)-z|/\rho^2\le4/\rho$ on the support of $\chi_1'$ (use $\partial_i\psi\perp\psi$); higher derivatives are $O(\rho^{-2})$. With $N=m+2$: $\operatorname{Var}\partial^\beta G_\rho\le C\rho^{-m-4}$ and $|\operatorname{Cov}|\le C(1+Td)^{-m-2}$. Correct, uniformly in $\rho\ge1$.
- *(d)* as in Part I.
- **No hidden decay of the sharp kernel.** I listed every use of a covariance in §§6–13: (i) off-diagonal blocks in Lemma D$_S$ — only the bulk of the fixed split $\omega_\alpha$; (ii) (E6) — only $G_\rho$; (iii) independence — $F_\rho$, exact; (iv) the shell — only Corollary Q5$_S$; (v) the field $F$ itself (Q4$_S$, E$_S$, J$_S$, 9.7$_S$) — only (Q3) and Lemma D$_S$. The polynomially decaying kernel of $f_T$ is never summed.

### 3.5 §§6–9
- *Lemma D$_S$.* $\operatorname{Cov}(F_b^*,\nabla F_b^*)=\frac12\nabla\operatorname{Var}=0$; the gradient block is $v_1I$ by $O(m)$-invariance, $mv_1=D_T^{-1}\sum d_\ell\varphi_*^2\lambda_\ell/T^2$. Limits positive. In charts with $|u|\le T/2$ the singular values are in $[\frac45,1]$, so $\lambda_{\min}\ge\frac{16}{25}\lambda_*$. Lemma P$_S$: the volume comparison and the dyadic sum are right, and nearly antipodal pairs are included.
- *One-cell estimates (§7).* (7.1) is Cauchy's formula on unit polydiscs with $|\operatorname{Im}w|\le\sqrt m$ and (Q1). Lemma B$_S$ is the net argument of [KL] 10.2 with density bound $(\pi\lambda_*)^{-(m+1)/2}$, uniform in $T$ and in the chart; its almost sure part needs only that $I_T$ contains some $\ell\ge1$, and on great subspheres only sub-vectors $(F,\nabla_\Sigma F)$. Lemma R$_S$ is Morrey's inequality with S$_S$(c). The thresholds $T_Q(\cdot)$ keep every polydisc used inside $W_T$; I checked each of them.
- *E$_S$.* Zeros on an arc have $|t|\le T\tan(1/2T)\le0.55$; Jensen with radius 2; $D(0,3)$; overlap $A(1+C_3)^{m+1}$; colour classes for the second factor. Correct.
- *J$_S$.* $P_{c,O}$ is holomorphic on $|w|<T$, not entire; $T_Q(\rho_J)$ guarantees $D(0,\rho_J+1)\subset W_T$, which is all that the Taylor step needs. Separation: $D_J-2(R+1)\ge D_*$.
- *Cells.* All $2(m+1)$ faces, $|J|=2(m+1)K^m$, $\sum\operatorname{vol}_T(C_j)=V_T$; packing by volumes in the geodesic distance. The factor 2 and the antipodal identification of [KU] are removed consistently in (9.1$_S$), (10.1$_S$), (12.1$_S$).
- *(9.3$_S$), (9.6$_S$).* [KL] 9.1 with thresholds $2\mu$ and $\mu$; correct.
- *Means.* $\mathbb E\tilde X_j\le\mathbb EN(F;\operatorname{int}C_j)+\eta v_{\min}$ and $\sum_J\mathbb EN(F;\operatorname{int}C_j)\le\mathbb EN(F)$, with the global mean from [BL] Proposition I. No local limit is used.
- *Lemma 9.8$_S$.* Four exponents recomputed; in (E6) the exponent $m+2$ beats the packing exponent $m$ by 2, so the row sum converges.

### 3.6 §§10–13
- *Order of parameters.* $s$ (from $\theta_{\rm E},C_{\rm E},C_0,C_{\rm fr}$, functions of $m,\alpha$) → $D_J,C_J,P_1$ → $M,\bar\delta$ → $\mu$ → $\omega$ → $\rho$ → $P$, $T_0$. The constants $\lambda_*,D_*,T_*,\theta_\beta,\theta_{\rm E},C_{\rm E},D_J,C_J,\mu_c,\mu_*$ belong to the law of $F$ and do not depend on $\omega$ or $\rho$. No circularity.
- *Budget.* $(\nu_\alpha+\eta)V+2\eta V+\eta V+\eta V+\eta V=(\nu_\alpha+6\eta)V$ with $\eta=\varepsilon/7$, for $m=2$ and for $m\ge3$.
- *Speeds.* Only (E3) is slower than $e^{-c|J|}$ for $m=2$. For $m\ge3$: (E1$_k$) at $|J|^{1/k}$, (E3) at $|J|^{1/m}\asymp T$; for $N^{\ge\delta}$ the slowest are (E1$_{m-1}$) and the $\delta$-tails at $|J|^{1/(m-1)}\asymp T^{m/(m-1)}$. So $s_m=m/(m-1)$.
- *Large components, $m=2$.* The $\delta$-arcs form one admissible family with a constant depending on $s,\delta$; the expansion over subsets is right.
- *Measurability.* Upper semicontinuity of $N^{\ge\delta}$ on the open full-measure set where $0$ is a regular value: correct (components move by normal graphs, diameters converge).
- *Part III.* (12.3$_S$): $\sigma y_i(u/T)=\psi_{\sigma c',\sigma O'}(\Theta(u))$ is right since $x\mapsto-x$ is an isometry. (12.4$_S$): two centres within $t/T$ of $x$ are within $2(1+m)t$ in chart coordinates. $A_1=(\frac32)^mA_{\mathcal G}$ includes the fix F2 of the [KU] audit. The geometric-mean step and $\kappa'^{1/k}\ge(\kappa/(n_h(m-1)!))^{1/(m-1)}$ hold.
- *Small $T$.* If $I_T=\{0\}$ then $f_T$ is a nonzero constant a.s., $N=0$, $\Omega=1$; consistent.

## 4. Attempts to refute the theorem
A counterexample needs an event of probability $e^{-o(T)}$ on which $N(f_T)\ge(\nu_\alpha\mathrm{vol}+\varepsilon)T^m$.
- *Many tiny components in few cells.* If $n$ cells of size $1/T$ share $\varepsilon T^m$ extra components, Proposition J$_S$ bounds the probability, for given separated cells and equal shares, by $\exp(-c\,n(\varepsilon T^m/n)^{1/m})=\exp(-c\varepsilon^{1/m}n^{1-1/m}T)$ (Lemma H$_{1/m}$ handles the choice of the cells and unequal shares). The cheapest choice is $n=1$, at cost $T$. This is where the speed of the theorem comes from. A great circle's worth of cells ($n\asymp T$) costs $T^{2-1/m}$.
- *Low-degree coefficients ($\alpha=0$).* A large constant or low-degree part acts as a level. To change the level by $\ell$ standard deviations on a fixed proportion of $\mathbb S^m$ the coefficient vector must move by $\asymp\ell\sqrt{D_T}$, at cost $e^{-c\ell^2T^m}$; a very large constant removes components.
- *Spikes.* Moving $f_T$ along a reproducing kernel changes $O(1)$ cells per unit of cost.
- *Sharp band at the antipode.* The normalized kernel there is only $O(1/T)$; this affects nothing by the list in §3.4.
No event cheaper than $e^{-cT}$ was found. This agrees with (10) and (14): [KU] Remark 10.2 and [TU] §12.3 find the same bottleneck and leave the optimal speed open. In fact one cell with $\kappa$ components costs more than $e^{-c\kappa^{1/m}}$, see O1.

## 5. Literature
**At the source.** NS16 §1.6.3 (TeX): quotation exact. Sodin 2016, Question 7 (author's PDF, §4.3): "Is it possible to extend the exponential concentration result to random functions that do not solve the Helmholtz equation?", with "The principal obstacle are small nodal domains". Muirhead–Wigman (TeX and journal version): Theorem 1.4 ($t>0$, area of the giant, $e^{-c\ell^{p-\delta}}$) and Theorem 1.5 ($t\ne0$, $e^{-c\ell^{4p/3}}$), on $\mathbb S^2$ only; §3.3 with Propositions 3.9 and 3.11, $q_1\le c\,\ell^{-1}r^{-1}$. McAuley v2 (25 Feb 2026): Corollary 2.5 needs covariance decay faster than every power (and, for level sets, the arm-decay or planar hypotheses of Theorem 2.4); the numbering is that of v2. The limit covariance decays like $|x|^{-(m+1)/2}$.
**Searches (12:37–12:45).** Twelve preprint-server queries (nodal with band-limited, exponential concentration, upper tail, large deviations, overcrowding, component count, spherical deviation), three web searches, and all works since June 2024 citing NS16, Muirhead–Wigman, Lakshmi Priya, Sarnak–Wigman, Beliaev–Wigman, Beliaev–Muirhead–Wigman, Beliaev–McAuley–Muirhead. Exponential bounds appear only for eigenfunctions (NS09, Rozenshein, Lakshmi Priya). **Nothing in print implies B$_T$ or B$_S$.** Verdict NEW AS FAR AS WE CAN TELL confirmed.
**Missed by the report (F1).** Narcowich–Petrushev–Ward, *Localized tight frames on spheres*, Theorem 3.5: for even $\kappa\in C^k$, $k\ge\max(2,n-1)$, with symbol-type decay (compact support suffices), the kernel of $\kappa\big(\epsilon(\frac{(n-1)^2}4-\Delta)^{1/2}\big)$ on $\mathbb S^n$ satisfies $|K_\epsilon(\cos\theta)|\le\beta\,\epsilon^{-n}/(1+(\theta/\epsilon)^k)$ for $0\le\theta\le\pi$. This is Lemma K$_S$ without derivatives, for the operator $A$ of Remark 4.0. Also relevant: invariant $L^2$ norms of holomorphic functions on the complexified sphere are the subject of the Segal–Bargmann transform on spheres (Hall–Mitchell, Theorem 5 of the arXiv version); the diagonality in Lemma Q$_S$ is of that classical kind, its use for suprema of random fields is new as far as I can tell.
**Bibliography entries of §17.** All confirmed: Sod16 (table of contents of PSPUM 91: Sodin 395, next article 423; university research portal: 395–422, editors Sidoravicius and Smirnov); CGT82 (registration record: J. Differential Geom. 17, no. 1, 15–53, DOI as given); SW71 (registration record; Chapter IV, pp. 133–176); DLMF (site: Version 1.2.9, release date 2026-12-15; (18.5.11) as quoted). Added by me and confirmed at the publisher record and in the text: NPW06, HM02.

## 6. Numerics (evidence only; `code_audit_A/`, at most 2 threads, `nice -n 10`)
- `check_tube_form.py`: the form $\int_{|\operatorname{Im}z|\le\tau}Y\overline{Y'}d\mu$ by quadrature on $\mathbb S^2$ ($\ell\le6$, $\tau=0.3,1$) and $\mathbb S^3$ ($\ell\le4$, $\tau=0.5$). Off-diagonal entries $\le10^{-12}$; entries constant on each degree and equal to the trace formula to 10 digits; below the bound $e^{2\ell\tau}\omega_m\tau^m$.
- `check_split_and_charts.py`: $|\operatorname{Im}\kappa_0|\le1.002|\eta|$ and $|J/J_g^2-1|\le0.014$ for $|\eta|\le\frac1{16}$; the normalized smooth kernel at the antipode falls from $9\cdot10^{-4}$ ($T=60$) to $4\cdot10^{-9}$ ($T=480$) on $\mathbb S^2$ and from $10^{-3}$ to $3\cdot10^{-11}$ on $\mathbb S^3$, its derivative likewise, while the sharp kernel is of order $1/T$; $\operatorname{Var}G_\rho$ does not depend on $T$ and falls quickly in $\rho$; shell variances at finite $T$.
- `check_density_and_domains.py`: on $\mathbb S^2$ with up to 240 points in exact antipodal pairs, $\lambda_{\min}$ of the joint covariance of $(F,T^{-1}\nabla F)$ stays positive for separation $\ge12/T$ ($\alpha=0,0.5$; for $\alpha=0.9$ from $24/T$, as expected since $\lambda_*,D_*$ depend on $\alpha$), and the sharp field always dominates the bulk. On $\mathbb T^2$, 300 samples: $\Omega-N\in\{0,1\}$.

## 7. Issues, graded
**Fatal:** none. **Must fix:** F1–F6 (table in §1, text in §8). **Wording, in the report** (recommended for a version 2; no proof changes):
- **W1 (§5, last paragraph after (Q3)).** The last sentence is not accurate: (E6) does not use the tube form, and with the cruder bound the constants of Q4$_S$, E$_S$, J$_S$ and 9.7$_S$ would not be uniform in $T$. Replace "The diagonality needs the full Schur argument: … of Theorem B$_S$ to $T$." by: "Only the largest eigenvalue of $B_{U_{\beta/T}}$ matters. The cruder bound $\max_{\|Y\|=1}\int|Y|^2\le\int\sum_k|Y_{\ell,k}|^2$ loses a factor $d_\ell\asymp T^{m-1}$ in it; then $\theta_\beta$ would be of order $T^{-(m-1)}$, and the constants in Corollaries Q4$_S$, Q5$_S$, Propositions E$_S$, J$_S$ and Lemma 9.7$_S$ would not be uniform in $T$." In §16, item 1, replace "without (c) the speed drops by the factor $d_\ell\asymp T^{m-1}$" by "without (c) the trace bound loses the factor $d_\ell\asymp T^{m-1}$ in $\theta_\beta$".
- **W2 (notation).** $S_j$ denotes both the count $N(F_j;K_j^{+2})$ (9.1, (9.3$_S$), (E3)) and the shell in the chart (Corollary Q5$_S$, (9.5$_S$), (ω1), (ω2), "Means" in §10). Write $S^{[j]}:=S\circ\psi_j$ for the shell. Similarly $T_1(m,\alpha)$ of (3.1) and $T_1(\eta)$ of (T1): write $T_{\rm mean}(\eta)$ for the latter.
- **W3 (statements).** In the boxed Theorems A$_S$, B$_S$ replace "for all $T\ge1$" by "for all $T\ge1$ with $I_T\ne\varnothing$" (now only in 3.1).
- **W4 (§4, Lemma K$_S$; §14).** After "from [BV] Lemma 2.5" add "(without derivatives, and for $((\frac{m-1}2)^2-\Delta)^{1/2}$, this is Narcowich–Petrushev–Ward, SIAM J. Math. Anal. 38 (2006), Theorem 3.5)"; in the verdict on Theorem B$_S$ replace "with kernel bounds uniform up to the antipode (Lemma K$_S$, from N094 item (7))" by "(its kernel bounds, uniform up to the antipode, are known)".
- **W5 (§16, item 1).** "For $m=1$ the argument fails" concerns $SO(2)$ only; the form is $O(m+1)$-invariant and $H_\ell^{\mathbb C}$ is irreducible for $O(2)$. Harmless; delete the sentence or say so.

## 8. Sheet corrections (exact text)
Line numbers refer to `problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex`, md5 `64b907cdb3c24497d3d75b40a71531dd`, 996 lines. The new item is numbered (24), the next free number. All eight changes together are in `code_audit_A/sheet_item24.diff` (`git apply --check` passes; the patched copy compiles without undefined references or new overfull lines; 28 pages). `code_audit_A/make_sheet_patch.py` regenerates it and stops if an anchor has moved. Compared with §17: F1 in S3 and S8, F2–F4 in S2, F5 in S1 and S4, F6 in S5 and S6; also "geodesic diameter", $\lambda=\frac{m-1}2$ defined, Muirhead–Wigman restricted to $\mathbb S^2$.

**S1. New item.** Insert after line 444, before `\end{itemize}` (line 445):
```latex
\item[(24)] \emph{Part (b): the upper tail for band-limited ensembles on the round spheres and on $\R^m/2\pi\Z^m$.} Let $m\ge2$, let
$(M,g)$ be the unit sphere $\mathbb S^m$ with its round metric or the flat torus $\mathbb T^m=\R^m/2\pi\Z^m$, let $V=0$, and let $f_T$ and
$\nu_\alpha$ be as in (19), with $0\le\alpha<1$ on $\mathbb S^m$ and $0<\alpha<1$ on $\mathbb T^m$ (for $\alpha=0$ the torus ensemble is
the ball ensemble of (13) and (14)). Let $N^{\ge\delta}(f_T)$ be the number of components of $Z(f_T)$ of geodesic diameter at least
$\delta/T$. For every $\varepsilon>0$ and $\delta\in(0,1]$ there are $c,C>0$ such that for all $T\ge1$ for which the band is non-empty
\[
\begin{aligned}
\P\{N(f_T)>(\nu_\alpha\operatorname{vol}_g(M)+\varepsilon)T^m\}&\le Ce^{-cT},\\
\P\{N^{\ge\delta}(f_T)>(\nu_\alpha\operatorname{vol}_g(M)+\varepsilon)T^m\}&\le Ce^{-cT^{s_m}},
\end{aligned}
\]
with $s_2=2$ (the natural speed $T^m$ when $m=2$) and $s_m=m/(m-1)$ for $m\ge3$. With (19),
$\P\{|N(f_T)-\nu_\alpha\operatorname{vol}_g(M)T^m|>\varepsilon T^m\}\le Ce^{-cT}$ for the same $T$: the count concentrates at speed $T$
in both directions. The same holds for the number of nodal domains, which almost surely equals $N(f_T)+1$ on $\mathbb S^m$ and lies between
$N(f_T)+1-m$ and $N(f_T)+1$ on $\mathbb T^m$.
```

**S2. Proof in brief.** Insert after line 664, before the empty line 665:
```latex
(24): on $\mathbb T^m$ the proof of (14) runs with the annulus $\{\alpha\le|\xi|\le1\}$ in place of the ball. The smooth spectral split
uses a radial multiplier that is supported in the annulus and equals $1$ on $\{\alpha+2\omega\le|\xi|\le1-2\omega\}$, so the variance of
the shell is at most $4m\omega/(1-\alpha^m)+o(1)$ times that of $f_T$ as $T\to\infty$; the tube integral is diagonal in the Fourier
coefficients for every set of frequencies; the hypotheses of \cite[Theorem~3]{NS16} hold for the annulus; and the joint densities on faces
are those of sub-vectors of $(f_T,\nabla f_T)$, so the spectra of the restrictions of $f_T$ to coordinate subtori do not enter. On
$\mathbb S^m$ the proof of (10) is run with three inputs, modelled on those of (14), in place of the Gaussian decay of Kostlan's kernel.
(i) A smooth spectral split: for $T\ge1/\omega$, in law $f_T=\varphi(\sqrt{1-\Delta}/T)W+S$, where $W$ is white noise on $\mathbb S^m$,
$\varphi$ is even and smooth, $0\le\varphi\le1$, supported in $\{\alpha+\omega\le|t|\le1-\omega\}$ and equal to $1$ on
$\{\alpha+2\omega\le|t|\le1-2\omega\}$, and $S$ is an independent field (the shell), whose variance is again at most
$4m\omega/(1-\alpha^m)+o(1)$ times that of $f_T$. In normal coordinates the
kernel $q_T$ of $\varphi(\sqrt{1-\Delta}/T)$ satisfies $|\partial^a_x\partial^b_yq_T(x,y)|\le C_NT^{m+|a|+|b|}(1+Td(x,y))^{-N}$, uniformly
up to the antipode (proof of item (7) of problem N094; without derivatives, and with $\frac{(m-1)^2}4-\Delta$ in place of $1-\Delta$, this is
\cite[Theorem~3.5]{NPW06}): finite propagation speed \cite{CGT82} is used only up to time $d(x,y)/2\le\pi/2$, so the refocusing of the wave
group at time $\pi$ never enters. The bulk is then cut to finite range.
(ii) On the complexified sphere $\{z\in\mathbb C^{m+1}:z\cdot z=1\}$, written as $z=(1+|b|^2)^{1/2}x+ib$ with $x\in\mathbb S^m$ and $b\perp x$
and given the measure $d\operatorname{vol}(x)\,db$, the integral of $|f|^2$ over the tube $\{|\operatorname{Im}z|\le\beta/T\}$ is diagonal
in the coefficients of $f$: it is $O(m+1)$-invariant, distinct degrees are orthogonal (Casimir operator), and within a degree it is a
multiple of the $L^2(\mathbb S^m)$ form by Schur's lemma, because the complexified spaces of spherical harmonics are irreducible for
$m\ge2$. For degrees $\ell\le T$ the multiple is at most $e^{2\beta}\omega_m\beta^mT^{-m}$, $\omega_m$ the volume of the unit ball of $\R^m$, by
the addition theorem \cite[Ch.~IV, \S2]{SW71} and the inequality
$C^{(\lambda)}_\ell(\cosh\sigma)\le\cosh(\ell\sigma)\,C^{(\lambda)}_\ell(1)$, $\lambda=\frac{m-1}2$, which follows from
\cite[(18.5.11)]{DLMF}. With the sub-mean-value inequality in holomorphic gnomonic charts this gives Chernoff bounds for complex suprema of the
field and of the shell; for the field they replace the Borell--TIS bounds of (10), which need summable correlations.
(iii) Joint densities at points at mutual distance at least $D/T$ are bounded through the bulk of a fixed auxiliary split. The cells are the
radial projections of a subdivided cube, with all $2(m+1)$ faces (there is no antipodal symmetry). The upper bound for the means comes from
the global mean of (19) by superadditivity. For $m\ge3$ the recursion over faces of (10) runs on great subspheres. The measurability of
$N^{\ge\delta}(f_T)$ is as in (14), and nodal domains are compared with components as in (19), with $b_1(\mathbb S^m;\mathbb F_2)=0$ and
$b_1(\mathbb T^m;\mathbb F_2)=m$.
```

**S3. Credit.** Insert after line 860, before `\noindent\emph{Still open:}` (line 861):
```latex
(24) is new as far as we can tell. \cite[\S1.6.3]{NS16} and \cite[Question~7]{Sod16} record exponential concentration for random functions
that are not Laplace eigenfunctions as open; the exponential bounds of \cite{NS09,Roz,Pri26} are for eigenfunctions;
\cite[Theorems~1.4 and~1.5]{MW26} concern the area of the giant excursion component of these ensembles on $\mathbb S^2$ at non-zero levels;
and \cite[Corollary~2.5]{McA26} gives super-polynomial concentration for stationary fields on $\R^m$ whose covariance decays faster than every
power, which fails for the limit field here (its covariance decays only like $|x|^{-(m+1)/2}$). On the torus, (24) is the proof of (14) with the
annulus in place of the ball, a remark-level extension. On the sphere no new probabilistic method is claimed: the proof is that of (10), with
the smooth spectral split and the tube integral of (14) carried over to $\mathbb S^m$. The bounds for the kernels of smooth spectral
multipliers, uniform up to the antipode, are known \cite[Theorem~3.5]{NPW06} (see \cite{CGT82} for the method), and the orthogonality behind the
tube integral is standard representation theory (compare the Segal--Bargmann transform on spheres \cite{HM02}). New, as far as we
can tell, is their use for nodal counts: the Chernoff bound for complex suprema of a spherical ensemble whose correlations decay only
polynomially, and the treatment of the sharp spectral edges as an independent field of small variance. The moving-average representation of
\cite[\S3.3]{MW26} uses the kernel of the sharp band, whose truncation error is only polynomial in the truncation radius.
```

**S4. Still open.** Replace lines 876–877 (line 878, "of bounded width …", stays) by:
```latex
for the band-limited ensembles of (19): the upper tail on other manifolds, for $V\ne0$ and for windows ((24) proves it at speed $T$ for $V=0$
on the unit spheres and on $\R^m/2\pi\Z^m$), the optimal speed of the upper tail in (24), in particular whether $N$ has the natural speed $T^m$
(proved in (24) for $N^{\ge\delta}$ when $m=2$; for $m\ge3$ it would follow for $N^{\ge\delta}$ from exponential joint tails for the component
counts of the restrictions of $f_T$ to great $k$-spheres, resp.\ coordinate $k$-subtori, in separated boxes of size $O(1/T)$, $2\le k\le m-1$,
an analogue of Lemma~U), the optimality of the speed $D_T$ in (19) for $0<\alpha<1$ and for
windows (every function in these ensembles changes sign, so the shift along the ground state is not available), windows
```

**S5. Header summary.** Replace line 63 by:
```latex
natural speed $L^m$ remains open; for the band-limited ensembles of $-\Delta_g+V$ (frequencies between $\alpha T$ and $T$, $0\le\alpha<1$) the
lower tail holds at speed $T^m$ on every closed Riemannian manifold of dimension $m\ge2$, and for $V=0$ on the unit spheres $\mathbb S^m$ and
on the tori $\R^m/2\pi\Z^m$ the upper tail holds at speed $T$, with components of diameter at least $\delta/T$ at speed $T^2$ for $m=2$ and
$T^{m/(m-1)}$ for $m\ge3$, so that the count concentrates at speed $T$ in both directions there (new as far as we can tell), while the upper
tail at the natural speed $T^m$ remains open; paper final for items (1)--(4) --- see the section \emph{Our progress} below.
```

**S6. Answer box.** In line 153 replace `for every smooth real $V$ (speed $n$).} Let $W$ be white` by:
```latex
for every smooth real $V$ (speed $n$). On the
unit spheres $\mathbb S^m$ and on the tori $\R^m/2\pi\Z^m$, with $V=0$, the band-limited ensembles with cutoff frequency $T$ also satisfy the
upper tail at speed $T$, so their counts concentrate at speed $T$ in both directions.} Let $W$ be white
```

**S7. Audit record.** In line 898 replace the final `item (23): \texttt{targets/spike-lower-tail/AUDIT.md}.\\` by:
```latex
item (23): \texttt{targets/spike-lower-tail/AUDIT.md}; item (24): \texttt{targets/bandlimited-upper-tail/AUDIT.md}.\\
```

**S8. Bibliography.** Insert after line 993, before `\end{thebibliography}` (line 994):
```latex
\bibitem{Sod16} M.~Sodin, \emph{Lectures on random nodal portraits}, in: Probability and Statistical Physics in St.~Petersburg
(V.~Sidoravicius, S.~Smirnov, eds.), Proc.\ Sympos.\ Pure Math.\ \textbf{91}, Amer.\ Math.\ Soc., Providence, RI, 2016, 395--422.
\bibitem{CGT82} J.~Cheeger, M.~Gromov, M.~Taylor, \emph{Finite propagation speed, kernel estimates for functions of the Laplace
operator, and the geometry of complete Riemannian manifolds}, J.\ Differential Geom.\ \textbf{17} (1982), no.~1, 15--53,
DOI 10.4310/jdg/1214436699.
\bibitem{NPW06} F.~J.~Narcowich, P.~Petrushev, J.~D.~Ward, \emph{Localized tight frames on spheres}, SIAM J.\ Math.\ Anal.\ \textbf{38}
(2006), no.~2, 574--594, DOI 10.1137/040614359.
\bibitem{HM02} B.~C.~Hall, J.~J.~Mitchell, \emph{Coherent states on spheres}, J.\ Math.\ Phys.\ \textbf{43} (2002), no.~3, 1211--1236,
DOI 10.1063/1.1446664; arXiv:quant-ph/0109086.
\bibitem{SW71} E.~M.~Stein, G.~Weiss, \emph{Introduction to Fourier Analysis on Euclidean Spaces}, Princeton Mathematical Series
\textbf{32}, Princeton University Press, Princeton, NJ, 1971, DOI 10.1515/9781400883899.
\bibitem{DLMF} \emph{NIST Digital Library of Mathematical Functions}, F.~W.~J.~Olver et al., eds., \url{https://dlmf.nist.gov/},
Version~1.2.9, release date 2026-12-15.
```

## 9. Optional (not needed for the verdict)
- **O1. A logarithm can be gained; sketch by the auditor, not audited.** The fields here are of exponential type at scale $1/T$, so the polydisc radius in Proposition J$_S$ (and J$_T$) may grow with $\kappa$. Take $d\asymp\kappa^{1/k}$ as there, radius $\rho=d$ (allowed while $d\le cT$; for larger $\kappa$ use monotonicity in $\kappa$ and the deterministic bound $N(f_T)\le C_mT^m$), $t=(d/R)^{d/(2(k+1))}$. Cauchy's estimates give the Taylor error $Cd^{k-1}(R/d)^d\Psi^*(d)$. Corollary Q4$_S$ with $\theta_\beta\ge e^{-Cd}$ and $t_*(d)\le e^{Cd}$ makes $\mathbb P\{\Psi^*(d)>t\}$ super-exponentially small, and the grid event has probability $\le C(R)d^{k-1}(R/d)^{d/2}$. So one cell has $\mathbb P\{N\ge\kappa\}\le C\exp(-c\kappa^{1/k}\log\kappa)$. For separated families, group the radii dyadically, bound the overlap in each group by $C2^{im}$, and combine the groups with weights $2^{-i-1}$; Lemma H with $g(\kappa)=\kappa^{1/k}\log(1+\kappa)$ then gives $\mathbb P\{N(f_T)>(\nu_\alpha\mathrm{vol}+\varepsilon)T^m\}\le Ce^{-cT\log T}$. If this is confirmed, the speed $T$ is **not** optimal; the same idea applies to (14) and, with radius $\asymp\sqrt d$, to the fields of Gaussian growth in (5), (10) and (12) (not to kernels that are analytic only in a tube, as in (9)). S4 therefore asks for "the optimal speed" instead of listing "the optimality of the speed $T$" as in §17.
- **O2.** On $\mathbb T^m$, $\Omega\in\{N,N+1\}$ almost surely. The map from $\mathbb T^m$ to the graph of nodal domains and components has connected fibres, so it is onto on $\pi_1$; the graph has a free fundamental group of rank $N-\Omega+1$, and a free quotient of $\mathbb Z^m$ has rank at most 1. The statement in S1 is weaker and correct.
- **O3.** Only $\lambda_{\max}(B_{U_{\beta/T}})=O(1)$ is used, not diagonality. On other real-analytic manifolds this may follow from elliptic estimates at scale $1/T$. Not examined.

## 10. For the coordinator
1. Apply S1–S8 (or the patch) after the blind reconstruction agrees; add a sentence on the blind's route at the end of S2, as for the other items.
2. Decide whether to include HM02. It supports one clause of S3 and can be dropped with that clause; NPW06 should stay (F1).
3. Decide whether O1 is worth a separate target: it would improve (24), (14), (10) and the entire-field cases of (5), (12) by a logarithm.
4. W1–W5 can go to the constructor for a version 2; the verdict does not depend on them.
