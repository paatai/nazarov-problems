Curated by Paata Ivanisvili

# Hostile audit of `constructor_A.md` (N230: no prime number p ≥ 5 of congruent convex pieces of an equilateral triangle)

Audited file: `constructor_A.md`, md5 c4c5ce80d097a78f03227f585fcfa7e2 (checked). Tuesday 22 December 2026, 07:33–08:05 PT.
Read: `constructor_A.md` (complete), `MAIN_READY.txt`, the sheet N230. Not opened: every `blind_*` file, `SKETCH.md`, the constructor's programs. After my own programs had finished I looked at `code_A/README.txt` and the first 60 lines of `code_A/output_enumeration.txt`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Claim 1 (for every prime p ≥ 5 there is no dissection into p congruent convex polygons) | **VALID** |
| Claim 2 (at most five sides; list of the possible angles, for every n ≥ 2) | **VALID** |
| Claim 3 (n = 7 and n = 5 by enumeration) | **VALID**; repeated with an independent program, all counts agree |
| Corollary (the primes that occur are 2 and 3) | **VALID** |

I found no gap. The required fixes (Section 6) concern credits and one sentence of the proposed sheet text; no proof changes.

## 2. The proof, checked line by line

**Section 1.** F = n(k−4)+1+E and H = n(6−k)−3−2E: derived again; the count includes vertices in the interior of a side (flat pieces). Walls: a wall is a union of complete sides on both sides, because at an interior vertex exactly one of its two sides is flat and at an end no piece is flat along it. (1.3) and (1.4) follow. Lemma 1.2: the deformed pieces fit together because (1.2) keeps the two sides of each wall equal and the order of the vertices on a wall is kept for small ε. The area identity gives A(s,w) = A(w) = 0, and the equality case of Minkowski's inequality gives w = 0. The mixed area is the polarization of A because both polygons have the same directions of sides and positive side lengths. Correct.

**Section 2.** I derived rule (a) of Lemma 2.1 separately for direct and for reflected pieces, the consistency at half vertices (the flat piece needs the product −1) and on ∂Δ, and (2.2)–(2.4). Lemma 2.2: the count of negative sides along the rays at a vertex is right for all three kinds of vertices. Lemma 2.3: the parity argument is right.

**Section 3.** Propositions 3.1 and 3.2: I went through all cases by hand (family (3.5), family A_{r,k}, cases I.1–I.3, II.1–II.5) and found no missing case. Proposition 3.3: the reduction to linearly independent types with value > 1, and Steps 2 and 3, are right; computation repeated (Section 4). One of the two-parameter families that satisfy the equations, {2e₅+e₄, e₁+e₂+e₃}, forces α₅ = 180° and is excluded; the other one is 𝓕₅.

**Section 4.** Lemmas 4.1–4.3: all vertex types listed there were derived again. In Lemma 4.3 the exclusion of the orders (a,b,c,d,e) and (a,b,c,e,d) of 30, 90, 120, 135, 165 is correct (projections on the side ab, and d, e only at full vertices).

