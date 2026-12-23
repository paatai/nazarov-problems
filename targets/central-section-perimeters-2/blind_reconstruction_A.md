Curated by Paata Ivanisvili

# Blind reconstruction A (N115, level 1): perimeters of central sections do not determine an origin-symmetric convex body

Input: `blind_statements_A.md` (md5 d7943205ea673e9b089f6fed209634d1) and the rules only. No other file of the folder, none of the forbidden folders, papers and sheets, no git history. Work of 22 December 2026: task received 04:41 PT, proof complete in outline 06:15 PT, written down 06:28 PT, literature searched afterwards. The status listing shown at the start of the session contained the names of some files of this folder; none of them was opened. No hints file was used.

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

## 3. The family L_t and its kernel

(From here on T is not the derivative of Section 1, but the variable T = C−z²; T_n is the Chebyshev polynomial.)

Let N ≥ 1, δ = N^{−2}, and let E be the ellipsoid |x′|²+x₃²/(1+N²) ≤ 1. Every direction is given by the point (√(1−δz²)·(cos θ, sin θ), √(1+δ)·z) of ∂E, |z| ≤ N; from now on functions on S² are functions of (z,θ). Fix an even function g ∈ C_c^∞(ℝ) with supp g ⊂ {Λ₀ < |z| < Λ}, |g″| ≤ 1, independent of N (it is chosen in Section 6). For |t| ≤ 1 let L_t be the body with radial function
 ρ_t = λ_tρ_E, λ_t(z) = (1−δtg(z))^{1/2}. So L₀ = E, and L_t = E in all directions with |z| ≤ Λ₀ or |z| ≥ Λ.

For a plane u^⊥ put s = u₃²/(1−u₃²), 1/C = δ+(1+δ)s, z* = (N²−C)^{1/2}. C runs through [0,N²]: C = 0 is the horizontal plane, C = N² the vertical ones. C = (1−u₃²)/(δ+u₃²) and z* = |u₃|((N²+1)/(δ+u₃²))^{1/2} are smooth functions of u (up to the sign of u₃ in z*). If u = (u₁,0,u₃), the plane is x₁ = ±√s x₃ and the section of ∂E is the curve X_E = (ξ,x₂) = ((1+1/C)^{1/2}z, ±(1−z²/C)^{1/2}), |z| ≤ √C, with ξ along the direction of steepest ascent. So **a plane sees only the latitudes |z| ≤ √C.**

**Lemma 6.** *Let F = F(z)cos nθ be even, n even. Then DP(ρ_t)(ρ_tF)(u) = 4(1+C)·𝒜_tF(C)·cos nθ_u, where with T := C−z² and cos²ϑ = z²(1−δC)/(C(1−δz²)),*
 𝒜_tF(C) = ∫₀^{√C} T^{−1/2}(1+T)^{−3/2}·T_n(cos ϑ)·r_t(z,T)·F(z)dz, (3.1)
 r_t = λ²·[1−δtg−½δtzg′+T(½δtg″+3λ′²)]·[1−δtg+(T/(1+T))(−δtzg′+(1+z²)λ′²)]^{−3/2}, λ = λ_t, λ′² = δ²t²g′²/(4λ²).

*Proof.* The section of ∂L_t is X = λX_E. For the variation X(1+εF) the derivative of the length is ∫κF|X×X′|dz = ∫F|X′×X″||X×X′||X′|^{−3}dz. With y = 1−z²/C, Γ = 1+1/C one finds X_E×X_E′ = −Γ^{1/2}y^{−1/2}, X_E×X_E″ = −Γ^{1/2}zC^{−1}y^{−3/2}, X_E′×X_E″ = −Γ^{1/2}C^{−1}y^{−3/2}, |X_E|² = 1+z², X_E·X_E′ = z, |X_E′|² = (1+T)/T. Hence
 |X′×X″| = Γ^{1/2}C^{−1}y^{−3/2}[λ²+λλ′z+(2λ′²−λλ″)T], |X×X′| = λ²Γ^{1/2}y^{−1/2}, |X′|² = T^{−1}[λ²(1+T)+T(2λλ′z+(1+z²)λ′²)].
Insert Cy = T, ΓC = 1+C, 2λλ′ = −δtg′, λ′²+λλ″ = −½δtg″. The factor 4 comes from the four quarters of the curve; the angle ϑ between the point and the direction of steepest ascent satisfies cos²ϑ = s(1+δ)z²/(1−δz²). ∎

For n = 4: T₄(cos ϑ) = 1−8cos²ϑ sin²ϑ = 1−8z²T(1−δC)C^{−2}(1−δz²)^{−2}, |T₄| ≤ 1.

