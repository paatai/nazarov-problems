Curated by Paata Ivanisvili

# Blind reconstruction A (N115, level 1): perimeters of central sections do not determine an origin-symmetric convex body

Input: `blind_statements_A.md` (md5 d7943205ea673e9b089f6fed209634d1) and the rules only. No other file of the folder, none of the forbidden folders, papers and sheets, no git history. Work of 22 December 2026, task received 04:41 PT.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (a): K₂ = UK₁ ≠ K₁, U a rotation, same perimeters | **VALID**, complete proof (Sections 1–7) |
| Theorem 1 (b): K₁ a body of revolution, K₂ not, same perimeters | **VALID**, complete proof (Sections 1–7) |
| uncountably many pairs | **VALID** |

No correction of the statements. Level 1, no hints.

**Route.** The derivative of the perimeter map P at a body L is the weighted Radon transform f ↦ ∫_{L∩u^⊥}κρf dφ, κ = curvature of the section.
1. In the right spaces there is no loss of derivatives: P: H^k → H^{k+1/2} is analytic, and its derivative is Fredholm of index 0 (integration by parts along the circles). Solutions of P(ρ) = P(ρ₀) with smooth ρ₀ are smooth.
2. If L is a body of revolution, the derivative splits into angular modes n. A sign ("parity") p_n = −1 of a mode n ≥ 4 along a path L_t of bodies of revolution gives, by Brouwer's degree, solutions of P(ρ_t+w) = P(ρ_t) with w ≠ 0 small and not axisymmetric. This is (b), with K₁ = L_t; and (a) follows by rotating K₂.
3. The path: for a long ellipsoid of revolution E (semi-axes 1, 1, √(1+N²)) and L_t = E with a perturbation of relative size tN^{−2} in a fixed zone near the equator, the parity of the mode n = 4 is −1. In mode 4 the equation is of Volterra type in the latitude, with exactly 2 null solutions starting at the equator. By a symmetry of the linearized operator at E the regularity at the poles becomes a 2×2 matrix 𝒲(t) of integrals of null solutions. As N → ∞ the equation near the equator becomes that of a cylinder, and N^{10}det 𝒲(t) → c·t with c ≠ 0.

## 1. Function spaces; no loss of derivatives

I = {(x,u) ∈ S²×S² : x ⊥ u}. For a function c on I, even in x and in u, put R_cf(u) = ∫_{S²∩u^⊥}c(x,u)f(x)dφ(x); R := R₁. H^s = Sobolev space of even functions on S². On H^s, R is an isomorphism H^s → H^{s+1/2} (multiplier 2πP_l(0), l even, |P_l(0)| ≍ l^{−1/2}). X₁, X₂, X₃ are the infinitesimal rotations acting on x and u simultaneously, T = ∂_φ is the derivative along the circle at fixed u. T commutes with the X_i and ∫Tc dφ = 0.

**Lemma 1.** *There is K ∈ ℕ such that ‖R_cf‖_{H^{σ+1/2}} ≤ C_σ‖c‖_{C^{K+σ}}‖f‖_{H^σ} for all integers σ ≥ 0.*
*Proof.* σ = 0: extend c to S²×S² with control of the C^K norm and expand in spherical harmonics in u: c = Σc_{lj}(x)Y_{lj}(u), ‖c_{lj}‖_∞ ≤ C(1+l)^{−K+1}‖c‖_{C^K}. Then R_cf = ΣY_{lj}R(c_{lj}f), and multiplication by Y_{lj} in H^{1/2} costs a fixed power of l. σ ≥ 1: X_iR_cf = R_{X_ic}f+R_cX_if. ∎

For ρ > 0 let P(ρ)(u) = ∫_{u^⊥}(ρ²+(Tρ)²)^{1/2}dφ. This is per(K∩u^⊥) if ρ is the radial function of K.

**Lemma 2.** *For every integer k ≥ k₀ := 2K+8, P is real-analytic from {ρ ∈ H^k : ρ > 0} to H^{k+1/2}, and DP(ρ) = R_{w_ρ}, w_ρ = ρ(ρ²+2(Tρ)²−ρT²ρ)(ρ²+(Tρ)²)^{−3/2} = κρ, κ the curvature of the section.*
*Proof.* Put G(ρ,q) = (ρ²+q²)^{1/2}. For |I| ≤ k, X^IP(ρ) = ∫X^I[G(ρ,Tρ)]dφ is a sum of terms ∫(∂^αG)(ρ,Tρ)Π_iX^{I_i}T^{e_i}ρ dφ, Σ|I_i| = |I|, e_i ∈ {0,1}. In each term let I₁ be a longest block; the other blocks have length ≤ k/2. If e₁ = 0, the term is R_cf with f = X^{I₁}ρ ∈ L², and c contains only derivatives of ρ of order ≤ k/2+1, so c ∈ C^K, because H^k ⊂ C^{k−2}. If e₁ = 1, integrate by parts: ∫cT(X^{I₁}ρ)dφ = −∫(Tc)X^{I₁}ρ dφ, and Tc ∈ C^K. By Lemma 1 every term is in H^{1/2}, and it depends analytically on ρ ∈ H^k (c depends analytically on ρ as an element of C^K). The formula for DP follows by one more integration by parts. ∎

