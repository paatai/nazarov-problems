Curated by Paata Ivanisvili

# Blind reconstruction C (level 1, second independent reconstructor) — problem N123, the plane

Read in the repository: `blind_statements_B.md`, the rules, `targets/ROLES.md`, the sheet `problems/N123-*/problem.tex`. Nothing else.
Monday 21 December 2026 (Pacific time): start 16:33, first version with the complete proof 16:44, final version 17:02.

## Verdicts

| Claim | Verdict | Status |
|---|---|---|
| Q1: K = −K ⊂ ℝ² convex body, K_δ = λK for **one** δ ∈ (0, \|K\|/2) and some λ > 0 ⟹ K is an ellipse | **VALID** | complete, self-contained proof in Sections 1–4; no smoothness, no closeness, no restriction on δ, λ |
| Q2: Q1 is not in print; description of the known cases | **CONFIRMED as far as searches show** | Section 7 |
| Does Q1 answer the Question on the sheet N123? | **Yes**, completely, in the affirmative ("K must be an ellipse") | D = δ/\|K\| ∈ (0,½) |

Nothing in Q1 is left unproved. Not claimed: dimension n ≥ 3; bodies without central symmetry (there the statement is false); λ = 0 (there it is false, Radon curves).

**Idea of the proof.** Let x ∈ ∂K and let [p,q] be the chord of K that touches λK at λx. It is parallel to the tangent x′ of ∂K at x and its midpoint is λx, so p, q = λx ∓ s·x′.
Hence for *every* quadratic form Q

  Q(q) − Q(p) = 4λs·Q(x,x′) = 2λs·(d/dt) Q(x(t)).

So x is a critical point of Q|∂K iff Q takes the same value at the two ends of the chord of x. Suppose Q|∂K has only one maximum and one minimum on ∂K/±.
Then the ends p, q lie on the two different monotone arcs, Q(q) − Q(p) is strictly monotone in x near the critical point, and critical points cannot be born or merge when Q
moves. So "exactly two critical points on ∂K/±" is an open and closed condition on Q, as long as no Q is constant on ∂K. It holds for Q = ⟨x,e⟩². It fails for the
form of the ellipse of largest area in K (or for a form near it), because that ellipse touches ∂K in at least two pairs ±x₁, ±x₂. So some Q is constant on ∂K, and K is an ellipse.

## 0. Conventions

u(θ) = (cos θ, sin θ), u′(θ) = (−sin θ, cos θ), det(x,y) = x₁y₂ − x₂y₁. K = −K is a convex body in ℝ² (compact, convex, with interior points), h = h_K its support function; 0 ∈ int K.
S is the 3-dimensional space of quadratic forms on ℝ²; Q(x) is the form and Q(x,y) its bilinear form; S₊ ⊂ S is the open convex cone of positive definite forms.
"Arc" means a connected subset of a circle; one point, the empty set and the whole circle are allowed. ℓ_θ = {x: ⟨x,u(θ)⟩ = t_δ(θ)}.
The area |K ∩ {⟨x,u(θ)⟩ ≥ c}| is continuous and strictly decreasing for c ∈ [−h(θ),h(θ)], equal to |K|/2 at c = 0 and to 0 at c = h(θ). Since 0 < δ < |K|/2, 0 < t_δ(θ) < h(θ).

## 1. Facts on symmetric bodies (all proved here)

**Lemma 1 (bisected chords).** Let K = −K, m ∈ int K, m ≠ 0. The set of ψ ∈ ℝ/2πℤ such that m is the midpoint of the chord of K through m in direction u(ψ) is Ψ ∪ (Ψ+π), where Ψ is a non-empty closed arc (possibly
one point) and Ψ, Ψ+π are disjoint. If K is strictly convex, then m is the midpoint of exactly one chord of K.

