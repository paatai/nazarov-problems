# AUDIT — target mps-inequality (P007-Q1)

Claims (constructor_A.md; question still open): (P1) C_N(1) > 0, C(Δ) non-decreasing, C(1) = lim_{Δ↓1} C(Δ); (P2) C(Δ) ≤ 2/π² on [1,2) and
L_N(Δ) ≤ (2/π²) log N + O(log log N); (P3) Nazarov's diagonal-dominance step cannot work at Δ = 1; (P4) the inequality for lattices,
(1+η)-separated sets and small perturbations.

## Hostile audit (+ literature)
- Agent: fresh subagent; file `audit_hostile.md`.
- (P1) **VALID**; (a) KNOWN in a stronger form (Ingham 1950, L¹ inequality at critical length: C_N(1) ≥ 1/(2H_N)); (b), (c) elementary/folklore.
- (P2) **VALID WITH FIXES**: all bounds check numerically for N = 8 … 2²⁰; calling 2/π² 'half of 4/π²' is misleading (4/π² is only the Dirichlet
  kernel's ratio; Hardy's inequality gives C_Z ≤ 1/π). NEW AS FAR AS WE CAN TELL (elementary). Auditor's improvement (not yet verified): the same
  dilation lemma applied to Hardy's extremal functions gives C(Δ) ≤ 1/(2π) on [1,2).
- (P3) **VALID** for the absolute-value condition with bounded windows. NEW AS FAR AS WE CAN TELL.
- (P4) **VALID**; KNOWN/folklore.
- NOTE.md wrongly calls uniform minimality open: Ingham (1950) proves ∫_I|f| ≥ ½ max_j|a_j|.

## Blind reconstruction (level 1)
- Agent: fresh subagent; file `blind_reconstruction.md` (Phase 1 before reading the target files).
- (P1) **VALID** (explicit C_N(1) ≥ 2/(πN H_N) instead of compactness; monotonicity by inclusion; C(1) = lim_{Δ↓1} C(Δ) by dilation).
- (P2) **VALID** (same construction: an arithmetic progression with step 2 − 2/log N gives (2/π²) log N + O(log log N); numerics to N = 10⁶).
- (P3) **VALID** once made precise: at Δ = 1 Nazarov's diagonal-dominance lemma fails on two long integer blocks with a non-integer relative
  shift, for every fixed window and every window family with bounded sup-norm (the blind's proof of the endpoint lemma differs and also covers
  measures and unbounded windows; constructor A's fixed-window two-block statement needs bounded windows).
- (P4) not assessed.

## Conclusion, 2026-12-06 06:32 PT
(P1) (credit Ingham for the stronger form of (a)), (P2) (with the wording fix), (P3) (bounded windows): hostile + blind VALID ⇒ **verified (passed
hostile audit and blind reconstruction)**. (P4) hostile VALID, folklore (not claimed). The improvement C(Δ) ≤ 1/(2π) on [1,2) awaits its own
checks. Nazarov's question (C(1) > 0?) remains open.

## Improvement C(Δ) ≤ 1/(2π) on [1,2) and C_Z ≤ 1/π (proposed by the hostile auditor, audit_hostile.md §2.3–2.4)
- Check: fresh subagent, file `check_hardy_bound.md`: Phase 1 blind (independent proofs, before reading audit_hostile.md), Phase 2 hostile
  check of the auditor's derivation. (Blind and hostile roles combined for this small elementary claim; with the auditor's own derivation this
  gives two independent derivations plus a line-by-line check.)
