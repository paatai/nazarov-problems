Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): unbounded nodal domains wind around every point infinitely often (problem N093, target `nodal-slit-plane`)

Work started 22 December 2026, 01:24 PT. First version (complete proofs, before any literature search): 01:38 PT. FINAL VERSION: 02:07 PT.
It refers to the present version of `blind_statements_A.md` (md5 3452360b97f51ddf8a6b69f895cb0005; hypothesis (R), Theorems 1 and 2, Corollary 3). I had started from an earlier version of that file; the differences are described at the end of Section 0.
Opened: `blind_statements_A.md` and the rules. Nothing else of the target, no sheet, no other target on nodal domains; see Section 12.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1, first part: under (R) both limsup ϑ_x and liminf ϑ_x are infinite | **VALID** | Sections 2–6 |
| Theorem 1, second part: with a reflection limsup = +∞ and liminf = −∞ | **VALID** | Section 5, Step 3, and Section 6 |
| Theorem 2: rays, levels, half-planes, sectors under (R); spirals with a reflection | **VALID** | Section 7 |
| Corollary 3 | **VALID** | Section 8 |

No correction of the statements is necessary. What the proof gives in addition:
- *All paths wind in the same way* (Section 2): in one realization all paths to infinity in ℝ²∖Z(F) and in Z(F) have the same type, (limsup, liminf) = (+∞,−∞) or (+∞,+∞) or (−∞,−∞).
- *The rotation can be replaced by uniqueness* (Theorem A in Section 5): everything remains true if (R) is replaced by: ρ has no atoms, ∫|ω|⁶dρ < ∞, and almost surely at most one component of {F > 0} is unbounded.
- The path ζ in Theorem 2 need not be injective.

**Route.** (1) Two disjoint paths to infinity wind in the same way. (2) A counting argument (a bipartite planar graph has fewer than 2V edges) shows that the unbounded nodal domains are ordered like an interval of ℤ. (3) If the upper limits of the arguments were finite, each of the two ends of this order would have a direction in ℝ/2πℤ that does not change under translations. So there would be a set of one or two directions, which is deterministic by ergodicity and invariant under the rotation by α ∉ πℤ. But the orbits of such a rotation have at least three points. (4) Theorem 2 follows by the intermediate value theorem, Corollary 3 by the local limit and the stability of a bounded component.

*Earlier version of the statements.* The file that I read at 01:24 PT had isotropy in Theorems 1 and 2, only the statement with the reflection in Theorem 1, and a Theorem 4 (rotation by π/2 or 2π/3, a reflection, and at most one unbounded component of {F > 0}). All of this is contained in Theorem A. The present first part of Theorem 1 is slightly stronger than what my first version proved ("not bounded on both sides"); it needs Lemma 1(b) for the lower and upper limits separately and Lemma 4 in the present form. These two points were written after 01:55 PT, when the search of Section 10 was already done; no source was used for them.

---

## 1. Notation and almost sure properties

ℝ² = ℂ, 𝕋 = ℝ/2πℤ, B_R(x) is the open disc, B_R = B_R(0). In Sections 1–5 F is a real centred stationary Gaussian field on ℝ² with spectral measure ρ ≠ 0 *without atoms*, ∫|ω|⁶dρ < ∞, and Σ := ∫ωωᵀdρ is assumed to be nonsingular. Under (R) this holds: Σ commutes with the rotation by α ∉ πℤ; if Σ had two different eigenvalues, this rotation would preserve the two eigenlines, which is false; so Σ = ½∫|ω|²dρ·Id, and ∫|ω|²dρ > 0.

(P1) *Regularity.* The covariance is of class C⁶, so F ∈ C²(ℝ²). F(x) and ∇F(x) are uncorrelated (the covariance is even), so (F(x),∇F(x)) has a density that is bounded uniformly in x. By Bulinskaya's lemma, almost surely ∇F ≠ 0 on Z = Z(F). For a fixed circle or a fixed line, almost surely the restriction of F to it has only simple zeros; so almost surely Z ∩ ∂B_R is finite for all R ∈ ℕ.

(P2) *Counting.* By Rice's formula E#(Z∩∂B_R) = (1/π)∫_0^{2π}R(⟨τ_t,Στ_t⟩/ρ(ℝ²))^{1/2}dt ≤ C_F R, τ_t the unit tangent vector.

(P3) *Ergodicity.* As ρ has no atoms, F is ergodic with respect to all translations (Fomin–Grenander–Maruyama theorem). So every translation invariant event has probability 0 or 1, and every translation invariant random variable with values in a Polish space is almost surely constant.

(P4) *Symmetries.* −F and x ↦ F(−x) have the law of F. If ρ is invariant under an orthogonal map A, then x ↦ F(A^{-1}x) has the law of F.

