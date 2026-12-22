Curated by Paata Ivanisvili

# Blind reconstruction A (target large-spaces-4)

Statement file: `blind_statements_A.md`, md5 fa5198a1fb6fbd04469213bab49484fd. Read so far: the statement file, the rules, and `paper/large-spaces/main.tex` (definitions, its formula (elementary) and Theorem fdclasses). No other file of this folder, no git history.

Final version (22 December 2026, about 08:40 PT). Version 1 was saved at 07:48 PT.

Levels. Level 1 (statement file, rules, definitions of the paper only): 07:07 - 08:22 PT. In that time I proved Theorem 2, Proposition 3 and the partial range of Theorem 1 in Section 4. At 08:22:30 PT I opened the hints file `blind_hints_A.md` (md5 ef9c726c28abf8d7077f62986107a6e1). Theorem 1 in full (Section 3) was completed at level 2: hints 4 and 5 for Theorem 1 were decisive, namely to keep two thresholds fixed until the uncovered mass has dropped to a power of itself, to pay for the number of steps by Cauchy-Schwarz, and then to lower the thresholds. The approximation statement (hint 1) and the use of a quadratic potential with a choice of sign (hints 2, 3) I also had at level 1.

| Claim | Verdict | Level | Where |
|---|---|---|---|
| Theorem 1 (a) | VALID, complete proof | 2 | Sections 3.1 - 3.4, 3.6 |
| Theorem 1 (b) | VALID, complete proof; the exponents can be improved | 2 | Sections 3.1 - 3.5, 3.7 |
| Theorem 2 | VALID, complete proof | 1 | Section 1 |
| Proposition 3 | VALID, complete proof | 1 | Section 2 |

Notation: |x| is the vector of absolute values, |x|_2 the Euclidean norm, S_+ = {a in R^m : a >= 0, |a|_2 = 1}, lambda_a(K) the least lambda >= 0 such that some v in lambda K has |v| >= a (coordinatewise). So L(K) = max over a in S_+ of lambda_a(K). For b >= 0, max over v in K of sum_j b_j |v_j| = max over sign vectors tau of h_K(tau b), because sum_j b_j |v_j| = max_tau <tau b, v>.

## 1. Theorem 2

Let eps in (0,1), N >= 1. Put q = 2^N, choose an integer n >= 4/eps^2, and put g = floor(4/eps^2) + 1 (so g >= 5). Let H be a finite n-uniform hypergraph with chromatic number > q and without Berge cycles of length <= g. Identify its vertex set with {1, ..., m}.

**Incidence graph.** For a set F of edges, let I(F) be the bipartite graph with vertex classes {1..m} and F, where j is joined to E if j in E. A cycle in I(F) has the form x_1, E_1, x_2, E_2, ..., x_k, E_k, x_1 with k >= 2, distinct x_i and distinct E_i, x_i, x_{i+1} in E_i and x_k, x_1 in E_k. This is exactly a Berge cycle of length k, and k <= |F|. Hence, if |F| <= g, then I(F) is a forest.

**Step 1 (few heavy edges).** Fix a in S_+. Call an edge E heavy if sum_{j in E} a_j > eps sqrt(n). Let F be a set of heavy edges whose incidence graph is a forest. In each component of I(F) that contains an edge, choose a root edge and run breadth first search. For a non-root edge E let p(E) be its parent vertex; for a root edge let p(E) be any vertex of E. If E and E' are different edges of F and E is not deeper than E', then E and E' have at most the vertex p(E') in common: a common vertex x is a neighbour of both E and E'. If x is not p(E'), then x is a child of E', hence E (a neighbour of x different from the parent E' of x) is a child of x and deeper than E', a contradiction. (Edges in different components are disjoint.) So the sets E \ {p(E)}, E in F, are pairwise disjoint. For a heavy edge E and p in E, by Cauchy-Schwarz and eps sqrt(n) >= 2,

sum_{j in E, j != p} a_j^2 >= (sum_{j in E, j != p} a_j)^2 / (n-1) >= (eps sqrt(n) - 1)^2 / n >= (eps sqrt(n)/2)^2 / n = eps^2/4.

