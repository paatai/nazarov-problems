# AUDIT — whitenoise-variance-lower (N225, Q2: volume-order variance of component counts for white-noise fields without a sign condition)

Curated by Paata Ivanisvili.

## Constructor A (2026-12-21 04:22 PT)
`constructor_A.md` (md5 851696da…, 634 lines, final 04:22 PT) and `code_A/`, by bc-a860b72b (seventh pass, rank 3).
STATUS: PROVED (constructor's claim); Corollary B is conditional only on BMM25 Theorem 3 as published.

**Claims** (F = q*W on ℝ^d, d ≥ 2, W white noise; q ∈ C³, q ≢ 0, |∂^α q(x)| ≤ A(1 + |x|)^{−β} for |α| ≤ 3, some β > d; no
condition on ∫q):
- Theorem A: for every level ℓ and both counts (components of {F = ℓ}, resp. {F ≥ ℓ}, contained in the open cube (−R, R)^d, the
  convention of BMM24/BMM25), Var N(R) ≥ cR^d for R ≥ R₀. Constants are ineffective; only first moments (Kac–Rice) are used.
- Corollary B: with the decay bound for |α| ≤ 4, σ²_⋆(ℓ) > 0 in BMM25 Theorem 3 for every ℓ and both counts, so Question 1 of BMM25
  has a positive answer for this class, whatever the sign of ∫q.
- Side claim: for ∫q > 0 the threshold of the positivity proof of BMM24 (Theorem 1.3) is lowered from β > 5d/2 to β > d.
- Not claimed: balls (§12, conditional on ball versions of BMM25 Lemmas 2 and 12), long-range fields (K ∉ L¹, e.g. the random
  plane wave), the order of the variance when β ≤ d.

**Route:** BMM24's scheme (a first-order Hoeffding projection over independent local pieces of the white noise, and a large local
perturbation that destroys the components in a box), in the form of the verified N094 lower bound (`targets/kostlan-variance-lower/`).
New ingredients claimed:
- a plane-wave bump φ_j = a_L 1_{Q_j} cos(ω·(y − c_j)) with q̂(ω) ≠ 0, which exists for every q ≢ 0 and replaces the level shift
  that needs ∫q ≠ 0;
- a tangency count in place of the critical-point count: every compact level or excursion component has a level-ℓ point whose
  normal is parallel to a fixed v ⊥ ω (Lemmas 5.1, 5.2), and such points are exponentially rare in M for the bumped field;
- a box accounting inequality with a multi-point jump lemma (Lemma 5.4, Proposition 5.5), assembled from BMM25 Lemmas 2 and 12,
  with strong non-degeneracy at the vertices (BMM25's proof of Lemma 2 at boundary points needs ∇g ≠ 0);
- the gain from the Gaussian support theorem instead of NS16, which covers every level and excursion sets;
- a two-layer far field whose cost is o(L^d) for every β > d.

**Novelty (constructor):** new as far as its searches show; BMM22 needs ∫K > 0, BMM24 needs ∫q > 0, Hirsch–Lachièze-Rey need
∫q ≠ 0, and McAuley 2026 defers to them. The scheme is credited to BMM24, with McAuley–Muirhead 2025 (Proposition 5.1, the
Gaussian free field on ℤ^d) as its discrete prototype.

**Numerics (evidence only):** d = 2, q = Δe^{−|x|²/2} (∫q = 0): Var/area stays bounded away from 0 for R from 5 to 60, and a
plane-wave bump on a box of side 32 lowers the mean count by much more than 1.

**Checks launched (2026-12-21 about 04:24 PT):**
- hostile audit A (bc-f66ed789), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-2d359117), level 1, from `blind_statements_A.md` (claims P1–P3), writing
  `blind_reconstruction_A.md` and `code_blind_A/`.

## Hostile audit A (bc-f66ed789; final 2026-12-21 05:13 PT)
`audit_hostile_A.md` (md5 48b9c2ec…, 390 lines) and `code_audit_A/`, on `constructor_A.md` md5 851696da… (unchanged during the
audit). The auditor did not read `blind_reconstruction_A.md` or `code_blind_A/`; the sources (BMM20, BMM22, BMM24, BMM25, HLR24,
McAuley 2026, McAuley–Muirhead 2025) were kept in /tmp.

