Curated by Paata Ivanisvili

## Version 2.1 (00:21 PT, 22 December 2026): status sentences; the paper stays FINAL

The sentences that called the order of decay of P{ℓ_z > R} open are corrected. The lower bound −log P{ℓ_z > R} ≥ cR^{3/2}/log R for large R is proved on the problem sheet N064 (third pass, `targets/gradient-curve-tail-3/AUDIT.md`), so the exponent in Question 12.2 is 3/2. Changed: the last sentence of the abstract, one sentence in Section 1.2, and Section 8 (first paragraph, a dated note, two sentences on the expected order, the open problems). Reference [N064] added.

No theorem, proof or number changed. The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 2.1".
23 pages. `main.tex` md5 `5d03a52ef1cda1dde27bce5a13a30aba`, `main.pdf` md5 `a35427bc5a03c7b254ffaf128b18e514`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
Version 2, the audited text: `main.tex` md5 `e20ec8df9d1dafe4cf089f5d8d2c8849`, `main.pdf` md5 `dca6fb2e08963f6475e011c4b2317c2c`; its record follows.

# gradient-curve-tail (P037-Q2): paper status

`main.tex` and `main.pdf` are now **version 2** (23 pp.); see the part "Version 2" at the end of this file. Everything before that
part is the unchanged record of version 1 (FINAL, 13 pp.).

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

# Version 2

**Version 2: FINAL** (2026-12-08 15:49 PT; both version-2 paper audits passed with fixes and both confirmed version 2, revision 1 with PASS: `AUDIT_paper_1_v2.md` and `AUDIT_paper_2_v2.md`, sections "Confirmation round (version 2, revision 1)"; `main.tex` md5 e20ec8df9d1dafe4cf089f5d8d2c8849, `main.pdf` md5 dca6fb2e08963f6475e011c4b2317c2c, 23 pp., commit 9242c6e2). (History:) Version 2, revision 1 was awaiting confirmation by both paper auditors. Both version-2 paper audits returned PASS WITH
FIXES; revision 1 applies their required fixes and the cheap optional suggestions (see "Version 2: audits and revision 1" below
and `REVISIONS.md`, section "Version 2, revision 1").

- Files (revision 1): `main.tex` md5 e20ec8df9d1dafe4cf089f5d8d2c8849 (1078 lines); `main.pdf` md5
  dca6fb2e08963f6475e011c4b2317c2c; **23 pp.** (version 1: 13 pp.). New in version 2: `code/check_spiral.py` (md5
  3322f1d82d11d89efa7bf364ab9ec40c) and its output `code/check_spiral.txt` (md5 0e6c3cdcc603470080140c6b762ecfec). Changed in
  revision 1 (docstrings only): `code/sim_flow.py` (md5 44c654e42ac159b0b2f98ff3809358ac) and `code/check_grid.py` (md5
  10bbd58318923b6673b1ffb05e73cd8b). Unchanged since version 1: `code/check_constants.py`, the outputs `check_constants.txt`,
  `sim_flow.txt` and `check_grid.txt`, `AUDIT_paper_1.md` and `AUDIT_paper_2.md`. `REVISIONS.md` has a new section "Version 2,
  revision 1" appended; its earlier records are unchanged.
- Version 2 as audited (commit 59151efa): `main.tex` md5 1d483bff8094f3feb099d357083e4177 (1078 lines), `main.pdf` md5
  d0a00d64b1ba448952f8fa2ae79f399d (23 pp.), `code/check_spiral.py` md5 f83d172dfa00a4717c480a1f45cf8ed8, `code/check_spiral.txt`
  md5 d09de63d90b658fe9cae70887e9e658b; the other files of `code/` as in version 1.
- Version 1 (FINAL after two paper audits) = commit 36e3c214: `main.tex` md5 972f7dc2c8bfabbb0e474534d24360d5, `main.pdf` md5
  3b5a3d8f5a2c2813e9b7292247296212, 13 pp. Note for the record: in commit 36e3c214 itself `main.tex` has this md5, but the
  stored `main.pdf` is an earlier 12-page build (md5 2742ffd5d2ea41d8a72c9c9f77b18b8b). The 13-page PDF 3b5a3d8f… was committed
  in acfaa182; it is the PDF in the FINAL commit 6b8c0b57 and the one replaced by version 2.