Summing over F: |F| eps^2/4 <= |a|_2^2 = 1, so |F| <= 4/eps^2 < g. If there were more than 4/eps^2 heavy edges, a set F of exactly g of them would have a forest as incidence graph (since |F| = g), and we would get g <= 4/eps^2, a contradiction. So there are at most 4/eps^2 < g heavy edges, and the incidence graph of the set of all heavy edges is a forest.

**Step 2 (signs).** Order the heavy edges by breadth first search depth, component by component. By Step 1 each heavy edge E meets the union of the earlier ones in at most the vertex p(E). Go through the edges in this order and give signs to the vertices of E that have no sign yet, one after another: starting from the partial sum s = sigma_{p(E)} a_{p(E)} if p(E) has a sign, and s = 0 otherwise, take the next vertex j, choose sigma_j with sigma_j s <= 0, and replace s by s + sigma_j a_j. Since |s + sigma_j a_j| <= max(|s|, a_j) and all a_j <= 1, we get |sum_{j in E} sigma_j a_j| <= 1 <= eps sqrt(n) for every heavy edge E. Vertices in no heavy edge get the sign +1. Call the resulting sign vector sigma(a). For every edge E of H:

|sum_{j in E} sigma(a)_j a_j| <= eps sqrt(n).    (1)

(For a non-heavy edge this is trivial, since the left side is at most sum_{j in E} a_j.)

**Step 3 (the body).** Let K be the closed convex hull of {+-sigma(a) a : a in S_+}. It is a compact convex symmetric subset of B_2^m. For b in S_+ the vector v = sigma(b) b lies in K, and sum_j b_j |v_j| = 1; since K is contained in B_2^m, max_{v in K} sum_j b_j |v_j| <= 1. So d(K) = 1. For a in S_+, v = sigma(a) a in K satisfies |v| = a, so lambda_a(K) <= 1; together with L(K) >= 1 this gives L(K) = 1. By (1), h_K(1_E) = sup_{a in S_+} |<1_E, sigma(a) a>| <= eps sqrt(n) = eps |1_E|_2 for every edge E.

**Step 4 (sign vectors).** Let tau^1, ..., tau^N be sign vectors. Colour the vertex j with (tau^1_j, ..., tau^N_j) in {-1,1}^N, a set of q = 2^N colours. Since the chromatic number is > q, some edge E is monochromatic: there are signs s_1, ..., s_N with tau^i_j = s_i for j in E. Let b = 1_E. Then tau^i b = s_i 1_E and, by symmetry of K, h_K(tau^i b) = h_K(1_E) <= eps |b|_2 for all i. This proves Theorem 2. QED

Remark (check of non-triviality). In this example the supremum over sign vectors in the formula for d(K) cannot be replaced by a maximum over a bounded number of fixed sign vectors, even for bodies with d(K) = L(K) = 1.

## 2. Proposition 3

Let N, c, K, Lambda be as in the statement. Since h_K = N <= |.|_2, K is contained in B_2^m.

**Step 1 (choice of a).** Let a^0 >= 0 with |a^0|_2 = 1 and lambda_{a^0}(K) > Lambda. For delta > 0 let a = (a^0 + delta 1)/|a^0 + delta 1|_2. If v in lambda K has |v| >= a^0 + delta 1, then |v| >= a^0; and lambda_{tx}(K) = t lambda_x(K) for t > 0. So lambda_a(K) >= lambda_{a^0}(K)/|a^0 + delta 1|_2 > Lambda for small delta. Fix such an a. Then a_j > 0 for all j and |a|_2 = 1.

**Step 2 (duality).** Let sigma be a sign vector. No v in Lambda K satisfies sigma v >= a, so the compact convex set Lambda K and the closed convex set {sigma(a + u) : u >= 0} are disjoint. By strict separation there is y with max_{v in Lambda K} <y, v> < inf_{u >= 0} <y, sigma(a+u)>. The infimum is finite only if b := sigma y >= 0, and then it equals <a, b>. The maximum is Lambda h_K(y) = Lambda N(sigma b). So Lambda N(sigma b) < <a, b>; in particular <a, b> > 0. Normalize b so that <a, b> = 1. For every sign vector sigma we fix such a vector b = b^sigma >= 0:

<a, b^sigma> = 1,  N(sigma b^sigma) < 1/Lambda.    (2)

