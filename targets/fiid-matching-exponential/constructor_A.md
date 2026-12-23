Curated by Paata Ivanisvili

# Measurable perfect matchings in one-ended hyperfinite graphings that are not bipartite (problem N196)

Constructor A. Started 21:53 PT, Monday 21 December 2026; this version 22:43 PT.

**Status: PROVED** (complete proof below; to be audited). Every hyperfinite p.m.p. graphing whose components are isomorphic to one fixed one-ended, non-bipartite, vertex-transitive graph has a measurable perfect matching. There is **no growth assumption**, so BS(1,2), the lamplighter groups, the Sol lattices and all other one-ended amenable groups are covered, with every finite generating set whose Cayley graph is not bipartite. Together with two known results (non-amenable groups: Csóka–Lippner; bipartite Cayley graphs: Bowen–Kun–Sabok) this answers Question 1.5 of Bowen–Kun–Sabok: **every Cayley graph of every one-ended finitely generated group has a factor-of-IID perfect matching.** With the audited result on two-ended groups on the sheet (item (6)(e)) it answers the question of Lyons and Nazarov completely. The paper of Bowen–Kun–Sabok is an arXiv preprint; therefore their proof in the case that is needed here (regular, one-ended) was checked and is reproduced in Appendix A, so that the answer to Question 1.5 rests on refereed results and on this file only. Not claimed: Borel matchings defined at every point, rates or tail bounds, any novelty in Appendix A.

The proof does not use the report on subexponential growth except for one short known lemma (Lemma 1), whose proof is repeated here.

---

## 1. Claims

Throughout, for a graph G with vertex set V and a set S ⊂ V, ∂S is the set of edges of G with exactly one endpoint in S.

> **Theorem 1.** Let G be an infinite, connected, locally finite, vertex-transitive simple graph that is one-ended and not bipartite. Let 𝒢 be a hyperfinite p.m.p. graphing on a standard probability space (X,μ) such that for μ-almost every x the component of x is isomorphic to G. Then 𝒢 has a measurable perfect matching.
>
> **Theorem 2 (graphings that need not be transitive).** Let 𝒢 be a hyperfinite p.m.p. graphing such that almost every component is infinite, connected and one-ended. Suppose that there are c ∈ (0,1), L ∈ ℕ and a Borel function w on the edges of 𝒢 with values in [c,1] such that for almost every component (V,E): (a) Σ_{e∋x} w(e) = 1 for every x ∈ V; (b) Σ_{e∈∂S} w(e) ≥ 1+c for every finite S ⊂ V such that |S| ≥ 3 is odd; (c) through every x ∈ V there is a closed walk of odd length ≤ L. Then 𝒢 has a measurable perfect matching. (For a d-regular graphing and w = 1/d, condition (b) says that |∂S| ≥ d+1 for all finite sets S whose size is odd and at least 3.)
>
> **Corollary 3.** Let Γ be a finitely generated one-ended amenable group and S a finite symmetric generating set, 1 ∉ S, such that Cay(Γ,S) is not bipartite. Then for every essentially free p.m.p. action of Γ on a standard probability space the graph with edges {x, s·x} (s ∈ S) has a measurable perfect matching. In particular Cay(Γ,S) has a factor-of-IID perfect matching.
>
> **Corollary 4 (Question 1.5 of Bowen–Kun–Sabok).** Every Cayley graph of every one-ended finitely generated group has a factor-of-IID perfect matching. [Uses Csóka–Lippner, Theorem 1.1, for non-amenable groups, and Bowen–Kun–Sabok, Theorem 1.4 or Appendix A, for bipartite Cayley graphs of amenable groups.]
>
> **Corollary 5 (the question of Lyons and Nazarov).** Let Γ be an infinite finitely generated group and S a finite symmetric generating set, 1 ∉ S. Then Cay(Γ,S) has a factor-of-IID perfect matching if and only if Γ is not of the form ℤ⋉Δ with Δ a finite normal subgroup of odd order. [Uses in addition item (6)(e) of the sheet N196.]
>
> **Corollary 6 (automorphism-equivariant version).** Let G be an infinite, connected, locally finite, vertex-transitive simple graph that is amenable, one-ended and not bipartite. Then G has a perfect matching that is an Aut(G)-equivariant factor of IID labels on V.

