Curated by Paata Ivanisvili

# N108. Fixed points of the projection body operator: solutions of positive curvature stay away from the cube, compactness, and an entropy reduction

**Problem:** N108 (all convex bodies K in ℝ^d, d ≥ 3, with Π²K = cK). **Role:** constructor A. **Folder:** `targets/projection-fixed-points-3/`.
**Times (Pacific, 29 December 2026):** started 08:45; first complete version 13:07; this version (Theorem A, Corollary B, Theorem C added) 14:53; frozen.

**Status: PARTIAL.** The classification is *not* proved here. Proved are:

1. *Theorem A (every d ≥ 3).* Solutions with a continuous positive curvature density stay at a fixed Banach–Mazur distance from the cube; in ℝ³ they stay at a fixed distance from every prism. This answers the question that the sheet lists as open ("We do not know whether real-analytic solutions can be close to a cube of dimension at least 3"; "Whether strictly convex solutions can be close to a parallelepiped is left open here").
2. *Corollary B, conditional on the preprint of Abas.* The solutions close to a cube are the products of segments and planar bodies, and in every dimension the solutions outside the expected list (linear images of products of segments, planar symmetric bodies and balls) form a compact set modulo linear maps. In ℝ³: the strictly convex solutions form a compact set, and |ΠK|/|K|² is bounded away from 8 on it.
3. *Theorem C, the tool.* An exact entropy identity for a random simplex, valid for every density and every d; it turns "Π²K = cK" into a balance of two nonnegative informations against a geometric term.
4. *Claims 1–6.* A reduction of the whole classification to one explicit entropy inequality S(ΠK) ≤ S(K) (not proved; about 1700 numerical tests without a violation), its second variation, an information form for d = 3, necessary conditions for solutions, an extreme case.

Not claimed: that a solution of positive curvature is an ellipsoid; any statement on solutions without a density, except through Abas.

---

## 1. Claims

**Notation.** All bodies are origin-symmetric convex bodies in ℝ^d (a solution of Π²K = cK + v is a translate of a symmetric one, since projection bodies are symmetric). h_K support function, S_K surface area measure, |K| volume, V̄_K = h_K dS_K/(d|K|) normalized cone-volume measure on S^{d−1}, K° polar body, B unit ball. 𝒦_+ = 𝒦_+^d is the class of bodies with S_K = f_K dx, f_K continuous and positive on S^{d−1}. If K ∈ 𝒦_+ then ΠK ∈ 𝒦_+ (Section 4.1). A *solution* is a body K with Π²K = cK for some c > 0. A *prism* is a linear image of C×[−1,1], C = −C ⊂ ℝ² a convex body; parallelepipeds are prisms. Distances are Banach–Mazur distances.

**Theorem A.** Let d ≥ 3. There is ε_d > 0 such that every solution K ∈ 𝒦_+^d has distance at least 1+ε_d from the cube [−1,1]^d. For d = 3, ε₃ can be chosen such that every solution K ∈ 𝒦_+^3 has distance at least 1+ε₃ from every prism.

**Corollary B** [conditional on Abas 2026: a solution in ℝ^d, d ≥ 3, is a linear image of a product of two solutions of lower dimension, or it is real-analytic with positive curvature]. Let 𝓛_d be the set of all linear images of products of centred segments, symmetric planar convex bodies and balls in ℝ^d.
(a) Every solution in ℝ^d that is sufficiently close to the cube [−1,1]^d is a linear image of a product of centred segments and symmetric planar bodies. Every solution in ℝ³ that is sufficiently close to some prism (uniformly in the prism) is a prism.
(b) In ℝ³ the strictly convex solutions form a compact set modulo linear maps, and sup |ΠK|/|K|² < 8 over this set.
(c) For every d ≥ 3 the solutions that are not in 𝓛_d, if there are any, form a compact set modulo linear maps. (For d ≥ 4 this also uses the theorem of the sheet on solutions close to a direct sum, eleventh pass, and the second preprint of Abas on solutions close to an ellipsoid.)

**Theorem C.** Let N = f dx, f a continuous positive even function on S^{d−1}, d ≥ 3. Let (X₁,…,X_d) be a random simplex with density proportional to |det(X₁,…,X_d)| f(X₁)⋯f(X_d), and let a_i be the unit normal of the span of the X_j, j ≠ i. Let h denote differential entropy on S^{d−1}.
(i) *(identity)*

  h(a₁) − h(X₁) = 𝓘(N) + E log|det(a₁,…,a_d)| − E log|det(X₁,…,X_d)|, 𝓘(N) = Σ_{m=0}^{d−3} E I₁(N_{T_m}) ≥ 0,

where I₁(N) = I(X₁∨X₂ ; a₁ | X₁) is a conditional mutual information and N_{T_m} is the image of N in the quotient by the last m vertices (Section 3.1). If K ∈ 𝒦_+ is a solution, then the left sides for N = S_K and N = S_{ΠK} add up to 0.
(ii) *(entropy gap near the cube)* Let N_j be such measures that converge weakly to Σ_i w_i(δ_{e_i}+δ_{−e_i}), w_i > 0, and that are centred in the sense of (3.8). Then h(a₁) > h(X₁) for all large j.

The remaining claims concern the global question.

For K ∈ 𝒦_+ put S(K) = ∫ log( f_K h_K^{d+1} ) dV̄_K − 2 log|K|. S is invariant under GL(d), and S(K) ≥ S(B) with equality exactly for ellipsoids (Section 4.2). (S is, up to normalization, the limit p → 0 of the L_p affine surface area.)

**Claim 1 (reduction, every d ≥ 3).** Suppose

  (H_d) S(ΠK) ≤ S(K) for all K ∈ 𝒦_+^d, with equality only if K is an ellipsoid.

Then every solution K ∈ 𝒦_+^d is an ellipsoid. If (H_j) holds for all 3 ≤ j ≤ d, then [conditional on Abas 2026] the solutions in ℝ^d are, up to translation, exactly the bodies in 𝓛_d. In particular [conditional on (H_3) and on Abas 2026] a strictly convex solution in ℝ³ is an ellipsoid.
It is enough to know (H_d) for solutions K.

**Claim 2 (second variation, every d ≥ 3).** Let ψ ∈ C^∞(S^{d−1}) be even with mean zero, ψ = Σ_{l ≥ 2 even} ψ_l its expansion in spherical harmonics, λ_l = l(l+d−2), and h_{K_t} = 1 + tψ. Let r_l be the eigenvalue of the normalized Funk transform on degree l and μ_l = (d−1) r_l; then μ_2 = −1 and |μ_l| < 1 for l ≥ 4. As t → 0, with the L²-norm for the uniform probability measure,

  S(K_t) − S(B) = ½ t² Σ_l (λ_l − d)(λ_l − 2d) ‖ψ_l‖² + O(t³),
  S(ΠK_t) − S(B) = ½ t² Σ_l (λ_l − d)(λ_l − 2d) μ_l² ‖ψ_l‖² + O(t³).

So the second variation of S(K) − S(ΠK) at the ball is ½ Σ_{l≥4} (λ_l−d)(λ_l−2d)(1−μ_l²)‖ψ_l‖² ≥ 0, and it vanishes only for ψ = ψ_2, the direction of ellipsoids.

**Claim 3 (d = 3, information form).** Let f > 0 be an even continuous function on S², L = Z(f) the body with h_L(n) = ½∫|n·x| f(x) dx. Put k = h_L, g = f_L, ĥ = h_{ΠL}, and let m, m′ be the probability measures with densities f ĥ/(3|L|) and g k/(3|L|). Define

  R(f) = ∫ log(f ĥ⁴) dm − ∫ log(g k⁴) dm′ − log(|ΠL|/|L|).

(a) If K ∈ 𝒦_+^3, Π²K = cK and f = f_K, then R(f_K) = S(K) − S(ΠK) and R(f_{ΠK}) = −R(f_K). So "R(f) ≥ 0 for all f, with equality only for f(x) = |Ax|^{−4}" also implies that all solutions in 𝒦_+^3 are ellipsoids.
(b) Let P₁ be the law of the random triangle (X,Y,Z) of Theorem C for f, and P₂ the law of the triangle whose three sides (a,b,c) (as points of the dual plane) have density proportional to |det(a,b,c)| g(a)g(b)g(c). Then

  R(f) = 4·I(X∨Y ; Y∨Z | X) − D(P₁‖P₂),

where I is computed under P₁ and D is the relative entropy.
(c) For f = 1 + tφ, φ an even harmonic of degree l ≥ 2 with ‖φ‖ = 1: R(f) = ½t²(1−4r_l²)(1 + 6r_lκ_l − 4κ_l²) + O(t³), κ_l = −2r_l/((l−1)(l+2)); this is 0 for l = 2 and positive for l ≥ 4.

**Claim 4 (necessary conditions for solutions, d = 3).** Let K ∈ 𝒦_+^3 with Π²K = cK, L = ΠK.
(a) For every centred ellipsoid E, with Π²E = c_E E,

  ∫ log(f_K/f_E) dV̄_E ≤ ⅔ log(c/c_E) ≤ 2 ∫ log(h_K/h_E) dV̄_E ,

and both inequalities are strict unless K is a dilate of E.
(b) For every centred ellipsoid E,

  D(𝒪^K‖𝒪^E) = log( P(K)/P(E) ) + ∫ D(β_a^K‖β_a^E) dV̄_L(a) + ∫ D(β_x^L‖β_x^{ΠE}) dV̄_K(x),

where P(K) = |ΠK|/|K|², 𝒪^K is the probability measure on S²×S² with density f_K(x)|x·a| f_{ΠK}(a)/(6|ΠK|), and β_a^K is the probability measure on (S²∩a^⊥)² with density |y×y′|² f_K(y)f_K(y′)/(2f_{ΠK}(a)).
(c) For a probability density p on the unit circle of a plane let w(p) = sup_M { log|M| − 2∫ p log h_M }, M running over the symmetric planar convex bodies, and for f as in Claim 3 let p_a be the density f(y) y^T Σ_a^{−1} y /2 on S²∩a^⊥, Σ_a = ∫_{S²∩a^⊥} f(y) y y^T dy, and

  Y(f) = ∫ log(f ĥ²) dm − ∫ log(g k³) dm′ − ∫ w(p_a) dm′(a).

Then Y(f_K) + Y(f_L) ≤ 0. So "Y(f) ≥ 0 for all f, with equality only for f = |Ax|^{−4}" is another sufficient condition; it is stronger than what is needed, but it only involves planar bodies.

**Claim 5 (atoms, d = 3).** Let R′(f) = 2∫log f dm + 4∫log ĥ dm − ∫log f_{ΠL} dm − ∫log(g k⁴) dm′ (so R′ ≥ R, and R′ = R for solutions). Let x_1,…,x_n ∈ S² be in general position (n ≥ 3, no three in a plane through 0), w_i > 0, μ_i probability densities on x_i^⊥ ≅ ℝ² with finite entropy and finite marginal entropies. The leading term, as ε → 0, of R′ for densities that consist of bumps w_i ε^{−2} μ_i(·/ε) at ±x_i is the functional R′_at(x,w,μ) of formula (4.12). Statement: R′_at(x,w,μ) ≥ 0 always. (The inequality is proved; the identification of the leading term is a formal computation, checked numerically.)

**Claim 6 (short proof of a known local theorem).** There is an absolute ε₀ > 0 such that, if K ∈ 𝒦_+^3 is a solution and (1−ε₀) f_E ≤ f_K ≤ f_E for some centred ellipsoid E, then K is an ellipsoid.

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Theorem A | [proved] |
| Theorem C (i), (ii) | [proved] |
| Corollary B (a), (b) | [conditional on Abas 2026] |
| Corollary B (c) | [conditional on Abas 2026]; for d ≥ 4 also on the second preprint of Abas and on the sheet's theorem on direct sums |
| 1, first part | [proved] as an implication; the conclusion is [conditional on (H_d)], which is open |
| 1, full list of solutions; strictly convex solutions in ℝ³ | [conditional on (H_j), 3 ≤ j ≤ d, and on Abas 2026] |
| 2 | [proved] |
| 3(a),(b),(c) | [proved] |
| 4(a),(b),(c) | [proved] |
| 5, inequality R′_at ≥ 0 | [proved]; that R′_at is the leading term of R′: [formal, numerically checked] |
| 6 | [proved]; the statement is known (Saroglou–Zvavitch 2017, Ivaki 2018, Abas 2026), only the proof is new |
| (H_3), R ≥ 0, Y ≥ 0 for general bodies; (H_d) for bodies of revolution, 3 ≤ d ≤ 8; monotonicity under the noise flow (Section 5) | [numerical], Section 7 |
| monotone path in the proof of Petty's inequality; eleven further ideas | [failed], Section 6 |

## 3. Proof of Theorem A, Corollary B and Theorem C

*Idea.* For a solution, the entropy difference h(a₁) − h(X₁) changes its sign when K is replaced by ΠK. By the identity it is a mutual information plus a geometric term that vanishes for the simplices of a cube. Near a cube, let 𝓐 be the mean deviation of the measure from the axes. If the defects of the measure are spread over two coordinate directions, the information is ≫ 𝓐 and beats the geometric term, which is O(𝓐). If they are concentrated along coordinate planes, the geometric term is o(𝓐), and an elementary argument (two observers cannot see the same heights, Proposition 3.3) shows that the information is ≥ c𝓐. So h(a₁) > h(X₁) for K and also for ΠK, a contradiction. Prisms with a singular measure escape only because all "heights" are zero.

### 3.1. Conventions
S = S^{d−1}, dx its surface measure. All measures and densities on S are even; a point of S also stands for the line through it, and signs play no role (normals of hyperplanes are taken with a random sign). X∨Y∨… is the linear span, and |v₁∧…∧v_s| the s-dimensional volume of the parallelepiped spanned by v₁,…,v_s. h(V) is the differential entropy of a random point V of a unit sphere with respect to the surface measure of this sphere, h(V|W) the conditional one; if X is given, X∨Y is represented by the unit vector of (X∨Y)∩X^⊥. TV(p,q) = sup_A |p(A)−q(A)|.

*Random simplices.* For a finite even measure N on S with a density f and with N₁ := ∫|det(X₁,…,X_d)| dN^d > 0, let P(N) be the law of (X₁,…,X_d) with density |det(X₁,…,X_d)|∏f(X_i)/N₁. Let a_i be the unit normal of ∨_{j≠i}X_j. A linear bijection M acts by M·N := image of |Mx| dN(x) under x ↦ Mx/|Mx|; if (X_i) has the law P(N), then (MX_i/|MX_i|) has the law P(M·N).

