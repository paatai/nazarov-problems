Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): `saw-maximal-paths-2`, problem N210, Statements A, A′, B, C

Statements file: `blind_statements_A.md`, md5 2d7d8932a17bb1f3e8f50828bbddcb7d. Started 22 December 2026, 07:44 PT; first version 08:46 PT (B in the combinatorial form only; C, A, A′ open); final version 09:43 PT.
**Level 1.** Only the statements file, the rules and arXiv:1801.05777 (read completely) were opened. No other file of the target folder, no other target, no sheet, no git history. The hints file `blind_hints_A.md` (allowed from 08:54 PT) did not exist at 08:55, 09:16, 09:24 and 09:30 PT; so no hint was used. A file `blind_hints_A2.md` (for part 2) is in the folder; it was not opened.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| **B** (deterministic, plane) | **VALID.** Alternative (a) always holds; (b) is not needed. Proof in Section 2; the drawing at the four corners of Q is a finite check done by computer (54162 local systems, all drawable). The whole construction was also run on 2536 random paths s for K = 20; s′ was correct every time |
| **C** (reduction, d ≥ 2) | **VALID**, if the hypothesis contains the last sentence of Statement B (kept steps outside Q). The proof uses this sentence twice (Section 3) |
| **A′** | **VALID** (from B and Section 3) |
| **A** | **VALID** (from A′) |

**Corrections and remarks for the statements.**
1. In A, A′ and C, T must be the set of values with positive probability. If P(w_0 = max T) = 0, the hypothesis is empty.
2. In C the "weak form" should say explicitly that steps of s between two sites outside Q are steps of s′. Without it I cannot control the end of s′ nor its changeable squares outside the changed cubes.
3. In B the path s′ of my construction also ends with the last outside piece of s, if s ends outside Q.
4. The proof of C gives A′ in every dimension d ≥ 2 under the same hypothesis, not only the conclusion of A.
5. A and A′ need B only for frames of width o(K). So the exact width 6 is not important for them.

## 2. Statement B

Take z = 0. Ring j is the set of sites of Q at sup-distance j+1 from the complement of Q; Q∖D consists of the rings 0, …, 5. W is the set {(0,0),(0,1),(1,0),(1,1),(0,2),(2,0)} at the corner (0,0), and its images at the other corners.

**2.1 Ports.** Cut s into its maximal pieces outside Q and its visits to Q. A *port* is an end of an outside piece at which s steps into Q or comes from Q; it is adjacent to exactly one site of Q, its *entry site* on ring 0. A visit of s that is contained in one of the four sets W is *glued*: it is kept, and joined to the outside pieces at its ends. The same is done with the last visit of s, if s ends inside W. The remaining ports and their entry sites are called *active*. Active entry sites are different (only a corner of Q is an entry site of two ports, and a corner with two used ports is a glued one-site visit). The joined outside pieces are disjoint simple curves outside the part of Q that remains. So on the circle of active ports they form a non-crossing matching E, apart from the first piece, which starts at 0 and ends at an active port a, and the last piece, which begins at an active port b ≠ a (if s ends outside Q or in a glued visit). As s visits D, there are active ports.
Let s′ consist of all joined outside pieces and of new disjoint curves in the rest of Q that join the active ports so that everything is one path from 0. Then s′_1 = 0, s′∖Q = s∖Q, and all steps of s between two sites outside Q are steps of s′.

**2.2 Arcs.** Let N be the number of active ports, in cyclic order; a *gap* is the interval between two neighbouring ports. An *arc* joins two ports and runs along the circle on one of the two sides; it covers the gaps on this side. A *system* is a family of arcs in which every port is the end of exactly one arc and two arcs are nested or disjoint. The *level* of an arc is 0 if no other arc is inside it, and otherwise 1 + the largest level of the arcs inside it.

**Lemma 1.** *Let N ≥ 2 and let E be a non-crossing matching of all ports except a ≠ b. For every gap g there are two systems of level ≤ 1 such that E and the arcs form a single path from a to b: in the first one no arc covers g, in the second one exactly one arc covers g.*

