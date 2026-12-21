# AUDIT — target `rm-upper-tail` (problem N095(a): the upper tail in dimensions m ≥ 3)

Curated by Paata Ivanisvili.

## Constructor A (2026-12-21 05:57 PT)
`constructor_A.md` (md5 57cfd6d7…, 490 lines) and `code_A/face_counts.py` (face combinatorics for m ≤ 5, with output), by
bc-5f99e869. STATUS: PROVED. The proofs run the verified planar upper tails in ℝ^m: Bargmann–Fock (`targets/nodal-concentration-bf/
constructor_B.md`, Theorems B, B′) and the analytic class (`targets/analytic-upper-tail/`, Theorems AU, AL). They use the face
recursion of the verified Kostlan upper tail (`targets/kostlan-upper-tail/` §12) and the ℝ^m toolkit of the Kostlan lower tail
(`targets/kostlan-lower-tail/` §9).

**Setting:** F = q*W on ℝ^m, m ≥ 3 (m = 2 reduces to verified results). The class 𝒜_m: q is real, q ≢ 0, and holomorphic in
the tube T_τ = {|Im z| < τ}, with |q(x + iy)| ≤ A(1 + |x|)^{−β} there and β > m. Bargmann–Fock belongs to 𝒜_m for every τ and β,
and so does (1 + |x|²)^{−γ}, γ > m/2, whose covariance decays only polynomially. ν > 0 is the Nazarov–Sodin constant, and S is
a bounded open convex set containing 0.

**Claims (all tagged [proved] unless noted):**
- **Theorem U:** P{N_S(R;F) > (ν + ε)vol(RS)} ≤ Ce^{−cR}, for every q ∈ 𝒜_m. The speed R comes from the m-dimensional cells:
  tails e^{−cκ^{1/m}} (Bézout (d − 1)^m), summed over ≍ R^m tiles.
- **Theorem L:** for components of diameter ≥ δ, P{N^{≥δ}_S(R;F) > (ν + ε)vol(RS)} ≤ Ce^{−cR^{m/(m−1)}}. The speed is lost on the
  facets: large components are detected by a codimension-one skeleton, whose faces carry Bézout bounds (d − 1)^{m−1}.
- **Proposition 4.3 (the key new step):** for 2 ≤ k ≤ m, the counts of components on separated k-faces of a fine cubical
  complex have joint tails ∏ Ce^{−cκ^{1/k}}. The proof uses the degree-d Taylor polynomial of the restriction, Cauchy estimates
  for the complexified field on polydiscs inside the tube, and Lemma T_k (the inputs are listed in Remark 4.6).
- Supporting results: Lemmas 2.1–2.10 (field inputs in ℝ^m; Lemma 2.8: 0 is a regular value on every rational coordinate
  plane), Lemmas 3.1–3.2 (face recursion; C_m = (m−1)!(m−1)2^{m−2}), Proposition 4.1 (zeros on segments), Corollaries 4.4–4.5.
  β₀(m) = m suffices (Remark 2.11); necessity is not claimed.
- **Corollary 2S(a):** two-sided concentration at speed R for Bargmann–Fock, and for every q ∈ 𝒜_m with |K(x)| ≤ Ce^{−b|x|^α},
  α ≥ m/(m − 1). The lower half is Beliaev–Muirhead–Rivera's Corollary 1.6 (arXiv:1811.08169), with hypotheses checked
  (two-point nondegeneracy: Lemma 7.1).
- **Conditional:**
  - Corollary 2S(b) (every q ∈ 𝒜_m) assumes a lower tail at speed ≥ R.
  - Speed R^m for Theorem U (resp. L) assumes (OBT_k), joint exponential tails of k-face counts, for 2 ≤ k ≤ m (resp. m − 1).
  - (MEP_k) ⇒ (OBT_k) is [proved] (Proposition 7.3).