- Build: four pdflatex passes at `nice -n 10` in a fresh directory under /tmp, with only `main.pdf` copied back; there are no
  auxiliary files in the paper directory. The log has no warnings, no undefined references or citations, no over- or underfull
  boxes and no rerun request. `pdfinfo` gives Author "Curated by Paata Ivanisvili", with Creator and Producer empty. The title,
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, pdfauthor and the acknowledgment line are unchanged. A grep of `main.tex`,
  this file and `code/check_spiral.*` for names of companies, laboratories and products, and for e-mail addresses, finds only the
  acknowledgment line of `main.tex`. All of this holds again for the build of revision 1.
- Sources: `targets/gradient-curve-tail/AUDIT.md`, sections "Second pass" and "Coordinator's verdict, second pass"
  (2026-12-08 13:34 PT); `constructor_B.md` (md5 4a2c83a40136faa1392b66ab9b74ac42); `constructor_A.md` §5 (Lemma 5.1 with fix F5,
  Proposition 5.2 with fix F6; the fixes are those of `audit_hostile.md`); `audit_hostile_B.md` (fixes B1–B5);
  `blind_reconstruction_B.md` (H1–H4). NSV §9.2 was re-read in `data/pdf/P037.txt`. The paper does not refer to any of these
  files, and no third-party file was added to the repository.
- Answer: still **PARTIAL; Question 12.2 remains open.** Version 2 proves Λ(R) ≤ 26R^{3/2}(log R)^{1/4} for R ≥ 5·10¹¹
  (Theorem D). With Theorem A this gives 4R − 4 log R − log(1.5·10⁶) ≤ Λ(R) ≤ 10¹⁹R^{3/2}(log R)^{1/4} for R ≥ 2, and
  P{ℓ_z > R}/P{|z − a_z| > R} → ∞ (Corollary 1.1). So the tail of ℓ_z is much heavier than the NSV distance tail
  exp(−Θ(R^{8/5})). Version 1 had the upper side C_0R^{8/5}, from ℓ_z ≥ |z − a_z|. The R^{3/2} bound was then conditional on a
  robust-spiral lemma and was not in the paper (see "Scope decisions" above), whose §7 said only that winding curves "might be
  cheaper". Still open: a superlinear lower bound. Λ(R) = R^{3/2+o(1)} is stated only as an expectation, with a heuristic (§8).

## Version 2: numbering map
- §§1–5: unchanged. All 42 labels of version 1 keep their numbers, except the two section labels below; Table 1 is unchanged.
- New: Theorem D (§1.2) and Section 6, which contains Lemma 6.1 – Remark 6.13 and equations (6.1)–(6.7). The table of conditions
  after Lemma 6.3 is not numbered and does not float, so Table 1 keeps its number.
- Corollary 1.1 keeps its number and label, with a new statement.
- Version 1's §6 "Numerical evidence" is now §7, and version 1's §7 "The remaining gap" is now §8.

## Version 2: what changed and where
- **Abstract.**
  - The window, now with the upper side CR^{3/2}(log R)^{1/4} (R ≥ 2), and C = 26 for R ≥ 5·10¹¹.
  - The comparison with the NSV distance tail (of order R^{8/5} in the exponent).
  - One sentence on the construction: pinned Taylor coefficients, a crest along an Archimedean spiral of length about 2R with
    turns about 2√(log R) apart, and the NSV flux argument extended to curved strips.
  - "The order of decay remains open: we expect that −log P{ℓ_z > R} = R^{3/2+o(1)}, but we do not know whether it grows faster
    than linearly." The version-1 sentences on the lower bound are unchanged.
