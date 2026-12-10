STATUS (2026-12-10 04:30 PT): VERIFIED (hostile A + blind A) → N230 PARTIAL (modest): no new admissible n; certified impossibility for grid-aligned pieces (side 7: n = 7 cell-made, n = 7, 14, 42 tile-made, n = 21 one pass; side 11: n = 11 cell-made); no grid-aligned heptiamond tiling of side ≤ 42. See AUDIT.md.

# NOTE — W001-Q2 / N230: dividing an equilateral triangle into n congruent (possibly disconnected) polygons

Locked note (note-writer pass, 2026-12-06). Other roles: read this first. Constructor A's work is in `constructor_A.md`
(code in `code_A/`).

## 1. Source (verbatim)
F. Nazarov, "Unsolved problems", web page, Univ. of Wisconsin (undated; Internet Archive captures 2006-09-02, 2008-08-28,
2010-06-16, byte-identical), problem 2, anchor `#pr2`
(https://web.archive.org/web/20080828193020/http://www.math.wisc.edu/%7Enazarov/unsolvedbody.html):

> 2) Divide a triangle into congruent pieces
>
> For which integer n is it possible to divide an equilateral triangle into n congruent polygons (not necessarily connected)?

Catalogue: `catalog/papers/W001.md` (W001-Q2); openness: `catalog/openness/W001_unsolved_page.md` (STILL OPEN);
problem sheet: `problems/N230-dividing-an-equilateral-triangle-into-n-congruen/problem.tex`.

## 2. Precise statement
Let $\Delta$ be a closed equilateral triangle. $n\ge1$ is **admissible** ($n\in S$) if $\Delta=P_1\cup\dots\cup P_n$ where
- each $P_i$ is a finite union of closed (non-degenerate) polygons, not necessarily connected;
- the $P_i$ have pairwise disjoint interiors;
- $P_i=\varphi_i(P_1)$ for an isometry $\varphi_i$ of $\mathbb R^2$ (one isometry per whole piece; reflections allowed).

**Problem.** Determine $S$; in particular, is $7\in S$?

Interpretation fixed here: reflections are allowed (the page says "congruent"); pieces may touch along boundaries.
Equal area alone is not enough (congruence of the whole piece is required).

**Grid search families** (used by the constructors; restricting to them is a restriction of the problem, not a reformulation).
Side length $s\in\mathbb N$; $\Delta_s$ = triangle of side $s$ in the unit triangular grid ($s^2$ unit cells:
$s(s+1)/2$ "up", $s(s-1)/2$ "down"). $G$ = full symmetry group of the triangular tiling (wallpaper group p6m).
- $F_{\rm unit}(s,n)$: pieces are unions of unit cells of $\Delta_s$, all $\varphi_i\in G$ (needs $n\mid s^2$).
- $F_{\rm bary}(s,n)$: each unit cell is cut into its 6 barycentric 30-60-90 triangles ("tiles"; the kisrhombille
  tiling, $6s^2$ tiles in $\Delta_s$); pieces are unions of tiles, all $\varphi_i\in G$ (needs $n\mid 6s^2$).
  $G$ acts simply transitively on tiles, so $F_{\rm bary}$ contains $F_{\rm unit}$ and all pieces made of half-cells,
  third-cells, propellers etc. that are moved by grid symmetries.
- Note: a union of tiles can in principle be carried onto a union of tiles by an isometry outside $G$; such
  dissections are outside these families.

## 3. Known results (sources checked 2026-12-06)
- Trivial: $k^2,2k^2,3k^2,6k^2\in S$; $n\in S\Rightarrow nk^2\in S$ (cut each of $k^2$ small triangles).
- M. A. Patrakeev, Amer. Math. Monthly 124 (2017), 547: $5\in S$, pieces disconnected. From the published figure
  (Math.SE 1838617): side-5 grid; five up-cells are barycentrically subdivided, each split into two 3-tile "propellers"
  (alternate tiles); each piece = 4 whole unit cells + 2 propellers. So it lies in $F_{\rm bary}(5,5)$.
  Math.SE 1838617 (question) states $5k^2,10k^2\in S$.
- P. Guzenko (Math.SE 1838617, answer of 30 May 2020): $15,30\in S$. From the figure: side-5 grid, barycentric tiles;
  $\Delta$ = 3 congruent parts, each cut into 5 congruent pieces (15 pieces of 10 tiles); halving gives 30 pieces of
  5 tiles. So it lies in $F_{\rm bary}(5,15)$, $F_{\rm bary}(5,30)$.
