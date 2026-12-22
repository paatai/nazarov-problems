Curated by Paata Ivanisvili

# Blind reconstruction A (target large-spaces-4)

Statement file: `blind_statements_A.md`, md5 fa5198a1fb6fbd04469213bab49484fd. Read so far: the statement file, the rules, and `paper/large-spaces/main.tex` (definitions, its formula (elementary) and Theorem fdclasses). No other file of this folder, no git history.

Version 1 (22 December 2026, about 07:55 PT). Level 1.

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 (a) | open (in progress) | Section 3 |
| Theorem 1 (b) | open (in progress) | Section 3 |
| Theorem 2 | VALID, complete proof | Section 1 |
| Proposition 3 | VALID, complete proof | Section 2 |

Notation: |x| is the vector of absolute values, |x|_2 the Euclidean norm, S_+ = {a in R^m : a >= 0, |a|_2 = 1}, lambda_a(K) the least lambda >= 0 such that some v in lambda K has |v| >= a (coordinatewise). So L(K) = max over a in S_+ of lambda_a(K). For b >= 0, max over v in K of sum_j b_j |v_j| = max over sign vectors tau of h_K(tau b), because sum_j b_j |v_j| = max_tau <tau b, v>.

## 1. Theorem 2

Let eps in (0,1), N >= 1. Put q = 2^N, choose an integer n >= 4/eps^2, and put g = floor(4/eps^2) + 1 (so g >= 5). Let H be a finite n-uniform hypergraph with chromatic number > q and without Berge cycles of length <= g. Identify its vertex set with {1, ..., m}.

**Incidence graph.** For a set F of edges, let I(F) be the bipartite graph with vertex classes {1..m} and F, where j is joined to E if j in E. A cycle in I(F) has the form x_1, E_1, x_2, E_2, ..., x_k, E_k, x_1 with k >= 2, distinct x_i and distinct E_i, x_i, x_{i+1} in E_i and x_k, x_1 in E_k. This is exactly a Berge cycle of length k, and k <= |F|. Hence, if |F| <= g, then I(F) is a forest.

**Step 1 (few heavy edges).** Fix a in S_+. Call an edge E heavy if sum_{j in E} a_j > eps sqrt(n). Let F be a set of heavy edges whose incidence graph is a forest. In each component of I(F) that contains an edge, choose a root edge and run breadth first search. For a non-root edge E let p(E) be its parent vertex; for a root edge let p(E) be any vertex of E. If E and E' are different edges of F and E is not deeper than E', then E and E' have at most the vertex p(E') in common: a common vertex x is a neighbour of both E and E'. If x is not p(E'), then x is a child of E', hence E (a neighbour of x different from the parent E' of x) is a child of x and deeper than E', a contradiction. (Edges in different components are disjoint.) So the sets E \ {p(E)}, E in F, are pairwise disjoint. For a heavy edge E and p in E, by Cauchy-Schwarz and eps sqrt(n) >= 2,

sum_{j in E, j != p} a_j^2 >= (sum_{j in E, j != p} a_j)^2 / (n-1) >= (eps sqrt(n) - 1)^2 / n >= (eps sqrt(n)/2)^2 / n = eps^2/4.

Summing over F: |F| eps^2/4 <= |a|_2^2 = 1, so |F| <= 4/eps^2 < g. If there were more than 4/eps^2 heavy edges, a set F of exactly g heavy edges would have a forest as incidence graph (since g <= g), and we would get g <= 4/eps^2, a contradiction. So there are at most 4/eps^2 < g heavy edges, and the incidence graph of the set of all heavy edges is a forest.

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

Remark. The factor N(Z_k) <= 1 uses only N <= |.|_2; the bound N(e_j) >= c is used only for the lower bound of the increments. The proof does not use d(K).

## 3. Theorem 1 (in progress)

Working notes will be added here. First observations:

- d(K) >= 1 - eps means: for every b in S_+ there is v in K with sum_j b_j |v_j| >= 1 - eps, and then | |v| - b |_2^2 <= 2 eps, because |v|_2 <= 1. So every b in S_+ is attained by a vector of absolute values from K up to an l_2 error sqrt(2 eps).
- The exponents suggest a two-stage scheme: a crude bound of the form L(K) <= C (ln(em))^kappa for d(K) >= 1 - c_0, and a reduction, using the l_2 approximation, that brings the a-mass of the uncovered coordinates down to about exp(-c/sqrt(eps)) at bounded cost (a), or down to exp(-c eps^{-1/4}) at cost 1 + O(eps^{1/8}) (b), after which the crude bound is applied to the rest.
