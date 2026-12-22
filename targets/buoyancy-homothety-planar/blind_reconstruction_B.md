Curated by Paata Ivanisvili

# Blind reconstruction B (level 2): planar bodies homothetic to their body of buoyancy (target `buoyancy-homothety-planar`, N123)

Times are Pacific. Started 17:33, first version 17:37, final version 17:47, on Monday 21 December 2026.

## Verdicts

| Claim | Verdict | Remark |
|---|---|---|
| L1 | **VALID** | complete proof, section 2; with ∂K and A positively oriented both identities hold with the sign +; the second is the derivative of the first |
| L2 | **VALID** | section 3; the hypothesis "K is not an ellipse" is not needed |
| L3 | **VALID** | section 4 |
| L4 | **VALID** | section 5; the form is positive definite (its level curve is the central ellipse that osculates ∂K at X(φ)) |
| L5 | **VALID** | section 6; connectedness of the sphere minus a countable set |
| P2 | **VALID** | section 6; every δ ∈ (0,\|K\|), including δ = \|K\|/2, and every real λ ≠ 0 |
| P1 | **VALID** | special case of P2 |

The proof below is complete and self-contained; the only imported facts are the divergence theorem (for convex domains with piecewise C¹ boundary) and the implicit function theorem. No lemma of the brief had to be corrected.

## 0. Notation

e(φ) = (cos φ, sin φ), e′(φ) = (−sin φ, cos φ) = J e(φ), where J is the rotation by +90°; Jᵀ = −J. 𝕋 = ℝ/2πℤ. 𝒬 is the 3-dimensional space of quadratic forms on ℝ²,
Q(y) = Q(y,y); so the derivative of Q at y in the direction a is ∂_a Q(y) = 2Q(y,a).
C(φ) = {y ∈ K : ⟨y,e(φ)⟩ ≥ t(φ)} is the cap of area δ, 2ℓ(φ) the length of its chord, M(φ) the midpoint of the chord, E_±(φ) = M(φ) ± ℓ(φ)e′(φ).

## 1. Preliminaries

**1.1 Caps of an arbitrary convex body.** Let Ω be the open set of (φ,t) for which the line {⟨y,e(φ)⟩ = t} meets int K. For (φ,t) ∈ Ω the line meets K in {te(φ)+se′(φ) : a ≤ s ≤ b}, a = a(φ,t) < b = b(φ,t).

*a and b are continuous on Ω.* Let (φ_n,t_n) → (φ,t) in Ω and let b* be a limit point of the bounded sequence b(φ_n,t_n). As K is closed, b* ≤ b(φ,t) (and b* ≥ a(φ,t)). If b* < b(φ,t), choose s ∈ (b*, b(φ,t)). The point
te(φ)+se′(φ) is in int K (a line that meets int K has all points of its chord except the two ends in int K), so t_n e(φ_n)+se′(φ_n) ∈ K and b(φ_n,t_n) ≥ s for large n, a contradiction. The same for a.

*Lemma A.* For f continuous on ℝ² the function F(φ,t) = ∫_{K∩{⟨y,e(φ)⟩≥t}} f dy is C¹ on Ω and
∂_t F = −∫_a^b f(te+se′) ds, ∂_φ F = ∫_a^b s f(te+se′) ds.

Proof. Put f_K = f·1_K. In the coordinates y = ue(φ)+se′(φ) the first formula is Fubini's theorem and the continuity of the chord integrals. For the second, ⟨y,e(φ+ε)⟩ = u cos ε + s sin ε ≥ t means u ≥ u_ε(s) := (t − s sin ε)/cos ε, and
u_ε(s) = t − εs + O(ε²) uniformly for bounded s. So [F(φ+ε,t) − F(φ,t)]/ε = ∫ ds (1/ε)∫_{u_ε(s)}^{t} f_K(ue+se′) du. For every s ≠ a, b the function u ↦ f_K(ue+se′) is continuous at u = t (the point te+se′ is in int K or outside K), so the
inner term tends to s f_K(te+se′); it is bounded for bounded s, and dominated convergence gives the formula. Both partial derivatives are continuous on Ω because a and b are. ∎

