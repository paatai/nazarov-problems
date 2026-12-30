Curated by Paata Ivanisvili

# Blind reconstruction (reader 2), N213, statements W: decay of the heat semigroup on tail spaces, p >= 2

| statement | verdict | level |
|---|---|---|
| 1 (sigma -> log N*_sigma(f) is convex, 1 < r < 2) | PROVED | 1 |
| 2 (N* <= 1, expansion at 0, decay at infinity) | PROVED | 1 |
| 3 (torus: constant d/(p-1)) | PROVED | 1 |
| 4 (Gauss space) | PROVED | 1 |

Input: only blind_inputs/n213_W_blind_statements.md (md5 06d2d40c91375f86274b409c668420a4). Nothing else on N213 was opened. Started: 30 December 2026, 07:21 Pacific.

## 0. Plan

- Statement 2: the lower bound follows from a contraction: N_sigma(e^{(p/2) sigma D}G) <= ||G||_r for trigonometric polynomials G (D = sum of the second z_j-derivatives); by duality N*_sigma(f) >= ||e^{(p/2) sigma Laplace}f||_p.
- Statement 1: second variation of N*_sigma for complex sigma. The weight |Im z|^2/(2 sigma) + (n/2)log sigma is not plurisubharmonic, so the usual L^2 estimate for d-bar loses a term n/(8 sigma^2). It is recovered by keeping the term with the d-bar derivatives of the form in the Bochner formula; the Euler–Lagrange equation of the resulting problem has an explicit solution for every weight -log g_sigma with g_sigma log-concave and (d/d sigma)g = (1/2)Laplace g. To avoid growth problems: first g_sigma = (Gauss kernel) * (product of M/2 e^{-M|eta_j|}), where the spaces are finite dimensional, then M -> infinity.
- Statement 3: convexity + values at 0 and infinity. Statement 4: central limit theorem.

## 1. Preliminaries and Statement 2

Notation: ∂_j = (∂_{y_j} − i∂_{η_j})/2, ∂̄_j = (∂_{y_j} + i∂_{η_j})/2, ∂K = (∂_1K,…,∂_nK), |∂K|² = Σ|∂_jK|². "Trigonometric polynomial in z" = finite sum Σa_m e^{im·z}. 1 < r < 2.

**1.1.** For K holomorphic, ε > 0, S_ε = (|K|²+ε)^{r/2}:
∂_jS_ε = (r/2)(|K|²+ε)^{r/2−1} K̄ ∂_jK, ∂_j∂̄_kS_ε = (r/2)(|K|²+ε)^{r/2−2}((r/2)|K|²+ε) ∂_jK \overline{∂_kK}.
If u is smooth and 2π-periodic in y, then ∫4∂_j∂̄_ku dy = ∂_{η_j}∂_{η_k}∫u dy (terms with a y-derivative integrate to 0). Hence for real v the second derivative of ∫S_ε dy in the direction v is ∫2r(|K|²+ε)^{r/2−2}((r/2)|K|²+ε)|Σv_j∂_jK|²dy ≥ 0. With ε → 0: **Φ_K(η) := ∫|K(y+iη)|^r dy is convex** (K entire, periodic).

**1.2. Upper bound.** γ_σ is a probability density with mean 0, so by Jensen N_σ(K)^r = ∫Φ_Kγ_σ ≥ Φ_K(0) = ‖K‖_r^r, and |∫fK| ≤ ‖f‖_p‖K‖_r ≤ ‖f‖_p N_σ(K) with p = r/(r−1). So N*_σ(f) ≤ ‖f‖_p for every σ > 0.

**1.3. Decay.** Write K = Σa_m e^{im·z}. For every η: a_m e^{−m·η} = ∫K(y+iη)e^{−im·y}dy, so |a_m|^r e^{−r m·η} ≤ Φ_K(η). Integrate against γ_σ: |a_m|^r e^{r²|m|²σ/2} ≤ N_σ(K)^r, i.e. |a_m| ≤ e^{−r|m|²σ/2}N_σ(K). As ∫fK = Σf̂(m)a_{−m}, if f̂(m) = 0 for |m|² < d then N*_σ(f) ≤ C_f e^{−(r/2)dσ}, C_f = Σ|f̂(m)|.

