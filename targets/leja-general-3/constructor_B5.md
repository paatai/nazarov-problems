Curated by Paata Ivanisvili

# Problem N162 (Andrievskii-Nazarov), constructor B, fifth report: sets with small gaps, the limit of all methods with an arbitrary external field, and the state of the question for quasicircles

Folder leja-general-3. Wed Dec 30, 2026. Continues constructor_B4.md (criterion (S_e)) and constructor_B2.md (graphs).

**STATUS.** Theorems 1-3 and Proposition 4: PROVED by the constructor (Theorem 1 relies on constructor_B2.md, which is not audited). Quasicircles and general uniformly perfect sets: OPEN. Section 6 says how far the attack went and at which step it stops, and what the real distribution of the nodes should add (6.4, heuristic). The author re-read the full text once after writing it. No independent audit.

## 1. Claims

*Notation.* A **greedy chain** consists of distinct points X_1,...,X_m in the plane and real numbers c_1,...,c_m with
    (G)   c_t - c_s <= ell + sum_{s<=l<t} log|X_t - X_l|     for 1 <= s < t <= m.
For w in C let Delta_{s,t}(w) = c_t - c_s - sum_{s<=l<t} log|w-X_l|. So (G) says Delta_{s,t}(X_t) <= ell. If (x_i) is a tau-Leja sequence of K, ell = log(1/tau), M_i = log max_K |w_i|, then X_i = x_{j+i}, c_i = M_{j+i} is a greedy chain, because
c_t - c_s - sum log|x_t-x_l| = [M_t - log|w_t(x_t)|] - [M_s - log|w_s(x_t)|] (indices shifted) <= ell - 0. If diam K <= 1, then D(j,N) = M_N - M_j - sum_{j<i<N} log|x_j-x_i| <= Delta_{1,N-j}(x_j), since M_{j+1} <= M_j. This is all that the
methods of the reports B, B2, B3, B4 use: the history of the sequence enters only through (G) ("arbitrary external field").

> **Theorem 1 (gaps, nodes anywhere on a graph).** Let Gamma be a finite union of segments. There is C = C(Gamma,ell) such that D(j,N) <= C log(1/delta) for every tau-Leja sequence of a compact set K in Gamma and all j < N, if x_0,...,x_N have mutual distances >= delta, delta <= 1/2. The points need not lie on the outer boundary of K or Gamma.
> Consequently, for uniformly perfect K in Gamma: Lambda_n <= C n^C and |w_n'(x_k)| >= n^{-C}||w_n||_K for 0 <= k < n, n >= 2, where C depends only on Gamma, tau, diam K and the constant of uniform perfectness of K. Example: K_delta = (a square without an open interval of length delta) + (a segment, or a Cantor set
> on a segment, inside the square): C does not depend on delta.

> **Theorem 2 (limit of the method).** There are absolute constants C, c > 0 such that:
> (a) For every R >= 2 there are points x_0 = 0, x_1,...,x_N in the disc |z| <= R, N <= 96 R^2, with mutual distances >= 1/32, and a continuous function h >= 0 on C with h(x_0) = 0, such that for every compact set K containing the points
>     e^{-h(x_k)}|w_k(x_k)| = max_K e^{-h}|w_k|  for 0 <= k <= N,   but   |w_N'(x_0)| <= e^{-R/2} max_K e^{-h}|w_N| .                                  (1.1)
> (b) There is a continuum K_o that is equal to its outer boundary and satisfies length(K_o n B(z,r)) <= C r for all discs, and for arbitrarily large N there are points x_0,...,x_N in K_o with mutual distances >= N^{-3} and a continuous h >= 0 with h(x_0) = 0, such that the first part of (1.1)
> holds for K = K_o, but |w_N'(x_0)| <= exp(-c (log N)^2) max_{K_o} e^{-h}|w_N| .

*Meaning.* In the original problem the nodes x_0,...,x_{j-1} act on the later ones through the function h_j = M_j - log|w_j|, and the methods of the reports B, B2, B3, B4 use only that h_j >= 0 on K and h_j(x_j) <= ell. By Theorem 2 such a method cannot give the polynomial
bound for all uniformly perfect sets (every continuum is uniformly perfect), not even for Ahlfors regular ones. One has to use more about the earlier nodes, for instance that all nodes are distributed like the equilibrium measure. Theorem 2 is not a counterexample to the conjecture.

> **Theorem 3 (it cannot be worse than (a)).** For every greedy chain X_1,...,X_m, m >= 2, and every y such that the points y, X_1,...,X_m have mutual distances >= delta and diameter <= 1,
>     Delta_{1,m}(y) <= 1 + ell + (ell + 2 lambda)(2 lambda m/log(2m-1))^{1/2},     lambda = log(8m/delta).
> So for delta >= m^{-A} every greedy chain in the plane satisfies Delta_{1,m}(y) <= C(A)(1+ell) m^{1/2} log m.

> **Proposition 4 (stages).** Let Q be a class of closed sets that is invariant under similarities, and suppose that the *stage increments* of Q (defined in 6.1) are bounded by H < infinity. Then Delta_{1,m}(y) <= (H+1)(1 + 2 log(L/d)), d = min |y-X_l|, L = |y-X_m|, for all Gamma in Q, all greedy chains with
> nodes on Gamma and all y in Gamma that are not nodes. So the polynomial bound holds for all tau-Leja sequences of compact sets K with Hoelder continuous g_K, if the nodes lie on a set of the class.

