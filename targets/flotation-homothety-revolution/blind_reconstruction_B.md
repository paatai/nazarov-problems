Curated by Paata Ivanisvili

# Blind reconstruction B (level 1) — target `flotation-homothety-revolution`, problem N123, the plane

Version 2 (final), Monday 21 December 2026, 16:53 PT. Version 1, with the complete proof, was saved at 16:43 PT.
Files of the repository that were read: the brief `blind_statements_B.md`, the common rules, `targets/ROLES.md`, the sheet N123. Nothing else.

## Verdict table

| Claim | Verdict | Where |
|---|---|---|
| **Q1** K = −K ⊂ ℝ² convex body, K_δ = λK for one δ ∈ (0,\|K\|/2) and some λ > 0 ⟹ K is an ellipse | **VALID** — complete, self-contained proof; no smoothness, no closeness, no axis, no restriction on δ or λ | §§1–5 |
| **Q2** literature | Q1 not found in print. A text of February 2026 says explicitly that the symmetric case is open; a preprint of October 2026 on the same conjecture refers only to partial results. Q1 answers the Question on the sheet N123 completely (yes) | §8 |

**Idea.** On the tangent line of λK at λx(θ) let a(θ), b(θ) be the endpoints of the chord of K. The tangency point is the midpoint of the chord. So for every quadratic form Q (B_Q its bilinear form)

Q(b) − Q(a) = B_Q(b−a, b+a) = 4λℓ·B_Q(x(θ), e^⊥(θ)), ℓ > 0 half the length of the chord:

*Q increases along ∂K at the point x(θ) if and only if Q(b(θ)) > Q(a(θ)).* Look at Q on the circle C = ∂K/{±1}. If Q|_C has only one maximum and one minimum, this rule implies that the derivative of Q|_C has exactly two zeros, and that they are stable changes of sign. Hence "Q|_C has exactly one maximum and one minimum" is an open and (outside a countable set) a closed condition on Q in the 2-sphere of all quadratic forms. It holds for Q = ⟨x,e⟩². So it holds for all Q, if K is not an ellipse. But then "Q ↦ place of the maximum of Q|_C" is, after a harmless regularisation, a continuous map M: S² → S¹ with M(−Q) ≠ M(Q) for all Q. The Borsuk–Ulam theorem forbids this.

(In other words: the derivatives of the functions Q|_C are fixed by a positive integral operator, and a three-dimensional space of fixed functions with two changes of sign each is impossible on a circle. For an ellipse {E = 1} this space has dimension 2 only, because E is constant on it.)

## 0. Notation

- e(θ) = (cos θ, sin θ), e^⊥(θ) = e(θ+π/2) = (−sin θ, cos θ). h(θ) = max_{x∈K}⟨x,e(θ)⟩. Circles are oriented counterclockwise. For two different points u, v of an oriented circle, [u,v] is the closed arc that runs from u to v counterclockwise, (u,v) the open arc.
- For a quadratic form Q on ℝ², B_Q is its symmetric bilinear form, Q(x) = B_Q(x,x). The space of quadratic forms has dimension 3; S denotes its unit sphere for a Euclidean norm ‖·‖. S is homeomorphic to S², and −S = S.
- P = ℝ/πℤ (angles modulo π). C = ∂K/{x ∼ −x}; since K = −K this is a circle, oriented counterclockwise. The restriction of Q to ∂K is even, hence a continuous function q_Q on C.
- A continuous q: C → ℝ is **unimodal** if it is not constant and there are two different points m, M ∈ C such that q is nondecreasing on [m,M] and nonincreasing on [M,m]. It is **strictly unimodal** if it is strictly increasing on [m,M] and strictly decreasing on [M,m]. In the strict case m and M are the only points at which q has its minimum and its maximum, and every value strictly between min q and max q is attained exactly twice, once in (m,M) and once in (M,m).

## 1. The body K_δ (here K is only convex and symmetric)

For θ let L_θ = {x : ⟨x,e(θ)⟩ = t_δ(θ)}.

**Lemma 1.** Let K = −K ⊂ ℝ² be a convex body and 0 < δ < |K|/2. Then 0 < t_δ(θ) < h(θ) for all θ. Every line L_θ supports K_δ, and K_δ ∩ L_θ is exactly one point, the midpoint of the chord K ∩ L_θ.

