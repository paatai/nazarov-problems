Curated by Paata Ivanisvili

**Version 2 (integrator, 30 December 2026).** Version 1, the text that was audited, is `audited/MULTIPLIER_FINAL_D.md` (md5 2c5d72e4a5a88f5e141ea4f95fa60c43). The fixes M1 to M4 of the hostile audit D3 are carried out with the texts of the auditor and marked [FIX D3-M...]. Theorem 1, Corollary 2, Lemma 3 and Corollary 4 are not changed. DECOUPLING_FINAL_D.md is another text of the same line; it has no audit and is not needed. "BOUND_FINAL_D.md" is in `../../abn-exponent-4/D_bound/`, "FAR_CONTENTS_FINAL_D.md" in `../../abn-exponent-4/F_far_contents/`, "POINT_REFLECTION_FINAL_A.md" in `../../abn-exponent-4/P_point_reflection/`, "weighted_reflection.md" in `../../abn-exponent-4/R_reflection/`; the other texts of this line are in this folder. The programs named code/... and code_D/... are not in this folder. See `../AUDIT.md`.

# N131: removal of a part of one set by a band-limited multiplier; the price is an exit expectation and a thickening of the other set (line D)

**Status.** 30 December 2026. Sections 1, 2: complete proofs, no computer. Section 3: numerical, no part of a proof. Quoted: `BOUND_FINAL_D.md` ("[B]": definitions, (F1)–(F4), Lemma 5), `FAR_CONTENTS_FINAL_D.md` ("[C]": Lemma 1, Step 3), and, only in Section 2, Theorem P of `../energy/POINT_REFLECTION_FINAL_A.md` ("[P]") and Theorem J⁺⁺ of `../energy/NEAR_MIRRORS_FINAL_A.md` ("[J]").
*Relation to DECOUPLING_FINAL_D.md.* There the multiplier is ≈ 1 at the point x and the type is (2/π)·height/distance. Here the multiplier may be small at x and large elsewhere in the set that is kept; the best choice needs a much smaller type.

## 1. The theorem

S, T finite unions, T_ε = T+[−ε,ε], u_G and E^G_xφ(X_τ) (exit from G) as in [B], #T = number of components. For 0 < c < b let
 **J(c,b) = ∫_c^b((b²−s²)/(s²−c²))^{1/2}ds** (= b(K(κ)−E(κ)), κ² = 1−c²/b²; J = ½π(b−c)(1+o(1)) for b → c, J = b(log(4b/c)−1)+o(b) for c → 0).

**Theorem 1.** *Let S = S_0∪C_1∪…∪C_n, C_i ⊂ I_i := [m_i−c_i,m_i+c_i], I_i∩S_0 = ∅, and A_y(S,T) ≤ β_i uniformly on C_i. Let b_i > c_i, γ_i = β_i/J(c_i,b_i),*
 (1.1) ψ_i(y) = β_i for |y−m_i| ≤ c_i, ψ_i(y) = γ_i∫_{|y−m_i|}^{b_i}((b_i²−s²)/(s²−c_i²))^{1/2}ds for c_i < |y−m_i| < b_i, ψ_i = 0 elsewhere,
*γ = Σγ_i, ψ = Σψ_i. Let S_1 be a union of components of S_0, x ∈ int S_1, ε > γ/2. Then*
 (1.2) **A_x(S,T) ≤ A_x(S_0,T_ε)+E^{S_1}_xψ(X_τ)−γu_{S_1}(x),**
*uniformly on compact subsets of int S_1,* [FIX D3-M4:] that is: if A_y(S_0,T_ε) ≤ B(y) uniformly on a compact set Q ⊂ int S_1, then A_y(S,T) ≤ B(y)+E^{S_1}_yψ−γu_{S_1}(y) uniformly on Q. (The intervals (m_i−b_i,m_i+b_i) may meet S_0. Best choice: S_1 = S_0; S_1 = one interval makes everything explicit.)

