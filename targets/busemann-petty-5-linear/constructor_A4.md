Curated by Paata Ivanisvili

# Problem 5 of Busemann and Petty in dimensions 9, 10 and 11 (problem N112), part A4

Constructor A, target `busemann-petty-5-linear`. Tuesday 22 December 2026, 15:08–15:36 PT. Continuation of `constructor_A3.md` (n = 5, 7, 8, frozen). All notation, Lemma 1, Propositions 2 and 3 and the conditions (S), (P), (P″) are those of A3, where they are proved for every n ≥ 3.

**Status: PROVED WITH COMPUTER ASSISTANCE (interval arithmetic) for n ∈ {9, 10, 11}. The proof is the one of A3; new are the numbers and one sharper test for the high degrees (Section 1). Not yet audited. Section 3 is numerical evidence and heuristics, nothing there is claimed as proved.**

> **Theorem 1″.** Let n ∈ {9, 10, 11}, and let K = −K ⊂ ℝⁿ be a convex body such that h_K(u)·|K∩u^⊥| does not depend on u ∈ S^{n−1}. Then K is an ellipsoid.

---

# 1. The verification

The programme `code_A4/verify4.cpp` is `code_A3/verify3.cpp` with two changes.

(a) *The choice of θ, θ₂ in (P).* One more candidate is tried in each box (θ = 0, θ₂ > 0, where K_s > 0). Any choice is allowed by (P), so this does not concern the proof.

(b) *The degrees l > L in (S).* Write M_l = A_l+λ_lB_l, A_l = T⁰+ν_l(eσᵀ+σeᵀ)+ην_l²eeᵀ, B_l = T¹+ν_l(eτᵀ+τeᵀ)−Zν_l²eeᵀ. For even l > L we have |ν_l| ≤ |ν_L| and λ_l ≥ λ_L. The programme replaces ν_l, ν_l² by the intervals [−|ν_L|,|ν_L|], [0,ν_L²] and checks that B_l and A_l+λ_LB_l are positive definite. Then M_l = (A_l+λ_LB_l)+(λ_l−λ_L)B_l is positive definite. L is the first of the numbers 64, 128, … for which this succeeds; the degrees l ≤ L are checked one by one.

The covering of the parameters (c,v₀,w) is checked with the unchanged programme `code_A2/check_cover.py`.

# 2. Result

| n | exponents a₀,…,a₃ | certificates | with c₁ = 1 | boxes | largest upper bound in (P) | cells of the (c,v₀,w)-region | of these empty by the rule of Descartes | bound for R/r and c |
|---|---|---|---|---|---|---|---|---|
| 9 | 8, 11, −7, 22 | 226 | 3, for 1 ≤ c ≤ 1.004 | 192830 | -7e-10 | 396316 | 178151 | 1.769493 |
| 10 | 9, 12, 5, 16 | 113 | 2, for 1 ≤ c ≤ 1.004 | 94613 | -1e-08 | 431748 | 216026 | 1.815932 |
| 11 | 10, 13, 5, 18 | 114 | 2, for 1 ≤ c ≤ 1.004 | 159430 | -1e-08 | 507982 | 260861 | 1.857171 |

For each n all certificates are verified and all cells are covered (`code_A4/verify_nN.txt`, `code_A4/cover_nN.txt`).

So in these dimensions a solution in the normalization of A2, Section 1, is the unit ball, and Theorem 1″ follows. ∎

*Commands, in `code_A4/`:* `g++ -O2 -frounding-math -ffp-contract=off -o verify4 verify4.cpp; ./verify4 < certs_nN.txt > verify_nN.txt; python3 ../code_A2/check_cover.py verify_nN.txt > cover_nN.txt`. The certificates of A3 (n = 5, 7, 8) pass verify4 as well.

*Independent checks (floating point, evidence only)*, `code_A3/check3.py`, as in A3, Section 5: for each n the smallest scaled eigenvalue in (S); the largest value of Ψ at random points; the largest value of Ψ/((ρ−1)²+(b−1)²+(c−1)²) for c₁ = 1; the smallest EΨ for six bodies that are not solutions. n = 9: 2.72e-09; -2.23e-06; -3.52e-02; 2.3e-07. n = 10: 8.86e-10; -1.05e-05; -6.71e-02; 2.5e-07. n = 11: 3.84e-09; -1.13e-05; -5.35e-02; 9.2e-08. The signs are as they must be.

# 3. Where the method stops, and the question of one certificate for all n (evidence, not proved)

**3.1. From which n on the search fails.** Final version of the search (exponents (n−1, n+2, ⌊n/2⌋, ⌊5n/3⌋), all inequalities of A3 including z ≤ R²/h²−1, sample points in the (c,v₀,w)-region):