For 0 < δ < |K| the line of the cap of area δ meets int K (otherwise the cap has area 0 or |K|). By Lemma A with f = 1, ∂_t(area) = −(b−a) < 0 and ∂_φ(area) = (b²−a²)/2; so, by the implicit function theorem, t ∈ C¹(𝕋) and

(1.1) t′(φ) = (a+b)/2, i.e. M(φ) = t(φ)e(φ) + t′(φ)e′(φ).

By Lemma A with f(y) = y the moment m(φ) = ∫_{C(φ)} y dy = δg(φ) is C¹ and m′ = ∫_a^b (te+se′)(s−t′) ds. As ∫_a^b (s−t′) ds = 0 and ∫_a^b s(s−t′) ds = ∫_a^b (s−t′)² ds = (2/3)ℓ³,

(1.2) δ g′(φ) = (2/3) ℓ(φ)³ e′(φ), with ℓ continuous and positive.

**1.2 The curve g.** By (1.2), g is C¹ on 𝕋 and (d/dφ)⟨g(φ),e(φ₀)⟩ = −(2ℓ(φ)³/3δ) sin(φ−φ₀) is < 0 on (φ₀,φ₀+π) and > 0 on (φ₀−π,φ₀). So ⟨g(·),e(φ₀)⟩ has a strict maximum at φ₀, for every φ₀. Hence g is injective; the
convex hull of the curve has the single point g(φ₀) in its face with outer normal e(φ₀), and it has positive width in every direction, because ⟨g(φ₀),e(φ₀)⟩ > ⟨g(φ₀+π),e(φ₀)⟩; so it is a convex body whose boundary is the curve g. This is B_δ(K), and g(φ) is its only boundary point with outer normal e(φ).

**1.3 Reduction to λ > 0.** Put δ* = |K| − δ. The cap of area δ* in the direction e(φ) is, up to the chord, the complement in K of the cap of area δ in the direction e(φ+π). The centroid of K is 0, so δ g_δ(φ+π) + δ* g_{δ*}(φ) = 0, i.e.
B_{δ*}(K) = −(δ/δ*) B_δ(K). If B_δ(K) = λK with λ < 0, then B_{δ*}(K) = λ*K with λ* = −λδ/δ* > 0 and δ* ∈ (0,|K|). So we may and do assume λ > 0.

**1.4 Regularity of K.** Now B_δ(K) = λK, λ > 0. By 1.2 the body K = λ⁻¹B_δ(K) has for every φ exactly one boundary point X(φ) with outer normal e(φ), λX(φ) = g(φ), and by (1.2)

(1.3) X ∈ C¹(𝕋), X′(φ) = R(φ)e′(φ), R = 2ℓ³/(3λδ), R continuous and positive.

X is a homeomorphism of 𝕋 onto ∂K, positively oriented. All faces of K are points, so K is strictly convex. Therefore a line that meets int K meets ∂K in exactly two points; an affine function L that vanishes on this line is > 0 on one of the two open arcs of ∂K between these points and
< 0 on the other (it has no zero on the arcs, and with equal signs on both arcs K = conv ∂K would lie on one side of the line). As the centroid 0 is in int K, h(φ) := ⟨X(φ),e(φ)⟩ > 0; from h′ = ⟨X′,e⟩+⟨X,e′⟩ = ⟨X,e′⟩ we get X = he + h′e′.

For Q ∈ 𝒬 put G_Q(φ) = Q(X(φ),e′(φ)); G_Q ∈ C¹(𝕋) depends linearly on Q, and by (1.3)

(1.4) (d/dφ) Q(X(φ)) = 2Q(X,X′) = 2R(φ)G_Q(φ), i.e. dQ = 2R G_Q dφ on ∂K.

So Q is constant on an arc of ∂K if and only if G_Q ≡ 0 on the corresponding interval, and dQ has the sign of G_Q.

