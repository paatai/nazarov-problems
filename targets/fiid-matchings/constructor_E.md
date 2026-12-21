**STATUS: PROVED** — Let Γ be a finitely generated group with a finite normal subgroup Δ and Γ/Δ ≅ Z (quotient map π), let S be a finite symmetric generating set, and let P be the set of ℓ ≥ 1 for which the slab π^{-1}([1,ℓ]) of Cay(Γ,S) has a perfect matching. Theorem 9: if |Δ| is even and some s ∈ S has π(s) even (in particular whenever Cay(Γ,S) is not bipartite), then P contains every sufficiently large integer, and P = {1,2,3,…} if ⟨S ∩ Δ⟩ has even order; if |Δ| is odd or every s ∈ S has π(s) odd, P contains no odd number. So gcd(P) = 1 exactly in the first case; this proves constructor B's conjecture (Remark 4.4) in a sharper form. The proof applies the Gallai–Edmonds structure theorem to the slabs. Δ acts transitively on each level, so the Gallai–Edmonds sets D, A, C are unions of levels; every (odd) component of the D-part lies over a set J of levels that is connected in the level graph Λ = Cay(Z, ±π(S)) and has h_J·|J| vertices, where h_J, the order of a "loop group" in Δ, is odd. An exact double count of the edges of Λ at the D-levels shows that a slab without a perfect matching has only boundedly many exceptional levels. A long run of ordinary levels would 2-colour Λ on an interval (impossible when π(S) contains an even number ≠ 0) or would contain two adjacent A-levels (impossible when S ∩ Δ ≠ ∅). A long run of C-levels is excluded by a splitting argument that only uses that P is infinite. In range one (π(S) ⊆ {−1,0,1}) there is an exact formula for P (Corollary 10). With B's Propositions 4.1–4.3 (audited VALID) and Bowen–Kun–Sabok Thm 1.4 this settles question (a) of N196 for all two-ended groups (Corollary 11): a Cayley graph of a two-ended group has an FIID perfect matching iff the group is not of the form Z ⋉ Δ with |Δ| odd. A marker-set version of B's slab argument upgrades this to Borel perfect matchings for every free Borel action (Corollary 12). The numerics agree in every case tested: the identity of Lemma 6 was checked exactly on 192 slabs without a perfect matching, the range-one formula exactly in both directions on 1950 slabs, and all 918 random examples without level parity have an odd ℓ ∈ P. On B's own sample (360 examples, regenerated exactly), gcd(P) = 1 holds for exactly the examples without level parity; this also explains the 75 bipartite examples with gcd(P) = 1 that B recorded. Novelty: no earlier proof found; the non-bipartite two-ended case was known only for abelian groups (Weilacher, Israel J. Math. 2024, Thm 2) and in special cases (§8).

# Constructor E — target `fiid-matchings` (problem N196): two-ended groups, B's slab conjecture

This version: 2026-12-21, 3:49 AM PST (Pacific time), version 3 (v1 saved 3:31 AM PST: proofs; v2, 3:40 AM PST: Corollary 12,
the literature section and the logged numerics; v3: §5.1, the planning sketch checked step by step, and N5, Theorem 9 on B's
sample).
Version 4 (2026-12-21, 4:49 AM PST): applies fixes F1–F5 of `audit_hostile_E.md` and nothing else.

Scope. Question (a) of N196 asks which Cayley graphs admit an FIID perfect matching. For two-ended groups, constructor B
(`constructor_B.md` §4, Props 4.1–4.3, all audited VALID in `audit_hostile_B.md`) reduced the remaining case
(Γ/Δ ≅ Z, |Δ| even, Cay(Γ,S) not bipartite) to the statement gcd(P) = 1, which B conjectured in Remark 4.4. This file proves
the statement in a sharper form (Theorem 9), with an exact formula in range one (Corollary 10), and draws the consequence for
(a) (Corollary 11).

## 0. Claims ledger

| id | statement | tag | depends on |
|---|---|---|---|
| E1 | Pairing: 2qk ∈ P for q ∈ Q, k ≥ 1; P + P ⊆ P; P contains all large even numbers (so P is infinite) | [proved] §2 | — |
| E2 | Components over a Λ-connected set J of levels meet every level of J in a coset of the loop group W(J,n) ⊇ ⟨S∩Δ⟩; all have h_J·\|J\| vertices; there are m/h_J of them | [proved] §2 | — |
| E3 | Gallai–Edmonds sets of a slab are unions of levels; D-levels have no C-levels as Λ-neighbours; the D-components are the components over the D-clusters J, with h_J and \|J\| odd; def = m(Σ_J 1/h_J − \|I_A\|) | [proved] §2 | Gallai–Edmonds theorem (Lovász–Plummer Thm 3.2.1 (a),(e)); E2 |
| E4 | Window: W([0,ℓ₁−1],0) = Δ for some ℓ₁; if \|Δ\| is even, no D-cluster contains ℓ₁ consecutive integers | [proved] §2 | E2, E3 |
| E5 | Splitting: if ℓ ∉ P, the slab of length ℓ has no R = max π(S) consecutive C-levels | [proved] §3 | E1, E3, easy half of Tutte's theorem |
| E6 | Counting identity (C1) and inequality (C3) for every slab | [proved] §3 | E3 |
| E7 | A finite J ⊆ Z has at most C_Q(1+ε_J) maximal runs | [proved] §3 | — |
| E8 | Λ restricted to an interval of ≥ M integers is connected; of ≥ 2R integers is non-bipartite if Q has an even element | [proved] §3 | — |
| E9 | **Theorem 9** (main): (i) \|⟨S∩Δ⟩\| even ⇒ P = N_{≥1}; (ii) \|Δ\| even and some π(s) even ⇒ P ⊇ [ℓ*,∞), explicit ℓ*; (iii) \|Δ\| odd or all π(s) odd ⇒ P ⊆ 2Z. Hence gcd(P) = 1 iff \|Δ\| even and some π(s) even; in particular if \|Δ\| is even and Cay(Γ,S) is not bipartite | [proved] §4 | E1–E8 |
| E10 | **Corollary 10** (range one): if π(S) ⊆ {−1,0,1} and S ∩ Δ ≠ ∅, then P = {ℓ : ℓ even or \|W([1,ℓ],1)\| even} | [proved] §5 | E1–E4, E6, E9(i) |
| E11 | **Corollary 11** (question (a), two-ended groups): Cay(Γ,S) has an FIID perfect matching iff Γ has no finite normal subgroup of odd order with infinite cyclic quotient | [proved], given the cited results | E9; B Props 4.1, 4.2, 4.3 (audited VALID); BKS Thm 1.4; structure theorem for two-ended groups |
| E12 | **Corollary 12** (Borel version): if Γ is two-ended and not Z ⋉ (odd), the Schreier graph of every free Borel action of Γ has a Borel perfect matching | [proved], given the cited results | E9; BKS Lemma 9.1(ii); Borel maximal independent sets (Kechris–Solecki–Todorcevic Prop. 4.2) |
| N1 | (C1)–(C3), odd D-components with \|K\| = h_J\|J\|, exact barrier certificates: 192 slabs without a perfect matching, 60 random generating sets | [numerical] §7 | `code_E/check_identity.py` |
| N2 | Range-one formula, certified exactly in both directions | [numerical] §7 | `code_E/check_range_one.py` |
| N3 | Random examples with \|Δ\| even: every non-LP example has an odd ℓ ∈ P (certified), no LP example has one | [numerical] §7 | `code_E/explore_odd.py` |
| N4 | Gallai–Edmonds level patterns of the slowest example found | [numerical] §7 | `code_E/ge_patterns.py` |
| N5 | B's random sample (360 examples, regenerated from an unmodified copy of B's script): an odd ℓ ∈ P (certified) for exactly the 276 examples without level parity, including the 75 bipartite ones with gcd(P) = 1 that B recorded; none for the 84 LP examples. Reruns of B's script and of the hostile audit's exact script from unmodified copies reproduce their outputs | [numerical] §7 | `code_E/check_B_sample.py`; copies of B's and the hostile audit's scripts |