**Consequences.** (i) The first bracket in r_t is positive for all 0 ≤ T ≤ N² = 1/δ if N ≥ N₀(g), since |½δtg″T| ≤ ½ and the other terms are 1+O(δ). So all central sections of L_t have positive curvature at all points. Every tangent direction of ∂L_t at x is tangent to a central section through x; so the second fundamental form is definite, and L_t is a smooth, positively curved convex body. ρ_t is analytic in t.
(ii) r_t(z,T) = r_t(z,0)·(1+δtT·e_t(z,T)), e_t = 0 for z ∉ supp g, and
 |e_t| ≤ c, |∂_Te_t| ≤ c/(1+T)², |e_t−½g″(z)| ≤ c(δ+1/(1+T)) (0 ≤ T ≤ N²), (3.2)
c independent of N, t. Indeed r_t(z,T)/r_t(z,0) = (1+βT)(1+q(T)) with β = (½δtg″+3λ′²)/(λ²−½δtzg′) = ½δtg″+O(δ²) and 1+q = [1+(T/(1+T))q₁]^{−3/2}, q₁ = (−δtzg′+(1+z²)λ′²)/λ² = O(δt); so δte_t = β(1+q)+q/T, q = O(δtT/(1+T)), q′ = O(δt(1+T)^{−2}), (q/T)′ = O(δt(1+T)^{−2}).
(iii) *Symmetry.* For t = 0, n = 4, in the variables z and z* (C = N²−z*², 1−δC = δz*², C = N²(1−δz*²)) the kernel is
 𝒦₀(z,z*) = k(T)[1−8δ²(δT)z²z*²(1−δz²)^{−2}(1−δz*²)^{−2}], T = N²−z²−z*² > 0, k(T) = T^{−1/2}(1+T)^{−3/2},
**symmetric in (z,z*)**. We write 𝒦_t(z,z*) for the kernel in (3.1) with n = 4; 𝒦_t = 𝒦₀ for |z| ≥ Λ.

(iv) n = 0: A₀(t) is injective for all |t| ≤ 1; see 5.4.

## 4. Null solutions and the matrix 𝒲(t) (mode n = 4)

A *null solution* of L_t is an even F ∈ C^∞(−N,N) with 𝒜_tF(C) = 0 for all 0 < C < N². No condition is imposed at the poles z = ±N.

**Lemma 7.** (i) *For all α₀, α₁ there is exactly one null solution F of L_t with F(z) = α₀+α₁z²+O(z⁴). It is analytic in t.* (ii) *If 0 < C₁ < N², F is even and C⁴ in |z| < √C₁ and 𝒜_tF(C) = 0 for 0 < C < C₁, then F is the restriction of a null solution.* (Proof in 5.3.)

Fix bases: F₀^t, F₁^t of the null solutions of L_t, with initial data (α₀,α₁) independent of t, and ψ₀, ψ₁ of the null solutions of E, *considered as functions of z\**. By the symmetry (iii), ∫₀^{(N²−z²)^{1/2}}𝒦₀(z,z*)ψ_i(z*)dz* = 0 for all 0 < z < N. (4.1)
Let Λ ≤ z_♭ < N, z*_♭ := (N²−z_♭²)^{1/2}, and
 𝒲_{ij}(t) = ∫₀^{z*_♭}∫₀^{z_♭}ψ_i(z*)𝒦_t(z,z*)F_j^t(z)dz dz*, i,j = 0,1 (𝒦_t := 0 for T ≤ 0). (4.2)

**Lemma 8.** *Assume that A₄(0) is injective. Then for t₀ ∈ [−1,1] and t near t₀ there are splittings as in Section 2 for A₄(t) with d = 2 and E(t) = 𝒲(t). In particular A₄(t) is injective if and only if det 𝒲(t) ≠ 0. So p₄ = sgn(det 𝒲(t₋)·det 𝒲(t₊)) if both are ≠ 0.*

*Proof.* Let 𝒳 = 𝓔₄∩H^k, 𝒴 = 𝓔₄∩H^{k+1/2}. By (3.1) A₄(t) is 𝒜_t: 𝒳 → 𝒴 up to multiplication by smooth positive functions (of the point and of the plane), analytic in t; we work with 𝒜_t. Let
 𝒳₁ = {F ∈ 𝒳 : F = 0 for |z| < z_♭}, 𝒴₀ = {S ∈ 𝒴 : S = 0 for z* ≥ z*_♭, i.e. C ≤ z_♭²}, 𝒴₁ = {S ∈ 𝒴₀ : ∫₀^{z*_♭}ψ_iS dz* = 0, i = 0,1}.
