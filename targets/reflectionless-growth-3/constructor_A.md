Curated by Paata Ivanisvili

# Reflectionless measures without growth condition: ordered weights as complete parameters (N060)

Problem N060. Constructor A, 22 December 2026, 09:00 - 11:35 PT. "The paper" is `paper/reflectionless-products/main.tex`, version 17.

**Status: PARTIAL (a complete description of a natural infinite-dimensional class).** Proved: for the kernel k(t) = sign(t)|t|^{-beta}, 0 < beta < 1, the k-reflectionless measures on the line whose support is an infinite closed discrete set bounded below are parametrized, one-to-one and continuously, by an ARBITRARY sequence of positive weights with infinite sum, a dilation and a translation. So every sequence of weights occurs, the positions are determined by the weights up to an increasing affine map, and they are the limits of an explicit sequence of finite convex minimization problems. For two-sided sequences with infinite mass on both sides existence is proved. In R^d this describes all reflectionless measures for the s-Riesz transform, s in (d-1,d), that are carried by a locally finite infinite family of parallel hyperplanes in a half-space. In particular no description by finitely many parameters exists, and none by growth: the free parameter is a sequence. NOT claimed: uniqueness for two-sided sequences without periodicity, supports with accumulation points or with a non-atomic part, measures that are not product measures.

## 1. Claims

Definitions (as in the paper). 0 < beta < 1, k(t) = sign(t)|t|^{-beta}, k(0) = 0. A locally finite positive measure nu on R has restricted growth if int (1+|t|)^{-1-beta} dnu < infinity; k-reflectionless is defined in the paper, Section 1.2. We only use:

(C) [paper, Lemma lem:pointwise] if nu = sum_j w_j delta_{p_j}, w_j > 0, the p_j distinct without finite accumulation point, has restricted growth, then nu is k-reflectionless if and only if F_i - F_{i'} = 0 for all i, i', where

F_i - F_{i'} := sum_j w_j [k(p_i - p_j) - k(p_{i'} - p_j)]   (absolutely convergent).

(The hypothesis (H1) of that lemma holds because a bounded interval contains finitely many p_j and k(0) = 0, and W_nu(p_i) - W_nu(p_{i'}) = F_i - F_{i'}.)

(F) [paper, Theorem F] a nonzero finite k-reflectionless measure is a single atom.

(A) [paper, Theorem A] m_{d-1} (x) nu is reflectionless for R^s, beta = s-d+1, if and only if nu is k-reflectionless.

**Theorem 1.** Let w = (w_0, w_1, ...) be positive numbers.
(a) If sum w_j = infinity, there are p_0 < p_1 < ... -> infinity such that sum_j w_j delta_{p_j} is k-reflectionless. If sum w_j < infinity, there are none.
(b) The points are unique up to an increasing affine map.
(c) Let P(w) be the solution with P_0 = 0, P_1 = 1. If w^{(n)}, w have infinite sums and w^{(n)}_j -> w_j for every j, then P_j(w^{(n)}) -> P_j(w) for every j.
(d) Let x^{(n)} be the unique solution x_0 < ... < x_n of sum_{j<=n, j != i} w_j k(x_i - x_j) = x_i (0 <= i <= n). If sum w_j = infinity, then for n >= i+1
(x^{(n)}_{i+1} - x^{(n)}_i)/(x^{(n)}_1 - x^{(n)}_0) >= P_{i+1}(w) - P_i(w), with convergence as n -> infinity.
Hence (w,a,b) -> sum_j w_j delta_{a+bP_j(w)} is a bijection from {w > 0, sum w = infinity} x R x (0,infinity) onto the set of k-reflectionless measures with infinite support, bounded below, without finite accumulation points.

**Theorem 2.** If (w_j), j in Z, are positive with sum_{j<0} w_j = sum_{j>0} w_j = infinity, there are p_j, increasing in j, p_j -> +-infinity as j -> +-infinity, such that sum_j w_j delta_{p_j} is k-reflectionless.

**Corollary 3.** Let d >= 2, s in (d-1,d), L a hyperplane with unit normal v, w_0, w_1, ... > 0 with infinite sum. There are 0 = p_0 < p_1 < ... -> infinity such that sum_j w_j H^{d-1}|_{L+p_jv} is reflectionless for R^s, and (p_j) is unique up to a positive factor.

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Lemmas 1 - 7 | [proved] |
| Theorem 1 (a), (b), (c), (d) | [proved], using (C), (F) |
| Theorem 2 | [proved], using (C) |
| Corollary 3 | [proved], using (A) |
| Monotone ratios, checked on 180 random examples (`code_A/test_monotone.py`) | [numerical], not used |
| Uniqueness for two-sided sequences | open |

## 3. Finite and infinite equilibria

**Notation.** A *configuration* is a finite or infinite increasing sequence of points p_j, j in an interval J of Z, without finite accumulation point, with weights w_j > 0 and sum_j w_j (1+|p_j|)^{-1-beta} < infinity. Gaps: g_i = p_{i+1} - p_i. For theta >= 0 the configuration is a *theta-equilibrium* if F_i - F_{i'} = theta (p_i - p_{i'}) for all i, i' in J. By (C), for infinite J the measure sum w_j delta_{p_j} is k-reflectionless if and only if it is a 0-equilibrium. Translations preserve theta-equilibria. If p is a theta-equilibrium and b > 0, then bp is a b^{-1-beta} theta-equilibrium, since k(bt) = b^{-beta} k(t).

