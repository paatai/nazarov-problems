Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (target `fiid-matching-exponential`, problem N196)

Object: `constructor_A.md`, md5 00080c23993a04b9d6b344d9c56c806e (checked at the start and at the end). Audit from 22:45 PT to 23:12 PT, Monday 21 December 2026. Code: `code_audit_A/`. No `blind_*` file was opened, neither of this target nor of the related ones. Third-party papers were kept outside the repository.

## 1. Verdicts

| Claim | Verdict | Remark |
|---|---|---|
| Lemma 1 (edge cuts) | **VALID** | agrees with Csóka–Lippner; the reference needs the journal numbering (F1) |
| Lemma 2 (one end ⇒ bounded diameter) | **VALID** | |
| Proposition 3 (fractional correction) | **VALID** | constants recomputed; order δ, k, D, R is correct |
| Edmonds' theorem as quoted | **VALID** | the same statement as Schrijver, Corollary 25.1a |
| Proposition 4 (rounding) | **VALID** | also for β = 0 and for disconnected odd sets |
| Proposition 5 (stability) | **VALID** | ν depends on G and ε only |
| **Theorem 1** | **VALID** | no gap found; no change of the proof is needed |
| **Theorem 2** | **VALID** | |
| **Corollary 3** | **VALID** | |
| **Corollary 4** (Question 1.5 of Bowen–Kun–Sabok) | **VALID** | |
| **Corollary 5** (question of Lyons and Nazarov) | **VALID**, and a complete answer | item (6)(e) of the sheet was re-proved here by a different and short argument (Section 4), so nothing in this corollary is conditional any more |
| **Corollary 6** (Aut(G)-equivariance) | **VALID** | |
| Appendix A (Bowen–Kun–Sabok, regular case) | **VALID** | known result; proof complete |
| Novelty section | VALID WITH FIXES | F2 |
| Proposed sheet text | VALID WITH FIXES | F1–F3; accepted wording in Section 9 |
| **Novelty of Theorems 1, 2 and Corollaries 3–6** | **NEW AS FAR AS WE CAN TELL** | Section 7 |

**Recommended status of N196: SOLVED** (`progress: full`, `result: solved`), as soon as the blind reconstruction has also passed. The literature status stays "partially solved".

I tried to break the theorem at every point named in the task and did not succeed. The proof is short, but it is complete.

---

## 2. Line-by-line check

**Definitions.** The two definitions of hyperfiniteness and the mass transport principle are used only in the forms in which they are stated. 𝒢[Q] is the induced graph on a class Q of ℱ; Q may be disconnected, which is harmless.

**Lemma 1.** With the four classes P₁,…,P₄ the right side minus the left side is 2e₂₃ in (S1) and 2e₁₄ in (S2). (a): F∩φ(F) and F∪φ(F) are finite and nonempty, so both have boundary ≥ κ and therefore = κ; minimality gives φ(F) = F. The inequality d−j ≤ |F|−1 uses that the graph is simple; (d−j+1)j = d+(j−1)(d−j) is correct and 1 ≤ j ≤ d. (b): |F| = 2 is excluded because 2d−2 > d for d ≥ 3. In the claim, m ≥ 2 is excluded by (S2) and m = 1 by (S1) (then |F∩F′| = |F|−1 ≥ 2); so stab(F) is transitive on F, (j−1)(d−j) = 0, j = d is impossible, and F is a d-clique with one outgoing edge at every vertex. Any d-clique has boundary d and size |F|, so the claim applies to it. The set of edges not contained in a common d-clique is then a perfect matching. One-endedness is not used, which is what I need in Section 4.
*Comparison with the source:* Csóka–Lippner, arXiv:1211.2374v1, Lemma 2.5 and Corollary 2.6, state the same dichotomy; in the journal version (Groups Geom. Dyn. 11 (2017), 211–243) they are **Lemma 2.6 and Corollary 2.7** (F1).

**Lemma 2.** The edge x_ny_n exists: I_n ≠ V, and a component of G∖S_n is joined only to S_n. Pointwise convergence along a subsequence is by compactness of {0,1}^V. |∂S| ≤ k holds because every finite subset of ∂S lies in ∂ψ_n(S_n) for large n. Both ψ_n(S_n) and ψ_n(I_n) are connected and leave every ball (for S_n because the diameters are unbounded, for I_n because it is infinite), so they have at least m+1 points in the balls of radius m about o and y; these balls are finite, so the bound passes to the limit. ∂S ≠ ∅ because o ∈ S, y ∉ S. G∖F has finitely many components, each inside S or inside V∖S, and both parts are infinite; so there are two infinite components. Correct. S may have holes; the proof does not care.

