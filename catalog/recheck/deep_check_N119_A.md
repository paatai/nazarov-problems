Curated by Paata Ivanisvili

# N119, reader A: complete reading of arXiv:2611.11635

S. Myroshnychenko, D. Ryabogin, K. Tatarko, V. Yaskin, "The sharp bound on the distance between the centers of mass of a convex body and its boundary".

22 December 2026, 07:25 to 07:56 Pacific time. Statement, formula and page numbers are those of the PDF of version 1.

## 1. Verdict

**VALID**, for Theorem 1.1 in full: for every n ≥ 2, every convex body K in R^n and every unit vector u, |⟨c(∂K) − c(K), u⟩| ≤ D_n w_K(u), hence |c(∂K) − c(K)| ≤ D_n diam K, and D_n is the best constant in both inequalities.

- No repair is needed. The remarks in Section 8 are cosmetic.
- The constant D_n of the paper is the constant of [MTY] and of the question (proved in 4.15, independently of [MTY]).
- The question of the collection is answered in the affirmative, for all n ≥ 3 (and again for n = 2).
- One ingredient is quoted and not proved in the paper: the localization corollary of Kannan, Lovász and Simonovits. It is refereed and is quoted correctly. Its published proof is brief at the boundary of the domain, so I derived the reduction to needles that the theorem needs directly (4.13). The verdict therefore does not depend on the quoted corollary.

## 2. Source read

- arXiv:2611.11635v1 [math.MG], submitted 8 November 2026, comment "16 pages", no journal reference. On 22 December 2026 this is the only version (v2 does not exist); no withdrawal.
- TeX source `MRTY_boundary_centroid.tex` (1240 lines, md5 `3ebc5a8e2a8c384fc8bd1070bf0496ab`), read line by line; PDF, 16 pages, md5 `672c0bd91bf27974a6be7482b1750d56` (identical with the copy supplied), compared with the source.
- Automated assistance disclosed by the authors (last page of the paper).
- Also read: [NRY] = arXiv:2305.15646v1 (introduction, concluding remarks), [MTY] = arXiv:2212.14456v1 (complete text), [KLS] = Discrete Comput. Geom. 13 (1995) 541–559 (Section 2, as far as the proof of Corollary 2.4).

## 3. Match with the question

| | Question ([NRY], Section 7) | Theorem 1.1 |
|---|---|---|
| Bodies | all convex bodies in R^n | the same (compact, convex, non-empty interior; no smoothness) |
| Directions | all θ | all u in S^{n−1} |
| Quantity | \|⟨c(Ω) − c(∂Ω), θ⟩\| / w_Ω(θ) | the same; c(∂Ω) with respect to surface area |
| Constant | smallest D_n with \|⟨c(Ω) − c(P_HΩ), θ⟩\| ≤ D_n w_Ω(θ) for all Ω, all hyperplanes H, all θ in H | formula (2); equal to the constant of the question by 4.15 |
| Claim | supremum = D_n | upper bound (3) and sharpness (Section 4 of the paper) |
| Dimension | all n | all n ≥ 2 |

[MTY] states its inequality only for θ parallel to c(P_HK) − P_H c(K); 4.15 shows that the constant for all θ in H is the same. Nothing in the question is left uncovered. Polytopes, non-smooth bodies and arbitrarily thin bodies are included: the proof uses no smoothness, no approximation of K and no compactness of a class of bodies. Convex sets without interior are not convex bodies and are not considered, neither in the question nor in the paper. The bound by the diameter is an addition of the paper. The paper does not say whether the supremum is attained, and the question does not ask it.

## 4. The proof, item by item

Notation: for a probability measure ν, A_ν(f) = ∫ f dν and V_ν(f) = A_ν(f²) − A_ν(f)². T(t) = t on [0,1]. C = D_n.

### 4.1 The constant: (1), (2), (15). Correct.

For affine ℓ ≥ 0 on [0,1], ℓ ≢ 0, let I_j = ∫ t^j ℓ^{n−2} dt. I_0 and I_1 are positive and the quotient in (2) is continuous on the compact segment ℓ(0) + ℓ(1) = 1, so the maximum exists. With A, V taken for the density ℓ^{n−2}/I_0,

