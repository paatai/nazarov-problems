Curated by Paata Ivanisvili

# Hints (level 2) for Theorems 1 and 2 and Proposition 4. No proofs.

Notation of `blind_statements_A.md`. Put σ = min(s,3), a = (s−σ)/2, and let A(x,y,z) = |(y−x)∧(z−x)| be twice the area of the triangle. T_F(x;y,z) := (pq)^{−s}F(cos θ_x) for a function F on (−1,1).

**Proposition 3 (second statement to be proved, after this hint has been read).** Let 1 < s < d. For non-collinear x,y,z let B_x(y,z) = A(x,y,z)^{σ−s}B^(σ)_x(y,z). Then
(i) B_x(y,z)+B_y(x,z)+B_z(x,y) = Σ_v(ℓ_vℓ'_v)^{−s}G(cos θ_v) with G(c) = 2(σ−1)c(1−c²)^{−a};
(ii) for every finite measure ν with bounded support and growth, every x and δ > 0, with ν' = ν|_{|y−x|>δ}: ∬B_x(y,z)dν'(y)dν'(z) ≥ Σ_{l,m}∫_ℝb_l^(σ)(τ)|∫|y−x|^{−s−iτ}Y_{lm}((y−x)/|y−x|)dν'(y)|²dτ.

1. The area is symmetric in the three points, and (1−c²)^{−a} is a power series in c² with coefficients ≥ 0. (Proposition 3.)
2. Since s−σ < s−1, the area power is integrable near collinear triples against every measure of growth s.
3. Integrate Proposition 3(ii) with respect to ν = μ|_Q and use (I5): the Wolff energy is bounded by the triple integral of Σ_vT_G over {p,q,r > δ}, up to CΛ²μ(Q).
4. G is not bounded. Replace it by a smooth odd function H with H(c) = G(c) for |c| ≤ 1−κ. The triple integral of Σ_vT_H is a series of L² norms of homogeneous operators with odd spherical harmonics.
5. Only an upper bound of Σ_vT_G is needed, because μ ≥ 0: Σ_vT_G ≤ Σ_vT_H+N, N the positive part of Σ_vT_{G−H}. Look at N on needles (one side much shorter than the other two: cancellation between the two long-sided vertices) and on nearly collinear triangles with comparable sides (what is the sign of Σ_v(ℓ_vℓ'_v)^{−σ}cos θ_v for collinear points?).
6. A measure with growth of order s > 1 gives small mass to thin tubes. Estimate the integral of N by a small multiple of the Wolff energy itself. Order of the constants: first the ratio of the sides, then κ.
7. Theorem 2: approximate H by an odd polynomial in C¹([−1,1]); treat the error as in 6.
8. Proposition 4: integrate B·Φ over the unit sphere of ℝ^{2d} (it is homogeneous of degree −2d) with the kernel of Proposition 3, in two ways: symmetrize over the three vertices, and use (N2) for each term of the power series.
