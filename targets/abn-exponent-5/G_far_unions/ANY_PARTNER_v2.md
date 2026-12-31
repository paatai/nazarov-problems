Curated by Paata Ivanisvili

**Version 2 (integrator, 30 December 2026).** Version 1, the text that was audited, is `audited/ANY_PARTNER_FINAL_D.md` (md5 cfa1ab8949c3bafda3b817ccb6c4e731). The fixes AP1, AP2 of the hostile audit D3 are carried out with the texts of the auditor and marked [FIX D3-AP...]. No statement is changed. Lemma 1 is superseded by THICKENING_v2.md. **This text has the hostile audit only; there is no blind reconstruction of it.** (The removal of a part of T that is not a union of components, and the use of the multiplier, are also contained in Proposition 4.1 of `blind_reconstruction_D3.md`.) "BOUND_FINAL_D.md" is in `../../abn-exponent-4/D_bound/`, "FAR_CONTENTS_FINAL_D.md" in `../../abn-exponent-4/F_far_contents/`, "POINT_REFLECTION_FINAL_A.md" in `../../abn-exponent-4/P_point_reflection/`, "weighted_reflection.md" in `../../abn-exponent-4/R_reflection/`; the other texts of this line are in this folder. The programs named code/... and code_D/... are not in this folder. See `../AUDIT.md`.

# N131: removal of a part of S at a price that does not depend on the number of components of the partner T (line D)

**Status.** 30 December 2026. Complete proof, no computer. Quoted: `BOUND_FINAL_D.md` ("[B]": definitions, (F1)–(F4), (3.1), Corollary 2, proof of Lemma 3), `MULTIPLIER_FINAL_D.md` ("[M]", Theorem 1), and the bound for one frequency interval (Q1) A_ξ(T,S) ≤ |hull S|u_T(ξ), uniformly on T ((F3)).
A finite union G is called *good* if A*_+(G) ≤ ½|G|; A*, A*_+, "≤ uniformly", u_G, X_G, E^G_xφ(X_τ) as in [B].

## 1. The thickening lemma

**Lemma 1.** *There is an absolute constant C_1 with the following property. Let T be a finite union, |T| = 1, 0 < 300γ ≤ v ≤ 1, P = {ξ ∈ T : u_T(ξ) ≥ v}, T′ = {ξ ∈ T : dist(ξ,P) ≤ γ} (T′ = ∅ if P = ∅). Then u_T < v on T∖T′ and*
 **|T′+[−γ/2,γ/2]| ≤ 1+C_1γ/v.**
*Proof.* The first claim is clear, and T′+[−γ/2,γ/2] ⊂ T∪𝒩, 𝒩 := {x ∈ ℝ∖T : dist(x,P) ≤ 2γ}. We show |𝒩| ≤ C_1γ/v. Let {x_i} be a maximal subset of 𝒩 with mutual distances ≥ 4γ; it is finite. Put W_i = (x_i−4γ,x_i+4γ), W_i^+ = (x_i−16γ,x_i+16γ), κ_i = |W_i∖T|; κ_i > 0, since ℝ∖T is open. The W_i cover 𝒩, so |𝒩| ≤ Σκ_i. Every point lies in at most 9 of the W_i^+.
*(a) Jensen.* u_T is subharmonic in ℂ with the Riesz measure (Laplacian) 2X_T(x)dx on ℝ∖T ([B], (3.1): ∂_yu_T(x+i0) = X_T(x)), and 0 elsewhere. For z ∈ ℝ∖T u_T(z) = 0, so the mean M_z(r) of u_T over the circle |w−z| = r is
  M_z(r) = ∫_0^rn_z(s)ds/s, n_z(s) = (1/π)∫_{(z−s,z+s)∖T}X_T dx.
Let y_i ∈ P, |y_i−x_i| ≤ 2γ. For z ∈ W_i∖T |z−y_i| ≤ 6γ, D(y_i,6γ) ⊂ D(z,12γ), and as u_T ≥ 0 and M_z increases, v ≤ u_T(y_i) ≤ (36πγ²)^{−1}∫_{D(z,12γ)}u_T dA ≤ 4M_z(12γ).
*(b) Average over z ∈ W_i∖T.* With μ_i = ∫_{W_i^+∖T}X_T dx,
  (1/κ_i)∫_{W_i∖T}∫_0^{12γ}n_z(s)(ds/s)dz ≤ (μ_i/π)∫_0^{12γ}min{2s,κ_i}κ_i^{−1}ds/s = (μ_i/π)(1+log(24γ/κ_i)).
