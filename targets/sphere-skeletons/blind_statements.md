# Blind reconstruction — statements only (target sphere-skeletons, problem N069)

Setting, notation and definitions: `NOTE.md` §§1–5 only (do not read `NOTE.md` §6, `constructor_A.md`, any audit file, or `code_A/`). In particular:
a configuration a = (a₁,…,a_N) of points of the Riemann sphere Ĉ, the potential U_a(z) = Σ_i log|z − a_i| − (N/2) log(1 + |z|²) (in a chart; the
spherical-invariant version as in `NOTE.md`), its gradient flow for the spherical metric, the basins of the a_i, local maxima (number M), saddles
(number S), the skeleton K (vertices = local maxima, edges = basin-boundary curves), Morse–Smale (MS) configurations, and the skeleton type
(the embedded map up to homeomorphism of the sphere); 𝒯_N = set of types of MS configurations. The planar analogue (Gaussian entire function)
is treated in the final paper `paper/skeleton-topology/main.tex` — you may use its results as known, with their exact statements.

## Claims to reconstruct (prove or refute each, with your own proof)

**S1 (structure on the sphere).** For an MS configuration with N ≥ 2: K is connected; the faces of K are the N basins, each a topological disc of
spherical area 4π/N; S = N + M − 2; an edge is an isthmus iff its saddle is a loop saddle. A loop vertex of degree 2 occurs iff N = 2.

**S2 (nondegeneracy).** For almost every configuration (uniform i.i.d. points), all critical points of U_a are nondegenerate.

**S3 (critical points via an anti-holomorphic map; the bound M ≤ 2N − 4).** In a chart in which ∞ is not one of the points, with p(z) = ∏(z − α_i):
z is a critical point of U_a iff z̄ = R(z), where R = p′/(Np − zp′); a critical point is a local maximum iff |R′(z)| < 1. Consequently, for N ≥ 3:
M ≤ 2N − 4, S ≤ 3N − 6 and the total number of critical points is ≤ 5N − 10; the bound M ≤ 2N − 4 is attained for N = 4, 6, 12 (zeros at the vertices of
the regular tetrahedron, octahedron, icosahedron) and for N = 3.

**S4 (small N).** 𝒯₁ = {one vertex, no edge}; 𝒯₂ is exactly the type(s) stated in `NOTE.md` (determine it); for N = 3, both the figure-eight
(one vertex with two loops) and the theta (two vertices joined by three edges) occur in 𝒯₃, and 𝒯₃ is contained in a list of six maps (determine
the list of all maps compatible with S1 for N = 3).
