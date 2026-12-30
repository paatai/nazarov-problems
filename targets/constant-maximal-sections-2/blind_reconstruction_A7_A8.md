Curated by Paata Ivanisvili

# N110, blind reconstruction of Theorems 33, 34 (A7) and 32 (A8)

Last saved 2026-12-30 02:19 PST. Read: OWN_VM_RULES.md, CHECK_BRIEF.md, the sheet problems/N110-*/problem.tex, blind_inputs/n110_A7_blind_statements.md (md5 612a942164b625ac439eea279f7be833), blind_inputs/n110_A8_blind_statements.md (md5 405c4a3d49bdf0664885b95833a42191). Not opened: targets/constant-maximal-sections*, paper/constant-maximal-sections*, any audit or other report. (The paper constant-maximal-sections-directions, whose statements were permitted for Theorem 32, is not in my checkout; it was not needed.)

| Statement | Status | Level |
|---|---|---|
| Theorem 33 (odd Lipschitz solutions of V = c, uncountably many) | PROVED (complete proof, section 3) | 1 |
| Theorem 34 (finitely many frequencies in longitude, half-turn symmetry) | PROVED (complete proof, section 1) | 1 |
| Theorem 32 (a), (b), (c) (lower bound through the top component) | PROVED: (a), (b), (c) (complete proofs, section 2) | 1 |

## Main ideas

* **Theorem 34.** On the circle u ⟂ e the function V is 2π times the variance in ϑ of ∂_βφ/sin ϑ. The half-turn and oddness make every f_k real or purely imaginary, so the coefficient of e^{2ikβ} for the largest active k is ± a positive number. One line per step.
* **Theorem 32.** On the complex null cone the degree-2L part of V_p is β_L p_L², β_L = L²|C| Var(t^{L-1}) > 0; the exponential constants in the comparison of the L²-norms on the sphere and on the null cone cancel. (b) and (c) follow from (a) by perturbation. No result of `constructor_A2.md` is used.
* **Theorem 33.** Relaxation V_φ(u) + ∫_{C_u} Σ_i D_i⟨ξ_i,u⟩² = c with an orthonormal frame ξ_i (stereographic coordinates) and D_i > 0. A wave of high frequency in the direction ξ_j changes D_j by 2h(μ_φ(ξ_j) − v_j) − h² + o(1) uniformly, h = the change of v_j = ∂_{ξ_j}φ, and leaves D_i + v_i² − 2μ_φ(ξ_i)v_i unchanged up to o(1): this gives the Lipschitz bound. Then a Baire category argument in C(S^{d-1}).

## 0. Notation

S = S^{d-1}, n = d−1, m = d−2 = dim C_u. For a Lipschitz φ: M_φ(u) = ∫_{C_u} ∂_uφ, μ_φ = M_φ/|C|, so

V_φ(u) = ∫_{C_u} (∂_uφ − μ_φ(u))² = ∫_{C_u} (∂_uφ)² − |C| μ_φ(u)².

C_{−u} = C_u and μ_φ(−u) = −μ_φ(u). The tangent spaces at θ and −θ are both θ^⊥. If φ is odd, then ∇φ(−θ) = ∇φ(θ), so ∂_uφ is *even* on C_u; if φ is even, ∂_uφ is *odd* on C_u.

## 1. Theorem 34: PROVED

Let e = (0,0,1), θ = (sin ϑ cos β, sin ϑ sin β, cos ϑ), and let the axis of the half-turn be R(1,0,0) (a shift of β multiplies every f_k by a constant of modulus 1).

**Step 1 (V on the circle).** Let u = (cos α, sin α, 0). C_u consists of the two meridians β = α ± π/2 (arc length ϑ) and the poles. The unit vector in the direction of growing β is b = (−sin β, cos β, 0), and ∂_bφ = g := ∂_βφ / sin ϑ; |g| ≤ sup|∇φ|. For β = α + π/2 we have b = −u, for β = α − π/2 we have b = u. Oddness means φ(π−ϑ, β+π) = −φ(ϑ,β), hence g(π−ϑ, β+π) = −g(ϑ,β). So with β = α + π/2

∫_{C_u} (∂_uφ)² = 2∫_0^π g(ϑ,β)² dϑ, ∫_{C_u} ∂_uφ = −2∫_0^π g(ϑ,β) dϑ,

V_φ(u) = 2∫_0^π g² dϑ − (2/π)(∫_0^π g dϑ)² = 2∫_0^π G(ϑ,β)² dϑ, G := g − (1/π)∫_0^π g dϑ. (1.1)

**Step 2 (coefficients).** f_k(ϑ) = (1/2π)∫φ e^{−ikβ}dβ is C¹ on (0,π), f_{−k} = conj f_k. So g = Σ_{0<|k|≤N} g_k e^{ikβ}, g_k = ik f_k / sin ϑ (bounded), and G = Σ_{0<|k|≤N} G_k e^{ikβ}, G_k = g_k − (1/π)∫_0^π g_k.

**Step 3 (half-turn).** The half-turn is (ϑ,β) → (π−ϑ, −β). With oddness, φ(ϑ,β) = φ(π−ϑ,−β) = −φ(ϑ, π−β). Comparing the coefficients of e^{ikβ}: f_k = −(−1)^k f_{−k} = −(−1)^k conj f_k. So f_k is real for odd k, purely imaginary for even k, and f_0 = 0 (f_0 is real and purely imaginary). Hence for k ≠ 0: G_k = ε_k R_k with a constant ε_k ∈ {1, i} and a real function R_k.

