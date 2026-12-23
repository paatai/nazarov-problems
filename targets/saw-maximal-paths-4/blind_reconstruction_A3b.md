Curated by Paata Ivanisvili

# Blind reconstruction of blind_statements_A3.md (N210, above the percolation threshold), second reader

## 0. Sources, times, level
- Read: `blind_statements_A3.md` (md5 39344b6f9c7ff0f559a57c3dac4a0e61), `constructor_A2.md` (md5 715ce314a25120b5c0987390402833e8; below "A2"), `targets/saw-maximal-paths-2/constructor_A_part5.md` (md5 4e770278cc8c14fed9289f22f4add6cc; below "part 5"), the rules.
- Start 14:57 PT, 22 December 2026. The complete route was found without hints; it was saved at 15:41 PT (six minutes after the time set for level 1) and put into the first version of this file at 15:42 PT. `blind_hints_A3.md` was not opened at any time. **Level 1.**
- Not opened: constructor_A3.md, coauthor_remarks_A3.md, reader_A3.md, NOTE_A3.md, blind_reconstruction_A3.md, audit files, /tmp/coord files. The folder was not listed.
  Disclosure: A2, Section 8, item 3 and part 5, Section 7 (both allowed) describe the difficulty with diagonal faces. The list of allowed tools in the statement file (Menger, sets of finite perimeter, block estimates) influenced the choice of the route.

## 1. Verdicts
| Statement | Verdict | Level |
|---|---|---|
| 1: (Pl) for every d >= 2, p_c < p < 1 | VALID (proof in Sections 2-9) | 1 |
| 2: P(N_n <= 2^{delta n}) <= e^{-delta n} for p_c < P(w_0 = max) < 1 | VALID (Section 10: Statement 1 and Section 6 of part 5) | 1 |

No correction of the statements is needed.

**Idea.** A *pattern* is a large fully open cube with a closed cube T in its middle. If s enters the open cube deeply, A2 gives a place at a face of T. So one has to show that s cannot avoid all patterns. If s avoids a pattern with a typical surrounding, there is a scale l such that the ball of radius l is free of s, and s comes to distance < 2l. Every connection from s to the free ball costs s dearly:
two sites of one strand with disjoint connections to the ball are at distance >= (l/polylog l)^d along s, since otherwise a detour through a long cycle in the ball would give a longer filling. So behind each connection there are two long disjoint pieces of s ("arms"). On a flat part of the boundary of the free region this gives more disjoint open paths in the normal direction than percolation allows.

## 2. Blocks
**Conventions.** |.| = maximum norm, also for block indices; diameters are with respect to |.|. "Connected" refers to nearest neighbours, "*-connected" to |x-y| = 1. C, c > 0 denote constants that depend on d, p, m only. m is a large odd number, fixed in (2.1) below, and larger than 10(t+10D_1), t and D_1 from Section 6 of A2 (they depend on d only).
Blocks: B_i = mi+{-(m-1)/2,...,(m-1)/2}^d, B_i^* = union of the B_j with |j-i| <= 1 (i in Z^d). For a set V of indices let La(V) = union of the B_i^*, i in V. V(z,r) = {i : |i-z| <= r}. A set of sites *visits* i if it meets B_i.

**Good blocks.** i is good if (G1) one component C_i of the open sites of B_i^* contains every open connected subset of B_i^* of diameter >= m/4, and (G2) every B_j, |j-i| <= 1, contains an open connected set of diameter >= m/4.
*Known theorem used (Grimmett-Marstrand, Pisztora, Antal-Pisztora for d >= 3; classical for d = 2):* for p > p_c, P(i is good) -> 1 as m -> infinity.
If i, j are good and |i-j| <= 1, then C_i and C_j meet (take the open set in B_i from (G2)). If A is an open connected set of diameter >= 2m that visits a good i, then A contains a connected subset of B_i^* of diameter >= m/4; so A meets C_i. (2.0)

**Property PP(n_1) in V:** every *-connected set of k >= n_1 indices in V contains at most k/50 bad blocks.
**(2.1)** *If m is large, then PP(n_1) fails in V with probability <= 2|V|2^{-n_1}; the same holds with k/100 instead of k/50.* There are at most |V|(e3^d)^k such sets, at most 2^k choices of the bad blocks in it, and among k/100 bad blocks there are k/(100*5^d) independent ones. So take m with 2e3^d P(bad)^{1/(100*5^d)} <= 1/2.

**(2.2) Topology.** Let V be a finite box of indices, A in V connected, Th a component of V\A. Then S = {x in A : x has a neighbour in Th} is *-connected, and |S| >= min(diam A, diam Th, side of V) (smallest side). The same holds for {x in Th : x has a neighbour in A}.
*Proof.* V\Th is connected (the other components of V\A are attached to A). For two complementary connected subsets of a box the boundary is *-connected (A2, Lemma 6.2(b): the unit squares generate the cycle space). If S is contained in a cube H smaller than V, then V\H is connected and does not meet S, so it is contained in Th or in V\Th; so A or Th is contained in H. []
**(2.3) Isoperimetry** (standard). For a cube V and Th in V the number of sites of V\Th with a neighbour in Th is >= c min(|Th|,|V\Th|)^{(d-1)/d}.