*Quotients.* Let T = (y₁,…,y_m), m ≤ d−2, be linearly independent unit vectors, E_T = {y₁,…,y_m}^⊥, P_T the orthogonal projection to E_T, and N_T := P_T·N, a measure with a density on the unit sphere of E_T. As |det(X₁,…,X_{d−m},y₁,…,y_m)| = |y₁∧…∧y_m|·|det_{E_T}(P_TX₁,…,P_TX_{d−m})|:

(Q) *under P(N), given (X_{d−m+1},…,X_d) = T, the points P_TX_i/|P_TX_i|, i ≤ d−m, have the law P(N_T), and a₁ ∈ E_T is the facet opposite to the first of them.*

Put I₁(N) := I(X₁∨X₂ ; a₁ | X₁) under P(N), and A(N) := h(a₁) − h(X₁). For d = 3, a₁ is the line X₂∨X₃. I₁ depends only on the projective configuration, so I₁(M·N) = I₁(N).

### 3.2. The identity (Theorem C(i))
Let f be continuous and positive. Then all densities below are continuous and positive on compact spaces, or log|det| is integrated, and all entropies are finite.

*One step.* For every dimension d ≥ 3,

 A(N) = I₁(N) + E log( |X₁·a₁| / |X₁∧X₂|^{d−1} ) + E A(N_{X_d}). (3.1)

Indeed, ∏_{i≥2}dX_i = |X₂∧…∧X_d| da ∏_{i≥2}dσ_a(X_i) (a over a half sphere, σ_a the surface measure of S∩a^⊥), and |det| = |X₁·a₁||X₂∧…∧X_d|. So, given a₁, the vertex X₁ is independent of (X₂,…,X_d). For given X₁ and a₁, the map that sends x₂ ∈ S∩a₁^⊥ to its direction seen from X₁ is the normalization of a linear map of determinant |X₁·a₁|; its Jacobian is |X₁·a₁|/|X₁∧x₂|^{d−1}. Hence h(X₁∨X₂|X₁,a₁) = h(X₂|a₁) + E log(|X₁·a₁|/|X₁∧X₂|^{d−1}), that is
 I₁(N) = h(X₁∨X₂|X₁) − h(X₂|a₁) − E log(|X₁·a₁|/|X₁∧X₂|^{d−1}).
On the flags {x·a = 0} the measures dx dσ_x(a) and da dσ_a(x) agree, so h(X₂|a₁) + h(a₁) = h(a₁|X₂) + h(X₂); also h(X₂) = h(X₁). So A(N) = h(a₁|X₂) − h(X₂|a₁) = I₁(N) + E log(…) + h(a₁|X₂) − h(X₁∨X₂|X₁). As P(N) is symmetric in the vertices, the last difference is h(a₁|X_d) − h(X₁∨X_d|X_d), and this is E A(N_{X_d}) by (Q).

*Iteration.* In dimension 2, a₁ is X₂ turned by a right angle, so A = 0. With T_m = (X_{d−m+1},…,X_d) we get A(N) = Σ_{m=0}^{d−3}E I₁(N_{T_m}) + G, where G is the sum of the geometric terms. Let w_s = E log|X₁∧…∧X_s|, w₀ = w₁ = 0; by symmetry any s vertices give the same value. In E_{T_m} the quantity |X₁·a₁| becomes dist(X₁,X₂∨…∨X_d)/dist(X₁,∨T_m), and |X₁∧X₂| becomes |X₁∧X₂∧T_m||T_m|/(|X₁∧T_m||X₂∧T_m|). So
 G = Σ_{m=0}^{d−3} [ (w_d−w_{d−1}) − (w_{m+1}−w_m) − (d−m−1)(w_{m+2}−2w_{m+1}+w_m) ] = (d−2)w_d − d·w_{d−1}
(summation by parts). The matrix with the rows a_i is the matrix of cofactors of (X₁,…,X_d) with normalized rows; so |det(a₁,…,a_d)| = |det(X₁,…,X_d)|^{d−1}/∏_i|∧_{j≠i}X_j|, and E log|det(a)| − E log|det(X)| = (d−2)w_d − d·w_{d−1} = G. ∎

We write r(X₁,…,X_d) := |det(a₁,…,a_d)|/|det(X₁,…,X_d)| = |det(X₁,…,X_d)|^{d−2}/∏_i|∧_{j≠i}X_j|; so A(N) = 𝓘(N) + E log r. (3.2)

*Solutions.* Let K ∈ 𝒦_+ be a solution, Π²K = cK, L = ΠK, so |L| = c|K| (Section 4.1). For N = S_K the vertex X₁ has the density f_K h_{Π²K}/(d|L|), i.e. the law V̄_K, and a₁ has the density f_Lh_L/(d|L|), i.e. the law V̄_L. (Reason: ∫|x·a|f_L(a)da = 2h_{ΠL}(x), ∫|x·a|f_K(x)dx = 2h_L(a), and the density of (X₁,a₁) is proportional to f_K(x)|x·a|f_L(a).) L is a solution too, ΠL = cK, so for N = S_L the vertex has the law V̄_L and the facet the law V̄_{cK} = V̄_K. Hence

 A(S_K) + A(S_{ΠK}) = 0. (3.3)

### 3.3. Comparison of heights
In this subsection d = 3 and N is a finite even measure on S² with a density f (not necessarily continuous). (X₁,X₂,X₃) has the law P(N); lines of the projective plane are written a = X₂∨X₃ etc. We use:

(F1) Given a = X₂∨X₃, X₁ is independent of (X₂,X₃), whose law β_a on (S²∩a)² has a density proportional to |y×y′|²f(y)f(y′). Let p_a be its marginal. So I₁(N) = E D( (X₁∨·)_*p_a ‖ κ_{X₁} ), κ_x the law of X₁∨X₂ given X₁ = x.
(F2) The law of a given X₁ = x, called opp_x, has a density proportional to |x·a|g(a), g(a) = ½∮∮|y×y′|²f(y)f(y′).
(F3) Given X₃ = z and the lines a = X₂∨z, b = X₁∨z, the points X₁ and X₂ are independent, with densities proportional to f(x)|x×z|² on b and on a. (Polar coordinates around z.)

**Lemma 3.2.** Let q be a probability measure on ℝ, Y a random variable, t₁,t₂ measurable functions with t₂(Y) − t₁(Y) ≥ δ > 0 always, and TV(q, law of t_i(Y)) ≤ η for i = 1,2. Then q((s−δ,s]) ≤ 2η for all s.
*Proof.* q((−∞,s]) ≤ P(t₂(Y) ≤ s) + η ≤ P(t₁(Y) ≤ s−δ) + η ≤ q((−∞,s−δ]) + 2η. ∎

In the affine chart x₁ = 1 write u = x₂/x₁, v = x₃/x₁. Let C₀ ≥ 1, 0 < ρ₁ ≤ 1/(20C₀), ϵ > 0, and
 𝒵 = {|x₁|,|x₂| ≤ ϵ|x₃|}, 𝒴 = {|x₁| ≤ ρ₁|x₂|, |x₃| ≤ ϵ|x₂|}, 𝒰,𝒬 ⊂ {|u| ≤ C₀, |v| ≤ ϵ} Borel sets.
For 𝒲 ⊂ S² let [𝒲] be the set of lines that meet 𝒲 and 𝒵. The side a = X₂∨X₃ of a triangle is called *𝒲-proper* if one of X₂,X₃ lies in 𝒲 and the other one in 𝒵.

**Proposition 3.3.** Let N_j be measures as above, ϵ_j → 0, C₀ and ρ₁ fixed, 𝒰_j,𝒬_j as above and τ_j = P(X₁∈𝒰, X₂∈𝒬, X₃∈𝒵) > 0. The following conditions cannot hold together:
(A1) I₁(N_j) = o(τ_j);
(A2) P(X₂∈𝒴, X₃∈𝒵 | X₁ = x) ≥ c₁ > 0 for all x ∈ 𝒰∪𝒬 and all j;
(A3) P(a∈[𝒴], a not 𝒴-proper | X₁ = x) → 0 uniformly for x ∈ 𝒰∪𝒬;
(A4) P(X₁∈𝒰, a∈[𝒬], a not 𝒬-proper) = o(τ_j) and P(X₁∈𝒬, a∈[𝒰], a not 𝒰-proper) = o(τ_j).

*Proof.* Suppose that they hold. Let (X,Q,Z) have the law of (X₁,X₂,X₃) given X₁∈𝒰, X₂∈𝒬, X₃∈𝒵, and put a = Q∨Z, b = X∨Z. By (F3), given (Z,a,b), X and Q are independent with densities proportional to f(x)|x×Z|² on b∩𝒰 and f(q)|q×Z|² on a∩𝒬. Let X′,Q′ be further independent copies of X,Q given (Z,a,b). The triples (X,Q,Z), (X′,Q,Z), (X,Q′,Z) have the same law. Put D_b = v(X′)−v(X), D_a = v(Q′)−v(Q); they are ≠ 0 almost surely, because N_j has a density. "W.h.p." means: with probability 1−o(1). We show

 P( |D_a| ≤ 4|D_b| ) → 0. (3.4)

All assumptions are symmetric in (X,𝒰,b) and (Q,𝒬,a); so also P(|D_b| ≤ 4|D_a|) → 0. But one of the two events always occurs. This is the contradiction.

*Step 1 (a common reference line).* For x ∈ 𝒰 let ℬ_x be the law of the side a given X₁ = x, X₂∈𝒴, X₃∈𝒵. By (A2), ℬ_x ≤ c₁^{−1}opp_x. Let b′ be a random line which, given everything else, has the law ℬ_X. Put e(x,a) = D((x∨·)_*p_a‖κ_x). The law of (X,a) is ≤ τ^{−1} times the law of (X₁,X₂∨X₃), so E e(X,a) ≤ I₁/τ → 0, and E e(X,b′) ≤ I₁/(c₁τ) → 0. By Pinsker's inequality, w.h.p.
 TV( (X∨·)_*p_a , (X∨·)_*p_{b′} ) ≤ η, (3.5)
with some η = η_j → 0. The same holds for X′ instead of X, *with the same b′*: for x,x′ ∈ 𝒰 written as (1,u,v) and b′ = y∨z, y = (y₁,1,y₃) ∈ 𝒴, z = (z₁,z₂,1) ∈ 𝒵, one has |det(x,y,z)| = |1−uy₁| + O(ϵ) ∈ [0.9,1.1]; by (F2) the density of ℬ_x with respect to ℬ_{x′} is at most (1.1/0.9)² < 2, so a statement that holds w.h.p. for b′ ~ ℬ_{X′} also holds w.h.p. for b′ ~ ℬ_X.
Moreover w.h.p.
 p_a(𝒬), p_a(𝒵) ∈ [½−η,½+η], p_{b′}(𝒴), p_{b′}(𝒵) ∈ [½−η,½+η], (3.6)
if η → 0 slowly enough. For let bad(a) be the β_a-probability that a is not 𝒬-proper. The law of (X,a) has the density τ^{−1}1{x∈𝒰}β_a(𝒬×𝒵) with respect to the law of (X₁,X₂∨X₃), and β_a(𝒬×𝒵) = 0 for a ∉ [𝒬]. So E bad(a) ≤ τ^{−1}P(X₁∈𝒰, a∈[𝒬], a not 𝒬-proper) → 0 by (A4). In the same way (A3) and ℬ_x ≤ c₁^{−1}opp_x give the statement for b′. As β_a is symmetric and 𝒬∩𝒵 = ∅ = 𝒴∩𝒵, (3.6) follows.

*Step 2 (separating the two halves).* For x = (1,u,v) ∈ 𝒰 and z ∈ 𝒵 the line x∨z does not meet 𝒴 when ϵ is small: a point (s+tz₁, su+tz₂, sv+t) in 𝒴 would satisfy |sv+t| ≤ ϵ|su+tz₂|, hence |t| ≤ 2ϵ(1+C₀)|s|, and then |x₁| ≥ (1−O(ϵ))|s| while ρ₁|x₂| ≤ (1/20+O(ϵ))|s|. Restrict the two measures in (3.5) to the set of the lines through X that meet 𝒴. The part of p_{b′} on 𝒵 and the part of p_a on 𝒵 give nothing; the part of p_{b′} on 𝒴 is kept; by (3.5), (3.6) the mass is ½+O(η), so almost all of the part of p_a on 𝒬 is kept. Hence w.h.p. TV( (X∨·)_*p_a(·|𝒬), (X∨·)_*p_{b′}(·|𝒴) ) ≤ Cη. The map ℓ ↦ ℓ∩a is injective on the lines through X ∉ a. So, if q denotes the law of v under p_a(·|𝒬), and Y has the law p_{b′}(·|𝒴), then w.h.p.
 TV( q , law of t(Y,X) ) ≤ Cη and TV( q , law of t(Y,X′) ) ≤ Cη, t(y,x) := v( (x∨y)∩a ). (3.7)

*Step 3 (the heights are shifted).* The lines a and b contain a point of {|u| ≤ C₀,|v| ≤ ϵ} and a point of 𝒵; so a is given by u = α+κv and b by u = α′+κ′v, with κ,κ′ = O(ϵ), |α|,|α′| ≤ C₀+O(ϵ²). For y = (y₁,1,y₃) ∈ 𝒴 and x = (1,u,v) the line x∨y has the slope dv/du = σ = (y₃−vy₁)/(1−uy₁), |σ| = O(ϵ), and intersecting with a gives
 t(y,x) = [ v + σ(α−u) ]/(1−σκ).
Let x move on b between X and X′; then |u| ≤ C₀, |v| ≤ ϵ, du/dv = κ′, and dσ/dv = −y₁/(1−uy₁) + O(ϵ), |dσ/dv·(α−u)| ≤ 2C₀ρ₁·(20/19)+O(ϵ) ≤ 0.11 for large j. So dt/dv ≥ ½, i.e. t(Y,X′)−t(Y,X) has the sign of D_b and modulus ≥ ½|D_b|, for every value of Y. By Lemma 3.2 and (3.7), w.h.p. q gives mass at most 2Cη to every half-open interval of length ½|D_b|, and at most 17·2Cη to every interval of length 8|D_b|.
Given (Z,a), the point Q has a density proportional to f(q)|q×Z|²1_𝒬 on a, while p_a(·|𝒬) has a density proportional to f(q)1_𝒬(q)∮_af(y)|q×y|²dy. For q ∈ 𝒬 and y ∈ 𝒵, |q×y|² = 1−O(ϵ²), and by (3.6) the pairs in 𝒬×(a∖𝒵) carry only the fraction O(η) of β_a. So the law of v(Q) given (Z,a) is at distance O(ϵ²+η) from q. As Q′ is independent of (Q,X,X′) given (Z,a,b),
 P( |v(Q′)−v(Q)| ≤ 4|D_b| | Z,a,b,X,X′,Q ) ≤ 34Cη + O(ϵ²+η) w.h.p.
This is (3.4). ∎