**Verdicts:** no fatal error.
- Theorem A (d ≥ 2, q ∈ C³, decay for |α| ≤ 3 with β > d, any ∫q; Var N_⋆ ≥ cR^d for every level, LS and ES, components contained
  in the open cube (−R, R)^d): **VALID WITH FIXES** (F1 only).
- Corollary B (σ² > 0 in BMM25 Theorem 3, decay for |α| ≤ 4): **VALID WITH FIXES** (F1, inherited), conditional on BMM25 Theorem 3
  as published; the box convention, the open-box count, Assumption 1 and K ∈ L¹ were checked against the source.
- Side claim (for ∫q > 0, BMM24's threshold 5d/2 becomes β > d): VALID as a comparison, with more precise wording (R3).
- The hardest attacks failed: Lemma 5.4 and Proposition 5.5 (BMM25's proof of Lemma 2 at boundary points needs ∇g ≠ 0, which fails
  at vertices under their convention; the constructor's strong non-degeneracy, proved a.s. in Corollary 6.3(b2), closes exactly that
  gap); Corollary 6.3(b5), Lemmas 5.1–5.3, terms (I)–(V) of Proposition 9.2; Lemma 8.1 and the parameter order (no circularity).

**Required fix** F1 (citation scope, §3 "Measurability"): BMM25 prove their Lemma 1 only through their Lemma 12, which needs C²;
replace the sentence by the C² version proved from BMM25 Lemma 12 (exact text in audit §2). **Optional** R1–R7: R1 the projection
P^⊥ onto span{φ_j : j ∈ J_R}^⊥; R2 rename the point count q in Lemma 5.4; R3 the side-claim wording (BMM24 prove σ > 0 for β > 9d;
5d/2 concerns their formula (e:sigma)); R4 credit BMM22's planar results for ∫q ≠ 0; R5 spell out the Fubini step in Proposition
9.2; R6 the open cube (−R, R)^d in the overview; R7 Corollary 6.3(a) also states that h_{s₀} is ℓ-regular on B.

**Novelty:** ∫q = 0: NEW AS FAR AS WE CAN TELL. ∫q ≠ 0: KNOWN for β > 9d (BMM24 Theorem 1.3); PARTIALLY KNOWN in d = 2 (BMM22
Corollaries 2.12 and 2.14: isotropic, positively correlated fields with spectral density positive at 0, only at levels where the
mean-count constant has non-zero derivative, which excludes the nodal level for LS); new otherwise (e.g. d ≥ 3 with d < β ≤ 9d,
all levels in d = 2, C³ kernels). HLR24 needs ∫q ≠ 0 and very fast decay; McAuley 2026 defers positivity to BMM22, BMM24, HLR24.
About 30 arXiv queries and 5 web searches; two wrong search-engine summaries were rejected after reading the sources. The second
half of claim P3 in `blind_statements_A.md` ("none in the range d < β ≤ 5d/2 even when ∫q > 0") is too strong in d = 2 because of
BMM22; the constructor's text does not make that claim, and the record will use the auditor's wording.

**Numerics (evidence only):** the core error of Lemma 9.1(a) depends on w, not on L; tangency densities match the exact Kac–Rice
values and decay like e^{−cM²}; for q₂ = ∂₁e^{−|x|²/2} (∫q₂ = 0) Var/(2R)² is stable and paired drops are 2–14 (at least 1 needed);
code_A reproduced exactly; Lemma 5.2(c) never violated on 1200 random boxes.

F1 and R1–R7 sent to the constructor (bc-a860b72b) for version 2 (05:14 PT). Coordinator verdict after blind reconstruction A
(bc-2d359117, running).

Constructor A version 2 (05:22 PT): `constructor_A.md` md5 0f985615…, 655 lines (bc-a860b72b, stamped 05:19 PT), applying F1 and
R1–R7 of hostile audit A and nothing else, per the constructor (43 insertions, 22 deletions against version 1, md5 851696da…,
commit b5c00055). Consequential edits, as reported: R1 also adds the audit's follow-up sentence (F = Y + Σ_{j∈J_R} ξ_jψ_j with Y
independent of (ξ_j)); R2 renames the count to r (n is already used for a sequence in the same proof) and changes "(q+1)-parameter
family" in §15 to "(r+1)"; R4 cites BMM20 inline by its arXiv number, with no bibliography entry. The STATUS line still says the
independent audit is pending. Confirmation requested from the hostile auditor (bc-f66ed789). Coordinator verdict after blind
reconstruction A (bc-2d359117, running).

