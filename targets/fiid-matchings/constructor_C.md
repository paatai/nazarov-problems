# Constructor C — target `fiid-matchings` (problem N196)

Curated by Paata Ivanisvili

Started 2026-12-20, 10:01 PM PST. This version: 2026-12-20, 11:01 PM PST (Pacific time).

Inputs read: `problems/N196-…/problem.tex`, `targets/ROLES.md`, `constructor_A.md` (Proposition 1 = J1, audited VALID in
`AUDIT.md`), `constructor_B.md` (hostile audit `audit_hostile_B.md`: VALID; blind reconstruction pending), `AUDIT.md`,
`audit_hostile_B.md`. This file was written without reading `blind_reconstruction_B.md`. Code: `code_C/`.

## §0 Summary and claims ledger

**Summary.**
1. **Proposition C1** (b₁(Γ) ≥ 2 ⇒ every Cayley graph of Γ has an FIID perfect matching) is proved in full in §2, with
   every hypothesis of BKS Theorem 1.4 checked; no amenability assumption is needed. It is a special case of
   **Theorem C2** (§3): if an infinite f.g. Γ surjects onto (Z/2)², every Cayley graph of Γ has an FIID perfect matching.
   Consequences: a complete answer for f.g. nilpotent groups (all Cayley graphs work unless Γ ≅ Z ⋉ (odd), when none
   does); all Cayley graphs of BS(1,n) for odd n; 13 of the 17 wallpaper groups; 8 of the 10 closed flat 3-manifold
   groups; groups with a D_∞ or Z² quotient.
2. **Theorem C4** (§5), a new mechanism using odd torsion: let K = ⟨T⟩ be amenable, infinite and not virtually cyclic,
   A ≤ K a finite subgroup of odd order with T ∩ A generating A, and f: K → Z/2 with f ≡ 1 on T ∖ A. Then Cay(K,T),
   and by J1 every Cay(Γ,S) with S ⊇ T, has an FIID perfect matching. Proof: contract the cosets of A; the coset graph is
   transitive, bipartite and one-ended; realise it as a graphing on a Borel transversal of the A-orbits; apply BKS
   Corollary 1.2; lift through the factor-critical cosets.
3. **Theorem C6** (§6): every Cayley graph of every one of the 17 wallpaper groups has an FIID perfect matching
   (conditional on constructor B for p3 and for two subcases of p3m1/p31m). Proposition C5 settles p3m1 and p31m,
   including the case Cay(⟨r,g⟩, {r^{±1}, g^{±1}}) (rotation of order 3 + glide) that `audit_hostile_B.md` called the
   simplest remaining one, via C4. Exact enumeration (§7): 64 625 generating sets with |T₀| ≤ 3 in all 17 groups (window
   R = 1) and 155 315 in p31m and p3m1 (R = 2); none is uncovered, and C4 is needed exactly for 147, resp. 1235, of them,
   all in p31m. Further new examples: lamplighters B ≀ Z with |B| odd and standard generators (C4.1(b)).
4. **Open** (§9): torsion-free one-ended amenable groups with dim H₁(Γ;F₂) ≤ 1 and a non-bipartite S whose proper
   symmetric subsets generate only cyclic groups. Smallest examples: BS(1,2) with {a^{±1}, t^{±1}}; Z² ⋊_ρ Z with ρ of
   order 3 or 6 and {t^{±1}, e₁^{±1}} (virtually Z³); a Sol lattice with {t^{±1}, e₁^{±1}}. Remark R (via BKS Theorem 3.3)
   reduces the problem to FIID perfect fractional matchings whose support has no odd cycle and no two-ended component.

**Novelty verdict for Proposition C1.** Not found in any source searched (§8), so new as a stated result, but routine: a
few-line consequence of BKS Theorem 1.4 and the sub-Cayley lift J1. The coordinator and the hostile auditor of B found it
independently, and its abelian case is contained in Weilacher's Theorem 2. The (Z/2)² strengthening C2 and the
contraction theorem C4 are the more substantial new statements; C4 is what settles p31m.

**Claims ledger.**

| id | statement | tag | § |
|---|---|---|---|
| 1.1 | Cay(Γ,S) bipartite ⟺ ∃ homomorphism f: Γ → Z/2 with f(S) = 1 | [proved] | §1 |
| L0 | S contains an element of finite even order ⇒ FIID perfect matching | [proved] (folklore) | §2 |
| C1 | b₁(Γ) ≥ 2 ⇒ every Cayley graph of Γ has an FIID perfect matching | [proved] | §2 |
| C2 | Γ infinite, Γ ↠ (Z/2)² ⇒ every Cayley graph of Γ has an FIID perfect matching | [proved] | §3 |
| C2(b) | threshold 2 sharp: Z × Z/3 (dim 1) has a bipartite Cayley graph without one; p3 (dim 0) has all | [proved] (Z × Z/3 via BKS 1.4); p3 part [conditional on B Cor. 6.5] | §3 |
| C2.1(1) | abelian Z^d × ∆ with d ≥ 2, or d = 1 and ∆ of even order: recovered (PM content of Wei Thm 2) | [proved] | §3 |
| N | f.g. nilpotent, not virtually cyclic ⇒ b₁ ≥ 2; virtually cyclic with even torsion ⇒ dim H₁(F₂) ≥ 2 | [proved] (standard) | §3 |
| C2.1(2) | nilpotent dichotomy: all Cayley graphs have FIID PMs unless Γ ≅ Z ⋉ (odd), when none does | [proved]; negative half [conditional on B Prop. 4.1] | §3 |
| C2.1(3) | BS(1,n), n odd, n ≠ 1: all Cayley graphs | [proved] | §3 |
| C2.1(4) | groups with a D_∞ or Z² quotient, products of groups with Z/2 quotients, lamplighters B ≀ Z with B^{ab} of even order, Z² ⋊_A Z with det(A − I) even | [proved] | §3 |
| C2.1(6) | 8 of the 10 closed flat 3-manifold groups (all but tricosm and hexacosm): all Cayley graphs | [proved] (H₁ from Conway–Rossetti Table 6, rechecked) | §3 |
| C3 | parity criterion: T ⊆ S ∩ f^{-1}(1) symmetric with ⟨T⟩ finite or not ≅ Z ⋉ (odd) ⇒ FIID PM; b₁ = 1 form | [proved] | §4 |
| C3-fail | for BS(1,2), S = {a^{±1}, t^{±1}}, C3 and C4 do not apply | [failed] (as a method) | §4 |
| Crit | combined criterion: group level (non-amenable or dim H₁(F₂) ≥ 2 ⇒ all S); per S: (T) parity subgroup, (A) odd-coset contraction, (B) B's criteria | [proved]; (B) [conditional on B Thm 3.1, 6.4] | §4 |
| C4 | odd-coset contraction theorem | [proved] | §5 |
| C4-FC | (FC) holds whenever T ∩ A generates A | [proved] (via the Gallai–Edmonds theorem) | §5 |
| C4.1(a) | p3m1/p31m: Cay(⟨r,g⟩, {r^{±1}, g^{±1}}) (rotation of order 3, glide) has an FIID PM | [proved] | §5 |
| C4.1(b) | B ≀ Z, B finite of odd order, S = S_B ∪ {t^{±1}}: FIID PM (new for C_m ≀ Z, m odd) | [proved] | §5 |
| C4.1(c) | crystallographic K (dim ≥ 2), T = (generators of an odd finite A) ∪ (orientation-reversing elements) | [proved] | §5 |
| C5 | every Cayley graph of p3m1 and of p31m | [conditional on B Thm 3.1, B Thm 6.4] | §6 |
| C6 | every Cayley graph of each of the 17 wallpaper groups | [conditional on B Thm 3.1, Thm 6.4, Cor. 6.5] | §6 |
| D | dim H₁(Γ;F₂) of the 17 wallpaper groups (≥ 2 for 13 of them) | [proved] (explicit homomorphisms) + [numerical] (exact recomputation) | §6, §7 |
| E1 | enumeration: 64 625 (R = 1, all groups) + 155 315 (R = 2, p31m/p3m1) generating sets, 0 uncovered; C4 needed for 147 / 1235 (p31m) | [numerical] (exact) | §7 |
| E2 | machine check of the case analysis of C5 on the same windows, 0 failures | [numerical] (exact) | §7 |
| E3 | finite-torus check of the combinatorics of C4 for p31m | [numerical] | §7 |
| E4 | in p3m1 no (rotation of order 3, glide) pair in the windows generates the group | [numerical] | §7 |
| R | Γ amenable: FIID PM ⟺ FIID perfect fractional matching with support free of odd cycles and two-ended components | [proved] (via BKS Thm 3.3) | §9 |
| O1 | BS(1,2) {a^{±1}, t^{±1}}; Z² ⋊_ρ Z (ρ of order 3 or 6) {t^{±1}, e₁^{±1}}; Sol lattice {t^{±1}, e₁^{±1}}; two-ended with ∆ of even order and dim H₁(F₂) = 1 | [to prove] | §9 |
| O2 | random-F route via Remark R for torsion-free groups | [to prove] | §9 |

