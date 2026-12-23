Curated by Paata Ivanisvili

# Hostile audit of `constructor_A.md` (an odd number of congruent convex pieces in a rectangle)

Audited file: md5 cb05b766a2ceba3a3733bc6aa6a40927 (294 lines, checked at the beginning and at the end). Tuesday 22 December 2026, begun 08:16 PT; first version 08:41 PT; final version: see the last line.
Read: `constructor_A.md` (complete), `MAIN_READY.txt`, `SKETCH.md`, the sheet N230. No `blind_*` file was opened. `code_A/` was opened only after my own programs had finished. Programs and outputs of this audit: `code_audit_A/` (evidence only; no step of the verdict depends on them).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Claim 2 (signed sums of the sides in every class) | **VALID** |
| Claim 1 (rectangle, odd number of congruent convex polygons: the polygons are rectangles) | **VALID** |
| Corollary 3 (square, n ≥ 2: non-rectangular convex pieces exist if and only if n is even) | **VALID** |
| Corollary 4 (square, prime p ≥ 3: only the p parallel strips) | **VALID** |
| Section 8 (remarks), Section 9 (literature), Section 11 (proposed text) | **VALID WITH FIXES** F1–F4 (credit and wording; no proof changes) |

I tried to break every step and found no gap. The conjecture of Rao, Ren and Wang (Conjecture 1, and Question 2 for rectangles) and Problem 4 of Yuan, Zamfirescu and Zamfirescu are answered affirmatively. Novelty: Section 6.

## 2. Claim 2, own derivation

Let V be the real vector space spanned by the directions modulo the relations [−u] = −[u], and let L(T) ∈ V be the sum of length·[direction] over the sides of T, counterclockwise.
- *Additivity.* The sum of L(T) over all pieces is L(Ω): near a boundary point that is not a corner every piece is a half-disc, so a segment between consecutive corners lies on exactly two pieces inside Ω (opposite directions) and on one piece on ∂Ω (the direction of Ω). Corners in the interior of a side of another piece only subdivide the segments. By hypothesis L(Ω) = 0.
- *Isometries.* z ↦ ρz+τ multiplies all directions by ρ. For z ↦ −ρz̄+τ the image of a side with direction u is run through in the direction −ρū, clockwise around the image; so the counterclockwise direction is +ρū. This agrees with (c).
- *Characters.* μ (all roots of unity of 2-power order) is divisible, hence injective; −1 ↦ −1 is a homomorphism of {±1} into μ, so it extends to every group of directions, whether finitely generated, with torsion or not. χ(ū) = χ(u)⁻¹ is the complex conjugate of χ(u). This gives (1).
- *Reduction.* In ℤ[ζ], ζ of order 2^m, the ideal 𝔩 = (1−ζ) has norm 2, also for m = 1 (ζ = −1, 𝔩 = (2) in ℤ). All powers of ζ are ≡ 1, so P ≡ number of direct and R ≡ number of reversed pieces modulo 𝔩. 𝔩 is the only prime over 2, so it is stable under conjugation. For odd n exactly one of PP̄, RR̄ lies in 𝔩; hence |P| ≠ |R| and ℓ = 0. The case without direct or without reversed pieces (P = 0 or R = 0) is included.
- *Separation.* û = ŵ if and only if u/w ∈ ±M: checked in both directions, for g = u/w of infinite order, of even order in G/{±1}, and of odd order there. The characters û of the group Ψ are linearly independent (Artin); the coefficients are complex numbers, so real lengths are no problem. The sign rule is right, because χ₀ is 1 on odd-order roots and χ₀(−1) = −1.

So Claim 2 is a statement of linear algebra: if g₁,…,g_n are isometries, n is odd and Σ g_i L(Q) = 0 in V, then the relations hold for Q. I tested this form (T2 below). For even n it is false, as it must be.

## 3. Claim 1, step by step

**Only these cases.** Angle sum and number of corners give F = n(q−4)+E and H = n(6−q)−2−2E (derived again; e(v) ≥ 0 because all angles are < 180°). So q ≤ 5. This part does not use that n is odd. Pieces that are not edge to edge: if a corner lies in the interior of a side of another piece, this piece takes 180° at the point and the corners there have the sum 180° (a "half vertex"); two such pieces would leave no room for a corner. On ∂Ω there is no such piece, and at a corner of Ω every piece that contains the point has a corner there. So the three kinds of vertices with the sums 90°, 180°, 360° are all that occur.