*Proof.* Rotate so that m = (μ,0), μ > 0. For |η| ≤ w := h_K(e₂) let K ∩ {y = η} = [l(η),r(η)] × {η} and L = r − l. L is concave and continuous on [−w,w] and even (K = −K). L(0) = 2r(0) > 2μ, because
m ∈ int K. If p and 2m − p are in ∂K, then p − 2m = −(2m − p) ∈ ∂K; so p and p − 2m are two points of ∂K at the same height η with distance 2μ. The converse is also true.
If |η| < w, then the only points of ∂K at height η are the two ends of the section, so p = (r(η),η) and L(η) = 2μ. If |η| = w, both points lie in the face K ∩ {y = η}, and L(w) ≥ 2μ.
(a) *L(w) < 2μ.* L is even and concave, so on [0,w] it is non-increasing, and it is strictly decreasing where it is below its maximum. So there is exactly one η₀ ∈ (0,w) with L(η₀) = 2μ, and p is one of the two
points (r(±η₀),±η₀). The map p ↦ 2m − p preserves the set of solutions p and changes the sign of the height, so it exchanges these two points. There is exactly one bisected chord.
(b) *L(w) ≥ 2μ.* By concavity L(η) > 2μ for |η| < w. So p lies in G₊ = {(ξ,w): l(w)+2μ ≤ ξ ≤ r(w)} or, in the face y = −w, in 2m − G₊. The directions of p − m, p ∈ G₊, form a closed arc Ψ in the open upper half
circle, those of (2m−p) − m form Ψ+π.
If K is strictly convex, then L(w) = 0 < 2μ and (a) holds. ∎

**Lemma 2 (planar case of a theorem of Meyer and Reisner).** Let K = −K, 0 < δ < |K|/2, and let m(θ) be the midpoint of the chord K ∩ ℓ_θ. Then t_δ ∈ C¹(ℝ/2πℤ), m(θ) = t_δ(θ)u(θ) + t_δ′(θ)u′(θ), h_{K_δ} = t_δ, and
ℓ_θ ∩ K_δ = {m(θ)}.

*Proof.* (i) *Derivatives of the area.* Let z ∈ ℝ², H(θ,c) = {x: ⟨x−z,u(θ)⟩ ≥ c}, and let the boundary line meet int K in the chord {z + c·u(θ) + y·u′(θ): y₋ ≤ y ≤ y₊}. Then

  ∂_θ |K ∩ H(θ,c)| = ∫_{y₋}^{y₊} y dy = ½(y₊² − y₋²),  ∂_c |K ∩ H(θ,c)| = −(y₊ − y₋).   (1)

The second formula is Fubini. For the first one write x = z + (c+a)u(θ) + y·u′(θ); then x ∈ H(θ+ε,c) iff a ≥ a_ε(y) with a_ε(y) = −εy + O(ε²), uniformly for bounded y. For y ∈ (y₋,y₊) the segment between a = 0 and a = a_ε(y) lies in K for small ε;
for y ∉ [y₋,y₊] it does not meet K for small ε. The contribution of y to the difference of areas is at most |a_ε(y)|, so dominated convergence gives (1). The ends of the chord depend continuously on (θ,c), because the line meets int K. So the area is
a C¹ function of (θ,c). With z = 0 the implicit function theorem gives t_δ ∈ C¹ and t_δ′(θ) = ½(y₊+y₋) = ⟨m(θ),u′(θ)⟩. Together with ⟨m(θ),u(θ)⟩ = t_δ(θ) this is the formula for m(θ).
(ii) *m(θ₀) ∈ K_δ.* Fix θ₀ and m = m(θ₀). Then m ∈ int K, and m ≠ 0 since ⟨m,u(θ₀)⟩ = t_δ(θ₀) > 0. Let g(φ) = |K ∩ {⟨x−m,u(φ)⟩ ≥ 0}|, φ ∈ ℝ/2πℤ. By (1) with z = m, c = 0, g ∈ C¹, and g′(φ) = 0 iff m is the midpoint of the chord through m in
direction u′(φ). By Lemma 1 the critical set of g is a union of two closed arcs I and I+π with θ₀ ∈ I, and g is constant on each of them. So the critical values of g are g(θ₀) = δ and g(θ₀+π) = |K| − δ > δ. The minimum of g is a
critical value, so min g = δ. Hence for every φ the half plane {⟨x,u(φ)⟩ ≥ ⟨m,u(φ)⟩} cuts off area at least δ, that is, ⟨m,u(φ)⟩ ≤ t_δ(φ). So m ∈ K_δ.
(iii) m(θ₀) ∈ K_δ ∩ ℓ_{θ₀} and K_δ ⊂ {⟨x,u(θ₀)⟩ ≤ t_δ(θ₀)}. So h_{K_δ}(θ₀) = t_δ(θ₀) for every θ₀. The support function of K_δ is differentiable, so each support line of K_δ has exactly one contact point. ∎