**1.4. Polynomials suffice.** If N_σ(K) < ∞ and F_j is the product Fejér kernel, K_j(z) = ∫K(z−t)F_j(t)dt is a trigonometric polynomial in z, N_σ(K_j) ≤ N_σ(K) (Jensen and translation invariance in y) and ∫fK_j → ∫fK. So in the definition of N*_σ(f) one may take only trigonometric polynomials K.

**1.5. Contraction.** Let p > 2, r = p/(p−1), G a trigonometric polynomial, H_s(z) = Σ_m Ĝ(m)e^{−(p/2)s|m|²}e^{im·z}. Then N_s(H_s) ≤ ‖G‖_r for s > 0.
Proof. Let S_ε = (|H_s|²+ε)^{r/2} and A_ε(s) = ∫∫S_εγ_s dηdy, A_ε(0) = ∫(|G|²+ε)^{r/2}. All functions grow at most like e^{C|η|}, A_ε is continuous on [0,∞), and for s > 0, since ∂_sH = (p/2)Σ∂_j²H and ∂_sγ_s = ½Δγ_s,
A_ε′ = ∫∫[(rp/2)(|H|²+ε)^{r/2−1}Re(H̄Σ∂_j²H) + ½Δ_ηS_ε]γ_s.
Integration by parts in y (∂_{y_j}H = ∂_jH) and (Re H̄∂_jH)² ≤ |H|²|∂_jH|² give
∫(|H|²+ε)^{r/2−1}Re(H̄∂_j²H)dy = −∫(|H|²+ε)^{r/2−2}[(|H|²+ε)|∂_jH|² − (2−r)(Re H̄∂_jH)²]dy ≤ −∫(|H|²+ε)^{r/2−2}|∂_jH|²[(r−1)|H|²+ε]dy.
By 1.1, ∫½Δ_ηS_ε dy = ∫r(|H|²+ε)^{r/2−2}((r/2)|H|²+ε)|∂H|²dy. Since p(r−1) = r, the terms with |H|² cancel and
A_ε′ ≤ r(1−p/2)ε∫∫(|H|²+ε)^{r/2−2}|∂H|²γ_s ≤ 0. So A_ε(s) ≤ A_ε(0); let ε → 0. ∎

**1.6. Lower bound.** ∫fH_σ = Σf̂(m)Ĝ(−m)e^{−(p/2)σ|m|²} = ∫(e^{(p/2)σΔ}f)G. By 1.5 and the density of trigonometric polynomials in L^r: **N*_σ(f) ≥ ‖e^{(p/2)σΔ}f‖_p**. If ‖f‖_p = 1, Hölder with |f|^{p−2}f̄ (norm 1 in L^r) gives ‖e^{sΔ}f‖_p ≥ Re∫(e^{sΔ}f)|f|^{p−2}f̄ = 1 − sk + O_f(s²). With s = (p/2)σ: N*_σ(f) ≥ 1 − (p/2)kσ + O_f(σ²).
**Statement 2 is proved** (1.2, 1.6, 1.3).

## 2. Statement 1: reduction to a finite dimensional problem

**2.1. Kernels.** Let M > 0, κ(t) = (M/2)e^{−M|t|}, γ¹_σ the Gauss density on ℝ with variance σ, h_σ = γ¹_σ * κ, g_σ(η) = Πh_σ(η_j), i.e. g_σ = γ_σ * κ_M with κ_M(η) = Πκ(η_j), and φ = φ_σ = −log g_σ. A prime denotes ∂_σ; φ_j, φ_{jk} are derivatives in η. For σ in a compact subinterval of (0,∞):
(a) h_σ(t) = (M/2)E e^{−M|t−B|}, B ~ N(0,σ), and |t|−|B| ≤ |t−B| ≤ |t|+|B|, so c₁e^{−M|t|} ≤ h_σ(t) ≤ c₂e^{−M|t|}.
(b) |∂_th| ≤ Mh because |κ′| ≤ Mκ. As κ″ = M²κ − M²δ₀, ∂_t²h = M²h − M²γ¹_σ. All t-derivatives of γ¹_σ are ≤ Ce^{−M|t|} ≤ C′h, so by induction |∂_t^jh| ≤ C_jh; since ∂_σh = ½∂_t²h also |∂_σ^a∂_t^bh| ≤ C_{ab}h. Hence all derivatives of φ in (σ,η) of order ≥ 1 are bounded, uniformly in η.
(c) h_σ is log-concave (convolution of log-concave functions, Prékopa–Leindler). So the matrix (φ_{jk}) is positive semidefinite.
(d) g′ = ½Δg, i.e. φ′ = ½(Δφ − |∇φ|²).

