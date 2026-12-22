Curated by Paata Ivanisvili

# N108, d ≥ 3: a splitting theorem. Solutions of Π²K = cK close to a direct sum are direct sums

Constructor report 3, 22 December 2026 (PT). Self-contained, except for the two quoted results in Corollary (ii). The method is the one of `constructor_A.md` (test function and blow-up), in all dimensions. Tests: `code_A/one_vector_d4.py`, `code_A/one_vector_blocks.py`, `code_A/two_lemmas_m3.py`.

## 0. Claims

A *solution* in R^m is a convex body Q with Π²Q = cQ for some c > 0; for m = 1 every segment [−s,s] is a solution. Q has a *segment summand* if Q is a segment or a linear image of M⊕[−1,1]. Direct sums of solutions are solutions, because Π(K⊕M) = |M|ΠK⊕|K|ΠM.

**Theorem C.** Let Q_a ⊂ R^{m_a}, a = 1,…,s, be solutions, L = Q₁⊕…⊕Q_s ⊂ R^d, and suppose that at most one of the Q_a has a segment summand. There is ε > 0 such that every solution K ⊂ R^d, whose Banach–Mazur distance to L is less than 1+ε, is a linear image of Q'₁⊕…⊕Q'_s with solutions Q'_a ⊂ R^{m_a}. Moreover, Q'_a → Q_a if K → L.

Every solution is, up to a linear map, M⊕[−1,1]^r with a solution M without segment summand. So Theorem C applies to every solution that is not indecomposable and not a cube: all solutions near it are known, if the solutions near its summands and near the cube [−1,1]^r are known.

**Corollary.** (i) Let L = C₁⊕…⊕C_k⊕[−1,1]^r, where the C_i = −C_i ⊂ R² are not parallelograms and r ≤ 2. Then all solutions near L are direct sums of planar bodies and at most one segment (up to linear maps). (ii) Let L = C₁⊕…⊕C_k⊕E₁⊕…⊕E_t⊕[−1,1]^r with C_i as in (i), three-dimensional ellipsoids E_i, and r ≤ 3. Then all solutions near L are direct sums of planar bodies, three-dimensional ellipsoids and segments (up to linear maps).
(ii) uses that solutions in R³ close to an ellipsoid are ellipsoids (ninth pass, `targets/projection-body-fixed-points-3d`) and that solutions in R³ close to the cube are prisms (`constructor_A2.md`).

*Not claimed:* anything on indecomposable solutions of dimension ≥ 3, on the cube [−1,1]^r for r ≥ 4, or a classification. The proof does not use an upper bound for Π²K; so Saroglou's Conjecture 1.3 is not needed.

## 1. Notation and the equation

Write R^d as the orthogonal sum of the *blocks* P_a ≅ R^{m_a}. ν_a is the even generating measure of Q_a on the unit sphere of P_a, N₀ = Σν_a. All functions below are even and homogeneous of degree 1 in each vector; so measures on R^m∖0 may be replaced by measures on the sphere. For v ∈ R^d let v_a be the component in P_a. det_a is the determinant in P_a. For x₂,…,x_m ∈ R^m let ⋆(x₂,…,x_m) be the vector with p·⋆(x₂,…,x_m) = det(p,x₂,…,x_m); ⋆_a is this map in P_a; for m_a = 1 it is a unit vector.
Let H_a(p) = ∫|det_a(p,x₂,…,x_{m_a})|dν_a^{m_a−1} (H_a(p) = |p| for m_a = 1), a norm on P_a, and Z_a = ∫H_adν_a > 0. Let ν_a^* be the image of ν_a^{m_a−1} under ⋆_a; it generates a multiple of ΠQ_a, and H_a(p) = ∫|p·X|dν_a^*(X). As Q_a is a solution, the image of (ν_a^*)^{m_a−1} under ⋆_a is g_aν_a with a constant g_a > 0. Hence ∫|det_a|d(ν_a^*)^{m_a} = ∬|n·Y|dν_a^*(n)g_adν_a(Y) = g_aZ_a.