**Lemma 3 (regularity from the equation alone).** Let K = −K and K_δ = λK, 0 < δ < |K|/2, λ > 0. Then 0 < λ < 1, K is strictly convex, ∂K is a C¹ curve, and if r(θ) is the point of ∂K with outer normal u(θ), then the chord K ∩ ℓ_θ
is parallel to the tangent of ∂K at r(θ) and its midpoint is λr(θ).

*Proof.* λh = h_{K_δ} = t_δ ∈ (0,h). So λ ∈ (0,1) and h ∈ C¹. A convex body with a differentiable support function has one contact point in each direction, so ∂K contains no segment: K is strictly convex. The contact point is
r(θ) = hu + h′u′ = m(θ)/λ by Lemma 2. Suppose a point r₀ ∈ ∂K has two different outer unit normals u(θ₁), u(θ₂); they are not opposite, since int K ≠ ∅. Then m(θ₁) = m(θ₂) = λr₀, so λr₀ is the midpoint of two chords of K
with different directions. But λr₀ ∈ int K, λr₀ ≠ 0, and K is strictly convex: this contradicts Lemma 1. So every boundary point has exactly one outer normal, and ∂K is C¹. ∎

## 2. The chord map and the chord identity

From now on K = −K and K_δ = λK as in Q1. Let x: ℝ → ∂K be the counterclockwise parametrisation with det(x,x′) = 1. It exists and is C¹: if σ is arc length and τ the unit tangent, put dt = det(x,τ)dσ, where det(x,τ) = h(normal) > 0 is continuous.
Here t is twice the swept area. Put P = |K|. By symmetry x(t+P) = −x(t). The polar angle of x(t) and the normal angle θ(t) of ∂K at x(t) are increasing homeomorphisms of ℝ (for θ(t): C¹ and strict convexity), and both increase by π when t increases by P.

**Lemma 4.** There are a continuous function s > 0 and increasing homeomorphisms α, β of ℝ that commute with t ↦ t+P, such that

  x(α(t)) = p(t) := λx(t) − s(t)x′(t),  x(β(t)) = q(t) := λx(t) + s(t)x′(t),  t−P < α(t) < t < β(t) < t+P,  **0 < β(t) − α(t) < P.**

*Proof.* By Lemma 3 the chord K ∩ ℓ_{θ(t)} has midpoint λx(t) and direction x′(t). This defines s(t) > 0, and s is continuous. det(p,x) = s > 0 and det(x,q) = s > 0 give unique α(t) ∈ (t−P,t) and β(t) ∈ (t,t+P). So β−α ∈ (0,2P), and
det(p,q) = 2λs > 0 gives β−α ∈ (0,P). (This is where λ > 0 is used.) α and β are continuous, and they commute with the shift because p(t+P) = −p(t), q(t+P) = −q(t).
*Monotonicity.* Let t₁ < t₂ be close, θᵢ = θ(tᵢ), and let Cᵢ be the cap of area δ cut off by ℓ_{θᵢ}. As t₂ − t₁ → 0, |C₁∩C₂| → δ > 0 and |K∖(C₁∪C₂)| → |K| − δ > 0. Moreover |C₁∖C₂| = |C₂∖C₁|, and this number is not 0: otherwise C₁ = C₂ and
the two chords coincide, but θ₁ ≠ θ₂. So int K has points in each of the four open sectors defined by the two lines. The convex hull of four such points contains the crossing point z of the lines, so z ∈ int K. Now q(tᵢ) is the
exit point of the ray z + ℝ₊u′(θᵢ), and p(tᵢ) that of z − ℝ₊u′(θᵢ). From i = 1 to i = 2 the rays turn counterclockwise by θ₂ − θ₁ ∈ (0,π). So the counterclockwise arc of ∂K from q(t₁) to q(t₂) does not contain p(t₁). As β is continuous, for t₂ close to t₁ this
means β(t₂) > β(t₁) (if β(t₂) < β(t₁), then that arc would be almost all of ∂K and would contain p(t₁)). In the same way α(t₂) > α(t₁). By periodicity and uniform continuity "close" is uniform in t₁. So α, β are strictly increasing; since they commute with
t ↦ t+P they are onto. ∎