*Proof. (a) One obstacle.* Let m_i = 0, and drop i. In Im w > 0 let R(w) = ((w²−b²)/(w²−c²))^{1/2}, R → 1 at ∞, Φ(z) = −iγ∫_b^zR dw, v_C = Re Φ, v_C(z̄) = v_C(z). On the real axis R is positive for |x| > b and for |x| < c, R = i((b²−x²)/(x²−c²))^{1/2} on (c,b), and R = −i(…)^{1/2} on (−b,−c). As ∂_xv_C = Re(−iγR) and ∂_yv_C = γRe R, we get: v_C = −ψ_i on ℝ; ∂_yv_C(x+i0) > 0 for |x| > b and |x| < c, and = 0 for c < |x| < b. So v_C is continuous, harmonic off {|x| ≥ b}∪{|x| ≤ c} ⊂ ℝ, and subharmonic in ℂ. R(w) = 1+O(w^{−2}), so v_C−γ|Im z| is bounded; its boundary values are ≤ 0, so v_C ≤ γ|Im z|.
*(b) All obstacles.* Let V_0 = Σ_iv_{C_i}: subharmonic, V_0 = −ψ on ℝ, V_0 ≤ γ|Im z|. Let v = γu_{S_1}−E^{S_1}_zψ(X_τ) in D := ℂ∖(ℝ∖S_1), v = −ψ on ℝ∖S_1. v is continuous in ℂ, harmonic in D. In D V_0−v is subharmonic, bounded above (V_0 ≤ γ|Im z| ≤ γu_{S_1}, E^{S_1}ψ ≤ max ψ), and has the boundary values 0 on ℝ∖S_1; so V_0 ≤ v. At a point y ∈ ℝ∖S_1 v(y) = V_0(y) is at most the mean value of V_0, hence of v, over small circles about y. So v is subharmonic in ℂ. Moreover v−γ|Im z| = P[v|_ℝ] is uniformly continuous in ℂ, because v|_ℝ is continuous with compact support.
*(c) Multiplier.* Let γ < g < 2ε, δ > 0. Step 3 of the proof of Lemma 1 of [C], applied to V(z) = v(x+z)−v(x), gives for t ≥ 1 entire functions χ_t with frequencies in [−tg/2,tg/2], χ_t(0) = 1, |χ_t(y)| ≤ C_δ(1+|y|)^{−2}exp(πt(v(x+y)−v(x)+δ)) for real y. Let F ∈ PW_{tT}, ∫_{ℝ∖S}|F|² ≤ 1, G(y) = F(y)χ_t(y−x). Then G ∈ PW_{tT_ε}, G(x) = F(x). On ℝ∖S v = −ψ ≤ 0 off S_1, and v ≤ 0 on ℝ∖S; on C_i |F| ≤ C_δe^{πt(β_i+δ)} and v = −ψ ≤ −β_i. Hence ∫_{ℝ∖S_0}|G|² ≤ C_δ′exp(2πt(−v(x)+2δ)), and |F(x)|² = |G(x)|² ≤ C exp(2πt(A_x(S_0,T_ε)−v(x)+3δ)). As in [C], the constants can be chosen uniformly for x in compact sets. ∎

**Remarks.** (1) *Price of T_ε.* |T_ε| ≤ |T|+2ε#T, more precisely |T_ε| = |T|+2ε+Σ_{gaps of T}min{gap,2ε}. If #T = 1, all b_i → c_i costs nothing in the end: (1.2) becomes the Phragmén–Lindelöf bound |T|u_{S_0}(x)+Σβ_iP_x(X_τ ∈ I_i). (2) The multipliers of several obstacles add, so do the prices. (3) If S_1 = S_0 and x lies outside all the intervals (m_i−b_i,m_i+b_i), then v(x) ≥ V_0(x) = 0, and (1.2) is at least as good as the decoupling lemma.

## 2. Consequences

Let K = [−½,½] be a component of S, N ⊂ {0 < dist(·,K) ≤ ⅓} the union of the other components of S that lie there (or a part of them), S_0 = K∪N.

