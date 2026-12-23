Curated by Paata Ivanisvili

# Note from the worker on forms of higher degree (22 December 2026)

Proofs: `targets/riesz-forms-higher-degree/constructor_A.md` (not yet audited).

1. *A pointwise non-negative remainder never helps, for any pair 1 < s < d.* If c·p_s = (sum over the vertices of positive semi-definite kernels) + N with N ≥ 0, all of the usual size, then N = 0. Reason: (2·area)^{−(d−s)}, the function of the "fractional s-plane", is positive, positive semi-definite about each vertex and orthogonal to p_s. So N can be ignored in the search. (This also gives your observation b_l(0) = 0 for even l.)
2. *For non-integer s only one square function matters.* This is known: by Chousionis–Prat–Tolsa (IMRN 2016, no. 8, Theorem 1.1, arXiv:1410.5272; N222) the Wolff energy is comparable with ∫∫|θ(x,2r)−θ(x,r)|²dr/r dμ for every non-integer s ∈ (0,d) and every Radon measure. So for N041 and N045 it is enough to have multipliers b_l ≥ 0 for all l and b_0(τ) ≥ c·min(τ²,|τ|^{−M}) for some c, M > 0; strict positivity for l ≥ 1 is not needed. (Such a b_0 controls the smoothed density differences; then the compactness argument of the first target, Section 6.4, applies, with Lemma 2.4 of that paper as the rigidity statement. Not written out.)
 For integer s (N037, N050) this does not suffice.
3. *Growth and weights do not help at the three-point level* for s ≥ 62, d−s ≥ 36 and for s ≥ 32, d−s ≥ 60. Five-point forms cannot give the Wolff energy directly for s > 3; for the oscillation of the density they are open.
4. *Test pairs.* (25.5,51) is covered by the pair (27,53) of the integer case (s ≤ 26, d−s ≤ 26). At (15,100), with the null forms of the integer case (class K = 0), the optimal margin on the grid is negative and does not change if the conditions at l = 0 are dropped; active degrees l = 1, 3, 7, 20.