So **μ_i ≥ πv/(4L_i), L_i := 1+log(24γ/κ_i)** (κ_i ≤ 8γ, so L_i > 2).
*(c) Counting.* Let φ_i = ∫_{W_i^+∖T}(X_T−1)dx; μ_i ≤ φ_i+32γ. As ∫_{ℝ∖T}(X_T−1)dx = |T| = 1 [∂_yP[u_T] has integral 0 over ℝ, it is −1 on T and X_T−1 off T], Σφ_i ≤ 9.
If πv/(4L_i) ≥ 64γ, then φ_i ≥ πv/(8L_i). For k ≥ 0 let N_k be the number of these i with 8γ2^{−k−1} < κ_i ≤ 8γ2^{−k}; then L_i ≤ 1+log 3+(k+1)log 2 ≤ k+3, and N_k ≤ 72(k+3)/(πv). These i contribute to Σκ_i at most Σ_k8γ2^{−k}·72(k+3)/(πv) ≤ Cγ/v.
If πv/(4L_i) < 64γ, then L_i > πv/(256γ) > 3.6, so κ_i = 24eγe^{−L_i} ≤ 24eγe^{−πv/(256γ)} and κ_i < 4γ. Then |W_i∩T| ≥ 4γ; every point lies in at most 3 of the W_i, so there are at most 3|T|/(4γ) such i, and they contribute at most 18e·e^{−πv/(256γ)} ≤ Cγ/v. ∎

By scaling: for any T and 0 < 300γ ≤ v ≤ |T| we have |T′+[−γ/2,γ/2]| ≤ |T|(1+C_1γ/v).

## 2. The price of a removal for an arbitrary partner

**Theorem 2.** *Let S be a finite union, H ≥ max{1,|hull S|}, S = S_0∪C_1∪…∪C_n, C_i ⊂ I_i = [m_i−c_i,m_i+c_i], I_i∩S_0 = ∅, S_0 a union of components of S, and let β_i be universal bounds for C_i as a part of S: A_y(S,T) ≤ β_i|T| uniformly on C_i, for all finite unions T. Let b_i > c_i, γ_i = β_i/J(c_i,b_i), γ = Σγ_i, ψ = Σψ_i as in Theorem 1 of [M] (heights β_i). Let a_0 := A*_+(S_0). If γ ≤ c_1a_0/H (c_1 > 0 absolute), then for every finite union T, with an absolute constant C_2,*
 (2.1) **A_x(S,T) ≤ |T|·[a_0+C_2(a_0Hγ)^{1/2}+E^{S_0}_xψ(X_τ)−γu_{S_0}(x)], x ∈ S_0,**