**q = 3.** One class, one side against two: triangle inequality. **q = 4.** The classes have at least two sides, so 4 or 2+2.
- One class: all angles pure, impossible at a corner of Ω (½ is not pure).
- 2+2, adjacent: a kite; the angles between equal sides are pure and even, so the other two are 1−(x+y)/2, pure. Impossible.
- 2+2, opposite: opposite sides equal and convex, so a parallelogram; the count k ≥ k′ at every vertex with k > k′ at the corners of Ω is right (I checked k′ = 0,…,3).

**Pentagons, preparation (Section 4).** x−σt is pure for mixed corners, for direct and reversed copies alike, since it is a statement about the angles of Q. t is rational with an even denominator, because m(v)t = ½ + pure at a corner of Ω. (7) and (8) follow.

**A not adjacent (Section 5).** Each triple vertex needs a corner r and there are only n of them; so there are exactly n triple vertices, and the equality case of Lemma 3.1 fixes all other vertices. The table of pairs with the sum ε, the type {j,k,k,a} for 2δ = ε, and the last case a = b = d = ½ (rectangle on the sides 1, 2, 3, fifth corner beyond the fourth side, hence d > ½) are complete. The reduction by the mirror image is legitimate: it reverses the cyclic order and keeps classes and signs.

**A adjacent (Section 6).**
- Step 1: |m| ≥ 2 at a corner of Ω, opposite sign elsewhere, so y+z ≤ ¾; the triple vertices are then pure, and I = 2 contradicts y+z = 3−I. Correct.
- Step 2: every side has a pure end, and pure corners are not low; so no side could lie on ∂Ω. Correct.
- Step 3: the two comparisons of angles in the triangles V_zV_qV_y and V_yV_pV_z are right; y > z strictly.
- Step 4: the types {y,z,f}, {z,z,q}, {y,y,q} and (11). Correct.
- Step 5: I recomputed the weights W for all (i,k,k′) with τ = ½, 1, 2: the values −2 and −1 occur only for {z,z,q} and {z,z,z,y}, W ≥ 3 at the corners of Ω. The sum is −n. Contradiction as stated.
- Step 6: (12) is right; z does not occur at half vertices.
- Step 7: the six possibilities for three pure corners are all that have an even number of corners q; five of them are excluded by (13), f < 1 or q < 1; in the sixth, f = ⅔, the comparison of the numbers of corners q and f′ is complete (half vertex; k = 2; k = 1 with and without f).
- Step 8: the quadrilateral V_zV_qVV_y is convex, α+γ = q+r, and "V_y is at least as far from the line V_qV as V_z" gives the angle ≥ 1−α at V_z. Correct.
- Step 9: five cases; f+2q = 2 leads to q = ⅗, f = ⅘ and is then covered by the last case. Correct.
- Step 10: of the 15 pairs of equations 6 give (i), 4 are excluded by parity, and 1+1, 1+1, 1 give (ii), (iii), (iv). The bounds for q, y > ⅓, pure angles ≥ ⅓, and the final values are right. The sums equal to 1 in ninths, fifths and sevenths are right.

**Where n odd is used:** Claim 2 and Step 10 only (as Remark 3 says). **Where convexity is used:** Sections 3–6.

## 4. The corollaries

Corollary 3: the trapezoids are convex and not rectangles; correct. Corollary 4: the pieces are parallel to the sides by connectedness. Irrational ratio: kx+k′x′ = 1 has at most one solution, and the two integrations give N₁ = N₂. Rational ratio: m² = paa′, so {a,a′} = {pv², w²} with p ∤ w; the weights ζ^{j+k}, ζ = e^{2πi/w²}, give w² | pvw, hence w = 1, and pv² ≤ m = pv gives v = 1. Correct.

## 5. Tests and the search for a counterexample (`code_audit_A/`)

