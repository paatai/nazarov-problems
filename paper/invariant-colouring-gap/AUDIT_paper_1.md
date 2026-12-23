Curated by Paata Ivanisvili

# AUDIT_paper_1 — `paper/invariant-colouring-gap/main.tex` (N194), auditor 1

Object: `main.tex`, md5 50b8b45edff4f80c8b7db72b9d944b7f (checked before and after the audit), 631 lines, 15 pages; `main.pdf` (md5 9a3c60507b2d3b1bd6410ee8238663d8) has the same text as a fresh compilation.
Audit: 21 December 2026, 14:45–15:15 PT. No other `AUDIT_paper_*` file was read. For context and pointers to the literature I read `targets/invariant-colouring-gap/AUDIT.md` and `audit_hostile_A.md`; the constructor's report, the blind reconstruction and
their programs were not opened. `main.tex` was not edited; no git command that writes was used.

## 1. Overall verdict

**ACCEPT WITH FIXES.** FATAL: 0. MAJOR: 0. MINOR: 6 (F1–F6 in Section 3).

I re-derived every numbered statement from the definitions and found no error in any theorem and no gap in the proof of any theorem. Two sentences are false as literally written (F1: Lemma 7.1 for a cycle with chords; F2: a side remark in Section 9 for
actions that are not free); neither is used in that generality. The other four fixes add a missing hypothesis, range or convention. The fixes consist of seven replacements. They were applied to a scratch copy: each old text occurs exactly once in the
source, and the result compiles to 15 pages without warnings. The same changes are in `code_audit1/fixes.diff` (tested: `patch -p1 main.tex < code_audit1/fixes.diff`).

## 2. Verdict for every numbered statement

| Statement | Verdict | Comment |
|---|---|---|
| Theorem 1.1 | CORRECT | from Theorem 3.1, Lemma 2.1(a), (f) |
| Corollary 1.2 | CORRECT | pair (3, c+1); the question is quoted correctly |
| Theorem 1.3 (a), (b), (c) | CORRECT | F6 concerns only the comment after it (right-angled Artin groups) |
| Theorem 1.4 (a), (b), (c) | CORRECT | (a) also for actions of F_2 as a semigroup |
| Corollary 1.5 | CORRECT | Question 4.3 C of Bergelson–McCutcheon is really answered |
| Theorem 1.6 | CORRECT | same definition of "periodic" as in the source |
| Theorem 1.7 | CORRECT | new combination, re-derived completely in Section 4 below |
| (1.1) | CORRECT | |
| Lemma 2.1 (a)–(f) | CORRECT | with the convention of F5 for infinite S |
| Lemma 2.2 | CORRECT | also if β has finite order; the bound \|I\| ≤ c is attained |
| (3.1), Theorem 3.1 | CORRECT | all 3 ≤ k ≤ K, including k = 3 and k = K |
| Lemma 3.2 (a), (b), (3.2) | CORRECT | k ≥ 3 is needed; Z may be empty, bounded or unbounded on either side |
| Facts (i), (ii), (3.3) | CORRECT | |
| Lemma 3.3 | CORRECT | |
| (3.4), (3.5), the three kinds of edges | CORRECT | |
| Remark 3.4 | CORRECT | |
| Lemma 4.1; Examples | CORRECT | Examples: F6 |
| Section 5.2, definitions and conventions | CORRECT | compared with page images of the authors' preprint |
| Proposition 5.1 | CORRECT | |
| Lemma 7.1 | CORRECT WITH FIX F1 | false for cycles with chords; correct where it is used |
| Lemma 8.1 | CORRECT | the bound K − 2 is attained |
| Theorem 8.2 | CORRECT | |
| Theorem 8.3, (8.1), (8.2), sentence after it | CORRECT | n ≥ 2 is necessary; see F4 for the introduction |
| Theorem 8.4 | CORRECT | |
| Remark 8.5 | CORRECT | Lemmas 2 and 3 of [Fer] are described correctly |
| Proposition 9.1 | CORRECT WITH FIX F3 | Y must be non-empty |
| Proposition 9.2 | CORRECT | the text after it: F2 |
| Section 10, statements inside (1)–(5) | CORRECT | K_{3,3} checked: 1 ≤ w − v ≤ 5 ≤ K³ |
| Abstract | CORRECT | every claim is proved in the text |
| Introduction | CORRECT WITH FIXES F4, F5, F6 | |