**Literature, by the constructor:** new as far as we can tell. McAuley (arXiv:2601.04002) gives variance asymptotics, so only
O(R^{−m}) tails by Chebyshev. His super-polynomial bounds need an arm-decay hypothesis, which fails at level 0 in d ≥ 3 because
the critical level is positive there (Duminil-Copin–Rivera–Rodriguez–Vanneuville, arXiv:2108.08008). Beliaev–Muirhead–Rivera
give lower tails only. Proposed sheet item: `constructor_A.md` §9. Its number must not clash with the `rm-lower-tail` proposal,
which also uses (11).

**Next:** a hostile audit (`audit_hostile_A.md`) and a blind reconstruction A from the statements-only brief
`blind_statements_A.md` (claims V1–V5).

## Blind reconstruction A, level 1 (bc-61f4e6e8; final 2026-12-21 06:37 PT)
`blind_reconstruction_A.md` (md5 228eb26a…, 555 lines) and `code_blind_A/` (check_examples.py and its 3.5 KB output). The reading
record lists no forbidden file: nothing else in this folder, nothing in `targets/rm-lower-tail/`. Sources were kept in /tmp.

**Verdicts:** V1, V2, V3 and V4 VALID, with complete proofs of its own; V5 NEW AS FAR AS WE CAN TELL.
- V1 (Theorem U): its own route, as follows.
  - Complexification on the tube, with covariance bounds uniform in the imaginary parts.
  - Edges: Jensen's formula on the edges, giving exponential moments.
  - k-faces: Taylor polynomials of adaptive degree with refined Bézout, plus Borell–TIS and Gershgorin bounds. This gives joint
    tails e^{−ck^{1/k}}, and a minimal-face lemma turns them into box tails e^{−ck^{1/m}}.
  - Tiles: the truncation F = F_r + G_r, the stability lemma, Hoeffding over residue classes and few bad tiles.
  - Truncated sums: Lemma 7.1 of the verified Kostlan upper tail, with a = 1/m.
- V2 (Theorem L): as V1, with every component of diameter ≥ δ charged to a face of dimension ≤ m − 1. Lemma 8.2 proves that
  N^{≥δ} is measurable, so the bound is on a true probability.
- V3 (Corollary 2S(a)): V1 plus BMR20 Corollary 1.6, with every hypothesis checked. Caveat: BMR20 state their law of large numbers
  for every affine stratified set; the blind verified it for convex sets and read their proof, which uses it only for cubes.
- V4 (examples): Bargmann–Fock and (1 + |x|²)^{−γ}, γ > m/2, τ < 1, whose covariance is ≍ (1 + |x|)^{−2γ}.
- V5: 31 arXiv and 4 OpenAlex queries. Exponential concentration was known only for eigenfunction fields in dimension 2; the
  other results give lower tails or super-polynomial bounds only.

**Answers to the brief's questions:**
- In V1 the speed R comes from the one-box tail e^{−ck^{1/m}}; in V2 it comes from the facets, as in the constructor's account.
- An ℝ^m Lemma U, with face counts in place of the boundary points, would give speed R^m.
- β > m enters only through summability of (1 + |x|)^{−β} on ℝ^m. The blind's first draft needed β > m + 1, from a ball count;
  it corrected this to the shell count before finishing.

## Hostile audit A (bc-4a8a12b2; final 2026-12-21 06:41 PT)
`audit_hostile_A.md` (md5 72b3ec33…, 307 lines) and `code_audit_A/` (audit_checks.py and its output). It audited
`constructor_A.md` (md5 57cfd6d7…, 490 lines), unchanged at 06:14 and 06:38 PT. The auditor did not open the blind's files.
Sources were kept in /tmp: BMR20 v3, McA26 v2, DRRV and NS16.