Put S(sigma) = sum_j b^sigma_j / a_j, which is finite and positive. The numbers pi_j(sigma) = b^sigma_j/(a_j S(sigma)) are nonnegative with sum 1, and

sum_j pi_j(sigma) a_j^2 = <a, b^sigma>/S(sigma) = 1/S(sigma) <= max_j a_j^2 <= 1.    (3)

**Step 3 (the walk).** Let sigma^0 = (1, ..., 1). Given sigma^k = sigma, choose a coordinate j with probability pi_j(sigma) and let sigma^{k+1} be sigma with the sign of the j-th coordinate changed. Let F_k be generated by the first k choices, and Z_k = sigma^k a. Then Z_{k+1} - Z_k = -2 sigma^k_j a_j e_j for the chosen j, which changes exactly one coordinate because a_j > 0, and

E[Z_{k+1} - Z_k | F_k] = -2 sum_j pi_j sigma_j a_j e_j = -(2/S(sigma)) sigma b^sigma,  sigma = sigma^k.    (4)

Let nu = min{k : sum_{i<k} 1/S(sigma^i) >= Lambda}. There are finitely many sign vectors, so 1/S(sigma) >= s_0 > 0 for all sigma, and nu <= Lambda/s_0 + 1 is bounded. The event {nu <= k} depends only on sigma^0, ..., sigma^{k-1}, so nu is a stopping time and {nu > k} is in F_{k-1} for k >= 1. The walk up to the bound of nu lives on a finite probability space. By (3),

Lambda <= sum_{i<nu} 1/S(sigma^i) < Lambda + 1.    (5)

Let D_0 = 0 and D_{k+1} - D_k = E[Z_{min(k+1,nu)} - Z_{min(k,nu)} | F_k] = 1_{nu > k} E[Z_{k+1} - Z_k | F_k]. Then D_{k+1} is F_k-measurable (D is predictable), and W_k = Z_{min(k,nu)} - D_k is a martingale. By (2) and (4), N(D_{k+1} - D_k) <= 2/(Lambda S(sigma^k)) for k < nu, and D_{k+1} = D_k for k >= nu. By (5) and Lambda >= 2/c,

N(D_k) <= (2/Lambda) sum_{i<nu} 1/S(sigma^i) <= (2/Lambda)(Lambda + 1) = 2 + 2/Lambda <= 2 + c <= 3.

Since N(Z_k) <= |Z_k|_2 = |a|_2 = 1, we get N(W_k) <= 4 for all k.

**Step 4 (quadratic variation).** For k < nu let x = N(Z_{k+1} - Z_k) = 2 a_j N(e_j) >= 2 c a_j and r = N(D_{k+1} - D_k) <= 2/(Lambda S), S = S(sigma^k). Then N(W_{k+1} - W_k) >= max(x - r, 0), and max(x-r,0)^2 >= x^2/2 - r^2 (because (x-r)^2 - x^2/2 + r^2 = (x/sqrt2 - sqrt2 r)^2 >= 0 if x >= r, and x^2/2 - r^2 <= 0 if x < r). Hence, by (3), 1/S <= 1 and 4/Lambda^2 <= c^2,

E[N(W_{k+1} - W_k)^2 | F_k] >= 2 c^2 sum_j pi_j a_j^2 - 4/(Lambda S)^2 = 2c^2/S - 4/(Lambda^2 S^2) >= (2c^2 - 4/Lambda^2)/S >= c^2/S.

Summing over k < nu and using (5), sum_k E N(W_{k+1} - W_k)^2 >= c^2 E sum_{k<nu} 1/S(sigma^k) >= c^2 Lambda. This proves the first part.

**Step 5 (cotype).** Let N have martingale cotype 2 with constant M >= 1. If 2/c <= Lambda < L(K), then c^2 Lambda <= M^2 sup_k E N(W_k)^2 <= 16 M^2. If L(K) > 16 M^2/c^2, choose Lambda with 16 M^2/c^2 < Lambda < L(K); since 16 M^2/c^2 >= 16/c^2 >= 2/c, this Lambda is admissible and c^2 Lambda > 16 M^2, a contradiction. So L(K) <= 16 M^2/c^2. QED

Remark 1. The factor N(Z_k) <= 1 uses only N <= |.|_2; the bound N(e_j) >= c is used only for the lower bound of the increments. The proof does not use d(K).

