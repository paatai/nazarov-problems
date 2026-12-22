Curated by Paata Ivanisvili

# N069, three points: the skeleton is the figure-eight or the theta graph

Target `skeleton-sphere-three`. Constructor A, Tuesday 22 December 2026 (Pacific time).

**Status: PROVED (awaiting hostile audit and blind reconstruction).** For three points on the sphere with different mutual distances (not on a great circle, nondegenerate critical points) the two descending separatrices of every saddle end at the two points nearest to the saddle, one at each. Hence there are no saddle connections, no loop saddles, and the third map (a digon with a loop) does not occur: Question 12.6 of Nazarov–Sodin–Volberg is answered completely for N = 3. The possible skeletons are exactly the figure-eight (one local maximum) and the theta graph (two local maxima). This proves the conjecture on three points in `paper/sphere-skeletons` (Conjecture 10.1) and its statements (B), (B′). The proof is elementary: along the great circle through a critical point and one of the three points the flow crosses in one direction only. No numerics are used. The result on pendant edges (`skeleton-sphere-pendant`) is not used.

---

## 1. Claims

> **Setting.** A = {a_1,a_2,a_3} ⊂ S² ⊂ ℝ³ distinct, U(x) = Σlog|x−a_i|, X = −∇_SU on S²∖A; gradient curves are the trajectories of X. Off A, Δ_SU = −3/2, so nondegenerate critical points are local maxima or saddles. Descending separatrices of a saddle leave it, ascending ones converge to it. A is Morse–Smale if all critical points are nondegenerate and no gradient curve joins two saddles. Skeleton K_A: vertices = local maxima, edges e_s = {s}∪(the two ascending separatrices of s).
>
> **Theorem 1.** Suppose that the mutual distances |a_1−a_2|, |a_2−a_3|, |a_3−a_1| are different, that A does not lie on a great circle, and that all critical points of U are nondegenerate. Let s be a saddle. Then the distances |s−a_1|, |s−a_2|, |s−a_3| are different, and the two descending separatrices of s end at the two points of A nearest to s, one at each. In particular A is Morse–Smale.
>
> **Theorem 2.** The skeleton of a Morse–Smale configuration of three points is the figure-eight if U has one local maximum and the theta graph if U has two; there are no other cases. For three independent uniform points both occur with positive probability and nothing else does: 𝒯_3 = {figure-eight, theta}.
>
> **Lemma 1 (one-way lines).** Let p ∉ A be a critical point of U (A arbitrary), {i,j,k} = {1,2,3}, a_k ≠ −p; let x(t) = p cos t+e sin t be the great circle through p and a_k, e the unit tangent vector at p towards a_k, n ⊥ p,e a unit vector, γ = cot(½∠(p,a_k)), T = tan(t/2). For x(t) ∉ A, n·X(x(t)) has the sign of (n·a_i)(|p−a_i|−|p−a_j|)T(T+2/γ).
>
> In words: between p and a_k (and beyond a_k up to −p) the flow crosses the line towards the side of that one of a_i, a_j which is *farther* from p; on the other side of p, up to T = −2/γ, it crosses towards the *nearer* one.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Lemma 1, Theorem 1 | [proved], Sections 3–5, self-contained |
| Theorem 2 | [proved] from Theorem 1 and the verified results on three points in `paper/sphere-skeletons` (Theorem 1.4, Proposition 1.6, Theorems 1.7(c), 1.8(c), Proposition 8.4, Lemma 8.8(a), Theorem 8.14), Section 6 |
| Statements (B), (B′), Conjecture 10.1 of `paper/sphere-skeletons` | [proved], Section 6 |
| Floating-point check of Lemma 1 (39 000 sign tests) and of Theorem 1 (78 saddles), `code_A/lines3.py` | sanity check, not used |

## 3. Algebra at a critical point