**Components of Z.** Let F satisfy (P1). Z is a closed C²-submanifold of dimension 1. Its components are closed and locally finite. A compact component is a Jordan curve (an **oval**). Any other component is the image of a proper injective C² curve c: ℝ → ℝ² (a **line**). Let 𝓛 be the set of all lines. Every component ζ of Z has a neighbourhood N with N∩Z = ζ such that N∖ζ has two components, F > 0 on one and F < 0 on the other (tubular neighbourhood). The two components of ℝ²∖Z that contain them are called *adjacent* to ζ.
For ℓ ∈ 𝓛, ℓ∪{∞} is a Jordan curve in the sphere. The closures of the two components of ℝ²∖ℓ are the two **sides** S of ℓ; by Schoenflies' theorem S is homeomorphic to a closed half-plane, ∂S = ℓ. Let D_S be the component of ℝ²∖Z adjacent to ℓ and contained in int S. It is unbounded, because ℓ ⊂ ∂D_S. The two halves c|_{[0,∞)}, c|_{(−∞,0]} (reversed) of a line are its two **ends**; they are paths to infinity. Changing the starting point of an end changes nothing below.

*Measurability.* All events are considered in the Polish space C²(ℝ²) with the completed law of F. For rational points p ≠ p′ and F as in (P1) that has exactly one zero on the segment [p,p′], a simple one in its interior, let c_{p,p′}: ℝ → ℝ² be the parametrization by arc length of the component of Z through this zero, F > 0 on the left. It solves c′ = −i∇F/|∇F|, so it depends measurably on F. Every component of Z is the image of some c_{p,p′}. The objects below (lines, sides, the graph T, the numbers M(S), the set Π) are obtained from these countably many curves and from rational points by countably many measurable operations. The event "B_r(x) contains a tripod" in Lemma 3 is the projection of a Borel set, so it is universally measurable.

**Limits of the argument.** For a path to infinity γ and suitable branches, ϑ_x(t)−ϑ_y(t) → 0 as t → ∞. So whether limsup ϑ_x is +∞, finite or −∞ depends neither on x nor on the branch; the same holds for liminf ϑ_x. We say that γ *has a finite upper limit* if limsup ϑ_x is finite.

---

## 2. Two disjoint paths wind together

Points of ℝ² are written (s,θ) in this section. A *curve to the right* is a continuous κ: [0,∞) → ℝ² whose first coordinate s(κ(t)) tends to +∞; θ(κ(t)) is its second coordinate. For σ ≥ s(κ(0)) let h_σ(κ) be the second coordinate of the last point of κ on the line {s = σ}.

**Lemma 1.** Let κ_1, κ_2 be curves to the right with disjoint images.
(a) The sign of h_σ(κ_2) − h_σ(κ_1) is the same for all σ ≥ max(s(κ_1(0)), s(κ_2(0))). We write κ_1 < κ_2 if it is positive.
(b) If κ_1 < κ_2, then limsup θ(κ_1(t)) ≤ limsup θ(κ_2(t)) and liminf θ(κ_1(t)) ≤ liminf θ(κ_2(t)) as t → ∞.

*Proof.* As κ_1(u) ≠ κ_2(v) for all u, v ≥ 0, there is a continuous function Θ on [0,∞)² such that Θ(u,v) is an argument of the vector κ_2(v) − κ_1(u). Let I = (−π/2,π/2), J = (π/2,3π/2). For fixed u and all large v the vector points to the right, so Θ(u,v) ∈ I+2πn. The threshold for v is uniform for u in compact sets, so n does not depend on u. Likewise, for fixed v and all large u, the vector points to the left, and Θ(u,v) ∈ J+2πm with m independent of v. Changing Θ by a constant we may assume n = 0.
(a) Let u_σ, v_σ be the times of the last points on {s = σ}. For v ≥ v_σ the vector κ_2(v) − κ_1(u_σ) has a first coordinate ≥ 0, so Θ(u_σ,v) stays in one of the disjoint intervals cl(I)+2πj, and j = 0 by the choice of n. For v = v_σ the vector is vertical, so Θ(u_σ,v_σ) ∈ {−π/2, π/2}. In the same way Θ(u,v_σ), u ≥ u_σ, stays in cl(J)+2πm, so Θ(u_σ,v_σ) ∈ {π/2, 3π/2}+2πm. Hence either m = 0 and Θ(u_σ,v_σ) = π/2, that is h_σ(κ_1) < h_σ(κ_2), or m = −1 and Θ(u_σ,v_σ) = −π/2, that is h_σ(κ_1) > h_σ(κ_2). Since m does not depend on σ, (a) is proved.
(b) Let κ_1 < κ_2, that is m = 0. Suppose that limsup θ(κ_2) < a < limsup θ(κ_1). Choose v_1 with θ(κ_2(v)) < a for all v ≥ v_1, and then u so large that Θ(u,v_1) ∈ J and θ(κ_1(u)) > a. For v ≥ v_1 the vector κ_2(v) − κ_1(u) has a negative second coordinate, so Θ(u,v) stays in one of the intervals (−π,0)+2πj, and j = 0 because Θ(u,v) ∈ I for large v. So Θ(u,v_1) ∈ (−π,0) ∩ J = ∅, a contradiction. The statement on the lower limits follows by applying this to the images of κ_2, κ_1 under (s,θ) ↦ (s,−θ), which reverses the order. ∎

