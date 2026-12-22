Curated by Paata Ivanisvili

# Factor-of-IID colourings of regular trees: χ_IID(T_4) = 3 (problem N193)

Constructor A. Started 21:33 PT, Monday 21 December 2026.

**Status: PROVED** (complete proof below; to be audited). χ_IID(T_4) = 3, which answers Problem 4.1 of R. Thornton (arXiv:2402.02575), "Does F2 have a measurable 3-coloring?", positively; χ_IID(T_6) = 4 and χ_IID(T_5) ≤ 4; and an explicit entropy lower bound for all d. The upper bounds rest on (i) a general proposition (Proposition 7) and (ii) a finite certificate about a linear system of differential equations with rational coefficients, verified in exact rational arithmetic and, independently, in ball arithmetic (`code_A/`).

---

## 1. Claims

> **Definitions.** T_d is the d-regular tree, V its vertex set, [k] = {1,…,k}, (ω_v)_{v∈V} i.i.d. uniform on [0,1]. For a transitive group Λ ⊂ Aut(T_d), a *Λ-factor-of-IID proper k-colouring* is a measurable map φ: [0,1]^V → [k]^V, defined almost everywhere, that commutes with Λ and is almost surely a proper colouring. FIID means Λ = Aut(T_d); χ_IID(T_d) is the least k. Γ is any group acting simply transitively on V by automorphisms (T_d is a Cayley graph of Γ), and χ^Γ_IID(T_d) ≤ χ_IID(T_d) is the corresponding number.
>
> **Theorem 1.** χ_IID(T_4) = χ^Γ_IID(T_4) = 3. In particular the Schreier graph of the free part of F₂ ↷ [0,1]^{F₂} with respect to the free generators has a measurable proper 3-colouring almost everywhere.
>
> **Theorem 2.** If for every δ > 0 there is a measurable Γ-equivariant map φ_δ: [0,1]^V → [k]^V with P(φ_δ(ω)_u = φ_δ(ω)_v) < δ for every edge uv, then k(1−1/k)^{d/2} ≥ 1. Hence χ^Γ_IID(T_d) ≥ 4 for d ≥ 6, ≥ 5 for d ≥ 10, ≥ 6 for d ≥ 15.
>
> **Theorem 3.** χ_IID(T_6) = 4 and χ_IID(T_5) ≤ 4.

**Claim ledger**

| Item | Content | Tag |
|---|---|---|
| Theorem 2 | entropy bound, self-contained proof by counting colourings of random graphs | [proved] |
| Lemmas 1–4, Prop. 5 | one sequential step is well defined and preserves the class 𝒮 | [proved] |
| Lemma 6 | first-order expansion of the type densities, error O(ε²) | [proved] |
| Prop. 7 | condition (H) implies χ_IID(T_d) ≤ k | [proved] |
| (H) for (4,3), (5,4), (6,4) | finite certificate | [proved, exact arithmetic]; second verification in ball arithmetic |
| Theorems 1, 3 | | [proved] |
| Simulations, Section 10 | | [numerical], not used |

**Black boxes used:** the mass-transport principle for Aut(T_d) (Lyons–Peres, *Probability on Trees and Networks*, Chapter 8), Gronwall's inequality, Stirling's formula. No published theorem on colourings is used.

---

## 2. Theorem 2 (lower bound)

**Set-up.** Γ is a free product of a copies of ℤ/2 (generators s₁,…,s_a) and b copies of ℤ (generators t₁,…,t_b), a+2b = d, and T_d is its Cayley graph with edges {γ,γu}. Γ acts by (γω)(g) = ω(γ^{−1}g). For a finite probability vector q, H(q) = −Σq log q. For a measurable Γ-equivariant φ: [0,1]^Γ → [k]^Γ put p_i = P(φ_e = i) and, for a generator u, q^u_{ij} = P(φ_e = i, φ_u = j). By invariance both marginals of q^u are p, and q^{s_i} is symmetric. Let
  Ψ(φ) = Σ_{j=1}^bH(q^{t_j}) + ½Σ_{i=1}^aH(q^{s_i}) − (d−1)H(p).

**Step 1: Ψ(φ) ≥ 0 for every measurable equivariant φ.** (Known for Aut(T_d)-factors: Backhausz–Gerencsér–Harangi, Groups Geom. Dyn. 13 (2019) 389–414, inequality (1).)

*Random graphs.* For even n let m₁,…,m_a be independent uniformly random fixed-point-free involutions of [n] and π₁,…,π_b independent uniformly random permutations of [n]. They define a right action of Γ on [n] by v·s_i = m_i(v), v·t_j = π_j(v). Let B_r be the ball of radius r in Γ. Call v ∈ [n] *r-good* if γ ↦ v·γ is injective on B_r. If the ball around v is explored vertex by vertex, each new image is uniformly distributed over at least n−C(r) points, so it hits one of the at most C(r) points already seen with probability at most C(r)/(n−C(r)). So the expected number of vertices that are not r-good is bounded by a constant depending on r, d only.

*Transfer.* Let δ > 0. Choose r and a measurable ψ: [0,1]^{B_r} → [k] with P(φ_e ≠ ψ(ω|_{B_r})) < δ, and let φ^r_γ(ω) = ψ((ω_{γg})_{g∈B_r}); this is equivariant and P(φ^r_γ ≠ φ_γ) < δ for all γ. Let (λ_v)_{v∈[n]} be i.i.d. uniform labels, c(v) = ψ((λ_{v·g})_{g∈B_r}) if v is r-good, and c(v) = 1 otherwise. If v is (r+1)-good, then (c(v),c(v·u)) has the law of (φ^r_e,φ^r_u) for each generator u. Hence the expected frequencies of the pairs (c(v),c(v·u)) are within 2δ+O(1/n) of q^u. Given the graph, the variables of v and v′ are independent if both are (r+1)-good and v·B_{r+1}, v′·B_{r+1} are disjoint, which excludes at most C(r)n pairs of good vertices; so by Chebyshev's inequality (and Markov's inequality for the number of bad vertices), with probability tending to 1 all frequencies p̂_i = #{c(v)=i}/n and q̂^u_{ij} = #{c(v)=i, c(v·u)=j}/n are within 3δ of p_i, q^u_{ij}. So for large even n the expected number (over the random graph) of maps c: [n] → [k] with all frequencies within 3δ of (p,(q^u)) is at least 1/2.

*Counting.* Fix c with class sizes n_i. For a uniformly random permutation π the probability of prescribed numbers N_{ij} = #{v : c(v)=i, c(π(v))=j} is
  ∏_in_i! ∏_jn_j! / (n! ∏_{ij}N_{ij}!) = exp(n[H(N/n) − 2H((n_i/n))] + O(log n)),
by Stirling's formula. For a random fixed-point-free involution and a symmetric matrix N with even diagonal the number of involutions with these counts is ∏_i(n_i!/∏_jN_{ij}!)·∏_{i<j}N_{ij}!·∏_i(N_{ii}−1)!!, and their total number is (n−1)!!. Since log((2m−1)!!) = ½log((2m)!)+O(log(m+1)), the probability is exp(n[½H(N/n) − H((n_i/n))]+O(log n)). There are exp(nH((n_i/n))+O(log n)) maps c with given class sizes, and the m_i, π_j are independent. The coefficient of H((n_i/n)) in the exponent is 1−2b−a = 1−d. So the expected number of c with prescribed counts is exp(nΨ(p̂,(q̂^u))+O(log n)), where Ψ(p̂,(q̂^u)) is the same expression with the frequencies. There are only polynomially many possible counts. So the maximum of Ψ over the 3δ-neighbourhood of (p,(q^u)) must be ≥ −O(log n)/n for all large even n, hence ≥ 0. Let δ → 0; Ψ is continuous. This gives Ψ(φ) ≥ 0.