**Step 4.** Suppose that not all G_k vanish, and let K ≥ 1 be the largest |k| with G_k ≢ 0. By (1.1) V_φ(u) is a trigonometric polynomial in β = α + π/2, and its coefficient at e^{2iKβ} is 2∫_0^π G_K² dϑ = 2ε_K² ∫_0^π R_K² dϑ ≠ 0. Since 2K ≠ 0, V_φ is not constant on the circle, a contradiction. So G_k = 0, that is g_k = c_k is constant and f_k = (c_k/ik) sin ϑ, for all k ≠ 0.

**Step 5 (the pole).** Let k ≥ 2. With the rotations ρ_t about e, f_k(ϑ)e^{ikβ} = (1/2π)∫_0^{2π} φ(ρ_tθ)e^{−ikt}dt is a C¹ function on S². In the coordinates (θ_1,θ_2) near e it is (c_k/ik) r e^{ikβ}, r = |(θ_1,θ_2)|: homogeneous of degree 1 and differentiable at 0, hence linear in (θ_1,θ_2). For k ≥ 2 this forces c_k = 0. So φ = 2Re((c_1/i) sin ϑ e^{iβ}), a linear function. ∎

*Remarks.* No extra hypothesis was needed. The half-turn cannot simply be omitted: φ = cos³ϑ is odd, V_φ = 0 on the circle u ⟂ e, and φ is not linear.

## 2. Theorem 32: PROVED

In this section ‖·‖₂ is the L²(S)-norm for the *normalized* measure, H_k also denotes the homogeneous harmonic polynomials on R^d with complex coefficients, extended to C^d, z·w = Σ z_i w_i, ζ₀ = e_1 + ie_2, and

𝒩 = {ξ + iη : ξ, η ∈ S, ξ ⟂ η} ⊂ {z ∈ C^d : z·z = 0}, with the O(d)-invariant probability measure (dim 𝒩 = 2d−3).

### 2.1 Top components on the null cone

(N1) Let F be a polynomial all of whose terms have degrees ≤ k and ≡ k mod 2, F_k its part of degree k. The component h_k of F|_S in H_k satisfies h_k(z) = F_k(z) for z ∈ 𝒩. (Make F homogeneous of degree k with powers of |x|², which vanish on 𝒩, and use F̃ = Σ_l h_{k−2l}|x|^{2l}.)

(N2) Let RQ(u) = ∫_{C_u} Q. For even k, R acts on H_k as a number r_k (Funk–Hecke). For h = (θ·ζ₀)^k and u = e_1 one has h(e_1) = 1, so r_k = ∫_{C_{e_1}} (iθ_2)^k = (−1)^{k/2}|C| E t^k, where t is a coordinate of a uniformly distributed point of S^{d−2}. If Q is homogeneous of even degree k, then RQ is the restriction of a polynomial of degree ≤ k with even degrees, and by (N1) its part of degree k equals r_k Q(z) on 𝒩.

**Lemma 2.1.** Let L ≥ 3 be odd, p ∈ 𝒪_L. Then V_p is a polynomial of degree ≤ 2L with even degrees, and its component in H_{2L} is on 𝒩 equal to β_L p_L(z)², β_L = L²|C| Var(t^{L−1}).

*Proof.* For θ ∈ C_u, ∂_up(θ) = Σ_a u_a D_ap(θ), D_a the partial derivatives of the solid harmonics. So ∫_{C_u}∂_up_j ∂_up_k = Σ_{a,b} u_au_b R(D_ap_j D_bp_k), ∫_{C_u}∂_up_k = Σ_a u_a R(D_ap_k); all degrees j+k−2, k−1 are even. The contribution of the pair (p_j,p_k) to V_p has degree ≤ j+k, so only (p_L,p_L) contributes to degree 2L. By (N1), (N2) and Euler's relation Σ z_aD_ap_L(z) = L p_L(z), the component is on 𝒩

r_{2L−2} (L p_L)² − |C|^{−1}(r_{L−1} L p_L)² = L²|C| [E t^{2L−2} − (E t^{L−1})²] p_L(z)²,

because (−1)^{L−1} = 1. ∎

**Lemma 2.2.** Var(t^{L−1}) ≥ c_d L^{−(d−2)/2} for all odd L ≥ 3, c_d > 0.

*Proof.* Let t' be an independent copy. Var = ½E(t^{L−1} − t'^{L−1})² ≥ P(|t| ≥ 1−1/L) P(|t| ≤ ½) [(1−1/L)^{L−1} − 2^{−(L−1)}]². The bracket is ≥ e^{−1} − ¼ > 0. The density of t is const·(1−t²)^{(d−4)/2}, so the first probability is ≥ c L^{−(d−2)/2}. ∎

**Lemma 2.3.** For h ∈ H_k: ∫_𝒩|h|² = c_k‖h‖₂², and c_L²/c_{2L} ≥ c_d L^{−(2d−3)}, c_d > 0.

*Proof.* Both sides are O(d)-invariant Hermitian forms on the irreducible space H_k; Schur's lemma gives c_k. With h = (θ·ζ₀)^k: c_k = A_k/B_k, A_k = ∫_𝒩|z·ζ₀|^{2k}, B_k = ∫_S|θ·ζ₀|^{2k} (normalized). Since |z·ζ₀| ≤ |z||ζ₀| = 2, A_{2L} ≤ 4^L A_L; by Cauchy–Schwarz B_{2L} ≥ B_L². So c_L²/c_{2L} ≥ 4^{−L}A_L. If |z − ζ̄₀| ≤ 1/L, then |z·ζ₀| ≥ 2 − √2/L; the set of these z has measure ≥ cL^{−(2d−3)}. Hence A_L ≥ 4^L(1 − 1/(√2L))^{2L} c L^{−(2d−3)} ≥ c' 4^L L^{−(2d−3)}. ∎

### 2.2 Part (a)

