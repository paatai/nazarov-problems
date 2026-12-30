Curated by Paata Ivanisvili

# N108, second part (constructor A): solutions with homothetic parallel sections are ellipsoids; reductions of the general case

**Folder:** `targets/projection-fixed-points-3/`. **First part (frozen):** `constructor_A.md`. **Times (Pacific, 29 December 2026):** started 14:55; this version 21:35.

**Status: PARTIAL RESULT.** The classification in ℝ³ is *not* proved here. What is new compared with the first part:
1. **A solution of positive curvature in ℝ^d, d ≥ 3, that has homothetic sections parallel to one hyperplane is an ellipsoid** (Claim 8). More generally a solution is determined, up to a linear shear, by its sections parallel to one hyperplane up to translations (Claim 7). The reason is elementary: if the sections are translated linearly in time, |ΠK_t| is the mean of the absolute values of affine functions, so it is convex, while |K_t| is constant.
2. The symmetry group of a strictly convex solution in ℝ³ that is not an ellipsoid has at most n₀ elements, n₀ absolute (Corollary 9, conditional on Abas 2026).
3. *Transfer of criticality* (Claim 10): if a GL(3)-invariant functional does not decrease under Π, then every solution at which P is nondegenerate is a critical point of that functional. For the volume product |K||K°| this would give ellipsoids. In all tests the volume product does not decrease under Π.
4. A *non-strict* sharp inequality for finitely many vectors (𝔚) would be enough, up to one degenerate position (Theorem R, Claim 3). It is a strengthening of Petty's inequality in ℝ³ with equality for ellipsoids *and* for all prisms. No violation in 2780 tests with exact finite sums.
5. Exact reformulations of the equation (Section 4): K is a solution iff K is homothetic to the mean of its sections parallel to its facets; iff the cone-volume measure has constant potential for an explicit kernel, which is then positive definite.

Notation as in the first part. All bodies are origin-symmetric convex bodies in ℝ³; B unit ball; V mixed volume; P(L) = |ΠL|/|L|², P(B) = 3π²/4; Π(L,M) mixed projection body, so V(L,M,ΠX) = V(X,X,Π(L,M)); E, E* ellipsoids; h̄_L the mean of h_L on S²; s(L,M) the density of the mixed area measure S(L,M). A *solution* satisfies Π²K = cK; then c = |ΠK|/|K| = P(K)|K|.

## 1. Claims

For a body L put (minima over centred ellipsoids E)
 𝔰(L) = min_E V(L,L,E)/(|L|^{2/3}|E|^{1/3}), 𝔴(L) = min_E V(L,E,E)/(|L|^{1/3}|E|^{2/3}), 𝔱(L) = min_E V(L,L,E)V(L,E,E)/(|L||E|).
These are GL(3)-invariant and ≥ 1, with equality only for ellipsoids: the least isoperimetric ratio and the least mean width ratio among the linear images of L, and their coupled product.

**Claim 1 (duality).** 𝔴(ΠL)³ = 𝔰(L)³·P(B)/P(L) for every L. If K is a solution, then 𝔱(ΠK) = 𝔱(K).

**Claim 2 (sufficient conditions).** Consider, for projection bodies L of class 𝒦_+^3:
 (N) V(L,E,Π²L)·|L| ≤ V(L,L,E)·|ΠL|, E the minimizer of V(L,L,E) for fixed |E|;
 (𝔖) 𝔰(ΠL) ≤ 𝔰(L); (𝔚) 𝔴(ΠL) ≤ 𝔴(L), equivalently P(L)/P(B) ≥ (𝔰(L)/𝔴(L))³; (𝔗) 𝔱(ΠL) ≤ 𝔱(L).
(𝔚) for all L implies (𝔖) for all L. If one of the four holds with equality only for ellipsoids, then every solution in 𝒦_+^3 is an ellipsoid [and then, conditional on Abas 2026, the solutions in ℝ³ are exactly the ellipsoids and the prisms].

**Claim 3 (Theorem R: the non-strict inequality).** Suppose that (𝔚) holds, without any statement on equality, for all zonotopes L ⊂ ℝ³:
 (𝔚_z) E|det(b₁,b₂,b₃)|·(min_{det A=1}E|Az|)³ ≥ E|det(z₁,z₂,z₃)|·(min_{det A=1}E|A(z₁×z₂)|)³
for z uniformly distributed on a finite set of vectors, z_i independent copies of z, b_i independent copies of z₁×z₂. Let K ∈ 𝒦_+^3 be a solution, and let E₁, E₂, |E_i| = |B|, minimize V(K,E,E) and V(K,K,E). Then
 f_K = 2a·s(K,E₂) − b·f_{E₁}, a = |K|/V(K,K,E₂), b = |K|/V(K,E₁,E₁), (1)
and if E₁ = E₂, then K is an ellipsoid.

**Claim 4 (Π² is a mean of sections).** For n ∈ S², |t| ≤ h_L(n), let L_n(t) ⊂ n^⊥ be the section L∩{x·n = t} translated by −tn. Then
 Π²L = 2∫_{S²}∫_{−h_L(n)}^{h_L(n)}L_n(t)dt dS_L(n) (Minkowski integral). (2)
So K is a solution iff the Minkowski mean of the sections K∩{x·n = s·h_K(n)}, n distributed by the cone-volume measure V̄_K and s uniform on [−1,1], is homothetic to K. The mean is then (P(K)/12)K.