Remark 2 (a consequence, not part of the statement). Let Z be a Banach space with martingale cotype 2 with constant M, that is, by a theorem of Pisier, a space with an equivalent norm whose modulus of convexity is of power type 2. Let z_1, z_2, ... be unit vectors in Z with |sum x_i z_i|_Z <= A |x|_2 for finitely supported x. Then for every square-summable w there is phi in Z* with |phi(z_i)| > w_i for all i. Sketch: for finitely many z_i, apply Proposition 3 to N_delta(x) = (|sum x_i z_i|_Z^2/A^2 + delta^2 |x|_2^2)^{1/2} (1 + delta^2)^{-1/2}, which has martingale cotype 2 with the same constant M (>= 1), because E|U_k|^2 is nondecreasing for a martingale U; let delta -> 0 with weak* compactness of the ball of Z*, then use weak* compactness once more for infinitely many i, and apply the result to a larger, strictly positive square-summable sequence to get strict inequalities. This is the property in the question of Ball recalled in the introduction of `paper/large-spaces`, for this class of spaces. It says nothing about L^1, which has cotype 2 but not martingale cotype 2.

## 3. Theorem 1, complete proof

Throughout d(K) >= 1 - eps with 0 < eps <= c_0, where c_0 > 0 is a small absolute constant. K is convex and symmetric, so lambda K + mu K = (lambda + mu) K for lambda, mu >= 0.

**Lemma 1.** For every g >= 0 in R^m there is w in |g|_2 K with | |w| - g |_2^2 <= 2 eps |g|_2^2.

Proof. Let g != 0 and b = g/|g|_2. Take v in K with sum_j b_j |v_j| >= d(K) >= 1 - eps. As |v|_2 <= 1, | |v| - b |_2^2 = |v|_2^2 + 1 - 2 sum_j b_j |v_j| <= 2 eps. Put w = |g|_2 v. QED

### 3.1. The potential

Let 0 <= t < T <= 1 and D = T - t. For real x put Q(x) = (max(T - |x|, 0)/D)^2 and f(x) = min(1, Q(x)). Then 0 <= f <= 1, f(x) = 1 if |x| <= t, f(x) = 0 if |x| >= T, and

f(x+h) + f(x-h) <= 2 f(x) + 2 h^2/D^2 for all real x, h.    (1)

Proof of (1). The function G(x) = Q(x) - x^2/D^2 equals (T^2 - 2T|x|)/D^2 for |x| <= T and -x^2/D^2 for |x| >= T. It is continuous, and its slope is 2T/D^2 on (-T, 0), -2T/D^2 on (0, T), and -2x/D^2 for |x| > T, which is <= -2T/D^2 for x > T and >= 2T/D^2 for x < -T. So the slope is nonincreasing, G is concave, and G(x+h) + G(x-h) <= 2 G(x), that is, Q(x+h) + Q(x-h) <= 2Q(x) + 2h^2/D^2. Hence f(x+h) + f(x-h) <= min(2, Q(x+h) + Q(x-h)) <= min(2, 2Q(x) + 2h^2/D^2) <= 2 f(x) + 2 h^2/D^2. QED

Fix a vector a with a_j > 0 for all j and |a|_2 = 1. For v in R^m and s > 0 let

M_s(v) = sum of a_j^2 over all j with |v_j| < s a_j,   Phi(v) = sum_j a_j^2 f(v_j/a_j).

By the properties of f, M_t(v) <= Phi(v) <= M_T(v) (the terms with |v_j| >= T a_j vanish, those with |v_j| < t a_j equal a_j^2).

### 3.2. One step

**Lemma 2.** Suppose T - t = D >= 9 sqrt(eps). Let v in lambda K and m = M_t(v). There is v' in (lambda + 3 sqrt(m)) K with Phi(v') <= Phi(v) - m/2.

