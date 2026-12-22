Curated by Paata Ivanisvili

# N010 — hints for a blind reconstruction (level 2: routes, no proofs)

To be opened only after an attempt with `blind_statements_A.md` alone.

**S1.** Outer function with modulus ‖f‖ on the circle; the scalar theorem of Carleson.

**S2, S3 (construction).** Nested partitions of the circle into levels 1,…,n, n a small power of d, with a huge ratio L between consecutive scales; log L may be almost as large as d. Independent Gaussian vectors u_K of length about 1 in ℂ^d, one for each arc K of each level. Atoms at the centres of the Carleson boxes; the atom at level l is |J|R_J*R_J with R_J a combination of the vectors u_K of the arcs K ⊋ J, with coefficients 1/(l−j) and lacunary phases. The extremal analytic function is n^{-1/2}Σ z^{n_j}(smoothed u_j).
**S2, S3 (upper estimate for a fixed function).** Reduce to bounded functions F and boxes. For a box over an arc of level k split the vectors into past (j < k), present (k, k+1) and future (j ≥ k+2). Past: Hilbert's inequality, and Σ_J|J|F(z_J)F(z_J)* over the arcs J of any level inside I is dominated by one matrix of trace at most C|I|. Future: mean and Gaussian concentration; the exponent contains the factor L², so a union bound over exp(L²) functions is possible.

**S4.** Count parameters (Blaschke–Potapov factors; large powers z^q are negligible on |z| ≤ 1−e^{−d}).

**S6.** Rows Σ_{j<l}(l−j)^{-1}ζ^{±n_j}e_j* on circles between the frequencies n_{l−1} and n_l. For one sign Fourier decomposition gives corners of the Hilbert matrix, for the other sign its full triangular part.

**S7.** Potential M of μ (−∂∂̄M = density of μ with respect to log(1/|z|)dA, zero boundary values). Integrate ∂∂̄(Mf,f). The measure (∂M)*(∂M)log(1/|z|)dA has intensity at most C·A(μ)Int(μ): the analytic part of ∂M x is J_μ^*x, the rest is controlled by ∂̄(∂M x). Then use the known log² bound for this measure.

**S8 (construction).** Same vectors as in S2. Instead of one row with coefficients 1/(l−j) take for every dyadic scale p a separate row, 2^{−p}Σ_{2^p≤l−j<2^{p+1}}, and add a small multiple of the identity.
**S8 (fixed function g).** Replace point values by averages over the arcs. Principal arcs (stopping times) for the averages of |g|². Future vectors: concentration. Past vectors: a scale p that reaches back to a known vector has 2^{p+1} ≥ l−k; this turns the matrix into one dominated by the Hilbert matrix. Sum over principal arcs by the geometric decay of their lengths. The direct tests are the special case g = f on Z.

**S9.** Critical tree percolation: a binary tree of depth n with two depth-first orders (left first, right first); random conditions on the digits of x and y at the positions given by the two orders; the density of the union is of order 1/n, the total mass is about 1. For a fixed function f only cells that carry a non-negligible part of its norm matter; set the conditions on these cells to "true"; the corresponding pieces of f are almost orthogonal for incomparable vertices (one side of one cell is much shorter than the scale on which the other piece is constant). Then a martingale over the depth with small increments. Passage to H²(𝔻²) by adding the reflected measure (z,w) → (z,w̄).

**S10.** Take n^{-1/2} times the measure of S9 plus the Lebesgue measure on one torus closer to the boundary. The number of surviving branches inside a rectangle has second moment at most Cn times its area (critical branching from the last vertex whose cells contain the rectangle); bounded differences and a union bound over all q-adic rectangles.
