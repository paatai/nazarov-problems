Curated by Paata Ivanisvili

# N195, measurable part. Reading B of G. Kun, "The measurable Hall theorem fails for treeings", arXiv:2106.02013v3

22 December 2026, begun 07:25, finished 07:47 Pacific time. Independent reading; no other report on this paper was opened.

## 1. Verdict

VALID AFTER REPAIR, for Theorem 1.2 for every d ≥ 2, in particular for d = 3: there is a d-regular acyclic measure-preserving Borel graph with a Borel bipartition that has no measurable perfect matching. This answers the measurable version of the question for 3-regular graphs, negatively and completely (Section 3).

The repair concerns one step, the regularity of the limit graph. The text takes it from Lemma 3.1(6), "the limit of a proper sequence of d-regular graphs is a d-regular graphing". That lemma is false as stated, and so are Lemma 3.1(8) and the last sentence of Lemma 3.3 (counterexamples in 4.3). For the sequence that is actually constructed the conclusion is true, with the parameters N_n exactly as in the text; the missing argument is a Borel–Cantelli argument of a few lines, given in full in 4.1, Step 4. Version 2 of the preprint contained such an argument; version 3 replaced it by the false general lemma.

Everything else in the proof of Theorem 1.2 is correct. For the central claim (no circulation, hence no perfect matching) I found a shorter proof without any estimate (4.1, Step 3), so the negative answer does not rest on the text alone.

Not needed for N195: Theorem 1.4 (couplings) is valid after the same repair; Theorem 1.5 and Corollary 1.6 are valid after a second repair, a corrected definition of f_n on the external vertices (4.4).

## 2. Source read

- arXiv:2106.02013v3, 10 October 2024, 19 pages; PDF md5 e108e3ac807a16fc190c5feb474335c7 (identical with the copy supplied); TeX source `HFTfinal.tex`, md5 21977fc633d193b0d54e97a5a41e3d78. Read completely. Numbers of statements and pages below refer to this PDF.
- Versions: v1, 3 June 2021 (9 pages); v2, 21 June 2022 (9 pages); v3 is the newest on 22 December 2026. No withdrawal and no journal reference on the abstract page. v1 and v2 were read only for comparison.
- The question: R. Lyons, F. Nazarov, European J. Combin. 32 (2011), 1115–1125, arXiv:0911.0092v3, Section 1, first paragraph; the quotation in the collection is correct.
- The preprint contains no statement on automated assistance.

## 3. Match with the question

Question: a graph with parts [0,1] and [2,3] whose edge set is a Borel subset of [0,1]×[2,3]; every vertex has degree 3; must there be a measurable perfect matching?

- *Objects.* Theorem 1.2 gives a graph on a non-atomic standard probability space with a clopen bipartition into two sets of measure 1/2. The passage to the two intervals with Lebesgue measure is not in the paper; it is standard and is carried out in 4.1, Step 7. After removal of an invariant Borel null set every vertex, not only almost every vertex, has exactly 3 neighbours.
- *Quantifiers.* What is excluded is a measurable set of edges that meets almost every vertex exactly once. This is stronger than excluding a measurable matching that is perfect everywhere, and stronger than excluding a Borel one. So Theorem 1.2 for d = 3 also answers the Borel question in the same sentence.
- *Extra properties.* The example preserves Lebesgue measure and is acyclic. The question demands neither, so the example is of the most restrictive kind.
- *Not covered.* Nothing in the question remains open.

## 4. The proof

### 4.1 Reconstruction with own choices: complete proof for all d ≥ 2

After a first reading I rebuilt the construction with other choices (one coordinate for each edge instead of one for each orientation, d copies instead of d², own sizes q_n) and only then compared it line by line with the text.

