Curated by Paata Ivanisvili

# N121, second target, part 3: the boundary centroid and the incentre

Problem id: N121. Constructor A. Started 22 December 2026, 09:00 PT.

**Status: PROVED** (complete proof below, by hand, about one page; not yet audited).
* **Theorem 6** settles the pair (boundary centroid, incentre) of item (3) of "What remains open" on the sheet N121, in every dimension d ≥ 2 and for all four sizes of the sheet: directional width, diameter, circumradius, mean width. The sharp constants are the same as for the centroid and the incentre (Theorem `t:gi` of the sheet).
* It follows from **Theorem 5**, an inequality of the type of Minkowski and Radon for the centroid of the boundary, with equality for cones.

## 1. Claims

> **Notation.** d ≥ 2; K ⊂ R^d a convex body (compact, convex, with interior points); |K| its volume, |∂K| its surface area; c(∂K) the centroid of the (d−1)-dimensional surface measure S of ∂K; h_L(u) = max{⟨x,u⟩: x ∈ L}; w_K(u) = h_K(u)+h_K(−u) for unit vectors u; w̄(K) the mean width, γ_d the mean width of a segment of length 1; R the radius of the smallest ball that contains K; r the radius of a largest ball in K, and an *incentre* i is the centre of a ball B(i,r) ⊂ K (it need not be unique).
>
> **Theorem 5.** For every convex body K ⊂ R^d, every point p ∈ K and every unit vector u
> (1.1)  d·⟨c(∂K)−p,u⟩ ≤ (d−1)·h_{K−p}(u) + d·|K|/|∂K| − dist(p,∂K).
> Equality holds for every cone with apex p and base in a hyperplane {⟨x−p,u⟩ = b}, b > 0.
>
> **Theorem 6.** For every convex body K ⊂ R^d, every incentre i of K and every unit vector u
> |⟨c(∂K)−i,u⟩| < ((d−1)/d)·w_K(u),
> |c(∂K)−i| < ((d−1)/d)·diam K,  |c(∂K)−i| < (2(d−1)/d)·R,  |c(∂K)−i| < ((d−1)/(dγ_d))·w̄(K).
> All four constants are optimal for every d ≥ 2.

*Remark.* The first inequality of Theorem 6 holds (with ≤) for every point p ∈ K with dist(p,∂K) ≥ |K|/|∂K| in place of i. Incentres have this property by Lemma 2.

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| L1 | identity (3.1) for polytopes | [proved] |
| L2 | \|K\| < r\|∂K\| | [proved]; known (Bonnesen–Fenchel; for example arXiv:2401.03593, Proposition 2), short proof repeated |
| T5 | Theorem 5 and its equality case | [proved] |
| T6 | Theorem 6 with optimality | [proved] |
| N | random test of (3.1), of (1.1) and of the first bound of Theorem 6, d = 2, …, 5 (`code_A/check_boundary_incentre.py`) | [numerical], not used |

## 3. An identity for polytopes

For a boundary point x of K with a unique outer unit normal ν = ν(x) (this is S-almost every point) put h(x) = ⟨x−p,ν(x)⟩ = h_{K−p}(ν(x)). Since p ∈ K, h ≥ 0; more precisely h ≥ dist(p,∂K), because the distance from p to a supporting hyperplane of K is at least the distance from p to ∂K.

**Lemma 1.** Let K be a polytope with the facets F_1, …, F_m and outer unit normals ν_1, …, ν_m, p ∈ K, h_i = h_{K−p}(ν_i), b = h_{K−p}(u). For a (d−2)-dimensional face G let F_i, F_j be the two facets that contain G, and let θ_G ∈ (0,π) be the angle between ν_i and ν_j. Then
(3.1)  ∫_{∂K} [ (d−1)b − d⟨x−p,u⟩ + h(x)⟨u,ν(x)⟩ ] dS(x) = Σ_G tan(θ_G/2)·(h_i+h_j)·∫_G (b−⟨x−p,u⟩) dH^{d−2}(x).
(For d = 2 the faces G are the vertices and H^0 is the counting measure.) In particular the left side is nonnegative.