---

## §1 Setting, conventions, external inputs

**Conventions** (as in constructors A and B). Γ is a finitely generated (f.g.) infinite group, S ⊂ Γ a finite symmetric
generating set with 1 ∉ S, and Cay(Γ,S) the simple graph with edges {x, xs} (x ∈ Γ, s ∈ S); left multiplication acts by
automorphisms. Labels ω = (ω_x)_{x∈Γ} are i.i.d. uniform on [0,1], with (γω)_x = ω_{γ^{-1}x}. A (Γ-)FIID perfect matching is
a measurable Γ-equivariant map ω ↦ M(ω) ⊆ E(Cay(Γ,S)) that is a.s. a perfect matching; for a subgroup K = ⟨T⟩ the K-FIID
notion uses labels indexed by K. "Bipartite" means "has no odd cycle" (BKS, p. 1). b₁(Γ) = rank Γ^{ab} = dim_Q H₁(Γ;Q),
H₁(Γ;F₂) = Γ^{ab} ⊗ F₂, and dim_{F₂} H₁(Γ;F₂) = dim_{F₂} Hom(Γ, Z/2) ≥ b₁(Γ) (because Γ ↠ Z^{b₁} ↠ (Z/2)^{b₁}).

**(1.1) Bipartite Cayley graphs** [proved]. Cay(Γ,S) is bipartite iff there is a homomorphism f: Γ → Z/2 with f(s) = 1 for
all s ∈ S.
*Proof.* ⇐: a closed walk x, xs₁, …, xs₁⋯s_k has s₁⋯s_k = 1, so k ≡ f(s₁⋯s_k) = 0 (mod 2). ⇒: let c be the proper
2-colouring of the connected graph with c(1) = 0. For γ ∈ Γ, x ↦ c(γx) is again a proper 2-colouring, hence equals c or
1 − c; evaluating at x = 1 gives c(γx) = c(γ) + c(x). So c is a homomorphism, and c(s) = 1 for s ∈ S. ∎

**External inputs, quoted exactly.**

* **[BKS]** M. Bowen, G. Kun, M. Sabok, *Perfect matchings in hyperfinite graphings*, arXiv:2106.01988v2.
  - §2, p. 5: "a graphing is a Borel, locally countable probability measure preserving graph on a standard probability
    space"; "A graphing is hyperfinite if it is hyperfinite a.e."; "Any Schreier graph of an amenable group action is a.e.
    hyperfinite"; "We say that a graphing G is n-ended if the connected component of every vertex of G has n ends."
  - **Corollary 1.2**: "Every regular hyperfinite one-ended bipartite graphing admits a measurable perfect matching."
  - **Theorem 1.4**: "Let Γ be a finitely generated group. • If Γ is isomorphic to Z ⋉ ∆ for a finite normal subgroup ∆ of
    odd order, then no bipartite Cayley graph of Γ admits a factor of iid perfect matching a.s. • Else, if Γ is not
    isomorphic to Z ⋉ ∆ for a finite normal subgroup ∆ of odd order, then every bipartite Cayley graph of Γ admits a factor
    of iid perfect matching a.s." (Proof in BKS §9: Lyons–Nazarov for non-amenable Γ; Corollary 1.2 for one-ended amenable
    Γ; Lemma 9.1 and a generator of even order for two-ended Γ, Prop. 9.7. Γ is tacitly infinite.)
  - p. 6: "a Cayley graph of Γ admits a factor of iid perfect matching if and only if there exists a measurable a.e.
    perfect matching of the corresponding Schreier graphing on the Bernoulli shift."
* **[LN]** R. Lyons, F. Nazarov, *Perfect matchings as IID factors on non-amenable groups*, European J. Combin. 32 (2011),
  arXiv:0911.0092, Theorem 1.1 (simple bipartite Cayley graphs of non-amenable groups).
* **[CL]** E. Csóka, G. Lippner, *Invariant random perfect matchings in Cayley graphs*, Groups Geom. Dyn. 11 (2017),
  arXiv:1211.2374, Theorem 1.1: "Let Γ be a finitely generated non-amenable group with finite symmetric generating set S.
  Let G = Cay(Γ, S) denote the associated Cayley graph. Then there is a factor of IID on G that is almost surely a perfect
  matching."
* **[J1]** `constructor_A.md`, Proposition 1 (audited VALID): if T ⊆ S is symmetric and nonempty and Cay(⟨T⟩,T) has a
  ⟨T⟩-FIID perfect matching, then Cay(Γ,S) has a Γ-FIID perfect matching.
* **[Wei]** F. Weilacher, *Borel edge colorings for finite-dimensional groups*, Israel J. Math. 263 (2024), 737–780;
  arXiv:2104.14646v2, Theorem 2 (abelian Γ = ∆ × Z^d: Borel |S|-edge-colouring of the Bernoulli Schreier graph iff d ≥ 2,
  or d = 1 and |∆| even, or d = 0 and |∆| even).
* **[B]** `constructor_B.md`: Theorem 3.1, Proposition 4.1, Theorem 6.4, Corollary 6.5 (hostile audit VALID; blind
  reconstruction pending).
* **Standard facts.** (E1) A f.g. group has 0, 1, 2 or infinitely many ends (Freudenthal, Hopf); it has 2 ends iff it is
  virtually Z (BKS §2 cites [SW79, Thm 5.12]); with infinitely many ends it splits nontrivially over a finite subgroup
  (Stallings) and contains a non-abelian free subgroup, so it is non-amenable. Hence *an infinite amenable f.g. group
  that is not virtually cyclic is one-ended.* (E2) The number of ends is a quasi-isometry invariant of connected locally
  finite graphs. (E3) Orbit equivalence relations of pmp actions of countable amenable groups are hyperfinite a.e.
  (Ornstein–Weiss 1980, Connes–Feldman–Weiss 1981) — the BKS sentence quoted above.

---

## §2 Proposition C1: b₁(Γ) ≥ 2

**Lemma L0** [proved; folklore — used in BKS Prop. 9.7 and B Prop. 4.2]. If S contains an element s of finite even order
2m, then Cay(Γ,S) has an FIID perfect matching.
*Proof.* The left cosets x⟨s⟩ are pairwise disjoint and carry the cycles x, xs, …, xs^{2m−1} of even length 2m (a single
edge if m = 1), made of s^{±1}-edges. In each coset let h be the vertex of largest label and take the unique perfect
matching of that cycle containing {h, hs}. This rule is measurable and equivariant, and a.s. (labels distinct) the union is
a perfect matching. ∎

**Proposition C1** [proved]. Let Γ be a f.g. group with b₁(Γ) ≥ 2. Then every Cayley graph Cay(Γ,S) has an FIID perfect
matching.