This is the planar case of a theorem of Meyer and Reisner. I opened the source in a text copy (Geom. Dedicata 37 (1991), 327–337). Theorem 3 there says: let K be a 0-symmetric convex body in ℝⁿ and 0 < δ < |K|/2; (a) there is a 0-symmetric convex body K_δ ⊂ K such that |H⁺ ∩ K| = δ for every support hyperplane H of K_δ, H⁺ being the half space bounded by H which does not contain K_δ; (b) K_δ is strictly convex; (d) every point x ∈ ∂K_δ is the centroid of the section H ∩ K for every support hyperplane H of K_δ at x. There is no smoothness hypothesis. The following proof is independent of the source, so nothing is imported.

*Proof.* |K ∩ {⟨x,e(θ)⟩ ≥ 0}| = |K|/2 > δ > 0 gives 0 < t_δ < h. In particular L_θ meets int K, and the relative interior of the chord K ∩ L_θ lies in int K.

For y ∈ int K let R_y(ψ) = max{R : y + R e(ψ) ∈ K} (positive, continuous) and
A_y(φ) = |K ∩ {⟨x−y,e(φ)⟩ ≥ 0}| = ½∫_{φ−π/2}^{φ+π/2} R_y(ψ)² dψ. So A_y ∈ C¹ and

(1.1) A_y′(φ) = ½[R_y(φ+π/2)² − R_y(φ−π/2)²].

Since r ↦ |K ∩ {⟨x,e(φ)⟩ ≥ r}| is strictly decreasing on [−h(φ),h(φ)],

(1.2) a point y ∈ int K belongs to K_δ if and only if A_y(φ) ≥ δ for all φ.

*(a) The midpoint y of the chord K ∩ L_θ belongs to K_δ.* We have y ∈ int K, y ≠ 0, A_y(θ) = δ and A_y(φ+π) = |K| − A_y(φ). Put E(ψ) = R_y(ψ) − R_y(ψ+π). Then E(ψ+π) = −E(ψ), and by (1.1) A_y′(φ) has the sign of E(φ+π/2). The endpoints of the chord are seen from y in the directions θ ± π/2 and have the same distance from y, so E(θ+π/2) = 0.

*Claim: E ≥ 0 on all of [θ+π/2, θ+3π/2], or E ≤ 0 on all of it.*

Given the claim, A_y is monotone on [θ,θ+π]. It goes from δ to |K|−δ > δ, so δ ≤ A_y ≤ |K|−δ there. Then A_y = |K| − A_y(·−π) ≥ δ on [θ+π,θ+2π]. By (1.2) y ∈ K_δ.

*Proof of the claim.* The reflection of K in y is K′ = 2y − K = K + 2y, because K = −K; its radial function about y is R_y(ψ+π). Choose Cartesian coordinates (s,z) with 2y = (0,d), d > 0, and write K = {|s| ≤ s₀, f(s) ≤ z ≤ g(s)} with f convex, g concave, both continuous on [−s₀,s₀]. Then K′ = {|s| ≤ s₀, f+d ≤ z ≤ g+d} and K ∩ K′ = {|s| ≤ s₀, f(s)+d ≤ z ≤ g(s)}. The point y = (0,d/2) is interior to K and to K′, so f(0)+d < g(0). As g−f−d is concave and K ∩ K′ is symmetric about y, {s : f(s)+d ≤ g(s)} = [−p,p] with 0 < p ≤ s₀, and f+d < g on (−p,p).
Let the ray from y in direction ψ leave K ∩ K′ at the point (s,z).
If |s| < p and z = g(s), then (s,z) ∈ ∂K, while f(s)+d < z < g(s)+d and |s| < s₀ show (s,z) ∈ int K′; so E(ψ) < 0. If |s| < p and z = f(s)+d, then in the same way (s,z) ∈ ∂K′ ∩ int K and E(ψ) > 0. There are no other boundary points of K ∩ K′ with |s| < p.
Let Σ_± be the set of directions ψ for which s = ±p. Σ_+ is a closed arc of directions (possibly a single direction), contained in the open right half circle, and Σ_− = Σ_+ + π. The complement of Σ_+ ∪ Σ_− consists of two open arcs, 𝒰 which contains the direction of +z, and 𝒟 = 𝒰 + π; E < 0 on 𝒰 and E > 0 on 𝒟. On Σ_± we have E = 0: if p = s₀, then the points of K ∩ K′ with s = ±s₀ lie in ∂K ∩ ∂K′; if p < s₀, then f(±p)+d = g(±p), Σ_± are single directions, and E = 0 there by continuity.
So E ≤ 0 on the closed arc Σ_+ ∪ 𝒰 ∪ Σ_−, E ≥ 0 on the closed arc Σ_− ∪ 𝒟 ∪ Σ_+, and E = 0 only on Σ_±. Since E(θ+π/2) = 0, the opposite directions θ+π/2 and θ+3π/2 lie one in Σ_+ and one in Σ_−. The closed half circle from θ+π/2 to θ+3π/2 is therefore contained in one of the two closed arcs. This proves the claim and (a).

