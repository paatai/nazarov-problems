STATUS (2026-12-10 07:35 PT): fifth pass VERIFIED (hostile E + blind E): every origin-symmetric convex body of revolution solving (BP5) in ℝ⁴ is an ellipsoid (no
smoothness); with the fourth pass, in every even dimension n ≥ 4. Open: bodies not of revolution; odd n ≥ 5 beyond Radon. N112 PARTIAL (stronger). See AUDIT.md.

STATUS (2026-12-10 06:08 PT): fourth pass VERIFIED (hostile D + blind D): every origin-symmetric convex body of revolution solving (BP5) in every even dimension
n ≥ 6 is an ellipsoid (no smoothness). Open: the problem itself; n = 4 without extra regularity; odd n ≥ 5 beyond Radon. N112 PARTIAL (stronger). See AUDIT.md.

STATUS (2026-12-10 02:50 PT): third pass VERIFIED (hostile C + blind C) → in every even n ≥ 4 a (BP5) body of revolution whose radial function crosses the same-axes ellipsoid finitely often is that ellipsoid (Theorem C1, no smoothness); real-analytic solutions of revolution in even dimensions are ellipsoids (Cor. 4.2); crossing lemma for planar convex bodies. N112 stays PARTIAL (stronger). See AUDIT.md.

STATUS (2026-12-09 16:43 PT): VERIFIED (hostile + blind) → N112 (BP5) PARTIAL (modest): faces of BP5 bodies are points or strictly convex facets; bodies of revolution strictly convex (n ≥ 4); ℝ⁴ bodies of revolution: endpoint curvatures and all jets of the same-axes ellipse, real-analytic ⟹ ellipsoid. N113 (BP8): no progress claimed (relations known in substance). See AUDIT.md.

STATUS (2026-12-09, note-writer + constructor A, first pass complete; nothing audited). Both problems remain OPEN. Partial
results: structural theorems for (BP5) (faces, no polytopes or cylinders), (BP8) regularity, and real-analytic (BP5) bodies of
revolution in $\mathbb R^4$ are ellipsoids. There is a candidate Lyapunov functional (Conjecture S) and no counterexample. See §6 for
the claims ledger and `constructor_A.md` for proofs.

# Target busemann-petty-5-8 — the fifth and eighth Busemann–Petty problems (N112, N113)

Curated by Paata Ivanisvili

Claim tags: [proved] (pointer to a written proof in `constructor_A.md`; "unaudited" until `AUDIT.md` has a hostile audit and a
blind reconstruction, both VALID), [conditional on X], [numerical] (evidence only), [failed], [open].
Novelty labels: KNOWN (citation) / NEW AS FAR AS WE CAN TELL (searches listed in `constructor_A.md` §7).

## 1. Source (verbatim, with locations)
M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin (ANRY21), *A solution to the fifth and the eighth Busemann–Petty problems in
a small neighborhood of the Euclidean ball*, Adv. Math. 390 (2021) 107920, arXiv:2101.08384, §1 (local TeX
`data/src/P130/BP58-arxiv.tex`, lines 309–368):

> In 1956, Busemann and Petty [BP] posed ten problems about symmetric convex bodies, of which only the first one has been solved
> (see [K]). Their fifth and eighth problems are as follows.
>
> Problem 5. If for an origin-symmetric convex body $K\subset{\mathbb R^n}$, $n \geq 3$, we have
> $$h_K(\theta)\,\mathrm{vol}_{n-1}(K\cap\theta^{\perp})=C\qquad\forall\theta\in S^{n-1},\tag{1}$$
> where the constant $C$ is independent of $\theta$, must $K$ be an ellipsoid?
>
> Problem 8. If for an origin-symmetric convex body $K\subset{\mathbb R^n}$, $n \geq 3$, we have
> $$f_K(\theta)=C(\mathrm{vol}_{n-1}(K\cap \theta^{\perp}))^{n+1}\qquad\forall \theta\in S^{n-1},\tag{2}$$
> where the constant $C$ is independent of $\theta$, must $K$ be an ellipsoid?
>
> Here $f_K$ is the curvature function of $K$, which is the reciprocal of the Gaussian curvature viewed as a function of the unit
> normal vector (see [Sch, pg. 419]).

