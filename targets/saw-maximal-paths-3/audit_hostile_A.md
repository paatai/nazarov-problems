Curated by Paata Ivanisvili

# Hostile audit A — target `saw-maximal-paths-3` (N210, every dimension, largest value below the percolation threshold)

22 December 2026, started 12:21 PT. **First version, 12:37 PT.**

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

*3.3, the predecessors.* If mu_j(x) = w, then i(x) = i(w), |x_i| = |w_i|-1 and |x_j| = |w_j|+1; so there is one such x if w_j != 0, and two (x_j = 1, -1) if w_j = 0. Their vector is u(w)-(1,...,1)-(unit vector j). In case (a) an index k with t_k = 0 is different from j, hence lev(x) = h-1; in case (b) u_j(x) = h-2 is the minimum. The two shares and (3.1) follow. If w_j = 0, then t_j(x) >= m/d-7, and the share is O(lambda^{-m/d}), because the index with t = 0 has x_k != 0 and so Psi >= 1. I derived the five bounds again; each is correct. In h = 2 the loads of level 1 are used with the ratio r(x) of the predecessor, not with the maximum of level 1; this is necessary and is done correctly.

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

## 4. The interface with PART 1

(To be completed in the final version.) Which properties of cubes are used in PART 1, Sections 3 and 4: that two boxes of one residue class are disjoint (balls: class modulo (2M+1)Z^d); that all neighbours of a site of Q° lie in Q (true for B_{M-1} in B_M); that a site lies in a bounded number of boxes (|B_M| balls). Nothing else. The hypothesis P(w_0 = max) < p_c^site(Z^d) is used once, for mu < 1 (Lemma 3.5 of PART 1, written for all d).

## 5. Required fixes (wording only)

F1 (Section 1), F2 (Sections 6 and 9, "Open"), F3 (Section 9). Details in the final version.