**Remark (why (S_e) does not give Theorem 1).** Let a compact set Gamma contain 0 and the arc a_delta = {e^{i theta}: delta/2 <= theta <= 2pi - delta/2}. If 0 < e <= 1 is fixed and delta is small, Gamma does not have the property (S_e) of constructor_B4.md. *Proof.* Let Z start at 0 and let S be the hitting time of a_delta; S <= T_X for all X
in a_delta. So E|Z_S-X|^e <= |0-X|^e = 1. Integrate over X with respect to the normalised arclength nu of a_delta: E p(Z_S) <= 1, p(w) = int |w-X|^e dnu(X). But for |w| = 1 and delta -> 0 p(w) tends uniformly to Gamma(1+e)/Gamma(1+e/2)^2 > 1. QED
So a uniform slack at all distances is impossible, as remarked by the coordinator; the process of constructor_B2.md has slack only for the points on the edge of z, and this is enough.

## 2. Ledger

| Nr. | Statement | Tag |
|---|---|---|
| 1 | Theorem 1: D(j,N) <= C(Gamma,ell) log(1/delta) for nodes anywhere on a finite union of segments; constants independent of the gap in the first test case | [proved, constructor only; conditional on constructor_B2.md, which was not audited] |
| 2 | the same for finite unions of C^4 arcs (circle with a gap and a set inside) | [proved, constructor only, less carefully checked; conditional on constructor_B2_curved.md] |
| 3 | Theorem 2(a), (b): the weighted statement is false, exp(-c N^{1/2}) in a disc, exp(-c log^2 N) on an Ahlfors regular continuum K_o which is its own outer boundary | [proved, constructor only; self-contained; exact values by dynamic programming agree] |
| 4 | Theorem 3: Delta <= C(1+ell) m^{1/2} log m for all greedy chains in the plane | [proved, constructor only; self-contained] |
| 5 | Proposition 4: finite stage increments H imply the polynomial bound for all fields | [proved, constructor only; self-contained] |
| 6 | (S_e) fails uniformly for almost closed curves with a point inside | [proved] |
| 7 | Quasicircles: 6.2 (i)-(iv) | [checked on paper, only sketched here] |
| 8 | Quasicircles: H < infinity | [open; the attempt stops at 6.3] |
| 9 | General uniformly perfect sets | [open; by Nr. 3 the methods of B, B2, B3, B4 cannot suffice] |
| 10 | Nested rings with the real distribution of the nodes (6.4): the loss log n per ring is compensated by the leakage; largest value of log(norm/derivative)/log N in a search: 1.2 (ratio of radii 2), 1.9 (ratio 16) | [heuristic / numerical, reduced model] |
| 11 | A "travelling well" that would give a counterexample exp(c log N loglog N): it exists only in an inconsistent version of the ring model (self-term omitted) | [failed] |
| 12 | Earlier attempts of this round: Brownian motion for the general planar case with C log^2 (wrong, see Theorem 2), coarse time blocks for quasicircles (gap in the landing step) | [failed] |

## 3. Proof of Theorem 1: nodes on edges that do not face the unbounded component

This section lists the changes to constructor_B2.md (numbers of lemmas and formulas as there). In that report Gamma is first reduced (Lemma 1 there) to a graph each point of which lies on the boundary of the unbounded component Omega of C \ Gamma. This was used at
one place only: to define the number a_z of (6.1) by int R_z dmu = 0 one needs mu' > 0; mu = equilibrium measure of Gamma. *We omit this reduction.* Let Gamma be any finite union of closed segments of positive length, diam Gamma <= 1, V the set of its
vertices. The *faces* are the components of the complement of Gamma in the sphere (they may be multiply connected). Each side of an edge faces the same face along the whole edge. An edge is *outer* if one of its sides faces Omega, and *inner* otherwise.

**Change 1 (definition of a_z).** On outer edges as before. For z on an inner edge put a_z = 3/c_*^2.

*Lemma 7 for z on an inner edge.* (i) is trivial. (ii) By Lemma 4(b) int f_X psi_z dw = R_z(X) - int R_z dmu, so we need int R_z dmu = 0. Now mu = 0 on the edge e(z), and S_z and 1-chi_z are supported on e(z). It remains to see that int chi_z q_z dmu = 0. For
zeta = z+s tau, |s| small, int log|X-zeta| dmu(X) = log cap Gamma, because the equilibrium potential has this value on the closure of every bounded face. The support of mu has positive distance from z, so we may differentiate twice with respect to s at s = 0 and obtain
- int q_z dmu = 0, and chi_z = 1 on the support of mu. So int R_z dmu = 0 for every value of a_z. (iii) The proof uses only that a_z >= 1/(2c_*^2) and that c_*, c_1 are small. (iv) The identity (6.6), A_0[chi_z q_z](w) = L[P(w,z+t tau)], was derived for a point
w' in an arbitrary face D from int log|X-zeta| domega_{w'}(X) = log|w'-zeta| (minus g(w') if D = Omega), which holds for all zeta in Gamma, whether zeta lies on the boundary of D or not. So (iv) follows as before.

