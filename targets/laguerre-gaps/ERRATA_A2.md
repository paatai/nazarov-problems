Curated by Paata Ivanisvili

# Errata to constructor_A2.md (laguerre-gaps)

Written by the recorder, Tuesday 22 December 2026, 15:33 PT, from `audit_hostile_A2.md` (Section 2), `blind_reconstruction_A2.md` and the third reading. `constructor_A2.md` (md5 87b4bc9e371249798c66dcccaacbd4da) is not changed. Theorem 4, Corollary 5, Proposition 6, Theorem 7, Proposition 9 and their proofs are correct.

## F1. The criterion with single distances is withdrawn: condition (1.2) is false
For every β ∈ (0,½], every C ∈ [1,1/β) and every C′ ≥ 0 there are E with |E| = β, integers k > m ≥ 1 and 0 ≤ s ≤ t such that for μ̄ = β^{−1}χ_Edm and J = {0,…,k−1}∖{k−m}
  dist_s(C_k, span C_J) > e^{C′+(C−1)(t−s)} dist_t(C_k, span C_J).
Proof: `audit_hostile_A2.md`, Section 3, Proposition N (explicit example; written by the auditor, read a second time by the recorder, who is the same person; no second reader yet). Read `constructor_A2.md` with these changes:
1. *Title and status paragraph:* delete "and a criterion with single distances" and the sentence "It holds, for example, if along every ray of measures the distance of one vector C_k … in this condition."
2. *Corollary 8:* only the first condition, on 𝒫, remains. The second part ("In particular this holds if …") is a correct implication with a false hypothesis.
3. *Remarks 1 and 2:* "any improvement of the trivial slope 1/β … is enough" is true for 𝒫 only. What is said there about (1.2) is empty.
4. *Ledger:* for (1.2) and C < 1/β read [false] instead of [open].
5. *Section 5.2, last two sentences:* wrong. In a time ℓ, log dist can drop by (Γ′−1)ℓ−O(1) for every Γ′ < 1/β and all large ℓ. The searches there (few atoms, small k) cannot see this.
6. *Section 5.3:* the supremum of G_ii over all measures, times and sets is infinite, by the same example.
7. *Section 5.5, last sentence:* for I = {m} condition (1.2) is false, not only unproved.

For one atom (1.2) is true with C = 1, C′ = 0 (Section 5.1; Theorem 1 of part A). The same claim is corrected in `SKETCH.md` (items 10, 11) and `READY_A2.txt`. The sheet N134 and the papers never contained it.

## F2. Credit: R. Zhang, *Optimal extrapolation bounds for sparse Fourier sums*, arXiv:2607.10501
*His* (Theorem 3.1 of version 1; Theorem A.1 of version 2, 13 October 2026): for F(u) = Σ_{j≤k}v_je^{iλ_ju} with arbitrary real λ_j, α > 0 and r ≥ 0,
  |F(−r)|² ≤ α Σ_{m<k}L_m(−αr)² ∫_0^∞|F(u)|²e^{−αu}du;
version 2, Lemma A.6: this is sharp for every k, α and r.
*Not his:* statements on sums of Laguerre polynomials. Theorem 4 is the analogue for them: again the constant for the value at the end point is the number of terms, whatever the gaps are, and Laguerre polynomials at negative arguments are the majorants. The proofs are different: his uses the Takenaka–Malmquist functions, ours Theorem 1 of part A and a differential equation in the end point.

## H. Remarks from the blind reconstruction and the third reading
- **H1 (Theorem 7, improvement).** The bound holds for every ε > 0 and without the factor (n+1)^{1/2} (blind reconstruction, Section 4, Remarks 1, 2). It also follows from the proof in `constructor_A2.md`, because Y(M) = Σρ^{2i}|α_i(M)|² ≥ ρ^{2n}cost². The sheet has this form.
- **H2 (Proposition 9 is a reformulation, not a new way to N134).** Condition (1.3) for t = 0 alone gives cost_{Mμ̄}(K) ≤ ce^B·e^{B|K|+AM} (blind reconstruction, Section 5, Remark 2). Conversely, if cost_{Mμ̄}(K) ≤ c_0e^{B|K|+AM} for all K, then ‖g‖ ≤ √n c_0e^{Bn+AM}‖T_Mg‖ for every polynomial g = Σ_{i≤n}g_iz^{m_i}: apply the bound to the backward shifts S*^{m_j}g, which commute with T_M and have the constant term g_j. So (1.3) contains the inequality that has to be proved. `audit_hostile_A2.md` missed this.
- **H3 (scope of the checks).** The blind reader had Corollary 5 only for equal atoms (|w| = 1, c = 0). The version with Poisson kernels and an added constant was checked by the audit only; it is not on the sheet.
