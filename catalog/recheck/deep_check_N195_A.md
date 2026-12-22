Curated by Paata Ivanisvili

# N195, reader A: complete reading of G. Kun, "The measurable Hall theorem fails for treeings" (arXiv:2106.02013v3)

Date: Tuesday, 22 December 2026, 07:47 Pacific time.

## 1. Verdict

**VALID AFTER REPAIR, for Theorem 1.2 (every d >= 2, in particular d = 3):** there is a d-regular, acyclic, measurably bipartite Borel graph that preserves a probability measure and on which every integrable antisymmetric circulation is zero almost everywhere; hence it has no measurable perfect matching, not even after discarding a null set. This answers the measurable version of the question of N195 for 3-regular graphs negatively, in the setting of the question (Section 3).

**The repair.** Lemma 3.1(6), Lemma 3.1(8) and the last sentence of Lemma 3.3 are false in the generality in which version 3 states them; a counterexample is in 4.6. The proof of Theorem 1.2 uses them to conclude that the limit graph is d-regular and that its edge measure is not a deterministic coupling. For the sequence that is actually constructed both facts are true almost everywhere: this follows from the Borel–Cantelli lemma and the estimate of the bad vertices that is already in the paper (4.6, 4.8). The argument was in version 2 (p. 7) and was lost in version 3. After this repair no gap remains.

**Second proof of the key step.** The error estimate in Lemma 3.3 can be replaced by an exact identity (4.9), which I found while testing the lemma. It does not need absolute continuity, epsilon or Hahn decomposition, and it confirms the theorem independently of Lemma 3.3.

**Sections needed for d = 3:** Section 2 (Lemmas 2.1, 2.2), Section 3 (Lemmas 3.1, 3.3), Section 4 up to the end of the proof of Theorem 1.2 (Construction 4.1, Lemma 4.2). These were read completely and every statement was derived again. Theorems 1.4, 1.5 and Corollary 1.6 are not needed; I read them too, remarks are in Sections 8 and 10.

## 2. Source read

arXiv:2106.02013v3 [math.CO], 10 October 2024, 19 pages, PDF md5 `e108e3ac807a16fc190c5feb474335c7` (identical with the supplied copy); TeX source `HFTfinal.tex`, md5 `21977fc633d193b0d54e97a5a41e3d78`. Earlier versions: v1, 3 June 2021, and v2, 21 June 2022, 9 pages each; I used them only for comparison. The abstract page shows no withdrawal and no journal reference. The paper contains no computer-assisted part and no disclosure of automated assistance.

## 3. Match with the question

**Question** (Lyons–Nazarov, Section 1): "suppose that the bipartite graph has its two parts equal to [0,1] and [2,3], with edge set a Borel subset of [0,1] x [2,3]. If the graph is regular, must it have a Borel perfect matching? [...] However, it is still open whether there is a measurable version of König's theorem for 3-regular graphs."

**What the theorem gives.** A graph G on a compact space J = J_A ∪ J_B (clopen bipartition) with an atomless probability measure λ, λ(J_A) = λ(J_B) = 1/2. G is acyclic, its edge set is closed, λ is invariant, almost every vertex has degree d, and no measurable matching covers almost every vertex. The paper does not carry out the passage to intervals. It is routine; here it is for d = 3.

1. *Regular everywhere.* Let J_0 be the set of all x whose component contains only vertices of degree 3. Its complement is the saturation of a null set, hence Borel and null (4.6). Put A_0 = J_A ∩ J_0 and B_0 = J_B ∩ J_0.
2. *Intervals.* Let C ⊂ [0,1] be the Cantor set. By the isomorphism theorem for atomless standard probability spaces (Kechris, *Classical Descriptive Set Theory*, 17.41) there are Borel isomorphisms φ: A_0 → [0,1] \ C and ψ: B_0 → [2,3] \ (2+C) that carry 2λ to Lebesgue measure.
3. *Null set.* Let V_0, V_1 be the two classes of the 3-regular tree. Identify C with C x V_0 and 2+C with C x V_1 by Borel isomorphisms, and join (c,v) to (c,w) if vw is an edge of the tree.
4. *Result.* The image of E(G) ∩ (A_0 x B_0) together with the edges of item 3 is a Borel set E_3 ⊂ [0,1] x [2,3]. Every point of [0,1] and every point of [2,3] has exactly three neighbours, the graph is acyclic, and it preserves Lebesgue measure.