(LP = "level parity": every s ∈ S has π(s) odd.)

## 1. Setting, notation, cited results

Throughout, Γ is a finitely generated group, Δ ⊴ Γ is finite, m := |Δ|, and π : Γ → Z is a surjective homomorphism with
kernel Δ. S ⊆ Γ is finite, symmetric (S = S^{-1}) and generates Γ; we assume 1 ∉ S (loops do not affect matchings).
G := Cay(Γ,S) has vertex set Γ and edges {g, gs} (g ∈ Γ, s ∈ S); Γ acts on G by left multiplication. This is B's convention.

* Levels: L_n := π^{-1}(n), |L_n| = m. For I ⊆ Z, G_I is the subgraph of G induced on π^{-1}(I). The slab of length ℓ is
  Σ_ℓ := G_{[1,ℓ]}, and P := {ℓ ≥ 1 : Σ_ℓ has a perfect matching}. For a finite graph F, ν(F) is the size of a maximum
  matching and def(F) := |V(F)| − 2ν(F).
* S_k := {s ∈ S : π(s) = k}, so S_{−k} = S_k^{-1} and S_0 = S ∩ Δ; H := ⟨S_0⟩ ≤ Δ (H = 1 iff S_0 = ∅).
  Q := {k ≥ 1 : S_k ≠ ∅}, R := max Q, σ_Q := Σ_{q∈Q} q. Since π(S) generates Z, Q ≠ ∅ and gcd(Q) = 1; fix integers
  (a_q)_{q∈Q} with Σ_q a_q q = 1 and Σ_q |a_q| minimal, and put C_Q := Σ_q |a_q| and M := Σ_q |a_q| q.
* Level graph: Λ is the graph on Z with n ~ n' iff |n − n'| ∈ Q. Every n has at most 2|Q| neighbours in Λ.
* Level parity (LP): every s ∈ S has π(s) odd. Under LP, g ↦ π(g) mod 2 is a proper 2-colouring of G. Hence if G is not
  bipartite, some s ∈ S has π(s) even (possibly π(s) = 0). (The converse fails: G can be bipartite through a character of Δ
  while some π(s) is even; Theorem 9 covers those S too.)
* Fix γ₁ ∈ Γ with π(γ₁) = 1.

Basic facts.

* (F1) For s ∈ S_k, x ↦ xs is a bijection L_n → L_{n+k}, and {x, xs} is an edge. Every edge of G joins levels n, n' with
  n' − n ∈ π(S).
* (F2) For δ ∈ Δ, x ↦ δx is an automorphism of G that maps every level onto itself, and Δ acts simply transitively on each
  level (for x, y ∈ L_n, yx^{-1} is the unique δ ∈ Δ with δx = y). So Δ acts by automorphisms on each G_I, transitively on
  each level.
* (F3) x ↦ γ₁^k x is an automorphism of G mapping L_n onto L_{n+k}; hence G_I ≅ G_{I+k}.
* (F4) If g_0, g_1, …, g_k is a walk in G, then s_i := g_{i−1}^{-1} g_i ∈ S (S is symmetric), g_i = g_0 s_1⋯s_i and
  π(g_i) = π(g_0) + π(s_1⋯s_i).

Cited results (exact hypotheses).

* [GE] Gallai–Edmonds structure theorem (Lovász–Plummer, *Matching Theory*, Thm 3.2.1). For a finite graph F let D be the set of
  vertices missed by at least one maximum matching, A := N(D) ∖ D the set of vertices outside D with a neighbour in D, and
  C := V(F) ∖ (D ∪ A). Then (a) every component of F[D] is factor-critical, in particular of odd order; (e)
  ν(F) = (|V(F)| − c(F[D]) + |A|)/2, where c(·) is the number of components. So def(F) = c(F[D]) − |A|. By definition D, A, C
  are invariant under all automorphisms of F (automorphisms permute the maximum matchings).
* [T] Easy half of Tutte's theorem: if X ⊆ V(F) and F − X has more than |X| components of odd order, F has no perfect matching
  (every odd component has a vertex matched into X, and these vertices of X are distinct).
* [B4.1] (B, Prop 4.1, VALID) If Γ/Δ ≅ Z with Δ finite normal of odd order, no Cayley graph of Γ has an FIID perfect matching.
* [B4.2] (B, Prop 4.2, VALID) If Γ/Δ ≅ D_∞ with Δ finite normal, every Cayley graph of Γ has an FIID perfect matching.
* [B4.3] (B, Prop 4.3, VALID) If Γ/Δ ≅ Z (quotient map π), Δ finite, and gcd(P) = 1 for P as above, then Cay(Γ,S) has an FIID
  perfect matching.
* [BKS] Bowen–Kun–Sabok, arXiv:2106.01988v2, Thm 1.4 (checked against the paper): "Let Γ be a finitely generated group. If Γ is
  isomorphic to Z ⋉ Δ for a finite normal subgroup Δ of odd order, then no bipartite Cayley graph of Γ admits a factor of iid
  perfect matching a.s. Else, … every bipartite Cayley graph of Γ admits a factor of iid perfect matching a.s." Also
  [BKS, Lemma 9.1(ii)]: if Γ = Z ⋉ Δ with Δ finite of even order and S is a finite symmetric generating set with Cay(Γ,S)
  bipartite, then the Schreier graph of every free Borel action of Γ has a Borel perfect matching.
* [SW] A finitely generated group is two-ended iff it has a finite normal subgroup with quotient Z or D_∞ (Wall, Ann. Math. 1967,
  Lemma 4.1; Scott–Wall, *Topological methods in group theory*, 1979, Thm 5.12, which is the reference used by BKS; used in the same
  form by B §4).
* [KST] Kechris–Solecki–Todorcevic, Adv. Math. 141 (1999), Prop. 4.2: a locally finite Borel graph has a Borel maximal
  independent set (also [KM, Lemma 7.3], Kechris–Miller, *Topics in orbit equivalence*, as cited in BKS); applied to y ~ T^j y
  (1 ≤ |j| < L) it gives a Borel maximal L-discrete set for a Borel bijection T.

## 2. Levels, loop groups, and the Gallai–Edmonds decomposition of a slab

**Lemma 1 (pairing) [proved].** (i) For q ∈ Q and k ≥ 1, 2qk ∈ P. (ii) P + P ⊆ P. (iii) P contains every sufficiently large
even number; in particular P is infinite.

