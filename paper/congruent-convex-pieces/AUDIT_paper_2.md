Curated by Paata Ivanisvili

# Paper audit 2 — `paper/congruent-convex-pieces/main.tex` (N230)

Audited version: md5 3594244884de32b9406f15f6fdda5c44 (1029 lines, 26 pages), the same at the start (10:40 PT) and at the end (11:13 PT), 22 December 2026.
The files of the other paper auditor were not opened. I had no part in the target before. My reading of the proofs came first; afterwards I read `audit_hostile_A2.md` for the literature. The two reports of the constructor and the two blind reconstructions were not used.

## 1. Verdict: ACCEPT WITH FIXES

**FATAL 0, MAJOR 0, MINOR 2** (one credit, one bibliographic entry). All statements are correct as printed, and all proofs in the text are complete. I found no gap.

## 2. Statements that rest on one check of the target: my explicit verdict

Each proof was read completely and derived again line by line.

| Part of the paper | Verdict |
|---|---|
| **Proposition 5.2, case (P4)**, six orders of 30, 90, 120, 135, 165 | **complete reading, no gap** |
| Proposition 5.2, cases (P1)–(P3), and Lemma 5.1 | complete reading, no gap |
| **Section 7**, triangles, n = p and n = 2p | **complete reading, no gap** (given Laczkovich's Theorem 3.3) |
| **Section 8.2**, generic θ, n = 2p (and n = p) | **complete reading, no gap** |
| **Section 8.3**, trapezoid (60,60,120,120), n = 2p (and n = p) | **complete reading, no gap** |
| **Section 8.4**, θ = 80, and θ = 30, 90 in the dependent case, n = 2p (and n = p) | **complete reading, no gap** |
| **Section 8.5**, θ = 30, 90, 150 in the independent case, n = 2p | **complete reading, no gap** |
| **Section 9**, (60,90,90,120), (60,30,150,120), (30,90,120,120), n = 2p | **complete reading, no gap** |
| **Section 10**, multiples of 20 and of 15 degrees, n = 2p (and n = p) | **complete reading, no gap** |
| Lemma 6.1(b): 60 and 120 are opposite unless θ = 30, 60, 90, every n | complete reading, no gap |

So Theorem 1(a) and Theorem 2 for n = 2p are proved in this text; each step now has the hostile audit and this reading.

## 3. New proofs in the text (listed in STATUS.md)

| Statement | Result |
|---|---|
| Lemma 2.2 (an acute angle with a neighbour of at most 90) | proof complete and correct |
| Lemma 2.3 (nA(v) = L(v)² on 𝒞 ∩ 𝒱) | proof complete and correct. The function π is well defined because an interior vertex of a wall ends sides on one side only; the edges form a 1-skeleton of a disc, so X exists; for reflected pieces the two changes of sign cancel |
| Lemma 2.4, 2.5 (rigidity, field of definition) | proof complete and correct (equality in Minkowski's inequality, then equal areas) |
| Proposition 4.1, new arrangement of the cases | proof complete and correct; every inequality, every parity argument and the four unbalanced sets checked; also tested by brute force (Section 5) |
| Remark 6.3 (possible orders of the four sets) | correct, from Lemma 2.2 |
| The two tables of Section 10 | correct, checked by another method (Section 5) |

## 4. Where I tried to break the proofs

1. *(2.6) and (2.7).* They are used about thirty times. Each time the condition was checked that both ends of the side are ends of the wall: a point of ∂Δ, a full vertex, or a half vertex whose flat side has another direction (V′ in (P2), (P3)).
2. *(P1).* y = z = 150 is allowed. Then Y and Z have equal angles, but the proof only uses that neither is low and that a full vertex with one of them has exactly two of them and one 60.
3. *(P4).* Parity in units of 15 degrees shows that a vertex contains none or exactly two of the angles 135, 165, hence (5.4). In the order (a,b,d,c,e) the case |ab| ≤ |cd| needs |ce| < |ea|, which is proved before. Equal lengths are excluded by (5.4) each time.
4. *Lemma 3.1.* The rule is consistent around full vertices, around inner half vertices (product −1 against the flat side) and on ∂Δ; for reflected pieces the order of the sides is reversed, and (3.2) is the same.
5. *8.4, n = 2p.* For θ = 80 the two cases N′ < p and N′ = p both contradict x+|y| ≤ p. For θ = 30 with j₁ = 0 equality n = x+y remains; the third piece at a half vertex {60,60,60} has no side on the wall, although every piece must have one.
6. *8.5.* M and M′ are integers because g and h are even; p divides MM′ because w is an integer divisible by p; |g|+|h| = 2p gives only two types of pieces; the norm of X is v² with v odd, |v| < p. The mirror image exchanges M and M′ (κ_T is also the value of the side d, because η₁ = η₄ = 1). The number 3p > 2p+3 needs p > 3 only.
7. *9.2–9.4.* If p does not divide both g and h, then p divides B, and B > 0 on each side of Δ, also for p = 5. In 9.2 the pairing by the common side 2 gives mirror images because one piece is direct and the other one reflected.
8. *10.3.* The sum of eight absolute values is 2p by parity, not p; so there are at most two classes. The pieces at a corner of Δ have different values χ(e^{iα})^{m−1} for equal orientation, hence different classes.

## 5. Computations

**Reruns from a copy of `code/`:** `pentagon_angles.py` (365 sets, same output), `tables.py`, `check_formulas.py`; `types.cpp` and `search.cpp` for n = 5 and n = 7: same numbers as in Section 11 (n = 7: 0; 1893, 18484, 84735, 1; 286748, 27753, 95965, 206 with seven systems). I read both programs; they do what the text says.

**Own programs in `code_audit2/`** (own code with other methods; I had read the programs of the paper before; output in the `.txt` files):

| Program | Content | Result |
|---|---|---|
| `pent_flats.py` (exact) | Proposition 4.2 by another method: all flats of the arrangement of the 35 three-corner relations, packing numbers by exact dual vectors, balance by an exact simplex method | the same nine one-parameter families; balanced sets: {30,90,120,135,165}, {60,90,105,135,150} and four sets with 60 and 120 |
| `quad_brute.cpp` (exact) | Proposition 4.1: all quadruples that are multiples of 60/D degrees, D ≤ 360 (3.6·10⁷ quadruples) | exactly the six sets of the proposition. Three more sets, {45,60,105,150}, {60,72,96,132}, {60,75,90,135}, are balanced and are excluded by (2.5) only, as in the text |
| `check_tables.py` (50 digits, all embeddings) | tables of Sections 10.2 and 10.3 | confirmed |
| `check_2p.py`, `check_85.py`, `check_84.py` (exact) | Sections 8.3–8.5 and 9.2–9.4 by enumeration of all g, h or N, without the congruences of the text, for p ≤ 23, p ≤ 37, p < 200 | all intermediate claims confirmed (in 8.5: \|g\|+\|h\| = 2p, p = \|M\| or \|M′\|, at least p sides on every side of Δ) |
| `check_sides.py`, `check_four_sets.py` | all side lengths, areas and inequalities of Sections 5, 6, 8, 9 on random polygons; all vertex types used in the text | confirmed |

## 6. Citations and credit

- Opened: Beeson, arXiv:1812.07014v4 (Theorem 2, Theorem 7 of Harries, Corollary 1: as quoted; for n = 2p it gives c² = (p∓1)²+3), arXiv:1811.09723 (7 and 11), Beeson–Roşu, arXiv:2607.23453 (Theorem 3), Rao–Ren–Wang, arXiv:2001.03289; the pages [MO1], [MO3], [QA2], [QA5], [QA6] with answers and comments; Sicherman's page (j ≥ 6 and j ≥ 36; the report on Chow). All are quoted correctly. The bibliographic data of the seven journal articles that I found in Crossref agree; Wagner 1936 and the second edition of Schneider's book were not found there.
- Laczkovich's Theorem 3.3 (2012) was not accessible to me. The quotation agrees with its use in Beeson's papers and was compared with the original in the audit of the target. The same holds for Bernheim–Motzkin and Mahlo.
- The known dissection into 15 congruent pieces (P. Guzenko, 2020) has pieces that are neither convex nor connected (I looked at the picture). So "undecided" for n = 15 is right.
- Six queries on arXiv: no earlier result on congruent convex pentagons or on 2p convex pieces.
- Missing: m1 below.
- House style: author line, `pdfauthor`, Acknowledgments sentence (once), no other names: correct. No claim goes beyond the theorems.

## 7. Issues (exact texts; tested, 26 pages, no warnings)

**m1 (MINOR, credit; Section 1.3, "Pieces with more than four sides").** The analogous theorem for rectangles is known for k ≥ 6 and announced for k = 5.
- old: `Theorem~\ref{t:sides}(a) settles this for convex pieces of an equilateral triangle.`
- new: `Theorem~\ref{t:sides}(a) settles this for convex pieces of an equilateral triangle. For rectangles in place of triangles, Rao, Ren and Wang \cite[Theorem~1.1]{RRW} proved that congruent convex $k$-gons with $k\ge6$ are impossible, and they announced the same for $k=5$, with the help of a computer.`

**m2 (MINOR, bibliography, [CPI]).** A reader cannot find this preprint.
- old: `certified impossibility for grid-aligned pieces}, preprint, 2026.`
- new: `certified impossibility for grid-aligned pieces}, companion paper, 2026 (\path{paper/triangle-dissection/main.pdf} in the same repository).`

**Optional (`optional.diff`, on top of `fixes.diff`; tested).** New Remark 8.1: the parity argument of Section 8.2 works for every n ≡ 2 (mod 4), since 4 does not divide 3n. So for these n the angles (60,θ,120,180−θ), θ ∉ {30,60,80,90,100,120,150}, and triangles with irrational angles do not occur. This is Statement 6(b) of the target, which has both checks. No other number changes.

## 8. For the coordinator

1. The text does not need a change if the second blind reconstruction of part 2 is positive.
2. `STATUS.md` must be updated at the merge: "draft 1" and the paragraph "Not everything in this draft has passed both checks".
3. Sheet N230 has a stronger verified theorem than the report on Chow quoted in Section 1.3: for every n all large nj² occur, with convex pieces with at most four sides. The paper could mention it once it is available in a paper.

## 9. md5

`main.tex` 3594244884de32b9406f15f6fdda5c44; after `fixes.diff` f06beefcfaf222dbd7bbe0626049adc5. `code_audit2/fixes.diff` e1007f819855b7af4940c0f99a68b1e9; `code_audit2/optional.diff` ea6a36b92c1ba93ac56d660de82c61f5.
