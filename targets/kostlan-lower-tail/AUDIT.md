# AUDIT — target kostlan-lower-tail (N095(b), the lower tail for Kostlan's ensemble at speed n^{m/2})

Curated by Paata Ivanisvili

## Constructor A (2026-12-21 01:38 PT)
`constructor_A.md` (md5 317702ad…, 668 lines) and `code_A/`, by bc-a53d650e (sixth pass). STATUS: PROVED.

**Claims:**
- **Theorem A:** for Kostlan's ensemble on 𝕊^m, every m ≥ 1 and ε > 0,
  P{N(f_n) < (ν_BF − ε) vol(𝕊^m) n^{m/2}} ≤ C exp(−c n^{m/2}) for all n ≥ 1, with c, C depending only on m and ε. Here ν_BF
  is the Nazarov–Sodin constant of the Bargmann–Fock field (NS16, Theorem 3 and §2.2). For m = 2 this is exp(−cn).
  - The previous best speed for m ≥ 2 is n^{m/(m+2)} (Beliaev–Muirhead–Rivera, arXiv:1811.08169, Cor. 2.18).
  - For m = 1, Aguirre–Nguyen–Wang (arXiv:2402.08773, Thm 2.9) is at speed √n up to a logarithmic factor, so no novelty is
    claimed for m = 1.
- **Proposition B:** P{N(f_n) = 0} ≥ exp(−C′n^{m/2}) for every even n ≥ n_*, by association ((x·y)^n ≥ 0 for even n). So
  the speed is optimal along even n.
- Not addressed: the upper tail, odd n in Proposition B, and random trigonometric polynomials.

**Route:**
- an exact white-noise representation f(x) = W(φ_x) on L²(ℂ^{m+1}, γ), φ_x(z) = (n!)^{−1/2}(x·z̄)^n;
- a truncation by an eigenvector cut-off with finite range at projective angle ≍ r/√n, and remainder bounds uniform in n;
- cube-sphere cells in a fundamental domain of x ↦ −x, a uniform Bulinskaya estimate, and uniform means of the cell counts
  through a coefficient coupling with the Bargmann–Fock field;
- the rest transplanted from the verified planar proof (N095 (1), `paper/nodal-concentration-bf/`).

**Checks launched (2026-12-21 01:38 PT):**
- hostile audit A (bc-009f636f), writing `audit_hostile_A.md`;
- blind reconstruction A (bc-6b665fa9), from `blind_statements_A.md` (claims K0–K4), writing `blind_reconstruction_A.md`.

## Hostile audit A (2026-12-21 02:23 PT)
`audit_hostile_A.md` (md5 40f049dc…, 440 lines) and `code_audit_A/` (6 scripts, all pass), by bc-009f636f, on
`constructor_A.md` (md5 317702ad…, re-checked unchanged at close). It did not open the blind files. No git writes.

**Verdicts:** no mathematical error found.
- VALID: Lemmas 6.1–6.4, 7.1, 7.2, Corollaries 7.3, 7.4, Lemma 8.1, Corollary 8.2, Lemmas 8.3, 8.4, tools 9.1–9.6,
  Lemmas 10.1–10.2, 11.1, 11.2, Propositions 11.3, 11.4.
- The §12 assembly (Theorem A): VALID.
- Proposition B: VALID.
- No proof step needs changing.

**Required fixes (report level):**
- F1 (credit): Muirhead–Wigman, arXiv:2406.09659 (PTRF 2025), Prop. 3.5, already gives a finite-range approximation of
  Kostlan's ensemble on 𝕊², on compact subsets of the open positive orthant, by truncating the localised monomial basis.
  Credit it; the genuinely new parts are the exact global white-noise representation on L²(ℂ^{m+1},γ), the eigenvector
  cut-off with projective range 2arcsin(2r/√n) on all of 𝕊^m for every m, and derivative bounds to order 3, uniform in
  n ≥ 12.
- F2: cite "BMR20, arXiv v3, Cor. 2.18 (Cor. 2.19 in v1)".
- F3: "never exceeded 0.5" holds for random samples only; an adversarial optimisation reaches ≈ 0.513, still below the
  proved bound 1.

**Optional clarifications:** O1–O4 (multiplicity in Cor. 7.3; a sharper constant in Lemma 8.1(c); NS16 Thm 1 is for every
m ≥ 1; a constant 2√m versus 4√m in Lemma 8.3(c), immaterial).

**Novelty:** Theorem A for m ≥ 2 is NEW AS FAR AS WE CAN TELL.
- The previous best speed is n^{m/(m+2)} (BMR20 v3, Cor. 2.18). RV19 and McAuley 2026 still describe the problem as open,
  and NS16 §1.6.3 says the authors were unable to prove it.
- Proposition B is elementary (Pitt plus Esary–Proschan–Walkup); no prior statement was found for m ≥ 2.
- m = 1: no novelty (Aguirre–Nguyen–Wang, Thm 2.9, up to a polylog factor), as the constructor states.

