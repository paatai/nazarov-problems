Curated by Paata Ivanisvili

# Blind reconstruction A (N099, level 1): boundary points near which a harmonic function changes sign, square Dini condition

Input: `blind_statements_A.md` (md5 fccffa8221422039935fa9d3a8138d7f) and the rules only. No other file of the folder, no folder or paper `boundary-*`, not the sheet N099, no git history. Work of 22 December 2026: task received 04:10 PT, proof complete in outline 04:23 PT, written down 04:30 PT; only after that the sources of the two imported theorems were opened and the literature was searched (Section 9).

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (covering bound t^{−(d−2)}, finite measure, rectifiability) | **VALID**, Sections 1–7 |
| Theorem 2 (points of finite doubling index) | **VALID**, Section 7 |
| Theorem 3 (dimension ≤ d−2+C_Λτ² for small Lipschitz constant) | **VALID**, Section 7 |

No correction of the statements is needed. Level 1, no hints.

**Route.** At p ∈ ∂Ω and scale r the function is, up to an error that is *linear* in the flatness τ of ∂Ω at this scale, an odd harmonic function in a half-space. So its homogeneous parts of low and of high degree satisfy a linear recursion over the dyadic scales, one family growing and the other decaying geometrically relative to the middle one. Hence at each p the degree can only decrease with the scale, and in the range of scales with degree l the squared distances of h to the homogeneous functions of degree l have a sum ≤ C(b)+CΣτ², where C(b) → 0 if one stays b scales away from the transitions. No monotone frequency is used; the doubling index itself has errors of first order in τ, whose sum may diverge. These squared distances bound the β-numbers of measures on 𝒵 with k = d−2 (a homogeneous function of degree ≥ 2 that vanishes on a hyperplane is invariant in at most d−2 directions). Then induction on the degree: around each x ∈ 𝒵 take the ball at the scale at which the degree drops; in it the degree is ≤ l−1 for all points; the packing Σr_j^{d−2} ≤ C of these balls follows from the discrete Reifenberg theorem. Near a point where the degree drops, the points with much smaller radii lie near a (d−3)-plane and have small total mass; this gives the small constant which the theorem requires. For Theorem 3 the same estimate is used over c/τ² scales and iterated.

## 1. Setting

k := d−2 ≥ 1. C, c denote positive constants that depend only on d and Λ (C(d): only on d); they may change. r_i := 2^{−i}R. B₁⁺ = {y ∈ B₁ : y_d > 0}, P⁺ := P·1_{y_d>0}. h̃ := h in Ω, h̃ := 0 outside. |h̃| is continuous and subharmonic in balls in which h vanishes on ∂Ω.

**Definition (S).** Let Λ ≥ 1, 0 < τ_* ≤ 1/1000. The data (Ω, h, p₀, R, n, (τ_i)_{i≥0}) satisfy (S) if, with Γ := ∂Ω∩B(p₀,4R),
(S1) for every p ∈ Γ there is a unit vector n_p, continuous in p, such that for all i ≥ 0, in an orthonormal frame centred at p with last vector n_p: Ω∩B(p,8r_i) = {y ∈ B(p,8r_i) : y_d > g(y′)} with g(0) = 0, Lip g ≤ τ_i ≤ τ_*;
(S2) h ∈ C(Ω̄) is harmonic in the domain Ω, h ≢ 0, h = 0 on ∂Ω∩B(p₀,12R), and N_h(p,s) ≤ Λ for p ∈ Γ, 0 < s ≤ 4R.
𝒵 := {p ∈ Γ : h has a zero in Ω∩B(p,s) for every s > 0}.

The number τ_* will be decreased finitely many times, always depending on d, Λ only. For p ∈ Γ let O_p be a rotation with O_pe_d = n_p, and
 h_{p,r}(y) := h̃(p+rO_py), m(p,r) := ‖h_{p,r}‖_{L²(B₁)} = (r^{−d}H_h(p,r))^{1/2} > 0.
By (S2), m(p,2r) ≤ Cm(p,r) for r ≤ 4R, and trivially m(p,r) ≤ 2^{d/2}m(p,2r).

𝓗_l is the space of homogeneous harmonic polynomials of degree l that are odd in y_d; 𝓗₀ = {0}, 𝓗₁ = ℝy_d. For l ≠ l′ the functions P⁺ (P ∈ 𝓗_l) and Q⁺ (Q ∈ 𝓗_{l′}) are orthogonal in L²(B₁), since PQ is even in y_d and P, Q are orthogonal in L²(B₁). An odd harmonic function v in B_ϱ is v = Σ_{l≥1}P_l with P_l ∈ 𝓗_l, and ‖v⁺‖²_{L²(B_t)} = Σ_l t^{2l+d}‖P_l⁺‖²_{L²(B₁)} for t < ϱ. Let Π_j be the orthogonal projection of L²(B₁) onto {P⁺ : P ∈ 𝓗₁⊕…⊕𝓗_j}, Π₀ = 0. These spaces, and the norms below, do not depend on the choice of O_p. For p ∈ Γ put
 L_j(p,r) = ‖Π_jh_{p,r}‖, U_j(p,r) = ‖h_{p,r}−Π_jh_{p,r}‖, ρ_j(p,r) = L_j/U_j ∈ [0,∞], e_l(p,r) = dist_{L²(B₁)}(h_{p,r}, {P⁺ : P ∈ 𝓗_l})/m(p,r).
L_j²+U_j² = m². ρ_j is non-decreasing in j, and continuous in p.

## 2. Approximation with a linear error, and the recursion over the scales

**Lemma 1.** *Let (S) hold, p ∈ Γ, r = r_i. There is an odd harmonic function v in B₄ with sup_{B₂}|h_{p,r}−v⁺| ≤ Cτ_im(p,r).*