**Lemma 2.4.** Let V be a box with sides >= 4n_1 and PP(n_1), and let a set of at most n_1/2 indices be *marked*. The good unmarked indices of V have exactly one component of diameter >= n_1; call it G_0(V) (or G_0(V,marks)). Every connected set of indices of V of diameter >= n_1 meets it.
*Proof.* Let A be a component of the good unmarked indices with diameter >= n_1, and P a connected set of diameter >= n_1 with P cap A empty. Let Th be the component of V\A that contains P. The set {x in Th : x has a neighbour in A} is *-connected, has >= n_1 elements by (2.2), and consists of bad or marked indices. By PP at least 49/50 of them are good, so more than n_1/2 are marked, a contradiction. This gives uniqueness and the last statement.
*Existence.* Suppose that all components A have diameter < n_1. A lies in a cube H of side n_1, and V\H is connected; let Th_A be the component of V\A that contains V\H, and A^ = V\Th_A, so diam A^ < n_1. An index of Th_A next to A^ is next to A, so it is bad or marked. Two sets A^, A'^ are nested or disjoint and not adjacent. So the rest V_0 of V outside the maximal sets A^ consists of bad and marked indices,
and it is *-connected (replace the passage of a path through A^ by a *-path in {x in Th_A : x next to A}, (2.2)). Every cube of side n_1+1 contains a point of V_0, so diam V_0 >= n_1, and PP gives more than n_1/2 marked indices, a contradiction. []

Consequence: if V' is a box in V with sides >= 4n_1, then G_0(V',marks) is contained in G_0(V,marks).

**Lemma 2.5 (cuts).** Let n_2 = n_1^{2d+1}, n_1 large. Let V be a cube with PP(n_1), BB in V a cube of side u >= n_2, and X = union of the C_i, i in G_0(BB). Let U_1,...,U_k be open connected sets in the union of the B_i, i in V, of diameter >= 3n_1m, and let v be the number of indices visited by their union. If Y is a set of sites that meets every open path in La(V) from X to the union of the U_j (paths with one site included), then |Y| >= c min(v,u^d)^{(d-1)/d}.
*Proof.* Mark the i in V with Y cap B_i^* not empty; let M be the set of the marked indices, |M| <= 3^d|Y|. Assume |M| <= c_3u^{d-1}, c_3 = c_3(d) small (otherwise we are done). G_0(BB) is formed without marks. Let AA be the set of the good unmarked i in V for which C_i is joined to X\Y by an open path in La(V)\Y. A good unmarked index with a neighbour in AA is in AA. The unmarked indices of G_0(BB) are in AA. No U_j visits an index of AA, by (2.0).
So the set of the indices visited by U_j is contained in one component of V\AA. Let Up_1,...,Up_q be the different components that occur; their diameters are >= n_1 and |Up_1|+...+|Up_q| >= v.
(a) *Inside BB.* Let W be a component of BB\AA of diameter >= n_1, and W^ the union of W and of the components of BB\W of diameter < n_1. For every other component Th of BB\W the set {x in W : x has a neighbour in Th} is *-connected, has >= n_1 elements, and consists of bad or marked indices (its elements have a neighbour in AA). So by PP the inner boundary of W^ has at most C|M cap W| elements, and by (2.3) min(|W^|,|BB\W^|)^{(d-1)/d} <= C|M cap W|.
We have |W^| <= |BB|/2: the components of W\M do not meet G_0(BB), so they have diameter < n_1 (Lemma 2.4); W meets G_0(BB), whose unmarked indices are in AA, so W cap M is not empty, and each component of W\M is adjacent to it; so |W| <= (1+2dn_1^d)|M| and |W^| <= (2n_1+1)^d|W| <= Cn_1^{2d}c_3u^{d-1} < u^d/2.
Hence the sum of all |W^| is at most (C|M|)^{d/(d-1)} <= (Cc_3)^{d/(d-1)}u^d. Let BB' be the concentric cube of side about u/2. For small c_3 the W^ cover at most |BB'|/10 indices and have at most Cc_3u^{d-1} boundary indices. So by (2.3) in BB' the complement of the W^ in BB' has a component Th* with |Th*| >= |BB'|/2.
(b) If Up_a meets BB', then the components of Up_a cap BB that meet BB' have diameter >= n_1; so Up_a cap BB' is contained in the union of the W^. So Th* is disjoint from every Up_a. Let Th_a be the component of V\Up_a that contains Th*, and S_a = {x in Up_a : x has a neighbour in Th_a}. S_a is *-connected, has >= n_1 elements, all bad or marked; so |M cap S_a| >= (49/50)|S_a|, and by (2.3) |S_a| >= c min(u^d,|Up_a|)^{(d-1)/d}.
The S_a are disjoint. Summing over a, |M| >= c Sum_a min(u^d,|Up_a|)^{(d-1)/d} >= c min(u^d,v)^{(d-1)/d}. []