**1.5 Sign changes.** For G ∈ C(𝕋) let S(G) be the largest k such that there are cyclically ordered points ψ₁,…,ψ_k ∈ 𝕋 with G(ψ_i)G(ψ_{i+1}) < 0 for all i (indices mod k); S(G) = 0 if there are none, and S(G) = ∞ is allowed. S(G) is even or ∞. For a closed interval I let s(G,I) be the
largest k with points ψ₀ < … < ψ_k in I and G(ψ_{i−1})G(ψ_i) < 0. We use the following facts.

(a) If G_n → G uniformly and S(G) ≥ k, then S(G_n) ≥ k for large n. (The strict inequalities persist.)

(b) If s(G,I) = k < ∞ and G does not vanish identically on I, there are points p₁ < … < p_k in the interior of I such that G is alternately ≥ 0 and ≤ 0 on the k+1 closed intervals into which they divide I. (Induction: if G(ψ₀) > 0, let p₁ = inf{ψ ∈ I : ψ > ψ₀, G(ψ) < 0} ∈ (ψ₀,ψ₁). There is no point ψ < ψ₀
with G(ψ) < 0, since s(G,I) = k; so G ≥ 0 on I left of p₁. On the part I′ of I right of p₁ there are points with G < 0 arbitrarily close to p₁, so k sign changes in I′ would give at least k+1 in I together with ψ₀; hence s(G,I′) = k−1, and ψ₁,…,ψ_k begin with the sign −.) The first interval has the sign of G(ψ₀).
Likewise, if S(G) = k with 0 < k < ∞, then k different points divide 𝕋 into k arcs on which G is alternately ≥ 0 and ≤ 0: cut 𝕋 at a point ψ₀ with G(ψ₀) > 0 and apply the first part to I = [ψ₀,ψ₀+2π], where s(G,I) = k; the first and the last interval have the sign + and are joined at ψ₀.

(c) Suppose that G_Q vanishes identically on no interval, that I is an interval, L is a function that is continuous and has only finitely many zeros on X(I), and that L dQ ≥ 0 on X(I), i.e. L(X(φ))G_Q(φ) ≥ 0 on I. Then ∫_{X(I)} L dQ > 0. (The integrand is continuous, ≥ 0 and not identically 0.)

## 2. L1

**L1.** *Let A = A(φ) ⊂ ∂K be the arc of the cap C(φ), positively oriented, w(y) = ⟨y,e(φ)⟩ − t(φ), v(y) = ⟨y,e′(φ)⟩ − t′(φ). Then*

(2.1) 2λδ G_Q(φ) = ∫_A w dQ, (2.2) 2λδ G_Q′(φ) = ∫_A v dQ, (2.3) ∫_{∂K} L dQ = 0 *for every affine L.*

By (1.1), v is the coordinate along e′(φ) measured from the midpoint of the chord.

*Orientation.* Along ∂K, (d/dψ)w(X(ψ)) = −R(ψ) sin(ψ−φ); so w > 0 on an open arc that contains X(φ), and on this arc from its beginning to its end the point X(ψ) goes counterclockwise. ∂C(φ) is A followed by the chord; the outer normal of C(φ) on the chord is −e(φ), so the chord is run through in the
direction J(−e) = −e′, from E₊ to E₋. Hence A runs from E₋ to E₊.

*Proof of (2.1).* Let ν be the outer normal and τ = Jν the positively oriented tangent of ∂C (C = C(φ), e = e(φ)). Then ⟨ν,e′⟩ = ⟨ν,Je⟩ = −⟨Jν,e⟩ = −⟨τ,e⟩, so ⟨ν,e′⟩ds = −dw on ∂C. As λX = g and δg = ∫_C y dy, the divergence theorem gives

2λδ G_Q(φ) = 2Q(∫_C y dy, e′) = ∫_C ∂_{e′}Q dy = ∫_{∂C} Q⟨ν,e′⟩ds = −∫_{∂C} Q dw = −∫_A Q dw = ∫_A w dQ,

because w = 0 on the chord, in particular at the two ends of A.