*Proof.* Write u = h_{p,r}, τ = τ_i, D = {y ∈ B₈ : y_d > g(y′)} (rescaled), a := 8τ ≥ sup|g|. Let M = sup_{B₆}|u|. By subharmonicity and three doublings M ≤ C(d)‖u‖_{L²(B₈)} ≤ Cm(p,r).
(1) *|u(y)| ≤ C(d)M(y_d+a)⁺ in B₅.* D∩B₆ lies in E = B₆∩{y_d > −a}. Let w be the bounded harmonic function in E with boundary values M on ∂B₆∩{y_d > −a} and 0 on {y_d = −a}. By the maximum principle |u| ≤ w in D∩B₆. By odd reflection in {y_d = −a}, w extends to a harmonic function in the ball of radius 6−a about (0,−a), bounded by M. So |∇w| ≤ C(d)M in B₅∩{y_d ≥ −a}, and w = 0 for y_d = −a.
(2) Let B* = B(ae_d,4)∩{y_d > a} ⊂ D∩B₅. Let w₁ be the bounded harmonic function in B* with boundary values u on the flat part and 0 on the spherical part. By (1), |w₁| ≤ C(d)Ma. V := u−w₁ is bounded by C(d)M and has boundary values 0 on the flat part, so it extends by odd reflection in {y_d = a} to a harmonic function V in B(ae_d,4). Put v(y) := V(y+ae_d), y ∈ B₄; v is odd in y_d, |v| ≤ C(d)M, and |∇v|, |∇V| ≤ C(d)M in B₃.
(3) Let y ∈ B₂. If y_d > a, then |u−v| ≤ |w₁|+|V(y)−V(y+ae_d)| ≤ C(d)Ma. If −a < y_d ≤ a, then |u(y)| ≤ C(d)Ma by (1), and |v⁺(y)| ≤ C(d)Ma, because v = 0 on {y_d = 0}. If y_d ≤ −a, both functions vanish. ∎

**Lemma 2.** *There are J ∈ ℕ and C₀ ≥ 1, depending on d, Λ, such that the following holds if C₀τ_* ≤ 1/12. Let p ∈ Γ, 0 ≤ j ≤ J and ρ_i := ρ_j(p,r_i).*
(a) *If ρ_i < 1, then ρ_i ≤ ⅔ρ_{i+1}+C₀τ_i.*
(b) *If ρ_i ≥ 1, then ρ_{i+1} ≥ 1 and ρ_{i+1}^{−1} ≤ ⅔ρ_i^{−1}+C₀τ_i.*
(c) *ρ_J(p,r_i) ≥ 1 for all i ≥ 0.*

*Proof.* Let r = r_i, m = m(p,r), v from Lemma 1, v⁺ = ΣP_l⁺ in B₁. As h_{p,r/2}(y) = h_{p,r}(y/2), and P_l(y/2) = 2^{−l}P_l(y), Lemma 1 gives
 L_j(p,r/2) ≥ 2^{−j}L_j(p,r)−C₁τ_im, U_j(p,r/2) ≤ 2^{−j−1}U_j(p,r)+C₁τ_im. (2.1)
(c) U_J(p,r) ≤ ‖Σ_{l>J}P_l⁺‖_{L²(B₁)}+Cτ_im ≤ 2^{−J−1−d/2}‖v⁺‖_{L²(B₂)}+Cτ_im ≤ (C2^{−J}+Cτ_*)m ≤ m/√2 for a suitable J and small τ_*. Fix this J, let C₂ = 2^{J+2}C₁, so that √2·2^{j+1}C₁ ≤ C₂ for j ≤ J, and let C₀ ≥ C₂ be so large that C₀τ_* ≤ 1/12 implies the smallness of τ_* just used. In particular C₂τ_i ≤ 1/12.
(a) Now L_j < U_j =: U at r, so m ≤ √2U. By (2.1), L_j(p,r) ≤ 2^jL_j(p,r/2)+C₂τ_iU and U_j(p,r/2) ≤ 2^{−j−1}(1+C₂τ_i)U. If U_j(p,r/2) = 0, then ρ_{i+1} = ∞. Otherwise ρ_i ≤ 2^jL_j(p,r/2)/U+C₂τ_i ≤ ½(1+C₂τ_i)ρ_{i+1}+C₂τ_i.
(b) Now m ≤ √2L, L := L_j(p,r). By (2.1), L_j(p,r/2) ≥ 2^{−j}(1−C₂τ_i)L and U_j(p,r/2) ≤ 2^{−j−1}(U_j(p,r)+C₂τ_iL). So ρ_{i+1}^{−1} ≤ ½(ρ_i^{−1}+C₂τ_i)/(1−C₂τ_i) ≤ ⅔(ρ_i^{−1}+C₂τ_i) ≤ ⅔(1+1/12) < 1. ∎

**Transition indices.** For p ∈ Γ, 0 ≤ j ≤ J let T_j(p) := min{i ≥ 0 : ρ_j(p,r_i) ≥ 1} ∈ {0,1,2,…,∞}. By (b), ρ_j(p,r_i) ≥ 1 if and only if i ≥ T_j(p). As ρ_j increases with j,
 ∞ = T₀(p) ≥ T₁(p) ≥ … ≥ T_J(p) = 0.
Let σ_i := Σ_{q≥0}(⅔)^{|q−i|}τ_q ≤ 5τ_*. Iterating (a) for i < T_j and (b) for i ≥ T_j:
 ρ_j(p,r_i) ≤ (⅔)^{T_j−1−i}+C₀σ_i (i < T_j; the first term is 0 if T_j = ∞), ρ_j(p,r_i)^{−1} ≤ (⅔)^{i−T_j}+2C₀σ_i (i ≥ T_j). (2.2)
If 1 ≤ l ≤ J and T_l(p) ≤ i < T_{l−1}(p) ("p has degree l at the scale r_i"), then h_{p,r}−(Π_l−Π_{l−1})h_{p,r} = (1−Π_l)h_{p,r}+Π_{l−1}h_{p,r}, so e_l ≤ U_l/L_l+L_{l−1}/U_{l−1} and
 **e_l(p,r_i) ≤ (⅔)^{i−T_l(p)}+(⅔)^{T_{l−1}(p)−1−i}+3C₀σ_i** (T_l(p) ≤ i < T_{l−1}(p)). (2.3)
By Cauchy–Schwarz σ_i² ≤ 5Σ_q(⅔)^{|q−i|}τ_q², hence for every n ∈ ℕ
 Σ_{i≤n}σ_i² ≤ 25Σ_{q≤n}τ_q²+30τ_*². (2.4)

## 3. Three consequences of compactness

**Lemma 3.** *Let (S) hold for data with index ν, with the same Λ and with τ_*^{(ν)} → 0. Let q_ν ∈ ∂Ω_ν∩B(p₀^ν,2R_ν), i_ν → ∞, s_ν = 2^{−i_ν}R_ν. For a subsequence, V_ν(y) := h̃_ν(q_ν+s_νO_{q_ν}y)/m(q_ν,s_ν) converges in L²(B_ϱ) for every ϱ < ∞ to V⁺, where V ≢ 0 is an odd harmonic polynomial of degree ≤ J. If x_ν ∈ ∂Ω_ν and |x_ν−q_ν| ≤ As_ν, then for a further subsequence s_ν^{−1}O_{q_ν}^{−1}(x_ν−q_ν) → x̂ ∈ {y_d = 0}, and for all fixed Q ∈ ℤ, j, l ≤ J the numbers ρ_j(x_ν,2^Qs_ν), e_l(x_ν,2^Qs_ν) converge to the corresponding numbers of V at x̂, i.e. those formed with y ↦ V⁺(x̂+2^Qy).*

