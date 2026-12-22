Curated by Paata Ivanisvili

# N210: exponentially many maximal self-avoiding paths when the top value does not percolate (plane)

Problem N210 (source: Duminil-Copin, Kesten, Nazarov, Peres, Sidoravicius, Ann. Probab. 48 (2020), 2176-2188). Constructor report, second attack.
Work: 22:24 PT, 21 December 2026, to 09:00 PT, 22 December 2026 (with interruptions).

**Status: PROVED (d = 2, every finite law whose largest value has probability < p_c^site(Z^2)); not yet audited.** For these laws the full conjecture
holds: at least 2^{delta n} maximal self-avoiding paths of n sites, except with probability e^{-delta n}. In fact *every* maximal path can be changed in
linearly many disjoint squares of a fixed size. The hypothesis covers for example the fair coin (P = 1/2 < 0.556 < p_c^site(Z^2)) and every law whose largest value
has probability at most 0.556. The method works in every dimension except for one deterministic lemma (re-linking inside a cube), which is proved here only for
d = 2; so for d >= 3 the result is conditional on that lemma. **Not claimed:** the case P(w_0 = max) >= p_c (there the conjecture is equivalent, by the verified earlier
work, to the statement (Sat) about open paths in supercritical percolation, at least when the top value percolates), and d >= 3 without the lemma.

## 1. Claims

Setting. (w_x) i.i.d. on Z^d with values in a finite set T. A path is a finite sequence s = (s_1,...,s_n) of distinct sites with |s_{i+1}-s_i|_1 = 1; |s| = n
is its number of sites; SAW_n = paths with n sites and s_1 = 0; W_s = sum of w over s; M_n = max of W over SAW_n; Pi_n = set of maximisers; N_n = |Pi_n|.

- **Claim A.** d = 2, P(w_0 = max T) < p_c^site(Z^2). There are delta > 0, n_0 with P(N_n <= 2^{delta n}) <= e^{-delta n} for n >= n_0.
- **Claim A'.** Same hypothesis. There are K, delta > 0, n_0 such that for n >= n_0, with probability >= 1 - e^{-delta n}, every s in Pi_n has at least
  delta n pairwise disjoint K x K squares Q in which s is flexible (Definition 3.1).
- **Claim B (re-linking lemma, deterministic, d = 2).** Lemma 5.1 below.
- **Claim C (every d >= 2).** If the re-linking property (R_d) of Section 8 holds, then Claims A and A' hold in Z^d for every law with P(w_0 = max T) < p_c^site(Z^d).

## 2. Ledger
| Claim | Tag |
|---|---|
| A, A' (d = 2) | [proved] |
| B (d = 2) | [proved]; one finite check by computer (282 800 cases, `code_A/corner_routing.py`, 17 seconds) |
| C (d >= 3) | [conditional on (R_d)] |
| laws with P(max) >= p_c | not treated |

## 3. Preparations (all d >= 1 unless stated)

If w_0 is constant, N_n = |SAW_n| and there is nothing to prove. Otherwise replace w by aw+b, a > 0; this does not change Pi_n. So **min T = 0, max T = 1**. Put
p_* = min{P(w_0 = 0), P(w_0 = 1)} > 0.

**3.1 Flexible boxes.** A *box* is a translate Q of {0,...,K-1}^d, K >= 3. Q° = set of the sites of Q all of whose neighbours lie in Q.
*Definition.* A path s is *flexible in Q* (for w) if there is a path t != s with |t| = |s|, t_1 = s_1, W_t = W_s, t_i = s_i whenever s_i is not in Q°, and t_i in Q° whenever
s_i in Q°. X(s) = X(s,w) is the number of ALL translates Q in which s is flexible.
Facts. (a) Whether s is flexible in Q depends on w only through w restricted to Q. (b) X(s) <= K^d |s|, since a site lies in K^d translates.
(c) Flexibility in Q depends only on the maximal blocks of consecutive sites of s in Q° (as unoriented paths), on the sites of s next to these blocks and on
whether a block contains s_1 or the last site: t is obtained by replacing each block by a path in Q° with the same number of sites which can be attached at the same
places.

**Lemma 3.2.** If s in Pi_n, then N_n >= 2^{X(s)/K^d}.
*Proof.* Split the translates into K^d classes of pairwise disjoint boxes. One class contains k >= X(s)/K^d boxes Q_1,...,Q_k in which s is flexible, with alternatives
t^1,...,t^k. For J in {1..k} let s^J_i = t^j_i if s_i in Q_j° with j in J, and s^J_i = s_i otherwise. If s_i in Q_j°, then s_{i+-1} in Q_j, so s_{i+-1} is not in another
Q_l°; hence s^J_i and s^J_{i+1} are consecutive sites of t^j or of s, so they are neighbours. The sites of s^J are distinct, because the indices with s_i in Q_j° are mapped
injectively into Q_j° and the sets Q_j° are disjoint and contain no other s^J_i. So s^J in SAW_n and W(s^J) = W(s) + sum_{j in J}(W(t^j)-W(s)) = M_n. Different J give different paths. []

