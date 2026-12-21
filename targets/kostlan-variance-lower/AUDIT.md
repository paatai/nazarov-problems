# AUDIT — kostlan-variance-lower (N094, lower bound for Kostlan's ensemble on 𝕊^m)

Curated by Paata Ivanisvili.

## Constructor A (2026-12-21 03:26 PT)
`constructor_A.md` (md5 9687cdbf…, 737 lines, final save 03:26 PT) and `code_A/`, by bc-3bdd1a35 (seventh pass, rank 1).
STATUS: PROVED.

**Claims** (m ≥ 2):
- Theorem 1: Var N(f_n) ≥ c_m n^{m/2} for n ≥ n_0(m); with the verified upper bound (sheet item (1)), Var N(f_n) ≍ n^{m/2}, and the
  same for nodal domains (= N + 1, Alexander duality).
- Theorem 2 (big-bump lemma): with a = 1/2 and Cov φ = I − a²|K_c⟩⟨K_c|, Ψ(t) = E N(φ + atK_c) ≤ E N(f_n) − 1 for t ∈ [t_1, t_1 + 1],
  n ≥ n_0(m), uniformly in the centre c.
- Theorem 3 (deterministic accounting inequality on closed manifolds, with or without a free involution) and Proposition 4 (a
  stand-alone first-moment big-bump criterion).
- §10 (not claimed): m = 1 sanity check, Bargmann–Fock box version (sketch; known from BMM24), failure for spherical harmonics.

**Route:**
- (i) Gershgorin decomposition: J ≍ n^{m/2} separated projective centres, Gram norm ≤ 2, f_n =_d g + ½ Σ_j ξ_j K_{c_j}.
- (ii) Hoeffding projection: Var N ≥ Σ_j Var Ψ(ξ_j), and Ψ ≤ E N − 1 on [t_1, t_1 + 1] gives Var Ψ(ξ) ≥ P(ξ ∈ [t_1, t_1 + 1]).
- (iii) Big-bump lemma: cut the bump off outside two antipodal caps of chart radius R' + 1 (R'² ≈ 2 log t), switch it back on along
  a path; three Kac–Rice terms of order R'^{m−1} (far-field discriminant crossings, critical points in the caps, boundary terms)
  against the gain ν ω_m R'^m (NS16 Theorem 1 and the verified Bargmann–Fock coupling of `targets/kostlan-lower-tail/`). The
  jump lemma is transplanted from the verified `targets/kostlan-variance/` (Lemma 3.5′).

**Novelty:** new as far as the constructor can tell; the core heuristic (a large local perturbation kills volume-many
components) is credited to BMM24's positivity proof, which needs ∫q > 0, stabilisation and third moments.

**Numerics (𝕊², n ≤ 1600; evidence only):** E[N | f_n(c) = y] − E N is negative and grows like log y (−10.0 ± 0.4 at cap radius
12, n = 900); the gain term rises towards the bulk count (ratio 0.42 → 0.80 as the cap radius goes 3 → 16).

**Checks launched (2026-12-21 03:34 PT):**
- hostile audit A (bc-bcece81a), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-e62fdc82), level 1, from `blind_statements_A.md` (claims L1–L3), writing
  `blind_reconstruction_A.md` and `code_blind_A/`.

## Hostile audit A (bc-bcece81a; final 2026-12-21 04:15 PT)
`audit_hostile_A.md` (md5 6eb1160b…, 325 lines) and `code_audit_A/`, on `constructor_A.md` md5 9687cdbf….
- **Theorem 1: VALID.** The chain Theorem 1 ⇐ Lemmas 3.1, 3.2, 4.1, 4.2 + Theorem 2 has no gap.
- **Theorem 2: VALID** (Theorem 3 is used only on 𝕊^m with ι(x) = −x, where Lemma 5.2 applies verbatim).
- **Theorem 3 and Proposition 4: VALID WITH FIX F2** (a citation repair in the general-(M, ι) clause).
- Items: §§3–4, Lemma 5.1, Corollary 6.3 and §9 VALID; §7 VALID WITH FIX F4 (ledger row only); §8 VALID WITH FIX F1 (restated
  hypothesis only).
- Fixes (minor, none affecting Theorem 1): F1 (KLT 9.2(c) is stated for C², not C¹); F2 (cite the non-symmetric clause of
  Lemma 5.2 in Theorem 3(a)); F3 (§1 Remarks: "would give … (sketch, not claimed)", the step (iii) failure is heuristic);
  F4 (ledger row L7.4: the hypothesis is T ≥ 1 and T ≥ e^{R²/2−1}R^{−(m+2)}).
- Recommendations: R1 (constants ineffective; quote none), R2 (an observation in §11 not reproduced), R3 (claim novelty for
  Theorem 1 and the big-bump lemma, not for the elementary decomposition).
- Novelty: NEW AS FAR AS WE CAN TELL; the mechanism (a large local perturbation removes a volume-proportional number of
  components at boundary-order cost) is that of Beliaev–McAuley–Muirhead's positivity proof (BMM24, Theorem 1.3), which already
  covers the Bargmann–Fock limit.
- Numerics (independent exact sampler on 𝕊², n = 400 and 900): no violation of the accounting inequality in 9000 checks;
  Ψ(t) ≤ E N − 1 at T = 10⁸ by 7.6–11.6 standard errors.