*(b)* K_δ ⊂ {⟨x,e(θ)⟩ ≤ t_δ(θ)} by definition, and by (a) L_θ contains a point of K_δ. So L_θ supports K_δ, and h_{K_δ}(e(θ)) = t_δ(θ).

*(c) Uniqueness.* Let y′ ∈ K_δ ∩ L_θ, y′ not the midpoint of the chord. For all φ, ⟨y′,e(φ)⟩ ≤ t_δ(φ) < h(φ), so y′ ∈ int K. Then A_{y′}(θ) = δ and A_{y′}′(θ) ≠ 0 by (1.1). So A_{y′}(φ) < δ for some φ near θ, which contradicts (1.2). ∎

## 2. The equation K_δ = λK

From now on K = −K, 0 < δ < |K|/2, λ > 0 and K_δ = λK. (If one allows K_δ = λK + v, then v = 0, since K_δ and λK are symmetric about 0.)

**2.1 Strict convexity.** By Lemma 1, t_δ = h_{K_δ} = λh and t_δ < h, so 0 < λ < 1; and every support line of λK meets λK in one point only. So K is strictly convex. Let x(θ) be the only point of K with ⟨x(θ),e(θ)⟩ = h(θ). The map x is continuous, x(θ+π) = −x(θ), and x runs once around ∂K counterclockwise, monotonically in the weak sense: at a corner of ∂K it is constant on an interval. Corners are not excluded a priori and do no harm below.

**2.2 The chords.** Write K ∩ L_θ = [a(θ),b(θ)] with b(θ) − a(θ) = 2ℓ(θ)e^⊥(θ), ℓ(θ) > 0. By Lemma 1 the midpoint of the chord is the point of λK on L_θ, i.e.

(2.1) a(θ) + b(θ) = 2λx(θ), b(θ) − a(θ) = 2ℓ(θ)e^⊥(θ).

**Lemma 2.** a and b are orientation preserving homeomorphisms of ℝ/2πℤ onto ∂K, a(θ+π) = −a(θ), b(θ+π) = −b(θ), and b(θ) ≠ ±a(θ).

*Proof.* The formulas for θ+π follow from L_{θ+π} = −L_θ. We have b ≠ a since ℓ > 0, and b(θ) = −a(θ) is impossible because ⟨a(θ),e(θ)⟩ = ⟨b(θ),e(θ)⟩ = λh(θ) > 0.
*Continuity.* x is continuous, λx(θ) ∈ int K, and the radial function of K about an interior point depends continuously on the point and on the direction; so ℓ, a, b are continuous.
*Bijectivity.* Let p ∈ ∂K. As p ∉ λK, the directions from p to the points of λK form a closed arc [ω₁,ω₂] with 0 < ω₂−ω₁ < π, and the support lines of λK through p are the two lines through p in the directions ω₁ and ω₂. If p = a(θ), then by (2.1) L_θ passes through p and touches λK at a point seen from p in the direction e^⊥(θ) = e(θ+π/2), and λK ⊂ {z : ⟨z−p,e(θ)⟩ ≤ 0}; so ω₁ = θ+π/2. Conversely, for θ = ω₁−π/2 the line through p in the direction ω₁ is the support line of λK with outer normal e(θ), i.e. L_θ; so p ∈ L_θ ∩ ∂K = {a(θ),b(θ)}, and p = a(θ) because the point of contact lies in the direction +e^⊥(θ) from p. Hence there is exactly one θ with a(θ) = p. In the same way (with ω₂) b is bijective. A continuous bijection of circles is a homeomorphism.
*Orientation.* ⟨a(θ),e(θ)⟩ > 0 and ⟨b(θ),e(θ)⟩ > 0, so a and b are homotopic in ℝ²∖{0} to θ ↦ e(θ), and their degree is +1. ∎

So a, b and x induce maps P → C, denoted by the same letters. a, b: P → C are orientation preserving homeomorphisms, a(θ) ≠ b(θ) in C for every θ ∈ P, and x: P → C is continuous, onto and monotone of degree one.

**2.3 The key identity.** For a quadratic form Q put G_Q(θ) = B_Q(x(θ),e^⊥(θ)). This is a continuous function with period π, i.e. a function on P. From (2.1) and Q(b)−Q(a) = B_Q(b−a,b+a),

