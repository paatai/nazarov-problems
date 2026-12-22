Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (target `tiling-square-classes`, problem N230)

**FINAL VERSION, 22 December 2026, 00:15 PT.** Object: `constructor_A.md`, md5 ae279d3082fc686225246da86132f565. No `blind_*` file was used. Own code: `code_audit_A/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem A (row game: for R ≥ R_0(m) every constant vector (c,…,c) with Rc = R² in Z/m is reached from (1,3,…,2R−1)) | **VALID** |
| Theorem 1 (large trapezoids D(R,L): tiled by P_m iff m divides R(R+2L)) | **VALID** |
| Theorem 2 (large triangles T_N: tiled by P_m iff m divides N²) | **VALID** |
| Theorem 3 (all large scaled copies of P_m are tiled by P_m) | **VALID** |
| Corollary 4 (for every n: n·j² ∈ S for all large j, with convex pieces with at most four sides) | **VALID** |
| Computations quoted in Section 8 (certificates for m = 3, 5, 7; exhaustive searches for few rows) | **VALID** (repeated with own programs) |
| Novelty | **NEW AS FAR AS WE CAN TELL**; moreover Theorem 3 answers an open question from the literature that the constructor did not notice (Section 5, fix F1) |

No error was found. The fixes in Section 7 concern the literature and the wording only. **Recommended status of N230: partial** (what stays open: Section 8).

## 2. Line-by-line check (all recomputed by hand)

**Section 3 (geometry).** With q = i−j the lattice points on y = −jh are Z + j/2, and both kinds of cells have their vertices there. (a), (b): the two end points of each common edge recomputed from the definition. The sequence …,(j,a+1),(j,a),(j+1,a+1),… (a even) lies between two parallel lines of direction "/" at horizontal distance 1, the sequence (j,a),(j,a+1),(j+1,a+2),… (a odd) between two lines of direction "\"; so m consecutive cells form P_m. H (two orientations), M1, M2 and M3, M4 are all six orientations of P_m in the lattice. The rules (F2) follow by counting in every row; the parity of a is needed (with the wrong parity the cells do not form P_m, checked by program). Left and right side of U(M,…,M), M = 2(L+R): segments from (0,0) to (R/2,−Rh) and from (L+R,0) to (L+R/2,−Rh), so U(M,…,M) = D(R,L). The translation (j,i) ↦ (j+r_0,i+2r_0) keeps the parity of i and maps 2j−1 to 2(j+r_0)−1.

**Section 4.** *Lemma 1:* m is odd, so there is a representative ã of a with the required parity and ã ≥ max v_j; all entries of the left side are ≥ ã and in the right classes, so (F1) reaches them. At the end every M ≥ max v_j, M ≡ c, is allowed; there is no condition on the parity of M. *Theorem 1:* only finitely many pairs (R′,c) are used, so L_0 depends on m only. For a block with r_0 rows above it, M′ = M−2r_0 ≥ 2L+2R′ ≥ 2L_0, M′ ≡ M because m divides R_1 and hence r_0. A block of R_1 rows allows every c; for the last block R′M ≡ R·2(L+R), and R·2(L+R)−R² = R(R+2L). *Theorem 2:* the three sets in barycentric coordinates are copies of D(s,s) (parallel sides 2s and s, legs s) and cover T_{3s}; R(R+2L) = N²−(tP)²; m divides P; L = tP ≥ L_0 is implied by N ≥ R_0+P+L_0. *Theorem 3:* λP_m = D(λ,kλ), area mλ², kλ ≥ λ. *Corollary 4:* for n = 2^e·u, u ≥ 3 odd, N = u·2^{⌊e/2⌋}·j; the number of tiles is N²/u = u·4^{⌊e/2⌋}·j²; for odd e every tile is cut along its axis into two right trapezoids that are mirror images. For u = 1: triangles or halves of triangles. "Only if" is the comparison of areas.

**Section 5.** Σd_p = 0 and (5.1): Σ p(w_{p+1}−w_p) = −Σ w_j because w_0 = w_{R+1} = 0. The four rules for the differences: increments (2,…,2,1) for M1, M4 and (1,2,…,2) for M2, M3; correct also for p = 0, for p+k+1 = R and for k = 1. Σp·d_p changes by −m. *Lemma 2:* ε = 2: M1 at p changes d_{p+k}, d_{p+k+1} from 2 to 1; then M2 at p+k is possible and changes them back. ε = 0: M3 at p+k, then M4 at p. Both use only positions from p to p+m.

**Section 6.** *Lemma 3:* P_{i+1}−P_i > m, so an entry can be moved to its new place while the next one is already in place; equal neighbouring residues give P_{i+1} = P_i+2m, and the two entries can be added. The normal form theorem is used for the free product of the cyclic groups of order m. Block moves with ε = 0 can be undone. *Lemma 4* and the relations (1)–(4): correct. *Lemma 5:* the reverse of (3) for the index p+k is (4) times g_{p+k+1}g_p^{−2}, since p+2k+1 = p+m; the reverse of (4) is (3) for p+k times g_p²g_{p+k+1}^{−1}. For (1), (2): D_0 → D_1 → D_2 → D_0; the values ev(D_0), ev(D_1), ev(D_2) and both factorizations recomputed. *Lemma 6:* index bookkeeping correct (x_{a+2k} = x_{a−1}); (6.1)–(6.4) correct, also for k = 1. See Section 3 for a shorter proof. *Corollary 7:* the two sums agree in (i) and (ii); finitely many cases, so ℓ_0 depends on m only.

**Section 7.** Initial configuration d_0 = 1, d_1 = … = d_{R−1} = 2, d_R = 1−2R. *Step 1:* n_s = n−s+1 ≥ 1 for s ≤ ℓ_0 ≤ n, q_{s−1}−q_s = m−1, so the entry at q_s is still 2 before stage s, and only positions ≡ s (mod m) are changed in stage s. *Step 2:* all positions used in the jumps are between 2 and q+1; the window [0,ℓ_0] is the same every time. *Step 3:* b = Σp·d_p = −R² = −Rc, a = −b, x ≡ R; the last jump from x to R uses zeros only. The final configuration is that of (c,…,c).

**Special cases tried.** k = 1 (all products empty); m not squarefree (m = 9: the condition m | N² does not imply m | N; R ≡ 0, 3, 6 mod 9 with all constants allowed by Rc = R²); m not prime to R (used in the blocks); c = 0; N with 9 | N², 9 ∤ N. No contradiction with known negative results: for small sides there are no tilings (m = 5: sides 10, 15; m = 7: side ≤ 42), and the theorem speaks about large sides only.

## 3. A shorter proof of Lemma 6

With the notation of the constructor (x_a^m = 1 and (6.1): x_jx_{j+2} = x_{j+1}²), relations (1) and (2) say that x_a commutes with Q·x_{a−1} and with x_{a+1}T′, where Q = x_{a+2}²x_{a+4}²⋯x_{a+2k−2}² and T′ = x_{a+3}²x_{a+5}²⋯x_{a+2k−1}². Since x_{a−1} = x_{a+2k}, (6.1) gives

Q·x_{a+2k} = x_{a+2}·(x_{a+2}x_{a+4})(x_{a+4}x_{a+6})⋯(x_{a+2k−2}x_{a+2k}) = x_{a+2}·x_{a+3}²x_{a+5}²⋯x_{a+2k−1}² = x_{a+2}T′.

So x_a commutes with (x_{a+2}T′)(x_{a+1}T′)^{−1} = x_{a+2}x_{a+1}^{−1} = x_a^{−1}x_{a+1} (the last step is (6.1) for j = a), hence with x_{a+1}. Formulas (6.3), (6.4) and the products U, V are not needed. (For a written version I recommend this proof.)

## 4. Own programs (one process at a time)

* `geometry_check.py` (exact integer coordinates): the tiles and rules (F2) for m = 3, 5, …, 15; with the wrong parity they fail. U(M,…,M) = D(R,L) for R, L ≤ 8. T_{3s} = three copies of D(s,s) for s ≤ 11; T_N = T_L ∪ D(N−L,L) for N ≤ 24.
* `run_proof.cpp`: the constructive proof of Theorem A carried out step by step (Steps 1–3, with a window found by search in place of Corollary 7), every tile written down from the geometry, not from the rules, and placed in the strip. 43 runs, all correct: m = 3 with R = 90, 91, 92; m = 5 with R = 400, …, 404; m = 7 with R = 903, …, 909; m = 9 with R = 1089, …, 1097; for each R (a full system of residues mod m) all constants allowed by Rc = R² (for m = 9 and R = 1089 the constants 0, 1, 4, 8). In 16 runs, at least one for every m, every single cell was checked; the largest is D(1089,697862), tiled by 169014373 copies of P_9.
* `bfs_small.cpp`: exhaustive search for few rows. m = 3: all allowed constants for 2 ≤ R ≤ 12. m = 5: none for 3 ≤ R ≤ 7, the allowed ones for R = 8, 9, 10. m = 7: none for 4 ≤ R ≤ 14. m = 9: none for 5 ≤ R ≤ 16. This agrees with Section 8 of the constructor and shows that "R large" cannot be dropped.
* `check_triangle.py`: the certificates of the constructor for m = 3, 5, 7, lifted and assembled by own code: T_9 (27 tiles), T_180 (6480), T_1071 (163863); every cell covered once.
* `reptile_search.cpp` (exhaustive search, not based on the row game): the scaled copy λP_5 cannot be tiled by P_5 for 2 ≤ λ ≤ 10, and 11·P_5 = D(11,22) is tiled by 121 copies. This agrees with the result of M. Reid quoted in MathOverflow 267095 (scale factors λ ≥ 11).

## 5. Literature and novelty

Searches of 21 and 22 December 2026: arXiv (polyiamond; trapezoid or equilateral triangle with tiling; tile homotopy; reptile, rep-tile), web searches, the pages of G. Sicherman (revision of 17 December 2026) and P. Kagey (Problem 78), MathOverflow 267095 and 496735, two open repositories of preprints, publication page of T. Chow.

* *The conjecture.* M. Reid, talk of July 2007 (report of T. Chow, MathOverflow 267095, 2017, edited 2023): Theorems 2 and 3 are his conjecture; he had proofs for m = 5 (triangles of side ≥ 30, scale factors ≥ 11) and a tiling for m = 7, all unpublished.
* *The report on 2026.* Sicherman's page: T. Chow proved in 2026, with the help of automated tools, that every straight polyiamond with an odd number of cells tiles *some* triangle. No manuscript was found. This would give Corollary 4 with "for some j", not Theorems 1–3. The credit on the sheet must stay.
* *Congruent triangles* (Laczkovich, Beeson, Beeson–Laczkovich–Zhang, Zhang, Bonfioli), *squares and rectangles* (Rao–Ren–Wang, arXiv:2001.03289), *Golomb* (replicating figures: only m = 3), *Żak* (similar pieces): no overlap. He's manuscript (Zenodo, 12 December 2026) has no existence theorem for general m.
* **Missing in the constructor's file: reptiles.** A polygon is a reptile if it can be divided into at least two congruent polygons similar to it. By Betke, Osburg and M. Laczkovich (*Quadrilateral reptiles*, Beitr. Algebra Geom. 64 (2023), 945–967; arXiv:2205.11068) every convex reptile is a triangle or a trapezoid. J. Heo and M. Laczkovich (*Reptile trapezoids*, Beitr. Algebra Geom. 66 (2025), 871–889, DOI 10.1007/s13366-024-00771-w, abstract): "The characterization of reptile trapezoids is open; it is not known, e.g. if there are infinitely many nonsimilar reptile trapezoids other than the parallelograms." **Theorem 3 answers this question: yes.** For every odd m ≥ 3 the trapezoid P_m is a reptile, and these trapezoids are pairwise not similar.
  * The preprint version (J. Heo, arXiv:2404.01411v2, April 2024) knows five reptile trapezoids up to similarity, apart from parallelograms. It proves that an isosceles reptile trapezoid whose angles are rational multiples of π has the angles π/3, 2π/3 and commensurable sides (Corollaries 3.3, 3.4). Its Conjecture 3.8 (the shorter base of a reptile trapezoid is at most as long as the longer leg) is false by Theorem 3 for every m ≥ 5 (shorter base k ≥ 2, legs 1).
  * The case m = 5 alone is already contained in Reid's unpublished result (scale factors λ ≥ 11), and I found a tiling of 11·P_5 by 121 copies independently (Section 4). It disproves the conjecture, but it does not answer the question on infinitely many.
  * No later paper on reptile trapezoids was found (arXiv until 21 December 2026; MathOverflow 496735, June 2025, lists the same five).

**Novelty verdict.** Theorem A, Theorem 1, Theorem 2, Theorem 3 and Corollary 4 are new as far as we can tell; the statement of Theorems 2 and 3 is Reid's conjecture; the existence of one triangle for each odd m is claimed elsewhere without a manuscript. Theorem 3 answers the question of Heo and Laczkovich.

*Remark (for the credit).* If P_m tiles some triangle T_N, then P_m is a reptile: for a common multiple λ of N and m, λP_m = D(λ,kλ) is the union of T_λ (tiled by copies of T_N) and of a parallelogram with sides λ and kλ, which is tiled by parallelograms with sides 1 and m, each made of two copies of P_m. So the answer to the question of Heo and Laczkovich would also follow from the result reported on Sicherman's page. There is no manuscript, and the connection is not mentioned there; the sheet should say this.

## 6. A further consequence (mine; it needs a second reader before it is used)

**Proposition R.** Let p, q ≥ 1 be integers, q odd. The trapezoid D(q,p) (legs q, parallel sides p and p+q, angles 60°, 120°) is a reptile: for all large integers s the scaled copy (qs)·D(q,p) is tiled by (qs)² copies of D(q,p).

*Proof.* Put m = 2p+q and k = p+(q−1)/2, so m = 2k+1 ≥ 3. Put q copies of D(q,p) in a row, alternately with the long side below and above, the first and the last with the long side below. Neighbours have a common leg. The union has legs q, lower side ((q+1)/2)(p+q)+((q−1)/2)p = q(k+1) and upper side ((q+1)/2)p+((q−1)/2)(p+q) = qk; so it is q·P_m. By Theorem 1, scaled by the factor q, D(q·qs, q·ps) = (qs)·D(q,p) is tiled by copies of q·P_m if qs ≥ R_0(m), ps ≥ L_0(m), because (qs)(qs+2ps) = qs²·m is divisible by m. ∎

So the isosceles trapezoid with angles 60°, 120° and shorter base : leg = a is a reptile for every rational a with an odd denominator. By Corollaries 3.3 and 3.4 of arXiv:2404.01411v2, only rational a with an even denominator remain in the classification of isosceles reptile trapezoids whose angles are rational multiples of π. The case a = 1/2 is a known reptile (9 pieces). Small searches with `reptile_search.cpp` (a = 3/2, 5/2, 1/4, 3/4, 1/6; few pieces) found no tiling; this says nothing about large scale factors. This would be a natural next target.

## 7. Required fixes (wording and literature only)

* **F1.** Section 10 of the constructor and the sheet: add the question of Heo and Laczkovich (2025), the answer given by Theorem 3, the credit for m = 5 to Reid, and the remark at the end of Section 5 above.
* **F2.** Section 10: Reid's proven cases for m = 5 are "side ≥ 30" and "scaled copies by λ if and only if λ ≥ 11".
* **F3.** Sheet: say that the "2026" result is reported, without a manuscript, and that it is weaker (some triangle for each odd m); say that Corollary 4 with "for some j" would follow from it, so that the new content for S is the proof and "for all large j".
* **F4.** Sheet: do not write "S is determined up to square factors" (this could be read as a statement on S itself); write "every square class is attained".
* Optional: use the short proof of Lemma 6 (Section 3).

## 8. Accepted wording and status

**Status: partial.** Open: the set S itself; in particular whether 7 ∈ S (among n ≤ 20 undecided: 7, 11, 13, 14, 17, 19); explicit bounds. No impossibility result for general polygons is known.

```latex
\textbf{Every square class is attained.} Let $m=2k+1\ge3$ be odd and let $P_m$ be the straight polyiamond with $m$ cells, that is, $m$ unit
triangles in a row (the trapezoid with legs $1$, parallel sides $k$, $k+1$ and angles $60^\circ$, $120^\circ$). For integers $R,L\ge1$ let
$D(R,L)$ be the trapezoid with legs $R$, parallel sides $L$, $L+R$ and the same angles. There are numbers $R_0,L_0,N_0$, which depend only
on $m$, such that
\begin{itemize}
\item[(i)] for $R\ge R_0$, $L\ge L_0$ the trapezoid $D(R,L)$ can be tiled by copies of $P_m$ if and only if $m\mid R(R+2L)$;
\item[(ii)] for $N\ge N_0$ the equilateral triangle of side $N$ can be tiled by copies of $P_m$ if and only if $m\mid N^2$;
\item[(iii)] for all integers $\lambda\ge\max(R_0,L_0)$ the scaled copy $\lambda P_m$ can be tiled by $\lambda^2$ copies of $P_m$.
\end{itemize}
Parts (ii) and (iii) were conjectured by M.~Reid (2007, reported in \cite{MO}). \emph{Consequently, for every $n\ge1$ one has $nj^2\in S$ for
all sufficiently large $j$}, and the pieces can be chosen convex with at most four sides: write $n=2^{2f}u$ or $n=2^{2f+1}u$ with $u$ odd; for
$u\ge3$ take $m=u$ and $N=2^fuj$ in (ii), and in the second case cut every tile along its axis; for $u=1$ use equilateral triangles or their halves.

