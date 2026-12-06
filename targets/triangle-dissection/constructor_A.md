# Constructor A — W001-Q2 / N230 (equilateral triangle into n congruent, possibly disconnected, polygons)

Mechanism assigned: computer search over grid families with the piece shape as a variable (SAT), exact verification,
plus structural lemmas. All code in `code_A/`. Status labels: [proved], [proved, computer] (exhaustive solver result;
see the certification status and caveats in Section 7), [numerical], [failed], [to prove].

(Work log is incremental; latest results at the end of each section.)

## 1. Set-up and notation
- Coordinates: a point $(x,y)\in\mathbb Z^2$ stands for $(x e_1+y e_2)/6$, $e_1=(1,0)$, $e_2=(\tfrac12,\tfrac{\sqrt3}2)$.
  $\Delta_s$ = triangle with vertices $0, s e_1, s e_2$ (side $s$).
- $G$ = symmetry group of the unit triangular tiling (p6m). $G$ is symmorphic: $g(p)=Mp+\lambda$, $M\in D_6$ (integer
  matrices in the basis $e_1,e_2$: $R=\begin{psmallmatrix}0&-1\\1&1\end{psmallmatrix}$ = rotation by $60^\circ$,
  $F=\begin{psmallmatrix}1&1\\0&-1\end{psmallmatrix}$ = reflection in the $x$-axis), $\lambda\in\mathbb Z e_1+\mathbb Z e_2$.
- Tiles: each unit cell is cut into its 6 barycentric 30-60-90 triangles (vertex, edge midpoint, centre).
  $G$ acts simply transitively on tiles (each tile is a fundamental domain of p6m). $\Delta_s$ has $6s^2$ tiles.
- Families: $F_{\rm unit}(s,n)$ (pieces = unions of unit cells), $F_{\rm bary}(s,n)$ (pieces = unions of tiles); in
  both, all $\varphi_i\in G$. Characters of $D_6$ used below: $\det$ ($\pm1$) and the cell-orientation character
  $\chi(R^kF^f)=(-1)^{k+f}$ ($+1$ iff up-cells go to up-cells).

## 2. SAT model (`code_A/sat_model.py`) [model correctness argued here]
Units $a$ (tiles or cells) of $\Delta_s$, $N$ = number of units. $G'$ = all $g\in G$ carrying some tile of $\Delta_s$ to
a tile of $\Delta_s$ (computed as $f_j f_i^{-1}$ over all pairs of tile frames; complete since the action is simply
transitive). Variables $x_a$ ($a\in P_1$), $u_g$ ($g(P_1)$ is a piece), $z_{g,a}\leftrightarrow u_g\wedge x_a$.
Clauses: $u_g\wedge x_a\Rightarrow g(a)\in\Delta_s$; for every unit $b$, exactly one $z_{g,a}$ with $g(a)=b$;
$\sum_a x_a=N/n$; $\sum_g u_g=n$; $u_{\rm id}=1$; $x_{a_0}=1$ for the corner unit $a_0$ at the vertex $0$.

**Lemma 2.1 (soundness and completeness of the model)** [proved]. $F_{\rm bary}(s,n)$ (resp. $F_{\rm unit}(s,n)$) is
non-empty iff the CNF is satisfiable.
*Proof.* ($\Leftarrow$) Pieces $g(S)$, $u_g=1$, cover every unit exactly once and lie in $\Delta_s$; there are $n$ of
them, all images of $S$ under elements of $G$. ($\Rightarrow$) Given a dissection $\Delta_s=\bigcup P_i$,
$P_i=\varphi_i(P_1)$, $\varphi_i\in G$, let $P_j$ be the piece containing $a_0$ and put $S=P_j$,
$\psi_i=\varphi_i\varphi_j^{-1}\in G$, so $P_i=\psi_i(S)$, $\psi_j={\rm id}$. The $\psi_i$ are distinct (distinct
pieces have disjoint interiors and positive area), each lies in $G'$, each unit lies in exactly one $P_i$ (units are
interior-disjoint and the $P_i$ are unions of units) and has exactly one preimage in $S$ under $\psi_i$; all pieces have
$N/n$ units. Setting $x=\mathbf 1_S$, $u_g=[g\in\{\psi_i\}]$ satisfies every clause. $\square$