*Proof.*
*Step 1 (two generators with independent images).* Let V := Γ^{ab} ⊗ Q and π: Γ → V, π(γ) = [γ] ⊗ 1, a homomorphism;
dim_Q V = b₁(Γ) ≥ 2. Since S generates Γ, π(S) generates π(Γ), and π(Γ) spans V. Pick s ∈ S with π(s) ≠ 0, then t ∈ S with
π(t) ∉ Q·π(s) (otherwise π(S) ⊆ Q·π(s) and dim V ≤ 1). So π(s), π(t) are linearly independent.
*Step 2 (the subgraph).* If γ has finite order k then kπ(γ) = 0, so π(γ) = 0; hence s and t have infinite order. Also
s ≠ t^{±1}, because π(s) ≠ ±π(t). So T := {s, s^{-1}, t, t^{-1}} ⊆ S has exactly four elements, none an involution, and
Cay(H,T), H := ⟨s,t⟩, is a simple 4-regular Cayley graph. As π(H) = Zπ(s) ⊕ Zπ(t), the map ψ: H → Z² giving the
coordinates of π(h) in the basis (π(s), π(t)) is a surjective homomorphism with ψ(s) = e₁, ψ(t) = e₂.
*Step 3 (bipartite).* f := (ψ₁ + ψ₂) mod 2 is a homomorphism H → Z/2 with f(T) = {1}; by (1.1), Cay(H,T) is bipartite.
*Step 4 (BKS applies to H).* H is infinite. H is not isomorphic to Z ⋉ ∆ with ∆ finite: such groups are virtually cyclic,
quotients of virtually cyclic groups are virtually cyclic, and H ↠ Z² is not. By BKS Theorem 1.4 (second bullet),
Cay(H,T) has an H-FIID perfect matching.
*Step 5 (lift).* J1, applied to the symmetric subset T ⊆ S, gives a Γ-FIID perfect matching of Cay(Γ,S). ∎

**Hypothesis check (as requested).**
* *One-ended? Amenable?* Theorem 1.4 has neither hypothesis. Inside its proof: if H is amenable, H is infinite and not
  virtually cyclic, hence one-ended (E1), and BKS Corollary 1.2 applies to the Schreier graphing of the Bernoulli shift of
  H: it is 4-regular, a.e. hyperfinite (E3), one-ended (every component is a copy of Cay(H,T)), bipartite (an odd cycle in
  it is an odd cycle of Cay(H,T)). If H is non-amenable (e.g. Γ = F₂ or a surface group; H may be infinitely-ended), LN
  applies to the simple bipartite graph Cay(H,T); alternatively CL applies to Cay(Γ,S) directly. So C1 needs no
  amenability assumption. The coordinator's note in `AUDIT.md` ("needs not two-ended plus LN in infinitely-ended case") is
  exactly Step 4 together with this remark.
* *Bipartite?* Step 3. BKS's "bipartite" means no odd cycles; here the graphing is even Borel bipartite (via f).
* *Regular?* Cayley graphs are regular; Cay(H,T) is 4-regular.
* *Involutions in S?* Irrelevant: s and t have infinite order, so T contains none. If S contains an involution, L0 gives
  the conclusion anyway.
* *s = t^{-1}?* Excluded in Step 2 (π(s) ≠ −π(t)).
* *Existence of s, t?* Step 1 (linear algebra: S generates Γ, so π(S) spans V).

---

## §3 Theorem C2: surjections onto (Z/2)²

**Theorem C2** [proved]. Let Γ be an infinite f.g. group with dim_{F₂} H₁(Γ;F₂) ≥ 2, i.e. Γ surjects onto (Z/2)². Then every
Cayley graph of Γ has an FIID perfect matching.

*Proof.* Let F := Hom(Γ, Z/2), an F₂-vector space of dimension ≥ 2, and ev: Γ → F*, ev(γ)(f) = f(γ). ev is a homomorphism
and is onto: a proper subspace of F* is annihilated by some f ≠ 0, and f(γ) = 0 for all γ forces f = 0. As S generates Γ,
ev(S) spans F*, so there are s, t ∈ S with ev(s), ev(t) linearly independent (take ev(s) ≠ 0, then ev(t) ∉ {0, ev(s)}).
If γ has finite odd order k, then k·f(γ) = 0 forces f(γ) = 0 for all f, i.e. ev(γ) = 0. So each of s, t has infinite or
finite even order; if one has finite even order, L0 finishes. Assume both have infinite order. Since
ev(t^{-1}) = ev(t) ≠ ev(s), s ≠ t^{±1}, and T := {s^{±1}, t^{±1}} ⊆ S has four elements.
Because ev(s), ev(t) are linearly independent in F*, the map F → F₂², f ↦ (f(s), f(t)), is onto. Take f₀ with
f₀(s) = f₀(t) = 1; its restriction to H := ⟨s,t⟩ makes Cay(H,T) bipartite (1.1). H is infinite. H is not isomorphic to
Z ⋉ ∆ with |∆| odd: every homomorphism Z ⋉ ∆ → Z/2 kills ∆ (odd order) and factors through Z, so there are exactly two
of them, whereas H has at least four (restrictions of elements of F realise all four value pairs on (s,t)). BKS Theorem
1.4 gives an H-FIID perfect matching of Cay(H,T), and J1 lifts it to Cay(Γ,S). ∎

**Remarks.**
(a) [proved] C1 is the special case b₁ ≥ 2 (Γ ↠ Z² ↠ (Z/2)²).
(b) [proved] The threshold 2 cannot be lowered to 1: Γ = Z × Z/3 has dim H₁(Γ;F₂) = 1, and its bipartite Cayley graph for
S = {(±1,0), (±1,1), (±1,−1)} (bipartite via the first coordinate mod 2) has no FIID perfect matching by BKS Theorem 1.4
(first bullet). On the other hand dim H₁ = 0 does not prevent a positive answer: p3 has H₁(p3;F₂) = 0 and every Cayley
graph of p3 has an FIID perfect matching [conditional on B Cor. 6.5]. So C2 is a sufficient condition, not a
characterisation.
(c) For finite Γ the conclusion of C2 is trivial (|Γ| is even, and vertex-transitive graphs of even order have perfect
matchings).

**Corollary C2.1 (classes of groups all of whose Cayley graphs have FIID perfect matchings).**
1. [proved] Infinite f.g. abelian Γ = Z^d × ∆ with d ≥ 2, or with d = 1 and |∆| even: dim H₁(Γ;F₂) = d + dim(∆ ⊗ F₂) ≥ 2.
   This recovers the perfect-matching content of Wei Theorem 2(2),(3); Weilacher proves the stronger statement that the
   Borel edge chromatic number is |S|.
2. [proved; the negative half is conditional on B Prop. 4.1, audited VALID] **Nilpotent dichotomy.** Let Γ be an infinite
   f.g. nilpotent group. If Γ ≅ Z ⋉ ∆ with ∆ finite of odd order, no Cayley graph of Γ has an FIID perfect matching (B
   Prop. 4.1); otherwise every Cayley graph of Γ has one. This includes the Heisenberg group H₃(Z) (b₁ = 2) with all its
   generating sets, e.g. the non-bipartite S = {x^{±1}, y^{±1}, z^{±1}}, z = [x,y] (non-bipartite by (1.1), since every
   f: H₃(Z) → Z/2 kills z).
   *Lemma N* [proved; standard]. Let Γ be an infinite f.g. nilpotent group. (a) If Γ is not virtually cyclic, then
   b₁(Γ) ≥ 2. (b) If Γ is virtually cyclic and its torsion subgroup τ has even order, then dim H₁(Γ;F₂) ≥ 2.
   *Proof.* (a) Let γ₁ = Γ, γ_{i+1} = [γ_i, Γ], so γ_{c+1} = 1. By standard commutator calculus (e.g. D. J. S. Robinson,
   *A Course in the Theory of Groups*, §5.2), (xγ_{i+1}, yγ₂) ↦ [x,y]γ_{i+2} is a well-defined biadditive map
   γ_i/γ_{i+1} × Γ^{ab} → γ_{i+1}/γ_{i+2} whose image generates; for i = 1 it is alternating, so γ₂/γ₃ is a quotient of
   Λ²Γ^{ab}. If b₁(Γ) ≤ 1 then Γ^{ab} ≅ Z^b ⊕ F with b ≤ 1 and F finite, and Λ²(Z^b ⊕ F) is finite (Λ²Z = 0). Inductively
   every γ_{i+1}/γ_{i+2} (i ≥ 1) is a quotient of the finite group γ_i/γ_{i+1} ⊗ Γ^{ab}, hence finite. So γ₂ is finite and
   Γ/γ₂ ≅ Z^b ⊕ F: Γ is virtually cyclic. (b) In a f.g. nilpotent group the torsion elements form a finite normal subgroup
   τ; here Γ/τ is torsion-free, nilpotent and virtually Z, hence ≅ Z (a torsion-free virtually-Z group is Z). τ is the
   direct product of its Sylow subgroups; let P ≠ 1 be its 2-Sylow and O its odd part, both characteristic in τ, hence
   normal in Γ. Q := Γ/O is nilpotent, Q = P ⋊ ⟨t⟩ and Q^{ab} ≅ Z ⊕ P^{ab}/[P^{ab}, t]. P^{ab} ≠ 0 (a nontrivial finite
   2-group is not perfect), and t acts nilpotently on P^{ab} (the chain P^{ab} ⊇ [P^{ab},t] ⊇ [[P^{ab},t],t] ⊇ … lies in
   the images of the lower central series of Q and reaches 0), so [P^{ab},t] ≠ P^{ab} and the coinvariants form a nonzero
   finite 2-group. Hence dim(Q^{ab} ⊗ F₂) ≥ 2 and Γ ↠ Q ↠ (Z/2)². ∎
   *Proof of 2.* If Γ is not virtually cyclic: Lemma N(a) and C1. If Γ is virtually cyclic (two-ended): nilpotent groups
   have no D_∞ quotient, so Γ/τ ≅ Z and Γ ≅ Z ⋉ τ (the extension splits over Z). If |τ| is even: Lemma N(b) and C2. If |τ|
   is odd: B Prop. 4.1. ∎
