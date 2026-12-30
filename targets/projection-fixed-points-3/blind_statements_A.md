Curated by Paata Ivanisvili

# Statements to be checked (constructor A, N108). No proofs, no hints.

## Setting
d ≥ 3. All convex bodies are origin-symmetric with interior points in ℝ^d (unless another dimension is named). h_K(x) = max_{y∈K} x·y is the support function, |K| the volume (of the dimension in question), S_K the surface area measure on S^{d−1}, dx the surface measure on the sphere, B the unit ball, K° the polar body.
The projection body ΠK is given by h_{ΠK}(u) = |K|u^⊥| = ½∫|u·x| dS_K(x) for |u| = 1; Π²K = Π(ΠK).
- 𝒦_+^d: the bodies with S_K = f_K dx, f_K continuous and strictly positive on S^{d−1}. (Then ΠK ∈ 𝒦_+^d.)
- V̄_K := h_K dS_K/(d|K|), a probability measure on S^{d−1}.
- A *solution* is a body K with Π²K = cK for some c > 0.
- A *prism* is a linear image of C×[−1,1] ⊂ ℝ³, C = −C ⊂ ℝ² a convex body with interior points. (Parallelepipeds are prisms.)
- Distances between bodies are Banach–Mazur distances: inf{λ ≥ 1 : K ⊂ TM ⊂ λK for some T ∈ GL(d)}.
- 𝓛_d: the linear images of products of centred segments, origin-symmetric planar convex bodies and balls (of dimensions ≥ 3) with total dimension d.
- "Modulo linear maps" refers to the quotient space of the symmetric convex bodies by GL(d), a compact space.

*Quoted inputs* (used only where a statement says so):
 [Ab1] O. Abas, DOI 10.5281/zenodo.25693580 (unrefereed), Theorem 1: a solution in ℝ^d, d ≥ 3, is a linear image of a product of two solutions of lower positive dimensions, or it has a real-analytic boundary with positive Gauss curvature (then it is in 𝒦_+^d).
 [Ab2] O. Abas, DOI 10.5281/zenodo.25693637 (unrefereed), Corollary 2: for d ≥ 3 a solution sufficiently close to an ellipsoid is an ellipsoid.
 [Sh] Sheet N108, "Solutions close to a direct sum": let L = Q₁⊕…⊕Q_s ⊂ ℝ^d with solutions Q_a (segments are solutions in ℝ¹, all symmetric bodies are solutions in ℝ²), at most one of which is a segment or has a segment as a direct summand. Then every solution sufficiently close to L is a linear image of Q₁′⊕…⊕Q_s′ with solutions Q_a′ of the same dimensions, and Q_a′ → Q_a modulo linear maps if K → L.

## Theorem A
Let d ≥ 3. There is ε_d > 0 such that every solution K ∈ 𝒦_+^d has distance at least 1+ε_d from the cube [−1,1]^d. For d = 3, ε₃ can be chosen such that every solution K ∈ 𝒦_+^3 has distance at least 1+ε₃ from every prism.

## Corollary B
(a) [assuming Ab1] Every solution in ℝ^d that is sufficiently close to the cube [−1,1]^d is a linear image of a product of centred segments and origin-symmetric planar convex bodies. There is ε > 0 such that every solution in ℝ³ whose distance to some prism is less than 1+ε is a prism.
(b) [assuming Ab1] In ℝ³ the strictly convex solutions form a compact set modulo linear maps, and the supremum of |ΠK|/|K|² over them is less than 8. (Known and used: |ΠK|/|K|² < 8 for every solution in ℝ³ that is not a prism.)
(c) [assuming Ab1; for d ≥ 4 also Ab2 and Sh; for d = 3 also that solutions in ℝ³ close to an ellipsoid are ellipsoids] For every d ≥ 3 the set of the solutions that are not in 𝓛_d, if it is not empty, is compact modulo linear maps.