**Proposition 3.** I recomputed every constant.
- (4.1): dist(e,U) ≤ dist(p,U) ≤ dist(p′,U)+dist(p,p′) and dist(p′,U) ≤ dist(e′,U)+1; s ↦ max(δ,1−s/R) is 1/R-Lipschitz; for U = ∅ both sides are trivial.
- η: on U we have t = 1 on E_x, so η = 0; off U, η(x) = t(e_x) − (1/d)Σt(e). Correct, |η| ≤ 1/R.
- h_x: the signs at x_i (1 ≤ i ≤ L−1) are opposite and both signs at x₀ are +, because L is odd. So h_x(E_v) = [v = x].
- (4.3), (4.4): at most b points x contribute at an edge, each at most 1/(2R). R ≥ bd/δ holds since k ≥ 1 and D ≥ 0.
- Reduction to connected S: edges of ∂ of a component of G[S] leave S; z ≥ 0. One component is odd. Correct for all odd S, connected or not.
- |∂S| < 2d/δ implies |∂S| ≤ k. Every edge of ∂S has an endpoint in S, so all these edges have t within (D+1)/R of each other.
- Case 1: z₀(e) − [(1−τ)1_M(e)+τ/d] = (τ−t(e))(1_M(e)−1/d) ≥ −(D+1)/R, which is better than the text; with |∂S| ≥ d+1 one gets z(∂S) ≥ 1+τ/d − k(2D+2+b)/R ≥ 1+δ/d−δ/d. Only |M∩∂S| ≥ 1 is used.
- Case 2: M matches S∖U inside S, so |S∩U| is odd. dist(e,U) ≤ D for e ∈ ∂S. The bound |∂S| ≥ d+1 is used for the main term and |∂S| ≤ k for the error term; both are available.
- (iii): dist(x,U) > R means ≥ R+1, so dist(e,U) ≥ R and t = δ on E_x. The sum is ≤ 2δ+δ/2 < 4δ = ε.
- Borel measurability: distances to a Borel set, a Borel choice of an odd cycle through every point (finitely many candidates; Lusin–Novikov), finite sums. Correct.
The choice is not circular: ε → δ → k → D(k) → R; D does not depend on R, M or the graphing.

**Edmonds' polytope.** Schrijver, *Combinatorial Optimization*, Corollary 25.1a: x ≥ 0, x(δ(v)) ≤ 1, x(E[U]) ≤ ⌊|U|/2⌋ for all U with |U| odd. This is what is used; the odd sets in the theorem are arbitrary, and Proposition 3(ii) is proved for arbitrary finite odd sets.

**Proposition 4.** For S ⊂ Q the set E(S) in H_Q is the set E(S) in 𝒢 because H_Q is induced, and ∂S is taken in 𝒢; so 2z(E(S)) = |S| − z(∂S) ≤ |S|−1. The two averages are exact (for a fixed edge, 1_{N_i}(e)−1_M(e) has a constant sign). The minimiser exists and can be chosen in a Borel way (finitely many matchings of a finite Borel-ordered graph). Integration over the classes is the mass transport principle for ℱ. The right side is μ(Y)/κ+β/β′ ≤ 2, so μ(U(M′)) ≤ 2κ and the in-class part of the change is ≤ 2β′ ≤ 2β+2κ. For β = 0 the choice β′ = κ still works. Edges of M△M′ between classes belong to M and have both ends in Y. Total 2β+3κ. Correct.

**Proposition 5.** μ{dist(·,U) ≤ R} ≤ |B_R|μ(U) by mass transport; β ≤ ε/8+2·ε/16 = ε/4; κ = min(η/2,ε/6) gives μ(U(M′)) ≤ η and total change ≤ ε/2+ε/2. η enters only through κ, not through ν. **This is the decisive point and it is right:** the price is paid once, and the remaining unmatched mass is as small as one likes.

**Section 6.** Start: 1/d satisfies (i), and (ii) by Lemma 1(a). ν_n ≤ 2^{−n} → 0. Borel–Cantelli gives convergence of the status of almost every point. The limit set of edges is a Borel matching. A point that is eventually constant and unmatched lies in ⋃_m⋂_{n≥m}U(M_n), a null set. Correct.

