Curated by Paata Ivanisvili

# Hostile audit A: measurable perfect matchings in graphings of subexponential growth (N196)

Target: `constructor_A.md`, md5 d2108486189dd923310617230281a21e (checked at the start and at the end); statements also in `blind_statements_A.md`. Read as well: the sheet `problems/N196-*/problem.tex`, the block N196 of `catalog/recheck/sweep2_G.md`, `code_A/`. Not read: `blind_reconstruction_*`, `code_blind_*`.
Audit: 21:45 to 23:20 PT, Monday 21 December 2026. Code: `code_audit_A/`.

## 1. Verdicts

| Claim | Verdict | Comment |
|---|---|---|
| Lemma 1 (\|B_n\| ≥ n²/4) | **VALID** | |
| Lemma 2 (edge cuts, d-cliques) | **VALID** | known (Csóka–Lippner); the included proof is complete |
| Lemma 3 (local edge cuts) | **VALID** | also checked exactly, by maximum flow, on 28 one-ended graphs |
| Lemma 4 (mobility) | **VALID** | the heart of the proof; every step re-derived, radii exact |
| Lemma 5 (improvement along a path) | **VALID** | |
| **Theorem 1** | **VALID** | no gap found, no change of the proof needed |
| **Corollary 2**, Cay(Γ,S) not bipartite | **VALID** | |
| **Corollary 2**, Cay(Γ,S) bipartite | **VALID** (by Bowen–Kun–Sabok, Theorem 1.4) | statement, hypotheses and version checked; I also read the proof of the case that is needed (Section 5) |
| Remarks and credit (Sections 8–10 of the target) | VALID WITH FIXES | F1–F4, none touches the proof |
| Proposed sheet text (Section 12 of the target) | VALID WITH FIXES | F5–F7; accepted wording in Section 8 |
| **Novelty** | **NEW AS FAR AS WE CAN TELL** | Section 6 |

I tried to break the theorem at every point named in the task and did not succeed. The proof is short, but it is complete; the only outside results are the Gallai–Edmonds theorem, Berge's theorem, Borel colourings of bounded-degree graphs, and, for bipartite Cayley graphs, the theorem of Bowen–Kun–Sabok.

---

## 2. Line-by-line check

**Submodularity (S1)–(S3).** Recomputed with the four classes P₁,…,P₄: the differences are 2e₂₃ and 2e₁₄; (S3) holds vertex by vertex. Correct.

**Lemma 1.** (a) If |∂_v(A∩φ(A))| ≤ k−1, then the ball of radius |∂_v|+1 ≤ k around x is contained in A∩φ(A), so this set belongs to the family and contradicts the minimality of k. Correct; the union then has boundary exactly k and contains both B(x,k+1) and B(y,k+1). (c) D_n is finite because G∖C_n has finitely many components (each contains a point of ∂_vC_n). (d) The bound |∂_vD| ≤ k survives the limit because it is a statement about finitely many vertices; D_n and I_n are connected and leave every ball B(b_n,R), so both limit sets have at least R points in B(o,R) for every R. Then G∖∂_vD has two infinite components. (e) B(o,n) is not in the family, so |∂_vB(o,n)|+1 > n. The sum gives 4+n(n−1)/2 ≥ n²/4 for all n ≥ 1. Correct. DeVos–Mohar (arXiv:1110.4885, Corollary 1.17) give the same with a better constant.

**Lemma 2.** (|F|=2 gives |∂F| ≥ 2d−2 > d because d ≥ 3.) In the claim, m ≥ 2 is excluded by (S2) and m = 1 by (S1); in both cases the smaller set has at least two points and boundary d. The identity |F|e ≥ (d−e+1)e = d+(e−1)(d−e) is right. In the second case each vertex has exactly one edge that leaves its d-clique, and this edge also leaves the clique of its other end, so these edges form a perfect matching defined within distance 1. Correct; one-endedness is not used here.

**Lemma 3.** r₁ depends on G only (the radii are chosen at one vertex and transported by automorphisms). Vertices of S_u(a) cannot lie in a finite component of G∖B(a,n), since these are inside B(a,u−1). Case 1 needs only that Q_y and Q_a leave the ball B(a,r₁), whether they are finite or infinite; K may be finite or infinite. In Cases 2 and 3 all edges of ∂Q_y (∂Q_a) belong to ∂K and have an end in B(a,r₁). In (ii) the two exceptions are exactly "y isolated in G[K]" and "a isolated in G[V∖K]". Correct.