**Corollary 2.** *Let S = S_0∪C_1∪…∪C_n as in Theorem 1, x ∈ int K, x̂ = x if N = ∅ or |x| ≤ 1/6, x̂ = ±1/6 if N ≠ ∅ and ±x > 1/6. Then*
 (2.1) A_x(S,T) ≤ (|T|+γ#T)u_{S_0}(x̂)−γu_K(x)+E^K_xψ(X_τ).
*Proof.* Theorem 1 with S_1 = K, and A_x(S_0,T_ε) ≤ |T_ε|u_{S_0}(x̂): for N = ∅ this is the bound for one interval, in general Theorem J⁺⁺ of [J] with ℓ = 0 ((a) for |x| ≤ 1/6, (b) for |x| > 1/6). ε → γ/2. ∎

**Lemma 3 (outer points).** *If all components of S to the right of K lie within the distance 1 = |K| of K, then for every y = ½+s ∈ S, s > 0, A_y(S,T) ≤ B follows from A_{½−s}(S,T) ≤ B; the same on the left. So if this holds on both sides, a bound that holds uniformly on K holds on S.*
*Proof.* c = ½ is right-admissible for S with the weight 0 in the sense of [P], Section 0: for z > ½, z ∈ S, 1−z ∈ [−½,½] ⊂ S. [FIX D3-M1:] So y → 1−y = ½−s is an admissible step, and by the proof of Theorem P of [P], for every sequence t → ∞ there are a subsequence and s′ = s′(t) ∈ [s_0,2s_0] with p_{s′,y}(e) ≤ e^{o(t)}p_{s′,1−y}(e), uniformly in y. If A_{1−y}(S,T) ≤ B uniformly, then p_{0,1−y}(e) ≤ C_εe^{πt(B+ε)}, and by (1.5) of weighted_reflection.md with s = 0, p_{s′,1−y}(e) ≤ C_εe^{πt(B+ε+Cs_0^{1/2})}. As p_{0,y}(e) ≤ p_{s′,y}(e) ((1.1) there), s_0 → 0 gives A_y(S,T) ≤ B, uniformly in y. ∎

**Corollary 4.** *Suppose that all components of S lie within the distance 1 of K, that A_y(S,T) ≤ β_i on the components C_i that do not lie within ⅓ of K, and that for every x ∈ int K there are b_1,…,b_n such that the right side of (2.1) is ≤ ½|S||T|. Then A(S,T) ≤ ½|S||T|.* [FIX D3-M2; Uniformity: let ε > 0. Near the end points of K we have A_x(S,T) ≤ |hull T|u_S(x) ≤ ε by (F3). On the remaining compact part of int K finitely many choices of (b_1,…,b_n) suffice, because the right side of (2.1) is continuous in x for fixed b_i. So A_x(S,T) ≤ ½|S||T|+ε uniformly on K, and by Lemma 3 on S.] ∎

**How large may #T be?** The component C_i costs γ_i(#T·u_{S_0}(x̂)−u_K(x))+E^K_xψ_i, its fair share is ½|C_i||T|. For a component of length σ with the content ½ζσ|T| and b ≫ σ the type is γ ≈ ½ζσ|T|/(b(log(8b/σ)−1)). So the test fails only if #T is large, for small σ or large distances very large.

## 3. Numbers [numerical, code_D/mtest5.py]
Test: S = K∪N∪C, |K| = 1, C one component of length σ at distance p from K (on the right), content of C = the universal bound B⁺ of Corollary 2 of [B] (clusters K∪N, of length ≤ 5/3, and C), right side of (2.1) with the best b ≤ c+p+8 for every x ∈ K [FIX D3-M3; version 1 said "with the best b"]; larger b allow much larger #T (N empty, p = .5, σ = .1: 200 instead of 28; p ≥ 1: more than 30 000 for all σ of the table). The table gives the largest #T for which (2.1) gives A_x(S,T) ≤ ½|S||T| for all x ∈ K. For N ≠ ∅ u_{S_0}(x̂) is replaced by its largest possible value ((½+n_R−x̂)(½+n_L+x̂))^{1/2} (Lemma G, n_R, n_L = masses of N on both sides), worst case over n_R, n_L ≤ .33 with n_R+n_L+σ ≤ .67.

| | σ = .01 | .05 | .1 | .2 | .3 | .45 |
|---|---|---|---|---|---|---|
| N empty, p = .35 | 35 | 23 | 19 | 17 | 15 | 14 |
| p = .5 | 50 | 35 | 28 | 24 | 22 | 21 |
| p = 1 | 75 | 55 | 50 | 45 | 40 | 40 |
| p = 2 | 110 | 85 | 75 | 65 | 60 | 55 |
| p = 5 | 180 | 145 | 130 | 115 | 105 | 100 |
| N arbitrary within ⅓, p = .6 | 8 | 3 | 3 | 2 | 2 | 2 |
| p = .75 | 18 | 10 | 8 | 6 | 5 | 6 |
| p = 1 | 29 | 21 | 17 | 14 | 13 | 14 |
| p = 2 | 55 | 45 | 40 | 35 | 35 | 40 |
| p = 5 | 105 | 90 | 80 | 75 | 75 | 75 |

(In both cases the content of C does not depend on T.) The decoupling lemma with distances needs #T ≤ πp/ζ ≈ 2.8p here. For p+σ ≤ 1 (and N, C the only other components) Lemma 3 and Corollary 4 turn these values into A(S,T) ≤ ½|S||T|. The test is weak for components that lie very near to K (p < .3): there the reflections, or filling, have to be used.

## 4. What it means for a minimal counterexample
Let (S,T) be a pair with A(S,T) > ½|S||T| whose maximum of A_x(S,T) over S is attained at a point x_0 of the longest component K of S. Then every group of components of S that is removed by (1.2) at x_0 at a cost ≤ its fair share is impossible, if the remaining pair (S_0,T_ε) is known to satisfy the inequality (induction on the number of components: use A_{x_0}(S_0,T_ε) ≤ ½|S_0||T_ε| in the place of (2.1)). So far components in S force many components in T. If T has many LIGHT components, remove them first (their largest content is paid once); then #T is the number of heavy components, and components with gaps < γ count only with their gaps (Remark (1)).