## Theorem C
Let f be a continuous, strictly positive, even function on S^{d−1}, d ≥ 3, and N = f dx. Let (X₁,…,X_d) be random points of S^{d−1} with joint density (with respect to dx₁⋯dx_d) proportional to |det(X₁,…,X_d)|·f(X₁)⋯f(X_d). Let a_i be the unit normal, with a random sign, of the linear span of the X_j, j ≠ i. h(·) denotes differential entropy with respect to the surface measure of the unit sphere in which the variable lives. V₁∨V₂∨… is the linear span.
For m = 0,…,d−3 and T_m = (X_{d−m+1},…,X_d) (empty for m = 0) let N_{T_m} be the following measure on the unit sphere of the (d−m)-dimensional space E = (span T_m)^⊥: the image of |P_E x| dN(x) under x ↦ P_E x/|P_E x|, P_E the orthogonal projection. For such a measure M on the unit sphere of E let I₁(M) be the conditional mutual information I(X′₁∨X′₂ ; a′₁ | X′₁), where (X′₁,…,X′_{d−m}) is the random tuple belonging to M in E in the same way as above and a′₁ is the unit normal in E of the span of X′₂,…,X′_{d−m}.
(i) h(a₁) − h(X₁) = Σ_{m=0}^{d−3} E I₁(N_{T_m}) + E log|det(a₁,…,a_d)| − E log|det(X₁,…,X_d)|.
 If K ∈ 𝒦_+^d is a solution, then [h(a₁) − h(X₁)] for f = f_K plus [h(a₁) − h(X₁)] for f = f_{ΠK} equals 0.
(ii) Let N_j = f_j dx, f_j continuous, positive and even, converge weakly to Σ_{i=1}^d w_i(δ_{e_i}+δ_{−e_i}) with w_i > 0. For a small fixed r_* = r_*(d) > 0 let U_i be the set of the points ±(e_i+ξ)/|e_i+ξ| with ξ ⊥ e_i, |ξ_k| ≤ r_* for all k ≠ i; write ξ = ξ(x). Let 𝓐_j = ∫dist(x,{±e₁,…,±e_d})dN_j(x). Suppose that there are β_j → 0 with
  N_j{x ∈ U_i : s·ξ_k(x) ≤ β_j𝓐_j} ≥ 0.4·N_j(U_i) for all i ≠ k and s = ±1.
 Then h(a₁) > h(X₁) for all sufficiently large j.

## Claims 1–6
For K ∈ 𝒦_+^d put S(K) = ∫log(f_K h_K^{d+1}) dV̄_K − 2log|K|. (S is GL(d)-invariant, and S(K) ≥ S(B) with equality exactly for ellipsoids.)

**Claim 1.** Suppose (H_d): S(ΠK) ≤ S(K) for all K ∈ 𝒦_+^d, with equality only if K is an ellipsoid. Then every solution K ∈ 𝒦_+^d is an ellipsoid; it suffices to know (H_d) for solutions K. If (H_j) holds for all 3 ≤ j ≤ d, then [assuming Ab1] the solutions in ℝ^d are exactly the bodies in 𝓛_d. [(H_d) itself is not claimed.]

**Claim 2.** Let ψ ∈ C^∞(S^{d−1}) be even with mean zero, ψ = Σ_{l≥2 even}ψ_l its expansion in spherical harmonics, λ_l = l(l+d−2), and h_{K_t} = 1+tψ. Let r_l be the eigenvalue on degree l of the Funk transform normalized by r_0 = 1, μ_l = (d−1)r_l. Then μ_2 = −1, |μ_l| < 1 for l ≥ 4, and with the L²-norm for the uniform probability measure, as t → 0,
 S(K_t) − S(B) = ½t²Σ_l(λ_l−d)(λ_l−2d)‖ψ_l‖² + O(t³),
 S(ΠK_t) − S(B) = ½t²Σ_l(λ_l−d)(λ_l−2d)μ_l²‖ψ_l‖² + O(t³).

**Claim 3 (d = 3).** Let f > 0 be an even continuous function on S², L the body with h_L(n) = ½∫|n·x|f(x)dx, k = h_L, g = f_L, ĥ = h_{ΠL}; let m, m′ be the probability measures with densities fĥ/(3|L|), gk/(3|L|), and
 R(f) = ∫log(fĥ⁴)dm − ∫log(gk⁴)dm′ − log(|ΠL|/|L|).