**Verdicts:** no fatal error.
- VALID:
  - Proposition 4.3 and Lemma 4.2, checked line by line: no independence or finite range is used;
  - Lemmas 2.1–2.10, 3.1, 3.2, Remark 2.11, Proposition 4.1 and Corollaries 4.4–4.5;
  - Theorem U, whose slowest event, (E3), is at speed R;
  - Corollary 2S(a) and Lemma 7.1, checked against the BMR20 source: the two-sided bound on |K| is what the proof needs, and the
    law of large numbers is used only for closed cubes;
  - Propositions 7.2 and 7.3. Corollary 2S(b) and the speed-R^m statements are correctly tagged conditional;
  - the examples and the proposed sheet text, with no overclaim.
- VALID WITH FIX:
  - Theorem L (F1);
  - Remark 5.3 (F2).

**Must fix:**
- F1: say that measurability of N^{≥δ} is not checked, so P is an outer probability, and the proof bounds the event, on Ω_*, by
  a finite union of measurable events. This is the convention of the earlier upper-tail items.
- F2: in Remark 5.3, the m = 2 case of Proposition 4.3 is the argument of Lemma J₀ of `targets/analytic-upper-tail/` (boxes of
  side ℓ ≤ ℓ_τ), up to constants and open versus closed boxes. It is not Proposition J^τ.

**Optional:**
- R1: BMR20's law of large numbers is stated for every affine stratified set; only its use for closed cubes is verified.
- R2: write ∏ C e^{−cn^{1/k}} in the proof in brief.
- R3: keep the outer-probability convention consistent on the sheet.
- R4: C_m = (m−2)!(m−1)2^{m−2} suffices.
- R5: cite DRRV as arXiv:2108.08008v3, the corrected version.

**Novelty:**
- Theorems U and L for m ≥ 3: NEW AS FAR AS WE CAN TELL.
- Corollary 2S(a): its lower-tail half is KNOWN (BMR20), and the two-sided concentration at speed R is NEW AS FAR AS WE CAN TELL.
- The searches: 15 arXiv queries, and forward citations of BMR20 (27), NS16 (178) and McA26 (2).
- Readings confirmed against the sources:
  - McAuley's super-polynomial bounds need d = 2 or an arm-decay assumption that the source says fails at non-critical levels in
    d ≥ 3;
  - DRRV Theorem 1.1;
  - the "weaker concentration bounds" sentence of arXiv:2303.07823.

**Agreement:** both checks pass. The blind's route is its own: Jensen on edges, an adaptive Taylor degree and a minimal-face lemma.
It shares the outline with the constructor: the tube, refined Bézout on faces, and the tiles of the verified planar proofs.

**Before the verdict:** item (11) of the N095 sheet (`targets/rm-lower-tail/`, verified 06:24 PT) gives the lower tail at
speed R^m under (W1_m)–(W3), and neither check had seen it. If every q ∈ 𝒜_m satisfies (W1_m)–(W3), Corollary 2S(b) is
unconditional: two-sided concentration at speed R for every q ∈ 𝒜_m. Both checkers were asked by 06:45 PT to confirm this hypothesis
check independently, as an addendum to their files. The coordinator verdict follows their answers.

**Addenda (06:44–06:45 PT):** both checkers answered YES independently.
- Hostile audit: `audit_hostile_A.md` is now md5 836c1cab…, 334 lines; its first 307 lines are unchanged.
- Blind: `blind_reconstruction_A.md` is now md5 49e729c7…, 587 lines; its first 555 lines are unchanged. The blind read only
  lines 195–254 of the sheet for this.
- The reasons agree:
  - (W3) and (W2_m) are part of the definition of 𝒜_m (the latter at y = 0);
  - (W1_m) follows from Cauchy estimates on polydiscs of radius τ/(4√m) inside the tube, which give |∂^αq(x)| ≲ (1 + |x|)^{−β}
    for every α, and 2β > m;
  - at ℓ = 0, item (11) counts the same components in the same sets RS;
  - ν(0) is the same Nazarov–Sodin constant.
