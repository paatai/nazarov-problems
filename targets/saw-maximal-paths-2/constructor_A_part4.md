Curated by Paata Ivanisvili

# N210, part 4: the plane when the top value has exactly the critical probability

Constructor report, second attack, part 4. Idea 11:55-12:20 PT, written 12:20-12:28 PT, 22 December 2026. From part 1 (`constructor_A.md`) it uses only the concentration estimate 3.3 and the 5 x 5 core of 6.1; from the earlier verified work the bound S14'
(audit record of `saw-maximal-paths`). It does not use the re-linking lemmas of parts 1 to 3.

**Status: PROVED (d = 2, every law with finite support and P(w_0 = max) = p_c^site(Z^2)); not yet audited.** With part 1 (P(max) < p_c) and part 3 (P(max) > p_c) the conjecture of Duminil-Copin, Kesten, Nazarov, Peres and Sidoravicius
holds in the plane for EVERY law with finite support. **Not claimed:** d >= 3.

## 1. Claims
(w_x) i.i.d. on Z^2 with finitely many values; Pi_n = set of the self-avoiding paths with n sites from 0 that maximise the sum of w; N_n = |Pi_n|. p_c = p_c^site(Z^2).
- **Claim I.** If P(w_0 = max) = p_c, there are delta > 0, n_0 with P(N_n <= 2^{delta n}) <= e^{-delta n} for n >= n_0.
- **Claim J (all laws in the plane).** The same holds for every law with finite support (parts 1, 3, 4; for a constant law N_n is the number of all self-avoiding paths).
- **Claim K (deterministic).** Lemma 4.1 (exact surgery) and Lemma 5.1 (entrances at a touching site).
Ledger: I [proved], J [proved, given parts 1 and 3], K [proved].

Idea. At p_c a maximal path is open (w = max) in most boxes, and open paths of large diameter are sparse. So there is free space next to the path. There one can replace a short segment of the path by a longer corridor which has no contact with the rest of the path and contains one symmetric room. Such a
surgery is *exactly local*: every competitor in the new environment uses the corridor completely or not at all, and can be mapped back. So the new optimal fillings are exactly the two versions of the changed path, and a multi-valued map shows that paths without second fillings are exponentially unlikely.

Normalisation: max = 1, min = 0, theta_1 < 1 the second largest value. A site is *open* if w = 1, otherwise *closed*. p = P(open) = p_c. |.| = maximum norm, |.|_2 = Euclidean norm, B(x,r) = {y : |y-x| <= r}. "Typically" = with probability tending to 1.

## 2. Maximal paths are almost open
**Lemma 2.1.** For every eps > 0 there is c > 0 such that P(some s in Pi_n has more than eps n closed sites) <= e^{-cn} for large n.
*Proof.* Let p' > p_c. Give the sites independent uniform variables U_x; x is p'-open if U_x <= p', and open if U_x <= p. By S14' (for the indicator of p'-open; the p'-open sites percolate) with probability tending to 1 there is a path from 0 with n sites, at least n-n^{1/2} of them p'-open; choose it as a function of the set of p'-open sites.
Given this set, each of its p'-open sites is open with probability p/p'. So liminf EM_n/n >= p/p', M_n = max W. As p' > p_c is arbitrary, EM_n/n -> 1. If s in Pi_n has more than eps n closed sites, then M_n <= n-(1-theta_1)eps n; by part 1, 3.3, this has probability <= e^{-cn}. []

## 3. Links; the end of the path pays
Let Q be a box (a square of K x K sites) and s a path that starts and ends outside Q. The *strands* of s in Q are the maximal blocks of consecutive sites of s in Q. The *link set* L_Q(s) is the set of the pairs {first site, last site} of the strands (the two sites may coincide). An *open filling* of a link set L in Q is a set of disjoint open paths in Q that join
the pairs of L (for a pair {x,x} the path is x). Its size is its number of sites.

