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

## Blind reconstruction A (bc-1f34826a; level 1; final 2026-12-21 08:51 PT)
`blind_reconstruction_A.md` (md5 43e4e1a9…, 853 lines) and `code_blind_A/`. Reading record (§0): the brief, ROLES.md, the N225 sheet,
the short-range folder `targets/whitenoise-variance-lower/` (allowed by the brief) and the literature; nothing else in this folder, no
STATE/PROGRESS, no git. To separate its own search-result files from other agents' in a shared tool folder it looked at their first
~120 characters only.

**Verdicts:** W1, W2, W3(a)–(c), W4 and W5 VALID, each with a complete proof of its own; W6, first bullet (d ≥ 3) VALID as far as a
search can tell; W6, second bullet INVALID as literally worded, VALID once restricted to non-integrable covariance.
- Route for W1 (Theorem A): the condition (D) is weakened to (D₀): some real polynomial P ≢ 0 with P(∂)q a function decaying like
  (1 + |x|)^{−β′}, β′ > d. The white noise is split with bumps e_j = κ₀P(∂)e₀₀(· − Lj) (e₀₀ a fixed compactly supported bump), so each
  response ψ_j = κ₀(P(∂)q)*e₀₀(· − Lj) decays like |x|^{−β′} although q is not integrable; ψ_j ≢ 0 because q̂ ≠ 0 on a set of positive
  measure and P(iξ)ê₀₀ vanishes only on a null set. Non-degeneracy of jets is proved for every q ∈ L², q ≢ 0 (positive measure plus
  analyticity; Riemann–Lebesgue). The rest follows the verified short-range blind reconstruction, with the box lemmas of BMM25 replaced
  by its own flow-isotopy, local-change and path-jump lemmas (count change ≤ 1 at boundary crossings, ≤ 4 at interior crossings,
  exactly +1 at the designated maximum).
- W4 (ball): the tangential flow near the sphere, local connectivity in a small cylinder at boundary crossings, genericity and Kac–Rice
  in graph charts uniform in R ≥ 1, and a uniform bound for surface integrals over the sphere; no BMM25 lemma is used.
- W3(b): the upper bound is BMM25 Corollary 2, with its hypotheses checked; the symbol estimates for K̂ are done by hand.
- §11 lists where the short-range proofs used integrability of q and what replaces each use. The mechanism differs from the
  constructor's: resampling one small bump (an isolated concave maximum pushed across the level, then Bessel's inequality), not a
  box-sized plane-wave window with the support theorem.
- W6, second bullet: the Bargmann–Fock field belongs to the class of W1 and BMM22 Corollary 2.12 verifies the conditions of its
  Theorem 2.7 for it (at order R², the order of W1). Restricted to non-integrable covariance the bullet holds as far as the blind could
  tell, with its three sub-items (ℓ = 0, Cauchy fields, non-isotropic kernels). The blind did not find the route through BMM18
  Corollary 1.19 that the hostile audit found (F1); the two findings are consistent once both restrictions are made.
- Numerics (evidence only): for d = 2 and q = ⟨x⟩^{−β}, β = 1.25, 1.75 and the control β = 3, Var N/R² stays bounded below in all 18
  series, including the level-set count at ℓ = 0.
- Weakest points (its own list): its topological lemmas have not been checked by anyone else; dropping q̂(ω) ≠ 0 rests on two short
  identities, so the stronger form (D₀) is not part of what is recorded.

## Coordinator verdict (2026-12-21 09:02 PT)
**VERIFIED: Theorem LR (sheet item (8)), with Corollary LR, Examples 1–3 (Cauchy: cR^d ≤ Var ≤ CR^{2d−a}), Theorem LR_P (the stretch,
any P(∂) with P(iω) ≠ 0) and Theorem Ball (the open ball, for this class and for that of item (3)).** The hostile audit found the
mathematics valid; the blind reconstruction proved W1–W5 independently, by a different bump and its own topological lemmas.
- Recorded as N225 sheet item (8), placed after the block (5)–(7), from the audit's §10 text (fixes F1–F5 included) with these changes:
  - "In the plane, for kernels whose covariance is not integrable, (8) is new as far as we can tell at the other levels …" and the
    example "q = cos(η·x)(1 + |x|²)^{−β/2} with 1 < β ≤ 2" (the blind's W6 correction: the Bargmann–Fock field is in the class and is
    covered by BMM22 Corollary 2.12);
  - "for β > d, (8) is contained in (3)";
  - a sentence on the blind's independent route;
  - the third bullet of "What remains" replaced by the audit's text; the audit-record line extended to item (8); BMM18 and McA26 added;
  - the header sentence (R6), and one sentence in "Previous results" (long-range bullet) on the planar bound BMM22 + BMM18 at
    |ℓ| > √2/χ.
- Not recorded: Example 5 (conditional), and the blind's stronger form (D₀) (dropping q̂(ω) ≠ 0), which no hostile audit has checked.
- The constructor's file is not revised: the fixes F1–F5 concern the sheet text and the novelty statements, all applied in the recorded
  text; R1–R8 are optional (R5's standard upper bound for K is used only in a descriptive "decays like").
- TARGET CLOSED.
