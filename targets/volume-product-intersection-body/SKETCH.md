Curated by Paata Ivanisvili

# SKETCH, target volume-product-intersection-body (N112 and N113); started 22 December 2026, 06:58 PT

Main problem: N112 (Busemann–Petty problem 5, IK = cK°). N113 follows from the same inequality S: |IK||(IK)°| ≥ |K||K°|.
Notation: h = h_K, g = ‖·‖_K, A = |K ∩ u^⊥|, T K = (IK)°. Problem 5: h·A = C.

## Ideas (07:15 PT)
1. **A family of equations.** For p > −1 let (E_p): h(ξ)^p = c·∫_K |⟨x,ξ⟩|^p dx. p = 2: h² is a quadratic form, so only ellipsoids. p → −1: Problem 5. p → ∞: the centro-affine curvature
   is constant (Petty), only ellipsoids. At the ball the linearized equation on harmonics of degree k is 1 = m_k(p), m_k(p) = Π_{j=1}^{k/2−1} (p−2j)/(n+p+2j). For n ≥ 3 the only root for p > −n/2 is
   k = 2 (ellipsoids); at p = −n/2 all k ≡ 2 mod 4 become degenerate at once. For n = 2 this is p = −1: Radon curves. So the natural source of a counterexample in ℝ³ is a branch that starts at
   the ball at p = −3/2 and is followed to p = −1. This is direction (3) of the task in a form that can work: bifurcation from ellipsoids at p = −1 is impossible, because they are all
   linear images of the ball and the ball is isolated.
2. **Calculus for solutions.** With v = ∇g on ∂K, second derivatives of Problem 5 give, for ζ ∈ ∂K°, x = ∇h(ζ):
   D²h(ζ)[η,η] = (n−1)·E_y[⟨y,η⟩²(D²g(y)[x,x] − n⟨v(y),x⟩²)], y distributed on ∂K ∩ ζ^⊥ by the cone measure. To be used with an inequality in the direction opposite to Fei's.
3. **Symmetrization for S.** The averaged Steiner motion has the velocity −∇w with w harmonic in K. To be tested only if 1 and 2 give nothing.

## Results of the first tests (07:15–07:50 PT)
- **Direction (3), counterexample.** Icosahedral class, 8 coefficients: 40 random convex starts at p = −1 and 20 each at p = −1.25, −1.4 all converge to the ball (`code_A/search_p5.py`). The branches that
  leave the ball at p = −3/2 (`code_A/branch.py`) lose convexity at p ≈ −1.42 (icosahedral) or go to p < −3/2 (cubic, degree 6). So the only bifurcation mechanism for n = 3 stops far from p = −1.
- **Energy version of S.** Let e(K) = mean over S^{n−1} of log h_K − log ρ_K. It is ≥ 0 and e(K°) = e(K). For a solution of Problem 5, e(IK) = e(K). Candidate (S_e):
  e(IK) ≤ e(K) for every symmetric convex K in a nearly round position, with equality only for ellipsoids. (Corrected 08:30 PT: in strongly stretched positions the sign fails for some bodies,
  `code_A/energy_positions.py`; it is not a statement for every linear position.) Equality for all K if n = 2 and for all ellipsoids. Second order at the ball: gain
  ½Σ k(k+n−2)(1−(n−1)²λ_k²)‖φ_k‖². 300 smooth bodies in ℝ³: ratio e(IK)/e(K) ≤ 0.586 (k = 4 gives 9/16 at the ball).
- **Convexity.** For every ζ, log(h_K(ζ)|K∩ζ^⊥|) is convex under geometric means of gauges (sup of affine functions plus a log-Laplace transform) and concave under Minkowski means (Brunn–Minkowski).
- **Bessel mechanism.** ∇ log A_K(ξ) = −(n−1)E_{w∈ξ^⊥}[w ∂_ξ log ρ_K(w)], and |E[w b(w)]|² ≤ E b²/(n−1). This is where n ≥ 3 enters: for n = 2 it is an equality for every K, for n ≥ 3 only for
  quadratic log ρ. Linearized, it gives E|∇ log A_K|² ≤ E|∇ log ρ_K|².

## First decision (08:30 PT)
- **Route (1), Steiner symmetrization / shadow systems: dropped.** `catalog/recheck/reverse_audit_2.md` already has single directions in which the quotient increases (octahedron, direction (1,2,3): 1.199 → 1.211).
  Only the average over all directions decreases, and no formula for it is available.
- **Route (3), counterexample by bifurcation: impossible at ellipsoids, and stopped elsewhere.** Problem 5 is GL(n)-invariant. So the linearization at a long ellipsoid of revolution is conjugate to the one
  at the ball; its kernel is the tangent space of the orbit (k = 2) and nothing else, and the ball is isolated by the local theorem of Alfonseca, Nazarov, Ryabogin and Yaskin. A kernel at a body that is not an
  ellipsoid only gives two bodies with the same function h·A, not a constant function (this is how N115 works; it does not help here). The substitute, the family (E_p) from p = −3/2, stops before p = −1.
- **Main line: route (2), solutions only, n = 3.** Candidates for one scalar inequality that Problem 5 violates:
  (S_e) above; (V_∇) E_S|∇ log A_K|² ≤ E_S|∇ log h_K|² (equality for all K if n = 2); (COV) Cov_S(log ρ_K, log(h_K A_K)) > 0 if log ρ_K has no harmonic part of degree 2.
  All three hold in the tests so far with about 30 % to spare; none is proved.

## 10:10 PT: what came out
- Tests that killed candidates: (COV) and (V_∇) are false (balls cut by 12, respectively 6 planes; `code_A/cut_ball.py`, `code_A/cut_ball_energy.py`). S and S_e survive, with more than 30 % to spare.
- **Conjecture S near ellipsoids** is proved, with the sharp factor (3/(n+1))² (`constructor_A2.md`).
- **Problem 8 in ℝ³ is proved** (`constructor_A.md`). Way to it: for a solution of Problem 8 the surface area measure is known, so Minkowski's inequality can be used with *any* test body. With (IK)° it gives S;
  with a ball it gives, after Hölder and Blaschke–Santaló, an isoperimetric deficit ≤ a Jensen gap of A_K. The gap is a variance of A_K = π·(mean of ρ² over great circles), and the deficit is an energy of ρ;
  on harmonics of degree ≥ 4 the energy wins by a factor 8. In isotropic position everything can be bounded by one-dimensional facts, and one table with 13 rows finishes the proof.
- Tried on the way and not used: a position with (ρ²)_2 = 0 (algebra slightly better, but the a priori bounds need planar convexity); minimal surface area position (|K∩u^⊥| ≤ |K|u^⊥|, cosine transform).