The two functionals are linearly independent on 𝒴₀, as ψ₀, ψ₁ are linearly independent on (0,z*_♭) by Lemma 7. So 𝒴₁ has codimension 2 in 𝒴₀. Let χ ∈ C^∞ be even in z, χ = 1 for |z| ≤ z_♭, χ = 0 near |z| = N.
(1) *𝒜_t = 𝒜₀ on 𝒳₁, and 𝒜₀𝒳₁ ⊂ 𝒴₁.* The first claim and 𝒜₀𝒳₁ ⊂ 𝒴₀ are clear. For F ∈ 𝒳₁, Fubini and (4.1) give ∫ψ_i𝒜₀F dz* = ∫_{z_♭}^NF(z)[∫𝒦₀(z,z*)ψ_i(z*)dz*]dz = 0.
(2) *𝒳₀(t) := {F ∈ 𝒳 : 𝒜_tF ∈ 𝒴₀} = 𝒳₁⊕span(χF₀^t,χF₁^t).* F ∈ 𝒳₀(t) means 𝒜_tF(C) = 0 for C < z_♭²; use Lemma 7 (ii).
(3) *𝒜₀𝒳₁ = 𝒴₁.* A₄(0) is injective of index 0, so 𝒜₀: 𝒳 → 𝒴 is an isomorphism, and it maps 𝒳₀(0) = 𝒳₁⊕ℝ² onto 𝒴₀. So 𝒜₀𝒳₁ has codimension 2 in 𝒴₀; now use (1).
(4) ∫₀^{N}ψ_i𝒜_t(χF_j^t)dz* = 𝒲_{ij}(t): 𝒜_t(χF_j^t)(z*) = 0 for z* ≥ z*_♭. For z* < z*_♭ split the z-integral at z_♭. The part z > z_♭ gives ∫_{z>z_♭}χF_j^t(z)[∫ψ_i𝒦₀dz*]dz = 0 by (4.1). (By the same argument 𝒲 does not depend on z_♭.)
(5) Let 𝒳₂ be a closed complement of 𝒳₀(t₀) in 𝒳; it is a complement of 𝒳₀(t) for t near t₀. Write 𝒴 = 𝒴₁⊕𝒴_a⊕𝒴₂, 𝒴₀ = 𝒴₁⊕𝒴_a, 𝒴_a ≅ ℝ² by S ↦ (∫ψ_iS)_i. With respect to 𝒳 = 𝒳₁⊕span(χF_j^t)⊕𝒳₂ (coordinates analytic in t) 𝒜_t is block triangular with the diagonal blocks 𝒜₀|_{𝒳₁}: 𝒳₁ → 𝒴₁ (isomorphism), 𝒲(t), and B(t): 𝒳₂ → 𝒴₂. B(t) has index 0 and is injective (𝒜_tF ∈ 𝒴₀, F ∈ 𝒳₂ implies F ∈ 𝒳₀(t)∩𝒳₂ = 0). So the component 𝒳₁⊕𝒳₂ → 𝒴₁⊕𝒴₂ is invertible, and the Schur complement is 𝒲(t), because 𝒳₁ has no component in 𝒴_a and span(χF_j^t) none in 𝒴₂. det 𝒲 is analytic on [−1,1] and vanishes exactly at the singular points; the product of its sign changes is the sign of det 𝒲(t₋)det 𝒲(t₊). ∎

## 5. The Volterra equation

**5.1 The conjugate kernel.** k(T) = T^{−1/2}(1+T)^{−3/2}, ∫₀^∞k = 2, k₁(T) := Tk(T). *There is ℓ = ½+ℓ₁ on (0,∞) with k∗ℓ = 1, ℓ₁ completely monotone, and*
 ℓ₁(T) ≤ cT^{−1/2} (T ≤ 1), ℓ₁ ≤ 1/(2T), |ℓ₁′| ≤ cT^{−2}, |ℓ₁″| ≤ cT^{−3} (T ≥ 1); ℓ(T) = T^{−1/2}b(T), b ∈ C^∞[0,∞), b(0) = 1/π. (5.1)
*Proof.* k is completely monotone, so its Laplace transform is k̂(λ) = ∫(λ+r)^{−1}ν(dr), ν ≥ 0. For Im λ > 0, Im(λk̂(λ)) = Im∫λ(λ+r)^{−1}ν(dr) ≥ 0. So G = 1/(λk̂) is holomorphic outside (−∞,0], positive on (0,∞), Im G ≤ 0 for Im λ > 0, i.e. a Stieltjes function: G(λ) = ½λ^{−1}+∫(λ+r)^{−1}μ(dr), μ ≥ 0, since λG → 1/k̂(0) = ½ (λ → 0) and G → 0 (λ → ∞). This gives ℓ. As ℓ decreases, 1 = k∗ℓ(T) ≥ ℓ(T)∫₀^Tk; ∫₀^Tk ≥ cT^{1/2} for T ≤ 1 and ≥ 2−1/T for T ≥ 1. The derivatives: complete monotonicity. Near T = 0 the equation ∫₀¹(1+T(1−x))^{−3/2}b(Tx)(x(1−x))^{−1/2}dx = 1 has a convergent power series solution b. ∎

**5.2 Second kind.** For an even F put Z = z², Q(Z) = r_t(√Z,0)F(√Z)/(2√Z). Then dz-integrals become dZ-integrals, and by (3.1), (3.2) for n = 4
 𝒜_tF = k∗Q−𝒮Q, 𝒮Q(C) = ∫₀^Ck₁(C−Z)m(Z,C)Q(Z)dZ, m = 8ZC^{−2}(1−δC)(1−δZ)^{−2}(1+δt(C−Z)e_t)−δte_t. (5.2)
