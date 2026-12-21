Curated by Paata Ivanisvili

# Audit record — target `kostlan-variance-limit` (N094: the limit of n^{−m/2} Var N for Kostlan's ensemble)

## Constructor A (bc-2dba8c15; eighth pass, rank 5; final 2026-12-21 06:47 PT)
`constructor_A.md` (md5 1d47310c…, 676 lines; no code). STATUS: PARTIAL.

**Claims:**
- Theorem A: lim n^{−m/2} Var N(f_n) = 2|𝕊^m| σ²_BF(m) for every m ≥ 2. σ²_BF(m) is the Bargmann–Fock constant of
  Beliaev–McAuley–Muirhead (Theorem 1.2), which equals McAuley's (arXiv:2601.04002 v2, Theorem 2.3(1)).
- Corollary A.1: the limit is positive (BMM24 Theorem 1.3), which gives a second proof of item (1)(b) with the constant identified.
- Corollary A.2: the same limit holds for nodal domains.
- Corollary A.3: for the ℝP^m count, n^{−m/2} Var → vol(ℝP^m)σ²_BF for m = 2 (all n) and for odd n (all m).
- Proposition C:
  - (a) N(𝕊^m) = 2N(ℝP^m) − N_self;
  - (b) N_self = 1 for odd n, and N_self = n mod 2 for m = 2;
  - (c) for m ≥ 3 and even n ≥ 4, P(N_self ≥ 2) > 0, which refutes the planner's claim. This agrees with K3 of
    `targets/algebraic-variance/`, found independently.
- Theorem B (the CLT, normalization n^{m/4}): NOT proved. The missing lemma is a stratified BV structure for block counts on
  coefficient space.

**Route:** the variance identity of `targets/kostlan-variance/` is rewritten as a signed two-point Kac–Rice integral whose weights
are the jumps at the two singular points. On a good event, a jump is twice the jump of a local count in a ball of fixed radius; the
factor 2 is the antipodal copy. The Palm local fields converge to Palm Bargmann–Fock fields, and the uniform two-point bounds give
dominated convergence. The good event has probability → 1 because a Palm Bargmann–Fock field has at most one unbounded nodal
component. This is Severo's uniqueness theorem (IMRN 2023, Corollary 1.2), transferred by Cameron–Martin (his Lemma 2.4) and a
flow-stability argument. No finite-range approximation is used.

**Other notes:**
- Literature, by the constructor: NEW AS FAR AS WE CAN TELL (§12).
- The proposed sheet text is in §13. It also proposes N094 item (4), as do `trig-variance-lower` and `algebraic-variance`;
  items are numbered in the order they are verified.

**Checks launched 06:52 PT:**
- hostile audit A (bc-4e816bf1), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-8d69c466), level 1, from `blind_statements_A.md` (claims H1–H5).

## Blind reconstruction A (bc-8d69c466; level 1; finished 07:40 PT)
`blind_reconstruction_A.md` (md5 86a76716…, 506 lines); code in `code_blind_A/` (`check_factor2.py`, `check_bf3d.py`, `check_s3.py` and
small outputs). The reading record heads the file; no forbidden file was opened.

**Verdicts:**
- H1 (n^{−m/2} Var N(f_n) → 2|𝕊^m|σ²_BF(m), every m ≥ 2): VALID, with its own proof on top of verified and published inputs:
  - a signed version of the verified two-point formula, folded by rotations and the antipodal map;
  - an n-independent integrable majorant built from verified lemmas of `targets/kostlan-variance/`;
  - the pointwise limit of the integrand through a Skorokhod coupling of the two-point Palm fields;
  - localization of the jump: an antipodal doubling lemma, and the identification of the sphere jump with twice the stable pivotal sign
    of the Bargmann–Fock Palm field ([BMM25]);
  - its own Palm transfer lemma, carrying Severo's uniqueness (m ≥ 3) and Beffara–Gayet/Alexander non-percolation (m = 2) from the
    Bargmann–Fock field to the two-point Palm field;
  - identification with [BMM25, Theorem 3], with the factor ¼·2·4 = 2 and the box and counting conventions rechecked.
