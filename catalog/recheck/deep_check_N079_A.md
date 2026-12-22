Curated by Paata Ivanisvili

# N079: complete reading of the preprint on the range of Gaussian Taylor series

22 December 2026, morning (PT). Paper: A. Nishry, E. Paquette, *The image of random analytic functions: coverage of the complex plane via branching processes*, arXiv:2403.19380v2 (23 May 2024, 34 pp.), unrefereed. On 22 December 2026 v2 was the latest version; the publication list of E. Paquette still calls it a preprint; I found no withdrawal, erratum or critique.

## Verdict: Theorem 1.4 is CORRECT. The proof has several slips in print; each has a short repair (below).

I read all sections and the appendix and redid the estimates, including the three places that `second_check_N079.md` says it did not redo (Lemma 4.4, the optional stopping in Lemma 4.7, the bounds of H_s and B in Lemma 5.3). I opened `second_check_N079.md` only after I had finished; of the older files I had seen the heads. So the proof has now been read twice: once completely, once without redoing every constant. `C.md` is a comparison of statements only.

**Theorem 1.4.** Let a_n = n^{−1/2}(log(n+1))^{−β} ω(log(n+1)) with β ∈ [1/2, 1] and ω slowly varying, and let ζ_n be independent standard complex Gaussians. If F(z) = Σ ζ_n a_n zⁿ is unbounded in the disc, then F(𝔻) = ℂ almost surely. For this class the conditions (1.1) of the source are Σ m^{−2β}ω²(m) < ∞ and Σ m^{−β}ω(m) = ∞, and they imply that F is unbounded.

## Steps

| Place | Result |
|---|---|
| Section 2 (dense image, Theorem 1.1) | correct after repair 1 |
| Lemma 3.1 (the better of two weakly correlated normals) | correct: the mean gains 1/4 for \|u\| ≥ 7; the centred variable is sub-Gaussian uniformly in u |
| Lemmas 3.2, 3.3 | quoted; standard |
| Lemma 4.4 | correct for blocks k ≥ 2: E\|ρ_k\|² ≤ C/L; Hölder constants have ψ₂ norm ≤ C_α η s_k; for k = 1 see repair 2 |
| Lemma 4.5 (supermartingale) | correct |
| Lemma 4.6 | correct; needs β > 1/2 and is used only for β ≥ 1 − γ/4 |
| Lemma 4.7 | correct; for β < 1 − γ/4 it uses only L_{j,n} ≥ c n^{1−β}ω(n) and V ≤ V_{0,∞}, so β = 1/2 is covered |
| Lemmas 4.8–4.10, Proposition 4.2 | correct after repairs 3 and 4 |
| Lemmas 5.1, 5.2, displays (20)–(23) | correct; for β = 1/2 the size of Σ_c in (21) is only a lower bound, and only the lower bound and Σ_c = O(1) are used |
| Lemma 5.3, Proposition 5.4 | correct after repair 5 |
| Section 6, β < 1 | correct |
| Section 6, β = 1 (Proposition 6.2) | correct after repair 6 |
| Lemma A.1 | correct (the i.i.d. variables are r_k^{−2}(τ_k − τ_{k−1}), not r_k^{−1}(…)) |

## Slips and repairs

1. **Proof of Theorem 1.1, display (8).** With λ_j = 1 − N_j^{−1}2^{−j} the last block (ℓ = j) is not controlled, since its derivative is bounded by N_{j+1}, not by N_j. Take λ_j = 1 − N_{j+1}^{−1}2^{−j}. (Theorem 1.4 does not use Section 2.)
2. **Lemma 4.4(1) for k = 1.** The first block has bounded variance as L → ∞, so E\|ρ_1\| need not be small. Make no choice in the first step; this adds a bounded term to D_{0,n}, while L_{0,n} → ∞.
3. **Constants.** Proposition 4.2 says L_{m,n} ≥ 2\|u\|, Lemma 4.7 needs 4\|u\|; in Section 6 replace the fractions 1/6 by 1/12. The bounds exp(−c min{…}) need a constant factor in front; they are used only for large exponents. In the windows a factor 2π is missing (take α ≥ 7). In (12) the sign is reversed: the step should go towards u − H_k.
4. **Lemma 4.9.** The variables Δ_ℓ(A_ℓ, α) are not independent. Bound each by the maximum over the two candidates A_{ℓ−1} and A_{ℓ−1} + t_ℓ; these maxima are independent.
5. **Lemma 5.3 and Proposition 5.4.** The exponents for B do not close as printed, but B is not random given F_h, and directly B ≤ ε_b^{−2} E ρ²_max ≤ C k_h^{−4Λ−2R−2}, which is enough for the stated k_s. In Proposition 5.4 add the event sup\|F_h′\| ≤ Σ_{c′}/4 to the good event of F_h; it fails with negligible probability.
6. **Display (24) is false as printed.** For k = j the left side is s(mʲ)^{1−γ}, about m^{1−γ} times s(m^{j+1})^{1−γ}. The right side should be 2 s(mʲ)^{1−γ}. Then the constant 12 in Proposition 6.2(2) and in (27) becomes a constant that depends on m. As m is fixed, the final condition "≤ (mʲ)^{−3/4} for large j" still holds. The constants do not grow with j, because the error of step j is put into the next target w_{j+1,q}.

## Does it answer the question?

Yes for the class above, which is the natural meaning of "decaying regularly"; the source does not define the term. Not covered: regular-looking sequences outside the class, for example k^{−1/2}(log k)^{−3/4}(2 + sin log log k); general sequences (Kahane's question); Rademacher coefficients.
