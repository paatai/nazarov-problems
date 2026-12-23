Curated by Paata Ivanisvili

# N210, part (Sat) in Z^d, d >= 3, when the closed density is small: the unconfined case, a surface-order bound, and why the planar proof does not carry over

Constructor A, Tuesday 22 December 2026 (PT). Main problem: N210. Files: `SKETCH.md` (ideas and failures), `code_A/` (exact checks for Section 5).

**Status: PARTIAL.** The aim, (Sat) with an exponential rate for d >= 3, is **not** proved. Proved, for every d >= 3 and closed density q <= q_0(d):
(i) (Sat) with an exponential rate on the event that there is an open path with n sites from 0 without shortcuts (for example if 0 is joined by open sites to a site at distance n, or to infinity); (ii) hence (Sat) with the surface-order rate e^{-c n^{(d-1)/d}};
(iii) hence a weak form of the conjecture of N210 in d >= 3 for every finite law whose top value has probability >= 1-q_0(d). What remains is the confined case: 0 in a finite open cluster with at least n sites. Section 5 gives an exact example that shows that the planar filling lemma fails in d = 3, and a remark on why re-linking in small open cubes is not enough for the method of part 2.

## 1. Claims

**Setting.** Z^d with nearest neighbours; l^1-norm |x|_1. Each site is open with probability p = 1-q, independently. A path is a sequence s = (s_1,...,s_n) of distinct sites with |s_{i+1}-s_i|_1 = 1; it has n sites. It is open if all its sites are open. N_n = number of open paths with n sites and s_1 = 0. C(0) = open cluster of 0. For open sites x in C(0), D(x) is the least number of steps of an open path from 0 to x (chemical distance).

- **Theorem 1.** For every d >= 3 there are q_0 = q_0(d) > 0 and c = c(d) > 0 such that for 0 < q <= q_0 and all large n:
  (a) P( there is an open path with n sites from 0 that is free of shortcuts, and N_n < 2^{cn} ) <= e^{-n}, where s is *free of shortcuts* if |s_i-s_j|_1 = 1 implies |i-j| = 1;
  (b) P( 1 <= N_n < 2^{cn} ) <= e^{-c n^{(d-1)/d}}.
  Such a path exists if some x in C(0) has D(x) >= n-1; in particular if 0 is joined by an open path to a site x with |x|_1 >= n-1, or if C(0) is infinite.
- **Corollary 2.** Let d >= 3 and let the law of w_0 have finite support with P(w_0 = max) >= 1-q_0(d) (and w_0 not a.s. constant). Let N^max_n be the number of maximal paths with n sites from 0. There is c' > 0, depending on the law and on d, such that for all large n
  P( N^max_n <= 2^{c' n^{(d-1)/d}/ln n} ) <= e^{-c' n^{(d-1)/d}/ln n}.
- **Lemma 3 (free sites next to a crowded path; every d >= 2).** Let s be a path, let o be an open site not in s with a neighbour in s, and suppose that all sites at distance <= 2 from o are open, that no neighbour of o is an end of s, and that s has no bump and no free turn that involves o (Section 5). Then at least three neighbours of o are in s; if d = 2, all four are.
- **Example 4 (exact, checked by computer).** On the graph (Z/T) x (Z/L)^2 (a periodic quotient of Z^3, which looks like Z^3 near every site) there are closed self-avoiding paths without bumps and without free turns that visit all sites except a ninth of them; sizes in Section 5.

Not claimed: (Sat) with an exponential rate; anything for q > q_0; an explicit q_0; anything for confined clusters beyond (b).

## 2. Ledger
| Claim | Tag |
|---|---|
| Theorem 1 | [proved]; imported: the outer boundary of a finite connected set is *-connected (Deuschel–Pisztora 1996; Timár 2013) |
| Corollary 2 | [proved], given two verified results of `targets/saw-maximal-paths`: S8 with an n-dependent parameter (used in the same way in B10) and S14' |
| Lemma 3 | [proved] |
| Example 4 | [exact computation], `code_A/tunnel_example.py` |
| Section 5.3 (scale) | [remark on the method, no claim] |
| (Sat) with rate e^{-delta n}, d >= 3 | **not proved** |

## 3. Proof of Theorem 1

**3.1 Bumps.** A *bump* of an open path s = (s_1,...,s_n) is a pair (i,e) with 1 <= i < n and a unit vector e orthogonal to s_{i+1}-s_i such that s_i+e and s_{i+1}+e are open and not in s. Its *support* is the unit square {s_i, s_{i+1}, s_i+e, s_{i+1}+e}.

**Lemma 3.1.** If some open path s with n sites and s_1 = 0 has m bumps, then N_n >= 2^{m/(32 d^2) - 2}.
*Proof.* The sites of s in the support of (i,e) are s_i and s_{i+1}; so different bumps have different supports. A site lies in 2d(d-1) unit squares, so a support meets at most 8d(d-1) others. Greedily, at least m' = floor(m/(8d^2)) of the bumps have pairwise disjoint supports. Let k = floor(m'/4). For these m' bumps the numbers i are different, so at most 2k of them have i >= n-2k; at least m'-2k >= k of them have i <= n-2k-1. Choose k of these, (i_1,e_1),...,(i_k,e_k). For J in {1,...,k} let s^J be s with s_{i_j}, s_{i_j+1} replaced by s_{i_j}, s_{i_j}+e_j, s_{i_j+1}+e_j, s_{i_j+1} for every j in J. The inserted sites are open, not in s, and pairwise different because the supports are disjoint. So s^J is an open path with n+2|J| sites. An inserted site for j in J stands at a position <= i_j+2|J| <= n-1, so the path t^J formed by the first n sites of s^J contains all inserted sites; it contains no site s_{i_j}+e_j with j not in J. So J is determined by t^J, and N_n >= 2^k with k >= m/(32d^2) - 2. []