**3.3 Concentration.** Let C be a finite set of paths and f_s, s in C, functions of w such that f_s depends on at most m sites and changes by at most c when w is changed at one site. Let
F = max_{s in C} f_s. Then for all u real, t > 0: P(F <= u) P(F >= u+t) <= exp(-t^2/(4c^2 m)).
*Proof.* Talagrand's inequality (Publ. Math. IHES 81 (1995), Theorem 4.1.1): P(A) P(d_T(.,A) >= r) <= e^{-r^2/4} for product measures, where
d_T(w,A) = sup_{|a|_2 <= 1} inf_{y in A} sum_i |a_i| 1{w_i != y_i}. Let A = {F <= u}, F(w) >= u+t, f_s(w) = F(w), I the set of the sites on which f_s depends, a = 1_I/|I|^{1/2}. If y in A, then
f_s(y) <= u, so w and y differ on at least t/c sites of I; thus d_T(w,A) >= t/(c m^{1/2}). []
Consequence (take u = median, then u + t = median): |F - EF| has the tail P(|F-EF| >= t) <= C e^{-c' t^2/m} for all t >= 0, where C, c' > 0 depend only on c.
This applies to M_k (m = k, c = 1): **P(|M_k - EM_k| >= t) <= C e^{-c' t^2/k}** for all k, t.

**Lemma 3.4.** mu = lim EM_n/n exists.
*Proof.* Let a_n = EM_n. The last m sites of a path in SAW_{n+m} form a path that starts at a site x with |x|_1 <= n. By 3.3 and a union bound over (2n+1)^d starting sites,
a_{n+m} <= a_n + E max_{|x|_1<=n} M_m^{(x)} <= a_n + a_m + C(N log(N+1))^{1/2}, N = n+m, if n/2 <= m <= 2n. For n/2 <= m <= 2n one has n^{2/3}+m^{2/3}-N^{2/3} >= c N^{2/3}, c > 0. So
for B large a'_n = a_n + Bn^{2/3} satisfies a'_{n+m} <= a'_n+a'_m for n/2 <= m <= 2n. Splitting k = floor(k/2)+ceil(k/2) gives a'_{km} <= k a'_m for all k, m >= 1. Removing the last site gives a_{n+1} <= a_n+1, so
limsup a_n/n <= a'_m/m for every m, and with m -> infinity along a sequence that realises the liminf, limsup a_n/n <= liminf a_m/m. []

**Lemma 3.5.** mu >= E w_0 > 0. If P(w_0 = 1) < p_c^site(Z^d), then mu < 1.
*Proof.* A straight path gives the first statement. Call x open if w_x = 1. For p < p_c the open cluster C(x) satisfies P(|C(x)| >= r) <= C_0 e^{-c_0 r} (Antunovic-Veselic, J. Stat. Phys. 130 (2008), 983-1009; for Z^d
Menshikov, Aizenman-Barsky, Aizenman-Newman). Suppose that some s in SAW_n has l <= an sites that are not open. They cut s into l+1 disjoint open paths R_0,...,R_l (possibly empty)
with r_0,...,r_l sites, sum r_i = n-l. The path R_i starts at a site u_i (u_0 = 0) and ends at a site v_i with |v_i-u_i|_1 <= r_i; the closed site after it is a neighbour of v_i and u_{i+1} is a neighbour of this closed site. By the van den Berg-Kesten inequality
(J. Appl. Probab. 22 (1985), 556-569) the probability that disjoint open paths with r_i sites start at the u_i is at most prod C_0 e^{-c_0 r_i}. Summing over v_i and the closed sites, the probability of the existence of s is at most
sum_{l<=an} sum_{(r_i)} prod_{i<=l} (2d)^2(2r_i+1)^d C_0 e^{-c_0 r_i} <= sum_{l<=an} binom(n,l) A^{l+1} e^{-c_0(n-l)/2}, A = sup_r (2d)^2(2r+1)^d C_0 e^{-c_0 r/2}, which is <= e^{-c_0 n/8} for small a > 0 and large n. Outside this event M_n <= n - a n(1-theta), theta = second largest value
of T. So mu <= 1-a(1-theta) < 1. []
(Remark. Conversely mu = 1 if the top value percolates, by the earlier verified bound P(M_n <= n-m) <= (1-theta_d)^m. So the hypothesis is natural.)

**From now on 0 < mu < 1.**

## 4. The reduction: from exponential probability and fixed length to one estimate in the mean without length constraint

For h in (0, K^{-d}] let M_n^h = max_{s in SAW_n} (W_s - hX(s)).

**Lemma 4.1.** Suppose that there are kappa > 0 and n_1 with EM_n^h <= EM_n - kappa n for n >= n_1. Then there is c > 0 with P(some s in Pi_n has X(s) < (kappa/4h) n) <= e^{-cn} for all large n.
*Proof.* The function W_s - hX(s) depends on the sites at distance <= K from s, at most (2K+1)^d n sites, and changes by at most 1 + hK^d <= 2 if w is changed at one site. By 3.3, outside an event of probability <= Ce^{-cn} we have
|M_n-EM_n| <= kappa n/4 and |M_n^h-EM_n^h| <= kappa n/4, hence M_n^h <= M_n - kappa n/2. If s in Pi_n had X(s) < (kappa/4h)n, then M_n^h >= M_n - kappa n/4. []

*Lagrange function.* Fix 0 < eps <= min(mu,1-mu)/2 =: lambda_0. For fixed n put **Lambda(k) = mu k + eps|k-n|**. For k < l
(4.1)   lambda_0 (l-k) <= Lambda(l)-Lambda(k) <= (1-lambda_0)(l-k),   Lambda(l)-Lambda(k) <= mu(l-k)+eps(l-k),
and lambda_0 <= 1/4. For every path s with s_1 = 0, **of any length**, let Phi^h(s) = W_s - Lambda(|s|) - hX(s), and L^h = sup_s Phi^h(s), h >= 0.
Let A_0 be the event limsup M_k/k <= mu; P(A_0) = 1 by 3.3, and A_0 is not affected by changes of w at finitely many sites. On A_0 the supremum is attained and the set of maximisers is finite and non-empty.
Let s^h be the first maximiser in a fixed enumeration of all paths.

**Lemma 4.2.** (i) M_n^h <= L^h + mu n and L^h <= L^0 - hX(s^h). (ii) limsup_n EL^0/n <= 0.
(iii) If EX(s^h) >= c_1 n for all large n, then EM_n^h <= EM_n - (hc_1/2)n for all large n.
*Proof.* (i) For s in SAW_n, W_s-hX(s) = Phi^h(s)+mu n. Also L^h = Phi^0(s^h)-hX(s^h). (ii) Let 0 < e_1 <= eps. Since e_1 k - eps|k-n| <= e_1 n for all k, M_k-Lambda(k) <= (M_k-(mu+e_1)k)^+ + e_1 n, so
EL^0 <= e_1 n + sum_k E(M_k-(mu+e_1)k)^+. For large k, EM_k <= (mu+e_1/2)k, and 3.3 shows that the sum converges; it does not depend on n. (iii) EM_n^h <= mu n + EL^0 - hc_1 n <= mu n - hc_1 n + o(n) and EM_n = mu n+o(n).
(L^h is integrable: L^0 >= L^h >= -(mu + hK^d)n, use a straight path with n sites.) []

**So everything follows from: EX(s^h) >= c_1 n for one choice of K, h and all large n.** The path s^h is optimal among paths of all lengths, and a site costs between lambda_0 and 1-lambda_0. This removes the constraint on the
length and the influence of the free end of the path.

## 5. The re-linking lemma (d = 2)

Let K >= 20, Q = {0,...,K-1}^2 (or a translate), D = {6,...,K-7}^2, m = floor(K/2), e_1 = (6,m), e_2 = (6,m+1).

**Lemma 5.1.** Let 0 not in Q and let s be a path with s_1 = 0 that visits D. Then (a) or (b):
(a) for every path r in D from e_1 to e_2 there is a path s^r with first site 0, s^r \ Q = s \ Q, s^r cap D = r;
(b) there is e in the boundary ring of D such that for every path r in D that starts at e there is a path s^r with first site 0, s^r \ Q = s \ Q, s^r cap D = r, and s^r ends with r.
In both cases |s^r cap (Q\D)| <= 24K, every step of s between two sites outside Q is a step of s^r, and s^r and s have the same last site if s ends outside Q.

*Proof.* **5.2 Strands.** Let G_1 be the ring of the sites of Q that have a neighbour outside Q (a cycle with 4K-4 sites). A corner of Q has two neighbours outside Q, every other site of G_1 has one. For the corner c = (0,0) let
p=(0,1), a=(0,2), q=(1,0), b=(2,0), d=(1,1); at the other corners use the symmetric notation. A *strand* is a maximal block of consecutive sites of s in Q. It is *full* if s leaves Q after it; only the last strand can fail to be full. Both end sites of a full strand
lie on G_1. A full strand with one site is a corner. A full strand is *kept* if, for some corner, its set of sites is contained in {c,p,q,d}, in {c,p,a} or in {c,q,b}. Let S be the set of the full strands that are not kept. Let s^ be s, without its last strand if this strand is not full.

*Case I: S is empty.* Kept strands do not meet D, so the last strand is not full and visits D. Let e be its first site in D. Follow s until e and then r. This is a path, since the earlier strands are kept and the part of the last strand before e lies in Q\D. This is (b); |Q\D| = 24K-144.

*Case II: S is not empty.* For a strand (x_1,...,x_r) in S its first *effective end* is x_1 if x_1 is not a corner, and x_2 if x_1 is a corner; the last effective end is defined in the same way from the other side. Let P be the set of all effective ends and Ob the set of all sites of kept strands together with the
corners that are end sites of strands in S.

(E1) *P consists of 2|S| different sites of G_1, none of them a corner, and P cap Ob is empty.* The neighbours of a corner in Q lie on G_1 and are not corners. The two effective ends of one strand can coincide only if the strand is {c,p} or {c,q} (kept), because no site is a neighbour of two corners.

(E2) *Ob is contained in the union of the sets {c,p,a,q,b,d} of the four corners, and at each corner: a in Ob implies p in Ob; b in Ob implies q in Ob; d in Ob implies p, q in Ob.* A kept strand that contains a is contained in {c,p,a} and has more than one site, so it contains p. A kept strand that contains d has d in its interior (d is not on G_1), so
its two neighbours in the strand are p and q.

(E3) *At no corner are all four sites a, p, q, b in P.* Suppose that p, q in P. Let S_p be the strand of p and n_p the next site of S_p after p, seen from the end where p is the effective end. (It exists: S_p is not {p} and not {c,p}.) If n_p = c, then the next site after c is outside Q, or it is q. In the first case S_p = {p,c} is kept. In the second case q is in S_p and is an effective end, so S_p = {p,c,q}, kept. Both are
impossible, so n_p in {a,d}. In the same way n_q in {b,d}. If n_p = n_q = d, then S_p = S_q is contained in {c,p,d,q}, kept; impossible. So n_p = a or n_q = b. Let n_p = a. If a in P, then a is an effective end of S_p, so S_p is {p,a} or {c,p,a}, kept; impossible. So a is not in P. In the same way b is not in P if n_q = b. []

**5.3 The new matching.** Let k = |S| and let p_1,...,p_{2k} be the sites of P in the cyclic order of G_1 (left side downwards, bottom side to the right, right side upwards, top side to the left), numbered so that the step {(0,m),(0,m+1)} lies on the arc A_1 from p_1 to p_2. A_i is the arc from p_i to p_{i+1} (indices mod 2k). Remove from s^, for each strand in S, all sites strictly between its two effective ends; if the two
effective ends are neighbours, remove the step between them. This leaves k+1 disjoint paths U_0,...,U_k ("pieces"). U_0 starts at 0, U_k ends at the last site of s^, all other ends of pieces are in P, and every site of P is the end of exactly one piece. The pieces contain all sites of s outside Q and all steps between them; inside Q they consist of P and Ob.
For a perfect matching M of P let G(M) be the graph formed by the pieces and one additional edge for every pair of M. It is the disjoint union of one path from 0 to the last site of s^ and of cycles.
Let M_0 = {p_1p_2, p_3p_4, ..., p_{2k-1}p_{2k}}. For j = 1,...,k-1: if in G(M_{j-1}) the sites p_{2j} and p_{2j+1} are in different components, replace the pairs xp_{2j} and p_{2j+1}p_{2j+2} of M_{j-1} by p_{2j}p_{2j+1} and xp_{2j+2} (this gives M_j); we say that j is a *merger*. Otherwise M_j = M_{j-1}. (The pair p_{2j+1}p_{2j+2} is in M_{j-1}, because steps before j do not touch it.)
A merger joins two components, at least one of which is a cycle, to one component. After step j the sites p_1,...,p_{2j+2} are in one component. So **G(M_{k-1}) is a single path**; it starts at 0 and contains all pieces.
*Shape of M = M_{k-1}.* For a maximal interval [u,v] of mergers M contains the *inner* pairs p_{2j}p_{2j+1}, u <= j <= v, and the *outer* pair p_{2u-1}p_{2v+2}. For every i that belongs to no such group, M contains p_{2i-1}p_{2i}. Give the arc A_i the letter S if p_ip_{i+1} in M is an inner pair or a pair of the last kind (joined along A_i), and N otherwise; and the digit 1 if an outer
pair p_{2u-1}p_{2v+2} passes over it (2u-1 <= i <= 2v+1), 0 otherwise. Then in cyclic order the state changes at each site of P in one of the ways
(5.1)   S0->N0, N0->S0, N0->N1, N1->N0, N1->S1, S1->N1,
the arc A_{2k} has state N0 and the arc A_1 has state S0 or N1. (If all j are mergers, p_1p_{2k} is an outer pair; it passes over A_1,...,A_{2k-1}, not along A_{2k}.)

**5.4 The new matching is realised by disjoint paths near the boundary.** The four *corner blocks* are the 6 x 6 squares at the corners of Q. The *side zone* of the left side is {(0,i),(1,i): 6 <= i <= K-7}, similarly for the other sides. In the side zones use: the step {(0,i),(0,i+1)} if it lies on an arc with letter S; the step {(1,i),(1,i+1)} if {(0,i),(0,i+1)} lies on an arc with digit 1; the step {(0,i),(1,i)} if (0,i) in P
and the state changes there by N0->N1 or N1->N0. The first two rules are also used for the steps between a side zone and a corner block (i = 5 and i = K-7). By (5.1) every site is used by at most one link.
In a corner block the following finite statement is used (coordinates of the corner (0,0); block {0,...,5}^2, boundary order (0,5),...,(0,1),(0,0),(1,0),...,(5,0)).

> **Lemma 5.5 (corner blocks).** Let P' be a subset of the ten sites (0,i),(i,0), 1 <= i <= 5, that does not contain all of a,p,q,b. Let Ob' be a subset of {c,p,a,q,b,d}, disjoint from P', with a in Ob' => p in Ob', b in Ob' => q in Ob', d in Ob' => p,q in Ob'. Give states in {S0,N0,S1,N1} to the arcs between consecutive sites of P' (including the first arc, which enters at (0,5), and the last arc, which leaves at (5,0)) such that all changes are among (5.1).
> Then there are pairwise disjoint paths in the block minus Ob' that join the two ends of every arc with letter S and the two ends of every maximal interval of arcs with digit 1; an interval that is not finished in the block enters or leaves at (0,5), (5,0) for the letter S and at (1,5), (5,1) for the digit 1. Sites of P' are used only as ends of their own link.

*Proof of Lemma 5.5.* There are 282 800 cases. The script `code_A/corner_routing.py` finds the paths in every case (short links first, then outer links, always with the boundary on the right hand) and verifies each solution independently (steps, disjointness, forbidden sites, ends). Output: `cases 282800 failures 0`. []

By (E1)-(E3) the hypotheses of Lemma 5.5 hold at each corner. So all pairs of M are realised by pairwise disjoint paths in (G_1 u G_2 u corner blocks) \ Ob, G_2 = second ring; they meet the pieces only in their ends in P. Together with the pieces they form a path s° with first site 0, s° \ Q = s \ Q and s° cap D = empty, with at most 8K+130 sites of links and at most 24 sites of Ob in Q.

**5.6 Access.** The step {(0,m),(0,m+1)} lies on A_1, whose state is S0 or N1, in a side zone. If the state is S0, the step {(0,m),(0,m+1)} belongs to s° and (1,m),(1,m+1) do not. If it is N1, the step {(1,m),(1,m+1)} belongs to s°. Remove this step and add the straight segments in the rows m and m+1 from its ends to e_1 and e_2; their sites (t,m),(t,m+1), t <= 5, are not in s°. Now insert r. This gives s^r as in (a).
The number of sites in Q\D is at most 8K+130+24+10 <= 24K. []

*Test.* `code_A/relink_test.py` carries out the whole construction for random dense self-avoiding paths (backbite moves; up to 33 strands in Q, K = 20 to 26) and checks every property of the lemma: 750 paths, no failure. (Evidence only; the proof does not use it.)

## 6. The gadget (d = 2)

**6.1 Construction.** Let D' = {7,...,K-8}^2. We need a path H in D' from (7,m) to (7,m+1) with the following property: there are J >= K^2/100 pairwise disjoint 7 x 7 squares N_1,...,N_J in D' such that H cap N_j consists of the central 5 x 5 square B_j of N_j and of the two sites next to the middle sites x_j, y_j of the left and of the right side of B_j; and H passes B_j in one block, from x_j to y_j or from y_j to x_j.
*Core.* In coordinates {0,...,4} x {-2,...,2} the block is passed along
(0,0),(0,1),(0,2),(1,2),(1,1),(1,0),(1,-1),(0,-1),(0,-2),(1,-2),(2,-2),(2,-1),(2,0),(2,1),(2,2),(3,2),(4,2),(4,1),(3,1),(3,0),(3,-1),(3,-2),(4,-2),(4,-1),(4,0),
a path through all 25 sites from (0,0) to (4,0).
*Rows.* A row is a horizontal segment from x = 12 to x = 12+8m_1, m_1 = floor((K-30)/8), in which the sites with 14+8i <= x <= 18+8i, 0 <= i < m_1, are replaced by cores. Take 2m_2 rows at heights 12+8j (j = 0,...,2m_2-1), m_2 = floor((K/2-20)/16), and 2m_2 rows at heights m+6+8j. H goes from (7,m) down the column x = 7 to height 12, to the right into the first row, then through the lower rows alternately to the right and to the left (vertical connections at
x = 12+8m_1 and x = 12), then up the column x = 12 to height m+6, through the upper rows in the same way, from the left end of the last row to the column x = 7 and down this column to (7,m+1). For large K all this lies in D', J = 4m_1m_2 >= K^2/100 and |H| >= 25J >= K^2/4.
Let **eta = 1 on H and 0 on Q \ H**. Let r_a = e_1, H, e_2 (a path in D from e_1 to e_2). For e in the boundary ring of D let r_b(e) go from e along this ring to the first of the two sites e_1, e_2 and then through H. In both cases the path contains H and at most 4K sites of D \ H.
So for every path s from 0 that visits D there is, by Lemma 5.1, a path **s*** from 0 with s* \ Q = s \ Q, H contained in s*, and
(6.1)   |s* cap (Q \ H)| <= 30K.
Moreover X(s*) and X(s), computed with environments that agree outside Q, differ by at most 4K^2: for the translates that do not meet Q nothing changes by fact (c) in 3.1, and (2K-1)^2 translates meet Q.

**Lemma 6.2.** Let K^2/100 > 31K/lambda_0 + 1, h <= 1/(4K^2), 0 not in Q, w = eta on Q. Then every maximiser s of Phi^h that visits D is flexible in Q.
*Proof.* Let g = |H \ s| and z = |s cap (Q\H)|. Then W_{s*}-W_s = g, and |s*|-|s| = g+e-z with e = |s* cap (Q\H)| <= 30K. By (4.1): if g+e-z >= 0, then W_{s*}-Lambda(|s*|)-(W_s-Lambda(|s|)) >= g-(1-lambda_0)(g+e-z) >= lambda_0(g+z)-e; if g+e-z < 0, then it is >= g+lambda_0(z-g-e) >= lambda_0(g+z)-e.
Since Phi^h(s*) <= Phi^h(s), we get lambda_0(g+z) <= 30K+4K^2h <= 31K. So at most 31K/lambda_0 of the squares N_j contain a site of H \ s or of s cap (Q \ H). By the choice of K there is j such that s cap N_j = H cap N_j and N_j does not contain the last site of s (the first site is 0, not in Q). The steps of s that leave B_j go to one of the two sites next to x_j and y_j,
because the other neighbours of B_j are not in s. So s cap B_j is one block of consecutive sites, from x_j to y_j or back, that passes all 25 sites. Reflect this block in the axis through x_j and y_j. The new path t has the same number of sites and the same weight (w = 1 on B_j), and t != s, since the block contains a site off the axis and visits its mirror image at another time. As B_j is contained in Q°, s is flexible in Q. []

**Lemma 6.3.** Let beta = (1-mu)/16, eps <= (1-mu)/32, h <= 1/(4K^2) and K large (depending on mu). Let 0 not in Q and let s be a maximiser of Phi^h(.,w) that visits D and satisfies
(6.2)   W_Q(s) - mu|s cap Q| <= beta K^2,   W_Q(s) = sum of w over s cap Q.
Let w' = eta on Q, w' = w outside Q. Then every maximiser of Phi^h(.,w') visits D, and so, by Lemma 6.2, is flexible in Q.
*Proof.* W'_{s*}-W_s = |H|-W_Q(s) and |s*|-|s| = |H|+e-|s cap Q|, of absolute value <= K^2. By (4.1)
Phi^h(s*,w')-Phi^h(s,w) >= |H|-W_Q(s)-mu(|H|+e-|s cap Q|)-eps K^2-4K^2h >= (1-mu)|H|-beta K^2-30K-eps K^2-1 >= (1-mu)K^2(1/4-1/16-1/32)-30K-1 > 2
for K large. So L^h(w') > L^h(w)+2. If a path t does not visit D, then W'_t <= W_t, because w' = 0 <= w on Q\D, and Phi^h(t,w') <= Phi^h(t,w)+4K^2h <= L^h(w)+1. So t is not a maximiser for w'. []

## 7. Many squares; end of the proof of Claims A and A'

Constants: mu -> lambda_0 = min(mu,1-mu)/2, beta = (1-mu)/16, eps = min{lambda_0,(1-mu)/32} -> K (so large that Lemmas 6.2 and 6.3 hold and 24/K <= beta/4) -> h = eps/(100K^2). All are independent of n.

**Lemma 7.1 (deterministic).** Let s be a path with W_s-mu|s| <= beta|s|/4. Let O(s) be the set of the translates Q such that s visits D_Q and (6.2) holds. Then |O(s)| >= beta|s|/4.
*Proof.* Let V be the set of the translates Q with s cap D_Q not empty. As every site lies in |D_Q| = (K-12)^2 sets D_Q, |V| >= |s|. Let B = V \ O(s). Then K^2(W_s-mu|s|) = sum_Q (W_Q(s)-mu|s cap Q|). The terms with Q in B are > beta K^2, those with Q in O(s) are >= -mu K^2, and the sum of the others is >= -sum_Q |s cap (Q\D_Q)| = -(K^2-(K-12)^2)|s| >= -24K|s|.
So beta|B| <= (W_s-mu|s|)+mu|O(s)|+24|s|/K <= beta|s|/2+mu|O(s)|, and |s| <= |V| = |B|+|O(s)| gives |s|/2 <= (1+mu/beta)|O(s)|. As beta+mu <= 1, |O(s)| >= beta|s|/(2(beta+mu)) >= beta|s|/2. []

**Lemma 7.2.** With probability tending to 1 as n -> infinity, n/2 <= |s^h| <= 2n and W_{s^h}-mu|s^h| <= beta|s^h|/4.
*Proof.* Let e_1 = min{eps/20, beta/8} and let E_n be the event that M_k <= mu k+e_1 max(k,n) for all k and M_n >= (mu-e_1)n. By 3.3 and Lemma 3.4, P(E_n) -> 1 (for k >= k_0 the k-th condition fails with probability <= Ce^{-c max(k,n)}, for k < k_0 it is trivial for large n). On E_n, L^h >= M_n-mu n-hK^2n >= -(eps/20+eps/100)n >= -eps n/10. For |s| = k < n/2: Phi^h(s) <= e_1 n-eps n/2 < -eps n/10.
For k > 2n: Phi^h(s) <= e_1k-eps(k-n) <= e_1k-eps k/2 < -eps n/10. So n/2 <= |s^h| <= 2n, and W_{s^h}-mu|s^h| <= e_1 max(|s^h|,n) <= 2e_1|s^h| <= beta|s^h|/4. []

**7.3 The estimate in the mean.** For a box Q with 0 not in Q let O_Q = {w in A_0: Q in O(s^h(w))} and F_Q = {w in A_0: every maximiser of Phi^h(.,w) is flexible in Q}. By Lemma 6.3, w in O_Q implies (w outside Q, eta on Q) in F_Q. The set of the configurations outside Q for which (.,eta) in F_Q thus contains the projection of O_Q, and it is independent of w on Q. So
P(F_Q) >= P(w = eta on Q) P(O_Q) >= p_*^{K^2} P(O_Q).
Sum over all Q with 0 not in Q (all but K^2 translates), and use Lemmas 7.1 and 7.2:
EX(s^h) >= sum_Q P(F_Q) >= p_*^{K^2}(E|O(s^h)|-K^2) >= p_*^{K^2}(P(E_n) beta n/8-K^2) >= c_1 n for all large n, c_1 = p_*^{K^2}beta/16.

**7.4 End.** By Lemma 4.2 (iii) the hypothesis of Lemma 4.1 holds with kappa = hc_1/2. So, with probability >= 1-e^{-cn}, X(s) >= (c_1/8)n for every s in Pi_n. By the pigeonhole principle for the K^2 classes of disjoint translates every s in Pi_n is flexible in at least (c_1/(8K^2))n pairwise disjoint boxes; this is Claim A'. By Lemma 3.2, N_n >= 2^{(c_1/(8K^2))n}. This is Claim A, with any delta < min{c, c_1/(8K^2)}. **[]**

## 8. Every dimension: what is missing (Claim C)

**(R_d)** For every eta_0 > 0 there is K_0 such that for all K >= K_0 there are 1 <= t <= eta_0 K and two neighbouring sites e_1, e_2 on the boundary of D = {t,...,K-1-t}^d with the following property. For every cube Q of side K with 0 not in Q and every path s from 0 that visits D (translated), (a) or (b) of Lemma 5.1 holds (without the bound for the number of sites).

*Proof of Claim C.* Sections 3 and 4 are written for all d. In Section 6 use cores that lie in planes parallel to the (x_1,x_2)-plane, in layers at mutual distance 3, joined by one long path H in D' (D without its boundary ring) from the neighbour of e_1 to the neighbour of e_2; then J >= c_dK^d and |H| >= 25J with c_d > 0 depending only on d. The reflection of a core is x_2 -> -x_2 (relative coordinates). In (6.1) replace 30K by
|Q\D| + |boundary ring of D| <= 2d eta_0K^d+2dK^{d-1}. The proofs of Lemmas 6.2, 6.3 and 7.1 need only that this number is at most a small constant (depending on mu, d) times K^d: choose eta_0 = eta_0(mu,d) first, then K. In Lemma 7.1 replace 24K|s| by 2dt K^{d-1}|s| <= 2d eta_0K^d|s|. The other parts do not change. (For (b): the boundary ring of D minus one site is connected for d >= 2, so one can walk on it from e to e_1 without e_2.) []

(R_d) for d >= 3 is a purely combinatorial statement: any number of sites of the shell Q\D may be used. The proof for d = 2 uses the cyclic order on the boundary ring. For d >= 3 the pairs of neighbouring ports can be joined along lines in the faces, and mergers are possible in the second layer; the unsolved point is the neighbourhood of the edges of the cube, where the inward neighbours of two boundary sites coincide.

## 9. What this gives for the question of the sheet, and what stays open
1. First laws for which the conjecture holds with the exponential count and the exponential probability. In the plane the conjecture is now proved for ALL laws with P(w_0 = max) < p_c^site(Z^2).
2. In the plane there remain exactly the laws with P(w_0 = max) >= p_c^site(Z^2). If the top value percolates, the conjecture is equivalent to (Sat) (earlier verified work): 1 <= #open walks of n steps <= 2^{delta n} has probability <= e^{-delta n}. There mu = 1, a site costs 1 - lambda_0 -> 1, and no change of the weights can force a visit; the confined case stays open.
3. d >= 3: (R_d).
The earlier obstructions do not contradict the proof. (a) Walks without free turn: the gadget does not look for free turns, it creates a crossing. (b) Failure of local surgery: the new maximiser may be completely different from the old one; only its value is used. (c) The tree: Lemma 5.1 and the core use the squares of the lattice.

## 10. Literature
Read for this work: the source (arXiv:1801.05777, whole proof); A. Jacquet, Electron. J. Probab. 28 (2023), arXiv:2204.02021 (Introduction with Theorem 1.4 and its sketch of proof); the sweep block and the second reader's paragraph (catalog/recheck/sweep2_F.md, reverse_audit_3.md). Methods used and credit: resampling of one box and strict inequalities go back to van den Berg-Kesten
(Ann. Appl. Probab. 3 (1993), 56-80); patterns in all geodesics with exponential probability: Jacquet, and Andjel-Vares; number of geodesics: Nakajima (J. Stat. Phys. 174 (2019), 259-275). The second reader proposed independently the penalised maximum with one resampled box for sparse laws. New here, as far as we can tell: the result itself; the Lagrange function that removes the length constraint and gives every n;
the re-linking lemma; the gadget with full 5 x 5 blocks. Verdict for Claims A, A', B: NEW AS FAR AS WE CAN TELL (no paper treats maximal self-avoiding paths of fixed length; see the sweep of 21 December 2026).

## 11. Where to attack
1. Lemma 5.1: (E3), the numbering that puts the step {(0,m),(0,m+1)} on A_1, and the use of Lemma 5.5 at all four corners (few ports; one arc that passes several corners).
2. Lemma 5.5: independent program.
3. Fact (c) in 3.1: X does not change for boxes that do not meet Q, although the order and the direction of the pieces change.
4. Lemma 6.2: the comparison path s* is built from the maximiser s in the NEW environment; s may have many strands in Q.
5. 7.3: the maximiser depends on w in Q; the event F_Q is about all maximisers of the new environment.
6. Lemma 4.2 (ii) and Lemma 3.4: only E L^0 = o(n) is used.

## 12. Proposed text for the sheet (LaTeX)
\begin{quote}
\textbf{Theorem (plane, top value not percolating).} Let $d=2$ and let the law of $\omega_0$ have finite support with $\mathbb P(\omega_0=\max\Theta)<p_c^{\rm site}(\mathbb Z^2)$. Then there is $\delta>0$ with $\mathbb P(|\Pi^{(n)}_{\max}|\le 2^{\delta n})\le e^{-\delta n}$ for all large $n$. Moreover, except on such an event, every maximal path can be changed, with the same length and weight, in at least $\delta n$ disjoint squares of a fixed size.
\end{quote}
\emph{Proof in brief.} Let $X(\pi)$ be the number of $K\times K$ squares in which $\pi$ has a second filling with the same length and weight. By concentration it suffices that $\max(W-hX)$ has a smaller linear rate than $\max W$. Replace the constraint $|\pi|=n$ by the price $\Lambda(k)=\mu k+\varepsilon|k-n|$, $\mu=\lim M_n/n$; since $\mu<1$ exactly below the percolation threshold, a site costs strictly between $0$ and $1$. In a square $Q$ put the value $1$ on a long path $H$
that runs through $\asymp K^2$ full $5\times5$ blocks and $0$ elsewhere. A deterministic lemma re-links the parts of any path outside $Q$ in a boundary layer of $O(K)$ sites, so that all of $H$ can be inserted; hence a maximiser that visits $Q$ wastes only $O(K)$ sites and crosses one block cleanly, and the mirror image of the crossing is a second filling. Resampling one square at a time gives $\mathbb E X\ge cn$.
\emph{Open:} laws whose top value has probability $\ge p_c^{\rm site}$ (equivalent to (Sat) when it percolates), and $d\ge3$ (only the re-linking lemma is missing).

---

## Errata after the checks (22 December 2026, 10:14 PT)

Hostile audit A (`audit_hostile_A.md`) and blind reconstruction A (`blind_reconstruction_A.md`) found no gap in Claims A, A', B; Claim C holds with F1, F2, R1. No proof in the plane is changed. Read the text above with these corrections.

- **R1 (Section 8, wording of (R_d); remark of the blind reader).** The words "(a) or (b) of Lemma 5.1 holds" include the last sentence of that lemma: *every step of s between two sites outside Q is a step of s^r.* This is a part of the hypothesis (R_d) and is used in the proof of Claim C: it controls the end of the path and the boxes that do not meet Q.
- **R2 (Section 1).** T is the set of the values that w_0 takes with positive probability; otherwise the hypothesis P(w_0 = max T) < p_c^site can be empty.
- **F1 (Section 8, constants).** Let |H| >= gamma_d K^d, gamma_d > 0. In dimension d take beta = (1-mu)/4 * min(gamma_d, 1/4), eps <= (1-mu) gamma_d / 8 (and eps <= lambda_0), h <= (2K)^{-d}. With the values of Section 7 Lemma 6.3 can fail for d >= 4.
- **F2 (Section 8).** For this proof e_1 and e_2 must have different neighbours in D', for instance they must not lie on an edge of D. The second proof (`blind_reconstruction_A.md`, Section 3) does not need this.
- **F3 (Sections 9, 12, "Open").** For d >= 3 only the re-linking lemma is missing if P(w_0 = max) < p_c^site(Z^d). For P(w_0 = max) >= p_c^site(Z^d) all dimensions are open here (for the plane see part 2).
- **F4 (references).** 0.556 < p_c^site(Z^2): J. van den Berg, A. Ermakov, Random Structures Algorithms 8 (1996), no. 3, 199-212. Exponential decay in Lemma 3.5: Antunovic-Veselic, J. Stat. Phys. 130 (2008), 983-1009.
- **F5 (Section 12, proof in brief).** "since mu < 1 exactly below the percolation threshold" should read "since mu < 1 if P(w_0 = max) < p_c^site".

*Addition (not a correction).* In the plane alternative (a) of Lemma 5.1 always holds (`blind_reconstruction_A.md`, Section 2). In Case I this is easy: the last strand can be led from its effective end through Q \ D to e_1, because a port at a corner always has a free neighbour outside the kept strands.
