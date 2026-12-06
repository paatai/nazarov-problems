# gradient-curve-tail (P037-Q2): paper status

**Title.** Tails of the length of the gradient curve to the sink for the Gaussian entire function potential
**Author.** Curated by Paata Ivanisvili
**Files.** `main.tex` (654 lines), `main.pdf` (13 pages, amsart; pdflatex run three times, no warnings, no undefined
references, no overfull or underfull boxes), `code/` (three scripts with their outputs, every file < 20 KB),
`REVISIONS.md` (record of the changes made after the audits).
**Status.** Both paper audits: PASS WITH MINOR REVISIONS. **Revisions applied (2026-12-06 14:20 PT), awaiting
confirmation by both auditors.**

## Problem addressed
Nazarov, Sodin, Volberg, *Transportation to random zeroes by the gradient flow*, GAFA 17 (2007), Section 12.2
("Length of the gradient curve and the travel time"), Question 12.2, pages 49–50 of arXiv:math/0510654v3. Section 1.1
quotes the whole subsection verbatim (both paragraphs, including the travel-time remark):
"Find the order of decay of the tails P{ℓ_z > R} as R → ∞." The order of decay **remains open**; the paper proves
the window 4R − 4 log R − log(1.5·10⁶) ≤ Λ(R) := −log P{ℓ_z > R} ≤ C_0 R^{8/5} for R ≥ 1.

## Results
| | statement | where |
|---|---|---|
| Theorem A | P(ℓ_z > R) ≤ C R⁴ e^{−4R} for R ≥ 1, C = 1.5·10⁶ | §5 |
| Corollary 1.1 | the window above; the upper side is NSV Thm 1.5 (lower bound) via ℓ_z ≥ \|z − a_z\| | §1.2 |
| Theorem B(a) | P(τ_z > t) = e^{−2t} (stated in NSV §12.2; proof included and attributed, with the CPPR/HPZ analogues) | §3 |
| Theorem B(b) | τ_0 is independent of every Borel phase-invariant function of T_{a_0}f, i.e. of the landscape U(a_0 + ·) seen from the sink | §3 |
| Remark 3.4 | given T_{a_0}f up to phase, −a_0 is uniform on B(a_0) − a_0 (refines Prop. 2.3; compare HP05, Thm 13 and Lemma 14) | §3 |
| Proposition C | E ℓ_z = π/4 and E τ_z = 1/2 (planar analogue of HPZ21, (1.8) and Prop. 6) | §3 |
| Lemma 4.6 | P(Dep(a_0) > K) ≤ 14620 e^{−2K} for K ≥ 0 | §4 |
| Lemma 4.7 | P(Dep(a_0) > K) ≥ e^{−2K}/600 for K ≥ 9 (proof suggested by audit 1, S1) | §4 |
| Proposition 5.1 | warm-up: P(ℓ_z > R) ≤ C′ R e^{−2R}, C′ = e²(C_1 + 2) ≤ 1.1·10⁵ | §5 |
| Remark 5.2 | unconditional: the event that (5.3) cannot exclude has probability ≥ (e⁴/600) R² e^{−4R} for R ≥ 13, so exponent 4 is the limit of this route | §5 |

Novelty: Theorem A and the lower bound in Corollary 1.1 are "new as far as we can tell". Theorem B(b) "does not seem
to have been stated before" and is called a short consequence of Lemma 3.1 and the mass transport principle. The
mechanism (travel time plus Cauchy–Schwarz) is credited to NSV Prop. 8.2 and CPPR10b §4.

## Contents
1. **Introduction.**
   - GEF, NSV Theorems 1.2 and 1.5, and the verbatim quotation of §12.2 with its location, plus a gloss on its
     "Section 8"; definitions of τ_z, ℓ_z and Λ(R).
   - Theorem A, Corollary 1.1, Theorem B, Proposition C.
   - Novelty and related work.
   - Ideas: Cauchy–Schwarz, terminal disc, Palm law, depth of order e^{−2K} (Lemmas 4.6 and 4.7), why the rate is
     min_x(2x + 2R²/x) = 4R.
   - Organization; the theorem numbers of the cited works are those of the arXiv versions.
2. **Preliminaries.**
   - T_w; gradient curves, basins, travel time and length.
   - The almost sure set 𝒫 of [Iva, §6.2]: (P1) = [Iva, Prop. 4.1], (P2) = NSV Thm 1.2; covariance (2.2).
   - Lemma 2.1: continuity of the flow, Borel versions of a_z, τ_z, ℓ_z.
   - Lemma 2.2 = [Iva, Lemma 6.2] (mass transport); Proposition 2.3 = [Iva, Prop. 6.3] (law seen from the sink).
3. **The travel time.**
   - Lemma 3.1: Liouville identity in each basin; the area of {τ > t} equals πe^{−2t}.
   - Proof of Theorem B (mass transport, π–λ theorem); Lemma 3.2 (push-forward identity); proof of Proposition C.
   - Remark 3.3: Theorem B does not depend on the areas of the basins.
   - Remark 3.4: conditional uniformity of the origin in the basin of its sink.
