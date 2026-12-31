Curated by Paata Ivanisvili

**Corrected copy (integrator, 30 December 2026).** The text that was audited is `audited/NOISE_FINAL_D.md` (md5 a66c23e44a12d23bad400e87889bbc57). The three additions of the hostile audit D2 are carried out and marked [FIX D2-...]. No statement is changed. [B] is `../D_bound/BOUND_FINAL_D.md` (checked, see `../AUDIT.md`), constructor_A.md and near_intervals.md are in `../E_two_intervals/`.

# N131: a bound for short pieces that does not depend on their number (dust), and the total transplantation cost

**Status.** 30 December 2026, line D. Complete proof, no computer. Definitions and the lemmas quoted as [B, Lemma …] are those of `BOUND_FINAL_D.md` (same folder; in audit). Everything else is proved here.

## 0. Definitions and quoted facts

PW_G, finite unions, A_η(Σ,S), universal bounds, u_G, D_G, P[φ], E_zφ(X_τ), (F1) (u_G ≤ ½|G|), 𝓕(t) = 𝓕(t;S,Σ), F_i (the part of F with frequencies in tK_i), K_ϱ, λ(ϱ) = 4ϱ/3 are as in [B, Sections 0 and 2]. X_S(x) = 1+(1/π)∫_Su_S(y)(x−y)^{−2}dy for x ∈ ℝ∖S [B, Section 3]. Quoted:
 [B, Lemma 5] If sup_ℝlog|F_i| ≤ πt(β_S+o(1)) uniformly for F ∈ 𝓕(t;S,Σ), also for S+[−h,h], Σ+[−h,h] with numbers that tend to β_S for h → 0, then A_η(Σ,S) ≤ β_S uniformly for η ∈ K_i.
 [B, Lemma 8] s|S|+∫_{ℝ∖S}min{s,½Δ(X_S−1)}dx ≤ (s(s+Δ))^{1/2}|S| for Δ ≥ 0, s > 0.

*Setting.* Σ = K_1∪…∪K_P, P ≥ 2, clusters with disjoint hulls; h_1 = |hull K_1|, σ_i = |hull K_i| (i ≥ 2; "short pieces"), M = max σ_i ≤ h_1, Δ = h_1−M; D_{ij} > 0 is the distance of the hulls of K_i and K_j, X = min_{j≥2}D_{1j}, V = ((X+h_1)/(X+M))^{1/2}. σ_1 := h_1.

## 1. Results

**Theorem 1 (noise bound without the number of pieces).** Let 0 < τ ≤ M and
  ρ = max{ τ/X, max_{i≠j, i,j≥2} min{σ_i,σ_j,τ}/D_{ij} }.
Then ν(τ) = ½V·(τ+ρM) is a universal bound for all short pieces of length σ_i ≤ τ together.

**Theorem 2 (transplantation bound with all short pieces at once).** Let B = (β_1,β_2) be the hull of K_1, ξ ∈ K_1, and let ω_R(y), ω_L(y) be the probabilities that the Cauchy process, started at ξ, leaves B at a point of (β_2,β_2+y), respectively of (β_1−y,β_1). For i ≥ 2 let r_i be the distance of B from the end point of the hull of K_i that is farther from B. For 0 ≤ s < M let r_R(s) (r_L(s)) be the largest r_i of the pieces on the right (left) of B with σ_i > s, 0 if there is none, and
  h(m) = ∫_0^m[ω_R(r_R(s))+ω_L(r_L(s))]ds (0 ≤ m ≤ M), ρ_h = max{ h(M)/X, max_{i≠j, i,j≥2} h(min{σ_i,σ_j})/D_{ij} }.
Then for every finite union S
 (1.1) A_ξ(Σ,S) ≤ |S|·[u_B(ξ)+½V·(h(M)+ρ_hM)],
uniformly for ξ in compact subsets of B. So Σ is good (A(Σ,S) ≤ ½|S||Σ| for all S) if the right side is ≤ ½|Σ||S| for all ξ and ν(M) ≤ ½|Σ|.
(Here h(m) ≤ (ω_R+ω_L)·m. The number of pieces does not occur. The point is that the exponents of all pieces are estimated for one and the same function, not each one for its own worst partner.)

