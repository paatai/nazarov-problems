Curated by Paata Ivanisvili

# N162, B2: level 2 (statements of the key lemmas for Claim 1, without proofs)

Notation: Gamma as in Claim 2, V its vertices, d(z) = dist(z,V), delta = c N^{-A} with |x_i-x_k| >= delta, delta_1 = c delta, f_X = log|.-X|. Fix j < N. I = set of the i in (j,N] with d(x_i) >= 8 delta_1 (all but at most |V| nodes), y in Gamma a point with |y-x_j| <= delta/4, d(y) >= 8 delta_1, N' = max I, E_i = {x_m : m in I, m >= i}. ell = log(1/tau).
D(j,N) = M_N - M_j - sum_{j<i<N} log|x_j-x_i|, M_m = log max_K|w_m|; to show D(j,N) <= C log(1/delta).

**L2-1 (one process, exact accounting).** Let Z be a strong Markov process on Gamma that starts at y and hits every node, T_i the hitting time of E_i, p_i = P(Z_{T_i} = x_i), cost_i = E f_{x_i}(Z_{T_{i+1}}) - f_{x_i}(y). Then D(j,N) <= sum_{i in I, i<N'} (cost_i + ell p_i)^+ + C log(1/delta). (The process is the same for all i.)

**L2-2 (the process).** Z = diffusion with jumps with the generator A of Claim 2 in {d > delta_1}; when Z comes closer than delta_1 to a vertex it is moved at once with a harmonic measure (complement of Gamma without a ball of radius 2 delta_1). A has in addition a *slack on the whole edge of z*:
A f_X(z) <= -c d(z) s_z(X) for all X, where s_z >= 0, s_z(X) = |X-z|^{-2} near z, and for X on the edge e(z) of z, v the vertex next to z: s_z(X) >= c d^{-2} F(|X-v|/d), d = d(z), F(x) = x^{m} for x <= 1/2 and F(x) = x^{-p} for x >= 2 (m, p large numbers that depend on the angles). There is no slack on the other edges, and there cannot be.
The jump kernel J(z,.) is comparable to the kernel P(z,.) of the trace of planar Brownian motion on Gamma (outside of a small neighbourhood of z).

**L2-3 (nodes at a new scale).** Fix a small eta > 0. x_i is an L-node if xi_i := dist(x_i,E_{i+1}) > eta d(x_i). The sum of (cost_i + ell p_i)^+ over all L-nodes is <= C log(1/delta).
(Tool: if e_0 is a point of E with |e_0-v| = e^{o}, then E_z (log|Z_T-v| - o)^+ <= (log|z-v| - o)^+ + C, T the hitting time of E.)

**L2-4 (creeping nodes).** Let x_i be no L-node, X = x_i, and choose the orientation of the edge such that the nearest later node is at the arclength coordinate -xi, xi = xi_i (X = 0); let g be the coordinate of the nearest later node on the other side, but at most c_3 d(X). x_i is *creeping* if xi <= eta_1 g and *splitting* if xi > eta_1 g (eta = eta_1 c_3; first c_3, then eta_1 small, depending on ell). For creeping nodes
cost_i + ell p_i <= 1{|y-x_i| <= C' xi_i} (C + log^+(xi_i/|y-x_i|)).
(So a creeping node costs nothing, except near y. Reason: the entrance density of Z is comparable on the whole interval (-xi,g), and entrances at the distance >= C' xi from X bring more than ell.)
The sum of the right side over all i in I is <= C log(1/delta).

**L2-5 (splitting nodes).** Let g_i be the length of (-xi,g). With the slack of L2-2
cost_i + ell p_i <= E int_0^{T_i} 1{Z_s not in (-xi,g)} [ C g_i J~(Z_s,x_i) - c d(Z_s) s_{Z_s}(x_i) ] ds + 1{|y-x_i| <= C' xi_i}(C + log^+(xi_i/|y-x_i|)), J~ = jump density.
Divide Gamma into regions R (a ray at a vertex v, distance to v in [t/2,t], t dyadic; at most C log(1/delta) regions) and let N_y(R) be the distance of the scales, |log_2(|y-v|/t)|, but at most log_2(r_0/t). Then there are lambda, c' > 0 such that for every splitting node x_i in R with g_i/t in (2^{-n-1},2^{-n}]:
cost_i + ell p_i <= C 2^{-n}( e^{-c' n} + e^{-lambda N_y(R)} ) + 1{|y-x_i| <= C' xi_i}(C + log^+(xi_i/|y-x_i|)).
(Idea: let pi_i be the probability of a jump into the neighbourhood of x_i of size t before T_i. Before such a jump the process either spends with probability >= c a time ~ s on the edge of x_i at scales s near t, where the slack is at least 2^{-C_0 N} in relative units, or it comes from a scale that is at least N dyadic steps away, which has probability <= C e^{-lambda_0 N}.)

**L2-6 (summation).** In one region R there are at most C 2^n splitting nodes with g_i/t in (2^{-n-1},2^{-n}], and only n <= C log(1/delta) occur. So the splitting nodes of R cost at most C + C log(1/delta) e^{-lambda N_y(R)}, and the sum of e^{-lambda N_y(R)} over all regions is bounded.
