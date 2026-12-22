Curated by Paata Ivanisvili

# Hostile audit A — target `saw-maximal-paths-3` (N210, every dimension, largest value below the percolation threshold)

22 December 2026, started 12:21 PT, first version 12:37 PT. **Final version, 12:43 PT.**

Object: `constructor_A.md`, md5 47b24ea5a558925e629a5688e8b11be0 (12:23 PT, frozen by `MAIN_READY.txt`). I began with the version 764865cd9200bd93c584358191452e40; I read both completely. They differ in the times and in the paragraph on tests in Section 8; the statements and proofs are the same. The task names `blind_statements_A.md` as the list of statements, so I read that file; I did not open `blind_hints_A.md`, `SKETCH.md`, any reconstruction or the programs in `code_A/` (I saw their output files).

## 1. Verdicts

| Statement | Verdict |
|---|---|
| **Lemma 3** (staircases; S1) | **VALID** |
| **Lemma 2** (re-linking in an l1-ball; S2) | **VALID** |
| **Theorem 1** (S3): P(N_n <= 2^{delta n}) <= e^{-delta n} for every d >= 2 and P(w_0 = max) < p_c^site(Z^d) | **VALID**, with the definition of T as in F1 |
| **Theorem 1'** (S4): every maximal path is flexible in delta n disjoint balls | **VALID**, with F1 |

No gap found. All fixes concern wording (Section 5). **N210 stays partial:** open are, for d >= 3, the laws with p_c^site(Z^d) <= P(w_0 = max) < 1, and in the plane the case P(w_0 = max) = p_c^site(Z^2).

## 2. Lemma 3

*3.1, 3.2.* u_k >= 0 because i(x) is the smallest index of a maximal |x_k|. lev(x) >= 1 is equivalent to i(phi(x)) = i(x), so phi is a bijection from {lev >= 1} onto L_{m-1} with the inverse o. A move mu_k keeps i(x), raises u_k by 2 and the other u_l by 1; phi(mu_k(x)) = x - sg(x_k)e_k is a neighbour of both sites. On a chain |x_i| grows, so the sites are distinct; the sites y_j = phi(x_j), j >= 1, are distinct because lev(x_j) >= 1. All correct, for all signs and for zero coordinates.

*3.3, the predecessors.* If mu_j(x) = w, then i(x) = i(w), |x_i| = |w_i|-1 and |x_j| = |w_j|+1; so there is one such x if w_j != 0, and two (x_j = 1, -1) if w_j = 0. Their vector is u(w)-(1,...,1)-(unit vector j). In case (a) an index k with t_k = 0 is different from j, hence lev(x) = h-1; in case (b) u_j(x) = h-2 is the minimum. The two shares and (3.1) follow. If w_j = 0, then t_j(x) >= m/d-7, and the share is O(lambda^{-m/d}), because the index with t = 0 has x_k != 0 and so Psi >= 1. I derived the five bounds again; each is correct. In h = 2 the loads of level 1 are used with the ratio r(x) of the predecessor; this is correct. (The bound 1-1/(2n) of level 1 would do as well, as in h = 4: lambda(lambda+r)(1-1/(2n)) <= 1+r.)

*From loads to chains.* No arc enters a source, the levels grow along arcs, sinks send nothing. The flow divided by 1+eps is admissible for vertex capacities 1 and has the value |D_m|/(1+eps) > |D_m|-1; by integrality there are |D_m| disjoint paths from sources to sinks, each with at least two arcs. Correct.

*The case d = 2.* n = 1, one index k; the levels are 0, 2, 4, the loads are 1. In each quadrant there is exactly one staircase, with three sites of L_m. *d = 3:* n = 2; the largest loads are 1/2, 1, 0.752, 0.762, 0.752 for h = 1,...,5.

*m_0.* The proof gives a very large m_0. Own computation: with all signs and zero coordinates the full family exists for m >= 6 (d = 2), m >= 11 (d = 3), m >= 17 (d = 4), m >= 23 (d = 5) in the tested ranges, and not for the next smaller m. So a condition m >= m_0 is needed, and the lemma is not a statement about small balls.

## 3. Lemma 2