I_2/I_1 − I_1/I_0 = (A(T²) − A(T)²)/A(T) = V(T)/A(T).

So D_n = max over ℓ of V(T)/A(T). Since ℓ(1 − t) is again admissible, V(T) ≤ C A(T) and V(T) ≤ C(1 − A(T)); this is (15). Constant ℓ gives C ≥ (1/12)/(1/2) = 1/6.

### 4.2 Chords: (6). Correct.

Normalize min ⟨x,u⟩ = 0, max ⟨x,u⟩ = 1 on K. Let ⟨u,v⟩ > 0 and Ω_v = int P_{v^⊥}K = P_{v^⊥}(int K). The chord over y in Ω_v is {y + tv : p(y) ≤ t ≤ q(y)}, p convex, q concave, p < q. Hence a_v = ⟨y,u⟩ + p⟨u,v⟩ is convex, b_v = ⟨y,u⟩ + q⟨u,v⟩ is concave, 0 ≤ a_v < b_v ≤ 1. With h = b − a, m = (a+b)/2 and the substitution s = ⟨y,u⟩ + t⟨u,v⟩,

∫_K ⟨x,u⟩ dx = ⟨u,v⟩^{−1} ∫_{Ω_v} (b² − a²)/2 dy = ⟨u,v⟩^{−1} ∫ hm,  |K| = ⟨u,v⟩^{−1} ∫ h.

So ⟨c(K),u⟩ = ∫hm / ∫h for every v with ⟨u,v⟩ ≠ 0. The left side does not depend on v; the whole proof rests on this.

### 4.3 The boundary measure: (7), (8), (9). Correct for every convex body.

The paper quotes the area formula. Direct proof: ∂K consists of the graphs of p and q over Ω_v and of the set N of boundary points lying over ∂(P_{v^⊥}K).

- On the graphs, p and q are locally Lipschitz, dS = (1 + |∇q|²)^{1/2} dy and |⟨ν,v⟩| = (1 + |∇q|²)^{−1/2}, so |⟨ν,v⟩| dS = dy.
- At x in N, a supporting hyperplane of P_{v^⊥}K at P_{v^⊥}x gives an outer normal w ⊥ v of K at x. For dS-almost every x the outer normal is unique, so ⟨ν(x),v⟩ = 0.

Hence ∫_{∂K} f |⟨ν,v⟩| dS = ∫_{Ω_v} [f(y + pv) + f(y + qv)] dy for Borel f ≥ 0. No smoothness is used; edges, facets and facets parallel to v are covered. f = 1 gives 2|Ω_v|, and f = ⟨·,u⟩ ≥ 0 gives ∫(a_v + b_v) = 2∫m_v.

### 4.4 Averaging over the chord direction: (10), (3), (4). Correct.

∫_{S^{n−1}} |⟨w,v⟩| dσ(v) = γ_n does not depend on the unit vector w. The integrands are Borel and non-negative, so by Tonelli

∫_{∂K} ⟨x,u⟩ dS = (2/γ_n) ∫_{S^{n−1}} ∫_{Ω_v} m_v dy dσ(v),  |∂K| = (2/γ_n) ∫_{S^{n−1}} |Ω_v| dσ(v).

Therefore ⟨c(∂K) − c(K),u⟩ is the average, with weights |Ω_v|, of

(1/|Ω_v|)∫_{Ω_v} m_v − ⟨c(K),u⟩ = (1/|Ω_v|)∫ m_v − ∫h_v m_v/∫h_v,

for all v except the null set ⟨u,v⟩ = 0. Proposition 2.1, applied in v^⊥ ≅ R^{n−1}, bounds each term by D_n. This gives (3). For (4) take u parallel to c(∂K) − c(K) and use w_K(u) ≤ diam K.

### 4.5 Proposition 2.1 as an inequality for variances: (25). Correct.

For the mean A over Ω: A(m) = (A(a)+A(b))/2, A(hm) = (A(b²) − A(a²))/2, A(h) = A(b) − A(a), hence