**Lemma 1 (gap identity).** A configuration is a theta-equilibrium if and only if for all i with i, i+1 in J

(w_i + w_{i+1}) g_i^{-beta} = theta g_i + sum_{j > i+1} w_j [ (p_j - p_{i+1})^{-beta} - (p_j - p_i)^{-beta} ] + sum_{j < i} w_j [ (p_i - p_j)^{-beta} - (p_{i+1} - p_j)^{-beta} ].   (1)

All terms on the right are >= 0, those of the two sums are > 0.

Proof. In F_{i+1} - F_i the terms j = i and j = i+1 are w_i g_i^{-beta} and -w_{i+1} k(p_i - p_{i+1}) = w_{i+1} g_i^{-beta}; for j > i+1 the term is w_j[-(p_j-p_{i+1})^{-beta} + (p_j-p_i)^{-beta}], for j < i it is w_j[(p_{i+1}-p_j)^{-beta} - (p_i-p_j)^{-beta}]. So (1) says F_{i+1} - F_i = theta g_i. Sum over consecutive indices. QED

**Lemma 2 (neighbouring gaps are comparable).** In a theta-equilibrium, theta >= 0, if i, i+1, i+2 in J, then
g_i <= C(w_i + w_{i+1}, w_{i+2}) g_{i+1} and g_{i+1} <= C(w_{i+1} + w_{i+2}, w_i) g_i, where C(u,v) = max(1, (u/((1-2^{-beta}) v))^{1/beta}).

Proof. Keep in (1) only the term j = i+2: (w_i+w_{i+1}) g_i^{-beta} >= w_{i+2}[g_{i+1}^{-beta} - (g_i+g_{i+1})^{-beta}]. If g_i >= g_{i+1}, the bracket is at least (1-2^{-beta}) g_{i+1}^{-beta}, which gives the first bound. The second follows in the same way from (1) for the gap i+1 and its term j = i. QED

**Lemma 3 (finite equilibria).** Let n >= 1, w_0, ..., w_n > 0 and theta > 0. There is exactly one x_0 < ... < x_n with sum_{j != i} w_j k(x_i - x_j) = theta x_i for all i. Every theta-equilibrium of these weights is a translate of it. We write gamma^{(n)} = (gamma^{(n)}_0, ..., gamma^{(n)}_{n-1}) for its gaps for theta = 1; for general theta the gaps are theta^{-1/(1+beta)} gamma^{(n)}.

Proof. Let U(x) = -(1-beta)^{-1} sum_{i<j} w_i w_j |x_i - x_j|^{1-beta} + (theta/2) sum_i w_i x_i^2 on the closed convex set X = {x_0 <= ... <= x_n}. U is continuous and tends to infinity at infinity (1-beta < 2), so it has a minimizer. If the minimizer had coinciding points, take a maximal block of indices a, ..., b, a < b, with the same position, and move x_b to the right by delta. For small delta > 0 the order is kept, the pairs inside the block change U by -c delta^{1-beta}, c > 0, and all other terms by O(delta); so U decreases, a contradiction. So the minimizer lies in the interior of X, where dU/dx_i = w_i(-sum_{j != i} w_j k(x_i-x_j) + theta x_i) = 0. On the interior of X, U is strictly convex, because -t^{1-beta} is convex on (0,infinity); so it has only one critical point there. If p is a theta-equilibrium, then F_i := sum_j w_j k(p_i-p_j) = theta p_i + c for some constant c, and the translate p + c/theta is a critical point. The scaling was noted above. QED