- MathOverflow 267095 (O. Cunningham, 2017; answers to 2019): the straight pentiamond (isosceles trapezoid of 5 unit
  cells) tiles the side-30 triangle (exhaustive search: no tiling for sides 5–25); hence $5k^2$ simply connected
  congruent quadrilaterals for $k\ge6$ (Math.SE answer of 2021). T. Chow reports (MO 267095) that M. Reid stated in a
  2007 talk, unpublished: the pentiamond tiles all triangles of side $\ge30$ divisible by 5, and the straight
  heptiamond tiles some equilateral triangle. Explicit tilings are now public (unrefereed): T. Sirgedas (Math.SE 2215781, 2021)
  tiled a 21-row trapezium (bases 203, 224) that pads and stacks to a 1-1-1-2 trapezoid, three of which form a triangle. G. Sicherman's
  page "Tiling a Triangle with a Polyiamond" (revised 2026-11-29) reports that C. Cain (Nov. 2026) tiled every triangle whose side is a
  multiple of 7 and $\ge252$. Hence $7j^2\in S$ for all $j\ge36$. Sirgedas also reports, by SAT solver, no straight-heptiamond tiling of
  side $\le49$. The same page confirms the pentiamond statement (every side $\ge30$ divisible by 5). [Corrected by the coordinator
  after hostile audit A, 2026-12-10.]
- Triangular tiles only (do not settle the polygon question):
  - Laczkovich, Discrete Math. 140 (1995), Thm 3.3: for nonzero integers $x,y$ with $x+2y\ne0\ne y+2x$ there is
    some $k$ with $|xy(x+2y)(y+2x)|k^2\in S$ ($k$ not explicit). Squarefree parts obtained include
    5, 6, 10, 13, 14, 15, 21, 30, 35, 39, 55, 65, 66, 70, … (e.g. $x=3,y=2$ gives $336=21\cdot4^2$).
    Explicit example: $2469600=14\cdot420^2$ triangles with sides 7, 8, 13.
  - Feng–Liu–Pan–Tian, arXiv:2405.11132: $n>3$ is a tiling number ($nk^2$ congruent triangles for some $k$) iff one of
    $\pm ny^2=x(x-1)(x+3)$ has positive rank.
  - Beeson, arXiv:1811.09723: no triangle can be cut into 7 or 11 congruent triangles; arXiv:1812.07014 (v4, 2026,
    Lean-formalized): an equilateral triangle cannot be cut into a prime number $N>3$ of congruent triangles;
    Beeson's explicit tiling: $10935=15\cdot27^2$ triangles.
- Openness: G. Damásdi, blog "Unusual tilings", 15 May 2025: "The question is already open for n=7. I tried running a
  SAT solver to find solutions but no luck so far." (No details of the grids tried are given; checked the post and
  its two comments.) Latest Math.SE answer (2 Aug 2025) only gives new 6-piece dissections.
- Status: $S\supseteq\{1,2,3,5,6,10,15,30\}\cdot\{k^2\}$, plus Laczkovich multiples, plus $7j^2$ for $j\ge36$ (public unrefereed straight-heptiamond tilings). Open for $n\le 20$:
  7, 11, 13, 14, 17, 19; also e.g. 21, 22, 23, 26, 28, 29, 31, 33, 34, 35, 37–39, 41, 42, … No impossibility
  result is known for polygonal or disconnected pieces.

## 4. Case split / sub-questions
- (A) $n=7$ itself (most wanted). Natural families: $F_{\rm unit}(7j,7)$, $F_{\rm bary}(7j,7)$.
- (B) Squarefree part 7: $7j^2$ with $2\le j\le35$ (e.g. 28, 63) is open; $7j^2$ for $j\ge36$ is in $S$ by public
  (unrefereed) straight-heptiamond tilings (Section 3).
- (C) Other new $n$ with smaller pieces on the side-$q$ barycentric grid, by analogy with Guzenko's
  $30=6\cdot5$ (5-tile pieces on side 5): $n=6q$ with $q$-tile pieces ($q=7$: $n=42$; $q=11$: 66; $q=13$: 78),
  $n=3q$ ($2q$-tile pieces; 21), $n=2q$ ($3q$-tile pieces; 14). All of 14, 21, 42, 66, 78 are currently open.
- (D) A general construction (all primes $q$, or all $n$ up to squares).
- (E) Finite impossibility for precisely defined grid families (computer-verified), clearly labelled as not settling
  the question.
Tractability: (E) for small grids and (C) look tractable by SAT/exact cover; (A) on $F_{\rm bary}(7,7)$ is a large SAT
instance; (D) is speculative.

