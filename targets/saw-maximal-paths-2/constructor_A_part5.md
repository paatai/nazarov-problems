Curated by Paata Ivanisvili

# N210, part 5: high dimension at and above the critical value

Constructor report, second attack, part 5. Work 12:40-13:47 PT, 22 December 2026. The scheme is that of `constructor_A_part4.md` (second fillings, exact surgery, multi-valued map in boxes); everything that is needed is proved again here for Z^d, except the concentration estimate 3.3 of part 1 and the verified bound S14' (audit record of `saw-maximal-paths`; both hold for every d).

**Status: PROVED (d >= d_0, every law with finite support and p_c^site(Z^d) <= P(w_0 = max) <= c_1 log d / d, with absolute constants d_0 and c_1 > 0); not yet audited.** The critical value is included, and no hypothesis on theta(p_c) is used. **Not claimed:** an explicit d_0 (the proof needs log d >= 200 at least); small d >= 3; larger P(max).

## 1. Claims
(w_x) i.i.d. on Z^d with finitely many values; Pi_n = set of the self-avoiding paths with n sites from 0 that maximise the sum of w; N_n = |Pi_n|; p = P(w_0 = max); p_c = p_c^site(Z^d).
- **Claim L.** There are absolute constants d_0 and c_1 > 0 such that for d >= d_0 and p_c <= p <= c_1 log d / d there are delta > 0, n_0 with P(N_n <= 2^{delta n}) <= e^{-delta n} for n >= n_0.
- **Claim L' (percolation form).** For d >= d_0 and p_c < p <= c_1 log d / d the number N_n of open self-avoiding paths with n sites from 0 satisfies P(1 <= N_n <= 2^{delta n}) <= e^{-delta n} for large n.
- **Claim M (every d >= 2, p_c <= p < 1).** The conclusion of Claim L holds whenever for every pi > 0 there is M such that property (Pl) of Section 5 has probability >= 1-pi.
Ledger: L, L', M [proved].

Normalisation: max = 1, min = 0, theta_1 < 1 the second largest value. A site is *open* if w = 1, otherwise *closed*. |.| = maximum norm, |.|_1 = l^1-norm. A *box* of side K is a cube of K^d sites. V(r) = set of the sites of r.
Claim L' follows from the same proof: replace Pi_n by the set of the open paths with n sites from 0 and leave out Section 2; if there is no such path, there is nothing to prove.

**Idea.** In part 4 the difficulty was to find two entrances to the free space on one strand of the path. In high dimension one step of the path is enough: there are 2(d-1) directions orthogonal to the step, and in each direction one can try to attach a small planar room. If p <= c log d / d, each direction has probability >= d^{-1/4} to be free of open sites, so with very large probability at least one direction is free.
A path that finds no free direction at any of its steps is so unlikely that it cannot cross a large box.

## 2. Maximal paths are almost open (every d >= 2, p_c <= p < 1)
**Lemma 2.1.** For every eps > 0 there is c > 0 such that P(some s in Pi_n has more than eps n closed sites) <= e^{-cn} for large n.
*Proof.* Let p < p' < 1. Give the sites independent uniform variables U_x; x is p'-open if U_x <= p', open if U_x <= p. As p' > p_c, the p'-open sites percolate, so by S14' with probability tending to 1 there is a path from 0 with n sites, at least n-n^{1/2} of them p'-open; choose it as a function of the set of the p'-open sites. Given this set, each p'-open site is open with probability p/p'.
So liminf EM_n/n >= p/p', M_n = max W, and p' -> p gives EM_n/n -> 1. If s in Pi_n has more than eps n closed sites, then M_n <= n-(1-theta_1)eps n; by part 1, 3.3, this has probability <= e^{-cn}. []

## 3. Links; the end of the path pays
Let Q be a box and s a path without ends in Q. The *strands* of s in Q are the maximal blocks of consecutive sites of s in Q; the *link set* L_Q(s) is the set of the pairs {first site, last site} of the strands (the two may coincide). An *open filling* of a link set L in Q is a set of disjoint open paths in Q that join the pairs of L (for a pair {x,x} the path is x). Its size is its number of sites.