**2.2. The space.** Let V = V_M be the span of e^{im·z}, m ∈ ℤⁿ, |m_j| < M/r for all j. For K entire and periodic: ∫∫|K|^r g_σ < ∞ if and only if K ∈ V. Indeed, as in 1.3, |a_m|^r∫e^{−r m·η}g_σ(η)dη ≤ ∫∫|K|^r g_σ, and by (a) the integral on the left is infinite if some |m_j| ≥ M/r; the converse is clear from (a). So V does not depend on σ and has finite dimension.
Put N_{σ,M}(K) = (∫∫|K|^r g_σ)^{1/r}, a norm on V, and N*_{σ,M}(f) = max{|∫fK| : K ∈ V, N_{σ,M}(K) ≤ 1}. N_{σ,M}(K) is continuous in (σ,K) (dominated convergence, (a)), so N*_{σ,M}(f) is continuous in σ. It is positive as soon as M is so large that e^{−im·z} ∈ V for one m with f̂(m) ≠ 0.

**2.3. Limit M → ∞: N*_{σ,M}(f) → N*_σ(f) for every σ > 0.** For K ∈ V, N_{σ,M}(K)^r = ∫Φ_K(γ_σ*κ_M) = ∫(Φ_K*γ_σ)(s)κ_M(s)ds. The function Φ_K*γ_σ is convex by 1.1 and κ_M is an even probability density, so by Jensen this is ≥ (Φ_K*γ_σ)(0) = N_σ(K)^r. Hence N*_{σ,M}(f) ≤ N*_σ(f). Conversely fix a trigonometric polynomial K ≠ 0 in z. For large M, K ∈ V_M, and since Φ_K*γ_σ is continuous with at most exponential growth, N_{σ,M}(K) → N_σ(K). So liminf N*_{σ,M}(f) ≥ |∫fK|/N_σ(K). Take the supremum over K and use 1.4. ∎

A pointwise limit of convex functions is convex. So Statement 1 follows from:

**Proposition 2.4.** Let 1 < r < 2 and let M be so large that N*_{σ,M}(f) > 0. Then σ ↦ log N*_{σ,M}(f) is convex on (0,∞).

## 3. Proposition 2.4 follows from one L²-inequality

**Lemma 3.1 (key lemma, proved in Section 4).** Let σ > 0, K ∈ V, K ≠ 0. There is K₁ ∈ V with
(3.1) ∫∫|K|^{r−2} |(r/2)K₁ − ½Kφ′|² g ≤ ¼∫∫|K|^r φ″ g.

**3.2. Second variation.** Fix σ₀. By compactness there is K₀ ∈ V with N_{σ₀,M}(K₀) = 1 and ∫fK₀ = N*_{σ₀,M}(f) =: a₀ > 0. Take K₁ from Lemma 3.1 for K = K₀, σ = σ₀. For small τ ∈ ℂ let K_τ = K₀ + τK₁ and J(τ) = ∫∫|K_τ|^r g_{σ₀+Re τ}. Let ⟨·⟩_ε be the mean over τ = εe^{iθ}, 0 ≤ θ < 2π. Claim:
(3.2) ⟨J⟩_ε = 1 + ε²{∫∫|K₀|^{r−2}|(r/2)K₁ − ½K₀φ′|²g − ¼∫∫|K₀|^rφ″g} + o(ε²).
Proof. Let q = K₁/K₀ (defined almost everywhere) and P = |1+τq|^r. By (3.1) and the boundedness of φ′, ∫∫|K₀|^r|q|²g < ∞. By 2.1(b), uniformly in η, g_{σ₀+ε cos θ} = g·(1 − ε cos θ φ′ + ½ε²cos²θ(φ′² − φ″) + O(ε³)). For |w| < 1, the mean of |1+e^{iθ}w|^r is Σ_k binom(r/2,k)²|w|^{2k} = 1 + (r²/4)|w|² + O(|w|⁴), and the mean of cos θ|1+e^{iθ}w|^r is (r/2)Re w + O(|w|²) for |w| ≤ ½. So at every point with K₀ ≠ 0
⟨P g_{σ₀+Re τ}/g⟩_ε = 1 + ε²[(r²/4)|q|² − (r/2)φ′Re q + ¼(φ′² − φ″)] + o(ε²) = 1 + ε²[|(r/2)q − ½φ′|² − ¼φ″] + o(ε²).
Domination: |⟨P⟩_ε − 1| ≤ Cε²|q|² (for ε|q| ≤ ½ by the series, else since (1+ε|q|)^r ≤ Cε²|q|²), |P−1| ≤ C(ε|q|+ε²|q|²) and ⟨cos θ⟩_ε = 0. So ε^{−2}|⟨P g_{σ₀+Re τ}/g⟩_ε − 1| ≤ C(1+|q|²), and this is integrable against |K₀|^r g. Dominated convergence gives (3.2). ∎