**Lemma 5 (chord identity).** For Q ∈ S put f_Q(t) = Q(x(t)). Then f_Q is C¹ and P-periodic, f_Q′ = 2Q(x,x′), and for all t

  **f_Q(β(t)) − f_Q(α(t)) = 2λ s(t) f_Q′(t).**   (2)

*Proof.* Q(λx+sx′) − Q(λx−sx′) = 4λs·Q(x,x′). ∎

So f_Q′(t) = 0 iff f_Q(α(t)) = f_Q(β(t)). For T ∈ SL(2) the body TK solves the same equation with the same δ and λ, and its function f_Q is the function f_{Q∘T} of K; so the whole family {f_Q} is attached to the equation, not to a position of K.

**K is an ellipse iff f_Q is constant for some Q ≠ 0.** Let f_Q ≡ c. If c = 0, then Q vanishes on every line through 0, so Q = 0. If c ≠ 0, then Q/c = 1 on ∂K; since ∂K meets every ray from 0, Q/c is positive definite and ∂K = {Q/c = 1}. The converse is clear.

## 3. Forms with exactly two critical points

**Assume, for contradiction, that K is not an ellipse.** Then f_Q is non-constant for every Q ∈ S∖{0}. Put

  𝒰 = {Q ∈ S∖{0}: f_Q′ has exactly two zeros in ℝ/Pℤ}.

For Q ∈ 𝒰 the two zeros are the minimum point a and the maximum point b. With lifts a < b < a+P: f_Q′ > 0 on (a,b) and f_Q′ < 0 on (b,a+P).
A continuous P-periodic function f is called *weakly unimodal* if there are a ≤ b ≤ a+P such that f is non-decreasing on [a,b] and non-increasing on [b,a+P]. Then every set {f ≥ c} and the set {f = min f} are arcs of ℝ/Pℤ. A uniform limit of
weakly unimodal functions is weakly unimodal (choose aₙ ∈ [0,P] and pass to a subsequence with aₙ → a, bₙ → b). If Q ∈ 𝒰, then f_Q is weakly unimodal.

**Lemma 6 (start).** Q₀(x) = ⟨x,e⟩² ∈ 𝒰 for every unit vector e.
*Proof.* f′ = 2⟨x,e⟩⟨x′,e⟩. ⟨x(t),e⟩ = 0 for exactly one t mod P (polar angle). ⟨x′(t),e⟩ = 0 iff the normal at x(t) is ±e, that is, for exactly one t mod P (normal angle). The two values of t are different, because x and x′ are linearly independent. ∎

**Lemma 7 (stability).** 𝒰 is open in S.
*Proof.* Let Q ∈ 𝒰, f = f_Q and a < b < a+P as above. On ℝ/Pℤ f takes the values min f and max f once, and every value between them exactly twice, once in (a,b) and once in (b,a+P).
*Near b.* By (2) f(α(b)) = f(β(b)), and α(b) ≢ β(b) mod P by Lemma 4. So one of α(b), β(b) is in (a,b)+Pℤ and the other one in (b,a+P)+Pℤ. We have α(b) ∈ (b−P,b), β(b) ∈ (b,b+P). If α(b) were in (b−P,a), then β(b) would be in (a+P,b+P) and
β(b)−α(b) > P, a contradiction. So α(b) ∈ (a,b) and β(b) ∈ (b,a+P). Choose ε > 0 with A := α([b−ε,b+ε]) ⊂ (a,b) and B := β([b−ε,b+ε]) ⊂ (b,a+P). For R ∈ S close to Q the function f_R′ = 2R(x,x′) is uniformly close to f′, so f_R′ > 0 on A and f_R′ < 0 on B.
Since α and β are increasing, t ↦ f_R(β(t)) − f_R(α(t)) is strictly decreasing on [b−ε,b+ε]. By (2) f_R′ has at most one zero there.
*Near a:* apply this to −Q. *Elsewhere* mod P, |f′| has a positive lower bound, so f_R′ ≠ 0 for R close to Q. So f_R′ has at most two zeros mod P. It has at least two, since f_R is not constant. So R ∈ 𝒰. ∎

