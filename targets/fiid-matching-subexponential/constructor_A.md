Curated by Paata Ivanisvili

# Measurable perfect matchings in graphings of subexponential growth (problem N196)

Constructor A. Started 21:30 PT, Monday 21 December 2026.

**Status: PROVED** (complete proof below; to be audited). Only the bipartite half of Corollary 2 quotes an outside result for Cayley graphs (Bowen–Kun–Sabok, Theorem 1.4). Every p.m.p. graphing whose components are isomorphic to one fixed one-ended, non-bipartite, vertex-transitive graph of subexponential growth has a measurable perfect matching. Together with the published bipartite case this gives a factor-of-IID perfect matching for **every** Cayley graph of **every** one-ended finitely generated group of subexponential growth, i.e. a positive answer to Question 1.5 of Bowen–Kun–Sabok for these groups. Nothing is claimed for exponential growth.

---

## 1. Claims

> **Theorem 1.** Let G be an infinite, connected, locally finite, vertex-transitive simple graph which is one-ended, not bipartite, and of subexponential growth (|B_n(o)|^{1/n} → 1). Let 𝒢 be a p.m.p. graphing on a standard probability space (X,μ) such that for μ-almost every x the component of x is isomorphic to G. Then 𝒢 has a measurable perfect matching.
>
> **Corollary 2.** Let Γ be a finitely generated one-ended group of subexponential growth and S any finite symmetric generating set, 1 ∉ S. Then Cay(Γ,S) has a factor-of-IID perfect matching. If Cay(Γ,S) is not bipartite, then for every essentially free p.m.p. action of Γ the graph with edges {x, s·x} (s ∈ S) has a measurable perfect matching.

**Definitions.** *One-ended:* G∖F has exactly one infinite component for every finite F ⊂ V(G). *P.m.p. graphing:* a symmetric Borel set 𝒢 ⊂ X×X without points (x,x), of bounded degree, with ∫_A #{y∈B: (x,y)∈𝒢}dμ(x) = ∫_B #{y∈A: (x,y)∈𝒢}dμ(x) for all Borel A, B. *Measurable perfect matching:* a symmetric Borel M ⊂ 𝒢 such that μ-a.e. x has exactly one y with (x,y) ∈ M. *Cay(Γ,S)* has edges {g,gs}; Γ acts by left multiplication. *Factor-of-IID perfect matching:* a measurable Γ-equivariant map from [0,1]^Γ (product Lebesgue measure, defined almost everywhere) to sets of edges, with values almost surely perfect matchings.

**Claim ledger**

| Item | Content | Tag |
|---|---|---|
| Lemma 1 | one-ended vertex-transitive graphs: \|B_n\| ≥ n²/4 | [proved], self-contained |
| Lemma 2 | edge cuts: \|∂F\| ≥ d+1 for \|F\| ≥ 2, or an invariant partition into d-cliques | [proved], self-contained; known (Csóka–Lippner) |
| Lemma 3 | local version of Lemma 2 near an edge | [proved] |
| Lemma 4 | mobility of an unmatched vertex in a finite piece | [proved], uses the Gallai–Edmonds theorem |
| Lemma 5 | improving a matching along a path | [proved] |
| Theorem 1 | | [proved] |
| Corollary 2 | non-bipartite case | [proved] |
| Corollary 2 | bipartite case | [conditional on Bowen–Kun–Sabok, Theorem 1.4] (arXiv preprint; no journal reference was found; the sheet already uses it) |

**Published results used as black boxes** (exact statements in the places where they are used): the Gallai–Edmonds structure theorem; Berge's theorem on augmenting paths; finite Borel chromatic number of Borel graphs of bounded degree (Kechris–Solecki–Todorcevic, Proposition 4.6); and, only for the bipartite half of Corollary 2, Bowen–Kun–Sabok, Theorem 1.4.

**Changes against the first sketch of this argument.** (i) The quadratic lower bound for the growth and the dichotomy for edge cuts are now proved here instead of quoted. (ii) In Lemma 4 the radius within which every point of the exploration has a "contribution" is r₀+r₁+1 (the first sketch had a radius independent of r₁, which is not enough).

---

## 2. Notation and preliminary remarks

Throughout Sections 2–5, G is as in Theorem 1, V = V(G), d is its degree, dist its graph metric, B(v,n) the closed ball, S_n(v) the sphere, |B_n| = |B(v,n)| (independent of v). For K ⊂ V (finite or infinite) let

- ∂K = set of edges of G with exactly one endpoint in K;
- ∂_vK = set of vertices of V∖K that have a neighbour in K.

G[K] is the induced subgraph. For finite K the sets ∂K, ∂_vK are finite, and nonempty if K ≠ ∅, because G is infinite and connected.

*d ≥ 3.* A connected 1-regular graph is finite, and an infinite connected 2-regular graph is a two-sided infinite path, which has two ends.

**Submodularity.** For finite A, B ⊂ V:
- (S1) |∂(A∩B)| + |∂(A∪B)| ≤ |∂A| + |∂B|;
- (S2) |∂(A∖B)| + |∂(B∖A)| ≤ |∂A| + |∂B|;
- (S3) |∂_v(A∩B)| + |∂_v(A∪B)| ≤ |∂_vA| + |∂_vB|.

