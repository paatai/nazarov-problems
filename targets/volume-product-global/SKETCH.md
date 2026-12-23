Curated by Paata Ivanisvili

# SKETCH, target volume-product-global (N112 = Problem 5, N113 = Problem 8); 22 December 2026, from 09:25 PT

Notation. A = A_K(u) = |K ∩ u^⊥|, h = h_K, v(K) = |K||K°|/κ_n² ≤ 1, D(K) = −log v(K). Problem 5: hA = C. S: v(IK) ≥ v(K).
Main problem: N112. The coordinator's candidates: S for all bodies; Problem 5 for n ≥ n_0; B.3: max_u h(u)A(u) ≥ C_0 := (c_n|K|^{n−1}/|K°|)^{1/n}.

## Ideas (10:40 PT)
1. **S splits into two inequalities.** With equality for ellipsoids: (b) |IK| ≥ c_n|K|^{n−1}v^β and (a) |(IK)°| ≥ c_n'|K|^{1−n}v^{1−β}. At the ball (second order, degree k ≥ 4), n = 3: (b) needs β ≥ 1/16,
   (a) needs β ≤ 1/2. For n = 2 both are equalities with β = 0. (b) is a reverse form of Busemann's intersection inequality, (a) a reverse form of Fei's inequality.
2. **High dimension, blow-up.** For a solution, h = C/A. For directions u₀ + a/√n the function A is quadratic at the scale 1/√n (second moments of K), so K near a typical boundary point is round at the
   tangential scale 1. For O(k)×O(n−k)-symmetric limits this gives φ*(s) = σ²s²/2, that is Gaussian marginals. To be made quantitative.
3. **Löwner position.** K ⊂ B with contact points x_i, Σc_i x_i⊗x_i = Id. For a solution A_K ≥ C on S with equality at the x_i. Use this extremality at all contact points at once.
4. **B.3 by symmetrization**: |K| is fixed, |K°| grows; needed: max hA decreases enough.

## Main line (found 11 PT): Problem 5 in every dimension n >= n_0
Position (P): E[rho^{n-1} w⊗w] ∝ Id (kills the degree-2 part of r = rho^{n-1}/E rho^{n-1}); it is isotropic up to absolute constants. G = R r = A_K/mean.
1. E|grad G|^2 = E_{w,w'} r r' K(<w,w'>), K(t) = c_n (1-t^2)^{-3/2}((n-3)t^2-1): all Taylor coefficients of order >= 1 are positive, so the part of degree >= k_0 is
   <= C n E' t^{k_0}(1-t^2)^{-3/2} <= C n^{1-k_0/2} by log-concavity. Same for E|Delta G|^2.
2. Degree 4: ||r_4||^2 <= C P^2 n, P = Poincare constant (<= C log n, Klartag); Stein kernel. So S := E|grad G|^2 <= C P^2/n^2 for EVERY K.
3. For M with h_M = 1/G (a dilate of (IK)°), psi = log h, phi = log rho, d = psi-phi: pointwise 1-e^{-d} <= <grad psi, grad phi>. So E d <= C(S + E d Delta psi) and hence
   E d <= C S + C (nS)^2 + tiny. Consequence for every K: D(IK) <= n E d <= C (log n)^4/n.
4. Solution: K = const*M. Blaschke-Santalo: E|r-1| <= C (n E d)^{1/2} =: delta small. Reverse Hoelder for polynomials: ||r_k|| <= C delta^{1-1/q}; then delta <= C n^{-q}.
5. A_K is then constant up to n^{-9} in the sup norm, K is n^{-9}-round, and the linear contraction (S <= C n^{-2} S) gives S = 0, K = ball.