Proof. (i) Pick s ∈ S_q. By (F1) the edges {x, xs}, x ∈ L_1 ∪ … ∪ L_q, are pairwise disjoint and cover
L_1 ∪ … ∪ L_q (left ends) and L_{q+1} ∪ … ∪ L_{2q} (right ends) exactly once: a perfect matching of Σ_{2q}. Now use (ii).
(ii) (B, proof of Prop 4.3.) By (F3), γ₁^ℓ maps Σ_{ℓ'} onto G_{[ℓ+1,ℓ+ℓ']}; perfect matchings of Σ_ℓ and of G_{[ℓ+1,ℓ+ℓ']}
together form one of Σ_{ℓ+ℓ'}. (iii) By (i) and (ii), P contains the additive semigroup generated by {2q : q ∈ Q}, whose
gcd is 2·gcd(Q) = 2; a numerical semigroup with gcd 2 contains all large even numbers. ∎

**Definition (loop group).** For finite J ⊆ Z and n ∈ J let
W(J,n) := {s_1⋯s_k : k ≥ 0, s_i ∈ S, π(s_1⋯s_k) = 0, and n + π(s_1⋯s_i) ∈ J for 1 ≤ i ≤ k} ⊆ Δ
("words whose prefix levels, started at n, stay in J").

**Lemma 2 (components over a set of levels) [proved].** Let J ⊆ Z be finite with Λ[J] (the subgraph of Λ induced on J)
connected, and n ∈ J.
(a) W(J,n) is a subgroup of Δ containing H; W(J+k, n+k) = W(J,n) for k ∈ Z; W(J,n) ⊆ W(J',n) if J ⊆ J'.
(b) For every component K of G_J and x ∈ K ∩ L_n: K ∩ L_n = x·W(J,n).
(c) Every component K of G_J meets every level L_{n'}, n' ∈ J, in exactly h_J := |W(J,n)| vertices, and h_J does not depend on
n ∈ J. So |K| = h_J·|J|, and G_J has exactly m/h_J components, permuted transitively by Δ.

Proof. (a) The empty word gives 1. If w = s_1⋯s_k and w' = t_1⋯t_j are admissible with values in Δ, the concatenation is
admissible: its prefixes are the prefixes of w, then w·t_1⋯t_i with π(w t_1⋯t_i) = π(t_1⋯t_i). The reversed word
s_k^{-1}⋯s_1^{-1} (letters in S by symmetry) has value w^{-1} and prefix values π(s_k^{-1}⋯s_i^{-1}) = π(s_1⋯s_{i−1}) − π(w)
= π(s_1⋯s_{i−1}), so its prefix levels are levels of w (or n). For s ∈ S_0 the one-letter word s is admissible (its only
prefix level is n). Translation invariance and monotonicity are immediate from the definition.
(b) By (F4), the vertices of G_J joined to x by a walk inside G_J are exactly the xw with w a word whose prefix levels,
started at n, stay in J; such a vertex lies in L_n iff π(w) = 0.
(c) If K meets L_{n'} and n'' ∈ J with |n'' − n'| ∈ Q, then K meets L_{n''} by (F1); as J is Λ-connected, K meets every level
of J. Let Stab(K) := {δ ∈ Δ : δK = K}; Δ permutes the components of G_J (F2). For y, y' ∈ K ∩ L_{n'}, δ := y'y^{-1} ∈ Δ
satisfies δy = y' ∈ K ∩ δK, so δK = K; and δy = y forces δ = 1. So Stab(K) acts simply transitively on K ∩ L_{n'}, whence
|K ∩ L_{n'}| = |Stab(K)| for every n' ∈ J, and |Stab(K)| = |W(J,n)| by (b). Every component meets L_n, on which Δ is
transitive, so Δ permutes the components transitively, they are conjugate under Δ (same h_J), and there are
[Δ : Stab(K)] = m/h_J of them. ∎

**Lemma 3 (Gallai–Edmonds decomposition of a slab) [proved].** Let I ⊆ Z be finite and D, A, C the Gallai–Edmonds sets of G_I.
(a) There is a partition I = I_D ⊔ I_A ⊔ I_C with D = π^{-1}(I_D), A = π^{-1}(I_A), C = π^{-1}(I_C).
(b) If n ∈ I_D, n' ∈ I and |n − n'| ∈ Q, then n' ∈ I_D ∪ I_A.
(c) Call the components of Λ[I_D] the *D-clusters* and let 𝒥 be the set of D-clusters. The components of G[D] are exactly the
components of the graphs G_J, J ∈ 𝒥. For each J ∈ 𝒥, h_J and |J| are odd.
(d) def(G_I) = m·(Σ_{J∈𝒥} 1/h_J − |I_A|).

Proof. (a) D, A, C are invariant under all automorphisms of G_I ([GE]), in particular under Δ (F2), which is transitive on
each level. (b) Choose s ∈ S with π(s) = n' − n and x ∈ L_n ⊆ D. Then xs ∈ L_{n'} is a neighbour of x, so xs ∈ D ∪ A by the
definition of A; by (a) the whole level n' lies in D ∪ A. (c) By (F1), an edge of G[D] joins levels n, n' ∈ I_D with n = n'
or |n − n'| ∈ Q, i.e. levels of the same D-cluster. So G[D] is the disjoint union of the graphs G_J, J ∈ 𝒥, with no edges
between them, and its components are those of the G_J. By [GE](a) each is factor-critical, hence of odd order, and by
Lemma 2(c) its order is h_J·|J|. (d) By (c) and Lemma 2(c), c(G[D]) = Σ_J m/h_J; |A| = m|I_A|; now def = c(G[D]) − |A|
([GE](e)). ∎

**Lemma 4 (window) [proved].** There is ℓ₁ ≥ 1 with W([0,ℓ₁−1], 0) = Δ. Consequently, if m is even, no D-cluster of any slab
contains ℓ₁ consecutive integers.

Proof. The subgroups U_ℓ := W([0,ℓ−1],0) increase with ℓ (Lemma 2(a)); Δ is finite, so U_ℓ = U := ∪_ℓ U_ℓ for all ℓ ≥ some ℓ₁.
Fix q ∈ Q and s ∈ S_q. For each δ ∈ Δ fix a word t_1⋯t_k in S with value δ (S generates Γ) and put
c(δ) := max(0, −min_i π(t_1⋯t_i)). Choose j ≥ 0 with jq ≥ max_{δ∈Δ} c(δ). For every δ ∈ Δ the word s^j t_1⋯t_k s^{−j} (with s^{−j}
written as j letters s^{-1} ∈ S) has value s^j δ s^{−j} ∈ Δ and prefix levels q, 2q, …, jq, then jq + π(t_1⋯t_i) ≥ 0, then
(j−1)q, …, q, 0, all ≥ 0; so s^j δ s^{−j} ∈ U. As δ ↦ s^j δ s^{−j} is a bijection of Δ (Δ is normal) and j does not depend on
δ, U = Δ. If a D-cluster J contains [a, a+ℓ₁−1], then by Lemma 2(a) W(J,a) ⊇ W([a,a+ℓ₁−1],a) = W([0,ℓ₁−1],0) = Δ, so
h_J = m; if m is even this contradicts Lemma 3(c). ∎

## 3. Slabs without a perfect matching; the level graph Λ

**Lemma 5 (splitting) [proved].** If ℓ ∉ P, then the set I_C of the slab Σ_ℓ contains no R consecutive integers.

Proof. Suppose [c, c+R−1] ⊆ I_C with 1 ≤ c ≤ c+R−1 ≤ ℓ. Put B := [1, c−1] and T := [c+R, ℓ]. No edge of G joins π^{-1}(B) and
π^{-1}(T) (level difference ≥ R+1; (F1)). So each component of G[D] lies in π^{-1}(B) or in π^{-1}(T); let c_B and c_T be the
numbers of each kind, A_B := A ∩ π^{-1}(B), A_T := A ∩ π^{-1}(T). As A misses the C-levels, |A| = |A_B| + |A_T|, and by [GE](e)
0 < def(Σ_ℓ) = (c_B − |A_B|) + (c_T − |A_T|). So one of the two brackets is positive.

*Case c_B > |A_B|.* Let ℓ' ≥ ℓ and X := A_B. Let K be a component of G[D] inside π^{-1}(B), x ∈ K, and y ∉ K a neighbour of x
in Σ_{ℓ'}. Then 1 ≤ π(y) ≤ c−1+R ≤ ℓ, so y is a vertex of Σ_ℓ adjacent to D, hence y ∈ D ∪ A; y ∉ D (it would lie in the
component K of G[D]); so y ∈ A, and since the levels c, …, c+R−1 are C-levels, π(y) ≤ c−1, i.e. y ∈ X. Hence K is a component
of Σ_{ℓ'} − X, of odd order (Lemma 3(c)), so Σ_{ℓ'} − X has at least c_B > |X| odd components and ℓ' ∉ P by [T].

*Case c_T > |A_T|.* Let ℓ' ≥ ℓ, I' := [ℓ−ℓ'+1, ℓ] ⊇ [1,ℓ] and X := A_T. As in the first case (a neighbour y ∉ K of a vertex of a
component K ⊆ π^{-1}(T) has c ≤ π(y) ≤ ℓ, so y is a vertex of Σ_ℓ, and then y ∈ A with π(y) ≥ c+R), G_{I'} − X has more than
|X| odd components, so G_{I'} has no perfect matching; G_{I'} ≅ Σ_{ℓ'} by (F3), so ℓ' ∉ P.

In both cases P ∩ [ℓ, ∞) = ∅, contradicting Lemma 1(iii). ∎

**Lemma 6 (counting identity) [proved].** Let ℓ ≥ 1 and use the notation of Lemma 3 for I = [1,ℓ]. For n ∈ [1,ℓ] let deg(n) be
its degree in Λ[[1,ℓ]] and λ(n) := 2|Q| − deg(n) = #{q ∈ Q : n−q < 1} + #{q ∈ Q : n+q > ℓ}. For J ∈ 𝒥 and q ∈ Q let
c_q(J) := #{n ∈ J : n+q ∉ J} (≥ 1, as max J counts) and ε_J := Σ_{q∈Q}(c_q(J) − 1) ≥ 0. For a ∈ I_A let
β(a) := 2|Q| − #{n ∈ I_D : |n−a| ∈ Q} ≥ 0. Then

* (C1) 2|Q|·(|𝒥| − |I_A|) + 2Σ_{J∈𝒥} ε_J + Σ_{a∈I_A} β(a) = Σ_{n∈I_D} λ(n) ≤ 2σ_Q;
* (C2) def(Σ_ℓ)/m = Σ_{J∈𝒥} 1/h_J − |I_A|;
* (C3) 2|Q|·Σ_{J∈𝒥}(1 − 1/h_J) + 2|Q|·def(Σ_ℓ)/m + 2Σ_{J∈𝒥} ε_J + Σ_{a∈I_A} β(a) ≤ 2σ_Q, all four terms being ≥ 0.

Proof. Count Φ := #{(n, n') : n ∈ I_D, n' ∈ [1,ℓ], |n − n'| ∈ Q}. On the one hand Φ = Σ_{n∈I_D} deg(n)
= 2|Q|·|I_D| − Σ_{n∈I_D} λ(n). On the other hand n' ∈ I_D ∪ I_A for every counted pair (Lemma 3(b)). The pairs with
n' ∈ I_A number Σ_{a∈I_A}(2|Q| − β(a)). The pairs with n' ∈ I_D have n and n' in the same D-cluster, so they number
Σ_J 2e(J), where e(J) = #{(n,q) : n ∈ J, q ∈ Q, n+q ∈ J} = Σ_q (|J| − c_q(J)) is the number of edges of Λ[J]. Using
Σ_J |J| = |I_D| and Σ_q c_q(J) = |Q| + ε_J:
2|Q||I_D| − Σ_{I_D} λ = 2|Q||I_A| − Σ_a β(a) + 2|Q||I_D| − 2|Q||𝒥| − 2Σ_J ε_J,
which rearranges to the identity in (C1). For the bound, Σ_{n∈I_D} λ(n) ≤ Σ_{n=1}^{ℓ} λ(n) = Σ_{q∈Q} 2·min(q,ℓ) ≤ 2σ_Q.
(C2) is Lemma 3(d). For (C3), substitute |𝒥| − |I_A| = Σ_J (1 − 1/h_J) + def(Σ_ℓ)/m (by (C2)) into (C1). ∎

(If Σ_ℓ has a perfect matching, then D = A = ∅ and all terms vanish. The point of (C3) is that its left side is a sum of
non-negative terms, so each "defect" — a cluster with h_J ≥ 3, a cluster that is not a block of Λ-neighbours, an A-level not
surrounded by D-levels — costs a fixed amount out of a budget 2σ_Q that does not grow with ℓ.)

**Lemma 7 (runs) [proved].** Let J ⊆ Z be finite and non-empty and r(J) the number of maximal runs of consecutive integers
in J. With c_q(J) and ε_J as in Lemma 6, r(J) ≤ C_Q · max_{q∈Q} c_q(J) ≤ C_Q(1 + ε_J).

Proof. For k ∈ Z put d(k) := |J Δ (J+k)|. Since |J| = |J+k|, d(k) = 2|(J+k) ∖ J| = 2#{n ∈ J : n+k ∉ J}; so d(1) = 2r(J) (each
run has exactly one element n with n+1 ∉ J) and d(q) = 2c_q(J). Also d(−k) = d(k) (J Δ (J−k) is a translate of
J Δ (J+k)), and d(a+b) ≤ d(a) + d(b), because J Δ (J+a+b) ⊆ (J Δ (J+a)) ∪ ((J+a) Δ (J+a+b)) and the second set is a
translate of J Δ (J+b). With 1 = Σ_q a_q q, Σ_q |a_q| = C_Q: 2r(J) = d(1) ≤ Σ_q |a_q| d(q) ≤ 2C_Q max_q c_q(J), and
c_q(J) ≤ 1 + ε_J. ∎

**Lemma 8 (Λ on intervals) [proved].** (a) Λ[W] is connected for every interval W of at least M integers. (b) If Q contains
an even number, Λ[W] contains a closed walk of odd length (so it is not bipartite) for every interval W of at least 2R
integers.

Proof. (a) Let M₊ := Σ_{a_q>0} a_q q and M₋ := Σ_{a_q<0} |a_q| q, so M₊ − M₋ = 1 and M₊ + M₋ = M. Let W = [u,v] and
x, x+1 ∈ W. Taking first the steps +q (a_q times, a_q > 0) and then the steps −q (|a_q| times, a_q < 0) walks in Λ from x to
x+1 inside [x, x+M₊]; taking the negative steps first walks inside [x−M₋, x+1]. If neither walk stays in W, then
x + M₊ ≥ v+1 and x − M₋ ≤ u−1, so M ≥ v − u + 2 > |W|. Hence for |W| ≥ M consecutive integers of W are joined in Λ[W].
(b) Let q_e ∈ Q be even and q_o ∈ Q odd (it exists as gcd(Q) = 1), N := q_e + q_o ≤ 2R and g := gcd(q_e, q_o), which is
odd. On [0, N−1] put T(p) := p + q_e if p < q_o and T(p) := p − q_o otherwise; T(p) ≡ p + q_e (mod N), T maps [0,N−1] to
itself, and each step p → T(p) is an edge of Λ. The T-orbit of 0 has N/g elements; going once around it uses α steps +q_e
and β' steps −q_o with α q_e = β' q_o and α + β' = N/g, so α = q_o/g, β' = q_e/g, and N/g = q_o/g + q_e/g is odd (q_o/g odd,
q_e/g even). This closed walk of odd length lies in Λ[[0,N−1]]; translate it into W. ∎

## 4. Main theorem

**Theorem 9 [proved].** Let Γ, Δ, π, S be as in §1 (Γ/Δ ≅ Z, Δ finite, S a finite symmetric generating set).
(i) If |⟨S ∩ Δ⟩| is even, then P = {1, 2, 3, …}.
(ii) If |Δ| is even and some s ∈ S has π(s) even, then [ℓ*, ∞) ⊆ P, where ℓ* := N + (N+1)·max(M, 2R) and
N := 3σ_Q·C_Q·(1+σ_Q)·(ℓ₁−1) + 2σ_Q (ℓ₁ from Lemma 4, M and C_Q from §1).
(iii) If |Δ| is odd, or every s ∈ S has π(s) odd, then P contains no odd number.
Consequently gcd(P) = 1 iff |Δ| is even and some s ∈ S has π(s) even. In particular, if |Δ| is even and Cay(Γ,S) is not
bipartite, then gcd(P) = 1, and even P ⊇ [ℓ*, ∞).

*Proof of (i).* Suppose some slab Σ_ℓ has no perfect matching. By Lemma 3(d), D ≠ ∅, so there is a D-cluster J. By Lemma 2(a),
H ≤ W(J,n), so |H| divides h_J, which is odd by Lemma 3(c). This contradicts |H| even. ∎

*Proof of (iii).* If |Δ| is odd and ℓ is odd, Σ_ℓ has mℓ vertices, an odd number. If every π(s) is odd, the levels of odd and
of even index are the two classes of a proper 2-colouring of G; for odd ℓ they have m(ℓ+1)/2 ≠ m(ℓ−1)/2 vertices in Σ_ℓ,
and a bipartite graph with unequal classes has no perfect matching. ∎

*Proof of (ii).* By (i) we may assume |H| odd. So either S_0 = ∅ (H = 1), or S_0 ≠ ∅ and then |H| ≥ 3 (as 1 ∉ S). Note also:
if S_0 = ∅, the generator of even level has π(s) ≠ 0, so Q contains an even number, and |Q| ≥ 2 (Q = {1} would make every
level odd). Let ℓ ≥ ℓ* and suppose ℓ ∉ P; we use the notation of Lemmas 3 and 6 for Σ_ℓ.

Step 1 (few bad clusters, each of bounded size). Call J ∈ 𝒥 *bad* if h_J ≥ 3 or |J| ≥ 2.
* By (C3), each J with h_J ≥ 3 contributes at least 2|Q|·(2/3) to the left side, so there are at most 3σ_Q/(2|Q|) ≤ 3σ_Q/2
  of them.
* If J is bad with h_J = 1, then |H| divides h_J (Lemma 2(a)), so S_0 = ∅ and |Q| ≥ 2, and |J| ≥ 2. Then ε_J ≥ 1: otherwise
  c_q(J) = 1 for all q ∈ Q, i.e. every n ∈ J ∖ {max J} has n+q ∈ J for all q ∈ Q; take q₁ < q₂ in Q and y := max(J ∖ {max J});
  y+q₁ and y+q₂ lie in J and exceed y, so both equal max J, which is absurd. By (C3), Σ_J ε_J ≤ σ_Q, so there are at most σ_Q
  such clusters.
So there are at most 3σ_Q bad clusters. Every J ∈ 𝒥 has ε_J ≤ σ_Q (by (C3)), hence at most C_Q(1+σ_Q) runs (Lemma 7), each of
length ≤ ℓ₁ − 1 (Lemma 4; m is even), so |J| ≤ C_Q(1+σ_Q)(ℓ₁−1). Finally, by (C3) at most 2σ_Q levels a ∈ I_A have β(a) ≥ 1.
Let 𝔅 be the union of all bad clusters and of all a ∈ I_A with β(a) ≥ 1. Then |𝔅| ≤ N.

Step 2 (a long good interval). [1,ℓ] ∖ 𝔅 is the union of at most N+1 intervals of total length ≥ ℓ − N ≥ (N+1)·max(M, 2R).
So it contains an interval W with |W| ≥ max(M, 2R). By construction: every n ∈ W ∩ I_D forms a D-cluster {n} by itself
(with h_{{n}} = 1), and every a ∈ W ∩ I_A has β(a) = 0, i.e. all its (2|Q|) Λ-neighbours are D-levels.

Step 3 (no C-levels in W). Let c ∈ W ∩ I_C and n ∈ W with |n − c| ∈ Q. If n ∈ I_D, then c ∈ I_D ∪ I_A by Lemma 3(b), which is
false. If n ∈ I_A, then β(n) = 0, so all Λ-neighbours of n are D-levels, but c is not. So n ∈ I_C. By Lemma 8(a), Λ[W] is
connected, hence W ⊆ I_C. As |W| ≥ R, this contradicts Lemma 5. So W ⊆ I_D ∪ I_A.

Step 4 (Λ[W] is bipartite). By Step 2, no two D-levels of W are Λ-adjacent (they would be in the same D-cluster, which would then
not be a singleton), and no A-level of W has an A-level (or any non-D level) as a Λ-neighbour. So every edge of Λ[W] joins
W ∩ I_D to W ∩ I_A.
* If S_0 = ∅, then Q contains an even number and |W| ≥ 2R, so Λ[W] contains a closed walk of odd length (Lemma 8(b)):
  contradiction.
* If S_0 ≠ ∅, then |H| ≥ 3 divides every h_J, so every D-cluster is bad and W ∩ I_D = ∅; so W ⊆ I_A. Let a := min W and
  q := min Q; a + q ∈ W (|W| ≥ 2R > q) is a Λ-neighbour of a that is not a D-level, so β(a) ≥ 1, contradicting a ∉ 𝔅.

Hence every ℓ ≥ ℓ* lies in P. The "consequently" part: under the hypotheses of (ii), P is cofinite, so gcd(P) = 1; otherwise
(iii) gives P ⊆ 2Z, and P ≠ ∅ (Lemma 1), so gcd(P) is even. The last sentence follows from §1 (not bipartite ⇒ not LP). ∎

Remarks. (1) The bound ℓ* is explicit but crude (no attempt was made to optimise it); in all examples computed, the least odd
element of P is at most 17 (§7). (2) The proof shows that, away from boundedly many levels, a long slab without a perfect
matching would have to look like a proper 2-colouring of the level graph Λ by D-levels and A-levels (Step 4). Such a colouring
exists on long intervals exactly when every element of Q is odd; this is the level-parity obstruction of (iii), and no other
obstruction survives on long slabs. (3) The proof never uses the surplus condition of the Gallai–Edmonds theorem
(Lovász–Plummer 3.2.1(c)); (a), (e) and the definitions of D, A suffice.

## 5. Range one: an exact formula

**Corollary 10 [proved].** Suppose π(S) ⊆ {−1, 0, 1} and S ∩ Δ ≠ ∅ (Δ finite, of any order). Then
P = {ℓ ≥ 1 : ℓ is even, or |W([1,ℓ],1)| is even}.
The subgroups W([1,ℓ],1) increase with ℓ and equal Δ for ℓ ≥ ℓ₁. So if |Δ| is even, P ⊇ [ℓ₁, ∞), and the least odd element of P
is the least odd ℓ for which the loop group W([1,ℓ],1) has even order. Equivalently (Lemma 2(c)): for odd ℓ, the slab Σ_ℓ has a
perfect matching iff its components have even order.

Proof. Here Q = {1}, σ_Q = 1, and Λ[[1,ℓ]] is the path 1 − 2 − ⋯ − ℓ. Even ℓ lie in P by Lemma 1(i). If ℓ and |W([1,ℓ],1)| are
odd, every component of Σ_ℓ = G_{[1,ℓ]} has |W([1,ℓ],1)|·ℓ vertices (Lemma 2(c)), an odd number, so ℓ ∉ P. Conversely, let
ℓ ∉ P. If |H| is even, Theorem 9(i) gives a contradiction; so |H| is odd, hence |H| ≥ 3 (S_0 ≠ ∅, 1 ∉ S), and every h_J ≥ 3.
By (C3) with |Q| = σ_Q = 1, 2·(2/3)·|𝒥| ≤ 2, so |𝒥| ≤ 1; and |𝒥| ≥ 1 since D ≠ ∅ (Lemma 3(d)). By (C2),
0 < 1/h_J − |I_A|, so I_A = ∅. By Lemma 3(b), I_D is then a union of components of the path Λ[[1,ℓ]], so I_D = [1,ℓ] is the
unique D-cluster, and by Lemma 3(c) both h_{[1,ℓ]} = |W([1,ℓ],1)| and ℓ are odd. The last statements follow from Lemma 2(a) and
Lemma 4 (W([1,ℓ],1) = W([0,ℓ−1],0) by translation). ∎

Example (B's Remark 4.4): Γ = Z × A₄, S = {(±1, c), (0, c'^{±1})}, c = (0 1 2), c' = (1 2 3). Here H = ⟨c'⟩ ≅ C₃, so
W([1,1],1) = H has odd order and 1 ∉ P. The word (1,c)·(0,c')·(1,c)^{-1} stays in levels {1, 2} and has value c c' c^{-1} =
(2 0 3), and ⟨(1 2 3), (2 0 3)⟩ = A₄ (a subgroup of A₄ containing two different subgroups of order 3 has order divisible by
3 and larger than 3, and A₄ has no subgroup of order 6). So W([1,2],1) = A₄ and P = {2, 3, 4, …}, in agreement with B
(P ⊇ {2,…,7}) and the exact recomputation of the hostile audit (P ∩ [1,7] = [2,7]).

### 5.1 The planning sketch, checked step by step

The task came with a plan (a plan, not a proof). Each of its steps is checked here; the proofs above use none of them beyond
what is proved there.

*Range one.*
1. "If H = ⟨S ∩ Δ⟩ has even order, then 1 ∈ P." Correct. Σ_1 is the disjoint union of the graphs induced on the cosets
   xH ⊆ L_1, each isomorphic to Cay(H, S_0) via h ↦ xh; these are connected, vertex-transitive and of even order, hence have
   perfect matchings (Gallai–Edmonds: D is invariant under all automorphisms, so D = ∅ or D = V, and D = V would make the
   connected graph factor-critical, hence of odd order). With Lemma 1(ii), P = {1, 2, 3, …}; Theorem 9(i) gives this in every
   range.
2. "If S ∩ Δ = ∅, the level parity is a proper 2-colouring." Correct: then π(S) = {±1}, Cay(Γ,S) is bipartite, P ⊆ 2Z
   (Theorem 9(iii)), and for |Δ| even an FIID perfect matching comes from [BKS].
3. "If |H| is odd and ≥ 3, the H-cosets in a level are factor-critical blocks." Correct (by the argument in item 1, a
   connected vertex-transitive graph of odd order has D = V), but not needed.
4. "Every even ℓ is in P, by Δ-homogeneity." Correct; Lemma 1(i) with q = 1 gives it directly (for s ∈ S_1, x ↦ xs maps
   L_{2i−1} bijectively onto L_{2i}).
5. "An odd ℓ ∈ P needs a gadget: one block exposes three vertices, Hall's theorem for the rest; Z × A₄ has 3 ∈ P." Not used.
   Corollary 10 replaces it by an exact criterion: an odd ℓ lies in P iff W([1,ℓ],1) has even order, i.e. iff the components
   of Σ_ℓ have even order. When that order is odd no gadget can exist (parity), and when it is even, Gallai–Edmonds with (C3)
   gives a perfect matching without any construction. In Z × A₄, 3 ∈ P because W([1,2],1) = A₄ has even order. As stated,
   "Hall for the rest" would need a bipartite structure that the rest of the slab lacks (each block Cay(H, S_0), |H| odd ≥ 3,
   contains an odd cycle); this gap is moot. The plan's risk (forced partners when S_1 is a single pair) does not arise.

*General range.*
6. "Gallai–Edmonds sets of long slabs are unions of whole levels (Δ acts simply transitively on each level by
   automorphisms)." Correct: Lemma 3(a).
7. "An involution δ ∈ Δ pairs the odd D-components." Correct (an involution acts freely, so it fixes no component of odd
   order), but too weak for the proof. What is used is the exact orbit structure: the D-components over a D-cluster J form a
   single Δ-orbit of size m/h_J, and the stabiliser in Δ of each has odd order h_J (Lemmas 2(c), 3(c)). This is what gives
   the deficiency formula (C2) and the identity (C1).
8. "Bounded deficiency via a periodic perfect matching from a finite even-order Cayley quotient." Correct, with one
   precaution. Let N be a multiple of the order of the automorphism δ ↦ γ₁δγ₁^{-1} of Δ with N > 2R. Then γ₁^N is central,
   Γ/⟨γ₁^N⟩ has even order mN, and its Cayley graph with respect to the image of S is simple (distinct elements of S stay
   distinct and ≠ 1, as N > 2R), connected and vertex-transitive, so it has a perfect matching. Its lift is an N-periodic
   perfect matching of G, whose restriction to Σ_ℓ shows def(Σ_ℓ) ≤ 2Rm. Not used: (C3) gives def(Σ_ℓ) ≤ m·σ_Q/|Q| directly,
   together with the finer information that drives the proof.
9. "Show that positive deficiency on all long slabs of a residue class forces a proper 2-colouring." Proved in a stronger,
   single-slab form: one slab Σ_ℓ with ℓ ≥ ℓ* and no perfect matching already gives a contradiction (Theorem 9(ii), Steps
   1–4). The plan's "D and C levels never at a difference in π(S)" is Lemma 3(b), and "def = c(D) − |A| bounded" becomes the
   exact identity (C1)/(C3). Two ingredients not in the plan were needed: Lemma 4 (for |Δ| even, D-clusters contain no ℓ₁
   consecutive levels) and Lemma 5 (R consecutive C-levels would split the slab into two parts, one of which carries a
   Tutte barrier that persists in all longer slabs, making P finite). The 2-colouring is of Λ on a long interval of
   ordinary levels, not of G; and when S ∩ Δ ≠ ∅ the contradiction is different (that interval would consist of A-levels
   whose Λ-neighbours are not all D-levels).
10. "Alternative: a generalized flexibility criterion" and "if the general case does not close, the smallest missing lemma
    or a certified counterexample". Not needed.

The plan's main risk, that barriers at the slab ends might make gcd(P) > 1, does not materialise. End barriers do occur
(§7, N4: ℓ = 11–15), but (C3) with Lemmas 4 and 7 bounds their number and size, and Lemma 5 rules out a long stretch of
C-levels.

## 6. Consequence for question (a): two-ended groups

**Corollary 11 [proved, given the cited results].** Let Γ be a finitely generated two-ended group and S a finite symmetric
generating set. Then Cay(Γ,S) has an FIID perfect matching iff Γ has no finite normal subgroup of odd order with quotient
isomorphic to Z (equivalently, Γ is not isomorphic to Z ⋉ Δ' with Δ' finite of odd order). In particular, whether a two-ended
Cayley graph has an FIID perfect matching does not depend on the generating set.

Proof. By [SW], Γ has a finite normal subgroup Δ with Γ/Δ ≅ D_∞ or Γ/Δ ≅ Z.

*Γ/Δ ≅ D_∞.* By [B4.2] every Cayley graph of Γ has an FIID perfect matching. And Γ has no finite normal subgroup Δ' with
Γ/Δ' ≅ Z: otherwise every torsion element of Γ lies in Δ' (Z is torsion-free); but each of the infinitely many reflections of
D_∞ has torsion preimages (the square of a preimage lies in Δ), so Γ has infinitely many torsion elements.

*Γ/Δ ≅ Z, with quotient map π.* Elements outside Δ map to non-zero integers, so Δ is exactly the set of torsion elements of Γ;
hence Δ is the only finite normal subgroup of Γ with quotient Z (any such subgroup equals the torsion set), and Γ ≅ Z ⋉ Δ'
with Δ' finite forces Δ' ≅ Δ.
* |Δ| odd: no Cayley graph of Γ has an FIID perfect matching ([B4.1]), and Γ has a finite normal subgroup of odd order with
  quotient Z.
* |Δ| even and some s ∈ S has π(s) even: gcd(P) = 1 (Theorem 9), so Cay(Γ,S) has an FIID perfect matching ([B4.3]).
* |Δ| even and every s ∈ S has π(s) odd: Cay(Γ,S) is bipartite (§1), and Γ is not Z ⋉ Δ' with |Δ'| odd (Δ' ≅ Δ has even
  order), so Cay(Γ,S) has an FIID perfect matching by [BKS].
In the last two cases the only candidate (Δ) has even order, so Γ has no finite normal subgroup of odd order with quotient Z. ∎

So, for two-ended groups, the answer to (a) is: the Cayley graphs without an FIID perfect matching are exactly all Cayley
graphs of the groups Z ⋉ Δ with |Δ| odd. This is what B's Remark 4.4 conjectured ("the exceptions would be exactly the Cayley
graphs of the groups with a finite normal subgroup of odd order and quotient Z").

**Corollary 12 (Borel version) [proved, given the cited results].** Let Γ be a finitely generated two-ended group with no finite
normal subgroup of odd order and quotient Z, and S a finite symmetric generating set. Then for every free Borel action of Γ on a
standard Borel space X, the Schreier graph 𝒢 (edges {x, s·x}, s ∈ S) has a Borel perfect matching. (Conversely, if Γ ≅ Z ⋉ Δ with
|Δ| odd, the free part of the Bernoulli shift is a free Borel action without even a measurable perfect matching, by [B4.1].)

Proof. Fix a Borel linear order on X. For x ∈ X the map g ↦ g·x is a graph isomorphism from the "left" Cayley graph (edges
{g, sg}) onto the component of x (freeness), and g ↦ g^{-1} is an isomorphism from the left Cayley graph onto G = Cay(Γ,S),
mapping π^{-1}(I) onto π^{-1}(−I).
*Γ/Δ ≅ D_∞.* As in the proof of [B4.2], some s ∈ S has finite even order 2k. If k = 1 the edges {x, s·x} form a Borel perfect
matching; if k ≥ 2 the ⟨s⟩-orbits are 2k-cycles of 𝒢, and choosing on each the perfect matching that contains {y, s·y} for the
least point y of the cycle is Borel.
*Γ/Δ ≅ Z and every π(s) odd.* Then |Δ| is even (Δ is the unique candidate, see the proof of Corollary 11), Cay(Γ,S) is bipartite
(level parity), and [BKS, Lemma 9.1(ii)] applies.
*Γ/Δ ≅ Z and some π(s) even.* |Δ| is even, so by Theorem 9 there is L₀ with [L₀, ∞) ⊆ P. Let Y := X/Δ (the space of Δ-orbits,
standard Borel since Δ is finite) and T(Δx) := Δγ₁x, a Borel bijection of Y (Δγ₁ = γ₁Δ), aperiodic because the action is free
and π(γ₁^k) = k ≠ 0 for k ≠ 0. By [KST] there is a Borel set Z ⊆ Y, maximal with the property that distinct points of Z in a
T-orbit are at T-distance ≥ L₀. Maximality gives: Z meets every T-orbit, is unbounded in both directions in it, and consecutive
points of Z in an orbit are at T-distance in [L₀, 2L₀−1] (if z, T^k z ∈ Z are consecutive with k ≥ 2L₀, then T^{L₀} z could be
added). For consecutive z, T^k z ∈ Z, the union X_z of the Δ-orbits T z, …, T^k z induces in 𝒢 a copy of the slab Σ_k: with x ∈ z,
X_z = π^{-1}([1,k])·x; the inverse of g ↦ g·x maps it onto π^{-1}([1,k]) in the left Cayley graph, and g ↦ g^{-1} maps this onto
π^{-1}([−k,−1]) ⊆ Γ, and G_{[−k,−1]} ≅ Σ_k by (F3). As k ≥ L₀,
this finite graph has a perfect matching; take the lexicographically least one (for the Borel order). The sets X_z partition X,
and the union of the chosen matchings is a Borel perfect matching of 𝒢. ∎

(Grebík–Rozhoň, arXiv:2103.14112, Thm 1.2, show BOREL = MEASURE = fiid = BAIRE for LCL problems on oriented lines; Corollary 12
is consistent with that picture, but the direct marker argument above suffices.)

## 7. Numerics (evidence only; the theorem does not depend on them)

All scripts are in `code_E/` and use the library `code_E/slabs_E.py`. Groups Δ: C2, C4, V4, C6, S3, C8, C2×C4, D4, Q8, C2³,
C10, D5, A4, D6, C12, Dic3, C2×C6, C3×S3, S4, C2×A4, C7×C2 (permutation generators; orders ≤ 24 are used),
Γ = Z ⋉_φ Δ with φ a random automorphism (all automorphisms enumerated by brute force), multiplication
(n,d)(n',d') = (n+n', φ^{-n'}(d)d'). Perfect matchings are detected by random Tutte matrices modulo p = 2147483629: a non-zero
determinant certifies a perfect matching; "no" answers are probabilistic unless an exact barrier is produced.

* N1 (`check_identity.py 11 60 4 16`): 60 random generating sets with levels up to 4 and slabs ℓ ≤ 16; for each of the 192
  slabs without a perfect matching: the Gallai–Edmonds level word was computed (from random Tutte ranks of Σ_ℓ and of Σ_ℓ minus
  one vertex per level, so the classification is evidence, not a certificate); the deficiency is certified exactly, because
  the barrier A gives odd(Σ_ℓ − A) − |A| ≤ def ≤ |V| − rank and the two ends agree; every D-component has order h_J|J| and is
  odd; and (C1), (C2), (C3) hold in exact rational arithmetic. (C3) is tight in 11 slabs. Run time 264 s
  (`out_check_identity.txt`).
* N2 (`check_range_one.py`): range-one generating sets (1–2 generators of level 0, drawn among the elements of odd order ≠ 1, so
  that Theorem 9(i) rarely applies, and 1–2 generators of level 1); for every ℓ ≤ LMAX the formula of Corollary 10 is certified
  in both directions: an explicit perfect matching (Edmonds' blossom algorithm, each pair checked to be an edge), or all
  components of the slab of odd order |W([1,ℓ],1)|·ℓ. Run `check_range_one.py 7 10 15` (`out_range_one.txt`): 130 generating
  sets (15 of them with |H| even), 1950 slabs ℓ ≤ 15, 1835 explicit perfect matchings and 115 slabs with all components odd, no
  exception; the least ℓ with W([1,ℓ],1) = Δ was 1, 2, 3 in 5, 105, 20 cases.
* N3 (`explore_odd.py`): random S (2–4 generators before symmetrising, levels in [0,R], level-0 generators of odd order ≠ 1) for
  every group above with an admissible generating set; the smallest odd ℓ ∈ P is searched up to LMAX (only odd ℓ are tested;
  a "yes" is a certificate). Runs (seed, per group, R, LMAX) → (non-bipartite, bipartite non-LP, LP) examples and the histogram of
  the least odd ℓ ∈ P over the non-LP examples:
  - (1, 6, 2, 21) → (77, 31, 18), {1: 1, 3: 107} (`out_explore_seed1.txt`, 4 s);
  - (2, 25, 3, 25) → (294, 100, 131), {1: 4, 3: 247, 5: 141, 9: 2} (`out_explore_seed2.txt`, 91 s);
  - (3, 25, 5, 31) → (306, 110, 109), {1: 1, 3: 113, 5: 183, 7: 85, 9: 30, 11: 2, 17: 2} (`out_explore_seed3.txt`, 165 s).
  So all 918 non-LP examples have an odd ℓ ∈ P, and none of the 258 LP examples has one (as Theorem 9(iii) forces). The slowest
  examples (least odd ℓ = 17) have Δ = A4, Q = {4, 5}.
* N4 (`ge_patterns.py`, `out_ge_patterns.txt`): Gallai–Edmonds level words (exact barrier certificate = deficiency in every
  line) for Δ = A4, φ of order 2, S = {(±4, ·), (±5, ·)}:
  ℓ = 1–4: all D (singleton clusters, h = 1); ℓ = 5, 6, 7: CDDDC, CCDDCC, CCCDCCC; ℓ = 8: perfect matching; ℓ = 9: all D, one
  cluster [1,9] with h = 3 (odd components of order 27, deficiency 4); ℓ = 10: perfect matching; ℓ = 11, …, 15: DDCCAAACCDD,
  DDDCAAAACDDD, DDDDAAAAADDDD, CDDDCAAAACDDDC, CCDDCCAAACCDDCC (singleton D-clusters with h = 1 near the two ends, A-levels
  in the middle); ℓ = 16, 17: perfect matchings. This is the picture behind the proof: all defects sit where λ > 0 (near the
  boundary) or in a cluster with h_J ≥ 3, and their number is capped by (C3). No word contains R = 5 consecutive C's (Lemma 5).
* N5 (B's sample). `two_ended_slabs_B_copy.py` and `za4_slabs_exact_hostileB_copy.py` are byte-identical copies of
  `code_B/two_ended_slabs.py` and `code_hostile_B/za4_slabs_exact.py` (the hostile script still imports the original `code_B`
  file, read-only). Rerun from `code_E/`, they reproduce their recorded outputs: 201/201 non-bipartite examples with
  gcd(P ∩ [1,7]) = 1, 27 not covered by earlier results, "75 of the 159 bipartite ones have gcd(P) = 1"
  (`out_B_two_ended_slabs_copy.txt`, 3 s); and the exact Z × A₄ certificates, P ∩ [1,7] = [2,7], with exact agreement on the
  27 uncovered examples (`out_hostileB_za4_exact_copy.txt`). `check_B_sample.py 41` regenerates B's 360 examples (same seed and
  random-number sequence, so B's randomized P ∩ [1,7] is reproduced) and tests Theorem 9 on each: the 84 LP examples have no odd
  ℓ ∈ P (every edge of the odd slabs joins levels of different parity); each of the other 276 (201 non-bipartite, 75 bipartite
  without level parity) has an odd ℓ ∈ P certified by an explicit perfect matching, the least being 1, 3, 5 in 3, 263, 10 cases.
  So B's 75 bipartite examples with gcd(P) = 1, recorded without explanation, are exactly the bipartite examples without level
  parity, as Theorem 9 predicts. On B's range-one examples, the odd-ℓ form of Corollary 10 is certified for all 48 odd slabs
  with ℓ ≤ 7: 36 explicit perfect matchings, and 12 slabs whose components all have odd order
  (`out_check_B_sample.txt`, 3 s).

## 8. Literature and novelty

Sources checked (abstracts and the relevant sections; nothing downloaded into the repository):

* Bowen–Kun–Sabok, arXiv:2106.01988v2. Thm 1.4 (quoted in §1) is for bipartite Cayley graphs only. In §9, Lemma 9.1(i) (|Δ|
  odd: no measurable perfect matching for free totally ergodic actions) is stated for bipartite S, but its proof (cut parity
  plus total ergodicity) does not use bipartiteness; this is B's Prop 4.1. Lemma 9.1(ii) (|Δ| even, bipartite: a Borel perfect
  matching for every free Borel action) is proved by blocks and gaps and Hall's condition on the gaps (Claims 9.3–9.6). It uses
  bipartiteness essentially: the bipartition of Δ (Claim 9.3), Hall's theorem, and a finite bipartite regular quotient
  (Claim 9.5). Lemma 9.1(ii) was checked line by line in `audit_hostile_E.md` §7.3: statement correct, proof correct after the
  minor repairs R1–R5 listed there. Prop 9.7 handles D_∞ through a generator of even order. For the non-bipartite case BKS
  only say that it "is much more technical" and cite Csóka–Lippner (non-amenable). Question 1.5 asks about one-ended graphs.
* Csóka–Lippner, Groups Geom. Dyn. 2017: every non-amenable Cayley graph has an FIID perfect matching, and every Cayley graph has
  an invariant random perfect matching. Two-ended groups are amenable, so they are not covered.
* Lyons–Nazarov, Europ. J. Combin. 2011: bipartite Cayley graphs of non-amenable groups; they note the Z obstruction.
* Kastner–Lyons, arXiv:2310.20047 (v3): Baire measurable perfect matchings for Schreier graphs of non-amenable groups, through
  Tutte-type conditions. In an accompanying talk the conjecture is stated only for groups that are not two-ended.
* Murray, arXiv:2612.10338 (Dec 2026): Borel |S|-edge-colourings of bipartite Schreier graphs of two-ended groups when S
  contains an element of finite order; for Z ⋉ Δ with |Δ| even this requires S ∩ Δ ≠ ∅. Bipartite only; no Gallai–Edmonds
  argument. (One search summary claimed "Gallai–Edmonds slab decompositions" for this paper; the full text has none.)
* Weilacher, "Borel edge colorings for finite-dimensional groups" (Israel J. Math. 2024): abelian groups (Thm 2), the Baire
  obstruction for Δ × Z (Prop 1), and finite extensions with a class-1 Cayley graph on S ∩ N (Cor 2). This covers some
  non-bipartite two-ended Cayley graphs, but not, e.g., B's Z × A₄ example (hostile audit B, §3.1).
* Grebík–Rozhoň, arXiv:2103.14112, Thm 1.2: for LCL problems on oriented lines, BOREL = MEASURE = fiid = BAIRE, and membership is
  decidable (PSPACE-complete). B's slab criterion is the corresponding flexibility condition for perfect matchings of a
  two-ended Cayley graph. Theorem 9 computes that criterion: it holds iff S has no level parity, given |Δ| even.
* Lovász–Plummer, *Matching Theory*, Thm 3.2.1 (Gallai–Edmonds). Combining Gallai–Edmonds with a transitive automorphism group
  is the classical route to perfect matchings in finite vertex-transitive graphs: D, A, C are invariant, so D = ∅ or D = V. The
  slabs are not vertex-transitive (they have boundary). The new ingredients are the level-transitive version (loop groups h_J),
  the exact counting identity (C1) on the level graph, and the splitting lemma, which uses only that P is infinite.

Search terms used (web): "factor of iid perfect matching two-ended group Cayley graph non-bipartite virtually cyclic";
"measurable perfect matching Borel Schreier graph two-ended group non-bipartite Gallai-Edmonds slab"; "Lyons Nazarov question
factor of iid perfect matching non-bipartite amenable Cayley graph 2025 2026 two-ended Z semidirect finite group";
"Grebík Rozhoň LCL problems on oriented paths flexibility". The hits were the papers above plus surveys and talks (Kun,
Winter School 2025; Abért's question list), all of which treat only the bipartite two-ended case.

Verdict. No proof of Theorem 9, of B's conjecture, or of Corollary 11 / 12 was found. Before this file, the non-bipartite
two-ended case of question (a) was known only in special cases: abelian Γ (Weilacher), Weilacher Cor 2, the sub-Cayley-graph
criteria of constructor A, and B's numerically certified examples. Corollary 10 (range one) is elementary given Lemmas 2–3 and
Lemma 6, and was not found either. The method (Gallai–Edmonds on finite slabs, made rigid by the transitive Δ-action on levels,
plus a double count on the level graph) also appears new. Caveat: this verdict rests on a short targeted search (four web
searches and the papers above), not an exhaustive one.

## 9. Steps an auditor should attack hardest

1. Lemma 6, identity (C1): the double count of the ordered pairs (D-level, Λ-neighbour), the use of Lemma 3(b) (no D-level has
   a C-level as a Λ-neighbour inside the slab), the definitions of ε_J and β(a), and the boundary term λ.
2. Lemma 5 (splitting): the neighbour analysis at the cut (why every neighbour of a bottom D-component outside it is in A_B,
   in every longer slab), the top case via the shifted slab, and the use of "P infinite" (Lemma 1(iii)).
3. Lemma 3(a),(c): that the Gallai–Edmonds sets are unions of levels and that the D-components are full components of G_J,
   so that their orders are h_J|J| with h_J the order of the loop group; oddness of h_J from factor-criticality.
4. Theorem 9(ii), Steps 3–4: C-propagation inside W needs β(a) = 0 at every A-level of W; the bipartition of Λ[W]; the case
   S_0 ≠ ∅ (every D-cluster is bad); the case distinction |H| even / H = 1 / |H| ≥ 3.
5. Lemma 4 (the conjugation trick, with j chosen uniformly in δ) and Lemma 7 (the subadditivity of d(k) = |J Δ (J+k)|).
6. Corollary 11: uniqueness of Δ (the torsion set), exclusion of the D_∞ case, and the exact hypotheses of [BKS] Thm 1.4 and of
   B's Props 4.1–4.3. The level-parity case rests entirely on [BKS]. Its proof (Lemma 9.1(ii)) writes "γ ∈ Σ" for an element of
   level 1, but the matchings there are induced by an arbitrary σ ∈ Σ of positive level l, and the Hall argument on the gaps
   uses only the quotient line; checked line by line in `audit_hostile_E.md` §7.3: statement correct, proof correct after the
   minor repairs R1–R5 listed there.
7. Corollary 12: the identification of the union of the Δ-orbits T z, …, T^k z with a slab Σ_k (left vs right Cayley graphs,
   sign of the levels), and the gap bounds for a Borel maximal L₀-discrete set.

## 10. Files

* `code_E/slabs_E.py` — library: finite permutation groups, automorphisms, Z ⋉_φ Δ, generation test, bipartiteness test
  (characters f(n,d) = an + χ(d)), slab graphs, Tutte ranks mod p, Gallai–Edmonds level words with exact barrier certificates,
  loop groups, explicit perfect matchings (Edmonds' blossom algorithm, adapted from `code_hostile_B/za4_slabs_exact.py`).
* `code_E/explore_odd.py` — N3. `code_E/ge_patterns.py` — N4. `code_E/check_identity.py` — N1. `code_E/check_range_one.py` — N2.
  `code_E/check_B_sample.py` — N5.
* `code_E/two_ended_slabs_B_copy.py`, `code_E/za4_slabs_exact_hostileB_copy.py` — unmodified copies of B's script and of the
  hostile audit's exact script (N5); the originals were not modified.
* Logs: `code_E/out_*.txt`.
Run with `PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 <script> <args>` from `code_E/`.