*Proof.* Induction on N. N = 2: one arc from a to b, on either side.
N ≥ 4. The chords of E cut the disk outside into faces; the dual graph is a tree with at least two leaves. A leaf face is bounded by one chord (u,v) and by an interval that contains no port except possibly a or b.
*Case 1: every leaf face contains a or b.* Then there are exactly two leaves and the tree is a path; the cyclic order is a, u_1, …, u_k, b, v_k, …, v_1 with chords (u_i,v_i). The arcs over one gap each (a,u_1), (v_1,v_2), (u_2,u_3), (v_3,v_4), … (the last one ends at b) form a system of level 0. The arcs (a,v_1), (u_1,u_2), (v_2,v_3), … form another one. Every gap is covered by exactly one of the two systems.
*Case 2: a leaf face contains neither a nor b.* Its chord (u,v) joins two neighbouring ports. Let p, u, v, p′ be the order on the circle (p = p′ is possible only for N = 3, which does not occur). Remove u, v; the gap r = (p,p′) takes the place of the gaps (p,u), (u,v), (v,p′). Take a system for the N−2 other ports and insert u and v:
 (i) *Exactly one arc (x,y) covers r.* Replace it by (x,u) and (v,y), which run as before. The path …x–y… becomes …x–u–v–y…. Levels do not grow. The three new gaps are covered 1, 0, 1 times.
 (ii) *No arc covers r.* Let (x,p) be the arc that ends at p. It does not cover r and lies inside no other arc (such an arc would cover r). So it has level ≤ 1 and the arcs inside it have level 0. Replace it by (p,u) and by the arc (x,v) that runs along (x,p) and then over (p,u) and (u,v). The path …x–p… becomes …x–v–u–p…. The arc (x,v) contains only arcs of level 0. The three new gaps are covered 2, 1, 0 times. The mirror image (with p′ instead of p) gives 0, 1, 2.
In all cases the covering of the other gaps does not change. For g outside the three new gaps use the induction hypothesis for g; r may then be covered more than once: r is covered at most twice (level ≤ 1), and if it is covered twice, split the inner arc as in (i). For the three new gaps use the induction hypothesis for r: the gap (p,u) is covered 0 times in the mirror image of (ii) and once in (i); (u,v) is covered 0 times in (i) and once in (ii); (v,p′) is covered 0 times in (ii) and once in (i). ∎

(Exhaustive check of Lemma 1 for all E with N ≤ 10: `cover.py`, 1614 configurations, no failure.)

**2.3 Drawing.** *Every system of level ≤ 1 can be drawn by disjoint lattice curves in Q∖D that avoid the glued visits, such that outside the four corner squares of side 5 every arc of level 0 runs on ring 0 and every arc of level 1 on ring 1.*
In detail: on a side of Q, outside the corner squares, there are no glued sites. An arc of level 0 runs on ring 0 between two neighbouring active entry sites; an arc of level 1 starts at an active entry site, goes to the neighbour on ring 1 and runs on ring 1. Over each point of the side there is at most one arc of each level, because arcs of the same level are disjoint. So there are no conflicts.
*Corner squares.* Let C be the square {0,…,4}². At its two inner sides the curves use the sites (0,4), (4,0) (level 0) and (1,4), (4,1) (level 1). The data in C are: the glued visits, the active entry sites in C, and the way in which the arcs join them to each other and to the four crossing sites; the levels are ≤ 1. There is one restriction from s: an active visit is not contained in W, so its first part (or its last part) runs inside W to one of the sites (0,2), (1,1), (2,0), from which s leaves W. These parts are disjoint and avoid the glued visits. So the active entry sites in W can be joined to different sites of {(0,2),(1,1),(2,0)} by disjoint paths in W minus the glued sites. (For example (0,1), (1,0), (0,2), (2,0) cannot all be active.) The program `corner.cpp` lists all families of glued visits (with at most one last visit that ends in W), all sets of active entry sites with this property, and all local systems, and finds the disjoint curves in C by complete search: 43 occupied sets, 3648 patterns, 54162 systems; **all can be drawn**. (With corner squares of side 4 there are failures, so the program does distinguish.)

