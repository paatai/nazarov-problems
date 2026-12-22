Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A_part3.md` (N121: the boundary centroid and the incentre)

22 December 2026. FINAL, 09:32 PT (work from 09:26 PT). Audited file: md5 d3e017cb1c3247acf54d0c52caf0a259. `blind_statements_A_part3.md` (statements only) was opened; no other `blind_*` file of part 3.

## Verdicts

| Claim | Verdict |
|---|---|
| Theorem 5 (inequality (1.1) for every p ∈ K; equality for cones) | **VALID** |
| Theorem 6 (four strict bounds for every incentre) | **VALID** |
| Theorem 6, optimality of the four constants, every d ≥ 2 | **VALID** |
| Lemma 1 (identity (3.1)), Lemma 2 (\|K\| < r\|∂K\|), Remark in Section 1 | **VALID** |
| Novelty | Theorem 6: new as far as we can tell, except for triangles (F2). Theorem 5: new in this form as far as we can tell, but the first sharp inequality of this type is of 1949 and must be cited (F1) |

No error in a statement or proof. Required: two citations (F1, F2) and one sentence in the proposed proof for the sheet (F3).

## 1. The proof, line by line

- **Lemma 1.** The field φ(x)(x−h_iν_i) is tangent to F_i, and its divergence is (d−1)φ−⟨u,x−h_iν_i⟩, because ∇φ along the facet is the projection of −u and x−h_iν_i is tangent. The conormals: η_{i,G} lies in span(ν_i,ν_j), is orthogonal to ν_i, and ⟨η_{i,G},ν_j⟩ > 0; so η_{i,G}+η_{j,G} = tan(θ/2)(ν_i+ν_j), 0 < θ < π. The sign needs only h_i, h_j ≥ 0, that is, p ∈ K, and φ ≥ 0 on K. For d = 2 the facets are segments, the ridges are the vertices, and the divergence theorem is the fundamental theorem of calculus; nothing changes.
- **Theorem 5.** (4.2) uses h ≥ dist(p,∂K), 1−⟨u,ν⟩ ≥ 0, ∫ν dS = 0 and ∫h dS = d|K|: all correct for p ∈ K, also for p ∈ ∂K. *No smoothness:* the limit from polytopes P_k ⊃ K is taken in (1.1) only. All five terms converge; for c(∂P_k) the argument by chords is complete (for z in the interior of the projection the end points converge, for z outside its closure they disappear, and the boundary is a null set).
- **Equality for cones.** Lateral facets have h = 0, on the base φ = 0 on the relevant ridges, h = b and ν = u; so both inequalities are equalities. Skew cones and cones over any convex base are included. Only "equality for cones" is claimed, not "only for cones".
- **Lemma 2.** ∂{δ ≥ t} = {δ = t} for t < r since δ is concave; |∇δ| = 1 almost everywhere; the projections of K_t are strictly smaller than those of K in every direction. So the inequality is strict for every convex body.
- **Theorem 6.** With p = i the last two terms of (1.1) are d|K|/|∂K|−r < (d−1)r ≤ (d−1)h_{K−i}(−u). Used are only B(i,r) ⊂ K and the maximality of r. So *uniqueness of the incentre is not needed*, and the strictness comes from Lemma 2 for K itself, not from a limit. The step to the other sizes is right: w_K(u) ≤ diam K ≤ 2R and γ_d·diam K ≤ w̄(K).
- **Optimality.** K_ε touches y = ±ε² in one point each because (1−ε)ε² < ε²; so 0 is the only incentre and r = ε². The image of S on D_ε is at least twice the Lebesgue measure and has at most the mass 2|D_ε|+2ε²|∂D_ε| (monotonicity of the surface area), with ε²|∂D_ε| = O(ε)|D_ε|; for d = 2, D_ε is a segment and |∂D_ε| = 2. After z → εz, D_ε tends to the cone {0 ≤ t ≤ 1, |z| ≤ t} ⊂ R^{d−1} with the centroid at t = (d−1)/d (for d = 2 the segment [0,1], ½). The bodies tend to a unit segment, so all four quotients tend to the constants.
- **Remark in Section 1** and the formula for smooth K in Section 8: correct.

## 2. Numerical tests (`code_audit_A/check_part3.py`, own program, evidence only)

| Test | Result |
|---|---|
| (1.1), 14 500 random polytopes, d = 2, 3, 4, p a vertex, an interior and a boundary point | never violated |
| cones, 200 random ones for each d, also skew | equality up to 10⁻¹³ |
| \|K\| < r\|∂K\| and Theorem 6 for the same polytopes | never violated |
| 3500 prisms, truncated cones and long boxes with many incentres, the worst incentre taken | largest quotient 0.450, 0.499, 0.494 (bounds 0.5, 0.667, 0.75) |
| K_ε, ε = 0.0125 | 0.4999, 0.6596, 0.7437; incentre 0, r = ε² |
| simplices, d = 2, …, 5 | c(∂K)−i = ((d+1)/d)(g−i), g the centroid (see F2) |

## 3. Required fixes

- **F1 (credit, Section 8 and the sheet).** Gy. v. Sz.-Nagy, *Schwerpunkt von konvexen Kurven und von konvexen Flächen*, Portugaliae Math. 8 (1949), 17–22 (read by me in the free scan of the journal). Theorems I and II: for d = 2 and d = 3 the distance of c(∂K) from a supporting line or plane lies strictly between w/(2d) and (2d−1)w/(2d), w the distance of the two parallel supporting lines or planes, and this is best possible (flat cones). He says that the proof extends easily to simplices of every dimension and probably without great difficulty to all convex bodies. So an inequality of the type of Minkowski and Radon for the boundary centroid is not new. Theorem 5 is a different inequality: it has an arbitrary p ∈ K, the terms |K|/|∂K| and dist(p,∂K), and equality for all cones. Neither implies the other directly (for a long rectangle and p on the lower side, (1.1) gives only the trivial bound w).
  *Also for the recorder:* the remark (a) in Section 9 of `audit_hostile_A.md` (the same bounds for every d) is Sz.-Nagy's theorem for d = 2, 3.
- **F2 (known special case).** The same paper (Theorem III) shows that for a triangle and a tetrahedron c(∂K) is the incentre of the simplex whose vertices are the centroids of the facets. Hence c(∂K)−i = ((d+1)/d)(g−i). For triangles it is known that |g−i| is less than one third of the longest median (W. N. Franzsen, Forum Geom. 11 (2011), 231–236, Lemma 3; quoted from the search result, the file was not accessible today). So for triangles the bound |c(∂K)−i| < ½·diam K is known. One sentence is enough.
- **F3 (sheet proof).** "The sharpness follows as in Theorem `t:gi`" is too short, since here the surface measure is needed. Add: the surface measure of K_ε, projected along the y-axis, is up to a factor 1+O(ε) twice the Lebesgue measure on the projection D_ε, so ⟨c(∂K_ε),e_1⟩ and the first coordinate of the centroid of D_ε have the same limit (d−1)/d.

## 4. Novelty

Searched: web ("boundary centroid", "perimeter centroid", "Spieker center", "incenter", "surface area centroid" with "convex body"), the reference lists of arXiv:2611.11635 and of R. Schneider, *Krümmungsschwerpunkte konvexer Körper I* (1972), the source papers. arXiv:2611.11635 and arXiv:2305.15646 do not mention the incentre. Not accessible: Schneider 1972 (I, II) and R. C. Bose, S. N. Roy, Bull. Calcutta Math. Soc. 27 (1935), 79–86 (on the perimeter centroid); their titles and the citing works give no hint of the incentre.
The match with the question is fair: item (3) of "What remains open" on the sheet, first pair, settled for the four sizes that the sheet considers. N121 stays partial.

## 5. Wording accepted for the sheet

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

*After it:* "As far as we know this is new, except for triangles in (b) (relative to the diameter). A sharp inequality of the type of Minkowski and Radon for the boundary centroid was proved by Sz.-Nagy \cite{SzN49} in 1949 for $d=2,3$: its distances from two parallel supporting planes have a ratio less than $2d-1$."

The proof sketch in Section 10 of the audited file is correct with the addition F3. "What remains open", item (3), then begins with "The boundary centroid against the circumcentre".