**Lemma 4 (no residual confinement).** Let p be a theta-equilibrium with J = {0,1,2,...} or J = Z, p_0 = 0, p_j -> infinity as j -> infinity, and sum_{j>0} w_j = infinity. Then theta = 0.

Proof. Let i >= 0, m >= i. In F_i - F_0 = sum_j w_j[k(p_i-p_j) - k(-p_j)] the terms with j > m equal w_j[p_j^{-beta} - (p_j-p_i)^{-beta}] <= 0, the terms with j < 0 equal w_j[(p_i+|p_j|)^{-beta} - |p_j|^{-beta}] <= 0, and -k(-p_j) = p_j^{-beta} for 1 <= j <= m, -k(-p_0) = 0. So
theta p_i = F_i - F_0 <= sum_{0<=j<=m} w_j k(p_i - p_j) + Phi_m, Phi_m := sum_{1<=j<=m} w_j p_j^{-beta}.
Multiply by w_i and sum over 0 <= i <= m. The double sum of w_i w_j k(p_i-p_j) vanishes because k is odd. With M_m = sum_{0<=i<=m} w_i and A_m = sum_{0<=i<=m} w_i p_i we get

theta A_m <= M_m Phi_m for all m >= 1.   (2)

Suppose theta > 0. As M_m -> infinity and p_i -> infinity, A_m/M_m -> infinity, so Phi_m -> infinity by (2). Let eps > 0 and choose N with sum_{j>N} a_j <= eps, a_j := w_j p_j^{-1-beta}. For m > N put M' = sum_{N<j<=m} w_j = sum_{N<j<=m} a_j p_j^{1+beta} and Phi' = sum_{N<j<=m} a_j p_j. Both p_j^{1+beta} and p_j increase with j, so Chebyshev's sum inequality with the weights a_j gives
M' Phi' <= (sum_{N<j<=m} a_j)(sum_{N<j<=m} a_j p_j^{2+beta}) <= eps A_m.
Since M_m/M' -> 1 and Phi_m/Phi' -> 1 as m -> infinity, (2) gives theta <= (1+o(1)) eps. Hence theta = 0. QED

## 4. Existence: Theorem 1(a), Theorem 2

**Lemma 5 (limits).** Let J = {0,1,2,...} or J = Z. For n = 1,2,... let p^{(n)} be a theta_n-equilibrium with weights w^{(n)}_j on an interval J_n of Z, where J_n is contained in J, p^{(n)}_0 = 0, p^{(n)}_1 = 1, and every j in J lies in J_n for large n. Suppose that w^{(n)}_j -> w_j > 0 for every j in J, sum_{j>0} w_j = infinity and, if J = Z, sum_{j<0} w_j = infinity. Then a subsequence of p^{(n)} converges, for every j in J, to a 0-equilibrium p with the weights w, with p_0 = 0, p_1 = 1, p_j -> infinity as j -> infinity and, if J = Z, p_j -> -infinity as j -> -infinity.

Proof. By Lemma 2 and g_0^{(n)} = 1, for every i the gaps g_i^{(n)} lie, for large n, in a compact subset of (0,infinity) that does not depend on n (the weights w_j^{(n)}, j fixed, are bounded and bounded away from 0). Equation (1) with i = 0 and the mean value theorem give, for large n,

theta_n + beta sum_{j>=2} w^{(n)}_j (p^{(n)}_j)^{-1-beta} + beta sum_{j<0} w^{(n)}_j (1+|p^{(n)}_j|)^{-1-beta} <= w^{(n)}_0 + w^{(n)}_1 <= C_0.   (3)