### 3.4. Prisms whose base is not a parallelogram (d = 3)
Let K_j ∈ 𝒦_+^3 be solutions that converge, after linear maps, to C×[−1,1], where C is not a parallelogram. We derive a contradiction. N_j := S_{K_j} converges weakly to S_{C×[−1,1]} = ν + |C|(δ_{e₃}+δ_{−e₃}), ν a measure on the great circle 𝔼 = S²∩e₃^⊥. The support of ν contains three different pairs ±x; by a linear map of the plane of C they are ±e₁, ±e₂, ±(e₁+e₂)/√2. The function F = |det||log r| is continuous on (S²)³ if it is put 0 for det = 0 (here r = |det|/(|X₁×X₂||X₂×X₃||X₃×X₁|) and all factors are ≥ |det|). It vanishes on (supp(ν+δ_{±e₃}))³: a triple with det ≠ 0 consists of ±e₃ and two points of 𝔼, and then r = 1. So E|log r| → 0 for N_j; the same holds for S_{ΠK_j}, since Π(C×[−1,1]) is a prism over 𝔼. By (3.2) and (3.3), I₁(S_{K_j}) + I₁(S_{ΠK_j}) → 0.
Apply Proposition 3.3 to N_j with C₀ = 2, 𝒰 = {|u| ≤ ρ₂,|v| ≤ ϵ_j}, 𝒬 = {|u−1| ≤ ρ₂,|v| ≤ ϵ_j}. Choose ρ₁ ∈ (1/80,1/40), ρ₂ ∈ (1/20,1/10) such that the boundaries |x₁| = ρ₁|x₂|, |x₂| = ρ₂|x₁|, |x₂−x₁| = ρ₂|x₁| are ν-null, and ϵ_j → 0 so slowly that N_j gives mass o(1) to the complement of the (ϵ_j/10)-neighbourhood of 𝔼∪{±e₃}. Then τ_j ≥ c > 0 and (A2) hold because e₁, e₂, (e₁+e₂)/√2 ∈ supp ν. (A1) holds. For (A3), (A4): given X₁ = x ∈ 𝒰∪𝒬, the density of (X₂,X₃) with respect to N_j² is at most C|det(x,·,·)|; so with conditional probability 1−o(1) one of X₂,X₃ lies in 𝒵 and the other one, y, within ϵ_j/10 of 𝔼 (if both are near 𝔼, or both near ±e₃, then |det| = O(ϵ_j)). If a = X₂∨X₃ meets 𝒴 and 𝒵, then |y₁| ≤ (ρ₁+Cϵ_j)|y₂|; so a is 𝒴-proper unless y lies in a neighbourhood of width O(ϵ_j) of the boundary |x₁| = ρ₁|x₂|, and the mass of this neighbourhood tends to 0. The same argument applies to [𝒬] and [𝒰]. So all conditions hold, a contradiction. ∎

### 3.5. Measures close to a cube: notation
d ≥ 3; N = N_j → N_∞ := Σ_{i=1}^d w_i(δ_{e_i}+δ_{−e_i}) weakly, w_i > 0, N_j has a density. C, c are positive constants that depend only on d, on the w_i and on constants named in the statements; o(1) refers to j → ∞. For 0 < r < ½ the *cap* U_i(r) consists of the points x = ±(e_i+ξ)/|e_i+ξ|, ξ = ξ(x) ∈ e_i^⊥, |ξ_k| ≤ r for all k ≠ i; O(r) = S∖∪_iU_i(r). Fix a small r_* = r_*(d) > 0.
- d(x) = distance of x to {±e₁,…,±e_d}, 𝓐 = ∫d dN → 0.
- μ(x) = the third largest of the numbers |x₁|,…,|x_d|. It vanishes exactly on the coordinate planes e_i∨e_k.
- For x,y in the same cap Δ = Δ(x,y) = ξ(y)−ξ(x); Δ_{(2)} is the second largest of the numbers |Δ_k|.
- θ = ∫μ dN + Σ_i∬_{U_i(3r_*)²}Δ_{(2)} dN dN; ω(t) = t log(e+1/t), which is increasing, concave, and ω(Ct) ≤ Cω(t) for C ≥ 1.

N_j is called *centred* if there are β_j → 0 such that for all i ≠ k and s = ±1
 N_j{ x∈U_i(r_*) : s·ξ_k(x) ≤ β_j𝓐_j } ≥ 0.4·N_j(U_i(r_*)). (3.8)

Elementary facts: for x ∈ U_i(3r_*), d(x) ≍ |ξ| and μ(x) ≍ second largest |ξ_k|; |x∧y| ≤ C|Δ| ≤ C(|ξ(x)|+|ξ(y)|) for x,y in one cap; N(O(r_*)) ≤ C𝓐, N{x∈∪U_i(r_*): |ξ| ≥ s} ≤ C𝓐/s; θ ≤ C𝓐.

### 3.6. Upper bound for the geometric term
**Proposition 3.4.** Under P(N_j): E|log r(X₁,…,X_d)| ≤ C𝓐[ω(θ/𝓐)+o(1)].

*Proof.* Let F = |det||log r|, F = 0 for det = 0. As N₁ converges to a positive number, we estimate ∫F dN^d. General facts: |det| ≤ |∧_{j≠i}X_j| ≤ 1, so F ≤ C|det||log|det||; F has the modulus of continuity Cω on S^d (if 0 ≤ A ≤ C′B are bounded Lipschitz functions, A log B has the modulus Cω: use the mean value theorem where B is large compared with the increment, and |A log B| ≤ Cω(B) elsewhere); and F ≤ Cω(|X₁∧X₂|), as |det| ≤ |X₁∧X₂|. Write U_i = U_i(r_*), O = O(r_*). We sort the simplices by the positions of the vertices.

*(T0) One vertex X^{(i)} in each cap U_i.* log r is a smooth function Φ(ξ^{(1)},…,ξ^{(d)}), as the simplex is close to an orthonormal frame. If only two vertices are not orthogonal to each other, then r = 1 (the dual simplex has the same Gram determinant). So Φ = 0 if all ξ^{(i)} but one vanish and this one has at most one nonzero coordinate. By Taylor's formula |Φ| ≤ CΣ_{i≠l}|ξ^{(i)}||ξ^{(l)}| + CΣ_iΣ_{k≠l}|ξ^{(i)}_kξ^{(i)}_l| ≤ CΣ_{i≠l}|ξ^{(i)}||ξ^{(l)}| + CΣ_iμ(X^{(i)}). The integral is ≤ C𝓐² + C∫μ dN.

*(T1) Two vertices X,Y in one cap U_i, one vertex Z^{(k)} in U_k for k ∈ J, J = {1,…,d}∖{i,l}, none in U_l.* Use X̃ = e_i+ξ, Ỹ = e_i+ξ′, Z̃^{(k)} = e_k+ζ^{(k)}, W = X̃∧Ỹ = e_i∧Δ + ξ∧Δ, where |ξ∧Δ| ≤ min(|ξ|,|ξ′|)|Δ|, and write Z_J for the wedge product of the Z̃^{(k)}, k ∈ J. From the definition of r, for unit vectors,
 log r = Σ_{k∈J} log( |W∧Z_J|/|W∧Z_{J∖k}| ) − log(|X̃∧Z_J|/(|X̃|∏|Z̃^{(k)}|)) − log(|Ỹ∧Z_J|/(|Ỹ|∏|Z̃^{(k)}|)) − Σ_k log|Z̃^{(k)}|.
The last three terms are O(Σ_{k∈J}(ξ_k²+ξ′_k²)+|ζ|²), |ζ| := Σ_k|ζ^{(k)}|, and they are multiplied by |det| ≤ |W∧Z_J| ≤ C|Δ_l| + C|Δ|(min(|ξ|,|ξ′|)+|ζ|). Since |ξ_l|ξ_k² ≤ Cμ(X) for k ≠ l, this contributes at most C(μ(X)+μ(Y)) plus products of deviations of two different vertices. In the first sum put Ŵ = W/|W|. The function Ψ_k(Ŵ,Z) = |Ŵ∧Z_J||log(|Ŵ∧Z_J|/|Ŵ∧Z_{J∖k}|)| has the modulus Cω; the point (Ŵ,Z) has distance ≤ C(min(|ξ|,|ξ′|)+|ζ|) from (e_i∧Δ/|Δ|, e_J), where Ψ_k = (|Δ_l|/|Δ|)·½log(1+Δ_k²/Δ_l²) ≤ Cω(Δ_{(2)}/|Δ|) (distinguish whether |Δ_l| is the largest coordinate or not). So
 F ≤ C|Δ|ω(Δ_{(2)}/|Δ|) + C|Δ|ω(min(|ξ|,|ξ′|)+|ζ|) + C(μ(X)+μ(Y)) + C·(products of deviations of two different vertices).
By Jensen's inequality for the measure |Δ|dNdN, whose mass H_i on U_i² is ≤ C𝓐, the first term contributes ≤ C H_iω(θ/H_i) ≤ C𝓐ω(θ/𝓐), because H ↦ Hω(θ/H) = θlog(e+H/θ) increases. In the second one |Δ| ≤ 2max(|ξ|,|ξ′|), and max and min belong to different vertices; so it contributes ≤ C𝓐ω(C𝓐) = o(𝓐). The rest contributes ≤ C∫μdN+C𝓐².

*(T2) One vertex Q in O, one vertex Z^{(k)} in U_k for k ∈ J = {1,…,d}∖{l}.* By the modulus of continuity F(Q,Z) ≤ F(Q,e_J) + Cω(Σ|ξ(Z^{(k)})|). For Q = (q₁,…,q_d) let i be the index of the largest |q_k|, k ≠ l. Then
 log r(Q,e_J) = −Σ_{k≠i,l}½log(1+q_k²/q_l²) − ½log(q_i²+q_l²), |det| = |q_l|.
Let ν = max_{k≠i,l}|q_k|. If |q_l| ≥ ν, then ν = μ(Q) and F ≤ C(ν²/|q_l|+ν²) ≤ Cμ(Q). If |q_l| < ν, then |q_l| ≤ μ(Q) and F ≤ Cω(|q_l|). So F(Q,e_J) ≤ Cω(μ(Q)). With N(O) ≤ C𝓐 and Jensen's inequality the integral is ≤ C𝓐ω(θ/𝓐)+C𝓐ω(C𝓐).

*(T3) All other simplices.* Two vertices in O: ≤ CN(O)² ≤ C𝓐². One vertex in O and two in one cap: F ≤ Cω(|ξ(X)|+|ξ(Y)|), so ≤ CN(O)ω(C𝓐) = o(𝓐). No vertex in O, and three vertices in one cap or two caps with two vertices each: |det| ≤ s₁s₂ with two sides s₁,s₂, so F ≤ C(s₁ω(s₂)+s₂ω(s₁)); if the sides lie in different caps, they have no common vertex; if x,y,z lie in one cap, |ξ(x)| ≥ |ξ(y)| ≥ |ξ(z)|, take s₁ = |y∧z| ≤ C|ξ(y)|, s₂ = |x∧y| ≤ C|ξ(x)|. So F is at most C times a sum of terms |ξ(y)|ω(C|ξ(x)|) with two different vertices, and the integral is ≤ C𝓐ω(C𝓐) = o(𝓐). ∎

### 3.7. Lower bound I: defects in two coordinate directions (d = 3)
**Proposition 3.5.** Let d = 3, N_j → N_∞, 𝔞_j → 0, ∫d dN_j ≤ C₁𝔞_j, and let ρ > 0 be such that for every j
 ∬_{U₁(2r_*)²}min(|Δ₂|,|Δ₃|)dN_jdN_j ≥ ρ𝔞_j or N_j{μ ≥ ρ} ≥ ρ𝔞_j.
Then I₁(N_j)/𝔞_j → ∞.

*Proof.* δ₁ := 𝔞^{1/2}. Constants c_ρ,C_ρ > 0 may depend on ρ. For lines a (unit normals) and s > 0 let 𝒜(s) = {|a₂|,|a₃| ≤ s|a₁|}, the lines close to e₂∨e₃. We use three facts.
(i) E d(X₁∨X₂) ≤ C𝔞, where d is applied to the unit normal. For X₁,X₂ in different caps, d(X₁∨X₂) ≤ C(|ξ(X₁)|+|ξ(X₂)|); if they are in the same cap, |det| ≤ C(|ξ(X₁)|+|ξ(X₂)|); the event that one is in O(r_*) has probability ≤ C𝔞.
(ii) For fixed s, κ_j(s) := sup{ P(a₁∉𝒜(s) | X₁ = x) : x∈U₁(r_*), |ξ(x)| ≤ δ₁ } → 0. The conditional density of (X₂,X₃) with respect to N² is ≤ C|det(x,·,·)|. The pairs in U₂×U₃ and U₃×U₂ give a₁∉𝒜(s) only if |ξ(X₂)|+|ξ(X₃)| ≥ cs: mass ≤ C𝔞/s. Pairs with a point in O(r_*): ≤ C𝔞. Pairs in one cap: ∬|X₂×X₃| ≤ C𝔞. Pairs with X₂∈U₁, X₃∈U₂∪U₃: |det| ≤ |x×X₂|, so ≤ C(δ₁+𝔞).
(iii) There are s_ρ,t_ρ > 0 and an event 𝓔 ⊂ {X₁∈U₁(r_*), |ξ(X₁)| ≤ δ₁, d(X₁∨X₂) ≥ t_ρ, a₁∉𝒜(s_ρ)} with P(𝓔) ≥ c_ρ𝔞.
 *First alternative.* With ρ′ = c₂ρ, c₂ small, the pairs (x,y) ∈ U₁(2r_*)² with min(|Δ₂|,|Δ₃|) ≥ ρ′|Δ| satisfy ∬|Δ| ≥ ½ρ𝔞; pairs with |ξ(x)|,|ξ(y)| > δ₁ contribute at most C𝔞²/δ₁ = o(𝔞); so by symmetry the pairs with |ξ(x)| ≤ δ₁ contribute at least ρ𝔞/8. Let 𝓔 be the event that (X₁,X₂) is such a pair and X₃∈U₂(r_*), |ξ(X₃)| ≤ ρ′/8. With X̃₁ = (1,ξ₂,ξ₃), X̃₂ = X̃₁+Δ, X̃₃ = (ζ₁,1,ζ₃): X̃₁×X̃₂ = (ξ₂Δ₃−ξ₃Δ₂, −Δ₃, Δ₂), so |det| ≥ ρ′|Δ|/2 (before normalization) and P(𝓔) ≥ c_ρ𝔞; the unit normal of X₁∨X₂ has a second and a third coordinate of modulus ≥ ρ′/2, so its distance to all ±e_i is ≥ ρ′/2; and X̃₂×X̃₃ has third coordinate ≥ ½ and first coordinate O(r_*), so a₁∉𝒜(1/10).
 *Second alternative.* Let 𝓔 be the event X₁∈U₁, |ξ(X₁)| ≤ δ₁; μ(X₂) ≥ ρ; X₃∈U₂, |ξ(X₃)| ≤ ρ/16. For X₂ = q: det(e₁,q,e₂) = −q₃, so |det| ≥ ρ/2 and P(𝓔) ≥ c_ρ𝔞; X₁∨X₂ has a normal close to (0,−q₃,q₂), so d(X₁∨X₂) ≥ ρ/4; X₂∨X₃ has a normal close to (−q₃,0,q₁), so a₁∉𝒜(ρ/5).

