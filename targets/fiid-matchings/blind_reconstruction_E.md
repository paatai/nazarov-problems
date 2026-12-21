Curated by Paata Ivanisvili

# Blind reconstruction E — fiid-matchings / N196(a), two-ended groups (claims X1–X5)

Role: blind reconstructor, **level 1** (hypotheses and claimed conclusions only, from `blind_statements_E.md`).
Started Mon Dec 21 04:10 AM PST 2026. Saved incrementally; this save Mon Dec 21 06:05 AM PST 2026. Status: final.

## Reading record
Read (all allowed by the brief):
- `targets/ROLES.md` (blind-reconstructor role, owner directive on constants, writing rule).
- `targets/fiid-matchings/blind_statements_E.md` (this brief).
- `problems/N196-is-the-cayley-graph-of-the-only-cayley-graph-wit/problem.tex` (the sheet; item (3) of "Our progress").
- `targets/fiid-matchings/constructor_B.md`: lines 1–70 (header, summary table, conventions) and §4 (Propositions 4.1–4.3,
  Remark 4.4, "Remaining two-ended case"). Nothing else of that file.
- `targets/fiid-matchings/audit_hostile_B.md`: §0 (verdicts), §3 (audit of §4), §4.1–4.6 (sources checked, novelty), §5–§7.
- Directory listings only (file names, no contents) of `targets/fiid-matchings/`, `code_B/`, `code_hostile_B/`.
- Literature, copies in `/tmp/blindE/` only: Bowen–Kun–Sabok, *Perfect matchings in hyperfinite graphings*,
  arXiv:2106.01988 — Theorem 1.x labelled `fiid` (tex line 206) and §9 "Factor of iid perfect matchings", Lemma 9.1
  (label `HxZ`, tex line 3923) with its proof. Weilacher, arXiv:2104.14646 (tex source): lines 75–106 (definitions,
  Theorem `th:Z^d`), 207–296, 330–371 and 639–700 (§"Free rank 1"). Murray, arXiv:2612.10338: abstract page and
  introduction (statements of Thm 3.1, Cor 3.5). Pages returned by three web searches (listed in §8; copies in
  `/tmp/blindE/webmine/`). The other papers named in §8 were seen only through their abstracts or search-result snippets.

Not opened: every other file of `targets/fiid-matchings/` (in particular `constructor_E.md`, `code_E/`, `AUDIT.md`, all other
`audit_*` and `blind_*` files), `targets/SEVENTH_PASS_CANDIDATES.md`, `targets/SIXTH_PASS_CANDIDATES.md`, `STATE.md`,
`PROGRESS.md`; no git history was consulted.

What is used from the verified item (3): Proposition 4.3 of `constructor_B.md` (slab criterion: if gcd(P) = 1 then
Cay(Γ,S) has an FIID perfect matching), Proposition 4.1 (|Δ| odd: no FIID perfect matching) and Proposition 4.2 (Γ/Δ ≅ D_∞:
an FIID perfect matching exists). I re-derive all three below (short), so the reconstruction does not depend on them.

## 0. Verdicts (level-1 reconstruction)

| claim | verdict | mechanism / missing step |
|---|---|---|
| X1(i) | VALID | levels split into cosets of H = ⟨S∩Δ⟩; each is a connected vertex-transitive graph of even order (§2) |
| X1(iii) | VALID | odd vertex count (|Δ| odd), or level-parity 2-colouring with unequal classes (all π(s) odd) (§3) |
| gcd statement, "only if" | VALID | from X1(iii) and 2π(s) ∈ P (§3) |
| X1(ii) | NOT RECONSTRUCTED in full; VALID when S∩Δ ≠ ∅ (in particular when the even π(s) is 0) and when π(S) contains a positive even a and an odd b with gcd(a,b) = 1 | reduced to **Lemma O** (some odd slab has a perfect matching), §4.1. S∩Δ ≠ ∅: the Gallai–Edmonds sets of B_ℓ are unions of levels; S∩Δ-edges force each factor-critical piece to have ≥ 3 vertices per level, and a count on the level graph gives A = ∅, so for large ℓ "PM iff all components even"; long slabs are connected (Thm 4.10, Cor. 4.12). Coprime case: a level cycle lifts to a Δ-invariant 2-factor of odd cycles, and contracting them gives a vertex-transitive graph (Cor. 4.7). Open only in case B' (S∩Δ = ∅ and no even element of π(S) coprime to an odd one; §4.6) |
| gcd statement, "if" | same as X1(ii) | equivalent to X1(ii) |
| X2 | VALID | Theorem 4.10 with Lemma 4.11(i) (1 ∈ π(S)); holds for every ℓ, not only odd ℓ (§5) |
| X3 | NOT RECONSTRUCTED (VALID except case B') | "only if" VALID; "if" VALID for Γ/Δ ≅ D_∞, for bipartite G (BKS Lemma 9.1(ii)), and for non-bipartite G whenever Lemma O is proved (S∩Δ ≠ ∅ or a coprime pair), via the slab criterion; open only for non-bipartite G in case B' with Γ non-abelian (abelian Γ: Weilacher, cited) (§6) |
| X4 | NOT RECONSTRUCTED (VALID except the same case) | Borel versions of the same arguments (§7) |
| X5 | X1(ii): new as far as we can tell; X3 non-bipartite: known for abelian Γ (Weilacher), new as far as we can tell otherwise | §8 |

Everything marked VALID is my own complete proof (published results cited are named with the exact statement used).

## 1. Setting, notation, elementary facts

Γ, Δ, π, S, G = Cay(Γ,S) (edges {g, gs}) as in the brief. d := |Δ|. Level L_n := π⁻¹(n) (|L_n| = d), slab
B_ℓ := G[π⁻¹([1,ℓ])], P := {ℓ ≥ 1 : B_ℓ has a perfect matching}, R := max_{s∈S} |π(s)|.
For g ∈ Γ, λ_g(x) := gx is an automorphism of G (it maps {x, xs} to {gx, gxs}) and maps L_n onto L_{n+π(g)}.
Every finite subgroup F of Γ lies in Δ (π(F) is a finite subgroup of ℤ). Hence Δ is the unique finite normal subgroup
with quotient ℤ: if N is one, then Δ ⊆ N, and N/Δ is a finite subgroup of Γ/Δ ≅ ℤ, so N = Δ. The extension splits:
for any γ with π(γ) = 1, Γ = ⟨γ⟩ ⋉ Δ.

**Lemma 1.1.** P + P ⊆ P.
*Proof.* Let a, b ∈ P and π(γ) = 1. λ_{γ^a} maps B_b isomorphically onto G[π⁻¹([a+1, a+b])]. A perfect matching of B_a and
the image of one of B_b are disjoint and together cover π⁻¹([1, a+b]); all their edges lie in B_{a+b}. ∎

**Lemma 1.2.** If s ∈ S and j = π(s) > 0, then 2j ∈ P. Consequently P contains every sufficiently large even integer,
and P contains all sufficiently large integers iff P contains an odd integer.
*Proof.* x ↦ xs maps L_i bijectively onto L_{i+j}, so {{x, xs} : π(x) ∈ [1, j]} is a perfect matching of B_{2j}. Since
S generates Γ and π is onto, π(S) generates ℤ; S is symmetric, so J := π(S) ∩ ℤ_{>0} has gcd 1 and the semigroup
generated by J contains every n ≥ some N₀. By Lemma 1.1, 2n ∈ P for n ≥ N₀. If o ∈ P is odd then o + 2n ∈ P for n ≥ N₀. ∎

**Lemma 1.3 (vertex-transitive graphs).** A finite connected vertex-transitive graph X of even order has a perfect matching.
*Proof.* Suppose not, and let M be a maximum matching; it misses some vertex u. For every vertex v pick an automorphism α
with α(u) = v; α(M) is a maximum matching missing v. So ν(X − v) = ν(X) for every v, and Gallai's lemma (Lovász–Plummer,
*Matching Theory*, Ch. 3: a connected graph with this property is factor-critical) gives |X| odd. ∎

