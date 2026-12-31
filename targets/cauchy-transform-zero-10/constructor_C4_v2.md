Curated by Paata Ivanisvili

# N054, point charges only: no Borel condition on the positions (Theorem C4)

Constructor B, target cauchy-transform-zero-10, 30 December 2026. *Status: version 2. Version 1 (constructor_C4_point_charges.md, md5 337037921e0294d7529595b49df0ad58) has a hostile audit (VALID; one remark changed) and a blind reconstruction of level 1; tested numerically (code/test_point_charges.py, code/test_C4_constants.py). The text does not use any other text of the project.*

# 0. Statement
A sequence X = (x_1,x_2,...) of pairwise different points of C is called *an equilibrium set* if there are m_j in C, all different from 0, sum|m_j| < oo, with
 (0.1) lim_{r -> 0} sum_{l : |x_l-x_j| > r} m_l/(x_j-x_l) = 0 for every j.
So X is an equilibrium set if and only if its points are exactly the atoms of a purely atomic measure nu with C(nu) = 0 |nu|-a.e. Let EQ in C^N be the set of all these sequences. (For finitely many points the question is linear algebra: the matrix (1/(x_j-x_l)), with 0 on the diagonal, must have a vector without zero entries in its kernel.)
**Theorem C4.** *EQ is a complete analytic set. In particular EQ is not a Borel set: no Borel condition on a countable set of points decides whether these points can carry charges, all different from 0 and with a finite total variation, that are in equilibrium. The same is true if only bounded sequences of real isolated points and real charges are considered.*
More exactly: let Tr be the space of the trees (sets T of finite sequences in N = {1,2,...} that contain the empty sequence o and with every sequence its initial segments). We construct for every T a set X_T in [0,2], all of whose points are isolated, such that
 (i) *if T has an infinite branch, then there are real numbers m_x, x in X_T, all different from 0, sum|m_x| < oo, with sum_{y not x}m_y/(x-y) = 0 for all x in X_T;*
 (ii) *if T has no infinite branch, then m = 0 is the only m in l^1(X_T) with sum_{y not x}m_y/(x-y) = 0 for all x in X_T.*