(2.2) **D_Q(θ) := Q(b(θ)) − Q(a(θ)) = 4λℓ(θ)G_Q(θ).**

**2.4 G_Q is the derivative of Q along ∂K.** Let σ be the length measure of K on ℝ/2πℤ (σ(I) is the length of the part of ∂K with outer normals in I). As K is strictly convex, h is C¹, x = he + h′e^⊥ is continuous and of bounded variation, σ = h + h″ has no atoms, and dx = e^⊥(θ)dσ(θ). By the product rule for continuous functions of bounded variation dQ(x(θ)) = 2B_Q(x,dx) = 2G_Q dσ, i.e.

(2.3) Q(x(θ₂)) − Q(x(θ₁)) = 2∫_{(θ₁,θ₂)} G_Q dσ for θ₁ < θ₂.

For θ₁ < θ₂ < θ₁+π the number σ((θ₁,θ₂)) is the length of the arc of ∂K from x(θ₁) to x(θ₂), so it is positive if x(θ₁) ≠ x(θ₂). Consequence:

(2.4) if θ₁ < θ₂ < θ₁+π, x(θ₁) ≠ x(θ₂) and G_Q > 0 on (θ₁,θ₂), then q_Q is strictly increasing on the arc of C from x(θ₁) to x(θ₂). If G_Q < 0 on (θ₁,θ₂), it is strictly decreasing there.

(Apply (2.3) to any two angles φ₁ < φ₂ in [θ₁,θ₂] with x(φ₁) ≠ x(φ₂). The arc is not a full turn of C: x(θ₂) = −x(θ₁) would give Q(x(θ₂)) = Q(x(θ₁)), against (2.3).)

From here on only strict convexity, Lemma 2, (2.2), (2.3) and (2.4) are used.

## 3. A strictly unimodal form has exactly two critical points

**Lemma 3.** Let q = q_Q be strictly unimodal with minimum point m and maximum point M. Then G_Q has exactly two zeros θ_m, θ_M in P; G_Q > 0 on (θ_m,θ_M) and G_Q < 0 on (θ_M,θ_m); x(θ_m) = m and x(θ_M) = M; and a(θ_M) ∈ (m,M), b(θ_M) ∈ (M,m), a(θ_m) ∈ (M,m), b(θ_m) ∈ (m,M).

*Proof.* By (2.2) G_Q(θ) and D_Q(θ) = q(b(θ)) − q(a(θ)) have the same sign for every θ, because λ > 0 and ℓ > 0. Let ι: C → C fix m and M, and exchange the point of (m,M) and the point of (M,m) at which q has the same value. ι is an orientation reversing homeomorphism of C and ι² = id. Since a(θ) ≠ b(θ) in C, D_Q(θ) = 0 if and only if b(θ) = ι(a(θ)), i.e. if and only if a(θ) is a fixed point of ι∘b∘a^{-1}. This is an orientation reversing homeomorphism of the circle C, and such a map has exactly two fixed points (its lift F: ℝ → ℝ is strictly decreasing with F(s+1) = F(s)−1; so F(s)−s decreases strictly, by 2 over a period, and it is an integer for exactly two values of s modulo 1). So D_Q has exactly two zeros in P.
At a zero θ₀ the different points a(θ₀), b(θ₀) of C have the same q-value, so one of them is in (m,M) and the other in (M,m). If a(θ₀) ∈ (m,M) and b(θ₀) ∈ (M,m), then q∘a is strictly increasing and q∘b is strictly decreasing near θ₀ (Lemma 2), so D_Q is strictly decreasing near θ₀. If a(θ₀) ∈ (M,m) and b(θ₀) ∈ (m,M), then D_Q is strictly increasing near θ₀. So D_Q changes its sign at both zeros, and on a circle the two changes go in opposite directions. Let θ_M be the zero of the first kind and θ_m the zero of the second kind. Then D_Q > 0 on (θ_m,θ_M), D_Q < 0 on (θ_M,θ_m), and the same holds for G_Q.
By (2.3) q∘x is nondecreasing on [θ_m,θ_M] and nonincreasing on [θ_M,θ_m]. As x is onto C, q(x(θ_M)) = max q and q(x(θ_m)) = min q. Hence x(θ_M) = M and x(θ_m) = m. ∎

## 4. Continuity method on the sphere of quadratic forms

Let O be the set of all Q ∈ S for which q_Q is strictly unimodal.

**Lemma 4.** O is open in S.