*Proof.* Fix Q ∈ ℕ. For large ν the scale 2^Qs_ν is admissible, m(q_ν,2^Qs_ν) ≤ C^Qm(q_ν,s_ν), and by Lemma 1 V_ν(2^Q·) differs on B₂ by at most CC^Qτ_*^{(ν)} from v_ν⁺ with v_ν odd and harmonic in B₄, bounded in L²(B₂). A subsequence of v_ν converges locally uniformly in B₂. The limits for different Q fit together to an odd harmonic function V on ℝ^d with ‖V⁺‖_{L²(B_{2^Q})} ≤ C^{Q+1}; so V is a polynomial. V ≢ 0, as ‖V⁺‖_{L²(B₁)} = 1. By Lemma 2(c), ρ_J(V;0,2^Q) ≥ 1 for all Q, so deg V ≤ J. By (S1) |(x_ν−q_ν)·n_{q_ν}| = o(s_ν), so x̂_d = 0. On B(q_ν,10(1+A)s_ν) the domain Ω_ν is o(s_ν)-close to the half-spaces with normals n_{q_ν} and n_{x_ν} (through q_ν and x_ν); so n_{x_ν}−n_{q_ν} → 0 and, for a subsequence, O_{q_ν}^{−1}O_{x_ν} → O with Oe_d = e_d. So h̃_ν(x_ν+2^Qs_νO_{x_ν}·)/m(q_ν,s_ν) → V⁺(x̂+2^QO·) in L²(B₁). The norm of the limit is positive, as V is a non-zero polynomial. Projections are continuous and the spaces 𝓗_l are invariant under O. ∎

**Lemma 4 (neighbours).** *There are K₂ ∈ ℕ, τ_* > 0 (d, Λ) such that under (S): if x ∈ ∂Ω∩B(p₀,2R), 1 ≤ j ≤ J and T_j(x) ≤ i, then T_j(x′) ≤ i+K₂ for all x′ ∈ ∂Ω∩B(x,r_{i+K₂}).*

*Proof.* Otherwise there are data with K₂ = ν, τ_*^{(ν)} → 0, points x_ν, x′_ν and indices i_ν with T_j(x_ν) ≤ i_ν, |x′_ν−x_ν| ≤ s_ν := r_{i_ν+ν}, ρ_j(x′_ν,s_ν) < 1. Apply Lemma 3 with q_ν = x_ν. For fixed Q ≥ 0, (2.2) gives ρ_j(x_ν,2^Qs_ν)^{−1} ≤ (⅔)^{ν−Q}+10C₀τ_*^{(ν)} → 0. So U_j(V;0,2^Q) = 0, i.e. deg V ≤ j. Then y ↦ V(x̂+y), x̂ = lim s_ν^{−1}O^{−1}(x′_ν−x_ν) ∈ {y_d = 0}, is an odd harmonic polynomial of degree ≤ j, too. So U_j(V;x̂,1) = 0 and ρ_j(x′_ν,s_ν) → ∞, a contradiction. ∎

**Lemma 5.** *If τ_* is small (d, Λ) and (S) holds, then T₁(x) = ∞ for every x ∈ 𝒵.*

*Proof.* Let T₁(x) < ∞. By (2.2), for large i, ρ₁(x,r_i)^{−1} ≤ ε, where ε = ε(d) is fixed below and 20C₀τ_* ≤ ε. So h_{x,r_i} = αy_d⁺+w with ‖w‖ ≤ ε‖αy_d⁺‖ in L²(B₁), and H_h(x,r_i)/H_h(x,r_{i+1}) ≤ ((1+ε)/(2^{−(d+2)/2}−ε))² ≤ 2^{d+3} for ε = ε(d) small. So N_h(x,r_{i+1}) ≤ (d+3)log 2, and by Lemma A (Ω is τ_*-flat in B(x,2r_{i+1}), τ_* ≤ τ₁) h has no zero in Ω∩B(x,θr_{i+1}). So x ∉ 𝒵. ∎

**Lemma 6 (points near a transition).** *Let a₁ ∈ ℕ, 0 < η < 1. There are N₀ ∈ ℕ and τ_* > 0 (depending on d, Λ, a₁, η) such that under (S): let 2 ≤ l ≤ J, i ≥ 0, x₀ ∈ 𝒵∩B(p₀,2R) with T_{l−1}(x₀) ≤ i, and let S ⊂ Γ∩B(x₀,2^{a₁}r_i) be a set with T_l(x) ≤ i−N₀ and T_{l−1}(x) ≥ i+N₀ for all x ∈ S. Then S lies in the ηr_i-neighbourhood of a (k−1)-dimensional affine plane.*

*Proof.* Otherwise there are data with N₀ = ν, τ_*^{(ν)} → 0 and sets S_ν ≠ ∅ that do not lie in such a neighbourhood. Then i_ν ≥ ν. Apply Lemma 3 with q_ν = x₀^ν, s_ν = r_{i_ν}. For a subsequence the sets s_ν^{−1}O^{−1}(S_ν−x₀^ν) converge in the Hausdorff distance to a compact set Ŝ ⊂ {y_d = 0}. If Ŝ were contained in a (k−1)-dimensional affine plane, S_ν would lie in the ηs_ν-neighbourhood of one for large ν. So Ŝ contains affinely independent points x̂₀, …, x̂_k. Each is a limit of points x_ν ∈ S_ν, and by (2.3), for fixed Q ∈ ℤ, e_l(x_ν,2^Qs_ν) ≤ (⅔)^{ν−|Q|}+(⅔)^{ν−1−|Q|}+15C₀τ_*^{(ν)} → 0. So V(x̂_q+·) ∈ 𝓗_l for q = 0, …, k. By Euler's identity (y−x̂_q)·∇V(y) = lV(y) for all q; hence (x̂_q−x̂₀)·∇V ≡ 0. So V is invariant under the translations by the k-dimensional space W spanned by the x̂_q−x̂₀, W ⊂ {y_d = 0}. Let e ⊥ W be a unit vector in {y_d = 0} and s = (y−x̂₀)·e. Then V is a harmonic function of (s,y_d), homogeneous of degree l and odd in y_d: V = c·Im(s+iy_d)^l, c ≠ 0.
The point x₀^ν corresponds to y = 0; let s₀ = −x̂₀·e. If s₀ ≠ 0, then ∂_{y_d}V(0) = cls₀^{l−1} ≠ 0, so V = αy_d+(terms of degree ≥ 2) with α ≠ 0, and ρ₁(V;0,2^{−Q}) → ∞ as Q → ∞. Fix Q with ρ₁(V;0,2^{−Q}) > 1. For large ν, ρ₁(x₀^ν,2^{−Q}s_ν) ≥ 1, so T₁(x₀^ν) < ∞, and x₀^ν ∉ 𝒵 by Lemma 5, a contradiction. So s₀ = 0, and V ∈ 𝓗_l. Then L_{l−1}(V;0,1) = 0, so ρ_{l−1}(x₀^ν,s_ν) → 0 and T_{l−1}(x₀^ν) > i_ν for large ν, a contradiction to T_{l−1}(x₀) ≤ i. ∎

