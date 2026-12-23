Curated by Paata Ivanisvili

# Hostile audit A of N069 for three points (target `skeleton-sphere-three`)

Audited file: `constructor_A.md`, md5 a56c0b9b976a8549686a8533915d2cb6 (checked before and after the audit). Read completely, every formula and every sign recomputed. Also read: `paper/sphere-skeletons/main.tex`, Sections 1–4, 8, 10 (md5 1b3e96fe8ac357b976d45b2a1213bb2e); the claims and Sections 1–4 of `targets/skeleton-sphere-pendant/constructor_A.md`; the sheet N069. Not opened: every `blind_*` file and `code_blind_A/`. Scripts and outputs: `code_audit_A/`. Audit of 22 December 2026, 01:00–02:04 PT.

## 1. Verdict
| Claim | Verdict |
|---|---|
| (3.1)–(3.3), **Lemma 1** (one-way lines), formula (3.4) | VALID |
| Lemmas 2, 3 (position of the critical points; the arc from p to q_k) | VALID |
| Lemmas 4, 5 (two invariant triangles; no other critical point in them) | VALID |
| **Theorem 1** (the descending separatrices of every saddle end at its two nearest points, one at each; no saddle connection, no loop saddle) | **VALID** |
| Lemma 6 and Section 6.2 (three saddles, three different farthest points) | VALID, given the position theorem of the paper (Theorem 8.14); a proof without it is in Section 4 below |
| **Theorem 2** (exactly the figure-eight and the theta graph) | **VALID** |
| Statements (B), (B′), Conjecture 10.1 of the paper | VALID |

**Overall: VALID. No mathematical fix.** Question 12.6 of the source is answered completely for N = 3. The problem N069 (all N ≥ 2) stays partial.

## 2. Recommendations (not needed for correctness)
- **R1.** Replace Sections 6.1–6.2 by the elementary argument of Section 4 below. (This argument is mine. Nobody else has checked it yet; it needs a second reader before it is recorded as verified.) Then Theorem 2 needs from the paper only the structure theorem (Theorem 1.4), the openness of the type (Proposition 1.6), the bound of at most five critical points and the existence of the two examples (Theorem 1.8(c)), not the long Section 8. It also gives more: the zero graph consists of the two shorter sides (one maximum) or of all three sides (two maxima).
- **R2.** A second short way: Theorem 1 says that no configuration with different distances, not on a great circle, with two maxima has a saddle connection; this is the hypothesis of Theorem 1.10(c) of the paper, whose conclusion is Theorem 2. One sentence.
- **R3.** Section 7, item 2: "the third point is reached by curves starting near the weak eigendirection" is not proved and not used; delete it or mark it as an observation.

## 3. The points I was asked to attack
**The comparison curves.** The great circle through a critical point p and a_k. With v_i = cot(½∠(p,a_i))u_i the condition for p is v_1+v_2+v_3 = 0. On this circle the two other terms of the normal component have numerators ±n·v_i, and 1−x·a_i = 2|e−Tv_i|²/((1+T²)(1+g_i²)); recomputed. The difference |e−Tv_j|²−|e−Tv_i|² = 2Te·(v_i−v_j)+T²(g_j²−g_i²) factorises because e·(v_i−v_j) = (g_j²−g_i²)/g_k, a consequence of v_i+v_j = −g_ke. So (3.4) is an identity, and the sign changes only at T = 0 and T = −2/g_k. This is special to N = 3, as the author says.

**Lemma 3.** The circle through a_i, a_j in the chart from −p is α(|z|²−1)+2b·z = 0 with α ≠ 0; inserting v_i/g_i², v_j/g_j² gives F(r) = r²−1+r(g_i²+g_j²−2)/g_k, F(2/g_k) = |v_i−v_j|²/g_k² > 0. Recomputed. The root r > 0 belongs to q_k and not to −q_k, because q_k lies at T < 0. So the arc ends strictly before the second sign change. This is the step where a failure would be most dangerous; it is correct without any assumption on the shape of the triangle.

**Lemma 4, on which side the triangle lies.** Checked for all six sides. Side (p,a_1): the flow goes to the side of a_3, and q_2 is a positive combination of a_1 and a_3. Side (p,q_2]: the flow goes to the nearer of a_1, a_3, that is a_1, a vertex of Δ_1. Third side: part of a side of 𝕋, where only the term of a_2 has a normal component. The same for Δ_2. At q_1, q_2 both inequalities are strict. Correct.

**Lemma 5.** Every critical point p̃ in 𝕋 has, arbitrarily close to it, open sets of points whose curves end at two different points of A (almost everywhere). Points near an interior critical point of Δ_i(p) all lie in Δ_i(p) and end at a_i(p) (almost everywhere). Contradiction. The argument needs that only finitely many curves converge to saddles; this holds because all critical points are nondegenerate. Correct, and it does not use the Hessian.

**The descending directions.** ϖ(φ) = −½(μ_D−μ_A)sin 2φ changes sign from + to − exactly at the descending directions; it does so inside the angle of Δ_1(s) at s, and the opposite direction lies in the angle of Δ_2(s). The derivative of (3.4) at T = 0 is (n·v_i)(g_j²−g_i²)/g_k ≠ 0, so the inequalities at the two sides are strict. Correct.

