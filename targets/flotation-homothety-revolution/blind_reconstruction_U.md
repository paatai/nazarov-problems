Curated by Paata Ivanisvili

# Blind reconstruction U (level 1) — one density, unconditional bodies, body of buoyancy

Role: blind reconstructor, level 1. Read before the proof was found: the rules file, `blind_statements_U.md`, `targets/ROLES.md` and the problem sheet of N123.
No other file of the target folder was listed or opened. The proof of U1 was complete and written down (17:31 PT) before any literature was opened; the literature (Section 8) was read afterwards.
Monday 21 December 2026, started 17:23 PT, first version 17:31 PT, final version 17:46 PT.

## Verdict

| Claim | Verdict |
|---|---|
| **U1**: all n ≥ 2, all δ ∈ (0,\|K\|), all λ > 0, no smoothness, no closeness to an ellipsoid | **VALID** — complete proof in Sections 0–5 |
| **U2**: for δ ≠ \|K\|/2 the claim U1 is not in print | **Confirmed as far as we can tell** (searches in Section 8), with two remarks on credit: the mechanism for δ = \|K\|/2 is in an unrefereed preprint, and one 2025 paper on small δ must be read before the sheet is final |
| Extra (not requested, same proof, not audited) | K = −K and reflections of K whose normals span ℝⁿ suffice, for every δ (Section 6) |

**Idea.** Let y = ∇h_K(u) be the boundary point with normal u and q_k(u) = y_k/u_k > 0. The equation B_δ(K) = λK and the divergence theorem show that for i ≠ j the two *positive* functions q_i and q_j
are eigenfunctions of the *same* integral operator with the *same* eigenvalue, and the reflections make its kernel nonnegative. So q_j/q_i is constant once the operator is irreducible (Perron–Frobenius);
irreducibility is a short geometric argument with the zero set of q_j − (min q_j/q_i)·q_i. If all the ratios q_j/q_i are constant, K is an ellipsoid.
Imported facts: only the divergence theorem for Lipschitz fields on convex bodies and dominated convergence; everything else is proved here.

---

## 0. Setting and reductions

|·| is volume or Euclidean length, dS the (n−1)-dimensional surface measure, e_1,…,e_n the standard basis, s_k the reflection x_k ↦ −x_k, a_+ = max(a,0).
For u ∈ ℝⁿ∖{0}: C(u) = K ∩ {⟨x,u⟩ ≥ t(u)} with |C(u)| = δ, H(u) = {⟨x,u⟩ = t(u)}, x(u) = (1/δ)∫_{C(u)} x dx, B = B_δ(K); so h_B(u) = ⟨x(u),u⟩.

**(0.1) Bathtub principle.** If f: K → [0,1] is measurable and ∫_K f = δ, then ∫_K f⟨x,u⟩dx ≤ ∫_{C(u)}⟨x,u⟩dx, with equality only if f = 1_{C(u)} a.e.
Indeed ∫_K (1_{C(u)} − f)(⟨x,u⟩ − t(u)) dx has an integrand ≥ 0, and it vanishes a.e. only if f = 1_{C(u)} a.e. (H(u) is a null set).
Hence B = {(1/δ)∫_K f(x)x dx : 0 ≤ f ≤ 1, ∫_K f = δ}: this set is convex and compact and has the support function h_B. It follows that B_{|det A|δ}(AK) = A·B_δ(K) for A ∈ GL(n).
So in U1 **we may assume that K itself is unconditional**; then K = −K and 0 ∈ int K.

**(0.2) Reduction to δ ≤ |K|/2.** Let K = −K. Up to a null set K∖C_δ(u) = −C_{|K|−δ}(u), and ∫_K x dx = 0; so δ x_δ(u) = (|K|−δ) x_{|K|−δ}(u), i.e.
B_{|K|−δ}(K) = (δ/(|K|−δ)) B_δ(K). If the hypothesis holds for δ, it holds for |K|−δ with another λ > 0. So **we may assume 0 < δ ≤ |K|/2.** Then

  0 ≤ t(u) < h_K(u) for every u ≠ 0.  (0.3)