Now let x ∈ U₁(r_*), |ξ(x)| ≤ δ₁, and let p_C(x), p_B(x), p_{CB}(x) be the conditional probabilities given X₁ = x of the events C = {d(X₁∨X₂) ≥ t_ρ}, B = {a₁∉𝒜(s_ρ)}, and C∩B. By the data processing inequality, and (1−p)log((1−p)/(1−q)) ≥ −p, I(X₁∨X₂;a₁|X₁=x) ≥ p_{CB}log(p_{CB}/(p_Cp_B)) − p_{CB}. Here p_B ≤ κ_j(s_ρ). Integrate over these x and use the log-sum inequality: with 𝖯_{CB} ≥ P(𝓔) ≥ c_ρ𝔞 the total probability of C∩B and 𝖯_C ≤ E d(X₁∨X₂)/t_ρ ≤ C_ρ𝔞 that of C,
 I₁(N_j) ≥ 𝖯_{CB}[ log(1/κ_j) + log(𝖯_{CB}/𝖯_C) − 1 ] ≥ c_ρ𝔞[ log(1/κ_j) − C_ρ ]. ∎

### 3.8. Lower bound II: defects along a coordinate plane (d = 3)
For d = 3 put
 V(N;r) = ∬_{U₁(r)²}|Δ₂|dNdN + ∬_{U₂(r)²}|Δ₁|dNdN + N{ q∈O(r) : |q₃| = min_k|q_k| }.

**Proposition 3.6.** Let d = 3, N_j → N_∞, 𝔞_j → 0, ∫d dN_j ≤ C₁𝔞_j, θ_j = o(𝔞_j), and V(N_j;r_j) ≥ c₁𝔞_j for some r_j ∈ [r_*,2r_*]. Then liminf I₁(N_j)/𝔞_j > 0.

*Proof.* *Change of radius.* For r,r′ ∈ [r_*,2r_*]: V(N;r) ≤ C[V(N;r′)+θ+𝔞²]. If r < r′: a point q∈O(r), |q₃| = min|q_k|, that is not in O(r′) lies in U₁(r′) with |ξ₂(q)| > r (or in U₂(r′) with |ξ₁(q)| > r); all pairs (q,x), x∈U₁(r), |ξ₂(x)| ≤ r/2, have |Δ₂| ≥ r/2, so the mass of these q is ≤ CV(N;r′). If r > r′: pairs in U₁(r)² with a point x ∉ U₁(r′) contribute ≤ C∫_{U₁(r)∖U₁(r′)}|ξ₂|dN + C𝔞²; either |ξ₂(x)| ≥ |ξ₃(x)|, then x is counted in the last term of V(N;r′), or |ξ₂(x)| ≤ Cμ(x).
*Generic radius.* The image of N restricted to O(r_*/2) under x ↦ max_{k≠i}|x_k/x_i|, i = 1,2,3, has mass ≤ C𝔞. By the maximal theorem there is r₀ = r₀(j) ∈ [r_*,2r_*] such that
 N{ x : |max_{k≠i}|x_k/x_i| − r₀| ≤ s } ≤ Cs𝔞 for all s ∈ (0,r_*/2), i = 1,2,3. (3.9)
From now on U_i = U_i(r₀), O = O(r₀). By the first step V(N;r₀) ≥ c𝔞. After exchanging the coordinates 1 and 2 if necessary, for a subsequence, one of the following holds:
 (2a) ∬_{U₁²}|Δ₂|dNdN ≥ c𝔞; (2b) N{q∈O : |q₃| = min_k|q_k|} ≥ c𝔞.
Suppose that I₁(N_j) = o(𝔞_j) for a further subsequence. We verify the conditions of Proposition 3.3 with
 ϵ := (𝔞+θ/𝔞)^{1/8} → 0 (so θ ≤ ϵ⁸𝔞, 𝔞 ≤ ϵ⁸), C₀ = 1+1/r_*, ρ₁ = r_*/40,
 in case (2a): 𝒰 = 𝒬 = {|u| ≤ r₀, |v| ≤ ϵ}; in case (2b): 𝒰 = {|u|,|v| ≤ ϵ}, 𝒬 = {r₀+√ϵ ≤ |u| ≤ (r₀+√ϵ)^{−1}, |v| ≤ ϵ}.
In case (2b), 𝒬 ⊂ O, since r₀ < |u| < 1/r₀ and |v| ≤ ϵ. We use: N{x∈U_i : |ξ| ≥ ϵ/2} ≤ C𝔞/ϵ ≤ Cϵ⁷; N{μ ≥ s} ≤ θ/s; the densities of P(N) with respect to N³, and of (X₂,X₃) given X₁ = x with respect to N², are ≤ C|det|. All unnormalized vectors are written as before with coordinate 1 in the leading place.

*(A2).* For x ∈ 𝒰∪𝒬, y∈𝒴, z∈𝒵, |det| ≥ c, and N(𝒴),N(𝒵) ≥ c.
*(A3).* Let x ∈ 𝒰∪𝒬. With conditional probability ≥ 1−Cϵ, X₂ and X₃ lie within |ξ| ≤ ϵ/2 of two different axes e_i,e_k (outside these neighbourhoods the N-mass is ≤ Cϵ⁷, and |det| ≤ |X₂×X₃| ≤ Cϵ if both are near the same axis). If these are e₂,e₃, the side is 𝒴-proper. If they are e₁,e₃, all points y of the side have |y₂| ≤ Cϵ|y|, and it does not meet 𝒴. If they are e₁,e₂, the side does not meet 𝒵.
*τ ≥ c𝔞, case (2a).* For X₁,X₂∈𝒰, X₃∈𝒵 the unnormalized determinant is Δ₂+O(ϵ|Δ|). So τ ≥ c∬_{𝒰²}|Δ₂|dNdN − Cϵ𝔞. The pairs in U₁²∖𝒰² have a point with |ξ₃| > ϵ; since N{x∈U₁:|ξ₃|>ϵ} ≤ C𝔞/ϵ, and |ξ₂| ≤ Cμ/ϵ if |ξ₃| > ϵ, they contribute at most C𝔞²/ϵ+Cθ/ϵ = o(𝔞).
*τ ≥ c𝔞, case (2b).* If q∈O and |q₃| = min|q_k|, then r₀ < |q₂/q₁| < 1/r₀, since q ∉ U₁∪U₂. Up to N-mass ≤ Cθ/ϵ we have μ(q) = |q₃| ≤ cϵ, so |v(q)| ≤ ϵ; the q with |q₂/q₁| < r₀+√ϵ or |q₁/q₂| < r₀+√ϵ have mass ≤ C√ϵ𝔞 by (3.9). So N(𝒬) ≥ c𝔞, and |det| ≥ c on 𝒰×𝒬×𝒵, N(𝒰),N(𝒵) ≥ c.
Hence (A1) holds in both cases.

*(A4) in case (2a).* We need: the simplices with X₁ = x∈𝒰 and a = X₂∨X₃ ∈ [𝒬] not 𝒬-proper have ∫|det|dN³ = O(ϵ𝔞). A line in [𝒬] is given by y₂ = αy₁+κy₃ with |α| ≤ r₀+Cϵ², |κ| ≤ Cϵ. It does not meet U₂. So X₂,X₃ ∈ U₁∪U₃∪O. Up to order there are the following cases; X₂ = y, X₃ = z.
 1. y,z∈U₁: |det| is at most C times the product of the two largest of |ξ(x)|,|ξ(y)|,|ξ(z)|: ≤ C𝔞². 2. y∈U₁, z∈O: |det| ≤ C(|ξ(x)|+|ξ(y)|): ≤ C𝔞². 3. y,z∈O: ≤ C𝔞².
 4. y,z∈U₃: both lie on a, so Δ₂(y,z) = αΔ₁(y,z) and |Δ₂| = min(|Δ₁|,|Δ₂|); ỹ×z̃ = (−Δ₂,Δ₁,O(|Δ|)), so |det| ≤ C[min(|Δ₁|,|Δ₂|)+|ξ(x)||Δ|]: ≤ Cθ+C𝔞².
 5. y∈U₁, z∈U₃∖𝒵: |det| ≤ C(|ξ(x)|+|ξ(y)|), N(U₃∖𝒵) ≤ C𝔞/ϵ: ≤ C𝔞²/ϵ.
 6. y∈U₁∖𝒬, z∈U₃: then |ξ₃(y)| > ϵ. If |ξ₂(y)| ≥ ϵ², then μ(y) ≥ cϵ², and these y have mass ≤ Cθϵ^{−2}. If |ξ₂(y)| < ϵ²: such y have mass ≤ C𝔞/ϵ, and |det| ≤ C(|ξ₂(x)|+|ξ₂(y)|+|ξ(z)|): ≤ C(𝔞/ϵ)(𝔞+ϵ²).
 7. y∈U₃, z = q∈O: |det| ≤ |q₂|+C(|ξ(x)|+|ξ(y)|). The second part gives ≤ C𝔞². If |q₂| = μ(q), we get ≤ Cθ. Otherwise |q₂| > min(|q₁|,|q₃|). If |q₁| ≤ |q₃|, then |q₂| ≤ (r₀+Cϵ²)|q₂|+Cϵ|q₃|, so |q₁| < |q₂| ≤ Cϵ|q₃| and q∈U₃, excluded. If |q₃| < |q₁|, then |q₃| < |q₂| ≤ (r₀+Cϵ)|q₁|, and q∉U₁ gives |q₂| > r₀|q₁|: these q have mass ≤ Cϵ𝔞 by (3.9).
 The sum is O(ϵ𝔞) = o(τ). Since 𝒰 = 𝒬, this is all of (A4).

*(A4) in case (2b), first part: x∈𝒰, a∈[𝒬].* Now a is y₂ = αy₁+κy₃ with r₀+½√ϵ ≤ |α| ≤ (r₀+½√ϵ)^{−1}, |κ| ≤ Cϵ. Such a line meets neither U₁ (there |y₂| ≤ r₀|y₁|, but |y₂| ≥ (r₀+½√ϵ−Cϵ)|y₁|) nor U₂ (there |y₁|,|y₃| ≤ r₀|y₂|, so |y₂| ≤ (|α|r₀+Cϵ)|y₂|, and |α|r₀ ≤ 1−c√ϵ). So X₂,X₃∈U₃∪O.
 1. y,z∈U₃: Δ₂ = αΔ₁, so |det| ≤ C|Δ| ≤ C min(|Δ₁|,|Δ₂|): ≤ Cθ. 2. y,z∈O: ≤ C𝔞². 3. y∈U₃∖𝒵, z∈O: ≤ C𝔞²/ϵ.
 4. y∈U₃, z = q∈O∖𝒬: if |q₁| < (r₀²/4)|q₃|, then |q₂| ≤ (r₀/4+Cϵ)|q₃| and q∈U₃, excluded. So |q₁| ≥ c|q₃|, and |q₂| ≍ |q₁|; hence |q₁|,|q₂| ≥ c. If |q₃| > ϵ|q₁|, then μ(q) ≥ cϵ: mass ≤ Cθ/ϵ. If |q₃| ≤ ϵ|q₁|, then |v(q)| ≤ ϵ, and as q∉𝒬∪U₁∪U₂, |q₂/q₁| or |q₁/q₂| lies in (r₀,r₀+√ϵ): mass ≤ C√ϵ𝔞.
 The sum is O(√ϵ𝔞) = o(τ).
*Second part: x∈𝒬, a∈[𝒰].* As in (A3), with conditional probability ≥ 1−Cϵ, X₂,X₃ are within |ξ| ≤ ϵ/2 of two different axes: for e₁,e₃ the side is 𝒰-proper; for e₂,e₃ it does not meet 𝒰; for e₁,e₂ it does not meet 𝒵. So the probability is ≤ CϵP(X₁∈𝒬) ≤ CϵN(O) ≤ Cϵ𝔞.

All conditions of Proposition 3.3 hold, a contradiction. ∎

### 3.9. Proof of Theorem C(ii)
Let N_j be centred, with continuous positive densities. Suppose that A(N_j) ≤ 0 for infinitely many j; pass to a subsequence for which this holds for all j and θ_j/𝓐_j → κ₀ ∈ [0,∞). By (3.2) and Proposition 3.4

 𝓘(N_j) ≤ E|log r| ≤ C𝓐[ω(θ/𝓐)+o(1)]; so 𝓘(N_j) ≤ C𝓐, and 𝓘(N_j) = o(𝓐) if κ₀ = 0. (3.10)

*Consequences of centring.* U_i = U_i(r_*), O = O(r_*), β = β_j.
(C1) ∫_{∪U_i}μ dN ≤ CΣ_i∬_{U_i²}Δ_{(2)}dNdN + Cβ𝓐. Let ν be the normalized restriction of N to U_i, seen as a law of ξ, let q = ξ(x) for some x∈U_i, and let q_k,q_l be its two largest coordinates, M = min(|q_k|,|q_l|) ≥ 8β𝓐. For p,p′ let m(p,p′) = min(|p_k−p′_k|,|p_l−p′_l|). *Then ∫m(p,q)dν(p)+∬m(p,p′)dν(p)dν(p′) ≥ cM.* By symmetry q_k,q_l > 0. The sets A_k = {p_k ≤ β𝓐}, A_l = {p_l ≤ β𝓐} have ν ≥ 0.4. For p∈A_k∩A_l, m(p,q) ≥ 7M/8; so assume ν(A_k∩A_l) < 0.05. Then ν(A_k∖A_l), ν(A_l∖A_k) ≥ 0.35. For p∈A_k∖A_l either m(p,q) ≥ M/4 or p_l > 3M/4, similarly for A_l∖A_k. So, unless the first integral is ≥ 0.1·M/4, the sets {p_k ≤ M/8, p_l > 3M/4} and {p_l ≤ M/8, p_k > 3M/4} have ν ≥ 0.25 each, and m ≥ 5M/8 for pairs from them. Now integrate over x; note m ≤ Δ_{(2)}.
(C2) 𝓐 ≤ C[Σ_{i≠k}∬_{U_i²}|Δ_k|dNdN + N(O)] for large j: if |ξ_k(x)| ≥ 2β𝓐, then |ξ_k(x)−p_k| ≥ ½|ξ_k(x)| for a set of p of ν-mass ≥ 0.4. So ∫_{U_i}|ξ_k|dN ≤ C∬_{U_i²}|Δ_k|+Cβ𝓐.

