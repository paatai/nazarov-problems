# Constructor A — W001-Q2 / N230 (equilateral triangle into n congruent, possibly disconnected, polygons)

Mechanism assigned: computer search over grid families with the piece shape as a variable (SAT), exact verification,
plus structural lemmas. All code in `code_A/`. Status labels: [proved], [proved, computer] (exhaustive solver result;
see the caveats in Section 6), [numerical], [failed], [to prove].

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
| $F_{\rm unit}(7,7)$ | 49 cells | 7 | UNSAT | 1.2 s | – |
| $F_{\rm bary}(7,42)$ | 294 tiles | 7 | UNSAT | 164 s | – |

Calibration [proved, computer]: the model re-discovers the known values 5, 10, 15, 30 on the side-5 barycentric grid
within seconds (C4 of NOTE.md). The found 5-piece dissection has Patrakeev's structure: whole cells plus 3-tile
"propellers" (alternate tiles of a cell); all five isometries preserve cell orientation (rotations by
$0^\circ,240^\circ,240^\circ,120^\circ$ and one reflection).

New finite results (solver output; certificates: see Section 6):
- $F_{\rm unit}(7,7)=\emptyset$: no dissection of the side-7 triangle into 7 congruent unions of unit cells moved by grid
  symmetries.
- $F_{\rm bary}(7,42)=\emptyset$: the naive analogue of Guzenko's 30 (= 6·5, 5-tile pieces on side 5) fails for
  42 = 6·7 (7-tile pieces on side 7).
These are NOT results about $7\in S$ or $42\in S$.
