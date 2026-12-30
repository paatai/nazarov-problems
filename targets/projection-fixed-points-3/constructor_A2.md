Curated by Paata Ivanisvili

# N108, second part (constructor A): reduction of the classification in ℝ³ to one non-strict inequality for finitely many vectors

**Folder:** `targets/projection-fixed-points-3/`. **First part (frozen):** `constructor_A.md`. **Times (Pacific, 29 December 2026):** started 14:55; this version 17:52.

**Status: OBSTRUCTION, with proved reductions and proved identities.** The classification in ℝ³ is *not* proved here. New compared with the first part:
1. A *non-strict* sharp inequality for finitely many vectors (𝔚) would be enough, up to one degenerate position (Theorem R). It is a strengthening of Petty's inequality in ℝ³ with equality for ellipsoids *and* for all prisms. No violation in 2780 tests with exact finite sums. The point is that the equality case comes for free: it leads to a second-order equation for K that is solved by the index of a line field and the Alexandrov–Fenchel inequality.
2. Three further quantities (P along "add an ellipsoid", the least isoperimetric ratio 𝔰, a product 𝔱) are monotone in all tests, and strict monotonicity of any one of them finishes the problem (Section 3).
3. Exact reformulations of the equation (Section 4): K is a solution iff K is homothetic to the mean of its sections parallel to its facets; iff the cone-volume measure has constant potential for an explicit kernel. The kernel is then positive definite, which gives pointwise necessary conditions.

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

## 2. Ledger
| Claim | Tag |
|---|---|
| 1, 3, 4, 5 | [proved] (3 as an implication) |
| 2 | [proved] as implications; the last bracket [conditional on Abas 2026] |
| 6 | [proved], with P(K) ≥ P(B) from the preprint on Petty's inequality in ℝ³ (unrefereed) only for the words "ρ ≥ 1" |
| (N), (𝔖), (𝔚), (𝔗) for all bodies | [numerical], Section 5 |
| the case E₁ ≠ E₂ in Claim 3 | open |
| further attempts | [failed], Section 6 |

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
Mean section bodies: P. Goodey, W. Weil, "The determination of convex bodies from the mean of random sections", Math. Proc. Cambridge Philos. Soc. 112 (1992) (mean over all planes with the invariant measure; from memory, not reread) — in (2) the planes are weighted with S_L; new as far as we can tell. Positions of least surface area and least mean width: Petty 1961; Giannopoulos–Milman 2000. The functional V(K,·,·) and the Alexandrov–Fenchel inequality: Schneider, *Convex Bodies: The Brunn–Minkowski Theory*, Ch. 7. (𝔚), (𝔖), (𝔗), (N): not found in the literature; Petty's inequality in ℝ³ is the preprint DOI 10.5281/zenodo.21828435. Theorem R, Claims 1, 5, 6: new as far as we can tell.

## 8. What an auditor should attack
1. Claim 3: that Φ(K) = 0 for *every* solution (Lemma: 𝔴(Π²K) = 𝔴(K)), and that K may be perturbed in all directions within zonoids. 2. The index argument uses only continuity of D²h_K. 3. The constants in Claim 5: for the ball a = π sin∠ and P = 3·π·(π/4); for the cube a ∈ {0,4} and P = 3·(2/3)·4 = 8. 4. Whether (𝔚) could fail for zonotopes with many generators; a single counterexample would end this route in the present form.