**3.2 Paths without shortcuts.**

**Lemma 3.2.** Let d >= 3. There is q_0 = q_0(d) > 0 such that for 0 < q <= q_0 and all large n, with probability at least 1-e^{-n} every open path with n sites and s_1 = 0 that is free of shortcuts has at least n/2 bumps.
*Proof.* Let s be a path with n sites, s_1 = 0, free of shortcuts, and b_i = s_{i+1}-s_i. Let 1 <= i < n and let e be a unit vector orthogonal to b_i. If s_i+e is in s, then s_i+e = s_{i-1}, that is e = -b_{i-1}; if s_{i+1}+e is in s, then e = b_{i+1}. (By freedom from shortcuts, a site of s next to s_i is s_{i-1} or s_{i+1}.) So at most two of the 2d-2 >= 4 unit vectors orthogonal to b_i are excluded, and we can choose e_i, depending only on s, such that s_i+e_i and s_{i+1}+e_i are not in s. Then (i,e_i) is a bump if and only if these two sites are open.
A site z not in s is s_i+e_i or s_{i+1}+e_i for at most 4d indices i, since it has at most 2d neighbours in s and each of them determines at most two such i. So if s is open and has fewer than n/2 bumps, then more than n/2-1 indices i have a closed site among s_i+e_i, s_{i+1}+e_i, and there are at least l = ceil((n/2-1)/(4d)) closed sites among the sites that are not in s and have a neighbour in s; there are at most 2dn such sites. For large n, l >= n/(9d), and
P( s is open and has fewer than n/2 bumps ) <= sum_{j >= l} binom(2dn, j) q^j <= sum_{j>=l} (2edn q/j)^j <= sum_{j >= l} (18 e d^2 q)^j <= 2 (18 e d^2 q)^{n/(9d)} if 18 e d^2 q <= 1/2.
There are at most (2d)^{n-1} paths s. So the probability of the exceptional event is at most 2 ((2d)^{9d} 18 e d^2 q)^{n/(9d)}, which is at most e^{-n} for large n if q <= q_0(d) := e^{-10d}(2d)^{-9d}/(18 e d^2). []

**3.3 Proof of (a).** Outside an event of probability <= e^{-n}, every open path with n sites from 0 that is free of shortcuts has at least n/2 bumps (Lemma 3.2), and then N_n >= 2^{n/(64 d^2) - 2} >= 2^{cn} for large n, with c = 1/(65 d^2) (Lemma 3.1).
*Remarks after (a).* If x in C(0) has D(x) >= n-1, then a shortest open path from 0 to x has D(x)+1 >= n sites, and it is free of shortcuts, since a shortcut would give a shorter open path; so its first n sites form an open path as in (a). If |x|_1 >= n-1 and x in C(0), then D(x) >= n-1. If C(0) is infinite, then it contains sites with arbitrarily large D(x), because every set {x : D(x) <= r} is finite. []

