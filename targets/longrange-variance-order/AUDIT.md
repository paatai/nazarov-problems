Curated by Paata Ivanisvili

# Audit record — target `longrange-variance-order` (N225, eleventh pass, rank 3)

## Constructor A (bc-c6f7df72; eleventh pass, rank 3; final 2026-12-21 10:07 PT)
`constructor_A.md` (md5 9e79732f…, 1051 lines). No numerics; no `code_A/`.
STATUS: PROVED (constructor's claim) for Theorem S (a)–(d) in every dimension d ≥ 2.

**Setting:** F = q∗W on ℝ^d, d ≥ 2, under (H′): q ∈ C³, |∂^αq| ≤ A(1+|x|)^{−β} (|α| ≤ 3), β > d/2, so the covariance K = q∗q̃
need not be integrable. N_⋆(R, ℓ), ⋆ ∈ {LS, ES}: components of {F = ℓ} or {F ≥ ℓ} contained in the open box Λ(R)°.

**Claims:**
- C1–C3: the Cameron–Martin space of F and a Hammersley–Chapman–Robbins form of the Cameron–Martin bound,
  |EΦ(F + q∗φ) − EΦ(F)| ≤ √Var Φ(F)·√(e^{‖φ‖²} − 1), for Borel Φ ≥ 0 on C²(Ū).
- C4: a first-moment path sensitivity bound E|N_⋆(Λ; F + u_1) − N_⋆(Λ; F + u_0)| ≤ C(1+|ℓ|+M)^d(R+2)^d sup_Λ|u_1 − u_0| for C³
  perturbations (C²-norms ≤ M), using the published Morse lemmas of BMM25 through the verified `whitenoise-variance-lower`.
- C5–C9: ν_⋆ = lim = sup of R^{−d}E N_⋆, finite, locally Lipschitz, positive at every level (verified `whitenoise-longrange`
  Lemma 8.1′), Gaussian decay in ℓ, and the uniform sandwich R^dν_⋆ − C(1+|ℓ|)^{d−1}R^{d−1} ≤ E N_⋆ ≤ R^dν_⋆.
- C10, Theorem S(a): under a corrected low-frequency hypothesis (LF) — (LF1) σ_T² ≥ c_0T^{−α}L(T), (LF2) λ_* ≤ |m_T(0)| ≤ λ^*,
  (LF3) flatness of m_T = K∗ψ_T/σ_T² on |x|_∞ ≤ T/κ — Var N_⋆(R, ℓ) ≥ cR^{2d−α}L(R), α ∈ (0, 2), at every level where a one-sided
  Dini derivative of ν_⋆ is sign-definite (DC). Route: shift the level by an almost constant Cameron–Martin vector; first moments
  only (no second moments of critical points, no Chatterjee lemma). α < 2 enters only through R^{d−1} = o(R^dσ_{κR}).
- C11–C12, Theorem S(b): (DC) levels form sets of positive measure in every half-line (Dini–Zygmund lemma, proof given).
- C13–C14: regular variation (RV) implies (LF), anisotropic kernels included; the example q = (1+|x|²)^{−β/2}, d/2 < β < d/2 + 1,
  satisfies everything with α = 2β − d, L ≡ 1.
- C15, Theorem S(c): the matching upper bound Var N_⋆ ≤ CR^{2d−α}L(R) under (RV), q ∈ C⁴ and an open set in the spectral support
  (BMM25 Corollary 2(1) for radial K; Theorem 4 + Karamata otherwise). Hence Var ≍ R^{2d−α}L(R) at (DC) levels; ≍ R^{3d−2β} for
  the example.
- C16: d = 2 essentially BMM22 Theorem 2.7(2). C17 [failed]: the planner's literal (LF) is false for the example (d = 3, β = 2),
  hence the corrected (LF). C18 [failed]: α ≥ 2 by this method.
- C19, literature: d = 2 KNOWN (essentially); d ≥ 3 NEW AS FAR AS WE CAN TELL, but expected (BMM22 §2.3 say their method should
  work in higher dimensions; two 2026 papers of McAuley state the d-dimensional two-sided bound citing only the planar BMM22).

**Not reached:** α ≥ 2; levels where (DC) fails (presumably the nodal level of N_LS); explicit levels in d ≥ 3; balls.

**Other notes:** sensitivity bound stated for C³ rather than C¹ perturbations (deviation from the brief; all perturbations used
are constants or C^∞). Side note: the BMM25 restatement of the planar lower bound as "R^{2−β}L(R)" is a typo for R^{4−β}.
The proposed sheet text is §12 (N225 item (N)); the attack list is §11.

**Launched 10:10 PT:**
- hostile audit A: bc-a78b3958;
- blind reconstruction A (level 1, brief `blind_statements_A.md`, claims P1–P7): bc-51036594.

## Hostile audit A (bc-a78b3958; final 2026-12-21 10:35 PT)
`audit_hostile_A.md` (md5 9b859739…, 514 lines) and `code_audit_A/` (`lf_numerics.py`, md5 d2b07273…, 129 lines;
`lf_numerics_output.txt`, md5 5884b896…, 64 lines). Audited `constructor_A.md` md5 9e79732f… (unchanged from 10:10 to 10:35 PT).

**Verdict: VALID WITH FIXES (F1–F3).** C1–C18 check; no gap in the mathematics.
- Theorem S(a) holds for all R ≥ R_0, not only along a sequence: each of the four Dini forms gives |Δν_⋆| ≥ ch for all small h
  of one sign. α < 2 enters only through Tσ_T → ∞ (C²-control of the shift; R^{d−1} = o(R^dσ_{κR})). The order of choices is not
  circular. No import needs integrability of q or K beyond (H′).
- Imports checked in the arXiv v2 sources: BMM25 Assumption 1, Lemmas 2 and 12, Theorem 4, Corollary 2(1); BMM22 Assumptions 2.1
  and 2.5, Theorem 2.7, Remark 2.10.
- F1 (credit): McAuley–Muirhead [MM25] (arXiv:2501.14707v2) is missing. Its Theorem 1.4 gives Var N_R(ℓ) ∼ β_{d,1}μ′(ℓ)²R^{d+2}
  = R^{2d−α} (α = d − 2) for the lattice Gaussian free field in every d ≥ 3 at levels with μ′ ≠ 0 (including α ≥ 2), Theorem 1.10
  the lower bound for a class of lattice fields, and its §1.3 says BMM22's lower bound "translated to the setting of the GFF" gives
  R^{d+2}. Replacement texts for C19, §10, summary item 8, §12 and §13 are in the audit.
- F2: Prop 7.2(i) "for every k ≥ 1" is false (Corollary LR needs 2k > d − β); should read "every integer k with 2k > d − β".
  Nothing depends on it.
- F3 (sheet text): normalise ν_⋆ := lim (2R)^{−d}E N_⋆(R) for the sheet's cube (−R, R)^d, with the matching sandwich; drop "at
  generic levels" (part (b) gives positive-measure sets in every half-line).
- Optional remarks R1–R8 (choice of κ_i at event times; D := max(1, 2ρ_ψ); "at most of order 1/κ"; BMM22 also allows
  non-isotropic fields; reference data for McA26b, Ham50, CR51; how routine d ≥ 3 is; (S) a genuine extra hypothesis of (c); the
  BMM25 typo R^{2−β} for R^{4−β} confirmed).
- Literature: lattice fields KNOWN ([MM25] Theorems 1.4, 1.6, 1.10, exact asymptotics); stationary Gaussian fields on ℝ^d, d ≥ 3:
  NEW AS FAR AS WE CAN TELL (arXiv topic and author queries, citers of BMM22 (15) and BMM25 (5) in two citation indexes, web
  search, the Beliaev survey, McAuley's thesis), but expected and stated as known by specialists (BMM22 §2.3, McA26 §1.1, McA26b
  §1, MM25 §1.3, all citing only the planar BMM22). Suggested label: "new as far as we can tell for fields on ℝ^d, d ≥ 3; expected;
  the lattice analogue is [MM25]". The first-moment route (Hammersley–Chapman–Robbins plus path sensitivity) differs from
  BMM22's planar second-moment route.
- Numerics (evidence only): d = 3, β = 2: Tσ_T² → I and m_T(0) from 1.00002 to 1.3936 (limit U(0)/I = 1.3943), confirming
  Remark 1.3; β = 1.8: r^{0.6}K(r) ↑ 35.23; negative controls: Gaussian kernel (σ_T² ~ T^{−3}, (LF1) fails) and β = 2.6 (Tσ_T
  bounded).
- LaTeX the auditor would accept (item (N), proof in brief, credit, a "Previous results" clause on MM25, the "What remains"
  replacement, audit-record line, bibitems BMM22, MM25 v2, Ham50, CR51, BGT87): section "LaTeX I would accept".

## Blind reconstruction A (bc-51036594; level 1; final 2026-12-21 10:40 PT)
`blind_reconstruction_A.md` (md5 22a46af1…, 513 lines) and `code_blind_A/` (`p6_covariance_check.py`, md5 2e2f9336…, 48 lines, with
its output `.out`, md5 596aeb32…; evidence only). Brief `blind_statements_A.md` (claims P1–P7); third-party sources in /tmp only; no
forbidden file opened; no git commands.

**Verdicts (own proofs):**
- P1 VALID: superadditivity (limit = sup, upper bound); every component contains a tangency point (F = ℓ, ∇F ∥ e₁), whose Kac–Rice
  count gives finiteness, decay in ℓ and ℓ-uniform constants; positivity from density of the Cameron–Martin space in C(ball),
  Anderson's inequality and a bump; local Lipschitz continuity from a path-jump lemma and a Kac–Rice crossing count; the R^{d−1}
  defect by a face recursion with C independent of ℓ (stronger than claimed).
- P2 VALID: regression F = F⊥ + Z m_T with Z = ∫Fψ_T; the Cameron–Martin identity for E[N·Y_t]; the shift split into a constant
  of order σ_T and an error of sup-norm ≤ |a|η (LF3), the error costing O(|a|ηR^d); (DC) and P1 give the constant shift's effect
  ≥ c|a|R^d; Cauchy–Schwarz. α < 2 is used so that R^dσ_T ≫ R^{d−1}.
- P3 VALID (ν locally Lipschitz, positive, tends to 0, so ∫ν′ < 0 on intervals); P4 VALID (scaling, uniform convergence theorem,
  Potter bounds); P5 VALID through BMM25 v2 Theorem 4 (Assumption 1 checked) with Karamata — BMM25 Corollary 2(1) does not apply as
  stated when Θ is not constant; P6 VALID (monotone convergence; q̂ > 0 by Gamma subordination; numerics in d = 3).
- P7: the d = 2 comparison VALID with precisions (BMM22 Theorem 2.7 is the planar P2 under spectral hypotheses; its Dini condition
  is (DC); the upper bound comes from BMM25, whose §1 misprints BMM22's bound as R^{2−β}L(R)). The novelty sentence is VALID for
  fields on ℝ^d as far as its searches tell, INVALID as worded "for any field": McAuley–Muirhead arXiv:2501.14707 (Theorem 1.4,
  already in v1 of January 2025) prove Var ∼ βμ′(ℓ)²R^{d+2} = R^{2d−α} for the lattice GFF in every d ≥ 3, and Theorem 1.10 a lower
  bound for lattice fields with an i.i.d. component. It also notes that the N225 sheet's sentence on [MM25] in the credit for (8)
  ("through an independent i.i.d. component") undersells this.

## Coordinator verdict (2026-12-21 10:43 PT): VERIFIED
- Theorem S (a)–(c) and the example passed both checks: the audit (C1–C18, no gap; (a) for all R ≥ R_0) and the blind (P1–P6 by
  its own routes). The novelty claim passed in the form both checks give independently: new as far as we can tell for fields on
  ℝ^d, d ≥ 3, expected and stated as known by specialists; the lattice analogue is McAuley–Muirhead's; in the plane, essentially
  BMM22 Theorem 2.7.
- F2 (Prop 7.2(i): "every integer k with 2k > d − β", not "every k ≥ 1") is recorded here as a correction to `constructor_A.md`;
  nothing depends on it, and it does not reach the sheet.
- Sheet N225: the audit's LaTeX (with F1 and F3 applied) recorded as item (9), with the "Previous results" clause on [MM25], the
  "What remains" replacement, the audit-record line and the bibitems (BMM22 with DOI and arXiv, MM25 v2, Ham50, CR51, BGT87).
  Coordinator changes: one sentence on the blind reconstruction after the proof in brief; in "What remains", the exact order is
  attributed to "the additional hypotheses of (9)" and the α ≥ 2 upper bound to "the upper bounds of [BMM25]" (the blind's P5 remark:
  Corollary 2(1) needs a radial kernel); the [MM25] sentence in the credit for (8) rewritten to state Theorems 1.4 and 1.10 (the
  blind's remark); one header sentence. PDF 13 pages, no unresolved references. N225 stays half.

TARGET CLOSED.