*Proof.* Let Q ∈ O, and take m, M, θ_m, θ_M from Lemma 3.
*Choice of neighbourhoods.* Consider first θ_M. Put y₁ = a(θ_M) ∈ (m,M) and y₂ = b(θ_M) ∈ (M,m). Since x: P → C is monotone of degree one with x(θ_m) = m, x(θ_M) = M and m ≠ M, it maps [θ_M,θ_m] onto [M,m]. So the compact set x^{-1}(y₁) (the arc of the outer normals at y₁, perhaps one point) is contained in the open arc (θ_m,θ_M). Choose an open arc W₁ ⊃ x^{-1}(y₁) whose closure lies in (θ_m,θ_M). The set C∖x(P∖W₁) is open, contains y₁ and is contained in x(W₁); so x(W₁) is a neighbourhood of y₁ in C. In the same way choose an open arc W₂ ⊃ x^{-1}(y₂) with closure in (θ_M,θ_m); x(W₂) is a neighbourhood of y₂. By continuity of a and b there is an open arc U_M ∋ θ_M, as small as we like, with a(U_M) ⊂ x(W₁) and b(U_M) ⊂ x(W₂). In the same way there are an open arc U_m ∋ θ_m, an open arc W₃ with closure in (θ_M,θ_m) and an open arc W₄ with closure in (θ_m,θ_M), such that a(U_m) ⊂ x(W₃), b(U_m) ⊂ x(W₄). As m ≠ M we can take U_m, U_M so small that their closures are disjoint and x(U_m) ∩ x(U_M) = ∅.
*Choice of Q′.* The set W₁ ∪ W₂ ∪ W₃ ∪ W₄ ∪ (P∖(U_m ∪ U_M)) has a compact closure without zeros of G_Q; so |G_Q| ≥ 2ε on it for some ε > 0. We have |G_{Q′}(θ) − G_Q(θ)| = |B_{Q′−Q}(x(θ),e^⊥(θ))| ≤ c_K‖Q′−Q‖ for all θ. So if Q′ ∈ S is close enough to Q, then G_{Q′} has the sign of G_Q on this set. Let Q′ be such a form and q′ = q_{Q′}.
*Zeros of G_{Q′}.* On W₁ we have G_{Q′} > 0, so q′ is strictly increasing on x(W₁) by (2.4); on W₂ we have G_{Q′} < 0, so q′ is strictly decreasing on x(W₂). Hence D_{Q′} = q′∘b − q′∘a is strictly decreasing on U_M, and by (2.2) G_{Q′} has at most one zero in U_M. Since G_{Q′} > 0 at the left end and G_{Q′} < 0 at the right end of U_M, there is exactly one zero θ′_M ∈ U_M, G_{Q′} > 0 before it and G_{Q′} < 0 after it. In the same way G_{Q′} has exactly one zero θ′_m in U_m, G_{Q′} < 0 before it and G_{Q′} > 0 after it. Outside U_m ∪ U_M the sign of G_{Q′} is that of G_Q. Altogether G_{Q′} > 0 on (θ′_m,θ′_M) and G_{Q′} < 0 on (θ′_M,θ′_m).
The points m′ = x(θ′_m) and M′ = x(θ′_M) of C are different. By (2.4) q′ is strictly increasing on [m′,M′] and strictly decreasing on [M′,m′]. So Q′ ∈ O. ∎

**Assume from now on that K is not an ellipse.**

**Lemma 5.** (i) q_Q is not constant, for every Q ∈ S. (ii) The set Z of all Q ∈ S for which q_Q is constant on some nondegenerate arc of C is countable. (iii) S∖Z is path connected and dense in S.

*Proof.* (i) Let Q ≡ c on ∂K. If c = 0, then Q vanishes in every direction, because every ray from 0 meets ∂K; so Q = 0, which is not in S. If c ≠ 0, then Q vanishes in no direction; so Q or −Q is positive definite and ∂K is contained in the ellipse {Q = c} with centre 0. Each ray from 0 meets ∂K once and {Q = c} once, so ∂K = {Q = c}, and K is an ellipse, contrary to the assumption.
(ii) For Q ∈ Z let J_Q be a nondegenerate open arc of C on which q_Q is a constant c_Q; take J_{−Q} = J_Q. Let Q, Q′ ∈ Z be linearly independent and suppose J_Q ∩ J_{Q′} ≠ ∅. Then Q = c and Q′ = c′ at infinitely many points of ∂K on pairwise different lines through 0. If (c,c′) ≠ (0,0), the form c′Q − cQ′ is not zero and vanishes on infinitely many lines through 0; if c = c′ = 0, this is true for Q. Both are impossible, since a nonzero quadratic form vanishes on at most two lines. So the open arcs J_Q, where Q runs through Z modulo ±1, are pairwise disjoint; there are at most countably many.
(iii) Two points of S ≅ S² are joined by uncountably many circular arcs that are pairwise disjoint except for the endpoints, and at most countably many of them meet Z. A countable set has a dense complement in S. ∎