## 3. Exact checker (`code_A/check_exact.py`) and figures (`code_A/draw.py`)
Independent of the search code except for the coordinate conversion $(x,y)\mapsto((x+y/2)/6,\ \sqrt3y/12)$ and the
two matrices $R,F$. Arithmetic in $\mathbb Q(\sqrt3)$ with exact sign test. Checks: non-degenerate triangles inside
$\Delta$; exact areas ($=|\Delta|/n$ per piece); pairwise interior-disjointness of all triangles (exact separating-axis
test); $\varphi_i$ orthogonal and $\varphi_i(P_1)=P_i$ as finite sets of triangles. Then $\bigcup P_i=\Delta$ (the
complement is relatively open in $\Delta$ and has measure $0$). Negative tests (swapped tile, duplicated tile, wrong
isometry) are rejected.

## 4. Results log
| instance | units | piece size | result | time | verified |
|---|---|---|---|---|---|
| $F_{\rm unit}(5,5)$ | 25 cells | 5 | UNSAT | 0.1 s | – |
| $F_{\rm bary}(5,5)$ | 150 tiles | 30 | SAT | 0.4 s | exact checker VALID |
| $F_{\rm bary}(5,10)$ | 150 | 15 | SAT | 6.7 s | VALID |
| $F_{\rm bary}(5,15)$ | 150 | 10 | SAT | 2.0 s | VALID |
| $F_{\rm bary}(5,30)$ | 150 | 5 | SAT | 0.4 s | VALID |
| $F_{\rm unit}(7,7)$ | 49 cells | 7 | UNSAT | 1.2 s | DRAT proof VERIFIED (drat-trim) |
| $F_{\rm bary}(7,42)$ | 294 tiles | 7 | UNSAT | 164 s | DRAT proof VERIFIED (Section 7) |
| $F_{\rm bary}(7,7)$ | 294 tiles | 42 | UNSAT | 176 s | DRAT proof VERIFIED; independent encoding UNSAT (Section 7) |
| $F_{\rm bary}(7,14)$ | 294 tiles | 21 | UNSAT | 537 s | DRAT proof VERIFIED (Section 7) |
| $F_{\rm bary}(7,21)$ | 294 tiles | 14 | UNSAT | 567 s | DRAT proof VERIFIED (Section 7) |
| $F_{\rm unit}(11,11)$ | 121 cells | 11 | UNSAT | 389 s | DRAT proof VERIFIED (Section 7) |
| $F_{\rm bary}(11,66)$ | 726 tiles | 11 | unresolved (1.5M variables) | 40 min timeout | – |
| $F_{\rm unit}(13,13)$ | 169 cells | 13 | unresolved (0.47M variables) | 35 min timeout | – |

Calibration [proved, computer]: the model re-discovers the known values 5, 10, 15, 30 on the side-5 barycentric grid
within seconds (C4 of NOTE.md). The found 5-piece dissection has Patrakeev's structure: whole cells plus 3-tile
"propellers" (alternate tiles of a cell); all five isometries preserve cell orientation (rotations by
$0^\circ,240^\circ,240^\circ,120^\circ$ and one reflection).

New finite results (solver output; certificates: see Section 7):
- $F_{\rm unit}(7,7)=\emptyset$: no dissection of the side-7 triangle into 7 congruent unions of unit cells moved by grid
  symmetries.
- $F_{\rm bary}(7,42)=\emptyset$: the naive analogue of Guzenko's 30 (= 6·5, 5-tile pieces on side 5) fails for
  42 = 6·7 (7-tile pieces on side 7).
These are NOT results about $7\in S$ or $42\in S$.