**2.4 The path r.** Let g be the gap that contains the place between the rows m and m+1 at the left side of Q. As K ≥ 20, the rows m, m+1 do not meet the corner squares.
*s ends outside Q or in a glued visit.* Take the system of Lemma 1 in which exactly one arc A covers the place between the rows m and m+1. By 2.3 A contains the step (κ,m)–(κ,m+1), κ = 0 or 1, and no other curve uses the rows m, m+1 to the right of A. Replace this step by (κ,m), …, (5,m), r, (5,m+1), …, (κ,m+1). (If s passes A in the other direction, r is passed from (6,m+1) to (6,m); only the set of sites matters.) Then s′∩D = r.
*s ends inside Q in an active visit.* Then the number of active ports is odd, and b does not exist. Add a virtual port b at the place between the rows m and m+1. It divides the gap into two gaps g′, g″. Take a system in which exactly one arc A covers g′. If A does not end at b, then A covers g″ too, and the arc that ends at b lies inside A. Draw the full system (A has level 1, so it runs on ring 1), then delete the arc that ends at b. Then s′ ends at an outside port, A is the only arc over the place, and r is inserted into A as before. If A ends at b, no other arc covers g′ or g″ (another arc over g″ would cover g′). So A runs to row m (or row m+1), then along this row to D, and s′ ends with r.
In both cases (a) holds. ∎

*Test of the whole construction* (`endtoend.py`, K = 20, seeds 1, 2, 3): random self-avoiding paths s (pieces of random Hamiltonian paths, thinned), up to 49 active ports, both kinds of ends; s′ is built as above with a random r. In all 2536 cases the program confirms: s′ is one self-avoiding path from s_1, s′∖Q = s∖Q, s′∩D = r, and all steps of s between two outside sites are steps of s′.

## 3. Statements C, A and A′: proof

**3.0 Conventions.** T denotes the set of values with positive probability (this is needed: if max T has probability 0, the hypothesis says nothing). Costs: c(x) = max T − w(x) ≥ 0. All paths of SAW_n have n sites, so maximal paths are the paths of minimal cost. p = P(c = 0) lies in (0, p_c), c_max > 0 is the largest cost, c̄ = E c(0). V_m(x) is the minimal cost of a path with m sites that starts at x; V_m = V_m(0). As costs are ≥ 0, V_m is non-decreasing in m, and a path from 0 with at least m sites has cost ≥ V_m (cut it).
The hypothesis of C is used **with the last sentence of Statement B** (steps of s between two sites outside Q are steps of s′); the proof needs it at two places (3.5, 3.7).

*Changeable cubes.* For a path s ∈ SAW_n, a configuration ω and a cube Q say that s is *changeable in Q* if there is t ≠ s as in A′ (t_i = s_i if s_i ∉ int Q, t_i ∈ int Q otherwise, equal weights). This depends only on ω on Q and on the visits of s to int Q (as curves with fixed ends; their order and direction do not matter). Changes in disjoint cubes can be combined; so δn disjoint changeable cubes of a maximal path give N_n ≥ 2^{δn}. Hence it is enough to prove the statement of A′ in dimension d under the hypothesis of C.