3. [proved] Solvable Baumslag–Solitar groups BS(1,n) = ⟨a,t ∣ tat^{-1} = a^n⟩ with n odd, n ≠ 1: Γ^{ab} = Z ⊕ Z/(n−1)
   with n − 1 even and nonzero, so dim H₁(Γ;F₂) = 2. (BS(1,1) = Z², BS(1,−1) = pg.)
4. [proved] Every Γ with a D_∞ quotient (recovers the D_∞ case of BKS Prop. 9.7 / B Prop. 4.2 for virtually cyclic Γ);
   every product Γ₁ × Γ₂ of f.g. groups each having a Z/2 quotient (one of them infinite); every Γ ↠ Z² (e.g. G ⋊ Z² or
   G × Z² for any f.g. G); lamplighters B ≀ Z with |B^{ab}| even ((B ≀ Z)^{ab} ≅ B^{ab} × Z); Z² ⋊_A Z with A ∈ GL₂(Z) and
   det(A − I) even (Γ^{ab} = Z ⊕ Z²/(A − I)Z², of order |det(A − I)| when nonzero; if det(A − I) = 0 then b₁ ≥ 2).
5. [proved] Thirteen of the 17 wallpaper groups: those with dim H₁(Γ;F₂) ≥ 2 (§6).
6. [proved] Eight of the ten closed flat 3-manifold groups (the 3-dimensional Bieberbach groups; torsion-free, amenable,
   containing Z³). J. H. Conway, J. P. Rossetti, *Describing the platycosms*, arXiv:math/0311476, §7, Table 6, list
   presentations and H₁: torocosm c1 Z³; dicosm c2 Z ⊕ (Z/2)²; tricosm c3 Z ⊕ Z/3; tetracosm c4 Z ⊕ Z/2; hexacosm c6 Z;
   didicosm c22 (Z/4)²; amphicosms +a1 Z² ⊕ Z/2, −a1 Z²; amphidicosms +a2 Z ⊕ (Z/2)², −a2 Z ⊕ Z/4. (Checked from the
   presentations there: for c2, c3, c4, c6 = Z² ⋊_ρ Z, H₁ = Z ⊕ coker(ρ − I) with det(ρ − I) = 4, 3, 2, 1; for c22 the
   relators X = Y²XY², Y = X²YX² abelianise to 4Y = 4X = 0; for ±a1, ±a2 the abelianisations of the listed relations
   are immediate.) So dim H₁(Γ;F₂) = 3, 3, 1, 2, 1, 2, 3, 2, 3, 2 respectively, and C2 covers all except the tricosm and
   the hexacosm. For these two write t for the screw motion (their Z), so Γ = ⟨X,Y⟩ ⋊ ⟨t⟩ with ⟨X,Y⟩ ≅ Z²;
   Hom(Γ, Z/2) = {0, ψ mod 2} with ψ the exponent of t and ker ψ = ⟨X,Y⟩. C3 covers every S with ⟨S_odd⟩ ∩ ⟨X,Y⟩ ≠ 1, and
   BKS + J1 covers every S containing a symmetric T with Cay(⟨T⟩,T) bipartite and ⟨T⟩ non-cyclic (e.g. T = {X^{±1},
   Y^{±1}}, bipartite via the exponent sum on ⟨X,Y⟩, although that homomorphism does not extend to Γ).
   S = {t^{±1}, X^{±1}} is covered by none of these and is open (§9).

*Which of these were not known.* No published result found (§8) covers non-bipartite Cayley graphs of non-abelian
amenable groups: BKS need bipartiteness, Weilacher needs abelian Γ, CL and LN need non-amenability. So, relative to the
literature, the non-bipartite Cayley graphs of H₃(Z), of BS(1,n) (n odd, |n| ≥ 3), of the non-abelian wallpaper groups
with dim H₁(F₂) ≥ 2, of the seven non-abelian flat 3-manifold groups in 6., and of non-abelian Z² ⋊_A Z with b₁ ≥ 2 or
det(A − I) even, are new instances. Within this project,
J1 + BKS already handled any single S once a suitable T ⊆ S was exhibited (`constructor_A.md`); C1 and C2 say that such
a T always exists. Surface groups and free groups are non-amenable (CL already).

---

## §4 Parity criteria when dim H₁(Γ;F₂) ≤ 1 (Task 2)

**Proposition C3 (parity criterion)** [proved]. Let f: Γ → Z/2 be a nonzero homomorphism, T_f := S ∩ f^{-1}(1) (symmetric,
nonempty since S generates Γ), and let T ⊆ T_f be symmetric and nonempty. If ⟨T⟩ is finite, or infinite and not
isomorphic to Z ⋉ ∆ with ∆ finite normal of odd order, then Cay(Γ,S) has an FIID perfect matching.
*Proof.* Cay(⟨T⟩,T) is bipartite via f. If ⟨T⟩ is finite, its order is even (f maps it onto Z/2), and the finite connected
regular bipartite graph Cay(⟨T⟩,T) has a perfect matching (König–Hall); choosing in each left coset of ⟨T⟩ the
lexicographically largest one with respect to the labels gives an FIID perfect matching. If ⟨T⟩ is infinite: BKS Theorem
1.4 and J1. ∎

*Specialisation to b₁(Γ) = 1.* Let ψ: Γ ↠ Z and suppose Γ^{ab} has no 2-torsion, so that Hom(Γ,Z/2) = {0, ψ mod 2}. Then
T_f = S_odd := {s ∈ S : ψ(s) odd}; K := ⟨S_odd⟩ is infinite (ψ(K) ≠ 0) and is virtually cyclic iff K ∩ ker ψ is finite.
So **Cay(Γ,S) has an FIID perfect matching whenever ⟨S_odd⟩ ∩ ker ψ is infinite or finite of even order** [proved]. Two
odd generators s, t with ⟨s,t⟩ ∩ ker ψ infinite already suffice. The parity condition alone (two odd generators) is not
enough: t = s³, or t = sc with c central of order 3, give ⟨s,t⟩ ≅ Z or Z × Z/3, where BKS Theorem 1.4 says no.

*Where C3 fails* [failed, as a method]. For Γ = BS(1,2) = ⟨a,t ∣ tat^{-1} = a²⟩ and S = {a^{±1}, t^{±1}}: Γ^{ab} = Z
(generated by t), the only nonzero f has T_f = {t^{±1}}, ⟨T_f⟩ ≅ Z, and the other symmetric subsets generate ⟨a⟩ ≅ Z. So C3
does not apply, Γ is torsion-free (so C4 below does not apply either), and the graph is non-bipartite (the relator
tat^{-1}a^{-2} has odd length 5). This is listed as open in §9.

