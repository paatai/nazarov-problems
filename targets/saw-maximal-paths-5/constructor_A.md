Curated by Paata Ivanisvili

# N210: the critical value and a neighbourhood above it, in every dimension

Constructor report, 22 December 2026, 14:35-15:05 PT. One author (the coordinator). Uses Claim M of `saw-maximal-paths-2/constructor_A_part5.md` (every d >= 2, p_c <= p < 1: the conjecture follows from the one-box property (Pl)); everything else is proved here or quoted.

**Status: PROVED, not yet audited.** For every d >= 2 there is kappa(d) > 0 such that the conjecture on the number of maximal paths holds for every law with finite support and p_c <= P(w_0 = max) <= p_c + kappa(d), where p_c = p_c^site(Z^d). The critical value is included and nothing is assumed about theta(p_c). kappa(d) is not explicit.

## 1. Statements

Z^d, d >= 2, nearest neighbour edges; |.|_1 and |.|_inf are the norms; B_n = {|x|_inf <= n}, ∂B_n = {|x|_inf = n}, B(x,m) = x+B_m. For a set S let N(S) be the set of the sites outside S with a neighbour in S, N[S] = S u N(S). Sites are open with probability p, independently.

**Rooms.** Let u, v be neighbours, e = v-u, f a unit vector orthogonal to e, c in {-2,-1,0}. The *room* is
 U_{f,c}(u,v) = {u+ae+kf : (a,k) in {0,1}x{1,2} u {c,...,c+3}x{3,...,6}} (20 sites).
A *passage* is a path from u to v whose other sites, at least one, are in the room. There are at least two longest passages. (All 20 sites are used; by enumeration there are 6, 4, 6 longest passages for c = -2, -1, 0, `code_A/room_check.py`. By hand: they correspond to the Hamiltonian cycles of a 4x4 square that use a given edge of the side.) Exchange of u and v turns c into -2-c.

**Good steps.** Two open neighbours u, v form a *good* edge if for some f, c the set N[U_{f,c}(u,v)] contains no open sites except u and v. This depends only on the sites at |.|_inf-distance <= 7 from u.

> **Theorem 1.** For every d >= 2 there is kappa > 0 such that for every p <= p_c+kappa there is c > 0 with
> P_p(0 is joined to ∂B_n by an open path without good edges) <= e^{-cn}, n >= 1.
>
> **Theorem 2.** For every d >= 2 the conclusion of Claim L (P(N_n <= 2^{delta n}) <= e^{-delta n} for large n) holds for every law with finite support and p_c <= P(w_0 = max) <= p_c+kappa. For p_c < p <= p_c+kappa the number N_n of the open self-avoiding paths with n sites from 0 satisfies P(1 <= N_n <= 2^{delta n}) <= e^{-delta n}.

*Theorem 1 implies Theorem 2.* We verify (Pl) of `constructor_A_part5.md`, 5.2. Let p_c <= p <= p_c+kappa, b an M-box, and suppose that a path s starts and ends outside b*, visits b, is open in b*, and has no step (u,v) with a set U as in (Pl). Let z in b be a site of s and follow s from z until it is for the first time at distance < 10 from the complement of b*. This part of s is an open path from z to ∂B(z,M) at least (M >= 10), and none of its edges is good, since for a good edge the room U has all properties required in (Pl): U and its neighbours are in b*, the only open sites in N[U] are u and v, both have a neighbour in U, and there are two longest passages. By Theorem 1 the probability of this is at most |b|e^{-cM} -> 0 as M -> infinity. So (Pl) holds with probability >= 1-pi for M >= M(pi), and Claim M applies. []

**Idea of Theorem 1.** Delete good edges from the graph of the open sites, each with probability s. This is a diminishment in the sense of Aizenman and Grimmett (1991). If it is essential, the critical value of the diminished process is strictly larger than p_c, and below its critical value connections decay exponentially. The delicate point is the combinatorial lemma (a pivotal site can be turned into a pivotal good edge by a local change); for general enhancements it is open (Balister, Bollobas, Riordan 2014). For the rooms above it has a short proof (Section 3): cut the path from 0 at its first site at distance 2 from an empty box and the path to ∂B_n at its last such site; then the box and its outer layer are empty and have only two contacts, and the few possible positions of the two contacts can be listed.

## 2. The differential inequality

Let omega in {0,1}^{Z^d} be the configuration of open sites (product measure, density p) and, independently, let A_e, e an edge, be independent with P(A_e = 1) = s. Let H = H(omega,A) be the graph of the open sites with all edges between open neighbours except the good edges with A_e = 1. Let
 theta_n(p,s) = P(0 is joined to ∂B_n by a path of H in B_n).