| | Program | Result |
|---|---|---|
| T1 | `check_identity.py`, `check_identity2.py`: formula (1), with the boundary term, on 646 random clusters of direct and reversed copies (30-60-90 grid, T-vertices) and on 147 dissections of rectangles and hexagons | error < 10⁻¹³; ℓ, P, R all non-zero in 212 clusters; \|P\| ≠ \|R\| whenever the number of copies is odd |
| T2 | `check_algebra.py`: Claim 2 as linear algebra, exact, N-th roots of unity, N ≤ 40 | true for all 495 random odd sets of isometries; fails for 41 of 165 even sets |
| T3 | `pent_types.py` (own program): all pentagons with angles k/N, all even N ≤ 62, both shapes of classes; vertex types, equal use of the corners (linear programming), positive sides with the relations of Claim 2, both neighbours of a single corner low | no pentagon is left. The counts "balanced" and "possible sides" have the same order as in the file (up to N = 38), which does not divide by the symmetry |
| T4 | `check_steps.py`: the assertions of Steps 1, 4–7, 9, 10 tested literally, exact fractions, all even N ≤ 56 (45702 sets of angles) | no assertion fails; the sets of Step 10 that occur are those with sevenths and ninths |
| T5 | `check_section5.py`: Section 5 as a linear programme, even N ≤ 48 (30862 sets) | feasible only with b = d = ½, which the geometry excludes |
| T6 | `check_geometry.py`: Steps 3 and 8, 400000 random pentagons | both inequalities hold |
| T7 | `lattice_search.py`: exact cover of rectangles of area ≤ 40 by an odd number of copies of a convex lattice polygon with 3 to 5 corners in a 4×4 box (1288 polygons, 5255 pairs, lattice positions, all symmetries of the lattice) | 86 covers by rectangles, none by another polygon; 32 cases stopped at the node limit |
| T8 | `claim2_polydrafters.py`, `claim2_polytans.py`: all simply connected pieces of at most 10 (30-60-90) and 9 (45-45-90, without polyominoes) cells, convex or not; rectangles (at most 198 cells, respectively 40 unit squares), for the first grid also centrally symmetric hexagons; odd numbers of copies | no violation of Claim 2 or Claim 1; 54 cases stopped at the node limit |

T8 found one more example with an odd number for Claim 2: a regular hexagon is divided into nine congruent pentagons of the shape in Remark 1.

## 6. Literature and novelty

*Opened:* Rao–Ren–Wang (arXiv v3: Conjecture 1, Theorems 1.1, 1.2, Section 7); Yuan–Zamfirescu–Zamfirescu (theorem, Problem 4); Maldonado–Roldán-Pensado (arXiv v4, theorems); D. Krachun, arXiv:2611.20240; the introduction of G. Kiss, Zs. Lángi, B. Pejó, arXiv:2612.28841; the summaries of the manuscripts of Z. He (December 2026) on right trapezoids in a square and on five pieces of an equilateral triangle; MathOverflow 11753 and 499152.
*Searched (08:17–08:43 PT):* arXiv by title, abstract and author; DataCite (Zenodo, figshare) with descriptions; Crossref, zbMATH, OpenAlex; all papers that cite Rao–Ren–Wang, Yuan–Zamfirescu–Zamfirescu, Maltby or Maldonado–Roldán-Pensado (OpenAlex, Semantic Scholar); two collections of machine-generated manuscripts, one of them by its complete list of titles; Mathematics Stack Exchange and MathOverflow; web searches in English, French, Russian and Chinese. For the name Kwan I found nothing on this subject.
*Result.* No proof of Claim 1 for quadrilaterals or for all odd n, and nothing like Claim 2, was found. The question is treated as open in December 2026 by Kiss–Lángi–Pejó (prime numbers: only pieces with at least six sides, right trapezoids, 7 and 9 pieces) and in the programme of a working group of the Institut de Mathématiques de Jussieu for 2026/27 ("Pavage du rectangle par des quadrilatères"), whose Conjecture 2 is the case of quadrilaterals in a rectangle, edge to edge.
*Partial results before:* 3 pieces (Maltby), 5 and the square (YZZ), 7 and 9 in a square, 5 and 7 in a rectangle (MR, by computer), triangles (Monsky), right trapezoids in a square (in a rectangle except for the angle 60°) and at least six sides (RRW). Pentagons, for every n: announced by RRW, computer-assisted, "in preparation"; I found no text.
*Novelty verdict:* **Claims 1 and 2 are new as far as I can tell**, and so is Corollary 4 for p ≥ 11 (for 3, 5, 7 the pieces were known to be rectangles, and the rest is elementary). The counting for q ≥ 6 is that of RRW. The group of directions as an invariant is classical; the use of characters of 2-power order modulo the prime over 2 is, as far as I can see, new.