- So the probability that |N_S − ν vol(RS)| > ε vol(RS) is at most Ce^{−cR} + 2e^{−c vol(RS)} for every q ∈ 𝒜_m, with no
  covariance hypothesis. Corollary 2S(a) becomes a special case, still correct.

## Coordinator verdict (2026-12-21 06:50 PT)
**VERIFIED: Theorems U and L, and two-sided concentration at speed R for every q ∈ 𝒜_m (Corollary 2S(b) with sheet item (11)).**
- For every m ≥ 2 and every kernel q holomorphic in a tube with |q(x + iy)| ≤ A(1 + |x|)^{−β}, β > m:
  - the count exceeds (ν + ε)vol(RS) with probability ≤ Ce^{−cR};
  - components of diameter ≥ δ do so with probability ≤ Ce^{−cR^{m/(m−1)}};
  - with (11), the count concentrates at speed R in both directions.
- For m = 2 these are items (5), (6) and (9).

**Both checks pass.**
- Hostile audit: no fatal error, and two one-sentence fixes, F1 and F2, both to the constructor's file.
- Blind: V1–V4 VALID with proofs of its own, including measurability of N^{≥δ}, and V5 NEW AS FAR AS WE CAN TELL.
- Both checks confirmed the hypothesis match with item (11) independently.

**Records:**
- N095 sheet item (12), the next free number (the constructor proposed (11)). The text is the constructor's §9 with R2 and R5
  applied. The two-sided statement comes from (11) instead of BMR20, which stays in the credit as a second route for covariances
  O(e^{−b|x|^α}), α ≥ m/(m − 1).
- Sheet changes: the Answer sentence (the upper tail at speed R in every dimension; open: speed R^m), item (12), the proof in
  brief, the credit, "Still open" (speed R^m in m ≥ 3 and its reduction to joint tails on k-faces), the audit line and DRRV v3 in
  the bibliography.
- The sheet keeps the convention of items (6), (9) and (10) for N^{≥δ} (R3).
- `problems.yaml`: our_status, short_title and a keyword.
- F1 and F2, the optional R1 and R5, and the tag of ledger row 15 go to the constructor (bc-5f99e869) for a version 2. The record
  above does not depend on them.

**Not recorded:**
- speed R^m under (OBT_k), and Proposition 7.3, which passed the hostile audit only;
- Remark 2.11 claims no necessity.

N095 stays half: the upper tail at speed R^m (R² in the plane) is open, and so is the trigonometric ensemble, whose two tails are
under review. Target closed, apart from the version-2 confirmation.

Constructor A version 2 (bc-5f99e869; stamped 06:52 PT): `constructor_A.md` md5 06242ff7…, 508 lines (23 insertions, 5 deletions
against version 1 of commit b47c9984).
- It applies F1 (outer probability after Theorem L), F2 (Remark 5.3 cites the argument of [AU] Lemma J₀), R1 (the scope of
  BMR20's law of large numbers) and R5 (DRRV v3).
- It tags ledger row 15 [proved], by Theorem U and sheet item (11), citing the audit's Addendum. Nothing else changes, per the
  constructor and the coordinator's reading of the diff.
- The changelog notes that §9 still calls this result "(11)", the number proposed in version 1; the sheet records it as (12).
- Confirmation requested from the hostile auditor (bc-4a8a12b2) at 06:53 PT. The verified record above is unchanged.

**Version 2 CONFIRMED** by the hostile auditor (bc-4a8a12b2) at 06:54 PT. The record is "Confirmation of version 2", appended to
`audit_hostile_A.md` (now md5 f3403edb…, 356 lines; the first 334 lines are unchanged).
- The diff against b47c9984 makes exactly the six changes: F1, F2, R1, R5 (two places), the row-15 tag and the changelog.
- The conditional wording of Corollary 2S(b) in the Summary, §1.3 and §7 is still true and its proviso is now met; aligning it is
  optional.
- **Target closed.**
