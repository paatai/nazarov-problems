Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): unbounded nodal domains must wind around every point in both directions (problem N093, target `nodal-slit-plane`)

Work started 22 December 2026, 01:24 PT. FIRST VERSION (complete proofs; no literature searched so far).
Opened: `blind_statements_A.md` of this target and the rules, nothing else of the target, no sheet, no other target on nodal domains.

## 0. Verdicts

| Claim | Verdict | Route |
|---|---|---|
| Theorem 1 | **VALID** | Section 6. The unbounded nodal lines are ordered like an interval of ℤ (counting argument). If their arguments were bounded, this order would give one or two directions that do not change under translations; ergodicity makes them deterministic, rotations exclude this |
| Theorem 2 (all rays, all levels, half-planes, spirals) | **VALID** | Section 7, from Theorem 1 and plane topology |
| Corollary 3 | **VALID** | Section 8, local limit and stability of a bounded component in the slit plane |
| Theorem 4 | **VALID, and more is true** | Section 9. The rotation *or* the assumption on the number of unbounded components can be dropped (each of the two suffices, together with the reflection) |

No correction of the statements is necessary. Improvements that the proof gives: Theorem A below in place of Theorem 4; ζ in Theorem 2 need not be injective; the statements on rays and half-planes do not need the reflection (Remark in Section 7).

---

## 1. Notation and almost sure properties

ℝ² = ℂ, 𝕋 = ℝ/2πℤ, B_R(x) is the open disc, B_R = B_R(0). In Sections 1–6 F is a real centred stationary Gaussian field on ℝ² with spectral measure ρ ≠ 0 *without atoms*, ∫|ω|⁶dρ < ∞, and Σ := ∫ωωᵀdρ is assumed to be nonsingular. The fields of Theorem 1 are of this kind: a finite rotation invariant measure has no atom outside 0, because all points of a circle have the same mass; and Σ = ½∫|ω|²dρ·Id with ∫|ω|²dρ > 0.

(P1) *Regularity.* The covariance is of class C⁶, so F ∈ C²(ℝ²). F(x) and ∇F(x) are uncorrelated (the covariance is even), so (F(x),∇F(x)) has a density that is bounded uniformly in x. By Bulinskaya's lemma, almost surely ∇F ≠ 0 on Z = Z(F). For a fixed circle or a fixed line, almost surely the restriction of F to it has only simple zeros; so almost surely Z ∩ ∂B_R is finite for all R ∈ ℕ.

(P2) *Counting.* By Rice's formula E#(Z∩∂B_R) = (1/π)∫_0^{2π}R(⟨τ_t,Στ_t⟩/ρ(ℝ²))^{1/2}dt ≤ C_F R, τ_t the unit tangent vector.

(P3) *Ergodicity.* As ρ has no atoms, F is ergodic with respect to all translations (Maruyama). So every translation invariant event has probability 0 or 1, and every translation invariant random variable with values in a Polish space is almost surely constant.

(P4) *Symmetries.* −F and x ↦ F(−x) have the law of F. In Theorem 1 the law is invariant under all rotations, hence (ρ is a mixture of uniform measures on circles) also under all reflections.

**Components of Z.** Let F satisfy (P1). Z is a closed C²-submanifold of dimension 1. Its components are closed and locally finite. A compact component is a Jordan curve (an **oval**). Any other component is the image of a proper injective C² curve c: ℝ → ℝ² (a **line**). Let 𝓛 be the set of all lines. Every component ζ of Z has a neighbourhood N with N∩Z = ζ such that N∖ζ has two components, F > 0 on one and F < 0 on the other (tubular neighbourhood). The two components of ℝ²∖Z that contain them are called *adjacent* to ζ.
For ℓ ∈ 𝓛, ℓ∪{∞} is a Jordan curve in the sphere. The closures of the two components of ℝ²∖ℓ are the two **sides** S of ℓ; by Schoenflies' theorem S is homeomorphic to a closed half-plane, ∂S = ℓ. Let D_S be the component of ℝ²∖Z adjacent to ℓ and contained in int S. It is unbounded, because ℓ ⊂ ∂D_S. The two halves c|_{[0,∞)}, c|_{(−∞,0]} (reversed) of a line are its two **ends**; they are paths to infinity. Changing the starting point of an end changes nothing below.

