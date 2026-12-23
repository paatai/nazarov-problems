Curated by Paata Ivanisvili

# N118: blind reconstruction A (target `busemann-k-intersection-2`), level 1

- Statements: `blind_statements_A.md`, md5 `20b53199b440f112ecdad2e74cc1020e`.
- Read in the repository: this file and the introduction of `paper/busemann-k-intersection/main.tex` (allowed). Not read: every other file of the target folder, the hints, the sheet N118, the git history.
- Started 05:12 PT, 22 December 2026. First version with all proofs: 05:22 PT, before any search of the literature. The hints were not used.

## 1. Verdicts

| Claim | Verdict | What the proof gives beyond the claim |
|---|---|---|
| C1 | **PROVED** (Section 5) | the equality cases hold for all f in L²(S), smoothness is not needed |
| C2 | **PROVED** (Section 6) | centred ellipsoids are the only extremals among all origin-symmetric star bodies |
| C3 | **PROVED** (Section 7) | uniqueness also for β = 2 |
| C4 | **PROVED** (Section 3) | true for all 0 < k < n/2, with equality only for constant f |
| C5 | **PROVED** (Section 8) | the same for I_{n−2k}(I_kK) for every integer 1 ≤ k < n/2 |

No claim needs a correction.

**Route.** For k = (n−β)/2 the function u = (f_[k])^ has the exact L²-modulus of continuity ‖u(·+y)−u‖₂² = A_β G_f(y) (Lemma 2). Integrate this over y in the body Γ(f) and use Riesz's rearrangement inequality for the level sets of |u|, which are the dilates of Λ(f). This gives C1; Burchard's theorem gives the equality cases. C2 is the case f = ρ_K^{n−k}. C4 follows from the sharp Hardy–Littlewood–Sobolev inequality on the sphere by comparing multipliers, and C3 is C4 after a linear map. For C5, ρ of I(I_kK) is a constant multiple of F∗F with F = ‖·‖_K^{−n+k}, and Riesz's inequality applies again.

## 2. Notation and tools

ω_n = |B|, σ is the normalized measure on S, H_l the space of spherical harmonics of degree l. For a measurable set A of finite measure A* is the centred ball with |A*| = |A|. All functions f on S are real and even. For w: ℝⁿ → ℝ with |{|w| > s}| < ∞ for all s > 0 let |w|* be the symmetric decreasing rearrangement: {|w|* > s} = {|w| > s}*.

**(T1) Riesz.** I(A₁,A₂,A₃) := ∬ 1_{A₁}(y)1_{A₂}(x)1_{A₃}(x+y) dx dy ≤ I(A₁*,A₂*,A₃*) for sets of finite measure.

**(T2) Burchard** (Ann. of Math. 143 (1996), n ≥ 2). Let the A_i have positive finite measure, let r_i be the radii of A_i*, and let |r₁−r₂| < r₃ < r₁+r₂. If equality holds in (T1), then there is a centred ellipsoid D such that each A_i is, up to a null set, a translate of a dilate of D.

**(T3) Hardy–Littlewood–Sobolev inequality on the sphere** (Lieb, Ann. of Math. 118 (1983); in this form Beckner, Ann. of Math. 138 (1993)). Let N = n−1, 0 < λ < N, p = 2N/(2N−λ). Then D(g) := ∬ g(x)g(y)|x−y|^{−λ}dσdσ ≤ γ₀‖g‖²_{L^p(σ)} with γ₀ = ∬|x−y|^{−λ}dσdσ. On H_l the kernel acts as γ_l, γ_l/γ₀ = ∏_{i<l}(i+λ/2)/(i+N−λ/2).

**(T4)** For Y ∈ H_{2j} and 0 < k < n, (Y_[k])^ = |ξ|^{−k}μ_jY(ξ/|ξ|), μ_j/μ₀ = (−1)^j∏_{i<j}(2i+k)/(2i+n−k), μ₀ = T_k1 = π^{n/2−k}Γ(k/2)/Γ((n−k)/2) > 0.

## 3. Claim C4, for all 0 < k < n/2

