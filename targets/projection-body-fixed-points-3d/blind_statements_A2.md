Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1), second part: comparison of solutions of Π²K = cK in R³, and bodies near an ellipsoid

Only definitions, hypotheses and claims. Please prove or refute from this file alone.

## Definitions

* A *convex body* K ⊂ R³ is a compact convex set with non-empty interior; |·| volume, h_K the support function, S_K the surface area measure on S², B the unit ball.
* ΠK is the projection body: h_{ΠK}(u) = |K|u^⊥| for unit vectors u (area of the orthogonal projection). Π²K = Π(ΠK), Π^m the m-th iterate.
* V̄_K is the cone-volume probability measure of a convex body K with 0 in its interior: dV̄_K = h_KdS_K/(3|K|).
* A *prism* is an image A(C×[−1,1]), A ∈ GL(3), C = −C ⊂ R² a convex body. An *ellipsoid* is an affine image of B; a *centred* ellipsoid is a linear image of B.
* The Banach–Mazur distance of K to the ball is the infimum of all t ≥ 1 such that E ⊂ K ⊂ x+t(E−x) for some ellipsoid E with centre x.
* "Exponential rate": the logarithm of the distance is at most C·q^m with constants C and q < 1.

One may use the following known results. (1) The planar log-Minkowski inequality of Böröczky, Lutwak, Yang and Zhang: for convex bodies C = −C, D = −D in the plane, ∫log(h_D/h_C)dV̄_C ≥ ½log(|D|/|C|), V̄_C the cone-volume probability measure, with equality only if C and D are dilates or parallelograms with parallel sides. (2) If Π²K = cK in R³ and K is not a prism, then K is strictly convex and S_{ΠK} has full support.

## Claims

**Theorem 6.** Let K, N ⊂ R³ be convex bodies with Π²K = c_KK and Π²N = c_NN, c_K, c_N > 0. Then
 ∫ log(h_N/h_K) dV̄_K ≥ ⅓ log(c_N/c_K).
If K is not a prism, equality holds only if N is a dilate of K. In particular, if Π²K = cK, then for every centred ellipsoid E and every prism N
 ∫ log(h_E/h_K) dV̄_K ≥ ⅓ log(3π²|E|/(4c)), ∫ log(h_N/h_K) dV̄_K ≥ ⅓ log(8|N|/c).

**Theorem 7.** There is ε₀ > 0 such that for every convex body K ⊂ R³ whose Banach–Mazur distance to the ball is at most 1+ε₀:
(a) the Banach–Mazur distance of Π^mK to the ball tends to 1 as m → ∞, with an exponential rate;
(b) if Π²K = cK for some c > 0, then K is a centred ellipsoid;
(c) |ΠK| ≥ (3π²/4)|K|², with equality only if K is an ellipsoid.
No smoothness of K is assumed.

**Proposition 8.** Let R denote the average over great circles, Rφ(X) = (1/2π)∫_{X^⊥∩S²}φ. For every ε > 0 there is η > 0 such that every convex body N = −N ⊂ R³ with (1−η)B ⊂ N ⊂ (1+η)B, for which the mean of h_N over S² is 1, satisfies
 ‖∇(π^{−1}h_{ΠN}−2Rh_N)‖_{L²(S²)} ≤ ε‖∇h_N‖_{L²(S²)}.
