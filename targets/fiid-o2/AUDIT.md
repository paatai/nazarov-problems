Curated by Paata Ivanisvili.

# AUDIT — target `fiid-o2` (problem N196, lemma O2: the generating sets of the tricosm and hexacosm groups left in (5)(d))

## Constructor A (bc-1b38f570; final 2026-12-21 08:23 PT)
`constructor_A.md` (md5 32648750…, 1048 lines) and `code_A/` (9 scripts, exact integer arithmetic; evidence only).

**Claims:**
- Part (a), Theorem H and Corollaries H1–H3: in either group, if S contains c = (w,2) and an odd a with ac ≠ ca, then S is
  Borel-matchable (columns are the helical cosets of ⟨c⟩, using c³ = t⁶ central). In the hexacosm, every S containing an
  element (w,±2) with w ∉ (I+ρ)Z² is Borel-matchable; with the verified Corollary F, in both groups every S containing an
  element of t-exponent ±2 is. The hexacosm example {(e₁t³)^{±1}, (e₁t²)^{±1}} of (5)(d) is settled.
- Part (b), Corollary Z: in both groups, every finite symmetric generating set is Borel-matchable, so the class of (5)(d)
  is empty. The new tools: one-step switches between adjacent phases (Lemma S), spliced with the gluing lemma of blind
  reconstruction D (Lemma G, proof reproduced; it was accepted with that blind but not separately audited), and
  orientation-dependent bridges (Lemma S⁺).
  - Theorem K: c ∈ S with h(c) = ±2m, 3 ∤ m, and an odd a ∈ S with ac ≠ ca (4m phases; closed routes a^L with non-zero
    displacement). Corollary K1: the tricosm example {(e₁t³)^{±1}, (t⁴)^{±1}}. Corollary K4: every S with an element of
    t-exponent ±4. Proposition 7.3: opposite phases have no one-step system, which is why the switches go through adjacent
    phases.
  - Tricosm, Theorem B‴ and Corollaries B4–B5: odd a with a³ central, two phases of a-rungs switched by a pairing of the
    a-columns; when a is central the pairing comes from a perfect matching of a finite vertex-transitive graph of even
    order (Gallai's lemma, Lovász–Plummer Ch. 3).
  - Hexacosm, Lemma O.2, Theorem O and Corollary O1: an odd a = (u,q) is conjugate to t^q by a translation when 3 ∤ q (or
    u ∈ 2Z²); if b = (w,6k) ∈ S is not central, the 2q phases of t^q-rungs are switched by the routes b^L and b^{−L} with
    hops a^{±3}. Every hexacosm S left by (5)(b)–(c) falls under Theorem K or Theorem O.
- Numerics: all scripts give TOTAL bad = 0 and every negative control fails.

**Weakest points (constructor's list):** the bookkeeping of t-exponents mod 6 in Theorem O; Lemma S⁺; the case split of
Corollary O1; Lemma G (not separately audited before); Gallai's lemma and the lift in B‴(iv).

**Literature (constructor):** none was searched beyond the sources of constructor D and blind reconstruction D; Gallai's lemma is
classical. The novelty check is left to the audit and the blind.

**Proposed sheet text:** an item (N) for part (a), and an item (N+1) for part (b), with which (5)(d) and its list of uncovered
examples would be removed.

**Checks launched 08:26 PT:** hostile audit A (bc-7020f510; `audit_hostile_A.md`, `code_audit_A/`) and blind reconstruction A
(bc-31736bd0), level 1, from `blind_statements_A.md` (claims Q0–Q8).

## Blind reconstruction A (bc-31736bd0; level 1; final 2026-12-21 09:29 PT)
`blind_reconstruction_A.md` (md5 fd4eb612…, 509 lines) and `code_blind_A/` (`gadgets.py` and two seed runs; evidence only). Reading
record: ROLES.md, the brief, the N196 sheet, `fiid-matchings/` constructor D, blind D, audit D and parts of its AUDIT.md (allowed),
and literature in /tmp; no other file of this folder (it saw the names of the audit files in a status listing, not their contents).

**Verdicts:**
- Q0 VALID (direct computation).
- Q1 VALID (part (a): a hexacosm element (w, ±2) with w ∉ (I+ρ)Z²): its Lemma T* with 4 phases on ⟨c⟩-columns; one-bridge gadgets
  for adjacent pairs, direct s-edges for opposite pairs; s ∉ C(c) since otherwise c = g².
- Q2 VALID (the hexacosm example of (5)(d)), Q3 VALID (the tricosm example, with an explicit gadget).
- Q4 VALID in both groups (t-exponent ±4): eight phases, its own one-step switch (Lemma S) spliced with Lemma G of blind D (both
  proofs checked); Case 1 (an odd s ∉ C(c)) and Case 2 split by h(b) mod 8.
- Q5, Q6, Q7 NOT RECONSTRUCTED (part (b), Corollary Z: every generating set of either group). No counterexample: every set it
  examined is either covered or fails only for lack of a construction. Missing lemmas, in its words: SL (a switch for slanted
  columns, c = (w, 2m) with 3 | m, w ≠ 0; sketched only), BAL (zero-current switching for bipartite S and S with central even part),
  P (tricosm patterns with helical even exponents other than ±2, ±4). It names the hexacosm set S = {t^{±5}, (e₁t⁶)^{±1}} (in
  (5)(d), not bipartite) as uncovered by every tool it has. Proved along the way: Lemma O (for S of odd elements, no perfect matching
  equals R₀(a) near F and R₁(a) far away: a current-counting argument with polynomial growth), a positive tricosm family
  {t^{±1}, (e₁t^k)^{±1}}, k odd, and the classification of hexacosm (5)(d) modulo SL.
- Q8: none of Q1–Q6 found in print (Weilacher Theorems 1–2 and Problem 4; BKS Theorem 1.4 and Question 1.5; six citing works).
- Numerics: 316/316 adjacent transitions give valid gadgets in each of two seeds; negative controls fail as predicted.
- Weakest points (its own): Lemma S and the splicing are unaudited; Q4 Case 2 with h(b) ≡ 4 mod 8 relies on σ_s⁴ = id.

**Coordinator note (09:30 PT):** part (a) (Q1, Q2) and Q3, Q4 have passed the blind. Part (b) cannot be recorded on this blind: if
the hostile audit finds Corollary Z valid, a level-2 blind B will be given the statements of Theorems K, O, B‴, Lemma O.2 and
Corollary O1, and asked in particular about S = {t^{±5}, (e₁t⁶)^{±1}} and about bipartite S (Lemma O).

**Open:** hostile audit A (bc-7020f510).
