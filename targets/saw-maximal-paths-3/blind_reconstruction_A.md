Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): `saw-maximal-paths-3`, problem N210, Statements S1–S4

## 1. Verdicts

| Statement | Verdict |
|---|---|
| **S1** (staircases) | **VALID**, complete proof (Section 2). One can take q ∈ {2, 3} |
| **S2** (re-linking in a ball) | **VALID**, complete proof (Section 3) |
| **S4** (many disjoint balls in which every maximal path can be changed) | **VALID** (Section 4), from S2 |
| **S3** (exponentially many maximal paths, every d ≥ 2, P(w_0 = max T) < p_c) | **VALID** (Section 4.7), from S4 |

**Correction to the statements.** In S3 and S4, T must be the set of the values that w_0 takes with positive probability. If P(w_0 = max T) = 0 were allowed, the hypothesis would be empty and S3 would contain laws whose largest value percolates.

Statements file: `blind_statements_A.md`, md5 8e7ddb291878d44a0663d962e9c0d5b4, opened 22 December 2026, 12:21 PT. The first version of this report was saved at 14:01 PT, 51 minutes later than planned; it contained the complete proofs.
**Level 1.** Read: the statements file, the rules, the sheet N210, and the reports `blind_reconstruction_A.md` ("P1") and `blind_reconstruction_A3.md` of the target `saw-maximal-paths-2`. The hints file `blind_hints_A.md` was not opened. The statements file allows Sections 3 and 4 of a constructor file; the task forbids constructor files, so it was not opened, and P1 is used instead. The statements file contains S1; so the division of the proof into S1 and S2 was known to me, the proofs were not.

*Route.* S1: φ is injective outside a thin set E ⊂ L_m; an explicit fractional flow with load ≤ 1 and Menger's theorem give disjoint staircases that start at the points of E. S2: with S1 all ends of the outside pieces can go down level by level; in every three levels a fixed proportion of them is linked along a spanning tree of a layer; after O(log M) levels only two ends remain. S4: the weights in one ball are resampled, and the length constraint is replaced by a price per site.

## 2. S1

**2.1 Notation.** Put u_k(x) = |x_k| − k/(d+1). Differences u_k(x) − u_l(x), k ≠ l, are never integers. i(x) is the index with the largest u_k(x). Let g(x) = u_{i(x)}(x) − max_{k≠i(x)} u_k(x) > 0 (the *gap*). For y ∈ L_{m−1} let y⁺ = y + sg(y_i)e_i, i = i(y). Let
 R = {x ∈ L_m : g(x) > 1}, E = {x ∈ L_m : g(x) < 1}.

**Lemma 1.** *y ↦ y⁺ is a bijection from L_{m−1} to R; its inverse is φ; g(y⁺) = g(y)+1. So φ is injective on R.*
*Proof.* i(y⁺) = i(y), so φ(y⁺) = y and g(y⁺) = g(y)+1 > 1. If x ∈ R, then i(φ(x)) = i(x), because the largest u_k is lowered by 1 < g(x). So φ(x)⁺ = x. ∎

**2.2 A directed graph.** Let 𝒢 have the vertex set L_m and the arcs x → y⁺, where y ∈ L_{m−1} is a neighbour of x and y⁺ ≠ x. Let y = x − sg(x_j)e_j.
 (2.1) *If j ≠ i(x), then i(y⁺) = i(x) and g(x)+1 ≤ g(y⁺) ≤ g(x)+2. If j = i(x), then y = φ(x), x ∈ E and g(y⁺) < 2.*
*Proof.* If j ≠ i(x), only a u_k that is not the largest one is lowered, by 1; so g(x) ≤ g(y) ≤ g(x)+1. Let j = i(x) = i. As y⁺ ≠ x, x ∉ R. Let k be the second index of x, u_k(x) = u_i(x) − g(x). In y the largest value is u_k(x), and u_i(y) = u_i(x) − 1; so g(y) ≤ 1 − g(x) < 1. ∎

**Lemma 2.** *For m ≥ m_0(d) there are |E| vertex-disjoint directed paths in 𝒢, one starting at each point of E, with 2 or 3 arcs each.*

