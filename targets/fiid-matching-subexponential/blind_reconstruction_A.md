Curated by Paata Ivanisvili

# Blind reconstruction A — perfect matchings in graphings of subexponential growth (N196)

Level 1. Of the repository only `blind_statements_A.md` was read (besides the rules file, which lies outside the repository). Final version of 21 December 2026, 22:31 PT.

## 0. Verdicts

| Claim | Verdict | What is proved here | Imported results used |
|---|---|---|---|
| Theorem 1 | **VALID** | complete proof, Sections 1–9 | Gallai–Edmonds theorem; finite Borel colourings of bounded-degree Borel graphs |
| Corollary 2, S with Cay(Γ,S) non-bipartite (both assertions) | **VALID** | complete proof from Theorem 1, Section 10 | Theorem 1 |
| Corollary 2, S with Cay(Γ,S) bipartite (FIID matching) | **VALID** given black box 5 | reduction in Section 10 | black box 5 (statement checked in the source; its proof was not re-derived) |

No correction of the statements is needed. Black boxes 3 and 4 are not used; the parts of them that matter are proved below (Lemmas 1 and 2). Two bibliographic remarks: the published title of the paper in item 3 is *Invariant random perfect matchings in Cayley graphs*; in item 5 the source says "finitely generated group", and "infinite" is implicit.

**Idea.** Look at the Gallai–Edmonds decomposition (D, A, C) of a finite region F of G. Since finite nonempty sets have at least d boundary edges, and non-trivial ones at least d+1, a vertex a ∈ A deep inside F forces the number of vertices of A in B_r(a) to grow *exponentially* in r: every odd cycle near a vertex of A costs some extra boundary, so there must be extra vertices of A to absorb it. This is impossible when G has subexponential growth. So A lives only near the boundary of F. Consequently, along any finite connected set Y, a matching can be changed within bounded distance of Y so that at most one vertex of Y remains uncovered. One-endedness gives superlinear growth, so there are connected sets Y of arbitrarily small density which pass near every vertex of a large tile. Repairing along such sets has summable cost, and the matchings converge.

## 1. Conventions and imported facts

Throughout Sections 1–9, G is a graph as in Theorem 1. It is regular of some degree d. We have d ≥ 3: for d ≤ 1 a connected graph is finite, and for d = 2 an infinite one is a two-way infinite path, which has two ends.

For K ⊂ V(G), ∂K is the set of edges with exactly one end in K, and G[K] is the induced graph; K is *connected* if G[K] is. N(x) is the set of neighbours of x. B_n(x) and S_n(x) are the ball and the sphere of radius n; by transitivity |B_n| and |S_n| do not depend on the centre. For a matching M of a graph (a set of pairwise disjoint edges), U(M) is the set of uncovered vertices, and M(x) is the partner of x, with M(x) = x if x ∈ U(M).

**(GE)** (Gallai–Edmonds; Lovász–Plummer, Theorem 3.2.1, parts (d) and (c), pp. 94–95; wording checked in the text of the book.) Let H be a finite graph, D = D(H) the set of vertices missed by at least one maximum matching of H, and A = A(H) the set of vertices outside D with a neighbour in D. Then
- (GE1) every maximum matching M of H contains a near-perfect matching of every component of H[D]. So every component of H[D] contains at most one vertex of U(M); and U(M) ⊂ D by the definition of D.
- (GE2) every nonempty A' ⊂ A has neighbours in at least |A'|+1 components of H[D] ("positive surplus").

**(Berge)** If a matching of a finite graph is not maximum, it has an augmenting path; switching along the path covers two more vertices and uncovers none. So every matching M_0 of H can be replaced by a maximum matching M_1 of H with U(M_1) ⊂ U(M_0).

**(KST)** A Borel graph with bounded degrees has a Borel proper colouring with finitely many colours. (Black box 2 gives Δ+1 colours. I checked its wording only through the verbatim quotation of Proposition 4.6 in Bernshteyn–Conley, *Equitable colourings of Borel graphs*, Theorem 1.2. Only finiteness is used.)

**Measure.** Let E be the equivalence relation "same component" of 𝒢. By the definition of a p.m.p. graphing, the finite measures C ↦ ∫#{y : (x,y) ∈ C} dμ(x) and C ↦ ∫#{x : (x,y) ∈ C} dμ(y) on the Borel subsets C of 𝒢 agree on the sets 𝒢 ∩ (A×B). These form a π-system which generates the Borel sets and contains 𝒢, so the two measures are equal. Hence every injective Borel map with graph inside 𝒢 preserves μ, and so does every injective Borel map with graph inside E (it is piecewise a composition of such maps). The usual consequences are:
- (M1) the E-saturation of a null set is null;
- (M2) if Q ⊂ E is a Borel equivalence relation with finite classes and f ≥ 0 is Borel, then ∫f dμ = ∫ |[x]_Q|^{-1} Σ_{y∈[x]_Q} f(y) dμ(x). So an inequality Σ_L f ≤ Σ_L g valid for every class L gives ∫f ≤ ∫g.