## 3. Pattern and environment
**Pattern.** R_b is a large integer (number of blocks), fixed in Section 9. Pat = "all sites of T = {-t,...,t}^d are closed, all other sites of the blocks B_i, |i| <= R_b, are open". Note that T is contained in B_0.
**Environment.** For a configuration om~ and l = 2^k put n_1 = n_1(l) = ceil(C_0 log l), n_2 = n_1^{2d+1}, n = n_2^2, and let Env_l(om~) be the event that (i) at most k/100 bad blocks are in every *-connected set of k >= n_1 indices in V(0,50l), and (ii) the finitely many conditions (E1), (E2) on flows in Section 7 hold at scale l.
C_0 is so large that (i) fails with probability <= l^{-1} (by (2.1)).
**Standing assumption (A).** om' is a configuration in V(0,50l) with Pat; it agrees outside the blocks B_i, |i| <= R_b, with a configuration om~ for which Env_l holds; l >= R_b/4, and R_b is large. Q is a box that contains all B_i, |i| <= 50l; s is a path without ends in Q, open in Q (for om'), whose strands in Q are the unique longest open filling of L_Q(s).

**(3.1)** *PP(n_1) holds for om' in V(0,50l).* Let |i| >= 2 and i good for om~. Then i is good for om': let H be the union of the B_j, |j-i| <= 1, |j| <= R_b. If H is empty, nothing has changed in B_i^*. Otherwise H is a box, fully open in om', and by (G2) for om~ it meets C_i(om~) in an open set of diameter >= m/4. An om'-open connected set A in B_i^* of diameter >= m/4 either meets H or is om~-open and so contained in C_i(om~).
So all these sets are in one component. Hence only the 3^d indices |i| <= 1 can be additional bad blocks, and k/100+3^d <= k/50 for k >= n_1 (R_b large). []

Let N(s) be the set of the indices visited by s, and let la be the largest integer with V(0,la) cap N(s) empty. **We assume l <= la < 2l and la >= R_b-2 and derive a contradiction (Sections 4-8).** Since s has no end in Q, every piece of s in the region can be followed in both directions until it leaves V(0,50l).

## 4. Free cubes, stems, long detours
A cube V(z,r) is *free* if it does not meet N(s). Let F_0 be the component of 0 in {z : |z| <= 19l, V(z,n) free}, and EE = union of the V(z,n), z in F_0. Then EE contains V(0,la). A free cube V(z,r), r >= n_2, is *linked* if it is contained in V(0,la) or in some V(z',n), z' in F_0. Free cubes contained in a linked cube are linked.
For a free cube let X(z,r) = union of the C_i, i in G_0(V(z,r/2)). These sites are in blocks of V(z,r/2+1), so they are not in s.
A *stem* is an open path in La(V(0,49l)) whose first site is in s, whose other sites are not in s, and whose last site is in X(z,r) for a linked free cube V(z,r), r >= n_2.

**Lemma 4.1 (long detour).** There is G >= c(l/n_1)^d such that: if P, P' are disjoint stems with first sites a, a', then there is an open path from a to a' in La(V(0,50l)) whose other sites are not in s and which has at least G sites besides a and a'. So, if a = s_i and a' = s_j are on the same strand of s in Q, then |i-j| > G.
*Proof.* The last claim follows from the first: otherwise replacing s_i,...,s_j by the new path (or its reverse) gives another open filling of L_Q(s) that is at least as large.
*(a) A long open cycle.* Divide V(0,l/2) into cells of side 20n_1. There is a cyclic sequence of cells Z_1,...,Z_q, q >= c(l/n_1)^d, such that consecutive ones have a common face and two cells at cyclic distance >= 3 are not neighbours, not even diagonally (follow a Hamiltonian cycle of a sublattice of cells with spacing 4). By Lemma 2.4 for the boxes Z_j u Z_{j+1} there is an open closed walk in the union of the C_i, i in the sets G_0(Z_j u Z_{j+1}), that goes once around.
Give each site of the region the label j in Z/q of a nearest cell Z_j; along an edge the label changes by at most 2. So closed walks have an integer winding number, which is additive. A closed walk decomposes into simple cycles and edges that are used back and forth. So there is a simple open cycle O with winding number different from 0. It has a site with label j or j+1 for every j, so it has at least q/2 sites. It is contained in the blocks of V(0,la), so it is free of s. Put G = floor(q/4)-2.
*(b) Menger.* Let H be the graph of the open sites in La(V(0,50l)) that are not in s, together with a and a'. *No single site y separates {a,a'} from O in H.* One of P, P' does not contain y, say P. Mark the at most 3^d indices i with y in B_i^*. P ends in X(z,r) and starts outside the free cube V(z,r); so it visits in V(z,r-1) a connected set of indices of diameter >= r/2-3 >= n_1. By Lemma 2.4 it visits an index i of G_0(V(z,r-1),marks), and by (2.0) it meets C_i, which does not contain y.
For two free cubes V, V' of side >= n_2 whose intersection contains a cube V'' of side >= 4n_1+2, the sets G_0 of V, V' (shrunk by 1, with these marks) both contain G_0 of V'' (shrunk). V(z,r) is linked, so there is a chain of such free cubes from V(z,r) to V(0,la). So P is joined in H\{y} to all C_i, i in G_0(V(0,la-1),marks), and O meets one of them by Lemma 2.4 and (2.0). So y does not separate.
By Menger's theorem there are two disjoint paths in H from {a,a'} to O; they start at a and at a', and we may assume that only their last sites o, o' are in O. The longer of the two arcs of O between o and o' completes them to the path that we want. []

