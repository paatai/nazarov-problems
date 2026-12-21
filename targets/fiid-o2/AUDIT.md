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

## Hostile audit A (bc-7020f510; final 2026-12-21 09:30 PT)
`audit_hostile_A.md` (md5 2c0cbffc…, 867 lines) and `code_audit_A/` (gamma.py, case_split.py, subset_check.py, switch_O.py,
switch_O_sigma.py and outputs). Audited `constructor_A.md` md5 32648750… (unchanged during the audit); sheet compared at 7a0d94ee.

**Verdict: VALID WITH FIXES (F1–F4).** Every proof checks; no gap needs a new lemma. Per result (§8): Lemmas 2.1–2.4, Theorem H,
Corollaries H1–H4, Lemma G, Lemma S, Lemma Sp, Proposition C, Lemmas 7.1–7.2, Proposition 7.3, Theorems K, K″, K⁺ and Corollaries
K1, K4, K5, Lemma 10.1, Theorem B‴ (i)–(iv) (F3 citation only), Lemma O.1, Lemma S⁺, Lemma O.2, Theorem O and Corollary O1 VALID;
Corollaries B4, B5 and Z VALID WITH FIX F1.
- F1 (scope): B4, B5 and Z claim Borel-matchability for every generating set, but sets with ⟨S_odd⟩ of finite index are sent to
  Corollary C′ (sheet (5)(c)), which is FIID only. Corrected (Z′): in both groups every Cay(Γ,S) has an FIID perfect matching, and S
  is Borel-matchable whenever ⟨S_odd⟩ has infinite index; this includes the whole class of (5)(d), so target (b) stands. Borel
  residue, not claimed: e.g. S = {t^{±1}, (e₁t)^{±1}} (all elements odd; the case split leaves 10044 tricosm and 9538 hexacosm sets
  of its search box with no Borel route). This matches the blind's Lemma O and its missing "BAL".
- F2 (credit, c.655–659): the two three-element sets of constructor D's lemma O2 were already covered through subsets ((5)(b) for
  the hexacosm one; (4)(b) for the tricosm one, K4 adding Borel). The two (5)(d) examples need no caveat.
- F3: Gallai's lemma = Lovász–Plummer Theorem 3.1.13 (or Exercise 3.2.5 / Theorem 5.5.24).
- F4: the sheet text is rewritten against commit 7a0d94ee as a new item (8)(a)–(c) after (7) (§9.1–§9.10: header, Answer box,
  (4)(a), (5)(d), (7)(c) and its proof in brief, item (8), its proof in brief, credit, Still open, audit record line).
- Remarks R1–R7 (R1: the Borel residue; R2: Z uses only B, B″, C′, K, O, O.2, F0 (hexacosm) and B, B″, C′, B‴(i), K, B‴(iv)
  (tricosm); R6: BKS Question 1.5 answered for these one-ended groups).
- Numerics: all nine constructor scripts reproduced; case_split.py routes all 58843 tricosm and 55979 hexacosm generating sets of
  its box with 0 bad; switch_O.py: 1332 one-step switches and 73 (TL) chains, 0 bad; negative controls fail where they change
  anything (R4).
- Novelty: H, K, K″, K⁺, B‴, O and their corollaries, and the Borel part of Z′: NEW AS FAR AS WE CAN TELL; the FIID part of Z′ for
  ⟨S_odd⟩ of finite index is KNOWN (BKS Theorem 1.4 via (5)(c)). Limitation: the citer lists of BKS and Weilacher were not
  retrievable (rate limits).

