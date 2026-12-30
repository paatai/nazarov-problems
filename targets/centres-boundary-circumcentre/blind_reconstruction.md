Curated by Paata Ivanisvili

# N121, boundary centroid and circumcentre in ℝ^d (d ≥ 3): blind reconstruction

Started 30 December 2026, 03:42 PT. Read: only `blind_inputs/n121_BO_blind_statements.md` (md5 6178ec9e8d8e888d17021a6bc404a8e1) and the rules. No other file on N121 was opened.

## Table

| claim | verdict | level |
|---|---|---|
| Claim 1 | PROVED | 1 |
| Claim 2 | PROVED | 1 |
| Claim 3 | PROVED (a), (b), (c) | 1 |
| Claim 4 | PROVED (a), (b), (c) | 1 |

**Notation.** |·| is the length, the surface area or the volume, as the case may be; dS the surface measure, E the mean over ∂K with respect to dS, n = n(x) the outer unit normal (it exists for almost every x ∈ ∂K); b = E x. b and o lie in K. If o = 0 and R = 1, then K ⊂ B := B(0,1), and "0 lies in the convex hull of contact points" is equivalent to "B is the smallest ball". h_K is the support function.

## Claim 2

Let o = 0, R = 1, b = λv, |v| = 1, 0 ≤ λ ≤ 1, y(x) = ⟨x,v⟩, m = min_Ky ≤ 0 (because 0 ∈ K), M = max_Ky ≤ 1.

**Step 1.** M−λ ≥ (M−m)/d−|K|/|∂K|. For m < s < M let K_s = K∩{y ≤ s}, S(s) = |∂K_s|, A(s) = |∂K∩{y < s}|, L(s) = |K∩{y = s}| (dimension d−1). Up to null sets ∂K_s = (∂K∩{y < s})∪(K∩{y = s}), so A = S−L. For 0 < t < 1 we have (1−t)K_r+tK_s ⊂ K_{(1−t)r+ts}; the surface area is monotone on convex bodies, and by the Brunn–Minkowski inequality for the surface area S^{1/(d−1)} is concave on (m,M). S(s) → |∂K| for s → M. So S(s) ≥ |∂K|((s−m)/(M−m))^{d−1} and
∫_{∂K}(M−y)dS = ∫_m^MA(s)ds = ∫_m^MS ds−|K| ≥ |∂K|(M−m)/d−|K|.

**Step 2.** |K|/|∂K| ≤ (1−λ²)^{1/2}/d. By the divergence theorem d|K| = ∫_{∂K}⟨x−b,n⟩dS ≤ ∫_{∂K}|x−b|dS ≤ |∂K|(E|x−b|²)^{1/2} = |∂K|(E|x|²−λ²)^{1/2} ≤ |∂K|(1−λ²)^{1/2}.

**Step 3.** 1−λ = (1−M)+(M−λ) ≥ (1−M)/d+(M−m)/d−|K|/|∂K| ≥ (1/d)(1−m−(1−λ²)^{1/2}) ≥ (1/d)(1−(1−λ²)^{1/2}). (2.1)
Hence 1−d(1−λ) ≤ (1−λ²)^{1/2}. Let λ_+ = (d²−d+√(2d))/(d²+1). If 1−d(1−λ) ≤ 0, then λ ≤ 1−1/d ≤ λ_+ (the last inequality is equivalent to d√(2d) ≥ d−1). Otherwise we square: (1−d(1−λ))² ≤ 1−λ², i.e. (d²+1)λ²−2d(d−1)λ+d(d−2) ≤ 0. The roots are (d(d−1)±√(2d))/(d²+1), because d²(d−1)²−d(d−2)(d²+1) = 2d. So λ ≤ λ_+. This gives B_d ≤ λ_+.

**Step 4 (limit).** d(1−B_d) ≥ d(d+1−√(2d))/(d²+1) → 1. By Claim 1, B_d > c_{d−1} = 1−(1+o(1))/(d−1), so d(1−B_d) ≤ 1+o(1). ∎

## Claim 1

### 1A. B_d > c_{d−1}

Let n = d−1 ≥ 2, γ = c_n, h = (n+1)γ/n ∈ (0,1), q = (1−h²)^{1/2}. Let f(t) = 1−t/h+qt/h for 0 ≤ t ≤ h and f(t) = (1−t²)^{1/2} for h ≤ t ≤ 1. f is concave and nonincreasing: the slope at h jumps from −(1−q)/h to −h/q, and (1−q)/h ≤ h/q because q−q² ≤ 1−q² = h². For a unit vector v ∈ ℝⁿ and 0 < ε < π/2 let C_ε = {w ∈ ℝⁿ: ⟨w,v⟩ ≥ |w|cos ε} (a convex cone) and
K_ε = {(w,z) ∈ ℝⁿ×ℝ: w ∈ C_ε, |w| ≤ 1, |z| ≤ f(|w|)}.
As f is concave and nonincreasing, w ↦ f(|w|) is concave; so K_ε is a convex body in ℝ^d. The graph of f lies in the unit disc, so K_ε ⊂ B(0,1); K_ε contains (0,±1). Hence o = 0, R = 1, diam K_ε = 2.