*Proof.* Let p = 0 and φ(x) = b−⟨x,u⟩; φ ≥ 0 on K. On the facet F_i we have ⟨x,ν_i⟩ = h_i, so X_i(x) = φ(x)(x−h_iν_i) is a vector field tangent to F_i. The gradient of φ along F_i is the projection of −u to the direction space of F_i, and x−h_iν_i lies in this space. So the divergence of X_i in the (d−1)-dimensional affine hull of F_i is
(d−1)φ(x)−⟨u,x−h_iν_i⟩ = (d−1)b−d⟨x,u⟩+h_i⟨u,ν_i⟩.
Let η_{i,G} be the outer unit normal of F_i at G in the affine hull of F_i. It is orthogonal to ν_i, so ⟨X_i,η_{i,G}⟩ = φ(x)⟨x,η_{i,G}⟩, and the divergence theorem in F_i gives
∫_{F_i}[(d−1)b−d⟨x,u⟩+h_i⟨u,ν_i⟩]dS = Σ_{G⊂F_i}∫_Gφ(x)⟨x,η_{i,G}⟩dH^{d−2}.
Add these equations. Each G lies in exactly two facets F_i, F_j. The vector η_{i,G} is orthogonal to G and to ν_i, and ⟨η_{i,G},ν_j⟩ > 0, because F_i lies in {⟨x,ν_j⟩ ≤ h_j} with equality on G. So with θ = θ_G
η_{i,G} = (ν_j−cos θ·ν_i)/sin θ, η_{j,G} = (ν_i−cos θ·ν_j)/sin θ, η_{i,G}+η_{j,G} = ((1−cos θ)/sin θ)(ν_i+ν_j) = tan(θ/2)(ν_i+ν_j).
On G we have ⟨x,ν_i⟩ = h_i, ⟨x,ν_j⟩ = h_j, so ⟨x,η_{i,G}+η_{j,G}⟩ = tan(θ/2)(h_i+h_j). This is (3.1). ∎

## 4. Proof of Theorem 5

*Polytopes.* Let ϱ = dist(p,∂K). We use three facts:
(4.1)  ∫_{∂K}h dS = d|K| (cones with apex p over the facets);  ∫_{∂K}ν dS = 0;  h ≥ ϱ.
They give
(4.2)  ∫_{∂K}h⟨u,ν⟩dS = ∫_{∂K}h dS−∫_{∂K}h(1−⟨u,ν⟩)dS ≤ d|K|−ϱ∫_{∂K}(1−⟨u,ν⟩)dS = d|K|−ϱ|∂K|.
By Lemma 1, d∫_{∂K}⟨x−p,u⟩dS ≤ (d−1)b|∂K|+∫_{∂K}h⟨u,ν⟩dS ≤ (d−1)b|∂K|+d|K|−ϱ|∂K|. Divide by |∂K|. This is (1.1).

*General convex bodies.* Choose polytopes P_k with K ⊂ P_k ⊂ K+B(0,1/k). Then p ∈ P_k, and all terms of (1.1) for P_k converge to those for K. For |P_k|, |∂P_k|, h_{P_k−p}(u) and dist(p,∂P_k) this is standard. For the centroid of the boundary use Cauchy's formula in the form
γ_d∫_{∂K}f dS = ∫_{S^{d−1}}dσ(θ)∫_{K|θ^⊥}(f(x^+)+f(x^−))dz
(f continuous, x^± the end points of the chord of K over z in the direction θ; formula (3.1) of `constructor_A.md`): for fixed θ the end points for P_k converge to those for K for almost every z, and dominated convergence applies.

*Equality.* Let K be a cone with apex p and base F in the hyperplane {⟨x−p,u⟩ = b}, first with a polytope F. The facets other than F contain p, so h = 0 on them, and h = b, ν = u on F. Every (d−2)-face G lies in F, where b−⟨x−p,u⟩ = 0, or in two facets with h_i = h_j = 0. So the right side of (3.1) is 0. Since h(1−⟨u,ν⟩) = 0 on ∂K and ϱ = 0, there is equality in (4.2) too. For general F approximate F by polytopes. ∎

## 5. Proof of Theorem 6

**Lemma 2.** |K| < r|∂K|.

*Proof.* The function δ(x) = dist(x,∂K) is concave on K with maximum r. For 0 < t < r the set K_t = {x ∈ K: δ(x) ≥ t} is a convex body with boundary {δ = t}. We have |∇δ| = 1 almost everywhere in K: δ is 1-Lipschitz, and it decreases with speed 1 from x to a nearest boundary point. So |K| = ∫_0^r|∂K_t|dt by the coarea formula. For 0 < t < r and every direction θ the projection satisfies K_t|θ^⊥+t(B∩θ^⊥) ⊂ K|θ^⊥, because K_t+tB ⊂ K. By Cauchy's formula for the surface area, |∂K_t| < |∂K|. ∎

