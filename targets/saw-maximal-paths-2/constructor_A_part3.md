Curated by Paata Ivanisvili

# N210, part 3: the saturated case in the plane for every density above the critical one

Constructor report, second attack, part 3. Idea 09:30-10:45 PT, written 11:05-11:15 PT, 22 December 2026. It uses the merger procedure of `constructor_A.md` (part 1, 5.3, first two paragraphs), Lemma 3.2 of part 1, and the definitions and the counting
of `constructor_A_part2.md` (part 2, 5.1, the gadget of 6.1, 7.1). It does not use the corner computation (Lemma 5.5 of part 1), the filling lemma or any smallness of 1-p.

**Status: PROVED (site percolation on Z^2, every p in (p_c,1), p_c = p_c^site(Z^2)); first version, not yet audited.** With part 1 the conjecture of Duminil-Copin, Kesten, Nazarov, Peres and Sidoravicius is proved in the plane for every law
with finite support and P(w_0 = max) != p_c^site(Z^2). **Not claimed:** P(w_0 = max) = p_c, and d >= 3.

## 1. Claims
Sites are open with probability p = 1-q, independently. O_n = set of open self-avoiding paths with n sites that start at 0, N_n = |O_n|.
- **Claim E (statement (Sat)).** Let d = 2, p_c < p < 1. There are delta > 0, n_0 with P(1 <= N_n <= 2^{delta n}) <= e^{-delta n} for n >= n_0.
- **Claim E'.** Let d = 2, w_0 with finite support, P(w_0 = max) != p_c. There are delta > 0, n_0 with P(N_n^max <= 2^{delta n}) <= e^{-delta n} for n >= n_0, N_n^max = number of maximal paths with n sites from 0.
*Claim E implies Claim E'*: for P(max) < p_c this is Claim A of part 1; for P(max) > p_c the top value percolates and the conjecture is equivalent to (Sat) (verified reduction, audit record of `saw-maximal-paths`, S14, S14'); P(max) = 1 is trivial.
- **Claim H (deterministic part).** Lemma 3.1 (linking) and Lemma 3.2 (two access paths) below.
Ledger: E [proved], E' [proved, given the verified reduction], H [proved].

The new point compared with part 2 is the choice of the curves along which the path is cut. They are (almost) curves with the smallest number of open sites. Then neighbouring strands can always be linked by disjoint open paths next to the curve.

## 2. Curves with few open sites
**2.1 Notation.** The lattice Z^2 is drawn in the plane. A *curve* is an arc or a closed Jordan curve in the plane that meets the lattice edges only in lattice sites; between two successive sites it runs inside one open unit square. So successive sites of a curve are corners of a common unit square. T(gamma) = number of open
sites on gamma; for an arc, gamma° is gamma without its two end points. T(x,y) = min T(gamma) over all arcs from x to y. |.| is the maximum norm. For a closed curve J let Int J, Ext J be the bounded and the unbounded component of the complement. A lattice path that goes from Int J to Ext J contains a site of J. For regions we write |D| for the number of sites in D.
A *chord* of a component E of the complement of J is an arc with two different end points y, y' on J and all other points in E. The two open arcs of J \ {y,y'} are the *side arcs* of the chord. A box is a square of K x K sites (or the corresponding square in the plane). "Typically" = with probability tending to 1 as K -> infinity.

