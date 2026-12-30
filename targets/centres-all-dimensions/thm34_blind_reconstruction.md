Curated by Paata Ivanisvili

# N121, centres of convex bodies: blind reconstruction of Theorems 3 and 4 (level 1)

STATUS: FINAL, 2:47 AM PT, 30 December 2026. Statements read at 2:36 AM PT, 30 December 2026; this file started 2:44 AM PT. Read: `blind_inputs/n121_thm34_blind_statements.md` (md5 7a23d141c89e19604b550fbc4227886e) only, not the sheet.

## 0. Results
| Claim | Verdict |
|---|---|
| Theorem 4(b) | **PROVED** (Section 1) |
| Theorem 4(a) | **PROVED**; 0.91 can be replaced by σ_d(1+σ_d²)^{−1/2} < 0.7072 (Section 2) |
| Theorem 4(c) | **PROVED** (Section 3) |
| Theorem 3(a) | **PROVED**; E_d, E'_d are even the exact maxima over Y ∈ K (Section 4) |
| Theorem 3(b) | **PROVED** (Section 5) |
| Theorem 3(c) | **PROVED**; ten numerical inequalities by interval arithmetic (Section 6) |

Notation: E is the mean over a uniformly distributed unit vector u, u_1 = ⟨u,e⟩ for a fixed unit vector e; x(u) is the point of K with ⟨x(u),u⟩ = h_K(u) (unique for almost all u); s = E x(u) = d E h_K(u)u. |·| is the Euclidean norm, B(p,ρ) a closed ball.

## 1. Theorem 4(b): |b − o| ≤ (1 − 1/(2d))R
Let o = 0. First, o ∈ K: if z ≠ o were the point of K nearest to o, then |x−z|² ≤ |x−o|²−|z−o|² for x ∈ K, and a smaller ball with the centre z would contain K.

**Lemma 1.** Let K ⊂ R^d be a convex body, e a unit vector, M = max_K⟨x,e⟩, μ = min_K⟨x,e⟩. Then M − ⟨b,e⟩ ≥ (M−μ)/(2d).
*Proof.* Let l = M−μ > 0, S the surface area of K, and for 0 < λ < 1 let K^λ = {x ∈ K: ⟨x,e⟩ ≤ μ+λl}, F_λ = {x ∈ K: ⟨x,e⟩ = μ+λl}, A(λ) = H^{d−1}({x ∈ ∂K: ⟨x,e⟩ ≤ μ+λl}). Choose p ∈ K with ⟨p,e⟩ = μ. The body p+λ(K−p) lies in K^λ. The surface area of convex bodies is monotone, and ∂K^λ is contained in the union of F_λ and the part of ∂K that is measured by A(λ). So λ^{d−1}S ≤ A(λ)+H^{d−1}(F_λ). If y ∈ F_λ, the ray y−te, t ≥ 0, leaves K in a point of ∂K with ⟨·,e⟩ ≤ μ+λl; so the orthogonal projection of this part of ∂K to e^⊥ covers the projection of F_λ, and H^{d−1}(F_λ) ≤ A(λ). Hence A(λ) ≥ ½λ^{d−1}S. Let x be distributed on ∂K according to the normalized surface measure and X = (⟨x,e⟩−μ)/l ∈ [0,1]. Then E(1−X) = ∫_0^1P(X ≤ λ)dλ = ∫_0^1A(λ)S^{−1}dλ ≥ 1/(2d), and M−⟨b,e⟩ = l·E(1−X). ∎

*Proof of 4(b).* Let b ≠ o = 0 and e = b/|b|. As 0 ∈ K ⊂ B(0,R), μ ≤ 0 ≤ M ≤ R. So |b| = ⟨b,e⟩ ≤ M−(M−μ)/(2d) ≤ M(1−1/(2d)) ≤ (1−1/(2d))R. The bound with D follows from Jung's theorem R ≤ j_dD. ∎ **PROVED.**

## 2. Theorem 4(a)
*|s − o| ≤ σ_dR.* Let o = 0, R = 1, s ≠ 0, e = s/|s|. As 0 ∈ K, ⟨x(u),u⟩ = h_K(u) ≥ 0, and |x(u)| ≤ 1. If u_1 ≥ 0 we use ⟨x(u),e⟩ ≤ 1. If u_1 < 0, write e = u_1u+(1−u_1²)^{1/2}f with a unit vector f ⊥ u; then ⟨x(u),e⟩ = u_1⟨x(u),u⟩+(1−u_1²)^{1/2}⟨x(u),f⟩ ≤ (1−u_1²)^{1/2}. The mean over u gives |s| ≤ ½+½E(1−u_1²)^{1/2} = σ_d. ∎ With R ≤ j_dD and R ≤ W/(2γ_d) (Linhart) the first three inequalities follow. **PROVED.**