p_L is real, but on 𝒩 it is complex. By Lemma 2.1 and Cauchy–Schwarz ∫_𝒩|(V_p)_{2L}|² = β_L²∫_𝒩|p_L|⁴ ≥ β_L²(∫_𝒩|p_L|²)² = β_L² c_L²‖p_L‖₂⁴. So by Lemma 2.3 and 2.2

‖(V_p)_{2L}‖₂ ≥ β_L (c_L²/c_{2L})^{1/2}‖p_L‖₂² ≥ c_d L^{2−(d−2)/2−(2d−3)/2}‖p_L‖₂².

Let v be the mean of max V_p and min V_p. A constant has no component in H_{2L}, so ½osc V_p = sup|V_p − v| ≥ ‖V_p − v‖₂ ≥ ‖(V_p)_{2L}‖₂. Finally sup|p_L|² ≤ dim H_L ‖p_L‖₂² ≤ C_dL^{d−2}‖p_L‖₂². This proves (a). ∎

### 2.3 Part (b)

V_φ(u) = ∫_{C_u}(∂_uφ − μ_φ(u))² is a non-negative quadratic form in φ and V_φ(u) ≤ |C|‖φ‖²_{C¹}. By polarization and Cauchy–Schwarz, for real φ, p ∈ C¹,

sup|V_φ − V_p| ≤ sup (V_{φ−p}V_{φ+p})^{1/2} ≤ |C| ‖φ−p‖_{C¹}‖φ+p‖_{C¹}. (2.1)

Let φ be as in (b), B = ‖φ‖_{C¹}, and let p ∈ 𝒪_L be a minimizer of ‖φ−p‖_{C¹} (dim 𝒪_L < ∞), δ = ‖φ−p‖_{C¹}. Taking p = 0 we see δ ≤ B, so ‖φ+p‖_{C¹} ≤ 2B+δ ≤ 3B. Since V_φ is constant, osc V_p ≤ 2 sup|V_φ−V_p| ≤ 6|C|Bδ, and (a) gives (sup|p_L|)² ≤ C_dL^{C_d}·6|C|Bδ. The projection to H_L satisfies sup|g_L| ≤ (dim H_L)^{1/2}‖g‖₂ ≤ C_dL^{(d−2)/2}sup|g|, so sup|φ_L − p_L| ≤ C_dL^{(d−2)/2}δ and its square is ≤ C_d²L^{d−2}Bδ. Together (sup|φ_L|)² ≤ 2(sup|p_L|)² + 2(sup|φ_L−p_L|)² ≤ C'_dL^{C'_d}Bδ. ∎

(The orthogonality to linear functions is not used.)

### 2.4 Part (c)

Constants C depend on A and d only; the exponent of L comes from (a) and does not depend on A. Let s₀ ≤ 1 be so small that ‖f‖_{C^{12}} ≤ As₀ ≤ 1 is in the range of the quoted expansion and ∇²h_K + h_K g > 0 (g the metric of S). Let f_e, f_o be the even and the odd part of f.

*Step 1: osc V_f ≤ Cs³.* P_K − M_K is constant, and sup|P_K − M_K − ½V_f| ≤ C(As)³.

*Step 2: ‖f_e‖_{C¹} ≤ Cs².* By Cauchy's formula P_K(u) = ½∫_S|⟨u,ν⟩|F(ν)dν, F = det(∇²h_K + h_K g) = det(Id + 𝒜), 𝒜 = ∇²f + fg. As P_K ≡ κ_{d−1} is the function of the unit ball (F = 1), the injectivity of the cosine transform on even functions gives that the even part of F − 1 is 0. F − 1 = tr 𝒜 + q₁, tr 𝒜 = Δf + nf, |q₁| ≤ C‖f‖²_{C²} ≤ C(As)². So (Δ+n)f_e = −q, q the even part of q₁. The eigenvalues of Δ+n on even functions are n − k(k+n−1) ≠ 0, k = 0,2,4,…, so Δ+n : W^{2,d}_{even}(S) → L^d_{even}(S) is an isomorphism, and W^{2,d} ⊂ C¹ because d > n. Hence ‖f_e‖_{C¹} ≤ C sup|q| ≤ Cs².

*Step 3: osc V_{f_o} ≤ Cs³.* On C_u the function ∂_uf_e is odd and ∂_uf_o is even, so ∫_{C_u}∂_uf_e = 0 = ∫_{C_u}∂_uf_e∂_uf_o and V_f = V_{f_o} + ∫_{C_u}(∂_uf_e)². The last term is ≤ C s⁴ ≤ C s³.

*Step 4.* Let p ∈ 𝒪_L be a minimizer of ‖f_o−p‖_{C¹}, δ the minimum. δ ≤ ‖f_o‖_{C¹} ≤ ‖f‖_{C¹} ≤ As. By (2.1) and Step 3, osc V_p ≤ osc V_{f_o} + 2|C|δ·3As ≤ C(s³ + δs). By (a), (sup|p_L|)² ≤ C L^{C_d}(s³+δs). As in (b), (sup|f_{o,L}−p_L|)² ≤ C_dL^{d−2}δ² ≤ C L^{d−2}δs. Adding, (sup|f_{o,L}|)² ≤ C L^{C_d}(sδ + s³). ∎

*Remark.* From the permitted list only the expansion of P_K − M_K was used, nothing from `constructor_A2.md`. No extra hypothesis was needed.

## 3. Theorem 33: PROVED

d ≥ 3, n = d−1 ≥ 2, m = d−2 ≥ 1, κ = c/|C|, and ε > 0 is given. I(φ) = ∫_S|∇φ|².

### 3.1 The frame