**Lemma 4.** This is where an error would be fatal. Checked:
1. *Use of the Gallai–Edmonds theorem.* Only part (d) of Theorem 3.2.1 of Lovász–Plummer is used: *every* maximum matching contains a near-perfect matching of each component of H[D] and matches the points of A into distinct components of H[D]. H may be disconnected. So each component of H[D] has exactly one point that is unmatched or matched to A; hence K_a ≠ K_{a′} and K_a ≠ K_u.
2. *Everything stays inside C.* For j < j₀ all edges of 𝓔_j lie in B(a₀,(r₁+1)(j+1)) ⊂ B(a₀,r−1) ⊂ C, because r−1 = (r₁+1)j₀ and a₀ ∈ C^{(r)}. So the D-end of such an edge is in the component and the other end is in A. Exact, no loss.
3. *|E^a| = d forces K_a = {M(a)}.* The second exception of Lemma 3(ii) would mean that all neighbours of a are in K_a. But a₀ has the neighbour y ∈ K_u, and any other a ∈ I_j was reached through an edge of E^u or E^{a′} with a′ ≠ a, so it has a neighbour in K_u or K_{a′} ≠ K_a. Correct also for a = a₀.
4. *Counting.* The sets E^u, E^a (a ∈ I_j) are disjoint because the D-end of an edge determines the component. The degree sum over I_{j+1} is taken in G, so edges that leave C are counted in n₁; nothing is lost. Independent check: part (c) of the theorem of Gallai–Edmonds (positive surplus) gives at least |I_j|+1 components next to I_j without choosing M, and the same inequality follows.
5. *Step (4).* In the induction m ≤ r₀−1, so dist(a,b) ≤ m+r₁+1 ≤ r₀+r₁ < ρ: all sets E^b that occur are covered by the negation of (α), (β). Neighbours of a good singleton are in I_{j+1} because all its d edges are in E^b ⊂ 𝓔_j. An edge between two points of I_{j+1} is never in 𝓔_j; two adjacent good singletons would be one component. So G[B(a,r₀)] would be bipartite. The ball B(a,r₀) need not lie in C when r₀ > r₁+1; this is harmless, because an edge from a point of I_{j+1} to V∖C is not in 𝓔_j and therefore gives (γ). Correct.
6. *Step (5).* A unit of X_j is charged at most |B_ρ| times, in each of the three cases. So |I_{j+1}| ≥ (1+c)|I_j| with c = 1/(d|B_ρ|), and |I_{j₀}| ≤ |B_{(r₁+1)j₀}| < (1+c)^{j₀} is a contradiction. The order of the constants (r₀, r₁, ρ, c, j₀, r) is not circular.

**Lemma 5.** Every edge of M that meets C is inside C (partners of points of N are added; the added points have their partner in N). P ⊂ C^{(r)} by the choice of N. Augmentation keeps matched vertices matched, and the matching reached is maximum, so Lemma 4 applies to it and one of u, u′ is matched. The unmatched vertices of G[C] near the boundary of C do not matter. Correct.