- H2 (the limit is positive; the same limit for nodal domains): VALID, from H1, [BMM24, Theorem 1.3] and the verified N + 1 count of nodal
  domains.
- H3 (the ℝP^m limit vol(ℝP^m)σ²_BF for m = 2 and every n, and for odd n and every m): VALID, from H1 and H4(a)–(b).
- H4(a) N(𝕊^m) = 2N(ℝP^m) − N_self: VALID. H4(b) (N_self = 1 for odd n; N_self = 0 for m = 2 and even n): VALID, with its own proofs
  (an involution of the dual tree; Schoenflies and Brouwer). H4(c) (m ≥ 3, even n ≥ 4: P(N_self ≥ 2) > 0): VALID, by an explicit form
  with two self-antipodal components S¹ × S^{m−2}.
- H5: NEW AS FAR AS WE CAN TELL (about 12 arXiv queries; the citers of BMM24 and BMM25 screened). No exact variance asymptotics for
  component counts of a spherical or projective ensemble were found.

**Numerics (evidence only):** on 𝕊², Var N/n = 0.372 ± 0.014 (n = 24) and 0.369 ± 0.014 (n = 48), against the predicted 8πσ²_BF(2) ≈
0.36–0.38 from Bargmann–Fock boxes; the factors 4π and 16π are excluded. On 𝕊³ the factor-2 constant fits to about 20%.

**Weak points it lists:**
- the Palm transfer lemma is its own argument and carries H1 (a polynomial lower bound at infinity for the conditioned field, a flow
  homeomorphism on non-compact zero sets, a Fubini step, the flow near the boundary sphere and the index-1 case analysis);
- the Morse-chart and annulus-isotopy steps of its pivotal-sign lemma are standard but not written in full;
- the identification of the jump with the difference of component counts depends on the box convention and on local versus global
  perturbations giving the same jump;
- the Skorokhod coupling through chart restrictions, and the non-degeneracy of the Palm law;
- the majorant is a rearrangement of verified lemmas, which should be checked.

## Hostile audit A (bc-4e816bf1; finished 07:49 PT)
`audit_hostile_A.md` (md5 622287a2…, 555 lines); code in `code_audit_A/` (planar Bargmann–Fock and Kostlan 𝕊² Monte Carlo, Clifford-type
examples on 𝕊³). Audited file: `constructor_A.md` (md5 1d47310c…, 676 lines), unchanged during the audit. No blind file was opened.

**Overall: Theorem A is VALID WITH FIXES (F1–F3); all three are local repairs and the architecture is unchanged.**
- F1 (Lemma 6.1(iii)): transversality to the spheres ∂B(p_0, r) "for every r" is false with positive probability (explicit
  counterexample for every m ≥ 2 and n ≥ 4: an oval at constant distance from p_0). The fixed-r version is true and is all that is used.
