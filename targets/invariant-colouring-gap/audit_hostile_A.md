Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N194, question of Lyons and Schramm on invariant random colourings)

Audited version: `constructor_A.md`, md5 a144020b93d47bd3399a3f94dfc3d1d9 (checked before the audit), 671 lines. Audit: 21 December 2026, 13:38–14:08 PT. The file `blind_statements_A.md` and all
other `blind_*` files were not read. Nothing outside `audit_hostile_A.md` and `code_audit_A/` was written; no git command that writes was used.

Conventions: "fix F1", …, "fix F8" are the fixes of Section 3; (F1)–(F6) in parentheses are the facts of Lemma 1. References as in Section 15 of the audited file; [CKT] = C. T. Conley, A. S. Kechris, R. D. Tucker-Drob, Ergodic Theory Dynam. Systems 33 (2013), 334–374.

## 1. Verdict

**No fatal error found. The question of Lyons and Schramm is answered in the negative, in the strong form claimed.** Every step was re-derived by hand from the definitions; the programs below are evidence only.

| Item | Verdict |
|---|---|
| Lemma 1 (F1)–(F6), Lemmas 2, 3, (E1), (E2), 4, 5(a)–(c), 6 | VALID WITH FIX F1 (say that groups are countable) |
| Theorem 1 (16 generators of F_2: χ = 3, χ_inv = 4) | VALID |
| Theorem 2 (all pairs 3 ≤ k ≤ K on F_2, and the exact set of pairs) | VALID; Remark (0) VALID WITH FIX F2 (credit) |
| Theorem 3 (a), (b), (c) and the examples | VALID |
| Theorem 4 (a), (b), (c) | VALID |
| Corollary 4′ and the caveat | VALID WITH FIX F3 (one sentence on the conventions of [BM]); Question 4.3 C of [BM] is really answered |
| Theorem 5 (periodic colourings) | VALID; Problem 4.9 of arXiv:2411.01951v3 is answered as stated there |
| Theorem 6 (all finitely generated non-amenable groups, finitely many orbits) | VALID WITH FIX F4 (credit for Steps 1–2) |
| Theorem A (F_N × Z^n: χ_inv = 2^n) | VALID |
| Theorem B (⟨a,b \| a^5 = b^m⟩) | VALID |
| Proposition 7 | VALID |
| Proposition 8 | VALID |
| Proposition 9 | VALID |
| Section 14 (sheet text) | VALID WITH FIXES F2–F6; corrected version in `code_audit_A/n194_sheet.diff` |

All fixes are minor and fully specified in Section 3. None changes a statement or a proof of a theorem.

## 2. What was checked, and how

### 2.1 Lemmas 1–6
* (F1): the graph is connected, so there are exactly two proper 2-colourings with colours 1, 2; Γ permutes them. Also correct for infinite S (this is used in Theorem 4(c)).
* (F2): γ^{-1}t = σ(t)λ_t, so f(γ^{-1}tλ) = f(σ(t)λ_tλ) = f_{σ(t)}(λ_tλ); σ is a permutation of T; the functions f_{σ(t)}(λ_t ·) are independent and have the original law because the law of f_t is invariant under
  *left* multiplication by Λ. Correct. The inequalities "≥" are restrictions.
* (F3): Θ need not be onto; (c∘Θ)(γ^{-1}g) = c(Θ(γ)^{-1}Θ(g)). For finite Q: f(q_0^{-1}q) = c(Uq_0^{-1}q) with Uq_0^{-1} uniform. Correct.
* (F4)–(F6): correct. In (F6) one needs χ(⟨S_i⟩,S_i) < ∞ for (F5); true for finite S. Cay(⟨s⟩,{s^{±1}}) is a path, a cycle or one edge, so the factor is ≤ 3 per pair.
* Lemma 2: re-derived with reduced words. A b-line is {wb^i} with w ∈ N, and all wb^i are reduced as written. For L ≠ ⟨a⟩ the only element whose word ends with b^{±1} is g_L = ub^i, which fixes u and i. The number of
  b-syllables of u is that of g_{u⟨a⟩}, one less than for ub^i.