**Corollary (two paths).** Let γ_1, γ_2 be paths to infinity in ℝ² with disjoint images, x ∈ ℝ², ϑ_j a branch of the argument of γ_j−x, L_j = limsup ϑ_j, l_j = liminf ϑ_j. There is k ∈ ℤ with
 L_1+2πk ≤ L_2 ≤ L_1+2π(k+1), l_1+2πk ≤ l_2 ≤ l_1+2π(k+1).
In particular L_1 is +∞, finite, or −∞ if and only if L_2 is, and the same holds for l_1, l_2.

*Proof.* κ_j = (log|γ_j−x|, ϑ_j), restricted to large t, are curves to the right. The map (s,θ) ↦ x+e^{s+iθ} sends κ_1+(0,2πk) into γ_1 and κ_2 into γ_2, so κ_1+(0,2πk) and κ_2 are disjoint for every k ∈ ℤ. Fix a large σ. There is exactly one k with h_σ(κ_1)+2πk < h_σ(κ_2) < h_σ(κ_1)+2π(k+1). Use Lemma 1(b) for κ_1+(0,2πk) < κ_2 < κ_1+(0,2π(k+1)). ∎

---

## 3. The tree of unbounded nodal domains

Let F satisfy (P1), and let 𝓓 be the set of all unbounded components of ℝ²∖Z.

**Lemma 2.** (a) Any p ∈ D ∈ 𝓓 and p′ ∈ D′ ∈ 𝓓 can be joined by a path that meets no oval and meets Z only finitely often. In particular 𝓛 ≠ ∅ if D ≠ D′, for example if {F > 0} and {F < 0} both have an unbounded component.
(b) Let T be the graph with vertex set 𝓓 and edge set 𝓛, in which ℓ joins the two (unbounded) components D_S, D_{S′} adjacent to ℓ, S and S′ being the sides of ℓ. T is a tree.

*Proof.* (a) By Sard's theorem, applied to z ↦ (z−p)/|z−p| on Z, for almost every direction the ray from p in this direction meets Z in a locally finite set; the same holds for p′. So there is a path κ from p to p′, consisting of two segments, that meets Z in finitely many points. Let O be an oval that meets κ, and ext O the unbounded component of ℝ²∖O. D is connected, unbounded and disjoint from O, so p ∈ ext O, and likewise p′ ∈ ext O. Let u, v be the first and the last time at which κ is on O. Shortly before u and shortly after v the path κ is in ext O, near O, that is, in the exterior part of a tubular neighbourhood of O; this part is connected and disjoint from Z. Replace κ between these two times by a path in it. The new path meets fewer ovals and Z not more often. After finitely many steps no oval is met. If D ≠ D′, the path has to meet Z, so it meets a line.
(b) T is connected: follow the path of (a). Between two consecutive points on Z it stays in one component of ℝ²∖Z; this component is adjacent to a line, so it is in 𝓓; and two consecutive components are equal or joined by an edge. T has no cycles (and no loops or double edges): let ℓ ∈ 𝓛 have the sides S, S′. Every other line lies in int S or in int S′, together with its two adjacent components. So after removing the edge ℓ no edge joins a vertex in int S to a vertex in int S′. Every edge is a bridge. ∎

**Lemma 3.** Almost surely every vertex of T has degree at most 2.

*Proof.* A *tripod* is a union τ of three arcs from a point c to points y_1, y_2, y_3 which are disjoint except for c, such that y_1, y_2, y_3 lie on three different lines and τ∖{y_1,y_2,y_3} ⊂ ℝ²∖Z.
*A vertex of degree ≥ 3 gives a tripod.* Let D be adjacent to three different lines, y_i a point on the i-th line. Going from y_i a little into D and using that D is open and connected, we find an injective arc κ from y_1 to y_2 with interior in D, and an arc from y_3 that runs in D (except for y_3) and stops at its first point c on κ. The union is a tripod.
*Counting.* Let τ_1,…,τ_m (m ≥ 1) be pairwise disjoint tripods in B_R, and let L_R be the number of lines that meet B_R. Then m ≤ 2L_R. To see this, choose for every line ℓ that carries an end point of some τ_j a compact subarc I_ℓ ⊂ ℓ that contains all these end points. The sets τ_j and I_ℓ form a finite plane graph: the interiors of the legs are disjoint from Z, the τ_j are disjoint from each other, and so are the I_ℓ. Contracting every I_ℓ to a vertex gives a minor of it, hence a planar graph. It is bipartite, with the m centres on one side and at most L_R vertices on the other side, and it is simple with 3m edges, because a tripod ends on three different lines. A simple bipartite planar graph with V ≥ 3 vertices has at most 2V−4 edges, so 3m ≤ 2(m+L_R)−4.
A line that meets B_R is a proper injective curve that enters B_R and leaves it again, so it has at least two points on ∂B_R. So 2L_R ≤ #(Z∩∂B_R), and E L_R ≤ C_FR by (P2).
*Conclusion.* Suppose that T has a vertex of degree ≥ 3 with positive probability. Then for some r_0 ∈ ℕ the event G(x) = {B_{r_0}(x) contains a tripod} has probability p > 0 for x = 0, hence for every x. The discs B_{r_0}(x), x ∈ 3r_0ℤ², are pairwise disjoint. For large R there is X_R ⊂ 3r_0ℤ² with #X_R ≥ c(R/r_0)² and B_{r_0}(x) ⊂ B_R for x ∈ X_R. The number m of x ∈ X_R for which G(x) occurs satisfies cp(R/r_0)² ≤ E m ≤ 2E L_R ≤ 2C_FR. This is false for large R. ∎

