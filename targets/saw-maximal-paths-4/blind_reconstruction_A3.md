Curated by Paata Ivanisvili

# Blind reconstruction A3: `saw-maximal-paths-4`, problem N210, Statements 1 and 2 (every dimension, above the percolation threshold)

## 1. Verdicts (first version)

| Statement | Verdict | Level |
|---|---|---|
| **Statement 2** (P(N_n ≤ 2^{δn}) ≤ e^{−δn} for all finite laws with p_c < P(max) < 1) | **VALID, given Statement 1**: complete proof of the implication (Section 3) | 1 |
| **Statement 1** ((Pl) for every d ≥ 2 and p_c < p < 1) | **NOT RECONSTRUCTED at level 1.** Partial: it holds for every d ≥ 2 and p ≥ 1 − q_0(d) (`constructor_A2.md`), and for d ≥ d_0 and p_c < p ≤ c_1 log d/d (Section 4) | 1 (partial) |

Statements file: `blind_statements_A3.md`, md5 39344b6f9c7ff0f559a57c3dac4a0e61, opened 22 December 2026, 14:57 PT.
**Level 1 until 15:47 PT.** Read: the statements file, the rules, `constructor_A2.md` (completely); from earlier tasks I know the sheet N210, part 4 and part 5 of `saw-maximal-paths-2` and my own reports on them. No hints, constructor A3, co-author, reader, note or audit files were opened. At 15:25 PT I had no complete route for Statement 1; the hints file is opened after this first version (15:50 PT), and everything from then on is level 2 and marked as such.

## 2. Notation

As in `constructor_A2.md`: |·| is the maximum norm, B(x,r) = {z : |z−x| ≤ r}; M-boxes b, the concentric cube b\* of side 9M; for a box Q and a path s without ends in Q the strands of s in Q, the link set L_Q(s), open fillings, V(r); places and surgery as in Section 4 there. "Unique longest" means: the strands of s in Q are the only longest open filling of L_Q(s).

*Heredity.* If the strands of s in Q are the unique longest open filling of L_Q(s), then the same holds in every box W ⊂ Q: replace the strands of s in W by another open filling of L_W(s); the result is an open filling of L_Q(s) (all changed sites lie in Q, and the ends of the strands in Q stay the same).

## 3. Statement 2 from Statement 1 (level 1)

Let 0 < p < 1, p > p_c, p = P(w_0 = max); normalize max = 1, min = 0, and let τ < 1 be the second largest value (T has at least two values because p < 1). Open means w = 1.

**Lemma 1 (maximal paths are almost open).** *For every ε > 0 there is c > 0 with P(some s ∈ Π_n has more than εn closed sites) ≤ e^{−cn} for large n.*
*Proof.* If such an s exists, then M_n ≤ n − (1−τ)εn. By S14' (verified in `targets/saw-maximal-paths/AUDIT.md`: P(M_n ≤ n+1−m) ≤ (1−θ(p))^{m−1} if the sites with the largest value percolate) this has probability at most (1−θ(p))^{(1−τ)εn−1}, and θ(p) > 0 because p > p_c. ∎

**Lemma 2 (the end of the path pays).** *Let s ∈ Π_n and let Q_1, …, Q_m be disjoint boxes of side K without ends of s, in which s is open, and in which L_{Q_j}(s) has an open filling different from the strands of s and of at least the same size. Then N_n ≥ 2^{⌊m/(2K^d)⌋}.*
*Proof.* As Lemma 3.1 of `constructor_A2.md`: put m′ = ⌊m/(2K^d)⌋, choose m′ of the boxes that contain none of the last K^dm′ sites of s, and replace the strands in any subset of them. The new path has n+g sites, 0 ≤ g ≤ K^dm′, and weight W(s)+g, because all changed sites are open; its last K^dm′ sites are those of s. After removal of the last g sites it has weight ≥ W(s), so it is in Π_n; different subsets give different paths. ∎