*Strands.* s starts outside Q, so every strand is entered through a site of L_M. L_M has no edges (parity), so a strand that does not reach B_{M-1} has one site. A relevant strand that is left has different first and last sites, both on L_M. A relevant strand may visit L_M many times in between; these sites are removed and are never used again, because a layer step uses only live sites of L_m. A kept strand can contain the last site of s (Case E). If s ends in a relevant strand, also on L_M, this is Case I.
*Number of sites and weight.* Lemma 2 does not preserve them, and it does not claim this. It is not needed: the re-linked path s* is only a competitor for the functional Phi^h, whose supremum is over paths of all lengths. The number of sites and the weight must be preserved exactly only for the alternative path in the definition of "flexible"; there one 5 x 5 block is reflected, which preserves both.
*4.1.* Correct. In d = 2 the set H_m is a ring of width two; two neighbouring columns can be removed because they are neighbours. In d >= 3 one of the two rays avoids the removed points.
*4.3.* If all sites of a staircase are live, (V) gives a valid pair among (x_0,x_1), (x_1,x_2); one y is used by the link and each other x_i gets its own y. With a gap no link is needed. A site phi(x) with lev(x) >= 6 can be used only by x itself (if phi(x') = phi(x) with lev(x') = 0, then |x'_{i'}| would be at most |x_i|-5; impossible).
*4.4.* Columns form a matching in H, so a spanning tree that contains them exists. T_v has at most 2(4d-2)+1 marked vertices. In a connected set with three marked vertices one of them sees two others. Each round makes a link or deletes a used site, and there are at most 3q_1 used sites; hence q >= (N_c-2)/(3(8d-3)) and (4.1). Correct also for an odd number of live ends and for N_0 = 3.
*4.5.* The two rays start at sites of L_{m_1} that are not live; that these sites may be occupied does no harm, since the inner component uses only levels <= m_1-1. No other end can reach a ray, because phi of a site with lev >= 6 is used only from this site. J_1 and J_2 are disjoint in both cases a >= 0 and a < 0. After a link the lower part of the ray is dead and is removed from H; 4.1 covers this.
*4.6.* In Case E the number of components is half the number of live ends. The formal edge prevents a link that would close the path too early. At the end there is one cycle through the formal edge. In Case I the component of the first site has one live end, and the path ends with r. A does not depend on r. |A| <= C_1M^{d-1}log M. Correct.

## 4. The interface with PART 1 (Sections 3 and 4 there) and Section 5

*Which properties of the boxes are used.* (a) Two boxes of one residue class are disjoint: two different centres in v+(2M+1)Z^d have l1-distance >= 2M+1. Correct. (b) If s_i lies in Q°, then s_{i-1}, s_{i+1} lie in Q: true for B_{M-1} in B_M. With (a) this is all that Lemma 3.2 of PART 1 needs. (c) A site lies in |B_M| balls, and W_s-hX(s) depends on the at most |B_{2M}|n sites at distance <= 2M from s; with h <= 1/|B_M| one weight changes it by at most 2. So the concentration step (Lemma 4.1) holds. (d) X(s) <= |B_M||s| (integrability in Lemma 4.2). Cubes are used nowhere else in these sections; they are written for all d.

*"Every maximal path meets many good balls."* The proof does not count good balls along a maximal path. It proves EX(s^h) >= c_1n for one maximiser s^h of the penalised functional over paths of all lengths, and Lemmas 4.1 and 4.2 of PART 1 turn this into the statement on all maximal paths with n sites. I checked this again for balls. Disjoint balls appear only at the end, by the pigeonhole principle over (2M+1)^d classes.

*Percolation.* P(w_0 = max) < p_c^site(Z^d) is used once, for mu < 1 (Lemma 3.5 of PART 1: exponential decay of the open cluster and the van den Berg-Kesten inequality, any d >= 2). Everything later uses only 0 < mu < 1. Percolation of the sites with smaller weights plays no role.

*5.1, 5.2.* A ball that does not meet Q sees the same blocks: steps of s with an end outside Q are kept and no new one arises, since all links lie in Q. In (b) both last sites lie in Q. So X changes at most through the |B_{2M}| <= (4M+1)^d balls that meet Q. The path H exists as described (checked for d = 2, 3, 4, Section 6), and H cap N_j is as claimed.

