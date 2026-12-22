Curated by Paata Ivanisvili

# Blind reconstruction, level 1, of `blind_statements_A4.md` (problem N029): the order in λ for smooth bodies and polytopes

Statements file: md5 `ac9f9a4f70c10153f38b265407cf0956`. Read: only this file and the rules. The hints file was not opened. No other file of the folder, no sheet, no paper of the project and no git history was read.

## Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Proposition 3(a) | **VALID** | Section 1 |
| Proposition 3(b) (C³ bodies, λ²) | **VALID** | Sections 2, 3 |
| Proposition 3(c) (polytopes, λ² log(1/λ)) | **VALID** | Sections 2, 4 |
| Theorem 1 (C³ bodies) | **VALID** | Section 5 with 3(b) |
| Theorem 2 (polytopes) | **VALID** | Section 5 with 3(c) |
| Remark after Theorem 1 (p < p₀(K)) | **VALID** | Section 5, Step 0 |

No correction of the statements is necessary.

**The two ideas.** (i) *Proposition 3.* Let F(0) = 1 and v = F − 1. One passes from the centred body (1−2λ)K, on which ∫v ≤ 0, to a + K through an increasing family of bodies. The boundary moves outwards with a speed q ≥ cλ > 0. If U ≥ 0 vanishes on the boundary and has the normal derivative −q there, then Green's formula and Δv ≤ 0 give ∫_∂ qv ≤ ∫|v||ΔU|, which is a linear error of the size λ|v|. The strict concavity of t^θ gives the gain c·v²/(1+|v|). The sum is at most Cλ² (or C∫|ΔU|² for polytopes, where ΔU is as large as λ/dist to the faces of codimension 2; this gives the logarithm). (ii) *Theorems 1 and 2.* No fixed point in L^q is needed. If f almost attains the constant 1 for M₀ in L^q, q < p, then near almost every point (for the measure f^q dx) and at every scale f looks like an element of 𝒮_K. So Proposition 3 can be applied to the local limits, and f^{q/p} is the test function in L^p.

**Conventions.** N(y) = ‖y‖_K; |·| is the Euclidean norm; A_r is symmetric because K = −K; C, c depend only on K, θ (and p). A_r F is continuous for F ∈ L¹_loc.

## 1. Proposition 3(a)

Let F ∈ 𝒮_K and r > 0. Since A_rF ≤ F a.e., for every x and s > 0
A_sF(x) ≥ A_s(A_rF)(x). As A_rF is continuous, the right side tends to A_rF(x) for s → 0. So liminf_{s→0} A_sF(x) ≥ sup_{r>0} A_rF(x) ≥ limsup_{s→0} A_sF(x). Hence the limit exists and F̂(x) = sup_r A_rF(x) ≥ A_rF(x). By Lebesgue's theorem F̂ = F a.e. ∎

## 2. Reductions for (b) and (c)

**2.1.** The class 𝒮_K is invariant under translations and dilations. So it is enough to show, with Λ(λ) = Cλ² or Cλ² log(1/λ),

(2.1) A₁(F^θ)(a) ≤ (1 + Λ(λ)) F̂(0)^θ for all F ∈ 𝒮_K and ‖a‖_K ≤ λ.

**2.2. Linear maps.** For T ∈ GL_n, F ↦ F∘T⁻¹ maps 𝒮_K onto 𝒮_{TK} and respects all averages. So we may assume ∫_K x_i x_j dx = c_Kδ_ij. The classes "C³" and "polytope" are invariant.

