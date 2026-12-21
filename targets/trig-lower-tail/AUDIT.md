Curated by Paata Ivanisvili

# Audit record — target `trig-lower-tail` (N095(b): lower tail for the trigonometric ensembles on 𝕋^m)

## Constructor A (bc-b8691219; eighth pass, rank 2; final 2026-12-21 06:20 PT)
`constructor_A.md` (md5 711c5bd4…, 749 lines) and `code_A/` (numerics_m2.py, output_m2.txt). STATUS: PROVED.

**Setting:** f_L is the trigonometric ensemble on 𝕋^m = ℝ^m/2πℤ^m, with the cube or the ball cutoff and frequencies
Λ_L = ℤ^m ∩ LB; V_L = (2πL)^m; ν_Λ is the Nazarov–Sodin constant of the limit field.

**Claims:**
- Theorem A, every m ≥ 2 and both cutoffs: P{N(f_L) < (ν_Λ − ε)V_L} ≤ Ce^{−cL^m} for all L ≥ 1.
  - m = 2 uses the planar paper's tools; m ≥ 3 uses the verified Kostlan tools 8.4, 9.1–9.3 and 9.5.
- Theorem B: P{N(f_L) ≤ ε′V_L} ≥ e^{−C′L^m}, so the speed L^m is optimal. It uses a Cameron–Martin shift by t·1, a Kac–Rice
  bound for the critical points below −t, and the Morse/Lefschetz bound "components of a regular level ≤ critical points below it".
- F1–F3: ν_Λ > 0 (NS16 Theorem 1 and Appendix C.2); no singular zeros (NS16 Lemma 6); E N(f_L) = (ν_Λ + o(1))V_L (NS16
  Theorem 3; tameness of the ball cutoff in Lemma 1.1).

**New lemmas:**
- S: the smooth spectral split f_L = f_χ + r.
- P: the periodization f_χ(·/L) =_d c_L q^per*W on ℝ^m/2πLℤ^m, with q Schwartz and independent of L.
- G: remainder bounds uniform in L.
- PP and X: a Plancherel–Pólya bad-cell bound and a chi-square tail for the boundary shell, whose covariance row sums are
  unbounded.
- C: a coupling with the limit field.
- T: means of the truncated tile counts, uniformly in L.

**Literature, by the constructor:** NEW AS FAR AS WE CAN TELL (NS16 §1.6.3 could not prove concentration for these ensembles).

**Checks launched 06:30 PT:**
- hostile audit A (bc-9817fdc6), writing `audit_hostile_A.md` and `code_audit_A/`;
- blind reconstruction A (bc-2a0ca797), level 1, from `blind_statements_A.md` (claims Y1–Y4).

## Blind reconstruction A (bc-2a0ca797; level 1; finished 06:58 PT)
`blind_reconstruction_A.md` (md5 12db2750…, 457 lines) and `code_blind_A/` (nodal_count_sim.py, results.txt; evidence only).

**Reading record:** the brief, ROLES.md, the N095 sheet and literature only. It also ran one read-only `git status`, which showed
the file names `audit_hostile_A.md` and `constructor_A.md`; it opened neither.

**Verdicts:**
- Y1: VALID.
  - ν_Λ > 0 by NS16 Theorem 1 with (ρ4), via Appendix C.2, with an explicit measure on a cube.
  - E N = (ν_Λ + o(1))V_L by NS16 Theorem 3, with tameness checked for both cutoffs.
  - The lower half also follows from the Y2 argument.
- Y2: VALID, with its own complete proof, for every m ≥ 1 and both cutoffs.
- Y3: VALID, and stronger: P{N(f_L) = 0} ≥ e^{−C′L^m}. It uses the constant mode, Bernstein's inequality on a grid and Šidák's
  inequality.
- Y4: NEW AS FAR AS WE CAN TELL.
  - Exponential concentration is in print only for eigenfunction ensembles (NS09, Rozenshein, Lakshmi Priya).
  - BMR20 does not cover the torus ensembles. NS16 §1.6.3 and Sodin's notes (Question 7) state the problem as open.
  - Caveat for the credit: the mechanism of its proof is the lower-deviation step of NS09, so no new method should be claimed.

**Its route for Y2, different from the constructor's:**
- The lower-deviation half of the Nazarov–Sodin 2009 concentration argument, on the coefficient vector in ℝ^D, D ≍ L^m.
- Truncated counts of stable sublevel components in cubes of fixed side are persistent under sup-small perturbations.
- A band-limitation bound gives Σ_cubes sup|h|² ≤ C‖h‖²_{L²}, by Parseval.
- Reverse Markov from the mean (NS16 Theorem 1 and convergence in law) gives a good set of probability ≥ δT^m/M, uniformly in L.
- The Borell / Sudakov–Tsirelson isoperimetric inequality then gives e^{−cD}.
- No covariance decay is used (k_Λ ∉ L¹ for both cutoffs).

**Weak points it lists:**
- Lemma 3 (lower semicontinuity of the stable count);
- the cited NS16 inputs;
- identification of the limit law (Lemma 6);
- Y4 is a literature judgement, and the result may read as a routine adaptation of NS09.

**Side remark (§4 Remark 4, sketch, outside the claims):** the same proof, run in the Cameron–Martin space, gives the lower tail at
speed R^m for every stationary field on ℝ^m with a bounded, compactly supported spectral density.

