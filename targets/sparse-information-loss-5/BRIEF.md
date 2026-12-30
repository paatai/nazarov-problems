Curated by Paata Ivanisvili

# N028: what is still missing (m-linear sparse operators with weights on all functions)

Source: Lerner–Nazarov, *Intuitive dyadic calculus: the basics*, Section 14 ([LN], arXiv:1508.05639): how much information is lost when m-linear Calderón–Zygmund operators are replaced by the sparse operators A_{𝒮,m}? The sheet `problems/N028-*/problem.tex` answers this for the whole class, for m = 1 (one weight: exact powers; two weights), and for m ≥ 2 if some functions carry no weight. The status panel of 29 December 2026 (`catalog/recheck/panel_10.md`, `panel_11.md`, `panel_12.md`, parts on N028) keeps the half disk because the case in which **all m functions carry weights** has no exact answer. This is the natural case for m ≥ 2 (multiple weights of Lerner, Ombrosi, Pérez, Torres, Trujillo-González).

## The three open questions
Notation of `targets/sparse-information-loss-4/constructor_A.md` (called [SL4]): R_j^{(i)}, 1 ≤ i ≤ m, 1 ≤ j ≤ n, are the components of the m-linear Riesz transforms; for a family 𝒯 of operators N_𝒯 is the largest norm.

* **(M1)** One weight w ∈ A_{mp} for all functions, norms L^{mp}(w)×…×L^{mp}(w) → L^p(w), family R_1^{(1)},…,R_1^{(m)}, n ≥ 2, m ≥ 2. Let γ be the infimum of the exponents with ‖A_{𝒮,m}‖ ≤ C[w]_{A_{mp}}^γN. [SL4, Theorem 3]: 1/((m+1)p−1) ≤ γ ≤ 1/(mp−1). Find γ (p = 2 first: between 1/(2m+1) and 1/(2m−1)). For m = 1 and families with the Janson–Uchiyama property and common zeros of measure 0 the exponent is 1/3 for p = 2, which is the lower value for m = 1.
* **(M2)** The same with all components R_j^{(i)} together (also n = 1, where the kernels are (x−y_i)|(x−y_1,…,x−y_m)|^{−m−1}). They have no common zero (u,…,u). Is anything lost, and with which power? Known only: γ ≤ 1/(mp−1). Unchecked sketch: on the line all R^{(i)}(σ,…,σ) are the same function; put peaks of w at zeros of it; this should give [w]_{A_{2m}} ≈ N^{2m}, max‖R^{(i)}‖ ≲ N^m, ‖A_{𝒮,m}‖ ≳ N^{m+1/2}, so γ ≥ 1/(4m) for p = 2 (for m = 1 the exact 1/4 of the Hilbert transform).
* **(M3)** Different weights: 1/p = Σ1/p_i, v = Πw_i^{p/p_i}, σ_i = w_i^{1−p_i′}, [w⃗] = sup_Q⟨v⟩_QΠ⟨σ_i⟩_Q^{p/p_i′}, norms Π L^{p_i}(w_i) → L^p(v). With which power of [w⃗] is ‖A_{𝒮,m}‖ bounded by the largest norm of the family (M1) or (M2)? Is it the same power as for equal weights?

Also of interest: the same questions with powers of the norm N instead of powers of the characteristic (‖A_{𝒮,m}‖ ≤ CN^β).

What the readers of the panel would accept as a full answer: the exact exponent for all m ≥ 2 for one of the two natural families in the one-weight case (reader 11), (M1) and (M2) for one weight and for different weights (reader 12), (M3) up to an arbitrarily small loss in the exponent (reader 10). So the goal is: exact exponents for both families, for one weight and for different weights.

## Known facts
* Li, Moen, Sun (arXiv:1212.1054): ‖A_{𝒮,m}‖ ≤ C[w⃗]^{max(1,p_1′/p,…,p_m′/p)}, sharp; their examples (Section 4, m = 2) are also sharp for the Riesz transforms. So nothing is lost in the best power of the joint characteristic.
* m = 1: `targets/sparse-information-loss-2`, `sparse-information-loss-3` and the paper on N028 (`grep -l "N028" paper/*/STATUS.md`): the proofs for the exponents 1/4, 1/3, 1/2. The sheet, Section "Proofs", has a summary. The upper bounds use: a test with random signs (a square function bound, the Hardy space property of the family), "good" cubes (a fixed part of σ(P), or w(P), lies in P outside the smaller cubes of the family, or near P where a kernel does not vanish), principal cubes, and the mixed bound.
* [SL4, Section 5]: proof of the upper bound of (M1); the loss ‖M‖_{L^{mp}(w)} comes only from the test functions v_ε = Σε_R⟨f_2⟩_R1_{G_R}. A natural improvement: use v_ε = Σε_Rf_21_{G_R} (no loss, since the sets G_R are disjoint) for the cubes in which a fixed part of the mass of f_2 = σ lies in a set G_R, and treat the chains of cubes in which the mass of σ lies much deeper separately (one of the other operators sees the deep mass from the peaks of w, except in the direction of the common zero).