A(m) − A(hm)/A(h) = (V(a) − V(b)) / (2A(h)).

So Proposition 2.1 says |V(a) − V(b)| ≤ 2C A(b − a) for a convex, b concave, 0 ≤ a ≤ b ≤ 1. The same identity holds for any probability measure.

In 4.6–4.10 the weight on [0,1] is ℓ^{n−2}/I_0, ℓ ≥ 0 affine.

### 4.6 Lemma 5.1: h concave, 0 ≤ h ≤ 1 implies V(h) ≤ A(h)/3. Correct.

The cases A(h) = 0 or 1 are trivial. F(s) = μ(h > s) is log-concave by Brunn–Minkowski in the convex body {(t,y) : ‖y‖_∞ ≤ ℓ(t)} of R^{n−1}; F(0) = 1; A(h) = ∫_0^1 F, A(h²) = 2∫_0^1 sF. Choose λ > 0 with ∫_0^1 e^{−λs} ds = ∫_0^1 F. The function log F + λs is concave and vanishes at 0, so F − e^{−λs} changes sign at most once, from + to −, and ∫ sF ≤ ∫ s e^{−λs}. Thus V(h)/A(h) ≤ r(λ), with r(λ) = 2(1 − (1+λ)e^{−λ})/(λ(1−e^{−λ})) − (1−e^{−λ})/λ, and

(1/3 − r(λ)) · 3λ(1 − e^{−λ})e^λ = Φ(λ) = (λ−3)e^λ + 3e^{−λ} + 5λ.

Φ(0) = Φ'(0) = 0 and Φ'' = (λ−1)e^λ + 3e^{−λ} > 0, because (1−λ)e^{2λ} ≤ e/2 < 3. (Numerically max r = 0.2557, so there is room.)

### 4.7 The functional J(f) = V(f) + 2C A(f). Correct.

V(λf + (1−λ)g) = λV(f) + (1−λ)V(g) − λ(1−λ)V(f−g), so J is convex. For functions with values in [0,1], |J(f) − J(g)| ≤ (4 + 2C) sup|f − g|. The inequality V(a) − V(b) ≤ 2C A(b−a) is J(a) ≤ J(b).

### 4.8 Lemma 5.2: s ↦ J(R_s) is non-increasing, R_s = (t−s)_+/(1−s), R_1 = 0. Correct.

Let M = μ([s,1]), and let α, β be the mean and variance of R_s under μ restricted to [s,1] and normalized. Then A(R_s) = Mα, A(R_s²) = M(β + α²), and ∂_s R_s = −(1 − R_s)/(1 − s) for t > s. Differentiation gives

dJ(R_s)/ds = −(2M/(1−s)) { [C(1−α) − β] + (1−M)α(1−α) }.

In the variable r = (t−s)/(1−s) the restricted measure again has a density proportional to (affine)^{n−2} and R_s becomes r, so the first bracket is ≥ 0 by (15). Hence the derivative is ≤ 0. Finally J(R_1) = 0 ≤ J(R_s).

### 4.9 Lemma 5.3: J(zL_u + R_s) ≤ J(z(1−T) + T) for 0 ≤ u ≤ s ≤ 1, 0 ≤ z ≤ 1, L_u = (u−t)_+/u. Correct.

Put q = A(L_u), r = A(R_s). Since L_uR_s = 0, the covariance of L_u and R_s is −qr. The right side minus the left side is

(1−z)² [J(T) − J(R_s)] + 2z(1−z) B(q) + z² [J(1) − J(L_u + R_s)],

with B(q) = C(1 + A(T) − q − 2r) − V(R_s) + qr.

- First coefficient ≥ 0: Lemma 5.2.
- Last coefficient = 2C A(h) − V(h) with h = 1 − L_u − R_s, which is concave with 0 ≤ h ≤ 1; it is ≥ 0 by Lemma 5.1 and 2C ≥ 1/3.
- B is affine in q, and 0 ≤ q ≤ 1 − r because L_u + R_s ≤ 1. B(0) = [J(T) − J(R_s)] + [C(1 − A(T)) − V(T)] ≥ 0 by Lemma 5.2 and (15). B(1−r) = C(A(T) − r) + [r(1−r) − V(R_s)] ≥ 0, because R_s ≤ T and R_s² ≤ R_s.