**Proposition 4.1 (side 7)** [proved, computer; all four cases DRAT-certified, Section 7]. For every $n\mid 6\cdot7^2=294$
whose squarefree part is not in $\{1,2,3,5,6,10,15,30\}$ — i.e. $n\in\{7,14,21,42\}$ — the family $F_{\rm bary}(7,n)$ is
empty: the side-7 triangle cannot be cut into $n$ congruent unions of barycentric tiles moved by symmetries of the
triangular grid. (The other divisors $1,2,3,6,49,98,147,294$ are trivially realised.)

## 5. Tilted triangles with Eisenstein-norm area (`code_A/arrangement.py`, `code_A/run_tilted.py`)
Motivation: every grid family above needs $7\mid s$. A lattice triangle avoids this: for $v=(a,b)$ (lattice
coordinates) the triangle $T_v$ with vertices $0,v,Rv$ is equilateral with side $|v|$ and area
$N(v)=a^2+ab+b^2$ unit cells (the norm of the Eisenstein integer $a+b\zeta$): $N=7$ for $v=(2,1)$, $13$ for $(3,1)$,
$19$ for $(3,2)$, $21$ for $(4,1)$. For $n=N(v)$ each piece has the area of one unit cell.
Family $F_{\rm tilt}(v,n,d)$: pieces are unions of faces of the arrangement of all kisrhombille lines plus all lines
$f=c$, $c\in\frac1d\mathbb Z$, for the primitive functionals $f$ vanishing on the 12 vectors $Mv$, $M\in D_6$ (the sides
of $T_v$ and their mirror images); this arrangement is $G$-invariant; isometries in $G$. Exact rational arithmetic in
lattice coordinates. Validation: the code reproduces the SAT cases $\Delta_5$, $n=5$ (with and without tilted lines) and
the tilted side-$\sqrt3$ triangle, $n=3$.
Orbit count (necessary condition, [proved]): each piece contains the same number of faces from each $G$-orbit, so all
orbit counts in $T_v$ must be divisible by $n$. For $T_{(2,1)}$: 378 faces in 9 orbits of 42 (189 faces in 9 orbits of
21 without the mirror lines) — counting gives no obstruction (as expected: the coarse group p6$(\pi\Lambda)$ has index
14 in $G$).

| instance | faces | $\lvert G'\rvert$ | result |
|---|---|---|---|
| $T_{(2,1)}$, $n=7,14,21,42$, $d=1$ | 378 | 195 | UNSAT ($\le0.1$ s each) |
| $T_{(2,1)}$, $n=7$, $d=2$ / $d=3$ | 1218 / 2520 | 195 | UNSAT (0.2 s / 0.5 s) |
| $T_{(3,1)}$, $n=13,26$ | 1248 | 384 | UNSAT (0.7 s) |
| $T_{(3,2)}$, $n=19$ | 2508 | 564 | UNSAT (2.7 s) |
| $T_{(4,1)}$, $n=21$ | 2772 | 633 | UNSAT (4.6 s) |
| $T_{(5,3)}$ (area 49: side 7, not axis-parallel), $n=7$ | 15582 | 1500 | unresolved (orbit counts: no obstruction; encoding too large, stopped) |
[proved, computer; solver only, no DRAT]. The obstruction is not purely local: requiring exact cover only of the faces
whose centroid is within distance $0.6$ of a corner (66 faces) is satisfiable, within $0.8$ (132 of 378 faces) it is
already UNSAT.

## 6. Symmetric sub-families on larger grids (`code_A/sym_model.py`; standalone CaDiCaL)
$r$ = rotation by $120^\circ$ about the centre of $\Delta_s$ ($p\mapsto R^2p+6s\,e_1$ in scaled coordinates), $\sigma$ =
reflection of $\Delta_s$ in its altitude through $0$ ($p\mapsto(p_2,p_1)$). Modes:
- `c3_1`: the dissection is $r$-invariant, $P_1$ is $r$-invariant, the other pieces form $r$-orbits of size 3
  (for $n=7$: orbit type $1+3+3$, the only $r$-invariant type with exactly one fixed piece). Encoding:
  $x_a=x_{r(a)}$; $u_g\Rightarrow u_{rg}$ for $g\notin\{{\rm id},r,r^2\}$.
  *Correctness* [proved]: given such a dissection choose representatives $\varphi,r\varphi,r^2\varphi$ on each orbit;
  then $F$ is closed under $g\mapsto rg$ off $\{{\rm id},r,r^2\}$. Conversely the clauses force the set of pieces to
  be $r$-invariant. A second $r$-invariant piece $g(S)$, $g\notin\{{\rm id},r,r^2\}$, would force $u_{rg}=1$ with
  $rg(S)=g(S)$, a double cover; so the mode is exactly "orbit type $1+3+\dots+3$".