**3.4 Proof of (b).** Let N_n >= 1; then |C(0)| >= n. If there is no open path with n sites from 0 that is free of shortcuts, then C(0) is finite by the remarks after (a). So P(1 <= N_n < 2^{cn}) <= e^{-n} + P(n <= |C(0)| < infinity). The second probability is at most e^{-c n^{(d-1)/d}} for q small; this is standard, we give the proof.
Let C be a finite connected set with 0 in C, |C| >= n, let U be the infinite component of Z^d \ C and G the set of the sites of U that have a neighbour in C. If C = C(0), all sites of G are closed. The set C' = Z^d \ U is finite, contains C, and G is the set of all sites outside C' with a neighbour in C': if y in U has a neighbour x in C' \ C, then x and y are neighbours outside C, so they lie in the same component of Z^d \ C, which is impossible.
*Size.* For finite A in Z^d the number of pairs (x,y) of neighbours with x in A, y not in A is at least 2 sum_i |pi_i(A)| >= 2d (prod_i |pi_i(A)|)^{1/d} >= 2d |A|^{(d-1)/d} by the inequality of Loomis and Whitney, pi_i the projection along the i-th axis. Each y has at most 2d neighbours. So |G| >= |C'|^{(d-1)/d} >= n^{(d-1)/d}.
*Connectedness.* G is *-connected (connected with respect to the sup-norm distance 1): J.-D. Deuschel, A. Pisztora, Probab. Theory Related Fields 104 (1996), 467-482, Lemma 2.1; Á. Timár, Proc. Amer. Math. Soc. 141 (2013), 475-480.
*Position.* On the half-line {k e_1 : k >= 0} the first site that lies in U belongs to G; so G contains k e_1 for some k >= 1, and in the same way -k' e_1 for some k' >= 1. As G is *-connected and has b sites, k+k' <= b-1.
*Count.* The number of *-connected sets with b sites that contain a given site is at most (e 3^d)^b. So
P(n <= |C(0)| < infinity) <= sum_{b >= n^{(d-1)/d}} b (e 3^d)^b q^b <= e^{-n^{(d-1)/d}} for large n, if e 3^d q <= e^{-2}.
We decrease q_0(d) so that this holds. As c = 1/(65 d^2) < 1, the sum of the two bounds is at most e^{-c n^{(d-1)/d}} for large n. []

## 4. Proof of Corollary 2

Normalise the values of w_0 so that max = 1 and min = 0; this does not change the maximal paths. Let p_1 = P(w_0 = 1) >= 1-q_0, c_T = 1 - (second largest value) > 0. A site is open if w_x = 1. The maximal weight M_n of a path with n sites from 0 is n if and only if N_n >= 1, and then the maximal paths are the open paths. Let t = t_n = c_1 n^{(d-1)/d}/ln n with 0 < c_1 <= 1 chosen below.