and (lines 390–391): "In general, it is unclear to us what degree of smoothness Busemann and Petty assumed when posing Problem 8.
We will handle the most general case, when (2) is understood in the sense that the surface area measure of $K$ is absolutely
continuous with respect to the $(n-1)$-dimensional Lebesgue measure on the unit sphere and its Radon-Nikodym density is equal to
the right-hand side."

Original geometric form of Problem 5 (ANRY21 §2, line 377; ANRY23 §5, p. 15 of the authors' preprint, local text
`data/pdf/P137_kent.txt` lines 816–826): "Suppose that for every $(n-1)$-dimensional subspace $H\subset\mathbb R^n$, the volume
of the cone of the largest volume with base $K\cap H$ contained in $K$ does not depend on $H$. Does it follow that $K$ is an
ellipsoid?" [BP] = H. Busemann, C. M. Petty, *Problems on convex bodies*, Math. Scand. 4 (1956) 88–94.
Problem sheets: `problems/N112-the-fifth-busemann-petty-problem/problem.tex`, `problems/N113-the-eighth-busemann-petty-problem/problem.tex`;
openness blocks "P130-Q1 / P137-Q8" and "P130-Q2" in `catalog/openness/D_convex.md` (both STILL OPEN, checked 2026-12-06).

## 2. Notation and precise statements
- $K\subset\mathbb R^n$ origin-symmetric convex body; $h=h_K$ support function, $\rho=\rho_K$ radial function,
  $\|x\|=\|x\|_K=1/\rho(x)$ the gauge (a norm), $\partial\|\cdot\|(\xi)$ its subdifferential, $K^\circ$ the polar body
  ($\rho_{K^\circ}=1/h_K$), $S_K$ the surface area measure, $\sigma$ ($\sigma_{m}$) spherical Lebesgue measure.
- Section function $A_K(\theta)=\mathrm{vol}_{n-1}(K\cap\theta^\perp)=\frac1{n-1}\int_{S^{n-1}\cap\theta^\perp}\rho^{n-1}\,d\sigma_{n-2}$
  $=\rho_{IK}(\theta)$; $IK$ is the intersection body; by Busemann's theorem $IK$ is convex.
- **(BP5)** $h_K A_K\equiv C$ on $S^{n-1}$. Equivalent forms: $IK=C\,K^\circ$; $K=C\,(IK)^\circ$; $h_{IK}\,\rho_K\equiv C$.
  $GL(n)$-invariant: $TK$ solves (BP5) with constant $C|\det T|$.
- **(BP8)** $S_K\ll\sigma$ and $dS_K/d\sigma=C\,A_K^{\,n+1}$ $\sigma$-a.e. For $C^2_+$ bodies $dS_K/d\sigma=f_K=\det(\nabla^2h+h\,\mathrm{Id})$.
  $GL(n)$-invariant with constant $C|\det T|^{1-n}$ (ANRY21 §2, via Lutwak 1991).
- **Problem N112 / N113.** For $n\ge3$: is every origin-symmetric convex body satisfying (BP5), resp. (BP8), an ellipsoid?
- Bodies of revolution (axis $e_n$): $\psi$ = angle of a radial direction from $e_n$, $\alpha$ = angle of a normal direction from
  $e_n$, $g(z)=\rho(\arccos z)^{n-1}$, $H(s)=h(\arcsin s)$. Then (`constructor_A.md` §3)
  $A(s)=c_n\int_0^1 g(sx)(1-x^2)^{\frac{n-4}2}dx$, $c_n=2|S^{n-3}|/(n-1)$, and (BP5) reads $H(s)A(s)=C$ on $[0,1]$.