t is continuous (|K ∩ {⟨x,u⟩ ≥ s}| is continuous in (u,s) and strictly decreasing in s ∈ [−h_K(u),h_K(u)]) and homogeneous of degree 1. H(u) meets int K, since −h_K(u) < t(u) < h_K(u).

**Standing assumptions in Sections 1–4:** K = −K, 0 < δ ≤ |K|/2, B_δ(K) = λK with λ > 0, i ≠ j are fixed indices, and s_iK = K = s_jK. An unconditional body satisfies this for all pairs i ≠ j.

## 1. Regularity that comes for free

**(1.1) h_K ∈ C¹(ℝⁿ∖{0}), K is strictly convex, and ∇h_K(u) = x(u)/λ.** The map u ↦ x(u) is continuous, because t is continuous and, as u' → u, 1_{C(u')} → 1_{C(u)} off the null set H(u). Since x(u), x(v) ∈ B, we have h_B(v) ≥ ⟨x(u),v⟩ and h_B(u) ≥ ⟨x(v),u⟩, i.e.
⟨x(u),v−u⟩ ≤ h_B(v) − h_B(u) ≤ ⟨x(v),v−u⟩. So h_B(v) − h_B(u) − ⟨x(u),v−u⟩ is between 0 and ⟨x(v)−x(u),v−u⟩ = o(|v−u|): h_B is differentiable at u, and ∇h_B(u) = x(u) is continuous. By (0.1), x(u) is the only point of B at which ⟨·,u⟩ is maximal; so B is strictly convex. Now K = B/λ.

**(1.2) Every y ∈ ∂K has exactly one outer unit normal ν(y), and ν: ∂K → S^{n−1} is a homeomorphism with inverse u ↦ ∇h_K(u).** Let u, v be unit normals at y. Then y = ∇h_K(u) = ∇h_K(v), so x(u) = x(v), and f = 1_{C(v)}
gives equality in (0.1) for u; hence C(u) = C(v) up to a null set. Take p ∈ H(u) ∩ int K. In a small ball around p, contained in K, the half-spaces {⟨x,u⟩ ≥ t(u)} and {⟨x,v⟩ ≥ t(v)} coincide a.e., and p is on the boundary of the first one; so u = v.
Thus u ↦ ∇h_K(u) is a continuous bijection of the compact space S^{n−1} onto ∂K.

**(1.3) The functions q_i, q_j.** Let k ∈ {i,j}. For u_k ≠ 0 put q_k(u) = ∂_k h_K(u)/u_k. *q_k extends to a continuous function ℝⁿ∖{0} → (0,∞).* It is invariant under s_i and s_j and homogeneous of degree −1, and

  ∂_k h_K(u) = q_k(u)u_k for all u ≠ 0, equivalently y_k = q_k(ν(y))ν_k(y) for y ∈ ∂K.  (1.4)

*Proof.* h_K∘s_k = h_K, so we may take u_k > 0. Write x = (x_k,x'), x' ∈ e_k^⊥, u = (u_k,u'), K' = K ∩ e_k^⊥ (= the projection of K to e_k^⊥, as s_kK = K), ℓ(x') = max{s : (s,x') ∈ K} on K' and ℓ = 0 outside K'.
For fixed x' ∈ K' the set C(u) is given by x_k ∈ [−ℓ,ℓ], x_k ≥ c := (t(u) − ⟨x',u'⟩)/u_k, and the integral of x_k over it is ½(ℓ² − c²)_+. So

  q_k(u) = x_k(u)/(λu_k) = (1/(2λδu_k)) ∫_{e_k^⊥} ( ℓ(x')² − (t(u) − ⟨x',u'⟩)²/u_k² )_+ dx'.  (1.5)

This is positive: a point (x_k,x') ∈ H(u) ∩ int K has x_k = c and |c| < ℓ(x'), and |c| < ℓ persists near x'. Continuity where u_k ≠ 0 is (1.1). Now let u → u⁰ ≠ 0, where u⁰_k = 0 and u_k > 0. Then u' → u⁰.
Choose rotations O_u → Id of e_k^⊥ that take u⁰/|u⁰| to u'/|u'|, and substitute x' = O_u[((t(u) − u_kτ)/|u'|) u⁰/|u⁰| + x''], τ ∈ ℝ, x'' ∈ e_k^⊥ ∩ (u⁰)^⊥. Then (t(u) − ⟨x',u'⟩)/u_k = τ, dx' = (u_k/|u'|) dτ dx'', and

  q_k(u) = (1/(2λδ|u'|)) ∬ ( ℓ(x')² − τ² )_+ dτ dx''.

