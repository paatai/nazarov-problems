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