## 3. Known results (exact references)
- **Ellipsoids** satisfy (BP5) and (BP8) (ANRY21 §1, line 350).
- **Local theorem** (ANRY21, Theorem in §1, line 360–362): for $n\ge3$, an origin-symmetric convex body satisfying (1) or (2) that
  is sufficiently close to the Euclidean ball in the Banach–Mazur metric is an ellipsoid. Simplified proof for (1): ANRY23 §5.
  The neighbourhood is not explicit (it depends on a maximal-function bound, on $C(l)$ for degree-$\le l$ harmonics, and on
  the Calderón–Zygmund constants of Appendix I).
- **$n=2$.** (BP5) false: Radon curves, arbitrarily close to the disc (Day 1947, Trans. AMS 62, 320–337; as recalled in ANRY21 §1).
  (BP8) true: ellipses only (Petty 1955, Riv. Mat. Univ. Parma 6, 269–292, Thm 5.6, as cited by ANRY21; independent proof
  Balestro–Martini–Shonoda, Expo. Math. 37 (2019) 347–381, Thm 6.2, as cited by Zawalski arXiv:2507.11850).
- **Related.** Milman–Shabelman–Yehudayoff (MSY), Invent. Math. 241 (2025) 509–558, arXiv:2408.08171: for $n\ge3$,
  $I^2K=cK$ iff $K$ is a centred ellipsoid; §9.2: Problem 5 "remains open for $n\ge3$. We do not see how to extend our results in
  this direction." Reuter, Trans. AMS (2024), arXiv:2312.10574 (local results for centroid body operators; cites ANRY21 as the
  only result on Problems 5 and 8). Yaskin, JFA 287 (2024) 110561 (local Busemann-type inequality, method of ANRY).
  Zawalski arXiv:2507.11850 (planar flotation/buoyancy ⇔ planar Problems 5/8).
  Dual Problem 5 (the cone over the projection $K|u^\perp$ with height $\rho_K(u)$ has constant volume): local affirmative answer
  near the ball, Alfonseca–Nazarov–Ryabogin–Yaskin, announced at ICERM (Dec 2024) and MCA 2025 (talk SS05-T11); no preprint found.
- **Polytopes**, $n\ge4$: no origin-symmetric polytope is the intersection body of a star body (G. Zhang, Mathematika 46 (1999)
  29–34). Since (BP5) gives $K^\circ=C^{-1}IK$, no polytope solves (BP5) for $n\ge4$. This consequence is not stated in the
  sources we found.
- Petty/Calabi: an origin-symmetric convex body with $f_K h_K^{n+1}\equiv$ const is an ellipsoid (centro-affine
  characterization; e.g. Petty, *Affine isoperimetric problems*, Ann. N.Y. Acad. Sci. 440 (1985) 113–127; Calabi 1958).
- **Most recent confirmation of openness:** MSY 2025 §9.2 (Problem 5); Reuter 2024 §1 (Problems 5 and 8).

## 4. Attack plan (case split / sub-questions; outcomes in §6)
1. Regularity and faces forced by the equations (BP5: faces, ridges, polytopes; BP8: smoothness).
2. Bodies of revolution: one-variable (Volterra/Abel) functional equation; even $n$ give a local functional-differential
   relation between Birkhoff-conjugate points of the meridian curve.
3. Linearizations (at ellipsoids all conjugate to the ball by $GL(n)$-invariance); quantitative local theorem.
4. Relations: (BP5)∧(BP8), (BP5) for $K$ and $K^\circ$, intersection-body obstruction, MSY.
5. Numerics among bodies of revolution: iteration of $K\mapsto (IK)^\circ$, Newton/least squares, continuation in the dimension
   parameter $n\in(2,3]$ from planar Radon curves.