For fixed (τ,x'') we have x' → X(x'') := t(u⁰)u⁰/|u⁰|² + x''. The function ℓ is continuous off the relative boundary of K'. The hyperplane {X(x'')} of e_k^⊥ is the projection of H(u⁰), which is parallel to e_k and meets int K; so it meets the relative
interior of K', and hence it meets the relative boundary of K' in a set of (n−2)-dimensional measure 0. The integrands are bounded and have bounded supports. By dominated convergence
q_k(u) → (1/(2λδ|u⁰|)) ∫ (4/3) ℓ(X(x''))³ dx'' > 0, a number that depends only on u⁰. So the extension by these limits is continuous and positive. (For n = 2 the integral over x'' is the value at one point.)
If u_k = 0, then ∂_k h_K(u) = 0 by symmetry; this gives (1.4). ∎

By (1.4), *y_i and ν_i(y) have the same sign (and vanish together), and so do y_j and ν_j(y).*

## 2. The main identity

Write y = (z,w) with z = (y_i,y_j) ∈ ℝ² and w = (y_k)_{k≠i,j} ∈ ℝ^{n−2}, and u = (z_u,w_u) in the same way (for n = 2 there is no w).

**Lemma 1.** *For all u with u_i, u_j > 0, and for q = q_i and for q = q_j,*

  λδ q(u) u_i u_j = ∫_{∂K ∩ {y_i>0, y_j>0}} N(y,u) q(ν(y)) ν_i(y)ν_j(y) dS(y),  (2.1)

  N(y,u) = min{ 2y_iu_i, 2y_ju_j, (y_iu_i + y_ju_j − |⟨w,w_u⟩ − t(u)|)_+ } ≥ 0.  (2.2)

*Proof.* Apply the divergence theorem in the convex body K to the Lipschitz field (⟨y,u⟩ − t(u))_+ y_i e_j. As i ≠ j, its divergence is u_j y_i 1_{⟨y,u⟩>t(u)} a.e. So

  u_j ∫_{C(u)} y_i dy = ∫_{∂K} (⟨y,u⟩ − t(u))_+ y_i ν_j(y) dS(y).

The left side is δu_j x_i(u) = λδ q_i(u)u_iu_j. On the right, y_iν_j(y) = q_i(ν(y))ν_i(y)ν_j(y) is odd under s_i and under s_j, because ν(s_ky) = s_kν(y) for k = i, j. Folding the integral to {y_i>0, y_j>0} gives (2.1) for q_i with
N = (α+β+s)_+ − (α−β+s)_+ − (−α+β+s)_+ + (−α−β+s)_+, where α = y_iu_i > 0, β = y_ju_j > 0, s = ⟨w,w_u⟩ − t(u). Now
N = ∫_{−α}^{α} (1[a+β+s>0] − 1[a−β+s>0]) da is the length of [−α,α] ∩ [−s−β,−s+β], that is min{2α, 2β, (α+β−|s|)_+}. This is (2.2). The kernel N is symmetric in i and j; exchanging i and j gives (2.1) for q_j. ∎

So q_i and q_j are two positive eigenfunctions of one positive operator with one eigenvalue. By linearity (2.1) holds for all q = aq_i + bq_j, a, b ∈ ℝ.

## 3. Propagation of zeros

