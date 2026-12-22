Curated by Paata Ivanisvili

# Hostile audit A: the centroid and the circumcentre relative to the diameter, d = 3

Target: `constructor_A.md` (md5 bdc951b2437c5c40af7e0ec666cbd58f), `constructor_A_supplement.md` (md5 a7c5285c479d9e9c70d32c9dacd022ee), `code_A/`. 22 December 2026, started 13:34 PT. No blind file was opened.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1: \|g−o\| < (c_3/2)·diam K for every convex body K ⊂ R³, and c_3/2 = 0.29854… is sharp | **VALID WITH FIXES** (F1, F2 below; both minor), computer-assisted |
| Lemma A (nearly antipodal contact points) | **VALID**; b ≤ 0.01 checked by hand, 0.01 ≤ b ≤ 0.15 confirmed by my own program |
| Lemma B (all other triples) | **VALID** (F2 concerns the text only), computer-assisted; confirmed by my own complete covering with directed rounding (20.4 million boxes) |
| Lemma 1 (Ball), (4.3), Lemma 2 | **VALID** |
| Lemma 3 (planar maximum) | **VALID WITH FIX F1** |
| Table, inequality (S) | **VALID** (table recomputed with other formulas) |
| Supplement S1 (planar inequality for d = 3 without the sheet) | **VALID** |
| Supplement S2 (test), S3 (d = 4) | tests and leads, nothing claimed; not needed |
| Novelty of Theorem 1 | **NEW AS FAR AS I CAN TELL** |

I found no gap in the proof and no error in the programs. The proof is by contradiction for a single body; it uses neither the existence nor the form of extremal bodies, so there is no compactness argument that could fail.

## 2. Required fixes

**F1 (Lemma 3, one hypothesis is missing).** The proof says that the sets J' ⊂ J'' of all φ ∈ [−φ_m,φ_m] with 3⟨X(φ),n⟩ > 4g_0 ± sin ϑ are intervals, "since ⟨X(φ),n⟩ = κ cos ϑ+R cos(φ−ϑ)". They are the sets where cos(φ−ϑ) > x, x = ((4g_0 ± sin ϑ)/3−κ cos ϑ)/R. If κ > 0, the arc is longer than π, and for x < 0 a second component near −φ_m is possible. *Fix:* add to Lemma 3 the hypothesis
 4g_0−sin ϑ ≥ 3κ cos ϑ.
Then x ≥ 0, arccos x ≤ π/2, and as ϑ ≤ π/2 and φ_m < π, the component around ϑ−2π does not meet [−φ_m,φ_m]. The hypothesis holds wherever the lemma is used: at all 327691 nodes of the table x ≥ 0.285 (`code_audit_A/check_table.py`); in (S) and in S1, 4g_0−sin ϑ ≥ 4c_3−0.43 > 1.9 and 3κ ≤ 0.1. `planar.py` tests only −1 < x < 1; one more line there (x_R ≥ 0) would make the certificate complete.

**F2 (Section 9, rounding in the comparison P < N).** All data of a box are computed with outward rounding, but the sums P and N are computed with rounding to nearest, and the text only says that their rounding errors are "much smaller" than the safety margins. This needs a lower bound for the denominators of 1/ϱ (the program accepts any denominator > 10^{−12}). *Fix:* add the sentence "The smallest denominator in a successful comparison is 0.0036 in part A and 0.00094 in part B, so the relative rounding errors of P and N are below 10^{−11}, and the margin 10^{−9} is sufficient" (values from my complete rerun of parts A and B with an instrumented copy of `cover.cpp`), or refer to the second program: `code_audit_A/indep.cpp` and `indep_A.cpp` use directed rounding in every operation, also in the comparison P < N, and settle all boxes.

*Trivial:* `cover.cpp`, line 91: the comment should cite (3.2), not (6.2). At the 10066 nodes with κ < 0 where the interval J' lies to the right of the arc, φ_1 does not exist, and the number V that `planar.py` computes there has no meaning; the conclusion is right by the first alternative of Lemma 3. "U_ij exceeds the true value by about 10^{−7}": the median is 10^{−7}, the largest excess is 9·10^{−6} (at nodes of the kind just mentioned); harmless. Section 9, "Independent checks (not used)": 0.52 is not the maximum of P/N outside Lemma A; at the regular triangle with v orthogonal to its plane P/N = 0.59 (`check_regular.py`).

## 3. The proof, line by line