*Upper bounds.* Let p = i. Then dist(i,∂K) = r. By Theorem 5 and Lemma 2
d⟨c(∂K)−i,u⟩ ≤ (d−1)h_{K−i}(u)+d|K|/|∂K|−r < (d−1)h_{K−i}(u)+(d−1)r ≤ (d−1)(h_{K−i}(u)+h_{K−i}(−u)) = (d−1)w_K(u),
because B(i,r) ⊂ K gives r ≤ h_{K−i}(−u). Replace u by −u to get the first inequality of Theorem 6. If c(∂K) ≠ i, take for u the direction of c(∂K)−i: |c(∂K)−i| < ((d−1)/d)w_K(u). Now use w_K(u) ≤ diam K, diam K ≤ 2R, and γ_d·diam K ≤ w̄(K) (K contains a segment of length diam K). If c(∂K) = i, the last three inequalities are trivial.
(For the Remark in Section 1: if ϱ = dist(p,∂K) ≥ |K|/|∂K|, then d|K|/|∂K|−ϱ ≤ (d−1)ϱ ≤ (d−1)h_{K−p}(−u).)

*Optimality.* Let 0 < ε < 1/2 and, with x = (t,y,z) ∈ R×R×R^{d−2},
K_ε = conv( B(0,ε²) ∪ {(1,y,z): |y| ≤ (1−ε)ε², |z| ≤ ε} )
(these are the bodies of the sheet; there is no z if d = 2). K_ε lies in the slab |y| ≤ ε² and meets each of the planes y = ±ε² in one point, (0,±ε²,0). A ball in K_ε has radius at most ε², and a ball of radius ε² in K_ε touches both planes; so 0 is the only incentre, r = ε².
Let D_ε ⊂ R^{d−1} be the projection of K_ε along the y-axis. It is the convex hull of B(0,ε²) and {1}×{|z| ≤ ε}. The part of ∂K_ε above and below the interior of D_ε consists of two graphs; the image of S under the projection to D_ε is a measure that is at least 2·(Lebesgue measure) on D_ε. Its total mass |∂K_ε| is at most the surface area of the larger convex body D_ε×[−ε²,ε²], that is 2|D_ε|+2ε²|∂D_ε|. For d ≥ 3, |∂D_ε| ≤ Cε^{d−3} and |D_ε| ≥ C^{-1}ε^{d−2} with C independent of ε; for d = 2, |D_ε| ≥ 1 and |∂D_ε| = 2. In both cases ε²|∂D_ε| ≤ C²ε|D_ε|. So the t-coordinate of c(∂K_ε) differs from the t-coordinate of the centroid of D_ε by O(ε). The substitution z → εz changes D_ε into a body that converges to the cone {0 ≤ t ≤ 1, |z| ≤ t} in R^{d−1}, whose centroid has t-coordinate (d−1)/d. So ⟨c(∂K_ε)−0,e_1⟩ → (d−1)/d. The bodies K_ε converge to a segment of length 1; so w_{K_ε}(e_1) → 1, diam K_ε → 1, R → 1/2, w̄(K_ε) → γ_d. Hence none of the four constants can be replaced by a smaller one. ∎

## 6. Numerical checks (not used in the proof)

`code_A/check_boundary_incentre.py`, output `check_boundary_incentre_output.txt`: random polytopes, d = 2, …, 5. The two sides of (3.1) agree up to rounding errors; (1.1) was never violated; a random ascent for ⟨c(∂K)−i,u⟩/w_K(u) reaches .4998, .6659, .7456, .6803 for d = 2, 3, 4, 5 and does not exceed (d−1)/d = .5, .6667, .75, .8.

## 7. Match with the question

The sheet lists under "What remains open", item (3): "The boundary centroid against the incentre or the circumcentre, …". The first of these pairs is settled by Theorem 6 for all sizes that the sheet considers. The printed sources (Croft–Falconer–Guy, Problem A25; Nazarov–Ryabogin–Yaskin 2025, concluding remarks) mention "other pairs of distinguished points and other notions of linear size", but they do not name the incentre.
*Not treated here:* the boundary centroid against the circumcentre; the Steiner point against the circumcentre; the Steiner point against the incentre for sizes other than the directional width; the centroid against the circumcentre relative to the diameter (d ≥ 3) and to the mean width. (Further results, if any, go to separate files.)

## 8. Literature and novelty

The inequality of Minkowski and Radon, (d+1)⟨c(K)−p,u⟩ ≤ d·h_{K−p}(u) with equality for cones, is classical. For the centroid of the boundary the bound of the distance to c(K) is due to Nazarov–Ryabogin–Yaskin (d = 2) and to the unrefereed preprint arXiv:2611.11635 (d ≥ 3). |K| ≤ r|∂K| is known. We searched for results on the centroid of the boundary and the incentre and found none. Theorems 5 and 6 are new as far as we can tell. The idea (the divergence theorem on ∂K for a field that points away from a point of K, that is, the first variation of the area under a dilation) is standard; for smooth K the identity (3.1) says ∫_{∂K}div_{∂K}(φ(x)(x−p))dS = ∫_{∂K}H(x)φ(x)⟨x−p,ν⟩dS with the mean curvature H (sum of the principal curvatures).

