Curated by Paata Ivanisvili

# Hostile audit A: the fifth Busemann–Petty problem in high dimensions (target volume-product-global)

**Audited file:** `constructor_A.md`, md5 cfd4a173b74eff0e8b6d00b7e181d94a. **State of this report: first version, 22 December 2026, in progress.** Audit started 11:27 PT.

| Claim | Verdict |
|---|---|
| Theorem 1 (n ≥ n₀: h_K·A_K constant implies ellipsoid) | **VALID** |
| Theorem 2 (\|IK\|\|(IK)°\| ≥ (1−C(log n)⁴/n)κ_n² for all K) | **VALID** |

No gap was found. Every step was derived again; the constants depend only on fixed numbers (k, p, q, k₀) and never on n. The required changes (Section 5) concern citations and wording, not the proofs.

## 1. What was checked, step by step
Numbers as in `constructor_A.md`.

**(2.1), (2.2).** Integration over the (n−k)-dimensional subspaces F^⊥ gives E|Z|^{−k} = c_{n,k}·(mean over F ∈ G_{n,k} of the density of P_FZ at 0); the constant c_{n,k} is the same for Z and Z′ and cancels. The marginal is even and log-concave, so its value at 0 is at most C_k(det Σ_F)^{−1/2} (bound for the isotropic constant in the *fixed* dimension k). (2.2): with m = k+1, m!·e_m ≥ ∏_{j≤k}(τ²−j max s_i²) ≥ (τ²/2)^m under the stated condition, and ∫t^{k/2−1}(1+(tτ²)^{k+1})^{−1/2}dt converges because the exponent at infinity is −3/2. Correct.

**Lemma 1.** (a) *Existence.* The bound (2.3) holds for every T ∈ SL(n): for t ≥ 1 the product is at least ∏2ts_i² = (2t)ⁿ. So Λ(T) → a number ≤ C2^{−n/2} < Λ(Id) as τ → ∞; the set {T ∈ SL(n): τ ≤ R} is compact and Λ is continuous on it. The maximum exists. No smoothness of K is used: Λ is an integral over K. (b) *Euler equation.* e^{tN}T₀ ∈ SL(n) for symmetric N of trace 0; differentiation under the integral is allowed, since E|X|^{−1} < ∞. This gives (P). (c) *Equivalence with the isotropic position.* First s_e² ≤ Cτ³Λ/n (by P(|X| > aτ) ≤ a^{−2} and Borell); with τ ≤ C√n log n and (2.3), max s_e² ≤ Cτ²log n/n ≪ τ², so (2.2) applies with k = 1 and removes the logarithm; then τ ≤ C√n, s_e² ≤ C; and (2.2) with k = 6 gives s_e² ≥ c. The order of these steps matters, and it is right.
 *Only one linear normalization is used.* The other normalization, E log h_K = 0, is a dilation, and (P), r, G, d, S do not change under dilations. There is no conflict.

**(2.5), (2.6).** Correct. (2.2) is applied to X and to P_{u^⊥}X, whose covariances lie between c and C, for k up to an absolute number (about 4k₀+2 in the end). EF⁴ ≤ CP²E|∇F|⁴ follows from the Poincaré inequality for F². In (2.6) the part s < ½ is controlled by E s^{−2j} ≤ C and the fourth moment.