*Proof.* Split V into P₁ = A∩B, P₂ = A∖B, P₃ = B∖A, P₄ = V∖(A∪B) and let e_{ij} be the number of edges between P_i and P_j (finite unless i = j = 4). Then |∂A|+|∂B| = (e₁₃+e₁₄+e₂₃+e₂₄)+(e₁₂+e₁₄+e₂₃+e₃₄). The left side of (S1) is (e₁₂+e₁₃+e₁₄)+(e₁₄+e₂₄+e₃₄), smaller by 2e₂₃; the left side of (S2) is (e₁₂+e₂₃+e₂₄)+(e₁₃+e₂₃+e₃₄), smaller by 2e₁₄. For (S3) compare the contributions of each vertex v. If v ∈ P₁ all are 0. If v ∈ P₂: v ∉ ∂_v(A∪B), and v ∈ ∂_v(A∩B) implies that v ∉ B has a neighbour in B, so v ∈ ∂_vB. P₃ is symmetric. If v ∈ P₄: if v has a neighbour in A∩B, both terms on the right are 1; otherwise the left side is at most 1 and it is 1 only if v has a neighbour in A∪B, and then the right side is at least 1. ∎

---

## 3. Growth, edge cuts, and local edge cuts

### Lemma 1 (growth)
*|S_{n+1}(o)| ≥ n for every n ≥ 1. Hence |B_n| ≥ n²/4 for every n ≥ 1.*

(Only used: G infinite, connected, locally finite, vertex-transitive, one-ended.)

**Proof.** Let 𝒜 be the family of all finite A ⊂ V for which there is a vertex x with B(x, |∂_vA|+1) ⊂ A. We show 𝒜 = ∅.

Suppose 𝒜 ≠ ∅ and let k = min{|∂_vA| : A ∈ 𝒜} ≥ 1.

*(a) Enlarging.* Let A ∈ 𝒜, |∂_vA| = k, B(x,k+1) ⊂ A, and let y be a neighbour of x. Choose φ ∈ Aut(G) with φ(x) = y. Then φ(A) ⊃ B(y,k+1) ⊃ B(x,k), so A∩φ(A) ⊃ B(x,k). If |∂_v(A∩φ(A))| ≤ k−1, then B(x, |∂_v(A∩φ(A))|+1) ⊂ B(x,k) ⊂ A∩φ(A), so A∩φ(A) ∈ 𝒜, which contradicts the minimality of k. So |∂_v(A∩φ(A))| ≥ k, and by (S3) |∂_v(A∪φ(A))| ≤ k. The finite set A′ = A∪φ(A) contains B(x,k+1), so A′ ∈ 𝒜 and |∂_vA′| = k. Moreover A′ ⊃ A ∪ B(y,k+1).

*(b) Arbitrarily large sets with boundary k.* Fix A as in (a). For given n take a finite walk x = x₀, x₁, …, x_N in G that visits all vertices of B(x,n). Applying (a) successively we get finite sets A = A₀ ⊂ A₁ ⊂ … ⊂ A_N in 𝒜 with |∂_vA_i| = k and B(x_i,k+1) ⊂ A_i (at step i apply (a) to A_i, x_i, x_{i+1}). So there is a finite set, call it A^{(n)}, with B(x,n) ⊂ A^{(n)} and |∂_vA^{(n)}| = k.

*(c) Making both sides connected.* Let C_n be the component of G[A^{(n)}] containing B(x,n). A vertex of ∂_vC_n is not in A^{(n)} (otherwise it would be in C_n), so ∂_vC_n ⊂ ∂_vA^{(n)}. As G is one-ended, G∖C_n has exactly one infinite component I_n; it has finitely many components altogether, since each contains a vertex of the finite set ∂_vC_n. Put D_n = V∖I_n. Then D_n is finite, contains B(x,n), and is connected (C_n is connected and each finite component of G∖C_n has a neighbour in C_n); I_n is infinite and connected. A vertex of ∂_vD_n lies in I_n and has a neighbour in D_n; this neighbour is in C_n, because different components of G∖C_n are not adjacent. So ∂_vD_n ⊂ ∂_vC_n and |∂_vD_n| ≤ k.

*(d) A limit with two infinite sides.* Choose b_n ∈ ∂_vD_n and ψ_n ∈ Aut(G) with ψ_n(b_n) = o. By compactness of {0,1}^V a subsequence of ψ_n(D_n) converges pointwise to a set D ⊂ V; put I = V∖D. Whether a given vertex belongs to ∂_v of a set depends on finitely many vertices only. So if ∂_vD had k+1 elements, then |∂_vψ_n(D_n)| ≥ k+1 for some n, which is false. Hence |∂_vD| ≤ k.
D is infinite: let R ≥ 1. The vertex b_n has a neighbour a_n ∈ D_n, D_n is connected and |D_n| ≥ |B_n| > |B_R| for n > R; so D_n contains a vertex outside B(b_n,R) and a path in D_n from a_n to it. The part of this path up to its first vertex at distance R from b_n is in B(b_n,R) and meets every sphere S_i(b_n), 1 ≤ i ≤ R. Hence |ψ_n(D_n)∩B(o,R)| ≥ R for n > R, and in the limit |D∩B(o,R)| ≥ R. In the same way, I_n is connected, infinite and contains b_n, so |ψ_n(I_n)∩B(o,R)| ≥ R and |I∩B(o,R)| ≥ R. So D and I are infinite.
Now F = ∂_vD is finite and nonempty (G is connected, D ≠ ∅, D ≠ V). There is no edge between D and I∖F. Every component of G∖F contains a neighbour of F, so there are finitely many components; D is a union of some of them and I∖F is the union of the others. Both are infinite, so G∖F has at least two infinite components. This contradicts one-endedness. So 𝒜 = ∅.

*(e) Conclusion.* Apply this to A = B(o,n), n ≥ 1, x = o: B(o,|∂_vA|+1) ⊄ B(o,n), so |∂_vA|+1 > n, i.e. |S_{n+1}(o)| = |∂_vB(o,n)| ≥ n. Since |S₁(o)| = d ≥ 3, |B_n| ≥ 1+3+Σ_{j=2}^n(j−1) = 4+n(n−1)/2, which is ≥ n²/4 for all n ≥ 1. ∎

