Curated by Paata Ivanisvili

# N060, question 1, Part A: blind reconstruction (level 1)

Statements: EX/blind_inputs/n060_R_blind_statements.md, md5 04856545f1681c8d93c8feecf106d6fc.
Started: Tuesday 29 December 2026, 11:47 PM PT. Part A finished: Wednesday 30 December 2026, 12:02 AM PT. Level: 1. Read: the statements; of the sheet N060 the statement, the previous results and the first items of the progress section (up to the beginning of item (3)). Not opened: paper/reflectionless-products, targets/reflectionless-full-description, n060_*audit*.

| Statement | Status |
|---|---|
| S1 | **DISPROVED** for every d ≥ 2 and every s ∈ (d−1,d). Two different counterexamples: two orthogonal hyperplanes with the density \|t\|^a (Theorem 1), undulated curves (Theorem 3) |
| S2 | **PROVED** (computed): diagonal. Density modes: multiplier A(mk) > 0, never in the kernel. Height modes (m odd): multiplier B(mk), B strictly increasing with exactly one zero q_*(s). Kernel ≠ 0 iff k = q_*/m, m odd; dimension 1 |
| S3 | **PROVED: yes**, for every s ∈ (1,2): a bifurcating branch at k = q_*(s) (Theorem 3) |
| U1 (Part B) | **PROVED** (computed): singular iff ζ ≢ 0 and mk = q(ζ); largest k with m = 1: q_*(s), at ζ = π; kernel of dimension 1 up to the vertical translation, 2 with it (Theorem 4) |
| U2 (Part B) | **PROVED: true**; dimension L+1 modulo vertical translations (Theorem 5) |

By-product with proof (Part 1, last remark): m ≥ 2 lines through a point with equal angles and the density |x|^{a_m} are reflectionless. The whole text was read again after writing; nobody else has checked it. No number is used in the proofs. Quoted theorem: Crandall-Rabinowitz 1971, Theorem 1.7. Everything else is proved here.

## 0. The pairing and a criterion

K(x) = x/|x|^{s+1}. For f ∈ Lip_0(R^d) with ∫ f dμ = 0 take ψ ∈ Lip_0 with ψ = 1 near supp f and near a fixed point y_0. By the definition on the sheet

(0.1)  ⟨R(fμ),1⟩_μ = ½∬ K(x−y)[f(y)ψ(x) − ψ(y)f(x)] dμ(x)dμ(y) + ∫ (1−ψ(x)) ∫ K(x−y) f(y) dμ(y) dμ(x).

The right side does not depend on ψ: if χ ∈ Lip_0 vanishes near supp f, then ½∬K(x−y)[f(y)χ(x) − χ(y)f(x)] = ∬K(x−y)f(y)χ(x).

**Lemma 1 (criterion).** Let μ be diffuse with restricted growth. For 0 < ε < 1 let S_ε ⊂ R^d×R^d be symmetric measurable sets that increase for ε ↓ 0, whose union has full μ×μ measure, with |x−y| ≥ c(ε) > 0 on S_ε. For a ball B, ψ ∈ Lip_0 with ψ = 1 near B, and y_0 ∈ B put
Φ_ε(y) = ∫_{x: (x,y)∈S_ε} ψ(x)K(x−y) dμ(x) + ∫ (1−ψ(x))[K(x−y) − K(x−y_0)] dμ(x).
Suppose that for every ball B there are such ψ and y_0, a function H ∈ L¹(μ|B) and a vector c (not depending on y) with |Φ_ε| ≤ H on B for small ε and Φ_ε(y) → c for μ-almost every y ∈ B. Then μ is reflectionless.

*Proof.* Let supp f ⊂ B. |f(y)ψ(x) − ψ(y)f(x)| ≤ C|x−y| with compact support in (x,y), so the first integral in (0.1) converges absolutely, because μ is diffuse. By dominated convergence it is the limit for ε → 0 of the integrals over S_ε. On S_ε the two parts of the integrand are separately integrable, and since S_ε is symmetric and K is odd, they give the same contribution. So the first integral is lim_ε ∫ f(y) ∫_{(x,y)∈S_ε} ψ(x)K(x−y) dμ(x) dμ(y). In the second integral of (0.1) we may replace K(x−y) by K(x−y) − K(x−y_0), as ∫ f dμ = 0. For y ∈ supp f and x ∈ supp(1−ψ) this difference is at most C(1+|x|)^{−s−1}. So Fubini's theorem applies by restricted growth. The sum is lim_ε ∫ f Φ_ε dμ = c ∫ f dμ = 0. ∎

**Lemma 2 (lifting).** Let d ≥ 3, d−1 < s < d, s' = s−d+2 ∈ (1,2). Let ν be a measure on R² that is diffuse with restricted growth for s' and satisfies the hypothesis of Lemma 1 for s' with sets S_ε. Then μ = m_{d−2} ⊗ ν on R^{d−2}×R² is diffuse with restricted growth and reflectionless for s.