**Theorem 2.**
- Degrees ≤ 1/c, L·|B(x,L)| ≤ b. Correct.
- (1a): infinitely many different connected sets through x have unbounded size; the limit argument is that of Lemma 2 with x, y fixed, so no transitivity is needed.
- (1b): the components of G∖S₁ are joined only to S₁, so V∖I and the K_i are connected with connected complement; parity: |V∖I| = |S₁|+Σ|K_i|. If all of |V∖I|, |K₁|, …, |K_m| were even, |S₁| would be even. Correct, and ∂S′ ⊂ ∂S₁ ⊂ ∂S.
- (2): an edge has finitely many neighbours in the new graph on E by (1a), so ϱ-balls are finite; the graph is connected because it contains the line graph of G.
- (3): z₀(e) = (1−τ)1_M+τw+(τ−t)(1_M−w) and |1_M−w| ≤ 1. R ≥ b/(cδ) since k ≥ 2. If M∩∂S = ∅ then ∂S ⊂ Z, so t = 1 there. The telescoping sum for h_x is correct for closed walks with repeated edges and vertices. (iii′): 2δ+Δb/(2R) ≤ 2.5δ.
- Measurability of ℬ_k: "V∖S is connected" is equivalent to "any two neighbours of S outside S are joined by a path that avoids S", a countable union of Borel conditions. Correct.
- (4): A_x is finite and does not depend on M; if e′ ∈ ∂S with |S| odd and M∩∂S = ∅ then S∩U ≠ ∅, so A_x meets U in both cases. U ↦ Σ_{j≤J}μ(f_j^{−1}(U)) is a finite measure and vanishes on null sets because f_j(x) lies in the component of x and saturations of null sets are null. So it is absolutely continuous in the ε–δ sense. Correct.
- (5): β ≤ 3δ+2κ′ = ε/8+ε/8. w satisfies (i), (ii). Correct.

**Corollary 3.** {y,s·y} with y = g^{−1}x is {g^{−1}x,(gs^{−1})^{−1}x}, so g ↦ g^{−1}x is an isomorphism of Cay(Γ,S) (left action, right multiplication by S) onto the component. {γg,γgs} ∈ Φ(γω) ⇔ (g^{−1}ω,s^{−1}g^{−1}ω) ∈ M. The definition of Φ does not depend on which endpoint is called g because M and S are symmetric. An increasing union of finite relations gives the definition of hyperfiniteness used here because degrees are finite. Correct.

**Corollary 6.** (1) The pairs of 𝒪 with exactly one member in F give at most |∂F| in each direction, so |p−q||F| ≤ |∂F|. Correct; m(A_x) is constant, which is unimodularity. (2) The set Ω of injective labellings is a G_δ, A_o is compact, so X is standard Borel. π_ω is well defined, equivariant and injective by freeness; 𝒢 is symmetric because π_{a^{−1}ω}(u) = π_ω(a(u)); it is Borel because it is a finite union of graphs of Borel functions over a Borel section of Ω → X. The mass transport identity follows from (1). (3) Given ω₁ the T_{x,i} are uniform on 𝒮_x, so the rates do not depend on ω₁ and the first arrival has the law λ_s/λ_h. The two uses of (1) are for invariant functions of the pair (x,v). The count Σ_xE#{x′~x : |T_{v,1}∩{x,x′}| = 1} = 2|∂F| is right. (4) correct. Non-bipartiteness is used only in (4).

**Appendix A.** Read in full and compared with Bowen–Kun–Sabok (Lemma 4.2, Proposition 5.2, Lemma 5.3, Proposition 6.2, Lemma 6.3, Theorem 6.4). (★) in A.1 uses that heights increase strictly along T and that different members of one 𝒟_i are disjoint. T_n(e) is the largest member of rank ≤ n of the chain of elements of 𝒯 that contain e, so it increases to infinity, and the levels n₀ < … < n_k exist off a small set. In A.2 the vertices of odd degree of L_T lie in N(K₁)∪…∪N(K_r) ⊂ W_T; an edge outside L lies in at most one W_T, and rk(T) determines i. In A.4, (d+k)s ≤ ½, 2ds is the exact bound outside L, the lower bound s√(k/3) is Hölder's inequality, and the functional outside L is affine because χ ∈ {0,1} there. The slope 1/3 fits Ekeland's principle. "Bipartite" is used only for "all cycles are even", so no measurable bipartition is needed. Correct.

---

## 3. Sources, checked in the texts