*Proof of (2.2).* By (2.1), 2λδG_Q(φ) = ∫_{∂K} (w_φ)₊ dQ, where w_φ(y) = ⟨y,e(φ)⟩ − t(φ), and dQ = 2RG_Q dψ has a continuous density. For fixed y the function φ ↦ w_φ(y) is C¹ with derivative ⟨y,e′(φ)⟩ − t′(φ) = v_φ(y), bounded uniformly in y ∈ ∂K; so φ ↦ (w_φ(y))₊ is Lipschitz with a uniform constant and,
if w_φ(y) ≠ 0, differentiable at φ with derivative v_φ(y)1_{w_φ(y)>0}. The exceptional set {y ∈ ∂K : w_φ(y) = 0} consists of two points. By dominated convergence (d/dφ)∫_{∂K}(w_φ)₊dQ = ∫_A v dQ. ∎

*Second proof of (2.2), a check.* G_Q′ = Q(X′,e′) − Q(X,e) = RQ(e′) − Q(X,e), so by (1.3) 2λδG_Q′ = (4/3)ℓ³Q(e′) − ∫_C ∂_eQ dy. As ⟨ν,e⟩ = ⟨τ,e′⟩, ∫_C ∂_eQ dy = ∫_{∂C} Q dv = ∫_A Q dv − ∫_{−ℓ}^{ℓ} Q(M+re′)dr
= ℓ(Q(E₊)+Q(E₋)) − ∫_A v dQ − 2ℓQ(M) − (2/3)ℓ³Q(e′) = (4/3)ℓ³Q(e′) − ∫_A v dQ, because Q(E₊)+Q(E₋) = 2Q(M)+2ℓ²Q(e′). This gives (2.2) again.

*Proof of (2.3).* For constant L this is clear, since ∂K is closed. For L(y) = ⟨y,a⟩: ⟨τ,a⟩ = ⟨Jν,a⟩ = −⟨ν,Ja⟩, so ∫_{∂K} L dQ = −∫_{∂K} Q⟨τ,a⟩ds = ∫_{∂K} Q⟨ν,Ja⟩ds = ∫_K ∂_{Ja}Q dy = 2Q(∫_K y dy, Ja) = 0, because the centroid of K is 0. ∎

(2.1) and (2.2) with g instead of λX are true for every convex body; this was checked numerically, see section 8. The equation λX = g is used only to replace g by λX on the left side. (2.3) is where the centroid enters.

## 3. L2

**L2.** *The forms Q ≠ 0 that are constant on some (non-degenerate) arc of ∂K are, up to factors, at most countably many.*

*Proof.* Let Q ≠ 0 be equal to the constant c on an open arc I_Q of ∂K. If c = 0, then I_Q is contained in the zero set of Q, which is {0}, a line or two lines through 0; this is impossible, because K is strictly convex. So c ≠ 0. Let Q₁ and Q₂ be two such forms with constants c₁, c₂ and suppose that the open arcs I_{Q₁}
and I_{Q₂} intersect. Then the form c₂Q₁ − c₁Q₂ vanishes on an arc of ∂K, so by the first remark it is 0, and Q₁, Q₂ are proportional. Hence, if we choose one arc I_Q for every class of proportional forms, these arcs are pairwise disjoint. A family of disjoint open arcs of ∂K is at most countable. ∎

## 4. L3

**L3.** *Let Q be constant on no arc of ∂K and let S(G_Q) ≤ 4. Then there is no φ with G_Q(φ) = G_Q′(φ) = 0. Moreover G_Q has exactly four zeros, all simple.*

*Proof.* **Step 0: S(G_Q) ≥ 4 (for every Q that is constant on no arc).** If S(G_Q) = 0, then dQ ≥ 0 or dQ ≤ 0 on ∂K, and by 1.5(c) with L = ±1 ∫_{∂K} dQ ≠ 0, a contradiction. If S(G_Q) = 2, two points p ≠ q divide ∂K into an arc where dQ ≥ 0 and an arc where dQ ≤ 0. Let L be the affine function that
vanishes on the line pq and is positive on the first arc (1.4; the line pq meets int K by strict convexity). Then L dQ ≥ 0 on ∂K, and ∫_{∂K} L dQ > 0 by 1.5(c), a contradiction to (2.3). As S(G_Q) is even, S(G_Q) ≥ 4.

