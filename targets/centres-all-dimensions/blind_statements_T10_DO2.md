Curated by Paata Ivanisvili

# N121: statements for a blind reconstruction (no proofs, no hints)

## Part T. Boundary centroid and circumcentre in dimension 7

Setting: K is a convex body in R^d (compact, convex, interior points), W(K) its mean width, gamma_d the mean width of a segment of length 1, h_K the support function, c(bd K) the centroid of the boundary with respect to the surface measure, o(K) the centre of the smallest ball that contains K.

Statement T1 (thickness lemma). Let b be the centroid of the boundary of K, mu = d|K|/|bd K|, E a subspace of codimension m >= 1, theta uniformly distributed on the unit sphere of the orthogonal complement of E. For all w in E and r >= 0: E h_K(w+r theta) >= <b,w> + r (m/d) mu.

Statement T2. For every convex body K in R^7: |c(bd K)-o(K)| < (5/(14 gamma_7)) W(K), and the constant is best possible. (The known proof ends with a rigorous computation in finitely many variables; this is allowed.)

Known and allowed: the corresponding statement |c(bd K)-o(K)| < ((d-2)/(2 d gamma_d)) W(K) is true for every d >= 8 and false for d = 3.

## Part D. Centroid and circumcentre against the diameter

K convex body in R^d, g its centroid, B(o,R) the smallest ball that contains K. Delta_d = sup |g-o|/diam K. For 1 <= m <= d-1 let h_{m,d} = (d-m)/(d-m+1) sup_T int T^{d-m+1}/int T^{d-m}, T >= 0 concave on the simplex {w in R^{m+1}: w_j >= 0, sum w_j = 1}, T^2 <= sum_{i<j} w_iw_j. h*_d = max_m h_{m,d}. (Known: Delta_d >= h*_d; h_{1,4} = c_4/2 = 0.34482...)

1. Let o = 0, R = 1, (diam K)^2 = 2(1+delta), p_j the contact points of K with the unit sphere, sum lambda_j = 1, sum lambda_j p_j = 0. Then sum lambda_j <x,p_j>^2 <= delta |x|^2 for all x, and <x,p_j> >= -delta-(1-|x|^2)/2 for x in K.
2. The mean of |x|^2 over K is at most d/(d+2), hence Delta_d <= d(2(d+1)(d+2))^{-1/2}, and this is <= 1.05 h*_d for d >= 50.
3. h*_d <= Delta_d <= 1.05 h*_d for every d >= 4. (4 <= d <= 48 with a rigorous computation.)
4. d = 4: |g-o| < (c_4/2) diam K if (diam K)^2 <= 2.8 R^2. (With a rigorous computation.)