4. **The depth of the sink.**
   - Lemma 4.1: Cauchy–Schwarz, λ² ≤ Δτ·ΔU.
   - §4.2 defines the cone condition C(a,ρ) (the angle between ∇U and z − a is at most π/3), the cone radius ρ(a) and the
     depth Dep(a).
   - Lemma 4.2: the terminal disc and ℓ_z ≤ √(τ_z (U(z) + Dep(a))_+) + 1. It is followed by the comparison with NSV
     Prop. 8.2 / §8.2 and CPPR10b §4.
   - Lemma 4.3: ρ and Dep are Borel and phase invariant.
   - Lemma 4.4: Kac–Rice formula, an instance of AW09 Thm 6.4; full proof given for completeness.
   - Corollary 4.5: the law of T_{a_0}f exactly.
   - Lemma 4.6 (upper tail) and Lemma 4.7 (lower tail).
5. **Proof of Theorem A.**
   - (5.1); Proposition 5.1 (rate 2 by a union bound); inclusion (5.3); product formula from Theorem B(b); bound (5.4);
     constants, with the monotonicity proved analytically.
   - Remark 5.2: the exponent 4 is the limit of this route, now unconditional.
   - Remark 5.3: constants; the bound is trivial for R ≤ 5.
6. **Numerical evidence**, explicitly not used in proofs.
   - 8·10⁶ curves and 8·10⁶ Palm samples: law of τ_0, E ℓ_0, independence tests, law at the sink, Table 1 (tails of
     ℓ_0, |a_0|, Dep).
   - The cone radius is described as a grid approximation, with the size of the effect measured by `check_grid.py`.
7. **The remaining gap.**
   - Where the method stops.
   - The missing step appears to be a length version of NSV Theorem 4.3 for gradient curves: bound e^{−cρM^α} would
     give κ = (1+2α)/(1+α) ("we have not checked the details"); the link to (M2) of [Iva2, §7].
   - The upper side comes from NSV §9; no conjecture.

## Code (`code/`)
- **`sim_flow.py`** (`python3 sim_flow.py 8000000 8000000 > sim_flow.txt`), output `sim_flow.txt`.
  - Runtime: 16 min 26 s on 8 threads in the revision run, sharing the machine with other jobs; the first run took
    14 min 22 s.
  - All 8·10⁶ curves reach a sink; max |Z| = 3.25.
  - τ_0: mean 0.50011, variance 0.25015, KS p = 0.53 against Exp(2). E ℓ_0 = 0.78546 ± 0.00013 (π/4 = 0.78540).
  - |corr(τ_0, ·)| ≤ 2·10⁻⁴ for Dep, ρ and |(T_{a_0}f)′(0)|²; χ² p = 0.65 and 0.25.
  - |(T_{a_0}f)′(0)|²: KS p = 0.85 against Gamma(2,1). Dep(a_0) against Palm Dep(0): KS p = 0.56.
  - e^{2K} P(Dep > K) lies between 3.2 and 5.6 for K = 1..7. Inequality (5.1) is never violated.
  - The revision run reproduced every number of the audited output exactly.
- **`check_constants.py`**, output `check_constants.txt`, about 1 s.
  - Part A: C_1 (half-sum 14617.99955 ≤ 14620).
  - Part B: C′ = 108042.78.
  - Part C: 2e⁴C_1/log 3 = 1453151.33; the sup of the remaining factor is 1.6301, at R = 3; so C = 1.5·10⁶ works.
  - Part D: π/4.
  - Part E: truncation error ≤ 8.1·10⁻¹⁷ e^{\|z\|²/2} for \|z\| ≤ 7.5, including the terms k > 400; failure
    probability 9.3·10⁻¹⁴.
  - Part F: the inequalities of Lemma 4.7; c = 1/583.06 ≥ 1/600.
- **`check_grid.py`** (`python3 check_grid.py 1000000 > check_grid.txt`), output `check_grid.txt`, 346 s on 8 threads.
  - Compares the 8 × 48 grid test with a 32 × 256 grid test on the first 10⁶ Palm samples.
  - The coarse radius is twice the fine one in 0.188% of the samples and smaller in 0.001%.
  - ρ = 1/2: 68.98% coarse against 68.81% fine.
  - The tail of Dep changes by less than 0.3%.

Script labels use the paper's numbering. A preliminary run with 4·10⁶ curves gave p = 0.052 for the comparison of
Dep(a_0) with the Palm model; the final run, whose first batches are those samples, gives p = 0.56.

## Scope decisions and checks
- **Included** only verified material:
  - Theorem B(a), which is known; the proof is given and attributed.
  - Theorem B(b) (Lemma I of the target notes) and Remark 3.4.
  - Cauchy–Schwarz; the terminal disc with explicit ρ(a) and Dep(a); the Kac–Rice/Palm formula; the law of the sink.
  - The two-sided depth tail: Lemma 4.6, and Lemma 4.7 from audit 1, S1.
  - Theorem A, the window, the limit remark, the rate-2 warm-up, Proposition C.