## 9. Where an auditor should attack

1. Lemma 1: the divergence of X_i (the term h_i⟨u,ν_i⟩), the sum of the two conormals, and that ⟨x,ν_i⟩+⟨x,ν_j⟩ ≥ 0 uses only p ∈ K.
2. (4.2): the sign of h(1−⟨u,ν⟩) and ∫ν dS = 0.
3. Lemma 2: strictness; the boundary of K_t.
4. The passage from polytopes to general bodies (only for the inequality (1.1); the strict inequalities of Theorem 6 come from Lemma 2 for K itself).
5. Optimality: the unique incentre of K_ε and the measure of the rim.

## 10. Proposed sheet text (LaTeX)

```latex
\begin{theorem}[boundary centroid and incentre]\label{t:bi}
Let $K\subset\R^d$, $d\ge2$, be a convex body and $u$ a unit vector.
\begin{itemize}
\item[(a)] For every $p\in K$
\[
d\,\ip{c(\partial K)-p}u\le(d-1)\,h_{K-p}(u)+d\,\frac{|K|}{|\partial K|}-\operatorname{dist}(p,\partial K),
\]
with equality if $K$ is a cone with apex $p$ and base in a plane $\ip{x-p}u=b>0$.
\item[(b)] For every incentre $i$ of $K$
\[
|\ip{c(\partial K)-i}u|<\tfrac{d-1}d\,w_K(u),\quad|c(\partial K)-i|<\tfrac{d-1}d\,\diam K,\quad|c(\partial K)-i|<\tfrac{2(d-1)}d\,R,\quad|c(\partial K)-i|<\tfrac{d-1}{d\,\gamma_d}\,\overline w(K).
\]
All four constants are sharp for every $d\ge2$.
\end{itemize}
\end{theorem}
```

*Proof on the sheet (sketch that can be printed).* Let K be a polytope, p = 0, b = h_K(u), φ(x) = b−⟨x,u⟩. On a facet with outer normal ν and ⟨x,ν⟩ = h the tangential field φ(x)(x−hν) has the divergence (d−1)b−d⟨x,u⟩+h⟨u,ν⟩. Integrate over all facets. A ridge between two facets contributes tan(θ/2)(h+h')∫φ ≥ 0, where θ is the angle between the normals. So d∫_{∂K}⟨x,u⟩dS ≤ (d−1)b|∂K|+∫_{∂K}h⟨u,ν⟩dS, and ∫h⟨u,ν⟩ = ∫h−∫h(1−⟨u,ν⟩) ≤ d|K|−dist(0,∂K)|∂K|, because ∫h = d|K|, h ≥ dist(0,∂K), ∫ν = 0. This is (a) for polytopes, and (a) follows by approximation. For p = i the last two terms in (a) are smaller than (d−1)r, because |K| < r|∂K|, and r ≤ h_{K−i}(−u). This is the first inequality in (b); the others and the sharpness follow as in Theorem `t:gi`, with the same bodies K_ε.

## Errata after the audit (22 December 2026, 11:50 PT; added when the result was recorded)

The text above is unchanged. The status is now: verified (`AUDIT.md`, Part 3). No statement was changed. F1–F3 are the required fixes in `audit_hostile_A_part3.md`.

* **F1 (credit).** Gy. v. Sz.-Nagy, *Schwerpunkt von konvexen Kurven und von konvexen Flächen*, Portugaliae Math. 8 (1949), 17–22: for d = 2, 3 the distance of c(∂K) from a supporting line or plane lies strictly between w/(2d) and (2d−1)w/(2d), w the distance of the two parallel supporting lines or planes, and this is best possible. So an inequality of the type of Minkowski and Radon for the boundary centroid was known. Theorem 5 is a different inequality.
* **F2 (known special case).** By Theorem III of the same paper c(∂K)−i = ((d+1)/d)(g−i) for a triangle and a tetrahedron. For triangles |g−i| is less than one third of the longest median (W. N. Franzsen, Forum Geom. 11 (2011), 231–236, Lemma 3). So for triangles |c(∂K)−i| < ½diam K was known.
* **F3 (proof sketch in Section 10).** The sharpness for the boundary centroid needs one more sentence: the surface measure of K_ε, projected along the y-axis, is up to a factor 1+O(ε) twice the Lebesgue measure on the projection D_ε; so ⟨c(∂K_ε),e_1⟩ and the first coordinate of the centroid of D_ε have the same limit (d−1)/d.
* **References to the sheet** (added 11:51 PT). The sheet N121 was rewritten on 22 December 2026, 11:50 PT. "Theorem `t:gi` of the sheet" is Theorem 1 of `../centroid-circumcentre/constructor_A.md`; its proof there contains the bodies K_ε (E1 on the new sheet).