By (3.1) the bracket in (3.2) is ≤ 0. As log is concave, ⟨log J⟩_ε ≤ log⟨J⟩_ε ≤ o(ε²). For small ε, ∫fK_τ = a₀ + τ∫fK₁ has no zero in |τ| ≤ ε, so ⟨log|∫fK_τ|⟩_ε = log a₀. With v(σ) = log N*_{σ,M}(f) we have v(σ₀+Re τ) ≥ log|∫fK_τ| − (1/r)log J(τ), hence
(3.3) (1/2π)∫₀^{2π} v(σ₀ + ε cos θ)dθ ≥ v(σ₀) − o(ε²) for every σ₀ > 0.

**3.3. Convexity.** v is continuous (2.2). Suppose it is not convex. Then there are a < b and an affine ℓ with ℓ = v at a and b and max_{[a,b]}(v−ℓ) > 0. For small δ > 0 the function u = v − ℓ + δ(σ−a)(σ−b) has a positive maximum on [a,b], at an interior point σ₀. So the mean of u(σ₀+ε cos θ) is ≤ u(σ₀) for small ε. The mean of δ(σ−a)(σ−b) is its value at σ₀ plus δε²/2. So the mean of v(σ₀+ε cos θ) is ≤ v(σ₀) − δε²/2, against (3.3). ∎

## 4. Proof of the key lemma

Fix σ, M, K ∈ V, K ≠ 0; Φ = Φ_K, X = 𝕋ⁿ×ℝⁿ; sums over repeated indices j,k. For functions of η: ∂̄_j = (i/2)∂_{η_j}, ∂_j = −(i/2)∂_{η_j}, so ∂_j∂̄_kφ = ¼φ_{jk}, ∂̄_j∂̄_kφ = −¼φ_{jk}.
For ε > 0: ω_ε = (|K|²+ε)^{r/2−1}g = e^{−ψ_ε}, ψ_ε = φ + (1−r/2)log(|K|²+ε). It is smooth and ω_ε ↑ |K|^{r−2}g as ε ↓ 0.

**4.1.** ∫∫|K|^{r−2}|∂K|²g < ∞. If χ(η) is smooth and χ, ∇χ, D²χ are O(g), then
(i) ∫∫r²|K|^{r−2}∂_jK\overline{∂_kK}χ = ∫Φ ∂_{η_j}∂_{η_k}χ dη, (ii) ∫∫r|K|^{r−2}Im(K̄∂_jK)χ = ∫Φ ∂_{η_j}χ dη.
Proof. By 1.1, ∫∫4∂_j∂̄_kS_ε χ = ∫(∫S_εdy)∂_{η_j}∂_{η_k}χ dη; there are no boundary terms, because |K|^r = O(e^{M₁Σ|η_j|}) with M₁ < M. For j = k, χ = g, 1.1 gives 4∂_j∂̄_jS_ε ≥ r²(|K|²+ε)^{r/2−1}|∂_jK|², and the right side is bounded for ε → 0; monotone convergence gives the first claim. As 4|∂_j∂̄_kS_ε| ≤ 2r|K|^{r−2}|∂K|², dominated convergence gives (i). (ii) follows in the same way from ∂_{η_j}S_ε = −r(|K|²+ε)^{r/2−1}Im(K̄∂_jK). ∎