*Reduction to three dimensions.* Fix three indices; after a permutation of the coordinates they are 1,2,3. (For d = 3 there is nothing to do: read T = ∅, N̄_T = N.) For d ≥ 4 let T = (X₄,…,X_d) and
 𝒯₀ = { T : X_p∈U_p(r_*), |ξ(X_p)| ≤ C₁𝓐 for p = 4,…,d },
with C₁ so large that N{x∈U_p: |ξ| > C₁𝓐} ≤ ½N(U_p). For T∈𝒯₀ let π_T: ℝ^d → ℝ³ be the linear map with kernel ∨T and π_Te_i = e_i, i ≤ 3. For x∈ℝ^d, π_Tx = (x₁,x₂,x₃)+O(𝓐|x|), and for x∈U_p, p ≥ 4, |π_Tx| ≤ C|ξ(x)−ξ(X_p)|. Let N̄_T be the image of |π_Tx|dN(x) under x ↦ π_Tx/|π_Tx| ∈ S². By (Q) and the linear invariance of I₁, and as the law of T has a density ≥ c with respect to N^{d−3} on 𝒯₀,
 𝓘(N) ≥ E I₁(N_{T}) ≥ c∫_{𝒯₀}I₁(N̄_T)dN^{d−3}(T), N^{d−3}(𝒯₀) ≥ c. (3.11)
Uniformly for T∈𝒯₀, N̄_T → Σ_{i≤3}w_i(δ_{e_i}+δ_{−e_i}) and ∫d dN̄_T ≤ C𝓐: the points of U_i, i ≤ 3, contribute ≤ C∫|ξ|dN, those of U_p, p ≥ 4, at most C∫_{U_p}|ξ(x)−ξ(X_p)|dN(x) ≤ C𝓐, those of O at most CN(O).

*Case κ₀ > 0.* The difference between Σ_i∬_{U_i(3r_*)²}Δ_{(2)} and the same sum with r_* is at most C∫_Oμ dN+C𝓐² (if x∈O, y∈U_i(3r_*), then Δ_{(2)} ≤ Cμ(x)+C|ξ(y)|). So by (C1), Σ_i∬_{U_i²}Δ_{(2)}dNdN+∫_Oμ dN ≥ cκ₀𝓐. As N(O) ≤ C𝓐, there are ρ > 0 and three indices, say 1,2,3, such that (for a subsequence) ∬_{U₁²}min(|Δ₂|,|Δ₃|)dNdN ≥ ρ𝓐 or N{q∈O: |q₁|,|q₂|,|q₃| ≥ ρ} ≥ ρ𝓐. For x,y∈U₁ the coordinates of Δ change by O(𝓐(|ξ(x)|+|ξ(y)|)) under π_T. So, with a smaller ρ, N̄_T satisfies the assumption of Proposition 3.5 with 𝔞 = 𝓐, for all T∈𝒯₀ and large j. Hence inf_{T∈𝒯₀}I₁(N̄_T)/𝓐 → ∞ (otherwise some sequence T_j would contradict Proposition 3.5), and 𝓘(N_j)/𝓐 → ∞ by (3.11). This contradicts (3.10).

*Case κ₀ = 0.* By (C2) there are two indices, say 1,2, such that for a subsequence ∬_{U₁²}|Δ₂|dNdN ≥ c𝓐 or N{q∈O: |q₁|,|q₂| are the two largest coordinates} ≥ c𝓐. Choose 3 as the third index. We check the assumptions of Proposition 3.6 for N̄_T, 𝔞 = 𝓐, r = 3r_*/2, for all T in a set 𝒯₀′ ⊂ 𝒯₀ with N^{d−3}(𝒯₀′) ≥ ½N^{d−3}(𝒯₀).
 – *V(N̄_T;3r_*/2) ≥ c𝓐.* Pairs in U₁(r_*)² are mapped to pairs in U₁(3r_*/2)², with Δ₂ changed by O(𝓐(|ξ(x)|+|ξ(y)|)). Let q∈O(r_*) have its two largest coordinates at 1,2; so |q₂| > r_*|q₁|, |q₁| > r_*|q₂|. Up to mass Cθ, μ(q) ≤ r_*²/10. Then the image has |q̄₃| = min_k|q̄_k|, and it lies in O(3r_*/2) or in U₁(3r_*/2) with |ξ₂| ≥ r_*/2 or in U₂(3r_*/2) with |ξ₁| ≥ r_*/2; in the last two cases pairs with points of small |ξ| contribute to the double integrals as in the proof of Proposition 3.6.
 – *θ(N̄_T) = o(𝓐) for T∈𝒯₀′.* First, ∫μ dN̄_T = ∫min_{k≤3}|(π_Tx)_k|dN(x). For x∈U_i, i ≤ 3, and for x∈O the integrand is ≤ Cμ(x)+C𝓐d(x). For x∈U_p, p ≥ 4, π_Tx = (Δ₁,Δ₂,Δ₃)+O(𝓐|Δ|) with Δ = ξ(x)−ξ(X_p), and the smallest of three coordinates is at most Δ_{(2)}; so the integrand is ≤ Δ_{(2)}(X_p,x)+C𝓐|Δ|, and the N-integral over X_p∈U_p gives ≤ Cθ+C𝓐². Secondly, consider pairs x,y whose images x̄,ȳ lie in the cap U_i(3r_*) of S², i ≤ 3, and min_k|Δ_k(x̄,ȳ)|. If x,y∈U_i(r_*), it is ≤ Δ_{(2)}(x,y)+C𝓐(|ξ(x)|+|ξ(y)|). If x∈U_i(r_*), y∉U_i(r_*), then y∈O or y∈U_p, p ≥ 4, and |π_Ty|min_k|Δ_k(x̄,ȳ)| ≤ C|π_Ty||ξ(x)|+C min_k|(π_Ty)_k|; as ∫_{y∉∪_{i≤3}U_i}|π_Ty|dN ≤ C𝓐, this gives ≤ C𝓐²+C∫μ dN̄_T. If both x,y∉U_i(r_*), we get ≤ C𝓐². Altogether ∫_{𝒯₀}θ(N̄_T)dN^{d−3} ≤ C(θ+𝓐²) = o(𝓐), and 𝒯₀′ exists by Chebyshev's inequality.
By Proposition 3.6 (applied to sequences T_j∈𝒯₀′), I₁(N̄_T) ≥ c𝓐 for all T∈𝒯₀′ and large j. So 𝓘(N_j) ≥ c𝓐 by (3.11), which contradicts (3.10) with κ₀ = 0. ∎

### 3.10. Centring, and proof of Theorem A
Let K_j∈𝒦_+^d be solutions, and suppose that their distances from the cube tend to 1. After linear maps K_j → [−1,1]^d. Then N_j := S_{K_j} → 2^{d−1}Σ_i(δ_{e_i}+δ_{−e_i}), ΠK_j → 2^{d−1}[−1,1]^d, and N*_j := S_{ΠK_j} converges in the same way. Let 𝓐,𝓐* be the numbers of Section 3.5 for N_j,N*_j.

*𝓐 ≍ 𝓐*.* In Section 3.2 the facet a_d = X₁∨…∨X_{d−1} of P(N_j) has the law f_{ΠK}h_{ΠK}da/(d|ΠK|), so 𝓐* ≤ C E d(a_d). If the X_i lie in different caps, d(a_d) ≤ CΣ|ξ(X_i)|; the event that two vertices lie in one cap has probability ≤ C∬|x∧y| ≤ C𝓐, and the event that a vertex lies in O(r_*) has probability ≤ C𝓐. So 𝓐* ≤ C𝓐. The same argument for the solution ΠK_j, with S_{Π²K} = c^{d−1}S_K, gives 𝓐 ≤ C𝓐*.

*Centring N_j.* Let M_{ik} be a median of ξ_k on U_i(r_*) with respect to N_j; M_{ik} → 0. Let B be the matrix with columns b_i = e_i+Σ_{k≠i}M_{ik}e_k, and replace K_j by B^TK_j; normals are changed by B^{−1}. Since B^{−1}(e_i+ξ) = e_i+B^{−1}(ξ−M_i), the new coordinates are ξ̃ with |ξ̃_k−(ξ_k−M_{ik})| ≤ C|M||ξ−M_i| ≤ C|M||ξ̃|. On the set {ξ_k ≤ M_{ik}}, which has at least half of the mass of the cap, we get ξ̃_k ≤ C|M||ξ̃|, and |ξ̃| ≤ C₂𝓐̃ (𝓐̃ the new value of 𝓐) outside a set of 1% of the mass, if C₂ is large. The densities of S_{B^TK} and the caps change by factors 1+o(1) and by sets of mass o(1). So the new measure satisfies (3.8) with 0.45 instead of 0.4 and with β_j = C|M|. From now on K_j denotes the new bodies; they still converge to the cube.

*N*_j is then centred too.* Consider the cap U_d for the facet a_d = X₁∨…∨X_{d−1}. Up to conditional probability C𝓐 the X_i, i < d, lie in d−1 different caps, and up to the order X_i∈U_i. Write a_d ~ e_d+η, η ⊥ e_d. The equations (e_d+η)·(e_i+ξ(X_i)) = 0 give η_i = −ξ_d(X_i)+O(Σ_{k≠l}|ξ(X_k)||ξ(X_l)|). Given the event X_i∈U_i for all i ≤ d, the law of X_i is at distance o(1) in total variation from the normalized restriction of N_j to U_i, because |det| = 1+o(1) up to small probability. With probability ≥ 0.98 the error is ≤ C𝓐². So P(sη_i ≤ 2β_j𝓐+C𝓐² | a_d∈U_d) ≥ 0.42 for s = ±1, and since h_{ΠK_j} is asymptotically constant near e_d, where almost all of the mass of the cap lies, N*_j satisfies (3.8) with some β*_j → 0; here 𝓐 ≤ C𝓐* is used.