**Step 1.** Suppose G_Q(φ) = G_Q′(φ) = 0. Let A be the arc of the cap C(φ), B the complementary closed arc of ∂K, M the midpoint of the chord; A and B have the common ends E₋, E₊. An affine function L with L(M) = 0 is a linear combination of w and v. So by (2.1), (2.2) and (2.3)

(4.1) ∫_A L dQ = 0 and ∫_B L dQ = 0 for every affine L with L(M) = 0,

and consequently, for every affine L,

(4.2) ∫_A L dQ = L(M)∫_A dQ, ∫_B L dQ = L(M)∫_B dQ.

**Step 2: s(G_Q,A) ≥ 2 and s(G_Q,B) ≥ 2.** (Here A and B also denote the corresponding intervals of parameters.) Let D be A or B. The function w has a constant sign in the interior of D and vanishes only at the ends. If s(G_Q,D) = 0, then ∫_D w dQ ≠ 0 by 1.5(c), against (4.1). If s(G_Q,D) = 1, there is an inner
point p of D such that dQ has one sign on the part of D before p and the opposite sign on the part after p. Let L ≠ 0 be an affine function that vanishes on the line pM. This line is not the line of the chord, because p is not on that line. As M is the midpoint of E₋E₊, L(E₋) = −L(E₊) ≠ 0. The line pM meets int K (in M),
hence meets ∂K in p and in one other point p′. If p′ were in D, L would change its sign twice between the two ends of D, or vanish at one of the ends, against L(E₋) = −L(E₊) ≠ 0. So L vanishes on D only at p and changes its sign there. Hence L dQ has a constant sign on D, and ∫_D L dQ ≠ 0 by 1.5(c), against (4.1).

**Step 3: the signs.** By Step 2 there are three points in A on which G_Q has the signs ε, −ε, ε, in this order, and three points in B on which it has the signs ε′, −ε′, ε′ (ε, ε′ = ±1). The orders are those of the positive orientation of ∂K. We may take these points in the interiors of A and B.
If ε′ = −ε, the six points show S(G_Q) ≥ 6. If s(G_Q,A) ≥ 3, there are four points in A with the signs ε, −ε, ε, −ε; together with the signs ε′, −ε′, ε′ on B this gives the cyclic sequences ε, −ε, ε, −ε, ε, −ε, ε for ε′ = ε and ε, −ε, ε, −ε, −ε, ε, −ε for ε′ = −ε; after
joining equal neighbours both have six sign changes. The same with A and B exchanged. All this is excluded by S(G_Q) ≤ 4. So s(G_Q,A) = s(G_Q,B) = 2 and ε = ε′. Replacing Q by −Q we may assume ε = 1. By 1.5(b) there are points p₁ ≠ p₂ in the interior of A and p₃ ≠ p₄ in the interior of B, in the cyclic order E₋,p₁,p₂,E₊,p₃,p₄, with

dQ ≥ 0 on E₋p₁ and p₂E₊, dQ ≤ 0 on p₁p₂; dQ ≥ 0 on E₊p₃ and p₄E₋, dQ ≤ 0 on p₃p₄.

**Step 4: contradiction.** Let L₁ be the affine function that vanishes on the line p₁p₂ and is negative on the open arc p₁p₂ ⊂ A; it is positive on the rest of ∂K except p₁, p₂. In particular L₁(E₋) > 0 and L₁(E₊) > 0, so L₁(M) = (L₁(E₋)+L₁(E₊))/2 > 0. Now L₁dQ ≥ 0 on A, so ∫_A L₁dQ > 0 by 1.5(c), and (4.2) gives
∫_A dQ > 0. In the same way, with the affine function that vanishes on the line p₃p₄ and is negative on the open arc p₃p₄ ⊂ B, ∫_B dQ > 0. But ∫_A dQ + ∫_B dQ = ∫_{∂K} dQ = 0, a contradiction. So G_Q(φ) = G_Q′(φ) = 0 is impossible.