**3.1 The price μ.**
(i) *Concentration* (Talagrand's convex distance inequality; V_m is a minimum of sums over m sites with values in [0, c_max]): P(|V_m − E V_m| ≥ u) ≤ C exp(−cu²/m).
(ii) *Limit.* The last m′ sites of a path with m + m′ sites form a path that starts at distance ≤ m from 0. So E V_{m+m′} ≥ E V_m + E min_{|y| ≤ m} V_{m′}(y) ≥ E V_m + E V_{m′} − C (m′ log(m+2))^{1/2} by (i). By the theorem of de Bruijn and Erdős on almost superadditive sequences E V_m/m → μ. (The limit is also known from Gandolfi and Kesten 1994 and Martin 2002.)
(iii) *μ > 0.* Let c_0 > 0 be the smallest positive cost. With probability ≥ 1 − e^{−cm} every path of m sites from 0 has at least ε_0 m sites of positive cost: otherwise it has at most ε_0 m + 1 runs of zero-cost sites, with total length ≥ (1−ε_0)m. The runs are disjoint open paths of subcritical percolation. By the BK inequality and the exponential decay P(|C(x)| ≥ ℓ) ≤ e^{−c_1 ℓ}, summing over the ends of the runs, the probability is at most exp(h(ε_0)m) (2d)^{2ε_0 m} C^{ε_0 m+1} e^{−c_1(1−ε_0)m/2} ≤ e^{−cm} for small ε_0. So μ ≥ ε_0 c_0.
(iv) *μ < c̄ < c_max.* c̄ < c_max because p > 0. The staircase path that goes from (j,j) to (j+1,j+1) through the cheaper one of the two possible sites gives μ ≤ (c̄ + E min(c,c′))/2 < c̄ (c, c′ independent copies of c(0), not constant).

Put β_0 = min(μ, c_max − μ) > 0, c_7 = (c̄ − μ)/(4c_max), M_0 = ⌈2c_max/μ⌉.

**3.2 The snake.** *There are c_3 > 0 and, for η small and K large, for every cube Q of side K with its D (width t ≤ ηK): a path r in D from e_1 to e_2, and for every e ∈ D a path r in D that starts at e, with |r| ≥ (1 − c_7)K^d, and with G ≥ c_3 K^d gaps.* A **gap** p consists of consecutive sites a^{M_0}, …, a^1, a^0, x, b^0, b^1, …, b^{M_0} of r such that a^0, x, b^0 is a corner (so a^0 and b^0 have exactly two common neighbours, x and x′ = a^0 + b^0 − x), x′ ∉ r, and the arm sites a^i, b^i have no neighbours in r except their neighbours along r. Let U_p be the set of the arm sites and all their neighbours except the next sites a^{M_0+1}, b^{M_0+1} of r. The sets U_p are pairwise disjoint and contained in D.
*Construction.* Divide D into cells of side 2, such that e_1, e_2 lie in one cell (at most one layer of D in each direction is left out; not the layers of e_1, e_2, e). Remove cubic cavities of side about 4M_0 + 20, periodic with a large period R, far from e_1, e_2 (from e). The union of the other cells is connected; it has a Hamiltonian cycle: take reflected copies of one Hamiltonian cycle of the cube {0,1}^d in the cells, with a different edge for each face, and merge them along a spanning tree through parallel edges in the common faces; the cell of e_1, e_2 can be a leaf of the tree, and its cycle can be chosen such that it still contains the edge e_1e_2 after the merge. In each cavity replace one edge of the cycle on the boundary of the cavity by a detour into the cavity that contains one gap and stays at distance ≥ 2 from the rest of the path except at its ends. Cut the cycle at e_1e_2 (at e). If R^d ≥ 4(4M_0+20)^d/c_7 and η is small, the number of sites is ≥ (1−c_7)K^d, and G ≥ K^d/(2R^d).

**New weights.** For a cube Q and its snake r let Z = r without the sites x of the gaps. The configuration ω^Q has cost 0 on Z, cost c_max on Q∖Z, and it is equal to ω outside Q.

**3.3 Local lemma.** For a path t and a changed cube Q put adv_Q(t) = μ|t∩Z| − (c_max − μ)|t∩(Q∖Z)|. Let s′ be a path with s′∩D = r. *For every path t from 0 ∉ Q:*
 adv_Q(t) ≤ adv_Q(s′) + c_max|Q∖D| + 2c_max·1[t ends in Q],
*and if t is not changeable in Q (for the new weights), then*
 adv_Q(t) ≤ adv_Q(s′) + c_max|Q∖D| + (2c_max + β_0)·1[t ends in Q] − β_0 G.

*Proof.* s′ contains Z, G sites x in D∖Z, and at most |Q∖D| further sites of Q. So adv_Q(s′) ≥ μ|Z| − (c_max−μ)(G + |Q∖D|). For a gap p let miss_p be the number of arm sites that are not in t and off_p the number of sites of t in U_p∖Z. As the U_p are disjoint, adv_Q(t) ≤ μ|Z| − Σ_p [μ miss_p + (c_max−μ) off_p]. So it is enough to show for every gap p with the last site of t outside U_p: the number τ_p = μ miss_p + (c_max − μ)(off_p − 1) is ≥ 0, and ≥ β_0 if t is not changeable.
 off_p = 0: t can enter an arm only from its far end and cannot leave it at the other end; so t contains no arm site, miss_p = 2(M_0+1), and τ_p ≥ 4c_max − (c_max−μ) ≥ β_0.
 off_p ≥ 2: τ_p ≥ c_max − μ ≥ β_0.
 off_p = 1: τ_p = μ miss_p ≥ 0. If miss_p ≥ 1, then τ_p ≥ β_0. If miss_p = 0, then a^0 and b^0 are in t, and each of them has a neighbour along t that is not on its arm, i.e. a site of U_p∖Z. There is only one such site y, so y ∈ {x, x′}, t contains a^0, y, b^0 consecutively, and the other site y′ of {x, x′} is not in t. Both have cost c_max. Replace y by y′: t is changeable in Q.
 At most one gap has the last site of t in its U_p; there τ_p ≥ −(c_max − μ). ∎

**3.4 Typical configurations.** Use the d+1 tilings of Z^d by cubes of side K, shifted by j⌊K/(d+1)⌋(1,…,1), j = 0, …, d. If η < 1/(4(d+1)), every site lies in the set D of its cube in at least one of the tilings (each coordinate excludes at most one j). A cube Q is *regular* if (R1) every path in Q with m ≥ K^{1/2} sites has cost ≥ (μ−ε)m; (R2) the sum of c over Q is ≥ (c̄−ε)K^d. By 3.1 (i), (ii) and the law of large numbers P(Q is not regular) → 0 as K → ∞.
If Q is regular and 0 ∉ Q, then s∩Q consists of at most 2dK^{d−1} visits, so for large K
 (3.1) cost_ω(s∩Q) ≥ (μ−ε)|s∩Q| − εK^d.

Let k = ⌈δ_2 n⌉. The parameters are chosen in the order c_7, M_0, c_3 → ε, ε_1, η, → K, t → δ_1 → δ_2 → ε_2 → δ, n_0. With probability ≥ 1 − e^{−cn} the following hold.
 (T1) |V_i − μi| ≤ ε_2 k for all n/2 ≤ i ≤ n. [By 3.1 (i), (ii), as k is proportional to n.] Consequence: V_n − V_{n−j} ≤ μj + 2ε_2 k for 0 ≤ j ≤ n/2.
 (T2) Every path with m ≥ ε_2 k sites that starts at distance ≤ n from 0 and has at most n sites has cost ≥ (μ−ε)m.
 (T3) In each of the tilings, for every connected set of v ≥ n/K^d cubes that contains the cube of 0, at most ε_1 v of them are not regular. [Number of such sets ≤ C_d^v; regularity is independent for different cubes; K large.]

*Many good cubes.* Let s ∈ SAW_n be a maximal path and ω typical. For the tiling j let v_j be the number of cubes visited by s, and v_j^D the number of those with s∩D ≠ ∅. Every cube of tiling 0 that is visited gives a cube of some tiling j with s∩D ≠ ∅, and at most 2^d cubes of tiling 0 meet a given cube. So Σ_j v_j^D ≥ 2^{−d}v_0, and there is a j with v_j^D ≥ c_d v_j, c_d = 4^{−d}/(d+1). Fix this j, v = v_j ≥ n/K^d. Call a regular cube *dense* if |s∩Q| > (1−c_7)K^d. Its cost is ≥ (c̄ − ε − c_7c_max)K^d ≥ (μ + (c̄−μ)/2)K^d. By (T1), (T3), (3.1)
 (μ+ε)n ≥ cost(s) ≥ (μ−ε)(n − ε_1vK^d) − εK^dv + ((c̄−μ)/2) K^d·#dense,
(the cube of 0 changes this by O(K^d) only), so #dense ≤ (2/(c̄−μ))(3ε + με_1)v + O(1). Hence for small ε, ε_1 at least (c_d/2)v ≥ δ_1 n cubes, δ_1 = c_d/(2K^d), are *good*: regular, not dense, s∩D ≠ ∅, 0 ∉ Q.

**3.5 The change.** Let Bad_j be the event that ω is typical and there is a maximal path s that has at least δ_1 n good cubes in tiling j and fewer than δn changeable cubes in tiling j. For ω ∈ Bad_j fix such an s. Choose any k good cubes Q_1, …, Q_k that do not meet the last kK^d sites of s and have distance ≥ 3 from s_n (if δ_2 is small, at least δ_1n/2 cubes can be used). Apply the hypothesis of C in Q_1, then in Q_2, etc., each time with the snake r of 3.2 for case (a) or (b). The result is a path s′ from 0 with s′∖∪Q_i = s∖∪Q_i and s′∩D_i = r_i. Let ω′ be the configuration with the new weights in Q_1, …, Q_k.
*The end.* s_n is not adjacent to Q_i nor to a site adjacent to Q_i. All steps of s outside the cubes are kept. So only a site adjacent to Q_i can get a new neighbour outside Q_i in the i-th change. Hence s_n has only its old neighbour, and it is the last site of s′. So the last kK^d sites of s′ are the last kK^d sites of s. As Q_i is not dense, |s′∩Q_i| ≥ |r_i| ≥ |s∩Q_i|, so |s′| = n + E with 0 ≤ E ≤ kK^d. Let ŝ ∈ SAW_n be s′ without its last E sites (they are the last E sites of s).

**3.6 Comparison.** Write adv_i for adv_{Q_i}.
*Upper bound for ŝ.* By (3.1), (T2) and V_n = cost_ω(s)
 cost_{ω′}(ŝ) = V_n − Σ cost_ω(s∩Q_i) − cost_ω(last E sites) + c_max Σ|s′∩Q_i∖Z_i|
 ≤ V_n − μ(Σ|s∩Q_i| + E) + k(3εK^d + με_2) + c_maxΣ|s′∩Q_i∖Z_i| = V_n − Σ adv_i(s′) + k(3εK^d + με_2).
*Lower bound for every t ∈ SAW_n.* Let m_t = Σ|t∩Q_i| ≤ kK^d ≤ n/2. For each i with t∩D_i ≠ ∅ apply the hypothesis of C with the shortest r (the edge e_1e_2, or the site e). This gives a path from 0 with at least n − m_t sites and ω-cost ≤ cost_ω(t∖∪Q_i) + kc_max(|Q∖D|+2). So by (T1)
 cost_{ω′}(t) = cost_ω(t∖∪Q_i) + c_maxΣ|t∩Q_i∖Z_i| ≥ V_{n−m_t} − kc_max(|Q∖D|+2) + c_maxΣ|t∩Q_i∖Z_i|
 ≥ V_n − Σ adv_i(t) − k(2ε_2 + c_max(|Q∖D|+2)).
*Conclusion.* If cost_{ω′}(t) ≤ cost_{ω′}(ŝ), then Σ_i (adv_i(s′) − adv_i(t)) ≤ k·C(εK^d + ε_2 + ηK^d + 1). With the local lemma and G ≥ c_3K^d: **t is changeable (for ω′) in at least (1−ϑ)k of the cubes Q_1, …, Q_k**, where ϑ ≤ C(ε + η + K^{−d})/(β_0c_3) is as small as we like; we take ϑ ≤ 1/(4d).

**3.7 Counting.** Let k_1 = 3kK^d. *ŝ has at most k_1 changeable cubes (tiling j) for ω′:* let Q* be a cube of the tiling that is not one of the Q_i and does not meet the last kK^d + 1 sites of s. The sites of s in int Q* have the same neighbours along s and along s′, because these steps are kept. So s and ŝ have the same visits to int Q*, and ω = ω′ on Q*. If ŝ is changeable in Q*, then s is. So the number is at most δn + k + kK^d + 1 ≤ k_1 (δ ≤ δ_2).
Given ω′, let t′ be the first path (in a fixed order) among the paths of minimal ω′-cost in the class {t ∈ SAW_n : t has at most k_1 changeable cubes of tiling j for ω′}. It depends on ω′ only. As ŝ is in this class, cost_{ω′}(t′) ≤ cost_{ω′}(ŝ), and by 3.6 t′ is changeable in at least (1−ϑ)k of the cubes Q_i.
*Number of pairs (ω, {Q_1,…,Q_k}) that lead to the same ω′:*
 — the set R of those Q_i in which t′ is changeable is a subset of a set of ≤ k_1 cubes determined by ω′: at most 2^{k_1} possibilities;
 — order Q_1, …, Q_k by the first visit of s. The cube index changes by at most 1 in each step of s, so the sum of the distances (in the index lattice) of successive cubes is ≤ n. The at most ϑk cubes not in R are described by the numbers of successive cubes outside R after each element of R ∪ {cube of 0} (at most 4^{k+1} possibilities) and by the displacement vectors from the preceding cube (integer vectors with total ℓ¹-norm ≤ n, at most (C/(ϑδ_2))^{dϑk} possibilities);
 — ω on ∪Q_i: at most |T|^{kK^d} possibilities.
Also P(ω)/P(ω′) ≤ p_min^{−kK^d}, p_min the smallest probability of a value. Each ω ∈ Bad_j has at least binom(⌈δ_1n/2⌉, k) ≥ (δ_1/(4δ_2))^k choices. Therefore
 P(Bad_j) ≤ (4δ_2/δ_1)^k · 2^{k_1} 4^{k+1} (C/(ϑδ_2))^{dϑk} (|T|/p_min)^{kK^d} ≤ (C(K)·δ_2^{1−dϑ})^k ≤ (C(K) δ_2^{3/4})^k ≤ 2^{−k}
for δ_2 small, since C(K) does not depend on δ_2.

**3.8 Result.** With probability ≥ 1 − e^{−δn} every maximal path s has, in at least one of the d+1 tilings, at least δn changeable cubes; the cubes of one tiling are disjoint. This is A′ in dimension d under the hypothesis of C, and it implies the conclusion of A (3.0). So **C holds**. In the plane Statement B gives the hypothesis (t = 6 ≤ ηK for K ≥ 6/η). So **A and A′ hold**. ∎

## 4. Literature (searched after the proofs were written, 09:38–09:40 PT)

Three web searches. No text of this project appeared in the results.
- Duminil-Copin, Kesten, Nazarov, Peres, Sidoravicius, Ann. Probab. 48 (2020): directed paths; they write that the non-directed case "seems very likely" and needs modifications.
- Nakajima, *On properties of optimal paths in first passage percolation* (arXiv:1709.03647): exponentially many geodesics between two given points, if the edge distribution has an atom. Jacquet (arXiv:2204.02021): geodesics cross any pattern, with exponentially small exceptional probability. Both are non-directed, but the ends are fixed and the number of steps is free; the statement for SAW_n does not follow directly.
- Greedy lattice paths (Cox–Gandolfi–Griffin–Kesten 1993, Gandolfi–Kesten 1994, Lee 1993, Martin 2002): the growth rate of the maximal weight over SAW_n; nothing on the number of maximal paths.
So I found no published proof of A, A′, B or C. The search was short.

## 5. Files

`code_blind_A/`: `corner.cpp`, `corner.txt` (corner check in 2.3, part of the proof); `endtoend.py`, `endtoend.txt` (test of the construction in B); `cover.py`, `cover.txt` (Lemma 1 for N ≤ 10); older checks for the first version: `depth.py`, `depth2.py`, `depth2.txt`, `odd.py`, `lemma.py`, `lib.py`.