- `c3_0`: all pieces in $r$-orbits of size 3 ($3\mid n$): $u_g\Rightarrow u_{rg}$ for all $g$.
- `m_1`: $\sigma$-invariant dissection, $P_1$ $\sigma$-invariant, the other pieces in $\sigma$-orbits of size 2 ($n$ odd).

| instance | result | time |
|---|---|---|
| $F_{\rm bary}(5,15)$, `c3_0` | SAT (exact checker VALID) | 0.9 s |
| $F_{\rm bary}(5,10)$, `c3_1` | UNSAT | 0.5 s |
| $F_{\rm bary}(5,5)$, `m_1` | UNSAT | 1.5 s |
| $F_{\rm bary}(7,7)$, `c3_1` / `m_1` | UNSAT / UNSAT (implied by Prop. 4.1) | 1.3 s / 8 s |
| $F_{\rm unit}(14,7)$, `c3_1` / `m_1` | UNSAT / UNSAT | 16 s / 31 s |
| $F_{\rm bary}(14,7)$, `c3_1` (1176 tiles, 3.2M variables) | UNSAT | 183 s |
| $F_{\rm bary}(14,7)$, `m_1` (3.2M variables) | UNSAT | about 21 min CPU |
| $F_{\rm unit}(14,7)$, no symmetry | unresolved (stopped after 25 min CPU) | – |
| $F_{\rm bary}(11,11)$, `m_1` (726 tiles, 1.2M variables) | UNSAT | 387 s |
| $F_{\rm bary}(13,13)$, `c3_1` (1014 tiles, 2.3M variables; orbit type $1+3+3+3+3$) | UNSAT | 151 s |
| $F_{\rm bary}(13,13)$, `m_1` | unresolved | 1200 s limit |

[proved, computer; standalone CaDiCaL, no DRAT for the side-11 and side-14 runs]. Note: `c3_1` covers $r$-invariant dissections
with exactly one $r$-invariant piece; $r$-invariant dissections of other orbit types (e.g. $1+1+1+1+3$) are not covered.

## 7. Certification of the UNSAT claims
Two independent lines of evidence.

(i) **DRAT proofs.** `code_A/certify.sh` writes the CNF of Section 2 to DIMACS (`sat_model.py dimacs`), solves it with
standalone CaDiCaL 3.1.0 producing a DRAT refutation, and checks the refutation with drat-trim (backward mode). Proof
files (up to 384 MB) are kept outside the repository and deleted after checking; the log `code_A/cert_log.txt`
records the md5 of the CNF, so a referee can regenerate and re-check. Status:

| instance | CaDiCaL | proof size | drat-trim |
|---|---|---|---|
| $F_{\rm unit}(7,7)$ | UNSAT, 2 s | 7.1 MB | VERIFIED (3 s) |
| $F_{\rm bary}(7,42)$ | UNSAT, 191 s | 139 MB | VERIFIED (351 s) |
| $F_{\rm bary}(7,7)$ | UNSAT, 267 s | 174 MB | VERIFIED (373 s) |
| $F_{\rm bary}(7,14)$ | UNSAT, 610 s | 384 MB | VERIFIED (988 s) |
| $F_{\rm bary}(7,21)$ | UNSAT, 522 s | 342 MB | VERIFIED (1060 s) |
| $F_{\rm unit}(11,11)$ | UNSAT, 353 s | 376 MB | VERIFIED (798 s) |
| $F_{\rm bary}(14,7)$, `c3_1` (Section 6 encoding) | UNSAT, about 4 min | 376 MB | check in progress at the time of writing; the outcome is appended to `cert_log.txt` |