*Lemmas 4, 5, 6.* Lemma 4: both signs of |s*|-|s| = g+e-z give lambda_0(g+z) <= omega_M+1; the N_j are disjoint, so one of them is undamaged and does not contain the last site; only two steps of s can leave B_j, so there is one block through all 25 sites, and its mirror image is a different path with the same ends. Lemma 5: (1-mu)kappa_d(1-1/4-1/8) >= (1-mu)kappa_d/2; a path that does not visit Q° does not gain, because eta = 0 on the sphere. Lemma 6: the sphere costs |L_M||s| <= beta|B_M||s|/4, and beta+mu <= 1 since kappa_d <= 1. All correct.

*Order of the constants.* mu, then beta and eps (they depend on mu and d), then M, then h, then c_1. kappa_d and c_d do not depend on M. The number omega_M/M^d tends to 0. The two repairs of the audit of PART 1 for d >= 3 (constants that depend on |H|/|Q|, position of e^1, e^2) are built in here.

*Resampling.* The weights in one ball are replaced at the same time; w on Q and w outside Q are independent; the origin costs |B_M| balls. Nothing is needed about the new maximiser except Lemma 5. Correct.

## 5. Fixes

Required (wording; no proof changes):

- **F1 (Section 1; S3 in the statements).** T must be the set of the values that w_0 takes with positive probability. With "a finite set T that contains the values" the hypothesis P(w_0 = max T) < p_c^site can be empty (T = {0,1,2}, P(w_0 = 2) = 0, P(w_0 = 1) > p_c^site), and the claim would then include laws that are open. Replace "with values in a finite set T" by "; T = the finite set of the values that w_0 takes with positive probability". (This is erratum R2 of PART 1.)
- **F2 (Section 6, item 2, and the last line of Section 9).** The list of open cases is outdated: part 3 of the earlier target settles all planar laws with P(w_0 = max) != p_c^site(Z^2). Write: "Open: for d >= 3 the laws with p_c^site(Z^d) <= P(w_0 = max) < 1; for d = 2 only P(w_0 = max) = p_c^site(Z^2)."
- **F3 (Section 9).** (i) Define "can be changed" as on the sheet. (ii) "re-linked inside {M-C log M <= |x|_1 <= M}" is not exact: O(M) sites on two rays (or on the axis) are used as well. (iii) Not "the largest coordinate" but "the largest absolute value of a coordinate". The text in `code_audit_A/N210_text.tex` has these changes.

