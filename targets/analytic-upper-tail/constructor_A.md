# Constructor A — `analytic-upper-tail` (N095(a)): the upper tail beyond Bargmann–Fock

Curated by Paata Ivanisvili. Role: constructor A, continuation run (rules of `targets/ROLES.md`). Started 2026-12-21 03:05 PT.
Target: the item of the N095 sheet's "Still open" paragraph "the upper tail at any exponential speed for fields $q*W$ other than the
Bargmann–Fock field", for analytic kernels (`targets/SEVENTH_PASS_CANDIDATES.md` §5, rank 5).
Tags (ROLES): **[proved]** = complete proof in this file, not yet audited; **[conditional on X]**; **[numerical]** = evidence, not proof;
**[failed]**; **[sketch]** = argument outlined, not checked line by line.
References: **BF-A**, **BF-B** = `targets/nodal-concentration-bf/constructor_A.md`, `targets/nodal-concentration-bf/constructor_B.md` (version 2);
**audit** = `targets/nodal-concentration-bf/AUDIT.md`; **paper** = `paper/nodal-concentration-bf/main.tex` (lemma labels as there).

## Status log (PT)
**Version 2 (04:42 PT):** applies exactly the required fixes F1–F4 of `audit_hostile_A.md` §1, in the audit's wording; nothing else changed (version 1: md5 `3da34340…`, 760 lines). F1: proof of Remark 1.1 (imaginary contour shift). F2: finite-range wording (§0 table, §10 title, Theorem GU). F3: literature details in §2. F4: credit for the low-degree approximation (§2, §12.2).
- 03:05 Started. Read `targets/ROLES.md`, `targets/SEVENTH_PASS_CANDIDATES.md` §5, the N095 sheet, BF-A, BF-B, the audit,
  `audit_hostile_B.md`, the paper §§2–7.
- 03:10 Folder created. Literature search (arXiv API, OpenAlex citation lists, one web search); McAuley's TeX source read in /tmp.
- 03:20 Literature done (§2): NEW AS FAR AS WE CAN TELL. Decision: no analytic cut-off is needed (§3, item D26). Writing §§1–3.
- 03:30 §§0–3 written (summary, setting, literature, dictionary). Writing §4 (tools), §5 (Proposition E^τ), §6 (Proposition J^τ).
- 03:35 §§4–9 written: tools, Propositions E^τ and J^τ, Theorems AU and AL, Corollaries AC and AL′, remarks. Checked §7 against BF-B §8 line by line.
  Writing §10 (Gevrey kernels, including finite-range fields).
- 03:45 §10 written (Lemmas G0, Θ, R, H$_\gamma$; Propositions E$_{\mathfrak s}$, J$_{\mathfrak s}$; Theorems GU, GL). Writing numerics (`code_A/`), §11, §12.
- 03:50 Numerics run (`code_A/check_lemmas.py`, 10 s; all checks pass). §§11–12 written (claim ledger, reuse, obstacles, missing statement).
  Starting a line-by-line self-check of §§4–10.
- 03:55 Self-check done: Lemmas A1, P, D, Col, J₀, Θ, R, H$_\gamma$, Propositions E^τ, J^τ, E$_{\mathfrak s}$, J$_{\mathfrak s}$, Theorems AU, AL, GU, GL re-verified against
  BF-B §§5–9 and paper Lemmas wn, NS, morrey; no gap found. Wording fixed in §0, Remarks 9.3 and 10.2. Numerics re-run, output identical. **Final.**

## 0. Results summary
**Class.** $\mathcal A$ is the set of real $q\not\equiv0$ on $\mathbb R^2$ that extend holomorphically to a tube $T_\tau=\{x+iy\in\mathbb C^2:|y|<\tau\}$
with $|q(x+iy)|\le A(1+|x|)^{-\beta}$ on $T_\tau$, for some $\tau>0$, $A<\infty$, $\beta>2$ (§1). Only the bound for $q$ itself is assumed. The bounds
for all $\partial^\alpha q$ then hold on $T_{\tau/2}$ (Lemma 0), so $\mathcal A$ contains the class in the task statement, and $\mathcal A\subset$(W1)–(W3).
Examples: Bargmann–Fock and its anisotropic versions $e^{-x^{\mathsf T}Mx}$, $\operatorname{sech}x_1\operatorname{sech}x_2$, and $(1+|x|^2)^{-\gamma}$ with $\gamma>1$, whose covariance decays only like $|x|^{-2\gamma}$.
Throughout, $F=q*W$, ν is its Nazarov–Sodin constant ($\nu>0$), $S$ is a bounded open convex set with $0\in S$, and $S(R)=RS$.