**Proposition 1.** Let n ≥ 2, 0 < k < n/2 and q = n/k. For every even f ∈ L²(S), T_kf ∈ L^q(S) and ‖T_kf‖_{L^q(σ)} ≤ μ₀‖f‖_{L²(σ)}. For f ≠ 0 equality holds only if f is constant. Moreover (f_[k])^(ξ) = |ξ|^{−k}T_kf(ξ/|ξ|).

*Proof.* Let p = q/(q−1) = n/(n−k), N = n−1 and λ = 2Nk/n ∈ (0,N). Then 2N/(2N−λ) = p.

*Comparison of the multipliers:* (μ_j/μ₀)² < γ_{2j}/γ₀ for j ≥ 1. Put δ = k/n ∈ (0,½), so λ/2 = k−δ and N−λ/2 = n−k−1+δ. The factors i = 2m, 2m+1 of γ_{2j}/γ₀ have the product (x−δ)(x+1−δ)/((y−1+δ)(y+δ)) with x = 2m+k and y = 2m+n−k. We compare it with (x/y)². Expanding,
y²[x²+(1−2δ)x−δ(1−δ)] − x²[y²−(1−2δ)y−δ(1−δ)] = (x+y)[(1−2δ)xy − δ(1−δ)(y−x)].
As y−x = n−2k = n(1−2δ), this is (x+y)(1−2δ)[xy−k(n−k)/n] > 0, because xy ≥ k(n−k) and n ≥ 2. The denominators are positive since y ≥ n−k > 1−δ.

*The bound.* Let g ∈ L²(S) be even with the components g_{2j} ∈ H_{2j}. By the comparison and (T3)
‖T_kg‖₂² = Σμ_j²‖g_{2j}‖₂² ≤ (μ₀²/γ₀)Σγ_{2j}‖g_{2j}‖₂² = (μ₀²/γ₀)D(g) ≤ μ₀²‖g‖_p².  (3.1)
T_k is symmetric and bounded on L²(S), because |μ_j| ≤ μ₀. So for even f ∈ L² and even bounded g, ⟨T_kf,g⟩ = ⟨f,T_kg⟩ ≤ μ₀‖f‖₂‖g‖_p. By duality T_kf ∈ L^q and ‖T_kf‖_q ≤ μ₀‖f‖₂.