**4.2. The field B.** Let **B_j = K∂̄_jφ − (r/2)∂_jK** = (i/2)Kφ_j − (r/2)∂_jK, and for vector fields β, β̃ on X
q_ε(β,β̃) = ∫∫[¼φ_{jk}β_j\overline{β̃_k} + Σ_{j,k}∂̄_kβ_j\overline{∂̄_kβ̃_j}]ω_ε (positive semidefinite by 2.1(c)). Then
(4.1) q_ε(B,B) → ¼∫∫|K|^rφ″g as ε → 0.
Proof. ∂̄_kB_j = −¼Kφ_{jk}. By 4.1 and dominated convergence q_ε(B,B) tends to ∫∫[¼φ_{jk}B_jB̄_k + (1/16)|K|²φ_{jk}²]|K|^{r−2}g, and
φ_{jk}B_jB̄_k = ¼|K|²φ_{jk}φ_jφ_k + (r²/4)φ_{jk}∂_jK\overline{∂_kK} − (r/2)φ_{jk}φ_k Im(K̄∂_jK).
By (i) with χ = φ_{jk}g and (ii) with χ = φ_{jk}φ_kg the limit is ∫ΦR dη with
16R = φ_{jk}φ_jφ_kg + ∂_j∂_k(φ_{jk}g) − 2∂_j(φ_{jk}φ_kg) + φ_{jk}²g (here ∂_j = ∂_{η_j}).
We show 16R = 4φ″g. From 2.1(d): 2φ′_j = φ_{jkk} − 2φ_{jk}φ_k and φ″ = ½Δφ′ − φ_jφ′_j, so 4φ″g = 2∂_j(φ′_jg) − 2φ_jφ′_jg = ∂_j((φ_{jkk}−2φ_{jk}φ_k)g) − φ_jφ_{jkk}g + 2φ_{jk}φ_jφ_kg. As ∂_k(φ_{jk}g) = (φ_{jkk}−φ_{jk}φ_k)g,
16R − 4φ″g = −∂_j(φ_{jk}φ_kg) + φ_{jk}²g + φ_jφ_{jkk}g − φ_{jk}φ_jφ_kg = 0. ∎

**4.3. B solves the dual equation.** Let F = −½Kφ′ and α_j = ∂̄_jF = −½K∂̄_jφ′. There are numbers e_ε → 0 such that for all β ∈ C_c^∞(X;ℂⁿ)
(4.2) |∫∫α_jβ̄_jω_ε| ≤ (q_ε(B,B)^{1/2} + e_ε) q_ε(β,β)^{1/2}.
Proof. ∂̄_kB_j = K∂̄_j∂̄_kφ and ∂_kω_ε = −(∂_kφ + (1−r/2)K̄∂_kK/(|K|²+ε))ω_ε. With ρ_ε = (1−r/2)ε/(|K|²+ε), integration by parts gives
∫∫∂̄_kB_j\overline{∂̄_kβ_j}ω_ε = −∫∫[(r/2+ρ_ε)∂_kK ∂̄_j∂̄_kφ + K(∂_k∂̄_j∂̄_kφ − ∂̄_j∂̄_kφ ∂_kφ)]β̄_jω_ε.
2.1(d) reads φ′ = 2(∂_k∂̄_kφ − ∂_kφ∂̄_kφ). Apply ∂̄_j: ∂_k∂̄_j∂̄_kφ − ∂̄_j∂̄_kφ∂_kφ = ½∂̄_jφ′ + ∂̄_j∂_kφ∂̄_kφ. So the right side is
∫∫[α_j + ¼(r/2+ρ_ε)φ_{jk}∂_kK − ¼φ_{jk}K∂̄_kφ]β̄_jω_ε = ∫∫[α_j − ¼φ_{jk}B_k + ¼ρ_εφ_{jk}∂_kK]β̄_jω_ε.
Hence ∫∫α_jβ̄_jω_ε = q_ε(B,β) − ¼∫∫ρ_εφ_{jk}∂_kKβ̄_jω_ε. By Cauchy–Schwarz the last term is ≤ e_εq_ε(β,β)^{1/2} with e_ε² = ¼∫∫ρ_ε²φ_{jk}∂_jK\overline{∂_kK}ω_ε ≤ C∫∫ρ_ε²|K|^{r−2}|∂K|²g → 0 (4.1; 0 ≤ ρ_ε ≤ 1 and ρ_ε → 0 where K ≠ 0). Cauchy–Schwarz for q_ε(B,β) gives (4.2). ∎

