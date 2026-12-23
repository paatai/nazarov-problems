Curated by Paata Ivanisvili

# SKETCH: N093 (a) in half-planes: fields without symmetry, rates for the random plane wave

Target `nodal-half-plane`. Started 00:40 PT, 22 December 2026; reduced 01:55 PT (the part on fields with a rotation symmetry was replaced by the stronger `nodal-slit-plane`).

**Known.** Muirhead–Rivera–Vanneuville 2023, Section 4.2: for fields with the symmetries of the square and $\kappa\to0$ no unbounded component of $\{F\ge0\}\cap H$ or $\{F\le0\}\cap H$ meets $\partial H$. No rates; symmetry is used. Klausen–Kravitz 2026: percolation on $\mathbb Z^2$ with finitely many infinite clusters, half-planes, no FKG.

**Part 1 (no symmetry, finitely many unbounded nodal domains).**
1. A nodal half-line that starts on $\partial H$ and stays in $H$ carries one end of an unbounded nodal line. There are finitely many ends; a finite stationary point process on $\partial H$ is empty.
2. So at most one unbounded component of $\{F\ne0\}\cap H$ meets $\partial H$. Its sign is a shift-invariant random variable; $F\sim-F$ and ergodicity along $\partial H$: it does not exist.
3. Unbounded nodal lines inside $H$: the lowest height of such lines is an equivariant random variable, impossible.
Uniqueness for the example: Severo (spectral density bounded below near $0$).

**Part 2 (rates, isotropic, spectrum in an annulus).**
1. The bound $\mathbb EM_R\le CR^{1-c}$ for the number of disjoint nodal arcs of span $R$ (`nodal-large-components`, Theorem 2), applied to arcs that start on $\partial H$, gives $R^{-c}$ for nodal lines at the boundary.
2. So near a boundary segment of length $R^{\varepsilon}$ the two signs do not both reach distance $R$. Compare $k$ distant boundary segments: at scale $R_j$ the arms are nearly independent (pairwise mixing of topological events), at scale $R_{j+1}=R_j^A$ all surviving arms have the same sign. By symmetry of the signs the survival probability is at least halved. This gives $(\log R)^{-c}$.

**Rejected.** A power bound in Part 2: it would need boundedly many disjoint arcs per scale, i.e. a box-crossing estimate at the boundary.