| Place | Check | Result |
|---|---|---|
| Section 3, three points | −av is a boundary point of conv P (or conv P is flat), so it lies in a face of dimension ≤ 2; three points by Carathéodory; a ≥ 0 | correct |
| (3.2) | both comparisons λ_3 > λ, λ_3 < λ; the cases s = 0 and λ_1 = λ_2 = 0 | correct |
| (3.3) | Minkowski–Radon 4⟨g,v⟩ ≤ 3h+⟨p_3,v⟩, strict (a cone with a base in the plane at height 1 is impossible, since this plane meets K in one point at most); h+s ≤ D; s < (3−2c_3)/(1+2c_3) = 0.82302; Jung | correct |
| parameters | sectors ≤ π; order by height and cyclic order after a reflection in a plane that contains v; degenerate triples: λ_i = 0 (then two of the points may be taken equal), r_i = 0, equal points; λ_i = 1 gives p_i = −v, excluded by s < 0.824 | complete |
| (3.4), (3.5) | recomputed; the term j = i vanishes, right side −ar_i ≤ 0 | correct |
| (4.1), (4.2) | K̂ ⊂ B(z_0,1/ρ), 1/ρ² = 1+b²; the half-plane sections lie in D(⟨z_0,ω⟩); weight r | correct |
| Lemma 1 | t' formula and both uses of Cauchy–Schwarz recomputed; 0 may be a boundary point of G, no problem | correct |
| (4.3) | ∫r' over a triangle with the base 2 and height r is r²/3 | correct |
| Lemma 2 | f may vanish on W; θ ≤ 1; the same functions R, E^+ in P and N; the infimum over ω* is used for a fixed A | correct |
| coordinates | all formulas and the common orientation of the ŵ^⊥-components recomputed: ζ_p = det(p_i,p_j,v)/(2ρ²\|w\|), S = sum of the three determinants | correct |
| Section 5 | convexity, homogeneity, monotonicity, (5.1) | correct |
| Lemma 3 | the set Q*, in both cases u(1,0) < 0 and u(1,0) ≥ 0 and for points with \|σ\| > 1; triangle integral r²(u−g_0)/6; signs of the derivatives; the maximum is not on the diagonal | correct with F1 |
| (S) | envelope argument, normal velocity r/R of the arc; at the nodes (M̂−c_3)/κ ≤ 0.6815 | correct |
| (6.1), b = 0 | recomputed | correct |
| 0 < b ≤ 0.01 | every number recomputed (`check_text_numbers.py`): 0.5937, 0.51, 0.69, 0.2716, −1.052b, 2.952b, 0.4511, 3.01b², 1.6067+0.2102, 1.26b³, 0.998, 1.0091, 0.327, 0.5766, 0.049b² | correct |
| Section 7, rules | (ii); the three rules of (iii), the third by the projection orthogonal to p_i; γ/ρ ≥ c_3 max{1,D_-/(2ρ)} | correct |
| Section 8 | K_ε contains ±e_1, so o = 0, R = 1 and diam K_ε = 2; strict inequality also for diam K = 2R (case b = 0 of Lemma A) | correct |

*Limiting cases.* For b → 0 the constant is sharp, so the proof must be exact there. P is of the order b³ and N of the order b²; this is why the comparison works up to b = 0. My program finds that for b = 0.01 the constant in Lemma A cannot be lowered by more than 10^{−3} with this method, for b = 0.1 by 0.005; so the bound of Lemma A tends to the sharp constant for b → 0, as it must; a wrong sign or a wrong factor in Section 4 would destroy this. Away from the nearly antipodal pairs there is room (Section 5, item 4).

## 4. The programs of the target

`cover.cpp` read completely: outward rounding by `nextafter` for + − × ÷ √; division only by intervals with positive lower end; library sine and cosine with a margin of 4·10^{−16}; no fast-math flag, `-ffp-contract=off`; table index rounded up (monotone in κ); factor 1/cos(0.5°) between the angles; both signs of φ; bisection keeps the union; the first box contains the whole set. The maxima of 1/ϱ are taken at vertices of a rectangle (for A) and of a triangle that contains the arc cell (for R(ω*)ω*); both are correct for quotients of affine functions with a positive denominator, and the program tests the positivity at all vertices.
*Reruns:* `make_table.py`: the same log and the same md5 of `table.bin` as in the text. `cover A`: 19152 boxes, 6506, 4432, nothing unsettled, as stated. `cover B` (complete, instrumented copy): 19702837 boxes, 1831421, 214521, 204047, 1056921, 6544509, nothing unsettled, smallest side 0.0032, all as stated.

## 5. My own programs (`code_audit_A/`)