Conventions. Finite graphs are simple. E(G) is the set of ordered pairs of adjacent vertices, Ē(G) the set of unordered edges, N(z) the set of neighbours. A circulation on a finite graph is ψ: E(G) → ℝ with ψ(u,v) = −ψ(v,u) and Σ_v ψ(u,v) = 0 for all u. For a homomorphism f: G' → G let f_#ψ(u,v) be the sum of ψ(z,z') over all edges (z,z') with f(z) = u, f(z') = v (push-forward; written f_{n#} for f = f_n); it is a circulation on G.

**Step 1 (one extension).** Let G be finite, d-regular, bipartite with classes A, B; m = |Ē(G)|; q ≥ 2. On W = V(G) × {1,…,q}^{Ē(G)} join (a,s) to (b,s+1_e) whenever e = {a,b}, a ∈ A, b ∈ B and s_e < q. Say that the edge e = {a,b} is *missing* at (a,s) if s_e = q, and at (b,s) if s_e = 1. The graph G⁺ consists of d disjoint copies {1,…,d} × W (*internal* vertices) and, for every x = (u,s) ∈ W and every edge e = {u,w} missing at x, one *external* vertex [x,e] joined to (1,x),…,(d,x). Put f(i,(u,s)) = u and f([x,e]) = w.

(1a) G⁺ is simple, d-regular and bipartite, f is a homomorphism. At an internal z the map f: N(z) → N(f(z)) is bijective; at an external z it is constant.

(1b) Over every vertex of G lie d·q^m internal and d·q^{m−1} external vertices. Over every ordered edge of G lie d(q^m − q^{m−1}) edges between internal vertices and 2d·q^{m−1} edges with an external end. So all vertex fibres have equal size, all edge fibres have equal size, and the share of external vertices is 1/(q+1).

(1c) *Vanishing lemma: f_#ψ = 0 for every circulation ψ on G⁺.* Proof. The d edges at an external vertex z all lie over the same edge of G, so together they contribute ±Σ_{z'} ψ(z,z') = 0. It remains to treat internal edges. Fix e = {a,b} and 1 ≤ t < q, and let Z be the set of all vertices (i,(u,s)) and [(u,s),e'] with s_e ≤ t. The edges leaving Z are exactly the internal edges from (i,(a,s)) with s_e = t to (i,(b,s+1_e)). The total flow out of a finite set is 0. Summation over t gives f_#ψ(a,b) = 0. ∎

**Step 2 (limit).** G_1 = K_{d,d}, G_{n+1} = G_n⁺ with q = q_n ≥ 2 and Σ 1/q_n < ∞, f_n: G_{n+1} → G_n the map above. J = lim← V(G_n) is compact and metrizable. By (1b) the uniform measures on V(G_n) and on E(G_n) are compatible and define Borel probability measures λ on J and η on J×J. η is symmetric with both marginals λ. It is concentrated on the closed set E = {(x,y): (x_n,y_n) ∈ E(G_n) for all n}. λ has no atoms, since |V(G_n)| → ∞. A_∞ and B_∞, the preimages of the two classes of K_{d,d}, are clopen of measure 1/2, and E joins only A_∞ with B_∞.

**Step 3 (no circulation, no cycle).** *Let α be a finite signed Borel measure on J×J, concentrated on E, antisymmetric, with zero marginals. Then α = 0.* Indeed α_n(u,v) = α{x_n = u, y_n = v} is a circulation on G_n, and α_n = f_{n#}α_{n+1} = 0 by (1c). So α vanishes on an algebra that generates the Borel sets. ∎ In particular E has no cycle at all: the unit flow around a cycle x⁰,…,x^{k−1} (k ≥ 3, distinct points) would be a non-zero α.

**Step 4 (regularity; this is the repair).** *Let (G_n,f_n) be a proper sequence of d-regular graphs (homomorphisms f_n: G_{n+1} → G_n with vertex fibres of equal size and edge fibres of equal size; J, λ, η, E as in Step 2), and let U_{n+1} be the set of those z ∈ V(G_{n+1}) at which f_n: N(z) → N(f_n(z)) is not bijective. If Σ |U_{n+1}|/|V(G_{n+1})| < ∞, then there is an E-invariant Borel set Ω with λ(Ω) = 1 such that every x ∈ Ω has exactly d neighbours in E, and*

  η(S) = (1/d) ∫_Ω |{y : (x,y) ∈ E∩S}| dλ(x) for every Borel S.

Proof. Let U_{n+1}^{(r)} be the set of vertices at distance at most r from U_{n+1}. It has at most (1+d+…+d^r)|U_{n+1}| elements. Let Ω be the set of x such that for every r one has x_{n+1} ∉ U_{n+1}^{(r)} for all sufficiently large n. Ω is Borel, and λ(Ω) = 1 by Borel–Cantelli. If (x,y) ∈ E then y_{n+1} is a neighbour of x_{n+1}, so x ∈ Ω implies y ∈ Ω. For x ∈ Ω there is n_0 such that N(x_{n+1}) → N(x_n) is bijective for all n ≥ n_0. Hence y ↦ y_n is a bijection of the set of E-neighbours of x onto N(x_n) for n ≥ n_0, and x has exactly d neighbours. For the formula let S = {x_m = u, y_m = v} with (u,v) ∈ E(G_m). Let h_n(x) be the number of elements of N(x_n) over v if x_m = u, and 0 otherwise. Then 0 ≤ h_n ≤ d, h_n(x) equals the integrand for n ≥ n_0(x), and ∫h_n dλ = |E(G_n)| / (|E(G_m)|·|V(G_n)|) = d·η(S) for every n ≥ m, because all edge fibres have equal size. Dominated convergence gives the formula for these S. For boxes S the integrand is a limit of the h_n, hence measurable; by the usual λ-system argument it is measurable for all Borel S. Both sides are then finite measures in S that agree on boxes, so the formula holds for all Borel S. ∎

In 4.1 the set U_{n+1} consists of the external vertices, with share 1/(q_n+1); the hypothesis holds. This is the only place where Σ 1/q_n < ∞ is used.

**Step 5 (measure preserved).** If θ: C → D is a Borel bijection between Borel subsets of Ω with graph in E, then λ(C) = d·η(graph θ) = d·η(graph θ⁻¹) = λ(D), by Step 4 and the symmetry of η.

**Step 6 (no perfect matching).** Let M ⊂ E ∩ (A_∞×B_∞) be measurable (for the completion of η; equivalently, the map from a vertex to its partner is λ-measurable), with exactly one M-edge at almost every vertex. Put α(S) = η(S∩M) − η(S)/d for S ⊂ A_∞×B_∞ and extend α antisymmetrically. By Step 4 and the symmetry of η both marginals of α vanish. By Step 3, 1_M = 1/d η-almost everywhere on A_∞×B_∞, which is impossible for d ≥ 2. ∎ (The same proof excludes measurable k-factors for 0 < k < d.)

**Step 7 (intervals).** Ω∩A_∞ and Ω∩B_∞ are standard Borel spaces with non-atomic measures of mass 1/2. By the isomorphism theorem there are Borel isomorphisms θ_A onto [0,1] and θ_B onto [2,3] that carry 2λ to Lebesgue measure. The image of E∩(Ω×Ω)∩(A_∞×B_∞) under θ_A×θ_B is a Borel subset of [0,1]×[2,3]. In it every point of either interval has exactly d neighbours, and there is no Lebesgue measurable perfect matching, even after null sets are discarded. For d = 3 this is the answer to the question. ∎

### 4.2 The text, item by item (Theorem 1.2)

Notation of the text: K = |Ori(G_n)|, N = N_n, c = N^K − (N−1)^K.

| Place | Claim | How checked | Result |
|---|---|---|---|
| p. 3 | a perfect matching gives a bounded non-zero circulation (d−1 on M, −1 off M) | row and column sums; antisymmetric extension | correct, but needs exact d-regularity of the limit |
| Lemma 2.1 (1) | another coupling on R gives a non-zero antisymmetric circulation measure β | all marginals of β computed, for S ⊂ A and for S ⊂ B: each is λ(S) − λ(S) = 0 | correct |
| Lemma 2.1 (2) | no deterministic coupling, if η is not deterministic | from (1) | correct |
| Lemma 2.2 | circulation ⇔ orthogonal to bounded potentials | ∫(f(x)−f(y))dα = ∫f dα¹ − ∫f dα²; a bounded potential has bounded f | correct |
| p. 9 | λ and η are well defined | conditions (1), (2) and the homomorphism property; compactness gives σ-additivity | correct |
| p. 9 | η_x is well defined for every x ∈ J | at an external x_{n+1} the values at levels n and n+1 contradict each other | **false**; true for a.e. x in the construction after Step 4 |
| Lemma 3.1 (1)–(5), (7) | basic properties | directly | correct |
| Lemma 3.1 (6), (8) | d-regularity; disintegration | counterexample, 4.3 | **false in general**; repaired by Step 4 |
| Lemma 3.3, main part | α = 0 if both marginals of the variation of α are absolutely continuous with respect to λ | see below the table | correct |
| Lemma 3.3, last sentence | E(G) contains no pmp perfect matching | counterexample, 4.3 | **false in general**; true if in addition Σ (share of bad vertices) < ∞ |
| Lemma 4.2 | (1)–(5) | over v the vertex (u,(a_O)) has the only candidate (v,(a_O − O(u,v))); for each O exactly N−1 pairs in [N]² have the prescribed difference | correct |
| p. 13, edge rule kd² − i = jd − ℓ | bijection between free ends; each (x,j) gets d distinct copies | both sides run once through 0,…,rd²−1, r = d − deg x; a double edge would force d² to divide a non-zero number ℓ'−ℓ of absolute value less than d | correct; G_{n+1} is simple and d-regular |
| p. 13, properness | equal fibres | vertex fibre d²(N^K + c); edge fibre d²(N−1)^K + 2d²c = d²(N^K + c) | correct |
| p. 14 | the share of bad vertices is at most 2^{−n} | bad internal ones: share ≤ 2K/N; counting edges, there are at most as many external as bad internal vertices; 4K/N = 2^{−n} | correct |
| p. 13, last line of the paragraph on properness | the limit is d-regular | relies on Lemma 3.1 (6) | **argument missing**, supplied by Step 4 |
| p. 14 | conditions (1), (2) of Lemma 3.3 hold | the potential changes by ±1 on internal edges and by 0 on external edges | correct |
| p. 14 | no circulation ⇒ essentially acyclic | not proved in the text. Standard: colour the k-cycles with countably many colours so that intersecting cycles get different colours (Kechris–Solecki–Todorčević); one colour class of positive measure carries a unit flow. Step 3 gives more: no cycles at all | correct |

*Main part of Lemma 3.3, derivation.* Suppose α ≠ 0. Take ε such that λ(S) ≤ ε implies |α|(S×J ∪ J×S) < ‖α‖/3. The cylinder partitions generate the Borel sets, so Σ_{(u,v)} |α{x_n=u, y_n=v}| increases to ‖α‖. Let O(u,v) be the sign of α{x_n=u, y_n=v}. It is antisymmetric (choose signs antisymmetrically where the value is 0; there are no loops), and ∫O(x_n,y_n)dα > 2‖α‖/3 for all large n. The potential p_O(x_{n+1}) − p_O(y_{n+1}) has α-integral 0. It equals O(x_n,y_n) except on bad edges, where the difference is at most 2. Bad edges lie in S×S, where S is the set of x with bad x_{n+1}, and λ(S) ≤ ε. So 0 > 2‖α‖/3 − 2‖α‖/3 = 0, a contradiction. ∎

*Step 4 applied to the text.* A vertex of G_{n+1} that is not bad is internal and has degree d inside its copy of F_n, so f_n is bijective on its neighbours. Thus U_{n+1} is contained in the set of bad vertices, whose share is at most 2^{−n}, which is summable. This closes the gap with the parameters of the text.

*The vanishing lemma holds for the graphs of the text for every N_n ≥ 2.* All neighbours of (x,j) lie over f(x), so external edges contribute 0. For the internal part I(u,v) of f_#ψ and every orientation O, Σ O(u,v)I(u,v) = Σ (p̄_O(z) − p̄_O(z'))ψ(z,z') = 0. The choice O = sign I gives I = 0. Consequently Lemma 3.3 and the hypothesis |α|¹, |α|² ≪ λ can be dispensed with for this construction.

### 4.3 Why the repair is necessary

*Counterexample to Lemma 3.1(6), (8) and to the last sentence of Lemma 3.3.* Let d ≥ 2, G_1 = K_{d,d}, and let G_{n+1} be the disjoint union, over all unordered edges {a,b} of G_n, of a copy of K_{d,d} whose sides are mapped to a and to b. All vertex fibres have d² elements, all edge fibres have d² elements, and all graphs are bipartite and d-regular, so the sequence is proper. For every orientation O of G_n the function equal to O(a,b) on the side over a and to 0 on the side over b is a potential without any bad vertex, so Lemma 3.3 applies. But all neighbours of x_{n+1} lie over one neighbour of x_n. Hence every point of J has exactly one neighbour: the limit graph is 1-regular and is itself a measure-preserving perfect matching.

*The construction of the text itself fails with slowly growing N_n.* Take N_n = n·|Ori(G_n)|. The share of bad vertices is at most 4/n → 0, so all hypotheses of Lemmas 3.1 and 3.3 hold. The events "x_{n+1} is external" are independent (the share of external vertices is the same in every fibre), with probability at least 1/(2n+1). So almost every x has infinitely many external coordinates and therefore exactly one neighbour. Again the limit is a perfect matching almost everywhere.

So the size of N_n is needed precisely for regularity, where the text does not use it. For the absence of circulations, where the text does use it, any N_n ≥ 2 suffices.

### 4.4 The other theorems (not needed for N195)

- *Theorem 1.4.* Lemma 3.3 (or the vanishing lemma, applied after identification of twins) shows that η is the only coupling on E(G). The assertion that all η_x are atomless needs the repair: for a.e. x there is n_0 such that for n ≥ n_0 every neighbour of x_n has exactly two preimages in N(x_{n+1}). The uniform measures on N(x_n), n ≥ n_0, are then compatible and define η_x. Its atoms have mass at most 1/deg(G_n) → 0. The disintegration formula follows as in Step 4. Valid after repair.
- *Theorem 1.5.* The proof of Claim 4.3 uses that f_n is bijective on the neighbours of every internal vertex. With the definition on p. 13 ((x,j) goes to the m-th neighbour, m ≡ j mod d) this fails: if x has one missing neighbour w_0, then d²−d of the d² copies of x get two neighbours over some w ≠ w_0 and none over w_0. Repair: let f_n(x,j) be the ⌈j/d⌉-th *missing* neighbour of x. By the edge rule every copy (i,x) is then joined to exactly one external vertex over each missing neighbour. The fibre sizes do not change, and Theorem 1.2 is not affected. In the proof of the claim, two edges at an internal vertex outside X_{n+1} must be joined whenever their images are, also when both are external; the text omits this case. After that the claim, the Borel–Cantelli argument on p. 16 and the transfer of circulations are correct. Freeness follows because the trails of a reduced word form a non-backtracking walk in a forest. The reduction of odd d to d+1 is correct. Valid after repair.
- *Corollary 1.6.* A balanced orientation is a ±1-valued antisymmetric circulation; correct given Theorem 1.5.

## 5. Quoted results

- L. Lovász, Flows on measurable spaces, Geom. Funct. Anal. 31 (2021), 402–437, Lemma 4.2 (circulations and potentials): refereed; the text gives the proof, which I checked. The added word "bounded" is needed.
- Hahn decomposition, absolute continuity, Borel–Cantelli, extension of measures from clopen sets: standard, hypotheses satisfied.
- Existence of a disjoint family of cycles of positive measure: used tacitly on p. 14; covered by Kechris–Solecki–Todorčević, Adv. Math. 141 (1999), 1–44. Not needed after Step 3.
- Isomorphism theorem for non-atomic standard probability spaces (Kechris, Classical Descriptive Set Theory, Theorem 17.41): needed only for the passage to [0,1] and [2,3].
- For the Borel version only the bibliographic data were confirmed: A. Marks, J. Amer. Math. Soc. 29 (2016), 579–600; Conley, Jackson, Marks, Seward, Tucker-Drob, J. Eur. Math. Soc. 22 (2020), 877–892.

## 6. Computations

The proof uses no computation. The following own programs (folder `/tmp/sc/r195B/`; integer arithmetic; `t1`–`t4` by complete enumeration, `t5`–`t7` at random points) served as tests only.

| Program | Test | Result |
|---|---|---|
| `t1` | G_{n+1} of the text enumerated for C_4 with all 16 orientations and for K_{3,3} with 3 to 10 orientations (up to 6.7 million vertices) | Lemma 4.2, simplicity, regularity, equal fibres, bound for bad vertices: all exact. The map of p. 13 is not bijective at many internal vertices; the corrected map is bijective at all |
| `t2` | first counterexample of 4.3, d = 2, 3, 4 | confirmed |
| `t3` | own G⁺ for C_4 (q ≤ 12) and K_{3,3} (q = 2, 3; 472 392 vertices) | (1a), (1b) exact. The largest share of a fixed edge of K_{3,3} in a perfect matching of G⁺, computed as an exact optimum, is 1/3, as (1c) predicts |
| `t4` | f_#ψ for the graphs of the text | exactly 0 when the orientations used span all antisymmetric functions; non-zero values occur in control runs where they do not |
| `t5` | random points of G_n, d = 3, n ≤ 40 | with summable 1/q_n the balls of radius 4 become 3-regular trees (share 0.997 at level 7) and the limit degree tends to 3; with q_n = 2 or q_n = n+1 the degree collapses to 1 |
| `t6` | 107 745 cycles in G_2,…,G_6, d = 3 | the unit flow of every cycle is mapped to 0 |
| `t7` | Claim 4.3 with the corrected f_n, d = 4, 25 600 trails | colours, ends and lifting as claimed |

## 7. Attempts to refute

- The general lemmas used for regularity were refuted (4.3); the theorem was not.
- *Lyons–Nazarov, Remark 2.6* (expansion implies a measurable perfect matching): no conflict. The hypothesis there, expansion of all sets of measure at most 1/2, already fails for A_∞. One-sided expansion fails as well: the set {x ∈ A_∞ : s_e(x_{n+1}) ≤ q_n/2} has measure about 1/4, and its set of neighbours is larger only by O(1/q_n).
- *Hyperfinite graphs of odd degree* have measurable perfect matchings (Bowen–Kun–Sabok, arXiv:2106.01988): no conflict, since a 3-regular acyclic measure-preserving graph has cost 3/2 and is not hyperfinite.
- *Almost perfect matchings* must exist, and they do: a perfect matching of G_n lifts to a measurable matching that misses measure at most (d+1)Σ_{k≥n} 1/(q_k+1). These matchings do not converge, because every perfect matching of G_{n+1} is exactly equidistributed over the edges of G_n.
- *Degenerate cases.* For d = 1 the function d·1_M − 1 vanishes and the proof gives nothing, as it must. For d = 2 the result agrees with Laczkovich (1988).
- *Null sets.* The statement of Step 3 holds on all of J, so no exceptional set can hide a circulation. Only the degree needs an exceptional null set, and Step 4 makes it invariant.

## 8. Misprints and repairs

1. **p. 13, "the assumptions of Lemma 3.1 hold, and the limit is a d-regular graphing"**: replace the reference to Lemma 3.1(6) by Step 4 above, with U_{n+1} contained in the set of bad vertices.
2. **pp. 9–10, Lemma 3.1(6), (8) and the definition of η_x**: add the hypothesis of Step 4 and define η_x for x ∈ Ω only, as the uniform measure on the d neighbours. For growing degrees replace "bijective" by "each neighbour has deg(G_{n+1})/deg(G_n) preimages".
3. **pp. 11–12, last sentence of Lemma 3.3 and its proof**: "since the degree of G_n is at least two" does not imply that η is not deterministic. Add the same hypothesis.
4. **p. 13, "to the m-th neighbor of x, where j ≡ m mod d"**: read "of f(x) in G_n" (enough for Theorem 1.2); for Theorem 1.5 read "to the ⌈j/d⌉-th missing neighbour".
5. p. 15, proof of Claim 4.3: "If there is no such path then v ∈ X_{n+1}" is not correct when both edges of a pair are external; join them at v.
6. p. 14, "Every measure η_x is atomless … for every n": for almost every x and all n ≥ n_0(x).
7. p. 12, first display: 2|α|(S) = 0 should read 2|α|(S×J ∪ J×S) > 0.
8. p. 8, proof of Lemma 2.2: the marginals α¹ and α² are interchanged (compare the definition on p. 6).
9. p. 7, proof of Lemma 2.1: "for every Borel S ⊆ A×B" should read "for every Borel S contained in one of the three sets".
10. p. 6 against p. 10: the factor 1/2 in the definition of the edge measure is not used in Lemma 3.1; p. 8: |Ori(G)| = 2^{number of unordered edges}, whereas E(G) elsewhere denotes ordered pairs. Both harmless.
11. p. 15, positivity of λ(X): the bound 1 − 2^{−n} is not enough for a direct union bound over n ≥ 1; the share of external vertices is in fact at most 2^{−n−2}, so λ(X) ≥ 3/4.

## 9. Later events and searches

- No journal version found (arXiv, Crossref by title and by author, zbMATH, two citation databases, web search, 22 December 2026). zbMATH lists only the preprint. No erratum, withdrawal or criticism found. The author presented the result again in a seminar talk in Ljubljana on 29 May 2026.
- G. Kun, L. M. Tóth, Graphings with few circulations, arXiv:2512.17071 (18 December 2025), extends the method. Its Lemma 2.2 repeats the false general statement of Lemma 3.1(6), so it needs the same added hypothesis; the paper mentions a summability condition of this kind. I did not check that paper.
- The theorem is used as established in, among others, arXiv:2408.09597 (Bowen, Conley, Weilacher), arXiv:2501.17445 (Berlow, Bernshteyn, Lyons, Weilacher), arXiv:2502.15347 (survey by Grebík and Vidnyánszky), arXiv:2606.01684 (Yu, Zhang, Zhou) and arXiv:2606.11558 (Bernshteyn, Bowen, Weilacher). The last says that the case of odd degree "was recently settled" by this preprint. All cite the arXiv version.

## 10. What was not checked

- The proofs of the refereed papers on the Borel version, and the historical and bibliographic remarks of the introduction.
- The statements quoted in Sections 1 and 5 of the preprint from other work (Thornton; Csóka–Lippner; Joseph; Bencs–Hrušková–Tóth; Abért–Weiss).
- The remark after Lemma 3.3 on counting bad edges instead of bad vertices; it is not used.
- Theorems 1.4 and 1.5 and Corollary 1.6 were checked by hand to the extent described in 4.4; they are not needed for N195.