*Remarks.* (1) For dust of length ≤ τ and "density" ρ this is ½V(τ+ρM); no logarithm of the number of size classes appears. (2) For one short piece ρ = M/X, ν = ½VM(1+M/X); this is weaker than B⁺. The theorems are meant for many or small pieces; for a few pieces of comparable length use [B, Theorem 1]. By the removal lemma [B, Lemma 3] ν(τ) can be added to the bounds of Σ without the pieces of length ≤ τ.

## 2. Limit functions

For f bounded with compact support let Λf be the distribution ⟨Λf,φ⟩ = ∫fΛφ, Λ = |d/dx|; P[f] is harmonic in the half-planes and ∂_yP[f](x+i0) = −Λf. Suppose that Λf =: ν is a finite signed measure; then ν(ℝ) = 0 and P[f](z) = −(1/π)∫log|z−s|dν(s). Let Λf(x) denote the density of the absolutely continuous part of ν at x.

**Lemma A (first order expansion).** *For almost every x ∈ ℝ there are numbers f(x), f′(x) with*
  ϱ^{−1}∫_{|ζ|<1}|P[f](x+ϱζ)−f(x)−ϱ(f′(x)Re ζ−Λf(x)|Im ζ|)|dA(ζ) → 0 (ϱ → 0),
*and the same with ζ ∈ (−1,1), dζ. (f(x) is the value of f at almost every x.)*
*Proof.* For almost every x |ν−Λf(x)ds|((x−r,x+r)) = o(r), and the principal value of ∫dν(s)/(s−x) exists. Let x = 0 be such a point, ν = Λf(0)1_{(−1,1)}ds+ν_2, |ν_2|((−r,r)) = o(r). The potential of the first part is c_0−Λf(0)ϱ|Im ζ|+O(ϱ²) at ϱζ. For ν_2 put f_2(0) = −(1/π)∫log|s|dν_2, f_2′(0) = (1/π)p.v.∫s^{−1}dν_2. The error is −(1/π)∫(log|1−ϱζ/s|+Re(ϱζ/s))dν_2(s). The part |s| > 2ϱ is ≤ ∫_{|s|>2ϱ}ϱ²s^{−2}d|ν_2| = o(ϱ). For |s| ≤ 2ϱ ∫_{|ζ|<1}|log|1−ϱζ/s||dA(ζ) ≤ C(1+log(2ϱ/|s|)), and ∫_{|s|≤2ϱ}(1+log(2ϱ/|s|))d|ν_2| = o(ϱ) (dyadic decomposition); ϱ·p.v.∫_{|s|≤2ϱ}s^{−1}dν_2 = o(ϱ). The same estimates hold for real ζ. ∎

**Lemma B.** *Let f, g be as in Lemma A. (i) f′(x) = g′(x) for almost every x with f(x) = g(x). (ii) If f ≥ g almost everywhere, then Λf(x) ≤ Λg(x) for almost every x with f(x) = g(x).*
*Proof.* Let h = f−g, E = {h = 0}, x ∈ E a point of density of E at which Lemma A holds. The expansion on the real line gives h′(x) = 0. If h ≥ 0, then P[h] ≥ 0, so −Λh(x)|Im ζ| ≥ 0. ∎

**Proposition 3 (limit system).** *Let S be a finite union, t_n → ∞, F^n ∈ 𝓕(t_n;S,Σ), b_i^n = (πt_n)^{−1}log⁺|F_i^n| on ℝ. After passing to a subsequence there are functions b_i ≥ 0 (1 ≤ i ≤ P), bounded, with compact support, such that*
 (L0) b_i^n → b_i in L¹(ℝ) and almost everywhere, and limsup_n sup_ℝb_i^n ≤ sup_ℝV_i, *where*
 (L1) V_i(z) := P[b_i](z)+σ_i|Im z| *is subharmonic in ℂ; so Λb_i = σ_i−μ_i with a measure μ_i ≥ 0, and we take b_i(x) := V_i(x) for every x ∈ ℝ;*
 (L2) *for almost every x ∈ ℝ∖S with α(x) := max_ib_i(x) > 0 there are i ≠ j with b_i(x) = b_j(x) = α(x) and Λb_i(x)+Λb_j(x) ≤ −2D_{ij}.*