Convolution with ℓ and differentiation give: (I−𝒯)Q = ∂_C(ℓ∗𝒜_tF), 𝒯Q := ∂_C(ℓ∗𝒮Q). (5.3)
Here 𝒯Q(C) = ∫₀^C𝒩(C,a)Q(a)da, 𝒩(C,a) = ∫_a^Cℓ(C−D)∂_D[k₁(D−a)m(a,D)]dD (note k₁(0) = 0). Substitute D = a+(C−a)x and use (5.1): the integrand is (x(1−x))^{−1/2} times a smooth function. So 𝒩 is C^∞ in {0 < a ≤ C < N²}, up to the diagonal, and analytic in t; and for a ≤ C ≤ C₀ ≤ 1, C₀ ≤ Λ₀²,
 |(C∂_C)^i𝒩(C,a)| ≤ c_i∫₀¹(x(1−x))^{−1/2}a(a+(C−a)x)^{−2}dx ≤ c_i′(aC)^{−1/2}. (5.4′)
For C ≤ N²/2: |m| ≤ c(Z/C²+δ1_{Z≤Λ²}), |∂_Cm| ≤ c(Z/C³+δ1_{Z≤Λ²}/(1+C)), by (3.2). (5.4)
Norm: ‖Q‖_* = sup|Q|/ω, ω(Z) = Z^{3/2} for Z ≤ 1, Z^{−2} for Z ≥ 1.

**Lemma 9.** *There are N₀, c such that for N ≥ N₀, |t| ≤ 1, C_max ≤ N²/2: for every f on (0,C_max) with ‖f‖_* < ∞ the equation Q = 𝒯Q+f has exactly one solution with ‖Q‖_* < ∞, and ‖Q‖_* ≤ c‖f‖_*. For N²/2 < C_max < N² this holds with c depending on N, C_max. The case δ = 0, C_max = ∞ ("cylinder", m = 8Z/C²) is included.*
*Proof.* A. *Near 0.* Let C ≤ C₀ ≤ Λ₀² (there e_t = 0). If k₁, ℓ, m are replaced by T^{1/2}, 1/(πT^{1/2}), 8Z/C², then ∫_a^C(D−a)^{1/2}(C−D)^{−1/2}D^{−2}dD = (π/2)(C−a)a^{−1/2}C^{−3/2} gives the kernel 𝒩⁰(C,a) = 2a^{1/2}C^{−5/2}(3a−C). In the weight Z^{3/2} its norm is ∫₀¹2x²|3x−1|dx = 5/6+1/81 < 0.85. The factors that are neglected are 1+O(C₀) with C∂_C-derivatives O(C₀); so by the estimate in (5.4′) the error has a kernel ≤ cC₀(aC)^{−1/2}, and in the weight Z^{3/2} its norm is O(C₀). So 𝒯 is a contraction on (0,C₀) for small C₀.
B. *On [C₀,C₁]* for any fixed C₁: |𝒩(C,a)| ≤ c·max(1,a^{−1/2}), uniformly in N, t: Gronwall.
C. *On (C₁,C_max)*, C₁ ≥ 2Λ² large. Let Q = Q_<+Q_>, Q_< = Q1_{Z<C₁}. For every locally absolutely continuous S on [0,∞), splitting the convolution ℓ₁∗S at C/2,
 ∂_C(ℓ∗S)(C) = ½S(C)+∫_{C/2}^Cℓ₁(C−D)S′(D)dD+ℓ₁(C/2)S(C/2)+∫₀^{C/2}ℓ₁′(C−D)S(D)dD, (5.5)
and for C ≥ 2: ∫₀^{C/2}ℓ₁ ≤ c log(2C), ℓ₁(C/2) ≤ C^{−1}, |ℓ₁′(C−D)| ≤ cC^{−2} for D ≤ C/2. *Q_>:* let |Q_>| ≤ Z^{−2}. With |k₁| ≤ min(T^{1/2},T^{−1}), |k₁′| ≤ c min(T^{−1/2},T^{−2}) and (5.4) (Z ≥ C₁ > Λ²), S = 𝒮Q_> satisfies |S(D)| ≤ cD^{−3}log D, |S′(D)| ≤ cD^{−3}, S = 0 for D ≤ C₁. (5.5) gives |𝒯Q_>(C)| ≤ C^{−2}·cC₁^{−1}log²C₁: a contraction in the weight Z^{−2} for large C₁. *Q_<:* for D ≥ 2C₁, |S(D)| ≤ c(D^{−3}+δD^{−1}), |S′(D)| ≤ c(D^{−4}+δD^{−2}), the δ-terms from the zone Z ≤ Λ². As δD ≤ 1, (5.5) gives |𝒯Q_<(C)| ≤ cC^{−2} (with c depending on C₁). So Q_> is obtained by a contraction with the estimate claimed. For C_max > N²/2 use Gronwall again. ∎