I checked the expansion by hand and symbolically.

### 4.10 Lemma 5.4 and Proposition 5.5. Correct.

*Lemma 5.4* (b affine, a convex, 0 ≤ a ≤ b ≤ 1 implies J(a) ≤ J(b)). Changing a at the endpoints to its one-sided limits is harmless.

1. Subtracting min a from a and b changes nothing. Reflect so that b(1) ≥ b(0). Dividing by b(1) in (0,1] is allowed, since V scales with b(1)² and A with b(1). So b = z(1−T) + T with 0 ≤ z ≤ 1, and a(t_0) = 0.
2. Piecewise linear interpolation p of a, with t_0 among the nodes, is convex, and 0 ≤ p ≤ b because b is affine. Left of t_0, p = Σκ_j(u_j − t)_+ = Σκ_j u_j L_{u_j} with κ_j ≥ 0, u_j ≤ t_0, Σκ_j u_j = a(0) ≤ z. Right of t_0, p = Σκ'_i(1−s_i)R_{s_i} with κ'_i ≥ 0, s_i ≥ t_0, Σκ'_i(1−s_i) = a(1) ≤ 1.
3. Filling up with L_0 = 0 and R_1 = 0, p = Σα_jβ_i (zL_{u_j} + R_{s_i}) is a convex combination with u_j ≤ t_0 ≤ s_i (if z = 0, the part of p left of t_0 vanishes). Convexity of J and Lemma 5.3 give J(p) ≤ J(b); refine the nodes (uniform convergence).

*Proposition 5.5* (a convex, b concave, 0 ≤ a ≤ b ≤ 1 implies |V(a) − V(b)| ≤ 2C A(b−a)). Replacing a, b by (a+δ)/(1+δ), (b+δ)/(1+δ) one may assume b > 0 on [0,1]. Let L be the affine function with L = b at 0 and 1; then a ≤ L ≤ b and J(a) ≤ J(L) by Lemma 5.4. For small ε > 0, g = (1+ε)L − εb is convex with 0 ≤ g ≤ L, so J(g) ≤ J(L). As L = (g + εb)/(1+ε), convexity gives (1+ε)J(L) ≤ J(g) + εJ(b) ≤ J(L) + εJ(b), that is J(L) ≤ J(b). So J(a) ≤ J(b). The pair (1−b, 1−a) gives the other sign.

For affine a and b the bound follows directly from (15), as Section 2 of the paper says: with h = b − a, V(a) − V(b) = (h(0) − h(1))(slope of a + slope of b)V(T), the sum of the slopes is at most 2 in absolute value, and |h(0) − h(1)|V(T) ≤ C max{h(0)(1 − A(T)), h(1)A(T)} ≤ C A(h).

The constant is C for every admissible ℓ, so reflecting or restricting the weight is harmless. The bound is sharp in the limit: for ℓ maximal in (2), b = T, a = (1−δ)T, the quotient (V(a) − V(b))/(2A(b−a)) equals −(1−δ/2)D_n.

### 4.11 Case n = 2 of Proposition 2.1. Correct.

Ω is an interval and the weight is constant, so Proposition 5.5 applies directly; D_2 = 1/6.

### 4.12 Localization as in the paper (n ≥ 3, Section 6). Correct.

Dimension d = n−1, so the needle weight is ℓ^{d−1} = ℓ^{n−2}, as in (2). Suppose A(m) > M + C with M = A(hm)/A(h). The two constraints are

φ = m − M − C, ∫_Ω φ > 0 (this is the assumption);  ψ = h(m − M), ∫_Ω ψ = 0 (this is the definition of M).