**Lemma 4.2 (arms).** Let P_1,...,P_k be disjoint stems with first sites a_1,...,a_k. The *arms* of a_j are the two pieces of s of floor(G/2) sites that precede and follow a_j (shorter, if s leaves Q before). All 2k arms are pairwise disjoint and contain no a_j. If D is a set of sites in the blocks of V(0,50l), then at most C|D|/G arms do not leave D.
*Proof.* Lemma 4.1; an arm that does not leave D has floor(G/2) sites in D. [] (If |D| < G/3, all arms leave D. If D is contained in a ball of radius Cl, at most Cn_1^d arms do not leave D.)

## 5. Density
**Lemma 5.1.** Let n <= rho <= 2l+1, let V(z,rho) be a linked free cube, |z| <= 20l, and let ix be an index visited by s with |ix-z| = rho+1. Then there are at least c_4 rho^{d-1} disjoint stems in the blocks of V(ix,4rho+1); they end in X(z',r') for a cube V(z',r') contained in V(z,rho) with r' > rho/2. Here c_4 > 0 depends on d, p, m only.
*Proof.* Let rho_j = 2^jn_2, 0 <= j <= J, rho/2 < rho_J <= rho. There are z_j with |ix-z_j| = rho_j+1 and V(z_j,rho_j) contained in V(z,rho): let the k-th coordinate of z_j be the point of [z_k-(rho-rho_j),z_k+(rho-rho_j)] closest to the k-th coordinate of ix. Let V_j = V(ix,4rho_j), and let k_j be the maximal number of disjoint open paths in La(V_j) from s to X(z_j,rho_j) with only the first site in s; these are stems.
By Menger's theorem and Lemma 2.5 (V = V_j, BB = V(z_j,rho_j/2), U = the pieces of s in the blocks of V_j that have diameter >= 3n_1m)
(5.1) k_j >= c min(v_j, rho_j^d)^{(d-1)/d}, v_j = number of the indices visited by these pieces.
s visits ix and leaves V_j, so v_j >= 4rho_j and k_j >= c rho_j^{(d-1)/d} for all j. By Lemma 4.2 at least k_j of the 2k_j arms of a maximal system leave the blocks of V(ix,7rho_j): if rho_j <= c l/n_1, all of them do; for larger rho_j at most Cn_1^d do not, and this is less than k_j. Each of these k_j disjoint arms visits at least 2rho_j indices of V(ix,7rho_j), which is contained in V_{j+1}; an index is visited by at most m^d disjoint paths.
So v_{j+1} >= c k_j rho_j. With kappa_j = min(1, k_j/rho_j^{d-1}) we get from (5.1) kappa_{j+1} >= c_6 kappa_j^{(d-1)/d}, c_6 <= 1, and kappa_0 >= n_2^{-d}. So log(1/kappa_J) <= d log(1/c_6)+(1-1/d)^J d log n_2. Since rho >= n = n_2^2, 2^{J+1} >= n_2, so the last term tends to 0 as l -> infinity. []

**Lemma 5.2.** Let E_l be the union of the cubes l^{-1}(i+[-1/2,1/2]^d), i in EE, and G_18 = (-18,18)^d. There are constants c_7 > 0, C_9 (depending on d, p, m only) such that for large l
(i) (-1,1)^d is contained in E_l; (ii) |G_18 \ E_l| >= c_7; (iii) the perimeter of E_l in G_18 is <= C_9; (iv) at most Cnl^{d-1} indices i in EE, |i| <= 18l, are not in EE' = union of the V(z,n/4), z in F_0;
(v) for every i in EE with |i| <= 18l+3n that has a neighbour outside EE there are c_4n^{d-1} disjoint stems in the blocks of V(i,7n).
*Proof.* (i) EE contains V(0,la), la >= l. (ii) By the choice of la there is an ix in N(s) with |ix| = la+1. By Lemma 5.1 with z = 0, rho = la, and Lemma 4.2 at least c l^{d-1} disjoint arms cross V(ix,7la)\V(ix,4la+1). So s visits at least c l^d indices in V(0,17l), and none of them is in EE.
(v) Let i in V(z,n), z in F_0, and let i' be a neighbour of i outside EE. Then z' = z+i'-i is not in F_0, |z'| <= 19l, z' is a neighbour of z, so V(z',n) is not free and there is an ix in N(s) with |ix-z| = n+1. Lemma 5.1 with rho = n gives the stems, and V(ix,4n+1) is contained in V(i,7n).
(iii) Let i_1,...,i_q be a maximal set of such indices i with mutual distances > 15n. The stems in (v) for different i_j are disjoint, so there are q c_4n^{d-1} disjoint stems in V(0,19l). At least 2q c_4n^{d-1}-Cn_1^d arms leave V(0,20l), and disjoint paths leave it through different sites; so q n^{d-1} <= Cl^{d-1}. All boundary indices of EE in V(0,18l) are in the union of the V(i_j,15n).
EE is a union of cubes of side 2n+1; so a line parallel to a coordinate axis meets EE cap V(i_j,15n) in at most C intervals, and EE has at most Cn^{d-1} boundary faces in V(i_j,15n). So the number of the boundary faces in V(0,18l) is at most Cq n^{d-1} <= Cl^{d-1}.
(iv) If i in V(z,n), z in F_0, is not in EE', then a shortest path from z to i leaves F_0 (otherwise i in F_0), so there is a visited index at distance <= 2n from i, and hence a boundary index of EE at distance <= 2n from i. So i is in the union of the V(i_j,18n), which has at most Cq n^d <= Cnl^{d-1} elements. []