So almost surely, if 𝓛 ≠ ∅, T is a path with at least one edge: finite, infinite in one direction, or infinite in both directions. It has exactly two **ends** e: a vertex of degree 1, or an infinite direction.

---

## 4. The direction of a side

Let ℓ ∈ 𝓛, let S be a side of ℓ and y ∈ ℓ. S∖{y} is homeomorphic to a closed half-plane without a boundary point, hence simply connected. Let ϑ be a continuous branch of arg(z−y) on S∖{y}. For a path to infinity γ in S∖{y} let L(γ) be the upper limit of ϑ along γ.

**Lemma 4.** The two components c_1, c_2 of ℓ∖{y}, considered as paths to infinity, can be numbered such that
(a) L(c_1) ≤ L(c_2), and L(c_1) ≤ L(γ) ≤ L(c_2) for every path to infinity γ in int S;
(b) limsup ϑ(z) = L(c_2) as |z| → ∞, z ∈ S.

*Proof.* (a) As ℓ is a proper injective C² curve, for small ε > 0 the circle {|z−y| = ε} meets ℓ in exactly two points q_1 ∈ c_1, q_2 ∈ c_2, and its part in int S is one of the two open arcs between them; call it A_ε. Number the components such that ϑ(q_1) < ϑ(q_2); then ϑ(q_1) < ϑ < ϑ(q_2) on A_ε. Let c_1 and c_2 start at points of {|z−y| < ε}. Extend γ to a path γ′ in int S that starts on A_ε; this does not change L(γ). For a path γ in S∖{y} put κ(γ) = (log|γ−y|, ϑ(γ)). The curves κ(c_1), κ(c_2), κ(γ′) are curves to the right, and they are pairwise disjoint, because z is determined by (log|z−y|, ϑ(z)). For σ = log ε we have h_σ(κ(c_j)) = ϑ(q_j), and h_σ(κ(γ′)) is a value of ϑ on A_ε. So κ(c_1) < κ(γ′) < κ(c_2), and (a) follows from Lemma 1(b).
(b) "≥" is clear since c_2 ⊂ S. Let z ∈ int S. The circle {|w−y| = |z−y|} meets ℓ, because y ∈ ℓ and ℓ is connected and unbounded. Let A be the component of this circle minus ℓ that contains z. It is an open arc contained in int S with end points a, b ∈ ℓ. Along A the argument ϑ is strictly monotone, and it is continuous on A∪{a,b}; so a ≠ b and ϑ(z) ≤ max(ϑ(a),ϑ(b)). As |a−y| = |b−y| = |z−y|, the upper limit over S is at most max(L(c_1),L(c_2)) = L(c_2). ∎

**The direction M(S).** Suppose now that the ends of ℓ have finite upper limits. For y ∈ ℝ²∖int S let ϑ_{S,y} be a continuous branch of arg(z−y) on int S, and M̂(S,y) = limsup ϑ_{S,y}(z) as |z| → ∞, z ∈ int S.
*M̂(S,y) is finite, and M(S) := M̂(S,y) mod 2π ∈ 𝕋 depends neither on y nor on the branch.* For y ∈ ℓ, M̂(S,y) = L(c_2) is finite by Lemma 4(b), because int S is dense in S and ϑ is continuous. Let y, y′ ∈ ℝ²∖int S. This set is the other side of ℓ, so it is arcwise connected; let β be an arc in it from y to y′. For z ∈ int S let ε(z) be the increment of a continuous branch of arg(z−·) along β. It is continuous in z, and ε(z) → 0 as |z| → ∞, because β is compact. ϑ_{S,y}+ε is a continuous branch of arg(z−y′) on int S. So M̂(S,y′)−M̂(S,y) ∈ 2πℤ.

**Decreasing sequences.** *Let S_1 ⊃ S_2 ⊃ … be sides of lines ℓ_1, ℓ_2, … whose ends have finite upper limits, and S_2 ⊂ int S_1. Then M(S_j) converges in 𝕋.* Let y ∈ ℓ_1, and let ϑ, c_1, c_2 be as in Lemma 4 for S_1. For j ≥ 2, y ∉ S_j, and ϑ|_{int S_j} is a branch for S_j. So M(S_j) = M̂_j mod 2π with M̂_j = limsup ϑ(z), |z| → ∞, z ∈ int S_j. This sequence is non-increasing. S_j is homeomorphic to a closed half-plane, so int S_j contains a path to infinity γ_j, and M̂_j ≥ L(γ_j) ≥ L(c_1) > −∞ by Lemma 4(a). So M̂_j converges in ℝ.

