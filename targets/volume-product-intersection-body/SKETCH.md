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
