Curated by Paata Ivanisvili

# Problem 5 of Busemann and Petty in dimensions @@LIST@@ (problem N112), part A4

Constructor A, target `busemann-petty-5-linear`. Tuesday 22 December 2026, 15:08–@@TIME@@ PT. Continuation of `constructor_A3.md` (n = 5, 7, 8, frozen). All notation, Lemma 1, Propositions 2 and 3 and the conditions (S), (P), (P″) are those of A3, where they are proved for every n ≥ 3.

**Status: PROVED WITH COMPUTER ASSISTANCE (interval arithmetic) for n ∈ {@@SET@@}. The proof is the one of A3; new are the numbers and one sharper test for the high degrees (Section 1). Not yet audited. Section 3 is numerical evidence and heuristics, nothing there is claimed as proved.**

> **Theorem 1″.** Let n ∈ {@@SET@@}, and let K = −K ⊂ ℝⁿ be a convex body such that h_K(u)·|K∩u^⊥| does not depend on u ∈ S^{n−1}. Then K is an ellipsoid.

---

# 1. The verification

The programme `code_A4/verify4.cpp` is `code_A3/verify3.cpp` with two changes.

(a) *The choice of θ, θ₂ in (P).* One more candidate is tried in each box (θ = 0, θ₂ > 0, where K_s > 0). Any choice is allowed by (P), so this does not concern the proof.

(b) *The degrees l > L in (S).* Write M_l = A_l+λ_lB_l, A_l = T⁰+ν_l(eσᵀ+σeᵀ)+ην_l²eeᵀ, B_l = T¹+ν_l(eτᵀ+τeᵀ)−Zν_l²eeᵀ. For even l > L we have |ν_l| ≤ |ν_L| and λ_l ≥ λ_L. The programme replaces ν_l, ν_l² by the intervals [−|ν_L|,|ν_L|], [0,ν_L²] and checks that B_l and A_l+λ_LB_l are positive definite. Then M_l = (A_l+λ_LB_l)+(λ_l−λ_L)B_l is positive definite. L is the first of the numbers 64, 128, … for which this succeeds; the degrees l ≤ L are checked one by one.

The covering of the parameters (c,v₀,w) is checked with the unchanged programme `code_A2/check_cover.py`.

# 2. Result

@@TABLE@@

So in these dimensions a solution in the normalization of A2, Section 1, is the unit ball, and Theorem 1″ follows. ∎

*Commands, in `code_A4/`:* `g++ -O2 -frounding-math -ffp-contract=off -o verify4 verify4.cpp; ./verify4 < certs_nN.txt > verify_nN.txt; python3 ../code_A2/check_cover.py verify_nN.txt > cover_nN.txt`. The certificates of A3 (n = 5, 7, 8) pass verify4 as well.

*Independent checks (floating point, evidence only)*, `code_A3/check3.py`, as in A3, Section 5: @@CHECKS@@

# 3. Where the method stops, and the question of one certificate for all n (evidence, not proved)

@@SECTION3@@