*Proof.* *Bounds.* ‖F_i^n‖_∞ ≤ Ce^{Ct_n}, so b_i^n ≤ C. As in the proof of [B, Lemma 5], F_i = F∗k_i, where |k_i(x)| ≤ Ct(C/|x|)^t, ‖k_i‖_2 ≤ Ct^{1/2}; the contribution of S to F_i(x) is ≤ e^{−t} for |x| ≥ L, and that of ℝ∖S is ≤ Ct^{1/2} and has L²-norm ≤ 1. So b_i^n ≤ Ct_n^{−1}log t_n for |x| ≥ L, and ∫_{|x|>L}b_i^n ≤ t_n^{−1}∫_{|x|>L}|F_i^n|² ≤ C/t_n.
*Convergence.* V_i^n = P[b_i^n]+σ_i|Im z| is subharmonic: it is harmonic off ℝ, and it is ≥ the subharmonic function (πt_n)^{−1}log⁺|e(−c_iz)F_i^n(z)|, with equality on ℝ. These functions are locally bounded; after passing to a subsequence V_i^n → V_i in L¹_loc(ℂ), V_i subharmonic. The Riesz masses are bounded on compact sets, and s ↦ log|·−s| is continuous from ℂ to L¹(I) for bounded intervals I; so b_i^n → b_i in L¹, and for a further subsequence almost everywhere, V_i = P[b_i]+σ_i|Im z|. If b_i^n(x_n) = sup b_i^n (or almost), x_n → x (if |x_n| > L, the sup tends to 0), then b_i^n(x_n) ≤ K_ϱ∗b_i^n(x_n)+σ_iλ(ϱ)/π → K_ϱ∗b_i(x)+σ_iλ(ϱ)/π; let ϱ → 0. This gives (L0), (L1).
*(L2).* Let x ∈ ℝ∖S, α(x) > 0, be a point at which b_i^n(x) → b_i(x), Lemma A holds for all b_i, and b_i′(x) = b_j′(x) whenever b_i(x) = b_j(x) (Lemma B; almost every x). Let 0 < ϱ < ½dist(x,S), and let Q_1 < … < Q_P be the clusters ordered by position, F_{(l)} the corresponding parts of F^n, L_l = F_{(1)}+…+F_{(l)}. Since F_{(l)} = L_l−L_{l−1} and |L_P(x)| = |F^n(x)| ≤ 1, for large n there is l = l_n ∈ {1,…,P−1} with |L_l(x)| ≥ ½e^{πt_nα^n(x)}, α^n = max b_i^n. We may assume that l does not depend on n. Let ζ/t_n be the right end point of the hull of Q_l, L = L_l, R = F^n−L, and as in [B, Section 4.4]
  H = e(−ζz)R (Im z > 0), H = −e(−ζz)L (Im z < 0), Φ(z) = (2πi)^{−1}∫_{x−2ϱ}^{x+2ϱ}e(−ζs)F^n(s)(s−z)^{−1}ds.
H−Φ is holomorphic in D = {|z−x| < ϱ}, |Φ| ≤ C(ϱ)t_n. Let d_i be the distance of ζ/t_n from the hull of K_i. In the upper half of D |e(−ζz)F_i| ≤ exp(πt_n(P[b_i^n]−2d_i|Im z|)) for the clusters on the right of ζ/t_n (index set 𝓡), similarly below with the clusters on the left (index set 𝓛). The mean value inequality for the subharmonic function (πt_n)^{−1}log⁺|H−Φ|, whose value at x is ≥ α^n(x)−o(1), gives for n → ∞
  α(x) ≤ mean over D of A, A = max{0,max_{i∈𝓡}(P[b_i]−2d_i|Im z|)} above, A = max{0,max_{i∈𝓛}(P[b_i]−2d_i|Im z|)} below.
