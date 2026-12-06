# Target nodal-variance — order of growth of $\operatorname{Var}N(f_n)$ for random spherical harmonics (P127-Q1)

Status: literature verdict STILL OPEN (catalog/openness/C2_nodal.md, block P127-Q1). Locked note (note-writer = constructor A, first pass).
Claim tags: [proved], [conditional on X], [numerical], [failed], [to prove], [open].

## 1. Source (verbatim)
F. Nazarov, M. Sodin, *Fluctuations in the number of nodal domains*, J. Math. Phys. 61 (2020), no. 12, 123302; arXiv:2006.07730,
§1 Introduction, p. 1 (TeX `data/src/P127/variance-final-June2020.tex`, lines 150–176):

> Let $(f_n)$ be the ensemble of random Gaussian spherical harmonics of degree $n$ on the two-dimensional sphere, and let $N(f_n)$ be
> the number of connected components of the zero set $\{f_n=0\}$. It is known that $\mathbb E[N(f_n)]=(c+o(1))n^2$, $n\to\infty$, with a
> positive numerical constant $c$ and that the random variable $N(f_n)$ exponentially concentrates around its mean [NS1]. A beautiful
> Bogomolny-Schmit heuristics [BS] suggests that, for any $\varepsilon>0$ and $n$ large enough, $n^{2-\varepsilon}<\operatorname{Var}[N(f_n)]<n^{2+\varepsilon}$.
> However, the rigorous bounds we are aware of are much weaker: $n^\sigma\lesssim\operatorname{Var}[N(f_n)]\lesssim n^{4-\sigma}$ with some $\sigma>0$.
> The upper bound with $\sigma=\frac2{15}$ follows from the exponential concentration of $N(f_n)$ around its mean (see [NS1, Remark 1.2]).
> The purpose of this paper is to prove the lower bound.

[NS1] = Nazarov–Sodin, Amer. J. Math. 131 (2009) (= catalogue P040). [BS] = Bogomolny–Schmit, PRL 88 (2002) 114102.

## 2. Precise statement(s)
Notation. $\mathcal H_n$ = real spherical harmonics of degree $n$ on $\mathbb S^2$, $D=\dim\mathcal H_n=2n+1$; $Y_1,\dots,Y_D$ a basis with
$\sum_iY_i(x)Y_i(y)=P_n(x\cdot y)$ ($P_n$ Legendre, $P_n(1)=1$). $f_n=\sum_i\xi_iY_i$, $\xi\sim N(0,I_D)$ (any other normalisation gives
the same zero set). $N(f_n)$ = number of connected components of $Z(f_n)=\{f_n=0\}$ (a.s. a smooth closed curve). It is convenient to
rescale to $\mathbb S^2(\nu)$, radius $\nu=\sqrt{n(n+1)}$, where $\Delta f=-f$, $K(p,q)=P_n(\cos(d(p,q)/\nu))$, $\operatorname{Var}f=1$,
$\operatorname{Var}\partial_if=\tfrac12$.