**Lemma 6.** If Q_n ∈ O and Q_n → Q ∈ S, then q_Q is unimodal. If in addition Q ∉ Z, then Q ∈ O.

*Proof.* q_{Q_n} → q_Q uniformly on C. Let m_n, M_n be the minimum and the maximum point of q_{Q_n}. After passing to a subsequence m_n → m, M_n → M. Then q_Q(m) = min q_Q, q_Q(M) = max q_Q, and m ≠ M since q_Q is not constant. If y, z ∈ (m,M), y before z, then for large n also y, z ∈ (m_n,M_n), y before z, so q_{Q_n}(y) < q_{Q_n}(z), and q_Q(y) ≤ q_Q(z) in the limit. So q_Q is nondecreasing on [m,M], and in the same way nonincreasing on [M,m]. If Q ∉ Z, then q_Q has no interval of constancy, and the monotonicity is strict. ∎

**Lemma 7.** S∖Z ⊂ O, and q_Q is unimodal for **every** Q ∈ S.

*Proof.* Let Q₀(x) = c⟨x,e(0)⟩² with c > 0 such that Q₀ ∈ S. The half {x ∈ ∂K : ⟨x,e(0)⟩ ≥ 0} of ∂K represents C (its two endpoints are identified). On it ⟨x,e(0)⟩ increases strictly from 0 to h(0) and then decreases strictly from h(0) to 0, because K is strictly convex. So q_{Q₀} is strictly unimodal, and it is constant on no arc: Q₀ ∈ O∖Z. By Lemmas 4 and 6, O∖Z is a nonempty subset of S∖Z that is open and closed in S∖Z. As S∖Z is connected, S∖Z ⊂ O. As S∖Z is dense in S, Lemma 6 gives the second statement. ∎

## 5. End of the proof

Identify C with ℝ/ℤ by a homeomorphism. For Q ∈ S let q = q_Q, μ(Q) = ½(max q + min q) and w_Q = max(q − μ(Q), 0). As q is unimodal, I_Q = {q > μ(Q)} is an open arc, I_Q ≠ C; w_Q is continuous, positive on I_Q and zero outside. Let M(Q) ∈ I_Q be the centre of mass of I_Q with the density w_Q: lift I_Q to an interval (u₁,u₂) ⊂ ℝ of length < 1 and put

M(Q) = ∫_{u₁}^{u₂} s w_Q(s) ds / ∫_{u₁}^{u₂} w_Q(s) ds modulo 1.

- *M: S → ℝ/ℤ is continuous.* Let Q_n → Q. Then w_{Q_n} → w_Q uniformly. Let s₀ be a minimum point of q_Q. For large n we have w_{Q_n} = 0 near s₀. So for Q and for all Q_n with n large the arcs lift to subintervals of (s₀,s₀+1), and M is given by the quotient of the two integrals over (s₀,s₀+1). The denominators converge to ∫w_Q > 0.
- *M(−Q) ≠ M(Q).* q_{−Q} = −q_Q and μ(−Q) = −μ(Q), so M(−Q) ∈ {q_Q < μ(Q)}, while M(Q) ∈ {q_Q > μ(Q)}.

S ≅ S² is simply connected, so M lifts to a continuous function M̃: S → ℝ. The function Q ↦ M̃(Q) − M̃(−Q) is continuous and odd on the connected set S = −S, so it vanishes at some Q, and there M(Q) = M(−Q). This is a contradiction. So K is an ellipse. ∎

**Theorem.** Let K ⊂ ℝ² be a convex body with K = −K, let 0 < δ < |K|/2 and λ > 0, and let K_δ = λK. Then K is an ellipse.

## 6. Complements and consistency checks

**6.1 Outer billiards.** *Let T = −T be a strictly convex body in the plane and suppose that μ∂T is an invariant curve of the outer billiard map about T for one μ > 1. Then T is an ellipse.* Proof: put K = μT, λ = 1/μ. For each θ the support line of λK with outer normal e(θ) touches λK only at λx(θ) and meets ∂K in exactly two points a(θ), b(θ). The outer billiard map sends one of them to its mirror image in λx(θ), which lies on the same line, on ∂K, and is different from the first; so it is the second. This is (2.1), and §§2.2–5 use only (2.1), 0 < λ < 1, K = −K and strict convexity.