l may depend on ϱ; we let ϱ → 0 along a sequence with the same l. Let 𝓡′ = {i ∈ 𝓡 : b_i(x) = α(x)}, 𝓛′ similarly. By Lemma A, with z = x+ϱζ, in the upper half
  A ≤ α(x)+ϱ(β Re ζ−κ_+|Im ζ|)+r_ϱ(ζ), κ_+ = min_{i∈𝓡′}(Λb_i(x)+2d_i), ∫|r_ϱ|dA = o(ϱ),
where β is the common value of the b_i′(x), i ∈ 𝓡′∪𝓛′ (the functions with b_i(x) < α(x), and 0, stay below α(x)−c up to an error of this kind); if 𝓡′ were empty, the mean of A over the upper half would be < α(x)−c for small ϱ, while the mean over the lower half is ≤ α(x)+O(ϱ), a contradiction. The same holds below with κ_−. The mean of Re ζ over each half of the disc is 0. So 0 ≤ −(κ_++κ_−), that is, there are i ∈ 𝓡′, j ∈ 𝓛′ with Λb_i(x)+Λb_j(x) ≤ −2(d_i+d_j) = −2D_{ij}. [FIX D2-N3: The index l and the subsequence may depend on x; this is allowed, since (L2) is a statement about the limit functions only.] ∎

## 3. The levels

Let b_i be as in Proposition 3, Z = {x ∈ ℝ∖S : α(x) > 0}. For almost every x ∈ Z choose a pair (i,j) as in (L2), depending measurably on x. Let Z_1 be the set where the pair contains the index 1, Z_2 = Z∖Z_1, D(x) = D_{ij}, and let m(x) be the length of the short piece of the pair for x ∈ Z_1, m(x) = min{σ_i,σ_j} for x ∈ Z_2. Put m(x) = M for x ∈ S.

**Proposition 4.** sup_ℝb_i ≤ ½∫_{S∪Z}min{m(x),σ_i}dx *for i ≥ 2.*
*Proof.* Let 0 = s_0 < s_1 < … < s_q = M be the different values of the σ_i, i ≥ 2, E_k = S∪{x ∈ Z : m(x) ≥ s_k}; so E_1 = S∪Z ⊃ E_2 ⊃ …; these sets are bounded. For a bounded open set O let u_O = lim u_{G_n}, G_n an increasing sequence of finite unions of open intervals with union O. By (F1) 0 ≤ u_O ≤ ½|O| on ℝ; u_O is harmonic in D_O = ℂ∖(ℝ∖O), lower semicontinuous in ℂ, 0 on ℝ∖O, and u_O−|Im z| ≥ 0 is bounded. Let ε > 0. We construct bounded open sets O_1 ⊃ O_2 ⊃ … ⊃ O_q, E_k ⊂ O_k, |O_k| ≤ |E_k|+ε, such that for W_k = Σ_{l≤k}(s_l−s_{l−1})u_{O_l}, W_0 = 0, w = max_{i≥2}b_i,
 (3.1) w ≤ W_{k−1} at EVERY point of ℝ∖O_k; (3.2) b_i ≤ W_k on ℝ for i ≥ 2, σ_i ≤ s_k.