**Step 2: approximate proper colourings.** Apply Step 1 to φ_δ. The corresponding (p,(q^u)) lie in a compact set and q^u_{ii} ≤ δ. A limit point as δ → 0 satisfies Ψ ≥ 0 and q^u_{ii} = 0 for all u, i. Let α = (d−1)/d, N = Σ_ip_i^α, r_i = p_i^α/N and Z = 1−Σr_i². At least two p_i are positive (otherwise q^u_{ii} = 1 for some i), so Z > 0, and (r_ir_j/Z)_{i≠j} is a probability vector. By Gibbs' inequality, with 0 log 0 = 0,
  H(q^u) ≤ −Σ_{i≠j}q^u_{ij}log(r_ir_j/Z) = −2Σ_ip_ilog r_i + log Z = 2αH(p) + 2log N + log Z.
The weights 1 (for t_j) and ½ (for s_i) add up to b+a/2 = d/2, and (d/2)·2α = d−1. So
  0 ≤ Ψ ≤ (d/2)·log(N²Z) = (d/2)·log(N² − Σ_ip_i^{2α}) ≤ (d/2)·log(N²(1−1/k)) ≤ (d/2)·log(k^{2/d}(1−1/k)) = log(k(1−1/k)^{d/2}),
where we used Σp_i^{2α} ≥ N²/k (Cauchy–Schwarz) and N ≤ k^{1−α} = k^{1/d} (concavity of x^α). ∎

**Consequences.** k(1−1/k)^{d/2} is increasing in k and decreasing in d. Exact values: k²(1−1/k)^d < 1 for (k,d) = (2,3), (3,6), (4,10), (5,15) (0.5, 0.790…, 0.901…, 0.879…). So χ^Γ_IID(T_d) ≥ 3 for d ≥ 3, ≥ 4 for d ≥ 6, ≥ 5 for d ≥ 10, ≥ 6 for d ≥ 15.

---

## 3. States, types and the class 𝒮

From now on d ≥ 3, k ≥ 3, T = T_d. For adjacent v, w let **T_{w|v}** be the vertex set of the component of T∖{v} that contains w (the *branch* behind w seen from v).

A *state* is a map f: V → {0,1,…,k}; 0 means "uncoloured". R_f = {f = 0}, L_f(v) = [k]∖{f(w) : w ~ v} is the *list* of v. For v ∈ R_f the *type* is τ_f(v) = (a,c) with a = #(N(v)∩R_f), c = |L_f(v)|. Let 𝒯 be the set of all (a,c), 0 ≤ a ≤ d, 2 ≤ c ≤ k.

All random objects are functions of i.i.d. labels. A uniform label can be split into countably many independent uniform labels, so at every step fresh labels, independent of everything used before, are available.

**Definition.** 𝒮 is the class of random states f that are measurable Aut(T)-equivariant functions of the labels, and satisfy almost surely
- (S1) f(v) ≠ f(w) for adjacent coloured vertices v, w;
- (S2) |L_f(v)| ≥ 2 for every v ∈ R_f;

and in law
- (S3) the law of f is invariant under all permutations of the colours [k];
- (S4) for adjacent v, w with P(v,w ∈ R_f) > 0: conditional on {v,w ∈ R_f}, the restrictions f|T_{v|w} and f|T_{w|v} are independent.