A DRAT certificate certifies the CNF, not the encoding; the encoding is covered by Lemma 2.1 and by (ii).

(ii) **Independent re-encoding** (`code_A/indep_model.py`): different coordinates ($X=12a+6b$, $Y=6b$), grid isometries
found by matching ordered (vertex, midpoint, centre) triples over all tile pairs and all 12 linear parts (no group
algebra shared with `kgrid.py`), ladder at-most-one, totalizer cardinalities, a different SAT solver (Glucose 4). Result:
$F_{\rm bary}(7,7)$ UNSAT in 132 s with 1230 candidate isometries (log `code_A/log_indep_s7_n7.txt`), agreeing with the
main model. On the calibration instances both encodings agree: $F_{\rm bary}(5,n)$ SAT for $n=5,10,15,30$ and
$F_{\rm unit}(5,5)$ UNSAT (log `code_A/log_indep_calib.txt`).

## 8. Polyiamond tilings: a route to $7k^2$ (`code_A/polyiamond_tiling.py`, `polyiamond_sym.py`, `polyiamond_all.py`)
If a polyiamond with $k$ cells tiles the triangle of side $L$, then $n=L^2/k\in S$ (connected pieces, isometries in $G$).
With $k=7$ this would give $n=7(L/7)^2$, squarefree part $7$, which is not in the known list. Reid's unpublished claim
(MO 267095, see NOTE.md Section 3) is that the straight heptiamond (7 consecutive cells of a strip: an isosceles
trapezoid with bases 3, 4 and legs 1) tiles some equilateral triangle; no tiling seems to be public. Since the
1-1-1-2 trapezoid tiles every triangle of side divisible by 3, a tiling of the trapezoid $a$-$a$-$a$-$2a$ would suffice
(it gives the triangle of side $3a$).

Exact-cover SAT model: one variable per placement (image of the tile under $G$ contained in the region), each cell
covered exactly once. `polyiamond_sym.py` restricts to tilings invariant under the rotation $r$ by $120^\circ$ about
the centre (variables = $r$-orbits of placements; needs $3\mid L$ for tiles without 3-fold symmetry).

Calibration (straight pentiamond; the known minimal triangle has side 30): trapezoid 15-15-15-30 tileable (SAT, 15 s;
matches the MO thread), triangle of side 25 not tileable (UNSAT, 55 s), $r$-invariant tilings of the triangles of side
30 and 45 found (10 s, 0.7 s).

Straight heptiamond [proved, computer; solver results, no DRAT]:

| region | cells | result | time |
|---|---|---|---|
| trapezoid 7-7-7-14 / 14-14-14-28 / 21-21-21-42 | 147 / 588 / 1323 | UNSAT / UNSAT / UNSAT | 0.0 / 0.6 / 43 s |
| triangle, side 14, 21, 28, 35, 42 | up to 1764 | UNSAT (each) | $\le$ 123 s |
| triangle, side 7 | 49 | covered by $F_{\rm unit}(7,7)=\emptyset$ (DRAT) | – |

So the straight heptiamond does not tile any equilateral triangle of side $\le 42$. (Not a statement about $7\in S$.)

**Lemma 8.1 (no colouring obstruction)** [proved]. Let $K=2m+1$ and let $w$ be a function from the cells of the
triangular grid to an abelian group $A$ such that $w$ sums to $0$ over every copy of the straight $K$-iamond in the
plane. Then $w$ is a constant $c$ with $Kc=0$. Hence the only necessary condition for tiling a region that comes from
such weightings is $K\mid$ area.

