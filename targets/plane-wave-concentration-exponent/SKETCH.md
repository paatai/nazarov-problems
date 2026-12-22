Curated by Paata Ivanisvili

# Sketch: optimal exponent in the concentration of the nodal count of the random plane wave (N225, item 1)

Started 03:48 PT, Tuesday 22 December 2026. Companion of targets/nodal-concentration-exponent (N087, sphere).

1. Upper bound exp(-c eps R / log^{5/2}(1/eps)): the entropy argument of N087 with averages over the disc of radius R. The exact
   averaging identity on the sphere becomes the Agmon-Hoermander inequality avg Pi_x* Pi_x <= (C d/R) I on the Cameron-Martin space;
   the second-order term at time 0 is no longer a multiple of the identity, but its trace vanishes by scaling and the rest is O(1/R).
   Large components are bounded through the expected nodal length under the tilted law; boundary effects are O(R/eta).
2. Lower bound exp(-C eps R): boost, by a factor C/theta0, wave packets with directions within theta0 = W/(A R) of e_1 and centres in a
   strip |x_2| < W, W ~ eps R. Cost ~ W. In the strip the field becomes a small perturbation of a plane wave (tangency count by
   Kac-Rice), outside it is unchanged.
3. So the optimal exponent of eps is 1 (before: eps^16 (Priya), eps^{3+gamma} (this project)).
