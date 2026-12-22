Curated by Paata Ivanisvili

# Second check of the optional remark of paper audit 1 (`code_audit1/optional.diff`)

22 December 2026, 08:25 PT. **Result: complete and correct. It is not in the final version**, because the merging rules admit new results only on request. `optional_on_final.diff` applies to the final `main.tex` (`patch -p1`; 25 pages, no warnings).

**The remark (4.2, slow oscillation).** Let ρ be bounded, radial, with compact support and ρ(ξ) = 2 + cos log(1 + log(1/|ξ|)) for 0 < |ξ| ≤ ½. Then B(R) is bounded, and R^{−m}Var N_R does not converge at the levels with c_⋆(ℓ) ≠ 0; these levels have positive measure for both counts. For m = 2 the fields satisfy all hypotheses of [BMM22, Conjecture 2.21]. So this conjecture needs a condition on the density at the origin, even for bounded densities with compact support.

**Check, step by step.**
1. B(R) is bounded by (1.2), because ρ is bounded with compact support. So Theorem 2(a) applies.
2. R^{−m}V_R = W_R(0) = R^m∫κ₁(Rξ)²ρ(ξ)dξ = ∫κ₁(ζ)²ρ(ζ/R)dζ. For fixed ζ ≠ 0 the quotient (1 + log(R/|ζ|))/(1 + log R) tends to 1, so its logarithm tends to 0. Since κ₁² is integrable and ρ is bounded, dominated convergence gives (2π)^m|W|(2 + cos log(1 + log R)) + o(1). This has the limit points (2π)^m|W| and 3(2π)^m|W|.
3. By Theorem 2(a) R^{−m}Var N_R = c²R^{−m}V_R + σ_o²|W| + o(1), which does not converge if c ≠ 0.
4. The function h with the Fourier transform χ(|ξ|), supported near |ξ| = ¼, is in 𝓗, because ρ ≥ 1 there. It is radial with h(0) > 0. The Fourier transform of the sphere is negative at some radius, hence h is negative on a sphere if the support of χ is short enough. The argument with the Cameron–Martin theorem is the one in the proof of Corollary 6. So ν_⋆(0) > 0, and by (4.1) c_⋆ is not 0 almost everywhere on (0,∞).
5. Hypotheses of the conjecture (compared with the source): Assumption 2.1 (smooth isotropic field, derivatives of the covariance tend to 0 by the lemma of Riemann and Lebesgue, non-degenerate because the support of μ contains an open set; variance 1 after multiplication by a constant), Assumption 2.5 (ρ ≥ 1 near 0), Assumption 2.6 (Remark 7.3). The conjecture claims convergence at every level.

At the nodal level c_LS(0) = 0, so nothing changes there: for these fields the conjecture holds at ℓ = 0 for level sets.

Numerical check of step 2 for the unit disc in the plane, R from 10³ to 10^{1000}: `check_slow.py`, `check_slow.txt` (evidence only).

**Opinion.** The remark is short and proves the sentence in Section 1.3 that ρ can oscillate slowly between two positive numbers, for which the paper gives no example. Together with Remark 6.3 it shows two different reasons why the conjecture needs more hypotheses. It would be a good addition.