∂K_ε consists, up to a null set, of the lateral part {w ∈ ∂C_ε, |w| ≤ 1, |z| ≤ f(|w|)} and of the two graphs {z = ±f(|w|), w ∈ C_ε, |w| ≤ 1}. In polar coordinates w = tθ, with φ the angle between θ and v and ω = |S^{n−2}| (ω = 2 for n = 2):
|∂K_ε|(⟨b,v⟩−γ) = ω sin^{n−2}ε ∫_0^1(t cos ε−γ)t^{n−2}·2f dt + 2ω∫_0^ε∫_0^1(t cos φ−γ)t^{n−1}(1+f'²)^{1/2}dt sin^{n−2}φ dφ. (1.1)

*(i)* ∫_0^1(t−γ)t^{n−2}f dt = 0. First, ∫_0^h(t−γ)t^{n−1}dt = hⁿ(h/(n+1)−γ/n) = 0. So the integral over [0,h] is ∫_0^h(t−γ)t^{n−2}(1−t/h)dt = hⁿ/(n(n+1))−γh^{n−1}/((n−1)n) = hⁿ/(n(n+1))−hⁿ/((n−1)(n+1)) = −hⁿ/((n−1)n(n+1)); by the definition of γ the integral over [h,1] is +hⁿ/((n−1)n(n+1)).

*(ii)* J := ∫_0^1(t−γ)t^{n−1}(1+f'²)^{1/2}dt > 0. On [0,h] f' is constant, so this part is 0 by ∫_0^h(t−γ)t^{n−1}dt = 0; on [h,1] the integrand is (t−γ)t^{n−1}(1−t²)^{−1/2} > 0, since t ≥ h > γ.

By (i) the first term of (1.1) is −2ω sin^{n−2}ε(1−cos ε)∫t^{n−1}f dt = O(εⁿ). By (ii) the second is 2ω(J+O(ε²))∫_0^ε sin^{n−2}φ dφ = 2ωJε^{n−1}/(n−1)·(1+o(1)). So for small ε > 0 the right side of (1.1) is positive: |b| ≥ ⟨b,v⟩ > γ = c_{d−1}. Hence B_d > c_{d−1}, and also Δ_d ≥ |b|/diam K_ε > ½c_{d−1}. (1.2)

### 1B. Degenerate limits

**Lemma D.** *Let K_i ⊂ ℝ^d be convex bodies, K_i → K_0 (Hausdorff metric), 1 ≤ n := dim K_0 ≤ d−1, b(K_i) → b_0. Then there are convex bodies G_j ⊂ ℝ^{d−1} which converge to K_0 (we regard aff K_0 as a subspace of ℝ^{d−1}) with centroids g(G_j) = b_0. Consequently |b_0−o(K_0)| ≤ c_{d−1}R(K_0), and |b_0−o(K_0)| ≤ ½c_{d−1}diam K_0 if d = 3, 4.*

*Proof.* The consequences follow from the quoted bounds for G_j, because o, R, diam are continuous. Let N = d−1, E = aff K_0, P the orthogonal projection to E, δ_i = max{dist(x,E): x ∈ K_i} → 0, μ_i the normalized surface measure of K_i. After passing to a subsequence μ_i → μ weakly; μ is a probability measure on K_0 and ∫x dμ = b_0. For compact convex U ⊂ E let U^r = {x ∈ E: dist(x,U) ≤ r}, Û = P^{−1}(U).

*Step 1.* If μ(U_0), μ(U_1) > 0, 0 < t < 1, U_t = (1−t)U_0+tU_1, then μ(U_t)^{1/N} ≥ (1−t)μ(U_0)^{1/N}+tμ(U_1)^{1/N}. (1.3)
Let r > 0 and S_i(U) = |∂(K_i∩Û)|. For j = 0, 1 we have S_i(U_j^r) ≥ |∂K_i|μ_i(int P^{−1}(U_j^r)), and liminf_i μ_i(int P^{−1}(U_j^r)) ≥ μ(U_j) > 0; so K_i∩P^{−1}(U_j^r) is a convex body for large i. (1−t)U_0^r+tU_1^r = U_t^r, so by Brunn–Minkowski and monotonicity S_i(U_t^s)^{1/N} ≥ (1−t)S_i(U_0^r)^{1/N}+tS_i(U_1^r)^{1/N} for s ≥ r. On the other hand S_i(U_t^s) ≤ |∂K_i|μ_i(P^{−1}(U_t^s))+|K_i∩∂P^{−1}(U_t^s)|. By the coarea formula for x ↦ dist(Px,U_t), ∫_r^{2r}|K_i∩∂P^{−1}(U_t^s)|ds ≤ |K_i|. Let ν be a unit vector orthogonal to E (it exists because n < d); the width of K_i in the direction ν is ≤ 2δ_i, so |K_i| ≤ 2δ_i|K_i projected along ν| ≤ δ_i|∂K_i|. So for some s ∈ (r,2r) the second term is ≤ (δ_i/r)|∂K_i|. Divide by |∂K_i|, let i → ∞ (limsup μ_i ≤ μ on closed sets): μ(U_t^{2r})^{1/N} ≥ (1−t)μ(U_0)^{1/N}+tμ(U_1)^{1/N}. Let r → 0.

*Step 2.* μ(U) > 0 for each ball U = B_E(x,ρ), x ∈ K_0, ρ > 0. Take x_i ∈ K_i, x_i → x, and τ ∈ (0,1) with τ·diam K_0 < ρ/2. For large i, (1−τ)x_i+τK_i ⊂ K_i∩Û, so S_i(U) ≥ τ^N|∂K_i|; as in Step 1, μ(U^{2r}) ≥ τ^N for all r > 0, so μ(U) ≥ τ^N.

*Step 3 (density).* Let Ω be the relative interior of K_0, λ_n the Lebesgue measure of E ≅ ℝⁿ, k = N−n ≥ 0, D(x) = liminf_{r→0}μ(B_E(x,r))/λ_n(B_E(x,r)) ∈ [0,∞]. For x, y ∈ K_0, z = (1−t)x+ty and α, β > 0 we use (1.3) with the balls B_E(x,αr), B_E(y,βr) (positive measure by Step 2) and let r → 0:
D(z)^{1/N}((1−t)α+tβ)^{n/N} ≥ (1−t)α^{n/N}D(x)^{1/N}+tβ^{n/N}D(y)^{1/N}. (1.4)
D is finite λ_n-almost everywhere. If D(x) = ∞ for some x ∈ K_0, then D = ∞ on {(1−t)x+ty: y ∈ Ω, 0 < t < 1}, a set with interior points, which is impossible. So D < ∞ on K_0; since D = ∞ almost everywhere with respect to the singular part of μ, μ = D dλ_n on Ω.
If k ≥ 1, then F = D^{1/k} is concave on Ω: if D(x), D(y) > 0, take α = F(x), β = F(y); the right side of (1.4) is ζ = (1−t)F(x)+tF(y), so D(z) ≥ ζ^{N−n} = ζ^k. If D(x) = 0 < D(y), take β = 1, α → 0: D(z) ≥ t^{N−n}D(y), i.e. F(z) ≥ tF(y).
If k = 0, take α = 1, β → 0: D(z) ≥ D(x) for all x, z ∈ Ω (z lies between x and some y ∈ Ω). So D is constant and b_0 = g(K_0); take G_j = K_0.

*Step 4 (k ≥ 1).* F is concave, ≥ 0 and not ≡ 0 on Ω, so it is positive and bounded. Let G_j be the closure of {(x,w) ∈ E×ℝ^k: x ∈ Ω, |w| ≤ F(x)/j}, a convex body in ℝ^{n+k} = ℝ^{d−1}. Its centroid is ∫_ΩxF^kdx/∫_ΩF^kdx = ∫x dμ = b_0, and K_0×{0} ⊂ G_j ⊂ K_0×{|w| ≤ sup F/j}, so G_j → K_0. ∎

### 1C. The supremum is attained

Take convex bodies K_i with o = 0, R = 1, |b(K_i)| → B_d. By Blaschke's selection theorem K_i → K_0 ⊂ B and b(K_i) → b_0 for a subsequence. By Carathéodory 0 is a convex combination of d+1 contact points of K_i; in the limit 0 is in the convex hull of points of K_0 on ∂B. So B is the smallest ball of K_0; in particular K_0 is not a point. If dim K_0 ≤ d−1, Lemma D gives B_d = |b_0| ≤ c_{d−1}, against 1A. So K_0 has interior points; then the surface measures converge weakly to the surface measure of K_0, b(K_0) = b_0, and |b(K_0)| = B_dR(K_0). ∎

## Claim 3

### 3A. Two lemmas

**Lemma T.** *Let K ⊂ ℝ^d be a convex body, p_1,…,p_N ∈ K, c_i ≥ 0 Lipschitz functions near K, Y(x) = Σc_i(x)(x−p_i). Then ∫_{∂K}div_TY dS ≥ 0, where div_TY is the trace of the tangential derivative of Y|_{∂K} (it exists almost everywhere).*
*Proof.* For small s ≥ 0 let F_s(x) = x+sY(x), x ∈ ∂K. Then F_s(x) ∉ int K: let c = Σc_i(x) > 0 and q = Σc_i(x)p_i/c ∈ K; then F_s(x) = x+sc(x−q), x = (F_s(x)+scq)/(1+sc); if F_s(x) were in int K, x would be in int K. (For c = 0, F_s(x) = x.) Let π be the nearest-point map to K. The maps π∘F_s: ∂K → ∂K are continuous in (s,x) and π∘F_0 = id; as ∂K is homeomorphic to a sphere, π∘F_s has degree 1 and is onto. π is 1-Lipschitz, so by the area formula |∂K| ≤ H^{d−1}(F_s(∂K)) ≤ ∫_{∂K}J_s dS, J_s = 1+s·div_TY+O(s²) uniformly. Let s → 0. ∎

**Setting for 3B–3C.** o = 0, R = 1, b = λv, |v| = 1, D = diam K, ϵ = D²/2−1, δ = dϵ, ξ = d(1−λ). Fix contact points p_1,…,p_N (N ≤ d+1) and α_i > 0 with Σα_i = 1, Σα_ip_i = 0.

**Lemma 3.1.** *(i) ⟨p_i,p_j⟩ ≥ −ϵ and ϵ ≥ 1/(N−1) ≥ 1/d. (ii) Σα_i⟨p_i,z⟩² ≤ ϵ|z|² for z ∈ ℝ^d, and |Σα_ic_ip_i|² ≤ ϵΣα_ic_i² for real c_i.*
*Proof.* (i) 2−2⟨p_i,p_j⟩ = |p_i−p_j|² ≤ D². So 0 = ⟨p_i,Σα_jp_j⟩ ≥ α_i−ϵ(1−α_i), i.e. ϵ ≥ α_i/(1−α_i); take α_i ≥ 1/N. (ii) Let s_i = √α_i, m_{ij} = s_is_j(⟨p_i,p_j⟩+ϵ) ≥ 0. Then Σ_jm_{ij}s_j = s_i(⟨p_i,Σα_jp_j⟩+ϵ) = ϵs_i. By 2t_it_j ≤ t_i²s_j/s_i+t_j²s_i/s_j and the symmetry of m, Σm_{ij}t_it_j ≤ Σ_it_i²s_i^{−1}Σ_jm_{ij}s_j = ϵ|t|². So |Σt_is_ip_i|² = Σm_{ij}t_it_j−ϵ(Σt_is_i)² ≤ ϵ|t|². With t_i = s_ic_i this is the second statement; the first is the dual one: Σα_i⟨p_i,z⟩² = sup_{|t|=1}⟨Σt_is_ip_i,z⟩². ∎

### 3B. The main inequality

**Proposition 3.2.** *There are absolute constants C, d_0 such that for d ≥ d_0, δ ≤ 12 and ξ ≤ 6: ξ ≥ 1+2(2/δ)^{1/2}−Cd^{−1/2}.*

*Proof.* By Lemma 3.1, 1 ≤ δ ≤ 12. Let κ = 2/δ ∈ [1/6,2], L = 4 (≥ 1+2√κ), Λ = d^{1/4}. C denotes absolute constants. On K put
ζ = (d/2)(1−|x|²) ≥ 0, e = x−v, H_i = 2+d⟨e,p_i⟩, a = ¼Σα_iH_i².
Since 1−⟨x,v⟩ = ½(1−|x|²)+½|x−v|², we have ξ = E[ζ+(d/2)|e|²]. (3.1)
Σα_iH_i = 2, because Σα_ip_i = 0, and Σα_iH_i² = 4+d²Σα_i⟨e,p_i⟩² ≤ 4+dδ|e|². So (d/2)|e|² ≥ κ(a−1). (3.2)

*Truncation.* Let ψ(s) = 0 for s ≤ 0, s²/2 for 0 ≤ s ≤ Λ, (3/2)Λ²−Λ³/s for s ≥ Λ. ψ' is Lipschitz: ψ'(s) = s on [0,Λ], Λ³/s² for s ≥ Λ, |ψ''| ≤ 2; ψ ≤ (3/2)Λ², ψ'² ≤ 2ψ. Put A = ½Σα_iψ(H_i), B = ½Σα_iψ'(H_i), t = A−B. By Cauchy–Schwarz B² ≤ A; so t ≥ B²−B ≥ −1/4 and A ≤ t+√A, which gives A ≤ 1+2t. Let G(t) = 1/t for t ≥ 1/L, G(t) = 2L−L²t for t ≤ 1/L; G is C¹, and 1−tG(t) = ((1−Lt)^+)² ≥ 0. For t ≥ −1/4 the numbers G, GA, G√A, |G'|A, |G'|A^{3/2} are ≤ C.

**Step 1 (pointwise).** ζ+κ(a−1) ≥ 1+2√κ+(ζGt−GA)−Ca/Λ² on K. (3.3)
As ζ(1−Gt) ≥ 0, we need GA+κ(a−1) ≥ 1+2√κ−Ca/Λ². For H_i > Λ let l_i = H_i−ψ'(H_i), g_i = ½H_i²−ψ(H_i); for H_i ≤ Λ let l_i = g_i = 0. Then g_i ≥ l_i²/6: with H_i = Λτ, τ ≥ 1, g_i/Λ²−l_i²/(6Λ²) = ½τ²−3/2+1/τ−(τ−τ^{−2})²/6 =: w(τ), w(1) = 0, w'(τ) = (2/3)τ^{−5}(τ³−1)² ≥ 0. Let ℓ = ½Σα_il_i. Since ψ'(s) ≥ s for s ≤ 0, B ≥ ½Σα_i(H_i−l_i) = 1−ℓ; and a ≥ A+½Σα_ig_i, A = t+B ≥ t+1−ℓ.
If t ≥ 1/L: GA = 1+B/t ≥ 1+1/t−Lℓ and κ(a−1) ≥ κt−κℓ+(κ/2)Σα_ig_i; the sum is ≥ 1+2√κ−(L+κ)ℓ+(κ/2)Σα_ig_i.
If t < 1/L: G ≥ L, GA ≥ L(t+1−ℓ), and t ≥ −ℓ (for B ≥ 1, t ≥ B²−B ≥ 0; for B < 1, t ≥ −B(1−B) ≥ −ℓ); the sum is ≥ L−2(L+κ)ℓ+(κ/2)Σα_ig_i, and L ≥ 1+2√κ.
In both cases the error is ≥ −½Σα_i(2(L+κ)l_i−κl_i²/6) ≥ −C·Σ{α_i: H_i > Λ} ≥ −C·4a/Λ².

**Step 2 (the vector field).** Let V = ½Σα_iψ(H_i)(x−p_i) and Y = ζ^+G(t)V. Y has the form of Lemma T, so E div_TY ≥ 0. We estimate div_TY = ζG div_TV+G⟨∇_Tζ,V⟩+ζG'(t)⟨∇_Tt,V⟩ on ∂K; ∇_T is the tangential gradient, n the normal, y_i = ⟨p_i,v⟩. We use Lemma 3.1(ii), |x| ≤ 1, |x−p_i| ≤ 2, |V| ≤ 2A, and (Σα_iψ'(H_i)²)^{1/2} ≤ 2√A.
*(a)* ∇H_i = dp_i, and ⟨(p_i)_T,x−p_i⟩ = −1+⟨p_i,x⟩−⟨p_i,n⟩⟨x,n⟩+⟨p_i,n⟩². So
div_TV = (d−1)A−dB+(d/2)Σα_iψ'(H_i)(⟨p_i,x⟩−⟨p_i,n⟩⟨x,n⟩+⟨p_i,n⟩²) ≤ d(t+3(ϵA)^{1/2}).
*(b)* ⟨∇_Tζ,V⟩ = −d⟨x,V⟩+d⟨x,n⟩⟨V,n⟩, and ⟨x,V⟩ = A|x|²−½Σα_iψ(H_i)⟨x,p_i⟩ ≥ A−2ζA/d−¾Λ²Σα_iy_i^+−A|e|, because ⟨x,p_i⟩ ≤ y_i^++|e|. As ⟨x,n⟩ ≥ 0 (0 ∈ K),
⟨∇_Tζ,V⟩ ≤ −dA+2ζA+dΛ²Σα_iy_i^++dA|e|+2dA⟨x,n⟩.
*(c)* ∇t = (d/2)Σα_i(ψ'(H_i)−ψ''(H_i))p_i, so |∇t| ≤ dϵ^{1/2}(1+√A) and |ζG'⟨∇_Tt,V⟩| ≤ ζ|G'|·dϵ^{1/2}(1+√A)·2A ≤ Cdϵ^{1/2}ζ.
Together, divided by d: 0 ≤ E div_TY/d ≤ E[ζGt−GA]+C·E[ϵ^{1/2}ζ+ζ/d+Λ²Σα_iy_i^++|e|+⟨x,n⟩]. (3.4)

**Step 3 (the errors are O(d^{−1/2})).** By (3.1) Eζ ≤ ξ ≤ 6 and E|e|² ≤ 2ξ/d, so E|e| ≤ Cd^{−1/2}; ϵ = δ/d ≤ 12/d. By Step 2 of Claim 2, E⟨x,n⟩ = d|K|/|∂K| ≤ (1−λ²)^{1/2} ≤ (2ξ/d)^{1/2}. Since b ∈ K, |b−p_i|² ≤ D², i.e. 2λy_i ≥ λ²−1−2ϵ ≥ −(2ξ+2δ)/d; so y_i ≥ −C/d, and Σα_iy_i = 0 gives Σα_iy_i^+ = Σα_iy_i^− ≤ C/d; Λ² = d^{1/2}. So (3.4) gives E[ζGt−GA] ≥ −Cd^{−1/2}. By (3.2) and Lemma 3.1, E a ≤ 1+(δ/4)·dE|e|² ≤ 1+δξ/2 ≤ C.
Now (3.1), (3.2), (3.3): ξ ≥ E[ζ+κ(a−1)] ≥ 1+2√κ+E[ζGt−GA]−C·E a/Λ² ≥ 1+2√κ−Cd^{−1/2}. ∎

*(At points with |x| = 1 the formula for ∇_Tζ is correct as well, because ζ^+ = ζ on ∂K. On the sets {H_i = 0}, {H_i = Λ}, where ψ'' does not exist, ∇_TH_i = 0 at almost every point, so the chain rule holds almost everywhere.)*

### 3C. Proof of Claim 3

**(a), lower bound.** For a convex body G ⊂ ℝ^{d−1} let K = G×[0,s], s → 0. The surface measure of K is that of two copies of G and a part of size s|∂G|; so b(K) → g(G), and o, diam converge to those of G. Hence Δ_d ≥ G_{d−1} ≥ (1/√2)(d−2)/(d+2) = (1/√2)(1−4/(d+2)) ≥ (1/√2)(1−4/d) for d ≥ 4.

**(a), upper bound.** Let K be a convex body, o = 0, R = 1, and suppose λ/D ≥ (1/√2)(1−5/d) (otherwise there is nothing to prove). As λ ≤ 1, D ≤ √2/(1−5/d), so ϵ ≤ (1−5/d)^{−2}−1 ≤ 12/d for large d, i.e. δ ≤ 12. By Jung's theorem D > √2, so λ > 1−5/d, i.e. ξ < 5. Hence Proposition 3.2 applies. From D = √2(1+δ/d)^{1/2} and ξ, δ ≤ 12:
λ/D = (1/√2)(1−ξ/d)(1+δ/d)^{−1/2} ≤ (1/√2)(1−(ξ+δ/2)/d+C/d²), (3.5)
ξ+δ/2 ≥ ω(δ)−Cd^{−1/2}, ω(δ) = 1+2(2/δ)^{1/2}+δ/2. (3.6)
By the inequality of the arithmetic and geometric means ω(δ) ≥ 1+3((2/δ)^{1/2}(2/δ)^{1/2}(δ/2))^{1/3} = 4, with equality only for (2/δ)^{1/2} = δ/2, i.e. δ = 2. So λ/D ≤ (1/√2)(1−4/d)+Cd^{−3/2}. This proves (a); more precisely 0 ≤ √2Δ_d−(1−4/d) ≤ Cd^{−3/2} for large d.

**(b).** Normalize o = 0, R = 1. For large d, η_d ≤ 1, and as in (a) δ = δ_d ∈ [1,12], ξ < 5, so (3.5), (3.6) give ω(δ_d) ≤ ξ+δ_d/2+Cd^{−1/2} ≤ 4+η_d+C/d+Cd^{−1/2} → 4. ω is continuous on [1,12] and > 4 outside δ = 2; so δ_d → 2. Hence diam K_d = √2(1+δ_d/d)^{1/2} = √2(1+(1+o(1))/d).
Let Z be a set of contact points with o in its convex hull. Then 0 = Σα_ip_i with finitely many p_1,…,p_{N'} ∈ Z, α_i > 0, Σα_i = 1. The proof of Lemma 3.1(i) gives ϵ ≥ 1/(N'−1), so |Z| ≥ N' ≥ 1+1/ϵ = 1+d/δ_d = (½+o(1))d.

**(c).** Let d = 3 or 4. By (1.2), Δ_d > ½c_{d−1}. Take K_i with o = 0, R = 1, |b(K_i)|/diam K_i → Δ_d; as in 1C, K_i → K_0, b(K_i) → b_0, and K_0 has the smallest ball B. If dim K_0 ≤ d−1, Lemma D gives Δ_d = |b_0|/diam K_0 ≤ ½c_{d−1}, a contradiction. So K_0 is a convex body, b_0 = b(K_0), and the supremum is attained by K_0. ∎

## Claim 4

**4.0. The variational inequality.** For a convex body K' ⊂ B with the smallest ball B let Ψ(K') = ∫_{∂K'}(y−λ)dS = |∂K'|(⟨b(K'),v⟩−λ). As |b(K')| ≤ B_d = λ, Ψ(K') ≤ 0, and Ψ(K) = 0.
Call q ∈ K *free* if q is an exposed point of K, y(q) < λ, and q is not a contact point or is a superfluous contact point. Let q be free and m a unit vector with ⟨x−q,m⟩ < 0 for all x ∈ K∖{q}. For small h > 0 let
C_h = K∩{⟨x−q,m⟩ ≥ −h}, F_h = K∩{⟨x−q,m⟩ = −h}, K_h' = K∩{⟨x−q,m⟩ ≤ −h}, Γ_h = ∂K∩{⟨x−q,m⟩ > −h}.
diam C_h → 0 as h → 0. The set of contact points is closed. If q is not a contact point, C_h contains no contact point for small h; if q is superfluous, then 0 is in the convex hull of finitely many contact points ≠ q, and they are not in C_h for small h. So K_h' is a convex body with smallest ball B, and ∂K_h' = (∂K∖Γ_h)∪F_h up to null sets. Hence for all small h
∫_{Γ_h}(λ−y)dS−∫_{F_h}(λ−y)dS = Ψ(K_h')−Ψ(K) ≤ 0. (4.1)

**4.1. Proof of (b): one normal.** Suppose that the normal cone N of K at the free point q has dimension ≥ 2. Let m_0 be an exposing normal at q and m_1 in the relative interior of N; then m ∼ m_0+m_1 (normalized) is exposing and in the relative interior of N. So there are a unit vector w ⊥ m and η > 0 with m±ηw ∈ N; that is, η|⟨x−q,w⟩| ≤ −⟨x−q,m⟩ on K. Let |Γ_h|, |F_h| be the (d−1)-dimensional measures, n the normal on Γ_h. The divergence theorem in C_h gives ∫_{Γ_h}⟨n,m⟩dS = |F_h|. Cauchy's projection formula for C_h gives ∫_{Γ_h}|⟨n,w⟩|dS = 2|P_wC_h|, P_w the projection along w (the base F_h does not contribute, since w ⊥ m). P_wC_h contains the cone with base P_wF_h (dimension d−2) and apex P_wq, of height h; and F_h has width ≤ 2h/η in the direction w. So
∫_{Γ_h}|⟨n,w⟩|dS ≥ 2h|P_wF_h|/(d−1) ≥ η|F_h|/(d−1).
Since 1−⟨n,m⟩ ≥ ½(1−⟨n,m⟩²) ≥ ½⟨n,w⟩², Cauchy–Schwarz gives |Γ_h|−|F_h| = ∫_{Γ_h}(1−⟨n,m⟩)dS ≥ η²|F_h|²/(2(d−1)²|Γ_h|). Hence |Γ_h| ≥ (1+c)|F_h| with c = min(1,η²/(4(d−1)²)): otherwise |Γ_h| < 2|F_h| and |Γ_h|−|F_h| ≥ η²|F_h|/(4(d−1)²).
Let μ = λ−y(q) > 0 and ω_h = max_{C_h}|y−y(q)| → 0. The left side of (4.1) is ≥ (μ−ω_h)|Γ_h|−(μ+ω_h)|F_h| ≥ |Γ_h|(μ−ω_h−(μ+ω_h)/(1+c)) > 0 for small h, a contradiction. So K has exactly one outer unit normal at q.

**4.2. The cap as a graph.** Let q be free and let n now be the only outer unit normal at q; then m = n in 4.0. Normals at points x_i → q converge to n. So for small h every outer unit normal n' of K at a point of Γ_h satisfies ⟨n',n⟩ > 0, and even ⟨n',n⟩ ≥ 1−o(1). Write x = q+z−sn, z ∈ n^⊥ ≅ ℝ^{d−1}. Let Q = Q_h be the projection of C_h−q to n^⊥ and g(z) = min{s: q+z−sn ∈ K}, a convex function with g ≥ 0, g(0) = 0. For z ∈ Q the vertical segment from s = g(z) to s = h lies in K: otherwise it leaves K at a point x' ∈ Γ_h, and at x' there is an outer normal n' with ⟨n',−n⟩ ≥ 0. So C_h = {z ∈ Q, g(z) ≤ s ≤ h}, F_h ≅ Q. On ∂Q g = h: otherwise the segment over a point of ∂Q lies in ∂K and has an outer normal n' ⊥ n at a point of Γ_h. Γ_h is the graph of g over int Q, and |∇g| ≤ θ_h → 0. With W = (1+|∇g|²)^{1/2} and y = y(q)+⟨z,v⟩−s⟨n,v⟩, (4.1) reads (μ = λ−y(q) > 0)
∫_Q(μ−⟨z,v⟩)(W−1)dz ≤ ⟨n,v⟩∫_Q(h−gW)dz. (4.2)

**4.3. Proof of (b): ⟨n,v⟩ > 0.** For small h, |⟨z,v⟩| ≤ μ/2 on Q, so the left side of (4.2) is ≥ (μ/2)I, I = ∫_Q(W−1)dz > 0 (g is not constant: g(0) = 0, g = h on ∂Q). As g ≤ h, h−gW ≥ h−hW = −h(W−1). If ⟨n,v⟩ ≤ 0, the right side of (4.2) is ≤ |⟨n,v⟩|hI ≤ hI < (μ/2)I for small h, a contradiction. This proves (b).

**4.4. Proof of (a).** A contact point p is an exposed point of K (⟨x,p⟩ < 1 for x ∈ B∖{p}), and p is an outer normal of K at p. Let p be a superfluous contact point with y(p) < (d−1)λ/(d+3). Then y(p) < λ, so p is free; by (b) n = p and η := y(p) = ⟨n,v⟩ > 0. In 4.2 (q = p) |p+z−g(z)p| ≤ 1, i.e. |z|² ≤ 2g−g² ≤ 2g. Let N = d−1, T = ∫_Q(h−g)dz > 0. Integrating div(z(h−g)) over Q (h−g = 0 on ∂Q) we get NT = ∫_Q⟨z,∇g⟩dz. As g is convex and g(0) = 0, ⟨z,∇g⟩ ≥ g; so ∫_Qg ≤ NT and
NT ≤ (∫_Q|∇g|²)^{1/2}(∫_Q|z|²)^{1/2} ≤ (∫_Q|∇g|²)^{1/2}(2∫_Qg)^{1/2} ≤ (∫_Q|∇g|²)^{1/2}(2NT)^{1/2}, i.e. ∫_Q|∇g|²dz ≥ NT/2.
W−1 ≥ ½|∇g|²(1−o(1)) and h−gW ≤ h−g. So (4.2) gives (μ−o(1))(1−o(1))·NT/4 ≤ ηT. Divide by T and let h → 0: (λ−η)(d−1)/4 ≤ η, i.e. y(p) = η ≥ (d−1)λ/(d+3), a contradiction. So no contact point with y < (d−1)λ/(d+3) is superfluous.
*Number.* By Carathéodory 0 is in the convex hull of a set Z_0 of at most d+1 contact points. Every contact point outside Z_0 is superfluous; so at most d+1 contact points are not superfluous. Σα_ip_i = 0 with p_i ∈ Z_0, α_i > 0 gives Σα_iy(p_i) = 0, so some y(p_i) ≤ 0 < (d−1)λ/(d+3) (λ = B_d > 0 by Claim 1); this p_i is not superfluous.

**4.5. Proof of (c).** Let L = conv(P∪{x ∈ K: y(x) ≥ λ}); P is finite by (a), so L is a compact convex subset of K and h_L ≤ h_K. Suppose h_L(n_0) < h_K(n_0) for a unit vector n_0 with ⟨n_0,v⟩ < 0. By continuity h_L < h_K and ⟨·,v⟩ < 0 on a neighbourhood of n_0. h_K is differentiable at almost every point, so there is n_1 in this neighbourhood for which the maximum of ⟨·,n_1⟩ on K is attained at exactly one point q. Then q is an exposed point of K with outer normal n_1. q ∉ L, because ⟨q,n_1⟩ = h_K(n_1) > h_L(n_1). So y(q) < λ and q ∉ P, i.e. q is not a contact point or is a superfluous contact point. By (b), K has only one outer unit normal at q, namely n_1, and ⟨n_1,v⟩ > 0. This contradicts ⟨n_1,v⟩ < 0. So h_L(n) = h_K(n) for all n with ⟨n,v⟩ < 0. ∎

## Summary

- All four claims are PROVED at level 1, with the constants of the statements; no change was necessary.
- Used from the statements: |g−o| ≤ c_nR; |g−o| ≤ ½c_n·diam for n = 2, 3; the asymptotics of c_n (only in the limit of Claim 2); the lower bound for G_n; Jung's theorem; Brunn–Minkowski for the surface area. From textbooks: Blaschke's selection theorem, Carathéodory's theorem, differentiation of measures, area and coarea formula, Cauchy's projection formula, weak continuity of the surface measure for convex bodies with interior points, almost everywhere differentiability of h_K.
- Main ideas. *Claim 2:* concavity of |∂(K∩{y ≤ s})|^{1/(d−1)} and d|K| ≤ |∂K|(1−λ²)^{1/2}. *Claim 1:* a wedge over the plane extremal domain; the first order term is positive exactly because h = (n+1)γ/n; degenerate limits carry a 1/(d−1)-concave measure. *Claim 3:* the vector field Σα_iψ(H_i)(x−p_i) towards the contact points gives d(1−λ) ≥ 1+2(2/δ)^{1/2}−O(d^{−1/2}) with diam² = 2R²(1+δ/d). *Claim 4:* cutting off a small cap at an exposed point; the constant (d−1)/(d+3) comes from ∫|∇g|² ≥ ½(d−1)∫(h−g) for convex g ≥ |z|²/2.
- Numerical checks (one core, `n121_BO_blind_code/check.py`): identity (i) of Claim 1; explicit bodies K_ε with |b|/R = 0.525 (d = 3; c_2 = 0.4279) and 0.642 (d = 4; c_3 = 0.5971); Lemma 3.1(ii) and inequality (3.3) on random data; for the bodies B∩(simplex with d/2 vertices × thin cone), d(1−√2|b−o|/diam) = 3.46, 3.75, 3.87, 3.93, 3.96 for d = 20, 50, 100, 200, 400.
- Not used and not checked: the proofs of the facts that the statements allow without proof.

Finished 30 December 2026, 04:06 PT.