## 6. The flow constant
Let nu be a unit vector and (nu,f_2,...,f_d) an orthonormal basis. For x in R^d put K(x;w,al,be) = {y in Z^d : |(y-x).f_j| <= w/2 for j >= 2, al <= (y-x).nu <= be}; (y-x).nu is the *height* of y. Bottom layer: height < al+1; top layer: height > be-1. Let F(K) be the maximal number of disjoint open paths in K from the bottom layer to the top layer; by Menger it is the minimal size of a *cut*, a set of open sites that meets all these paths.
Along a step the height changes by at most 1. So F increases with w and decreases if [al,be] is replaced by a larger interval. Changing one site changes F by at most 1. Let a_H = limsup_{w -> inf} sup_x E F(K(x;w,0,H))/w^{d-1} (non-increasing in H) and c_nu = inf_H a_H.

**Lemma 6.1.** There is C_1 = C_1(d) such that for every nu, eps > 0 and 0 < h <= 1 there are H and w_0 such that for all w >= w_0 and all x
(a) P(F(K(x;w,0,H)) > (c_nu+eps)w^{d-1}) <= CH/(eps^2 w^{d-1});  (b) P(F(K(x;w,-hw,hw)) < (c_nu-C_1h-eps)w^{d-1}) <= w^{-1/2}.
*Proof.* (a) Choose H with a_H < c_nu+eps/2. The variance of F is at most the number of sites of K, <= CHw^{d-1} (Efron-Stein). Use Chebyshev's inequality.
(b) *Mean.* K(x;Nw,-hw,hw) is divided into N^{d-1} cylinders of the form K(x';w,-hw,hw). The union of minimal cuts in these and of all sites at distance <= 1 from their lateral sides is a cut of the large cylinder. So F(large) <= sum of the F(small) + N^{d-1}C_1hw^{d-1}/4. Taking expectations and N -> inf (F is monotone in w, so multiples of w are enough for the limsup), sup_{x'} E F(K(x';w,-hw,hw)) >= (a_{2hw}-C_1h/4)w^{d-1} >= (c_nu-C_1h/4)w^{d-1}.
Every x is at distance <= d from a translate of x' by a vector of Z^d; so F(K(x;w,-hw+3d,hw-3d)) is stochastically at least F(K(x';w,-hw,hw)) minus C_1hw^{d-1}/4 (paths that leave the new cylinder pass a lateral layer). Applying this with h+3d/w instead of h, E F(K(x;w,-hw,hw)) >= (c_nu-C_1h-eps/2)w^{d-1} for all x and large w.
*Variance.* Let F^y be the value after resampling the site y. By Efron-Stein Var F <= Sum_y E(F^y-F)_+^2 <= E #{y in K closed : opening y increases F}. Let y be such a site and Z a minimal cut. After opening y, Z is no longer a cut; so there are open paths g_b from the bottom layer to a neighbour of y and g_t from a neighbour of y to the top layer that do not meet Z. Let k_1 = ceil(C_0 log w), and suppose that PP(k_1) holds near K (this fails with probability <= w^{-d}).
If y has distance >= Ck_1m from the complement of K and from the two layers, then g_b and g_t visit >= k_1 indices in a cube V of side 5k_1 around y; by Lemma 2.4 and (2.0) they are joined by an open path in La(V), a subset of K, and this path must meet Z. So y has distance <= Ck_1m from Z. Hence the number of the sites y is at most (Ck_1m)^d|Z| + Ck_1m w^{d-1} <= (log w)^C w^{d-1}, and Var F <= (log w)^C w^{d-1}+1. Chebyshev's inequality gives (b) for d >= 2 (the bound is (log w)^C/(eps^2w^{d-1})). []

## 7. Flat points
Let c_12 > 0 be the constant of (8.2) below; it depends on d, p, m only. Fix eps = c_12/32 and h = min(1/8, c_12/(32C_1), c_12/(32C_2)), C_2 = C_2(d) from Section 8.
Let KK be the class of the measurable sets E in G_18 with (-1,1)^d contained in E, |G_18 \ E| >= c_7 and perimeter <= C_9 in G_18. It is compact in L^1(G_18). For E in KK the relative isoperimetric inequality shows that the perimeter is positive; so the reduced boundary contains a point x_E in G_18. By De Giorgi's structure theorem there is a unit vector nu_E such that the sets (E-x_E)/r converge to {y.nu_E < 0} in L^1_loc as r -> 0.
Take H_E = H(nu_E,eps) from Lemma 6.1, then de_E > 0 small (condition (8.6)), then r_E <= 1/(40d) such that B_E = {|y-x_E|_2 < 10dr_E} is contained in G_18 and the measure of B_E cap (E symmetric difference {(y-x_E).nu_E < 0}) is <= de_E r_E^d/2. If E' in KK satisfies |E' symmetric difference E| < de_E r_E^d/2, the same holds for E' with de_E r_E^d.
By compactness finitely many E(1),...,E(k_0) suffice for all E' in KK. As x_E is not in the open set (-1,1)^d, B_E does not meet (-1/2,1/2)^d.