## 5. Forbidden / false routes
- Area/divisibility gives no obstruction for any $n$.
- Coloring and Conway–Lagarias tiling-group invariants need a fixed tile; here the tile is a variable. They can only
  be used inside a fixed search family.
- Triangle-only impossibility (Beeson; elliptic-curve criterion) does not transfer to polygons/disconnected pieces.
- $S$ is not known to be closed under products, nor under $n\mapsto2n$ or $3n$ (a further split of each piece is
  needed; it works only when each piece itself splits into congruent parts).
- In grid families, the up/down orientation count is a constraint, not an obstruction (see ledger, L1).
- Numerical "near misses" (equal areas, coordinates in floating point) prove nothing; every dissection must pass an
  exact checker (coordinates in $\mathbb Q(\sqrt3)$, exact areas, interior-disjointness, union $=\Delta$, explicit
  isometries $\varphi_i$ with $\varphi_i(P_1)=P_i$).

## 6. Claims ledger (constructor A; details and proofs in constructor_A.md)
None of the items below settles whether $7\in S$ (or any other open $n$). All are statements about precisely
defined finite search families.
- L1 [proved] Orientation identity in $F_{\rm unit}(s,n)$: if $P_1$ has $a$ up- and $b$ down-cells and $p$ (resp.
  $q$) of the $\varphi_i$ preserve (resp. swap) cell orientation, then $s=(p-q)(a-b)$. Barycentric analogues for the
  three non-trivial characters of $D_6$ (constructor_A.md, Lemma 9.1). These are constraints, not obstructions.
- C1 [proved, computer; DRAT-certified] $F_{\rm unit}(7,7)=\emptyset$.
- C2 [proved, computer] $F_{\rm bary}(7,n)=\emptyset$ for $n\in\{7,14,21,42\}$: the side-7 triangle with its 294
  barycentric tiles has no partition into 7, 14, 21 or 42 congruent unions of tiles moved by grid symmetries. DRAT
  proofs checked by drat-trim for all four $n$; $n=7$ also confirmed by an independent encoding with a different
  solver.
- C2' [proved, computer; solver only] $120^\circ$-symmetric (orbit type $1+3+3$) and mirror-symmetric 7-piece
  dissections of the side-14 barycentric grid do not exist; the tilted lattice triangles $T_v$ (vertices $0,v,Rv$) of
  area 7 ($n=7,14,21,42$), 13 ($n=13,26$), 19 ($n=19$) and 21 ($n=21$) cells admit no dissection into $n$ congruent
  unions of faces of the $G$-invariant line arrangement used (constructor_A.md Section 5).
- C3 No new dissection was found, so there is nothing new to verify. The exact checker (arithmetic in
  $\mathbb Q(\sqrt3)$) passes the calibration dissections ($n=5,10,15,30$ on side 5; the straight-pentiamond tiling of
  the side-30 triangle).
- C4 [proved, computer] Calibration: the SAT model recovers 5, 10, 15, 30 on $F_{\rm bary}(5,\cdot)$, and the
  polyiamond tiler recovers the known pentiamond facts.
- P1 [proved, computer] Polyiamond route to $7k^2$: no heptiamond tiles an equilateral triangle of side $\le42$; 22 of
  the 24 heptiamonds tile no equilateral triangle at all (corner test, Lemma 8.2). Open: the straight heptiamond
  (which tiles all triangles of side $7j\ge252$, see Section 3) and one zigzag heptiamond. Same picture for 11-iamonds (route to $11k^2$): 1184 of the
  1186 tile no equilateral triangle; the straight and the zigzag 11-iamond tile none of side $\le33$.
- C5 [proved, computer] $F_{\rm unit}(11,11)=\emptyset$ (DRAT-certified); no mirror-symmetric 11-piece dissection in
  $F_{\rm bary}(11,11)$.
- C6 [proved, computer; solver only] no $120^\circ$-symmetric 13-piece dissection of orbit type $1+3+3+3+3$ in
  $F_{\rm bary}(13,13)$. Unresolved (solver time limits): $F_{\rm unit}(14,7)$, $F_{\rm unit}(13,13)$,
  $F_{\rm bary}(11,66)$, mirror-symmetric $F_{\rm bary}(13,13)$, the torus relaxation of $F_{\rm bary}(7,7)$, and
  $120^\circ$-symmetric straight-heptiamond tilings of the triangles of side 63, 84, 105.
- P2 [proved] No colouring obstruction for straight $(2m+1)$-iamonds: every weighting that vanishes on all copies is a
  constant $c$ with $(2m+1)c=0$ (constructor_A.md, Lemma 8.1).
