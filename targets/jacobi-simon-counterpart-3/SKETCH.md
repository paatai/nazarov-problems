Curated by Paata Ivanisvili

# Sketch (target jacobi-simon-counterpart-3, problem N149, constructor A)

Started 22 December 2026, 02:36 PT. Main (and only) problem: N149 for general A and general J.

## Ideas tried in the first hour

1. **What the criterion must be.** For J with σ(J) ⊂ [−2,2] the Szegő map turns Λ_A(J) < ∞ into the circle condition ∫W_A log w > −∞, W_A(θ) = A(2cos θ)sin²θ, real Verblunsky coefficients α. Critical points: ±θ_k with multiplicity μ_k/2 for an interior zero 2cos θ_k of multiplicity μ_k, 0 and π with multiplicity μ_± + 1. So the natural Jacobi conjecture is Lukic's decomposition for W_A, pulled back by the Geronimus relations ("(LJ)"); on the coefficients p, q it becomes a decomposition plus *nonlinear* corrections (for x⁴ this is the term ½q_n² of the recorded Theorem 8). SURVIVES as the conjecture to be tested.
2. **Gap picture (direct resolvent / Floquet expansion, approach (iii)).** By the recorded Theorem 6 (bounded variation modulo N), Λ_A < ∞ is decided by the gaps of the local N-periodic matrices: g²(g+d)^μ at each 2cos(πl/N), |E_± ∓ 2|^{μ_±+2} at the edges. Lukic's conditions only control the gaps at the critical energies. A gap of order c^k at a NONcritical energy gives c^{2k}; with components in ℓ^{μ+2} this is summable iff k ≥ (μ+2)/2. So every multi-wave combination of the critical frequencies of order k ≤ μ/2 that lands on a noncritical energy is an obstruction. On the circle the U(1) symmetry removes even orders, so the first one is the THIRD order: frequency 3θ_0 for one real harmonic at ±θ_0. It matters iff μ ≥ 6. SURVIVES: numerics show a gap κc³ at 2cos 3θ_0, κ = 2|sin 3θ_0|/sin²θ_0, for every rational θ_0 tested; for θ_0 = π/4 the periodic characteristic polynomials factor and everything is exact.
3. **Opposite direction.** Add the three-wave correction −c³cos(3θ_0n+3τ)/(2sin²θ_0) to α: the gap at 2cos 3θ_0 becomes O(c⁵), so Λ_A < ∞ for all s > 1/8, although α now violates even Simon's condition ∏(S−e^{−iθ_k})^{m_k}α ∈ ℓ². So the conjecture fails in BOTH directions. SURVIVES (exact for θ_0 = π/4).
4. **Inductive renormalisation (approach (i)).** Folding by Chebyshev polynomials (J ↦ T_N(J)) moves zeros 2cos(πl/N) to the edges ±2 (for x⁴ this is J²−2, the matrix of the second proof of Theorem 8). It does not remove the obstruction: the folded matrix is a block matrix and the three-wave gap reappears as a gap of the folded problem at a noncritical energy. Not pursued further.
5. **Large deviations / gems (approach (ii)).** Breuer–Simon–Zeitouni's abstract sum rule with Yan's algebraic representative gives the coefficient polynomials on the circle; the sextic coefficient of a mixed resonance is a value of the weight at a three-wave point (Yan 2026, Lemma 4.1). This is the same mechanism as 2, seen through the sum rule instead of the gaps. Used only as a cross-check; the proof below does not need it.

## Decision

Main result: **the natural conjecture is false for multiplicity 6** (explicit J with Lukic's conditions and Λ_A(J) = ∞; explicit J′ with Λ_A(J′) < ∞ that violates them), with an elementary proof from Theorem 6 and an exact 4×4 computation; also a new counterexample to Lukic's conjecture on the circle, in the necessity direction. Then the right statement: Lukic's decomposition plus the multi-wave normal-form corrections, with the exact rule for when corrections are needed (they are not needed when all interior multiplicities are ≤ 4, nor for zeros only at 0, ±1, ±2 at third order).

## Second part (04:45–05:15 PT)

6. **Exact third-order gap formula.** A mean-one Floquet normal form of the periodic Szegő transfer matrices, expanded to third order, gives the gap of the image J at 2cos θ_h as 8 sin θ_h|a_h − 𝒯_h(a)| + O(A²|a_h| + A⁵), with exactly the coefficient of 𝒩_3 (so the numerically found normal form is proved). SURVIVES: Lemma 3 of the report.
7. **The corrected criterion for bounded variation modulo a period.** Lemma 3 and Theorem 6 of the sheet turn Λ_A < ∞ into summability conditions on the local Fourier coefficients; finite-difference filters and a discrete Gagliardo–Nirenberg inequality translate them into the decomposition with 𝒩_3. Works for all multiplicities m_k ≤ 3 (interior ≤ 6, ±2 ≤ 2). SURVIVES: Theorem 3. Consequences: the natural criterion is right for interior multiplicity ≤ 4 with A(±2) ≠ 0 in this class, and wrong in both directions at every rational point for multiplicity 6 (Corollary 2).

## What is left open

The corrected criterion for general J (only the class of bounded variation modulo a period is proved); even for multiplicities ≤ 4 at general points it needs a positivity argument like the two proofs of Theorem 8. Multiplicities > 6: normal forms beyond third order.
