Curated by Paata Ivanisvili

# Second check of the optional improvements O1–O3 (`AUDIT_paper_v4_1.md`, Section 6)

22 December 2026, 06:21–06:35 PT. The files are `code_audit1_v4/optional_1.diff`, `optional_2.diff` and `optional_3.diff`. The second check was made by the author of `AUDIT_paper_v4_2.md`, line by line, with his own derivation of each step. The first check is by the author of the proposals.

| Item | Content | Verdict |
|---|---|---|
| O1 | Remark 12.1(c) without the quoted theorem and without a near block | VALID; used, with one addition (below) |
| O2 | the bound for the head {N − ⌊(3/2)^j⌋} when \|F\| > ¾ | VALID; used, with two small changes of wording |
| O3 | Corollary H.1 for every set of positive measure | VALID; used |

## O1, Remark 12.1(c)
- *s(x) = min(x, max(2K−x, 0)).* For x ≥ 0, s is 1-Lipschitz, s(x) ≤ x, and s(x) = 0 exactly if x = 0 or x ≥ 2K. Also x + ½s(x) ≤ max(x, 2K): for x ≤ K it is 3x/2 ≤ 2K, for K ≤ x ≤ 2K it is K + x/2 ≤ 2K.
- *Choice of P_j.* f_{j−1} is a positive trigonometric polynomial, so min f_{j−1} > 0, and s(f_{j−1}) is continuous and real; P_j exists by the Weierstrass theorem.
- *Bounds for f_j.* |P_j cos| ≤ ½s(f_{j−1}) + ¼min f_{j−1} ≤ ¾f_{j−1}, so f_j ≥ ¼f_{j−1} > 0. Also f_j ≤ max(f_{j−1}, 2K) + 4^{−j}. With f_0 = 1 ≤ 2K this gives f_j ≤ 2K + Σ_{i≤j}4^{−i} by induction.
- *Spectra.* P_jcos(2πN_jt) has its frequencies in ±B_j. The blocks B_j are disjoint and do not contain 0, because N_j > d_j and max B_{j−1} ≤ η min B_j. So 1 and the summands are orthogonal, Σ‖P_i cos‖² ≤ sup‖f_j‖² ≤ (2K+1)², and f_j → f in L²(𝕋) with 0 ≤ f ≤ 2K+1 and f̂(0) = 1.
- *Limit.* P_j² has degree ≤ 2d_j < 2N_j, so ‖P_jcos‖² = ½‖P_j‖², and ‖P_j‖ → 0. Then ½s(f_{j−1}) → 0 in L²(𝕋), and by the Lipschitz bound s(f) = 0 almost everywhere. So f ∈ {0} ∪ [2K, ∞), and since ∫f = 1, |{f = 0}| ≥ 1 − 1/(2K) ≥ ν if 2K(1−ν) ≥ 1.
- *Consequence.* The negative frequencies of f lie in −(B_1 ∪ B_2 ∪ …). Truncate f/‖f‖₂ after n blocks as in the proof of Corollary H.1 for large sets, with N = max B_n. This gives h ∈ H², ‖h‖ ≤ 1, ∫_F|h|² ≤ ‖T_n‖² → 0 and ĥ(N) = 1/‖f‖₂ > 0, with the head in B_1, …, B_n. So no function G exists. (‖f‖₂ ≥ ∫f = 1.)

*Addition (from `AUDIT_paper_v4_2.md`, F2).* Without a condition on the lengths the statement is trivial: take f = χ_{𝕋∖F} and one block [1, s], s → ∞. So the condition #B_i ≤ ω(min B_i) is added, with ω → ∞ as slowly as one likes. The proof still works, because N_j is chosen after d_j = deg P_j, so N_j can be taken so large that also #B_j = 2d_j + 1 ≤ ω(min B_j). The reference is now to the proof of Corollary H.1 for large sets (because of O3).

## O2, the head {N − ⌊(3/2)^j⌋} for |F| > ¾
- *Denominators.* p_i = k_i − k_{i−1} − 1 ≥ k_{i−3} for i ≥ 6: directly for i = 6, 7, 8, 9 (3 ≥ 3, 5 ≥ 5, 7 ≥ 7, 12 ≥ 11). For i ≥ 10, k_i − k_{i−1} > (3/2)^i − (3/2)^{i−1} − 1 = (9/8)x − 1 > x + 1 with x = (3/2)^{i−3} > 16. Checked exactly for i ≤ 2000. Moreover p_4 = p_5 = 1 and p_1 = p_2 = p_3 = 0.
- *Product.* Let n ≥ 6. The denominators are at least Γ(k_1)²Γ(k_3)⋯Γ(k_{n−3}), so the product is at most Γ(k_2)/Γ(k_1) times Γ(k_{n−2})Γ(k_{n−1})Γ(k_n) ≤ (Γ(2)/Γ(1))ρ^{−3(1−ν)}. For n ≤ 5 the same bound follows directly, because Γ(2)/Γ(1) ≥ 1.
- *Γ(2)/Γ(1).* ψ = exp(2ℓΣc_mz^m) with ℓ = log(1/ρ), c_m = ∫_Fζ̄^m and |c_m| ≤ sin(πν)/π. So |ψ̂(1)| ≤ 2ℓ/π, and |ψ̂(2)| ≤ 2ℓ/π + ½|ψ̂(1)|² ≤ (3ℓ/π)Γ(1), because |ψ̂(1)| ≤ Γ(1). Hence Γ(2) ≤ (1 + ℓ)Γ(1).
- *Conclusion.* |ĥ(N)| ≤ √2(1 + ℓ)ρ^{4ν−3}, and (1 + ℓ)ρ^{4ν−3} ≤ C_ν ρ^{(4ν−3)/2} for ν > ¾. Correct.
- *Test.* In 400 random models (1–8 heads, 1–5 arcs, ρ ≥ e^{−9}) the exact value μ_J of Remark 11.3 is at most 0.70 of (1 + ℓ)ρ^{−3(1−ν)}, and Γ(2)/Γ(1) ≤ 0.78(1 + ℓ).
- *Wording changed in the merge:* after the insertion, "For the lacunary head … it gives" referred to the wrong result; now "Theorem H gives". The assumption |F| = ν is mentioned.

## O3, Corollary H.1 for every set of positive measure
The statement is Proposition 11.6 of the audited draft. Both paper audits found its proof correct. There is also an independent proof with another method, Theorem U in `targets/semi-one-sided-4/audit_hostile_A.md`, Section 5, which I checked step by step. O3 only moves the statement to the introduction. The short proof for |F| > R/(R+1) stays in Section 11.2; the general proof is in Section 11.3. All references to Proposition 11.6 were replaced. The abstract sentence on the circle was adjusted, because the bound of Theorem H alone gives the corollary only for large sets.
