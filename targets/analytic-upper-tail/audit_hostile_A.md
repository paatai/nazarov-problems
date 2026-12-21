# Hostile audit A — `analytic-upper-tail` (N095(a)): constructor_A.md

Curated by Paata Ivanisvili.

Version audited: `targets/analytic-upper-tail/constructor_A.md`, md5 `3da34340ea0e480f7ba24a1c239e96c6` (760 lines; md5 re-checked at 04:28 PT,
unchanged), and its code `targets/analytic-upper-tail/code_A/` (`check_lemmas.py`, `check_lemmas_output.txt`).
Role: hostile auditor (`targets/ROLES.md`). Not read (independence): `blind_statements_A.md`, any `blind_reconstruction*` file or `code_blind*`
directory of this folder, `targets/SEVENTH_PASS_CANDIDATES.md`, `targets/kostlan-upper-tail/`.
Auditor's code: `code_audit_A/audit_checks.py`, output `code_audit_A/audit_checks_output.txt` (§10 below).

## Status
- 03:57 PT Started. Read `targets/ROLES.md` and the constructor file (md5 checked). Reading the N095 sheet, BF-A, BF-B, the BF audits and the paper.
- 04:08 PT First line-by-line pass done: N095 sheet; BF-B §§1–10 (version 2); BF-A Lemmas 1–4 and (F1)–(F8); paper Lemmas wn, NS, morrey,
  remainder, hoeffding, convex, stab, cor:count, fewbad, sigma, Proposition mean and the proofs of Theorems thm:lower and thm:upper;
  `audit_hostile_B.md` (verdict table and fixes F1–F9); constructor §§0–12 and `code_A/`. No mathematical gap found so far.
  Starting the literature check and independent numerics.
- 04:22 PT Literature search done (§9). Auditor numerics run (§10): all checks pass.
- 04:28 PT Numerics re-run with a harmless overflow warning silenced; same results. Second pass over §§4–8 and §10 done; no gap.
- 04:33 PT The constructor's `code_A/check_lemmas.py`, run from a copy in /tmp, reproduces `check_lemmas_output.txt` exactly.
- 04:34 PT Audit written. **Final verdict: VALID WITH FIXES** (fixes F1–F4, all minor; no gap in any proof). Novelty: NEW AS FAR AS WE CAN TELL.
- 04:38 PT Final pass: precision edits in F4 (location), §6.1 (conclusion arithmetic) and §6.3 (the quantities of condition (r)). Verdicts unchanged.
- 04:45 PT Version 2 of the constructor file (md5 `4a92c13e…`) checked: **CONFIRMED** (see "Confirmation of version 2" at the end).

## 0. Verdict

**Overall: VALID WITH FIXES.** I found no mathematical gap. The proofs of Theorems AU, AL, GU, GL and Corollaries AC, AL′, GC, GL′ are correct,
including every step reused from BF-B and from the paper, whose hypotheses I checked for the new kernels. Four minor fixes are required (§1):
- F1 repairs a typo in the proof of Remark 1.1: read literally, the contour shift is real and the proof does not work. Remark 1.1 is used in no proof.
- F2 removes an overclaim about finite-range fields in the wording of the §0 table and of Theorem GU.
- F3 corrects literature details in §2.
- F4 adds the credit for the low-degree approximation mechanism that BF-B and the N095 sheet already give.

### Verdict per item of the task
| # | Item | Verdict |
|---|---|---|
| 1 | Lemma 0, Remark 1.1, examples (E1)–(E3) | VALID WITH FIXES (F1, proof of Remark 1.1 only) |
| 2 | Lemmas A1 (with (B2^τ)), A2, P, D, Col | VALID |
| 3 | Proposition E^τ, Corollary E′^τ | VALID |
| 4 | Lemma J₀, Proposition J^τ | VALID |
| 5 | §§7–8: reused BF-B steps, paper lemmas, decoupling for power-law kernels, parameter order | VALID |
| 6 | §10: Lemmas G0, Θ, R, H_γ; Propositions E_𝔰, J_𝔰; Remark 10.1; speeds; sheet item (3) | VALID WITH FIXES (F2, wording only) |
| 7 | Novelty (and §2) | NEW AS FAR AS WE CAN TELL; §2 needs F3 and F4 |

### Overall verdict per result
| Result | Statement (short) | Verdict |
|---|---|---|
| Theorem AU | $q\in\mathcal A$: $\mathbb P\{N_S(R)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le Ce^{-c\sqrt{\operatorname{vol}S(R)}}$ (speed $R$) | VALID |
| Corollary AC | two-sided concentration at speed $R$ (with the lower tail, sheet item (1)) | VALID |
| Theorem AL | $\mathbb P\{N^{\ge\delta}_S(R)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le7e^{-c\operatorname{vol}S(R)}$ (speed $R^2$; ν counts all components) | VALID |
| Corollary AL′ | only components of diameter $<\delta$ can obstruct speed $R^2$ | VALID |
| Theorem GU | $q\in\mathcal G^{\mathfrak s}$, $\mathfrak s\ge1$: upper tail $\le Ce^{-c(\operatorname{vol}S(R))^{1/(2\mathfrak s)}}$ (speed $R^{1/\mathfrak s}$) | VALID WITH FIXES (F2: the finite-range sentence) |
| Corollary GC | two-sided at speed $R^{1/\mathfrak s}$ | VALID |
| Theorem GL | large components at speed $R^{2/\mathfrak s}$ | VALID |
| Corollary GL′ | analogue of AL′ | VALID |

Remark 9.2 is correctly tagged [sketch]; this audit does not cover it. Remark 9.3 is not claimed. Neither should go on the sheet as proved.

## 1. Required fixes (all minor and fully specified)

**F1 (proof of Remark 1.1, lines 116–118).** The contour must be shifted in the imaginary direction. As written, $I(t)=\int g(x+ty)\,dx$ with real
$y$ is constant for the trivial reason that it is a real translation, and the final bound does not follow: for real arguments
$|g(x+y)|=|q(x+y)|$ carries no factor $e^{\lambda\cdot y}$. Replace
- "$I(t)=\int g(x+ty)dx$" by "$I(t)=\int g(x+ity)dx$";
- "$|\partial^\alpha q(x+ty)|\le C(1+|x|)^{-\beta}$" by "$|\partial^\alpha q(x+ity)|\le C(1+|x|)^{-\beta}$";
- "$\frac{d}{dt}g(x+ty)=\sum_ky_k(\partial_{z_k}g)(x+ty)=\sum_ky_k\partial_{x_k}[g(x+ty)]$" by
  "$\frac{d}{dt}g(x+ity)=\sum_k iy_k(\partial_{z_k}g)(x+ity)=\sum_k iy_k\partial_{x_k}[g(x+ity)]$", and "$g(\cdot+ty)$" by "$g(\cdot+ity)$".

With these changes the proof is correct. Since $y=-\tau'\lambda/|\lambda|$, $|g(x+iy)|=|q(x+iy)|\,e^{\lambda\cdot y}\le A(1+|x|)^{-\beta}e^{-\tau'|\lambda|}$. Points
$x+ity$ have $|ty|\le\tau'$, and polydiscs of radius $(\tau-\tau')/(2\sqrt2)$ around them stay in $T_\tau$, which justifies differentiating under the
integral. Numerics A2 confirm $I(1)=\hat q(\lambda)$ for (E3) (relative error $\le1.2\cdot10^{-10}$) and the bound. Remark 1.1 is used only in the
comparison with Basu–Dembo–Feldheim–Zeitouni and in the "not in $\mathcal A$" bullet, so no theorem is affected.