**Lemma 1.4 (sub-Cayley graphs).** Let T ⊆ S be symmetric, Γ_T := ⟨T⟩, π(Γ_T) = eℤ with e ≥ 1, and π_T := π/e on Γ_T
(so (Γ_T, Γ_T ∩ Δ, π_T, T) is again an instance of the setting). Then e·P(Γ_T, T) ⊆ P(Γ, S).
*Proof.* Each left coset of Γ_T contains an element g with π(g) ∈ [1−e, 0]; for it,
gΓ_T ∩ π⁻¹([1, eℓ]) = g·(Γ_T ∩ π_T⁻¹([1, ℓ])), because the π-values of gΓ_T are π(g) + eℤ and exactly
π(g) + e, …, π(g) + eℓ lie in [1, eℓ]. λ_g maps edges {h, ht} (t ∈ T) to edges of G. So a perfect matching of the
T-slab of length ℓ, transported by λ_g to every coset, is a perfect matching of B_{eℓ}. ∎

**Lemma 1.5 (left quotients).** Let E ≤ Δ. E acts freely on Γ by left multiplication, by automorphisms of G preserving
levels. Let Q be the graph on the orbits Eg (g ∈ π⁻¹([1,ℓ])) with Eg ~ Eg' iff Eg ≠ Eg' and some G-edge joins them.
If Q has a perfect matching then so does B_ℓ.
*Proof.* For a Q-edge choose a G-edge {g, gs} with Eg ≠ Egs. The |E| edges {eg, egs} (e ∈ E) form a perfect matching
between Eg and Egs (e ↦ eg and e ↦ egs are bijections). The orbits partition π⁻¹([1,ℓ]). ∎
(For E ⊴ Γ, Q is the slab of Cay(Γ/E, S̄); so P(Γ/E, S̄) ⊆ P(Γ, S).)

## 2. X1(i) — VALID

Let H := ⟨S∩Δ⟩ with |H| even. Each level is a disjoint union of left cosets gH. λ_{g⁻¹} maps the induced subgraph on gH
onto the induced subgraph on H, which contains Cay(H, S∩Δ): connected (S∩Δ generates H), vertex-transitive (left
multiplication by H) and of even order, hence with a perfect matching (Lemma 1.3). The union over the ℓd/|H| cosets in
π⁻¹([1,ℓ]) is a perfect matching of B_ℓ, for every ℓ ≥ 1. So P = {1, 2, 3, …}. ∎

## 3. X1(iii) and the "only if" half of the gcd statement — VALID

(a) |Δ| odd and ℓ odd: B_ℓ has ℓd vertices, an odd number, so no perfect matching.
(b) Every π(s) odd: χ(g) := π(g) mod 2 is a proper 2-colouring of G (an edge {g, gs} changes π by the odd number π(s)).
In B_ℓ with ℓ odd the class χ = 1 has (ℓ+1)d/2 vertices and the class χ = 0 has (ℓ−1)d/2; every edge joins the two
classes, so there is no perfect matching.
Hence in both cases P has no odd element. Since P ≠ ∅ (Lemma 1.2), gcd(P) is even, so gcd(P) ≠ 1: this is the
"only if" of "gcd(P) = 1 iff |Δ| is even and some π(s) is even".
Remark (used in X1(ii) "in particular" and in X3): by (b), if every π(s) is odd then G is bipartite. So "G not
bipartite" implies "some π(s) is even"; the converse fails (π(s) even does not exclude a bipartite G, e.g. when an even-π
generator has odd length in some other 2-colouring). ∎

## 4. X1(ii) — NOT RECONSTRUCTED in full (VALID when S∩Δ ≠ ∅, Cor. 4.12, or when π(S) has a coprime even/odd pair, Cor. 4.7; open only in case B', §4.6)

### 4.1 Reduction
By Lemma 1.2, P always contains every large even number, so X1(ii) is equivalent to