- **§1.2.**
  - Theorem D (new): P{ℓ_z > R} ≥ exp(−26R^{3/2}(log R)^{1/4}) for R ≥ 5·10¹¹, and limsup Λ(R)/(R^{3/2}(log R)^{1/4}) ≤
    4(6 + 1/π) < 25.28.
  - Corollary 1.1 (same number): the window for R ≥ 2 with C_0 = 10¹⁹, and the ratio statement. The proof uses Theorem D for
    R ≥ 5·10¹¹ and the monotonicity of Λ below that, with 26R_1^{3/2}(log R_1)^{1/4}/(2^{3/2}(log 2)^{1/4}) ≤ 8.2·10¹⁸.
  - The paragraph after the corollary: ℓ_z ≥ |z − a_z| gives only R^{8/5}; the long curves of Theorem D wind along a spiral of
    length about 2R in a disc of radius of order (R√(log R))^{1/2}.
  - Novelty paragraph:
    - "Theorems A and D are new as far as we can tell."
    - The proof of Theorem D follows NSV §9.2, the proof of the lower bound in (1.2): the potential of
      z^n e^{zR^{δ−1}−R^δ}/√(n!) (n = R², δ = 2/5) has a crest along |z| = R with a drift of size about R^{δ−1}; the probability
      of a small perturbation is bounded below by pinning Taylor coefficients [NSV07, Lemma 9.5]; and a flux argument
      [NSV07, Lemma 9.3] bounds the area of the set of points whose curves follow the crest.
    - "Our tentacle lemma (Lemma 6.1) is this flux argument, extended to curved strips."
    - New ingredients: the spiral crest, the coherent-state model function, and Theorem 6.10.
- **§1.3.** A new paragraph on the ideas behind Theorem D:
  - F = ∫e^{−vs+iψ}k_{p(s)} ds and |F^♭| ≈ √(2π)e^{−vs−y²};
  - the curvature (at least about √π·v, up to L^{−1/4}) does not enter the drift; only κ′ does, by the identity of Lemma 6.7;
  - neighbouring turns contribute L^{−2+o(1)};
  - the pinning costs about (√g/π)L^{3/2}, and the flux area is at least e^{−6L/v}/8;
  - the total is (6 + 1/π)√g L^{3/2}(1 + o(1)), and v makes 6L/v and vgL²/π of the same order √g L^{3/2} (wording of
    revision 1; version 2 said that v "balances" the two costs).
- **§1.4** (organization) and **§2.3**: Section 6 proves Theorem D. NSV Theorem 1.5 is now used only for the comparison in
  Corollary 1.1.
- **New §6 "Winding gradient curves: proof of Theorem D"** (pp. 12–21):
  - §6.1: the tentacle lemma (Lemma 6.1) and its probabilistic form (Proposition 6.2).
  - §6.2: parameters, the model function (6.3), the pinning event (6.4), and Lemma 6.3 with the table of (C1)–(C13) at L = 10¹².
  - §6.3: the geometry of the spiral (Lemma 6.4).
  - §6.4: the model function (Lemmas 6.5–6.8).
  - §6.5: the pinned remainder (Lemma 6.9).
  - §6.6: the robust spiral theorem (Theorem 6.10).
  - §6.7: the cost of the pinning event (Lemma 6.11).
  - §6.8: the proof of Theorem D.
  - Remark 6.12 "The naive spiral lemma", and Remark 6.13 on the constants, with a heuristic marked as not used.