(The naive count: P contains first derivatives and R gains only ½. The integration by parts removes this loss.)

**Lemma 3.** *Let σ ≥ 0 be an integer. There is K_σ such that for c ∈ C^{K_σ}(I) even and positive: R_c: H^{σ′} → H^{σ′+1/2} is Fredholm of index 0 for σ′ = 0, …, σ; and if f ∈ H^{σ′}, R_cf ∈ H^{σ+1/2}, then f ∈ H^σ.*
*Proof.* For smooth c: R_cRf(u) = 2∫_{S²}c(x_{uv},u)|u×v|^{−1}f(v)dv, x_{uv} = u×v/|u×v|. This is a classical pseudodifferential operator of order −1 with principal symbol c(η̂,u)·σ₀(η), where σ₀ is the symbol for c = 1 (η a covector at u, η̂ the unit vector in its direction; the points v on the line orthogonal to η correspond to x_{uv} = ±η̂). So R_cR^{−1} = R_cR(R²)^{−1} has order 0 and principal symbol c(η̂,u), and R_cR^{−1}R_{1/c}R^{−1}−1, R_{1/c}R^{−1}R_cR^{−1}−1 have order −1 and are compact. For c ∈ C^{K_σ} approximate c by smooth functions; by Lemma 1 the operators converge in norm, and norm limits of compact operators are compact. So R_c is Fredholm. The homotopy 1−r+rc gives index 0. Regularity: let A = R_c on H^{σ′} and on H^{σ′+1}, with kernels of dimension a₀ ≥ a₁ and ranges of codimension b₀ ≤ b₁ (density). As a₀ = b₀, a₁ = b₁, all are equal, and A(H^{σ′+1}) = A(H^{σ′})∩H^{σ′+3/2}, ker A|_{H^{σ′}} ⊂ H^{σ′+1}. ∎

**Lemma 4 (regularity).** *There is k₁ such that: if ρ ∈ H^{k}, k ≥ k₁, ρ > 0, w_ρ > 0 and P(ρ) ∈ C^∞, then ρ ∈ C^∞.*
*Proof.* Let ρ ∈ H^n, n ≥ k₁, |I| = n−k₀ =: l ≥ 1. P commutes with rotations, so X^IP(ρ) = DP(ρ)X^Iρ+Σ_{j≥2}ΣD^jP(ρ)[X^{I₁}ρ,…,X^{I_j}ρ], |I_i| ≤ l−1. Here X^{I_i}ρ ∈ H^{k₀+1}, so by Lemma 2 (with k₀+1) the sum is in H^{k₀+3/2}. So DP(ρ)X^Iρ ∈ H^{k₀+3/2}, and X^Iρ ∈ H^{k₀+1} by Lemma 3, because w_ρ ∈ C^{n−4} and n−4 ≥ K_{k₀+1} if k₁ is large. So ρ ∈ H^{n+1}. ∎

## 2. Reduction to the parity of a mode

Let ρ_t, t ∈ [t₋,t₊], be the radial functions of smooth, positively curved, origin-symmetric bodies of revolution about ℝe₃, real-analytic in t with values in every H^k. Let θ be the longitude and 𝓔_n = {even functions of the form F(x₃)cos nθ}, n ≥ 0. A(t) := DP(ρ_t) commutes with rotations about e₃ and with reflections θ → −θ. So it maps 𝓔_n∩H^k to 𝓔_n∩H^{k+1/2}; call this operator A_n(t). It is Fredholm of index 0 (homotopy 1−r+rw_{ρ_t}) and analytic in t. *t₀ is singular for n* if A_n(t₀) is not injective.

*Reductions.* Let t₀ be singular for n. Suppose that near t₀ there are splittings 𝓔_n∩H^k = 𝒱⊕ℝ^d, 𝓔_n∩H^{k+1/2} = 𝒱′⊕ℝ^d, given by isomorphisms that are analytic in t, such that the component A₁₁(t): 𝒱 → 𝒱′ is invertible. Then E(t) := A₂₂−A₂₁A₁₁^{−1}A₁₂ is a d×d matrix, analytic in t, and it is invertible if and only if A_n(t) is. Such a splitting always exists (ker A_n(t₀) and a complement of the range). For every n ≠ 4 and every singular t₀ fix one of them and put ε_n(t₀) = −1 if det E changes its sign at t₀, ε_n(t₀) = 1 otherwise. For n = 4 we use the splittings of Section 4, for which E(t) = 𝒲(t). If A_n(t±) are injective, the singular points are finitely many (analyticity). Put p_n := Πε_n(t₀) over the singular t₀ ∈ (t₋,t₊).