> **Lemma O.** If |Δ| is even and some s ∈ S has π(s) even, then B_ℓ has a perfect matching for some odd ℓ.
> (Proved below when S∩Δ ≠ ∅, Cor. 4.12, and when π(S) has a coprime even/odd pair, Cor. 4.7; open in case B', §4.6.)

The "in particular" clause of X1(ii) then follows from the Remark in §3 (G not bipartite ⇒ some π(s) even).
By Lemmas 1.4 and 1.5, Lemma O for (Γ,S) follows from Lemma O for any symmetric T ⊆ S with [ℤ : π(Γ_T)] odd, or for
any quotient Γ/E (E ⊴ Γ, E ≤ Δ), as long as the hypotheses hold there.

### 4.2 Line systems (proved)
Let S₊ := {t ∈ S : π(t) = 1} (assumed non-empty in this subsection). A *line system* on B_ℓ is a choice of g₁ ∈ Γ
with π(g₁) = 1 and τ₁, …, τ_{ℓ−1} ∈ S₊; put w₁ := 1, w_{a+1} := w_a τ_a and v_a(x) := x g₁ w_a for x ∈ Δ, 1 ≤ a ≤ ℓ.
For each a, x ↦ v_a(x) is a bijection Δ → L_a, and v_{a+1}(x) = v_a(x)τ_a, so the *lines* {v_1(x), …, v_ℓ(x)} are
paths of G that partition π⁻¹([1,ℓ]); their edges are the *line edges*.

**Lemma 4.1 (line condition).** Fix a line system and let ℓ be odd. B_ℓ has a perfect matching iff there is a matching F
of B_ℓ containing no line edge such that, for every x, the positions p₁ < … < p_k of the F-covered vertices of line x
satisfy: p₁ odd, p_{i+1} − p_i odd, p_k odd (so k is odd).
*Proof.* (⇐) On each line the uncovered positions form runs [1, p₁−1], [p_i+1, p_{i+1}−1], [p_k+1, ℓ] of even length;
match them by consecutive line edges. (⇒) Given a perfect matching M, let F be its non-line edges; the vertices of a line
not covered by F are matched by line edges of M, i.e. in consecutive pairs, so the runs have even length. ∎

**Proposition 4.2 (one F-vertex per line).** Fix a line system on B_ℓ, ℓ odd. For s ∈ S with π(s) = 2m ≥ 0 and odd a
with a + 2m ≤ ℓ let c_a(s) := g₁ w_a s w_{a+2m}⁻¹ g₁⁻¹ ∈ Δ. If K := ⟨c_a(s) : all such s, a⟩ has even order, then
ℓ ∈ P.
*Proof.* v_a(x)s = x g₁ w_a s = v_{a+2m}(x·c_a(s)). Let Λ be the graph on Δ with edges {x, x c_a(s)} (c ≠ 1). Its
components are the left cosets xK, each isomorphic (left multiplication) to Cay(K, C ∪ C⁻¹), C = {c_a(s)} ∖ {1}:
connected, vertex-transitive, of even order, hence with a perfect matching (Lemma 1.3). So Λ has a perfect matching N.
For each N-edge {x, x c_a(s)} take the G-edge {v_a(x), v_a(x)s} = {v_a(x), v_{a+2m}(x c_a(s))}; both endpoints are at
odd positions a and a + 2m. Every line is in exactly one N-edge, so these G-edges form a matching F with exactly one
F-vertex, at an odd position, on every line. Lemma 4.1 (k = 1) gives a perfect matching. ∎

**Corollary 4.3 (single generator).** Let t ∈ S with π(t) = 1, φ(δ) := tδt⁻¹ of order r, and s ∈ S with π(s) = 2m ≥ 0.
If K_{t,s} := ⟨φ^a(s t^{−2m}) : a odd⟩ has even order, then every odd ℓ ≥ 2m + 2r − 1 lies in P; hence X1(ii) holds.
In particular, if s t^{−2m} has even order then 2m + 1 ∈ P.
*Proof.* g₁ = τ_a = t gives c_a(s) = t^a s t^{−a−2m} = φ^a(s t^{−2m}); the odd a ≤ 2r − 1 give all odd powers of φ. ∎

So far Lemma O is proved when: |⟨S∩Δ⟩| is even (§2); or Proposition 4.2 applies for some line system (e.g. Cor. 4.3);
or one of these holds for a sub-instance (T ⊆ S, [ℤ:π(Γ_T)] odd) or a quotient Γ/E, by §4.1. Example: Γ = ℤ × Δ,
t = (1, δ), s = (0, σ) with |⟨δ^a σ δ^{−a} : a odd⟩| even. §4.3 adds a much larger case.

### 4.3 Symmetric 2-factors; Lemma O when π(S) has a coprime even/odd pair (proved, added 05:44 AM PST)

**Proposition 4.4 (Hamiltonian quotient ⇒ "perfect matching iff all components even").** Let E ≤ Δ (any subgroup)
and ℓ ≥ 1. Let Q_E be the graph on the E-orbits Eg ⊆ π⁻¹([1,ℓ]) (E acting by left multiplication) with Eg ~ Eg' iff
they are distinct and some edge of B_ℓ joins them. If Q_E has a Hamiltonian cycle with at least 3 vertices, then B_ℓ has
a perfect matching iff every connected component of B_ℓ has an even number of vertices.
*Proof.* (⇒) is clear. Let (O₁, …, O_N) be the Hamiltonian cycle, N = ℓ[Δ:E]. Pick p₁ ∈ O₁. If p_i ∈ O_i is chosen, some
edge {u, us} (s ∈ S) joins u ∈ O_i to us ∈ O_{i+1}; u = e p_i with e ∈ E, so p_i s = e⁻¹us ∈ O_{i+1}; put p_{i+1} := p_i s_i
with s_i := s. Likewise p_N s_N ∈ O₁ = Ep₁, so p_N s_N = c p₁ with c ∈ E. Let k := ord(c). The vertices c^j p_i
(0 ≤ j < k, 1 ≤ i ≤ N) are distinct (different orbits for different i; E acts freely), and
p₁, …, p_N, cp₁, …, cp_N, …, c^{k−1}p_N is a cycle C₀ of length kN of B_ℓ (left multiplication preserves edges).
For e ∈ E the cycles eC₀ partition π⁻¹([1,ℓ]): every vertex of O_i is e p_i for a unique e ∈ E, and eC₀ = e'C₀ iff
e' ∈ e⟨c⟩. If kN is even, alternate edges of these cycles form a perfect matching. Let kN be odd and let every component
of B_ℓ be even. Let Ĝ be the graph whose vertices are the cycles eC₀, two being adjacent if an edge of B_ℓ joins them.
A component Q of B_ℓ is a union of cycles, |Q|/(kN) of them, an even number. The set-wise stabilizer E_Q of Q acts on
the cycles in Q transitively (if eC₀, e'C₀ ⊆ Q then e'e⁻¹ maps Q to the component containing e'C₀, i.e. to Q) and by
automorphisms of Ĝ. So Ĝ[Q] is finite, connected (Q is connected and the cycles are connected), vertex-transitive and of
even order, and has a perfect matching by Lemma 1.3. For each of its edges {C, C'} pick an edge {u, u'} of B_ℓ with
u ∈ C, u' ∈ C'; C − u and C' − u' are paths with an even number of vertices; their alternate edges together with
{u, u'} cover C ∪ C'. Doing this for all matched pairs gives a perfect matching of Q. ∎
For E = Δ, Q_Δ is the *level graph*: vertices 1, …, ℓ, with a ~ b iff |a − b| ∈ J := π(S) ∩ ℤ_{>0}.

**Lemma 4.5 (long slabs are connected).** There is L_c such that B_ℓ is connected for every ℓ ≥ L_c.
*Proof.* Fix words in S for a finite generating set of Δ, and let A bound |π| of all their prefixes. If π(g) ∈ [A+1, ℓ−A],
following these words from g stays in B_ℓ, so g and gδ are joined in B_ℓ for every δ ∈ Δ; as gΔ = L_{π(g)}, each such
"middle" level lies in one component. Since gcd(J) = 1, write 1 = Σ c_j j (j ∈ J) and do the positive steps first: this
joins level n to level n + 1 by a walk of levels inside [n, n + A'] for a fixed A'; so all middle levels lie in one
component once ℓ − 2A > A'. Every vertex near the bottom or top reaches the middle by repeating one s with π(s) > 0
(upwards) or its inverse (downwards). ∎

**Lemma 4.6 (level cycles).** If a ∈ J is even, b ∈ J is odd and gcd(a, b) = 1, then for every odd N ≥ 1 the level graph
on [1, N(a+b)] (distances {a, b}) has a Hamiltonian cycle.
*Proof.* On [1, a+b], σ(x) := x + b for x ≤ a and σ(x) := x − a for x > a is translation by b in ℤ/(a+b), a single cycle
since gcd(b, a+b) = 1; its edges have lengths b and a. Take N translated copies H⁽ⁱ⁾ on the blocks
[i(a+b)+1, (i+1)(a+b)] and merge consecutive ones by a switch (two disjoint cycles, one edge removed from each, two
crossing edges added, give one cycle). If a > b: H⁽ⁱ⁾ contains {x, x+b} for x = i(a+b) + a, and H⁽ⁱ⁺¹⁾ contains
{x+a, x+a+b} (relative position a − b ∈ [1, a]); replace them by {x, x+a}, {x+b, x+a+b}. If a < b: H⁽ⁱ⁾ contains
{z, z+a} for z = i(a+b) + b, and H⁽ⁱ⁺¹⁾ contains {z+b, z+a+b} (relative position b − a ∈ [1, b]); replace them by
{z, z+b}, {z+a, z+a+b}. A block uses different edges for its upper and lower switches (relative positions a vs a − b,
resp. b vs b − a), so the N − 1 switches can be done one after another and give a Hamiltonian cycle. ∎

**Corollary 4.7 (Lemma O, coprime case).** If |Δ| is even and π(S) contains a positive even a and an odd b with
gcd(a, b) = 1 — for instance some π(t) = ±1 together with any even π(s) ≠ 0 — then N(a+b) ∈ P for every odd N with
N(a+b) ≥ L_c. Hence X1(ii) holds for such S.
*Proof.* Lemmas 4.5, 4.6 and Proposition 4.4 with E = Δ: B_ℓ is connected with ℓd vertices, an even number. ∎

**Remark 4.8 (case A has no Δ-invariant perfect matching).** Call *case A* the situation where every s ∈ S with π(s)
even lies in Δ, and ⟨S∩Δ⟩ is odd. Then no odd slab has a Δ-invariant perfect matching: the Δ-orbit of an edge {u, us}
with s ∈ S∩Δ is not a matching (left multiplication by usu⁻¹ maps it to {us, us²}, and s² ≠ 1 since s has odd order
> 1), so a Δ-invariant perfect matching uses only odd-π edges, and each orbit of such an edge covers exactly two whole
levels of different parity — impossible for an odd number of levels. For the same reason Proposition 4.4 with E = Δ never
applies in case A (the level graph has only odd distances, so no odd cycle). Proposition 4.4 with a smaller E still can:
in the example of §4.4, E = V₄ ⊴ Γ, Γ/V₄ ≅ ℤ ⋉ C₃ (α inverts C₃), and Q_E for ℓ = 3 is three triangles joined by
perfect matchings, i.e. the prism K₃ □ P₃, which is Hamiltonian ((0,1),(1,1),(1,2),(1,3),(2,3),(0,3),(0,2),(2,2),(2,1)
after relabelling each level); with B₃ connected this gives 3 ∈ P again. Theorem 4.10 below settles case A without
constructing a matching: the Gallai–Edmonds decomposition is Δ-invariant even though no perfect matching is.

**Remark 4.9 (a pairing version of Prop. 4.4 for 2-groups; proved).** Let E ≤ Δ be a 2-group and let 𝒵 be a spanning
subgraph of Q_E whose components are single edges and cycles of length ≥ 3. An edge {O, O'} of 𝒵 lifts to a perfect
matching between O and O' (the E-orbit of one edge of B_ℓ between them). A cycle Z of 𝒵 lifts, as in the proof of
Prop. 4.4, to |E|/k_Z disjoint cycles of length k_Z|Z| covering its orbits, where k_Z = ord(c_Z) is a power of 2. Call Z
*bad* if k_Z|Z| is odd; then k_Z = 1 and E permutes the |E| lifted odd cycles regularly. *If the bad cycles can be
partitioned into pairs {Z, Z'} with Z and Z' joined by an edge of Q_E, then B_ℓ has a perfect matching.* Proof: the
bipartite graph between the lifts of Z and those of Z' (adjacent when an edge of B_ℓ joins them) is E-equivariant with E
regular on both sides, so it is d-regular with d ≥ 1 and has a perfect matching (König); pair the odd cycles along it
and finish as in Prop. 4.4. ∎ In case A with E a Sylow 2-subgroup and ℓ odd, Q_E has an odd number ℓ[Δ:E] of vertices,
so some odd cycle of 𝒵 must have c_Z ≠ 1 (or be handled as in Prop. 4.4). A cycle inside one level never qualifies: its
holonomy is conjugate to an element of the odd group ⟨S∩Δ⟩ and lies in E, so it is trivial.

**Gallai–Edmonds argument (proved, added 05:59 AM PST; this settles case A and X2).** Let Λ_ℓ be the *level graph* on
[1, ℓ] with a ~ b iff |a − b| ∈ J (J = π(S) ∩ ℤ_{>0}), and say ℓ satisfies **(L)** if Λ_ℓ is connected and, for every
partition [1, ℓ] = 𝒟 ⊔ 𝒜 ⊔ 𝒞 with no edge of Λ_ℓ between 𝒟 and 𝒞 and with 𝒜 ≠ ∅, the graph Λ_ℓ[𝒟] has at most 3|𝒜|
components.

**Theorem 4.10.** Suppose S∩Δ ≠ ∅ and ℓ satisfies (L). Then B_ℓ has a perfect matching iff every component of B_ℓ has
an even number of vertices.
*Proof.* (⇒) is clear. Suppose B_ℓ has no perfect matching; we show that every component of B_ℓ is odd. Let D be the set
of vertices missed by some maximum matching, A := N(D) \ D and C the rest (Gallai–Edmonds decomposition, Lovász–Plummer,
*Matching Theory*, Thm 3.2.1). Then every component of B_ℓ[D] is factor-critical, hence odd. The deficiency
|V(B_ℓ)| − 2ν(B_ℓ) equals c(D) − |A|, where c(D) is the number of components of B_ℓ[D]. So c(D) − |A| ≥ 1 and
D ≠ ∅. D, A and C are invariant under every automorphism of B_ℓ. Left multiplication by Δ acts on B_ℓ by automorphisms,
preserves levels and is transitive on each level, so D, A, C are unions of levels, indexed by 𝒟, 𝒜, 𝒞 ⊆ [1, ℓ].
No edge of Λ_ℓ joins 𝒟 and 𝒞: if a ∈ 𝒟 and b = a + π(t) ∈ 𝒞 with t ∈ S, then {x, xt} (x ∈ L_a) would join D to C.
Δ permutes the components of B_ℓ[D], and the components meeting a level L_a ⊆ D form one Δ-orbit (transitivity on L_a).
Let Q₁, …, Q_r represent the orbits, Δ_i the stabilizer of Q_i, and 𝒟_i the set of levels Q_i meets; the 𝒟_i partition
𝒟. The [Δ:Δ_i] translates of Q_i partition each L_a (a ∈ 𝒟_i) into pieces of equal size, so |Q_i ∩ L_a| = |Δ_i| and
|Q_i| = |Δ_i||𝒟_i|. For s ∈ S∩Δ and x ∈ Q_i, xs ≠ x is a neighbour of x in the same level, hence in Q_i, so |Δ_i| ≥ 2.
Since Q_i is odd, |Δ_i| is odd, hence ≥ 3. Therefore
  1 ≤ c(D) − |A| = Σ_i |Δ|/|Δ_i| − |Δ||𝒜| ≤ |Δ| (r/3 − |𝒜|),   i.e.   r > 3|𝒜|.
If a ∈ 𝒟_i and a + π(t) ∈ 𝒟 (t ∈ S), the edges {x, xt}, x ∈ Q_i ∩ L_a, lie in B_ℓ[D], so a + π(t) ∈ 𝒟_i. Hence each
𝒟_i is a union of components of Λ_ℓ[𝒟], and r is at most the number of these components. By (L), 𝒜 = ∅. Then no edge
of Λ_ℓ leaves 𝒟 (it would end in 𝒞); since Λ_ℓ is connected, 𝒟 = [1, ℓ]. So D is everything, and every component of
B_ℓ is factor-critical, hence odd. ∎

**Lemma 4.11 (condition (L)).** (i) If 1 ∈ J, every ℓ ≥ 1 satisfies (L). (ii) In general, let j* := max J, m := |J|,
let ℓ₁ be such that Λ_n is connected for all n ≥ ℓ₁ (Lemma 4.5 for Γ = ℤ, S = ±J), and L₀ := max(ℓ₁, j*). Then every
ℓ ≥ ℓ₁ with ⌊(ℓ − 2j*)/L₀⌋ ≥ j* satisfies (L).
*Proof.* (i) Λ_ℓ contains the path 1, 2, …, ℓ. A maximal run of consecutive levels of 𝒟 lies in one component of
Λ_ℓ[𝒟]. The level just above a run, if ≤ ℓ, is adjacent to it, so it lies in 𝒜. Distinct runs give distinct such
levels, so there are at most |𝒜| + 1 ≤ 2|𝒜| components.
(ii) Every Λ_ℓ-neighbour of a component K of Λ_ℓ[𝒟] outside K lies in 𝒜 (not in 𝒞, not in another component). Call
K *exceptional* if min K ≤ j* and max K > ℓ − j*. A non-exceptional K has max K + j ∈ [1, ℓ] for all j ∈ J, or
min K − j ∈ [1, ℓ] for all j ∈ J, so it has ≥ m neighbours in 𝒜. Each x ∈ 𝒜 has ≤ 2m neighbours, so it is adjacent to
≤ 2m components. Counting pairs (K, x), there are at most 2|𝒜| non-exceptional components. Exceptional components are
disjoint and each meets [1, j*], so there are at most j* of them. If there is at most one, the total is
≤ 2|𝒜| + 1 ≤ 3|𝒜|. If K ≠ K' are exceptional, each meets every window [x, x + j* − 1] with j* < x ≤ ℓ − 2j* + 1:
a path in K from a level ≤ j* to a level > ℓ − j* moves by steps ≤ j*. Take a window W of L₀ consecutive levels
inside [j* + 1, ℓ − j*]. If W ∩ 𝒜 = ∅, every edge of Λ_ℓ inside W joins two levels of 𝒞 or two levels of one component,
and Λ_ℓ[W] ≅ Λ_{L₀} is connected. So W lies in 𝒞 or in a single component, contradicting that W meets both K and K'.
Hence each of ⌊(ℓ − 2j*)/L₀⌋ disjoint such windows meets 𝒜. So |𝒜| ≥ j* ≥ #(exceptional), and the total is ≤ 3|𝒜|. ∎

**Corollary 4.12.** (a) **X2 holds**, for every ℓ ≥ 1 and not only for odd ℓ: π(S) ⊆ {−1, 0, 1} and π(S) generates
ℤ, so 1 ∈ J; apply Theorem 4.10 and Lemma 4.11(i).
(b) **Lemma O holds whenever |Δ| is even and S∩Δ ≠ ∅.** For every odd ℓ ≥ L_c satisfying (L) (all large ℓ, by
Lemma 4.11), B_ℓ is connected (Lemma 4.5) with ℓ|Δ| vertices, an even number, so ℓ ∈ P. With §4.1, X1(ii) holds
whenever S∩Δ ≠ ∅. This includes all of case A, and all of X1(ii) when the even value of π(s) is 0. Together with
Cor. 4.7, X1(ii) holds unless **S∩Δ = ∅ and no even element of J is coprime to an odd element of J** (case B'; §4.6).
*Remark.* The hypothesis S∩Δ ≠ ∅ is used only to get |Δ_i| ≥ 3. Without it Theorem 4.10 is false: for
Γ = ℤ × C₂, S = {(±1, 0), (±1, 1)}, every slab is connected with an even number of vertices, but no odd slab has a
perfect matching (each level is one colour class of the bipartition by level parity). The decomposition there is
D = odd levels, with one-vertex components (|Δ_i| = 1).

### 4.4 Where Proposition 4.2 is not enough (exact example)
Δ = A₄ on {0,1,2,3}, α := conjugation by the transposition (0 3) (an outer automorphism of A₄), Γ = ⟨γ⟩ ⋉ A₄ with
γδγ⁻¹ = α(δ), S = {γ^{±1}, σ^{±1}}, σ = (1 2 3). Here ⟨S∩Δ⟩ = ⟨σ⟩ has order 3, S₊ = {γ}, and for every line system
(g₁ = γδ, τ_a = γ) K = α(δ⟨σ⟩δ⁻¹) has order 3, so Proposition 4.2 never applies. G is not bipartite. Exact computation
(`code_blind_E/check_e1.py example`, Edmonds' algorithm, matching re-checked): P ∩ [1,9] = {2,3,…,9}, so 3 ∈ P.
By Lemma 4.1 a perfect matching of B₃ must have lines with three F-positions (1,2,3), i.e. it must use σ-edges inside
level 2 as well as inside levels 1 and 3. So a proof of Lemma O must allow even-π edges at levels of both parities.
This example is in case A of Remark 4.8 and is explained by Proposition 4.4 with E = V₄ (Remark 4.8), and also by
Theorem 4.10 (1 ∈ J, B₃ connected with 36 vertices).

### 4.5 Numerical evidence (exact, not a proof)
- `check_ge.py 8` (NMAX=24, NTRIAL=40, NAUT=8, LMAX=13): 1164 random instances with S∩Δ ≠ ∅ (all 24 groups of order
  ≤ 24, |⟨S∩Δ⟩| of either parity, 1–2 further generators with π ∈ {1,…,5}; 665 with 1 ∈ J), every ℓ ∈ [1,13]: 15132
  checks of "B_ℓ has a perfect matching" ⟺ "every component of B_ℓ is even" (Theorem 4.10), 0 mismatches — including
  small ℓ for which Lemma 4.11 does not guarantee (L). Seed 7 (NTRIAL=10, NAUT=4): 190 instances, 2470 checks, 0.
- `check_ham.py ham 3` (NMAX=24, NTRIAL=20, NAUT=6): 596 instances with an even value in J, 2380 pairs (instance, odd
  ℓ ≤ 11 whose level graph has a Hamiltonian cycle, found by exhaustive search); in all of them "B_ℓ has a perfect
  matching" ⟺ "all components of B_ℓ are even", as Proposition 4.4 (E = Δ) predicts. 0 mismatches.
- `check_ham.py cases 4` (NMAX=24, NTRIAL=30, NAUT=6): 568 random X1(ii) instances (|Δ| even, |⟨S∩Δ⟩| odd, some π(s)
  even, |π(s)| ≤ 4): 552 in the coprime case of Corollary 4.7, 16 in case A, 0 in "case B" (J has even elements but no
  coprime even/odd pair; case B' of §4.6 is its part with S∩Δ = ∅); all 16 have an odd element in P ∩ [1,11].
- `check_caseA.py 6` (NMAX=24, NTRIAL=60, NAUT=8): 345 random case-A instances (one generator in Δ with ⟨S∩Δ⟩ odd, plus
  1–2 generators with π ∈ {1,3}). For 336 of them, some odd ℓ ∈ {3,5,7} has B_ℓ connected and the quotient Q_E by a
  Sylow 2-subgroup E of Δ Hamiltonian (DFS; the perfect matching of B_ℓ was then also confirmed), so Prop. 4.4 proves
  Lemma O for these instances. The other 9 (all with Δ = C₃×S₃, so E = C₂ and Q_E has 9ℓ vertices) hit the 2-second
  DFS limit; all 9 have odd elements in P ∩ [1,9]. Seed 5 (NTRIAL=12, NAUT=4): 38 of 38.
- `test_x2_x1.py x1`: random instances with |Δ| even (Δ among 19 groups of even order ≤ 24, up to 6 automorphisms φ each),
  |⟨S∩Δ⟩| odd, some π(s) even, |π(s)| ≤ 3. Seed 1 (defaults): 44 instances (24 bipartite); seed 2 (NMAX=24, NTRIAL=40,
  NAUT=6): 639 instances (333 bipartite). In all of them P ∩ [1,13] has an odd element and contains [9,13].
- `check_e1.py coverage 1` (NMAX=24, NTRIAL=30, NAUT=6): 347 instances with some t ∈ S₊; Corollary 4.3 alone covers 304;
  the other 43 all have an odd element in P ∩ [1,11].

### 4.6 The precise missing step
Lemma O is proved when S∩Δ ≠ ∅ (Cor. 4.12(b); this covers case A of Remark 4.8) and when π(S) contains a positive
even a and an odd b with gcd(a,b) = 1 (Cor. 4.7). It is **open** only in
- **case B'**: S∩Δ = ∅, J has even elements, and no even element of J is coprime to an odd element of J (e.g.
  J = {6, 10, 15} or J = {3, 5, 30}; such J have at least three elements). Two sufficient conditions: (1) by Prop. 4.4 with E = Δ, *the level graph Λ_ℓ has a Hamiltonian cycle for
  some odd ℓ ≥ L_c* — a purely arithmetic statement about distance graphs, plausible, not proved; (2) a version of
  Theorem 4.10 without S∩Δ ≠ ∅. In Theorem 4.10 the bound |Δ_i| ≥ 3 can then fail (Remark after Cor. 4.12). A
  component orbit with |Δ_i| = 1 is a "section": one vertex per level, with trivial holonomy around every closed walk of
  Λ_ℓ[𝒟_i]. One would have to show that such sections cannot carry the deficiency for large odd ℓ. Even ℓ cannot be
  obstructed (Lemma 1.2), so an obstruction confined to the ends of the slab is impossible; an obstruction would have
  to involve components spanning the whole slab. I did not complete this.
  Case B' never occurred in the random tests (π(s) ≤ 5 there). A targeted test, `check_caseB.py 9` (all 10 groups of
  even order ≤ 8 in `groups.py`, up to 3 automorphisms each, S = {t, u, v}^{±1} with (π(t), π(u), π(v)) = (3, 5, 30) or
  (6, 10, 15) and random Δ-parts): 117 generating sets, 65 of them non-bipartite. In all of them 41 ∈ P (the first odd
  length tried), with B₄₁ connected. So there is no sign of a counterexample.
History: before the Gallai–Edmonds argument I treated case A (every even-π generator in Δ, |⟨S∩Δ⟩| odd) by Prop. 4.4
with E a Sylow 2-subgroup. Numerically ℓ ∈ {3,5,7} worked in every case-A instance the search decided (336 of 345,
§4.5), but I had no general proof. Theorem 4.10 supersedes this.
Equivalent forms of Lemma O: (a) for some odd ℓ and some line system there is a matching F as in Lemma 4.1;
(b) in the transfer digraph whose states are the edge sets crossing a cut (finite, since edges span at most R levels),
the strongly connected component of the empty state is aperiodic (it has period 1 or 2, and closed walks of every large
even length exist by Lemma 1.2).
Where my other attempts (before §4.3) stopped:
1. Tutte barriers (case R = 1): a maximal barrier has only factor-critical components, but I could not rule out barriers
   that cut H-cosets into pieces.
2. Perfect 2-matchings: with t ∈ S₊ and π(s) = 2m, weights ½ on the line edges and on the s-edges between levels 1 and
   2m+1 give a perfect fractional matching of B_{2m+1}; its support is a union of cycles of length ord(c)(2m+1),
   c = s t^{−2m}-conjugate. When ord(c) is odd the odd cycles must be paired by disjoint augmenting paths; I could do this
   only when the subgroup generated by the reachable conjugates is even, i.e. again under Proposition 4.2.
3. A Hall-type argument in the style of BKS Lemma 9.1(ii) with "half-level" boundary states: it would need a
   non-bipartite expansion statement (Tutte slack for long periodic slabs), which I could not prove.

## 5. X2 — VALID (Theorem 4.10 with Lemma 4.11(i); in fact for every ℓ, not only odd ℓ)

Setting: π(S) ⊆ {−1,0,1}, S∩Δ ≠ ∅, H := ⟨S∩Δ⟩, ℓ odd. Claim: B_ℓ has a perfect matching iff every component of B_ℓ
has an even number of vertices.
**Proof.** π(S) generates ℤ and lies in {−1, 0, 1}, so 1 ∈ J. By Lemma 4.11(i) every ℓ ≥ 1 satisfies (L), and
Theorem 4.10 applies since S∩Δ ≠ ∅. ∎ (Mechanism: the Gallai–Edmonds sets D, A, C are unions of levels. Each
factor-critical component of D meets each of its levels in |Δ_i| vertices, an odd number ≥ 3 because S∩Δ-edges stay
inside it. So each Δ-orbit of D-components contributes at most |Δ|/3 to c(D). There are at most |𝒜| + 1 orbits, one per
run of consecutive D-levels. The deficiency c(D) − |A| ≤ |Δ|((|𝒜|+1)/3 − |𝒜|) can be positive only if 𝒜 = ∅, and then
D is everything, so every component is odd.) The partial results below were obtained before this proof; they remain
correct and are kept as cross-checks.
- (⇒) A perfect matching restricts to a perfect matching of each component. VALID.
- (⇐) when |H| is even: B_ℓ has a perfect matching by X1(i) (§2). VALID.
- (⇐) when |Δ| is odd: B_ℓ has ℓd vertices, an odd number, so some component is odd; the claim holds vacuously. VALID.
- (⇐) when ℓ = 1: the components of B₁ are the H-cosets in L₁ (edges inside a level come only from S∩Δ), so the
  hypothesis forces |H| even. VALID.
- (⇐) whenever Proposition 4.2 applies to B_ℓ. VALID.
- (⇐) whenever, for some E ≤ Δ, the quotient Q_E of B_ℓ (Proposition 4.4) has a Hamiltonian cycle: Proposition 4.4 is
  then exactly X2's equivalence. VALID. In X2's setting E = Δ never works (Remark 4.8: the level graph has only distance
  1), but proper subgroups can (§4.4: E = V₄, ℓ = 3).
- (⇐) in general (|H| odd, |Δ| even, ℓ ≥ 3): Theorem 4.10, as above. Example of what this says: with S₊ = {t} and
  S₀ := S∩Δ, the components of B_ℓ are K_ℓ-cosets of lines, K_ℓ := ⟨φ^a(S₀) : 1 ≤ a ≤ ℓ⟩ (φ = conjugation by t), so X2
  says "B_ℓ has a perfect matching iff |K_ℓ| is even", whereas Proposition 4.2 only uses the odd a.
- Evidence: `test_x2_x1.py x2` (all 24 groups of order ≤ 24 in `groups.py`, up to 6 automorphisms φ each, 1–2 pairs in
  S∩Δ, 1–2 generators of π = 1, ℓ ∈ {1,3,5,7}): seed 1 (defaults) 303 generating sets, seed 2 (NMAX=24, NTRIAL=40,
  NAUT=6) 3054 generating sets; 0 mismatches between "perfect matching" and "all components even".

## 6. X3 — NOT RECONSTRUCTED (VALID except non-bipartite G in case B' of §4.6, which needs Lemma O)

Conventions: Γ acts on [0,1]^Γ by (g·ω)(h) = ω(g⁻¹h) and on subsets of edges of G by λ_g. An FIID perfect matching is
a measurable Φ, defined on a conull invariant set, with Φ(ω) a perfect matching of G and Φ(g·ω) = λ_g Φ(ω).
Structure: a finitely generated group is two-ended iff it has a finite normal subgroup Δ with Γ/Δ ≅ ℤ or Γ/Δ ≅ D_∞
(Wall; see Scott–Wall, *Topological methods in group theory*, 1979, Thm 5.12).

**6.1 "Only if" — VALID (re-derivation of Prop 4.1 of item (3)).** Suppose N ⊴ Γ is finite of odd order with Γ/N ≅ ℤ;
take Δ = N and π the quotient map. For a perfect matching M and n ∈ ℤ let X_n(M) be the number of M-edges with one end in
π⁻¹((−∞, n]) and the other in π⁻¹([n+1, ∞)) (at most Rd). An edge counted in X_n but not in X_{n−1} has lowest level n;
one counted in X_{n−1} but not in X_n has highest level n. Every vertex of L_n is covered by exactly one M-edge, which
lies inside L_n or has lowest or highest level n; so these two numbers sum to d − 2·#(M-edges inside L_n), and
X_n − X_{n−1} ≡ d (mod 2). With d odd, X_n ≡ X₀ + n. Let f(ω) := X₀(Φ(ω)) mod 2 and π(γ) = 1. λ_γ maps the cut
between levels −1, 0 to the cut between 0, 1, so f(γ·ω) = X_{−1}(Φ(ω)) mod 2 = f(ω) + 1. Hence f is invariant under
γ², which has infinite order, so it acts ergodically (the restriction of a Bernoulli shift to an infinite cyclic subgroup is
a Bernoulli shift of ℤ). Thus f is a.s. constant, contradicting f(γ·ω) = f(ω) + 1 and the invariance of the measure.
This uses nothing about S. ∎

**6.2 "If".** Assume Γ is two-ended without a finite normal subgroup of odd order with quotient ℤ.

*Case Γ/Δ ≅ D_∞ — VALID (re-derivation of Prop 4.2 of item (3)).* S̄ generates D_∞, so not all of S̄ lies in the infinite
cyclic subgroup of index 2: some s ∈ S maps to a reflection. Then s² ∈ Δ, so s has finite order; the order is even, since
an odd order k would give s = (s²)^{(k+1)/2} ∈ Δ. The s-edges form disjoint cycles g⟨s⟩ of even length (a single edge
if s² = 1); in each, take the perfect matching containing {v, vs} where v has the largest label. This is an FIID perfect
matching, for every S. (In this case the hypothesis of X3 holds automatically: a finite N with Γ/N ≅ ℤ would contain Δ,
making ℤ a quotient of D_∞, whose abelianization is finite.)

*Case Γ/Δ ≅ ℤ.* By the uniqueness in §1, the hypothesis says |Δ| is even.
(a) |⟨S∩Δ⟩| even — VALID: in each coset gH (H = ⟨S∩Δ⟩) choose, as a function of the labels, the lexicographically least
perfect matching of the induced graph (it exists by §2). Equivariant and measurable.
(b) G bipartite — VALID by **BKS Lemma 9.1(ii)** (Bowen–Kun–Sabok, arXiv:2106.01988, tex label `HxZ`), exact statement
used: *"Consider a group Γ = ℤ ⋉ Δ, where Δ is a finite group, with a finite symmetric generating set for Γ such that the
corresponding Cayley graph is bipartite. (ii) If Δ has even order and Γ ↷ V is a free Borel action, then its Schreier
graphing admits a Borel perfect matching."* Hypotheses: Γ = ⟨γ⟩ ⋉ Δ (§1); S finite symmetric generating, G bipartite; |Δ|
even; the Bernoulli shift restricted to its free part (a conull invariant Borel set) is a free Borel action. From a Borel
perfect matching 𝓜 of its Schreier graph (edges {x, s·x}) put Φ(ω) := {{g, gs} : {g⁻¹·ω, s⁻¹g⁻¹·ω} ∈ 𝓜}: g ↦ g⁻¹·ω is
a bijection of Γ onto the orbit carrying G-edges onto Schreier edges, so Φ(ω) is a perfect matching of G, and
Φ(h·ω) = λ_h Φ(ω). I read the proof of Lemma 9.1 in /tmp; I did not re-prove it.
(c) G not bipartite: some π(s) is even (§3); whenever Lemma O holds for (Γ,S), gcd(P) = 1 and the slab criterion below
gives an FIID perfect matching. So this case is VALID when S∩Δ ≠ ∅ (Cor. 4.12(b)), when π(S) contains a positive
even a and an odd b with gcd(a,b) = 1 (Cor. 4.7), and in the sub-cases of §4.2. For abelian Γ it is covered by
Weilacher's theorem (§8, cited: Borel perfect matchings for every free Borel action, hence FIID by the transfer in (b)).
It remains **conditional on Lemma O** only for non-abelian Γ in case B' of §4.6 (S∩Δ = ∅, no coprime even/odd pair in
π(S)). It is also VALID
when some symmetric T ⊆ S satisfies (a), (b), Cor. 4.7 or the sub-cases of §4.2 for (Γ_T, T) — by the coset lift: given an FIID
perfect matching Φ_T of Cay(Γ_T, T), on each left coset gΓ_T use λ_g Φ_T(g⁻¹·ω restricted to Γ_T); this does not
depend on the choice of g by Γ_T-equivariance, and the union is an FIID perfect matching of Cay(Γ,T) ⊆ G (for finite
Γ_T of even order use Lemma 1.3 and a label-defined choice).

*Slab criterion (re-derivation of Prop 4.3 of item (3)).* If gcd(P) = 1 then, by Lemma 1.1, P ⊇ [L₀, ∞) for some L₀.
Let Y_n := max of the labels on L_n (i.i.d., continuous). Mark n if Y_n > Y_{n'} for all n' ≠ n with |n' − n| ≤ L₀.
Marked levels are more than L₀ apart; each n is marked with probability 1/(2L₀+1) and the events for indices more than
2L₀ apart are independent, so a.s. there are infinitely many marked levels in both directions. Between consecutive marked
n₁ < n₂, G[π⁻¹([n₁+1, n₂])] ≅ B_{n₂−n₁} has a perfect matching (n₂ − n₁ ≥ L₀ + 1); take the one whose list of edges,
encoded by sorted label pairs, is lexicographically least. The union is an FIID perfect matching. ∎

**Verdict on X3.** "Only if" VALID for every S. "If" VALID for Γ/Δ ≅ D_∞, and for Γ/Δ ≅ ℤ when G is bipartite, when
S∩Δ ≠ ∅, when π(S) has a coprime even/odd pair, or in the sub-cases of §4.2 / sub-instances. In the remaining
non-bipartite case (case B' of §4.6, Γ non-abelian) it is VALID conditional on Lemma O. So X3 (and "independent of S")
is NOT RECONSTRUCTED in full; the only missing input is Lemma O in case B'. In particular, if Γ/Δ ≅ ℤ and |Δ| is even,
Cay(Γ,S) has an FIID perfect matching for every S that meets Δ. Sub-instances do not reach case B' in general: a
T ⊆ S still has T∩Δ = ∅ and no coprime even/odd pair in π(T), though it may be bipartite and then BKS applies.

## 7. X4 — NOT RECONSTRUCTED (VALID except non-bipartite G in case B', as for X3)

Let Γ ↷ X be a free Borel action on a standard Borel space, Schreier graph x ~ s·x, and fix a Borel linear order ≺ on X.
- Γ/Δ ≅ D_∞: with s as in 6.2, the ⟨s⟩-orbits are cycles of length ord(s) (freeness); take the perfect matching of each
  cycle containing {y, s·y}, y the ≺-least point. Borel. VALID.
- Γ/Δ ≅ ℤ, |⟨S∩Δ⟩| even: the H-orbits induce copies of Cay(H, S∩Δ) (connected, vertex-transitive, even); take the
  ≺-lexicographically least perfect matching of each. VALID.
- Γ/Δ ≅ ℤ, G bipartite: BKS Lemma 9.1(ii) as quoted in 6.2, verbatim (free Borel action). VALID (cited).
- Γ/Δ ≅ ℤ, gcd(P) = 1 (Borel slab criterion, my proof): Δ acts freely with finite orbits, Y := X/Δ is standard Borel
  (≺-least points form a Borel transversal), and γΔx := Δγx is a free Borel ℤ-action on Y (Δ ⊴ Γ; γ^kx = δx forces
  γ^k = δ, so k = 0). In the orbit of x₀ the Δ-orbits Δγⁿx₀ are the levels, and s maps level n to level n + π(s);
  g ↦ g⁻¹·x₀ is an isomorphism of G onto the Schreier graph of the orbit taking π⁻¹(n) to level −n. Let A ⊆ Y be a
  Borel maximal independent set of the bounded-degree Borel graph y ~ γʲ·y (1 ≤ |j| ≤ L₀) (Kechris–Solecki–Todorcevic,
  *Borel chromatic numbers*, Adv. Math. 1999, Prop. 4.2). Consecutive points of A in a ℤ-orbit are at distance in
  [L₀+1, 2L₀+1] ⊆ P; the region strictly above one and up to the next is a copy of a slab B_k, k ∈ P (B_k is isomorphic
  to its mirror image G[π⁻¹([−k,−1])] by λ_{γ^{−k−1}}). Take the ≺-lexicographically least perfect matching of each
  region. Borel. VALID.
- Hence X4 holds in every case where X3's "if" was proved above (in particular for non-bipartite G when S∩Δ ≠ ∅, by
  Cor. 4.12, or when π(S) has a coprime even/odd pair, by Cor. 4.7), and is conditional on Lemma O for non-bipartite G
  in case B' (non-abelian Γ; abelian Γ: Weilacher, cited). NOT RECONSTRUCTED in full, same missing step.

## 8. X5 — literature finding

**X1(ii) (the slab statement): NEW AS FAR AS WE CAN TELL.**
**X3/X4 for non-bipartite Cayley graphs: partly KNOWN.** For *abelian* two-ended Γ (Γ ≅ Δ × ℤ, Δ finite abelian) the
Borel statement, for every S, bipartite or not, is in Weilacher, arXiv:2104.14646, Theorem labelled `th:Z^d` (tex lines
97–103), statement 2: for a marked group (Γ,S) with Γ = Δ × ℤ^d abelian, d = 1, and the free part of the Bernoulli shift,
χ'_B(G(a,S)) = |S| iff Δ has even order. "Marked group" (tex line 75) only requires S finite, symmetric, generating,
1 ∉ S; G(a,S) is the Schreier graph, |S|-regular for free actions, so a Borel |S|-edge-colouring consists of Borel
perfect matchings, and the paper notes (line ~105, citing Jackson–Kechris–Louveau) that every free Borel action embeds
equivariantly into the free part of the Bernoulli shift. So X3 and X4 are known for abelian Γ, including non-bipartite S.
The proof there (§"Free rank 1", tex lines 639–700) passes to Δ = ℤ/2 through an index-2 subgroup and uses explicit colouring
protocols; it does not go through slabs, and it needs Δ abelian.
For non-abelian Γ with Γ/Δ ≅ ℤ and non-bipartite G I found no earlier proof: NEW AS FAR AS WE CAN TELL (in my
reconstruction proved except in case B' of §4.6). X2 and Theorem 4.10 likewise appear nowhere in the sources below;
their only outside input is the standard Gallai–Edmonds structure theorem.
So the claim of X5 as worded ("no earlier proof of X3 for non-bipartite Cayley graphs") is **too broad**: it should exclude
the abelian case (Weilacher).
Sources checked (copies only in /tmp/blindE): BKS arXiv:2106.01988 (Theorem 1.4 = label `fiid`: bipartite only; Lemma 9.1;
Prop. 9.7, bipartite only); Weilacher arXiv:2104.14646 (as above; also Prop. `prop:Zexample`, Δ × ℤ with |Δ| odd: no Baire
measurable perfect matching); Murray arXiv:2612.10338 (submitted 7 Dec 2026; abstract, introduction, Thm 3.1, Cor 3.5:
bipartite Schreier graphs only, with a generator in Δ); Csóka–Lippner arXiv:1211.2374 (non-amenable only); Lyons–Nazarov
arXiv:0911.0092 (bipartite non-amenable); Bencs–Hrušková–Tóth arXiv:2106.12530 (non-amenable); search-engine snippets of
G. Kun's 2025 Winter School slides "On the measurable Hall condition" (bipartite statement). Web searches (3): "factor of iid
perfect matching two-ended group Cayley graph non-bipartite"; "Borel perfect matching Schreier graph virtually cyclic group
finite normal subgroup even order 2026"; "Lyons-Nazarov question factor of iid perfect matching amenable non-bipartite
Cayley graph two-ended semidirect product Z finite group 2025 2026". BKS itself states that the non-bipartite case is
"much more technical" and asks Question 1.5 only for one-ended graphs. I also used the source list of
`audit_hostile_B.md` §4.

## 9. Numerics (evidence only; exact; scripts in `code_blind_E/`)

- `groups.py`: 24 finite groups (all orders ≤ 24 used: C2, C3, C4, V4, C5, C6, S3, C7, C8, C2×C4, C2³, D4, Q8, D5, C10,
  A4, D6, C12, C3×S3, Dic3, C9, C3×C3, S4, C2×A4) as permutation groups with exact multiplication tables, all their
  automorphisms, and Γ = ℤ ⋉_φ Δ with elements (n, i) = γⁿd_i. `kernel_and_index` computes ⟨S⟩ ∩ Δ and π(⟨S⟩) exactly,
  so only generating sets are used.
- `slabs.py`: slab graphs; perfect matchings by Edmonds' blossom algorithm (networkx, maximum-cardinality matching); every
  positive answer is re-checked as a perfect matching; bipartiteness of G decided exactly on a finite central quotient.
- `test_x2_x1.py` (X2 and X1(ii)), `check_e1.py` (the §4.4 example; coverage of Corollary 4.3), `check_ham.py`
  (Proposition 4.4 with E = Δ; case classification A/B/C), `check_caseA.py` (Proposition 4.4 with E a Sylow 2-subgroup
  on case-A instances), `check_ge.py` (Theorem 4.10: perfect matching vs. all components even, S∩Δ ≠ ∅, all ℓ ≤ 13),
  `check_caseB.py` (case B': first odd ℓ ≥ 41 in P).
- Results: §4.5 and §5. All runs used `nice -n 10`, `PYTHONDONTWRITEBYTECODE=1`, one core; each run took a few minutes
  at most. Commands (in `code_blind_E/`, all prefixed by `PYTHONDONTWRITEBYTECODE=1` and `nice -n 10`):
  `NMAX=24 NTRIAL=40 NAUT=6 python3 -B test_x2_x1.py x2 2` (and `x1 2`), the same with defaults and seed 1,
  `NMAX=24 NTRIAL=30 NAUT=6 python3 -B check_e1.py coverage 1`, `python3 -B check_e1.py example`,
  `NMAX=24 NTRIAL=20 NAUT=6 python3 -B check_ham.py ham 3`, `NMAX=24 NTRIAL=30 NAUT=6 python3 -B check_ham.py cases 4`,
  `NMAX=24 NTRIAL=60 NAUT=8 python3 -B check_caseA.py 6`, `NMAX=24 NTRIAL=12 NAUT=4 python3 -B check_caseA.py 5`,
  `NMAX=24 NTRIAL=40 NAUT=8 LMAX=13 python3 -B check_ge.py 8`, `NMAX=24 NTRIAL=10 NAUT=4 LMAX=13 python3 -B check_ge.py 7`,
  `NMAX=8 NTRIAL=4 NAUT=3 python3 -B check_caseB.py 9`.

## 10. Weakest points

1. **Theorem 4.10 and Lemma 4.11 are new and carry most of the weight.** X2, X1(ii) when S∩Δ ≠ ∅, and through them
   most of X3/X4 rest on them. They were found and written in the last two hours of the session. I re-checked each step,
   and the numerics agree (15132 checks, 0 mismatches), but an independent audit should start there. The two places to
   look hardest: that the Gallai–Edmonds sets are unions of whole levels (Δ-invariance plus transitivity of Δ on each
   level), and the window argument for exceptional components in Lemma 4.11(ii). Proposition 4.4, Lemma 4.6,
   Corollary 4.7 and Remark 4.9 are also my own (shorter; Prop. 4.4 checked numerically on 2380 cases).
2. **Lemma O is not proved in case B'** (S∩Δ = ∅ and no even element of π(S) coprime to an odd one). X1(ii), the "if"
   half of the gcd statement and the non-bipartite non-abelian case of X3/X4 remain open there. Case B' needs three
   different values |π(s)| ≥ 3, the even ones ≥ 6. It never occurred in the random tests; a targeted test (117 sets,
   |Δ| ≤ 8, §4.6) found 41 ∈ P every time, which is evidence only.
3. The bipartite case of X3/X4 is taken from BKS Lemma 9.1(ii) as a citation. I read its proof but did not re-prove it,
   and its proof is short on details (the block/Hall construction); my verdict there is only as good as that lemma.
   (When S∩Δ ≠ ∅ the bipartite case is also covered by Cor. 4.12 — but then G is bipartite only if ⟨S∩Δ⟩ has even
   order, which X1(i) already handles.)
4. Gallai's lemma (Lemma 1.3), the Gallai–Edmonds structure theorem (Lovász–Plummer Thm 3.2.1), the two-ended structure
   theorem (Scott–Wall Thm 5.12) and the Borel maximal independent set lemma (Kechris–Solecki–Todorcevic Prop. 4.2) are
   cited, not re-proved; all are standard.
5. The numerics test random generating sets of small groups (|Δ| ≤ 24, |π(s)| ≤ 5, slabs up to length 13); they are
   evidence only.
6. X5: the literature search is limited to the sources listed in §8; Weilacher's abelian theorem shows the novelty claim
   as worded is too broad, and other special cases might also exist in print.