### Lemma 2 (edge cuts)
*(a) |∂F| ≥ d for every finite nonempty F ⊂ V. (b) Either |∂F| ≥ d+1 for every finite F with |F| ≥ 2, or V is the disjoint union of all d-cliques of G, and every vertex has exactly one edge that leaves its d-clique.*

(Used: G infinite, connected, vertex-transitive, d ≥ 3. This is Lemma 2.5 and Corollary 2.6 of Csóka–Lippner, Groups Geom. Dyn. 11 (2017) 211–243; the proof is included for completeness.)

**Proof.** (a) Let κ be the minimum of |∂F| over finite nonempty F, and let F attain it with |F| minimal. Let φ ∈ Aut(G) with F∩φ(F) ≠ ∅. Both terms on the left of (S1) for A = F, B = φ(F) are ≥ κ and the right side is 2κ, so |∂(F∩φ(F))| = κ; by minimality of |F|, φ(F) = F. If x, y ∈ F and φ(x) = y, then y ∈ F∩φ(F), so φ(F) = F. Hence the stabilizer of F acts transitively on F, and all x ∈ F have the same number e of edges leaving F. We have e ≥ 1 (∂F ≠ ∅) and d−e ≤ |F|−1. So κ = |F|e ≥ (d−e+1)e = d+(e−1)(d−e) ≥ d.

(b) Suppose that there is a finite F with |F| ≥ 2 and |∂F| = d (by (a), this is the negation of the first alternative), and choose F with |F| minimal. If |F| = 2 then |∂F| ≥ 2d−2 > d; so |F| ≥ 3.

*Claim: if F′ ⊂ V is finite, |F′| = |F|, |∂F′| = d and F∩F′ ≠ ∅, then F′ = F.* Otherwise m = |F∖F′| = |F′∖F| ≥ 1. If m ≥ 2, then by (S2) and (a) |∂(F∖F′)| = d, with 2 ≤ |F∖F′| < |F|, a contradiction to minimality. If m = 1, then |F∩F′| = |F|−1 ≥ 2, and by (S1) and (a) |∂(F∩F′)| = d, again a contradiction.

By the claim with F′ = φ(F), the stabilizer of F is transitive on F, as in (a). So |F|e = d with e ≥ 1 and |F| ≥ d−e+1, i.e. (e−1)(d−e) ≤ 0. So e = 1 or e = d; e = d would give |F| = 1. So e = 1, |F| = d, and every vertex of F has d−1 neighbours in F: F is a d-clique with exactly one leaving edge at each vertex. By transitivity every vertex of G lies in a d-clique. Every d-clique K has |K| = d and |∂K| = d·(d−(d−1)) = d, so by the claim (applied to K in the role of F; K also has the minimal cardinality) two different d-cliques are disjoint. ∎

### Consequence for Theorem 1
In the second case of Lemma 2(b), the set of edges {x,y} of a graph isomorphic to G such that x and y are not contained in a common d-clique is a perfect matching, and it is defined by the graph structure within distance 1. So {(x,y) ∈ 𝒢 : x, y are not in a common d-clique of 𝒢} is a Borel set and a measurable perfect matching of 𝒢, and Theorem 1 holds. **From now on we assume**

  (∗) |∂F| ≥ d+1 for every finite F ⊂ V with |F| ≥ 2.

### Lemma 3 (local edge cuts)
*There is an integer r₁ = r₁(G) ≥ 1 with the following property. Let K ⊂ V, y ∈ K, a ∈ V∖K, y adjacent to a, and let E(K,a) be the set of edges of ∂K that have at least one endpoint in B(a,r₁). Then*
- *(i) |E(K,a)| ≥ d;*
- *(ii) |E(K,a)| ≥ d+1, unless {y} is a component of G[K] or {a} is a component of G[V∖K].*

**Proof.** *Radii.* Let n ≥ 1 and a ∈ V. G∖B(a,n) has one infinite component and finitely many finite ones; let u > n be so large that the finite ones are contained in B(a,u−1). Then any two vertices of S_u(a) lie in the infinite component, so they are joined by a path that avoids B(a,n); since S_u(a) is finite there is t > u such that these paths can be chosen inside B(a,t). By transitivity u and t can be chosen independently of a. Starting with t₀ = 1 we get integers t₀ < u₁ < t₁ < u₂ < … < u_{d+1} < t_{d+1} such that for all a ∈ V and 1 ≤ i ≤ d+1 any two vertices of S_{u_i}(a) are joined by a path in B(a,t_i)∖B(a,t_{i−1}). Put r₁ = t_{d+1}.

*Three cases.* Let Q_y be the component of y in G[K] and Q_a the component of a in G[V∖K].

Case 1: neither Q_y nor Q_a is contained in B(a,r₁). Along a path the distance to a changes by at most 1 per step. Q_y is connected, contains y ∈ S₁(a) and a vertex at distance > r₁ from a, so it meets S_{u_i}(a) for every i; the same holds for Q_a, which contains a. Choose p_i ∈ Q_y∩S_{u_i}(a) ⊂ K and q_i ∈ Q_a∩S_{u_i}(a) ⊂ V∖K. A path from p_i to q_i in B(a,t_i)∖B(a,t_{i−1}) contains an edge of ∂K with both endpoints in B(a,t_i)∖B(a,t_{i−1}). These sets are disjoint for different i, so we get d+1 different edges of E(K,a).

Case 2: Q_y ⊂ B(a,r₁). Then Q_y is finite, ∂Q_y ⊂ ∂K (an edge from Q_y to a vertex of K would stay in the component), and every edge of ∂Q_y has an endpoint in Q_y ⊂ B(a,r₁). So E(K,a) ⊃ ∂Q_y, |E(K,a)| ≥ d by Lemma 2(a), and |E(K,a)| ≥ d+1 by (∗) unless Q_y = {y}.