*Proof.* Copies of the straight $K$-iamond are exactly the windows of $K$ consecutive cells in a strip between two
adjacent parallel grid lines (three directions, windows starting with an up- or a down-cell). Comparing two consecutive
windows, $w$ is $K$-periodic along every strip. Write $f(a,b)=w(U_{a,b})$, $g(a,b)=w(D_{a,b})$, where $U_{a,b}$ has
vertices $(a,b),(a+1,b),(a,b+1)$ and $D_{a,b}$ has vertices $(a+1,b),(a,b+1),(a+1,b+1)$ (lattice coordinates). The strips
are: horizontal $U_{a,b},D_{a,b},U_{a+1,b},\dots$; along $e_2$: $U_{a,b},D_{a,b},U_{a,b+1},\dots$; along $e_2-e_1$:
$U_{a,b},D_{a-1,b},U_{a-1,b+1},D_{a-2,b+1},\dots$. Periodicity gives $f(a,b)=g(a+m,b)$, $g(a,b)=f(a+m+1,b)$,
$f(a,b)=g(a,b+m)$, $g(a,b)=f(a,b+m+1)$ and $f(a,b)=g(a-m-1,b+m)$. Hence
$g(a,b)=f(a-m,b)=f(a,b-m)=f(a+m+1,b-m)$. The last equality gives period $m+1$ in $a$; with period $2m+1$ in $a$ and
$\gcd(m+1,2m+1)=1$, $f$ does not depend on $a$. Then $f(a-m,b)=f(a,b-m)$ gives period $m$ in $b$, and with period
$2m+1$ in $b$, $f$ is constant; so is $g=f$. A window has $K$ cells, so $Kc=0$. $\square$

Consequently the UNSAT results above are boundary effects. Non-tileability proofs, if any exist, need finer tools
such as Conway–Lagarias tiling groups.

**All 24 heptiamonds.** `polyiamond_all.py` enumerates free polyiamonds (counts $1,1,1,3,4,12,24,66$ for
$k=1..8$, matching the known sequence) and runs the tiling SAT for each. Corner test (`wedge_test.py`): the
*strip index* of a cell is $a+b$ for $U_{a,b}$ and $a+b+1$ for $D_{a,b}$, adjacent cells differ by at most 1 in it, and
$\Delta_L$ is the set of cells of index $\le L-1$ in the corner $a,b\ge0$. Let $W(P,r)$ ask for disjoint copies of $P$
inside $\Delta_{r+k-1}$ covering every cell of index $<r$ exactly once.

*Lemma 8.2* [proved]. If $W(P,r)$ has no solution, then $P$ tiles no triangle of side $L\ge r+k-1$.
*Proof.* In a tiling of $\Delta_L$, the tiles meeting a cell of index $<r$ consist of cells of index $\le r+k-2$
(connectivity), hence lie in $\Delta_{r+k-1}$, and they cover the cells of index $<r$ exactly once. $\square$

Results [proved, computer; solver results, no DRAT]: $W(P,7)$ is UNSAT for 22 of the 24 heptiamonds; with Lemma 8.2
($L\ge13$) and $F_{\rm unit}(7,7)=\emptyset$ (DRAT-certified; covers $L=7$, since any tiling of $\Delta_7$ by 7 congruent
heptiamonds lies in $F_{\rm unit}(7,7)$) these 22 heptiamonds tile no equilateral triangle at all. The two exceptions
($W(P,r)$ SAT for $r\le35$) are the straight heptiamond and the zigzag heptiamond
$\{U_{0,0},D_{0,0},D_{-1,0},U_{1,0},U_{-1,1},D_{1,-1},D_{-2,1}\}$. The zigzag one tiles no triangle of side
$L\in\{7,14,\dots,84\}$ (each instance UNSAT in $<0.5$ s, which suggests an obstruction from two corners on one side;
not proved for all $L$). The straight one tiles no triangle of side $\le42$. Its $120^\circ$-symmetric tilings of the triangles of side 63,
84 and 105 are unresolved: CaDiCaL hit its 1200 s limit (75k, 137k and 218k variables; `code_A/log_hepta_c3b.txt`).