**4.4. Bochner identity.** ⟨·,·⟩ and ‖·‖ are taken in H_ε = L²(X, ω_ε dydη). For smooth β = (β_j) let ∂̄*β = −Σ_jD_jβ_j, D_j = ω_ε^{−1}∂_j(ω_ε·) = ∂_j − ∂_jψ_ε, and (∂̄β)_{jk} = ∂̄_jβ_k − ∂̄_kβ_j, ‖∂̄β‖² = ½Σ_{j,k}‖(∂̄β)_{jk}‖². The formal adjoint of ∂̄_j is −D_j, and [∂̄_k, D_j] = −∂_j∂̄_kψ_ε. For β ∈ C_c^∞(X;ℂⁿ):
‖∂̄*β‖² = Σ⟨D_jβ_j, D_kβ_k⟩ = −Σ⟨∂̄_kD_jβ_j, β_k⟩ = Σ⟨∂̄_kβ_j, ∂̄_jβ_k⟩ + Σ⟨∂_j∂̄_kψ_ε β_j, β_k⟩, ‖∂̄β‖² = Σ‖∂̄_kβ_j‖² − Σ⟨∂̄_kβ_j, ∂̄_jβ_k⟩.
Adding, and using that ∂_j∂̄_kψ_ε = ¼φ_{jk} + (1−r/2)ε∂_jK\overline{∂_kK}/(|K|²+ε)² with a positive semidefinite second term (here **r < 2** is used):
(4.3) ‖∂̄*β‖² + ‖∂̄β‖² ≥ q_ε(β,β).

**4.5. Minimal solution.** Let O_ε be the space of holomorphic functions in H_ε. O_ε ⊂ V: by Hölder (exponents 2/r, 2/(2−r)), ∫∫|G|^rg ≤ (∫∫|G|²ω_ε)^{r/2}(∫∫(|K|²+ε)^{r/2}g)^{1−r/2} < ∞, then use 2.2. So O_ε is closed. F = −½Kφ′ ∈ H_ε since φ′ is bounded. Let w_ε = F − (projection of F to O_ε) = F + (r/2)K_{1,ε}, K_{1,ε} ∈ V, w_ε ⊥ O_ε. Then
(4.4) ‖w_ε‖ ≤ q_ε(B,B)^{1/2} + e_ε.
Proof. Write w = w_ε. Let W = {u ∈ H_ε : ∂̄_ju ∈ H_ε for all j} (Hilbert space). For δ > 0 the Riesz theorem gives u_δ ∈ W with Σ⟨∂̄_ju_δ, ∂̄_jv⟩ + δ⟨u_δ, v⟩ = ⟨w, v⟩ for all v ∈ W. So −ΣD_j∂̄_ju_δ + δu_δ = w, an elliptic equation (principal part −¼Δ) with smooth data; u_δ is smooth. Let β = β_δ = (∂̄_ju_δ)_j. Then β is smooth, in H_ε, ∂̄β = 0, ∂̄*β = w − δu_δ.
*δu_δ → 0 along a sequence.* With v = u_δ: Σ‖∂̄_ju_δ‖² + δ‖u_δ‖² = ⟨w,u_δ⟩. So ‖δu_δ‖ ≤ ‖w‖, Σ‖∂̄_j(δu_δ)‖² ≤ δ‖w‖² → 0 and ‖δu_δ‖² ≤ ⟨w,δu_δ⟩. A weak limit v₀ of δu_δ satisfies ∂̄v₀ = 0, so v₀ ∈ O_ε, ⟨w,v₀⟩ = 0, and therefore ‖δu_δ‖ → 0. Hence ∂̄*β_δ → w in H_ε.
*Cut-off.* Let χ_R(η) = χ(η/R), χ ∈ C_c^∞, 0 ≤ χ ≤ 1, χ = 1 near 0. ∂̄*(χ_Rβ) = χ_R∂̄*β − Σ∂_jχ_Rβ_j and (∂̄(χ_Rβ))_{jk} = ∂̄_jχ_Rβ_k − ∂̄_kχ_Rβ_j, with |∇χ_R| ≤ C/R; so ∂̄*(χ_Rβ) → ∂̄*β and ∂̄(χ_Rβ) → 0 in L² for R → ∞. Since ∫∫α_jχ_Rβ̄_jω_ε = ⟨F, ∂̄*(χ_Rβ)⟩, (4.2) and (4.3) for χ_Rβ give in the limit |⟨F,∂̄*β⟩| ≤ (q_ε(B,B)^{1/2}+e_ε)‖∂̄*β‖. Now δ → 0: |⟨F,w⟩| ≤ (q_ε(B,B)^{1/2}+e_ε)‖w‖, and ⟨F,w⟩ = ‖w‖² because w−F ∈ O_ε ⊥ w. ∎

