Curated by Paata Ivanisvili

# Hints (for a blind reader who is stuck). Problem N134, target semi-one-sided-maximizers

*Main idea.* Write μ = Mμ̄ with a probability measure μ̄. Then e^{2M}cost_μ(K)² is a smooth function of M and of finitely many Fourier coefficients
of μ̄, and maximizing over μ̄ is an envelope problem on a compact set that does not depend on M.

*Order of the lemmas.*
1. e^{2μ(𝕋)}cost_μ(K)² is a real-analytic function of μ(𝕋), μ̂(1), …, μ̂(N) (Gram determinants of the reversed partial sums of δ_μ; the determinants
   in the denominator stay ≥ 1 for all complex parameters). Its derivative in a direction ν is 2e^{2μ(𝕋)}∫|v|²dν, first for ν ≥ 0 from (F1), then for real ν by
   linearity.
2. An envelope theorem of Danskin type: a maximum over a compact set has one-sided derivatives, given by the maximum and the minimum of the
   partial derivatives over the maximizers. At a maximizer the partial derivative in M is 2e^{2M}V² by (F2).
3. Proposition 2: measures with k equal atoms at the k-th roots of unity give cost² = 1+4M² for the head {k}; then the theorem of Fejér and Riesz.
4. Corollary 3: compare the integral formula with the one for D (F3), and choose β small in (F4).
5. Proposition 4: write the minimizer as a multiple of x = P_+(δ̄P) with a sparse polynomial P, and use that z d/dz is a derivation
   that maps the span of z^k, k ∈ K, to itself; so the term with z d/dz P is orthogonal to x.
6. Corollary 5: the kernel of |D| is 1/(2sin²(s/2)), and |v|² is maximal at the atoms. For (ii) minimize over all functions with the same maximum
   and the same integral (a rearrangement argument around each atom).