**2.3. Smooth F.** It is enough to prove (2.1) for F ∈ 𝒮_K ∩ C². Let F_ε = A_ε^kF with k = n + 3. The Fourier transform of 1_{εK} is O(|ξ|⁻¹), because 1_{εK} has bounded variation; so the kernel of A_ε^k is of class C² and F_ε ∈ C². We have A_rF_ε = A_ε^k A_rF ≤ F_ε, so F_ε ∈ 𝒮_K. By (a), A_εF ≤ F̂ everywhere, and F̂ = F a.e.; so A_ε^{j+1}F(0) = A_ε^j(A_εF)(0) ≤ A_ε^jF(0), and F_ε(0) ≤ A_εF(0) ≤ F̂(0). As ε → 0, F_ε → F in L¹_loc, and F_ε^θ → F^θ in L¹_loc because |s^θ − t^θ| ≤ |s−t|^θ. So (2.1) for F_ε gives (2.1) for F.

**2.4.** Let F ∈ 𝒮_K ∩ C². By Taylor's formula and 2.2, A_rF(x) − F(x) = c'_K r² ΔF(x) + o(r²) with c'_K > 0. Hence **ΔF ≤ 0**. If F(0) = 0, then A_rF(0) ≤ 0 for all r, so F = 0. Otherwise let **F(0) = 1**, and put v = F − 1. Then

(2.2) v ∈ C², v ≥ −1, Δv ≤ 0, ∫_{rK} v dx ≤ 0 for all r > 0.

**2.5. The gain.** For t ≥ 0 let γ(t) = 1 + θ(t−1) − t^θ ≥ 0. There is c_θ > 0 with

(2.3) γ(1+s) ≥ c_θ s²/(1+|s|) for s ≥ −1.

(For |s| ≤ 1 use −(t^θ)″ = θ(1−θ)t^{θ−2} ≥ θ(1−θ)2^{θ−2} on (0,2]. For s ≥ 1 use that γ is convex, γ(2) > 0 and γ′(2) > 0.) So F^θ = 1 + θv − γ(F).

(2.4) *Absorption.* If 0 ≤ η ≤ c_θ/2, then ηs − c_θs²/(1+s) ≤ η²/(2c_θ) for all s ≥ 0. (For s ≤ 1 the left side is at most ηs − c_θs²/2. For s ≥ 1 it is at most (η − c_θ/2)s ≤ 0.)

**2.6. The family of bodies.** Let 0 < λ ≤ 1/4, κ = 2λ, ‖a‖_K ≤ λ, and for 0 ≤ t ≤ 1
L_t = ta + ϱ_tK, ϱ_t = 1 − κ + κt ∈ [½, 1]. So L₀ = (1−κ)K and L₁ = a + K. For t < t′ we have L_t ⊂ L_{t′}, because (t′−t)‖a‖_K ≤ κ(t′−t). Let J(t) = ∫_{L_t} v dx. At the boundary point x = ta + ϱ_ty, y ∈ ∂K, with outer normal ν, the boundary moves with the velocity a + κy. Hence (substitute x = ta + ϱ_ty, differentiate, and use the divergence theorem)

(2.5) J′(t) = ∫_{∂L_t} q v dσ, q = a·ν + κh_K(ν), λh_K(ν) ≤ q ≤ 3λh_K(ν),

where h_K is the support function; |a·ν| ≤ λh_K(ν) because ±a ∈ λK. By (2.2)

(2.6) J(0) = ∫_{(1−κ)K} v dx ≤ 0.

**2.7. Green's formula.** Let U ∈ C²(L̄_t), U ≥ 0, U = 0 on ∂L_t. Then

(2.7) ∫_{∂L_t} (−∂_νU) v dσ = −∫_{L_t} vΔU dx + ∫_{L_t} UΔv dx ≤ ∫_{L_t} |v||ΔU| dx.

## 3. Proposition 3(b)

Let ∂K be of class C³. Then N ∈ C³(ℝⁿ∖{0}) by the implicit function theorem (the tangent planes of ∂K do not contain 0). On ∂K we have ν = ∇N/|∇N| and h_K(ν) = y·ν = 1/|∇N|. For every b, b·∇N(y) ≤ ‖b‖_K.

Let χ ∈ C^∞(ℝ), 0 ≤ χ ≤ 1, χ = 1 on [¾,∞), χ = 0 on (−∞,½], and for y ∈ K