## 5. Forbidden / false routes
- Perturbative arguments at ellipsoids cannot produce non-ellipsoidal solutions: by $GL(n)$-invariance and ANRY21 every ellipsoid
  has a Banach–Mazur neighbourhood free of other solutions (no bifurcation from ellipsoids at any aspect ratio).
- Any argument must use $n\ge3$ (planar Radon curves solve (BP5)). For $n\ge3$ the identity $\Psi(IK)=\Psi(K)$ of the plane fails.
- The Banach–Mazur distance to the ball is not a Lyapunov function for $K\mapsto IK$ or $K\mapsto(IK)^\circ$: it increases for thin
  equatorial bands (`constructor_A.md` Prop. 2.6, numerical, with a heuristic proof). [failed]
- The jet argument for bodies of revolution (Theorem 3.6) works only for $n=4$: for odd $n$ the relation is nonlocal, and for even
  $n\ge6$ it leaves $k-1$ jet coefficients free at the equator. Jets alone cannot rule out flat perturbations.
- MSY's method (Euler–Lagrange equation of a Steiner-monotone functional) does not apply as it stands: (BP5) is not known to be the
  Euler–Lagrange equation of such a functional, and MSY §9 say they do not see how to extend it to Problem 5.
- Iterating $K\mapsto(IK)^\circ$ numerically only detects attracting fixed points. Repelling non-ellipsoidal solutions would be
  invisible to it; the least-squares search (`constructor_A.md` §4.5) covers that case and found only the ball.

## 6. Claims ledger (details and proofs in `constructor_A.md`; none audited)

| # | claim | tag | novelty |
|---|---|---|---|
| 1 | Kink balance: $F(K,u)-h(u)u=\frac{h}{2A}Z_u-\frac hAb_u$ for (BP5) bodies, $Z_u$ a strictly convex zonoid (Thm 1.2) | [proved] | NEW AFAWCT |
| 2 | (BP5) bodies have only point faces or strictly convex facets; none of dimension $1..n-2$; no polytopes, cylinders or double cones; $C^1\Rightarrow$ strictly convex (Cor. 1.4–1.6) | [proved] | NEW AFAWCT ($n=3$ and the non-polytope cases); polytopes with $n\ge4$ follow from Zhang 1999 |
| 3 | (BP8) solutions are $C^\infty$ with positive curvature (Prop. 2.1) | [proved, given Caffarelli] | folklore; not found stated |
| 4 | (BP5)∧(BP8) ⇒ ellipsoid; $K,K^\circ$ both (BP5) ⇒ ellipsoid (Cor. 2.3, 2.4) | [proved, given Petty 1985 / MSY 2025] | not found stated |
| 5 | Banach–Mazur distance can increase under $I$ (Prop. 2.6) | [numerical] | NEW AFAWCT |
| 6 | Santaló functional increases under $I$ to second order at the ball (Prop. 2.7) | [proved, formal expansion] | NEW AFAWCT |
| 7 | Conjecture S: $\Psi(IK)\ge\Psi(K)$, with equality only for ellipsoids (implies (BP5) and MSY) | [open; numerical 271/271] | NEW AFAWCT |
| 8 | Bodies of revolution: Volterra form (3.1); even-$n$ local form (3.2); $n=4$: $\rho^3h^2\cos\alpha=C'Y_z$ (Lemma 3.3) | [proved] | NEW AFAWCT |
| 9 | $\mathbb R^4$ (BP5) bodies of revolution are strictly convex, with the ellipse's curvatures at pole and equator (Thm 3.5) | [proved] | NEW AFAWCT |
| 10 | $\mathbb R^4$: infinite-order contact with $E_{R,Z}$ at pole and equator; **real-analytic ⇒ ellipsoid** (Thm 3.6) | [proved] | NEW AFAWCT |
| 11 | $\mathbb R^4$: a (BP5) body of revolution with a Radon meridian is an ellipsoid (Prop. 3.8) | [proved] | NEW AFAWCT |
| 12 | $T:K\mapsto(IK)^\circ$, normalised, converges to the ball from all 15 starts, $n=3,4$, at rate $3/(n+1)$; least-squares search from 30 starts finds only the ball | [numerical] | NEW AFAWCT |
| 13 | Explicit (quantitative) local theorem | [sketch] in $C^2$ only; not achieved | — |