**4.6. ε → 0.** By (4.4) and (4.1), ∫∫|w_ε|²ω_ε is bounded, by Hölder as in 4.5 also ∫∫|w_ε|^rg, so K_{1,ε} is bounded in V. Along a sequence K_{1,ε} → K₁ ∈ V, w_ε → w = (r/2)K₁ − ½Kφ′ pointwise, ω_ε → |K|^{r−2}g almost everywhere. Fatou: ∫∫|K|^{r−2}|w|²g ≤ liminf(q_ε(B,B)^{1/2}+e_ε)² = ¼∫∫|K|^rφ″g. This is (3.1). ∎ (Lemma 3.1)

**Statement 1 is proved:** Lemma 3.1 ⇒ Proposition 2.4 (Section 3) ⇒ Statement 1 (Section 2).

## 5. Statement 3

p = 2: Parseval, Re∫f̄(−Δf) = Σ|m|²|f̂(m)|² ≥ d∫|f|². Let p > 2, r = p/(p−1), and by homogeneity ‖f‖_p = 1; k as in Statement 2. Let v(σ) = log N*_σ(f) (finite by 1.2, and N*_σ(f) ≥ N*_{σ,M}(f) > 0). By Statements 1 and 2, v is convex on (0,∞), v ≤ 0, v(σ) ≥ −(p/2)kσ + O_f(σ²) for σ → 0, v(σ) ≤ log C_f − (r/2)dσ. In particular v(0+) = 0.
For 0 < σ < τ < T convexity gives (v(τ)−v(σ))/(τ−σ) ≤ (v(T)−v(τ))/(T−τ) ≤ (log C_f − (r/2)dT − v(τ))/(T−τ), which tends to −(r/2)d for T → ∞. So v(τ) ≤ v(σ) − (r/2)d(τ−σ); with σ → 0, v(τ) ≤ −(r/2)dτ for all τ > 0. Together with the lower bound, −(p/2)kτ + O_f(τ²) ≤ −(r/2)dτ. Divide by τ → 0: **k ≥ (r/p)d = d/(p−1)**.
Semigroup: f_t = e^{tΔ}f is a trigonometric polynomial with the same spectral condition, A(t) = ∫|f_t|^p is C¹ and A′ = −p Re∫|f_t|^{p−2}f̄_t(−Δf_t) ≤ −(pd/(p−1))A. So A(t) ≤ e^{−pdt/(p−1)}A(0). **Statement 3 is proved.** ∎

## 6. Statement 4