*Lemma 2 implies S1.* All arcs end in R. A path w_0 → w_1 → … → w_q gives the staircase w_0, φ(w_1), w_1, …, φ(w_q), w_q. As φ is injective on R and all w_j, j ≥ 1, of all paths are different points of R, the staircases are disjoint. A point x ∈ L_m on no staircase is in R. So the φ(x) of these points are different from each other and from all φ(w_j). ∎

*Proof of Lemma 2.* Let Λ = {w ∈ R : g(w) > 3}. We construct a flow in 𝒢 with one unit from each x ∈ E, which is absorbed in Λ, with load ≤ 1 at every vertex. By the integrality of flows with integer vertex capacities (Menger's theorem) there are then |E| disjoint paths from E to Λ. No arc enters E; so one of them starts at each point of E. By (2.1) the first arc leads to a point with g < 3, so there are at least 2 arcs; and after the third arc g > 3.

*The flow* is given by a random walk. For j ≠ i(x) let p_j(x) = |x_j|/(m − |x_{i(x)}|); these numbers have sum 1. Let ε = 1/(4d²). From x ∈ E go with probability ε to φ(x)⁺, and with probability (1−ε)p_j(x) to (x − sg(x_j)e_j)⁺, j ≠ i(x). From x ∈ R∖Λ go with probability p_j(x) to (x − sg(x_j)e_j)⁺, j ≠ i(x). Stop in Λ. Let ℓ(w) be the expected number of visits to w, if one walk starts at each point of E. So ℓ = 1 on E.

Let w ∈ R with g(w) < 5 (no other points are reached), y = φ(w), i = i(w) = i(y). Walks come to w from points x = y ± e_j ∈ L_m, x ≠ w.
 (α) i(x) = i. Then j ≠ i and p_j(x) = (|y_j|+1)/(m−|y_i|). As g(y) < 4, some other coordinate of y is ≥ |y_i| − 5, so m − |y_i| ≥ m/3 for m large. If y_j = 0, both signs are possible. So the sum of the p_j(x) over (α) is at most (m−1−|y_i|+2(d−1))/(m−|y_i|) ≤ 1+η, η = 6d/m.
 (β) i(x) ≠ i. Then i(x) = j, φ(x) = y, x ∈ E, and the probability is ε. As |x_j| is large, the sign is determined; so there are at most d−1 such x. Moreover u_j(y)+1 > u_i(y), so g(y) < 1 and g(w) < 2.
*Case 1 < g(w) < 2.* By (2.1) every x in (α) has g(x) < 1, so x ∈ E. Let k be the second index of y. As g(y) < 1, the point y + sg(y_k)e_k belongs to (β). So the index k is missing in (α). As |y_k| ≥ |y_i|−1 ≥ (m−1)/d − 1, the missing number is (|y_k|+1)/(m−|y_i|) ≥ 1/(2d). So ℓ(w) ≤ 1 + η − 1/(2d) + (d−1)ε = 1 − 1/(4d) − ε + η ≤ 1−ε for m large.
*Case 2 < g(w) < 3.* (β) is empty. For x in (α), g(x) < 2. So either x ∈ E, with probability (1−ε)p_j(x), or ℓ(x) ≤ 1−ε by the first case. Hence ℓ(w) ≤ (1+η)(1−ε) ≤ 1−ε/2.
*Case 3 < g(w) < 5.* (β) is empty. Walks come only from x with 1 < g(x) < 3. So ℓ(w) ≤ (1+η)(1−ε/2) ≤ 1 for m large. ∎

## 3. S2

**3.1 Pieces, ports, segments.** Let s be as in S2. Only sites of L_M have neighbours outside B_M, and two sites of L_M are never adjacent. A *visit* is a maximal subpath of s in B_M. It begins in L_M, because the first site of s is outside B_M; it ends in L_M unless s ends in it. A visit with one site is *kept*. The other visits are *active*; there is at least one, because s visits B_{M−1}. The first site of an active visit, and its last site if s does not end in it, are the *ports*; they are different sites of L_M. Remove from s all sites of active visits that are not ports. The rest consists of disjoint paths (*pieces*): the first one, U_0, goes from the first site of s to a port, the next ones, U_1, …, U_{k−1}, join two ports, and
 (a) if s does not end in an active visit, there is a last piece U_k from a port to the last site of s. In this case we regard U_0 and U_k as one *segment* with two ports; U_1, …, U_{k−1} are the other segments.
 (b) If s ends in an active visit, there is no U_k; the segment U_0 has one port, the others have two.
Every step of s that has an end outside B_M belongs to a piece.
We shall join ports by *links*, i.e. disjoint paths in B_M which avoid the kept visits and the other ports. Links are added one after the other, and **each link joins two different segments** (of the current system), which then become one segment. So at every time each segment has at most two free (not yet linked) ports, and
 (3.1) *among three free ports there are two that belong to different segments.*
In case (a) the number of free ports is always even and ≥ 2; when it is 2, all pieces and links form two paths, one from the first site of s to a free port, the other one from a free port to the last site of s. In case (b) it is odd; when it is 1, everything is one path from the first site of s to the free port.

**3.2 States.** A *strand* is a path that starts at a free port and has exactly one site in each of L_M, L_{M−1}, …, L_m. A *state at level m* consists of links and of one strand for each free port, ending in L_m, all disjoint, contained in B_M∖B_{m−1}, and disjoint from the kept visits. At level M we have the state without links, in which the strands are the ports.

**Lemma 3 (descent).** *Let m ≥ m_0. From a state at level m one gets a state at level m−1: some strands are extended by one site of L_{m−1}, the others are linked in pairs, each pair through one site of L_{m−1}.*
*Proof.* Let P be the set of the ends of the strands in L_m. Treat the staircases of S1 one after the other. Let x_0, y_1, …, y_q, x_q be one of them. If some x_j ∉ P, extend the strand at x_i (if x_i ∈ P) by y_{i+1} for i < j and by y_i for i > j. If all x_i are in P, then the strands at x_0 and x_1, or those at x_1 and x_2, belong to different segments by (3.1) (here q ≥ 2 is used). Say this holds for x_{j−1}, x_j. Link these two strands through y_j, and extend the strand at x_i by y_{i+1} for i < j−1 and by y_i for i > j. A strand whose end x is on no staircase is extended by φ(x). By S1 all these sites of L_{m−1} are different. ∎

**3.3 Rounds.** *The graph Y = L_{m−1} ∪ L_{m−2} is connected.* From x ∈ L_{m−1} one can go through L_{m−2} to x − sg(x_j)e_j ± e_i (sign such that the norm is m−1). So one unit after the other can be moved to the first coordinate, and (m−1,0,…,0) is joined with −(m−1,0,…,0) through (0,m−1,0,…,0). Every site of L_{m−2} has a neighbour in L_{m−1}.

**Lemma 4.** *A tree with maximal degree ≤ 2d and p ≥ 3 marked vertices contains at least p/(15d) disjoint subtrees with at least three marked vertices each.*
*Proof.* Choose a root, and a vertex v at maximal distance from it such that v and its descendants contain at least three marked vertices. They contain at most 1+2·2d of them. Cut this subtree off and continue while at least three marked vertices are left. This gives at least (p−2)/(4d+1) ≥ p/(3(4d+1)) ≥ p/(15d) subtrees. ∎

**Lemma 5 (round).** *Let c_1 = 1/(77d). From a state at level m ≥ m_0+3 with p ≥ 3 strands one gets a state at level m−3 with at most p − 2max(1, c_1p) strands.*
*Proof.* Apply Lemma 3 three times. Let λ be the number of the new links and p′ = p−2λ the number of strands. If p′ ≤ 2, then λ ≥ (p−2)/2 ≥ p/6 and λ ≥ 1, and we are done. Let p′ ≥ 3. Each strand has one site in L_{m−1} and one in L_{m−2}. Take a spanning tree of Y, and mark the p′ sites of the strands in L_{m−1}. Lemma 4 gives n_1 ≥ p′/(15d) disjoint subtrees with three marked vertices. The older links do not meet Y; each new link has at most 4 sites in Y. Drop the subtrees that meet a new link; at least n_1−4λ are left. Treat them one after the other. Let τ be a subtree that contains no site of a link. Its marked vertices lie on strands; by (3.1) two of these strands belong to different segments. Follow the path in τ between the two marked vertices, and look at the sites of strands on it, in their order. The first and the last of them belong to different segments. So there are two consecutive ones, a on a strand σ and b on a strand σ′, such that σ and σ′ belong to different segments. Between a and b the path meets no strand and no link. Link σ and σ′: from the port along σ to a, along the path to b, along σ′ to its port. The rest of σ and σ′ is removed. The strands σ, σ′ have at most 4 sites in Y; so the new link meets at most 4 further subtrees, besides τ, and these are no longer used. So we get at least (n_1−4λ)/5 links in this way, and at least one if n_1 > 4λ. The other strands are not changed.
 The total number of new links is at least λ + max(0,(n_1−4λ)/5) ≥ n_1/5 ≥ (p−2λ)/(75d), and at least λ. So it is at least p/(75d+2) ≥ c_1p. It is at least 1: this is clear for λ ≥ 1, and for λ = 0 we have n_1 ≥ 1. ∎

**3.4 The number of rounds.** At level M there are at most |L_M| ≤ CM^{d−1} strands. So after at most C log M rounds at most two strands are left. For M ≥ M_1 we are then at a level m_* ≥ 3M/4, and all levels that were used are ≥ m_0. All links, strands and kept visits lie in B_M∖B_{m_*−1}; this set has at most C M^{d−1} log M sites.

**3.5 The end.** Let f^1 = (N+1,0,…,0), f^2 = (N+1,1,0,…,0); f^α is adjacent to e^α. D lies in B_{M/8}. Put m = m_*−1 and
 W = L_m ∪ L_{m−1} ∪ L_{m−2} ∪ L_{m−3}, F_b = {(a,b,0,…,0) : N+1 ≤ a ≤ m−4}, b = 0, 1, H = W ∪ F_0 ∪ F_1.
H does not meet D, and |H| ≤ CM^{d−1}. The lines F_0, F_1 are disjoint; F_0 is disjoint from W and its end is adjacent to (m−3,0,…,0) ∈ W; the end (m−4,1,0,…,0) of F_1 lies in W.
*Case (b).* One strand is left; let w be its end. W is connected, so there is a path in H from w to f^1.
*Case (a).* Let w ≠ w′ be the ends of the two strands in L_{m+1}. **Claim:** *there are two disjoint paths in H ∪ {w,w′} from {w,w′} to {f^1,f^2}.* By Menger's theorem it is enough to show that no single site z separates {w,w′} from {f^1,f^2}.
 (i) *Let z ∈ W. Then all sites of W∖{z}, except possibly one site ±me_j (if z = ±(m−1)e_j), lie in one component of W∖{z}.* If z ∈ L_m∪L_{m−1}, then L_{m−2}∪L_{m−3} is connected (3.3), every other site of L_{m−1} has a neighbour in L_{m−2}, and every other site of L_m has a neighbour in L_{m−1} different from z, unless it is of the form ±me_j and z = ±(m−1)e_j. If z ∈ L_{m−2}∪L_{m−3}, then L_m∪L_{m−1} is connected, every other site of L_{m−2} has a neighbour in L_{m−1}, and every site of L_{m−3} has at least d ≥ 2 neighbours in L_{m−2}.
 A site of L_{m+1} that is not of the form ±(m+1)e_j has at least two neighbours in L_m; at least one of them lies in the large component, because z and the exceptional site are not both in L_m. A site ±(m+1)e_j is separated from the large component only if z is ±me_j or ±(m−1)e_j with the same j and sign. So w or w′ is joined to the large component. At least one of F_0, F_1 is joined to it, too, because z cannot be both (m−3,0,…,0) and (m−4,1,0,…,0).
 (ii) If z ∈ F_0∪F_1, z ∉ W, then W and one of the two lines are not touched. If z ∈ {w,w′}, then the other one of w, w′ is joined to W. ∎

Let A be the union of the kept visits, the links, the strands and these connecting paths. Then A ⊂ B_M∖D depends only on s, and |A| ≤ C_1M^{d−1}log M. In case (a) the two paths in 3.1, prolonged by the strands and the connecting paths, end at f^1 and f^2 (in some order); together with a path r in D from e^1 to e^2 they form a path s^r from the first to the last site of s. In case (b) the path from the first site of s to f^1, followed by r, is s^r. In both cases s^r∖B_M = s∖B_M, s^r∩D = r, s^r∩(B_M∖D) = A, and all steps of s with an end outside B_M are steps of s^r. ∎

**Remark.** The proof gives more: the whole ball B_{M−C log M} is free, and r may be any path in it between the given ends.

## 4. S4 and S3

**4.0 Conventions.** T is the set of values with positive probability. Costs: c(x) = max T − w_x ≥ 0, c_max > 0 the largest cost; maximal paths are the paths with n sites from 0 with minimal cost. V_m is the minimal cost of a path with m sites from 0. From P1, 3.1 (every d ≥ 2): there is μ with V_m/m → μ, 0 < μ < c_max (μ > 0 uses P(w_0 = max T) < p_c), and for every κ > 0
 (4.1) P(|V_m − μm| ≥ κm) ≤ e^{−c(κ)m} for m large.
Let β_0 = min(μ, c_max−μ), Q_v = v+B_M, Q_v° = v+B_{M−1}, D_v = v+D, C_M = |B_{2M}|.
A path s from 0 is *changeable* in Q_v (for ω) if there is t ≠ s with |t| = |s|, t_1 = s_1, W_t = W_s, t_i = s_i if s_i ∉ Q_v°, and t_i ∈ Q_v° if s_i ∈ Q_v°. Let X_ω(s) be the number of v ∈ Z^d such that s is changeable in Q_v.
 (4.2) *Let 0 ∉ Q_v, let ω = ω′ outside Q_v, and let s, s′ be paths from 0 with s∖Q_v = s′∖Q_v, with the same steps that have an end outside Q_v, and such that the last sites are equal or both in Q_v. Then |X_ω(s) − X_{ω′}(s′)| ≤ C_M.*
Indeed, if Q_{v′}∩Q_v = ∅, then s and s′ have the same visits to Q_{v′}° with the same steps at their ends, up to order and orientation, and a change in Q_{v′} replaces these visits by other disjoint paths in Q_{v′}° with the same numbers of sites, the same outer neighbours and the same total weight. By S2 this applies to s′ = s^r.

**4.1 The pattern.** By P1, 3.2, applied in the cube D (side 2N+1) there are c_3 > 0, depending only on d and the law, and for large M a path r in D from e^1 to e^2 with |r| ≥ |D|/2 and with G *gaps*, c_3|D| ≤ G ≤ (μ/(4c_max))|r| (the upper bound holds if the period of the cavities there is large). A gap consists of consecutive sites a^{M_0}, …, a^0, x, b^0, …, b^{M_0} of r, M_0 = ⌈2c_max/μ⌉, such that a^0, x, b^0 is a corner, x′ = a^0+b^0−x ∉ r, and the arm sites a^i, b^i have no neighbours in r except their neighbours along r. Let Z be r without the sites x of the gaps. The pattern 𝒫 in Q = B_M: cost 0 on Z, cost c_max on Q∖Z. It has a positive probability π_M. For a path t put adv(t) = μ|t∩Z| − (c_max−μ)|t∩(Q∖Z)|. So for the weights 𝒫: cost(t∩Q) − μ|t∩Q| = −adv(t).
 (4.3) *Let t′ be a path with t′∩D = r, and t a path from 0 ∉ Q that is not changeable in Q for the pattern. Then adv(t) ≤ adv(t′) + c_max(|t′∩(Q∖D)|+1) + β_0 − β_0G.*
This is the local lemma P1, 3.3; the proof does not change. In short: let U_p be the set of the arm sites of the gap p and their neighbours, without the next site of r at each far end; these sets are disjoint and lie in D ⊂ B_{M−1}. Let miss_p be the number of arm sites not in t and off_p the number of sites of t in U_p∖Z. If t does not end in U_p, then μ·miss_p + (c_max−μ)(off_p−1) ≥ β_0. The only case in which this could fail is miss_p = 0, off_p = 1; then t passes a^0, x, b^0 or a^0, x′, b^0, and the other one of x, x′ is not in t and has the same cost, so t is changeable. Summing over p, adv(t) ≤ μ|Z| − (c_max−μ)G − β_0(G−1) + c_max, and adv(t′) ≥ μ|Z| − (c_max−μ)(G+|t′∩(Q∖D)|).
Moreover for t′ with t′∩D = r
 (4.4) adv(t′) ≥ μ|r| − c_maxG − c_max|t′∩(Q∖D)| ≥ (3/8)μ|D| − c_max|t′∩(Q∖D)|.

**4.2 Parameters.** Let c_6 = c_6(d) > 0 with |D| ≥ c_6|B_M| for large M. Let ε = ε_0 = c_6·min(1, μ/16, β_0c_3/2). Then M is chosen large, then h = min(1,ε_0)/(16C_M), then κ = min(ε_0/32, hc_7/8) with c_7 = c_7(M) from 4.5, then n large.

**4.3 The functional.** Let 𝒮 be the set of paths from 0 with at most 2n sites. For s ∈ 𝒮 and h ≥ 0 let
 Φ^h_ω(s) = cost_ω(s) − μ|s| + ε_0·| |s|−n | + hX_ω(s), m^h(ω) = min_{s∈𝒮} Φ^h_ω(s),
and let s_ω be the first minimizer in a fixed order.
 (4.5) P(|m^h − E m^h| ≥ κn) ≤ e^{−cn} for large n.
*Proof.* Let S⁺ be the union of s_ω and all Q_v with s_ω∩Q_v° ≠ ∅; |S⁺| ≤ 2C_Mn. If ω′ differs from ω at j sites of S⁺, then Φ^h_{ω′}(s_ω) ≤ Φ^h_ω(s_ω) + C′j, C′ = c_max+h|B_M|. So for every b and every ω′ with m^h(ω′) ≥ b the configurations ω, ω′ differ in at least (b−m^h(ω))/C′ sites of S⁺. With equal weights on S⁺, Talagrand's inequality for the convex distance gives P(m^h ≥ b)·P(m^h ≤ b−u) ≤ exp(−u²/(8C′²C_Mn)). Take b = median, and b = median + u. ∎

**4.4 Typical configurations.** Q_v is *regular* if every path in Q_v with m ≥ M^{1/2} sites has cost ≥ (μ−ε)m. By (4.1) and a union bound the probability η_M that Q_v is not regular tends to 0 as M → ∞. Let 𝒯_n be the set of ω with:
 (T1) V_ℓ ≥ μℓ − κn for all ℓ ≤ 2n, and V_n ≤ μn+κn;
 (T2) for every a ∈ {−M,…,M}^d, in the tiling of Z^d by the cubes v+{−M,…,M}^d, v ∈ a+(2M+1)Z^d, every connected set of k ≥ n/(2(2M+1)^d) cubes that contains the cube of 0 has at most ε_1k cubes for which Q_v is not regular. Here ε_1 = 1/(2C_d), C_d the number of translates of B_{M−1} that are needed to cover {−M,…,M}^d (bounded in M).
P(𝒯_n) ≥ 1−e^{−cn}: (T1) by (4.1) (for ℓ ≤ κn/μ there is nothing to prove); (T2) because there are at most C^k such sets, the balls of one tiling are disjoint, and Σ_k C^k2^kη_M^{ε_1k} is small for M large.
*Lengths.* If ω ∈ 𝒯_n and π is a maximal path, then −κn + ε_0||s_ω|−n| ≤ Φ^h_ω(s_ω) ≤ Φ^h_ω(π) ≤ κn + h|B_M|n. So ||s_ω|−n| ≤ n/8. If ω\* differs from ω only in one Q_v, then all V_ℓ change by at most c_max|B_M|, and in the same way ||s_{ω\*}|−n| ≤ n/4 for large n. So these paths stay in 𝒮 if they are re-linked in Q_v.

**4.5 One ball.** **Claim.** *Let ω ∈ 𝒯_n, 0 ∉ Q_v, Q_v regular for ω, and let s = s_ω visit Q_v°. Let ω\* be the pattern 𝒫 in Q_v and ω elsewhere. Then t = s_{ω\*} is changeable in Q_v for ω\*.*
*Proof.* Write Q = Q_v. For a path s that visits Q° let s′ be the path of S2 (in the ball Q_v) with the r of 4.1 (the same r in the cases (a) and (b)), |s′∩(Q∖D_v)| ≤ C_1M^{d−1}log M.
 *Step 1: t visits Q°.* Suppose not. Then t∩Q ⊂ v+L_M, where the costs in ω\* are c_max. So cost_ω(t) ≤ cost_{ω\*}(t), and by (4.2) and the minimality of s and t
 Φ_ω(s) ≤ Φ_ω(t) ≤ Φ_{ω\*}(t) + hC_M ≤ Φ_{ω\*}(s′) + hC_M.
 s∩Q consists of at most |L_M| visits; as Q is regular, cost_ω(s∩Q) − μ|s∩Q| ≥ −ε|Q| − CM^{d−1/2}. So by (4.4)
 Φ_{ω\*}(s′) − Φ_ω(s) ≤ −(3/8)μ|D| + C M^{d−1}log M + ε|Q| + CM^{d−1/2} + ε_0|Q| + hC_M ≤ −(μ/4)c_6|Q| + o(|Q|) + 1 < −1 ≤ −hC_M
 for M large. Contradiction.
 *Step 2.* Suppose that t is not changeable in Q for ω\*. By (4.3) with t′ and by (4.2)
 Φ_{ω\*}(t′) − Φ_{ω\*}(t) ≤ adv(t) − adv(t′) + ε_0|Q| + hC_M ≤ CM^{d−1}log M + C − β_0c_3c_6|Q| + ½β_0c_3c_6|Q| < 0
 for M large. This contradicts the minimality of t. ∎

**Consequence.** *E X_ω(s_ω) ≥ c_7n for large n, with c_7 = π_M/(8C_d).* For 0 ∉ Q_v let 𝒜_v = {ω ∈ 𝒯_n, Q_v regular, s_ω visits Q_v°}. If the restriction of ω to the complement of Q_v can be completed to an element of 𝒜_v, then, by the claim, the completion by 𝒫 has a minimizer that is changeable in Q_v. By independence P(s_ω is changeable in Q_v) ≥ π_M P(𝒜_v). It remains to count. Let ω ∈ 𝒯_n, s = s_ω, |s| ≥ 7n/8. For each shift a, s visits a connected set of at least |s|/(2M+1)^d cubes, among them the cube of 0. Let Σ ≥ |s| be the number of v such that s visits v+{−M,…,M}^d. At least Σ/C_d of all v have s∩Q_v° ≠ ∅, and by (T2) at most ε_1Σ of the v that are counted in Σ have a ball that is not regular. So at least Σ/(2C_d) − |B_M| ≥ n/(4C_d) balls are regular, do not contain 0, and are visited by s in Q_v°. ∎

**4.6 S4.** m^h(ω) = Φ^0_ω(s_ω) + hX_ω(s_ω) ≥ m^0(ω) + hX_ω(s_ω). By (T1) m^0 ≥ −κn on 𝒯_n, and m^0 ≥ −2μn always. So E m^h ≥ −2κn + hc_7n for large n. Let ω ∈ 𝒯_n and m^h(ω) ≥ E m^h − κn; by (4.5) this has probability ≥ 1−e^{−cn}. For every s ∈ Π_n
 κn + hX_ω(s) ≥ V_n − μn + hX_ω(s) = Φ^h_ω(s) ≥ m^h(ω) ≥ −3κn + hc_7n,
so X_ω(s) ≥ c_7n − 4κn/h ≥ c_7n/2. Each ball Q_v meets at most C_M of the balls. So there are at least δ_1n pairwise disjoint balls in which s is changeable, δ_1 = c_7/(2C_M). This is S4. ∎

**4.7 S3.** Let s ∈ Π_n be changeable in the disjoint balls Q_{v_1}, …, Q_{v_b}, by t^{(1)}, …, t^{(b)}. For I ⊂ {1,…,b} let t^I_i = t^{(j)}_i if s_i ∈ Q_{v_j}°, j ∈ I, and t^I_i = s_i otherwise. The neighbours of Q_{v_j}° lie in Q_{v_j}, so outside the other balls; so t^I is a path with n sites from 0, and it has the weight of s. So t^I ∈ Π_n, and these 2^b paths are different. With b ≥ δ_1n, S4 gives P(|Π_n| < 2^{δ_1n}) ≤ e^{−cn}, hence S3. ∎

## 5. Remarks

1. The hypothesis P(w_0 = max T) < p_c is used only for μ > 0 (P1, 3.1 (iii)). S1 and S2 contain no probability.
2. q ≥ 2 in S1 is needed exactly at one place, in Lemma 3: two neighbouring strands may be the two ends of one segment.
3. The number log M in S2 comes from the number of rounds; for S3 any bound o(M^d) is enough.
4. The l¹-ball is convenient, because two sites of a sphere L_m are never adjacent, and because the flow in 2.2 has no exceptional places.

## 6. Tests (evidence only; no program is used in the proofs)

`code_blind_A/s1s2.py`, results in `code_blind_A/outputs.txt`.
- *S1.* The disjoint paths of Lemma 2 were computed as an integral maximal flow, and all properties in S1 were checked directly on the staircases: true for d = 2, 4 ≤ m ≤ 59; d = 3, 8 ≤ m ≤ 40; d = 4, 13 ≤ m ≤ 18. For smaller m, and for d = 5, m ≤ 11, this flow is too small. So a lower bound m_0 is needed for this construction (I do not claim that S1 itself fails for small m).
- *The explicit flow of Lemma 2.* Largest load outside E: d = 2: 0.9375 for all m; d = 3: 1.134, 1.047, 1.010, 0.991, 0.981 for m = 10, 20, 40, 80, 160; d = 4: 2.19, 1.13, 1.05 for m = 10, 20, 40. This agrees with the bound 1 − const + O(1/m).
- *S2.* The algorithm of Section 3 for random sets of ports (up to all sites of L_M), random kept visits (up to 40 % of L_M), random or local pairings by the outside pieces, cases (a) and (b); the result was checked completely (disjointness, adjacency, kept sites and D avoided, one path through all pieces). d = 2, M = 60, 120, 300 and d = 3, M = 64, 80: 238 runs, up to 16385 ports, all correct; at most 7 rounds for d = 2 and 15 rounds for d = 3. Two earlier runs with d = 3, M = 48 stopped, because all levels were used up; so M_1 has to be larger there. Two more runs (d = 3) were stopped by a check m_* > M/2 that was stricter than necessary; it was replaced by the condition that is really needed (the last layers do not meet D).

## 7. Literature (one search, 14:06 PT, after the first version was on file)

No text of this project appeared. The non-directed case is mentioned as "very likely" by Duminil-Copin, Kesten, Nazarov, Peres and Sidoravicius (Ann. Probab. 48 (2020)); the works on greedy lattice paths (Gandolfi–Kesten 1994; arXiv:2202.07558) treat the growth rate only. I found no published proof of S1–S4. The search was very short. Imported theorems: Menger's theorem and the integrality of flows; Talagrand's convex distance inequality; through P1, 3.1, the exponential decay of subcritical clusters and the BK inequality. They are standard; no source was opened in this task.

## 8. Files

`code_blind_A/s1s2.py`, `code_blind_A/outputs.txt`.

Final version: 22 December 2026, 14:09 PT (planned: 13:55 PT).