**6.2 Where λ > 0 is used.** In the factor λ of (2.2). For λ = 0 (the limit δ → |K|/2) (2.2) reads 0 = 0 and gives nothing. This agrees with the many non-elliptic solutions (Radon curves) of the limit equation.

**6.3 Where K = −K is used.** In Lemma 1 and, essentially, in the passage to C = ∂K/{±1}. If K is not symmetric and λx(θ) bisects the chords, then (2.2) is still true; but Q lives on ∂K, where ⟨x,e⟩² has two maxima and two minima. The count in Lemma 3 is a fact about functions with two monotone pieces. For four pieces it fails: for a homeomorphism T of the circle the equation q(T(s)) = q(s) can then have arbitrarily many solutions. This agrees with the known non-symmetric counterexamples.

**6.4 Where "K is not an ellipse" is used.** Only in Lemma 5(i). For an ellipse {E = 1} the functions q_Q are constant exactly for Q = ±E/‖E‖. On the annulus S∖{±E/‖E‖} the map M exists and has degree ±1. There is no contradiction, as it must be.

**6.5 Near the disc.** For x = e(s), λ = cos α and q = cos 2js one has q(s+α) − q(s−α) = −2 sin 2jα · sin 2js and 4λℓG_Q = 2λℓq′ = −2j sin 2α · sin 2js. So the linearised equation in the mode 2j is sin 2jα = j sin 2α, which holds for 0 < α < π/2 only for j = 1. (For j ≥ 2, |sin jβ| < j sin β on 0 < β < π.) This is the linear shadow of the theorem.

**6.6 Degenerate configurations.** *Segments in ∂K* are excluded by §2.1; before that, Lemma 1 allows them (case p = s₀ in its proof). *Corners of K*: x is constant on intervals of θ; the proof is written in θ, uses G_Q and σ, and never a derivative of ∂K at a point. *Intervals of constancy of Q|_C* (arcs of conics in ∂K): they occur only for Q in the countable set Z; the path in S∖Z avoids them, and §5 needs only weak unimodality. *Rational or irrational rotation number of b∘a^{-1}* plays no role.

## 7. Numerics (evidence only; not used in the proof)

Code in `code_blind_B/`, one core, `nice -n 10`.

1. `search_solutions.py`: least squares for "λx(θ) bisects its chord for all θ" among bodies with radius of curvature exp(trigonometric polynomial with the frequencies 4, 6, …, 12), i.e. 10 real parameters; the frequency 2 is removed by a linear map, so the only ellipses left are discs. 12 random starts far from the disc for each λ. "Zero" means residual < 10⁻⁹.

| λ | starts | converge to the disc | other zeros | smallest residual of the other stops |
|---|---|---|---|---|
| 0.05 | 12 | 7 | 0 | 2.1·10⁻³ |
| 0.15 | 12 | 6 | 0 | 2.9·10⁻³ |
| 0.30 | 12 | 8 | 0 | 5.4·10⁻³ |
| 0.50 | 12 | 6 | 0 | 8.7·10⁻³ |
| 0.70 | 12 | 10 | 0 | 1.4·10⁻² |
| 0.90 | 12 | 7 | 0 | 1.9·10⁻² |

The other 28 runs stopped away from a zero (local minima or the iteration limit); a finite search of this kind excludes nothing by itself.

2. `radon_start.py` (frequencies 4, …, 20): starts at two non-elliptic Radon curves, which solve the limit equation λ = 0; this is the most dangerous region, because the residual there is only about c·λ³ (c ≈ 0.2 and c ≈ 0.6 for the two curves; 2.4·10⁻⁵ and 7.3·10⁻⁵ at λ = 0.05). For λ = 0.05, 0.1, 0.2, 0.4 all 8 runs end at the disc (residual < 10⁻¹⁵, norm of the parameters < 10⁻¹²).