Suppose that this is done for the numbers < k (nothing for k = 1). Almost everywhere on ℝ∖E_k w ≤ W_{k−1}: if α(x) = 0 this is clear; otherwise k ≥ 2, m(x) ≤ s_{k−1}, and the short piece j of the pair at x with σ_j = m(x) satisfies w(x) ≤ α(x) = b_j(x) ≤ W_{k−1}(x) by (3.2). Let N_k be the null set of the points of ℝ∖E_k where w > W_{k−1}; by (3.1) for k−1 and W_{k−2} ≤ W_{k−1}, N_k ⊂ O_{k−1} (O_0 := ℝ; for k = 1 we also need that O_1 is bounded; w = 0 outside of a bounded set). Let O_k be an open set, E_k∪N_k ⊂ O_k ⊂ O_{k−1}, |O_k| ≤ |E_k|+ε. Then (3.1) holds.
Let σ_i = s_k and 𝒢(z) = V_i(z)−Σ_{l≤k}(s_l−s_{l−1})u_{O_l}(z). As O_k ⊂ O_l, the sum is harmonic in D_{O_k}; so 𝒢 is subharmonic there. It is bounded above, since the terms s_k|Im z| cancel, and limsup 𝒢 ≤ 0 at ∞. At x ∈ ℝ∖O_k V_i is upper semicontinuous, the sum is lower semicontinuous and equal to W_{k−1}(x) at x; so limsup_{z→x}𝒢(z) ≤ b_i(x)−W_{k−1}(x) ≤ 0 by (3.1). By the maximum principle 𝒢 ≤ 0, and this is (3.2) for this i; for σ_i ≤ s_{k−1} it is known.
So for σ_i = s_k sup b_i ≤ ½Σ_{l≤k}(s_l−s_{l−1})(|E_l|+ε). Let ε → 0: ½Σ_{l≤k}(s_l−s_{l−1})|E_l| = ½∫_{S∪Z}min{m,s_k}dx. ∎

## 4. One balance for all size classes

Let e(x) = ½Δ(X_S(x)−1), x ∈ ℝ∖S.
**Proposition 5.** ∫_{Z_2}D(x)dx ≤ M|S|+∫_{Z_1}min{M,e(x)−D(x)}dx.
*Proof.* Almost everywhere on ℝ∖S w = α, because a pair contains a short piece. Let 𝒲̄(z) = E_zw(X_τ)+Mu_S(z), 𝒜̄(z) = E_zw(X_τ)+h_1u_S(z) (exit from S; the exit distributions are absolutely continuous), and let w̄, ᾱ be their boundary values on ℝ: w̄ = ᾱ = w almost everywhere on ℝ∖S, and ᾱ−w̄ = Δu_S on ℝ. V_i−σ_iu_S is bounded above and subharmonic in D_S with upper limits ≤ b_i(x) at x ∈ ℝ∖S; so V_i ≤ E_zb_i(X_τ)+σ_iu_S. Hence V_i ≤ 𝒲̄ for i ≥ 2, V_1 ≤ 𝒜̄, and w ≤ w̄, α ≤ ᾱ on ℝ.
*Λw̄ = M−μ̄ with a measure μ̄ ≥ 0.* We have 𝒲̄ = P[w̄]+M|Im z| (same boundary values, bounded difference), so the Laplacian of 𝒲̄ is the distribution 2(M−Λw̄) on ℝ. On S it is 0. For almost every x ∈ ℝ∖S and every ϱ > 0 the mean of 𝒲̄ over {|z−x| < ϱ} is ≥ that of the subharmonic function max_{i≥2}V_i, hence ≥ w(x) = w̄(x), that is K_ϱ∗w̄(x)−w̄(x)+Mλ(ϱ)/π ≥ 0. We multiply by π/λ(ϱ) and by a test function φ ≥ 0 with compact support in ℝ∖S, integrate, and let ϱ → 0; as (π/λ(ϱ))(K_ϱ∗φ−φ) → −Λφ, we get ⟨M−Λw̄,φ⟩ ≥ 0. So 𝒲̄ is subharmonic outside of the finite set of the end points of S. It is locally bounded, so these points are removable. In the same way Λᾱ = h_1−μ̄′, μ̄′ ≥ 0 (use max_{i≥1}V_i ≤ 𝒜̄, with equality almost everywhere on ℝ∖S). So Lemmas A and B apply to w̄ and ᾱ.
*Densities.* On S Λw̄ = M. For almost every x ∉ S∪Z w̄(x) = 0 ≤ w̄, so Λw̄(x) ≤ 0. For almost every x ∈ Z_2, with the pair (i,j), w̄ ≥ b_i, b_j with equality at x, so Λw̄(x) ≤ min{Λb_i(x),Λb_j(x)} ≤ −D(x). For almost every x ∈ Z_1, with the pair (1,j), ᾱ ≥ b_1 and w̄ ≥ b_j with equality at x, so Λᾱ(x)+Λw̄(x) ≤ −2D(x); and Λᾱ(x)−Λw̄(x) = ΔΛu_S(x) = −Δ(X_S(x)−1); so Λw̄(x) ≤ e(x)−D(x). Always Λw̄(x) ≤ M.
*Balance.* The measure Λw̄ has total mass 0, and its singular part is ≤ 0. So 0 ≤ ∫Λw̄(x)dx ≤ M|S|+∫_{Z_1}min{M,e−D}dx−∫_{Z_2}D dx. ∎

