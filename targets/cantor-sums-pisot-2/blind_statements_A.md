Curated by Paata Ivanisvili

# Statements only (for a blind reconstruction) — N190, zero–one law for scalings

**Definitions.** For 0 < a < 1/2 let C_a = {(1−a)Σ_{j≥0} ω_j a^j : ω_j ∈ {0,1}} ⊂ [0,1], and let μ_a be the law of (1−a)Σ_{j≥0} ω_j a^j with independent ω_j, P(ω_j = 0) = P(ω_j = 1) = 1/2. For λ ∈ J := ℝ∖{0} let D(λ) = C_a + λC_b = {x + λy : x ∈ C_a, y ∈ C_b}, and let ν^λ be the law of X + λY, where X ~ μ_a and Y ~ μ_b are independent. Leb is Lebesgue measure on ℝ. "Interval" means nondegenerate interval. A measure is singular if it is carried by a Leb-null set.

**Theorem 1.** Let 0 < a, b < 1/2 with log b/log a ∉ ℚ. Each of the sets
 (a) N = {λ ∈ J : Leb D(λ) = 0},
 (b) N_0 = {λ ∈ J : D(λ) contains no interval},
 (c) N_s = {λ ∈ J : ν^λ is singular}
is a G_δ, is invariant under multiplication by a, a^{−1}, b, b^{−1} and −1, and is either empty or a dense G_δ in J.

**Corollary 2.** Let 0 < a, b < 1/2 with log b/log a ∉ ℚ. If D(λ) contains an interval for every λ in some nonempty open U ⊂ J, then D(λ) contains an interval for every λ ≠ 0. If Leb D(λ) > 0 for every λ in some nonempty open U ⊂ J, then Leb D(λ) > 0 for every λ ≠ 0.

**Corollary 3.** Let 0 < a, b < 1/2, log b/log a ∉ ℚ and log 2/log(1/a) + log 2/log(1/b) > 1. Then exactly one holds: (α) Leb D(λ) > 0 for every λ ≠ 0; (β) {λ ≠ 0 : Leb D(λ) = 0} is a dense G_δ in J and has Hausdorff dimension 0.

**Corollary 4.** Let 0 < a, b < 1/2 with log b/log a ∉ ℚ, and suppose Leb D(λ_0) = 0 for some λ_0 ≠ 0. Then there is no set L ⊂ ℝ² with nonempty interior such that C_a ∩ (sC_b + t) ≠ ∅ for every (s,t) ∈ L. In particular, for multiplicatively independent integers p, q ≥ 3 (where such a λ_0 exists by the theorem that null λ form a dense G_δ when 1/(p−1)+1/(q−1) < 1) there is no nonempty compact L ⊂ (0,∞)×ℝ such that every (s,t) ∈ L is mapped into the interior of L by some nonempty composition of the maps M_0(s,t) = (s/a, t/a), M_1(s,t) = (s/a, (t−1+a)/a), M_2(s,t) = (bs, t), M_3(s,t) = (bs, t+(1−b)s), a = 1/p, b = 1/q.

**Statement 5 (general sets).** Let A, B ⊂ ℝ be nonempty compact sets with A = ⋃_{i=1}^{r} (aA + u_i) and B = ⋃_{j=1}^{q} (bB + v_j), where 0 < a, b < 1 and log b/log a ∉ ℚ. Then {λ > 0 : Leb(A+λB) = 0} is either empty or a dense G_δ in (0,∞); the same holds for {λ > 0 : A+λB contains no interval}, and for λ in (−∞,0).