**Step 5.** So G_Q′ ≠ 0 at every zero of G_Q. The zeros are isolated, hence finitely many, and G_Q changes its sign at each of them; so their number is S(G_Q), which is 4 by Step 0 and the hypothesis. ∎

## 5. L4

**L4.** *For every φ the forms Q with G_Q(φ) = G_Q′(φ) = 0 are the multiples of one form Q_φ ≠ 0. One can take, in the basis e = e(φ), e′ = e′(φ),*

(5.1) Q_φ(e,e) = Rh + h′², Q_φ(e,e′) = −hh′, Q_φ(e′,e′) = h² (h, h′, R at φ).

*Q_φ is positive definite and depends continuously on φ.*

*Proof.* Put α = Q(e,e), β = Q(e,e′), γ = Q(e′,e′). As X = he+h′e′ and X′ = Re′, G_Q(φ) = hβ + h′γ and G_Q′(φ) = Q(X′,e′) − Q(X,e) = Rγ − hα − h′β. As h > 0, the first equation gives β = −h′γ/h and then the second one α = (Rγ−h′β)/h = (Rh+h′²)γ/h². So the solutions are one-dimensional, and γ = h² gives (5.1).
The determinant is (Rh+h′²)h² − h²h′² = Rh³ > 0 and h² > 0; so Q_φ is positive definite. h, h′ = ⟨X,e′⟩ and R are continuous, and so is φ ↦ Q_φ. ∎

## 6. L5, P2, P1

Let Σ = {Q ∈ 𝒬 : ‖Q‖ = 1} for a Euclidean norm on 𝒬 ≅ ℝ³, a 2-sphere, and let N ⊂ Σ be the set of the Q ∈ Σ that are constant on some arc of ∂K. N is at most countable by L2 (each class of proportional forms has two elements in Σ).

**Σ∖N is connected.** For two points of Σ∖N there are uncountably many circular arcs on Σ that join them and have only these two points in common; at most countably many of them meet N.

**U := {Q ∈ Σ∖N : S(G_Q) ≤ 4} is open and closed in Σ∖N and not empty.**
- *Closed:* let Q_n ∈ U, Q_n → Q ∈ Σ∖N. Then G_{Q_n} → G_Q uniformly. If S(G_Q) ≥ 5, then S(G_{Q_n}) ≥ 5 for large n by 1.5(a), a contradiction.
- *Open:* let Q ∈ U. By L3 G_Q has exactly four zeros, all simple. If Q_n → Q, then G_{Q_n} → G_Q in C¹(𝕋), so for large n G_{Q_n} has exactly one zero near each of these four and no others; so S(G_{Q_n}) ≤ 4.
- *Not empty:* let Q(y) = ⟨y,e(0)⟩². It is constant on no arc, because ∂K contains no segment. G_Q(φ) = ⟨X(φ),e(0)⟩⟨e′(φ),e(0)⟩ = −⟨X(φ),e(0)⟩ sin φ. The line {⟨y,e(0)⟩ = 0} meets int K (in 0), so the first factor vanishes at exactly two points and has constant signs between them; sin φ also has two zeros. So S(G_Q) ≤ 4, and Q/‖Q‖ ∈ U.

Hence U = Σ∖N.

**End of the proof (L5).** Let φ ∈ 𝕋. By L4, G_{Q_φ}(φ) = G_{Q_φ}′(φ) = 0. If Q_φ/‖Q_φ‖ were in Σ∖N = U, L3 would exclude this. So Q_φ/‖Q_φ‖ ∈ N for every φ. The map φ ↦ Q_φ/‖Q_φ‖ is continuous from the connected space 𝕋 into Σ and has a countable image; a connected metric space with more than one
point is uncountable; so the map is constant: Q_φ = c(φ)Q₀ with one fixed positive definite form Q₀ and c(φ) > 0. Then G_{Q₀}(φ) = 0 for every φ, and by (1.4) Q₀ is equal to a constant c on ∂K; c > 0 because 0 ∉ ∂K. The closed curve ∂K is contained in the ellipse {Q₀ = c}, so it is the whole ellipse, and K = {Q₀ ≤ c} is an ellipse centred at 0. ∎

