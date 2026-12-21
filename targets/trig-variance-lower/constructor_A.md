Curated by Paata Ivanisvili

# trig-variance-lower — Constructor A (N094, lower bound for trigonometric ensembles), version 2

**STATUS: PROVED** — Theorem A and Corollary B are VERIFIED (`targets/trig-variance-lower/AUDIT.md`, coordinator verdict of
Dec. 21, 2026, 07:16 PT) and recorded as item (4) of the N094 sheet.

## Version 2 changes

Version 2 applies the required fixes F1–F4 of the hostile audit (`audit_hostile_A.md` §5) and its optional remarks R1–R8 and R10
(§6). Version 1 was md5 5527513a37d28c13886757c22370725f, 916 lines. No theorem statement changed, and no proof changed in substance:
F1 corrects a justification, and F2 corrects a sentence that no proof uses.
- **F1** (§3.6, chart bookkeeping): the geodesic ball of radius $\frac12$ about $q$ lies in $E_q(B(0,1))$ because of the *lower* bound
  $|dE_q(v)\eta|\ge\frac12|\eta|$ (lifting of curves), not because of $|dE_q|\le2$, which gives the opposite inclusion.
- **F2** (§6.2 and the summary): the claim that non-degenerate minima of a Laplace eigenfunction lie at levels bounded away from $0$
  is replaced by the trace bound $F(v)=-\operatorname{tr}\nabla^2F(v)\le-m\lambda_{\min}(\nabla^2F(v))$: minima with $\nabla^2F\ge cI$ lie at level
  $\le-mc$.
- **F3** (§§6.2, 7.1, 7.3): the spherical-harmonics case of [NS20] is its §14, not §13. Its two mechanisms are described
  (Bogomolny–Schmit loops at near-zero saddles, §13.5; blinking circles at near-zero extrema, §13.6), and Theorem C uses the second.
  [NS20, §14.3.1] is credited for the observation that blinking circles cannot occur for spherical harmonics (Faber–Krahn).
- **F4** (§7.3, §8(e)): [BMM22] also covers the random plane wave. For oscillating long-range correlations the recorded lower bounds
  are planar, Euclidean, and exclude the nodal level.
- **§8**: the sheet text was recorded by the coordinator as audit §7 prescribes, with the status marker deleted (F5); §8 now says
  so and gives the recorded wording of the blocks that changed.
- **Optional remarks**: R1 (§1.3, continuity in $z$), R2 (§3.3, measurability), R3 (§3.4, entry bound), R4 (§4.4, error term
  $O_N(L^{-N})$), R5 (§4.4, source of the Lebesgue-constant lower bounds), R6 (§6.4, the audit's numerics), R7 (§7.2, all five authors
  of arXiv:2512.17076), R8 (§6.2, scope of the failure), R10 (§7, "arXiv v2 numbering" for [Roz] Proposition 4.5). R9 asks for no
  change.
- **Also**: the audit status is added below the ledger (§0) and in §9; [BMM22] (with its arXiv number) and [Lif] are added to §10; one
  progress-log line in §11.

**Summary.** For the random trigonometric polynomials $f_L$ of N094 on $\mathbb T^m$, $m\ge2$, with the cube cutoff (the ensemble of
[NS16]) or the ball cutoff, we prove $\operatorname{Var}N(f_L)\ge c_mL^m$ for all $L\ge L_0(m)$, with constants that are not effective
(Theorem A). Together with item (3) of the sheet this gives $L^m\lesssim\operatorname{Var}N(f_L)\lesssim L^m(\log L)^m$ for the cube and
$L^m\lesssim\operatorname{Var}N(f_L)\lesssim L^{(3m-1)/2}$ for the ball. On $\mathbb T^m$ the number $V$ of nodal domains satisfies
$N\le V\le N+1$ almost surely (sharper than the "differ by at most $m-1$" of the planner), so the same lower bound holds for nodal
domains (Corollary B). Both results come from a stand-alone *one-bump theorem* (Theorem C) for finite-dimensional Gaussian ensembles on
closed manifolds. Its hypotheses are uniform non-degeneracy of the 1-jet and of the 2-jet given the 1-jet, uniform two-point
non-degeneracy at every fixed positive distance, and a family of $\asymp\operatorname{vol}$ separated, localized elements of the
reproducing-kernel space with bounded Gram matrix and summable tails; its conclusion is $\operatorname{Var}N\gtrsim\operatorname{vol}$. No
decay of correlations is assumed (only the bumps must be localized, not the kernel), which is why the slowly decaying trigonometric
kernels are covered. The proof follows the blind route of `kostlan-variance-lower` (Hoeffding projection; one bump at a non-degenerate
local minimum of the background whose value lies in a window of width $\delta$; every other event costs $O(\delta^2)$). The jump
accounting is done with the verified path-genericity lemmas of `kostlan-variance-lower/constructor_A.md` and a new index-0 lemma, instead
of semialgebraic genericity. The route fails for arithmetic random waves, first at the 2-jet hypothesis (the Laplace equation forces
$\operatorname{tr}\nabla^2F=-F$, so local minima with $\nabla^2F\ge cI$ lie at levels $\le-mc$, and none has its value in a window of
width $\delta<mc$ around $0$) and again at the bump hypothesis (the dimension $r_m(n)$ is $o(L^m)$). Literature: Theorem A is NEW AS FAR
AS WE CAN TELL, in every dimension $m\ge2$ and for both cutoffs.

---

## 0. Claim ledger

Abbreviations for the verified sources (all inside this repository):
**[TV]** = `targets/trig-variance/constructor_A.md` (VERIFIED: `targets/trig-variance/AUDIT.md`);
**[KVL]** = `targets/kostlan-variance-lower/constructor_A.md` (VERIFIED: `targets/kostlan-variance-lower/AUDIT.md`; Theorem 3 with fix F2);
**[BR]** = `targets/kostlan-variance-lower/blind_reconstruction_A.md`, §4 (the route; the audit accepted its step L1 by an independent
route, but its §4 proof had no separate hostile audit, so every step of it is re-derived below in the general setting).