Both functions are bounded and continuous on the open set Ω (convex and concave functions are continuous there), and h > 0 on Ω. [KLS, Corollary 2.4] gives a segment I ⊂ Ω and an affine ℓ ≥ 0 with ∫_I φℓ^{n−2} > 0, ∫_I ψℓ^{n−2} = 0. For the normalized measure ν this says A_ν(m) > M + C and A_ν(hm)/A_ν(h) = M, so A_ν(m) − A_ν(hm)/A_ν(h) > C. By (25) for ν this contradicts Proposition 5.5. The pair (1−b, 1−a) gives the lower bound.

No statement about the form of an extremal needle is made or needed: D_n is a maximum over all affine ℓ ≥ 0, it enters the proof only through (15), and the length and position of I play no role, because only 0 ≤ a ≤ b ≤ 1 is used on I.

### 4.13 Localization, direct proof (replaces the quoted corollary)

Let d = n−1 ≥ 2 and suppose A_Ω(m) > A_Ω(hm)/A_Ω(h) + C.

1. *Shrinking.* For y_0 in Ω let T = y_0 + (1−δ)(cl Ω − y_0), a compact convex body inside Ω. Means of bounded functions over T converge to means over Ω as δ → 0, so the strict inequality holds on T for small δ. On T the functions a, b are continuous and h > 0. Define M, φ, ψ with means over T; put κ = A_T(φ) > 0; A_T(ψ) = 0.
2. *Bisection.* Let E be a (d−2)-dimensional affine subspace, and H_θ^+ the half-spaces bounded by the hyperplanes through E, θ the angle of the normal. F(θ) = ∫_{T∩H_θ^+} ψ is continuous and F(θ+π) = −F(θ), so F has a zero. Both halves then have ∫ψ = 0, and one half of positive volume has mean of φ at least κ. Repeat this, with E running through all {x_i = r, x_j = s}, i < j, r and s rational. This gives T ⊃ T_1 ⊃ T_2 ⊃ …, with mean of ψ equal to 0 and mean of φ at least κ on each T_k.
3. *The limit I = ∩T_k is a point or a segment.* If dim I ≥ 2, some coordinate projection of I to a plane (x_i, x_j) has an interior point (r,s) with rational coordinates. The hyperplane used for {x_i = r, x_j = s} has the form λ_1(x_i − r) + λ_2(x_j − s) = 0, so I has points strictly on both sides of it. This contradicts I ⊂ T_k.
4. *Point.* If I = {p}, then φ(p) ≥ κ > 0 and ψ(p) = 0. As h(p) > 0, m(p) = M and φ(p) = −C < 0, a contradiction.
5. *Segment.* Let I = [0,1] × {0} after a similarity. By Brunn–Minkowski the slices T_k ∩ {x_1 = t} have volume f_k(t)^{d−1} with f_k concave on an interval [α_k, β_k] shrinking to [0,1]. Scale so that max f_k = 1; then f_k(t) ≥ min(t − α_k, β_k − t)/(β_k − α_k). A subsequence converges locally uniformly on (0,1) to a concave f with min(t, 1−t) ≤ f ≤ 1. By uniform continuity on T, the means over T_k converge to means for ν = f^{n−2}dt/∫f^{n−2}. So A_ν(φ) ≥ κ > 0 and A_ν(ψ) = 0, hence V_ν(a) − V_ν(b) > 2C A_ν(b − a).
6. *Proposition 5.5 holds for weights f^{n−2} with f ≥ 0 concave.* Its proof uses the weight only through Lemma 5.1, which needs only that {‖y‖_∞ ≤ f(t)} is convex, and through (15) for the weight, its reflection and its restrictions to [s,1]. All of these are again of the form (concave)^{n−2}. So it is enough to prove (15) for concave f. Let k = n−2 ≥ 1.
   - Since f/t is non-increasing and f/(1−t) non-decreasing, Chebyshev's inequality gives 1/(k+2) ≤ ∫tf^k/∫f^k ≤ (k+1)/(k+2). These are the values for ℓ = 1−t and ℓ = t. By continuity there is an affine ℓ ≥ 0 with ∫ℓ^k = ∫f^k and ∫tℓ^k = ∫tf^k.
   - f − ℓ is concave, so it is positive exactly on an interval with endpoints t_1 ≤ t_2 (or nowhere, and then f = ℓ). Hence (t−t_1)(t−t_2)(f^k − ℓ^k) ≤ 0 on [0,1]. Integration gives ∫t²f^k ≤ ∫t²ℓ^k, because the moments of order 0 and 1 agree.
   - Therefore ∫t²f^k/∫tf^k − ∫tf^k/∫f^k ≤ D_n.