- **§7** (version 1's §6): one clause, "the construction of Section 6 uses R ≥ 5·10¹¹"; otherwise unchanged.
- **§8** (version 1's §7):
  - The window, and "What is missing is a superlinear lower bound."
  - "Where the method stops": adds the curves of Theorem D (U decreases at rate v along them, down to about −(R/√(log R))^{1/2},
    with travel time of order L/v).
  - "What seems to be needed for the lower side": the remark on diameters versus lengths now cites the curves of Theorem D, and
    adds that by Section 6 such a length estimate can hold only with α ≤ 1.
  - New "The expected order": a heuristic for R^{3/2}, labelled as such, with the two unproved steps named.
  - "The upper side" is replaced by "Open problems": Is Λ(R)/R → ∞? Is Λ(R) = R^{3/2+o(1)}? Is the factor (log R)^{1/4} needed?
- **Bibliography**: unchanged; no new entries, so no new DOI or arXiv checks were needed. The new pointers are NSV §9.2,
  Lemma 9.3 and Lemma 9.5 (arXiv v3, pp. 35–36). They were checked in `data/pdf/P037.txt`, with the function
  F(z) = z^n e^{zR^{δ−1}−R^δ}/√(n!), δ = 2/5, and Lemma 9.5's bound e^{−CR^{1+3δ/2}}.

## Version 2: new results and their verification status
"VERIFIED" means listed in the coordinator's second-pass verdict as verified by hostile audit B and blind reconstruction B:
Theorem RS′, Corollary 5.3′, constructor A's Lemma 5.1 (tentacle lemma, with F5) and Proposition 5.2 (with F6). Hostile audit B
also found constructor B's Lemma C, G1–G5, Lemmas 3.1–3.3, Proposition A, Lemma P and Lemma 7.1 VALID, as parts of that chain.

| Paper | Statement | Source | Status |
|---|---|---|---|
| Lemma 6.1 (tentacle lemma) | Curved strip S of half-width ω along p, s_b ≥ s_a + 1, \|κ\| ≤ κ_0, κ_0ω ≤ ½; (T1) no zeros on S and Ψ injective, (T2) X points out of S across the long sides, (T3) drift in [v/2, 2v]. Then 𝒯 is compact, m_2(𝒯 ∩ S_a) ≥ (ω/4)e^{−6(s_b−s_a)/v}, and ℓ_z ≥ ½(s_b − s_a − 1) on 𝒯 ∩ S_a | constructor A's Lemma 5.1 with F5; the proof is blind H1's parametrisation (x, τ) ↦ Φ^{−τ}(q_x), with Jacobian e^{−2τ}⟨X, t⟩ | **VERIFIED** |
| Proposition 6.2 | P{ℓ_z ≥ ½(s_b − s_a − 1)} ≥ P(ℰ)(ω/(4πr²))e^{−6(s_b−s_a)/v} | constructor A's Prop. 5.2 with F6 | **VERIFIED** |
| Lemma 6.3 | (C1)–(C13) hold for L ≥ 10¹² | constructor B's Lemma C: (Ci) = (Ai), with Φ̄ renamed Ω̄ and a = 3g/2; (C11) is ε_0 = T_0 ≤ 10^{−40} (T_1 is not used) | part of RS′ (VERIFIED); proof rewritten in x = log L, table recomputed |
| Lemma 6.4 | spiral geometry (a)–(e) | constructor B's G1–G5 | part of RS′; see flagged item 3 |
| Lemma 6.5 | expansion of Θ near s_0, far field, Ω ≤ Ω̄ | constructor B's Lemmas 3.1–3.3 | part of RS′; see flagged item 4 |
| Lemma 6.6 | \|J − √(2π)e^{(iy−v)²/2}\| ≤ 0.0034 and 1.94e^{−vs_0} ≤ \|F^♭\| ≤ 2.511e^{−vs_0} on the strip | constructor B's Prop. A | part of RS′ |
| Lemma 6.7 | the exact identity around the centre of the osculating circle | blind H3 | part of the blind proof of RS′ |
| Lemma 6.8 | \|Ξ\| ≤ 0.06v; drift in [0.939v, 1.062v]; push ≥ 0.998 at y = ±½; \|∇U_F\| ≤ 1.02 | constructor B's Prop. A, proved by Lemma 6.7 with constructor B's constants | see flagged item 1 |
| Lemma 6.9 | \|h^♭\| + \|h^♯\| ≤ 1.22e^{−vs_0}ε_h | constructor B's Lemma P | part of RS′; see flagged item 5 |
| Theorem 6.10 | robust spiral: every f ∈ ℰ has no zeros on S, drift in [0.9v, 1.1v], push ≥ 0.99, so (T1)–(T3) hold | Theorem RS′ | **VERIFIED** |
| Lemma 6.11 | Σ\|c_k\|² ≤ 2.53L; −log P(ℰ) ≤ (√g/π)L^{3/2} + 3√(L/g) + 1.28gL log L + 5.06L + 1.26 | constructor B's Lemma 7.1; blind H4 has −log P(ℰ) ≤ π^{−1}√g L^{3/2}(1 + o(1)) | part of Cor. 5.3′ (VERIFIED) |
| Theorem D (§6.8) | Λ(R) ≤ 26R^{3/2}(log R)^{1/4} for R ≥ 5·10¹¹; limsup ≤ 4(6 + 1/π) | Corollary 5.3′ with fix B3 | **VERIFIED** |
| Corollary 1.1 | window for R ≥ 2 with C_0 = 10¹⁹; P{ℓ_z > R}/P{\|z − a_z\| > R} → ∞ | Cor. 5.3′, Theorem A and (1.2) | the absolute C is verified; C_0 = 10¹⁹ and the ratio are elementary (item 8) |
| Remark 6.12 | the naive spiral lemma (s_a = C) fails for the untapered amplitude: ⟨−∇U_f(p(C)), t(C)⟩ ≤ 1.22v − 0.389e^{−C²/2} < 0 for f ∈ ℰ and L ≥ L_1(C); for a smooth taper, failure is indicated numerically but not proved | constructor B's Remark 6.1 with B1, B2 | hostile audit B: VALID WITH FIXES; see item 2 |
| Remark 6.13 | constants and a heuristic for the exponent 3/2 | — | heuristic; item 9 |

## Version 2: credits
- Theorem D (and Theorem 6.10) is "new as far as we can tell", as in the coordinator's verdict. Hostile audit B screened all 71
  works citing NSV.
- The method is credited to NSV §9.2: the crest of the potential, pinning of Taylor coefficients [NSV07, Lemma 9.5], and the
  flux argument [NSV07, Lemma 9.3]. The paper says that the tentacle lemma is this flux argument, extended to curved strips. The
  paragraph before the proof of Lemma 6.1 compares the proof with NSV Lemma 9.3.
- New ingredients named in the paper: the spiral crest, the coherent-state model function, and the estimates that keep the crest
  under the pinning (Theorem 6.10).
- Provenance inside the project, not in the paper:
  - constructor A: the spiral idea, the tentacle lemma, Proposition 5.2, and the naive Lemma RS;
  - constructor B: the parameters, Lemma C, G1–G5, Lemmas 3.1–3.3, Proposition A, Lemma P, RS′, Lemma 7.1 and Cor. 5.3′;
  - blind reconstruction B: the identity of Lemma 6.7, the parametrisation proof of Lemma 6.1, and the form of the cost bound;
  - hostile audit B: the fixes B1–B5.

## Version 2: fixes applied
- **B1** (Remark 6.12, the gradient at p(C)). The paper does not use 1.72 or 1.79.
  - At y = 0, the identity of Lemma 6.7 gives −∇U_F(p(C)) = (v + Ξ̄)t(C). So both components of ∇U_F(p(C)) are bounded by
    |v + Ξ| ≤ 1.107v + e^{0.02−C²/2}/1.23 ≤ 0.52, and the perturbation changes the drift by at most 1.22ε_h/1.229 ≤ 0.05v.
  - This is stronger than B1, which bounds the normal component by 1.708 and the Euclidean norm by 1.79, with perturbation
    ≤ 0.089v. Both give 1.22v − 0.389e^{−C²/2}.
  - `check_spiral.py` Part D prints both versions. Flagged (item 2).
- **B2** (the claim about the naive lemma). Remark 6.12 is phrased neutrally, as a remark on the naive version of the spiral
  lemma, without reference to internal files.
  - Proved: with s_a = C and the untapered amplitude, the naive version fails.
  - Not proved: for an amplitude that rises smoothly over a fixed length, "the limit of a straight crest, and numerical
    experiments not reported here, suggest that the drift at a fixed distance from the end is then still negative … but we have
    not proved this" (wording of revision 1; version 2 had "numerical experiments and the limit of a straight crest indicate").
- **B3** (rounding in Cor. 5.3′). §6.8 uses log L ≤ log R + log 2 + 1.5·10⁻⁶ ≤ 1.025732 log R, so (log L/log R)^{1/4} ≤ 1.0064.
  As the audit found, 1.026^{1/4} = 1.006438 > 1.0064. The constants 25.436, 25.44 and 26 stand (`check_spiral.py` Part E).
- **B4** (optional). Lemma 6.1 states that 𝒯 is compact, with a proof: 𝒦 is closed and Π is continuous.
- **B5** (cosmetic).
  - (C11) is ε_0 ≤ 10⁻⁴⁰, with ε_0 = T_0 computed at the actual v: log ε_0 = −223.4 at L = 10¹².
  - (C12) uses 3g/2 + 1.5 = a + 1.5.
  - constructor B's scripts are not used; `check_spiral.py` is new.
- **F5**: s_b ≥ s_a + 1 is a hypothesis of Lemma 6.1, proved in Lemma 6.4(e).
- **F6**: Proposition 6.2 and its proof use {ℓ_z ≥ λ}.

## Version 2: items flagged for the version-2 paper audits
1. **Lemma 6.8: the identity combined with constructor B's constants.** This combination is the writer's:
   - |χ| ≤ κ̄′(0.834|σ|³ + σ²/4) on the window, and |χ| ≤ 2.001(1 + d) everywhere;
   - ∫(0.834|σ|³ + σ²/4)e^{0.01|σ|−0.495σ²}dσ = 4.1152 ≤ 4.12;
   - |Ξ| ≤ (4.12κ̄′ + Ω̄)/2.2 ≤ 0.0593v, so the drift is in [0.939v, 1.062v], the push is ≥ 0.998 and |∇U_F| ≤ 1.02.

   Hostile audit B has drift in [0.916v, 1.085v] by constructor B's route; blind B has the drift within 0.0098v of v.
2. **Remark 6.12: rederived constants.**
   - J^tr = ∫_{−C}^∞ e^{−vσ−σ²/2}dσ ∈ [1.243, 2.507] (the lower end is valid for C ≥ 0), so |J| ≥ 1.23;
   - Re(e^{vC+Θ(−C)}/J) ≥ 0.389e^{−C²/2} (0.3938 computed);
   - the other terms of Ξ are at most 0.107v;
   - all components of ∇U_F(p(C)) are at most 0.52, and the perturbation is at most 0.05v.

   The fix B1 has 1.79 and 0.089v instead, with the same conclusion. The remark uses Lemmas 6.5, 6.7 and 6.9 at s_0 = C, outside
   [s_a, s_b]; they are stated for s_0 ∈ [0, L_arm].
3. **Lemma 6.4.**
   - (b): the polynomial identity (θ² + 1)⁵ − (θ² + 2)²θ⁶ = θ⁸ + 6θ⁶ + 10θ⁴ + 5θ² + 1.
   - (d): a sharper per-crossing bound, 3.2R, from arcsin x ≤ (π/3)x on [0, ½]. Constructor B's G4 has 4.74R per window and
     9.5R(R/g + 1) in total. The stated bound 30R(R/g + 1) is the same.
   - (e): injectivity by the angle bound |α| ≤ 0.18.
4. **Lemma 6.5(c).** The layer-cake bound follows constructor B's (F4), with 2.734 for 2 sup Υ (B: 2.74). The last step uses
   δ = d_0 − (g − 1) ∈ [0, ½] instead of the monotonicity of (d + 1)²e^{q(d)}.
5. **Lemma 6.9.**
   - It is stated and proved for every s_0 ∈ [0, L_arm]; constructor B's Lemma P is for z ∈ S.
   - The maximum of G(t) = (1 + t)²e^{0.36t−t²/2} is 3.6350064, so the paper uses 3.6351; constructor B wrote 3.635. The
     lattice sums 27.93 ≤ 28 and 76.58 ≤ 77 are unaffected.
6. **Lemma 6.3.** The monotonicity proofs are rewritten in x = log L. In particular, (C10) uses the logarithmic-derivative bound
   1/(4x) + ½ + 2.002 + 1/x − 9 + 5.04/√x < 0 for the second term.
7. **§8.** Two writer's additions to check:
   - The consequence "such an estimate can hold only with α ≤ 1", argued from Section 6 (|f^♭| ≤ 2.52e^{−vs} on the strip, arcs
     of length ≥ L/5 in {U < −M} with M = ⅓√(L/g) − 1, ρ = L/(5β)).
   - The heuristic "The expected order": the packing statement and the large deviation bound for regions of large area are named
     as unproved.
8. **Corollary 1.1.** The constant C_0 = 10¹⁹ (8.11·10¹⁸ computed) and the ratio statement, which uses the upper bound in (1.2).
9. **Remark 6.13.** The values "about 2.23 and 0.99" for the factors 6 and ½ with the bounds of Theorem 6.10 are not written out.
   The heuristic on the exponent 3/2 and the factor (log R)^{1/4} is labelled as not used.
10. **Expository text.** The overview in §1.3 and the abstract's "we expect that −log P{ℓ_z > R} = R^{3/2+o(1)}", which matches
    §8 ("We expect …, but the following argument is heuristic").
11. **`code/check_spiral.py`** (new). Single-threaded, 40-digit `mpmath`, about 23 s at `nice -n 10`.
    - Part A: (C1)–(C13) at L = 10¹² (the table) and on 6721 values of L up to 10³⁰⁰, all of which pass.
    - Part B: the one-dimensional constants of §§6.3–6.5 (C_χ = 4.1152, G max 3.6350064, lattice bounds 27.93 and 76.58,
      c_t = 0.0761).
    - Part C: Lemmas 6.6 and 6.8 and Theorem 6.10 at the worst values allowed by (C1)–(C13).
    - Part D: Remark 6.12, with both the 0.52 and the 1.79 versions.
    - Part E: Lemma 6.11 and §6.8 (maximum ratio 25.434795 at R = 5·10¹¹; log L/log R ≤ 1.025731378, printed rounded up since
      revision 1, and its fourth root 1.006371688; 4(6 + 1/π)·1.0064·(1 + 2.2·10⁻⁶) = 25.43504; constant 8.11·10¹⁸ for
      2 ≤ R < 5·10¹¹).
    - Parts F and G (evidence only): the identity of Lemma 6.7 by quadrature at L = 10¹² (residual ≤ 1.4·10⁻⁴⁰, |Ξ|/v ≤
      2.3·10⁻⁴), and the Stirling bound (6.6) on a grid.

## Version 2: audits and revision 1
- 2026-12-08 15:13 PT: paper audit 1 of version 2 (`AUDIT_paper_1_v2.md`, md5 35afdc14a13dec6617ff36ca70c7991e): **PASS WITH
  FIXES**. One required fix: the sentence after (T1)–(T3) (main.tex line 596) said that X points "into" S across the long sides,
  while (T2) means "out of". Six optional suggestions on wording. Theorem D, all of Section 6, the bound 0.52 of Remark 6.12,
  Section 8 and Corollary 1.1 confirmed.
- 2026-12-08 15:17 PT: paper audit 2 of version 2 (`AUDIT_paper_2_v2.md`, md5 7cad7226f9c98297287ee047436013e6): **PASS WITH
  FIXES**. Required: R1, the same "into" (also in the results table above); R2, the docstrings of `code/sim_flow.py` and
  `code/check_grid.py` cite Section 6 for the numerics, now Section 7; R3, `code/check_spiral.py` printed the false bound
  1.025731 for log L/log R = 1.0257313772…. Optional suggestions O1–O5. Section 6 re-derived, and the bound 0.52 confirmed.
- 2026-12-08 15:36 PT: **revision 1** (old and new texts with line numbers in `REVISIONS.md`, section "Version 2, revision 1").
  - Required fixes:
    - main.tex line 596: "into" → "out of", with audit 2's parenthetical "(so that backward gradient curves cannot leave S
      there)"; the same correction in the Lemma 6.1 row of the results table above.
    - The two docstrings now cite Section 7.
    - `check_spiral.py`, Part E: log L/log R is printed rounded up (1.025731378), and the paper's constant 1.025732 is tested in
      the code (": True"). The rerun changes only line 88 of `check_spiral.txt`.
  - Optional suggestions adopted, all on wording:
    - line 174 (§1.3): the two costs are "of the same order √g L^{3/2}";
    - line 137 (proof of Corollary 1.1): the constants c, C of (1.2) are named;
    - line 814 (Lemma 6.7): "by Lemma 6.4(b) and its proof, and (C2)";
    - line 889 (Lemma 6.9): ≥ 14 becomes ≥ 13, which follows from (C1);
    - line 970 (Remark 6.12): "choose L_1(C) ≥ 10¹²", and "numerical experiments not reported here" now "suggest" the claim;
    - line 974 (Remark 6.13): "at most 2.23 and at least 0.999", a merge of the texts of audit 1 and audit 2.
  - Not adopted: audit 2's O5 (a sentence on NSV Theorem 1.3; new content, not a correction), the remark in O1 on optimising v
    (it would change the construction), and audit 2's alternative texts for O1 and O4 (audit 1's wording was used).
  - No theorem statement and no proof step changed. Every number that the paper takes from `check_spiral.py` was checked
    against the rerun, with the direction of each bound; none is wrong.
  - Build: four pdflatex passes, clean log, 23 pp., the same metadata. Reruns at `nice -n 10` with at most 2 threads:
    `check_spiral.py` (full, 23 s), `check_constants.py` (full, byte-identical output), `sim_flow.py` with 4·10⁵ curves and Palm
    samples and `check_grid.py` with 10⁵ samples. The two reduced reruns are identical to audit 2's reduced reruns up to the
    timing line and consistent with the committed outputs, which are kept.
  - The flagged items above refer to the audited text of version 2.

