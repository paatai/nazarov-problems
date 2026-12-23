Curated by Paata Ivanisvili

# Statements only — L^p Poincaré-type inequalities on the discrete cube for 1 ≤ p ≤ 4/3 (problem N207)

Level 1. Prove or refute the statements below from this file alone. No proof and no method is indicated here.

## Definitions

- n ≥ 1, {−1,1}^n with the uniform probability measure, E its expectation. For f: {−1,1}^n → ℝ and 1 ≤ j ≤ n let D_j f(x) = ½(f(x) − f(x^{(j)})), where x^{(j)} is x with the j-th coordinate changed in sign. ∇f = (D_1f, …, D_nf), and |∇f| = (Σ_j (D_jf)²)^{1/2}.
- Δ = Σ_j D_j. On Walsh functions w_A(x) = ∏_{j∈A}x_j one has Δw_A = |A|w_A. For g with E g = 0, Δ^{−1}g is the unique h with E h = 0 and Δh = g.
- For g: {−1,1}^n → ℝ put Tg = ∇Δ^{−1}(g − E g), a vector field with n components, and |Tg| = (Σ_j (D_jΔ^{−1}(g−E g))²)^{1/2}.
- For 1 ≤ p ≤ 2 let c_p and T_p be the largest constants such that, for all n ≥ 1 and all f: {−1,1}^n → ℝ,
  c_p(E|f|^p − |E f|^p) ≤ E|∇f|^p, and T_p E|f − E f|^p ≤ E|∇f|^p.

## Claims (all for real-valued functions, all n, constants independent of n)

**Theorem 1.** For all g: {−1,1}^n → ℝ: max_x |Tg(x)| ≤ √(π/2) · max_x |g(x)|.

**Theorem 2.** For all g: {−1,1}^n → ℝ: |E g|⁴ + E|Tg|⁴ ≤ E g⁴.

**Theorem 3.** For all 1 ≤ p ≤ 4/3 and all f: {−1,1}^n → ℝ:
  E|f|^p − |E f|^p ≤ (π/2)^{(4−3p)/2} · E|∇f|^p.
Consequently (2/π)^{(4−3p)/2} ≤ c_p ≤ T_p ≤ 1 for 1 ≤ p ≤ 4/3. At both ends of the range the bound is attained: c_1 = T_1 = √(2/π) and c_{4/3} = T_{4/3} = 1. In particular c_p → √(2/π) as p ↓ 1.

## Published theorems that may be used as black boxes

None is needed. Textbook facts (Hölder's inequality, Parseval's identity, the central limit theorem, Poisson summation) may be used. The following unrefereed or partly unrefereed sources contain Theorem 1 or Theorem 2 and may **not** be used as black boxes: they have to be proved here. (B.-X. Han, Y.-H. Wang, *Fourier positivity and sharp Poincaré inequalities on graphs*, arXiv:2611.09620, for Theorem 1.)

A computer-assisted step (for example for Theorem 2) must use exact rational arithmetic and must state precisely which finite identity or inequality is verified and why it implies the claim for all n.

## Not claimed

- The exact values of c_p and T_p for 1 < p < 4/3.
- Nothing for complex-valued or vector-valued functions.
- No uniqueness of extremal functions.
