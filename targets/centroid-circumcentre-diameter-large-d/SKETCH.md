Curated by Paata Ivanisvili

# SKETCH: centroid and circumcentre relative to the diameter, large d (N121)

22 December 2026, from 10:40 PT. G_d = sup |g-o|/diam K over convex bodies K in R^d; c_d is the constant for the circumradius (two antipodal contact points).

**Question of the task.** Is G_d = c_d/2 for all d >= d_0? **No.** Proposition 4 (iii) of `targets/centroid-circumcentre-3/constructor_A.md` already gives G_d > c_d/2 for every d >= 5. So the aim changed to: find the right order of 1/sqrt2 - G_d and the bodies that give it.

**Ideas.**
1. *Stability near diam K = 2R* (the proposed route). Dead: with k contact points in regular position diam/R = sqrt(2k/(k-1)), which is much smaller than 2 for large k, and the height of g loses only O(1/d).
2. *Opposite direction: better bodies.* The product-like body {xi in simplex P_k, |xi|^2+|z|^2 <= 1, z in a thin cone} loses 1/(2k) through the diameter, 1/(2k) through the width of P_k and 1/(d-k) through the cone. Optimal k = d/2, total loss 4/d. Survives: Theorem 1 (a).
3. *Upper bound, one contact point at a time* (Minkowski-Radon towards each p_j separately). Gives only a loss 2/d. The dimension has to be shared between the contact points.
4. *Linear programming over laws of (depth, height over a facet)*, using that the weighted mean of the heights is constant. Better, but not sharp either: the variance a(x) = sum lam_j <x-g,p_j>^2 must be used as a conserved quantity.
5. *Test functions u h(a) (<x-g,p_j> + A)^2 for all contact points together*, u = (1-|x|^2)/2. The squares sum to a + A^2 because sum lam_j <x-g,p_j> = 0. Sharp. Survives: Theorem 1 (b).
6. The diameter enters through one linear algebra fact: N = sum lam_j p_j x p_j <= delta I, diam^2 = 2(1+delta)R^2.

**Not reached.** The value of G_d for a fixed d >= 3.
