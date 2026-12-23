Curated by Paata Ivanisvili

# Hostile audit of `constructor_A2.md` (N230, second part: no congruent convex pentagons; no 2p congruent convex pieces)

Audited file: `constructor_A2.md`, md5 41e6600818e8206ccfb0e282da92a7ce (checked). It uses `constructor_A.md`, md5 c4c5ce80d097a78f03227f585fcfa7e2 (`audit_hostile_A.md`: VALID). Tuesday 22 December 2026, 09:20–09:47 PT.
Read: `constructor_A2.md` (complete), the quoted parts of `constructor_A.md`, `MAIN_READY2.txt`, `code_A2/README.txt` and the three output files. Not opened: every `blind_*` file, `SKETCH.md`, the constructor's programs.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Claim 4 (no dissection into congruent convex pentagons, for any n) | **VALID** |
| Claim 5 (no dissection into 2p congruent convex pieces, p ≥ 5 prime) | **VALID** |
| Claim 6(a) (three kinds of quadrilaterals never occur) | **VALID** |
| Claim 6(b) (n ≡ 2 mod 4: no generic quadrilaterals 60, θ, 120, 180−θ, no triangles with irrational angles) | **VALID** |
| Corollary (n ≤ 20: 1, 2, 3, 4, 6, 8, 9, 12, 16, 18 occur; 5, 7, 10, 11, 13, 14, 17, 19 do not; 15 and 20 not decided) | **VALID** |

I found no gap. The required fixes (Section 5) are credits and the text for the sheet.

## 2. The proof, checked line by line

**Section 1.** (1.a)–(1.c) are correct. In (1.b) the longer side is flat at the other end of the shorter one, so this end is a half vertex.

**Section 2 (Claim 4).** It rests on Lemmas 1.1 and 4.3 and Proposition 3.3 of the first part; I checked again that none of them uses that n is prime.
(P1): s₂ > s₁, s₄, s₅ follows from the trapezoid ABB'O; the wall of the side 5 of T starts with a side 3, which ends at V, and then a side 2 lies along a side 4. Both contradictions are right, also for y = z = 150, where {Y,Y,60} and {Z,Z,60} are possible.
(P2): s₄ = s₅; the side 1 of X lies along the side 3 of T; s₁ > √3s₃ and s₁ > s₂; the angle at V' would be 60 and 120. Correct.
(P3): the two angles 150 at V, the piece X, and U. The ray of the side 1 of U and the side of Δ form an angle 60 with the side 4 of T on the same side of it, so U leaves the half-plane of Δ. Correct.
(P4): the list of the types with d, e is complete (three of them are too many; one of them alone leaves 195 or 225, which is no multiple of 30). All four orders are correct. In the order (a,b,d,c,e) the case |ab| ≤ |cd| is excluded with |ce| < |ea|, which is proved before.
After at most five pieces every case is closed. "Pentagon" means five angles < 180; pentagons with a straight angle are quadrilaterals and belong to Claim 5.

**Section 3 (Claim 6(a)).** 3.1: x is rational for every n, so a side of Δ consists of sides 2 only; the ends 30, 150 give the contradiction. 3.2, 3.3: correct; the inequalities s₁, s₂ > s₄, resp. s₁ > s₂, s₃, are right.

**4.1.** Laczkovich's Theorem 3.3 is quoted correctly (compared with the text of the paper). Niven's theorem leaves r = 1 only. The three rational triangles: n ∈ {x²}, {x², 3x²}, 2n ∈ {x², 3x²}. The parity argument is right.
**4.2.** The list is complete: Proposition 3.2 with Lemmas 4.1, 4.2(b) and Claim 6(a). Lemma 4.2(b) also covers the trapezoids with θ = 80.
**4.3.** 6.1(b) needs only |N| = n > 3. For p ∤ N, 4p | x(N²−2p) and N²−2p is twice an odd number prime to p, so 2p | x. Correct.
**4.4.** Both cases of (4.1) checked; x+|y| = p leads to 2ν² = 3(p−2|y|), resp. 2(x−y) = 3.
**4.5.** The congruences (4.2), the equality case and (4.3) are right; a reversed piece contributes −Im κ to a₄.
**4.6.** Dependent case: x, y are odd and 2p divides x+y or x−y. Independent case: the reduction to a₄' ≥ 0 by the mirror image is right (κ_T is the value of the side a, and η_a = η_d = 1). w = 2pw' because 6p+a₄²−a₁² ≡ 2 mod 4; w' is odd; |α₄|+|α₁| = p. The values of the two types, the exclusion of a₁ ≤ 0, the sign +, the norm v² of X with v odd and |v| < p, the three numbers ϱ and the count 3p ≤ 2p+3 are right.
**4.7, 4.8.** X₀, X₁, p | B, and B ≥ p on each of the three sides (a piece has at most one base on ∂Δ). In the case α₁ = p of 4.7 the matched pieces are mirror images in the common side, and the pairs form p trapezoids 60, 60, 120, 120; Claim 1 applies.
**4.9.** The leading coefficients of the two quadratic equations are not 0. n has valuation 1, so the second factor is divisible by p. Both orders are correct.
**4.10, 4.11.** Lemmas 7.1 and 7.2 use only that p divides n exactly once. Σ|P_j|+Σ|R_j| is 2p, so there are at most two types. The types at a corner of Δ are different, because the numbers χ(e^{iα})^m are different. All three orders of {30,45,120,165} are correct.