**Coordinator note (07:05 PT):**
- Remark 4 bears on credit lines already recorded on the N095 sheet: items (1), (8) and (11), and the paper
  `paper/nodal-concentration-bf`. Those lower tails at the volume speed may follow, in about a page, from the same
  lower-deviation argument of NS09.
- The coordinator's estimate: for F = q*W, Σ_cubes sup_cube|h|² ≤ C‖h‖²_H holds as soon as x ↦ sup_{|y|≤1}|q(x + y)| is
  integrable, which is the case β > m.
- This is being checked separately as `targets/ns09-lower-tail/`. Nothing recorded so far changes until that check is verified.
- The verdict for this target waits for the hostile audit (bc-9817fdc6).

## Hostile audit A (bc-9817fdc6; finished 07:02 PT)
`audit_hostile_A.md` (md5 538db7ce…, 468 lines) and `code_audit_A/` (4 scripts with outputs, each < 5 kB). It audited
`constructor_A.md` md5 711c5bd4… and re-checked at 06:58 PT that the file was unchanged. It opened no blind file and no in-flight
folder.

**Verdict: no mathematical error.**
- VALID: Theorem A (m = 2 and m ≥ 3, cube and ball), Theorem B; Lemmas S, P, V, PP, X, G, C, M and U, Proposition T, R, Mo, KR
  and CM; F1–F3; Lemma 1.1; T1–T7.
- VALID WITH FIXES: the credit and the sheet text.

**Priority checks:**
- Poisson summation and c_L² = (2πL)^m/D are exact. f_χ and r are independent. Lemma V's finite range and stationarity are exact.
- Lemma G is uniform in L for both cutoffs.
- The boundary-shell remainder never enters Borell–TIS; it is handled only by Plancherel–Pólya and a chi-square bound.
- NS16 checked against the source: Theorem 1 for convex S ∋ 0, (ρ4) via Appendix C.2, and tameness for both cutoffs (NS16
  does not treat the ball).
- Stage 2: every hypothesis of the Kostlan tools 8.4, 9.1–9.3 and 9.5 holds.
- Theorem B: the Cameron–Martin cost, the Kac–Rice constant, and the Morse step N ≤ c_0 + c_{m−1} (exact sequence of the pair
  plus Lefschetz duality) are right.

**Required fixes (text only):**
- F1: narrow the credit. Muirhead–Wigman (MW26, §3.3) already write band-limited ensembles on 𝕊² as white-noise moving
  averages with a truncated kernel, and Poisson summation and Plancherel–Pólya are classical. New are the smoothing of the
  spectral cut-off (an L-independent Schwartz kernel), the boundary-shell control and the coupling for the means.
- F2: update the sheet's header paragraph and the Answer box, which still say that both trigonometric tails are open.

**Optional:** O1–O6 (notation, the NS16 §1.4.1 citation, internal references, the normalized L² norm, a cross-reference, and the
BMW19 remark).

**Literature:** NEW AS FAR AS WE CAN TELL.
- About 30 arXiv queries and 2 web searches; BMR20, McAuley, MW26, BMW19, Rozenshein and Lakshmi Priya were read at the relevant
  passages.
- Beliaev–Muirhead–Wigman (arXiv:1901.09000) state that even their weak nodal lower concentration is unknown for band-limited
  ensembles, and conjecture it. The ball ensemble on the flat torus is their case α = 0.

**Numerics (evidence only):** Poisson summation to 2e−11; the adversarial PP ratio is ≤ 0.162; no Morse violation in 1440 tests;
the Kac–Rice margins are 20–100×; an independent marching-squares mean of 0.0045 (cube) and 0.0031–0.0035 (ball) matches the
constructor.

## Coordinator verdict (2026-12-21 07:10 PT)
**VERIFIED: Theorem A (lower tail at speed L^m, every m ≥ 2, cube and ball cutoffs) and Theorem B (the speed is optimal).**

**Both checks pass:**
- the hostile audit found no mathematical error, with required fixes F1 and F2 to the text only;
- the blind (level 1) found Y1–Y3 VALID with complete proofs of its own, by a different and shorter route, and Y4 NEW AS FAR AS
  WE CAN TELL.

The two literature checks and the constructor agree on novelty.

**Records:**
- N095 sheet item (13), the next free number (the constructor proposed (11)): the constructor's §12 statement.
- Proof in brief: the constructor's text with O4 (the normalized L² norm), plus the blind's shorter route (the lower-deviation step
  of NS09).
- Credit, with F1 applied:
  - new as far as we can tell (NS16 §1.6.3, and BMW19's conjecture of even weak lower concentration);
  - no new method claimed, since the shorter proof is the lower-deviation step of NS09;
  - the novelty of the longer proof narrowed, with MW26 §3.3 cited, as F1 asks.
- F2: the header paragraph and the Answer box.
- "Still open": only the upper tail of the trigonometric ensemble remains. Audit line, and the BMW19 bibitem (O6).
- `problems.yaml` updated.

**Not recorded:**
- the blind's stronger P{N(f_L) = 0} ≥ e^{−C′L^m}, which only the blind checked;
- the blind's Remark 4 (bounded spectral densities), which is under the separate credit check `targets/ns09-lower-tail/`.

The constructor's file stays as written; its §10/§12 novelty wording is superseded by F1. O1–O3 and O5 concern only the
constructor's file and are not applied. **Target closed.**

If the trigonometric upper tail (`targets/trig-upper-tail/`) is verified, the header, Answer box and "Still open" will be
merged with it.