The one-ended amenable case of C3 is the case A = {1} of the next theorem, which uses odd torsion to remove odd cycles.

**Summary of the criteria (Task 2)** [proved, by combining C2, C3, C4, CL, BKS, J1; (B) is conditional on B]. Let Γ be
infinite and f.g. *Group-level criterion:* if Γ is non-amenable (CL) or dim H₁(Γ;F₂) ≥ 2 (C2), every Cayley graph of Γ
has an FIID perfect matching; if Γ ≅ Z ⋉ ∆ with |∆| odd, none has (B Prop. 4.1). This is the cleanest statement
available, and by Remark (b) to C2 it is not a characterisation. *Criterion for a given S:* Cay(Γ,S) has an FIID perfect
matching if some symmetric T ⊆ S with K := ⟨T⟩ satisfies one of
  (T) there is a homomorphism g: K → Z/2 with g(T) = 1, and K is finite or not isomorphic to Z ⋉ (odd) (BKS 1.4 + J1,
      C3; g need only be defined on K; T = {s^{±1}} with s of even order is the case L0);
  (A) K is amenable, infinite, not virtually cyclic, and has a finite subgroup A of odd order with ⟨T ∩ A⟩ = A and a
      homomorphism g: K → Z/2 with g(T ∖ A) = 1 (C4 + J1);
  (B) T ⊇ (A ∪ B) ∖ {1} for finite subgroups A, B with ⟨A ∪ B⟩ infinite (B Thm 3.1), or T = {a^{±1}, τ^{±1}} with
      K ≅ p3 by an isomorphism taking a to a rotation and τ to a translation (B Thm 6.4 + J1).
For a given S in a wallpaper group, `code_C/enumerate_gensets.py` checks (T), (A), B Thm 3.1 and B Cor. 6.5 (for
subgroups ≅ p3) by exact computation. The proof of C2 shows that dim H₁(Γ;F₂) ≥ 2 forces (T) for every S.

---

## §5 Theorem C4: contracting the cosets of a finite subgroup of odd order

**Theorem C4** [proved]. Let K be an infinite, amenable, f.g. group that is not virtually cyclic, T a finite symmetric
generating set of K with 1 ∉ T, and A ≤ K a finite subgroup of odd order such that

  (FC) the graph Cay(A, T ∩ A) with the vertex 1 deleted has a perfect matching.

Suppose there is a homomorphism f: K → Z/2 with f(t) = 1 for every t ∈ T ∖ A. Then Cay(K,T) has a K-FIID perfect matching.

*Remarks.* (i) (FC) holds if A ∖ {1} ⊆ T (A-cosets span cliques K_{|A|}); if Cay(A, T∩A) is a cycle (A = ⟨a⟩, a ∈ T,
T∩A = {a^{±1}}: the cycle minus a vertex is a path with |A| − 1 vertices, an even number); and in general whenever T ∩ A
generates A [proved, via a textbook theorem]: a connected vertex-transitive graph G of odd order is factor-critical,
because every maximum matching misses a vertex, so by transitivity every vertex is missed by some maximum matching, i.e.
the Gallai–Edmonds set D(G) is all of V(G), and the components of G[D(G)] are factor-critical by the Gallai–Edmonds
structure theorem (L. Lovász, M. D. Plummer, *Matching Theory*, §3.2). (ii) Since |A| is odd, f(A) = 0 automatically.
(iii) A = {1} is the one-ended case of BKS Theorem 1.4.

**Corollary C4′** [proved]. If S ⊇ T with T symmetric, and K := ⟨T⟩, T, some A and some f satisfy the hypotheses of C4,
then Cay(Γ,S) has a Γ-FIID perfect matching (C4 and J1). If ⟨T⟩ is non-amenable, the same holds by CL with no hypotheses.

*Proof of C4.*
(i) *Sites.* Let Λ be the graph whose vertices ("sites") are the left cosets xA (x ∈ K), with xA ≠ yA adjacent iff some
u ∈ xA and t ∈ T satisfy ut ∈ yA. An edge {u, ut} of Cay(K,T) lies inside one coset iff t ∈ A; so the T∩A-edges lie inside
cosets and each T∖A-edge joins two distinct cosets. Each coset xA spans a copy of Cay(A, T∩A) (via a ↦ xa). K acts on Λ
by left multiplication, transitively on sites.
(ii) *Λ is bipartite.* f is constant on each coset (f(A) = 0); put c(xA) := f(x). If u ∈ xA and ut ∈ yA with t ∈ T∖A,
then c(yA) = f(ut) = f(u) + 1 = c(xA) + 1. So c is a proper 2-colouring.
(iii) *Λ is regular*: it is vertex-transitive and locally finite (degree ≤ |A|·|T∖A|).
(iv) *Λ is one-ended.* p: K → V(Λ), x ↦ xA, is onto, d_Λ(p(x),p(y)) ≤ d_T(x,y), and
d_T(x,y) ≤ (δ+1)·d_Λ(p(x),p(y)) + δ with δ := max_{a∈A} d_T(1,a) < ∞: a Λ-path of length ℓ lifts to a T-path made of ℓ
inter-coset edges and ℓ+1 moves inside cosets, each of T-length ≤ δ. So p is a quasi-isometry; Cay(K,T) is one-ended by
(E1), hence so is Λ by (E2).
(v) *Graphing realisation.* Let (Ω, μ) = ([0,1]^K, Leb^{⊗K}) with (γω)_x = ω_{γ^{-1}x}, and Ω₀ ⊆ Ω the K-invariant conull
Borel set of injective labellings; K acts freely on Ω₀. For ω ∈ Ω₀ the map x ↦ x^{-1}ω is a bijection of K onto Kω; it
maps the left coset xA onto the A-orbit A·(x^{-1}ω) and the edge {x, xt} onto {η, t^{-1}η} (η = x^{-1}ω). So it is an
isomorphism of Cay(K,T) onto the component of ω in the Schreier graph G_T := {{η, tη} : η ∈ Ω₀, t ∈ T}. Put
D := {η ∈ Ω₀ : η_1 > η_a for all a ∈ A ∖ {1}}. Since (aη)_1 = η_{a^{-1}}, a·η ∈ D iff η_{a^{-1}} = max_{b∈A} η_b; so D is
a Borel transversal of the A-orbits (it meets each exactly once) and μ(D) = 1/|A|. Let G_D be the graph on D in which
η ≠ η′ are adjacent iff some point of A·η is joined by an edge {ζ, tζ} of G_T with t ∈ T∖A to some point of A·η′. Under
the orbit map, the component of η ∈ D in G_D is isomorphic to Λ (sites ↔ A-orbits ↔ their unique points in D). With
μ_D := |A|·μ restricted to D:
* G_D is Borel and locally finite (finitely many Borel maps η ↦ a′ t a η followed by the Borel projection onto D);
* G_D is pmp: its connectedness relation is E|_D, the restriction of the orbit relation E of the measure-preserving
  K-action; every partial Borel bijection with graph in E preserves μ, so those with graph in E|_D preserve μ_D;
* G_D is hyperfinite a.e.: E is μ-hyperfinite (E3), and if E = ⋃_n E_n (increasing, finite classes) on a conull
  invariant set, then E|_D = ⋃_n E_n|_D;
* G_D is regular, one-ended and bipartite: every component is a copy of Λ, by (ii)–(iv). (It is even Borel bipartite,
  via η ↦ the f-colour of its site, but BKS do not need this.)