3. `check_lemmas.py`, part A: Lemma 1 on 30 random symmetric polygons, four values of δ, six chords each, 181 directions: min(A_y − δ)/|K| = −6·10⁻¹⁶, i.e. ≥ 0 up to rounding.
4. `check_lemmas.py`, part B: the counting argument of Lemma 3 on six non-elliptic centrally symmetric pairs (table G, invariant curve ∂K) from arXiv:1811.04981 with odd n = 5, 7, 9, where (2.2) reads Q(b) − Q(a) = 2r·(Q∘G)′. For 11 614 random forms with Q|_{∂K} unimodal, Q|_G had exactly two critical points in all cases. For 12 386 forms Q|_{∂K} was not unimodal. So the mechanism works on real examples, and these tables are not homothetic to their invariant curves, as 6.1 requires.
5. `check_lemmas.py`, part C: K with h = 1 + 0.05 cos 4θ, λ = ½ (not a solution). For the forms x₁² + s x₂² with 0.25 ≤ s ≤ 0.75 D_Q has 2 changes of sign and G_Q has 4. This is the violation of (2.2) that the proof predicts for a non-ellipse.

## 8. Literature (Q2)

**Does Q1 answer the Question on the sheet N123?** Yes, completely and affirmatively. The sheet asks: K ⊂ ℝ² origin-symmetric, K^D = λK for some D ∈ (0,½), λ > 0, no closeness to the disc; must K be an ellipse? With δ = D|K| ∈ (0,|K|/2) one has K^D = K_δ, so this is the Theorem. It contains, for symmetric K, Theorem 1.1 of Alfonseca–Nazarov–Ryabogin–Stancu–Yaskin and all partial results on the sheet that conclude "K is an ellipse" for one density. The other versions named on the sheet (non-symmetric K with restrictions on D or λ; ℝⁿ, n ≥ 3) are not answered.

**Status in the literature** (web and arXiv searches on 21 December 2026; sources opened unless stated otherwise).
- Alfonseca, Nazarov, Ryabogin, Stancu, Yaskin, Rev. Un. Mat. Argentina 69 (2026), 93–108: Theorem 1.1 (symmetric K near the disc, D in a compact subinterval of (0,½)); Theorem 1.2 (failure without symmetry).
- Werner, Ye, *On the homothety conjecture* (arXiv:0911.0642), Theorem 2: for every K there is δ(K) > 0 such that K_δ homothetic to K for some δ ≤ δ(K) forces an ellipsoid. The threshold depends on K (the proof lets δ → 0), so this does not give Q1. Theorem 1 there: the ℓ_p balls. Earlier: Schütt–Werner 1994 (sequences δ_k → 0), Stancu 2006, 2009 (C²₊, small δ); these I know from the sheet and from the citing papers.
- Fish, Ryabogin, Sun, Yaskin, arXiv:2610.10229 (October 2026): intervals of δ (Theorem 5.2 in the plane); for one δ the introduction refers to partial results only.
- Rodriguez Marcondes, Stancu, *On certain infinitesimal homothetic conditions in affine geometry* (February 2026, university repository): "In its larger generality, the conjecture remains open for centrally-symmetric convex bodies."
- Zawalski, arXiv:2507.11850 (2025): other homothety problems and the limit δ → |K|/2.
- Jerónimo-Castro, Elem. Math. 70 (2015), 95–102, asks on p. 95 whether only ellipses E have the property (2): for a homothetic copy E′ of E (centre 0, ratio > 1), every chord of E′ that is tangent to E is bisected at the point of contact and cuts off a constant area from E′. For symmetric bodies Q1 answers this. *Warning:* p. 97 of this paper says that Werner and Ye "proved the conjecture"; this is not what their Theorem 2 says (see above), and without symmetry the full conjecture is false.
- Outer (dual) billiards. That ∂K is invariant for the outer billiard about the envelope of its chords of constant area is classical (e.g. arXiv:math/9408216, Theorem 4.2, attributed there to R. Douady). Known rigidity: algebraic integrability (Tabachnikov, Pacific J. Math. 235 (2008)); foliation of the whole exterior by invariant curves (Bialy, J. Mod. Dyn. 20 (2024)). The survey arXiv:2510.03790 lists as open whether, for centrally symmetric tables, integrability on a part of the phase space suffices (§9.2). With one invariant curve I found only: a table invariant under a linear map of order k ≥ 3 with an invariant curve of k-periodic orbits is an ellipse (Theorem 8 of the survey). I found no statement about a table homothetic to one of its invariant curves; the version 6.1 seems to be new as well.
- Not accessible to me: the survey *On flotation, stability and related questions* (Alfonseca, Ryabogin, Stancu, Yaskin), announced as "to appear".

**Verdict for Q2:** Q1 is new as far as I can tell. In the brief, "known before" is correct.

## 9. What is not proved

Nothing is missing for Q1. Nothing is claimed for bodies without symmetry, or in dimension n ≥ 3. No correction of the statement is needed.