## 5. Proofs of the theorems

**Lemma 6.** *Let h : [0,M] → [0,∞) be nondecreasing, h(0) = 0, h(M) > 0, ρ_h = max{h(M)/X, max_{i≠j≥2}h(min{σ_i,σ_j})/D_{ij}}. Then ∫_{S∪Z}h(m(x))dx ≤ V·(h(M)+ρ_hM)|S|.* (For h(m) = min{m,τ} h(M) = τ and ρ_h = ρ as in Theorem 1.)
*Proof.* On Z_2 h(m(x)) ≤ ρ_hD(x). By Proposition 5
  ∫_{S∪Z}h(m)dx ≤ h(M)|S|+ρ_hM|S|+∫_{Z_1}(h(m)+ρ_hmin{M,e−D})dx.
On Z_1 h(m) ≤ h(M), D ≥ X. Let q = h(M)/ρ_h; q ≤ X by the definition of ρ_h. The last integrand is ≤ ρ_hmin{M+q,e−(X−q)} ≤ ρ_h(min{e,X+M}−(X−q))^+ ≤ ρ_h((M+q)/(X+M))min{e,X+M}; here we used (y−(X−q))^+ ≤ ((M+q)/(X+M))y for 0 ≤ y ≤ X+M, which holds since (X+M)−(X−q) = M+q. By [B, Lemma 8] with s = X+M, s+Δ = X+h_1, the integral of min{e,X+M} over ℝ∖S is ≤ (V−1)(X+M)|S|. So the sum is ≤ (h(M)+ρ_hM)|S|+ρ_h(M+q)(V−1)|S| = V(h(M)+ρ_hM)|S|. ∎

*Proof of Theorem 1.* Suppose that there are t_n → ∞, F^n ∈ 𝓕(t_n;S,Σ), i with σ_i ≤ τ and sup_ℝ(πt_n)^{−1}log|F_i^n| ≥ ν(τ)|S|+ε. Take the limit functions of Proposition 3. By (L0), Proposition 4 and Lemma 6 the upper limit of these suprema is ≤ sup b_i ≤ ½∫_{S∪Z}min{m,τ}dx ≤ ν(τ)|S|, a contradiction. So sup_ℝlog|F_i| ≤ πt(ν(τ)|S|+o(1)) uniformly on 𝓕(t). ν is a continuous function of the lengths and distances (the lengths of Σ+[−h,h] are σ_i+2h; for τ one takes τ+2h). Now use [B, Lemma 5]. ∎

**Lemma 7.** *In the situation of Theorem 2 let a_i = sup_ℝb_i, i ≥ 2, for a limit system of Proposition 3, and let ã(y), y ∉ B, be the maximum of the a_i over all pieces K_i on the same side of B as y whose hull meets the half-line from y outwards (0 if there is none). Then E_ξã(X_τ) ≤ ½∫_{S∪Z}h(m(x))dx, exit from B.*
*Proof.* Let N(s) = |{x ∈ S∪Z : m(x) > s}|. By Proposition 4 a_i ≤ ½∫_0^{σ_i}N(s)ds. Let y be on the right of B at distance d, and let M_y be the largest σ_i of the pieces that count for ã(y); so ã(y) ≤ ½∫_0^{M_y}N(s)ds. If s < M_y, there is a piece on the right with σ_i > s and r_i ≥ d; so d ≤ r_R(s). Hence ã(y) ≤ ½∫_0^MN(s)1{d ≤ r_R(s)}ds, and the part of E_ξã(X_τ) on the right is ≤ ½∫_0^MN(s)ω_R(r_R(s))ds. The same on the left. The sum is ½∫_0^MN(s)h′(s)ds = ½∫_{S∪Z}h(m(x))dx. ∎