## Blind reconstruction A (bc-2d359117; final 2026-12-21 05:24 PT)

`blind_reconstruction_A.md` md5 789a6b8e…, 669 lines; code (evidence only, 16 kB) in `code_blind_A/`. Level 1: hypotheses and
claimed conclusions of `blind_statements_A.md` only; no level-2 statements were requested or used.

**Independence.** Read in the repository: the brief, `targets/ROLES.md`, the N225 sheet, and `targets/kostlan-variance-lower/AUDIT.md`
and its blind reconstruction (allowed by the brief; used only as a template for the architecture, no step cited from them). Nothing
else in this folder was opened, nor `targets/plane-wave-level/`, the pass-candidate files, STATE.md, PROGRESS.md or any git
history. No git write command. Literature in /tmp only.

**Verdicts.**
- P1 (Theorem A): **VALID**, own complete proof for every d ≥ 2, every β > d, every ℓ, both counts, with no condition on ∫q:
  Var N_⋆(R) ≥ (c_T δ/(4L^d)) R^d for R ≥ 2L.
- P2 (Corollary B): **VALID**. BMM25 Assumption 1 (C³ paths, ∂^αK → 0 for |α| ≤ 2, spectral support containing an open set) and
  K ∈ L¹ checked for the C⁴ class; BMM25's box is [−R/2, R/2]^d and its count is the count of components in the open box, so
  σ² ≥ c·2^{−d} > 0.
- P3: clause (a), ∫q = 0: **NEW AS FAR AS WE CAN TELL**. Clause (b), "none for d < β ≤ 5d/2 even when ∫q > 0": **INCORRECT AS
  STATED in d = 2**: BMM22's fluctuation theorem, with the four-arm bound and C¹ densities of BMM20 and the arm decay of
  Muirhead–Vanneuville (arXiv:1806.11545, Theorem 1.3), gives Var ≥ cR² for D₄-symmetric planar q∗W with K ≥ 0, ∫q > 0 and β > 2,
  at levels where the derivative of the mean-count constant is non-zero; e.g. q = (1+|x|²)^{−β/2}, 2 < β ≤ 5. **NEW AS FAR AS WE CAN
  TELL** for d ≥ 3 (BMM24 needs β > 9d at theorem level; identifying their expression (3.34) with lim Var/R^d never goes below
  β > 3d), and in d = 2 at levels where that derivative vanishes (e.g. ℓ = 0 for LS) or for fields outside that class. This agrees
  with the hostile audit (§7 there). Clause (b) was the coordinator's overstatement in the brief; the constructor does not claim it.
- Missing lemmas: none.

**Route comparison.** Same overall scheme (a Hoeffding/Efron–Stein lower bound over independent local pieces of the noise), different
local mechanism:
- The blind uses an exact split F = F₁ + δ Σ_j ζ_j ψ_j with ψ_j = q∗e₀(· − Lj) for a fixed unit vector e₀ of L², and a two-sided
  covariance comparison (including Schur complements) that makes all constants uniform in δ and L.
- Main term: with probability ≥ cδ the background F₁ has a strongly concave local maximum near the site with value within δa₀ of ℓ
  (a Kac–Rice lower bound with marks). Resampling one coefficient moves that value across ℓ, which creates or destroys exactly one
  small component (ES) or level sphere (LS); the jump of ±1 is proved directly.