| Quoted | What the source says | Fits? |
|---|---|---|
| Csóka–Lippner, Theorem 1.1 (journal and arXiv version) | "Let Γ be a finitely generated non-amenable group with finite symmetric generating set S. … Then there is a factor of IID on G that is almost surely a perfect matching." Γ-equivariance; no bipartiteness. The case of a real cut of size d is treated separately by the invariant matching. | yes: all non-amenable groups, all S |
| Bowen–Kun–Sabok, arXiv:2106.01988v2, Corollary 1.2 | "Every regular hyperfinite one-ended bipartite graphing admits a measurable perfect matching"; bipartite means without odd cycles | yes |
| the same, Theorem 1.4 and Question 1.5 | as quoted by the constructor; still a preprint | yes |
| the same, Example 3.1 | one-ended hyperfinite bipartite graphing with a fractional but without a measurable perfect matching | see Section 5 |
| Timár, Electron. Commun. Probab. 24 (2019), no. 72, Theorem 1.1 | factor-of-IID one-ended spanning tree in every ergodic amenable unimodular one-ended random graph | yes |
| Conley–Gaboriau–Marks–Tucker-Drob, arXiv:2104.07431, Lemma 2.10 | locally finite, μ-hyperfinite, μ-nowhere two-ended, measure preserving ⇒ Borel a.e. one-ended spanning subforest with the same components | yes |
| Kun, arXiv:2106.02013v3, Question 5.1 | as quoted | yes |

---

## 4. The two-ended case, item (6)(e) of the sheet

*Record.* Item (6)(e) passed a hostile audit and a blind reconstruction (`targets/fiid-matchings/AUDIT.md`, constructor E). It covers both types of two-ended groups, every generating set, bipartite and non-bipartite graphs. Because Corollary 5 depends on it, I did not rely on the record and proved it again by another route. The proof below is mine; it uses only Lemma 1 of the constructor and the theorems of Hall and Tutte.

**Structure.** A two-ended finitely generated group has a finite normal subgroup Δ with Γ/Δ ≅ ℤ or Γ/Δ ≅ D_∞ (Wall; Scott–Wall, Theorem 5.12).

*Γ/Δ ≅ D_∞.* Some s ∈ S maps to a reflection (translations do not generate D_∞). Its image has order 2, so s has finite even order. The left cosets of ⟨s⟩ are edges or even cycles of Cay(Γ,S); choose one of the two perfect matchings of every cycle by means of the labels. This works for every S. Such a group is not ℤ⋉Δ′ with Δ′ finite, because in ℤ⋉Δ′ all elements of finite order lie in the finite group Δ′, while Γ has infinitely many of them (the preimages of the reflections).

*Γ/Δ ≅ ℤ, |Δ| odd.* For a perfect matching M let c_n be the number of its edges between heights ≤ n and > n. At height n+1 let a, b, h points be matched downwards, upwards, horizontally; then c_{n+1}−c_n = b−a ≡ |Δ|−h ≡ 1 (mod 2), since h is even. So for an FIID perfect matching the event "c₀ is even" has probability ½ and is invariant under t², t of height 1; this contradicts mixing. S is arbitrary. With labels on edges the argument is the same.

*Γ/Δ ≅ ℤ, |Δ| even.* **Proposition T.** *For every finite symmetric generating set S, 1 ∉ S, G = Cay(Γ,S) has an FIID perfect matching.*

Let π: Γ → ℤ be the quotient map ("height"), d = |S|, r = max π(S), and let u, u, v be the numbers of s ∈ S with π(s) > 0, < 0, = 0; so d = 2u+v. At every vertex there are u ascending, u descending and v horizontal edges. For finite K let ∂↑K, ∂↓K, ∂→K be the boundary edges that are ascending, descending, horizontal at their end in K. A non-horizontal edge inside K is ascending at one end and descending at the other, so |∂↑K| = u|K|−i(K) = |∂↓K|, where i(K) is the number of these edges. Hence

(T1) |∂↑K|+½|∂→K| = |∂↓K|+½|∂→K| = ½|∂K|.

(T2) *Let K₁,…,K_q be pairwise disjoint finite sets and A a finite set disjoint from all of them. If all ascending and horizontal boundary edges of every K_i end in A, then Σ|∂K_i| ≤ d|A|.* Indeed an edge that is ascending (horizontal) at its end in K_i is descending (horizontal) at its end in A, so ½Σ|∂K_i| = Σ(|∂↑K_i|+½|∂→K_i|) ≤ (u+v/2)|A| by (T1). The same holds with "descending" for "ascending".

(T3) There is D₀ such that vertices whose heights differ by at most 1 have distance ≤ D₀. So two vertices with heights in an interval I″ are joined by a path with heights in the rD₀-neighbourhood of I″.

