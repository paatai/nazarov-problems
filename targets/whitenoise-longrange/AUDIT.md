Curated by Paata Ivanisvili

# Audit record — target `whitenoise-longrange` (N225, Q2: volume-order variance for long-range white-noise fields)

## Constructor A (bc-2cdbde13; ninth pass, rank 1; final 2026-12-21 07:36 PT)
`constructor_A.md` (md5 8a5aef2d…, 954 lines; no code). STATUS: PROVED. Base: the verified [WN] =
`targets/whitenoise-variance-lower/constructor_A.md`, version 2 (N225 items (3)–(4)).

**Setting:** F = q*W on ℝ^d, d ≥ 2, with (H′): q ∈ C³ real, q ≢ 0, |∂^α q(x)| ≤ A(1 + |x|)^{−β} for |α| ≤ 3 and some β > d/2. So the
covariance need not be integrable when β ≤ d. (D): for some ω ≠ 0 and k ≥ 1, q̃ := (ω·∇)^{2k}q is C³ with decay (1 + |x|)^{−β′}, β′ > d,
and q̂(ω) := (−1)^k|ω|^{−4k} q̃^(ω) ≠ 0.

**Claims:**
- Theorem LR: (H′) + (D) ⇒ Var N_⋆(Λ_R; F) ≥ cR^d for R ≥ R_0, every level ℓ, ⋆ ∈ {LS, ES}. The proof is [WN] with derivative bumps
  (ω·∇)^{2k}[ϑ cos(ω·(x − c))], whose response q̃*(…) decays like q̃ although q ∉ L¹. Every other use of q ∈ L¹ or β > d in [WN] (items
  A1–A22 of §4) is replaced or shown to need only q ∈ L². One hidden use was found: term (V) of [WN, Prop. 9.2] needs β > d − 1 with q
  itself, which fails for d ≥ 3 and β ∈ (d/2, d − 1]; it is repaired with q̃.
- Lemma 8.1′: the gain lemma with q ∈ L² only (density of the Cameron–Martin space via real-analyticity).
- Corollary LR: symbol-type decay |∂^α q| ≤ A(1 + |x|)^{−β−|α|} (|α| ≤ 2k + 3, 2k > d − β) gives (D) on a non-empty open set of ω.
- Examples: q = ⟨x⟩^{−β}, d/2 < β ≤ d; Cauchy covariances K = ⟨x⟩^{−a}, 0 < a < d, with cR^d ≤ Var ≤ CR^{2d−a} (upper bound from
  BMM25 Corollary 2(1)); oscillating kernels cos(η·x)⟨x⟩^{−β} with ω ⊥ η.
- Ball version (§8): Var N_⋆(D_R) ≥ cR^d for components in the open ball B(R), as in Q2, for [WN]'s class and for Theorem LR's class. New
  arguments replace the two stratified Morse lemmas of BMM25 (a flow tangent to the spheres; a one-point jump count at sphere and interior
  points).
- Stretch (§9): Theorem LR_P with any real P(∂), P(iω) ≠ 0 (ω = 0 allowed), covering q = ⟨x⟩^{−β}Σ cos(η_m·x) when no directional
  derivative works (Example 4). Example 5 is conditional and only a remark.

**Other notes:**
- Literature, by the constructor: d ≥ 3 NEW AS FAR AS WE CAN TELL. d = 2: KNOWN with a better rate (BMM22, Theorem 2.7) wherever BMM22's
  hypotheses and its Dini level condition are verified, but no long-range field of this class was found for which they are; new for the
  level-set count at ℓ = 0, Cauchy fields and non-isotropic kernels. All six arXiv API queries failed, so the search must be redone.
- The proposed sheet text is §11 ("item (N)"; it would be N225 item (8)), with a replacement for the third bullet of "What remains". The
  constructor's attack list is §10.

**Checks launched 07:40 PT:**
- hostile audit A (bc-c93f023c), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-1f34826a), level 1, from `blind_statements_A.md` (claims W1–W6).

## Hostile audit A (bc-c93f023c; final 2026-12-21 08:30 PT)
`audit_hostile_A.md` (md5 b0126d4a…, 506 lines) and `code_audit_A/checks.py` (numerical sanity checks with negative controls).
**VALID WITH FIXES.** Mathematics valid: every [proved] claim checked line by line (Lemma 3.1, the list A1–A22 of the base proof's uses of
integrability and decay, including the hidden use A14 and its repair, Proposition 5.1, Theorem LR, Corollary LR, Examples 1–4, Theorem
LR_P, Theorem Ball); the auditor's own list of those uses matches A1–A22. Example 5 is correctly conditional and not in the sheet text.
- F1 (d = 2 novelty): a second published route exists. The proof of Beliaev–McAuley–Muirhead's Corollary 1.19 (PTRF 2020,
  arXiv:1807.10209) gives the Dini level condition of BMM22 for every isotropic planar field at ℓ > √2/χ (excursion sets) and |ℓ| > √2/χ
  (level sets); with BMM22 Theorem 2.7(2) this gives Var ≥ cR²g(1/R) there, a better rate. So the planar Cauchy fields are not new at
  every level: new only at the other levels, and for non-isotropic kernels or kernels with spectral density bounded near 0.
- F2 (d ≥ 3 wording): "no lower bound of any polynomial order" must become "no proof of a lower bound" for stationary Gaussian fields on
  ℝ^d, and must address a survey sentence of McAuley 2026 (§1.1) that states the two-sided bound R^{2d−α} in general dimension while
  citing only the planar BMM22. d ≥ 3: NEW AS FAR AS WE CAN TELL, confirmed (37 arXiv API queries, citation lists).
- F3 (citation precision, record only): BMM22 Corollary 2.14 is stated with 2/χ; √2/χ is in the paragraph before its Assumption 2.13.
- F4 (sheet mechanics): the item is N225 (8), placed after the block of items (5)–(7); the audit-record line only if the blind passes;
  bibliography entries BMM18 and McA26.
- F5 ("What remains"): name the planar levels where R^{4−α} is known, consistently with F1.
- Optional remarks R1–R8 (support wording in Lemma 3.1; boundedness of q used in Remark (1); the upper bound K ≍ |x|^{d−2β} in Example 1
  is standard but not proved in the file; header and "Previous results" sentences; a cross-reference to N094 item (4)).
- The LaTeX the auditor would accept for the N225 sheet is its §10.

**Open:** blind reconstruction A (bc-1f34826a).