u(y) = (a·∇N(y) + κN(y)) |∇N(y)|⁻² (1 − N(y)) χ(N(y)), U_t(x) = ϱ_t u((x−ta)/ϱ_t).

* u ≥ 0: where χ ≠ 0 we have N ≥ ½, so a·∇N + κN ≥ −λ + κ/2 = 0.
* u = 0 on ∂K, and there −∂_νu = (a·∇N + κ)/|∇N| = a·ν + κh_K(ν) = q.
* u ∈ C²(K), and |Δu| ≤ C₁λ/2, because ∇N ∈ C² on {½ ≤ N ≤ 1}. *This is the place where C³ is used.* So |ΔU_t| = ϱ_t⁻¹|Δu| ≤ C₁λ.

By (2.5) and (2.7), J′(t) ≤ C₁λ∫_{L_t}|v| ≤ C₁λ∫_{a+K}|v|. With (2.6), ∫_{a+K} v ≤ C₁λ∫_{a+K}|v|. Therefore

∫_{a+K}(F^θ − 1)dx = θ∫_{a+K}v − ∫_{a+K}γ(F) ≤ ∫_{a+K}( θC₁λ|v| − c_θv²/(1+|v|) )dx ≤ |K| (θC₁λ)²/(2c_θ)

by (2.3) and (2.4), if θC₁λ ≤ c_θ/2. So A₁(F^θ)(a) ≤ 1 + Cλ² for 0 < λ ≤ λ₀. For λ = 0 use Jensen's inequality. ∎

## 4. Proposition 3(c)

Let K = {y : ν_i·y ≤ h_i, 1 ≤ i ≤ m} with |ν_i| = 1, h_i > 0, and one facet for every i. If n ≤ 2, then F ∈ 𝒮_K ∩ C² is a nonnegative superharmonic function on ℝⁿ, hence constant, and (2.1) is trivial. Let n ≥ 3.

**4.1. Geometry.** Let ℓ_i(y) = h_i − ν_i·y ≥ 0 on K, and let ℓ_*(y) be the second smallest of the numbers ℓ₁(y),…,ℓ_m(y). For i ≠ j let R_ij = K ∩ {ℓ_i = ℓ_j = 0}. If R_ij = ∅, then max(ℓ_i,ℓ_j) ≥ c_K on K by compactness. If R_ij ≠ ∅, then ν_i, ν_j are linearly independent, R_ij lies in an affine subspace of dimension n−2, and by Hoffman's error bound (for the system ℓ_k ≥ 0 for all k, ℓ_i ≤ 0, ℓ_j ≤ 0)

(4.1) y ∈ K, ℓ_i(y) ≤ δ, ℓ_j(y) ≤ δ ⟹ dist(y, R_ij) ≤ C_Kδ.

Hence |{y ∈ K : ℓ_*(y) ≤ δ}| ≤ C_Kδ² for all δ > 0, and for M ≥ 1 and Mλ ≤ ½

(4.2) ∫_K min(M⁻¹, λ/ℓ_*(y))² dy ≤ C_K(1 + log(1/λ))λ²

(split into {ℓ_* ≤ Mλ} and the sets {2^kMλ < ℓ_* ≤ 2^{k+1}Mλ}, each of which contributes at most Cλ²).

**4.2. The function W.** Let ω, ζ ∈ C^∞([0,∞)) with values in [0,1], ω = 1 on [0,¼], ω = 0 on [½,∞), ζ = 0 on [0,½], ζ = 1 on [1,∞). For b > 0 and t ∈ [0,∞)^m let

W(t) = Σ_i t_i Π_{j≠i} ω(t_i/t_j) ζ(t_j/b),