(For k = 1 a (k−1)-plane is a point.)

## 4. The β-numbers

For a finite Borel measure μ let β_μ(y,s)² = inf_L s^{−k−2}∫_{B(y,s)}dist(x,L)²dμ(x), L over the k-planes.

**Lemma 7.** *There are ε_β > 0, C_β, τ_* (d, Λ) such that under (S): let 2 ≤ l ≤ J, y ∈ ∂Ω∩B(p₀,2R), 16s ≤ r_i < 32s, and let μ be a finite Borel measure on ∂Ω∩B(y,s) with e_l(x,r_i) ≤ ε_β for μ-almost all x. Then β_μ(y,s)² ≤ C_βs^{−k}∫e_l(x,r_i)²dμ(x).*

*Proof.* Let r = r_i, μ ≠ 0, m = m(y,r), A = B(y+4sn_y,s), A₂ = B(y+4sn_y,2s). In the frame of y the boundary is at height ≤ 8rτ_* ≤ 256τ_*s ≤ s/2 in B(y,8r). So every ball B(w,s), w ∈ A₂, lies in Ω. Let x ∈ ∂Ω∩B(y,s). For w ∈ A₂ the point w−(s/2)n_x lies in Ω∩B(x,8r), so (w−x)·n_x > s/2−256τ_*s ≥ 0. Let P ∈ 𝓗_l give the best approximation in the definition of e_l(x,r), and q_x(w) = P(O_x^{−1}(w−x)/r). Then ‖h−q_x‖_{L²(A₂)} ≤ r^{d/2}e_l(x,r)m(x,r), because A₂ ⊂ B(x,7s) ⊂ B(x,r). h−q_x is harmonic in A₂, so on A
 |h−q_x| ≤ C(d)e_l(x,r)m(x,r), |∇(h−q_x)| ≤ C(d)s^{−1}e_l(x,r)m(x,r).
q_x is homogeneous of degree l about x: (w−x)·∇q_x(w) = lq_x(w). As m(x,r) ≤ Cm (B(x,r) ⊂ B(y,2r)),
 |(w−x)·∇h(w)−lh(w)| ≤ C e_l(x,r)m (w ∈ A, x ∈ ∂Ω∩B(y,s), e_l(x,r) ≤ 1). (4.1)
Let ⨍ = |μ|^{−1}∫, x̄ = ⨍x dμ, and let λ₁ ≥ … ≥ λ_d ≥ 0, v₁, …, v_d be eigenvalues and orthonormal eigenvectors of v ↦ ⨍((x−x̄)·v)²dμ. With the plane x̄+span(v₁,…,v_k), β_μ(y,s)² ≤ s^{−k−2}|μ|(λ_{d−1}+λ_d) ≤ 2s^{−k−2}|μ|λ_{d−1}. For w ∈ A and q ≤ d−1, since ⨍(x−x̄)·v_q dμ = 0,
 λ_qv_q·∇h(w) = ⨍((x−x̄)·v_q)(x−x̄)·∇h(w)dμ(x) = ⨍((x−x̄)·v_q)[(x−w)·∇h(w)+lh(w)]dμ(x).
Cauchy–Schwarz and (4.1): λ_q|v_q·∇h(w)|² ≤ Cm²⨍e_l(x,r)²dμ. Summing over q ≤ d−1 and averaging over A,
 λ_{d−1}⨍_AΣ_{q≤d−1}|v_q·∇h|²dw ≤ Cm²⨍e_l(x,r)²dμ. (4.2)
*Lower bound.* Take x with e_l(x,r) ≤ ε_β, and q_x, P as above; ‖P⁺‖² = m(x,r)²(1−e_l²) ≥ cm². In the frame of x and in units of r, A is a ball B(ξ,ς) with |ξ| ≤ 5/16, 1/32 < ς ≤ 1/16. The function (P,V,ξ,ς) ↦ ⨍_{B(ξ,ς)}|∇_VP|², for P ∈ 𝓗_l with ‖P⁺‖ = 1, V a (d−1)-dimensional subspace, |ξ| ≤ 1, ς ∈ [1/32,1/16], is continuous on a compact set. It has no zero: if ∇_VP = 0 on a ball, then P depends on one variable t = y·ν only, so P = c₃t^l, and ΔP = c₃l(l−1)t^{l−2} = 0 gives P = 0, as l ≥ 2. So it is ≥ c > 0, and ⨍_AΣ_{q≤d−1}|v_q·∇h|² ≥ ½cs^{−2}m²−Cε_β²s^{−2}m² ≥ c′s^{−2}m² for small ε_β. With (4.2), λ_{d−1} ≤ Cs²⨍e_l(x,r)²dμ, and the lemma follows. ∎

## 5. The packing estimate

Theorem (Naber–Valtorta) with constants δ_NV = δ(d), C_NV = C(d) as in the statements file.

**Proposition 8.** *There are N₂ ∈ ℕ, C_p, τ_* (d, Λ) such that under (S) with Σ_{i≤n}τ_i² ≤ τ_*²: let 2 ≤ l ≤ J, 0 ≤ a < n, z ∈ ∂Ω with |z−p₀|+2r_a ≤ 2R, and let x_j ∈ 𝒵∩B(z,r_a), n_j ∈ ℕ (j in a finite set 𝒥) with*
 (i) T_l(x_j) ≤ a; (ii) a+N₂ < n_j ≤ n; (iii) T_{l−1}(x_j) ≥ n_j−K₂, *with equality if* n_j < n; (iv) *the balls B(x_j,r_{n_j}/5) are disjoint.*
*Then Σ_jr_{n_j}^k ≤ C_pr_a^k.*