**2.2 Three facts for p > p_c.** There are a constant c_0 in (0,1] and a norm g on R^2 with g <= |.| such that for w = (log K)^2 and every eta > 0 typically for a box Q of side K:
(E1) every set of closed sites in Q that is connected with diagonals has diameter < w; so an arc with at most j open sites in Q has diameter <= (j+1)(w+2);
(E2) every arc gamma in Q of diameter r >= w has T(gamma) >= c_0 r;
(E3) |T(x,y)-g(x-y)| <= eta K for all x, y in Q.
*Proof.* The closed sites form subcritical percolation on the lattice with diagonals, because the two critical values add up to 1 (Russo 1981, Kesten 1982); exponential decay of the cluster size gives (E1). T is a first-passage metric with passage time 1 for open and 0 for closed sites; (E2) is Kesten's Proposition 5.8 (Aspects of
first-passage percolation, 1986) and a union bound over K^2 starting points; (E3) is the shape theorem (Cox-Durrett 1981, Kesten 1986; a finite net of points and T(x,x') <= |x-x'|+1). []

For a convex set C let per(C) be the g-length of its boundary (twice the g-length for a segment). For every norm in the plane there is a translation invariant measure nu on the lines such that the g-length of a curve is the integral of the number of intersections (every two-dimensional normed space embeds in L^1). So
(2.1) per(C) = 2 nu(lines that meet C); a closed curve of g-length l has per(conv) <= l; and nu(lines that meet I) = g-length of I > 0 for a segment I.

**2.3 The curve J_a.** Fix theta in (0,1/100). Let Q be a box of side K, a in {2 theta K, 5 theta K}, S = the square of the points of Q at distance >= a from the complement of Q. For a constant kappa_1 >= 20 let J = J_a be a closed curve in Q that minimises
      Phi(J) = T(J) + kappa |Int J (symmetric difference) S|,   kappa = kappa_1/K.
D = Int J. With the curve through the boundary sites of S: Phi(J) <= 5K, so
(2.2) |D (sym. diff.) S| <= 5K^2/kappa_1.

**Lemma 2.1.** Given theta, there is kappa_1 such that typically J = J_a (for both values of a) has the properties
(a) J lies within distance theta K of the boundary of S; in particular D contains all points of S at distance > theta K from the boundary of S;
(b) **(NV)** every chord gamma of Int J, and every chord of Ext J, with T(gamma°) <= 5 has a side arc A with T(A) <= T(gamma°).
*Proof.* Let e_1 > 0 be small (fixed at the end, depending on theta, kappa_1). Typically we have
(U) for every convex C in S with |C| >= |S|/2 there is a closed curve J_C in Q with T(J_C) <= per(C)+e_1K, |Int J_C (sym. diff.) S| <= |S \ C|+e_1K^2;
(L) T(J') >= per(conv J')-e_1K for every closed curve J' in Q.
For (U) take points z_1,...,z_m on the boundary of C, successive ones at distance <= delta K, m <= 8/delta, and arcs with minimal T from z_i to z_{i+1}. By (E3) the sum of their T is <= per(C)+m eta K+m, by (E2) they stay within distance (delta+eta)K/c_0 of z_i. Their union surrounds all points of C at distance > 2(delta+eta)K/c_0 from the boundary of C, so it
contains a closed curve J_C with this property. For (L) take m <= C/delta points z_i on J', in the order of J', such that conv{z_i} is within distance delta K of conv J'. By (E3) T(J') >= sum g(z_{i+1}-z_i)-m eta K-2m >= per(conv{z_i})-m eta K-2m by (2.1). First delta, then eta, then K.

*Step 1 (no large bulbs).* For every c_2 > 0 there is beta = beta(c_2,theta) > 0, not depending on kappa_1, such that typically every chord gamma of D with T(gamma°) <= beta K cuts D into two parts one of which has diameter < c_2K.
Suppose that both parts D_1, D_2 have diameter >= c_2K. Let J_i be the closed curve formed by gamma and the side arc A_i, H_i = conv J_i, H = conv(H_1 u H_2), C = H cap S. Then T(J) >= T(J_1)+T(J_2)-2 beta K-2 >= per(H_1)+per(H_2)-(2e_1+2 beta)K-2. As D is contained in H_1 u H_2, |D (sym. diff.) S| >= |S \ C|+|C \ (H_1 u H_2)|-O(K), and |C| >= |S|/2 by (2.2).
From Phi(J) <= Phi(J_C) and kappa_1 >= 1 we get after division by K, with lengths scaled by 1/K,
      F(H_1,H_2) := per(H_1)+per(H_2)-per(C)+|C \ (H_1 u H_2)| <= 2 beta+(3+kappa_1)e_1+o(1).
Consider F on the compact set of the pairs of compact convex sets in the unit square with H_1 cap H_2 not empty, diam H_i >= c_2, |C| >= |S|/2, |(H_1 u H_2) cap S| >= |S|/4. F is continuous there, so it has a minimum at some pair. *This minimum is positive:* per(C) <= per(H), and by (2.1) per(H_1)+per(H_2)-per(H) = 2 nu(lines that meet both H_1 and H_2), since a line that meets H meets
H_1 u H_2. If F = 0, then almost no line meets both sets, per(C) = per(H), and C is contained in H_1 u H_2. If C cap H_1 and C cap H_2 both have interior points, take small discs B_1 in C cap H_1, B_2 in C cap H_2; every segment from B_1 to B_2 lies in C and is covered by the two closed sets, so it contains a point of H_1 cap H_2; hence H_1 cap H_2 contains a segment of positive length, and all lines that meet it meet both sets, a contradiction.
Otherwise C is contained in one of the sets, say in H_1, and per(H_1) >= per(C) = per(H) = per(H_1)+per(H_2), so per(H_2) = 0, a contradiction. So F >= 4 beta_0 > 0; choose beta <= beta_0 and e_1 with (3+kappa_1)e_1 <= beta_0.

*Step 2 (no large fjords).* Let c_2 > 0 and beta <= c_0c_2/8. Typically for every chord gamma in Q of Ext J with T(gamma°) <= beta K the bounded region R that is cut off (between gamma and one side arc A) has diameter < c_2K.
Suppose not. By (E2) gamma has diameter <= c_2K/4, so A has diameter >= c_2K/2 and T(A) >= c_0c_2K/2. Let G be the closed curve formed by gamma and the other side arc; D is contained in Int G. With C = conv(G) cap S we get Phi(J) >= T(G)+T(A)-T(gamma°)+kappa|S \ D| >= per(conv G)-e_1K+c_0c_2K/2-beta K+kappa|S \ C|-O(1), and Phi(J_C) <= per(conv G)+kappa|S \ C|+(1+kappa_1)e_1K.
So c_0c_2/2 <= beta+(2+kappa_1)e_1+o(1), which is false for small e_1 and large K.