Steps 5 and 6 contradict each other. This proves the upper bound in (5) for n ≥ 3; the lower bound follows with (1−b, 1−a).

### 4.14 Sharpness (Section 4 of the paper). Correct, for both inequalities.

n ≥ 3, ℓ maximal in (2), K_ε = {0 ≤ t ≤ 1, ‖y‖_∞ ≤ εℓ(t), 0 ≤ z ≤ ε²t}, y in R^{n−2}. This is a convex polytope with non-empty interior containing 0 and e_1; the width in direction e_1 is 1.

- Volume: the slice at t has volume (2εℓ(t))^{n−2}ε²t, so ⟨c(K_ε), e_1⟩ = I_2/I_1 exactly.
- Faces z = 0 and z = ε²t: areas (2ε)^{n−2}I_0 and (1+ε⁴)^{1/2}(2ε)^{n−2}I_0, both with first centroid coordinate I_1/I_0.
- The 2(n−2) side faces: each has area ∫(2εℓ)^{n−3} ε²t (1+ε²ℓ'²)^{1/2} dt = O(ε^{n−1}). Face t = 1: (2εℓ(1))^{n−2}ε² = O(ε^n). At t = 0 the slice has z = 0 and hence zero area.

The main faces have area of order ε^{n−2}, so ⟨c(∂K_ε), e_1⟩ = I_1/I_0 + O(ε), and the quotient in (3) tends to I_2/I_1 − I_1/I_0 = D_n. K_ε lies within O(ε) of the segment [0, e_1], so diam K_ε → 1, and the distance of the centroids is at least the difference of the first coordinates. Hence (4) is sharp as well. For n = 2 the triangle (0,0), (1,0), (1,ε²) gives 2/3 − 1/2 = 1/6.

The supremum over convex bodies is therefore exactly D_n. The remark on p. 2 (compressing K orthogonally to H gives the inequality of [MTY] in the limit) is also correct.

### 4.15 The constant is that of [MTY] and of the question. Correct.

- *Formula.* [MTY, proof of Theorem 1, Step 4] gives D_n = sup over t ≥ −1 of the same difference of quotients with ℓ(x) = tx + 1 (t = ∞ for ℓ(x) = x). This is (2). The closed rational function D_n(t) printed there agrees with (2) (checked symbolically for n = 2,…,8). For n = 3 the maximum is at t = (√6 − 6)/5 and equals 1 − √(2/3).
- *Upper bound for the constant of the question, from Proposition 2.1.* Let H be a hyperplane, θ in H, ⟨·,θ⟩ with range [0,1] on K, Ω = int P_HK, g(y) the length of the chord of K orthogonal to H over y (concave, positive on Ω), G = sup g. Apply Proposition 2.1 to b = (⟨y,θ⟩ + δG)/(1+δG), a = b − δg/(1+δG); here b is affine, a is convex and 0 ≤ a ≤ b ≤ 1. As δ → 0 this gives |A(⟨·,θ⟩) − A(g⟨·,θ⟩)/A(g)| ≤ D_n, which is |⟨c(P_HK) − c(K), θ⟩| ≤ D_n w_K(θ), for every θ in H.
- *Lower bound.* K = {0 ≤ t ≤ 1, ‖y‖_∞ ≤ ℓ(t), 0 ≤ z ≤ t}, H = {z = 0}: here P_Hc(K) − c(P_HK) = (I_2/I_1 − I_1/I_0)e_1 and the width is 1. So the constant is at least (2), also in the form of [MTY], where θ is parallel to the difference vector.

### 4.16 Remarks of the paper on D_n (quoted from [MTY], not used in the proof). Correct.

- *Strictly increasing.* For n ≥ 3 constant ℓ is not maximal in (2): for ℓ^{n−2} = 1 + η(t − 1/2) + O(η²) the quotient is (1/6)(1 − η/6 + O(η²)). So D_n > 1/6 = D_2. If ℓ is maximal for n, then f = ℓ^{(n−2)/(n−1)} is concave, not affine, and f^{n−1} = ℓ^{n−2}. Step 6 of 4.13 with exponent k = n−1, where the inequality is strict for f not affine, gives D_n < D_{n+1}.
- *Limit.* The same two-moment comparison of ℓ^{n−2} with e^{ct+d} (now (n−2) log ℓ is concave) gives D_n ≤ D = max over real c of V(T)/A(T) for the density e^{ct}; ℓ = 1 + ct/n gives D_n → D. Interval arithmetic gives 0.2016192 < D < 0.2017.

## 5. Quoted results

| Result | Where used | Check |
|---|---|---|
| [KLS, Corollary 2.4]: T bounded open convex in R^n, g bounded lower semicontinuous, h continuous on T, ∫g > 0, ∫h = 0; then there is a needle (I,ℓ), I ⊆ T, with ∫_I gℓ^{n−1} > 0, ∫_I hℓ^{n−1} = 0 | Section 6, with n−1 in place of n | Read in the original. Quoted correctly, hypotheses satisfied, refereed. Not needed because of 4.13. |
| Area formula, Federer 3.2.3 | (7) | Direct proof in 4.3. |
| Brunn–Minkowski | Lemma 5.1 (and 4.13) | Standard. |
| [MTY], Math. Ann. 390 (2024) 1155–1169 | only for D_2, D_3, monotonicity, limit, and the name of the constant | Not used in the proof of Theorem 1.1. Everything quoted was derived again (4.15, 4.16). |
| [NRY], Discrete Comput. Geom. 73 (2025) 1016–1036 | background, n = 2 | Not used in the proof; the paper reproves it. |

Remark on the published proof of [KLS, Corollary 2.4]. It extends the integrands by zero outside T, which does not preserve lower semicontinuity where they are negative near ∂T, and it does not discuss a limit needle that lies in ∂T or shrinks to a point. For the application in the paper this is harmless: 4.13 avoids the first two points by working on a compact T inside Ω, and a one-point needle is excluded in step 4.

## 6. Computations

The proof in the paper contains no computation. My own programs (in `/tmp/sc/r119A/`) only test the algebra.

- `check1_symbolic.py`, exact: identity (25); the expansion in Lemma 5.3 and the two endpoint values of the mixed coefficient; the derivative formula of Lemma 5.2 for general affine ℓ, n = 2,…,6; the reduction to Φ and its derivatives; formula (2) against the rational function of [MTY], n = 2,…,8; D_3. All differences are zero.
- `check10_limit_iv.py`, interval arithmetic: for G(c) = V(T)/A(T) with density e^{ct}, G(−2.3533) > 0.2016192, and G < 0.2017 on 0.05 ≤ |c| ≤ 40 (140 870 boxes, largest upper bound 0.20169998). For |c| ≤ 0.05, G ≤ e^{0.1}/6 < 0.185. For c < −40, G < 0.03, and for c > 40, G < 0.001, by V ≤ 1/c², A ≥ 0.9/|c| and A ≥ 0.97 respectively.
- `check2_Dn.py`, floating point with 40 digits, not certified: D_2 = 1/6, D_3 = 0.1835034, D_4 = 0.1893457, D_5 = 0.1923324, D_6 = 0.1941484, D_10 = 0.1974256, D_100 = 0.2012332, limit 0.2016193. Increasing for all computed n (2 to 12, 20, 50, 100).

## 7. Attempts to refute

No counterexample to the theorem or to a lemma. All searches used floating point unless "exact" is stated.

- *Proposition 5.5*: 144 000 random triples (ℓ or concave f; a; b), n in {2,3,4,5,7,10}, and hill climbing for n in {2,3,4,6,10}. Largest quotients |V(a) − V(b)|/(2A(b−a)) found: 0.1666664, 0.1834296, 0.1892891, 0.1941150, 0.1972918 for affine weights (D_n = 0.1666667, 0.1835034, 0.1893457, 0.1941484, 0.1974256), and 0.1835025 for concave weights with n = 3. The bound is approached for both signs and never exceeded.
- *Lemmas 5.1–5.4* statement by statement, 4000 random parameter sets for each n in {2,3,4,5,8,12}: no violation, and all three coefficients in Lemma 5.3 positive.
- *(15) for concave weights* (step 6 of 4.13): 20 000 random f for each n in {3,4,5,8,12}; the maximum agrees with D_n and does not exceed it.
- *Proposition 2.1 in the plane* (n = 3): random polygons, a and b piecewise affine, hill climbing with exact integration of the pieces: largest value 0.18246 < D_3. A first run with a coarse quadrature rule showed 0.1840; exact integration of that example gives 0.1819.
- *Theorem 1.1 on polytopes*, n = 2,…,5: 12 000 random polytopes and hill climbing over the vertices, also starting from perturbed K_ε (n = 3, 4). All records of the climbs were re-evaluated with exact rational arithmetic (own enumeration of facets; only the square roots in the areas are rounded). All exact values are below D_n; the largest for n = 3 is 0.18235 < 0.18350. In floating point a few extremely elongated polytopes in R³ and R⁴ (aspect ratio 10⁹ and more in the cases inspected) seemed to exceed D_n, with values up to 0.40. Their exact values are below 0.1, so the excess was a rounding error.
- *Representation (10)*: compared with the direct value of ⟨c(∂K),u⟩ for three random polygons (seven digits) and one random polytope in R³ (Monte Carlo, error about 10^{−4}).
- *Family K_ε*: from the areas of all faces the quotient is 0.16994, 0.18220, 0.18337 for n = 3 and ε = 0.1, 0.01, 0.001 (limit 0.18350), similarly for n = 4, 5, 8. The value at ε = 0.1 was confirmed by the polytope program for n = 3, 4, 5.
- *By hand*: thin and flat circular cones in R³ give 1/12, the half-ball 1/24. For a simplex the difference of the centroids is (c(K) − incenter)/n, which gives at most 1/6 for n = 3.

## 8. Misprints and repairs

None affects the proof.

1. p. 13, first paragraph: "If b(0) = 0, then t_0 = 0" is not literally true (a = (2t−1)_+, b = t, t_0 = 1/2). Correct: "If b(0) = 0, then a(0) = 0 and we may take t_0 = 0". For any other choice of t_0 one has p_N^− ≡ 0 as well.
2. p. 4, before (7): Federer 3.2.3 is stated for Lipschitz maps defined on R^m. For ∂K apply it in local Lipschitz charts, or use the argument in 4.3.
3. p. 14, (26): I is a non-degenerate segment, by the convention of [KLS]. A one-point needle would be excluded because ψ(x) = 0 and h(x) > 0 imply φ(x) = −C < 0.
4. p. 9, line 1: missing space in "from(1 − λ)e^{2λ}".

## 9. Later events and searches

Searched on 22 December 2026.

- arXiv: only v1, no withdrawal, no comment on an error. No later arXiv paper on the same question was found (searches for "centers of mass" with "convex body" and "boundary", and for "centroid" with "convex body").
- Crossref: no published version found. zbMATH lists the preprint only.
- The result was announced in a talk of S. Myroshnychenko at the 2026 CMS Winter Meeting (Montreal, 11–14 December 2026; the abstract states the same theorem and the same method). The page "Geometric Centroid" of MathWorld quotes it.
- Web search: no criticism, erratum or competing claim found. Two citation indexes could not be queried (rate limits).

## 10. What was not checked

- The proof of the localization lemma of Lovász and Simonovits (1993), on which [KLS, Corollary 2.4] rests. It is not needed because of 4.13.
- The journal version of [MTY]; I read the arXiv version. Its classification of the equality cases was not checked; the paper does not use it.
- Whether the supremum in Theorem 1.1 is attained.
- The text of Croft, Falconer and Guy, Problem A25.