For a ∈ S² and x ≠ a let P_x(a) = a−(x·a)x. Since log|x−a| = ½log(2−2x·a),
 X(x) = ½Σ_iP_x(a_i)/(1−x·a_i). (3.1)
Let p ∉ A be a critical point. Let t_i ∈ (0,π] be the angle between p and a_i, g_i = cot(t_i/2) ∈ [0,∞), u_i ∈ T_pS² the unit vector towards a_i (if t_i < π), and v_i = g_iu_i (v_i = 0 if t_i = π). As P_p(a_i) = sin t_iu_i and sin t/(1−cos t) = cot(t/2), and 1/(1−cos t) = ½(1+cot²(t/2)):
 P_p(a_i)/(1−p·a_i) = v_i, 1/(1−p·a_i) = ½(1+g_i²), **v_1+v_2+v_3 = 0**. (3.2)
The point a_i is nearer to p than a_j iff g_i > g_j.

**Hessian.** For f(x) = ½log(1−x·a), Hess_Sf(ξ,ξ) = ½[(x·a)|ξ|²/(1−x·a)−(ξ·a)²/(1−x·a)²] (the Hessian of x·a on the sphere is −(x·a)·metric). At x = p, (p·a_i)/(1−p·a_i) = ½(g_i²−1) and (ξ·a_i)/(1−p·a_i) = ξ·v_i. Identify T_pS² with ℂ; (ξ·v)² = ½|ξ|²|v|²+½Re(v²ξ̄²). Summing,
 Hess_SU(p)(ξ,ξ) = −¾|ξ|²−¼Re(Wξ̄²), W = v_1²+v_2²+v_3² ∈ ℂ. (3.3)
The eigenvalues are −¾±¼|W|. So p is nondegenerate iff |W| ≠ 3, a saddle iff |W| > 3, a local maximum iff |W| < 3 (if nondegenerate). If W ≠ 0, the directions ±ξ_D with ξ_D² = W/|W| belong to the smaller eigenvalue; at a saddle they are the directions of the two descending separatrices.

*Proof of Lemma 1.* If γ = g_k > 0, e = u_k. For x = x(t), n·x = 0 and n·a_k = 0, so by (3.1) n·X(x) = ½[n·a_i/(1−x·a_i)+n·a_j/(1−x·a_j)]. By (3.2) n·a_i = 2n·v_i/(1+g_i²), p·a_i = (g_i²−1)/(g_i²+1), e·a_i = 2e·v_i/(1+g_i²) (valid also if v_i = 0, a_i = −p). With T = tan(t/2), cos t = (1−T²)/(1+T²), sin t = 2T/(1+T²),
 1−x·a_i = [(1+cos t)+g_i²(1−cos t)−2sin t e·v_i]/(1+g_i²) = 2[1−2Te·v_i+T²g_i²]/((1+T²)(1+g_i²)) = 2|e−Tv_i|²/((1+T²)(1+g_i²)),
because |e| = 1 and |v_i| = g_i. So n·a_i/(1−x·a_i) = (1+T²)(n·v_i)/|e−Tv_i|². As n·v_k = 0, (3.2) gives n·v_j = −n·v_i. Hence
 n·X(x(t)) = ½(1+T²)(n·v_i)·(|e−Tv_j|²−|e−Tv_i|²)/(|e−Tv_i|²|e−Tv_j|²),
 |e−Tv_j|²−|e−Tv_i|² = 2Te·(v_i−v_j)+T²(g_j²−g_i²).
From v_i+v_j = −v_k = −γe: g_i²−g_j² = (v_i−v_j)·(v_i+v_j) = −γe·(v_i−v_j), so e·(v_i−v_j) = (g_j²−g_i²)/γ, and
 **n·X(x(t)) = ½(1+T²)(n·v_i)(g_j²−g_i²)T(T+2/γ)/(|e−Tv_i|²|e−Tv_j|²).** (3.4)
n·v_i has the sign of n·a_i, and g_j > g_i iff |p−a_i| > |p−a_j|. (For t = π, i.e. T = ∞, take the limit.) ∎