Proof. Let S = {j : |v_j| < t a_j}, so m = sum_{j in S} a_j^2, and apply Lemma 1 to g = 3 a 1_S: there is w in 3 sqrt(m) K with sum_j (|w_j| - g_j)^2 <= 18 eps m. We take v' = v + sw with a sign s to be chosen.
- If j in S and |w_j| >= 2 a_j, then |v_j + s w_j| >= 2a_j - t a_j >= a_j >= T a_j, so f((v_j + s w_j)/a_j) = 0 for both signs.
- If j in S and |w_j| < 2 a_j, then g_j - |w_j| > a_j; the sum of a_j^2 over these j is at most 18 eps m, and f <= 1.
- If j is not in S, then g_j = 0, so sum_{j not in S} w_j^2 <= 18 eps m. By (1) with x = v_j/a_j and h = w_j/a_j, the average over s = 1, -1 of sum_{j not in S} a_j^2 f((v_j + s w_j)/a_j) is at most sum_{j not in S} a_j^2 f(v_j/a_j) + 18 eps m/D^2.
Choose s so that the last sum is at most its average. Since f(v_j/a_j) = 1 for j in S, Phi(v) = m + sum_{j not in S} a_j^2 f(v_j/a_j), and hence, using D <= 1 and D^2 >= 81 eps,

Phi(v') <= Phi(v) - m + 18 eps m + 18 eps m/D^2 <= Phi(v) - m + 36 eps m/D^2 <= Phi(v) - m/2. QED

### 3.3. One stage

**Lemma 3.** Suppose 0 <= t < T <= 1 and T - t >= 9 sqrt(eps). Let v in lambda K and M_T(v) <= M with 0 < M <= 1. There is v' in (lambda + 6 M^{1/4}) K with M_t(v') <= M^{3/2}.

Proof. Put v_0 = v. As long as m_k := M_t(v_k) > M^{3/2}, let v_{k+1} be given by Lemma 2 for v_k. Since Phi(v_0) <= M_T(v) <= M, Phi >= 0 and Phi drops by at least m_k/2 in each step, the sum of the m_k over all steps is at most 2M. Each m_k is > M^{3/2}, so the number R of steps is less than 2 M^{-1/2}, in particular finite. By Cauchy-Schwarz the total cost is

sum_k 3 sqrt(m_k) <= 3 (R sum_k m_k)^{1/2} <= 3 (2 M^{-1/2} * 2M)^{1/2} = 6 M^{1/4}.

When the procedure stops, M_t(v_R) <= M^{3/2}. QED

### 3.4. Truncation, start and end

Let a in S_+ and 0 < eta <= 1. Put a'_j = max(a_j, eta/sqrt(m)) and â = a'/|a'|_2. Then |a'|_2^2 <= 1 + eta^2, and every coordinate satisfies â_j^2 >= eta^2/(m(1 + eta^2)) >= eta^2/(2m). Since a <= a' = |a'|_2 â, and lambda_x(K) is monotone in x and positively homogeneous,

lambda_a(K) <= (1 + eta^2)^{1/2} lambda_â(K).    (2)

From now on M_s is defined with â in place of a. If v in lambda K, 0 < T <= 1 and M_T(v) < eta^2/(2m), then no j satisfies |v_j| < T â_j (such a j alone would contribute â_j^2 >= eta^2/(2m)). So |v| >= T â and

lambda_â(K) <= lambda/T.    (3)

By Lemma 1 with g = â there is v_0 in K with | |v_0| - â |_2^2 <= 2 eps. If |v_{0,j}| < T â_j, then â_j - |v_{0,j}| > (1 - T) â_j; hence

M_T(v_0) <= 2 eps/(1 - T)^2 for 0 < T < 1.    (4)

### 3.5. Proof of (b)

Let ln(em) <= exp(c_0 eps^{-1/4}). Put delta = eps^{1/8}, eta = delta, D = 9 sqrt(eps), I = floor(delta/D), T_i = 1 - delta - iD for 0 <= i <= I, M_0 = 2 eps/delta^2 = 2 eps^{3/4} and M_i = M_0^{(3/2)^i}. For small c_0 we have T_I >= 1 - 2 delta >= 1/2, I >= eps^{-3/8}/18, M_0 <= 2^{-8} and ln(1/M_0) >= (1/2) ln(1/eps) >= 2.

By (4), M_{T_0}(v_0) <= M_0. Apply Lemma 3 successively with (T, t) = (T_i, T_{i+1}) and M = M_i, i = 0, ..., I-1. We get v_I in lambda_I K with M_{T_I}(v_I) <= M_I and lambda_I <= 1 + 6 sum_{i<I} M_i^{1/4}. Since (3/2)^i >= 1 + i/2, M_i^{1/4} <= M_0^{1/4} M_0^{i/8} <= 2^{-i} M_0^{1/4}, so lambda_I <= 1 + 12 M_0^{1/4} <= 1 + 15 eps^{3/16}.