- Fixes F1–F4 and R1–R3 sent to the constructor (bc-3bdd1a35) for version 2 (about 04:16 PT); blind reconstruction A still running.

## Blind reconstruction A (bc-e62fdc82; level 1; final 2026-12-21 04:17 PT)
`blind_reconstruction_A.md` (md5 001fe9ca…, 486 lines) and `code_blind_A/`, from `blind_statements_A.md` (claims L1–L3). Reading
record: the brief, ROLES.md, the N094 and N096 sheets, `targets/kostlan-variance/` (AUDIT.md and constructor §§2–10), a keyword
search of `targets/kostlan-lower-tail/AUDIT.md`; no forbidden file opened.
- **L1 (Var N(f_n) ≥ c_m n^{m/2}, m ≥ 2): VALID, own proof by a different route.** About n^{m/2} sites separated in projective
  distance; an exact split X = X₁ + δ Σ ζ_j Y(p_j); Var N ≥ ½ Σ_i E[(E[N(X) − N(X^{(i)}) | X₁, ζ_i, ζ_i′])²] by Hoeffding
  projections conditional on the background X₁ (this defeats the symmetry f ↦ −f). With probability of order δ the background has a
  non-degenerate local minimum near p_i with value in a window of width about δ; moving ζ_i then crosses the regular discriminant
  once, at an index-0 point, and N jumps by exactly ±2 (one oval and its antipodal copy; verified [KV] Lemma 3.5′). Every other
  crossing costs O(δ²) (two-point Kac–Rice with a new two-point determinant bound uniform in n, Lemma C) or a factor e^{−cR²}.
  Constants depend only on m and are not effective.
- **L2 (nodal domains = N + 1): VALID** (Alexander duality with ℤ/2 coefficients).
- **L3 (novelty): split.** For the order n^{m/2} in every m ≥ 2, and for any power when m ≥ 3: NEW AS FAR AS WE CAN TELL. For
  m = 2, a small power n^σ is "known up to a routine adaptation": NS20's theorem does not apply as stated (the Kostlan kernel does
  not decay at antipodal points), but its §13 (spherical harmonics, antipodal pairs) should adapt to Kostlan, with blinking circles
  kept in antipodal pairs because Faber–Krahn is unavailable. This is the reconstructor's judgement from NS20's outline, not a
  written adaptation.
- Weakest points listed: Kac–Rice with marks and path-functional weights (theorem numbers of Azaïs–Wschebor cited from memory);
  non-effective constants; the index-0 jump read from the proof of [KV] Lemma 3.5′; a compressed genericity claim; the m = 2
  literature judgement.
- Numerics (evidence only): [KV] Lemma 6.1's closed form matches a direct covariance determinant (relative error 6·10⁻¹¹); the
  two-point determinant at projective distance ≥ r is bounded below uniformly in n; Monte Carlo on 𝕊²: Var N/n ≈ 0.37–0.40 for
  8 ≤ n ≤ 256.

## Coordinator verdict (2026-12-21 04:19 PT)
**VERIFIED: Theorem 1 (Var N(f_n) ≥ c_m n^{m/2} for n ≥ n₀(m), every m ≥ 2, ineffective constants) and the same for nodal
domains.** The hostile audit rates Theorem 1 VALID (its fixes F1–F4 touch a restated hypothesis, a clause of Theorem 3 that
Theorem 1 does not use, remarks and a ledger row; they are being applied in version 2), and the blind reconstruction proves L1
and L2 independently by a different route. With the verified upper bound (`targets/kostlan-variance/`), Var N(f_n) ≍ n^{m/2}
for Kostlan's ensemble on 𝕊^m, every m ≥ 2: the natural guess of the problem, up to constants.
- Also verified (hostile audit only, as part of the same proof): Theorem 2 (big-bump lemma); Theorem 3 and Proposition 4 with
  fix F2.
- Credit on the sheet: new for the order n^{m/2} (every m ≥ 2) and for any power when m ≥ 3. For m = 2, a weaker bound n^σ is
  probably within reach of NS20 §13 (our blind's assessment, not written out). The mechanism is that of Beliaev–McAuley–Muirhead's
  positivity proof (BMM24, Theorem 1.3), which covers the Euclidean Bargmann–Fock field; the blind's proof uses NS20's blinking
  circles. Constants are ineffective; none is quoted.
- Sheet N094 and `problems.yaml` updated; the disk stays half (the problem asks about all tame ensembles; spherical harmonics and
  the trigonometric lower bound remain open).

## Constructor A version 2, confirmed (2026-12-21 04:27 PT)
`constructor_A.md` version 2 (md5 e4199606…, 747 lines; bc-3bdd1a35, 04:18 PT) applies fixes F1–F4 and recommendations R1–R3 of
hostile audit A and nothing else. The hostile auditor (bc-bcece81a) confirmed this at 04:23 PT against version 1 (commit db759f1d,
md5 9687cdbf…): 8 hunks, no new mathematics; the audit's verdicts carry over unchanged ("Confirmation of version 2" in
`audit_hostile_A.md`, now md5 337f2eb4…, 347 lines). The verified record above is unchanged.