**Corollary 8.3** [proved, computer]. No equilateral triangle of side $\le 42$ is tiled by congruent copies of one
heptiamond. (So the polyiamond route to $7k^2$ needs $k\ge7$; it does not bear on $7\in S$.)

**11-iamonds** (`sweep_k.py`; route to $11k^2$). 1186 free 11-iamonds (matches the known count). Corner test:
$W(P,12)$ and $W(P,22)$ are UNSAT for all but two of them, the straight 11-iamond and the zigzag 11-iamond
$\{U_{0,0},D_{0,0},D_{-1,0},U_{1,0},U_{-1,1},D_{1,-1},D_{-2,1},U_{2,-1},U_{-2,1},D_{2,-1},D_{-3,1}\}$. By Lemma 8.2 the
other 1184 tile no triangle of side $\ge22$, and since $F_{\rm unit}(11,11)=\emptyset$ (Section 4) covers side 11, they
tile no equilateral triangle at all [proved, computer]. The two survivors tile no triangle of side 11, 22, 33 (UNSAT,
$<1$ s each). Hence no 11-iamond tiles a triangle of side $\le33$. As for $k=7$, only the
straight and the zigzag shapes can fill a $60^\circ$ corner to depth 12–22.

## 9. Structural constraints in the grid families [proved]
Fix a base tile $t_0$ (in an up-cell). Since $G$ acts simply transitively on tiles, every tile is $t=g_tt_0$ for a
unique $g_t\in G$. For a character $\chi$ of $D_6$ (lifted to $G$ through the linear part) put $\varepsilon_\chi(t)=\chi(g_t)$
and $E_\chi(X)=\sum_{t\in X}\varepsilon_\chi(t)$; then $\varepsilon_\chi(gt)=\chi(g)\varepsilon_\chi(t)$.