**The set Π.** Suppose that 𝓛 ≠ ∅, that all degrees in T are at most 2, and that all ends of all lines have finite upper limits. For an end e of the path T define M(e) ∈ 𝕋 as follows.
If e is a vertex D of degree 1, let ℓ be its line and S the side of ℓ with D = D_S; M(e) := M(S).
If e is infinite, let ℓ_1, ℓ_2, … be consecutive lines of T in the direction e, and let S_j be the side of ℓ_j that contains ℓ_{j+1}. As ℓ_{j+1} separates ℓ_j from ℓ_{j+2}, S_{j+1} is the side of ℓ_{j+1} that does not contain ℓ_j; it is connected, disjoint from ℓ_j and meets int S_j, so S_{j+1} ⊂ int S_j. Put M(e) := lim M(S_j). It does not depend on the first line ℓ_1.
Let **Π(F) = {M(e) : e an end of T}**. This is a set of one or two points of 𝕋. By construction, for h ∈ ℝ² and φ ∈ ℝ

 Π(F(·+h)) = Π(F), Π(F(e^{−iφ}·)) = Π(F)+φ. (4.1)

---

## 5. A general theorem

**Theorem A.** Let F be a real centred stationary Gaussian field on ℝ² with ∫|ω|⁶dρ < ∞ whose spectral measure ρ ≠ 0 has no atoms. Suppose that at least one of the following two conditions holds:
(i) ρ is invariant under the rotation by some angle α ∉ πℤ;
(ii) almost surely at most one component of {F > 0} is unbounded.
Then almost surely, for every path to infinity γ in ℝ²∖Z(F) or in Z(F) and every x, both limsup ϑ_x(t) and liminf ϑ_x(t) are infinite. If ρ is also invariant under the reflection in some line through 0, then almost surely limsup ϑ_x(t) = +∞ and liminf ϑ_x(t) = −∞ for all such γ and x.

*Proof.* **Step 0: Σ is nonsingular.** In case (i) see Section 1. In case (ii), if Σ were singular, ρ would be carried by a line through 0 and F(x) = f(⟨x,e⟩) with |e| = 1 and a stationary ergodic centred process f ≠ 0. By the ergodic theorem f would change its sign infinitely often almost surely, and {F > 0} would have infinitely many unbounded components.

**Step 1: both signs or none.** The events {{F > 0} has an unbounded component} and {{F < 0} has an unbounded component} are translation invariant, and they have the same probability since −F has the law of F. So this probability is 0 or 1 for both. If it is 0, then almost surely ℝ²∖Z has no unbounded component, and 𝓛 = ∅ since the two components adjacent to a line are unbounded; there is nothing to prove. From now on let it be 1. By Lemma 2(a) almost surely 𝓛 ≠ ∅.

**Step 2: no end of a line has a finite upper limit or a finite lower limit.** The event 𝓑 = {some end of some line has a finite upper limit} is translation invariant. Suppose P(𝓑) = 1. Any two different ends of lines have disjoint tails, so by the Corollary in Section 2, almost surely all ends of all lines have finite upper limits. By Lemma 3 the set Π(F) is almost surely defined. By (4.1) and (P3) it is almost surely equal to a deterministic set Π_0 ⊂ 𝕋 with one or two elements.
*Case (i).* F(e^{−iα}·) has the law of F, so Π_0+α = Π_0 by (4.1). But the orbits of the rotation of 𝕋 by α have at least three elements, because α ∉ 2πℤ and 2α ∉ 2πℤ. Contradiction.
*Case (ii).* By (ii), Step 1 and symmetry, {F > 0} and {F < 0} have exactly one unbounded component each. So T has two vertices, and there is exactly one line ℓ. Let S⁺ be the side of ℓ with F > 0 on D_{S⁺}. M(S⁺) ∈ 𝕋 is translation invariant, hence almost surely a constant M_0. The field F⁻(x) = F(−x) has the law of F. Its side S⁺ is −S⁺(F), and M(−S) = M(S)+π because arg(−z−(−y)) = arg(z−y)+π. So M_0 = M_0+π in 𝕋. Contradiction.
Hence P(𝓑) = 0. For the lower limits apply this to F′(x_1,x_2) = F(x_1,−x_2): F′ satisfies the hypotheses with −α in place of α, and the reflection exchanges upper and lower limits up to the sign.

**Step 3: with a reflection.** By Step 2 and the Corollary in Section 2 almost surely all ends of all lines have the same pair (limsup, liminf), and it is (+∞,−∞), (+∞,+∞) or (−∞,−∞). The events W⁺ and W⁻ that it is (+∞,+∞), respectively (−∞,−∞), are translation invariant and disjoint, and the reflection exchanges them. So P(W⁺) = P(W⁻) ∈ {0,1} and P(W⁺)+P(W⁻) ≤ 1; hence both are 0.

**Step 4: all paths.** Let γ be a path to infinity in Z. It stays in one component, which is a line c(ℝ), and γ(t) = c(u(t)) with a continuous u, |u(t)| → ∞; say u(t) → +∞. For large t, ϑ_x(t) is a continuous branch of arg(c(u)−x) at u = u(t), and u([t_0,∞)) is an interval [u_0,∞) with u_0 → ∞ as t_0 → ∞. So γ has the same upper and lower limits as the end c|_{[0,∞)}. Let γ be a path to infinity in ℝ²∖Z. As 𝓛 ≠ ∅, there is an end η of a line; it is disjoint from γ, and by the Corollary in Section 2 the limits of γ and of η are +∞, finite or −∞ simultaneously. So the statements of Steps 2 and 3 for ends of lines hold for all paths in question. ∎