*Measurability.* All events are considered in the Polish space C²(ℝ²) with the completed law of F. For rational points p ≠ p′ and F as in (P1) that has exactly one zero on the segment [p,p′], a simple one in its interior, let c_{p,p′}: ℝ → ℝ² be the parametrization by arc length of the component of Z through this zero, F > 0 on the left. It solves c′ = −i∇F/|∇F|, so it depends measurably on F. Every component of Z is the image of some c_{p,p′}. All objects below (lines, sides, the graph T, the numbers M(S), the set Π) are obtained from these countably many curves and from rational points by countably many measurable operations.

**Argument along a path.** For a path to infinity γ, ϑ_x(t)−ϑ_y(t) tends to an element of 2πℤ as t → ∞. So the following does not depend on x: γ is **bounded above** if limsup ϑ_x(t) < ∞, and **bounded below** if liminf ϑ_x(t) > −∞. Theorem 1 says that no path to infinity in ℝ²∖Z or in Z is bounded above or bounded below.

---

## 2. Two disjoint paths wind together

**Lemma 1.** Let γ_1, γ_2 be paths to infinity with disjoint images. If γ_1 is bounded above, then γ_2 is bounded above. The same holds with "below".

*Proof.* Fix x, and for large t let γ̃_j(t) = (log|γ_j(t)−x|, ϑ_j(t)) ∈ ℝ² with a continuous branch ϑ_j of the argument; the first coordinate tends to ∞. Points are written (s,θ). For k ∈ ℤ let γ̃_1^k = γ̃_1+(0,2πk). Under (s,θ) ↦ x+e^{s+iθ} the curves γ̃_1^k, γ̃_2 go to γ_1, γ_2; so γ̃_1^k ∩ γ̃_2 = ∅ for every k.
Let σ be larger than the first coordinates of the initial points of γ̃_1, γ̃_2, and let (σ,h_1), (σ,h_2) be the last points of γ̃_1, γ̃_2 on the line {s = σ}. We keep only the parts after these points; they lie in {s ≥ σ}. Suppose γ_1 is bounded above and γ_2 is not. Choose k with h_1+2πk > h_2. There are a, s_1 such that every point (s,θ) of γ̃_1^k with s ≥ s_1 has θ < a. Choose a point (s_2,θ_2) of γ̃_2 with s_2 > s_1, θ_2 > a. Let κ_2 be the part of γ̃_2 from (σ,h_2) to (s_2,θ_2), followed by the vertical segment from (s_2,θ_2) to (s_2,M). Let S be larger than all first coordinates on κ_2, and let κ_1 be the part of γ̃_1^k from (σ,h_1+2πk) to its first point on {s = S}. Choose M so large that κ_1 and the first part of κ_2 lie in {|θ| < M}. In the rectangle [σ,S]×[−M,M] the path κ_2 goes from (σ,h_2) on the left side to the top side, and κ_1 goes from a point of the left side above (σ,h_2) to the right side. These four points alternate on the boundary of the rectangle, so κ_1 and κ_2 intersect. They do not intersect on the vertical segment, because there s = s_2 > s_1 and θ ≥ θ_2 > a. So γ̃_1^k meets γ̃_2, a contradiction. For "below" reflect. ∎

---

## 3. The tree of unbounded nodal domains

Let F satisfy (P1), and let 𝓓 be the set of all unbounded components of ℝ²∖Z.

**Lemma 2.** (a) Any p ∈ D ∈ 𝓓 and p′ ∈ D′ ∈ 𝓓 can be joined by a path that meets no oval and meets Z only finitely often. In particular 𝓛 ≠ ∅ if D ≠ D′, for example if {F > 0} and {F < 0} both have an unbounded component.
(b) Let T be the graph with vertex set 𝓓 and edge set 𝓛, in which ℓ joins the two (unbounded) components D_S, D_{S′} adjacent to ℓ, S and S′ being the sides of ℓ. T is a tree.