Case 3: Q_a ⊂ B(a,r₁). In the same way ∂Q_a ⊂ ∂(V∖K) = ∂K, so |E(K,a)| ≥ |∂Q_a| ≥ d, and ≥ d+1 unless Q_a = {a}. ∎

---

## 4. The key lemma

**Gallai–Edmonds structure theorem** (L. Lovász, M. D. Plummer, *Matching Theory*, North-Holland 1986, Theorem 3.2.1). Let H be a finite graph, D = D(H) the set of vertices that are left unmatched by at least one maximum matching of H, and A = A(H) the set of vertices of V(H)∖D that have a neighbour in D. Let M be any maximum matching of H. Then M matches every vertex of A to a vertex of D, and different vertices of A to vertices in different components of H[D]; every component of H[D] is factor-critical, and M contains a near-perfect matching of each component of H[D].

*What we use:* every component of H[D] contains **exactly one** vertex that is either unmatched by M or matched by M to a vertex of A; (GE) in particular, if a component contains an unmatched vertex, then it contains no second unmatched vertex and no partner of a vertex of A. (Vertices of D are matched only within their component or to A, because vertices of D have no neighbours outside D∪A. H need not be connected.)

**Constants.** Let r₀ be such that every ball B(v,r₀) of G contains an odd cycle; it exists because G is not bipartite and is vertex-transitive. Put
  ρ = r₀+r₁+1, c = 1/(d·|B_ρ|).
Since |B_n|^{1/n} → 1, also |B_{(r₁+1)j}|^{1/j} → 1 as j → ∞; choose j₀ ≥ 1 with |B_{(r₁+1)j₀}| < (1+c)^{j₀}, and put
  r = (r₁+1)j₀+1.
All these numbers depend only on G. For finite C ⊂ V let C^{(r)} = {v ∈ C : B(v,r−1) ⊂ C}, i.e. the set of points of C at distance ≥ r from V∖C.

### Lemma 4 (mobility of an unmatched vertex)
*Let C ⊂ V be finite, M a maximum matching of H = G[C], and u ∈ C^{(r)} a vertex not matched by M. Let D = D(H) and let K_u be the component of H[D] that contains u (u ∈ D, since M misses u). Let W be the component of u in G[C^{(r)}]. Then W ⊂ K_u.*

*Consequence:* **two different vertices that are not matched by a maximum matching of G[C] never lie in the same component of G[C^{(r)}]**; otherwise K_u would contain two unmatched vertices, against (GE).

**Proof.** Let A = A(H). For a ∈ A let M(a) ∈ D be its partner and K_a the component of H[D] containing M(a). By (GE), K_a ≠ K_{a′} for a ≠ a′ in A, and K_a ≠ K_u for all a ∈ A.

Suppose W ⊄ K_u. On a path in W from u to a vertex outside K_u let a₀ be the first vertex not in K_u and y the vertex before it. So y ∈ K_u, a₀ ∈ C^{(r)}∖K_u, y adjacent to a₀. If a₀ were in D, it would be in the component K_u. So a₀ ∈ A.

*The exploration.* For a ∈ A let E^a = E(K_a,a) be the set of Lemma 3 (edges of ∂K_a, taken in G, with an endpoint in B(a,r₁)), and let E^u = E(K_u,a₀). Put I₀ = {a₀}, and for j ≥ 0
  𝓔_j = E^u ∪ ⋃_{a∈I_j}E^a,
  I_{j+1} = I_j ∪ {endpoints of edges of 𝓔_j that lie in A}.

*(1) Localization.* I_j ⊂ B(a₀,(r₁+1)j), by induction: an edge with an endpoint in B(a,r₁) has both endpoints in B(a,r₁+1). For j < j₀ all edges of 𝓔_j have both endpoints in B(a₀,(r₁+1)(j+1)) ⊂ B(a₀,r−1) ⊂ C. **Let j < j₀.** An edge of ∂K_a or ∂K_u with both endpoints in C has one endpoint in the component K_a (or K_u) of H[D]; the other endpoint is not in D (it would be in the same component), and it is a neighbour of D, so it is in A. Hence every edge of 𝓔_j joins a vertex of D to a vertex of A, and the latter is in I_{j+1}.

*(2) Lower bounds.* For a ∈ I_j apply Lemma 3 with K = K_a, y = M(a): |E^a| ≥ d. If |E^a| = d, then K_a = {M(a)}. Indeed, by Lemma 3(ii) otherwise {a} is a component of G[V∖K_a], i.e. all neighbours of a are in K_a. But a has a neighbour outside K_a: if a = a₀, this is y ∈ K_u ≠ K_{a₀}. If a ≠ a₀, let i be the least index with a ∈ I_i; then 1 ≤ i ≤ j and a is an endpoint of an edge of E^u or of E^{a′} with a′ ∈ I_{i−1}, so a ≠ a′ and a has a neighbour in K_u ≠ K_a or in K_{a′} ≠ K_a.
For K_u apply Lemma 3 with K = K_u, the vertex y, and a₀: |E^u| ≥ d. If |E^u| = d, then K_u = {y}, because a₀ has the neighbour M(a₀) ∈ K_{a₀} outside K_u.

*(3) Counting.* The sets E^u and E^a, a ∈ I_j, are pairwise disjoint: each of their edges has exactly one endpoint in D, and this endpoint lies in the corresponding component. So |𝓔_j| = |E^u|+Σ_{a∈I_j}|E^a|, and all these edges join I_{j+1} to V∖I_{j+1}. Summing degrees over I_{j+1},
  d|I_{j+1}| = |𝓔_j| + n₁ + 2n₂ = d(|I_j|+1) + X_j, X_j = Σ_{a∈I_j}(|E^a|−d) + (|E^u|−d) + n₁ + 2n₂ ≥ 0,
