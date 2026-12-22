Curated by Paata Ivanisvili

# SKETCH — target `centroid-circumcentre-2` (N121), constructor A

**Taken by bc-ccfb61b0 on 22 December 2026, 02:59 PT.** Main problem: is |g − o| ≤ c_d R for all convex bodies in R^d, d ≥ 3 (item 1). Then items 2–4 (diameter and mean width for centroid and circumcentre; boundary centroid with incentre and circumcentre; Steiner point and boundary centroid).

## Idea 1 (certificate linear in N), 04:19 PT
N = sum lambda_j p_j(x)p_j (contact points) maps B into conv{p_j}; fields Y = psi x - N Psi, |Psi| <= psi, have flux >= 0. One pair (psi, Psi) for all N: numerically NOT sharp (limit excess about 0.0098 for d=2, 0.007 for d=3). [The first runs with multipliers had a coding error (matrix product in place of an elementwise product) and are void; rerun below.]
## Idea 2 (equal tilt)
Rank-one decomposition of N with <e_a,v>^2 = tau^2 for all a (tr N(vv^T - tau^2 I) = 0). So a certificate is needed for each tilt tau separately. Being tested.