*Proof.* (a) Let κ be a polygonal path from p to p′ that meets Z in finitely many points. Let O be an oval that meets κ, and ext O the unbounded component of ℝ²∖O. D is connected, unbounded and disjoint from O, so p ∈ ext O, and likewise p′ ∈ ext O. Let u, v be the first and the last time at which κ is on O. Shortly before u and shortly after v the path κ is in ext O, near O, that is, in the exterior part of a tubular neighbourhood of O; this part is connected and disjoint from Z. Replace κ between these two times by a path in it. The new path meets fewer ovals and Z not more often. After finitely many steps no oval is met. If D ≠ D′, the path has to meet Z, so it meets a line.
(b) T is connected: follow the path of (a). Between two consecutive points on Z it stays in one component of ℝ²∖Z; this component is adjacent to a line, so it is in 𝓓; and two consecutive components are equal or joined by an edge. T has no cycles (and no loops or double edges): let ℓ ∈ 𝓛 have the sides S, S′. Every other line lies in int S or in int S′, together with its two adjacent components. So after removing the edge ℓ no edge joins a vertex in int S to a vertex in int S′. Every edge is a bridge. ∎

**Lemma 3.** Almost surely every vertex of T has degree at most 2.

*Proof.* A *tripod* is a union τ of three arcs from a point c to points y_1, y_2, y_3 which are disjoint except for c, such that y_1, y_2, y_3 lie on three different lines and τ∖{y_1,y_2,y_3} ⊂ ℝ²∖Z.
*A vertex of degree ≥ 3 gives a tripod.* Let D be adjacent to three different lines, y_i a point on the i-th line. Going from y_i a little into D and using that D is open and connected, we find an injective arc κ from y_1 to y_2 with interior in D, and an arc from y_3 that runs in D (except for y_3) and stops at its first point c on κ. The union is a tripod.
*Counting.* Let τ_1,…,τ_m be pairwise disjoint tripods in B_R, and let L_R be the number of lines that meet B_R. Then m ≤ 2L_R. To see this, choose for every line ℓ that carries an end point of some τ_j a compact subarc I_ℓ ⊂ ℓ that contains all these end points. The sets τ_j and I_ℓ form a finite plane graph: the interiors of the legs are disjoint from Z, the τ_j are disjoint from each other, and so are the I_ℓ. Contracting every I_ℓ to a vertex gives a minor of it, hence a planar graph. It is bipartite, with the m centres on one side and at most L_R vertices on the other side, and it is simple with 3m edges, because a tripod ends on three different lines. A simple bipartite planar graph with V ≥ 3 vertices has at most 2V−4 edges, so 3m ≤ 2(m+L_R)−4.
A line that meets B_R crosses ∂B_R at least twice if F has only simple zeros on ∂B_R. So 2L_R ≤ #(Z∩∂B_R), and E L_R ≤ C_FR by (P2).
*Conclusion.* Suppose that T has a vertex of degree ≥ 3 with positive probability. Then for some r_0 ∈ ℕ the event G(x) = {B_{r_0}(x) contains a tripod} has probability p > 0 for x = 0, hence for every x. The discs B_{r_0}(x), x ∈ 3r_0ℤ², are pairwise disjoint. If B_{r_0}(x) ⊂ B_R for all x in X_R ⊂ 3r_0ℤ², #X_R ≥ c(R/r_0)², then the number m of x ∈ X_R for which G(x) occurs satisfies cp(R/r_0)² ≤ E m ≤ 2E L_R ≤ 2C_FR. This is false for large R. ∎

So almost surely, if 𝓛 ≠ ∅, T is a path: finite with at least one edge, infinite in one direction, or infinite in both directions. It has exactly two **ends** e: a vertex of degree 1, or an infinite direction.

---

## 4. The direction of a side

**Lemma 4.** Let ℓ ∈ 𝓛 be a line both of whose ends are bounded above and below, and let S be a side of ℓ.
(a) For y ∈ ℝ²∖int S let ϑ_{S,y} be a continuous branch of arg(z−y) on int S (it exists since int S is simply connected; it is unique up to 2πℤ). Then M̂ = limsup ϑ_{S,y}(z) and m̂ = liminf ϑ_{S,y}(z), as |z| → ∞, z ∈ int S, are finite.
(b) M(S) := M̂ mod 2π ∈ 𝕋 does not depend on y or on the branch.
(c) Let S_1 ⊃ S_2 ⊃ … be sides of such lines. Then M(S_j) converges in 𝕋.