*Proof.* Write ϱ_j := r_{n_j}. **Constants**, chosen in this order: D₀ := max(5^kC_NV,C(d)) and D₁ = C(d)(D₀+1), dimensional (see below); b (large, depending on C_β, C₀, D₁, δ_NV, ε_β); b₁ := b+K₂+5, a₁ := b₁+1; η small (depending on b₁, D₁, δ_NV); N₀′ from Lemma 6 for (a₁,η); N₀ ≥ N₀′+K₂+b₁+4 with 2^{−N₀} ≤ η; N₂ := N₀+b+10; finally τ_*.

*Colours.* Split 𝒥 into N₀ classes according to n_j mod N₀, and each class further such that two points with the same radius ϱ in the same class have distance ≥ 2^{N₀}ϱ. By (iv) C(d)2^{N₀d}N₀ classes suffice. It is enough to treat one class; so assume

 (v) *n_i−n_j ∈ N₀ℤ, and |x_i−x_j| ≥ 2^{N₀}ϱ_j if n_i = n_j, i ≠ j.*

Let μ = Σ_j(ϱ_j/5)^kδ_{x_j}; "atoms" are the x_j.

*Small atoms near an atom.* Let n_i < n and 𝒯_i := {x_j : |x_j−x_i| < 2^{a₁}ϱ_i, n_j ≥ n_i+N₀}. By (i)–(iii), for x_j ∈ 𝒯_i: T_l(x_j) ≤ a ≤ n_i−N₀′ and T_{l−1}(x_j) ≥ n_j−K₂ ≥ n_i+N₀′, while T_{l−1}(x_i) = n_i−K₂ ≤ n_i. By Lemma 6 (with x₀ = x_i, i = n_i) 𝒯_i lies in the ηϱ_i-neighbourhood of a (k−1)-plane. So 𝒯_i is covered by C(d)(2^{a₁}/η)^{k−1} balls of radius 2ηϱ_i. (5.1)
If n_i = n, then there is no x_j with n_j ≥ n_i+N₀.

*Density.* Claim: for a+N₂ < q ≤ n and all z′ ∈ ℝ^d,
 Σ{ϱ_j^k : x_j ∈ B(z′,r_q), n_j ≥ q} ≤ D₀r_q^k. (5.2)_q
For q = n this holds by (iv) (all radii are r_n). Let q < n and suppose (5.2)_{q′} for q < q′ ≤ n. First,

 (5.3) *for 0 < ϱ ≤ 4r_q and all z″: Σ{ϱ_j^k : x_j ∈ B(z″,ϱ), n_j ≥ q, ϱ_j ≤ 5ϱ} ≤ D₁ϱ^k.*

Indeed, let q′ ∈ {q+1,…,n} be such that r_{q′} ≤ ϱ and ϱ ≤ 8r_{q′}, if there is one. The atoms with n_j ≥ q′ contribute ≤ C(d)D₀ϱ^k by (5.2)_{q′} and a covering by C(d) balls of radius r_{q′}. The other atoms have radii in (ϱ/8,5ϱ], and by (iv) their number is ≤ C(d). If there is no such q′, then ϱ < r_n, and all atoms in question have radii in (ϱ,5ϱ]; again their number is ≤ C(d).
In particular, by (5.1) and (5.3) with ϱ = 2ηϱ_i (note ϱ_j ≤ 2^{−N₀}ϱ_i ≤ ηϱ_i for x_j ∈ 𝒯_i), for n_i ≥ q
 μ(𝒯_i) ≤ C(d)(2^{a₁}/η)^{k−1}D₁(2ηϱ_i)^k ≤ κϱ_i^k, κ := C(d)D₁2^{a₁k}η. (5.4)

Now fix z′ and let μ′ be the restriction of μ to the atoms with x_j ∈ B(z′,(3/2)r_q), n_j ≥ q. The balls B(x_j,ϱ_j/5) of these atoms are disjoint and lie in B(z′,2r_q). We verify the hypothesis of the theorem (rescaled to B₂): for every ball B(z″,ϱ) ⊂ B(z′,2r_q),
 I := ∫_{B(z″,ϱ)}∫₀^ϱβ_{μ′}(y,s)²(ds/s)dμ′(y) ≤ δ_NV²ϱ^k. (5.5)
Let y = x_j ∈ B(z″,ϱ) be an atom of μ′ and s ≤ ϱ.
– If s < ϱ_j/5, then B(x_j,s) contains no other atom and β_{μ′}(x_j,s) = 0. So only s ≥ ϱ_j/5 matters. Then every atom x_i ∈ B(x_j,s) has ϱ_i ≤ 5s by (iv).
– Call x_i ∈ B(x_j,s) *big* if ϱ_i > 2^{−b₁}s. *There is at most one big atom in B(x_j,s)*: two of them have radii with a quotient < 5·2^{b₁} < 2^{N₀}, so by (v) the radii are equal and the distance is ≥ 2^{N₀}2^{−b₁}s > 2s.

*Part 1: scales without a big atom.* Let r_{i(s)} ∈ [16s,32s). All atoms x_i ∈ B(x_j,s) have ϱ_i ≤ 2^{−b₁}s, so i(s) ≤ n_i−b₁−4 ≤ T_{l−1}(x_i)−b, and i(s) ≤ n. Also r_{i(s)} < 32s ≤ 64r_q, so i(s) ≥ q−5 ≥ a+b ≥ T_l(x_i)+b. By (2.3) and (2.4)
 e_l(x_i,r_{i(s)}) ≤ 3(⅔)^b+15C₀τ_* ≤ ε_β, Σ_{i′}e_l(x_i,r_{i′})² ≤ δ₁ := C(⅔)^{2b}+CC₀²τ_*², (5.6)
the sum being over all i′ ≤ n with T_l(x_i)+b ≤ i′ ≤ T_{l−1}(x_i)−b. Lemma 7 gives β_{μ′}(x_j,s)² ≤ C_βs^{−k}Σ_{x_i∈B(x_j,s)}e_l(x_i,r_{i(s)})²μ({x_i}). Hence the contribution to I is at most
 C_β∫₀^ϱs^{−k}Σ_{x_i∈B(z″,2ϱ),ϱ_i≤2^{−b₁}s}e_l(x_i,r_{i(s)})²μ({x_i})·μ′{x_j : |x_j−x_i| < s, ϱ_j ≤ 5s}(ds/s) ≤ C_βD₁Σ_{x_i∈B(z″,2ϱ),ϱ_i≤ϱ}μ({x_i})Σ_{i′}e_l(x_i,r_{i′})² ≤ C_βD₁²2^kδ₁ϱ^k,