## 4. The triangle

In this section A does not lie on a great circle, so a_1, a_2, a_3 are linearly independent. Let 𝕋 be the set of points λ_1a_1+λ_2a_2+λ_3a_3 ∈ S² with all λ_i > 0: the open spherical triangle with vertices a_i, whose sides [a_i,a_j] are arcs of great circles shorter than π. Its closure 𝕋̄ is geodesically convex and contains no two antipodal points.

**Lemma 2.** (a) At every point x of the open side (a_i,a_j), X(x) points strictly into 𝕋. (b) Every critical point of U lies in 𝕋 or in −𝕋; every saddle lies in 𝕋.
*Proof.* (a) Let n be the unit normal of the plane of a_i, a_j with n·a_k > 0. By (3.1) n·X(x) = ½n·a_k/(1−x·a_k) > 0. (b) Let ω_i = 1/(1−p·a_i) = ½(1+g_i²) > 0. By (3.2) P_p(Σω_ia_i) = 0, so Σω_ia_i = κp with κ = Σω_ip·a_i = Σ(ω_i−1) = ½(g_1²+g_2²+g_3²−3). κ ≠ 0 by linear independence. If κ > 0 then p ∈ 𝕋, if κ < 0 then −p ∈ 𝕋. At a saddle 3 < |W| ≤ Σg_i², so κ > 0. ∎

Let now p ∈ 𝕋 be a critical point. Then a_k ≠ −p, so g_k > 0 for all k; the three vectors u_k are pairwise not parallel (otherwise p would lie on a side or its great circle). The half-line from p away from a_k (t < 0 in Lemma 1) leaves 𝕋 through a point q_k = q_k(p) of the open side opposite to a_k: writing p = Σλ_ia_i, q_k is the normalised vector λ_ia_i+λ_ja_j, and p lies on the arc [a_k,q_k].

**Lemma 3.** For all points x(t) of the arc from p to q_k, −2/g_k < T < 0 (except p itself, T = 0).
*Proof.* In the stereographic chart from −p, with p at 0, the point at angle t from p in direction u is tan(t/2)u; so a_i is the point v_i/g_i², and x(t) is Te. The great circle through a_i and a_j does not contain p, so in this chart it is a circle {α(|z|²−1)+2b·z = 0} with α ≠ 0 (z ↦ −z/|z|² is the antipodal map). Inserting v_i/g_i² and v_j/g_j²: 2b·v_i = α(g_i²−1), 2b·v_j = α(g_j²−1); adding, −2g_kb·e = −2b·v_k = α(g_i²+g_j²−2). So the parameter T = −r, r > 0, of q_k satisfies F(r) := r²−1+r(g_i²+g_j²−2)/g_k = 0. F has exactly one positive zero, F(0) < 0, and
 F(2/g_k) = (2g_i²+2g_j²−g_k²)/g_k² = |v_i−v_j|²/g_k² > 0
by the parallelogram identity (|v_k|² = |v_i+v_j|²) and v_i ≠ v_j. So r < 2/g_k. ∎

## 5. Proof of Theorem 1

A satisfies the hypotheses of Theorem 1. Let p ∈ 𝕋 be a critical point (a saddle or a local maximum).

**No ties.** If g_i = g_j for some i ≠ j, then v_i+v_j = −v_k and |v_i| = |v_j| show that v_i, v_j are symmetric about the line ℝu_k; so a_i, a_j are symmetric with respect to the plane through p and a_k, and |a_k−a_i| = |a_k−a_j|, against the hypothesis. So the numbers g_1, g_2, g_3 are different. **Number the points so that g_1 > g_2 > g_3** (this numbering depends on p): a_1 =: a_1(p) is the nearest and a_3(p) the farthest point.