| n | result of the semidefinite programme |
|---|---|
| ≤ 12 | solutions at all points tried (dimensions whose covering is complete are in the table of Section 2 and in A2, A3) |
| 13 | solutions at c ≈ 1.10; none at c ≈ 1.19, 1.32 (medium r), 1.52 (smallest r) |
| 14 | solutions at c = 1.02, 1.06, 1.10; none at c ≈ 1.19, 1.32 (medium r), 1.52 (smallest r) |
| 17 | solutions at c = 1.002, 1.005, 1.01, 1.02; at c = 1.05 only for the smallest r; none at c = 1.08 |
| 24 | none at c = 1.002, 1.005, 1.01, 1.02, 1.05, 1.08 (three choices of exponents at c = 1.002) |

So n = 12 is the last dimension for this set of inequalities, as far as I can see. From n = 13 on the a priori interval [r,R] (its largest possible ratio grows from 1.51 for n = 5 to 1.89 for n = 12, and tends to √6) is too long for them: first for c around 1.2–1.5, for larger n also close to the ball. This is a failure of the method. It says nothing about solutions.

**3.2. Behaviour in n.** In the variable x = ρⁿ the four functions are x^{1−1/n}, x^{1+2/n}, x^{1/2}, x^{5/3}; for n ≤ 9 we used the exponents −1 and 5/2 instead of 1/2 and 5/3. For n = 12 and c ≈ 1.32, of the pairs that were tried only those with a small positive exponent (a substitute for log ρ) worked. The margins decrease with n. I do not see a limit of the certificates after scaling, because they cease to exist.

**3.3. What survives for n = 13, c = 1.2** (the dual solution of the programme, a "pseudo-solution"): on 99 percent of the sphere D ≈ 0.2, so ρ is clearly smaller than h; about 0.7 percent of the sphere carries spikes with ρ = h and p between 34 and 414. They contain a third of the mass of p and nearly all of its second moment, and this second moment lies in the degrees 6 and 8 alone. A density p that is concentrated on so small a set and has only low degrees is impossible for a convex body in high dimension, but this is a statement about concentration, and none of the inequalities used here contains it.

**3.4. One certificate for all n ≥ 9, or an explicit n₀?** Not with these inequalities, by 3.1. The following inequality is proved, and shows what is missing.

*Remark (every n ≥ 3, every solution in the normalization of A2, Section 1).* log c ≤ 9·(Σ_{l≥2}λ_lν_l²‖p_l‖²)^{1/2}.
*Proof.* E log ρ ≤ 0 and E log b ≤ 0 by Jensen's inequality, since Eρ^{n−1} = Eb = 1. So d = log(h/ρ) = log c−log b−log ρ has mean ≥ log c. Let r = min h, R = max h; R/r ≤ √6 (`constructor_A.md`, Lemma 3.1 (a)), and r ≤ 1 ≤ c. As 0 ≤ d ≤ log √6, d ≤ 1.52·D (D = 1−e^{−d} is concave in d). Moreover D ≤ s ≤ (yz)^{1/2}, y ≤ R²/r²−1 ≤ 5, and z = |∇b|²/b² ≤ (R/c)²|∇b|² ≤ 6|∇b|². So log c ≤ 1.52·(5·6)^{1/2}(E|∇b|²)^{1/2} ≤ 9(E|∇b|²)^{1/2}. ∎

So everything depends on upper bounds for the parts of low degree of p; for large n the coefficient of ‖p₄‖² is about 36/n³. *Heuristically:* a bound ‖p₄‖² ≤ Cn², which one expects from the log-concavity of the single marginals, would give c ≤ 1+C′n^{−1/2}. In the remaining region c−1 ~ n^{−1/2} one needs ‖p₄‖² ≤ εn² with a small ε, that is, fourth moments of the marginals that are Gaussian in the mean. This is a thin shell type statement. It is the point where `constructor_A.md` uses the Poincaré inequality for isotropic log-concave measures. So a moderate explicit n₀ needs a good explicit constant there; the certificates alone do not give it. Between n = 12 and such an n₀ there remains a gap.

*Not tried for n ≥ 13:* to use v₀ and w as known parameters (they are thrown away here, only r and R are kept), the bounds for the fourth and sixth moments of each marginal, and h(u) ≥ ρ(v)⟨u,v⟩ for directions u far from v. They may give a few more dimensions.

# Errata after the audit (22 December 2026, 16:36 PT)

The text above is unchanged (md5 131109257012d2b8af9584d3fd33230b). No step of the proof changes.

1. The theorem is computer-assisted; read "Theorem 1″ (computer-assisted)".
2. `code_A2/check_cover.py`: see errata 3 of `constructor_A2.md`. With the change the outputs for n = 9, 10, 11 are the same.