where n₁ is the number of edges between I_{j+1} and V∖I_{j+1} that are not in 𝓔_j, and n₂ is the number of edges inside I_{j+1}.

*(4) Every a ∈ I_j has a contribution to X_j within distance ρ.* We claim that for every a ∈ I_j at least one of the following holds:
- (α) there is b ∈ I_j with dist(a,b) ≤ ρ and |E^b| ≥ d+1;
- (β) dist(a,a₀) ≤ ρ and |E^u| ≥ d+1;
- (γ) there is an edge that is not in 𝓔_j and has an endpoint in I_{j+1}∩B(a,ρ).

Suppose none of them holds for a. Call a vertex v a *good singleton* if {v} = K_b and v = M(b) for some b ∈ I_j, or if {v} = K_u and v = y. We show by induction on m that every v with dist(a,v) = m ≤ r₀ is in I_{j+1} or is a good singleton. For m = 0 this holds since a ∈ I_{j+1}. Let m < r₀, dist(a,v′) = m, v adjacent to v′, dist(a,v) = m+1.

– If v′ ∈ I_{j+1}: since (γ) fails and m ≤ ρ, the edge v′v is in 𝓔_j. If v′v ∈ E^b with b ∈ I_j, then v ∈ K_b and dist(b,v′) ≤ r₁+1, so dist(a,b) ≤ m+r₁+1 ≤ ρ. Since (α) fails, |E^b| = d, so by (2) K_b = {M(b)}, hence v = M(b) is a good singleton. If v′v ∈ E^u, then v ∈ K_u and dist(a₀,v′) ≤ r₁+1, so dist(a,a₀) ≤ ρ; since (β) fails, |E^u| = d and by (2) K_u = {y}; so v = y is a good singleton.

– If v′ is a good singleton, say {v′} = K_b, v′ = M(b), b ∈ I_j: b is adjacent to v′, so dist(a,b) ≤ m+1 ≤ ρ, and ∂K_b consists of the d edges at v′. All of them have the endpoint v′ ∈ B(b,1) ⊂ B(b,r₁), so they are all in E^b ⊂ 𝓔_j; by (1) all neighbours of v′ are in I_{j+1}. So v ∈ I_{j+1}. If {v′} = K_u, v′ = y, the same argument with a₀ in place of b (y is adjacent to a₀) shows that all d edges at y are in E^u, and v ∈ I_{j+1}.

So all vertices of B(a,r₀) are in I_{j+1} ⊂ A or are good singletons, which belong to D. An edge of G between two vertices of I_{j+1}∩B(a,r₀) is not in 𝓔_j (edges of 𝓔_j have an endpoint in D), so it would give (γ). Two adjacent good singletons would lie in the same component of H[D], which is impossible because these components are single vertices. So G[B(a,r₀)] is bipartite, which contradicts the choice of r₀. This proves the claim.

*(5) Growth.* By (4), assign to every a ∈ I_j one contribution: a vertex b as in (α), the set E^u as in (β), or an edge as in (γ). A vertex b with |E^b| ≥ d+1 contributes at least 1 to X_j and is assigned to at most |B_ρ| vertices a; the same holds for E^u; an edge as in (γ) with one endpoint in I_{j+1} contributes 1 (it is counted in n₁) and is assigned to at most |B_ρ| vertices; an edge with both endpoints in I_{j+1} contributes 2 and is assigned to at most 2|B_ρ| vertices. So |I_j| ≤ |B_ρ|X_j, and by (3)
  |I_{j+1}| ≥ |I_j| + X_j/d ≥ (1+c)|I_j| for all 0 ≤ j < j₀.
Hence |I_{j₀}| ≥ (1+c)^{j₀}. But I_{j₀} ⊂ B(a₀,(r₁+1)j₀), so |I_{j₀}| ≤ |B_{(r₁+1)j₀}| < (1+c)^{j₀}. This contradiction proves the lemma. ∎

*Where the hypotheses are used:* one-endedness in Lemma 3; non-bipartiteness in (4); subexponential growth in (5) only. For the bipartite square lattice the lemma is false (see Section 8).

---

## 5. Improving a matching along a path

### Lemma 5
*Let M be a matching of G (finite or infinite), u ≠ u′ two vertices that are not matched by M, and P a path in G from u to u′ with L edges. Let N = ⋃_{z∈P}B(z,r−1), and let C be the union of N and of the M-partners of the vertices of N. Then there is a matching M′ of G such that*
- *(i) M and M′ have the same edges outside C: every edge of M is contained in C or disjoint from C, and M′ arises from M by replacing the edges contained in C by other edges contained in C;*
- *(ii) every vertex matched by M is matched by M′;*
- *(iii) at least one of u, u′ is matched by M′.*

*Moreover |C| ≤ 2(L+1)|B_{r−1}| and C ⊂ ⋃_{z∈P}B(z,r).*

**Proof.** If v ∈ N is matched, its partner is in C. If v ∈ C∖N, then v is the partner of a vertex of N ⊂ C. So M is the disjoint union of M_C = {e ∈ M : e ⊂ C} and of edges disjoint from C, and the vertices of C not matched by M_C are exactly the vertices of C not matched by M. By definition of N, P ⊂ C^{(r)}; as P is connected, u and u′ are in the same component of G[C^{(r)}]. By the consequence of Lemma 4, M_C is not a maximum matching of G[C]. By Berge's theorem (a matching of a finite graph is maximum if and only if it has no augmenting path) we reach a maximum matching M′_C of G[C] from M_C by successively replacing the matching by its symmetric difference with the edge set of an augmenting path. Each such step keeps all matched vertices matched. By the consequence of Lemma 4 for M′_C, not both u and u′ are unmatched by M′_C. Put M′ = (M∖M_C)∪M′_C. The bounds for C are clear from its definition: partners are neighbours. ∎

