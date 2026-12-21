Curated by Paata Ivanisvili

# N194 (Lyons–Schramm): invariant random colourings can need arbitrarily many colours, already on the free group of rank 2

Constructor A, fourteenth pass, Monday 21 December 2026 (times in PT; log at the end). Sheet:
`problems/N194-invariant-random-colourings-of-cayley-graphs-lyo/problem.tex` (Lyons–Nazarov 2011, Section 5; question of Lyons and Schramm,
1997). Code: `code_A/`.

## 1. Status: PROVED (negative answer, in a strong form)

For a group Γ and a symmetric set S ⊂ Γ∖{1} let χ(Γ,S) be the chromatic number of the Cayley graph Cay(Γ,S) (edges g ~ gs), and let χ_inv(Γ,S) be the
least K such that Cay(Γ,S) has a random proper K-colouring whose law is invariant under left multiplication. The Lyons–Schramm question asks whether
χ_inv = χ for every Cayley graph. Proved below, with complete elementary proofs:

* **Theorem 1.** F_2 = ⟨a,b⟩ with the 16 generators {a^{±1}, a^{±3}} ∪ {(b^j a²)^{±1} : j = ±1,±2,±3} has χ = 3 and χ_inv = 4. (Ten-line proof.)
* **Theorem 2 (all pairs, one group).** For all integers 3 ≤ k ≤ K the group F_2 has a finite symmetric generating set with χ = k and χ_inv = K. Since χ = 2
  forces χ_inv = 2, the pairs (χ,χ_inv) realised by finite generating sets of F_2 are exactly (2,2) and all (k,K) with 3 ≤ k ≤ K.
* **Theorem 3 (other groups).** (a) The same is true for every finitely generated group that maps onto F_2, for example F_2 × Z (torsion-free, one-ended,
  residually finite), every non-abelian right-angled Artin group, every closed orientable surface group of genus ≥ 2. (b) If Γ is finitely generated and
  contains a non-abelian free subgroup, then there is C(Γ) < ∞ such that for every K some finite generating set has χ ≤ C(Γ) and χ_inv ≥ K. (c) So for
  finitely generated groups that are amenable or contain F_2 (for example linear groups): χ_inv = χ for all finite generating sets if and only if the group
  is amenable.
* **Theorem 4 (an infinite generating set; recurrence).** F_2 has an infinite symmetric generating set S with χ(F_2,S) = 3 such that for *every* measure
  preserving action of F_2 and every A with μ(A) > 0 there is s ∈ S with μ(A ∩ sA) > 0. So there is no invariant random proper colouring with countably many
  colours. In the language of ergodic Ramsey theory: every countable group that contains F_2 contains a set of measurable recurrence that is not a set of
  chromatic recurrence. This answers Question 4.3 C of Bergelson and McCutcheon (Contemp. Math. 215 (1998)), with the answer "yes" that they guessed. The weaker
  statement with "topological" instead of "chromatic" recurrence, which is the one in Bergelson's amenability conjecture (1996, 2008), was known for F_2:
  Theorem 2.6(c) of the same paper; see Section 7.
