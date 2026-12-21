Curated by Paata Ivanisvili.

# Blind reconstruction B — level-2 brief (target `fiid-o2`, problem N196, the general Borel statement)

You are a BLIND RECONSTRUCTOR at level 2. You are given the main claim and the statements of the intermediate results of a
route that a hostile audit found valid. Prove each of them yourself (you may change the route), or show that one is false.
A level-1 reconstruction already settled the two examples of sheet item (5)(d) and every set with an element of
t-exponent ±2 or ±4; it did not settle the general claim P0 below.

**Allowed reading:**
- the problem sheet `problems/N196-*/problem.tex`, including "Our progress" (items (1)–(7) are verified);
- this brief and `targets/ROLES.md`;
- the verified material behind sheet item (5): `targets/fiid-matchings/constructor_D.md`,
  `targets/fiid-matchings/audit_hostile_D.md`, `targets/fiid-matchings/blind_reconstruction_D.md`, and in
  `targets/fiid-matchings/AUDIT.md` the sections on constructors C and D;
- the literature: Bowen–Kun–Sabok arXiv:2106.01988 [BKS]; Weilacher, *Borel edge chromatic numbers of Schreier graphs*,
  arXiv:2104.14646; Conley–Jackson–Marks–Seward–Tucker-Drob arXiv:2009.06721 [CJMST]; Lovász–Plummer, *Matching Theory*
  [LP]; textbooks; anything else in print.

