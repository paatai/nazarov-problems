Curated by Paata Ivanisvili

# N210 in every dimension when the top value has probability close to 1

Constructor report, second part (first part: `constructor_A.md`, frozen). Tuesday 22 December 2026 (PT); idea saved 12:50 in `SKETCH_A2.md`.

**Status: PROVED (every d >= 2, P(w_0 = max) >= 1-q_0(d)); not yet audited.** The statement (Sat) holds for site percolation in Z^d with closed density 0 < q <= q_0(d), with an exponential rate, the confined case included. With the verified equivalence S14' the full conjecture
of N210 holds for these laws. **Not claimed:** any value of q_0(d) (it comes from a compactness argument); d >= 3 and p_c <= P(max) < 1-q_0(d).
This replaces the weaker Theorem 1(b) and Corollary 2 of `constructor_A.md`.

**Credit inside the project.** The exact surgery and the multi-valued map in boxes with given link sets (Sections 3, 4, 7) are the method of `targets/saw-maximal-paths-2/constructor_A_part4.md` (there for d = 2 and p = p_c); Lemma 5.1 is from `notes_dge3.md` there. Both are proved again here in the form that is used. New here: Lemma 5.2 (a place at a flat face)
and Lemma 6.1 (typical boxes contain closed cubes whose faces the path must approach).

## 1. Claims
**Setting.** Z^d, d >= 2, nearest neighbours; e_1,...,e_d unit vectors; |.| = maximum norm, |.|_1, |.|_2 the other norms, B(x,r) = {z : |z-x| <= r}. A path is a finite sequence s = (s_1,...,s_n) of distinct sites, successive ones being neighbours; it has n sites; its *ends* are s_1 and s_n. Sites are open with probability p = 1-q, independently.
O_n = set of the paths with n sites from s_1 = 0 all of whose sites are open, N_n = |O_n|.
- **Theorem A.** For every d >= 2 there is q_0 = q_0(d) > 0 such that for every q in (0,q_0] there are delta > 0 and n_0 with P(1 <= N_n <= 2^{delta n}) <= e^{-delta n} for all n >= n_0.
- **Corollary B.** Let d >= 2, and let (w_x) be i.i.d. on Z^d with finitely many values and P(w_0 = max) >= 1-q_0(d). There are delta > 0, n_0 such that P(N^max_n <= 2^{delta n}) <= e^{-delta n} for n >= n_0, where N^max_n is the number of the paths with n sites from 0 that maximise the sum of w.
- **Lemma C (deterministic).** Lemma 4.1 (exact surgery), Lemma 5.1 (no large empty ball without bumps and free turns), Lemma 5.2 (a place at a flat face).