**Lemma 8 (no degenerate limits).** Let Q ∈ S∖{0}, let f_Q be weakly unimodal and not constant on any interval of positive length. Then Q ∈ 𝒰.
*Proof.* Let f = f_Q, with a ≤ b ≤ a+P from the definition. If b = a or b = a+P, f would be constant. So a < b < a+P, f is strictly increasing on [a,b] and strictly decreasing on [b,a+P]. Hence, if f(v) = f(w) and v ≢ w mod P, then one of v, w is in (a,b)+Pℤ
and the other one in (b,a+P)+Pℤ. Let f′(t) = 0. By (2) and Lemma 4 f(α(t)) = f(β(t)) and 0 < β(t)−α(t) < P. After a shift of t by a multiple of P one of the following holds:
(I) α(t) ∈ (a,b), β(t) ∈ (b,a+P);  (II) α(t) ∈ (b,a+P), β(t) ∈ (a+P,b+P).
The set of t with (I) is an interval, because α, β are increasing homeomorphisms. On it f∘β is strictly decreasing and f∘α strictly increasing, so f∘β − f∘α has at most one zero. The set of t with (II) is an interval on which f∘β is strictly increasing and f∘α strictly
decreasing: again at most one zero. So f′ has at most two zeros mod P, and at least two. ∎

**Proposition 9.** If K is not an ellipse, then f_Q is weakly unimodal for every Q ∈ S₊.
*Proof.* Let D = {Q ∈ S₊: tr Q = 1}, an open disc in the plane {tr Q = 1}, and let Z be the set of all Q ∈ D such that f_Q is constant on some interval of positive length.
*Z is countable.* Such an interval contains an interval J with rational ends, and f_Q = c > 0 on J. If Q₁, Q₂ ∈ D have the constant values c₁, c₂ on the same J, then Q₁/c₁ − Q₂/c₂ vanishes on x(J), hence on infinitely many lines through 0, hence Q₁/c₁ = Q₂/c₂; the trace gives
Q₁ = Q₂. So each of the countably many J belongs to at most one Q.
*D∖Z is dense in D and path-connected.* Given y₁ ≠ y₂ in D∖Z, the paths y₁ → w → y₂ with w in D on the bisector of [y₁,y₂] are uncountably many and meet only in y₁, y₂. So one of them avoids Z.
*D∖Z ⊂ 𝒰.* Q₀ = x₁² is a boundary point of D and Q₀ ∈ 𝒰. By Lemma 7 𝒰 ∩ D contains a non-empty open subset of D, so there is a point Q⁰ ∈ 𝒰 ∩ (D∖Z). Let Q¹ ∈ D∖Z be arbitrary and let Q^τ, 0 ≤ τ ≤ 1, be a path in D∖Z from Q⁰ to Q¹. The set M = {τ: Q^τ ∈ 𝒰} contains 0 and is open in
[0,1] by Lemma 7. M is closed: if τₙ ∈ M and τₙ → τ, then f_{Q^τ} is a uniform limit of weakly unimodal functions, so it is weakly unimodal; as Q^τ ∉ Z, Lemma 8 gives Q^τ ∈ 𝒰. So M = [0,1] and Q¹ ∈ 𝒰.
By density and uniform limits f_Q is weakly unimodal for every Q ∈ D, and by scaling for every Q ∈ S₊. ∎

## 4. The extremal ellipse and the end of the proof

**Lemma 10.** Let K = −K ⊂ ℝ² be any convex body that is not an ellipse. Then there is Q ∈ S₊ such that Q|∂K, as a function on the circle ∂K/±, is not weakly unimodal.

