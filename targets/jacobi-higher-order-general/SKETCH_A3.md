Curated by Paata Ivanisvili

# Sketch for the third result (A3), target jacobi-higher-order-general, problem N149, constructor A

22 December 2026, 09:20–12:00 PT. Question of this part: what is left of N149 after `constructor_A.md` and `constructor_A2.md`: zeros of A of multiplicity ≥ 6 in (−2,2), zeros at ±2.

1. **No finite local condition for multiplicity 6 (opposite direction).** Not found, and not expected: the leading energy of slow waves at such a zero looks like D times the sixth energy H_6 of the defocusing nonlinear Schrödinger equation, which is coercive (proved: Lemma 4 of `constructor_A3.md`); numerically the scaling limit with the cubic correction agrees with 2D H_6 up to 0.03% in one example. So a corrected local condition should exist. This is a guess, not a proof in either direction.
2. **All J, one zero of multiplicity 6.** The energy must be expanded to the order of H_6. Open steps: the form of degree 6 near the critical points to order 2 in derivatives; an exact minimization over the non-critical part with coefficients depending on the waves; that the terms of lower weight vanish; on the line, smallness of the gradient to degree 4 near the frequencies 0, π. Not finished; no claim.
3. **Zeros at ±2.** Not attacked: the part of dj near the edges is then not controlled by the quadratic form.
4. **A priori ℓ⁶ (worked).** If the coefficients are in ℓ⁶, every term of degree ≥ 6 is bounded, and the quartic form is harmless except for ∫|z|⁴ at the critical points of multiplicity 1. This gives Theorems E (circle, all multiplicities) and F (line, A(±2) ≠ 0, all multiplicities). ℓ⁶ is the threshold: Theorem 10 of the sheet gives a counterexample to Lukic's condition in ⋂_{p>6}ℓ^p.
