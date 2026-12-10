# Blind statements A — triangle-dissection (N230)

For the BLIND RECONSTRUCTION only. Reconstruct each statement from the definitions below, without reading
`constructor_A.md`, `code_A/`, `audit_hostile_A.md` or `code_hostile_A/`. You may read `NOTE.md` (problem statement and
literature) and `targets/ROLES.md`.

## Definitions
- The unit triangular grid in the plane: lattice $\Lambda=\mathbb Ze_1+\mathbb Ze_2$, $e_1=(1,0)$, $e_2=(\tfrac12,\tfrac{\sqrt3}2)$,
  with all lines parallel to $e_1$, $e_2$, $e_2-e_1$ through lattice points. Its cells are the unit equilateral triangles.
- $\Delta_s$: the equilateral triangle with vertices $0$, $se_1$, $se_2$ (side $s\in\mathbb N$); it is a union of $s^2$ cells.
- Tiles: each cell is cut by its three medians into six congruent 30-60-90 triangles ("barycentric tiles"); $\Delta_s$ has $6s^2$ tiles.
- $G$: the full symmetry group of the grid (wallpaper group p6m: translations by $\Lambda$ composed with the 12 linear
  isometries of the hexagonal lattice, and all compositions; equivalently all isometries of the plane mapping the set
  of tiles onto itself).
- $F_{\rm bary}(s,n)$: the set of dissections $\Delta_s=P_1\cup\dots\cup P_n$ into $n$ pieces with pairwise disjoint
  interiors, each piece a union of tiles (pieces need not be connected), with $P_i=\varphi_i(P_1)$ for some
  $\varphi_i\in G$. $F_{\rm unit}(s,n)$: the same with pieces that are unions of cells.
- Polyiamond: a connected union of cells (edge-connected). The straight $K$-iamond: $K$ consecutive cells of a strip
  between two adjacent parallel grid lines.

## Statements
- **R1.** $F_{\rm unit}(7,7)=\emptyset$.
- **R2.** $F_{\rm bary}(7,n)=\emptyset$ for each $n\in\{7,14,21,42\}$. (Priority order: $n=7$, then $42$, $14$, $21$.)
- **R3.** $F_{\rm unit}(11,11)=\emptyset$.
- **R4 (calibration).** $F_{\rm bary}(5,n)\neq\emptyset$ for $n=5,10,15,30$, and $F_{\rm unit}(5,5)=\emptyset$.
- **R5.** Let $K=2m+1$ and let $w$ be a function from the cells of the grid to an abelian group $A$ whose sum over every
  copy of the straight $K$-iamond (in any of the three directions, starting with an up- or a down-cell) is $0$. Then $w$
  is a constant $c$ with $Kc=0$.
- **R6.** No equilateral triangle $\Delta_L$ of side $L\le42$ is tiled by congruent copies (images under $G$) of one
  heptiamond (7-cell polyiamond); moreover, 22 of the 24 free heptiamonds tile no equilateral triangle $\Delta_L$ at all.

## What to report
For each Ri: proved / false (with a counterexample) / not reconstructed; extra hypotheses; constants or certificates.
For the computer-assisted statements (R1–R4, R6) write your own encoding from the definitions above (SAT, exact cover or
another exhaustive search), state and prove its soundness and completeness (that the encoding is satisfiable if and only if
the family is non-empty, including any symmetry breaking you use), solve it, and certify UNSAT answers where feasible
(standalone CaDiCaL at `/tmp/cadical/build/cadical` with DRAT output, checked by `/tmp/drat-trim/drat-trim`; `pysat` is
installed). Verify every SAT answer by an exact checker (exact arithmetic, interior-disjointness, areas, isometries).
Keep proof files outside the repository (in /tmp) and delete them after checking; record CNF md5 sums and run times.
Use at most 2 cores at `nice -n 10` and per-command time limits (skip an instance after 20 minutes and say so).