## 3. Fixes (exact replacement text)

**F1 (MINOR). Lemma 7.1, line 386.** "Exactly one neighbour outside the cycle" does not exclude chords, and with chords the lemma is false: a 5-cycle w_1, …, w_5 with the chords w_1w_3, w_1w_4, w_2w_4 contains K_4 (on w_1, …, w_4), so no colouring of
w_1', …, w_5' extends. The cycles in Step 3 have no chords, so Theorem 1.7 is not affected.
```latex
% old
Let $w_1,\dots,w_L$ be a cycle of odd length $L\ge3$ in a graph, and suppose
% new
Let $w_1,\dots,w_L$ be a cycle of odd length $L\ge3$ without chords in a graph, and suppose
```

**F2 (MINOR). Section 9, last paragraph, line 555.** The word "free" is missing, and without it the sentence is false: for the trivial action on one point the graph has no edge between different points, so one colour is enough. In Section 9 the graph is defined only
for free actions and finite S, so the new sentence also says what the graph is. For free actions the claim follows from Theorem 1.4(a): a colour class A of positive measure has μ(A ∩ sA) > 0 for some s ∈ S_∞, and for x ∈ A ∩ sA the points x ≠ s^{-1}·x are
adjacent and have the same colour.
```latex
% old
For the set $S_\infty$ of Theorem~\ref{thm:infinite} no measure preserving action of $F_2$ has a measurable proper colouring with countably many colours, although the Cayley graph is $3$-colourable.
% new
For the set $S_\infty$ of Theorem~\ref{thm:infinite} and every free measure preserving action of $F_2$ on a probability space, the graph with the edges $\{x,s\cdot x\}$, $s\in S_\infty$, has no measurable proper colouring with countably many colours, even after removing a null set, by Theorem~\ref{thm:infinite}(a), although the Cayley graph is $3$-colourable.
```

**F3 (MINOR). Proposition 9.1, line 534.** For Y = ∅ the hypothesis holds and the conclusion fails.
```latex
% old
and let $\Gamma$ act on a finite set $Y$ such that no $s\in S$ has a fixed point.
% new
and let $\Gamma$ act on a finite non-empty set $Y$ such that no $s\in S$ has a fixed point.
```

**F4 (MINOR). Section 1.2, last paragraph, line 118.** The ranges are missing, and without them the sentence claims too much: for n = 1 the group is Z × Z and for m = 1 it is Z; both are amenable, so χ = χ_inv for every finite S. (Theorems 8.3 and 8.4 themselves have
the right ranges.)
```latex
% old
generators of $F_N\times\Z^n$, $N=(3^n-1)/2$, with $\chi=3$ and $\chinv=2^n$ (Theorem~\ref{thm:product}), and generators of the one-relator groups $\langle a,b\mid a^5=b^m\rangle$ with $\chi=3$ and $\chinv=5$ (Theorem~\ref{thm:torus}).
% new
generators of $F_N\times\Z^n$, $n\ge2$, $N=(3^n-1)/2$, with $\chi=3$ and $\chinv=2^n$ (Theorem~\ref{thm:product}), and generators of the one-relator groups $\langle a,b\mid a^5=b^m\rangle$, $m\ge7$ odd, with $\chi=3$ and $\chinv=5$ (Theorem~\ref{thm:torus}).
```