*Proof.* Let E = {Q ≤ 1} be an ellipse of largest area among all ellipses with centre 0 contained in K. It exists by compactness (the ellipses lie in K, so their axes are bounded, and an area bounded below bounds the axes from below). E ⊂ K iff Q ≥ 1 on ∂K, and |E| = π/√(det Q).
So Q has the smallest determinant among all forms in S₊ that are ≥ 1 on ∂K. The statement of the lemma does not change under linear maps, so let Q = |x|². Write ∂K = {ρ(φ)u(φ)} with ρ ≥ 1 continuous and π-periodic, and use φ ∈ ℝ/πℤ as the coordinate on ∂K/±
(weak unimodality does not depend on the parametrisation). Let Θ = {φ: ρ(φ) = 1}, a closed set.
*Claim: Θ is not contained in an open arc of length π/2.* Suppose Θ ⊂ (φ*−π/4, φ*+π/4). B(x) = |x|² cos 2(φ−φ*) is a quadratic form of trace 0 with eigenvalues ±1. Let Q_ε = |x|² + εB, so det Q_ε = 1−ε² < 1. On ∂K Q_ε = ρ²(1+ε cos 2(φ−φ*)). Where the cosine is positive, Q_ε ≥ 1.
The remaining φ form a compact set disjoint from Θ, so there ρ² ≥ 1+η with some η > 0, and Q_ε ≥ (1+η)(1−ε) ≥ 1 for small ε. So Q_ε is admissible with a smaller determinant, a contradiction.
*Case A: Θ is not an arc.* f = |x|² has minimum 1 on ∂K, attained exactly on Θ. For a weakly unimodal function this set is an arc. So Q = |x|² is as required.
*Case B: Θ is an arc.* Θ ≠ ℝ/πℤ, since K is not a disc. By the claim Θ = [φ₁,φ₂] with ℓ := φ₂−φ₁ ∈ [π/2,π). Let φ* = (φ₁+φ₂)/2 and let B, Q_ε be as above. On Θ we have ρ = 1, so f_{Q_ε}(φ*) = 1+ε and f_{Q_ε}(φ₁) = f_{Q_ε}(φ₂) = 1+ε cos ℓ ≤ 1. Take φ₃ ∉ Θ and write
ρ(φ₃)² = 1+3η, η > 0. For 0 < ε ≤ η/(1+3η) we get f_{Q_ε}(φ₃) ≥ (1+3η)(1−ε) ≥ 1+2η > 1+ε. So the set {f_{Q_ε} ≥ 1+ε} contains φ* and φ₃, but not φ₁ and φ₂, which separate φ* from φ₃ on the circle ℝ/πℤ. It is not an arc, so f_{Q_ε} is not weakly unimodal, and Q_ε ∈ S₊. ∎

**Theorem (Q1).** Let K = −K ⊂ ℝ² be a convex body with K_δ = λK for one δ ∈ (0,|K|/2) and some λ > 0. Then K is an ellipse.
*Proof.* If K is not an ellipse, Proposition 9 and Lemma 10 contradict each other. ∎

## 5. Use of the hypotheses, degenerate cases, consistency

**Degenerate configurations.**
- Corners of K, segments in ∂K, corners of K_δ: excluded by Lemma 3 from the equation alone. (For a square K_δ has corners for every δ; so this is not automatic. Case (b) of Lemma 1 covers such K in Lemma 2.)
- Points of ∂K with zero, infinite or undefined curvature: allowed. Only C¹ regularity of ∂K and monotonicity (not differentiability) of α, β are used.
- Intervals of constancy of f_Q, i.e. arcs of ∂K on centred conics: *not* excluded a priori. They are avoided by the path in Proposition 9 (countable set Z) and treated by Case B in Lemma 10.
- Rational or irrational rotation number of the chord map: plays no role.

**Where each hypothesis enters, or: why the proof does not prove too much.**
- *λ > 0.* For λ = 0 we have q = −p, β − α = P, and (2) reads 0 = 0. Then Lemmas 7 and 8 have no content. This is correct: for λ → 0 the limiting equation has all Radon curves as solutions.
- *K = −K.* If the chord property holds without symmetry, (2) is still true, but f_Q has only the period 2|K| and Q₀ = ⟨x,e⟩² has four critical points on this period. A level is then taken up to four times, both ends of the chord may lie on increasing arcs, and Lemmas 7 and 8 fail. This is correct: there
  are non-symmetric counterexamples (Alfonseca, Nazarov, Ryabogin, Stancu, Yaskin, Theorem 1.2). Test T3 below shows this on a computed counterexample.