**Section 6.** X₀ is a Borel union of components (König's lemma). The proof of the mass transport principle from the symmetric definition of a graphing is correct (on Y_{U,U′} the map φ is the only edge between A and φ(A) seen from both sides). Pairs of one colour have disjoint N⁺, and C_π ⊂ N⁺_π, so the simultaneous replacements do not interfere, and Lemma 5 is applied to the current matching M_{n,i−1}. π ↦ u(π) is injective on the processed pairs, since a point is matched only once and never released. The number m_n of colours grows with n, but it does not enter the estimate: the cost is counted per processed pair, and each processed pair uses up one point of U_{n−1}. So μ(Y_n) ≤ 2(2^n+1)|B_{r−1}|·4^{3−n} ≤ 256|B_{r−1}|2^{−n} for n ≥ 2. The Borel–Cantelli argument and the limit are correct.

**Section 7.** The map g ↦ g^{−1}x is an isomorphism of Cay(Γ,S) onto the component of x, and Φ is equivariant; checked with the conventions of the text.

---

## 3. The points of attack named in the task

1. **Limit, Borel–Cantelli, growth.** The total change is summable (previous paragraph). Subexponential growth is used once, in the choice of j₀, i.e. at a single scale. Since |B_{m+n}| ≤ |B_m||B_n|, the limit of |B_n|^{1/n} exists, so growth "along a subsequence" is not weaker, and no regularity of growth is used; oscillation is harmless. The lower bound |B_n| ≥ n²/4 is used at all scales 2^{n−1} and is proved for all n.
2. **Unmatched mass, boundary effects, exceptional graphs.** No deficiency formula, Følner sets or hyperfiniteness are used: only two unmatched points joined by a path are improved, inside a tube around the path. Graphs with small edge cuts are those of the second case of Lemma 2, where the matching is explicit. I tested 25 non-bipartite one-ended graphs, among them: 3.12.12 (triangles instead of the vertices of a cubic graph), kagome and L(ℤ²) (line graphs), ℤ²×ℤ/3 with the triangle fibre and with the three generators (1,0,1), (0,1,1), (1,1,0) (shortest odd cycle 9), ℤ²×K₅, ℤ²[K₃], ℤ²×Petersen, "triangles plus lines" for p3, the tricosm group, the Heisenberg group, and the Fabrykowski–Gupta group (intermediate growth). No exception (Section 4). For the Grigorchuk group with {a,b,c,d} the 4-cliques {g,gb,gc,gd} are the d-cliques of Lemma 2, and the matching is g—ga.
3. **Parity.** Odd degree (ℤ²×Petersen, d = 7), odd fibres (ℤ²×ℤ/3, ℤ²×K₅) and odd finite pieces are covered. A finite piece of odd order leaves one deep unmatched point, which is then paired with another one far away; in a finite quotient of odd order exactly one point remains at the end (seen in the simulation), which has density 0 in the infinite graphing. The obstruction for ℤ⋉(odd) is a parity flux through *finite* cuts between two ends; in a one-ended graph there is no such cut. In the proof the two-ended graphs fail in Lemma 1 (linear growth: the change per stage is O(1), not O(2^{−n})) and in Lemma 3 (r₁ does not exist). Remark: for ℤ with ±1, ±2 the consequence of Lemma 4 is still true, because the graph is claw-free; what fails is the summability, exactly as it must.
4. **Vertex-transitive versus Cayley.** Automorphisms of G are used only to choose constants (and in Lemmas 1, 2). In the graphing only the mass transport principle is used, and it is proved for every p.m.p. graphing, with or without a group action. Unimodularity of G is not needed as a hypothesis: a graphing with all components isomorphic to G can exist only for unimodular G, and subexponential growth implies amenability, hence unimodularity.
5. **Corollary 2.** The Bernoulli shift of an infinite group is essentially free, so Theorem 1 applies. For the bipartite case see Section 5. A one-ended group is never ℤ⋉Δ with Δ finite, since such groups are two-ended; so the exceptional groups of Theorem 1.4 do not occur.
6. **Match with the question.** Question 1.5 of Bowen–Kun–Sabok, verbatim: "Does every one-ended Cayley graph admit a factor of iid perfect matching a.s.?" The corollary answers it positively for all groups of subexponential growth. It stays open for one-ended amenable groups of exponential growth with a non-bipartite Cayley graph (some of these are covered by items (1) and (4) of the sheet). The non-amenable case is Csóka–Lippner. The result is not trivial, and I found no short derivation from known theorems: rounding of fractional matchings (Bowen–Kun–Sabok) needs even cycles, one-ended spanning trees give matchings directly only when every finite connected set of even order can be matched (for instance in claw-free graphs), and the expansion argument of Csóka–Lippner needs non-amenability.

---

## 4. Computations (evidence, not proof)

One process, `nice -n 10`. All matchings and Gallai–Edmonds sets are computed by my own implementation of Edmonds' algorithm, tested against the definition of D by deletion of vertices (15 481 vertices, no error).

**Lemmas 2 and 3 (`lemma23_cuts.py`, `fg_cuts.py`; exact; 28 one-ended graphs and two two-ended controls).** For fixed a and r, Lemma 3 says that certain minimum cuts in the finite graph of edges with an end in B(a,r) are ≥ d and ≥ d+1. So the smallest admissible r₁ can be computed by maximum flow. Result: r₁ exists for all one-ended examples with (∗): 1 to 4 for the lattices, the Heisenberg group and the tricosm group, 9 for the Fabrykowski–Gupta group. It does not exist for 3.12.12 (second case of Lemma 2: triangles have 3 = d boundary edges) nor for the two-ended controls ℤ with ±1, ±2 and ℤ×ℤ/3 — as the text says.

**Lemma 4 (`ballscan.cpp`, `contact.cpp`).** Lemma 4 is equivalent to: *no edge between D(G[C]) and A(G[C]) has both ends at distance ≥ r from V∖C.* Call the largest such distance the contact depth of C. For C = B(o,R) and random perturbations of the last two layers, R ≤ 21 or as far as about 5000 vertices allow:

| Graph | r₀ | contact depth as a function of R |
|---|---|---|
| ℤ² (bipartite control), Heisenberg ⟨x,y⟩, p4 ⟨r,t⟩ (bipartite) | – | equal to R, no bound |
| triangular lattice, king's graph, ℤ²[K₃], triangular[3K₁] | 1 | ≤ 1 |
| kagome, L(ℤ²), snub square, ℤ²×ℤ/3, ℤ²×K₅, ℤ² with (1,0),(2,0),(0,1), ℤ³ with e₁,e₂,e₃,e₁+e₂, Heisenberg x,y,xy | 1 | ≤ 2 |
| Heisenberg x,y,z; ℤ²×Petersen | 2 | ≤ 3; ≤ 4 |
| ℤ² with (1,0),(0,1),(4,0); triangles plus lines (p3) | 2; 1 | ≤ 4 |
| ℤ²×ℤ/3 with (1,0,1),(0,1,1),(1,1,0); tricosm t,e₁; 3.12.12 | 4; 3; 1 | ≤ 5 |
| ℤ²×C_m, m = 5, 7, 9, 11, 15 | (m−1)/2 | min(R, m−1): saturates at 4, 6, 8, 10, 14 |
| Fabrykowski–Gupta a,t (R ≤ 9) | 1 | ≤ 6 |

In the family ℤ²×C_m the bound grows with the length m of the shortest odd cycle, as the constants of the proof do, and for bipartite graphs there is no bound. Simulated annealing over C (`contact.cpp`, output `contact.out`; 28 graphs, 1.2·10⁷ sets C, R ≤ 8) found larger values only in three cases: 2 instead of 1 for the triangular lattice, 3 instead of 2 for ℤ²×ℤ/3 and for the snub square lattice. The same search reaches depth R = 4, 6, 8 for the square lattice. Beyond the contact depth no component ever contained two unmatched vertices. The test of the target (`code_A/keylemma_test.py`) was repeated with 3 trials per graph, with the same outcome as in its output file.

**Steps (1)–(4) of Lemma 4 (`ballexplore.cpp`, output `ballexplore.out`).** The exploration was run literally, with the true r₁ and r₀, from every (at most 40 per set) sufficiently deep contact edge in balls of ℤ²×C₉, ℤ²×C₁₁, ℤ²×C₁₅, ℤ² with (4,0), the tricosm group, and (without step (4)) the square lattice, up to 6 steps and 5835 vertices, and on 5435 configurations found by the annealing: no violation of (1), (2), (3) or (4).

**The construction of Section 6 (`construct.cpp`, output `construct.out`).** On finite quotients with up to 57 600 vertices the scheme "treat all pairs at distance ≤ 2^n" was run, with the smallest tube radius s that works for each pair. One-ended graphs (15 examples): s ≤ 4 always (s ≤ 1 for the triangular lattice, 0 for the line graphs), density of unmatched points below 1/|B_{2^{n−1}}|, change per stage decreasing (triangular lattice, period 240, stages 2–5: 0.053, 0.032, 0.021, 0.012, afterwards ≤ 0.005), total change at most 1.14 per vertex and independent of the size of the quotient. Two-ended controls: s ≤ 1, but the change per stage does not decrease (ℤ with ±1, ±2: between 0.045 and 0.09 in each of the stages 2–11), so the sum diverges. This is the behaviour the theorem predicts.

---

## 5. Cited results

- **Gallai–Edmonds:** Lovász–Plummer, Theorem 3.2.1 (pp. 94–95), read; part (d) is what is used. **Borel colourings:** Kechris–Solecki–Todorcevic, Proposition 4.6 is the bound Δ+1 (confirmed through three later papers that quote it with this number). **DeVos–Mohar,** Corollary 1.17: read, quoted correctly.
- **Csóka–Lippner:** the numbers "Lemma 2.5, Corollary 2.6" are those of arXiv:1211.2374v1; in the journal version they are Lemma 2.6 and Corollary 2.7 (F1).
- **Bowen–Kun–Sabok, arXiv:2106.01988v2 (30 June 2022, "Final version"; I found no journal reference; it is also part of a McGill thesis of 2023).** Theorem 1.4, second item, verbatim: "Else, if Γ is not isomorphic to ℤ⋉Δ for a finite normal subgroup Δ of odd order, then every bipartite Cayley graph of Γ admits a factor of iid perfect matching a.s." The quotation in the target is correct. "Bipartite" means "no odd cycle", so no measurable bipartition is required; this matters, because the Bernoulli shift has none.
- **The proof of the case needed** (Γ one-ended and amenable: Corollary 1.2, from Theorem 6.4, Lemmas 4.2, 5.3, 6.3 and Propositions 5.2, 6.2). I read it and it is correct; two sentences need a small repair (the repairs are mine). (i) In Lemma 5.3, "Choose m large enough such that at least μ(L)(1−ε) of the edges of L is contained by a set in 𝓜_m" is not justified for the levels 𝓜_m of an arbitrary connected toast, since an edge need not lie in a set of level exactly m. Use instead the families 𝒯_i from the proof of Proposition 5.2 (each covers all but a small part of the next lower one), or, for sizes s₀ ≪ s₁ ≪ … ≪ s_k, the maximal toast sets with at most s_i points. (ii) In Proposition 6.2, X must be obtained from Y value by value: Y takes finitely many values, and each value is replaced by a measure on extreme points that represents it; with the barycenter of Y alone Jensen's inequality would not give what is claimed. Both repairs are immediate.
- The same paper, Proposition 9.7, gives more than Theorem 1.4: if Γ is amenable and not ℤ⋉Δ with |Δ| odd, then *every* bipartite Schreier graphing of an a.e. free action of Γ has a measurable perfect matching. This removes the restriction to non-bipartite graphs in the last sentence of Corollary 2 (Section 9, A1).

---

## 6. Literature and novelty: NEW AS FAR AS WE CAN TELL

Searches of 21 December 2026: 39 keyword searches on arXiv (perfect matchings with graphing, hyperfinite, amenable, Cayley, vertex-transitive, factor of iid, one-ended, Tutte, Gallai–Edmonds, augmenting paths, subexponential growth, tilings, …), the arXiv lists of 29 people who work on the subject and all submissions of 15–21 December 2026 in eight categories (titles filtered by key words), ten web searches, lecture notes and a thesis. Two citation databases refused requests (quota used up); the first sweep had scanned the works that cite Bowen–Kun–Sabok.

Nearest results, none of which contains Theorem 1 or its corollary for non-bipartite graphs:
- A. Kastner, C. Lyons, arXiv:2310.20047v3 (September 2026): Baire measurable perfect matchings, vertex-transitive **non-amenable** Borel graphs.
- Bowen–Kun–Sabok; Bowen–Poulin–Zomback, arXiv:2210.14300; Bowen–Conley–Weilacher, arXiv:2408.09597; Bernshteyn–Bowen–Weilacher, arXiv:2606.11558; Bérczi–Imolay–Schweitzer, arXiv:2608.16464: **bipartite** graphs.
- S. Murray, arXiv:2501.07352 (fractional matchings) and arXiv:2612.10338 (two-ended groups, bipartite); Higgins–Spaas–Tenenbaum, arXiv:2602.05185v2 (June 2026; a measurable Tutte condition; Remark 7.11: "we also do not know of any positive results proving measurable versions of Tutte's theorem"); Bencs–Mészáros (Gallai–Edmonds theory for infinite graphs, no factor statement).
- F. Weilacher, Theorem 2: abelian groups. For wallpaper and flat 3-manifold groups see the sheet.
- The problem is stated as open in: Bowen–Kun–Sabok, Question 1.5; the survey of Kechris and Marks (version of 9 October 2020), Problem 14.5: "For which infinite, amenable marked groups (Γ,S) does the graph G_∞(Γ,S) admit a Borel perfect matching almost everywhere"; G. Kun, arXiv:2106.02013v3, Question 5.1, repeated in his lecture notes of January 2025 ("one-ended amenable (for bipartite Cayley graphs)").

What is new: Lemma 3, Lemma 4 and the pairing of unmatched points scale by scale. The credit given in the target (Csóka–Lippner, Lyons–Nazarov, Imrich–Seifter, DeVos–Mohar) is fair.

---

## 7. Fixes (none concerns the proof)

- **F1** (Lemma 2, Section 10, bibliography). Title and numbers of the journal version: E. Csóka, G. Lippner, *Invariant random perfect matchings in Cayley graphs*, Groups Geom. Dyn. 11 (2017), no. 1, 211–243, **Lemma 2.6 and Corollary 2.7** (= Lemma 2.5 and Corollary 2.6 of arXiv:1211.2374v1).
- **F2** (Section 8, item 3). "In the proof this corresponds to X_j = 0" is not right: for finite I_j the unused edges at the outer boundary of I_{j+1} are counted in n₁ > 0. Replace by: "In the proof, step (4) fails for the points deep inside I_j, and X_j counts only the edges at the outer boundary of I_{j+1}; so I_j may grow like the balls of G."
- **F3** (Section 9, "Open"). Some groups of exponential growth are covered by the sheet, e.g. ℤ/3≀ℤ with {a^{±1},t^{±1}} by item (4)(b). Replace the list of examples by "open in general for one-ended amenable groups of exponential growth with a non-bipartite Cayley graph, e.g. BS(1,2) with {a^{±1},t^{±1}}".
- **F4** (Section 10). Question 5.1 of Kun does not restate the problem; it asks for which groups *every* free p.m.p. ergodic action and every generating set gives a measurable perfect matching. Corollary 2 with Proposition 9.7 of Bowen–Kun–Sabok answers it positively for one-ended groups of subexponential growth. Say this instead.
- **F5** (sheet text, (a)). "unless K or its complement is a single vertex there" is ambiguous; write "unless y is isolated in G[K] or a is isolated in G[V∖K]".
- **F6** (sheet text). "components isomorphic to G" → "almost all of whose components are isomorphic to G"; add the statement for free p.m.p. actions and the dichotomy (accepted wording below).
- **F7** (sheet, other places). The header, the bullet "What remains open" and the paragraph "Still open" have to be adapted: with (9) every Cayley graph of the groups in (2), (4)(c), (5), (7), (8) has an FIID perfect matching, and for these groups only the Borel statements remain open.

---

## 8. Accepted wording for the sheet

```latex
\item[(9)] \emph{All one-ended groups of subexponential growth.} Let $G$ be an infinite connected vertex-transitive graph that is
one-ended, not bipartite and of subexponential growth ($|B_n|^{1/n}\to1$). Then every p.m.p.\ graphing almost all of whose
components are isomorphic to $G$ has a measurable perfect matching. Consequently, if $\Gamma$ is a finitely generated one-ended group
of subexponential growth and $S$ any finite symmetric generating set, then the Schreier graph of every essentially free p.m.p.\ action
of $\Gamma$ has a measurable perfect matching, and $\mathrm{Cay}(\Gamma,S)$ has an FIID perfect matching (bipartite case:
\cite[Theorem~1.4 and Proposition~9.7]{BKS}). This answers Question~1.5 of \cite{BKS} for these groups. With (6)(e): for an infinite
finitely generated group $\Gamma$ of subexponential growth, $\mathrm{Cay}(\Gamma,S)$ has an FIID perfect matching if and only if
$\Gamma$ is not of the form $\Z\ltimes\Delta$ with $\Delta$ finite of odd order, whatever the generating set.

\emph{Proof in brief.} (a) In a one-ended vertex-transitive graph of degree $d$ either the edges that leave the $d$-cliques form an
invariant perfect matching, or there is $r_1$ such that for every set $K$ and every edge $ya$ with $y\in K$, $a\notin K$, at least $d$
boundary edges of $K$ meet the ball $B(a,r_1)$, and at least $d+1$ unless $y$ is isolated in $G[K]$ or $a$ is isolated in
$G[V\setminus K]$. (b) Let $M$ be a maximum matching of a finite induced subgraph $G[C]$. If two vertices missed by $M$ were joined by a
path that stays at distance $\ge r(G)$ from the complement of $C$, then exploring from the Gallai--Edmonds component of one of them
would produce sets that grow by a fixed factor in each step, because every large ball contains an odd cycle; this contradicts
subexponential growth. (c) Hence two unmatched vertices at distance $L$ can be improved by changing the matching at $O(L)$ vertices.
Doing this for all pairs at distance $\le 2^n$, $n=1,2,\dots$, leaves an unmatched set of measure $O(4^{-n})$ after stage $n$ and
changes the matching on a set of measure $O(2^{-n})$; by the Borel--Cantelli lemma the matchings converge.

\emph{Credit.} New as far as we can tell (searches of 21--22 December 2026). The dichotomy for edge cuts is \cite[Lemma~2.6 and
Corollary~2.7]{CL}; making a measurable matching perfect by augmentations with summable cost is the method of \cite{LN} and \cite{CL}.

\emph{Still open:} Question~1.5 of \cite{BKS} for one-ended amenable groups of exponential growth with a non-bipartite Cayley graph
that is not covered by (1) or (4), e.g.\ $BS(1,2)$ with generators $\{a^{\pm1},t^{\pm1}\}$. No Borel perfect matching defined at every
point follows from (9).
```

Header line: "… For all groups of subexponential growth the question is settled: a Cayley graph has an FIID perfect matching if and only if the group is not ℤ⋉Δ with Δ finite of odd order. Question 1.5 of [BKS] remains open for one-ended amenable groups of exponential growth." Status: PARTIALLY SOLVED, unchanged. Not acceptable: "answers Question 1.5" without the restriction on the growth, or "Borel" for the matchings of (9).

---

## 9. Additions by the auditor (not needed for the verdict)

- **A1. All free actions.** By Proposition 9.7 of Bowen–Kun–Sabok the last sentence of Corollary 2 holds for bipartite Cay(Γ,S) too. So for one-ended Γ of subexponential growth and every S, the Schreier graph of every essentially free p.m.p. action has a measurable perfect matching.
- **A2. Aut(G)-factors.** Let G be as in Theorem 1. Then there is an Aut(G)-equivariant FIID perfect matching (Lyons–Nazarov have this form of the statement for non-amenable bipartite Cayley graphs). *Proof.* G is amenable, so Aut(G) is unimodular (Soardi–Woess). Let X be the space of isomorphism classes [G,o,ω] of rooted graphs with injective labels ω: V → [0,1], with the law of i.i.d. uniform labels, and join [G,o,ω] to [G,x,ω] for x ∼ o. Unimodularity is the mass transport principle, so this graphing is p.m.p.; since the labels are different, the component of [G,o,ω] is isomorphic to G. Theorem 1 gives a measurable perfect matching M, and Φ(ω) = {{x,y} ∈ E(G): ([G,x,ω],[G,y,ω]) ∈ M} is Aut(G)-equivariant and almost surely perfect. ∎
- **A3. Growth at one scale.** The proof uses only that |B_{(r₁+1)j}| < (1+c)^j for one j ≥ 1. I know no group of exponential growth for which this can be verified. Among vertex-transitive graphs of subexponential growth, "one-ended" means the same as "not of linear growth" (Imrich–Seifter; graphs with infinitely many ends are non-amenable).

---

## 10. Files

`code_audit_A/`: `graphs.py` (28 graphs), `lemma23_cuts.py`, `fg_cuts.py` → `lemma23_cuts.out`; `ge.hpp`, `explore.hpp`, `patch.py`; `ballscan.cpp`, `run_ballscan.py` → `ballscan.out`; `contact.cpp`, `run_contact.py` → `contact.out`; `ballexplore.cpp` → `ballexplore.out`; `construct.cpp`, `torus.py`, `run_construct.sh` → `construct.out`.