Let Σh_k(x)s^k/k! = e^{sx−s²/2}, H_α(x) = Πh_{α_j}(x_j), NH_α = |α|H_α, |α| = Σα_j, and f = Σ_{|α|≥d}c_αH_α a finite sum, c_α ∈ ℂ. For L ≥ 1 take the torus 𝕋^{nL} with coordinates y_{jl} (j ≤ n, l ≤ L), ξ_{jl} = √2 cos y_{jl}, and define P_k^{(j)} by Π_{l≤L}(1+sξ_{jl}/√L) = Σ_kP_k^{(j)}s^k/k!. P_k^{(j)} is a linear combination of products of k different ξ_{jl}, and such a product contains only frequencies with exactly k entries ±1 and all others 0, so |m|² = k. Put F_L = Σc_αΠ_jP^{(j)}_{α_j}. The term with index α has only frequencies with |m|² = |α|. Hence F̂_L(m) = 0 for |m|² < d and e^{tΔ}F_L = Σe^{−t|α|}c_αΠ_jP^{(j)}_{α_j}: this is the function built in the same way from e^{−tN}f. Statement 3 on 𝕋^{nL} gives ‖e^{tΔ}F_L‖_p ≤ e^{−dt/(p−1)}‖F_L‖_p. So it suffices to show, for every finite sum f = Σc_αH_α:
(6.1) ‖F_L‖_p → ‖f‖_{L^p(γ)} for L → ∞.
Proof. Let X_j = L^{−1/2}Σ_lξ_{jl}, R_{j,i} = L^{−i/2}Σ_lξ_{jl}^i. As formal power series in s, Π_l(1+sξ_{jl}/√L) = exp(sX_j − s²R_{j,2}/2 + s³R_{j,3}/3 − …). So P_k^{(j)} = Q_k(X_j,R_{j,2},…,R_{j,k}) with a polynomial Q_k that does not depend on L, and Q_k(x,1,0,…,0) = h_k(x). The ξ_{jl} are independent, |ξ_{jl}| ≤ √2, with mean 0 and variance 1. So |R_{j,2}| ≤ 2, R_{j,2} → 1 in probability, |R_{j,i}| ≤ 2^{i/2}L^{1−i/2} → 0 for i ≥ 3, and (X_1,…,X_n) converges in distribution to a standard Gaussian vector (central limit theorem, independence in j). So F_L → f(Gauss vector) in distribution. By Hoeffding's lemma E e^{λX_j} ≤ e^{λ²}, so all moments of the X_j are bounded uniformly in L and sup_L E|F_L|^{2p} < ∞. So |F_L|^p is uniformly integrable and (6.1) follows. **Statement 4 is proved.** ∎

## 7. Remarks

**What is proved.** Statements 1–4 as given, with the constants as given; no gap known to me. Standard facts used without proof: Prékopa–Leindler, Hölder, Jensen, Fatou, Riesz representation, elliptic regularity, central limit theorem, Hoeffding's lemma. No paper was used.
**Why the usual estimate is not enough.** The estimate for ∂̄ with the curvature term only would need φ(σ,η) convex in (σ,η). For the Gauss weight this fails by n/(2σ²), because of (n/2)log σ. The loss is recovered exactly by the term Σ‖∂̄_kβ_j‖² in q_ε; the field B solves the dual equation because g′ = ½Δg.
**ℝⁿ with Lebesgue measure** (not in the statements file; easy consequence of Statement 3). Let f be a Schwartz function, f̂(ξ) = ∫f(x)e^{−iξ·x}dx of compact support and 0 for |ξ|² < d. Then ‖e^{tΔ}f‖_p ≤ e^{−dt/(p−1)}‖f‖_p for p ≥ 2, t ≥ 0. Proof: for λ > 0 let f_λ(y) = Σ_{m∈ℤⁿ}f(λ(y+2πm)). Its Fourier coefficients are (2πλ)^{−n}f̂(m/λ), so f_λ is a trigonometric polynomial with frequencies |m|² ≥ λ²d, and e^{(t/λ²)Δ}f_λ = (e^{tΔ}f)_λ. Statement 3 gives ‖(e^{tΔ}f)_λ‖_p ≤ e^{−dt/(p−1)}‖f_λ‖_p on 𝕋ⁿ. For a Schwartz function u, (2πλ)ⁿ∫|u_λ|^p → ∫_{ℝⁿ}|u|^p for λ → ∞. ∎
**Numerical checks (not part of the proof).** (3.1) with the best K₁ holds for random K in dimension 1 (15 cases) and 2 (6 cases), the two sides differ by 0.02% to 8%; (4.1) as an equality for ε = 0: up to quadrature error 10^{−6} (n = 1) and 3·10^{−4} (n = 2); the second differences of log N*_{σ,M}(f) are positive in 3 examples; in dimension 1 with d = 4, p = 3, 4, 8, the minimum of k(p−1)/d over 3000 random f was at least 2.
Finished: 30 December 2026, 07:38 Pacific.