- Errors: other crossings O(δ²) by a two-point Kac–Rice bound; large contributions of the other coefficients O(δL^{−β/2}) +
  O(L^{−β}); δ small, then L large.
- The constructor instead destroys all components in a box with a large plane-wave bump and controls the cost by the tangency
  count. Neither route uses a level shift, and ∫q enters neither.
- Black boxes: BMM25 Lemma 4.1 (stratified isotopy) as stated; BMM25 Lemma 2.2 only for |k − k'| ≤ 1, where any constant bound would
  do. Self-assessed weak points: the Hessian genericity step needs ∇²F₁ to be γ-Hölder with γ > 2d/(2d+1), which holds for C³ kernels
  with decaying third derivatives; measurability is treated as standard.

**Numerics (evidence only).** q = Δ(e^{−|x|²/2}) (∫q = 0), 30 samples, boxes up to side 96: Var N/area is stable near 0.020 at
ℓ = 0.5 and near 0.015 at ℓ = 1 for both counts; at ℓ = 0 it is positive and still increasing (0.0065 for ES and 0.0089 for LS at
side 96).

## Coordinator verdict (2026-12-21 05:28 PT)

**VERIFIED** (Theorem A and Corollary B). Hostile audit A (Theorem A and Corollary B VALID WITH FIXES; the one required fix, F1, is
the scope of a citation in the measurability statement) and blind reconstruction A (P1 and P2 VALID, by an independent proof with a
different local mechanism) both passed. Version 2 of the constructor applies F1 and R1–R7; the auditor's confirmation of version 2
is pending and does not affect the record, which uses the statements and the auditor's novelty wording.

Recorded on the N225 sheet as items (3) (Theorem A) and (4) (Corollary B):
- Novelty: ∫q = 0 new as far as we can tell. For ∫q ≠ 0: known for β > 9d (BMM24, Theorem 1.3); partly known in d = 2 (BMM22, with
  the arm-decay inputs of BMM20 and Muirhead–Vanneuville, for symmetric positively correlated fields at levels where the derivative
  of the mean-count constant is non-zero, which excludes the nodal level for LS); new otherwise (d ≥ 3 with d < β ≤ 9d, the remaining
  planar levels, fields outside those classes, C³ kernels).
- Credit: the scheme (independent local pieces of the white noise, the Hoeffding projection, a large local perturbation) is BMM24's;
  McAuley–Muirhead's Proposition 5.1 is its discrete prototype; the stratified Morse lemmas are BMM25's. New as far as we can tell:
  the plane-wave bump, the tangency count and the box accounting inequality.
- Not recorded: the brief's clause P3(b), which is too strong in d = 2; the blind's remark that its excursion-set proof also works
  in d = 1 (claimed by neither).

Constructor A version 2 CONFIRMED by the hostile auditor (bc-f66ed789) at 05:32 PT ("Confirmation of version 2" in
`audit_hostile_A.md`, now md5 3c54d57c…, 431 lines): version 2 applies exactly F1 and R1–R7 and nothing else; all 15 changed spans
belong to a fix, and F1, R1, R3, R6 are the audit's text verbatim. The four reported consequential edits are acceptable: the R1
follow-up sentence is the audit's own; the rename to r is right, since n already indexes a sequence in the same proof; BMM20 is
arXiv:1905.09759, checked against its source; the R5 Fubini expansion is correct, adds no claim, and leaves (I)–(V) byte-identical.
Two unlisted edits are also acceptable: the version line, and a parenthetical in the proof of Corollary 6.3(a) that states what R7
says the proof already does. Rechecked against the BMM22 source: its level-set results need |ℓ| > 2/χ with χ ≥ 1, so the nodal
level is excluded, as recorded. Verdicts for version 2: Theorem A VALID; Corollary B VALID, conditional on BMM25 Theorem 3 as
published. Notational remark only (unchanged from version 1, no new version needed): Claim 3 of Lemma 5.4 writes (k, k') for the
integer pair of BMM25 Lemma 2 next to the function k. The verified record above is unchanged. Target closed.