* **Theorem 5 (periodic colourings).** For every K there is a connected locally finite graph with chromatic number 3 that has a periodic proper colouring, but
  every periodic proper colouring of it uses at least K colours. This answers in the negative Problem 4.9 of Abrishami, Esperet, Giocanti, Hamann, Knappe and
  Möller (Combin. Theory 5(4) (2025), #5).
* **Theorem 6 (all non-amenable groups, finitely many orbits instead of one).** Every finitely generated non-amenable group Γ acts freely, with finitely many orbits, on a locally
  finite graph with chromatic number 3 that has no Γ-invariant random proper 3-colouring. So for graphs with a free cofinite action the Lyons–Schramm property characterises amenability.
* **Theorems A and B of the coordinator's sketch**, verified and sharpened: for F_N × Z^n the invariant chromatic number is exactly 2^n; for
  ⟨a,b | a^5 = b^m⟩ with m ≥ 7 odd one has χ = 3 and χ_inv = 5 exactly (the sketch gave χ_inv ≥ 4).

*Not claimed:* anything about *Cayley graphs* of non-amenable groups without non-abelian free subgroups; small degrees or optimal constants; statements about factors of i.i.d.

**What comes from the coordinator's sketch.** The counting argument (Lemma 5(a)) with the union bound over a finite set W; the rule for extending a pair of
colours (Lemma 4, there Φ_h); the group F_N × Z^n with its generating set and its 3-colouring (Theorem A); the group and the generating set of Theorem B with
the bounds 4/5 and 1/m. **New in this report:** working in the free group itself (Lemma 3, with several "ports" on each a-line; no product, no torsion
quotient), the exact values and all pairs in one fixed group, Theorems 1, 3, 4, 5, 6, the exact value 2^n in Theorem A, the value 5 in Theorem B.

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Lemmas 1–6; Theorems 1–6, A, B; Corollary 4′; Propositions 7, 8, 9 | [proved] in Sections 3–10 |
| Finite lemmas used in Theorems 1, 2, A, B | [proved] by hand; re-checked exhaustively in exact arithmetic (`code_A/check_finite_lemmas.py`) |
| The recursive colourings of Theorems 1, 2, 4, A, B are proper | [proved]; re-checked on large finite sets of edges (`check_F2.py`, `check_AB.py`) |
| Loopless finite Schreier graphs, SAT solver: 54 random ones for Theorem 1 (16–120 points) are all not 3-colourable; 21 random ones for S_{3,K}, K = 4, 5 (40–160 points) have chromatic number exactly K; the balls of radius ≤ 3 in Theorem 1 are 3-colourable | [numerical], agrees with Theorems 1, 2 and Proposition 7 |
| Every non-amenable group has a finite S with χ_inv > χ | not claimed, open |
| Novelty | "new as far as we can tell", Section 11 |

## 3. Setting and lemmas

Γ is a group and S ⊂ Γ∖{1} is symmetric, S = S^{-1}; S is finite unless said otherwise. [K] is a set of K colours. Γ acts on [K]^Γ by (γ·f)(g) = f(γ^{-1}g), and
this action preserves the closed set Col_K(Γ,S) of proper K-colourings of Cay(Γ,S). An *invariant random proper K-colouring* is a Γ-invariant Borel
probability measure on Col_K(Γ,S); we speak of the random function f. Invariance gives P(f(γg) = f(γg')) = P(f(g) = f(g')). Clearly χ ≤ χ_inv, and an
invariant random proper colouring with K' < K colours is also one with K colours.

**Lemma 1 (general facts).**
(F1) If S (finite or infinite) generates Γ and χ(Γ,S) = 2, then χ_inv(Γ,S) = 2.
(F2) Let Λ ≤ Γ and S ⊂ Λ (S finite or infinite). Then χ(Γ,S) = χ(Λ,S) and χ_inv(Γ,S) = χ_inv(Λ,S). If S ⊂ S' ⊂ Γ∖{1} with S' symmetric, then
χ(Γ,S') ≥ χ(Λ,S) and χ_inv(Γ,S') ≥ χ_inv(Λ,S).
(F3) Let Θ : Γ → Q be a homomorphism with 1 ∉ Θ(S). Then χ(Γ,S) ≤ χ(Q,Θ(S)) and χ_inv(Γ,S) ≤ χ_inv(Q,Θ(S)). If Q is finite, then χ_inv(Q,T) = χ(Q,T) for
every T.
(F4) χ(Γ,S_1 ∪ S_2) ≤ χ(Γ,S_1)·χ(Γ,S_2) and χ_inv(Γ,S_1 ∪ S_2) ≤ χ_inv(Γ,S_1)·χ_inv(Γ,S_2).
(F5) If Γ is amenable and χ(Γ,S) < ∞, then χ_inv(Γ,S) = χ(Γ,S).
(F6) If S = S_1 ∪ … ∪ S_r with symmetric S_i such that all groups ⟨S_i⟩ are amenable, then χ_inv(Γ,S) ≤ Π_i χ(Γ,S_i) ≤ χ(Γ,S)^r. In particular
χ_inv(Γ,S) ≤ 3^{|S|} < ∞ for finite S.

*Proof.* (F1) The graph is connected, so it has exactly two proper colourings with the colours 1, 2. Left multiplications permute this two-element set, and the
uniform measure on it is invariant.
(F2) No edge joins different left cosets of Λ, and λ ↦ tλ is an isomorphism of Cay(Λ,S) onto the graph on tΛ. This gives χ(Γ,S) = χ(Λ,S). Restricting to Λ
gives all inequalities "≥" (the restriction of a Γ-invariant law to Λ is Λ-invariant). For χ_inv(Γ,S) ≤ χ_inv(Λ,S) write Γ = ⊔_{t∈T} tΛ, let (f_t)_{t∈T} be
independent copies of an invariant random proper colouring of Cay(Λ,S) and put f(tλ) = f_t(λ). For γ ∈ Γ there are a permutation σ of T and λ_t ∈ Λ with
γ^{-1}t = σ(t)λ_t, so f(γ^{-1}tλ) = f_{σ(t)}(λ_tλ). The functions f_{σ(t)}(λ_t ·), t ∈ T, are independent and each has the law of the original colouring of
Cay(Λ,S). So f is invariant, and it is proper.
(F3) If c is a proper colouring of Cay(Q,Θ(S)), then c∘Θ is a proper colouring of Cay(Γ,S), because Θ(gs) = Θ(g)Θ(s) with Θ(s) ∈ Θ(S). If c is random and
invariant, then so is c∘Θ, since (c∘Θ)(γ^{-1}g) = c(Θ(γ)^{-1}Θ(g)). If Q is finite, c a proper colouring of Cay(Q,T) and U uniform on Q, then f(q) = c(Uq) is
proper, and f(q_0^{-1}q) = c(Uq_0^{-1}q) has the same law, because Uq_0^{-1} is uniform.
(F4) Take the pair (f_1,f_2), with f_1, f_2 independent in the random case.
(F5) Col_χ(Γ,S) is a non-empty compact metrizable space on which the countable amenable group ⟨S⟩ acts by homeomorphisms; apply this to ⟨S⟩ instead of Γ and
use (F2). (An action of a countable amenable group by homeomorphisms of a non-empty compact metrizable space has an invariant probability measure.)
(F6) By (F4), (F2), (F5): χ_inv(Γ,S) ≤ Π χ_inv(Γ,S_i) = Π χ_inv(⟨S_i⟩,S_i) = Π χ(⟨S_i⟩,S_i) = Π χ(Γ,S_i), and χ(Γ,S_i) ≤ χ(Γ,S). For the last statement take
S_i = {s,s^{-1}}: Cay(⟨s⟩,{s^{±1}}) is a two-way infinite path, a cycle or an edge, so its chromatic number is at most 3. ∎

**Lines in F_2.** Let F_2 be free on a, b. An *a-line* is a left coset g⟨a⟩, a *b-line* a left coset g⟨b⟩. Let N be the set of elements of F_2 whose reduced word
is empty or ends with a or a^{-1}.

**Lemma 2.** (i) Every b-line contains exactly one element of N. (ii) Every a-line L contains exactly one element g_L whose reduced word is empty or ends with
b or b^{-1}. Let ℓ(L) be the number of b-syllables (maximal powers of b) in g_L. (iii) Every a-line L ≠ ⟨a⟩ can be written in exactly one way as L = ub^i⟨a⟩ with
u ∈ N and i ∈ Z∖{0}, and then ℓ(u⟨a⟩) = ℓ(L) − 1.

*Proof.* (i) A given element is wb^j with w ∈ N, reduced as written. Its b-line is {wb^i : i ∈ Z}; each word wb^i is reduced as written, so wb^i ∈ N only for
i = 0. (ii) is the same with a and b exchanged. (iii) If L ≠ ⟨a⟩, then g_L ≠ 1, so g_L = ub^i with i ≠ 0 and u ∈ N, and u, i are determined by the reduced word.
Conversely, if L = ub^i⟨a⟩ with u ∈ N, i ≠ 0, then ub^i is reduced as written and ends with b^{±1}, so it is g_L. Deleting the last a-syllable of u (if u ≠ 1)
gives the element g_{u⟨a⟩}, which has as many b-syllables as u, that is one fewer than ub^i. ∎

**Lemma 3 (extension along the tree of lines).** Let k ≥ 2, let A_0 ⊂ Z∖{0} be symmetric and let P ⊂ Z be such that

(E) every function P → [k] extends to a proper k-colouring of Cay(Z,A_0).

For every i ∈ Z∖{0} let R_i : [k]^P → [k]^P be an arbitrary map. Then there is a function f : F_2 → [k] with
 (1) f(g) ≠ f(ga^n) for all g ∈ F_2 and n ∈ A_0;
 (2) (f(ub^i a^p))_{p∈P} = R_i((f(ua^p))_{p∈P}) for all u ∈ N and i ∈ Z∖{0}.

*Proof.* Every element lies in exactly one a-line. We define f on the a-lines L by induction on ℓ(L). The only a-line with ℓ(L) = 0 is ⟨a⟩; there put
f(a^n) = c(n) with a proper k-colouring c of Cay(Z,A_0). Let ℓ(L) ≥ 1 and write L = ub^i⟨a⟩ as in Lemma 2(iii); then f is already defined on u⟨a⟩. Extend
φ = R_i((f(ua^p))_{p∈P}) by (E) to a proper k-colouring c of Cay(Z,A_0) and put f(ub^ia^n) = c(n). Since (u,i) is determined by L, f is well defined, and (1),
(2) hold. ∎

Two cases of (E):
(E1) *k ≥ 3, A_0 = {±1}, and any two elements of P differ by at least 2.* Between two consecutive elements p < q of P colour p+1, …, q−1 one after the other; each
point has to avoid the colour of its left neighbour, and the last one, q−1, also that of q. So at most two colours are forbidden and k ≥ 3 suffices. To the
right of max P and to the left of min P (if these exist) proceed one point at a time.
(E2) *k = 3, A_0 = {±1,±3}, P = {0,2}.* Given α at 0 and β at 2, choose γ ∉ {α,β} and put c(n) = γ for n odd, c(n) = α for n ≡ 0 (mod 4), c(n) = β for
n ≡ 2 (mod 4). Every edge joins an even and an odd integer, so c is proper.

**Lemma 4 (pair rule).** Let k ≥ 3 and (α,β) ∈ [k]². Put (l_0,r_0) = (α,β). For i ≠ 0 put (l_i,r_i) = (α,β) if α ≠ β, and (l_i,r_i) = (λ,μ) if α = β, where
λ < μ are the two smallest colours different from α. Then l_i ≠ r_{i'} for all integers i ≠ i'.

*Proof.* If α ≠ β, then l_i = α ≠ β = r_{i'}. If α = β, then l_i ∈ {α,λ} and r_{i'} ∈ {α,μ}, so l_i = r_{i'} is possible only if both are α, that is
i = 0 = i'. ∎

**Lemma 5 (counting).** Let l_v, r_v ∈ [K] for 0 ≤ v ≤ m and I = {v : l_v = r_v}.
(a) If l_v ≠ r_w for all v < w, then |I| ≤ K.
(b) If l_v ≠ r_w for all v ≠ w and m+1 > K, then |I| ≤ K − 2.
(c) Let f be an invariant random proper K-colouring of Cay(Γ,S), let h, g_0, …, g_m ∈ Γ and p = P(f(1) = f(h)). If g_v^{-1}g_wh ∈ S for all v < w, then
(m+1)p ≤ K. If g_v^{-1}g_wh ∈ S for all v ≠ w and m+1 > K, then (m+1)p ≤ K − 2.

*Proof.* (a) If v < w are in I and l_v = l_w, then l_v = l_w = r_w, which is excluded. So v ↦ l_v is injective on I. (b) By (a) |I| ≤ K < m+1, so there is
w ∉ I. For v ∈ I we have l_w ≠ r_v = l_v and r_w ≠ l_v. So the two different colours l_w, r_w do not belong to {l_v : v ∈ I}, a set with |I| elements. Hence
|I| + 2 ≤ K. (c) Put l_v = f(g_v), r_v = f(g_vh). If g_v^{-1}g_wh ∈ S, then g_v ~ g_wh and l_v ≠ r_w. So (a) or (b) applies to every realisation, and
E|I| = Σ_v P(f(g_v) = f(g_vh)) = (m+1)p by invariance. ∎

**Lemma 6.** If G and H are infinite finitely generated groups, then G × H is one-ended.

*Proof.* Use the generating set (S_G × 1) ∪ (1 × S_H). Every finite set of vertices lies in some B_G × B_H with B_G ⊂ G, B_H ⊂ H finite; we show that the
complement of B_G × B_H is connected. Let (g,h) be in the complement. If g ∉ B_G, then {g} × H avoids B_G × B_H, so (g,h) is connected in the complement to
(g,h') with some h' ∉ B_H. If h ∉ B_H, it is connected to some (g',h) with g' ∉ B_G. So every point is connected to a point (g_1,h_1) with g_1 ∉ B_G and
h_1 ∉ B_H, and two such points (g_1,h_1), (g_2,h_2) are connected through (g_1,h_2) along {g_1} × H and G × {h_2}. ∎

## 4. Theorem 1: sixteen generators of F_2

**Theorem 1.** Let S_0 = {a^{±1}, a^{±3}} ∪ {(b^j a²)^{±1} : j ∈ {±1,±2,±3}}. Then S_0 generates F_2, χ(F_2,S_0) = 3 and χ_inv(F_2,S_0) = 4.

*Proof.* S_0 generates F_2: it contains a and ba².

*χ_inv ≥ 4.* Let f be an invariant random proper 3-colouring and q = P(f(1) = f(a²)). The points 1, a, a², a³ form a 4-cycle (1 ~ a ~ a² ~ a³ by a, and 1 ~ a³ by
a³). If f(1) ≠ f(a²), then f(a) and f(a³) are both equal to the third colour. So in every realisation f(1) = f(a²) or f(a) = f(a³). Both events have probability q
by invariance, so 2q ≥ 1. On the other hand apply Lemma 5(c) with K = 3, m = 3, h = a² and g_v = b^v (0 ≤ v ≤ 3): for v ≠ w, g_v^{-1}g_wh = b^{w−v}a² ∈ S_0. So
4q ≤ 1, a contradiction.

*χ = 3.* Apply Lemma 3 with k = 3, A_0 = {±1,±3}, P = {0,2} (case (E2)) and R_i(α,β) = (l_i,r_i) from Lemma 4. By (1) the edges given by a^{±1}, a^{±3} are
bichromatic. Let g ∈ F_2 and 1 ≤ |j| ≤ 3. Write g = ub^i with u ∈ N, i ∈ Z (Lemma 2(i)) and let (α,β) = (f(u), f(ua²)). By (2), and trivially for the index 0,
f(g) = f(ub^i) = l_i and f(gb^ja²) = f(ub^{i+j}a²) = r_{i+j}. These colours are different by Lemma 4. So χ ≤ 3. If χ were at most 2, then χ_inv ≤ 2 by (F1).

*χ_inv ≤ 4.* The homomorphism π : F_2 → Z/4 with π(a) = 1, π(b) = 0 maps S_0 into {±1,±3,±2}, which does not contain 0. By (F3) χ_inv ≤ χ(Z/4,{1,2,3}) = 4. ∎

## 5. Theorem 2: all pairs 3 ≤ k ≤ K on F_2

For integers 3 ≤ k ≤ K put m = K³ and

  s_{δ,j} = a^{−δ²} b^{Kj} a^{δ²+δ} (2 ≤ δ ≤ K−1, 1 ≤ j ≤ m),
  S_{k,K} = {a^{±1}} ∪ {b^{±j} : 1 ≤ j ≤ k−1} ∪ {s_{δ,j}^{±1} : 2 ≤ δ ≤ K−1, 1 ≤ j ≤ m}.

**Theorem 2.** S_{k,K} is a finite symmetric generating set of F_2 with 1 ∉ S_{k,K}, and χ(F_2,S_{k,K}) = k, χ_inv(F_2,S_{k,K}) = K. The set of all pairs
(χ(F_2,S), χ_inv(F_2,S)), where S ∌ 1 runs over the finite symmetric generating sets, is {(2,2)} ∪ {(k,K) : 3 ≤ k ≤ K}.

*Proof.* S_{k,K} contains a and b, and all listed words are reduced and non-empty.

*χ_inv ≥ K.* Suppose that f is an invariant random proper (K−1)-colouring and let p_δ = P(f(1) = f(a^δ)) for δ ≥ 1. Then p_1 = 0, because a ∈ S_{k,K}. Let
2 ≤ δ ≤ K−1 and g_v = a^{−δ²}b^{Kv}a^{δ²} for 0 ≤ v ≤ m. For v < w

  g_v^{-1} g_w a^δ = a^{−δ²} b^{K(w−v)} a^{δ²} a^δ = s_{δ,w−v} ∈ S_{k,K}.

By Lemma 5(c), with h = a^δ and K−1 colours, p_δ ≤ (K−1)/(m+1). In every realisation two of the K points 1, a, …, a^{K−1} have the same colour. So by invariance

  1 ≤ Σ_{0≤q<r≤K−1} P(f(a^q) = f(a^r)) = Σ_{δ=1}^{K−1} (K−δ)p_δ ≤ (K(K−1)/2)·(K−1)/(m+1) < K³/(K³+1) < 1,

a contradiction.

*χ_inv ≤ K.* Let π : F_2 → Z/K be the homomorphism with π(a) = π(b) = 1. Then π(a) = 1 ≠ 0, π(b^j) = j ≠ 0 for 1 ≤ j ≤ k−1 ≤ K−1, and
π(s_{δ,j}) = −δ² + Kj + δ² + δ ≡ δ ≠ 0 for 2 ≤ δ ≤ K−1. By (F3) χ_inv ≤ χ(Z/K,π(S_{k,K})) ≤ K.

*χ ≥ k.* The k vertices 1, b, …, b^{k−1} are pairwise adjacent.

*χ ≤ k.* Use the colours Z/k = {0,…,k−1}. Let P = {0} ∪ {δ², δ²+δ : 2 ≤ δ ≤ K−1}. In increasing order P is 0 < 4 < 6 < 9 < 12 < 16 < 20 < …: the gaps are 4, then
δ ≥ 2 between δ² and δ²+δ, and δ+1 ≥ 3 between δ²+δ and (δ+1)². So (E1) holds with A_0 = {±1}. For i ≠ 0 and φ : P → Z/k let R_i(φ)(0) = φ(0) + i, and let
(R_i(φ)(δ²), R_i(φ)(δ²+δ)) = (l_i,r_i) be given by Lemma 4 with (α,β) = (φ(δ²), φ(δ²+δ)). Let f be the function of Lemma 3. All edges are bichromatic:
 • g ~ ga: this is (1).
 • g ~ gb^j, 1 ≤ j ≤ k−1: write g = ub^i, u ∈ N, i ∈ Z. By (2) f(ub^i) = f(u) + i for all i ∈ Z. So f(gb^j) − f(g) = j ≠ 0 in Z/k.
 • g ~ gs_{δ,j}: write ga^{−δ²} = ub^i with u ∈ N, i ∈ Z. Then g = ub^ia^{δ²} and gs_{δ,j} = ub^{i+Kj}a^{δ²+δ}. Let (l_i,r_i), i ∈ Z, be given by Lemma 4 with
 (α,β) = (f(ua^{δ²}), f(ua^{δ²+δ})). By (2), and trivially for the index 0, f(g) = l_i and f(gs_{δ,j}) = r_{i+Kj}. Since Kj ≠ 0, these are different by Lemma 4.

*The set of pairs.* {a^{±1},b^{±1}} gives a tree, hence (2,2) by (F1). Conversely, for every S as in the statement χ ≥ 2; χ = 2 gives χ_inv = 2 by (F1); and
χ ≤ χ_inv < ∞ by (F6). ∎

*Remarks.* (0) A law that is invariant under all automorphisms of the Cayley graph is Γ-invariant, so the lower bounds also hold for automorphism-invariant colourings. Aldous and Lyons [AL, Question 10.5] ask, for a quasi-transitive infinite graph G and a number c ≥ χ(G), whether there is an Aut(G)-invariant random proper c-colouring. Theorem 2 with (k,K) = (3,c+1) shows that for every c ≥ 3 the answer is negative for some Cayley graph of F_2 with χ = 3. (i) If only k = 3 is wanted, one can omit the b^{±j} and replace b^{Kj} by b^j; then π(a) = 1, π(b) = 0 gives χ_inv ≤ K. (ii) By (F6) the set S_{3,K} is
not a union of fewer than log_3 K symmetric sets that generate amenable subgroups. (iii) The value m = K³ is not optimised.

## 6. Theorem 3: other groups

**Theorem 3.** (a) Let Γ be a finitely generated group with a surjective homomorphism Θ : Γ → F_2. Then the set of pairs (χ(Γ,S), χ_inv(Γ,S)), S ∌ 1 a finite
symmetric generating set of Γ, is {(2,2)} ∪ {(k,K) : 3 ≤ k ≤ K}.
(b) Let Γ be a finitely generated group that contains a non-abelian free subgroup and let U ∌ 1 be a finite symmetric generating set of Γ. For every K ≥ 3 there is a
finite symmetric set S ⊃ U, 1 ∉ S, with χ(Γ,S) ≤ 3χ(Γ,U) ≤ 3(|U|+1) and χ_inv(Γ,S) ≥ K. In particular, for K > 3χ(Γ,U) the graph Cay(Γ,S) has no invariant random
proper χ-colouring.
(c) Let Γ be a finitely generated group that is amenable or contains a non-abelian free subgroup. Then Γ is amenable if and only if χ_inv(Γ,S) = χ(Γ,S) for every
finite symmetric generating set S ∌ 1.

*Proof.* (a) Choose α, β ∈ Γ with Θ(α) = a, Θ(β) = b and let F' = ⟨α,β⟩. Θ maps F' isomorphically onto F_2, because a non-empty reduced word in α, β has a
non-trivial image. Let M = ker Θ; then Γ = F'M. Let Γ be generated by u_1, …, u_r and write u_i = w_in_i with w_i ∈ F', n_i ∈ M. Let S' ⊂ F' be the copy of
S_{k,K} and S = S' ∪ {(αn_i)^{±1} : 1 ≤ i ≤ r}. Since ⟨S'⟩ = F' ∋ α, S generates all n_i and all u_i. Moreover Θ(S) = S_{k,K} ∌ 1. By (F3) and Theorem 2
χ(Γ,S) ≤ k and χ_inv(Γ,S) ≤ K, and by (F2), applied to S' ⊂ F', χ(Γ,S) ≥ k and χ_inv(Γ,S) ≥ K. The pair (2,2) is given by {α^{±1},β^{±1},(αn_i)^{±1}}: the
homomorphism Γ → Z/2 obtained from Θ and a, b ↦ 1 maps it to {1}, so the graph is bipartite. No other pairs occur, by (F1) and (F6), as in Theorem 2.
(b) Let F' ≤ Γ be free of rank 2, S' ⊂ F' the copy of S_{3,K} and S = S' ∪ U. By (F2) and Theorem 2 χ(Γ,S') = 3 and χ_inv(Γ,S) ≥ K. By (F4)
χ(Γ,S) ≤ 3χ(Γ,U), and χ(Γ,U) ≤ |U|+1 by greedy colouring along an enumeration of Γ.
(c) follows from (F5) and (b). ∎

*Examples.* (a) applies to F_d (d ≥ 2); to F_2 × H for every finitely generated H; to every right-angled Artin group with two non-adjacent vertices v, w in its
defining graph (send all other generators to 1); to the group ⟨x_1,y_1,…,x_g,y_g | Π[x_i,y_i]⟩ of the closed orientable surface of genus g ≥ 2 (send x_1 to a, x_2 to
b and all other generators to 1). The group F_2 × Z is torsion-free, residually finite (a product of two residually finite groups) and one-ended (Lemma 6). (c)
applies to all finitely generated linear groups over a field: by the Tits alternative such a group is virtually solvable or contains a non-abelian free subgroup
(J. Tits, J. Algebra 20 (1972), 250–270).

## 7. Theorem 4: an infinite generating set, and recurrence

Let S_∞ = {a^{±1}} ∪ {t_{δ,j}^{±1} : δ ≥ 2, j ≥ 1} with t_{δ,j} = a^{−δ²} b^j a^{δ²+δ}.

**Theorem 4.** (a) Let F_2 act by measure preserving transformations on a probability space (X,μ) and let A ⊂ X be measurable with μ(A) > 0. Then μ(A ∩ sA) > 0 for
some s ∈ S_∞.
(b) Cay(F_2,S_∞) has no invariant random proper colouring with countably many colours.
(c) χ(F_2,S_∞) = 3.

*Proof.* (a) Suppose that μ(A ∩ sA) = 0 for all s ∈ S_∞. *Claim: μ(A ∩ a^δA) = 0 for all δ ≥ 1.* For δ = 1 this is the assumption for s = a. Let δ ≥ 2,
B = A ∩ a^δA and g_v = a^{−δ²}b^va^{δ²} for v ≥ 0. For v < w we have g_v^{-1}g_wa^δ = t_{δ,w−v}, so

  g_vB ∩ g_wB ⊂ g_vA ∩ g_wa^δA = g_v(A ∩ t_{δ,w−v}A)

is a null set. So the sets g_vB, v = 0, 1, 2, …, are pairwise disjoint up to null sets. They all have measure μ(B), and μ(X) = 1; hence μ(B) = 0. This is the claim.
By the claim the sets a^nA, n = 0, 1, 2, …, are pairwise disjoint up to null sets, since μ(a^nA ∩ a^{n'}A) = μ(A ∩ a^{n'−n}A) for n < n'. They all have measure μ(A),
so μ(A) = 0.
(b) Let f : F_2 → C, C countable, be an invariant random proper colouring and ν its law on C^{F_2}, on which F_2 acts by (γ·f)(g) = f(γ^{-1}g). For κ ∈ C let
A_κ = {f : f(1) = κ}. Then sA_κ = {f : f(s) = κ} and ν(A_κ ∩ sA_κ) = P(f(1) = f(s) = κ) = 0 for s ∈ S_∞. By (a) ν(A_κ) = 0 for every κ ∈ C, but Σ_κ ν(A_κ) = 1.
(c) Repeat the proof of "χ ≤ k" in Theorem 2 with k = 3 and P = {δ², δ²+δ : δ ≥ 2} (consecutive elements differ by at least 2, so (E1) holds) and with R_i given by
Lemma 4 on every pair {δ²,δ²+δ}. For g = ub^ia^{δ²}, u ∈ N, we get f(g) = l_i, f(gt_{δ,j}) = r_{i+j} with j ≠ 0. So χ ≤ 3. S_∞ generates F_2, since it contains a and
a^{−4}ba^6. If χ were at most 2, then (F1) would give an invariant random proper 2-colouring, in contradiction to (b). ∎

**Recurrence.** Let Γ be a countable group. R ⊂ Γ∖{1} is a *set of measurable recurrence* if for every measure preserving action of Γ on a probability space and every
A with μ(A) > 0 there is γ ∈ R with μ(A ∩ γA) > 0. It is a *set of topological recurrence* if for every minimal action of Γ by homeomorphisms of a compact metric space X
and every non-empty open U ⊂ X there is γ ∈ R with U ∩ γU ≠ ∅ [Be1, Definition 5.3; Be2, Definition 11.4; BM, Definition 1.1]. We call a symmetric R a *set of chromatic
recurrence* if in every finite colouring of Γ there are g ∈ Γ, γ ∈ R such that g and gγ have the same colour, that is, if χ(Γ,R) = ∞. (In [BM, Definition 1.2 and Theorem 2.5] the
condition is that h and γh have the same colour for some h ∈ Γ, γ ∈ R; for symmetric R this is the same, by passing from a colouring c(h) to c(h^{-1}).) Bergelson and McCutcheon
asked [BM, Question 4.3 C]: *does there exist an example of a countable semigroup S and a set R ⊂ S which is a set of measurable recurrence but is not a set of chromatic recurrence?*
They guessed that the answer is yes, and wrote (pp. 3–4 of the preprint) that they had not found any such set. In left amenable semigroups there is none [BM, Theorem 2.6(d)]. Bergelson conjectured
[Be1, p. 55; Be2, Conjecture 11.5]: *a countable group is amenable if and only if every set of measurable recurrence is a set of topological recurrence.* The implication from left to
right is known [Be1, Exercise 20; BM, Theorem 2.6(d)].

**Corollary 4′.** Let Γ be a countable group that contains a non-abelian free subgroup. Then Γ contains a symmetric set S of measurable recurrence with χ(Γ,S) = 3. So S
is not a set of chromatic recurrence, which answers Question 4.3 C of [BM], and it is not a set of topological recurrence either. In particular Bergelson's conjecture holds for
every countable group that is amenable or contains a non-abelian free subgroup.

*Proof.* Let F' ≤ Γ be free of rank 2 and S ⊂ F' the copy of S_∞. Restricting actions of Γ to F' we see from Theorem 4(a) that S is a set of measurable recurrence for Γ.
By (F2) and Theorem 4(c) χ(Γ,S) = 3. Let X = Col_3(Γ,S) ⊂ {1,2,3}^Γ, a non-empty compact metrizable space on which Γ acts by homeomorphisms, and let Y ⊂ X be a minimal
non-empty closed invariant set (Zorn). The action on Y is minimal. The open sets U_i = {f ∈ Y : f(1) = i}, i = 1, 2, 3, cover Y; let U = U_i be non-empty. If s ∈ S and
f ∈ U ∩ sU, then f = s·f' with f' ∈ U, so f(s) = f'(1) = i = f(1), which is impossible since 1 ~ s. So U ∩ sU = ∅ for all s ∈ S. ∎

*Caveat (what is easy and what was known).* The proof shows that topological recurrence implies chromatic recurrence; this is [BM, Theorem 2.6(a)]. For non-commutative groups the
converse fails, and the last sentence of Corollary 4′ alone has a much simpler proof. For Γ = F_2 it is Theorem 2.6(c) of [BM], with the set R = {a^k : k ≥ 1}. For general Γ one can argue as
follows. Let R = {b^{±j} : j ≥ 1} ⊂ F' = ⟨a,b⟩ ≤ Γ. R is a set of measurable recurrence by Poincaré's recurrence theorem.
F' acts minimally on its boundary ∂F' (the infinite reduced words), and the cylinder [a] of the words that start with a satisfies b^j[a] ∩ [a] = ∅ for j ≠ 0. The space
Z = {φ : Γ → ∂F' : φ(λg) = λφ(g) for λ ∈ F', g ∈ Γ} is non-empty, compact and metrizable, and Γ acts on it by (γφ)(g) = φ(gγ). Let Y ⊂ Z be a minimal closed invariant
set. The map φ ↦ φ(1) is F'-equivariant on Y, so its image is closed and F'-invariant, hence all of ∂F'. So U = {φ ∈ Y : φ(1) ∈ [a]} is open and non-empty, and
U ∩ b^jU = ∅ for j ≠ 0, because (b^jψ)(1) = ψ(b^j) = b^jψ(1). So R is not a set of topological recurrence. But R *is* a set of chromatic recurrence: two of the elements
1, b, b², … have the same colour. The content of Theorem 4 is therefore the chromatic statement, that is, the answer to Question 4.3 C of [BM]. (For abelian groups the two notions of
recurrence coincide [BM, Theorem 2.6(b)]. [KS, Proposition 4.14] states this for all semigroups, but the example shows that it fails for F_2.) Neither statement is settled here for
non-amenable groups without non-abelian free subgroups.

**Proposition 9 (recurrence and the Lyons–Schramm question).** Let Γ be a countable group and S ⊂ Γ∖{1} a symmetric set of measurable recurrence with r = χ(Γ,S) < ∞. Let
S_1 ⊂ S_2 ⊂ … be finite symmetric sets with union S. Then χ(Γ,S_n) ≤ r for all n and χ_inv(Γ,S_n) → ∞.

*Proof.* The first statement is clear, and χ_inv(Γ,S_n) is non-decreasing. If it were bounded by K, choose invariant laws ν_n on Col_K(Γ,S_n) and let ν be a weak-* limit
point in the space of probability measures on [K]^Γ. ν is invariant, and for s ∈ S the set {f : f(1) = f(s)} is open and closed and ν_n-null for large n, so it is ν-null.
Some colour κ has ν(f(1) = κ) > 0; the set A = {f : f(1) = κ} satisfies ν(A ∩ sA) = ν(f(1) = f(s) = κ) = 0 for all s ∈ S, which contradicts measurable recurrence. ∎

So if a non-amenable group Γ has a symmetric set of measurable recurrence that is not a set of chromatic recurrence, then it has finite sets with bounded χ and unbounded χ_inv.

## 8. Theorem 5: periodic colourings; Theorem 6: all non-amenable groups

A colouring of a locally finite graph G is called *periodic* if the group of automorphisms of G that preserve it has finitely many orbits on V(G). Problem 4.9 of
[AEGHKM] (numbering of arXiv version 3) asks: *is there a function f such that every locally finite graph G with a periodic proper vertex-colouring has a periodic proper vertex-colouring with f(χ(G))
colours?*

**Theorem 5.** For every K ≥ 3 there is a connected locally finite graph G with χ(G) = 3 that has a periodic proper colouring, such that every periodic proper colouring
of G uses at least K colours. So the answer to the problem is negative: already f(3) cannot be defined.

*Proof.* Let Γ = F_2, S = S_{3,K} and choose s_1, …, s_d such that S is the disjoint union of {s_1,…,s_d} and {s_1^{-1},…,s_d^{-1}} (F_2 has no elements of order 2). Here
d ≥ 3, since a, b, b² ∈ S.

*Construction.* Start with Cay(Γ,S), a 2d-regular graph. For every g ∈ Γ and 1 ≤ i ≤ d add a path g = x_0, x_1, …, x_{i+1}, x_{i+2} = gs_i with i+1 ≥ 2 new inner vertices
x_1, …, x_{i+1}, and one more new vertex y joined only to x_1. Let G be the resulting graph and C(g,i) = {x_1,…,x_{i+1},y}. Γ acts on G by left multiplication, γ mapping
C(g,i) to C(γg,i) in the obvious way. The old vertices have degree 2d + 2d = 4d ≥ 12, the new ones have degree at most 3.

*Aut(G) = Γ.* Let θ ∈ Aut(G). By degrees θ preserves the set Γ of old vertices, so it permutes the connected components of G∖Γ, which are the sets C(g,i). C(g,i) has i+2
vertices, so θ preserves i. The only vertex of degree 3 in C(g,i) is x_1; it is adjacent to g and not to gs_i (since i+1 ≥ 2). So if θ maps C(g,i) to C(g',i), then
θ(g) = g' and θ(gs_i) = g's_i = θ(g)s_i. This holds for all g and i; since the s_i generate Γ, θ(g) = θ(1)g for all g ∈ Γ. After composing with a left multiplication we may
assume that θ fixes all old vertices. Then θ maps every C(g,i) to itself, and it fixes x_1, then y (the only neighbour of x_1 of degree 1) and the rest of the path. So θ is
the identity.

*χ(G) = 3.* G contains Cay(Γ,S), so χ(G) ≥ 3. A proper 3-colouring of Cay(Γ,S) extends to G: colour x_1, x_2, …, x_{i+1} in this order; each has to avoid one colour, the last
one two colours; then colour y.

*G has a periodic proper colouring.* Let π : Γ → Z/K be a homomorphism with 0 ∉ π(S) (proof of Theorem 2) and Λ = ker π, a normal subgroup of finite index. Λ has finitely many
orbits on V(G). Give every orbit its own colour. This is proper: if g and gs, s ∈ S, were in one orbit, then gs = λg with λ ∈ Λ, so s = g^{-1}λg ∈ Λ and π(s) = 0. An old and a
new vertex are never in one orbit. Two adjacent new vertices lie in the same C(g,i), and λC(g,i) = C(λg,i) = C(g,i) only for λ = 1. The colouring is preserved by Λ, so it is
periodic.

*Lower bound.* Let c be a periodic proper colouring of G with r colours and H = {θ ∈ Aut(G) : c∘θ = c} ≤ Aut(G) = Γ. H has finitely many orbits on V(G), so finitely many on Γ;
so H has finite index in Γ. For h ∈ H, g ∈ Γ we have c(hg) = c(g). Let U be a uniformly random element of the finite set H\Γ of cosets Hu and f(g) = c(Ug), which is well
defined. f is a random proper colouring of Cay(Γ,S) with r colours, because c(ug) ≠ c(ugs), and f(γ^{-1}g) = c(Uγ^{-1}g) has the same law as f, because Uγ^{-1} is again uniform.
So r ≥ χ_inv(Γ,S) = K. ∎

**Theorem 6.** Let Γ be a finitely generated non-amenable group. There are a connected locally finite graph G with χ(G) = 3 and an action of Γ on G by automorphisms, free on V(G) and with finitely
many orbits on V(G), such that no probability measure on the space of proper 3-colourings of G is Γ-invariant. (For amenable Γ there is always an invariant probability measure on the proper
χ(G)-colourings, by the argument of (F5).)

*Proof.* *Step 1.* By Følner's criterion there are a finite set K ∋ 1 and ε > 0 with |ΩK| ≥ (1+ε)|Ω| for all finite Ω ⊂ Γ. For T = K^n (products of n elements of K) with (1+ε)^n ≥ 2 we get |ΩT| ≥ 2|Ω|. By Hall's marriage theorem
(for infinite bipartite graphs with finite degrees) there is an injective map ι : Γ × {1,2} → Γ with ι(g,i) ∈ gT: a finite subset of Γ × {1,2} with projection Ω has at most 2|Ω| ≤ |ΩT| elements. Let
J = {1,2} × T, and for (i,τ) ∈ J, g ∈ Γ let X_{i,τ}(g) be the truth value of "ι(g,i) = gτ". Then
 (A) for all g and i at least one of X_{i,τ}(g), τ ∈ T, is true;
 (B) for every z ∈ Γ at most one of X_{i,τ}(zτ^{-1}), (i,τ) ∈ J, is true,
because X_{i,τ}(zτ^{-1}) means ι(zτ^{-1},i) = z, and different (i,τ) give different points (zτ^{-1},i).

*Step 2.* There is no Γ-invariant random family of truth values X_{i,τ}(g) that satisfies (A) and (B) almost surely. Otherwise p_{i,τ} = P(X_{i,τ}(g)) does not depend on g; (A) gives Σ_J p_{i,τ} ≥ 2, and (B)
with z = 1 gives Σ_J p_{i,τ} = Σ_J P(X_{i,τ}(τ^{-1})) ≤ 1.

*Step 3 (encoding by 3-colourings).* Let S_Γ be a finite symmetric generating set of Γ. G has the following vertices and edges, for all g ∈ Γ.
 – Vertices t(g), f(g), b(g), pairwise adjacent; for s ∈ S_Γ and two different letters u, v ∈ {t,f,b} an edge u(g) ~ v(gs).
 – For (i,τ) ∈ J vertices x_{i,τ}(g), x̄_{i,τ}(g), adjacent to each other and to b(g).
 – For every *clause*, a list y_1,…,y_n (n ≥ 2) of vertices x or x̄ with a base point g, new vertices p_j, q_j, r_j (1 ≤ j ≤ n−1), pairwise adjacent for each j, all r_j adjacent to b(g), r_{n−1} also adjacent to
 f(g); p_1 ~ y_1, q_1 ~ y_2, and p_j ~ r_{j−1}, q_j ~ y_{j+1} for 2 ≤ j ≤ n−1.
 – Clauses: (A_{g,i}) the list x_{i,τ}(g), τ ∈ T, with base point g; (B_{z,(i,τ),(i',τ')}) for z ∈ Γ and every two-element subset {(i,τ),(i',τ')} of J the list x̄_{i,τ}(zτ^{-1}), x̄_{i',τ'}(zτ'^{-1}) with base point z.
(|T| ≥ 2, since |ΩT| ≥ 2|Ω|.) Γ acts by left multiplication of g and of the base points. The action is free on vertices with finitely many orbits, and G is locally finite and connected.

Let c be a proper 3-colouring of G. The vertex u(gs) avoids the colours of the two vertices v(g), v ≠ u, so c(u(gs)) = c(u(g)) for u ∈ {t,f,b}. As S_Γ generates Γ, there are three different colours T, F, B with c(t(g)) = T,
c(f(g)) = F, c(b(g)) = B for all g. So x_{i,τ}(g), x̄_{i,τ}(g) have the colours T, F in some order. Consider a triangle p, q, r with p ~ y, q ~ y', r ~ b(g), where y, y' have colours in {T,F}. If both have the colour F, then p, q have the
colours T, B in some order and r has the colour F, and this is possible. If y has the colour T, then the colours F, B, T for p, q, r are possible; if y' has the colour T, then B, F, T are possible. By induction on j: r_j has the colour F
if y_1,…,y_{j+1} all have the colour F, and the colouring can be extended with r_j of colour T if at least one of them has the colour T. Since r_{n−1} must have the colour T, the gadget of a clause can be coloured if and only if at least one
of y_1,…,y_n has the colour T.

Hence, for every proper 3-colouring c, the truth values X_{i,τ}(g) = [c(x_{i,τ}(g)) = c(t(g))] satisfy (A) and (B), and conversely truth values with (A) and (B) give a proper 3-colouring. By Step 1 χ(G) ≤ 3, and G contains triangles. The map
c ↦ (X_{i,τ}(g)) is equivariant, so a Γ-invariant probability measure on the proper 3-colourings would give an invariant random family as in Step 2, which does not exist. ∎

*Remark.* In a Cayley graph every vertex would have to play all the roles t, f, b, x, p, q, r at the same time; this is why Theorem 6 does not settle the question for Cayley graphs of non-amenable groups without free subgroups.

## 9. Theorem A (products F_N × Z^n)

**Theorem A.** Let n ≥ 1 and let D ⊂ Z^n contain exactly one vector of every pair {h,−h}, h ∈ {−1,0,1}^n∖{0}. Let F be free with basis {b_h : h ∈ D}, Γ = F × Z^n, m ≥ 8^n and
S = {(b_h^j,h)^{±1} : h ∈ D, 1 ≤ j ≤ m}. Then S generates Γ, χ_inv(Γ,S) = 2^n, and χ(Γ,S) = 3 for n ≥ 2 (χ = 2 for n = 1). Γ is torsion-free, residually finite and
one-ended. The statements on generation, χ and χ_inv also hold for F × (Z/2)^n and the image of S.

*Proof.* *Generation.* (b_h²,h)(b_h,h)^{-1} = (b_h,0) (note m ≥ 2), so ⟨S⟩ contains (b_h,0) and (1,h) for all h ∈ D, and D contains e_i or −e_i for every i.

*χ_inv ≥ 2^n.* Let f be an invariant random proper K-colouring with K ≤ 2^n − 1. Let h ∈ D. Lemma 5(c) with the element (1,h) and g_v = (b_h^v,0), 0 ≤ v ≤ m, applies, because
g_v^{-1}g_w(1,h) = (b_h^{w−v},h) ∈ S for v < w. So P(f(1,0) = f(1,h)) ≤ K/(m+1). For x ≠ y in W = {0,1}^n we have y − x ∈ {−1,0,1}^n∖{0}, so y − x = ±h with h ∈ D, and by
invariance P(f(1,x) = f(1,y)) ≤ K/(m+1). So the probability that f is not injective on {1} × W is at most 2^{n−1}(2^n−1)·(2^n−1)/(m+1) < 8^n/(m+1) < 1. But a function with
K < 2^n values is never injective on 2^n points.

*χ_inv ≤ 2^n.* The homomorphism ρ : Γ → V = (Z/2)^n, (w,x) ↦ x mod 2, maps S into V∖{0}, because the entries of h ∈ D are 0, ±1 and not all 0. By (F3)
χ_inv ≤ χ(V,ρ(S)) ≤ |V| = 2^n.

*χ ≤ 3.* By (F3) it is enough to colour F × V with the image of S. For ψ : V → {1,2,3} and h ∈ V∖{0} define Φ_h(ψ) on every pair {x,x+h} as follows: if ψ(x) ≠ ψ(x+h), keep ψ
on this pair; if ψ(x) = ψ(x+h) = κ, give x and x+h the two colours different from κ (in a fixed order). Since x + h + h = x, for all x ∈ V
 (∗) Φ_h(ψ)(x) ≠ Φ_h(ψ)(x+h) and Φ_h(ψ)(x) ≠ ψ(x+h).
Define ψ_w for w ∈ F by induction on the number of syllables: ψ_1 is arbitrary; if w = w'b_h^k is reduced as written with k ≠ 0 and w' not ending with b_h^{±1}, let
ψ_w = Φ_h(ψ_{w'}) (h taken mod 2). Put f(w,x) = ψ_w(x). Consider an edge (w,x) ~ (wb_h^j,x+h), 1 ≤ j ≤ m. The coset w⟨b_h⟩ contains exactly one element w' that does not end with
b_h^{±1}; let w = w'b_h^k. If k ≠ 0 ≠ k+j, the two colours are Φ_h(ψ_{w'})(x) and Φ_h(ψ_{w'})(x+h); if k = 0, they are ψ_{w'}(x) and Φ_h(ψ_{w'})(x+h); if k + j = 0, they are
Φ_h(ψ_{w'})(x) and ψ_{w'}(x+h). In all cases they are different by (∗).

*Conclusion.* If n ≥ 2 and χ ≤ 2, then χ_inv ≤ 2 < 2^n by (F1); so χ = 3. If n = 1, ρ gives a proper 2-colouring. Free groups and Z^n are torsion-free and residually finite, and
these properties pass to products; Γ is one-ended by Lemma 6. ∎

## 10. Theorem B (one relator, torus knot groups) and consequences

**Theorem B.** Let m ≥ 5 be odd, Γ_m = ⟨a,b | a^5 = b^m⟩, t = a^5 = b^m, and
 S = S_a ∪ S_b, S_a = {a^{±1},a^{±4},a^{±6},a^{±9}}, S_b = {b^j : j odd, m ∤ j, |j| ≤ 2m−1}.
Then S generates Γ_m, Γ_m is torsion-free and one-ended, χ(Γ_m,S) = 3 and 4 ≤ χ_inv(Γ_m,S) ≤ 5. If m ≥ 7, then χ_inv(Γ_m,S) = 5.
(For gcd(5,m) = 1 this is the group of the (5,m) torus knot. |S| = 2m+6, so |S| = 20 for m = 7.)

*Proof.* Γ_m is the amalgam A ∗_C B of the infinite cyclic groups A = ⟨a⟩, B = ⟨b⟩ over C = ⟨t⟩, and t is central. Elements of finite order in an amalgam are conjugate into a factor
(Serre, *Trees*, I.4.3), so Γ_m is torsion-free, and 1 ∉ S.

*One end.* Γ_m is infinite. By Stallings (Ann. of Math. 88 (1968), 312–334) a finitely generated torsion-free group with more than one end is infinite cyclic (two ends) or a non-trivial free
product. Γ_m is not abelian (it maps onto Z/5 ∗ Z/m), and it has the non-trivial central element t, while non-trivial free products have trivial centre.

*Counting on a-cosets.* Let f be a proper colouring, c(n) = f(a^n) and P_n = {n,n+5}. The differences between elements of P_n and P_{n+1} are 1, 6, −4, 1, those between P_n and
P_{n+4} are 4, 9, −1, 4. All these are exponents in S_a. So, with indices mod 5, every element of P_i is adjacent to every element of P_{i+1} (i = 0,…,4), and the colour sets c(P_i),
c(P_{i+1}) are disjoint. Call P_i *mono* if c(P_i) has one element, i.e. f(a^i) = f(a^it).
 – 3 colours: at least 4 of P_0,…,P_4 are mono. If P_i is not mono, then c(P_{i−1}) = c(P_{i+1}) = {z}, z the third colour; P_{i+2} and P_{i+3} are adjacent to these and to each other,
 so their colour sets are disjoint subsets of c(P_i); so both are mono.
 – 4 colours: at least 2 are mono. Otherwise, after renumbering, P_1, P_2, P_3, P_4 are not mono; then each of c(P_2), c(P_3), c(P_4) is the complement of the preceding set, so c(P_4) is
 the complement of c(P_1), and c(P_0) is disjoint from both, a contradiction.

*Counting on b-cosets.* For 0 ≤ n < m let e_n be the even and o_n the odd element of {n,n+m} (m is odd). For n ≠ n' the integer o_{n'} − e_n is odd, congruent to n' − n ≢ 0 mod m, and
at most 2m−1 in absolute value. So b^{e_n} ~ b^{o_{n'}} for n ≠ n'. By Lemma 5(b) with l_n = f(b^{e_n}), r_n = f(b^{o_n}): with K ∈ {3,4} colours (m > K) at most K − 2 of the indices
0 ≤ n < m satisfy f(b^n) = f(b^nt).

*χ_inv.* Let f be an invariant random proper K-colouring and q = P(f(1) = f(t)) = P(f(g) = f(gt)). For K = 3 we get 5q ≥ 4 and mq ≤ 1, impossible. For K = 4 we get 5q ≥ 2 and mq ≤ 2,
impossible if m > 5. So χ_inv ≥ 4, and χ_inv ≥ 5 for m ≥ 7. Upper bound: since m is odd, a ↦ 1, b ↦ 5 defines a homomorphism π : Γ_m → Z/10 (a^5 ↦ 5, b^m ↦ 5m ≡ 5), and
π(S) = {±1,±4,5} ∌ 0. The map κ : Z/10 → Z/5, κ(i) = 2i+1 for 0 ≤ i ≤ 4, κ(i) = 2i+2 for 5 ≤ i ≤ 9, is a proper colouring of Cay(Z/10,{±1,±4,5}): the pair {i,i+5} (0 ≤ i ≤ 4) gets the
two different colours 2i+1, 2i+2 mod 5; elements that differ by ±1 or ±4 lie in pairs whose indices differ by ±1 mod 5, and {2i+1,2i+2} and {2i+3,2i+4} are disjoint mod 5. By (F3)
χ_inv ≤ 5.

*χ = 3.* 1, a, a², a³, a⁴ is a 5-cycle, so χ ≥ 3. Let 𝒯 be the graph whose vertices are the left cosets of A and of B and whose edges are the left cosets of C, gC joining gA and gB; it is a
tree (Serre, *Trees*, I.4.1). Two cosets gA, hB intersect in one coset of C if they are adjacent in 𝒯, and are disjoint otherwise. Since S ⊂ A ∪ B, every edge of Cay(Γ_m,S) lies in one
left coset of A or of B. Say that a coset gC has type I if f(gt^k) does not depend on k, and type II if f(gt^k) takes alternately two different values. We colour the cosets of A and B one
after the other, in the order of their distance from A in 𝒯. Every new coset meets the union of the earlier ones in exactly one coset of C (the edge of 𝒯 to its parent). So it is enough to
show:
 (A) every colouring of type I or II of 5Z extends to a proper colouring of Cay(Z,{±1,±4,±6,±9}) in which all cosets of 5Z have type I or II. All differences are ≡ ±1 mod 5, so only
 consecutive classes mod 5 are adjacent. If the class 0 has the constant colour κ, give the classes 0,1,2,3,4 the colours κ,λ,κ,λ,μ, where {κ,λ,μ} = {1,2,3}. If class 0 has the colours x, y
 alternately, give the classes 1 and 4 the third colour z, class 2 the colour x, class 3 the colour y.
 (B) every colouring of type I or II of mZ extends to a proper colouring of Z with the differences j odd, m ∤ j, in which all cosets of mZ have type I or II. Note that mk and k have the same
 parity. If the values on mZ are alternately x, y, colour every integer according to its parity. If the value on mZ is κ, colour the integers not divisible by m with λ (even) and μ (odd). An
 edge joins integers of different parity whose difference is not divisible by m; so at most one endpoint is in mZ, and the colours are different. The classes n_0 + mZ, m ∤ n_0, have type II.
To start, colour A by (A) with a constant class. ∎

**Proposition 7 (finite actions and finite quotients).** Let Γ act on a finite set Y such that no s ∈ S has a fixed point. Then the Schreier graph on Y (edges {y,sy}, s ∈ S) has chromatic
number at least χ_inv(Γ,S). In particular χ(Q,Θ(S)) ≥ χ_inv(Γ,S) for every homomorphism Θ from Γ to a finite group Q with 1 ∉ Θ(S).

*Proof.* Let c be a proper colouring of the Schreier graph, y uniform on Y and f(g) = c(g^{-1}y). Then f(gs) = c(s^{-1}g^{-1}y) ≠ c(g^{-1}y), and f(γ^{-1}g) = c(g^{-1}γy) has the same law
because γy is uniform. The second statement is contained in (F3). ∎

So Cay(F_2,S_{3,K}) is 3-colourable and F_2 is residually finite, but every finite quotient without loops has chromatic number at least K (and Z/K gives exactly K). Taking finite quotients that
are injective on large balls, we get finite Cayley graphs with chromatic number ≥ K in which all balls of a given radius are 3-colourable.

**Proposition 8 (measurable chromatic numbers).** Let a be a free measure preserving action of a countable group Γ on a standard probability space (X,μ) and G(S,a) the graph with edges x ~ s·x,
s ∈ S, S finite. Then χ_μ(G(S,a)) ≥ χ^{ap}_μ(G(S,a)) ≥ χ_inv(Γ,S), and there is a free measure preserving action with χ_μ(G(S,a)) = χ_inv(Γ,S). (χ^{ap}_μ is the least K such that for every
ε > 0 there is a set of measure > 1−ε on which the graph has a measurable proper K-colouring.)

*Proof.* For ε > 0 let c_ε : X → {0,…,K} be measurable with μ(c_ε = 0) < ε and c_ε(x) ≠ c_ε(s·x) whenever both are non-zero, and f_ε(g) = c_ε(g^{-1}·x) with x distributed by μ. The law of f_ε is
invariant. A weak-* limit point as ε → 0 is the law of an invariant random f with P(f(1) = 0) = 0 and P(f(1) = f(s) ≠ 0) = 0 for s ∈ S. So K ≥ χ_inv. For the last statement see [KM, p. 79]: if ν
is an invariant random proper K-colouring and b a free measure preserving action, the product of the shift on (Col_K(Γ,S),ν) with b is free, and (f,y) ↦ f(1) is a proper K-colouring. ∎

So for S = S_{k,K} *every* free measure preserving action of F_2 has approximate measurable chromatic number at least K, although the graph has chromatic number k. For the standard generators of
free groups large measurable chromatic numbers were known for special actions (Bernoulli shifts), while other actions have χ_μ = 2; Conley and Kechris [CK, Theorem 4.6] proved that the minimum
over all actions is 2 exactly for bipartite Cayley graphs. Problem 6.66 of [KM] asks whether the minimum over all actions is always χ; the answer is no, and there is no bound in terms of χ. For
S_∞ no measure preserving action has a measurable proper colouring with countably many colours, while the graph is 3-colourable; by (F1) this cannot happen for bipartite Cayley graphs.

**Upper bounds.** (F6): for an amalgam A ∗_C B of amenable groups and S ⊂ A ∪ B, χ_inv ≤ χ(A,S∩A)·χ(B,S∩B) ≤ χ². In particular a bounded number of amenable pieces gives a bounded gap; the
number of pieces in Theorem 2 has to grow like log K.

**What stays open.** (1) Cayley graphs of non-amenable groups without non-abelian free subgroups: is there always a finite S with χ_inv(Γ,S) > χ(Γ,S)? Then "χ_inv = χ for all finite S" would
characterise amenability. (With finitely many orbits instead of one the answer is yes, Theorem 6.) What is missing: above, the existence of a χ-colouring uses the tree structure of the lines; for a general
non-amenable group one needs a set S for which a paradoxical decomposition produces a colouring with few colours of a graph with only one orbit. (2) The growth of χ_inv in terms of |S| for χ = 3. (3) Theorem 5 with Cayley graphs.

## 11. Literature

**Read.** [LN] arXiv:0911.0092, Section 5. [Fer] the preprint (4 pages, Zenodo record 23309994, version 1.0 of 12 October 2026, the only version on 21 December 2026) and its verification note.
[KM] Section 6.7 (pp. 78–81), Problem 6.66, version of October 2020. [CK] Section 4 (Theorem 4.6), version of August 2011. [Abert] Question 31. [AEGHKM] arXiv:2411.01951v3, Sections 1, 4.3, 6
(Problems 4.6, 4.9). [Be2] complete; [Be1] the part around the conjecture. [BM] (author's preprint, 19 pages) Sections 1, 2 and 4: Definitions 1.1, 1.2, Theorems 2.4–2.6, Questions 4.3. [KS] arXiv:2603.27899v1, Section 4.2 (quotes Bergelson's conjecture as open, March 2026).
[AL] Question 10.5. [AE] arXiv:1108.2147,
Introduction and Problem 1.

**Searched** (21 December 2026). Web searches for: invariant random colouring(s) and Cayley graphs; invariant / unimodular / sofic chromatic number; the Lyons–Schramm question; measurable
chromatic number of all p.m.p. actions; proper colourings and subshifts of finite type without invariant measure; periodic colourings of quasi-transitive graphs, bounded by a function of χ;
measurable versus topological or chromatic recurrence in non-amenable groups and in free groups. arXiv, Crossref and OpenAlex queries for the same phrases (the free OpenAlex quota ran out after a few
queries, so lists of citing papers could not be checked completely). OpenCitations lists 21 papers that cite [BM] and 14 that cite [Be1]; we read all titles and searched the full text of the closest ones by keywords (Bergelson–Hindman 2012; Donoso–Le–Moreira–Sun,
arXiv:2101.02832; Sanders, arXiv:1901.01738); none treats Question 4.3 C. arXiv:2101.02832 remarks after Proposition 2.9 that measurable recurrence does not imply topological recurrence for non-amenable semigroups in general.

**Known before.** (1) The negative answer to the Lyons–Schramm question with one example: [Fer], Γ = (C_5 ∗ (C_2×C_2)) × C_2, χ = 3, χ_inv = 4 (unrefereed; the proof is short, we read it and found
it correct). Its mechanism, two kinds of finite pieces that force incompatible frequencies of one monochromatic pair {g,gt}, together with a colouring built along a tree of cosets, is the
mechanism of Theorem 1 and Theorem B here; the count "4 of 5" in Theorem B and Lemma 5(b) for K = 3 are Lemmas 2 and 3 of [Fer]. MathOverflow question 483588 asks the same question; an answer
there refers to [Fer]. (2) χ_inv ≤ |S| for |S| ≥ 3 (Conley–Kechris–Tucker-Drob; Conley–Marks–Tucker-Drob). (3) χ_μ is not bounded by a function of χ for *some* actions (Bernoulli shifts of free
groups; [LN], [CK], Bernshteyn, arXiv:1604.07349, Introduction). (4) Every non-amenable group has non-empty subshifts without invariant probability measure (already in 2^Γ: Frisch–Kechris–Shinko–Vidnyánszky, arXiv:2109.12486, Theorem 5.13), and finitely generated ones have such
subshifts of finite type; proper colourings of Cayley graphs form a special class. (5) [AEGHKM]: a quasi-transitive graph with χ = 3 whose periodic proper colourings need 4 colours, and ratio 4/3 for larger χ (Remark 4.7); the existence of a bounding
function was left open. (6) A set of measurable recurrence in F_2 that is not a set of topological recurrence: [BM, Theorem 2.6(c)]. (7) The question of invariant colourings for quasi-transitive graphs and any number c ≥ χ of
colours is [AL, Question 10.5].

**Verdict.**
* Free, torsion-free, one-ended, residually finite counterexamples; the unbounded gap; all pairs (k,K) in one group; Theorem 3; Theorem 5; the exact values in Theorems A and B: NEW AS FAR AS WE CAN TELL.
* Theorem 4 and the chromatic statement of Corollary 4′: NEW AS FAR AS WE CAN TELL. They answer Question 4.3 C of [BM] (1998); we found no earlier answer.
* The statement of Corollary 4′ on *topological* recurrence, i.e. on Bergelson's conjecture: KNOWN for F_2 [BM, Theorem 2.6(c)]; the extension to all groups that contain F_2 is easy (caveat in Section 7). We did not
  find it stated, and [KS] still quotes the conjecture without this partial result, but it should not be advertised as new.
* Theorem 6: no reference found; the encoding is the textbook reduction of satisfiability to 3-colouring, so we claim little for it.
* The plain negative answer to the Lyons–Schramm question: KNOWN ([Fer], unrefereed). The proof here is self-contained; Theorem 1 uses the same idea on a free group.

## 12. Steps an auditor should attack hardest

1. Lemma 3: the induction over a-lines; the "root" u of a b-line is the same for all i (Lemma 2), and property (2) together with the trivial case i = 0 gives (l_i,r_i) for all i ∈ Z.
2. Theorem 2, third type of edges: the endpoints of g ~ gs_{δ,j} lie on two a-lines that cross the *same* b-line u⟨b⟩, at the positions δ² and δ²+δ.
3. Lemma 5(c): invariance is used only for left multiplication by g_v; the edges used are g_v ~ g_wh.
4. Theorem 5: Aut(G) = Γ and the finite index of H. Theorem 6: the clause gadgets and Step 2.
5. Corollary 4′: left/right conventions compared with [BM], Definitions 1.1, 1.2 and Theorem 2.5, and the caveat on the two notions of recurrence.
6. Theorem B: the count "at least 2 of 5" for 4 colours, and the 5-colouring of Z/10.

## 13. Computations (`code_A/`)

These are checks, not parts of the proofs.
`check_finite_lemmas.py`: exhaustive check of Lemma 5(a) and 5(b) for K ≤ 4 and small m, Lemma 4, the 4-cycle and (E2) in Theorem 1, the windows of Theorem B (3 colours: at least 4 of 5, at most 1 of m;
4 colours: at least 2 of 5, at most 2 of m), and the 5-colouring.
`check_F2.py`: the recursive colourings of Theorem 2 for (k,K) = (3,3), (3,4), (4,4), (3,5), (4,5), (5,5), (3,6), (4,7) and of Theorem 4, on 5·10³ to 3·10⁴ words each, about 4·10⁶ directed edges in
all: no monochromatic edge.
`check_AB.py`: the 3-colourings of Theorems 1, A (n = 2, 3) and B (m = 5, 7, 9) on finite sets of words: no monochromatic edge.
`check_schreier_sat.py` (needs a SAT solver, package `python-sat`): 54 random loopless finite Schreier graphs of F_2 for S_0 (16 to 120 points): none is 3-colourable, as Proposition 7 predicts. For S_{3,K} with K = 4
and K = 5 and the smaller m = (K−1)²(K−2)/2 (for which the counting argument still works, because only pairs with δ ≥ 2 contribute) 12 and 9 random lifts of F_2 → Z/K: chromatic number exactly K in all cases. The balls
of radius 1, 2, 3 in Cay(F_2,S_0) (17, 215, 2495 vertices) are 3-colourable. The four scripts together run in about 90 seconds on one core (Python 3.12).

## 14. Proposed sheet text (LaTeX)

Preamble additions: `\newtheorem*{theorem*}{Theorem}`, `\newtheorem*{corollary*}{Corollary}`. The two status lines and the section "Our progress" are replaced; the section "Previous
results" keeps the description of [Fer], with the changes listed at the end. (The coordinator adds the usual disclosure sentence.)

```latex
\textbf{Literature status:} ANSWERED NEGATIVELY (one counterexample in the unrefereed preprint \cite{Fer}, October 2026; an independent complete
proof of a stronger statement is given in Section~\ref{sec:our}).\\
\textbf{Our progress:} Complete negative answer: on the free group $F_2$ all pairs $3\le\chi\le\chi_{\mathrm{inv}}$ occur.

\section{Our progress: a complete negative answer}\label{sec:our}
For a group $\Gamma$ and a symmetric set $S\subset\Gamma\setminus\{1\}$ let $\chi(\Gamma,S)$ be the chromatic number of $\mathrm{Cay}(\Gamma,S)$ and
$\chi_{\mathrm{inv}}(\Gamma,S)$ the least $K$ for which $\mathrm{Cay}(\Gamma,S)$ has an invariant random proper $K$-colouring. The question is whether
$\chi_{\mathrm{inv}}=\chi$. We use three simple facts.
\begin{itemize}
\item[(F1)] If $S$ generates $\Gamma$ and $\chi(\Gamma,S)=2$, then $\chi_{\mathrm{inv}}(\Gamma,S)=2$: there are exactly two proper $2$-colourings,
$\Gamma$ permutes them, and the uniform measure on them is invariant.
\item[(F2)] If $\Lambda\le\Gamma$ and $S\subset\Lambda$, then $\chi(\Gamma,S)=\chi(\Lambda,S)$ (no edge joins different left cosets of $\Lambda$, and
$\lambda\mapsto t\lambda$ is an isomorphism onto the graph on $t\Lambda$). If $S\subset S'\subset\Gamma\setminus\{1\}$, then
$\chi_{\mathrm{inv}}(\Gamma,S')\ge\chi_{\mathrm{inv}}(\Lambda,S)$ (restrict to $\Lambda$).
\item[(F3)] If $\pi:\Gamma\to Q$ is a homomorphism to a finite group and $1\notin\pi(S)$, then
$\chi_{\mathrm{inv}}(\Gamma,S)\le\chi(Q,\pi(S))$: if $c$ is a proper colouring of $\mathrm{Cay}(Q,\pi(S))$ and $U$ is uniform on $Q$, then
$f(g)=c(U\pi(g))$ is proper, and $f(\gamma^{-1}g)=c(U\pi(\gamma)^{-1}\pi(g))$ has the same law as $f(g)$.
\end{itemize}

\begin{theorem*}[A: all pairs on the free group]
Let $F_2$ be the free group on $a,b$, let $3\le k\le K$, $m=K^3$, and
\[
S=\{a^{\pm1}\}\cup\{b^{\pm j}:1\le j\le k-1\}\cup\{s_{\delta,j}^{\pm1}:2\le\delta\le K-1,\ 1\le j\le m\},\qquad
s_{\delta,j}=a^{-\delta^2}b^{Kj}a^{\delta^2+\delta}.
\]
Then $\chi(F_2,S)=k$ and $\chi_{\mathrm{inv}}(F_2,S)=K$. Together with \textup{(F1)}: the pairs $(\chi,\chi_{\mathrm{inv}})$ of the finite symmetric
generating sets of $F_2$ are exactly $(2,2)$ and all $(k,K)$ with $3\le k\le K$.
\end{theorem*}

\begin{proof}
\emph{Step 1: $\chi_{\mathrm{inv}}\ge K$.} Let $f$ be an invariant random proper colouring with $K-1$ colours and $p_\delta=\P(f(1)=f(a^\delta))$. Then
$p_1=0$ since $a\in S$. Let $2\le\delta\le K-1$, $g_v=a^{-\delta^2}b^{Kv}a^{\delta^2}$ for $0\le v\le m$ and $I=\{v:f(g_v)=f(g_va^\delta)\}$. For $v<w$ we
have $g_v^{-1}g_wa^\delta=s_{\delta,w-v}\in S$, so $f(g_v)\ne f(g_wa^\delta)$. If moreover $v,w\in I$, then $f(g_v)\neq f(g_wa^\delta)=f(g_w)$. So
$v\mapsto f(g_v)$ is injective on $I$ and $|I|\le K-1$. By invariance $(m+1)p_\delta=\E|I|\le K-1$. Two of the $K$ points $1,a,\dots,a^{K-1}$ always have
the same colour, so by invariance
\[
1\le\sum_{0\le q<r\le K-1}\P\bigl(f(a^q)=f(a^r)\bigr)=\sum_{\delta=1}^{K-1}(K-\delta)p_\delta\le\frac{K(K-1)}2\cdot\frac{K-1}{K^3+1}<1,
\]
a contradiction.

\emph{Step 2: $\chi_{\mathrm{inv}}\le K$.} Let $\pi:F_2\to\Z/K$, $\pi(a)=\pi(b)=1$. Then $\pi(a)=1$, $\pi(b^j)=j$ for $1\le j\le k-1$ and
$\pi(s_{\delta,j})\equiv\delta$ for $2\le\delta\le K-1$; none of these is $0$ in $\Z/K$. Use (F3).

\emph{Step 3: $\chi\ge k$.} The vertices $1,b,\dots,b^{k-1}$ are pairwise adjacent.

\emph{Step 4: a rule for pairs of colours.} Given colours $\alpha,\beta\in\Z/k$ put $(l_0,r_0)=(\alpha,\beta)$, and for $i\ne0$ put $(l_i,r_i)=(\alpha,\beta)$
if $\alpha\ne\beta$ and $(l_i,r_i)=(\lambda,\mu)$ if $\alpha=\beta$, where $\lambda\ne\mu$ are two fixed colours different from $\alpha$. Then
\begin{equation}\label{eq:lr}
l_i\ne r_{i'}\qquad\text{for all integers } i\ne i'.
\end{equation}
This is clear if $\alpha\neq\beta$. If $\alpha=\beta$, then $l_i\in\{\alpha,\lambda\}$ and $r_{i'}\in\{\alpha,\mu\}$, and both are $\alpha$ only for $i=i'=0$.

\emph{Step 5: a proper $k$-colouring $f$.} Let $N$ be the set of all $u\in F_2$ whose reduced word is empty or ends with $a^{\pm1}$. Every coset
$g\langle b\rangle$ contains exactly one element of $N$, and every coset $L\neq\langle a\rangle$ of $\langle a\rangle$ is $L=ub^i\langle a\rangle$ for exactly
one pair $u\in N$, $i\neq0$ ($ub^i$ is the only element of $L$ whose reduced word ends with $b^{\pm1}$). Let $\ell(L)$ be the number of maximal powers of $b$
in the reduced word $ub^i$, and $\ell(\langle a\rangle)=0$; then $\ell(u\langle a\rangle)=\ell(L)-1$. We define $f$ on the cosets of $\langle a\rangle$ by
induction on $\ell$. On $\langle a\rangle$ let $f$ alternate between two colours. Let $L=ub^i\langle a\rangle$, $i\ne0$, and suppose that $f$ is defined on
$u\langle a\rangle$. Put
\[
f(ub^i)=f(u)+i,\qquad \bigl(f(ub^ia^{\delta^2}),f(ub^ia^{\delta^2+\delta})\bigr)=(l_i,r_i)\quad(2\le\delta\le K-1),
\]
where $(l_i,r_i)$ is given by Step 4 for $(\alpha,\beta)=(f(ua^{\delta^2}),f(ua^{\delta^2+\delta}))$. The exponents $0,4,6,9,12,16,20,\dots$ used here (the
numbers $0$, $\delta^2$, $\delta^2+\delta$) differ pairwise by at least $2$. So these values extend to a colouring of $L$ with $f(g)\ne f(ga)$ for all
$g\in L$: fill every gap from left to right; each point has to avoid the colour of its left neighbour, the last point of a gap also that of its right
neighbour, and $k\ge3$; outside the used exponents continue one point at a time. This defines $f$ on $F_2$. The formulas above also hold for $i=0$.

All edges are bichromatic. For $g\sim ga$ this holds by construction. If $1\le j\le k-1$, write $g=ub^i$ with $u\in N$, $i\in\Z$; then
$f(gb^j)-f(g)=(f(u)+i+j)-(f(u)+i)=j\ne0$ in $\Z/k$. For $g\sim gs_{\delta,j}$ write $ga^{-\delta^2}=ub^i$ with $u\in N$, $i\in\Z$; then $g=ub^ia^{\delta^2}$ and
$gs_{\delta,j}=ub^{i+Kj}a^{\delta^2+\delta}$ have the colours $l_i$ and $r_{i+Kj}$, which are different by \eqref{eq:lr}. So $\chi\le k$.

\emph{Step 6: the set of pairs.} $S$ contains $a$ and $b$, so it generates $F_2$. The generators $a^{\pm1},b^{\pm1}$ give the pair $(2,2)$. For every finite
symmetric generating set $\chi\ge2$, $\chi=2$ forces $\chi_{\mathrm{inv}}=2$ by (F1), and $\chi\le\chi_{\mathrm{inv}}<\infty$ (for instance by (F3), because $F_2$ is
residually finite).
\end{proof}

\begin{corollary*}
Let $\Gamma$ be a finitely generated group that contains a non-abelian free subgroup and let $U$ be a finite symmetric generating set of $\Gamma$. For every $K$
there is a finite symmetric set $S\supset U$ with $\chi(\Gamma,S)\le3\,\chi(\Gamma,U)$ and $\chi_{\mathrm{inv}}(\Gamma,S)\ge K$. Hence a finitely generated group that is
amenable or contains $F_2$ is amenable if and only if $\chi_{\mathrm{inv}}(\Gamma,S)=\chi(\Gamma,S)$ for all finite symmetric generating sets $S$.
\end{corollary*}

\begin{proof}
Let $S'$ be the set of Theorem A for $(3,K)$ in a free subgroup of rank $2$ and $S=S'\cup U$. By (F2) $\chi(\Gamma,S')=3$ and $\chi_{\mathrm{inv}}(\Gamma,S)\ge K$. If $c_1$, $c_2$
are proper colourings for $S'$ and $U$, then $(c_1,c_2)$ is one for $S$. For amenable $\Gamma$ see the remark after the question.
\end{proof}

\begin{theorem*}[B: infinite generating sets]
Let $S_\infty=\{a^{\pm1}\}\cup\{t_{\delta,j}^{\pm1}:\delta\ge2,\,j\ge1\}\subset F_2$ with $t_{\delta,j}=a^{-\delta^2}b^{j}a^{\delta^2+\delta}$. Then $\chi(F_2,S_\infty)=3$, but for every
measure preserving action of $F_2$ on a probability space $(X,\mu)$ and every $A$ with $\mu(A)>0$ there is $s\in S_\infty$ with $\mu(A\cap sA)>0$. In particular
$\mathrm{Cay}(F_2,S_\infty)$ has no invariant random proper colouring with countably many colours.
\end{theorem*}

\begin{proof}
Suppose $\mu(A\cap sA)=0$ for all $s\in S_\infty$. We claim that $\mu(A\cap a^\delta A)=0$ for all $\delta\ge1$. For $\delta=1$ this is assumed. For $\delta\ge2$ let
$B=A\cap a^\delta A$ and $g_v=a^{-\delta^2}b^va^{\delta^2}$, $v\ge0$. For $v<w$ we have $g_v^{-1}g_wa^\delta=t_{\delta,w-v}$, so
$g_vB\cap g_wB\subset g_vA\cap g_wa^\delta A=g_v(A\cap t_{\delta,w-v}A)$ is a null set. So the infinitely many sets $g_vB$ of measure $\mu(B)$ are pairwise disjoint up to
null sets, and $\mu(B)=0$. By the claim the sets $a^nA$, $n\ge0$, are pairwise disjoint up to null sets, so $\mu(A)=0$. If $f$ is an invariant random proper colouring with
countably many colours, apply this to the law of $f$ and the sets $A_\kappa=\{f:f(1)=\kappa\}$: $\P(f(1)=f(s)=\kappa)=0$ for $s\in S_\infty$, so $\P(f(1)=\kappa)=0$ for
every colour $\kappa$, which is absurd. The $3$-colouring is constructed as in Step 5, now with all $\delta\ge2$, with $k=3$ and without the exponent $0$: the edge
$g\sim gt_{\delta,j}$ gets the colours $l_i\ne r_{i+j}$. Finally $S_\infty$ generates $F_2$ and $\chi\neq2$ by (F1).
\end{proof}

\noindent\textbf{Remarks.}
(1) \emph{A small example.} For $S_0=\{a^{\pm1},a^{\pm3}\}\cup\{(b^ja^2)^{\pm1}:j=\pm1,\pm2,\pm3\}\subset F_2$ one has $\chi=3$ and $\chi_{\mathrm{inv}}=4$. If $f$ is an invariant random
$3$-colouring and $q=\P(f(1)=f(a^2))$, then $2q\ge1$, because $1,a,a^2,a^3$ is a $4$-cycle, so in three colours one of its two diagonals is monochromatic. On the other hand
$f(b^v)\ne f(b^wa^2)$ for $v\ne w$ in $\{0,1,2,3\}$, and this allows at most one $v$ with $f(b^v)=f(b^va^2)$: two such $v$ would have different colours, and for the other two indices $w,w'$ all of $f(b^w)$,
$f(b^wa^2)$, $f(b^{w'})$, $f(b^{w'}a^2)$ would be the third colour. So $4q\le1$, a contradiction. A $3$-colouring is built as in Step 5 with the exponents $0,2$ only: if $f(ub^i)=l_i$ and $f(ub^ia^2)=r_i$, give
$ub^ia^n$ a colour $\gamma\notin\{l_i,r_i\}$ for odd $n$, the colour $l_i$ for $n\equiv0$ and $r_i$ for $n\equiv2$ modulo $4$. The homomorphism $a\mapsto1$, $b\mapsto0$ to $\Z/4$ gives $\chi_{\mathrm{inv}}\le4$.
(2) Theorem A also holds for every finitely generated group that maps onto $F_2$, for example for $F_2\times\Z$, which is torsion-free, one-ended and residually finite. For $F_N\times\Z^n$
with suitable generators $\chi=3$ and $\chi_{\mathrm{inv}}=2^n$ $(n\geq 2)$; for $\langle a,b\mid a^5=b^m\rangle$, $m\ge7$ odd, there is a set of $2m+6$ generators with $\chi=3$, $\chi_{\mathrm{inv}}=5$.
(3) By (F3) every finite quotient of $\mathrm{Cay}(F_2,S)$ without loops has chromatic number at least $\chi_{\mathrm{inv}}(F_2,S)$, and every free measure preserving action of $F_2$ has
measurable chromatic number at least $\chi_{\mathrm{inv}}(F_2,S)$. Theorem A for the pair $(3,c+1)$ shows that for every $c\ge3$ there is a $3$-chromatic Cayley graph without an invariant random proper $c$-colouring;
this answers negatively the more general Question~10.5 of Aldous and Lyons \cite{AL} (invariant proper $c$-colourings for $c\ge\chi$).
(4) Theorem B says that $S_\infty$ is a set of measurable recurrence but not a set of chromatic recurrence: $F_2$ has a partition into three sets none of which contains two elements $g$, $gs$ with
$s\in S_\infty$. This answers Question~4.3~C of Bergelson and McCutcheon \cite{BM}, who guessed that such sets exist. (For topological recurrence, the notion in Bergelson's conjecture that a countable group is amenable if
and only if every set of measurable recurrence is a set of topological recurrence \cite{Be1,Be2}, an example in $F_2$ was known: \cite[Theorem~2.6(c)]{BM}.)
(5) Decorating the edges of the graph of Theorem A (with $k=3$) one gets for every $K$ a locally finite graph with chromatic number $3$ which has periodic proper colourings, all of them with
at least $K$ colours. This answers Problem~4.9 of \cite{AEG} in the negative.
Proofs of (2), (4), (5): \texttt{targets/invariant-colouring-gap/constructor\_A.md}.

\noindent\textbf{Novelty and credit.} The first negative answer is due to Ferudun \cite{Fer} (one group with torsion, $\chi=3$, $\chi_{\mathrm{inv}}=4$, unrefereed). The idea that two kinds of finite
pieces force incompatible frequencies of one monochromatic pair is in \cite{Fer}; Remark (1) uses it on the free group. As far as we can tell the following is new: examples on free,
torsion-free and one-ended groups, the unbounded gap, the description of all pairs, the corollary, and Theorem B.

\noindent\textbf{What remains.} Non-amenable groups without non-abelian free subgroups: does each of them have a finite set $S$ with $\chi_{\mathrm{inv}}(\Gamma,S)>\chi(\Gamma,S)$?
(If Cayley graphs are replaced by locally finite graphs with a free action of $\Gamma$ with finitely many orbits, then every finitely generated non-amenable group has a $3$-chromatic example without
invariant random $3$-colouring; see the report quoted above.)

% new bibliography entries
\bibitem{Be1} V.~Bergelson, \emph{Ergodic Ramsey theory---an update}, in: Ergodic theory of $\Z^d$ actions, London Math.\ Soc.\ Lecture Note Ser.\ \textbf{228},
Cambridge Univ.\ Press, 1996, 1--61 (Conjecture on p.~55).
\bibitem{Be2} V.~Bergelson, \emph{Questions on amenability}, Enseign.\ Math.\ (2) \textbf{54} (2008), 28--30 (Conjecture 11.5).
\bibitem{BM} V.~Bergelson, R.~McCutcheon, \emph{Recurrence for semigroup actions and a non-commutative Schur theorem}, in: Topological dynamics and applications,
Contemp.\ Math.\ \textbf{215}, Amer.\ Math.\ Soc., 1998, 205--222.
\bibitem{AL} D.~Aldous, R.~Lyons, \emph{Processes on unimodular random networks}, Electron.\ J.\ Probab.\ \textbf{12} (2007), 1454--1508 (Question 10.5).
\bibitem{AEG} T.~Abrishami, L.~Esperet, U.~Giocanti, M.~Hamann, P.~Knappe, R.~G.~M\"oller, \emph{Periodic colorings and orientations in infinite graphs},
Combin.\ Theory \textbf{5}(4) (2025), \#5; arXiv:2411.01951.
```

Changes in "Previous results" of the sheet: replace "Why it is not counted as solved" and "What would settle the status" by one item: "The preprint is unrefereed; its short proof was read and found
correct. Section 3 gives an independent proof of a stronger statement." Keep the item on amenable groups and on the sources that list the question.

## 15. References used in this report

[LN] R. Lyons, F. Nazarov, European J. Combin. 32 (2011), 1115–1125; arXiv:0911.0092. [CK] C. T. Conley, A. S. Kechris, Groups Geom. Dyn. 7 (2013), 127–180. [KM] A. S. Kechris, A. S. Marks, Descriptive
graph combinatorics, survey, version of October 2020. [Fer] A. Ferudun, preprint, 12 October 2026, DOI 10.5281/zenodo.23309993. [Abert] M. Abért, Some questions, 2 November 2010. [AE] M. Abért, G. Elek, The
space of actions, partition metric and combinatorial rigidity, arXiv:1108.2147. [AEGHKM] T. Abrishami, L. Esperet, U. Giocanti, M. Hamann, P. Knappe, R. G. Möller, Combin. Theory 5(4) (2025), #5;
arXiv:2411.01951. [Be1] V. Bergelson, Ergodic Ramsey theory – an update, LMS Lecture Note Ser. 228 (1996), 1–61. [Be2] V. Bergelson, Questions on amenability, Enseign. Math. (2) 54 (2008), 28–30. [BM] V. Bergelson, R. McCutcheon, Recurrence for semigroup actions and a
non-commutative Schur theorem, Contemp. Math. 215 (1998), 205–222, DOI 10.1090/conm/215/02942 (statement and page numbers from the author's preprint). [AL] D. Aldous, R. Lyons, Processes on unimodular random networks, Electron. J.
Probab. 12 (2007), 1454–1508. [KS] I. Kousek,
V. Saavedra-Araya, Uniqueness of a topological Furstenberg system, arXiv:2603.27899 (2026).

## 16. Log (PT)

12:48 start; 12:57 preprint, survey and sources fetched; 13:03–13:09 computations; 13:13 first draft; 13:21 complete proofs; 13:23 sheet text (test compilation without errors); 13:25 Theorem 6; 13:28 second reading, sheet text compiled again; 13:31 scripts rerun from scratch, first final version (md5 3d93acda…); 13:35 credits corrected after a second literature search ([BM], [AL] added; statement on Bergelson's conjecture marked as known for F_2); no statement or proof of a theorem changed.