**Degenerate cases.**
| Case | Where it matters | Covered? |
|---|---|---|
| two equal distances | "No ties"; without the hypothesis Theorem 1 is false: see after the table | excluded in Theorem 1; probability zero. If such a configuration is Morse–Smale, Theorem 2 holds for it, because the type is constant near it |
| points on a great circle | linear independence (κ ≠ 0, α ≠ 0, the u_k not parallel) | the same |
| points near a great circle, nearly colliding points | nowhere: the proof has no constants and no compactness argument, every inequality is strict for each configuration | yes |
| a degenerate critical point | Lemma 5, (†) | excluded; probability zero (Proposition 1.5 of the paper) |
| p = −a_k | then the two other points are symmetric to p and a_k has equal distances to them | excluded by the hypothesis; for p ∈ 𝕋 also by convexity |

*Isosceles triangles.* The author's Remark in Section 5 (not used in the proof) is right, and more is true: if the base is shorter than the legs, all critical points are nondegenerate, the points are not on a great circle and there is one maximum, then there is always a saddle connection. Indeed the zero graph of the nearby generic triangles consists of the two shorter sides (Section 4), so it changes when the longer leg becomes the shorter one, while near a Morse–Smale configuration it is constant. So the hypothesis "different distances" cannot be dropped, and the exceptional set is a real wall between two labelled figure-eights. In 399 random isosceles triangles a connection occurred in all 201 with a short base and one maximum, and in no other.

**"Exactly".** (i) Almost every configuration satisfies the hypotheses of Theorem 1, so it is Morse–Smale with a loopless zero graph. (ii) One maximum: two loops at one vertex; there is one such map on the sphere. (iii) Two maxima: the zero graph is a triangle, the skeleton its dual. (iv) Both occur on nonempty open sets (Theorem 1.8(c)). (v) Every Morse–Smale configuration, also one with equal distances or on a great circle, has one of the two types, since the type is locally constant and generic configurations are dense. (vi) For configurations that are not Morse–Smale the skeleton is not defined in the sense of the paper; they form a null set and the question does not ask for them. So the answer is complete.

## 4. An independent elementary proof of Theorem 2 from Theorem 1 (auditor)
Let the three distances be different and all critical points nondegenerate. For a critical point p let x_i = g_i² = cot²(½∠(p,a_i)), G = x_1+x_2+x_3, y_i = x_i−G/3. No x_i is 0 (see the table above).

(1) *Sides.* In the chart from −p the point a_i is v_i/g_i², and |v_i/g_i²−v_j/g_j²| = |v_i−v_j|/(g_ig_j). With |v_i−v_j|² = 2x_i+2x_j−x_k = 2G−3x_k,
 |a_i−a_j|² = 4(2G−3x_k)/((1+x_i)(1+x_j)) = 4ψ(x_k)/Π_l(1+x_l), ψ(x) = (2G−3x)(1+x).
(2) *Hessian.* v_i·v_j = ½(x_k−x_i−x_j) gives |W|² = 2Σ_{i<j}(x_i−x_j)² = 6Σy_i². So p is a local maximum iff Σy_i² < 3/2.
(3) *At a local maximum the farthest point is the vertex opposite to the longest side.* As Σy_i = 0, y_k² ≤ ⅔Σy_i² < 1. By (1), the squares of the sides opposite to a_i and a_j differ by a positive multiple of ψ(x_i)−ψ(x_j) = (x_i−x_j)(2G−3−3x_i−3x_j) = 3(x_i−x_j)(y_k−1). So the side opposite to a_i is the longer one iff x_i < x_j, i.e. iff a_i is farther from p.
(4) *Bisectors.* On the great circle |x−a_i| = |x−a_j| the terms of a_i and a_j in (a_i−a_j)·X cancel, and (a_i−a_j)·X(x) = ½(a_i−a_j)·a_k/(1−x·a_k). So the flow crosses it towards the one of a_i, a_j that is nearer to a_k. The three bisectors are different great circles through two antipodal points and carry no critical point; they bound the three lunes Λ_k = {a_k is the farthest point}.
(5) *Index count.* Let a_1 be opposite to the longest side and |a_1−a_2| < |a_1−a_3| < |a_2−a_3|. By (4) X points into Λ_3 on ∂Λ_3 and out of Λ_1 on ∂Λ_1. Λ_3 contains a_1 and a_2, Λ_2 contains a_3, Λ_1 none of them. By the Poincaré–Hopf theorem the numbers M_k, S_k of maxima and saddles in Λ_k satisfy 2+M_3−S_3 = 1, M_1−S_1 = 1, and, as the total is 3+M−S = 2, 1+M_2−S_2 = 0. By (3) all maxima lie in Λ_1. So S_2 = S_3 = 1 and S_1 = M−1.
(6) *Conclusion.* A saddle in Λ_k joins the two points different from a_k (Theorem 1). There are at most five critical points, because they are fixed points of a rational map of degree 4; with S = M+1 this gives M ≤ 2. If M = 1, the zero graph is the path a_2a_1a_3 formed by the two shorter sides, and the skeleton is the figure-eight. If M = 2, it is the triangle, and the skeleton is the theta graph. ∎