*End of the proof.* S_{K_j} and S_{ΠK_j} have continuous positive densities, so by Theorem C(ii) A(S_{K_j}) > 0 and A(S_{ΠK_j}) > 0 for large j. This contradicts (3.3). So ε_d exists. For d = 3 and prisms: if solutions K_j∈𝒦_+^3 and prisms P_j have distances → 1, then, since the prisms form a compact set modulo linear maps (put C into John's position), a subsequence of K_j converges modulo linear maps to a prism. This is impossible by the above if the prism is a parallelepiped, and by Section 3.4 otherwise. ∎

### 3.11. Proof of Corollary B
Origin-symmetric convex bodies modulo linear maps form a compact space, and limits of solutions are solutions, by continuity of Π.
(a) Let solutions K_j converge modulo linear maps to [−1,1]^d; induction on d, d ≤ 2 being trivial. By Theorem 1 of Abas each K_j either is in 𝒦_+^d, which is impossible for large j by Theorem A, or a linear image G_j(M_j×M′_j) of a product of two solutions of dimensions m, d−m, which we may take in John's position, with m fixed along a subsequence, M_j → M, M′_j → M′. Then (after the linear maps that normalize K_j) G_j → G and G(M×M′) is a parallelepiped. The faces M×{vertex} show that M and M′ are parallelepipeds. By induction M_j and M′_j are linear images of products of segments and planar bodies for large j. For prisms in ℝ³ the same argument is used without induction: a product in ℝ³ is a prism.
(b) A solution in ℝ³ that is strictly convex is not a product, so it is in 𝒦_+^3 by Abas. A limit of such solutions is a solution, and by Theorem A not a prism, hence strictly convex by Abas. So the set is compact. |ΠK|/|K|² is continuous and invariant, it is < 8 for solutions that are not prisms (sheet N108, from Saroglou's inclusion Π²K ⊂ 8|K|K), and so its maximum over the compact set is < 8.
(c) Let solutions K_j∉𝓛_d converge to K modulo linear maps, and suppose K∈𝓛_d. Collect all segments and parallelograms of K in one cube: K = [−1,1]^s×C₁×…×C_t×B₁×…×B_u, where the C_i are not parallelograms and the B_i are balls of dimensions ≥ 3. At most one factor, the cube, has a segment summand. If there are at least two factors, then by the sheet's theorem on direct sums K_j is for large j a linear image of a product of solutions that converge to the factors. The factor close to the cube is a product of segments and planar bodies by (a), the factors close to C_i are planar, and those close to B_i are ellipsoids (second preprint of Abas; for dimension 3 also the ninth pass of the sheet). So K_j∈𝓛_d, a contradiction. If K is a cube, use (a); if K is a ball, use the result on ellipsoids. So K∉𝓛_d. For d = 3 the only products are prisms, and (a) and the ninth pass suffice. ∎

*Remark (what is used).* Regularity is used at three places: the entropies in (3.2)–(3.3) must be finite; D_a,D_b ≠ 0 in Proposition 3.3; and f must be a function. The prisms C×[−1,1] show that the density is essential: they are solutions, C can be close to a square, both informations vanish, and all heights v are 0.

## 4. Proofs of Claims 1–6

### 4.1. Preliminaries
For n ∈ S^{d−1}: h_{ΠK}(n) = |K|n^⊥| = ½∫|n·x| dS_K(x). If S_K = f dx with f continuous, then on n^⊥
  D²h_{ΠK}(n) = ∫_{S^{d−1}∩n^⊥} f(y) y y^T dy, (4.1)
because D²|n·x| = 2δ(n·x) x x^T. So for f > 0 the body ΠK is of class C², with continuous positive curvature density f_{ΠK}(n) = det(4.1). Hence Π𝒦_+ ⊂ 𝒦_+. For d = 3
  f_{ΠK}(n) = ½ ∮∮_{(S²∩n^⊥)²} |y×y′|² f(y) f(y′) dy dy′. (4.2)
We extend f_K to ℝ^d∖0 as a function homogeneous of degree −(d+1). Then for A ∈ GL(d): h_{AK}(x) = h_K(A^Tx), f_{AK}(x) = |det A|² f_K(A^Tx), and V̄_{AK} is the image of V̄_K under the projective action of A^{−T}. Also Π(AK) = |det A| A^{−T}ΠK, so Π²(AK) = |det A|^{d−2} A Π²K.
If Π²K = cK then c = |ΠK|/|K|, because |ΠK| = V(ΠK,…,ΠK,ΠK) = V(K,…,K,Π(ΠK)) = c|K| (symmetry of (M,N) ↦ V(M,…,M,ΠN) = (1/2d)∬|x·y| dS_M dS_N).

### 4.2. The entropy S
f_K h_K^{d+1} is homogeneous of degree 0, and by 4.1 it changes under A by the factor |det A|² and the substitution x → A^Tx; since |AK|² = |det A|²|K|², S(AK) = S(K).
The cone measure of K° has the density h_K^{−d}/(d|K°|). So
  S(K) = D(V̄_K‖V̄_{K°}) − log(|K||K°|), (4.3)
since log(f_K h_K^{d+1}) = log[(f_Kh_K/d|K|)/(h_K^{−d}/d|K°|)] + log(|K|/|K°|). By D ≥ 0 and the Blaschke–Santaló inequality |K||K°| ≤ |B|² (equality only for ellipsoids), S(K) ≥ −2log|B| = S(B), with equality only for ellipsoids.

### 4.3. Proof of Claim 1
Let K ∈ 𝒦_+ and Π²K = cK. By 4.1, ΠK ∈ 𝒦_+. By (H_d) for K and for ΠK, and the dilation invariance of S,
  S(K) ≥ S(ΠK) ≥ S(Π²K) = S(cK) = S(K).
So S(ΠK) = S(K), and K is an ellipsoid. (Only (H_d) for the two solutions K and ΠK was used.)
Second part. By Abas (Theorem 1 and Corollary 2 of the version of 27 December 2026) the solutions are exactly the linear images of products of centred segments, symmetric planar bodies and real-analytic solutions of dimension ≥ 3 with positive curvature. The last bodies are in 𝒦_+, so they are ellipsoids by the first part. Conversely such products are solutions: if Π²K_i = c_iK_i in ℝ^{d_i} (i = 1,2), then Π(K₁×K₂) = |K₂|ΠK₁ × |K₁|ΠK₂, and
  Π²(K₁×K₂) = |K₁|^{d₂}|K₂|^{d₁−1}|ΠK₂| c₁K₁ × |K₂|^{d₁}|K₁|^{d₂−1}|ΠK₁| c₂K₂;
the two factors agree because c_i = |ΠK_i|/|K_i|. Segments and symmetric planar bodies are solutions in dimensions 1 and 2. A strictly convex body is not a linear image of a product of two bodies of positive dimension; so in ℝ³ it is analytic with positive curvature. ∎

### 4.4. Proof of Claim 2
Let A = ∇²ψ + ψI on the tangent spaces, so f_{K_t} = det(I+tA) and log f_{K_t} = t trA − ½t² trA² + O(t³). On degree l, trA = −(λ−d+1)ψ. With Bochner's formula ∫|∇²ψ|² = ∫(Δψ)² − (d−2)|∇ψ|² one gets for the mean value (all brackets are means over the sphere) ⟨trA²⟩ = (λ²−(d−2)λ) − 2λ + (d−1) = (λ−1)(λ−d+1), times ‖ψ_l‖²; different degrees are orthogonal in all quadratic terms. The density of V̄_{K_t} is 1 − t(λ−d)ψ + O(t²) on degree l, and the linear part of log(f h^{d+1}) is −t(λ−2d)ψ. So the first term of S contributes, per unit of t²‖ψ_l‖²,
  (λ−d)(λ−2d) − ½[(λ−1)(λ−d+1) + (d+1)].
Moreover ⟨h f⟩ = 1 + t²[⟨ψ trA⟩ + ½⟨(trA)²−trA²⟩] = 1 − ½d(λ−d+1)t²‖ψ_l‖², so −2log(|K_t|/|B|) contributes + d(λ−d+1). The sum is ½(λ²−3dλ+2d²) = ½(λ−d)(λ−2d).
For the second formula, h_{ΠK_t}/h_{ΠB} = 1 + tΣμ_lψ_l + t²χ_t, with χ_t bounded in C² (first variation of the volume of the projection: (d−1) times the mean of ψ over the great subsphere). The first derivative of S at B is zero in every direction (mean-zero directions by the linear terms above, constants by dilation invariance), so χ_t does not contribute to the order t². Finally r_l = (−1)^{l/2} 1·3···(l−1)/((d−1)(d+1)···(d+l−3)); so μ_2 = −1 and |μ_l| ≤ 3/(d+1) < 1 for l ≥ 4. For l = 2, λ = 2d. For l ≥ 4, λ_l > 2d. ∎

### 4.5. Proof of Claim 3
Write 𝔽 = {(X,c) ∈ S²×S² : X·c = 0} with the measure dX dφ_c = dc dφ_X, and γ(c;X) = ∮_{S²∩c^⊥} f(y)|X×y|² dy = u^TΣ_c u, u = c×X. Points of the projective plane are written as unit vectors up to sign; all densities are even.

*Basic integrals.* (i) ∮_{S²∩c^⊥} f(X)γ(c;X) dX = 2g(c) by (4.2). (ii) ∮_{S²∩X^⊥} k(c)γ(c;X) dc = 2ĥ(X): by (4.1), γ(c;X) is the curvature density at c of the planar body L|X^⊥, whose support function is k and whose area is ĥ(X). (iii) ∫|X·a| g(a) da = 2ĥ(X), ∫|X·a| f(X)dX = 2k(a). (iv) ∬|det(X,Y,Z)| f(Y)f(Z) dY dZ = ∫f(Y)·2k(X×Y)dY = 2ĥ(X) (k extended with degree 1; the last step is (ii) in polar coordinates around X). So N₁ := ∭|det| fff = 2∫fĥ = 6|L|, and likewise N₂ := ∭|det(a,b,c)| g g g = 6|ΠL|. Also ∫fĥ = ∫gk = 3|L|.

*Laws under P₁.* X has the density p(X) = 2f(X)ĥ(X)/N₁, i.e. the law m. The flag (X, c = X∨Y) has on 𝔽 the density f(X)k(c)γ(c;X)/N₁; so c has the law m′, and p(c|X) = k(c)γ(c;X)/(2ĥ(X)). From dY dZ = |Y×Z| da dφ_Y dφ_Z the pair (X, a = Y∨Z) has the density f(X)|X·a| g(a)/N₁, and p(a|X) = |X·a| g(a)/(2ĥ(X)). The triple (X,Y,a), a ∋ Y, has the density ½f(X)f(Y)|X·a| γ(a;Y)/N₁ with respect to dX dY dφ_a.

*Change of variables.* Fix X. Polar coordinates around X give dY = |X×Y| ds dc, where s is the position of Y on the line c; the pairs (s,φ_a) are polar coordinates around c in the dual sphere, da = |a×c| ds dφ_a. So dY dφ_a = (|X×Y|/|a×c|) dc da. Hence
  I = E log [ p(X,c,a) p(X) / (p(X,c)p(X,a)) ] = E log [ f(Y) ĥ(X) γ(a;Y) |X×Y| / ( k(c) γ(c;X) g(a) |a×c| ) ].
P₁ is invariant under permutations of the vertices, so the flags (Y,a) and (X,c) have the same law and the terms log γ cancel. With x = E log|X×Y|, δ = E log|det(X,Y,Z)| and |a×c| = |det(X,Y,Z)|/(|Y×Z||X×Y|),
  I = ∫log(fĥ)dm − ∫log(gk)dm′ + x − (δ − 2x). (4.4)

*Relative entropy.* The measure |det(X,Y,Z)|^{−3} dX dY dZ on triples of points in general position is invariant under GL(3) (dX′ = |det A||AX|^{−3}dX for X′ = AX/|AX|), and GL(3) acts transitively; the map (X,Y,Z) ↦ (a,b,c) to the sides is a bijection of triangles that intertwines A and A^{−T}, and its Jacobian is 1 at an orthonormal frame. So it maps |det(X,Y,Z)|^{−3}dX dY dZ to |det(a,b,c)|^{−3}da db dc. Since det(a,b,c) = det(X,Y,Z)²/(|Y×Z||Z×X||X×Y|),
  D(P₁‖P₂) = E log [ |det(X,Y,Z)|⁴ f(X)f(Y)f(Z) N₂ / ( |det(a,b,c)|⁴ g(a)g(b)g(c) N₁ ) ] = 3∫log f dm − 3∫log g dm′ + log(N₂/N₁) − 4δ + 12x. (4.5)
4·(4.4) − (4.5) = ∫log(fĥ⁴)dm − ∫log(gk⁴)dm′ − log(N₂/N₁) + (4x − 4δ + 8x) + 4δ − 12x = R(f). All expectations are finite because f,g,k,ĥ are bounded above and below and log|det|, log|X×Y| are integrable for these densities. This is (b).

*(a)* Let f = f_K, Π²K = cK. Then L = ΠK, ĥ = ch_K, m = V̄_K (as 3|L| = 3c|K|), m′ = V̄_L, |ΠL|/|L| = c³|K|/(c|K|) = c². So R(f_K) = ∫log(f_Kh_K⁴)dV̄_K − ∫log(f_Lh_L⁴)dV̄_L + 2log c = S(K) − S(L). For f_L the same formula with K replaced by L (Π²L = c²L) gives R(f_L) = S(L) − S(ΠL) = S(L) − S(K). If R ≥ 0 with the stated equality case, then R(f_K) = 0 and f_K = |Ax|^{−4}, which is, up to a factor, the curvature density of an ellipsoid; by the uniqueness in Minkowski's problem K is an ellipsoid.

*(c)* Divide k, g, ĥ, f_{ΠL} and N₂/N₁ by their values at f = 1; this does not change R. The normalized cosine transform has the eigenvalue κ_l on degree l (κ_0 = 1) and the linearization of h ↦ det(D²h) at 1 is −(l−1)(l+2). So for f = 1+tφ, with q := l(l+1)−2 = (l−1)(l+2), qκ = −2r:
k = 1+tκφ; g = 1 + 2rtφ + t²g₂, ⟨g₂⟩ = −½qκ² = rκ; ĥ = 1 + 2rκtφ + t²ĥ₂, ⟨ĥ₂⟩ = rκ; f_{ΠL} = 1 + 4r²tφ + t²(…), with mean rκ·2 + 4r³κ in order t². Then ⟨fĥ⟩ = 1+3rκt², ⟨ĥf_{ΠL}⟩ = 1 + (3rκ+12r³κ)t², so log(N₂/N₁) = 12r³κt². Next ∫log(fĥ⁴)dm = t²[(1+2rκ)(1+8rκ) − ½ + 4rκ − 8r²κ²] = t²[½+14rκ+8r²κ²], ∫log(gk⁴)dm′ = t²[(2r+κ)(2r+4κ) + rκ − 2r² − 2κ²] = t²[2r²+11rκ+2κ²]. The difference is t²[½ + 3rκ + 8r²κ² − 2r² − 2κ² − 12r³κ] = ½t²(1−4r²)(1+6rκ−4κ²). For l = 2: r = −½. For l ≥ 4: r² ≤ 9/64, 6rκ = −12r²/q ≥ −12·(9/64)/18, 4κ² = 16r²/q² is < 0.01, so the last factor is > 0.89. (Both formulas of Claims 2 and 3(c) were also checked numerically to 4–6 digits.) ∎

### 4.6. Proof of Claim 4
**Two inequalities with an ellipsoid as reference.** For a centred ellipsoid E and a function ψ on S² (even, extended with degree 0) let (R_Eψ)(n) be the mean of ψ with respect to the normalized cone measure of the ellipse E|n^⊥. This is GL(3)-covariant; for E = B it is the Funk transform. In particular ∫R_Eψ dV̄_{ΠE} = ∫ψ dV̄_E.
*(U)* For every symmetric K: log(h_{ΠK}/h_{ΠE}) ≤ 2R_E[log(h_K/h_E)]. This is the planar log-Minkowski inequality: for symmetric planar bodies M,N, ∫log(h_N/h_M)dV̄_M ≥ ½log(|N|/|M|), with equality only if M,N are dilates or parallelograms with parallel sides (Böröczky, Lutwak, Yang, Zhang, Adv. Math. 231 (2012), Theorem 1.4 = Theorem 7.1; journal version read), applied to M = E|n^⊥, N = K|n^⊥, whose areas are h_{ΠE}(n), h_{ΠK}(n). As M is not a parallelogram, equality holds only if K|n^⊥ is a dilate of E|n^⊥.
*(F)* For K ∈ 𝒦_+: log(f_{ΠK}/f_{ΠE}) ≥ 2R_E[log(f_K/f_E)]. By (4.2), f_{ΠK}/f_{ΠE}(n) is the mean of exp(φ(y)+φ(y′)), φ = log(f_K/f_E), for the probability measure β_n^E with density |y×y′|²f_E(y)f_E(y′)/(2f_{ΠE}(n)); Jensen gives the inequality with twice the mean of φ for the one-point marginal of β_n^E, and this marginal is the cone measure of E|n^⊥ (both are covariant, and for E = B both are uniform). Equality holds only if φ is constant on S²∩n^⊥.
Applying each twice (second time to ΠK and ΠE), for K with Π²K = cK, ψ = log(h_K/h_E), φ = log(f_K/f_E), ℓ = log(c/c_E):
  ψ + ℓ ≤ 4R_{ΠE}R_Eψ, φ + 2ℓ ≥ 4R_{ΠE}R_Eφ (4.6)
(f_{cK} = c²f_K). Integration against V̄_E gives ℓ ≤ 3∫ψdV̄_E and 2ℓ ≥ 3∫φdV̄_E, which is (a). If one of them is an equality, then (as the first application of (U) or (F) enters with the positive operator 2R_{ΠE} and all functions are continuous) ψ or φ is constant on every great circle, so it is constant (two great circles meet), and K is a dilate of E.

**(b)** Let P₁^K be the law P₁ of Claim 3 for f = f_K. From dY dZ = |Y×Z| da dφ_Ydφ_Z and |det(X,Y,Z)| = |X·a||Y×Z|: P₁^K is the law in which (X,a) has the law 𝒪^K and, given (X,a), (Y,Z) has the law β_a^K. The a-marginal of 𝒪^K is V̄_L. The chain rule gives D(P₁^K‖P₁^E) = D(𝒪^K‖𝒪^E) + ∫D(β_a^K‖β_a^E)dV̄_L. Directly, D(P₁^K‖P₁^E) = 3∫φ dV̄_K − log(|L|/|ΠE|). Now apply the same to L (points and lines interchanged). As Π²K = cK, f_{ΠL} = c²f_K, |ΠL| = c²|L|, the law of (a,x) for L is the same measure 𝒪^K, its x-marginal is V̄_K, and D(P₁^L‖P₁^{ΠE}) = 3∫χ dV̄_L − log(|ΠL|/|Π²E|) = D(𝒪^K‖𝒪^E) + ∫D(β_x^L‖β_x^{ΠE})dV̄_K, χ = log(f_L/f_{ΠE}). Finally D(𝒪^K‖𝒪^E) = ∫φdV̄_K + ∫χdV̄_L − log(|L|/|ΠE|). Add the two equations for P₁:
 2D(𝒪^K‖𝒪^E) + Σ(two integrals) = 3D(𝒪^K‖𝒪^E) + 2log(|L|/|ΠE|) − log(|ΠL|/|Π²E|).
With v = log(|K|/|E|): log(|L|/|ΠE|) = v+ℓ, log(|ΠL|/|Π²E|) = v+3ℓ, and log(P(K)/P(E)) = ℓ − v. So the last two terms are v − ℓ = −log(P(K)/P(E)), which is (b).

**(c)** For f = f_K, m = V̄_K, m′ = V̄_L, ĥ = ch_K. The density p_a is f(y)γ(a;y)/(2g(a)), the conditional law of a vertex on the side a (4.5), so ∫∫ψ p_a dm′(a) = ∫ψ dm for every ψ. Take M = K|a^⊥, |M| = k(a), as a trial body: w(p_a) ≥ log k(a) − 2∫p_a log h_K. So
 Y(f_K) ≤ ∫log(f_Kh_K²)dV̄_K + 2log c − ∫log(gk³)dV̄_L − ∫log k dV̄_L + 2∫log h_K dV̄_K = S(K) − S(L).
In the same way Y(f_L) ≤ S(L) − S(ΠL) = S(L) − S(K). Add. (If w(p_a) = +∞ on a set of positive measure, then Y = −∞ and nothing is to prove.) If Y ≥ 0 held with equality only for |Ax|^{−4}, then Y(f_K) = 0 and K is an ellipsoid. ∎

*Remark (why (c) is natural).* By the planar log-Minkowski inequality w(p) is attained at the body with cone measure p. With H(p) = −∫p log p put u(p) = −H(p) − w(p) + log(2π²): this is a GL(2)-invariant functional, zero for ellipses, equal to the planar S-functional (minus its minimum) of the body with cone measure p. A computation as in (c) shows Y(f) = ∫u(p_a)dm′(a) − ∫u(p̄_X)dm(X), p̄_X(c) = k(c)γ(c;X)/(2ĥ(X)) the cone measure of L|X^⊥. So Y ≥ 0 says: *the lines of f are, on average, at least as far from ellipses as the projections of L.*

### 4.7. Proof of Claim 5
**The functional.** Let s_{ij} = |x_i×x_j|, n_{ij} = x_i×x_j/s_{ij} ∈ x_i^⊥, and let μ_i^{(j)} be the law of ξ·n_{ij} for ξ ~ μ_i. The discrete law P₁ is P(i,j,l) ∝ |det(x_i,x_j,x_l)|w_iw_jw_l; m_i is its vertex marginal; given the vertex i let λ_i(j,l) be the conditional law of the ordered pair of the other two vertices and p_i(j) its marginal. With y_j = w_j·(projection of x_j to x_i^⊥), ρ_j = |y_j| = w_js_{ij}: |det(x_i,x_j,x_l)|w_jw_l = |y_j∧y_l|, so λ_i(j,l) = |y_j∧y_l|/2𝒜, 2𝒜 = Σ_{j,l}|y_j∧y_l|. Then ĥ(x_i) ∝ 𝒜, and for a side ij, k ∝ Σ_l|y_j∧y_l|/ρ_j = 2𝒜p_i(j)/ρ_j. Near x_i + εξ the density f is w_iε^{−2}μ_i(ξ); near the line ij, by (4.2), g is proportional to w_iw_js_{ij}²ε^{−2}μ_i^{(j)}μ_j^{(i)}, so
 f_{ΠL}(x_i+εξ) ∝ w_i²ε^{−2} D_i(ξ), D_i(ξ) = ½Σ_{j≠l}ρ_jρ_l|n_{ij}∧n_{il}|²μ_i^{(j)}(ξ·n_{ij})μ_i^{(l)}(ξ·n_{il}).
Insert this in R′. The terms log w cancel, because Σ_im_iΣ_jp_i(j)(log w_j − log w_i) = 0 by the symmetry of P. All powers of ε cancel. The universal constant is fixed by the ball normalization (R′ = 0 for ellipsoids); equivalently, by the value 0 for n = 3 and product bumps. The result is
 R′_at = 2Σ_i m_i t_i, (4.12)
 t_i = 2H(p_i) + Σ_jp_i(j)log ρ_j + Σ_jp_i(j)H(μ_i^{(j)}) − H(μ_i) − ½∫μ_i log D_i − 2log 2,
H being Shannon entropy (discrete or differential). (`code_A/test_atoms_formula.py` compares (4.12) with a direct evaluation of the leading term.)

**Positivity of t_i.** Fix i and drop it. |n_j∧n_l|μ^{(j)}(ξ·n_j)μ^{(l)}(ξ·n_l) =: ν_{jl}(ξ) is a probability density on ℝ², and ρ_jρ_l|n_j∧n_l| = |y_j∧y_l| = 2𝒜λ(j,l). So D = 𝒜Σλ(j,l)ν_{jl} = 𝒜ν̄, ν̄ a probability density, and ∫μ log D = log𝒜 − H(μ) − D(μ‖ν̄) ≤ log𝒜 − H(μ). For j ≠ l, D(μ‖ν_{jl}) ≥ 0 reads H(μ^{(j)}) + H(μ^{(l)}) ≥ H(μ) + log|n_j∧n_l|; the mean over λ gives Σp(j)H(μ^{(j)}) ≥ ½H(μ) + ½E_λlog|n_j∧n_l|. The entropies of μ cancel, and
 t ≥ 2H(p) + ½E_λ log(ρ_jρ_l|n_j∧n_l|/𝒜) − 2log 2 = 2H(p) + ½E_λ log(2λ) − 2log2 = 2H(p) − ½H(λ) − (3/2)log 2.
*Lemma.* Let λ be a symmetric probability on ordered pairs with λ(j,j) = 0 and marginal p. Then H(λ) ≤ 4H(p) − 3log 2. *Proof.* p_j ≤ ½, since 2p_j is the probability that j belongs to the pair. By Jensen, E_λ log(8p_j²p_l²/λ(j,l)) ≤ log Σ_{j≠l}8p_j²p_l². With q = Σp_j² ≤ ½, Hölder's inequality gives q ≤ (Σp_j)^{2/3}(Σp_j⁴)^{1/3}, so Σ_{j≠l}p_j²p_l² = q² − Σp_j⁴ ≤ q²(1−q) ≤ 1/8, because q²(1−q) increases on [0,½]. So 3log2 − 4H(p) + H(λ) ≤ 0. ∎
Hence t ≥ 2H(p) − ½(4H(p) − 3log2) − (3/2)log2 = 0. ∎

*Remark (three atoms).* For n = 3 one gets R′_at = ⅔Σ_i I(μ_i), I(μ_i) the mutual information of the two coordinates of μ_i along the two sides through x_i; the same limit of R is ⅓ΣI(μ_i). It vanishes for product bumps. So near the cube the inequality is Shannon's inequality, and near the ball it is the spectral gap of the Funk transform; a proof of (H_3) must contain both.

### 4.8. Proof of Claim 6
Let C be the star body with radial function f_K^{1/4} (degree −1). By linear invariance let the ellipsoid of least volume containing C be B. (Under the hypothesis, (1−ε)^{1/4}E′ ⊂ C ⊂ E′ for the ellipsoid E′ with radial function f_E^{1/4}, so the least ellipsoid E₁ satisfies (1−ε)^{1/4}E′ ⊂ E₁, |E₁| ≤ |E′|, hence E₁ ⊂ (1−ε)^{−1/2}E′ and f_K ≥ (1−ε)³ρ_{E₁}⁴.) So f = f_K = 1−w with 0 ≤ w ≤ δ := 1−(1−ε)³, and by John's theorem there are contact points x_i, f(x_i) = 1, and λ_i > 0, Σλ_i = 1, Σλ_ix_ix_i^T = I/3. Let R be the Funk transform (means over great circles), σ the uniform probability, w̄ = ∫w dσ.
*Upper bound for c.* det T ≤ (½tr T)² for 2×2 matrices T ≥ 0; so by (4.1) g ≤ (πRf)², and c² = c²f(x_i) = f_{Π²K}(x_i) ≤ (πRg(x_i))². So c/π³ ≤ R[(Rf)²](x_i) = 1 − 2R²w(x_i) + R[(Rw)²](x_i) ≤ 1 − (2−δ)R²w(x_i). The kernel of R² is (2/π)(1−(x·y)²)^{−1/2}, and by convexity of s ↦ (1−s)^{−1/2}, Σλ_i(1−(x_i·y)²)^{−1/2} ≥ (1−1/3)^{−1/2}. So c/π³ ≤ 1 − (2−δ)(2/π)√(3/2) w̄.
*Lower bound for c.* Claim 4(a) with E = B (c_B = π³): log(c/π³) ≥ (3/2)∫log(1−w)dσ ≥ −(3/2)(1−δ)^{−1}w̄, so c/π³ ≥ 1 − (3/2)(1−δ)^{−1}w̄.
As 2·(2/π)√(3/2) = 1.559… > 3/2, for small δ both hold only if w̄ = 0. Then f = 1 and K = B. ∎

## 5. Bearing on the question; what stays open
- **Removed from the list "Still open" of the sheet:** "We do not know whether real-analytic solutions can be close to a cube of dimension at least 3." They cannot (Theorem A; every d ≥ 3). For d = 3 this was the only way in which a sequence of strictly convex solutions could degenerate. So the unknown solutions, if there are any, live in a compact set, away from the cube, from all prisms and from the ellipsoids (Corollary B). Compactness is needed for every continuity, degree or computer-assisted argument on the remaining solutions, and it makes extremal choices possible: if there is a strictly convex solution in ℝ³ that is not an ellipsoid, then there is one with the largest |ΠK|/|K|², and this value is < 8.
- **What stays open:** is every analytic solution of positive curvature an ellipsoid? Theorem A says nothing about solutions far from the cube. Claim 1 replaces the question by one inequality between two numbers, S(ΠK) ≤ S(K), for each body; no equation is left. The candidate list for the final classification, for every d, is 𝓛_d. No counterexample is known, and for d ≥ 4 there is no sign of other solutions.
- **Smallest missing lemma.** *For K ∈ 𝒦_+^3 with Π²K = cK that is not an ellipsoid: S(ΠK) < S(K).* (Applied to K and ΠK this is contradictory, so there is no such K.) Equivalent forms: 4I > D(P₁‖P₂) for f = f_K; or, for the fibre version, Y(f_K) ≥ 0 and Y(f_L) ≥ 0 with one strict. For solutions one has 4(I_K+I_L) = D(P₁‖P₂)+D(P₂‖P₁), by Claim 3.
- **The most precise form we found: a noise flow** [numerical]. Extend f as a function of degree −4 and write f(x) = 2∫₀^∞ e^{−φ(rx)}r³dr, φ = f^{−1/2}; so f dx is the image of |z|·e^{−φ(z)}dz under z ↦ z/|z|. If independent Gaussian noise with covariance tΣ is added to z, then ∂_t f = ½ Σ:D²√f at t = 0, and the equation ∂_t f = ½ Σ:D²√f (a fast diffusion on the lines parallel to the noise) preserves the ellipsoids f = |Ax|^{−4} for every Σ ≥ 0. *Conjecture:* R(f) decreases, i.e. −dR/dt = tr(ΣM_R(f)) with a matrix M_R(f) ≥ 0, and = 0 only for ellipsoids. This would prove R ≥ 0, (H_3) and hence the full classification in ℝ³. In 51 of 51 tests M_R was positive definite, and so were the matrices for log(|ΠL|/|L|²) and S(L), L = Z(f); with other functions of degree −2 instead of √f the statement fails. At the ball −dR/dt = ¼(λ_l+2)(1−4r_l²)(1+6r_lκ_l−4κ_l²)‖φ‖² for a harmonic φ of degree l. This is the analogue of the proof of the entropy power inequality by Fisher information (Stam, Blachman).
- **Why the inequality is plausible.** It is an analogue of the entropy power inequality: P₁ joins two random points X,Y to the line X∨Y; ellipsoids play the role of Gaussians; S(K) − S(B) = D(V̄_K‖V̄_{K°}) + log(|B|²/|K||K°|) is a "distance to Gaussians"; (H_d) says that the distance decreases in one step. Theorem C(ii) and its proof show how the inequality behaves at the opposite end, near the cube, where it is Shannon's inequality and not a spectral gap.
- **Two further mechanisms that agree with all tests** (each only [numerical]): (i) R(f) decreases if the star body C with ρ_C⁴ = f is replaced by its Steiner symmetral, in every direction (76 of 76 tests); iteration would give R ≥ 0. (ii) R and log P(Z(f)) decrease along f^{−1/2} → f^{−1/2} + sQ, Q = (∫f^{1/2}xx^T dm)^{−1} (35 of 35 tests); the path ends at an ellipsoid.

## 6. Failed ideas
1. *A path in the proof of Petty's inequality in ℝ³ along which |ΠK|/|K|² is monotone.* The proof of Chen–Feng–Li–Xi–Xu is a class reduction to projection bodies plus an inequality in one direction; there is no path (this agrees with `targets/projection-fixed-points-petty/NOTE.md`). It proves h_{Π²K}(e) ≥ (3π²/4)|K|h_K(e) for one direction e of every body; bodies near the cube satisfy this with room to spare, so it cannot classify. The preprint for n ≥ 4 uses a pairing inequality with a sign test at the ball and an affine position by a fixed-point theorem; it treats minimizers only. In addition cubes and prisms are critical points of P, so no argument that uses only P ≥ P(B) can classify critical points.
2. *Shadow system from K to its reflection* (the method for ΓΠ* and for intersection bodies): the derivative of |ΠK| has no sign; along the system |ΠK| can move in the wrong direction.
3. *Steiner symmetrization of C with P(Z(f)) instead of R*: monotone in 75 of 76 tests, but one genuine violation near the cube (confirmed at three resolutions). So the method of Milman–Shabelman–Yehudayoff does not apply to P directly. For the six-fold integral |ΠL| the kernel is quadratic in the fibre variables, and the Brascamp–Lieb–Luttinger inequality does not apply.
4. *Convexity of log P or R in f^{−1/2}*: false on general segments.
5. *Averaging the planar log-Minkowski inequality over all directions* ((U), (F)): gives Claim 4(a), which is satisfied by all bodies near the ball; no contradiction.
6. *Contact points of the Löwner ellipsoid*: works only near ellipsoids (Claim 6), since the cube is a limit of the inequality used there.
7. *One Jensen step for R or S (data processing through one flag)*: loses more than the second variation allows (degree 4: loss 0.43 against 0.32 in the same units).
8. *Averaging the integrand over the triangle and then Jensen* gives the power inequality M_q = E_{P₁}exp(−q s̄) ≤ 1, s̄ the symmetrized density of R. For q = 3 it becomes the statement E_{P₂}[τ⁴] ≤ (|L|/|ΠL|)⁴ about one body L, τ = |det(a,b,c)|h_L(a)h_L(b)h_L(c)/(h_{ΠL}(a×b)h_{ΠL}(b×c)h_{ΠL}(c×a)), with equality for ellipsoids, parallelepipeds and *all* prisms. It is false for zonotopes near tilted prisms (exact finite sums; values up to 10³): thin triangles have probability ~ε under P₁ and ~ε² under P₂. The same count shows that only q < 1 can hold; there all tests are positive but we have no proof.
9. *Pointwise positivity after adding coboundaries of the flag chain*: in the two-parameter family that vanishes to first order at ellipsoids and at product bumps, no choice is pointwise positive.
10. *Joint convexity for Y*: Y equals a convexity gap minus E log(ω̂_X/ω_{L_X}), with smooth functions ω; the second term is 10–20 times smaller than the gap in tests but has both signs, and we could not bound it by the gap.
11. *Volume product, classical affine surface area quotients as Lyapunov functions*: vp(ΠK) ≥ vp(K) holds in tests without a proof; the quotients for L_p affine surface area with p ≠ 0 fail near the cube. Only the limit p → 0, i.e. S, passes.
12. *Spectral argument*: at a solution the linearized operator is 4T_LT_K with Markov operators T, and 1 is an eigenvalue of multiplicity ≥ 7 for non-ellipsoids (action of SL(3)); trace bounds are too weak to exclude this.

## 7. Numerical evidence (scripts in `code_A/`, all reproducible)
| Test | Result |
|---|---|
| S(L) ≥ S(ΠL) ≥ S(Π²L) for L = Z(f), d = 3, random f (bumps, near-cube, near-prism) | 60 bodies, 0 violations; typical ratio 0.55 (`test_entropy_monotone.py`) |
| the same for bodies of revolution, d = 3,4,5,6,8, and R ≥ 0 | 1500 bodies, 0 violations (`test_zonal_d.py`) |
| R(f) ≥ 0, random f, d = 3; minimization of R/Var with bounded log f | 0 violations; minimum of the quotient ≈ 0.11 |
| R for n = 4,…,12 atoms with the worst bump shapes (Gaussians) | 1200 configurations, minimum 0.0025 > 0 (`test_atoms.py`) |
| Theorem C(ii): product bumps of width ε = 0.35, 0.25, 0.18, 0.13, 0.10 at a rotated cube | I₁/ε = 0.60, 1.27, 2.10, 3.06, 3.89 (grows like log(1/ε)); E|log r|/ε = 0.46, 0.57, 0.68, 0.77, 0.84 (bounded) (`test_near_cube_information.py`) |
| Theorem C(i), f = 1, d = 3,4,5, Monte Carlo | the last summand E I₁(N_{T_{d−3}}) agrees with the value 3/2 − 2log 2 = 0.1137 of the ball in ℝ³ (`test_identity.py`) |
| density of (X∨Y, Y∨Z) given X used in Claim 3 | total mass 1.0000, 0.9998 (`test_near_cube_information.py`) |
| noise flow, Section 5 | M_R, M_{log P}, M_{S(L)} positive definite in 51 of 51 tests (`test_noise_flow.py`) |
| Steiner symmetrization, quadratic flow | see Section 5 (`test_steiner.py`, `test_quadratic_flow.py`) |
| Y(f) ≥ 0 | 4 densities, 0 violations, Y ≈ R′/2 |
Floating-point computations, band limit 36–150, no certified error bounds. None of the proofs uses them.

## 8. Literature
*Read (statements and the relevant proofs):* O. Abas, "Fixed points of the second projection body operator are analytic or split", 27 Dec 2026, DOI 10.5281/zenodo.25693580 (unrefereed), Theorems 1, 5, 7, Corollary 2, Section 11; the preprint for Petty's inequality in ℝ³ (DOI 10.5281/zenodo.21828435) and the one for n ≥ 4 (both unrefereed); S. Chen, Hexagon 2611.00401, and Y. Zhang, arXiv:2611.17926 (polar equation); Y. Lin, S. Xing, arXiv:2605.25666 (Γ_pΠ_p^*, shadow systems); Böröczky–Lutwak–Yang–Zhang, Adv. Math. 231 (2012) 1974–1997; the sheet N108 (state of 29 December 2026, 12:10). *Abstracts and introductions:* Ivaki arXiv:1610.03796, 1610.07331; Saroglou arXiv:1409.4347; Saroglou–Zvavitch 2017; Dai–Wang arXiv:2611.40385. *Statement only, from the sheet:* O. Abas, "Iterated projection bodies near ellipsoids: sharp convergence rate without regularity assumptions", DOI 10.5281/zenodo.25693637 (unrefereed; "the second preprint of Abas"). *Searched* (web and arXiv, 29 December 2026): "second projection body", "projection bodies fixed points", "Petty projection", "affine surface area projection body monotone", "relative entropy of cone measures", "fixed points second projection body cube parallelepiped isolated neighbourhood".
*Verdicts.*
Theorem A: NEW AS FAR AS WE CAN TELL. Known before: isolation of ellipsoids (Saroglou–Zvavitch, Ivaki, sheet, Abas); prisms in ℝ³ whose base is not a parallelogram, and direct sums with at most one segment summand (sheet, tenth and eleventh passes, by another method and without regularity). The case of the cube is listed as open on the sheet; the preprint of Abas has no statement on it (full text searched). An unfinished internal sketch, `targets/projection-fixed-points-petty/SKETCH_cube.md`, treats the cube by a different method (scaling field); nothing from it is used.
Corollary B: new as far as we can tell; it rests on Theorem 1 of Abas and on the sheet.
Theorem C: new as far as we can tell. Tools: chain rule and data processing for entropy, Pinsker's inequality, the log-sum inequality (all classical), the linear Blaschke–Petkantschin formula.
Claim 1: new as far as we can tell (no text was found that relates S and Π; the functional S itself is classical: centro-affine/L_p affine surface area of Lutwak, and the relative entropy of cone measures of Paouris–Werner; (4.3) is in that spirit). Claim 2: routine, new as far as we can tell. Claim 3: new as far as we can tell. Claim 4: new as far as we can tell; tools: BLYZ, Jensen. Claim 5: new as far as we can tell; tools: Shannon's inequality. Claim 6: KNOWN statement (Saroglou–Zvavitch 2017, Ivaki 2018; without regularity Abas 2026), short proof new. That Π²K = cK has the constant c = |ΠK|/|K| and that products of solutions are solutions is known.

## 9. What an auditor should attack hardest
1. The identity (3.2): the Jacobian |X₁·a₁|/|X₁∧x₂|^{d−1}, property (Q), the summation by parts, and (3.3). Test: f = 1 gives A = 0; for d = 3 (3.2) must agree with (4.4).
2. Proposition 3.3, Step 1: that the same line b′ may be used for X and X′, and that the hypotheses give (3.5), (3.6) under the conditional law; Step 3: that the sign and the size of t(Y,X′)−t(Y,X) hold for all Y at once (this needs C₀ρ₁ ≤ 1/20). The prisms must not be excluded: for them D_a = D_b = 0.
3. Proposition 3.4, (T1): the formula for log r with two vertices in one cap, and that every error term is a product of deviations of two different vertices or is bounded by μ.
4. Proposition 3.6: the list of positions of X₂,X₃ in (A4), in particular items 6, 7 of case (2a) and item 4 of case (2b), and the choice of the generic radius.
5. Section 3.9: (C1), and that the exceptional sets of T are harmless for d ≥ 4.
6. Section 3.10: one linear map centres K and ΠK at the same time; 𝓐 ≍ 𝓐* uses that K is a solution.
7. Corollary B: which parts of the preprint and of the sheet are used.
8. Claim 3(a): the constants (c² for |ΠL|/|L|, ĥ = ch), since a wrong constant would destroy R(f_L) = −R(f_K). A check of (4.4), (4.5): at f = 1, I = 3/2 − 2log 2 = 0.11371 and D(P₁‖P₂) = 6 − 8log 2 = 0.45482 = 4I.
9. Claim 4(a): the direction of (U) (the base body of the log-Minkowski inequality is the ellipse, not K); Claim 4(c): that p_a has the average m (∮f(y)γ(a;y)dy = 2g(a)); Claim 5: the bookkeeping of log w and of the constant −2log 2 in (4.12).
10. Whether (H_d) could fail for bodies in 𝒦_+ that are far from all tested families. One counterexample to (H_3) would not hurt Claim 1 but would end this route in the general form; (H_3) for solutions would remain.

## 10. Proposed sheet text
```latex
\subsection*{Solutions close to a cube; compactness}
\noindent\emph{Audit pending.} The case of the cube, which was left open above, is settled for solutions with a density.
\begin{theorem*}
For every $d\ge3$ there is $\varepsilon_d>0$ such that every convex body $K\subset\R^d$ with $\Pi^2K=cK$ whose surface area measure has a
continuous positive density has Banach--Mazur distance at least $1+\varepsilon_d$ from the cube $[-1,1]^d$. For $d=3$ the same holds, with one
$\varepsilon_3$, for all prisms, parallelepipeds included.
\end{theorem*}
\noindent\emph{Consequences, if the preprint \cite{Aba26a} is correct.} Every solution close to $[-1,1]^d$ is a linear image of a product of
segments and planar bodies. In $\R^3$ the strictly convex solutions form a compact set modulo linear maps, and
$\sup|\Pi K|\,|K|^{-2}<8$ over this set. For every $d\ge3$ the solutions that are not linear images of products of segments,
origin-symmetric planar bodies and balls, if there are any, form a compact set modulo linear maps (for $d\ge4$ with the
result on direct sums above and with \cite{Aba26b}).

\noindent\emph{Main steps.} For a positive even density $f$ on $S^{d-1}$ let $(X_1,\dots,X_d)$ be a random simplex with density proportional to
$|\det(X_1,\dots,X_d)|\prod f(X_i)$, and let $a_i$ be the unit normal of the span of the $X_j$, $j\ne i$. With differential entropies $h$,
\[
h(a_1)-h(X_1)=\sum_{m=0}^{d-3}\mathbb E\,I_m+\mathbb E\log\frac{|\det(a_1,\dots,a_d)|}{|\det(X_1,\dots,X_d)|},
\]
where $I_0=I(X_1\vee X_2;a_1\,|\,X_1)$ is a conditional mutual information and $I_m$ is the same quantity in the quotient by $m$ vertices. For
$f=f_K$ and a solution $K$ the points $X_1$ and $a_1$ have the laws $\bar V_K$ and $\bar V_{\Pi K}$; so the left side changes its sign if $K$
is replaced by $\Pi K$. Let $K$ be close to the cube, let $\mathcal A$ be the mean distance of $S_K$ from the axes, and choose the linear image
of $K$ such that the medians of the deviations are zero; then the same is true for $\Pi K$ up to $o(\mathcal A)$. The geometric term is
$O(\mathcal A)$, and it is $o(\mathcal A)$ if up to $o(\mathcal A)$ all deviations are parallel to coordinate planes. If they are not, the
information is at least $c\,\mathcal A\log(1/\kappa)$ with $\kappa\to0$, since an event of probability about $\mathcal A$ has two aspects,
each of which determines the other one. If they are, consider $d=3$, two points $X,Q$ of the measure close to the plane $x_3=0$, a point $Z$
close to $e_3$, and the lines $a=Q\vee Z$, $b=X\vee Z$. If the information were $o(\mathcal A)$, then the points of $a$, seen from two random points
$X,X'$ of $b$, would show the same picture as those of a line near $e_2\vee e_3$; so the law of the heights on $a$ would be
nearly invariant under a shift by about the difference of the heights of $X$ and $X'$. Hence two random heights on $a$ differ
by much more than two random heights on $b$, and by symmetry the converse holds, a contradiction. So $h(a_1)>h(X_1)$ for $K$
and for $\Pi K$, which is impossible. (All heights are zero for prisms over planar bodies close to a square; these are solutions without a density.)

\subsection*{A sufficient entropy inequality}
For an origin-symmetric body $K\subset\R^d$ with continuous positive curvature density $f_K$ let
$\bar V_K$ be the normalized cone-volume measure and
\[
S(K)=\int\log\bigl(f_Kh_K^{\,d+1}\bigr)\,d\bar V_K-2\log|K|
     =D(\bar V_K\,\|\,\bar V_{K^\circ})-\log\bigl(|K||K^\circ|\bigr).
\]
$S$ is invariant under $GL(d)$ and is minimal exactly for ellipsoids.
\begin{theorem*}[reduction; audit pending]
If $S(\Pi K)\le S(K)$ for all such $K$, with equality only for ellipsoids, then every solution of $\Pi^2K=cK$ with a
continuous positive curvature density is an ellipsoid; with \cite{Aba26a} the solutions in every dimension are then exactly
the linear images of products of segments, origin-symmetric planar bodies and balls.
\end{theorem*}
\noindent\emph{Proof.} $S(K)\ge S(\Pi K)\ge S(\Pi^2K)=S(cK)=S(K)$. \qed

\noindent The inequality is open. Its second variation at the ball is
$\frac12\sum_{l\ge4}(\lambda_l-d)(\lambda_l-2d)(1-(d-1)^2r_l^2)\|\psi_l\|^2\ge0$, $\lambda_l=l(l+d-2)$, $r_l$ the eigenvalue of the
Funk transform. For $d=3$ and solutions it is equivalent to $4\,I(X\vee Y;Y\vee Z\,|\,X)\ge D(P_1\|P_2)$ for the random triangle
$P_1\propto|\det(X,Y,Z)|f_Kf_Kf_K$ and the triangle $P_2$ with sides $\propto|\det(a,b,c)|f_{\Pi K}f_{\Pi K}f_{\Pi K}$. It holds in the limit of
finitely many separated atoms, and no violation was found in about $1700$ numerical tests ($3\le d\le8$).
Every solution $K\subset\R^3$ with positive continuous density satisfies, for every centred ellipsoid $E$ with $\Pi^2E=c_EE$,
\[
\int\log\frac{f_K}{f_E}\,d\bar V_E\le\frac23\log\frac{c}{c_E}\le2\int\log\frac{h_K}{h_E}\,d\bar V_E,
\]
strictly unless $K$ is a dilate of $E$ (planar log-Minkowski inequality \cite[Thm.~1.4]{BLYZ12} and Jensen's inequality).

\bibitem{BLYZ12} K.~J. B\"or\"oczky, E.~Lutwak, D.~Yang, G.~Zhang, \emph{The log-Brunn--Minkowski inequality},
Adv. Math. \textbf{231} (2012), 1974--1997, DOI 10.1016/j.aim.2012.07.015.
\bibitem{Aba26a} O.~Abas, \emph{Fixed points of the second projection body operator are analytic or split}, preprint,
27 December 2026, DOI 10.5281/zenodo.25693580 (unrefereed).
\bibitem{Aba26b} O.~Abas, \emph{Iterated projection bodies near ellipsoids: sharp convergence rate without regularity
assumptions}, preprint, 27 December 2026, DOI 10.5281/zenodo.25693637 (unrefereed).
```