*Tests* (evidence only): `code_A/surgery_test.py`, output `surgery_test.txt`: Lemma 4.1 by brute force over all open fillings in 150 random planar boxes, Lemma 5.2 for 72 random dense paths in d = 2 and 3; no failure. The room of Lemma 5.2 has exactly 4 longest passages.
Ledger: A [proved], B [proved, given S14' of `targets/saw-maximal-paths`, verified for all d >= 2 and all finite laws whose top value percolates], C [proved].

**Idea.** Compare s, in a large box Q, with all open paths in Q that have the same ends as the pieces of s. If in many boxes there is another choice with at least as many sites, we get exponentially many open paths. Otherwise the pieces of s are the unique longest choice in most boxes. Then near s there is a closed cube with a flat face, and at such a face one can attach to one
step of s a small room that touches no other site of s. Every competitor uses the room completely or not at all, so the change of the environment has no effect elsewhere. Since the number of possible places is large and each change costs a constant factor, uniqueness in most boxes has probability e^{-cn}, with a constant c that does not depend on the size of Q.

## 2. Bumps and free turns
Let s be a path and W a set of sites. A *geometric bump of s in W* is a step (u,v) of s (that is, {u,v} = {s_i,s_{i+1}}) and a unit vector e orthogonal to v-u such that u, v, u+e, v+e are in W and u+e, v+e are not in s. A *geometric free turn of s in W* is a triple x, z, x' of successive sites of s, not on a line, such that x, z, x' and z* = x+x'-z are in W and z* is not in s.

## 3. Links; the end of the path pays
Let Q be a box (a cube of K^d sites) and s a path without ends in Q. The *strands* of s in Q are the maximal blocks of successive sites of s in Q. The *link set* L_Q(s) is the set of the pairs {first site, last site} of the strands (the two may coincide). An *open filling* of a link set L in Q is a set of disjoint open paths in Q that join the pairs of L (for {x,x} the path is x). Its *size* is its number of sites; V(r) denotes the set of the sites of a filling r.
If one replaces the strands of s in Q by another open filling of L_Q(s), one gets a path with the same first and last site, which is open if s is open.

**Lemma 3.1.** Let s in O_n, and let Q_1,...,Q_m be disjoint boxes of K^d sites without ends of s such that L_{Q_j}(s) has, for each j, an open filling different from the strands of s and of at least the same size. Then N_n >= 2^{floor(m/(2K^d))}.
*Proof.* Let m' = floor(m/(2K^d)). At most K^d m' <= m/2 of the boxes contain one of the last K^d m' sites of s; choose m' others. For a subset A of these replace the strands in the boxes of A by the other fillings. The result is an open path from 0 with n+g sites, 0 <= g <= K^d m', whose last K^d m' sites are those of s. Remove its last g sites; the result is in O_n. In a box of A it differs from s, in the other chosen boxes it does not. So different A give different paths. []

## 4. Exact surgery
Let r be an open filling in Q. A *place* of r in a cube B contained in Q consists of a step (u,v) of a path of r and a finite set U of sites with U cap V(r) empty, such that U, u, v and all neighbours of U are in B and
(4.1) u and v are the only sites of V(r) that have a neighbour in U;
(4.2) there are at least two longest *passages*; a passage is a path from u to v all of whose other sites (at least one) are in U.
*Surgery at the place:* open the sites of U; close all sites outside U u {u,v} that have a neighbour in U. By (4.1) no site of V(r) is closed.

**Lemma 4.1.** Let r be the unique longest open filling of the link set L in Q, and let P_1,...,P_m be places of r in disjoint cubes B_1,...,B_m in Q. After the surgeries at all these places the longest open fillings of L in Q are exactly the fillings that one gets from r by replacing, for each a, the step (u_a,v_a) by a longest passage of P_a.
*Proof.* Let t be an open filling of L for the new configuration. The end sites of its paths belong to L, so to V(r), so not to U_a. The only sites outside U_a that are open after the surgeries and have a neighbour in U_a are u_a and v_a. So a maximal block of sites of t in U_a lies on t between u_a and v_a; there is at most one such block, since a second one would close a cycle. Replace it by the step (u_a,v_a), for every a with t cap U_a not empty.
This gives a filling t' of L in Q. Its sites are outside all U_a, so they were open before the surgeries. Hence |t'| <= |r|, with equality only for t' = r. Let g_a >= 1 be the number of sites in U_a of a longest passage. Then |t| <= |t'|+g_1+...+g_m <= |r|+g_1+...+g_m, and equality holds if and only if t' = r and t uses a longest passage in every U_a. These fillings exist and are open. []

Let Z^d be partitioned into cubes b of side M ("M-boxes"); b* is the concentric cube of side 9M, a union of 9^d M-boxes.

**Lemma 4.2.** Let Q_1,...,Q_h be disjoint boxes that are unions of M-boxes, L_a a link set in Q_a, and N >= 1. Let Omega be the event that for every a the longest open filling r_a of L_a in Q_a exists and is unique, and that there are N M-boxes b with disjoint cubes b*, each contained in one of the Q_a, such that r_a has a place in b*. Then P(Omega) <= e^{1-c_M N}, where c_M > 0 depends only on M, p, d.
*Proof.* Consider the finite space of configurations (open/closed) on the union of the Q_a. For every w in Omega fix N such M-boxes and one place for each. For a set S of m of these places let w^S be the configuration after the surgeries. (i) There are at least (N/m)^m sets S. (ii) P(w) <= C^m P(w^S), C = min(p,q)^{-(9M)^d}. (iii) *A configuration w' is of the form w^S for at most C'^m pairs (w,S) with |S| = m, C' = C'(M,d).*
The longest open fillings of the L_a for w' depend only on w'. By Lemma 4.1 every step that belongs to some but not to all of them lies in U u {u,v} for one of the places in S, and for each place in S there is such a step. So the M-boxes that contain an end of such a step are among the at most 9^d m M-boxes in the cubes b* of S, and each of these cubes contains at least one. For each of these cubes choose one of these M-boxes: at most 2^{9^d m} possible sets of chosen M-boxes; then the central M-box b of the cube: at most 9^d
possibilities for each. So there are at most (9^d 2^{9^d})^m possible sets of the m boxes b. Given this set, w = w' outside the cubes b*, and there are at most 2^{(9M)^d m} possibilities inside; and w together with the set of the boxes b determines S. This proves (iii).
By (i)-(iii), P(Omega)(N/m)^m <= (CC')^m. Take m = floor(N/(eCC')); if m = 0 there is nothing to prove. So c_M = 1/(eCC'). []

*The constant c_M does not depend on the size of the boxes Q_a.*

## 5. Two deterministic lemmas

**Lemma 5.1 (no large empty ball).** For every d >= 2 there is an integer k = k_d >= 1 such that the following is impossible: s is a path in Z^d, B is an open Euclidean ball of radius >= k without sites of s, y in s has Euclidean distance <= 1 from B, no end of s is in B(y,k), and s has no geometric bump and no geometric free turn in B(y,k).
*Proof.* Otherwise there is such an example (s^k,B^k,y^k) for every k; let y^k = 0. The sites and steps of s^k in B(0,m) take finitely many values for each m; so for a subsequence the s^k converge locally to a graph G with vertex set V in Z^d, 0 in V. Every vertex of G has degree 2, and there are no geometric bumps and free turns (defined in the same way for G). The balls B^k converge, for a subsequence, to a set that contains an open half-space {x : x.nu < -beta}, |nu|_2 = 1, 0 <= beta <= 1. So x.nu >= -beta on V.
Let y_j in V with y_j.nu -> inf_V x.nu. Translate y_j to 0 and take a limit once more. So we may assume 0 in V and x.nu >= 0 on V. By reflections and permutations of the coordinates we may assume nu_i >= 0. Let mu = max nu_i > 0, I = {i : nu_i = mu}, S_0 = {y in V : y.nu = 0}; 0 in S_0.
(1) Let y in S_0 and let y+g be a neighbour of y in G. For i in I, y-e_i is not in V. If g is orthogonal to e_i, then y+g-e_i is in V, since otherwise the step (y,y+g) and -e_i form a bump; so g.nu >= mu, and g = e_j with j in I, j != i. If g is not orthogonal to e_i, then g = e_i. The two neighbours of y are different, so |I| = 1 is impossible (one of them would be orthogonal to e_1, I = {1}). For |I| >= 2 it follows that both neighbours have the form y+e_j, j in I.
(2) Let x = y+e_j be such a neighbour. For i in I, i != j, the step (y,x) and -e_i do not form a bump, and y-e_i is not in V; so x-e_i is in V, hence in S_0. Also x-e_j = y is in S_0. So x-e_i is in S_0 for all i in I.
(3) No x is a neighbour in G of two sites of S_0. By (1) these would be x-e_i and x-e_j, i != j in I; then x-e_i, x, x-e_j is a turn, and x-e_i-e_j has the value -mu, so it is not in V: a free turn.
Let S_0(m) = S_0 cap B(0,m), and let X(m+1) be the set of the neighbours in G of the sites of S_0(m). By (3), |X(m+1)| = 2|S_0(m)|. By (2) each x in X(m+1) gives |I| sites x-e_i in S_0(m+2), and each site of S_0 is obtained from at most |I| sites x. So |S_0(m+2)| >= |X(m+1)| = 2|S_0(m)| for all m. This contradicts |S_0(m)| <= (2m+1)^d. []

**Lemma 5.2 (a place at a flat face).** Write x = (x_1,x'), f(x) = x_1+|x'|_1/4. Let C >= 1 and t >= 4C+10 be integers and T = [-t,t]^d. Let s be a path without sites in T and without ends in the set {x : t < x_1 <= t+C, |x'| <= 4C}, and suppose that s has a site y_0 with (y_0)_1 > t, |y_0'| <= t and f(y_0) <= t+C. Then there are a step (y,y+a) of s with t < y_1 <= t+C, |y'| <= 4C, and a set U in B(y,6) with U cap s empty, such that y and y+a are the only sites of s
with a neighbour in U, and there are at least two longest passages from y to y+a through U.
*Proof.* Let R = {x : x_1 >= -t, |x'| <= t} and let y be a site of s cap R with the smallest value f(y); it exists since y_0 in s cap R. As y is not in T, y_1 >= t+1; and f(y) <= f(y_0) <= t+C gives y_1 <= t+C and |y'| <= |y'|_1 <= 4C. So y is not an end of s, and B(y,9) is contained in R, because |y'|+9 <= t and y_1-9 >= -t. Hence
(5.1) every z in B(y,9) with f(z) < f(y) is not in s.
y-e_1 is not in s by (5.1). So one of the two path neighbours of y is y+a with a = +-e_j, j >= 2. By (5.1) f(y+a) >= f(y), so f(y+a) = f(y)+1/4. Let
U = {y-e_1, y+a-e_1} u D, D = {y-ie_1+ha : 2 <= i <= 5, -1 <= h <= 2}.
All these sites and their neighbours are in B(y,6). f(y-ie_1+ha) <= f(y)-i+|h|/4, so the sites of D have f <= f(y)-3/2, and all their neighbours have f <= f(y)-1/2. The sites y-e_1 and y+a-e_1 have f = f(y)-1 and f(y)-3/4; their neighbours other than y and y+a are y-2e_1, y+a-2e_1, y-e_1+-e_l and y+a-e_1+-e_l (l >= 2), with f <= f(y)-3/4+1/4 = f(y)-1/2.
By (5.1) U cap s is empty and y, y+a are the only sites of s with a neighbour in U.
*Passages.* The square D has 4 x 4 sites; give y-ie_1+ha the coordinates (h+2,i-1) in {1,...,4}^2. y-e_1 has in D only the neighbour (2,1), and y+a-e_1 only (3,1). The two paths
(2,1),(1,1),(1,2),(1,3),(1,4),(2,4),(2,3),(2,2),(3,2),(3,3),(3,4),(4,4),(4,3),(4,2),(4,1),(3,1) and
(2,1),(1,1),(1,2),(1,3),(1,4),(2,4),(3,4),(4,4),(4,3),(3,3),(2,3),(2,2),(3,2),(4,2),(4,1),(3,1)
visit all 16 sites of D. So y, y-e_1, one of these paths, y+a-e_1, y+a are two passages that contain all 18 sites of U; they are longest. []

## 6. Typical boxes
Let k = k_d from Lemma 5.1, D_1 = 2k+2, C = D_1+1+2dk, t = 4C+10. These numbers depend only on d. A site x is *good* if all sites of B(x,D_1) are open; otherwise it is *bad*. For an M-box b let Y be the cube of the sites x with B(x,D_1) contained in b*. Consider the conditions
(G1) every *-connected set (connected with respect to |x-z| = 1) of bad sites in Y has diameter <= log M;
(G2) there is xi in b such that all sites of T = xi+[-t,t]^d are closed, all other sites of xi+[-t-2D_1-2,t+2D_1+2]^d are open, and all sites x outside T with |x-z| <= D_1 for some z in J are open, J = {xi+(t+D_1+1+i)e_1 : 0 <= i <= 2 log M+3}.
Both conditions depend only on the sites of b* (M large). b is *typical* if (G1) and (G2) hold.

**Lemma 6.1.** There is q_0(d) > 0 such that for 0 < q <= q_0(d) the probability that b is typical tends to 1 as M -> infinity.
*Proof.* (G1): If it fails, there is a *-connected set of l = ceil(log M) bad sites in Y. There are at most (9M)^d (e3^d)^l such sets. Each contains at least l/(4D_1+1)^d sites with mutual distances > 2D_1, which are bad independently of each other, with probability <= (2D_1+1)^d q each. If q_0 is so small that e3^d((2D_1+1)^d q_0)^{(4D_1+1)^{-d}} <= e^{-d-1}, the probability that (G1) fails is at most (9M)^d M^{-d-1} -> 0.
(G2): For fixed xi the probability of the configuration in (G2) is at least q^{|T|}p^{C_1+C_2 log M}, C_1, C_2 depending on d only. If C_2 log(1/(1-q_0)) <= 1/2, this is at least c(q,d)M^{-1/2}. There are at least c(M/log M)^d sites xi in b for which these configurations concern disjoint sets of sites. So (G2) fails with probability at most (1-cM^{-1/2})^{c(M/log M)^d} -> 0. []

**Lemma 6.2.** Let M be large, b typical, Q a box that contains b*, and s an open path without ends in Q that visits b and whose strands in Q are the unique longest open filling of L_Q(s). Then the strands of s in Q have a place in b*.
*Proof.* (a) *s has no geometric bump and no geometric free turn all of whose sites are open and in Q.* A bump (u,v), e would give an open filling of L_Q(s) with two more sites (insert u+e, v+e between u and v). A free turn x, z, x' would give a second open filling of the same size (z* instead of z; z is not the end of a strand, because x and x' are in Q).

(b) *The giant good component.* Let Sh = {x : |x-xi| = t+D_1+1}. By (G2) all sites of Sh u J are good: for x in Sh, B(x,D_1) does not meet T and lies in the open part of the cube of side 2t+4D_1+5; for x in J, B(x,D_1) does not meet T. Sh u J is connected (d >= 2). Let Gamma be the component of the set of the good sites of Y (nearest neighbours) that contains Sh u J. *Claim: every connected subset of Y \ Gamma has diameter <= log M+1.*
Let A be a component of Y \ Gamma. The set Y \ A is connected, because it consists of Gamma and the other components of Y \ Gamma, and each of these has a neighbour in Gamma (Y is connected). Let dA be the set of the sites of A that have a neighbour in Y \ A. *dA is *-connected.* Otherwise the set of the edges between A and Y \ A splits into two non-empty parts E_1, E_2 such that no unit square (4-cycle of Y) contains edges of both. Take edges of E_1 and E_2 and join their ends inside A and inside Y \ A; this gives a closed walk that uses
exactly one edge of E_1 and one of E_2. Modulo 2 it is a sum of unit squares of Y (the unit squares generate the cycle space of a cube). Every unit square contains an even number of edges between A and Y \ A, all from the same part, so an even number of edges of E_1; so the closed walk contains an even number of edges of E_1, a contradiction.
A site of dA has a neighbour in Gamma and is not in Gamma, so it is bad. By (G1) dA is contained in a cube H with at most log M+1 sites per side. Y \ H is connected and contains no site of dA, so it is contained in A or disjoint from A. In the first case Gamma is contained in H, which is impossible since J has diameter >= 2 log M. So A is contained in H. This proves the claim.

(c) *s is close to every site of Gamma: for every x in Gamma the open Euclidean ball B_2(x,k) contains a site of s.* s visits b and leaves b*. So it contains a connected subset of Y of diameter >= M, which meets Gamma by (b). So the statement holds for one x in Gamma. If it does not hold for all, there are neighbours x, x' in Gamma such that B_2(x,k) contains no site of s and B_2(x',k) contains a site y of s. Then y has distance < 1 from B_2(x,k). All sites of B(y,k) are in B(x',D_1), so they are open and in b*. By Lemma 5.1 s has a geometric bump or a geometric free turn in B(y,k), which contradicts (a).

(d) *The place.* Let xi = 0. As s is open in b*, it has no sites in T. Let x_0 = (t+D_1+1)e_1 in Sh. By (c) there is y_0 in s with |y_0-x_0|_2 < k. Then (y_0)_1 > t, |y_0'| < k <= t, and f(y_0) <= t+D_1+1+k+dk/4 <= t+C. By Lemma 5.2 we get a step (y,y+a) and a set U. All these sites and their neighbours are at distance <= t+C+10 from xi, so in b*. This is a place in b*. []

## 7. Proof of Theorem A
Let 0 < q <= q_0(d). **Constants,** in this order: pi > 0 with 4de*pi^{1/(8*17^d)} <= 1/2; M such that Lemma 6.2 applies and an M-box is typical with probability >= 1-pi; c_M from Lemma 4.2; K, a multiple of M, large; rho = 1/(20K^d); then n large. C_d denotes constants that depend only on d.

**7.1** Let s in O_n and let V_M be the set of the M-boxes visited by s, v = |V_M| >= n/M^d. V_M is connected and contains the box of 0. There are at most (2de)^v such sets with v elements. Whether b is typical depends on b* only, and among any j M-boxes there are at least j/17^d with disjoint cubes b*. So the probability that at least v/8 boxes of some such set with v >= n/M^d elements are not typical is at most the sum over v >= n/M^d of (2de)^v 2^v pi^{v/(8*17^d)} <= 2^{1-n/M^d}. From now on we exclude this event.

**7.2 Choice of the partition.** There are (K/M)^d partitions of Z^d into K-boxes that are unions of M-boxes. On the average over these partitions s has at most nM/K steps between different K-boxes, and at most (8dM/K)v of the cubes b*, b in V_M, are not contained in a K-box. So for one of the partitions the two numbers are at most 3nM/K and (24dM/K)v. Fix it. Let V_K be the set of the K-boxes visited by s; |V_K| <= m_0 := 3nM/K+1.
At most two boxes of V_K contain an end of s. Let I be the set of the Q in V_K without an end of s for which L_Q(s) has an open filling different from the strands of s and of at least the same size, and V'' the set of the other Q in V_K without an end of s. For Q in V'' the strands of s in Q are the unique longest open filling of L_Q(s).

**7.3 Claim.** *With probability >= 1-e^{-cn}, c > 0, all s in O_n have |I| >= rho n.* Suppose |I| < rho n. The boxes of V_K that are not in V'' contain at most (K/M)^d(rho n+2) <= v/20+2(K/M)^d <= v/16 boxes of V_M. For K >= 400dM at most v/16 of the b in V_M have a cube b* that is not contained in a K-box. So at least (1-1/8-1/16-1/16)v = 3v/4 of the b in V_M are typical and have b* contained in some Q in V''.
Among these there are N = ceil(3n/(4*17^d M^d)) with disjoint cubes b*. By Lemma 6.2 for each of them the unique longest open filling of L_Q(s) has a place in b*. So the event Omega of Lemma 4.2 occurs for the boxes Q in V'', the link sets L_Q(s) and this N. For given data this has probability <= e^{1-c_M N}.
The data are: the partition, V_K, V'', and the sets L_Q(s), Q in V''. V_K is a connected set of at most m_0 boxes that contains the box of 0. The boxes in V'' contain no end of s, so each strand in them begins after a step between different K-boxes; so there are at most m_0 strands in all, and each link consists of two of the at most 2dK^{d-1} sites on the inner boundary of its box. So the number of data is at most
(K/M)^d * (2de)^{m_0+1} * 2^{m_0} * 2^{2m_0} * (2dK^{d-1})^{2m_0} <= exp(C_d n(M/K) log K) for large n (2^{2m_0}: distribution of the numbers of strands).
As c_M does not depend on K, we can choose K such that C_d(M/K) log K <= c_M/(4*17^d M^d). Then the union bound gives the probability <= e^{1-c_M n/(2*17^d M^d)}. []

**7.4** If O_n is not empty and |I| >= rho n for some s in O_n, then N_n >= 2^{floor(rho n/(2K^d))} by Lemma 3.1. So P(1 <= N_n < 2^{floor(rho n/(2K^d))}) is exponentially small. []

**Proof of Corollary B.** Let p = P(w_0 = max) >= 1-q_0(d). If p = 1, N^max_n is the number of all paths, at least d^{n-1}. Otherwise decrease q_0(d) such that sites with density 1-q_0(d) percolate. By S14' (`targets/saw-maximal-paths/AUDIT.md`, verified for all d >= 2 and all finite laws whose top value percolates) the claim is equivalent to (Sat) for the parameter p, which is Theorem A. []

## 8. What this gives, and what stays open
1. In every dimension the conjecture of the source holds for all finite laws with P(max) >= 1-q_0(d). For d = 2 this is part 2 with a new proof.
2. *Where q small is used:* only in Lemma 6.1, for (G1) and for the corridor J in (G2), that is, for the statement that the sites with an all-open neighbourhood of a constant size have a giant component which reaches the closed cubes. Lemmas 4.1, 4.2, 5.1, 5.2 hold for all p in (0,1), and closed cubes exist in typical boxes for all p < 1.
3. *What is missing for the other p in d >= 3.* It is enough to show, for a typical box b and every s as in Lemma 6.2, that s has a site y with B(y,9) in b* which minimises x_1+|x'-y'|_1/4 (or the same function for another coordinate direction) among the sites of s in B(y,9); the proof of Lemma 5.2 uses nothing else. If there is no such site in b*, then from every site of s in b* one can go down in each of the 2d coordinate directions in steps of size <= 9 inside s; so the empty regions around the closed cubes have only "diagonal" faces, like {x_1+x_2+x_3 = const}.
At a diagonal face a new site next to s has contacts with up to d-1 other strands. One can still make every new longest filling pass through a room, but the new longest filling may differ from the old one far away, and then Lemma 4.2 (iii) fails. In d = 2 diagonal contacts can be avoided (part 4, Lemma 5.1).

## 9. Where to attack
1. Lemma 5.1: the second limit; (1) for |I| >= 2 (every direction g is orthogonal to some e_i, i in I); the count at the end.
2. Lemma 5.2: (5.1) is used only in B(y,9), which lies in R; the values of f on the neighbours of U; the two paths.
3. Lemma 6.2 (b): the claim for components that touch the boundary of Y; Y \ H is connected.
4. Lemma 6.2 (c): the sites of B(y,k) are open because x' (not x) is good.
5. Lemma 4.1: a filling t may contain u_a and v_a without using U_a; then nothing is replaced there.
6. 7.3: V'' is part of the data, the places are not; c_M is independent of K.

## 10. Literature
As for part 4: no paper on the number of maximal or open self-avoiding paths of fixed length with an exponential probability bound was found in the sweeps of 21 and 22 December 2026; no new search was made for this file. Multi-valued maps are the method of the source (Duminil-Copin, Kesten, Nazarov, Peres, Sidoravicius, Ann. Probab. 48 (2020), 2176-2188). Verdict for Theorem A (d >= 3) and Corollary B (d >= 3): NEW AS FAR AS WE CAN TELL.

## 11. Proposed text for the sheet (LaTeX, only if confirmed)
\begin{quote}
\textbf{Theorem (all dimensions, top value with probability close to $1$).} For every $d\ge2$ there is $q_0(d)>0$ such that the conjecture holds for every law with finite support and $\mathbb P(\omega_0=\max\Theta)\ge1-q_0(d)$: there is $\delta>0$ with $\mathbb P(|\Pi^{(n)}_{\max}|\le2^{\delta n})\le e^{-\delta n}$ for all large $n$.
\end{quote}
\emph{Proof in brief.} By (4) it is enough to count open paths. In a large box compare the pieces of an open path $\pi$ with all open paths that have the same end points. If in linearly many boxes there is another choice with at least as many sites, one gets exponentially many open paths, because the end of the path can be shortened. Otherwise the pieces of $\pi$ are the unique longest choice in most boxes. A typical box contains a closed cube $T$; since $\pi$ has no place for a detour of two open sites and no
free turn with open sites, it must come close to the middle of the faces of $T$. There one finds a step of $\pi$ to which a room of $18$ sites can be attached without contact to any other site of $\pi$. After opening the room and closing its neighbours the longest choices are the old one with one of two passages through the room, and nothing else changes. A multi-valued map shows that uniqueness in most boxes has probability at most $e^{-cn}$, where $c$ does not depend on the size of the boxes, while the number of possible end points is $e^{o(n)}$ as this size grows.