*Meaning of "measurable".* E_3 is a planar null set, so every subset of it is planar measurable. The meaningful notion is that the map m which sends s to its partner is Lebesgue measurable. The conclusion is then: **there is no Lebesgue measurable m, defined almost everywhere on [0,1] and injective, with (s, m(s)) ∈ E_3 for almost every s.** It is enough to exclude matchings that cover almost all of one side, because by invariance such a matching covers almost all of the other side. This is stronger than the non-existence of a perfect matching everywhere, and it contains the Borel version.

*Range.* The question asks for d = 3; the theorem covers all d >= 2. The measure is invariant, which is an extra property of the example and not a restriction of the answer. Nothing in the question remains uncovered.

*Remark (own).* The isomorphism theorem can be avoided. All fibres of f_n have the same size, so the classes of G_n can be represented by nested intervals of length 2/|V(G_n)| in [0,1] and in [2,3]. The coding maps J_A → [0,1] and J_B → [2,3] are continuous, onto, injective outside countable sets, and carry 2λ to Lebesgue measure. The image of E(G) ∩ (J_A x J_B) is the intersection over n of the unions of the closed boxes I_u x I_v, (u,v) ∈ E(G_n). So it is a **compact** set K ⊂ [0,1] x [2,3]. Almost every horizontal and vertical section of K has exactly three points, and K contains no measurable matching in the above sense.

## 4. The proof, item by item

Conventions: E(H) is the set of ordered pairs of adjacent vertices; N(v) is the set of neighbours of v; an orientation of H is an antisymmetric map O: E(H) → {1,-1}, and Ori(H) is the set of all orientations. For the step from G_n to G_{n+1} write r = |Ori(G_n)|, N = N_n = r 2^(n+2), Δ = N^r - (N-1)^r. "Circulation" means antisymmetric circulation. For a signed measure α on J x J the marginals are α^1(S) = α(S x J), α^2(S) = α(J x S).

The objects: finite graphs G_n and homomorphisms f_n: G_{n+1} → G_n. The sequence is *proper* if every G_n is bipartite and regular of degree at least 2, all fibres of f_n over vertices have the same size, and all fibres over edges have the same size. J is the set of sequences x = (x_n) with f_n(x_{n+1}) = x_n. G joins x and y if x_n and y_n are adjacent for every n. λ{x_n ∈ S} = |S|/|V(G_n)| and η{(x_n,y_n) ∈ Q} = |Q ∩ E(G_n)|/|E(G_n)|.

**4.1 Lemma 2.2 (potentials). Correct.** For bounded measurable f, ∫(f(x) - f(y)) dα = ∫ f dα^1 - ∫ f dα^2. This vanishes for all such f if and only if α^1 = α^2 (take indicator functions).

**4.2 Lemma 2.1 (a second coupling gives a circulation). Correct.** Let α ≠ η be a coupling of λ with itself, concentrated on R ⊂ A x B ∪ B x A. Exchanging A and B if necessary, α ≠ η on A x B. Let α' be the symmetric measure that equals α on A x B. Its first marginal is α((S∩A) x J) + α(J x (S∩B)) = λ(S), so it is a symmetric coupling. Put β = η - α' on A x B and β = α' - η on B x A. Then β is antisymmetric and not 0; both marginals vanish, because on each of A and B they are differences of the marginals of η and α'. Moreover |β| <= α' + η, so |β| has absolutely continuous marginals; the paper does not say this, but Lemma 3.3 needs it.