**Forbidden:** every other file in `targets/fiid-o2/` (constructor, audit, blind A, code and AUDIT.md files); every file in
`targets/fiid-mapping-tori/`; in `targets/fiid-matchings/`, all files of constructor E and the other sections of
`AUDIT.md`; `targets/*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history (`git log`, `git show`,
`git diff`) of these files and of `targets/fiid-o2/`. Write only `targets/fiid-o2/blind_reconstruction_B.md` and code in
`targets/fiid-o2/code_blind_B/`.

## Setting and conventions (as in sheet item (5))
- Γ = Z² ⋊_ρ Z with (v,n)(w,m) = (v + ρⁿw, n + m), where ρ = [[0,−1],[1,−1]] (rows; order 3, the *tricosm* group) or
  ρ = [[1,−1],[1,0]] (order 6, the *hexacosm* group). t = (0,1), e₁ = ((1,0),0), e₂ = ((0,1),0); for g = (v,n),
  h(g) = n is the *t-exponent*, χ(g) := h(g) mod 2, and g is *odd* or *even* according to χ(g). *Translations* are the
  elements (v,0), v ≠ 0. We write (w,m) = (w,0)t^m.
- S ⊂ Γ is a finite symmetric generating set with 1 ∉ S; S_odd is the set of odd elements of S, S_even the set of even
  ones; Cay(Γ,S) has edges {x, xs}, s ∈ S. For c ∈ S the *c-columns* are the left cosets g⟨c⟩.
- *Borel(S)* (Borel-matchable): for every free Borel action of Γ on a standard Borel space X, the Schreier graph 𝒢_S(X)
  has a Borel perfect matching. Borel(S) implies that Cay(Γ,S) has an FIID perfect matching (constructor_D §3.2).

## Verified inputs you may use as black boxes (check their hypotheses where you use them)
- The verified items (1)–(7) of the N196 sheet.
- From `targets/fiid-matchings/constructor_D.md`: the definitions (H1\*), (H2\*), holes and defects, and Lemma T\* (§4.5);
  the reduction §3.2 and import I1 (§3.3); Theorems B and B″ and Corollary C′ (§6.1–6.3); Lemma 6.1 (§6.4); Lemma F0
  and Corollary F (§6.5).
- From `targets/fiid-matchings/blind_reconstruction_D.md`: Lemma G (gluing) with condition (TL), and the splicing remark
  of its Section 2. Check the proof of Lemma G yourself.
- **Theorem K** (verified by a hostile audit and an independent blind reconstruction). Let Γ be the tricosm or the
  hexacosm group and S a finite symmetric generating set containing an element c with h(c) = ±2m, where m ≥ 1 and 3 ∤ m,
  and an odd element a with ac ≠ ca. Then Borel(S).

## Main claim
- **P0 (corrected general statement).** In both groups, if S is a finite symmetric generating set and ⟨S_odd⟩ has
  infinite index in Γ, then Borel(S). In particular every generating set in the class described in sheet item (5)(d) is
  Borel-matchable. With (5)(c), every Cay(Γ,S) has an FIID perfect matching, and with (4)(a) every Cayley graph of each
  of the ten closed flat 3-manifold groups has one.

## Waypoints (level 2: statements only; prove each)

**P1 (switching tools).**
- *Lemma S (one-step switch).* Let c ∈ S have infinite order, and let P ≠ Q be perfect matchings of Cay(Γ,S) made of
  c-edges. Assume that the ordered pair (P,Q) has a transition system in the sense of (H2\*) with constants D, ℓ, k₀ (a
  perfect matching 𝒫 of Act(P,Q), base points and bridges, (H2\*a), and (H2\*b) for both orientations). Put
  r₁ := D + ℓ + 4. Then for every finite F ⊆ Γ there is a perfect matching M of Cay(Γ,S) that agrees with P at every
  vertex of B(F,1) and with Q at every vertex outside B(F,r₁).
- *Lemma Sp (splicing).* Let Q₀, …, Q_d be perfect matchings of Cay(Γ,S), and r₁ ≥ 1, such that for each i < d and every
  finite F′ there is a perfect matching that agrees with Q_i on B(F′,1) and with Q_{i+1} outside B(F′,r₁). Then for
  every finite F there is a perfect matching that agrees with Q₀ on B(F,1) and with Q_d outside B(F, 1 + d·r₁).
- *Proposition C (adjacent transition systems suffice).* Let c ∈ S have infinite order, q ≥ 2, and
  Φ = {P_r : r ∈ Z/q} a family of perfect matchings of Cay(Γ,S) made of c-edges with L_kP_r = P_{r+h(k)} for all k ∈ Γ.
  If every pair (P_r, P_{r+1}), r ∈ Z/q, has a transition system in the sense of (H2\*), then Borel(S) (through Lemma G
  with Π₀ = P₀).
- *(H2⁺) and Lemma S⁺.* (H2⁺) is (H2\*) except that in (b) a gadget for (M,M′) may use any sub-list
  β^{i₁}, …, β^{i_{k′}} of the bridges of its pair: defects (t₁^i, t₂^i) on these bridges only, and k′ + 1 disjoint edges
  forming a perfect matching of the 2k′ + 2 points y(s), y′(s′), z^i(t₁^i), z^i(t₂^i). Lemma S⁺: Lemma S and Proposition
  C hold with (H2⁺) in place of (H2\*); in Proposition C, when L_t is an automorphism with L_tP_r = P_{r+1}, it suffices
  that the single pair (P₀, P₁) has an (H2⁺) transition system.

**P2 (tricosm: odd column generators).**
- *Lemma 10.1 (two-phase systems from pairings).* Let a ∈ S be odd with a³ central, P_π := {{g, ga} : χ(g) = π} for
  π ∈ Z/2, and Φ := {P₀, P₁}. Let E ⊆ S be a finite set of even elements, and 𝒫 a perfect matching of the set of
  a-columns in which every pair can be written {κ, κ′} with a point x ∈ κ and an element b ∈ E such that xb ∈ κ′. Then
  (H1\*) and (H2\*) hold with k₀ = 0, ℓ = 6 and D := max{|a^{−j}ba^j|_S : b ∈ E, j ∈ {0,1,2}}. Hence Borel(S).
- *Theorem B‴.* Let Γ be the tricosm group and a ∈ S odd. Each of the following implies Borel(S):
  (i) 3 ∤ h(a), and some even b ∈ S satisfies ab ≠ ba;
  (ii) a is central (a = t^{h(a)}, 3 | h(a)), and some even b = (w_b, h_b) ∈ S has w_b ≠ 0 and 3 | h_b;
  (iii) a is central, and there are even b₁, b₂ ∈ S with gcd(h(b₁), h(a)) = 1 and b₂ ∉ ⟨a, b₁⟩;
  (iv) a is central, and a together with S_even generates a subgroup of finite index in Γ.
  (The route for (iv) uses a perfect matching of a finite connected vertex-transitive graph of even order; cite the
  exact classical result you use.)

**P3 (tricosm case split).** In the tricosm group let S satisfy (ii)–(iv) of Lemma 6.1 of constructor D (no non-trivial
translation, every odd element of S has |h| ≥ 3, ⟨S_odd⟩ of infinite index). Then one of the following holds:
(T1) some odd a ∈ S has 3 ∤ h(a); then ⟨S_odd⟩ is infinite cyclic, every odd element of S commutes with a, and some
even b ∈ S does not commute with a, so B‴(i) applies; (T2) every odd element of S has t-exponent in 3Z and one of them is
not central; then S has an even c with h(c) = 2m, 3 ∤ m, not commuting with it, so Theorem K applies; (T3) every odd
element of S is central; then for an odd a ∈ S the subgroup ⟨a, S_even⟩ has index at most |h(a)|/3, so B‴(iv) applies.

**P4 (hexacosm: odd columns with 2q phases).**
- *Lemma O.1.* Let a = (w_a, q) ∈ Γ with q ≥ 1 odd, a^j = (A_j, qj). For v ∈ Z² and ε ∈ {0, …, q−1} put
  κ(v,ε) := (v,ε)⟨a⟩ and y_{v,ε}(j) := (v,ε)a^j = (v + ρ^εA_j, ε + qj); every element of Γ is y_{v,ε}(j) for exactly
  one (v,ε,j). For r ∈ Z/2q let P_r := {{g, ga} : (h(g) − r) mod 2q ∈ {0, …, q−1}}. Each P_r is a perfect matching made
  of a-edges, L_kP_r = P_{r+h(k)}, P_r and P_{r+1} differ exactly on the columns of type ε ≡ r (mod q), and P_r,
  P_{r+q} differ on every column. On a column of type ε ≡ r, a point y(s) is a hole for (P_r, P_{r+1}) iff
  h(y(s)) ≡ r (mod 2q), and a hole for (P_{r+1}, P_r) iff h(y(s)) ≡ r + q (mod 2q).
- *Lemma O.2 (odd elements of the hexacosm group).* Let a = (u, q) with q odd. (i) a⁶ = t^{6q}, which is central.
  (ii) For U ∈ Z², (U,0)⁻¹a(U,0) = (u − (I−ρ^q)U, q). If 3 ∤ q, then det(I − ρ^q) = 1 and U := (I−ρ^q)⁻¹u gives
  (U,0)⁻¹a(U,0) = t^q. If 3 | q, then ρ^q = −I, and some U gives (U,0)⁻¹a(U,0) = t^q iff u ∈ 2Z². (iii)
  (U,0)⁻¹(w,n)(U,0) = (w + (ρⁿ−I)U, n); for 6 | n this is (w,n). (iv) Let c = (w_c, 2m) with 3 ∤ m commute with a. If
  (U,0)⁻¹a(U,0) = t^q, then (U,0)⁻¹c(U,0) = t^{2m}. If 3 | q, then u ∈ 2Z².
- *Theorem O.* Let Γ be the hexacosm group and S a finite symmetric generating set containing t^q for some odd q ≥ 1 and
  an element b = (w, 6k) with k ≠ 0 and w ≠ 0. Then Borel(S). (The route: Proposition C with Lemma S⁺ for the 2q phases
  of Lemma O.1 with a = t^q; the adjacent switch (P₀, P₁) is built from the routes b^L and b^{−L}, L = q/gcd(q,6k),
  with hops of three positions on the columns of other types, the two orientations using different bridges. You may
  find another system.)

**P5 (hexacosm case split).** In the hexacosm group let S satisfy (ii)–(iv) of Lemma 6.1. Then (A) some c ∈ S with
h(c) ≡ ±2 (mod 6) does not commute with some odd a ∈ S, and Theorem K applies; or (B) for some odd a ∈ S and U ∈ Z², the
map φ(g) := (U,0)⁻¹g(U,0) sends a to t^{h(a)}, and S contains a non-central b with h(b) ∈ 6Z ∖ {0}; then Theorem O
applies to φ(S), and Lemma F0 transfers Borel(φ(S)) to S.

**P6 (test sets).** Check your arguments on: hexacosm {t^{±5}, (e₁t⁶)^{±1}} and {(e₁t⁵)^{±1}, ((1,1)t⁶)^{±1}}; tricosm
{(e₁t⁵)^{±1}, (e₂t⁶)^{±1}}, {(t³)^{±1}, (t⁸)^{±1}, (e₁t⁸)^{±1}} and {t^{±15}, (e₁t^{10})^{±1}, (2e₁t^{10})^{±1}, (t⁶)^{±1}}.
For each, say whether it generates Γ, whether it lies in the class of (5)(d), and which waypoint gives Borel(S).

**P7 (scope).** Confirm or refute: when ⟨S_odd⟩ has finite index, none of the above gives Borel(S); for example
S = {t^{±1}, (e₁t)^{±1}}. (A Borel result for such S is not claimed; anything you find is a bonus.)

## What to deliver
- For each of P0–P7: VALID (your own complete proof), INVALID (counterexample or the exact failing step), or NOT
  RECONSTRUCTED (what is missing). Record that this is a level-2 reconstruction. Priority: P4 and P5 (the hexacosm),
  then P2 and P3 (the tricosm), then P1, P0, P6, P7. For P1 you may cite your own proofs of equivalent statements if you
  prove them in your file.
- Check every hypothesis of each verified input and each external theorem you use; quote the exact statement and number.
- Finite computations (for example the switching gadgets of Theorem O checked by group multiplication, or the case
  split run over a box of generating sets) are welcome as evidence in `code_blind_B/` (at most 2 cores, `nice -n 10`,
  files < 1 MB). They are not proofs of the infinite statements.
- Start the file early with your reading record (every file opened, with PT times from `TZ=America/Los_Angeles date`)
  and save incrementally.