Optional: O1. Lemma 3 (ii): write 1 <= lev(x') <= 5. O2. Section 5: say that s* and s may have different numbers of sites, and that only the reflected block has to keep the number of sites and the weight. O3. Credit Kesten's pattern theorem (J. Math. Phys. 4 (1963), no. 7, 960-969) as the model without weights for Theorem 1'.

## 6. Own tests (`code_audit_A/`, own programs; evidence only)

| Program | Result |
|---|---|
| `staircase_check.cpp`, loads | the flow of 3.3 for all difference vectors with entries <= 60 (d = 2, 3, 4), 24 (d = 5), 14 (d = 6): every bound for h = 1,...,5 holds; largest loads for d = 3: 0.500, 1, 0.752, 0.762, 0.752 |
| `staircase_check.cpp`, chains | Lemma 3 checked from its statement (all signs, zero coordinates): d = 2, 6 <= m <= 80; d = 3, 11 <= m <= 45; d = 4, 17 <= m <= 34; d = 5, 23 <= m <= 26: holds. For m = 5, 10, 16, 22 a full family does not exist |
| `relink_audit.cpp`, real paths | random dense self-avoiding paths (Hamiltonian paths of a box after many random end moves, also stretched by the factor 2; random first and last site): 800 paths for d = 2 (M = 40, 60), 160 for d = 3 (M = 44, 48; up to about 3400 live ends): 0 failures. One-site strands, strands that visit L_M again between their ends, and last sites outside Q, in a one-site strand and in a relevant strand all occur often |
| `relink_audit.cpp`, abstract patterns | arbitrary partners (random, neighbouring, the two first sites of a staircase), all or few sites of L_M live: 800 patterns for d = 2, 140 for d = 3 (all 10002 sites of L_50 live), 6 for d = 4 (M = 42): 0 failures |
| two mutations of the program | links without regard to partners, and no staircases: the checks fail at once, as they should |
| `gadget_ball.py` | the path H of 5.2 and the sets N_j: d = 2 (106 values of N), d = 3 (44), d = 4 (6): all claims hold; it needs N >= 24 |
| `small_n3.cpp` | Z^3, P(w = 1) = 0.2: the mean of log_2 N_n grows from 2.3 (n = 4) to 4.3 (n = 12); such small n say little |

In the re-linking tests the result is compared only with the statement of Lemma 2: first and last site, sites and steps outside Q, intersection with D, end of the path, independence of A from r. In every double layer the program also checks the counts of 4.4 and (4.1).

## 7. Novelty

Searches on 22 December 2026, 12:34-12:36 PT: arXiv (self-avoiding with last-passage percolation, maximal paths, random environment; greedy lattice paths and animals; number of geodesics and of optimal paths; pattern theorems; undirected last-passage percolation), Crossref; the number of works citing the source is six, as before (the list itself could not be loaded again). No paper treats the number of maximal self-avoiding paths of fixed length. Closest: greedy lattice paths (Chang-Zheng, arXiv:2202.07558, and others: growth of the maximum); patterns and numbers of geodesics in first-passage percolation (Nakajima; Jacquet), where parts of a geodesic outside a box need not be re-linked; pattern theorems without weights (Kesten 1963; most recently G. Grimmett, arXiv:2611.00816, 31 October 2026).
**Verdict: Theorems 1, 1' and Lemmas 2, 3 are NEW AS FAR AS I CAN TELL.** The frame (price for the length, penalised maximum, one resampled box) is that of PART 1. The new step is the re-linking lemma: the l1-ball in place of the cube, the staircases, the links along a spanning tree, the inner component. It is short, complete, and not a transfer of the planar proof.

## 8. What the sheet can say

Status stays "partial". The accepted text is in `code_audit_A/N210_text.tex` (blocks: head, answer, Theorem 3, Theorem 5, main ideas, open, credit, one reference); it was compiled in a copy of the sheet without warnings. Theorem 3 of the sheet (conditional on (R_d)) is replaced by an unconditional theorem, and (R_d) can be removed: for cubes it remains undecided, but it is not needed. In short:

> *Let d >= 2 and P(w_0 = max) < p_c^site(Z^d). Then there are delta > 0, n_0, M such that for n >= n_0, except on an event of probability at most e^{-delta n}, every maximal self-avoiding path with n sites can be changed in at least delta n pairwise disjoint l1-balls of radius M, and there are more than 2^{delta n} maximal paths.*

The remark "two complete proofs each" on the sheet may be extended to Theorems 3 and 5 only after the blind reconstruction.

## 9. Remark (own; not needed for the claims)

The remark S1 of the audit of PART 1 holds in every dimension: outside the exceptional event every s in SAW_n with W_s >= M_n-cn is flexible in at least delta n disjoint balls, so every value >= M_n-cn that is attained is attained by at least 2^{delta n} paths. The proof is the same (Lemma 4.1 of PART 1 with a margin).

## 10. Files

I wrote only this report and `code_audit_A/`. No git command that writes. Third-party papers only in /tmp.

| File | md5 |
|---|---|
| `code_audit_A/N210_text.tex` | 539aaf6b4bf8c4903fbf2b84cd34b9dd |
| `code_audit_A/gadget_ball.py` | 75fcd5656228a2f149b2148de46c60e6 |
| `code_audit_A/gadget_ball.txt` | a4cf7b679625ef66ac45cec0a93c47b5 |
| `code_audit_A/relink_audit.cpp` | 5ade5235b46fef17de518b109826e993 |
| `code_audit_A/relink_audit.txt` | 814c7e2fc1f53f715e205817880bf563 |
| `code_audit_A/small_n3.cpp` | eff004d071d2383cf29b36a155b2b7d6 |
| `code_audit_A/small_n3.txt` | 7108b049c5ab9731663d6cdaa09e78fb |
| `code_audit_A/staircase_check.cpp` | ad6487b255c83daed32902d2057cf26f |
| `code_audit_A/staircase_check.txt` | 70fa3b9e1278167eb98d772bf69cc0db |