| # | Claim | Tag |
|---|---|---|
| A | **Theorem A.** Cube and ball cutoffs, $m\ge2$: $\operatorname{Var}N(f_L)\ge c_mL^m$ for $L\ge L_0(m)$ (non-effective constants). | [proved] §4.5, from Theorem C and Lemmas 4.1–4.3 |
| A′ | Two-sided: $L^m\lesssim\operatorname{Var}N\lesssim L^m(\log L)^m$ (cube), $L^m\lesssim\operatorname{Var}N\lesssim L^{(3m-1)/2}$ (ball). | [proved] Theorem A + sheet item (3) ([TV], VERIFIED) |
| B | **Corollary B.** A.s. $N(f_L)\le V(f_L)\le N(f_L)+1$ on $\mathbb T^m$; hence $\operatorname{Var}V(f_L)\ge c'_mL^m$ for $L\ge L_0'$. | [proved] §5 |
| B′ | The planner's claim "$|V-N|\le m-1$" is true but not sharp; the sharp statement is $V-N\in\{0,1\}$ (both values occur). | [proved] §5.1 |
| C | **Theorem C** (one-bump theorem) for finite-dimensional Gaussian ensembles on closed manifolds, hypotheses (H0)–(H5). | [proved] §§2–3 |
| 1.1 | Kac–Rice toolkit: (a) the Rice formula; (b) upper bound with upper semicontinuous path marks; (c) lower bound with lower semicontinuous marks. | (a) [proved] by citation of [AW09, Thm 6.2] in the form accepted in [KVL §7]; (b), (c) [proved] §1.3 |
| 3.1 | Gershgorin decomposition $X=X_1+\delta\sum_j\zeta_jy_j$, $\operatorname{Cov}X_1\ge\frac12I$. | [proved] §3.1 (= [KVL] Lemma 3.2 with $a=\delta$) |
| 3.2 | The background inherits (H1)–(H4), with constants $\frac12\lambda_1$, $\frac12\lambda_3$, $2^{-2m-2}c(r)$. | [proved] §3.1 |
| 3.3 | Conditional Hoeffding bound $\operatorname{Var}N\ge\frac12\sum_i\mathbb E[(\mathbb E[D_i\mid\mathcal H_i])^2]$. | [proved] §3.1 (= [KVL] Lemma 4.1 conditionally; [BR] (4.1)) |
| 3.4 | Path genericity: finitely many non-degenerate path zeros, $\lvert D_i\rvert\le M_{tot}$. | [proved] §3.2, via [KVL] Lemmas 5.2 (non-symmetric clause), 5.3, 6.1, 6.2 |
| 3.5 | Index-0 lemma: crossing a non-degenerate local minimum at level $0$ creates or removes exactly one component. | [proved] §3.2 |
| D | Lemma D: $P(T^0)\ge c_T\delta$ (non-degenerate local minimum in a $\delta$-window), uniformly in $L$ and the site. | [proved] §3.4 |
| 3.6 | Deterministic local analysis: exactly one crossing near the minimum, of index $0$, with the predicted sign. | [proved] §3.5 |
| 3.7 | The clean case: $D_i=\sigma$ on $T\cap L_i^c\cap\{M_{out}=0\}$. | [proved] §3.5 |
| 3.8 | (E1) $\mathbb E[M_{out}\mathbf 1_{T}]\le C_1\delta^2$; (E2) $\mathbb E[M_{tot}\mathbf 1_{L_i}]\le C_2\delta P(L_i)^{1/2}$. | [proved] §3.6 |
| 4.1 | 2-jet non-degeneracy on $\mathbb T^m$: $\operatorname{Var}(\langle A,\nabla^2F\rangle\mid F,\nabla F)=\operatorname{Var}_{\mu_L}(\lambda^TA\lambda)\ge\gamma_\sharp\lvert A\rvert^2$, $L\ge2$. | [proved] §4.2 |
| 4.2 | Two-point non-degeneracy on $\mathbb T^m$ at every fixed rescaled distance $r>0$, uniformly in $L\ge2$. | [proved] §4.3, from [TV] Lemmas 7.4, 8.1, 8.2, 8.5 and the proof of 8.6 |
| 4.3 | Bump lemma on $\mathbb T^m$: band-limited Schwartz bumps, exact Poisson summation, Gram decay, Schur test. | [proved] §4.4 |
| 5.1 | For every smooth $h$ on $\mathbb T^m$ with regular value $0$: $N(h)\le V(h)\le N(h)+1$ (dual graph and cup products). | [proved] §5 |
| 6.1 | $m=1$ (sanity check): the same route gives $\operatorname{Var}(\#\text{zeros})\gtrsim L$, consistent with Granville–Wigman, where the asymptotics are KNOWN. | [conditional on the one-dimensional versions of Lemmas 3.4, 3.5 and of §4, sketched but not written out] §6.1 |
| 6.2 | Arithmetic random waves: $T^0=\emptyset$ (failure of (H3)); (H5) fails as well (rank and $L^1$ obstructions). | [proved] §6.2 |
| num | Bump and Gram constants, and the 2-jet constant $\gamma_L$. | [numerical] §6.4, `code_A/` |

Apart from the $m=1$ sanity check (row 6.1), no claim is conditional. The weakest points are listed in §9.

*Audit status (version 1).* Hostile audit A (`audit_hostile_A.md`): Theorem A, A′, Corollary B and B′ VALID; Theorem C and Lemma 3.8
VALID WITH FIXES (F1, applied in §3.6); all other lemmas of the ledger VALID; §6.1 correctly tagged as conditional; §6.2 VALID WITH
FIXES (F2, F3, applied); §7 VALID WITH FIXES (F3, F4, applied); §8 ACCEPTED WITH FIXES and recorded. Blind reconstruction A: Theorem A
and Corollary B VALID by an independent large-bump route (`AUDIT.md`). Coordinator verdict: Theorem A and Corollary B VERIFIED.

---

## 1. Setting, conventions, and a Kac–Rice toolkit

### 1.1 The trigonometric ensembles

$f_L(x)=D^{-1/2}\big(\xi_0+\sum_{k\in\Lambda_L^+}\sqrt2(\xi_k\cos k\cdot x+\eta_k\sin k\cdot x)\big)$ on $\mathbb T^m=\mathbb R^m/2\pi\mathbb Z^m$, $m\ge2$,
with i.i.d. $N(0,1)$ coefficients; $\Lambda_L=\{k\in\mathbb Z^m:|k|_\infty\le L\}$ (cube) or $\{k:|k|\le L\}$ (ball), $D=\#\Lambda_L$,
$\Lambda_L^+$ a set of representatives of $(\Lambda_L\setminus0)/\pm$. Let $\mathcal K:=[-1,1]^m$ (cube) or $\bar B(0,1)$ (ball), $|\mathcal K|$ its
Lebesgue measure; $D/L^m\to|\mathcal K|$ ([TV] Lemma 8.2(a)).

*Rescaling* (as in [TV] §5). $\mathbf M_L:=\mathbb R^m/2\pi L\mathbb Z^m$ with the flat metric, $F(u):=f_L(u/L)$. Then $N(F)=N(f_L)$,
$\operatorname{vol}\mathbf M_L=(2\pi L)^m$, and
$$\mathbb E[F(u)F(u')]=k_L(u-u'),\qquad k_L(w)=\int e^{i\lambda\cdot w}\,d\mu_L(\lambda),\qquad \mu_L:=\frac1D\sum_{k\in\Lambda_L}\delta_{k/L},$$
a symmetric probability measure supported in $\mathcal K$. By the spectral calculus of [TV] §5,
$\mathbb E[\partial^\beta F(u)\partial^\gamma F(u')]=\int(i\lambda)^\beta\overline{(i\lambda)^\gamma}e^{i\lambda\cdot(u-u')}d\mu_L$. We write $Q_L:=[-\pi L,\pi L]^m$ and
always represent $w\in\mathbf M_L$ in $Q_L$, so $|w|$ is the torus distance.

*Reproducing-kernel space.* The space $H_L$ of $F$ is the space of real trigonometric polynomials $h(u)=\sum_{k\in\Lambda_L}\hat h_ke^{ik\cdot u/L}$
($\hat h_{-k}=\overline{\hat h_k}$), with
$$\|h\|_{H}^2=D\sum_{k\in\Lambda_L}|\hat h_k|^2 .\tag{1.1}$$
(Proof: write $F=\sum_aX_ae_a$ with $e_a\in\{D^{-1/2},D^{-1/2}\sqrt2\cos(k\cdot u/L),D^{-1/2}\sqrt2\sin(k\cdot u/L)\}$, so that
$\|\sum_aa_ae_a\|_H=|a|$; for $h=\hat h_0+\sum_{k\in\Lambda^+}2\operatorname{Re}(\hat h_ke^{ik\cdot u/L})$ the coordinates are
$D^{1/2}\hat h_0$, $\sqrt{2D}\operatorname{Re}\hat h_k$, $-\sqrt{2D}\operatorname{Im}\hat h_k$, whose squares sum to $D\sum_{\Lambda_L}|\hat h_k|^2$.) In particular
$|h(u)|=|\langle h,k_L(\cdot-u)\rangle_H|\le\|h\|_H$, since $k_L(0)=1$.

### 1.2 Facts imported from verified files

- [TV] **F1**: $\operatorname{Cov}(F(u),\nabla F(u))=\operatorname{diag}(1,\kappa_LI_m)$, $0<\kappa_*\le\kappa_L\le1$, $\kappa_*:=\inf_{L\ge1}\kappa_L$.
- [TV] **F2**: $\operatorname{Var}\partial_{ij}F\le1$; more generally $|\partial^\alpha_u\partial^\beta_{u'}k_L(u-u')|\le\int|\lambda^{\alpha+\beta}|d\mu_L\le1$ for all
  multi-indices, since $\operatorname{supp}\mu_L\subset[-1,1]^m$.
- [TV] **F4**: for $\xi\notin\Delta$, $N\le M_L<\infty$ (Milnor). Hence $N(f_L)\in L^\infty$ for each $L$.
- [TV] **Lemma 7.4 at $t=1$** and (8.0): $\det\operatorname{Cov}\big(U(u),U(u+w)\big)=\kappa_L^{2m}\det\tilde S_L(w)$, $U:=(F,\partial_1F,\dots,\partial_mF)$,
  where $\tilde S_L(w)$ is the normalized conditional covariance with eigenvalues $0\le\tilde\sigma_1\le\dots\le\tilde\sigma_{m+1}\le1$.
- [TV] **Lemma 8.1**: $\tilde\sigma_1(w)>0$ for $L\ge2$, $w\ne0$. **Lemma 8.2**: (a) $\mu_L\to\mu_\infty$ (normalized Lebesgue measure on
  $\mathcal K$) against continuous functions, and $\tilde S_L\to\tilde S_\infty$ uniformly on compacts; (b) $\tilde S_\infty(w)>0$ for $w\ne0$.
  **Lemma 8.5**: $\tilde\sigma_1(w)\ge\frac34$ for $|w|\ge R_0$, all $L\ge1$. **Lemma 8.6** and its proof (compactness on annuli).
- [KVL] **Lemma 3.2** (decomposition) and **Lemma 4.1** (first-order Hoeffding bound).
- [KVL] **Lemma 5.2**, non-symmetric clause: on any closed $M$, if $C_0(\varphi_0)=\{x:\varphi_0(x)=0,\nabla\varphi_0(x)=0\}=\{p_1,\dots,p_q\}$ with
  $\operatorname{Hess}\varphi_0(p_i)$ non-degenerate and $k(p_i)\ne0$, then for $0<|\kappa|<\kappa_0$ the value $0$ is regular for
  $\varphi_\kappa=\varphi_0+\kappa k$, $N(\varphi_\kappa)$ is constant on $(0,\kappa_0)$ and on $(-\kappa_0,0)$, and $|N(\varphi_\kappa)-N(\varphi_{-\kappa})|\le q$.
- [KVL] **Lemma 5.3** (constancy along families without singular zeros, Ehresmann).
- [KVL] **Lemma 6.1** (no zeros in excess codimension) and **Lemma 6.2** (no degenerate zeros), for fields with $C^1$, resp. $C^2$, paths
  whose one-point densities are bounded.
- [KVL] §7: the Kac–Rice formula in the form of [AW09, Thm 6.2] (Lemma 1.1(a) below), the Gaussian facts (R) (regression bound) and (D)
  (density bound), and the proof of Lemma 7.2 (intrinsic form of the crossing integrand).

### 1.3 A Kac–Rice toolkit

Conditional expectations given $W(t)=z$ are always meant in the Gaussian regression sense.

**Lemma 1.1 (Kac–Rice toolkit).** Let $U\subset\mathbb R^d$ be open and $W:U\to\mathbb R^d$ a Gaussian field (not necessarily centred) with $C^2$
paths, such that $\operatorname{Cov}W(t)$ is non-degenerate for every $t\in U$ and almost surely $W$ has no zero $t\in U$ with
$\det DW(t)=0$. Let $\mathcal Y$ be a random element of a separable Banach space $\mathfrak B$ such that $(W,\mathcal Y)$ is jointly Gaussian.
For a measurable $g:U\times\mathbb R^{d\times d}\times\mathfrak B\to[0,\infty)$ put
$$\mathcal I(t;g):=\mathbb E\big[|\det DW(t)|\,g(t,DW(t),\mathcal Y)\ \big|\ W(t)=0\big]\,p_{W(t)}(0),\qquad \Sigma_A(g):=\sum_{t\in A,\ W(t)=0}g(t,DW(t),\mathcal Y).$$
(a) For every Borel $A\subset U$: $\mathbb E\,\Sigma_A(1)=\int_A\mathcal I(t;1)\,dt$.
(b) For every compact $A\subset U$ and every bounded upper semicontinuous $g\ge0$: $\mathbb E\,\Sigma_A(g)\le\int_A\mathcal I(t;g)\,dt$.
(c) For every compact $A\subset U$ with $\int_A\mathcal I(t;1)dt<\infty$ and every lower semicontinuous $g$ with $0\le g\le1$:
$\mathbb E\,\Sigma_A(g)\ge\int_A\mathcal I(t;g)\,dt$.

*Proof.* (a) is [AW09, Thm 6.2], used in exactly this form in [KVL] §7 (accepted by the hostile audit of `kostlan-variance-lower`).

(b) *Regression.* $(DW(t),\mathcal Y)=(R_t,\mathcal Y_t)+(\beta_tW(t),b_tW(t))$ with $(R_t,\mathcal Y_t)$ jointly Gaussian and independent of $W(t)$, and
$\beta_t,b_t$ linear maps depending continuously on $t$. Hence $\mathbb E[h(W(t))\Psi(DW(t),\mathcal Y)]=\int h(z)\,\mathcal J_z(t;\Psi)\,dz$ with
$\mathcal J_z(t;\Psi):=\mathbb E[\Psi(R_t+\beta_tz,\mathcal Y_t+b_tz)]\,p_{W(t)}(z)$, and $\mathcal I(t;g)=\mathcal J_0(t;|\det|\,g(t,\cdot))$. If $g$ is bounded and
continuous, then for fixed $t$ the map $z\mapsto\mathcal J_z(t;|\det|g(t,\cdot))$ is continuous, by dominated convergence with the majorant
$\|g\|_\infty(\|R_t\|+\|\beta_t\|)^d$ for $|z|\le1$ (as $|\det A|\le\|A\|^d$); and $\mathcal J_z(t;|\det|)$ is bounded on $\bar O\times\bar B(0,1)$ for every
open $O$ with $\bar O\subset U$ compact (the densities $p_{W(t)}$ and the Gaussian moments are bounded there).
*Step 1: $g$ continuous, $A$ replaced by an open $O$ with $\bar O\subset U$ compact.* Almost surely the zeros of $W$ in $\bar O$ are
non-degenerate, hence isolated, hence finitely many. By the inverse function theorem, for small $\varepsilon$ every zero $t_j\in O$ has a
neighbourhood $V_j\subset O$ (pairwise disjoint) mapped by $W$ diffeomorphically onto $B(0,\varepsilon)$, so by change of variables and the
continuity of $g$,
$$\Sigma_O(g)\le\liminf_{\varepsilon\to0}\frac1{\omega_d\varepsilon^d}\int_O\mathbf 1\{|W(t)|<\varepsilon\}\,|\det DW(t)|\,g(t,DW(t),\mathcal Y)\,dt$$
(the integrand is $\ge0$ off $\bigcup V_j$). Fatou's lemma, Fubini and the regression formula give
$\mathbb E\Sigma_O(g)\le\liminf_\varepsilon\int_O\frac1{\omega_d\varepsilon^d}\int_{|z|<\varepsilon}\mathcal J_z(t;|\det|g)\,dz\,dt=\int_O\mathcal I(t;g)\,dt$ (for each $t$ the inner
average tends to $\mathcal J_0(t;|\det|g)=\mathcal I(t;g)$, and the $t$-integral converges by dominated convergence, with the bound just stated).
*Step 2: $A$ compact.* Take open $O_k\downarrow A$ with $\bar O_1\subset U$ compact; $\mathcal I(\cdot;g)$ is bounded on $\bar O_1$, so
$\int_{O_k}\mathcal I\to\int_A\mathcal I$, and $\Sigma_A(g)\le\Sigma_{O_k}(g)$.
*Step 3: $g$ upper semicontinuous.* A bounded upper semicontinuous $g\ge0$ on a metric space is the pointwise limit of a decreasing sequence of
bounded continuous $g_k\ge0$ (Baire). Then $\mathbb E\Sigma_A(g)\le\mathbb E\Sigma_A(g_k)\le\int_A\mathcal I(t;g_k)dt\downarrow\int_A\mathcal I(t;g)dt$ by monotone
convergence (dominated by $\sup g_1\cdot\mathcal I(t;1)$).

(c) $1-g$ is upper semicontinuous with values in $[0,1]$, so by (a) and (b),
$\mathbb E\Sigma_A(g)=\mathbb E\Sigma_A(1)-\mathbb E\Sigma_A(1-g)\ge\int_A\mathcal I(t;1)dt-\int_A\mathcal I(t;1-g)dt=\int_A\mathcal I(t;g)dt$. $\square$ [proved]

*Extra-variable device.* A count of zeros $v$ of a field $V(v)\in\mathbb R^d$ ($v\in\mathbb R^d$) subject to a window $|F(v)|\le\delta\Phi(v)$ is the
count of zeros of $\tilde W(v,s):=(F(v)-s,V(v))$ on the compact set $\{|s|\le\delta\Phi(v)\}$; at a zero,
$|\det D\tilde W|=|\det DV|$ (expand along the $s$-column, whose only non-zero entry is $-1$), and $p_{\tilde W(v,s)}(0)$ is the density of
$(F(v),V(v))$ at $(s,0)$. This turns window marks into domains of integration, so that Lemma 1.1(a) applies to them.

---

## 2. The one-bump theorem

### 2.1 Setting

For each $L$ in an unbounded set $\mathcal L\subset[1,\infty)$ let $(M_L,g_L)$ be a closed Riemannian $m$-manifold, $m\ge2$, with distance
$d_L$ and volume $dV$, and let
$$f_L=\langle X,Y\rangle=\sum_{a=1}^DX_aY_a,\qquad X\sim N(0,I_D),\quad Y=(Y_1,\dots,Y_D)\in C^\infty(M_L,\mathbb R^D)$$
with $Y_1,\dots,Y_D$ linearly independent ($D=D_L$). The reproducing-kernel space is $H=\{\langle a,Y\rangle:a\in\mathbb R^D\}$ with
$\|\langle a,Y\rangle\|_H=|a|$. $N(h)$ is the number of components of $Z(h)=h^{-1}(0)$ when $0$ is a regular value of $h$.

*Charts.* For every $p\in M_L$ a smooth embedding $E_p:B(0,4)\to M_L$, $E_p(0)=p$, with $\frac12|\eta|\le|dE_p(v)\eta|_{g_L}\le2|\eta|$. For a
function $h$ on $M_L$ write $h^p:=h\circ E_p$, $J^h_p(v):=(h^p(v),\nabla h^p(v))\in\mathbb R^{m+1}$ (Euclidean derivatives in the chart), and
$$\|h\|_{[x]}:=\sup\big\{|\partial^\alpha h^q(v)|:\ q\in M_L,\ |v|\le1,\ E_q(v)=x,\ |\alpha|\le2\big\}.$$
We write $F_p:=f_L^p$ and $J_p:=J^{f_L}_p$.

### 2.2 Hypotheses

All constants below are independent of $L\in\mathcal L$, $p,q\in M_L$ and of the points.

- **(H0)** (charts, moments) The charts above exist, and $\mathbb E N(f_L)^2<\infty$ for each $L$.
- **(H1)** (1-jet) $\operatorname{Cov}J_p(v)\ge\lambda_1I_{m+1}$ for $|v|\le2$.
- **(H2)** (smoothness) $|\partial_v^\alpha\partial_w^\beta\,\mathbb E[F_p(v)F_p(w)]|\le\Lambda_1$ for $|\alpha|,|\beta|\le m+4$ and $v,w\in\bar B(0,3)$.
- **(H3)** (2-jet) $\operatorname{Var}\big(\langle A,\nabla^2F_p(v)\rangle\ \big|\ J_p(v)\big)\ge\lambda_3|A|^2$ for all $A\in\operatorname{Sym}_m$ (Frobenius norm) and
  $|v|\le2$.
- **(H4)** (two-point) For every $r\in(0,1]$ there are $c(r)>0$ and $L(r)$ such that $\det\operatorname{Cov}(J_p(v),J_q(w))\ge c(r)$ whenever $L\ge L(r)$,
  $|v|,|w|\le2$ and $d_L(E_p(v),E_q(w))\ge r$.
- **(H5)** (bumps) There are $\rho_0\ge1$, $C_\Phi,C_G,C_s<\infty$, a function $\varepsilon(\rho)\to0$ ($\rho\to\infty$) and $c_J(\rho)>0$ such that for every
  $\rho\ge\rho_0$ and $L\ge L_5(\rho)$ there are points $p_1,\dots,p_J\in M_L$ with $d_L(p_i,p_j)\ge\rho$ ($i\ne j$), $J\ge c_J(\rho)\operatorname{vol}(M_L)$,
  and $\varphi_1,\dots,\varphi_J\in H$ with, writing $\Phi_j:=\varphi_j^{p_j}$:
  - (i) $\Phi_j\ge\frac12$ on $\bar B(0,2)$ and $\|\Phi_j\|_{C^3(\bar B(0,3))}\le C_\Phi$;
  - (ii) the Gram matrix $G=(\langle\varphi_i,\varphi_j\rangle_H)$ has $\|G\|_{op}\le C_G$;
  - (iii) $\sum_j\|\varphi_j\|_{[x]}\le C_s$ for every $x\in M_L$, and $\int_{M_L}|\varphi_j|\,dV\le C_s$ for every $j$;
  - (iv) $\sum_{j\ne i}\|\varphi_j^{p_i}\|_{C^3(\bar B(0,3))}\le\varepsilon(\rho)$ for every $i$.

**Theorem C (one-bump theorem).** Under (H0)–(H5) there are $c_*>0$, $\rho_*\ge\rho_0$ and $L_*$, depending only on $m$ and on the constants
and functions in (H0)–(H5), such that for all $L\in\mathcal L$ with $L\ge L_*$,
$$\operatorname{Var}N(f_L)\ \ge\ c_*\,J\ \ge\ c_*\,c_J(\rho_*)\operatorname{vol}(M_L),$$
where $J$ is the number of sites provided by (H5) with $\rho=\rho_*$.

**Remarks.** (1) Nothing is assumed about stationarity, symmetry or decay of the covariance kernel: (H4) only asks for non-degeneracy at
each *fixed* positive distance. The localization needed for the far field is carried by the bumps ((H5)(iii),(iv)), not by the kernel.
(2) (H2) with derivatives up to order $m+4$ is used only through Sobolev embedding (Lemma D, step (D2)) and moment bounds; (H1)–(H3) are
used only for $|v|\le2$. (3) If $M_L$ carries a free isometric involution $\iota$ with $f_L\circ\iota=\pm f_L$ (Kostlan's ensemble on $\mathbb S^m$),
the same proof runs on the quotient, with jumps $\pm2$ and sites separated in the quotient metric; this is [BR] §4. We do not need it here.
(4) For $m=1$ the proof goes through with $N$ the number of zeros and jumps $\pm2$ (§6.1).

---

## 3. Proof of Theorem C

Fix $\rho\ge\rho_0$ and $L\ge L_5(\rho)$, and take the sites $p_j$ and bumps $\varphi_j=\langle y_j,Y\rangle$ ($y_j\in\mathbb R^D$) of (H5); then
$G=(y_i\cdot y_j)$. Write $\mathbf Y:=[y_1\cdots y_J]$, so $\|\mathbf Y\mathbf Y^T\|=\|G\|\le C_G$. The choice of $\rho=\rho_*$ and of
$\delta$ is made in §3.8; until then $\delta\in(0,\delta_0]$ with $\delta_0$ as in §3.8.

### 3.1 Decomposition, background, Hoeffding projection

**Lemma 3.1 (decomposition).** Let $0<\delta\le(2C_G)^{-1/2}$, $\Gamma_1:=I-\delta^2\mathbf Y\mathbf Y^T$, $X_1\sim N(0,\Gamma_1)$, and $\zeta_1,\dots,\zeta_J$ i.i.d.
$N(0,1)$ independent of $X_1$. Then $X:=X_1+\delta\sum_j\zeta_jy_j\sim N(0,I_D)$ and $\frac12I\le\Gamma_1\le I$. Consequently, for every linear
$T:\mathbb R^D\to\mathbb R^n$,
$$\tfrac12TT^T\le\operatorname{Cov}(TX_1)\le TT^T.\tag{P}$$
*Proof.* [KVL] Lemma 3.2 with $a=\delta$: covariances of independent summands add, $\Gamma_1+\delta^2\mathbf Y\mathbf Y^T=I$, and
$\|\delta^2\mathbf Y\mathbf Y^T\|\le\frac12$. $\square$ [proved]

We realize $f_L=\langle X,Y\rangle=f_1+\delta\sum_j\zeta_j\varphi_j$ with the **background** $f_1:=\langle X_1,Y\rangle$.

**Lemma 3.2 (the background inherits the hypotheses).** $f_1$ satisfies (H1), (H3), (H4) with $\lambda_1,\lambda_3,c(r)$ replaced by
$\frac12\lambda_1,\frac12\lambda_3,2^{-2m-2}c(r)$, and (H2) with the same $\Lambda_1$.
*Proof.* (H1), (H4): apply (P) to the linear maps $X\mapsto J_p(v)$ and $X\mapsto(J_p(v),J_q(w))$; $\det(T\Gamma_1T^T)\ge2^{-n}\det(TT^T)$.
(H2): for linear functionals $a,b$ of $X$, $|a^T\Gamma_1b|\le(a^T\Gamma_1a)^{1/2}(b^T\Gamma_1b)^{1/2}\le|a||b|$, and $|a|^2,|b|^2$ are variances of
derivatives of $F_p$ of order $\le m+4$, bounded by $\Lambda_1$ by (H2) on the diagonal. (H3): the conditional variance of
$\langle A,\nabla^2F_p(v)\rangle$ given $J_p(v)$ is the Schur complement $\mathfrak S(\Sigma)=\min_c\operatorname{Var}(Z-c\cdot J)$ of the covariance $\Sigma$
of $(J_p(v),Z)$, $Z:=\langle A,\nabla^2F_p(v)\rangle$; it is monotone and positively homogeneous in $\Sigma$, and $\Sigma_{f_1}\ge\frac12\Sigma_{f_L}$ by (P).
$\square$ [proved]

**Lemma 3.3 (conditional Hoeffding bound; [BR] (4.1)).** Let $\zeta'_1,\dots,\zeta'_J$ be independent copies of the $\zeta_j$, independent of
everything else. For each $i$ put $X^{(i)}:=X+\delta(\zeta'_i-\zeta_i)y_i$, $D_i:=N(X)-N(X^{(i)})$ (where $N(\xi):=N(\langle\xi,Y\rangle)$) and
$\mathcal H_i:=\sigma(X_1,\zeta_i,\zeta'_i)$. Then
$$\operatorname{Var}N(f_L)\ \ge\ \tfrac12\sum_{i=1}^J\mathbb E\big[(\mathbb E[D_i\mid\mathcal H_i])^2\big].$$
*Proof.* $N(X)$ and $N(X^{(i)})$ are a.s. defined (Lemma 3.4(a)) and $N(X)\in L^2$ by (H0). Let $h_i(x_1,z):=\mathbb E[N(X)\mid X_1=x_1,\zeta_i=z]$.
For a.e. fixed value $x_1$ of $X_1$, the $\zeta_j$ are independent, and [KVL] Lemma 4.1 applied to $N(x_1+\delta\sum_j\zeta_jy_j)$ gives
$\operatorname{Var}(N\mid X_1=x_1)\ge\sum_i\operatorname{Var}h_i(x_1,\zeta_i)$. Integrating in $x_1$ and using the law of total variance,
$\operatorname{Var}N\ge\sum_i\mathbb E\operatorname{Var}(h_i(X_1,\zeta_i)\mid X_1)=\frac12\sum_i\mathbb E\big[(h_i(X_1,\zeta_i)-h_i(X_1,\zeta'_i))^2\big]$. Finally
$\mathbb E[N(X)\mid\mathcal H_i]=h_i(X_1,\zeta_i)$ ($\zeta'_i$ is independent of $(X_1,\zeta)$) and $\mathbb E[N(X^{(i)})\mid\mathcal H_i]=h_i(X_1,\zeta'_i)$ (given
$\mathcal H_i$, $X^{(i)}=X_1+\delta\sum_{j\ne i}\zeta_jy_j+\delta\zeta'_iy_i$ with $(\zeta_j)_{j\ne i}$ independent of $\mathcal H_i$). $\square$ [proved]

### 3.2 Paths and jumps

Fix $i$. For $t\in\mathbb R$ put $z_t:=\zeta_i+t(\zeta'_i-\zeta_i)$, $\mu_t:=\delta\sum_{j\ne i}\zeta_j\varphi_j+\delta z_t\varphi_i$ and $g_t:=f_1+\mu_t$. Then
$g_0=\langle X,Y\rangle$, $g_1=\langle X^{(i)},Y\rangle$ and $\partial_tg_t=\delta(\zeta'_i-\zeta_i)\varphi_i$. Let
$$\mathcal Z_i:=\{(t,x)\in[0,1]\times M_L:\ g_t(x)=0,\ \nabla g_t(x)=0\},\qquad M_{tot}:=\#\mathcal Z_i .$$

**Lemma 3.4 (path genericity and the jump bound).** Almost surely: (a) $0$ is a regular value of $g_0$ and of $g_1$; (b) $\mathcal Z_i$ is finite,
contained in $(0,1)\times M_L$, and at each $(t,x)\in\mathcal Z_i$, $\partial_tg_t(x)\ne0$ and $\operatorname{Hess}g_t(x)$ is non-degenerate; (c) $|D_i|\le M_{tot}$.

*Proof.* Condition on $\zeta_{all}:=(\zeta_1,\dots,\zeta_J,\zeta'_i)$; a.s. $\zeta'_i\ne\zeta_i$. Given $\zeta_{all}$, $(t,v)\mapsto J^{g_t}_q(v)=J^{f_1}_q(v)+J^{\mu_t}_q(v)$ is a
Gaussian field (in $X_1$) with $C^\infty$ paths and covariance $\operatorname{Cov}J^{f_1}_q(v)\ge\frac12\lambda_1I$ (Lemma 3.2), so its one-point densities are
bounded by $(\pi\lambda_1)^{-(m+1)/2}$. Cover $M_L$ by finitely many sets $E_q(B(0,1))$. (a) [KVL] Lemma 6.1 for $v\mapsto J^{g_0}_q(v)\in\mathbb R^{m+1}$
on $\bar B(0,1)\subset\mathbb R^m$, and likewise for $g_1$. (b) [KVL] Lemma 6.2 for $(t,v)\mapsto J^{g_t}_q(v)\in\mathbb R^{m+1}$ on $[-1,2]\times\bar B(0,1)$: a.s. all
zeros are non-degenerate. At a zero $\nabla g_t^q(v)=0$, so the Jacobian $\begin{pmatrix}\partial_tg^q_t&\nabla g^{q\,T}_t\\ \partial_t\nabla g^q_t&\nabla^2g^q_t\end{pmatrix}$ has
determinant $\partial_tg_t(x)\det\nabla^2g^q_t(v)$, and $\nabla^2g^q_t(v)=dE_q(v)^T\operatorname{Hess}g_t(x)\,dE_q(v)$ at a critical point. Non-degenerate zeros are
isolated, so $\mathcal Z_i$ is finite, and by (a) it misses $t\in\{0,1\}$. (c) Let $t_1<\dots<t_K$ be the distinct times occurring in $\mathcal Z_i$. The set of
$t\in\mathbb R$ at which $g_t$ has a singular zero is closed ($M_L$ is compact), so $[0,t_1)$, $(t_k,t_{k+1})$, $(t_K,1]$ lie in open intervals on which
$g_t$ has no singular zero, and $N(g_t)$ is constant on each ([KVL] Lemma 5.3 with $u_s=g_s$). At $t_k$ apply the non-symmetric clause of
[KVL] Lemma 5.2 to $\varphi_0:=g_{t_k}$ and $k:=\partial_tg_t$ (so $g_{t_k+\kappa}=\varphi_0+\kappa k$): $C_0(\varphi_0)=\{x:(t_k,x)\in\mathcal Z_i\}$ has $q_k$ points, each with
non-degenerate Hessian and $k\ne0$ by (b), so $|N(g_{t_k+\kappa})-N(g_{t_k-\kappa})|\le q_k$ for small $\kappa>0$. Summing,
$|D_i|=|N(g_0)-N(g_1)|\le\sum_kq_k=M_{tot}$. $\square$ [proved]

**Lemma 3.5 (index-0 lemma: one oval is born).** Let $M$ be a closed $m$-manifold, $m\ge2$, and $\varphi_0,k\in C^\infty(M)$ with
$C_0(\varphi_0)=\{p\}$, $\operatorname{Hess}\varphi_0(p)$ positive definite and $k(p)>0$. Then there is $\kappa_0>0$ such that for $0<\kappa<\kappa_0$ the value
$0$ is regular for $\varphi_{\pm\kappa}:=\varphi_0\pm\kappa k$ and
$$N(\varphi_{-\kappa})=N(\varphi_\kappa)+1 .$$
*Proof.* Near $p$, $k>0$ and $Z(\varphi_\kappa)=\{g=-\kappa\}$ with $g:=\varphi_0/k$; $g(p)=0$, $\nabla g(p)=0$, $\operatorname{Hess}g(p)=\operatorname{Hess}\varphi_0(p)/k(p)>0$. By
the Morse lemma there is a chart $\psi:B(0,\delta_1')\to M$, $\psi(0)=p$, on whose image $k>0$, with $g\circ\psi(y)=|y|^2$. Let $0<\delta_1<\delta_1'$ and
$E:=\psi(\bar B(0,\delta_1))$. For $|\kappa|<\delta_1^2$: $\varphi_\kappa=k(g+\kappa)$ on $E$, so $Z(\varphi_\kappa)\cap E=\psi(\{|y|^2=-\kappa\})$, which is a round sphere
$S^{m-1}$ (connected, as $m\ge2$) for $\kappa<0$ and empty for $\kappa>0$; it does not meet $\partial E$, and at its points
$\nabla\varphi_\kappa=k\nabla g\ne0$. On $M':=M\setminus\operatorname{int}E$: there is $\kappa_1>0$ such that $\varphi_\kappa$ has no singular zero in $M'$ for
$|\kappa|<\kappa_1$ (otherwise a limit of singular zeros of $\varphi_{\kappa_n}$, $\kappa_n\to0$, would be a singular zero of $\varphi_0$ in $M'$, but
$C_0(\varphi_0)=\{p\}\subset\operatorname{int}E$). Put $\kappa_0:=\min(\kappa_1,\delta_1^2)$ and $\mathcal Z':=\{(x,\kappa):x\in M\setminus E,\ |\kappa|<\kappa_0,\ \varphi_\kappa(x)=0\}$. Since
$Z(\varphi_\kappa)\cap\partial E=\emptyset$, $\mathcal Z'$ is closed in $M\times(-\kappa_0,\kappa_0)$; it is a smooth hypersurface ($\nabla_x\varphi_\kappa\ne0$ on it), and
$(x,\kappa)\mapsto\kappa$ is a proper submersion $\mathcal Z'\to(-\kappa_0,\kappa_0)$. By Ehresmann's theorem the fibres $Z(\varphi_\kappa)\cap(M\setminus E)$ are
diffeomorphic, so they have a common number $N_{out}$ of components. As $Z(\varphi_\kappa)$ is the disjoint union of the closed sets
$Z(\varphi_\kappa)\cap(M\setminus E)$ and $Z(\varphi_\kappa)\cap\operatorname{int}E$, we get $N(\varphi_\kappa)=N_{out}+\mathbf 1\{\kappa<0\}$ for $0<|\kappa|<\kappa_0$, and $0$ is a
regular value of $\varphi_\kappa$. $\square$ [proved]

### 3.3 The events

Fix $i$ and write $p:=p_i$, $\Phi:=\Phi_i=\varphi_i^p$, $F:=f_1^p$ (the background in the chart at the site), $\Psi_t:=\mu_t^p$ and
$G_t:=g_t^p=F+\Psi_t$. $\|\nabla^3F(v)\|$ is the norm of the symmetric trilinear form $\nabla^3F(v)$, and
$\|h\|_{C^3(\bar B)}:=\max_{k\le3}\sup_{\bar B}\|\nabla^kh\|$ (operator norms of the derivative tensors). Fix the Hessian threshold $1$, the
constant $\Lambda\ge1$ of Lemma D, and $r:=1/(4\Lambda)$. Define:

- $A_\Lambda:=\{\sup_{B(0,3)}\|\nabla^3F\|\le\Lambda\}$;
- $\mathrm{Crit}_\circ:=\{v\in\bar B(0,1):\nabla F(v)=0,\ |F(v)|\le\delta\Phi(v)\}$;
- $T^0:=A_\Lambda\cap\{\exists v\in\mathrm{Crit}_\circ:\nabla^2F(v)\ge I\}$. On $T^0$ let $v^*$ be such a point chosen by a fixed measurable rule (e.g. the
  lexicographically smallest; there are finitely many by (D3) below), and $\tau^*:=-F(v^*)/(\delta\Phi(v^*))\in[-1,1]$;
- $\sigma:=+1$ if $\zeta_i\le\tau^*-1$ and $\zeta'_i\ge\tau^*+1$; $\sigma:=-1$ if $\zeta'_i\le\tau^*-1$ and $\zeta_i\ge\tau^*+1$; $\sigma:=0$ otherwise (and off $T^0$);
- $S:=\{\sigma\ne0,\ |\zeta_i|\le3,\ |\zeta'_i|\le3\}$ and $T:=T^0\cap S$;
- $L_i:=\big\{\sum_{j\ne i}|\zeta_j|\,\|\varphi_j^p\|_{C^3(\bar B(0,3))}>\frac14\big\}$;
- on $T^0$, $M_{out}:=\#\{(t,x)\in\mathcal Z_i:\ x\notin E_p(B(v^*,r))\}$; $M_{out}:=0$ off $T^0$.

$T^0,v^*,\tau^*$ are measurable functions of $X_1$. Indeed, on $A_\Lambda$ the set
$K:=\{v\in\bar B(0,1):\nabla F(v)=0,\ |F(v)|\le\delta\Phi(v),\ \nabla^2F(v)\ge I\}$ is a random compact set (closed conditions on a continuous
field), finite by (D3); $T^0=A_\Lambda\cap\{K\ne\emptyset\}$ is an event (an intersection over $n$ of countable unions, over a dense set of $v$,
of the conditions relaxed by $1/n$); and the lexicographic minimum of a non-empty random compact set is a measurable selection. So
$T$ and $\sigma$ are $\mathcal H_i$-measurable; $L_i$ is a function of $(\zeta_j)_{j\ne i}$, hence independent of
$\mathcal H_i$. Since $\tau^*\in[-1,1]$, on $T^0$ the event $\{\zeta_i\in[-3,-2],\zeta'_i\in[2,3]\}$ lies in $\{\sigma=1\}\cap S$, and symmetrically for
$\sigma=-1$; so with $c_S:=2P(\zeta\in[-3,-2])P(\zeta\in[2,3])>0$,
$$P(T)\ \ge\ c_S\,P(T^0).\tag{3.1}$$

### 3.4 Lemma D: a non-degenerate local minimum in a window of width $\delta$

**Lemma D.** There are $\Lambda\ge1$ and $c_T>0$, depending only on $m,\lambda_1,\lambda_3,\Lambda_1,C_\Phi$, such that $P(T^0)\ge c_T\delta$ for every
$\delta\in(0,1/C_\Phi]$, every site and every $L\ge L_5(\rho)$.

*Proof.* Throughout, $|v|\le1$ and $|s|\le\delta\Phi(v)\le\delta C_\Phi\le1$. By Lemma 3.2, $J(v):=J^{f_1}_p(v)=(F(v),\nabla F(v))$ has covariance between
$\frac12\lambda_1I$ and $(m+1)\Lambda_1I$, so its density satisfies $p_{\min}\le p_{J(v)}(s,0)\le p_{\max}$ with
$p_{\min}:=(2\pi(m+1)\Lambda_1)^{-(m+1)/2}e^{-1/\lambda_1}$ and $p_{\max}:=(\pi\lambda_1)^{-(m+1)/2}$.

*(D0) Hessian law.* Let $\Sigma$ be the covariance of $(J(v),\nabla^2F(v))\in\mathbb R^{m+1}\times\operatorname{Sym}_m$. By Lemma 3.2, $\Sigma$ lies in the set $\mathcal S$
of positive semi-definite matrices with all entries bounded by $\Lambda_1$ (entries taken in the basis of matrix units of $\operatorname{Sym}_m$;
in an orthonormal basis the bound is $2\Lambda_1$, which is immaterial), $\Sigma_{11}\ge\frac12\lambda_1I$, and Schur complement
$\Sigma_{22}-\Sigma_{21}\Sigma_{11}^{-1}\Sigma_{12}\ge\frac12\lambda_3|\cdot|^2$ (as a quadratic form on $\operatorname{Sym}_m$). $\mathcal S$ is closed and bounded, hence compact.
Given $J(v)=(s,0)$, $\nabla^2F(v)$ is Gaussian with mean $\Sigma_{21}\Sigma_{11}^{-1}(s,0)^T$ and covariance the Schur complement, both continuous on
$\mathcal S\times[-1,1]$, the covariance non-degenerate. Let $h(\Sigma,s)$ be the probability that this law charges the non-empty open set
$\mathcal O:=\{A\in\operatorname{Sym}_m:A>I\}$. Then $h>0$, and $h$ is lower semicontinuous (the laws depend weakly continuously on $(\Sigma,s)$; portmanteau).
Hence
$$c_H:=\min_{\mathcal S\times[-1,1]}h>0,\qquad P\big(\nabla^2F(v)>I\ \big|\ J(v)=(s,0)\big)\ge c_H .$$

*(D1) Expected number of good minima.* Let $Y_\circ:=\#\{v\in\mathrm{Crit}_\circ:\nabla^2F(v)>I\}$. Apply Lemma 1.1(c) (with (a) for finiteness) to
$\tilde W(v,s):=(F(v)-s,\nabla F(v))$ on $U:=B(0,2)\times\mathbb R$, the compact set $A_\delta:=\{(v,s):|v|\le1,|s|\le\delta\Phi(v)\}$ and the lower
semicontinuous mark $g=\mathbf 1\{\nabla^2F(v)>I\}$ (a function of $D\tilde W$). The hypotheses hold: $\operatorname{Cov}\tilde W(v,s)=\operatorname{Cov}J(v)$ is
non-degenerate, and a.s. there are no degenerate zeros ([KVL] Lemma 6.2 for $\nabla F$ on compact subsets of $B(0,2)$; at a zero
$|\det D\tilde W|=|\det\nabla^2F(v)|$, extra-variable device of §1.3). Zeros of $\tilde W$ in $A_\delta$ are the points of $\mathrm{Crit}_\circ$ (with $s=F(v)$). So
$$\mathbb EY_\circ\ \ge\int_{|v|\le1}\int_{|s|\le\delta\Phi(v)}\mathbb E\big[|\det\nabla^2F(v)|\mathbf 1\{\nabla^2F(v)>I\}\ \big|\ J(v)=(s,0)\big]\,p_{J(v)}(s,0)\,ds\,dv\ \ge\ |B_1|\,\delta\,c_H\,p_{\min}=:c_Y\delta,$$
using $|\det\nabla^2F|\ge1$ on $\{\nabla^2F>I\}$ and $2\delta\Phi(v)\ge\delta$.

*(D2) Large third derivatives are rare.* Let $Y'_\circ:=\#\mathrm{Crit}_\circ\ge Y_\circ$. Apply Lemma 1.1(b) to the same $\tilde W,U,A_\delta$, with
$\mathcal Y:=F|_{\bar B(0,3)}\in C^3(\bar B(0,3))$ (a separable Banach space; $(\tilde W,\mathcal Y)$ is jointly Gaussian) and the upper semicontinuous mark
$g=\mathbf 1\{\sup_{B(0,3)}\|\nabla^3\mathcal Y\|\ge\Lambda\}$:
$$\mathbb E\big[Y'_\circ\mathbf 1\{\textstyle\sup\|\nabla^3F\|\ge\Lambda\}\big]\le|B_1|\,2\delta C_\Phi\,p_{\max}\sup_{v,s}\mathbb E\big[(\det\nabla^2F(v))^2\mid\cdot\big]^{1/2}
\sup_{v,s}P\big(\textstyle\sup_{B(0,3)}\|\nabla^3F\|\ge\Lambda\ \big|\ \cdot\big)^{1/2},$$
the conditioning being on $J(v)=(s,0)$. Given it, $F|_{B(0,3)}=F_0+s\,a_v$ with $F_0$ a centred Gaussian field whose covariance is dominated
by that of $F$, and $a_v(y)=\operatorname{Cov}(F(y),J(v))\operatorname{Cov}(J(v))^{-1}e_1$; by (R) and (H2), $|\partial^\gamma a_v|\le(2\Lambda_1/\lambda_1)^{1/2}$ for
$|\gamma|\le m+4$. Hence the conditional second moment of $\det\nabla^2F(v)$ is at most $C(m,\Lambda_1,\lambda_1)$ (as $|\det A|\le\|A\|^m$). For the third
derivatives use the Sobolev embedding $H^{s_m}(B(0,3))\subset C(\bar B(0,3))$, $s_m:=\lfloor m/2\rfloor+1$: for $|\beta|=3$,
$$\mathbb E\sup_{B(0,3)}|\partial^\beta F_0|^2\le C_{\rm Sob}\sum_{|\gamma|\le s_m}\int_{B(0,3)}\mathbb E|\partial^{\beta+\gamma}F_0(y)|^2dy\le C_{\rm Sob}\,C_m\,|B_3|\,\Lambda_1 ,$$
since $|\beta+\gamma|\le3+s_m\le m+4$. So $\mathbb E[\sup\|\nabla^3F\|^2\mid\cdot]\le C$ and, by Chebyshev, the conditional probability is at most
$C/\Lambda^2$. Altogether $\mathbb E[Y'_\circ\mathbf 1\{\sup\|\nabla^3F\|\ge\Lambda\}]\le C_D\delta/\Lambda$ with $C_D=C_D(m,\lambda_1,\Lambda_1,C_\Phi)$.

*(D3) Separation.* On $A_\Lambda$, if $v\ne v'$ in $\bar B(0,1)$ are critical points of $F$ and $\nabla^2F(v)\ge I$, then
$|v'-v|\le|\nabla^2F(v)(v'-v)|=|\nabla F(v')-\nabla F(v)-\nabla^2F(v)(v'-v)|\le\frac12\Lambda|v'-v|^2$, so $|v'-v|\ge2/\Lambda$. Hence on $A_\Lambda$,
$Y_\circ\le Y_{\max}:=C_m(1+\Lambda)^m$.

*Conclusion.* Take $\Lambda:=\max(1,2C_D/c_Y)$. Since $A_\Lambda^c\subset\{\sup\|\nabla^3F\|\ge\Lambda\}$ and $Y_\circ\le Y'_\circ$,
$$P(T^0)\ \ge\ P(A_\Lambda\cap\{Y_\circ\ge1\})\ \ge\ \frac{\mathbb E[Y_\circ\mathbf 1_{A_\Lambda}]}{Y_{\max}}\ \ge\ \frac{\mathbb EY_\circ-\mathbb E[Y'_\circ\mathbf 1\{\sup\|\nabla^3F\|\ge\Lambda\}]}{Y_{\max}}
\ \ge\ \frac{c_Y\delta}{2Y_{\max}}=:c_T\delta .\qquad\square$$
[proved]

### 3.5 Deterministic local analysis

Put $\kappa_0:=3C_\Phi+\frac14$.

**Lemma 3.6 (one crossing near the minimum).** Let $\delta\le\min\{1/C_\Phi,\,1/(32\Lambda\kappa_0),\,1/(8\kappa_0^2)\}$. On $T\cap L_i^c$:
(a) for every $t\in[0,1]$, $G_t$ has exactly one critical point $v_t$ in $B(v^*,r)$; it is a local minimum with $\nabla^2G_t(v_t)\ge\frac12I$;
(b) $c(t):=G_t(v_t)$ is $C^1$ with $\sigma c'(t)>0$, and $\sigma c(0)<0<\sigma c(1)$; hence there is exactly one $t^*\in(0,1)$ with $c(t^*)=0$;
(c) the points of $\mathcal Z_i$ with $x\in E_p(B(v^*,r))$ are exactly $(t^*,x^*)$, $x^*:=E_p(v_{t^*})$; there $\operatorname{sign}\partial_tg_t(x^*)=\sigma$ and
$\operatorname{Hess}g_{t^*}(x^*)$ is positive definite.
In particular $M_{tot}=1+M_{out}$ on $T\cap L_i^c$.

*Proof.* On $S$, $|z_t|\le3$ for $t\in[0,1]$; on $L_i^c$, $\|\delta\sum_{j\ne i}\zeta_j\varphi_j^p\|_{C^3(\bar B(0,3))}\le\delta/4$. Hence
$\|\Psi_t\|_{C^3(\bar B(0,3))}\le\delta\kappa_0$. Also $B(v^*,r)\subset B(0,2)$, as $|v^*|\le1$ and $r\le\frac14$.
*Convexity.* On $A_\Lambda$, $\|\nabla^2F(v)-\nabla^2F(v^*)\|\le\Lambda|v-v^*|$, so on $\bar B(v^*,r)$:
$\nabla^2G_t\ge(1-\Lambda r-\delta\kappa_0)I\ge\frac12I$ (as $\Lambda r=\frac14$ and $\delta\kappa_0\le\frac14$). Therefore, for $v\in\bar B(v^*,r)$, using
$\nabla G_t(v^*)=\nabla\Psi_t(v^*)$ (since $\nabla F(v^*)=0$),
$$G_t(v)\ \ge\ G_t(v^*)+\nabla\Psi_t(v^*)\cdot(v-v^*)+\tfrac14|v-v^*|^2 .\tag{3.2}$$
*(a)* On $|v-v^*|=r$, (3.2) gives $G_t(v)\ge G_t(v^*)-\delta\kappa_0r+\frac14r^2>G_t(v^*)$, because $\delta\kappa_0<r/4=1/(16\Lambda)$. So the minimum over
$\bar B(v^*,r)$ is attained at an interior point $v_t$, a critical point with $\nabla^2G_t(v_t)\ge\frac12I$. Two distinct critical points $u,u'$ in the
convex ball would give $0=(\nabla G_t(u')-\nabla G_t(u))\cdot(u'-u)\ge\frac12|u'-u|^2$, a contradiction.
*(b)* By the implicit function theorem and uniqueness, $t\mapsto v_t$ is $C^1$, and $c'(t)=\partial_tG_t(v_t)=\delta(\zeta'_i-\zeta_i)\Phi(v_t)$. On $S$,
$\operatorname{sign}(\zeta'_i-\zeta_i)=\sigma$, and $\Phi(v_t)\ge\frac12$ since $v_t\in B(0,2)$; so $\sigma c'(t)>0$. Minimizing the right side of (3.2) over $v$
gives $G_t(v^*)-\delta^2\kappa_0^2\le c(t)\le G_t(v^*)$. Now
$G_t(v^*)=F(v^*)+\Psi_t(v^*)=\delta\Phi(v^*)(z_t-\tau^*)+\delta\sum_{j\ne i}\zeta_j\varphi_j^p(v^*)$, and the last term is at most $\delta/4$ in absolute value on
$L_i^c$. If $\sigma=1$: $z_0-\tau^*=\zeta_i-\tau^*\le-1$, so $c(0)\le-\delta\Phi(v^*)+\frac\delta4\le-\frac\delta4$; and $z_1-\tau^*\ge1$, so
$c(1)\ge\frac\delta2-\frac\delta4-\delta^2\kappa_0^2\ge\frac\delta8$. The case $\sigma=-1$ is symmetric.
*(c)* For $x=E_p(v)$, $v\in B(v^*,r)$: $(t,x)\in\mathcal Z_i$ iff $\nabla G_t(v)=0$ and $G_t(v)=0$, iff $v=v_t$ and $c(t)=0$, iff $t=t^*$. At $x^*$,
$\partial_tg_t(x^*)=\delta(\zeta'_i-\zeta_i)\Phi(v_{t^*})$ has sign $\sigma$, and $\operatorname{Hess}g_{t^*}(x^*)$ corresponds to $\nabla^2G_{t^*}(v_{t^*})\ge\frac12I$
under $dE_p$. $\square$ [proved]

**Lemma 3.7 (the clean case).** On $T\cap L_i^c\cap\{M_{out}=0\}$, almost surely $D_i=\sigma$.

*Proof.* By Lemma 3.6(c) and $M_{out}=0$, $\mathcal Z_i=\{(t^*,x^*)\}$. By Lemma 3.4 and [KVL] Lemma 5.3, $N(g_t)$ is constant on $[0,t^*)$ and on
$(t^*,1]$. Put $\varphi_0:=g_{t^*}$ and $k:=\sigma\,\partial_tg_t=\delta|\zeta'_i-\zeta_i|\varphi_i$, so that $g_{t^*+\sigma\kappa}=\varphi_0+\kappa k=:\varphi_\kappa$. Here
$C_0(\varphi_0)=\{x^*\}$, $\operatorname{Hess}\varphi_0(x^*)>0$ and $k(x^*)=\delta|\zeta'_i-\zeta_i|\Phi(v_{t^*})>0$, so Lemma 3.5 gives
$N(\varphi_{-\kappa})=N(\varphi_\kappa)+1$ for small $\kappa>0$. If $\sigma=1$ this reads $N(g_{t^*-\kappa})=N(g_{t^*+\kappa})+1$, i.e. $D_i=N(g_0)-N(g_1)=1$; if
$\sigma=-1$ it reads $N(g_{t^*+\kappa})=N(g_{t^*-\kappa})+1$, i.e. $D_i=-1$. $\square$ [proved]

### 3.6 Far-field and bad-configuration estimates

*Chart bookkeeping.* Fix a maximal $\frac12$-separated set $\{q_\alpha\}\subset M_L$ and a Borel partition $M_L=\bigsqcup_\alpha M_\alpha$ with
$M_\alpha\subset E_{q_\alpha}(B(0,1))$ (possible: every $x$ is within $\frac12$ of some $q_\alpha$, and $E_q(B(0,1))$ contains the geodesic ball of radius
$\frac12$ about $q$ because $|dE_q(v)\eta|\ge\frac12|\eta|$. A curve from $q$ of length $<\frac12$ pulls back, as long as it stays in $E_q(B(0,4))$, to a
curve from $0$ of Euclidean length $<1$, so it stays in $E_q(B(0,1))$; this is the argument of the distance fact below).
Put $B_\alpha:=E_{q_\alpha}^{-1}(M_\alpha)\subset B(0,1)$. Since $|\det dE_q|\ge2^{-m}$, $dw\le2^m\,dV(E_q(w))$.

*Distance fact.* If $|v|\le1$, $r\le\frac14$, $x\in M_L$ and $d_L(E_p(v),x)<r/2$, then $x\in E_p(B(v,r))$. (Pull a minimizing geodesic from $E_p(v)$ to
$x$ back by $E_p$ as long as it stays in $E_p(B(0,4))$: its Euclidean length is $<r$, so it stays in $B(v,r)\subset B(0,2)$ and never reaches
$\partial B(0,4)$.)

**Lemma 3.8.** There are $C_1$, depending on $r$ and on the constants of (H1)–(H5) but not on $\delta\le1$, $L\ge L(r/4)$, $\rho$ or $i$, and $C_2$,
depending only on the constants of (H1)–(H5), such that
$$\text{(E1)}\quad\mathbb E[M_{out}\mathbf 1_T]\le C_1\delta^2,\qquad\qquad\text{(E2)}\quad\mathbb E[M_{tot}\mathbf 1_{L_i}]\le C_2\,\delta\,P(L_i)^{1/2}.$$

*Proof.* Condition on $\zeta_{all}=(\zeta_1,\dots,\zeta_J,\zeta'_i)$ throughout; then $\mu_t$ is deterministic, $f_1$ is independent of $\zeta_{all}$, and
$\partial_tg_t(x)=\delta(\zeta'_i-\zeta_i)\varphi_i(x)$ is deterministic. By Minkowski's inequality and (H5)(iii), for every $x$, $t\in[0,1]$ and $k\ge1$,
$$\big\|\,\|\mu_t\|_{[x]}\big\|_{L^k(P)}\le\delta\Big(\sum_j\|\varphi_j\|_{[x]}+\|\varphi_i\|_{[x]}\Big)\|\zeta\|_{L^k}\le2C_s\|\zeta\|_{L^k},\qquad \zeta\sim N(0,1).\tag{3.3}$$

*(E2).* For each $\alpha$ apply Lemma 1.1(a) to $W(t,w):=J^{g_t}_{q_\alpha}(w)$ on $\mathbb R\times B(0,2)$ and the Borel set $[0,1]\times B_\alpha$ (the hypotheses
were checked in Lemma 3.4(b)). At a zero, $|\det DW|=|\partial_tg_t(x)|\,|\det\nabla^2g_t^{q_\alpha}(w)|$, $x=E_{q_\alpha}(w)$. Given $J^{f_1}_{q_\alpha}(w)=-J^{\mu_t}_{q_\alpha}(w)$,
$\nabla^2g_t^{q_\alpha}(w)$ is Gaussian with entry variances $\le\Lambda_1$ and mean of norm $\le C(1+\|\mu_t\|_{[x]})$ (by (R), with
$\operatorname{Cov}J^{f_1}\ge\frac12\lambda_1I$); the density of $J^{f_1}_{q_\alpha}(w)$ is $\le p_{\max}$. With $|\det A|\le\|A\|^m$ and the chart bookkeeping,
$$\mathbb E[M_{tot}\mid\zeta_{all}]\le C\int_0^1\!\!\int_{M_L}\delta|\zeta'_i-\zeta_i|\,|\varphi_i(x)|\,(1+\|\mu_t\|_{[x]})^m\,dV(x)\,dt .$$
Multiply by $\mathbf 1_{L_i}$ ($\zeta_{all}$-measurable), take expectations, and apply Cauchy–Schwarz in $P$ inside the integral, with (3.3):
$\mathbb E[M_{tot}\mathbf 1_{L_i}]\le C\delta\,P(L_i)^{1/2}\int_{M_L}|\varphi_i|\,dV\le C_2\delta P(L_i)^{1/2}$, by (H5)(iii).

*(E1).* On $T$, $v^*\in\mathrm{Crit}_\circ$, and by the distance fact every $(t,x)$ counted by $M_{out}$ has $d_L(E_p(v^*),x)\ge r/2$. Hence
$M_{out}\mathbf 1_T\le\tilde N:=\sum_\alpha\#\big\{(v,s,t,w)\in\mathcal A_\alpha:\ \tilde W_\alpha(v,s,t,w)=0\big\}$, where
$$\tilde W_\alpha(v,s,t,w):=\big(F(v)-s,\ \nabla F(v),\ J^{g_t}_{q_\alpha}(w)\big)\in\mathbb R^{2m+2},\qquad
\mathcal A_\alpha:=\{|v|\le1,\ |s|\le\delta\Phi(v),\ t\in[0,1],\ w\in B_\alpha,\ d_L(E_p(v),E_{q_\alpha}(w))\ge r/2\}.$$
(The zeros of $\tilde W_\alpha$ in $\mathcal A_\alpha$ are the tuples with $v\in\mathrm{Crit}_\circ$, $s=F(v)$, $(t,E_{q_\alpha}(w))\in\mathcal Z_i$ and the distance condition.)
Apply Lemma 1.1(a) on the open set $U_\alpha:=\{(v,s,t,w)\in B(0,2)\times\mathbb R\times\mathbb R\times B(0,2):\ d_L(E_p(v),E_{q_\alpha}(w))>r/4\}$. There
$\operatorname{Cov}\tilde W_\alpha=\operatorname{Cov}(J^{f_1}_p(v),J^{f_1}_{q_\alpha}(w))$ has determinant $\ge2^{-2m-2}c(r/4)$ for $L\ge L(r/4)$ (Lemma 3.2 and (H4)); its
entries are bounded by $\Lambda_1$, so its smallest eigenvalue is $\ge c'(r)>0$ and the density of $\tilde W_\alpha$ is $\le C(r)$. Degenerate zeros are
excluded by [KVL] Lemma 6.2 (on compact subsets of $U_\alpha$). $D\tilde W_\alpha$ is block diagonal (the first $m+1$ components do not depend on
$(t,w)$ and the last $m+1$ do not depend on $(v,s)$), so at a zero
$$|\det D\tilde W_\alpha|=|\det\nabla^2F(v)|\cdot|\partial_tg_t(x)|\cdot|\det\nabla^2g_t^{q_\alpha}(w)|,\qquad x=E_{q_\alpha}(w).$$
Given $\tilde W_\alpha=0$, the pair $(\nabla^2F(v),\nabla^2g_t^{q_\alpha}(w))$ is Gaussian with entry variances $\le\Lambda_1$ and, by (R) with the eigenvalue
bound $c'(r)$, means of norm $\le C(r)(1+\|\mu_t\|_{[x]})$ (recall $|s|\le1$). By Cauchy–Schwarz and $|\det A|\le\|A\|^m$, the conditional
expectation of the product of the two determinants is $\le C(r)(1+\|\mu_t\|_{[x]})^{2m}$. Therefore
$$\mathbb E[\tilde N\mid\zeta_{all}]\le C(r)\int_{|v|\le1}2\delta\Phi(v)\,dv\int_0^1\!\!\int_{M_L}\delta|\zeta'_i-\zeta_i|\,|\varphi_i(x)|\,(1+\|\mu_t\|_{[x]})^{2m}\,dV(x)\,dt .$$
Taking expectations, with (3.3) and Hölder, and $\int|\varphi_i|dV\le C_s$, gives $\mathbb E[M_{out}\mathbf 1_T]\le\mathbb E\tilde N\le C_1\delta^2$. $\square$ [proved]

(This is where the planner's "far-field crossings" risk is settled: each far crossing carries the deterministic factor
$|\partial_tg_t(x)|=\delta|\zeta'_i-\zeta_i||\varphi_i(x)|$, and only $\int|\varphi_i|\,dV<\infty$ and two-point non-degeneracy at distance $\ge r/2$
are needed; no decay of the covariance kernel enters.)

### 3.7 Conclusion of the proof

On $T$ (an $\mathcal H_i$-measurable event on which $\sigma\in\{\pm1\}$ is $\mathcal H_i$-measurable):
- on $T\cap L_i^c\cap\{M_{out}=0\}$, $D_i-\sigma=0$ (Lemma 3.7);
- on $T\cap L_i^c\cap\{M_{out}\ge1\}$, $|D_i-\sigma|\le M_{tot}+1=M_{out}+2\le3M_{out}$ (Lemmas 3.4(c), 3.6);
- on $T\cap L_i$, $|D_i-\sigma|\le1+M_{tot}$.

Since $L_i$ is independent of $\mathcal H_i$, on $T$
$$|\mathbb E[D_i\mid\mathcal H_i]-\sigma|\le P(L_i)+Q_i,\qquad Q_i:=\mathbb E[M_{tot}\mathbf 1_{L_i}\mid\mathcal H_i]+3\,\mathbb E[M_{out}\mathbf 1_T\mid\mathcal H_i].$$
Assume $P(L_i)\le\frac14$ and let $T':=T\cap\{Q_i\le\frac14\}$. On $T'$, $|\mathbb E[D_i\mid\mathcal H_i]|\ge\frac12$. By Markov's inequality, (E1) and (E2),
$$P(T\setminus T')\le4\,\mathbb E[Q_i\mathbf 1_T]\le4C_2\delta P(L_i)^{1/2}+12C_1\delta^2 .$$
By (3.1) and Lemma D, $P(T)\ge c_Sc_T\delta$. If $12C_1\delta\le\frac14c_Sc_T$ and $4C_2P(L_i)^{1/2}\le\frac14c_Sc_T$, then $P(T')\ge\frac12c_Sc_T\delta$, and
Lemma 3.3 gives
$$\operatorname{Var}N(f_L)\ \ge\ \frac12\sum_{i=1}^J\mathbb E\big[(\mathbb E[D_i\mid\mathcal H_i])^2\mathbf 1_{T'}\big]\ \ge\ \frac12\cdot\frac14\cdot\frac12c_Sc_T\delta\cdot J=\frac{c_Sc_T\delta}{16}\,J .$$

### 3.8 Order of the constants

1. $m$ and the constants $\lambda_1,\Lambda_1,\lambda_3,C_\Phi,C_G,C_s$ are given.
2. Lemma D fixes $c_H,c_Y,C_D$, then $\Lambda=\max(1,2C_D/c_Y)$, $Y_{\max}$ and $c_T=c_Y/(2Y_{\max})$; $c_S$ is absolute.
3. $r:=1/(4\Lambda)$, $\kappa_0:=3C_\Phi+\frac14$; Lemma 3.8 fixes $C_1=C_1(r)$ (requiring $L\ge L(r/4)$) and $C_2$.
4. $\delta=\delta_0:=\min\{(2C_G)^{-1/2},\,1/C_\Phi,\,1/(32\Lambda\kappa_0),\,1/(8\kappa_0^2),\,c_Sc_T/(48C_1)\}$.
5. $P(L_i)\le4\,\mathbb E\sum_{j\ne i}|\zeta_j|\|\varphi_j^{p_i}\|_{C^3(\bar B(0,3))}\le4\varepsilon(\rho)$ by (H5)(iv). Choose $\rho_*\ge\rho_0$ with
   $4\varepsilon(\rho_*)\le\min\{\frac14,(c_Sc_T/(16C_2))^2\}$.
6. $L_*:=\max\{L(r/4),L_5(\rho_*)\}$ and $c_*:=c_Sc_T\delta_0/16$.

None of these depends on $L$ or on the site, which proves Theorem C. $\square$

**Where the planner's risks went.** *Far-field crossings*: Lemma 3.8 (only $\int|\varphi_i|<\infty$ and two-point non-degeneracy at a fixed
distance). *Density of non-degenerate local minima uniform in $L$*: Lemma D, by compactness of the set $\mathcal S$ of admissible 2-jet covariances,
which (H1)–(H3) and Lemma 3.2 provide; no convergence to a limit field is needed. *Support of $\chi$ inside the cube*: Lemma 4.3(a) in §4.4,
where it makes the Poisson summation exact.

---

## 4. The torus: verification of (H0)–(H5), and Theorem A

Take $\mathcal L:=\{L\in\mathbb Z:L\ge2\}$, $M_L:=\mathbf M_L=\mathbb R^m/2\pi L\mathbb Z^m$ with the flat metric, the rescaled field $F$ of §1.1 in place
of $f_L$ (so $N(F)=N(f_L)$ and $\operatorname{vol}M_L=(2\pi L)^m$), and the charts $E_p(v):=p+v$, which are isometric embeddings of $B(0,4)$ since
$8<2\pi L$. Then $J_p(v)=U(p+v)$ with $U=(F,\partial_1F,\dots,\partial_mF)$, and $\|h\|_{[x]}=\max_{|\alpha|\le2}|\partial^\alpha h(x)|$.

### 4.1 (H0), (H1), (H2)

(H0): the charts are isometries, and $N\le M_L$ a.s. by [TV] F4, so $\mathbb EN^2<\infty$. (H1): $\operatorname{Cov}U(u)=\operatorname{diag}(1,\kappa_LI_m)\ge\kappa_*I$
by [TV] F1; take $\lambda_1:=\kappa_*$. (H2): $|\partial^\alpha_v\partial^\beta_w k_L(v-w)|\le\int|\lambda^{\alpha+\beta}|d\mu_L\le1$ for all multi-indices
(spectral calculus, $\operatorname{supp}\mu_L\subset[-1,1]^m$); take $\Lambda_1:=1$. [proved]

### 4.2 (H3): the 2-jet

**Lemma 4.1 (2-jet non-degeneracy on $\mathbb T^m$).** For every $L\ge2$ (either cutoff), $u\in\mathbf M_L$ and $A\in\operatorname{Sym}_m$,
$$\operatorname{Var}\big(\langle A,\nabla^2F(u)\rangle\ \big|\ F(u),\nabla F(u)\big)=\operatorname{Var}_{\mu_L}(q_A)\ \ge\ \gamma_\sharp|A|^2,\qquad q_A(\lambda):=\lambda^TA\lambda,$$
with $\gamma_\sharp>0$ depending only on $m$ and the cutoff type.

*Proof.* *Identity.* By the spectral calculus, $\operatorname{Var}\langle A,\nabla^2F\rangle=\int q_A^2d\mu_L$, $\operatorname{Cov}(\langle A,\nabla^2F\rangle,F)=-\int q_A\,d\mu_L$,
$\operatorname{Var}F=1$, and $\nabla F(u)$ is uncorrelated with $F(u)$ and with $\langle A,\nabla^2F(u)\rangle$ (odd total order, $\mu_L$ symmetric). So conditioning on
$\nabla F$ changes nothing and conditioning on $F$ subtracts $(\int q_Ad\mu_L)^2$; the conditional variance is $\operatorname{Var}_{\mu_L}(q_A)$.
*Lower bound* (the argument of the Claim in [TV] Lemma 8.3, with general $A$ in place of rank-one products). Let
$\gamma_L:=\min_{|A|=1}\operatorname{Var}_{\mu_L}(q_A)$, attained by continuity and compactness. (i) $\gamma_L>0$ for each $L\ge2$: if
$\operatorname{Var}_{\mu_L}(q_A)=0$ then $q_A$ is constant on $\operatorname{supp}\mu_L=\Lambda_L/L\ni0$, hence vanishes at $e_a/L$ and $(e_a+e_b)/L$ ($a\ne b$), which lie in
$\Lambda_L/L$ for $L\ge2$ (cube: clear; ball: $|e_a+e_b|=\sqrt2\le2$); so $A_{aa}=0$ and $A_{aa}+A_{bb}+2A_{ab}=0$, i.e. $A=0$. (ii)
$\operatorname{Var}_\mu(q_A)$ is a polynomial in the moments of $\mu$ of orders $2$ and $4$ with coefficients bounded for $|A|=1$; by [TV] Lemma 8.2(a) it
converges uniformly in $A$, so $\gamma_L\to\gamma_\infty:=\min_{|A|=1}\operatorname{Var}_{\mu_\infty}(q_A)$. (iii) $\gamma_\infty>0$: a non-zero quadratic form is not
constant on the interior of $\mathcal K$ (if $q_A\equiv c$ on an open set then $q_A-c\equiv0$, so $c=q_A(0)=0$ and $A=0$), and $\mu_\infty$ has positive
density there. Hence $\gamma_\sharp:=\inf_{L\ge2}\gamma_L\ge\min(\gamma_2,\dots,\gamma_{L_1},\gamma_\infty/2)>0$, where $\gamma_L\ge\gamma_\infty/2$ for $L>L_1$.
$\square$ [proved — not effective]

### 4.3 (H4): two points at a fixed distance

**Lemma 4.2 (two-point non-degeneracy at every fixed distance).** For every $r\in(0,1]$ there is $c(r)>0$ such that for all $L\ge2$ and all
$u,u'\in\mathbf M_L$ with torus distance $|u'-u|\ge r$: $\det\operatorname{Cov}(U(u),U(u'))\ge c(r)$. In (H4) take $L(r):=2$.

*Proof.* Let $w\in Q_L$ represent $u'-u$, $|w|\ge r$. By [TV] Lemma 7.4 at $t=1$, $\det\operatorname{Cov}(U(u),U(u'))=\kappa_L^{2m}\det\tilde S_L(w)\ge
\kappa_*^{2m}\tilde\sigma_1(w)^{m+1}$. If $|w|\ge R_0$, $\tilde\sigma_1(w)\ge\frac34$ ([TV] Lemma 8.5, valid for all $L\ge1$). If $r\le|w|\le R_0$, the proof of
[TV] Lemma 8.6 applies verbatim with $\rho_0$ replaced by $r$: on the compact annulus $\{r\le|w|\le R_0\}$ the continuous function
$w\mapsto\tilde\sigma_1(\tilde S_\infty(w))$ is positive ([TV] Lemma 8.2(b)), hence $\ge2c'(r)>0$; by the uniform convergence of [TV] Lemma 8.2(a) and
Weyl's inequality, $\tilde\sigma_1(\tilde S_L(w))\ge c'(r)$ there for $L\ge L_2(r)$; for each of the finitely many $2\le L<L_2(r)$ the set
$\{w\in Q_L:|w|\ge r\}$ is compact, consists of non-zero points, and $\tilde\sigma_1$ is continuous and positive on it ([TV] Lemma 8.1), with minimum
$c_L(r)>0$. Take $c(r):=\kappa_*^{2m}\min\{\frac34,c'(r),c_2(r),\dots,c_{L_2(r)-1}(r)\}^{m+1}$. $\square$ [proved — not effective]

(The slow decay of $k_L$ — like $1/|w|$ along the axes for the cube, [TV] Remark 8.8 — plays no role: Theorem C needs non-degeneracy at
fixed distances only, and [TV] Lemma 8.5 already handles the far range uniformly in $L$.) This is the only two-point statement taken from
[TV]: the bound $\det\operatorname{Cov}(U(u),U(u'))\ge c(r)$ for the full field, i.e. [TV] Lemma 7.4 at $t=1$ combined with the lower bounds on
$\tilde\sigma_1$ of [TV] Lemmas 8.1, 8.2, 8.5 and 8.6. The proof of Theorem C uses it for the background $f_1$, which inherits it with $c(r)$
replaced by $2^{-2m-2}c(r)$ (Lemma 3.2: $\operatorname{Cov}$ of any linear image of $X_1$ is at least half that of $X$). The parts of [TV] that concern
the interpolation $t\in[0,1)$, the near-diagonal expansion and the kernel integrals are not used.

### 4.4 (H5): band-limited bumps

Fix $\chi\in C_c^\infty(\mathbb R^m)$, real, even, $\chi\ge0$, $\chi\not\equiv0$, with $\operatorname{supp}\chi\subset\{|\lambda|\le\frac14\}$, and put
$\hat\chi(y):=\int\chi(\lambda)e^{i\lambda\cdot y}d\lambda$ (real, even, Schwartz) and $\Psi_2:=\widehat{\chi^2}$. For $|y|\le4$, $|\lambda\cdot y|\le1$ on
$\operatorname{supp}\chi$, so $\hat\chi(y)\ge\cos(1)\,\hat\chi(0)>0.54\,\hat\chi(0)$. For $c\in\mathbf M_L$ define
$$\Phi_c(u):=\frac1{S_L}\sum_{k\in\Lambda_L}\chi(k/L)\,e^{ik\cdot(u-c)/L},\qquad S_L:=\sum_{k\in\mathbb Z^m}\chi(k/L).$$

**Lemma 4.3 (bump lemma).** (a) *Exactness.* $\chi(k/L)\ne0$ implies $|k|\le L/4$, so $k\in\Lambda_L$ for both cutoffs ("$\chi$ supported strictly inside
the cube or ball"). Hence the sum defining $\Phi_c$ runs over all of $\mathbb Z^m$, and Poisson summation gives, for $u\in\mathbb R^m$,
$$\Phi_c(u)=\frac{L^m}{S_L}\sum_{n\in\mathbb Z^m}\hat\chi(u-c-2\pi Ln),\qquad S_L=L^m\sum_{n\in\mathbb Z^m}\hat\chi(2\pi Ln)=L^m\big(\hat\chi(0)+O_N(L^{-N})\big).$$
(b) *Gram matrix.* $\Phi_c\in H_L$, and by (1.1),
$$\langle\Phi_c,\Phi_{c'}\rangle_H=\frac D{S_L^2}\sum_{k\in\mathbb Z^m}\chi(k/L)^2e^{ik\cdot(c'-c)/L}=\frac{DL^m}{S_L^2}\sum_{n\in\mathbb Z^m}\Psi_2(c'-c-2\pi Ln).$$
(c) *Decay.* There are $L_\chi$ and, for every $N$, a constant $C_N$ (depending on $\chi,m,N$) such that for $L\ge L_\chi$, $|\alpha|\le3$ and all
$u,c,c'$: $|\partial^\alpha\Phi_c(u)|\le C_N(1+|u-c|)^{-N}$ and $|\langle\Phi_c,\Phi_{c'}\rangle_H|\le C_N(1+|c-c'|)^{-N}$ (torus distances).
(d) *Positivity.* For $L\ge L_\chi$, $\Phi_c(c+v)\ge\frac12$ for $|v|\le4$.

*Proof.* (a) For $g(\lambda'):=\chi(\lambda'/L)e^{i\lambda'\cdot y/L}$, $\hat g(\xi)=\int g(\lambda')e^{-i\lambda'\cdot\xi}d\lambda'=L^m\hat\chi(y-L\xi)$, and Poisson summation
$\sum_kg(k)=\sum_n\hat g(2\pi n)$ (valid for $g\in C_c^\infty$) gives both formulas. The error term: $\hat\chi$ is Schwartz.
(b) $\hat\Phi_{c,k}=S_L^{-1}\chi(k/L)e^{-ik\cdot c/L}$, so (1.1) (polarized) gives the first expression; Poisson summation as in (a) with $\chi^2$ gives the
second. (c) $L^m/S_L\to1/\hat\chi(0)$ and $DL^m/S_L^2\to|\mathcal K|/\hat\chi(0)^2$, so both prefactors are bounded for $L\ge L_\chi$. If $y\in Q_L$ represents
$u-c$, then $|y-2\pi Ln|\ge\pi L|n|_\infty$ for $n\ne0$, so the terms $n\ne0$ of the periodization of a Schwartz function contribute
$O_N(L^{-N-m})=O_N((1+|y|)^{-N})$ (as $|y|\le\sqrt m\,\pi L$), and the term $n=0$ is $O_N((1+|y|)^{-N})$. The same for the Gram entries.
(d) For $|v|\le4$, $n\ne0$ and $L\ge2$, $|v-2\pi Ln|\ge2\pi L|n|_\infty-4\ge\pi L|n|_\infty$, so by (a)
$\Phi_c(c+v)=\frac{L^m\hat\chi(0)}{S_L}\big(\hat\chi(v)/\hat\chi(0)+O_N(L^{-N})\big)\ge(1-o(1))(0.54-o(1))\ge\frac12$ for $L\ge L_\chi$. $\square$ [proved]

**Choice of sites.** Let $\rho_0:=8$, $\rho\ge\rho_0$ and $L\ge L_5(\rho):=\max(L_\chi,\rho)$. Put $n_L:=\lfloor2\pi L/\rho\rfloor\ge6$, $\rho':=2\pi L/n_L\in[\rho,2\rho]$,
and let $\{c_1,\dots,c_J\}:=\rho'\mathbb Z^m/2\pi L\mathbb Z^m$, so $J=n_L^m\ge(\pi L/\rho)^m=(2\rho)^{-m}\operatorname{vol}\mathbf M_L$, and the torus distance of $c_i\ne c_j$
is $\rho'$ times the distance in $\mathbb Z^m/n_L\mathbb Z^m$, at least $\rho'|v|_\infty\ge\rho|v|_\infty$ for the minimal index difference $v\ne0$. Take
$\varphi_j:=\Phi_{c_j}$ (with $N:=m+1$ in Lemma 4.3(c)). Then:
- (i) $\Phi_j=\Phi_{c_j}(c_j+\cdot)\ge\frac12$ on $\bar B(0,4)$ and $\|\Phi_j\|_{C^3(\bar B(0,3))}\le C_m\max_{|\alpha|\le3}\sup|\partial^\alpha\Phi_{c_j}|=:C_\Phi<\infty$.
- (ii) Schur test: $\|G\|\le\max_i\sum_j|G_{ij}|\le C_N\sum_{v\in\mathbb Z^m}(1+|v|_\infty)^{-N}=:C_G<\infty$ (as $\rho'\ge1$).
- (iii) For every $x$, let $c_0$ be a site nearest to $x$ in the sup-distance, so $|x-c_0|_\infty\le\rho'/2$; the site $c_j$ with (minimal)
  index offset $v_j$ from $c_0$ satisfies $|x-c_j|\ge\rho'(|v_j|_\infty-\frac12)\ge(|v_j|_\infty-\frac12)_+$. So
  $\sum_j\max_{|\alpha|\le2}|\partial^\alpha\Phi_{c_j}(x)|\le C_N\sum_{v\in\mathbb Z^m}(1+(|v|_\infty-\frac12)_+)^{-N}=:C_s'$; and
  $\int_{\mathbf M_L}|\Phi_c|\le\frac{L^m}{S_L}\int_{\mathbb R^m}|\hat\chi|\le C_s''$. Take $C_s:=\max(C_s',C_s'')$.
- (iv) For $j\ne i$, $|c_i-c_j|\ge\rho\ge8$, so on $c_i+\bar B(0,3)$ the distance to $c_j$ is $\ge|c_i-c_j|/2$, and
  $\sum_{j\ne i}\|\Phi_{c_j}(c_i+\cdot)\|_{C^3(\bar B(0,3))}\le C_mC_N2^N\sum_{v\ne0}(\rho|v|_\infty)^{-N}=:\varepsilon(\rho)=O(\rho^{-m-1})$.

All constants are independent of $L$ and $\rho$. So (H5) holds with $c_J(\rho)=(2\rho)^{-m}$. [proved]

(Why not use $K_L$ itself as the bump: the Dirichlet-type sections $k_L(\cdot-c)$ have $\int_{\mathbf M_L}|k_L|=L^m\|K_L\|_{L^1(\mathbb T^m)}\asymp(\log L)^m$ for
the cube and $\asymp L^{(m-1)/2}$ for the ball, and their Gram rows are not summable. The upper bounds are [TV] §9; the lower bounds are the
classical ones for Lebesgue constants: for the cube $K_L$ is a product of one-dimensional Dirichlet kernels, whose Lebesgue constants are
$\asymp\log L$, and for the ball see [Lif, Theorem 1.1], as cited on the sheet. Hence (H5)(ii)–(iv) would fail. Smoothing the
spectral cutoff by $\chi$ is what makes the bumps Schwartz.)

### 4.5 Theorem A

**Theorem A.** Let $m\ge2$ and let $f_L$ be the trigonometric ensemble of §1.1 with the cube or the ball cutoff. There are $c_m>0$ and
$L_0(m)$, depending only on $m$ and the cutoff type and not effective, such that for all integers $L\ge L_0(m)$
$$\operatorname{Var}N(f_L)\ \ge\ c_m\,L^m .$$
Consequently (claim A′, with item (3) of the sheet), for $L\ge L_0(m)$, $L^m\lesssim\operatorname{Var}N(f_L)\lesssim L^m(1+\log L)^m$ for the
cube and $L^m\lesssim\operatorname{Var}N(f_L)\lesssim L^{(3m-1)/2}$ for the ball.

*Proof.* By §§4.1–4.4, (H0)–(H5) hold for $\mathcal L=\{L\in\mathbb Z:L\ge2\}$ with $\lambda_1=\kappa_*$, $\Lambda_1=1$, $\lambda_3=\gamma_\sharp$, $c(r)$ of Lemma 4.2,
$L(r)=2$, and the bump data of §4.4. Theorem C gives $L_*$, $\rho_*$, $c_*$ with
$$\operatorname{Var}N(f_L)=\operatorname{Var}N(F)\ \ge\ c_*\,J\ \ge\ c_*(\pi/\rho_*)^m\,L^m\qquad(L\ge L_*),$$
for the cube and for the ball; take $c_m:=c_*(\pi/\rho_*)^m$ and $L_0(m):=\max(L_*,2)$. With item (3) of the sheet ([TV], VERIFIED) this gives
claim A′. $\square$ [proved — not effective: $\gamma_\sharp$, $c(r)$ and $c_H$ come from compactness]

---

## 5. Corollary B: nodal domains

**Lemma 5.1 (components versus domains on the torus).** Let $h\in C^\infty(\mathbb T^m)$, $m\ge1$, have $0$ as a regular value, let $N$ be the number
of components of $Z(h)$ and $V$ the number of components of $\mathbb T^m\setminus Z(h)$ (nodal domains). Then $N\le V\le N+1$, and both values
occur.

*Proof.* Let $Z_1,\dots,Z_N$ be the components of $Z(h)$ and $\Omega_1,\dots,\Omega_V$ the nodal domains. Choose pairwise disjoint closed collars
$C_j\cong Z_j\times[-1,1]$ (flow lines of $\nabla h/|\nabla h|^2$), with $h$ of the sign of $\tau$ at $(z,\tau)$. *Dual graph.* $\Gamma$ has a vertex for
each $\Omega_l$ and an edge for each $Z_j$, joining the domains that contain $Z_j\times\{-1\}$ and $Z_j\times\{1\}$ (they are distinct, $h$ having
opposite signs there). Define $\pi:\mathbb T^m\to|\Gamma|$ by $\pi(z,\tau):=$ the point with parameter $\tau$ on the edge $j\cong[-1,1]$ for $(z,\tau)\in C_j$, and
$\pi:=$ the vertex $l$ on $\Omega_l\setminus\bigcup_j\operatorname{int}C_j$. It is continuous and onto, so $\Gamma$ is connected and
$$V-N=\chi(\Gamma)=1-b_1(\Gamma).$$
*Classes of the edges.* Fix $\beta\in C^\infty([-1,1],[0,1])$, $\beta=0$ near $-1$, $\beta=1$ near $1$, and let $\omega_j:=\beta'(\tau)d\tau$ on $C_j$, $\omega_j:=0$
elsewhere: a closed $1$-form supported in $C_j$. Put $u_j:=[\omega_j]\in H^1_{dR}(\mathbb T^m)$. Each $\Omega_l\setminus\bigcup_j\operatorname{int}C_j$ is connected (it is
a deformation retract of $\Omega_l$, the half-collars retracting onto their outer ends), so every closed edge path $c$ in $\Gamma$ lifts to a loop
$\gamma_c$ in $\mathbb T^m$ that crosses each $C_j$ only along fibres $\{z\}\times[-1,1]$, once for each traversal of the edge $j$; hence
$\int_{\gamma_c}\sum_ja_j\omega_j=\langle a,c\rangle$ for $a\in\mathbb R^N$ (the pairing of the $1$-cochain $a$ with the cycle $c$). If $\sum_ja_ju_j=0$, then
$\langle a,c\rangle=0$ for all cycles $c$, so $a$ is a coboundary. Thus the kernel of $a\mapsto\sum_ja_ju_j$ lies in $\delta C^0(\Gamma)$, and
$$\dim\operatorname{span}\{u_j\}\ \ge\ N-\dim\delta C^0(\Gamma)=\dim H^1(\Gamma)=b_1(\Gamma).$$
*Isotropy.* $u_j\wedge u_k=[\omega_j\wedge\omega_k]=0$: for $j\ne k$ the supports are disjoint, and $\omega_j\wedge\omega_j=0$. By bilinearity $u\wedge u'=0$ for all
$u,u'\in\operatorname{span}\{u_j\}$. In $H^*_{dR}(\mathbb T^m)=\Lambda^*(\mathbb R^m)$ (constant-coefficient forms, wedge product of classes = wedge product of
constant representatives), $(a\cdot dx)\wedge(b\cdot dx)=\sum_{k<l}(a_kb_l-a_lb_k)dx_k\wedge dx_l$ vanishes iff $a\parallel b$. So
$\dim\operatorname{span}\{u_j\}\le1$, hence $b_1(\Gamma)\le1$ and $V-N\in\{0,1\}$. *Examples* ($m\ge2$): $h=\cos x_1$ has $N=V=2$; $h=\sum_j\cos x_j-(m-\frac12)$
has $N=1$, $V=2$. $\square$ [proved]

(The class $u_j$ is the Poincaré dual of $[Z_j]$; this is the "duality" route suggested in the brief. On $\mathbb S^m$ the same argument gives
$b_1(\Gamma)=0$, i.e. $V=N+1$, item (2) of the sheet.)

**Corollary B.** For both cutoffs and $m\ge2$, the number $V(f_L)$ of nodal domains satisfies $N(f_L)\le V(f_L)\le N(f_L)+1$ almost surely,
$$\big|\sqrt{\operatorname{Var}V(f_L)}-\sqrt{\operatorname{Var}N(f_L)}\big|\le\tfrac12,$$
and hence $\operatorname{Var}V(f_L)\ge\frac12c_mL^m$ for $L\ge L_0'$; the upper bounds of item (3) also transfer, up to the same additive error.

*Proof.* $0$ is a.s. a regular value of $f_L$ (Lemma 3.4(a), or [TV] §6), so Lemma 5.1 applies: $V=N+\epsilon$ with $\epsilon\in\{0,1\}$,
$\operatorname{Var}\epsilon\le\frac14$, and Minkowski's inequality in $L^2$ gives the displayed inequality. Then use Theorem A. $\square$ [proved]

### 5.1 The planner's claim

The planner asked whether components and domains differ by at most $m-1$. Mayer–Vietoris gives $N\le V+m-1$ (proof of [TV] Proposition 11.1;
this is also the bound $r-1\le k\le r+d-1$ for $k$ components and $r$ domains on $\mathbb T^d$ in [Roz, Proposition 4.5], arXiv v2 numbering),
and $V\le N+1$ always holds. So the claim is true, but Lemma 5.1 is sharp: $0\le V-N\le1$ in every dimension. For $m=2$, "they may differ
by at most $1$" is remarked, without proof, in [BW16, §1.2]. [proved]

---

## 6. Sanity checks and limits of the route

### 6.1 $m=1$

For $m=1$, $N$ is the number of zeros. In the proof of Theorem C only Lemma 3.5 and the jump bound change: crossing a non-degenerate local
minimum at level $0$ creates or removes two zeros (the $0$-sphere has two points), and a crossing with $q$ singular zeros changes the
number of zeros by at most $2q$. So $D_i=2\sigma$ in the clean case, $|D_i|\le2M_{tot}$, and §3.7 goes through with modified constants.
The hypotheses for $f_L$ on $\mathbb T^1$ are the one-dimensional analogues of §4 ((H3) reads $\operatorname{Var}_{\mu_L}(\lambda^2)\ge\gamma>0$). The
route therefore predicts $\operatorname{Var}(\#\text{zeros})\gtrsim L$. This is consistent with Granville–Wigman [GW11], who prove
$\operatorname{Var}Z(X_N)\sim c\,N$ (and a CLT) for $X_N(t)=N^{-1/2}\sum_{n=1}^N(a_n\cos nt+b_n\sin nt)$ (no constant term; for that ensemble one takes
$\chi$ supported in an annulus $\{\frac18\le|\lambda|\le\frac14\}$, whose bumps are still positive near the centre). [conditional on the
one-dimensional versions of Lemmas 3.4, 3.5 and of §4, sketched here but not written out; the result is KNOWN in the stronger form of
[GW11]]

### 6.2 Arithmetic random waves: where the route fails

For $f(x)=r_m(n)^{-1/2}\sum_{|k|^2=n}a_ke^{ik\cdot x}$ on $\mathbb T^m$ (with $a_{-k}=\bar a_k$), $\Delta f=-nf$. Rescale $u=\sqrt n\,x$; then $\Delta F=-F$.

- **(H3) and Lemma D fail.** $\operatorname{tr}\nabla^2F=-F$, so $\operatorname{Var}(\langle I,\nabla^2F\rangle\mid F,\nabla F)=0$. Worse, the event $T^0$ is empty
  once $\delta\|\Phi\|_\infty<m$: a critical point with $\nabla^2F(v)\ge I$ has $-F(v)=\operatorname{tr}\nabla^2F(v)\ge m$, so $|F(v)|\le\delta\Phi(v)$ is impossible.
  In general, at a local minimum $v$, $F(v)=-\operatorname{tr}\nabla^2F(v)\le-m\lambda_{\min}(\nabla^2F(v))<0$ when the minimum is non-degenerate. So
  minima with $\nabla^2F(v)\ge cI$ lie at level $\le-mc$, and a window of width $\delta<mc$ around $0$ contains none. The "blinking oval"
  mechanism of Theorem C, which needs such minima in such a window (Lemma D), has nothing to act on. This is the first point of
  failure, at step (D0)–(D1).
- **(H5) fails as well.** If $h\in H$ and $h(p)\ge\frac12$, then $\|h\|_H\ge\frac12$, and by Parseval (the spectral weights are flat)
  $\|h\|_{L^2(\mathbf M)}^2=\operatorname{vol}(\mathbf M)\|h\|_H^2/r_m(n)$, while $\|h\|_{L^2}^2\le\|h\|_\infty\|h\|_{L^1}\le\|h\|_H\|h\|_{L^1}$. So
  $\int_{\mathbf M}|h|\ge(2\pi\sqrt n)^m/(2r_m(n))\to\infty$, since $r_m(n)=o(n^{m/2})$ for every $m\ge2$: (H5)(iii) fails. Also, $J\asymp n^{m/2}$ such bumps
  have a Gram matrix of rank $\le r_m(n)$ and trace $\ge J/4$, so $\|G\|\ge J/(4r_m(n))\to\infty$: (H5)(ii) fails.

Both obstructions also hold for random spherical harmonics ($\Delta f=-n(n+1)f$, dimension $2n+1=o(n^2)$), in line with the sheet's remark
that the decomposition into many independent bumps fails there. [proved]

*Credit and scope.* For spherical harmonics, [NS20, §14.3.1] already observes that blinking circles cannot occur: by the Faber–Krahn
inequality, every nodal domain of a spherical harmonic on $\mathbb S^2(n)$ has area at least a positive numerical constant. [NS20] obtains
its $L^\sigma$ lower bound for spherical harmonics from its other mechanism, the Bogomolny–Schmit loops at saddle points with values
near $0$ (§13.5). What is ours here is only the diagnosis through (H3) and (H5) for arithmetic random waves. The failure of this route
is therefore not evidence against a volume-order variance for arithmetic random waves.

### 6.3 Other ensembles the theorem covers (remarks, not claimed)

Theorem C is stated so that later targets can cite it: Kostlan's ensemble on $\mathbb S^m$ (after passing to the quotient by $\pm$, Remark (3)
of §2.2; this is [BR] §4), and band-limited ensembles $\sum_{\lambda_j\le L^2}\xi_j\phi_j$ on a closed manifold. For the latter, (H5) would follow
from smoothed spectral projectors $\chi(\sqrt{-\Delta}/L)$ with bounded, rapidly decaying kernels (Hörmander-type local Weyl law
estimates), (H1)–(H3) from the local Weyl law, and (H4) is the remaining point to check (non-degeneracy at fixed rescaled distance,
uniformly in $L$). We do not claim this here (the planner's stretch goal).

### 6.4 Numerics (evidence only)

Scripts and full output: `code_A/README.md`. Nothing here is used in a proof. [numerical]
- *2-jet constant of Lemma 4.1*, $\gamma_L=\min_{|A|=1}\operatorname{Var}_{\mu_L}(q_A)$: for $m=2$, cube $0.175$ ($L=2$) decreasing to $0.092$ ($L=64$) and
  $0.089$ ($L=400$); ball between $0.038$ and $0.048$ for $2\le L\le400$. For $m=3$: cube identical to $m=2$; ball between $0.021$ and $0.027$ for
  $2\le L\le80$. Bounded away from $0$, as proved.
- *Bumps of §4.4* ($m=2$, $\chi(\lambda)=e^{-1/(1-16|\lambda|^2)}$ on $|\lambda|<\frac14$): $\min_{|v|\le4}\Phi_c(c+v)=0.936$ for $16\le L\le256$; diagonal Gram entry
  about $35$ (cube) and $27$ (ball); off-diagonal Gram row sums about $90$–$100$ at spacing $16$, $6$–$8$ at spacing $32$, $0.4$–$0.6$ at spacing
  $64$; tail sums $\sum_{j\ne i}\sup_{|v|\le3}|\Phi_{c_j}(c_i+v)|$ about $3$, $0.45$ and $0.04$ at spacings $16$, $32$, $64$. All stable in $L$ at fixed
  spacing. This is the behaviour of Lemma 4.3 and (H5)(ii)–(iv); the constants are large for this $\chi$, which does not matter for a
  qualitative theorem.
- *Independent numerics of the hostile audit* (`audit_hostile_A.md` §3, `code_audit_A/`). They reproduce the numbers above, confirm the
  two-point determinants of Lemma 4.2 (positive and stable in $L$ at fixed $r$), and confirm the bump and Gram bounds with a different
  (product) cutoff $\chi$. Monte Carlo on $\mathbb T^2$, $4\le L\le64$: $\operatorname{Var}N/L^2$ decreases slowly from $0.158$ ($L=4$) and stabilizes
  near $0.13$ for the cube, and is $0.09$–$0.10$ for the ball. In all 10,100 samples $V-N\in\{0,1\}$, and both values occur.

---

## 7. Literature and novelty

### 7.1 Sources read

Full texts were read from local copies kept outside the repository, except [Pri], of which only the abstract was read.

- **[NS16]** (arXiv:1507.02017). This is the law of large numbers $\mathbb EN(f_L)\sim n_\infty L^m$ on manifolds. The cube ensemble is their
  "Trigonometric ensemble" example; its local limit kernel is a product of sinc functions. On the variance it has only the open question
  quoted on the sheet. KNOWN: the mean.
- **[NS20]** (arXiv:2006.07730, including §§13–14). Proves $\operatorname{Var}N\ge L^\sigma$, with a small unquantified $\sigma$, for sufficiently
  regular ensembles on $\mathbb S^2(L)$ that are invariant under the isometries of the sphere and whose correlations decay like a power of
  the scaled distance. The proof (§13) has two sources of fluctuations: Bogomolny–Schmit loops at saddle points with values near $0$
  (§13.5; the "random loop ensemble on planar graphs of degree four" of the abstract), and "blinking circles", small ovals around
  extrema with values near $0$ that appear or disappear when part of the randomness is resampled (§13.6). §14 treats spherical
  harmonics (§14.1 passes to $\mathbb{RP}^2$); by §14.3.1 blinking circles cannot occur there (Faber–Krahn), so only the loops are used. The
  theorem is stated only for isotropic ensembles on $\mathbb S^2$, so it does not cover $\mathbb T^m$ for any $m$. Its blinking-circle mechanism
  (§13.6) is the ancestor of ours (§7.3); Theorem C does not use the loops.
- **[GW11]** (arXiv:0809.1848). For $m=1$ (Qualls' ensemble): $\operatorname{Var}Z(X_N)\sim cN$ and a central limit theorem.
- **[BMR20]** (arXiv:1811.08169). A covariance formula for topological events, proved on general manifolds. Its consequences for
  component counts are concentration bounds; it gives no variance lower bound.
- **[BMM24]** (arXiv:2205.09085), Theorems 1.2 and 1.3. CLT with $\sigma>0$ at every level, the nodal level included, for $q*W$ on $\mathbb R^d$
  with $|q(x)|\lesssim|x|^{-\beta}$, $\beta>9d$, and $\int q>0$. Positivity comes from level shifts in the Cameron–Martin space. It does not
  apply here: it concerns one stationary field on $\mathbb R^d$ with fast decay, while the local limits of $f_L$ have covariance
  $\prod_j\frac{\sin w_j}{w_j}$ (cube) or the Fourier transform of normalized Lebesgue measure on the unit ball, which decays like
  $|w|^{-(m+1)/2}$ (ball). Neither is integrable, and both oscillate. The same paper records that [BMM22] needs
  $\frac d{d\ell}\mu_\star(\ell)\ne0$, which fails at the nodal level for level sets ($\mu_{LS}$ is even in $\ell$).
- **[BMM25]** (arXiv:2303.07823), §1.2.1. Gives $\operatorname{Var}/R^d\to\sigma^2\ge0$ for integrable covariance and asks whether $\sigma^2>0$ in
  general. Its survey of lower bounds outside the short-range case lists only [NS20] ($R^\eta$, planar) and [BMM22] (planar, under the
  derivative condition, excluding level $0$ for the random plane wave).
- **[McA26]** (arXiv:2601.04002), §1, paragraph "Variance asymptotics". [NS20] is the only polynomial lower bound under minimal
  assumptions. For long-range dependence, lower bounds are known only for positively correlated $K(x)\sim|x|^{-\alpha}$ at generic levels.
  Nothing is stated for oscillating long-range correlations or for ensembles on manifolds; [BMR20] is suggested as a possible route.
- **[Roz]** (arXiv:1604.00638). Exponential concentration of $N_L/L^d$ for arithmetic random waves on $\mathbb T^d$. Its Proposition 4.5 (arXiv v2 numbering) gives
  $r-1\le k\le r+d-1$ for $k$ components and $r$ domains.
- **[BW16]** (arXiv:1511.04382), §1.2. Remarks, without proof, that on $\mathbb T^2$ the numbers of nodal domains and nodal components
  "may differ by at most $1$".
- **[Pri]** (arXiv:2012.10302, abstract): concentration of the nodal component count for monochromatic waves, arithmetic random waves on
  $\mathbb T^2$ and spherical harmonics. No variance lower bound.

### 7.2 Searches (December 21, 2026)

**arXiv API** (abstract field, newest first, 40 results per query; hits since mid-2023 inspected):
1. `abs:variance AND abs:nodal AND abs:components`. Relevant hits: Gass 2501.07356 (spectral criteria for positivity of the variance
   of chaotic components of *local* functionals: nodal volumes, critical points); Marinucci–Rossi–Todino 2312.09962 (nodal volumes);
   [NS20].
2. `abs:variance AND abs:"nodal domains"`. Nothing relevant.
3. `abs:trigonometric AND abs:nodal`. Angst–Mansanarez–Pham–Poly 2612.30202 (zeros of random trigonometric polynomials with
   heavy-tailed coefficients, $m=1$); Coutin–Peralta 2611.33436 (nodal length of random trigonometric polynomials); Angst–Poly–Pham
   1610.05360 (nodal length, bivariate); Gass 2112.08247 and 2005.06389 (zeros). All concern nodal volume or zeros, not component counts.
4. `abs:torus AND abs:nodal AND abs:variance`. Nodal length and nodal intersections of arithmetic random waves (Krishnapur–Kurlberg–Wigman,
   Rudnick–Wigman–Yesha, Maffucci, Cherubini–Laaksonen, Notarnicola), and Lachièze-Rey 2104.07290. Nodal volume only.
5. `abs:"connected components" AND abs:Gaussian AND abs:variance`. Gass–Marinucci–Peccati–Pistolato–Stecconi 2512.17076 (abstract read:
   norm-constrained, non-Gaussian "uniform random waves", including components above a threshold). This is a different model.
6. `abs:"excursion set" AND abs:components AND abs:variance`. Nothing relevant (cluster sizes, sojourn functionals).
7. `abs:"nodal domains" AND abs:fluctuations`, 8. `abs:"number of nodal" AND abs:variance`. No hits since mid-2023.
9. `abs:"Betti numbers" AND abs:variance AND abs:Gaussian`. Hirsch–Lachièze-Rey 2411.11429 (functional CLT for topological functionals of
   critical points; Euclidean).
10. `abs:"band-limited" AND abs:nodal`. Nothing relevant.
11. Author queries since 2022: `au:Muirhead`, `au:McAuley`, `au:Beliaev`, `au:Sodin` (each `AND abs:Gaussian`) and `au:Wigman AND abs:nodal`.
    Hits: [BMM24], [BMM25], [McA26]; McAuley 2403.03033 (unbounded excursion component); McAuley–Muirhead 2501.14707 (Gaussian free
    field clusters); Muirhead–Wigman 2406.09659 (giant component for spherical ensembles); Beliaev–Hegde 2606.15630 (abstract read: excursion
    *volume* fluctuations) and 2602.20434; Wigman's survey 2206.10020. None gives a lower bound on the variance of a component count on a
    compact manifold other than $\mathbb S^2$.

**Web searches** (two queries): (i) variance of the number of nodal components of random trigonometric polynomials on the torus, lower bound,
2025–2026. This returned [Roz], [Pri], [BW16] and a note on toral nodal length. (ii) Variance lower bound for nodal domains of Gaussian
ensembles on manifolds, local perturbation, Nazarov–Sodin fluctuations, 2024–2026. This returned [NS20], arXiv:2505.22350 (chaos decomposition
of nodal *volumes*) and arXiv:2607.09946 (variance asymptotics of nodal *volume* on compact manifolds). Neither search found a variance lower
bound for component counts of trigonometric ensembles. The sheet's own search of Dec. 6, 2026 (works citing [NS16], and review databases) found
none either.

### 7.3 Verdicts

- **Theorem A** ($\operatorname{Var}N(f_L)\ge c_mL^m$ on $\mathbb T^m$, every $m\ge2$, cube and ball): **NEW AS FAR AS WE CAN TELL.** We found no lower bound
  of order $L^m$, or of any power of $L$, for trigonometric ensembles. [NS20] covers only isotropic ensembles on $\mathbb S^2$. [BMM24] (fast
  decay) and [BMM25] (integrable covariance) concern stationary fields on $\mathbb R^d$; for positively correlated long-range covariance,
  lower bounds from [BMM22] are recorded in [BMM25, §1.2.1] and [McA26, §1]. The torus local limits are neither integrable nor positively
  correlated. For oscillating long-range correlations the recorded lower bounds ([BMM22] for the random plane wave, quoted in
  [BMM25, §1.2.1]) are planar, Euclidean, and exclude the nodal level, and [McA26] (Jan. 2026) records none. A′ (two-sided bounds) is new
  together with item (3).
- **Theorem C** (one-bump theorem): **NEW IN THIS FORM AS FAR AS WE CAN TELL; the method is KNOWN.** The mechanism is the blinking circles of
  [NS20, §13.6] (the second of its two mechanisms; the Bogomolny–Schmit loops of §13.5 are not used), here at local minima with value
  in a $\delta$-window, together with the first-order Hoeffding projection over independent bumps
  of [KVL]/[BR]. Resampling arguments of this kind also underlie [BMM24]. The new features are: (i) the hypotheses ask for no decay of
  the covariance kernel, only for localized elements of the reproducing-kernel space; (ii) the jump accounting uses path genericity
  instead of semialgebraic structure; (iii) the density of good minima is uniform in $L$ by compactness of the admissible 2-jet
  covariances.
- **Lemma 4.3** (band-limited bumps): an elementary use of smoothed spectral projectors and exact Poisson summation. The technique is
  standard; only its use here is new.
- **Corollary B / Lemma 5.1** ($N\le V\le N+1$ on $\mathbb T^m$): on $\mathbb T^2$ the statement "differ by at most $1$" is KNOWN (remarked in
  [BW16]). For $m\ge3$ the published bound we found is $r-1\le k\le r+d-1$ [Roz, Proposition 4.5] (arXiv v2 numbering). The sharp
  form is elementary and probably folklore, but we found no statement of it. The variance consequence is immediate from Theorem A.
- **$m=1$**: KNOWN, with asymptotics and a CLT [GW11]. Our route gives only the order.
- **Failure for arithmetic random waves** (§6.2): the diagnosis through (H3) and (H5) is ours. That blinking circles cannot occur for
  spherical harmonics is KNOWN ([NS20, §14.3.1], via Faber–Krahn); [NS20] gets its $L^\sigma$ bound there from the Bogomolny–Schmit loops
  instead, so the failure of this route is not evidence against a volume-order variance for Laplace eigenfunctions. It is consistent
  with the sheet's remark that the decomposition into many independent bumps fails for spherical harmonics.

---

## 8. Text for the N094 sheet (item (4), after item (3)): recorded

**Recorded.** The coordinator recorded item (4) on the N094 sheet (`AUDIT.md`, coordinator verdict of Dec. 21, 2026, 07:16 PT), using
the text accepted in `audit_hostile_A.md` §7, blocks (a)–(i). The sheet is authoritative; the constructor did not edit it.
Compared with the version 1 proposal of this section:
- the status marker "(claimed, audit pending)" of audit §7 was deleted, since `AUDIT.md` records verification (F5);
- block (d): "The two-point input is the full-rank statement proved for (3)" became "The two-point input is the non-degeneracy, at
  every fixed positive distance and uniformly in $L$, proved for (3)", and a sentence on the large-bump route of the blind
  reconstruction was added;
- block (e): the credit was corrected per F3, F4 and R10;
- block (i), new: in the existing Kostlan novelty bullet, "\cite[\S13]{NS20}" was corrected to "\cite[\S14]{NS20}" (F3);
- the numerics paragraph now also records that the number of nodal domains was $N$ or $N+1$ in all 10,100 Monte Carlo samples of
  the audit on $\mathbb T^2$.

Blocks (a)–(c) and (f)–(h) were recorded as proposed in version 1; blocks (d) and (e) below give the recorded wording, and (i), (j)
record the two further changes. The sheet's disclosure line is unchanged and is not repeated here.

**(a) Header, "Our progress"** (replace the clause on trigonometric polynomials):

```latex
for random trigonometric polynomials on $\mathbb T^m$, $m\ge2$,
$c_mL^m\le\operatorname{Var}N(f_L)\le C_mL^m(1+\log L)^m$ (degree at most $L$ in each variable) and
$c_mL^m\le\operatorname{Var}N(f_L)\le C_mL^{(3m-1)/2}$ (frequencies in the ball $|k|\le L$), and the same lower bounds hold for
nodal domains
```

**(b) Section "Our progress", first line:** "partial results (the order of the variance for Kostlan's ensemble; two-sided bounds for
trigonometric ensembles)".

**(c) The new item, inserted after item (3) in the same list, and the sentence after the list:**

```latex
\item[(4)] \emph{Trigonometric ensembles: lower bound.} For both cutoffs, $\operatorname{Var}N(f_L)\ge c_mL^m$ for every
$L\ge L_0(m)$, with constants $c_m>0$ and $L_0(m)$ that are not effective. Hence
$L^m\lesssim\operatorname{Var}N(f_L)\lesssim L^m(1+\log L)^m$ for the cube and
$L^m\lesssim\operatorname{Var}N(f_L)\lesssim L^{(3m-1)/2}$ for the ball. Almost surely the number of nodal domains of $f_L$
on $\mathbb T^m$ is $N(f_L)$ or $N(f_L)+1$, so the same bounds hold for nodal domains.
\end{itemize}
Since $\E N(f_L)\asymp L^m$, (3) and (4) determine the order of $\operatorname{Var}N(f_L)$ for the cube up to a factor
$(\log L)^m$. (The natural guess of the problem statement is stated for short-range ensembles; the trigonometric kernels
decay only like a power of the distance.)
```

**(d) Proof in brief**, a new bullet after the bullet "On the torus (item (3))" (recorded wording):

```latex
\item \emph{The lower bound} (4) follows the blind route of (1)(b), in a form that needs no decay of correlations. A general
one-bump theorem: let $f_L$ be a finite-dimensional Gaussian ensemble on a closed manifold $M_L$ (in the rescaled metric) such
that, uniformly in $L$ and in the points, $(f_L,\nabla f_L)$ is non-degenerate, the Hessian is non-degenerate given
$(f_L,\nabla f_L)$, the values of $(f_L,\nabla f_L)$ at two points at any fixed positive distance are jointly non-degenerate,
and the reproducing-kernel space contains $\gtrsim\operatorname{vol}M_L$ separated localized elements with bounded Gram
matrix and summable tails. Then $\operatorname{Var}N\gtrsim\operatorname{vol}M_L$. On $\mathbb T^m$ the localized elements
are $\Phi_c(x)=S_L^{-1}\sum_k\chi(k/L)e^{ik\cdot(x-c)}$, with $\chi$ smooth, even, non-negative and supported in
$\{|\lambda|\le\frac14\}$. Poisson summation is then exact, so $\Phi_c$ is a Schwartz function of $L(x-c)$. The two-point
input is the non-degeneracy, at every fixed positive distance and uniformly in $L$, proved for (3). The Hessian input is the
positivity of the variance of $\lambda^TA\lambda$ under the uniform measure on $\Lambda_L/L$. The background field $g$ in
$f_L=g+\delta\sum_j\zeta_j\Phi_{c_j}$ (Gershgorin) inherits all of these up to constant factors. With probability of order
$\delta$, $g$ has a non-degenerate local minimum near a site with value in a window of width $\delta$; moving the bump at that
site then creates or removes exactly one small oval. Every other configuration costs $O(\delta^2)$, by two-point Kac--Rice
bounds in which each far crossing carries the factor $\delta|\Phi_c|$ and $\int|\Phi_c|$ is bounded. Our blind reconstruction
gives a second proof, along the first route of (1)(b): band-limited plateau bumps whose Gram matrix is computed exactly by
Poisson summation, and a large bump that removes the components near its site, switched on along a path whose crossings of
the discriminant are counted by one-point Kac--Rice bounds; no estimate involves two distant points. Nodal domains: the de Rham
classes dual to the nodal components span a subspace of $H^1(\mathbb T^m)$ on which the cup product vanishes, so it has
dimension at most $1$. Hence the graph of nodal domains and nodal components has first Betti number at most $1$, which gives
$N\le V\le N+1$.
```

**(e) Novelty and credit**, a new bullet after the bullet "Item (3)" (recorded wording, corrected per F3, F4 and R10):

```latex
\item Item (4): we found no lower bound of order $L^m$, or of any power of $L$, for the variance of the
number of nodal components of random trigonometric polynomials on $\mathbb T^m$ (searches of Dec.~21, 2026). \cite{NS20} proves
$L^\sigma$ for isotropic ensembles on $\mathbb S^2$ and does not cover $\mathbb T^m$. \cite[Theorem~1.3]{BMM24} proves volume-order
positivity for stationary fields on $\R^d$ with fast decay of correlations, whereas the local limits of the trigonometric
ensembles have non-integrable oscillating correlations; for such correlations the lower bounds recorded in
\cite[\S1.2.1]{BMM25} (the random plane wave) are planar and exclude the nodal level, and \cite{McA26} records none. The
mechanism (ovals that blink at local minima near the zero level, \cite[\S13.6]{NS20}, and a Hoeffding projection over
independent bumps) is combined with the decomposition of (1)(b). New are the one-bump theorem without decay assumptions, the
band-limited bumps on $\mathbb T^m$, and the two-jet non-degeneracy uniform in $L$. The relation $N\le V\le N+1$ on
$\mathbb T^m$ is elementary; for $m=2$ it is remarked in \cite{BW16}, and \cite[Proposition~4.5]{Roz} (arXiv v2 numbering) gives
$V-1\le N\le V+m-1$.
```

**(f) What remains** (replace the third bullet):

```latex
\item For trigonometric polynomials: sharpening the upper bounds of (3), i.e.\ removing $(\log L)^m$ (cube) and closing
$L^{(3m-1)/2}$ versus $L^m$ (ball); effective constants in (4).
```

**(g) Audit record** (append): `; item (4): \texttt{targets/trig-variance-lower/AUDIT.md}`.

**(h) Bibliography** (add):

```latex
\bibitem{BW16} J.~Buckley, I.~Wigman, \emph{On the number of nodal domains of toral eigenfunctions}, Ann.\ Henri
Poincar\'e \textbf{17} (2016); arXiv:1511.04382.
```

**(i) Existing sheet text** (F3, recorded): in the Kostlan novelty bullet, "\cite[\S13]{NS20}" became "\cite[\S14]{NS20}".

**(j) Numerics** (recorded): the sentence "In 10{,}100 samples on $\mathbb T^2$ the number of nodal domains was always $N$ or $N+1$." was
appended to the numerics paragraph.

---

## 9. Weakest points (for the auditors)

(Version 1 list, kept as it was. The audit's answers are in `audit_hostile_A.md` §2.14; every point was checked, and only point 6 needed
a fix, F1, now applied.)

1. **Lemma 1.1(b), (c).** These one-sided Rice inequalities with semicontinuous marks are proved here, not cited: local inversion, Fatou,
   and Baire approximation of upper semicontinuous marks. Check the liminf inequality of Step 1, the continuity of $z\mapsto\mathcal J_z$,
   and Step 3. Part (a) is [AW09, Thm 6.2] in the form accepted in [KVL].
2. **Lemma D, (D0) and (D2).** Check that $\mathcal S$ contains every 2-jet covariance the background can have (this uses Lemma 3.2, through
   monotonicity of the Schur complement), and that $h$ is lower semicontinuous (portmanteau). Check that (D2) needs (H2) only up to order
   $3+s_m\le m+4$.
3. **Lemma 3.4(c) and Lemma 3.7.** These use the non-symmetric clause of [KVL] Lemma 5.2, and [KVL] Lemma 5.3, at each crossing time.
   Both were verified as part of [KVL] Theorem 3. The auditor should confirm that the non-symmetric clause is among the audited
   statements.
4. **Measurability.** Check that $v^*$ is a measurable selection (on $A_\Lambda$ the candidates are finitely many by (D3)), and that $T$ and
   $\sigma$ are $\mathcal H_i$-measurable.
5. **Lemma 3.8, (E1).** Check the open set $U_\alpha$, the use of (H4) for the background at distance $r/4$, and [KVL] Lemma 6.2 on compact
   subsets of $U_\alpha$. The domain $\mathcal A_\alpha$ is Borel but not compact, which Lemma 1.1(a) allows.
6. **Chart bookkeeping in Theorem C** on a general manifold (the distance fact and the partition $\{M_\alpha\}$). On the torus the charts are
   translations and this is trivial. (Version 2: the covering sentence of §3.6 is corrected per F1.)
7. **Lemma 4.2.** It transplants the proof of [TV] Lemma 8.6 from the fixed $\rho_0$ to an arbitrary $r\in(0,1]$.
8. **Lemma 5.1.** Check the deformation-retract claim and the lifting of edge cycles of $\Gamma$ to loops crossing collars along fibres.
9. **Non-effective constants.** $\gamma_\sharp$, $c(r)$ and $c_H$ come from compactness, hence so do $c_m$ and $L_0(m)$. This is allowed by the
   owner directive (no constant chasing).

---

## 10. References

Repository sources: [TV] `targets/trig-variance/constructor_A.md`; [KVL] `targets/kostlan-variance-lower/constructor_A.md`;
[BR] `targets/kostlan-variance-lower/blind_reconstruction_A.md`; the N094 sheet
`problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex`. Audit of this file (read for version 2):
`targets/trig-variance-lower/audit_hostile_A.md` and `targets/trig-variance-lower/AUDIT.md`.

- [AW09] J.-M. Azaïs, M. Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Wiley, 2009.
- [BMM22] D. Beliaev, M. McAuley, S. Muirhead, *Fluctuations of the number of excursion sets of planar Gaussian fields*, Probab. Math.
  Phys. 3 (2022); arXiv:1908.10708 (abstract read: lower bounds for planar fields, including the random plane wave at certain levels;
  otherwise cited through [BMM24, BMM25]).
- [BMM24] D. Beliaev, M. McAuley, S. Muirhead, *A central limit theorem for the number of excursion set components of Gaussian fields*,
  Ann. Probab. (2024); arXiv:2205.09085.
- [BMM25] D. Beliaev, M. McAuley, S. Muirhead, *A covariance formula for the number of excursion set components of Gaussian fields and
  applications*, Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025); arXiv:2303.07823.
- [BMR20] D. Beliaev, S. Muirhead, A. Rivera, *A covariance formula for topological events of smooth Gaussian fields*, Ann. Probab. 48
  (2020); arXiv:1811.08169.
- [BW16] J. Buckley, I. Wigman, *On the number of nodal domains of toral eigenfunctions*, Ann. Henri Poincaré 17 (2016); arXiv:1511.04382.
- [GW11] A. Granville, I. Wigman, *The distribution of the zeros of random trigonometric polynomials*, Amer. J. Math. 133 (2011);
  arXiv:0809.1848.
- [Lif] E. R. Liflyand, *Lebesgue constants of multiple Fourier series*, Online J. Anal. Comb. 1 (2006), Art. 5 (cited as on the N094 sheet;
  not re-read here).
- [McA26] M. McAuley, *Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association*, arXiv:2601.04002 (2026).
- [NS09] F. Nazarov, M. Sodin, *On the number of nodal domains of random spherical harmonics*, Amer. J. Math. 131 (2009); arXiv:0706.2409.
- [NS16] F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of
  Gaussian random functions*, J. Math. Phys. Anal. Geom. 12 (2016); arXiv:1507.02017.
- [NS20] F. Nazarov, M. Sodin, *Fluctuations in the number of nodal domains*, J. Math. Phys. 61 (2020), 123302; arXiv:2006.07730.
- [Pri] L. Priya, *Concentration for nodal component count of Gaussian Laplace eigenfunctions*, arXiv:2012.10302.
- [Roz] Y. Rozenshein, *The number of nodal components of arithmetic random waves*, Int. Math. Res. Not. IMRN 2017; arXiv:1604.00638.
- [Wig22] I. Wigman, *On the nodal structures of random fields — a decade of results*, arXiv:2206.10020.
- Items from 2023–2026 found by the searches of §7.2 and judged by title, or by abstract where §7.2 says so: arXiv:2312.09962,
  2403.03033, 2406.09659, 2411.11429, 2501.07356, 2501.14707, 2505.22350, 2512.17076, 2602.20434, 2606.15630, 2607.09946, 2611.33436,
  2612.30202.

---

## 11. Progress log (Pacific time, from `TZ=America/Los_Angeles date`)

- 05:34 Start. Read `targets/ROLES.md`, the N094 sheet, `targets/EIGHTH_PASS_CANDIDATES.md` §1, and the verified files of
  `kostlan-variance-lower` and `trig-variance`.
- 05:48 Checkpoint. [NS16], [NS20], [GW11], [BMR20], [BMM24], [BMM25] and [McA26] downloaded (outside the repository). Next: the arXiv and
  web searches of §7.2, and the design of Theorem C.
- 06:00 Checkpoint. Searches done. Design settled: Theorem C with hypotheses (H0)–(H5), band-limited bumps with exact Poisson summation,
  and the dual-graph argument for Corollary B. Writing of this file under way.
- 06:09 Checkpoint. §§0–6 written; numerics scripts created.
- 06:12 Numerics run (`code_A/README.md`). Fixed the site-distance inequality in §4.4(iii) and the ledger pointers.
- 06:18 Checked [BW16] §1.2 and [Roz] Proposition 4.5 against their sources.
- 06:20 Wrote §§7–11.
- 06:24 Final pass: section and theorem numbers of [BMM24] and [BMM25] checked against their sources; wording of §8 adjusted; a formal
  statement of Theorem A added to §4.5; ledger row 6.1 (the $m=1$ sketch) retagged as conditional.
- 07:25 Version 2: read `AUDIT.md` and `audit_hostile_A.md`; checked F3, F4 and R7 against [NS20] §§13–14, [BMM25] §1.2.1, [McA26] §1
  and the arXiv records of [BMM22] and arXiv:2512.17076; applied F1–F4 and R1–R8, R10; §8 updated to the recorded sheet text.