(vi) *BKS.* By BKS Corollary 1.2, G_D has a measurable perfect matching M_D. Discard the saturation of the null set where
M_D fails to be a perfect matching (null, since E is a countable pmp relation); on the remaining invariant conull set M_D is
a perfect matching of G_D.
(vii) *Lift.* For {η, η′} ∈ M_D choose, among the finitely many T∖A-edges {ζ, ζ′} between A·η and A·η′, the one whose
pair (max(ζ_1, ζ′_1), min(ζ_1, ζ′_1)) of root labels is lexicographically largest (on Ω₀ distinct points of one K-orbit
have distinct root labels, since (x^{-1}ω)_1 = ω_x, so distinct edges give distinct pairs). Then every A-orbit A·η has
exactly one point ζ_η covered by a chosen edge. A·η ∖ {ζ_η} spans a copy of Cay(A, T∩A) with one vertex deleted, which has
a perfect matching by (FC) and the vertex-transitivity of Cay(A, T∩A); take the lexicographically largest one with respect
to root labels. The union is a Borel set of G_T-edges that is a perfect matching on a K-invariant conull set. By BKS p. 6
— explicitly, M(ω) := {{x, xt} : {x^{-1}ω, t^{-1}x^{-1}ω} is chosen} is K-equivariant, since {x, xt} ∈ M(γω) iff
{γ^{-1}x, γ^{-1}xt} ∈ M(ω) — Cay(K,T) has a K-FIID perfect matching. ∎

**Corollary C4.1 (examples).**
(a) [proved] Let Γ ∈ {p3m1, p31m}, r ∈ Γ a rotation of order 3 and g ∈ Γ a glide reflection. Then Cay(⟨r,g⟩, {r^{±1},
g^{±1}}) has an FIID perfect matching; hence so does every Cay(Γ,S) with S ⊇ {r^{±1}, g^{±1}}.
*Proof.* g² is a translation by some w ≠ 0 and rg²r^{-1} the translation by Rw (R the linear part of r, a rotation by
±120°, with no real eigenvector), so K := ⟨r,g⟩ contains a rank-2 lattice: K has finite index in Γ, so it is infinite,
amenable and not virtually cyclic. Take A := ⟨r⟩ (A ∖ {1} = {r^{±1}} ⊆ T, (FC) holds), and f: K → Z/2 the orientation
character (f(k) = 1 iff det of the linear part of k is −1), so f(g^{±1}) = 1. Apply C4 and J1. ∎
This is the case singled out in `audit_hostile_B.md` §4.6 as the simplest remaining one ("Cay(⟨a,g⟩,{a^±,g^±})" in
p3m1/p31m). In p31m it occurs with ⟨r,g⟩ = p31m (example in §7); it is non-bipartite (triangles r³ = 1), and no symmetric
proper subset of {r^{±1}, g^{±1}} generates a one-ended group.
(b) [proved] Lamplighters: let B be a finite group of odd order, S_B a symmetric generating set of B (1 ∉ S_B), and
K = B ≀ Z = (⊕_Z B) ⋊ ⟨t⟩ with S = S_B ∪ {t^{±1}} (S_B in the lamp at 0). Then Cay(K,S) has an FIID perfect matching.
*Proof.* A := B (lamp at 0), T ∩ A = S_B generates A, so (FC) holds by Remark (i); f := exponent of t mod 2, which is 1 on
t^{±1} and 0 on S_B. K is amenable (locally finite-by-Z) and infinite. K is not virtually cyclic: if C ≅ Z had finite
index in K, every torsion subgroup N would satisfy N ∩ C = 1 and so inject into the finite set K/C, but ⊕_Z B is an
infinite torsion subgroup. C4. ∎
For B = Z/m (m odd ≥ 3) and S = {a^{±1}, t^{±1}}: H₁(K;F₂) = F₂ (Γ^{ab} = Z × Z/m), so C2 does not apply; the graph is
non-bipartite (relator a^m of odd length); the proper symmetric subsets generate Z/m or Z. So these are new.
(c) [proved] More generally: let K be a crystallographic group of dimension n ≥ 2 (so K is amenable, infinite and not
virtually cyclic), A ≤ K a finite subgroup of odd order and T = T_A ∪ T′ a symmetric generating set of K, where T_A ⊆ A
generates A and every element of T′ reverses orientation. Then Cay(K,T) has an FIID perfect matching (C4 with f = det;
elements of odd order have det = 1, so T′ = T ∖ A).

---

## §6 Wallpaper groups (Tasks 2 and 3)

**Theorem C6** [proved, conditional on B Theorem 3.1, Theorem 6.4 and Corollary 6.5 (audited VALID, blind reconstruction
pending)]. Every Cayley graph of every one of the 17 wallpaper groups has an FIID perfect matching.

| group | dim H₁(Γ;F₂) | argument |
|---|---|---|
| p1 | 2 | C1 (also Wei) |
| p2 | 3 | C2 (also L0) |
| pm | 3 | C2 |
| pg | 2 | C2 |
| cm | 2 | C2 |
| pmm | 4 | C2 |
| pmg | 3 | C2 |
| pgg | 2 | C2 |
| cmm | 3 | C2 |
| p4 | 2 | C2 (also L0) |
| p4m | 3 | C2 |
| p4g | 2 | C2 |
| p3 | 0 | B Cor. 6.5 |
| p3m1 | 1 | Proposition C5 |
| p31m | 1 | Proposition C5 |
| p6 | 1 | L0 |
| p6m | 2 | C2 |

*The dimensions* [proved; also recomputed by exact arithmetic in `code_C/wallpaper.py`]. Lower bounds ≥ 2 by explicit
homomorphisms to Z/2 (affine maps x ↦ Mx + v in lattice coordinates):
* p1 = Z²: the two coordinates mod 2.
* p2 = Z² ⋊ {±I}, pm = Z² ⋊ ⟨diag(−1,1)⟩: Γ ↠ (Z²/2Z²) ⋊ P, and P acts trivially on Z²/2Z², so the image is (Z/2)³.
* cm = Z² ⋊ ⟨swap⟩: f₁ = det, f₂(M,v) = v₁ + v₂ mod 2 (swap preserves v₁ + v₂); independent on swap and on the translation
  (1,0).
* pg = ⟨Z², g = (diag(−1,1), (0,½))⟩: f₁(M,v) = 2v₂ mod 2 and f₂(M,v) = v₁ mod 2 are homomorphisms (diag(−1,1) fixes the
  second coordinate and changes the first only by a sign; v₁ ∈ Z), with f₁(g) = 1, f₂(g) = 0, f₁(e₁) = 0, f₂(e₁) = 1.
* p4 = Z² ⋊ ⟨R₄⟩: f₁ = (exponent of R₄) mod 2 via the point group Z/4, f₂(M,v) = v₁ + v₂ mod 2 (R₄(v) = (−v₂, v₁) has the
  same parity sum).
* pmm, pmg, pgg, cmm (point group D₂), p4m, p4g (D₄), p6m (D₆): Γ ↠ point group ↠ its abelianisation (Z/2)².
* p3 ((Z/3)² abelianisation), p3m1 (Z/2), p31m (Z/6), p6 (Z/6): the values ≤ 1 are only needed as "C2 does not apply"
  and were computed exactly (`wallpaper.h1_mod2_dim`).

*Proof of Theorem C6.* The thirteen groups with dim ≥ 2 (p1, p2, pm, pg, cm, pmm, pmg, pgg, cmm, p4, p4m, p4g, p6m; p2 and
p4 are also covered by L0): C2. p6: the point group Z/6 is generated by the linear parts of S, and the
elements of odd order in Z/6 generate only Z/3, so some s ∈ S has linear part a rotation of order 2 or 6; an affine map
whose linear part is a nontrivial rotation is a rotation about a point, of the same order, so s has even order: L0. p3:
B Cor. 6.5. p3m1, p31m: Proposition C5. ∎

(Count: C2 covers 13 of the 17 names, L0 covers p6, B covers p3, C5 covers p3m1 and p31m.)

