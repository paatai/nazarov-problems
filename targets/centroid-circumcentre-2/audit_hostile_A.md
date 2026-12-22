Curated by Paata Ivanisvili

# Hostile audit of `constructor_A.md` (N121, second target: Steiner point, centroid, boundary centroid)

22 December 2026, 05:33–06:00 PT. Audited: `constructor_A.md`, md5 17c78dd0124f68d3f95adb0a30f3fb93. Read before: the paper `centers-mean-width` (Sections 1–3, 6–9), sheet N121, `blind_statements_A.md`. No other `blind_*` file was opened. My programs were written from the text before I opened `code_A/`.

## 1. Verdict

| Claim | Verdict |
|---|---|
| Lemma 1 (Cauchy's formula, shears) | VALID |
| Lemma 2 (one shadow, nondecreasing width) | VALID |
| Theorem 1', d ≥ 2 | VALID |
| **Theorem 1**: \|⟨s(K)−c(∂K),u⟩\| < ((2d−3)/(2d−2))·w_K(u), d ≥ 3, optimal | **VALID** |
| "Problem 6.4 of the paper has a positive answer" | VALID |
| Lemma 3, Lemma 4 (one-dimensional inequalities) | VALID |
| **Theorem 2**: \|⟨c(∂K)−c(K),u⟩\| ≤ D_d·w_K(u), d ≥ 2 | **VALID**, complete, does not use the preprint |
| **Theorem 3**: diameter and mean width, both constants optimal, d ≥ 2 | **VALID**, unconditional |

No fatal, major or minor error in a proof. One citation has to be changed (R1), and I ask for three changes in the proposed sheet text (R2–R4, Section 5). Novelty: Theorem 1 is new for d ≥ 3 as far as I can tell; Theorem 2 is known (unrefereed preprint), with the same route; the credit in Section 10 of the text is correct.

## 2. Theorem 1, line by line

n = d−1. "Normalized" means that the first coordinate of K has the range [0,1].

* **Lemma 1.** (3.1) is the area formula for the projection of ∂K to θ^⊥; almost every line that meets K meets ∂K in exactly two points, and the part of ∂K with ⟨ν,θ⟩ = 0 does not count. The shear (t,y) ↦ (t,y−tθ'/θ_1) sends θ to θ_1e_1, keeps heights, and its action on the lines parallel to θ is linear with a constant Jacobian. So (a) holds with positive weights, and (b) has the weights |P_θK|. No smoothness of K is used.
* **Lemma 2.** I checked every step, also in the degenerate cases.
 – W = w(1) > 0, because w is concave, nondecreasing and positive somewhere. Reflection ω ↦ −ω: if the concave function ϱ is not nondecreasing, then λ = ϱ−w is strictly decreasing near 1, so on [0,1]. Correct.
 – (4.1): (t−t_0)/(1−t_0) ≤ t for t ≥ t_0, and ϱ(t) ≤ ϱ(t_0) ≤ m_0+W for t < t_0. Correct; h_1(y) = t implies y ∈ K_t.
 – P_2 has interior points if κ > 0, and ⟨·,ω⟩ has on P_2 exactly the range [m_0+W, m_0+W+κ]. So the inequality of Minkowski and Radon applies with the constant 1/(n+1). For κ = 0 the set P_2 is null.
 – (4.3), (4.4): in the coordinates y = z+uc, u = ⟨y,ω⟩/W, dy = W dz du. The fibres of P_1 have length ≤ 1. The fibre of (1−t)P+t[a',a] over (1−t)z+tπ(a) is the sum of an interval of length (1−t)p(z) and one of length t. The integrals 1/(n+1) and 1/(n(n+1)) are right, also for n = 1.
 – Sum: |P|/(n+1)+(|P_1|+n|P_2|)/(n(n+1)) ≥ |P|/n. Correct.
 *Apart from the classical inequality of Minkowski and Radon, no Brunn–Minkowski inequality and no mixed volume is used*; the only volume estimate is the exact fibre formula before (4.4). Equality holds for conv({0}×P ∪ {1}×[a',a]) if P is a cylinder in the direction of a−a' and [a',a] lies over P.
* **The step to all shears.** The sections of K^a are translates of those of K, so Lemma 2 applies to every K^a with the same ω. This is the point where support functions in place of widths would fail; the text uses widths.
* **The number T.** The set of admissible T is closed, so the smallest one exists. It is the supremum of the peak times of the paper (`centers-mean-width`, Section 1.4). For T > 0 the limit argument gives one ω with a width that is nondecreasing on [0,T]: a concave function that is not nonincreasing on [T−1/j,1] is increasing up to a point > T−1/j; the limit j → ∞ needs only the continuity of ω ↦ w_{K_t}(ω) for fixed t and the continuity in t at T. Correct.
* **The cut at the height T.** ∂K ∩ {x_1 = T} is a null set for 0 < T < 1; over every interior point of K_T there is a point of ∂K with a height > T. So the comparison with β = T/(2n) ≤ T is right. (The same as Lemma 6.1 of the paper.)
* **⟨s(K),e_1⟩ ≤ (1+T)/2.** Correct. The unique maximizer is used in the last step: if H⁺ is nonincreasing on [T,1], a maximizer > T would not be unique.
* **Theorem 1.** 1/2+T(d−2)/(2(d−1)) ≤ (2d−3)/(2d−2). Strictness: equality needs T = 1 and ⟨s(K),e_1⟩ = 1, which is impossible. The reflection x_1 ↦ 1−x_1 gives the other sign.
* **Optimality.** For V_N the areas, divided by the area of the base, tend to 1 (base), 1 (lateral part), 0 (two facets, √(1+N⁴)/((d−1)N³)), and the first moment to 1/(d−1). The set |θ_z| ≤ (N+1)/N² has measure → 0. So the difference tends to 1−1/(2(d−1)). Correct for every d ≥ 3.
* **Problem 6.4** asks for ⟨c(∂K),e_1⟩ ≥ 1/(2(d−1)) if T(K) = 1. This is Theorem 1' with T = 1. The last sentence of Theorem 1' is stronger: it needs only one nondecreasing width (for a cylinder T = 0).
* **d = 2.** Theorem 1' gives ⟨c(∂K),e_1⟩ ≥ T/2, so the constant 1/2 of the paper. For d = 2 equality in the last sentence occurs (rectangles). Theorem 1 is claimed only for d ≥ 3; this is right.

## 3. Theorems 2 and 3, line by line

* **Facts (F1), (F2), Lemma 3.** (a) 6 sinh λ ≤ λ(e^λ+5): I recomputed the series, coefficients 1/(2j−1)! and (2j−5)/(2j+1)!; only λ³ and λ⁵ are negative, and the two quadratic polynomials have negative discriminants. (b) The comparison with e^{−t/e} and with ce^{κs} is right; 1/9 > 1/12. (c) Chebyshev's inequality for s/u_p(s), which is nondecreasing for all three types. Correct.
* **Lemma 4.** The covariance identity, the equivalence of (5.1) with 𝒲(g) ≤ 𝒲(g_A), and the convexity of 𝒲 are right. Reduction to a zero: g ≤ g_A, θ = min g/g_A. The mixtures ν_1, ν_2 have mass 1 because ĝ is continuous at 0 and 1 (σĝ'(σ) → 0). The formula for F is right. Φ_1(1) ≥ 0: E g_ς = ϱ([0,ς])(1−e_1) ≤ 1−e_1, and e_2−e_1 ≤ D by (F1) on [0,ς]. The minimum over the square is at a corner because the lower bound is affine in k and in k'. Cases 1–4: recomputed; in Case 3 the lower bound is D(ē−f)−fē/2 ≥ f(ē/2−f) ≥ 0. Correct.
* **Section 6.** The functions f⁺1_{int P}−f⁻1_P are lower semicontinuous and equal f1_P almost everywhere. p ≠ q, since f_1 > 0 means m < α'−D and f_2 > 0 needs m > α'. [p,q] ∩ P is nondegenerate with relative interior in int P. The inequality E(Lm)−E L·E m > D·E L contradicts Lemma 4. Correct. Polytopes are used only to have h_1, h_2 continuous up to the boundary of the shadow; both centroids are continuous in K, so "≤" passes to the limit. (No strict inequality is claimed in Theorem 2.)
* **Theorem 3.** w̄(K) > γ_d·diam K is strict because K has interior points. The bodies K_ε have I_2/I_1 and, in the limit, I_1/I_0. Correct, also for d = 2.
* **Side remarks.** Section 8, items 2 and 3: I re-derived the decomposition of N and the identity for critical centres; both are right. The numerical statements in Section 8, item 1 and 2, were not checked and are not used. Section 9: the lower bound (d−1)/d for the boundary centroid and the incentre is right (for the thin bodies of the first target the surface measure is concentrated on two facets with the density t^{d−2}).

## 4. Attacks (own programs, floating point; no attack was successful)

| Attack | Result |
|---|---|
| Lemma 2, n = 1,…,4: 3800 random polytopes, cut at the last peak of a width; local search | n∫(h_1+h_2)/\|P\| ≥ 1 always; n = 1: minimum 1.000000 |
| Lemma 2 near equality, n = 1,…,4: extremal wedges and small perturbations | wedges: 1 up to 10⁻⁹; perturbed: ≥ 1 |
| 2(d−1)⟨c(∂K),e_1⟩ ≥ 1, d = 2,…,5: random, local search; wedges with N up to 10⁶, exact formulas, 60 digits (`wedge_exact.py`) | always > 1 for d ≥ 3; wedges: 1.0000010 (d = 3), 1.0000008 (d = 4) for N = 10⁶ |
| 2(d−1)⟨c(∂K),e_1⟩/T ≥ 1 for bodies with T < 1 (wedge up to the height T, one point at the height 1), d = 3, 4, local search | minimum 1.0196 and 1.0230 |
| ⟨s−c(∂K),e_1⟩ < 3/4, d = 3 (exact Steiner points from the angles of the faces): random polytopes, V_N, local search | largest value 0.7489 |
| (6.1) and Theorem 2, d = 2, 3, 4 | largest \|⟨c(∂K)−c(K),e_1⟩\| after local search: 0.1666666, 0.1835034, 0.1892939; D_d = 0.1666667, 0.1835034, 0.1893457. Largest value for one shadow: 0.1665, 0.1730, 0.1420 |
| Lemma 3; the function F; (5.2) in all four cases (60000 samples, local search) | no negative value |
| Lemma 4, local search near equality (thin L), d = 2, 3, 4, 8, 22 | \|Cov(L,m)\|/E L−D_d ≤ −3·10⁻⁷ |

Two false alarms, both explained. (1) For d = 4, N = 1000 the convex hull program gave 0.99951 in place of 1.00083: rounding at the scale N³ = 10⁹; the exact formula decides. (2) A first run for Lemma 4 gave small positive values because the condition h_1 ≤ h_2 was tested only at interior quadrature nodes; with the condition tested at all break points they disappear.

`code_A/check_boundary_lemma.py` and `check_two_centroids.py` were read and run again: no violation (minimum 1.194 and 1.281; maximum 0.1665 < 0.1835).

## 5. Required fixes

* **R1 (citation, Section 6).** L. Lovász and M. Simonovits, Lemma 2.5, is printed with "*upper* semi-continuous". This is a slip in that paper; the corrigendum is in R. Kannan, L. Lovász, M. Simonovits, *Isoperimetric problems for convex bodies and a localization lemma*, Discrete Comput. Geom. 13 (1995), 541–559, Section 2, where Lemma 2.1 has the statement that is used here (lower semicontinuous functions, strict inequalities). Cite Lemma 2.1 of the 1995 paper.
* **R2 (sheet text, credit).** Say that our proof of the bound by the diameter follows the same route as the preprint, and that it was written before the text of the preprint was read. Do not write "the project has checked this proof".
* **R3 (sheet text, extremal bodies).** "thin wedges" is not clear: give the bodies V_N = {(t,y,z) ∈ ℝ×ℝ^{d−2}×ℝ: 0 ≤ t ≤ 1, |y| ≤ N(1−t), |z| ≤ N³+N²t}, N → ∞.
* **R4 (sheet text, T).** State also the refined form with T, because it is what answers the old "missing lemma".

R1 can go into a short errata section. No statement changes.

## 6. Literature and novelty

*Sources read.* S. Myroshnychenko, D. Ryabogin, K. Tatarko, V. Yaskin, arXiv:2611.11635v1 (8 November 2026, still version 1 on 22 December): complete. Theorem 1.1, Proposition 2.1, Proposition 5.5 and Lemma 5.3 are as described in Section 10 of the text. I also checked the proof of the preprint line by line (its Sections 3, 5, 6): correct. So Theorem 2 has two complete proofs. It does not mention the Steiner point or the mean width. Its Section 6 uses Corollary 2.4 of the 1995 paper of Kannan, Lovász and Simonovits. S. Myroshnychenko, K. Tatarko, V. Yaskin, Math. Ann. 390 (2024), Theorem 1: the constants D_d.

*Searches, 22 December 2026, 05:45–05:50 PT.* arXiv (seven searches by abstract), zbMATH (eight), Hexagon (two, no hits), Crossref (one), web (four), works that cite R. Schneider, *Krümmungsschwerpunkte konvexer Körper* I (Abh. Math. Sem. Univ. Hamburg 37 (1972), 112–132), 47 titles. (OpenAlex was not available.) I found no inequality between the Steiner point and the boundary centroid, except in this project. I did not see the text of the two papers of Schneider from 1972 on curvature centroids; the Steiner point and the boundary centroid are the first and the last of these points. By the bodies V_N the Steiner point can be arbitrarily close to a supporting hyperplane, relative to the width, so a bound of the type of Minkowski and Radon does not exist for it.

**Novelty verdict.** Theorem 1 for d ≥ 3, Lemma 2 and the bound ⟨c(∂K),e_1⟩ ≥ T/(2(d−1)): new as far as I can tell. (Known before from the paper of this project: the lower bound for the constant, ⟨s(K),e_1⟩ ≤ (1+T)/2, and d = 2.) Theorem 2: known, the proof has the same route. Theorem 3: the diameter is known; the bound by the mean width for d ≥ 3 follows from it at once and is now unconditional.

## 7. Wording that I accept for the sheet

```latex
\begin{theorem}[Steiner point and boundary centroid]
Let $d\ge3$. For every convex body $K\subset\R^d$ and every unit vector $u$,
\[
|\ip{s(K)-c(\partial K)}u|<\tfrac{2d-3}{2d-2}\,w_K(u),
\]
and the constant is sharp for every $d\ge3$. More precisely, let $\{\ip xu:x\in K\}=[0,1]$, and let $T\in[0,1]$ be the smallest number such that all widths of the
sections $K\cap\{\ip xu=t\}$ in directions orthogonal to $u$ are nonincreasing functions of $t\in[T,1]$. Then $\ip{s(K)}u\le\frac{1+T}2$ and $\ip{c(\partial K)}u\ge\frac T{2(d-1)}$.
\end{theorem}

\begin{theorem}[centroid and boundary centroid]
Let $d\ge2$. For every convex body $K\subset\R^d$, $|c(\partial K)-c(K)|\le D_d\diam K$ and $|c(\partial K)-c(K)|<\frac{D_d}{\gamma_d}\,\overline w(K)$. Both constants are sharp.
\end{theorem}
\noindent The first inequality is Theorem 1.1 of \cite{MRTY26} (an unrefereed preprint) for $d\ge3$ and is due to \cite{NRY25} for $d=2$. We have a complete proof; it was written
before we read the preprint and follows the same route. So the second inequality does not depend on the preprint any more.
```

For d = 2 the formula (2d−3)/(2d−2) gives 1/2, which is the known sharp constant in the plane (older result, also strict); so the sheet can state one theorem for all d ≥ 2. The status of N121 stays *partial*.

## 8. Places that change when the result is recorded

* Sheet N121: head ("upper bound conditional for d ≥ 3"), the older results on the pair (Steiner point, boundary centroid) and on the mean width, "What remains open", item (4).
* *A correction on the sheet and in the index entry.* The sentence "For bodies of revolution the sharp constant is 1/2 in every dimension" stands in the item on the *boundary* centroid. The paper (Theorem 1.3) and the older target (Proposition B4) prove it for the Steiner point and the *centroid*; for the boundary centroid the paper asks the question (Section 9, item 4). Move the sentence, or see Section 9 (b) below.
* `paper/centers-mean-width/main.tex`: abstract; Theorem 1.2 (ii)–(iv) and the paragraph after it; Theorem 1.4 (ii) and the remarks on (H_d); the last lines of Section 1.6; Section 6.3 (Problem 6.4, Proposition 6.5, Remark 6.6); Proposition 7.4 (a), (b); Section 9, items 1 and 2.

## 9. Two remarks of the auditor (not in the text, no second reader)

(a) *The exact range of the boundary centroid.* Lemma 1 also gives w_K(u)/(2d) ≤ ⟨c(∂K),u⟩−min_K⟨x,u⟩ ≤ (1−1/(2d))w_K(u). Indeed h_1 ≥ 0, and {h_2 ≥ t} ⊃ (1−t)P+ty_1 if h_2(y_1) = 1, so ∫_Ph_2 ≥ |P|/d, and Lemma 1 (a) applies with β = 1/(2d). Flat cones {|y| ≤ N(1−t)}, N → ∞, show that 1/(2d) is sharp. This may be known.

(b) *Bodies of revolution.* For the Steiner point and the boundary centroid of a body of revolution the sharp constant is 1/2 in every dimension, for every direction. Let K = {|y| ≤ r(t), 0 ≤ t ≤ 1}, r concave, n = d−1, and let r first be nondecreasing. With √(1+r'²) = r'+χ, χ is nondecreasing, because r' is nonincreasing and a ↦ √(1+a²)−a decreases. If κ is the volume of the unit ball of ℝ^n, then
 κ^{−1}∫_{∂K}(x_1−½)dS = ½(r(1)^n−r(0)^n)+n∫_0^1(t−½)r^{n−1}r'dt+n∫_0^1(t−½)r^{n−1}χdt ≥ ½(r(1)^n−r(0)^n)+½(r(1)^n+r(0)^n)−∫_0^1r^ndt ≥ 0.
So ⟨c(∂K),e_1⟩ ≥ ½; by the cut at the height T it is ≥ T/2 for every r. With ⟨s(K),e_1⟩ ≤ (1+T)/2 (strict for T > 0; for T = 0 use ⟨c(∂K),e_1⟩ > 0) the difference is < ½. Both points lie on the axis and [0,e_1] ⊂ K, so w_K(u) ≥ |u_1|, and the bound holds for every u. The truncated cones r = N²+Nt show that ½ is sharp. This answers the first question of item 4 in Section 9 of the paper. (`revolution.py`: 30000 random profiles, n ≤ 6, no violation of ⟨c(∂K),e_1⟩ ≥ T/2.)

## 10. Files

`code_audit_A/`: `polytope_tests.py`, `near_equality.py`, `needle_tests.py`, `lemma4_search.py`, `wedge_exact.py`, `margin.py`, `revolution.py` and their outputs (`.txt`).