The event depends on the sites of B_{n+7} and the edges of B_n.

*Monotonicity.* If a site is opened, all edges of H stay in H: an edge that is not good stays not good, an edge that was in H although it is good (A_e = 0) stays. So the event is increasing in omega. It is decreasing in A.

A site x is *pivotal* if the event holds for omega_x = 1 and not for omega_x = 0 (rest fixed). An edge e is *pivotal* if the event holds for A_e = 0 and not for A_e = 1; then e is good. By Russo's formula
 (2.1) d theta_n/dp = sum_x P(x is pivotal), -d theta_n/ds = sum_e P(e is pivotal) (x in B_{n+7}, e in B_n).

> **Lemma 1 (local change).** There are T = T(d) and n_0(d) such that for n >= n_0, every x in B_{n+7} and every (omega,A) for which x is pivotal, there is (omega',A') which differs from (omega,A) only in the sites and edges of B(x,T) and for which some edge of B(x,T) is pivotal.

*Consequence.* Let 0 < p_1 < p_2 < 1. For p in [p_1,p_2], s in [1/4,1/2] every configuration of the sites and edges of B(x,T) has probability at least some eta > 0. The map of Lemma 1 has at most 2^{|B(x,T)|(1+d)} preimages for each image, so P(x is pivotal) <= C sum_{e in B(x,T)}P(e is pivotal), and by (2.1)
 (2.2) d theta_n/dp <= C'·(-d theta_n/ds) on [p_1,p_2]x[1/4,1/2], n >= n_0,
with C' >= 1 independent of n.

*Proof of Theorem 1 from (2.2).* For p < p_c use theta_n(p,1) <= theta_n(p,0) = P_p(0 <-> ∂B_n) and the exponential decay below p_c (Menshikov; Aizenman and Barsky). Let p_1 = p_c/2, p_2 = (1+p_c)/2 and K = min{1/(4C'), p_c/4, (1-p_c)/4}, kappa = K/2. Let p_c <= p <= p_c+kappa. On the segment (p-tK, 1/2-t/4), 0 <= t <= 1, the derivative of theta_n is -K d_p theta_n-(1/4)d_s theta_n >= (-K+1/(4C'))d_p theta_n >= 0. So
 theta_n(p,1) <= theta_n(p,1/2) <= theta_n(p-K,1/4) <= theta_n(p-K,0) = P_{p-K}(0 <-> ∂B_n) <= e^{-cn},
because p-K <= p_c-K/2 < p_c; for n < n_0 the bound holds after a change of c (the probability is < 1). And theta_n(p,1) is the probability that 0 is joined to ∂B_n by an open path without good edges. []

## 3. Proof of Lemma 1

**3.1 Boxes.** Let B = prod_i[l_i,r_i] be a box with r_i-l_i >= 20 for all i. For y in Z^d let v(y) be its nearest point in B (coordinate by coordinate) and dist(y) = |y-v(y)|_1. For v in B let I(v) be the set of the unit vectors iota with v+iota not in B; I(v) does not contain iota and -iota.
(a) The sites at distance 1 are the sites g = v+iota, v in B, iota in I(v). The only neighbour of g in B is v.
(b) The sites at distance 2 are y = v+2iota and y = v+iota+kappa, iota, kappa in I(v), iota != ±kappa. Write S_y = {iota}, resp. {iota,kappa}. The neighbours of y in N[B] are exactly the sites v+iota, iota in S_y. A site y at distance 2 is determined by v(y) and S_y.
(Moving a point by a unit vector changes one coordinate; so the distance changes by 1, or it stays the same and then v(y) changes. For a neighbour y' of y at distance 1 the distance is smaller, so v(y') = v(y), and one of the excess coordinates is reduced by 1.)