*uniformly on compact subsets of int S_0.* [FIX D3-AP2:] For fixed T and ε > 0 the bound (2.1)+ε holds uniformly on all of S_0, because near the end points A_x(S,T) ≤ |hull T|u_S(x) ≤ ε|T|.
*Proof.* By scaling let |T| = 1. Let 300γ ≤ v ≤ 1, and P, T′ as in Lemma 1; T_b = closure of T∖T′. T′ and T_b are finite unions with disjoint interiors, but not unions of components of T.
*Removal of T_b.* By (Q1) A_ξ(T,S) ≤ Hu_T(ξ) ≤ Hv uniformly on T_b. Let F ∈ PW_{tT}, ∫_{ℝ∖S}|F|² ≤ 1, f = F1_S; F = F′+F_b, F_b^ = F^1_{tT_b}. Then F^−f^ has L²-norm ≤ 1, so ∫_{ℝ∖tT}|f^|² ≤ 1 and |f^(tξ)|² ≤ C_εe^{2πt(Hv+ε)} on T_b. Hence ‖F_b‖_2² = ∫_{tT_b}|F^|² ≤ C_εte^{2πt(Hv+ε)}, |F_b|² ≤ t‖F_b‖_2², and F′ ∈ PW_{tT′} has ∫_{ℝ∖S}|F′|² ≤ C_εte^{2πt(Hv+ε)}. So A_x(S,T) ≤ Hv+A_x(S,T′) (this is the proof of Lemma 3 of [B]; it does not need whole components). If T′ = ∅, then A_x(S,T) ≤ Hv.
*Multiplier.* By Theorem 1 of [M] for the pair (S,T′), S_1 = S_0, contents β_i|T′| ≤ β_i, and ε ↓ γ/2: A_x(S,T′) ≤ A_x(S_0,T′_ε)+E^{S_0}_xψ−γu_{S_0}(x), A_x(S_0,T′_ε) ≤ A*(S_0)|T′_ε| ≤ a_0|T′_ε|, |T′_ε| → |T′+[−γ/2,γ/2]| ≤ 1+C_1γ/v. [A* ≤ A*_+.]
*Choice of v.* The sum is a_0+a_0C_1γ/v+Hv+E^{S_0}_xψ−γu_{S_0}(x). Take v = (a_0C_1γ/H)^{1/2}; then a_0C_1γ/v+Hv = 2(a_0C_1Hγ)^{1/2}. The conditions 300γ ≤ v ≤ 1 hold if c_1 is small: [FIX D3-AP1:] a_0 ≤ C_3|S_0| ≤ C_3H with an absolute constant C_3 (Nazarov's inequality; C_3 = 4log 2/π < 1 by the constant 8log 2 of the paper abn-constant; C_3 = ½ if S_0 is good), so v² ≤ C_1C_3γ, γ ≤ c_1C_3, and v ≤ 1; and 300γ ≤ v means γ ≤ C_1a_0/(9·10⁴H). ∎

*Remarks.* (1) T is completely arbitrary: number of components, gaps, hull. H enters only through the factor H^{1/2}, and γ may be made small by a large transition zone b_i (γ_i ≈ β_i/(b_i log(4b_i/c_i))), which increases E_xψ only slowly. (2) If S_0 = K∪N as in [M], Section 2, one can use A_x(S_0,T′_ε) ≤ |T′_ε|u_{S_0}(x̂) instead of a_0|T′_ε|.

## 3. New good sets

**Theorem 3.** *Let S_0 be good, h_0 = |hull S_0|, p > ⅓h_0. There is σ_0 = σ_0(S_0,p) > 0 such that S = S_0∪C is good for every interval C with |C| ≤ σ_0 whose distance from hull S_0 is p. σ_0 can be chosen locally uniformly in p, and it depends on S_0 only through |S_0| and h_0, if A*_+(S_0) is replaced by ½|S_0|.*
*Proof.* Let σ = |C|, c = σ/2, ζ = (1+h_0/p)^{1/2} < 2. o(1) refers to σ → 0, uniformly in x ∈ S_0 and T.
(i) *Content of C.* Corollary 2 of [B] for the clusters S_0, C (g = p, h_1 = h_0, h_2 = σ): β = (E/π)log cot(πp/(4(p+σ))), E = ((p+h_0)(p+σ))^{1/2}, is a universal bound for C; β = ½ζσ(1+o(1)).
(ii) *Type.* Let b = 1/σ. J(c,b) = b(log(4b/c)−1+o(1)) = σ^{−1}(2log(1/σ)+O(1)), so γ = β/J = O(σ²/log(1/σ)) and (a_0Hγ)^{1/2} = O(σ(log(1/σ))^{−1/2}) = o(σ), H = h_0+p+σ.
(iii) *Exit expectation.* For c < r < b ∫_r^b((b²−s²)/(s²−c²))^{1/2}ds ≤ b∫_r^b(s²−c²)^{−1/2}ds ≤ b log(2b/r). So for |y−m| ≥ δ (m = centre of C, δ > 0 fixed)
  ψ(y)/β ≤ (log(1/σ)+log(2/δ))/(2log(1/σ)+O(1)) → ½,
and ψ ≤ β everywhere. The probability that the exit from S_0, started at x ∈ S_0, takes place in (m−δ,m+δ), δ < p/2, is at most the corresponding probability for the exit from hull S_0, which is ≤ C(h_0,p)δ uniformly in x (the exit density of an interval is bounded at distances ≥ p/2). So limsup_{σ→0}sup_xE^{S_0}_xψ/β ≤ ½+C(h_0,p)δ for every small δ, that is E^{S_0}_xψ ≤ (½+o(1))β = (¼ζ+o(1))σ.
(iv) By (2.1) with a_0 ≤ ½|S_0|: A_x(S,T) ≤ |T|(½|S_0|+(¼ζ+o(1))σ) for x ∈ S_0, and ¼ζ < ½. For y ∈ C A_y(S,T) ≤ β|T| ≤ ½|S||T| for small σ. So A*(S) ≤ ½|S_0|+(¼ζ+o(1))σ. The same holds for S+[−h,h] with A*(S_0+[−h,h]) in the place of ½|S_0|, and for h → 0 we get A*_+(S) ≤ ½|S_0|+(¼ζ+o(1))σ ≤ ½|S| for σ ≤ σ_0. ∎

**Corollary 4.** *Starting with an interval (or with any good set) one can add successively intervals C_1, C_2, …, each at a distance > ⅓ of the hull of the set constructed so far and sufficiently short: all these sets S are good, that is A(S,T) ≤ ½|S||T| for EVERY finite union T.* ∎
*Remark.* The number ⅓ comes from ζ < 2. For C within ⅓ of a long component the reflection theorem applies instead. For far parts that consist of many small intervals one needs bounds for their contents (part (i)); the rest of the proof does not change.
