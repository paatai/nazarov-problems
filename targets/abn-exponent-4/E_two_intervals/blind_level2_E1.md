Curated by Paata Ivanisvili

# N131, file E1, LEVEL 2 for the Main Theorem (two intervals against every set): statements of the key lemmas, no proofs

Every statement has to be proved in your report or named as a gap. You may change the lemmas. The notation is that of your input file.

**Setting.** |S| = |Sigma| = 1, S a finite union, Sigma = Sigma_1 u Sigma_2 two intervals with gap k, |Sigma_2| = q <= 1/2, B = 1+k = |hull Sigma|, n = max_{Sigma_2}u_Sigma, m = m(S) = max u_S, d = 1-2m in [0,1). a(D) = 2(D(1+D))^{1/2}/(1+2D) (increasing, concave, a(0) = 0, a < 1). For the hull I of some consecutive components of S let lambda_I = max_{S\I}u_S, and H(S) = min_I(|I|n+B lambda_I).

**T2 (large gaps).** With Y = (2/pi)|S|(|Sigma|/2+g)log cot(pi g/(2|Sigma|+4g)), g = gap, sigma_1 >= sigma_2 the lengths: A(S,Sigma) <= max{|Sigma|m(S), (|S|/2)(sigma_1+sigma_2|Sigma|/(4g))} and A(S,Sigma) <= max{|Sigma|m(S), (|S|/2)(sigma_1-|Sigma|/4)+Y/4}. So only k < 1/4 is left.

**T3 (transplantation bound).** Let Sigma_1 = (a_1,b_1) be a component of Sigma, l >= 0 a bounded function on R\Sigma_1, nonincreasing on [b_1,oo), nondecreasing on (-oo,a_1], with A_eta(Sigma,S) <= l(eta) for eta in Sigma\Sigma_1. Then A_xi(Sigma,S) <= |S|u_{Sigma_1}(xi)+E_xi l(X_tau) (exit from Sigma_1) for xi in Sigma_1.

**T7 (mixed bound).** Let I be the hull of some consecutive components of S. Then A_eta(Sigma,S) <= |I|u_Sigma(eta)+|hull Sigma|·max_{S\I}u_S for eta in Sigma. So A_eta(Sigma,S) <= H(S) on Sigma_2.

**K1 (three criteria).** Let a_0 = (1-q)/2, rho = ((q+k)/(1+k))^{1/2}, omega(phi) = (2/pi)arctan(rho cot(phi/2)), H_N = min_{0<phi<pi}(1/2-a_0 sin phi)/omega(phi). A(S,Sigma) <= 1/2 in each of the cases
 (A) d >= k/(1+k); (B) H(S) <= q+(1-q)d; (N) H(S) <= H_N.
Consequence: if A(S,Sigma) > 1/2, then d < k/(1+k), and S has points with large u_S far away from the point x_0 where u_S is maximal: with g(x) = total length of the gaps of S between x_0 and x, r(lambda), l(lambda) = maximum of g over the points of S to the right, to the left of x_0 with u_S >= lambda, and z(d) = max{H_N,q+(1-q)d}/n-1, one has r(lambda)+l(lambda) > D for lambda = (z(d)-D)n/B, 0 < D < z(d).

**K2 (contraction).** If T : S -> S' is a bijection of finite unions that is a translation on every component and |Tx-Ty| <= |x-y|, then u_S <= u_{S'} o T.

**K3 (convexity).** If a part Q of S = S^0 u (Q+sigma) is moved, sigma -> u_{S_sigma}(x), x in S^0, and sigma -> u_{S_sigma}(y+sigma), y in Q, are log-convex.

**K4 (three points).** |S| = 1; y_L < x < y_R in S, l, r >= 1/10 the total lengths of the gaps of S between y_L and x, x and y_R. Then u_S(x)+a(l)u_S(y_L)+a(r)u_S(y_R) <= 1/2 (the term with y_L or y_R may be omitted). For three components P_L, C, P_R: u_S <= 1/2-f_l(|P_L|)-f_r(|P_R|) on C with an explicit f_r(p) >= a(r)max_P U, U = u of two intervals of lengths 1-p, p at distance r; f_{1/10}(p) >= .4p, and >= p(1-2.08p)/2 for p <= 1/16.

**K5 (small gaps).** |S| = 1, u_S(x_0) = (1-d)/2, y in S, g(y) > 0. Then d >= 8 min(g(y),1/10)u_S(y)^2.

**K6 (two levels).** |S| = 1, u_S(x_0) = m(S) = (1-d)/2, d <= 1/21, lambda_1 > lambda_2 > 0, r(lambda_i)+l(lambda_i) >= D_i, D_1 >= .24, D_1+.24 <= D_2 <= 3. Then d >= 2(1-2.6d-20d^2)·min{lambda_1 a(D_1-.24)+lambda_2 a(D_2-D_1-.24), lambda_1 a(D_2-.48)}.

**K7 (end).** With explicit upper bounds for n and lower bounds for H_N the inequalities K1, K4, K5, K6 contradict each other for q <= 10^6 k; this is a finite number of elementary inequalities in (q,k), which were verified with ball arithmetic (one level: d >= 2(n/B)max_D (z(d)-D)a(D-1/10); two levels for k <= 1/20). In the limit k -> 0, q/k -> 0 one level is not enough, two levels are (n ~ q/(4k^{1/2}), H_N ~ pi n). For q >= 10^6 k a direct argument: the loss U-u_Sigma on Sigma_2 near the gap, U = u_{hull Sigma}, is at least .56q^{1/2}/log(16.01q/k), and T3, T7 with lambda = q^{1/2}/(6 log(16.01q/k)).

You need not repeat the ball arithmetic completely: check the reduction, and test the final inequalities with your own program on a grid and on some boxes.