> **Lemma 2.** Let v != v' be sites of B. There are a shortest path gamma of Z^d from v to v' in B, a step (w,w') of gamma and a room U = U_{f,c}(w,w') contained in B with U n gamma empty and N(U) n gamma = {w,w'}.

*Proof.* A shortest path in B changes the coordinates monotonically; every order of the moves is allowed, and all such paths are in B. In all cases the step is the first step (w,w') = (v,v+e).
(1) *v_j = v'_j for some j.* Let f = ±e_j be such that v+kf in B for 0 <= k <= 6 (possible as r_j-l_j >= 20). Let e be any allowed first move. As v, v+e in B and the side is >= 20, v-2e in B or v+3e in B; take c = -2 or c = 0 accordingly. Then U is in B. All sites of gamma have j-th coordinate v_j, all sites of U have the j-th coordinates v_j±k, k >= 1. So a site of gamma that has a neighbour in U is v or v+e.
(2) *All coordinates of v and v' differ.* After reflections v_i < v'_i for all i. (2a) If v_j-6 >= l_j for some j, take f = -e_j, any first move e = e_i, i != j, and c as in (1). The j-th coordinates are >= v_j on gamma and <= v_j-1 on U; the same argument applies. (2b) If v'_j+6 <= r_j for some j, exchange v and v'. (2c) Otherwise v_i <= l_i+5 and v'_i >= r_i-5, so v'_i-v_i >= 10 for all i. Let gamma make first all moves in coordinate 1 and at the very end the moves in coordinate 2, e = e_1, f = e_2, c = 0. U has first coordinates v_1,...,v_1+3 and is in B. A site of gamma has second coordinate v_2, and then the argument of (1) applies, or first coordinate v'_1 >= v_1+10, and then it is not in N[U]. []

**3.2 The main step.**

> **Lemma 3.** Let a, b be two different sites at distance 2 from B, not neighbours of each other. There is a finite set gamma in N[B] such that, if a, b and the sites of gamma are open and all other sites at distance <= 2 from B are closed, then:
> (i) the graph of the open sites at distance <= 2 from B is a path a, gamma_1, ..., gamma_m, b (m >= 1), without further edges between these sites;
> (ii) one of the edges of this path is good.

*Proof.* Let v = v(a), v' = v(b).

*Case I: v != v'.* Take iota in S_a, kappa in S_b, g = v+iota, g' = v'+kappa. By (b) g is not a neighbour of b and g' not of a; g != g' as v(g) = v != v' = v(g').
*I.1: g and g' are neighbours.* Then iota = kappa and |v-v'|_1 = 1. (g leaves the range of B exactly in the coordinate i of iota, g' exactly in the coordinate k of kappa. If i != k they differ in both coordinates; if i = k and iota = -kappa they differ by more than 20.) Let gamma = (g,g'). The path is a, g, g', b, and there are no further edges (a and b are not neighbours). Let e = v'-v = g'-g, f = -iota; choose c = -2 or 0 such that v+ae in B for all a in {c,...,c+3}. The sites of U = U_{f,c}(g,g') are g+ae-k iota = v+ae-(k-1)iota, 1 <= k <= 6. They are in B, because v is on the face of B in the direction iota and the side is >= 20. So N[U] is in N[B], where only g and g' are open. So the edge (g,g') is good.
*I.2: g and g' are not neighbours.* Take the path gamma^0 from v to v', the step (w,w') and U of Lemma 2, and gamma = (g,gamma^0,g'). By (a) the only neighbour of g in B is v, and that of g' is v'. A shortest path has no chords. So (i) holds. U is in B, and N[U] is in N[B]. The open sites in N[B] are g, g' and those of gamma^0. The only neighbour of g in B is v, which is not in U, so g is not in N[U]; the same for g'. So (w,w') is good.

*Case II: v = v'.* Then S_a != S_b.
*II.1: neither of the sets S_a, S_b contains the other.* Take iota in S_a\S_b, kappa in S_b\S_a, g = v+iota, g' = v+kappa, gamma = (g,v,g'). iota != -kappa, as both are in I(v). By (b) a is a neighbour of g and not of g', b of g' and not of g; a and b are not neighbours of v; g and g' are not neighbours. So (i) holds. Step (g,v): e = -iota, f = -kappa, c = 0. The sites of U are v+(1-a)iota-k kappa with (a,k) in {0,1}x{1,2} u {0,...,3}x{3,...,6}. For a = 0 they are in N(B) (their projection is v-k kappa in B), otherwise in B. The open sites at distance <= 2 from B are a, g, v, g', b. By (b) the neighbours of a and b in N[B] are of the form v+iota', iota' in I(v); these are not in U. g' = v+kappa has the kappa-coefficient 1, the sites of U have kappa-coefficients <= -1; so g' is not in N[U]. a, b, g', g, v are not in U. So the open sites in N[U] are g and v only, and the edge (g,v) is good.
*II.2: one of them contains the other.* The sets have at most two elements, so one of them is {iota} and the other one {iota,kappa}. Let y = v+2iota and y' = v+iota+kappa be the corresponding sites ({y,y'} = {a,b}), g = v+iota, gamma = (g). The path is y, g, y'; y and y' are not neighbours. Consider the edge (g,y'): e = kappa, f = -iota, c = -2. The sites of U are v+a kappa-(k-1)iota with (a,k) in {0,1}x{1,2} u {-2,...,1}x{3,...,6}; those with a = 1 are in N(B), the others in B. The only open site in N[B] is g, and g is not in U. The neighbour of y in N[B] is g, not in U. So the open sites in N[U] are among g and y', and (g,y') is good.
(It is the last edge of the path if b = y', and the first one if a = y'.) []

**3.3 Proof of Lemma 1, x far from 0 and from ∂B_n.** Let T = 100, n large, x pivotal for (omega,A); omega^1, omega^0 are omega with x open, x closed.

*Step 1: A = 0 near x.* Let A^0 be A with the value 0 for all edges of B(x,T). By monotonicity the event holds for (omega^1,A^0). If it holds for (omega^0,A^0), change A into A^0 edge by edge (omega^0 fixed); at some moment the event starts to hold, and the edge changed at this moment is pivotal: done. So assume that the event does not hold for (omega^0,A^0). Then x in B_n (if x is not in B_n, the value omega_x matters only for the goodness of edges in B(x,8), which are not deleted for A^0). Inside B(x,T) the graph H(.,A^0) is now the graph of the open sites with all edges.

*Step 2: two arms.* Let 13 <= |x|_inf <= n-13 and B = B(x,10); so 0 and ∂B_n have distance >= 3 from B. There is a path from 0 to ∂B_n in H(omega^1,A^0), inside B_n. The edges whose goodness depends on omega_x are in B(x,8), where A^0 = 0; so apart from the edges at x the graphs H(omega^1,A^0) and H(omega^0,A^0) are equal, and the path visits x. Let alpha be its part before x and beta its part after x. Let V_0 be the set of the sites joined to 0 in H(omega^0,A^0), V_1 the set of the sites joined to ∂B_n, inside B_n. Then alpha in V_0, beta in V_1, and V_0, V_1 are disjoint and not joined by an edge of H(omega^0,A^0). Let a be the first site of alpha with dist(a) <= 2 and b the last site of beta with dist(b) <= 2. They exist (x in B), and dist(a) = dist(b) = 2, because the distance changes by at most 1 along a path. a != b, and a and b are not neighbours, because all edges between open sites near x are in H(omega^0,A^0). Let alpha' be the part of alpha up to a, beta' the part of beta from b on. All sites of alpha' except a and of beta' except b have distance >= 3 from B.

*Step 3: the change.* Take gamma from Lemma 3. omega' is omega with the sites of gamma open and all other sites at distance <= 2 from B, except a and b, closed. Let e_0 be the good edge of Lemma 3; it is good for omega'. Let Gamma_a and Gamma_b be the sets of the sites of gamma that come before and after e_0 on the path a, gamma_1, ..., gamma_m, b (one of them may be empty). A' = A^0, and the value of A'_{e_0} is irrelevant. The changed sites are in B(x,12), so the edges whose goodness may have changed are in B(x,20), where A^0 = 0.

*Claim: e_0 is pivotal for (omega',A').* (1) If A'_{e_0} = 0, the path alpha', gamma, beta' is in H(omega',A'): its sites are open (those of alpha', beta' outside B(x,12) are unchanged, and those inside B(x,12) at distance >= 3 are unchanged). Its edges in B(x,T) are present; its other edges were present in H(omega^1,A^0) and their status has not changed. So 0 is joined to ∂B_n.
(2) Let A'_{e_0} = 1, so e_0 is deleted. Let V_0' be the set of the sites of V_0 at distance >= 3 from B, together with a. We show that the cluster of 0 is contained in V_0' u Gamma_a. It starts in V_0' (0 is in V_0'). All sites that are open for omega' and not in gamma are open for omega^0 (x is in B, so it is closed for omega' or in gamma), and they are a, b or at distance >= 3 from B. Suppose that y in V_0' u Gamma_a is joined by an edge of the diminished graph to an open site y' not in V_0' u Gamma_a.
 - *y in V_0', y' not in gamma.* y' is not in V_0: if y' = b, because b is in V_1; otherwise y' != a has distance >= 3 and is not in V_0'. Both sites are open for omega^0, so the edge yy' is not in H(omega^0,A^0). So it is not in B(x,T), it is good for omega^0, and its A-value is 1. Its goodness and its A-value are the same for (omega',A'), so it is deleted there as well: contradiction.
 - *y in V_0', y' in Gamma_b.* y has a neighbour in N[B], so dist(y) <= 2 and y = a. By Lemma 3 (i) y' = gamma_1; as gamma_1 is in Gamma_b, the edge (a,gamma_1) is e_0: contradiction.
 - *y in Gamma_a, y' in Gamma_b.* By Lemma 3 (i) yy' = e_0: contradiction.
 - *y in Gamma_a, y' not in gamma.* dist(y') <= 2, and y' != a, so y' = b. By Lemma 3 (i) y = gamma_m; as gamma_m is in Gamma_a, the edge (gamma_m,b) is e_0: contradiction.
 This set contains no site of ∂B_n, since V_0 does not and gamma is far from ∂B_n. So the event does not hold. []

**3.4 x near 0.** Let |x|_inf <= 12. After Step 1 the event holds for (omega^1,A^0) and not for (omega^0,A^0). Let B = B(0,30), let beta be a path of H(omega^1,A^0) from 0 to ∂B_n, b its last site with dist(b) <= 2 (dist to this B), beta' the part from b on, v' = v(b), g' in N(b) n N(B). v' != 0. By Lemma 2 there are a shortest path gamma^0 from 0 to v' in B, a step (w,w') and a room in B. Let omega' be omega with the sites of gamma^0 and g' open and all other sites at distance <= 2 from B, except b, closed. As in I.2 the open sites at distance <= 2 from B form a path from 0 to b without further edges, and (w,w') is good. As in 3.3 it is pivotal: if it is deleted, the cluster of 0 is the part of gamma^0 before it. The changes are in B(0,32), and all edges whose goodness may change are in B(0,40), which is contained in B(x,T).

**3.5 x near ∂B_n.** Let x in B_n, |x|_inf >= n-12, n >= 200. After Step 1 the event holds for (omega^1,A^0) and not for (omega^0,A^0). Let B be a box contained in B_n with all sides r_i-l_i = 40, x in B, and with r_i = n (or l_i = -n) for some i; say r_1 = n. A path of H(omega^1,A^0) from 0 to ∂B_n, stopped at its first site on ∂B_n, visits x. Let alpha be its part before x, a its first site with dist(a) <= 2, v = v(a), g = v+iota, iota in S_a. a is not on ∂B_n, and it is in B_n. So for every coordinate j with r_j = n we have a_j <= n-1, hence v_j <= n-1, and iota != e_j; the same for l_j = -n. If r_j < n and v_j = r_j, then g_j <= a_j <= n-1. So neither v nor g is on ∂B_n. Let v' = v with the first coordinate replaced by n, gamma^0 the straight path from v to v' (at least one step; only v' is on ∂B_n). By Lemma 2, case (1) (d >= 2), there are a room in B and a good step (w,w') of gamma^0, if g, gamma^0 are open and all other sites of Z^d at distance <= 2 from B, except a, are closed (some of these sites are outside B_n; this is allowed, x in Lemma 1 and the changes range over B_{n+7}). Let omega' be this configuration. As in 3.3, the path alpha' (up to a), g, gamma^0 joins 0 to ∂B_n, and if (w,w') is deleted, the cluster of 0 inside B_n is contained in V_0' u {g} u (part of gamma^0 up to w), without sites of ∂B_n. So (w,w') is pivotal. The changes and the edges whose goodness may change are in B(x,60).

3.3-3.5 prove Lemma 1, with T = 100. []

## 4. Checks, dependencies, literature

1. *Quoted:* Claim M (reduction to (Pl)); exponential decay below p_c for site percolation (Menshikov 1986; Aizenman and Barsky 1987; also Duminil-Copin and Tassion 2016); Russo's formula.
2. *Where p_c <= p matters:* only in Claim M. Theorem 1 holds for all p <= p_c+kappa.
3. *What is not claimed:* an explicit kappa; anything for p > p_c+kappa. For p close to 1 Theorem 1 is false for this definition of good edges (good edges are rare).
4. *Literature:* Aizenman and Grimmett, J. Stat. Phys. 63 (1991), 817-835 (enhancements, differential inequality); Balister, Bollobas and Riordan, arXiv:1402.0834 (the combinatorial lemma of the general theorem is not correct as stated; proofs in special cases). The scheme of Section 2 is theirs; the lemma of Section 3 is for the rooms used here.
5. *State of N210 with this result and the earlier ones:* complete for d = 2; for d >= 3 complete for P(max) <= p_c+kappa(d) and P(max) >= 1-q_0(d).

**What an auditor should attack hardest:** (b) in 3.1; Lemma 2 (2c); Lemma 3, Case II, and the open sites in N[U]; the use of the first/last site at distance 2; the cluster argument in 3.3 (2); 3.5; the direction of the inequality in the proof of Theorem 1; that the good edges of (Pl) are those of Section 1.