*Proof.* (b) Let y, y′ ∈ ℝ²∖int S. This set is the other side of ℓ, so it is arcwise connected; let α be an arc in it from y′ to y. For z ∈ int S let ε(z) be the increment of a continuous branch of arg(z−·) along α. It is continuous in z, and ε(z) → 0 as |z| → ∞, because α is compact. ϑ_{S,y}−ε is a continuous branch of arg(z−y′) on int S. So the numbers M̂ for y and y′ agree modulo 2π, and M̂, m̂ are finite for y iff they are for y′.
(a) By the last remark we may take y ∈ ℓ. S∖{y} is homeomorphic to a closed half-plane without a boundary point, hence simply connected, so ϑ_{S,y} extends continuously to S∖{y}. On the two components of ℓ∖{y} it is a branch of the argument along the two ends of ℓ. So there are a, R_1 with |ϑ_{S,y}(z)| ≤ a for z ∈ ℓ, |z−y| ≥ R_1. Let z ∈ int S, s = |z−y| > R_1, and let A be the component of {|w−y| = s}∖ℓ that contains z. The circle meets ℓ, since y ∈ ℓ and ℓ is connected and unbounded. So A is an open arc with end points on ℓ, A ⊂ int S, and ϑ_{S,y} varies by at most 2π on it. Hence |ϑ_{S,y}(z)| ≤ a+2π.
(c) Let y ∈ ∂S_1 and ϑ = ϑ_{S_1,y}. As int S_j ⊂ int S_1, y ∉ int S_j and ϑ|_{int S_j} is a branch for S_j. So M(S_j) = M̂_j mod 2π with M̂_j = limsup ϑ(z), |z| → ∞, z ∈ int S_j. This sequence is non-increasing, and M̂_j ≥ m̂_1 > −∞. ∎

**The set Π.** Suppose that 𝓛 ≠ ∅, that all degrees in T are at most 2, and that all ends of all lines are bounded above and below. For an end e of the path T define M(e) ∈ 𝕋 as follows.
If e is a vertex D of degree 1, let ℓ be its line and S the side of ℓ with D = D_S; M(e) := M(S).
If e is infinite, let ℓ_1, ℓ_2, … be consecutive lines of T in the direction e, and let S_j be the side of ℓ_j that contains ℓ_{j+1}. As ℓ_{j+1} separates ℓ_j from ℓ_{j+2}, S_{j+1} is the side of ℓ_{j+1} that does not contain ℓ_j; it is connected, disjoint from ℓ_j and meets int S_j, so S_{j+1} ⊂ S_j. Put M(e) := lim M(S_j), see Lemma 4(c). It does not depend on the first line ℓ_1.
Let **Π(F) = {M(e) : e an end of T}**. This is a set of one or two points of 𝕋. By construction, for h ∈ ℝ² and φ ∈ ℝ

 Π(F(·+h)) = Π(F), Π(F(e^{−iφ}·)) = Π(F)+φ. (4.1)

---

## 5. A general theorem

**Theorem A.** Let F be a real centred stationary Gaussian field on ℝ² with ∫|ω|⁶dρ < ∞ whose spectral measure ρ ≠ 0 has no atoms. Suppose that at least one of the following two conditions holds:
(i) the law of F is invariant under the rotation by some angle φ_0 ∉ πℤ;
(ii) almost surely at most one component of {F > 0} is unbounded.
Then almost surely no path to infinity in ℝ²∖Z(F) or in Z(F) is bounded above and below. If moreover the law of F is invariant under the reflection in some line, then almost surely no such path is bounded above or bounded below; that is, the conclusion of Theorem 1 holds.

*Proof.* **Step 0: Σ is nonsingular.** In case (i) the symmetric matrix Σ commutes with a rotation by an angle ∉ πℤ, so Σ = ½∫|ω|²dρ·Id ≠ 0. In case (ii), if Σ were singular, ρ would be carried by a line through 0 and F(x) = f(⟨x,e⟩) with |e| = 1 and a stationary ergodic centred process f ≠ 0. By the ergodic theorem f would change its sign infinitely often almost surely, and {F > 0} would have infinitely many unbounded components.