**5.3 Proof of Lemma 7.** Let Q⁰ = (α₀+α₁Z)χ₀(Z)/(2√Z), χ₀ ∈ C_c^∞[0,Λ₀²), χ₀ = 1 near 0. For small C, with z = √C sin φ, x = sin²φ, the corresponding function F⁰ satisfies
 𝒜_tF⁰(C) = ∫₀^{π/2}(α₀+α₁Cx)(1+C(1−x))^{−3/2}[cos 4φ+8δCx(1−x)(1−2x)+O(C²)]dφ = O(C²),
because ∫cos 4φ dφ = ∫cos 4φ sin²φ dφ = 0 and ∫x(1−x)(1−2x)dφ = 0 (φ → π/2−φ). It is a smooth function of C. So f := −∂_C(ℓ∗𝒜_tF⁰) = O(C^{3/2}) near 0 and ‖f‖_* < ∞ on (0,C_max), C_max < N². By (5.3) and Lemma 9 there is exactly one Q = Q⁰+Q^♯ with ‖Q^♯‖_* < ∞ and ∂_C(ℓ∗𝒜_tF) = 0; then ℓ∗𝒜_tF = 0 and 𝒜_tF = 0 (convolve with k). It is analytic in t, as the equation is. *Smoothness:* for Z > 0, from Q = 𝒯Q and the smoothness of 𝒩. At 0: 𝒜_t maps Z^j/(2√Z) to C^jν_j(C), ν_j smooth, ν_j(0) = ∫₀^{π/2}sin^{2j}φ cos 4φ dφ = (π/2)4^{−j}binom(2j,j−2) ≠ 0 for j ≥ 2. So for each J there is a polynomial p_J = α₀+α₁Z+…+α_JZ^J with 𝒜_t[p_J] = O(C^{J+1}), smooth. Q_J := Q−p_J/(2√Z) satisfies (I−𝒯)Q_J = O(C^{J+1/2}) near 0; 𝒯 is a contraction near 0 also in the weight Z^{J+1/2}, so Q_J = O(Z^{J+1/2}) by uniqueness. With (5.4′) one gets (C∂_C)^iQ_J = O(C^{J+1/2}) by differentiating Q_J = 𝒯Q_J+…. So 2√ZQ ∈ C^J[0,C₀) for all J, and F is a smooth function of z². (ii): F ∈ C⁴ even gives 2√ZQ = α₀+α₁Z+O(Z²); use the uniqueness in Lemma 9. ∎

**5.4 Mode 0.** For n = 0, T₀ = 1 and (5.2) holds with m = −δte_t, which vanishes for Z ≤ Λ₀². If F ∈ 𝓔₀∩H^k, 𝒜_tF = 0, then Q = 𝒯Q, |Q| ≤ cZ^{−1/2}, with a kernel that is bounded and vanishes for a ≤ Λ₀². So Q = 0 on (0,Λ₀²), and Q = 0 on (0,N²) by Gronwall. So A₀(t) is injective.

## 6. The cylinder (N = ∞)

δ = 0: m = 8Z/C², C ∈ (0,∞). As in 5.3 (with C_max = ∞) the null solutions Q form a two-dimensional space 𝔑, and |Q| ≤ cZ^{−2} for Z ≥ 1, because Q⁰ has compact support and ∂_C(ℓ∗𝒮Q⁰) = O(C^{−2}) by (5.5), as for Q_< in step C. Write f(z) = 2zQ(z²), so ∫₀^∞f dz = ∫₀^∞Q dZ =: m₀(Q), ∫₀^∞z²f dz = ∫₀^∞ZQ dZ =: m₁(Q) (if convergent).

**Lemma 10.** (i) *If Q ∈ 𝔑, m₀(Q) = 0, then |Q| ≤ cZ^{−3}log(2+Z) for Z ≥ 1; so m₁(Q) converges.* (ii) *If moreover m₁(Q) = 0, then Q = 0.* (iii) *There is a basis Q₀, Q₁ of 𝔑 with m₀(Q₀) ≠ 0, m₀(Q₁) = 0, m₁(Q₁) ≠ 0.*
*Proof.* (i) S := 𝒮Q = k∗Q satisfies |S(D)| ≤ cD^{−3}log D, |S′(D)| ≤ cD^{−3} for D ≥ 2, S is bounded, and ∫₀^∞S = ∫k·∫Q = 2m₀(Q) = 0. Q = ∂_C(ℓ∗S) is given by (5.5). The first three terms are O(C^{−3}log C). In the last one replace ℓ₁′(C−D) by ℓ₁′(C); the error is ≤ cC^{−3}∫₀^{C/2}D|S|dD = O(C^{−3}), and ℓ₁′(C)∫₀^{C/2}S = −ℓ₁′(C)∫_{C/2}^∞S = O(C^{−4}log C).
(ii) Multiply the null equation by C² = ((C−Z)+Z)²; since C²−8Z(C−Z) = (C−Z)²−6(C−Z)Z+Z², it reads k₂∗Q−6k₁∗(ZQ)+k∗(Z²Q) = 0, k₂ = T²k. Laplace transforms (λ > 0): **k̂Q̂″−6k̂′Q̂′+k̂″Q̂ = 0.** As λ → 0: k̂ → 2, |k̂′| ≤ c(1+log(1/λ)), 0 < k̂″ ≤ c/λ. By (i) Q̂ ∈ C¹[0,∞), Q̂(0) = m₀ = 0, Q̂′(0) = −m₁ = 0. Let h(λ) = sup_{(0,λ]}|Q̂′|. Then |Q̂| ≤ λh, |Q̂″| ≤ c(1+log(1/λ))h(λ), so h(λ) ≤ c∫₀^λ(1+log(1/μ))h(μ)dμ and h = 0 near 0. So Q̂ = 0 and Q = 0.
(iii) {m₀ = 0} ⊂ 𝔑 has dimension ≥ 1, and by (ii) m₁ is injective on it. So its dimension is 1. ∎