This proves L5 and, with 1.3 and 1.4, **P2**; no assumption of the kind "K is not an ellipse" was needed. **P1** is the special case K = −K (the centroid of K = −K is 0).

*Where the hypotheses are used.* The equation λX = g enters through (1.3) and (2.1), (2.2). That the centroid is the centre of the homothety enters through (2.3), i.e. in Step 0 and in the second half of (4.1). λ > 0 is used so that X(φ) = g(φ)/λ has the outer normal e(φ).

*Scope.* P2 is about homotheties centred at the centroid. If K = −K, or if δ = |K|/2, this is no restriction: B_δ(K) is then symmetric about the centroid 0 (for K = −K because g(φ+π) = −g(φ), for δ = |K|/2 see section 7); if B_δ(K) = λK + q, then K is symmetric about −q/λ, its centroid is −q/λ = 0, and q = 0.
For the other cases a homothety B_δ(K) = λK + q with q ≠ 0 is not covered by P2 or by this proof: (2.1), (2.2) and L2, L4 persist for the forms y ↦ Q(y−p) centred at the centre p of the homothety (p ∈ int K, because for 0 < λ < 1 the contraction maps K onto B_δ(K) ⊂ int K and p is its fixed point), but (2.3) becomes ∫_{∂K} L dQ = −2|K|Q(p,Ja) for L(y) = ⟨y,a⟩ + const, and Steps 0, 1 and 4 of L3 use (2.3). We leave this case open.

*Remark (converse).* For an ellipse centred at 0 every δ ∈ (0,|K|) gives B_δ(K) = λK with λ > 0: by linear invariance one may take the disc, where g(φ) is a positive multiple of e(φ) with a factor independent of φ. So P2 is an equivalence.

## 7. The case δ = |K|/2

The proof above does not distinguish this case. By 1.3 with δ* = δ, g(φ+π) = −g(φ): B_{|K|/2}(K) is symmetric about the centroid for every K, so B_{|K|/2}(K) = λK forces K = −K, and P2 for δ = |K|/2 is equivalent to P1 for δ = |K|/2. For K = −K the cap of area |K|/2 is K∩{⟨y,e(φ)⟩ ≥ 0}, and
⟨g(φ),e(φ)⟩ = (2/|K|)∫_{K∩{⟨y,e(φ)⟩≥0}}⟨y,e(φ)⟩dy = (1/|K|)∫_K |⟨y,e(φ)⟩|dy; so B_{|K|/2}(K) is the centroid body of K. That a planar K = −K homothetic to its centroid body is an ellipse was stated by Petty (1955) and proved in print by Balestro, Martini and Shonoda; see section 9.

## 8. Checks (not part of the proof)

*Numerical, `code_blind_B/check_identities.py`:* for 26 random non-symmetric convex bodies (support functions with random harmonics 2 to 6, centroid moved to 0), 3 random (φ, δ, Q) each, the identities 2δQ(g,e′) = ∫_A w dQ and 2δ(d/dφ)Q(g,e′) = ∫_A v dQ, which hold for every convex body, and (2.3) hold with errors below 2·10⁻⁶ (discretisation), with the signs and factors of L1.
By hand for the unit disc and the cap |ψ−φ| ≤ α, Q(y) = y₁²: λδ = (2/3)sin³α, and both sides of (2.1) are −(2/3) sin³α sin 2φ.

*Consistency at the disc.* For the body of flotation, the counterexamples without symmetry quoted in the sheet of N123 are small perturbations of the disc; a similar resonance here would be a warning against P2. By (1.3) the equation is R = cℓ³ with a constant c. For h = 1 + ε cos kφ, k ≥ 1, at the density with half-angle α ∈ (0,π), area conservation gives
δt = (sin kα/(k sin α)) cos kφ, δℓ = sin⁻¹α [cos kα − cot α (sin kα)/k] cos kφ, and the linearised equation for the mode k is