**F2 (finite-range wording: line 39, line 611, and optionally the §10 title, line 450).** A compactly supported $C^\infty$ kernel need not lie in
any Gevrey class. Lemma G0 shows only that compactly supported Gevrey kernels exist for every $\mathfrak s>1$. So Theorems GU and GL cover some
finite-range fields, not all of them. Replace
- line 39, "Compactly supported $q$, i.e. finite-range fields, are included for $\mathfrak s>1$ (Lemma G0)." by "Compactly supported Gevrey kernels
  exist for every $\mathfrak s>1$ (Lemma G0), so some finite-range fields are included (not all: a $C_c^\infty$ kernel need not be Gevrey).";
- line 611, "It includes finite-range fields (Lemma G0) at every speed $R^{1/\mathfrak s}$, $\mathfrak s>1$." by "It applies to finite-range fields
  whose kernel is a compactly supported Gevrey function. For the kernel of Lemma G0(ii), which lies in every $\mathcal G^{\mathfrak s}$ with
  $\mathfrak s>1$, it gives every speed $R^{1/\mathfrak s}$, $\mathfrak s>1$.";
- optionally, the §10 title: "Gevrey kernels, including some finite-range fields".

Remark 10.2 (line 653, "For compactly supported $q\in\mathcal G^{\mathfrak s}$") is already correct.

**F3 (literature details in §2).**
- (a) Line 133. McAuley's Theorem 2.4 requires $n\ge2$. Replace the bullet by: "For (E3) with fixed γ: if γ>3, Theorem 2.4(2) with integers
  $2\le n<\gamma-1$ and Markov's inequality give $O(R^{-6n/5+\epsilon})$; if $1<\gamma\le3$, only Theorem 2.3 (variance asymptotics, under
  CovDecay-Int) applies, and Chebyshev's inequality gives $O(R^{-2})$." (Checked in the TeX source: Theorem 2.4 states "$n\in\mathbb N$ such that
  $n\ge2$"; Theorem 2.3 assumes only Basic and CovDecay-Int; the theorem counter is shared, so Definition 2.1 precedes Theorems 2.2–2.4.)
- (b) Line 139. "McAuley 2026, Three (quantitative) central limit theorems …" conflates two papers: M. McAuley, arXiv:2403.03033 (2024), "Three
  central limit theorems for the unbounded excursion component of a Gaussian field", and Y. Cheng, S.-H. Liu, Q.-M. Shao, J.-Y. Xu,
  arXiv:2610.37240 (Oct. 2026), "Three quantitative central limit theorems for the unbounded excursion component of a Gaussian field". Cite both;
  neither has tail bounds.
- (c) Line 141. "A sharp transition in zero overcrowding and undercrowding (Dec 2025)" is N. Feldheim, O. Feldheim, Lakshmi Priya,
  arXiv:2303.14808 (first version March 2023). Give authors and arXiv number; keep a later date only if it is a verified journal date.
- (d) Lines 140 and 142. Give authors and numbers: "Critical point holes in smooth Gaussian fields" is A. Hegde, arXiv:2612.12353 (Dec. 2026);
  "Zeros and critical points of Gaussian fields: cumulants …" is M. Ancona, L. Gass, T. Letendre, M. Stecconi, arXiv:2501.10226 (2025).

**F4 (credit for the box-count mechanism; §2 after line 144, and §12.2 "Which BF lemmas are reused verbatim").** Add: "The bound for the count in one box by low-degree
approximation (BF-B Lemma T and Proposition J, hence Lemma J₀, Proposition J^τ and Proposition J$_{\mathfrak s}$ here) follows the mechanism of
Diatta–Lerario (Theorem 8 of the arXiv version, arXiv:1812.10137) and Ancona (Theorem 1.5, arXiv:2009.11951) in the rarefaction literature for
Kostlan polynomials, which began with Gayet–Welschinger (Theorem 1). Those results concern counts of the order of the maximal count, not
concentration near $\nu\operatorname{vol}$." This is the credit given on the N095 sheet for items (5)–(6) (BF-B audit fix E2). The file credits only
Basu–Dembo–Feldheim–Zeitouni (lines 143–144).

No other change is required. Constants were checked only where the truth of a statement depends on them (listed in §§4–8).

## 2. Item 1: Lemma 0, Remark 1.1, examples
- **Lemma 0.** For $z\in T_{\tau/2}$ and $w\in D(z,\tau/4)$: $|\operatorname{Im}w|\le|y|+\sqrt2\tau/4<\tau/2+0.36\tau<\tau$, so $D(z,\tau/4)\subset T_\tau$.
  Also $|\operatorname{Re}w-x|\le\sqrt2\tau/4<\tau$, so $1+|x|\le(1+\tau)(1+|\operatorname{Re}w|)$. Cauchy's estimate on the distinguished boundary
  then gives $A_\alpha=\alpha!(4/\tau)^{|\alpha|}(1+\tau)^\beta A$. Correct. (W1)–(W3) follow, with all derivatives in $L^1\cap L^2$ because β>2. The
  task's hypothesis (bounds for $|\alpha|\le2$ on $T_\tau$) implies $q\in\mathcal A(\tau,A,\beta)$ through α=0, as stated (line 81).
- **(E1).** $\operatorname{Re}(z^{\mathsf T}Mz)=x^{\mathsf T}Mx-y^{\mathsf T}My$ for real symmetric $M$; the bound $e^{\|M\|\tau^2}e^{-\lambda_{\min}|x|^2}$ is
  right. The kernel $\sqrt{2/\pi}\,e^{-|x|^2}$ gives the Bargmann–Fock covariance $e^{-|x|^2/2}$.
- **(E2).** $|\cosh(a+ib)|^2=\sinh^2a+\cos^2b$. Since $|y_k|\le|y|<\tau<\pi/2$, we have $\cos y_k>\cos\tau>0$, and
  $\max(|\sinh a|,\cos\tau)\ge c_\tau e^{|a|}$ with $c_\tau=\min((1-e^{-2})/2,\,e^{-1}\cos\tau)$. Finally $e^{-|x_1|-|x_2|}\le e^{-|x|}$. Correct.