**Lemma 2.** (a) is integration in polar coordinates. (b) r₂ = 0 is exactly (P). (c) is the point where a function r that may vary by a factor e^{cn} becomes harmless: only *one-dimensional* marginals and |P_{u^⊥}X| occur, for a fixed u. (d) 1/12 ≤ f(0)²Var ≤ ½ for even log-concave densities (also (1.1) in Klartag's paper).

**3.1, kernels.** Derived again: ⟨w,w′⟩ for w′ in a random great subsphere through a point orthogonal to w has the density ∝ (1−t²)^{(n−4)/2}; −Δz^{−a} = 2a(n−3−2a)z^{−a−1}−2a(n−2−2a)z^{−a}; 𝒦₁, 𝒦₂ as stated. Fluxes through small spheres around ±w vanish for n > 6. Taylor coefficients: 𝒦₁ positive for m ≥ 1, n ≥ 6; 𝒦₂ for m ≥ 1, n ≥ 10 (for n = 9, m = 1 it is −9, so the restriction is needed).

**Lemma 3 (sum over all degrees).** ⟨w,w′⟩^{2m} = ⟨w^{⊗2m},w′^{⊗2m}⟩, so γ_{m,k} ≥ 0, and γ_{m,k} = 0 for k > 2m. For k ≥ k₀ = 2M the multiplier E_kλ_k² is *exactly* Σ_{m≥M}q_mγ_{m,k}; adding the nonnegative terms with k < k₀ gives E_wE_{w′}rr′Σ_{m≥M}q_mt^{2m} (monotone convergence). So the whole tail in k, up to infinity, is controlled by one double integral, and no separate estimate for k → ∞ is needed. The negative coefficient q₀ does not enter, because M ≥ 2. The double integral is ≤ C_Mn·n^{−M} by Lemma 2(c), for every fixed w′. Correct; this is the main new idea of the a priori bound.

**3.2.** (4k+12)(k+4) ≤ 6k(k+6) for k ≥ 4, and log((k+7)/(k+1)) ≥ 6/(k+4). So E_kλ_k² decreases for even k ≥ 4, n ≥ 8: the gap is uniform in k.

**Lemma 4.** E T(N)² = 4!‖T‖² for a tensor with zero traces, and E|N|⁸ = n(n+2)(n+4)(n+6): correct. (i) tr(T_{kl}) = 0 is used to subtract κId; |Σ−κId| ≤ C(P/n)^{1/2} in operator norm gives the Hilbert–Schmidt norm ≤ CP^{1/2}, which is exactly what is needed. (ii) The fields ∇F_i exist by Riesz' theorem on H¹(K) modulo constants (K is a Lipschitz domain, polynomials belong to H¹(K), E X_i = 0); ΣE|∇F_i|² ≤ P·E|X|²; 4E T(X) = ΣE⟨∇F_i,∇∂_iT(X)⟩ with ∂_i∂_jT = 12T(x,x,e_i,e_j). (iii) The component T(X,X,X,e_l) is odd, hence has mean 0; two applications of the Poincaré inequality and (i) give P³‖T‖². Powers of n: Λ^{−1}τ^{−5}·Pn^{1/2}·n² = Pn^{1/2}. The supremum over *all* g ∈ H₄ is taken, so the full quadratic form ‖r₄‖² is covered. (4.1) follows with Lemma 3, k₀ = 6.

**Lemma 5.** (a) x = ∇h_M(w) ∈ M and y = ∇‖·‖_M(w) ∈ M° for almost every w, ⟨x,y⟩ ≤ 1, and ⟨x,y⟩ = e^d(1−⟨∇ψ,∇φ⟩). Correct for every convex body with 0 inside; no smoothness. (b) (Δ+n−1)e^{−φ} is a nonnegative measure (convexity of the gauge), so Δφ ≤ n−1+|∇φ|² as measures; since d ≥ 0 is continuous, ∫d dΔφ ≤ Cn·b has the right sign. E|∇φ|² ≤ CnE⟨∇φ,∇ψ⟩, and the Cauchy–Schwarz inequality gives (b). (c) Δψ ∈ L² by Lemma 3 with k₀ = 4, so E⟨∇ψ,∇d⟩ = −E[dΔψ]. The constant in front of ϑb is absolute (it comes only from d ≤ C, c ≤ G ≤ C), so ϑ can be absorbed. The fourth moment of the low part: Gaussian hypercontractivity for the homogenized polynomial and E|N|^{2j} ≤ (E|N|^{4j})^{1/2}; the constant 3^{2j} does not depend on n.

**Theorem 2.** |M||M°|/κ_n² = E e^{nφ}E e^{−nψ} ≥ e^{−nb} (Jensen), nb ≤ CP⁴/n. Correct.

## 2. Section 6: is the self-improving step circular?
No. It is one inequality for one number δ, not an iteration.
- *Step 1.* Uses the equation (K is a multiple of M) and the Blaschke–Santaló inequality; δ² ≤ C·nb. It needs nb ≤ 1, which Theorem 2 gives for n ≥ n₀, with an absolute n₀.
- *Step 2.* The only hypothesis is δ ≤ c. Hölder: E|r−1||g| ≤ (E|r−1|)^{1−1/q}(E|r−1||g|^q)^{1/q}. The moment E r|g|^q ≤ C_{k,q} uses the closeness of r_*dσ to dσ in total variation only to get a set of measure ≥ ½ on which |Y| ≤ C_kn^{k/2}; then Carbery–Wright gives all moments. The constant depends on k and q only.
- *Step 3.* From (6.3) and Lemma 5(c): δ² ≤ C(n^{−2}δ^{2−2/q}+n^{2−k₀/4}). I checked the cross terms: (n·n^{−3}δ^{2−2/q})² ≤ n^{−4}δ^{2−2/q} and (n·n^{1−k₀/2})² ≤ n^{1−k₀/4} for k₀ ≥ 4. With q = 20, k₀ = 180: δ ≤ max(C n^{−20}, C n^{−21.5}) ≤ n^{−19}. The indices are fixed before n₀ is chosen. The gain n^{−2} is a true power of n, and it is compared only with the fixed power δ^{−2/q}; the powers of log n enter only through "nb ≤ 1" at the start.
- *Step 4.* Closeness of volumes gives closeness of all central sections, by monotonicity and by concavity of f^{1/(n−1)}. Exponents: δ^{2/3}n ≤ n^{−11}, nδ^{1/2} ≤ n^{−8.5}. Correct, uniformly in u. It uses h_K ≥ c in the normalization E log h_K = 0, which holds because h_K is a constant times 1/G and c ≤ G ≤ C.
- *Step 5.* Here all inequalities are for the same body: r₂ = 0 by (P), Eψ = 0 by the dilation. E(r−1)² ≤ Cn²Eφ² ≤ Cn²(n^{−1}+εn)S ≤ CnS, and S ≤ E₄λ₄²E(r−1)² ≤ Cn^{−3}·CnS. So S ≤ Cn^{−2}S with S < ∞, hence S = 0. This is an exact equality, not an approximation: the passage from "closer than n^{−8}" to "equal" is the contraction S ≤ Cn^{−2}S. The factor agrees with the exact linearization ((n−1)λ₄)² = 9/(n+1)².

## 3. Black boxes, compared with the sources
- **Klartag** (arXiv:2303.14938 = Ars Inveniendi Analytica 2023, Paper No. 4): Theorem 1.2 is ψ_n ≤ C√(log n), where ψ_n is the supremum of the isoperimetric constants over all isotropic log-concave measures in ℝⁿ. With (1.4) of that paper, C_P(μ) ≤ 4ψ_μ². So C_P ≤ C log n, as used. The uniform measure on K is log-concave; the change to covariance Σ costs the factor ‖Σ‖ ≤ C.
- **Carbery–Wright** (Math. Res. Lett. 8 (2001), 233–248), Theorem 8, p. 244: (∫|p|^{q/d}dμ)^{1/q}·α^{−1/d}μ{|p| ≤ α} ≤ Cq for polynomials of degree ≤ d and log-concave probability measures μ. With μ{|p| ≤ α} ≥ ½ this is the form used, with the constant (2C·kp)^k. Correct.
- **Borell's lemma**: used for one-dimensional marginals only. **Busemann, Blaschke–Santaló, Brunn–Minkowski**: used in their standard form for origin-symmetric convex bodies.