*Isolated lines.* A measure ν on the sphere of R^m, not supported in a hyperplane, has an isolated line Ru, if ν is the sum of a measure on {±u} and a measure on a hyperplane that does not contain u (always for m = 1). Q_a has a segment summand if and only if ν_a has an isolated line. If ν_a^* has an isolated line, then ΠQ_a has a segment summand, then also Π²Q_a = cQ_a, and so ν_a has an isolated line. By assumption at most one block, the *exceptional* one, has an isolated line for ν_a or for ν_a^*.

Every solution is an origin-symmetric zonoid. If N is the even generating measure of K ⊂ R^d, then h_{ΠK}(x) = γ∫|det(x,v₁,…,v_{d−1})|dN^{d−1}, γ = 2^{d−1}/(d−1)!. Hence Π²K = cK if and only if

(1.1) γ^d∫Φ(T)dN^{(d−1)²} = c∫ΦdN, T = ⋆(n₁,…,n_{d−1}), n_i = ⋆(v_{i1},…,v_{i,d−1}),

for all even functions Φ on R^d that are homogeneous of degree 1, bounded on the sphere and Borel. (v_{i1},…,v_{i,d−1}) is called the i-th *tuple*. T is orthogonal to all n_i, and n_i to all vectors of the i-th tuple.

*Vectors in the blocks.* Let all v_il lie in ∪P_c. Then n_i ≠ 0 only if the i-th tuple has m_c vectors in each P_c, except for one block b, where it has m_b−1; in this case n_i = ±Π_{c≠b}|det_c|·⋆_b(…) ∈ P_b. With D = (d−1)!/Πm_c! there are Dm_b ways to distribute the places. The same holds for T and n₁,…,n_{d−1}. If T ∈ P_a, then m_c of the n_i lie in P_c, c ≠ a, and m_a−1 in P_a. Integration with respect to N₀ gives, with 𝒵 = ΠZ_c,

(1.2) c_L = γ^dDm_a·Π_{c≠a}[(Dm_c𝒵/Z_c)^{m_c}g_cZ_c]·(Dm_a𝒵/Z_a)^{m_a−1}g_a = γ^dD^d𝒵^{d−1}Π_c(m_c^{m_c}g_cZ_c^{1−m_c}).

**The test function:** Φ(v) = Σ_bH_b(v_b)−max_bH_b(v_b). It is even, homogeneous of degree 1, Lipschitz, nonnegative, and Φ(v) = 0 if and only if v ∈ ∪P_a.

## 2. Two lemmas on one block

Let ν be a finite even measure on the unit sphere of R^m, m ≥ 2, not supported in a hyperplane, H(p) = ∫|det(p,x₂,…,x_m)|dν^{m−1}, Z = ∫Hdν. For u = (u₁,…,u_m) let det_i(p;u) be the determinant with p in the place of u_i. If det u ≠ 0, then p = Σc_iu_i with c_i = det_i(p;u)/det u.

**Lemma 1.** For p ∈ R^m, y ≥ 0 let G(p,y;u) = Σ_{i=1}^mmin(y|det u|,|det_i(p;u)|H(u_i)). Then G ≥ |det u|min(y,H(p)). If ν has no isolated line, there is κ₁ > 0 with ∫G(p,y;u)dν^m ≥ (1+κ₁)Zmin(y,H(p)) for all p ≠ 0, y > 0.
*Proof.* |det u|H(p) ≤ Σ|det_i(p;u)|H(u_i) by the triangle inequality, and Σmin(α,β_i) ≥ min(α,Σβ_i). This is the first claim. For the second one let H(p) = 1 and R(p,y) = ∫G(p,y;u)dν^m/(Zmin(y,1)). R is nonincreasing in y for y ≤ 1 and nondecreasing for y ≥ 1. So it suffices that R(p,1) > 1 for all p with H(p) = 1; then κ₁ exists by compactness and continuity.
Suppose that R(p,1) = 1. Then Σ_imin(1,|c_i|H(u_i)) = 1 for almost all u with det u ≠ 0. If |c_i|H(u_i) > 1 for some i, the other c's are 0, p = c_iu_i and H(p) > 1, a contradiction. So Σ|c_i|H(u_i) = 1 = H(p) for almost all bases u. As H(p) = ∫|p·X|dν^*(X) with the image ν^* of ν^{m−1} under ⋆, no two of the numbers c_iu_i·X have opposite signs, for almost all and hence for all X ∈ supp ν^*, in particular for X = ⋆(x₂,…,x_m), x_l ∈ supp ν.
Let z = Σz_iu_i ∈ supp ν, i ≠ k, X = ⋆(z,(u_l)_{l≠i,k}). Then u_i·X = z_kδ, u_k·X = −z_iδ with δ = det(u_i,u_k,(u_l)) ≠ 0. Hence