*(N) G is not bipartite.* Then d ≥ 3. If (∗) of the constructor fails, Lemma 1(b) gives an invariant perfect matching. Assume (∗). *Claim: the slab T = π^{−1}([1,ℓ]) has a perfect matching for all ℓ ≥ ℓ\*.* Suppose not. |T| is even, so by Tutte's theorem there is A ⊂ T such that the number q of odd components of G[T∖A] is at least |A|+2. Let 𝒪 be the set of these components and B = |∂T|, which does not depend on ℓ for ℓ ≥ r. Let a₀ be the number of pairs (x,e), x ∈ A, x ∈ e, such that the other end of e is not in ⋃𝒪. Then Σ_{K∈𝒪}|∂K| ≤ d|A|−a₀+B, and |∂K| ≥ d by Lemma 1(a), so Σ_{K∈𝒪}(|∂K|−d)+a₀ ≤ B. Call an edge bad if it belongs to ∂K for some K ∈ 𝒪 with |∂K| > d, or if it is counted in a₀. There are at most (d+2)B bad edges, a number independent of ℓ. So for given N and all large ℓ there is an interval I ⊂ [1+r,ℓ−r] of N consecutive integers such that no bad edge has an end with height in I. If x ∈ A has its height in I, then all its neighbours lie in odd components with |∂K| = d, which are single points by (∗); if y is such a point with height in I, all neighbours of y are in A. So if some x₀ ∈ A had a height in the middle part I′ of I (distance at least r(L+1) from the ends), the ball B(x₀,L) would be 2-coloured by A and its complement. This contradicts the odd cycle of length L through x₀. So no point of A has its height in I′, and by (T3) all points with heights in a smaller interval I″, |I″| ≥ 2r, lie in one component K₀ of G[T∖A]. Every other component, and every point of A, lies below or above I″. Let 𝒪₋, A₋ be the parts below I″ (without K₀). All ascending and horizontal boundary edges of K ∈ 𝒪₋ stay in T, so they end in A, and in A₋ because |I″| ≥ r. By (T2) and |∂K| ≥ d, |𝒪₋| ≤ |A₋|. In the same way, with descending edges, |𝒪₊| ≤ |A₊|. So q ≤ |A|+1, a contradiction.

*(B) G is bipartite.* The left multiplications preserve the bipartition, so there is a homomorphism c: Γ → ℤ/2 with c = 1 on S that gives the colours. Call a finite set R a *region from a to b* if π^{−1}((a,b)) ⊂ R ⊂ π^{−1}([a,b]), R has equally many points of both colours, and R is a union of full levels if v > 0. *Claim: G[R] has a perfect matching if b−a ≥ ℓ\*.* Otherwise, by Hall's theorem, there is a set X of points of one colour with |N_R(X)| < |X|. The number of edges from N_R(X) to Γ∖X is d(|N_R(X)|−|X|)+e(X,Γ∖R), which is less than a constant independent of b−a. So there is a long interval I in the middle such that none of these edges has an end with height in I. Then P = X∪N_R(X) contains with a point with height in I all its neighbours, and by (T3) P contains all or none of the points with heights in some I″ ⊂ I, |I″| ≥ 2r. *None:* X = X₋∪X₊ with disjoint neighbourhoods N_R(X₋) below and N_R(X₊) above I″; the ascending and horizontal edges at points of X₋ stay in R, so |X₋| ≤ |N_R(X₋)| by (T2); likewise |X₊| ≤ |N_R(X₊)|, a contradiction. *All:* let Y be the set of points of the other colour in R∖N_R(X). Then N_R(Y) is disjoint from X, so |N_R(Y)| < |Y| because R is balanced, and neither Y nor N_R(Y) has a point with height in I″; apply the first case to Y.

*The matching.* The sums mod 1 of the labels on the levels π^{−1}(n) are independent and uniform. They define an FIID set of heights n₁, n₂, … with gaps ≥ ℓ\*. In case (N), and in case (B) if c is not constant on Δ (then every level is balanced), use the slabs π^{−1}([n_i,n_{i+1})). If c is constant on Δ, then c = π mod 2 and v = 0; split every level π^{−1}(n_i) into the |Δ|/2 points with the largest labels and the rest, give the first half to the region above and the second half to the region below. If n_{i+1}−n_i is odd, the full levels between are balanced and the two halves have different colours; if it is even, the full levels between have |Δ| points too many of the colour opposite to that of the two halves, which have |Δ| points together. So all regions are balanced. In every region take the first perfect matching in the order given by the labels. ∎

With Borel marker sets the same proof gives Borel perfect matchings for all free Borel actions. **Conclusion: item (6)(e) is correct and complete:** both types of groups, every S, bipartite or not.

---

## 5. Is it a complete answer? Known obstructions