Awaiting blind reconstruction A (bc-6b665fa9) before the coordinator's verdict.

## Blind reconstruction A (2026-12-21 02:38 PT)
`blind_reconstruction_A.md` (md5 8b09da18…) and `code_blind_A/`, by bc-6b665fa9, from `blind_statements_A.md` (claims
K0–K4). It read no forbidden files and ran no git writes.

**Verdicts:** K0–K4 all VALID.
- **K0:** via NS16 Theorem 3, with tameness checked in every C² chart. The local limit is F_BF∘g_a^{1/2}, so
  n_∞ = ν_BF·vol(S^m); for m = 1 this is exactly 2√n.
- **K1, independent route:** valid for every m ≥ 1, every n ≥ 1, both parities. The planar argument is transferred to the
  sphere through:
  - a discrete integral-geometric sandwich over a 1/√n-net with Voronoi weights;
  - greedy colouring with a weighted Hoeffding bound;
  - a weighted Borell–TIS bound for bad cells;
  - a soft lower bound on the truncated local means from the C¹ local limit.
  It needs only a weaker K3.
- **K2:** valid for even n (Pitt, Esary–Proschan–Walkup, and positivity on one cap from the support theorem).
- **K3:** valid, through a global O(m+1)-invariant construction: complex white noise with Gaussian intensity, cut off to a
  Fubini–Study cone. Here n_0 = 12, and the paths are C^∞.
- **K4:** no lower tail at speed n^{m/2} for m ≥ 2 was found. BMR20 Cor. 2.18 has speed n^{d/(d+2)}; RV19 and NS16 call the
  problem open; ANW covers m = 1; Muirhead–Wigman have only a local approximation and concern giant components.

**Weakest points, by its own account:**
- NS16 Theorems 1 and 3 and Lemmas 6–7 are used as black boxes, with their hypotheses checked.
- The m-dimensional stability lemma is taken from the planar paper; the dimension-dependent step is written out.
- The uniform truncated means (Proposition 5.8) are soft, with no rate.
- The chart-transition derivative bounds come from compactness.

**Extra, beyond the brief [blind only; not recorded]:** Proposition 6.1, for odd n: P{N(f_n) ≤ 2} ≥ exp(−C″n^{m/2}), with
N = 1 on the event when m ≥ 2. So the speed would be optimal along all n. The proof is a Cameron–Martin shift by an odd
zonal polynomial plus Royen's Gaussian correlation inequality, with numerical margins valid for n ≥ 71. It has had only
this one check.

**Numerics (evidence only):**
- K3: the remainder variance decays like e^{−(1.4–2.3)r²}, uniformly for n from 64 to 4096.
- m = 1: E N/(2√n) = 1.000 ± 0.001, and the lower-tail exponent levels off.
- m = 2: −log P{N = 0}/n ≈ 1.5.

## Coordinator verdict (2026-12-21 02:38 PT)
**VERIFIED (half+; N095 stays half): Theorem A and Proposition B, recorded on the N095 sheet as item (8).**
- Hostile audit A (no mathematical error; every lemma VALID) and blind reconstruction A (K0–K4 VALID, by an independent
  route for K1) both pass.
- Recorded: for Kostlan's ensemble on S^m, every m ≥ 1,
  P{N(f_n) < (ν_BF−ε)vol(S^m)n^{m/2}} ≤ Ce^{−cn^{m/2}}; the speed is optimal along even n. It is new for m ≥ 2, against the
  previous speed n^{m/(m+2)}; for m = 1 no novelty is claimed.
- Fixes applied on the sheet:
  - F1: Muirhead–Wigman, PTRF 194 (2026), Prop. 3.5, is credited for a local finite-range approximation on S², and the
    novelty is narrowed to the global representation, the cut-off on all of S^m and the uniform remainder bounds;
  - F2: BMR20 is cited as Cor. 2.18 of arXiv v3;
  - F3 concerns a numerics sentence of the constructor's file, not the sheet.
- The blind's odd-n Proposition 6.1 is not recorded; it needs its own hostile audit and blind check.

## Checks launched on the blind's odd-n Proposition 6.1 (2026-12-21 02:40 PT)
- Hostile audit A2 by bc-009f636f (the first auditor, now allowed to read the blind file), writing `audit_hostile_A2.md`.
- Blind reconstruction B by bc-7a5e5959 (fresh), from `blind_statements_B.md` (claim K5), writing
  `blind_reconstruction_B.md`.
- If both pass, the sheet's item (8) will say that the speed is optimal along all n.

## Hostile audit A2: the blind's odd-n Proposition 6.1 (2026-12-21 02:58 PT)
`audit_hostile_A2.md` (md5 41af53e1…, 282 lines) and `code_audit_A2/`, by bc-009f636f, on `blind_reconstruction_A.md` §6.2
(md5 8b09da18…). It did not open blind_reconstruction_B.md.