(2.1) c_ic_kz_iz_k ≤ 0 for all i ≠ k and all z ∈ supp ν, for almost all bases u.

For ν^{m+1}-almost every (u₀,…,u_m) we apply this to each basis formed by m of these vectors, with the remaining one as z. Let Σ_{i=0}^mr_iu_i = 0, r_i = (−1)^i det(u₀,…,û_i,…,u_m), S = {i: r_i ≠ 0}, and suppose 0 ∈ S and |S| ≥ 3. Let p = Σ_{i≥1}c_iu_i, c₀ = 0, t_i = c_i/r_i for i ∈ S. In the basis without u_k, k ∈ S, p has the coordinates c_i−c_kr_i/r_k, which is r_i(t_i−t_k) for i ∈ S, and u_k has the coordinates −r_i/r_k. So (2.1) says (t_i−t_k)(t_l−t_k) ≤ 0 for different i,k,l ∈ S.
If t_k is the largest one, all the other t's except at most one are equal to t_k. If one of them, t_n, were smaller, then with n in place of k we would get (t_k−t_n)² ≤ 0. So all t_i, i ∈ S, are equal to t₀ = 0, and c_i = 0 for i ∈ S. In other words: for almost every basis u₁,…,u_m and ν-almost every z with at least two non-zero coordinates z_i we have c_iz_i = 0 for all i. Fix such a basis and an i with c_i ≠ 0. Then ν-almost every z is ±u_i or lies in the span of the other u_l. So Ru_i is an isolated line, a contradiction. ∎