Let S_+ = {u ∈ S^{n−1} : u_i, u_j ≥ 0} and ∂_+K = {y ∈ ∂K : y_i, y_j ≥ 0}. By (1.2) and (1.4), ν: ∂_+K → S_+ is a homeomorphism, and it maps {y_i, y_j > 0} onto {u_i, u_j > 0}. For u ∈ S_+ let

  A(u) = { y ∈ ∂_+K : |⟨w,w_u⟩ − t(u)| < ⟨z,z_u⟩ } if z_u ≠ 0;
  A(u) = { y ∈ ∂_+K : ⟨w,w_u⟩ = t(u), y_i > 0, y_j > 0 } if z_u = 0.

In the first case A(u) is relatively open in ∂_+K.

**Lemma 2.** *Let g = aq_i + bq_j with real a, b, and suppose g ≥ 0 on ℝⁿ∖{0}. If u⁰ ∈ S_+ and g(u⁰) = 0, then g(ν(y)) = 0 for every y ∈ A(u⁰).*

*Proof.* g is continuous on ℝⁿ∖{0} and satisfies (2.1). Suppose y⁰ ∈ A(u⁰) and g(ν(y⁰)) > 0.

*Case z_{u⁰} ≠ 0.* The points of ∂_+K with y_i, y_j > 0 are dense in ∂_+K (apply ν), A(u⁰) is relatively open and g∘ν is continuous; so we may assume y⁰_i, y⁰_j > 0.
By continuity there are c ∈ (0,1), a neighbourhood V of y⁰ in ∂K and a neighbourhood U of u⁰ in S^{n−1} such that y_i, y_j, ν_i(y), ν_j(y), g(ν(y)) ≥ c for y ∈ V, and y_iu_i + y_ju_j − |⟨w,w_u⟩ − t(u)| ≥ c for y ∈ V, u ∈ U.
Let u ∈ U with u_i, u_j > 0. Then u_i, u_j ≤ 1, so N(y,u)/(u_iu_j) = min{2y_i/u_j, 2y_j/u_i, (…)_+/(u_iu_j)} ≥ c for y ∈ V. The integrand in (2.1) is ≥ 0; so λδ g(u) ≥ c·c·c²·S(V) = c⁴S(V) > 0.
Letting u → u⁰ through such points we get g(u⁰) > 0, a contradiction.

*Case z_{u⁰} = 0.* Then n ≥ 3, |w_{u⁰}| = 1, y⁰_i, y⁰_j > 0 and ⟨w⁰,w_{u⁰}⟩ = t(u⁰). Choose c ∈ (0,1) and a neighbourhood V of y⁰ in ∂K with y_i, y_j, ν_i, ν_j, g∘ν ≥ c on V. Let u^ε = u⁰ + ε(e_i+e_j), ε > 0 ((2.1) holds for vectors of any length).
On V_ε = {y ∈ V : |⟨w,w_{u⁰}⟩ − t(u^ε)| ≤ cε} we have N(y,u^ε) ≥ min{2cε, 2cε − cε} = cε. So (2.1), divided by u_iu_j = ε², gives λδ g(u^ε) ≥ (c⁴/ε) S(V_ε).
Since ν_i(y⁰) > 0, near y⁰ the surface ∂K is a graph y_i = G(y_j,w) over a neighbourhood of (y⁰_j,w⁰) in ℝ^{n−1}. So for some η > 0 the set V contains the graph over {|y_j − y⁰_j| < η, |w − w⁰| < η}, and, since projections do not increase measure,
S(V_ε) ≥ 2η·|{w ∈ ℝ^{n−2} : |w − w⁰| < η, |⟨w − w⁰,w_{u⁰}⟩ − (t(u^ε) − t(u⁰))| ≤ cε}| ≥ c'ε with some c' > 0 for all small ε, because t(u^ε) → t(u⁰).
Hence λδ g(u⁰) = lim λδ g(u^ε) ≥ c⁴c' > 0, a contradiction. ∎

## 4. The ratio q_j/q_i is constant

**Proposition 3.** *Under the standing assumptions q_j = c q_i on ℝⁿ∖{0} for a constant c > 0.*