where a term is 0 if t_j ≤ b/2 for some j ≠ i. In the i-th term t_i ≤ t_j/2 and t_j ≥ b/2 for all j ≠ i. So the supports of the terms are disjoint (two of them would give t_i ≤ t_{i′}/2 ≤ t_i/4, that is, t_i = t_{i′} = 0, against t_{i′} ≥ b/2), W is smooth, and with t_* = second smallest of the t_i:
* W ≥ 0, and W(t) = 0 if t_i = 0 for some i (the i-th term has the factor t_i, the others the factor ζ(t_i/b) = 0).
* If t_i = 0, then ∂_jW = 0 for j ≠ i and ∂_iW = Π_{j≠i}ζ(t_j/b) ∈ [0,1]; this is 1 if t_j ≥ b for all j ≠ i.
* |∂_i∂_jW| ≤ C_m min(b⁻¹, t_*⁻¹). (On the support t_* ≥ b/2. Every derivative of a factor ω or ζ costs at most C/t_*, and the factor t_i ≤ t_* is either differentiated or compensates one of two such losses.)

**4.3. The function U.** Let q_i = a·ν_i + κh_i, so λh_i ≤ q_i ≤ 3λh_i by (2.5). Let M ≥ 1 be a large constant (depending on K, θ), b = Mλ², u(y) = W(q₁ℓ₁(y),…,q_mℓ_m(y)) and U_t(x) = ϱ_tu((x−ta)/ϱ_t). Since q_i ≥ cλ for **all** i, the second smallest of the numbers q_iℓ_i is at least cλℓ_*. So

(4.3) U_t ≥ 0, U_t = 0 on ∂L_t, |ΔU_t(x)| ≤ Cλ² min( 1/(Mλ²), 1/(λℓ_*(y)) ) ≤ C₂ min(M⁻¹, λ/ℓ_*(y)), y = (x−ta)/ϱ_t.

On the i-th facet −∂_νU_t = q_i∂_iW. So 0 ≤ q + ∂_νU_t ≤ q_i, and q + ∂_νU_t = 0 outside the strip
S_i^t = {x = ta + ϱ_ty : ℓ_i(y) = 0, ℓ_j(y) ≤ C₃Mλ for some j ≠ i}. Since v ≤ F, (2.5) and (2.7) give

(4.4) J′(t) ≤ ∫_{L_t}|v||ΔU_t|dx + C_Kλ Σ_i ∫_{S_i^t} F dσ.

**4.4. Lemma.** Let n ≥ 3, let F ≥ 0 be a C² superharmonic function on ℝⁿ, and let μ be a positive measure on (3/2)K. Then ∫F dμ ≤ C_K E(μ)∫_{3K}F dx, where E(μ) = sup_y ∫|x−y|^{2−n}dμ(x).

*Proof.* Let φ ∈ C_c^∞(int 3K), 0 ≤ φ ≤ 1, φ = 1 on 2K. For x ∈ (3/2)K we represent Fφ by the Newtonian potential of −Δ(Fφ) = φ(−ΔF) − 2∇F·∇φ − FΔφ. In the last two terms y lies in 3K∖2K, where |x−y| ≥ c; after an integration by parts they contribute at most C∫_{3K}F. So F(x) ≤ c_n∫|x−y|^{2−n}φ(y)(−ΔF(y))dy + C∫_{3K}F. Moreover ∫φ(−ΔF) = −∫FΔφ ≤ C∫_{3K}F. Integrate in dμ(x) and use μ(ℝⁿ) ≤ C_KE(μ). ∎

**4.5. The strips.** ∫_{S_i^t}F dσ ≤ C_Mλ log(1/λ) for small λ. Indeed ∫_{3K}F ≤ |3K| by (2.2). By (4.1), for small λ, S_i^t is contained in the union over j of the sets {x ∈ H : dist(x,A_j) ≤ δ, |x| ≤ C}, where H is a hyperplane, A_j ⊂ H is an affine subspace of dimension n−2 and δ = CMλ. With coordinates x = (s,z) ∈ [−δ,δ]×ℝ^{n−2} in H,
∫|x−y|^{2−n}dσ(x) ≤ ∫_{−δ}^{δ}∫_{|z|≤C} max(|z−z_y|,|s−s_y|)^{2−n}dz ds ≤ C∫_{−δ}^{δ}(1 + log⁺(1/|s−s_y|))ds ≤ Cδ log(1/δ). Now use Lemma 4.4.