**The two invariant triangles.** Let Δ_1 = Δ_1(p) be the closed spherical triangle with vertices p, a_1, q_2 and Δ_2 = Δ_2(p) the closed spherical triangle with vertices p, a_2, q_1. Here q_2 ∈ (a_1,a_3), q_1 ∈ (a_2,a_3). Both are contained in 𝕋̄, Δ_1∩A = {a_1}, Δ_2∩A = {a_2}. At p they fill the angle between u_1 and −u_2, and the angle between u_2 and −u_1, respectively: these are opposite (vertical) angles.

**Lemma 4.** X points strictly into Δ_1 at every point of ∂Δ_1∖{p,a_1}, and strictly into Δ_2 at every point of ∂Δ_2∖{p,a_2}. So Δ_1 and Δ_2 are forward invariant, and X ≠ 0 on ∂Δ_i∖{p,a_i}.
*Proof.* Use Lemma 1 and Lemma 3.
- Side (p,a_1) of Δ_1: k = 1, T > 0: X crosses towards the farther one of a_2, a_3, i.e. towards a_3; Δ_1 lies on the side of a_3, because q_2 ∈ (a_1,a_3).
- Side (p,q_2] of Δ_1: k = 2, −2/g_2 < T < 0: X crosses towards the nearer one of a_1, a_3, i.e. towards a_1; Δ_1 lies on the side of a_1.
- Side [q_2,a_1) of Δ_1: part of the side (a_1,a_3) of 𝕋: Lemma 2(a), and Δ_1 ⊂ 𝕋̄.
- Side (p,a_2) of Δ_2: k = 2, T > 0: towards the farther one of a_1, a_3, i.e. a_3; and q_1 ∈ (a_2,a_3).
- Side (p,q_1] of Δ_2: k = 1, T < 0: towards the nearer one of a_2, a_3, i.e. a_2.
- Side [q_1,a_2) of Δ_2: Lemma 2(a).
At the corners q_2, q_1 both strict inequalities hold. (n·a_i ≠ 0 in all cases, because the u_k are not parallel.) ∎

**Lemma 5.** Δ_1(p) and Δ_2(p) contain no critical point other than p. Every gradient curve starting at a point of Δ_i(p)∖{p,a_i(p)} either ends at a_i(p) or converges to p.
*Proof.* A gradient curve in the forward invariant compact set Δ_i(p) ends at a point of Δ_i(p)∩A = {a_i(p)} or converges to a critical point in Δ_i(p), which is then a saddle; and only finitely many gradient curves converge to saddles. So *for almost every starting point in Δ_i(p) the gradient curve ends at a_i(p)*. (†)
Suppose that Δ_i(p) contains a critical point p̃ ≠ p. By Lemma 4, p̃ is in the interior of Δ_i(p), so p̃ ∈ 𝕋, and (†) applies to p̃ as well. The triangles Δ_1(p̃) and Δ_2(p̃) have interior points arbitrarily close to p̃, hence in Δ_i(p). For almost every such starting point the curve ends at a_1(p̃) (respectively a_2(p̃)) by (†) for p̃, and at a_i(p) by (†) for p. So a_1(p̃) = a_i(p) = a_2(p̃), a contradiction. This proves the first claim, and the second follows. ∎

**Conclusion.** Let p = s be a saddle; s ∈ 𝕋 by Lemma 2(b). *The line ℝξ_D of descending directions passes through the interiors of the two opposite angles of Δ_1(s) and Δ_2(s) at s.* Indeed let L = −Hess_SU(s), so X(x) = L(x−s)+O(|x−s|²) in a chart. By (3.4) the derivative at T = 0 of n·X along the lines in the directions u_1 and −u_2 is not zero, so by Lemma 4 the vectors Lu_1 and L(−u_2) point strictly into the angle ∠(u_1,−u_2) (they have nonzero components, normal to the sides, pointing inwards). For a direction d(φ) let ϖ(φ) be the component of Ld(φ) in the direction d′(φ). If the angle is φ_1 < φ < φ_2, then ϖ(φ_1) > 0 > ϖ(φ_2), so ϖ has a zero in between at which it changes sign from + to − as φ increases. The zeros of ϖ are the eigendirections of L; with eigenvalues μ_D > 0 > μ_A of L and φ measured from ξ_D, ϖ = −½(μ_D−μ_A)sin 2φ, so the sign changes from + to − exactly at ±ξ_D. So one of ±ξ_D lies in the open angle ∠(u_1,−u_2), and the other one in the opposite angle ∠(−u_1,u_2).
Hence the two descending separatrices of s enter the interiors of Δ_1(s) and of Δ_2(s), respectively, stay there by Lemma 4, and cannot converge to s because U decreases along them. By Lemma 5 they end at a_1(s) and a_2(s), the two points of A nearest to s. In particular no descending separatrix converges to a saddle: A is Morse–Smale. ∎