**Definitions.** Graphs are simple. *One-ended:* infinite, connected, locally finite, and G∖F has exactly one infinite component for every finite F ⊂ V. *Amenable graph:* inf |∂F|/|F| = 0 over finite nonempty F ⊂ V. *P.m.p. graphing:* a symmetric Borel set 𝒢 ⊂ X×X without points (x,x), with finite vertex degrees bounded by a constant, such that every Borel bijection θ: Y₁ → Y₂ between Borel subsets of X with θ(x) in the component of x for all x preserves μ. (By the edge colouring theorem of Kechris–Solecki–Todorcevic this is equivalent to ∫_A #{y∈B:(x,y)∈𝒢}dμ(x) = ∫_B #{y∈A:(x,y)∈𝒢}dμ(x) for all Borel A, B.) ℛ denotes the relation "in the same component"; it is a countable Borel equivalence relation. *Hyperfinite:* for every κ > 0 there is a Borel equivalence relation ℱ ⊂ ℛ with finite classes such that μ{x : some neighbour y of x has (x,y) ∉ ℱ} ≤ κ. (If ℛ is, up to a null set, an increasing union of finite Borel equivalence relations ℱ_n, this holds with ℱ = ℱ_n, n large, because the degrees are finite.) *Matching:* a set of pairwise disjoint edges; for graphings a symmetric Borel subset of 𝒢 in which every x has at most one partner. *Measurable perfect matching:* a Borel matching for which μ-a.e. x has a partner. *Cay(Γ,S)* has edges {g,gs}, and Γ acts by left multiplication. *Factor-of-IID perfect matching:* a measurable Γ-equivariant map from [0,1]^Γ (product Lebesgue measure, defined almost everywhere) to sets of edges whose values are almost surely perfect matchings; in Corollary 6 the same with [0,1]^V and Aut(G).

**Claim ledger**

| Item | Content | Tag |
|---|---|---|
| Lemma 1 | edge cuts: \|∂F\| ≥ d+1 for \|F\| ≥ 2, or a partition into d-cliques | [proved], self-contained; known (Csóka–Lippner) |
| Lemma 2 | one end: finite connected sets with \|∂S\| ≤ k have bounded diameter | [proved], self-contained |
| Proposition 3 | fractional correction of a matching inside the perfect matching polytope | [proved] |
| Proposition 4 | rounding on the finite pieces of a hyperfinite exhaustion | [proved], uses Edmonds' matching polytope theorem |
| Proposition 5 | stability: small unmatched set ⇒ small change suffices | [proved] |
| Theorem 1 | | [proved] |
| Theorem 2 | | [proved] |
| Corollary 3 | | [proved], uses the Ornstein–Weiss theorem |
| Proposition A | bipartite regular one-ended hyperfinite graphings (Bowen–Kun–Sabok, Corollary 1.2) | [proved] in Appendix A from the existence of one-ended spanning trees (Timár; Conley–Gaboriau–Marks–Tucker-Drob); **not new** |
| Corollary 4 | | [proved], given Csóka–Lippner, Thm 1.1 (refereed), and Bowen–Kun–Sabok, Thm 1.4 (arXiv preprint; replaced by Proposition A if one prefers) |
| Corollary 5 | | [conditional on the same and on item (6)(e) of the sheet, audited there] |
| Corollary 6 | | [proved] |

**Published results used as black boxes.** Edmonds' matching polytope theorem (Section 4); the Ornstein–Weiss theorem (only Corollary 3); Csóka–Lippner, Bowen–Kun–Sabok and the sheet as listed (only Corollaries 4 and 5); one-ended spanning trees, the theorems of Krein–Milman and Choquet and Ekeland's variational principle (only Appendix A). Standard facts of descriptive set theory (Lusin–Novikov) are used without comment for Borel choices.

---

## 2. Conventions

For a function z on the edges and a set F of edges, z(F) = Σ_{e∈F}z(e). E_x is the set of edges at the vertex x, and E(S) the set of edges with both endpoints in S. dist is the graph distance, B(x,n) the closed ball, and |B_n| its size in a vertex-transitive graph. For a matching M, U(M) is the set of unmatched vertices. Two matchings *differ at x* if the status of x (unmatched, or its partner) is not the same; then some edge of M△M′ contains x.

(MT) *Mass transport.* If F: X×X → [0,∞] is Borel and vanishes outside ℛ, then ∫Σ_yF(x,y)dμ(x) = ∫Σ_yF(y,x)dμ(x). (By Lusin–Novikov ℛ is a countable disjoint union of graphs of Borel bijections between Borel sets; these preserve μ; sum up.)

Null sets that are unions of components are deleted whenever convenient. All choices from finite sets are made in a Borel way.

---

## 3. Two lemmas on vertex-transitive graphs

Let G be as in Theorem 1, with vertex set V, edge set E and degree d. We have d ≥ 3, since an infinite connected 2-regular graph is a two-sided path, which has two ends.

### Lemma 1 (edge cuts)
*(a) |∂F| ≥ d for every finite nonempty F ⊂ V. (b) Either |∂F| ≥ d+1 for every finite F with |F| ≥ 2, or every vertex lies in exactly one d-clique of G and has exactly one edge that leaves it.*

(This is Lemma 2.5 with Corollary 2.6 of Csóka–Lippner, Groups Geom. Dyn. 11 (2017) 211–243. Used: G infinite, connected, vertex-transitive, d ≥ 3.)

**Proof.** For finite A, B ⊂ V we have

(S1) |∂(A∩B)| + |∂(A∪B)| ≤ |∂A| + |∂B|,  (S2) |∂(A∖B)| + |∂(B∖A)| ≤ |∂A| + |∂B|.

Indeed, let e_{ij} be the number of edges between P_i and P_j, where P₁ = A∩B, P₂ = A∖B, P₃ = B∖A, P₄ = V∖(A∪B). The right side is (e₁₃+e₁₄+e₂₃+e₂₄)+(e₁₂+e₁₄+e₂₃+e₃₄); it exceeds the left side of (S1) by 2e₂₃ and that of (S2) by 2e₁₄.

(a) Let κ be the minimum of |∂F| over finite nonempty F, and let F attain it with |F| minimal. If φ ∈ Aut(G) and F∩φ(F) ≠ ∅, then by (S1) |∂(F∩φ(F))| = κ, and φ(F) = F by minimality of |F|. So if x, y ∈ F and φ(x) = y, then φ(F) = F: the stabilizer of F is transitive on F, and all x ∈ F have the same number j of edges leaving F. Here j ≥ 1 because ∂F ≠ ∅, and d−j ≤ |F|−1. So κ = |F|j ≥ (d−j+1)j = d+(j−1)(d−j) ≥ d.

(b) Suppose that some finite F with |F| ≥ 2 has |∂F| = d, and choose it with |F| minimal. If |F| = 2, then |∂F| ≥ 2d−2 > d; so |F| ≥ 3.
*Claim: if |F′| = |F|, |∂F′| = d and F∩F′ ≠ ∅, then F′ = F.* Otherwise m = |F∖F′| = |F′∖F| ≥ 1. If m ≥ 2, then |∂(F∖F′)| = d by (S2) and (a), and 2 ≤ |F∖F′| < |F|, a contradiction. If m = 1, then |∂(F∩F′)| = d by (S1) and (a), and 2 ≤ |F∩F′| = |F|−1, a contradiction.
By the claim with F′ = φ(F), the stabilizer of F is transitive on F. As in (a), d = |F|j ≥ d+(j−1)(d−j), so j = 1 or j = d; and j = d would give |F| = 1. So j = 1, |F| = d, and every vertex of F has d−1 neighbours in F: F is a d-clique, and each of its vertices has exactly one edge leaving F. By transitivity every vertex lies in a d-clique. Every d-clique K has |K| = d = |F| and |∂K| = d, so it satisfies the hypotheses made on F, and by the claim two different d-cliques are disjoint. ∎

**Consequence.** In the second case of (b), {(x,y) ∈ 𝒢 : x, y are not contained in a common d-clique of 𝒢} is a Borel set and a measurable perfect matching of 𝒢 (an edge that leaves the d-clique of x is not contained in any d-clique, because x is in only one). So Theorem 1 holds in this case. **From now on, in Sections 3–6, we assume**

 (∗) |∂F| ≥ d+1 for every finite F ⊂ V with |F| ≥ 2.

### Lemma 2 (one end)
*For every k ≥ 1 there is D(k) < ∞ such that dist(p,p′) ≤ D(k) for all p, p′ ∈ S whenever S ⊂ V is finite, G[S] is connected and |∂S| ≤ k.*

**Proof.** Suppose that for some k there are finite connected sets S_n with |∂S_n| ≤ k whose diameters tend to infinity. Let I_n be the infinite component of G∖S_n. As G is connected, there is an edge x_ny_n with x_n ∈ S_n and y_n ∈ I_n. Choose ψ_n ∈ Aut(G) with ψ_n(x_n) = o, a fixed vertex. Passing to a subsequence we may assume that ψ_n(y_n) = y does not depend on n and that ψ_n(S_n) converges pointwise to a set S ⊂ V. An edge of ∂S belongs to ∂ψ_n(S_n) for all large n; so |∂S| ≤ k.

*S and V∖S are infinite.* Let m ≥ 1. For large n, S_n is not contained in B(x_n,m); a path in G[S_n] from x_n to a point outside this ball contains points at all distances 0,1,…,m from x_n. So |ψ_n(S_n)∩B(o,m)| ≥ m+1 for large n, and |S∩B(o,m)| ≥ m+1. In the same way, I_n is infinite, connected, contains y_n and is disjoint from S_n, so |B(y,m)∖ψ_n(S_n)| ≥ m+1 and |B(y,m)∖S| ≥ m+1.

Let F be the finite set of endpoints of the edges of ∂S. It is nonempty, because G is connected. Every component of G∖F contains a neighbour of F, so there are finitely many components, and each of them is contained in S or in V∖S. Since S∖F and (V∖S)∖F are infinite, G∖F has at least two infinite components. This contradicts one-endedness. ∎

---

## 4. The two main steps

Let L be the length of a shortest odd cycle of G. By transitivity every vertex lies on a cycle of length L. Put b = |B_L|.

### Proposition 3 (fractional correction)
*For every ε ∈ (0,1) there is an integer R = R(G,ε) ≥ 1 with the following property. Let M be a matching of G and U = U(M). Then there is a function z: E → [0,1] such that*
- *(i) z(E_x) = 1 for every x ∈ V;*
- *(ii) z(∂S) ≥ 1 for every finite S ⊂ V with |S| odd;*
- *(iii) Σ_{e∈E_x}|z(e)−1_M(e)| ≤ ε for every x ∈ V with dist(x,U) > R.*

*If M is a Borel matching of a graphing 𝒢 whose components are isomorphic to G, then there is a Borel function z on the edges of 𝒢 that has these properties in every component.*

**Proof.** Put
  δ = ε/4, k = ⌊2d/δ⌋, D = D(k) (Lemma 2), R = ⌈dk(2D+2+b)/δ⌉.

*Step 1: the interpolation.* For an edge e let dist(e,U) be the smaller one of the distances of its endpoints to U (= ∞ if U = ∅), and
  t(e) = max{δ, 1 − dist(e,U)/R} ∈ [δ,1].
If p is an endpoint of e and p′ an endpoint of e′, then dist(e,U) ≤ dist(p,U) ≤ dist(p′,U)+dist(p,p′) ≤ dist(e′,U)+1+dist(p,p′). By symmetry,

(4.1) |t(e)−t(e′)| ≤ (dist(p,p′)+1)/R.

Let z₀(e) = (1−t(e))1_M(e)+t(e)/d and η(x) = 1−z₀(E_x). If x ∈ U, then t = 1 on E_x, so η(x) = 0. If x ∉ U and e_x ∈ M is the matching edge at x, then

(4.2) η(x) = 1−(1−t(e_x))−(1/d)Σ_{e∈E_x}t(e) = (1/d)Σ_{e∈E_x}(t(e_x)−t(e)), hence |η(x)| ≤ 1/R by (4.1) with p = p′ = x.

*Step 2: local correction of the vertex sums; here an odd cycle is used.* For x ∈ V choose a cycle x = x₀, x₁, …, x_{L−1}, x_L = x of odd length L, and let h_x(x_ix_{i+1}) = (−1)^i/2 for 0 ≤ i ≤ L−1, h_x = 0 on all other edges. At x_i with 1 ≤ i ≤ L−1 the two edges of the cycle have opposite signs. At x₀ both have the sign +, since L−1 is even. So h_x(E_v) = 1 if v = x and h_x(E_v) = 0 if v ≠ x. Put
  z = z₀ + Σ_{x∈V}η(x)h_x.
For an edge e with an endpoint p only x ∈ B(p,L) contribute, and |h_x| ≤ 1/2. So

(4.3) |z(e)−z₀(e)| ≤ b/(2R) for every e ∈ E.

By construction z(E_v) = z₀(E_v)+η(v) = 1, which is (i). Moreover, as R ≥ bd/δ,

(4.4) z(e) ≥ t(e)/d − b/(2R) ≥ δ/d − δ/(2d) = δ/(2d) > 0 for every e ∈ E,

and with (i) 0 ≤ z ≤ 1.

*Step 3: the odd sets; here one-endedness is used.* Let S ⊂ V be finite with |S| odd. Some component of G[S] has an odd number of vertices, and its boundary is contained in ∂S. So we may assume that G[S] is connected. If |S| = 1, then z(∂S) = 1 by (i). If |∂S| ≥ 2d/δ, then z(∂S) ≥ 1 by (4.4). So let |S| ≥ 3 and |∂S| < 2d/δ. Then d+1 ≤ |∂S| ≤ k by (∗), and all distances between points of S are at most D by Lemma 2. Every edge of ∂S has an endpoint in S.

– *Case 1: M∩∂S ≠ ∅.* Let e₁ ∈ M∩∂S and τ = t(e₁) ≥ δ. By (4.1), |t(e)−τ| ≤ (D+1)/R for all e ∈ ∂S, so z₀(e) ≥ (1−τ)1_M(e)+τ/d−2(D+1)/R. With (4.3)
  z(∂S) ≥ (1−τ)|M∩∂S| + τ|∂S|/d − k(2(D+1)/R+b/(2R)) ≥ (1−τ)+τ(1+1/d) − k(2D+2+b)/R ≥ 1+δ/d−δ/d = 1.

– *Case 2: M∩∂S = ∅.* Then M matches the vertices of S∖U among themselves, so |S∖U| is even; since |S| is odd, S∩U ≠ ∅. So dist(e,U) ≤ D and t(e) ≥ 1−D/R for all e ∈ ∂S, and by (4.3)
  z(∂S) ≥ |∂S|(1/d − D/(dR) − b/(2R)) ≥ (d+1)/d − k(D+b)/R ≥ 1+1/d−δ/d ≥ 1.

This proves (ii).

*Step 4.* Let dist(x,U) > R. For e ∈ E_x we have dist(e,U) ≥ dist(x,U)−1 ≥ R, so t(e) = δ. By (4.3) and R ≥ bd/δ
  Σ_{e∈E_x}|z(e)−1_M(e)| ≤ Σ_{e∈E_x}(δ1_M(e)+δ/d) + db/(2R) ≤ 2δ+δ/2 ≤ ε.

In a graphing all steps are Borel: distances to a Borel set are Borel functions, the cycles can be chosen in a Borel way, and all sums are finite. ∎

**Edmonds' matching polytope theorem** (J. Edmonds, *Maximum matching and a polyhedron with 0,1-vertices*, J. Res. Nat. Bur. Standards 69B (1965) 125–130; A. Schrijver, *Combinatorial Optimization*, Springer 2003, Corollary 25.1a). Let H = (Q,E_H) be a finite graph. A vector ζ ∈ ℝ^{E_H} is a convex combination of incidence vectors of matchings of H if and only if ζ ≥ 0, Σ_{e∋x}ζ(e) ≤ 1 for every x ∈ Q, and ζ(E_H(S)) ≤ (|S|−1)/2 for every S ⊂ Q with |S| odd.

### Proposition 4 (rounding on finite pieces)
*Let 𝒢 be a hyperfinite p.m.p. graphing on (X,μ), M a Borel matching of 𝒢, and z a Borel function on the edges with values in [0,1] that satisfies (i) and (ii) of Proposition 3 in almost every component. Let β = ∫Σ_{e∈E_x}|z(e)−1_M(e)|dμ(x). Then for every κ > 0 there is a Borel matching M′ of 𝒢 such that μ(U(M′)) ≤ 2κ and M, M′ differ on a set of measure at most 2β+3κ.*

**Proof.** Let ℱ be as in the definition of hyperfiniteness for κ, and Y the set of points that have a neighbour outside their ℱ-class; μ(Y) ≤ κ. Let Q be a class of ℱ and H_Q = (Q,E(Q)) the induced finite graph.

*The restriction of z to E(Q) satisfies Edmonds' conditions for H_Q:* z ≥ 0; Σ_{e∈E_x∩E(Q)}z(e) ≤ z(E_x) = 1; and for S ⊂ Q with |S| odd, counting every edge of E(S) twice and using the boundary ∂S in the full graph,
  2z(E(S)) = Σ_{x∈S}z(E_x) − z(∂S) = |S| − z(∂S) ≤ |S|−1.
So z|_{E(Q)} = Σ_iλ_i1_{N_i} with matchings N_i of H_Q, λ_i > 0, Σλ_i = 1.

For a matching N of H_Q let u(N) = |Q|−2|N| be the number of its unmatched points in Q, and v(N) = Σ_{x∈Q}#{e ∈ E_x∩E(Q) : e ∈ N△M}. Both averages can be computed from z:
  Σ_iλ_iu(N_i) = |Q|−2z(E(Q)) = Σ_{x∈Q}z(E_x∖E(Q)) ≤ |Q∩Y|,
  Σ_iλ_iv(N_i) = Σ_{x∈Q}Σ_{e∈E_x∩E(Q)}|z(e)−1_M(e)|.
For the second line note that Σ_iλ_i|1_{N_i}(e)−1_M(e)| is z(e) if e ∉ M and 1−z(e) if e ∈ M, i.e. it is |z(e)−1_M(e)|.

Let β′ = max{β,κ} and Φ_Q(N) = u(N)/κ+v(N)/β′. Let N_Q be a matching of H_Q that minimizes Φ_Q, chosen in a Borel way, and M′ = ⋃_QN_Q. This is a Borel matching of 𝒢. Since a minimum is at most the average,
  Φ_Q(N_Q) ≤ |Q∩Y|/κ + (1/β′)Σ_{x∈Q}Σ_{e∈E_x}|z(e)−1_M(e)|.
By (MT) for the relation ℱ, ∫f dμ = ∫|[x]_ℱ|^{−1}Σ_{y∈[x]_ℱ}f(y)dμ(x) for every Borel f ≥ 0. So the last inequality can be integrated:
  μ(U(M′))/κ + (1/β′)∫#{e ∈ E_x : e ∈ M△M′, e ⊂ [x]_ℱ}dμ(x) ≤ μ(Y)/κ+β/β′ ≤ 2.
Hence μ(U(M′)) ≤ 2κ, and the set of x that lie on an edge of M△M′ inside their class has measure at most 2β′ ≤ 2β+2κ. An edge of M△M′ that is not inside a class belongs to M, and its endpoints are in Y. So M and M′ differ on a set of measure at most 2β+3κ. ∎

---

## 5. Stability

### Proposition 5
*Let G be as in Theorem 1 with (∗). For every ε ∈ (0,1) there is ν = ν(G,ε) > 0 such that the following holds for every hyperfinite p.m.p. graphing 𝒢 with components isomorphic to G. If M is a Borel matching of 𝒢 with μ(U(M)) ≤ ν and η > 0, then there is a Borel matching M′ of 𝒢 with μ(U(M′)) ≤ η such that M and M′ differ on a set of measure at most ε.*

**Proof.** Let R = R(G,ε/8) be the number of Proposition 3 and ν = ε/(16|B_R|). Let z be the Borel function of Proposition 3 for M and ε/8. By (MT) the set of x with dist(x,U(M)) ≤ R has measure at most |B_R|ν = ε/16. By (i), Σ_{e∈E_x}|z(e)−1_M(e)| ≤ 2 for every x. So the number β of Proposition 4 satisfies β ≤ ε/8+2ε/16 = ε/4. Apply Proposition 4 with κ = min{η/2, ε/6}: μ(U(M′)) ≤ 2κ ≤ η, and M, M′ differ on a set of measure at most 2β+3κ ≤ ε/2+ε/2 = ε. ∎

**The point.** ν depends on ε only, while η is arbitrary. So no rate is needed: the unmatched set can be made as small as we like in one step, at a price that depends only on the size of the present unmatched set.

---

## 6. Proof of Theorem 1

Delete a null set so that all components are isomorphic to G. If the second case of Lemma 1(b) holds, see the consequence after Lemma 1. Otherwise (∗) holds. Let ν_n = min{ν(G,2^{−n}), 2^{−n}} for n ≥ 1.

*Start.* The constant function z = 1/d satisfies (i), and it satisfies (ii) by Lemma 1(a). Proposition 4 for M = ∅, this z and κ = ν₁/2 gives a Borel matching M₁ with μ(U(M₁)) ≤ ν₁.

*Iteration.* Given a Borel matching M_n with μ(U(M_n)) ≤ ν_n, Proposition 5 with ε = 2^{−n} and η = ν_{n+1} gives a Borel matching M_{n+1} with μ(U(M_{n+1})) ≤ ν_{n+1} such that M_n and M_{n+1} differ only on a set Y_n with μ(Y_n) ≤ 2^{−n}.

*Limit.* Σμ(Y_n) < ∞. By the Borel–Cantelli lemma, for almost every x there is n(x) such that the status of x in M_n is the same for all n ≥ n(x). Let M be the set of all (x,y) ∈ 𝒢 that belong to M_n for all sufficiently large n. It is a Borel matching. Suppose that the status of x is eventually constant and x has no partner in M. Then x ∈ U(M_n) for all n ≥ n(x). The set of these x is contained in ⋃_m⋂_{n≥m}U(M_n), which is a null set because μ(U(M_n)) ≤ ν_n → 0. So M is a measurable perfect matching. ∎

---

## 7. Proof of the corollaries

**Corollary 3.** Restrict the action to its free part and let 𝒢 = {(x,s·x) : s ∈ S}. It is symmetric since S = S^{−1}, has no loops since 1 ∉ S, and is a p.m.p. graphing since the action preserves μ. The map g ↦ g^{−1}·x is an isomorphism from Cay(Γ,S) onto the component of x (the edge {g,gs} goes to {g^{−1}x, s^{−1}g^{−1}x}). By the Ornstein–Weiss theorem (D. Ornstein, B. Weiss, Bull. Amer. Math. Soc. 2 (1980) 161–164; A. Connes, J. Feldman, B. Weiss, Ergodic Theory Dynam. Systems 1 (1981) 431–450: the orbit equivalence relation of a p.m.p. action of a countable amenable group is hyperfinite up to a null set) 𝒢 is hyperfinite. Cay(Γ,S) is infinite, connected, locally finite, vertex-transitive, one-ended and not bipartite. So Theorem 1 applies.
For the factor of IID take the Bernoulli action (γω)(g) = ω(γ^{−1}g) on [0,1]^Γ, which is essentially free, a measurable perfect matching M of 𝒢, and Φ(ω) = {{g,gs} : (g^{−1}ω, s^{−1}g^{−1}ω) ∈ M}. The edge {γg,γgs} is in Φ(γω) if and only if (g^{−1}ω, s^{−1}g^{−1}ω) ∈ M, i.e. {g,gs} ∈ Φ(ω). So Φ is Γ-equivariant, and its values are almost surely perfect matchings. ∎

**Corollary 4.** Let Γ be one-ended. If Γ is not amenable: Csóka–Lippner, Theorem 1.1 ("Let Γ be a finitely generated non-amenable group with finite symmetric generating set S […] Then there is a factor of IID on G that is almost surely a perfect matching"). If Γ is amenable and Cay(Γ,S) is not bipartite: Corollary 3. If Γ is amenable and Cay(Γ,S) is bipartite: Bowen–Kun–Sabok, Theorem 1.4 ("if Γ is not isomorphic to ℤ⋉Δ for a finite normal subgroup Δ of odd order, then every bipartite Cayley graph of Γ admits a factor of iid perfect matching a.s."); a group ℤ⋉Δ with Δ finite is two-ended, so a one-ended Γ is not of this form. ∎

**Corollary 5.** If Γ is non-amenable, it is not of the form ℤ⋉Δ with Δ finite, and Csóka–Lippner applies. An infinite finitely generated amenable group has one or two ends (a group with infinitely many ends contains a free group of rank 2 by Stallings' theorem). The one-ended case is Corollary 4, and a one-ended group is not of the form ℤ⋉Δ with Δ finite. For two-ended groups the statement is item (6)(e) of the sheet: a Cayley graph of a two-ended group Γ has a factor-of-IID perfect matching if and only if Γ has no finite normal subgroup of odd order with quotient ℤ. (Γ/Δ ≅ ℤ means Γ ≅ ℤ⋉Δ, because ℤ is free.) ∎

**Corollary 6.** Let A = Aut(G), o ∈ V, and let A_x be the stabilizer of x.

*(1) Unimodularity:* |A_xy| = |A_yx| for all x, y ∈ V. For adjacent x, y let 𝒪 be the A-orbit of (x,y) in V×V. Every vertex is the first member of p = |A_xy| pairs of 𝒪 and the second member of q = |A_yx| pairs of 𝒪. For finite F ⊂ V count the pairs of 𝒪 with first member in F, and those with second member in F. Pairs inside F are counted in both, so |p−q||F| ≤ |∂F|. As G is amenable, p = q. A is a locally compact group (topology of pointwise convergence) with compact open stabilizers; if m is a left Haar measure, m(A_x) = |A_xy|m(A_x∩A_y) and m(A_y) = |A_yx|m(A_x∩A_y). So m(A_x) = m(A_y) for adjacent x, y, hence for all x, y because G is connected, and the claim follows. Consequently Σ_yf(o,y) = Σ_yf(y,o) for every f: V×V → [0,∞] that is invariant under the diagonal action of A (compare the numbers of pairs in each orbit).

*(2) The graphing.* Let Ω be the set of injective ω ∈ [0,1]^V, with the product Lebesgue measure ℙ (Ω has full measure), and let (aω)(v) = ω(a^{−1}v). A acts freely on Ω. Let X = A_o\Ω. Since A_o is compact and acts continuously on the Polish space Ω, X is a standard Borel space; let μ be the image of ℙ. For ω ∈ Ω and v ∈ V choose a ∈ A with a(o) = v and put π_ω(v) = [a^{−1}ω] ∈ X; this does not depend on the choice of a, and π_{gω}(gv) = π_ω(v) for g ∈ A. The map π_ω is injective: if [a^{−1}ω] = [a′^{−1}ω], then ka^{−1}ω = a′^{−1}ω with k ∈ A_o, so a′ka^{−1} = 1 by freeness, and a(o) = a′k(o) = a′(o). Let 𝒢 = {(π_ω(o),π_ω(v)) : ω ∈ Ω, v adjacent to o}. Since π_{a^{−1}ω}(u) = π_ω(a(u)), the component of [ω] is π_ω(V), and π_ω is an isomorphism from G onto it. For Borel F ≥ 0 supported on ℛ we have ∫Σ_yF(x,y)dμ(x) = Σ_vf(o,v) with f(u,v) = 𝔼F(π_ω(u),π_ω(v)), which is invariant under A; so (1) gives the mass transport identity, and 𝒢 is a p.m.p. graphing.

*(3) Hyperfiniteness.* Let ε > 0 and let F ⊂ V be finite with o ∈ F and |∂F| ≤ ε|F| (translate F by an automorphism to get o ∈ F). For x ∈ V let 𝒮_x = {aF : a ∈ A, a(o) = x}, a finite family of finite sets that contain x, and |𝒮_x| does not depend on x. By a measure-preserving Borel isomorphism [0,1] → [0,1]×[0,1] split every label ω(x) into independent uniform labels ω₁(x), ω₂(x), and derive from ω₂(x) a Poisson process of rate 1 on [0,∞) with points s_{x,1} < s_{x,2} < … and independent uniform numbers ξ_{x,1}, ξ_{x,2}, …, all independent. Almost surely ω₁ is injective, so the finite subsets of V of a given size can be ordered by comparing the increasingly ordered lists of their ω₁-labels lexicographically; this order is A-equivariant. Let T_{x,i} be the element with number ⌈|𝒮_x|ξ_{x,i}⌉ of 𝒮_x in this order. Given ω₁, the sets T_{x,i} are independent and uniformly distributed on 𝒮_x, and independent of the times. We say that T_{x,i} arrives at time s_{x,i}. Every v ∈ V is contained in infinitely many arriving sets, and only finitely many sets containing v arrive before a given time; let α(v) = (x,i) be the index of the first arriving set T_{x,i} that contains v. The classes {v : α(v) = (x,i)} ⊂ T_{x,i} are finite and form an A-equivariant random partition of V; it defines a Borel equivalence relation ℱ ⊂ ℛ with finite classes on X.
For adjacent v, v′ consider the arrivals of sets that contain v or v′. The first one of them contains only one of v, v′ with probability λ_s/λ_h, where λ_s = Σ_xP(|T_{x,1}∩{v,v′}| = 1) and λ_h = Σ_xP(T_{x,1}∩{v,v′} ≠ ∅) are the rates. Otherwise it contains both, and α(v) = α(v′). By (1), λ_h ≥ Σ_xP(v ∈ T_{x,1}) = Σ_xP(x ∈ T_{v,1}) = |F|. Summing over the neighbours v′ of v and using (1) again, the expected number of neighbours v′ of v with α(v′) ≠ α(v) is at most |F|^{−1}Σ_x𝔼#{v′ adjacent to v : |T_{x,1}∩{v,v′}| = 1} = |F|^{−1}Σ_x𝔼#{x′ adjacent to x : |T_{v,1}∩{x,x′}| = 1} = 2|∂F|/|F| ≤ 2ε. So 𝒢 is hyperfinite.

*(4) Conclusion.* By Theorem 1, 𝒢 has a measurable perfect matching M. Put Φ(ω) = {{u,v} ∈ E : (π_ω(u),π_ω(v)) ∈ M}. Since π_{gω}(gu) = π_ω(u), Φ(gω) = gΦ(ω) for g ∈ A, and almost surely Φ(ω) is a perfect matching of G. ∎

(For a Cayley graph of an amenable group, Corollary 6 contains the factor-of-IID statement of Corollary 3, since Γ ⊂ Aut(Cay(Γ,S)); so that statement does not depend on the Ornstein–Weiss theorem.)

---

## 8. Proof of Theorem 2

The proof is the same, with w in place of 1/d and with the graph distance replaced by a distance ϱ between edges that is adapted to the small cuts. Delete a null set so that all components satisfy the hypotheses. Let Δ = ⌊1/c⌋. By (a) and w ≥ c all degrees are at most Δ. Let b = L(1+Δ+…+Δ^L); then L·|B(x,L)| ≤ b for every x.

**(1) Bond sets.** Let G = (V,E) be a component. A finite nonempty S ⊂ V is a *bond set* if G[S] and G[V∖S] are connected. For k ∈ ℕ let ℬ_k be the family of bond sets with |∂S| ≤ k.

*(1a) Every edge e ∈ E belongs to ∂S for only finitely many S ∈ ℬ_k.* Otherwise there are an orientation e = xy and pairwise different S₁, S₂, … ∈ ℬ_k with x ∈ S_n, y ∉ S_n. Only finitely many connected sets of a given size contain x, so |S_n| → ∞. Pass to a subsequence that converges pointwise to a set S. Then |∂S| ≤ k. As in the proof of Lemma 2, S is infinite, because S_n is connected and contains x, and V∖S is infinite, because V∖S_n is infinite and connected and contains y. So removing the finite set of endpoints of ∂S leaves at least two infinite components, a contradiction to one-endedness.

*(1b) For every finite S ⊂ V with |S| odd there is a bond set S′ with |S′| odd and ∂S′ ⊂ ∂S.* Let S₁ be a component of G[S] with |S₁| odd; ∂S₁ ⊂ ∂S. G∖S₁ has finitely many components, one infinite component I and finite ones K₁, …, K_m (m ≥ 0). Each of them is joined to S₁ by an edge and not to the others. So the boundaries of I, K₁, …, K_m are contained in ∂S₁. The sets V∖I = S₁∪K₁∪…∪K_m and K_i are bond sets. Since |V∖I| = |S₁|+Σ|K_i|, one of the finite sets V∖I, K₁, …, K_m has an odd number of elements. Take it as S′.

**(2) The distance ϱ.** Fix k. Join two different edges e, e′ ∈ E if they have a common endpoint or if e, e′ ∈ ∂S for some S ∈ ℬ_k. By (1a) this defines a locally finite connected graph on the set E. Let ϱ be its graph distance. Balls of ϱ are finite.

**(3) Fractional correction.** Let δ ∈ (0,1), k = ⌊2/(cδ)⌋, ϱ as in (2) for this k, and R = ⌈(k(2+b)+Δb)/(cδ)⌉. Let M be a matching and U = U(M). Let Z be the set of all edges e that have an endpoint in U, or that belong to ∂S for some S ∈ ℬ_k with |S| odd and M∩∂S = ∅. Put
  t(e) = max{δ, 1−ϱ(e,Z)/R} (= δ if Z = ∅), z₀ = (1−t)1_M+tw, η(x) = 1−z₀(E_x).
*Claim: there is a function z: E → [0,1] that satisfies (i) and (ii) of Proposition 3 and*

*(iii′) Σ_{e∈E_x}|z(e)−1_M(e)| ≤ 3δ for every x ∈ V such that ϱ(e,Z) ≥ R for all e ∈ E_x.*

*Proof.* We have |t(e)−t(e′)| ≤ 1/R if e, e′ have a common endpoint or lie in ∂S for the same S ∈ ℬ_k. If x ∈ U, then E_x ⊂ Z, so t = 1 on E_x and η(x) = 1−w(E_x) = 0. If x ∉ U with matching edge e_x, then η(x) = t(e_x)−Σ_{e∈E_x}t(e)w(e) = Σ_{e∈E_x}w(e)(t(e_x)−t(e)), so |η(x)| ≤ 1/R.
For x ∈ V choose a closed walk x = x₀, x₁, …, x_ℓ = x with ℓ ≤ L odd, and let h_x = ½Σ_{i=0}^{ℓ−1}(−1)^i1_{{x_i,x_{i+1}}}. Then h_x(E_v) = ½Σ_{i=0}^{ℓ−1}(−1)^i([x_i=v]+[x_{i+1}=v]) = ½([x₀=v]+(−1)^{ℓ−1}[x_ℓ=v]) = [x=v], and |h_x| ≤ L/2. Put z = z₀+Σ_xη(x)h_x. Then z(E_v) = 1 for all v, which is (i). Only x ∈ B(p,L) contribute at an edge with endpoint p, so |z−z₀| ≤ b/(2R). Hence z ≥ cδ−b/(2R) ≥ cδ/2, because t ≥ δ, w ≥ c and R ≥ b/(cδ).

(ii): By (1b) it is enough to consider a bond set S with |S| odd. If |S| = 1, use (i). If |∂S| ≥ 2/(cδ), use z ≥ cδ/2. Otherwise |S| ≥ 3, S ∈ ℬ_k and w(∂S) ≥ 1+c.
– If there is e₁ ∈ M∩∂S, let τ = t(e₁) ≥ δ. For e ∈ ∂S we have |t(e)−τ| ≤ 1/R, so z₀(e) ≥ (1−τ)1_M(e)+τw(e)−1/R. So z(∂S) ≥ (1−τ)+τ(1+c)−k(1/R+b/(2R)) ≥ 1+cδ−k(2+b)/R ≥ 1.
– If M∩∂S = ∅, then ∂S ⊂ Z by the definition of Z, so t = 1 on ∂S and z(∂S) ≥ w(∂S)−kb/(2R) ≥ 1+c−cδ ≥ 1.

(iii′): t = δ on E_x, so the sum is at most Σ_{e∈E_x}(δ1_M(e)+δw(e))+Δb/(2R) ≤ 2δ+δ/2. ∎

In the graphing z is Borel if M is Borel. (The finite subsets of components form a standard Borel space; for a finite set S the connectedness of G[V∖S] means that any two of the finitely many neighbours of S are joined by a path that avoids S, which is a countable union of Borel conditions.)

**(4) The exceptional set in (iii′) is small.** *For all δ (with k, R as in (3)) and all κ′ > 0 there is ν > 0 such that, for every Borel matching M with μ(U(M)) ≤ ν, the set of x for which some e ∈ E_x has ϱ(e,Z) < R has measure at most κ′.*

*Proof.* Let A_x be the set of all u for which there are e ∈ E_x and an edge e′ with ϱ(e,e′) < R such that u is an endpoint of e′ or u ∈ S for some S ∈ ℬ_k with e′ ∈ ∂S. By (1a) and (2), A_x is finite; it does not depend on M. Let ϱ(e,Z) < R for some e ∈ E_x, and let e′ ∈ Z with ϱ(e,e′) < R. Either e′ has an endpoint in U, or e′ ∈ ∂S with S ∈ ℬ_k, |S| odd and M∩∂S = ∅. In the second case M matches the points of S∖U among themselves, so |S∖U| is even and S∩U ≠ ∅. In both cases A_x∩U ≠ ∅.
Let f₁, f₂, …: X → X be Borel maps such that A_x = {f_j(x) : 1 ≤ j ≤ |A_x|} for all x. Choose J with μ{x : |A_x| > J} ≤ κ′/2. If μ(U) = 0, then the union of the components that meet U is a null set and contains f_j^{−1}(U). So the finite measure U ↦ Σ_{j≤J}μ(f_j^{−1}(U)) is absolutely continuous with respect to μ, and there is ν > 0 such that it is at most κ′/2 whenever μ(U) ≤ ν. Finally {x : A_x∩U ≠ ∅} ⊂ {x : |A_x| > J} ∪ ⋃_{j≤J}f_j^{−1}(U). ∎

**(5) Conclusion.** Let ε ∈ (0,1), δ = ε/24, k and R as in (3), and ν = ν(ε) from (4) with κ′ = ε/16. Let M be a Borel matching with μ(U(M)) ≤ ν and η > 0. For the function z of (3), the number β of Proposition 4 satisfies β ≤ 3δ+2κ′ = ε/4, since Σ_{e∈E_x}|z(e)−1_M(e)| ≤ 2 always. Proposition 4 with κ = min{η/2, ε/6} gives a Borel matching M′ with μ(U(M′)) ≤ η that differs from M on a set of measure at most ε. This is the statement of Proposition 5 for 𝒢 (ν depends now on 𝒢, w and ε). The function w satisfies (i) and (ii) by (a) and (b), so it can be used instead of 1/d in the first step. The rest is the same as in Section 6. ∎

*Theorem 1 is the special case* w = 1/d, c = 1/d, L = length of a shortest odd cycle, (∗). The direct proof in Sections 4–6 is kept because it is shorter and gives a ν that depends only on G and ε.

---

## 9. Edge cases and sanity checks

1. *Two ends.* Let G = Cay(ℤ,{±1,±2}). There is no factor-of-IID perfect matching (the number of matching edges {x,y} with x ≤ n < y changes parity from n to n+1). In the proof Lemma 2 fails: an interval S has |∂S| = 6 for every length. For a long odd interval S that contains one unmatched point in the middle and is not crossed by M, z(∂S) ≈ 6δ/4 < 1.
2. *Bipartite graphs.* Step 2 of Proposition 3 needs an odd cycle, and Proposition 5 is false for bipartite graphs. Example: divide ℤ² (usual generators) into vertical strips of width ℓ and let M match every black point (i+j even) to its right neighbour in the strips with even number and to its left neighbour in the other strips. The unmatched points lie on the borders of the strips and have density 1/ℓ; on one border they are all black, on the next one all white. An alternating path that starts at one of them and ends at another one has length at least ℓ−O(1), so every matching whose unmatched set has density much smaller than 1/ℓ differs from M on a set of density at least about ½, for every ℓ. (Numerically the changed fraction is 1/2 for ℓ = 6, 10, 16, 24; `code_A/stability_test.out`.) In a non-bipartite graph an unmatched point can be cancelled "with itself" through odd cycles as far as the vertex sums are concerned, and only the odd-set inequalities remain; these are local because of one-endedness. For bipartite graphs the theorem of Bowen–Kun–Sabok is used.
3. *d-cliques.* Without (∗) there are odd sets S with |∂S| = d for d odd (the cliques), z(∂S) ≥ 1 has no room, and the argument breaks down; but then the matching is explicit.
4. *Disconnected S, S with holes, S containing several unmatched points, and sets crossed by many edges of M* are covered: only |M∩∂S| ≥ 1 is used in Case 1, and in Case 2 only S∩U ≠ ∅.
5. *Order of the constants in Section 4:* ε, then δ = ε/4, then k = ⌊2d/δ⌋, then D = D(k) from one-endedness, then R, then ν. No constant depends on M, on the finite pieces or on η.
6. *Numerical checks* (illustrations, not part of the proof). `code_A/check_z.py` (output `check_z.out`): on finite quotients of BS(1,2) (generators a^{±1}, t^{±1}; up to 3410 vertices), triangular lattice tori and a non-bipartite Cayley graph of a finite lamplighter group, the function z was computed for matchings with 2 or 4 unmatched points at mutual distance at least 10; the vertex sums are 1, z > 0, and the minimum odd cut of z (Gomory–Hu tree) is exactly 1, attained at single vertices. For the two-ended control, a cycle of length 600 with generators ±1, ±2, the minimum odd cut is 0.30 (R = 60) and 0.76 (R = 150), as it must fail. `code_A/stability_test.py` (output `stability_test.out`): for random matchings on a quotient of BS(1,2) with 2040 vertices, the fraction of vertices whose partner must change to reach the nearest perfect matching decreases from 0.23 to 0.008 as the density of unmatched points decreases from 0.13 to 0.001.

---

## 10. Match with the question on the sheet

- *Bowen–Kun–Sabok, Question 1.5 (verbatim):* "Does every one-ended Cayley graph admit a factor of iid perfect matching a.s.?" **Answer: yes** (Corollary 4). New here: amenable groups, non-bipartite Cayley graphs, for every growth rate. For the examples named as open on the sheet: BS(1,2) with {a^{±1},t^{±1}} (the relation tat^{−1}a^{−2} has odd length 5, so the graph is not bipartite), all lamplighter groups, Sol lattices, and the generating sets left open in items (7)(c) for ℤ^n⋊ℤ, n ≥ 4.
- *Lyons–Nazarov (verbatim):* "Does one exist? In the case of the usual Cayley graph of ℤ, the answer is no […] However, this may be the only exception." **Answer** (Corollary 5): the exceptions are exactly the Cayley graphs of the groups ℤ⋉Δ with Δ finite of odd order.
- *Vertex-transitive graphs.* By Corollary 6 and Proposition A (applied to the graphing in the proof of Corollary 6, if G is bipartite), every amenable one-ended vertex-transitive graph has a perfect matching that is an Aut(G)-factor of IID.
- *G. Kun, arXiv:2106.02013v3, Question 5.1 (verbatim):* "Which finitely generated groups admit a measurable perfect matching in their Schreier graphing of any pmp free ergodic action with respect to any finite symmetric set of generators?" Corollary 3, together with Bowen–Kun–Sabok, Corollary 1.2 ("Every regular hyperfinite one-ended bipartite graphing admits a measurable perfect matching") for bipartite graphs, shows that every one-ended amenable group has this property.
- *Remark (not claimed, not proved here).* The same argument with the k-factor polytope in place of the matching polytope should give k-regular spanning subgraphs for every 1 ≤ k < d in the setting of Theorem 1, the non-bipartite counterpart of Bowen–Kun–Sabok, Corollary 3.7.
- *What stays open:* Borel perfect matchings (at every point) for one-ended amenable groups; non-bipartite hyperfinite graphings without the uniform conditions of Theorem 2 (for instance w not bounded below, odd cycles only at unbounded distance, or nontrivial odd sets with w(∂S) = 1); optimal tail bounds.

---

## 11. Novelty and credit

*Read:* Bowen–Kun–Sabok (arXiv:2106.01988v2, Sections 1–6 and 9), Csóka–Lippner (arXiv:1211.2374, Sections 1–3), Kun (arXiv:2106.02013v3, introduction and Section 5), Timár (arXiv:1805.10690), Conley–Gaboriau–Marks–Tucker-Drob (arXiv:2104.07431, Section 2), Kastner–Lyons (arXiv:2310.20047v3), Bérczi–Imolay–Schweitzer (arXiv:2608.16464, introduction), Bernshteyn–Bowen–Weilacher (arXiv:2606.11558, introduction), Kun–Tóth (arXiv:2512.17071), Bowen–Poulin–Zomback (arXiv:2210.14300, introduction), Higgins–Spaas–Tenenbaum (arXiv:2602.05185, introduction and Section 7.1), the block N196 of the December 2026 sweep.

*Searched (21 December 2026):* arXiv title/abstract search, all titles read: "perfect matching" with hyperfinite (6 hits), with "factor of iid" (3), measurable with non-bipartite (2), "unimodular" (11), "amenable … group" (6), "measurable matchings hyperfinite" (6), "factor of iid" (31), "measurable perfect matching(s)" (8), Borel graphs with "perfect matching" (12), "one-ended" with "perfect matching" (9), measurable Tutte condition (3), and the newest 50 of "perfect matchings graphing"; web search with seven phrasings (Question 1.5, non-bipartite, Edmonds polytope, measurable Tutte theorem, BS(1,2) and lamplighters, theses, publication status of Bowen–Kun–Sabok). No paper treats non-bipartite one-ended amenable Cayley graphs or non-bipartite hyperfinite graphings; the recent papers above treat bipartite graphs, expansion, trees, or the Baire measurable setting for non-amenable graphs. Higgins–Spaas–Tenenbaum write (February 2026) that no measurable version of Tutte's theorem is known even for strictly expanding non-bipartite graphs.

*Verdict.* Theorems 1 and 2, Corollaries 3–6: **new as far as we can tell.** Known before: the non-amenable case (Csóka–Lippner), bipartite graphs (Bowen–Kun–Sabok; for non-amenable groups Lyons–Nazarov), abelian groups (Weilacher), and the special cases on the sheet; subexponential growth is the subject of a parallel report of this project with a different proof.

*Credit.* Lemma 1 is due to Csóka and Lippner. Lemma 2 is a routine limit argument. Making a matching perfect by successive changes of summable measure is the method of Lyons–Nazarov and Csóka–Lippner. Rounding points of a matching polytope in graphings is the method of Bowen–Kun–Sabok (in the bipartite case, where there are no odd-set inequalities); Edmonds' theorem is classical. New here: (1) the fractional correction (Proposition 3): the convex combination (1−t)1_M+t/d with a slowly varying weight t, corrected along odd cycles, lies in the perfect matching polytope, because one-endedness turns the odd-set inequalities that are not trivially true into local statements; (2) the stability statement (Proposition 5), in which the final unmatched measure is independent of the price, so that no quantitative bound on augmenting paths and no growth condition is needed.

## 12. What an auditor should attack hardest

1. Proposition 3, Step 3: in both cases ∂S is the boundary in the infinite graph; Case 1 uses only |M∩∂S| ≥ 1, Case 2 the parity of |S∖U|; check the constants k, D, R and that R is chosen after D.
2. Proposition 3, Step 2: h_x(E_v) = [x=v], and that η vanishes on U.
3. Proposition 4: Edmonds' inequalities for *all* odd S ⊂ Q, connected or not, follow from (ii); the two averages; the choice of β′ when β is small or 0.
4. Proposition 5: ν depends on ε only and not on η.
5. Lemma 2: the choice of the edge x_ny_n at the infinite component I_n, and that V∖S is infinite in the limit.
6. Theorem 2: (1b); that t = 1 on ∂S when M∩∂S = ∅; that the finite sets A_x in (4) do not depend on M; the absolute continuity argument.
7. Corollary 6, part (3): the rates λ_s, λ_h and the two uses of (1).
8. Appendix A (known result): the levels n₀ < … < n_k in A.2 (the text of Bowen–Kun–Sabok is short at this point) and the use of Choquet's theorem in A.4.

## 13. Proposed sheet text (LaTeX)

```latex
\item[(9)] \emph{All one-ended groups.} Let $G$ be an infinite connected locally finite vertex-transitive graph that is one-ended and not
bipartite. Then every hyperfinite p.m.p.\ graphing whose components are isomorphic to $G$ has a measurable perfect matching. Hence, for
every finitely generated one-ended amenable group $\Gamma$ and every finite symmetric generating set $S$ for which $\mathrm{Cay}(\Gamma,S)$
is not bipartite, the Schreier graph of every free p.m.p.\ action has a measurable perfect matching, and $\mathrm{Cay}(\Gamma,S)$ has an
FIID perfect matching. With \cite{CL} for non-amenable groups and \cite[Theorem~1.4]{BKS} for bipartite graphs this answers Question~1.5 of
\cite{BKS}: \textbf{every Cayley graph of every one-ended group has an FIID perfect matching.} With (6)(e) it answers the question of
\cite{LN}: a Cayley graph of an infinite finitely generated group $\Gamma$ has an FIID perfect matching if and only if $\Gamma$ is not of
the form $\Z\ltimes\Delta$ with $\Delta$ finite of odd order. More generally, a hyperfinite one-ended graphing has a measurable perfect
matching if it carries a fractional perfect matching $w\ge c>0$ with $w(\partial S)\ge1+c$ for all finite sets $S$ of odd size at least $3$
and if odd closed walks of bounded length pass through all vertices.

\emph{Proof in brief.} Let $d$ be the degree. Either the $d$-cliques of $G$ give an invariant perfect matching or $|\partial S|\ge d+1$ for
all finite $S$ with $|S|\ge2$ \cite{CL}. Let $M$ be a matching with unmatched set $U$ and let $t=\max(\delta,1-\mathrm{dist}(\cdot,U)/R)$.
The vertex sums of $(1-t)1_M+t/d$ are $1$ on $U$ and differ from $1$ by at most $1/R$ elsewhere; alternating weights along odd cycles
correct them, with an error $O(1/R)$ on every edge. The resulting function $z$ satisfies $z(\partial S)\ge1$ for every finite odd set $S$:
this is clear if $|\partial S|\ge 2d/\delta$; the other connected sets $S$ have bounded diameter, because $G$ has one end, so $t$ is nearly
constant on $\partial S$, and $z(\partial S)$ is at least about $(1-t)|M\cap\partial S|+t(1+1/d)$, where either $|M\cap\partial S|\ge1$ or $S$
meets $U$ and $t\approx1$. By the matching polytope theorem \cite{Edm}, applied on the finite pieces of a hyperfinite exhaustion, $z$ is an
average of matchings that are close to $M$ on average and leave only points near the boundaries of the pieces unmatched. So for every
$\varepsilon$ there is $\nu$ such that a matching with $\mu(U)\le\nu$ can be changed on a set of measure at most $\varepsilon$ into a
matching with an arbitrarily small unmatched set. Iterating with $\varepsilon_n=2^{-n}$ and using the Borel--Cantelli lemma gives a
measurable perfect matching.

\emph{Credit.} New as far as we can tell. The dichotomy for edge cuts is \cite[Lemma~2.5, Corollary~2.6]{CL}; rounding in the matching
polytope of a graphing was used in \cite{BKS} for bipartite graphs.
```
Bibliography data: J. Edmonds, *Maximum matching and a polyhedron with 0,1-vertices*, J. Res. Nat. Bur. Standards Sect. B **69B** (1965), 125–130 [Edm]; E. Csóka, G. Lippner, *Invariant random perfect matchings in Cayley graphs*, Groups Geom. Dyn. **11** (2017), 211–243, arXiv:1211.2374 [CL]; M. Bowen, G. Kun, M. Sabok, arXiv:2106.01988 [BKS]; Á. Timár, *One-ended spanning trees in amenable unimodular graphs*, Electron. Commun. Probab. **24** (2019), no. 72, arXiv:1805.10690; C. T. Conley, D. Gaboriau, A. S. Marks, R. D. Tucker-Drob, arXiv:2104.07431; D. Ornstein, B. Weiss, Bull. Amer. Math. Soc. (N.S.) **2** (1980), 161–164; A. Connes, J. Feldman, B. Weiss, Ergodic Theory Dynam. Systems **1** (1981), 431–450; A. Schrijver, *Combinatorial Optimization*, Springer, 2003.

---

## Appendix A. The bipartite case (Bowen–Kun–Sabok)

*Nothing in this appendix is new.* It is the proof of Bowen–Kun–Sabok, arXiv:2106.01988v2, Lemma 4.2, Proposition 5.2, Lemma 5.3, Proposition 6.2 and Theorem 6.4, for regular graphings, written out with two small changes (the choice of the levels in A.2; Ekeland's principle instead of a transfinite recursion in A.5). It is included because that paper is an arXiv preprint. For the Bernoulli action of a one-ended amenable group the tree needed in A.1 is provided by the refereed theorem of Timár.

> **Proposition A.** Let 𝒢 be a hyperfinite p.m.p. graphing that is d-regular and whose components are almost surely one-ended and bipartite. Then 𝒢 has a measurable perfect matching.

For a one-ended amenable group Γ with a bipartite Cayley graph this applies to the graphing of any free p.m.p. action, in particular to the Bernoulli action; so it gives the part of Bowen–Kun–Sabok, Theorem 1.4, that is used in Corollary 4.

As a one-ended graph has degree d ≥ 3 if it is regular, d ≥ 3. m(F) = ½∫#(F∩E_x)dμ(x) is the measure on Borel sets F of edges, N(K) is the set of vertices outside K that have a neighbour in K. We say that *K′ covers K* if K∪N(K) ⊂ K′.

**A.1 Connected toasts.** *After deleting a null set there is a Borel family 𝒯 of finite nonempty subsets of components such that (T1) every edge is contained in some K ∈ 𝒯; (T2) for different K, K′ ∈ 𝒯 either K′ covers K, or K covers K′, or (K∪N(K))∩K′ = ∅; (T3) for every K ∈ 𝒯 the graph induced on W_K = K∖⋃{K′ ∈ 𝒯 : K′ ⊊ K} is connected and nonempty.*

*Proof.* By Conley–Gaboriau–Marks–Tucker-Drob, arXiv:2104.07431, Lemma 2.10 (for factors of IID on unimodular amenable graphs: Timár, Electron. Commun. Probab. 24 (2019), no. 72, Theorem 1.1; this is Theorem 1 of arXiv:1805.10690v1) 𝒢 has a Borel spanning tree T that is one-ended on almost every component. Let p(x) be the next vertex after x on the unique ray of T from x, and D(x) = {y : p^j(y) = x for some j ≥ 0}. D(x) is finite, since otherwise T would have two ends. Let h(x) be the largest j such that x = p^j(y) for some y. Then h(p(x)) ≥ h(x)+1. Two sets D(x), D(y) are nested or disjoint. For every finite subset C of a component there are x with C ⊂ D(x) and h(x) arbitrarily large, because the rays from the points of C meet.
Choose 1 = n₁ < n₂ < … and let 𝒟_i be the family of the maximal sets among all D(x) with n_i ≤ h(x) < n_{i+1}. If n_{i+1} is large enough (given n₁, …, n_i), then the union of 𝒟_i has measure at least 1−2^{−i}, and the points in sets of 𝒟_{i−1} that are not covered by a set of 𝒟_i have total measure at most 2^{−i}. Let 𝒯′ be the family of all K ∈ ⋃𝒟_i such that K ∈ 𝒟_i is covered by some element of 𝒟_{i+1}. By the Borel–Cantelli lemma we may delete a null set and assume that for every x and all large i some element of 𝒟_i∩𝒯′ contains x.
(★) *If K, K′ ∈ 𝒯′ and K ⊊ K′, then K′ covers K.* Let K ∈ 𝒟_i, K′ ∈ 𝒟_j. By the heights j ≥ i, and j ≠ i because different elements of 𝒟_i are disjoint. Let K″ ∈ 𝒟_{i+1} cover K. K″ and K′ intersect, so they are nested. If j = i+1, they are equal; if j > i+1, the height of K″ is smaller, so K″ ⊂ K′.
Call K, K′ ∈ 𝒯′ neighbours if they are disjoint and N(K)∩K′ ≠ ∅, and let ∼ be the equivalence relation generated by this. *If K″ ∈ 𝒯′ covers K and K ∼ K′, then K″ covers K′:* we may assume that K, K′ are neighbours; then K″∩K′ ≠ ∅, and K″ ⊂ K′ is impossible since K ⊂ K″ is disjoint from K′; so K′ ⊊ K″, and (★) applies. Every K ∈ 𝒯′ is covered by some element of 𝒯′ (a larger one that contains a given point of K). So the classes of ∼ are finite, and no class contains two nested sets (the larger one would cover itself), i.e. the elements of a class are pairwise disjoint. For K ∈ 𝒯′ let K̄ be the union of its class, and 𝒯 = {K̄ : K ∈ 𝒯′}.
(T1): if xy is an edge and K ∈ 𝒯′ contains x, then an element of 𝒯′ that covers K contains y. (T2): let K̄₁ ≠ K̄₂ and (K̄₁∪N(K̄₁))∩K̄₂ ≠ ∅. There are K₁, K₂ in the two classes with (K₁∪N(K₁))∩K₂ ≠ ∅. They are not neighbours, so they intersect and are nested, say K₁ ⊊ K₂. Then K₂ covers K₁, hence every element of the class of K₁, and K̄₂ covers K̄₁. (T3): let K₁, …, K_r be the class of K, K_j = D(x_j), and V_j = K_j∖⋃{K′ ∈ 𝒯′ : K′ ⊊ K_j}. If K̄′ ⊊ K̄ for some K′ ∈ 𝒯′, then K′ intersects some K_j and is nested with it; K_j ⊂ K′ would imply that K′ covers K̄ ⊃ K̄′ ⊃ K′ or that K′ = K_j, which is impossible; so K′ ⊊ K_j. Conversely, if K′ ⊊ K_j, then K_j covers K̄′. So W_{K̄} = V₁∪…∪V_r. If v ∈ V_j and v ≠ x_j, then p(v) ∈ V_j, because a set D(y) that contains p(v) contains v. So V_j is connected and contains x_j. If uv is an edge with u ∈ K_i, v ∈ K_j, i ≠ j, then u ∈ V_i: otherwise u ∈ K′ ⊊ K_i with K′ ∈ 𝒯′, K_i covers K′ and v ∈ K_i, a contradiction; in the same way v ∈ V_j. So W_{K̄} is connected. ∎

**A.2 Cycles.** *Let L ⊂ 𝒢 be a Borel set of edges that is a union of vertex-disjoint two-sided infinite paths. For all k ∈ ℕ and ε > 0 there are Borel families 𝒞₁, …, 𝒞_k of finite cycles of 𝒢 such that the cycles in each 𝒞_i are pairwise edge-disjoint, every edge outside L lies on at most one cycle of 𝒞₁∪…∪𝒞_k, and the edges of L that lie on a cycle of 𝒞_i for every i ≤ k have measure at least m(L)−ε.*

*Proof.* Two elements of 𝒯 with a common point are nested, by (T2). So the elements of 𝒯 that contain a given edge form a chain. The chain is infinite: if K is one of them, there is an edge that leaves K, it is contained in some K′ ∈ 𝒯, and K′ covers K. Let the rank rk(K) be the largest r for which there is a chain K₁ ⊊ … ⊊ K_r = K in 𝒯, and let 𝒯_n be the family of maximal elements of {K ∈ 𝒯 : rk(K) ≤ n}. Elements of 𝒯_n are pairwise disjoint. For every edge e and all n ≥ n(e) there is a unique element T_n(e) ∈ 𝒯_n that contains e; T_n(e) increases with n and takes infinitely many values. So we can choose n₀ < n₁ < … < n_k such that, for all e ∈ L outside a set of measure at most ε, T_{n₀}(e) exists and T_{n_{i−1}}(e) ⊊ T_{n_i}(e) for i = 1, …, k.
Fix i ≥ 1 and T ∈ 𝒯_{n_i}∖𝒯_{n_{i−1}}; then n_{i−1} < rk(T) ≤ n_i. Let K₁, …, K_r be the maximal elements of 𝒯 that are properly contained in T. By (T2) they are pairwise disjoint and not adjacent, and they are covered by T; so N(K_j) ⊂ W_T. Let L_T be the finite set of edges of L that have an endpoint in K₁∪…∪K_r. A vertex in K₁∪…∪K_r has degree 0 or 2 in L_T. So the set of vertices of odd degree in L_T is a subset of W_T with an even number of elements. Since W_T is connected, there is a set H_T of edges with both endpoints in W_T that has the same set of vertices of odd degree (add up modulo 2 paths in W_T that join these vertices in pairs). L_T and H_T are disjoint, and L_T∪H_T has even degree everywhere; so it is a union of edge-disjoint cycles. Let 𝒞_i consist of these cycles for all T ∈ 𝒯_{n_i}∖𝒯_{n_{i−1}}. They are edge-disjoint, because different T ∈ 𝒯_{n_i} are disjoint.
An edge outside L on a cycle of 𝒞_i is contained in W_T for some T as above. The sets W_K, K ∈ 𝒯, are pairwise disjoint, and rk(T) determines i; so such an edge lies on one cycle only. If e ∈ L is not exceptional and i ≤ k, then T = T_{n_i}(e) ∈ 𝒯_{n_i}∖𝒯_{n_{i−1}} and e ⊂ T_{n_{i−1}}(e) ⊊ T, so e ∈ L_T lies on a cycle of 𝒞_i. ∎

**A.3 Extreme points.** Let 𝒫 be the set of Borel functions z: 𝒢 → [0,1] on the edges (modulo null sets) with z(E_x) = 1 for almost every x. It contains the constant 1/d; it is convex, and compact and metrizable in the weak* topology of L^∞(m). *Every extreme point χ of 𝒫 has values in {0,½,1}, and L(χ) = {χ = ½} is, up to a null set, a union of vertex-disjoint two-sided infinite paths.*

*Proof.* Let 𝒩 = {0 < χ < 1}. If the edges of 𝒩 that lie on cycles contained in 𝒩 had positive measure, then for some ℓ and s > 0 there would be a Borel family of pairwise disjoint cycles of length ℓ in {s ≤ χ ≤ 1−s} that covers a set of positive measure (Kechris–Solecki–Todorcevic colouring of the intersection graph). ℓ is even. Adding and subtracting ±s alternately along these cycles gives two different elements of 𝒫 with mean χ, a contradiction. So 𝒩 is acyclic. A vertex cannot be on exactly one edge of 𝒩, because the vertex sum is an integer. On a finite piece of a hyperfinite exhaustion a forest has fewer edges than vertices; so the average degree of 𝒩 on the set V(𝒩) of its non-isolated vertices is at most 2, hence all degrees there are 2, and 𝒩 is a union of two-sided infinite paths. On each path the values alternate between a and 1−a. If a ≠ ½ on a set of paths of positive measure, then for some s > 0 we could add ±s, + on the edges with χ < ½ and − on those with χ > ½, or do the opposite, on the paths where s ≤ a ≤ 1−s, a ≠ ½; again χ would not be extreme. ∎

Let ℛ₀ be the set of all χ ∈ 𝒫 with the two properties in A.3, dist(χ,χ′) = m{χ ≠ χ′} and g(χ) = m(L(χ)).

**A.4 Improvement.** *If χ ∈ ℛ₀ and g(χ) > 0, there is χ′ ∈ ℛ₀ with χ′ ≠ χ and dist(χ,χ′) ≤ 3(g(χ)−g(χ′)).*

*Proof.* Let L = L(χ), let k be large, s = 1/(2k+4d), λ = 2ds < 1 and ρ = λ/d+(1−λ)χ ∈ 𝒫. Since d ≥ 2, 2s ≤ ρ ≤ 1−2s on all edges. Take 𝒞₁, …, 𝒞_k from A.2 with ε = g(χ)/2, and let ζ_i be ±s alternately along the cycles of 𝒞_i (they are even), and 0 elsewhere. Let Z₁, …, Z_k be independent random signs and Y = ρ+ΣZ_iζ_i. The vertex sums of Y are 1. For e ∉ L at most one ζ_i(e) is not 0, so 0 ≤ Y(e) ≤ 1. For e ∈ L, |Y(e)−½| ≤ λ/2+ks = (d+k)s ≤ ½. So Y ∈ 𝒫 for every choice of the signs.
For e ∉ L we have χ(e) ∈ {0,1}, so Y(e)−χ(e) has a constant sign, and 𝔼|Y(e)−χ(e)| = |ρ(e)−χ(e)| = λ|1/d−χ(e)|. Since ∫z dm = ½ for z ∈ 𝒫, 𝔼∫_{L^c}|Y−χ|dm ≤ λ(½+½) = 2ds. For e ∈ L that lies on a cycle of every 𝒞_i, Y(e)−½ is a constant plus s times a sum of k independent signs, so 𝔼|Y(e)−½| ≥ s𝔼|Z₁+…+Z_k| ≥ s√(k/3) (by symmetry, and by Hölder's inequality with 𝔼(ΣZ_i)² = k, 𝔼(ΣZ_i)⁴ ≤ 3k²). So 𝔼∫_L|Y−χ|dm ≥ s√(k/3)g(χ)/2. If k is so large that √(k/3)g(χ)/4 > 2d, we can fix the signs such that ∫_{L^c}|Y−χ|dm < ½∫_L|Y−χ|dm.
By Choquet's theorem Y is the barycentre of a probability measure ϑ on the extreme points of 𝒫. The function X ↦ ∫_{L^c}|X−χ|dm is affine and continuous on 𝒫 because χ ∈ {0,1} on L^c; so its ϑ-mean is its value at Y. The function X ↦ ∫_L|X−½|dm is convex and lower semicontinuous, so its ϑ-mean is at least its value at Y. Hence there is an extreme point χ′ with ∫_{L^c}|χ′−χ|dm < ½∫_L|χ′−χ|dm. By A.3, χ′ ∈ ℛ₀. Let A and B be the sets of edges outside L and in L where χ′ ≠ χ. Then |χ′−χ| ≥ ½ on A and = ½ on B, so m(A) < ½m(B), in particular m(B) > 0. As L(χ′) ⊂ (L∖B)∪A, g(χ′) ≤ g(χ)−m(B)+m(A) < g(χ)−½m(B), and dist(χ,χ′) = m(A)+m(B) < (3/2)m(B) < 3(g(χ)−g(χ′)). ∎

**A.5 Conclusion.** (ℛ₀, dist) is a complete metric space: a Cauchy sequence has a subsequence with summable distances, which is almost everywhere eventually constant by the Borel–Cantelli lemma; the limit χ is in 𝒫 and has values in {0,½,1}; every vertex lies on 0 or 2 edges of L(χ), and L(χ) contains no finite cycle, because such a cycle would be contained in L(χ_n) for large n. ℛ₀ is not empty, by the Krein–Milman theorem. The function g ≥ 0 is continuous, |g(χ)−g(χ′)| ≤ dist(χ,χ′). By Ekeland's variational principle (J. Math. Anal. Appl. 47 (1974) 324–353) there is χ* ∈ ℛ₀ such that g(χ′) > g(χ*)−dist(χ*,χ′)/3 for all χ′ ≠ χ* in ℛ₀. By A.4, g(χ*) = 0. So χ* has values in {0,1}, and {χ* = 1} is a measurable perfect matching. ∎

## Errata after the audit (21 December 2026, 23:58 PT)

The hostile audit (`audit_hostile_A.md`) and the blind reconstruction (`blind_reconstruction_A.md`) found no mathematical error. The following corrections concern references and wording; the text above is otherwise unchanged.

1. **Section 3, parenthesis after Lemma 1, and the credit line in Section 13.** "Lemma 2.5 with Corollary 2.6" of Csóka–Lippner are the numbers of arXiv:1211.2374v1. In the journal version (Groups Geom. Dyn. 11 (2017), 211–243) they are Lemma 2.6 and Corollary 2.7.
2. **Section 11.** "No paper treats non-bipartite one-ended amenable Cayley graphs …" must read "Apart from abelian groups (Weilacher, Theorem 2), no paper treats …".
3. **Section 13 (sheet text).** Replaced by the wording accepted in Section 9 of the audit ("almost all of whose components", "p.m.p.", "finitely generated", credit for abelian groups).
4. **Corollary 5 is no longer conditional on item (6)(e) of the sheet.** Section 4 of the audit contains a short independent proof for all groups with two ends and all generating sets, and Section 9 of the blind reconstruction contains another one for non-bipartite Cayley graphs.
5. **Labels on the edges.** Lyons and Nazarov allow i.i.d. labels on the vertices or on the edges. The answer is the same, because each of the two labelings is a factor of the other.