**Reduction.** Let X_0 be the set of x whose component is isomorphic to G. By transitivity of G and a compactness argument, x ∈ X_0 if and only if for every n the ball of radius n around x is isomorphic, as a rooted graph, to B_n(o). So X_0 is Borel; it is E-invariant and μ(X_0) = 1. We replace X by X_0. From now on *every* component is isomorphic to G. No ergodicity is assumed.

**Borel choices.** Fix a Borel linear order on X. If Q is a Borel equivalence relation with finite classes and for every class L we have to choose one of finitely many finite objects living on L (a subset, some paths, a matching), we take the lexicographically first one. This is Borel: if L is listed in increasing order, all the relevant information (edges, current matching, which balls are contained in L) is one of countably many finite patterns.

## 2. One-ended implies superlinear growth

**Lemma 1.** |S_n| → ∞ as n → ∞. Hence |B_n|/n → ∞.

*Proof.* Suppose |S_{n_i}| ≤ C for n_1 < n_2 < … . G contains a two-way infinite geodesic γ : ℤ → V(G): there are geodesics of every length 2n; move their midpoints to a fixed vertex and pass to a limit. Choose automorphisms g_i with g_i(γ(n_i)) = γ(0) =: o and put

H_i = g_i(B_{n_i}(γ(0))), T_i = g_i(S_{n_i}(γ(0))) ⊂ H_i, γ_i(t) = g_i(γ(n_i + t)).

Every edge between H_i and its complement has its end in H_i in T_i. Also |T_i| ≤ C, γ_i(0) = o, γ_i(t) ∈ H_i for −2n_i ≤ t ≤ 0, and γ_i(t) ∉ H_i for t > 0. After passing to a subsequence, γ_i(t) is eventually constant for every t, with limit γ'(t), and the indicator functions of H_i and T_i converge pointwise to those of sets H and T ⊂ H. Then |T| ≤ C, every edge between H and V(G)∖H has its end in H in T, γ' is a geodesic, γ'(t) ∈ H for t ≤ 0 and γ'(t) ∉ H for t > 0. Delete the finite set T. The ray {γ'(t) : t > 0} lies in V∖H, the ray {γ'(t) : t ≤ −t_0} lies in H∖T if t_0 is large, and no edge of G∖T joins H∖T to V∖H. So G∖T has at least two infinite components, a contradiction. ∎

## 3. Edge cuts; the exceptional graphs

For finite X, Y ⊂ V(G), counting the contribution of every edge gives
- (3.1) |∂(X∩Y)| + |∂(X∪Y)| ≤ |∂X| + |∂Y|,
- (3.2) |∂(X∖Y)| + |∂(Y∖X)| ≤ |∂X| + |∂Y|.

(The differences are 2e(X∖Y, Y∖X) and 2e(X∩Y, V∖(X∪Y)).)

**Lemma 2.** (a) |∂K| ≥ d for every finite nonempty K ⊂ V(G).
(b) If |∂K| = d for some finite K with |K| ≥ 2, then every vertex of G lies in exactly one d-clique and has exactly one neighbour outside this clique.

*Proof.* (a) Let λ be the minimum of |∂K| over finite nonempty K, and let K attain it with k = |K| as small as possible. If g is an automorphism with gK ≠ K and gK ∩ K ≠ ∅, then by (3.1) the nonempty finite sets gK∩K and gK∪K have boundary exactly λ, and |gK∩K| < k, a contradiction. So gK = K or gK ∩ K = ∅. For x, y ∈ K take g with gx = y; then gK = K. So G[K] is regular, of degree t say. Some edge leaves K, so d−t ≥ 1, and λ = k(d−t). If k ≥ d, then λ ≥ k ≥ d. If k ≤ d, then t ≤ k−1 gives λ ≥ k(d−k+1) = d + (k−1)(d−k) ≥ d.

(b) Let k ≥ 2 be the smallest size of a finite set K with |K| ≥ 2 and |∂K| = d. If k = 2, then |∂K| ≥ 2d−2 > d, which is false; so k ≥ 3. *Claim:* two sets K ≠ K' of size k with boundary d are disjoint. If not, then K∖K', K'∖K, K∩K' are nonempty; by (3.1), (3.2) and (a) all of them have boundary exactly d; they are smaller than k, so they have one element each, and k = 2, a contradiction. By the claim, as in (a), G[K] is regular of degree t with d−t ≥ 1 and k(d−t) = d. So k ≤ d, and d ≥ k(d−k+1) = d + (k−1)(d−k) gives k = d, then t = d−1. So K is a d-clique and every vertex of K has exactly one neighbour outside K. By transitivity every vertex lies in such a clique. Every d-clique has boundary d(d−(d−1)) = d and size k = d, so by the claim different d-cliques are disjoint. ∎