**Lemma 9.1.** If $\Delta_s=\bigcup_i\varphi_i(S)$ is a dissection in $F_{\rm bary}(s,n)$ and $p_\chi$ (resp. $q_\chi$)
of the $\varphi_i$ have $\chi(\varphi_i)=1$ (resp. $-1$), then $E_\chi(\Delta_s)=(p_\chi-q_\chi)E_\chi(S)$. For the three
non-trivial characters: $\det$ ($\varepsilon$ = handedness of the tile), $\chi_c$ (cell orientation; $\varepsilon=\pm1$
for tiles in up/down cells) and $\det\chi_c$,
$$(p_{\det}-q_{\det})E_{\det}(S)=0,\qquad (p_c-q_c)\,(n_U-n_D)=6s,\qquad (p_{\det\chi_c}-q_{\det\chi_c})E_{\det\chi_c}(S)=0,$$
where $n_U,n_D$ are the numbers of tiles of $S$ in up- and down-cells. In $F_{\rm unit}(s,n)$ the middle identity reads
$s=(p-q)(a-b)$ ($a,b$ = up- and down-cells of $S$); this is L1 of NOTE.md.
*Proof.* Sum $\varepsilon_\chi$ over the disjoint union. The 6 tiles of a cell alternate in handedness, so
$E_{\det}(\Delta_s)=E_{\det\chi_c}(\Delta_s)=0$, and $E_{\chi_c}(\Delta_s)=6(\#\text{up}-\#\text{down})=6s$. $\square$

*Consequence for odd $n$.* $p_\chi-q_\chi$ is odd, hence non-zero, so in $S$ left- and right-handed tiles are equally
frequent among the tiles in up-cells and among those in down-cells, and $(p_c-q_c)\mid 6s$. For $s=n=7$ the options
are $(p_c-q_c,\,n_U-n_D)\in\{(\pm1,\pm42),(\pm3,\pm14),(\pm7,\pm6)\}$. These are constraints, not obstructions.
Similarly, for both 2-dimensional irreducible representations $\rho$ of $D_6$ one gets $\rho(\mathbf 1_{\Delta_s})=0$ in
the group ring (each cell contributes a sum of $\rho$ over a coset of the cell stabiliser $D_3$, which vanishes), so
$\rho(F)\rho(A)=0$ for the factorisation $\mathbf 1_{\Delta_s}=F\cdot A$ ($F=\sum\varphi_i$, $A=\sum_{t\in S}g_t$): again
no contradiction by itself.

## 10. Torus relaxation (`code_A/torus_model.py`)
$m\Lambda$ is normal in $G$, and $H=G/m\Lambda$ (order $12m^2$) acts simply transitively on the $12m^2$ tiles of the torus
$\mathbb R^2/m\Lambda$. The triangle $\Delta_m$ is half of a fundamental rhombus, so its 294 tiles ($m=7$) project
injectively (asserted in the code). A dissection in $F_{\rm bary}(m,n)$ therefore projects to an exact factorisation
$\bar D=\bar F\cdot\bar A$ in $H$: $\bar F$ a set of $n$ elements containing the identity, $\bar A$ a set of $6m^2/n$
tiles containing the corner tile, every tile of $\bar D$ (the image of $\Delta_m$) obtained exactly once and nothing
outside $\bar D$. (Distinct $\varphi_i$ have distinct images, since two pieces with the same image would coincide.)
UNSAT here would show that the side-$m$ obstruction is algebraic (visible in a finite group); SAT would show it comes
from the boundary of the triangle.
Status: $m=n=7$ (202762 variables) unresolved after about 30 min CPU [no claim].

## 11. Summary and remaining gap
**Found.** No new admissible $n$. Every dissection produced is a calibration of known values (5, 10, 15, 30 on the
side-5 barycentric grid; the straight-pentiamond tiling of the side-30 triangle, $n=180$), and each was verified by the
exact checker. Figure: `code_A/fig_calib_s5_n5.svg` (the 5-piece dissection).

**Finite impossibility results** (none of them settles $7\in S$ or any other open $n$):
1. Side 7, all grid families [proved, computer, DRAT-certified]: $F_{\rm unit}(7,7)=\emptyset$ and
   $F_{\rm bary}(7,n)=\emptyset$ for $n=7,14,21,42$ (every divisor of 294 with squarefree part outside
   $\{1,2,3,5,6,10,15,30\}$). $n=7$ is also confirmed by an independent encoding and solver.
2. Side 11 [proved, computer]: $F_{\rm unit}(11,11)=\emptyset$ (DRAT-certified), and no mirror-symmetric dissection in
   $F_{\rm bary}(11,11)$. $F_{\rm bary}(11,66)$ (the analogue of Guzenko's 30) is unresolved after 40 min.
3. Side 14, $n=7$, barycentric grid: no $120^\circ$-symmetric (orbit type $1+3+3$) and no mirror-symmetric dissection
   [proved, computer]. Side 13, $n=13$: no $120^\circ$-symmetric dissection of orbit type $1+3+3+3+3$ in
   $F_{\rm bary}(13,13)$ [proved, computer]; $F_{\rm unit}(13,13)$ and the mirror-symmetric case are unresolved.
4. Tilted lattice triangles of area 7, 13, 19, 21: empty for the $G$-invariant arrangement families of Section 5.
5. Polyiamonds: no heptiamond tiles a triangle of side $\le42$, and 22 of the 24 tile none at all; 1184 of the 1186
   11-iamonds tile none at all, and no 11-iamond tiles a triangle of side $\le33$ (Section 8).

**Proved lemmas.** Model correctness (2.1); no colouring obstruction for straight polyiamonds (8.1); corner test
(8.2); character identities (9.1).

**Main remaining gap.** All searches use pieces that are unions of cells of one fixed grid, moved by symmetries of
that grid, on small triangles. For $n=7$ the axis-parallel grid families need $7\mid s$; after side 7 (complete, certified) comes side 14,
where only symmetric sub-families were feasible. Pieces not aligned to a grid, and congruences outside the grid group,
are not touched. Reid's heptiamond tiling (which would give $7k^2\in S$) was not found: it needs side $\ge49$ if it
exists, and the $120^\circ$-symmetric searches at sides 63, 84 and 105 were inconclusive.