(indeed (t-1)^{-beta} - t^{-beta} >= beta t^{-1-beta} and t^{-beta} - (1+t)^{-beta} >= beta(1+t)^{-1-beta}). By a diagonal argument we pass to a subsequence with g_i^{(n)} -> g_i in (0,infinity) for every i; then p_j^{(n)} -> p_j for every j in J, p increasing. By (3) and Fatou's lemma sum_{j>=2} w_j p_j^{-1-beta} + sum_{j<0} w_j(1+|p_j|)^{-1-beta} <= C_0/beta. If p_j stayed bounded as j -> infinity, sum_{j>0} w_j would be finite; so p_j -> infinity, and likewise p_j -> -infinity as j -> -infinity if J = Z. So p is a configuration.

For N >= 1 let tau_{n,N} = theta_n + beta sum_{|j|>N} w_j^{(n)} |p_j^{(n)}|^{-1-beta} (sum over j in J_n). By (3) these numbers are bounded for N >= 2 and large n (for j < -N, 1+|p_j^{(n)}| <= C|p_j^{(n)}|, as |p^{(n)}_{-1}| is bounded below). Passing to a further subsequence, tau_{n,N} -> tau_N for every N >= 2; tau_N is nonincreasing in N, and we put Theta = lim_N tau_N >= 0. Fix i and N > |i|+1. In (1) for p^{(n)} each term with j > N is beta g_i^{(n)} w_j^{(n)} (p_j^{(n)} - xi)^{-1-beta} with some xi in (p_i^{(n)}, p_{i+1}^{(n)}), and each term with j < -N is beta g_i^{(n)} w_j^{(n)} (xi + |p_j^{(n)}|)^{-1-beta}. Hence each of them is beta g_i^{(n)} w_j^{(n)} |p_j^{(n)}|^{-1-beta} times a factor in [1-eta_{n,N}, 1+eta_{n,N}], where eta_{n,N} -> eta_N as n -> infinity and eta_N -> 0 as N -> infinity, because |p_{+-N}| -> infinity. So (1) for p^{(n)} reads
(w_i^{(n)}+w_{i+1}^{(n)})(g_i^{(n)})^{-beta} = (sum over |j| <= N, j != i, i+1) + g_i^{(n)} tau_{n,N} (1 + O(eta_{n,N})).
Let n -> infinity and then N -> infinity: p satisfies (1) with theta = Theta. (The sums over |j| <= N converge as N -> infinity because p is a configuration.) By Lemma 4, Theta = 0. QED

*Proof of Theorem 1(a).* Let sum w_j = infinity. Let p^{(n)} be the equilibrium of the weights w_0, ..., w_n from Lemma 3, translated and dilated so that p_0^{(n)} = 0, p_1^{(n)} = 1. Lemma 5 with J_n = {0,...,n} and w^{(n)}_j = w_j gives a 0-equilibrium, and (C) applies. If sum w_j < infinity, a k-reflectionless sum w_j delta_{p_j} would be a finite measure with infinitely many atoms, against (F). QED

*Proof of Theorem 2.* The same with J_n = {-n,...,n}, J = Z. QED

## 5. The response of the gaps to a confinement is monotone

Let z_0 < z_1 < z_2 < ... be a configuration on {0,1,2,...} with weights w_j, and g_l = z_{l+1} - z_l. For i, l >= 0, l != i, put

A_i(j) = g_i^{-1} int_{z_i}^{z_{i+1}} beta(1+beta) |z_j - x|^{-2-beta} dx  (j != i, i+1),
Q_{il} = g_l sum_{j >= l+1} w_j A_i(j) if l > i,   Q_{il} = g_l sum_{j <= l} w_j A_i(j) if l < i.

These numbers are positive, and sum_{l>i} Q_{il} = sum_{j>=i+2} w_j A_i(j)(z_j - z_{i+1}) < infinity.

**Lemma 6.** (i) Q_{il} <= Q_{i+1,l} for l >= i+2, and Q_{il} >= Q_{i+1,l} for l <= i-1.
(ii) Let the points z_0, ..., z_m move differentiably, with velocities z'_j, the other points being fixed, and write g'_l = g_l rho_l. Then for every i >= 0
(F_{i+1} - F_i)' = -g_i sum_{l != i} Q_{il}(rho_i - rho_l) - beta (F_{i+1} - F_i) rho_i.   (4)