**Step 1: both signs or none.** The events {{F > 0} has an unbounded component} and {{F < 0} has an unbounded component} are translation invariant, and they have the same probability since −F has the law of F. So this probability is 0 or 1 for both. If it is 0, then almost surely ℝ²∖Z has no unbounded component, and 𝓛 = ∅ since the two components adjacent to a line are unbounded; there is nothing to prove. From now on let it be 1. By Lemma 2(a) almost surely 𝓛 ≠ ∅.

**Step 2: no end of a line is bounded above and below.** The event 𝓑 = {some end of some line is bounded above and below} is translation invariant. Suppose P(𝓑) = 1. Any two different ends of lines have disjoint tails, so by Lemma 1, almost surely all ends of all lines are bounded above and below. By Lemma 3 the set Π(F) is almost surely defined. By (4.1) and (P3) it is almost surely equal to a deterministic set Π_0 ⊂ 𝕋 with one or two elements.
*Case (i).* F(e^{−iφ_0}·) has the law of F, so Π_0+φ_0 = Π_0 by (4.1). But the orbits of the rotation of 𝕋 by φ_0 have at least three elements, because 2φ_0 ∉ 2πℤ. Contradiction.
*Case (ii).* By (ii), Step 1 and symmetry, {F > 0} and {F < 0} have exactly one unbounded component each. So T has two vertices, and there is exactly one line ℓ. Let S⁺ be the side of ℓ with F > 0 on D_{S⁺}. M(S⁺) ∈ 𝕋 is translation invariant, hence almost surely a constant M_0. The field F⁻(x) = F(−x) has the law of F. Its side S⁺ is −S⁺(F), and M(−S) = M(S)+π because arg(−z−(−y)) = arg(z−y)+π. So M_0 = M_0+π in 𝕋. Contradiction.
Hence P(𝓑) = 0.

**Step 3: with a reflection.** Let W^↑ (W^↓) be the event that some end of some line is bounded above (below). Both are translation invariant, so they have probability 0 or 1. The reflection exchanges them, so P(W^↑) = P(W^↓). If this were 1, then almost surely there would be ends η, η′ of lines with η bounded above and η′ bounded below; by Lemma 1 (or trivially if η = η′) η would be bounded above and below, which contradicts Step 2. So almost surely no end of a line is bounded above or bounded below.

**Step 4: all paths.** Let γ be a path to infinity in Z. It stays in one component, which is a line c(ℝ), and γ(t) = c(u(t)) with a continuous u, |u(t)| → ∞; say u(t) → +∞. For large t, ϑ_x(t) is a continuous branch of arg(c(u)−x) at u = u(t), and u(t) runs through all large values. So γ is bounded above (below) iff the end c|_{[0,∞)} is. Let γ be a path to infinity in ℝ²∖Z. As 𝓛 ≠ ∅, there is an end η of a line; it is disjoint from γ, and by Lemma 1 γ is bounded above (below) iff η is. So the statements of Steps 2 and 3 for ends of lines hold for all paths in question. ∎

## 6. Proof of Theorem 1

Let F be as in Theorem 1. By Section 1 ρ has no atoms, and by (P4) the law of F is invariant under all rotations and all reflections. So Theorem A applies, case (i). The exceptional set of probability 0 does not depend on the path or on x. For a path that is not bounded above, limsup ϑ_x(t) = +∞ for every x; similarly for the lower limit. ∎

---

## 7. Proof of Theorem 2

Let F be in the event of full probability on which (P1) and the conclusion of Theorem 1 hold. All statements below are deterministic for such F.

**A path to infinity.** *Let r be a ray and D an unbounded component of ℝ²∖(Z∪r). Then D contains a path to infinity.* For R ∈ ℕ, Z∩∂B_R is finite, so ∂B_R∖(Z∪r) has finitely many components. Let R be so large that D∩B_R ≠ ∅. As D is connected, every component of D∖B̄_R has a point of D∩∂B_R in its closure, and near every component of D∩∂B_R there is only one component of D∖B̄_R. So D∖B̄_R has finitely many components, and one of them is unbounded. Repeating this inside the chosen component, we get unbounded components C_R ⊃ C_{R+1} ⊃ … of D∖B̄_R, D∖B̄_{R+1}, …. Choose z_j ∈ C_j and join z_j to z_{j+1} in C_j.

