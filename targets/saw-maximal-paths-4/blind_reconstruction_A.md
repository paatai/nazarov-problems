Curated by Paata Ivanisvili

# Blind reconstruction A: N210, (Sat) in d >= 3 (target `saw-maximal-paths-4`)

Level 1 (statements only). `blind_hints_A.md` was not opened. Started Tuesday 22 December 2026, 12:12 PT.

## 1. Verdict

| Statement | Verdict | Remark |
|---|---|---|
| 1(a) | **VALID** | complete proof, also for d = 2 |
| 1(b) | **VALID** | complete proof, also for d = 2 |
| 2 | **VALID, and much weaker than what is true** | the proof gives P( N^max_n < 2^{cn} ) <= 2 exp(-n^{(d-1)/d}) with c = c(d): exponentially many maximal paths, no logarithm, every d >= 2, every law with P(w_0 = max) >= 1-q_0(d). S8 and S14' are not needed (Theorem R) |
| 3 | **VALID** | only the neighbours of o have to be open; "three" is attained for d = 3; the case d = 2 is not empty |
| 4 | **VALID** | explicit cycles for all four sizes, checked by a separate program directly from the definitions |

Theorem R is my own strengthening. It was checked by nobody else.

**Disclosure.** (1) When I opened the statements file I also listed the target folder once, before I had read the rule that forbids it. I saw file names only, and opened no other file. (2) In `AUDIT.md` of `saw-maximal-paths` I looked for the statements S8 and S14'. The search also showed me one line on the case d = 2 that says how a bound with n^{1/2}/ln n was obtained there (S8 with a parameter depending on n, and S14(a)). The proof below is different and uses neither.

## 2. Notation and two standard facts

d >= 2. q = P(a site is not open). Two sites are *-adjacent if their l^infinity-distance is 1. For a finite connected set C in Z^d let U be the unbounded component of Z^d \ C. The *outer boundary* bC is the set of the sites of U that have a neighbour in C. Fact 1: bC is *-connected. Fact 2 (Loomis-Whitney): |K|^{d-1} <= prod_i |pi_i(K)| for finite K in Z^d, pi_i the projection along e_i.
For a path s let D(s) be the set of the sites that are not in s and have a neighbour in s; so |D(s)| <= 2dn if s has n sites. Put eps = 1/(16d) and k_n = floor( n/(40d+15) ); for large n k_n >= n/(50d).

## 3. Three lemmas

**Lemma 1 (free moves).** Let s be a path without shortcuts, 1 < i < n, v = s_{i+1}-s_i. Then at least one of the following holds:
(D) there is a unit vector e orthogonal to v with s_i+e and s_{i+1}+e not in s;
(F) s_{i-1}, s_i, s_{i+1} are not on a line, and s_{i-1}+s_{i+1}-s_i is not in s.
For d >= 3 (D) always holds.
*Proof.* Let e be orthogonal to v. If s_i+e is in s, then, since s has no shortcuts, it is s_{i-1} or s_{i+1}, and so it is s_{i-1}. If s_{i+1}+e is in s, it is s_{i+2}. So at most two of the 2(d-1) vectors e are excluded in (D), namely a = s_{i-1}-s_i and b = s_{i+2}-s_{i+1}. For d >= 3 one of at least four vectors is left. Let d = 2 and let (D) fail. Then {a,b} = {e,-e}, so a is orthogonal to v and b = -a. The site s_{i-1}+s_{i+1}-s_i = s_{i+1}+a is adjacent to s_{i+1}; if it were in s, it would be s_i or s_{i+2} = s_{i+1}-a, which is false. So (F) holds. QED