**What Lyons and Nazarov ask.** The question is in Section 1, page 2, of arXiv:0911.0092v3 (the open questions of their Section 5 are about colourings only): given a finitely generated group Γ, a Cayley graph G of Γ, and independent uniform labels on every *edge (or vertex)*, is there a Γ-factor perfect matching? "In the case of the usual Cayley graph of ℤ, the answer is no … However, this may be the only exception." Corollary 5 decides this for every pair (Γ,S) with Γ infinite. *Labels on edges:* same answer. Edge labels are a Γ-factor of vertex labels (split the label of x into independent labels ω_s(x), s ∈ S, and give {x,xs} the label ω_s(x)+ω_{s^{−1}}(xs) mod 1; every half-edge is used once), and vertex labels are a factor of edge labels by their Remark 2.5. *Finite groups:* trivial, |Γ| even is necessary and sufficient. So the answer is complete. The same holds for Problem 14.5 of the survey of Kechris and Marks (version of October 2020; Question 13.5 in the version quoted by Bowen–Kun–Sabok): "For which infinite, amenable marked groups (Γ,S) does the graph … admit a Borel perfect matching almost everywhere …?" The only-if part was known (Weilacher, Proposition 1; Bowen–Kun–Sabok).

*Bonus.* For infinite finitely generated amenable Γ the same condition decides whether the Schreier graph of *every* free p.m.p. action has a measurable perfect matching for every S (Theorem 1, Bowen–Kun–Sabok Corollary 1.2, item (6)(e); Bernoulli action for the exceptions). This settles the amenable case of Question 5.1 of Kun.

**Obstructions, and why they do not contradict Theorems 1 and 2.**
1. *Cay(ℤ,{±1,±2}), ℤ×(odd group).* Two ends. Lemma 2 is false there: long odd intervals have |∂S| = 6 and z(∂S) ≈ 6δ/4 < 1. Seen in the control run below. Parity flux needs finite cuts between two ends; a one-ended graph has none.
2. *Laczkovich; Conley–Kechris (even degree d).* Components are two-ended (lines, or lines of finite blocks), so they are excluded by the hypothesis.
3. *Bowen–Kun–Sabok, Example 3.1* (one-ended, hyperfinite, bounded degree, fractional but no measurable perfect matching). The 4-cycles force the value 0 on the connecting edges in every fractional perfect matching, so w ≥ c > 0 is impossible. The same mechanism with non-bipartite gadgets is excluded in general. By the rounding argument of Proposition 4, a function w with (a) and w(∂S) ≥ 1 for all odd S is an average of almost perfect matchings of finite pieces. So an edge with w(e) ≥ c is really used by such matchings (no forced edges). And a gadget K of odd size ≥ 3 that is joined to the rest by two edges is crossed by exactly one of them, so w(∂K) = 1, against (b).
4. *Kun's treeings.* Acyclic, d ≥ 3: infinitely many ends, not hyperfinite; (c) fails too.
5. *Bipartite one-ended graphs.* Proposition 5 is false for them (the strip example of the constructor is correct: one unmatched point per row and strip, alternately black and white borders). The proof stops at Step 2 (no odd cycle), as it must.
6. *Odd finite pieces.* A class Q of odd size leaves at least one point unmatched; this is contained in the bound |Q∩Y|, because z(∂Q) ≥ 1 for odd |Q|. No contradiction.
7. *Consistency.* The result agrees with Weilacher's theorem for ℤⁿ, n ≥ 2, with items (1)–(8) of the sheet, and with the separate report of this project on subexponential growth, which has a different proof.

---

## 6. Numerics (illustration only)

`code_audit_A/check_audit.py`, output `check_audit.out`, one process, 40 s; written from the statements, without using `code_A`.
1. Proposition 3 in exact integer arithmetic on two triangular tori, two quotients of BS(1,2) and the Heisenberg group mod 6 (126 to 378 vertices, 2 or 4 unmatched points): vertex sums exactly 1, minimum odd cut exactly 1. Control Cay(ℤ/80,{±1,±2}): minimum odd cut 140/192 < 1, on an interval of 27 points.
2. Propositions 4–5: the smallest |M△N| over perfect matchings N is at most Σ|z−1_M| in all cases, as the polytope argument predicts.
3. Proposition T: 116 random examples ℤ⋉Δ, |Δ| ∈ {2,4,6,8,12} (33 not bipartite, 43 bipartite with balanced levels, 40 with monochromatic levels and half-level regions): perfect matchings for all lengths ≥ 8 up to the largest length tested.

---

## 7. Novelty