## Coordinator assessment (09:32 PT)
- Passed both checks: part (a) (Theorem H, Corollaries H1–H3: blind Q1, Q2), Corollary K1 (Q3), Corollary K4 (Q4), and Theorem K
  (the blind's Proposition H is the same statement, proved by its own route). These are recordable.
- Passed the audit only: the Borel statement of Z′ for all of (5)(d) (Theorems B‴ and O with Lemmas 10.1, O.1, O.2, S⁺, Corollaries
  B4/B5 and O1 as corrected). The blind did not reconstruct it (level 1), found no counterexample, and its "uncovered" hexacosm set
  {t^{±5}, (e₁t⁶)^{±1}} is in the scope of Theorem O (t^q with q = 5 and the non-central e₁t⁶ of t-exponent 6).
- Decision: blind reconstruction B at level 2 (`blind_statements_B.md`: the statements of Lemma S, Lemma Sp, Proposition C, Lemma
  S⁺, Lemma 10.1, Theorem B‴, Lemma O.1, Lemma O.2, Theorem O and the corrected case split), to be launched now; constructor
  version 2 with F1–F3 requested. Recording of item (8) waits for blind B; if blind B fails, (8)(a) and the parts of (8)(b) that
  passed both checks are recorded alone.

**Constructor version 2 DONE 09:38 PT** (`constructor_A.md` md5 c43bfcaa…, 1045 lines): F1 (Borel scope of B4, B5, Z), F2, F3,
F4 applied; Remark R1 added after Corollary Z. Confirmation requested from the auditor (bc-7020f510) at 09:51 PT.

**Auditor's confirmation of version 2: CONFIRMED WITH REMARKS** (09:56 PT; §10 of `audit_hostile_A.md`, md5 3f483b5e…, 959 lines).
All 16 hunks checked against version 1 (F1 items 1–9, F2, F3 verbatim; F4 defers to §9); every line outside them is byte-identical, so
the §8 verdicts stand and B4, B5, Z are VALID as restricted. The new remark (no measurable 2-coloring for {t^{±1}, (e₁t)^{±1}}) is
correct. Optional wording only: V2-R1 (one more link in the ergodicity step of that remark; not in the §9 sheet text) and V2-R2
(the statement of B4 as a full sentence). §9 sheet text: no change needed.

## Blind reconstruction B (bc-51e45295; level 2; final 2026-12-21 10:23 PT)
`blind_reconstruction_B.md` (md5 ad8f35b3…, 624 lines) and `code_blind_B/` (`gammagrp.py`, `theorem_O.py`, `btriple.py`,
`case_split.py`; evidence only). Reading record: the brief `blind_statements_B.md`, ROLES.md, the N196 sheet, `fiid-matchings/`
constructor D, blind D, audit D and the allowed sections of its AUDIT.md, and [LP] §§3.1–3.2; no other file of this folder (one
`git status --short`, for file names only).

**Verdicts (own proofs):**
- P1 VALID: Lemma S (even with the radius D + ℓ + 1), Lemma Sp, Proposition C (through Lemma G, whose proof it re-checked), and
  (H2⁺)/Lemma S⁺ (an (H2⁺) system is an (H2*) system after adding trivial defects, ℓ′ = max(ℓ, 3)).
- P4 VALID: Lemma O.1, Lemma O.2 (i)–(iv), and Theorem O, written out as an explicit (H2⁺) system (pairs {κ(v,0), κ(v+w,0)},
  bridges the columns of the types in E_g, routes b^{±L} with t^{±3q} hops; the two orientations use complementary halves of the
  bridge list).
- P2 VALID: Lemma 10.1 and Theorem B‴ (i), (ii), (iv); (iv) through Gallai's lemma [LP, Theorem 3.1.13], hypotheses checked, with a
  direct proof of the case used. B‴(iii) is VALID but not an independent route: its hypotheses imply those of (iv).
- P3 and P5 VALID (each uses only part of Lemma 6.1).
- P0 VALID (Corollary Z′: an FIID perfect matching for every S, Borel-matchable when ⟨S_odd⟩ has infinite index), given the
  verified inputs Theorem K (blind A's Proposition H), Theorems B and B″, Lemma F0 and Lemma G with import I1; for the FIID part, the
  reduction of constructor D §3.2 and sheet items (4)(a) and (5)(c).
- P6: all five example sets generate Γ, lie in the class of (5)(d) and are covered (hexacosm: Theorem O, the second set after
  conjugation by (U, 0), U = (0, −1), and F0; tricosm: B‴(i), B‴(iv), B‴(iv) with |Q| = 60).
- P7 (the brief's scope wording "when ⟨S_odd⟩ has finite index, none of the above gives Borel(S)"): INVALID as literally stated.
  S = {t^{±1}, (e₁t)^{±1}, (e₁t⁶)^{±1}} has ⟨S_odd⟩ = Γ and is Borel-matchable by Theorem O (hexacosm) and B‴(i) (tricosm); Theorems B
  and B″ give further examples. VALID in the corrected form "nothing above applies when S has no even element", which covers
  {t^{±1}, (e₁t)^{±1}}; proved with a colour-balance obstruction (for S of odd elements there is no (H2*)/(H2⁺) transition system
  for any two-phase family, by constructor D's Lemma 6.2, re-checked, or for the 2q phases of Lemma O.1).
- Numerics: Theorem O gadgets and switches, 0 defects in 8 parameter sets (the negative control fails); B‴, 0 defects; the case
  split, 6000 random generating sets per group, none falls through.
- Notes: Theorems K, B and B″ are used as black boxes with their hypotheses checked; the CJMST statements are taken from blind D's
  quotes; the proof of Lemma G writes "this k" where k⁻¹ is meant (harmless: (TL) holds for every k); Lemma T* is not used.

## Coordinator verdict (2026-12-21 10:27 PT): VERIFIED
- (8)(a) and the first sentence of (8)(b) (Theorems H, K and Corollary K4) passed the audit and blind A (Q1–Q4; Proposition H is
  Theorem K by its own route). The tricosm and hexacosm statements of (8)(b) (Theorems B‴ and O with Lemmas 10.1, O.1, O.2, S,
  Sp, S⁺ and Proposition C) and the Borel statement of (8)(c) (Corollary Z′) passed the audit and blind B (P0–P6, level 2). The
  FIID statement of (8)(c) follows from the Borel statement when ⟨S_odd⟩ has infinite index, and is (5)(c) (a consequence of
  BKS Theorem 1.4) otherwise.
- P7 was the coordinator's scope wording in the brief, not a claim of the constructor or of the proposed sheet text. The
  "Still open" sentence of audit §9.9 leaves open only the sets with ⟨S_odd⟩ of finite index to which no Borel statement of
  (5) or (8) applies, so blind B's refutation changes no sheet text; its corrected form agrees with the example
  {t^{±1}, (e₁t)^{±1}} named there.
- Sheet N196: audit §9.1–§9.10 applied verbatim (§9 was unchanged by the version-2 confirmation), with the audit-record line
  naming blind reconstructions A and B, one sentence on the two blind reconstructions added to the proof in brief of (8), and the
  optional spelling fix ("edge colorings", twice). PDF 11 pages, no unresolved references. N196 stays half.

TARGET CLOSED.