| item | statement | tag |
|---|---|---|
| (a) | **Theorem AU.** For $q\in\mathcal A$ and every ε>0: $\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le Ce^{-c\sqrt{\operatorname{vol}S(R)}}=Ce^{-c\sqrt{\operatorname{vol}S}\,R}$, $R\ge R_0$ (§7) | [proved] |
| (b) | **Theorem AL.** For $q\in\mathcal A$, ε>0, δ∈(0,1]: $\mathbb P\{N^{\ge\delta}_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le7e^{-c\operatorname{vol}S(R)}$ (speed $R^2$; ν counts all components) (§8) | [proved] |
| (c) | **Corollary AC.** For $q\in\mathcal A$: $\mathbb P\{|N_S(R;F)-\nu\operatorname{vol}S(R)|>\varepsilon\operatorname{vol}S(R)\}\le Ce^{-c\sqrt{\operatorname{vol}S(R)}}+2e^{-c\operatorname{vol}S(R)}$ (with BF-A Theorem 1 = paper Theorem 1.1) (§7) | [proved] |
| (b′) | **Corollary AL′.** For $q\in\mathcal A$, only components of diameter $<\delta$ can obstruct speed $R^2$ for the upper tail (§8) | [proved] |
| tools | **Proposition E^τ** (joint exponential moments of zeros on families of axis-parallel segments) and **Proposition J^τ** (joint tails $e^{-c\sqrt k}$ of box counts), for $q\in\mathcal A$ (§§5–6) | [proved] |
| beyond | **Theorems GU, GL** (§10): for Gevrey kernels, $|\partial^\alpha q(x)|\le AB^{|\alpha|}(|\alpha|!)^{\mathfrak s}(1+|x|)^{-\beta}$ for all α, with $\mathfrak s\ge1$. Compactly supported Gevrey kernels exist for every $\mathfrak s>1$ (Lemma G0), so some finite-range fields are included (not all: a $C_c^\infty$ kernel need not be Gevrey). Upper tail $\le Ce^{-c(\operatorname{vol}S(R))^{1/(2\mathfrak s)}}$ (speed $R^{1/\mathfrak s}$); large components $\le Ce^{-c(\operatorname{vol}S(R))^{1/\mathfrak s}}$ (speed $R^{2/\mathfrak s}$); two-sided Corollary GC | [proved] |

**Dictionary (§3).** Every Bargmann–Fock-specific step of BF-B/BF-A is listed with its replacement (26 items). The changes are these.
- The complexification lives on the tube $T_{\tau/2}$ only, so Cauchy estimates are used on polydiscs of radius $\le\ell_\tau=\min(1,\tau/4)$.
- The Gaussian decay of correlations is replaced by the decay $(1+|\cdot|)^{-\beta}$, which is uniform in the imaginary parts, together with two packing lemmas.
- Rotation invariance is dropped.
- Unit variances are replaced by $\|q\|_2^2$ and $\lambda_{\min}$ of the covariance of $(F,\nabla F)$.
- In Proposition J the big boxes are tiled by small boxes plus grid edges.
**No analytic cut-off is needed.** The decoupling uses the finite-range piece $F_r=(q\chi_r)*W$ as before, while analyticity is used only for $F$ itself,
in Propositions E^τ and J^τ, whose proofs use a single Borell–TIS supremum and Gershgorin bounds, never independence.

**Literature (§2): NEW AS FAR AS WE CAN TELL.** McAuley (arXiv:2601.04002 v2, Corollary 2.5) gives two-sided $O(R^{-N})$ for every $N$, on boxes,
for $C^\infty$ fields whose covariance and its gradient decay faster than every power. For a fixed power decay $|x|^{-\beta}$ his Theorem 2.4(2) gives only polynomial
bounds. No exponential or stretched-exponential upper tail at any speed was found for nodal component counts of a planar field that is not an eigenfunction field,
other than this repository's verified Bargmann–Fock Theorem B (sheet item (5)).

**Missing statements (§12.4).** For items (a)–(c) on the class $\mathcal A$, nothing is missing. The upper tail at speed $R^2$ remains open for every
field of the class, Bargmann–Fock included, and the missing statement is the one of BF-B §10:
- the weakest sufficient one is (OBT), joint exponential tails of box counts;
- a stronger, more concrete one is (MEP$_{\rm joint}$), joint exponential tails for extrema with tiny values.

Their reduction to the speed $R^2$ transfers to $\mathcal A$ (Remark 9.2, [sketch]).
**Numerics (§11, `code_A/`).** Checks of the explicit inequalities: Lemma P, the convolution bound, Lemma 0 on the examples, and the power-law covariance
of (E3). These are evidence for the constants only. Claim ledger: §12.1. BF lemmas reused verbatim or changed: §3 and §12.2.

## 1. Setting
**Field.** $W$ is white noise on $\mathbb R^2$ (an isonormal Gaussian process on $L^2(\mathbb R^2)$) and $F=q*W$, $F(x)=W(q(x-\cdot))$. The sheet's hypotheses,
verbatim (`problems/N095-*/problem.tex`, §Our progress; $q$ real-valued):
- (W1) $q\in C^3(\mathbb R^2)$ and $\partial^\alpha q\in L^2(\mathbb R^2)$ for every multi-index α with $|\alpha|\le3$;
- (W2) $|q(x)|\le A(1+|x|)^{-\beta}$ for all $x$, for some $A<\infty$ and $\beta>2$;
- (W3) $q\not\equiv0$.

Under (W1)–(W3), $F$ is stationary with $C^2$ paths and $\nu>0$ (paper, Lemma NS(a)). Notation as in BF-B §1:
- $\Lambda(x,t)=x+[-t/2,t/2]^2$;
- $N(u;A)$ is the number of components of $Z(u)$ contained in $A$; $N_S(R;F)=N(F;S(R))$;
- $E_\eta(u;Q)$ is the number of local extrema $x\in Q$ of $u$ with $0<|u(x)|\le\eta$;
- $\mathrm{Crit}_\mu$, $F_r=(q\chi_r)*W$, $G_r=F-F_r$, $U_i=i+[0,1]^2$;
- $\mathcal E_h$ is the set of edges of the lattice $h\mathbb Z^2$.

**The analytic class.** For $\tau>0$, $A<\infty$, $\beta>2$ let $\mathcal A(\tau,A,\beta)$ be the set of real-valued $q\not\equiv0$ on $\mathbb R^2$ that are restrictions of
holomorphic functions (again denoted $q$) on the tube $T_\tau=\{x+iy:x,y\in\mathbb R^2,|y|<\tau\}\subset\mathbb C^2$ with
$$|q(x+iy)|\le A(1+|x|)^{-\beta}\qquad(x+iy\in T_\tau).\tag{H}$$
$\mathcal A=\bigcup_{\tau,A,\beta>2}\mathcal A(\tau,A,\beta)$. The task's hypothesis is $|\partial^\alpha q(x+iy)|\le A(1+|x|)^{-\beta}$ on $T_\tau$ for $|\alpha|\le2$. It contains the case
$\alpha=0$, so it implies $q\in\mathcal A$; no derivative bound and no change of β is needed (Lemma 0).
Notation: $\tau_1=\tau/2$; $\ell_\tau=\min(1,\tau/4)$; $c_\beta=\int_{\mathbb R^2}(1+|x|)^{-\beta}dx=2\pi/((\beta-1)(\beta-2))$; $c_{2\beta}=\int(1+|x|)^{-2\beta}dx$;
for $z\in\mathbb C^2$, $z=a+ib$ with $a,b\in\mathbb R^2$ and $|z|^2=|a|^2+|b|^2$; $D(c,\rho)=\{z\in\mathbb C^2:|z_k-c_k|\le\rho,\ k=1,2\}$ is the closed polydisc;
$u\cdot u=u_1^2+u_2^2$ for $u\in\mathbb C^2$; $\sigma_0^2=\|q\|_2^2$.

**(C) Convolution bound** (paper, proof of Lemma sigma). For $a,c\in\mathbb R^2$: $\int(1+|a-y|)^{-\beta}(1+|c-y|)^{-\beta}dy\le2^{\beta+1}c_\beta(1+|a-c|)^{-\beta}$.
(Split according to $|y-c|\ge|a-c|/2$ or $|y-a|\ge|a-c|/2$; on the first part $(1+|c-y|)^{-\beta}\le2^\beta(1+|a-c|)^{-\beta}$, on the second likewise.)

**Lemma 0 [proved].** Let $q\in\mathcal A(\tau,A,\beta)$. For every multi-index α and $z=x+iy\in T_{\tau_1}$,
$$|\partial^\alpha q(z)|\le A_\alpha(1+|x|)^{-\beta},\qquad A_\alpha:=\alpha!\,(4/\tau)^{|\alpha|}(1+\tau)^\beta A .$$
Hence $q|_{\mathbb R^2}$ is real-analytic, $\partial^\alpha q|_{\mathbb R^2}\in L^1\cap L^2$ for every α, and $q$ satisfies (W1)–(W3) with the same β.
*Proof.* Let $\rho_0=\tau/4$ and $w\in D(z,\rho_0)$. Then $|\operatorname{Im}w-y|\le\sqrt2\rho_0<\tau/2$, so $|\operatorname{Im}w|<\tau$ and $D(z,\rho_0)\subset T_\tau$. Also
$|\operatorname{Re}w-x|\le\sqrt2\rho_0<\tau$, so $1+|x|\le(1+|\operatorname{Re}w|)(1+\tau)$ and, by (H), $|q(w)|\le A(1+\tau)^\beta(1+|x|)^{-\beta}$. Cauchy's estimate on the
polydisc ($|\partial^\alpha q(z)|\le\alpha!\rho_0^{-|\alpha|}\max_{D(z,\rho_0)}|q|$, from Cauchy's formula on the distinguished boundary) gives the bound. A restriction of a
holomorphic function is real-analytic; $(1+|x|)^{-\beta}\in L^1\cap L^2$ as $\beta>2$; (W2) is (H) at $y=0$; (W3) holds by definition. $\square$

*Remarks.* (i) β>2 is used as in the verified lower tail: $c_\beta<\infty$ in (C), and summability of $(1+|x|)^{-\beta}$ over planar separated sets (Lemma P).
(ii) Analyticity enters only through Cauchy estimates for the complexified field on polydiscs of a fixed radius around real points (Lemma A1). §10
replaces them by Gevrey bounds and real-variable remainders.

**Examples [proved; elementary].**
- (E1) $q(x)=e^{-x^{\mathsf T}Mx}$ with $M$ real symmetric positive definite: $|q(x+iy)|=e^{-x^{\mathsf T}Mx+y^{\mathsf T}My}\le e^{\|M\|\tau^2}e^{-\lambda_{\min}(M)|x|^2}$, so $q\in\mathcal A(\tau,A,\beta)$
  for every τ and β. Bargmann–Fock is $M=I$ with the factor $\sqrt{2/\pi}$; likewise $P(x)e^{-|x|^2}$ and $\cos(\omega\cdot x)e^{-|x|^2}$ (with $P$ a polynomial).
- (E2) $q(x)=\operatorname{sech}x_1\operatorname{sech}x_2$, $\tau<\pi/2$: $|\cosh(x_k+iy_k)|^2=\sinh^2x_k+\cos^2y_k$, and $|y_k|<\tau$, so $|\cosh(x_k+iy_k)|\ge\max(|\sinh x_k|,\cos\tau)\ge c_\tau e^{|x_k|}$
  and $|q(x+iy)|\le c_\tau^{-2}e^{-|x|}$.
- (E3) $q(x)=(1+|x|^2)^{-\gamma}$, $\gamma>1$, $\tau<1$. On $T_\tau$, $\operatorname{Re}(1+z\cdot z)=1+|x|^2-|y|^2\ge1-\tau^2+|x|^2>0$. So $q(z)=(1+z\cdot z)^{-\gamma}$ (principal branch) is
  holomorphic and $|q(z)|\le(1-\tau^2+|x|^2)^{-\gamma}\le(2/(1-\tau^2))^\gamma(1+|x|)^{-2\gamma}$, i.e. $q\in\mathcal A(\tau,(2/(1-\tau^2))^\gamma,2\gamma)$. Here $q>0$, so
  $K(x)=\int q(x+w)q(w)dw\ge\int_{|w|\le1}q(x+w)q(w)dw\ge\pi2^{-\gamma}(1+(|x|+1)^2)^{-\gamma}$. The covariance therefore decays only like $|x|^{-2\gamma}$,
  and McAuley's superpolynomial corollary does not apply (§2).
- Not in $\mathcal A$: compactly supported $q$ (identity theorem; see §10), and kernels whose spectral density decays only polynomially (by the next remark).

**Remark 1.1 (spectral form) [proved].** If $q\in\mathcal A(\tau,A,\beta)$ and $0<\tau'<\tau$, then $|\hat q(\lambda)|\le Ac_\beta e^{-\tau'|\lambda|}$, where $\hat q(\lambda)=\int q(x)e^{-i\lambda\cdot x}dx$. So the
spectral density $|\hat q|^2$ of $F$ decays exponentially, and $\mathcal A$ is a planar analogue of the "exponential spectral moments" case of Basu–Dembo–Feldheim–Zeitouni.
*Proof.* Fix $\lambda\ne0$, put $y=-\tau'\lambda/|\lambda|$, $g(z)=q(z)e^{-i\lambda\cdot z}$ (holomorphic on $T_\tau$) and $I(t)=\int g(x+ity)dx$, $t\in[0,1]$. Cauchy estimates on
polydiscs of radius $(\tau-\tau')/(2\sqrt2)$ (as in Lemma 0) give $|\partial^\alpha q(x+ity)|\le C(1+|x|)^{-\beta}$ for $|\alpha|\le1$, so differentiation under the integral is
allowed. By holomorphy, $\frac{d}{dt}g(x+ity)=\sum_k iy_k(\partial_{z_k}g)(x+ity)=\sum_k iy_k\partial_{x_k}[g(x+ity)]$, and $\int\partial_{x_k}[g(x+ity)]dx=0$ because $g(\cdot+ity)$ and its
gradient are integrable. So $I(1)=I(0)=\hat q(\lambda)$ and $|I(1)|\le\int A(1+|x|)^{-\beta}e^{\lambda\cdot y}dx=Ac_\beta e^{-\tau'|\lambda|}$. $\square$

## 2. Literature check (2026-12-21, 03:10–03:20 PT)
**Searches.**
- arXiv API (export.arxiv.org, all categories, newest first), with the queries nodal ∧ concentration ∧ Gaussian; "component count" ∧ Gaussian; "nodal components" ∧ tail; "nodal domains" ∧ "large deviation"; "number of nodal" ∧ exponential; Bargmann-Fock ∧ nodal; "excursion sets" ∧ concentration; "topological functionals"; nodal ∧ overcrowding; "level sets" ∧ deviation ∧ components.
- OpenAlex: all 22 works citing Nazarov–Sodin 2016 published since 2025-06-01 (titles checked); all works citing Lakshmi Priya's
  AIHP paper (5) and McAuley's arXiv:2601.04002 (2); a keyword search over 2024–2026.
- One general web search. Its summary claimed an exponential upper bound in McAuley's paper. That claim is false: the only exponential bounds in his paper (introduction) are the quoted lower-tail results of Rivera–Vanneuville and Beliaev–Muirhead–Rivera.

**McAuley, arXiv:2601.04002 v2 (TeX source read).**
- *Assumptions.* Basic: $d\ge2$, $f$ stationary, $\operatorname{Var}f(0)=1$, $C^4$ paths, $\sup_{|\alpha|\le2}|\partial^\alpha K(x)|\to0$, and the spectral support contains an open set. Smooth: $K\in C^\infty$. CovDecay-Pol(β): $\sup_{|\alpha|\le1}|\partial^\alpha K(x)|=O(|x|^{-\beta})$ for some $\beta>d$.
- *Theorem 2.4 (centred moments)*, for bounded level-set functionals Φ such as the component count, on boxes $\Lambda_R$. Part (2): for $d=2$ and $\beta>2(n+1)$, $\mathbb E[\bar\Phi(\Lambda_R)^{2n}]=O(R^{14n/5+\epsilon})$.
- *Corollary 2.5 ("Superpolynomial concentration")*: in the setting of Theorem 2.4, if CovDecay-Pol(β) holds **for all β>d**, then $\mathbb P(|\bar\Phi(\Lambda_R)|>\epsilon R^d)=O(R^{-N})$ for every $N$. This is two-sided and superpolynomial, not exponential.
- *For the class $\mathcal A$.* The covariance $K$ of $F$ and $\nabla K$ decay like $(1+|x|)^{-\beta}$ (Lemma A2), and for (E3) not faster.
  - If $q$ decays faster than every power (E1, E2), Corollary 2.5 gives $O(R^{-N})$.
  - For (E3) with fixed γ: if γ>3, Theorem 2.4(2) with integers $2\le n<\gamma-1$ and Markov's inequality give $O(R^{-6n/5+\epsilon})$; if $1<\gamma\le3$, only Theorem 2.3 (variance asymptotics, under CovDecay-Int) applies, and Chebyshev's inequality gives $O(R^{-2})$.
  - Theorem AU and Corollary AC give $e^{-cR}$ in both cases.

**Other work found (none gives an upper tail for a non-eigenfunction planar field).**
- Lakshmi Priya (AIHP 2026; arXiv:2012.10302): eigenfunction fields; speed $R$ is sharp for the planar monochromatic wave (Theorems 1.6 and 1.8 there).
- Beliaev–McAuley–Muirhead (arXiv:2205.09085 v2) and their covariance formula: variance and CLT, no tails.
- M. McAuley, arXiv:2403.03033 (2024), "Three central limit theorems for the unbounded excursion component of a Gaussian field": CLTs, no tail bounds.
- Y. Cheng, S.-H. Liu, Q.-M. Shao, J.-Y. Xu, arXiv:2610.37240 (Oct. 2026), "Three quantitative central limit theorems for the unbounded excursion component of a Gaussian field": CLTs, no tail bounds.
- A. Hegde, arXiv:2612.12353 (Dec. 2026), "Critical point holes in smooth Gaussian fields": hole probabilities, i.e. lower-tail type.
- N. Feldheim, O. Feldheim, Lakshmi Priya, arXiv:2303.14808 (2023), "A sharp transition in zero overcrowding and undercrowding": one variable.
- M. Ancona, L. Gass, T. Letendre, M. Stecconi, arXiv:2501.10226 (2025), "Zeros and critical points of Gaussian fields: cumulants …": local functionals.
- In one variable, Basu–Dembo–Feldheim–Zeitouni (arXiv:1709.06760) prove exponential concentration of zeros under exponential spectral moments.
  Proposition E^τ is the planar version of their §§3–4 mechanism, as in BF-B.
- The bound for the count in one box by low-degree approximation (BF-B Lemma T and Proposition J, hence Lemma J₀, Proposition J^τ and Proposition J$_{\mathfrak s}$ here)
  follows the mechanism of Diatta–Lerario (Theorem 8 of the arXiv version, arXiv:1812.10137) and Ancona (Theorem 1.5, arXiv:2009.11951) in the rarefaction literature for
  Kostlan polynomials, which began with Gayet–Welschinger (Theorem 1). Those results concern counts of the order of the maximal count, not concentration near $\nu\operatorname{vol}$.

**Verdict: NEW AS FAR AS WE CAN TELL.** We found no exponential or stretched-exponential upper tail for nodal component counts of any planar field other
than eigenfunction fields and the Bargmann–Fock field. The Bargmann–Fock result is this repository's verified Theorem B (sheet item (5)), which is unpublished.
Theorem AU and Corollary AC extend it to $\mathcal A$; Theorems GU and GL (§10) go further. (The sibling target `targets/kostlan-upper-tail/`, N095(b),
treats Kostlan's ensemble on spheres, a different setting; it was not used here.)

## 3. Dictionary: Bargmann–Fock-specific steps and their replacements
"Verbatim" means the statement and proof apply word for word to $q\in\mathcal A$ (they use only (W1)–(W3), the decay of $\nabla q$, or nothing about $F$).
"Changed" means a new statement or proof is given here, at the place indicated.

| # | place in the BF files | BF-specific fact used | replacement for $q\in\mathcal A$ | status |
|---|---|---|---|---|
| D1 | BF-B §1 "Field" (l. 57); BF-A §1 | explicit $q=\sqrt{2/\pi}e^{-\lvert x\rvert^2}$, $K=e^{-\lvert x\rvert^2/2}$ | general $q\in\mathcal A$; $K=q*\tilde q$, bounds of Lemma A2 | changed (notation) |
| D2 | BF-B (B1) (l. 64–76) | Ψ **entire** on $\mathbb C^2$; explicit covariances $e^{-(z-w)\cdot(z-w)/2}$; modulus $\le e^{-\lvert a-c\rvert^2/2+\lvert b\rvert^2+\lvert d\rvert^2}$ | Lemma A1: Ψ holomorphic on $T_{\tau_1}$ only; covariances $\int q(z-y)q(w-y)dy$ etc., modulus $\le K_0(1+\lvert a-c\rvert)^{-\beta}$, uniform in the imaginary parts | changed (same proof) |
| D3 | BF-B (B2) (l. 78–80) | stationarity under real translations **and invariance under real rotations** | translations kept (Lemma A1); rotations dropped (D9) | changed |
| D4 | BF-B (B3) (l. 82–86) | Cauchy estimates on $D(c,L)$ for every $L$ | only on $D(x,\ell)$, $\ell\le\ell_\tau$ (Lemma J₀); big boxes are tiled (Proposition J^τ) | changed |
| D5 | BF-B (B3′) (l. 279), used in §10 | polydiscs $D(c,\rho L)$, ρ large | unavailable; only the conditional §10 used it; Remark 9.2 replaces ρ by shrinking the box | changed (conditional part only) |
| D6 | BF-B (B4) (l. 88–89) | $(F,\nabla F)(x)\sim N(0,I_3)$; cross-covariances $\le2e^{-\lvert w\rvert^2/4}$, $C_4e^{-\lvert w\rvert^2/4}$ | Lemma A2: $N(0,\Sigma_3)$, $\Sigma_3=\operatorname{diag}(\sigma_0^2,\Sigma)$, $\lambda_0=\lambda_{\min}\Sigma_3>0$; cross-covariances of derivatives of order $\le2$ bounded by $K_2(1+\lvert w\rvert)^{-\beta}$ | changed |
| D7 | BF-B Prop. E (l. 256–258) | Jensen on the disc of radius 1 ($\phi_e$ entire) | Jensen radius $\ell_\tau$; segments subdivided into pieces of length $\le\ell_\tau$ (Prop. E^τ, Step 0) | changed |
| D8 | BF-B Prop. E (l. 262–263) | $\sigma_h^2=\sup_e\sum_{e'}e^2e^{-(\lvert c_e-c_{e'}\rvert-2)_+^2/2}$ (Gaussian decay; growth $e^{\lvert b\rvert^2+\lvert d\rvert^2}$ from imaginary parts) | $\sigma_E^2=K_0N_0'\Sigma_\beta(2\ell_\tau)$ (Lemma D); no growth in imaginary parts | changed |
| D9 | BF-B Prop. E (l. 264) | $m_h$ independent of $e$ "by stationarity and rotation invariance" | $m^2=\max$ over the two axis directions; translation invariance only | changed |
| D10 | BF-B Prop. E (l. 267–273) | classes mod $p=\lceil4/h\rceil$; row sums $\sum_{\ell\ge4}3(\ell+3)e^{-\ell^2/2}<\frac12$; unit variance; density $\pi^{-\lvert S\rvert/2}$; constant 4 | greedy colouring (Lemma Col) into $D_1$-separated classes, $K_0S_\beta(D_1)\le\sigma_0^2/2$ (Lemma P); diagonal $\sigma_0^2$; density $(\pi\sigma_0^2)^{-\lvert S\rvert/2}$; constant $\varpi=1+4(\pi\sigma_0^2)^{-1/2}$ | changed |
| D11 | BF-B Prop. J Step 1 (l. 294) | Taylor polynomial of $F$ at the centre of $\Lambda(c,L)$, any $L$ | Lemma J₀ for boxes of side $\ell\le\ell_\tau$; Proposition J^τ: $\Lambda(c,L)$ = $n^2$ small boxes + grid edges; min trick | changed |
| D12 | BF-B Prop. J Step 3(α) (l. 300–304) | variance proxy $e^{4L^2}e^{-(\lvert c-c'\rvert-2\sqrt2L)_+^2/2}$ | $K_0(1+(\lvert x-x'\rvert-2\sqrt2\ell)_+)^{-\beta}$, summed by Lemma P | changed |
| D13 | BF-B Prop. J Step 3(κ) (l. 305–307) | $C_4e^{-\lvert x-y\rvert^2/4}$ | $K_2(1+\lvert x-y\rvert)^{-\beta}$ (Lemma A2), summed by Lemma P | changed |
| D14 | BF-B Prop. J Step 3(γ) (l. 308–311) | blocks $I_3$; entries $\le2e^{-\lvert w\rvert^2/4}$; $D_0\ge2\sqrt2(L+2)+20$; density $\pi^{-3\lvert S\rvert/2}$ | blocks $\Sigma_3$; entries $\le K_2(1+\lvert w\rvert)^{-\beta}$; separation from $3K_2S_\beta(D)\le\lambda_0/2$; density $(\pi\lambda_0)^{-3\lvert S\rvert/2}$ | changed |
| D15 | BF-B Prop. J (statement) | $c_J=\log2/24$ for every $L$ | $c_J=\min(\theta_J/4,\log2/(48\sqrt2n))$ with $n=\lceil L/\ell_\tau\rceil$ | changed |
| D16 | BF-B (B10) (l. 106–107); BF-A l. 119; paper l. 363 (after Lemma sigma) | $\lvert\partial_iq(x)\rvert\le A'(1+\lvert x\rvert)^{-3}$ "for BF" | Lemma 0: $\lvert\partial_iq(x)\rvert\le A_{e_i}(1+\lvert x\rvert)^{-\beta}$; paper Lemma sigma applies to $\partial_iG_r$ | changed (input only) |
| D17 | BF-A l. 120 ("For BF explicitly") | $q>0$, $K_{G_r}\le e^{-2r^2}$ | not used anywhere in (a)–(c) | not needed |
| D18 | BF-A Prop. 5; paper Prop. optimal | $K>0$ (positive association, Pitt) | not used; optimality of the lower-tail speed is not claimed for $\mathcal A$ | not needed |
| D19 | BF-B §10.3 (E1), Proposition 10.3 | $\operatorname{Var}\partial^\alpha F=3$ etc., conditional reductions | not used for (a)–(c); transfer of the conditional route: Remark 9.2 [sketch] | not needed |
| D20 | BF-B §3 (LB2 is false) | none (deterministic, polynomials) | — | verbatim |
| D21 | BF-B Lemma T, Lemma C, Lemma S, Lemmas H, H′ | none (deterministic, or abstract) | — | verbatim |
| D22 | BF-A Lemmas 1–4, Prop. 1, Theorem 1, (F1)–(F8); paper Lemmas wn, NS, morrey, remainder, hoeffding, convex, stab, Cor. count, fewbad, sigma | only (W1)–(W3) and, in Lemma sigma, decay of $\nabla q$ | Lemma 0 supplies the hypotheses | verbatim |
| D23 | BF-B (B5)–(B9), (B11) | general facts (Borell–TIS, Schur, Gershgorin, Jensen, Bezout, Sard, Bulinskaya, measurability) | Gershgorin used as $\lambda_{\min}\ge\min_ia_{ii}-\max_i\sum_{j\ne i}\lvert a_{ij}\rvert$, and Weyl's inequality $\lambda_{\min}(X+Y)\ge\lambda_{\min}(X)-\lVert Y\rVert_{\rm op}$ | verbatim |
| D24 | BF-B §8 (proof of Theorem B) | inputs Prop. E ($h=1$), Prop. J ($L=s+4$), Lemma 4 with BF decay of $\partial_iq$ | Prop. E^τ (unit edges, $N_0=4$), Prop. J^τ, Lemma 0 | verbatim with replaced inputs (§7) |
| D25 | BF-B §9 (proof of Theorem B′) | Prop. E at $h=\delta/2$ | Prop. E^τ for subfamilies of $\mathcal E_h$, $N_0=2(\lfloor1/h\rfloor+1)^2$ | verbatim with replaced input (§8) |
| D26 | sheet route (`SEVENTH_PASS_CANDIDATES.md` §5): entire cut-off $q\,e^{-z\cdot z/r^2}$ | — | **not needed**, see below | decided |

**Decision on the analytic cut-off (D26).** In BF-B, analyticity is used only for $F$ itself:
- in Lemma T through the Taylor polynomial of $F$ (Proposition J);
- in Proposition E (Jensen along edges).

Neither proof uses independence: each combines a single Borell–TIS bound for a weighted sum of suprema of $|\Psi|$ with Gershgorin bounds for joint densities of $F$ and $\nabla F$ at separated points. Independence is used only for the truncated counts $\tilde X_j$ and bad-tile indicators $b_j$, which are functions of $F_r=(q\chi_r)*W$ with $\chi_r\in C_c^\infty$ (finite range; paper Lemma wn). The remainder $G_r$ enters only through $\sup|G_r|$ and $\sup|\nabla G_r|$ (paper Lemmas remainder, fewbad, sigma), which need (W1)–(W2) and the decay of $\nabla q$. So the cut-off may stay non-analytic, and nothing in §§4–8 complexifies $F_r$ or $G_r$.

**Reuse summary.**
- **Verbatim:** BF-A Lemmas 1–4, Proposition 1, Theorem 1, (F1)–(F8); BF-B §3, Lemma T, Lemma C, Lemma S, Lemmas H, H′, (B5)–(B9), (B11), and the parts of the proofs of Theorems B and B′ that do not invoke Propositions E or J.
- **Changed:** (B1)–(B4), Proposition E, Proposition J, and the variance and Gershgorin constants everywhere.

## 4. Tools for the class $\mathcal A$
Fix $q\in\mathcal A(\tau,A,\beta)$. Put $A_{(1)}=\max_{|\alpha|=1}A_\alpha$, $A_{(2)}=\max_{|\alpha|=2}A_\alpha$, $A_2=\max_{|\alpha|\le2}A_\alpha$ (Lemma 0), and
$$K_0=2^{\beta+1}c_\beta A^2,\qquad K_2=2^{\beta+1}c_\beta A_2^2,\qquad S_\beta(D)=\frac{64D^{-\beta}}{1-2^{2-\beta}},\qquad\Sigma_\beta(b)=\sum_{t\ge0}\max(1,8t)\,(1+(t-1-b)_+)^{-\beta}.$$

**Lemma A1 (complexification on the tube) [proved; replaces (B1), (B2)].** For $f\in L^2(\mathbb R^2;\mathbb C)$ let $W_{\mathbb C}(f)=W(\operatorname{Re}f)+iW(\operatorname{Im}f)$.
There is a random function Ψ on $T_{\tau_1}$, a.s. holomorphic, with $\Psi(z)=W_{\mathbb C}(q(z-\cdot))$ a.s. for each $z\in T_{\tau_1}$, such that $\Psi|_{\mathbb R^2}$ is a
continuous version of $F$. We use this version of $F$; then a.s. $F\in C^\infty(\mathbb R^2)$ and $\partial^\alpha F=(\partial^\alpha\Psi)|_{\mathbb R^2}$ for every α. For
$z=a+ib$, $w=c+id\in T_{\tau_1}$:
$$\mathbb E\Psi(z)\Psi(w)=\int q(z-y)q(w-y)\,dy,\qquad\mathbb E\Psi(z)\overline{\Psi(w)}=\int q(z-y)\overline{q(w-y)}\,dy,\qquad\text{both of modulus}\le K_0(1+|a-c|)^{-\beta}.$$
The law of Ψ on $C(T_{\tau_1})$ is invariant under the real translations $z\mapsto z+t$, $t\in\mathbb R^2$.
*Proof.* (1) For $z=a+ib\in T_\tau$, $k_z:=q(z-\cdot)$ satisfies $|k_z(y)|\le A(1+|a-y|)^{-\beta}$ by (H), since $z-y=(a-y)+ib\in T_\tau$. So $k_z\in L^2_{\mathbb C}:=L^2(\mathbb R^2;\mathbb C)$.
(2) *$z\mapsto k_z$ is holomorphic and Lipschitz from $T_{\tau_1}$ to $L^2_{\mathbb C}$.* Let $z\in T_{\tau_1}$ and $h\in\mathbb C^2$ with $|h|\le1$ and $z+th\in T_{\tau_1}$ for $t\in[0,1]$.
Taylor's formula along the segment gives $k_{z+h}(y)-k_z(y)-\sum_jh_j(\partial_jq)(z-y)=\sum_{j,l}h_jh_l\int_0^1(1-t)(\partial_j\partial_lq)(z+th-y)dt$. By Lemma 0 and
$(1+|u+v|)^{-\beta}\le(1+|v|)^\beta(1+|u|)^{-\beta}$, its modulus is $\le|h|^2A_{(2)}2^\beta(1+|a-y|)^{-\beta}$ (as $\sum_{j,l}|h_jh_l|\le2|h|^2$). Its $L^2$ norm is therefore $O(|h|^2)$.
The map $h\mapsto\sum_jh_j(\partial_jq)(z-\cdot)$ is complex-linear and bounded into $L^2_{\mathbb C}$ (Lemma 0). So $z\mapsto k_z$ is complex differentiable.
$T_{\tau_1}$ is convex, and the mean value inequality gives $\|k_z-k_w\|_2\le L_q|z-w|$ with $L_q=\sqrt2A_{(1)}c_{2\beta}^{1/2}$.
(3) $\Psi_0(z):=W_{\mathbb C}(k_z)$ has $\mathbb E|\Psi_0(z)-\Psi_0(w)|^2=\|k_z-k_w\|_2^2\le L_q^2|z-w|^2$. The real and imaginary parts of increments are centred Gaussian, so
$\mathbb E|\Psi_0(z)-\Psi_0(w)|^6\le CL_q^6|z-w|^6$. The Kolmogorov–Chentsov theorem on $\mathbb C^2\cong\mathbb R^4$ (exponent 6>4) then gives a continuous version Ψ on $T_{\tau_1}$.
(4) *Holomorphy.* This is verbatim the argument of BF-B (B1), with "closed polydiscs with rational centre and radius" replaced by "closed polydiscs $D\subset T_{\tau_1}$ with rational
centre and radius". On a neighbourhood of such a $D$ the map $z\mapsto k_z$ is holomorphic, so Cauchy's formula holds as a Bochner integral in $L^2_{\mathbb C}$; it commutes with the
isometry $W_{\mathbb C}$; and the interiors of countably many such $D$ cover $T_{\tau_1}$.
(5) For $x\in\mathbb R^2$, $k_x$ is real, so $\Psi(x)=W(q(x-\cdot))=F(x)$ a.s.; hence $\Psi|_{\mathbb R^2}$ is a continuous version of $F$. The restriction of a holomorphic function to
$\mathbb R^2$ is real-analytic, and its real partial derivatives are the complex ones.
(6) Expanding real and imaginary parts and using $\mathbb EW(u)W(v)=\langle u,v\rangle$ gives $\mathbb EW_{\mathbb C}(f)W_{\mathbb C}(g)=\int fg$ and $\mathbb EW_{\mathbb C}(f)\overline{W_{\mathbb C}(g)}=\int f\bar g$.
With $f=k_z$, $g=k_w$, (H) and (C) give the moduli bound $A^2\int(1+|a-y|)^{-\beta}(1+|c-y|)^{-\beta}dy\le K_0(1+|a-c|)^{-\beta}$.
(7) $k_{z+t}=k_z(\cdot-t)$, and translation is a unitary map of $L^2$ that preserves real functions. So the real Gaussian vectors $(\operatorname{Re}\Psi_0(z_i+t),\operatorname{Im}\Psi_0(z_i+t))_i$ and
$(\operatorname{Re}\Psi_0(z_i),\operatorname{Im}\Psi_0(z_i))_i$ have equal covariances. The finite-dimensional laws agree, hence so do the laws of the continuous versions. $\square$

**(B2$^\tau$).** $X(z,\varphi):=\operatorname{Re}(e^{i\varphi}\Psi(z))$ is a centred real Gaussian process on $T_{\tau_1}\times\mathbb R$ with $\sup_\varphi X(z,\varphi)=|\Psi(z)|$ and, since
$\mathbb E[\operatorname{Re}P\operatorname{Re}Q]=\frac12\operatorname{Re}(\mathbb EP\bar Q+\mathbb EPQ)$, $|\operatorname{Cov}(X(z,\varphi),X(w,\psi))|\le K_0(1+|\operatorname{Re}z-\operatorname{Re}w|)^{-\beta}$.

**Lemma A2 (real derivatives and point laws) [proved; replaces (B4)].** (i) For $|\alpha|,|\alpha'|\le2$ and $x,y\in\mathbb R^2$,
$\operatorname{Cov}(\partial^\alpha F(x),\partial^{\alpha'}F(y))=\int(\partial^\alpha q)(x-u)(\partial^{\alpha'}q)(y-u)du$, of modulus $\le K_2(1+|x-y|)^{-\beta}$. In particular the covariance
$K(x)=\mathbb EF(x)F(0)$ has $K(0)=\sigma_0^2$ and $|K(x)|\le K_0(1+|x|)^{-\beta}$.
(ii) $(F(x),\partial_1F(x),\partial_2F(x))$ is centred Gaussian with covariance $\Sigma_3=\operatorname{diag}(\sigma_0^2,\Sigma)$, where $\Sigma=(\langle\partial_iq,\partial_jq\rangle)_{i,j}$ is positive
definite. Put $\lambda_0:=\lambda_{\min}(\Sigma_3)=\min(\sigma_0^2,\lambda_{\min}\Sigma)>0$.
*Proof.* (i) By paper Lemma wn, $\partial^\alpha F$ is a version of $(\partial^\alpha q)*W$; the covariance is the $L^2$ inner product, and Lemma 0 with (C) bounds it.
(ii) $\operatorname{Cov}(F(x),\partial_iF(x))=\int q\,\partial_iq=\frac12\int\partial_i(q^2)=0$. On each line parallel to $e_i$, $q^2\to0$ at both ends by (W2), and $\partial_i(q^2)=2q\partial_iq$ is
integrable (Lemma 0); then apply Fubini. Σ is positive definite by paper Lemma NS(b). $\square$

**Lemma P (sums over separated sets) [proved].** Let $D\ge1$, $b\ge0$, and let $X\subset\mathbb R^2$ satisfy $|x-x'|\ge D$ for distinct $x,x'\in X$. For $x\in X$:
$$\sum_{y\in X\setminus\{x\}}(1+|x-y|)^{-\beta}\le S_\beta(D),\qquad\sum_{y\in X\setminus\{x\}}(1+(|x-y|-b)_+)^{-\beta}\le(4b+1)^2+2^\beta S_\beta(D).$$
*Proof.* For $m\ge0$, the points $y$ with $D2^m\le|y-x|<D2^{m+1}$ have disjoint discs $B(y,D/2)\subset B(x,D2^{m+1}+D/2)$. There are at most
$(2^{m+2}+1)^2\le2^{2m+6}$ of them, each contributing $\le(D2^m)^{-\beta}$, and $\sum_m2^{2m+6}D^{-\beta}2^{-m\beta}=S_\beta(D)$ as β>2. For the second sum: the $y\ne x$ with $|x-y|<2b$ have
disjoint discs $B(y,D/2)\subset B(x,2b+D/2)$, so there are at most $(4b/D+1)^2\le(4b+1)^2$ of them, each contributing $\le1$. If $|x-y|\ge2b$ then
$1+|x-y|-b\ge(1+|x-y|)/2$, and the first bound applies. $\square$

**Lemma D (sums over families of bounded density) [proved].** Let $N_0\ge1$, $b\ge0$, and let $(x_i)_{i\in I}$ be a finite family in $\mathbb R^2$ (repetitions allowed) such that
every closed unit square $k+[0,1]^2$, $k\in\mathbb Z^2$, contains $x_i$ for at most $N_0$ indices $i$. Then for every $x\in\mathbb R^2$,
$\sum_{i\in I}(1+(|x-x_i|-b)_+)^{-\beta}\le N_0\Sigma_\beta(b)<\infty$.
*Proof.* Let $x\in k_0+[0,1)^2$, and assign to each $i$ one $k(i)\in\mathbb Z^2$ with $x_i\in k(i)+[0,1]^2$; then $|x-x_i|\ge|k(i)-k_0|_\infty-1$. Each $k$ receives at most $N_0$ indices, and
there are $\max(1,8t)$ points $k$ with $|k-k_0|_\infty=t$. The series converges because β>2. $\square$

**Lemma Col (colouring) [proved].** Let $(x_i)_{i\in I}$ be as in Lemma D and $D\ge1$. Then $I=I_1\sqcup\dots\sqcup I_P$ with $P:=N_0(\lfloor2D\rfloor+2)^2$, such that within each
$I_p$ the points $x_i$ are pairwise at distance $\ge D$ (in particular distinct).
*Proof.* Greedy colouring of the graph on $I$ in which $i\sim i'$ iff $i\ne i'$ and $|x_i-x_{i'}|<D$. The closed unit squares $k+[0,1]^2$ that meet the open disc $B(x_i,D)$ have
$k_l\in(x_{i,l}-D-1,x_{i,l}+D)$ for $l=1,2$, an open interval of length $2D+1$ containing at most $\lfloor2D\rfloor+2$ integers. Every $i'$ with $|x_{i'}-x_i|<D$ lies in one of
these squares, so there are at most $N_0(\lfloor2D\rfloor+2)^2$ such $i'$, including $i$ itself. Each vertex therefore has degree $<P$, and $P$ colours suffice. $\square$

## 5. Proposition E^τ: joint exponential moments of zeros on segments
**Proposition E^τ [proved; replaces BF-B Proposition E].** Let $q\in\mathcal A$ and $N_0\ge1$. There are $\theta>0$ and $C\ge1$, depending only on $q$ and $N_0$, such
that the following holds for every finite family $E$ (repetitions allowed) of closed segments of length $\le1$, each parallel to $e_1$ or $e_2$, such that every closed unit
square $k+[0,1]^2$ ($k\in\mathbb Z^2$) contains the midpoints of at most $N_0$ members of $E$:
$$\mathbb E\exp\Big(\theta\sum_{e\in E}\#(Z(F)\cap e)\Big)\le C^{|E|}.$$
By Hölder the bound holds for every $\theta'\in(0,\theta]$ with the same $C$. Two cases matter below.
- The unit edges of $\mathbb Z^2$, $N_0=4$: a closed unit square contains the midpoints of 2 horizontal and 2 vertical ones. Write $\theta_{\rm E},C_{\rm E}$ for θ and $C$ in this case.
- Subfamilies of $\mathcal E_h$, $0<h\le1$, with $N_0=2(\lfloor1/h\rfloor+1)^2$. Write $\theta_h,C_h$ for θ and $C$ in this case.

*Proof.* *Step 0 (subdivision).* Let $n_\tau=\lceil1/\ell_\tau\rceil$. Divide each $e\in E$ into $n_\tau$ closed subsegments of length $|e|/n_\tau\le\ell_\tau$, and let $E'$ be the family of all
of them, so $|E'|=n_\tau|E|$. Every zero of $F$ on $e$ lies on a subsegment, so $\sum_E\#(Z\cap e)\le\sum_{E'}\#(Z\cap e')$. A subsegment of $e$ has its midpoint within $\frac12$ of $c_e$.
If that midpoint lies in $k+[0,1]^2$, then $c_e\in k+[-\frac12,\frac32]^2$, which is covered by the nine squares $k+j+[0,1]^2$, $j\in\{-1,0,1\}^2$. So $E'$ satisfies the hypothesis
with $N_0':=9n_\tau N_0$. It suffices to prove $\mathbb Ee^{\theta\sum_{E'}\#(Z\cap e)}\le C_*^{|E'|}$ for such families of segments of length $\le\ell_\tau$; then $C=C_*^{n_\tau}$. Below, $E$ is such
a family and $n=|E|$.
*Step 1 (Jensen).* For $e\in E$ with midpoint $c_e$ and direction $v_e\in\{e_1,e_2\}$, the function $\phi_e(\zeta)=\Psi(c_e+\zeta v_e)$ is holomorphic on $\{|\operatorname{Im}\zeta|<\tau_1\}$, since
$\operatorname{Im}(c_e+\zeta v_e)=(\operatorname{Im}\zeta)v_e$. This set is a neighbourhood of $\{|\zeta|\le\ell_\tau\}$, because $\ell_\tau\le\tau/4<\tau_1$. Let $\Psi^*_e=\max_{|\zeta|\le\ell_\tau}|\phi_e(\zeta)|$.
The zeros of $F$ on $e$ are zeros of $\phi_e$ in $[-\ell_\tau/2,\ell_\tau/2]$. A.s. $F(c_e)\ne0$ for all $e$ ((B9)), so by (B6) with $\rho=\ell_\tau$, a.s.
$\#(Z(F)\cap e)\le\log_2(\Psi^*_e/|F(c_e)|)$. With $a=\theta/\log2$ and Cauchy–Schwarz,
$\mathbb Ee^{\theta\sum_e\#(Z\cap e)}\le(\mathbb E\prod_e(\Psi^*_e)^{2a})^{1/2}(\mathbb E\prod_e|F(c_e)|^{-2a})^{1/2}$.
*Step 2 (first factor).* Let $m^2:=\max_{v\in\{e_1,e_2\}}\mathbb E\max_{|\zeta|\le\ell_\tau}|\Psi(\zeta v)|^2$.
- $m^2<\infty$: the maximum is an a.s. finite supremum of the countable centred Gaussian family $X(\zeta v,\varphi)$ ($\zeta\in\mathbb Q+i\mathbb Q$, $|\zeta|\le\ell_\tau$, $\varphi\in\mathbb Q$), so (B5) applies.
- $m^2\ge\mathbb EF(0)^2=\sigma_0^2>0$.
- By Lemma A1 (translations only; this replaces the rotation invariance used in BF-B), $\mathbb E(\Psi^*_e)^2\le m^2$ for every $e$.

By AM–GM, $\prod_e(\Psi^*_e)^{2a}\le(\Phi^2/n)^{an}$ with $\Phi=(\sum_e(\Psi^*_e)^2)^{1/2}$. Moreover $\Phi=\sup\sum_ew_eX(c_e+\zeta_ev_e,\varphi_e)$ over $w\in\mathbb Q^E$ with $w\ge0$, $|w|\le1$,
rational $\zeta_e$ with $|\zeta_e|\le\ell_\tau$, and rational $\varphi_e$; this is a countable centred Gaussian family.
- *Variance.* For $z=c_e+\zeta v_e$ with $|\zeta|\le\ell_\tau$ we have $|\operatorname{Re}z-c_e|\le\ell_\tau$. By (B2$^\tau$), the Schur test and Lemma D (midpoints, $b=2\ell_\tau$), every member of the family has variance $\le\sigma_E^2:=K_0N_0'\Sigma_\beta(2\ell_\tau)$.
- *Mean.* $\mathbb E\Phi\le(\mathbb E\Phi^2)^{1/2}\le\sqrt n\,m$.
- *Deviation.* Put $Y=(\Phi-\mathbb E\Phi)_+$. Then $\Phi^2/n\le2m^2+2Y^2/n\le2m^2e^{Y^2/(nm^2)}$, so $\mathbb E(\Phi^2/n)^{an}\le(2m^2)^{an}\mathbb Ee^{aY^2/m^2}$. By (B5), $\mathbb P\{Y>u\}\le e^{-u^2/(2\sigma_E^2)}$; hence $\mathbb Ee^{\lambda Y^2}\le1+\lambda/(1/(2\sigma_E^2)-\lambda)\le2$ for $\lambda\le1/(4\sigma_E^2)$.

So if $a\le m^2/(4\sigma_E^2)$, then $\mathbb E\prod_e(\Psi^*_e)^{2a}\le2(2m^2)^{an}\le(2\max(1,2m^2)^a)^n$.
*Step 3 (second factor).* Let $D_1\ge1$ be minimal with $K_0S_\beta(D_1)\le\sigma_0^2/2$. Lemma Col (midpoints, $N_0'$, $D_1$) splits $E$ into $P:=N_0'(\lfloor2D_1\rfloor+2)^2$ classes,
each with distinct midpoints at mutual distance $\ge D_1$. By Hölder with $P$ factors, $\mathbb E\prod_e|F(c_e)|^{-2a}\le\prod_p(\mathbb E\prod_{e\in E_p}|F(c_e)|^{-2aP})^{1/P}$.
Fix a class with midpoints $x_1,\dots,x_l$. The matrix $(K(x_i-x_j))$ has diagonal $\sigma_0^2$ and, by Lemma A2(i) and Lemma P ($b=0$), off-diagonal row sums $\le K_0S_\beta(D_1)\le\sigma_0^2/2$.
The same holds for its principal submatrices. By Gershgorin they all have $\lambda_{\min}\ge\sigma_0^2/2$, so every subvector $(F(x_i))_{i\in S}$ has a density
$\le(\pi\sigma_0^2)^{-|S|/2}$. Let $b=2aP\le\frac12$. Using $|t|^{-b}\le1+|t|^{-b}1_{|t|<1}$ and expanding the product,
$$\mathbb E\prod_{i\le l}|F(x_i)|^{-b}\le\sum_{S\subset[l]}(\pi\sigma_0^2)^{-|S|/2}\Big(\int_{-1}^1|t|^{-b}dt\Big)^{|S|}=\Big(1+\frac{2(\pi\sigma_0^2)^{-1/2}}{1-b}\Big)^l\le\varpi^l,\qquad\varpi:=1+4(\pi\sigma_0^2)^{-1/2}.$$
So the second factor is $\le\varpi^{n/P}\le\varpi^n$.
*Step 4.* Take $\theta=\log2\cdot\min(m^2/(4\sigma_E^2),1/(4P))$. Both conditions on $a=\theta/\log2$ hold, and $\mathbb Ee^{\theta\sum\#}\le(2\varpi\max(1,2m^2)^a)^{n/2}=:C_*^n$. $\square$

**Corollary E′^τ [proved].** For finite $I\subset\mathbb Z^2$ and $E(I)$ the set of unit edges of the squares $U_i$, $i\in I$:
$\sum_{i\in I}\#(Z(F)\cap\partial U_i)\le2\sum_{e\in E(I)}\#(Z(F)\cap e)$ and $|E(I)|\le4|I|$. Hence $\mathbb E\exp(\frac{\theta_{\rm E}}2\sum_{i\in I}\#(Z(F)\cap\partial U_i))\le C_{\rm E}^{4|I|}$.
This is the boundary half of Lemma U for every $q\in\mathcal A$.

## 6. Proposition J^τ: joint stretched-exponential tails of box counts
**Lemma J₀ (small boxes) [proved].** Let $q\in\mathcal A$ and $\ell\in(0,\ell_\tau]$. There are $D',C'<\infty$, depending on $q$ and ℓ, such that for every finite $\mathcal X\subset\mathbb R^2$
with $|x-x'|\ge D'$ for distinct $x,x'\in\mathcal X$ and all integers $k_x\ge1$,
$$\mathbb P\{N(F;\Lambda(x,\ell))\ge k_x\ \forall x\in\mathcal X\}\le\prod_{x\in\mathcal X}C'e^{-(\log2/24)\sqrt{k_x}}.$$
*Proof.* This is the proof of BF-B Proposition J with $L$ replaced by ℓ and $c$ by $x$. We call the approximation error of Lemma T(ii) ω (BF-B calls it τ). The changes:
- **(B3$^\tau$).** $D(x,\ell)\subset T_{\tau_1}$, since $z\in D(x,\ell)$ has $|\operatorname{Im}z|\le\sqrt2\ell\le\sqrt2\tau/4<\tau_1$. Ψ is holomorphic on a neighbourhood of $D(x,\ell)$, so it equals its Taylor series at $x$ on the open polydisc of radius ℓ, and Cauchy's estimates give $|\partial^\alpha F(x)|\le\alpha!\Psi^*_x\ell^{-|\alpha|}$ with $\Psi^*_x=\max_{D(x,\ell)}|\Psi|$. Exactly as in (B3), $|F(y)-T_d(y)|\le\Psi^*_x(d+2)2^{1-d}$ for $y\in\Lambda(x,\ell)$.
- **Steps 0–2** are unchanged ($Q^+(x)=\Lambda(x,\ell+2)$; $d_x,t_x,K_x,\eta_x,\delta_x$ as there).
- **Step 3(α).** For $z\in D(x,\ell)$, $|\operatorname{Re}z-x|\le\sqrt2\ell$. By (B2$^\tau$) and Schur, every member of the family whose supremum is $\Upsilon=\sum_{x\in S}w_x\Psi^*_x$ has variance $\le\sigma_\alpha^2:=K_0\sup_x\sum_{x'\in\mathcal X}(1+(|x-x'|-2\sqrt2\ell)_+)^{-\beta}$. By Lemma P ($b=2\sqrt2\ell$, $D=D'\ge1$, plus the term $x'=x$), $\sigma_\alpha^2\le K_0(1+(8\sqrt2\ell+1)^2+2^\beta S_\beta(1))$. $m_\alpha:=\mathbb E\Psi^*_x$ does not depend on $x$ (Lemma A1) and is finite by (B5). The rest is unchanged: $\mathbb P(\bigcap_S\alpha_x)\le\prod_Sa_x$ with $a_x=e^{-t_x^2/(8\sigma_\alpha^2)}$ if $t_x\ge2m_\alpha$.
- **Step 3(κ).** Lemma A2(i) and Lemma P ($b=\sqrt2(\ell+2)$) give the variance proxy $\sigma_\kappa^2:=K_2(1+(4\sqrt2(\ell+2)+1)^2+2^\beta S_\beta(1))$, and $m_\kappa:=\mathbb E\Xi_x<\infty$. So $\mathbb P(\bigcap_S\kappa_x)\le\prod_Sb_x$ with $b_x=e^{-K_x^2/(32\sigma_\kappa^2)}$ if $K_x\ge4m_\kappa$.
- **Step 3(γ).** Fix a choice $y_x\in\delta_x\mathbb Z^2\cap Q^+(x)$, $x\in S$. The vector $((F,\partial_1F,\partial_2F)(y_x))_{x\in S}$ has covariance $\Gamma=\operatorname{blockdiag}(\Sigma_3,\dots,\Sigma_3)+Y$. Here $Y$ vanishes on the diagonal blocks, and its entries in block $(x,x')$ are $\le K_2(1+|y_x-y_{x'}|)^{-\beta}$ (Lemma A2). Also $|y_x-y_{x'}|\ge|x-x'|-\sqrt2(\ell+2)\ge D'':=D'-\sqrt2(\ell+2)$. A row of $Y$ has 3 entries per block, so the Schur test and Lemma P give $\|Y\|_{\rm op}\le3K_2S_\beta(D'')\le\lambda_0/2$, provided $D''\ge D_2$, where $D_2\ge1$ is minimal with $3K_2S_\beta(D_2)\le\lambda_0/2$. Weyl's inequality then gives $\lambda_{\min}(\Gamma)\ge\lambda_0/2$, the density is $\le(\pi\lambda_0)^{-3|S|/2}$, and the probability is $\le\prod_S16(\pi\lambda_0)^{-3/2}\eta_x^3$. There are at most $\prod_S4(\ell+2)^2K_x^2/\eta_x^2$ choices (as $\delta_x\le1\le\ell+2$). So $\mathbb P(\bigcap_S\gamma_x)\le\prod_Sg_x$ with $g_x=64(\pi\lambda_0)^{-3/2}(\ell+2)^2K_x^2\eta_x=256(\pi\lambda_0)^{-3/2}(\ell+2)^2(d_x+2)2^{-d_x/2}$.
- Put $D':=\max(1,D_2+\sqrt2(\ell+2))$.
- **Step 4** is unchanged, with the constants above in place of BF-B's. $\square$

**Proposition J^τ [proved; replaces BF-B Proposition J].** Let $q\in\mathcal A$ and $L\ge1$. There are $D_J,C_J<\infty$ and $c_J>0$, depending on $q$ and $L$, such that for every finite
$\mathcal C\subset\mathbb R^2$ with $|c-c'|\ge D_J$ for distinct $c,c'\in\mathcal C$ and all integers $k_c\ge1$,
$$\mathbb P\{N(F;\Lambda(c,L))\ge k_c\ \forall c\in\mathcal C\}\le\prod_{c\in\mathcal C}C_Je^{-c_J\sqrt{k_c}}.$$
*Proof.* *Tiling.* Let $n=\lceil L/\ell_\tau\rceil$ and $\ell=L/n\le\ell_\tau$. For $c\in\mathbb R^2$, $\Lambda(c,L)$ is tiled by the $n^2$ closed squares $Q_{c,i}$ of side ℓ, $i\in\{1,\dots,n\}^2$,
whose centres $x_{c,i}$ satisfy $|x_{c,i}-c|<L/\sqrt2$. Let $E_c$ be the $2n(n+1)$ closed segments of length ℓ that make up the boundaries of the $Q_{c,i}$.
*Deterministic inclusion.* A.s. $N(F;\Lambda(c,L))\le\sum_iN(F;Q_{c,i})+\sum_{e\in E_c}\#(Z(F)\cap e)$. Let Γ be a component contained in $\Lambda(c,L)$. If Γ meets no $\partial Q_{c,i}$, then
$\Gamma\subset\bigcup_i\operatorname{int}Q_{c,i}$, a union of disjoint open sets, and Γ is connected, so it lies in one $\operatorname{int}Q_{c,i}$. Otherwise Γ contains a zero of $F$ on some
$e\in E_c$. Distinct components are disjoint. Put $k_c'=\lceil k_c/(2n^2)\rceil\ge1$. Then
$\{N(F;\Lambda(c,L))\ge k_c\}\subset B_c\cup\bigcup_iA_{c,i}$, where $B_c=\{\sum_{e\in E_c}\#(Z\cap e)\ge k_c/2\}$ and $A_{c,i}=\{N(F;Q_{c,i})\ge k_c'\}$. Indeed, off $B_c$ the
sum of the $n^2$ integers $N(F;Q_{c,i})$ exceeds $k_c/2$, so one of them exceeds $k_c/(2n^2)$ and is therefore $\ge k_c'$.
*Separation.* Let $D_J:=\max(D'+\sqrt2L,\ \sqrt2L+2)$, with $D'$ from Lemma J₀ for this ℓ.
- For distinct $c,c'\in\mathcal C$, the boxes $\Lambda(c,L)$ and $\Lambda(c',L)$ are at distance $\ge|c-c'|-\sqrt2L\ge2>\sqrt2$, so every closed unit square meets at most one of them.
- The midpoints of $E_c$ lie on two grids of spacing ℓ, so a closed unit square contains at most $N_0(L):=2(\lfloor1/\ell\rfloor+1)^2$ of them.
- Centres $x_{c,i}$, $x_{c',i'}$ with $c\ne c'$ are $\ge|c-c'|-\sqrt2L\ge D'$ apart.

*Joint bounds.* Let $\theta_J,C_{*J}$ be θ and $C$ of Proposition E^τ for $N_0=N_0(L)$.
- For $\mathcal C_B\subset\mathcal C$, Chebyshev and Proposition E^τ (family $\bigcup_{c\in\mathcal C_B}E_c$) give $\mathbb P(\bigcap_{\mathcal C_B}B_c)\le e^{-\theta_J\sum_{\mathcal C_B}k_c/2}C_{*J}^{2n(n+1)|\mathcal C_B|}=\prod_{\mathcal C_B}b_c$, where $b_c:=C_{*J}^{2n(n+1)}e^{-\theta_Jk_c/2}$.
- For $\mathcal C_A\subset\mathcal C$ and $i:\mathcal C_A\to\{1,\dots,n\}^2$, Lemma J₀ (centres $x_{c,i(c)}$) gives $\mathbb P(\bigcap_{\mathcal C_A}A_{c,i(c)})\le\prod_{\mathcal C_A}a_c$, where $a_c:=C'e^{-(\log2/24)\sqrt{k_c'}}$.

*Min trick.* $\bigcap_cA_c\subset\bigcup_\sigma\bigcap_cG_{c,\sigma(c)}$ over maps $\sigma:\mathcal C\to\{B\}\cup\{1,\dots,n\}^2$, with $G_{c,B}=B_c$ and $G_{c,i}=A_{c,i}$. For each σ,
$\mathbb P(X\cap Y)\le\min(\mathbb P(X),\mathbb P(Y))\le\mathbb P(X)^{1/2}\mathbb P(Y)^{1/2}$ with $X=\bigcap_{\sigma(c)=B}B_c$ and $Y=\bigcap_{\sigma(c)\ne B}A_{c,\sigma(c)}$. Summing over σ gives
$\mathbb P(\bigcap_cA_c)\le\prod_c(b_c^{1/2}+n^2a_c^{1/2})$. Since $\sqrt{k_c'}\ge\sqrt{k_c}/(\sqrt2n)$ and $k_c\ge\sqrt{k_c}$,
$b_c^{1/2}+n^2a_c^{1/2}\le C_Je^{-c_J\sqrt{k_c}}$ with $C_J=C_{*J}^{n(n+1)}+n^2C'^{1/2}$ and $c_J=\min(\theta_J/4,\log2/(48\sqrt2n))$. $\square$

*Remark 6.1.* $c_J$ now depends on $L/\tau$ through $n$. This does not matter: in §7, $L=s+4$ is fixed before $c_J$ is used, exactly as $D_0(L)$ and $C_J(L)$ are in BF-B.
The speed is still limited by $\sqrt k$ (BF-B Remark 6.1).

## 7. Theorem AU (item (a)) and Corollary AC (item (c))
**Theorem AU [proved].** Let $q\in\mathcal A$, $F=q*W$, ν its Nazarov–Sodin constant, and $S$ a bounded open convex set with $0\in S$. For every ε>0 there are $c>0$
and $C,R_0<\infty$ such that for $R\ge R_0$
$$\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le C\exp\big(-c\sqrt{\operatorname{vol}S(R)}\big)=C\exp\big(-c\sqrt{\operatorname{vol}S}\,R\big).$$

*Proof.* This is BF-B's proof of Theorem B (§8) with three inputs replaced:
- Proposition E ($h=1$) by Proposition E^τ for the unit edges ($N_0=4$);
- Proposition J by Proposition J^τ;
- the Bargmann–Fock decay of $\partial_iq$ by Lemma 0.

We write out every step. Measurability is as in (B11).
*Setting.* Let $\eta=\varepsilon/16$ and $s\in2\mathbb N$ with $s\ge8$. Take closed tiles $Q_j=\Lambda(sj,s)$, $Q_j^{+1}=\Lambda(sj,s+2)$, $Q_j^{+2}=\Lambda(sj,s+4)$ for $j\in\mathbb Z^2$, and let
$J^+=\{j:Q_j\cap S(R)\ne\varnothing\}$. The tiles $Q_j$, $j\in J^+$, cover $S(R)$ and lie in $\bar S(R)+\bar B(0,\sqrt2s)$, so Steiner's formula (BF-A (F8)) gives
$$\operatorname{vol}S(R)\le|J^+|s^2\le\operatorname{vol}S(R)+\sqrt2sR\operatorname{per}S+2\pi s^2.\tag{7.0}$$
Define the following.
- $\mathrm{Good}_j=\{\mathrm{Crit}_{2\mu}(F;Q_j^{+2})=\varnothing\}\cap\{\sup_{Q_j^{+2}}|G_r|<\mu,\ \sup_{Q_j^{+2}}|\nabla G_r|<\mu\}$.
- $\tilde Y_j=N(F_r;Q_j^{+1})$.
- $\tilde X_j=\min(\tilde Y_j,M)1[\mathrm{Crit}_\mu(F_r;Q_j^{+2})=\varnothing]$, a $[0,M]$-valued function of $F_r|_{Q_j^{+2}}$.

BF-A Lemma 2 is deterministic and is applied with $\ell=1$, exactly as in BF-B (8.0′). It gives
$$N(F;Q_j)\le\tilde Y_j\le N(F;Q_j^{+2})\ \text{on }\mathrm{Good}_j,\qquad\tilde Y_j\le N(F;Q_j^{+2})\ \text{on }\{\mathrm{Crit}_\mu(F_r;Q_j^{+2})=\varnothing,\ \sup_{Q_j^{+2}}|G_r|<\mu\}.\tag{7.0′}$$
*Parameters,* chosen in this order:
- (s1) $s\ge8\log C_{\rm E}/(\theta_{\rm E}\eta)$, with $\theta_{\rm E},C_{\rm E}$ from Proposition E^τ ($N_0=4$).
- (s2) $\mathbb EN_{S_\square}(s+5;F)\le(\nu+\eta)s^2$, where $S_\square=(-\frac12,\frac12)^2$ (paper Lemma NS(a), as $(s+5)^2/s^2\to1$). Then put $L=s+4$, take $D_J,C_J,c_J$ from
  Proposition J^τ for this $L$, and put $p_1=\lceil D_J/s\rceil$.
- (M) $M\in\mathbb N$ with $M\ge\max(\eta s^2,M_0(C_J,c_J,\eta s^2,p_1^2))$, $M_0$ from BF-B Lemma H. Put $\delta=\eta s^2/(3M)\in(0,1]$.
- (μ) $\mu\in(0,1]$ with $\mathbb P\{\mathrm{Crit}_{6\mu}(F;Q_0^{+2})\ne\varnothing\}\le\eta s^2/(4M)$ (paper Lemma NS(b)).
- (r) $r\ge1$ so large (paper Lemma remainder: $\mathbb E\sup_Q|G_r|^4$ and $\mathbb E\sup_Q|\partial_iG_r|^4$ tend to 0) that the following hold. Then put $p=\lceil(4r+4)/s\rceil+2$.
  - $M\,\mathbb P\{\sup_{Q_0^{+2}}|G_r|\ge\mu\}\le\eta s^2$;
  - $\mathbb P\{\sup_{Q_0^{+2}}|G_r|\ge3\mu\}+\mathbb P\{\sup_{Q_0^{+2}}|\nabla G_r|\ge3\mu\}\le\eta s^2/(4M)$;
  - $m_H:=(\mathbb E\sup_{Q_0^{+2}}H^2)^{1/2}\le\mu\sqrt\delta/(2\sqrt2)$ for $H\in\{G_r,\partial_1G_r,\partial_2G_r\}$.
- (R) $R_0$ such that for $R\ge R_0$: $|J^+|\ge p_1^2/(\eta s^2)$, and $(\nu+7\eta)(\operatorname{vol}S(R)+\sqrt2sR\operatorname{per}S+2\pi s^2)\le(\nu+\varepsilon)\operatorname{vol}S(R)$
  (possible by (7.0), since $7\eta<\varepsilon$).

*Grid term.* Let $E_{\rm grid}$ be the set of unit edges of $\mathbb Z^2$ contained in $\bigcup_{j\in J^+}\partial Q_j$, so $|E_{\rm grid}|\le4s|J^+|$. A component of $Z(F)$ contained in $S(R)$ either
lies in some $\operatorname{int}Q_j$, $j\in J^+$, or meets some $\partial Q_j$ at a point of $S(R)$, hence contains a zero on an edge of $E_{\rm grid}$. Distinct components are disjoint, so
$$N_S(R;F)\le\sum_{j\in J^+}N(F;Q_j)+\sum_{e\in E_{\rm grid}}\#(Z(F)\cap e).\tag{7.1}$$
By Chebyshev, Proposition E^τ and (s1), $\mathbb P\{\sum_{E_{\rm grid}}\#(Z\cap e)>\eta s^2|J^+|\}\le e^{-\theta_{\rm E}\eta s^2|J^+|}C_{\rm E}^{4s|J^+|}\le e^{-\theta_{\rm E}\eta s^2|J^+|/2}$.
*Truncation variable.* With $S_j:=N(F;Q_j^{+2})$, (7.0′) gives, exactly as in BF-B (8.2),
$$N(F;Q_j)\le\tilde X_j+(S_j-M)_++M\,1[\mathrm{Good}_j^c].\tag{7.2}$$
On $\mathrm{Good}_j$: if $\tilde Y_j\le M$ then $N(F;Q_j)\le\tilde X_j$; otherwise $N(F;Q_j)\le S_j\le M+(S_j-M)_+$. Off $\mathrm{Good}_j$: $N(F;Q_j)\le S_j$.
*(a) Truncated counts* (as in BF-B §8(a)).
- By (7.0′), stationarity, (s2) and (r): $\mathbb E\tilde X_j\le\mathbb EN(F;\Lambda(0,s+4))+M\,\mathbb P\{\sup_{Q_0^{+2}}|G_r|\ge\mu\}\le(\nu+2\eta)s^2$.
- For $j\ne k$ in the same residue class mod $p$: $d(Q_j^{+2},Q_k^{+2})\ge(p-1)s-4>4r$. Since $F_r=(q\chi_r)*W$ with $\operatorname{supp}(q\chi_r)\subset\bar B(0,2r)$ (paper Lemma wn), the $\tilde X_j$ in one class are independent.
- BF-A Lemma 3 ($P=p^2$, $t=\eta s^2$) gives $\mathbb P\{\sum_{J^+}\tilde X_j\ge|J^+|(\nu+3\eta)s^2\}\le e^{-2\eta^2s^4|J^+|/(p^2M^2)}$.

*(b) Truncation tails.* Split $J^+$ into the $p_1^2$ classes $\{j\equiv a\bmod p_1\}$. Centres $sj$ in one class are $\ge p_1s\ge D_J$ apart. So Proposition J^τ ($L=s+4$)
gives $\mathbb P\{S_j\ge k_j\ \forall j\in B\}\le\prod_BC_Je^{-c_J\sqrt{k_j}}$ for every subset $B$ of a class. BF-B Lemma H ($P=p_1^2$, $\eta s^2$ in place of η; admissible by (M) and (R)) gives
$$\mathbb P\Big\{\sum_{j\in J^+}(S_j-M)_+\ge\eta s^2|J^+|\Big\}\le p_1^2\exp\Big(-\frac{c_J}{8p_1}\sqrt{\eta s^2|J^+|}\Big)\le p_1^2\exp\Big(-\frac{c_J\sqrt\eta}{8p_1}\sqrt{\operatorname{vol}S(R)}\Big).$$
*(c) Bad tiles* (as in BF-B §8(c)).
- If $x\in\mathrm{Crit}_{2\mu}(F;Q_j^{+2})$ and $|G_r(x)|,|\nabla G_r(x)|<\mu$, then $x\in\mathrm{Crit}_{3\mu}(F_r;Q_j^{+2})$. Hence $\#\{j\in J^+:\mathrm{Good}_j^c\}\le\sum_{J^+}b_j+D^+$, where $b_j=1[\mathrm{Crit}_{3\mu}(F_r;Q_j^{+2})\ne\varnothing]$ and $D^+$ counts the $j\in J^+$ with $\sup_{Q_j^{+2}}|G_r|\ge\mu$ plus, for $i=1,2$, those with $\sup_{Q_j^{+2}}|\partial_iG_r|\ge\mu/\sqrt2$.
- By (μ) and (r), $\mathbb Eb_j\le\eta s^2/(2M)$. The $b_j$ are functions of $F_r|_{Q_j^{+2}}$, so BF-A Lemma 3 gives $\mathbb P\{\sum_{J^+}b_j\ge|J^+|\eta s^2/M\}\le e^{-\eta^2s^4|J^+|/(2p^2M^2)}$.
- Paper Lemma fewbad, applied to $H=G_r,\partial_1G_r,\partial_2G_r$ with thresholds $\mu,\mu/\sqrt2,\mu/\sqrt2$ and fraction δ (admissible by (M) and (r)), gives $\mathbb P\{D^+\ge3\delta|J^+|\}\le3e^{-\mu^2\delta|J^+|/(16\sigma^2)}$.
- Here σ² is the largest variance constant of paper Lemma sigma, finite for $q\in\mathcal A$. For $\partial_iG_r$, that lemma needs $|\partial_iq(x)|\le A'(1+|x|)^{-\beta}$, which holds with $A'=\max(A,A_{(1)})$ by Lemma 0. This is the only place where BF-B used a Bargmann–Fock decay of $\partial_iq$ (dictionary D16).

*Conclusion.* There are seven exceptional events: the grid term, the sum of the $\tilde X_j$, the truncation tails, the sum of the $b_j$, and three counts for $D^+$. Outside them,
(7.1) and (7.2) give
$$N_S(R;F)\le\eta s^2|J^+|+(\nu+3\eta)s^2|J^+|+\eta s^2|J^+|+M\Big(\frac{\eta s^2}M+\frac{\eta s^2}M\Big)|J^+|=(\nu+7\eta)|J^+|s^2\le(\nu+\varepsilon)\operatorname{vol}S(R)$$
by (7.0) and (R). Six exceptional probabilities are $\le e^{-c_0|J^+|}\le e^{-c_0\operatorname{vol}S(R)/s^2}$, and the truncation one is $\le p_1^2e^{-c'\sqrt{\operatorname{vol}S(R)}}$. $\square$

**Corollary AC [proved] (item (c)).** For $q\in\mathcal A$ and every ε>0 there are $c>0$ and $C,R_0<\infty$ with
$$\mathbb P\{|N_S(R;F)-\nu\operatorname{vol}S(R)|>\varepsilon\operatorname{vol}S(R)\}\le Ce^{-c\sqrt{\operatorname{vol}S(R)}}+2e^{-c\operatorname{vol}S(R)}\le C'e^{-c'R}\qquad(R\ge R_0).$$
*Proof.* The upper deviation is Theorem AU. The lower deviation is BF-A Theorem 1 (the paper's Theorem 1.1; sheet item (1)), whose hypotheses (W1)–(W3) hold by
Lemma 0, and which gives $\mathbb P\{N_S(R;F)<(\nu-\varepsilon)\operatorname{vol}S(R)\}\le2e^{-c\operatorname{vol}S(R)}$. $\square$
So the component count of every $F=q*W$ with $q\in\mathcal A$ concentrates at speed $R$ in both directions. This is the analogue of BF-B Corollary B1 and of the sheet's item (5) for this class.
Whether the upper tail has speed $R^2$ is open for every such field (§12).

## 8. Theorem AL (item (b)): large components at speed $R^2$
For a set $A$, $N^{\ge\delta}(F;A)$ and $N^{<\delta}(F;A)$ count the components of $Z(F)$ contained in $A$ of diameter $\ge\delta$ and $<\delta$; $N^{\ge\delta}_S(R;F)$ and
$N^{<\delta}_S(R;F)$ are the same counts for $A=S(R)$. As in BF-B §9, their measurability is not checked, and $\mathbb P$ denotes outer probability (B11).

**Theorem AL [proved].** For $q\in\mathcal A$, every bounded open convex $S\ni0$, ε>0 and δ∈(0,1], there are $c>0$ and $R_0$ with
$$\mathbb P\{N^{\ge\delta}_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le7e^{-c\operatorname{vol}S(R)}\qquad(R\ge R_0),$$
where ν is the Nazarov–Sodin constant of **all** components. As in BF-B, this is not concentration of $N^{\ge\delta}$ about its own mean, and no matching lower bound is claimed.

*Proof.* This is BF-B's proof of Theorem B′ (§9) with Proposition E replaced by Proposition E^τ. The setting, (7.0), (7.0′), steps (a) and (c), and the grid term are as in §7.
Let $h=\delta/2$ and write $\bar\delta=\eta s^2/(3M)$ for the fraction in (r) and (c).
*Parameters.* We use (s1), (s2), (μ), (r) (with $\bar\delta$) and the second condition of (R). In (M), keep $M\in\mathbb N$ and $M\ge\eta s^2$, and replace $M\ge M_0$ by
$e^{-\theta'M}C_h^{n_h}\le\theta'\eta s^2/2$. Here $\theta'=\theta_h/4$; $\theta_h,C_h$ come from Proposition E^τ for subfamilies of $\mathcal E_h$, $N_0=2(\lfloor1/h\rfloor+1)^2$; and
$n_h:=\max_j\#\{e\in\mathcal E_h:e\cap\Lambda(sj,s+4)\ne\varnothing\}\le2(\lceil(s+4)/h\rceil+2)^2$.
(i) (7.1) holds with $N^{\ge\delta}_S(R;F)$ on the left and $N^{\ge\delta}(F;Q_j)$ in the sum, by the same proof.
(ii) Let $S^{(\delta)}_j:=\sum_{e\in\mathcal E_h,\,e\cap Q_j^{+2}\ne\varnothing}\#(Z(F)\cap e)$. A connected set of diameter $\ge2h$ meets an edge of $\mathcal E_h$: otherwise it lies in one open cell, whose diameter is
$h\sqrt2<2h$. For a component contained in $Q_j^{+2}$, that edge meets $Q_j^{+2}$, and distinct components are disjoint. So $N^{\ge\delta}(F;Q_j^{+2})\le S^{(\delta)}_j$, and as in BF-B (9.1)
$$N^{\ge\delta}(F;Q_j)\le\tilde X_j+(S^{(\delta)}_j-M)_++M\,1[\mathrm{Good}_j^c].\tag{8.1}$$
On $\mathrm{Good}_j$, $N^{\ge\delta}(F;Q_j)\le\min(\tilde Y_j,S^{(\delta)}_j)\le\min(\tilde Y_j,M)+(S^{(\delta)}_j-M)_+$. Off $\mathrm{Good}_j$, $N^{\ge\delta}(F;Q_j)\le S^{(\delta)}_j$.
(iii) An edge of $\mathcal E_h$ (length $\le\frac12$) that meets $Q_j^{+2}$ has its midpoint in $\Lambda(sj,s+5)$, and this happens for at most 4 indices $j$, as $s\ge8$. So for $B\subset J^+$:
$\sum_{j\in B}S_j^{(\delta)}\le4\sum_{e\in E_B}\#(Z\cap e)$, where $E_B\subset\mathcal E_h$ is the set of edges meeting $\bigcup_BQ_j^{+2}$, and $|E_B|\le n_h|B|$. We have $e^{\theta'(x-M)_+}\le1+e^{\theta'(x-M)}$
for $x\ge0$. Expanding the product and applying Proposition E^τ to $E_B$ (with $4\theta'=\theta_h$ and $C_h\ge1$):
$$\mathbb Ee^{\theta'\sum_{J^+}(S^{(\delta)}_j-M)_+}\le\sum_{B\subset J^+}e^{-\theta'M|B|}\,\mathbb Ee^{\theta_h\sum_{E_B}\#(Z\cap e)}\le\big(1+e^{-\theta'M}C_h^{n_h}\big)^{|J^+|}.$$
By (M), Chebyshev and $\log(1+y)\le y$: $\mathbb P\{\sum_{J^+}(S^{(\delta)}_j-M)_+>\eta s^2|J^+|\}\le e^{-\theta'\eta s^2|J^+|/2}$.
*Conclusion.* Outside seven exceptional events (the grid term, the sum of the $\tilde X_j$, the tails of (iii), the sum of the $b_j$, and three counts for $D^+$), (7.1) with (i) and (8.1)
gives $N^{\ge\delta}_S(R;F)\le(\nu+7\eta)|J^+|s^2\le(\nu+\varepsilon)\operatorname{vol}S(R)$. Each exceptional probability is $\le e^{-c_0|J^+|}\le e^{-c_0\operatorname{vol}S(R)/s^2}$. $\square$

**Corollary AL′ [proved].** For $q\in\mathcal A$, ε>0 and δ∈(0,1]:
$\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le7e^{-c\operatorname{vol}S(R)}+\mathbb P\{N^{<\delta}_S(R;F)>\frac\varepsilon2\operatorname{vol}S(R)\}$, by Theorem AL with ε/2.
So for $q\in\mathcal A$, as for Bargmann–Fock, only components of diameter $<\delta$ can obstruct the speed $R^2$. By BF-B Lemma S (deterministic, verbatim), these
are counted by local extrema with values $\le K\delta^2/2$, where $K\ge\sup\|D^2F\|_{\rm op}$.

## 9. Remarks
**9.1 (a real-variable proof).** Lemma 0 gives $\mathcal A\subset\mathcal G^1$, the class of §10 with $\mathfrak s=1$. Theorems GU and GL with $\mathfrak s=1$ reprove Theorems AU and AL without
complexification: Taylor and interpolation remainders replace Cauchy estimates and Jensen's formula, and Lemma H$_1$ replaces the exponential moments of Proposition E^τ. We keep the
complex-analytic proof in §§5–8 because it reuses BF-B line by line, which is what the audit of this target can check against.

**9.2 (the conditional route transfers) [sketch].** BF-B Theorem 10.2 ((MEP$_{\rm joint}(c_*)$) ⇒ (OBT) ⇒ upper tail at speed $R^2$) holds for $q\in\mathcal A$.
- (OBT) ⇒ speed $R^2$: verbatim, with Proposition E^τ for the grid term.
- (MEP$_{\rm joint}$) ⇒ (OBT): BF-B uses (B3′), Cauchy estimates on polydiscs $D(c,\rho L)$ with ρ large. For $q\in\mathcal A$, apply the argument to boxes of side $\ell_\tau/\rho$ with polydiscs of radius $\ell_\tau$, which lie in $T_{\tau_1}$. This gives (OBT) for these small boxes, since $E_\eta$ is monotone in the box and (MEP) for boxes of side 1 covers them.
- Then pass to boxes of side $L$ by the tiling of Proposition J^τ. Both alternatives now have exponential joint tails: $b_c=C_{*J}^{2n(n+1)}e^{-\theta_Jk_c/2}$ for the edges, and $Ce^{-ck_c/(2n^2)}$ for the small boxes. So the min trick gives exponential tails.

The missing statement (§12) is therefore the same for every $q\in\mathcal A$ as for Bargmann–Fock.

**9.3 (what is not transferred).** Sheet item (2), optimality of the lower-tail speed, uses $K>0$ and Pitt's theorem. We expect its proof to carry over to
$q\in\mathcal A$ with $K\ge0$ (e.g. $q\ge0$, as in (E1)–(E3)). This is not checked, not needed here, and not claimed.

## 10. Gevrey kernels, including some finite-range fields
This section goes beyond the task. It removes analyticity and keeps only Gevrey bounds, at the cost of the speed. In this section the Gevrey
order is written $\mathfrak s$, because $s$ remains the tile side of §§7–8.

**The class.** For $\mathfrak s\ge1$, $B\ge1$, $A<\infty$ and $\beta>2$, let $\mathcal G^{\mathfrak s}(B,A,\beta)$ be the set of real $q\in C^\infty(\mathbb R^2)$, $q\not\equiv0$, with
$$|\partial^\alpha q(x)|\le AB^{|\alpha|}(|\alpha|!)^{\mathfrak s}(1+|x|)^{-\beta}\qquad\text{for all multi-indices }\alpha\text{ and all }x\in\mathbb R^2.\tag{G}$$
- $\mathcal G^{\mathfrak s}(B,A,\beta)$ satisfies (W1)–(W3).
- By Lemma 0 and $\alpha!\le|\alpha|!$: $\mathcal A(\tau,A,\beta)\subset\mathcal G^1(\max(1,4/\tau),(1+\tau)^\beta A,\beta)$.
- Constants used below: $K_G:=2^{\beta+1}c_\beta A^2$, $K_1:=2^{\beta+1}c_\beta A^2B^2$, and $C_M$ is the constant of paper Lemma morrey.

**Lemma G0 (compactly supported examples) [proved].** (i) For every $\mathfrak s>1$ there is $q\in C_c^\infty(\mathbb R^2)$ with $q\ge0$, $\int q=1$, and
$q\in\mathcal G^{\mathfrak s}(2\cdot3^{\mathfrak s},A_\beta,\beta)$ for every $\beta>2$ (with some $A_\beta$). (ii) There is $q\in C_c^\infty(\mathbb R^2)$, $q\ge0$, $q\not\equiv0$, that lies in some $\mathcal G^{\mathfrak s}(B_{\mathfrak s},A_{\mathfrak s},3)$ for every $\mathfrak s>1$.
*Proof.* This is the construction of Hörmander (*The Analysis of Linear Partial Differential Operators I*, Theorem 1.3.5: for $a_0\ge a_1\ge\dots>0$ with $a=\sum a_j<\infty$ there is
$u\in C_c^\infty$ with support in $[0,a]$, $u\ge0$, $\int u=1$ and $|u^{(m)}|\le2^m/(a_0\cdots a_m)$). We include its proof.
- *Construction.* Let $H_b=b^{-1}1_{[0,b]}$ and $u_k=H_{a_0}*\dots*H_{a_k}$. Each $u_k$ is a probability density supported in $[0,a]$, and $u_k\in C^{k-1}$.
- *Derivative bounds.* For $k\ge m+1$, in the sense of distributions $u_k^{(m)}=(DH_{a_0})*\dots*(DH_{a_{m-1}})*(H_{a_m}*\dots*H_{a_k})$. Here $DH_b=b^{-1}(\delta_0-\delta_b)$ has total variation $2/b$, and the last factor is a probability density bounded by $1/a_m$. So $|u_k^{(m)}|\le2^m/(a_0\cdots a_m)$.
- *Convergence.* $|(\varphi*H_b)-\varphi|\le b\sup|\varphi'|$, so $|u_{k+1}^{(m)}-u_k^{(m)}|\le a_{k+1}2^{m+1}/(a_0\cdots a_{m+1})$ for $k\ge m+2$. These are summable in $k$, so $u_k\to u$ in every $C^m$, and $u$ has the stated properties.

(i) Take $a_j=(j+1)^{-\mathfrak s}$ and $q(x)=u(x_1)u(x_2)$. Then $|\partial^\alpha q|\le2^{|\alpha|}((\alpha_1+1)!(\alpha_2+1)!)^{\mathfrak s}\le2^{|\alpha|}((|\alpha|+2)!)^{\mathfrak s}$, and
$(k+2)!\le2\cdot3^kk!$, so $|\partial^\alpha q|\le2^{\mathfrak s}(2\cdot3^{\mathfrak s})^{|\alpha|}(|\alpha|!)^{\mathfrak s}$. As $\operatorname{supp}q\subset[0,\zeta(\mathfrak s)]^2$, (G) holds with $A_\beta=2^{\mathfrak s}(1+\sqrt2\zeta(\mathfrak s))^\beta$.
(ii) Take $a_j=1/((j+2)\log^2(j+2))$, which is decreasing and summable. Then $|u^{(m)}|\le2^m(m+2)!\log^{2(m+1)}(m+2)$. For every $\mathfrak s>1$,
$2(m+1)\log\log(m+2)-(\mathfrak s-1)\log m!$ is bounded above in $m$, since $\log m!\ge m\log m-m$. So $|u^{(m)}|\le C_{\mathfrak s}D_{\mathfrak s}^m(m!)^{\mathfrak s}$, and $q=u\otimes u$ works as in (i). $\square$

For compactly supported $q$, $F=q*W$ has finite range: $F|_E$ and $F|_{E'}$ are independent when $d(E,E')>2a$ and $\operatorname{supp}q\subset\bar B(0,a)$ (paper Lemma wn:
$F|_E$ is $\mathcal F(E+\bar B(0,a))$-measurable, and white noise is independent on disjoint sets).
By the identity theorem, no such $q$ lies in $\mathcal A$.

### 10.1 The random Gevrey constant
**Lemma Θ [proved].** Let $q\in\mathcal G^{\mathfrak s}(B,A,\beta)$.
(i) $F$ has a version in $C^\infty(\mathbb R^2)$ such that $\partial^\alpha F$ is a version of $(\partial^\alpha q)*W$ for every α. Hence
$\operatorname{Cov}(\partial^\alpha F(x),\partial^{\alpha'}F(y))=\int\partial^\alpha q(x-u)\,\partial^{\alpha'}q(y-u)\,du$.
(ii) For compact $Q\subset\mathbb R^2$ put
$$\Theta(Q):=\sup\Big\{\frac{|\partial^\alpha F(y)|}{(2B)^{|\alpha|}(|\alpha|!)^{\mathfrak s}}:\alpha\in\mathbb N^2,\ y\in Q\Big\}.$$
For all α, α′, x, y: $|\operatorname{Cov}(\partial^\alpha F(x),\partial^{\alpha'}F(y))|\le K_G(2B)^{|\alpha|+|\alpha'|}(|\alpha|!)^{\mathfrak s}(|\alpha'|!)^{\mathfrak s}\,2^{-|\alpha|-|\alpha'|}(1+|x-y|)^{-\beta}$. In particular
$|\operatorname{Cov}(\partial^\alpha F(x),\partial^{\alpha'}F(y))|\le K_1(1+|x-y|)^{-\beta}$ for $|\alpha|,|\alpha'|\le1$.
(iii) $\Theta(Q)$ is the supremum of the countable centred Gaussian family $\{\pm\partial^\alpha F(y)/((2B)^{|\alpha|}(|\alpha|!)^{\mathfrak s}):\alpha\in\mathbb N^2,\ y\in Q'\}$, for any countable dense $Q'\subset Q$.
Any two members $X$ at $y$ and $X'$ at $y'$ satisfy $|\operatorname{Cov}(X,X')|\le K_G(1+|y-y'|)^{-\beta}$.
For every closed unit square $U$:
$$\mathbb E\Theta(U)\le m_1:=3(3C_M)^{1/4}c_{2\beta}^{1/2}AB\sum_{k\ge0}(k+1)^{\mathfrak s+1}2^{-k}<\infty.$$
For $L>0$, $\mathbb E\Theta(\Lambda(c,L))\le\lceil L\rceil^2m_1$, independently of $c$.
(iv) For $y\in Q$, $|v|=1$ and $k\ge0$: $|D_v^kF(y)|\le\Theta(Q)(3B)^k(k!)^{\mathfrak s}$, where $D_v^kF(y)=\frac{d^k}{dt^k}F(y+tv)|_{t=0}$. Hence
$\sup_Q\|D^2F\|_{\rm op}\le9\cdot2^{\mathfrak s}B^2\,\Theta(Q)$.
*Proof.* (i) For each γ, $k=\partial^\gamma q$ satisfies the hypotheses of paper Lemma wn by (G). So $(\partial^\gamma q)*W$ has a $C^2$ version $Z_\gamma$, and
$\partial_jZ_\gamma$ is a continuous version of $(\partial^{\gamma+e_j}q)*W$, as is $Z_{\gamma+e_j}$. Two continuous versions of one process agree a.s. on $\mathbb Q^2$, hence everywhere.
So a.s., simultaneously for the countably many $(\gamma,j)$, $\partial_jZ_\gamma=Z_{\gamma+e_j}$. By induction on $|\alpha|$, $Z_0\in C^\infty$ and $\partial^\alpha Z_0=Z_\alpha$; take $F=Z_0$.
The covariance formula is $\mathbb EW(f)W(g)=\langle f,g\rangle$.
(ii) Apply (G) to both factors and then (C). For $|\alpha|,|\alpha'|\le1$, $B^{|\alpha|+|\alpha'|}\le B^2$.
(iii) Each $\partial^\alpha F$ is continuous, so the supremum over $Q$ equals the supremum over $Q'$; the covariance bound is (ii).
Let $\varphi=\partial^\alpha F$ with $|\alpha|=k$. Paper Lemma morrey, applied pathwise on $U$, gives $\sup_U|\varphi|^4\le C_M\int_U(|\varphi|^4+|\partial_1\varphi|^4+|\partial_2\varphi|^4)$. Take expectations
(Fubini; a centred Gaussian $X$ has $\mathbb EX^4=3(\mathbb EX^2)^2$; $\operatorname{vol}U=1$; by (i), $\mathbb E\varphi(x)^2=\|\partial^\alpha q\|_2^2$). This gives
$\mathbb E\sup_U|\varphi|\le(3C_M)^{1/4}(\|\partial^\alpha q\|_2+\|\partial_1\partial^\alpha q\|_2+\|\partial_2\partial^\alpha q\|_2)$. By (G),
$\|\partial^\gamma q\|_2\le AB^{|\gamma|}(|\gamma|!)^{\mathfrak s}c_{2\beta}^{1/2}$, so $\mathbb E\sup_U|\varphi|\le3(3C_M)^{1/4}c_{2\beta}^{1/2}AB^{k+1}((k+1)!)^{\mathfrak s}$.
Dividing by $(2B)^k(k!)^{\mathfrak s}$ and summing over the $k+1$ multi-indices of each order gives $m_1$; the series converges.
$\Lambda(c,L)$ is the union of $\lceil L\rceil^2$ closed squares of side $\le1$, each inside a closed unit square, and $\Theta(\bigcup Q_i)\le\sum_i\Theta(Q_i)$.
Stationarity of $F$ makes the law of $\Theta(\Lambda(c,L))$ independent of $c$.
(iv) By the chain rule, $D_v^kF=\sum_{|\alpha|=k}\frac{k!}{\alpha!}v^\alpha\partial^\alpha F$, and $\sum_{|\alpha|=k}\frac{k!}{\alpha!}|v_1|^{\alpha_1}|v_2|^{\alpha_2}=(|v_1|+|v_2|)^k\le2^{k/2}$. Since $2\sqrt2<3$, the bound follows.
For a symmetric matrix, $\|D^2F\|_{\rm op}=\max_{|v|=1}|v^{\mathsf T}D^2Fv|=\max_{|v|=1}|D_v^2F|$. $\square$

**Lemma R (real-variable remainders) [proved].** Let $q\in\mathcal G^{\mathfrak s}(B,A,\beta)$ and let $Q\subset\mathbb R^2$ be compact.
(i) If $[x,y]\subset Q$ and $d\ge1$, then $|F(y)-T_{x,d-1}(y)|\le\Theta(Q)(3B|y-x|)^d(d!)^{\mathfrak s-1}$, where $T_{x,d-1}$ is the Taylor polynomial of $F$ at $x$ of degree $\le d-1$.
(ii) If $e\subset Q$ is a closed segment of length λ containing at least $j\ge1$ distinct zeros of $F$, then $\sup_e|F|\le\Theta(Q)(3B\lambda)^j(j!)^{\mathfrak s-1}$.
*Proof.* (i) For $y\ne x$ let $v=(y-x)/|y-x|$ and $g(t)=F(x+t(y-x))$. Then $g^{(k)}(t)=|y-x|^kD_v^kF(x+t(y-x))$ and $T_{x,d-1}(y)=\sum_{k<d}g^{(k)}(0)/k!$. By Taylor's
theorem with Lagrange remainder and Lemma Θ(iv), $|g(1)-\sum_{k<d}g^{(k)}(0)/k!|\le\sup_{[0,1]}|g^{(d)}|/d!\le|y-x|^d\Theta(Q)(3B)^d(d!)^{\mathfrak s}/d!$.
(ii) Write $e=\{a+tv:0\le t\le\lambda\}$ and $g(t)=F(a+tv)$, with zeros $t_1<\dots<t_j$ in $[0,\lambda]$. Let $t\in[0,\lambda]$ with $g(t)\ne0$. The function
$\phi(r)=g(r)-g(t)\prod_i(r-t_i)/\prod_i(t-t_i)$ has the $j+1$ distinct zeros $t_1,\dots,t_j,t$. By Rolle's theorem, applied $j$ times, $\phi^{(j)}(\xi)=0$ for some $\xi\in[0,\lambda]$, i.e.
$g(t)=g^{(j)}(\xi)\prod_i(t-t_i)/j!$. Hence $|g(t)|\le\lambda^j\sup|g^{(j)}|/j!\le\Theta(Q)(3B\lambda)^j(j!)^{\mathfrak s}/j!$ by Lemma Θ(iv). $\square$

### 10.2 Zeros on segments
**Proposition E$_{\mathfrak s}$ [proved].** Let $q\in\mathcal G^{\mathfrak s}(B,A,\beta)$. Let $D_1\ge1$ be minimal with $K_GS_\beta(D_1)\le\sigma_0^2/2$, and put $D_e=D_1+1$ and
$c_{\rm E}=\frac{\log2}8(12B)^{-1/\mathfrak s}$. There is $C_{\rm E}<\infty$ such that the following holds for every finite family $E$ of closed segments of length $\le1$ whose midpoints $c_e$
are pairwise at distance $\ge D_e$, and all integers $k_e\ge1$:
$$\mathbb P\{\#(Z(F)\cap e)\ge k_e\ \ \forall e\in E\}\le\prod_{e\in E}C_{\rm E}e^{-c_{\rm E}k_e^{1/\mathfrak s}}.$$
The event is measurable. $\#(Z\cap e)\ge k$ holds iff there are $k$ pairwise disjoint closed subsegments with rational end parameters, on each of which $\min|F|=0$.
*Proof.* *Parameters.* For $k\ge1$ let $j(k)=\lfloor(k/(12B))^{1/\mathfrak s}\rfloor$ and $p(k)=\lceil6Bj(k)^{\mathfrak s-1}\rceil$. If $j=j(k)\ge1$, then $k\ge12B$, so $j\le k/(12B)\le k/2$, and
$pj\le6Bj^{\mathfrak s}+j\le k/2+k/2=k$.
*Step 1 (one segment).* Let $e$ have length $\lambda\le1$, let $k=k_e$ with $j=j(k)\ge1$ and $p=p(k)$, and let $\Theta_e:=\Theta(\Lambda(c_e,1))$; note $e\subset\Lambda(c_e,1)$.
Divide $e$ into $p$ closed subsegments $e_1,\dots,e_p$ of length $\lambda/p$, with midpoints $y_{e,1},\dots,y_{e,p}$. If $\#(Z\cap e)\ge k\ge pj$, then some $e_i$ contains $\ge j$ distinct
zeros, by pigeonhole. By Lemma R(ii) on $e_i$, using $j!\le j^j$ and $p\ge6Bj^{\mathfrak s-1}$,
$$|F(y_{e,i})|\le\sup_{e_i}|F|\le\Theta_e(3B/p)^j(j!)^{\mathfrak s-1}\le\Theta_e(3Bj^{\mathfrak s-1}/p)^j\le\Theta_e2^{-j}.$$
With $t_e:=2^{j/2}$, this gives $\{\#(Z\cap e)\ge k_e\}\subset\alpha_e\cup\varepsilon_e$, where $\alpha_e=\{\Theta_e>t_e\}$ and $\varepsilon_e=\{\exists i\le p:|F(y_{e,i})|\le t_e2^{-j}\}$.
*Step 2 (joint bounds).* Let $m_\Theta:=\mathbb E\Theta(\Lambda(0,1))\le m_1$ and $\sigma_\Theta^2:=K_G(1+(4\sqrt2+1)^2+2^\beta S_\beta(1))$.
(α) Let $E'\subset E$ with $t_e\ge2m_\Theta$ for $e\in E'$. Put $T=(\sum_{E'}t_e^2)^{1/2}$, $w_e=t_e/T$ and $\Upsilon=\sum_{E'}w_e\Theta_e$.
- Υ is the supremum of the countable centred Gaussian family $\sum_{E'}w_eX_e$, where $X_e$ runs over the family of $\Theta_e$ in Lemma Θ(iii).
- Points of $\Lambda(c_e,1)$ lie within $1/\sqrt2$ of $c_e$. So by Lemma Θ(iii), the Schur test and Lemma P ($b=\sqrt2$, $D=D_e\ge1$, plus the term $e'=e$), every member has variance $\le\sigma_\Theta^2$.
- $\mathbb E\Upsilon=m_\Theta\sum w_e\le T/2$, while $\Upsilon>T$ on $\bigcap_{E'}\alpha_e$.
- By (B5): $\mathbb P(\bigcap_{E'}\alpha_e)\le e^{-T^2/(8\sigma_\Theta^2)}=\prod_{E'}a_e$, with $a_e:=e^{-t_e^2/(8\sigma_\Theta^2)}$.

(ε) Let $E''\subset E$ and fix a choice $i_e\le p_e$ for $e\in E''$. The points $y_e:=y_{e,i_e}$ satisfy $|y_e-c_e|\le\frac12$, so they are pairwise $\ge D_1$ apart. The covariance matrix
of $(F(y_e))_{E''}$ has diagonal $\sigma_0^2$ and off-diagonal row sums $\le K_GS_\beta(D_1)\le\sigma_0^2/2$ (Lemma A2(i), whose proof only uses (W2), and Lemma P). By Gershgorin,
$\lambda_{\min}\ge\sigma_0^2/2$, and the density is $\le(\pi\sigma_0^2)^{-|E''|/2}$. Summing over the $\prod p_e$ choices gives
$\mathbb P(\bigcap_{E''}\varepsilon_e)\le\prod_{E''}g_e$, with $g_e:=2p_et_e2^{-j_e}(\pi\sigma_0^2)^{-1/2}$.
*Step 3.* Let $j_0=\max(1,\lceil2\log_2(2m_\Theta)\rceil)$ and $k_0=\min\{k:j(k)\ge j_0\}$; $j(k)$ is nondecreasing. Let $E_+=\{e:k_e\ge k_0\}$. Then
$\mathbb P\{\#(Z\cap e)\ge k_e\ \forall e\in E\}\le\mathbb P(\bigcap_{E_+}(\alpha_e\cup\varepsilon_e))$. Split $E_+$ according to which event occurs and use $\mathbb P(X\cap Y)\le\mathbb P(X)^{1/2}\mathbb P(Y)^{1/2}$:
$$\mathbb P\Big(\bigcap_{E_+}(\alpha_e\cup\varepsilon_e)\Big)\le\sum_{E_+=E'\sqcup E''}\prod_{E'}a_e^{1/2}\prod_{E''}g_e^{1/2}=\prod_{E_+}(a_e^{1/2}+g_e^{1/2}).$$
Here $p_e\le7Bj_e^{\mathfrak s-1}$, so $a_e^{1/2}+g_e^{1/2}\le e^{-2^{j_e}/(16\sigma_\Theta^2)}+(14B)^{1/2}(\pi\sigma_0^2)^{-1/4}j_e^{(\mathfrak s-1)/2}2^{-j_e/4}\le C_42^{-j_e/8}$, with
$C_4:=\sup_{j\ge1}2^{j/8}[e^{-2^j/(16\sigma_\Theta^2)}+(14B)^{1/2}(\pi\sigma_0^2)^{-1/4}j^{(\mathfrak s-1)/2}2^{-j/4}]<\infty$.
Since $j_e\ge(k_e/(12B))^{1/\mathfrak s}-1$, we get $2^{-j_e/8}\le2^{1/8}e^{-c_{\rm E}k_e^{1/\mathfrak s}}$. Take $C_{\rm E}=\max(2^{1/8}C_4,e^{c_{\rm E}k_0^{1/\mathfrak s}})\ge1$. $\square$

For $\mathfrak s=1$, $p(k)=\lceil6B\rceil$ is constant and the tails are exponential.

### 10.3 Box counts
**Proposition J$_{\mathfrak s}$ [proved].** Let $q\in\mathcal G^{\mathfrak s}(B,A,\beta)$ and $L\ge1$. Put $\kappa=(392B^2L^2)^{-1/(2\mathfrak s)}$ and $c_J=\kappa\log2/12$. Let $D_2\ge1$ be minimal with
$3K_1S_\beta(D_2)\le\lambda_0/2$ (λ₀ as in Lemma A2(ii), whose proof only uses (W1)–(W3)), and put $D_J=\max(1,D_2+\sqrt2(L+2),D_1+\sqrt2L)$. There is $C_J<\infty$ such that for every
finite $\mathcal C\subset\mathbb R^2$ with $|c-c'|\ge D_J$ for distinct $c,c'$ and all integers $k_c\ge1$:
$$\mathbb P\{N(F;\Lambda(c,L))\ge k_c\ \ \forall c\in\mathcal C\}\le\prod_{c\in\mathcal C}C_Je^{-c_Jk_c^{1/(2\mathfrak s)}}.$$
*Proof.* *Parameters.* For $c\in\mathcal C$ put:
- $d=d_c=\lfloor\kappa k_c^{1/(2\mathfrak s)}\rfloor$, $n=n_c=\lceil6BLd^{\mathfrak s-1}\rceil$, $\ell=L/n$;
- $t_c=2^{d/4}$, $\eta_c=2^{1-3d/4}$, $K_c=9\cdot2^{\mathfrak s}B^2t_c$, $\delta_c=\eta_c/K_c=2^{1-d}/(9\cdot2^{\mathfrak s}B^2)\le1$;
- $\Theta_c=\Theta(\Lambda(c,L+2))$.

Since $n\le7BLd^{\mathfrak s-1}$, we have $8n^2d^2\le392B^2L^2d^{2\mathfrak s}\le k_c$. Also $3B\ell d^{\mathfrak s-1}\le\frac12$.
*Step 1 (deterministic, for one $c$ with $d\ge2$).* Tile $\Lambda(c,L)$ by $n^2$ closed squares $Q_i$ of side ℓ with centres $x_i$, and let $E_c$ be the $2n(n+1)$ segments of length ℓ
that form their boundaries. As in Proposition J^τ, $N(F;\Lambda(c,L))\le\sum_iN(F;Q_i)+\sum_{e\in E_c}\#(Z\cap e)$.
- *Small squares.* By Lemma R(i) with $Q=\Lambda(c,L+2)$ and $|y-x_i|\le\ell$, we get $|F-T_{x_i,d-1}|\le\Theta_c(3B\ell d^{\mathfrak s-1})^d\le\Theta_c2^{-d}$ on $Q_i$. A.s. $\nabla F\ne0$ on $Z(F)$ (paper Lemma NS(b)), so Lemma T(ii) of BF-B ($m=d-1\ge1$) gives $N(F;Q_i)\le2(d-2)^2+E_{2\Theta_c2^{-d}}(F;Q_i)$.
- *Edges.* By Lemma R(ii), an edge $e\in E_c$ with $\ge d$ zeros has $\sup_e|F|\le\Theta_c(3B\ell d^{\mathfrak s-1})^d\le\Theta_c2^{-d}$.

Now suppose $N(F;\Lambda(c,L))\ge k_c$ and $\Theta_c\le t_c$.
- If $\sum_{E_c}\#(Z\cap e)\ge k_c/2$, some edge carries $\ge k_c/(4n(n+1))$ zeros. Since $4n(n+1)(d-1)\le8n^2(d-1)<k_c$, it carries $\ge d$ zeros, so its midpoint $m_e$ has $|F(m_e)|\le t_c2^{-d}$.
- Otherwise $\sum_iN(F;Q_i)>k_c/2\ge2n^2(d-2)^2$, so some $Q_i$ contains a local extremum $x$ with $0<|F(x)|\le2t_c2^{-d}=\eta_c$. By Lemma Θ(iv), $\sup_{\Lambda(c,L+2)}\|D^2F\|_{\rm op}\le K_c$. So BF-B Lemma C (with $\delta_c\le1$) gives $y\in\delta_c\mathbb Z^2\cap\Lambda(c,L+2)$ with $|F(y)|\le2\eta_c$ and $|\partial_iF(y)|\le\eta_c$ for $i=1,2$.

Hence a.s. $\{N(F;\Lambda(c,L))\ge k_c\}\subset\alpha_c\cup\gamma_c\cup\varepsilon_c$, where:
- $\alpha_c=\{\Theta_c>t_c\}$;
- $\gamma_c$ is the event that some $y\in\delta_c\mathbb Z^2\cap\Lambda(c,L+2)$ has $|F(y)|\le2\eta_c$ and $|\partial_1F(y)|,|\partial_2F(y)|\le\eta_c$;
- $\varepsilon_c$ is the event that some $e\in E_c$ has $|F(m_e)|\le t_c2^{-d}$.

*Step 2 (joint bounds for $S\subset\mathcal C$).*
(α) Argue as in Proposition E$_{\mathfrak s}$, Step 2(α). Points of $\Lambda(c,L+2)$ lie within $(L+2)/\sqrt2$ of $c$, so Lemma P ($b=\sqrt2(L+2)$) gives the variance proxy
$\sigma_{\Theta,L}^2:=K_G(1+(4\sqrt2(L+2)+1)^2+2^\beta S_\beta(1))$. With $m_{\Theta,L}:=\mathbb E\Theta(\Lambda(0,L+2))\le\lceil L+2\rceil^2m_1$: if $t_c\ge2m_{\Theta,L}$ on $S$, then
$\mathbb P(\bigcap_S\alpha_c)\le\prod_Sa_c$, where $a_c:=e^{-t_c^2/(8\sigma_{\Theta,L}^2)}$.
(γ) Fix $y_c\in\delta_c\mathbb Z^2\cap\Lambda(c,L+2)$ for $c\in S$. The covariance of $((F,\partial_1F,\partial_2F)(y_c))_{c\in S}$ is $\operatorname{blockdiag}(\Sigma_3,\dots,\Sigma_3)+Y$, where $Y$ vanishes on diagonal
blocks and its other entries are $\le K_1(1+|y_c-y_{c'}|)^{-\beta}$ (Lemma Θ(ii)). Since $|y_c-y_{c'}|\ge|c-c'|-\sqrt2(L+2)\ge D_2$, Schur and Lemma P give $\|Y\|_{\rm op}\le3K_1S_\beta(D_2)\le\lambda_0/2$.
By Weyl, the density is $\le(\pi\lambda_0)^{-3|S|/2}$, and the probability is $\le\prod_S16\eta_c^3(\pi\lambda_0)^{-3/2}$. There are $\le4(L+2)^2K_c^2/\eta_c^2$ choices of each $y_c$. Hence
$\mathbb P(\bigcap_S\gamma_c)\le\prod_Sg_c$, with $g_c:=64(\pi\lambda_0)^{-3/2}(L+2)^2K_c^2\eta_c=128\cdot81\cdot4^{\mathfrak s}(\pi\lambda_0)^{-3/2}B^4(L+2)^2\,2^{-d_c/4}$.
(ε) Fix $e_c\in E_c$ for $c\in S$. The midpoints lie in $\Lambda(c,L)$, so they are $\ge|c-c'|-\sqrt2L\ge D_1$ apart; Gershgorin applies as in Proposition E$_{\mathfrak s}$. Summing over the
$\le4n_c^2$ choices gives $\mathbb P(\bigcap_S\varepsilon_c)\le\prod_Se_c$, with $e_c:=8n_c^2t_c2^{-d_c}(\pi\sigma_0^2)^{-1/2}\le392B^2L^2(\pi\sigma_0^2)^{-1/2}d_c^{2\mathfrak s-2}2^{-3d_c/4}$.
*Step 3.* Let $k_0$ be minimal such that $d\ge\max(2,4\log_2(2m_{\Theta,L}))$ whenever $k\ge k_0$. Drop the constraints with $k_c<k_0$ (the event only grows). As in BF-B Proposition J, Step 4,
$$\mathbb P\Big(\bigcap_{k_c\ge k_0}(\alpha_c\cup\gamma_c\cup\varepsilon_c)\Big)\le\prod_{k_c\ge k_0}(a_c^{1/3}+g_c^{1/3}+e_c^{1/3})\le\prod_{k_c\ge k_0}C_52^{-d_c/12},$$
with $C_5:=\sup_{d\ge1}2^{d/12}(a^{1/3}+g^{1/3}+e^{1/3})<\infty$, the three bounds above being functions of $d$ alone. Since $d_c\ge\kappa k_c^{1/(2\mathfrak s)}-1$, the claim holds with
$C_J=\max(2^{1/12}C_5,e^{c_Jk_0^{1/(2\mathfrak s)}})$. $\square$

*Remark 10.1 (where $\mathfrak s$ costs).* With Gevrey order $\mathfrak s$, a degree-$d$ Taylor polynomial is accurate only on squares of side $\asymp d^{1-\mathfrak s}$. So a box of side
$L$ needs $n^2\asymp d^{2\mathfrak s-2}$ of them, and the tall count $2n^2(d-2)^2\asymp d^{2\mathfrak s}$ forces $d\asymp k^{1/(2\mathfrak s)}$. For $\mathfrak s=1$ this is the $\sqrt k$ of Proposition J.

### 10.4 Summing stretched-exponential tails
**Lemma H$_\gamma$ [proved].** Let $0<\gamma\le1$. Let $(S_j)_{j\in J}$ be $\mathbb Z_{\ge0}$-valued, $J$ finite, $J=\bigsqcup_{a=1}^PJ_a$, and suppose that for every $a$, every $B\subset J_a$ and all
integers $k_j\ge1$, $\mathbb P\{S_j\ge k_j\ \forall j\in B\}\le\prod_{j\in B}Ce^{-ck_j^\gamma}$. Let $\eta>0$, $\varkappa_\gamma=2^{\gamma-1}-2^{-1-\gamma}>0$, and
$A^{(\gamma)}_M=Ce^{-c2^{\gamma-1}M^\gamma}\sum_{k\ge1}e^{-c\varkappa_\gamma k^\gamma}$. Let $M_0^{(\gamma)}(C,c,\eta,P)$ be the least $M\in\mathbb N$ with $A^{(\gamma)}_M\le\eta/(2P)$.
It is nonincreasing in η, and $A^{(\gamma)}_M$ decreases in $M$. If $M\ge M^{(\gamma)}_0$ and $|J|\ge P/\eta$, then
$$\mathbb P\Big\{\sum_{j\in J}(S_j-M)_+\ge\eta|J|\Big\}\le P\exp\Big(-\frac c8\big(\eta|J|/P\big)^\gamma\Big).$$
For $\gamma=\frac12$ this is BF-B Lemma H.
*Proof.* BF-B's proof with these changes. Let $x=\eta|J|/P\ge1$, $Y_j=(S_j-M)_+$ and $\theta=c/(4x^{1-\gamma})$. Define $w_k=e^{\theta\min(k,x)}-e^{\theta\min(k-1,x)}$.
- $w_k=0$ for $k>x+1$.
- For $1\le k\le x+1\le2x$: $w_k\le\theta e^{\theta k}$, and $\theta k=\frac c4k^\gamma(k/x)^{1-\gamma}\le c2^{-1-\gamma}k^\gamma$.
- By concavity, $(M+k)^\gamma\ge2^{\gamma-1}(M^\gamma+k^\gamma)$.

So $\sum_kw_kCe^{-c(M+k)^\gamma}\le\theta A^{(\gamma)}_M$. The expansion of BF-B Lemma H gives $\mathbb E\prod_{J_a}e^{\theta\min(Y_j,x)}\le(1+\theta A^{(\gamma)}_M)^{|J_a|}\le e^{\theta A^{(\gamma)}_M|J|}$.
Chebyshev then gives $\mathbb P\{\sum_{J_a}\min(Y_j,x)\ge x\}\le e^{-\theta x+\theta x/2}=e^{-(c/8)x^\gamma}$. If $\sum_JY_j\ge\eta|J|$, some class has $\sum_{J_a}\min(Y_j,x)\ge x$. Take a union over $a$. $\square$

### 10.5 The theorems
**Theorem GU [proved].** Let $q\in\mathcal G^{\mathfrak s}(B,A,\beta)$ with $\mathfrak s\ge1$, $F=q*W$, and let ν and $S$ be as before. For every ε>0 there are $c>0$ and $C,R_0<\infty$ with
$$\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le C\exp\big(-c(\operatorname{vol}S(R))^{1/(2\mathfrak s)}\big)\qquad(R\ge R_0).$$
This is speed $R^{1/\mathfrak s}$. It applies to finite-range fields whose kernel is a compactly supported Gevrey function. For the kernel of Lemma G0(ii), which lies in every $\mathcal G^{\mathfrak s}$ with
$\mathfrak s>1$, it gives every speed $R^{1/\mathfrak s}$, $\mathfrak s>1$.
*Proof.* The proof of Theorem AU (§7) is followed verbatim, with the setting, (7.0)–(7.2), (a) and (c), except for the grid term, step (b) and the parameters below. In (c), paper
Lemma sigma applies to $\partial_iG_r$ because $|\partial_iq|\le AB(1+|x|)^{-\beta}$ by (G).
*Parameters.* Let $p_E=\lceil D_e\rceil$ and $P_E=2p_E^2$.
- (s1$^G$) $s\in2\mathbb N$, $s\ge8$, with $M_{\rm grid}:=\lfloor\eta s/8\rfloor\ge M_0^{(1/\mathfrak s)}(C_{\rm E},c_{\rm E},\eta,P_E)$.
- (s2) as in §7. Then $L=s+4$; $D_J,C_J,c_J$ come from Proposition J$_{\mathfrak s}$, and $p_1=\lceil D_J/s\rceil$.
- (M) $M\ge\max(\eta s^2,M_0^{(1/(2\mathfrak s))}(C_J,c_J,\eta s^2,p_1^2))$, and $\delta=\eta s^2/(3M)$.
- (μ) and (r) as in §7.
- (R) $R_0$ such that for $R\ge R_0$: $|J^+|\ge p_1^2/(\eta s^2)$, $\eta s^2|J^+|\ge2P_E$, and the volume condition of §7.

*Grid term.* $|E_{\rm grid}|\le4s|J^+|$, so $\sum_{E_{\rm grid}}\#(Z\cap e)\le M_{\rm grid}|E_{\rm grid}|+\sum_{E_{\rm grid}}(\#(Z\cap e)-M_{\rm grid})_+\le\frac{\eta s^2}2|J^+|+\sum_{E_{\rm grid}}(\#(Z\cap e)-M_{\rm grid})_+$.
Give the unit edge $[k,k+e_i]$ the class $(k\bmod p_E,i)$. There are $P_E$ classes, and distinct edges of one class have midpoints $\ge p_E\ge D_e$ apart. So Proposition E$_{\mathfrak s}$ gives the
hypothesis of Lemma H$_{1/\mathfrak s}$ in each class. Apply that lemma with $J=E_{\rm grid}$, $P=P_E$ and $\eta_H:=\eta s^2|J^+|/(2|E_{\rm grid}|)\ge\eta s/8\ge\eta$. It is admissible because
$M_{\rm grid}\ge M_0^{(1/\mathfrak s)}(\cdot,\eta)\ge M_0^{(1/\mathfrak s)}(\cdot,\eta_H)$ and $\eta_H|E_{\rm grid}|=\eta s^2|J^+|/2\ge P_E$. It gives
$$\mathbb P\Big\{\sum_{E_{\rm grid}}\#(Z\cap e)>\eta s^2|J^+|\Big\}\le P_E\exp\Big(-\frac{c_{\rm E}}8\Big(\frac{\eta s^2|J^+|}{2P_E}\Big)^{1/\mathfrak s}\Big).$$
*(b).* As in §7(b), with Proposition J$_{\mathfrak s}$ ($L=s+4$) and Lemma H$_{1/(2\mathfrak s)}$:
$\mathbb P\{\sum_{J^+}(S_j-M)_+\ge\eta s^2|J^+|\}\le p_1^2\exp(-\frac{c_J}8(\eta s^2|J^+|/p_1^2)^{1/(2\mathfrak s)})$.
*Conclusion.* As in §7, outside seven exceptional events $N_S(R;F)\le(\nu+7\eta)|J^+|s^2\le(\nu+\varepsilon)\operatorname{vol}S(R)$. Since $|J^+|\ge\operatorname{vol}S(R)/s^2$, their probabilities are
$\le e^{-c_0\operatorname{vol}S(R)/s^2}$ (five events), $\le P_Ee^{-c'(\operatorname{vol}S(R))^{1/\mathfrak s}}$ (grid) and $\le p_1^2e^{-c''(\operatorname{vol}S(R))^{1/(2\mathfrak s)}}$ (truncation). $\square$

**Corollary GC [proved].** For $q\in\mathcal G^{\mathfrak s}$: $\mathbb P\{|N_S(R;F)-\nu\operatorname{vol}S(R)|>\varepsilon\operatorname{vol}S(R)\}\le Ce^{-c(\operatorname{vol}S(R))^{1/(2\mathfrak s)}}+2e^{-c\operatorname{vol}S(R)}$ for
$R\ge R_0$. This follows from Theorem GU and paper Theorem 1.1, whose hypotheses (W1)–(W3) hold.

**Theorem GL [proved].** For $q\in\mathcal G^{\mathfrak s}(B,A,\beta)$, every bounded open convex $S\ni0$, ε>0 and δ∈(0,1], there are $c>0$ and $C,R_0$ with
$$\mathbb P\{N^{\ge\delta}_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le C\exp\big(-c(\operatorname{vol}S(R))^{1/\mathfrak s}\big)\qquad(R\ge R_0),$$
which is speed $R^{2/\mathfrak s}$; ν counts all components, as in Theorem AL.
*Proof.* Follow the proof of Theorem AL (§8) with the grid term of Theorem GU and step (iii) replaced as follows. Let $h=\delta/2$, and let $n_h$ and $S^{(\delta)}_j$ be as in §8.
*Parameters.*
- (s1$^G$), (s2), (μ) and (r) (with $\bar\delta$).
- (M) $M\ge\max(\eta s^2,M_0^{(1/\mathfrak s)}(n_hC_{\rm E},c_{\rm E}n_h^{-1/\mathfrak s},\eta s^2,p_2^2))$, where $p_2:=\lceil(D_e+\sqrt2(s+5))/s\rceil$.
- (R) $|J^+|\ge p_2^2/(\eta s^2)$, $\eta s^2|J^+|\ge2P_E$, and the volume condition.

*(iii′) Joint tails of $S^{(\delta)}_j$.* Let $B$ lie in one residue class mod $p_2$, and let $k_j\ge1$. If $S^{(\delta)}_j\ge k_j$, then one of the $\le n_h$ edges $e\in\mathcal E_h$ that meet $Q_j^{+2}$ has
$\#(Z\cap e)\ge\lceil k_j/n_h\rceil$. Such edges have midpoints in $\Lambda(sj,s+5)$. For a choice $(e_j)_{j\in B}$, the midpoints are therefore $\ge p_2s-\sqrt2(s+5)\ge D_e$ apart, and Proposition E$_{\mathfrak s}$
applies. Summing over the $\le n_h^{|B|}$ choices:
$\mathbb P\{S^{(\delta)}_j\ge k_j\ \forall j\in B\}\le\prod_Bn_hC_{\rm E}e^{-c_{\rm E}n_h^{-1/\mathfrak s}k_j^{1/\mathfrak s}}$. Lemma H$_{1/\mathfrak s}$ ($P=p_2^2$, $\eta s^2$ in place of η) gives
$\mathbb P\{\sum_{J^+}(S^{(\delta)}_j-M)_+\ge\eta s^2|J^+|\}\le p_2^2\exp(-\frac{c_{\rm E}n_h^{-1/\mathfrak s}}8(\eta s^2|J^+|/p_2^2)^{1/\mathfrak s})$.
*Conclusion.* As in §8, with the grid term of Theorem GU. The seven exceptional probabilities are $\le Ce^{-c(\operatorname{vol}S(R))^{1/\mathfrak s}}$. $\square$

**Corollary GL′ [proved].** $\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le Ce^{-c(\operatorname{vol}S(R))^{1/\mathfrak s}}+\mathbb P\{N^{<\delta}_S(R;F)>\frac\varepsilon2\operatorname{vol}S(R)\}$.

*Remark 10.2 (finite range).*
- For compactly supported $q\in\mathcal G^{\mathfrak s}$, $\mathfrak s>1$, Theorem GU gives an upper tail $e^{-cR^{1/\mathfrak s}}$, stretched-exponential in $R$. For such
  finite-range fields the best bound we found in the literature is McAuley's $O(R^{-N})$ (his Corollary 2.5 applies, since the covariance has compact support).
- By sheet item (3), the speed $R^2$ for such a field would force $\mathbb P\{X\ge k\}\le C'e^{-c'k}$ for the count $X$ in one unit square. Proposition J$_{\mathfrak s}$ gives only $e^{-ck^{1/(2\mathfrak s)}}$, and whether exponential single-square tails hold for a finite-range field is open (§12).
- For $q$ as in Lemma G0(ii), the bounds hold for every $\mathfrak s>1$, with constants depending on $\mathfrak s$.

## 11. Numerics [numerical]
Script: `code_A/check_lemmas.py`. Output: `code_A/check_lemmas_output.txt` (run time about 10 s; numpy, scipy). The script tests only explicit
inequalities used in the proofs or in the examples. It is evidence for the constants, not part of any proof.
- **N1 (Lemma P).** Separated sets tested:
  - the triangular lattice of spacing $D$, the densest $D$-separated set, with an integral tail beyond radius $400D$;
  - random sequential adsorption sets.

  Parameters: $\beta\in\{2.2,2.5,3,4\}$, $D\in\{1,2,4\}$, $b\in\{0,\sqrt2,4\sqrt2\}$.
  All sums are below the bounds $S_\beta(D)$ and $(4b+1)^2+2^\beta S_\beta(D)$, with ratio $\le0.09$. The bound is valid and crude, which is all the proofs need.
- **N2 (convolution bound (C)).** The integral was computed on a polar grid for $\beta\in\{2.2,3,4\}$, $|x|\in\{0,1,5,20,100\}$. Ratio to $2^{\beta+1}c_\beta(1+|x|)^{-\beta}$: $\le0.125$.
- **N3 (Lemma 0 on examples).**
  - (E3), with $(\gamma,\tau)=(1.5,0.5)$ and $(1.2,0.9)$, on random points of the tube: $\sup|q(x+iy)|(1+|x|)^{2\gamma}$ is 3.56 and 8.97, against the claimed $A=(2/(1-\tau^2))^\gamma$ = 4.35 and 16.86.
  - (E3) on $\mathbb R^2$, $|\alpha|\le2$: $\sup|\partial^\alpha q|(1+|x|)^\beta$ is below the Cauchy constants $A_\alpha$ by factors of 5–800.
  - (E2): $\sup|\operatorname{sech}(t+iy)|e^{|t|}\le1/c_\tau$ for τ∈{0.5,1.2,1.5}.
- **N4 ((E3) covariance).** For γ∈{1.2,1.5,2.5}, $K(r)$ was computed by a one-dimensional quadrature after the angular integral was done in closed form
  ($\int_0^\pi(a+b\cos\phi)^{-\gamma}d\phi=\pi a^{-\gamma}{}_2F_1(\frac\gamma2,\frac{\gamma+1}2;1;\frac{b^2}{a^2})$).
  - $K(r)r^{2\gamma}$ tends to a constant, numerically $\approx2\int q=2\pi/(\gamma-1)$ (12.566 at γ=1.5, $r=300$).
  - So the covariance decays exactly like $|x|^{-2\gamma}$, as claimed in (E3), and McAuley's superpolynomial corollary does not apply to (E3).
  - The lower bound $K(r)\ge\pi2^{-\gamma}(1+(r+1)^2)^{-\gamma}$ of (E3) holds at all tested $r$.

No simulation of nodal counts was run: Propositions E^τ and J^τ concern tails far beyond any sample size (compare BF-B §11, which probed the
observable range for Bargmann–Fock), and nothing in §§4–10 depends on such data.

## 12. Claim ledger, reuse, obstacles, missing statement
### 12.1 Claim ledger
| claim | statement (short) | tag | § |
|---|---|---|---|
| Lemma 0 | tube bound for $q$ ⇒ bounds for all $\partial^\alpha q$ on $T_{\tau/2}$; $\mathcal A\subset$(W1)–(W3) | proved | 1 |
| Remark 1.1 | $\lvert\hat q(\lambda)\rvert\le Ac_\beta e^{-\tau'\lvert\lambda\rvert}$ | proved | 1 |
| (E1)–(E3) | Gaussian-type, sech, and $(1+\lvert x\rvert^2)^{-\gamma}$ kernels lie in $\mathcal A$; (E3) has covariance $\asymp\lvert x\rvert^{-2\gamma}$ | proved (N3, N4 consistent) | 1 |
| Literature | McAuley Cor. 2.5 is superpolynomial (fields with super-polynomially decaying covariance, boxes); nothing exponential found | verdict: NEW AS FAR AS WE CAN TELL | 2 |
| Dictionary D1–D26 | every BF-specific step and its replacement; analytic cut-off not needed | — | 3 |
| Lemmas A1, A2, (B2$^\tau$) | complexification on $T_{\tau/2}$; covariance bounds; point laws | proved | 4 |
| Lemmas P, D, Col | separated and bounded-density sums; colouring | proved (N1, N2 consistent) | 4 |
| Proposition E^τ, Corollary E′^τ | joint exponential moments of zeros on axis-parallel segments | proved | 5 |
| Lemma J₀, Proposition J^τ | joint tails $C_Je^{-c_J\sqrt k}$ of box counts | proved | 6 |
| **Theorem AU** (item (a)) | $q\in\mathcal A$: $\mathbb P\{N_S(R)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le Ce^{-c\sqrt{\operatorname{vol}S(R)}}$ | **proved** | 7 |
| **Corollary AC** (item (c)) | $q\in\mathcal A$: two-sided concentration at speed $R$ | **proved** | 7 |
| **Theorem AL** (item (b)) | $q\in\mathcal A$: $\mathbb P\{N^{\ge\delta}_S(R)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le7e^{-c\operatorname{vol}S(R)}$ | **proved** | 8 |
| Corollary AL′ | only components of diameter $<\delta$ can obstruct speed $R^2$ | proved | 8 |
| Remark 9.2 | (MEP$_{\rm joint}$) ⇒ (OBT) ⇒ speed $R^2$, for $q\in\mathcal A$ | sketch | 9 |
| Lemma G0 | compactly supported $q\in\mathcal G^{\mathfrak s}$, $\mathfrak s>1$; one $q$ in all $\mathcal G^{\mathfrak s}$, $\mathfrak s>1$ | proved | 10 |
| Lemmas Θ, R, H$_\gamma$ | random Gevrey constant; Taylor and interpolation remainders; summing tails $e^{-ck^\gamma}$ | proved | 10 |
| Propositions E$_{\mathfrak s}$, J$_{\mathfrak s}$ | joint tails $e^{-ck^{1/\mathfrak s}}$ (segments), $e^{-ck^{1/(2\mathfrak s)}}$ (boxes) | proved | 10 |
| **Theorem GU**, Corollary GC | $q\in\mathcal G^{\mathfrak s}$: upper tail $\le Ce^{-c(\operatorname{vol}S(R))^{1/(2\mathfrak s)}}$ (speed $R^{1/\mathfrak s}$); two-sided | proved | 10 |
| **Theorem GL**, Corollary GL′ | $q\in\mathcal G^{\mathfrak s}$: large components $\le Ce^{-c(\operatorname{vol}S(R))^{1/\mathfrak s}}$ (speed $R^{2/\mathfrak s}$) | proved | 10 |
| N1–N4 | numerical checks of Lemma P, (C), Lemma 0 on examples, (E3) covariance | numerical | 11 |
| Speed $R^2$ upper tail for any $q\in\mathcal A$ (BF included) | — | **open** | 12.4 |

None of these claims has been audited yet.

### 12.2 Which BF lemmas are reused verbatim and which change
This summarises §3 (items D1–D26) and the proofs above.
- **Reused verbatim** (statements and proofs apply as written, with Lemma 0 or (G) supplying the decay hypotheses):
  - BF-A Lemmas 1–4, Proposition 1, Theorem 1 and (F1)–(F8);
  - paper Lemmas wn, NS, morrey, remainder, hoeffding, convex, stab, Corollary count, fewbad, sigma (the last with $A'=\max(A,A_{(1)})$, resp. $AB$);
  - BF-B §3, Lemma T, Lemma C, Lemma S, Lemma H (as Lemma H$_{1/2}$), Lemma H′, (B5)–(B9), (B11);
  - in BF-B §§8–9, the setting, (8.0), (8.0′), (8.1), (8.2), (9.1), steps (a), (c), (i), (ii), and the conclusions.
- **Changed:**
  - (B1), (B2) → Lemma A1 and (B2$^\tau$);
  - (B3) → (B3$^\tau$) in Lemma J₀;
  - (B4) → Lemma A2;
  - (B10) → Lemma 0;
  - Proposition E → Proposition E^τ (subdivision, Jensen radius $\ell_\tau$, Lemma D, Lemma Col; no rotation invariance);
  - Corollary E′ → E′^τ;
  - Proposition J → Lemma J₀ + Proposition J^τ (tiling, min trick);
  - Theorem B → Theorem AU, Theorem B′ → Theorem AL, Corollary B1 → AC, Corollary B′1 → AL′ (inputs replaced);
  - BF-B Theorem 10.2 → Remark 9.2 [sketch].
- **New** (no BF counterpart): Lemmas P, D, Col, G0, Θ, R, H$_\gamma$; Propositions E$_{\mathfrak s}$, J$_{\mathfrak s}$; Theorems GU, GL.
- **Not needed:** BF-A's explicit $K_{G_r}$ bounds, Pitt / positive association (BF-A Proposition 5), and an analytic cut-off.
- The bound for the count in one box by low-degree approximation (BF-B Lemma T and Proposition J, hence Lemma J₀, Proposition J^τ and Proposition J$_{\mathfrak s}$ here)
  follows the mechanism of Diatta–Lerario (Theorem 8 of the arXiv version, arXiv:1812.10137) and Ancona (Theorem 1.5, arXiv:2009.11951) in the rarefaction literature for
  Kostlan polynomials, which began with Gayet–Welschinger (Theorem 1). Those results concern counts of the order of the maximal count, not concentration near $\nu\operatorname{vol}$.

### 12.3 Obstacles
- (O1)–(O3) of BF-B §10.2 apply unchanged to every $q\in\mathcal A$:
  - (O1) no deterministic shortcut;
  - (O2) the factorial-moment route overshoots;
  - (O3) decoupling at tiny scales.
- (O3) is *worse* for power-law kernels. Replacing $F$ by $F_r$ changes values by $\asymp\|q1_{|x|>r}\|_2\asymp r^{1-\beta}$, not $e^{-r^2}$. So the information "$|F|\le e^{-c_*\sqrt k}$" survives only if $r\ge e^{c\sqrt k}$. The proofs of §§5–6 avoid truncation altogether (Gershgorin at separated points), and any proof of (MEP$_{\rm joint}$) for power-law kernels would have to do the same.
- (O4) of BF-B ("the method is specific to analytic fields") is **partly removed** by §10. Gevrey kernels, including finite-range ones, get Propositions E$_{\mathfrak s}$ and J$_{\mathfrak s}$ and Theorems GU and GL, at the lower speeds $R^{1/\mathfrak s}$ and $R^{2/\mathfrak s}$.
- What remains of (O4):
  - for $C^\infty$ kernels outside every Gevrey class, no tail bound for box counts is available by this method;
  - for Gevrey order $\mathfrak s>1$, the loss $k^{1/2}\to k^{1/(2\mathfrak s)}$ comes from Remark 10.1 (small Taylor squares), and we see no way to avoid it with Lemma T.
- (O5) [new, observation] For $\mathfrak s>1$ the grid term also loses: Proposition E$_{\mathfrak s}$ gives only $e^{-ck^{1/\mathfrak s}}$ per edge. Exponential moments of zeros on segments (as in Proposition E^τ) use Jensen's formula, which needs analyticity.

### 12.4 The missing statement
**For the task (items (a), (b), (c) for the analytic class): nothing is missing.** Theorems AU and AL and Corollary AC are proved for every $q\in\mathcal A$. This class
contains the task's class: holomorphic on $T_\tau$ with $|\partial^\alpha q(x+iy)|\le A(1+|x|)^{-\beta}$ for $|\alpha|\le2$ and $\beta>2$. No adjustment of the derivative count or of β is needed.
Only $\alpha=0$ is used.

**For the speed $R^2$ (target (U) for $q\in\mathcal A$; open for Bargmann–Fock too).**
- The weakest sufficient missing statement is (OBT) for $F=q*W$: joint exponential tails $\prod_cC_{\rm O}e^{-c_{\rm O}k_c}$ for box counts in separated boxes.
- A stronger but more concrete one is (MEP$_{\rm joint}(c_*)$): joint exponential tails for the number of local extrema with $|F|\le e^{-c_*\sqrt k}$.
- Their reduction to target (U) transfers to $\mathcal A$ (Remark 9.2, [sketch]); the smallest missing lemma is the same as for Bargmann–Fock.
- Evidence for (MEP) (BF-B §10.1, (E1)–(E4)) transfers, with different constants:
  - one short extremum costs $\approx\eta\log(e/\eta)$, via the κ- and γ-steps of Lemma J₀ with $K^2\asymp\log(e/\eta)$;
  - the Taylor-coefficient heuristic.
- Evidence against: (O1)–(O3) above.

**For finite-range fields.** By sheet item (3), the speed $R^2$ requires exponential tails $\mathbb P\{X\ge k\}\le C'e^{-c'k}$ for the count $X$ in one unit square. This
is the single-box form of (OBT). Proposition J$_{\mathfrak s}$ gives $e^{-ck^{1/(2\mathfrak s)}}$ for Gevrey kernels. To raise the speed of Theorem GU from $R^{1/\mathfrak s}$ to $R$
for $\mathfrak s>1$, the missing inputs are joint tails $e^{-c\sqrt k}$ for box counts and $e^{-c\sqrt k}$ for edge zero counts, i.e. Propositions J and E at exponent $\frac12$ without analyticity.
For edge zero counts this would follow from a one-dimensional statement: $\mathbb P\{\#(Z\cap e)\ge k\}\le Ce^{-c\sqrt k}$, jointly over separated unit segments, for $C^\infty$ (Gevrey) restrictions.
Evidence for: for analytic processes, single-interval overcrowding bounds in one dimension are super-exponential (BF-B (E4)); for Gevrey processes we know
no reference. Evidence against: none found, but we have no proof.
