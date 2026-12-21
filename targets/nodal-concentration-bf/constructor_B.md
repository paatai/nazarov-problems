STATUS (2026-12-20 22:54 PT): VERSION 2 COMPLETE — fixes F1–F9 of the hostile audit `audit_hostile_B.md` applied; results unchanged (Theorem B, Corollary B1,
Theorem B′ and the reductions of §10 proved; target (U) open, reduced to (OBT) and further to (MEP$_{\rm joint}$)); blind reconstruction pending.

VERSION 2 (2026-12-20 22:54 PT). Applies fixes F1–F9 of the hostile audit `audit_hostile_B.md` to version 1 (commit d2e3d5ae, md5 2df879f5532eecc5fda39b669c11a516, 454 lines). No other mathematical change.
Changes in version 2 (labels of the audit's §13):
- F1 (§0, §10, §12): the chain is (U♭) ⇒ (MEP$_{\rm joint}$) ⇒ (OBT) ⇒ target (U); (OBT) is the weakest sufficient missing statement, (MEP$_{\rm joint}$) a stronger
  sufficient one; no relation between (OBT) and (MEP$_1$) is claimed.
- F2 (§0, §9, §12): Theorem B′ is stated at the level ν of all components; no optimality is claimed.
- F3 (§8, §9, §10): every parameter condition is written out ($M\ge\max(\eta s^2,M_0)$ and why; $|J^+|\ge p_1^2/(\eta s^2)$; the closed-tile version of A §7; $J^+$
  defined with $S(R)$ or its closure).
- F4 ((B11), §6, §9): counts in closed squares are random variables; outer probability for $N^{\ge\delta}$, $C$, $E_\eta$.
- F5: maxima of $|\Psi|$ are written $\Psi^*$ (the letter $M$ is the truncation level); $(\theta_{\rm E},C_{\rm E})$ for the $h=1$ constants of Proposition E;
  $(\theta_\flat,C_\flat)$, $(D_{\rm M},C_{\rm M},c_{\rm M})$, $(D_{\rm O},C_{\rm O},c_{\rm O})$ for the constants of (U♭), (MEP$_{\rm joint}$), (OBT); $c_*$ for the exponent in (MEP); $\bar\delta$ for the
  fraction of A's Lemma 4 in §9.
- F6 (§0, §2, §8): Corollary B1 has speed $R$, i.e. $e^{-c\sqrt{\operatorname{vol}S(R)}}$; McAuley (Corollary 2.5) and Lakshmi Priya (Theorems 1.6, 1.8) are cited precisely.
- F7 (§2, §5, §6): credits to Basu–Dembo–Feldheim–Zeitouni (Proposition E) and to Gayet–Welschinger, Diatta–Lerario, Ancona (Lemma T, Proposition J);
  the overcrowding reference as given by the audit.
- F8 (§9): $n_h$ is a maximum over translates. F9 (§3, §9, §11): the borderline oval of Proposition 3.1; the hypotheses of Lemma S; the docstring of
  `code_B/bf_tails.py` (not edited).

# Constructor B (continuation run) — nodal-concentration-bf (N095 / P100-Q3): towards Lemma U for Bargmann–Fock

Curated by Paata Ivanisvili. Role: constructor B, continuation run (rules of `targets/ROLES.md`). Started 2026-12-20 20:49 PT.
Target (called **target (U)** below): the upper tail $\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le C(\varepsilon)e^{-c(\varepsilon)R^2}$ for the Bargmann–Fock field.
In this file **Lemma U** means A's joint exponential moments of the $T_i$, which imply target (U) by A's Theorem 2.
Tags: **[proved]** (complete proof in this file; the hostile audit `audit_hostile_B.md` rated every such item VALID or VALID WITH FIXES, and the fixes are
applied in this version; blind reconstruction pending), **[conditional on X]**, **[numerical]** (evidence only), **[failed]**,
[heuristic], [open], [sketch]. Notation and the verified results (Theorem 1, Propositions 5, 6, Lemmas 2–4) are those of `constructor_A.md`;
"the paper" is `paper/nodal-concentration-bf/main.tex`, whose Theorem 1.1 is A's Theorem 1.

## 0. Results of this run (full table in §12)
- §3 **(LB2) is false** [proved]: the "local Bezout" lemma proposed in A §8(ii) as the smallest missing lemma fails for every $C,\kappa$,
  already for polynomials; A's remark that it holds for polynomials by Harnack + Bernstein–Walsh is wrong (both bounds bound a quantity
  *above* by the degree). No bound of the number of components (or of extrema) in terms of complex growth alone exists.
- §4 Lemma T (tall/short decomposition) [proved]: if $|u-P|\le\tau$ on a compact convex $Q$, $\deg P\le m$, then
  $N(u;Q)\le2(m-1)^2+E_{2\tau}(u;Q)$, $E_\eta$ = number of local extrema with $0<|u|\le\eta$. This is the deterministic replacement for (LB2).