*Searches on 21 December 2026.* arXiv, title and abstract, 27 queries; lists with at most 40 hits were read completely, longer ones on the first page (perfect matching with: hyperfinite, graphing, one-ended, factor of iid, amenable group, Schreier, Borel graph, unimodular; matching polytope measurable; measurable Tutte; one-ended graphing; fractional perfect matching rounding; Bowen Kun Sabok; Lyons Nazarov; and others). New submissions of 15–21 December in six categories. Author lists of the people active in the field (raw lists made the same evening for a related audit, titles read again). Fifteen works citing Bowen–Kun–Sabok (list of 21 December); the sheet records 26 citers checked on 20 December. Five web searches. Two public collections of unrefereed drafts. Full texts searched for "non-bipartite", "Tutte", "Edmonds", "odd cycle": 2210.14300, 2212.03785, 2310.20047v3, 2408.09597, 2501.07352, 2509.15000, 2512.17071, 2601.19045, 2601.19046, 2602.05185, 2605.16152, 2606.01684, 2606.11558, 2608.15422, 2608.16464, 2608.22565, 2609.33890, 2610.13551, 2611.31136, 2612.10338, 2612.23305.

*Result.* No paper contains Theorem 1 or 2 or answers Question 1.5. Closest: Kastner–Lyons (non-amenable, Baire measurable, not bipartite), Bernshteyn–Bowen–Weilacher (unbalanced graphs), Murray (two-ended, bipartite edge colourings), Bowen–Conley–Weilacher (k-factors, bipartite). A web summary claimed that arXiv:2212.03785 (Bowen–Kun–Sabok, uniform Gardner conjecture) answers Question 1.5; I read the paper: it concerns equidecompositions, i.e. bipartite matchings, and does not mention non-bipartite graphs. *Known before:* abelian groups (Weilacher, Theorem 2, also non-bipartite), bipartite graphs, non-amenable groups, and the classes (1)–(8) of the sheet.

**Verdict: NEW AS FAR AS WE CAN TELL.**

---

## 8. Fixes

Required, all minor; none touches a proof.
- **F1 (reference).** In the journal version of Csóka–Lippner the dichotomy is **Lemma 2.6 and Corollary 2.7**; Lemma 2.5 and Corollary 2.6 are the numbers of arXiv v1. Correct Section 3 (parenthesis after Lemma 1) and the credit line of the sheet text.
- **F2 (Section 11, wording).** "No paper treats non-bipartite one-ended amenable Cayley graphs" is false as it stands: Weilacher's Theorem 2 covers all Cayley graphs of ℤⁿ, n ≥ 2. Write "apart from abelian groups (Weilacher)". The verdict paragraph of the constructor already says so.
- **F3 (sheet text).** Say "almost all of whose components"; say "p.m.p." in the last general statement; "finitely generated" in the bold sentence; mention the abelian case in the credit.

Optional.
- O1. Mention that the answer is the same for labels on the edges, and Problem 14.5 of Kechris–Marks.
- O2. Replace the reference to (6)(e) in a paper by Proposition T; then the whole answer rests on Csóka–Lippner, Timár's tree theorem, Edmonds' theorem and the proofs of this project.
- O3 (mine, checked by nobody else). The components need not be isomorphic to one fixed graph: every hyperfinite p.m.p. graphing whose components are almost surely one-ended and vertex-transitive has a measurable perfect matching. Split X into the invariant Borel sets on which the degree d, bipartiteness, the length of the shortest odd cycle and the alternative in Lemma 1(b) are fixed; use Theorem 2 with w = c = 1/d, the clique matching, or Bowen–Kun–Sabok, Corollary 1.2.

---

## 9. Accepted sheet text

To be used only after the blind reconstruction has passed. (Test compilation in a temporary copy of the sheet: no errors, no undefined references.)