**Proposition C5** [proved, conditional on B Theorem 3.1 and B Theorem 6.4]. Every Cayley graph of p3m1 and of p31m has an
FIID perfect matching.
*Proof.* Every element of Γ ∈ {p3m1, p31m} is a translation, a rotation of order 3, a reflection (order 2) or a glide
reflection (infinite order); the orientation-preserving subgroup Γ⁺ = (translations) ⋊ C₃ is isomorphic to p3, by an
isomorphism (an affine identification of the hexagonal lattices) that maps rotations to rotations and translations to
translations. Let S be a finite symmetric generating set.
(a) S contains a reflection: L0.
(b) S contains rotations r, r′ of order 3 with different centres: B Theorem 3.1 with A = ⟨r⟩, B = ⟨r′⟩ (both of order 3,
A ∖ {1}, B ∖ {1} ⊆ S; ⟨A ∪ B⟩ contains the nontrivial translation rr′^{-1} or rr′, so it is infinite).
(c) S contains a rotation r of order 3 and a translation t ≠ 1: B Theorem 6.4 inside Γ⁺ ≅ p3 gives an ⟨r,t⟩-FIID perfect
matching of Cay(⟨r,t⟩, {r^{±1}, t^{±1}}); J1 lifts it to Cay(Γ,S).
(d) Otherwise S has no reflection; its rotations of order 3 have a common centre, so S ∩ {rotations} is ∅ or {r^{±1}};
and if it is {r^{±1}} then S has no translations.
  (d1) S ∩ {rotations} = {r^{±1}}: then S ∖ {r^{±1}} consists of glides and is nonempty; take any glide g ∈ S. C4.1(a)
  and J1.
  (d2) S contains no rotation: S ⊆ {translations} ∪ {glides}. The linear parts of S generate the point group D₃; linear
  parts of translations are trivial and a single reflection generates only a group of order 2, so S contains glides g, h
  with different linear parts. T := {g^{±1}, h^{±1}} ⊆ S has four elements, Cay(⟨g,h⟩, T) is bipartite via det, and
  ⟨g,h⟩ contains the rotation gh of order 3 and the translation g² ≠ 1, hence (as in C4.1(a)) a rank-2 lattice: ⟨g,h⟩ is
  infinite and not virtually cyclic. BKS Theorem 1.4 and J1. ∎

**Specific groups requested.**
* *pg (Klein-bottle group, ⟨g,u ∣ gug^{-1} = u^{-1}⟩)* [proved]: every Cayley graph, by C2 (Γ^{ab} = Z ⊕ Z/2). The
  standard S = {g^{±1}, u^{±1}} is bipartite (f(g) = f(u) = 1 for f = f₁ + f₂ above), so BKS applies directly; e.g.
  {g^{±1}, u^{±1}, (gu)^{±1}} is non-bipartite and covered via T = {g^{±1}, u^{±1}} and J1. The enumeration (§7) confirms
  that all 122 generating sets of the window were already covered by previously known results.
* *p2* [proved]: every generating set contains a rotation by π (point group {±I}), L0.
* *p3m1, p31m* [conditional on B]: Proposition C5. C4 is needed only in case (d1); in the windows of §7 this happens
  only in p31m (the (d1) generating sets of p3m1 are also covered by known results).

**Task 3 (attack one uncovered wallpaper case).** With known results alone (BKS+J1, L0, Weilacher, B), the uncovered
generating sets of size ≤ 3 in the enumeration window are exactly 147 (R = 1) / 1235 (R = 2) generating sets of p31m, of
types (glide, rotation of order 3) and (glide, glide, rotation of order 3) (§7); all are of form (d1). They are settled by
C4.1(a) — a contraction argument rather than B's §6 triangle moves. The two methods are complementary: C4 cannot handle
B's case "rotation + translation in p3" (H₁(p3;F₂) = 0, so there is no parity f with f(translation) = 1), while B's
T-join/triangle-move method was not set up for glides.

---

## §7 Numerical verification (`code_C/`)

All computations use exact integer arithmetic (affine maps with translation parts in ½Z², lattice Z² in hexagonal or
square coordinates).

* `wallpaper.py` [numerical, exact]: models of the 17 groups; dim H₁(Γ;F₂) (via Γ/2Z², squares and commutators) =
  p1 2, p2 3, pm 3, pg 2, cm 2, pmm 4, pmg 3, pgg 2, cmm 3, p4 2, p4m 3, p4g 2, p3 0, p3m1 1, p31m 1, p6 1, p6m 2;
  |H₁(Γ/nZ²)| for n = 2, 3, 4, 6 consistent with the classical abelianisations. Run time 2.6 s.
* `enumerate_gensets.py` [numerical, exact]: all S = T₀ ∪ T₀^{-1} with |T₀| ≤ 3 (one element per inverse pair) and
  translation parts with integer part in [−R, R]², that generate the group (exact subgroup computation: point group +
  Hermite normal form of the lattice). For every nonempty U ⊆ T₀ the criteria E (L0), BKS (bipartite + BKS 1.4 + J1), WEI,
  B31 (B Thm 3.1), BP3 (subgroup ≅ p3, B Cor. 6.5), C4 (C4′ with A = ⟨r⟩, r of order 3) are decided exactly. Results:
  - R = 1, all 17 groups: 64 625 generating sets; uncovered by known results: 147, all in p31m (types (glide, rot3): 103;
    (glide, glide, rot3): 44); uncovered after adding C4: **0**. Per group: p1 9, p2 145, pm 77, pg 122, cm 108, pmm 0
    (needs ≥ 4 generators), pmg 884, pgg 1350, cmm 832, p4 953, p4m 4664, p4g 11 267, p3 468, p3m1 3864, p31m 4267, p6 4923,
    p6m 30 692. Run time 78 s.
  - R = 2, p31m and p3m1: 155 315 generating sets (p31m 88 510, p3m1 66 805); uncovered by known results: 1235, all in
    p31m (types (glide, rot3): 745; (glide, glide, rot3): 490); uncovered after adding C4: **0**.
  - Example of a C4-only generating pair of p31m (hexagonal lattice coordinates, e₁, e₂ at 120°):
    r: x ↦ R x + (−1, 1) with R = ((−1,1),(−1,0)) (order 3), g: x ↦ G x + (−1,−1) with G = ((−1,0),(−1,1)) (glide).
  - Observation [numerical]: in p3m1 no pair (rotation of order 3, glide) in the windows generates the group (they
    generate a subgroup whose lattice has index 3).
* `check_C5_cases.py` [numerical, exact]: an independent check of the case analysis in the proof of Proposition C5. Every
  generating set of the windows is assigned to case (a), (b), (c), (d1) or (d2), and the criterion invoked in that case is
  verified (in (d1): for every glide g ∈ S, ⟨r,g⟩ has a rank-2 lattice, det g = −1 and the C4 parity exists; in (d2): two
  glides with different linear parts generating a rank-2 subgroup with bipartite Cayley graph). Results, with 0 failures:
  R = 1: p3m1 (a) 2401, (b) 419, (c) 363, (d1) 435, (d2) 246; p31m (a) 1620, (b) 649, (c) 552, (d1) 921, (d2) 525.
  R = 2: p3m1 (a) 28 181, (b) 10 710, (c) 8061, (d1) 12 460, (d2) 7393; p31m (a) 27 286, (b) 15 919, (c) 12 432,
  (d1) 20 493, (d2) 12 380. (In p3m1 the (d1) sets have |T₀| = 3 and, by the enumeration above, are also covered by
  known results; in p31m 147, resp. 1235, of the (d1) sets need C4.) Run time 2 s (R = 1), 35 s (R = 2).
* `torus_check.py` [numerical]: finite quotients p31m/nZ² (n = 2, 3, 4, 6) for the example pair above and for one
  (glide, glide, rot3) example: the site graph on the cosets of ⟨r⟩ is bipartite (via det) and regular (degree 6 for the
  pair when n ≥ 3), a perfect matching of it exists, and completing it inside the triangles gives a perfect matching of the
  (non-bipartite) Cayley graph of the quotient. This checks only the finite combinatorics of steps (i)–(iii) and (vii) of
  C4, not the measurable step.

---

## §8 Literature: what is known and what is new