Fixed interpretation. "Number of nodal domains" (title) and "number of nodal components" (statement) differ a.s. by exactly 1 on
$\mathbb S^2$ (each component of a smooth $Z$ separates; the adjacency graph of domains is a tree), so they have the same variance.
We attack:
- (U) [main] an upper bound $\operatorname{Var}N(f_n)\le Cn^{4-\sigma}$ for all $n\ge1$ with $\sigma>2/15$; target $\sigma=1/2$, i.e. $\operatorname{Var}N(f_n)\le Cn^{7/2}$.
- (L) [secondary] a lower bound $\operatorname{Var}N(f_n)\ge cn^{\sigma'}$ with an explicit $\sigma'>0$.
- (BS) [not attacked] $\operatorname{Var}N(f_n)=n^{2+o(1)}$.

## 3. Known results (exact exponents; key ones verified in sources)
- $\mathbb EN(f_n)=(c+o(1))n^2$ and $\mathbb P(|N/n^2-c|>\varepsilon)\le C(\varepsilon)e^{-c(\varepsilon)n}$ with $c(\varepsilon)\simeq\varepsilon^{15}$ [NS1 = P040].
  Consequence: $\operatorname{Var}N(f_n)\lesssim n^{4-2/15}$ (NS 2020 §1, quoted above). Any concentration exponent $p$ gives $n^{4-2/p}$.
- L. Priya, Ann. IHP Probab. Stat. (2026), DOI 10.1214/25-aihp1574, arXiv:2012.10302: local versions with exponent $\varepsilon^{15.625}$, and
  $\varepsilon^{16}$ for the whole sphere by a union bound. Read in the source; this gives no improvement for the variance.
- Lower bound: $\operatorname{Var}N(f_n)\ge n^{\sigma}$ for some unquantified $\sigma>0$, $n\ge n_0$ (NS 2020, Theorem p. 2 and §14, via $\mathbb{RP}^2$).
- Courant: $N(g)\le n^2$ for every $g\in\mathcal H_n$, hence trivially $\operatorname{Var}N\le n^4$.
- Random plane wave (RPW), Euclidean analogue: $\operatorname{Var}N_{LS}(R)\le cR^{7/2}$ at every level. This is Beliaev–McAuley–Muirhead,
  Ann. IHP Probab. Stat. 2025, DOI 10.1214/23-aihp1430, arXiv:2303.07823, Thm t:vub: $\operatorname{Var}\le cR^d\int_{\Lambda_{2R}}\widetilde K$ with
  $\widetilde K=\max_{|\alpha|\le2}|\partial^\alpha K|$. Their text: "for the nodal set of the RPW the attained bound $cR^{7/2}$ improves the
  previously best-known bound $cR^{4-1/8}$ [pri20]". The proof uses stationarity on $\mathbb R^d$ (Assumption 1: $K\to0$ at infinity,
  spectral support containing an open set or a sphere) and the topological-event covariance formula of Beliaev–Muirhead–Rivera
  (Ann. Probab. 48 (2020), arXiv:1811.08169, Thm 2.13, stated on manifolds for events).
- Other related results: at nonzero levels for the RPW, $\operatorname{Var}\ge cR^3$ (BMM 2022, arXiv:1908.10708). For short-range fields,
  $\operatorname{Var}\asymp R^d$ with a CLT (BMM, Ann. Probab. 2024, arXiv:2205.09085).
- Literature check (Dec 6, 2026; four WebSearch queries plus the openness log): no extension of BMM's bound to $\mathbb S^2$ was found,
  and no improvement of $n^{4-2/15}$.

## 4. Case split / sub-questions
- (U) looks tractable, via a finite-dimensional "pivotal" formula on $\mathcal H_n\cong\mathbb R^D$. Write $\Phi(t)=\mathbb E[N(\xi)N(\xi^t)]$ with
  $\xi^t=t\xi+\sqrt{1-t^2}\tilde\xi$, so $\operatorname{Var}N=\int_0^1\Phi'$. The steps:
  - (U1) Express $\Phi'(t)$ through the discriminant $\Delta=\{\xi:f_\xi$ has a critical point on $Z\}$, using that $N$ is BV and that
    level-0 critical points come in antipodal pairs of saddles.
  - (U2) Convert to a two-point Kac–Rice integral against $|K|$.
  - (U3) Prove uniform-in-$n$ non-degeneracy of $(f,\nabla f)(p),(f,\nabla f)(q)$ at all distances. This includes the diagonal ($\sim\rho^{10}$
    degeneration) and the antipode ($q=-p$ is exactly degenerate).
  - (U4) Use $\int_{\mathbb S^2}|P_n|\lesssim n^{-1/2}$, which gives $n^{7/2}$.
- (L) Explicit $\sigma'$ needs quantifying NS 2020 (Lemma 17: $L^{c\varepsilon}$ well-separated near-degenerate saddles; Lemma 21: loop
  model). This looks hard; a program only.
- (BS) needs cancellation in the signed pivotal measure (critical-percolation input at level 0). Out of reach.

## 5. Forbidden / false routes
- Concentration route: it is tied to P040-Q1. Beating $n^{7/2}$ that way would need concentration exponent $p<4$.
- Any bound of the form $|\Phi'(t)|\le\int\!\!\int|K|\cdot(\text{critical-point density})$ cannot beat
  $\nu^2\int_{\mathbb S^2(\nu)}|K|\asymp n^{7/2}$, because $\int_{-1}^1|P_n|\asymp n^{-1/2}$ (sharp). Going below $7/2$ needs sign cancellation
  or decorrelation of pivotal events.
- Do not apply BMM in charts verbatim: on $\mathbb S^2$ the field is not stationary in charts, and their boundary terms do not exist here.
  The antipodal symmetry $f(-x)=(-1)^nf(x)$ makes $(U(p),U(-p))$ degenerate (NS 2020 calls the ensemble not "regular" for this reason).