by (5.3) twice and (5.6).

*Part 2: scales with a big atom x_i ∈ B(x_j,s).* Then 2^{−b₁}s < ϱ_i ≤ 5s. Every other atom x_{i″} ∈ B(x_j,s) has ϱ_{i″} ≤ 2^{−b₁}s < ϱ_i, so n_{i″} ≥ n_i+N₀ by (v), and |x_{i″}−x_i| < 2s ≤ 2^{a₁}ϱ_i, so x_{i″} ∈ 𝒯_i (and n_i < n if there is such an atom). With a k-plane through x_i, β_{μ′}(x_j,s)² ≤ s^{−k−2}(2s)²μ(𝒯_i) ≤ 4·5^kκ. Moreover x_j ∈ {x_i}∪𝒯_i, and s ∈ [ϱ_i/5,2^{b₁}ϱ_i). So for each i these pairs (x_j,s) contribute at most 4·5^kκ·log(5·2^{b₁})·(μ({x_i})+μ(𝒯_i)) ≤ C(d)κb₁ϱ_i^k. Summing over the atoms x_i ∈ B(z″,2ϱ), ϱ_i ≤ 5ϱ, we get at most C(d)κb₁D₁ϱ^k by (5.3).

So I ≤ (C_βD₁²2^kδ₁+C(d)D₁b₁κ)ϱ^k. We choose b so large that C_βD₁²2^kC(⅔)^{2b} ≤ δ_NV²/4 and 3(⅔)^b ≤ ε_β/2, then η so small that C(d)D₁b₁κ ≤ δ_NV²/4, then N₀, N₂, and at last τ_* so small that the terms with τ_* in (5.6) contribute at most δ_NV²/4 and ε_β/2. This proves (5.5). The theorem gives Σ{(ϱ_j/5)^k : x_j ∈ B(z′,r_q), n_j ≥ q} ≤ C_NVr_q^k, that is (5.2)_q. By induction (5.2)_q holds for all q with a+N₂ < q ≤ n.

Finally cover B(z,r_a) by C(d)2^{(N₂+1)d} balls of radius r_{a+N₂+1} and apply (5.2) with q = a+N₂+1 (if a+N₂+1 > n, then 𝒥 = ∅). Multiply by the number of classes. ∎

## 6. The main estimate

**Proposition 9.** *For every Λ there are τ_* > 0 and C_* < ∞, depending on d, Λ only, such that: if (S) holds and Σ_{i≤n}τ_i² ≤ τ_*² for some n ∈ ℕ, then 𝒩(𝒵∩B(p₀,R),2^{−n}R) ≤ C_*2^{nk}.*

*Proof.* Claim P(l), 1 ≤ l ≤ J: *there is C_l (d, Λ) such that 𝒩(𝒵∩B(z,r_a),r_n) ≤ C_l(r_a/r_n)^k whenever 0 ≤ a ≤ n, z ∈ ∂Ω, |z−p₀|+2r_a ≤ 2R and T_l(x) ≤ a for all x ∈ 𝒵∩B(z,r_a).* P(J) with z = p₀, a = 0 is the proposition, since T_J ≡ 0.
P(1): by Lemma 5 the set 𝒵∩B(z,r_a) is empty.
P(l−1) ⇒ P(l), 2 ≤ l ≤ J. If n ≤ a+N₂, the claim is trivial, with C_l ≥ C(d)2^{N₂d}. Let n > a+N₂ (N₂ ≥ K₂ ≥ 1). Let X be a maximal r_n-separated subset of 𝒵∩B(z,r_a). For x ∈ X put i_x = max(a,T_{l−1}(x)) and n_x = min(n,i_x+K₂). If n_x < n, then T_{l−1}(x) ≤ i_x, so by Lemma 4 T_{l−1}(x′) ≤ n_x for all x′ ∈ ∂Ω∩B(x,r_{n_x}). As |x−p₀|+2r_{n_x} ≤ |z−p₀|+r_a+r_a ≤ 2R, P(l−1) applies to the ball B(x,r_{n_x}): 𝒩(𝒵∩B(x,r_{n_x}),r_n) ≤ C_{l−1}(r_{n_x}/r_n)^k. If n_x = n, this covering number is 1. An r_n-separated set in E has at most 𝒩(E,r_n/2) ≤ C(d)𝒩(E,r_n) elements; hence in both cases
 #(X∩B(x,r_{n_x})) ≤ C(d)(1+C_{l−1})(r_{n_x}/r_n)^k.
By Vitali's lemma there are x_j ∈ X such that the balls B(x_j,r_{n_j}/5), n_j := n_{x_j}, are disjoint and X ⊂ ∪_jB(x_j,r_{n_j}). So #X ≤ C(d)(1+C_{l−1})r_n^{−k}Σ_jr_{n_j}^k. The j with n_j ≤ a+N₂ are at most C(d)2^{N₂d} many, with r_{n_j} ≤ r_a. The others satisfy the hypotheses of Proposition 8: (i), (ii), (iv) are clear. (iii): i_{x_j}+K₂ ≥ n_j > a+N₂ ≥ a+K₂, so i_{x_j} > a, i_{x_j} = T_{l−1}(x_j) ≥ n_j−K₂, with equality if n_j < n. So Σ_jr_{n_j}^k ≤ Cr_a^k, and 𝒩(𝒵∩B(z,r_a),r_n) ≤ #X ≤ C_l(r_a/r_n)^k. ∎

**Proposition 10 (rectifiability).** *Let (S) hold with Σ_{i≥0}τ_i² ≤ τ_*² (τ_* small, depending on d, Λ). Then ℋ^k(𝒵∩B(x,s)) ≤ Cs^k for x ∈ ∂Ω∩B(p₀,R), 0 < s ≤ R/4, and 𝒵∩B(p₀,R) is k-rectifiable with finite ℋ^k measure.*

*Proof.* (S) holds also for (x,r_a) in place of (p₀,R), a ≥ 2, x ∈ ∂Ω∩B(p₀,R), with the sequence (τ_{a+i})_i. By Proposition 9 for all n, 𝒩(𝒵∩B(x,r_a),2^{−n}r_a)(2^{−n}r_a)^k ≤ C_*r_a^k; let n → ∞. This gives the first claim, and for a = 0 the finiteness of the measure.
𝒵 is relatively closed in Γ. For x ∈ E := 𝒵∩B(p₀,R) let l(x) = min{j : T_j(x) < ∞}. By Lemma 5, 2 ≤ l(x) ≤ J. So E is the union of the countably many sets
 E_{l,q} = {x ∈ E : T_{l−1}(x) = ∞, T_l(x) ≤ q}, 2 ≤ l ≤ J, q ∈ ℕ.