*Step 3 (location).* Let beta_1 > 0 be a number beta that is admissible in Steps 1 and 2 for c_2 = theta/5, and let kappa_1 >= 20/(theta beta_1)+20.
Suppose that some u in S at distance > theta K from the boundary of S is not in D. For an integer h between theta K/4 and theta K/2 let S^h be the boundary curve of the square S shrunk by h. By (2.2) for some h at most 20K/(kappa_1 theta) <= beta_1K sites of S^h are not in D. By (2.2) S^h meets D, and it separates u from infinity; as Ext J is connected (together with infinity a disc), one of the arcs of S^h cap Ext J is a chord gamma that
separates u (or a point of Ext J next to u) from infinity. The region that it cuts off contains u and has diameter >= theta K/2-1, against Step 2. Suppose that some u in D has distance > theta K from S. Take in the same way h such that the boundary of S enlarged by h (it lies in Q) has at most beta_1K sites in D. For a point o in D cap S one of the arcs of this curve in D is a chord that
separates u from o; both parts of D have diameter >= theta K/4 (distance of u and of o from the chord), against Step 1. This proves (a); points of J are limits of points of D and of Ext J.

*Step 4 ((NV)).* Let c_2' = c_0/(16 kappa_1). Let gamma be a chord with T(gamma°) <= 5. It has diameter <= 7w and at most 7w^2 sites (each closed run has at most w^2 sites). By Step 1 or Step 2 (K large) one of the parts, or the bounded part, call it R, has diameter r < c_2'K; let A be its side arc. Replace A by gamma: this gives a closed curve in Q (for Ext J, gamma stays in Q by (a) and (E2)), and minimality gives
(2.3) T(A) <= T(gamma°)+kappa(|R|+7w^2).
If T(A) > T(gamma°), then |R| >= K/(2 kappa_1), so r >= 50w for large K, and T(A) >= c_0(r-7w) >= c_0r/2 by (E2), while (2.3) gives T(A) <= 6+(kappa_1/K)(r+1)^2 <= 7+2 kappa_1c_2'r = 7+c_0r/8. This is false for large K. So T(A) <= T(gamma°). []

## 3. Linking the ends of the pieces next to the curve
Let J be a closed curve with (NV), and let E be one of the components of its complement. If E = Ext J, all points outside Q are identified to one open site "infinity"; so E is a disc in the sphere with finitely many sites in both cases. (By (3.1) and (E1) the links below stay near J and do not use this site; chords with at most 5 open sites do not reach it.) Let P = {p_1,...,p_{2k}}, k >= 1, be a set of open sites on J ("ports"), numbered in cyclic order. Let *pieces* be given: disjoint open paths without sites in E,
such that every port is an end of exactly one piece, and all ends of pieces are ports, with the possible exception of two ends x_0, x_1, which belong to different pieces with one port each. For a perfect matching M of P let G(M) be the graph formed by the pieces and one edge for each pair of M.

**3.0 The matching.** (Part 1, 5.3.) Start with M_0 = {p_1p_2,...,p_{2k-1}p_{2k}}. For j = 1,...,k-1: if p_{2j} and p_{2j+1} are in different components of G(M_{j-1}), replace the pairs xp_{2j}, p_{2j+1}p_{2j+2} by p_{2j}p_{2j+1}, xp_{2j+2}. The last matching M has the properties: G(M) is one path from x_0 to x_1, or one cycle if there are no exceptional ends;
P is divided into *groups* of successive ports; a group is either one pair p_{2i-1}p_{2i}, or p_{2u-1},...,p_{2v+2} with the *inner pairs* p_{2j}p_{2j+1}, u <= j <= v, and the *outer pair* p_{2u-1}p_{2v+2}. The *top pair* of a group is its only pair or its outer pair. The groups occupy disjoint arcs of J. For a pair {a,b} of a group let A(a,b) be the open arc of J from a to b
inside the arc of the group. We say that {a,b} *covers* the points of A(a,b).