- For $n\le2$ the 6-vector $(f,\nabla f)(p),(f,\nabla f)(q)$ is always degenerate, since $D=2n+1<6$. Non-degeneracy statements need $n\ge3$.
- BMR Thm 2.13 is a formula for events (indicators), not for counts. On the sphere it is cleaner to derive the count formula directly in
  finite dimension.

## 6. Claims ledger
- A1 [to prove] Theorem A: there is an absolute $C$ with $\operatorname{Var}N(f_n)\le Cn^{7/2}$ for all $n\ge1$ (new: exponent $7/2<4-2/15$).
- A2 [to prove] Exact finite-dimensional pivotal identity: $\Phi'(t)=\iint_{\Delta_{reg}^2}J(\xi)J(\eta)K(p(\xi),p(\eta))\gamma_t(\xi,\eta)\,dH^{D-1}dH^{D-1}$, with $|J|\le2$.
- A3 [to prove] Kac–Rice identity for $\Delta$: $\iint_{\Delta_{reg}^2}|K|\gamma_t=\frac14\iint_{(\mathbb S^2(\nu))^2}|K(p,q)|\,p_t(p,q)\,dA\,dA$.
- A4 [to prove] Uniform non-degeneracy: $\det\operatorname{Cov}(U(q)\mid U(p))\ge c\min(\rho,\pi\nu-\rho,1)^{10}$ for $n\ge n_0$, with $\rho=d(p,q)$.
- A5 [to prove] Chaos remark: $J_1N=J_2N=0$, i.e. the second Wiener chaos of $N$ vanishes (Berry-type cancellation).
- A6 [open] Explicit lower-bound exponent (L).
- A7 [optional] Same method for Kostlan curves on $\mathbb S^2$: $\operatorname{Var}N=O(n)$ (P100-Q2; the conjectured order).

## 7. Ledger update after constructor A, first pass (2026-12-06; nothing audited yet)
Full proofs are in `constructor_A.md`. Tags there are "[proved — full proof below; audit pending]".
- A1 → claimed (Thm A(i),(ii)): $\operatorname{Var}N(f_n)\le Cn^{7/2}$ for all $n$; $\limsup n^{-7/2}\operatorname{Var}N\le1/(\pi\sqrt2)$. Also claimed
  (Thm A(iii)): explicit $\operatorname{Var}N\le V(n)$ for every $n\ge3$ with (ND$_n$): $s_n(\rho)>0$ on $(0,\pi\nu)$. Audit pending.
- A2 → claimed (Thm B, §§3–4), under (ND$_n$). Audit pending.
- A3 → claimed (Prop. 5.2 and area formula (★)). Audit pending.
- A4 → claimed for $n\ge n_0$ with $n_0$ non-explicit (Prop. 6.9: Mehler–Heine compactness plus non-degeneracy of the RPW limit). Explicit
  parts: $s_n\ge5.6\cdot10^{-8}\rho^{10}$ for $\rho\le0.044$, all $n\ge3$; $s_n\ge\frac14(1-14.49/\rho)$ on $[40,\pi\nu/2]$, $n\ge4$.
  [numerical] (ND$_n$) for all tested $3\le n\le800$. Audit pending.
- A5 → claimed (Prop. C: $\Pi_{odd}N=\Pi_2N=0$). Audit pending.
- A6 → [open]. The smallest missing lemma (L\*) is stated in `constructor_A.md` §10.
- A7 → [sketch — not proved] (`constructor_A.md` §9.3).
- New [numerical]: Monte Carlo $\operatorname{Var}N/n^2\approx0.12$–$0.13$ for $20\le n\le160$; $V(n)/n^{7/2}\to0.194$. The method is capped at
  $n^{7/2}$ (§5 above; `constructor_A.md` Remark 9.2).

## Ledger updates (coordinator)
- 2026-12-06 01:48 PT — constructor A [claimed, audit pending]: Var N(f_n) ≤ C n^{7/2} for all n (limsup n^{−7/2}Var N ≤ 1/(π√2)) via a
  BV/heat-flow variance identity on coefficient space + two-point Kac–Rice bound on pivotal configurations (non-degeneracy (ND_n), n ≥ n_0
  by compactness; numerically verified n = 3..800); odd and second chaos components vanish. [numerical] Var N/n² ≈ 0.12–0.13 (n ≤ 160).
  Gaps: below n^{7/2} needs cancellation in the pivotal kernel; lower bound open; n_0 not explicit. Hostile audit (+literature) and blind
  reconstruction launched.