**The exceptional case.** Suppose G is as in (b). Put M = {(x,y) ∈ 𝒢 : x and y do not lie in a common d-clique}. This is a symmetric Borel set. A vertex x lies in a unique d-clique K_x and has exactly one neighbour outside K_x, so there is exactly one y with (x,y) ∈ M. So M is a perfect matching and Theorem 1 holds for G. (Example: the 3.12.12 tiling, d = 3. This is why graphs partitioned into odd cliques are not counterexamples.)

**From now on G is not exceptional**, that is,

(3.3) |∂K| ≥ d+1 for every finite K ⊂ V(G) with |K| ≥ 2.

## 4. A local form of (3.3)

**Lemma 3.** There is an integer s = s(G) ≥ 2 with the following property. Let a ∈ V(G), let K ⊂ V(G)∖{a} be connected (finite or infinite) with |K| ≥ 2, and suppose that K contains some but not all neighbours of a. Then at least d+1 edges of ∂K have both ends in B_s(a).

*Proof.* If the property holds for some s, it holds for all larger s. Suppose it fails for every s. By transitivity we may fix a, and we get for every s a set K_s as in the lemma with at most d edges of ∂K_s inside B_s(a). Pass to a subsequence such that K_s ∩ B_r(a) is eventually constant for every r; let K_∞ be the limit. Then a ∉ K_∞, K_∞ contains some b ∈ N(a), and N(a) ⊄ K_∞. Also |∂K_∞| ≤ d: for every r, the edges of ∂K_∞ inside B_r(a) are, for all large s in the subsequence, the edges of ∂K_s inside B_r(a), and there are at most d of them. Let K' be the component of G[K_∞] that contains b.

*K' is finite.* Choose r such that B_r(a) contains K' and all neighbours of K'. For large s in the subsequence s ≥ r and K_s ∩ B_r(a) = K_∞ ∩ B_r(a), so K' is a component of G[K_s]. As K_s is connected, K_s = K'. So K_s is finite with |K_s| ≥ 2, and by (3.3) ∂K_s has at least d+1 edges, all of them inside B_r(a) ⊂ B_s(a). Contradiction.

*K' is infinite.* Let Q be the component of a in the graph G − ∂K_∞ (edges deleted). No edge of this graph joins K_∞ to its complement, so Q ∩ K_∞ = ∅. If Q were infinite, let W be the finite set of all ends of edges of ∂K_∞. In G∖W no edge joins K_∞ to its complement. Both G[K'] and G[Q] are infinite, connected and locally finite, so after deleting W each of them still has an infinite component. So G∖W has at least two infinite components, contradicting one-endedness. So Q is finite. Every edge of ∂Q belongs to ∂K_∞, so |∂Q| ≤ d, and by (3.3) Q = {a}. So all d edges at a are in ∂K_∞. Since a ∉ K_∞, this means N(a) ⊂ K_∞. Contradiction. ∎

## 5. The set A grows exponentially

Since G is not bipartite and is vertex-transitive, there is R_0 such that every ball B_{R_0}(x) contains an odd cycle. Let s be as in Lemma 3 and put

s' = R_0 + s, c = 1/(d(d+1)|B_{R_0}|).

**Lemma 4.** Let F ⊂ V(G) be finite, D = D(G[F]), A = A(G[F]). Let a ∈ A and r ≥ 0 be such that B_{r+s'}(a) ⊂ F. Then |A ∩ B_{r+s'}(a)| ≥ (1+c) |A ∩ B_r(a)|.

*Proof.* Write A_i = A ∩ B_i(a) and t = r + R_0, so that B_{t+s}(a) ⊂ F. Let 𝒦 be the set of those components of G[D] that have a neighbour in A_t. By (GE2), |𝒦| ≥ |A_t| + 1.

*Counting edges at the components.* For K ∈ 𝒦 let p_K be the number of edges of ∂K with both ends in B_{t+s}(a). The end outside K of such an edge lies in F, has a neighbour in D, and is not in D because K is a component of G[D]; so it lies in A_{t+s}. Hence

(5.1) the number of edges between A_{t+s} and D is at least Σ_{K∈𝒦} p_K.