**F5 (MINOR). Section 1.1, line 55.** Lemma 2.1 is stated for infinite S, Section 5.2 uses χ(Γ,R) = ∞ and Lemma 2.1(f) concludes "< ∞", but the value ∞ is never defined.
```latex
% old
is the least $K$ such that $\Cay(\Gamma,S)$ has an invariant random proper $K$-colouring. Clearly $\chi\le\chinv$,
% new
is the least $K$ such that $\Cay(\Gamma,S)$ has an invariant random proper $K$-colouring. If there is no such finite number, we write $\chi(\Gamma,S)=\infty$ or $\chinv(\Gamma,S)=\infty$; this can happen only for infinite $S$ (Lemma~\ref{lem:facts}(f)). Clearly $\chi\le\chinv$,
```

**F6 (MINOR). Section 1.2, line 87, and Section 4, line 309.** Theorem 1.3 is about finitely generated groups; a right-angled Artin group with an infinite defining graph is not finitely generated.
```latex
% old (line 87)
to every non-abelian right-angled Artin group and to the fundamental group
% new
to every finitely generated non-abelian right-angled Artin group and to the fundamental group
% old (line 309)
to every right-angled Artin group whose defining graph has two non-adjacent vertices $v,w$
% new
to every right-angled Artin group whose defining graph is finite and has two non-adjacent vertices $v,w$
```

## 4. Theorem 1.7, complete re-derivation (focus 2)

* **Step 1.** For a non-amenable group there are a finite E ∋ 1 and ε > 0 with |ΩE| ≥ (1+ε)|Ω|. (Right translations; left and right Følner conditions are exchanged by inversion. 1 ∈ E gives ΩE ⊇ Ω ∪ Ωe, which turns |Ωe∖Ω| ≥ ε|Ω| for one e ∈ E into the stated form.)
  Iteration with ΩE^r = (ΩE^{r−1})E gives a finite T with |ΩT| ≥ 2|Ω|; this is also condition (d) of [CC, Theorem 4.9.2]. Hall's theorem for infinitely many *finite* sets needs only finite subfamilies: |∪_{(g,i)∈Y} gT| = |ΩT| ≥ 2|Ω| ≥ |Y|. (A) holds because
  ι(g,i) ∈ gT; (B) holds because X_{i,τ}(zτ^{-1}) ⇔ ι(zτ^{-1},i) = z and the points (zτ^{-1},i), (i,τ) ∈ J, are pairwise different. Correct.