**Remark (why different distances are needed).** If g_2 = g_3 at a saddle s, then by (3.4) the great circle through s and a_1 is invariant; W = v_1²+v_2²+v_3² = 2(g_1²−g_2²) in the direction u_1, so if a_1 is the nearest point (g_1 > g_2) the descending separatrices of s run along this circle, one of them into 𝕋 towards the side [a_2,a_3], where X points inwards; it must converge to another saddle. This happens for isosceles triangles with a short base [a_2,a_3]: when a_2, a_3 → b, there is a saddle s near the point where 2cot(½∠(s,b)) = cot(½∠(s,a_1)), so g_1 ≈ 2g_2 > g_2 = g_3. The saddle connection lies on the wall between two labelled figure-eights (paths a_1a_2a_3 and a_1a_3a_2). This remark is not used.

## 6. Proof of Theorem 2

*6.1. The farthest point.* Let ζ_1, ζ_2, ζ_3 = 1, ω, ω², ω = e^{2πi/3}, and let μ be the Möbius map with μ(ζ_k) = a_k. Write W(w) ∈ S² for the point with stereographic coordinate w. By Proposition 8.4(a) and Lemma 8.8(a) of `paper/sphere-skeletons`: with c ∈ ℝ³, |c| < 1, the parameter of A,
 |μ(w)−a_k|² = (1−|c|²)|W(w)−W(ζ_k)|²/((1−c·W(w))(1−c·W(ζ_k))), (6.1)
and w is a critical point of U∘μ iff c = (1−λ)W(w)+λW(w^{−2}) for some 0 < λ < 1.
**Lemma 6.** If p = μ(w) is a critical point, then |p−a_k| is a decreasing function of |w+ζ_k|: |p−a_k| > |p−a_l| iff |w+ζ_k| < |w+ζ_l|.
*Proof.* 1−W·W′ = ½|W−W′|² for W, W′ ∈ S², so 1−c·W(ζ_k) = ½[(1−λ)|W(w)−W(ζ_k)|²+λ|W(w^{−2})−W(ζ_k)|²], and by (6.1) |p−a_k|² = C[(1−λ)+λR_k]^{−1} with C independent of k and R_k = |W(w^{−2})−W(ζ_k)|²/|W(w)−W(ζ_k)|². By |W(z)−W(z′)|² = 4|z−z′|²/((1+|z|²)(1+|z′|²)), R_k = C′|1−ζ_kw²|²/|w−ζ_k|² with C′ independent of k. As ζ_k³ = 1, ζ_kw² = (w/ζ_k)², so |1−ζ_kw²| = |1−w/ζ_k||1+w/ζ_k| = |w−ζ_k||w+ζ_k|, and R_k = C′|w+ζ_k|². ∎
So the farthest point a_k from p is the one for which −ζ_k is nearest to w. The points −ζ_1, −ζ_2, −ζ_3 have arguments 180°, 300°, 60°. (For w = 0, ∞ there are ties; these are not critical points for the configurations below.)