They are Borel sets, because T_j(x) ≤ i ⟺ ρ_j(x,r_i) ≥ 1 and ρ_j(·,r_i) is continuous. Fix F = E_{l,q} and μ = ℋ^k|_F. By (2.3), e_l(x,r_i) ≤ (⅔)^{i−q}+3C₀σ_i for x ∈ F, i ≥ q; by (2.4) Σ_{i≥q}e_l(x,r_i)² ≤ C, and e_l(x,r_i) ≤ ε_β for i ≥ i₁(q), as 15C₀τ_* ≤ ε_β/2. For p ∈ F and s ≤ s₀ := r_{i₁}/32, Lemma 7 gives β_μ(p,s)² ≤ C_βs^{−k}∫_{F∩B(p,s)}e_l(x,r_{i(s)})²dμ(x). With the density bound,
 ∫_F∫₀^{s₀}β_μ(p,s)²(ds/s)dμ(p) ≤ C_β∫_F∫₀^{s₀}e_l(x,r_{i(s)})²s^{−k}μ(B(x,s))(ds/s)dμ(x) ≤ C∫_FΣ_{i≥i₁}e_l(x,r_i)²dμ(x) < ∞.
So ∫₀^{s₀}β_μ(p,s)²ds/s < ∞ for μ-almost all p, and for s₀ ≤ s ≤ 1 trivially β_μ(p,s)² ≤ s₀^{−k}μ(F). By the theorem of Azzam and Tolsa F is k-rectifiable, and so is the countable union E. ∎

## 7. Proofs of the theorems

**Flatness of C¹ graphs.** Let |∇f(x′)−∇f(y′)| ≤ ω(|x′−y′|), p = (p′,f(p′)), a = ∇f(p′), n_p = (−a,1)/(1+|a|²)^{1/2}, and ω(16r) ≤ 1/20, 16r < 1−|p|. *Then in the frame with last vector n_p the domain Ω is 2ω(16r)-flat in B(p,8r).* Put e(y′) = f(y′)−f(p′)−a·(y′−p′); on |y′−p′| ≤ 16r it has the Lipschitz constant ω₀ := ω(16r). For w ⊥ n_p, |w| < 8r, the function F(t) = (p+w+tn_p)_d−f((p+w+tn_p)′) = (1+|a|²)^{1/2}t−e((p+w+tn_p)′) is strictly increasing for |t| ≤ 8r (its derivative is ≥ (1+|a|²)^{1/2}−ω₀ > 0), positive for t > 16rω₀ and negative for t < −16rω₀. So each such line meets ∂Ω exactly once in |t| ≤ 8r, at t = g(w), and Ω is the part t > g(w). For Y, Z ∈ ∂Ω in this region |(Y−Z)·n_p| = |e(Y′)−e(Z′)|/(1+|a|²)^{1/2} ≤ ω₀|Y−Z|, so Lip g ≤ ω₀/(1−ω₀²)^{1/2} ≤ 2ω₀. ∎ n_p depends continuously on p.
So (S1) holds with τ_i = 2ω(16r_i), and as ω is non-decreasing, Σ_iτ_i² ≤ (4/log 2)∫₀^{32R}ω(s)²ds/s. *This is the only place where the square Dini condition is used.*

**Theorem 1.** Let Λ ≥ 1 bound N_h(p,s), p ∈ ∂Ω∩B_{1/4}, s < 1/16. Take τ_* from Propositions 9, 10 and R < 2^{−10} so small that 2ω(16R) ≤ τ_* and Σ_iτ_i² ≤ τ_*². For p₀ ∈ ∂Ω∩B_{1/8} we have B(p₀,4R) ⊂ B_{1/4}, so (S) holds. ∂Ω∩B_{1/8} is covered by finitely many balls B(p₀,R). By Proposition 9, 𝒩(𝒵(h)∩B_{1/8},2^{−n}R) ≤ C2^{nk} for all n, hence 𝒩(𝒵(h)∩B_{1/8},t) ≤ Ct^{−k} for t < R, and for R ≤ t < 1 trivially. Finite measure follows, rectifiability is Proposition 10. ∎

**Theorem 2.** For j ∈ ℕ let E_j = {p ∈ ∂Ω∩B_{1/4} : N_h(p,s) ≤ j for 0 < s < 1/16}. Then 𝒵(h)∖ℬ(h) = ∪_j(𝒵(h)∩E_j). Fix j and an integer l ≥ 1 with μ_l = (2l+1+d)log 2 ≥ j+1. By the C¹ property (ω(0+) = 0) there is r₀ ≤ 2^{−10} such that for all p′ ∈ ∂Ω∩B_{1/2} Ω is τ-flat in B(p′,64r₀) with τ(1+μ_l) ≤ c₁. Let p ∈ E_j, 0 < η < ½, p′ ∈ ∂Ω∩B(p,ηr₀). By subharmonicity sup_{B(p,4r₀)}h̃² ≤ C(d)r₀^{−d}H_h(p,8r₀) ≤ C(d)e^{3j}r₀^{−d}H_h(p,r₀). So
 H_h(p′,2r₀) ≤ H_h(p,(2+η)r₀) ≤ (1+C(d)e^{3j}η)H_h(p,2r₀), H_h(p′,r₀) ≥ H_h(p,(1−η)r₀) ≥ (1−C(d)e^{3j}η)H_h(p,r₀),
and N_h(p′,r₀) ≤ j+½ ≤ μ_l−½ if η = η(d,j) is small. By Lemma B N_h(p′,2^{−i}r₀) ≤ μ_l for all i ≥ 0, hence N_h(p′,s) ≤ 2μ_l for 0 < s ≤ r₀ (if 2^{−i−1}r₀ ≤ s ≤ 2^{−i}r₀, then H_h(p′,2s) ≤ H_h(p′,2^{1−i}r₀) and H_h(p′,s) ≥ H_h(p′,2^{−i−1}r₀)). So (S) holds with p₀ = p, Λ = 2μ_l and some R = R_j ≤ ηr₀/4 that does not depend on p ∈ E_j, and Σ_iτ_i² ≤ τ_*². By Propositions 9, 10 the set 𝒵(h)∩B(p,R_j) is k-rectifiable with finite ℋ^k measure. 𝒵(h)∩E_j is covered by finitely many of these balls. ∎