**Section 5 (triangles).** Self-contained: no result of Beeson is used. (T0), the two sign arguments N₁N₋₁ = ±3p, and all exceptional angles were derived again. One of the two equations in (T1), N₋₁(a+b+c') = 3L, is Beeson's "coloring equation" M(a+b+c) = 3X (arXiv:1812.07014v4, Theorem 1); his proof uses the parity of the directions, which is Example A of the file with values ±1. The file mentions the equation in its Section 11. See R4.

**Sections 6, 7.** 6.1–6.4 and 7.1: every relation (1.2) was split again into its rational and irrational parts; the contradictions with (1.3) or with Lemma 1.2 are right, also in the boundary case x+y = p for θ = 30. In 6.2 the replacement of Q by its mirror image is harmless, because the value of κ_T refers to a side with η = 1 before and after. 7.2, 7.3: the reduction modulo primes over p is right: p is unramified in both fields, the coefficients are integral, and the reduced basis stays a basis.

**Section 8.** 8.1: the map φ on the unmatched pieces, the alternating turns, and the case y = z = 150. 8.2: a = 3, b = 1, then t = 0 for all walls. 8.3: parity, 3 | λ (reduction modulo √3 in ℤ[e^{iπ/6}], where complex conjugation is x ↦ x³ on the residue field with nine elements), λ ≥ 3p against (8.6), (8.7); I checked all cases of θ₁, θ₂. 8.4: Lemma 8.4 and both conclusions. All correct.

**Section 9.** The dual graph is simple and 3-connected, since two pieces meet in a segment without vertices in its interior. The enumeration is complete.

## 3. The points of attack

1. *Not edge to edge; corners in the interior of a side.* Covered: "flat" pieces and walls are built for this. The identity (2.2) was tested on a dissection into six right trapezoids (three direct, three reflected) that is not edge to edge.
2. *Reflections.* Covered by the second formula in Lemma 2.1(a) and by R in (2.2).
3. *Triangular pieces.* M. Beeson, arXiv:1812.07014v4 (7 November 2026): an equilateral triangle cannot be cut into N congruent triangles if N > 3 is prime. It is a preprint (arXiv shows no journal reference); the author states that all theorems are formalized in a proof assistant. The same statement is Theorem 3 of M. Beeson and G. Roşu, arXiv:2607.23453, which refers to it. The audited proof does not depend on either.
4. *Curved boundaries.* Excluded automatically, see Section 5, A1.
5. *Where primality is used.* From N₁N₋₁ = ±3p it follows that one factor is ±p (Section 5, 6.2); p | x²−y² gives p ≤ x+|y| (6.3, 6.4); in 7.2, 7.3, 8.4 the reduction modulo p; in 8.2, 8.3 p | r₁ or p | r₂, and p | λ. For composite n these steps fail, as they must: for the n = 3k² kites, formula 6.3 gives λ² = 3n = 9k² with y = 0.
6. *Finite computations.* All repeated with my own programs, see Section 4.

## 4. Computations (`code_audit_A/`)

| Step | Constructor | Audit |
|---|---|---|
| Prop. 3.3, Steps 1–3 (`pentagon.py`, fractions; certificates verified exactly) | nine families; 365 sets of angles; exceptions: two sets and four sets in 𝓕₅ | the same nine families, 365 sets, the same six exceptions |
| 7.2 (`fields.py`, own exact arithmetic) | norms ±72, ±8 | −72, −72, −8, 72 |
| Lemma 7.2 | for each of six orders some resultant has the norm ±2^α3^β | confirmed (5, 3, 4, 3, 2, 4 of the 6 resultants) |
| Lemma 8.5(i) | gcd of the numerators 1 | 1 in all four cases; denominators and pivots only 2, 3 |
| Lemma 8.5(ii) | no exception | 130 vectors δ for each of the two orders, no exception |
| Formulas of Sections 6–8 (`forms.py`, random parameters, 50 digits) | symbolic | all confirmed |
| Certificates in 3.2, II.4 (`small_checks.py`, exact) | four | confirmed |
| Props. 3.1, 3.2 (`scan34.py`; floating-point linear programs, a test and not a proof) | multiples of 180/N degrees: all N ≤ 120 with 3 ∣ N (k = 4), fifteen values N ≤ 60 (k = 3) | all N with 3 ∣ N, N ≤ 180 (k = 3) and N ≤ 66 (k = 4): exactly the listed sets |

Claim 3 (`enum.cpp`: graphs from the generator plantri 5.5 instead of edge flips; unknown lengths for all segments; exact simplex method):

| n, k | marked graphs | flat patterns | possible angles | also possible lengths |
|---|---|---|---|---|
| 5, 4 | 26 | 55 | 332 | 0 |
| 5, 3 | 1448 | 215 | 44 | 2 |
| 7, 4 | 1893 | 18484 | 84735 | 1 |
| 7, 3 | 286748 | 27753 | 95965 | 206 |
| 5 and 7, 5 | 0 | – | – | – |

These are the constructor's numbers. For every surviving system the angles are determined, and no polygon with these angles satisfies the forced relations between the sides (`survivors.py`). Controls: the program finds the kites, the three trapezoids and the triangles 30, 30, 120 for n = 3, and the equilateral triangles for n = 4. Pentagons: no graph for n = 8, one graph with four length systems for n = 9, as stated in Section 9 of the file.

## 5. Remark of the auditor

**A1. Convex pieces are polygons** (known: question 3922559 on Mathematics Stack Exchange, 2020; He, Section 2). *If a triangle is the union of n convex sets with interior points and pairwise disjoint interiors, then their closures are polygons.* Proof: for i ≠ j let H_ij be a closed half-plane that contains T_i and whose complement's closure contains T_j. The set Δ ∩ ⋂_jH_ij is convex and contains T_i, and no interior point of it belongs to another T_j; so it equals the closure of T_i. ∎ So Claims 1–3 hold for arbitrary convex pieces, and pieces with curved boundaries need not be excluded by hypothesis.

## 6. Fixes

*Required (credits and wording on the sheet and in Section 11; no proof changes).*
**R1.** Credit the author of question 3922559 (RavenclawPrefect, 2020): convex pieces are polygons, pieces have at most five sides when n = 5, and no triangle is the union of five convex pentagons. (In a comment on MathOverflow 491729 the same author states that pentagons need at least nine pieces, which agrees with Section 9.)
**R2.** Cite He's manuscript correctly: Zixuan He, *No equilateral triangle splits into five congruent convex pieces*, 10 December 2026, unrefereed; now paper WRS-P006018, version 1, in the series of "World Research State" (this is what WRS stands for on the page); moved there from Zenodo, DOI 10.5281/zenodo.25035492 kept for lookup. The full text is available. He settles quadrilaterals by enumeration, takes triangles from Beeson–Roşu, and pentagons from the answer of 2020.
**R3.** In the proposed sheet text, "every nontrivial integer relation between the side lengths has more than p terms, or … all signs are equal" is not exact: for θ = 30 a relation with exactly p terms has to be excluded separately, and case (P2) uses a different estimate. See the wording in Section 8.
**R4.** The sheet text must credit the sign argument: for triangular pieces with an angle 60 and values ±1 the identity is the coloring equation of Beeson, and his proof is the same argument in this case. Section 11 of the file mentions this, the proposed sheet text does not. Included in Section 8.

*Optional.* **O1.** State Claim 1 for arbitrary convex pieces (A1). **O2.** Section 5 of the file: say in the first line that no result of Beeson is used. **O3.** For n ≤ 3 one can cite B. Basit and Z. Lángi, *On monohedral tilings of a regular polygon*, Aequationes Math. (2023), arXiv:2109.14264, Remark 5: their description of the tilings of a regular polygon by at most three congruent topological discs also holds for the equilateral triangle (stated there without a written proof).

## 7. Literature and novelty

*Searched* (07:47–08:04 PT): arXiv API (five queries: the papers of Beeson and coauthors; "congruent", "convex", "equilateral triangle"; dissections and tilings of the equilateral triangle by congruent pieces; "congruent convex"; "monohedral"); six web searches; Crossref; questions 3922559 and 1838617 on Mathematics Stack Exchange with all answers; He's manuscript, complete; the complete index of the series that contains He's manuscript (12195 papers of the same author up to 22 December 2026; titles and questions searched by key words, the six closest abstracts read): no later paper on 7 pieces, on prime numbers of pieces, or on congruent convex pieces of the equilateral triangle. WRS-P003997 there ("balancing obstruction") concerns the numbers of sides only; its identity is the count of Lemma 1.1. The lists of works that cite Beeson's paper could not be obtained (request limits). In Beeson's paper I read the introduction, Section 2 and the statements of the theorems on prime N, in Beeson–Roşu the abstract and Theorem 3. The papers on squares that the file cites (Rao–Ren–Wang; Maldonado–Roldán-Pensado; Yuan–Zamfirescu–Zamfirescu) I did not read.
*Known:* triangles, all primes (Beeson); n = 5 (He, unrefereed); at most five sides; the method of Section 9 (He; before him Maldonado and Roldán-Pensado for squares, as He states). For k = 3 a sharper list of angles is known (Laczkovich 1995, 2012, as the file says). *Not found anywhere:* any exclusion of a number n ≥ 7 of congruent convex pieces with at least four sides, or the angle lists for k = 4, 5. This agrees with the last public statements that I found: MathOverflow 424893 (question of 2022, answer of August 2025: no partition of any triangle into 7 congruent polygons is known) and the comment of May 2025 at 491729 (no dissection of a triangle into congruent convex m-gons with m > 4 has been described, and none has been proven impossible).
*Verdict:* Claim 1 for k ≥ 4 and p ≥ 7, Claim 2 for k = 4, 5, and Claim 3 for n = 7: **new as far as I can tell**.

The remark that 10, 14, 15 are the smallest open numbers for convex pieces is consistent with the known dissections: the pieces of the known dissection into 15 parts (P. Guzenko, 2020) are far from convex (figure checked).

## 8. Wording accepted for the sheet

```latex
\begin{theorem*}[no prime number of convex pieces]
Let $p\ge5$ be a prime number. An equilateral triangle cannot be divided into $p$ congruent convex pieces (reflected copies are allowed, and the pieces need not
meet edge to edge). In particular $7,11,13,17,19$ are impossible with convex pieces. The prime numbers that occur for convex pieces are $2$ and $3$.
\end{theorem*}
\noindent Finitely many convex pieces are automatically polygons, because any two of them are separated by a line \cite{QA5,He5}. For triangular pieces the theorem is
due to Beeson \cite{Bee2}, and for $p=5$ to Z.~He \cite{He5} (both are preprints). For pieces with at least four sides and $p\ge7$ it is new as far as we can tell.

\smallskip
\noindent\emph{Idea of the proof.} Counting angles shows, for every number $n\ge2$ of pieces, that the pieces have at most five sides, and that their angles in degrees are
$\{60,120,\theta,180-\theta\}$ or one of nine other sets for quadrilaterals, and $\{60,120,x,y,z\}$ with $x+y+z=360$ or one of two other sets for pentagons. Let $\chi$ be a
homomorphism from the group of directions to the roots of unity with $\chi(-1)=-1$ and $\chi(e^{2\pi i/3})=1$. If we add $\chi(\text{direction})\cdot\text{length}$ over the
boundaries of all pieces, everything inside cancels, and the sides of the triangle give $3L$, where $L$ is the side of the triangle. (For triangular pieces with an angle $60$ and
values $\pm1$ this is the coloring equation of Beeson \cite{Bee2}.) For the angles $60,\theta,120,180-\theta$ in this order,
$\theta\le90$ and $\theta\ne30,60,80,90$, this gives two integers $N_1,N_{-1}$, sums of $n$ signs, with $N_1N_{-1}=3n$. If $n=p$ is a prime, one of them is $p$, so all its signs
are equal; then three angles $120$ meet at one inner vertex, all other vertices except the corners of the triangle are of two kinds, and the lengths along the segments of the
dissection contradict the shape of the pieces. For the remaining special angles the equation
$L^2=pA$ is used modulo $p$, where $A$ is the area of a piece in units of the equilateral triangle with side $1$. In most cases it shows that all signs are equal, which is impossible, or that a non-trivial integer relation between the side lengths
has too many terms to occur along a segment of the dissection. In the second case only trivial relations occur, so the shape of the pieces could be varied, and this is
impossible by the equality case of Minkowski's inequality for mixed areas. Some orders of the angles need separate arguments. Three finite steps were done by exact computation, twice and independently. For $n=5$ and $n=7$ a
complete enumeration of the combinatorial types gives a second proof.

\smallskip
\noindent\textbf{Still open.} Composite numbers of convex pieces (the smallest undecided ones are $10$, $14$, $15$), and all questions about non-convex or disconnected pieces, in
particular whether $7\in S$.
```
The list of the nine sets and of the two sets (Claim 2) should also be on the sheet or be referred to.
*Sentences on the present sheet that have to change:* in "What remains open": "For convex pieces 5 is impossible, and we know of no other excluded value"; in "Best known results now": the list of impossibility results for special pieces; in the item on five convex pieces: a pointer to the theorem. The source allows disconnected pieces, so the problem stays partial; "n = 7 remains open" stays true for the question of the source.
