Curated by Paata Ivanisvili

# N210: exponentially many maximal self-avoiding paths in every dimension when the top value does not percolate

Problem N210 (source: Duminil-Copin, Kesten, Nazarov, Peres, Sidoravicius, Ann. Probab. 48 (2020), 2176-2188). Constructor report, target saw-maximal-paths-3.
22 December 2026, started 09:20 PT, first complete version 12:15 PT, final version 12:23 PT.

**Status: PROVED (every d >= 2, every finite law whose largest value has probability < p_c^site(Z^d)); not yet audited.** The missing lemma of
`saw-maximal-paths-2/constructor_A.md` (called PART 1 below), Section 8, is replaced by a re-linking lemma in l1-balls, which holds in every dimension and has
a proof without computer. Sections 3 and 4 of PART 1 (audited, all d) are used as they stand. **Not claimed:** P(w_0 = max) >= p_c^site(Z^d); the property (R_d) for cubes; explicit constants.

## 1. Claims
(w_x) i.i.d. on Z^d with values in a finite set T. A path is a finite sequence s = (s_1,...,s_n) of distinct sites with |s_{i+1}-s_i|_1 = 1, |s| = n. SAW_n = paths with n sites
and s_1 = 0; W_s = sum of w over s; Pi_n = set of maximisers of W over SAW_n; N_n = |Pi_n|.
- **Theorem 1.** Let d >= 2 and P(w_0 = max T) < p_c^site(Z^d). There are delta > 0, n_0 with P(N_n <= 2^{delta n}) <= e^{-delta n} for all n >= n_0.
- **Theorem 1'.** Same hypothesis. There are M, delta > 0, n_0 such that for n >= n_0, with probability >= 1-e^{-delta n}, every s in Pi_n has at least delta n pairwise disjoint
  l1-balls Q of radius M in which s is flexible (Section 5).
- **Lemma 2 (re-linking in an l1-ball, deterministic, every d >= 2).** Section 4.
- **Lemma 3 (staircases, deterministic, every d >= 2).** Section 3.
Example: since p_c^site(Z^d) >= 1/(2d-1), all laws with P(w_0 = max T) < 1/(2d-1) are covered.

## 2. Ledger
Theorem 1, Theorem 1', Lemma 2, Lemma 3: [proved]; Theorem 1 and 1' use PART 1, Sections 3 and 4 (audited: VALID). Test of the construction of Lemmas 2 and 3 by a program
(`code_A/relink_ball.py`): [numerical], evidence only. The proof of Lemma 2 for d = 2 replaces Lemmas 5.1 and 5.5 of PART 1 (no finite check is needed).

**Why a ball.** In a cube the inward neighbours of boundary sites coincide near the strata of codimension >= 2. In the l1-ball B_m = {x in Z^d : |x|_1 <= m} the layers L_m = {|x|_1 = m} contain no edges,
all neighbours of L_m lie in L_{m-1} and L_{m+1}, and a site can move inwards by lowering its largest coordinate; two sites compete only if two coordinates are nearly equal and largest.
There the layer is invariant under the translations e_i - e_k, so there is room to repair every conflict (Lemma 3).

## 3. Lemma 3: staircases
Notation: cup, cap = union, intersection; sg = sign; for x != 0 let i(x) be the smallest index i with |x_i| = max_k |x_k|, and phi(x) = x - sg(x_i)e_i, i = i(x). For i = i(x), k != i put u_k(x) = |x_i|-|x_k|-1{k<i} (>= 0), and
lev(x) = min_{k != i} u_k(x). A *staircase* in L_m cup L_{m-1} is a path x_0,y_1,x_1,y_2,...,y_q,x_q with **q >= 2**, x_j in L_m, y_j in L_{m-1}.