*6.2. The three saddles.* Let A be Morse–Smale with two local maxima. By Proposition 1.6 of the paper the type of A is the type of all configurations near A; so we may assume that A has different mutual distances and is not on a great circle. By Proposition 8.4 and the discussion of the group 𝒟 there, after relabelling and an isometry the parameter of A lies in the chamber Ch, and by Theorem 8.14 the saddles of U are μ(s_2), μ(s_5), μ(s′) with 150° < arg s_2 < 180°, 300° < arg s_5 < 360°, 0° < arg s′ < 60°. By Lemma 6 the farthest points of A from these saddles are
 a_1 for s_2 (−ζ_1 at 180° is at angular distance < 30°), a_2 for s_5 (−ζ_2 at 300°, distance < 60°, while −ζ_3 is at distance > 60°), a_3 for s′ (−ζ_3 at 60°, distance < 60°, while −ζ_2 is at distance > 60°).
By Theorem 1 the descending separatrices of the three saddles join a_2a_3, a_1a_3 and a_1a_2. So the zero graph (vertices A, one edge for each saddle) is a triangle embedded in the sphere, and K_A, its dual (Theorem 1.4(b)), has two vertices joined by three edges: it is the theta graph.

*6.3. One maximum.* Then there are two saddles (Theorem 1.4(a)), and K_A is a connected graph with one vertex and two loops on the sphere with three faces: the figure-eight. (On the sphere there is only one such map.) A Morse–Smale configuration of three points has at most two local maxima (Theorem 1.7(c)). This proves the first statement of Theorem 2. By Theorem 1.8(c) both maps occur with positive probability, and by Proposition 1.6 the types that occur with positive probability are the types of Morse–Smale configurations. ∎

*6.4. Statements (B), (B′).* For a parameter c ∈ Ω (two local maxima) all critical points are nondegenerate (Theorem 8.14(c)), the mutual distances are different and A is not on a great circle (Remark 8.7), so Theorem 1 applies to every c ∈ Ω: there is no saddle connection, which is (B′), and by 6.2 the descending separatrices of s′ end at ζ_1 = 1 and ζ_2 = ω, which is (B). In particular Conjecture 10.1 holds. The set E of Theorem 8.21 is empty.

## 7. Edge cases and sanity checks
1. *Angles.* u_1, u_2, u_3 positively span the tangent plane because Σg_iu_i = 0, g_i > 0; so the angles between consecutive u's are < π and the six angles at p formed by ±u_k are well defined.
2. *Local maxima.* Lemmas 4 and 5 hold for the local maximum in 𝕋 as well; they say that its curves reach its two nearest points; the third point is reached by curves starting near the weak eigendirection.
3. *A numerical check* (`code_A/lines3.py`, arguments 5 120): 120 random triples, 39 000 sign tests of Lemma 1 on the arcs (p,a_k) and (p,q_k), no violation; no saddle outside 𝕋; for 78 saddles both separatrices integrated: they end at the two nearest points in all cases.
4. *Equilateral triangles* (not covered by Theorem 1): all statements hold by symmetry, the lines are mirrors.
5. *N ≥ 4:* the normal component on the line through a critical point and a_k is then a sum of N−1 ≥ 3 terms, and (3.4) has no analogue; the method is special to N = 3.

## 8. Match with the sheet; what remains
**Verbatim question.** "Describe all possible skeletons of the gradient flow on Ĉ of the potential V that are realized with positive probability." *For N = 3 this is now a complete answer: the figure-eight and the theta graph, and no others.* (N = 1: one vertex; N = 2: one vertex with a loop — known.) *Open:* N ≥ 4.

## 9. Literature and novelty
*Read:* `paper/sphere-skeletons` (in particular Sections 1, 2, 8, 10), and the references discussed there for three points (Kidambi's count of stagnation points of three vortices; Tyurin's Weinstein skeletons; both as reported there). *Not found in the project's searches:* any determination of the skeletons for N = 3. The statement of N. A. Tyurin (Izv. Math. 87 (2023), §4) that the skeleton for a generic section of O(3) is a trivalent graph with two vertices and three edges is, for the Fubini–Study metric, true exactly for the configurations with two local maxima. *Verdict:* Theorems 1, 2 and Lemma 1: NEW AS FAR AS WE CAN TELL.