**Smallest missing lemma.** Lemma F (`constructor_A.md` §6): a (BP5) meridian in $\mathbb R^4$, $C^\infty$ near the pole and the
equator with infinite-order contact with $E_{R,Z}$ there, equals $E_{R,Z}$. This would settle smooth bodies of revolution in
$\mathbb R^4$. The global candidate is Conjecture S.

## Second pass (constructor B; VERIFIED by hostile audit B + blind reconstruction B; see `AUDIT.md`)

| Claim | Status | Novelty |
|---|---|---|
| Radon meridian + one-point regularity (lim b exists, e.g. C² at the equator) ⟹ ellipsoid, every n ≥ 3 (T5.4) | VERIFIED | NEW AFAWCT |
| Radon meridian ⟹ ellipsoid without regularity, even n ≤ 122 (T5.6 for n ≤ 24; T5.7 via Perron + support-line bound); 124 ≤ n ≤ 130 blind pass only | VERIFIED (n ≤ 122) | NEW AFAWCT |
| r_e r_p = RZ, n ≥ 3 (P2.2) | VERIFIED | NEW AFAWCT |
| r_e = (n−4)R(μ′/μ − 1) and strict convexity, n ≥ 5 (P2.1) | VERIFIED | KNOWN IN SUBSTANCE (Alfonseca–Kim 2015, L5.2, Thm 5.4) |
| Euler form of (BP5) for even n (P1.2); inversion D_k I_k = (k−1)! g | VERIFIED | form new; inversion KNOWN (Gardner; Alfonseca 2010) |
| Formal jet space dimension k − 1 for n = 2k+2 ≥ 6 (T3.2); analytic solutions determined by (R,Z,μ₁..μ_(k−1)) (T4.1) | VERIFIED | NEW AFAWCT (negative for the jet method) |
| Lemma M₆ (one moment identity in ℝ⁶) | open | — |

## Third pass (constructor C; VERIFIED by hostile audit C + blind reconstruction C, level 1; see `AUDIT.md`)

| # | Claim | Tag | Novelty |
|---|---|---|---|
| C-L1.1 | Crossing lemma: S⁻_cyc(h_M − h_N) = S⁻_cyc(ρ_M − ρ_N) for planar convex bodies with 0 in their interiors | [proved, verified] | NEW AFAWCT (possibly folklore) |
| C-L1.2 | Quadrant version for doubly symmetric M: S⁻_Q(h_M − 1) = S⁻_Q(ρ_M − 1) | [proved, verified] | NEW AFAWCT |
| C-C1 | Even n ≥ 4, R = Z = 1: finitely many sign changes of ρ − 1 on Q ⟹ K = Bⁿ (no smoothness) | [proved, verified] | NEW AFAWCT |
| C-4.1 | Unnormalized: finitely many crossings with E_{R,Z} ⟹ K = E_{R,Z} | [proved, verified] | NEW AFAWCT |
| C-4.2 | Real-analytic meridian (closed interval) ⟹ ellipsoid, every even n ≥ 4 | [proved, verified] | NEW for n ≥ 6; n = 4 new proof of Paper 95 Thm C(d) |
| C-4.3–4.6, §8 | Cor. 4.3, Props 4.4–4.5, Remark 4.6, Lemma N₆ ⟹ M₆ | [proved, one pass (hostile)] | NEW AFAWCT |
| C-§5 | Odd n: the half-order Abel integral does not diminish sign changes (method fails) | [failed; negative report verified by hostile] | — |