- **(E3), the case flagged in the task.** On $T_\tau$, $\operatorname{Re}(1+z\cdot z)=1+|x|^2-|y|^2\ge1-\tau^2+|x|^2>0$ for τ<1. So the principal branch
  of $w\mapsto w^{-\gamma}$, composed with $w=1+z\cdot z$, is holomorphic on $T_\tau$, with $|q|=|w|^{-\gamma}\le(\operatorname{Re}w)^{-\gamma}$. Moreover
  $1-\tau^2+|x|^2\ge(1-\tau^2)(1+|x|^2)\ge(1-\tau^2)(1+|x|)^2/2$, so $q\in\mathcal A(\tau,(2/(1-\tau^2))^\gamma,2\gamma)$, and β=2γ>2 iff γ>1.
  The restriction τ<1 is sharp: $1+z\cdot z=0$ at $z=(0,i)$, and $|q(0,it)|=(1-t^2)^{-\gamma}\to\infty$ as $t\uparrow1$ (numerics A1). The lower
  bound $K(x)\ge\pi2^{-\gamma}(1+(|x|+1)^2)^{-\gamma}$ is right, and (C) gives the matching upper bound $K(x)\le2^{2\gamma+1}c_{2\gamma}A^2(1+|x|)^{-2\gamma}$.
  So the covariance decays exactly like $|x|^{-2\gamma}$, and CovDecay-Pol(β′) fails for β′>2γ, as claimed.