*Proof of Theorem 2.* We use the exact transplantation as in the proof of Theorem 3 of `../energy/constructor_A.md` (Section 6.1 there): *let J be an interval, |J| = |S|, and let κ : ℝ → [0,∞] be nonincreasing on (−∞,0) and nondecreasing on (0,∞). If |g^(0)|² ≤ C_J∫|g^|²κ for all g ∈ L²(J), then |f^(0)|² ≤ C_J∫|f^|²κ for all f ∈ L²(S)* (Theorem 4 of round 3). By a modulation 0 may be replaced by any base point. The weight κ may depend on f.
Suppose that (1.1) is false: there are ε > 0, t_n → ∞, ξ_n ∈ K_1, ξ_n → ξ, f_n ∈ L²(S) with ∫_{ℝ∖t_nΣ}|f_n^|² ≤ 1 and |f_n^(t_nξ_n)|² ≥ exp(2πt_n(right side of (1.1) for ξ_n +ε)). Let h_0 > 0 be small, Σ′ = Σ+[−h_0,h_0], S′ = S+[−h_0,h_0], F^n^ = f_n^1_{t_nΣ′}. As in the proof of [B, Lemma 5], c h_0e^{−C h_0t_n}F^n ∈ 𝓕(t_n;S′,Σ′), and ∫_{t_nK_i}|f_n^|² ≤ C sup_ℝ|F_i^n|²+C. After passing to a subsequence we have the limit system of Proposition 3 for these functions (and S′, Σ′), and
  ∫_{t_nK_i}|f_n^|² ≤ exp(2πt_n(a_i+Ch_0+o(1))), i ≥ 2.
Let ℓ(y) = ã(y)+Ch_0+ε′ off B; this is a step function, monotone on both sides of B. Put κ_n(t_ny) = 0 for y ∈ B, κ_n(t_ny) = e^{−2πt_nℓ(y)} for y ∉ B. Then ∫|f_n^|²κ_n ≤ C for large n. Section 6.1 of constructor_A.md estimates the constant C_J for this weight (ℓ does not depend on n) [FIX D2-N2: in Section 6.1 B is a component, here it is the hull of the cluster K_1; the estimate of C_J concerns only J, B and ℓ, so nothing changes; cf. (S2) in Lemma 13 of near_intervals.md]: C_J ≤ exp(2πt_n(|S|u_B(ξ_n)+E_{ξ_n}ℓ(X_τ)+o(1))). So |f_n^(t_nξ_n)|² ≤ exp(2πt_n(|S|u_B(ξ)+E_ξã(X_τ)+Ch_0+ε′+o(1))). By Lemma 7 and Lemma 6 for S′, Σ′ this is ≤ exp(2πt_n(right side of (1.1)+C′h_0+ε′+o(1))): the right side is continuous under S → S′, Σ → Σ′. For small h_0, ε′ this is a contradiction.
*Goodness:* for ξ ∈ K_1 use (1.1) (near the end points of B by continuity: Theorem 3 of constructor_A.md is uniform on B), for the pieces K_i, i ≥ 2, Theorem 1 with τ = M. ∎
[FIX D2-N1, the end points of B: Let ξ_n → β_2 (the other end is the same). With B_h = (β_1−h,β_2+h) Section 6.1 gives C_J ≤ exp(2πt_n(|S|u_{B_h}(ξ_n)+E^{B_h}_{ξ_n}ℓ_h(X_τ)+o(1))) for fixed h. Let n → ∞, then h → 0: u_{B_h}(β_2) → 0, and the exit from B_h, started at β_2, is on the right within any fixed distance y with probability (2/π)arctan(((|B|+h)y/(h(y+|B|+2h)))^{1/2}) → 1; so the limit is ℓ(β_2+). This is the limit of the bound for ξ → β_2, where ω_R(y) → 1 for y > 0 and ω_L → 0. So (1.1) holds uniformly on the closed hull of K_1 with these values at the end points.]