Let f̂₀, f̂₁ correspond to Q₀, Q₁. f̂₁ is even, smooth, decays, is not zero; so it is not affine on (0,∞), and f̂₁″ ≢ 0 there. **Choice of g:** an even g ∈ C_c^∞, supp g ⊂ {Λ₀ < |z| < Λ}, |g″| ≤ 1, with
 I(g) := ∫₀^∞g″f̂₁dz = ∫₀^∞g f̂₁″dz ≠ 0. (6.1)

## 7. The limit N → ∞, and the end of the proof

**Lemma 11.** *Let F_j^{N,t} be the null solutions of L_t with the same initial data (α₀,α₁) as Q_j, and Q_j^{N,t} = r_t(√Z,0)F_j^{N,t}/(2√Z). Then uniformly in |t| ≤ 1:* (a) *|Q_j^{N,t}| ≤ c min(Z^{−1/2},Z^{−2}) on (0,N²/2);* (b) *∫₀^{N²/2}|Q_j^{N,t}−Q_j|dZ → 0;* (c) *for t = 0, |Q_j^{N,0}−Q_j| ≤ cN^{−2}log N·ω on (0,N²/2).*
*Proof.* d := Q_j^{N,t}−Q_j satisfies ‖d‖_* < ∞ and (I−𝒯_{N,t})d = f′ := (𝒯_{N,t}−𝒯_{cyl})Q_j = ∂_C(ℓ∗𝒮′Q_j), where 𝒮′ has the kernel k₁(C−Z)m′(Z,C), m′ = m−8Z/C²; for C ≤ N²/2, |m′| ≤ cδ(Z/C+1_{supp g}(√Z)), |∂_Cm′| ≤ cδ(Z/C²+1_{supp g}(√Z)/(1+C)). Near 0 (C < Λ₀²) m′ = 8ZC^{−2}[δ(2Z−C)+O(δC²)], and ∫₀^C(C−Z)^{1/2}Z^{1/2}(2Z−C)dZ = 0; so 𝒮′Q_j = O(δC²) with derivative O(δC), f′ = O(δC^{3/2}). On bounded C-intervals |f′| ≤ cδ. For large C the terms with Z/C give S = O(δC^{−2}log C), S′ = O(δC^{−2}), and by (5.5) a contribution O(δ log N·C^{−2}); the terms from supp g (absent for t = 0) give S = O(δC^{−1}), S′ = O(δC^{−2}) and by (5.5) a contribution O(δC^{−1}) = O(C^{−2}). By Lemma 9: ‖d‖_* ≤ c on (0,N²/2), which is (a); ‖d‖_* ≤ c(C₂)δ on (0,C₂) for every fixed C₂, which with (a) gives (b); for t = 0, ‖d‖_* ≤ cδ log N, which is (c). ∎

**Proposition 12.** *With F_j^t = F_j^{N,t} and ψ₀, ψ₁ from the same initial data, uniformly in |t| ≤ 1*
 N^{10}det 𝒲(t) → −½m₀(Q₀)²m₁(Q₁)I(g)·t (N → ∞).
*Proof.* Take z_♭ = z*_♭ = N/√2 in (4.2). Put p_j(z) = r_t(z,0)F_j^t(z) = 2zQ_j^{N,t}(z²). Replacing ψ₁ by ψ₁−c_Nψ₀, c_N = ∫₀^{N/√2}ψ₁/∫₀^{N/√2}ψ₀, does not change det 𝒲. By Lemma 11 (c) and Lemma 10, ∫₀^{N/√2}ψ₀ → m₀(Q₀) ≠ 0, c_N = O(N^{−2}log N), and the new ψ₁ satisfies
 ∫₀^{N/√2}ψ₁dz* = 0, |ψ₁| ≤ c[(1+z*)^{−5}log(2+z*)+N^{−2}log N·(1+z*)^{−3}], ∫₀^{N/√2}z*²ψ₁dz* → m₁(Q₁); |ψ₀|, |p_j| ≤ c(1+z)^{−3}. (7.1)