## 3. The points of attack

1. *Corners in the interior of sides, equal sides, reflections.* All sides are compared with <, =, >; equality is used only where the two ends coincide, and then the angles at this vertex are tested. The search `corner_all.py` treats all these cases at once.
2. *Counting identities.* Used are (1.1)–(1.3), Lemmas 1.1–1.3 and 2.2 and (2.2)–(2.4) of the first part, all valid for every n. Primality enters only through the valuation 1 of n = 2p at p and through divisibility by p.
3. *p = 5 and p = 7.* The size of p is used only in 3p > 2p+3 (4.6), 4p−(4/3)p² < 0 (4.9), n > 3 (4.3) and p−1 > 1 (4.8); all hold for p ≥ 5. p ∤ 6 is used in the divisibility arguments. Direct search for n = 10 and n = 14: Section 4.
4. *Computer parts.* The file itself needs no computation. Its proofs use Proposition 3.3 and Sections 7.2, 7.3 of the first part, which I repeated in the first audit.
5. *Classification of the convex pentagons that tile the plane.* Not used, and not cited.

## 4. Computations (`code_audit_A2/`, all my own)

| Program | Content | Result |
|---|---|---|
| `forms2.py` (50 digits, random parameters) | all closing equations, η, ℓ, A(s), discriminants, X₀, X₁, ϱ, constants of 2.4 | all confirmed |
| `corner_all.py` (exact directions; linear programs for the sides, floating point) | fills a corner of a large triangle; ALL side vectors at once, with a branch for <, =, > | (P2), (P3), the four orders of (P4), (P1) for y = 121, …, 179: every branch ends after at most 7 pieces. The same for 3.2 and 3.3. Controls (triangle, kite, trapezoids) do not end |
| `corner_orders.py` | the same search for ALL cyclic orders of the angle sets of Proposition 3.3 ({60,120,x,y,z} in steps of 5 degrees), a control of Lemma 4.3 | 110 sets, 1115 orders: the search ends for 1111; the other four are exactly of the kinds that Lemma 4.3 excludes by a count along a whole side of Δ or by the balance (1.1) (checked by the program) |
| `arith.py` (exact, ℚ(√3)) | all (a₁,a₄) for 5 ≤ p ≤ 43 in 4.6–4.9; compositions of a side for small p; 4.3, 4.4; all sets of at most two types in 4.11 | no exception; in 4.11 only {(D,1),(D',1)} for 30, 45, 120, 165 remains, which needs 3 ∣ n |
| `triangles_2p.py` (40 digits) | remark in 4.1, n = 2p, p ≤ 31: all 22 triangles with rational angles that the count of angles leaves (16 with unequal numbers of the free angles, 3 sporadic, 3 classical) | L is never a sum of at most n sides |
| `tiler.cpp` (floating point) | no number theory: one side of Δ is a sum of x_j sides, so L² = nA(s) leaves finitely many shapes; exhaustive filling. 60 cyclic orders: all quadrilaterals of Claim 2 with prescribed angles, and nine generic θ | n = 10: 110 shapes, n = 14: 213 shapes, **no dissection**. n = 22 (without 60, 60, 120, 120): 430 shapes, none. n = 7, 11, 13: none. n = 3, 6, 12: the known ones are found. For information: n = 15: 235 shapes, none; n = 20 (without 60, 60, 120, 120): 339 shapes, none |
| `tri_del.cpp` + `enum.cpp` (exact) | pentagons with arbitrary angles: dual graphs from triangulations by deletion of edges | n = 9, 10, 11, 12, 13: 1, 4, 36, 215, 1193 marked graphs; no possible pentagon (for n = 9 four systems of lengths, all with s₂ = s₁ in (P1) or s₁ = s₄ in (P2)). The constructor's counts agree |

The first run of `corner_all.py` seemed to leave branches of (P2), (P3) open. The reason was the order of the search (open pockets were never visited); with the oldest vertex first all branches end. *For information (numerical, not a proof):* for n = 15 the direct search, Claim 4 and Beeson's exclusion of N = 15 for triangles (Section 7 of his paper) leave only the generic quadrilaterals 60, θ, 120, 180−θ, and there N₁N₋₁ = 45 with the factors 5 and 9 (a factor 15 = n is excluded as in 6.2).

## 5. Fixes

*Required (credits and the text for the sheet; no proof changes).*
**R1.** Triangles, Section 4.1 and Section 7: say that the case n = 2p follows at once from Beeson, arXiv:1812.07014v4, Corollary 1: if the angles are not rational multiples of 180, then N = m²ab for the sides a, b of the tile at the angle 60 or 120 (coprime integers ≥ 2). For N = 2p this gives {a,b} = {2,p} and c² = (p∓1)²+3, impossible for p ≥ 5. Claim 6(b) for triangles follows too: if ab is even, then 8 | ab. So for triangles Claims 5 and 6(b) are known in substance.
**R2.** Claim 4: mention that P. Majer asked (comment of 3 May 2025 at MathOverflow 491729) whether a triangle can be dissected into congruent m-gons with m > 4, and that RavenclawPrefect answered that for convex pieces neither an example nor a proof of impossibility was known. Claim 4 answers this for the equilateral triangle. Also known: a triangle is not a union of fewer than nine convex pentagons (Mathematics Stack Exchange 5083351, July 2025), and for k ≥ 6 a triangle is not a union of convex k-gons, congruent or not: B. Bernheim, Th. Motzkin, *A criterion for divisibility of n-gons into k-gons*, Comment. Math. Helv. 22 (1949), 93–102, Theorem 5 (read in the original; footnote 8 there gives the credit to P. Mahlo, dissertation, Halle 1908). This also contains the count of Lemma 1.1, in another form (Lemmas 1–3 there). So only k = 5 in Claim 4 is new.
**R3.** The text proposed in Section 9 replaces the one of the first part and must contain its fixes: convex pieces are polygons (credit), Beeson's coloring equation, and the case "all pieces have the same type or one of two types". See Section 7.

*Optional.* **O1.** In 4.11 the orders 30,45,165,120 and 30,120,45,165 with all κ_T = 1 are excluded faster: the values ζ, resp. −ζ, have no partner. **O2.** 2.4: "one of d, e alone" could be excluded explicitly (195 and 225 are not multiples of 30).

## 6. Literature and novelty

*Searched* (09:26–09:44 PT): Laczkovich 2012 (Section 3 with Theorem 3.3 and its proof); Beeson, arXiv:1812.07014v4 (Section 2, Theorems 2, 7, Corollary 1, Tables 1, 2); Beeson–Roşu (Theorem 3); Rao–Ren–Wang, arXiv:2001.03289 (introduction; they announce, for a further paper "in preparation", that no convex pentagon tiles a rectangle: quoted correctly); arXiv API (four queries on congruent pentagons); four web searches; Friedman's page Math Magic, April 1999; MathOverflow 424893, 488829, 491729 with answers and comments; Mathematics Stack Exchange 3922559, 5083351; the index of the series that contains He's manuscript (12195 papers): nothing on congruent pentagons in a triangle.
*Verdict:* Claim 4: **new as far as I can tell**. Claim 5: **new as far as I can tell** for quadrilaterals; known in substance for triangles (R1; for N = 10 and 14 also Beeson's Tables 1 and 2). Claim 6: new as far as I can tell for quadrilaterals, known in substance for triangles.

## 7. Wording accepted for the sheet (replaces Section 8 of the first audit)

```latex
\begin{theorem*}[congruent convex pieces]
(a) An equilateral triangle cannot be divided into congruent convex pieces with five or more sides, for any number of pieces.\\
(b) Let $p\ge5$ be a prime number. An equilateral triangle cannot be divided into $p$ or into $2p$ congruent convex pieces.\\
Reflected copies are allowed, and the pieces need not meet edge to edge.
\end{theorem*}
\noindent So $7,11,13,14,17,19$, the numbers up to $20$ that are undecided for general pieces, are impossible with convex pieces. For $n\le20$ convex pieces exist
for $n=1,2,3,4,6,8,9,12,16,18$; they do not exist for $n=5,7,10,11,13,14,17,19$; the numbers $15$ and $20$ are undecided.

\smallskip
\noindent\emph{Credits.} Finitely many convex pieces are automatically polygons, because any two of them are separated by a line \cite{QA5,He5}. For triangular pieces (b) is due to
Beeson \cite{Bee2} (for $2p$ it follows at once from Laczkovich's list of the possible triangles \cite{Lac12} and Corollary~1 of \cite{Bee2}). For $5$ pieces (b) was obtained by
Z.~He \cite{He5}. (Both are preprints.) Six or more sides are impossible also for pieces that are not congruent (P.~Mahlo 1908; B.~Bernheim and Th.~Motzkin
\cite{BM49}). Whether a triangle can be divided into congruent $m$-gons with $m>4$ was asked by P.~Majer in 2025 \cite{MO2}. Part (a) for five sides, and part (b) for four sides and more than five pieces, are new as
far as we can tell.

\smallskip
\noindent\emph{Idea of the proof.} Counting angles shows, for every number $n\ge2$ of pieces, that the pieces have at most five sides, and that their angles in degrees are
$\{60,120,\theta,180-\theta\}$ or one of nine other sets for quadrilaterals, and $\{60,120,x,y,z\}$ with $x+y+z=360$ or one of two other sets for pentagons. For pentagons the pieces
near a corner of the triangle are forced, and after at most five pieces a corner with a large angle would lie in the interior of a side of another piece, two angles would not fit, or a
piece would leave the triangle. For quadrilaterals let $\chi$ be a homomorphism from the group of directions to the roots of unity with $\chi(-1)=-1$ and $\chi(e^{2\pi i/3})=1$. If we
add $\chi(\text{direction})\cdot\text{length}$ over the boundaries of all pieces, everything inside cancels, and the sides of the triangle give $3L$, where $L$ is the side of the
triangle. (For triangular pieces with an angle $60$ and values $\pm1$ this is the coloring equation of Beeson \cite{Bee2}.) For the angles $60,\theta,120,180-\theta$ in this order,
$\theta\le90$ and $\theta\ne30,60,80,90$, this gives two integers $N_1,N_{-1}$, sums of $n$ signs, with $N_1N_{-1}=3n$. If $n=2p$, both are even, which is impossible modulo $4$. If $n=p$, one
of them is $p$, so all its signs are equal; then three angles $120$ meet at one inner vertex, all other vertices except the corners of the triangle are of two kinds, and the lengths
along the segments of the dissection contradict the shape of the pieces. For the remaining special angles the equation $L^2=nA$ is used modulo $p$, where $A$ is the area of a piece in
units of the equilateral triangle with side $1$. It shows that all pieces have the same value of $\chi$ on corresponding sides (or that there are only two kinds of pieces), which
contradicts the angles at the vertices or the lengths along the segments; or that each side of the triangle contains at least $p$ sides of pieces, which is too much; or that a non-trivial integer relation between
the side lengths has too many terms to occur along a segment. In the last case only trivial relations occur, so the shape of the pieces could be varied, and this is impossible by the
equality case of Minkowski's inequality for mixed areas. Three finite steps (the list of angles of pentagons, and norms of algebraic numbers for quadrilaterals with angles that are
multiples of $15$ or $20$) were done by exact computation, twice and independently. For $n=5$ and $n=7$ a complete enumeration of the combinatorial types gives a second proof.

\smallskip
\noindent\textbf{Still open.} The numbers $15$ and $20$ and further composite numbers of convex pieces, and all questions about non-convex or disconnected pieces, in particular whether
$7\in S$.
```
New entries: `Lac12` = M. Laczkovich, *Tilings of convex polygons with congruent triangles*, Discrete Comput. Geom. 48 (2012), 330–372; `BM49` = B. Bernheim, Th. Motzkin (see R2); `MO2` = MathOverflow question 491729 (2025), comment of P. Majer to the answer of RavenclawPrefect. The nine sets and the two sets of angles should also be on the sheet or be referred to. The problem stays partial, because the source allows disconnected pieces.