*Near-saturated part.* Let E = {M_n > n-t, N^max_n <= 2^t}, E' = {1 <= N_n <= 2^t}. The proof of S8 (`targets/saw-maximal-paths/constructor_A.md`, Lemma S8, verified), applied with an n-dependent parameter as in the proof of B10 (`constructor_B.md` there, verified), gives
P(E) <= 2^t (en/k)^k p_1^{-k} P(E'), k = (t+1)/c_T.
(In E each maximal path has at most k sites with weight < 1. Raising them to 1 gives a configuration in E' in which the maximal paths are those old maximal paths that contain the raised sites. The preimages are counted by the path, at most 2^t choices, and the set of raised sites on it.)
Now k ln(en/k) = (1+o(1)) (c_1/(d c_T)) n^{(d-1)/d}, because ln(n/k) = (1/d) ln n + O(ln ln n); and t ln 2 + k ln(1/p_1) = o(n^{(d-1)/d}). For large n, t <= cn, so P(E') <= e^{-c n^{(d-1)/d}} by Theorem 1(b). Let c_1 = min(1, c d c_T/2). Then P(E) <= e^{-(c/3) n^{(d-1)/d}} for large n.

*Low maximum.* By S14' (`AUDIT.md` there, verified for every d >= 2 and every finite law), P(M_n <= n-m) <= (1-theta)^{m-1} for m >= 1, where theta = theta_d(p_1) is the percolation probability; we decrease q_0(d) so that theta > 0 for p_1 >= 1-q_0(d). With m = floor(t): P(M_n <= n-t) <= (1-theta)^{t-2}.
If N^max_n <= 2^t, then E occurs or M_n <= n-t. The sum of the two bounds is at most e^{-c_2 t} for large n, with c_2 > 0. Since t = c_1 n^{(d-1)/d}/ln n, the claim holds with c' = c_1 min(1, c_2). []

## 5. Why the planar proof of part 2 does not carry over

Part 2 (`targets/saw-maximal-paths-2/constructor_A_part2.md`) proves (Sat) in the plane for q small. Its first step: a path without bumps and free turns fills typical squares (Lemmas 3.1 and 3.3 there). A *free turn* of s is a turn y = s_i (0 < i < n, s_{i-1}, s_i, s_{i+1} not on a line) such that y* = s_{i-1}+s_{i+1}-s_i is open and not in s. "Involves o" in Lemma 3 means: o is one of the two sites s_i+e, s_{i+1}+e of a bump, or o = y*.

**5.1 Proof of Lemma 3.** Let A be the set of the unit vectors a with o+a in s, and for a in A let u = o+a. The site u is not an end of s, so it has two neighbours u+b, u+b' on s; b, b' are different from -a since o is not in s, so at least one of them is orthogonal to a. Let b be orthogonal to a with (u,u+b) a step of s. The unit vector -a is orthogonal to this step, u-a = o is open and not in s, so (as s has no bump that involves o) u+b-a = o+b is not both open and outside s; it is open (distance 1 from o), so o+b is in s, that is b in A. Write a -> b in this case.
Suppose that a -> b and b -> a. Then (o+a, o+a+b) and (o+b, o+b+a) are steps of s, so s passes o+a, o+a+b, o+b in this order or in the reverse order, and y = o+a+b is a turn with y* = (o+a)+(o+b)-(o+a+b) = o: a free turn that involves o, a contradiction.
So the relation -> on the finite set A has no loops and no cycles of length 2, and every a in A has at least one successor. Following successors we find a cycle a_1 -> a_2 -> ... -> a_k -> a_1 with k >= 3 different elements and a_{i+1} orthogonal to a_i. So |A| >= 3. If d = 2, consecutive elements are orthogonal, so the cycle is (e_1, ±e_2, -e_1, ∓e_2) up to rotation, and A contains all four unit vectors. []

**5.2 Example 4 (d = 3).** Let T >= 6, M >= 2, L = 3M >= 6 and let G be the graph (Z/T) x (Z/L) x (Z/L); balls of radius 2 in G look like balls in Z^3. The *tunnels* are the sites with x_2 = x_3 = 1 mod 3; they form the lines {(t, x_2, x_3) : t in Z/T}. `code_A/tunnel_example.py` constructs Hamiltonian cycles of G without the tunnels: in every layer {x_1 = t}, around each tunnel site v the four neighbours v+a have the cycle edges to v+2a and to v+a+ra (r = rotation by 90 degrees in the layer); the remaining sites are joined in pairs, and the layers are joined by steps in the direction e_1. The program checks all steps and all turns: when all sites are open, no step together with a unit vector orthogonal to it is a bump, and no turn is free. Verified for (T,L) = (6,6), (6,9), (9,12), (12,12). In a second family (same pattern in every layer, layers traversed in opposite directions; verified for (6,6), (6,12), (8,12)) moreover whenever the steps (v+a, v+a+ra) in two neighbouring layers t, t+1 both belong to the cycle, they are traversed in opposite directions; so the exchange that removes these two steps and adds the tunnel segment from v+a in layer t to v+a in layer t+1 and the step between the two sites v+a+ra always gives two cycles instead of one.
So the filling lemma of part 2 (a free open site without closed neighbours next to a crowded path has all its neighbours on the path) fails in d = 3; Lemma 3 is what remains of it, and in the checked examples whole free lines and a ninth of all sites are left. In part 2 filling is used only to know that the path has positive density in the typical boxes that it visits. Whether this weaker statement holds in d = 3 is open. If it does, the slack of paths as in Example 4 must still be turned into changes of the path by re-linking (free regions).
*Not shown:* that these paths have no flexible boxes of larger size; that a path in Z^3 with this pattern in a large box exists (one would join the strands outside the box).

**5.3 The scale of the slack (remark on the method, no claim).** In part 2 the loss of length ("slack") of a path in a box must be recognised if it exceeds a small multiple of lambda - lambda^h per site, and the lower bound for lambda - lambda^h proved there is h*0.8*q^{K_0^2} with h = 1/(8K_0^2) and K_0 growing at least like 1/q as q -> 0; so it is smaller than every power of q. A re-linking lemma for cubes with an open shell, such as (R_d) in `targets/saw-maximal-paths-2/constructor_A.md`, recognises slack only down to a multiple of 1/k per site in cubes of side k, because the shell takes a share ~1/k of the cube, and a cube of side k typically has an open shell only if q k^{d-1} is small. So (R_d) for cubes with an open shell is not enough for this method in d >= 3, even in cubes of the size where it can be applied; one needs a re-linking lemma for large domains whose boundary avoids the closed sites (cubes with dents), as Lemma 4.1 of part 2 in the plane.

## 6. Bearing on the question; what stays open
For d >= 3 and P(max) >= 1-q_0(d) the conjecture is reduced to the confined case: 0 in a finite open cluster C(0) with |C(0)| >= n in which every open path with n sites from 0 has a shortcut (in particular all sites have chemical distance < n-1 from 0). Corollary 2 is the analogue in d >= 3 of the verified planar result B10 (there with sqrt(n)/ln n). Open: (Sat) with an exponential rate for d >= 3 and every q in (0, 1-p_c); the re-linking lemma for d >= 3 (assigned to the other constructor) and its version for domains; the conjecture for d >= 3 when P(max) < p_c.

## 7. Literature
No new search for this file. The sweeps of 21 and 22 December 2026 (sheet N210 and `catalog/recheck/sweep2_F.md`, `sweep3_F.md`) found no work on the number of open self-avoiding paths of fixed length with an exponential lower-tail bound. The proof of (b) is the standard surface-order bound for large finite clusters. Theorem 1 and Corollary 2 for d >= 3: NEW AS FAR AS WE CAN TELL, but modest: they extend B1, B2, B10 of `targets/saw-maximal-paths/constructor_B.md` (d = 2, verified) by a simpler argument (union bound over paths without shortcuts). Lemma 3 and Example 4: NEW AS FAR AS WE CAN TELL.

## 8. Where to attack
1. Lemma 3.2: the event is bounded by the number of closed sites next to s (independence is not used); the count of 4d indices per site; the choice of e_i when the path turns at s_i and at s_{i+1}.
2. Lemma 3.1: the inserted sites lie among the first n sites of s^J.
3. 3.4: G is the whole outer boundary of C', so the isoperimetric inequality applies to C', not only to C.
4. Section 4: the imported S8 with an n-dependent parameter; k ln(en/k) against c n^{(d-1)/d}.
5. Lemma 3: the hypothesis that all sites at distance <= 2 from o are open is used only at distance 1.

## 9. Proposed text for the sheet (LaTeX, only if confirmed)
\begin{quote}
\textbf{Dimension $d\ge3$, top value with probability close to $1$.} For every $d\ge3$ there is $q_0(d)>0$ such that, if $\mathbb P(\omega_0=\max\Theta)\ge1-q_0(d)$, then with probability at least $1-e^{-c n^{(d-1)/d}/\ln n}$ there are at least $2^{c n^{(d-1)/d}/\ln n}$ maximal self-avoiding paths of $n$ sites. If $0$ is joined by sites of top value to distance $n$, there are at least $2^{cn}$ of them, except with probability $e^{-n}$. (Proof: a shortest path through sites of top value has no shortcuts, and for a small closed density all such paths have linearly many places where a detour of two sites can be inserted; the remaining event is a large finite open cluster.) The planar proof of the full conjecture for this range does not carry over directly: its filling lemma fails in $d=3$, since on periodic quotients of $\mathbb Z^3$ there are closed self-avoiding paths without free turns and without insertable detours that miss a ninth of all sites.
\end{quote}