- *Homothety.* (2) needs that the contact point λx(t) comes from the *same* curve as p and q. For the symmetric non-elliptic outer billiard tables L with an invariant curve ∂K found by Bialy, Mironov and Shalom (e^{it}+εe^{int}, n odd, n ≥ 5) one has K = −K, K_δ = L, but L is not a multiple of K (test T6).
- *Linear version.* At the disc, with λ = cos ω, (2) becomes f(t+ω) − f(t−ω) = sin 2ω·f′(t) for π-periodic f. The mode e^{2int} is a solution iff sin nψ = n sin ψ, ψ = 2ω ∈ (0,π), and this is impossible for n ≥ 2. Lemmas 7 and 8 are the non-linear form of |sin nψ| < n sin ψ.

**Outer billiards form.** Let L = −L be a convex body, 0 < λ < 1, K = L/λ. Suppose that every support line of L cuts K in a chord whose midpoint lies in L (that is, ∂K is an invariant curve of the outer billiard map about L). Then L is an ellipse.
*Proof.* Let A(θ) be the area cut off from K by the support line of L with normal u(θ). By (1) and since h_L is Lipschitz, A is Lipschitz, and where h_L is differentiable the contact point is h_L u + h_L′u′ = midpoint m, so A′ = (y₊−y₋)(⟨m,u′⟩ − h_L′) = 0. So A ≡ δ, t_δ = h_L, δ < |K|/2, K_δ = L = λK, and the Theorem applies. ∎
Conversely K_δ = λK gives this property by Lemma 2. So Q1 says exactly: an origin-symmetric outer billiard table that is homothetic (from its centre) to one of its invariant curves is an ellipse.

## 6. Numerical checks (evidence only; 1 core; `code_blind_C/checks.py`, `code_blind_C/checks2.py`)

| Test | What | Result |
|---|---|---|
| T1 | Lemma 2 for 60 random symmetric polygons, random δ: max of ⟨m,u⟩ − t_δ(u) over midpoints m, directions u | 1·10⁻¹⁵ (must be ≤ 0) |
| T2 | Lemma 1, strictly convex bodies, random m: number of p with p, 2m−p ∈ ∂K | always 2 |
| T3 | Identity (2) on a genuine non-elliptic solution (5-fold symmetric, not origin-symmetric, λ ≈ 0.1480, computed by Newton) | area constant to 1·10⁻⁸, (2) holds to 3·10⁻⁷ (size of the terms 1·10⁻²); ⟨x,e⟩² has 4, \|x\|² has 10 critical points |
| T4 | Mechanism: for random circle homeomorphisms α, β the operator g ↦ w⁻¹∫_α^β g has \|μ₄\| < \|μ₃\| | max ratio 0.944 |
| T5 | Lemma 10: square, hexagon, ℓ₄ ball (Case A); discs with two corners, contact arcs 1.57, 2.0, 2.8 (Case B) | at least 4 critical points mod ± in each case |
| T6 | Bialy–Mironov–Shalom table, n = 5: K = −K, K_δ = L | area constant to 7·10⁻¹⁶, h_L/h_K varies in [0.594, 0.631] |
| T7 | Attempt to refute Q1: least squares for K_δ = λK from 30 random symmetric bodies, λ ∈ {0.05, 0.15, 0.4, 0.7, 0.9}, start non-ellipticity (relative size of the harmonics ≥ 4 of h²) up to 8·10⁻² | all 30 runs end with residual ≤ 1.1·10⁻⁷ and non-ellipticity ≤ 4.4·10⁻⁷, i.e. at ellipses up to the truncation of h at order 12 |
| T8 | Core of Lemmas 7 and 8: 20000 random trials (half of them with unimodal f, half with two maxima), α, β increasing, 0 < β−α < 1: number of sign changes of f∘β − f∘α per period | unimodal f: never more than 2; two maxima (comparison): up to 18 |

## 7. Q2: literature (searched 21 December 2026; sources kept in /tmp)