**4.3 Construction 4.1 and Lemma 4.2. Correct.** Vertices of F are x = (u,p), u ∈ V(G), p ∈ [N]^Ori(G). For a neighbour v of u the only possible neighbour of x over v is (v, q) with q_O = p_O - O(u,v), and it exists if and only if all q_O lie in [N]. Hence:
- the degree is at most d, and it is d if no p_O is 1 or N; at most (2r/N)|V(F)| vertices violate this (union bound);
- for each O exactly N-1 values p_O are admissible for a given edge (u,v), so |f^(-1)(u,v) ∩ E(F)| = (N-1)^r;
- exactly Δ vertices over u have no neighbour over v.

**4.4 The graph G_{n+1} and the map f_n. Correct.** G_1 = K_{d,d}, F_n = F(G_n, N_n). G_{n+1} consists of d^2 copies of F_n (internal vertices (i,x), i ∈ [d^2]) and of external vertices (x,j), j ∈ [d(d - deg x)]; (i,x) and (x,j) are joined if k d^2 - i = j d - l for some k ∈ [d - deg x], l ∈ [d]. Let x have degree less than d in F_n and put t = k d^2 - i = j d - l. Then t runs through 0, ..., d^2(d - deg x) - 1, once as (k,i) and once as (j,l). So the copy (i,x) gets exactly one external neighbour (x,j) with (k-1)d < j <= kd for every k in [d - deg x], and every external vertex gets d different internal neighbours. G_{n+1} is simple and d-regular.

*Fibres.* The external vertex (x,j) is mapped to the m-th neighbour of f(x), m ≡ j mod d. So for every x and every neighbour v of f(x) exactly d - deg x external vertices lie over v. Summing (5) of Lemma 4.2 over the d neighbours of u gives Σ_{x over u} (d - deg x) = dΔ. Therefore:
- vertices over v: d^2 N^r + d · dΔ = d^2 (N^r + Δ);
- edges over (u,v): d^2 (N-1)^r (both ends internal) + d^2 Δ (end over v external) + d^2 Δ (end over u external) = d^2 (N^r + Δ).

Both numbers are constant. f_n is a homomorphism, so G_{n+1} is bipartite, and the sequence is "proper".

**4.5 Lemma 3.1(1)–(5), (7). Correct.** J is a compact subset of a product of finite sets, and E(G) is closed. The projections J → V(G_n) are onto. The cylinder sets {x_n ∈ S} and {(x_n,y_n) ∈ Q} form algebras of clopen sets, and the values prescribed for λ and η do not depend on the level: this is exactly the constancy of the fibres, together with the fact that f_n maps edges to edges. Finitely additive functions on an algebra of clopen compact sets extend uniquely to measures. η is symmetric. It gives measure 0 to each of the countably many sets {(x_n,y_n) ∉ E(G_n)}, so it is concentrated on E(G). Its marginals are λ because G_n is regular. The bipartition of G_1 = K_{d,d} gives J = J_A ∪ J_B with measures 1/2. λ is atomless because |V(G_n)| → ∞.

**4.6 Lemma 3.1(6), (8). False as stated; repaired for the sequence of the proof.**

*Counterexample.* Let G_1 = K_{d,d}, d >= 2. Let G_{n+1} be the disjoint union, over the undirected edges e = {a,b} of G_n, of copies of K_{d,d} with sides {(e,a,i)} and {(e,b,i)}, i ∈ [d], and let f_n(e,a,i) = a. All fibres over vertices and over edges have d^2 elements, so the sequence is proper and every G_n is d-regular. But the neighbours of (e,a,i) all lie over the single vertex b. So in the limit every vertex x has exactly **one** neighbour, namely y with y_n = b_n, where x_{n+1} = (e_n, x_n, i_n) and e_n = {x_n, b_n}: the limit is a perfect matching and not a d-regular graphing, and η is a deterministic coupling. The formula for η_x is inconsistent: {y : y_n = b} gets mass 1/d at level n and mass 1 at level n+1. With p_O(e,a,i) = O(a,b)/2 there are no bad edges at all, so the hypotheses of Lemma 3.3 hold as well, while E(G) is a measure-preserving perfect matching. This contradicts the last sentence of Lemma 3.3.