**Searched** (arXiv full texts downloaded to /tmp only, plus arXiv listing/API searches for "perfect matching" with
"factor of iid", "Cayley graph(s)", "graphing", "measurable perfect matching", "Borel perfect matching", "one-ended"):
BKS arXiv:2106.01988v2; LN arXiv:0911.0092; CL arXiv:1211.2374; Weilacher arXiv:2104.14646v2; S. Murray, *Borel edge
coloring of two-ended Schreier graphs*, arXiv:2612.10338 (bipartite Schreier graphs of A ∗_F B, two-ended: nothing on
one-ended non-bipartite); S. Murray, *Borel fractional perfect matchings in quasi-transitive amenable graphs*,
arXiv:2501.07352 (fractional only); F. Bencs, A. Hrušková, L. M. Tóth, *Factor-of-iid Schreier decorations of lattices in
Euclidean spaces*, Discrete Math. 347 (2024), 114056, arXiv:2101.12577 (Schreier decorations; FIID perfect matchings only
for Z^d, the square lattice with diagonals (Cor. 5.2), the (3,4,6,4) lattice (§4), and line graphs of 2d-regular graphs
with d even admitting an FIID balanced orientation (Prop. 5.5); their perfect matchings are even Aut-factors); M. Bowen,
A. Girão, H. Jardón-Sánchez,
G. Terlov, *Measurable one-ended spanning trees*, arXiv:2509.15000; G. Kun, L. M. Tóth, *Graphings with few
circulations*, arXiv:2512.17071; A. Bernshteyn, M. Bowen, F. Weilacher, *Measurable matchings in unbalanced graphs*,
arXiv:2606.11558; M. Bowen, A. Poulin, J. Zomback, *One-ended spanning trees and definable combinatorics*,
arXiv:2210.14300; abstracts of arXiv:2611.31136, 2608.15422, 2601.19046, 2608.16464, 2607.20157, 2310.20047. Timár's
one-ended spanning tree theorem (Electron. Commun. Probab. 24 (2019), no. 72) is used by B, not here.

**Verdicts.**
* **Proposition C1** — *new as a stated result, but easy.* No source above states it; BKS Question 1.5 is open for
  non-bipartite one-ended Cayley graphs and BKS treat only bipartite ones. It is a few-line corollary of BKS Theorem 1.4
  plus the sub-Cayley-graph lift J1 (itself a standard coset-gluing argument); the hostile auditor of B and the
  coordinator found it independently, consistent with its being routine for experts. For abelian Γ its content is
  contained in Weilacher's Theorem 2 (with a different, direct Borel proof).
* **Theorem C2** ((Z/2)² quotient) — new as stated, equally short, strictly stronger than C1 (covers pg, cm, pgg, p4g,
  p6m, BS(1,n) for odd n, nilpotent groups with even torsion, groups with D_∞ quotients, and the dicosm, tetracosm,
  didicosm and both amphidicosm groups, which have b₁ ≤ 1, …).
* **Nilpotent dichotomy C2.1(2)** — new as stated; ingredients standard (Lemma N) plus B Prop. 4.1 / BKS.
* **Theorem C4** (odd-coset contraction) — new to my knowledge. Weilacher's Corollary 1 also passes to a quotient by a
  finite *normal* subgroup, but for edge colourings. The point here is that BKS Corollary 1.2 applies to the graphing on a
  Borel transversal of the A-orbits (A not necessarily normal), whose components are the coset graph Λ.
* **Theorem C6** (all 17 wallpaper groups; conditional on B for p3 and for cases (b),(c) of C5) and **C4.1(a)** (p31m,
  rotation + glide) — new. **C4.1(b)** (lamplighters with odd lamps) — new.
* **Corrections to search-engine summaries** (not to be cited): a web-search summary claimed that the BKS proof "works on
  Schreier coset graphs where finite subgroups produce cliques that are contracted away" — false: the text of
  arXiv:2106.01988v2 contains no occurrence of "coset", "contract" or "clique". Another summary called the Heisenberg group
  non-amenable — false (it is nilpotent).

---

## §9 What remains open

1. BKS Question 1.5 in general, and in particular for amenable one-ended groups (non-amenable ones are settled by CL).
2. **Smallest open examples** (not covered by C1–C4, L0, BKS+J1, Weilacher, or B) [to prove]:
   * BS(1,2) = ⟨a,t ∣ tat^{-1} = a²⟩ with S = {a^{±1}, t^{±1}} (§4): torsion-free, Hom(Γ,Z/2) = {0, t ↦ 1}, non-bipartite,
     proper symmetric subsets generate Z.
   * Torsion-free virtually-Z³ examples: Z² ⋊_ρ Z with ρ of order 3 (ρ = ((0,−1),(1,−1))) or of order 6, and
     S = {t^{±1}, e₁^{±1}} (generating, since ρ(e₁) and e₁ span Z²). Γ^{ab} = Z ⊕ Z/3, resp. Z, so dim H₁(Γ;F₂) = 1 and the
     only nonzero f kills e₁: non-bipartite; torsion-free, so C4 gives nothing; the proper symmetric subsets generate Z.
     These have polynomial growth. They are the tricosm and hexacosm groups, the only closed flat 3-manifold groups not
     covered by C2 (C2.1(6)).
   * Sol lattices Z² ⋊_A Z, A = ((2,1),(1,1)), with S = {t^{±1}, e₁^{±1}} (Γ^{ab} = Z). (With the standard
     S = {t^{±1}, e₁^{±1}, e₂^{±1}} it is covered: T = {e₁^{±1}, e₂^{±1}} spans the square grid, BKS + J1.)
   * Two-ended Γ with Γ/∆ ≅ Z, |∆| even and H₁(Γ;F₂) = F₂ (e.g. Z × A₄, since A₄^{ab} = Z/3): C2 does not apply, and
     non-bipartite S outside B's slab criterion (B Prop. 4.3) remain open (B's conjecture).
3. **A fractional reformulation** (the "route from fractional perfect matchings" asked for in `problem.tex`).
   *Remark R* [proved]. Let Γ be infinite and amenable. Cay(Γ,S) has an FIID perfect matching iff it has an FIID perfect
   fractional matching τ (measurable, equivariant, Σ_{e∋x} τ(e) = 1 a.s.) such that a.s. the graph P_τ := {e : τ(e) > 0}
   has no odd cycle and no two-ended component.
   *Proof.* ⇒: τ = 1_M (P_τ = M has only finite components, each an edge). ⇐: P_τ, transported to the Bernoulli shift as
   in C4 (v), is a Borel subgraph of the Schreier graphing with no isolated vertices, hence a locally finite graphing (its
   connectedness relation is a subrelation of the pmp, a.e. hyperfinite orbit relation, hence pmp and a.e. hyperfinite);
   it is bipartite (no odd cycles), and τ is a measurable perfect fractional 1-matching on it bounded by 1. BKS use
   supp(τ, c) = {e : 0 < τ(e) < c(e)} (Definition 3.2); for c ≡ 1 it is P_τ minus the edges with τ = 1, and each such
   edge is a whole component of P_τ (all other edges at its endpoints have τ = 0). So supp(τ, 1) is a union of components
   of P_τ: hyperfinite and nowhere two-ended. BKS Theorem 3.3 ("Let G be a bipartite graphing f : V(G) → N be integrable
   and c : E(G) → N be measurable. Suppose that G admits a measurable perfect fractional f-matching τ such that
   supp(τ, c) is hyperfinite and nowhere two-ended. Then G admits a measurable perfect f-matchings [sic] σ bounded by c
   such that |σ − τ| < 1."), applied with G = P_τ, f ≡ 1, c ≡ 1, gives a measurable perfect matching of P_τ, which is one
   of the Schreier graphing; BKS p. 6 converts it into an FIID perfect matching. ∎
   So for the open cases it suffices to find an FIID set F of edges meeting every odd cycle such that Cay(Γ,S) ∖ F carries
   an FIID perfect fractional matching with no two-ended support component. A deterministic Γ-invariant F is a union of
   generator classes, so Cay(Γ,S) ∖ F = Cay(Γ, S ∖ S_F) and this is just the sub-Cayley route (BKS + J1, C3); in the open
   examples of item 2 it is exhausted, so F must be random. (C4 is a different mechanism — contraction of finite cosets —
   and needs torsion.) For an FIID 2-colouring c = f + h (f the parity homomorphism, h an FIID correction) and
   F := {monochromatic edges}, the two colour classes automatically have equal density (left multiplication by an
   element with f = 1 exchanges them in law), but producing a perfect fractional matching on Cay ∖ F without two-ended
   support components is the difficulty [to prove].
4. Aut(Cay(Γ,S))-equivariant versions: all results here are Γ-FIID only (as in A and B).