## 7. Required fixes (credit and wording)

- **F1 (Remark 2, and one sentence at Claim 2).** The polygons Ω of Claim 2 are the *balanced* polygons of S. Stein (2000). For triangles of equal area in such polygons the statement is Stein's conjecture; it was proved for centrally symmetric polygons by Monsky (1990), for lattice polygons of odd area by D. Rudenko (arXiv:1206.4591), and in general by D. Krachun (arXiv:2611.20240, 15 November 2026, not refereed). So Remark 2 is contained in Krachun's theorem and should say so.
- **F2 (Section 9).** Add: Maldonado–Roldán-Pensado appeared in Discrete Math. 345 (2022), no. 5, 112800; the general question for rectangles (without convexity) is MathOverflow 11753 (2010); the edge-to-edge case for quadrilaterals is Conjecture 2 of the working group named above; the status of December 2026 is described in arXiv:2612.28841.
- **F3 (Section 9).** For triangles of equal area the theorem is Monsky's (1970). Thomas (1968) has it for vertices with rational coordinates with odd denominators.
- **F4 (Section 11, proposed text).** Say what was known for special shapes, not only for special numbers: triangles; right trapezoids in a square and at least six sides (RRW); pentagons announced by RRW. Give the count for more than five sides to RRW.

Optional: in Remark 1 mention the nine pentagons in a hexagon; in Remark 4 mention that for polyominoes and five pieces a proof was posted on 8 December 2026 (T. B. Hughes, Hexagon preprint 2612.00732, not refereed), so that Danzer's question is open for other non-convex pieces.

## 8. Accepted wording for a remark on the sheet N230

> **A by-product: an odd number of congruent convex pieces in a rectangle.** *Theorem.* If a rectangle is divided into an odd number of congruent convex polygons (reflected copies are allowed, and the pieces need not meet edge to edge), then these polygons are rectangles.
> For the square this was asked for prime numbers by Yuan, Zamfirescu and Zamfirescu (2016, Problem 4) and conjectured for all odd numbers by Rao, Ren and Wang (2020, Conjecture 1), who also asked for rectangles (Question 2). Known were 3, 5, 7, 9 pieces in a square and 3, 5, 7 in a rectangle, triangles, right trapezoids in a square, and pieces with at least six sides; that convex pentagons never divide a rectangle was announced by Rao, Ren and Wang. Consequences: a square can be divided into n ≥ 2 congruent convex polygons that are not rectangles if and only if n is even; for a prime p ≥ 3 the p parallel strips are the only division of a square into p congruent convex pieces.
> *Idea.* Let χ be a homomorphism from the group generated by the directions of all sides to the roots of unity of 2-power order with χ(−1) = −1. The sum of χ(direction)·length over the boundaries of all pieces is 0. It is Pℓ+Rℓ̄, where ℓ belongs to one piece and P, R are sums of one root of unity for every direct, respectively reversed, piece. Modulo the prime over 2 these roots are 1; so for an odd number of pieces |P| ≠ |R| and ℓ = 0. Hence, if two sides are called equivalent when their directions differ by ± a root of unity of odd order, the signed sum of the lengths is 0 in every class. For quadrilaterals this and the right angles of the rectangle leave only rectangles; more than five sides are impossible by counting (Rao, Ren, Wang); for pentagons one combines it with the parity of the angles.
> New as far as we can tell.

*Not acceptable:* any statement on non-convex pieces beyond Claim 2 (Danzer's question for five pieces is open); "pentagons never divide a rectangle" as our result (only odd numbers are proved).

*For the status:* the result does not concern the question of N230. It settles a published conjecture and is short; a separate short paper is justified after the blind reconstruction.

Final version: 22 December 2026, 08:48 PT.