## 10. Steps an auditor should attack hardest
1. (3.4): the identity e·(v_i−v_j) = (g_j²−g_i²)/γ and the resulting common sign on the whole arc.
2. Lemma 3 (the arc from p to q_k ends before T = −2/g_k).
3. Lemma 4: on which side of each line the triangle lies.
4. Lemma 5: the argument with almost every starting point; that Δ_i(p) contains only one point of A.
5. The position of the descending directions in the two opposite angles.
6. Lemma 6 and the arguments of −ζ_k.

## 11. Proposed sheet text
```latex
\textbf{Three points: complete answer.} For $N=3$ exactly two skeletons occur: the figure-eight (when $V$ has one local maximum) and the theta graph
(when it has two). Moreover, if the three mutual distances are different, the points are not on a great circle and the critical points are
nondegenerate, then the two descending separatrices of every saddle $s$ end at the two points $a_i$ nearest to $s$, one at each; so there are no
saddle connections.

\emph{Proof in brief.} Let $p$ be a critical point and $v_i=\cot(\frac12\angle(p,a_i))\,u_i$, where $u_i$ is the unit tangent vector at $p$ towards $a_i$; then
$v_1+v_2+v_3=0$. This gives an explicit factorisation of the component of $-\nabla V$ normal to the great circle through $p$ and $a_k$: with
$T=\tan(t/2)$, $t$ the oriented distance from $p$, it is a positive multiple of
$(n\cdot v_i)(|v_j|^2-|v_i|^2)\,T\,(T+2/|v_k|)$. So the flow crosses this circle between $p$ and $a_k$ towards the farther one of the two other points,
and behind $p$ towards the nearer one, as long as the circle stays in the spherical triangle $a_1a_2a_3$, which contains all saddles. Therefore the
two triangles with vertices $s$, a nearest point $a_1$ (resp.\ the second nearest $a_2$) and the point where the line through $s$ and $a_2$ (resp.\ $a_1$) meets
the opposite side are invariant; each contains one descending separatrix of $s$, only one of the points $a_i$, and no other critical point. The farthest
point from a critical point is determined by its position in a normal form with $a_1,a_2,a_3$ at the cube roots of unity, and the three saddles
of a configuration with two maxima have three different farthest points; so the zero graph is a triangle and the skeleton is its dual.

\emph{Still open:} $N\ge4$.
```

## Errata after the audit
Added at the record, 22 December 2026, 02:34 PT. The text above is the audited version (md5 a56c0b9b976a8549686a8533915d2cb6). No mathematical correction was required.
1. *Status line.* Both checks are positive (`audit_hostile_A.md`, `blind_reconstruction_A.md`): verified.
2. *Section 7, item 2.* The last clause ("the third point is reached by curves starting near the weak eigendirection") is an observation. It is not proved and not used.
3. *Section 6.* Theorem 2 also follows from Theorem 1 by an elementary argument without the normal form of `paper/sphere-skeletons` (Section 4 of `audit_hostile_A.md`, checked by the blind reader). It gives in addition: the descending separatrices join the end points of the two shorter sides of the triangle if there is one maximum, and of all three sides if there are two. The hypothesis "A does not lie on a great circle" is needed there only because Theorem 1 is used.
4. *Theorem 1.* It holds for every single nondegenerate saddle; nothing has to be assumed on the other critical points (Theorem 1′ of the blind reconstruction).
5. *Numbers.* The numbers of statements of `paper/sphere-skeletons` in this file are those of version 2.1 (md5 1b3e96fe8ac357b976d45b2a1213bb2e). In the draft of version 3, Section 8 is Section 11, and the content of Conjecture 10.1 is Theorem 1.8(c).