* Lemma 3: f is well defined, because the a-lines partition F_2, ⟨a⟩ is the only line with ℓ = 0, every other line has a unique pair (u,i), and its colouring uses only f on u⟨a⟩, where ℓ is smaller. For fixed u all lines
  ub^i⟨a⟩, i ≠ 0, are coloured from the *same* data (f(ua^p))_{p∈P}; so (2) holds for all i ≠ 0 with the same u, as needed later. For i = 0 the values are the data themselves.
* (E1): gaps ≥ 2, so every gap has an interior point; only its last point sees two coloured neighbours; k ≥ 3 is enough. P may be infinite to the right (Theorem 4). (E2): all differences ±1, ±3 are odd; the odd class has the third colour.
* Lemma 4: l_i ∈ {α,λ}, r_{i'} ∈ {α,μ}, and both are α only for i = i' = 0. Correct; needs k ≥ 3.
* Lemma 5: (a) v < w in I with l_v = l_w = r_w contradicts l_v ≠ r_w. (b) w ∉ I exists because |I| ≤ K < m+1; l_w ≠ r_w are two colours outside {l_v : v ∈ I}. (c) g_v·(g_v^{-1}g_wh) = g_wh, so the edge is g_v ~ g_wh; invariance is
  used only as P(f(g_v) = f(g_vh)) = P(f(1) = f(h)). Correct.
* Lemma 6: correct (path in {g_1} × H, then in G × {h_2}).

### 2.2 Theorem 1
4-cycle 1, a, a², a³ (edges a, a, a, a³): if f(1) ≠ f(a²), then a and a³ both have the third colour; P(f(a) = f(a³)) = P(f(1) = f(a²)), so 2q ≥ 1. With g_v = b^v, h = a²: g_v^{-1}g_wh = b^{w−v}a² ∈ S_0 for all v ≠ w in {0,…,3}; m+1 = 4 > 3, so 4q ≤ 1.
3-colouring: for g = ub^i and 1 ≤ |j| ≤ 3 the edge g ~ gb^ja² has the colours l_i, r_{i+j}. The map to Z/4 sends S_0 to {1,2,3}. All correct. By hand, for example g = 1, b, a²b^{−1}, a^5b²: the edge by ba² joins ub^i to ub^{i+1}a² with u = 1, 1, a², a^5.
Program: all 16 edges at all 39 365 words of length ≤ 9 and at 20 000 random longer words.

### 2.3 Theorem 2
* Lower bound: g_v^{-1}g_wa^δ = a^{−δ²}b^{−Kv}a^{δ²}·a^{−δ²}b^{Kw}a^{δ²}·a^δ = a^{−δ²}b^{K(w−v)}a^{δ²+δ} = s_{δ,w−v}, 1 ≤ w−v ≤ m. There are K−δ pairs (q,r) with r−q = δ. K(K−1)²/2 < K³+1. Correct.
* π(s_{δ,j}) = −δ² + Kj + δ² + δ ≡ δ mod K, 2 ≤ δ ≤ K−1; π(b^j) = j ≤ k−1 ≤ K−1. No generator goes to 0.
* Three types of edges: a^{±1} by (1); b^j by f(ub^i) = f(u) + i for *all* i ∈ Z; s_{δ,j}: with ga^{−δ²} = ub^i one gets g = ub^ia^{δ²}, gs_{δ,j} = ub^{i+Kj}a^{δ²+δ}, colours l_i and r_{i+Kj}, Kj ≠ 0. The ports 0 < 4 < 6 < 9 < 12 < 16 < … have gaps
  4, δ ≥ 2, δ+1 ≥ 3. The three rules (at 0 and at each pair) use disjoint sets of ports, so they do not interfere. Correct.
* Set of pairs: S ≠ ∅ gives χ ≥ 2; χ = 2 gives χ_inv = 2; χ_inv < ∞ by (F6). Correct.
* Remarks (i), (ii) correct.
Program: identities for v < w ≤ m = K³ on a grid; the k-colouring on all generators for (3,3), (3,4), (4,4) with the full m = K³, and on a sample of generators for (3,5), (4,5), (5,5), (3,6), (5,7), including words placed exactly at the ports with b-exponents that cancel.

### 2.4 Theorem 3
(a) Θ(αn_i) = a, so Θ(S) = S_{k,K} exactly; S generates α, then n_i, then u_i. Upper bounds by (F3), lower bounds by (F2). (2,2): all generators go to 1 ∈ Z/2. (b) (F2) and (F4). (c) follows. The examples are correct: relations [x,y] = 1 of a right-angled Artin group and
Π[x_i,y_i] of a surface group go to 1; F_2 × Z is one-ended (Lemma 6), torsion-free, residually finite; the Tits alternative for finitely generated linear groups holds over every field.

### 2.5 Theorem 4, Corollary 4′, the caveat, Proposition 9; comparison with Bergelson–McCutcheon
* (a): g_vB ∩ g_wB ⊂ g_vA ∩ g_wa^δA = g_v(A ∩ g_v^{-1}g_wa^δA) = g_v(A ∩ t_{δ,w−v}A). Infinitely many almost disjoint sets of equal measure, so μ(B) = 0; then the same for a^nA. Freeness or ergodicity of the action is not used. (b): sA_κ = {f : f(s) = κ} for the action
  (s·f)(g) = f(s^{-1}g). (c): ports δ², δ²+δ, δ ≥ 2; χ ≠ 2 because (F1) would give an invariant colouring. Correct.
* Definitions, read in the authors' preprint (page images). [BM, 1.1(a)]: μ(A ∩ T_g^{-1}A) > 0 for some g ∈ R. [BM, 1.2, Theorem 2.5]: chromatic recurrence means that every finite partition of S has a cell A_i with A_i ∩ g^{-1}A_i ≠ ∅, that is h, gh ∈ A_i, for some g ∈ R. This is the
  *left* Cayley graph; c'(h) = c(h^{-1}) passes from the right to the left graph since S_∞ = S_∞^{-1}. The sign of g does not matter for symmetric sets. [BM] allow the identity in R (then R is trivially a set of recurrence); 1 ∉ S_∞, so nothing trivial happens. An action
  of the *semigroup* F_2 need not satisfy T_1 = id; but T_1 is idempotent and measure preserving, and D = A∖T_1^{-1}A satisfies T_1^{-1}D = ∅, so T_1^{-1}A = A up to null sets and the proof applies.
* Text of [BM, Question 4.3 C]: "Does there exist an example of a countable semigroup S and a set R ⊂ S which is a set of measurable recurrence but is not a set of chromatic recurrence?" With S = F_2, R = S_∞ the answer is yes. **Decision: the question is answered**, in the direction
  guessed in the remark after it.
* Corollary 4′: restriction of actions to F' and (F2). The direct argument with a minimal subsystem of Col_3 is correct (f = s·f' gives f(s) = f'(1)). The caveat is correct: the co-induced space Z is a compact metrizable Γ-space, φ ↦ φ(1) is F'-equivariant and onto by minimality of ∂F'.
  Conjecture 11.5 and Definition 11.4 of [Be2] are quoted correctly. The remark on [KS] is also correct: [KS, Proposition 4.14] states "topological recurrence ⇔ chromatic recurrence" for all semigroups, and R = {a^k : k ≥ 1} ⊂ F_2 [BM, Theorem 2.6(c)] contradicts it; I checked
  the example (words that begin with b^{±1} form a left syndetic set disjoint from its translates by a^k, k ≠ 0).
* Proposition 9: weak-* limits preserve invariance; {f(1) = f(s)} is clopen. Correct. (A finite S is never a set of measurable recurrence, consistent with (F6).)

### 2.6 Theorem 5
* Source: "periodic if the subgroup of all automorphisms of G preserving the coloring … acts quasi-transitively on V(G), meaning that V(G) has finitely many orbits" (Section 2). Same definition. Problem 4.9: "Is there a function f such that every locally finite graph G with a periodic proper
  vertex-coloring has a periodic proper vertex-coloring with f(χ(G)) colors?", said there to be open even for f(x) = 4x/3 + 1. The graph G for K = f(3) + 1 is a counterexample. **Decision: answered in the negative as stated.**
* Aut(G) = Γ: old vertices have degree 4d, new ones ≤ 3; C(g,i) is connected with i+2 vertices; x_1 is its only vertex of degree 3 and x_{i+1} ≠ x_1 its only other vertex with an old neighbour; so θ(g) = g', θ(gs_i) = g's_i, hence θ(gs_i^{±1}) = θ(g)s_i^{±1}, and θ is a left multiplication on Γ. If θ is the
  identity on Γ, it maps C(g,i) to itself and fixes x_1, y (degree 1) and the path. Correct also for i = 1.
* H has finitely many orbits on the invariant set Γ; these are cosets Hg; so [Γ:H] < ∞. f(g) = c(Ug), U uniform in H\Γ, is well defined, proper and invariant (right multiplication permutes H\Γ). So r ≥ K. The Λ-orbit colouring is proper (normality of Λ is used) and periodic. χ(G) = 3. Correct.
* Independent sanity argument for the negative answer to Problem 4.9 (not needed): let T be a finitely generated infinite simple group with a non-abelian free subgroup, generated by u_1, u_2 (for example Thompson's group V). In T × Z/K every finite-index subgroup contains T × 1. Take S = {(s_i,i)^{±1} : 1 ≤ i ≤ K−1} ∪ {(u_1,1)^{±1},(u_2,1)^{±1}}
  with s_1, s_2, … free generators of a free subgroup: χ ≤ 2·5, but after the same decoration every periodic proper colouring induces a proper colouring of the complete graph on Z/K. This confirms that no f exists.

### 2.7 Theorem 6
* Step 1: non-amenability gives |ΩK| ≥ (1+ε)|Ω| for all finite Ω; T = K^n. Hall's theorem needs finite degrees of the points (g,i): |T|. Correct. X_{i,τ}(zτ^{-1}) ⇔ ι(zτ^{-1},i) = z, so (B) is injectivity.
* Step 2: Σp ≥ 2 by (A) for i = 1, 2, and Σ_J P(X_{i,τ}(τ^{-1})) ≤ 1 by (B) at z = 1. Correct.
* Step 3: u(gs) sees both v(g), v ≠ u, so the colour of u is constant on the generators' orbit; the triangle p, q, r with r ~ b: inputs F, F force {p,q} = {T,B}, r = F; an input T allows r = T; the induction and the last triangle (r_{n−1} ~ b, f) are correct. Free action, finitely many orbits, local finiteness and connectedness checked.
  The map c ↦ X is equivariant: X_{γc}(g) = X_c(γ^{-1}g).
* Program: the clause gadget for n = 2, 3, 4 and all inputs; the *whole* graph over the finite groups Z/7 and S_3 with |T| = 3: with one copy of the group (matching possible) it is 3-colourable, with two copies (impossible by counting) it is not.

### 2.8 Theorems A, B, Propositions 7, 8
* A: (b_h²,h)(b_h,h)^{-1} = (b_h,0); g_v^{-1}g_w(1,h) = (b_h^{w−v},h); 2^{n−1}(2^n−1) pairs, 2^{n−1}(2^n−1)²/(m+1) < 1 for m ≥ 8^n; (∗) uses x + h + h = x in V; the three cases k ≠ 0 ≠ k+j, k = 0, k+j = 0. Correct, also for the image in F × (Z/2)^n.
* B: |S| = 8 + (2m−2). P_n versus P_{n+1}: 1, 6, −4, 1; versus P_{n+4}: 4, 9, −1, 4. "At least 4 of 5" (3 colours), "at least 2 of 5" (4 colours), "at most K−2 of m" for K = 3, 4 < m: re-proved. K = 4: 2/5 ≤ q ≤ 2/m is impossible for m > 5. κ on Z/10 is proper (the image graph is C_5 with every vertex replaced by an edge, of chromatic number exactly 5).
  The extension rules (A), (B) along the Bass–Serre tree are correct; every new coset meets the coloured part in one coset of C. The arguments for torsion-freeness (Serre), one end (Stallings, non-trivial centre) are correct.
* Proposition 7: f(gs) = c(s^{-1}g^{-1}y) ≠ c(g^{-1}y). Proposition 8: f_ε(1) = c_ε(x), f_ε(s) = c_ε(s^{-1}·x), weak-* limit; the converse is the product construction in [KM, p. 79]. [CK, Theorem 4.6] is quoted correctly.
* Programs: independent colourings of Theorems A (n = 2, 3) and B (m = 5, 7, 9, 13); the finite counts by SAT.

### 2.9 Question 10.5 of Aldous and Lyons
Exact text: "Given a quasi-transitive infinite graph G and a number c that is at least the chromatic number of G, is there an Aut(G)-invariant probability measure on proper c-colorings of the vertices of G?" G = Cay(F_2,S_{3,c+1}) is transitive and infinite, χ(G) = 3 ≤ c; left multiplications are automorphisms, so an Aut(G)-invariant
measure would be F_2-invariant, which is impossible because χ_inv = c+1. So the answer is negative for every c ≥ 3 (for c = 2 it is positive for connected G). For c = χ = 3 this follows already from [Fer] (fix F2). The planar case with c = 4, singled out in the question, is not touched: the graphs of Theorem 2 contain K_{3,3} (g_v, v = 0, 1, 2, and g_wa^δ, w = 3, 4, 5).
By [CKT, 7.6] (quoted in [KM, p. 80]) Γ-invariant and Aut-invariant random proper k-colourings of a Cayley graph exist for the same k, so there is no gap between the two readings of the Lyons–Schramm question.

### 2.10 Programs (`code_audit_A/`, written from the statements, no code shared with `code_A/`; Python 3.12, one core, under two minutes in all)
* `audit_free_group.py`: Theorems 1, 2, 4 on words stored as strings (about 2.3·10⁶ directed edges, none monochromatic).
* `audit_lower_bounds.py`: Theorem 1: 40 random lifts of Z/4 and 3 uniformly random loopless actions, none 3-colourable (SAT); Theorem 2 with the full m = K³ for (3,4), (4,5), (3,5): chromatic number exactly K; control: the ball of radius 3 in Cay(F_2,S_0) (2495 vertices, 4234 edges) has chromatic number 3; the
  Theorem 6 tests above; Theorem 5: the decorated graph over the alternating group A_5 (780 vertices) has exactly 60 automorphisms.
* `audit_AB.py`: Theorems A and B.
* The four scripts in `code_A/` were rerun from a scratch copy; they finish without errors (86 seconds) and give the numbers of Section 13.

## 3. Fixes (all minor)

* **F1** (Section 3). Add: "All groups are countable." (For an uncountable Γ the space [K]^Γ is not metrizable and Borel and product σ-algebras differ.) No statement on finitely generated groups changes.
* **F2** (Theorem 2, Remark (0); Section 11, "Known before" (7); Section 14, Remark (3)). Credit: the literal Question 10.5 of [AL] has a negative answer already by [Fer] for c = χ = 3. New: every c ≥ 3 with χ = 3. Add that the planar case c = 4 is not touched.
* **F3** (Section 7, "Recurrence", and Section 14, Remark (4)). Add: "In [BM] actions of Γ as a semigroup are allowed, so T_1 need not be the identity; T_1 is idempotent and measure preserving, so T_1^{-1}A = A up to null sets and Theorem 4(a) applies. [BM] also allow 1 ∈ R; here 1 ∉ S_∞." In the sheet: the same set works in larger groups "by (F2) and by restricting actions".
* **F4** (Theorem 6, Steps 1–2; Section 11 (4)). Credit: a group is non-amenable if and only if it has a 2-to-1 surjection φ with g^{-1}φ(g) in a fixed finite set, and these maps form a subshift of finite type, the "paradoxical subshift" of Barbieri, Sablik and Salo (Self-simulable groups, arXiv:2104.05141, Section 4). Steps 1–2 are this fact with an injection
  Γ × {1,2} → Γ instead of a surjection; Step 3 is the textbook reduction. Theorem 6 should be presented as a routine combination.
* **F5** (Section 14, Remark (3)). "By (F3) … every free measure preserving action …" does not follow from (F3). Give the reason: f(g) = c(g^{-1}·x) with x random.
* **F6** (Section 14). (F3): say that the *process* f(γ^{-1}·) has the same law as f. Remark (1): finish the argument (the third colour on b^w, b^wa², b^{w'}, b^{w'}a² contradicts f(b^w) ≠ f(b^{w'}a²)). Number the theorems so that they do not collide with Theorems A, B of the report.
* **F7** (Section 10, "Upper bounds"). "has to grow like log K" → "is at least log_3 K".
* **F8** (cosmetic). The printed labels in `check_F2.py` and `check_finite_lemmas.py` use an older numbering ("Theorem 0", "Theorem 1" for Theorems 1, 2). OpenAlex lists 37 papers that cite [BM] (OpenCitations: 21, as stated); all 37 titles were checked here, see Section 5.

## 4. Optional remarks

1. Theorem 2 with Proposition 8 gives, for every 3 ≤ k ≤ K, a free *ergodic* measure preserving action of F_2 whose graph has chromatic number k and measurable and approximate measurable chromatic number exactly K (the product of the transitive action on Z/K given by π with a free weakly mixing action, coloured by the first coordinate), and K is the minimum over all free
   measure preserving actions. This bears on the remarks of Conley and Kechris (Section 2, after Examples 2.6 and 2.8) on the possible values of these numbers.
2. In Lemma 3 a choice of extensions is made for every line; the greedy rule of (E1) makes it canonical.
3. Theorem 5 for Cayley graphs (open point (3) of Section 10): it is enough that the automorphism group of the Cayley graph has finite vertex stabilizers, because then a group of colour preserving automorphisms with finitely many orbits meets F_2 in a subgroup of finite index.
4. The error in [KS, Proposition 4.14] should not be mentioned on the sheet; if wanted, the authors can be told directly.

## 5. Literature check

**Sources read:** arXiv:0911.0092 (Section 5); [Fer] (4 pages, version 1.0) and its verification note; [KM] Section 6.7; [CK] Theorem 4.6 and the open questions in Sections 2 and 4; [AL] Question 10.5; [BM] pages 1–9 and 15–17 of the preprint; [Be2] complete; arXiv:2411.01951v3 (Sections 1, 2, 4.3); arXiv:2603.27899 (Section 4.2); Abért–Elek
(arXiv:1108.2147, questions); MathOverflow 483588 (question and answer by I. Agol; the answer refers to [Fer]).

**Searches (21 December 2026):** web searches on invariant/unimodular colourings, the Lyons–Schramm question, Question 10.5, measurable chromatic numbers over all actions, recurrence in non-amenable and free groups, Question 4.3 C, Bergelson's conjecture, periodic colourings and Problem 4.9, subshifts without invariant measure; arXiv title/abstract queries for the same
phrases; OpenAlex: the titles of all 37 papers citing [BM], and a key-word filter on the titles of the papers citing [LN] (80) and [CK] (39). The index queries were cut short twice by rate limits, so this is not an exhaustive search. Full text of the closest ones searched for the key words: Christopherson's thesis (2014), Bergelson–Hindman (2012), Bergelson–Ferré Moragues (2021), "A selection of open problems" (2009), Farhangi–Tucker-Drob (arXiv:2409.00806), Farhangi–Rodríguez Martín
(arXiv:2609.07506), Glasscock–Le (arXiv:2602.11426). None treats chromatic recurrence in non-amenable groups.

**Closest recent work.** S. Farhangi, *Furstenberg correspondence for countable monoids and IP_r^\*-Szemerédi for countably infinite groups*, unrefereed 2026 preprint (version 2, 14 December 2026; not on arXiv), Theorem 2.7: every countable monoid that is not left amenable has a set B with S = B ∪ a^{-1}B such that B and its complement have
"measure-preserving density" 0. This is a partition result in the same spirit, for *all* non-amenable groups, but it excludes invariant models of all finite patterns of B, not only of pairs {h, gh}; it does not give a set R as in Question 4.3 C, and the paper does not mention that question, chromatic or topological recurrence, or colourings of Cayley graphs.

| Item | Literature verdict |
|---|---|
| Plain negative answer to the Lyons–Schramm question | KNOWN: [Fer], Theorem 1 (one example, χ = 3, χ_inv = 4; unrefereed 2026 preprint; proof correct) |
| Theorem 1 | mechanism KNOWN ([Fer], Lemmas 2, 3, Proposition 4, Section 3); example on a free group NEW AS FAR AS WE CAN TELL |
| Theorem 2, Theorem 3, Theorems A, B | NEW AS FAR AS WE CAN TELL |
| Theorem 4; chromatic part of Corollary 4′ (Question 4.3 C) | NEW AS FAR AS WE CAN TELL |
| Topological part of Corollary 4′ | KNOWN for F_2: [BM, Theorem 2.6(c)]; easy for groups that contain F_2; [KS] and later sources still list Bergelson's conjecture as open |
| Theorem 5 (Problem 4.9) | NEW AS FAR AS WE CAN TELL |
| Theorem 6 | Steps 1–2 KNOWN (Barbieri–Sablik–Salo, arXiv:2104.05141, Section 4), Step 3 standard; the statement was not found |
| Negative answer to [AL, Question 10.5] | for c = χ = 3 KNOWN ([Fer]); for every c ≥ 3 with χ = 3 NEW AS FAR AS WE CAN TELL |
| Propositions 7, 8 | standard ([KM, pp. 78–80], [CK]) |

**The preprint [Fer].** It proves: for Γ = (C_5 ∗ (C_2×C_2)) × C_2 = (⟨a⟩ ∗ ⟨b,c⟩) × ⟨t⟩ and S = {a^{±1}, a^{±1}t, bt, ct, bct} the 7-regular graph Cay(Γ,S) has χ = 3 and χ_inv = 4 exactly. I checked the proof line by line and it is correct. A coset of ⟨a,t⟩ is a 5-cycle with every vertex doubled; a pair {g,gt} with two colours forces both neighbouring pairs to be
monochromatic in the third colour and the other two pairs to be monochromatic, so at least 4 of 5 pairs are monochromatic. A coset of ⟨b,c,t⟩ is K_{4,4} minus the matching {g,gt}; two monochromatic pairs would have different colours and would force the third colour on the two remaining pairs, which are joined by edges; so at most 1 of 4 is monochromatic. Invariance gives 5q ≥ 4
and 4q ≤ 1. The 3-colouring along the tree of cosets (rules (3), (4)) is consistent: the pairs on a C_5-coset are (x,y), (z,z), (x,x), (y,y), (z,z), on the other cosets (x,x), (y,z), (y,z), (y,z). The colouring r_i + j(v) mod 4 of C_5 □ K_4 is proper, which gives χ_inv ≤ 4. It is one example, on a virtually free group with torsion; it does not discuss larger gaps, free or
torsion-free groups, infinite sets, recurrence, or periodic colourings.

## 6. The sheet patch

`code_audit_A/n194_sheet.diff` (unified diff against `problems/N194-*/problem.tex`, md5 2a26537aeb1bf0ba034b516a058c8ea7; apply with `patch -p1` from the repository root). It contains the new status lines, the changed items in "Previous results" (status of the claim, the positive result for d colours, the question of Aldous and Lyons, the MathOverflow question), the section "Our
progress" (answer, notation, Theorem 1 with complete proof, Corollary 2, Theorem 3 with complete proof, remarks, credit, what remains) and six new bibliography entries, with the fixes F1–F6 made as far as they concern the sheet. The words "verified (passed hostile audit and blind reconstruction)" presuppose that the blind reconstruction also succeeds; do not apply the patch before that. The
disclosure sentence occurs exactly once. The sheet refers to `targets/invariant-colouring-gap/AUDIT.md`, which the coordinator has to create. Tested in /tmp: the patch applies cleanly; pdflatex (three runs) gives 7 pages, no undefined references, no overfull boxes.
