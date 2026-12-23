Curated by Paata Ivanisvili

# AUDIT — target `highlevel-variance-order` (N225 Q2; thirteenth pass, rank 1)

Origin: `targets/THIRTEENTH_PASS_CANDIDATES.md`, rank 1. Question left open by item (9) of the N225 sheet: explicit levels in d ≥ 3,
α ≥ 2, and balls. Constructor launched 11:22 PT.

## Constructor A (bc-40c39bef; delivered 12:21 PT)
`constructor_A.md` md5 082918c0b3cdce946d808f28ed9f6fd0, 972 lines; code `code_A/index_densities_mc.py` with `code_A/output.txt`.

**STATUS: PROVED** (core (a)–(c), the optional (d) explicit threshold and (e) balls, and (c) extended to 0 < α < d).

**Theorem M** (F = q ∗ W on ℝ^d, d ≥ 2, q ∈ C³ with decay β > d/2 to order 3; p_k(u) the Kac–Rice density in the height u of critical
points with k negative Hessian eigenvalues):
- (a) ν_ES(ℓ) − ν_ES(ℓ+δ) ≥ ∫_ℓ^{ℓ+δ}(p_d − p_{d−1}), and ν_LS likewise with p_d − p_{d−1} − p_0; at finite R ≥ 1 the same with
  (2R)^d and a boundary error C(1+|ℓ|+δ)^{d−1}R^{d−1}δ, proportional to δ.
- (b) p_d(u) ≥ cu^dφ_σ(u) and Σ_{k<d}p_k(u) ≤ C(1+u)^de^{−cu²}φ_σ(u) for large u; so above some ℓ_0(q) both mean densities are
  strictly decreasing with a linear rate (D⁺ν_⋆ < 0), and D₋ν_LS > 0 below −ℓ_0.
- (c) if K(x) = |x|^{−α}L(|x|)(Θ(x/|x|)+o(1)) with 0 < α < d, then Var N_⋆(R;ℓ) ≥ c(ℓ)R^{2d−α}L(R) at these levels, with the matching
  upper bound under the extra hypotheses of item (9).
- (d) explicit crude threshold ℓ_*; (e) balls.

**Ledger (constructor):** Lemma 2.1 gluing; Lemma 2.2 reduction to a quadratic model and a bump; Lemma 2.3 local pieces; Lemma 2.4 signed
jump table; Lemmas 2.5–2.7 no ties and genericity; Prop 2.8 pathwise Morse inequalities; Lemmas 3.1–3.3 covariances, Kac–Rice with
heights and indices, boundary term; Lemma 4.1, Cor 4.2 high levels; Theorems 5.1–5.4, Lemma 5.5; Prop 6.1; Theorem 6.2 — all [proved];
conditional only on published theorems ([BMM25, Lemmas 2 and 12, Theorem 4, Corollary 2(1)], [AW09, Theorems 6.2 and 6.4]) and on
verified results of this repository (items (3), (8), (9)). Numerics on the threshold [numerical].

**Route:** Morse theory gives the sign of the jump of each count at each critical level; Kac–Rice with marks turns it into an inequality
between mean densities; the Hessian conditioned on the height u is −(u/σ²)Λ + Z, negative definite with overwhelming probability for
large u; the first-moment Cameron–Martin shift of item (9) then gives the variance. Comparing mean counts at finite R with an error
proportional to the shift removes the restriction α < 2 of item (9).

**Literature (constructor):** for d = 2, (a) follows from [BMM18, Theorem 1.9] and (b) for isotropic fields is [BMM18, Corollary 1.19]
with a better threshold; (c) for planar isotropic fields is (9) or [BMM22, Theorem 2.7] with that corollary. NEW AS FAR AS WE CAN TELL:
(a)–(c) for d ≥ 3, (c) for 2 ≤ α < d, balls. [BMM18, Remark 1.11] anticipates (a) in higher dimensions; [Gay22, Theorem 1.11] gives
the asymptotics of the nodal density at high levels, not its increments.

**Proposed sheet text (§9):** a new item after (9), changes to "Not covered" and "What remains", five bibitems.

**Launched 12:33 PT:** hostile audit A (bc-4220ce21, fresh auditor) → `audit_hostile_A.md`, `code_audit_A/`; blind reconstruction A, level 1
(bc-2a0bde17, fresh), brief `blind_statements_A.md` (claims P1–P7) → `blind_reconstruction_A.md`, `code_blind_A/`. Both due about 13:45 PT.

## Hostile audit A (bc-4220ce21; delivered 13:11 PT): VALID WITH FIXES
`audit_hostile_A.md` md5 6f29183767a7acae49de1cc7255cb2d1; `code_audit_A/`. Every lemma and theorem of §§2–6 re-derived, no gap: (a), (b), (c)
for all 0 < α < d, (d), (e). For 2 ≤ α < d every input taken from item (9) was re-proved for α < d. Fixes:
- F1 (credit): for the Gaussian free field on ℤ^d, d ≥ 3, McAuley–Muirhead [MM25, Lemma 4.2 with Theorem 1.4] already give the lattice analogue
  at all sufficiently high levels, including α = d − 2 ≥ 2.
- F2: the isotropic formula for ℓ_* needs k(0) = 1. F3: the display in "Proof in brief" must carry P_⋆ = p_d − p_{d−1} (− p_0), not the cruder
  difference. F4: for excursion sets only ℓ > ℓ_* is proved. F5: undefined references in the proposed sheet text.
- F6: one sentence in Prop 6.1, so that the conclusions of Theorem 6.2(ii)–(iii) (balls) also hold at the levels beyond ℓ_* (same proof).
F1–F5 are in `code_audit_A/n225_item10.patch`, which was applied; F6 is recorded here (the sheet states the ball bound at ℓ_*, which the added
sentence proves).

## Blind reconstruction A, level 1 (bc-2a0bde17; delivered 12:59 PT): VALID
`blind_reconstruction_A.md` md5 fffb30ee2d5bedeb3b4fb9560b4d6e06; `code_blind_A/` (evidence only). P1–P6 proved as stated; P7 (literature) valid
with corrections of attribution only, all in the sheet. One inequality (its Theorem A) for the change of the mean count when a
deterministic h > 0 is subtracted from F, with boundary error CR^{d−1} sup h, for cubes and balls; constant h gives (a), a Cameron–Martin h
gives (c). Slightly stronger: the error in (a) at finite R is CR^{d−1}δ uniformly in ℓ, and the lower bound in (c) holds at every single
level with p_d − p_{d−1} − 1{LS}p_0 > 0. The balls at ℓ_* are included in its proof (P6), which also covers F6.

## Verdict (coordinator, 2026-12-21 13:34 PT): VERIFIED
Both checks passed on the constructor's file (md5 082918c0…). Recorded as item (10) of the N225 sheet with the audit's patch, one bullet on the
route of the blind reconstruction, and the hypotheses of the planar alternative through [BMM22, Theorem 2.7]. N225 stays half: the variance at
the remaining levels, in particular at the nodal level, and Question 5 are open.
