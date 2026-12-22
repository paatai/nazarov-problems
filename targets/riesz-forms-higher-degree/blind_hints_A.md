Curated by Paata Ivanisvili

# Hints for the blind reader (open only if you are stuck; one block at a time)

**R1.** Both sides are polynomials in f. Compare symmetrized kernels.

**R2.** V_{j+1} = V_j·dist(y, affine hull). Constancy of the density: integrate dist(y,H)^{−δ} over a ball centered on H. No force: reflect y in x_1. For (S), first use constancy of the density to raise all q_l to the top degree m. Then you need: |A∧B|^{−δ} is a positive semi-definite kernel on m-tuples if δ ≥ m−1. For m = 1 it is a binomial series. For m = 2 write |A∧B|² = |A|²|B|²det(I−C^TC), use the generating function of the Gegenbauer polynomials;
the case δ = 1 (Legendre polynomials) follows from a Gaussian integral over R²×R², and larger δ from the positivity of the connection coefficients. For i = 0 add one dimension.

**R3.** Step 1: every monomial in the class is at most V_3^{−δ_0}. So V_3^{−δ_0} plus a small multiple of Φ is non-negative and has growth. Step 2: for q(y) = |y|^{−s_0}χ(log|y|) the pairings with Φ are convolutions on the line with kernels k_0 and k_1; since ∫k_1 = 0, the pairing for the Riesz transform is −½∬|χ(t)−χ(t′)|²k_1(t−t′), which is bounded for χ of bounded variation.
Step 3: larger d: average over rotated copies of R^{d_0}. Larger s: take products with Lebesgue measure on R^j or with the object of R2 for order j = s−s_0 > 1 in R^{d−d_0}.

**R4.** Multiply by V_3^{−δ}+εΦ and integrate over the unit sphere of pairs (y,z). For V_3^{−δ}: expand (1−c²)^{−δ/2} in even powers of c.

**R5.** Consider pairs (x,r) at which θ is almost maximal among larger scales (θ(x,t) ≤ A_0(t/r)^{1/2}θ(x,r)). Compactness: if the density oscillates little near such a pair, a limit measure has θ(y,2r) = θ(y,3r) = θ(y,r) for all y in its support. Then θ is constant in r and Marstrand's theorem applies. Use smooth cutoffs in the balls for the weak limits.

**R6.** Apply R5 to μ|_Q.