The state f ≡ 0 is in 𝒮. (S4 is Thornton's "nearsightedness".)

For f ∈ 𝒮 let z_t = z_t(f) = P(τ_f(o) = t), t ∈ 𝒯, and
  S(z) = Σ_{(a,c)}a z_{(a,c)}, q_{(a,c)} = a z_{(a,c)}/S(z) (if S > 0), g(z) = (2/k)Σ_a(a−1)q_{(a,2)}.

**Lemma 1.** *Let f ∈ 𝒮, S(z(f)) > 0, and let v, w be adjacent. Under the conditional law given {v,w ∈ R_f}:*
- *(i) P(τ_f(w) = t) = q_t;*
- *(ii) given N(w)∩R_f and |L_f(w)| = c, the list L_f(w) is uniformly distributed among the c-element subsets of [k];*
- *(iii) (branch property) let Q ⊂ V be a finite connected set, ∂Q = {(y,x) : y ∈ Q, x ∉ Q, x ~ y} and W ⊂ ∂Q such that the event E = {Q ⊂ R_f, and for (y,x) ∈ ∂Q: x ∈ R_f iff (y,x) ∈ W} has positive probability. Conditional on E the restrictions f|T_{x|y}, (y,x) ∈ W, are independent of each other and of the family (f|T_{x|y})_{(y,x)∈∂Q∖W}, and each of them has the conditional law of f|T_{x|y} given {x,y ∈ R_f}.*

**Proof.** (i) By invariance under Aut(T), which is transitive on directed edges, P(τ_f(w) = t, v ∈ R_f) = (1/d)E[1{τ_f(w)=t}·#(N(w)∩R_f)] = a z_t/d for t = (a,c), and P(v,w ∈ R_f) = S/d.
(ii) follows from (S3), since N(w)∩R_f and the event {v,w ∈ R_f} are invariant under permutations of colours.
(iii) Let e = (y,x) ∈ W. Q and all T_{x′|y′}, (y′,x′) ∈ ∂Q∖{e}, are subsets of T_{y|x}. So E = {x,y ∈ R_f}∩G_e with G_e determined by f|T_{y|x}. By (S4), for bounded measurable φ_{e′} (functions of f|T_{x′|y′}),
E[∏_{e′∈∂Q}φ_{e′}; E] = E[φ_e·(∏_{e′≠e}φ_{e′}1_{G_e}); x,y ∈ R_f] = E[φ_e | x,y ∈ R_f]·E[∏_{e′≠e}φ_{e′}; E].
Apply this successively to all e ∈ W. ∎

We write **ν** for the conditional law in (iii) ("a fresh branch"). Two consequences are used constantly. Let x_{j−1} ~ x_j be in R_f and let x_{j+1} ≠ x_{j−1} be a given neighbour of x_j. By symmetry under the automorphisms fixing x_{j−1}, x_j, and by (i), (ii), for each fixed colour c
 (3.1) P(x_{j+1} ∈ R_f, |L_f(x_j)| = 2, c ∈ L_f(x_j) | x_{j−1},x_j ∈ R_f) = (1/(d−1))·Σ_aq_{(a,2)}(a−1)·(2/k) = g/(d−1),
 (3.2) P(x_{j+1} ∈ R_f, |L_f(x_j)| = 2 | x_{j−1},x_j ∈ R_f) = (k/2)·g/(d−1),
and conditional on the event in (3.1) or (3.2), on all data at x_j and outside T_{x_{j+1}|x_j}, the branch behind x_{j+1} is again fresh.

---

## 4. One sequential step in a finite set

Fix f ∈ 𝒮, a vector p ∈ [0,1]^𝒯 and ε ∈ (0,1). Fresh independent labels: β_v and T_v uniform on [0,1], σ_v a uniformly random linear order of [k]. The set of *active* vertices is
  𝒜 = {v ∈ R_f : β_v < ε·p_{τ_f(v)}}.
We discard the null event that two of the T_v coincide.

**The process Φ_Y.** Let Y ⊂ V be a finite connected set. Start with the state F = f. Treat the vertices x ∈ 𝒜∩Y in increasing order of T_x ("at time T_x"): if F(x) ≠ 0, do nothing. If F(x) = 0, give x the first colour in the order σ_x that belongs to L_F(x); then, as long as there is a vertex w ∈ Y with F(w) = 0 and |L_F(w)| = 1, choose one and give it the colour in its list (*forced* colouring). Vertices outside Y never change. (Vertices outside Y may have small lists afterwards; this plays no role.)

When a vertex v gets coloured we say that v *hits* each neighbour that is uncoloured at this moment; the colour of v is deleted from its list, if it is there.

**Lemma 2.** *(i) Before and after each treatment every uncoloured w ∈ Y has |L_F(w)| ≥ 2, and F satisfies (S1). At time T_x exactly those w ∈ Y get coloured for which the path x = y₀, y₁, …, y_n = w satisfies, for the state F₀ before time T_x: y_i ∈ Y, F₀(y_i) = 0, |L_{F₀}(y_i)| = 2 and col(y_{i−1}) ∈ L_{F₀}(y_i) for 1 ≤ i ≤ n, where col(x) is the colour of x and col(y_i) is the other element of L_{F₀}(y_i); and w gets the colour col(w). In particular the result does not depend on the order of the forced colourings.*

*For v ∈ Y∩R_f let θ_Y(v) = (t,c) if v is coloured at time t with colour c, and θ_Y(v) = ∞ if v is never coloured in Φ_Y.*

*(ii) (Locality) Let v ∈ Y∩R_f, and for a neighbour w ∈ Y∩R_f of v let Y_w be the component of Y∖{v} that contains w. Then θ_Y(v) is obtained as follows. Start with L = L_f(v). Let the following events occur in the order of their times: for every w with θ_{Y_w}(w) = (t_w,c_w) ≠ ∞, at time t_w the colour c_w is deleted from L if it is in L, and if then |L| = 1, v gets the remaining colour; and if v ∈ 𝒜, at time T_v v gets the first colour of σ_v that is in the current L. The first event that gives a colour to v determines θ_Y(v). All these times are different.*

*(iii) (Separation) Let u, v ∈ Y∩R_f be adjacent, Y^u = Y∩T_{u|v}, Y^v = Y∩T_{v|u}. Then u and v are both uncoloured at the end of Φ_Y if and only if θ_{Y^u}(u) = ∞ and θ_{Y^v}(v) = ∞, and in this case the final state of Φ_Y agrees on Y^u with that of Φ_{Y^u} and on Y^v with that of Φ_{Y^v}.*

*(iv) Let v ∈ Y and let Q be a component of Y∖{v}. The restriction of Φ_Y to Q is determined by f, by the labels on Q, and (if v ∈ R_f) by θ_Y(v).*

**Proof.** (i) Suppose the first statement holds before time T_x (it holds at the start by (S1), (S2)) and F₀(x) = 0. Let x = x₀, x₁, …, x_m be the vertices coloured at time T_x in this order. By induction {x₀,…,x_i} is connected and x_i (i ≥ 1) has exactly one neighbour x_{i′} in {x₀,…,x_{i−1}}: x_i had at least two colours in its list before time T_x and one when it was chosen, so it has at least one such neighbour; it has only one, because {x₀,…,x_{i−1}} is connected and T has no cycles. So its list lost exactly one colour, namely that of x_{i′}, and |L_{F₀}(x_i)| = 2. This gives the description of the coloured set and of the colours. Colours are taken from the current lists, so (S1) is preserved. At the end an uncoloured w ∈ Y has at most one neighbour in the connected set {x₀,…,x_m}, so its list lost at most one colour; if it had one colour left, w would have been coloured. So |L_F(w)| ≥ 2.
(ii) As long as v is uncoloured, a component of Y∖{v} is influenced neither by v nor by the other components. So before v is coloured, Φ_Y restricted to Y_w is Φ_{Y_w}. This gives the description. The times t_w for different w are the T-values of sources in different components, and T_v is the value of v itself, so they are different.
(iii) As long as neither u nor v is coloured, nothing passes the edge uv and Φ_Y is the union of Φ_{Y^u} and Φ_{Y^v}. If θ_{Y^u}(u) = ∞ = θ_{Y^v}(v), this remains true for ever. Conversely, if u and v stay uncoloured in Φ_Y, then Φ_Y is this union at all times, so u and v stay uncoloured in the two processes.
(iv) Q has exactly one vertex adjacent to v, and v influences Q only by the deletion of its colour from the list of this vertex at the time when v is coloured. ∎

---

## 5. The probability of being coloured from one side

Let γ ∈ (0,1) and suppose g(z(f)) ≤ 1−γ. Put U = 2ε/γ.

**Lemma 3.** *Let ε ≤ γ²/(2d²). For adjacent v, w and every finite connected Y ⊂ T_{w|v} with w ∈ Y: P(θ_Y(w) ≠ ∞ | v,w ∈ R_f) ≤ U.*

**Proof.** Induction on |Y|. Condition on {v,w ∈ R_f}, on N(w)∩R_f and on L_f(w), and let w′ run through N(w)∩R_f∩Y (so w′ ≠ v). By Lemma 1(iii) (Q = {v,w}) the branches T_{w′|w} are fresh and independent of each other and of L_f(w). By the induction hypothesis θ_{Y_{w′}}(w′) ≠ ∞ has conditional probability at most U. Moreover the law of the pair (branch, labels) is invariant under permutations of the colours (S3), and the process is equivariant under them; so, given θ_{Y_{w′}}(w′) ≠ ∞, the colour of w′ is uniform on [k], and it is independent of L_f(w).
By Lemma 2(ii), w gets coloured only if (a) w ∈ 𝒜, or (b) θ_{Y_{w′}}(w′) ≠ ∞ for at least two w′, or (c) θ_{Y_{w′}}(w′) ≠ ∞ for exactly one w′, |L_f(w)| = 2, and the colour of w′ is in L_f(w). (If there is exactly one hit and |L_f(w)| ≥ 3 or the colour is not in the list, then w keeps at least two colours.) The probabilities are at most ε; (d²/2)U²; and Σ_aq_{(a,2)}(a−1)·U·(2/k) = gU. So
P(θ_Y(w) ≠ ∞ | v,w ∈ R_f) ≤ ε + (1−γ)U + (d²/2)U², and (d²/2)U² = 2d²ε²/γ² ≤ ε. Since 2ε = γU, the sum is at most U. For |Y| = 1 only (a) occurs. ∎

---

## 6. Finite influence

Put δ = ε+dU = ε(1+2d/γ), W = 1+k²(d−1)/γ², and assume
  (6.1) ε ≤ ε₀(d,k,γ) := min{γ²/(2d²), 1/(2W(d−1)(1+2d/γ))}, so that W(d−1)δ ≤ 1/2.

**Lemma 4 (influence of one more vertex).** *Assume g(z(f)) ≤ 1−γ and (6.1). There are numbers ψ_m ≥ 0, m ≥ 1, depending only on d, k, g, ε, with Σ_{m≥1}d(d−1)^{m−1}ψ_m ≤ 2dWε, such that for every finite connected Y ∋ o and every z ∉ Y adjacent to a vertex of Y:*
  P(o ∈ R_f and θ_Y(o) ≠ θ_{Y∪{z}}(o)) ≤ ψ_{dist(o,z)}.

**Proof.** Write Y′ = Y∪{z}, Φ = Φ_Y, Φ′ = Φ_{Y′}, and let z = z₀, z₁, …, z_m = o be the path from z to o; z₁, …, z_m ∈ Y.

*(1) Reduction.* If z ∉ 𝒜, then z can be coloured in Φ′ only by a hit from its only neighbour z₁ in Y′, and then it has no influence on Y. So Φ and Φ′ agree on Y. Let z ∈ 𝒜, o ∈ R_f and θ_Y(o) ≠ θ_{Y′}(o). Then **z_i ∈ R_f and θ_Y(z_i) ≠ θ_{Y′}(z_i) for all 1 ≤ i ≤ m**: if this failed for some i < m, then by Lemma 2(iv), applied to Y and to Y′ with v = z_i, the two processes would agree on the component of Y∖{z_i} containing o (which is also a component of Y′∖{z_i}).

*(2) Defects.* For 1 ≤ i ≤ m call z_i a *defect* if z_i ∈ 𝒜, or if there is a neighbour w ∈ Y∩R_f of z_i, w ∉ {z_{i−1},z_{i+1}} (w ≠ z_{m−1} for i = m), with θ_{Y_w}(w) ≠ ∞, where Y_w is the component of Y∖{z_i} containing w. (This component does not contain z or z₁ unless w = z_{i−1}; so the definition is the same for Y and Y′.) Let z_i be a non-defect that gets coloured in Φ* ∈ {Φ,Φ′}. By Lemma 2(ii) it gets coloured at the moment of a hit by z_{i−1} or z_{i+1}, and before this moment it was hit by no vertex other than z_{i−1}, z_{i+1}. We say that z_i is *passed from the left* (in Φ*) if it is coloured at the hit by z_{i−1} and was not hit before by z_{i+1}; *passed from the right* if it is coloured at the hit by z_{i+1} and was not hit before by z_{i−1}; otherwise it is coloured at the second of two hits, by z_{i−1} and z_{i+1} (*closed*). If z_i is passed from the left, then L_f(z_i) = {colour of z_{i−1}, colour of z_i}.

*(3) Structure on an interval of non-defects.* Let z_α, …, z_β (1 ≤ α ≤ β ≤ m) be a maximal interval of non-defects. If α < i ≤ β and z_i is passed from the left, or closed, in Φ*, then z_{i−1} was coloured before z_i, i.e. before it could be hit by z_i; as a non-defect it was coloured at the hit by z_{i−2}, so it is passed from the left. In the same way, if α ≤ i < β and z_i is passed from the right, or closed, then z_{i+1} is passed from the right. Hence there are α−1 ≤ P(Φ*) < Q(Φ*) ≤ β+1 such that in Φ* exactly z_α, …, z_P are passed from the left, exactly z_Q, …, z_β are passed from the right, and the only other vertex of the interval that may be coloured is a closed vertex z_{P+1}, which can occur only if Q = P+2.
Let P* = max(P(Φ),P(Φ′)), Q* = min(Q(Φ),Q(Φ′)). By (1) every z_i of the interval is coloured in at least one of the two processes. We claim Q* ≤ P*+2. Otherwise z_{P*+1} and z_{P*+2} belong to the interval and are passed in neither process. So z_{P*+1} is closed in one of them, say Φ*: P*+1 = P(Φ*)+1 and Q(Φ*) = P(Φ*)+2 = P*+2 < Q*, a contradiction.
Put i* = min(P*+1,β). Then z_α, …, z_{i*−1} are passed from the left in one of the two processes, and z_{i*+1}, …, z_β are passed from the right in one of the two processes. If β = m, no vertex of the interval can be passed from the right (z_m has no neighbour z_{m+1} on the path, and it is a non-defect), so then z_{i*+1},…,z_β is empty, i.e. i* = m.

*(4) Open intervals.* For consecutive vertices u₁,…,u_ℓ of a path in R_f and a colour c, say that (u₁,…,u_ℓ) is *open from u₁ for c* if there are colours c = c₀, c₁, …, c_ℓ with L_f(u_i) = {c_{i−1},c_i}, c_{i−1} ≠ c_i. By (2) and (3), for every maximal interval of non-defects there is an index i* such that (z_α,…,z_{i*−1}) is open from z_α for some colour c (the colour of z_{α−1} in the relevant process), and (z_β,…,z_{i*+1}) is open from z_β for some colour c′. We call z_{i*} the *free* vertex of the interval.

*(5) Probability.* Number the path from o outwards: x_j = z_{m−j}, x₀ = o, x_m = z. We drop all information about x₀ except x₀ ∈ R_f. If x₀ is a non-defect and its interval contains further vertices, these remaining vertices still satisfy (4), with the free vertex x₁ (in this case β = m, i* = m, and z_α,…,z_{m−1} is open from z_α, hence so is z_α,…,z_{m−2}). So the event is contained in the union, over all choices of a set of defects among x₁,…,x_{m−1}, of a free vertex in each maximal interval of the other vertices, and of two colours c, c′ ∈ [k] for each interval, of the events: *x₀,…,x_m ∈ R_f; x_m ∈ 𝒜; the chosen defects are defects; in each interval the vertices before the free vertex (nearer to o) are open from the inner end for c, those after the free vertex are open from the outer end for c′.*
We bound the probability of such an event by revealing the data along the path from x₀ outwards. Given x_{j−1},x_j ∈ R_f (1 ≤ j ≤ m−1) and everything outside T_{x_j|x_{j−1}}, the branch behind x_j is fresh, and:
– if x_j is a chosen defect: the conditional probability that x_{j+1} ∈ R_f and x_j is a defect is at most ε+(d−2)U ≤ δ (activity of x_j: at most ε, since β_{x_j} is independent of f; each of the at most d−2 other neighbours w: at most U, by Lemma 1(iii) and Lemma 3 for the set Y_w ⊂ T_{w|x_j});
– if x_j is free: at most 1;
– if x_j is to be open from the inner end: the colour that has to be in L_f(x_j) is determined by the data already revealed (or is c), so by (3.1) the factor is g/(d−1);
– for a block of ℓ vertices that has to be open from the outer end for c′: by (3.2) the probability that all lists have size 2 and the next vertices are in R_f is ((k/2)g/(d−1))^ℓ; conditional on this the ℓ lists are independent and uniform among the 2-subsets of [k] (Lemma 1(ii),(iii)); reading from the outer end, the probability that c′ is in the last list is 2/k, then the other colour of this list has to be in the previous list, with probability 2/k, and so on. So the factor is (2/k)^ℓ((k/2)g/(d−1))^ℓ = (g/(d−1))^ℓ.
In each case the branch behind the next vertex is again fresh. Finally x_m ∈ 𝒜 gives the factor ε. An interval with ℓ ≥ 1 vertices has ℓ possible free vertices and k² pairs of colours. So the probability in the lemma is at most
  ψ_m := (d−1)^{−(m−1)}·ε·Σ_{n≥0} Σ_{ℓ₀+…+ℓ_n+n = m−1} ((d−1)δ)^n ∏_{i=0}^n A_{ℓ_i}, A₀ = 1, A_ℓ = ℓk²(d−1)g^{ℓ−1} (ℓ ≥ 1);
here n is the number of defects, and the factors (d−1) are inserted so that ψ_m carries exactly the factor (d−1)^{−1} for each of the m−1 vertices x₁,…,x_{m−1}. Summing over m,
  Σ_{m≥1}d(d−1)^{m−1}ψ_m = dε Σ_{n≥0}((d−1)δ)^n(Σ_ℓA_ℓ)^{n+1} ≤ dεW Σ_{n≥0}(W(d−1)δ)^n ≤ 2dWε,
because Σ_ℓA_ℓ = 1+k²(d−1)/(1−g)² ≤ W. ∎

**Proposition 5 (the step in infinite volume).** *Let f ∈ 𝒮, S(z(f)) > 0, g(z(f)) ≤ 1−γ and (6.1).*
- *(a) For every v ∈ V, almost surely on {v ∈ R_f}, θ_{B(v,n)}(v) is constant for large n; call the limit θ(v). For every finite connected Y ∋ v, P(v ∈ R_f, θ_Y(v) ≠ θ(v)) ≤ Σ_{z∉Y}ψ_{dist(v,z)}. For every increasing sequence Y_n of finite connected sets with union V, almost surely θ_{Y_n}(v) → θ(v) for all v ∈ R_f.*
- *(b) For adjacent v, w the limit θ_{w|v} of θ_{Y_n∩T_{w|v}}(w) exists almost surely on {v,w ∈ R_f} in the same sense, P(θ_{w|v} ≠ ∞ | v,w ∈ R_f) ≤ U, and Lemma 2(ii) holds with θ(v), θ_{w|v} in place of θ_Y(v), θ_{Y_w}(w).*
- *(c) Define f′(v) = f(v) for v ∉ R_f, and for v ∈ R_f let f′(v) be the colour in θ(v), or 0 if θ(v) = ∞ (on the invariant null event that a limit in (a) does not exist put f′ ≡ 1). Then f′ ∈ 𝒮.*

**Proof.** (a) If Y ⊂ Y′ are finite and connected, one gets Y′ from Y by adding vertices one at a time, each adjacent to the current set. So by Lemma 4 P(v ∈ R_f, θ_Y(v) ≠ θ_{Y′}(v)) ≤ Σ_{z∈Y′∖Y}ψ_{dist(v,z)}. The sum of ψ_{dist(v,z)} over all z ≠ v is finite; for a sequence as in (a) the probabilities of a change from Y_n to Y_{n+1} are summable, and by Borel–Cantelli θ_{Y_n}(v) is eventually constant. The estimate with Y′ = Y_n, n → ∞, shows that the limit is almost surely the same for all sequences and gives the bound for P(θ_Y(v) ≠ θ(v)).
(b) The sets Y ⊂ T_{w|v} are finite connected subsets of V, so (a) applies to them as well (the vertices added are in T_{w|v}). The bound follows from Lemma 3. Along Y_n = B(v,n), the component of Y_n∖{v} containing w is Y_n∩T_{w|v}; almost surely, for large n, θ_{Y_n}(v) and θ_{Y_n∩T_{w|v}}(w), w ∈ N(v)∩R_f, are equal to their limits, so Lemma 2(ii) passes to the limit.
(c) *Equivariance.* For α ∈ Aut(T), B(αv,n) = αB(v,n), so f′(v) is given by an Aut(T)-equivariant rule applied to (f, labels), at every point where the limits exist; the exceptional event is invariant and null.
*(S1), (S2).* Let Y_n ↑ V as in (a). For every finite A ⊂ V the probability that f′ differs from the final state of Φ_{Y_n} somewhere on A tends to 0. If B(v,1) ⊂ Y_n, the final state of Φ_{Y_n} satisfies (S1) and (S2) at v, by Lemma 2(i). So the probability that f′ violates them at v is 0.
*(S3).* 𝒜 depends on types only, and the process is equivariant under permutations of colours applied to f and to the orders σ_v; the joint law of (f,(σ_v)) is invariant. So the law of f′ is invariant.
*(S4).* Let u, v be adjacent and let φ, φ′ be bounded functions of the restrictions of a state to finite subsets of T_{u|v} and of T_{v|u}. Let Y = Y_n ∋ u,v. By Lemma 2(iii), with F_Y the final state of Φ_Y,
1{u,v ∈ R_{F_Y}}φ(F_Y)φ′(F_Y) = 1{u,v ∈ R_f}·[1{θ_{Y^u}(u)=∞}φ(F_{Y^u})]·[1{θ_{Y^v}(v)=∞}φ′(F_{Y^v})].
Given u,v ∈ R_f, the first bracket is a function of f|T_{u|v} and of the labels on T_{u|v} (note that the types of vertices in T_{u|v}, including u, are determined by f|T_{u|v} once v ∈ R_f), the second one is a function of the data on T_{v|u}. By (S4) for f and the independence of the labels, the expectation of the left side is P(u,v ∈ R_f)·e(φ)·e′(φ′), with e(φ) = E[first bracket | u,v ∈ R_f] and e′(φ′) similarly. Using this for (φ,φ′), (φ,1), (1,φ′), (1,1) we get
E[1φφ′]·E[1] = E[1φ]·E[1φ′], where 1 = 1{u,v ∈ R_{F_Y}}. Let n → ∞: the same identity holds for f′. This is (S4) for f′, first for functions depending on finitely many vertices, hence in general. ∎

---

## 7. The densities after one step

For z ∈ [0,1]^𝒯 with S(z) > 0 and g(z) < 1 put (with z_{(a,c)} = 0 if (a,c) ∉ 𝒯)
  (Ez)_{(a,c)} = −a z_{(a,c)} + ((c+1)/k)(a+1)z_{(a+1,c+1)} + ((k−c)/k)(a+1)z_{(a+1,c)},
  F_t(z;p) = Σ_{s∈𝒯}p_sz_s(−1{t=s} + (a_s/(1−g(z)))·(Ez)_t/S(z)), t ∈ 𝒯, where s = (a_s,c_s).
(This is the vector field of Thornton, arXiv:2402.02575, Section 2.3, and of Shi–Wormald.)

**Lemma 6 (first-order expansion).** *Under the assumptions of Proposition 5 there is a constant C₁ = C₁(d,k,γ) such that |z_t(f′) − z_t(f) − εF_t(z(f);p)| ≤ C₁ε² for all t ∈ 𝒯.*

**Proof.** *Simple cascades.* For x ∈ R_f let c_x be the first colour of σ_x in L_f(x), and let C(x) ∋ x be the set of vertices that are coloured by the cascade from x in the state f: w ∈ C(x) if for the path x = y₀,…,y_n = w the interval (y₁,…,y_n) is in R_f and open from y₁ for c_x (see (4) in the proof of Lemma 4). Let f^x be the state f with the vertices of C(x) coloured accordingly, C⁺(x) = C(x)∪{w ∈ R_f : w has a neighbour in C(x)}, and Δ^x_t(v) = 1{f^x(v)=0, τ_{f^x}(v)=t} − 1{f(v)=0, τ_f(v)=t}. Then |Δ^x_t(v)| ≤ 1, and Δ^x_t(v) = 0 unless v ∈ C⁺(x).

*(7.1) Moments.* **E|C⁺(o)|² and E[N(o)²], N(o) = #{x ∈ R_f : o ∈ C⁺(x)}, are bounded by a constant C(d,k,γ)** (both are set to 0 if o ∉ R_f). For pairs v, v′ ∈ C⁺(o) let b be the last common vertex of the paths from o to v and to v′. The interior vertices of the paths from o to b, b to v, b to v′ belong to open intervals (starting from the side of o), so by revealing outwards and (3.1) P(v,v′ ∈ C⁺(o)) ≤ (g/(d−1))^{(n₁−1)^+ + (n₂−1)^+ + (n₃−1)^+}, where n₁, n₂, n₃ are the three distances; the number of such pairs (v,v′) with given distances is at most C(d)(d−1)^{n₁+n₂+n₃}. Since g ≤ 1−γ, the sum over n₁,n₂,n₃ is finite. For N(o) let b be the last common vertex of the paths from o to x and to x′. If o ∈ C⁺(x)∩C⁺(x′), then the interior vertices of the paths from b to o, x to b, x′ to b form intervals that are open from the outer end for some colour. Each of these three blocks has probability at most k(g/(d−1))^{(n_i−1)^+} by the computation in (5) of Lemma 4, successively in the order o–b, b–x, b–x′, with fresh branches. So the same sum, multiplied by k³, bounds E[N(o)²].

*(7.2) The main term.* **E Σ_{x∈𝒜}Δ^x_t(o) = εF_t(z(f);p).** By the mass-transport principle the left side equals E[1{o ∈ 𝒜}Σ_vΔ^o_t(v)] (absolute convergence by (7.1)), and since β_o is independent of f and σ, this is εΣ_sp_sz_sE[Σ_vΔ^o_t(v) | τ_f(o)=s]. The term v = o contributes −1{t=s}. Let v be at distance n ≥ 1 from o, with path o = y₀,…,y_n = v. Δ^o_t(v) ≠ 0 requires y₁,…,y_{n−1} ∈ C(o) and v ∈ R_f. Given this and all data outside T_{v|y_{n−1}}, the branch behind v is fresh: v has type (a,c) with probability q_{(a,c)}, and independently the colour of y_{n−1} is in L_f(v) with probability c/k. In f^o the vertex v has lost one uncoloured neighbour; if the colour is not in its list, its type becomes (a−1,c); if it is and c ≥ 3, it becomes (a−1,c−1); if it is and c = 2, v is coloured. So the conditional expectation of Δ^o_t(v) is
−q_t + ((k−c_t)/k)q_{(a_t+1,c_t)} + ((c_t+1)/k)q_{(a_t+1,c_t+1)} = (Ez)_t/S(z).
The expected number of v at distance n with y₁,…,y_{n−1} ∈ C(o), v ∈ R_f, given τ_f(o) = s, is a_sg^{n−1}: it is a_s for n = 1, and v ∈ C(o) with a−1 further uncoloured neighbours contributes the factor Σ_aq_{(a,2)}(2/k)(a−1) = g. Summing over n gives a_s/(1−g).

*(7.3) The error term.* Let ∇ = 1{f′(o)=0,τ_{f′}(o)=t} − 1{f(o)=0,τ_f(o)=t} − Σ_{x∈𝒜}Δ^x_t(o). By (7.2), E∇ = z_t(f′)−z_t(f)−εF_t. So we have to show **E|∇| ≤ C₁ε²**. If o ∉ R_f, then ∇ = 0. Let o ∈ R_f and N_𝒜 = #{x ∈ 𝒜 : o ∈ C⁺(x)}; |∇| ≤ 1+N_𝒜.

*Definition of the event 𝓔.* There are y ∈ B(o,1)∩R_f and x ∈ 𝒜 such that the path x = z₀,…,z_n = y (n ≥ 0) lies in R_f and
– call z_i (1 ≤ i ≤ n) a defect if z_i ∈ 𝒜 or θ_{w|z_i} ≠ ∞ for a neighbour w ∈ R_f of z_i, w ∉ {z_{i−1},z_{i+1}} (for i = n: w ≠ z_{n−1}); call z₀ a defect if θ_{w|x} ≠ ∞ for a neighbour w ∈ R_f of x, w ≠ z₁ (for n = 0: for any neighbour w ∈ R_f);
– every maximal interval of non-defects among z₁,…,z_n is open from its first vertex (nearest to x) for some colour;
– there is at least one defect among z₀,…,z_n.

*P(𝓔) ≤ Cε².* For given y (at most d+1 choices) sum over x, revealing outwards from y as in Lemma 4. Now each interval of non-defects among z₁,…,z_{n−1} is open from the outer end for one of k colours, which gives the weight k g^ℓ for ℓ vertices, including the number of choices of the next vertex; put W₁ = 1+Σ_{ℓ≥1}k g^ℓ ≤ 1+k/γ ≤ W. The vertex y contributes at most d (choices of the next vertex), and an additional factor δ if it is a defect. The vertex x contributes ε (activity), and an additional factor dU if it is a defect; for n = 0 it is the only vertex and must be a defect. Defects in between contribute (d−1)δ each. So P(𝓔) ≤ (d+1){ε·dU + dε[Σ_{j≥1}W₁^{j+1}((d−1)δ)^j + (δ+dU)Σ_{j≥0}W₁^{j+1}((d−1)δ)^j]} ≤ C(d,k,γ)ε², since W₁(d−1)δ ≤ 1/2.

*If o ∈ R_f, N_𝒜 ≤ 1 and 𝓔 does not occur, then ∇ = 0.* We argue outside a null event; by Proposition 5, for each finite set of vertices the process Φ_{Y_n} agrees with the limit on it and on the neighbouring branches for all large n, so we can speak of the order in which vertices are coloured.
Step 1. Let y ∈ B(o,1)∩R_f be coloured in f′, at time T_x, x ∈ 𝒜, and let x = z₀,…,z_n = y be the path. By Lemma 2(i) the z_i are coloured one after the other at time T_x, z_i at the hit by z_{i−1}. If z_i (i ≥ 1) is a non-defect, it was not hit before (z_{i+1} is coloured later than z_i), so L_f(z_i) = {colour of z_{i−1}, colour of z_i}. So the second condition of 𝓔 holds, and as 𝓔 does not occur there is no defect among z₀,…,z_n. Hence x was not hit before time T_x, so its colour is c_x; it follows that y ∈ C(x) and f′(y) = f^x(y). Since o ∈ R_f is y or a neighbour of y, o ∈ C⁺(x).
Step 2. If N_𝒜 = 0, then by Step 1 no vertex of B(o,1) is coloured in f′ that is uncoloured in f. So ∇ = 0.
Step 3. Let N_𝒜 = 1, with the vertex x. By Step 1 each y ∈ B(o,1)∩R_f that is coloured in f′ is in C(x), and f′(y) = f^x(y). Conversely let y ∈ B(o,1)∩C(x). The path x = z₀,…,z_n = y satisfies the second condition of 𝓔, because (z₁,…,z_n) is open from z₁ for c_x. As 𝓔 does not occur, there is no defect. None of z₀,…,z_n is coloured before time T_x: the first of them to be coloured would be coloured by its own activity (only z₀ is active, at time T_x) or by a hit from a neighbour outside the path (excluded, no defects). So at time T_x x gets the colour c_x, and then z₁,…,z_n are coloured successively, because their lists are still L_f(z_i). So y is coloured in f′ with colour f^x(y). Hence f′ = f^x on B(o,1), and ∇ = 0.

*Conclusion.* E|∇| ≤ E[(1+N_𝒜)1{N_𝒜≥2}] + 2P(𝓔), and 1+N ≤ (3/2)N(N−1) for N ≥ 2, E[N_𝒜(N_𝒜−1)] = Σ_{x≠x′}P(x,x′ ∈ 𝒜, o ∈ C⁺(x)∩C⁺(x′)) ≤ ε²E[N(o)²], because the β_x are independent of each other and of f, σ. ∎

---

## 8. From the differential equation to a colouring

For z ∈ ℝ^𝒯 let S(z) = Σa z_{(a,c)}, h(z) = S(z) − (2/k)Σ_aa(a−1)z_{(a,2)}, B(z) = Σa(a−2)z_{(a,c)}: three **linear** functionals. If S(z) > 0, then 1−g(z) = h(z)/S(z).

**Condition (H) for (d,k).** There are types T₁,…,T_J with a_{T_j} ≥ 1 and lengths ℓ₁,…,ℓ_J > 0 such that the continuous function z(s), 0 ≤ s ≤ ℓ₁+…+ℓ_J, with z(0) = e_{(d,k)} and
 (8.1) z′ = Ez − (h(z)/a_{T_j})·e_{T_j} on the j-th interval (of length ℓ_j)
satisfies S(z) > 0, h(z) > 0 and z_{T_j} > 0 on the closed j-th interval for each j, and B(z) < 0 at the end.

**Proposition 7.** *If (H) holds for (d,k), then T_d has an Aut(T_d)-factor-of-IID proper k-colouring.*

**Proof.** *(a) Change of time.* On the j-th interval let t be the new time with dt/ds = h(z(s))/(a_{T_j}z_{T_j}(s)), a positive continuous function on a compact interval. In the time t the function z satisfies dz/dt = F(z;e_{T_j}), because
F(z;e_T) = z_T(−e_T + (a_T/(1−g))Ez/S) = (a_Tz_T/h)(Ez − (h/a_T)e_T).
Let t_j < ∞ be the new length of the j-th interval, and z̄ the solution in the time t.
*(b) A convex region.* By compactness there are s₀ > 0 and γ ∈ (0,1) with S ≥ 2s₀ and h ≥ 2γS along the path. Let 𝒦 = {z ∈ [0,1]^𝒯 : S(z) ≥ s₀, h(z) ≥ γS(z)}, a compact convex polytope. On 𝒦 we have S > 0, g ≤ 1−γ, and F(·;e_{T_j}) is smooth, so it is bounded by and Lipschitz with a constant Λ. The path has a positive distance ϱ from the points of [0,1]^𝒯∖𝒦.
*(c) Iteration.* Let N be large and ε_j = t_j/N. Start with f₀ ≡ 0 ∈ 𝒮, z(f₀) = e_{(d,k)}. In phase j perform N steps of Proposition 5 with ε = ε_j and p = e_{T_j}, each with fresh labels. As long as z(f_i) ∈ 𝒦 and N is so large that all ε_j satisfy (6.1), Proposition 5 gives f_{i+1} ∈ 𝒮 and Lemma 6 gives |z(f_{i+1})−z(f_i)−εF(z(f_i))| ≤ C₁ε² in each coordinate, C₁ = C₁(d,k,γ). The solution satisfies |z̄(t+ε)−z̄(t)−εF(z̄(t))| ≤ Λ²ε² within a phase. By the discrete Gronwall inequality the distance between z(f_i) and z̄ at the corresponding time is at most C₂/N, with C₂ independent of N and i; by induction on i, z(f_i) ∈ 𝒦 for all i ≤ JN if C₂/N < ϱ.
*(d) Finite clusters.* Let f = f_{JN}. For large N, S(z(f)) > 0 and B(z(f)) < 0. By Lemma 1, given o ∈ R_f, the component of o in T[R_f] is a branching process: every vertex other than o has type (a,c) with probability q_{(a,c)}, independently, and a−1 children. The mean number of children is Σ(a−1)q_{(a,c)} = Σa(a−1)z_{(a,c)}/S = 1+B/S < 1. So almost surely all components of T[R_f] are finite.
*(e) End.* In each finite component D of T[R_f] choose the vertex with the largest fresh label as root, give it the smallest colour of its list, and then colour the other vertices in the order of the distance from the root, each with the smallest colour of its list that is different from the colour of its parent. Such a colour exists by (S2). By (S1), the definition of lists, and since D is a tree, the resulting colouring of T is proper. The construction is measurable and Aut(T)-equivariant. ∎

---

## 9. The certificate; proof of Theorems 1 and 3

**Certificate.** (H) holds for (d,k) = (4,3), (5,4), (6,4) with the following phases (activated type and length ℓ_j in the time s):

| (d,k) | phases | min S | min h | min of the activated density | B at the end |
|---|---|---|---|---|---|
| (4,3) | (4,3): 1/100; (3,2): 9/5 | ≥ 0.107 | ≥ 0.0443 | ≥ 0.0068 | ≤ −0.00439 |
| (5,4) | (5,4): 1/100; (4,3): 21/20; (3,2): 19/50 | ≥ 0.280 | ≥ 0.201 | ≥ 0.0042 | ≤ −0.00998 |
| (6,4) | (6,4): 1/100; (5,3): 107/100; (4,2): 33/100; (3,2): 21/50 | ≥ 0.154 | ≥ 0.0953 | ≥ 0.0047 | ≤ −0.00666 |

*What is verified and how* (`code_A/certificate.py`, integers and fractions only; output `certificate.out`, a few seconds). In each phase (8.1) is a linear system z′ = Mz with a rational matrix M. The program steps with length δ = 1/1000. exp(Mδ) is replaced by its Taylor polynomial P of degree 12 (exact, then rounded to multiples of 2^{−200}); with x = ‖M‖₁δ ≤ 1/2, ‖exp(Mδ)−P‖₁ ≤ 2x^{13}/13!+rounding. The error of the computed vector is bounded in the ℓ¹-norm by a number that is updated (rounded upwards) in each step; it stays below 10^{−30}. For a linear functional φ and s ∈ [s₁,s₁+δ],
φ(z(s)) ≥ min(φ(z(s₁)),φ(z(s₁+δ))) − (δ²/8)·max|φ(M²z)|, and |φ(M²z)| ≤ ‖φ‖_∞‖M‖₁²·2‖z(s₁)‖₁ on the interval (since e^x ≤ 2).
The program checks that the resulting lower bounds for S, h and z_{T_j} are positive in each step and that the upper bound for B at the end is negative.

*Second verification* (`code_A/verify_ball.py`): the matrices are rebuilt from the probabilistic description of an exposure, ball arithmetic is used, and positivity on [s,s+1/400] is checked by evaluating exp(M·[0,1/400])z(s) with an interval in place of the time.

*Closed form for (4,3).* The reachable types are (4,3), (3,2), (2,2), (1,2), (0,2). With z(0) = e_{(4,3)} and activated type (3,2), (8.1) reads
z₄₃′ = −4z₄₃, z₃₂′ = (8/3)z₄₃ − (8/3)z₃₂ − (2/9)z₂₂ − (1/3)z₁₂, z₂₂′ = z₃₂ − 2z₂₂, z₁₂′ = (2/3)z₂₂ − z₁₂, z₀₂′ = z₁₂/3,
h = 4z₄₃ − z₃₂ + (2/3)z₂₂ + z₁₂, B = 8z₄₃ + 3z₃₂ − z₁₂. The matrix has the eigenvalues −4, −2, λ_± = (−11±√17)/6 (and 0), and
(z₃₂,z₂₂,z₁₂) = (−36/19, 18/19, −4/19)e^{−4s} + c₁(0,1,−2/3)e^{−2s} + Σ_±c_±(λ_±+2, 1, 2/(3(λ_±+1)))e^{λ_±s}
with c₁, c_± determined by the value 0 at s = 0. (In `verify_ball.py` this is compared with the matrix exponential. The short first phase in the certificate only makes z₃₂ positive at the start of the second one.)

**Proof of Theorem 1.** By the certificate and Proposition 7, χ_IID(T_4) ≤ 3. By Theorem 2 with d = 4, k = 2 (2·2^{−2} < 1) there is no Γ-factor-of-IID proper 2-colouring, not even approximately. So 3 ≤ χ^Γ_IID(T_4) ≤ χ_IID(T_4) ≤ 3. *The Schreier graph:* let φ be an FIID proper 3-colouring of T_4 = Cay(F₂,{a^{±1},b^{±1}}); it commutes with the left action of F₂. Put c(ω) = φ(ω)_e. Then c(sω) = φ(sω)_e = φ(ω)_{s^{−1}} ≠ φ(ω)_e = c(ω) for s ∈ {a^{±1},b^{±1}} and almost every ω, because e and s^{−1} are adjacent. ∎

**Proof of Theorem 3.** The certificate for (5,4), (6,4) and Proposition 7 give χ_IID(T_5) ≤ 4 and χ_IID(T_6) ≤ 4; by Theorem 2, χ^Γ_IID(T_6) ≥ 4. ∎

---

## 10. Edge cases and sanity checks

1. *The method must fail where Theorem 2 forbids a colouring.* For (6,3), (7,3), (10,4), and also for (5,3), 400 random activation strategies each were tried in floating point (`code_A/sanity_forbidden.py`, output `sanity_forbidden.out`): none reached B < 0 before h ≤ 0. For (4,3), (5,4) and (6,4) all of them did.
2. *Finite graphs* (`code_A/seq43.cpp`, output `seq43.out`): the sequential algorithm on random 4-regular graphs with 10⁵ and 4·10⁵ vertices and ε = 0.002 produced no conflict; max g = 0.90; when g was near its maximum, removing one active vertex changed about 20 vertices on average, independently of the size of the graph (Lemma 4).
3. *Types with S = 0.* If S(z(f)) = 0 there are no edges between uncoloured vertices; this does not occur along the path since S ≥ s₀.
4. *k = 3, d = 4, lists of size 3.* Only vertices without coloured neighbours have three colours; the argument does not use this.
5. *Vertices outside Y* in Φ_Y are never coloured; for Y_n ↑ V this disappears (Proposition 5).
6. *Order of the constants:* (d,k) → certificate → s₀, γ, Λ, ϱ → C₁(d,k,γ), ε₀(d,k,γ) → N. The colouring is a composition of finitely many (JN+1) factor maps.

## 11. Match with the sheet N193

- *Verbatim (Lyons–Nazarov, Section 5):* "What is the minimum number of colors for a proper coloring that is an IID factor?" For T_d. **Answered: d = 4: 3; d = 6: 4.** (d = 3: 3 was known.) For d = 5: 3 or 4. Explicit lower bounds for all d.
- *Open:* the exact value for d = 5 and for d ≥ 7, and the asymptotics beyond the known (1+o(1))d/(2 log d) ≤ χ_IID(T_d) ≤ (1+o(1))d/log d.
- Thornton's Problem 4.1 is answered.

## 12. Novelty and credit

*Searches (21–22 December 2026):* arXiv: "factor of iid" (60 titles), measurable/Borel chromatic numbers and colourings (104), LOCAL colouring of trees (20), landscape of locally checkable problems on trees (13), all titles read; web search in 12 phrasings; the problem list "Descriptive graph theory" (Problem 1.1: "It is either 3 or 4"); new submissions of December 2026. No solution of Problem 4.1, no value of χ_IID(T_d) for d ≥ 4 was found. **Verdict: new as far as we can tell.**

*Credit.* The greedy algorithm, the class of nearsighted states, the vector field and the branching description are Thornton's; in his version the active vertices are treated simultaneously, which creates a small set of errors ("red" vertices), and he obtains approximate 3-colourings of T_4 and proper 5-colourings of T_6. The corresponding algorithm on random regular graphs is due to L. Shi and N. Wormald, *Colouring random 4-regular graphs* and *Colouring random regular graphs*, Combin. Probab. Comput. 16 (2007) 309–344 and 459–494; they prove that random 4-regular graphs are asymptotically almost surely 3-colourable and random 6-regular graphs 4-colourable, and find a closed-form solution for d = 4. The entropy inequality in Section 2, Step 1, is known for Aut(T_d)-factors (Backhausz–Gerencsér–Harangi). **New here:** treating the active vertices one after the other in the order of random time stamps, the proof that this makes sense on the infinite tree (Lemma 4, Proposition 5) and has no errors at all, the linearization (8.1), and the explicit bound of Theorem 2 for colourings.

## 13. What an auditor should attack hardest

1. Lemma 4, (3): the structure of an interval of non-defects in the two processes, and the claim Q* ≤ P*+2.
2. Lemma 4, (5): that the events are revealed in an order for which the next branch is fresh (in particular for blocks that are open from the *outer* end), and that defects are independent of the branch beyond the next vertex.
3. Lemma 3: independence of the colour of w′ from L_f(w), and case (c).
4. Proposition 5(c): (S4) for f′, and equivariance under the uncountable group Aut(T).
5. Lemma 6, (7.3), Steps 1–3.
6. Proposition 7(b),(c): that C₁ depends only on (d,k,γ), so that N can be chosen last.
7. The certificate: the error bounds in `certificate.py`.

## 14. Proposed sheet text (LaTeX)

```latex
\item[(1)] \emph{Exact values for $d=4$ and $d=6$.} $\chi_{\mathrm{IID}}(T_4)=3$, which answers \cite[Problem~4.1]{Tho} (the free
group $F_2$ has a measurable $3$-colouring), $\chi_{\mathrm{IID}}(T_6)=4$, and $\chi_{\mathrm{IID}}(T_5)\le4$.
\item[(2)] \emph{An explicit lower bound.} If $T_d$ has (even approximate) FIID proper $k$-colourings, then $k(1-1/k)^{d/2}\ge1$. Hence
$\chi_{\mathrm{IID}}(T_d)\ge4$ for $d\ge6$, $\ge5$ for $d\ge10$ and $\ge6$ for $d\ge15$.

\emph{Proof in brief.} (2): for an FIID process on $T_d$ the entropies satisfy $\frac d2H(\mathrm{edge})\ge(d-1)H(\mathrm{vertex})$; optimize over
laws on edges without mass on the diagonal. (1): in the greedy list-colouring algorithm of Shi--Wormald and Thornton a small random set of
uncoloured vertices is activated, coloured from its lists, and forced colours are propagated. We treat the active vertices one after the
other, in the order of i.i.d.\ time stamps. On a tree a single cascade never creates a conflict, so all partial colourings are proper and
all lists keep at least two colours. The cascades are subcritical, so each vertex is influenced by finitely many active vertices and the
rule defines a factor of i.i.d.\ labels; the two sides of an edge with uncoloured ends stay conditionally independent. The densities of the
vertex types follow a differential equation, which becomes linear with rational coefficients after a change of time. A finite certificate in
exact arithmetic shows that the uncoloured components become finite before the cascades become critical; finite trees with lists of size
$\ge2$ can be coloured.

\emph{Still open:} $\chi_{\mathrm{IID}}(T_5)\in\{3,4\}$, the values for $d\ge7$, and the asymptotic constant.
```
Bibliography data used: R. Thornton, *Factor of iid colorings of trees*, arXiv:2402.02575; L. Shi, N. Wormald, Combin. Probab. Comput. 16 (2007) 309–344, DOI 10.1017/S0963548306007693, and 459–494, DOI 10.1017/S0963548306007954; Á. Backhausz, B. Gerencsér, V. Harangi, Groups Geom. Dyn. 13 (2019) 389–414, arXiv:1706.04937; R. Lyons, Y. Peres, *Probability on Trees and Networks*, Cambridge University Press 2016.

---

## Errata after the audit (21 December 2026, 22:59 PT)

The hostile audit (`audit_hostile_A.md`, md5 232145102756582d598dd95752ac890f) and the blind reconstruction (`blind_reconstruction_A.md`) confirm Theorems 1–3. The text above is the audited text (md5 9275f6de307c0b1a5c7dd49f7dcedb2b); the following corrections apply to it.

- **F1 (Sections 11 and 14).** The asymptotic constant is not open: χ_IID(T_d) = (1+o(1))d/ln d by Rahman–Virág (Ann. Probab. 45 (2017) 1543–1577; FIID independent sets of T_d have density at most (1+o(1))(ln d)/d) and Bernshteyn (Adv. Math. 353 (2019) 153–223). In Section 11 replace the last part of "Open" by "asymptotically χ_IID(T_d) = (1+o(1))d/ln d is known"; in Section 14 delete "and the asymptotic constant".
- **F2 (Section 12, "New here", and Section 14; credit).** (a) The inequality k(1−1/k)^{d/2} ≥ 1 of Theorem 2 is the first moment bound of Molloy and Reed for random d-regular graphs (L. Shi, N. Wormald, Combin. Probab. Comput. 16 (2007) 459–494, Theorem 1.3), here in the setting of factors. For FIID 3-colourings and d = 6 (hence d ≥ 6) it is stated and proved in E. Aronesty, arXiv:2612.08173 (4 December 2026, unrefereed), Section 1. (b) The entropy inequality in Section 2, Step 1, is implicit in work of L. Bowen; a special case is due to Rahman and Virág, a full proof to Backhausz and Szegedy (Random Structures Algorithms 53 (2018) 389–416). (c) The linear system (8.1) is, in another normalization, the system (4.21)–(4.22) of Shi and Wormald, Colouring random 4-regular graphs (Combin. Probab. Comput. 16 (2007) 309–344), with the same time variable; condition (H) corresponds to conditions (i), (ii) of Theorem 1.2 of their second paper. (d) The greedy rule with forced colours goes back to D. Achlioptas and C. Moore (J. Comput. System Sci. 67 (2003) 441–471). So "the linearization (8.1), and the explicit bound of Theorem 2 for colourings" has to be deleted from "New here".
- **F3 (proof of Proposition 7, (b)).** Add: in each phase the entries of the matrix of (8.1) off the diagonal and outside the row of T_j are ≥ 0, and z_{T_j} > 0; so all coordinates of z stay ≥ 0. Moreover (Σ_t z_t)′ = −(2/k)Σ_a a z_{(a,2)} − h/a_{T_j} < 0, so Σ_t z_t ≤ 1. Hence the path lies in [0,1]^𝒯, and in 𝒦.
- **F4 (`code_A/certificate.out`).** The numbers after "B(end) <=" are rounded to nearest, so their last digit is not a bound; the table in Section 9 is correct.
- *Not needed, but shorter.* A second proof of Lemma 4 without closed and free vertices is in `audit_hostile_A.md`, Section 4, A1. A different proof of Theorems 1 and 3 with one random order of all vertices, a closed equation for the densities and polynomial inequalities that can be checked by hand is in `blind_reconstruction_A.md`, Sections 2 and 3.