**4.6. End of the proof.** Choose M with θC₂/M ≤ c_θ/2. By (2.3), (2.4), (4.3) and (4.2), for every t

∫_{L_t}( θ|v||ΔU_t| − γ(F) )dx ≤ C∫_{L_t}|ΔU_t|²dx ≤ Cλ² log(1/λ).

Since γ(F) ≥ 0 and L_t ⊂ a+K, (2.6), (4.4) and 4.5 give

∫_{a+K}(F^θ−1)dx = θJ(1) − ∫_{a+K}γ(F) ≤ θJ(0) + ∫₀¹( θJ′(t) − ∫_{L_t}γ(F)dx )dt ≤ Cλ² log(1/λ)

for 0 < λ ≤ λ₀ < 1. ∎

## 5. Theorems 1 and 2

The lower bound is the quoted one. For the upper bound let p > p₀(K); if p₀(K) = ∞ there is nothing to prove.

**Step 0 (monotonicity).** Let 1 < q < s and ε*_K(q,0) = 0. For f ∈ L^q, f ≥ 0, put h = f^{q/s}. By Jensen's inequality M₀h ≤ (M₀f)^{q/s}, so ‖M₀h‖_s^s ≤ ‖M₀f‖_q^q, while ‖h‖_s^s = ‖f‖_q^q. Hence ε*_K(s,0) = 0. So ε*_K(p,0) > 0 for all p < p₀(K), and ε*_K(p,λ) ≥ ε*_K(p,0) because M_λ ≥ M₀. This is the remark after Theorem 1.

Fix q with p₀(K) < q < p, for example q = (p₀(K)+p)/2, and let **θ = q/p ∈ (0,1)**. By the definition of p₀(K), ε*_K(q,0) = 0. Let λ₀ and Λ(λ) be given by Proposition 3(b) or (c) for this θ, so that M_λ(F^θ) ≤ (1+Λ(λ))F̂^θ for F ∈ 𝒮_K, 0 < λ ≤ λ₀.

**Lemma 5.1 (local compactness).** Let 0 < λ ≤ λ₀ and τ > 0. There are κ ∈ (0,1) and R ≥ 1 such that the following holds. Let g ≥ 0 be locally integrable and
(i) A_rg(0) ≤ 1+κ for all r > 0; (ii) |{x ∈ RK : M₀g(x) > (1+κ)g(x)}| ≤ κ.
Then A₁(g^θ)(a) ≤ 1 + Λ(λ) + τ for all ‖a‖_K ≤ λ.

*Proof.* Otherwise there are g_j satisfying (i), (ii) with κ_j = 1/j, R_j = j, and a_j with A₁(g_j^θ)(a_j) > 1+Λ+τ. By (i), ∫_{rK}g_j ≤ 2|rK| for all r. So for a subsequence g_jdx → μ weakly* (μ a Radon measure) and a_j → a, ‖a‖_K ≤ λ.

*μ is absolutely continuous and its density is in 𝒮_K.* Let r > 0, φ ∈ C_c(ℝⁿ), φ ≥ 0, and let Z_j be the set in (ii). Then
∫φA_rg_j ≤ (1+κ_j)∫φg_j + ∫_{Z_j}φA_rg_j.
On supp φ the functions A_rg_j are bounded uniformly in j, and |Z_j| → 0; so the last term tends to 0. As ∫φA_rg_j = ∫(A_rφ)g_j and A_rφ ∈ C_c, we get ∫φ A_rμ dx ≤ ∫φdμ, where A_rμ(x) = μ(x+rK)/|rK|. So A_rμ dx ≤ μ. Let F be the density of the absolutely continuous part of μ. Then A_rμ ≤ F a.e. for every r > 0. For r → 0, A_rμ dx → μ weakly*, so ∫φdμ = lim∫φA_rμ ≤ ∫φF. Hence μ = F dx, F ∈ L¹_loc, A_rF ≤ F a.e., that is, F ∈ 𝒮_K.