- §5 Proposition E [proved]: joint exponential moments of the zero counts of $F$ on lattice segments (the boundary half of Lemma U; A §8(i) was a sketch).
  The mechanism is that of Basu–Dembo–Feldheim–Zeitouni (Jensen's formula plus decorrelation; §2).
- §6 Proposition J [proved]: joint stretched-exponential tails $\mathbb P\{N(F;\Lambda(c,L))\ge k_c\ \forall c\}\le\prod_cC_Je^{-c_J\sqrt{k_c}}$ for well-separated boxes.
  Lemma T and Proposition J share the mechanism "low-degree approximation plus a Bezout/Harnack bound" of the Kostlan rarefaction literature (§2).
- §8 **Theorem B (upper tail at speed $R$)** [proved]: $\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le Ce^{-c\sqrt{\operatorname{vol}S(R)}}=Ce^{-c'R}$ for Bargmann–Fock.
  With Theorem 1: two-sided concentration at speed $R$, $\mathbb P\{|N_S(R;F)/\operatorname{vol}S(R)-\nu|>\varepsilon\}\le Ce^{-c\sqrt{\operatorname{vol}S(R)}}=Ce^{-c'R}$, i.e.
  stretched-exponential in the area (N095(a) asks for speed $R^2$; the lower tail alone has speed $R^2$ by Theorem 1).
- §9 **Theorem B′ (large components, speed $R^2$, at the level of all components)** [proved]: for every fixed $\delta\in(0,1]$,
  $\mathbb P\{N^{\ge\delta}_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le7e^{-c\operatorname{vol}S(R)}$, where $N^{\ge\delta}_S$ counts the components of diameter $\ge\delta$ and
  ν is the Nazarov–Sodin constant of *all* components. This is not concentration of $N^{\ge\delta}$ about its own mean, and no matching lower bound
  is proved. Hence target (U) holds as soon as, for every ε, the components of diameter $<\delta$ (some δ) satisfy
  $\mathbb P\{N^{<\delta}_S(R;F)>\varepsilon\operatorname{vol}S(R)\}\le Ce^{-cR^2}$ (the converse is sketched).
- §10 **Missing statements [open].** Proved reductions: (U♭) (joint exponential moments of critical-point counts) ⇒ (MEP$_{\rm joint}$) ⇒ (OBT) ⇒ target (U),
  and (U♭) ⇒ Lemma U ⇒ target (U). **The weakest sufficient missing statement isolated is (OBT)**, joint exponential tails of the component counts
  in separated boxes. **(MEP$_{\rm joint}$)** is a stronger sufficient statement: an exponential joint tail for the number of local extrema with values
  $|F|\le e^{-c_*\sqrt k}$ in separated boxes; it is the most concrete target. No relation between (OBT) and the single-box core (MEP$_1$) of
  (MEP$_{\rm joint}$) is proved. Evidence for and against.
- §11 Numerics [numerical]: checks of §3; single-box tails, short extrema and small components of simulated BF.

## 1. Setting and cited facts
**Field.** $F=q*W$, $q(x)=\sqrt{2/\pi}\,e^{-|x|^2}$, $W$ white noise on $\mathbb R^2$; covariance $K(x-y)=e^{-|x-y|^2/2}$ (A §1). We use A's notation:
$\Lambda(x,t)=x+[-t/2,t/2]^2$; $N(u;A)$ = number of components of $Z(u)$ contained in $A$; $F_r=(q\chi_r)*W$, $G_r=F-F_r$;
$\mathrm{Crit}_\mu(u;A)=\{x\in A:|u(x)|\le\mu,|\nabla u(x)|\le\mu\}$; $U_i=i+[0,1]^2$. Further notation: for $\eta>0$ and a set $Q$,
$$C(u;Q):=\#\{x\in Q:\nabla u(x)=0\},\qquad X_\eta(u;Q):=\#\{x\in Q:\nabla u(x)=0,\ 0<|u(x)|\le\eta\}.$$
$\mathcal E_h$ ($0<h\le1$) is the set of closed segments $[hk,h(k+e_i)]$, $k\in\mathbb Z^2$, $i\in\{1,2\}$ (edges of the lattice $h\mathbb Z^2$).
For $u\in\mathbb C^2$ write $u\cdot u=u_1^2+u_2^2$; for $z\in\mathbb C^2$, $z=a+ib$ with $a,b\in\mathbb R^2$.

**(B1) Complexification** [standard; proof included]. A.s. the continuous version of $F$ extends to an entire function $\Psi$ on $\mathbb C^2$, with
$\Psi(z)=W(q(z-\cdot))$ a.s. for each $z$, and for $z=a+ib$, $w=c+id$:
$$\mathbb E\Psi(z)\Psi(w)=e^{-(z-w)\cdot(z-w)/2},\qquad\mathbb E\Psi(z)\overline{\Psi(w)}=e^{-(z-\bar w)\cdot(z-\bar w)/2},\qquad\text{both of modulus}\le e^{-|a-c|^2/2+|b|^2+|d|^2}.$$
*Proof.* $k_z:=q(z-\cdot)\in L^2(\mathbb R^2;\mathbb C)$ ($|q(z-y)|=\sqrt{2/\pi}\,e^{-|a-y|^2+|b|^2}$) and $z\mapsto k_z$ is holomorphic into $L^2_{\mathbb C}$. Put
$\Psi_0(z)=W(\operatorname{Re}k_z)+iW(\operatorname{Im}k_z)$; $\mathbb E|\Psi_0(z)-\Psi_0(w)|^2=\|k_z-k_w\|_2^2\le C_\rho|z-w|^2$ for $|z|,|w|\le\rho$, so (Kolmogorov–Chentsov, Gaussian
moments) $\Psi_0$ has a continuous version $\Psi$ on $\mathbb C^2\cong\mathbb R^4$. For a closed polydisc $D$ with rational centre and radius and $z\in\operatorname{int}D$, Cauchy's
formula $k_z=(2\pi i)^{-2}\oint_{\partial_0D}k_\zeta\,d\zeta_1d\zeta_2/((\zeta_1-z_1)(\zeta_2-z_2))$ holds as a Bochner integral in $L^2$; $W$ is an isometry
$L^2\to L^2(\Omega)$, hence commutes with the integral, and for the continuous version the $L^2(\Omega)$-integral equals the pathwise integral a.s.
So for each $z\in\operatorname{int}D$, a.s. $\Psi(z)$ equals the Cauchy integral of $\Psi$ over the torus $\partial_0D$; both sides are continuous in $z$, so a.s.
they agree on $\operatorname{int}D$, and $\Psi$ is holomorphic there. Countably many such $D$ cover $\mathbb C^2$. On $\mathbb R^2$, $\Psi(x)=W(q(x-\cdot))=F(x)$ a.s. for
each $x$, and both are continuous. Covariances: $\mathbb E\Psi(z)\Psi(w)=\int q(z-y)q(w-y)dy$ is holomorphic in $(z,w)$ and equals $e^{-|z-w|^2/2}$ for real
arguments, hence equals $e^{-(z-w)\cdot(z-w)/2}$; $\overline{q(u)}=q(\bar u)$ gives the second formula. Moduli: $\operatorname{Re}((z-w)\cdot(z-w))=|a-c|^2-|b-d|^2$,
$\operatorname{Re}((z-\bar w)\cdot(z-\bar w))=|a-c|^2-|b+d|^2$, and $|b\pm d|^2\le2|b|^2+2|d|^2$. $\square$

**(B2) Real processes from $\Psi$.** $X(z,\varphi):=\operatorname{Re}(e^{i\varphi}\Psi(z))$ is a centred real Gaussian process with $\sup_\varphi X(z,\varphi)=|\Psi(z)|$ and
(using $\mathbb E[\operatorname{Re}A\operatorname{Re}B]=\frac12\operatorname{Re}(\mathbb EA\bar B+\mathbb EAB)$) $|\operatorname{Cov}(X(z,\varphi),X(w,\psi))|\le e^{-|a-c|^2/2+|b|^2+|d|^2}$. $\Psi$ is stationary under real
translations and invariant under real rotations (the covariances depend only on $z-w$, $z-\bar w$ through $u\cdot u$).

**(B3) Cauchy estimates, Taylor remainder.** Let $c\in\mathbb R^2$, $L>0$, $D(c,L)=\{z:|z_k-c_k|\le L,\ k=1,2\}$, $\Psi^*:=\max_{D(c,L)}|\Psi|$, and
$T_d(x)=\sum_{|\alpha|<d}\partial^\alpha F(c)(x-c)^\alpha/\alpha!$ (real polynomial of degree $\le d-1$). Cauchy's estimates on the polydisc give
$|\partial^\alpha F(c)|\le\alpha!\,\Psi^*L^{-|\alpha|}$, so for $x\in\Lambda(c,L)$ (where $|x_k-c_k|\le L/2$):
$$|F(x)-T_d(x)|\le\Psi^*\sum_{n\ge d}(n+1)2^{-n}=\Psi^*(d+2)2^{1-d}.$$
(Notation: maxima of $|\Psi|$ are written $\Psi^*$ with indices; the letter $M$ is reserved for the truncation level of §§8–10.)

**(B4) Point distributions.** $(F(x),\partial_1F(x),\partial_2F(x))\sim N(0,I_3)$. $\operatorname{Cov}(\partial^\alpha F(x),\partial^\beta F(y))=(-1)^{|\beta|}\partial^{\alpha+\beta}K(x-y)$; for $|\alpha|,|\beta|\le1$
these entries are bounded by $(1+|w|^2)e^{-|w|^2/2}\le2e^{-|w|^2/4}$, $w=x-y$; for $|\alpha|=|\beta|=2$ by $C_4e^{-|w|^2/4}$ ($C_4$ absolute).

**(B5) Borell–TIS** (A, (F5)): $(Z_t)_{t\in T}$ centred Gaussian, $T$ countable, $\sup Z<\infty$ a.s. $\Rightarrow$ $\mathbb E\sup Z<\infty$ and
$\mathbb P\{\sup Z-\mathbb E\sup Z>u\}\le e^{-u^2/(2\sigma_T^2)}$, $\sigma_T^2=\sup_t\operatorname{Var}Z_t$. **Schur test:** for a symmetric matrix, $\lambda_{\max}\le\max_i\sum_j|a_{ij}|$.
**Gershgorin:** for a symmetric matrix with unit diagonal, $\lambda_{\min}\ge1-\max_i\sum_{j\ne i}|a_{ij}|$.

**(B6) Jensen's formula.** If $\phi$ is holomorphic on a neighbourhood of $\{|\zeta|\le\rho\}$ and $\phi(0)\ne0$, then
$\sum_{|a|<\rho,\ \phi(a)=0}\log(\rho/|a|)=\frac1{2\pi}\int_0^{2\pi}\log|\phi(\rho e^{i\theta})|d\theta-\log|\phi(0)|$ (zeros with multiplicity). Consequently the number of zeros
in $\{|\zeta|\le\rho/2\}$ is at most $\log_2(\max_{|\zeta|=\rho}|\phi|/|\phi(0)|)$.

**(B7) Bezout** (affine plane curves; e.g. Fulton, *Algebraic curves*, §5.3, applied to the homogenizations, which are coprime when the
polynomials are): if $g_1,g_2\in\mathbb C[x,y]$ have no common non-constant factor, then $\#\{z\in\mathbb C^2:g_1(z)=g_2(z)=0\}\le\deg g_1\deg g_2$.

**(B8) Sard.** For a $C^\infty$ map $\mathbb R^2\to\mathbb R^2$ the set of critical values has Lebesgue measure zero.

**(B9) Bulinskaya** (A, (F4)): a.s. $0$ is a regular value of $F$; a.s. $F(c)\ne0$ for every $c$ in a fixed countable set.

**(B10) Verified inputs from A** (audited, `AUDIT.md`): Lemma 2 (flow box / tube lemma), Lemma 3 (Hölder–Hoeffding), Lemma 4 (few tiles with
large remainder, with the bound for $\partial_iG_r$ valid for BF), Proposition 1, Theorem 1, and the proof of Theorem 2 (conditional on Lemma U;
checked in full by the two paper audits, per the problem sheet). §8 below reuses the proof of Theorem 2 and replaces every use of Lemma U.

**(B11) Measurability.** For a bounded open $U$ and a random field Φ with $C^2$ paths such that a.s. $|\Phi|+|\nabla\Phi|>0$ on $\bar U$, $N(\Phi;U)$ is a
random variable and a.s. finite (the paper, Corollary cor:count (c), (d)); for $\Phi=F$ the hypothesis holds on all of $\mathbb R^2$ by (B9). For a closed square
$\Lambda(c,L)$,
$$N(\Phi;\Lambda(c,L))=\lim_{n\to\infty}N(\Phi;\operatorname{int}\Lambda(c,L+\tfrac1n)),$$
a decreasing limit of a.s. finite counts: a component (a compact set) contained in $\Lambda(c,L)$ lies in every $\operatorname{int}\Lambda(c,L+\frac1n)$, and a
component contained in all of them lies in their intersection $\Lambda(c,L)$. Hence the counts in closed squares used below ($N(F;\Lambda(c,L))$ in
Proposition J, $N(F;Q_j)$ and $S_j=N(F;Q_j^{+2})$ in §8) are random variables. For $F_r$ the same holds on the event that multiplies each count of $F_r$
(as in the paper's remark after Corollary cor:count): $\tilde Y_j=N(F_r;Q_j^{+1})$ enters only through $\tilde X_j$, which contains the factor
$1[\mathrm{Crit}_\mu(F_r;Q_j^{+2})=\varnothing]$, and on that event $|F_r|+|\nabla F_r|>0$ on $Q_j^{+2}\supset\Lambda(sj,s+2+\frac1n)$. Zero counts on segments,
$\#(Z(F)\cap e)$, are random variables as in the paper (proof of Theorem thm:upper). We do not check the measurability of the counts
$N^{\ge\delta}$ (§9), $C(F;\cdot)$ and $E_\eta(F;\cdot)$ (§10); for events and variables defined by them, $\mathbb P$ and $\mathbb E$ denote outer probability
and outer expectation. Every bound for them below is obtained by inclusion in measurable events, countable subadditivity, or Hölder's inequality applied to
measurable majorants, all of which hold for outer measures.

## 2. Literature check (2026-12-20)
Searches: arXiv API (math.PR): nodal; "component count"; "nodal count"; overcrowding; "critical points" ∧ moments ∧ Gaussian; "critical points" ∧
"large deviation"; "excursion sets" ∧ concentration; "Bargmann-Fock" ∧ concentration; "number of nodal domains"; Kostlan ∧ concentration.
OpenAlex citing works of Basu–Dembo–Feldheim–Zeitouni (W2760007865, 15 works), of Lakshmi Priya's concentration paper (W7204188448, 5 works) and of
the overcrowding paper (W3116244152, 4 works); all titles inspected. Two web searches (summaries not trusted; one summary wrongly attributes to
arXiv:2012.10302 an upper bound for general fields — its Theorem 1.6 concerns spectral measures on the unit circle, i.e. eigenfunctions).
TeX sources read (in /tmp): arXiv:2012.10857, 2305.17586, 2601.04002 (v2).

Relevant findings:
- **No exponential upper-tail bound at any speed** for the nodal component count of Bargmann–Fock (or any non-eigenfunction planar field) was found.
  McAuley, arXiv:2601.04002 v2 (Feb 2026), **Corollary 2.5** ("Superpolynomial concentration"): two-sided $O(R^{-N})$ for every $N$ on boxes $\Lambda_R$, for a
  broad class of fields (covariance decaying faster than every power; BF included) and of functionals; its introduction still lists RV19/BMR20 as the
  state of the art for lower bounds. Theorem 1 of A (verified) is the speed-$R^2$ lower tail.
- *Eigenfunction context for Corollary B1.* Lakshmi Priya, arXiv:2012.10302, "Concentration for nodal component count of Gaussian Laplace eigenfunctions":
  Theorem 1.6 gives, for stationary planar fields whose spectral measure is supported on the unit circle and has no atoms (monochromatic fields, e.g. the
  random plane wave), the two-sided bound $Ae^{-a\varepsilon^{16}/\omega(1/R)}$ (ω = modulus of continuity of the spectral distribution function), i.e. speed $R$
  when the spectral density is bounded; Theorem 1.8 gives a lower bound $e^{-C_\kappa R}$ for $\mathbb P\{N_R\le\kappa\pi R^2\}$ (κ small, spectral density
  $\psi>0$ with $\sqrt\psi\in C^5$), so speed $R$ is sharp for those fields. The method relies on properties of Laplace eigenfunctions and does not apply
  to BF. (Theorems 1.9, 1.10 there treat spherical harmonics and arithmetic waves on balls.)
- **Lakshmi Priya, "Overcrowding estimates for zero count and nodal length of stationary Gaussian processes"**, arXiv:2012.10857; published as
  "Overcrowding estimates for the nodal volume of stationary Gaussian processes", Int. Math. Res. Not. IMRN 2023, no. 7, 6132–6163 (online 2022),
  DOI 10.1093/imrn/rnac035. Theorem 1.2: under (A2) and finite spectral moments,
  $\mathbb P(L_T>4nT)\le6\exp\{-\frac{\epsilon n^2}2\log(\frac B{L_n^{1/n}}(\frac nT)^{1-4\epsilon})\}$ for the nodal length $L_T$ in $[0,T]^2$; for Gaussian spectral measure (Bargmann–Fock)
  $\log\mathbb P(L_T\ge\ell)\lesssim-(\ell^2/T^2)\log\ell$ (Table 2). One-dimensional analogue for zero counts (Theorem 1.1). These are **single-box** bounds; they
  control long components (a component of diameter $\ge\delta$ has length $\ge2\delta$) but say nothing about tiny components, and give no joint
  bounds over many boxes. Our Proposition E (joint, edges) and Theorem B′ (joint, long components) are in the spirit of these results.
- Feldheim–Feldheim–Lakshmi Priya, arXiv:2303.14808 (J. Anal. Math. 2025): one-dimensional overcrowding/undercrowding transitions.
- Gass–Stecconi, arXiv:2305.17586: all moments of the number of critical points in a compact set are finite (Bargmann–Fock included). The proof
  (Kergin interpolation) gives **no growth rate in the order $p$**, hence no tail bound of the type needed here. Ancona–Letendre, arXiv:2307.10659:
  same type of result via multijets.
- Muirhead, arXiv:1901.11336: second-moment bound for critical points with heights in shrinking windows (relevant to §10, but second moments only).
- Hegde, arXiv:2612.12353 (Dec 2026), "Critical point holes": $-\log\mathbb P\{\text{no critical point in }B_R\}=R^{2+o(1)}$ for short-range fields incl.
  Bargmann–Fock (a lower-tail statement for critical points; not about upper tails).
- Ladgham–Lachièze-Rey, arXiv:2209.04150: local repulsion of planar critical points (second factorial moment in small balls).
- **Credit for Proposition E.** Basu–Dembo–Feldheim–Zeitouni, arXiv:1709.06760 ("Exponential concentration for zeroes of stationary Gaussian processes"):
  §3 applies Jensen's formula to the analytic extension of the process along the line, Proposition 3.6 decorrelates positive and negative fractional
  moments of products over diluted points, and §4 (Lemma 4.1) treats diagonally dominant Gaussian laws. Proposition E is a planar, edge-by-edge version
  of this mechanism, with Borell–TIS for one weighted supremum and Gershgorin in place of their moment computations. We found no higher-dimensional
  follow-up treating upper tails of component counts.
- **Credit for Lemma T and Proposition J (Kostlan rarefaction).** The mechanism "low-degree approximation plus a Bezout/Harnack bound" is that of:
  Gayet–Welschinger, "Exponential rarefaction of real curves with many components", Publ. Math. IHÉS 113 (2011), 69–96, Theorem 1 (as cited by
  Diatta–Lerario: the Kostlan measure of real plane curves of degree $d$ with more than $\frac{(d-1)(d-2)}2+1-ad$ components is $O(e^{-cd})$);
  Diatta–Lerario, arXiv:1812.10137 ("Low degree approximation of random polynomials"), Theorem 8 ($\mathbb P\{b(Z(p))\ge\alpha d^n\}\le\gamma_1e^{-\gamma_2d}$, via
  approximation by polynomials of degree $O(\sqrt{d\log d})$); Ancona, arXiv:2009.11951 ("Exponential rarefaction of maximal real algebraic hypersurfaces"),
  Theorems 1.2 and 1.3 (rarefaction, and exponential rarefaction, of maximal hypersurfaces) and Theorem 1.5 (approximation by sections of lower degree).
  These results concern counts of Harnack/Milnor order, far above the mean, not concentration near $\nu\operatorname{vol}S(R)$.
Verdict: Theorem B (speed-$R$ upper tail), Corollary B1 (two-sided concentration at speed $R$ for a planar non-eigenfunction field) and Theorem B′ (speed $R^2$
for long components, at the level $(\nu+\varepsilon)\operatorname{vol}S(R)$) are NEW AS FAR AS WE CAN TELL (the hostile audit's own search agrees); Proposition E is a
planar version of the Basu–Dembo–Feldheim–Zeitouni mechanism (Jensen's formula for zero counts on segments is classical); Lemma T and the (LB2)
counterexample are elementary, and Lemma T with Proposition J follows the Kostlan rarefaction philosophy above.

## 3. (LB2) is false
A §8(ii) proposed as the smallest missing deterministic lemma:
(LB2) *there are $C,\kappa$ such that every $u$ real-analytic near $U=[0,1]^2$ with a holomorphic extension to $U^{\mathbb C}_2=\{z\in\mathbb C^2:d(z,U)<2\}$ satisfies
$N(u;U)\le C(1+\log(\sup_{U_2^{\mathbb C}}|u|/\sup_U|u|))^\kappa$*, and asserted that it is "true for polynomials with κ=2 by Harnack's bound and Bernstein–Walsh".

**Proposition 3.1 [proved].** For $K\ge1$ let $u_K(x,y)=(x-\frac12)^2-e^{-2K}(\sin(Ky)-\frac12)$ (entire, real on $\mathbb R^2$). Then
$\sup_{U_2^{\mathbb C}}|u_K|<8$, $\sup_U|u_K|\ge\frac14$, and $N(u_K;U)\ge\frac K{2\pi}-\frac12$. Hence (LB2) fails for every $C,\kappa$. The same holds for the number of local
extrema of $u_K$ in $U$.

*Proof.* If $z\in U_2^{\mathbb C}$ there is $w\in U$ with $|z-w|<2$, so $|z_1-\frac12|<\frac52$ and $|\operatorname{Im}z_2|<2$; hence $|(z_1-\frac12)^2|<\frac{25}4$ and $|\sin(Kz_2)|\le\cosh(K\operatorname{Im}z_2)\le e^{2K}$,
so $|u_K(z)|<\frac{25}4+1+\frac12<8$. Since $K\ge1>\pi/6$, there is $y\in[0,1]$ with $\sin(Ky)=\frac12$, and $u_K(0,y)=\frac14$.
Let $g(y)=\sin(Ky)-\frac12$ and, for integers $j\ge0$, $I_j=((\frac\pi6+2\pi j)/K,(\frac{5\pi}6+2\pi j)/K)$; $g>0$ on $I_j$, $g=0$ at its endpoints, and $g<0$ just outside $\bar I_j$.
If $\bar I_j\subset(0,1)$, put $\Gamma_j=\{(x,y):y\in\bar I_j,\ (x-\frac12)^2=e^{-2K}g(y)\}$, the union of the graphs $x=\frac12\pm e^{-K}\sqrt{g(y)}$, which meet exactly at the
two endpoints. $\nabla u_K=(2(x-\frac12),-Ke^{-2K}\cos(Ky))$ does not vanish on $\Gamma_j$ (at the endpoints $|\cos(Ky)|=\sqrt3/2$). So $\Gamma_j$ is a compact connected
1-manifold, i.e. a smooth closed curve; $Z(u_K)$ has no points with $y$ just outside $\bar I_j$ (there $(x-\frac12)^2=e^{-2K}g(y)<0$ is impossible), so $\Gamma_j$ is open and
closed in $Z(u_K)$: it is a component. $|x-\frac12|\le e^{-K}/\sqrt2<\frac12$ on $\Gamma_j$, so $\Gamma_j\subset\operatorname{int}U$. The number of $j\ge0$ with $(\frac{5\pi}6+2\pi j)/K<1$ is at least
$\frac{K-5\pi/6}{2\pi}\ge\frac K{2\pi}-\frac12$. Each $\Gamma_j$ bounds a region on which $u_K<0$ attains a minimum, a local extremum. $\square$

*Polynomial version.* Replace $\sin t$ by its Taylor polynomial $S_n(t)$ of degree $2n-1$, $n=\lceil20K\rceil$. For complex $|t|\le4K$,
$|\sin t-S_n(t)|\le\sum_{j\ge2n+1}|t|^j/j!\le e^{|t|}(e|t|/(2n+1))^{2n+1}\le e^{4K}3^{-40K}$ (as $j!\ge(j/e)^j$ and $4eK/(40K)<\frac13$);
on $U_2^{\mathbb C}$, $|z_2|<\sqrt{13}<4$, so $|Kz_2|<4K$. So $p_K:=(x-\frac12)^2-e^{-2K}(S_n(Ky)-\frac12)$ differs from $u_K$ by at most $e^{2K}3^{-40K}$ on $U_2^{\mathbb C}$, and on $[0,1]$ the functions
$\tilde g=S_n(K\cdot)-\frac12$, $\tilde g'$ differ from $g$, $g'$ by at most $Ke^{4K}3^{-40K}$ (same estimate for the derivative series, the Taylor series of $\cos$). Since $|g'|\ge K\sqrt3/2-o(1)$ near
the endpoints of each $I_j$ and $|g|$ is bounded below away from them, $\tilde g$ has exactly one simple zero near each endpoint and the sign pattern of $g$;
the argument above gives $N(p_K;U)\ge\frac K{2\pi}-\frac12$ with $\deg p_K=2n-1\asymp K$ and $\sup_{U_2^{\mathbb C}}|p_K|/\sup_U|p_K|\le33$. So (LB2) fails for polynomials too.
(A borderline oval: if the right endpoint of the last interval $\bar I_j\subset(0,1)$ lies within $O(e^{4K}3^{-40K})$ of $y=1$, the corresponding oval of $p_K$ may
leave $U$. With $x=(K-\frac{5\pi}6)/(2\pi)$, the number of $j\ge0$ with $(\frac{5\pi}6+2\pi j)/K<1$ is $\lceil x\rceil$, and this can happen only when $x$ exceeds the
integer $n'=\lceil x\rceil-1$ by $O(Ke^{4K}3^{-40K})$; then the count is still $\ge n'=\frac K{2\pi}-\frac12+\frac1{12}-(x-n')>\frac K{2\pi}-\frac12$.)
The flaw in A's polynomial remark: Harnack gives $N\lesssim(\deg p)^2$ and Bernstein–Walsh gives $\log(\sup_{U_2^{\mathbb C}}|p|/\sup_U|p|)\lesssim\deg p$; both bound
quantities *above* by the degree, so no inequality between $N$ and the growth ratio follows.

**Consequence.** Any proof of Lemma U must use probability in the degenerate directions: configurations like $u_K$ (a function nearly degenerate
along a line plus a tiny oscillation) have bounded growth ratio but many components. They are exactly the "short" components of Lemma T
below: each oval of $u_K$ surrounds a critical point with critical value $-e^{-2K}/2$.

## 4. Lemma T: tall and short components (deterministic replacement for (LB2))
For a function $u$, a set $Q$ and $\eta>0$ let $E_\eta(u;Q):=\#\{x\in Q:x\text{ is a local extremum of }u,\ 0<|u(x)|\le\eta\}$ $(\le X_\eta(u;Q)$ for $u\in C^1)$.

**Lemma T [proved].** Let $Q\subset\mathbb R^2$ be compact and convex, $O\supset Q$ open, $u\in C^2(O)$ with $\nabla u\ne0$ on $Z(u)$. Then
(i) $N(u;Q)\le\#\{x\in Q:x\text{ is a local extremum of }u,\ u(x)\ne0\}$;
(ii) if $P$ is a real polynomial of degree $\le m$ ($m\ge1$) and $\tau>0$ with $|u-P|\le\tau$ on $Q$, then $N(u;Q)\le2(m-1)^2+E_{2\tau}(u;Q)$.

*Proof.* Let Γ be a component of $Z(u)$ contained in $Q$. It is a compact connected 1-manifold, i.e. a $C^2$ Jordan curve. Let $D_\Gamma$, $E_\Gamma$ be the bounded and
unbounded components of $\mathbb R^2\setminus\Gamma$; by the Jordan curve theorem $\partial D_\Gamma=\partial E_\Gamma=\Gamma$.
*Step 1: $\bar D_\Gamma\subset Q$.* If $x\notin\operatorname{conv}\Gamma$, an open half-plane $H\ni x$ misses $\operatorname{conv}\Gamma$; $H$ is connected, unbounded and disjoint from Γ, so $x\in E_\Gamma$.
Hence $D_\Gamma\subset\operatorname{conv}\Gamma\subset Q$ and $\bar D_\Gamma=D_\Gamma\cup\Gamma\subset Q$.
*Step 2: inner collar.* Let $\lambda=\frac12\min_\Gamma|\nabla u|>0$, choose $\ell_0>0$ with $\{d(\cdot,\Gamma)<\ell_0\}\subset O$ and $|\nabla u|>\lambda$ there, and put $\mu=\lambda\ell_0$. The flow-box part of
A's Lemma 2 (whose proof is local to $W_\Gamma=\{d(\cdot,\Gamma)<\ell_0\}$; hypothesis (a) holds since $|\nabla u|>\lambda$ on $W_\Gamma$) gives a $C^1$ map $\Psi:\Gamma\times(-\mu,\mu)\to W_\Gamma$ with
$u(\Psi(p,s))=s$, $\Psi(p,0)=p$, whose image $A_\Gamma$ is an open connected neighbourhood of Γ. The sets $A^\pm=\Psi(\Gamma\times(0,\pm\mu))$ are connected, disjoint from Γ, and
$A_\Gamma\setminus\Gamma=A^+\cup A^-$. Both $D_\Gamma$ and $E_\Gamma$ meet $A_\Gamma\setminus\Gamma$ (Γ is their common boundary and $A_\Gamma$ is a neighbourhood of Γ), so one of $A^\pm$
lies in $D_\Gamma$ and the other in $E_\Gamma$; call $A^{\rm in}_\Gamma$ the one in $D_\Gamma$. On it $u$ has a constant sign $\sigma_\Gamma$, and $\Gamma\subset\overline{A^{\rm in}_\Gamma}$.
*Step 3: the inner domain.* Let $\Omega_\Gamma$ be the component of $O\setminus Z(u)$ containing $A^{\rm in}_\Gamma$. It is connected and disjoint from Γ, so $\Omega_\Gamma\subset D_\Gamma$; $\sigma_\Gamma u>0$ on
$\Omega_\Gamma$, $\Gamma\subset\bar\Omega_\Gamma\subset\bar D_\Gamma\subset Q$. If $y\in\partial\Omega_\Gamma$ had $u(y)\ne0$, a disc around $y$ in $O\setminus Z(u)$ would meet $\Omega_\Gamma$ and so lie in it; hence $u=0$ on $\partial\Omega_\Gamma$.
*Step 4: injectivity.* Suppose $\Omega_\Gamma=\Omega_{\Gamma'}$ with $\Gamma\ne\Gamma'$. Then $\Gamma'\subset\bar\Omega_\Gamma\subset D_\Gamma\cup\Gamma$, so $\Gamma'\subset D_\Gamma$, and symmetrically $\Gamma\subset D_{\Gamma'}$. The set
$\mathbb R^2\setminus D_\Gamma=\bar E_\Gamma$ is connected, unbounded and disjoint from $\Gamma'$, so it lies in $E_{\Gamma'}$; in particular $\Gamma\subset E_{\Gamma'}$, a contradiction. So distinct Γ give
distinct, hence disjoint, components $\Omega_\Gamma$ of $O\setminus Z(u)$.
*Step 5: (i).* $\sigma_\Gamma u$ attains its maximum over the compact set $\bar\Omega_\Gamma$ at some $x_\Gamma$; as $u=0$ on $\partial\Omega_\Gamma$ and $\sigma_\Gamma u>0$ on $\Omega_\Gamma$, $x_\Gamma\in\Omega_\Gamma$ is a local
maximum of $\sigma_\Gamma u$, i.e. a local extremum of $u$ with $u(x_\Gamma)\ne0$, $x_\Gamma\in Q$. The points $x_\Gamma$ are distinct (disjoint $\Omega_\Gamma$). This proves (i).
*Step 6: tall and short.* Call Γ short if $|u(x_\Gamma)|\le2\tau$; short Γ are counted injectively by $E_{2\tau}(u;Q)$. Let Γ be tall. Then $\sigma_\Gamma P(x_\Gamma)\ge|u(x_\Gamma)|-\tau>\tau$; let
$V_\Gamma$ be the component of the open set $\{\sigma_\Gamma P>\tau\}$ containing $x_\Gamma$. On $\partial\Omega_\Gamma\subset Q$ we have $u=0$, so $|P|\le\tau$; thus $V_\Gamma\cap\partial\Omega_\Gamma=\varnothing$, and the connected
set $V_\Gamma$, which meets $\Omega_\Gamma$, is contained in $\Omega_\Gamma$ ($V_\Gamma=(V_\Gamma\cap\Omega_\Gamma)\sqcup(V_\Gamma\setminus\bar\Omega_\Gamma)$ with both parts open). So $V_\Gamma$ is a bounded component of
$\{P>\tau\}$ or of $\{-P>\tau\}$, and distinct tall Γ give distinct $V_\Gamma$ (disjoint $\Omega_\Gamma$).
*Step 7: a real polynomial $p$ of degree $\le m$ has at most $(m-1)^2$ bounded components of $\{p>t\}$, for every $t\in\mathbb R$.* Let $V_1,\dots,V_k$ be distinct bounded
components. As in Step 3, $p=t$ on $\partial V_i$; pick $y_i\in V_i$, let $\delta_0=\min_i(p(y_i)-t)>0$ and $\bar V_i\subset B(0,\rho_0)$. For $a\in\mathbb R^2$ with $2|a|\rho_0<\delta_0$, $p_a(x)=p(x)+a\cdot x$
satisfies $p_a(y_i)>\max_{\partial V_i}p_a$, so $p_a$ has an interior maximum $z_i\in V_i$ over $\bar V_i$, and $\nabla p(z_i)=-a$. By Sard (B8) applied to $\nabla p$ we may choose
such an $a$ with $-a$ a regular value of $\nabla p$. Then $z_1,\dots,z_k$ are distinct common zeros of $g_j=\partial_jp+a_j$ ($j=1,2$; degree $\le m-1$) at which the Jacobian
$D^2p$ is invertible. Let $h=\gcd(g_1,g_2)$ in $\mathbb C[x,y]$, $g_j=hk_j$. If $h(z_i)=0$ then $\nabla g_j(z_i)=k_j(z_i)\nabla h(z_i)$, so the Jacobian rows are proportional and
$\det D^2p(z_i)=0$: impossible. Hence $k_1(z_i)=k_2(z_i)=0$ for all $i$, and $k_1,k_2$ are coprime of degree $\le m-1$; Bezout (B7) gives $k\le(m-1)^2$ (if some $g_j\equiv0$ or
$m=1$, the Jacobian is singular everywhere and $k=0$).
Steps 5–7 give $N(u;Q)\le\#\text{short}+\#\text{tall}\le E_{2\tau}(u;Q)+2(m-1)^2$. $\square$

*Remark 4.1.* Lemma T is sharp in the sense of §3: $u_K$ is within $\tau=e^{-2K}$ of the polynomial $(x-\frac12)^2+e^{-2K}/2$ of degree 2, has no tall components and
$\asymp K$ short ones, each around an extremum with value $-e^{-2K}/2$.

## 5. Proposition E: joint exponential moments of zeros on lattice segments
The mechanism (Jensen's formula for the analytic extension along a line, plus decorrelation of negative moments at separated points) is that of
Basu–Dembo–Feldheim–Zeitouni, arXiv:1709.06760, §3 (Jensen) and §4 (Lemma 4.1, diagonally dominant Gaussian laws); see §2.

**Proposition E [proved].** For every $h\in(0,1]$ there are $\theta_h>0$, $C_h<\infty$ such that for every finite $E\subset\mathcal E_h$
$$\mathbb E\exp\Big(\theta_h\sum_{e\in E}\#(Z(F)\cap e)\Big)\le C_h^{|E|}.$$
By Hölder ($\mathbb Ee^{\lambda X}\le(\mathbb Ee^{\theta X})^{\lambda/\theta}$, $0\le\lambda\le\theta$) the same bound holds with $\theta_h$ replaced by any $\theta\in(0,\theta_h]$.
We write $\theta_{\rm E}$, $C_{\rm E}$ for the values of $\theta_h$, $C_h$ at $h=1$, and assume $C_h\ge1$.

*Proof.* Let $n=|E|$. For $e\in E$ let $c_e$ be its midpoint, $v_e\in\{e_1,e_2\}$ its direction, $\phi_e(\zeta)=\Psi(c_e+\zeta v_e)$ (entire in $\zeta\in\mathbb C$, (B1)), and
$\Psi^*_e=\max_{|\zeta|\le1}|\phi_e(\zeta)|$. A.s. $F(c_e)\ne0$ for all $e$ (B9). Real zeros of $F$ on $e$ are zeros of $\phi_e$ in $[-h/2,h/2]\subset\{|\zeta|\le\frac12\}$, so by (B6) with ρ=1
$$\#(Z(F)\cap e)\le\log_2\big(\Psi^*_e/|F(c_e)|\big)\qquad(\text{a.s.}).$$
With $a=\theta/\log2$ and Cauchy–Schwarz, $\mathbb Ee^{\theta\sum_e\#(Z\cap e)}\le\big(\mathbb E\prod_e(\Psi^*_e)^{2a}\big)^{1/2}\big(\mathbb E\prod_e|F(c_e)|^{-2a}\big)^{1/2}$.
*First factor.* By AM–GM, $\prod_e(\Psi^*_e)^{2a}\le(\Phi^2/n)^{an}$ with $\Phi=(\sum_e(\Psi^*_e)^2)^{1/2}$. Now $\Phi=\sup\sum_e\beta_eX(c_e+\zeta_ev_e,\varphi_e)$ over $\beta\in\mathbb Q^E$ with $|\beta|\le1$, $\beta\ge0$, and
rational $\zeta_e$ ($|\zeta_e|\le1$), $\varphi_e$ — a countable centred Gaussian family (B2). For $z=c_e+\zeta v_e$, $|\operatorname{Im}z|\le1$ and $|\operatorname{Re}z-c_e|\le1$, so by (B2) and the Schur test
every member has variance $\le\sigma_h^2:=\sup_{e}\sum_{e'\in\mathcal E_h}e^{2}e^{-(|c_e-c_{e'}|-2)_+^2/2}<\infty$. Also $\mathbb E\Phi\le(\mathbb E\Phi^2)^{1/2}=\sqrt n\,m_h$, $m_h^2:=\mathbb E(\Psi^*_e)^2<\infty$ (Borell–TIS;
independent of $e$ by stationarity and rotation invariance, (B2)). Put $Y=(\Phi-\mathbb E\Phi)_+$; then $\Phi^2/n\le2m_h^2+2Y^2/n\le2m_h^2e^{Y^2/(nm_h^2)}$, so
$\mathbb E(\Phi^2/n)^{an}\le(2m_h^2)^{an}\mathbb Ee^{aY^2/m_h^2}$. By (B5), $\mathbb P\{Y>u\}\le e^{-u^2/(2\sigma_h^2)}$, hence $\mathbb Ee^{\lambda Y^2}\le1+\lambda/(1/(2\sigma_h^2)-\lambda)\le2$ for $\lambda\le1/(4\sigma_h^2)$.
So if $a\le m_h^2/(4\sigma_h^2)$, the first expectation is $\le2(2m_h^2)^{an}\le A_h^n$, $A_h:=2\max(1,2m_h^2)^a$.
*Second factor.* Let $p=\lceil4/h\rceil$. Write $e=[hk,h(k+e_i)]$ and give $e$ the class $(k\bmod p,i)$; there are $P=2p^2$ classes, and two midpoints in the same class are at
distance $\ge hp\ge4$. By Hölder with $P$ factors, $\mathbb E\prod_e|F(c_e)|^{-2a}\le\prod_{\text{classes}}(\mathbb E\prod_{e\in\text{class}}|F(c_e)|^{-2aP})^{1/P}$. Fix a class with points $x_1,\dots,x_l$
(pairwise distances $\ge4$). The covariance matrix of $(F(x_i))$ has unit diagonal and, since a 4-separated set has at most $3(\ell+3)$ points at distance in
$[\ell,\ell+1)$ from a given point, off-diagonal row sums $\le\sum_{\ell\ge4}3(\ell+3)e^{-\ell^2/2}<\frac12$; by Gershgorin all its principal submatrices have $\lambda_{\min}\ge\frac12$, so every
subvector $(F(x_i))_{i\in S}$ has density $\le\pi^{-|S|/2}$. Using $|t|^{-b}\le1+|t|^{-b}1_{|t|<1}$, $b=2aP$, and expanding the product,
$$\mathbb E\prod_{i\le l}|F(x_i)|^{-b}\le\sum_{S\subset[l]}\pi^{-|S|/2}\Big(\int_{-1}^1|t|^{-b}dt\Big)^{|S|}=\Big(1+\frac{2\pi^{-1/2}}{1-b}\Big)^l\le4^l\qquad(b\le\tfrac12).$$
So the second factor is $\le4^{n/P}\le4^n$ if $2aP\le\frac12$. With $\theta_h=\log2\cdot\min(m_h^2/(4\sigma_h^2),1/(4P))$ and $C_h=2\sqrt{A_h}$ the claim follows. $\square$

**Corollary E′ [proved].** With $E(I)$ the set of unit edges of the squares $U_i$, $i\in I$: $\sum_{i\in I}\#(Z(F)\cap\partial U_i)\le2\sum_{e\in E(I)}\#(Z(F)\cap e)$ and $|E(I)|\le4|I|$, so
$\mathbb E\exp(\frac{\theta_{\rm E}}2\sum_{i\in I}\#(Z(F)\cap\partial U_i))\le C_{\rm E}^{4|I|}$. This is the boundary half of Lemma U (A §8(i), there a sketch).

## 6. Proposition J: joint stretched-exponential tails of tile counts
**(B3′) Taylor remainder with a larger polydisc.** For $\rho\ge1$, $\Psi^*_\rho(c):=\max_{D(c,\rho L)}|\Psi|$: on $\Lambda(c,L)$, $|F-T_d|\le\Psi^*_\rho(c)\sum_{n\ge d}(n+1)(2\rho)^{-n}\le2(d+2)(2\rho)^{-d}\Psi^*_\rho(c)$ (Cauchy estimates
on the polydisc of radius $\rho L$, and $\sum_{n\ge d}(n+1)q^n=q^d[(d+1)/(1-q)+q/(1-q)^2]\le2(d+2)q^d$ for $q\le\frac12$). For ρ=1 this is (B3).

**Lemma C (discretisation) [proved].** Let $x\in\Lambda(c,L)$ with $\nabla F(x)=0$, $|F(x)|\le\eta$, let $\sup_{\Lambda(c,L+2)}\|D^2F\|_{\rm op}\le K$ and $\delta:=\eta/K\le1$. Then some
$y\in\delta\mathbb Z^2\cap\Lambda(c,L+2)$ has $|F(y)|\le2\eta$ and $|\nabla F(y)|\le\eta$.
*Proof.* Take $y\in\delta\mathbb Z^2$ nearest to $x$: $|y-x|\le\delta/\sqrt2<1$, so the segment $[x,y]\subset\Lambda(c,L+2)$. Taylor: $|\nabla F(y)|\le K|y-x|\le\eta$ and
$|F(y)|\le\eta+\frac K2|y-x|^2\le\eta+\frac{\eta\delta}2\le2\eta$. $\square$

**Proposition J [proved].** For every $L\ge1$ there are $D_0,C_J<\infty$ (depending on $L$) such that, with $c_J=(\log2)/24$: for every finite $\mathcal C\subset\mathbb R^2$ with
$|c-c'|\ge D_0$ for distinct $c,c'\in\mathcal C$ and all integers $k_c\ge1$,
$$\mathbb P\{N(F;\Lambda(c,L))\ge k_c\ \ \forall c\in\mathcal C\}\le\prod_{c\in\mathcal C}C_Je^{-c_J\sqrt{k_c}}.$$
(The counts in the closed squares $\Lambda(c,L)$ are random variables by (B11).)

*Proof.* *Step 0.* It suffices to prove the bound with some constant $C'$ when all $k_c\ge k_0$ ($k_0\ge24$ chosen below): in general drop the constraints with $k_c<k_0$
(the event only grows) and take $C_J=\max(C',e^{c_J\sqrt{k_0}})$.
*Step 1 (deterministic).* Put $d_c=\lceil\sqrt{k_c}/2\rceil+2$; then $2(d_c-2)^2<2(\sqrt{k_c}/2+1)^2\le k_c$ (as $k_c\ge24$). By (B3) and Lemma T(ii) ($Q=\Lambda(c,L)$, $P=T_{d_c}$, $m=d_c-1$; a.s. 0 is a
regular value, (B9)), a.s. on $\{N(F;\Lambda(c,L))\ge k_c\}$ there is a local extremum $x\in\Lambda(c,L)$ with $0<|F(x)|\le2\Psi^*_c(d_c+2)2^{1-d_c}$, where $\Psi^*_c=\Psi^*_1(c)$.
*Step 2 (three events).* Let $t_c=2^{d_c/4}$, $K_c=2^{d_c/8}$, $\eta_c=4(d_c+2)2^{-3d_c/4}$, $\delta_c=\eta_c/K_c$, $Q^+(c)=\Lambda(c,L+2)$, and
$\alpha_c=\{\Psi^*_c>t_c\}$, $\kappa_c=\{\sup_{Q^+(c)}\|D^2F\|_{\rm op}>K_c\}$, $\gamma_c=\{\exists y\in\delta_c\mathbb Z^2\cap Q^+(c):|F(y)|\le2\eta_c,|\partial_1F(y)|\le\eta_c,|\partial_2F(y)|\le\eta_c\}$.
On $\alpha_c^c$ the bound of Step 1 is $\le\eta_c$; with $\delta_c\le1$ (true for $k_0$ large), Lemma C gives: a.s. $\{N(F;\Lambda(c,L))\ge k_c\}\subset\alpha_c\cup\kappa_c\cup\gamma_c$.
*Step 3 (joint bounds; $S\subset\mathcal C$ arbitrary).*
(α) $\Upsilon:=\sum_{c\in S}\beta_c\Psi^*_c$ with $\beta_c=t_c/T$, $T=(\sum_St_c^2)^{1/2}$, is the supremum of the countable centred Gaussian family $\sum_c\beta_cX(z_c,\varphi_c)$ ($z_c$ in a countable
dense subset of $D(c,L)$, $\varphi_c$ rational). For $z\in D(c,L)$: $|\operatorname{Im}z|^2\le2L^2$, $|\operatorname{Re}z-c|\le\sqrt2L$, so by (B2) and Schur every member has variance
$\le\sigma_\alpha^2:=\sup_c\sum_{c'\in\mathcal C}e^{4L^2}e^{-(|c-c'|-2\sqrt2L)_+^2/2}$, bounded in terms of $L$ for $D_0$-separated $\mathcal C$ with $D_0\ge1$ (such a set has at most $(2\ell+1)^2$ points in any
disc of radius ℓ). $\mathbb E\Upsilon=m_\alpha\sum_c\beta_c$, $m_\alpha:=\mathbb E\Psi^*_c$. If $t_c\ge2m_\alpha$ for all $c$, then $\mathbb E\Upsilon\le\sum_ct_c^2/(2T)=T/2$, while $\Upsilon>T$ on $\bigcap_S\alpha_c$; by (B5)
$\mathbb P(\bigcap_S\alpha_c)\le e^{-T^2/(8\sigma_\alpha^2)}=\prod_Sa_c$, $a_c:=e^{-t_c^2/(8\sigma_\alpha^2)}$.
(κ) For a symmetric $2\times2$ matrix, $\|\cdot\|_{\rm op}\le2\max|\text{entries}|$, so $\kappa_c\subset\{\Xi_c>K_c/2\}$, $\Xi_c:=\sup_{x\in Q^+(c),|\alpha|=2}|\partial^\alpha F(x)|$. The same argument with
(B4) ($|\operatorname{Cov}(\partial^\alpha F(x),\partial^{\alpha'}F(y))|\le C_4e^{-|x-y|^2/4}$), $\sigma_\kappa^2:=\sup_c\sum_{c'}C_4e^{-(|c-c'|-\sqrt2(L+2))_+^2/4}$, $m_\kappa:=\mathbb E\Xi_c$ and weights $K_c/T'$ gives, if
$K_c\ge4m_\kappa$ for all $c$: $\mathbb P(\bigcap_S\kappa_c)\le\prod_Sb_c$, $b_c:=e^{-K_c^2/(32\sigma_\kappa^2)}$.
(γ) $\mathbb P(\bigcap_S\gamma_c)\le\sum_{(y_c)}\mathbb P\{|F(y_c)|\le2\eta_c,|\partial_iF(y_c)|\le\eta_c\ \forall c\in S\}$ over choices $y_c\in\delta_c\mathbb Z^2\cap Q^+(c)$. For a fixed choice, the vector
$(F,\partial_1F,\partial_2F)(y_c)_{c\in S}$ has covariance with diagonal blocks $I_3$ (B4) and other entries $\le2e^{-|y_c-y_{c'}|^2/4}$, $|y_c-y_{c'}|\ge|c-c'|-\sqrt2(L+2)$. Choose $D_0\ge2\sqrt2(L+2)+20$;
then the off-diagonal row sums are $\le6\sum_{c'\ne c}e^{-(|c-c'|/2+10)^2/4}<\frac12$, so $\lambda_{\min}\ge\frac12$ (Gershgorin), the density is $\le\pi^{-3|S|/2}$, and the probability is $\le\prod_S16\pi^{-3/2}\eta_c^3$.
The number of choices is $\prod_S\#(\delta_c\mathbb Z^2\cap Q^+(c))\le\prod_S4(L+2)^2K_c^2/\eta_c^2$. Hence $\mathbb P(\bigcap_S\gamma_c)\le\prod_Sg_c$, $g_c:=64\pi^{-3/2}(L+2)^2K_c^2\eta_c=256\pi^{-3/2}(L+2)^2(d_c+2)2^{-d_c/2}$.
*Step 4.* Since $d_c\ge\sqrt{k_c}/2+2$: $g_c\le C(L)(\sqrt{k_c}+10)2^{-\sqrt{k_c}/4}\le C(L)e^{-(\log2/8)\sqrt{k_c}}$, and $a_c=e^{-2^{d_c/2}/(8\sigma_\alpha^2)}$, $b_c=e^{-2^{d_c/4}/(32\sigma_\kappa^2)}$ are
$\le C(L)e^{-(\log2/8)\sqrt{k_c}}$ as well. Choose $k_0$ so that $t_c\ge2m_\alpha$, $K_c\ge4m_\kappa$, $\delta_c\le1$ whenever $k_c\ge k_0$. Assigning to each $c$ one of the three events
that occurs, and using $\mathbb P(A\cap B\cap G)\le(\mathbb P(A)\mathbb P(B)\mathbb P(G))^{1/3}$,
$$\mathbb P\Big\{\bigcap_c(\alpha_c\cup\kappa_c\cup\gamma_c)\Big\}\le\sum_{\mathcal C=A\sqcup B\sqcup G}\prod_Aa_c^{1/3}\prod_Bb_c^{1/3}\prod_Gg_c^{1/3}=\prod_c(a_c^{1/3}+b_c^{1/3}+g_c^{1/3})\le\prod_c3C(L)^{1/3}e^{-(\log2/24)\sqrt{k_c}}.\ \square$$

*Remark 6.1 (why only $\sqrt k$).* Step 1 forces $\deg T_d\approx\sqrt k$ (the tall count is $\le2(d-2)^2$), hence an extremum with value $\le2^{-\sqrt k/2}$ in the box, an event of
probability $\approx2^{-\sqrt k/2}$. Beating $e^{-c\sqrt k}$ needs *many* extrema with tiny values simultaneously (§10). The pairing of a low-degree
approximation with a Bezout/Harnack bound for the approximant (Lemma T + Proposition J) is the mechanism of the Kostlan rarefaction results of
Gayet–Welschinger (Theorem 1), Diatta–Lerario (Theorem 8) and Ancona (Theorems 1.3, 1.5), cited in §2; those results concern counts far above the mean.

## 7. Lemma H: summing truncated heavy tails
**Lemma H [proved].** Let $(S_j)_{j\in J}$ be $\mathbb Z_{\ge0}$-valued, $J$ finite, $J=\bigsqcup_{a=1}^PJ_a$, and suppose that for every $a$, every $B\subset J_a$ and all integers $k_j\ge1$:
$\mathbb P\{S_j\ge k_j\ \forall j\in B\}\le\prod_{j\in B}Ce^{-c\sqrt{k_j}}$. Let $\eta>0$. There is $M_0=M_0(C,c,\eta,P)$ such that for all integers $M\ge M_0$ and $|J|\ge P/\eta$:
$$\mathbb P\Big\{\sum_{j\in J}(S_j-M)_+\ge\eta|J|\Big\}\le P\exp\Big(-\frac c8\sqrt{\eta|J|/P}\Big).$$
*Proof.* If the sum is $\ge\eta|J|$, then $\sum_{J_a}Y_j\ge x:=\eta|J|/P\ (\ge1)$ for some $a$, where $Y_j=(S_j-M)_+$. Fix $a$; $\sum_{J_a}Y_j\ge x$ implies $\sum_{J_a}\min(Y_j,x)\ge x$. Let
$\theta=c/(4\sqrt x)$ and $w_k=e^{\theta\min(k,x)}-e^{\theta\min(k-1,x)}$ ($k\ge1$), so $w_k=0$ for $k>x+1$ and $w_k\le\theta e^{\theta k}\le\theta e^{(c/4)\sqrt{2k}}$ for $k\le x+1\le2x$. For integers $y\ge0$,
$e^{\theta\min(y,x)}=1+\sum_{k\ge1}w_k1\{y\ge k\}$; expanding the product and using the hypothesis (all terms are nonnegative),
$$\mathbb E\prod_{j\in J_a}e^{\theta\min(Y_j,x)}=\sum_{B\subset J_a}\sum_{(k_j)_{j\in B}}\prod_Bw_{k_j}\,\mathbb P\{S_j\ge M+k_j\ \forall j\in B\}\le(1+\beta)^{|J_a|},\quad\beta=\sum_{k\ge1}w_kCe^{-c\sqrt{M+k}}.$$
As $\sqrt{M+k}\ge(\sqrt M+\sqrt k)/\sqrt2$ and $(1/\sqrt2-\sqrt2/4)c\sqrt k\ge0.35\,c\sqrt k$: $\beta\le\theta A_M$, $A_M:=Ce^{-c\sqrt{M/2}}\sum_ke^{-0.35c\sqrt k}\to0$. Take $M_0$ with $A_{M_0}\le\eta/(2P)$.
Chebyshev: $\mathbb P\{\sum_{J_a}\min(Y_j,x)\ge x\}\le e^{-\theta x+\theta A_M|J|}\le e^{-\theta x/2}=e^{-(c/8)\sqrt x}$. Union over $a$. $\square$

**Lemma H′ (exponential version) [proved].** If instead $\mathbb P\{S_j\ge k_j\ \forall j\in B\}\le\prod_BCe^{-ck_j}$, then for $M\ge M_0'(C,c,\eta,P)$:
$\mathbb P\{\sum_J(S_j-M)_+\ge\eta|J|\}\le Pe^{-c\eta|J|/(4P)}$. *Proof.* Same expansion without truncation, θ=c/2: $w_k\le\theta e^{\theta k}$, $\beta\le\theta Ce^{-cM}\sum_ke^{-ck/2}=:\theta A'_M$;
$A'_{M_0'}\le\eta/(2P)$ gives $\mathbb P\{\sum_{J_a}Y_j\ge\eta|J|/P\}\le e^{-\theta\eta|J|/P+\theta A'_M|J|}\le e^{-c\eta|J|/(4P)}$. $\square$

## 8. Theorem B: the upper tail at speed $R$
**Theorem B [proved].** Let $S$ be a bounded open convex set with $0\in S$ and $F$ the Bargmann–Fock field. For every $\varepsilon>0$ there are
$c>0$, $C,R_0<\infty$ such that for $R\ge R_0$
$$\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le C\exp\big(-c\sqrt{\operatorname{vol}S(R)}\big)=C\exp(-c\sqrt{\operatorname{vol}S}\,R).$$
**Corollary B1 [proved].** With Theorem 1 of A (verified; the paper's Theorem 1.1) for the lower tail, for BF and $R\ge R_0$:
$$\mathbb P\{|N_S(R;F)-\nu\operatorname{vol}S(R)|>\varepsilon\operatorname{vol}S(R)\}\le Ce^{-c\sqrt{\operatorname{vol}S(R)}}+2e^{-c\operatorname{vol}S(R)}\le C'e^{-c'R}.$$
This is two-sided concentration **at speed $R$**: stretched-exponential in the area $n=\operatorname{vol}S(R)$, i.e. $e^{-c\sqrt n}$ instead of the rate $e^{-cn}$ that
N095(a) asks for; the lower tail alone has speed $R^2$ (Theorem 1). It improves, for the BF component count on convex $S\ni0$ (boxes included), the two-sided
superpolynomial bound $O(R^{-N})$ of McAuley, arXiv:2601.04002 v2, Corollary 2.5 (boxes; a broad class of fields and functionals). For monochromatic
(eigenfunction) fields, two-sided concentration at speed $R$ is due to Lakshmi Priya, arXiv:2012.10302, Theorem 1.6, and speed $R$ is sharp there
(Theorem 1.8 there). For BF the lower tail is known to have speed $R^2$; whether the upper tail has speed $R^2$ is exactly target (U).

*Proof of Theorem B.* We use the closed-tile version of the proof of A's Theorem 2 (A §7) and write out every step that changes and every
parameter condition. (The paper's proof of Theorem thm:upper uses open tiles and $\bar S(R)$; both versions are correct.)
*Setting.* $\eta=\varepsilon/16$; $s\in2\mathbb N$, $s\ge8$; closed tiles $Q_j=\Lambda(sj,s)$, $Q_j^{+1}=\Lambda(sj,s+2)$, $Q_j^{+2}=\Lambda(sj,s+4)$ ($j\in\mathbb Z^2$), which have
integer corners; $J^+:=\{j:Q_j\cap S(R)\ne\varnothing\}$, as in A. Then
$$\operatorname{vol}S(R)\le|J^+|s^2\le\operatorname{vol}S(R)+\sqrt2sR\operatorname{per}S+2\pi s^2,\tag{8.0}$$
because the tiles $Q_j$, $j\in J^+$, cover $S(R)$ and each lies in $\bar S(R)+\bar B(0,\sqrt2s)$, whose area is given by Steiner's formula (A (F8)). (With $J^+$
defined by $\bar S(R)$, as in the paper, (8.0) holds by the same argument and nothing below changes.) Let
$\mathrm{Good}_j:=\{\mathrm{Crit}_{2\mu}(F;Q_j^{+2})=\varnothing\}\cap\{\sup_{Q_j^{+2}}|G_r|<\mu,\ \sup_{Q_j^{+2}}|\nabla G_r|<\mu\}$, which implies $\mathrm{Crit}_\mu(F_r;Q_j^{+2})=\varnothing$;
$\tilde Y_j:=N(F_r;Q_j^{+1})$; and $\tilde X_j:=\min(\tilde Y_j,M)\,1[\mathrm{Crit}_\mu(F_r;Q_j^{+2})=\varnothing]$, a $[0,M]$-valued function of $F_r|_{Q_j^{+2}}$ (a random variable
by (B11)). On $\mathrm{Good}_j$, A's Lemma 2 ($u=F$, $g=-G_r$, thresholds $2\mu$, $\ell=1$) maps the components of $Z(F)$ contained in $Q_j$ injectively to
components of $Z(F_r)$ contained in $Q_j^{+1}$. On $\{\mathrm{Crit}_\mu(F_r;Q_j^{+2})=\varnothing,\ \sup_{Q_j^{+2}}|G_r|<\mu\}$, A's Lemma 2 ($u=F_r$, $g=G_r$, thresholds μ,
$\ell=1$) maps the components of $Z(F_r)$ contained in $Q_j^{+1}$ injectively to components of $Z(F)$ contained in $Q_j^{+2}$. So
$$N(F;Q_j)\le\tilde Y_j\le N(F;Q_j^{+2})\ \text{ on }\mathrm{Good}_j,\qquad\tilde Y_j\le N(F;Q_j^{+2})\ \text{ on }\{\mathrm{Crit}_\mu(F_r;Q_j^{+2})=\varnothing,\ \sup_{Q_j^{+2}}|G_r|<\mu\}.\tag{8.0′}$$
Closed tiles are harmless here: the image of a component Γ lies in the tube $\{d(\cdot,\Gamma)<1\}$ of Lemma 2 with $\ell=1$, and a point at Euclidean distance
$<1$ from $Q_j$ (resp. $Q_j^{+1}$) lies in $\operatorname{int}Q_j^{+1}$ (resp. $\operatorname{int}Q_j^{+2}$).
*Parameters,* chosen in this order. They replace A's conditions and the paper's (P1)–(P4); the constants $C_U$, $\theta_0$, $\theta_1=\theta_0/8$ of Lemma U no
longer occur.
- (s1) $s\ge8\log C_{\rm E}/(\theta_{\rm E}\eta)$; this replaces the first half of (P1).
- (s2) $\mathbb EN_{S_\square}(s+5;F)\le(\nu+\eta)s^2$ (A (F3); possible as $(s+5)^2/s^2\to1$). This replaces the second half of (P1) and implies it, since
  $N(F;\Lambda^\circ(0,s+4))\le N(F;\Lambda(0,s+4))\le N_{S_\square}(s+5;F)$. Then put $L:=s+4$, take $D_0=D_0(L)$, $C_J=C_J(L)$ and $c_J$ from Proposition J,
  and put $p_1:=\lceil D_0/s\rceil$.
- (M) $M\in\mathbb N$ with $M\ge\max\big(\eta s^2,\,M_0(C_J,c_J,\eta s^2,p_1^2)\big)$, $M_0$ from Lemma H. The condition $M\ge\eta s^2$ gives $\delta:=\eta s^2/(3M)\in(0,1]$,
  which A's Lemma 4 requires in step (c); it is part of the paper's (P2) but is not stated in A §7. The condition $M\ge M_0$ replaces the second half
  of (P2).
- (μ) $\mu\in(0,1]$ with $\mathbb P\{\mathrm{Crit}_{6\mu}(F;Q_0^{+2})\ne\varnothing\}\le\eta s^2/(4M)$ (A (F4)); this is (P3).
- (r) $r\ge1$ so large (A's Lemma 1) that $M\,\mathbb P\{\sup_{Q_0^{+2}}|G_r|\ge\mu\}\le\eta s^2$,
  $\mathbb P\{\sup_{Q_0^{+2}}|G_r|\ge3\mu\}+\mathbb P\{\sup_{Q_0^{+2}}|\nabla G_r|\ge3\mu\}\le\eta s^2/(4M)$, and $m_H:=(\mathbb E\sup_{Q_0^{+2}}H^2)^{1/2}\le\mu\sqrt\delta/(2\sqrt2)$ for
  $H\in\{G_r,\partial_1G_r,\partial_2G_r\}$; this is (P4). Then put $p:=\lceil(4r+4)/s\rceil+2$.
- (R) $R_0$ so large that for $R\ge R_0$: $|J^+|\ge p_1^2/(\eta s^2)$ (needed in Lemma H; true for large $R$ by (8.0)), and
  $(\nu+7\eta)(\operatorname{vol}S(R)+\sqrt2sR\operatorname{per}S+2\pi s^2)\le(\nu+\varepsilon)\operatorname{vol}S(R)$ (possible as $7\eta<\varepsilon$).

*Change 1 (grid term without Lemma U).* Let $E_{\rm grid}$ be the set of unit edges of $\mathbb Z^2$ contained in $\bigcup_{j\in J^+}\partial Q_j$ (corners of tiles are integer as $s$ is even);
$|E_{\rm grid}|\le4s|J^+|$. Then
$$N_S(R;F)\le\sum_{j\in J^+}N(F;Q_j)+\sum_{e\in E_{\rm grid}}\#(Z(F)\cap e).\tag{8.1}$$
Indeed, a component Γ of $Z(F)$ contained in $S(R)$ either lies in $\operatorname{int}Q_j$ for one $j$ (the interiors are disjoint open sets and Γ is connected; then
$j\in J^+$), or meets some $\partial Q_j$ at a point of $S(R)$, so $j\in J^+$ and Γ contains a point of $Z(F)$ on an edge of $E_{\rm grid}$; distinct components are disjoint.
By Proposition E with $h=1$ and Chebyshev: $\mathbb P\{\sum_{E_{\rm grid}}\#(Z\cap e)>\eta s^2|J^+|\}\le e^{-\theta_{\rm E}\eta s^2|J^+|}C_{\rm E}^{4s|J^+|}\le e^{-\theta_{\rm E}\eta s^2|J^+|/2}$ by (s1).
*Change 2 (the truncation variable).* Put $S_j:=N(F;Q_j^{+2})$. Then (A's (7.2) with this $S_j$)
$$N(F;Q_j)\le\tilde X_j+(S_j-M)_++M\,1[\mathrm{Good}_j^c].\tag{8.2}$$
Proof: on $\mathrm{Good}_j$, (8.0′) gives $N(F;Q_j)\le\tilde Y_j\le N(F;Q_j^{+2})=S_j$, and $\tilde X_j=\min(\tilde Y_j,M)$; if $\tilde Y_j\le M$ then $N(F;Q_j)\le\tilde X_j$,
and if $\tilde Y_j>M$ then $N(F;Q_j)\le S_j\le M+(S_j-M)_+=\tilde X_j+(S_j-M)_+$. Off $\mathrm{Good}_j$, $N(F;Q_j)\le N(F;Q_j^{+2})\le M+(S_j-M)_+$. (A's (7.2) used $S_j=\sum_{U_i\subset Q_j^{+2}}T_i\ge N(F;Q_j^{+2})$.)
*(a) Truncated counts (A §7(a); no change).* By (8.0′) and stationarity, $\mathbb E\tilde X_j\le\mathbb EN(F;\Lambda(0,s+4))+M\,\mathbb P\{\sup_{Q_0^{+2}}|G_r|\ge\mu\}\le(\nu+2\eta)s^2$ by (s2)
and (r). For $j\ne k$ in the same residue class mod $p$, $d(Q_j^{+2},Q_k^{+2})\ge(p-1)s-4>4r$, so the $\tilde X_j$ with $j$ in one class are independent
($F_r=(q\chi_r)*W$ with $\operatorname{supp}\chi_r\subset B_{2r}$), and A's Lemma 3 (upper bound, $P=p^2$, $t=\eta s^2$) gives
$\mathbb P\{\sum_{J^+}\tilde X_j\ge|J^+|(\nu+3\eta)s^2\}\le e^{-2\eta^2s^4|J^+|/(p^2M^2)}$.
*Change 3 ((b) truncation tails).* Split $J^+$ into the $p_1^2$ classes $J^+_a=\{j\equiv a\bmod p_1\}$. The centres $sj$ of one class are $\ge p_1s\ge D_0$ apart, so
Proposition J with $L=s+4$ applied to any $B\subset J^+_a$ gives $\mathbb P\{S_j\ge k_j\ \forall j\in B\}\le\prod_BC_Je^{-c_J\sqrt{k_j}}$. Lemma H (with $P=p_1^2$, $\eta s^2$ in place
of η; admissible by (M) and (R)) gives
$$\mathbb P\Big\{\sum_{j\in J^+}(S_j-M)_+\ge\eta s^2|J^+|\Big\}\le p_1^2\exp\Big(-\frac{c_J}{8p_1}\sqrt{\eta s^2|J^+|}\Big)\le p_1^2\exp\Big(-\frac{c_J\sqrt\eta}{8p_1}\sqrt{\operatorname{vol}S(R)}\Big).$$
*(c) Bad tiles (A §7(c); no change).* If $x\in\mathrm{Crit}_{2\mu}(F;Q_j^{+2})$ and $|G_r(x)|,|\nabla G_r(x)|<\mu$, then $x\in\mathrm{Crit}_{3\mu}(F_r;Q_j^{+2})$. Hence
$\#\{j\in J^+:\mathrm{Good}_j^c\}\le\sum_{J^+}b_j+D^+$, where $b_j=1[\mathrm{Crit}_{3\mu}(F_r;Q_j^{+2})\ne\varnothing]$ and
$D^+=\#\{j\in J^+:\sup_{Q_j^{+2}}|G_r|\ge\mu\}+\sum_{i=1,2}\#\{j\in J^+:\sup_{Q_j^{+2}}|\partial_iG_r|\ge\mu/\sqrt2\}$. In the same way
$\mathbb Eb_j\le\mathbb P\{\mathrm{Crit}_{6\mu}(F;Q_0^{+2})\ne\varnothing\}+\mathbb P\{\sup_{Q_0^{+2}}|G_r|\ge3\mu\}+\mathbb P\{\sup_{Q_0^{+2}}|\nabla G_r|\ge3\mu\}\le\eta s^2/(2M)$ by (μ) and (r). The $b_j$
are functions of $F_r|_{Q_j^{+2}}$, so A's Lemma 3 (upper bound, values in $[0,1]$, $t=\eta s^2/(2M)$) gives $\mathbb P\{\sum_{J^+}b_j\ge|J^+|\eta s^2/M\}\le e^{-\eta^2s^4|J^+|/(2p^2M^2)}$.
A's Lemma 4 (in the form of the paper's Lemma fewbad, which allows squares of side in $[s,s+4]$), applied to $H=G_r,\partial_1G_r,\partial_2G_r$ on the squares
$Q_j^{+2}$, $j\in J^+$, with thresholds $\mu,\mu/\sqrt2,\mu/\sqrt2$ and fraction δ (admissible: $\delta\in(0,1]$ by (M), and $m_H\le\mu\sqrt\delta/(2\sqrt2)$ by (r)), gives
$\mathbb P\{D^+\ge3\delta|J^+|\}\le3e^{-\mu^2\delta|J^+|/(16\sigma^2)}$, with $\sigma^2$ the largest of the three variance constants of Lemma 4 (finite by the decay of
$\partial_iq$); note $3\delta=\eta s^2/M$.
*Conclusion.* Outside the seven exceptional events (the grid term; the sum of the $\tilde X_j$; the truncation tails; the sum of the $b_j$; three counts for $D^+$),
(8.1) and (8.2) give
$$N_S(R;F)\le\eta s^2|J^+|+(\nu+3\eta)s^2|J^+|+\eta s^2|J^+|+M\Big(\frac{\eta s^2}M+\frac{\eta s^2}M\Big)|J^+|=(\nu+7\eta)|J^+|s^2\le(\nu+\varepsilon)\operatorname{vol}S(R)$$
by (8.0) and (R). Six exceptional probabilities are $\le e^{-c_0|J^+|}\le e^{-c_0\operatorname{vol}S(R)/s^2}$, where $c_0>0$ is the smallest of the exponents above divided by $|J^+|$,
and the truncation one is $\le p_1^2e^{-c'\sqrt{\operatorname{vol}S(R)}}$ with $c'=c_J\sqrt\eta/(8p_1)$. The sum is $\le Ce^{-c\sqrt{\operatorname{vol}S(R)}}$. $\square$

*Remark 8.1.* The speed $R$ comes only from Change 3: the tile counts are known to have joint tails $e^{-c\sqrt k}$ (Proposition J), and a sum of $n$ such
variables exceeds its truncated mean by $\asymp n$ already when one of them is $\asymp n$, at cost $e^{-c\sqrt n}$, $n\asymp R^2$. Joint tails $e^{-ck^a}$ would give speed $R^{2a}$,
and $a=1$ gives speed $R^2$ (Lemma H′; §10).

## 9. Theorem B′: large components, speed $R^2$, at the level of all components
For a set $A$ let $N^{\ge\delta}(F;A)$ ($N^{<\delta}(F;A)$) be the number of components of $Z(F)$ contained in $A$ of diameter $\ge\delta$ ($<\delta$), and
$N_S^{\ge\delta}(R;F)$, $N_S^{<\delta}(R;F)$ the same for $A=S(R)$. Their measurability is not checked; $\mathbb P$ of events defined by them is the outer
probability (B11).

**Theorem B′ [proved].** For BF, every bounded open convex $S\ni0$, $\varepsilon>0$ and $\delta\in(0,1]$ there are $c>0$, $R_0$ with
$$\mathbb P\{N_S^{\ge\delta}(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le7e^{-c\operatorname{vol}S(R)}\qquad(R\ge R_0),$$
where ν is the Nazarov–Sodin constant of **all** components (A (F3)). The event is contained in the union of seven measurable events, whose probabilities are
bounded in the proof.
*What Theorem B′ does and does not say.* The level $(\nu+\varepsilon)\operatorname{vol}S(R)$ comes from $\tilde X_j$, which counts all components of $F_r$. Since
$N^{\ge\delta}\le N$, the mean density $\nu_\delta$ of the large components (if it exists) is at most ν, and presumably smaller. So Theorem B′ is not a
concentration statement for $N^{\ge\delta}$ about its own mean: it says nothing about deviations between $\nu_\delta\operatorname{vol}S(R)$ and $\nu\operatorname{vol}S(R)$. No lower
bound $e^{-CR^2}$ for this event is proved, so no optimality is claimed. Its use is Corollary B′1.
**Corollary B′1 [proved].** For BF and every $\varepsilon>0$, $\delta\in(0,1]$:
$\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le7e^{-c\operatorname{vol}S(R)}+\mathbb P\{N_S^{<\delta}(R;F)>\frac\varepsilon2\operatorname{vol}S(R)\}$ (Theorem B′ with ε/2). So the speed-$R^2$ upper tail holds as soon as,
for every $\varepsilon>0$, some $\delta>0$ satisfies $\mathbb P\{N_S^{<\delta}(R;F)>\varepsilon\operatorname{vol}S(R)\}\le Ce^{-cR^2}$: **only small components can obstruct the speed $R^2$.**

*Proof of Theorem B′.* As the proof of Theorem B (same setting, (8.0), (8.0′), steps (a) and (c), and the grid term of Change 1), with $h=\delta/2$ and three
changes. Since δ now denotes the diameter threshold, the fraction $\eta s^2/(3M)$ of §8 (M), (r), (c) is written $\bar\delta$ here. *Parameters:* (s1), (s2), (μ)
and (r) (with $\bar\delta$) as in §8, and the second condition of (R); in (M) the condition $M\ge M_0$ is replaced by $e^{-\theta'M}C_h^{n_h}\le\theta'\eta s^2/2$
(with $\theta'$, $n_h$ from (iii) below), while $M\in\mathbb N$, $M\ge\eta s^2$ is kept (step (c) needs $\bar\delta\le1$). Proposition J and Lemma H are not used, so
$p_1$ and the first condition of (R) are not needed.
(i) (8.1) holds with $N_S^{\ge\delta}(R;F)$ on the left and $N^{\ge\delta}(F;Q_j)$ in the sum (same proof).
(ii) *A grid count dominating large components.* Let $S^{(\delta)}_j:=\sum_{e\in\mathcal E_h,\ e\cap Q_j^{+2}\ne\varnothing}\#(Z(F)\cap e)$. A connected set of diameter $\ge2h$ meets the union of the lines
$h\mathbb Z\times\mathbb R$, $\mathbb R\times h\mathbb Z$ (a connected subset of the complement lies in one open cell, of diameter $h\sqrt2<2h$), i.e. meets an edge of $\mathcal E_h$; for a component contained in $Q_j^{+2}$
that edge meets $Q_j^{+2}$. Distinct components are disjoint, so $N^{\ge\delta}(F;Q_j^{+2})\le S^{(\delta)}_j$. Then
$$N^{\ge\delta}(F;Q_j)\le\tilde X_j+(S^{(\delta)}_j-M)_++M\,1[\mathrm{Good}_j^c].\tag{9.1}$$
Indeed, on $\mathrm{Good}_j$: $N^{\ge\delta}(F;Q_j)\le\min(N(F;Q_j),N^{\ge\delta}(F;Q_j^{+2}))\le\min(\tilde Y_j,S^{(\delta)}_j)\le\min(\tilde Y_j,M)+(S^{(\delta)}_j-M)_+$ (if $\tilde Y_j\le M$ use the first entry,
otherwise the second); off $\mathrm{Good}_j$: $N^{\ge\delta}(F;Q_j)\le S^{(\delta)}_j\le M+(S^{(\delta)}_j-M)_+$.
(iii) *Truncation tails at speed $R^2$.* An edge of $\mathcal E_h$ (length $\le\frac12$) meeting $Q_j^{+2}$ has its midpoint in $\Lambda(sj,s+5)$, which happens for at most 4 indices $j$ ($s\ge8$).
Hence for $B\subset J^+$, $\sum_{j\in B}S^{(\delta)}_j\le4\sum_{e\in E_B}\#(Z\cap e)$, $E_B$ = edges of $\mathcal E_h$ meeting $\bigcup_BQ_j^{+2}$, $|E_B|\le n_h|B|$ with
$n_h:=\max_{j\in\mathbb Z^2}\#\{e\in\mathcal E_h:e\cap\Lambda(sj,s+4)\ne\varnothing\}\le2(\lceil(s+4)/h\rceil+2)^2$ (the maximum over $j$ is needed because $s/h$ need not be an integer).
Let $\theta'=\theta_h/4$. Using $e^{\theta'(x-M)_+}\le1+e^{\theta'(x-M)}$ ($x\ge0$), expanding the product and Proposition E:
$$\mathbb Ee^{\theta'\sum_{J^+}(S^{(\delta)}_j-M)_+}\le\sum_{B\subset J^+}e^{-\theta'M|B|}\,\mathbb Ee^{\theta_h\sum_{E_B}\#(Z\cap e)}\le\big(1+e^{-\theta'M}C_h^{n_h}\big)^{|J^+|}.$$
By the choice of $M$, $e^{-\theta'M}C_h^{n_h}\le\theta'\eta s^2/2$, so Chebyshev and $\log(1+y)\le y$ give $\mathbb P\{\sum_{J^+}(S^{(\delta)}_j-M)_+>\eta s^2|J^+|\}\le e^{-\theta'\eta s^2|J^+|/2}$.
*Conclusion.* The grid term, (a) and (c) are exactly as in §8 (with fraction $\bar\delta$ in (c)). Outside the seven exceptional events (the grid term; the sum
of the $\tilde X_j$; the truncation tails of (iii); the sum of the $b_j$; three counts for $D^+$), (8.1) with (i) and (9.1) give, as in §8,
$N_S^{\ge\delta}(R;F)\le(\nu+7\eta)|J^+|s^2\le(\nu+\varepsilon)\operatorname{vol}S(R)$. All seven exceptional probabilities are now $\le e^{-c_0|J^+|}\le e^{-c_0\operatorname{vol}S(R)/s^2}$. $\square$

*Remark 9.1 (what "small" means).* **Lemma S [proved].** Let $Q$, $O$, $u$ satisfy the hypotheses of Lemma T ($Q\subset\mathbb R^2$ compact and convex, $O\supset Q$
open, $u\in C^2(O)$, $\nabla u\ne0$ on $Z(u)$). If Γ is a component of $Z(u)$ contained in $Q$, $\operatorname{diam}\Gamma<\delta$ and $\sup_Q\|D^2u\|_{\rm op}\le K$, then the
extremum $x_\Gamma$ of Lemma T (Step 5) satisfies $0<|u(x_\Gamma)|\le K\delta^2/2$. (*Proof.* $x_\Gamma\in D_\Gamma\subset\operatorname{conv}\Gamma$, so $|y-x_\Gamma|<\delta$ for $y\in\Gamma$ and
$[x_\Gamma,y]\subset\operatorname{conv}\Gamma\subset Q$; Taylor at $x_\Gamma$, where $\nabla u=0$: $0=u(y)=u(x_\Gamma)+\frac12(y-x_\Gamma)^{\mathsf T}D^2u(\xi)(y-x_\Gamma)$.) Hence, the $x_\Gamma$ being
distinct (Lemma T, Step 5), $N^{<\delta}(u;Q)\le E_{K\delta^2/2}(u;Q)$: small components are counted by extrema with small values, the same objects as in Lemma T. *Converse of Corollary B′1 [sketch, not checked]:* if the speed-$R^2$ upper tail holds, then for every ε some δ has
$\mathbb P\{N_S^{<\delta}(R;F)>\varepsilon\operatorname{vol}S(R)\}\le Ce^{-cR^2}$; this would follow from the speed-$R^2$ lower tail for $N^{\ge\delta}$ with a constant $\nu_\delta\to\nu$ ($\delta\to0$), via Theorem 1's
proof with a tube lemma that changes diameters by at most $2\ell$ ($A_\Gamma\subset W_\Gamma$ in A's Lemma 2) and an NS-type law of large numbers for $N^{\ge\delta}$ (not verified here).

## 10. Reductions and the missing statements
Terminology: **target (U)** = the speed-$R^2$ upper tail $\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le C(\varepsilon)e^{-c(\varepsilon)R^2}$; **Lemma U** = A's joint exponential moments of $T_i$
(which imply target (U) by A's Theorem 2). Candidate missing statements. The proved implications are (U♭) ⇒ (MEP$_{\rm joint}$) ⇒ (OBT) ⇒ target (U)
(Proposition 10.3, Theorem 10.2) and (MEP$_{\rm joint}$) ⇒ (MEP$_1$) (take one box), so the first three are listed from strongest to weakest; (MEP$_1$) is
listed last as the single-box core of (MEP$_{\rm joint}$). No implication between (OBT) and (MEP$_1$) is proved, and (MEP$_1$) alone is not known to suffice.
- **(U♭)** joint exponential moments of critical-point counts: $\mathbb E\exp(\theta_\flat\sum_{i\in I}C(F;U_i))\le C_\flat^{|I|}$ for all finite $I\subset\mathbb Z^2$.
- **(MEP$_{\rm joint}(c_*)$)** joint exponential tails for extrema with tiny values: for every $L\ge1$ there are $D_{\rm M},C_{\rm M},c_{\rm M}$ with
  $\mathbb P\{E_{\eta_c}(F;\Lambda(c,L))\ge k_c\ \forall c\in\mathcal C\}\le\prod_cC_{\rm M}e^{-c_{\rm M}k_c}$ for every $D_{\rm M}$-separated finite $\mathcal C$, integers $k_c\ge1$ and
  $0<\eta_c\le e^{-c_*\sqrt{k_c}}$.
- **(OBT)** joint exponential one-box tails: for every $L\ge1$ there are $D_{\rm O},C_{\rm O},c_{\rm O}$ with $\mathbb P\{N(F;\Lambda(c,L))\ge k_c\ \forall c\in\mathcal C\}\le\prod_cC_{\rm O}e^{-c_{\rm O}k_c}$ for every
  $D_{\rm O}$-separated finite $\mathcal C$ and integers $k_c\ge1$. (This is "the one-box tail of route (R2)" in the form the decoupling needs.)
- **(MEP$_1(c_*)$)** the single-box core of (MEP$_{\rm joint}(c_*)$): $\mathbb P\{E_\eta(F;[0,1]^2)\ge k\}\le Ce^{-ck}$ for $k\ge1$, $0<\eta\le e^{-c_*\sqrt k}$.

**Proposition 10.1 [proved].** (U♭) ⇒ Lemma U ⇒ target (U).
*Proof.* By Lemma T(i) ($U_i$ convex), $N(F;U_i)\le C(F;U_i)$. By Corollary E′, with $E(I)$ the unit edges of the $U_i$, $\sum_iT_i\le\sum_iC(F;U_i)+2\sum_{E(I)}\#(Z\cap e)$, so by
Cauchy–Schwarz $\mathbb Ee^{\theta_0\sum_IT_i}\le(\mathbb Ee^{2\theta_0\sum C(F;U_i)})^{1/2}(\mathbb Ee^{4\theta_0\sum_{E(I)}\#(Z\cap e)})^{1/2}\le C_\flat^{|I|/2}C_{\rm E}^{2|I|}$ for $2\theta_0\le\theta_\flat$, $4\theta_0\le\theta_{\rm E}$ (Proposition E).
Then A's Theorem 2. $\square$

**Theorem 10.2 [proved].** (MEP$_{\rm joint}(c_*)$) for some $c_*>0$ ⇒ (OBT) ⇒ target (U).
*Proof.* (OBT) ⇒ target (U): in the proof of Theorem B replace Proposition J and Lemma H by (OBT) and Lemma H′ (classes mod $p_1=\lceil D_{\rm O}/s\rceil$, with
$D_{\rm O}$ the separation constant of (OBT) for $L=s+4$), and in (M) replace $M\ge M_0$ by $M\ge M_0'(C_{\rm O},c_{\rm O},\eta s^2,p_1^2)$ of Lemma H′, keeping $M\in\mathbb N$,
$M\ge\eta s^2$ (the first condition of (R) is not needed). The truncation probability becomes $\le p_1^2e^{-c_{\rm O}\eta s^2|J^+|/(4p_1^2)}$, so all seven exceptional
probabilities are $\le e^{-c\operatorname{vol}S(R)}$.
(MEP$_{\rm joint}$) ⇒ (OBT): as in Proposition J, Step 0 reduces to $k_c\ge k_0$. Let $d_c=\lfloor\sqrt{k_c}/2\rfloor+2$, so $2(d_c-2)^2\le k_c/2$ and $d_c\ge\sqrt{k_c}/2+1$; fix $\rho\ge1$ with
$\log(2\rho)\ge4\sqrt2c_*$. By (B3′) and Lemma T(ii), a.s. $N(F;\Lambda(c,L))\ge k_c$ implies $E_{2\tau_c}(F;\Lambda(c,L))\ge k_c/2$, $\tau_c\le2(d_c+2)(2\rho)^{-d_c}\Psi^*_\rho(c)$. Let $t_c=(2\rho)^{d_c/2}$, $\alpha_c=\{\Psi^*_\rho(c)>t_c\}$.
On $\alpha_c^c$, $2\tau_c\le\eta_c:=4(d_c+2)(2\rho)^{-d_c/2}\le4(d_c+2)e^{-2c_*\sqrt{k_c/2}}\le e^{-c_*\sqrt{\lceil k_c/2\rceil}}$ for $k_c\ge k_0(c_*)$. Step 3(α) of Proposition J with polydiscs of radius $\rho L$ gives
$\mathbb P(\bigcap_S\alpha_c)\le\prod_Se^{-t_c^2/(8\sigma_{\alpha,\rho}^2)}$ with $t_c^2\ge2^{\sqrt{k_c}/2+1}$, so $\le\prod_SCe^{-k_c}$. Hence, by the min trick with two event types,
$\mathbb P\{N(F;\Lambda(c,L))\ge k_c\ \forall c\}\le\prod_c\big((Ce^{-k_c})^{1/2}+(C_{\rm M}e^{-c_{\rm M}k_c/2})^{1/2}\big)\le\prod_cC_{\rm O}e^{-c_{\rm O}k_c}$ for $\max(D_{\rm M},1)$-separated $\mathcal C$. $\square$

**Proposition 10.3 [proved].** (U♭) ⇒ (MEP$_{\rm joint}(c_*)$) for every $c_*$. *Proof.* $E_\eta(F;\Lambda(c,L))\le\sum_{i\in I_c}C(F;U_i)$, $I_c=\{i:U_i\cap\Lambda(c,L)\ne\varnothing\}\subset c+[-\frac L2-1,\frac L2]^2$;
for $2(L+2)$-separated $\mathcal C$ the sets $I_c$ are disjoint (they could meet only if $|c-c'|_\infty\le L+1$) and have $\le(L+2)^2$ elements, so Chebyshev with (U♭) gives
$\prod_ce^{-\theta_\flat k_c}C_\flat^{(L+2)^2}$. $\square$

**Which statement is missing.** The proved chain is (U♭) ⇒ (MEP$_{\rm joint}$) ⇒ (OBT) ⇒ target (U), together with (U♭) ⇒ Lemma U ⇒ target (U).
- **The weakest sufficient missing statement isolated by this run is (OBT)**: joint exponential tails of the component counts in separated boxes. Its
  single-box form is the analogue for BF of what A's Proposition 6 (the paper's Proposition 1.3) shows to be *necessary* for target (U) for finite-range
  fields; whether it is necessary for BF is not known.
- **(MEP$_{\rm joint}(c_*)$)**, for any $c_*>0$, is a stronger sufficient statement (Theorem 10.2). It reduces (OBT) to an exponential bound for the number of
  local extrema with *super-small* values $|F|\le e^{-c_*\sqrt k}$ in a box, jointly over separated boxes. We single it out as the most concrete target:
  it involves only the values of $F$ at its critical points, not the topology of $Z(F)$. Its single-box core (MEP$_1$) is the new estimate it needs; the joint
  form is a decoupling issue (obstacle (O3) below). (MEP) is not known to be necessary: it also counts extrema that do not come from small components.
- No relation between (OBT) and (MEP$_1$) is proved.

### 10.1 Evidence for (MEP)
- (E1) [proved] *One short extremum costs ≈ η.* $\mathbb P\{E_\eta(F;\Lambda(0,L))\ge1\}\le C(L)\,\eta\log(e/\eta)$ for $\eta\in(0,1]$: in Proposition J's argument for one box,
  $\mathbb P\{E_\eta\ge1\}\le\mathbb P(\kappa)+\mathbb P(\gamma)\le e^{-(K/2-m_\kappa)_+^2/6}+64\pi^{-3/2}(L+2)^2K^2\eta$ (Borell–TIS with $\max_{|\alpha|=2}\operatorname{Var}\partial^\alpha F=3$, and Lemma C with
  $\delta=\eta/K\le1$); take $K^2=C\log(e/\eta)$. (Kac–Rice gives $\mathbb EE_\eta\le CL^2\eta$.) If $k$ short
  extrema behaved even remotely independently, $\mathbb P\{E_\eta\ge k\}$ would be $\le(C\eta)^k/k!$-like, i.e. $e^{-c_*k^{3/2}}$ for $\eta=e^{-c_*\sqrt k}$: (MEP) asks only for $e^{-ck}$.
- (E2) [heuristic] *Taylor-coefficient count.* On a unit box $F$ is a random entire function whose degree-$n$ Taylor coefficients have size $\asymp(n!)^{-1/2}$. A configuration with
  $k$ extrema (or components) in a box needs a polynomial of degree $\gtrsim\sqrt k$ (Bezout/Harnack) to be "visible", i.e. the $\asymp k$ coefficients of degree $\le\sqrt k$ must be
  atypically small relative to the top ones; the Gaussian cost is $\exp(-\sum_{j\le\sqrt k}j\cdot\frac j2\log j)=\exp(-ck^{3/2}\log k)$. This is the heuristic small-ball exponent
  (A §8(ii): BF small-ball exponent $\asymp\log^3(1/\eta)$).
- (E3) [heuristic] *The degenerate configurations of §3 are also expensive.* The configurations that kill (LB2) (a nearly degenerate valley plus a tiny oscillation along
  it) force the restriction of $F$ to a curve to have $\asymp k$ zeros in a bounded interval; for a fixed line this has probability $\le\exp(-ck^2\log k)$ by Lakshmi Priya's
  one-dimensional overcrowding theorem for Gaussian spectral measure (arXiv:2012.10857, Thm 1.1, Table 2); a union over a net of curves is not controlled.
- (E4) [literature] Super-exponential single-box overcrowding is known for 1D zero counts and for nodal length (Lakshmi Priya); all moments of the number of critical
  points are finite (Gass–Stecconi, Ancona–Letendre); critical-point holes have speed $R^{2+o(1)}$ (Hegde). All consistent with (MEP), none implies it.
- (E5) [numerical] §11: over the observable range ($P\gtrsim10^{-6}$) the single-box counts of components and of critical points are sub-Poissonian with tails below the
  Poisson tail of the same mean; extrema with values $|F|\le\eta$ ($\eta\in[0.002,0.2]$) occur in a box of side 2 nearly independently (boxes with two of them exceed the
  Poisson prediction by a factor of at most about 1.5, the excess growing slowly as η decreases), with mean matching Kac–Rice to 1–2%. This is what (MEP) predicts; it
  cannot probe the tail at $k\gg$ mean.

### 10.2 Evidence against / obstacles
- (O1) [proved, §3] No deterministic shortcut: growth of the complexification does not bound $N$ or the number of extrema; probability must be spent on the
  near-degenerate configurations, which are exactly the short components of Lemma T.
- (O2) [observation + heuristic] *Factorial-moment route.* (U♭) for one box is equivalent to $\mathbb E[C(F;Q)]_k\le A^kk!$ (as $\mathbb E(1+t)^{C}=\sum_kt^k\mathbb E[C]_k/k!$ and $\mathbb E[C]_k\le k!\theta^{-k}\mathbb Ee^{\theta C}$).
  Kac–Rice writes $\mathbb E[C]_k=\int_{Q^k}\rho_k$; the available proofs of finiteness (Gass–Stecconi via divided differences/Kergin interpolation, Ancona–Letendre via multijets)
  do not track the dependence on $k$, and the obvious bounds lose: the Gram matrix of $k$ point evaluations of $F$ in a box has smallest eigenvalue decaying like
  $e^{-ck^{1/2}\log k}$ per added point (heuristically $\det\approx e^{-ck^{3/2}\log k}$), so density bounds alone overshoot $e^{-c_*k^{3/2}}$ (the $\eta^k$ gain) by a super-exponential factor.
  Any proof must exploit the geometry of the coalescing configurations, not only Gaussian densities.
- (O3) [observation] *Decoupling at tiny scales.* The joint form cannot be obtained from the single-box form by finite-range truncation with a fixed range: replacing $F$ by
  $F_r$ perturbs values by $\approx e^{-r^2}$, which destroys the information "$|F|\le e^{-c_*\sqrt k}$" unless $r\gtrsim k^{1/4}$; then the dependence range grows with $k$, while Lemma H′
  uses fixed residue classes. A multiscale grouping of tiles by the size of $k_c$ might work [not attempted].
- (O4) [observation] The method is specific to analytic fields: Lemma T at degree $\sqrt k$ with error $2^{-\sqrt k}$ uses Cauchy estimates on complex polydiscs. For $C^\infty$
  finite-range fields neither Proposition J nor Theorem B′ is available by this proof, and by A's Proposition 6 an exponential single-box tail is necessary there.
- (O5) [numerical] *Short critical points pair up.* Counting all critical points with $|F|\le\eta$ (not only extrema), the conditional probability that a box of side 2 with
  one such point has a second one is $0.007$–$0.17$ for $\eta=0.002$–$0.2$, i.e. 2–8 times the Poisson value (the ratio grows as η decreases), and 81–93% of these boxes
  contain an extremum *and* a saddle:
  near-degenerate extremum–saddle pairs have nearly equal values. The excess decays only like $\eta^{a}$, $a\approx0.5$–$0.8$, not like η. So analogues of (MEP) that count
  all critical points ($X_\eta$ instead of $E_\eta$) must pay for pairs, while for extrema only the effect is essentially absent in the data; this is why (MEP) is
  stated for extrema.

## 11. Numerics [numerical — evidence only]
Code and full outputs in `code_B/` (small text files; no arrays saved).
**(a) `lb2_counterexample.py`** (checks Proposition 3.1; output `lb2_counterexample_output.txt`). For $K=5,10,20,40,80$: the bound for $\sup_{U_2^{\mathbb C}}|u_K|$ is $6.74<8$,
$\sup_U|u_K|=\frac14$, ratio $\le27$; $N(u_K;U)=1,2,3,6,13$ (2D sign domains in the rescaled variable $X=e^K(x-\frac12)$ and, independently, $y$-runs), against
$K/(2\pi)-\frac12=0.30,1.09,2.68,5.87,12.23$; the polynomial $p_K$ ($\deg=2\lceil20K\rceil-1$, evaluated in 120-digit arithmetic) gives the same counts.
**(b) `bf_tails.py`** (output `bf_tails_output.txt`): 960 independent periodic BF samples on the torus of side 100, grid step 0.05 (total area $9.6\cdot10^6$; 77 s).
The box sides used for component counts are those of `BOX_SIDES = (4, 8, 16)` in the code, as in the output; the docstring's "{2,4,8}" is a typo (the file was
not changed in version 2).
Calibration: $\operatorname{Var}F=0.999$; density of critical points $0.3674$ (exact $2/(\sqrt3\pi)=0.3676$), of extrema $0.1837$ (exact $0.1838$); mean number of zeros
on a unit edge $0.3183$ (Rice: $1/\pi$); mean of $E_\eta$ per box of side 2 within 1–2% of Kac–Rice for all η. Component density (edge-corrected) $\hat\nu\approx0.0172$
(the hostile audit found 0.015–0.017 on boxes of side 32–96).

| statistic (box) | mean | var/mean | empirical $P(X\ge k)$ vs Poisson(mean), upper range |
|---|---|---|---|
| $N(F;Q)$, side 16 (34 560 boxes) | 3.02 | 0.92 | $k=10$: $5.2\cdot10^{-4}$ vs $1.2\cdot10^{-3}$; $k=12$: $2.9\cdot10^{-5}$ vs $7.7\cdot10^{-5}$ (max 13) |
| $N(F;Q)$, side 8 | 0.56 | 0.94 | $k=5$: $1.1\cdot10^{-4}$ vs $2.8\cdot10^{-4}$; $k=6$: $7\cdot10^{-6}$ vs $2.6\cdot10^{-5}$ |
| $C(F;U)$, unit box ($9.6\cdot10^6$) | 0.367 | 0.82 | $k=4$: $9.7\cdot10^{-5}$ vs $5.7\cdot10^{-4}$; $k=6$: $3\cdot10^{-7}$ vs $2.5\cdot10^{-6}$ |
| $C(F;Q)$, side 2 ($2.4\cdot10^6$) | 1.47 | 0.66 | $k=7$: $6.3\cdot10^{-5}$ vs $8.2\cdot10^{-4}$; $k=8$: $6\cdot10^{-6}$ vs $1.5\cdot10^{-4}$ (max 10) |
| zeros on a unit edge ($1.9\cdot10^7$) | 0.318 | 0.76 | $k=3$: $5\cdot10^{-5}$ vs $4.2\cdot10^{-3}$ (max 3) |

Short extrema in boxes of side 2 ($2.4\cdot10^6$ boxes): number of boxes with $E_\eta\ge2$ vs the Poisson prediction: η=0.01: 8 vs 5.2; 0.02: 30 vs 20.5; 0.05: 160 vs 130;
0.1: 596 vs 527; 0.2: 2124 vs 2118 (with $E_\eta\ge1$ in 4986, 9901, 24950, 50044, 100117 boxes). All critical points ($X_\eta\ge2$): η=0.002: 30 vs 4.1; 0.01: 613 vs 102;
0.05: 8001 vs 2479; 0.2: 63337 vs 36330, mostly extremum–saddle pairs (see (O5)).
Small components (diameter proxy = bounding-box diagonal): the density of components of diameter $<\delta$ is $0.8\%,3.4\%,12\%,35\%$ of $\hat\nu$ for $\delta=0.25,0.5,1,2$,
scaling like $\delta^2$ for small δ, as predicted by Lemma S and Kac–Rice (an oval of diameter δ around an extremum needs $|F(x_\Gamma)|\lesssim\lambda_{\min}\delta^2/8$).
So in Corollary B′1 the remaining term concerns a few percent of all components when $\delta\approx0.5$.
*Caveats.* Grid step 0.05 misses components of diameter $\lesssim0.1$ and critical points closer than one cell (0.1% of critical points have inconsistent index/Hessian
sign); critical values have error $\approx10^{-4}$. The simulations reach $P\approx10^{-6}$ only; they cannot distinguish $e^{-ck}$ from $e^{-c\sqrt k}$ at large $k$.

## 12. Summary of claims
| claim | tag | where |
|---|---|---|
| (LB2) of A §8(ii) is false (for analytic functions and for polynomials); A's "Harnack + Bernstein–Walsh" remark is wrong | proved | §3 (Prop. 3.1) |
| Lemma T: $N(u;Q)\le\#$extrema; $N(u;Q)\le2(m-1)^2+E_{2\tau}(u;Q)$ if $|u-P|\le\tau$, $\deg P\le m$ | proved | §4 |
| Proposition E: joint exponential moments of zeros on lattice segments (any mesh $h\le1$); Corollary E′ (boundary half of Lemma U) | proved | §5 |
| Lemma C (grid discretisation of near-critical points) | proved | §6 |
| Proposition J: joint tails $\prod_cC_Je^{-c_J\sqrt{k_c}}$ for counts in separated boxes | proved | §6 |
| Lemma H, Lemma H′ (summing truncated joint tails) | proved | §7 |
| **Theorem B: $\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le Ce^{-c\sqrt{\operatorname{vol}S(R)}}=Ce^{-c'R}$ for BF** | **proved** | §8 |
| Corollary B1: two-sided concentration at speed $R$ for BF, i.e. $\mathbb P\{|N_S(R;F)-\nu\operatorname{vol}S(R)|>\varepsilon\operatorname{vol}S(R)\}\le C'e^{-c'R}$ (with A's Theorem 1) | proved | §8 |
| **Theorem B′: $\mathbb P\{N_S^{\ge\delta}(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le7e^{-c\operatorname{vol}S(R)}$ (speed $R^2$; ν = constant of all components; outer probability)** | **proved** | §9 |
| Corollary B′1: only components of diameter $<\delta$ can obstruct target (U) | proved | §9 |
| Lemma S: small components surround extrema with values $\le K\delta^2/2$ (hypotheses of Lemma T) | proved | §9 |
| Converse of Corollary B′1 | sketch | §9 |
| Proposition 10.1: (U♭) ⇒ Lemma U ⇒ target (U) | proved | §10 |
| Theorem 10.2: (MEP$_{\rm joint}(c_*)$) ⇒ (OBT) ⇒ target (U) | proved | §10 |
| Proposition 10.3: (U♭) ⇒ (MEP$_{\rm joint}(c_*)$) for every $c_*$ | proved | §10 |
| Target (U) = speed-$R^2$ upper tail for BF; Lemma U | open (reduced to (OBT), and further to (MEP$_{\rm joint}$)) | §10 |
| **Weakest sufficient missing statement: (OBT)** | **open** | §10 |
| **Stronger sufficient statement: (MEP$_{\rm joint}(c_*)$), with single-box core (MEP$_1(c_*)$); no relation between (OBT) and (MEP$_1$) is proved** | **open** | §10 |
| (E1) one short extremum: $\mathbb P\{E_\eta\ge1\}\le C\eta\log(e/\eta)$ | proved | §10.1 |
| (E2), (E3) Taylor-coefficient and valley heuristics | heuristic | §10.1 |
| (O2) factorial-moment obstacle; (O3) decoupling at tiny scales | observation / heuristic | §10.2 |
| Numerics: calibration; sub-Poisson single-box tails; at most mild clustering (≤1.5× Poisson) of short extrema; extremum–saddle pairing of short critical points; small-component fractions | numerical | §11 |