**Rays.** Let r = {x+se : s ≥ 0}, and suppose that ℝ²∖(Z∪r) has an unbounded component D. It contains a path to infinity γ. By Theorem 1 the argument of γ about x is unbounded above, so by the intermediate value theorem it is equal to arg e modulo 2π for arbitrarily large t. Then γ meets r. Contradiction.

**Levels.** Let a ≠ 0. A component of {F = a}∖r is a connected subset of ℝ²∖(Z∪r), so it lies in a component of this set and is bounded. Let a = 0 and let Q be an unbounded component of Z∖r. Q is contained in a line c(ℝ), and Q = c(I) with an interval I. As Q is unbounded, I is unbounded, so Q contains an end of the line. This is a path to infinity in Z that does not meet r; we get a contradiction as before.

**Half-planes.** If H is a closed half-plane, there is a ray r ⊂ ℝ²∖H, and every component of {x ∈ H : F(x) ≠ 0} is contained in a component of ℝ²∖(Z∪r).

**Spirals.** Let ζ be a path to infinity whose argument about some point is bounded above (or below), and let γ be a path to infinity in ℝ²∖Z or in Z. If γ did not meet ζ, γ would be bounded above (or below) by Lemma 1. This contradicts Theorem 1. (That ζ is injective is not needed.) ∎

*Remark (no reflection).* In the parts on rays, levels and half-planes it was only used that the argument of a path in question is not bounded above *and* below: if it is unbounded on one side, it still takes all large values on this side. So these parts hold under condition (i) or (ii) of Theorem A alone. In particular: *if ρ has no atoms, ∫|ω|⁶dρ < ∞, and almost surely at most one component of {F > 0} is unbounded, then almost surely, for all closed half-planes H and all rays r, all components of {x ∈ H : F(x) ≠ 0} and of ℝ²∖(Z∪r) are bounded* — without any symmetry assumption.

---

## 8. Proof of Corollary 3

Let F be the random plane wave: ρ is the uniform probability measure on the unit circle, with covariance J_0(|x−y|). Let r = {(s,0) : s ≥ 0} and q = (−1,0). For A > 2 and h ∈ C(B̄_A) let 𝒱_A be the set of all h for which there is a path from q to ∂B_A in B̄_A∖r on which h ≠ 0.

**Local limit.** Identify T_p𝕊² with ℝ² such that σ leaves p in the direction (1,0), and let G_n(v) = f_n(exp_p(v/n)). For fixed A and large n, exp_p maps {v ∈ r : |v| ≤ A}/n onto σ∩B̄(p,A/n), and q_n = exp_p(q/n). By the Mehler–Heine formula P_n(cos(s/n)) → J_0(s), locally uniformly with all derivatives, and n·d(exp_p(v/n),exp_p(w/n)) → |v−w|; so the covariance of G_n converges to J_0(|v−w|) locally uniformly with its derivatives, and G_n → F in law in C(B̄_A) for every A.