**Lemma 2.** Let ω be a probability measure on R^m with ∫|ℓ|dω < ∞ and mean 0. Let ℓ₁,…,ℓ_m ~ ω and (u₁,…,u_m) ~ Z^{−1}|det u|dν^m be independent, and let ℓ' be the vector with ℓ'·u_i = ℓ_i·u_i, i = 1,…,m. Then ∫E|ℓ'·u|dν(u) ≥ ∫E|ℓ₁·u|dν(u), and E(ℓ'·u) = 0 for ν-almost all u. If ν has no isolated line, equality holds only for ω = δ₀.
*Proof.* For u₀,…,u_m let r_i and S be as above, ℓ₀,…,ℓ_m ~ ω independent, η_i = r_i(ℓ_i·u_i). If r₀ ≠ 0, then r₀ℓ'·u₀ = −Σ_{i≥1}η_i. So (m+1)Z times the left side is ∫Σ_{k∈S}E|Σ_{i≠k}η_i|dν^{m+1}, and (m+1)Z times the right side is ∫Σ_kE|η_k|dν^{m+1}. For fixed u₀,…,u_m the η_i are independent with mean 0, and η_i = 0 for i ∉ S. S is empty or |S| ≥ 2. Let e_i = E|η_i|. By Jensen's inequality E|Σ_{i≠k}η_i| ≥ max_{i≠k}e_i.
If e' ≥ e'' are the two largest of the e_i, i ∈ S, then Σ_{k∈S}max_{i≠k}e_i = (|S|−1)e'+e'' ≥ Σ_{i∈S}e_i. This is the inequality. (The mean: condition on the u's.)
Let equality hold. Then for almost all (u₀,…,u_m) with |S| ≥ 3 all e_i, i ∈ S, are equal to one number e, and E|Σ_{i≠k}η_i| = e for k ∈ S. By Jensen's inequality E|η_i+η_l| = e for i ≠ l in S. Suppose e > 0. For almost every value a of η_i we have E|a+η_l| = |a|; so a ≠ 0 and a+η_l does not change its sign. If r^± are the infima of the moduli of the positive and of the negative values of η_i, and s^± those of η_l, then −r⁺ ≤ η_l ≤ r⁻ and −s⁺ ≤ η_i ≤ s⁻, so s⁻ ≤ r⁺, s⁺ ≤ r⁻. Hence η_i has only the values r⁺, −r⁻, and η_l only r⁻, −r⁺, and η_l ~ −η_i because of the means.
With a third index n ∈ S: η_n ~ −η_i, η_n ~ −η_l ~ η_i. So all η_i, i ∈ S, are symmetric with |η_i| = e. If |S| = 3, then for ω-almost every ℓ the three numbers r_i(ℓ·u_i), i ∈ S, have the modulus e; but their sum is Σr_iℓ·u_i = 0, a contradiction. If |S| ≥ 4, then e = E|Σ_{i≠k}η_i| ≥ E|η_i+η_l+η_n| = (3/2)e, a contradiction.
So e = 0, that is, ℓ·u_i = 0 for ω-almost all ℓ and i ∈ S. If ν has no isolated line, then for every u₀ the restriction of ν to the complement of {±u₀} is not supported in a hyperplane; so with positive probability u₁,…,u_m is a basis without a vector parallel to u₀, and then 0 ∈ S, |S| ≥ 3. Hence ℓ·u₀ = 0 for ν-almost all u₀ and ω-almost all ℓ, and ω = δ₀. ∎

## 3. Normalization and blow-up

Suppose that the theorem is false for L. Then there are solutions K_j → L (after linear maps), with generating measures N_j → N₀ weakly and constants c_j → c_L (c = |ΠK|/|K|), that are not linear images of direct sums of zonoids in the blocks. (If K_j is such a direct sum, its summands are solutions, because Π² acts on them separately.)
For A = (A_ba)_{a≠b}, A_ba: P_a → P_b linear, let (1+A)v = v+Σ_{a≠b}A_bav_a. The functions A ↦ ∫Φ((1+A)v)dN_j converge uniformly on a small closed ball around 0 to Σ_a∫Φ(u+Σ_bA_bau)dν_a(u), which vanishes only for A = 0. So their minimizers A_j tend to 0. Replace K_j by (1+A_j)K_j. Then F_j := ∫ΦdN_j → 0, F_j > 0, and

(3.1) liminf_jF_j^{−1}∫Φ((1+F_jA)v)dN_j ≥ 1 for every fixed A.

(Indeed (1+F_jA)(1+A_j) = D_j(1+A''_j), D_j block-diagonal, D_j = 1+O(F_j), A''_j → 0 off-diagonal, and Φ(D_jv) ≥ (1−CF_j)Φ(v), since Φ = min_aΣ_{b≠a}H_b(v_b). Use the minimality of A_j.)

Fix a small ϑ > 0. Let 𝔟^a = {v ∈ S^{d−1}: |v_b| ≤ ϑ|v_a| for b ≠ a}; there Φ(v) = Σ_{b≠a}H_b(v_b). Let β^a_j be the image of N_j|_{𝔟^a} under v ↦ (u,t) = (v_a,(v_b/F_j)_{b≠a}). Then Σ_a∫Σ_{b≠a}H_b(t_b)dβ^a_j ≤ 1, and the marginal in u tends to ν_a. Along a subsequence β^a_j → β^a weakly. Let B = Σ_a∫Σ_{b≠a}H_b(t_b)dβ^a ≤ 1. There are R_j → ∞, R_jF_j → 0, such that with 𝔟^a_j = {v ∈ 𝔟^a: |v_b| ≤ R_jF_j|v_a| for b ≠ a}, 𝓔_j = S^{d−1}∖∪𝔟^a_j

(3.2) F_j^{−1}∫_{∪𝔟^a_j}ΦdN_j → B, F_j^{−1}∫_{𝓔_j}ΦdN_j → m := 1−B ≥ 0, N_j(𝓔_j) → 0, Φ ≥ C^{−1}R_jF_j on 𝓔_j,

and integrals of continuous functions that are O(1+|t|) over 𝔟^a_j converge to the integrals with respect to β^a.

## 4. The limit laws

**Lemma 3.** Let a ≠ b. The image of β^a under (u,t) ↦ (u,t_b) is the image of ν_a⊗ω under (u,ℓ) ↦ (u,ℓu), where ω is a Dirac measure on Hom(P_a,P_b).
*Proof.* For a probability measure ω on Hom(P_a,P_b) let 𝒮ω be the law of the map ℓ with ℓu_i = ℓ_iu_i, i = 1,…,m_a, where ℓ_i ~ ω and (u₁,…,u_{m_a}) ~ Z_a^{−1}|det_a|dν_a^{m_a} are independent; let 𝒯ω be the law of the map ℓ with n_i·ℓy = n_i·ℓ_iy for all y ∈ P_a, i = 1,…,m_b, where ℓ_i ~ ω and (n₁,…,n_{m_b}) ~ (g_bZ_b)^{−1}|det_b|d(ν_b^*)^{m_b} are independent. (𝒮 = 1 if m_a = 1, 𝒯 = 1 if m_b = 1.)
*Step 1: ω exists and ω = 𝒯𝒮ω.* Let ψ be an even continuous function on S(P_a)×P_b with compact support and Φ_j(v) = |v_a|ψ(v_a/|v_a|,v_b/(F_j|v_a|)), Φ_j = 0 for v_a = 0. Then |Φ_j(v)| ≤ C|v_a|. Apply (1.1). The right side c_j∫Φ_jdN_j tends to c_L∫ψ(u,t_b)dβ^a. On the left side we split according to the sets 𝔟^c that contain the vectors v_il. The contribution of vectors outside ∪𝔟^c tends to 0. For vectors in ∪P_c, T_a ≠ 0 only in the *main classes* of Section 1: m_c of the n_i belong to each c ≠ a and m_a−1 to a. As |T_a| is continuous, all other classes contribute o(1).
In a main class write v_il = (u,F_jt) in the coordinates of its block. For bounded t's all quantities are polynomials: n_i = n_i⁰+F_jn_i¹+O(F_j²), T = T⁰+F_jT¹+O(F_j²), T⁰ ∈ P_a. Let n_i⁰ ∈ P_b; there are m_b such i. The i-th tuple contains m_a vectors v = u+F_jt from the block a. From n_i·v = 0 we get (n_i¹)_a·u = −n_i⁰·t_b(v). If n_i⁰ ≠ 0, these vectors u are a basis of P_a; let ℓ^{(i)} ∈ Hom(P_a,P_b) be the map with ℓ^{(i)}u = t_b(v) for them. Then (n_i¹)_a·y = −n_i⁰·ℓ^{(i)}y for y ∈ P_a.
From T·n_i = 0 we get T¹_b·n_i⁰ = −T⁰·(n_i¹)_a = n_i⁰·ℓ^{(i)}T⁰. So T¹_b = ℓT⁰, where ℓ is the map with n_i⁰·ℓy = n_i⁰·ℓ^{(i)}y for these m_b indices (the n_i⁰ are a basis of P_b if T⁰ ≠ 0).
Hence Φ_j(T) → |T⁰|ψ(T⁰/|T⁰|,ℓT⁰/|T⁰|); near T⁰ = 0 we use |Φ_j(T)| ≤ C|T_a|, and the parts with large t are uniformly small by tightness. |T⁰| is the product of the |det_c| of the complete blocks of all tuples, of |det_c(⋆_c(…))| for the normals in P_c, c ≠ a, and of |⋆_a(…)| for the normals in P_a. So in the limit the ℓ^{(i)} are independent, each obtained from m_a independent vectors with the law β^a and the weight |det_a|; the n_i⁰ have the law ν_b^* with the weight |det_b|; and the direction of T⁰ has the law given by the image of (ν_a^*)^{m_a−1} under ⋆_a, which is g_aν_a, and is independent of ℓ.
Let ω' be the law of ℓ^{(i)} and ω = 𝒯ω' the law of ℓ. All main classes give the same law, and with ψ = ψ(u) the total constant is c_L. So ∫ψ(u,t_b)dβ^a = ∬ψ(u,ℓu)dν_a(u)dω(ℓ). This is the first claim, and then ω' = 𝒮ω. Moreover ∬|ℓu|dν_adω = ∫|t_b|dβ^a < ∞, so ∫|ℓ|dω < ∞.
*Step 2: ω is a Dirac measure.* 𝒮 and 𝒯 commute with translations of ω, so let ω have mean 0. Let 𝒩(ω) = ∭|n·ℓu|dω(ℓ)dν_a(u)dν_b^*(n). For fixed n the linear forms u ↦ n·ℓu transform under 𝒮 as in Lemma 2 with ν = ν_a, and for fixed u the forms n ↦ n·ℓu transform under 𝒯 as in Lemma 2 with ν = ν_b^*. (By Lemma 2 for 𝒮 these forms have finite first moments and mean 0 for almost all u.) So 𝒩(ω) = 𝒩(𝒯𝒮ω) ≥ 𝒩(𝒮ω) ≥ 𝒩(ω), with equality everywhere.
One of the blocks a, b is not exceptional. If it is b, then m_b ≥ 2, ν_b^* has no isolated line, and Lemma 2 gives ℓu = 0 for ν_a-almost all u and 𝒮ω-almost all ℓ; so 𝒮ω = δ₀ and ω = 𝒯𝒮ω = δ₀. If it is a, Lemma 2 gives n·ℓu = 0 for ω-almost all ℓ, all u and ν_b^*-almost all n; so ω = δ₀. ∎

**Only escaping mass.** By Lemma 3 t_b = ℓ_abu β^a-almost everywhere with fixed ℓ_ab. Use (3.1) with A_ba = −ℓ_ab. On 𝔟^a_j the b-component of (1+F_jA)v is v_b−F_jℓ_abv_a+O(R_jF_j²), and Φ ≤ Σ_{b≠a}H_b; on 𝓔_j we have Φ((1+F_jA)v) ≤ Φ(v)+CF_j. By (3.2)

1 ≤ Σ_a∫Σ_{b≠a}H_b(t_b−ℓ_abu)dβ^a+m = m, so m = 1 and B = 0.

## 5. One vector off the blocks

Let w ∈ R^d, and let G(w) be γ^d times the sum over the (d−1)² places of the integral of Φ(T), where w stands at this place and the other vectors are integrated with respect to N₀.

**Lemma 4.** G(w) = c_LΣ_{a<b}m_am_b(Z_aZ_b)^{−1}I_ab(w), where

I_ab(w) = ∫min(|w_a·X_a||X_b·Y_b|H_a(Y_a), |w_b·X_b||X_a·Y_a|H_b(Y_b))dν_a^*(X_a)dν_a(Y_a)dν_b^*(X_b)dν_b(Y_b).

*Proof.* Let w be in the i-th tuple. If Φ(T) ≠ 0, then T has at least two non-zero block components, and so has n_i (the other normals lie in blocks; if n_i did, too, T would lie in a block). n_i is orthogonal to the d−2 other vectors of the tuple, which lie in blocks and are independent. So there are exactly two blocks a, b with m_a−1 and m_b−1 vectors, all others are complete, and x·n_i = det(x,w,…) gives n_i = Π(±(w_b·X_b)X_a±(w_a·X_a)X_b), where X_a, X_b are the ⋆ of these vectors and Π is the product of the |det_c| of the complete blocks.
In the same way the d−2 other normals must consist of complete blocks c ≠ a,b and of m_a−1 vectors in P_a and m_b−1 vectors in P_b (otherwise T has at most one non-zero component), and T = Π'(±(w_a·X_a)(X_b·Y_b)Y_a±(w_b·X_b)(X_a·Y_a)Y_b), where Y_a, Y_b are the ⋆ of the last vectors. So Φ(T) = |Π'|min(…) with the minimum in I_ab.
*The constant.* There are Dm_am_b ways to distribute the places of the i-th tuple, w included, and Dm_am_b ways for the normals, n_i included. Another normal in P_c has Dm_c distributions and the weight 𝒵/Z_c. X_a, X_b have the laws ν_a^*, ν_b^*, and Y_a, Y_b have the laws g_aν_a, g_bν_b. So the coefficient of I_ab is

γ^d(Dm_am_b)²Π_{c≠a,b}[(Dm_c𝒵/Z_c)^{m_c}g_cZ_c·Z_c]·(Dm_a𝒵/Z_a)^{m_a−1}(Dm_b𝒵/Z_b)^{m_b−1}g_ag_b = γ^dD^d𝒵^{d−2}m_am_bΠ_c(m_c^{m_c}g_cZ_c^{1−m_c})Π_{c≠a,b}Z_c,

and by (1.2) this is c_Lm_am_b/(Z_aZ_b). ∎

**Lemma 5.** There is κ₁ > 0 such that G_ab(w) := c_Lm_am_b(Z_aZ_b)^{−1}I_ab(w) ≥ (1+κ₁)c_Lmin(H_a(w_a),H_b(w_b)) for all a ≠ b and all w with w_a ≠ 0 ≠ w_b. If ν_{c,j} → ν_c weakly for all c, and G_j is defined like G with ν_{c,j} in place of ν_c, but with the same Φ, then liminf_jinf{G_j(w)/Φ(w): Φ(w) ≠ 0} ≥ (1+κ₁)c_L.
*Proof.* Let a be not exceptional, X = H_a(w_a), Y = H_b(w_b). In I_ab write Y_a = u_i and X_a = ⋆_a of the other u's, with independent u₁,…,u_{m_a} ~ ν_a, and average over i; the same for b with u'₁,…,u'_{m_b} ~ ν_b and l. Let A = |det_a(u)| = |X_a·Y_a|, x_i = |det_{a,i}(w_a;u)|H_a(u_i), A' = |det_b(u')|, y_l = |det_{b,l}(w_b;u')|H_b(u'_l); so Σ_ly_l ≥ A'Y by the triangle inequality. Then
m_am_bI_ab = ∫Σ_{i,l}min(A'x_i,Ay_l) ≥ ∫Σ_imin(A'x_i,AΣ_ly_l) ≥ ∫A'Σ_imin(x_i,AY) = Z_b∫G(w_a,Y;u)dν_a^{m_a} ≥ (1+κ₁)Z_aZ_bmin(X,Y) by Lemma 1. This is the first claim.
For the second one, G_j(w) is a sum over the pairs a<b of integrals G_{ab,j}(w) of min(|w_a·X_a|α, |w_b·X_b|α') with continuous nonnegative functions α, α' of the other vectors, with respect to products of the ν_{c,j}. As Σ_{a<b}min(H_a(w_a),H_b(w_b)) ≥ Φ(w) (take the pairs that contain the largest H_b(w_b)), it suffices to show for each pair that along any sequence w^{(j)} with non-zero components the quotient of G_{ab,j} by min(H_a(w_a),H_b(w_b)) has a liminf ≥ (1+κ₁)c_L.
By homogeneity and symmetry let |w_a^{(j)}| = 1, |w_b^{(j)}| ≤ 1, w_a^{(j)} → p. If w_b^{(j)} → q ≠ 0, the quotient converges to the one for ν_c. If w_b^{(j)} → 0, let w_b^{(j)}/|w_b^{(j)}| → q. After division by |w_b^{(j)}| the first entry of the minimum tends to ∞ uniformly on {|p·X_a|α > ζ}. So the liminf of G_{ab,j}/|w_b^{(j)}| is at least the integral of 1{|p·X_a|α > 0}|q·X_b|α' (let ζ → 0), and this is lim_{r→0}G_ab(p+rq)/r ≥ (1+κ₁)c_LH_b(q). ∎

## 6. End of the proof

Apply (1.1) to K_j and Φ. The right side is c_jF_j = (c_L+o(1))F_j. On the left side all terms are nonnegative. Keep only the families of vectors with exactly one vector w in 𝓔_j and all others in ∪𝔟^a_j; the (d−1)² places of w give disjoint sets. Let ν_{a,j} be the image of N_j|_{𝔟^a_j} under v ↦ v_a; ν_{a,j} → ν_a. If each v ∈ 𝔟^a_j is replaced by v_a, then Φ(T) changes at most by C times the sum of |v−v_a| over these vectors, and ∫_{𝔟^a_j}|v−v_a|dN_j ≤ CF_j. So by Lemma 5, (3.2) and m = 1

(c_L+o(1))F_j ≥ ∫_{𝓔_j}[G_j(w)−CF_j]dN_j(w) ≥ ∫_{𝓔_j}Φ(w)[(1+κ₁−o(1))c_L−C/R_j]dN_j(w) = (1+κ₁)c_LF_j(1−o(1)).

For large j this is a contradiction. So for K close to L, K is a linear image of a direct sum of zonoids Q'_a in the blocks, and these are solutions. By the construction the linear maps tend to 1, so Q'_a → Q_a. ∎

*Proof of the corollary.* Take the C_i and E_i as separate blocks and [−1,1]^r as one block. ν has no isolated line for a planar body that is not a parallelogram and for an ellipsoid of dimension ≥ 2. All planar bodies Q' = −Q' and all segments are solutions. A solution in R³ close to an ellipsoid is an ellipsoid (ninth pass), and a solution in R³ close to the cube is a prism, that is, a direct sum of a planar body and a segment up to a linear map (`constructor_A2.md`). ∎

## 7. Remarks and tests

1. The assumption on the segments is necessary: two segments in different summands span a plane, in which every symmetric convex body is a solution. There the factor in Lemma 5 is exactly 1 for w in this plane.
2. For the question whether direct sums of balls, planar bodies and segments are the only solutions, Theorem C gives a local answer: near such a sum new solutions can only come from the single summands, i.e. from solutions near a ball B^m, m ≥ 4, or near a cube [−1,1]^r, r ≥ 4.
3. For d = 3 and L = C⊕[−1,1] this is Theorem 1 of `constructor_A.md` with a simplified proof (κ₁ from the monotonicity of R in y; the contradiction in Lemma 2 from the sum of three numbers ±e).
4. *Tests* (d = 4; evidence only). `one_vector_d4.py`: G(w)/(c_LΦ(w)) from the definition, c_L = 16|L|²: 1.0000 for two parallelograms and w in the plane of two generating segments; 4/3 for hexagon + parallelogram and 16/9 for two hexagons with the same w; larger for random w. The formula T¹_b = ℓT⁰ for 200 random families of 9 vectors, F = 10⁻⁶: relative error ≤ 10⁻⁸. `one_vector_blocks.py`: for Q ⊂ R³ a prism over a hexagon and L = Q⊕[−1,1], the formula of Lemma 4 agrees with the definition up to 10⁻¹⁵ for four random w. `two_lemmas_m3.py` (m = 3): the minimum of R(p,1) in Lemma 1 is 1.5 for four segments in general position and 1.0000 for a prism and for the cube; the quotient of the two sides in Lemma 2 was at least 1.12 for the four segments, and it is 1.0000 for the prism with ω on the isolated line and for the cube.

*Proposed text for the sheet N108 (only after the checks):* "**Splitting.** Let L ⊂ ℝ^d be a direct sum of solutions, at most one of which has a segment as a direct summand. Then every solution close to L is a linear image of a direct sum of solutions of the same dimensions. For example, near a direct sum of planar bodies (no parallelograms), three-dimensional ellipsoids and at most three segments all solutions are of the same kind."

## Errata after the audit
Added at the record, 22 December 2026, 15:05 PT. The text above is the audited version (md5 4dcd9d9a5722ca79e1506e6515248b08). No step of a proof is changed. F1–F7 are the numbers of `audit_hostile_A3.md`.
1. *Section 0 (F1).* Direct sums of solutions are solutions because Π(K⊕M) = |M|ΠK⊕|K|ΠM and c = |ΠQ|/|Q| for every solution Q; so both summands get the same constant.
2. *Sections 3 and 6 (F2).* For "Q'_a → Q_a if K → L" start from the assumption that F_j > 0 for infinitely many j; the proof uses nothing else. So F_j = 0 for all large j, and (1+A_j)K_j is a direct sum in the blocks, with A_j → 0.
3. *Corollary (ii) (F3).* The case r = 3 uses that solutions in R³ close to a parallelepiped are prisms (Theorem A of `constructor_A2.md`). That statement is not on record; so only r ≤ 2 is recorded.
4. *Remark 1 (F4).* Read "cannot be omitted" instead of "is necessary". In some cases the conclusion holds although two summands have a segment summand.
5. *Remark 4 (F5).* The values 1.5 and 1.12 belong to the four segments e₁, e₂, e₃, e₁+e₂+e₃; for a short fourth segment both tend to 1.
6. *Title (F6).* The title is not proved near cubes of dimension at least 3, and it is false near a square.
7. *Remark 2 (F7).* Near the ball B^m, m ≥ 4, the solutions are known under regularity assumptions (Saroglou–Zvavitch 2017, Ivaki 2018). Open is closeness in the Banach–Mazur distance.
