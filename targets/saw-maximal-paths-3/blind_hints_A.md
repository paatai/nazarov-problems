Curated by Paata Ivanisvili

# Hints (level 2) for saw-maximal-paths-3 (N210), 22 December 2026
Main ideas and order of the lemmas, no proofs. Open only after a level-1 attempt.

H1 (S1). Call x in L_m deficient if i(phi(x)) != i(x); the other sites of L_m correspond one to one to L_{m-1} under phi. From a deficient site move by x -> x+sg(x_i)e_i-sg(x_k)e_k, i = i(x), k != i, x_k != 0; every move increases
lev(x) = min_{k != i}(|x_i|-|x_k|-1{k<i}) by 1 or 2. One needs vertex-disjoint chains of at least two moves from all deficient sites.

H2 (S1). Max-flow with integral vertex capacities: it is enough to find a real flow from the deficient sites (level 0) to the levels 4 and 5 with all vertex loads <= 1+eps, eps times the number of deficient sites < 1. Choose the shares of the moves proportional to a function psi of |x_i|-|x_k|-1{k<i}-lev(x) that is
constant on {0,1} and then decays geometrically with a ratio close to 1. The loads can be computed level by level; the errors (coordinates equal to 0) are exponentially small in m.

H3 (S2). Remove from every visit of s to B_M that reaches B_{M-1} everything except its first and last site. The remaining parts have "live" ends on L_M. Two live ends are partners if they belong to the same component; join the first and the last site of s formally. Only links between non-partners are allowed.

H4 (S2). One layer step: every live end moves from L_m to its own site of L_{m-1}. On a path of S1 with all x_j live, one of the first two pairs may be linked; if some x_j is not live, no link is needed.

H5 (S2). After two layer steps consider a spanning tree of the graph on two consecutive layers, with the live ends as marked vertices. Cut off subtrees that contain at least three and at most C_d marked vertices; each contains an admissible link. So the number of live ends decreases by a fixed factor, and O(log M) layers suffice.

H6 (S2). The inserted path r is treated as one more component. When there are few live ends, choose two neighbouring free rays parallel to e_1; its two ends retreat along these rays while the other live ends advance. At the end two live ends of one component remain; close the cycle and delete the formal edge.

H7 (S3, S4). Scheme of the earlier target: Lagrange function for the length, penalty h times the number of balls in which the path is flexible, one resampled ball. In the ball put 1 on a path H in D through c M^d pairwise disjoint 5 x 5 blocks and 0 elsewhere; compare a maximiser s with s^H from S2; o(M^d) sites are wasted, so one block is crossed cleanly
and can be reflected.