**3.0' Duality.** (D) Let a, b be sites on J, X a set of sites in E. If there is no lattice path from a to b with all other sites in X, then there is a chord gamma of E with all sites of gamma° in E \ X such that a and b lie on different side arcs. (Follow the boundary of the set of the sites that can be reached from a; if it touches J, take the part between two successive touching points that separates b.)
(D') Suppose that such a path exists and take one, c, for which the region between c and A(a,b) is minimal. Then every site v of c in E is joined to a point y of A(a,b) by an arc gamma_v whose sites are all in E \ X, except v (and possibly y on J). (Otherwise, by (D) in this region, a path in X would connect a site of c before v with a site of c after v inside the region.)

**Lemma 3.1 (linking).** The pairs of M can be joined by disjoint open paths ("links") whose sites, except the ports, lie in E. For every site v of a link in E there is an arc gamma_v in E from v to a point y_v of J such that
(3.1) T(gamma_v) =: tau_v <= 2, and there are tau_v different pairs of M in the group of v that cover y_v; y_v is not a port.
*Proof.* Inner pairs and single pairs {a,b}: let X = open sites in E. If there is no path, (D) gives a chord with T(gamma°) = 0 and an open site, a or b, on each side arc, against (NV). Take c as in (D'). Then tau_v = 1 and {a,b} covers y_v (no port lies in A(a,b)).
Outer pairs {a,b}: let X = open sites in E that are not on the links of the inner pairs of the group. Suppose there is no path; let gamma be the chord from (D), from y in A(a,b) to y' outside the closed arc. If gamma contains sites of inner links, let u be the last one, on the link of {a',b'}; go from y' along gamma to u and then along gamma_u to J. This contains a chord with T <= 1, whose side arcs contain
at least two ports each (one of a', b' and one of a, b); against (NV). If gamma contains no such site, T(gamma°) = 0 and each side arc contains one of a, b; against (NV). Take c as in (D'), with respect to A(a,b). Going from v along the arc of (D') until it meets J or an inner link, and in the second case along the arc of the inner link to J, we get gamma_v with tau_v = 1 (y_v is then not covered
by an inner pair, because the arc does not cross the inner links) or tau_v = 2 (y_v is covered by the inner pair and by the outer pair). So (3.1) holds.
*Disjointness.* Links in one group: inner links are treated in the next lines, the outer link avoids the inner links by definition. Let v be a site of two links, of different pairs which are not outer and inner pair of the same group. Then gamma_v and the corresponding arc gamma'_v for the second link give an arc from y to y' through v with T <= tau+tau'-1 <= 3. The pairs that cover y (tau of them) and those
that cover y' (tau' of them) are different, and each of them covers only one of y, y'; so each of the two side arcs contains one port of each of these tau+tau' pairs. Against (NV). []

**Lemma 3.2 (two access paths).** In addition let Omega be an open circuit (closed lattice path of open sites) in E such that the closed region U between J and Omega is an annulus that contains the links, in which every arc with at most 5 open sites has diameter <= 7w, while Omega has distance >= 50w from J and every closed curve in U around Omega has diameter >= 100w. Let {a,b} be a top pair of M. Then there are
disjoint open paths from a to Omega and from b to Omega in U that avoid all links of the other pairs of M (their only sites outside E are a, b).
*Proof.* Call a site of E *blocked* if it is on the link of a pair different from {a,b}. If the two paths do not exist, then by Menger's theorem there is a site x such that every open path in U from {a,b} to Omega without blocked sites contains x (x may be a or b). Let V be the set of the open sites in U that are not blocked and that can be reached from Omega without x. The boundary
of V on the side of J is a closed curve zeta in U around Omega; its sites are not in V but next to V: sites on J, closed sites, blocked sites, and possibly x. If x is different from a and b, then a and b have no neighbour in V, so they are not on zeta. If x = a, this holds for b, while zeta may pass through a.
Let u_1,...,u_m be the sites of zeta that are on J or blocked, or points where zeta touches J, in cyclic order. m >= 1, because otherwise zeta has at most one open site and diameter <= 7w. For u_i blocked let gamma_i be the arc from (3.1), y_i its end on J, tau_i = T(gamma_i) in {1,2}; for u_i on J let y_i = u_i, tau_i = 0. The part of zeta between u_i and u_{i+1} contains t_i open sites besides them, sum t_i <= 1.
Join y_i to y_{i+1} by gamma_i, this part of zeta, and gamma_{i+1}: a curve S_i with at most tau_i+tau_{i+1}+t_i <= 5 open sites in E, so of diameter <= 7w. By (NV) for a simple arc contained in S_i there is an arc A^i of J from y_i to y_{i+1} with T(A^i) <= tau_i+tau_{i+1}+t_i, so A^i has diameter <= 7w, too. The closed curve formed by S_i and A^i has diameter <= 20w, so it does not go around Omega, and S_i can be deformed in U into A^i with fixed end points. (If y_i = y_{i+1}, A^i is empty.)
Hence zeta, which goes once around Omega, can be deformed in U into the closed curve A^1A^2...A^m on J. So every point of J that is not one of the y_i lies in one of the open arcs A^i. (a and b are not among the y_i: they are not on zeta, and (3.1).) Let a be a point of A^i. The arc A^i contains at least tau_i+tau_{i+1} ports of pairs different from {a,b}: a pair L that is counted in tau_i covers y_i, but no pair different from {a,b} covers a; so A^i leaves the arc covered by L and contains an end of L; if L is counted also in tau_{i+1},
A^i returns to this arc and contains both ends of L. Together with a we get tau_i+tau_{i+1}+1 <= T(A^i) <= tau_i+tau_{i+1}+t_i. So t_i = 1, and A^i does not contain b. In the same way b lies in some A^l with t_l = 1, l != i. This contradicts sum t_i <= 1. If x = a, then all t_i = 0 and the argument for b gives the contradiction (b is not on zeta); the same for x = b. []

## 4. Comparison of a path with the longest trace
*Definitions* (part 2, 5.1). For a box Q let T(Q) be the set of the paths whose first and last sites are outside Q and whose sites in Q are open; m(Q) = max{|s cap Q| : s in T(Q)}. The *depth* of a point of Q is its distance from the complement of Q.

**Lemma 4.1.** Let 0 < theta < 1/100. Typically (K -> infinity) a box Q of side K has the following property. For every s in T(Q) that visits a site of depth > 3 theta K there is s'' in T(Q) with the same first and last site, the same sites and steps outside Q and the same steps between Q and its complement as s, with
|s'' cap Q| >= m(Q)-25 theta K^2. Moreover the part of s after its last site in Q is also the last part of s''.
*Proof.* We may assume m(Q) > 25 theta K^2 (otherwise s'' = s). The property concerns only the sites in Q; so typical means here: (E1)-(E3) and Lemma 2.1 hold. Take kappa_1 and the curves J = J_a, a = 2 theta K, and J' = J_a, a = 5 theta K, of Lemma 2.1. J has depth between theta K and 3 theta K, J' between 4 theta K and 6 theta K. By (E1) there is an open circuit Omega around J' at depth between 3.4 theta K and 3.6 theta K (no closed set crosses this annulus).
*Outside.* Let E = Int J. The pieces are the maximal blocks of consecutive sites of s outside Int J, except the blocks without site in Ext J, which are dropped. Where s enters or leaves Int J it has an open site on J. So the ends of the pieces are 2k different open sites on J and the first and the last site of s. As s visits Int J, k >= 1. Take the matching M of 3.0 and the links of Lemma 3.1. By (3.1) and (E1)
all links have distance <= 4w from J. Let {a,b} be a top pair and lambda_a, lambda_b the paths of Lemma 3.2 (its hypotheses hold by (E1) for large K). Without the link of {a,b} the pieces and links form two paths: from the first site of s to one of a, b, and from the other one to the last site of s.
*Inside.* Let s_0 in T(Q) with |s_0 cap Q| = m(Q), and E' = Ext J' with infinity. Now the pieces are the maximal blocks of consecutive sites of s_0 outside Ext J' that contain a site of Int J'. There is one, since at most 24 theta K^2+O(K) sites of Q are not in Int J'. All ends of these pieces are ports on J', and there are no exceptional ends. Take M', the links of Lemma 3.1, a top pair {a',b'} and the paths
lambda_{a'}, lambda_{b'} from a', b' to Omega. Without the link of {a',b'} the pieces and links form one open path z from a' to b' that contains all sites of s_0 in Int J', so at least m(Q)-25 theta K^2 sites.
*Together.* The four paths lambda end in points o_a, o_b, o_{a'}, o_{b'} of Omega. There are two disjoint arcs (or single sites) of Omega which join {o_a,o_b} to {o_{a'},o_{b'}}: if the two kinds alternate on Omega, take two opposite arcs of the four; if not, take the two arcs between points of different kind. So the first path, lambda_a, an arc of Omega, lambda_{a'}, z, lambda_{b'}, the second arc, lambda_b and the second path
(with a, b or a', b' exchanged if necessary) form one path s''. The parts are disjoint: the links and the paths lambda_a, lambda_b lie between J and Omega, those of J' between Omega and J'. []

## 5. The density of longest traces
Let K_0 >= 3 be an integer and h >= 0. For s in T(Q) let X_Q(s) be the number of the boxes B in Q of side K_0 in which s is *flexible* (part 2, Section 2: there is another path t with |t| = |s|, equal to s outside B°, with the same times in B°, open in B°). m^h(Q) = max{|s cap Q|-hX_Q(s) : s in T(Q)}. As in part 2, 5.1 (subadditivity, law of large numbers; no condition on p) the limit
lambda^h = lim E m^h(Q)/K^2 exists, and for every e > 0 typically m^h(Q) <= (lambda^h+e)K^2 and m(Q) >= (lambda-e)K^2, lambda = lambda^0.

**Lemma 5.1.** lambda > 0 for p > p_c.
*Proof.* Divide Q into boxes of side K_1. A box is good if in the concentric square of side 3K_1 all sets of closed sites that are connected with diagonals have diameter <= K_1/100. For K_1 large a box is good with probability close to 1, independently at distance > 3K_1; so (Peierls) typically more than half of the boxes belong to one connected cluster C of good boxes that contains a box at the boundary of Q. Add to C a box outside Q
with a common side with this box, take a spanning tree, and draw it with the centres of the boxes as vertices. Follow the tree at distance K_1/4 around it. This is a closed curve, and the points at distance <= K_1/20 from it form an annulus. In Q no set of closed sites crosses this annulus; call the sites outside Q open for the moment. So the annulus contains an open circuit around it, which has a site in every box of C. Remove a step of this circuit outside Q.
The result is a path in T(Q) with at least K^2/(2K_1^2) sites in Q. []

**Lemma 5.2.** For every p in (p_c,1) there are K_0 and h in (0,1/(8K_0^2)] with lambda^h < lambda.
*Proof.* Let theta_0 = min{q^2/400000, lambda/200}, h = 1/(8K_0^2), K_0 large. Let B be a box of side K_0, G' and G the sets of its points of depth >= 3.9 theta_0K_0 and >= 4 theta_0K_0. *Gadget eta on G':* the sites of G' \ G are open; the open sites of G are exactly the sites of a path H from e_1 to e_2, two neighbouring sites in the middle of the left side of G. H is built as in part 2, 6.1: it runs through N_r rooms
(m_1 x m_1 squares, m_1 = 1 mod 4, 40/q <= m_1 <= 50/q), which are separated by closed walls of thickness 1 and joined by doors of one site; H visits all sites of a room between the middle sites x, y of its left and right sides; a door has exactly two open neighbours. For large K_0 this is possible with |H| >= (1-q/4)|G| >= (1-q/3)K_0^2 and N_r >= |G|/(2(m_1+1)^2) >= 1.7*10^{-4}q^2K_0^2.
Let Q be a large box, B in Q, s^h a maximiser for m^h(Q). *Good situation* (event O_B): (o1) (E1)-(E3) and Lemma 2.1 hold for B (with theta_0); (o2) s^h visits Int J_B, J_B = the curve J_a of B with a = 2 theta_0K_0; (o3) B has at least qK_0^2/2 closed sites.
*Claim.* Let w be in O_B, w' = eta on G', w' = w elsewhere. Then every maximiser s' of m^h(Q) for w' is flexible in B.
(i) *Let t be a path with first and last site outside B that visits Int J_B and is open (for w) in B \ Int J_B. Then there is a path t* that agrees with t outside B, is open for w' in B, and contains H.* This is the first half of the proof of Lemma 4.1: J_B, the links, the circuit Omega_B and lambda_a, lambda_b have depth <= 3.7 theta_0K_0, where w' = w; chords of J_B with at most 5 open sites do not reach G' by (E2). By Menger's theorem and (E1) there are two disjoint
open paths from Omega_B to the open layer G' \ G (a separating curve would surround G' and have at most one open site), and in this layer they can be continued to e_1 and e_2. Insert H between lambda_a and lambda_b, using arcs of Omega_B as in Lemma 4.1.
(ii) By (i) for t = s^h, m^h(Q)(w') >= m^h(Q)(w)+|H|-|s^h cap B|-4K_0^2h >= m^h(Q)(w)+qK_0^2/6-1/2, because at most 4K_0^2 boxes meet B and |s^h cap B| <= (1-q/2)K_0^2.
(iii) If s' has no site in G', then s' is in T(Q) for w and its value for w is at least m^h(Q)(w')-1/2 > m^h(Q)(w), a contradiction. So s' visits G', and (i) applies to s' (for w', which equals w outside G'). Since s' is a maximiser, |s' cap B| >= |s'* cap B|-1/2 >= |H|-1/2. The closed sites of G are not in s', so |H \ s'| <= |B \ G|+1/2 <= 16 theta_0K_0^2+1 < N_r/2. A site of H belongs to at most two rooms with their doors. So there is a room C such that s' contains all sites of C and of its two doors.
The first and the last site of s' are outside Q, so s' passes through both doors, and s' cap C is one block of consecutive sites from x to y (or back) through all sites of C. Its mirror image in the axis through x and y is a different block with the same sites. So s' is flexible in B. This proves the claim.
*Counting.* The event that all maximisers are flexible in B has probability at least P(w = eta on G')P(O_B) >= c_1P(O_B), c_1 = min(p,q)^{K_0^2} (part 1, 7.3). Typically |s^h cap Q| >= m^h(Q) >= m(Q)-hK^2 >= 0.8 lambda K^2. So the sum of |s^h cap B| over all B in Q is at least K_0^2(0.8 lambda K^2-4K_0K). A box with (o1) and without (o2) has |s^h cap B| <= |B \ Int J_B| <= 12 theta_0K_0^2+O(K_0) <= 0.07 lambda K_0^2.
The expected share of the boxes without (o1) or (o3) is <= 0.1 lambda for large K_0. Hence sum_B P(O_B) >= 0.5 lambda K^2 for large K, E X_Q(s^h) >= 0.5 c_1 lambda K^2, and E m(Q) >= E|s^h cap Q| = E m^h(Q)+hE X_Q(s^h) gives lambda >= lambda^h+0.5 h c_1 lambda. []

## 6. Improvable boxes; the end of the path pays
A box R of side K' is *improvable* for s if s starts and ends outside R, s cap R is open, and for every path s' that starts and ends outside R and has in R the same sites and steps as s there is a path s'' with the same first and last site, the same sites and steps outside R and between R and its complement as s', with s'' cap R open and
|s'' cap R| > |s' cap R|, such that the part of s' after its last site in R is also the last part of s''.

**Lemma 6.1.** If s in O_n has m pairwise disjoint improvable boxes of side K', then N_n >= 2^{floor(m/(2K'^2))}.
*Proof.* Let m' = floor(m/(2K'^2)). At most K'^2m' <= m/2 of the boxes contain one of the last K'^2m' sites of s. Choose m' of the others, R_1,...,R_{m'}. Let L be a subset of {1,...,m'}. Go through the j in L in increasing order and replace the current path s' by s'' for R_j. This is possible, since the earlier steps did not change the path in R_j. The last K'^2m' sites of s are after the last visit to each R_j,
so they remain the last part of the path in all steps. The final path starts at 0, is open, and has n+g sites, 0 <= g <= K'^2|L| <= K'^2m'. Remove its last g sites; they belong to this last part. The result s^L is in O_n, and |s^L cap R_j| > |s cap R_j| for j in L, = for j not in L. So different L give different paths. []

## 7. Proof of Claim E
Fix p in (p_c,1), K_0 and h from Lemma 5.2, e = (lambda-lambda^h)/200, theta < 1/100 with 25 theta <= e, then K large, rho = e/K^2. Partition Z^2 into squares Q of side K; 3Q is the concentric square of side 3K. Call Q typical if (t1) the box 3Q has the property of Lemma 4.1; (t2) m(3Q) >= 9(lambda-e)K^2; (t3) m^h(Q) <= (lambda^h+e)K^2.
These properties depend on the sites in 3Q only, and the probability pi_K that Q is not typical tends to 0.

**7.1** (as in part 2, 7.1) There are at most 64^v connected sets V of v squares of the partition that contain the square of 0, and the probability that at least ev of the squares of V are not typical is <= 2^v pi_K^{ev/25}. For K large 128 pi_K^{e/25} <= 1/2. So with probability >= 1-2^{1-n/K^2} every such V with |V| >= n/K^2 has less than e|V| squares that are not typical. Assume this.

**7.2** Let s in O_n, n > 9K^2, V the set of the squares visited by s, v = |V| >= n/K^2. *Claim: for large n, 3Q is improvable for s for at least rho n squares Q in V, or s has at least rho n flexible boxes of side K_0 (all translates).*
Suppose not. Let V' be the set of the Q in V that are typical, for which 3Q is not improvable and contains no end of s. As rho n <= ev, |V'| >= (1-2e)v-18. Let Q in V'. Then s is in T(3Q) and visits Q, whose sites have depth >= K > 3 theta(3K) in 3Q. If |s cap 3Q| < m(3Q)-25 theta(3K)^2, then by (t1), applied to every path s' with the same sites and steps in 3Q, 3Q would be improvable. So
|s cap 3Q| >= m(3Q)-225 theta K^2 >= 9(lambda-2e)K^2. A site of s is in at most 9 of the squares 3Q. Hence 9n >= 9(lambda-2e)K^2((1-2e)v-18), and
      n >= (lambda-4e)vK^2-18K^2.
On the other hand, if Q in V is typical and contains no end of s, then s is in T(Q) and |s cap Q| <= m^h(Q)+hX_Q(s) <= (lambda^h+e)K^2+hX_Q(s). The sum of X_Q(s) over Q is at most the number of flexible boxes, so < rho n <= ev. Hence
      n <= (lambda^h+e)vK^2+ev+(ev+2)K^2 <= (lambda-197e)vK^2+2K^2.
Together 193 e v <= 20, which is false for large n. []

**7.3** Let O_n be not empty and take s in O_n. In the first case of the claim choose at least rho n/25 squares Q with disjoint 3Q; Lemma 6.1 with K' = 3K gives N_n >= 2^{floor(rho n/(450K^2))}. In the second case N_n >= 2^{rho n/K_0^2} by Lemma 3.2 of part 1 (its proof is for one path and its alternatives; "same weight" is here "open").
So outside an event of probability <= 2^{1-n/K^2}, O_n is empty or N_n >= 2^{delta n}. This is Claim E. []

## 8. Where to attack
1. Lemma 2.1, Step 1: the function F, its continuity on the compact set, and the use of the Crofton measure for a norm that may not be strictly convex. The constants: beta does not depend on kappa_1.
2. Lemma 2.1, Step 4: the area term kappa|R| for a part of diameter < c_2'K.
3. Lemma 3.1: number of open sites on the chord against the number of ports on both side arcs. (NV) is used only for chords with at most 3 open sites here, and with at most 5 in Lemma 3.2.
4. Lemma 3.2: the deformation argument (zeta covers a and b), and the cases x = a, x = b, x on Omega.
5. Lemma 4.1: blocks without site in Ext J are dropped; links may use sites of the old path s inside J, because all of s in Int J is removed.
6. Lemma 5.2 (i): the curve J_B is made for w, and is used for paths that are open for w' only.
7. Section 7: V is the set of all visited squares; the lower bound uses 3Q, the upper bound Q.

## 9. Bearing on the question; what stays open; literature
1. In the plane the conjecture is now proved for all laws with finite support except those with P(w_0 = max) = p_c^site(Z^2). Part 3 contains part 2 (new proof, without smallness of 1-p, without the filling lemma and without the corner computation).
2. P(w_0 = max) = p_c. The top value does not percolate, but lim M_n/n = 1, because at p_c a path can run through large open clusters with a density of other sites that tends to 0. So part 1 (price of a site < 1) does not apply; and (E1), (E2), (E3) fail (closed clusters are critical, g = 0). Not treated.
3. d >= 3: Section 3 is planar. For p > p_c in Z^d, d >= 3, a replacement of the linking lemma is needed.
4. Literature. Used: Russo, Kesten (critical values in the plane), Menshikov, Aizenman-Barsky (exponential decay), Kesten, Cox-Durrett (first-passage percolation), Menger, van den Berg-Kesten (resampling). The question when disjoint paths with given ends on the boundary of a disc exist is treated in general by Robertson and Seymour (Graph Minors VI, J. Combin. Theory Ser. B 41 (1986), 115-138: a cut condition);
   here only the easy special matchings of 3.0 are needed and Lemma 3.1 is proved directly. Nothing was found on the number of longest or of n-step open self-avoiding paths with exponential probability for p > p_c (sweep of 21 December 2026). Verdict for E, E': NEW AS FAR AS WE CAN TELL.

## 10. Proposed text for the sheet (LaTeX)
\begin{quote}
\textbf{Theorem (plane).} Let $d=2$ and let $\omega_0$ have finite support with $\mathbb P(\omega_0=\max\Theta)\ne p_c^{\rm site}(\mathbb Z^2)$. Then there is $\delta>0$ with $\mathbb P(|\Pi^{(n)}_{\max}|\le 2^{\delta n})\le e^{-\delta n}$ for all large $n$. In particular, for site percolation with $p>p_c$ the number $N_n$ of open self-avoiding paths with $n$ sites from the origin satisfies $\mathbb P(1\le N_n\le 2^{\delta n})\le e^{-\delta n}$.
\end{quote}
\emph{Proof in brief (supercritical case).} Cut a large box along a closed curve that meets as few open sites as possible (with a small reward for area). For such a curve $J$ every short crosscut with at most five open sites meets at least as many open sites as one of the two arcs of $J$ that it cuts off. Hence the ends on $J$ of the outer pieces of any path can be linked, in cyclic order, by disjoint open paths close to $J$: a common site of two outermost links
would give a crosscut with one open site and two ports on each side. The same argument from the other side turns the longest trace in the box into one open path. So a path with fewer sites in the box than the longest trace, up to $\varepsilon K^2$, can be improved in the box; the end of the path pays for the additional sites. A path with few improvable boxes is therefore almost as long as the longest traces in the boxes that it visits, and by resampling a fixed
gadget longest traces have linearly many boxes of a fixed size with a second filling. A union bound over the set of visited boxes finishes the proof.

---

## Errata after the checks (22 December 2026, 11:53 PT)

The text above is the audited version (md5 d37a75f825cb8996bda0bbcc7fd25eaa). Hostile audit A3 (`audit_hostile_A3.md`): Claims E, E' VALID, Claim H VALID with F2 and F3; blind reconstruction (`blind_reconstruction_A3.md`): all statements VALID. No proof is changed. Read the text with these corrections.

- **F1 (Lemma 2.1, Step 4, (2.3)).** The sites that change sides are those of R and of gamma if gamma is a chord of Int J, and those of R and of A if gamma is a chord of Ext J. In both cases they lie in the closure of R, which has diameter r. So (2.3) should read T(A) <= T(gamma°)+kappa(r+1)^2. The rest of Step 4 does not change (kappa(r+1)^2 >= 1 if T(A) > T(gamma°), so r >= 50w for large K).
- **F2 (Lemma 3.1, (3.1)).** T(gamma_v) counts only the sites of gamma_v in E; the end y_v may be an open site of J. The words "y_v is not a port" are wrong for outer pairs: y_v can be a port of an inner pair of the same group. True and sufficient: y_v is different from the ends of the tau_v pairs that cover it, and y_v is not an end of a top pair.
  In the proof of Lemma 3.2 the count is then: if a lies in A^i, each of the tau_i pairs for u_i covers y_i and not a, so one of its ends lies on A^i between y_i and a; each of the tau_{i+1} pairs for u_{i+1} has an end on A^i between a and y_{i+1}; together with a this gives at least tau_i+tau_{i+1}+1 ports on A^i.
- **F3 (Lemma 3.2).** The boundary curve of V can pass more than once through a site, also through x. Take for zeta a simple closed curve around Omega that is contained in this boundary curve. Then x is counted at most once, and the proof is correct as it stands.
- **F4 ((E2)).** Kesten's Proposition 5.8 is about edges. The version for sites on the lattice with diagonals follows from the exponential decay of the closed clusters and the van den Berg-Kesten inequality, as in Lemma 3.5 of part 1.

*Addition (evidence only).* `code_A/linking_test.cpp` carries out the construction of Section 3 for site percolation (p = 0.65 to 0.9, boxes of side 100 to 300) and random dense open paths: curve with (NV), ports, matching, links, and it checks that the links are disjoint and give one path. About 360 paths, up to 190 pairs of ports, no failure.
With (NV) for chords with at most 5 open sites the two access paths of Lemma 3.2 existed for all 3946 top pairs; with (NV) only for chords with at most 3 open sites they failed once in about 1350 cases.