*The same defect in the paper's sequence.* At an external vertex x_{n+1} the map f_n sends all d neighbours to one vertex. So η_x is not defined by the printed formula on a set of positive measure (for d = 3 external vertices already have measure 0.105 at the first step), and the sentence "holds for every cylinder set S" in the proof of (6) confuses the degree in G_n with the degree in the limit.

*Repair.* Let B_n ⊂ V(G_{n+1}) be the set of external vertices and of internal vertices with an external neighbour. By 4.8, |B_n| <= 2^(-n) |V(G_{n+1})|, that is, λ{x : x_{n+1} ∈ B_n} <= 2^(-n). By Borel–Cantelli, for almost every x there is n_0(x) with x_{n+1} ∉ B_n for all n >= n_0(x).
- If v ∉ B_n, then v = (i,x') with deg x' = d, and f_n maps N(v) bijectively onto N(f_n(v)). Hence for almost every x and all n >= n_0(x) the projection N_G(x) → N(x_n) is a bijection (lift a neighbour of x_n step by step; two neighbours that agree at level n agree at all higher levels). So **deg_G(x) = d almost everywhere**. Always deg_G(x) <= d, since d+1 different neighbours would be separated at some level.
- Let S = {(x_m,y_m) ∈ Q} and let deg^S(x) be the number of y with (x,y) ∈ S ∩ E(G). For every n >= m, η(S) = ∫ (1/d) #{v ∈ N(x_n) : (x_n,v) lies over Q} dλ(x). The integrand is at most 1, and it equals deg^S(x)/d as soon as n >= max(m, n_0(x)). By dominated convergence η(S) = (1/d) ∫ deg^S dλ for cylinder sets, hence for all Borel sets. This is (6), and also (8) with η_x = uniform distribution on N_G(x).
- *Measure preservation.* By symmetry of η, ∫_C deg_D dλ = d η(C x D) = d η(D x C) = ∫_D deg_C dλ for all Borel C, D. So G is a graphing. In particular λ(N(C)) <= d λ(C), saturations of null sets are null, and the components with a vertex of degree less than d can be removed.

**4.7 Lemma 3.3. Main statement correct; the last sentence needs a hypothesis.** Suppose α ≠ 0. Absolute continuity gives ε > 0 with |α|(S x J ∪ J x S) < ||α||/3 whenever λ(S) <= ε. The sums Σ|α{x_n = u, y_n = v}| increase to ||α||; so with O(u,v) = sign α{x_n = u, y_n = v} (ties broken antisymmetrically) we get ∫ O(x_n,y_n) dα > 2||α||/3 for all large n, and n can be taken beyond the threshold that belongs to ε. Let S be the set of x with bad x_{n+1}; λ(S) <= ε. The potential p_O(x_{n+1}) - p_O(y_{n+1}) has integral 0 by 4.1. On E(G) it equals O(x_n,y_n) outside S x J ∪ J x S and differs from it by at most 2 elsewhere. So 0 > 2||α||/3 - 2||α||/3 = 0, a contradiction. The consequence "η is the only coupling concentrated on E(G)" follows from 4.2. "Hence there is no deterministic coupling" requires in addition that η is not deterministic; for the constructed sequence this holds by 4.6, since almost every η_x is uniform on d >= 2 points.

**4.8 Bad vertices. Correct.** The extended potential is constant on the edges between internal and external vertices, so the bad vertices are exactly those in B_n, for every O. Internal bad vertices: at most (2r/N)|V(G_{n+1})|. Counting the edges between external and bad internal vertices shows that there are at most as many external ones. Total: at most (4r/N)|V(G_{n+1})| = 2^(-n)|V(G_{n+1})|. (Sharper: the proportion of external vertices is Δ/(N^r + Δ) <= r/N = 2^(-n-2).) Condition (1) of Lemma 3.3 is clear, since all differences are 1, -1 or 0.

**4.9 Exact form of the key step (own; replaces 4.7).** Change the potential on the external vertices:

q_O(i,x) = p_O(x),   q_O(x,j) = p_O(x) - O(f(x), f_n(x,j)).

All neighbours of (x,j) are copies of the same x. Hence q_O(s) - q_O(t) = O(f_n(s), f_n(t)) for **every** edge (s,t) of G_{n+1}: there are no bad edges.
- *Finite level.* Let φ be a circulation on G_{n+1} and Φ(u,v) = Σ φ(s,t) over the edges above (u,v). Then Σ O Φ = Σ (q_O(s) - q_O(t)) φ(s,t) = 0 for every O ∈ Ori(G_n). Φ is antisymmetric, so O = sign Φ is allowed (ties broken antisymmetrically), and Φ = 0 follows.
- *Limit.* Let α be a finite antisymmetric circulation measure concentrated on E(G), and α_n(u,v) = α{x_n = u, y_n = v}. Then α_{n+1} is a circulation on G_{n+1} whose push-forward is α_n, so α_n = 0 for every n and α = 0.

So the smallness of B_n is needed only for the regularity of the limit (4.6), not for the absence of circulations.

**4.10 Acyclicity. Correct.** The paper says only that a graphing without circulations is a treeing. This is true: if cycles covered a set of positive measure, there would be a Borel maximal family of disjoint k-cycles for some k (Kechris–Solecki–Todorcevic), it would cover positive measure, and unit flows along it would form a circulation. A direct argument from 4.9 shows more, namely that G has no cycle at all. Let x^1, ..., x^k, k >= 3, be a cycle in G. For large n the points x^i_n are different, and then the k edges between consecutive points are different because k >= 3; so some O ∈ Ori(G_n) has O(x^i_n, x^{i+1}_n) = 1 for all i mod k. Adding q_O(x^i_{n+1}) - q_O(x^{i+1}_{n+1}) = 1 around the cycle gives 0 = k.

**4.11 No measurable perfect matching. Correct.** Let M be a measurable matching that covers almost every vertex of J_A; by invariance it covers almost every vertex of J_B. Put φ(a,b) = d-1 on M, φ(a,b) = -1 on the other edges from J_A to J_B, and φ(b,a) = -φ(a,b). At almost every vertex the sum is ±((d-1) - (d-1)) = 0, because the degree is d (here 4.6 is used). So φη is a circulation measure with density of modulus at least 1, which contradicts 4.7 or 4.9. In other words, 4.9 gives d η(M ∩ C) = η(C) for all Borel C ⊂ J_A x J_B; C = M gives η(M) = 0, whereas η(M) = 1/(2d).

## 5. Quoted results

- Lovász, *Flows on measurable spaces*, Geom. Funct. Anal. 31 (2021), 402–437, Lemma 4.2: quoted correctly, refereed; the boundedness of the potential is needed and is added by the author. Proof in 4.1.
- Hahn decomposition, absolute continuity, extension of measures, Borel–Cantelli, dominated convergence: textbook facts.
- Lusin–Novikov (Kechris 18.10): used for the Borel measurability of degrees and saturations. Kechris 17.41 is used only for my transfer to intervals.
- "No circulation implies acyclic" is used without proof or reference; proofs in 4.10.
- Lyons–Nazarov, Marks, Laczkovich, Conley–Kechris, Kechris–Marks are quoted only in the introduction. The Kechris–Marks problem (quoted as Problem 12.6 by the author; Problem 13.6 in the survey version of 9 October 2020) reads: "Let G = (X, G) be a Borel 3-regular graph on a standard Borel space X and let μ be a Borel probability measure on X. Is there a Borel perfect matching almost everywhere?" Theorem 1.2 answers it negatively.

## 6. Computations

The proof uses no computation. As a control I wrote my own programs from the text (`/tmp/sc/r195A/`). The full set Ori(K_{3,3}) has 512 elements and N_1 = 4096, so G_2 cannot be listed. All statements hold with the same proofs if Ori(G_n) is replaced by a list of r orientations; this was tested.
- Lemma 4.2(2)–(5): 36 parameter sets (d = 2, 3, 4; r = 1, 2, 3; N = 2, ..., 5), and once the full Ori(C_4) (r = 16, N = 2, 262144 vertices). Integer arithmetic, no exception.
- G_{n+1} by the printed formula, for 45 parameter sets and two versions of f_n (Section 8, item 7): simple, d-regular, homomorphism, both fibre counts, description and number of the bad vertices. No exception.
- Identity 4.9 on every edge: 36 parameter sets, both versions of f_n. No exception.
- Chains of two steps for d = 3 (|V(G_3)| = 44226) and of three steps for d = 2 (|V(G_4)| = 413952): fibres of the composed maps are constant. Three levels of the nested intervals of Section 3 for d = 3: exactly three boxes in every row and column.
- True first step for d = 3 (rational arithmetic): external vertices 0.105159 <= 1/8, bad internal vertices 0.175852 <= 1/4, together 0.281010 <= 1/2.

## 7. Attempts to refute

- *Degenerate limits.* This led to the counterexample in 4.6. It is excluded for the actual sequence only by the summability of the bad sets, so the repair is a necessary part of the proof.
- *Circulations by linear programming.* For d = 2, 3 and 9 parameter sets I maximized Σ O(f(s),f(t)) φ(s,t) over all circulations with |φ| <= 1 on G_2. The optimum is 0 up to solver accuracy, well below the bound of the paper. This led to 4.9.
- *Perfect matchings of G_2.* For G_1 = K_{3,3}, four orientations that span the dual of the cycle space, and N = 2, 3 (1674 and 7884 vertices), I computed 12 optimal perfect matchings for each graph and each version of f_n, nine of them with weights that favour one edge of K_{3,3}. Each contains exactly 1/3 of every edge fibre, as 4.9 predicts. With one orientation only the share can be 11/21, so the test is sensitive.
- *Consistency with positive theorems.* The example must violate the hypotheses of Lyons–Nazarov (expansion) and of Bowen–Kun–Sabok (hyperfinite, odd degree). It does. The part of one copy of F_n that lies in one class of the bipartition has measure close to 1/(2d^2), and the measure of its neighbourhood is larger by at most 2^(-n-2), so there is no expansion. A d-regular treeing with d >= 3 has cost d/2 > 1 and is not hyperfinite.
- *d = 2.* G_{n+1} is a union of cycles in which the orientation is reversed at every external vertex; this agrees with Laczkovich's 2-regular example.

## 8. Misprints and repairs (pages of v3)

1. **p. 9, definition of η_x; p. 10, Lemma 3.1(6), (8).** False for general proper sequences. Correct text: "Assume in addition that Σ_n |D_n|/|V(G_{n+1})| < ∞, where D_n is the set of v ∈ V(G_{n+1}) for which f_n does not map the uniform distribution on N(v) to the uniform distribution on N(f_n(v)). Then for almost every x the numbers deg_S(x_n)/deg(x_n) are eventually constant for every cylinder set and define η_x, and (6), (8) hold (with 'd-regular' meaning almost everywhere)." In the proof of Theorem 1.2 add D_n ⊂ B_n and |B_n| <= 2^(-n)|V(G_{n+1})|. Proof in 4.6 for constant degree; for variable degree it is the same, with uniform distributions on N(x_n) that are consistent from n_0(x) on.
2. **p. 11, Lemma 3.3, last sentence.** Add "if η is not a deterministic coupling, for example if almost every vertex of G has at least two neighbours". On p. 12 the reference to (8) must be to the corrected (8).
3. p. 12, last display of the proof of Lemma 3.3: "2|α|(S) = 0" should be "2|α|(S x J ∪ J x S) > 0".
4. p. 7, proof of Lemma 2.1: "for every Borel S ⊂ A x B" should be "for every Borel S contained in B x A, in A x B, or in A x A ∪ B x B"; add |β| <= α' + η.
5. p. 8, proof of Lemma 2.2: the marginals are interchanged (∫ f(x) dα = ∫ f dα^1); harmless, since they are equal. "Every potential" should be "every bounded potential".
6. p. 9, condition (1) of "proper": a parenthesis is missing in |V(G_{n+1})|. p. 6 and p. 10: with the convention of p. 6 the edge measure of the graphing is (d/2)η, not dη; harmless.
7. p. 13, definition of f_n: "the m-th neighbor of x" should be "the m-th neighbour of f(x) in G_n". *For Theorem 1.5 only:* Claim 4.3 pulls colours back through f_n and needs f_n to be a bijection N(v) → N(f_n(v)) at every internal vertex v. The printed f_n does not have this property (for d = 4, one orientation, N = 4, a colour is repeated at 216 of 512 internal vertices). It holds if (x,j), (k-1)d < j <= kd, is mapped to the k-th of those neighbours v of f(x) over which x has no neighbour in F_n. The fibre counts of 4.4 are the same, so both choices prove Theorem 1.2.
8. p. 13: "by (5) of Lemma 4.2" means (5) summed over the neighbours, see 4.4.
9. p. 14, last sentence of the proof of Theorem 1.2: add the argument of 4.10.
10. *Not needed here.* p. 15: the bounds 1 - 2^(-n) alone do not give λ(X) > 0, because Σ_{n>=1} 2^(-n) = 1; the sharper bound 1 - 2^(-n-2) of 4.8 gives λ(X) >= 3/4. p. 14, Theorem 1.4: that η_x is atomless uses the false (8); the same repair works, since for good x_{n+1} the map N(x_{n+1}) → N(x_n) is exactly 2-to-1.

## 9. Later events and searches (22 December 2026)

- No newer version, withdrawal, erratum or published criticism found. No journal version in Crossref or in zbMATH (only the preprint entry 900512762, without review). The author's home page lists the paper as an arXiv paper only, and the publication list linked there (file of November 2025) does not contain it.
- Follow-up: G. Kun, L. M. Tóth, *Graphings with few circulations*, arXiv:2512.17071 (18 December 2025). It extends the method. Its Lemma 2.2 repeats Lemma 3.1 of this paper for all "d-proper" sequences, so the counterexample of 4.6 applies to that statement as well.
- The theorem is quoted as established by, among others, Bowen–Weilacher (Proc. Amer. Math. Soc. 151 (2023), 4991–4996; seen in the version arXiv:2112.10222), Bowen–Kun–Sabok (arXiv:2106.01988), Bowen–Conley–Weilacher (arXiv:2408.09597), Berlow–Bernshteyn–Lyons–Weilacher (arXiv:2501.17445), Higgins–Spaas–Tenenbaum (arXiv:2602.05185), Bernshteyn–Bowen–Weilacher (arXiv:2606.11558, Theorem 1.6: "the odd d case was recently settled by Kun") and Bérczi–Imolay–Schweitzer (arXiv:2608.16464). Slides of C. Conley (14 May 2025) state it as "Theorem (Kun, 2025+)". I found no independent proof in the literature.

## 10. What was not checked

- Theorem 1.5 and Corollary 1.6 (free actions, balanced orientations): I followed the argument with the corrected f_n and found no further problem, but they are not part of this verdict. The same holds for Theorem 1.4, for the consequences for local labelling problems, and for Section 5.
- Historical statements of the introduction and the refereed proofs of the Borel version (Marks; Conley–Jackson–Marks–Seward–Tucker-Drob). They are not used.
- The papers in Section 9 were consulted only for the way they quote the result. The review database of the American Mathematical Society was not consulted.