**Definition of Env_l, part (ii).** For every k <= k_0, with E = E(k), nu = nu_E, x = lm x_E, w = r_E lm, H = H_E, t_j = hw/4+jH, 0 <= j < J_0 = floor(hw/(4H)):
(E1) F(K(x;w,-hw,hw)) >= (c_nu-C_1h-eps)w^{d-1}; (E2) F(K(x;w,t_j,t_j+H)) <= (c_nu+eps)w^{d-1} for all but at most w^{1/2} of the j.
By Lemma 6.1, and Markov's inequality for the number of the exceptions in (E2) (its mean is <= C/eps^2), P(Env_l fails) <= C_{13} l^{-1/2} for large l, with C_{13} independent of l.

## 8. The contradiction
Assume (A), l <= la < 2l, la >= R_b-2. By Lemma 5.2 E_l is in KK. Take the corresponding E = E(k), and nu, x, w, H, de as above; S = w^{d-1}. All flows in Section 7 refer to om~, all paths below are open for om'. "Site of EE" means a site in a block B_i, i in EE. o(S) refers to l -> infinity.
By the choice of k and Lemma 5.2(iv), the number of the sites of K(x;w,-hw,hw) of height > hw/20 in EE, and the number of those of height < -hw/20 that are not in EE', are at most de' w^d, de' = C de + o(1).