This agrees with Section 6.2 and with Corollary 8.17 of the paper (there the vertex opposite to the longest side is a_3).

## 5. Relation to the other results on three points
- *Does the proof need `skeleton-sphere-pendant`?* No. Theorem 1 excludes loop saddles directly, and an edge of the skeleton is an isthmus iff its saddle is a loop saddle. So for N = 3 Theorem 1 contains Corollary 4 there (no pendant edge, no isthmus) up to a null set, and by openness for all Morse–Smale configurations. For N ≥ 4 the pendant theorem is independent of the present result and is not implied by it.
- *Consistency.* The pendant theorem leaves the figure-eight, the theta graph and the digon with a loop; the present result removes the last one. The paper excludes the dumbbell and leaves (3), (5), (6) open; its Proposition 8.23 (parts of the boundary) and its simulations (theta for all of more than 8000 parameters with two maxima) agree with Theorem 2. In Proposition 8.23(c) the alternative "map (5)" does not occur.

## 6. Numerics (evidence only)
Own programs. Critical points: roots of a polynomial of degree 5. Both descending separatrices of every saddle: adaptive method of order 8, relative tolerance 10^{−11}. Tested for every triple: Lemma 1 (sign and formula (3.4)), Lemmas 2 and 3, Theorem 1, Theorem 2, and the statements (1)–(3), (5) of Section 4.

*Run with 40 digits for the algebra* (80 digits for nearly colliding points; `three_check_mp.py`, `.log`, `three_check_mp80.log`), 800 triples per family; the last column counts violations of any tested statement. (With 40 digits 187 of the 1600 nearly colliding triples had given no conclusion, because the roots of the polynomial cluster; with 80 digits all of them did. The table has the 80-digit numbers for these two families.)
| Family | saddles | one / two maxima | violations |
|---|---|---|---|
| uniform | 1636 | 764 / 36 | 0 |
| within 10^{−6}–10^{−1} of a great circle | 1689 | 711 / 89 | 0 |
| two points at distance 10^{−4}–10^{−1} | 1600 | 800 / 0 | 0 |
| three points within 10^{−3}–0.3 | 1600 | 800 / 0 | 0 |
| two distances that differ by 10^{−8}–10^{−2} | 1689 | 711 / 89 | 0 |
| nearly equilateral | 2074 | 326 / 474 | 0 |
| a pair within 10^{−5}–10^{−1} of antipodal | 1600 | 800 / 0 | 0 |

*Runs in double precision* (`three_check.py`). A first run with 8800 triples, among them 3200 uniform ones with 6531 saddles and 131 with two maxima (4.1 %; the paper has 4.2 %), gave no violation of Theorem 1 or Theorem 2 (181 nearly colliding triples without a conclusion). Its log was overwritten; `three_check.log` belongs to a smaller run of the corrected program: 1100 triples, 2276 saddles, no violation of any tested statement, 22 nearly colliding triples without a conclusion.

*A false alarm, for the record.* In the first run the program reported 42 violations of Lemma 3 and 82 wrong signs for two nearly colliding points. They were rounding errors of my program: there the opposite side passes the saddle at a distance of about 10^{−9}, and arccos(q_k·p) returns 0. With 40 digits Lemma 3 holds in all 2376 tests of a separate sample of this kind, while the arccos formula fails in 74 of them. The program now uses the chord.

*Symbolic check* (`identities.py`, `.log`): the factorisation in Lemma 1, F(2/g_k) in Lemma 3 and the identities (1)–(3) of Section 4 hold exactly.

## 7. Novelty and credit
Three web searches and four queries of the DOI registry on 22 December 2026 (skeleton or basins of three points on the sphere; Weinstein skeleton of a section of O(3); stagnation points of three vortices): no determination of the skeletons for three points. Kidambi's thesis (1999) counts the critical points (his Proposition 4.3) and studies streamlines, which are the level lines of U, not the gradient lines. Tyurin (Izv. Math. 87 (2023), Section 4) states that the skeleton of a generic section of O(3) has two vertices and three edges; by Theorem 2 this is true exactly for the configurations with two maxima. New as far as I can tell: Lemma 1, Theorem 1, Theorem 2.

## 8. Accepted wording for the sheet
"For N = 3 exactly two skeletons are realized with positive probability: the figure-eight (when V has one local maximum) and the theta graph (when it has two); this is also the list for all Morse–Smale configurations of three points. If the three mutual distances are different, the points do not lie on a great circle and all critical points are nondegenerate, then the two descending separatrices of every saddle end at the two points nearest to it, one at each. In particular there is no saddle connection." Status of N069: **partial** (complete for N ≤ 3; open for N ≥ 4). The proof sketch in Section 11 of the file (proposed sheet text) is correct. *Optional, only after a second reader has checked Section 4:* "The zero graph consists of the two shorter sides of the triangle if there is one maximum, and of all three sides if there are two."