*The point 0.* By (i), A_rF(0) ≤ 1 for all r, so F̂(0) ≤ 1.

*Upper semicontinuity.* Let B = a + (1+η)K, η > 0; it contains a_j + K for large j. For a finite partition 𝒫 of B into Borel sets Q with μ(∂Q) = 0, Hölder's inequality gives
limsup_j ∫_B g_j^θ ≤ Σ_Q |Q|^{1−θ}(∫_QF)^θ = ∫_B (E_𝒫F)^θ,
where E_𝒫F is the function equal to the mean of F on each Q. If 𝒫 is refined, E_𝒫F → F in L¹(B), and the right side tends to ∫_BF^θ. Let η → 0: limsup_j A₁(g_j^θ)(a_j) ≤ A₁(F^θ)(a) ≤ (1+Λ)F̂(0)^θ ≤ 1+Λ. This is a contradiction. ∎

**Step 1 (near-extremisers).** Fix 0 < λ ≤ λ₀ and τ > 0, and take κ, R from Lemma 5.1. Let δ > 0. Since ε*_K(q,0) = 0, there is f ∈ L^q, f ≥ 0, ‖f‖_q = 1, ∫(M₀f)^q ≤ 1+δ. Recall that f ≤ M₀f a.e. Let

Z = {M₀f > (1+κ)f}, Y = {y : M₀(1_ZM₀f)(y) ≥ c₂f(y)}, c₂ = κ|K|⁻¹R⁻ⁿ(R+2)⁻ⁿ.

On Z, (M₀f)^q − f^q ≥ c_κ(M₀f)^q with c_κ > 0; so ∫_Z(M₀f)^q ≤ δ/c_κ. With B = ‖M₀‖_{L^q→L^q} we get ∫_Yf^q ≤ c₂^{−q}B^qδ/c_κ. So for E = Z ∪ Y

(5.1) ∫_E f^q ≤ C(κ,R)δ. (Almost all points with f = 0 lie in Z, since M₀f > 0.)

**Step 2 (good points).** Let y ∉ E, f(y) > 0, r > 0 and ‖a′−y‖_K ≤ λr. We claim A_r(f^θ)(a′) ≤ (1+Λ+τ)f(y)^θ. Assume A_r(f^θ)(a′) > f(y)^θ; then A_rf(a′) > f(y) by Jensen's inequality. Let g(x) = f(y+rx)/f(y). (i) holds because y ∉ Z. If (ii) failed, then |Z ∩ (y+rRK)| > κrⁿ. For z ∈ y+rRK we have a′+rK ⊂ z+(R+2)rK, so M₀f(z) ≥ (R+2)⁻ⁿA_rf(a′) > (R+2)⁻ⁿf(y). Therefore A_{rR}(1_ZM₀f)(y) > |rRK|⁻¹κrⁿ(R+2)⁻ⁿf(y) = c₂f(y), and y ∈ Y, a contradiction. So (ii) holds, and Lemma 5.1 with a = (a′−y)/r gives the claim. Hence M_λ(f^θ)(y) ≤ (1+Λ+τ)f(y)^θ.

**Step 3 (bad points).** Since a′+rK ⊂ y+(1+λ)rK, we have M_λf ≤ 2ⁿM₀f. So (M_λ(f^θ))^p ≤ (M_λf)^{θp} ≤ 2^{nq}(M₀f)^q, and
∫_E(M₀f)^q ≤ ∫_Ef^q + ∫((M₀f)^q − f^q) ≤ C(κ,R)δ + δ.