**Lemma 3.1.** Let s in Pi_n, and let Q_1,...,Q_m be disjoint boxes of side K which contain no end of s, in which s is open, and such that L_{Q_j}(s) has an open filling different from the strands of s and of at least the same size. Then N_n >= 2^{floor(m/(2K^2))}.
*Proof.* Let m' = floor(m/(2K^2)). At most K^2m' <= m/2 of the boxes contain one of the last K^2m' sites of s; choose m' others. For a subset A of these replace the strands in the boxes of A by the other fillings. This gives a path from 0 with n+g sites, 0 <= g <= K^2m', and weight W(s)+g, and its last K^2m' sites are those of s. Remove the last g sites.
The weight is at least W(s) = M_n, so the result is in Pi_n. In the boxes of A it differs from s, in the others not. So different A give different paths. []

## 4. Exact surgery
Let r be an open filling in Q and V(r) the set of its sites. A *place* of r in a square B in Q consists of a path tau = (tau_1,...,tau_h) of r, indices i < j, and a set U of sites, U cap V(r) empty, such that the segment tau_i,...,tau_j, the set U and all neighbours of U are contained in B and
(4.1) tau_i and tau_j are the only sites of V(r) \ {tau_{i+1},...,tau_{j-1}} that have a neighbour in U;
(4.2) the longest paths from tau_i to tau_j with all other sites in U ("passages") have at least j-i sites in U, and there are at least two of them.
*Surgery at the place:* open the sites of U; close tau_{i+1},...,tau_{j-1} and all sites outside U u {tau_i,tau_j} that have a neighbour in U.

**Lemma 4.1.** Let r be the unique longest open filling of the link set L in Q, and let P_1,...,P_m be places of r in disjoint squares B_1,...,B_m. After the surgeries at all these places the longest open fillings of L are exactly the fillings that one gets from r by replacing, for each P_a, the segment between tau_i and tau_j by a longest passage of P_a.
*Proof.* Let t be an open filling of L in the new configuration. The sites of L are in V(r), so not in the sets U. By (4.1) the only open sites outside U_a with a neighbour in U_a are tau_i and tau_j. So t visits U_a at most once, in a passage from tau_i to tau_j. Replace every such passage by the segment tau_{i+1},...,tau_{j-1}, which is closed in the new configuration and hence not used by t.
All sites outside the sets U that are open after the surgeries were open before. So this gives an open filling t' of L in the old configuration, |t'| <= |r|, with equality only for t' = r. Let g_a >= 1 be the number of sites in U_a of a longest passage minus (j-i-1). Then |t| <= |t'|+sum of g_a over the places used by t <= |r|+g_1+...+g_m. Equality holds if and only if t' = r, all places are used,
and all passages are longest passages; and these fillings exist. []

Let Z^2 be partitioned into boxes b of side M ("M-boxes"); b* is the concentric square of side 9M.