**Lemma 3.1.** Let s in Pi_n, and let Q_1,...,Q_m be disjoint boxes of side K which contain no end of s, in which s is open, and such that L_{Q_j}(s) has an open filling different from the strands of s and of at least the same size. Then N_n >= 2^{floor(m/(2K^d))}.
*Proof.* Let m' = floor(m/(2K^d)). At most K^dm' <= m/2 of the boxes contain one of the last K^dm' sites of s; choose m' others. For a subset A of these replace the strands in the boxes of A by the other fillings. This gives a path from 0 with n+g sites, 0 <= g <= K^dm', and weight W(s)+g, and its last K^dm' sites are those of s. Remove the last g sites; the weight is still at least W(s) = M_n,
so the result is in Pi_n. In the boxes of A it differs from s, in the other chosen boxes not. So different A give different paths. []

## 4. Exact surgery at one step
Let r be an open filling in Q. A *place* of r in a cube B contained in Q consists of a step (u,v) of a path of r and a finite set U of sites with U cap V(r) empty, such that U and all neighbours of U are in B and
(4.1) u and v are the only sites of V(r) that have a neighbour in U;
(4.2) there are at least two longest *passages*; a passage is a path from u to v all of whose other sites (at least one) are in U.
*Surgery at the place:* open the sites of U; close all sites outside U u {u,v} that have a neighbour in U. By (4.1) no site of V(r) is closed.

**Lemma 4.1.** Let r be the unique longest open filling of the link set L in Q, and let P_1,...,P_m be places of r in disjoint cubes B_1,...,B_m. After the surgeries at all these places the longest open fillings of L are exactly the fillings that one gets from r by replacing, for every a, the step (u_a,v_a) by a longest passage of P_a.
*Proof.* Let t be an open filling of L in the new configuration. The sites of L are in V(r), so not in the sets U_a. The only open sites outside U_a with a neighbour in U_a are u_a and v_a. So the sites of t in U_a, if there are any, form one block, and t passes it in a passage from u_a to v_a (a block of t in U_a is preceded and followed by u_a and v_a, and a second block would close a cycle). Replace every such passage by the step (u_a,v_a). All sites outside the sets U_a that are open now were open before,
so we get an open filling t' of L in the old configuration; |t'| <= |r|, with equality only for t' = r. Let g_a >= 1 be the number of sites in U_a of a longest passage. Then |t| <= |t'|+(sum of g_a over the passages used) <= |r|+g_1+...+g_m, with equality if and only if t' = r and at every place a longest passage is used. These fillings exist. []

Let Z^d be partitioned into boxes b of side M ("M-boxes"); b* is the concentric cube of side 9M.