**(8.1) Choice of the heights.** There is t_0 in [-hw,-hw/2] such that at most (C de'/h)S sites of K(x;w,-hw,hw) with height in [t_0,t_0+2) are not in EE'. There is a j such that (E2) holds for t_j, at most (CH de'/h)S sites with height in [t_j,t_j+H] are in EE, and at most o(S) of them are in blocks B_i with la < |i| <= R_b.
(Averaging over ~hw layers and over the J_0 slabs; J_0 is of order w, and with suitable C each of the last two conditions holds for at least 3/4 of the j. For the last condition: this shell is empty or has thickness <= 2 blocks, so it has O(l^{d-1}) sites, and the number of the slabs is of order w.) Put t^- = t_j, t^+ = t_j+H, K_- = K(x;w,t_0,t^+), Top = top layer of K_-, Sl = K(x;w,t^-,t^+). K_- does not meet T.

**(8.2) Many stems.** *There are at least c_12 S disjoint stems in the part of K_- with |height| <= hw/5, ending in sets X(z',r'), V(z',r') contained in V(z,n), z in F_0, r' > n/2.* Consider lines parallel to nu through the central part (side w/2) of the base. For at least half of them (in measure) there is a point of EE with height in [-hw/8,-hw/20] and a point outside EE with height in [hw/20,hw/8], if de'/h is small. So the projection of the boundary of EE in the central part with |height| <= hw/8 has measure >= cS.
Let i_1,...,i_q be a maximal set of boundary indices of EE there with mutual distances > 15n. The boundary is covered by the blocks of V(i_j,16n), whose projections have measure <= C(nm)^{d-1}. So q >= cS/(nm)^{d-1}, and Lemma 5.2(v) gives the claim. (Here nm = o(hw).)

**(8.3) A maximal system.** Let X be the union of all X(z',r') with V(z',r') contained in V(z,n), z in F_0, r' >= n/2. X does not meet s. Let LL be a set of maximal cardinality of disjoint open paths in K_- from X to (s cap K_-) u Top that have only their last site in this set. *We can choose LL such that all first sites a of the stems in (8.2) are among the last sites of its paths.*
This is the augmentation form of Menger's theorem: a non-maximal system of disjoint A-B paths can be replaced by one with one more path whose set of ends contains the old set of ends (Diestel, Graph Theory, Section 3.3). Apply it starting with the reversed stems, shortened such that only their first sites are in X.
*|LL| >= (c_nu-C_1h-eps-Cde'/h)S.* By Menger |LL| is the size of a set Y that meets all these paths. By (E1) and monotonicity there are (c_nu-C_1h-eps)S disjoint open paths in K_- from its bottom layer to Top. At most (Cde'/h)S of them start outside EE'. Let g be one that starts in a block B_i, i in V(z,n/4), z in F_0. It visits a connected set of indices in V(z,n/2-1) of diameter >= n/4-2; by Lemma 2.4 and (2.0) it meets X(z,n).
So g contains a path from X to (s cap K_-) u Top, and it meets Y.

**(8.4) Arms.** Let LL_s be the set of the paths in LL that end in s. Reversed, they are disjoint stems. By Lemma 4.2 their last sites a have 2|LL_s| disjoint arms, which contain none of the sites a and do not meet the other sites of the paths in LL. Follow each arm until it reaches Top or leaves K_-. *At most (C_2h+Cde'/h)S+o(S) arms do not reach Top.*
Such an arm stays in K_- (at most Cn_1^d arms by Lemma 4.2), or its last site before it leaves K_- is at distance <= 1 from a lateral side (at most C_2hS sites), or this site has height < t_0+1. In the last case it is in s and so not in EE'; there are at most (Cde'/h)S such sites. (The arms are disjoint, so a site is counted for one arm only, or for two if it is a itself.)

**(8.5) Counting.** Let Z be a minimal cut of Sl for om~, together with all sites of Sl in the blocks B_i, |i| <= R_b. By (8.1) |Z| <= (c_nu+eps)S+(CHde'/h)S+o(S), since these additional sites are in EE or in the shell la < |i| <= R_b. Every om'-open path in K_- from a site of height < t^-+1 to Top meets Z: take its part after the last site of height < t^-+1.
For P in LL let the *tree* of P be P, if P does not end in s, and P together with its two arms otherwise. The trees are pairwise disjoint. If P starts at height < t^-+1 and does not end in s, then P meets Z. If P starts there and ends in a in s, then P followed by an arm that reaches Top is a path to Top (if a is in Top, P itself is), so the tree contains a site of Z unless both arms are lost; if moreover a has height < t^-, then each arm that reaches Top starts at height < t^-+1 and contains a site of Z itself, and the two arms are disjoint.
At most (CHde'/h)S paths P start in Sl, because X is contained in EE. By (8.2), (8.3) at least c_12S of the sites a have height <= hw/5 < t^-. So
|Z| >= |LL| + c_12 S - (number of arms that do not reach Top) - (CHde'/h)S.
Therefore c_nu+eps+CHde'/h+o(1) >= c_nu-C_1h-eps-Cde'/h+c_12-C_2h-Cde'/h-CHde'/h, that is
(8.6) c_12 <= 2eps+(C_1+C_2)h+C(1+H)de'/h+o(1).
The first two terms are <= c_12/8. We choose de_E so small that the third term is <= c_12/8 (and the smallness in (8.2) holds). So (8.6) is false for large l. This contradiction proves:

**Proposition 8.7.** *There is R_* such that for R_b >= R_*, l = 2^k >= R_b/4 and (A): it is impossible that l <= la < 2l and la >= R_b-2.* []

## 9. Proof of Statement 1
**9.1 A visited pattern.** Take R_b >= R_* such that the sum of P(Env_l fails) over l = 2^k >= R_b/4 is <= 1/2 (possible by Section 7). For xi in Z^d let Pat(xi), Env_l(xi) be the events translated by m xi. Let Env'(xi) be the event that some configuration om~ agrees with om outside the blocks B_i, |i-xi| <= R_b, and satisfies Env_l(xi) for all l = 2^k >= R_b/4.
Env'(xi) depends only on the sites outside these blocks and has probability >= 1/2; Pat(xi) depends only on the sites in these blocks. So P(Pat(xi) and Env'(xi)) > 0. By ergodicity, for every eps_1 > 0 there is l_1 = 2^{k_1} such that with probability >= 1-eps_1 the cube V(0,l_1/4) contains a xi with Pat(xi) and Env'(xi).
Let Env''(xi) be defined like Env'(xi), but only with the l <= l_1; it depends on the blocks of V(xi,50l_1+1). Divide the indices into translates of V(0,l_1/4). Call such a cube *rich* if it contains a xi with Pat(xi) and Env''(xi). Cubes are rich with probability >= 1-eps_1, independently if their distance is >= C(d) cubes. So, if eps_1 = eps_1(d) is small, the probability that b* contains a connected set of >= cM/(l_1m) cubes that are not rich tends to 0 as M -> infinity (counting lattice animals).
Let M be so large that this probability is <= pi. We show that otherwise the property in (Pl) holds.

Let Q, s be as in (Pl). s visits b and has no end in Q, so it leaves b*. A piece of s goes from b to distance M from b; it visits a connected set of >= cM/(l_1m) cubes, so a rich one. For M large the blocks of V(xi,50l_1+1) for its xi are contained in b*. Let xi = 0 (translate). Then s visits an index at distance <= l_1/2 from 0, so la < l_1/2.
Suppose la >= R_b-2. Take l = 2^k with l <= la < 2l. Then R_b/4 <= l <= l_1 and (A) holds, in contradiction to Proposition 8.7. So la <= R_b-3: *s visits a block B_i with |i| <= R_b-2.*

**9.2 The place.** (This is Lemma 6.2(a),(c),(d) of A2 for the pattern.) s has no geometric bump and no geometric free turn all of whose sites are open and in Q, since the strands are the unique longest open filling. Let k = k_d, D_1 = 2k+2, C_A = D_1+1+2dk, t = 4C_A+10 as in A2, and R = mR_b+(m-1)/2. All sites x with |x| <= R outside T = [-t,t]^d are open.
Let Y_0 = {x : t+D_1+1 <= |x| <= R-D_1}. Y_0 is connected, and for x in Y_0 all sites of B(x,D_1) are open. s has a site with |x| <= R-m and leaves {|x| <= R}; so it has a site in Y_0. *Every open Euclidean ball B_2(x,k), x in Y_0, contains a site of s.* This holds for one x. If it does not hold for all, there are neighbours x, x' in Y_0 such that B_2(x,k) contains no site of s and B_2(x',k) contains a site y of s.
Then y has distance <= 1 from B_2(x,k), and B(y,k) is contained in B(x',D_1), so all its sites are open. By Lemma 5.1 of A2 s has a bump or a free turn in B(y,k), a contradiction.
Apply this to x = (t+D_1+1)e_1: there is y_0 in s with |y_0-x|_2 < k; so (y_0)_1 > t, |y_0'| < k <= t and (y_0)_1+|y_0'|_1/4 <= t+D_1+1+k+dk/4 <= t+C_A. By Lemma 5.2 of A2 there are a step (u,v) of s and a set U with (4.1) and (4.2), and all these sites are at distance <= t+C_A+10 from 0, so in b*. This is a place of the strands of s in b*. **Statement 1 is proved.** []

## 10. Proof of Statement 2
Let p_c < p = P(w_0 = max) < 1. Part 5, Claim M, gives the conclusion if for every pi > 0 there is M such that the property (Pl) *of part 5* has probability >= 1-pi. That property is formulated for all paths s that are open in b*, visit b and start and end outside b*; ours only for paths whose strands in some box Q containing b* are the unique longest open filling. I checked that the proof (part 5, Section 6) uses only this:
1. In 6.1 one needs that the event "b has (Pl)" depends only on the open/closed configuration in b* and has probability >= 1-pi. Both hold for our (Pl): all Q, all configurations outside b* and all s are included in its definition.
2. In 6.3 (Pl) is applied only to b with b* contained in a box Q in V''. By the definition of V'' the box Q contains no end of s, s is open in Q, and the strands of s in Q are the unique longest open filling of L_Q(s). So our (Pl) gives a place of these strands in b*, which is what Lemma 4.2 of part 5 needs.
3. The rest is unchanged: Lemma 2.1 of part 5 (at most eps n closed sites; proved there with S14' for p' > p), Lemma 3.1 (if |I| >= rho n, then N_n >= 2^{floor(rho n/(2K^d))}), Lemma 4.2 (P(Omega) <= e^{1-c_MN} with c_M independent of K), the choice of the partition, and the number exp(C_dn(M/K)log K) of the data.
So with probability >= 1-e^{-cn} all s in Pi_n have |I| >= rho n, and then N_n >= 2^{floor(rho n/(2K^d))}. **Statement 2 is proved**, given the verified parts of part 5. []

## 11. Remarks and points to check
1. *Where p > p_c is used:* good blocks (Section 2). *Where uniqueness is used:* Lemma 4.1 and 9.2. The value of c_nu is not used, not even that it is positive.
2. *The factor 2 is not needed.* The contradiction comes from the additional term c_12S: each path that ends in s continues with two arms instead of one, and a positive fraction of a maximal system ends in s.
3. *Why the exact density of flows matters.* Lower and upper bounds with different constants would not give a contradiction. For this reason the flat points and the flow constant c_nu are needed.
4. *Order of the constants:* t, D_1 (d); m; c_4, c_7, C_9, c_12; eps, h; E(k), nu, H, de, r (finitely many); R_b; l_1; M.
5. *Points that deserve a second look:* Lemma 2.5(a) (the filled sets W^ and the use of u >= n_1^{2d+1}); Lemma 4.1(b) (no single separating site; the cube V(z,r) is crossed by P); (3.1) (the pattern does not spoil good blocks); (8.3) (augmentation keeps the old ends); (8.5) (sites of the pattern in the slab).
6. *d = 2* is included. In Lemma 6.1(b) the variance bound by the number of sites would be enough for d >= 3 only; the argument with pivotal sites covers d = 2.
7. *What remains open for the conjecture of the source:* nothing in the range p_c < P(max) < 1. The other ranges are treated elsewhere and were not checked here.

## 12. Tests
`code_blind_A3b/deterministic_tests.py`, output `deterministic_tests.txt` (evidence only, for deterministic facts used above; one process):
(2.2) in 61088 cases (boxes in d = 2, 3); (3.1), opening whole blocks keeps a block good, in 981 cases (d = 2, 3); (8.3), augmentation keeps the old ends and reaches the maximal size, in 4000 random planar examples; Lemma 4.1(b), a detour through at least half of a cycle if no single site separates, in 1388 examples by exhaustive search. No failure.
(In a first run the last test stopped its search after 200000 steps and reported one failure; the exhaustive search found the path.)
Not tested: the probabilistic statements and the asymptotic estimates.

## 13. Literature (searched from 15:55 PT on, after the proofs were saved at 15:53 PT)
- *Source:* Duminil-Copin, Kesten, Nazarov, Peres, Sidoravicius, Ann. Probab. 48 (2020), 2176-2188 (directed paths; the question for self-avoiding paths is raised there).
- *Flow constants:* laws of large numbers for maximal flows and numbers of disjoint open paths are known (Kesten 1987; Zhang; Garet, arXiv:math/0608676, d = 2; Rossignol-Theret, tilted cylinders, arXiv:0907.5112; Theret, arXiv:math/0607252). They could replace Lemma 6.1; I proved the weaker statement that is needed, for vertex-disjoint paths and with a bound for the probability.
- *Number of open paths:* Lacoin (arXiv:1203.6051) and others study the quenched connective constant; no bound of the form P(1 <= N_n <= 2^{delta n}) <= e^{-delta n} was found.
- Nothing was found on uniqueness of longest open paths with given ends, or on the argument with two arms. Four web searches; this is a short search, not a proof of novelty. No search result showed text of this project.