**Stability.** *Almost surely there are A_0 and δ > 0 such that h ∉ 𝒱_{A_0} for all h ∈ C(B̄_{A_0}) with sup|h−F| < δ.* Almost surely F(q) ≠ 0, F(0) ≠ 0, F satisfies (P1), F has only simple zeros on the line containing r, and by Theorem 2 the component of ℝ²∖(Z∪r) that contains q is bounded. Let ℍ̄ be the closed upper half-plane, ℍ its interior. The map w ↦ w² is a homeomorphism of ℍ onto ℝ²∖r and maps ℝ onto r. Put g(w) = F(w²), w ∈ ℍ̄, and q̂ = i. All zeros of g are regular: g(0) ≠ 0; at a zero in ℍ, ∇g ≠ 0; at a zero w ∈ ℝ∖{0}, ∂g/∂w_1 ≠ 0. Let Q be the component of {w ∈ ℍ̄ : g(w) ≠ 0} (relatively open in ℍ̄) that contains q̂, say g > 0 on Q. Every point of Q∩ℝ has a neighbourhood in ℍ̄ that is a half-disc on which g > 0, so a path in Q between points of ℍ can be moved into Q∩ℍ. Therefore Q∩ℍ is connected; it corresponds to the component of ℝ²∖(Z∪r) that contains q, so Q is bounded. Let K be the closure of Q. Every k ∈ K∖Q is a regular zero of g, so it has a neighbourhood N_k in ℍ̄ in which {g > 0} is connected and {g < 0} = N_k∖cl{g > 0}; as k ∈ cl Q, N_k∩{g > 0} ⊂ Q and hence g < 0 on N_k∖K. K∖Q is compact. If w ∈ ℍ̄∖K and k is a point of K nearest to w, then k ∈ K∖Q (otherwise the segment from k to w would begin with points of Q ⊂ K). So for small η > 0, g < 0 on {w ∈ ℍ̄ : 0 < dist(w,K) ≤ η}. Let Σ_η = {w ∈ ℍ̄ : dist(w,K) = η}, a compact set, and 2δ = min{min_{Σ_η}|g|, g(q̂)}. Choose A_0 such that |w²| < A_0 if dist(w,K) ≤ η. If sup|h−F| < δ on B̄_{A_0}, then h(q) > 0 and h(w²) < 0 on Σ_η. A path from q in B̄_{A_0}∖r on which h ≠ 0 corresponds to a path in ℍ that starts at q̂ and does not meet Σ_η, so it stays in {dist(w,K) < η} and does not reach ∂B_{A_0}. So h ∉ 𝒱_{A_0}.

**Conclusion.** Let 𝒰_A be the interior in C(B̄_A) of the complement of 𝒱_A. If h|_{B̄_A} ∈ 𝒰_A and A′ > A, then h|_{B̄_{A′}} ∈ 𝒰_{A′}. By the stability statement P(F ∈ 𝒰_A) → 1 as A → ∞. Let R > 2A. If D_n ≥ R/n, then the component that contains q_n is not contained in the disc of radius A/n about p, so G_n ∈ 𝒱_A for large n. By the convergence in law (portmanteau theorem for the open set 𝒰_A)
 limsup_n P{D_n ≥ R/n} ≤ limsup_n P(G_n ∉ 𝒰_A) ≤ P(F ∉ 𝒰_A).
Let R → ∞ and then A → ∞. (P{f_n(q_n) = 0} = 0, so D_n is defined almost surely.) ∎

---

## 9. Theorem 4

Under the hypotheses of Theorem 4 both conditions (i) (φ_0 = π/2 or 2π/3) and (ii) of Theorem A hold, together with the invariance under a reflection. So the conclusion of Theorem 1 holds, and the proof of Theorem 2 in Section 7 uses nothing else. ∎

**More is true.** By Theorem A one of the two conditions is enough:
- with the rotation (by any angle ∉ πℤ) and the reflection, no assumption on the number of unbounded components is needed;
- with "at most one unbounded component of {F > 0}" and the reflection, no rotation is needed, because every real stationary Gaussian field is invariant in law under x ↦ −x.

**Both conditions cannot be dropped.** Let ρ be a measure without atoms on the line {ω_1 = 0}, for example with a smooth density along this line. Then F(x) = f(x_2), the law is invariant under the reflections in the coordinate axes, and all components of Z are horizontal straight lines. Here Π = {0,π}, in agreement with the invariance under x ↦ −x.

---

## 10. Checks

- *ρ({0}) = 0* is needed: it gives the ergodicity. If F = F_0+ξ with a random constant ξ, then {F > 0} = {F_0 > −ξ} contains, for suitable F_0 (finite range of dependence) and large ξ, straight channels up to bounded deviations, and Theorem 1 fails with positive probability.
- *The statement is not empty from the point of view of the proof.* The argument uses only stationarity, ergodicity, the symmetries F ↔ −F, rotation, reflection, regular zeros and E#(Z∩∂B_R) = o(R²). There are random planar structures with these properties and with an unbounded interface: the uniform spanning tree of ℤ² and its dual tree are separated by exactly one bi-infinite curve. There T has two vertices, and the branches do wind in both directions. So this method cannot show that there are no unbounded nodal domains.
- *Analytic fields* (the random plane wave) are included; no local modification of F ("finite energy") is used.
- *The moment ∫|ω|⁶dρ* is used only for (P1).