```latex
\item[(9)] \emph{All one-ended groups, and the complete answer.} Let $G$ be an infinite connected locally finite vertex-transitive graph
that is one-ended and not bipartite. Then every hyperfinite p.m.p.\ graphing almost all of whose components are isomorphic to $G$ has a
measurable perfect matching. Hence, for every finitely generated one-ended amenable group $\Gamma$ and every finite symmetric generating
set $S$ for which $\mathrm{Cay}(\Gamma,S)$ is not bipartite, the Schreier graph of every free p.m.p.\ action has a measurable perfect
matching, and $\mathrm{Cay}(\Gamma,S)$ has an FIID perfect matching, even one that is equivariant under all automorphisms of the graph.
With \cite[Theorem~1.1]{CL} for non-amenable groups and \cite[Theorem~1.4]{BKS} for bipartite graphs this answers Question~1.5 of
\cite{BKS}: \textbf{every Cayley graph of every finitely generated one-ended group has an FIID perfect matching.} With (6)(e) it answers
the question of \cite{LN} and Problem~14.5 of \cite{KM} (2020 version): \textbf{a Cayley graph of an infinite finitely generated group
$\Gamma$ has an FIID perfect matching if and only if $\Gamma$ is not of the form $\Z\ltimes\Delta$ with $\Delta$ finite of odd order.}
The answer is the same for i.i.d.\ labels on the edges. For infinite amenable $\Gamma$ the same condition decides whether the Schreier graph
of every free p.m.p.\ action of $\Gamma$ has a measurable perfect matching, which is the amenable case of \cite[Question~5.1]{Kun}. More
generally, a hyperfinite p.m.p.\ graphing with one-ended components has a measurable perfect matching if it carries a fractional perfect
matching $w\ge c>0$ with $w(\partial S)\ge1+c$ for all finite sets $S$ of odd size at least $3$ and if odd closed walks of bounded length
pass through all vertices.

\emph{Proof in brief.} Let $d$ be the degree. Either the $d$-cliques of $G$ give an invariant perfect matching or $|\partial S|\ge d+1$ for
all finite $S$ with $|S|\ge2$ \cite{CL}. Let $M$ be a matching with unmatched set $U$ and let $t=\max(\delta,1-\mathrm{dist}(\cdot,U)/R)$.
The vertex sums of $(1-t)1_M+t/d$ are $1$ on $U$ and differ from $1$ by at most $1/R$ elsewhere; alternating weights along odd cycles
correct them, with an error $O(1/R)$ on every edge. The resulting function $z$ satisfies $z(\partial S)\ge1$ for every finite odd set $S$:
this is clear if $|S|=1$ or $|\partial S|\ge2d/\delta$; the other connected sets $S$ have bounded diameter, because $G$ has one end, so $t$
is nearly constant on $\partial S$, and $z(\partial S)$ is at least about $(1-t)|M\cap\partial S|+t(1+1/d)$, where either
$|M\cap\partial S|\ge1$ or $S$ meets $U$ and $t\approx1$. By the matching polytope theorem \cite{Edm}, applied on the finite pieces of a
hyperfinite exhaustion, $z$ is an average of matchings that are close to $M$ on average and leave only points near the boundaries of the
pieces unmatched. So for every $\varepsilon$ there is $\nu$ such that a matching with $\mu(U)\le\nu$ can be changed on a set of measure at
most $\varepsilon$ into a matching with an arbitrarily small unmatched set. Iterating with $\varepsilon_n=2^{-n}$ and using the
Borel--Cantelli lemma gives a measurable perfect matching.

\emph{Credit.} New as far as we can tell. Known before: non-amenable groups \cite{CL}, bipartite graphs \cite{BKS}, abelian groups
\cite[Theorem~2]{Wei}; and that the groups $\Z\ltimes\Delta$ with $|\Delta|$ odd are exceptions (\cite[Proposition~1]{Wei},
\cite[Theorem~1.4]{BKS}). The dichotomy for edge cuts is \cite[Lemma~2.6, Corollary~2.7]{CL}; rounding in the matching polytope of a
graphing was used in \cite{BKS} for bipartite graphs. \cite{BKS} is a preprint; its proof in the case that is needed here was checked and
is reproduced in the project files.
```

New references: [Edm] J. Edmonds, *Maximum matching and a polyhedron with 0,1-vertices*, J. Res. Nat. Bur. Standards Sect. B 69B (1965), 125–130. [Kun] G. Kun, *The measurable Hall theorem fails for treeings*, arXiv:2106.02013.

*Other places of the sheet that must change with it:* the lines "Our progress" and "Answer (partial)" (now: solved; question (a) no, with the exact list of exceptions; question (b) yes); the bullet "What remains open" (state of the literature; settled by (9)); the paragraph "Still open", to be replaced by: "Nothing in the question as asked. Open refinements: Borel perfect matchings at every point for free Borel actions of one-ended amenable groups beyond the cases above; non-bipartite hyperfinite graphings without the uniform conditions of (9); tail bounds; the non-amenable case of \cite[Question~5.1]{Kun}." The Borel statements in (5)–(8) are not superseded by (9). Update the audit record.

---

## 10. Weakest points

1. The whole theorem hangs on Proposition 3, Step 3. It is half a page and was checked twice, once by reading and once by deriving the inequalities with the exact remainder (τ−t)(1_M−1/d).
2. Black boxes that I did not re-prove: Csóka–Lippner, Theorem 1.1 (refereed); the one-ended spanning tree theorem (refereed for the Bernoulli action); Ornstein–Weiss (not needed for the FIID statement, by Corollary 6); Edmonds, Tutte, Hall.
3. The novelty verdict is a statement about searches, not a proof.