𝒲_{ij} = ∫∫ψ_i(z*)𝔎(z,z*)p_j(z)dz dz*, 𝔎 = k(T)T₄(1+δtTe_t). Let v = δz², v* = δz*² ∈ [0,½], δT = 1−v−v*.
*Corner z, z* ≥ N/2:* |𝔎| ≤ ck(T), ∫∫k(T)dz dz* ≤ cN^{−2}log N (T ≍ N(a+a*) with a, a* the distances to the corner values). By (7.1) the contribution to 𝒲_{0j} is O(N^{−8}log N), to 𝒲_{1j} O(N^{−10}log³N).
*Elsewhere* δT ≥ ¼, T^{−1} = O(δ), and with (3.2)
 N⁴𝔎 = (1−v−v*)^{−2}T₄[1+½t(1−v−v*)g″(z)]+δ·E₁, where T₄ = 1−8vv*(1−v−v*)(1−v)^{−2}(1−v*)^{−2};
the first term is a smooth function of (v,v*) with coefficients depending on z through g″(z), and E₁ is bounded together with ∂_{v*}E₁: k(T)T² = (1+1/T)^{−3/2}, 1/T = δ/(1−v−v*), and by (3.2) δT(e_t−½g″) = O(δ), ∂_{v*}[δT(e_t−½g″)] = −(e_t−½g″)−T∂_Te_t = O(δ). So
 N⁴𝔎(z,z*) = a_t(z)+O(v+v*+δ), a_t := 1+½tg″(z), (7.2)
 N⁴[𝔎(z,z*)−𝔎(z,0)] = (1+a_t(z))v*+O(v*(v+v*+δ)). (7.3)
[At v = 0: (1−v*)^{−2}+½tg″(1−v*)^{−1} = a_t+(2+½tg″)v*+O(v*²).]
*Row 0:* by (7.2), (7.1) and Lemma 11 (b), N⁴𝒲_{0j} → m₀(Q₀)∫₀^∞a_tf̂_jdz.
*Row 1:* because of ∫ψ₁ = 0 we may subtract 𝔎(z,0) (for z ≥ N/2 the z*-integral stops at N/2, which costs O(N^{−4}·N^{−4}log N·N^{−2}log N)). By (7.3)
 N⁶𝒲_{1j} = ∫z*²ψ₁dz*·∫(1+a_t)p_jdz+O(N²∫(v*²+δv*)|ψ₁|dz*)+O(∫z*²|ψ₁|dz*·∫v|p_j|dz)+o(1) → m₁(Q₁)∫₀^∞(1+a_t)f̂_jdz,
since N²∫v*²|ψ₁| = N^{−2}∫z*⁴|ψ₁| = O(N^{−2}log²N), ∫v|p_j| = O(N^{−2}log N).
As ∫f̂₁ = 0, N^{10}det 𝒲 → m₀(Q₀)m₁(Q₁)[∫a_tf̂₀·∫a_tf̂₁−∫a_tf̂₁·∫(1+a_t)f̂₀] = −m₀(Q₀)²m₁(Q₁)∫a_tf̂₁ = −½m₀(Q₀)²m₁(Q₁)·t·I(g). ∎

**End of the proof of Theorem 1.** The limit in Proposition 12 is c₀t with c₀ ≠ 0. So for all large N, det 𝒲(t)det 𝒲(−t′) < 0 for t, t′ ∈ [½,1].
*Choice of N.* For b > 0 let E_b be the ellipsoid with semi-axes 1, 1, √b. DP(ρ_{E_b}) on 𝓔_n is a real-analytic family of Fredholm operators of index 0 in b ∈ (0,∞), invertible for b = 1 (it is R). So for each n it is injective except for a discrete set of b. Hence there are arbitrarily large N such that, for E = E_{1+N²}, *all* A_n(0), n ≥ 0, are injective. Fix such an N, so large that also det 𝒲(t)det 𝒲(−t′) < 0 as above.
*Choice of t±.* For every n, A_n(t) is analytic in t ∈ [−1,1] and injective for t = 0; so it is injective except for finitely many t. Choose t₊ ∈ [½,1], t₋ ∈ [−1,−½] outside the countable union of these exceptional sets.
Then A_n(t±) are injective for all n, A₀(t) is injective for all t (5.4), and p₄ = −1 by Lemma 8. Proposition 5 applies. ∎

The bodies: K₁ = L_t is an ellipsoid of revolution with semi-axes 1, 1, √(1+N²), N large, changed by a relative amount ≤ cN^{−2} in a zone |x₃| ≤ 2Λ around the equator; K₂ is as close to K₁ as we like in every C^j, j ≤ k−2, and has an n_*-fold axis, n_* ≥ 4.

## 8. Checks