- (H1) C_Z ≤ 1/π **VALID** (squares of truncated Σ(k+1)^{−1/2}z^k give ρ ≤ (1 + log N)/(π log(N+1) − 8); the audit's §2.3 reproduces).
- (H2) C(Δ) ≤ 1/(2π) for Δ ∈ [1,2) **VALID** (dilating by g = 2 − 2ε halves the constant because the mass concentrates at 0); the audit's §2.4
  is correct after one minor fix (a tail bound uniform in r) and leaves some numerical parameters unstated. Convergence is slow (like 1/log N).
- Conclusion (2026-12-06 06:53 PT): (H1), (H2) **verified** in the sense above; they supersede the bound 2/π² of (P2) for Δ ∈ [1,2).

## Second pass (constructor B, finished 2026-12-09 01:44 PT; `constructor_B.md`, md5 28cf2adb36c07c40fee668156ff006f9, commit 2caa31ed)
Target: Nazarov's question C(1) > 0 for natural sub-classes, starting with two-block sets (the paper's Question 7.1). Claims: Lemma R (contour
identity) and Corollary R′; Lemma 2.1 (Ingham absorption); Lemmas 2.2, 2.4–2.6; Theorem B (a bottom lattice run is protected against arbitrary
1-separated frequencies above, C_B = 251.6); Theorem C (a top lattice run, C_C = 61.9); **Theorem A** (two-block sets Λ = Λ₁ ∪ Λ₂, Λ₁ < Λ₂,
Λ₁ ⊂ α + ℤ, Λ₂ ⊂ β + ℤ: ∫_I|f| ≥ W(a)/313.5, uniformly in the shifts, block sizes and sparsity — answers the paper's Question 7.1);
**Theorem D** (any lattice run Γ ⊂ Λ: Σ_{λ∈Γ}|a_λ|/R(λ) ≤ 260.1 ∫_I|f|, whatever the other frequencies); **Corollary E** (a union of k maximal
lattice runs has ρ ≥ 1/(260.1k); near-extremals with ρ need ≥ 1/(260.1ρ) − 1 non-integer gaps). Open: uniformity in k (dyadic twists first).
- Hostile audit B (bc-b07c97b1…, `audit_hostile_B.md`, md5 f71f26e637a71a5d95d54c3eb1f40fb1), finished 02:12 PT: no fatal or serious error.
  Lemmas R/R′, 2.1, 2.2, 2.4–2.6 VALID (the three steps the constructor flagged hold; Ingham's inequality at length exactly 1 is published, with
  constant ½); Theorem B VALID; Theorem C VALID WITH FIXES (C_C = 61.94); Theorem A VALID; Theorem D and Corollary E VALID; numerics reproduce
  (random phases only; alternating phases leak about 25 times more, still within the proved bounds); minor fixes (Ingham is the paper's (1.2),
  F1 mislabelled "proved", wording). New as far as we can tell; C(1) > 0 remains open.
- Blind reconstruction B, level 2 (bc-01142236…, `blind_reconstruction_B.md`, md5 da90a16de98d7050a48cf112585b6e49), finished 02:34 PT, from
  `blind_statements_B.md`: R1 (two-block sets) proved with c = 1/1008 by a direct two-block argument; R2 (protected run) proved with C = 958 (an
  MPS dual times a factor killing the endpoint t = ½ at scale 1/N; right-side leakage explicit by one-sided spectrum, left side by a Bessel
  bound); R3 (k runs) ρ ≥ 1/(958k). Cites only Ingham's 1950 bound max|a_λ| ≤ 2∫_I|f|. None false.

## Coordinator's verdict, second pass (02:36 PT)
**VERIFIED (hostile audit + blind reconstruction):** **Theorem A** — for every 1-separated set made of two blocks, each contained in one coset of
ℤ (Λ₁ < Λ₂, Λ₁ ⊂ α + ℤ, Λ₂ ⊂ β + ℤ), Nazarov's L¹ inequality holds at the critical length with an absolute constant: ∫_I|f| ≥ c·Σ_j|a_j|/j with
c = 1/313.5 (independently c = 1/1008), uniformly in the shifts, block sizes and sparsity — this answers the paper's Question 7.1; **Theorem D** —
every lattice run is protected: Σ_{λ∈Γ}|a_λ|/R(λ) ≤ C ∫_I|f| (C = 260.1; independently 958); **Corollary E** — a union of k lattice runs has
ρ ≥ 1/(Ck), so any family with ρ → 0 (a negative answer to Nazarov's question) needs unboundedly many non-integer gaps. Apply the hostile's
fixes. NEW AS FAR AS WE CAN TELL. **N138 stays PARTIAL (stronger):** whether C(1) > 0 remains open. Paper: version 2 of `paper/mps-inequality/`.