Next, (3/2)^I >= exp(ln(3/2) eps^{-3/8}/18) >= exp(eps^{-3/8}/50) >= exp(c_0 eps^{-1/4}) >= ln(em) > ln(2m), if c_0 <= 1/50. Therefore

ln(1/M_I) = (3/2)^I ln(1/M_0) >= (3/2)^I (1/2) ln(1/eps) >= (1/4) ln(1/eps) + (3/2)^I > (1/4) ln(1/eps) + ln(2m) = ln(2m/eta^2),

where we used (3/2)^I (1/4) ln(1/eps) >= (1/4) ln(1/eps) and (1/4) ln(1/eps) >= 1. So M_I < eta^2/(2m), and (2) and (3) give

lambda_a(K) <= (1 + eps^{1/4})^{1/2} (1 + 15 eps^{3/16})/(1 - 2 eps^{1/8}) <= 1 + C eps^{1/8}.

Since a in S_+ was arbitrary, L(K) <= 1 + C eps^{1/8}. QED

### 3.6. Proof of (a)

Take eta = 1. By (2), lambda_a(K) <= sqrt(2) lambda_â(K), and all â_j^2 >= 1/(2m).

*First phase.* Let D = 9 sqrt(eps), T_i = 3/4 - iD for 0 <= i <= I with I = floor(1/(36 sqrt(eps))) >= 1/(72 sqrt(eps)), so T_I >= 1/2; M_0 = 32 eps <= 2^{-8}, M_i = M_0^{(3/2)^i}. By (4), M_{3/4}(v_0) <= 32 eps = M_0. As in 3.5, Lemma 3 gives v_I in 4K (because 1 + 12 M_0^{1/4} <= 4) with M_{1/2}(v_I) <= M_{T_I}(v_I) <= M_I = e^{-theta}, where

theta = (3/2)^I ln(1/M_0) >= (3/2)^{1/(72 sqrt(eps))} = exp(c_3/sqrt(eps)),  c_3 = ln(3/2)/72.

*Second phase (doubling).* Let N_i = exp(-theta (3/2)^i). Put x_0 = 2 v_I in 8K; then M_1(x_0) = M_{1/2}(v_I) <= N_0. Suppose x_i in lambda_i K and M_1(x_i) <= N_i. Lemma 3 with T = 1, t = 1/2 (here D = 1/2 >= 9 sqrt(eps)) gives y in (lambda_i + 6 N_i^{1/4}) K with M_{1/2}(y) <= N_i^{3/2} = N_{i+1}. Put x_{i+1} = 2y; then M_1(x_{i+1}) = M_{1/2}(y) <= N_{i+1} and lambda_{i+1} <= 2 lambda_i + 12 N_i^{1/4} <= 2 lambda_i + 12. Hence lambda_J <= 2^J (8 + 12) = 20 * 2^J.

Let J >= 0 be the least integer with theta (3/2)^J > ln(2m). Then N_J < 1/(2m), so by (3) with T = 1, lambda_â(K) <= lambda_J <= 20 * 2^J. If J = 0, this is at most 20. If J >= 1, then theta (3/2)^{J-1} <= ln(2m), and since 2 = (3/2)^kappa with kappa = ln 2/ln(3/2),

2^J = 2 ((3/2)^{J-1})^kappa <= 2 (ln(2m)/theta)^kappa <= 2 (ln(em) exp(-c_3/sqrt(eps)))^kappa.

Altogether lambda_a(K) <= 40 sqrt(2) (1 + (ln(em) exp(-c_3/sqrt(eps)))^kappa) for every a in S_+. Since c_3 may be replaced by any smaller positive number, this is (a) with c_0 <= c_3. QED

### 3.7. Remarks