*Equality.* By (3.1) T_k extends to L^p → L², and ⟨T_kf,g⟩ = ⟨f,T_kg⟩ for f ∈ L², g ∈ L^p. For g ∈ L^p the chain (3.1) holds with ≤ in place of the equality with D(g) (approximate g in L^p by bounded functions; D is continuous on L^p by (T3), and Fatou's lemma applies to the sum). Let ‖T_kf‖_q = μ₀‖f‖₂ ≠ 0, v = T_kf and g = |v|^{q−2}v. Then ‖v‖_q^q = ⟨v,g⟩ = ⟨f,T_kg⟩ ≤ ‖f‖₂‖T_kg‖₂ ≤ μ₀‖f‖₂‖g‖_p = ‖v‖_q^q. So ‖T_kg‖₂ = μ₀‖g‖_p, and (3.1) gives g_{2j} = 0 for j ≥ 1. So g and v are constant, and f is constant because μ_j ≠ 0.

*Fourier transform.* The formula holds for finite sums of spherical harmonics by (T4). If f^{(m)} → f in L²(S), then f^{(m)}_[k] → f_[k] and |ξ|^{−k}T_kf^{(m)} → |ξ|^{−k}T_kf as tempered distributions. ∎

C4 is the case n/2−1 < k < n/2. (For these k it also follows from C1: the mean of G_f over S is ‖f‖²_{L²(σ)}G_1, so |Γ(f)|^β ≥ ‖f‖_{L²(σ)}^{−2n}|Γ(1)|^β by Jensen's inequality for t ↦ t^{−n/β}, and |Λ(f)| = ω_n‖T_kf‖_{L^{n/k}(σ)}^{n/k}.)

## 4. Two lemmas

**Lemma 2 (exact modulus of continuity).** Let 0 < β < 2, β < n, k = (n−β)/2, f ∈ L²(S), and u(x) = |x|^{−k}T_kf(x/|x|) = (f_[k])^(x). Then for every y ∈ ℝⁿ
∫_{ℝⁿ}|u(x+y)−u(x)|²dx = A_βG_f(y), A_β = 4∫_0^∞ r^{−1−β}sin²(πr)dr ∈ (0,∞).

*Proof.* The distribution u(·+y)−u is the Fourier transform of f_[k](η)(e^{−2πiy·η}−1). As 2(n−k) = n+β, the square of the modulus of this function is |η|^{−n−β}f(η/|η|)²·4sin²(πy·η). Its integral is
∫_S f(θ)²∫_0^∞ r^{−1−β}4sin²(πr y·θ)dr dθ = A_β∫_S f(θ)²|y·θ|^βdθ < ∞.
Now use Plancherel's theorem. ∎

For a measurable set K with 0 < |K| < ∞ and measurable w let E_K(w) = ∫_K∫_{ℝⁿ}|w(x+y)−w(x)|²dx dy ∈ [0,∞].

**Lemma 3 (rearrangement).** Let |{|w| > s}| < ∞ for all s > 0. Then E_K(w) ≥ E_K(|w|) ≥ E_{K*}(|w|*). If E_K(w) = E_{K*}(|w|*) < ∞, then
(a) w(x)w(x+y) ≥ 0 for almost all (x,y) ∈ ℝⁿ×K;
(b) for almost all (s,t) with 0 < t < s equality holds in (T1) for K, {|w| > t}, {|w| > s}.

*Proof.* The first inequality and (a) follow from |a−b| ≥ ||a|−|b||, with equality only for ab ≥ 0. For a, b ≥ 0,
(a−b)² = 2∬_{0<t<s}(1{a > s, b ≤ t}+1{b > s, a ≤ t})dt ds.
Let A_s = {|w| > s}. By Tonelli's theorem E_K(|w|) = 2∬_{0<t<s}(Δ₁+Δ₂)dt ds with
Δ₁ = ∫_K|{x: x+y ∈ A_s, x ∉ A_t}|dy = |K||A_s|−I(K,A_t,A_s), Δ₂ = |K||A_s|−I(K,A_s,A_t).
The same formula holds for K* and |w|*, with the sets A_s*. So (T1) gives the second inequality and (b). ∎

## 5. Claim C1

Let f ∈ L²(S), f ≠ 0, k = (n−β)/2 ∈ (0,n/2). G_f is continuous and homogeneous of degree β, and G_f > 0 on S (if G_f(y) = 0, then f = 0 a.e. outside y^⊥). So Γ = Γ(f) is an origin-symmetric star body with the radial function ρ = G_f^{−1/β}. By Proposition 1, 0 < |Λ(f)| < ∞. We have {|u| > s} = s^{−1/k}Λ(f). Hence |u|*(x) = (|Λ(f)|/ω_n)^{k/n}|x|^{−k}. Since |Λ(1)| = ω_nμ₀^{n/k}, this is the Fourier transform of c·1_[k] with

c = (|Λ(f)|/|Λ(1)|)^{k/n}.

*Inequality.* By Lemma 2, E_Γ(u) = A_β∫_ΓG_f and E_{Γ*}(|u|*) = A_βc²∫_{Γ*}G_1. In polar coordinates
∫_ΓG_f = (1/(n+β))∫_S ρ^{n+β}ρ^{−β}dθ = (n/(n+β))|Γ|.
G_1(y) = g|y|^β with |Γ(1)| = ω_ng^{−n/β}; so with R = (|Γ|/ω_n)^{1/n}
∫_{Γ*}G_1 = (n/(n+β))ω_nR^n·gR^β = (n/(n+β))|Γ|(|Γ|/|Γ(1)|)^{β/n}.
Lemma 3 gives 1 ≥ c²(|Γ(f)|/|Γ(1)|)^{β/n}, that is (|Λ(f)|/|Λ(1)|)^{2k/n}(|Γ(f)|/|Γ(1)|)^{β/n} ≤ 1. The n-th power is C1.

*Linear invariance.* For B ∈ GL(n) let f^B be the function with (f^B)_[k](η) = f_[k](Bη), that is f^B(θ) = |Bθ|^{−n+k}f(Bθ/|Bθ|). Then u^B(x) = |det B|^{−1}u(B^{−T}x), so |Λ(f^B)| = |det B|^{1−n/k}|Λ(f)|. With φ = Bθ/|Bθ|, dφ = |det B||Bθ|^{−n}dθ and θ/|Bθ| = B^{−1}φ we get
G_{f^B}(y) = |det B|^{−1}G_f(B^{−T}y), so |Γ(f^B)| = |det B|^{1+n/β}|Γ(f)|.  (5.1)
As 2k+β = n, |Λ(f^B)|^{2k}|Γ(f^B)|^β = |Λ(f)|^{2k}|Γ(f)|^β. The product does not change either if f is multiplied by a constant. (This computation is valid for all 0 < β < n, in particular for β = 2.) If E = {|Bη| ≤ 1}, then ρ_E^{n−k} = 1^B. So equality holds in C1 for f = cρ_E^{n−k}.

*Uniqueness, for all f ∈ L²(S).* Let equality hold in C1. Then E_Γ(u) = E_{Γ*}(|u|*) < ∞, and Lemma 3(a), (b) apply with K = Γ, w = u.

Let r be the radius of Λ(f)*. The numbers t^{−1/k}r, s^{−1/k}r and R satisfy the strict triangle inequalities for all (s,t) in a non-empty open subset of {0 < t < s}. For almost all such (s,t) we have equality in (T1) for Γ, t^{−1/k}Λ(f), s^{−1/k}Λ(f). By (T2) Λ(f) is, up to a null set, a translate of a centred ellipsoid D, and since Λ(f) = −Λ(f), it is D itself up to a null set. Both sets are star-shaped, so |T_kf|^{1/k} = ρ_D a.e. on S and |u| = ‖·‖_D^{−k} a.e.

The sets P = {u > 0} and P′ = {u < 0} are cones. Suppose that both have positive measure, and let p ∈ P, p′ ∈ P′ be points of density. For ε > 0 the points εp, εp′ are also points of density of P, P′. Choose ε such that ε(p′−p) is in the interior of Γ. Then the pairs (x,y) with x ∈ P near εp and x+y ∈ P′ near εp′ form a set of positive measure in ℝⁿ×Γ, in contradiction to (a). So u = ±‖·‖_D^{−k} a.e.

Let D = {|A^{−1}x| ≤ 1}, A ∈ GL(n). The inverse Fourier transform of |A^{−1}x|^{−k} is a constant times |A^Tη|^{−n+k}. So f_[k](η) = c|A^Tη|^{−n+k}, that is f = cρ_E^{n−k} for the centred ellipsoid E = {|A^Tη| ≤ 1}. ∎

## 6. Claim C2

Let K be an origin-symmetric star body and f = ρ_K^{n−k}, k = (n−β)/2. Then f_[k] = ‖·‖_K^{−n+k} = F, and since 2(n−k) = n+β,
G_f(y) = ∫_Sρ_K^{n+β}|θ·y|^βdθ = (n+β)∫_K|x·y|^βdx. So Γ(f) = (n+β)^{−1/β}Γ_β^∘K.  (6.1)
For K = B_K the function f is constant. So the first inequality of C2 is C1 for this f, and equality holds if and only if ρ_K^{n−k} = cρ_E^{n−k}, that is, if and only if K is a centred ellipsoid. No smoothness of ρ_K is needed.

Let k be an integer and let L = I_kK exist. By the formula of the brief T_kf = ((n−k)/k)ρ_L^k > 0 on S, so |{|F^| > 1}| = (1/n)∫_S(T_kf)^{n/k} = ((n−k)/k)^{n/k}|I_kK|. The same holds for B_K, and the second inequality follows. For n = 5, k = 2, β = 1 it is the printed special case. (If k is an integer and 0 < β < 2, then β = 1 and n = 2k+1.) ∎

## 7. Claim C3

Let n ≥ 3, β = 2, k = n/2−1 > 0, f ∈ L²(S), f ≠ 0. Now G_f(y) = y^TM_fy with the positive definite matrix M_f = ∫_Sf²θθ^Tdθ. Take B = M_f^{1/2} and g = f^B. By (5.1), G_g(y) = |det B|^{−1}|y|². The trace gives |det B|^{−1} = (1/n)∫_Sg²dθ, and for g = 1 this number is |S|/n. So |Γ(g)| = ‖g‖_{L²(σ)}^{−n}|Γ(1)|. By Proposition 1, |Λ(g)|^{2k} = (ω_n‖T_kg‖_{L^{n/k}(σ)}^{n/k})^{2k} ≤ |Λ(1)|^{2k}‖g‖_{L²(σ)}^{2n}. Hence with the invariance from Section 5

|Λ(f)|^{2k}|Γ(f)|² = |Λ(g)|^{2k}|Γ(g)|² ≤ |Λ(1)|^{2k}|Γ(1)|²,

with equality if and only if g is constant, that is f = cρ_E^{n−k} for a centred ellipsoid E. This is C1 for β = 2, with uniqueness. (The inequality alone also follows from C1 by β → 2 for smooth f and by density.)

As in Section 6, f = ρ_K^{n−k} gives C2 for β = 2, with equality only for centred ellipsoids. We have Γ_2^∘K = {y^TM_Ky ≤ 1} with M_K = ∫_Kxx^Tdx, so |Γ_2^∘K| = ω_n(det M_K)^{−1/2}. As |K| = |B_K|, (|Γ_2^∘B_K|/|Γ_2^∘K|)² = det M_K/det M_{B_K} = (L_K/L_B)^{2n}. If n is even, k = n/2−1 ≥ 1 and I_kK exists, then (|I_kK|/|I_kB_K|)^{2k} ≤ (L_K/L_B)^{2n}. Take the power 1/(2kn). ∎

## 8. Claim C5

**Theorem.** Let 0 < k < n/2 (k real), m = n−2k, let K be an origin-symmetric star body and F = ‖·‖_K^{−n+k}. Then F∗F is positive, continuous and homogeneous of degree −m on ℝⁿ∖{0}, and |{ξ ≠ 0: (F∗F)(ξ) > 1}| is at most its value for B_K, with equality if and only if K is a centred ellipsoid.

*Proof.* As 0 < 2(n−k)−n = m and n−k < n, the integral (F∗F)(ξ) = ∫F(z)F(ξ−z)dz converges for ξ ≠ 0; it depends continuously on ξ (split off neighbourhoods of z = 0 and z = ξ and use dominated convergence). Let M = {F∗F > 1}; its radial function is ρ = (F∗F)^{1/m} on S. So ∫_MF∗F = (1/(n−m))∫_Sρ^{n−m}ρ^mdθ = (n/(n−m))|M|. The level sets {F > s} are s^{−1/(n−k)}K up to null sets, and {F* > s} = s^{−1/(n−k)}B_K, so F* = ‖·‖_{B_K}^{−n+k}. Since F is even, (F∗F)(ξ) = ∫F(x)F(x+ξ)dx. By the layer cake formula and (T1)

∫_MF∗F = ∬_{s,t>0} I(M, {F > s}, {F > t})ds dt ≤ ∫_{M*}F*∗F*.  (8.1)

Now F*∗F* = c*|ξ|^{−m}, and its set {> 1} is the ball of radius (c*)^{1/m}. With R = (|M|/ω_n)^{1/n} the right side of (8.1) is c*(n/(n−m))ω_nR^{n−m}. So R^m ≤ c*, which is the claim. If equality holds, then (T1) is an equality for M, s^{−1/(n−k)}K, t^{−1/(n−k)}K for almost all (s,t). For the (s,t) in a non-empty open set the radii satisfy the strict triangle inequalities. By (T2) and K = −K, K is a centred ellipsoid (star bodies that agree up to a null set are equal). If K = TB_K with |det T| = 1, then (F∗F)(ξ) = (F*∗F*)(T^{−1}ξ), and equality holds. ∎

*Proof of C5.* Let 1 ≤ k < n/2 be an integer and let L = I_kK exist. Let u = F^. Then ρ_L^k = (k/(n−k))u on S, so ‖x‖_L^{−2k} = (k/(n−k))²u(x)².

*(u²)^ = F∗F.* Write F = F₁+F₂, F₁ = F·1_B. Then F₁ ∈ L¹, and F₂ ∈ L² because 2(n−k) > n. So F₁^ is bounded, F₂^ ∈ L², and F₁∗F₁ ∈ L¹, F₁∗F₂ ∈ L², F₂∗F₂ ∈ C₀ have the Fourier transforms (F₁^)², F₁^F₂^, (F₂^)² (the last one because F₂∗F₂ is the inverse Fourier transform of (F₂^)² ∈ L¹). So (F∗F)^ = u², and all functions are even.

Let n = 2k+1, so m = 1 and n−1 = 2k. By the formula of the brief for I_1,
ρ_{I_1L} = (1/(n−1))(‖x‖_L^{−n+1})^ = (1/(2k))(k/(k+1))²F∗F on S.
So |I(I_kK)| = 2ⁿ|I_1L| is a constant that depends only on n times |{F∗F > 1}|, and the Theorem gives |I(I_kK)| ≤ |I(I_kB_K)|, with equality only for centred ellipsoids. ∎

*Remark.* For every integer 1 ≤ k < n/2 the same argument gives |I_m(I_kK)| ≤ |I_m(I_kB_K)|, m = n−2k, if I_kK exists. Here I_m(I_kK) exists automatically: the function h = (m/(2k))(k/(n−k))²F∗F is positive and continuous on S, and the star body with the radial function h^{1/m} has the required sections by Parseval's formula on subspaces (∫_{S∩H}(φ_[m])^ = ∫_{S∩H^⊥}φ for dim H = m). The conclusion for k = 1 = m (n = 3) is contained in Busemann's inequality, applied twice.

## 9. Tests

`code_blind_A/test_claims.py`, output `test_claims_output.txt` (evidence only).
- C1: 4000 random trigonometric polynomials for each of five values of β in dimension 2, 3000 random zonal functions for n = 3, 4, 5 and β = 0.4, 1, 1.6, 2 (the last one is C3). The quotient of the two sides is never larger than 1.000000, and it is 1.0000000 for ellipsoids that are far from balls.
- Lemma 2 by direct integration in the plane (β = 1, a function with a sign change of T_kf): 111.6703 and 111.6701.
- C4 also for k < n/2−1: (n,k) = (5,0.7), (6,1), (8,1.5). The comparison of multipliers: 20 000 random (n,k), no violation.
- C5: the constant for balls in dimensions 3, 5, 7, 9; 16 452 random zonal bodies in dimension 5 for which I_2K exists: the quotient is never larger than 1.000000.

## 10. Literature (searched after the proofs were written)

- *Tools.* Burchard, Theorem 1 (author's copy read): for |α−β| < γ < α+β equality holds if and only if, up to null sets, A = a+αE, B = b+βE, C = a+b+γE with a centred ellipsoid E. This is (T2). The multipliers in (T3) are printed, for example, in Dolbeault–Zhang, arXiv:1608.08763, formula (2).
- *Nearest results.* Haddad and Ludwig, *Affine fractional L^p Sobolev inequalities* (Math. Ann. 388 (2024)), arXiv:2209.10540, for p = 2: ‖u‖²_{2n/(n−2s)} is bounded by the volume of the body whose gauge is (∫|û|²|y·η|^{2s}dη)^{1/(2s)}. C1 has the same structure (Riesz's inequality with a body as kernel, chosen at the end) and the same exponent n/k = 2n/(n−β). But C1 is about functions that are homogeneous of the critical degree; both sides of the Sobolev inequality are infinite for them, and I see no way to get C1 with the sharp constant as a limit case. For the operators I_i of Lin and Xiong, arXiv:2510.26381, i is the power of the radial function; this is another generalization of I.
- I found C1, C2, C3 and C5 for k ≥ 2 nowhere. C4 follows in a few lines from the sharp inequality on the sphere; I did not find it stated. C5 for k = 1 is Busemann's inequality applied twice.

Searches: arXiv (intersection bodies with Busemann or k-intersection; intersection body and isotropic constant; affine fractional Sobolev inequalities and star bodies; homogeneous functions on the sphere), three web searches. No result showed text from this repository.

FINAL VERSION, 22 December 2026, 05:23 PT.