- F2 (§7 preamble, Borel measurability of N_∞): local constancy on cubes needs Ehresmann's theorem with corners; replace the cubes by
  balls (then Lemma 4.2's argument applies verbatim) or cite a stratified first-isotopy lemma.
- F3 (Lemma 7.2): a Lusin–Souslin / product-σ-algebra sentence before Severo's Lemma 2.4 (Cameron–Martin), and the joint measurability
  needed for the Fubini steps.
- F4 (§11, Theorem B, which is correctly marked as not proved; no CLT is claimed): four overstatements to reword ("already available"
  becomes "expected, not written"; the (B3) rate and its reduction to (B1)–(B2) are dropped, since McAuley's quantitative additivity
  gives at best O(R^{−ε}) at the planar nodal level and is not known to apply for m ≥ 3; Newman's argument is McA26 §5.3; "technical,
  not conceptual" is an opinion, and the "smallest missing lemma" is "a first missing lemma").
- F5 (proposed sheet text): item label (6); "along odd n" for ℝP^m when m ≥ 3; credit McAuley's anticipation [McA26, §2.5]; cite
  "Theorem 2.3 (arXiv v2 numbering)"; the Sev23 bibitem is IMRN 2024, no. 11, 9002–9009; a proof-in-brief and a novelty bullet; the
  status lines, "What remains" and the audit-record line. F5(h): Proposition C(b) gives N(f_n) = 2N_n − 1 almost surely for odd n in
  every dimension (checked independently through the involution of the tree of nodal domains), so the remark after item (5), "For m ≥ 3
  no such identity holds", must be restricted to even n, and the real-algebraic bullet of "What remains" narrowed.
- Valid with no fix: Corollaries A.1–A.3, Proposition C(a)–(c), and every other lemma (table in audit §0). Optional remarks R1–R8.
- The factor 2|𝕊^m| was recomputed independently (audit §2). Published inputs were checked against the sources: BMM24 Theorems 1.2–1.3
  and Assumption 1.1; McAuley arXiv:2601.04002 v2 Theorem 2.3(1) and Lemmas 3.1, 3.9, 4.4 (Theorem 2.5 in v1); Severo Corollary 1.2,
  Remark 1.3 and Lemma 2.4; the cube normalizations of BMM24 and McAuley agree; the facts quoted from `targets/kostlan-variance/` match.
- Novelty: NEW AS FAR AS WE CAN TELL (34 arXiv queries, OpenAlex citers of BMM24, McA26 and BMM25, 4 web searches, Crossref), provided
  McAuley's explicit anticipation of limit theorems on manifolds is credited.
- Numerics (evidence only): planar Bargmann–Fock boxes of side 16–128 give 8πσ²_BF(2) = 0.38 ± 0.02; Kostlan on 𝕊², n = 100–200, gives
  Var N/n = 0.386 ± 0.006 (step 0.1) and 0.404 ± 0.009 (step 0.05). A missing or extra factor 2 is excluded. On 𝕊³ the Clifford-type
  examples have N_self = 2 and survive small Kostlan perturbations; in 5100 pure Kostlan samples (n = 4, 6, 8) N_self was 0 or 1.

## Coordinator verdict (2026-12-21 07:50 PT)
**VERIFIED: Theorem A (lim n^{−m/2} Var N(f_n) = 2|𝕊^m|σ²_BF(m) for every m ≥ 2), Corollaries A.1–A.3 (the limit is positive; the
same limit for nodal domains; the ℝP^m limit vol(ℝP^m)σ²_BF(m) for m = 2 along all n and for m ≥ 3 along odd n) and Proposition C
(N(𝕊^m) = 2N(ℝP^m) − N_self; N_self = 1 for odd n and N_self = 0 for m = 2 and even n; P(N_self ≥ 2) > 0 for m ≥ 3 and even n ≥ 4).
Theorem B (the CLT) is not proved and is not recorded.**

**Both checks pass:**
- Hostile audit: VALID WITH FIXES, no gap in the argument. F1–F3 are local repairs (a quantifier, two measurability statements) and
  concern the constructor file; F4 concerns its §11 assessment; F5 is applied to the sheet.
- Blind (level 1): H1–H4 VALID with its own proofs, including its own transfer of the uniqueness of the unbounded component to the
  conditioned Bargmann–Fock fields and a tree argument for N_self = 1 at odd n; H5 NEW AS FAR AS WE CAN TELL.
- The two independent numerical checks of the constant (the audit's planar Bargmann–Fock Monte Carlo and the blind's) agree with the
  Kostlan Monte Carlo on 𝕊² through the factor 2|𝕊²| = 8π.

**Records:** N094 sheet item (6), from audit §9 (i)–(ix), with two changes:
- in edit (ii), "but not for even n ≥ 4" becomes "for even n ≥ 4 it fails", so that the sentence says nothing about n = 2;
- the proof in brief adds one sentence on the blind's independent proof.
Also problems.yaml, README (rebuilt), PROGRESS and STATE.

**Credit, as recorded:** σ²_BF(m), its positivity and McAuley's formula are Beliaev–McAuley–Muirhead's and McAuley's; McAuley
anticipated limit theorems on manifolds through the covariance formula of BMR20; the uniqueness of the unbounded component is Severo's.
New: the localization of the jumps on the sphere with the antipodal factor 2, the transfer of Severo's theorem to the conditioned
Bargmann–Fock fields, and the identification of the limit; through N(f_n) = 2N_n − 𝟏{n odd}, also the first limit of
d^{−m/2} Var N_d on a real projective manifold that we know of (Kostlan's ℝP^m; along odd n if m ≥ 3).

**Open:** constructor version 2 with F1–F4 (and R1–R8; §13 to quote the recorded sheet text), to be confirmed by the auditor.

**Constructor version 2 (bc-2dba8c15; 08:06 PT; md5 c2660cdb…, 809 lines; version 1 was md5 1d47310c…, 676 lines):**
- No theorem statement changed: a script compared all 26 labelled statements of versions 1 and 2. Only Lemma 6.1 changed, through F1
  ((iii) now holds for each fixed r almost surely, hence simultaneously for countably many r; the uniform version is false).
- F2 (balls instead of cubes in §7, with the local constancy of the counts from the Ehresmann lemma with corners of [KV]), F3 (the
  Lusin–Souslin and product-measurability paragraph before Lemma 7.2), F4 (§11: "a first missing lemma"; (B3) needs truncated arm-event
  bounds under the Palm measures of McAuley §4.3) and F5 (citations and credit: McAuley's anticipation, Severo IMRN 2024, BMM24 Ann.
  Probab. 2024) are applied, with R1–R8. §13 now quotes the recorded sheet text from commit a41c495f, byte-identical by script.
- Two points flagged by the constructor: F3 is applied with C³(ℝ^m) in place of the audit's C¹(ℝ^m), because the flows of Lemma 4.2
  are C³; and the short proof that the avoidance set Z_n is empty for n ≥ 3 (§2.1) is new text, though the fact is the kostlan-variance
  audit's K-F2 and nothing depends on it.
- Sent to the auditor (bc-4e816bf1) for confirmation at 08:09 PT.

**Auditor's confirmation of version 2 (bc-4e816bf1; 08:18 PT): CONFIRMED WITH REMARKS.** `audit_hostile_A.md` has a new section
"Confirmation of version 2" (md5 6c47e50e…, 620 lines); its first 55,799 bytes are unchanged (md5 622287a2…, checked by the
coordinator), so the constructor's "audit §k" references stay valid.
- F1–F5 VALID as applied. On F2: the three pieces have pairwise disjoint boundary spheres, so there are no corners. On F3: C³ is
  consistent with the paths of all conditioned Bargmann–Fock fields (C^∞ almost surely), and is better than the audit's C¹ (the
  Ehresmann flow needs C³ families).
- R1–R8 applied; the new proof that Z_n is empty is correct (jet determinant 1, numerical cross-check in
  `code_audit_A/zn_empty_check.py`).
- Statements: the same 26 labels, only Lemma 6.1 changed (as F1 requires); the five quoted blocks of §13 are byte-identical to the
  sheet at a41c495f (`code_audit_A/check_v2.py`). Sheet item (6) is unaffected.
- Optional remarks: C1, §10's second proof of N_self = 1 should give the two-line reason (the centre of the tree; distance
  preservation) instead of pointing to audit §3.9; C2, the last clause of Lemma 6.1(iii) should say explicitly that the radii lie
  below π√n/2 (§9.1's use is correct as written).
- Version 2.1 with C1 and C2 requested from the constructor (bc-2dba8c15) at 08:23 PT; the coordinator checks it against the diff.

**Version 2.1 (08:26 PT; md5 bb7a445a…, 820 lines), checked by the coordinator against the diff of version 2:** 12 inserted lines
and 1 changed line, exactly C1 (the centre-of-the-tree argument for "at least one" flipped edge and the distance argument for "at
most one", both correct), C2 (the radii of the last clause of Lemma 6.1(iii) restricted to (0, π√n/2), consistent with §9.1), a
version note and a log line. No other statement changed. **Target closed**; Theorem B (the CLT) remains open, as recorded on the sheet.