**Claim 5 (equilibrium).** For x, n ∈ S² let K_{x,n} ⊂ [−1,1]² be the image of K under y ↦ (x·y/h_K(x), n·y/h_K(n)) and a(x,n) = |K_{x,n}|.
(a) For every K and x: E_{n~V̄_K}a(x,n) = h_{Π²K}(x)/(3|K|h_K(x)), and P(K) = 3E_{x,n~V̄_K}a(x,n). So K is a solution iff the potential E_{n~V̄_K}a(·,n) is constant.
(b) If K is a solution, then k(x,n) = 1 − (3/P(K))a(x,n) is a positive definite kernel with k(x,x) = 1 and E_{n~V̄_K}k(x,n) = 0, and V̄_K maximizes ∬a dm dm among the probability measures m on S².
(c) Let K ∈ 𝒦_+^3 be a solution, B a 3×3 matrix with trace 0, ψ_B = ∇h_K(x)·B^Tx/h_K, ζ_B = ∇f_K(x)·B^Tx/f_K. Then E_{n~V̄_K}k(x,n)ζ_B(n) = −½ψ_B(x), and sup_xψ_B(x)² ≤ −2E_{V̄_K}[ζ_Bψ_B].

**Claim 6 (a relation between solutions).** Let K be a solution and E an ellipsoid, |K| = |E|, ρ³ = P(K)/P(B) (≥ 1 by Petty's inequality in ℝ³). Then V(K,E,E) ≥ ρ|K| and V(K,K,E) ≥ ρ²|K|. So 𝔴(K) ≥ ρ, 𝔰(K) ≥ ρ², and the same for ΠK.

**Claims 7, 8, 10 and Corollaries 7a, 9:** stated in Section 9 with their proofs.

## 2. Ledger
| Claim | Tag |
|---|---|
| 1, 3, 4, 5 | [proved] (3 as an implication) |
| 2 | [proved] as implications; the last bracket [conditional on Abas 2026] |
| 6 | [proved], with P(K) ≥ P(B) from the preprint on Petty's inequality in ℝ³ (unrefereed) only for the words "ρ ≥ 1" |
| (N), (𝔖), (𝔚), (𝔗) for all bodies | [numerical], Section 5 |
| 7, 7a, 8, 10 | [proved]; 7a (last sentence) and 8 use the classification of the solutions of revolution, proved again in Section 9 |
| Corollary 9 | [conditional on Abas 2026], through Corollary B of the first part |
| the volume product does not decrease under Π | [numerical], 1512 zonotopes |
| convexity of |ΠK_t| along geodesics of elliptical sections (Section 10) | [numerical]; the items (a)–(e) there [proved], (e) also checked numerically |
| the case E₁ ≠ E₂ in Claim 3 | open |
| further attempts | [failed], Section 6 and the end of Section 9 |

## 3. Proofs of Claims 1–3 and 6
**Claim 1.** For an ellipsoid E* let ΠE* = μE with |E| = |E*| =: v. Then μ³v = |ΠE*| = P(B)v². V(ΠL,E*,E*) = V(E*,E*,ΠL) = V(L,L,ΠE*) = μV(L,L,E). As E* runs over all ellipsoids of volume v, so does E. Hence 𝔴(ΠL)³ = min μ³V(L,L,E)³/(|ΠL|v²) = P(B)·min V(L,L,E)³/(v|ΠL|) = 𝔰(L)³P(B)|L|²/|ΠL|. For a solution K and N = ΠK, with ΠE = μ′E*: V(N,N,E*) = V(N,N,ΠE)/μ′ = V(E,E,ΠN)/μ′ = (c/μ′)V(K,E,E), V(N,E*,E*) = μV(K,K,E), |N| = c|K|; so V(N,N,E*)V(N,E*,E*)/(|N||E*|) is a constant times V(K,K,E)V(K,E,E)/(|K||E|), and the constant is 1 (take K = E). ∎

**Claim 2.** *(𝔚) ⇒ (𝔖):* with P(ΠL) ≤ P(L) (Minkowski's inequality applied to |ΠL| = V(L,L,Π²L)), 𝔰(ΠL)³ = 𝔴(Π²L)³P(ΠL)/P(B) ≤ 𝔴(ΠL)³P(L)/P(B) = 𝔰(L)³. *Solutions:* let K be a solution. In (N) both sides agree for every E, since Π²K = cK, |ΠK| = c|K|. For F = 𝔰 or 𝔴: F(K) = F(Π²K) ≤ F(ΠK) ≤ F(K). For 𝔱: Claim 1. So there is equality for L = K, and K is an ellipsoid. (For (N): the left side minus the right side, divided by |L||ΠL|/6, is the derivative of log P(L+tE) at t = 0; so (N) says that P decreases if an ellipsoid is added.) ∎

**Claim 3.** *Translation.* If h_L(v) = E|v·z|, then V(L,E,E), V(L,L,E), |L|, |ΠL| are universal multiples of E|Az|, E|A′(z₁×z₂)|, E|det(z₁,z₂,z₃)|, E|det(b₁,b₂,b₃)|, where the matrices A, A′ of determinant 1 describe E; the constants are fixed by the uniform law on S², for which both sides of (𝔚_z) agree (E|b| = π/4, and |b| is independent of the direction of b). So (𝔚_z) is (𝔚) for zonotopes; by continuity it holds for all zonoids.
*First variation.* Put Φ(L) = log(P(L)/P(B)) − 3log𝔰(L) + 3log𝔴(L) = 3log𝔴(L) − 3log𝔴(ΠL) ≥ 0. For a solution K, Φ(K)+Φ(ΠK) = 3log𝔴(K) − 3log𝔴(Π²K) = 0. So Φ(K) = 0, and K minimizes Φ among all zonoids. K = c^{−1}Π(ΠK) has the generating density f_{ΠK}/c > 0; so for even χ ∈ C(S²), η(x) = ½∫|x·y|χ(y)dy and small |t|, h_K+tη is the support function of a zonoid. P is stationary at K. The ellipsoids E₁, E₂ are unique, since A² ↦ ∫|Ax|dσ(x) is coercive and strictly convex along the geodesics of the positive matrices of determinant 1 if the support of σ spans ℝ³ (here σ is S_K or a generating measure of K); so 𝔰 and 𝔴 are differentiable along the path and
 0 = −[2V(K,η,E₂)/V(K,K,E₂) − 2V(K,K,η)/|K|] + [V(η,E₁,E₁)/V(K,E₁,E₁) − V(K,K,η)/|K|].
The functions η are dense in the even continuous functions; so S_K/|K| = 2S(K,E₂)/V(K,K,E₂) − S_{E₁}/V(K,E₁,E₁), which is (1).
*The case E₁ = E₂.* After a linear map and a dilation E₁ = E₂ = B. With the principal radii of curvature, f_K = R₁R₂ and s(K,B) = ½(R₁+R₂); so (R₁−a)(R₂−a) = κ₀ := a²−b. S² carries no continuous line field; so R₁ = R₂ at some point, and κ₀ ≥ 0. But a²−b = |K|·(|K|V(K,B,B) − V(K,K,B)²)/(V(K,K,B)²V(K,B,B)) ≤ 0 by the Alexandrov–Fenchel inequality. So there is equality in V(K,K,B)² ≥ V(K,K,K)V(K,B,B). As D²h_K > 0, the form X ↦ V(K,X,X) is negative definite, up to linear functions, on {X : V(K,K,X) = 0}; so K and B are homothetic. ∎

**Claim 6.** Let N = ΠK and scale N, E* to volume |K|: N′, E*. As in Claim 1, V(N′,E*,E*) = V(K,K,E)/ρ and V(N′,N′,E*) = ρV(K,E,E) (all bodies of the same volume, normalized to 1). By V(X,E,E)² ≥ V(X,X,E) for X = K and X = N′: V(K,E,E)² ≥ V(K,K,E) = ρV(N′,E*,E*), V(N′,E*,E*)² ≥ V(N′,N′,E*) = ρV(K,E,E). So V(K,E,E)⁴ ≥ ρ²V(N′,E*,E*)² ≥ ρ³V(K,E,E), i.e. V(K,E,E) ≥ ρ; in the same way V(N′,E*,E*) ≥ ρ, and V(K,K,E) = ρV(N′,E*,E*) ≥ ρ². ∎

## 4. Proofs of Claims 4 and 5
**Claim 4.** Let N = ΠL. In polar coordinates, by formula (4.2) of the first part, ∫F dS_N = ∬F(n×n′)dS_L(n)dS_L(n′) for even F homogeneous of degree 1 (first for smooth L, then by continuity). So h_{ΠN}(x) = ½∬|x·(n×n′)|dS_L(n)dS_L(n′) = ½∫∫|(x×n)·n′|dS_L(n′)dS_L(n) = ∫h_N(x×n)dS_L(n). For w ∈ n^⊥, |n| = 1, h_N(w) is |w| times the area of the projection of L along w. This area is the integral over t of the width of L_n(t) in the direction of n^⊥ orthogonal to w. As L_n(−t) = −L_n(t), h_N(w) = 2∫h_{L_n(t)}(Jw)dt, J a rotation of n^⊥ by a right angle. For w = x×n this is 2∫h_{L_n(t)}(x)dt. This proves (2). For the second statement, ∫2h_LdS_L = 6|L| and Π²K = P(K)|K|K. ∎ (Checked numerically for a zonotope: 9802.667 and 9802.662.)

**Claim 5.** (a) h_{ΠK}(x×n) is the area of the image of K under y ↦ (x·y,n·y); so a(x,n) = h_{ΠK}(x×n)/(h_K(x)h_K(n)). By the proof of Claim 4, h_{Π²K}(x) = ∫h_{ΠK}(x×n)dS_K(n); with dV̄_K = h_KdS_K/(3|K|) this is the first formula. Integration over x gives E_{x,n}a = ∫h_{Π²K}dS_K/(9|K|²) = V(K,K,Π²K)/(3|K|²) = |ΠK|/(3|K|²) = P(K)/3.
(b) For an even signed measure ω put Zω(v) = ½∫|v·n|dω(n), and let N = ΠK. By the first formula in the proof of Claim 4 (polarized), ∬h_N(x×n)dω(x)dω(n) = 3V(Zω,Zω,N), and V(Zω,N,N) = ⅓∫Zω dS_N = ⅓∫h_{ΠN}dω = (c/3)∫h_Kdω. By the Alexandrov–Fenchel inequality V(Zω,Zω,N)|N| ≤ V(Zω,N,N)². So the double integral is ≤ 0 if ∫h_Kdω = 0. With ω = m/h_K: ∬a dm dm ≤ 0 for every even signed measure m of total mass 0. Since the potential of V̄_K is the constant P(K)/3, the kernel k is positive definite, and ∬a dm dm ≤ P(K)/3 for every probability measure m. Finally a(x,x) = 0, so k(x,x) = 1.
(c) By the proof of Claim 4, c h_K(x) = ½∬|x·(n×n′)|dS_K(n)dS_K(n′). This holds with the same c for K_t = e^{tB}K, since Π²(AK) = |det A|·AΠ²K. The derivative at t = 0 is c h_K(x)ψ_B(x) = ∬|x·(n×n′)|ζ_B(n)dS_K(n)dS_K(n′) = 2∫h_{ΠK}(x×n)ζ_B(n)dS_K(n). Division by 3|K|h_K(x) gives E_n[a(x,n)ζ_B(n)] = (P(K)/6)ψ_B(x). Moreover 3|K|E_{V̄_K}ζ_B = ∫h_K∂_Bf_K = −∫f_K∂_Bh_K = −d/dt|e^{tB}K| = 0 (at t = 0, as tr B = 0). So E_n[k(x,n)ζ_B(n)] = −½ψ_B(x). For a positive definite kernel (∫k(x,n)ζ(n)dV̄_K(n))² ≤ k(x,x)∬kζζ dV̄_KdV̄_K; hence ¼ψ_B(x)² ≤ −½E[ζ_Bψ_B]. ∎

## 5. Numerical evidence (scripts in `code_A/`)
| Inequality | Tests | Result |
|---|---|---|
| (N), zonotopes, exact sums (`zono.py`, `test_zonotopes.py`) | 1533 + 135 | no violation; for four generators (N) is an identity (Section 6, item 1) |
| (N) for a rotated copy gL in the place of E, S_L isotropic | 617 bodies × 60 rotations | no violation |
| (𝔖) | 2580 + 135, among them 833 near a cube | no violation; largest log 𝔰(ΠL)/𝔰(L) = −1.2·10^{−11} (near a prism) |
| (𝔚) | 2645 + 135 | no violation; smallest gap 5.5·10^{−7} (near a cube) |
| (𝔗) | 1384 + 135 | no violation |
| (N), (𝔖), (𝔚), smooth bodies | 12 | no violation; log 𝔰(ΠL)/𝔰(L) ≈ −⅓log(P(L)/P(B)), the value of the second variation |
| λ ↦ log P((1−λ)L+λE) convex on [0,1], smooth L | 9 | true in all tests |
| P decreases along the noise flow of part A (`test_noise_flow.py`) | 51 + 10 near cubes | true in all tests |
| (𝔚) with E|·|^α in all four places, α = 1, 1.5, 1.9 | 230 | no violation; for α = 2 it is an identity |
Second variation at the ball, h_L = 1+tψ, ψ of degree l ≥ 4, q = (l−1)(l+2): log 𝔰(ΠL)/𝔰(L) and log 𝔴(ΠL)/𝔴(L) are −(q/2)(1−4r_l²)t²‖ψ‖².

## 6. What was tried for these inequalities, and why it stops
1. *Structure of (N).* For four generators write z_i = u_i/m_i with u₁+…+u₄ = 0; then both sides of (N) agree for every convex body in the place of E. (All such zonotopes have P = 8, the maximum; prisms are not the only maximizers of P.) From five generators on the sign depends on the position of E, so (N) is not a sum of local inequalities.
2. *Leaving out the volumes.* For solutions, (𝔚) in a fixed position is equivalent to Σ(l−1)(l+2)‖n_l‖²/n₀² ≤ Σ(l−1)(l+2)‖u_l‖²/u₀² for the harmonic components of h_{ΠK} and h_K, i.e. to E|b₁×b₂|(E|z|)² ≥ (E|b|)³. This last inequality is *false* in general: for the generators e_i±e_j (cubic symmetry, all positions coincide) the sides are 0.41135 and 0.41186. So the volumes are needed.
3. *Alexandrov–Fenchel alone* gives (N) with Π²L in the place of E, and for L near a ball it loses a factor that is just too large in ℝ³ for l = 4 (one needs 8r_l² ≤ 1; r₄² = 9/64).
4. *Contraction of the Dirichlet forms E|∇ψ|² under the linearized operator* (exact at the ball by Bessel's inequality on great circles): fails for general K; the largest eigenvalue was 1.02.
5. *A bound by the smallest projection:* |ΠK| ≥ ⅓r·Area(∂ΠK), r = min h_{ΠK}, gives (𝔚) in the form needed for solutions if (4/3)h̄_K·min_p|K|p^⊥| ≥ |K| in the position of least mean width. This holds with equality for the ball, the cube and the circular cylinder, but fails for prisms over bases that are not circumscribed about an ellipse.
6. *Directional inequalities.* For a solution P(K) ≥ 4R_K(e), R_K(e) = (∫|K∩(te+e^⊥)|^{1/2}dt)²/(h_K(e)|K|), for all e. If max_e4R_K(e)/P(B) ≥ (𝔰(K)/𝔴(K))³ for all K (17 tests), then every solution has a direction with homothetic sections. Not proved.
7. *Complex singularities.* A real-analytic solution is an ellipsoid iff h_K² extends to an entire function. Near a smooth curve D = 0 of singular points h_K = β+α√D; the equation forces only one second derivative of β to vanish on the curve, not β = 0. If on every real line the singular points are one conjugate pair, then β = 0 and K is an ellipsoid; several pairs, or a natural boundary, were not excluded.
8. *Correction to the first part, Section 5:* the statement "−dR/dt ≥ 0 along the noise flow for all f" should be doubted for densities very close to a cube: by the leading-order formula R → 0 for product bumps of width ε → 0, so R must increase somewhere. (It decreased in all tests, down to ε = 0.12.) For P in the place of R there is no such objection.

## 7. Literature
Mean section bodies: P. Goodey, W. Weil, "The determination of convex bodies from the mean of random sections", Math. Proc. Cambridge Philos. Soc. 112 (1992) (mean over all planes with the invariant measure; from memory, not reread) — in (2) the planes are weighted with S_L; new as far as we can tell. Positions of least surface area and least mean width: Petty 1961; Giannopoulos–Milman 2000. The functional V(K,·,·) and the Alexandrov–Fenchel inequality: Schneider, *Convex Bodies: The Brunn–Minkowski Theory*, Ch. 7. (𝔚), (𝔖), (𝔗), (N): not found in the literature; Petty's inequality in ℝ³ is the preprint DOI 10.5281/zenodo.21828435. Theorem R, Claims 1, 5, 6: new as far as we can tell. Claims 7, 8, 10 and Corollaries 7a, 9: new as far as we can tell (searched: fixed points of the projection body operator with homothetic, elliptical or symmetric sections). The tool is classical in spirit: volumes of projection bodies along linear parameter systems (Rogers–Shephard, Campi–Gronchi), and the linear interpolation of slopes is also used in Abas 2026, Section 9, for bodies with the symmetry O(k)×O(l).

## 8. What an auditor should attack
1. Claim 3: that Φ(K) = 0 for *every* solution (Lemma: 𝔴(Π²K) = 𝔴(K)), and that K may be perturbed in all directions within zonoids. 2. The index argument uses only continuity of D²h_K. 3. The constants in Claim 5: for the ball a = π sin∠ and P = 3·π·(π/4); for the cube a ∈ {0,4} and P = 3·(2/3)·4 = 8. 4. Whether (𝔚) could fail for zonotopes with many generators; a single counterexample would end this route in the present form. 5. Claim 7: formula (9.1) for K_t (no mass at the poles), the integrability of τ′(s)·ω, and the step from "no strict sign change" to the linearity of v. 6. Claim 8: that ∂K is of class C² at the highest point; this uses h_K = c^{−1}h_{Π(ΠK)} and a continuous density. 7. Claim 10: that α exists (the operator g ↦ S(K,g) is invertible on even functions).

## 9. Displacing the normals in one direction (added 19:45, 29 December)

**Setting.** d ≥ 3, K = −K ∈ 𝒦_+^d a solution. Then h_K = c^{−1}h_{Π(ΠK)} is of class C² with D²h_K > 0 on n^⊥, because f_{ΠK} is continuous. Let H be a hyperplane, a ≠ 0 a linear form with kernel H, e a vector with a(e) = 1, h = h_K(a), and K_s = {q ∈ H : q+se ∈ K} for |s| < h. A linear form X is written X = (X₁,ω), X₁ = X(e), ω = X|_H. The boundary point of K over s with X|_H = ω, |ω| = 1, has the outer normal X = (−∂_sh_{K_s}(ω), ω), and for every even function φ, positively homogeneous of degree 1,
 ∫φ dS_K = ∫φ(X)dm, dm = dS_{K_s}(ω)ds. (9.1)
So |ΠK| = (1/d!)∫|det(X¹,…,X^d)|dm^d and h_{Π²K}(X) = (1/(d−1)!)∫|det(X,X²,…,X^d)|dm^{d−1}.

**Lemma 9.1.** Let v be a function on ∂K with ∫|v|dm < ∞, and let S_t be the measure of the normals X + t·v·a. Then the volume of the zonoid ½∫|x·X|dS_t is a convex function of t. Its derivative at t = 0 is c∫v(y)a(y)dm(y).
*Proof.* det(X¹+tv₁a,…,X^d+tv_da) is affine in t, since a occurs at most once. The derivative is ∫v⟨a,∇h_{Π²K}(X)⟩dm; now Π²K = cK, and ∇h_K(X) is the boundary point y. (The set {det = 0} is a null set; |X| and v are integrable, which gives dominated convergence.) ∎

**Claim 7 (sections up to translations determine a solution)** [proved]. Let K, K′ ∈ 𝒦_+^d be solutions with h_K(a) = h_{K′}(a) and K′_s = K_s + τ(s) for |s| < h. Then τ(s) = sb for some b ∈ H, so K′ is the image of K under the linear shear y ↦ y + a(y)b.
*Proof.* τ(s)·ω = h_{K′_s}(ω) − h_{K_s}(ω) is of class C¹ in s, and τ is odd. Let K_t have the sections K_s + tτ(s), 0 ≤ t ≤ 1. K_t is convex: if (1−λ)K_{s₀}+λK_{s₁}+tx ⊂ K_s holds for t = 0 and for t = 1, it holds between, as K_s is convex. The measure dm does not change, and the normals of K_t are X − tτ′(s)·ω·a, with |τ′(s)·ω| ≤ |X₁|+|X₁′| integrable. By Lemma 9.1 |ΠK_t| is convex, and its derivative at t = 0 is −c∫sτ′(s)·(∫ω dS_{K_s}(ω))ds = 0. Seen from K′, the derivative at t = 1 is 0 too. So |ΠK_t| is constant, and for almost all d-tuples, hence for all, t ↦ det(X¹_t,…,X^d_t) does not change its sign strictly in (0,1). Fix t₀ ∈ (0,1). The normals X_{t₀} of K_{t₀} cover all directions except ±a. Let X¹,…,X^{d−1} be independent (all at t = t₀), with a not in their span, and X^d = Σα_iX^i. Then det = 0 at t₀, so its derivative (v_d − Σα_iv_i)·(±det(X¹,…,X^{d−1},a)) vanishes, where v = −τ′(s)·ω. Hence v, as an odd homogeneous function of X_{t₀}, is linear on every hyperplane that does not contain a; as d ≥ 3 it is linear: −τ′(s)·ω = b₁(−∂_sh_{K_s}(ω) − t₀τ′(s)·ω) + b_H·ω. If b₁ ≠ 0, then ∂_sh_{K_s}(ω) is linear in ω for each s, and all sections are translates of each other; this is impossible, since |K_s| → 0 for s → h. So τ′ is constant. ∎

**Corollary 7a** [proved]. Let g ∈ GL(H) map each section K_s of the solution K to a translate of K_s. Then a linear map of ℝ^d that is g on H and the identity on ℝ^d/H maps K to K. In particular, if all sections parallel to H are centrally symmetric, then their centres lie on a line, and K has the linear symmetry that is −1 on H and fixes this line. (Apply Claim 7 to K and (g⊕1)K.) In ℝ³: if this holds for infinitely many planes H, then K is an ellipsoid. (The group of linear symmetries is compact and infinite; so it contains all rotations about an axis for a suitable Euclidean structure; then K is a body of revolution, see below.)

**Claim 8 (homothetic sections)** [proved]. Let K ∈ 𝒦_+^d, d ≥ 3, be a solution, and let the sections of K parallel to one hyperplane be homothetic to each other. Then K is an ellipsoid.
*Proof.* K_s = τ(s)+ρ(s)C with C = K₀ = −C, ρ even, τ odd. K′ = {−q+se : q+se ∈ K} is a linear image of K, so a solution, and K′_s = K_s − 2τ(s). By Claim 7 τ is linear; after a shear τ = 0. The highest point of K is then he, and ∂K is of class C² with positive curvature there: s = h − ½Q(q) + o(|q|²) with a positive quadratic form Q. So (h−s)^{−1/2}K_s = (h−s)^{−1/2}ρ(s)C tends to the ellipsoid {½Q ≤ 1} (Dupin's indicatrix), and C is an ellipsoid. After a linear map C is a ball, and K is a body of revolution. ∎ (Bodies of revolution: next item.)

**Local version** [conditional on the analyticity of the solutions in 𝒦_+, Abas 2026, Theorem 1]. In Claims 7 and 8 and in Corollary 7a it is enough to know the sections for s in one open interval. Indeed h_{K_s}(ω) = min_{X₁}(h_K(X₁,ω) − sX₁) is real-analytic in (s,ω) for |s| < h; so the identities h_{K′_s}(ω) − h_{K_s}(ω) = τ(s)·ω and h_{K_s} = ρ(s)h_{K_{s₀}} + τ(s)·ω, with ρ the quotient of the mean widths and τ the difference of the Steiner points, extend to all s.

**Bodies of revolution: a short proof.** *Known:* Petty's inequality for them, with equality (F. Mielke-Sulz, arXiv:2609.13517), and the classification of solutions (Abas 2026, Theorem 5, also with linear interpolation of slopes). With Lemma 9.1 the case of one axis takes a few lines. Let K_s = ρ(s)B^{d−1}, and take the mass q ∈ (0,1), ρ^{d−2}ds = σdq, as a parameter. Put χ(q) = −ρ′(s) and Ξ(q) = −∫₀^qχ ≥ 0. Then ρ^{d−1} = (d−1)σΞ. For fixed σ (scale the axis),
 |ΠK| is convex and homogeneous of degree 1 in χ (Lemma 9.1), |K|^{d−1} = const·(∫₀¹Ξ^{1/(d−1)}dq)^{d−1} is concave and homogeneous of degree 1 in χ.
So P = |ΠK|/|K|^{d−1} is a convex function divided by a concave one. Every critical point is a global minimum, and the minimum is attained on one ray only (strict concavity up to factors). The ball is critical. Hence P(K) ≥ P(B) with equality only for ellipsoids, and a strictly convex solution, being critical by Lemma 9.1 and the same formula for |K|, is an ellipsoid. ∎

**Corollary 9 (bounded symmetry)** [conditional on Abas 2026]. There is an absolute number n₀ such that every strictly convex solution in ℝ³ that is not an ellipsoid has at most n₀ linear symmetries.
*Proof.* By Corollary B of the first part the strictly convex solutions form a compact set modulo GL(3). Let K_j be such solutions, not ellipsoids, in John's position; the symmetries are then in O(3). A finite subgroup of O(3) of large order contains a rotation of large order. If the orders are not bounded, K_j → K along a subsequence, and K is invariant under all rotations about one axis; so K is an ellipsoid, in John's position a ball. But the ellipsoids are isolated among the solutions (Saroglou–Zvavitch 2017, Ivaki 2018). ∎

**Claim 10 (transfer of criticality)** [proved]. Let K ∈ 𝒦_+^3 be a solution, N = ΠK, and let F be a GL(3)-invariant functional, differentiable at K and N, DF(K)[g] = V(K,g,α). If F(ΠL) ≥ F(L) for all L near K and near N, then α is in the kernel of the second variation of P at K. If this kernel contains only the directions of the orbit GL(3)K, then DF(K) = 0.
*Proof.* F(K) ≤ F(N) ≤ F(cK) = F(K). So F(ΠL)−F(L) has minima at K and at N: DF(N)∘DΠ_K = DF(K), DF(cK)∘DΠ_N = DF(N), with DΠ_K[g] = 2Π(K,g). Hence DF(K)∘Λ = DF(K), Λ = (1/c)DΠ_N∘DΠ_K. Λ is symmetric for the form V(K,·,·), since V(K,g′,Π(N,G)) = V(N,G,Π(K,g′)). So Λα = α, and this is the equation of the kernel of the second variation, which is a multiple of V(N,DΠ_K[g],DΠ_K[g])/|N| − V(K,g,g)/|K| on {V(K,K,g) = 0}. If α = v_B, the derivative of e^{tB}K, tr B = 0, then V(K,v_B,v_B) = DF(K)[v_B] = 0 = V(K,K,v_B), so v_B is linear, i.e. 0, by the equality case of the Alexandrov–Fenchel inequality for D²h_K > 0. ∎
*Example.* F(L) = |L||L°|. DF(K) = 0 means that f_Kh_K⁴ is constant, and then K is an ellipsoid (Petty 1985). In 1512 random zonotopes |ΠL||(ΠL)°| ≥ |L||L°|, with equality for prisms and ellipsoids. So: *if the volume product does not decrease under Π, even without an equality case, then every solution at which P is nondegenerate is an ellipsoid.*

**The second variation for a graph (d = 3).** Let K = −K have the upper boundary z over D = K|e^⊥, W = ∇z, and move z to z+tη, V = ∇η. For ω = (cos α, sin α), ω′ = (−sin α, cos α), let ν_{α,s} be the measure δ(s−⟨W,ω⟩)dp on D, w′ = ⟨W,ω′⟩, v = ⟨V,ω⟩, u = −∫sgn(s−⟨W,ω⟩)⟨V,ω⟩dp, g = ∫sgn(s−⟨W,ω⟩)⟨V,ω′⟩dp. Then
 d²|ΠK_t|/dt² = ∬{8 det Gram_ν(1,w′,v) + 8g[ν(1)ν(w′v) − ν(w′)ν(v)] + 2ν(1)(u²−g²)}ds dα.
Only terms with g can be negative; g = 0 under rotational symmetry. (Check: z = −½|p|², η = −½⟨Bp,p⟩ on the unit disc; both sides are (35π²/9)det B.)

**Failed: more general convexity.** (i) For fixed S-marginal along a, the volume |K_t| along X+tva is not concave: d²|K_t|/dt² = ½∬[ϑ_{sω}² − ϑ_s² + (−∂_s²h_{K_s})(ϑ_{ωω}+ϑ)²/(h_{K_s}″+h_{K_s})]dω ds, where −∂_sϑ_s(ω) is the variation of h_{K_s}(ω) (d = 3). Only the rotationally symmetric part is negative. (ii) "log P is convex along X+tva at points where its derivative vanishes" held for 74 of 75 bodies with moderate density and v of degree ≤ 5, but it is false in general (stable negative eigenvalue −0.0488 for a smooth zonoid with a symmetry plane), and it must fail for oscillating v at every body that is not a solution. The same example refutes that P decreases under the dual Steiner symmetrization (monotone rearrangement of the normals along a), although 67 random tests had shown no exception. (iii) V(ΠK,ΠK,σΠK)/|ΠK| ≤ V(K,K,σK)/|K| for affine reflections σ: false (14 of 10154 tests).

**Search for other solutions.** Levenberg–Marquardt for log(f_{Π²K}/f_K) = const, log f in the invariant harmonics of degree ≤ 12, symmetry groups O_h, T_h, I_h, D_{2h}, D_{4h}, D_{6h}: about 8500 random starts; all resolved limits are ellipsoids. (A few limits with P between 7.44 and 7.97 have residuals above 18 outside the band. With degree ≤ 20 for O_h and I_h, 1252 further starts, they disappear.)

## 10. Affinely equivalent sections: a convexity on curves in the hyperbolic plane [numerical], and first steps [proved]

By the argument with Dupin's indicatrix in Claim 8, a body K ∈ 𝒦_+^d whose sections parallel to H are *affinely equivalent* to each other has ellipsoidal sections: near the highest point the normalized sections tend to an ellipsoid, and affine classes are closed. If K is a solution, the centres are on a line (Corollary 7a). So after a shear K = {(s,q) : q^TQ(s)^{−1}q ≤ 1}, Q(s) positive definite. |K| depends only on det Q(s). For g ∈ SL(H) the body gK is a solution too, with the curve gQ(s)g^T.

*Observation (d = 3).* Let Q₀(s), Q₁(s) have the same determinants, and let Q_t(s), 0 ≤ t ≤ 1, be the geodesic between them in the space of positive definite matrices (a hyperbolic plane ℍ² for each s). Then |K_t| is constant, and |ΠK_t| was a convex function of t in all of 141 random tests; for the special geodesics that dilate the eccentricities with respect to one point also in 165 of 165.
*What it would give.* Let K be a solution as above and Q₁ = gQg^T. Then |ΠK_t| is convex, equal at both ends, with derivative 0 at both ends (the first variation of |ΠK| at a solution is a multiple of that of |K|); so it is constant. If the convexity is strict except for curves with t-independent mutual position, then Q(s) is constant up to factors, and K is an ellipsoid. *So the convexity implies: a solution in 𝒦_+^3 whose sections parallel to one plane are affinely equivalent is an ellipsoid.*

*The statement for three points.* With X = (x,p), p = A(s)^{−T}θ, θ ∈ S¹, |ΠK| is a triple integral over (s₁,s₂,s₃) of the means F = E_θ|x₁[p₂,p₃]+x₂[p₃,p₁]+x₃[p₁,p₂]|, where x_i = −ρ′ − ρθ^TA^{−1}A′θ depends on the 1-jet of the curve at s_i. The convexity held already for each F: 176 random tests (with and without the θ-dependent part of x_i), and for constant x_i also under a minimization of F″/F (infimum 0, no negative value).
For constant x_i = a_i we have the following [proved].
(a) F is the mean of twice the area of a triangle with vertices on three concentric ellipses. It is convex if the ellipses are sheared simultaneously in one direction with different speeds (the vertices then move in a fixed direction; the area is |affine|). In the half-plane model with that direction at infinity: F is convex in (x₁,x₂,x₃) for fixed heights.
(b) If only one bracket is present, F = |a₃|E|[p₁,p₂]| is a function Φ(d) of the hyperbolic distance d of the two ellipses, Φ(d) = const·E_φ(e^{d}cos²φ+e^{−d}sin²φ)^{1/2}. Φ is even and convex, so increasing for d ≥ 0, and d is convex along pairs of geodesics; so F is convex. (For two brackets I have no proof.)
(c) If the three geodesics lie on one line (common axes), F is convex: write θ_i = r(u_i)(±e^{−u_i},±e^{u_i}), dφ_i = du_i/cosh 2u_i. The flow becomes v_i = u_i+td_i, and the bracket [p_j,p_k] is ±2r(u_j)r(u_k)S(v_j−v_k) with S = sinh or cosh. The mean over the signs is a mean of terms 𝔑(c₁|S(v₂−v₃)|,c₂|S(v₃−v₁)|,c₃|S(v₁−v₂)|) with c_i ≥ 0 depending on u only and 𝔑(a,b,c) = E|±a±b±c| convex and increasing. So for fixed u it is a convex function of t.
(d) Let u_i(α) = |g_i^Tω_α| (support function of the i-th ellipse), x_i = u_i′/u_i, η_i = |det g_i|/u_i², e_i = (u_i²−s²)_+^{1/2}. Then, up to a constant factor, F = Σ_k∬(e_ie_j/e_k)(1−x_ix_j)ds dα = ½∬[Σ_k(e_ie_j/e_k)(η_i²+η_j²) + Σ_k(s²e_k/(e_ie_j))(x_i−x_j)²]ds dα (|s| < min u_i). For three equal circles and velocities d⃗_i ∈ ℝ² one gets F″ = const·½Σ_{i<j}|d⃗_i−d⃗_j|² with a positive constant.
(e) *Formula for F″.* Let ψ_i be the angle of g_i^Tω_α, w_i = d_i cos 2ψ_i, y_i = −d_i sin 2ψ_i (d_i the speeds), f_k = e_ie_j/e_k, g_k = s²e_k/(e_ie_j), {i,j,k} = {1,2,3}. In the normalization of (d), F″ = ∬(Z+R)ds dα, where
 Z = Σ_{i<j}f_k(η_jy_i−η_iy_j)² + Σ_kg_k[(x_i−x_j)y_k−η_k(w_i−w_j)]² + (s⁴/(e₁e₂e₃))[w₁(x₂−x₃)+w₂(x₃−x₁)+w₃(x₁−x₂)]²
comes from the set {D = 0}, and, up to total derivatives in α, with ξ_i = x_i−x_k, ξ_j = x_j−x_k,
 R = Σ_id_i²[f_kη_j²+f_jη_k²+g_i(x_j−x_k)²] + 2Σ_{i<j}f_k{w_iw_j[η_k²−ξ_iξ_j(1+s²/e_i²+s²/e_j²)] − 3η_iη_jy_iy_j − η_jw_iy_jξ_i(2+s²/e_i²) − η_iw_jy_iξ_j(2+s²/e_j²)}.
(Checked against finite differences of F: ratios 0.990–0.9995.) The rules w_i′ = 2η_iy_i, y_i′ = −2η_iw_i, x_i′ = η_i²−1−x_i², η_i′ = −2x_iη_i give the total derivatives. Adding ∂_αΣ_{i<j}f_k[η_jw_iy_j+η_iw_jy_i+(ξ_i+ξ_j)w_iw_j+½(x_i−x_j)(d_i²−d_j²)] makes the integrand a sum of squares where all x_i agree and all η_i agree, and nearly positive semidefinite nearby (smallest normalized eigenvalue −0.002 at spread 0.1), but not everywhere (−0.7 at spread 1). A better choice of the derivative would prove the convexity for triples with constant x_i.
*Not working:* pointwise convexity for fixed signs (false: values −0.55 of E[sgn D·D″]/E|D|), concavity of F in the squared radii (false), the three-lines theorem for general bilinear forms Σθ_i^TM_{ij}θ_j (the contraction that it needs fails for Σθ_i·Zθ_j, Z a reflection: 1.0325 > 1.0024; for the brackets above no violation was seen in 2400 tests). F is increasing in each of the three hyperbolic distances (53 tests), but not jointly convex in them.
*What is missing for K itself:* the θ-dependent part of x_i, i.e. the motion of the third coordinate of the normals. For curves with common axes the case of constant x_i is (c).

## 11. Proposed sheet text

```latex
\subsection*{Solutions with homothetic parallel sections}
Let $\Pi^2K=cK$ in $\R^d$, $d\ge3$, where $S_K$ has a continuous positive density.

\begin{theorem*}[audit pending]
(i) If the sections of $K$ parallel to one hyperplane are homothetic to each other, then $K$ is an ellipsoid.
(ii) Let $K'$ be a second solution of this kind such that $K$ and $K'$ have the same sections parallel to one hyperplane $H$ up to
translations. Then $K'$ is the image of $K$ under a linear shear that fixes $H$ pointwise. In particular, if all sections of $K$
parallel to $H$ are centrally symmetric, then their centres are collinear.
\end{theorem*}
\noindent\emph{Consequence for $d=3$, if the preprint \cite{Aba26a} is correct.} There is an absolute $n_0$ such that a strictly convex solution
that is not an ellipsoid has at most $n_0$ linear symmetries; and in (i) and (ii) it is enough to know the sections in a thin slab.

\noindent\emph{Main steps.} Let $a$ be a linear form with kernel $H$ and translate the section over height $s$ by $t\tau(s)\in H$, $0\le t\le1$. The area
elements do not change, and the normal vectors $X$ move linearly in the fixed direction $a$. In
\[
|\Pi K_t|=\frac1{d!}\int|\det(X^1_t,\dots,X^d_t)|\,dm^d
\]
each determinant is therefore an affine function of $t$; so $|\Pi K_t|$ is convex, while $|K_t|$ is constant. At a solution the first
variation of $|\Pi K|$ is a multiple of that of $|K|$, hence zero. If both ends of the path are solutions, $|\Pi K_t|$ is constant, no determinant
changes its sign, and this forces $\tau$ to be linear: (ii). For (i) compare $K$ with its image under $-1$ on $H$: the centres are
collinear, and after a shear $K_s=\varrho(s)C$. The normalized sections near the highest point tend to Dupin's indicatrix; so $C$ is an
ellipsoid, and $K$ is, up to a linear map, a body of revolution. For these $|\Pi K|$ is convex and $|K|^{d-1}$ is concave as a function of the
slope of the meridian in a mass coordinate, both homogeneous of degree one; so the ellipsoids are the only critical points
(another proof of results in \cite{MS26,Aba26a}). The symmetry bound follows by compactness.

\noindent\emph{Open.} If the parallel sections are only affinely equivalent, they are ellipses. In $\R^3$ the volume of $\Pi K$ then seems to be convex
along pointwise geodesics in the space of ellipses of given area (no exception in about 300 tests); this would give the same conclusion.
\emph{A reduction.} Let $F$ be a $GL(3)$-invariant functional with $F(\Pi L)\ge F(L)$. Then every solution in $\R^3$ at which
$|\Pi K|/|K|^2$ is nondegenerate is a critical point of $F$. For $F(L)=|L|\,|L^\circ|$ these are the ellipsoids; the inequality held for all
1512 random zonotopes that were tested.
```