> **Lemma 3.** For every d >= 2 there is m_0 such that for all m >= m_0 there is a family S_m of pairwise disjoint staircases in L_m cup L_{m-1} with: (i) the sites phi(x), x in L_m on no staircase of S_m,
> are pairwise distinct and lie on no staircase; (ii) every x in L_m on a staircase has lev(x) <= 5, and the y_j on it are of the form phi(x'), x' in L_m, lev(x') <= 5.

*Proof.* **3.1.** For x in L_m: lev(x) >= 1 if and only if i(phi(x)) = i(x). The map o(y) = y+sg(y_i)e_i, i = i(y), from L_{m-1} to L_m satisfies phi(o(y)) = y and lev(o(y)) >= 1; if lev(x) >= 1 then o(phi(x)) = x.
So phi is a bijection from {x in L_m : lev(x) >= 1} onto L_{m-1}. Let D_m = {x in L_m : lev(x) = 0}.

**3.2 Moves.** For x in L_m, i = i(x), k != i with x_k != 0 let mu_k(x) = x+sg(x_i)e_i-sg(x_k)e_k. Then mu_k(x) is in L_m, i(mu_k(x)) = i, u_k grows by 2 and the other u_l by 1; so lev grows by 1 or 2.
The site phi(mu_k(x)) = x-sg(x_k)e_k is a neighbour of x and of mu_k(x). A *chain* is x_0,...,x_q with x_j = mu_{k_j}(x_{j-1}). If x_0 is in D_m, then x_0,phi(x_1),x_1,...,phi(x_q),x_q is a path, because
phi is injective on lev >= 1. *Claim:* for m >= m_0 there are pairwise disjoint chains, one for each x_0 in D_m, each with q >= 2 and all levels <= 5. The claim gives the lemma: the sites of L_m outside the chains
have lev >= 1, so by 3.1 their images under phi are distinct and differ from the sites phi(x_j), j >= 1.

**3.3 Flow.** Consider the directed graph on {x in L_m : lev(x) <= 5} with the arcs x -> mu_k(x) for lev(x) <= 3. Sources: D_m. Sinks: the sites with lev in {4,5}. A path from a source to a sink has at least two arcs. By the max-flow min-cut theorem with integral
vertex capacities (Menger) it suffices to find a real flow in which every source emits 1 and every vertex carries at most 1+eps, where eps|D_m| < 1: then the flow divided by 1+eps is admissible with value > |D_m|-1, and the maximal
value, an integer, is |D_m|. (No arc enters a source.)

Let n = d-1, kappa = 1/(16n^2), lambda = 1+kappa, psi(0) = 1, psi(t) = lambda^{1-t} for t >= 1; so psi(0) = psi(1) = 1, psi(t-1) <= lambda psi(t) and psi(t+1) = psi(t)/lambda for t >= 1. For lev(x) <= 3 let t_k(x) = u_k(x)-lev(x) and
send from x to mu_k(x) (x_k != 0) the share p_k(x) = psi(t_k(x))/Psi(x) of what x receives (of 1 if x is a source), Psi(x) = sum of psi(t_k(x)) over the k != i(x) with x_k != 0. As |x_i| >= m/d, an index with x_k = 0 has
t_k(x) >= m/d-4, so omitting it from Psi changes p_k by a factor 1+O_d(lambda^{-m/d}); and at least one k is available for large m.

Let w have level h in {1,...,5}, let l(w) be what w receives, t_j = u_j(w)-h, zeta = #{j : t_j = 0} >= 1, R = sum of psi(t_j) over t_j >= 1, r = R/zeta, so r <= n-1. A site x with mu_j(x) = w has u(x) = u(w)-(1,...,1)-(unit vector j); there is one
such x if w_j != 0, at most two if w_j = 0, and in the latter case p_j(x) = O_d(lambda^{-m/d}).
(a) t_j >= 1: then lev(x) = h-1, t_j(x) = t_j-1, t_k(x) = t_k (k != j), so psi(t_j(x))/sum_k psi(t_k(x)) <= lambda psi(t_j)/(zeta+R).
(b) t_j = 0: this needs h >= 2; then lev(x) = h-2, t_j(x) = 0, t_k(x) = t_k+1 (k != j), so the share is 1/(zeta+R/lambda).
Hence, up to an error O_d(lambda^{-m/d}) times the largest load,
(3.1)  l(w) <= A(r) sup l(x)_{(a)} + B(r) sup l(x)_{(b)},  A(r) = lambda r/(1+r),  B(r) = lambda/(lambda+r),
where the suprema are over the predecessors of levels h-1 and h-2 (sinks send nothing). Without the errors:
- h = 1: l <= A(r) <= lambda(n-1)/n <= 1-1/(2n).
- h = 2: a predecessor x in (a) has r(x) <= lambda r (if t_j >= 2, then zeta(x) = zeta and R(x) <= lambda R; if t_j = 1, then zeta(x) = zeta+1, R(x) = R-1), so l(x) <= A(lambda r) <= lambda^2 r/(1+r), and
  l(w) <= lambda^3r^2/(1+r)^2+1-r/(lambda+r) <= 1, because lambda^3 r(lambda+r) <= lambda^4 r(1+r) and lambda^4 r/(1+r) <= lambda^4(n-1)/n <= 1.
- h = 3: l <= A(r)+B(r)(1-1/(2n)) <= lambda(1+r-1/(2n))/(1+r) <= lambda(1-1/(2n^2)) <= 1-1/(4n^2).
- h = 4: l <= A(r)(1-1/(4n^2))+B(r) = 1-r/(lambda+r)+lambda(1-1/(4n^2))r/(1+r) <= 1, because lambda(lambda+r)(1-1/(4n^2)) <= lambda^2(1-1/(4n^2))(1+r) <= 1+r.
- h = 5: only (b) with predecessors of level 3 occurs, so l <= B(r) <= 1.
With the errors all loads are <= 1+eps, eps = O_d(lambda^{-m/d}), and eps|D_m| <= eps(2m+1)^d < 1 for m >= m_0. []

## 4. Lemma 2: re-linking in a ball
Let M be large, N = floor(M/(8d)), Q = B_M, D = {-N,...,N}^d, e^1 = (N,0,...,0), e^2 = (N,1,0,...,0).

> **Lemma 2.** For every d >= 2 there are C_1, M_1 such that for M >= M_1 and every path s that starts outside Q and visits B_{M-1} there is a set A in Q \ D with |A| <= C_1 M^{d-1} log M such that (a) or (b) holds.
> (a) For every path r in D from e^1 to e^2 there is a path s^r with the same first and last sites as s, s^r \ Q = s \ Q, s^r cap D = r, s^r cap (Q\D) = A.
> (b) s ends in Q, and for every path r in D that starts at e^1 there is a path s^r with the same first site as s, s^r \ Q = s \ Q, s^r cap D = r, s^r cap (Q\D) = A, which ends with r.
> In both cases every step of s with an end outside Q is a step of s^r.

**4.1 Connectivity.** H_m = L_m cup L_{m-1}. For z in Z^{d-1}, |z| <= m-2, let col_m(z) = {(m-|z|,z),(m-1-|z|,z)}, a pair of neighbours in H_m. *Let z^1, z^2 be neighbours in Z^{d-1}, |z^j| <= m/2, m >= 4, and let Z be the union of none, one or both of
col_m(z^1), col_m(z^2). Then H_m \ Z is connected.* Proof. Sites of Z have first coordinate > 0. A site of H_m with x_1 <= 0 is joined in H_m cap {x_1 <= 0} to -(m-1)e_1: from L_m go to L_{m-1} by lowering a |x_k|, k >= 2 (or from -me_1 to -(m-1)e_1); in L_{m-1}, while some x_k != 0, k >= 2, do the steps
x -> x-e_1 -> x-e_1-sg(x_k)e_k. The sites with x_1 > 0 form the pairs col_m(z), |z| <= m-2, and the sites (1,z), |z| = m-1; the latter are neighbours of (0,z). If z, z+f are neighbours in Z^{d-1} and |z+f| = |z|+1 <= m-1, then the site of L_{m-1} over z is a neighbour of the site of L_m over z+f. So it is enough
to go in Z^{d-1} from any z with |z| <= m-1 that is not removed to a point of norm m-1 without meeting a removed point. For d = 2 go away from the removed points (they are one or two consecutive integers). For d >= 3 take the rays from z in the directions sg(z_2)e_2 and sg(z_3)e_3 (sg(0) = 1), along which the norm grows: if both met removed points,
these would be different points at distance >= 2, but removed points have distance <= 1. []

**4.2 Pieces.** Let s be as in the lemma. A *strand* is a maximal block of consecutive sites of s in Q. As L_M contains no edges, a strand that does not visit B_{M-1} is a single site of L_M; it is kept. The other strands are *relevant*; there is at least one. Each is entered from outside through a site of L_M. If s leaves Q after
a relevant strand, its last site is another site of L_M. Remove from every relevant strand all sites except the first one and, if s leaves Q after it, the last one. The rest of s consists of disjoint paths ("pieces") that contain all sites of s outside Q and all steps of s with an end outside Q. The ends of pieces created in this way are called *live*: they are distinct sites of L_M.
*Case E:* s does not end in a relevant strand. Then we join the first site and the last site of s by a formal edge. *Case I:* s ends in a relevant strand. In Case E every component has exactly two live ends (the component of the formal edge too), in Case I the component of the first site of s has one and all others have two.
The two live ends of a component are *partners*. A pair of live ends is *valid* if they are not partners; joining a valid pair by a path merges two components, and the description of the components remains true. **(V)** Of the pairs {a,b}, {a,b'} with b != b' at least one is valid.
*State at level m:* components as above whose sites all lie outside B_{m-1}, with live ends at distinct sites of L_m. We start with a state at level M.

**4.3 Layer step.** Let a state at level m >= m_0 be given, X the set of its live ends. Go through the staircases x_0,y_1,...,y_q,x_q of S_m (Lemma 3). If all x_j are in X, then by (V) one of the pairs (x_0,x_1), (x_1,x_2) is valid, say (x_{j-1},x_j); join it by x_{j-1},y_j,x_j, and prolong the component of x_i to
y_{i+1} for i < j-1 and to y_i for i > j. If some x_g is not in X, make no link and prolong x_i in X to y_{i+1} for i < g and to y_i for i > g. Prolong every x in X on no staircase to phi(x). By Lemma 3 all new sites are distinct. The result is a state at level m-1. A site of L_m that is not live is never used, and a site phi(x) with lev(x) >= 6 is used only if x is live.

**4.4 Double layer.** Do two layer steps, from level m to m-2, with q_1 links. Let H = H_{m-1} = L_{m-1} cup L_{m-2}. Every live end at x in L_{m-2} was at a neighbour c(x) in L_{m-1} after the first step; the pair {c(x),x} is called a column. At this moment the components occupy in H only the columns and at most 3q_1 other sites, called *used* (one site
for a link of the first step, three for a link of the second), since B_{m-1} was free before. (In 4.5 a set Z is removed from H.) Let N_c be the number of columns. H is connected (4.1); choose a spanning tree that contains the edges {c(x),x}, and contract these edges. We get a tree T with degrees <= 4d-2; its marked vertices are the columns and the used sites.
*Rounds:* as long as T has at least three marked vertices, choose a vertex v at the largest distance from the root whose subtree T_v has at least three marked vertices. The subtrees of the children have at most two, so T_v has at most 8d-3. If T_v contains no used site, it contains at least three columns; among them there is one, a, from which paths in T_v without
further columns lead to two others, b and b' (connectedness), and by (V) one of these pairs is valid; join the two columns along this path. The link starts at c(x) or at x; in the first case the live end is shortened by one site. Then delete T_v from T in any case. Each round makes a link or deletes a used site. So the number q_3 of these links is
at least (N_c-2)/(8d-3)-3q_1. The links are disjoint, and we have a state at level m-2. With q = q_1+q_3 we get q >= (N_c-2)/(3(8d-3)); the number of live ends was N_0 = N_c+2q_1 and is now N_0-2q; so N_0-2 <= 24d q and
(4.1)   N_0-2q-2 <= (1-1/(12d))(N_0-2).

**4.5 The inner component (Case E).** After a number T_1 = T_1(d) of double layers, at a level m_1, the number of live ends is smaller than the number (>= c_dM^{d-1}) of the pairs {z,z+f}, f = (1,0,...,0), |z| <= M/4-1, z_2 even (coordinates of Z^{d-1} are numbered 2,...,d). So there is such a pair z^1 = z, z^2 = z+f for which the two sites
(m_1-|z^j|,z^j) of L_{m_1} are not live. All levels m used in this proof satisfy m >= M-C log M; for them the site (m-|z^j|,z^j) has i = 1 and lev >= 6, so by Lemma 3 it is on no staircase, and phi of it is (m-1-|z^j|,z^j). Introduce a new component, the *inner component*: it consists of the two rays {(t,z^j) : t >= N+4}, j = 1,2, continued by disjoint paths J_1, J_2 in {N < x_1} cup {e^1,e^2} to e^1 and
e^2, and by r. (Write z = (a,b), a in Z, b in Z^{d-2}. In the plane x_1 = N+4 change b to 0 for both rays by the same steps. Then, in the (x_1,x_2)-plane, if a >= 0 bring the first ray to x_2 = 0 at the height N+3 and the second one to x_2 = 1 at the height N+2; if a < 0 exchange the two heights. Then go down to e^1, e^2.) Its two live ends at level m are the sites
(m-|z^j|,z^j) of the rays, m <= m_1 (at the level m_1 itself these sites may be occupied; this does not matter, because sites of the inner component are used only at levels <= m_1-1, and B_{m_1-1} was free); when the level decreases, they retreat along the rays, in agreement with the rule x -> phi(x) of 4.3. If an inner live end is linked, the link meets the ray at one of the two sites of its column, the part of the ray below belongs to the component and is *dead*; dead sites are never used in layer steps (last sentence of 4.3), and in later double layers we remove them from H: Z = union
of the dead columns in H, and H \ Z is connected by 4.1. So 4.3 and 4.4 remain valid, with two more live ends.

**4.6 End.** Case E. The number of live ends is even, and it is at least 2, since it is twice the number of components. By (4.1) it is 2 after O(log M) double layers. Then there is one component, which contains everything. Do two more layer steps; no staircase has three live ends, so there are no links and no used sites. Join the two columns
by a shortest path in H \ Z. Together with the formal edge we get a cycle; without the formal edge it is a path with the first and last sites of s, which contains all pieces, the inner component and hence r, and meets D exactly in r. This is (a).
Case I. The number of live ends is odd, and after O(log M) double layers it is 1. Go from this live end to an inner neighbour in L_{m-1}, in H_{m-1} by a shortest path to {(m-1)e_1,(m-2)e_1}, down the axis to e^1 = Ne_1, and then along r. This is (b).
All sites used in Q \ D lie in B_M \ B_{M-C log M} or on the rays, J_1, J_2 or the axis; their number is at most C_1M^{d-1}log M. Nothing except r depends on r. []

## 5. Theorem 1
We follow PART 1 with l1-balls instead of cubes. As there, min T = 0, max T = 1, p_* = min{P(w_0 = 0),P(w_0 = 1)}, mu = lim EM_n/n, and 0 < mu < 1 by Lemma 3.5 of PART 1 (here P(w_0 = 1) < p_c^site is used).

**5.1 Flexible balls.** Q = v+B_M, Q° = v+B_{M-1} = set of the sites of Q all of whose neighbours lie in Q. s is flexible in Q if there is a path t != s with |t| = |s|, t_1 = s_1, W_t = W_s, t_i = s_i if s_i is not in Q°, t_i in Q° if s_i in Q°. X(s) = number of v such that s is flexible in v+B_M. As in PART 1, 3.1: flexibility in Q depends only on w on Q, on the maximal
blocks of s in Q° (without orientation), on the sites of s next to them and on whether a block contains an end of s; X(s) <= |B_M||s|. The balls with centres in one class mod (2M+1)Z^d are disjoint; so N_n >= 2^{X(s)/(2M+1)^d} for s in Pi_n (Lemma 3.2 of PART 1). Lemma 4.1, the Lagrange function Lambda(k) = mu k+eps|k-n|, 0 < eps <= lambda_0 = min(mu,1-mu)/2, the functional
Phi^h(s) = W_s-Lambda(|s|)-hX(s) on paths of all lengths from 0, its maximum L^h, its first maximiser s^h, and Lemma 4.2 of PART 1 do not change, with h <= 1/|B_M|. So it remains to prove **EX(s^h) >= c_1n for one choice of M, eps, h and all large n.**

**5.2 The gadget.** The *core* is the path (0,0),(0,1),(0,2),(1,2),(1,1),(1,0),(1,-1),(0,-1),(0,-2),(1,-2),(2,-2),(2,-1),(2,0),(2,1),(2,2),(3,2),(4,2),(4,1),(3,1),(3,0),(3,-1),(3,-2),(4,-2),(4,-1),(4,0) through all 25 sites of {0,...,4} x {-2,...,2}. *There is a path H in D from e^1 to e^2 and there are pairwise disjoint sets
N_1,...,N_J in D, J >= c_dM^d, such that N_j consists of a 5 x 5 square B_j parallel to the (x_1,x_2)-plane and all its neighbours, and H cap N_j consists of B_j and the two sites x_j-e_1, y_j+e_1, where x_j, y_j are the middle sites of the left and right sides; H passes B_j along a translate of the core.*
Construction. Let g be the largest even number with 8g <= N-8. For z in {8,16,...,8g}^{d-1} the row of z is the segment {(t,z) : |t| <= N-8} in which the parts 8i+2 <= t <= 8i+6, |8i| <= N-24, are replaced by cores. Order the points z along a Hamiltonian path of the grid from z' = (8,...,8) to a point z''; there are g^{d-1} points, an even number. Go through the first row from
right to left, through the second one from left to right, and so on, with straight connections of length 8 in the planes x_1 = -(N-8) and x_1 = N-8 alternately; the last row ends on the right. Start: from e^1 along (t,0) to x_1 = N-4, there from 0 to z' by raising coordinates, then down to (N-8,z'). End: from (N-8,z'') up to x_1 = N-2, there from z'' to (1,0,...,0), lowering the
coordinates 3,...,d to 0 first and then the coordinate 2 to 1, then to e^2. These parts are disjoint, since z'' is not in {0,...,8}^{d-1} and the last path does not meet 0.
**Let eta = 1 on H and eta = 0 on B_M \ H.** Then |H| >= kappa_d|B_M| for large M with kappa_d > 0 depending only on d. For a path s from 0 that visits v+B_{M-1}, 0 not in Q = v+B_M, let s* be the path of Lemma 2 (translated) for r = H. Then s* \ Q = s \ Q, H is in s*, |s* cap (Q\H)| <= omega_M := C_1M^{d-1}log M, and X(s*), X(s), computed in environments that agree outside Q, differ by at most (4M+1)^d:
a ball that does not meet Q sees the same blocks and the same ends (in (b) both last sites are in Q).

**5.3 Constants.** mu -> beta = (1-mu)kappa_d/4, eps = min{lambda_0,(1-mu)kappa_d/8} -> M large -> h = min{(4M+1)^{-d}, eps/(100|B_M|)}. M is so large that J > (omega_M+1)/lambda_0+1, (1-mu)kappa_d|B_M|/2 > omega_M+3 and |L_M| <= beta|B_M|/4.

**Lemma 4.** Let 0 not in Q, w = eta on Q. Every maximiser s of Phi^h that visits Q° is flexible in Q.
*Proof.* Let g = |H\s|, z = |s cap (Q\H)|, e = |s* cap (Q\H)| <= omega_M. Then W_{s*}-W_s = g and |s*|-|s| = g+e-z. By (4.1) of PART 1 (a site costs between lambda_0 and 1-lambda_0, lambda_0 <= 1/4) W_{s*}-Lambda(|s*|)-W_s+Lambda(|s|) >= lambda_0(g+z)-e. Since s is a maximiser, lambda_0(g+z) <= omega_M+1. By the choice of J there is j such that N_j contains no site of H\s and of
s cap (Q\H) and not the last site of s. So s cap N_j = H cap N_j. The only sites of s outside B_j that are neighbours of B_j are x_j-e_1 and y_j+e_1, and each has one neighbour in B_j; so s cap B_j is one block of consecutive sites, from x_j to y_j or back, through all 25 sites. Its image under the reflection of the square in the line through x_j and y_j is another such block, with the same weight 25. So s is flexible in Q. []

**Lemma 5.** Let 0 not in Q, let s be a maximiser of Phi^h(.,w) that visits Q° and satisfies (5.1) W_Q(s)-mu|s cap Q| <= beta|Q|, W_Q(s) = sum of w over s cap Q. Let w' = eta on Q, w' = w elsewhere. Then every maximiser of Phi^h(.,w') visits Q° and is flexible in Q.
*Proof.* |s*|-|s| = |H|+e-|s cap Q| has absolute value <= |Q|, and Lambda(l)-Lambda(k) <= mu(l-k)+eps|l-k|. So Phi^h(s*,w')-Phi^h(s,w) >= |H|-W_Q(s)-mu(|H|+e-|s cap Q|)-eps|Q|-1 >= (1-mu)kappa_d|Q|-beta|Q|-omega_M-eps|Q|-1 >= (1-mu)kappa_d|Q|/2-omega_M-1 > 2. If a path t does not visit Q°, then t cap Q is in v+L_M, where w' = 0 <= w; so W'_t <= W_t and
Phi^h(t,w') <= Phi^h(t,w)+h(4M+1)^d <= L^h(w)+1 < L^h(w'). So t is not a maximiser for w'. The rest is Lemma 4. []

**Lemma 6.** If W_s-mu|s| <= beta|s|/4, then at least beta|s|/2 of the balls Q = v+B_M are such that s visits Q° and (5.1) holds.
*Proof.* Let V be the set of the balls with s cap Q° not empty; |V| >= |s| (take v in s). Let O be the set of those with (5.1), V' = V \ O. Then |B_M|(W_s-mu|s|) = sum_v (W_Q(s)-mu|s cap Q|). The terms of V' are > beta|B_M|, those of O are >= -mu|B_M|, and the others have s cap Q in v+L_M, so their sum is >= -|L_M||s| >= -beta|B_M||s|/4.
So beta|V'| <= beta|s|/2+mu|O|, and |s| <= |V'|+|O| gives |s|/2 <= (1+mu/beta)|O|, |O| >= beta|s|/(2(beta+mu)) >= beta|s|/2. []

**5.4 End.** As in Lemma 7.2 of PART 1 (its proof uses only h|B_M| <= eps/100 and the concentration estimate), with probability tending to 1, n/2 <= |s^h| <= 2n and W_{s^h}-mu|s^h| <= beta|s^h|/4. For a ball Q with 0 not in Q let O_Q be the event that s^h visits Q° and satisfies (5.1), and F_Q the event that every maximiser of Phi^h(.,w) is flexible in Q. By Lemma 5, w in O_Q implies (eta on Q, w outside Q) in F_Q. The event
that (eta on Q, w outside Q) is in F_Q does not depend on w on Q and contains O_Q; so P(F_Q) >= P(w = eta on Q)P(O_Q) >= p_*^{|B_M|}P(O_Q). Summing over Q (all but |B_M| balls do not contain 0) and using Lemma 6, EX(s^h) >= p_*^{|B_M|}(P(...)beta n/4-|B_M|) >= c_1n for large n. By Lemma 4.2 (iii) and Lemma 4.1 of PART 1 there is c > 0 such that, with probability >= 1-e^{-cn},
X(s) >= (c_1/8)n for every s in Pi_n. Pigeonhole over the (2M+1)^d classes of disjoint balls gives Theorem 1', and N_n >= 2^{X(s)/(2M+1)^d} gives Theorem 1. **[]**

## 6. What this gives for the question of the sheet, and what stays open
1. The conjecture (exponential count with exponential probability) holds in every dimension d >= 2 for all finite laws with P(w_0 = max) < p_c^site(Z^d); every maximal path can be changed in linearly many disjoint balls.
2. Open: the laws with P(w_0 = max) >= p_c^site(Z^d), except for d = 2 and P(max) >= 1-q_0 (part 2 of the earlier target). There mu = 1 when the top value percolates; the resampling of Section 5 does not apply.
3. Lemma 2 may be useful there: it uses only O(M^{d-1} log M) sites near the boundary of the ball and works for any path.

## 7. Literature
Method of Section 5: PART 1 (credit there: van den Berg-Kesten, Andjel-Vares, Jacquet, Nakajima). Menger's theorem and max-flow with integral capacities are standard. That a perfect matching of the complete graph on a hypercube extends to a Hamiltonian cycle (Fink, J. Combin. Theory Ser. B 97 (2007)) is the nearest known statement
on re-linking with prescribed outside pairs; it is not used. No paper on maximal self-avoiding paths of fixed length treats this question (sweep of 21 December 2026, catalog/recheck/sweep2_F.md). Verdict for Theorems 1, 1', Lemmas 2, 3: NEW AS FAR AS WE CAN TELL.

## 8. Where to attack
1. Lemma 3, (3.1): the predecessors of w, cases (a), (b), the two predecessors when w_j = 0, and the passage from loads <= 1+eps to disjoint paths.
2. 4.3: a staircase with a gap needs no link; the new sites are distinct; sites of L_m that are not live are not used.
3. 4.4: a used site can block a subtree, but then a link was made in the same double layer; the count q >= (N_c-2)/(3(8d-3)).
4. 4.5: the inner component retreats while the others advance; dead rays; the choice of the free pair of rays depends on s, but D, H, e^1, e^2 do not.
5. 4.2, Case E: the formal edge prevents that the two ends of s are joined too early.
6. Section 5: only the radius M is large; s* is built from the maximiser in the new environment, for which nothing is known except that it visits Q°.
Test: `code_A/relink_ball.py` carries out Lemmas 2 and 3 for d = 2, 3 (M = 60, all sites of L_M live, also densities 0.9, 0.6, 0.4, random and neighbouring partners, both cases) and for d = 4 (M = 38, about 1200 live ends),
and checks disjointness and the single path: no failure. `code_A/chains_orthant.cpp` looks for the chains of Lemma 3 among the sites with x >= 0 for d <= 6: found for d = 5, m = 24 and d = 6, m = 32, 38, not for all sites for d = 6, m = 26; so m_0 is really needed.

## 9. Proposed text for the sheet (LaTeX)
\begin{quote}
\textbf{Theorem (top value not percolating).} Let $d\ge2$ and let the law of $\omega_0$ have finite support with $\mathbb P(\omega_0=\max\Theta)<p_c^{\rm site}(\mathbb Z^d)$. Then there is $\delta>0$ with $\mathbb P(|\Pi^{(n)}_{\max}|\le 2^{\delta n})\le e^{-\delta n}$ for all large $n$. Moreover, except on such an event, every maximal path can be changed, with the same length and weight, in at least $\delta n$ disjoint balls of a fixed radius.
\end{quote}
\emph{Proof in brief.} As in the planar case, with the ball $Q=\{|x|_1\le M\}$ instead of a square. The new point is a deterministic lemma for every $d\ge2$: the parts of any path outside $Q$ can be re-linked inside $\{M-C\log M\le|x|_1\le M\}$ so that a prescribed path in the middle of $Q$ can be inserted. The ends of the parts move inwards, layer by layer, by lowering the largest coordinate. Two ends compete only where two coordinates are nearly equal and largest;
there a max-flow argument gives each such site a private staircase with at least three sites, on which one link between ends of different parts, or one free site, removes the conflict. In two consecutive layers a spanning tree gives disjoint links for a fixed proportion of the ends, always between different parts; so $O(\log M)$ layers suffice.
\emph{Open:} laws whose top value has probability $\ge p_c^{\rm site}$ (for $d=2$: between $p_c^{\rm site}$ and $1-q_0$).

---

## Errata after the audit (22 December 2026, 14:21 PT)

Hostile audit A (`audit_hostile_A.md`) and blind reconstruction A (`blind_reconstruction_A.md`, level 1) found no gap. No statement about paths and no proof changes. Read the text above (md5 47b24ea5a558925e629a5688e8b11be0) with these corrections.

- **F1 (Section 1; found by both checks).** T is the finite set of the values that w_0 takes with positive probability. If T could contain values of probability zero, the hypothesis P(w_0 = max T) < p_c^site(Z^d) could be empty.
- **F2 (Section 6, item 2, and "Open" in Section 9).** Open are: for d >= 3 the laws with p_c^site(Z^d) <= P(w_0 = max) < 1. In the plane nothing is open any more: `targets/saw-maximal-paths-2`, parts 3 and 4, settle every finite law with P(w_0 = max) >= p_c^site(Z^2). For d >= 3 and P(w_0 = max) > p_c^site(Z^d) a weaker form is proved in `targets/saw-maximal-paths-4`.
- **F3 (Section 9).** (i) "Can be changed" is to be defined as in Section 5.1. (ii) The re-linked path also uses O(M) sites on two rays or on the axis, outside the layer {M-C log M <= |x|_1 <= M}. (iii) Not the largest coordinate is lowered, but the largest absolute value of a coordinate. The text on the sheet has these changes.
- Optional remarks of the audit: in Lemma 3 (ii) one has 1 <= lev(x') <= 5; s* and s may have different numbers of sites in Section 5, only the reflected block keeps the number of sites and the weight; the model without weights for Theorem 1' is Kesten's pattern theorem (J. Math. Phys. 4 (1963), no. 7, 960-969).