**Known cases for one fixed density.** The description in the brief is correct as far as I could check.
- Alfonseca, Nazarov, Ryabogin, Stancu, Yaskin (Rev. Un. Mat. Argentina 69 (2026), 93–108; publisher's file read): Theorem 1.1, symmetric K near the disc, D in a compact interval; Theorem 1.2, infinitely many non-symmetric solutions.
- Schütt–Werner 1994, Stancu 2006/2009, Werner–Ye 2011: δ small depending on K (quoted from the introductions of later papers; I did not reopen the originals).
- Fish, Ryabogin, Sun, Yaskin (arXiv:2610.10229, October 2026), Theorem 5.2: planar K with K_δ = λ(δ)K for all δ in an open interval; no result for one δ in the symmetric case.
- Zawalski (arXiv:2507.11850): different assumption (body of flotation homothetic to body of buoyancy, one third of the affine length).
- A manuscript of Rodriguez Marcondes and Stancu (repository of Concordia University, February 2026) says: "In its larger generality, the conjecture remains open for centrally-symmetric convex bodies."

**Older formulation of the question.** Jerónimo-Castro (Elem. Math. 70 (2015), 95–102) lists the property "the midpoint of every chord of E′ which is tangent to E belongs to E" for a homothetic pair E, E′ and asks whether bodies other than ellipses have it. His Theorem 1 concerns illumination bodies and needs *all* δ > 0. It does not contain Q1.
Theorem 1.2 above answers his question for general K (yes, others exist); Q1 answers it for K = −K (no).

**Outer (dual) billiards.** Found: Tabachnikov (commuting dual billiard maps, Geom. Dedicata 1994; algebraically integrable outer billiards, Pacific J. Math. 2008), Bialy (arXiv:2306.12494: exterior foliated by invariant curves ⟹ ellipse), Arnold–Tabachnikov (Arnold Math. J. 7 (2021), 483–491; area Poritsky property: constant cut-off area for *all*
small parameters ⟹ conic), Bialy–Tsodikovich (arXiv:2106.06956, Theorem 2: one invariant curve of k-periodic orbits and a linear symmetry of order k ≥ 3 ⟹ ellipse), Bialy–Mironov–Shalom (arXiv:1811.04981: symmetric non-elliptic tables with finitely many invariant curves), survey arXiv:2510.03790. The closest is Bialy–Tsodikovich: one invariant
curve plus symmetry, but with periodic orbits and order ≥ 3 instead of homothety. I found no statement on a table homothetic to its own invariant curve.
A search of the preprint server for "homothety conjecture" gives three papers only: arXiv:0911.0642 (Werner–Ye), 2507.11850, 2610.10229; none contains Q1.
So Q1 is **not in print as far as I can tell**. Limits of this search: web and preprint search only, no complete citation search, the 2026 survey on flotation (Alfonseca, Ryabogin, Stancu, Yaskin) not seen.

**Meyer–Reisner 1991, Theorem 3** (text of the article opened): for 0-symmetric K ⊂ ℝⁿ and 0 < δ < |K|/2 there is a 0-symmetric convex body K_δ ⊂ K such that (a) every support hyperplane of K_δ cuts off volume δ; (b) K_δ is strictly convex; (c) if K is smooth and strictly convex, ∂K_δ is C²; (d) every x ∈ ∂K_δ is the centroid of H ∩ K for
every support hyperplane H of K_δ at x. This agrees with the brief. I do not use it: Lemma 2 is an independent proof in the plane.

**The sheet N123.** The Question there (symmetric planar global case) is exactly Q1 with D = δ/|K| ∈ (0,½). The answer is **yes, K must be an ellipse**. This also settles the two items listed there as still open: uniform local rigidity in C², and symmetric solutions with D → ½ whose normalised limits are non-smooth Radon curves; such
non-elliptic solutions do not exist for any D < ½. (For D ≥ ½ and K = −K the body K^D is empty or {0}, so K^D = λK with λ > 0 is impossible.)

## 8. Points for an auditor
1. Lemma 4, 0 < β−α < P: here λ > 0 and K = −K are used together. All later arguments depend on it.
2. Lemma 7 at b: α(b) and β(b) are on *different* monotone arcs; this uses β−α < P and that f takes no value three times.
3. Lemma 8 needs only (2), monotone α, β and the absence of intervals of constancy; no curvature.
4. Proposition 9: the starting form Q₀ is degenerate (∉ S₊), only a neighbourhood of it is used.
5. Lemma 10, Case B is needed: ∂K may contain an arc of the extremal ellipse.
