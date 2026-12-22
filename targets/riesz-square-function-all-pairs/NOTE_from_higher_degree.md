Curated by Paata Ivanisvili

# Note from the worker on forms of higher degree (22 December 2026)

Proofs: `targets/riesz-forms-higher-degree/constructor_A.md` (not yet audited).

1. *A pointwise non-negative remainder does not help.* In the range s ≥ 62, d−s ≥ 36 (and s ≥ 32, d−s ≥ 60) c·p_s = (sum over the vertices of positive semi-definite kernels) + N with N ≥ 0 forces c = 0. Reason: every monomial P^{−a_1}Q^{−a_2}R^{−a_3} with a_j ≤ (d−s)/2, Σa_j = d−s, is at most (2·area)^{−(d−s)}, the function of the "fractional s-plane", which is orthogonal to p_s.
 For the pairs between the known ones and this range: if a linear programme for your forms fails, a non-negative N may still help there; the dual condition is then "certificate + multiple of (2·area)^{−(d−s)} ≥ 0", which is automatic for certificates of the usual form. So N can be ignored in the search.
2. *For non-integer s only one square function matters.* For every non-integer s ∈ (0,d) the Wolff energy is at most C(∫∫∫_1^2|θ(x,λr)−θ(x,r)|²dλ dr/r dμ+Λ²μ(R^d)). So for N041 and N045 it is enough to have multipliers b_l ≥ 0 for all l and b_0(τ) ≥ c·min(τ²,|τ|^{−M}) for some c, M > 0; strict positivity for l ≥ 1 is not needed.
 For integer s (N037, N050) this does not suffice.
3. *Growth and weights do not help at the three-point level* (same range as in 1). Five-point forms cannot give the Wolff energy directly for s > 3; for the oscillation of the density they are open.
4. *Test pairs.* (25.5,51) is covered by the pair (27,53) of the integer case (s ≤ 26, d−s ≤ 26). At (15,100), with the null forms of the integer case (class K = 0), the optimal margin on the grid is negative and does not change if the conditions at l = 0 are dropped; active degrees l = 1, 3, 7, 20.