For θ ∈ S, θ_d ≠ 1, let x_i = θ_i/(1−θ_d) (i = 1,…,n; stereographic coordinates, X = (x_1,…,x_n)) and

ξ_i(θ) = e_i + x_i(e_d − θ).

(F1) ξ_1,…,ξ_n is an orthonormal basis of θ^⊥, ⟨ξ_i,e_d⟩ = θ_i and ∇x_i = ξ_i/(1−θ_d).
Proof: θ_i = x_i(1−θ_d) and |e_d−θ|² = 2(1−θ_d) give ⟨ξ_i,θ⟩ = θ_i − x_i(1−θ_d) = 0 and ⟨ξ_i,ξ_k⟩ = δ_{ik} − x_kθ_i − x_iθ_k + 2x_ix_k(1−θ_d) = δ_{ik}. The Euclidean gradient of θ_i/(1−θ_d) is (e_i + x_ie_d)/(1−θ_d); its projection to θ^⊥ is ξ_i/(1−θ_d).

(F2) If θ ∈ C_u, then ⟨ξ_i(θ),u⟩ = u_i + x_iu_d.

Let 𝒮 = {θ ∈ S : θ_1θ_2⋯θ_d = 0} (closed, measure 0, −𝒮 = 𝒮) and let 𝒪_1,…,𝒪_{2^n} be the open orthants of S with θ_d < 0. S∖𝒮 is the union of the ±𝒪_l. On 𝒪_l we use the ξ_i above, on −𝒪_l we put ξ_i(−θ) := ξ_i(θ), θ ∈ 𝒪_l. So on S∖𝒮 there is a smooth, even orthonormal frame, and Σ_i⟨ξ_i(θ),u⟩² = 1 for θ ∈ C_u∖𝒮.

### 3.2 The class X₀

X₀ is the set of the odd φ ∈ C^∞(S) with φ = 0 in a neighbourhood of 𝒮, sup|φ| < ε, sup|μ_φ| < √κ, for which there are even functions D_1,…,D_n ∈ C(S), equal to each other in a neighbourhood of 𝒮, such that with v_i = ⟨∇φ,ξ_i⟩

(3.1) D_i > 0 on S,
(3.2) G_i := D_i + v_i² − 2μ_φ(ξ_i)v_i < 2κ on S (near 𝒮: v_i = 0, G_i := D_i),
(3.3) V_φ(u) + ∫_{C_u} Σ_i D_i⟨ξ_i,u⟩² = c for all u ∈ S (near 𝒮 the integrand is the continuous function D_1).

By compactness min D_i > 0 and max G_i < 2κ. We have 0 ∈ X₀ with D_i = κ, since ∫_{C_u}κ = c.

**Bounds.** For φ ∈ X₀, (3.1) and (3.2) give (v_i − μ_φ(ξ_i))² < 2κ + μ_φ(ξ_i)² < 3κ, so

(3.4) |v_i − μ_φ(ξ_i)| < √(3κ), |v_i| < 3√κ, D_i < 3κ, |∇φ| ≤ Λ := 3√(nκ).

Λ depends only on c and d.

*Meaning.* D_i is the part of (∂_{ξ_i}φ)² that is still missing. If D = 0, then V_φ = c. The functions D_i will be used up by waves in the directions ξ_i.

### 3.3 Oscillatory integrals I: division and integration by parts

Fix j ∈ {1,…,n} and one orthant 𝒪 = 𝒪_l; write x = x_j, ξ = ξ_j. Let ℐ = {(u,θ) ∈ S×S : ⟨u,θ⟩ = 0}. An *amplitude* is a complex A ∈ C^∞(ℐ) that vanishes unless θ ∈ K, for some compact K ⊂ 𝒪. For λ ≥ 1 put

𝒯_λA(u) = ∫_{C_u} A(u,θ) e^{iλx(θ)} dθ.

Locally C_u = ρ_u(C_{u₀}) with rotations ρ_u that depend smoothly on u, so 𝒯_λA ∈ C^∞(S) and

(3.5) ‖𝒯_λA‖_{C^k(S)} ≤ C(A,k)λ^k.

For (u,θ) ∈ ℐ, θ ∈ 𝒪, let c_i = ⟨ξ_i(θ),u⟩ and c = (c_1,…,c_n) ∈ S^{n−1}. For fixed θ the map u ↦ c is an isometry of S∩θ^⊥ onto S^{n−1}; u = ±ξ(θ) corresponds to c = ±ε_j, ε_j the j-th unit vector of R^n.

**Lemma 3.1.** (a) Let A be an amplitude with A(−u,θ) = A(u,θ). For every N there are σ_0,…,σ_{N−1} ∈ C_c^∞(𝒪) and an amplitude A_N, all independent of λ, with σ_0(θ) = A(ξ(θ),θ) and

𝒯_λA(u) = ∫_{C_u} Σ_{l<N} λ^{−l}σ_l(θ) ⟨ξ(θ),u⟩² e^{iλx(θ)} dθ + λ^{−N}𝒯_λA_N(u), u ∈ S.

(b) If A vanishes in a neighbourhood of {u = ±ξ(θ)}, then ‖𝒯_λA‖_{C^k(S)} ≤ C(A,k,N)λ^{−N} for all k, N.

*Proof.* Let Z be an amplitude with Z = 0 at u = ±ξ(θ), that is at c = ±ε_j. There are amplitudes z_i (i ≠ j) with Z = Σ_{i≠j} c_iz_i: near c = ±ε_j the c_i (i ≠ j) are coordinates on S^{n−1} and Hadamard's lemma applies; elsewhere take z_i = c_iZ/Σ_{i≠j}c_i²; glue with a partition of unity in c. If Z is even in u, replace z_i by its odd part in u. The vector field

W = (1−θ_d) Σ_{i≠j} z_i (c_iξ_j − c_jξ_i)