*Proof.* q_j/q_i is continuous, positive, invariant under s_i, s_j and homogeneous of degree 0; let m and M be its minimum and maximum on the compact set S_+. The functions g₁ = q_j − mq_i and g₂ = Mq_i − q_j are ≥ 0 on ℝⁿ∖{0}, and each of them has a zero in S_+.
Let g be one of them and Z = {y ∈ ∂_+K : g(ν(y)) = 0}, a non-empty compact set. By Lemma 2,

  y ∈ Z ⟹ A(ν(y)) ⊂ Z.  (4.1)

Two remarks. The symmetry (z,w) ↦ (−z,w) of K is s_is_j; together with K = −K it gives the symmetry (z,w) ↦ (z,−w). Hence, for y = (z,w) ∈ ∂K and u = ν(y):

  if w ≠ 0, then ⟨w,w_u⟩ > 0;  if w = 0, then w_u = 0.  (4.2)

(If w ≠ 0, then (z,−w) ∈ K is different from the unique maximum point y of ⟨·,u⟩ on K, so ⟨z,z_u⟩ − ⟨w,w_u⟩ < ⟨z,z_u⟩ + ⟨w,w_u⟩. If w = 0, then (z_u,−w_u) is a normal at y, too, and (1.2) applies.)

Let E = {(z,w) ∈ ∂_+K : w = 0}. *We claim that E ⊂ Z.*

*(i) Z ∩ E ≠ ∅.* Let y = (z,w) be a point of Z for which |w| is minimal, and suppose w ≠ 0. Put u = ν(y) ∈ S_+ and t = t(u) ≥ 0. By (4.2), ⟨w,w_u⟩ > 0.

 – *Suppose t < ⟨w,w_u⟩.* Let θ = t/⟨w,w_u⟩ ∈ [0,1); here t ≥ 0 is used. As (±z,w) ∈ K, we have (0,w) ∈ K, hence (0,θw) ∈ int K. The ray (0,θw) + r(e_i+e_j), r > 0, leaves K at a point y' = (z',θw) ∈ ∂_+K with y'_i = y'_j > 0. Now ⟨θw,w_u⟩ = t. So y' ∈ A(u):
 if z_u ≠ 0 because ⟨z',z_u⟩ > 0, and if z_u = 0 by definition. By (4.1) y' ∈ Z, but |θw| < |w|, a contradiction.

 – *Suppose t ≥ ⟨w,w_u⟩.* By (0.3), ⟨z,z_u⟩ = h_K(u) − ⟨w,w_u⟩ > t − ⟨w,w_u⟩ = |⟨w,w_u⟩ − t|. So z ≠ 0, z_u ≠ 0 and y ∈ A(u). By (4.1) a neighbourhood of y in ∂_+K is contained in Z. The points (z,w) ≠ (−z,w) are in K and K is strictly convex, so (0,w) ∈ int K.
 Hence for small ε > 0 the ray from (0,(1−ε)w) in the direction (z,0) leaves K at a point y^ε = (r_εz,(1−ε)w) ∈ ∂_+K, and r_ε → 1 as ε → 0, because the exit point of a ray that starts at an interior point depends continuously on the ray. So y^ε ∈ Z for small ε, but |(1−ε)w| < |w|, a contradiction.

So w = 0, i.e. y ∈ E.

*(ii) Z ∩ E = E.* E is homeomorphic to an interval (polar angle in the planar convex body {z : (z,0) ∈ K}), hence connected, and Z ∩ E is closed and non-empty. It is open in E: if y = (z,0) ∈ Z and u = ν(y), then w_u = 0 by (4.2), and ⟨z,z_u⟩ = h_K(u) > t(u) = |⟨0,w_u⟩ − t(u)|;
so y ∈ A(u), A(u) is relatively open in ∂_+K, and A(u) ⊂ Z. This proves the claim.

The claim holds for g₁ and for g₂. So at the points of ν(E) both q_j = mq_i and q_j = Mq_i; hence m = M. ∎

## 5. End of the proof of U1