- **Excluded** (numbering of the target notes): the constructor's Remark (b), which is false; the Prop. 3 reduction;
  Lemma 5.1, Prop. 5.2, Lemma RS, Lemma SL, Cor. 3.1, Cor. 5.3, Conjecture 4.1; the R^{3/2} claim; and every
  conditional or heuristic statement except the discussion in Section 7.
- **Constants** were re-derived by hand and by `check_constants.py`. The monotonicity used in the proof of Theorem A
  is proved analytically in the text, not only checked on a grid.
- **Citations** were checked against the sources:
  - NSV: Thms 1.2, 1.4, 1.5, 4.3, Lemma 7.2, Prop. 8.2, §§8.1, 8.2, 9, Lemmas 2.4–2.6. The §12.2 text was compared
    with `data/src/P037/section12.tex`, and the pages with `data/pdf/P037.txt`.
  - CPPR10a §4; CPPR10b Lemmas 4.1, 4.2 and §4; HPZ21 Lemma 12, (1.8), Prop. 6; HP05 Thm 13 and Lemma 14
    (arXiv v4); AW09 Thm 6.4.
  - [Iva] (Lemmas 2.1, 2.2, 6.1, 6.2, Props 4.1, 6.3, §§2.1, 2.3, 6.1, 6.2, (N2)) against
    `paper/gef-basins/main.tex`; [Iva2, §7] and (M2) against `paper/basin-tails/main.tex`.
  - The arXiv versions were checked against the arXiv metadata.
- **Hygiene.**
  - Author line, PDF metadata (title and author only; creator and producer empty) and companion citations follow
    `paper/basin-tails/main.tex`.
  - The required acknowledgment sentence is the last line before the bibliography and appears nowhere else.
  - No third-party sources are saved in the repository, and no git commands that write were used.

## Unresolved
- The order of decay in Question 12.2: the gap is between 4R − 4 log R and R^{8/5} in the exponent.
- Confirmation of the revisions by paper audits 1 and 2.

## Audits
- 2026-12-06 12:12 PT: paper audit 1 (bc-97bb028e…) and paper audit 2 (bc-1fcf428e…) launched.
- 2026-12-06 12:39 PT: paper audit 1: PASS WITH MINOR REVISIONS (R1–R4: soften the unproved lower bound P{Dep > K} ≳ e^{−2K} in the abstract,
  §1.3, Remark 5.2's title and §7, or add a proof; R5: [AW09, Thm 6.4] allows weights depending on the whole function — fix the reason given for
  proving Lemma 4.4; R6: credit the time-plus-Cauchy–Schwarz mechanism to NSV Prop. 8.2 and CPPR10b §4). To be applied with audit 2's list.
- 2026-12-06 13:42 PT: paper audit 2: PASS WITH MINOR REVISIONS (required: abstract 'tail at most 14620 e^{−2K}'; seven optional suggestions;
  independent 6·10⁶-curve simulation agrees). Writer resumed with both lists.
- 2026-12-06 14:20 PT: revisions applied (details in `REVISIONS.md`).
  - Abstract: "tail at most 14620 e^{−2K}".
  - New Lemma 4.7 (P{Dep > K} ≥ e^{−2K}/600, K ≥ 9) makes §1.3, Remark 5.2 and §7 unconditional.
  - R5 and R6 done.
  - Audit 1 S2–S8, S10, S11 (in part) and audit 2 O1–O7 adopted; S9 needed no change.
  - Theorems renamed A, B, C. New `code/check_grid.py`. 13 pages.
  - **Revisions applied, awaiting confirmation by both auditors.**
- 2026-12-06 14:20 PT: revisions applied (REVISIONS.md; 13 pp.). The writer added a NEW Lemma 4.7 (P{Dep(a_0) > K} ≥ e^{−2K}/600 for K ≥ 9) and a new
  Remark 3.4; both are new mathematics: blind check of Lemma 4.7 launched (bc-ba17f457…), and both auditors asked to confirm the revisions with full
  checks of Lemma 4.7 and Remark 3.4 (bc-97bb028e…, bc-1fcf428e…). If Lemma 4.7 fails, revert to the upper bound only.
- 2026-12-06 14:32 PT: audit 1 re-review: **PASS** (R1–R6 resolved; new Lemma 4.7 correct and complete — exact constant ≈ 1/583; Remark 3.4 correct).
  Awaiting audit 2's confirmation and the blind check of Lemma 4.7.
- 2026-12-06 14:52 PT: blind check of Lemma 4.7: **VALID** (constant 1/347 ≥ 1/600). Lemma 4.7 verified (audit 1 + blind). Awaiting audit 2's re-review.
- 2026-12-06 14:56 PT: audit 2 re-review: **PASS** (Lemma 4.7 checked step by step and by 40,000 conditioned samples; importance sampling gives
  e^{2K}P{Dep > K} ≈ 4.9–5.7). **FINAL**: both paper audits PASS on the current version (13 pp.); Lemma 4.7 also passed a blind check.