**Lemma 4.2.** Let Q_1,...,Q_v be disjoint boxes that are unions of M-boxes, L_a a link set in Q_a, and N >= 1. Let Omega be the event that for every a the longest open filling r_a of L_a in Q_a exists and is unique, and that there are N M-boxes b with disjoint squares b*, each contained in one of the Q_a, such that r_a has a place in b*. Then P(Omega) <= e^{1-c_MN},
where c_M > 0 depends only on M and p.
*Proof.* Consider the finite space of the configurations (open/closed) in the union of the Q_a. For w in Omega fix N such places, one for each of the N squares b*. For a set S of m of these places let w^S be the configuration after the surgeries. (i) There are at least (N/m)^m sets S. (ii) P(w) <= C^mP(w^S), C = min(p,1-p)^{-81M^2}. (iii) *A configuration w' is of the form w^S for at most C'^m pairs (w,S), |S| = m.*
The longest open fillings of the L_a for w' depend on w' only. By Lemma 4.1 the steps that belong to some but not to all of them have both ends in U u {tau_i,tau_j} for one of the places in S, and there are such steps for each place in S. So the M-boxes that contain an end of such a step are among the at most 81m M-boxes in the squares b* of S, and every one of these squares contains such an M-box.
Choose one of them for each square (at most 2^{81m} sets), and then the M-box b in the middle of the square (81 possibilities for each); so there are at most (81*2^{81})^m possible sets of the m boxes b. Outside the squares b* we have w = w'; inside there are at most 2^{81M^2m} possibilities; and w together with the set of the boxes b determines S. By (i)-(iii), P(Omega)(N/m)^m <= (CC')^m. Take m = floor(N/(eCC')) (if this is 0, there is nothing to prove). []

The constant c_M does not depend on the size of the boxes Q_a. This will beat the number of the link sets.

## 5. Touching sites of an empty ball
**Lemma 5.1.** Let s be a path, xi in Z^2, y = s_m a site of s with the smallest Euclidean distance rho to xi, rho >= 100, and assume that no end of s has distance <= 3 from y (so s_{m-2},...,s_{m+2} exist). Then for each sign +- there are a neighbour c of y and a lattice path lambda from c to xi, all of whose sites have distance < rho from xi (so they are not in s), such that c has no neighbours in s except y and possibly s_{m+2} (for the sign +)
resp. s_{m-2} (for the sign -), and no other site of lambda has a neighbour in s.
*Proof.* By symmetry let y = 0 and xi = (a,b), a >= b >= 0, a^2+b^2 = rho^2. So a >= 70. Sites z with |z-xi|_2 < rho are not in s; we call them free. e_1 = (1,0), e_2 = (0,1).
(1) *c_1 = e_1.* It is free, and so are its neighbours 2e_1 and e_1+e_2 ((a-1)^2+(b-1)^2 < rho^2). Its neighbour y' = e_1-e_2 has squared distance rho^2-2(a-b)+2, so it is free if a-b >= 2. Path lambda_1: from e_1 along (k,0), k <= a, then along (a,l), l <= b. For 2 <= k <= a the squared distance of (k,-1) is rho^2-k(2a-k)+2b+1 <= rho^2-4a+4+2b+1 < rho^2; the sites (k,1), (k+1,0) and the neighbours of (a,l) are also free
((a,-1): (b+1)^2 < a^2+b^2; (a+-1,l): 1+b^2 < a^2+b^2). So except for c_1 no site of lambda_1 has a neighbour in s, and the neighbours of c_1 in s are among y, y'.
(2) If y' is not in s, take c = c_1, lambda = lambda_1 for both signs. Now let y' in s. Then a-b is 0 or 1, so b >= 69. *c_2 = e_2* is free, and so are its neighbours 2e_2 and e_1+e_2. Path lambda_2: along (0,k), k <= b, then along (l,b), l <= a. For 2 <= k <= b the squared distance of (-1,k) is rho^2-k(2b-k)+2a+1 <= rho^2-4b+4+2a+1 < rho^2, and the other neighbours are free as before ((-1,b): (a+1)^2 < a^2+b^2). So except for c_2 no site of lambda_2
has a neighbour in s, and the neighbours of c_2 in s are among y and y'' = -e_1+e_2. If y'' is not in s, take c = c_2, lambda = lambda_2 for both signs.
(3) Let y', y'' both be in s. They are not ends of s. The sites e_1, e_2 are free, so the two neighbours of y on the path s are -e_1 and -e_2. The site y' has the free neighbours e_1 (above) and 2e_1-e_2 (right; squared distance rho^2-4a+2b+5), so its neighbours on s are -e_2 and e_1-2e_2. The site y'' has the free neighbours e_2 (right) and -e_1+2e_2 (above; squared distance rho^2+2a-4b+5 <= rho^2-2b+7), so its neighbours on s are -e_1 and -2e_1+e_2.
Hence y'', -e_1, y, -e_2, y' are successive sites of s: {y',y''} = {s_{m-2},s_{m+2}}. If y' = s_{m+2}, take c_1, lambda_1 for the sign + and c_2, lambda_2 for the sign -; otherwise the other way round. []

*Test.* `code_A/touch_test.py` checks the lemma with balls of radius 12 for random dense self-avoiding paths and for staircases: about 2900 touching positions, both signs, no failure. (Evidence only.)

## 6. At p_c a visited box contains a place
Let a(t) = P(0 is joined to a site at distance >= t by an open path). At p_c there is a circuit of closed sites (connected with diagonals) in the annulus {3^k < |x| <= 3^{k+1}} with probability >= c > 0 for every k (Russo, Seymour-Welsh; Kesten 1982). So a(t) <= Ct^{-eta} for some C, eta > 0. Let Z_t be the set of the sites that are joined to distance >= t by an open path.

**Lemma 6.1.** For every pi > 0 there is M such that an M-box b has with probability >= 1-pi the following property.
**(Pl)** Let s be a path that starts and ends outside b*, visits b, and is open in b*. Then, for every box Q that contains b* and no end of s and in which s is open, the strands of s in Q have a place in b*.
*Proof.* Let R be large and M >= 100R the smallest integer with a(M) <= R^{-3}; so M <= R^{C_1}. Consider the conditions
(6.1) |Z_M cap b*| < M^2/(10R^2);   (6.2) |Z_{t_0} cap B(x,2R)| < R^2/2000 for all x in b*,
where t_0 is a constant. (6.1) fails with probability <= 81M^2a(M)*10R^2/M^2 <= 810/R. For (6.2) divide B(x,2R) into squares of side t_0; the share of the sites of Z_{t_0} in such a square has mean a(t_0), and squares at distance > 2t_0 are independent. If a(t_0) is small enough, Chernoff's bound shows that (6.2) fails for a given x with probability <= C_2e^{-cR^2/t_0^2}, and for some x in b* with probability <= 81R^{2C_1}C_2e^{-cR^2/t_0^2}.
Both probabilities tend to 0 as R -> infinity. *Assume (6.1), (6.2), and let s be as in (Pl); let z in s cap b.* Then B(z,4M) is contained in b*, and every site of s in B(z,2M) is in Z_M and in Z_{t_0}, because s is open until it leaves b*.

*Step 1 (a long boundary).* Let F = {x in Z^2 : |x-s_i|_2 >= 100 for all i} and G = Z^2 \ F. G is connected (nearest neighbours). For a component X of F let dX be the set of the sites of X with a neighbour outside X; this neighbour is in G. *There is a component X of F that meets B(z,M) and for which dX has diameter >= 2R.* Suppose not, and let x in B(z,M). If x is in F, let X be its component; dX has diameter < 2R, so there is a square H with 2R x 2R sites that contains dX.
The complement of H is connected and contains no site of dX, so it is contained in X or disjoint from X. In the first case s is contained in H, which is impossible, since s has diameter >= M. So X is contained in H, and |x-x'| < 2R for some x' in dX; and x' has distance <= 101 from s. So in all cases some site of s has distance <= 3R from x. As B(z,M) contains at least M^2/(10R^2) disjoint squares of side 6R+1, |s cap B(z,2M)| >= M^2/(10R^2), against (6.1).
Fix this X. On the way from a site of X in B(z,M) to z (in B(z,M)) one leaves X; so there is xi_0 in dX cap B(z,M). The complement of X is connected (it consists of G and the other components of F, which are next to G). So dX is connected with diagonals (Kesten 1986, Lemma 2.23; Timar, Proc. Amer. Math. Soc. 141 (2013), 475-480). Hence there is a sequence xi_0,xi_1,...,xi_h in dX with |xi_{l+1}-xi_l| = 1, |xi_h-xi_0| = R and |xi_l-xi_0| < R for l < h.
Every xi_l has Euclidean distance rho_l from s with 100 <= rho_l < 101.

*Step 2 (two touching sites that are close along s).* For the integers q >= 0 with 400q <= R choose l(q) with |xi_{l(q)}-xi_0| = 400q, and let y_q = s_{m(q)} be a site of s with the smallest Euclidean distance from xi_{l(q)}. These are at least R/400 sites with mutual distances >= 400-202. *There are q != q' with |m(q)-m(q')| <= R/4.* Otherwise the sets {s_m : |m-m(q)| < R/8} are disjoint; each has at least R/5 sites, which lie in B(xi_0,2R); so |s cap B(xi_0,2R)| >= R^2/2000, against (6.2).
Let i < j be these two indices m(q), m(q'), and xi, xi' the corresponding points of the sequence (so s_i is a nearest site to xi, s_j to xi'). |s_i-s_j| >= 198 implies j-i >= 198.

*Step 3 (the corridor).* Partition Z^2 into boxes of side 20. Take the boxes that contain a point xi_l and, whenever the boxes of xi_l and xi_{l+1} have only a corner in common, one of the two boxes that have a side in common with both. This is a set of boxes that is connected through common sides; all their sites have Euclidean distance <= 30 from some xi_l, so distance >= 70 from s. Take a spanning tree of this set (edges = common sides), draw it with the centres of the boxes as vertices, and let
Gamma be the lattice cycle that runs around the tree at distance 4.5 (in a box {0,...,19}^2 it uses only sites with a coordinate 5 or 14). Gamma is an induced cycle (sites that are not successive are not neighbours), different parallel pieces have distance >= 9, it visits every box of the set, and it has at least R sites, because the tree contains a path from the box of xi_0 to the box of xi_h, |xi_h-xi_0| = R. Every edge of the tree gives two straight pieces of Gamma with 12 sites.
Apply Lemma 5.1 to xi, s_i with the sign + and to xi', s_j with the sign -. We get c, lambda and c', lambda'. Continue lambda from xi inside the box of xi to a site of Gamma, and stop it at the first site u that has a neighbour on Gamma. In the same way continue lambda' and stop it at u'. In the sets of sites of these two paths take shortest paths from c to u and from c' to u'; they are induced paths. They have distance >= 100 from each other (all their sites have distance <= 101 from xi resp. xi').
The neighbours of u on Gamma lie on a piece of Gamma of at most 5 sites, the same for u'. So one of the two arcs of Gamma between the neighbours of u and the neighbours of u' has at least R/2-10 sites; take it with exactly one neighbour of u and one neighbour of u' (its ends). This gives an induced path C from c to c' with at least R/2-10 sites. On the arc choose a straight piece of 12 sites that belongs to an edge of the tree and has distance >= 20 from u and u', and
let D be the 5 x 5 square whose middle row consists of five of its inner sites. Put U = C u D.
*This is a place.* U is disjoint from s. Except c and c', no site of U has a neighbour in s (Lemma 5.1; the sites in the boxes have distance >= 70 from s). The neighbours of c in s are s_i and possibly s_{i+2}, those of c' are s_j and possibly s_{j-2}, and i < i+2 < j, i < j-2 < j. This is (4.1). A passage from s_i to s_j follows C and crosses D between the middle sites of its left and its right side; D has no other neighbours in U. By part 1, 6.1, there is a path through all 25 sites of D between these two sites,
and its mirror image is another one. So the longest passages have |C|+20 >= R/2 > R/4 >= j-i sites in U, and there are at least two. This is (4.2). All sites of the construction are in B(xi_0,2R), which is contained in B(z,2M), so in b*. []

## 7. Proof of Claim I
For an M-box b let (Pl) be the property of Lemma 6.1; it depends on the sites of b* only. **Constants:** pi with 128 pi^{1/2312} <= 1/2; then M from Lemma 6.1; then K, a multiple of M, large; then eps = rho = 1/(40K^2); then n large.

**7.1** Let s in Pi_n and let V_M be the set of the M-boxes visited by s, v = |V_M| >= n/M^2. V_M is connected and contains the box of 0. There are at most 64^v such sets with v elements. If at least v/8 of the boxes in such a set do not have (Pl), then at least v/(8*289) of these have disjoint squares b*. So the probability that this happens for some V_M with |V_M| >= n/M^2 is at most the sum over v >= n/M^2 of 64^v2^v pi^{v/2312}, so at most 2^{1-n/M^2}.
From now on we exclude this event and the event of Lemma 2.1.

**7.2 Choice of the partition.** There are (K/M)^2 partitions of Z^2 into K-boxes that are unions of M-boxes. On the average over these partitions, s has at most nM/K steps between different K-boxes, and at most (16M/K)v of the squares b*, b in V_M, are not contained in a K-box. So for one of the partitions the two numbers are at most 3nM/K and (48M/K)v. Let V_K be the set of the K-boxes visited by s; |V_K| <= 3nM/K+1.
Let V'' be the set of the Q in V_K such that Q contains no end of s, s is open in Q, and the strands of s in Q are the unique longest open filling of L_Q(s). Let I be the set of the Q in V_K that contain no end of s, in which s is open and in which there is another open filling of L_Q(s) of at least the same size. All other Q in V_K contain an end or a closed site of s; so there are at most eps n+2 of them.

**7.3 Claim.** *With probability >= 1-e^{-cn} all s in Pi_n have |I| >= rho n.* Suppose |I| < rho n. The K-boxes not in V'' contain at most (K/M)^2((eps+rho)n+2) <= n/(20M^2)+2(K/M)^2 <= v/16 boxes of V_M (n large). For K >= 800M at most v/16 of the b in V_M have a square b* that is not contained in a K-box. So at least (1-1/8-1/8)v = 3v/4 of the b in V_M have (Pl) and b* contained in some Q in V''. Among these there are N = ceil(n/(400M^2)) with disjoint squares b*.
For each of them the strands of s in Q, i.e. the unique longest open filling of L_Q(s), have a place in b*. So the event Omega of Lemma 4.2 occurs for the boxes Q in V'' and the link sets L_Q(s), and this N. For given data this has probability <= e^{1-c_Mn/(400M^2)}. The data are: the partition, V_K, V'', and the sets L_Q(s), Q in V''. The total number of strands in the boxes of V'' is at most the number of steps between K-boxes, 3nM/K, and each pair consists of two of the at most 4K boundary sites of its box.
So the number of data is at most (K/M)^2 * 128^{3nM/K+2} * 2^{6nM/K+1} * (16K^2)^{3nM/K} <= exp(C n (M/K) log K) for large n, with an absolute constant C. As c_M does not depend on K, we can choose K such that C(M/K)log K <= c_M/(800M^2). So the union bound gives probability <= e^{-c_Mn/(1000M^2)} for large n. []

**7.4** If |I| >= rho n, then Lemma 3.1 gives N_n >= 2^{floor(rho n/(2K^2))}. This proves Claim I. []

## 8. Where to attack
1. Lemma 4.1: competitors t may be completely different from r outside the squares; only the map t -> t' and the uniqueness of r are used.
2. Lemma 4.2 (iii): recovery of the places from w'; the constant does not depend on K.
3. Lemma 5.1, case (3), and the use of the signs (the neighbour s_{i+2} of c is inside the segment that is closed).
4. Lemma 6.1, Step 1: components of F with a short boundary; Step 2: the density at scale R at the point xi_0, which is chosen depending on s (therefore (6.2) is required for all x in b*, and M is only a power of R).
5. 7.3: order of the constants (pi, M, K, eps); the number of data against c_M.

## 9. Bearing on the question; literature
1. The conjecture of the source for non-directed maximal self-avoiding paths is now proved in the plane for all laws with finite support: exponentially many maximal paths, except with exponentially small probability.
2. The proof of part 4 works for every p for which sites on long open paths are sparse, so for p in [p_c, p_c+kappa] with a small kappa > 0, too. For larger p the paths can be crowded, and part 3 is needed.
3. d >= 3. Sections 2, 3, 4, 7 work in every dimension if P(w_0 = max) = p_c^site(Z^d) and the one-arm probability at p_c tends to 0 like a power (known only in high dimension). Lemma 5.1 is planar: in d >= 3 the entrance c can have contacts with several other strands. Not treated.
4. Literature. Used: Russo, Seymour-Welsh, Kesten (critical percolation in the plane), Talagrand (through part 1), Timar and Kesten (connected boundaries). Multi-valued maps are the method of the source; the exact surgery and its use for non-directed paths seem to be new. No paper on the number of maximal self-avoiding paths at the critical value was found (sweep of 21 December 2026). Verdict: NEW AS FAR AS WE CAN TELL.

## 10. Proposed text for the sheet (LaTeX)
\begin{quote}
\textbf{Theorem (plane, all laws).} Let $d=2$ and let $\omega_0$ have finite support. Then there is $\delta>0$ such that $\mathbb P(|\Pi^{(n)}_{\max}|\le 2^{\delta n})\le e^{-\delta n}$ for all large $n$.
\end{quote}
\emph{The critical case in brief.} If $\mathbb P(\omega_0=\max\Theta)=p_c$, then up to an exponentially small probability maximal paths consist almost only of sites with the maximal weight. In a box in which the path $\pi$ is open, compare it with the other open fillings with the same end points. If there is another one with at least as many sites, we get a second maximal path (the end of the path pays). Otherwise replace a short segment of $\pi$ by a longer corridor
that has no contact with the rest of $\pi$ and contains a symmetric $5\times5$ room. Every filling in the new environment uses the corridor completely or not at all, so the longest fillings are exactly the two versions of the changed path. A multi-valued map shows that uniqueness in most boxes has probability $e^{-cn}$, with $c$ independent of the size of the boxes. The corridors exist because at $p_c$ sites on long open paths have density $0$:
roll a disc along $\pi$; many touching points must lie close to each other along $\pi$, and at every touching point there is an entrance without contact to other parts of $\pi$.

---

## Errata after the checks (added at the recording, 22 December 2026, 13:35 PT)

The text above is the audited version (md5 87353f72cd738fde4072f773f58c72aa). Hostile audit A4 (`audit_hostile_A4.md`): Claims J, K VALID, Claim I VALID with F1-F3. Two blind reconstructions of level 1 (`blind_reconstruction_A4.md` and `code_blind_A4/REPORT.md`): all statements VALID, with own proofs. No statement changes. Read the text with these corrections.

- **F1 (Lemma 6.1, Step 3, the room D; a gap in the text).** The condition "a straight piece of 12 sites that belongs to an edge of the tree and has distance >= 20 from u and u'" is not enough: before it reaches u, the path from c can run parallel to Gamma at distance 2, and then D contains sites of this path (example: `code_audit_A4/room_conflict_example.py`). Replace this sentence by:
  *On the arc choose a straight piece of 12 sites that belongs to an edge of the tree and has distance >= 110 from xi and xi' (R is large, and only boundedly many sites of Gamma are closer), and let D be the 5 x 5 square whose middle row consists of the sites number 4 to 8 of this piece.*
  The two connecting paths lie within distance 101 of xi and xi', so D is not next to them; the other parts of Gamma have distance >= 3 from D. Nothing else changes.
- **F2 (Section 6, the bound a(t) <= Ct^(-eta)).** Reference for site percolation on Z^2: H. Kesten, Scaling relations for 2D-percolation, Comm. Math. Phys. 109 (1987), 109-156, (2.15) to (2.19). See also X. Zeng, arXiv:1309.2273, Theorem 1.1. Both blind reconstructions contain a derivation.
- **F3 (Lemma 6.1, Step 1, dX is connected with diagonals).** The component X can be infinite. Proof in the plane: X and its complement are connected, so the lattice edges between them are crossed by one simple closed curve on the dual lattice. Two successive edges of this curve are sides of one unit square, so their end points in X are equal or neighbours with diagonals.
- **Remarks.** Sections 9.2 and 9.3 (p slightly above p_c; d >= 3) are remarks; they were not checked and are not recorded as results.