**Theorem 3.** Let l be the least integer ≥ 1 with μ_l−½ ≥ Λ, Λ′ = 2μ_l, τ_* = τ_*(d,Λ′) from Proposition 9 and τ_Λ = min(c₁/(1+μ_l),τ_*/4). Let Lip f ≤ τ ≤ τ_Λ. For p ∈ ∂Ω∩B_{1/4} let n_p = e_d; in this frame Ω is τ-flat in B(p,ϱ) for all ϱ ≤ ½. Lemma B gives N_h(p,2^{−i}r₀) ≤ μ_l for all i ≥ 0, so N_h(p,s) ≤ Λ′ for s ≤ r₀. So (S) holds for all p₀ ∈ ∂Ω∩B_{1/8} and *all* R ≤ r₀/4, with τ_i = τ for all i. If τ > 0, let n = ⌊τ_*²/τ²⌋−1 ≥ 15; then Σ_{i≤n}τ_i² ≤ τ_*² and Proposition 9 gives 𝒩(𝒵(h)∩B(p₀,R),2^{−n}R) ≤ C_*2^{nk}. Let Z = 𝒵(h)∩B_{1/8}. Doubling the radii we can take the centres in Z: for p₀ ∈ Z, R ≤ r₀/4, the set Z∩B(p₀,R) is covered by C_*2^{nk} balls of radius 2^{−(n−1)}R with centres in Z. Iterating this, 𝒩(Z,2^{−(n−1)M}r₀/4) ≤ C(r₀)(C_*2^{nk})^M for all M ∈ ℕ. Therefore
 dim̄_M Z ≤ (nk+log₂C_*)/(n−1) = k+(k+log₂C_*)/(n−1) ≤ k+C_Λτ²,
because n−1 ≥ τ_*²/(2τ²). C_Λ depends on d, Λ only. If τ = 0, use this for all n. ∎

## 8. Checks and remarks

- *What is really needed.* The proof works without change if the numbers τ_i = τ_i(p) in (S1) depend on p and Σ_iτ_i(p)² ≤ τ_*² for all p ∈ Γ: (2.3) and (2.4) are used point by point. Lemmas 1 and 7 use only sup|g|, the Lipschitz constant enters through Lemma A.
- *Lemma 7* was tested for the flat boundary, d = 3, k = 1, with exact Taylor expansions and a search for the worst atoms and polynomials (`code_blind_A/beta_lemma_check.py`): for r/s = 24 and all e_l ≤ 0.1 the largest quotient β_μ(0,s)²s^k/∫e_l² found is 83, 52, 27 for l = 2, 3, 4, below (r/s)² = 576; for l = 1 it is unbounded (> 10⁹), as it must be.
- *The square is natural.* `code_blind_A/energy_example.py`: a plane domain with boundary angle ≈ ±cπ/(2log(1/r)) at distance r from 0 (square Dini, not Dini) and u = Im(G^{−1})^l (in ℝ^d: times ℝ^{d−2}, sign changes along {0}×ℝ^{d−2}). At the scales r = 2^{−i}, i ≤ 60, N−(2l+2)log 2 is ≈ ±1.7 (l = 2), +2.5 (l = 3) times the flatness, so the sum of the deviations over the scales diverges like log i. An almost monotone doubling index with additive errors of the size of the flatness therefore does not give the summability that is needed here. The distance e_l to homogeneity is ≈ 1.2 (l = 2), 1.7 (l = 3) times the flatness, so Σe_l² converges, as (2.3) says.
- *Flat boundary.* For f = 0, h = y_dh₁ near 0 and 𝒵(h) = {∂_dh(y′,0) = 0}, the zero set of a real analytic function on ℝ^{d−1}; the exponent d−2 is attained, e.g. by h = y₁y_d. Points of degree 1 are not in 𝒵 (Hopf's lemma); this is Lemma 5.
- *Where l ≥ 2 is used.* In Lemma 7 (no harmonic function of one variable of degree ≥ 2) and in Lemma 6. For l = 1 the set of points of degree 1 is all of ∂Ω near p, of dimension d−1.
- *Bounded doubling index* enters through J, the constants, and the compactness in Section 3. Nothing is claimed about ℬ(h).
- *Constants.* The proof of Theorem 1 gives C = C(d,Λ,ω): τ_* and C_* depend on d, Λ, the radius R on τ_* and ω, and the number of balls on R. This is slightly more than stated.

## 9. Imported results and literature

*Imported.* (a) Naber–Valtorta, Ann. of Math. 185 (2017), Theorem 3.4; checked in arXiv:1504.02043v5: there μ = Σω_kr_j^kδ_{x_j}, the hypothesis (3.10) is required only for balls with μ(B(z,r)) ≥ ε_nr^k, and the displacement is set to 0 at balls of smaller mass. So the version in the statements file, used in Proposition 8, follows from it (the factor ω_k changes only δ(d)). (b) Azzam–Tolsa, Geom. Funct. Anal. 25 (2015); checked in arXiv:1501.01572v2, Corollary 1.3: exactly the statement used in Proposition 10. (c) Lemma A, used in Lemma 5 only. (d) Lemma B, used for Theorems 2 and 3 only. (e) Liouville's theorem, Vitali's covering lemma, interior estimates for harmonic functions.

*Literature* (arXiv and web search, 04:33–04:37 PT; no text from an older copy of this repository appeared). Theorems 1–3 were not found.
- C. Kenig, Z. Zhao (Arch. Ration. Mech. Anal. 245 (2022)): finite ℋ^{d−2} measure and rectifiability of {u = |∇u| = 0} up to the boundary in C¹-Dini domains.
- C. Kenig, Z. Zhao, *Examples of non-Dini domains with large singular sets* (arXiv:2212.01541): for every modulus that is not Dini there are a domain and a *non-negative* u with ℋ^{d−2}({u = |∇u| = 0}) = ∞. This does not contradict Theorem 1, although some of these moduli are square Dini: for u ≥ 0 the set 𝒵(u) is empty. Outside the Dini class the set of sign changes and the set of vanishing gradient are different, and only the first is controlled here.
- J. Gallegos (Calc. Var. Partial Differential Equations 62 (2023), arXiv:2201.12307): for Lipschitz domains with small constant the set of sign changes has Minkowski dimension ≤ d−1−ε. He asks whether d−1−ε can be replaced by d−2, also for C¹ domains, and whether the set is (d−2)-rectifiable. Theorems 1–3 give partial answers.
- W. Jiang, J. Wang (arXiv:2609.17224): interior critical sets for equations with Dini coefficients. C. Kenig's survey (La Matematica, 2026) mentions no result of the type of Theorems 1–3.