**Theorem (U1).** *Let n ≥ 2, let K ⊂ ℝⁿ be a linear image of an unconditional convex body, and let B_δ(K) = λK for one δ ∈ (0,|K|) and some λ > 0. Then K is an ellipsoid.*

*Proof.* By Section 0 we may assume that K is unconditional and δ ≤ |K|/2. Proposition 3 applies to every pair i ≠ j: there are c_1 = 1, c_2, …, c_n > 0 with q_k = c_kq_1. Let Q(u) = Σ c_ku_k². By (1.4), ∇h_K(u) = q_1(u)(c_1u_1,…,c_nu_n) = ½q_1(u)∇Q(u), and by Euler's identity
h_K(u) = ⟨∇h_K(u),u⟩ = q_1(u)Q(u). Hence ∇(h_K Q^{−1/2}) = ½q_1Q^{−1/2}∇Q − ½h_KQ^{−3/2}∇Q = 0 on the connected set ℝⁿ∖{0} (n ≥ 2). So h_K = cQ^{1/2} with a constant c > 0, i.e. K = {x : Σ x_k²/c_k ≤ c²}, an ellipsoid. ∎

(Conversely every ellipsoid centred at 0 satisfies B_δ(K) = λK for every δ, by rotation invariance and (0.1).)

## 6. Extra: fewer symmetries (not requested; same proof)

**(6.1)** *Let K = −K, s_iK = s_jK = K for one pair i ≠ j, and B_δ(K) = λK for one δ. Then K is invariant under a group that is conjugate to SO(2), acts in the plane span(e_i,e_j) and fixes the other coordinates.* By Proposition 3, c u_j∂_ih_K − u_i∂_jh_K = (c q_i − q_j)u_iu_j = 0. So h_K is constant along the flow of the linear field c u_j∂_i − u_i∂_j, whose orbits are the ellipses u_i² + c u_j² = const; the transposed group preserves K.