**Lemma 4.2.** Let 0 < p < 1. Let Q_1,...,Q_v be disjoint boxes that are unions of M-boxes, L_a a link set in Q_a, and N >= 1. Let Omega be the event that for every a the longest open filling r_a of L_a in Q_a exists and is unique, and that there are N M-boxes b with disjoint cubes b*, each contained in one of the Q_a, such that r_a has a place in b*. Then P(Omega) <= e^{1-c_MN},
where c_M > 0 depends only on d, M and p.
*Proof.* Consider the finite space of the configurations (open/closed) in the union of the Q_a. For w in Omega fix N such places, one for each of the N cubes b*. For a set S of m of these places let w^S be the configuration after the surgeries. (i) There are at least (N/m)^m sets S. (ii) P(w) <= C^mP(w^S), C = min(p,1-p)^{-(9M)^d}. (iii) *A configuration w' is of the form w^S for at most C'^m pairs (w,S), |S| = m,* C' = 9^d 2^{9^d} 2^{(9M)^d}.
Indeed, the longest open fillings of the L_a for w' depend on w' only. By Lemma 4.1 the steps that belong to some but not to all of them have both ends in U u {u,v} for one of the places in S, and there are such steps for each place in S. So the M-boxes that contain an end of such a step are among the 9^dm M-boxes in the cubes b* of S, and each of these cubes contains such an M-box. Choose one of them for each cube (at most 2^{9^dm} sets),
then the M-box b in the middle of the cube (9^d possibilities for each). Outside the cubes b* we have w = w', inside there are at most 2^{(9M)^dm} possibilities, and w together with the set of the boxes b determines S. By (i)-(iii), P(Omega)(N/m)^m <= (CC')^m. Take m = floor(N/(eCC')) (if this is 0, there is nothing to prove). []

## 5. Places in high dimension
**5.1 The room.** Let (u,v) be a step, e = v-u, and let eps be a unit vector orthogonal to e. Put
U_eps(u,v) = {u+ae+k eps : (a,k) in R},   R = {0,1} x {1,2}  u  {-1,0,1,2} x {3,4,5,6}   (20 sites).
A path from u to v with all other sites in U_eps starts with (0,1),(0,2),(0,3) and ends with (1,3),(1,2),(1,1) (coordinates (a,k)). The 4 x 4 chamber can be crossed from (0,3) to (1,3) through all its 16 sites in at least two ways:
(0,3),(-1,3),(-1,4),(0,4),(0,5),(-1,5),(-1,6),(0,6),(1,6),(2,6),(2,5),(1,5),(1,4),(2,4),(2,3),(1,3)   and
(0,3),(-1,3),(-1,4),(-1,5),(-1,6),(0,6),(0,5),(0,4),(1,4),(1,5),(1,6),(2,6),(2,5),(2,4),(2,3),(1,3).
So there are at least two longest passages, with 20 sites (`code_A/room_test.py`: exactly four). Let W_eps(u,v) be the set of the sites different from u and v that are in U_eps(u,v) or have a neighbour in U_eps(u,v). It is contained in {x : |x-u|_1 <= 9}, and |W_eps| <= 20(2d+1).

*The step (u,v) is **blocked** if W_eps(u,v) contains an open site for every unit vector eps orthogonal to v-u.* This depends only on sites different from u, v at l^1-distance <= 9 from u. If a path s is open near u, (u,v) is a step of s and W_eps(u,v) contains no open site, then U_eps(u,v) and (u,v) form a place: (4.1) and (4.2) hold.

**Lemma 5.1.** There is d_1 such that for d >= d_1 and 1/(2d) <= p <= log d/(400 d) every step (u,v) is blocked with probability at most beta = 2 exp(-d^{1/2}).
*Proof.* Let u = 0, v = e_1, m = floor(1/(16p)); so 2d^{3/4} <= m <= d/8 for large d. We consider only the directions e_2,...,e_{m+1}. A site x in W_eps has eps-coordinate between 1 and 7 (the eps-coordinate is 0 only for u+ae with a in {0,1}, that is for u and v), and besides the coordinates in the directions e_1 and eps at most one coordinate different from 0, which is +-1. So if x is in W_eps and in W_eps', eps != eps' among our directions, then both coordinates are 1 and
x = ae_1+eps+eps' with a in {0,1}. Call these at most m(m-1) sites *shared*; each of them is in exactly two of our sets W_eps. The number X of the open shared sites is binomial with mean <= m^2p <= m/16, so P(X >= m/4) <= (e/4)^{m/4} <= e^{-m/11}. If X < m/4, then for at least m/2 of the directions no shared site in W_eps is open. Given the shared sites, the rest of the sets W_eps are disjoint, so the events that the rest of W_eps contains no open site are independent,
each of probability >= (1-p)^{41d} >= e^{-82dp} >= d^{-1/4}. So the probability that the step is blocked is at most e^{-m/11}+(1-d^{-1/4})^{m/2} <= e^{-m/11}+exp(-d^{-1/4}m/2) <= 2 exp(-d^{1/2}) for large d. []

**5.2 Property (Pl)** of an M-box b (it depends only on the configuration in b*): *every path s that starts and ends outside b*, visits b and is open in b* has a step (u,v) and there is a finite set U that does not contain u and v such that U and all its neighbours are in b*, no open site of b* different from u, v is in U or has a neighbour in U, u and v have a neighbour in U, and (4.2) holds.*

**Lemma 5.2.** There is d_0 such that for d >= d_0, 1/(2d) <= p <= log d/(400 d) and every pi > 0 there is M_0 such that (Pl) has probability >= 1-pi for M >= M_0.
*Proof.* Call a site y *bad* if it is open and for some neighbour y' the step (y,y') is blocked. By Lemma 5.1, P(y is bad) <= 2d beta. The event depends on the sites at l^1-distance <= 9 from y, so these events are independent for sites at mutual l^1-distance >= 19. Let s be as in (Pl), and suppose that s has no step (u,v) with a set U as required. Let x_0 in s cap b. Follow s from x_0 until it reaches for the first time a site x_{h+1} at maximum distance < 10 from the complement of b*.
It exists because s ends outside b*. Then |x_{h+1}-x_0|_1 >= |x_{h+1}-x_0| >= 4M-9, and for k <= h-1 the step (x_k,x_{k+1}) is blocked (otherwise some U_eps(x_k,x_{k+1}) would be as required, since all sites at distance <= 9 from x_k are in b*). So x_0,...,x_{h-1} are bad. Put y_0 = x_0. If y_j = x_k is defined, let l be the largest index <= h-1 with |x_l-y_j|_1 <= 18; if l < h-1, put y_{j+1} = x_{l+1}; otherwise stop, J = j.
So |y_{j+1}-y_j|_1 = 19, and y_0,...,y_J have mutual l^1-distances >= 19. At the end |x_{h+1}-x_0|_1 <= 19J+20, so J >= M/5 for M >= 150. For given x_0 there are at most (2d)^{19j} sequences y_0,...,y_j with these distances. Hence, with j = ceil(M/5), the probability that such an s exists is at most M^d (2d)^{19j}(2d beta)^j = M^d((2d)^{20} beta)^j. For d >= d_0 we have (2d)^{20} beta = 2(2d)^{20}exp(-d^{1/2}) <= 1/2. So the bound tends to 0 as M -> infinity. []

(p_c >= 1/(2d-1) > 1/(2d), because the expected number of open self-avoiding paths with n+1 sites from 0 is at most 2d(2d-1)^{n-1}p^{n+1}. So the lemma applies to all p in [p_c, log d/(400 d)]; put c_1 = 1/400. By known asymptotics p_c = (1+o(1))/(2d), so the interval is not empty for large d; this is not used.)

*Remark (any d).* The proof of Lemma 5.2 uses only (2d)^{19} P(0 is bad) < 1. So for any d >= 2 and any p in [p_c,1) with this property the conclusion of Claim L holds.

## 6. Proof of Claim M (hence of Claims L and L')
Let p_c <= p < 1 and assume that (Pl) has probability >= 1-pi for M = M(pi), for every pi > 0. **Constants:** pi with 8d^2 pi^{1/(8*17^d)} <= 1/2; then M = M(pi); then K, a multiple of M, large; then eps = rho = 1/(40K^d); then n large.

**6.1** Let s in Pi_n and let V_M be the set of the M-boxes visited by s, v = |V_M| >= n/M^d. V_M is connected (common faces) and contains the box of 0; there are at most (2d)^{2v} such sets with v elements. Two cubes b*, b'* meet only if the positions of b and b' differ by at most 8 in each coordinate, so among any j boxes there are j/17^d with disjoint cubes. If at least v/8 of the boxes in a set do not have (Pl), this gives v/(8*17^d) independent events of probability <= pi. So the probability that this happens for some V_M
with |V_M| >= n/M^d is at most the sum over v >= n/M^d of (2d)^{2v}2^v pi^{v/(8*17^d)}, so at most 2^{1-n/M^d}. From now on we exclude this event and the event of Lemma 2.1.

**6.2 Choice of the partition.** There are (K/M)^d partitions of Z^d into K-boxes that are unions of M-boxes. On the average over these partitions s has at most nM/K steps between different K-boxes, and at most (8dM/K)v of the cubes b*, b in V_M, are not contained in a K-box. So for one of the partitions these numbers are at most 3nM/K and (24dM/K)v. Let V_K be the set of the K-boxes visited by s; |V_K| <= 3nM/K+1.
V'' = set of the Q in V_K that contain no end of s, in which s is open, and in which the strands of s are the unique longest open filling of L_Q(s). I = set of the Q in V_K that contain no end of s, in which s is open and in which there is another open filling of L_Q(s) of at least the same size. All other Q in V_K contain an end or a closed site of s; there are at most eps n+2 of them.

**6.3 Claim.** *With probability >= 1-e^{-cn} all s in Pi_n have |I| >= rho n.* Suppose |I| < rho n. The K-boxes not in V'' contain at most (K/M)^d((eps+rho)n+2) = n/(20M^d)+2(K/M)^d <= v/16 boxes of V_M (n large). For K >= 400dM at most v/16 of the b in V_M have a cube b* that is not contained in a K-box. So at least 3v/4 of the b in V_M have (Pl) and b* contained in some Q in V''. Among these there are N = ceil(n/(2*17^dM^d)) with disjoint cubes b* (n large).
For each of them s starts and ends outside b*, visits b and is open in b*; so by (Pl) it has a step (u,v) in b* and a set U. As V(s) cap Q consists of open sites, (4.1) holds for the strands of s in Q, and they have a place in b*. So the event Omega of Lemma 4.2 occurs for the boxes Q in V'', the link sets L_Q(s), and this N. For given data this has probability <= e^{1-c_Mn/(2*17^dM^d)}. The data are: the partition, V_K, V'', and the sets L_Q(s), Q in V''.
The total number of strands in the boxes of V'' is at most the number of steps between K-boxes, 3nM/K, and each pair consists of two of the at most 2dK^{d-1} boundary sites of its box. So the number of data is at most exp(C_dn(M/K)log K) for large n, C_d depending only on d. As c_M does not depend on K, we can choose K with C_d(M/K)log K <= c_M/(4*17^dM^d). The union bound gives probability <= e^{1-c_Mn/(4*17^dM^d)}. []

**6.4** If |I| >= rho n, then Lemma 3.1 gives N_n >= 2^{floor(rho n/(2K^d))}. This proves Claim M; with Lemma 5.2 it gives Claims L and L'. []

## 7. What remains for d >= 3, and why
1. By `targets/saw-maximal-paths-3` (P(max) < p_c, every d) and `targets/saw-maximal-paths-4` (P(max) >= 1-q_0(d), every d), if they are confirmed, and by Claim L, the open cases of N210 are
   (i) d >= d_0: c_1 log d / d < P(max) < 1-q_0(d);   (ii) 3 <= d < d_0: p_c^site(Z^d) <= P(max) < 1-q_0(d).
2. Claim M reduces both to (Pl), a statement about one box (the same reduction is in `saw-maximal-paths-4/NOTE_A3.md`; there (Pl) is asked only for paths whose strands are the unique longest filling).
3. *Low density of long open paths (small theta(p)) alone is not enough for the method.* From the density one gets two sites s_i, s_j on one strand with |i-j| small that touch the same component of the free space (isoperimetric inequality and a covering argument; sketch in `SKETCH.md`). But the first site c of a corridor may touch several strands. Example in Z^3: zigzag paths that fill the two layers x_1+x_2+x_3 = 1, 2, each running in the direction e_2-e_3:
   the free sites c of the layer 0 have the three neighbours c+e_1, c+e_2, c+e_3 on the paths, and c+e_1 is on another zigzag than c+e_2 and c+e_3. Such sheets have density O(1/R) in cubes of side R. (See also NOTE_A3, item 3.) So a proof must use that such sheets contain closed sites. In high dimension this is what Section 5 does in a simple form; for small d one would have to compare the number of possible sheets with p^{number of their sites}.
4. The number of confining surfaces plays no role: the union bound is over the sets V_M and the link sets, so the confined case is included.

## 8. Where to attack
1. Lemma 5.1: the shared sites; the choice m = floor(1/(16p)); independence of the rest of the sets W_eps.
2. Lemma 5.2: "blocked" uses all open sites, not only those of s, so the event does not depend on s; chain of bad sites.
3. Lemma 4.2 (iii): recovery of the places; the constant does not depend on K.
4. 6.3: order of the constants and number of data.
5. Lemma 2.1 at p = p_c: S14' is used for p' > p_c only.

## 9. Literature
Used: concentration (Talagrand 1995, through part 1), S14' (earlier verified work), Chernoff's bound. The surgery and the multi-valued map are from part 4; the idea that one step with a clean entrance is enough was found independently in `saw-maximal-paths-4` (flat faces). Asymptotics of p_c in high dimension (Kesten 1990 and later work) are mentioned from memory and not used. No paper on the number of maximal self-avoiding paths at or above the critical value in high dimension is known to us (sweep of 21 December 2026). Verdict: NEW AS FAR AS WE CAN TELL.

## 10. Proposed text for the sheet (LaTeX)
\begin{quote}
\textbf{Theorem (high dimension).} There are absolute constants $d_0$ and $c_1>0$ such that for $d\ge d_0$ and every law of $\omega_0$ with finite support and $p_c^{\rm site}(\mathbb Z^d)\le\mathbb P(\omega_0=\max\Theta)\le c_1\log d/d$ there is $\delta>0$ with $\mathbb P(|\Pi^{(n)}_{\max}|\le 2^{\delta n})\le e^{-\delta n}$ for all large $n$.
\end{quote}
\emph{Proof in brief.} As in the plane at the critical value, it is enough that in a typical large box every open path which crosses the box has a step to which one can attach a small symmetric room without contact to other sites of the path. There are $2(d-1)$ directions orthogonal to a step, and each of them is free of open sites with probability at least $d^{-1/4}$; so a step has no free direction with probability at most $2e^{-\sqrt d}$. This beats the number $(2d)^{20}$ of choices per link of a chain of such steps.

---

## Corrections (added at the recording, 22 December 2026, 15:04 PT)

The text above is the audited version (md5 4e770278cc8c14fed9289f22f4add6cc), byte for byte. Hostile audit (`audit_hostile_A5.md`): Claims L and L' VALID, Claim M VALID WITH FIXES. Blind reconstruction of level 1 (`blind_reconstruction_A5.md`): Claims L and L', Lemma 5.2, and Claim M with (Pl) as above are VALID. Read the text with the following corrections. Claims L and L' and their proofs are not affected.

- **F1 (5.1, a false sentence that is not used).** Replace "A path from u to v with all other sites in U_eps starts with (0,1),(0,2),(0,3) and ends with (1,3),(1,2),(1,1)" by "A passage that contains all 20 sites of U_eps starts with (0,1),(0,2),(0,3) and ends with (1,3),(1,2),(1,1)". The passages (0,1),(1,1) and (0,1),(0,2),(1,2),(1,1) do not enter the chamber.
- **F2 (Claim M: the property).** The property (Pl) of 5.2 is stronger than the one in `../saw-maximal-paths-4/NOTE_A3.md`, item 1, and it is false for p close to 1 (`audit_hostile_A5.md`, Section 4). So, contrary to 7.2, Claim M with (Pl) does not reduce the open cases. Use instead, for an M-box b:
  **(Pl\*)** *For every box Q that contains b\*, every configuration outside b\*, and every path s without ends in Q that visits b, is open in Q and whose strands in Q are the unique longest open filling of L_Q(s), these strands have a place in b\*.*
  **Claim M (corrected; every d >= 2, p_c <= p < 1).** *The conclusion of Claim L holds whenever for every pi > 0 there is M such that (Pl\*) has probability >= 1-pi.*
  1. Proof: Section 6 with (Pl\*) in place of (Pl). (Pl\*) depends only on the configuration in b\*, so 6.1 does not change. In 6.3 replace the two sentences "For each of them s starts and ends outside b\*, visits b and is open in b\*; so by (Pl) ... and they have a place in b\*." by "For each of them the strands of s in Q are the unique longest open filling of L_Q(s), because Q is in V''; so by (Pl\*) they have a place in b\*."
  2. (Pl) implies (Pl\*). Let s and Q be as in (Pl\*). Then s starts and ends outside b\*, visits b and is open in b\*; take (u,v) and U from (Pl). As u and v have a neighbour in U, they are in b\*, so (u,v) is a step of a strand of s in Q. The sites of the strands are open. So none of them is in U, and only u and v have a neighbour in U: this is (4.1). Hence Lemma 5.2 and the corrected Claim M give Claims L and L'.
  3. The two properties differ in two points; 7.2 names only the first one. (Pl) asks for a step in every path that is open in b\*, (Pl\*) only in paths whose strands are the unique longest filling. In (Pl) no open site of b\* except u, v may be in U or next to U; in (Pl\*) no site of the strands except u, v. Other open sites next to U are allowed in (Pl\*); the surgery closes them.
  *Checks of the corrected form:* two hostile audits (`audit_hostile_A5.md`, F2; `../saw-maximal-paths-4/audit_hostile_A2.md`, Section 6). The blind reader had the form with (Pl) and proved that one.
- **F3 (the range of p in Claim L).** H. Kesten, *Asymptotics in high dimensions for percolation*, in: Disorder in Physical Systems, Oxford Univ. Press, 1990, 219-240, Theorem 1: 1/(2d-1) <= p_c^site(Z^d) <= 1/(2d)+O((log log d)^2/(d log d)). So the interval p_c <= p <= c_1 log d/d is not empty for large d. d_0 is not computed. With c_1 = 1/400 the interval is empty unless log d > 200.
- **F4 (Claim L').** It holds for p_c <= p <= c_1 log d/d, critical value included, with the same proof.