**Theorem.** *Suppose that (Pl) holds for the parameter p. Then there are δ > 0 and n_0 with P(N_n ≤ 2^{δn}) ≤ e^{−δn} for n ≥ n_0.*
*Proof.* This is Section 7 of `constructor_A2.md`, with "s ∈ O_n" replaced by "s ∈ Π_n" and with one more class of boxes. Constants, in this order: π > 0 with 4deπ^{1/(8·17^d)} ≤ ½; M such that the property in (Pl) has probability ≥ 1−π (it depends on the configuration in b\* only); c_M from Lemma 4.2 there (surgery opens U and closes the other neighbours of U; the constant is min(p,1−p)^{−(9M)^d} per place, and does not depend on K); K, a large multiple of M; ε = ρ = 1/(40K^d); then n large.
 *Step 1.* For s ∈ Π_n let V_M be the connected set of the M-boxes visited by s, v = |V_M| ≥ n/M^d. Except on an event of probability ≤ 2^{1−n/M^d}, fewer than v/8 of these boxes do not have the property of (Pl) (count: at most (2de)^v such sets; at least v/(8·17^d) of the bad boxes have disjoint cubes b\*). We exclude this event and the event of Lemma 1.
 *Step 2.* As in 7.2 choose a partition into K-boxes (unions of M-boxes) such that s has at most 3nM/K steps between K-boxes and at most (24dM/K)v boxes b ∈ V_M have b\* not contained in a K-box. Let V_K be the set of the K-boxes visited by s. V″ is the set of those Q ∈ V_K without ends of s in which s is open and in which the strands of s are the unique longest open filling of L_Q(s); I is the set of those without ends in which s is open and there is another open filling of L_Q(s) of at least the same size. The other boxes of V_K contain an end or a closed site of s; by Lemma 1 there are at most εn+2 of them.
 *Step 3.* Suppose |I| < ρn. Then the boxes of V_K∖V″ contain at most (K/M)^d((ε+ρ)n+2) ≤ v/16 boxes of V_M (n large), and for K ≥ 384dM at most v/16 of the b ∈ V_M have b\* outside every K-box. So at least 3v/4 of the b ∈ V_M have the property of (Pl) and b\* ⊂ Q for some Q ∈ V″. Among them there are N = ⌈n/(2·17^dM^d)⌉ with disjoint b\*. For each of them (Pl) applies to s and Q (s has no end in Q, visits b, is open in Q, and its strands are the unique longest filling), and gives a place of the strands in b\*. So the event Ω of Lemma 4.2 occurs for the boxes of V″, the link sets L_Q(s) and N; for given data it has probability ≤ e^{1−c_MN}. The data (partition, V_K, V″, link sets) have at most exp(C_dn(M/K) log K) values, exactly as in 7.3. Since c_M does not depend on K, for large K the union bound gives a probability ≤ e^{−cn}.
 *Step 4.* Otherwise |I| ≥ ρn, and Lemma 2 gives N_n ≥ 2^{⌊ρn/(2K^d)⌋}. ∎

So Statement 2 follows from Statement 1, in every dimension, and nothing else about p > p_c is used except θ(p) > 0 and (Pl).

## 4. Partial results on Statement 1 (level 1)

**4.1 Known ranges.**
(a) p ≥ 1 − q_0(d), every d ≥ 2: Lemmas 6.1 and 6.2 of `constructor_A2.md` are exactly (Pl).
(b) d ≥ d_0 and p_c < p ≤ c_1 log d/d: Statement P of `saw-maximal-paths-2`, part 5 (own proof in `blind_reconstruction_A5.md`). There every open path that visits b and starts and ends outside b\* has a step (u,v) and a set U ⊂ b\* with all neighbours in b\*, such that u, v are the only open sites of b\* in U or next to U, and U has two longest passages. Such a U contains no site of s, and the only sites of s next to U are u and v. So this is a place in the sense of `constructor_A2.md`, for every s and every Q; this gives (Pl).
So Statement 1 is proved for these p. In low dimension (for example d = 3, where p_c ≈ 0.31) this leaves the whole middle range open at level 1.

**4.2 A criterion (cone points).** *Let r be the family of the strands of s in Q ⊃ b\*, y ∈ V(r) not an end of s with B(y,9) ⊂ b\*, and suppose that for one coordinate direction, say −e_1, no site z ∈ B(y,9) of r satisfies z_1 − y_1 + |z′ − y′|_1/4 < 0 (z = (z_1,z′)). Then r has a place in b\*.*
*Proof.* This is the last part of Lemma 5.2 of `constructor_A2.md`: y − e_1 ∉ r, so one path neighbour of y is y+a with a = ±e_j, j ≥ 2, and the room U of 18 sites there (y−e_1, y+a−e_1 and a 4×4 square below them) and all its neighbours except y, y+a lie in the cone {z_1 − y_1 + |z′−y′|_1/4 < 0}, so they are not in r. ∎
*Consequence.* If T = x + [−t,t]^d ⊂ b\* contains no site of s (for example, if T is closed) and s visits the pyramid {z : z_1 − x_1 > t, z_1 − x_1 − t + |z′−x′|_1/4 ≤ (t−10)/4} above its face (B(·,9) inside b\*), then r has a place in b\*: take the site of s in the column above T where z_1 + |z′−x′|_1/4 is smallest. So for a path without a place all these pyramids over all faces of all closed cubes are free of s.

**4.3 What is missing at level 1.** One has to show, for typical configurations and general p > p_c, that a unique longest filling must come close to the middle of a flat face of some closed cube. For p ≥ 1 − q_0(d) this follows from a density argument in regions where all sites are open (Lemma 5.1 there). For smaller p such regions do not percolate, and I found no replacement.