## 6. Proof of Theorem 1

(R) is the hypothesis of Theorem A in case (i). The exceptional set of probability 0 does not depend on γ or on x. ∎

---

## 7. Proof of Theorem 2

Let F be in the event of full probability on which (P1) and the conclusion of Theorem 1 hold. All statements below are deterministic for such F, so they hold for all r, a, D, ζ simultaneously.

**A path to infinity.** *Let r be a ray and D an unbounded component of ℝ²∖(Z∪r). Then D contains a path to infinity.* For R ∈ ℕ, Z∩∂B_R is finite, so ∂B_R∖(Z∪r) has finitely many components. Let R be so large that D∩B_R ≠ ∅. As D is connected, every component of D∖B̄_R has a point of D∩∂B_R in its closure, and near every component of D∩∂B_R there is only one component of D∖B̄_R. So D∖B̄_R has finitely many components, and one of them is unbounded. Repeating this inside the chosen component, we get unbounded components C_R ⊃ C_{R+1} ⊃ … of D∖B̄_R, D∖B̄_{R+1}, …. Choose z_j ∈ C_j and join z_j to z_{j+1} in C_j.

**Every path to infinity in ℝ²∖Z or in Z meets every ray.** Let r = {x+se : s ≥ 0} and let γ be such a path. By Theorem 1 ϑ_x is unbounded on every interval [t_0,∞), above or below. By the intermediate value theorem it takes a value in arg e+2πℤ at some t ≥ t_0, and then γ(t) ∈ r.

**Rays.** If ℝ²∖(Z∪r) had an unbounded component, it would contain a path to infinity in ℝ²∖Z that does not meet r. Contradiction.

**Levels.** Let a ≠ 0. A component of {F = a}∖r is a connected subset of ℝ²∖(Z∪r), so it lies in a component of this set and is bounded. Let a = 0 and let Q be an unbounded component of Z∖r. Q is contained in a line c(ℝ), and Q = c(I) with an interval I. As Q is unbounded, I is unbounded, so Q contains an end of the line. This is a path to infinity in Z that does not meet r. Contradiction.

**Half-planes and sectors.** Let D be a closed half-plane or a closed sector of angle < 2π. The complement of D contains a ray r, and every component of {x ∈ D : F(x) ≠ 0} is a connected subset of ℝ²∖(Z∪r). So it is bounded.

**Spirals.** Let ρ be also invariant under a reflection. Let ζ be a path to infinity whose argument about some point is bounded above (or below), and let γ be a path to infinity in ℝ²∖Z or in Z. If γ did not meet ζ, then limsup ϑ_x < +∞ (or liminf ϑ_x > −∞) for γ by the Corollary in Section 2. This contradicts Theorem 1. (That ζ is injective is not needed.) ∎

---

## 8. Proof of Corollary 3

Let F be the random plane wave: ρ is the uniform probability measure on the unit circle, with covariance J_0(|x−y|). It satisfies (R). Let r = {(s,0) : s ≥ 0} and q = (−1,0). For A > 2 and h ∈ C(B̄_A) let 𝒱_A be the set of all h for which there is a path from q to ∂B_A in B̄_A∖r on which h ≠ 0.

**Local limit.** Identify T_p𝕊² with ℝ² such that σ leaves p in the direction (1,0), and let G_n(v) = f_n(exp_p(v/n)). For fixed A and large n, exp_p maps {v ∈ r : |v| ≤ A}/n onto σ∩B̄(p,A/n), and q_n = exp_p(q/n). By the Mehler–Heine formula P_n(cos(s/n)) → J_0(s) locally uniformly, and n·d(exp_p(v/n),exp_p(w/n)) → |v−w| locally uniformly; so the covariance of G_n converges to J_0(|v−w|), locally uniformly. Moreover P_n(cos t) = Σ_{|k|≤n}a_k cos kt with a_k ≥ 0, Σa_k = 1, so 1−P_n(cos t) ≤ n²t²/2 and E|G_n(v)−G_n(w)|² ≤ C_A|v−w|²; by Kolmogorov's criterion the laws of G_n are tight. So G_n → F in law in C(B̄_A) for every A.