- **Remark 1.1.** The statement is true. The proof needs F1. After F1 it is the standard Paley–Wiener shift. Numerics A2: the closed form
  $\hat q(\rho)=2\pi(\rho/2)^{\gamma-1}K_{\gamma-1}(\rho)/\Gamma(\gamma)$ agrees with Hankel quadrature to $5\cdot10^{-9}$. The complex-shifted integral
  equals $\hat q$ to $1.2\cdot10^{-10}$. $\max_\rho|\hat q|e^{\tau'\rho}/(Ac_\beta)\le0.443$ for τ′<τ<1. For τ′>1 the weighted transform is unbounded
  ($7.9\cdot10^{15}$ at ρ=640 for τ′=1.05), consistent with the tube width 1.

## 3. Item 2: Lemmas A1, A2, P, D, Col
- **Lemma A1.** (1) $k_z=q(z-\cdot)\in L^2$ by (H). (2) The second-order Taylor remainder along the segment, with Lemma 0 on $T_{\tau_1}$,
  $(1+|u+v|)^{-\beta}\le(1+|v|)^\beta(1+|u|)^{-\beta}$, $\sum|h_jh_l|\le2|h|^2$ and $\int_0^1(1-t)dt=\frac12$, gives the bound
  $|h|^2A_{(2)}2^\beta(1+|a-y|)^{-\beta}$. Hence $z\mapsto k_z$ is complex-differentiable into $L^2$ with derivative $\partial_{z_k}q(z-\cdot)$, and by the
  mean value inequality on the convex set $T_{\tau_1}$, $L_q=\sqrt2A_{(1)}c_{2\beta}^{1/2}$. (3) The increments are Gaussian; the sixth moment and
  Kolmogorov–Chentsov in $\mathbb R^4$ give a continuous version (exponent $6>4$). (4) Holomorphy: $W_{\mathbb C}$ is complex-linear and isometric
  ($W_{\mathbb C}(if)=iW_{\mathbb C}(f)$). So Ψ is holomorphic as an $L^2(\Omega)$-valued map. Cauchy's formula in Bochner form, with Fubini on countably
  many polydiscs, transfers this to almost every path of the continuous version. (5)–(7): restriction to $\mathbb R^2$, the covariance identities,
  and translation invariance are correct.
  - *Attack:* BF-B's (B2) grows like $e^{|b|^2+|d|^2}$ in the imaginary parts, while (B2^τ) is uniform in them. This is consistent: Lemma 0 bounds
    $|q(z-y)|\le A_0(1+|\operatorname{Re}z-y|)^{-\beta}$ uniformly on $T_{\tau_1}$, and (C) gives $K_0(1+|\operatorname{Re}z-\operatorname{Re}w|)^{-\beta}$. For
    Bargmann–Fock the growth only appears off a tube of fixed width. The identity $\mathbb E[\operatorname{Re}P\operatorname{Re}Q]=\frac12\operatorname{Re}(\mathbb EP\bar Q+\mathbb EPQ)$ is right.
- **Lemma A2.** (i) Paper Lemma wn, Lemma 0 and (C). (ii) $\int q\partial_iq=\frac12\int\partial_i(q^2)=0$: Fubini, $q^2\to0$ along lines, and the
  derivative is integrable. $\Sigma>0$ by paper Lemma NS(b). Correct.
- **Lemma P.** Annuli $D2^m\le|y-x|<D2^{m+1}$: disjoint discs of radius $D/2$ in $B(x,D2^{m+1}+D/2)$, so at most $(2^{m+2}+1)^2\le2^{2m+6}$ points.
  The sum is $64D^{-\beta}\sum_m2^{(2-\beta)m}=S_\beta(D)$. In the $b$-version, $|x-y|<2b$ contributes at most $(4b/D+1)^2$ points, and otherwise
  $1+|x-y|-b\ge(1+|x-y|)/2$. Correct. Numerics A3 test the densest $D$-separated set (triangular lattice, exact tail bound) and jammed random sets:
  worst ratios 0.078 and 0.076 against the bound 1.
- **Lemma D.** Chebyshev rings around the square of $x$; $|x-x_i|\ge|k(i)-k_0|_\infty-1$; $\Sigma_\beta(b)<\infty$ for β>2. Correct. Numerics A4 test
  families with $N_0$ points per unit square, including clusters at lattice vertices: worst ratio 0.767.
- **Lemma Col.** The squares meeting $B(x_i,D)$ have $k_l\in(x_{i,l}-D-1,x_{i,l}+D)$, at most $\lfloor2D\rfloor+2$ integers per coordinate. So every
  point has fewer than $P$ neighbours within distance $D$, and greedy colouring works. Correct. In numerics A4, greedy colouring used at most $P$ colours
  and gave $D$-separated classes in all nine cases.

## 4. Item 3: Proposition E^τ and Corollary E′^τ
- **Step 0.** Subsegment midpoints are within ½ of $c_e$, so $c_e\in k+[-\frac12,\frac32]^2$, which meets 9 unit squares; hence $N_0'=9n_\tau N_0$.
  Zeros on $e$ lie on the subsegments. Correct.
- **Step 1.** $\varphi_e(\zeta)=\Psi(c_e+\zeta v_e)$ is holomorphic on $|\operatorname{Im}\zeta|<\tau_1$, which contains $|\zeta|\le\ell_\tau$ since
  $\ell_\tau\le\tau/4<\tau/2$. The zeros of $F$ on the subsegment are zeros of $\varphi_e$ in $[-\ell_\tau/2,\ell_\tau/2]$. Jensen (B6) counts with
  multiplicity, which only helps. $F(c_e)\ne0$ a.s. The Cauchy–Schwarz split is correct.
- **Step 2.** $m^2<\infty$ (Borell–TIS) and $m^2\ge\sigma_0^2$. Translation invariance gives $\mathbb E(\Psi^*_e)^2\le m^2$ with $m^2$ a maximum over the two
  edge directions, so no rotation invariance is needed (the field need not be isotropic, e.g. (E2)). Φ is a countable Gaussian supremum. Its
  variance proxy is bounded by (B2^τ), the Schur test and Lemma D with $b=2\ell_\tau$ (as $|\operatorname{Re}z-c_e|\le\ell_\tau$):
  $\sigma_E^2=K_0N_0'\Sigma_\beta(2\ell_\tau)$. Further $\mathbb E\Phi\le\sqrt n\,m$, $\Phi^2/n\le2m^2+2Y^2/n\le2m^2e^{Y^2/(nm^2)}$ (AM–GM), and
  $\mathbb Ee^{\lambda Y^2}\le1+\lambda/(1/(2\sigma^2)-\lambda)\le2$ for $\lambda\le1/(4\sigma^2)$. Correct.
- **Step 3.** Lemma Col with $(N_0',D_1)$, then Hölder over the $P$ classes. Gershgorin, using Lemma A2(i) and Lemma P with $b=0$, applies to every
  principal submatrix because $K_0S_\beta(D_1)\le\sigma_0^2/2$. The joint density is $\le(\pi\sigma_0^2)^{-|S|/2}$. Then $|t|^{-b}\le1+|t|^{-b}1_{|t|<1}$,
  expansion, and $\int_{-1}^1|t|^{-b}dt=2/(1-b)\le4$ for $b\le\frac12$ give $\varpi=1+4(\pi\sigma_0^2)^{-1/2}$. Correct.
- **Step 4.** $\theta=\log2\cdot\min(m^2/(4\sigma_E^2),1/(4P))$ gives $a\le m^2/(4\sigma_E^2)$ and $2aP\le\frac12$, which is what Steps 2–3 need.
- **Corollary E′^τ.** Each edge lies in at most two squares, and $C\ge1$. Correct.
- **Where the power law enters.** Proposition E^τ uses no independence: one Borell–TIS bound plus Gershgorin at separated points. The power-law
  covariance enters only through Lemmas P and D, which need exactly β>2. **VALID.**

## 5. Item 4: Lemma J₀ and Proposition J^τ
- **(B3^τ).** $D(x,\ell)\subset T_{\tau_1}$ since $|\operatorname{Im}z|\le\sqrt2\ell\le\sqrt2\tau/4<\tau/2$. The Taylor–Cauchy remainder is right.
- **(α).** On $D(x,\ell)$, $|\operatorname{Re}z-x|\le\sqrt2\ell$, so Lemma D/P applies with $b=2\sqrt2\ell$. $\sigma_\alpha^2$ (self term 1, $S_\beta(D')\le S_\beta(1)$) and
  $m_\alpha$ are independent of $x$. **(κ):** $b=\sqrt2(\ell+2)$, $\sigma_\kappa^2$ correct.
- **(γ).** $\Gamma=\operatorname{blockdiag}(\Sigma_3)+Y$. Here $|y_x-y_{x'}|\ge|x-x'|-\sqrt2(\ell+2)\ge D''$, and $\|Y\|\le3K_2S_\beta(D'')$ (three entries per
  block per row), so Weyl gives $\lambda_{\min}\ge\lambda_0/2$ when $3K_2S_\beta(D'')\le\lambda_0/2$. The count of choices and
  $D'=\max(1,D_2+\sqrt2(\ell+2))$ are right.
- **Proposition J^τ.** Tiling with $n=\lceil L/\ell_\tau\rceil$. The deterministic inclusion (connectedness, disjoint interiors) and $k_c'$ are right.
  Separation: boxes at least 2 apart, so each closed unit square meets at most one box; $N_0(L)=2(\lfloor1/\ell\rfloor+1)^2$; centres at least $D'$
  apart. The joint bounds come from Proposition E^τ (Chebyshev) and Lemma J₀. The min trick $\mathbb P(X\cap Y)\le\mathbb P(X)^{1/2}\mathbb P(Y)^{1/2}$ is
  applied over the choice $\sigma:\mathcal C\to\{B\}\cup[n]^2$, giving $\prod_c(b_c^{1/2}+n^2a_c^{1/2})$. The constants $C_J$ and
  $c_J=\min(\theta_J/4,\log2/(48\sqrt2n))$ are right, using $\sqrt{k_c'}\ge\sqrt{k_c}/(\sqrt2n)$ and $k_c\ge\sqrt{k_c}$.
- **Remark 6.1.** $c_J$ depends on $L$ through $n$; $L=s+4$ is fixed before $c_J$ is used. Correct. **VALID.**

## 6. Item 5: §§7–8, reused steps, decoupling
### 6.1 Line by line (Theorem AU)
- **(7.0), (7.0′).** Paper Lemma convex(b) (Steiner; BF-A (F8)) and paper Lemma stab (BF-A Lemma 2), both deterministic.
- **(7.1).** $s$ is even, so tile corners $sj\pm s/2$ are integers and tile boundaries are unions of unit edges of $\mathbb Z^2$. A component contained
  in $S(R)$ either lies in one open tile or meets a tile boundary, at a point on a unit edge; distinct components are disjoint. $|E_{\rm grid}|\le4s|J^+|$.
- **Grid term.** Chebyshev, Proposition E^τ with $N_0=4$, and (s1): $e^{-\theta_E\eta s^2|J^+|}C_E^{4s|J^+|}\le e^{-\theta_E\eta s^2|J^+|/2}$ iff
  $s\ge8\log C_E/(\theta_E\eta)$, which is (s1).
- **(7.2).** The case analysis is right.
- **(a).** $\Lambda(0,s+4)\subset S_\square(s+5)=\Lambda^\circ(0,s+5)$ and (s2) give $\mathbb E\tilde X_j\le(\nu+2\eta)s^2$. Independence within residue classes
  mod $p$: $F_r$ has range $4r$ ($\operatorname{supp}q\chi_r\subset\bar B(0,2r)$, paper Lemma wn) and $(p-1)s-4>4r$. Paper Lemma hoeffding (BF-A Lemma 3)
  then applies.
- **(b).** Classes mod $p_1$ have centres at least $p_1s\ge D_J$ apart. Proposition J^τ is applied with $L=s+4$ ($Q_j^{+2}=\Lambda(sj,L)$). BF-B Lemma H
  with $P=p_1^2$ and η replaced by $\eta s^2$ is admissible by (M) and (R). The output is $p_1^2\exp(-(c_J/(8p_1))\sqrt{\eta s^2|J^+|})$.
- **(c).** The Crit inclusion and the count of $\mathrm{Good}^c$ are right. $\mathbb Eb_j\le\eta s^2/(2M)$ by (μ) and (r); Hoeffding. Paper Lemma fewbad is
  used with thresholds μ, μ/√2, μ/√2 and fraction δ. Its condition $\mu_H\sqrt\delta\ge2m_H$ is the third bullet of (r); the exponent is
  $\ge\mu^2\delta|J^+|/(16\sigma^2)$. Fewbad allows $Q_j\subset\Lambda(sj,s+4)$ of side $s'\in[s,s+4]$.
- **Conclusion.** Per tile, $\eta s^2+(\nu+3\eta)s^2+\eta s^2+M(\eta s^2/M+3\delta)$ with $3M\delta=\eta s^2$ gives $(\nu+7\eta)s^2$, and
  $(\nu+7\eta)s^2|J^+|\le(\nu+\varepsilon)\operatorname{vol}S(R)$ by (7.0) and (R). Six exceptional events
  have probability $\le e^{-c_0|J^+|}$, and the truncation event has probability $\le p_1^2e^{-c\sqrt{|J^+|}}$, with $|J^+|\asymp\operatorname{vol}S(R)/s^2$.
  So the speed is $\sqrt{\operatorname{vol}S(R)}\asymp R$, as claimed.

### 6.2 Parameter order (no circularity)
$s$ [(s1): $\theta_E,C_E$ depend only on $q$; (s2): Nazarov–Sodin limit] → $L=s+4$ → $(D_J,C_J,c_J)$ → $p_1$ → $M$ → δ → μ → $r$ → $p$ → $R_0$. Every
constant in the final exponents ($c_0/s^2$ and $c_J\sqrt\eta/(8p_1)$) is fixed before $R$, and no later choice feeds back into an earlier one.

### 6.3 Decoupling for power-law kernels (the point flagged in the task)
For a kernel with power-law decay, $G_r=(q(1-\chi_r))*W$ has pointwise standard deviation $\|q(1-\chi_r)\|_2\asymp r^{1-\beta}$ (for (E3)), not
$e^{-cr^2}$. I checked whether this can leak into the speed. It cannot, for three reasons.
1. **Where $G_r$ enters.** $G_r$ appears only in (i) the single-tile quantities of condition (r): $\mathbb P\{\sup_{Q_0^{+2}}|G_r|\ge\mu\}$,
   $\mathbb P\{\sup_{Q_0^{+2}}|G_r|\ge3\mu\}$, $\mathbb P\{\sup_{Q_0^{+2}}|\nabla G_r|\ge3\mu\}$ and $m_H=(\mathbb E\sup_{Q_0^{+2}}H^2)^{1/2}$; and (ii) the exponent of
   paper Lemma fewbad.
   - In (i), paper Lemma remainder gives $\mathbb E\sup_Q|G_r|^4\le3C_M(s+1)^2\sum_{|\alpha|\le1}\|\partial^\alpha k_r\|_2^4\to0$ as $r\to\infty$ for
     fixed $s$, using only $L^2$ norms of $q(1-\chi_r)$ and its derivatives up to order 2 (Lemma 0 / (G)).
   - In (ii), the exponent $\mu^2\delta|J^+|/(16\sigma^2)$ has $\sigma^2\le\sigma_W^2$ uniformly in $r$ by paper Lemma sigma, whose proof needs only
     $|q|,|\partial_iq|\le A'(1+|x|)^{-\beta}$. Lemma 0 / (G) give this with $A'=\max(A,A_{(1)})$, and the factor $(1+\|\nabla\chi\|_\infty)$ covers the
     derivative version.
2. **The rate $r^{1-\beta}$ only sets $r$.** $r$ is chosen after $s,M,\delta,\mu$ and before $R$. So $r^{1-\beta}$ only determines how large $r$
   must be, hence the constant $p=\lceil(4r+4)/s\rceil+2$ in the Hoeffding exponents ($2\eta^2s^4/(p^2M^2)$ and $\eta^2s^4/(2p^2M^2)$, times $|J^+|$).
   These exponents are fixed before $R$.
3. **The speed-carrying steps never see $F_r$.** Propositions E^τ and J^τ (the latter gives the $\sqrt{\rm vol}$ term) are applied to $F$ itself,
   never to $F_r$. They use no independence, only Borell–TIS and Gershgorin/Weyl at separated points with power-law sums (Lemmas P, D). So no
   analytic cut-off is needed (line 47 and D26 are right), and the polynomially small remainder never meets the $\sqrt k$-scale estimates that
   §12 (O3) correctly calls fragile. An argument that transferred Proposition J to $F_r$ would fail; the file does not do this.

### 6.4 Reused paper lemmas and BF-B steps: hypotheses
| Lemma | Hypotheses | Holds for $\mathcal A$ / $\mathcal G^{\mathfrak s}$ because |
|---|---|---|
| wn | $k\in C^3$, $\partial^\alpha k\in L^2$, $\lvert\alpha\rvert\le3$; support in $\bar B(0,a)$ for locality | Lemma 0 / (G); $q\chi_r$ has support in $\bar B(0,2r)$ |
| NS (a), (b) | (W1)–(W3) | Lemma 0; (G) |
| morrey | deterministic | — |
| remainder | $L^2$ norms of $\partial^\alpha k_r$, $\lvert\alpha\rvert\le2$ | Lemma 0 / (G), dominated convergence |
| hoeffding | $[0,M]$-valued, independent within classes, common mean | truncation; finite range of $F_r$; stationarity |
| convex, stab, cor:count | deterministic | — |
| fewbad | one Borell–TIS bound; tiles inside $\Lambda(sj,s+4)$ | general Gaussian statement |
| sigma | decay of $q$ and $\partial_iq$ | Lemma 0 / (G) |

The verbatim BF-B steps (Lemmas T, C, S, H/H′; (B5)–(B9), (B11); the skeletons of §§8–9) are deterministic or distribution-free. None uses a
property specific to Bargmann–Fock. The specific inputs ((B1)–(B4), (B10), Propositions E and J, and the decay of $\partial_iq$ in Lemma sigma) are
all replaced, as listed in D1–D26, and I checked each replacement above.

### 6.5 Theorem AL, Corollaries AC and AL′
- **(i), (ii).** A connected set of diameter $\ge2h$ meets $\mathcal E_h$, because an open cell has diameter $h\sqrt2<2h$.
- **(8.1).** $\min(\tilde Y,S)\le\min(\tilde Y,M)+(S-M)_+$. Correct.
- **(iii).** An edge of length $h\le\frac12$ meeting $Q_j^{+2}$ has its midpoint in $\Lambda(sj,s+4.5)\subset\Lambda(sj,s+5)$. Each point lies in at most 4
  such boxes since $s+5<2s$. $e^{\theta'(x-M)_+}\le1+e^{\theta'(x-M)}$; product expansion; Proposition E^τ for $E_B\subset\mathcal E_h$ with
  $N_0=2(\lfloor1/h\rfloor+1)^2$; $|E_B|\le n_h|B|$; Chebyshev and (M) give $e^{-\theta'\eta s^2|J^+|/2}$. All seven exceptional probabilities are
  $\le e^{-c_0|J^+|}$, so the bound is $7e^{-c\operatorname{vol}S(R)}$.
- **Scope.** The file states correctly that this is not concentration of $N^{\ge\delta}$ about its own mean.
- **AC** combines AU with the lower tail of the paper (Theorem 1.1, sheet item (1)) under (W1)–(W3). **AL′** is immediate, and BF-B Lemma S is
  deterministic. **VALID.**

## 7. Item 6: §10 (Gevrey kernels)
- **The class.** $\mathcal G^{\mathfrak s}$ satisfies (W1)–(W3), and $\mathcal A(\tau,A,\beta)\subset\mathcal G^1(\max(1,4/\tau),(1+\tau)^\beta A,\beta)$ by Lemma 0 at
  $y=0$ and $\alpha!\le|\alpha|!$.
- **Lemma G0** (Hörmander's construction, re-proved in the file).
  - $u_k=H_{a_0}*\dots*H_{a_k}$, and for $k\ge m+1$, $u_k^{(m)}=(DH_{a_0})*\dots*(DH_{a_{m-1}})*(H_{a_m}*\dots*H_{a_k})$, with $\mathrm{TV}(DH_b)=2/b$; the
    last factor has density $\le1/a_m$. Convergence in $C^m$ follows.
  - (i) $a_j=(j+1)^{-\mathfrak s}$ gives $1/(a_0\cdots a_m)=((m+1)!)^{\mathfrak s}$. Also $(\alpha_1+1)!(\alpha_2+1)!\le(|\alpha|+2)!$, and
    $(k+2)!\le2\cdot3^kk!$ (equality at $k=0,1$, induction after). Support $[0,\zeta(\mathfrak s)]^2$.
  - (ii) $a_j=1/((j+2)\log^2(j+2))$ is decreasing and summable, and $\prod_{j\le m}(j+2)\log^2(j+2)\le(m+2)!\log^{2(m+1)}(m+2)$, absorbed into
    $C_{\mathfrak s}D_{\mathfrak s}^m(m!)^{\mathfrak s}$ for every $\mathfrak s>1$.
  - Finite range via paper Lemma wn; such $q$ is not in $\mathcal A$ by the identity theorem. Correct. **Caveat (F2):** G0 shows that some compactly
    supported kernels are Gevrey, not that all are.
- **Lemma Θ.**
  - (i) Versions via wn for each $\partial^\gamma q$, identified a.s. on $\mathbb Q^2$.
  - (ii) Covariance bound via (G) and (C), with the factor $2^{-|\alpha|-|\alpha'|}$ from the normalisation by $2B$.
  - (iii) Countable family with variance proxy $K_G$ uniform in α; $m_1$ from Morrey and $\mathbb EX^4=3(\mathbb EX^2)^2$, summable thanks to $2^{-k}$;
    subadditivity over $\lceil L\rceil^2$ squares.
  - (iv) $\sum_{|\alpha|=k}(k!/\alpha!)|v^\alpha|=(|v_1|+|v_2|)^k\le2^{k/2}$, $2\sqrt2<3$, and $\|D^2F\|_{\rm op}=\max_{|v|=1}|D_v^2F|$. Correct.
- **Lemma R.** (i) Lagrange remainder. (ii) Rolle applied to $\varphi(r)=g(r)-g(t)\prod(r-t_i)/\prod(t-t_i)$, the classical interpolation remainder.
  Correct.
- **Proposition E$_{\mathfrak s}$.**
  - Parameters: $pj\le k$ (since $j\le k/(12B)\le k/2$ and $6Bj^{\mathfrak s}\le k/2$).
  - Pigeonhole with closed subsegments (double counting at shared endpoints only helps); Lemma R(ii) on $e_i$; $j!\le j^j$; hence $\Theta_e2^{-j}$.
  - (α) as in Proposition J^τ, with Lemma Θ(iii): Υ is a supremum over product families, and $\mathbb E\Upsilon\le T/2$ since $t_e\ge2m_\Theta$.
  - (ε) Gershgorin at points at least $D_1$ apart ($|y_e-c_e|\le\frac12$, $D_e=D_1+1$).
  - Min trick; $p_e\le7Bj^{\mathfrak s-1}$; $C_4<\infty$; $j_e\ge(k_e/(12B))^{1/\mathfrak s}-1$ gives $c_E$; dropping $k_e<k_0$ is absorbed into $C_E$.
    Correct.
- **Proposition J$_{\mathfrak s}$.**
  - $n\le7BLd^{\mathfrak s-1}$, so $8n^2d^2\le392B^2L^2d^{2\mathfrak s}\le k$, consistent with $\kappa=(392B^2L^2)^{-1/(2\mathfrak s)}$; also
    $3B\ell d^{\mathfrak s-1}\le\frac12$.
  - Small squares: Lemma R(i) with $|y-x_i|\le\ell/\sqrt2$, then BF-B Lemma T(ii) (a.s. $\nabla F\ne0$ on $Z(F)$, paper NS(b)). Edges: Lemma R(ii)
    with $j=d$.
  - Case split: $4n(n+1)(d-1)\le8n^2(d-1)<k$ and $k/2\ge4n^2d^2\ge2n^2(d-2)^2$. An extremum with $0<|F|\le2t_c2^{-d}=\eta_c$ exists; BF-B Lemma C applies
    with $K_c\ge\sup\|D^2F\|$ (Lemma Θ(iv)).
  - (α), (γ), (ε) joint bounds and the three-event Hölder min trick are right; $C_5<\infty$; $c_J=\kappa\log2/12$. Correct.
- **Remark 10.1** (why $\mathfrak s$ costs) is a heuristic and is consistent with the parameters.
- **Lemma H$_\gamma$.**
  - $w_k\le\theta e^{\theta k}$ for $k\le x+1\le2x$; $\theta k\le c2^{-1-\gamma}k^\gamma$; $(M+k)^\gamma\ge2^{\gamma-1}(M^\gamma+k^\gamma)$; $\kappa_\gamma>0$.
  - Product expansion, Chebyshev, the $\min(Y,x)$ trick, and a union over classes. γ=½ recovers BF-B Lemma H up to constants. Correct.
- **Theorems GU, GL.**
  - Grid term via the classes $(k\bmod p_E,i)$ with $P_E=2p_E^2$; $\eta_H\ge\eta s/8\ge\eta$ for $s\ge8$; $M_0$ is nonincreasing in η;
    $\eta_H|E_{\rm grid}|=\eta s^2|J^+|/2\ge P_E$ by (R).
  - Step (b) uses Proposition J$_{\mathfrak s}$ and Lemma H$_{1/(2\mathfrak s)}$.
  - GL (iii′): pigeonhole over at most $n_h$ edges; midpoints at least $p_2s-\sqrt2(s+5)\ge D_e$ apart; edges of $\mathcal E_h$ have length
    $\le\frac12\le1$; Lemma H$_{1/\mathfrak s}$ with $(n_hC_E,\,c_En_h^{-1/\mathfrak s})$. Parameter order as in §7. Correct.
- **Speeds.**
  - GU: the grid term decays like $e^{-c(\rm vol)^{1/\mathfrak s}}$, the truncation term like $e^{-c(\rm vol)^{1/(2\mathfrak s)}}$, and the other events
    like $e^{-c\,\rm vol}$. The slowest is $(\operatorname{vol})^{1/(2\mathfrak s)}\asymp R^{1/\mathfrak s}$, as claimed.
  - GL: the grid and (iii′) terms are at $(\operatorname{vol})^{1/\mathfrak s}\asymp R^{2/\mathfrak s}$, the rest at $\operatorname{vol}$.
  - GC = GU plus the paper's lower tail; GL′ is immediate.
  - With $\mathfrak s=1$, Remark 9.1 recovers AU and AL by a real-variable proof. This is a useful cross-check, since the two proofs share only the
    skeleton of §7.
- **Consistency with sheet item (3).** The proof of paper Proposition 1.3 (prop:necessary) works for any speed. For a finite-range field, an upper tail
  $\le C_1e^{-c_1R^a}$ gives $\log(1/p_k)\ge(c_1R^a-\log C_1)/m_R$ with $m_R\approx(\nu+\varepsilon)R^2\operatorname{vol}S/k+1$. Taking $R^2\asymp k$
  yields $\mathbb P\{X\ge k\}\le C'e^{-c'k^{a/2}}$ for the count $X$ in one unit square.
  - For GU with $a=1/\mathfrak s$ this requires $e^{-ck^{1/(2\mathfrak s)}}$, which is exactly what Proposition J$_{\mathfrak s}$ gives. So there is no
    contradiction, and GU is the best speed Proposition J$_{\mathfrak s}$ alone can give.
  - Speed $R^2$ ($a=2$) would need $e^{-ck}$, which is open, as Remark 10.2 and §12 say.
  - For $\mathcal A$ (never finite range) the same arithmetic links AU to the $e^{-c\sqrt k}$ of Proposition J^τ.
- **VALID WITH FIXES (F2).**

## 8. Constants on which truth depends (checked)
- Proposition E^τ: $a\le m^2/(4\sigma_E^2)$ and $2aP\le\frac12$; $K_0S_\beta(D_1)\le\sigma_0^2/2$.
- Lemma J₀: $3K_2S_\beta(D'')\le\lambda_0/2$.
- Theorem AU: the threshold for $s$ in (s1); $3M\delta=\eta s^2$; $(p-1)s-4>4r$; the overlap count 4 in §8 (iii) for $s\ge8$.
- §10: $8n^2d^2\le k$ in Proposition J$_{\mathfrak s}$; $pj\le k$ in Proposition E$_{\mathfrak s}$; $\eta_H\ge\eta$ in GU.

All hold. Nothing else was chased.

## 9. Item 7: novelty
**Searches done (Dec 21, 2026; sources only in /tmp).**
- arXiv API (export.arxiv.org), 31 keyword queries. Examples: nodal ∧ "upper tail"; "nodal components" ∧ concentration; "component count" ∧
  Gaussian; "nodal domains" ∧ "large deviation"; "number of nodal" ∧ exponential; "excursion sets" ∧ concentration; Gevrey ∧ Gaussian ∧ zeros;
  "finite range" ∧ nodal; nodal ∧ overcrowding; Bargmann-Fock ∧ components; "topological functionals" ∧ concentration; "Nazarov-Sodin" ∧
  concentration; "level set" ∧ Gaussian ∧ "upper tail"; nodal ∧ "large deviations"; and math.PR abstract queries (nodal ∧ concentration / deviation /
  tail; excursion ∧ components ∧ concentration).
- arXiv author queries in math.PR for Muirhead, McAuley, Beliaev, Vanneuville, Lakshmi Priya, Feldheim, Sodin, Wigman, Gayet, Ancona, Letendre,
  Stecconi, Severo, Kiro, Hegde, Gass, Dembo, Zeitouni.
- Citation lists from a public citation index (OpenAlex was rate-limited at the time), years ≥ 2023, of: Basu–Dembo–Feldheim–Zeitouni
  arXiv:1709.06760 (18 citing works), Nazarov–Sodin arXiv:1507.02017 (178) and arXiv:0706.2409 (234), Lakshmi Priya arXiv:2012.10302 (7), McAuley
  arXiv:2601.04002 (2), Rivera–Vanneuville arXiv:1711.05009 (36), Beliaev–Muirhead–Rivera arXiv:1811.08169 (27). Titles screened; abstracts read
  where relevant.
- Read in full or in the relevant parts (TeX sources in /tmp): McAuley arXiv:2601.04002 v2 and Lakshmi Priya arXiv:2012.10302.

**Findings.**
- **McAuley, arXiv:2601.04002.**
  - Corollary 2.5 gives two-sided *superpolynomial* bounds $O(R^{-N})$ on boxes under Basic, Smooth ($K\in C^\infty$) and CovDecay-Pol(β) for
    **all** β>d. This covers (E1), (E2) and compactly supported $C^\infty$ kernels, but not (E3).
  - Theorem 2.4 gives polynomial bounds ($n\ge2$).
  - The only exponential bounds in the paper are the quoted lower-tail results of Rivera–Vanneuville and Beliaev–Muirhead–Rivera. The paper calls
    the exponential question open.
  - The constructor's reading is correct except for the $n\ge2$ detail (F3(a)).
- **Lakshmi Priya, arXiv:2012.10302.** Eigenfunction fields only; speed $R$ is sharp for the planar monochromatic wave (Theorems 1.6 and 1.8). That
  field is not of the form $q*W$ with $q\in L^2$, so there is no overlap.
- **Rivera–Vanneuville; Beliaev–Muirhead–Rivera.** Lower tail only (and the Cramér-type obstruction behind sheet item (3)).
- **Basu–Dembo–Feldheim–Zeitouni, arXiv:1709.06760.** One variable: exponential concentration of zeros under compact spectral support or exponential
  spectral moments. Class $\mathcal A$ is the planar analogue (Remark 1.1 after F1), and Proposition E^τ transplants their §§3–4 mechanism, as the
  file says.
- **Feldheim–Feldheim–Lakshmi Priya, arXiv:2303.14808.** One-variable zero overcrowding and undercrowding.
- **Others.** Beliaev–McAuley–Muirhead (arXiv:2205.09085, arXiv:2303.07823), McAuley arXiv:2403.03033 and Cheng–Liu–Shao–Xu arXiv:2610.37240 give
  CLTs and covariance formulas without tails. Ancona–Gass–Letendre–Stecconi arXiv:2501.10226 treats cumulants of local functionals. Hegde
  arXiv:2612.12353 treats hole probabilities.
- No 2024–2026 work found gives an exponential or stretched-exponential *upper* tail for nodal component counts of a planar field other than
  eigenfunction fields and this repository's (unpublished, verified) Bargmann–Fock result, sheet items (5)–(6).

**Verdict: NEW AS FAR AS WE CAN TELL** (concurs with the file) for AU, AC, AL, AL′, GU, GC, GL, GL′.
- **What is new:** the edge and box tail inputs for non-Bargmann–Fock kernels (Propositions E^τ, J^τ, E$_{\mathfrak s}$, J$_{\mathfrak s}$, Lemma H$_\gamma$), and
  the transplant of the BF-B scheme to power-law covariances and to non-analytic (Gevrey, including compactly supported Gevrey) kernels.
- **What is standard:** summing tile counts for a finite-range approximation (BDFZ in one dimension; the paper in the plane), and low-degree
  approximation (Diatta–Lerario, Ancona; Gayet–Welschinger), which must be credited (F4).

## 10. Numerics (evidence only)
`code_audit_A/audit_checks.py` runs in 4 s with at most 2 threads, under `nice -n 10`; its output is `code_audit_A/audit_checks_output.txt` (15 kB).
- **A1, (E3) on the tube.** For γ∈{1.2, 2, 3.5} and τ∈{0.5, 0.9, 0.99} on a grid: $\operatorname{Re}(1+z\cdot z)\ge1-\tau^2+|x|^2$ holds. The first bound in the
  file is attained (max ratio 1.000000), and the second holds with margin (ratios 0.09–0.85). Also $|q(0,it)|=(1-t^2)^{-\gamma}$, which is
  $2.5\cdot10^7$ at $t=0.9999$ for γ=2. So τ<1 is sharp.
- **A2, Remark 1.1 for (E3).** The closed form agrees with Hankel quadrature (relative difference $\le5.1\cdot10^{-9}$). The corrected complex shift
  reproduces $\hat q$ (relative difference $\le1.2\cdot10^{-10}$). The bound holds with ratio $\le0.443$, and the weighted transform is unbounded for
  τ′>1.
- **A3, Lemma P.** Densest $D$-separated configuration (triangular lattice, rigorous tail bound) for D∈{1, 1.5, 3, 10} and β∈{2.05, …, 8}, and jammed
  random sequential adsorption sets: worst ratio 0.078 (first inequality) and 0.076 ($b$-version).
- **A4, Lemmas D and Col.** Lemma D on $N_0$-per-square families (centres, random interior points, clusters at vertices): worst ratio 0.767. Greedy
  colouring with $P=N_0(\lfloor2D\rfloor+2)^2$: at most $P$ colours and $D$-separated classes in all nine cases.
- **The constructor's code.** `code_A/check_lemmas.py`, run from a copy in /tmp, reproduces `check_lemmas_output.txt` byte for byte.

These numerics test the elementary lemmas and the example. They are not part of any proof.

## 11. Text I would accept on the N095 sheet
> *Analytic and Gevrey kernels* (target `analytic-upper-tail`; constructor A, hostile audit A: VALID WITH FIXES). Let $q$ be real and extend
> holomorphically to a tube $\{|\operatorname{Im}z|<\tau\}\subset\mathbb C^2$ with $|q(x+iy)|\le A(1+|x|)^{-\beta}$, β>2. Examples: Gaussian kernels
> (including Bargmann–Fock), $\operatorname{sech}x_1\operatorname{sech}x_2$, and $(1+|x|^2)^{-\gamma}$ with γ>1, whose covariance decays only like
> $|x|^{-2\gamma}$. Then $\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le Ce^{-cR}$, so with (1) the count concentrates at speed $R$ in
> both directions. Moreover, the number of components of diameter $\ge\delta$ exceeds $(\nu+\varepsilon)\operatorname{vol}S(R)$ with probability
> $\le7e^{-cR^2}$, where ν counts all components. If instead $|\partial^\alpha q(x)|\le AB^{|\alpha|}(|\alpha|!)^{\mathfrak s}(1+|x|)^{-\beta}$ for all α
> (Gevrey order $\mathfrak s\ge1$; for $\mathfrak s>1$ this includes compactly supported Gevrey kernels, hence some finite-range fields), the same
> holds at speeds $R^{1/\mathfrak s}$ (upper tail) and $R^{2/\mathfrak s}$ (large components).
>
> *Credit.* The proofs transplant (5)–(6). Zeros on edges use the one-dimensional mechanism of Basu–Dembo–Feldheim–Zeitouni (Jensen's formula and
> Borell–TIS for the complexified field, or Taylor–Rolle remainders in the Gevrey case). The count in one box uses low-degree approximation
> (Diatta–Lerario, Ancona; Gayet–Welschinger). The lower tail is (1). New as far as we can tell: previously only superpolynomial two-sided bounds
> were known for smooth covariances decaying faster than every power (McAuley), and exponential upper tails only for eigenfunction fields
> (Lakshmi Priya).
>
> *Still open.* Speed $R^2$ for any field $q*W$, Bargmann–Fock included; for finite-range fields this would require exponential tails for the
> count in one unit square, by (3). Any exponential speed for kernels outside every Gevrey class (for example $C^\infty$ kernels that are not
> Gevrey, or kernels of finite smoothness). Optimality of the speeds $R$ and $R^{1/\mathfrak s}$.

## 12. What was read
- **Repository:** `targets/ROLES.md`; `constructor_A.md` and `code_A/`; the N095 sheet (`problems/N095-*/problem.tex`); BF-B (version 2) and its
  audit `targets/nodal-concentration-bf/audit_hostile_B.md`; BF-A Lemmas 1–4 and (F1)–(F8); and the paper `paper/nodal-concentration-bf/main.tex`:
  Lemmas wn, NS, morrey, remainder, hoeffding, convex, stab, cor:count, fewbad, sigma, Proposition mean, Proposition prop:necessary and its proof,
  and the proofs of Theorems thm:lower and thm:upper.
- **Not read:** the files listed at the top.
- **Third-party (in /tmp only):** McAuley arXiv:2601.04002 v2 (TeX), Lakshmi Priya arXiv:2012.10302 (TeX), and arXiv abstracts for the search above.

## Confirmation of version 2
04:45 PT, Mon Dec 21 2026. Checked: `constructor_A.md` version 2, **md5 `4a92c13e8153f875d6af655279819f1b`** (769 lines), against version 1
(md5 `3da34340…`, 760 lines, commit 56da91c8) with `git diff 56da91c8` (read-only).

**Verdict: CONFIRMED.** Each of F1–F4 is applied as specified, in this audit's wording. Nothing else changed, and there is no new mathematics.
- **F1** (Remark 1.1, lines 117–119). $x+ty$ becomes $x+ity$ in $I(t)$, in the Cauchy estimate, in the derivative (now with the factor $iy_k$), in the
  integral of $\partial_{x_k}$, and in $g(\cdot+ity)$. No real shift is left.
- **F2.** Applied in the §0 table (line 40), the §10 title (line 455, the optional change) and Theorem GU (lines 616–617). The other mentions of
  finite range concern $F_r$, compactly supported Gevrey kernels (Remark 10.2 at lines 658–661, and line 744) or the open problem, and are
  correct.
- **F3.** (a) at line 134; (b)–(d) at lines 140–144. The overcrowding paper is now dated 2023.
- **F4.** Inserted verbatim in §2 (lines 147–149) and at the end of the §12.2 list (lines 734–736).
- **Check.** Applying the F1–F4 replacements of §1 verbatim to version 1, plus the constructor's one-line status entry (line 12, bookkeeping only),
  reproduces version 2 byte for byte. So the diff (20 insertions, 11 deletions) contains nothing else. The script was kept in /tmp only.

With the fixes applied, version 2 is VALID: AU, AC, AL, AL′, GU, GC, GL and GL′ are all VALID.