satisfies ⟨W,θ⟩ = 0 and ⟨W,u⟩ = (1−θ_d)Σ z_i(c_ic_j − c_jc_i) = 0, so it is tangent to C_u, and by (F1) the derivative of x along W is ⟨∇x,W⟩ = Σ_{i≠j}z_ic_i = Z. The divergence theorem on the closed manifold C_u gives

(3.6) 𝒯_λZ = (1/iλ)∫_{C_u} W(e^{iλx}) = λ^{−1}𝒯_λZ', Z' := i div_{C_u}W.

Z' is an amplitude; if Z is even in u, then so are W and Z' (C_{−u} = C_u).

(a) A_0 := A, σ_l(θ) := A_l(ξ(θ),θ), Z_l := A_l − σ_l(θ)⟨ξ(θ),u⟩², A_{l+1} := Z_l'. Since A_l is even in u, Z_l vanishes at u = ±ξ(θ), and (3.6) gives 𝒯_λA_l = 𝒯_λ[σ_l⟨ξ,u⟩²] + λ^{−1}𝒯_λA_{l+1}.

(b) Take z_i = c_iZ/Σ_{i≠j}c_i²; then W and Z' vanish near c = ±ε_j too. Use (3.6) N+k times and (3.5). ∎

*Note.* No second derivative of x enters: it is important that u is a variable too. Part (a) says that a u-dependent amplitude may be replaced by its value at u = ξ(θ), without loss of derivatives.

### 3.4 Oscillatory integrals II: stationary phase

Let s ∈ {1,−1} be the sign of θ_j on 𝒪 and 𝒰 = {u ∈ S : su_d > 0}. For u_d ≠ 0 the map θ ↦ c = u' + u_dX(θ) (see (F2)) is a diffeomorphism of C_u onto S^{n−1}: |u' + u_dX|² = 1 is equivalent to 2⟨u',X⟩ + u_d(|X|²−1) = 0, which is ⟨u,θ⟩ = 0. Consequences:

