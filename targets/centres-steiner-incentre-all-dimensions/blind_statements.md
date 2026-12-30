Curated by Paata Ivanisvili

# Statements for a blind reconstruction (N121, Steiner point and incentre in every dimension)

Setting. K is a convex body in R^d (compact, convex, with interior points), R(K) its circumradius, diam K its diameter, s(K) its Steiner point, s(K) = d * int h_K(theta) theta d sigma(theta), where h_K is the support function and sigma the invariant probability measure on the unit sphere. A centre i of K is the centre of a largest ball contained in K (it need not be unique).

For an integer m >= 2 put c_m = 1/int_0^pi sin^{m-2}t dt and
E_m  = max over 0 <= a <= pi/2 of 1 + c_m [ int_0^a cos t sin^{m-2}t dt + cos a int_a^{(pi+a)/2} sin^{m-2}t dt - int_{(pi+a)/2}^pi sin^{m-2}t dt ],
E'_m = max over 0 <= a <= pi/6 of c_m [ int_0^a cos t sin^{m-2}t dt + cos a int_a^{a+pi/2} sin^{m-2}t dt ].

You may use without proof (checked before): for every d >= 2, every convex body K in R^d and every point Y of K, |s(K)-Y| <= E_d R(K) and |s(K)-Y| <= E'_d diam K.

**Statement T5.** Let d >= 3. For every convex body K in R^d and every centre i of a largest inscribed ball of K:
|s(K)-i| < E_{d-1} R(K) and |s(K)-i| < E'_{d-1} diam K, and both constants are best possible (they are not attained).

(The index is d-1, not d. For 3 <= d <= 7 the statement has been confirmed before; the new part is d >= 8. A proof may use rigorous numerical computations for finitely many d if they are documented with programs; the case of all large d must be done by hand.)