* **Step 2.** Invariance gives P(X_{i,τ}(γ^{-1}g)) = P(X_{i,τ}(g)), so p_{i,τ} does not depend on g. (A) at g = 1 for i = 1, 2 gives Σ_J p ≥ 2; (B) at z = 1 gives Σ_J P(X_{i,τ}(τ^{-1})) = Σ_J p ≤ 1. Contradiction. Correct.
* **Step 3.** All edges have the form {(g,v),(gη,v')} with finitely many (v,v',η). For (4) this needs that the order of the elements of P does not depend on g, which is said ("fixed order"). So left multiplication acts by automorphisms, freely on V(G) = Γ × V_0, with |V_0| orbits, and G is
  locally finite (x̄_{i,τ}(h) meets only the triangles z_P(hτ) with (i,τ) ∈ P). There are no loops. Connectedness: x, x̄ ~ b(g); every w-cycle meets f(g) because L > d; z_{P,3}(g) ~ f(g); t(g) ~ f(gs), and S generates Γ. Finite generation of Γ is used only here.
* **Step 4.** Both u(g) and u(gs) are adjacent to v(g) for the two letters v ≠ u (the edge v(g) ~ u(gs) is in (1), because all ordered pairs of letters occur). So u(g) and u(gs) have the third colour. The reference colours depend on the random colouring but not on g; the definition of X by
  c(x(g)) = c(t(g)) avoids any choice of names of colours. So c ↦ X is well defined, each X_{i,τ}(g) depends on two coordinates of c, the map is Borel, and it is equivariant: X^{γ·c}(g) = X^c(γ^{-1}g). The push-forward of an invariant measure is invariant and is carried by (A), (B). In (3) the
  outer colours lie in {T,F} and F occurs because L > d, so "not all equal" means that some x is T. In (4) "not all equal" means that the two x̄ are not both F, that is, the two X are not both true. Correct.
* **Step 5.** Truth values from ι, constant reference colours; the edges (1), (2) are fine; by (A) every w-cycle has outer colours T and F; by (B) with z = g every triangle has an outer x̄ of colour T, and f has colour F. Vertices of different cycles and triangles are never adjacent, so the
  extensions are independent. χ(G) = 3. Correct.
* **The paradoxical subshift** is used only for credit; the proof is self-contained. The credit is accurate: [BSS, Proposition 4.1] is [CC, Theorem 4.9.2 (a) ⇔ (f)], and [BSS, Definition 4.2, Proposition 4.3] give the subshift of finite type and its non-emptiness, for a suitable finite symmetric K,
  on every non-amenable countable group. The claim that it has no invariant probability measure "by the argument of Step 2" is right: L_t(ρ(g)) = κ forces ρ(gκ) to have the colour t and R = κ^{-1}, so P(L_t = κ) ≤ P(colour t, R = κ^{-1}); summing over κ we get 1 ≤ P(colour t) for both colours t.
* **The remark after the proof** (characterization of amenability) is correct: for amenable Γ the proper χ(G)-colourings form a non-empty compact metrizable space, and χ(G) < ∞ because the degrees are bounded.

## 5. What else was checked by hand

* **Lemma 2.1.** (a) holds also for infinite S (used in Theorem 1.4(c)). (b) γ^{-1}t = σ(t)λ_t, σ is a permutation of T, and the maps f_{σ(t)}(λ_t·) are independent with the law of f_t. (c) π need not be onto. (e), (f): χ < ∞ is needed and is assured by "we may assume that the product is finite".
* **Lemma 2.2.** For i < i' in I: g_{i'}v = g_iβ^{i'−i}v with 1 ≤ i'−i ≤ m. If β^{i'−i} = 1, the same line gives a contradiction, so i and i' are not both in I: torsion is harmless.
* **Theorem 3.1.** β_δ^j a^δ = s_{δ,j}; K²(K−1) < K³+1; K(K−1)/2 pairs; union bound (K−1)/(2K) < 1/2. π(s_{δ,j}) = δ ≠ 0 in Z/K. The places 0, δ², δ²+δ have the gaps 4, δ, δ+1. p_δ, q_δ depend on c and not on i, as (3.2) needs. Edges: (1) c ∈ P; (2) c_{i+j}(0) − c_i(0) = j also if i = 0 or
  i + j = 0; (3) g = ub^i a^{δ²}, gs_{δ,j} = ub^{i+Kj}a^{δ²+δ}, i ≠ i + Kj. One of s, s^{-1} is enough (Section 1.5).
* **Lemma 3.3.** ⟨a⟩ is the only coset with ℓ = 0; every other coset has exactly one pair (u,i), i ≠ 0, and ℓ(u⟨a⟩) = ℓ(L) − 1; so the induction defines f exactly once on every coset. For fixed u all cosets ub^i⟨a⟩ use the same c^u, and (c^u)_0 = c^u settles i = 0.
* **Theorem 1.3.** (a) n_i = (n_iσ(a))σ(a)^{-1} ∈ ⟨S⟩; Θ(S) = T because a^{±1} ∈ T. (b), (c) as written; K = 3χ(Γ,U)+1 ≥ 3. **Lemma 4.1:** only finitely many vertices of Γ∖B lie outside the component of g_0⟨z⟩.
* **Theorem 1.4.** t_{δ,j} = α_δ^j a^δ; B = A ∩ a^δA; α_δ^jB ⊂ t_{δ,j}A; sA = {f : f(s) = κ} for (s·f)(g) = f(s^{-1}g). (c): one map c_* for all i ≠ 0; places 4 < 6 < 9 < 12 < ….
* **Bergelson–McCutcheon.** Read as page images: Definitions 1.1, 1.2, 2.3, Theorems 2.4, 2.5, 2.6(a)–(d), Question 4.3 C and the remark after it. Their actions satisfy T_gT_h = T_{gh}, as the paper uses; T_1^{-1}(A∖T_1^{-1}A) = ∅ and (gh)A = g(hA) for gA = T_{g^{-1}}^{-1}A are right, and the proof of
  Theorem 1.4(a) uses only the measure algebra. Chromatic recurrence is about h and gh, that is, about the left Cayley graph; A_i ↦ A_i^{-1} and R = R^{-1} handle this. L = BΛ is left syndetic in the sense of Definition 2.3 with H = {1, b}, and L ∩ (a^k)^{-1}L = ∅. The quotation is verbatim.
* **Proposition 5.1.** The sets {f(1) = f(s)} are open and closed; the limit is invariant; every colour class at 1 of positive measure contradicts recurrence. Correct.
* **Theorem 1.6.** Degrees 4d ≥ 12 against ≤ 3; C(g,i) is connected with i+2 vertices; x_1 is its only vertex of degree 3, also for i = 1; θ(gs_i) = θ(g)s_i. In the Λ-orbit colouring normality of Λ is used for old edges and freeness for new ones. H has finite index; ξγ^{-1} is uniform on H∖Γ.
* **Section 8.** Theorem 8.2: 2q ≥ 1 and 4q ≤ 1. Theorem 8.3: c/(m+1) < 4^{-n}, fewer than 4^n/2 pairs; the three cases of (8.1), with x + h + h = x in V. Theorem 8.4: |S| = 8 + (2m−2); differences 1, 6, −4, 1 and −4, 1, −9, −4; Σ|X_i| ≤ 8; o_{n'} − e_n is odd, not divisible by m and at most
  2m−1 in absolute value; 2/5 > 2/7 ≥ 2/m; κ is proper; rules (A), (B); every new coset meets the coloured part in exactly one coset of C.
* **Section 9.** f(gs) = c(s^{-1}g^{-1}y); weak-* limit on {0,…,K}^Γ; product construction as in [KM, p. 79].
* All cross-references point to the right statements; no label or citation is undefined.

## 6. Cited sources

| Source | Result |
|---|---|
| Lyons–Nazarov, Section 5; Aldous–Lyons, Question 10.5; Abért, Question 31; Kechris–Marks, Section 6.7, Problem 6.66, p. 79 | read; quoted correctly; the first quotation is verbatim |
| Conley–Kechris–Tucker-Drob, 7.4 and 7.6 (STATUS: not read by the authors) | contents confirmed in the authors' version, where they are 6.4 and 6.6: an invariant random d-colouring for every infinite group, d = \|S\|; a Γ-invariant measure exists if and only if an Aut-invariant one does. All numbers in [KM] are larger by one than in the authors' version, which counts the introduction as Section 0. I did not see the published version. See remark R1 |
| Ceccherini-Silberstein–Coornaert, Theorem 4.9.2 (STATUS: not read by the authors) | confirmed in the text of the second edition, (a) ⇔ (d) ⇔ (f); the first edition was not seen |
| Barbieri–Sablik–Salo, Section 4 | read; quoted correctly |
| Bergelson–McCutcheon; Bergelson 1996, p. 55; Bergelson 2008, Conjecture 11.5 | read; quoted correctly |
| Abrishami et al., Problem 4.9 (version 3) and the definition of "periodic" | read; quoted correctly |
| Ferudun | read (local copy; the repository page refused access today): group, seven generators, Lemmas 2 and 3, χ = 3, χ_inv = 4 as stated; I followed the proof and agree that it is correct |
| Farhangi, Theorem 2.7 (version 2) | read; quoted correctly |
| Serre I.1.3, I.4.1; Tits; M. Hall; Følner; Conley–Kechris | standard facts or context, used with the right hypotheses; not looked up |
| Bibliographic data | Crossref or arXiv records agree for [LN], [CK], [CKT], [CMT], [AL], [BSS], [AEG] |

Novelty (short web search only, not exhaustive): I found no earlier answer to Question 4.3 C or to Problem 4.9 and no negative example other than Ferudun's. A 2026 preprint on planar one-ended graphs (arXiv:2604.22705) continues the work of Abrishami et al., but it does not treat Problem 4.9.

## 7. Attempts to break the paper that failed

Torsion in Lemma 2.2 and in Theorem 1.7; k = 3, k = K, K = 3; cancellations b^i·b^{Kj} = 1 in Section 3.4; infinite S in Lemma 2.1(a)–(c); reference colours permuted at random by the invariant law in Step 4 of Theorem 1.7; dependence of the order of P on g; equal outer neighbours in Lemma 7.1; T_1 ≠ id; left
against right Cayley graphs in Section 5.2; finite actions with fewer colours than claimed (Section 8 below); automorphisms of the graph of Section 6 that reverse a path; consistency of S_∞ with Lemma 2.1(f) and of Theorem 8.4 with the bound χ² of Remark 3.4.

## 8. Programs (`code_audit1/`, own code, evidence only; one core)

| File | Result |
|---|---|
| `tree_colourings.py` (13 s) | Lemma 3.3 with *random* admissible choices: S_{k,K} for (3,3), (3,4), (4,4) with all j ≤ K³ and (3,5), (4,5), (5,5), (3,6), (4,7), (7,7) with sampled j; S_∞ (sample of generators); S_0. 2.2 million edges, none monochromatic. Negative controls (b³, a², a³ ∉ S_{3,4}) do give monochromatic pairs |
| `orbits_graph.py` (1 s) | Lemma 7.1 for L = 3, 5, 7 and the counterexample of F1. The whole graph G over Z/4, Z/5, Z/6, S_3: free action, connected; with two copies of the group it is not 3-colourable (as Steps 2 and 4 predict), with one copy it is, with (A) and (B). Step 5 over F_2 with an explicit injection: 115 915 edges |
| `hall_psl2z.py` (1 s) | Steps 1 and 5 on C_2 ∗ C_3 (torsion) with a computed matching, \|T\| = 8: 61 050 edges |
| `quotients_and_examples.py` (2 min) | random finite actions (Proposition 9.1): exactly K colours for S_{3,3}, S_{3,4}, S_{4,4}, S_{3,5}, S_{5,5} with the full m = K³; exactly 4 for S_0 and for Theorem 8.3 with n = 2; exactly 5 for Theorem 8.4 with m = 7, 9, 11. The 3-colourings of Theorems 8.3 (n = 2, 3) and 8.4 (m = 5, 7, 9, 15). The decorated graph of Section 6 over four finite groups (two generators each) has only the left multiplications as automorphisms |
| `small_lemmas.py` (< 1 s) | Lemmas 2.2, 3.2(a), 8.1 exhaustively for small parameters; the arithmetic of Section 3 and of Theorem 8.4 |

## 9. Optional remarks (no fix required)

* **R1.** Add to the bibliography entry of [CKT] "(numbering of statements as in the published version)", after a look at the published version. In the authors' version 7.6 is a different theorem (on perfect matchings), so a reader of that version will not find the quoted fact under this number.
* **R2.** In Step 1 of Theorem 1.7 the set T can also be quoted directly from [CC, Theorem 4.9.2 (a) ⇔ (d)].
* **R3.** The question of Aldous and Lyons for c = χ(G) was also asked on MathOverflow (question 483588, I. Agol, 2024; the answer there refers to [Fer]). It may be mentioned in Section 1.