*The bound with 0.91.* I prove more:

**Lemma 2.** |s − Y| ≤ W/(2γ_d) for every convex body K in R^d, d ≥ 2, and every Y ∈ K.
**Corollary.** (W/(2γ_d))² ≥ R²+|s−o|². Hence |s−o| ≤ σ_d(1+σ_d²)^{−1/2}·W/(2γ_d) < 2^{−1/2}·W/(2γ_d), and 2^{−1/2} < 0.7072 < 0.91. **PROVED WITH A BETTER CONSTANT** (Linhart's inequality is contained in the corollary).
*Proof of the corollary.* Let P = K∩∂B(o,R). Then o ∈ conv P (otherwise some e has ⟨p−o,e⟩ > 0 for all p in the compact set P, and a small shift of o in the direction e would allow a smaller ball). Let o = Σλ_ip_i be such a convex combination. Then Σλ_i|s−p_i|² = |s−o|²+R², so |s−p_i|² ≥ |s−o|²+R² for some i, and Lemma 2 applies to Y = p_i. Finally R ≥ |s−o|/σ_d. ∎

### 2.1 Reduction to a function of one angle (used for Lemma 2 and for Theorem 3(a))
Let m ≥ 2 be the dimension, K ⊂ R^m a convex body, e a unit vector. Let K̄ be the Minkowski mean of ϱK over all orthogonal maps ϱ with ϱe = e, that is h_{K̄}(u) = ∫h_K(ϱ^{−1}u)dϱ. Everything below depends linearly on h: E h_{K̄}(u) = E h_K(u) and ⟨s(K̄),e⟩ = ⟨s(K),e⟩. The function h_{K̄} depends only on the angle θ between u and e. Write h_{K̄} = H(θ), 0 ≤ θ ≤ π, and extend H to an even function on the circle R/2πZ. This is the support function of the projection of K̄ to a plane that contains e. So H''+H is a nonnegative measure on the circle, and

(2.1) ∫_{−π}^{π}H(θ)(G''+G)(dθ) = ∫G d(H''+H) ≥ 0

for every even Lipschitz function G ≥ 0 which is piecewise C²; here G''+G is a measure with atoms at the jumps of G'. The angle θ has the density c_m sin^{m−2}θ on [0,π]. With ω(θ) = cos θ sin^{m−2}θ:

(2.2) ⟨s(K),e⟩ = m·c_m∫_0^πH(θ)ω(θ)dθ.

### 2.2 Proof of Lemma 2
We may assume Y = 0 (translation), s ≠ 0 and e = s/|s|. Then H ≥ 0. We have to show ∫_0^πHw ≥ 0 for w(θ) = (1/γ_d − d cos θ)sin^{d−2}θ, because c_d∫_0^πHw = E h_K/γ_d − |s| and E h_K = W/2. Two integrals: γ_d = E|u_1| = 2c_d/(d−1), and d·c_d∫_0^{π/2}cos²θ sin^{d−2}θ dθ = ½dE u_1² = ½. So

(2.3) ∫_0^{π/2}cos τ w(τ)dτ = 1/(γ_d(d−1)) − 1/(2c_d) = 0.

Let G(θ) = ∫_θ^{π/2}sin(τ−θ)w(τ)dτ for 0 ≤ θ ≤ π/2, G = 0 on [π/2,π], and extend G evenly. Then G''+G = w on (0,π/2), G(π/2) = G'(π/2) = 0, and G'(0) = −∫_0^{π/2}cos τ w dτ = 0. So G is C¹ on the circle, and G''+G = w·1_{|θ|<π/2} without atoms (w is extended evenly).
*G ≥ 0.* Let g = G/cos θ on [0,π/2). Then (cos²θ g')' = cos θ(G''+G) = cos θ w and cos²θ g' = cos θ G'+sin θ G = 0 at θ = 0. So cos²θ g'(θ) = ∫_0^θcos τ w(τ)dτ. The function w is first negative and then positive on (0,π/2) (it has at most one change of sign, and by (2.3) exactly one). So by (2.3) this integral is ≤ 0 for all θ ∈ [0,π/2], g is nonincreasing, and g(θ) → 0 for θ → π/2, because G(θ) = O((π/2−θ)²). Hence g ≥ 0 and G ≥ 0.
Now (2.1) gives ∫_0^{π/2}Hw ≥ 0, and on [π/2,π] we have H ≥ 0 and w ≥ 0. So ∫_0^πHw ≥ 0. ∎
(Equality holds for segments [0,x]: H = (cos θ)_+.)

## 3. Theorem 4(c)
*Upper bounds.* s, b, g, i lie in K. So |s−Y| ≤ D ≤ 2R, |X−o| ≤ R ≤ j_dD < D/√2. It remains to find bodies.

**First family (s against g, b, i).** Let d = n+1, k = ⌊√d⌋ (1 ≤ k < n), R^d = R×R^n, B^n the unit ball of R^n, L a k-dimensional subspace of R^n, B_L = B^n∩L, ρ = d^{−1/16}, r = ½ρ(k/d)^{1/2}, and
K = conv({0}×rB^n ∪ {1}×ρB_L). The section at the height y ∈ [0,1] is K(y) = (1−y)rB^n+yρB_L.
K ⊂ [0,1]×(r+ρ)B^n and r+ρ → 0, so D → 1, R → ½. By the symmetries of L and L^⊥ in R^n the points s, g, b lie on the axis R×{0}; let s_y, g_y, b_y be their heights.
– *s_y → 1.* For u = (u_1,u') the support function of the top is u_1+ρ|u_L|, of the bottom r|u'| ≤ r. The support point has the height 1 if u_1+ρ|u_L| > r. Represent u as G/|G| with a standard Gaussian vector G. As k → ∞, |u_L|(d/k)^{1/2} → 1 in probability; so ρ|u_L| ≥ 1.8r with probability → 1. And |u_1| ≤ 0.8r with probability → 1, because r√d = ½ρ√k → ∞. So s_y = P(height 1) → 1.
– *g_y → 0.* H^n(K(y)) = Σ_{j≤k}C(n,j)(yρ)^j((1−y)r)^{n−j}V(B_L[j],B^n[n−j]) (mixed volumes; they vanish for j > k = dim L). So the height of a random point of K has a mixture of the densities ∝ y^j(1−y)^{n−j}, j ≤ k, with the means (j+1)/(n+2). So g_y ≤ (k+1)/(n+2) → 0.
– *b_y → 0.* K(y) has the support function η(y,ν) = (1−y)r+yρ|ν_L|, affine in y. So the outer normal of K at a point (y,z), z ∈ ∂K(y) with the normal ν, 0 < y < 1, is proportional to (−∂_yη,ν), and |∂_yη| ≤ ρ ≤ 1. By the coarea formula the area of the lateral boundary is ∫∫_{∂K(y)}(1+(∂_yη)²)^{1/2}dH^{n−1}dy with a factor between 1 and √2. Here H^{n−1}(∂K(y)) = nV(K(y)[n−1],B^n[1]) is a combination with coefficients ≥ 0 of y^j(1−y)^{n−1−j}, j ≤ k; the means are (j+1)/(n+1) ≤ (k+1)/d. So the mean height on the lateral boundary is ≤ √2(k+1)/d. The bottom has the height 0, the top has the measure 0 (k < n). So b_y ≤ √2(k+1)/d → 0.
– *i.* Let (y_0,z_0) be the centre of a ball in K with the maximal radius t. K contains the cone {0 ≤ y ≤ 1, |z| ≤ (1−y)r}, so t ≥ r/(r+(1+r²)^{1/2}) ≥ r/(1+2r). For a unit vector ν ∈ R^n, ν ⊥ L, all points (y,z) of K have |⟨z,ν⟩| ≤ (1−y)r; so t ≤ (1−y_0)r and y_0 ≤ 1−1/(1+2r) ≤ 2r. Also |z_0| ≤ r+ρ. So every such centre tends to 0.
Hence |s−Y| → 1 for Y = g, b, i, |s−Y|/R → 2 and |s−Y|/D → 1.

**Second family (s, b, g against o).** Let N = ⌊√d⌋ ≥ 2, n = d−N, L ⊂ R^d a subspace of dimension N, T ⊂ L a regular simplex with the vertices p_0,…,p_N, |p_i| = 1, centre 0, λ_0(t),…,λ_N(t) the barycentric coordinates of t ∈ T, r = d^{−1/4}, and
K = {(t,z): t ∈ T, z ∈ L^⊥, |z| ≤ rλ_0(t)} = conv(T ∪ (p_0+rB_{L^⊥})).
– *Size and circumcentre.* T ⊂ K ⊂ T+B(0,r). So D(K) ≤ (2(N+1)/N)^{1/2}+2r → √2 and 1 ≤ R(K) ≤ 1+r. From Σp_i = 0 we get |o|²+1 = (N+1)^{−1}Σ|o−p_i|² ≤ R(K)² ≤ (1+r)², so o → 0.
– *s → p_0.* If ⟨p_0,u⟩+r|u_{L^⊥}| > max_{i≥1}⟨p_i,u⟩, the support point is in p_0+rB_{L^⊥}. This holds with probability → 1, because |u_{L^⊥}| → 1 in probability, max_i|⟨p_i,u⟩| ≤ C(ln(N+1)/d)^{1/2} with probability → 1, and r = d^{−1/4}. So |s−p_0| ≤ r+4P(not) → 0.
– *g → p_0.* If (t,z) is uniform in K, then t has a density ∝ λ_0(t)^n on T, so λ_0 has the density ∝ λ^n(1−λ)^{N−1} and the mean (n+1)/(n+1+N) → 1. As g = ΣE(λ_i)p_i, |g−p_0| ≤ 2(1−Eλ_0) → 0.
– *b → p_0.* The boundary consists, up to null sets, of the part |z| = rλ_0(t), t ∈ T, and of the parts over the facets {λ_i = 0}, i = 1,…,N, of T (over {λ_0 = 0} we have z = 0, a set of dimension N−1 < d−1). On the first part the area element is const·λ_0(t)^{n−1}dt dz' (z' = z/|z|; λ_0 is affine, so the factor from its gradient is constant), λ_0 has the density ∝ λ^{n−1}(1−λ)^{N−1} and the mean n/(n+N). Over a facet {λ_i = 0} the measure of t is ∝ λ_0(t)^ndt, λ_0 has the density ∝ λ^n(1−λ)^{N−2} and the mean (n+1)/(n+N). So Eλ_0 ≥ n/(n+N) → 1 on ∂K, and |b−p_0| ≤ 2(1−Eλ_0) → 0.
So |X−o| → 1 for X = s, b, g, hence |X−o|/R → 1 and liminf|X−o|/D ≥ 1/√2; with the upper bounds the limits are 1 and 1/√2. ∎ **PROVED.**

## 4. Theorem 3(a)
I prove it for all dimensions m ≥ 2 and in a slightly more general form:

**Proposition A.** Let m ≥ 2, K ⊂ R^m a convex body, Y ∈ K. (R) If K lies in a ball of radius 1, then |s−Y| ≤ E_m. (D) If diam K ≤ 1, then |s−Y| ≤ E'_m. Both bounds are attained, and E_m < 2, E'_m < 1.

*The bodies behind the formulas.* Let cap_a = {x: |x| = 1, angle(x,e) ≤ a}, K_a = conv({−e} ∪ cap_a), K'_a = conv({0} ∪ cap_a). For u with the angle t to e the maximum of ⟨·,u⟩ on cap_a is 1 (at u) if t ≤ a and cos(t−a) (at a point with the angle a to e) if t ≥ a. The point −e gives −cos t, which is larger than cos(t−a) iff t > (π+a)/2; the point 0 gives 0, which is larger iff t > a+π/2. So the support functions H_a, H'_a of K_a, K'_a are

H_a = 1 on [0,a], cos(θ−a) on [a,(π+a)/2], −cos θ on [(π+a)/2,π]; H'_a = 1 on [0,a], cos(θ−a) on [a,a+π/2], 0 on [a+π/2,π],

and by s = E x(u) the function in the definition of E_m is 1+⟨s(K_a),e⟩ = |s(K_a)−(−e)|, the one of E'_m is ⟨s(K'_a),e⟩ = |s(K'_a)−0|. For 0 < a ≤ π/2 the body K_a lies in the unit ball and contains ±e, so its circumradius is 1. For 0 < a ≤ π/6 diam K'_a = 1, since two points of cap_a have a distance ≤ 2 sin a ≤ 1. Since ⟨x(u),e⟩ ≤ 1, with x(u) = −e resp. 0 on a set of positive measure, E_m < 2 and E'_m < 1. (For a = 0 the values are 1 and ½.)

*Proof of (R).* Let K ⊂ B(0,1), s ≠ Y, e = (s−Y)/|s−Y|.
Step 1. By 2.1 we may replace K by K̄ ⊂ B(0,1) and Y by its mean Ȳ = −ye ∈ K̄, y = −⟨Y,e⟩ ∈ [−1,1]; ⟨s−Y,e⟩ is not changed. Let K' = conv(K̄∪{−e}), h' = max(h,−u_1), h = h_{K̄}. If h'(u) > h(u), then −u_1 > h(u) ≥ ⟨Ȳ,u⟩ = −yu_1, so u_1 < 0 and h'−h ≤ (1−y)|u_1|. Hence ⟨s(K')−s(K̄),e⟩ = mE(h'−h)u_1 ≥ −(1−y)mE u_1²1_{u_1<0} = −(1−y)/2, and ⟨s(K'),e⟩+1 ≥ ⟨s(K̄),e⟩+y+(1−y)/2 ≥ ⟨s−Y,e⟩. So it is enough to show 1+⟨s(K),e⟩ ≤ E_m for bodies that are invariant under rotations about e and satisfy −e ∈ K ⊂ B(0,1), that is, for their function H (2.1): −cos θ ≤ H(θ) ≤ 1.

Step 2 (choice of a). Let θ_a = (π+a)/2, Q(a) = ∫_a^{θ_a}sin(τ−a)ω(τ)dτ, ω(τ) = cos τ sin^{m−2}τ. Q(0) = ∫_0^{π/2}cos τ sin^{m−1}τ dτ = 1/m > 0, and Q(π/2) = ∫_{π/2}^{3π/4}sin(τ−π/2)ω(τ)dτ < 0. Fix a ∈ (0,π/2) with Q(a) = 0.

Step 3 (the multiplier). Let G(θ) = −∫_θ^{θ_a}sin(τ−θ)ω(τ)dτ on [a,θ_a], G = 0 on [0,a] and on [θ_a,π], extended evenly. Then G''+G = −ω on (a,θ_a), G(θ_a) = G'(θ_a) = 0, G(a) = −Q(a) = 0.
*G ≥ 0.* Let φ(θ) = sin(θ_a−θ); it is positive on [a,θ_a), because θ_a−a = (π−a)/2 < π. Let g = G/φ. Then (φ²g')' = φ(G''+G) = −φω, and φ²g' = φG'−φ'G → 0 at θ_a. So φ²g'(θ) = q(θ) := ∫_θ^{θ_a}φω dτ. On [π/2,θ_a) we have ω ≤ 0, so q ≤ 0; on [a,π/2] q' = −φω ≤ 0, so q is nonincreasing. So g first increases and then decreases on [a,θ_a) (one of the two parts may be empty). As g(a) = 0 and g → 0 at θ_a, g ≥ 0. In particular γ := G'(a+) = φ(a)g'(a) ≥ 0.
So on the circle G''+G = −ω1_{a<|θ|<θ_a}+γ(δ_a+δ_{−a}); there is no atom at ±θ_a.

Step 4 (conclusion). By (2.1) ∫_a^{θ_a}Hω ≤ γH(a) ≤ γ. As ω ≥ 0 on [0,a] and H ≤ 1, ∫_0^aHω ≤ ∫_0^aω. As ω ≤ 0 on [θ_a,π] and H ≥ −cos θ, ∫_{θ_a}^πHω ≤ −∫_{θ_a}^πcos θ ω. The sum of the three bounds does not depend on H. For H = H_a all three are equalities: H_a(a) = 1, and the measure H_a''+H_a lives on {|θ| ≤ a} ∪ {±θ_a}, where G = 0. So ∫_0^πHω ≤ ∫_0^πH_aω, and by (2.2) 1+⟨s(K),e⟩ ≤ 1+⟨s(K_a),e⟩ ≤ E_m. Since K_a itself is admissible, E_m is the exact maximum. ∎

*Proof of (D).* Let Y = 0, s ≠ 0, e = s/|s|. By 2.1 we may assume that K is invariant under rotations about e: K̄ contains 0, and its width in each direction is a mean of widths of K, so diam K̄ ≤ 1. So the function H satisfies H ≥ 0 and H(θ)+H(π−θ) ≤ 1.
For 0 ≤ a ≤ π/6 let θ_a = a+π/2 and Q(a) = ∫_a^{θ_a}sin(τ−a)ω(τ)dτ; Q(0) = 1/m > 0. If Q has a zero in (0,π/6], let a be such a zero and κ = 0. Otherwise Q > 0 on [0,π/6], and we put a = π/6, κ = Q(a)/cos a > 0. Let
G(θ) = −∫_θ^{θ_a}sin(τ−θ)ω(τ)dτ+κ(cos θ)_+ on [a,θ_a], G = 0 on the rest of [0,π], extended evenly.
Then G(a) = −Q(a)+κcos a = 0, G(θ_a) = G'(θ_a) = 0, and G''+G = −ω+κδ_{π/2} on (a,θ_a).
*G ≥ 0.* As in Step 3 with φ(θ) = sin(θ_a−θ) = cos(θ−a): now φ²g'(θ) = q(θ) = ∫_θ^{θ_a}φω dτ−κφ(π/2)1_{θ<π/2}. Again q ≤ 0 on [π/2,θ_a), its value at π/2−0 is ≤ 0, and q is nonincreasing on [a,π/2). So g increases first and then decreases, g(a) = 0 = g(θ_a−0), hence G ≥ 0 and γ := G'(a+) ≥ 0.
By (2.1) ∫_a^{θ_a}Hω ≤ γH(a)+κH(π/2) ≤ γ+κ/2, because H(a) ≤ 1 and 2H(π/2) ≤ 1. Moreover ∫_0^aHω ≤ ∫_0^aω and ∫_{θ_a}^πHω ≤ 0. For H = H'_a these are equalities: H'_a(a) = 1; if κ > 0, then a = π/6 and H'_a(π/2) = sin a = ½; and H'_a''+H'_a lives on {|θ| ≤ a}∪{±θ_a}. So ⟨s(K),e⟩ ≤ ⟨s(K'_a),e⟩ ≤ E'_m. Since K'_a is admissible (a ≤ π/6), E'_m is the exact maximum. ∎ **Theorem 3(a) PROVED** (scale R = 1 resp. D = 1).

## 5. Theorem 3(b)
*Flat bodies.* Let L ⊂ R^{d−1}×{0} be a convex body of R^{d−1}. For u ∈ S^{d−1} the support point of L depends only on the direction of the projection u' of u to R^{d−1}, and u'/|u'| is uniformly distributed on S^{d−2}. So the Steiner point of L in R^d (mean of the support points) is the Steiner point of L in R^{d−1}. (5.1)
*Continuity.* By s = dE h(u)u, |s(K)−s(L)| ≤ d·sup|h_K−h_L|; R and D are also continuous in the Hausdorff metric.
Let L be a convex body in R^{d−1} (d−1 ≥ 2), Y ∈ L and f(x) = 1−|x−Y|/(4 diam L), a concave function with ¾ ≤ f ≤ 1 on L and f = 1 only at Y. For 0 < ε < 1 let
K_ε = {(x,z): x ∈ L, |z| ≤ εf(x)}, a convex body in R^d, K_ε → L×{0} for ε → 0.
*The centres of the largest balls tend to (Y,0).* Let q be an interior point of L, B(q,ρ) ⊂ L, ρ ≤ 1, and x_ε = Y+(ε/ρ)(q−Y) for ε < ρ. By convexity B(x_ε,ε) ⊂ L in R^{d−1}. On this ball f ≥ 1−Cε, C = C(L,q,ρ). So K_ε contains the ball with the centre (x_ε,0) and the radius ε(1−Cε). If (x,z) is the centre of a ball of maximal radius t in K_ε, the vertical chord through it gives t ≤ εf(x); so f(x) ≥ 1−Cε, |x−Y| ≤ 4Cε diam L, and |z| ≤ ε.
So |s(K_ε)−i(K_ε)| → |s(L)−Y|, for every choice of the centres i(K_ε), and R(K_ε) → R(L), D(K_ε) → D(L).
With m = d−1, L = K_a, Y = −e and the angle a > 0 for which the maximum in E_{d−1} is attained (a = 0 gives only the value 1, and E_m > 1, because the derivative of the function at a = 0 is c_m·1 > 0, see 6.3), R(L) = 1, we get sup|s−i|/R ≥ E_{d−1}. With L = K'_a, Y = 0, D(L) = 1 and the angle a ∈ (0,π/6] of the maximum in E'_{d−1} we get sup|s−i|/D ≥ E'_{d−1}. ∎ **PROVED.**

## 6. Theorem 3(c)
### 6.1 A form of Steinhagen's theorem with control of the asymmetry
Let N = N_d = 4d for odd d, N_d = 4(d+1) for even d.

**Lemma 3.** Let K ⊂ R^d be a convex body and B(i,r) a ball of maximal radius in K. There are a unit vector v and y ∈ [0,½] such that with τ = (1/N+y²)^{−1/2} and suitable α, β ≥ 0: −α ≤ ⟨x−i,v⟩ ≤ β for x ∈ K, α+β ≤ τr, max(α,β) ≤ (½+y)τr.
*Proof.* Let i = 0. The set 𝒩 = {u ∈ S^{d−1}: h_K(u) = r} is compact, and 0 ∈ conv 𝒩: otherwise ⟨z,u⟩ < 0 on 𝒩 for some z, and for small t > 0 the function h_{K−tz}(u) = h_K(u)−t⟨z,u⟩ is > r on the whole sphere, so K contains a larger ball with the centre tz. By Carathéodory Σ_{j≤n}λ_ju_j = 0 with u_j ∈ 𝒩, λ_j > 0, Σλ_j = 1, 2 ≤ n ≤ d+1. For I ⊂ {1,…,n} let v_I = Σ_Iλ_ju_j = −Σ_{I^c}λ_ju_j, λ_I = Σ_Iλ_j. As ⟨x,u_j⟩ ≤ r on K, −(1−λ_I)r ≤ ⟨x,v_I⟩ ≤ λ_Ir on K. If v_I ≠ 0 we get the claim for v = v_I/|v_I|, β = λ_Ir/|v_I|, α = (1−λ_I)r/|v_I|, y = |λ_I−½|, provided that
(6.1) |v_I|² ≥ 1/N+(λ_I−½)².
*Such an I exists.* Let I be a random subset with k elements, uniformly distributed, p_1 = k/n, p_2 = k(k−1)/(n(n−1)), Λ = Σλ_j². As Σ_{j≠l}λ_jλ_l⟨u_j,u_l⟩ = −Λ and Σ_{j≠l}λ_jλ_l = 1−Λ: E|v_I|² = (p_1−p_2)Λ, E(λ_I−k/n)² = p_1Λ+p_2(1−Λ)−p_1² = (p_1−p_2)(Λ−1/n), where p_1−p_2 = k(n−k)/(n(n−1)). So E[|v_I|²−(λ_I−k/n)²] = k(n−k)/(n²(n−1)).
n even, k = n/2: the right side is 1/(4(n−1)) and k/n = ½. n odd, k = (n−1)/2: E[|v_I|²−(λ_I−½)²] = (n+1)/(4n²)−1/(4n²) = 1/(4n), since Eλ_I = k/n = ½−1/(2n). If d is odd, then n−1 ≤ d for even n and n ≤ d for odd n; if d is even, n ≤ d+1 in both cases. So the mean of |v_I|²−(λ_I−½)² is ≥ 1/N, and (6.1) holds for some I. ∎

### 6.2 Bodies in a slab
**Lemma 4.** Let K, i, r, v, α, β be as in Lemma 3, P the orthogonal projection to v^⊥, L = P(K−i) ⊂ v^⊥ ≅ R^{d−1}, e ⊥ v a unit vector. Then ⟨s−i,e⟩ ≤ ⟨s(L),e⟩+(α+β)/(2π).
*Proof.* Let k = h_{K−i} and write u = (u',u_v), u_v = ⟨u,v⟩. For x ∈ K−i ⟨x,u⟩ ≤ h_L(u')+max(βu_v,−αu_v), and the sum of the last terms for ±u_v is (α+β)|u_v|. On the other hand a point x with ⟨x,u'⟩ = h_L(u') shows k(u',u_v)+k(u',−u_v) ≥ 2h_L(u'). So the mean k_1 of k(u',±u_v) satisfies h_L(u') ≤ k_1 ≤ h_L(u')+½(α+β)|u_v|. Hence ⟨s−i,e⟩ = dE k⟨u,e⟩ = dE k_1⟨u',e⟩ ≤ dE h_L(u')⟨u',e⟩+½(α+β)dE|u_v|⟨u,e⟩_+. The first term is ⟨s(L),e⟩ by (5.1). For a Gaussian vector g 2/π = E|g_1g_2| = E|g|²E|u_1u_2|, so E|u_v|⟨u,e⟩_+ = ½·2/(πd). ∎

### 6.3 The finite computation
Let F_m(a), P_m(a) be the functions in the definitions of E_m and E'_m. With t = (π+a)/2, sin t = cos(a/2):
F_m'(a) = c_m[cos^m(a/2) − sin a ∫_a^{(π+a)/2}sin^{m−2}], P_m'(a) = c_m[cos^{m−1}a − sin a ∫_a^{a+π/2}sin^{m−2}].
For 2 ≤ m ≤ 7 c_m ≤ 15/16 (c_2,…,c_7 = 1/π, 1/2, 2/π, 3/4, 8/(3π), 15/16), and c_m times each of the integrals is ≤ 1. So |F_m'|, |P_m'| ≤ 1, and the maximum exceeds the maximum over a grid with the step δ by at most δ/2. The program `n121_thm34_blind_code/check_c.py` (md5 ceae71c73045cbfccebd363ec8b0ec7d, output check_c.out) evaluates the closed forms on grids with 2001 points in interval arithmetic and proves:

| m | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|
| E_m ∈ | [1.115325, 1.115718] | [1.201716, 1.202108] | [1.269874, 1.270267] | [1.325419, 1.325811] | [1.371726, 1.372118] | [1.411009, 1.411401] |
| E'_m ∈ | [0.592168, 0.592299] | [0.654006, 0.654137] | [0.698271, 0.698402] | [0.731290, 0.731421] | [0.756723, 0.756854] | [0.777027, 0.777158] |

**Finite statement proved by the program.** Let A_0 = 1−√N_d/(2π) and κ_d = 2A_0/(A_0²+N_d/4+1). For d = 3, 4, 5, 6, 7
(6.2) E_d − E_{d−1} < κ_dE_{d−1} and E'_d − E'_{d−1} < κ_dE'_{d−1}.
(Upper bounds for the left sides / lower bounds for the right sides: E: 0.0868/0.2382, 0.0686/0.1138, 0.0560/0.1203, 0.0467/0.0521, 0.0397/0.0539; E': 0.0620/0.1264, 0.0444/0.0619, 0.0332/0.0661, 0.0256/0.0287, 0.0205/0.0297.) With the values of the table (6.2) can also be checked by hand.

### 6.4 Proof of Theorem 3(c)
Let 3 ≤ d ≤ 7, K ⊂ R^d a convex body with R = 1 (case R) or D = 1 (case D), B(i,r) any ball of maximal radius in K; let E, E_+ denote E_{d−1}, E_d in the case R and E'_{d−1}, E'_d in the case D. We show |s−i| < E.

*Case 1: r > E_+−E.* We may assume s ≠ i. Let e = (s−i)/|s−i|. The point Y = i−re lies in K, so by Proposition A |s−i|+r = |s−Y| ≤ E_+, and |s−i| ≤ E_+−r < E.

*Case 2: r ≤ E_+−E.* Take v, y, τ, α, β from Lemma 3 and L from Lemma 4. L contains the ball of v^⊥ with the centre 0 and the radius r; it lies in a ball of radius 1 (case R) or has a diameter ≤ 1 (case D). For every unit vector e ⊥ v the point −re lies in L, and Proposition A in dimension m = d−1 ≥ 2 gives ⟨s(L),e⟩+r ≤ E. So by Lemma 4 ⟨s−i,e⟩ ≤ E−r+τr/(2π) = E−rA, A = 1−τ/(2π), for all unit vectors e ⊥ v, that is |P(s−i)| ≤ E−rA. Since s ∈ K, |⟨s−i,v⟩| ≤ max(α,β) ≤ rB, B = (½+y)τ. So
|s−i|² ≤ (E−rA)²+r²B² = E²−r(2EA−r(A²+B²)).
Here τ ≤ √N_d, so A_0 ≤ A ≤ 1 (A_0 > 0 since √28 < 2π), and by the Cauchy–Schwarz inequality (½+y)² = (½√N·N^{−1/2}+1·y)² ≤ (N/4+1)(1/N+y²), so B² ≤ N/4+1 =: C. As A ↦ A/(A²+C) increases on [0,√C] and C ≥ 4, 2A/(A²+B²) ≥ 2A_0/(A_0²+C) = κ_d. By (6.2) r ≤ E_+−E < κ_dE ≤ 2EA/(A²+B²), and r > 0. Hence |s−i|² < E². ∎

By Theorem 3(b) both constants are best possible, and they are not attained. **PROVED** (computer-assisted only in (6.2)).

*Remarks.* (1) The step with one real variable is not needed here: the variable y and the inradius r are removed by hand, and only the ten numerical inequalities (6.2) remain. (2) For d ≥ 8 this argument fails in the case R; the claim is not decided by it.

**Used without proof:** Jung's theorem; monotonicity of the surface area for convex bodies; polynomial expansion of volume and surface area by mixed volumes; the coarea formula; Carathéodory's theorem. Linhart's inequality and Steinhagen's theorem (in the weaker form of Lemma 3) are proved above.
**Checks:** the values of E_m, E'_m as maxima over all admissible bodies were compared with a discretized linear program for m = 2, 3, 5, 7 (agreement to 4 decimals; this is only a test, not part of the proof).
**Level:** 1 (from the statements only).