---

## 6. Proof of Theorem 1

**Preliminaries on 𝒢.** Let X₀ be the set of x such that for every n the rooted ball of radius n around x in 𝒢 is isomorphic to the rooted ball (B(o,n),o) of G. X₀ is Borel. By a compactness argument (König's lemma, G is locally finite) x ∈ X₀ if and only if the component of x is isomorphic to G by an isomorphism that maps x to o; as G is vertex-transitive, X₀ is the set of all x whose component is isomorphic to G. So X₀ is a union of components and μ(X₀) = 1. We replace X by X₀.

(MT) *Mass transport.* For every Borel F: X×X → [0,∞] that vanishes on pairs of points in different components, ∫Σ_yF(x,y)dμ(x) = ∫Σ_yF(y,x)dμ(x). 
*Proof.* By (KST) below, applied to the line graph, 𝒢 has a Borel proper edge colouring with finitely many colours, so 𝒢 is a finite union of graphs of Borel involutions φ: Y → Y without fixed points, Y ⊂ X Borel. Each such φ preserves μ: let 𝒰 be a countable algebra of Borel sets that separates the points of X, and let N(x) be the set of neighbours of x. For U, U′ ∈ 𝒰 let Y_{U,U′} be the Borel set of x ∈ Y with x ∈ U, φ(x) ∈ U′, U∩N(φ(x)) = {x} and U′∩N(x) = {φ(x)}. These countably many sets cover Y, because N(x) and N(φ(x)) are finite. If A ⊂ Y_{U,U′} is Borel and B = φ(A), then every x ∈ A has exactly one neighbour in B and every y ∈ B has exactly one neighbour in A; so the defining identity of a p.m.p. graphing gives μ(A) = μ(B). Hence φ preserves μ, and so do finite compositions of such involutions on their domains. The set of all pairs of points in the same component is a countable union of graphs of such compositions, which can be made disjoint by restricting them to Borel sets. For F supported on the graph of one μ-preserving Borel bijection θ: Y₁ → Y₂ the identity is ∫_{Y₁}F(x,θ(x))dμ(x) = ∫_{Y₂}F(θ^{−1}(y),y)dμ(y), and the general case follows by summation. ∎

(KST) A Borel graph on a standard Borel space with all degrees ≤ Δ has a Borel proper colouring with Δ+1 colours (A. S. Kechris, S. Solecki, S. Todorcevic, Adv. Math. 141 (1999) 1–44, Proposition 4.6).

By a Borel linear order on X we can choose, in a Borel way, one element from each nonempty finite set that is assigned to a point or to a finite set in a Borel way. All choices below are made in this way.

**Construction.** We construct Borel matchings M₀ = ∅, M₁, M₂, … of 𝒢. Let U_n be the set of points not matched by M_n; U₀ = X. Let n ≥ 1, L_n = 2^n, and suppose M_{n−1} is given.

Let 𝒯_n be the standard Borel space of all unordered pairs π = {x,y}, x ≠ y, dist(x,y) ≤ L_n. For π ∈ 𝒯_n choose a shortest path P_π from x to y in 𝒢, and put N⁺_π = ⋃_{z∈P_π}B(z,r). Two pairs π ≠ π′ are in conflict if N⁺_π∩N⁺_{π′} ≠ ∅. The conflict graph is Borel and has bounded degree, because each point lies in N⁺_π for a bounded number of π. By (KST) there is a Borel proper colouring of the conflict graph with colours 1, …, m_n. Put M_{n,0} = M_{n−1}. For i = 1, …, m_n obtain M_{n,i} from M_{n,i−1} as follows: for every π = {x,y} of colour i such that neither x nor y is matched by M_{n,i−1}, let C_π be the set C of Lemma 5 for the matching M_{n,i−1} and the path P_π, and replace the matching inside C_π as in Lemma 5. Since C_π ⊂ N⁺_π, the sets C_π for different π of colour i are disjoint; by Lemma 5(i) the replacements do not interfere, and M_{n,i} is a Borel matching. We call these π *processed* at stage n. Put M_n = M_{n,m_n}.

**The unmatched sets are separated.** Matched points stay matched, by Lemma 5(ii). For every π = {x,y} ∈ 𝒯_n, after its colour has been treated at least one of x, y is matched. So any two different points of U_n in the same component have distance > L_n = 2^n. Hence for h = 2^{n−1} the balls B(u,h), u ∈ U_n, are pairwise disjoint, and (MT) for F(x,u) = 1 if u ∈ U_n and dist(x,u) ≤ h gives |B_h|μ(U_n) ≤ 1. By Lemma 1, |B_h| ≥ h²/4 = 4^{n−2}, so
  μ(U_n) ≤ 4^{2−n} for n ≥ 1.

**The total change is finite.** Let Y_n be the set of points whose status in M_n (unmatched, or the partner) is different from the status in M_{n−1}. Each x ∈ Y_n lies in C_π for some processed π of stage n. For each processed π choose a point u(π) ∈ π that is unmatched before and matched after the processing of π. The map π ↦ u(π) is injective on the pairs processed at stage n: two different pairs of the same colour are disjoint sets (their sets N⁺ are disjoint), and a point that has become matched stays matched, so it cannot be chosen again for a later colour. Also u(π) ∈ U_{n−1}. Let F(x,u) be the number of processed π with x ∈ C_π and u = u(π). Then by (MT) and Lemma 5
  μ(Y_n) ≤ ∫Σ_uF(x,u)dμ(x) = ∫Σ_xF(x,u)dμ(u) ≤ 2(L_n+1)|B_{r−1}|·μ(U_{n−1}).
For n ≥ 2 this is at most 2(2^n+1)|B_{r−1}|4^{3−n} ≤ 256·|B_{r−1}|·2^{−n}. So Σ_nμ(Y_n) < ∞.

**The limit.** By the Borel–Cantelli lemma, almost every x lies in only finitely many Y_n, so its status in M_n is constant for n ≥ n(x). Let M be the set of (x,y) ∈ 𝒢 that belong to M_n for all sufficiently large n. M is Borel and symmetric, and every x has at most one y with (x,y) ∈ M. If x is in finitely many Y_n and is not in ⋂_nU_n, then x is matched in M_n for all large n (matched points stay matched), with the same partner for all large n, so x is matched by M. Since μ(⋂_nU_n) = 0, M is a measurable perfect matching. ∎

---

## 7. Proof of Corollary 2

Cay(Γ,S) is infinite, connected, vertex-transitive (Γ acts by left multiplication), one-ended and of subexponential growth.

**Non-bipartite case.** Let Γ act essentially freely and p.m.p. on (X,μ), and let 𝒢 = {(x,s·x) : x ∈ X, s ∈ S}, restricted to the free part. 𝒢 is symmetric because S = S^{−1}, it has no loops because 1 ∉ S, and it is a p.m.p. graphing because the action preserves μ. The map g ↦ g^{−1}·x is an isomorphism from Cay(Γ,S) onto the component of x: the edge {g,gs} goes to {g^{−1}x, s^{−1}g^{−1}x}. So Theorem 1 applies.
For the Bernoulli action (γω)(g) = ω(γ^{−1}g) on [0,1]^Γ (essentially free since Γ is infinite) let M be a measurable perfect matching of 𝒢, and define Φ(ω) = {{g,gs} : (g^{−1}ω, s^{−1}g^{−1}ω) ∈ M}. This is well defined because M is symmetric. The edge {γg,γgs} is in Φ(γω) if and only if ((γg)^{−1}γω, (γgs)^{−1}γω) = (g^{−1}ω, (gs)^{−1}ω) ∈ M, i.e. if and only if {g,gs} ∈ Φ(ω); so Φ is Γ-equivariant. For almost every ω all points g^{−1}ω (g ∈ Γ) are matched by M exactly once, so Φ(ω) is a perfect matching.

**Bipartite case.** *Bowen–Kun–Sabok, "Perfect matchings in hyperfinite graphings", arXiv:2106.01988, Theorem 1.4:* let Γ be a finitely generated group (infinite); if Γ is not isomorphic to ℤ⋉Δ for a finite normal subgroup Δ of odd order, then every bipartite Cayley graph of Γ admits a factor-of-IID perfect matching almost surely. A group ℤ⋉Δ with Δ finite has two ends, so a one-ended Γ is not of this form. ∎

**Remark (which groups are covered).** An infinite finitely generated group of subexponential growth is amenable, so by Stallings' theorem it is one-ended or two-ended (virtually ℤ). So Corollary 2 covers all finitely generated groups of subexponential growth that are infinite and not virtually cyclic: all virtually nilpotent groups that are not virtually cyclic, and all groups of intermediate growth.

---

## 8. Edge cases and sanity checks

1. *One-endedness cannot be dropped.* Let Γ = ℤ with generators ±1, ±2 (not bipartite, linear growth). In a perfect matching the number of edges {x,y} with x ≤ n < y changes by ±1 from n to n+1, so its parity alternates; this would give an equivariant proper 2-colouring of ℤ, which is not a factor of IID because factors of IID are mixing. In the proof, Lemma 1 fails (linear growth) and Lemma 3 fails (annuli around a are disconnected).
2. *Degree 3 and graphs with triangles.* In the case of d-cliques (for example the Cayley graph obtained by replacing every vertex of a 3-regular graph by a triangle) the matching is explicit.
3. *Bipartite graphs.* Lemma 4 is false: in a box of the square lattice with more black than white points, D consists of black points only, all components of H[D] are single vertices and unmatched black points are "mobile" only within their colour class. In the proof this corresponds to X_j = 0. Two unmatched points of different colours can be deep inside in the same component.
4. *Numerical test* (`code_A/keylemma_test.py`, output `code_A/keylemma_test.out`; not part of the proof): boxes with random holes near the boundary in three non-bipartite one-ended Cayley graphs (two generating sets of ℤ², and the kagome lattice, a Cayley graph of the wallpaper group p3). Whenever D met the core of the box, one component of H[D] contained the whole core. For the bipartite control (square lattice) this failed in every trial, as it must.
5. *Order of the constants:* d, r₀ (odd cycle), r₁ (Lemma 3), ρ, c, then j₀ (growth), then r. None depends on n, C, M or on the graphing.

---

## 9. Match with the sheet N196

- *Verbatim (Bowen–Kun–Sabok, Question 1.5):* "Does every one-ended Cayley graph admit a factor of iid perfect matching a.s.?" **Answered: yes for every Cayley graph of every one-ended group of subexponential growth.** The non-amenable case is known (Csóka–Lippner). **Open:** one-ended amenable groups of exponential growth (for example BS(1,2) with its standard generators, lamplighter groups, Sol lattices) with non-bipartite Cayley graphs.
- *Verbatim (Lyons–Nazarov):* "Does one exist? In the case of the usual Cayley graph of ℤ, the answer is no […] However, this may be the only exception." For groups of subexponential growth the exceptions are among the two-ended groups.
- The factor-of-IID statements of the sheet for wallpaper groups, for flat 3-manifold groups (tricosm, hexacosm) and for the finite-order mapping tori are special cases. The sheet's *Borel* statements (matchings defined at every point) are not.

## 10. Novelty and credit

*Searches (21–22 December 2026):* arXiv full search for perfect matchings with "hyperfinite", "amenable", "Borel", "measurable", "graphing", "factor of iid" (all titles read), tilings of amenable groups; papers citing arXiv:2106.01988 and Csóka–Lippner by web search; new submissions in LO, DS, GR, PR, CO, OA since 8 December. No paper treats non-bipartite one-ended amenable Cayley graphs in this generality; G. Kun, arXiv:2106.02013v3, Question 5.1, restates the problem. **Verdict: new as far as we can tell.**

*Credit.* Lemma 2 is due to Csóka and Lippner. That small separations force two ends (Lemma 1) is due to Imrich–Seifter and DeVos–Mohar (arXiv:1110.4885, Corollary 1.17, gives the better bound |B_n| > n(n+1)/2); the short proof above is written for this report. Making a measurable matching perfect by augmentations with summable cost is the method of Lyons–Nazarov and Csóka–Lippner. New here: Lemma 3, Lemma 4 and the scale-by-scale pairing of unmatched points in Section 6.

## 11. What an auditor should attack hardest

1. Lemma 4, step (2): that |E^a| = d forces K_a to be a single vertex for *every* a ∈ I_j (including a₀), i.e. that "all neighbours of a are in K_a" is really excluded.
2. Lemma 4, step (4): the induction, and that all sets E^b that occur are inside C.
3. Lemma 4, step (5): the counting of assignments.
4. Lemma 3, Case 1, when K or V∖K is infinite, and when Q_y or Q_a is finite but not contained in the ball.
5. Section 6: injectivity of π ↦ u(π), and that Lemma 5 is applied to the current matching M_{n,i−1}.
6. Lemma 1(d): that both limit sets are infinite.

## 12. Proposed sheet text (LaTeX)

```latex
\item[(9)] \emph{All one-ended groups of subexponential growth.} Let $G$ be an infinite connected vertex-transitive graph that is
one-ended, not bipartite and of subexponential growth. Then every p.m.p.\ graphing with components isomorphic to $G$ has a measurable
perfect matching. Consequently, for every finitely generated one-ended group $\Gamma$ of subexponential growth and every finite symmetric
generating set $S$, $\mathrm{Cay}(\Gamma,S)$ has an FIID perfect matching (bipartite case: \cite[Theorem~1.4]{BKS}). This answers
Question~1.5 of \cite{BKS} for these groups.

\emph{Proof in brief.} (a) In a one-ended vertex-transitive graph of degree $d$ either the $d$-cliques give an invariant perfect matching,
or near every edge $ya$ with $y\in K$, $a\notin K$ at least $d+1$ edges leave $K$, unless $K$ or its complement is a single vertex there.
(b) Let $M$ be a maximum matching of a finite induced subgraph $G[C]$. If two vertices missed by $M$ were joined by a path that stays at
distance $\ge r(G)$ from the complement of $C$, then exploring from the Gallai--Edmonds component of one of them would produce sets that
grow by a fixed factor in each step, because every ball contains an odd cycle; this contradicts subexponential growth.
(c) Hence two unmatched vertices at distance $L$ can be improved by changing the matching at $O(L)$ vertices. Doing this for all pairs at
distance $\le 2^n$, $n=1,2,\dots$, leaves an unmatched set of measure $O(4^{-n})$ after stage $n$ and changes the matching on a set of
measure $O(2^{-n})$; by the Borel--Cantelli lemma the matchings converge.

\emph{Still open:} one-ended amenable groups of exponential growth, e.g.\ $BS(1,2)$ with generators $a^{\pm1},t^{\pm1}$.
```
Bibliography data used: E. Csóka, G. Lippner, *Invariant random matchings in Cayley graphs*, Groups Geom. Dyn. 11 (2017) 211–243, arXiv:1211.2374; M. Bowen, G. Kun, M. Sabok, arXiv:2106.01988; A. S. Kechris, S. Solecki, S. Todorcevic, *Borel chromatic numbers*, Adv. Math. 141 (1999) 1–44; L. Lovász, M. D. Plummer, *Matching Theory*, North-Holland 1986; M. DeVos, B. Mohar, arXiv:1110.4885; W. Imrich, N. Seifter, Discrete Math. 73 (1989) 111–117.

## Errata after the audit (21 December 2026, 23:58 PT)

The hostile audit (`audit_hostile_A.md`) and the blind reconstruction (`blind_reconstruction_A.md`) found no mathematical error. The following corrections concern references and wording; the text above is otherwise unchanged.

1. **Lemma 2, Section 10, bibliography.** The journal version is E. Csóka, G. Lippner, *Invariant random perfect matchings in Cayley graphs*, Groups Geom. Dyn. 11 (2017), no. 1, 211–243, Lemma 2.6 and Corollary 2.7 (= Lemma 2.5 and Corollary 2.6 of arXiv:1211.2374v1).
2. **Section 8, item 3.** Replace "In the proof this corresponds to X_j = 0" by: "In the proof, step (4) fails for the points deep inside I_j, and X_j counts only the edges at the outer boundary of I_{j+1}; so I_j may grow like the balls of G."
3. **Section 9, "Open".** The list of examples is superseded: one-ended amenable groups of exponential growth are settled in `targets/fiid-matching-exponential`.
4. **Section 10.** Question 5.1 of Kun asks for which groups every free p.m.p. ergodic action and every generating set gives a measurable perfect matching; it does not restate the problem.
5. **Corollary 2, last sentence.** By Bowen–Kun–Sabok, Proposition 9.7, it also holds when Cay(Γ,S) is bipartite.
6. **Section 12 (sheet text).** Not used as proposed: Theorem 1 is contained in Theorem 1 of `targets/fiid-matching-exponential`, because a p.m.p. graphing whose components are isomorphic to an amenable vertex-transitive graph is hyperfinite (blind reconstruction of that target, remark at the end of Section 10). The sheet mentions the different proof.