- (Improvement of (b).) In 3.5 the choice delta = eps^{1/6} gives M_0 = 2 eps^{2/3}, at least eps^{-1/3}/18 stages, and the loss 1 + C(delta + M_0^{1/4} + eps^{1/3}). So, for eps <= c_0, L(K) <= 1 + C eps^{1/6} already if ln(em) <= exp(c_0 eps^{-1/3}); both exponents are better than in the statement. More generally, for 0 < gamma < 1, Lemma 3 holds with M^{1+gamma} in place of M^{3/2} and cost 6 M^{(1-gamma)/2} (fewer than 2 M^{-gamma} steps), and delta = eps^{1/4} gives L(K) <= 1 + C_gamma eps^{(1-gamma)/4} if ln(em) <= exp(c_gamma eps^{-1/4}) and eps <= c_gamma.
- (Where the exponent kappa comes from.) In the second phase each doubling of the vector, that is, a factor 2 in the norm, raises the logarithm of the reciprocal of the uncovered mass by the factor 3/2.
- (Where exp(-c/sqrt(eps)) comes from.) The gap between the two thresholds may be as small as 9 sqrt(eps), so about 1/sqrt(eps) stages fit between 3/4 and 1/2, each raising ln(1/uncovered mass) by the factor 3/2.
- (What is used.) Besides the convexity and symmetry of K, only Lemma 1 is used, that is, that every b in S_+ is within sqrt(2 eps) (in l_2) of a vector |v| with v in K. The bound K in B_2^m enters only through Lemma 1.

## 4. Theorem 1: the partial result of level 1

This section is kept as the record of level 1; it is not needed for Section 3. Throughout, d(K) >= 1 - eps, and mass(B) = sum_{j in B} a_j^2 for a set B of coordinates. Lemma 1 below is the same as Lemma 1 in Section 3.

**Lemma 1 (almost exact values).** For every g >= 0 in R^m there is w in |g|_2 K with | |w| - g |_2^2 <= 2 eps |g|_2^2.