(a) If K ∈ 𝒦_+^3 is a solution and f = f_K, then R(f_K) = S(K) − S(ΠK) and R(f_{ΠK}) = −R(f_K).
(b) Let P₁ be the law of the random triangle (X,Y,Z) of Theorem C for f, and P₂ the law of triangles whose sides (unit normals) (a,b,c) have a density proportional to |det(a,b,c)|g(a)g(b)g(c). Then R(f) = 4·I(X∨Y ; Y∨Z | X) − D(P₁‖P₂), with the conditional mutual information under P₁ and the relative entropy D (both laws regarded as laws of triangles).
(c) For f = 1+tφ, φ an even spherical harmonic of degree l ≥ 2 with ‖φ‖ = 1: R(f) = ½t²(1−4r_l²)(1+6r_lκ_l−4κ_l²)+O(t³), κ_l = −2r_l/((l−1)(l+2)); this coefficient is 0 for l = 2 and positive for even l ≥ 4.

**Claim 4 (d = 3).** Let K ∈ 𝒦_+^3 with Π²K = cK, L = ΠK, E a centred ellipsoid, Π²E = c_E E.
(a) ∫log(f_K/f_E)dV̄_E ≤ ⅔log(c/c_E) ≤ 2∫log(h_K/h_E)dV̄_E, and both inequalities are strict unless K is a dilate of E.
(b) D(𝒪^K‖𝒪^E) = log(P(K)/P(E)) + ∫D(β_a^K‖β_a^E)dV̄_L(a) + ∫D(β_x^L‖β_x^{ΠE})dV̄_K(x), where P(K) = |ΠK|/|K|², 𝒪^K is the probability measure on S²×S² with density f_K(x)|x·a|f_{ΠK}(a)/(6|ΠK|), and β_a^K is the probability measure on (S²∩a^⊥)² with density |y×y′|²f_K(y)f_K(y′)/(2f_{ΠK}(a)).
(c) For a probability density p on the unit circle of a plane let w(p) = sup_M{log|M| − 2∫p log h_M}, M running over the symmetric planar convex bodies; for f as in Claim 3 let p_a(y) = f(y)y^TΣ_a^{−1}y/2 on S²∩a^⊥, Σ_a = ∫_{S²∩a^⊥}f(y)yy^Tdy, and Y(f) = ∫log(fĥ²)dm − ∫log(gk³)dm′ − ∫w(p_a)dm′(a). Then Y(f_K)+Y(f_L) ≤ 0.

**Claim 5 (d = 3).** Let x₁,…,x_n ∈ S², n ≥ 3, no three in a plane through 0, w_i > 0, μ_i probability densities on x_i^⊥ ≅ ℝ² with finite entropy and finite entropies of the one-dimensional marginals below. Put s_{ij} = |x_i×x_j|, n_{ij} = x_i×x_j/s_{ij}, ρ_j^{(i)} = w_js_{ij}; let P(i,j,l) ∝ |det(x_i,x_j,x_l)|w_iw_jw_l, m_i its one-point marginal, p_i(j) the conditional law of the second index given the first one, μ_i^{(j)} the law of ξ·n_{ij} for ξ ~ μ_i, D_i(ξ) = ½Σ_{j≠l}ρ_j^{(i)}ρ_l^{(i)}|n_{ij}×n_{il}|²μ_i^{(j)}(ξ·n_{ij})μ_i^{(l)}(ξ·n_{il}), and (H = Shannon entropy, discrete or differential)
 t_i = 2H(p_i)+Σ_jp_i(j)log ρ_j^{(i)}+Σ_jp_i(j)H(μ_i^{(j)}) − H(μ_i) − ½∫μ_i log D_i − 2log 2.
Then t_i ≥ 0 for every i, so R′_at := 2Σ_im_it_i ≥ 0. [That R′_at is the leading term of an analogue of R for concentrated densities is claimed only as a formal computation.]

**Claim 6 (d = 3).** There is an absolute ε₀ > 0 such that, if K ∈ 𝒦_+^3 is a solution and (1−ε₀)f_E ≤ f_K ≤ f_E for some centred ellipsoid E, then K is an ellipsoid. [Known statement; only the proof is new.]
