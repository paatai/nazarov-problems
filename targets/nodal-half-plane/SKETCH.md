Curated by Paata Ivanisvili

# SKETCH: N093 (a) in half-planes, for isotropic planar fields and the random plane wave

Target `nodal-half-plane`. Started 00:40 PT, 22 December 2026.

**Aim.** A theorem on part (a) that is true for the random plane wave and uses no positivity, no decay of correlations, no finite energy.

**Known.** Muirhead–Rivera–Vanneuville 2023, Section 4.2: for fields with the symmetries of the square and $\kappa\to0$ no unbounded component of $\{F\ge0\}\cap H$ or $\{F\le0\}\cap H$ meets $\partial H$. Not treated there: components inside $H$, fields without symmetry, rates. (This was noticed only after the first version of the report.)

**Starting point.** Klausen and Kravitz (February 2026) proved for percolation on $\mathbb Z^2$ that infinite primal and dual clusters do not coexist in a half-plane, without FKG, provided the number of infinite clusters in the plane is finite. For the plane wave this proviso is an open problem (uniqueness fails to follow from Severo's theorem, because the spectral measure has no mass near $0$; there is no finite energy because the field is analytic). Timar (March 2026) needs the same proviso or insertion and deletion tolerance.

**Plan.**
1. Unbounded nodal domains have at most two ends (amenability, random spanning forest, counting). So the unbounded nodal lines are linearly ordered: the domains between them form a path.
2. On a path, among the three mutual distances of three points one is the sum of the other two. Distance per unit length has a deterministic limit $\delta(e)$ in every direction $e$. Isotropy and an equilateral triangle: $\delta=2\delta$. So the unbounded nodal lines have density zero. This replaces the finiteness assumption.
3. In a half-plane $H$: a nodal half-line that starts on $\partial H$ and stays in $H$ carries one end of an unbounded nodal line. So such starting points have density zero, hence do not exist (stationarity).
4. So at most one unbounded component of $\{F\ne0\}\cap H$ meets $\partial H$. Its sign is a shift-invariant random variable; $F\sim-F$ and ergodicity along $\partial H$: it does not exist.
5. Unbounded nodal lines that lie in a half-plane: their lowest heights form a locally finite set (order), invariant under horizontal shifts, so deterministic; but stationary under vertical shifts, so empty.
6. Rates for the plane wave: the bound for the number of disjoint long nodal arcs (`nodal-large-components`, Theorem 2) gives $R^{-c}$ for nodal lines at the boundary and, by a halving argument over scales $R_{j+1}=R_j^A$, $(\log R)^{-c}$ for nodal domains.

**What it does not give.** The whole plane. A nodal domain that crosses every line infinitely often is not excluded. The uniform spanning tree and its dual show that stationarity, lattice symmetry, mixing and planarity alone cannot exclude it.
