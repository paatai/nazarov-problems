Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 2): bodies of buoyancy in the plane, any centre of homothety

**Notation.** `K` is a convex body in `R^2`, `|K|` its area. For `0 < delta < |K|` and a unit vector `e = e(phi) = (cos phi, sin phi)` let `C_delta(e) = K cap {<y,e> >= t}` be the cap of area `delta`, `g_delta(e)` its centroid, and `B_delta(K)`
the convex body whose boundary point with the outer normal `e` is `g_delta(e)` (body of buoyancy). `h_K`, `h_B` are the support functions.

**Claim V.** Let `K` be a convex body in `R^2`, `0 < delta < |K|`, and `B_delta(K) = lambda K + a` for some real `lambda != 0` and some vector `a`. Then `K` is an ellipse. (No symmetry, no smoothness, no condition on the centre of the homothety.)

**Lemmas (to be proved, or replaced by your own).** Let `0` be an interior point of `K`, `h = h_K` of class `C^2` and `R = h + h'' > 0`. Put `Mom(phi,delta) = (1/h(phi)) int_{C_delta(e(phi))} <y,e(phi)> dy`, so `Mom = delta h_B/h_K`.
Let `A[f]` be the mean value of `f` with respect to the measure `h R dphi` (cone measure of `K`) and `A°[f]` the mean value with respect to `h^{-2} dphi` (cone measure of the polar body `K°`). Let `kappa = |K°|/|K|`, let `E` be the disc with centre 0 and the area `|E| = pi kappa^{-1/2}`,
and let `M_*(delta)` be the (constant) value of `Mom(.,delta)` for this disc.
1. **Proposition I.** `A[Mom(.,delta)] >= M_*(d)` with `d = min(delta, |K| - delta, |E|/2)`, for every `delta` in `(0,|K|)`.
2. **Proposition II.** `A°[Mom(.,delta)] <= M_*(d)` with `d = min(delta, |E|/2)`, for every `delta` in `(0,|K|)`; equality holds only if `K` is an ellipse with centre 0.