**(6.2)** *Let K = −K and B_δ(K) = λK for one δ ∈ (0,|K|). If, in some linear position, the normals of the hyperplane reflections that preserve K span ℝⁿ, then K is an ellipsoid.*
*Proof.* The group G of all linear maps that preserve K is compact; after a linear change of K, G ⊂ O(n). A linear change maps reflections to linear involutions with a one-dimensional (−1)-eigenspace, which in O(n) are orthogonal reflections, and the (−1)-eigenvectors still span. Let N be the set of unit vectors a whose reflection s_a is in G; N is compact, N = −N, gN = N for g ∈ G, and N spans ℝⁿ.
 *Step 1: N contains two orthogonal vectors.* If n = 2 and a ∈ N, then −s_a = s_{a^⊥} ∈ G. Let n ≥ 3. If N is infinite, there are a_l, b_l ∈ N at angles θ_l → 0, θ_l > 0; s_{b_l}s_{a_l} is the rotation by 2θ_l in span(a_l,b_l), so N contains a vector whose angle with a_l differs from π/2 by at most 2θ_l; a limit point gives two orthogonal vectors of N.
 If N is finite, the group generated by the s_a, a ∈ N, permutes the finite spanning set N, so it is finite. Let C be a connected component of ℝⁿ∖∪_{a∈N}a^⊥, and let a_1,…,a_r ∈ N be the inner normals of its facets. They span ℝⁿ: if 0 ≠ v ⊥ a_1,…,a_r, then C + ℝv = C, but some a ∈ N has ⟨a,v⟩ ≠ 0 and a^⊥ would meet C. For p ≠ q the mirrors of the dihedral group generated by s_{a_p}, s_{a_q} are of the form a^⊥ with a ∈ N (as gN = N), so C lies in one of its chambers, a wedge of angle π/m, m ≥ 2, and a_p^⊥, a_q^⊥ are the walls of this wedge;
 so ⟨a_p,a_q⟩ = −cos(π/m). If no two of three linearly independent ones were orthogonal, all three products would be ≤ −½ and |a_1+a_2+a_3|² ≤ 3 − 3 = 0, which is impossible.
 *Step 2.* If a ⊥ b are in N, then (6.1) gives a group in G ⊂ O(n) that preserves a form u_a² + c u_b² in span(a,b); so c = 1, G contains the rotations of span(a,b), and all unit vectors of span(a,b) are in N. Let V be a subspace of maximal dimension whose unit sphere S(V) is contained in N; dim V ≥ 2. Suppose V ≠ ℝⁿ. Take b ∈ N∖V, a ∈ S(V) with a ⊥ b, V' = V + ℝb and a unit vector b_0 ∈ V' with b_0 ⊥ V, β := ⟨b,b_0⟩ > 0.
 Let Γ ⊂ G be the closed group generated by the s_v, v ∈ S(V), and by the rotations of span(a,b), and let p be a point of the orbit Γa ⊂ N ∩ V' with the largest h = ⟨p,b_0⟩. If h < 1, we may assume p = hb_0 + (1−h²)^{1/2}a, because the s_v generate O(V). Rotating p in span(a,b) (a → b, b → −a) changes ⟨p,b_0⟩ with the speed ⟨p,a⟩β − ⟨p,b⟩⟨a,b_0⟩ = (1−h²)^{1/2}β > 0, a contradiction.
 So b_0 ∈ N, and the first part of Step 2 for the pairs (v,b_0), v ∈ S(V), gives S(V') ⊂ N, against the maximality of V. So V = ℝⁿ, O(n) ⊂ G and K is a ball. ∎

## 7. Where the hypotheses enter; sanity checks

* *Reflections* are used for the sign: without folding the kernel is nonnegative, too, but the eigenfunctions y_iν_j change sign, and positivity gives nothing. (For every convex body K with B_δ(K) = λK and every matrix M of trace 0 the computation of Lemma 1 gives for F_M(u) = ⟨∇h_K(u),Mu⟩ the identity λδF_M(u) = ∫_{∂K}(⟨y,u⟩ − t(u))_+ F_M(ν(y)) dS(y).)
* *δ ≤ |K|/2* (t ≥ 0) is used only in the first case of step (i) in Section 4, and it is no restriction by (0.2). The value δ = |K|/2 (t ≡ 0, centroid body) is included.
* *n = 2*: there is no w, E = ∂_+K, and step (ii) alone gives the result.
* *Boundary contacts* (the minimum of q_j/q_i attained where u_i = 0 or u_j = 0, or both) are the reason for (1.3) and for the two cases of Lemma 2.
* The class O(p)×O(q) of the sheet is contained in the unconditional class; so part (b) of the second theorem on the sheet becomes a special case, and its restriction to rotational symmetry can be dropped for the body of buoyancy.
* *Numerics* (evidence only; `code_blind_U/`). `check_identity.py`: for an unconditional body in ℝ³ that is not a solution, the folded divergence identity behind (2.1) agrees with direct integration to relative accuracy 10⁻⁴–10⁻⁷ for 16 choices of (i,j,t,u), including t < 0; the closed form (2.2) agrees with the alternating sum to 10⁻¹⁵; the limit in (1.3) is confirmed;
 for the ball q ≡ 1 is an eigenfunction with the eigenvalue λδ = π(1−t²)²/4 (n = 3). `iterate_plane.py`: the iteration K ↦ B_δ(K), rescaled, started at three non-elliptic unconditional planar bodies with δ/|K| = 0.05, 0.25, 0.5, 0.8, tends to an ellipse in all 12 cases (after 12 steps the relative distance of h² from the best quadratic form has dropped from 0.2 to < 10⁻³ for δ/|K| = 0.05 and to ≤ 2·10⁻⁷ otherwise).
 In these runs the exact symmetry is restored in every step. Without this, rounding errors that break K = −K grow by the factor 1/λ per step (translations: B_δ(K+v) = B_δ(K)+v); for δ/|K| = 0.8, 1/λ ≈ 5.7, this becomes visible after 12 steps. It is an artefact outside the class of the theorem.

## 8. Literature (U2) and comparison

*Searches* (21 December 2026, after the proof was written): arXiv ("body of buoyancy", "bodies of buoyancy", "homothety conjecture", "Ulam floating body/bodies", "metronoid", "centroid body" with "homothetic", "buoyancy" in math.MG, "floating body" with "homothetic", "floating bodies" with "ellipsoid" and "unconditional"); the works citing Zawalski arXiv:2507.11850, Huang–Slomka–Werner *Ulam floating bodies*,
the paper [ANRSY26] and Reuter [Reu26] (OpenAlex); web searches, also for "metronoid" and "zonoid trimmed region", which are other names of B_δ(K).

*Result.* No statement of U1 for a δ ≠ |K|/2 was found. What is known:
* **The question** for every convex K and δ: Zawalski, arXiv:2507.11850, Question 2 (a reference list in arXiv:2611.24618 gives the published version as Discrete Comput. Geom. 76 (2026), 214–232). For B_δ versus K the paper only quotes the planar symmetric case δ = |K|/2 (Petty; Balestro–Martini–Shonoda, Theorem 6.2) and proves nothing for other δ.
* **δ = |K|/2** (centroid body). U1 is Corollary 10.3 of the unrefereed preprint [Che26] (*Rigidity and iteration of centroid bodies*, DOI 10.5281/zenodo.23903157), and (6.1), (6.2) are its Theorems 10.1 and 10.4. **The mechanism is the same as here:** the doubly odd kernel |z+a+b| − |z−a+b| − |z+a−b| + |z−a−b| ≥ 0 and two positive eigenfunctions u_ix_j, u_jx_i with one eigenvalue. This must be credited.
 The present proof was found independently, before the preprint was opened. For t ≡ 0 the irreducibility is one line (a point y ∈ E with y_i, y_j > 0 sees everything: N(y,u) > 0 for all u with u_i, u_j > 0). For δ ≠ |K|/2 this fails, because N(y,u) = 0 when |⟨w,w_u⟩ − t(u)| ≥ ⟨z,z_u⟩, for instance for y ∈ E and u close to the coordinate subspace z_u = 0;
 the argument with the zero set and minimal |w| in Section 4 replaces it and is the new point. Two further unrefereed preprints of the same author (DOI 10.5281/zenodo.23913896, and *Centroid-body fixed points and boundary reciprocity*, November 2026) claim the case δ = |K|/2 for all convex bodies.
* **Near the disc, n = 2, every fixed δ:** Shaw [Sha26], lecture (abstract seen only).
* **Small δ, smooth bodies with positive Gauss curvature, not necessarily symmetric:** M. A. Alfonseca, D. Ryabogin, A. Stancu, V. Yaskin, *Characterizations of balls and ellipsoids by infinitesimal homothetic conditions*, Acta Math. Sci. Ser. B 45 (2025), 280–290, DOI 10.1007/s10473-025-0122-x. We could see only the abstract ("homothety with a certain associated convex body implies that K is either a ball or an ellipsoid"),
 the key words (among them "surface of centers") and the reference list. **It probably contains the case "B_δ(K) = λK, δ small depending on K, K smooth" of Question 2; this paper is not cited on the sheet and should be read and credited.** By its title and abstract it does not reach a fixed δ or nonsmooth K. The 2026 manuscript [RMS26] treats K_δ homothetic to B_δ(K) for small δ.
* Related, but no homothety statement: Huang–Slomka–Werner (arXiv:1803.08224), Florentin–Schütt–Werner–Zhang (arXiv:2010.09006), arXiv:2605.09776 (determination of polytopes from buoyancy surfaces), and a December 2026 preprint on cap moments (DOI 10.5281/zenodo.24911243).

*Novelty of U1:* for δ = |K|/2 known (unrefereed preprint); for bodies with O(p)×O(q)-symmetry already on the sheet; for all other unconditional bodies and δ ≠ |K|/2 new as far as we can tell.

*Not covered:* origin-symmetric bodies without enough reflections, for δ ≠ |K|/2; bodies that are not origin-symmetric; the body of flotation K_δ in place of B_δ(K) (its equation involves centroids of sections, and the identity of Section 2 is not available).