**Lemma 2 (many paths).** Let n be large. Let O be a set of sites ("allowed" sites), and let s be a path without shortcuts with n sites, s_1 = 0, all of them in O, such that at most eps n sites of D(s) are not in O. Then there are at least 2^{k_n} paths with n sites from 0 with all sites in O.
*Proof.* For i in I = {2,...,floor(n/2)} choose a move by Lemma 1, and let R_i be its set of new sites: R_i = {s_i+e, s_{i+1}+e} for (D), R_i = {s_{i-1}+s_{i+1}-s_i} for (F). R_i lies in D(s), and every y in R_i is adjacent to s_i or to s_{i+1}. A site y has at most 2d neighbours s_j. So y belongs to at most 4d of the sets R_i. Hence at least floor(n/2)-1-4d eps n >= n/5 indices i in I are *good*: R_i is contained in O.
Call i, j in conflict if |i-j| = 1 or R_i meets R_j. Every i is in conflict with at most 8d+2 others. So there is a set J of k_n good indices without conflicts, k_n = floor(n/(5(8d+3))).
For B in J let s^B be the path s with all moves i in B carried out: for (D) insert s_i+e, s_{i+1}+e between s_i and s_{i+1}; for (F) replace s_i by s_{i-1}+s_{i+1}-s_i. As the indices in B have mutual distance at least 2, the moves do not disturb each other, and s^B is a nearest neighbour path. Its sites are distinct, because the sets R_i are disjoint from s and from each other. They are in O. s^B has at least n sites. Let t^B be the path of its first n sites.
The map B -> t^B is injective: let B, B' be different and i the smallest element of the symmetric difference, say i in B. The two paths agree up to s_{i-1} in case (F) and up to s_i in case (D); the next sites are different. They have a position of at most i+1+2k_n <= n/2+1+n/4 < n, so they belong to t^B and t^{B'}. QED