**Verdict:** VALID WITH FIXES (cosmetic; no logical gap).
- Checked line by line: the norm bound, the Gaussian coordinates, the slope bound with Wendel, the implicit-function
  argument (Z(f_n) ≅ S^{m−1}), GCI over symmetric convex closed cap sets, liminf q_n ≥ q_BF > 0, and Cameron–Martin for a
  symmetric set.
- Fixes:
  - F1: Φ̄(1/(4√2)) = 0.4298419, so write 0.4299;
  - F2: the bound P{χ²_{n+1} < n/2} ≤ e^{−0.0966(n+1)} fails for n ≥ 239387, since the sharp Chernoff exponent is
    0.0965736; write 0.0965. The conclusion h ≥ 0.13T for n ≥ 71 is unaffected;
  - F3: a cross-reference, §6.3 → §6.2.
- Optional O1: an exact closed form h/T = ∫_0^φ cos^n / ∫_0^{π/2} cos^n gives h ≥ 0.193T and slope ≥ 0.77T√n for every odd
  n, which removes n ≥ 71, Wendel and Chernoff.

**Literature:**
- m = 1, even degree: known with the exact constant, Dembo–Mukherjee, Ann. Probab. 43 (2015), Remark 1.9 (binomial
  polynomials). Added to the N095 sheet's credit for item (8) (2026-12-21 02:58 PT; the reference was checked).
- m = 1, odd degree: no "exactly one real root" statement for elliptic polynomials was found (the Kac-polynomial analogue
  is Dembo–Poonen–Shao–Zeitouni, JAMS 2002).
- m ≥ 2: nothing found; new as far as we can tell, but elementary.

**Numerics (m = 1):** 6,570 perturbations all gave exactly one zero in [0, π), and −log P{N = 2}/√n lies between 0.39 and
0.87 for n = 5 to 51.

Awaiting blind B (bc-7a5e5959) on K5 before recording odd-n optimality.

## Blind reconstruction B: claim K5 (2026-12-21 03:08 PT)
`blind_reconstruction_B.md` (md5 bfe5aea4…, 367 lines) and `code_blind_B/` (4 files), by bc-7a5e5959, at level 1 from
`blind_statements_B.md` only. It opened no other file in this folder, so it did not compare with the written proof.

**Verdict: K5 VALID.** Theorem B: for every odd n ≥ 9, P{Z(f_n) ≅ S^{m−1}} ≥ exp(−C″n^{m/2}). Corollary B: the speed n^{m/2} is
optimal along every subsequence of degrees.

**Independent mechanism.**
- A Cameron–Martin shift by λ·H_n/μ_n, with H_n(x) = ∫ sgn(y_0)(x·y)^n dσ(y) and μ_n = E|Y_0|^n ≍ n^{−m/2}. On S^m this is
  G_n(x_0), a sigmoid of height 1 and width n^{−1/2}, with squared Bombieri–Weyl norm ≤ 1/μ_n = O(n^{m/2}).
- A small-ball factor P{sup|f_n| ≤ 1, sup|∇_T f_n| ≤ √n} ≥ e^{−O(n^{m/2})}, from the Gaussian correlation inequality (Royen;
  Latała–Matlak) over O(n^{m/2}) caps of radius ≍ n^{−1/2}, with a one-cap bound uniform in n (affine chart, rescaled
  coefficients ≤ 1).
- A deterministic lemma: f_n has the sign of x_0 off the band |x_0| ≤ 1/(2√n) and is increasing along meridians inside it.
- Remark 9.2 reproves the even-degree bound (shift by the constant 1) without Pitt/EPW.

**Weakest points it lists.** GCI is the one deep input (its hypotheses hold exactly); the uniform one-cap bound (Lemma 6(d));
the Corollary uses item (8)'s verified upper bound.

**Literature.** m = 1, even degree: Dembo–Mukherjee 2015, Remark 1.9. m = 1, odd degree: no statement found for Kostlan, and no
novelty claimed. m ≥ 2: nothing found.

## Coordinator verdict: K5 VERIFIED (2026-12-21 03:08 PT)
Hostile audit A2 on the written proof (`blind_reconstruction_A.md` §6.2, Proposition 6.1) is VALID WITH FIXES. Its fixes F1–F3
apply to that file: 0.4299, the Chernoff exponent 0.0965, and the cross-reference §6.2. Blind B is VALID by a different
construction. Both pass, so K5 is recorded on the sheet as part of item (8) (2026-12-21 03:08 PT):
- the speed n^{m/2} is optimal along every sequence of degrees;
- for odd n ≥ n_*, Z(f_n) ≅ S^{m−1} with probability ≥ e^{−C′n^{m/2}} (N = 1 for m ≥ 2, N = 2 for m = 1).

The sheet adds this mechanism to the proof sketch and adds credit: GCI (Royen 2014; Latała–Matlak 2017); DPSZ02 Theorem 1.2 is
the Kac analogue for m = 1; new for m ≥ 2, no novelty claimed for m = 1. The disk stays half; this strengthens item (8).