*Proof.* Write x = (x',x''). For x'' ≠ 0, scaling and oddness give
(0.2)  ∫_{R^{d−2}} K_s(x',x'') dx' = (0, c_* K_{s'}(x'')), c_* = ∫_{R^{d−2}} (1+|w|²)^{−(s+1)/2} dw,
absolutely convergent since s > d−2. In the same way ∫ |(x',x'')|^{1−s}dx' = C|x''|^{1−s'} (as s−1 > d−2) and ∫ |(x',x'')|^{−s−1}dx' = C|x''|^{−s'−1}. So μ is diffuse, and it has restricted growth (for |x''| ≥ 1/2 use the last formula; for |x''| < 1/2 and |x| ≥ 1 we have |x'| ≥ 1/2, and ∫_{|x'|≥1/2} |x'|^{−s−1}dx' < ∞).
Use Lemma 1 with S̃_ε = {(x,y): (x'',y'') ∈ S_ε}. Let B be a ball in R^d, ψ and y_0 any admissible choice for B, and let ψ_2, y_0'', H, c belong to ν and a ball B'' that contains the projection of B. If we restrict the second integral in Φ̃_ε also to S̃_ε, the error is bounded for y ∈ B and tends to 0 for almost every y. So up to o(1)
Φ̃_ε(y) = ∫_{(x,y)∈S̃_ε} [K_s(x−y) − (1−ψ(x))K_s(x−y_0)] dμ(x) = ∫_{(x'',y'')∈S_ε} [(0,c_*K_{s'}(x''−y'')) − Ξ(x'')] dν(x''),
with the R^d-valued function Ξ(x'') = ∫ (1−ψ(x))K_s(x−y_0) dx' (Fubini is allowed, since the first bracket is bounded on bounded parts of S̃_ε and O(|x|^{−s−1}) at infinity). Let Δ = (0,c_*(1−ψ_2)K_{s'}(·−y_0'')) − Ξ. This function is bounded. For large |x''| both cut-offs vanish, and by (0.2) Δ is (0, c_* times the difference of two values of K_{s'} at points whose distance is bounded), so |Δ| ≤ C|x''|^{−s'−1}. Hence Δ ∈ L¹(ν), and Φ̃_ε(y) = (0,c_*Φ_ε(y'')) + ∫_{(x'',y'')∈S_ε} Δ dν + o(1) → (0,c_*c) + ∫ Δ dν, a constant, with the majorant C(1+H(y'')). ∎

## 1. S1 is false for all d ≥ 2 and all s ∈ (d−1,d)

**Theorem 1.** Let 1 < s < 2. There is a ∈ (0,s) such that the measure
μ_a = |x_1|^a dx_1 on the line {x_2 = 0} plus |x_2|^a dx_2 on the line {x_1 = 0}
in R² is diffuse, has restricted growth and is reflectionless for the s-Riesz transform. For d ≥ 3 and d−1 < s < d the measure m_{d−2} ⊗ μ_a, with a = a(s−d+2), has the same properties in R^d. None of these measures is, up to a rigid motion, a product m_{d−1} × ν, and none is invariant under the rotations about a point.

*Proof.* (i) *Admissibility.* 1−s > −1 and a > 0, so μ_a is diffuse. ∫_{|x|≥1}|x|^{−s−1}dμ_a = 4∫_1^∞ t^{a−s−1}dt < ∞ for a < s.

(ii) *The field.* It is enough to consider balls B with the centre 0. Use Lemma 1 with S_ε = {|x−y| > ε} (a diffuse measure has no atoms), y_0 = 0, and a radial ψ with ψ = 1 on a large ball around 0. As μ_a is invariant under x ↦ −x, ∫_{|x|<N}(1−ψ(x))K(x)dμ_a = 0. So Φ_ε(y) = lim_{N→∞} ∫_{|x|<N, |x−y|>ε} K(x−y)dμ_a(x). Let y = (r,0), r > 0. The second component is 0 by the symmetry x_2 ↦ −x_2. For the first one put x = (rτ,0) or (0,rτ), and v = |1−τ| in the first case. For a < s the difference of the upper limits N/r ± 1 of v does not matter for N → ∞, and we get
(1.1)  Φ_ε(y) = −r^{a+1−s}(T_{ε/r}, 0), T_κ = ∫_κ^∞ v^{−s}[|1−v|^a − (1+v)^a]dv + ∫_{1+τ²>κ²} |τ|^a(1+τ²)^{−(s+1)/2}dτ.
The first integrand is O(v^{1−s}) for v → 0 and O(v^{a−1−s}) for v → ∞, the second is O(|τ|^{a−s−1}). So |T_κ| ≤ C for all κ > 0, and T_κ → T(a) := T_0 for κ → 0. Hence |Φ_ε(y)| ≤ C|y|^{a+1−s}, and this is in L¹_loc(μ_a), since 2a+1−s > −1. By symmetry the same holds for all y ≠ 0 in the support. *So μ_a is reflectionless if T(a) = 0.*

(iii) *A zero of T.* T is continuous on [0,s) by dominated convergence. T(0) = 2∫_0^∞(1+τ²)^{−(s+1)/2}dτ > 0, because the first bracket is 0 for a = 0. Let a ↑ s. For v ≥ 2 and a > 1 we have (v+1)^a − (v−1)^a = ∫_{v−1}^{v+1} a w^{a−1}dw ≥ 2a(v−1)^{a−1}, and (1+τ²)^{−(s+1)/2} ≤ τ^{−s−1}. So for every V ≥ 2, with a constant C_V that does not depend on a ∈ (1,s),
T(a) ≤ C_V − 2[a(1−1/V)^{a−1} − 1] ∫_V^∞ v^{a−1−s}dv.
Since s > 1, we can fix V with s(1−1/V)^{s−1} > 1. For a near s the square bracket is bounded below by a positive number, and the integral is V^{a−s}/(s−a) → ∞. So T(a) → −∞ for a ↑ s, and T has a zero in (0,s).

(iv) *Dimension d ≥ 3:* Lemma 2, since by (ii) μ_a satisfies the hypothesis of Lemma 1.

(v) *New examples.* The support is the union of two orthogonal hyperplanes Π_1, Π_2 (lines if d = 2). A translation that preserves Π_1 ∪ Π_2 preserves Π_1 and Π_2, so these translations form a group of dimension d−2. The support of a product m_{d−1} × ν is invariant under a (d−1)-dimensional group of translations. If μ were invariant under the rotations about p, then its support would contain, with a point q ≠ p, the sphere |x−p| = |q−p|, but Π_1 ∪ Π_2 contains no sphere of positive radius. ∎

*Remark.* The mirror symmetry kills the normal forces, and the growing density |t|^a balances the repulsion of the crossing. The zero can be found from T(a) = Γ(a+1)Γ(s−a−1)Γ(1−s)π^{−1}[sin πs + sin πa − sin π(s−a)] + B((a+1)/2,(s−a)/2); for s = 3/2, a ≈ 0.3723 (not used). A second counterexample, with disjoint C^{1,τ} curves, is S3 with Lemma 2.

*More examples (by-product).* For every m ≥ 2 let Λ_m be the union of m lines through 0 with equal angles π/m. For every s ∈ (1,2) there is a_m ∈ (0,s) such that the measure with the density |x|^{a_m} on Λ_m is reflectionless. *Proof.* Λ_m is invariant under the reflection in each of its lines, so the normal component of the field is 0. For the tangential one, (1.1) holds with
T(a) = ∫_0^∞ v^{−s}[|1−v|^a − (1+v)^a]dv + Σ_{l=1}^{m−1} lim_{N→∞}∫_{−N}^{N} (1−τ cos φ_l)(1−2τ cos φ_l+τ²)^{−(s+1)/2}|τ|^a dτ, φ_l = πl/m,
and again |T_κ| ≤ C (the asymmetric part of the cut-off on the other lines has a length O(1) at |τ| ≈ κ and contributes O(κ^{a−s})). For a = 0 the l-th integral is the component along the first line of the field of a uniform line at the distance sin φ_l, that is κ_s(sin φ_l)^{1−s} sin φ_l > 0, κ_s = ∫(1+w²)^{−(s+1)/2}dw; so T(0) > 0. For τ → ∞ the sum of the integrands at τ and −τ is 2(1−(s+1)cos²φ_l)τ^{a−s−1} + O(τ^{a−s−3}), and the first bracket is −2a v^{a−1} + O(v^{a−3}). As Σ_{l=0}^{m−1}cos²φ_l = m/2, the coefficients of the tail ∫τ^{a−s−1}dτ add up, for a → s, to −2s + 2(m−1) − 2(s+1)(m/2−1) = m(1−s) < 0. So T(a) → −∞ for a ↑ s, and T has a zero. ∎

## 2. S2: the linearization

Notation: 1 < s < 2, β = s−1 ∈ (0,1); K_1(u,Y) = u(u²+Y²)^{−(s+1)/2}, K_2(u,Y) = Y(u²+Y²)^{−(s+1)/2}; κ_s = ∫_R(1+w²)^{−(s+1)/2}dw; G_s = √π/(2Γ((s+1)/2)). Γ_j is the curve y = j + h(kx+jπ). As h(θ+jπ) = (−1)^j h(θ), σ(θ+jπ) = σ(θ), the field at the point of Γ_0 with the parameter θ = kx is, with v = k(x−x'),

(2.1)  F(h,σ,k)(θ) = lim_{J→∞} Σ_{|j|≤J} p.v.∫_R K(v/k, η_j − j)(1+σ(θ−v)) dv/k,  η_j(θ,v) = h(θ) − (−1)^j h(θ−v).

(Convergence and differentiability are proved in Part 3; the density is with respect to dx, as in the statement.) F(0,0,k) = 0. K_1 is even in Y, K_2 is odd in Y, η_j = η_{−j}. So in the pairs (j,−j) the first order contribution of h to F_1 and that of σ to F_2 cancel, and for j = 0 they are 0. Hence DF(0,0,k)(h,σ) = (L_1σ, L_2h) with
L_1σ(θ) = Σ_j ∫ K_1(u,j) σ(θ−ku) du,  L_2h(θ) = Σ_j ∫ ∂_YK_2(u,j)[h(θ) − (−1)^j h(θ−ku)] du,  ∂_YK_2 = (u²−sY²)(u²+Y²)^{−(s+3)/2}
(principal values for j = 0). K_1 is odd and ∂_YK_2 is even in u. Therefore

(2.2)  L_1 cos(mθ) = A(mk) sin(mθ) (m ≥ 2 even),  L_2 cos(mθ) = B(mk) cos(mθ) (m ≥ 1 odd),
A(q) = Σ_{j∈Z} ∫ K_1(u,j) sin(qu) du,
B(q) = ∫ |u|^{−s−1}(1−cos qu) du + 2Σ_{j≥1}(b_j(0) − (−1)^j b_j(q)),  b_j(q) = ∫ (u²−sj²)(u²+j²)^{−(s+3)/2} cos(qu) du.

**Proposition 2.** (a) A(q) > 0 for all q > 0. (b) B is continuous on [0,∞) and C¹ on (0,∞), B(0) = −4βκ_s Σ_{j≥1 odd} j^{−s} < 0, B' > 0 on (0,∞), and B(q) → ∞ for q → ∞. So B has exactly one zero q_* = q_*(s) > 0.

*Proof.* Let g(q,Y) = ∫ u sin(qu)(u²+Y²)^{−(s+1)/2}du. From (u²+Y²)^{−(s+1)/2} = Γ((s+1)/2)^{−1}∫_0^∞ λ^{(s−1)/2}e^{−λ(u²+Y²)}dλ and ∫ u sin(qu)e^{−λu²}du = (q/2λ)(π/λ)^{1/2}e^{−q²/4λ} we get (Fubini: ∫|u sin qu|(u²+Y²)^{−(s+1)/2}du < ∞ for all real Y, as 1 < s < 2)
(2.3)  g(q,Y) = G_s q ∫_0^∞ λ^{(s−4)/2} e^{−λY²−q²/4λ} dλ.
(a) A(q) = Σ_j g(q,j), and every term is positive. The sum is finite, since Σ_j e^{−λj²} ≤ 1+(π/λ)^{1/2} and (s−4)/2 < −1.
(b) ∫ Y(u²+Y²)^{−(s+1)/2}du = κ_sY^{1−s} for Y > 0, hence b_j(0) = −βκ_s j^{−s}, and |b_j(q)| ≤ C j^{−s}. So the sum in B converges uniformly and is bounded, B is continuous, and B(0) = 2Σ(1−(−1)^j)b_j(0). The first integral is a positive multiple of q^s. This gives the value at 0 and the limit at ∞.
Since ∂_Y[Y·u(u²+Y²)^{−(s+1)/2}] = u(u²−sY²)(u²+Y²)^{−(s+3)/2}, we have −b_j'(q) = ∂_Y[Y g(q,Y)] at Y = j, and the derivative of the first integral in B is ∫|u|^{−s−1}u sin(qu)du = g(q,0) = ∂_Y[Y g(q,Y)] at Y = 0. By (2.3), ∂_Y[Yg] = G_s q∫_0^∞ λ^{(s−4)/2}(1−2λY²)e^{−λY²−q²/4λ}dλ. As Σ_j|1−2λj²|e^{−λj²} ≤ C(1+λ^{−1/2}), the series may be differentiated term by term, and
(2.4)  B'(q) = G_s q ∫_0^∞ λ^{(s−4)/2} e^{−q²/4λ} Θ(λ) dλ,  Θ(λ) = Σ_{j∈Z}(−1)^j(1−2λj²)e^{−λj²} = 2√λ · d/dλ [√λ Σ_{j∈Z}(−1)^j e^{−λj²}].
By Poisson summation √λ Σ_j(−1)^j e^{−λj²} = √π Σ_{n∈Z} e^{−π²(2n+1)²/(4λ)}. Every term on the right is strictly increasing in λ. So Θ > 0 and B' > 0. ∎

**Answer to S2.** The linearization is diagonal: cos(mθ) in h gives B(mk)cos(mθ) in F_2 (m odd), cos(mθ) in σ gives A(mk)sin(mθ) in F_1 (m even ≥ 2), and there are no other terms. The density modes are never in the kernel. The kernel is not {0} exactly for k = q_*/m with m = 1,3,5,…; then it has **dimension 1** and is spanned by (h,σ) = (cos mθ, 0). (For m odd, k = q_*/m with cos mθ gives the same curves as k = q_* with cos θ. So there is essentially one exceptional value, k = q_*(s).) Here a pair in the kernel has the Fourier coefficients A(mk)σ_m = 0 and B(mk)h_m = 0, and mk = q_* has at most one solution m.

*Not used in proofs:* q_*(1.1) ≈ 2.3111, q_*(1.5) ≈ 1.8582, q_*(1.9) ≈ 0.9430 (Bessel form of B, compared with direct quadrature).

## 3. S3: yes, for every s ∈ (1,2)

**Spaces.** Fix γ ∈ (0,1−β) and τ = β+γ ∈ (β,1). T = R/2πZ. ‖F‖_{C^{0,γ}} = sup|F| + sup_{θ≠θ'}|F(θ)−F(θ')||θ−θ'|^{−γ} is submultiplicative. X = X_1×X_2: h ∈ C^{1,τ}(T) even with h(θ+π) = −h(θ); σ ∈ C^{0,τ}(T) even, π-periodic, ∫σ = 0. Y = Y_1×Y_2: F_1 ∈ C^{0,γ}(T) odd and π-periodic; F_2 ∈ C^{0,γ}(T) even with F_2(θ+π) = −F_2(θ).

**Lemma 3 (the curve itself).** For h_1,…,h_n ∈ C^{1,τ}(T), ρ ∈ C^{0,τ}(T) let D_i(θ,v) = (h_i(θ)−h_i(θ−v))/v, P(θ,v) = D_1⋯D_n ρ(θ−v), P(θ,0) = h_1'(θ)⋯h_n'(θ)ρ(θ), and
T_n(h_1,…,h_n;ρ)(θ) = ∫_R sign(v)|v|^{−s}[P(θ,v) − 1_{|v|<1}P(θ,0)]dv = p.v.∫_R sign(v)|v|^{−s}P(θ,v)dv.
Then ‖T_n‖_{C^{0,γ}} ≤ C(n+1)M, M = ∏‖h_i‖_{C^{1,τ}}·‖ρ‖_{C^{0,τ}}, with C = C(β,γ).

*Proof.* D_i(θ,v) = ∫_0^1 h_i'(θ−λv)dλ. So |D_i| ≤ ‖h_i'‖_∞, |D_i(θ,v)−h_i'(θ)| ≤ ‖h_i‖|v|^τ, |D_i(θ,v)−D_i(θ',v)| ≤ ‖h_i‖|θ−θ'|^τ. Hence |P(θ,v)−P(θ,0)| ≤ (n+1)M|v|^τ and |P(θ,v)−P(θ',v)| ≤ (n+1)M|θ−θ'|^τ, also for v = 0. As s = 1+β and τ−β = γ, |T_n| ≤ (n+1)M(2/γ+2/β). Let δ = |θ−θ'| < 1. The part |v| < δ of both integrals is at most 2(n+1)M∫_{|v|<δ}|v|^{−1−β+τ}dv = 4(n+1)Mδ^γ/γ. The part |v| > δ of the difference is at most 2(n+1)Mδ^τ∫_{|v|>δ}|v|^{−1−β}dv = 4(n+1)Mδ^γ/β. ∎

K(v/k,vD) = sign(v)|v|^{−s}k^s E(kD) with E(z) = (1,z)(1+z²)^{−(s+1)/2} = Σ_n e_n z^n, |e_n| ≤ C2^n. So the term j = 0 in (2.1) is
(3.1)  F^0(h,σ,k) = Σ_{n≥0} k^{s+n−1} e_n T_n(h,…,h;1+σ),
and by Lemma 3 the series converges in C^{0,γ} if 2k‖h‖_{C^{1,τ}} < 1. It is real-analytic in (h,σ,k).

**Lemma 4 (the other curves).** For j ≥ 1 the sum of the terms j and −j in (2.1) is a C^∞ map of (h,σ,k), 4‖h‖_{C^{0,γ}} < 1, k > 0, into C^{0,γ}(T)². It is analytic in (h,σ). Its norm and the norms of its derivatives are O(j^{−s}), locally uniformly in k and uniformly for 4‖h‖ ≤ 1/2, ‖σ‖ ≤ 1.

*Proof.* ∫K_1(u,j)du = 0 and K_2(u,j)+K_2(u,−j) = 0. So the sum is I_j + II_j with
I_j = ∫[K(v/k,η_j−j)+K(v/k,η_j+j)−K(v/k,−j)−K(v/k,j)](1+σ(θ−v))dv/k,  II_j = (2∫K_1(v/k,j)σ(θ−v)dv/k, 0).
Let r = (u²+j²)^{1/2} ≥ 1. For complex Y with |Y∓j| ≤ r/2 we have |u ± iY| ≥ r/2 for both signs, so K(u,·) is holomorphic there and |K(u,Y)| ≤ Cr^{−s}. By Cauchy's estimates |∂_Y^nK(u,±j)| ≤ C n! 2^n r^{−s−n}. So the bracket in I_j is Σ_{n≥1}E_{j,n}(u)η_j^n, |E_{j,n}(u)| ≤ C2^n r^{−s−1}. Moreover ‖η_j(·,v)^n(1+σ(·−v))‖_{C^{0,γ}} ≤ (2‖h‖)^n(1+‖σ‖). Since ∫r^{−s−1}du = κ_sj^{−s}, the claim for I_j follows. The functions (u∂_u)^iK are homogeneous of degree −s with the same holomorphy and the same bounds (constants C_i). This gives the derivatives with respect to k.
For II_j let S be the primitive of σ with mean 0; ‖S‖_{C^1} ≤ C‖σ‖_∞. Integration by parts gives II_j = (2∫∂_uK_1(v/k,j)S(θ−v)dv/k², 0), and |∂_uK_1(u,j)| ≤ Cr^{−s−1}. So ‖II_j‖_{C^{0,1}} ≤ Cj^{−s}‖σ‖_∞/k; the derivatives in k are treated as before. ∎

**Consequence.** Let I ⊂ (0,∞) be a compact interval. For small ‖h‖_{C^{1,τ}} and k ∈ I the limit in (2.1) exists uniformly in θ, and F is a C^∞ map from a neighbourhood of 0 in X, times I, into C^{0,γ}(T)². Its values lie in Y: with v → −v and K(−u,Y) = (−K_1,K_2)(u,Y) one sees that F_1 is odd and F_2 even; since η_j(θ+π,v) = −η_j(θ,v) and K(u,−Y) = (K_1,−K_2)(u,Y), the term j at θ+π is (F_1^{−j},−F_2^{−j})(θ), so F_1 is π-periodic and F_2(θ+π) = −F_2(θ). The derivative at (0,0) is L_k = (L_1,L_2) of Part 2.

**Lemma 5.** Let S_β(θ) = Γ(β)^{−1}∫_0^∞ λ^{β−1} Im[z/(1−z)] dλ, z = e^{iθ−λ}, 0 < |θ| ≤ π. Then S_β is odd, |S_β| ≤ C|θ|^{β−1}, |S_β'| ≤ C|θ|^{β−2}, and ∫_{−π}^{π}S_β(θ)sin(mθ)dθ = πm^{−β} for m ≥ 1. The convolution F ↦ S_β*F over T maps C^{0,γ}(T) into C^{0,τ}(T) boundedly.

*Proof.* Im[z/(1−z)] = e^{−λ}sin θ/|1−z|², |∂_θ(z/(1−z))| = |z|/|1−z|², and |1−z| ≥ c(|θ|+λ) for λ ≤ 1, |θ| ≤ π. So |S_β| ≤ C|θ|∫_0^1λ^{β−1}(|θ|+λ)^{−2}dλ + C|θ| ≤ C|θ|^{β−1}, and similarly for S_β'. The sine coefficients follow from z/(1−z) = Σ_{m≥1}e^{−mλ}e^{imθ} by Fubini. As ∫S_β = 0, for 0 < δ < 1 and G = S_β*F (extend S_β periodically)
G(θ+δ)−G(θ) = ∫_{−π}^{π}[S_β(v+δ)−S_β(v)][F(θ−v)−F(θ)]dv.
The part |v| ≤ 2δ is at most C[F]_γδ^γ∫_{|v|≤3δ}|v|^{β−1}dv ≤ C[F]_γδ^{β+γ}. The part |v| > 2δ is at most C[F]_γδ∫_{|v|>2δ}|v|^{β−2+γ}dv ≤ C[F]_γδ^{β+γ}, because β+γ < 1. (Near v = ±π, S_β is smooth.) ∎

**Lemma 6.** For every k > 0, L_k: X → Y is a Fredholm operator of index 0.

*Proof.* L_k = L^0+L^1, where L^0 comes from (3.1) and L^1 from Lemma 4. By (3.1), L^0(h,σ) = (k^βT_0(σ), k^sT_1(h;1)), and on modes
L^0(0,cos mθ) = (a_0(mk)^β sin mθ, 0), a_0 = 2∫_0^∞v^{−s}sin v dv > 0 (an alternating sum with decreasing terms);  L^0(cos mθ,0) = (0,c_0(mk)^s cos mθ), c_0 = 2∫_0^∞v^{−s−1}(1−cos v)dv > 0.
*L^0 is an isomorphism.* It is bounded by Lemma 3 and injective (Fourier coefficients). Let (F_1,F_2) ∈ Y. We have S_β*sin(m·) = −πm^{−β}cos(m·) and S_β*cos(m·) = πm^{−β}sin(m·). Put σ = −(πa_0k^β)^{−1}S_β*F_1 and h(θ) = −(πc_0k^s)^{−1}∫_{π/2}^θ S_β*F_2. By Lemma 5, σ ∈ X_2. S_β*F_2 is odd, changes its sign under θ → θ+π and is in C^{0,τ}; so h ∈ X_1. Since 1−s = −β, L^0(h,σ) and (F_1,F_2) have the same Fourier coefficients, so they are equal.
*L^1 is compact.* L^1(h,σ) is the sum over j ≥ 1 of (2∫∂_uK_1(v/k,j)S(θ−v)dv/k², 2∫∂_YK_2(v/k,j)[h(θ)−(−1)^jh(θ−v)]dv/k). Its norm in C^{0,1}(T)² is at most C_kΣj^{−s}(‖h‖_{C^1}+‖σ‖_∞), and C^{0,1}(T) is compactly embedded in C^{0,γ}(T). ∎

**Theorem 3.** Let 1 < s < 2, and let q_* = q_*(s) be the number of Proposition 2. There are α_0 > 0 and continuous maps α ↦ k(α) ∈ (0,∞), α ↦ (h_α,σ_α) ∈ X on (−α_0,α_0) with k(0) = q_*, h_α = α cos θ + o(α), σ_α = o(α) (norms of X), such that the measure μ_α = μ_{h_α,σ_α,k(α)} is reflectionless. For α ≠ 0, h_α ≠ 0.

*Proof.* Apply the theorem of Crandall and Rabinowitz (Bifurcation from simple eigenvalues, J. Funct. Anal. 8 (1971), 321-340, Theorem 1.7) to F: X×I → Y near (0,0,q_*). F(0,0,k) = 0, and F is C^∞. By Proposition 2 and (2.2) the kernel of L_{q_*} is spanned by φ_* = (cos θ,0): mq_* > q_* for m = 3,5,…, so B(mq_*) > 0, and A > 0. By Lemma 6 the range has codimension 1. It is contained in {(F_1,F_2) ∈ Y: ∫F_2cos θ dθ = 0}, so it is equal to this space. Finally ∂_kL_kφ_* = (0,B'(q_*)cos θ) at k = q_* is not in the range, since B'(q_*) > 0. So near (0,0,q_*) the zeros of F are the trivial ones and a curve (α(φ_*+ω(α)),k(α)) with ω(α) → 0 in X, k(α) → q_*. For small α ≠ 0 we have h_α ≠ 0 and 1+σ_α > 0. It remains to apply Proposition 4 below. ∎

**Proposition 4.** Let k > 0, let (h,σ) ∈ X be so small that ‖h‖_∞ ≤ 1/4, ‖σ‖_∞ ≤ 1/2 and the results above apply, and let F(h,σ,k) ≡ 0. Then μ = μ_{h,σ,k} is diffuse, has restricted growth and is reflectionless, and it satisfies the hypothesis of Lemma 1.

*Proof.* The Γ_j are graphs over the x_1-axis, different ones have a vertical distance of at least 1/2, and the densities with respect to dx_1 are at most 3/2. So μ(B(0,r)) ≤ Cr² for r ≥ 1, which gives restricted growth because s > 1, and near a point ∬|x−y|^{1−s}dμdμ ≤ C∬|t−t'|^{1−s}dtdt' + C < ∞ because s < 2.

*The field on all curves.* The map (x_1,x_2) ↦ (x_1−iπ/k, x_2+i) preserves μ and maps Γ_0 to Γ_i. So for y ∈ Γ_i the sum over |j−i| ≤ J of the fields of μ_j = μ|Γ_j at y tends to 0 for J → ∞. We may sum over |j| ≤ J instead: only 2|i| terms change, and each of them is at most C∫(u²+J²/4)^{−s/2}du ≤ C'J^{1−s} → 0. All this is uniform for y in a ball B.

*Lemma 1.* Let S_ε be the set of all (x,y) ∈ supp μ × supp μ that lie on different curves or satisfy |x_1−y_1| > ε. S_ε is symmetric, |x−y| ≥ min(ε,1/2) on S_ε, and the union of these sets is the complement of the diagonal, which is a null set. For y = (θ/k,h(θ)) ∈ Γ_0 the omitted part of the field of Γ_0 is
∫_{|v|≤kε} sign(v)|v|^{−s}k^{β}[Q(θ,v) − Q(θ,0)]dv, Q(θ,v) = E(k(h(θ)−h(θ−v))/v)(1+σ(θ−v)), Q(θ,0) = E(kh'(θ))(1+σ(θ)),
and it is at most Cε^γ, since |Q(θ,v)−Q(θ,0)| ≤ C|v|^τ. By the symmetry above the same is true on all Γ_i. Now fix B, y_0 ∈ B and ψ. For small ε and y ∈ B ∩ supp μ, ψ = 1 at all x with (x,y) ∉ S_ε. Both integrals in Φ_ε(y) converge absolutely, so
Φ_ε(y) = lim_{J→∞}[Σ_{|j|≤J}∫_{(x,y)∈S_ε}K(x−y)dμ_j(x) − c_J],  c_J = Σ_{|j|≤J}∫(1−ψ(x))K(x−y_0)dμ_j(x)
(each integral over one curve converges absolutely, because s > 1). The first sum has a limit, which is at most Cε^γ in modulus by the preceding remarks. So c_J converges to a vector c_∞ that does not depend on y, and |Φ_ε(y)+c_∞| ≤ Cε^γ for all y ∈ B ∩ supp μ. Lemma 1 applies with the constant −c_∞ and a constant majorant. ∎

**Answer to S3.** Yes: for every s ∈ (1,2) there is a continuous branch of nontrivial pairs with k(α) → q_*(s). The values k(α) are near the exceptional value; the proof does not decide on which side they are. (A numerical solution of the equation for s = 3/2, α = 0.05, with 5 modes, has a residual of 2·10^{−7}; not used.)

**Second proof that S1 is false.** For α ≠ 0 small, supp μ_α is the disjoint union of the curves Γ_j, and h_α is bounded and not constant. If μ_α were a product m_1 × ν up to a rigid motion, then every component of the support would be a union of parallel lines; but a component Γ_j contains no line. It contains no circle either, so μ_α is not invariant under the rotations about a point. For d ≥ 3 use m_{d−2} ⊗ μ_α and Lemma 2: if its support R^{d−2} × supp μ_α were invariant under a (d−1)-dimensional group of translations, then supp μ_α would be invariant under the translations by Rw for some w ≠ 0 in R², and this has just been excluded; and R^{d−2} × supp μ_α contains no sphere, because its section with a plane {x' = const} through the centre would be a circle in supp μ_α.

# Part B (supplement; statements U1, U2)

Statements: EX/blind_inputs/n060_R3_blind_statements.md, md5 cc24b4aac275da043a1a6bcfc77f40f4. Started: Wednesday 30 December 2026, 12:20 AM PT; finished: 12:33 AM PT. Level 1. No other file was opened for this part. The whole of Part B was read again after writing; nobody else has checked it. No number is used in the proofs; quoted tools: Jacobi's product, Poisson summation, the analytic implicit function theorem in Banach spaces.

| Statement | Status |
|---|---|
| U1 | **PROVED** (computed): matrix (4.1), determinant −q(PR+S²), q = mk; singular iff ζ ≢ 0 and mk = q(ζ), one number for each ζ; the largest is q(π) = q_*(s) of S2. Kernel at k = q_*: dimension 1 up to the vertical translation (2 with it) |
| U2 | **PROVED: true.** For every w near (1,…,1) there is a branch of non-product solutions; they form a real-analytic family of dimension L+1 with the parameters (w,α), modulo vertical translations (L+2 with them); locally there are no other solutions (Theorem 5) |

## 4. U1: the 2×2 blocks

Notation of Part 2; q = mk > 0 (m ≥ 1), η_n = ζ+2πn, dν_q(λ) = G_s λ^{(β−3)/2}e^{−q²/4λ}dλ on (0,∞), ν_0 for q = 0, and
ϑ(ζ,λ) = Σ_{n∈Z} e^{−λn²}cos(ζn) = (π/λ)^{1/2} Σ_n e^{−η_n²/4λ},  ρ = 4λ²∂_ζ²ϑ + 2λϑ = (π/λ)^{1/2} Σ_n η_n² e^{−η_n²/4λ} (Poisson summation).

**Lemma 7.** For h_j = a e^{iζj}cos(qx), σ_j = c e^{iζj}cos(qx) the linear response of the field on the curve l is e^{iζl}(f_1 sin(qx), f_2 cos(qx)) with
(4.1)  f_1 = q(iS a + P c), f_2 = R a + iS c, P = ∫ϑ dν_q, S = ∫2λ∂_ζϑ dν_q, R = ∫[ρ(0,λ) − e^{−q²/4λ}ρ(ζ,λ)] dν_0.
The determinant is −q(PR+S²). P, S, R are real. For ζ = π: S = 0 and R(q,π) = B(q).

*Proof.* The curve j = l+n is seen from the curve l at Y = −n. As in (2.3), ∫K_1(u,Y)sin(qu)du = q∫e^{−λY²}dν_q and ∫K_2(u,Y)cos(qu)du = ∫2λYe^{−λY²}dν_q (Y ≠ 0). The part of f_1 from σ is cΣ_n e^{iζn}q∫e^{−λn²}dν_q = qPc. The part of f_2 from σ is cΣ_n e^{iζn}∫(−2λn)e^{−λn²}dν_q = iSc, because ∂_ζϑ = −Σn sin(ζn)e^{−λn²}. The part of f_1 from h is −aΣ_n e^{iζn}∫∂_YK_1(u,−n)sin(qu)du = −aqΣ_n e^{iζn}∫2λn e^{−λn²}dν_q = iqSa (the term with h_l is 0, as ∂_YK_1 is odd in u). The part of f_2 from h is aΣ_n∫∂_YK_2(u,n)[1−e^{iζn}cos(qu)]du. For n ≠ 0 the n-th integral is ∫(2λ−4λ²n²)e^{−λn²}(dν_0−e^{iζn}dν_q); for n = 0 it is ∫|u|^{−s−1}(1−cos qu)du = ∫2λ(dν_0−dν_q). The sum is Ra. For ζ = π compare with (2.2). ∎

By Jacobi's product ϑ(ζ,λ) = ∏_{n≥1}(1−x^{2n})(1+2x^{2n−1}cos ζ+x^{4n−2}), x = e^{−λ}, we have ϑ > 0, and ϑ is a strictly increasing function of cos ζ. So P > 0. Let
B~(q,ζ) = R + S²/P = max_{t∈R} (R − 2tS − t²P).
The block is singular if and only if B~(q,ζ) = 0. (Eliminate c from f_1 = 0; then f_2 = B~a.)

**Proposition 5.** (a) For every ζ, B~(q,ζ) is strictly increasing in q > 0. (b) For ζ ∉ π+2πZ: B~(q,ζ) ≥ R(q,ζ) > R(q,π) = B(q). (c) For ζ ∈ 2πZ: B~(q,ζ) > 0 for all q > 0. (d) For ζ ∉ 2πZ: lim_{q→0} B~(q,ζ) < 0.

*Proof.* (a) As 2λ∂_ζϑ = −(π/λ)^{1/2}Ση_ne^{−η_n²/4λ},
(4.2)  R − 2tS − t²P = ∫{ρ(0,λ) − e^{−q²/4λ}(π/λ)^{1/2}Σ_n(η_n−t)²e^{−η_n²/4λ}}dν_0.
For fixed t this is strictly increasing in q. The maximum over t is attained, so it is strictly increasing, too.
(b) Let ψ(λ) = ϑ(ζ,λ)−ϑ(π,λ) > 0. Since ∂_ζ²ϑ = ∂_λϑ, ρ = 4λ²∂_λϑ+2λϑ. Integration by parts (ψ = O(e^{−λ}) at ∞, and e^{−q²/4λ} kills the boundary term at 0) gives
R(q,ζ)−R(q,π) = −G_s∫λ^{(β−3)/2}e^{−q²/4λ}(4λ²ψ'+2λψ)dλ = G_s∫ψ e^{−q²/4λ}[2βλ^{(β−1)/2}+q²λ^{(β−3)/2}]dλ > 0.
(c) S = 0, and R = ∫(1−e^{−q²/4λ})ρ(0,λ)dν_0 > 0.
(d) B~ is even and 2π-periodic in ζ, so let 0 < ζ ≤ π, ζ = 2πx, 0 < x ≤ 1/2. *Limits.* P and S converge for q → 0 by dominated convergence, since ϑ → 1 for λ → ∞, (β−3)/2 < −1, and ϑ, ∂_ζϑ are O(e^{−c/λ}) for λ → 0. In R write the bracket as [ρ(0,λ)−ρ(ζ,λ)] + (1−e^{−q²/4λ})ρ(ζ,λ). The first part is in L¹(ν_0) (it is O(λ²e^{−λ}) at ∞ and O(e^{−c/λ}) at 0). The integral of the second part tends to 0, because ρ ≤ Cλ and 1−e^{−q²/4λ} ≤ q²/4λ for λ ≥ 1. So lim B~ = max_t(R_0−2tS_0−t²P_0), P_0 > 0, and by (4.2)
−(R_0−2tS_0−t²P_0) = ∫(π/λ)^{1/2}{Σ_n(η_n−t)²e^{−η_n²/4λ} − Σ_n(2πn)²e^{−(2πn)²/4λ}}dν_0 = C_1 lim_{N→∞} Σ_{|n|≤N}[(η_n−t)²|η_n|^{β−2} − |2πn|^β],
where C_1|η|^{β−2} = ∫(π/λ)^{1/2}e^{−η²/4λ}dν_0. Sum and integral may be interchanged if the terms n and −n are taken together: with f_i(η) = η^ie^{−η²/4λ} the pairs are second differences of f_2, first differences of the odd function f_1, and values of f_0; |f_2''|, |f_1'|, |f_0| ≤ Ce^{−η²/8λ}, and ∫(π/λ)^{1/2}e^{−η²/8λ}dν_0 = C|η|^{β−2} is summable over η ≈ 2πn.
*Positivity.* With t = 2πτ the last limit is (2π)^β(A_2−2τA_1+τ²A_0), where A_2 = x^β−δ_2, A_1 = x^{β−1}−δ_1, A_0 = x^{β−2}+δ_0,
δ_2 = Σ_{n≥1}[2n^β−(n+x)^β−(n−x)^β], δ_1 = Σ_{n≥1}[(n−x)^{β−1}−(n+x)^{β−1}], δ_0 = Σ_{n≥1}[(n−x)^{β−2}+(n+x)^{β−2}] > 0.
(i) The Taylor series of (n−x)^{β−1}−(n+x)^{β−1} has only odd powers of x with positive coefficients. So δ_1(y) ≤ (y/x)δ_1(x) for 0 < y ≤ x. (ii) δ_2(0) = 0 and δ_2' = βδ_1. So δ_2(x) ≤ βxδ_1(x)/2. (iii) δ_1 is increasing and δ_1(1/2) = (1/2)^{β−1} (telescoping sum). So δ_1(x) ≤ (1/2)^{β−1} ≤ x^{β−1}. Hence A_2 ≥ (1−β/2)x^β > 0 and
A_2A_0−A_1² = A_2δ_0 − x^{β−2}δ_2 + 2x^{β−1}δ_1 − δ_1² ≥ A_2δ_0 + (2−β/2−1)x^{β−1}δ_1 > 0.
So A_2−2τA_1+τ²A_0 is bounded below by a positive number, and lim B~ < 0. ∎

**Theorem 4 (answer to U1).** Let m ≥ 1.
1. The response matrix is (4.1), with determinant −q(PR+S²), q = mk.
2. For ζ ≡ 0 (mod 2π) it is never singular. For every ζ ≢ 0 there is exactly one number q(ζ) > 0 such that the matrix is singular if and only if mk = q(ζ). We have q(−ζ) = q(ζ), and q(ζ) < q(π) = q_*(s) for ζ ≢ π, with q_*(s) from Proposition 2.
3. The largest k for which a block with m = 1 is singular is k = q_*(s) (ζ = π is admitted since L is even). At this k the block (m,ζ) = (1,π) has the one-dimensional kernel c = 0, that is h_j = (−1)^j a cos(kx), σ_j = 0, and all other blocks with m ≥ 1 are regular. So **the kernel has dimension 1**, up to the trivial vertical translation h_j ≡ const. If constants are admitted in h_j, as the wording of the statement allows, the translation adds 1 and the whole kernel has dimension 2.

*Proof.* 2: By Proposition 5 (a), (d) B~(·,ζ) is strictly increasing and negative near 0, and by (b) it is at least B(q) → ∞. So it has exactly one zero. For ζ ≢ π, B~(q_*,ζ) > B(q_*) = 0, hence q(ζ) < q_*. For ζ ≡ 0 use (c). 3: For m ≥ 2, mq_* > q_* ≥ q(ζ). For (1,π) the matrix has S = 0, R = 0, P > 0. For m = 0 there is no σ (as ∫σ_j = 0), and h_j = ae^{iζj} gives the response a·2Σ_{n≥1}(1−cos ζn)b_n(0) = −2aβκ_sΣ_{n≥1}(1−cos ζn)n^{−s} in F_2, which is 0 only for ζ ≡ 0. ∎

*Not used in proofs:* the four entries of (4.1) were compared with difference quotients of the field for s = 3/2, q = 1.3, ζ = π/2 (values and signs agree). For s = 3/2 and ζ = π/4, π/2, 3π/4, π the numbers q(ζ) are about 0.9696, 1.4980, 1.7722, 1.8582.

## 5. U2: true (with the vertical translation fixed)

**Setting.** L is even; all indices are L-periodic, p_{j+L} = p_j+L. The mean of h_j can be moved into p_j; so let ∫h_j = 0. The class is invariant under vertical translations, and we fix them by Σ_{j=1}^L(p_j−j) = 0. Let p_j = j+d_j and
X = {(d,h,σ): d ∈ R^L, Σd_j = 0; h_j ∈ C^{1,τ}(T), σ_j ∈ C^{0,τ}(T) even with mean 0},
Y = {(G_{1,l},G_{2,l})_{l=1..L}: G_{1,l} ∈ C^{0,γ}(T) odd, G_{2,l} ∈ C^{0,γ}(T) even, Σ_l∫G_{2,l} = 0}.
Since K is homogeneous of degree −s, K(v/k,Y)/k = k^βK(v,kY), and the field on the curve l is
(5.1)  F_l(θ) = lim_{N→∞} Σ_{|j−l|≤N} w_jk^β p.v.∫_R K(v, k[p_l−p_j+h_l(θ)−h_j(θ−v)])(1+σ_j(θ−v))dv.
Let G(w,k;d,h,σ) = (F_l−(0,c))_l with c = (2πL)^{−1}Σ_l∫F_{2,l}. So G = 0 means that the field is the same constant vector (0,c) on all curves.

**Lemma 8.** For every k_0 > 0 the limit in (5.1) exists uniformly in θ near (w,k;d,h,σ) = (1,k_0;0,0,0) ∈ R^L×R×X, and G is a real-analytic map from a neighbourhood of this point into Y.

*Proof.* Each term extends to a bounded holomorphic map on a fixed complex neighbourhood, and we show that the bounds are summable. j = l: as in (3.1) the term is w_lΣ_n k^{s+n−1}e_nT_n(h_l,…,h_l;1+σ_l), and Lemma 3 applies. j ≠ l: let Y = k(p_l−p_j), z = k(h_l(θ)−h_j(θ−v)), Y° = k_0(l−j), r = (v²+Y°²)^{1/2} ≥ k_0. As in Lemma 4, K(v,·) is holomorphic for |Y'−Y°| ≤ r/2, and |∂_Y^nK(v,Y')| ≤ Cn!4^nr^{−s−n}, |∂_vK(v,Y')| ≤ Cr^{−s−1} for |Y'−Y°| ≤ r/4. On a small complex neighbourhood |Y−Y°| ≤ |Y°|/4. Split K(v,Y+z)(1+σ_j) = K(v,Y) + K(v,Y)σ_j + [K(v,Y+z)−K(v,Y)](1+σ_j).
Third part: expand in powers z^n, n ≥ 1. For small ‖h‖ (so that 8‖z‖_{C^{0,γ}} ≤ k_0) the norm of its integral in C^{0,γ} is at most C∫r^{−s−1}dv = C'|Y°|^{−s}. Second part: ∫K(v,Y)σ_j(θ−v)dv = ∫∂_vK(v,Y)S_j(θ−v)dv with the primitive S_j of σ_j with mean 0; its norm in C^{0,1} is at most C|Y°|^{−s}‖σ_j‖. Both bounds are summable over j, since s > 1. First part: ∫K(v,Y)dv = (0,κ_s sign(Y)|Y|^{−β}); after multiplication by k^β the power of k cancels, and the sum over j is
(5.2)  U_l(w,d) = κ_s lim_N Σ_{0<|j−l|≤N} w_j sign(l−j)|p_l−p_j|^{−β}.
For 1 ≤ i,l ≤ L take the terms j = i+Ln and j = i−Ln together (n ≥ 1): with e = p_l−p_i they give w_i[(Ln+e)^{−β}−(Ln−e)^{−β}] = O(n^{−β−1}), uniformly for complex e near l−i. So U_l is analytic in (w,d). (A window |j−l| ≤ N contains at most one more term per class on one side; it is O(N^{−β}).) The symmetries of Y follow with v → −v as in Part 3. ∎

**Lemma 9.** The derivative L_k of G with respect to (d,h,σ) at (1,k;0,0,0) is a Fredholm operator X → Y of index 0. On the modes (m,ζ), m ≥ 1, it is given by (4.1); on X ∩ {h = σ = 0} it is d ↦ (0,−βκ_sΣ_{j≠l}|l−j|^{−s}(d_l−d_j))_l, with the eigenvalues −2βκ_sΣ_{n≥1}(1−cos ζn)n^{−s} < 0, ζ ∈ (2π/L)Z, ζ ≢ 0.

*Proof.* The formulas are those of Lemma 7 and (5.2). Let L^0(d,h,σ) = (k^βT_0σ_l, k^sT_1(h_l;1)+d_l)_l. It is an isomorphism X → Y: the constants in G_{2,l} (with sum 0) are given by d, and for the functions with mean 0 the inverse is given by convolution with S_β as in Lemma 6: σ_l = −(πa_0k^β)^{−1}S_β*G_{1,l}, and h_l is the primitive with mean 0 of −(πc_0k^s)^{−1}S_β*G_{2,l}, which is even. L_k−L^0 has a finite rank part (on d) and a part that comes from the curves j ≠ l; the latter is bounded into C^{0,1}(T), hence compact. ∎

**Theorem 5 (answer to U2).** Let L be even, 1 < s < 2, q_* = q_*(s). There are a neighbourhood W of (1,…,1) in R^L, α_0 > 0 and real-analytic maps k(w,α) ∈ (0,∞), u(w,α) = (d,h,σ)(w,α) ∈ X on W×(−α_0,α_0) with k(1,0) = q_*, u(1,0) = 0, and with the following properties. Let μ_{w,α} be the measure with the data w, k(w,α), u(w,α).
1. Every μ_{w,α} is reflectionless. For α = 0 it is a product (h = σ = 0). For α ≠ 0 none of the h_j is constant, and μ_{w,α} is not a product. So *for every w near (1,…,1) there are reflectionless measures of the given form that are not products*.
2. Conversely, near (1,q_*;0) every solution of G = 0 is a product or one of the μ_{w,α} with α ≠ 0.
3. The map (w,α) ↦ (w,k,d,h,σ) is an injective real-analytic immersion, and the measure μ_{w,α}, α ≠ 0, determines (w,α). So these measures form **a real-analytic family of dimension L+1** (L weights and one amplitude; the frequency k is a function of them). This is the dimension modulo vertical translations; if the translates are counted as different measures, it is L+2. Moreover k(w,−α) = k(w,α), and μ_{w,−α} is the translate of μ_{w,α} by π/k in the horizontal direction.

*Proof.* Let φ_* = (0,((−1)^jcos θ)_j,0) ∈ X, G_* = (0,((−1)^lcos θ)_l) ∈ Y, ⟨G,φ'⟩ = Σ_l(−1)^l∫G_{2,l}cos θ dθ, so ⟨G_*,φ'⟩ = πL. Let X_1 = {u ∈ X: Σ_j(−1)^j∫h_jcos θ dθ = 0}, Y_1 = {G ∈ Y: ⟨G,φ'⟩ = 0}, and let Q: Y → Y_1 be the projection along G_*.
*The linear part.* By Theorem 4 and Lemma 9 the kernel of L_{q_*} in X is Rφ_* (expand in the modes (m,ζ); in X there are no vertical translations). The (1,π) component of the range is 0 in G_2, because S = R = 0 there. So the range lies in Y_1, and it is equal to Y_1 as the index is 0. For k near q_*, QL_k: X_1 → Y_1 is an isomorphism, and L_kφ_* = B(k)G_*, since S(k,π) = 0 and R(k,π) = B(k).
*Reduction.* By the analytic implicit function theorem QG(w,k;αφ_*+v) = 0 has near 0 a unique solution v = v(w,k,α) ∈ X_1 for (w,k,α) near (1,q_*,0), and v is real-analytic, v(1,k,0) = 0. In the same way, by Lemma 9, the equations U_l(w,d) = const have a unique small solution d(w) with Σd_j = 0, real-analytic in w. For h = σ = 0 the field is (0,U_l(w,d)) for all k. So (d(w),0,0) ∈ X_1 is a zero of G for all k, and by uniqueness v(w,k,0) = (d(w),0,0).
Let b(w,k,α) = (πL)^{−1}⟨G(w,k;αφ_*+v),φ'⟩. Then b is real-analytic and b(w,k,0) = 0. So b = αb_1 with b_1 = ∫_0^1∂_αb(w,k,tα)dt real-analytic. Differentiating QG = 0 at (1,k,0) we get QL_k(φ_*+∂_αv) = 0. As QL_kφ_* = 0, it follows that ∂_αv(1,k,0) = 0 and b_1(1,k,0) = (πL)^{−1}⟨L_kφ_*,φ'⟩ = B(k). So b_1(1,q_*,0) = 0 and ∂_kb_1(1,q_*,0) = B'(q_*) > 0. The implicit function theorem gives a real-analytic function k(w,α) such that near (1,q_*,0) b_1 = 0 if and only if k = k(w,α). Hence G = 0 near (1,q_*;0) if and only if α = 0, u = (d(w),0,0) (products), or k = k(w,α), u = αφ_*+v(w,k(w,α),α). This proves 2 and defines u(w,α).
*Not a product.* v(w,k,α)−v(w,k,0) = α∫_0^1∂_αv(w,k,tα)dt = αo(1), because ∂_αv is continuous and 0 at (1,q_*,0). So the coefficient of cos θ in h_j is (−1)^jα(1+o(1)) ≠ 0 for every j, if W and α_0 are small. The components of the support are the disjoint curves Γ_j, graphs of non-constant bounded functions. They contain no line, so μ_{w,α} is not a product.
*Reflectionless.* The proof of Proposition 4 applies with two changes: the field on all curves is (0,c) instead of 0, so the first sum there tends to −(0,c) up to Cε^γ, and Lemma 1 is used with the constant −(0,c)−c_∞; and for y ∈ Γ_l one passes from |j−l| ≤ N to |j| ≤ N as before.
*Dimension.* (w,α) can be read off analytically from (w,k,d,h,σ), as α = (πL)^{−1}Σ_j(−1)^j∫h_jcos θ dθ. So the map is an injective immersion. From the measure one gets the curves Γ_j (the components of the support, numbered by their mean heights p_j ≈ j), then w_j (mean density), then k: a horizontal translation that preserves μ preserves every Γ_j, and since h_j has a non-zero first Fourier coefficient, 2π/k is the smallest period; then α.
*Symmetry.* The shift θ → θ+π preserves X, Y, X_1 and the equation, and maps φ_* to −φ_*. By uniqueness v(w,k,−α)(θ) = v(w,k,α)(θ+π) and k(w,−α) = k(w,α). ∎