**Stability.** *Almost surely there are A_0 and δ > 0 such that h ∉ 𝒱_{A_0} for all h ∈ C(B̄_{A_0}) with sup|h−F| < δ.* Almost surely F(q) ≠ 0, F(0) ≠ 0, F satisfies (P1), F has only simple zeros on the line containing r, and by Theorem 2 the component of ℝ²∖(Z∪r) that contains q is bounded. Let ℍ̄ be the closed upper half-plane, ℍ its interior. The map w ↦ w² is a homeomorphism of ℍ onto ℝ²∖r and maps ℝ onto r. Put g(w) = F(w²), w ∈ ℍ̄. All zeros of g are regular: g(0) ≠ 0; at a zero in ℍ, ∇g ≠ 0; at a zero w ∈ ℝ∖{0}, ∂g/∂w_1 ≠ 0. Let Q be the component of {w ∈ ℍ̄ : g(w) ≠ 0} (relatively open in ℍ̄) that contains i, say g > 0 on Q. A path in Q can be shifted into Q∩ℍ by w ↦ w+iε, ε small, so Q∩ℍ is connected; it corresponds to the component of ℝ²∖(Z∪r) that contains q, so Q is bounded. Let K be the closure of Q. Every k ∈ K∖Q is a regular zero of g, so it has a neighbourhood N_k in ℍ̄ in which {g > 0} is connected and {g < 0} = N_k∖cl{g > 0}; as k ∈ cl Q, N_k∩{g > 0} ⊂ Q and hence g < 0 on N_k∖K. K∖Q is compact. If w ∈ ℍ̄∖K and k is a point of K nearest to w, then k ∈ K∖Q (otherwise the segment from k to w would begin with points of Q ⊂ K). So for small η > 0, g < 0 on {w ∈ ℍ̄ : 0 < dist(w,K) ≤ η}. Let Σ_η = {w ∈ ℍ̄ : dist(w,K) = η}, a compact set, and 2δ = min{min_{Σ_η}|g|, g(i)}. Choose A_0 > 2 such that |w²| < A_0 if dist(w,K) ≤ η. If sup|h−F| < δ on B̄_{A_0}, then h(q) > 0 and h(w²) < 0 on Σ_η. A path from q in B̄_{A_0}∖r on which h ≠ 0 corresponds to a path in ℍ that starts at i and does not meet Σ_η, so it stays in {dist(w,K) < η} and does not reach ∂B_{A_0}. So h ∉ 𝒱_{A_0}.

**Conclusion.** Let 𝒰_A be the interior in C(B̄_A) of the complement of 𝒱_A. If h|_{B̄_A} ∈ 𝒰_A and A′ > A, then h|_{B̄_{A′}} ∈ 𝒰_{A′}. By the stability statement P(F ∈ 𝒰_A) → 1 as A → ∞. Let R > 2A. If D_n ≥ R/n, then the component that contains q_n is not contained in the closed disc of radius A/n about p, so G_n ∈ 𝒱_A for large n. By the convergence in law (portmanteau theorem for the open set 𝒰_A)
 limsup_n P{D_n ≥ R/n} ≤ limsup_n P(G_n ∉ 𝒰_A) ≤ P(F ∉ 𝒰_A).
Let R → ∞ and then A → ∞. (P{f_n(q_n) = 0} = 0, so D_n is defined almost surely.) ∎

---

## 9. Remarks and checks

1. *Both conditions (i), (ii) of Theorem A cannot be dropped.* Let ρ be a measure without atoms on the line {ω_1 = 0}, for example with a smooth density along this line. Then F(x) = f(x_2), the law is invariant under the reflections in the coordinate axes, and all components of Z are horizontal straight lines. Here Π = {0,π}, in agreement with the invariance under x ↦ −x.
2. *An atom at 0 is not allowed.* Let F_0 be isotropic with a finite range of dependence and ξ an independent centred Gaussian variable, F = F_0+ξ. This F is isotropic, but ρ({0}) > 0 and F is not ergodic. For large h the set {F_0 > −h} contains almost surely a path to infinity in a half-plane (Peierls argument for rare events with a finite range of dependence). So on the event {ξ > h} the conclusions of both theorems fail.
3. *The proof cannot show that there are no unbounded nodal domains.* It uses only stationarity, ergodicity, the symmetries, regular zeros and E#(Z∩∂B_R) = o(R²). There are planar structures with these properties and with an unbounded interface: the uniform spanning tree of ℤ² and its dual tree (each with one end) are separated by one bi-infinite curve. There T has two vertices, and by the same argument the branches wind in both directions.
4. No local modification of F ("finite energy") is used, so analytic fields such as the random plane wave cause no difficulty. The moment ∫|ω|⁶dρ is used only for (P1).
5. Whether the types (+∞,+∞), (−∞,−∞) can occur for a Gaussian field without a reflection symmetry is not decided here.
6. *Condition (ii) is known for many fields:* Severo's theorem (Section 10, (6)) gives it if ∫|ω|⁸dρ < ∞ and ρ has a density that is bounded from below by a positive constant near 0. So for such fields without atoms the statements on rays, half-planes and sectors hold without any symmetry assumption (the condition that (F(0),∇F(0)) is nondegenerate is then automatic).

---

## 10. Literature (searched 01:45–01:55 PT, after the first version was on file)

Queries: arXiv (random plane wave and percolation; nodal domains or level lines with half-plane, slit, sector, unbounded, diameter; infinite clusters with half-plane, half-line, winding, two ends, spiral; bi-infinite interfaces; non-coexistence), web searches for the winding statement and for the slit plane, and the papers that cite (4). No result came from a copy of this repository.

**Not found:** Theorem 1, Theorem 2 for rays, sectors and spirals, and Corollary 3, for the random plane wave or for any other class of fields without positive association. The closest sources:

1. S. Muirhead, A. Rivera, H. Vanneuville (appendix by L. Köhler-Schindler), *The phase transition for planar Gaussian percolation models without FKG*, Ann. Probab. 51 (2023), 1785–1829, Proposition 4.8 and Corollary 4.11 (read). For a centred stationary C³ field with the symmetries of the square, κ(x) → 0, and (F(0),F(x),∇F(0),∇F(x)) nondegenerate for x ≠ 0: for the half-plane H, almost surely {F ≥ 0}∩H and {F ≤ 0}∩H have no unbounded component that meets ∂H. The proof combines Harris' argument with reflections and ergodicity. **So the half-plane part of Theorem 2 is known in substance** for one fixed half-plane and components that touch its boundary. Rays, sectors and winding do not occur there. The paper states that the boundedness of the zero level lines is open (Conjecture 1.11).
2. F. R. Klausen, N. Kravitz, *Half-plane non-coexistence without FKG*, arXiv:2602.12261 (2026), Theorem 1.2 (read). For a translation invariant ergodic bond percolation on ℤ² with finitely many infinite clusters, primal and dual infinite clusters do not coexist in a half-plane. This is a lattice analogue of the half-plane part under condition (ii). Their Section 5 describes, as a possible picture of coexistence in the full plane, a one-ended spiral whose backbone crosses every line infinitely often; there is no theorem on rays or on winding.
3. K. S. Alexander, *Boundedness of level lines for two-dimensional random fields*, Ann. Probab. 24 (1996), 1653–1674 (read). Lemma 2.6 (no branch nodes) is in substance Lemma 3. Theorem 3.10: under a condition on the spectral density a Gaussian field has bounded level lines or is "treelike". The line there is said to be "winding through every region of the plane"; by Lemma 2.5(i) this means that most points are within bounded distance of it. It is not a statement on the argument. Conjecture 3.11: no stationary Gaussian field on ℝ² is treelike.
4. R. M. Burton, M. Keane, *Topological and metric properties of infinite clusters in stationary two-dimensional site percolation*, Israel J. Math. 76 (1991), 299–316 (only the abstract was accessible): the lattice is divided into adjacent infinite strips. This is the lattice analogue of "T is a path".
5. J. Chaika, A. Krishnan, *Stationary coalescing walks on the lattice*, Probab. Theory Related Fields 175 (2019), 655–675, Theorem 2.8: bi-infinite trajectories have a common asymptotic direction, which is deterministic in the ergodic case. This is the idea of Step 2 in another situation.
6. F. Severo, *Uniqueness of unbounded component for level sets of smooth Gaussian fields*, Int. Math. Res. Not. IMRN 2024, no. 11, 9002–9009, Theorem 1.1 (read): for a centred stationary ergodic field on ℝ^d with κ ∈ C⁸, (F(0),∇F(0)) nondegenerate, and a spectral measure with a density bounded from below by a positive constant near 0, almost surely {F ≥ a} has at most one unbounded component, for every a. The random plane wave is not included; the paper says that uniqueness is open for it.

*Tools.* Bulinskaya's lemma and the ergodicity criterion in the form used here: F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian random functions*, arXiv:1507.02017, Lemma 6 and the theorem of Fomin, Grenander and Maruyama ("if ρ has no atoms, then the action of ℝ^m by translations is ergodic"), proof in Appendix B (read). Rice's formula, the Mehler–Heine formula, Sard's and Schoenflies' theorems and the bound 2V−4 for bipartite planar graphs are standard.

**Verdict on novelty:** the winding theorem, the slit plane (all rays simultaneously), sectors, spirals and Corollary 3 appear to be new, also for the random plane wave; the half-plane statement is known in substance under stronger symmetry (item 1); Lemma 3 is a known type of argument.

---

## 11. Numerics (evidence only, not used)

`code_blind_A/slit_arm.py`, output `slit_arm.txt`: random plane wave (wave number 1; 160 random waves) on a grid of 421×421 points with mesh 0.5. D is the largest distance from 0 that the nodal domain of q = (−1,0) reaches in the plane slit along the positive half-axis, respectively in a half-plane with q on its boundary.
6000 trials (nonzero sign of F at q, connectivity of grid points along the axes):

| R | 2 | 4 | 8 | 16 | 32 | 64 | 100 |
|---|---|---|---|---|---|---|---|
| slit plane, P(D ≥ R) | 1.000 | 0.983 | 0.925 | 0.864 | 0.773 | 0.670 | 0.612 |
| half-plane, P(D ≥ R) | 0.990 | 0.907 | 0.770 | 0.639 | 0.498 | 0.375 | 0.313 |

The local exponents for R ≥ 16 are 0.16–0.21 (slit plane) and 0.36–0.41 (half-plane). Critical percolation would suggest 1/6 and 1/3 (one-arm exponents for the opening angles 2π and π). So the decay in Corollary 3 is slow, but it is clearly visible.

## 12. Disclosure

Level 1. The only file of the target that was opened is `blind_statements_A.md` (two versions, see Section 0). In an earlier task for this collection I had corrected an openness file on nodal problems for other items; it contained no proof or idea for this target. At 01:46 PT, while looking for my own process, I saw in the process table that a script with the same name `slit_arm.py` was running in a folder `code_audit_A` of this target; nothing in that folder was listed or opened.