**Change 2 (P may vanish).** P(z,w) > 0 if and only if some side of z and some side of w face the same face. Otherwise w is not on e(z), and the three parts of psi_z(w) vanish: A_0[chi_z q_z](w) = L[P(w,z+t tau)] = 0, A_0[chi_z S_z](w) = int S_z(X)P(X,w)dX = 0 and
A_0[1-chi_z](w) = int (1-chi_z(X))P(X,w)dX = 0 (S_z and 1-chi_z live on e(z)). So Lemma 7(iv) and J ~ P~ in Lemma 8(a) remain true in the form 0 = 0. All estimates of the kernel in Lemma 5(b), (c), (d), (f), (g) and in Lemma 6 are proved for each pair of sides that
face a common face, and the pairs are the same for all points of an edge.

**Change 3 (irreducibility).** Z hits every given point of Gamma_0 in finite time almost surely: the sphere without the finite set V is connected, so any two faces can be joined by a chain of faces in which neighbours have a common edge. Hence from every point
the process reaches every edge by a bounded number of jumps with probability >= c.

**Change 4 (Lemma 8(b)).** If |X-z| >= 2rho, then int f_X domega^u_z - f_X(z) = - g_{Gamma'}(z,infinity), which is 0 if z lies in a bounded component of C \ Gamma'. If |X-z| < 2rho, the middle term is still at most the Green function of the component of z with pole at X. So
the inequality A f_X(z) <= - c_2 d s_z(X), called (G) in constructor_B2.md, and (SM) hold.

*The other parts.* Lemma 2 uses only that the process stands on nodes at the times T_i, and h_i >= 0 at the nodes. Lemmas 9, 12, 13, 14 and 15 are local at a vertex or on an edge, and use this inequality, (SM), Lemma 5 and J ~ P~. At a vertex every sector belongs to a face and neighbouring
rays border a common sector, as before. Lemma 10 and Lemma 11 use (SM), Lemma 5(g) and Lemma 9, and at distances >= r_0 from v Change 3. So Proposition 3 of constructor_B2.md holds for every finite union of segments, and with it
    D(j,N) <= C(Gamma,ell) log(1/delta).                                                                          (3.1)
Only |x_i-x_k| >= delta, h_i >= 0 at the nodes and h_i(x_i) <= ell were used (and M_{i+1} <= M_i, because diam K <= 1). This is the first part of Theorem 1.

*Second part.* Let K in Gamma be uniformly perfect. Then g_K is Hoelder continuous with constants that depend only on the constant of uniform perfectness and on diam K, so delta >= c N^{-A} (separation lemma), and the bounds for Lambda_n and w_n' follow as in constructor_B2.md.
*The example.* Let Gamma be the boundary of the square [-1,1]^2 together with a closed segment I inside, and let K_delta in Gamma consist of the boundary of the square without an open interval of length delta on one side, and of L = I or a middle-third Cantor set L on I. Let the
annulus r < |z-a| < R separate two parts of K_delta. The outer part Q of K_delta is connected, so it lies in |z-a| <= r or in |z-a| >= R. In the first case r >= 1 and R <= 4. In the second case either L lies in |z-a| <= r, then r >= diam(I)/2 and R <= 3, or the annulus separates L, and
R/r <= C. So the constant of uniform perfectness does not depend on delta. QED

*Circle.* For the circle with a gap of length delta and a segment, or a C^4 arc, inside, the same four changes apply to constructor_B2_curved.md (graphs of C^4 arcs). This version was checked less carefully.

*Numerical check* (code_B/gap_test.py): circle and square, inner segment and inner Cantor set, delta = 0.3, 0.03, 0.003, 0.0003, tau = 1 and 0.3, N = 100 and 400, one run each: max_j D(j,N)/log N lies between 0.19 and 0.66, without a trend in delta. Only one or two of the
nodes lie inside in these runs.

## 4. Proof of Theorem 2: rings

**4.1 The weight.** Let x_0,...,x_N be distinct points, w_k = prod_{l<k}(z-x_l), w_0 = 1. A *path* is a sequence 0 = s_0 < s_1 < ... < s_r = t. Put g_0 = 0 and
    g_t = min over all paths from 0 to t of sum_{q=1}^r sum_{s_{q-1}<=l<s_q} log|x_{s_q}-x_l|,     h(z) = max_{0<=k<=N} ( log|w_k(z)| - g_k ).
h is continuous on C and h >= 0 (term k = 0); h(x_0) = 0. If we append t to a shortest path to k < t, we get g_t - g_k <= sum_{k<=l<t} log|x_t-x_l|, i.e. log|w_k(x_t)| - g_k <= log|w_t(x_t)| - g_t. Since w_k(x_t) = 0 for k > t, h(x_t) = log|w_t(x_t)| - g_t. So
log|w_k| - h <= g_k everywhere, with equality at x_k. This is the first property in (1.1), for every compact K that contains the points, and max_K e^{-h}|w_N| = e^{g_N}. With n(l) = the first index > l on the path,
    log( max_K e^{-h}|w_N| / |w_N'(x_0)| ) = min over the paths from 0 to N of  D(path) = sum_{0<=l<N} log|x_{n(l)}-x_l| - sum_{1<=l<N} log|x_0-x_l| .                     (4.1)

**4.2 The points.** For q = sum_i q_i 2^i, q_i in {0,1}, let rev(q) = sum_i q_i 2^{-i-1}, zeta_q = exp(2 pi i rev(q)) (van der Corput points on the unit circle), b(q) = sum_i q_i. Let n_s = 2^{p_s} be the power of 2 in [64s,128s), s = 1,...,R. The sequence is x_0 = 0, then
the points s zeta_q, 0 <= q < n_s, for s = 1, then for s = 2, ..., s = R, in each ring in the order of q. So N = sum n_s <= 64R(R+1) <= 96R^2. In ring s the mutual distances are >= 2s sin(pi/n_s) >= 4s/n_s >= 1/32; different rings have distance >= 1.

**Lemma 1.** Let P_m(z) = prod_{q<m}(z-zeta_q), c_0 = e^{-2}/2. (a) |P_m(zeta_m)| = 2^{b(m)} = max_{|z|=1}|P_m(z)|. (b) |P_m(z)| >= c_0 2^{b(m-1)}/s for m >= 1, s >= 1, |z| >= 1+1/s. (c) If n = 2^p, 0 <= y < n and |z| >= 1+1/s, then
|prod_{y<=q<n}(z-zeta_q)| >= c_0 2^{p-b(y)}/s.

*Proof.* Let m = 2^{a_1}+...+2^{a_r}, a_1 > ... > a_r, m_i = 2^{a_1}+...+2^{a_i}. For q < 2^{a_i} rev(m_{i-1}+q) = rev(m_{i-1})+rev(q), and rev(q) runs through the multiples of 2^{-a_i} in [0,1). So P_m(z) = prod_i ( z^{2^{a_i}} - zeta_{m_{i-1}}^{2^{a_i}} ).
Moreover 2^{a_i}(rev(m)-rev(m_{i-1})) = 1/2 + sum_{k>i} 2^{a_i-a_k-1} is 1/2 plus an integer, so zeta_{m_{i-1}}^{2^{a_i}} = - zeta_m^{2^{a_i}}. Hence
    |P_m(z)| = prod_i |u^{2^{a_i}}+1|,   u = z/zeta_m .                                                                (4.2)
This gives (a). (b) By (4.2) for m-1, |P_m(z)| = |u-1| prod_{a in A}|u^{2^a}+1|, u = z/zeta_{m-1}, A = set of the b(m-1) exponents of m-1. All zeros of P_m have modulus 1, so |P_m| increases along rays outside the unit disc, and we may take |u| = rho = 1+1/s. Let
f_a = |u^{2^a}+1|/2 > 0 and let k be the integer with 2^{k-1} <= s < 2^k. First, |u-1| prod_{a<k} f_a = |u^{2^k}-1|/2^k >= (rho^{2^k}-1)/2^k >= rho-1 = 1/s. For a < k f_a <= (rho^{2^a}+1)/2 <= rho^{2^a} <= exp(2^a/s), and sum_{a<k} 2^a/s < 2^k/s <= 2; so if we
omit the factors with a not in A, the product is still >= e^{-2}/s. For a >= k we have rho^{2^a} = (rho^s)^{2^a/s} >= 2^{2^{a-k}}, so f_a >= (rho^{2^a}-1)/2 is >= 1/2 for a = k and >= 3/2 for a > k. So |u-1| prod_{a in A} f_a >= e^{-2}/(2s). (c) For q < n
rev(q)+rev(n-1-q) = 1-1/n, so zeta_{n-1-q} = omega conj(zeta_q), omega = exp(-2 pi i/n). Hence the product in (c) has the modulus |P_{n-y}(omega conj(z))|; apply (b) with m = n-y and b(n-1-y) = p-b(y). QED

**4.3 Every path costs at least 1 per ring.** Fix a path from 0 to N. Let T_s be the sum of log|x_{n(l)}-x_l| - log s over all l < N in ring s. Since |x_l| = s there, D(path) = log|x_{n(0)}| + sum_s T_s, and |x_{n(0)}| >= 1.
*(i) s < R, no path node in ring s.* Then n(l) is the same for all l in the ring; with w = x_{n(l)}/s, |w| >= 1+1/s, T_s = log|w^{n_s}-1| >= log((1+1/s)^{64s}-1) >= log(2^{64}-1) > 1.
*(ii) s < R, path nodes at the positions q = y_1 < ... < y_a.* By Lemma 1(a) the terms with y_i <= q < y_{i+1} have the sum log|P_{y_{i+1}}(zeta_{y_{i+1}})| - log|P_{y_i}(zeta_{y_{i+1}})| >= (b(y_{i+1})-b(y_i)) log 2, and those with q < y_1 the sum b(y_1) log 2.
Together: >= b(y_a) log 2. For q >= y_a the next path node lies in a later ring, and Lemma 1(c) gives >= log( c_0 2^{p_s-b(y_a)}/s ). So T_s >= log(c_0 n_s/s) >= log(32 e^{-2}) > 1.
*(iii) s = R.* x_N is the last point of ring R and a path node, so as in (ii) T_R >= b(n_R-1) log 2 > 0.
Hence D(path) >= R-1 >= R/2 for every path, and Theorem 2(a) follows from (4.1). QED

**4.4 Proof of (b).** Let A_s = {2^{-s} e^{i theta}: 4^{-s} <= theta <= 2 pi}, s = 0,1,2,..., and let K_o be the union of [0,1] and all A_s. K_o is compact and connected. Its complement is connected: the ring domains 2^{-s-1} < |z| < 2^{-s} without the segment are connected, and neighbouring ones
are joined through the gap of A_s. So K_o is its own outer boundary, and length(K_o n B(z,r)) <= Cr. Let p >= 2, n = 2^p. The sequence is x_0 = 0, then the points 2^{-s} zeta_q, 0 <= q < n, for s = 2p, then for s = 2p-1, ..., s = p+1. They lie in K_o, since 4^{-s} < 2 pi/n for s >= p. N = p 2^p, and the
mutual distances are >= 4 * 2^{-2p}/n = 4 * 2^{-3p} >= N^{-3}. Take h from 4.1. In (4.1) the term l = 0 is >= -2p log 2. For every ring except the last one all later points have at least twice the modulus. So for the sum T_s over a ring, with its radius as unit, 4.3 (i), (ii) with "s = 1" give
T_s >= min( log(2^n-1), log(c_0 2^p) ), and T >= 0 for the last ring. Hence D(path) >= (p-1) log(c_0 2^p) - 2p log 2 >= c p^2 for large p, and p >= c log N. QED

So the loss is about log n for each dyadic scale at which there are n nodes in a bad order, not O(1).

**4.5 Remarks.** 1. A Leja sequence is a tau-Leja sequence for all tau <= 1. For ell > 0 one may add ell for every path node; exact values by dynamic programming (code_B/qstar_rings.py, n_s in [4s,8s) and [8s,16s)): for ell = 0 the minimum in (4.1) is
29.4 and 42.5 for R = 20, about log(n_s/s) per ring; for ell = 1 it is 57.6 and 71.5. For the points of 4.2 themselves (n_s in [64s,128s), ell = 0) the exact minimum was computed for R <= 7 (code_B/ring64.py); it is 9.0, 13.9, 18.3, 23.2, 27.8, 32.2 for R = 2,...,7. Lemma 1(b) was checked on a grid for m <= 512 (code_B/ring_lemma.py); there the best constant is 1, attained at m = 1. The order inside the rings is important: for random or cyclic
order the minimum is negative for large R.
2. By scaling, the rings fit into a disc in the interior of K. So for K = closed disc or closed square the polynomial bound is false with a general continuous h >= 0, although it is true for the Leja sequences of these K. With all points on a finite union of segments it is true for every h
(Theorem 1), and also with all points in a uniformly perfect, uniformly disconnected set (constructor_B3.md); in both cases the constant depends on the set.
3. *What this does not show.* The field of the real problem is h_j = M_j - log|w_j|, with the nodes x_0,...,x_{j-1}, which form a Leja sequence themselves. In the example the nodes x_i,...,x_N avoid the disc of radius c i^{1/2} around x_0, for all i. For a real Leja sequence of
a uniformly perfect set the numbers of nodes in discs should follow the equilibrium measure up to small errors, so that such holes appear only for the last few nodes. So Theorem 2 is no counterexample to the conjecture; it says which information a proof has to use.

## 5. Proof of Theorem 3: the bound m^{1/2} log m for all greedy chains

Let kappa = delta/(4m), D_j = closed disc of radius kappa about X_j, F_l = union of D_j, l <= j <= m. Let B be a planar Brownian motion from y, T_l the hitting time of F_l and W(l) the index of the disc that contains B_{T_l}. Then W(l) >= l, T_1 <= ... <= T_m < infinity, and T_l < T_{l+1} only if W(l) = l.
Let p_l = P(W(l) = l), so p_m = 1. Put s_1 = W(1), s_{k+1} = W(s_k+1) as long as s_k < m. Then the path s_1 < s_2 < ... < m consists of the l with W(l) = l, and for l < m the first path index > l is W(l+1). By (G) on the path (from 1 to s_1, if s_1 > 1, and from s_k to s_{k+1}),
    Delta_{1,m}(y) <= ell #(path) + sum_{1<=l<m} ( log|X_{W(l+1)}-X_l| - log|y-X_l| ).                                    (5.1)

*One term.* Fix l < m and let G be the Green function of the complement of F_{l+1}, g(.) the one with pole at infinity. Then E log|B_{T_{l+1}}-X_l| = log|y-X_l| + G(y,X_l) - g(y). By the strong Markov property at the hitting time of D_l, G(y,X_l) <= p_l max{G(w,X_l): |w-X_l| = kappa}. The Green function
of the complement of D_m is explicit:
    G_Omega(w,x) = log( |kappa^2-(w-X_m)conj(x-X_m)| / (kappa|w-x|) ),   Omega = C \ D_m .                                (5.2)
For |w-X_m|, |x-X_m| <= 1+kappa and |w-x| >= kappa it is at most 2 log(1/kappa)+3kappa+2kappa^2 <= 2 lambda, since log(1/kappa) = lambda - log 2 and kappa <= 1/8. So G(y,X_l) <= 2 lambda p_l. Finally |X_{W(l+1)}-X_l| <= |B_{T_{l+1}}-X_l|+kappa and |B_{T_{l+1}}-X_l| >= delta-kappa, so
log|X_{W(l+1)}-X_l| <= log|B_{T_{l+1}}-X_l| + 1/(4m-1). Taking the expectation in (5.1) we get
    Delta_{1,m}(y) <= 1 + ell + (ell + 2 lambda) sum_{l<m} p_l .                                                       (5.3)

*The sum of the p_l.* Let pi_l be the law of B_{T_l} and beta_l its restriction to D_l; beta_l has the mass p_l, and pi_{l+1} = pi_l - beta_l + (sweeping of beta_l onto F_{l+1}). For measures on Omega (mass on D_m does not count) let I(pi) = int int G_Omega dpi dpi. All sets F_{l+1}, l < m, contain D_m, so the
G_Omega-potentials of beta_l and of the swept measure agree on F_{l+1}, and their difference is G^{beta_l}, the potential of beta_l with respect to the Green function G of the complement of F_{l+1}. Since G^{beta_l} = 0 on F_{l+1} and pi_l - beta_l lives on F_{l+1},
    I(pi_l) - I(pi_{l+1}) = 2 int G^{beta_l} dpi_l - int G^{beta_l} dbeta_l = int G^{beta_l} dbeta_l .                         (5.4)
If x, x' lie in D_l, on its boundary, then G(x,x') is at least the Green function of the disc of radius r = delta-kappa = (4m-1)kappa about X_l, which is >= log( (r^2-kappa^2)/(2 kappa r) ) >= log(2m-1). So the right side of (5.4) is >= p_l^2 log(2m-1). Summing over l < m, with I(pi_m) = 0,
    log(2m-1) sum_{l<m} p_l^2 <= I(pi_1) <= int G_Omega(x,y) dpi_1(x) <= 2 lambda,                                    (5.5)
because G_Omega^{pi_1} <= G_Omega(.,y), and by (5.2) (|x-y| >= delta-kappa >= kappa). By the Cauchy-Schwarz inequality sum_{l<m} p_l <= (2 lambda m/log(2m-1))^{1/2}. With (5.3) this is Theorem 3. QED

**Remarks.** 1. For delta >= m^{-A} the bound is C(A)(1+ell) m^{1/2} log m; the rings give at least c m^{1/2}. So for arbitrary fields in the plane the truth is m^{1/2} up to one logarithm. For the Leja sequences of uniformly perfect sets themselves this is weaker than the known bounds (exp(C log^4 n) for Lambda_n in the paper of the project).
2. (5.1)-(5.5) use a single process, the Brownian motion, for all chains. For chains on a finite union of segments a better process exists (Theorem 1).

## 6. Stages, and the state of the question for quasicircles

**6.1 Stage increments.** Let Q be a class of closed sets that is invariant under similarities. H = H(Q,ell) is the supremum, over all Gamma in Q, z in Gamma, r > 0 and all greedy chains with nodes on Gamma, of 0 and the following numbers:
  (A) Delta_{1,m}(z), if |z-X_l| >= r for 1 <= l < m and |z-X_m| < 2r;
  (B) c_m - c_0 - sum_{1<=l<m} log|z-X_l| - log r for chains X_0,...,X_m with |z-X_0| < r, |z-X_l| >= r for 1 <= l < m, |z-X_m| < 2r.
Both numbers are invariant under similarities (c_t is replaced by c_t + t log(factor)).

*Proof of Proposition 4.* Let y in Gamma, d = min_l|y-X_l|, L = |y-X_m|. Let r_1 = d and let t_1 be the last index l with |y-X_l| < 2r_1. By (A) for X_1,...,X_{t_1}, Delta_{1,t_1}(y) <= H. If t_i < m, let r_{i+1} = min_{l>t_i}|y-X_l| >= 2r_i and let t_{i+1} be the last index l with
|y-X_l| < 2r_{i+1}. Since r_i <= |y-X_{t_i}| < 2r_i <= r_{i+1}, (B) for X_{t_i},...,X_{t_{i+1}} gives Delta_{t_i,t_{i+1}}(y) <= H + log(r_{i+1}/|y-X_{t_i}|) <= H + log(r_{i+1}/r_i). The radii at least double and are <= L, so there are at most 1+log_2(L/d) steps; Delta is additive in time. Hence
Delta_{1,m}(y) <= H(1+log_2(L/d)) + log(L/d) <= (H+1)(1+2 log(L/d)). QED

So H < infinity for a class Q implies the polynomial bound for all sequences on sets of the class, with an arbitrary field. The property (S_e) of constructor_B4.md implies H <= C(e)(1+ell): by Step 3 there only nodes with |X_i-z| <= C dist(X_i, later nodes) cost anything, and there are at most C of them in every dyadic annulus |w-z| ~ R; such a node costs at most C(1+ell) times the probability that Z leaves B(z,R/2) before it comes to a later node, and this is <= C(r/R)^e, because |Z-X_m|^e is a supermartingale
(outline; not needed for the theorems). By Theorem 2(b) H = infinity for the class of all sets similar to K_o. This is the "loss per
dyadic scale" that the coordinator asked for: the criterion is H < infinity, and it is a property of the geometry only.

**6.2 Quasicircles: what was verified on paper** (log_B.md, items 157-171; not written out in full, not to be used as proved). Gamma is a k-quasicircle; it is porous and has no nearly closed subarcs around its points, so the example K_o is excluded. H_n = supremum over chains with at most n nodes (finite), L = log H_n, D_b = Delta_{b,m}, e = X_m.
 (i) D_b(x) <= C H_n (L + log(2+|x-e|) + log^+ 1/dist(x, nodes)) for all x in the plane, for a stage of scale 1 (harmonic measure of the complement of Gamma, and Proposition 4 at the hitting point). (ii) At most C R^alpha H_n L nodes lie in B(e,R) (Harnack chains, porosity).
 (iii) There is an exactly neutral chain of planar Brownian pieces with targets chosen at every step as the maximal isolated clusters of later nodes (diam C <= d/20, distance >= 20d from the other later nodes, stop on the circle of radius 4d with a uniform part of mass 3/5, then go to the latest node of C). It has no error from the far nodes. By the energy
inequality of Section 5 (with targets that need not be nested) and a packing lemma its total cost inside B(e,A) is <= C(1+ell) (number of nodes in B(e,2A))^{1/2} log A, which is o(H_n) if A is a small power of H_n.
 (iv) By (G) and superharmonicity the mean of D_b over every circle centred at e is <= ell. So the chain may stop in the middle of any annulus around e of ratio (log H_n)^C without later nodes.

**6.3 The open point.** The chain has to end at e or in such a gap. log|Y-e| is a martingale for the chain, so the bound for the probability that it leaves B(e,A) first is only of the order L/(L+log A), which is not small, and there only D_b <= C H_n (L + log A) is known. To close the argument one needs that D_b <= eta H_n for most exits, i.e. one has to exclude that D_b(x) grows like H_n log|x-e|
on the points of Gamma that are typical for the harmonic measure of one side of Gamma, while it is very negative at the points that are typical for the other side. The mean over full circles does not exclude this. For a line it is excluded by symmetry, for C^{1,a} curves because both harmonic measures are comparable at small scales. For curves with mutually singular
harmonic measures nothing in (i)-(iv) excludes it. I could neither prove H < infinity for quasicircles nor find a counterexample.

**6.4 What the real distribution adds: nested rings** (heuristic and numerical, nothing proved here). Let K consist of concentric rings |z| = rho^{-s}, s = 0,1,2,..., each with gaps of fixed relative size. Let mu be the equilibrium measure, mu_s = mu(ring s), m_s = mu of the rings s, s+1,..., N_s(t) = number of
nodes on ring s at the time t, d_s = N_s - t mu_s, e_s = d_s + d_{s+1} + ... . If each ring is filled in the order of van der Corput, the level (minimum of h_t up to the local fluctuation) on ring s is
    H_s = const + L sum_{i<=s} e_i + kappa_s d_s,   L = log rho,   kappa_s = (L/mu_s) sum_{i>s} m_i,                                            (6.1)
and the next node goes to a ring where H_s - b(N_s) log 2 is minimal. The value of kappa_s is forced: with d_s = - mu_s all levels must be equal.
 (i) *Without the term kappa_s d_s* (this was my first version of the model) the example of Theorem 2(b) can be realised dynamically: a "travelling well". Every ring completes a cycle of length 2^p when it still expects n nodes, and waits; if p is of the order n log^2 n, it is filled just when the next inner ring receives its last nodes, and
the level at the centre grows by about log n per ring (code_B/well4.c). This would give |w_N'(x_0)| = exp(-c log N loglog N)||w_N||, a counterexample to the conjecture. (ii) *With the correct term* the growth disappears (code_B/well6.c): the final level at the centre is log n in total, not per ring. In a search over the masses mu_s
(simulated annealing, code_B/anneal_k.c, N up to 24000) the largest value of log(||w_N||/|w_N'(x_0)|)/log N was 1.2 for rho = 2 and 1.9 for rho = 16.
 (iii) The reason: let t be the time of the last node x_t inside ring s (rings s+1, s+2, ...), and let ring s still get n nodes afterwards. Let om be the harmonic measure of the rings s, s-1,...,0 seen from x_t, and g_om the Green function of their complement with pole at infinity. All later nodes lie on these rings, so with h_N(x_t) regularised at x_t
    h_N(x_t) <= ell + C + int h_N dom - int h_t dom - (N-t) g_om(x_t),   g_om(x_t) >= c m_{s+1} .                                        (6.2)
(This is exact potential theory: the mean of log|v-x_l| - log|x_t-x_l| over om is -g_om(x_t) for l > t, h_i = h_t + (change of the level) on K, h_t(x_t) <= ell.) Let n_0 = (N-t)m_s be the expected number of nodes of ring s and its interior after the time t. By (G) for the last node of ring s and h >= 0 on the outer rings,
int h_t dom >= c q (n - C n_0) - C, where q is the part of om outside ring s, and m_{s+1} >= c q m_s. The way from a point of ring s to its last node costs at most C(1+log n) if the ring is filled in the order of van der Corput. So the loss per ring is at most C(1+log n) - c q (n - C n_0)^+ - c q n_0 <= C(1+log(1/q)),
and the product of the numbers q over the rings up to the scale of the nodes is >= N^{-C}. This is the bound C log N.
So (6.2) uses the size of h_t at general points of K (not only h_t >= 0) and the drift term, and this is the information that is missing in the criteria of the reports B - B4. I could not yet turn it into a proof for a general class: when the later nodes of a shell are spread evenly, the gain and the loss at one jump of the Brownian chain are both of the order 1.

## 7. Answers to the two remarks of the coordinator

1. *Duality and (S_e).* Confirmed: for an almost closed circle and a point inside (S_e) is false for every fixed e (Remark in Section 1). But the logarithmic condition (e -> 0) is true for every graph with a slack that lives only on the edge of z, and this gives constants that do not depend on the gap (Theorem 1).
The constant depends on the number of nested, almost closed curves. This is not an artefact: for p nested curves with 2^p nodes on each of them the loss is c p^2 (Theorem 2(b)).
2. *Loss O(1) per dyadic scale.* For an arbitrary field the loss at one scale is up to log(number of nodes at this scale), and Theorem 2(b) attains it at all scales simultaneously, with positive measures nu_i = (nodes of one ring) as in the duality argument. So a criterion with a loss O(1) per scale must exclude nested almost closed curves by an
assumption on Gamma (stages, Section 6), or use the times at which the nodes come. In the original problem the shell at distance r from x_0 receives about (N-i)mu(shell) nodes after the time i. Heuristically: if this holds up to O(1), then only O(1) nodes of the shell matter at the time when the observer has to leave it, and the loss is O(1) per scale. If a shell gets more nodes than expected,
then h_t is large outside the shell before, and (6.2) shows how this compensates the loss. So the formula to use in general is (6.2), and the first test case for such a method is the set of nested rings with gaps of a fixed relative size (6.4). For it the reduced model supports the polynomial bound.

## 8. Bearing on the question N162

- New positive result: all compact subsets of finite graphs, without the condition that the nodes lie on the outer boundary; uniform constants for small gaps.
- New negative result: the approach "arbitrary external field" (used for lines, graphs, C^{1,a} curves, uniformly disconnected sets) cannot be extended to all uniformly perfect sets. It is not a counterexample to the conjecture.
- Open: quasicircles (6.3), general uniformly perfect sets.

## 9. Literature

Van der Corput points and Leja sequences on the circle: Bialas-Ciez and Calvi (structure of Leja sequences for the disc), Calvi and Phung (Lebesgue constants); formula (4.2) is the known product formula in a form for the exterior of the disc; I give the proof. Potential theory (sweeping, Green functions of non-connected or
unbounded domains, planar Brownian motion): Ransford's and Doob's books; only elementary facts are used. Andrievskii and Nazarov: the question; the paper of the project: exp(C log^4 n) for all uniformly perfect sets. I did not search the literature for Theorem 2 (weighted Leja sequences with a general continuous weight); known results on weighted Leja points
(for example Jantsch, Webster, Zhang) give subexponential growth for special weights on the line. The names were not checked again in this run.

## 10. Steps that an auditor should attack first

1. Lemma 1(b), (c) in Section 4, in particular the factors with a >= k, and the reversal zeta_{n-1-q} = omega conj(zeta_q). 2. The formula (4.1) and the claim that h is continuous and gives (1.1) for every compact K containing the points. 3. 4.4: all points lie in K_o; the term l = 0; the last ring. 4. (5.4): sign and the role of D_m. 5. (5.1) for the
first piece of the path. 6. Section 3, Change 1 (ii): the potential of mu is constant on inner edges; Change 2; and the claim that Lemmas 9-15 of constructor_B2.md do not use mu. 7. Proposition 4: the choice of r_{i+1} and t_{i+1}.

## 11. Proposed text for the problem sheet (LaTeX)

```latex
% Curated by Paata Ivanisvili
\textbf{Status N162, constructor B, fifth report (30 December 2026; no independent audit).}
Write $D(j,N)=\log\|w_N\|_K-\log\|w_j\|_K-\sum_{j<i<N}\log|x_j-x_i|$ with $w_k=\prod_{l<k}(z-x_l)$.

\begin{theorem}[small gaps]
Let $\Gamma$ be a finite union of segments and $\tau\in(0,1]$. There is $C=C(\Gamma,\tau)$ such that $D(j,N)\le C\log(1/\delta)$ for every $\tau$-Leja sequence of a compact set $K\subset\Gamma$
with mutual distances at least $\delta$; the points need not lie on the outer boundary. In particular $\Lambda_n\le Cn^C$ for $K_\delta$ = (square minus an open interval of length $\delta$)
$\cup$ (a segment or a Cantor set on a segment inside), with $C$ independent of $\delta$.
\end{theorem}

\begin{theorem}[limit of the method]
\textup{(a)} For every $R\ge2$ there are points $x_0=0,x_1,\dots,x_N$ in $\{|z|\le R\}$, $N\le96R^2$, with mutual distances at least $1/32$, and a continuous $h\ge0$ with $h(x_0)=0$, such that for every compact $K\supset\{x_k\}$
\[ e^{-h(x_k)}|w_k(x_k)|=\max_K e^{-h}|w_k|\quad(0\le k\le N),\qquad |w_N'(x_0)|\le e^{-R/2}\max_K e^{-h}|w_N| . \]
\textup{(b)} There is an Ahlfors regular continuum $K_\circ$, equal to its outer boundary, and for arbitrarily large $N$ there are such points in $K_\circ$, with mutual distances at least $N^{-3}$, and such a function $h$ with
$|w_N'(x_0)|\le\exp(-c\log^2N)\max_{K_\circ}e^{-h}|w_N|$.
\end{theorem}
Hence a proof of the polynomial bound for all uniformly perfect sets has to use more about the earlier nodes $x_0,\dots,x_{j-1}$ than
$h_j=\log\|w_j\|_K-\log|w_j|\ge0$ on $K$ and $h_j(x_j)\le\log(1/\tau)$. This is not a counterexample to the conjecture. In the plane the loss is never larger than $\exp(CN^{1/2}\log N)$ for polynomially separated points.
\emph{Open:} quasicircles and general uniformly perfect sets.
```