**Lemma 3 (two unlikely events).** There is q_0 = q_0(d) > 0 such that for q <= q_0, n >= 1 and k >= 1:
(a) P( F_n ) <= e^{-n}, F_n = { there is a path s with n sites and s_1 = 0 such that more than eps n sites of D(s) are not open };
(b) P( S_k ) <= e^{-k}, S_k = { there is a finite connected set C containing 0 such that |bC| >= k and no site of bC is open }.
*Proof.* (a) There are at most (2d)^n paths. For each of them D(s) has at most 2^{2dn} subsets, and a given subset with more than eps n sites contains no open site with probability at most q^{eps n}. So P(F_n) <= (2d 4^d q^{eps})^n <= e^{-n} if q <= (2d 4^d e)^{-16d}.
(b) Let l = |bC| >= k. Let j >= 0 be the largest number with je_1 not in U. Then (j+1)e_1 is in U. The site je_1 is adjacent to it and not in U, so it is in C, and (j+1)e_1 is in bC. In the same way -(j'+1)e_1 is in bC for some j' >= 0. By Fact 1 the l^infinity-distance of two sites of bC is at most l-1. So j+1 <= l. Hence bC is a *-connected set of l sites that contains one of the sites e_1,...,le_1. There are at most l 9^{dl} such sets (walk around a spanning tree). So P(S_k) <= sum_{l>=k} l 9^{dl} q^l <= sum_{l>=k} (2 9^d q)^l <= e^{-k} if 2 9^d q <= 1/(2e). QED

**Isoperimetry.** (3.1) If C is finite and connected with |C| >= n, then |bC| >= n^{(d-1)/d}. Indeed, let K = Z^d \ U, a finite set that contains C. For every point of pi_i(K) the line over it contains a last point y of K in the direction e_i; y+e_i is in U and y is not, so y is in C and y+e_i in bC. Different lines give different points. So |bC| >= |pi_i(K)| for all i, and |K|^{d-1} <= |bC|^d by Fact 2.

## 4. Statement 1

(a) If there is an open path with n sites from 0 without shortcuts and F_n does not occur, then Lemma 2 with O = {open sites} gives N_n >= 2^{k_n} >= 2^{n/(50d)}. So the probability in (a) is at most P(F_n) <= e^{-n} for c = 1/(50d) and large n.

(b) Let N_n >= 1. Then the open cluster C(0) contains at least n sites. If it is finite, then no site of bC(0) is open, and |bC(0)| >= n^{(d-1)/d} by (3.1). By Lemma 3(b) this has probability at most exp(-n^{(d-1)/d}). If C(0) is infinite, then it contains a site at graph distance n-1 from 0 (C(0) is a locally finite connected graph), and a shortest path in C(0) to this site is an open path with n sites. It has no shortcuts: if |s_i-s_j|_1 = 1 and j > i+1, then the step from s_i to s_j would give a shorter path. So (a) applies. Together P( 1 <= N_n < 2^{n/(50d)} ) <= exp(-n^{(d-1)/d}) + e^{-n} <= 2 exp(-n^{(d-1)/d}), which is at most exp(-c n^{(d-1)/d}) for c = 1/(50d) and large n. QED
Here d >= 3 is not needed; for d >= 3 only the moves (D) are used.

## 5. Statement 2, in a stronger form

**Theorem R.** For every d >= 2 there is q_0 > 0 such that for every law of w_0 whose largest value M satisfies P(w_0 = M) >= 1-q_0, and for all n >= n_0(d),
  P( N^max_n < 2^{n/(50d)} ) <= 2 exp( -n^{(d-1)/d} ).
Statement 2 follows, since 2^{c' n^{(d-1)/d}/ln n} is smaller than 2^{n/(50d)} and the bound is smaller. (Statement 1(b) is also a special case: if N_n >= 1, then N^max_n = N_n.)

*Proof.* Call x open if w_x = M. For a path s let def(s) = sum_{x in s}(M-w_x) >= 0. The maximal paths are those with the smallest def. Let pi be a maximal path and A the set of its sites that are not open. Let O = {open sites} u A.
*Every path sigma with n sites from 0 in O is maximal.* The sites of sigma that are not open belong to A. So def(sigma) = sum_{x in sigma n A}(M-w_x) <= sum_{x in A}(M-w_x) = def(pi), which is minimal.
Let C' be the connected component of 0 in O. It contains pi, so |C'| >= n.
*Case 1: C' is finite.* The sites of bC' are not in O, so they are not open. By (3.1) S_k occurs with k = ceil(n^{(d-1)/d}). By Lemma 3(b) the probability is at most exp(-n^{(d-1)/d}).
*Case 2: C' is infinite.* As in Section 4 there is a path sigma without shortcuts with n sites from 0 in O. If F_n does not occur, then at most eps n sites of D(sigma) are not open, so at most eps n of them are not in O. By Lemma 2 there are at least 2^{k_n} paths with n sites from 0 in O, and all of them are maximal. So N^max_n >= 2^{n/(50d)}. The probability of F_n is at most e^{-n}. QED

*Comments.* (1) The set A depends on the configuration, but no union bound over A is needed: the bad events S_k and F_n are events for the original configuration, and opening the sites of A can only destroy them. This is where a logarithm would come in if one sums over the positions of the sites of A. (2) No bound for the number of non-open sites of a maximal path is used. (3) What is missing for the full conjecture of N210 (probability e^{-delta n}) in this regime is only Case 1 with a boundary of size between n^{(d-1)/d} and delta n, when all sites of C' have graph distance less than n-1 from 0: a maximal path that has to wind in a finite region. Statements 3 and 4 concern the local structure of such paths.

## 6. Statement 3

We may assume o = 0. *(6.1)* Let v be a neighbour of o in s. As v is not an end point of s, it has two different path neighbours v+f, v+g. None of them is o. So f, g are in the set {v} u {unit vectors orthogonal to v}. *If f is orthogonal to v, then f is in s.* Indeed the edge between v and v+f and the vector e = -v give the sites v+e = o and v+f+e = f. Both are open, and o is not in s; so f is in s by (i).
*(6.2)* If u, f are orthogonal unit vectors, then u+f is not a path neighbour of both u and f, by (ii), since u+f-(u+f) = o.
*At least three.* Let u be a neighbour of o in s. If both path neighbours of u are of the form u+f, u+g with f, g orthogonal to u, then u, f, g are three neighbours of o in s. Otherwise the path neighbours are 2u and u+f with f orthogonal to u, and f is in s by (6.1). At least one path neighbour of f has the form f+h with h orthogonal to f. By (6.2) h is not u. By (6.1) h is in s. So u, f, h are three neighbours of o in s.
*d = 2: all four.* In both cases there is a unit vector f orthogonal to u such that u+f is a path neighbour of u and f is in s. By (6.2) u+f is not a path neighbour of f. So the path neighbours of f are 2f and f-u, and -u is in s by (6.1). We repeat the argument with (f,-u) in place of (u,f): -u-f is a path neighbour of -u, and -f is in s. QED

Only the sites o and its neighbours have to be open. *Sharpness.* For d = 3 random dense paths give many examples with exactly three neighbours (code). For d = 2 the hypotheses are satisfied, for instance, by o = (0,0) and the spiral (2,0),(1,0),(1,1),(1,2),(0,2),(0,1),(-1,1),(-2,1),(-2,0),(-1,0),(-1,-1),(-1,-2),(0,-2),(0,-1),(1,-1); there are no examples with n <= 13.

## 7. Statement 4

`code_blind_A/cycles.txt` contains one cycle for each of the four sizes, as a word in the letters t,T,x,X,y,Y (steps +1, -1 in the three coordinates) that starts at (0,0,0). `verify_cycles.py` reads the words and checks directly: the word closes; no site is repeated; the unvisited sites are exactly those with x_2 = x_3 = 1 mod 3; for every edge and every unit vector orthogonal to it the two shifted sites are not both unvisited; at every turn the fourth corner is visited. Result: all conditions hold; the cycles have 192, 432, 1152 and 1536 sites.

*How they were found.* The conditions force the following. Let a site be of type A if it has an unvisited neighbour, and of type D if it is diagonal to an unvisited line in the plane x_1 = const. (All visited sites are of one of these types.) The first condition forbids exactly the edges in the direction x_1 at the sites A. The second one forbids exactly the turn at a site D between its two neighbours of type A. So every D has at most one cycle edge to an A. In every plane there are as many A as D; an A has three possible neighbours, two D and one A, so it has at least one edge to a D. By counting, every A has exactly one edge to a D and one to the neighbouring A, and every D has one edge to an A and one to a D. Around every unvisited line the eight sites A, D, A, D, ... are therefore matched clockwise or counterclockwise. Conversely every choice of these orientations and every perfect matching of the sites D by edges between them gives a union of cycles with all local properties. A search joins them to one cycle by flips of plaquettes. (Every unvisited site has four visited neighbours, in agreement with Statement 3.)

## 8. Checks by computer (evidence only)

`check_statements.py`: Statement 3 on all paths with n <= 13 in Z^2 (no instance), on the spiral above (four neighbours), and on dense paths in small boxes of Z^3 (1205 instances with 3, 4, 5 or 6 neighbours, never fewer). Lemmas 1 and 2 on 600 random paths without shortcuts with 40 sites (every interior index has a free move; all subsets of up to 8 moves give different paths). The key step of Theorem R on 180 maximal paths with three weights: all paths in O are maximal.

## 9. Literature (searched only after the proofs were written, 12:33 PT)

*Closest results.* H. Duminil-Copin, H. Kesten, F. Nazarov, Y. Peres, V. Sidoravicius, On the number of maximal paths in directed last-passage percolation, Ann. Probab. 48 (2020), arXiv:1801.05777: the directed case, for all laws with finitely many values, with probability of failure e^{-delta n}; the non-directed case is only announced as likely. S. Nakajima, arXiv:1709.03647: exponentially many optimal paths in first passage percolation (almost surely, end points fixed), under a hypothesis that excludes the supercritical regime. H. Lacoin, arXiv:1203.6051 and arXiv:1212.4641: the almost sure growth rate of the number of open self-avoiding paths on the infinite cluster, with strict inequality between the quenched and the annealed rate; no estimate for the probability that this number is small. I found no statement that contains Statements 1-4 or Theorem R. *Verdict: new as far as I can tell*; the tools (contour counting, Loomis-Whitney, local moves) are standard, and the argument is short.
No search result showed text from a copy of this repository.

## 10. Proposed change

Replace Statement 2 by Theorem R (every d >= 2; exponentially many maximal paths; failure probability 2 exp(-n^{(d-1)/d}); no logarithm; constants depend only on d; the law need not have finitely many values). Since Theorem R goes beyond the text that I was asked to reconstruct, its proof (Lemmas 1-3 and Section 5) should be checked by somebody else before it is used.
It does not settle the conjecture on the sheet, which asks for a failure probability e^{-delta n} and for all laws with finitely many values.