1 − k² = 3 sin⁻²α [cos kα − cot α (sin kα)/k] = (3/(k sin α)) (d/dα)(sin kα/sin α) = −(6/k) C⁽²⁾_{k−2}(cos α)

with the Gegenbauer polynomial C⁽²⁾_{k−2} (0 for k = 1). As C⁽²⁾_{k−2}(1) = (k+1)k(k−1)/6 and |C⁽²⁾_{k−2}(x)| < C⁽²⁾_{k−2}(1) for |x| < 1, k ≥ 3, the equation holds for k = 1 (translations) and k = 2 (linear maps) and for no k ≥ 3, whatever α is. So at every density the linearised equation at the disc has only the trivial solutions, in agreement with P2. (`code_blind_B/check_disc_modes.py` confirms the formula for δℓ by finite differences, error below 10⁻⁶.)

## 9. Literature (sources opened today unless stated otherwise)

- **δ = |K|/2.** V. Balestro, H. Martini, E. Shonoda, *Concepts of curvatures in normed planes*, arXiv:1702.01449, Theorem 6.2: "If the unit circle of a normed plane has constant Minkowski curvature, then the plane is Euclidean." By their formula k_m = k_e p³ (k_e the Euclidean curvature, p the radial function of the unit ball in
the direction of the tangent) this hypothesis is R(φ) = cρ_K(φ+π/2)³, which is (1.3) for K = −K, δ = |K|/2, where ℓ(φ) = ρ_K(φ+π/2). Their proof assumes that the plane is smooth and strictly convex; here this follows from 1.4. They say that Petty (*On the geometry of the Minkowski plane*, Riv. Mat. Univ. Parma 6 (1955)) stated this fact without a proof and proved the companion
fact for the anti-circle; so the credit is "stated by Petty 1955, proof in [BMS, Theorem 6.2]". Petty's paper itself was not opened, and the proof in [BMS] was read but not audited; section 6 is independent of it. By section 7 and the remark on the scope in section 6, the case δ = |K|/2 is settled for every K and every centre of homothety.
- **The question.** B. Zawalski, arXiv:2507.11850, Question 2: K ⊂ ℝⁿ convex, B_δ(K) and K homothetic for one δ; is K an ellipsoid? ("Homothetic" there allows any centre.) It is remarked there that in the plane, for K = −K and density 1/2, this is Problem 8 of Busemann and Petty. So P1 answers the planar symmetric case of Question 2, and P2 the planar case for homotheties centred at the centroid.
- **Near the disc.** V. Shaw, lecture of 30 April 2026 (DOI 10.14288/1.0452427), abstract only: for every δ ∈ (0,|K|/2) there is ε(δ) > 0 such that a planar K with (1−ε)𝔹 ⊂ K ⊂ (1+ε)𝔹 whose body of buoyancy is homothetic to K is an ellipse. P2 agrees with it and is global, but it has the restriction on the centre.
- **Tools.** (1.1) and (1.2) are the classical theorems of Dupin on floating bodies, with the classical formula (moment of inertia of the water line)/δ for the radius of curvature of the curve g. The count of sign changes against affine functions is the classical argument behind the Sturm–Hurwitz and four-vertex theorems.
- Searches today: arXiv full-text query "body of buoyancy" (one hit, 2507.11850) and one web search (homothety conjecture, body of buoyancy, plane). A global result for one density δ ≠ |K|/2 was not found. This is a short search, not a complete novelty check.

## 10. Rules

Read in the repository: the statements file B, `targets/ROLES.md`, the sheet of N123; besides these only the rules file. Third-party sources are in a folder under /tmp. The file names of the target folder were listed twice (`ls`: once before I had read the rules, once by mistake while checking my own output at the end); no other file there was opened, no git history was used, and no git command that writes was run.