1. **`check_table.py`.** The planar maximum by another decomposition (fan from the origin) and bisection at all 327691 nodes: U_ij minus my value is between 9·10^{−10} and 9·10^{−6}, always positive. Lemma 3 tested over all pairs (φ',φ'') of a grid at 1500 random nodes and against random polygons Q. m(κ_j) against quadrature. S1: W(0) = 0, W/ϑ² = −0.0691.
2. **`indep.cpp` (Lemma B), a second program written from Sections 3–7.** Differences: directed rounding in every operation including the comparison P < N (tested as compiled, `check_rounding.cpp`: 5·10⁶ random operations against 113-bit arithmetic, no violation); own table; between the table directions the planar maximum is bounded by a conic combination and over (v_e,|w|) by the vertices of a triangle that contains the arc; the inequality (S) is not used; other grid (2.5°). Result: the box [−0.824,1]²×[−0.824,0]×[0,π]² is cut into 8⁵ = 32768 subdomains.
   * With the 2.5° grid 32767 subdomains are settled (20350021 boxes: outside the set 1904733, rule (ii) 189537, Lemma A 196046, W = ∅ 999363, P < N 6901708; 12 minutes of processor time).
   * In one subdomain, [−0.140,0.088]²×[−0.103,0]×[0.625π,0.75π]², a box stayed open. It contains the regular triangle with v orthogonal to its plane. The reason is my coarse grid: near the regular triangle its upper bound for P is about 0.0906 and its lower bound for N about 0.0928, while plain quadrature at the regular triangle gives P = 0.0754, inf N = 0.1271 (`check_regular.py`). With a grid of 1.25° (`-DGRID=144`) the whole subdomain is settled: 47327 boxes, smallest side 0.013.
   So **all 32768 subdomains are settled; Lemma B is confirmed.** (`indep_output.txt`)
3. **`indep_A.cpp` (Lemma A, 0.01 ≤ b ≤ 0.15).** Same principles, cells proportional to b: 19862 boxes, all settled, smallest side 0.0039, 3 seconds. With the constant 0.99·c_3/2 boxes stay open near b = 0.01, as they must.
4. **Soundness against true bodies.** For random triples (p_1,p_2,p_3) I maximised ⟨g,v⟩/((c_3/2)D_-) over polytopes in B that contain 0 and the triple (`check_bodies.py`), and I computed the smallest constant for which my program settles the point. The program must never give a smaller number than a true body. 292 triples, 8 of them in the range of Lemma A. For the other 284 the constant of the program was always larger than the quotient of the best body; the smallest difference is 0.0325 (quotients up to 0.863, program up to 0.907, in units of (c_3/2)D_-). Regular triangle, v orthogonal to its plane: bodies 0.84 (value of the target), program 0.979 with the 1.25° grid. This tests everything that both programs have in common (Sections 3–5: Ball's theorem, the factor 1/√3, the signs of the coordinates).
5. **Theorem 1 and Lemma A on true bodies** (`check_bodies.py`). 172 optimised polytopes with three or four contact points: largest |g−o|/((c_3/2)·diam K) = 0.939 for contact points of diameter ≈ 2, 0.84 if their diameter is ≤ 1.95. Lemma A: largest quotients found 0.975, 0.950, 0.930, 0.917 for b = 0.02, 0.05, 0.1, 0.15; the program proves Lemma A with the factors 0.9993, 0.9971, 0.9951, 0.9961 there. No contradiction.

## 6. Literature and novelty

* The question is in the source: Croft–Falconer–Guy, *Unsolved Problems in Geometry*, A25: the planar problem (centroid and circumcentre, diameter) was considered "by Pal, by Grünbaum, and by Eggleston, culminating in a complete solution"; "This problem has obvious analogs in three or more dimensions." Theorem 1 answers it in R³ for this pair and this size.
* Plane: Eggleston, Compositio Math. 21 (1969), 125–136 (diameter); Dutkevich, Mat. Zametki 19 (1976), 161–164 = Math. Notes 19 (1976), 97–99, and Scott, Quart. J. Math. 40 (1989), 111–117 (circumradius). All three are quoted on the sheet; none treats space.
* Nazarov–Ryabogin–Yaskin (arXiv 2305.15646) and the preprint arXiv 2611.11635 (8 November 2026) treat the centroids of K and ∂K, not the circumcentre.
* Searches of 22 December 2026 (web search, arXiv, Crossref, OpenAlex; English and Russian) gave no result on the centroid and the circumcentre relative to the diameter for d ≥ 3. Lemma 1 is Ball's (Studia Math. 88 (1988), 69–84); the target says so.

**Novelty verdict: NEW AS FAR AS I CAN TELL.** The statement is not a formal consequence of |g−o| < c_3R: Jung's theorem gives only |g−o| < c_3√(3/8)·diam K = 0.3656·diam K.

## 7. Wording that I accept for the sheet

> **(centroid and circumcentre, diameter, d = 3)** Δ_3 = ½c_3 = 0.29854…; more precisely, |g−o| < ½c_3·diam K for every convex body K ⊂ R³. The last step of the proof is a rigorous computation (a covering of a five-dimensional set of triples of contact points by finitely many boxes).

With the additions: "This is the analogue in space of Eggleston's theorem", "The value of Δ_4 is open; for d ≥ 5 it is larger than ½c_d". The text proposed in Section 14 of the target is acceptable; in the last sentence of the idea of the proof I would write "almost antipodal (|p+q| ≤ 0.01|p−q|)", because for 0.01 ≤ b ≤ 0.15 the proof also uses a covering. It may be said that two independent programs verify the covering (the second one is in `code_audit_A/`).

*Not acceptable:* any statement for d = 4, or "proved without a computer".

## 8. Disclosures

* I read `cover.cpp` before I wrote `indep.cpp`. The second program is written from the text and differs in the arithmetic, the table, the bounds for the planar maximum and the grid, but it uses the same mathematical criterion (Lemma 2 with A_0 and A_1) and the same rules (ii), (iii).
* My table is computed in floating point (with a margin of 2·10^{−7}); the certified table is the one of the target. The two agree as stated in Section 5.
* The numbers in `check_bodies.py` are lower bounds from random optimisation.