Proof. (i) A_i(j) is the mean of beta(1+beta)|z_j-x|^{-2-beta} over the gap i. If j >= i+3, both gaps i and i+1 lie to the left of z_j and the function increases in x there, so A_i(j) <= A_{i+1}(j); if l >= i+2, all j in the definition of Q_{il} and Q_{i+1,l} satisfy j >= i+3. If j <= i-1, both gaps lie to the right of z_j and the function decreases, so A_i(j) >= A_{i+1}(j); if l <= i-1, all j involved satisfy j <= i-1.
(ii) Let a(t) = beta|t|^{-1-beta}, so k' = -a, and a(t)t = beta k(t). For j >= i+2, g_i A_i(j) = a(z_j-z_{i+1}) - a(z_j-z_i), and for j <= i-1, g_i A_i(j) = a(z_i-z_j) - a(z_{i+1}-z_j). The derivative of w_j[k(z_{i+1}-z_j) - k(z_i-z_j)] is -w_j a(g_i) g'_i for j = i and for j = i+1. For j >= i+2 it is, with S = sum_{l=i+1}^{j-1} g'_l,
w_j[a(z_j-z_{i+1}) S - a(z_j-z_i)(S+g'_i)] = w_j[g_i A_i(j) S - a(z_j-z_i) g'_i],
and for j <= i-1, with S = sum_{l=j}^{i-1} g'_l,
w_j[-a(z_{i+1}-z_j)(S+g'_i) + a(z_i-z_j) S] = w_j[g_i A_i(j) S - a(z_{i+1}-z_j) g'_i].
Summing over j (the terms with fixed z_j, j > m, converge locally uniformly with their derivatives) and exchanging the order of the sums over j and l,
(F_{i+1}-F_i)' = -D_i g_i rho_i + g_i sum_{l != i} Q_{il} rho_l,   (5)
D_i = (w_i+w_{i+1}) a(g_i) + sum_{j>=i+2} w_j a(z_j-z_i) + sum_{j<=i-1} w_j a(z_{i+1}-z_j).
The algebra that led to (5), with z_j in place of z'_j and rho = 1, gives
-D_i g_i + g_i sum_{l != i} Q_{il} = -sum_j w_j[a(z_{i+1}-z_j)(z_{i+1}-z_j) - a(z_i-z_j)(z_i-z_j)] = -beta(F_{i+1}-F_i).
Inserting D_i g_i = g_i sum_{l != i} Q_{il} + beta(F_{i+1}-F_i) in (5) gives (4). QED

**Lemma 7 (monotone solutions).** Let n >= 1, I = {0,...,n-1}, Q_{il} >= 0 for i != l in I, K_i > 0, with Q_{il} <= Q_{i+1,l} for l >= i+2, Q_{il} >= Q_{i+1,l} for l <= i-1, and K_0 <= K_1 <= ... <= K_{n-1}. Then the matrix N, (N phi)_i = sum_{l in I, l != i} Q_{il}(phi_i - phi_l) + K_i phi_i, is invertible, N^{-1} has nonnegative entries, and the solution phi of N phi = (1,...,1) satisfies phi_0 >= phi_1 >= ... >= phi_{n-1} > 0 and phi_0 <= 1/K_0.

Proof. N has nonpositive off-diagonal entries and row sums K_i > 0, so it is strictly diagonally dominant with a positive diagonal. By Gershgorin's theorem its eigenvalues have positive real parts, e^{-tN} has nonnegative entries and tends to 0 exponentially, and N^{-1} = int_0^infinity e^{-tN} dt has nonnegative entries. So phi = int_0^infinity f(t) dt with f(t) = e^{-tN}(1,...,1) >= 0, f' = -Nf, f(0) = (1,...,1). If phi_i <= 0 at a minimum point i, then (N phi)_i <= 0, a contradiction; so phi > 0. At a maximum point i, K_i phi_i <= 1, so max phi <= 1/K_i <= 1/K_0.
Let d_i = f_i - f_{i+1}, 0 <= i <= n-2. With R_i(m) = sum_{l in I, l > m} Q_{il} (m >= i) and L_i(m) = sum_{l <= m} Q_{il} (m < i), summation by parts gives
f'_i = -sum_{m=i}^{n-2} R_i(m) d_m + sum_{m=0}^{i-1} L_i(m) d_m - K_i f_i.
Subtract the same formula for i+1:
d'_i = sum_{m=i+1}^{n-2} [R_{i+1}(m) - R_i(m)] d_m + sum_{m=0}^{i-1} [L_i(m) - L_{i+1}(m)] d_m - [R_i(i) + L_{i+1}(i) + K_i] d_i + (K_{i+1} - K_i) f_{i+1}.
For m >= i+1 the bracket R_{i+1}(m) - R_i(m) is a sum of Q_{i+1,l} - Q_{il} >= 0 over l >= i+2, and for m <= i-1 the bracket L_i(m) - L_{i+1}(m) is a sum of Q_{il} - Q_{i+1,l} >= 0 over l <= i-1. So d' = Cd + s with a matrix C whose off-diagonal entries are >= 0 and s(t) >= 0, and d(0) = 0. Hence d(t) = int_0^t e^{(t-r)C} s(r) dr >= 0, and phi_i - phi_{i+1} = int d_i >= 0. QED

**Proposition 8 (squeezing).** Let q_0 < q_1 < ... be a 0-equilibrium on {0,1,2,...} with weights w_j. Then for all n >= 1 and 0 <= i <= n-1

(q_{i+1} - q_i)/(q_1 - q_0) <= gamma^{(n)}_i / gamma^{(n)}_0.   (6)

Proof. Fix n. For g = (g_0,...,g_{n-1}) in (0,infinity)^n let z(g) be the configuration with z_j = q_j for j >= n and z_i = q_n - sum_{l=i}^{n-1} g_l for i < n. We look for a curve g(theta), theta >= 0, with g(0) = (q_{i+1}-q_i)_{i<n} and

F_{i+1} - F_i = theta g_i   (0 <= i <= n-1)   (7)

for z(g(theta)). (Only the gaps i <= n-1 are asked to be in equilibrium.) At theta = 0, (7) holds since q is a 0-equilibrium.

*Local solution.* Let Xi_i(g,theta) = F_{i+1} - F_i - theta g_i, a C^1 map on (0,infinity)^n x R. At a zero of Xi with theta >= 0, by (4), for a velocity g'_l = g_l rho_l (l <= n-1), rho_l = 0 (l >= n), the derivative of Xi_i in the direction g' is
-g_i { sum_{l != i} Q_{il}(rho_i - rho_l) + (1+beta) theta rho_i } = -g_i (N rho)_i,
where N is the matrix of Lemma 7 with the Q_{il}, i, l in I, and K_i = (1+beta) theta + sum_{l>=n} Q_{il} > 0. By Lemma 6(i) the hypotheses of Lemma 7 hold (for i+1 <= n-1 and l >= n we have l >= i+2). So N is invertible, and the implicit function theorem gives a C^1 curve near every such zero; along it -g_i(N rho)_i - g_i = 0, where g'_i = dg_i/dtheta = g_i rho_i. So phi = -rho solves N phi = (1,...,1), and Lemma 7 gives

0 > d/dtheta log g_{n-1} >= ... >= d/dtheta log g_1 >= d/dtheta log g_0 >= -1/K_0 >= -1/((1+beta) theta).   (8)

(The last bound for theta > 0.)

*Global solution.* Let [0,theta*) be the maximal interval on which the C^1 solution curve through g(0) exists. By (8) the g_i decrease, and for a fixed small eps > 0 and eps <= theta < theta*, g_i(theta) >= g_i(eps)(theta/eps)^{-1/(1+beta)}. If theta* < infinity, then g(theta) converges, as theta -> theta*, to a point of (0,infinity)^n that satisfies (7) with theta*, and the curve can be continued. So theta* = infinity.

*theta -> infinity.* Let h_i(theta) = theta^{1/(1+beta)} g_i(theta). By (8), h_i is nondecreasing for theta > 0, so h_i(theta) >= h_i(1) > 0 for theta >= 1. By (7) and the computation in Lemma 1, (w_i+w_{i+1}) g_i^{-beta} >= theta g_i, so h_i^{1+beta} <= w_i + w_{i+1}. So h(theta) stays in a compact subset of (0,infinity)^n. Multiply (7) by theta^{-beta/(1+beta)}. The right side becomes h_i. The part of F_{i+1}-F_i coming from the particles 0,...,n becomes the corresponding expression for the particles with the gaps h (homogeneity of k). The part coming from j > n has modulus at most
theta^{-beta/(1+beta)} g_i sum_{j>n} w_j beta (q_j - q_n)^{-1-beta},
which tends to 0. So every limit point of h(theta) as theta -> infinity is the vector of gaps of a 1-equilibrium of the weights w_0,...,w_n, that is gamma^{(n)}, by Lemma 3. Hence h(theta) -> gamma^{(n)}.

*Conclusion.* By (8), log(g_i(theta)/g_0(theta)) is nondecreasing in theta. Its value at theta = 0 is the logarithm of the left side of (6), and its limit is that of the right side. QED

## 6. Uniqueness: Theorem 1(b), (c), (d)

Let sum w_j = infinity, and let p be the 0-equilibrium constructed in the proof of Theorem 1(a), p_0 = 0, p_1 = 1: for a subsequence n_k, p_{i+1} - p_i = lim_k gamma^{(n_k)}_i/gamma^{(n_k)}_0 for every i. Let q be any 0-equilibrium with the weights w on {0,1,...}, with q_0 = 0, q_1 = 1, q_j -> infinity. By (6), q_{i+1} - q_i <= p_{i+1} - p_i for all i, so 1 < q_j <= p_j for all j >= 2. Equation (1) with theta = 0 and i = 0, for p and for q, reads

sum_{j>=2} w_j [ (p_j-1)^{-beta} - p_j^{-beta} ] = w_0 + w_1 = sum_{j>=2} w_j [ (q_j-1)^{-beta} - q_j^{-beta} ].

The function t -> (t-1)^{-beta} - t^{-beta} is strictly decreasing on (1,infinity). So q_j = p_j for all j >= 2. This proves (b), since every 0-equilibrium can be normalized by an increasing affine map (two k-reflectionless measures as in (b) are 0-equilibria by (C)).

(d) The inequality is (6) for q = P(w). By Lemma 5 and (b), every subsequence of n has a further subsequence along which gamma^{(n)}_i/gamma^{(n)}_0 -> P_{i+1}(w) - P_i(w) for every i; so the whole sequence converges.

(c) Apply Lemma 5 with J_n = J = {0,1,...}, theta_n = 0, p^{(n)} = P(w^{(n)}): every subsequence has a further subsequence that converges termwise to a 0-equilibrium with the weights w, 0 and 1 as first points; by (b) it is P(w).

The last statement of Theorem 1: the map is well defined and onto by (a), (b), (C) (list the support increasingly; its points tend to infinity; the sum of the weights is infinite by (F)), and it is one-to-one because the ordered weights, the first point a and the first gap b are determined by the measure. This proves Theorem 1. QED

*Proof of Corollary 3.* sum_j w_j H^{d-1}|_{L+p_jv} is the image of m_{d-1} (x) sum_j w_j delta_{p_j} under a rigid motion; use (A) and Theorem 1. QED

## 7. What this says about the question, and what stays open

The source asks for a full description of the reflectionless measures for s in (d-1,d), lists m_d, one hyperplane and equally spaced equal hyperplanes, and imposes only restricted growth. Theorem 1 gives a full description of one natural class, families of parallel hyperplanes, locally finite and contained in a half-space: they correspond one-to-one to arbitrary sequences of positive masses with infinite sum, up to similarity. So
- the class has infinitely many free parameters, all masses, and no restriction links them;
- the positions carry no further freedom;
- prescribing the support is the wrong parametrization (one equation and one unknown weight per atom, and positivity fails for some supports: paper, Theorem X), prescribing the ordered masses is the right one. For periodic families this was known (paper, Theorem thm:discreteunique).

Open: (1) uniqueness up to affine maps for two-sided sequences; (2) the same for supports with accumulation points and non-atomic parts, where the natural parameter is the family of the intervals of the mass axis that are atoms; (3) measures that are not product measures.

Remark on (1) (heuristic, nothing is claimed). Two two-sided solutions for the same weights can be compared by the same extremal-gap argument if the largest (or the smallest) ratio of corresponding gaps is attained. The proof of Proposition 8 does not apply as it stands, because a finite block now has an exterior on both sides, and the relative response of its gaps to a squeezing need not be monotone; what is missing is a way to exclude that the extremal ratio is approached only at infinity.

## 8. Literature

Read: the paper in the repository with its bibliography (Jaye-Nazarov-Reguera-Tolsa; Jaye-Nazarov I, II; Georgakopoulos-Kolountzakis). Searched on the web after the proofs were written (22 December 2026, about 11:30 PT): equilibria of one-dimensional Riesz gases with prescribed charges, semi-infinite pile-ups with power-law interaction. Closest results found:
- A. Georgakopoulos, M. N. Kolountzakis, *On particles in equilibrium on the real line* (2017; [GK] in the paper): equal particles, summable force, equal spacing if an extremal gap is attained. The comparison of the forces at an extremal gap (last step of Section 6) is their mechanism; the paper already uses it for unequal weights in the periodic case.
- Two unrefereed notes of 2026 (abstract and introduction read): *Equilibria of inverse-square repulsion on the line are arithmetic progressions* (force d^{-s}, 1 < s <= 2) and Z. He, *Rigidity of one-dimensional repulsive equilibria under absolute and principal-value summation* (Zenodo 24794508; every strictly decreasing summable force). Both treat equal particles on the whole line and prove that the gaps are constant. The first one also reads the difference of the forces on two neighbours as a random walk on the gaps. Neither treats unequal weights, half-lines, forces that are not summable (here the exponent is beta < 1), or existence.
- Pile-up problems (e.g. arXiv:1609.03236, arXiv:2105.07163): finitely many equal particles against a wall and the semi-infinite limit for interactions that decay faster; no prescribed weights.
New as far as I can tell: existence for arbitrary weights on a half-line and on the line, the exclusion of a residual confinement (Lemma 4), the monotone response of the gaps (Lemmas 6, 7, Proposition 8), and uniqueness for arbitrary weights on a half-line. Convexity of the finite problem is standard.

## 9. Steps an auditor should attack

1. Lemma 4: the sign of every dropped term, and the limit M_m/M' -> 1, Phi_m/Phi' -> 1 (it uses Phi_m -> infinity, which comes from theta > 0).
2. Lemma 5: that the tail contributes exactly Theta g_i with the same Theta for all i.
3. Formula (4), including the terms j = i, i+1 and the exchange of sums; Lemma 6(i) for l = i+1 and l = i-1 is not claimed and not used.
4. Proposition 8: only the gaps 0,...,n-1 are kept in equilibrium, the particle n is fixed, the exterior is frozen; K_i is nondecreasing.
5. The last step of Section 6 uses 1 < q_j <= p_j for all j >= 2.

## 10. Proposed sheet text (LaTeX)

\item[(30)] \emph{Ordered weights as complete parameters} (twentieth pass). For every sequence $w_0,w_1,\dots$ of positive numbers with $\sum_jw_j=\infty$ there are points $p_0<p_1<\dots\to\infty$ such that $\sum_jw_j\delta_{p_j}$ is $k$-reflectionless, and they are unique up to an increasing affine map; they depend continuously on the weights and are limits of the equilibria of the first $n$ particles in a harmonic confinement. So the $k$-reflectionless measures whose support is infinite, bounded below and without finite accumulation points are parametrized one-to-one by such sequences, a translation and a dilation; in $\R^d$, the reflectionless measures carried by locally finite infinite families of parallel hyperplanes in a half-space correspond, up to similarity, to arbitrary sequences of masses with infinite sum. For two-sided sequences with infinite mass on both sides existence holds. Existence: neighbouring gaps are comparable with constants depending only on the weights, and a virial inequality with Chebyshev's sum inequality shows that no confining force survives in the limit. Uniqueness: when a finite block of particles is squeezed by a growing confinement, the logarithmic derivatives of its gaps are monotone along the block, because the associated jump chain on the gaps is stochastically monotone; so every solution has its largest relative gap at the first gap, and the comparison of forces there gives equality. New as far as we can tell.

## Errata after the audit (22 December 2026; nothing above was changed)
- F1. In the status paragraph, Section 7 and Section 10, "reflectionless measures carried by a family of parallel hyperplanes" means: with one constant density w_j > 0 on each hyperplane, as in Corollary 3. Without this restriction the sentence is false (example in `audit_hostile_A.md`, Section 4).
- F2. "Up to similarity" means: the masses determine the positions up to a translation and a dilation. A dilation of the measure in R^d also changes the densities.
- F3. "And none by growth" is withdrawn. That no finite list of finitely parametrized families suffices is sheet item (4). Uniqueness for periodic families is Theorem thm:discreteunique of the paper; the comparison of forces at an extremal gap is due to Georgakopoulos and Kolountzakis.
- (C) is Corollary cor:discrete of the paper. The continuity in Theorem 1(c) is for termwise convergence.