Let K ∈ 𝒦 be adjacent to a' ∈ A_t.
- If K = {b}, then b ∈ B_{t+1}(a) and N(b) ⊂ B_{t+2}(a) ⊂ B_{t+s}(a), so p_K = d.
- If |K| ≥ 2: by (GE2) for {a'}, some neighbour of a' lies in another component of G[D], so N(a') ⊄ K; also a' ∉ K. By Lemma 3, p_K ≥ d+1, because B_s(a') ⊂ B_{t+s}(a).

Let q_K be the number of vertices of A_t that have a neighbour in K. Each of them gives an edge counted in p_K, so p_K ≥ q_K. For |K| ≥ 2 this and p_K ≥ d+1 give

(5.2) p_K − d ≥ max(1, q_K − d) ≥ q_K/(d+1).

(If q_K ≤ d+1 use the 1. If q_K ≥ d+1, then q_K − d ≥ q_K/(d+1) is equivalent to q_K ≥ d+1.)

*Expensive vertices.* Call a'' ∈ A_t *expensive* if it has a neighbour outside D, or a neighbour in a component K of G[D] with |K| ≥ 2. Let e be the number of expensive vertices, e_1 the number of those of the first kind and e_2 of the second kind, so e ≤ e_1 + e_2. By (5.2), Σ_{K∈𝒦}(p_K − d) ≥ Σ_{K∈𝒦, |K|≥2} q_K/(d+1) ≥ e_2/(d+1). Counting the d|A_{t+s}| pairs (vertex of A_{t+s}, neighbour of it) according to whether the neighbour is in D or not, (5.1) gives

(5.3) d|A_{t+s}| ≥ Σ_{K∈𝒦} p_K + e_1 ≥ d|𝒦| + e_2/(d+1) + e_1 ≥ d|A_t| + e/(d+1).

*Every vertex of A_r is near an expensive one.* Let a' ∈ A_r and suppose that no vertex of A ∩ B_{R_0}(a') is expensive. (Note A ∩ B_{R_0}(a') ⊂ A_t.) Let T be the union of the one-element components of G[D]. We show by induction on i ≤ R_0 that B_i(a') ⊂ A ∪ T. For i = 0 this holds as a' ∈ A. Let x ∈ B_{i+1}(a')∖B_i(a'), i < R_0, and let y ∈ B_i(a') be a neighbour of x. If y ∈ A, then y is not expensive, so x ∈ T. If y ∈ T, then x ∈ B_t(a) ⊂ F, x ∉ D because {y} is a component of G[D], and x is adjacent to y ∈ D, so x ∈ A. The same argument shows that every edge inside B_{R_0}(a') joins A to T. Since A ∩ T = ∅, the graph G[B_{R_0}(a')] is bipartite, contradicting the choice of R_0. So there is an expensive vertex within distance R_0 of a'. An expensive vertex serves at most |B_{R_0}| vertices a', so |A_r| ≤ |B_{R_0}| e.

Insert this into (5.3): |A_{r+s'}| = |A_{t+s}| ≥ |A_t| + |A_r|/(d(d+1)|B_{R_0}|) ≥ (1+c)|A_r|. ∎

**Lemma 5.** There is an integer ρ = ρ(G) ≥ 1 such that for every finite F ⊂ V(G) and every a ∈ A(G[F]) the ball B_ρ(a) is *not* contained in F.

*Proof.* Since |B_n|^{1/n} → 1, there is k ≥ 1 with |B_{ks'}| < (1+c)^k. Put ρ = ks'. If a ∈ A(G[F]) and B_ρ(a) ⊂ F, apply Lemma 4 with r = 0, s', 2s', …, (k−1)s' and |A ∩ B_0(a)| = 1. We get |B_{ks'}| ≥ |A ∩ B_{ks'}(a)| ≥ (1+c)^k, a contradiction. ∎

Non-bipartiteness is used only in Lemma 4, through R_0. Subexponential growth is used in Lemma 5 and once more, for hyperfiniteness, in Lemma 7.

## 6. Repairing a matching along a connected set

**Lemma 6.** Let M be a matching of G and let Y ⊂ V(G) be finite and connected. Then there is a matching M' of G such that
- (i) the symmetric difference of M and M' consists of edges with both ends in B_{ρ+1}(Y);
- (ii) U(M') ⊂ U(M);
- (iii) |U(M') ∩ Y| ≤ 1.

*Proof.* Let Z = B_{ρ+1}(Y) = {x : dist(x,Y) ≤ ρ+1} and F = {x ∈ Z : x ∈ U(M) or M(x) ∈ Z}. No edge of M joins F to its complement. If x ∈ B_ρ(Y), then x ∈ U(M) or M(x) ∈ B_{ρ+1}(Y), so B_ρ(Y) ⊂ F. Let M_F be the set of edges of M inside F, a matching of the finite graph G[F]. By (Berge) there is a maximum matching M_1 of G[F] with U(M_1) ⊂ U(M_F). Put M' = (M∖M_F) ∪ M_1. This is a matching of G, and (i), (ii) hold.

Suppose u ≠ u' are in U(M') ∩ Y. Then u, u' ∈ U(M_1) ⊂ D(G[F]), and by (GE1) they lie in different components of G[D(G[F])]. A path from u to u' inside Y ⊂ F has to leave the component containing u; the first vertex a of the path outside this component is in F, is adjacent to a vertex of D(G[F]), and is not in D(G[F]); so a ∈ A(G[F]) ∩ Y. But B_ρ(a) ⊂ B_ρ(Y) ⊂ F, which contradicts Lemma 5. ∎

Boundary effects are contained in this lemma: the vertices of Z whose partner is outside Z are never touched, the region F still contains B_ρ(Y), and although some vertices near the boundary of F may stay uncovered, no new uncovered vertex is created, by (ii).

## 7. Finite tiles

**Lemma 7.** There are Borel equivalence relations E_1 ⊂ E_2 ⊂ … ⊂ E with finite classes such that for almost every x and every r there is j with B_r(x) ⊂ [x]_{E_j}.

*Proof.* (Known: subexponential growth implies hyperfiniteness. We include a proof.) *Step 1.* Let ε > 0. We construct a Borel equivalence relation Q ⊂ E with finite classes such that μ{x : some neighbour of x is not Q-equivalent to x} ≤ 2dε. Choose R ≥ 1 with |B_R| < (1+ε)^R. By (KST) there is a Borel colouring of X with colours 1,…,m such that two different points of the same component at distance ≤ 2R have different colours. Put V_0 = ∅. For i = 1,…,m: for every x of colour i with x ∉ V_{i−1} let r(x) be the least r ∈ {0,…,R−1} with

|B_{r+1}(x)∖V_{i−1}| ≤ (1+ε)|B_r(x)∖V_{i−1}|,

and let Q_x = B_{r(x)}(x)∖V_{i−1}; let V_i be the union of V_{i−1} and all these Q_x. The number r(x) exists, since otherwise |B_R(x)| ≥ |B_R(x)∖V_{i−1}| > (1+ε)^R. Two such sets Q_x, Q_{x'} of the same step lie in balls of radius R−1 with centres at distance ≥ 2R+1, so they are disjoint and no edge joins them. Every point of colour i is in V_i, so V_m = X, and the sets Q_x are the classes of a Borel equivalence relation Q with finite classes. An edge from z ∈ Q_x to a point y of a class formed in a *later* step has y ∈ B_{r(x)+1}(x)∖V_{i−1} and y ∉ Q_x; there are at most ε|Q_x| such y, hence at most dε|Q_x| such edges. By (M2) the set of pairs (z,y) ∈ 𝒢 with y in a later class than z has measure at most dε, and by the p.m.p. property the set of reversed pairs has the same measure. This proves Step 1.

*Step 2.* Let Q_i be as in Step 1 with ε = 2^{−i} and E_j = ⋂_{i≥j} Q_i. These are Borel equivalence relations, increasing in j, with finite classes. By Borel–Cantelli and (M1), for almost every x every point y of the component of x is Q_i-equivalent to all its neighbours for all large i. For such x and given r, B_r(x) is finite and connected, so for some j it is contained in one Q_i-class for every i ≥ j, that is, B_r(x) ⊂ [x]_{E_j}. ∎

## 8. One step of the construction

Put β = |B_{ρ+1}|, so |B_{ρ+1}(Y)| ≤ β|Y| for finite Y. Matchings of 𝒢 are Borel sets M ⊂ 𝒢 that restrict to a matching on every component.

**Lemma 8.** Let M be a Borel matching of 𝒢, r ≥ 1 an integer and ε' > 0. Then there is a Borel matching M' of 𝒢 with U(M') ⊂ U(M), μ(U(M')) ≤ ε' and

μ{x : M(x) ≠ M'(x)} ≤ β(2r+1) ( 1/|B_{⌊r/2⌋}| + μ(U(M)) ).

*Proof.* Let U = U(M), h = r+ρ+1, and let N ≥ 2/ε' be an integer. For a class L of E_j and an integer i put L_i = {x ∈ L : B_i(x) ⊂ L}. The sets W_j = {x : B_{h+N}(x) ⊄ [x]_{E_j}} decrease with j, and their intersection is null by Lemma 7. Fix j with μ(W_j) ≤ ε'/2. All constructions below are carried out inside every class L of E_j separately.

*A net.* Let 𝒩 ⊂ L_h be a maximal subset with pairwise distances > r. The balls B_{⌊r/2⌋}(z), z ∈ 𝒩, are pairwise disjoint and contained in L, so

(8.1) |𝒩| ≤ |L|/|B_{⌊r/2⌋}|.

By maximality every y ∈ L_h has some π(y) ∈ 𝒩 with dist(y,π(y)) ≤ r. Let Λ be the graph on 𝒩 in which z ≠ z' are adjacent if there are adjacent y, y' ∈ L_h with π(y) = z, π(y') = z'. In this case a geodesic from z to y, the edge yy' and a geodesic from y' to z' form a walk from z to z' with at most 2r+2 vertices. Let 𝒩^1,…,𝒩^m be the vertex sets of the components of Λ and L^i = {y ∈ L_h : π(y) ∈ 𝒩^i}. The sets L^1,…,L^m form a partition of L_h, and

(8.2) every connected subset of L_h is contained in one L^i,

because π maps adjacent points of L_h to equal or Λ-adjacent points.

*The connected sets.* Let U^i = U ∩ L^i. Let Y^i be the union of 𝒩^i, of the walks just described for the edges of a spanning tree of Λ[𝒩^i], and of a geodesic from u to π(u) for every u ∈ U^i. Then Y^i is connected, U^i ⊂ Y^i, and

(8.3) |Y^i| ≤ |𝒩^i| + 2r(|𝒩^i|−1) + r|U^i| ≤ (2r+1)(|𝒩^i| + |U^i|).

Every point w of Y^i has distance ≤ r from a point y ∈ L_h, so B_{ρ+1}(w) ⊂ B_h(y) ⊂ L. Hence B_{ρ+1}(Y^i) ⊂ L.

*The repair.* Apply Lemma 6 successively with Y = Y^1, …, Y^m, starting from M. All changes take place on edges inside L, so this can be done in all classes L simultaneously. Let M' be the result and U' = U(M'). By (ii) of Lemma 6 the uncovered sets decrease, so U' ⊂ U and |U' ∩ Y^i| ≤ 1 for all i; since U' ∩ L^i ⊂ U^i ⊂ Y^i,

(8.4) |U' ∩ L^i| ≤ 1 for i = 1,…,m.

*The uncovered set is small.* Let u ∈ (U' ∩ L)∖W_j. Then B_{h+N}(u) ⊂ L, so B_N(u) ⊂ L_h, and by (8.2) B_N(u) is contained in the set L^i that contains u. So |L^i| ≥ |B_N(u)| > N. At most |L|/N of the disjoint sets L^i have more than N elements, so by (8.4) |(U' ∩ L)∖W_j| ≤ |L|/N. By (M2), μ(U') ≤ μ(W_j) + 1/N ≤ ε'.

*The change is small.* By (i) of Lemma 6, (8.3) and (8.1), the number of x ∈ L with M(x) ≠ M'(x) is at most

Σ_i β|Y^i| ≤ β(2r+1)(|𝒩| + |U ∩ L|) ≤ β(2r+1)( |L|/|B_{⌊r/2⌋}| + |U ∩ L| ).

Integrate with (M2). ∎

## 9. End of the proof of Theorem 1

By Lemma 1, (2r+1)/|B_{⌊r/2⌋}| → 0 as r → ∞. So for every k ≥ 1 we can choose r_k ≥ 1 with β(2r_k+1)/|B_{⌊r_k/2⌋}| ≤ 2^{−k−1}. Put η_k = 2^{−k−1}/(β(2r_k+1)). All these numbers are fixed *before* the construction starts.

Let M_1 be the matching given by Lemma 8 for the empty matching, r = 1 and ε' = η_1. If M_k is constructed with μ(U(M_k)) ≤ η_k, let M_{k+1} be given by Lemma 8 for M = M_k, r = r_k and ε' = η_{k+1}. Then U(M_{k+1}) ⊂ U(M_k), μ(U(M_{k+1})) ≤ η_{k+1} and

μ{x : M_k(x) ≠ M_{k+1}(x)} ≤ 2^{−k−1} + β(2r_k+1)η_k = 2^{−k}.

*Convergence.* The measures are summable, so by Borel–Cantelli and (M1) there is an E-invariant Borel set X_1 with μ(X_1) = 1 such that for every x ∈ X_1 the sequence M_k(x) is eventually constant. Let M_∞(x) be its limit (x ∈ X_1). If y = M_∞(x), then for all large k we have M_k(x) = y, hence M_k(y) = x, so M_∞(y) = x. So M_∞ is an involution of X_1, and (x, M_∞(x)) ∈ 𝒢 whenever M_∞(x) ≠ x. If M_∞(x) = x, then x ∈ U(M_k) for all large k, and since the sets U(M_k) decrease, x ∈ ⋂_k U(M_k), which is a null set because μ(U(M_k)) ≤ η_k → 0. So

M = {(x, M_∞(x)) : x ∈ X_1, M_∞(x) ≠ x}

is a symmetric Borel subset of 𝒢, and almost every x has exactly one y with (x,y) ∈ M. **Theorem 1 is proved.** ∎

**Remark (a second route to convergence, not used above).** Lemma 6 for a geodesic Y between two uncovered vertices u ≠ u' shows that M has an augmenting path with at most β(dist(u,u')+1) vertices: otherwise M_F would be maximum in G[F] and we could take M' = M. So if M has no augmenting path with at most n vertices, then any two points of U(M) in one component have distance > n/β − 1, the balls of radius ⌊n/(2β)⌋ − 1 around them are disjoint, and μ(U(M)) ≤ 1/|B_{⌊n/(2β)⌋−1}|. Let M_n be obtained from M_{n−1} by switching along augmenting paths with at most n vertices until none is left (this is possible in a Borel way almost everywhere, by processing the paths in finitely many Borel colour classes, each infinitely often). Every switch changes at most n points and covers two, so with u_n = μ(U(M_n)) the total change is at most Σ_n (n/2)(u_{n−1} − u_n) ≤ 1 + ½ Σ_n u_n. So this simpler algorithm converges whenever Σ 1/|B_n| < ∞, for example for at least quadratic growth. The construction in Section 8 needs only |B_n|/n → ∞, which has the elementary proof of Lemma 1.

## 10. Proof of Corollary 2

Let Γ be one-ended and of subexponential growth, S a finite symmetric generating set with 1 ∉ S, and G = Cay(Γ,S). G is infinite, connected, vertex-transitive (left multiplication), one-ended and of subexponential growth.

**Graphs of free actions.** Let Γ act essentially freely and p.m.p. on (X, μ). There is an invariant conull Borel set X' on which the action is free. Let 𝒢_S = {(x, s·x) : x ∈ X', s ∈ S}. This set is Borel, symmetric (S = S^{−1}), contains no (x,x), and all degrees in X' are |S|. For Borel A, B ⊂ X',

∫_A #{y ∈ B : (x,y) ∈ 𝒢_S} dμ(x) = Σ_{s∈S} μ(A ∩ s^{−1}B) = Σ_{s∈S} μ(sA ∩ B) = Σ_{s∈S} μ(B ∩ s^{−1}A) = ∫_B #{y ∈ A : (x,y) ∈ 𝒢_S} dμ(x),

so 𝒢_S is a p.m.p. graphing. For x ∈ X' the map Φ_x(g) = g^{−1}·x is a bijection from Γ onto the orbit of x, and for s ∈ S it sends g and gs to g^{−1}·x and s^{−1}·(g^{−1}·x). Since S is symmetric, Φ_x is an isomorphism from Cay(Γ,S) onto the component of x.

**Non-bipartite case.** If G is not bipartite, Theorem 1 applies to 𝒢_S and gives a measurable perfect matching for every such action. This is the second assertion of Corollary 2.

For the first assertion take X = [0,1]^Γ with the product μ of Lebesgue measures and (h·ω)_g = ω_{h^{−1}g}. Almost every ω has pairwise different coordinates, so the action is essentially free. Let M ⊂ 𝒢_S be a measurable perfect matching. By (M1), for almost every ω every point of Γ·ω has exactly one M-partner. For such ω put

M(ω) = Φ_ω^{−1}(M) = { {g,gs} : (g^{−1}·ω, s^{−1}g^{−1}·ω) ∈ M }.

It is a perfect matching of Cay(Γ,S), it depends measurably on ω, and it is equivariant, since {g,gs} ∈ M(h·ω) ⇔ ((h^{−1}g)^{−1}·ω, s^{−1}(h^{−1}g)^{−1}·ω) ∈ M ⇔ {h^{−1}g, h^{−1}gs} ∈ M(ω) ⇔ {g,gs} ∈ h·M(ω). So M(ω) is an FIID perfect matching.

**Bipartite case.** If G is bipartite, use black box 5: *if a finitely generated group Γ is not isomorphic to ℤ⋉Δ with Δ a finite normal subgroup of odd order, then every bipartite Cayley graph of Γ has an FIID perfect matching almost surely.* I checked the wording in the source (arXiv:2106.01988v2, Theorem 1.4, second item; the one-ended amenable case is Proposition 9.7 there, which follows from Corollary 1.2: every regular hyperfinite one-ended bipartite graphing has a measurable perfect matching). A group ℤ⋉Δ with Δ finite contains ℤ with finite index, so it has two ends; our Γ has one end, hence is not of this form. ∎

## 11. Attempts to refute, and the role of the hypotheses

- **Parity.** Take Γ = ℤ×ℤ/3, S = {(±1,0),(0,±1)}: non-bipartite, linear growth, *two* ends. If M is a measurable perfect matching for a free action, let c(x) be the number of M-edges between {x, ax, a²x} and t·{x, ax, a²x}, with a = (0,1), t = (1,0). Then 3 = c(x) + c(t^{−1}x) + 2·(edges inside), so the set {c even} is mapped by t to its complement. This is impossible if t² acts ergodically (Bernoulli shift). So one-endedness cannot be dropped. In the proof it enters in Lemma 1 and Lemma 3: in a one-ended graph no finite edge set separates two infinite parts, so there is no conserved parity.
- **Partitions into odd cliques.** If every vertex lies in a d-clique with one outside edge per vertex, all d-cliques are tight sets, |∂K| = d, and for odd d they are factor-critical. Here (3.3) fails, and with it the proof of Lemma 4. But then the outside edges form a canonical perfect matching. By Lemma 2(b) these are the only graphs with tight non-trivial sets, so nothing is lost.
- **Bipartite graphs.** Lemma 5 is false for them: for the ball B_n in the square lattice, A and D are the two colour classes and A reaches the centre. The proof says nothing about bipartite G, in agreement with the statement.
- **Irregular growth.** Only |B_n|^{1/n} → 1 (Lemmas 5 and 7) and |B_n|/n → ∞ (Section 9) are used. No doubling, no polynomial bound and no comparison between different scales is needed. The scales r_k and the targets η_k are chosen before the construction, in this order, so there is no circularity.
- **Convergence.** For matchings that only have no short augmenting paths one could fear changes of size (length of paths) × (density of uncovered points) ~ constant on infinitely many scales; this is what happens in two-ended graphs. In Lemma 8 the cost is controlled by the density of the net and by r_k η_k, and is summable by the choice of r_k and η_k.
- **Non-ergodic graphings, null sets.** Ergodicity is not used. All constants (s, R_0, s', c, ρ, β) depend only on G.
- **Vertex-transitivity** is needed for (3.3) and for uniform constants. A cubic one-ended graph in which some vertex has two finite branches attached by bridges has no perfect matching at all, because such branches are odd.
- **Not trivially true.** If S contains an element s of even order, the s-cycles give a perfect matching at once. The content of Corollary 2 is the case where all elements of S have odd or infinite order. For exponential growth, Lemma 5 is not available by this argument, since the rate (1+c)^{1/s'} is close to 1.

## 12. Numerical checks (not part of the proof)

Code and outputs are in `code_blind_A/`: `ge_common.h`, `ge_depth.cpp`, `local_augment.cpp`, `local_cut.py`, `output_*.txt`. All graphs are finite tori large enough for the regions considered. Compile with `g++ -O2 -std=c++17`; the outputs are from `ge_depth SEED 140 1200` (seeds 1–3), `local_augment SEED 14` (seeds 1, 2) and `python3 local_cut.py`.

1. *Depth of A* (`ge_depth`; Lemma 5). For balls of radius n = 4, 7, 10, 13 with random holes, and for regions found by hill climbing, the largest distance from a vertex of A(G[F]) to the complement of F was, over all n and three seeds:

| graph | largest depth of A |
|---|---|
| square lattice, and Cay(ℤ²; (1,0),(0,1),(2,1)) — both bipartite, controls | 14 (grows like n) |
| triangular lattice; king graph; 3³.4² | 2; 1; 2 |
| Cay(ℤ²; (1,0),(0,1),(2,2)); same with (3,3) (odd girth 5 and 7) | 3; 4 |
| kagome 3.6.3.6; ℤ²×C_5 | 3; 4 |
| 3.12.12 (exceptional) | 6 |

   In each random case the program also checked the exact edge count for the whole of F, Σ_K(|∂K|−d) + 2e(A) + e(A, V∖(A∪D)) + d·(number of uncovered vertices) = e(D, V∖F), which is the global form of (5.3), and the bounds |∂K| ≥ d and |∂K| ≥ d+1 (for |K| ≥ 2) for the components K of G[D]. The identity and the bound |∂K| ≥ d held in every case. Components with |K| ≥ 2 and |∂K| = d occurred only in the exceptional graph 3.12.12 (3770 times), as Lemma 2(b) predicts.
2. *Repair* (`local_augment`; Lemma 6). Starting from a random maximal matching on a torus, the matching was made maximum inside B_R(u) for all uncovered u, R = 1,…,14 (7 for the Heisenberg group with generators x, y, z). For all non-bipartite graphs and all R ≥ 3, two uncovered vertices always had distance at least R+1, and their density was between 0.04 and 0.23 times 1/|B_{⌊R/2⌋}|. For the two bipartite controls the smallest distance stayed 2. The total density of changed vertices converged quickly (0.15–0.37).
3. *Local cuts* (`local_cut`; Lemma 3). By min-cut computations Lemma 3 holds with s = 2 for the triangular lattice and the king graph, s = 3 for the square lattice, kagome, the two graphs with (2,2), (3,3) and the Heisenberg group, and s = 4 for 3³.4². For 3.12.12 the bound d+1 is not reached for s ≤ 6, as expected.

## 13. Literature

- Non-amenable groups: every Cayley graph has an FIID perfect matching (Lyons–Nazarov in the bipartite case, Csóka–Lippner in general).
- Bipartite Cayley graphs: completely settled by Bowen–Kun–Sabok (arXiv:2106.01988). For the non-bipartite amenable case they write that they expect a positive answer for one-ended Cayley graphs and ask (Question 1.5): *does every one-ended Cayley graph admit a factor of iid perfect matching a.s.?* The general question goes back to Lyons–Nazarov and is Problem 14.5 in the Kechris–Marks survey (preliminary version of 2020).
- Abelian groups of rank ≥ 2 with arbitrary S: Weilacher (arXiv:2104.14646, Theorem 2) gives even Borel edge colourings with |S| colours, hence Borel perfect matchings. This is the special case Γ abelian of Corollary 2.
- Tools: the edge-cut facts of Lemma 2 are Lemmas 2.3 and 2.5 of Csóka–Lippner (arXiv:1211.2374; the second one needs d ≥ 3, which holds here); the superlinear growth used in Section 9 also follows from Imrich–Seifter. The scheme "bounded augmentations plus Borel–Cantelli" is standard (Elek–Lippner, Lyons–Nazarov).
- Baire category analogue for non-amenable vertex-transitive graphs, bipartite or not: arXiv:2310.20047. It does not concern the measurable amenable case.
- On 21 December 2026 I searched the web and the arXiv listings for a proof of Theorem 1, or of Corollary 2 in the non-bipartite non-abelian case, and found none. So the result appears to be new; it answers Question 1.5 for groups of subexponential growth. A search of this kind cannot exclude an overlooked source.

## 14. What is not proved here

The bipartite half of Corollary 2 rests on black box 5, whose proof I did not re-derive. Nothing is claimed for exponential growth, for two-ended graphs, for bipartite G in Theorem 1, or for matchings defined at every point. The constant s comes from a compactness argument and ρ from s and the growth of G; they are not estimated.