(F3) For u ∈ 𝒰 there is exactly one θ =: θ(u) with ξ(θ) = u, namely c = ε_j, X = (ε_j−u')/u_d; and θ(u)_j = ⟨ξ,e_d⟩ = u_d. So ξ is a diffeomorphism of {sθ_j > 0} onto 𝒰, with the inverse θ(·).

(F4) On C_u, u ∈ 𝒰: x = Ψ(u) − (1−c_j)/u_d, Ψ(u) := (1−u_j)/u_d = x(θ(u)), and dθ = ((1−θ_d)/|u_d|)^m dc (the metric of S is (1−θ_d)²|dX|²).

For compact K ⊂ 𝒪 let 𝒰_α(K) be the set of the u ∈ S whose angle to the compact set ξ(K) ⊂ ξ(𝒪) ⊂ 𝒰 is ≤ α. For small α it is a compact subset of the open set ξ(𝒪).

**Lemma 3.2.** Let 𝒰_α(K) ⊂ ξ(𝒪), α < π/2. For λ ≥ 1 there is a linear map 𝒥_λ from the amplitudes supported in θ ∈ K to C^∞(𝒰) such that, with constants that depend on A only through finitely many norms ‖A‖_{C^{k'}}:
(i) supp 𝒥_λA ⊂ 𝒰_α(K); 𝒯_λA = λ^{−m/2}e^{iλΨ}𝒥_λA + O(λ^{−N}) in C^k(𝒰), for all k, N; and 𝒯_λA = O(λ^{−N}) in C^k outside 𝒰_α(K) ∪ −𝒰_α(K);
(ii) ‖𝒥_λA‖_{C^k} ≤ C_k‖A‖_{C^{k'}};
(iii) 𝒥_λA(u) = g(u)A(u,θ(u)) + λ^{−1}𝒥'_λA(u), g ∈ C^∞(𝒰) without zeros and independent of λ, A; 𝒥'_λ satisfies (ii) and has support in 𝒰_α(K).

*Proof.* Let χ ∈ C^∞(R), χ = 0 on (−∞, cos α], χ = 1 near [1,∞). Then A = Aχ(c_j) + Aχ(−c_j) + A''. A'' vanishes near c = ±ε_j; Lemma 3.1(b) applies to it. (All constructions in the proof of Lemma 3.1 are linear in A, so for fixed K and χ the constants there depend on A only through finitely many norms.) 𝒯_λ[Aχ(±c_j)](u) ≠ 0 implies ±⟨ξ(θ),u⟩ ≥ cos α for some θ ∈ K, so ±u ∈ 𝒰_α(K). It remains to compute 𝒯_λ[Aχ(c_j)] on 𝒰. The map y ↦ c = (1−½|y|²)ε_j + (1−¼|y|²)^{1/2}y, y ∈ ε_j^⊥ ≅ R^m, |y| < √2, is a diffeomorphism onto {c_j > 0}, dc = J(y)dy, J(0) = 1. By (F4)

𝒯_λ[Aχ(c_j)](u) = e^{iλΨ(u)}∫_{R^m} B(u,y)e^{−iλ|y|²/(2u_d)}dy, B = Aχ(c_j)((1−θ_d)/|u_d|)^m J,

B is smooth, supported in u ∈ 𝒰_α(K), |y|² ≤ 2(1−cos α). By the Fourier transform of Gaussians the integral is λ^{−m/2}𝒥_λA(u) with

𝒥_λA(u) = (2π|u_d|)^{m/2}e^{−iπms/4}(2π)^{−m}∫ B̂(u,η)e^{iu_d|η|²/(2λ)}dη, B̂(u,η) = ∫B(u,y)e^{−i⟨y,η⟩}dy.

(ii) is clear, since B̂ and its u-derivatives decay rapidly in η. (iii) follows from (2π)^{−m}∫B̂(u,η)dη = B(u,0) = A(u,θ(u))((1−θ_d(u))/|u_d|)^m and e^{it}−1 = it∫_0^1e^{irt}dr. ∎

### 3.5 One wave and the square of its mean

Let a ∈ C_c^∞(𝒪) be real, K = supp a, ã = (1−θ_d)a. For λ ≥ 1 let ψ_λ be the odd function

ψ_λ = λ^{−1}ã cos(λx) on 𝒪, ψ_λ(−θ) = −ψ_λ(θ), ψ_λ = 0 outside 𝒪 ∪ −𝒪.

By (F1), ã∇x = aξ, so on 𝒪

(3.7) ∇ψ_λ = h_λξ + λ^{−1}cos(λx)∇ã = Re[(iaξ + λ^{−1}∇ã)e^{iλx}], h_λ := −a sin(λx).

∂_uψ_λ is even on C_u, so M_{ψ_λ}(u) = 2∫_{C_u∩𝒪}∂_uψ_λ = 2Re 𝒯_λA, A = ia⟨ξ,u⟩ + λ^{−1}⟨∇ã,u⟩.

**Lemma 3.3.** sup|M_{ψ_λ}| = O(λ^{−m/2}). For every k there are real σ*_λ ∈ C_c^∞(𝒪), supported in a compact set independent of λ, and even ρ_λ ∈ C^∞(S) with

M_{ψ_λ}(u)² = 2∫_{C_u∩𝒪} σ*_λ⟨ξ,u⟩² + ρ_λ(u), sup|σ*_λ| = O(λ^{−m/2}), ‖ρ_λ‖_{C^k(S)} = O(λ^{−m}).

*Proof.* Fix N = k and α > 0 with 𝒰_{(N+2)α}(K) ⊂ ξ(𝒪). By Lemma 3.2, with b_λ := 2𝒥_λA (bounded in every C^{k'} uniformly in λ, support in 𝒰_α(K)),

M_{ψ_λ} = m_λ + O(λ^{−N'}) in C^{k'}(S) for all k', N', m_λ := λ^{−m/2}Re[b_λe^{iλΨ}] on 𝒰, m_λ(−u) = −m_λ(u), m_λ = 0 for u_d = 0

(M_{ψ_λ} is odd). This gives the first claim, and M²_{ψ_λ} = m_λ² + O(λ^{−N'}) in C^k, because ‖m_λ‖_{C^k} = O(λ^k). On 𝒰

m_λ² = ½λ^{−m}|b_λ|² + Re[½λ^{−m}b_λ²e^{2iλΨ}].

The first term is O(λ^{−m}) in C^k; its even extension goes into ρ_λ. For the second term let σ ∈ C_c^∞(𝒪) have support in a compact K' with 𝒰_α(K') ⊂ ξ(𝒪). Lemma 3.2 with 2λ and the amplitude σ⟨ξ,u⟩² gives on 𝒰

(3.8) 2𝒯_{2λ}[σ⟨ξ,u⟩²] = λ^{−m/2}e^{2iλΨ}(q·σ(θ(u)) + λ^{−1}ℛ_λσ) + O(λ^{−N'}), q := 2^{1−m/2}g ≠ 0,

with ‖ℛ_λσ‖_{C^{k'}} ≤ C‖σ‖_{C^{k''}} and supp ℛ_λσ ⊂ 𝒰_α(K'). Put β_0 = ½b_λ², σ_l = (β_l/q)∘ξ, β_{l+1} = −ℛ_λσ_l (0 ≤ l < N). By induction β_l is supported in 𝒰_{(l+1)α}(K), and all β_l, σ_l are bounded in every C^{k'} uniformly in λ. For σ := Σ_{l<N}λ^{−l}σ_l the sum in (3.8) telescopes: q·σ(θ(u)) + λ^{−1}ℛ_λσ = β_0 − λ^{−N}β_N. Hence on 𝒰

2𝒯_{2λ}[λ^{−m/2}σ⟨ξ,u⟩²] = ½λ^{−m}b_λ²e^{2iλΨ} + O(λ^{k−N−m}) in C^k.

Let σ*_λ := λ^{−m/2}Re[σe^{2iλx}]. Then 2∫_{C_u∩𝒪}σ*_λ⟨ξ,u⟩² is the real part of the left side; it is even in u, like m_λ², and O(λ^{−N'}) in C^k near {u_d = 0}. With N = k the lemma follows. ∎

### 3.6 Adding one wave inside X₀

(R) There are k_0 = k_0(d) and C_d such that every even ρ ∈ C^∞(S) has the form ρ(u) = ∫_{C_u}τ with an even τ ∈ C^∞(S), sup|τ| ≤ C_d‖ρ‖_{C^{k_0}}. (By (N2), τ = Σ_{k even} r_k^{−1}ρ_k; |r_k| = |C|E t^k ≥ c(1+k)^{−(d−2)/2} as in Lemma 2.2, and sup|ρ_k| ≤ C(1+k)^{(d−2)/2−2q}‖(1−Δ)^qρ‖₂; take 2q ≥ d.)

**Lemma 3.4.** Let φ ∈ X₀ with the functions D_i, let j, 𝒪, a, ψ_λ be as in 3.5, a ≥ 0, and suppose that

(3.9) a(2|μ_φ(ξ_j) − v_j| + a) < D_j on 𝒪.

Then for all sufficiently large λ, φ + ψ_λ ∈ X₀ with functions D_i^λ, and as λ → ∞: sup|ψ_λ| → 0; sup|μ_{ψ_λ}| → 0; D_i^λ → D_i uniformly on S for i ≠ j; D_j^λ → D_j uniformly on S∖(𝒪 ∪ −𝒪); I(φ+ψ_λ) → I(φ) + ∫_𝒪a².

*Proof. Step 1 (the equation).* Let E_λ := V_φ − V_{φ+ψ_λ}. Then

E_λ(u) = 2μ_φ(u)M_{ψ_λ}(u) + |C|^{−1}M_{ψ_λ}(u)² − 2∫_{C_u}∂_uφ ∂_uψ_λ − ∫_{C_u}(∂_uψ_λ)².

*Claim:* there are real σ_λ ∈ C_c^∞(𝒪), supported in a fixed compact set, and even ρ_λ ∈ C^∞(S) with E_λ(u) = 2∫_{C_u∩𝒪}σ_λ⟨ξ_j,u⟩² + ρ_λ(u), ‖ρ_λ‖_{C^{k_0}} → 0, and

(3.10) σ_λ = 2(μ_φ(ξ_j) − v_j)h_λ − h_λ² + o(1) uniformly on 𝒪.

All integrands are even on C_u, so ∫_{C_u} = 2∫_{C_u∩𝒪}. *First and third term:* they are 2Re 𝒯_λA with A = 2(μ_φ(u) − ⟨∇φ(θ),u⟩)(ia⟨ξ_j,u⟩ + λ^{−1}⟨∇ã,u⟩), which is even in u because μ_φ is odd, and A = 2(μ_φ(ξ_j) − v_j)ia + O(λ^{−1}) at u = ξ_j(θ). Lemma 3.1(a) with N = k_0+1 and (3.5) give the contribution Re[2(μ_φ(ξ_j)−v_j)ia e^{iλx}] + O(λ^{−1}) = 2(μ_φ(ξ_j)−v_j)h_λ + O(λ^{−1}) to σ_λ and O(λ^{−1}) in C^{k_0} to ρ_λ. *Second term:* Lemma 3.3 with k = k_0. *Fourth term:* by (3.7)

(∂_uψ_λ)² = h_λ²⟨ξ_j,u⟩² − λ^{−1}a sin(2λx)⟨ξ_j,u⟩⟨∇ã,u⟩ + ½λ^{−2}(1+cos 2λx)⟨∇ã,u⟩².

The first summand contributes −h_λ² to σ_λ. The non-oscillating part ½λ^{−2}⟨∇ã,u⟩² gives a function of u that is O(λ^{−2}) in C^{k_0}. The terms with sin 2λx and cos 2λx are treated by Lemma 3.1(a) with 2λ in place of λ; they contribute O(λ^{−1}). This proves the claim.

Let τ_λ be the function of (R) for ρ_λ, let σ_λ be extended to −𝒪 as an even function and by 0 to the rest of S, and put D_i^λ := D_i + δ_{ij}σ_λ + τ_λ. Since Σ_i⟨ξ_i,u⟩² = 1 on C_u, ∫_{C_u}Σ_i(D_i^λ − D_i)⟨ξ_i,u⟩² = E_λ(u): so (3.3) holds for φ+ψ_λ and D_i^λ.

*Step 2 (membership in X₀).* The D_i^λ are even and continuous, and near 𝒮 they are equal to each other; ψ_λ = 0 near 𝒮. By (3.7), sup|ψ_λ| = O(λ^{−1}); by Lemma 3.3, sup|μ_{ψ_λ}| = O(λ^{−1/2}). So the strict inequalities sup|φ| < ε and sup|μ_φ| < √κ (the suprema are attained) are preserved for large λ. By (3.7) v_i becomes v_i^λ = v_i + δ_{ij}h_λ + O(λ^{−1}).

(3.1): D_i^λ = D_i + o(1) for i ≠ j. For i = j, |h_λ| ≤ a and (3.10) give D_j^λ ≥ D_j − a(2|μ_φ(ξ_j)−v_j| + a) − o(1) on 𝒪, and the continuous function D_j − a(…) has a positive minimum on S by (3.9).

(3.2): For i ≠ j, G_i changes by o(1). For i = j, by (3.10),

G_j^λ = D_j + 2(μ_φ(ξ_j)−v_j)h_λ − h_λ² + (v_j+h_λ)² − 2μ_φ(ξ_j)(v_j+h_λ) + o(1) = D_j + v_j² − 2μ_φ(ξ_j)v_j + o(1) = G_j + o(1).

So max G_i^λ < 2κ for large λ.

*Step 3 (energy).* I(φ+ψ_λ) − I(φ) = −2∫_Sψ_λΔφ + ∫_S|∇ψ_λ|² = O(λ^{−1}) + 2∫_𝒪a² sin²(λx) → ∫_𝒪a², by the Riemann–Lebesgue lemma (x = x_j is a coordinate on 𝒪). ∎

*Why the constraint (3.2) has this form.* The exact cancellation in G_j is the reason for the uniform Lipschitz bound: a wave moves the pair (v_j, D_j + v_j²) along a line of slope 2μ_φ(ξ_j), and G_j is constant on such lines. Because the frame is orthonormal, waves in the direction ξ_j do not change the other v_i.

### 3.7 The gain

**Lemma 3.5.** Let β = 1/(800nκ). For every φ ∈ X₀ with functions D_i and every η > 0 there is φ̃ ∈ X₀ with sup|φ̃−φ| < η and I(φ̃) ≥ I(φ) + β Σ_i∫_SD_i².

*Proof.* Choose j with the largest ∫_SD_j², and put b = D_j/(10√κ), a positive continuous function. By (3.4), b(2|μ_φ(ξ_j)−v_j| + b) ≤ D_j(2√3 + 0.3)/10 < 0.4D_j. For every l ≤ 2^n choose a_l ∈ C_c^∞(𝒪_l), 0 ≤ a_l ≤ b, ∫_{𝒪_l}a_l² ≥ ½∫_{𝒪_l}b². These functions are now fixed. Apply Lemma 3.4 successively for l = 1,…,2^n, with this j, a = a_l, and frequencies λ^{(1)}, λ^{(2)},…; λ^{(l)} is chosen after the function φ^{(l−1)} of the previous step is known. On 𝒪_l the earlier steps have not changed v_j, and by Lemma 3.4 they have changed μ and D_j there as little as we like. For the data of φ itself the left side of (3.9) with a = a_l is < 0.4D_j, and min D_j > 0; so (3.9) also holds for the data of φ^{(l−1)}, if λ^{(1)},…,λ^{(l−1)} were large enough. The changes of sup-norm are as small as we like, and the total change of I is as close as we like to Σ_l∫a_l² ≥ ½∫_{θ_d<0}b² = ¼∫_Sb² = (400κ)^{−1}∫_SD_j² > 0. So we can reach I(φ̃) − I(φ) ≥ (800κ)^{−1}∫_SD_j² ≥ βΣ_i∫_SD_i². ∎

### 3.8 End of the proof

Let X be the closure of X₀ in C(S) with the sup-norm: a non-empty complete metric space. By (3.4) all φ ∈ X are odd, Λ-Lipschitz and satisfy |φ| ≤ ε.

*X has no isolated points:* if φ ∈ X and η > 0, take φ_0 ∈ X₀ with sup|φ−φ_0| < η/2 and φ̃_0 from Lemma 3.5 with sup|φ̃_0−φ_0| < η/2; since I(φ̃_0) > I(φ_0), they are different, so one of them is different from φ.

*Continuity points of I.* I is lower semicontinuous on X (if φ_k → φ uniformly in X, then ∇φ_k → ∇φ weakly in L²). For a lower semicontinuous function the discontinuity points lie in the union over rational q of the boundaries of the closed sets {I ≤ q}, a set of first category. So the set 𝒢 of the continuity points of I : X → R contains a dense G_δ. As X is complete without isolated points, 𝒢 is uncountable.

*Every φ ∈ 𝒢 is a solution.* Choose φ_k ∈ X₀, φ_k → φ uniformly, with functions D_i^{(k)}, and φ̃_k ∈ X₀ from Lemma 3.5 with η = 1/k. Then φ̃_k → φ too, so I(φ_k) → I(φ), I(φ̃_k) → I(φ), and Σ_i∫_S(D_i^{(k)})² ≤ β^{−1}(I(φ̃_k) − I(φ_k)) → 0. Weak convergence and convergence of the norms give ∇φ_k → ∇φ in L²(S). For measurable F ≥ 0, ∫_S∫_{C_u}F(θ)dθdu = |C|∫_SF. So after passing to a subsequence, for almost every u

∫_{C_u}|∇φ_k − ∇φ|² → 0 and ∫_{C_u}Σ_iD_i^{(k)} → 0.

For these u, V_{φ_k}(u) → V_φ(u), and by (3.3) 0 ≤ c − V_{φ_k}(u) = ∫_{C_u}Σ_iD_i^{(k)}⟨ξ_i,u⟩² ≤ ∫_{C_u}Σ_iD_i^{(k)} → 0. Hence V_φ(u) = c for almost every u.

So every φ in the uncountable set 𝒢 is odd, |φ| ≤ ε, Lipschitz with the constant Λ = 3((d−1)c/|C|)^{1/2}, and V_φ = c almost everywhere. ∎

*Remark 1.* The same proof with D_i = f at the start gives: if f ∈ C(S) is even and positive and F(u) = ∫_{C_u}f, then for every ε > 0 there are uncountably many odd Lipschitz φ with |φ| ≤ ε and V_φ = F almost everywhere, with the Lipschitz constant 3((d−1)max f)^{1/2} (take κ = max f).

*Remark 2.* Λ does not depend on ε. No extra hypothesis was needed. The proof gives a residual subset of X, but no C¹ solution: the passage D^{(k)} → 0 is only in L²(S), not uniform.

## 4. Numerical checks (they are not part of the proofs)

Code: `n110_A7_blind_code/` (wave.cpp, run.py, small.py).

1. *Lemma 3.4, d = 3.* φ = 0.35 Re(θ·z)³ + 0.12 Re(θ·w)⁵ with null vectors z, w, j = 1, a smooth bump of height 0.5 in one orthant. The function E_λ(u) − 2∫_{C_u∩𝒪}σ⟨ξ_1,u⟩² with the leading term σ = 2(μ_φ(ξ_1) − v_1)h_λ − h_λ² was computed on a grid of u, and the inverse Radon transform τ was applied. The lemma says sup|τ| → 0. Control: the same without the term μ_φ.

| λ | 20 | 40 | 80 | 160 | 320 |
|---|---|---|---|---|---|
| sup abs τ | 0.206 | 0.133 | 0.079 | 0.042 | 0.022 |
| control without μ_φ | 0.339 | 0.394 | 0.463 | 0.466 | 0.463 |

2. *β_L for d = 4, L = 3:* β_3 = 16π/5; the coefficient of cos 6t of V_p for p = Re(θ·ζ₀)³ agrees with ½β_3r⁶ to 10 digits (r = 1, 0.8, 0.5).

3. *Formula (1.1)* for the cubic polynomial φ = θ_1²θ_3 + 0.7θ_1θ_2² − 0.3θ_2θ_3² at three directions u ⟂ e: agreement to 10 digits.

## 5. End

Last re-reading finished 2026-12-30 02:19 PST; started 2026-12-30 01:41 PST. No step is open. This report is closed.