\emph{Infinitely many reptile trapezoids.} A polygon is a reptile if it can be divided into at least two congruent polygons similar to it.
Every convex reptile is a triangle or a trapezoid \cite{LacQ}. Heo and Laczkovich \cite{HL} write that ``it is not known, e.g.\ if there are
infinitely many nonsimilar reptile trapezoids other than the parallelograms''. By (iii) there are: every $P_m$, $m\ge3$ odd, is one. For $m=5$
this is in Reid's unpublished result; it already disproves Conjecture~3.8 of the preprint version \cite{Heo}, by which the shorter base of a reptile
trapezoid is not longer than its longer leg. (If $P_m$ tiles one triangle, then it is a reptile; so the result reported in \cite{Sic} would give the
same answer.)

\emph{Proof in brief.} Cut the trapezoid into $R$ rows of unit height and fill them from left to right. A horizontal tile makes one row longer by $m$
unit triangles, so only the lengths modulo $m$ matter. A tilted tile changes $k+1$ consecutive lengths, and it can be used only if these lengths differ
in a prescribed way. In terms of the differences of consecutive lengths, a run of $m-1$ differences equal to $0$ (or to $2$) allows us to move a
value by $m$ places without any other change. So, if there is a long run of zeros, two configurations can be transformed into each other if and only if
they have the same value in the group with generators $g_c$ ($c\in\Z/m$) and the relations $g_c^m=1$ and those of the four tilted tiles. This
group is abelian of order $m^2$; hence there are only the two obvious invariants, one of which expresses the area. A long run of zeros is produced with
the tiles of one direction only. Therefore all rows can be given the same length for all large $R$, whenever the area allows it. Many rows are cut
into blocks of bounded height; triangles are composed of trapezoids.
```

(The sentence on the order of the group is right: order ≤ m² by Lemma 6, ≥ m² by the map g_c ↦ (1,c); the order is not used.)