(For isolated points these sums converge absolutely, and (0.1) is the same equation.)
*Idea (Hilbert's hotel).* Every node v of T has two points a_v, z_v, very close to each other. Such a pair is rigid: the equations at the two points determine both charges from the field of the other charges. So if T has no infinite branch, everything is determined, and m = 0. If v_0, v_1, v_2, ... is an infinite branch, we form new pairs {z_{v_0},a_{v_1}}, {z_{v_1},a_{v_2}}, ...; then the point a_{v_0} is left alone, and its charge is free.

# 1. The points
Let u_1 = o, u_2, u_3, ... be an enumeration of all finite sequences ("nodes") in which every node comes after its parent and after its elder siblings (v^k' is elder than v^k if k' < k). eps_u = kap 2^{-i} for u = u_i, kap = 1/1000. So the sum of eps_c over all children, or over all proper descendants, of v is <= eps_v. Let a_o = 0, d_o = 1. In the order of the enumeration we define for all nodes c and v
 mu_c = min{R_u : u before c},  rho_c = eps_c mu_c^2,  d_c = eps_c rho_c^2 (c not o);  R_v = eps_v d_v^2;
 z_v = a_v+d_v,  w_v = z_v+R_v,  a_c = w_v+rho_c if c is a child of v.
P_v is the set of all points a_u, z_u with u = v or u a descendant of v. For a tree T let X_T = {a_v, z_v : v in T}. From rho_c <= eps_c R_u^2 for all u before c, d_c <= eps_c rho_c^2, R_v <= eps_v d_v^2 we get (c, c' children of v, c not c'):
 (1.1) P_v is in [a_v,a_v+2d_v]; x-a_v >= d_v for x in P_v, x not a_v; R_v <= x-z_v for x in P_c;
 (1.2) |x-y| >= max(rho_c,rho_{c'})/2 for x in P_c, y in P_{c'};  max/2 <= |a_c-a_{c'}| = |rho_c-rho_{c'}| <= max.
The points of X_T are isolated: they accumulate only at points w_v and at limits of branches.

# 2. No infinite branch
**Lemma 1.** *Let T have no infinite branch, v in T, X_v = P_v n X_T, E : X_v -> C, |E| <= e, m in l^1(X_v) and*
 (2.1) E(x)+sum_{y in X_v, y not x} m_y/(x-y) = 0 for all x in X_v.
*Then ||m||_1 <= 4d_v e.*
*Proof.* As T has no infinite branch, we may assume that the Lemma is true for all children c of v in T. Let e = 1 (scaling; e = 0 follows from e -> 0). Let alp = |m_{a_v}|/d_v, bet = |m_{z_v}|/d_v, M_c = sum_{y in X_c}|m_y|, M = sum_c M_c. The restriction of m to X_c satisfies (2.1) with the field E_c of E and of all charges outside of X_c, and by (1.1), (1.2) |E_c| <= 1+alp+bet d_v/R_v+2M/rho_c on X_c. So M_c <= 4d_c(1+alp+bet d_v/R_v+2M/rho_c) by the Lemma for c. Since 4d_c <= eps_c R_v^3 and 8d_c <= eps_c rho_c, summation gives M <= kap R_v^2(1+alp+bet)+kap M, so M <= 2kap R_v^2(1+alp+bet). The equation at z_v gives alp <= 1+M/R_v, the equation at a_v gives bet <= 1+M/d_v. So s = 1+alp+bet satisfies s <= 3+4kap s, s <= 3.1, and ||m||_1 <= d_v(alp+bet)+M <= 4d_v. QED
For v = o and E = 0 we get m = 0. This is (ii).

# 3. An infinite branch
Let v_0 = o, v_1, v_2, ... be an infinite branch of T, BR = {v_k}, a_k = a_{v_k} and so on, r_{k+1} = a_{k+1}-z_k = R_k+rho_{k+1}, so R_k <= r_{k+1} <= 2R_k.
**3.1. Pairs, predecessors, sizes.** On X = X_T\{a_0} let x -> x* be the involution with z_k* = a_{k+1}, a_{k+1}* = z_k for k >= 0, a_c* = z_c, z_c* = a_c for c in T\BR. Let del_x = |x-x*|. We define pi(x) in X_T and numbers g(x) > 0: g(a_0) = 1,
 g(a_{k+1}) = g(z_k) = g(a_k)r_{k+1}/d_k,  pi(a_{k+1}) = pi(z_k) = a_k;
 g(a_c) = g(z_c) = d_c E_c for c in T\BR, where
  E_c = g(a_{k+1})/|a_c-a_{k+1}|, pi(a_c) = pi(z_c) = a_{k+1}, if c is a child of v_k;
  E_c = g(z_v)/R_v, pi(a_c) = pi(z_c) = z_v, if c is a child of v in T\BR.
The equation at x*, x in X, is
 (3.1) m_x = (x-x*)[m_{pi(x)}/(x*-pi(x))+sum_{y not x,x*,pi(x)} m_y/(x*-y)].
Let q_x = (x-x*)/(x*-pi(x)). Then |q_x|g(pi(x)) = (1+th_x)g(x) with
 (3.2) |th_x| <= 2eps'_x, where eps'_x = eps_{v_k}+eps_{v_{k+1}} for x = a_{k+1}, z_k, and eps'_x = eps_p for x = a_c, z_c, c in T\BR with the parent p
[th_x = 0 for a_{k+1} and for z_c, c a child of v_k; |th_x| <= r_{k+1}/d_k <= 2R_k/d_k for z_k; |th_x| <= 4d_c/rho_c for the other child case with v_k; |th_x| <= 2rho_c/R_v for the children of v in T\BR]. For every x the sum of eps'_{x'} over x' = x, pi(x), pi(pi(x)), ..., as long as x' is not a_0, is at most 3kap.
**Lemma 2.** *sum_y g(y) <= 2, and for all x in X*
 (3.3) del_x sum_{y in X_T, y not x,x*,pi(x)} g(y)/|x*-y| <= 7eps'_x g(x).
*Proof.* Let e_k = g(a_k)/d_k = g(a_{k+1})/r_{k+1}. Since d_k <= eps_{v_k}R_{k-1}, e_{k-1} = e_k d_k/r_k <= eps_{v_k}e_k.
*Sums.* For a child c of v in T\BR g(z_c) <= eps_c g(z_v); so g(P_c n X_T) <= 3g(z_c) for c in T\BR. If c in T\BR is a child of v_k, let max = max(rho_c,rho_{k+1}); then g(z_c) <= 2d_c g(a_{k+1})/max, so g(P_c n X_T) <= 6eps_c rho_c g(a_{k+1}) <= eps_c g(a_{k+1}). Since g(a_{k+1}) <= 2eps_{v_k}d_k g(a_k), we get g(P_{v_k} n X_T) <= 2g(a_k) and g(P_{v_k} n X_T\{a_k}) <= 4g(a_{k+1}) <= 8eps_{v_k}d_k g(a_k). Below c, c' are always in T\BR, c' not c.
*The field from outside of P_{v_k}.* For x in P_{v_k} let O_k(x) be the sum of g(y)/|x-y| over y in X_T\P_{v_k}. *Then O_k <= 4e_{k-1}, k >= 1; O_0 = 0.* By (1.1), (1.2) O_k <= O_{k-1}+g(a_{k-1})/d_{k-1}+g(z_{k-1})/R_{k-1}+sum_c 12d_c g(a_k)/rho_c^2, c the children of v_{k-1}; the terms are <= 4e_{k-2}, = e_{k-1}, <= 2e_{k-1}, and <= sum_c 24eps_c R_{k-1}e_{k-1} <= kap e_{k-1}.
*x = a_{k+1}, x* = z_k, and x = z_k, x* = a_{k+1}.* Here g(x) = del_x e_k. (1) y outside of P_{v_k}: O_k <= 4e_{k-1} <= 4eps_{v_k}e_k. (2) y in P_c, c a child of v_k: |x*-y| >= max/2 or >= R_k >= max/2, so as before the sum is <= sum_c eps_c e_k. (3) y in P_{v_{k+1}}, y not a_{k+1}: |x*-y| >= R_k >= d_{k+1} or >= d_{k+1}; the sum is <= 4g(a_{k+2})/d_{k+1} <= 8(R_{k+1}/d_{k+1}^2)g(a_{k+1}) <= 8eps_{v_{k+1}}r_{k+1}e_k <= eps_{v_{k+1}}e_k. Together <= 5eps'_x e_k.
*x = a_c or z_c, c a child of v_k.* g(x) = d_c E_c, and E_c >= g(a_{k+1})/max >= (R_k/max)e_k >= e_k/eps_{v_k}. We estimate the sum of g(y)/|x'-y| for all x' in P_c. (1) y outside of P_{v_k}, y = a_k, y = z_k: <= 4e_{k-1}+e_k+2e_k <= 4eps_{v_k}E_c. (2) y in P_{v_{k+1}}, y not a_{k+1}: |x'-y| >= max/2, so <= 16eps_{v_{k+1}}d_{k+1}g(a_{k+1})/max <= eps_{v_k}E_c. (3) y in P_{c'}, c' a child of v_k: <= [6d_{c'}g(a_{k+1})/max(rho_{c'},rho_{k+1})][2/max(rho_c,rho_{c'})] <= 12d_{c'}g(a_{k+1})/(rho_{c'}max) <= eps_{c'}E_c. (4) y in P_c, y not a_c, z_c, now for x' = x*: |x*-y| >= R_c, so <= sum 3g(z_{c''})/R_c = sum 3d_{c''}g(z_c)/R_c^2 <= eps_c E_c, c'' the children of c. Together <= 7eps_{v_k}E_c.
*x = a_c or z_c, c a child of v in T\BR.* g(x) = d_c E_c. (1) y = a_v: g(a_v)/d_v = E_c R_v/d_v <= eps_v E_c. (2) y in P_{c'}, c' a child of v: <= 6g(z_{c'})/rho_{c'} = 6(d_{c'}/rho_{c'})E_c <= eps_{c'}E_c. (3) y in P_c: <= eps_c E_c as above. (4) y outside of P_v: *for all v in T\BR the sum of g(y)/|x'-y| over y in X_T\P_v is <= 3E_v on P_v.* For a child of v_k we have just seen this [y = a_{k+1} contributes at most 2E_v]; for a child v of w in T\BR it is <= E_v (y = z_w) +2eps_w E_v+3E_w by induction, and E_w = g(z_w)/d_w = E_v R_w/d_w <= eps_w E_v. So (4) is <= 3E_v = 3g(z_v)/d_v = 3(R_v/d_v)E_c <= 3eps_v E_c. Together <= 6eps_v E_c. QED
**3.2. The solution.** Let sig(a_0) = 1, sig(x) = sign(q_x)sig(pi(x)). We write m_{a_0} = 1, m_x = sig(x)g(x)(1+t_x), t = (t_x) in l^oo(X), t_{a_0} = 0. By (3.2), (3.3) the equations (3.1) take the form t_x-t_{pi(x)} = J_x(t), where J_x is affine, |J_x(t)| <= 9eps'_x(1+||t||), |J_x(t)-J_x(t')| <= 9eps'_x||t-t'||. They are equivalent to t = Psi(t), Psi(t)_x = J_x(t)+J_{pi(x)}(t)+J_{pi(pi(x))}(t)+... (finitely many terms, the last one belongs to the point before a_0). Psi is a contraction with the factor 27kap, so it has a fixed point, and ||t|| <= 1/10. So all m_x are real and not 0, sum|m_x| <= 3, and the equations hold at all points x*, x in X, that is, at all points of X_T but a_0.
**3.3. The equation at a_0.** By (3.2), (3.3) the sum over y not x* of |m_y|/|x*-y| is <= 6g(x)/del_x, and g(x*) = g(x). So the sum of |m_x m_y|/|x-y| over all pairs x not y in X_T is at most C+C sum_{x in X}g(x)^2/del_x. The last sum is finite: g(a_{k+1})^2/r_{k+1} = g(a_k)^2r_{k+1}/d_k^2 <= 2eps_{v_k}g(a_k)^2; g(z_c)^2/d_c = d_c E_c^2 <= 4d_c g(a_{k+1})^2/rho_c^2 <= 4eps_c for children of v_k; and = d_c g(z_v)^2/R_v^2 <= eps_c for the others. Let f(x) = sum_{y not x}m_y/(x-y). By antisymmetry sum_x m_x f(x) = sum_{x not y}m_x m_y/(x-y) = 0. As f = 0 on X and m_{a_0} = 1, f(a_0) = 0. This proves (i). QED

# 4. End of the proof of Theorem C4
*EQ is analytic.* For fixed r > 0 the sum in (0.1) is a Borel function of (X,m) in C^N x l^1, and it is continuous from the right in r; so (0.1) can be checked with rational r. Hence the set of all (X,m) in C^N x l^1, for which the x_j are pairwise different, all m_j are different from 0 and (0.1) holds, is a Borel set, and EQ is its projection.
*EQ is complete.* For a tree T let T' be the tree that consists of o, of all k in N, and of all sequences (1,t_1,...,t_n) with (t_1,...,t_n) in T. T' is infinite, and T' has an infinite branch if and only if T has one. Let X(T) be the sequence of the points a_v, z_v, v in T', in the order of the enumeration of the nodes. The j-th member of X(T) depends only on T' n {u_1,...,u_n} for some n, which can be chosen constant near a given tree. So X : Tr -> C^N is continuous. By (i) and (ii) X(T) is in EQ if and only if T has an infinite branch. The set of the trees with an infinite branch is a complete analytic set (Kechris, Classical Descriptive Set Theory, 27.1); so EQ is a complete analytic set, too, and it is not Borel. All points of X(T) are in [0,2] and isolated, and the charges in (i) are real. QED

# 5. Remarks
(1) *What is new compared with finitely many points.* For n points the matrix (1/(x_j-x_l)) is antisymmetric. If n is odd, it always has a kernel; if n is even, in general not. A tree without infinite branch behaves like an even number of points, a tree with an infinite branch like an odd number.
(2) *Given positions and masses.* If the masses are given, too, then (0.1) itself is a Borel condition on (X,m). So what cannot be decided by a Borel condition is the existence of the charges.
(3) *Subsets.* Any three points carry a solution; so for the question whether a set of positions carries *some* nonzero solution, with charges 0 allowed and no equation at these points, there is nothing to decide. In (ii) the equation is required at all points of X_T, also at those with m_x = 0.
(4) *Positive charges.* For them this text decides nothing. If all m_j > 0 and the sum of m_j m_l|x_j|/|x_j-x_l| is finite, then (0.1) gives 0 = sum_j m_j x_j sum_{l not j}m_l/(x_j-x_l) = (1/2)sum_{j not l}m_j m_l, so there is only one charge. Without this summability there are infinite sets of positive charges in equilibrium, for example x_j = tanh(ju), m_j = 1/cosh(ju), j in Z, u > 0 [1/(x_j-x_l) = cosh(ju)cosh(lu)/sinh((j-l)u); found by the auditor]. Whether the sets of positions of positive charges in equilibrium form a Borel set is not decided here.
(5) *Not claimed:* a theorem for the closed set of the positions (the points w_v can be atoms of other measures); that isolated points are necessary; anything on the surfaces of these measures.
**Points to attack.** The order of the constants in Section 1; the bound for E_c in Lemma 1; (3.3), in particular the children c of v_k with rho_c much larger or much smaller than rho_{k+1}; that pi(x) is never x or x*; the telescoping sum in 3.2; absolute convergence in 3.3; continuity of T -> X(T).