## Version 2: status
- **Version 2: FINAL** (2026-12-08 15:49 PT; both version-2 paper audits passed with fixes and both confirmed version 2, revision 1 with PASS: `AUDIT_paper_1_v2.md` and `AUDIT_paper_2_v2.md`, sections "Confirmation round (version 2, revision 1)"; `main.tex` md5 e20ec8df9d1dafe4cf089f5d8d2c8849, `main.pdf` md5 dca6fb2e08963f6475e011c4b2317c2c, 23 pp., commit 9242c6e2). (History:) Version 2, revision 1 was awaiting confirmation by both paper auditors. `main.tex` md5 e20ec8df9d1dafe4cf089f5d8d2c8849,
  `main.pdf` md5 dca6fb2e08963f6475e011c4b2317c2c, 23 pp.
- Version 2 as audited (commit 59151efa): `main.tex` md5 1d483bff8094f3feb099d357083e4177, `main.pdf` md5
  d0a00d64b1ba448952f8fa2ae79f399d, 23 pp.; both paper audits PASS WITH FIXES.
- Version 1 (FINAL) = commit 36e3c214: `main.tex` md5 972f7dc2c8bfabbb0e474534d24360d5, `main.pdf` md5
  3b5a3d8f5a2c2813e9b7292247296212, 13 pp. (the PDF as in acfaa182 and 6b8c0b57; see the note at the top of this part).
- N064 stays PARTIAL, now stronger: 4R − 4 log R − C ≤ Λ(R) ≤ CR^{3/2}(log R)^{1/4}. Open: the superlinear lower side,
  conjecturally Λ(R) = R^{3/2+o(1)}.
- No git command that writes was used. Version 2 changed or added only `main.tex`, `main.pdf`, this file, `code/check_spiral.py`
  and `code/check_spiral.txt`. Revision 1 changed only `main.tex`, `main.pdf`, `code/check_spiral.py`, `code/check_spiral.txt`,
  `code/sim_flow.py`, `code/check_grid.py` and the part "Version 2" of this file, and appended a section to `REVISIONS.md`.