Proof. Let g != 0 and b = g/|g|_2. Take v in K with <b, |v|> = max_{v' in K} sum_j b_j |v'_j| >= d(K) >= 1 - eps. Since |v|_2 <= 1, | |v| - b |_2^2 = |v|_2^2 + 1 - 2 <b, |v|> <= 2 eps. Put w = |g|_2 v. QED

**Lemma 2 (reduction of the uncovered mass).** Let a in S_+, 0 < rho <= 1/8, q = 33 eps/rho^2 <= 1/4, and let R >= 0 be an integer. There are lambda <= 1 + 8 sqrt(q) and u in lambda K such that the set B = {j : |u_j| < (1 - (R+1) rho) a_j} satisfies mass(B) <= q^{R+1}.

Proof. Let u_0 be the vector w of Lemma 1 for g = a, so u_0 in K. For k >= 0 let B_k = {j : |u_{k,j}| < (1 - (k+1) rho) a_j} and mu_k = mass(B_k). On B_0 we have | |u_{0,j}| - a_j | > rho a_j, so mu_0 <= 2 eps/rho^2 <= q. Given u_k, let w be the vector of Lemma 1 for g = 4 a 1_{B_k}; then w in 4 sqrt(mu_k) K and sum_j (|w_j| - g_j)^2 <= 32 eps mu_k. Put u_{k+1} = u_k + w. Let j in B_{k+1}.
- If j in B_k, then |u_{k,j}| < a_j. If |w_j| >= 3 a_j, then |u_{k+1,j}| >= 2 a_j, which is impossible for j in B_{k+1}. So | |w_j| - 4 a_j | > a_j; such j have mass at most 32 eps mu_k.
- If j is not in B_k, then |u_{k,j}| >= (1 - (k+1) rho) a_j, so |w_j| > rho a_j, while g_j = 0. Such j have mass at most 32 eps mu_k/rho^2.
Since rho <= 1/8, mu_{k+1} <= 32 eps mu_k (1 + 1/rho^2) <= 33 eps mu_k/rho^2 = q mu_k. Hence mu_k <= q^{k+1} for all k. The vector u = u_R lies in lambda K with lambda <= 1 + 4 sum_{k>=0} q^{(k+1)/2} = 1 + 4 sqrt(q)/(1 - sqrt(q)) <= 1 + 8 sqrt(q), and B = B_R. QED

**Proposition 1 (Theorem 1 in the range ln(em/eps) <= c/sqrt(eps)).** There are absolute constants c_1 > 0 and C_1 such that, if d(K) >= 1 - eps, 0 < eps <= c_1 and x := sqrt(eps) ln(em/eps) <= c_1, then L(K) <= 1 + C_1 x^{1/2}.

Proof. Let a in S_+ and eta = eps^{1/4}. Put a'_j = max(a_j, eta/sqrt(m)); then |a'|_2^2 <= 1 + eta^2. Let a'' = a'/|a'|_2; its coordinates are at least alpha := eta/sqrt(2m). Let A = x^{-1/2} and rho = A sqrt(eps). If c_1 is small, then A >= 12, so q = 33/A^2 <= 1/4 and ln(1/q) >= 1; also rho <= 1/8. Apply Lemma 2 to a'' with R + 1 = floor(ln(1/alpha^2)) + 1. Then mass(B) <= q^{R+1} < alpha^2, and since every coordinate of a'' has a''_j^2 >= alpha^2, B is empty. So |u| >= (1 - (R+1) rho) a''. Here (R+1) rho <= (ln(2m/eta^2) + 1) A sqrt(eps) <= 2 A sqrt(eps) ln(em/eps) = 2 x^{1/2} for small c_1, since ln(2m/eta^2) = ln(2m) + (1/2) ln(1/eps). Hence u/(1 - 2 x^{1/2}) dominates a'' and |a'|_2 u/(1 - 2 x^{1/2}) dominates a' >= a. The cost is at most (1 + eps^{1/2})(1 + 8 sqrt(33) x^{1/2})/(1 - 2 x^{1/2}) <= 1 + C_1 x^{1/2}. QED

Consequences. (i) Theorem 1 (a) holds if ln(em/eps) <= c/sqrt(eps). (ii) Theorem 1 (b) holds if ln(em) <= c eps^{-1/4}, because then x <= C eps^{1/4}. The full range of (b), ln(em) <= exp(c_0 eps^{-1/4}), and (a) for larger m are not proved at this point.

**What was missing at the end of level 1.** (This records my expectation at that time; Section 3 uses a different and simpler mechanism, with no completion step.) In the scheme of Lemma 2 every correction erodes all covered coordinates, and with constant total erosion only about 1/sqrt(eps) corrections are possible, so the uncovered mass can be brought down to exp(-c/sqrt(eps)) but not further. To reach (a) and (b) one needs, on top of this, a completion step: a vector y in C (ln(em))^kappa sqrt(mu) K that covers a set of mass mu completely, without destroying the coordinates that are already covered. With such a step, (a) and (b) would follow from Lemma 2 (with rho of order sqrt(eps) for (a) and rho = C eps^{3/8} for (b)); the exponents in the statement match exactly this combination.

## 5. Literature (searched after the proofs were written, 22 December 2026, about 08:35 PT)

Web searches for lower bounds of all coordinates of vectors in a convex body, for the duality condition sum b_j |v_j| >= c |b|_2, for Nazarov's coefficient problem and for Ball's cotype-2 question returned:
- F. L. Nazarov, The Bang solution of the coefficient problem, St. Petersburg Math. J. 9 (1998), 407-419 (Algebra i Analiz 9 (1997), 272-287). It is the source of the duality question. Its main theorem covers L^p, and in particular ellipsoids; it has no result of the type of Theorem 1 for general bodies.
- F. Lust-Piquard, On the coefficient problem: a version of the Kahane-Katznelson-de Leeuw theorem for spaces of matrices, J. Funct. Anal. (1997), doi 10.1006/jfan.1997.3111: noncommutative versions of the coefficient theorem.
- K. Ball's plank theorems (Invent. Math. 104 (1991); the complex plank problem), and the survey "Plank theorems and their applications", arXiv:2203.05540. In the survey I found no statement of the finite-dimensional duality question and no quantitative result for d(K) near 1.
- arXiv:2605.06025 (May 2026), on Fourier coefficients with sparse spectrum: its Conjecture 5.2 is about lacunary blocks and is a different question.
- A question of 2010 on a public mathematics question site (no. 22587) about functionals on cotype-2 spaces: it concerns a different inequality, and the answers give counterexamples.
I found none of Theorem 1, Theorem 2, Proposition 3, or the consequence in Remark 2 of Section 2 in these sources. No page from an older copy of this repository was opened, and none appeared in the results.