*Consistency with known positive results.* (1) Uniqueness is known in the class of bodies of revolution (R. Howard, F. Nazarov, D. Ryabogin, A. Zvavitch; see Section 9). In our setting the infinitesimal version is the injectivity of mode 0 (5.4), which is proved here and used; K₂ is outside this class. (2) At the ball the derivative is R, which is injective. Our bodies are far from the ball: N is large. (3) Polytopes (V. Yaskin): our bodies are smooth.

*Why n = 4.* A plane sees only the latitudes |z| ≤ √C, so in mode n the equation determines F step by step from the equator, up to ⌊n/2⌋ free parameters (the powers z^{n−2}, z^{n−4}, …, ≥ 0, on which ∫₀^{π/2}sin^jφ cos nφ dφ vanishes). For n = 0, 1 there is no freedom, so these modes are never singular. For n = 2, 3 there is one null solution; for the cylinder it is Q = k (n = 2) and Q = k∗k∗k (n = 3), a positive function, and the analogue of the condition ∫a_tf̂₁ = 0 (with a_t > 0) cannot hold. For n = 4 there are two null solutions, and the relevant one has ∫f̂₁ = 0, so it changes sign. This paragraph is an explanation and is not used in the proof.

*Numerics* (`code_blind_A/`, floating point, evidence only, not used in the proof).
- `kernel_check.py`: formula (3.1) against finite differences of the lengths of the sections, n = 0 and n = 4, N = 3, 6, t = 0, 0.7, −1: agreement to 10^{−8} (n = 0) and 10^{−4} or better (n = 4; the test function is not smooth at the poles). Symmetry of the kernel: 10^{−15}.
- `limit_check.py`: N^{10}det 𝒲(t) for the family of Section 3, supp g = {0.7 ≤ |z| ≤ 2.7}. For N = 6, 12, 24, 48, 96 the slope in t is 0.0108, 0.0074, 0.0062, 0.0060, 0.0061; Proposition 12 predicts 0.0047, 0.0055, 0.0057, 0.0059, 0.0061 on the same grids. The value at t = 0 is −0.59, −0.050, −0.0086, −0.0020, −0.0005, so it tends to 0. The sign change is seen for N = 48 (0 < t < ½) and N = 96.
- `cylinder.py`: the null solutions of the cylinder; f̂₁ < 0 for z < 0.8, > 0 after that, tails z^{−3} (f̂₀) and z^{−5} (f̂₁).
- `galerkin_check.py`, `cones.py`: bodies that are not close to ellipsoids, with gauge (|x′|²+0.04x₃²/h²)^{1/2}+(x₃²/h²+0.04|x′|²)^{1/2} (double cones with rounded equator and tips). Two independent methods give a kernel in mode 4 at the same height: h = 4.111 from null solutions started at the equator, h = 4.1108 from a Galerkin matrix with functions that are smooth on the whole sphere (the same for 30, 50, 70 functions; the smallest singular value changes its sign there). So kernels occur already for moderately elongated bodies. `cones.py`: signs of the determinant for other roundings; it changes with h if the equator is sharp enough. (The first method needs the regularity to be tested close to the pole; tested at distances 0.13 and 0.03 it gives 4.21.)
- Earlier scans with small Galerkin matrices for very long bodies gave sign changes that disappeared for larger matrices; they were discarded.

*Not claimed.* No explicit N, no explicit pair, no value of n_*; nothing about the case where K₁ is a ball.

## 9. Imported facts and literature

*Imported:* calculus of classical pseudodifferential operators (Lemma 3, only for the explicit kernel c(x_{uv},u)/|u×v|); the analytic Fredholm theorem; the implicit function theorem and Brouwer's degree; the representation theorem for Stieltjes functions (5.1); Gronwall's lemma for Volterra equations. No result on perimeters of sections is imported.

*Literature* (web, arXiv and citation search, 06:32–06:33 PT, after the proofs were written; no text from an older copy of this repository appeared). A negative or positive answer to the question for all origin-symmetric convex bodies was not found.
- R. J. Gardner, *Geometric Tomography*, 2nd ed., Problem 7.6; stated as open in the surveys of D. Ryabogin, V. Yaskin, A. Zvavitch (*Harmonic analysis and uniqueness questions in convex geometry*) and of M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin (*Analysis and geometry near the unit ball*, Problems 3 and 4).
- Positive results, as reported in the two sources just quoted and in V. Yaskin's paper (the originals were not checked): star bodies of revolution of class C¹ (Howard, Nazarov, Ryabogin, Zvavitch; the survey says for the problem in this class, Yaskin's paper says for the comparison with a ball); an infinitesimal version near the ball (Rusu); polytopes (V. Yaskin, J. Math. Anal. Appl. 371 (2010), 447–453).
- D. Ryabogin, V. Yaskin (arXiv:1201.0544): a negative answer without the symmetry assumption.
- Theorem 1 answers the uniqueness question (Problem 4 of the survey). The question whether a body all of whose central sections have the same perimeter is a ball (Problem 3) is not touched.
