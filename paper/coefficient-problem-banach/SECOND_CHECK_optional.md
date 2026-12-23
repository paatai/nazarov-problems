Curated by Paata Ivanisvili

# Check of the optional additions (22 December 2026, 05:35 PT)

The checker is the author of paper audit 2 and of the merge. He did not write the two additions of paper audit 1.

| Addition | Checked | In the final version? |
|---|---|---|
| A1, optional 2, `code_audit1/optional_ball_remark.diff` (the other half of Ball's guess) | complete, correct | **yes**, Remark 3.1, shortened |
| A1, optional 1, `code_audit1/optional_one_element.diff` (one element for all levels) | complete, correct | **no**: the task of the merge names only the other addition. It can be used in a later version |
| A2, Section 5, `code_audit2/optional_shifts.diff` (Theorem 6 with arbitrary shifts) | no; its only reader is its author | **no** |
| A2, Section 6 (with shifts, a loss in one stage cannot be avoided) | no; its only reader is its author | **no** |

## 1. The other half of Ball's guess (Remark 3.1)

*Changes of the text.* The proof by disjoint blocks in the first part is replaced by the Schur property, which is proved below. The exponent of the cotype is called r, because q is the constant in Corollary 4. The restriction to real scalars is needed only in the second part and now stands there.

**First part.** Y is the ℓ¹-sum of the spaces ℓ^∞_n, n ≥ 1.
- *No finite cotype:* Y contains ℓ^∞_n isometrically for every n.
- *Schur property.* Let y_j → 0 weakly and suppose ‖y_j‖ ≥ δ > 0 for all j (pass to a subsequence). For every N the projection P_N y_j onto the first N components tends to 0 weakly in a finite-dimensional space, hence in norm. So one can choose j₁ < j₂ < … and N₀ = 0 < N₁ < N₂ < … such that the part of y_{j_i} outside the components with numbers in I_i = (N_{i−1}, N_i] has norm at most δ/4. In an ℓ¹-sum the norms of the two parts add, so the part in I_i has norm at least 3δ/4. For every n in I_i let φ_n be a functional of norm at most 1 on ℓ^∞_n that norms the n-th component of y_{j_i}. Then φ = (φ_n) is a functional on Y of norm at most 1, and |φ(y_{j_i})| ≥ 3δ/4 − δ/4 = δ/2 for all i. This contradicts the weak convergence.
- *(1.6) implies weak convergence.* For finitely supported (c_j) with Σ|c_j|² ≤ 1 we have |Σc_jy*(y_j)| ≤ M‖y*‖. The supremum over (c_j) is Σ|y*(y_j)|² ≤ M²‖y*‖². So y*(y_j) → 0.
- *Conclusion.* An infinite sequence with (1.6) tends to 0 in norm and cannot consist of unit vectors. So the property in the question, read for each infinite sequence separately, holds for Y trivially. For a finite sequence without a bound for ‖y*‖ it is trivial in every space.

**Second part.** Real scalars; the hypothesis is the property with one constant C for all finite families with M = 2.
- If Y fails to have cotype r for some r > 2, then Y has infinite dimension, and p = inf{s : Y has cotype s} lies in [r, ∞], because cotype s implies cotype s′ for s′ > s. So p > 2.
- Theorem of Maurey and Pisier (Studia Math. 58 (1976), 45–90; the text was opened): by Théorème 1.1 the injection ℓ^p → ℓ^∞ is "finiment factorisable" in Y for this p. By Définition 0.4 this means: for all n and δ ∈ (0,1) there are x₁,…,x_n in Y with (1−δ)max|c_j| ≤ ‖Σc_jx_j‖ ≤ ‖c‖_p for all real c_j. So 1−δ ≤ ‖x_j‖ ≤ 1. For δ = ½ the unit vectors y_j = x_j/‖x_j‖ satisfy ‖Σc_jy_j‖ ≤ 2‖c‖_p ≤ 2‖c‖_2, since p ≥ 2. (Krivine's theorem is not needed.)
- For w_j = n^(−1/2) the hypothesis gives y* with ‖y*‖ ≤ C and |y*(y_j)| ≥ n^(−1/2). With the signs ε_j of y*(y_j): n^(1/2) ≤ Σ|y*(y_j)| = y*(Σε_jy_j) ≤ C·2n^(1/p) (for p = ∞: 2C). Since p > 2, this is false for large n.

*Correct.* The remark claims no more than this: it does not say that cotype 2 follows. The reference is now "Theorem 1.1" of [14]. The bibliographic data of [14] agree with Crossref (10.4064/sm-58-1-45-90) and zbMATH. Both facts are elementary; the paper does not call them new.

## 2. One element for all levels (not in the final version)

Statement (Proposition 2.6 of the diff): there are C₄ and κ₁ > 0 that depend only on c and γ such that for all Σa_j² ≤ 1 and all z_j one F with ‖F‖ ≤ C₄ satisfies Σ{a_j² : |z_j+x_j(F)| < λa_j} ≤ C₄exp(−2κ₁λ^(−2/γ)) for 0 < λ ≤ 1, and Σa_j²exp(κ₁(a_j/|z_j+x_j(F)|)^(2/γ)) ≤ C₄ + e^(κ₁).

*Check.*
- a_j′ = e^(−1/2)a_j, u_j(H) = ½e^(−1/2)z_j + x_j(H), G = lim F_n, F = 2e^(1/2)G. Then z_j + x_j(F) = 2e^(1/2)u_j(G) and ‖F‖ ≤ 2e^(1/2)C₂.
- If |z_j+x_j(F)| < R^(−n)a_j, then |u_j(G)| < ½R^(−n)a_j′. So |u_j(F_n)| < R^(−n)a_j′, or |x_j(G−F_n)| > ½R^(−n)a_j′.
- The first set has mass (for a_j′) at most ρ_n, by (2.3). For the second one: Σa_j′² ≤ 4R^(2n)Σ|x_j(G−F_n)|² ≤ 4R^(2n)‖G−F_n‖² ≤ 4C₂²ρ_n^(2−θ), by (1.1) and (2.5). Since 2−θ < 1 and ρ_n < 1, we have ρ_n ≤ ρ_n^(2−θ). The sum for a_j² is e times larger: at most e(1+4C₂²)ρ_n^(2−θ).
- For R^(−n−1) < λ ≤ R^(−n): R^n ≤ θ^(nγ/2) by (2.6), and R^n > 1/(Rλ), so θ^n ≥ (Rλ)^(−2/γ). This gives the first inequality with 2κ₁ = (2−θ)R^(−2/γ).
- λ → 0 shows z_j + x_j(F) ≠ 0 if a_j > 0. With t_j = (a_j/|z_j+x_j(F)|)^(2/γ) the mass of {t_j > τ} is at most C₄e^(−2κ₁τ) for τ ≥ 1, and integration gives the second inequality.
- *Remark 2.7 of the diff:* in Lemma 2.2 the numbers b_j are proportional to α_j, and α_j is proportional to a_j. So for a given (a_j) only sup_f Σ_{j∈B}a_j|x_j(f)|/‖f‖ ≥ c′(Σ_{j∈B}a_j²)^(1/2), B finite, is used. Right.
- *Remark 2.8 of the diff:* A_j² = ½max(a_j², q_j) has ΣA_j² ≤ 1 and q_j ≤ 2A_j²; κ₂a_j^(2/γ) ≤ κ₁A_j^(2/γ) with κ₂ = 2^(−1/γ)κ₁. So Σq_jφ_j(F) ≤ 2(C₄+e^(κ₁)) for some F, for every probability vector (q_j). For finite J the convex hull of the vectors (φ_j(F))_j meets {v : v_j ≤ C₅ for all j}; otherwise a separating functional, which has nonnegative coefficients, gives a (q_j) with Σq_jφ_j(F) ≥ C₅ for all F. Chebyshev's inequality gives the bound for ν. Right.
- *Quotation of arXiv:2606.02567, Theorem 1:* unit vectors in a real Hilbert space, p_j > 0, Σp_j = 1, a unit vector u with Σp_j²⟨v_j,u⟩^(−2) ≤ 1. With p_j = a_j² this is the inequality in the diff. Right.

*Correct.* It contains Theorem 1(a) and, for the levels that it treats, the second bound of Theorem 2 with one F.