**Step 4.** The function h = f^θ satisfies ‖h‖_p^p = ∫f^q = 1 and
‖M_λh‖_p^p ≤ (1+Λ+τ)^p + 2^{nq}(C(κ,R)+1)δ.
Let δ → 0 and then τ → 0: **ε*_K(p,λ) ≤ Λ(λ) for 0 < λ ≤ λ₀.** For λ₀ ≤ λ ≤ 1 use ε*_K(p,λ) ≤ ε*_K(p,1) < ∞. This gives Cλ² in Theorem 1 and Cλ² log(2/λ) in Theorem 2. The constants depend only on K and p, because q and θ do. ∎

## 6. Checks and remarks

* *Not trivial.* For θ = 1 Proposition 3(b) is false: the ball in ℝ³ and F(x) = 1/|x−b| give a loss of order λ. `code_blind_A4/check_ball.py`: for θ = 0.5, 0.8 the largest relative gain divided by λ² converges as λ → 0 (2.49 and 9.8 at λ = 0.0125); for θ = 1 the gain is about λ.
* *The cube is really different from the ball.* `code_blind_A4/check_cube.py`, K = [−1,1]³, F(x) = |x|^(−α): for α = 0.3 and 0.5 the function is in 𝒮_K (the maximum of A₁F/F over the tested points is below 1); for α = 0.8 it is superharmonic but not in 𝒮_K (A₁F/F reaches 1.0197). For α = 0.5 the largest gain found by a local search, divided by λ², is between 2.0 and 2.4 for θ = 0.6 and between 4.1 and 6.3 for θ = 0.9 (λ = 0.1, 0.05, 0.025).
* *Where the hypotheses are used.* Central symmetry: ΔF ≤ 0 (no first-order term), and the symmetry of A_r. C³: only for |ΔU| ≤ Cλ; C^{2,1} is enough. Polytopes: all speeds q_i are comparable with λ because κ = 2λ and not λ.
* *The logarithm.* It comes from ∫|ΔU|² near the faces of codimension 2, and from the strips. I did not try to remove it; this is not claimed.
* *Dimensions 1 and 2* are included. There 𝒮_K contains only constants.
* The proof does not show, and does not need, that 𝒮_K contains nonzero functions in L^q for q > p₀(K).

## 7. Literature (searched after the proofs were written, 22 December 2026, 06:48 PT)

* S. Korry, *Fixed points of the Hardy–Littlewood maximal operator*, Collect. Math. 52 (2001), 289–294: for the ball, M₀ has a nonconstant fixed point in L^p if and only if n ≥ 3 and p > n/(n−2); fixed points are the nonnegative superharmonic functions.
* P. Ivanisvili, B. Jaye, F. Nazarov, *Lower bounds for uncentered maximal functions in any dimension*, IMRN 2017, arXiv:1602.05895: ε*_K(p,λ) > 0 for all K, p and λ > 0. The authors write that the dependence on λ in their argument is "essentially qualitative".
* S. Zbarsky, *Lower bounds and fixed points for the centered Hardy–Littlewood maximal operator*, arXiv:1908.08487: defines p₀(K) and the corresponding number q₀(K) for fixed points; p₀(K) = ∞ for n ≤ 2; for n ≥ 3 and generic K, and for the cube, there are no fixed points in L^p for p in an interval beyond n/(n−2). This agrees with the check for the cube above.

In two web searches I found no result on the order of ε*_K(p,λ) in λ. So Theorems 1 and 2 and Proposition 3(b),(c) are new as far as I can tell. No search result came from a copy of this project.

## 8. Record

Start 04:45 PT. First version with all proofs: 06:46 PT, 16 minutes after the time given in the task. Final version: 06:48 PT. The hints file was not opened, because all proofs were complete without it. Imported theorems: boundedness of M₁ on L^p, the lower bound c(n,p)λ² (both from the statements file), Lebesgue's differentiation theorem, Liouville's theorem for nonnegative superharmonic functions in dimension 1 and 2, the Newtonian representation of C² functions with compact support, Hoffman's error bound.