**Proposition 5.** *Assume: A_n(t₋), A_n(t₊) are injective for all n ≥ 0; A₀(t) is injective for all t ∈ [t₋,t₊]; p₄ = −1. Then Theorem 1 holds, with K₁ in (b) equal to one of the bodies with radial function ρ_t.*

*Proof.* (1) *Only finitely many n have singular points.* Otherwise there are n_i → ∞, t_i → t_*, f_i ∈ 𝓔_{n_i}, ‖f_i‖_{H^k} = 1, A(t_i)f_i = 0. Then f_i → 0 weakly and A(t_*)f_i → 0 in norm. A(t_*) is Fredholm, so f_i → 0 in norm, a contradiction.
(2) Let n_* be the largest n with p_n = −1; n_* ≥ 4. Let 𝒵 be the closed span of ∪_{j≥0}𝓔_{jn_*} in H^k, that is, the even functions invariant under the rotation by 2π/n_* and under θ → −θ; 𝒵′ is the same space in H^{k+1/2}. P maps 𝒵 to 𝒵′. Let k ≥ k₁ and
 Φ(t,w) = P(ρ_t+w)−P(ρ_t), w ∈ 𝒵 small. Φ(t,0) = 0, D_wΦ(t,0) = ⊕_jA_{jn_*}(t).
For a singular t₀ let ε(t₀) = Π_{j≥0}ε_{jn_*}(t₀) (a finite product). Then Π_{t₀}ε(t₀) = Π_jp_{jn_*} = p₀p_{n_*}Π_{j≥2}p_{jn_*} = 1·(−1)·1 = −1. So there is t₀ with ε(t₀) = −1. Fix it.
(3) *Reduction and degree.* Combine the splittings of the finitely many modes jn_* that are singular at t₀: 𝒵 = 𝒱⊕ℝ^d, 𝒵′ = 𝒱′⊕ℝ^d with A₁₁(t) invertible for t near t₀. By the implicit function theorem the 𝒱′-component of Φ(t,(v,ξ)) = 0 has a unique small solution v = v(t,ξ), v(t,0) = 0. Let G(t,ξ) ∈ ℝ^d be the other component at (v(t,ξ),ξ). G is C¹, G(t,0) = 0, and D_ξG(t,0) = E(t) is the direct sum of the matrices of the modes. Its determinant is ≠ 0 for 0 < |t−t₀| ≤ τ, with different signs on the two sides of t₀. Choose r₀ > 0 such that ξ = 0 is the only zero of G(t₀±τ,·) in |ξ| ≤ r₀. Let 0 < r ≤ r₀. If G(t,ξ) ≠ 0 for all |t−t₀| ≤ τ, |ξ| = r, then the Brouwer degree of G(t,·) on {|ξ| < r} at 0 does not depend on t, but at t₀±τ it is sgn det E(t₀±τ), a contradiction. So *for every r ∈ (0,r₀] there are t = t(r), |t−t₀| < τ, and w = w(r) ∈ 𝒵 with ξ-component of length r, Φ(t,w) = 0*. As τ and r₀ can be taken small, w(r) is small in H^k.
(4) *The bodies.* Let K₁ have the radial function ρ_t, K₂ the radial function ρ_t+w. P(ρ_t+w) = P(ρ_t) ∈ C^∞, so ρ_t+w ∈ C^∞ by Lemma 4. As H^k ⊂ C², K₂ is positively curved, and it is origin-symmetric. *w is not axisymmetric*: A₀(t) is an isomorphism of 𝓔₀∩H^k onto 𝓔₀∩H^{k+1/2} for all t in a compact interval, so by the inverse function theorem w ∈ 𝓔₀ small, P(ρ_t+w) = P(ρ_t) would imply w = 0. *K₂ is not a body of revolution*: suppose that K₂ is invariant under all rotations about a line ℓ. ℓ ≠ ℝe₃, since w is not axisymmetric. The rotation V by the angle 2π/n_* ≤ π/2 about e₃ maps K₂ to itself and ℓ to Vℓ ≠ ℓ. So K₂ is invariant under the rotations about two different lines. These generate SO(3), K₂ is a ball, and w is axisymmetric, a contradiction. This proves (b).
(a) P(ρ_t) is invariant under the rotations about e₃. K₂ is not, so there is a rotation U about e₃ with UK₂ ≠ K₂, and per(UK₂∩u^⊥) = P(ρ_t)(U^{−1}u) = P(ρ_t)(u) = per(K₂∩u^⊥).
(5) *Uncountably many.* Different r give different w(r), so different pairs in (b). In (a), {U : UK₂ = K₂} is a proper closed subgroup of the circle, so finite; all other angles are admissible. (Dilations also give uncountably many pairs.) ∎

It remains to construct a path ρ_t with the three properties in Proposition 5.
