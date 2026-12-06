# gradient-curve-tail (P037-Q2): paper status

**Title.** Tails of the length of the gradient curve to the sink for the Gaussian entire function potential
**Author.** Curated by Paata Ivanisvili
**Files.** `main.tex` (601 lines), `main.pdf` (12 pages, amsart; pdflatex run three times, no warnings, no undefined
references, no overfull boxes), `code/` (two scripts with their outputs, every file < 20 KB).
**Status.** Draft complete (2026-12-06 12:10 PT). **Awaiting two independent paper audits.**

## Problem addressed
Nazarov, Sodin, Volberg, *Transportation to random zeroes by the gradient flow*, GAFA 17 (2007), Section 12.2
("Length of the gradient curve and the travel time"), Question 12.2, pages 49–50 of arXiv:math/0510654v3. Section 1.1
quotes the whole subsection verbatim (both paragraphs, including the travel-time remark):
"Find the order of decay of the tails P{ℓ_z > R} as R → ∞." The order of decay **remains open**; the paper proves
the window 4R − 4 log R − log(1.5·10⁶) ≤ Λ(R) := −log P{ℓ_z > R} ≤ C_0 R^{8/5} for R ≥ 1.

## Results
| | statement | where |
|---|---|---|
| Theorem 1 | P(ℓ_z > R) ≤ C R⁴ e^{−4R} for R ≥ 1, C = 1.5·10⁶ | §5 |
| Corollary 1.1 | the window above; the upper side is NSV Thm 1.5 (lower bound) via ℓ_z ≥ \|z − a_z\| | §1.2 |
| Theorem 2(a) | P(τ_z > t) = e^{−2t} (stated in NSV §12.2; proof included and attributed, with the CPPR/HPZ analogues) | §3 |
| Theorem 2(b) | τ_0 is independent of every Borel phase-invariant function of T_{a_0}f, i.e. of the landscape U(a_0 + ·) seen from the sink | §3 |
| Proposition 3 | E ℓ_z = π/4 and E τ_z = 1/2 (planar analogue of HPZ21, (1.8) and Prop. 6) | §3 |
| Proposition 5.1 | warm-up: P(ℓ_z > R) ≤ C′ R e^{−2R}, C′ = e²(C_1 + 2) ≤ 1.1·10⁵ | §5 |
| Lemma 4.6 | P(Dep(a_0) > K) ≤ 14620 e^{−2K} for K ≥ 0 | §4 |

Novelty is stated as "new as far as we can tell" for Theorem 2(b), Theorem 1 and the lower bound in Corollary 1.1.

## Contents
1. Introduction: GEF, NSV Theorems 1.2 and 1.5, verbatim quotation of §12.2 with its location, definitions of
   τ_z, ℓ_z and Λ(R); Theorem 1, Corollary 1.1, Theorem 2, Proposition 3; novelty and related work; ideas (Cauchy–Schwarz,
   terminal disc, Palm law, why the rate is min_x(2x + 2R²/x) = 4R); organization.
2. Preliminaries: T_w; gradient curves, basins, travel time and length; the almost sure set 𝒫 of [Iva, §6.2]
   ((P1) = [Iva, Prop. 4.1], (P2) = NSV Thm 1.2); covariance (2.2); Lemma 2.1 (continuity of the flow, Borel versions of
   a_z, τ_z, ℓ_z); Lemma 2.2 = [Iva, Lemma 6.2] (mass transport); Proposition 2.3 = [Iva, Prop. 6.3] (law seen from the sink).
3. The travel time: Lemma 3.1 (Liouville identity in each basin, area of {τ > t} equals πe^{−2t}); proof of Theorem 2
   (mass transport, π–λ theorem); Lemma 3.2 (push-forward identity); proof of Proposition 3; Remark 3.3.
4. The depth of the sink: Lemma 4.1 (Cauchy–Schwarz: λ² ≤ Δτ·ΔU); §4.2 gives the explicit definitions of the cone
   condition C(a,ρ) (angle between ∇U and z − a at most π/3), the cone radius ρ(a) = largest 2^{−j} ≤ 1/2 with C(a,2^{−j}),
   and the depth Dep(a) = −min_{|z−a|=ρ(a)} U; Lemma 4.2 (terminal disc: ρ > 0, curves entering the disc terminate at a
   after length ≤ 1, radial monotonicity, ℓ_z ≤ √(τ_z (U(z) + Dep(a))_+) + 1); Lemma 4.3 (Borel, phase invariant);
   Lemma 4.4 (Kac–Rice formula with weight φ(T_a f), full proof); Corollary 4.5 (T_{a_0}f has the law of f^{(0)} with
   size-biased |ξ_1|²); Lemma 4.6 (depth tail).
5. Proof of Theorem 1: (5.1), Proposition 5.1 (rate 2 by a union bound), inclusion (5.3), product formula from
   Theorem 2(b), bound (5.4), constants (monotonicity proved analytically); Remark 5.2 (the exponent 4 is the limit of
   this route; the converse is conditional on an unproved lower bound for the depth tail, and the heuristic is labelled);
   Remark 5.3 (constants; the bound is trivial for R ≤ 5).
6. Numerical evidence, explicitly not used in proofs: 8·10⁶ curves and 8·10⁶ Palm samples; law of τ_0, E ℓ_0,
   independence tests, law at the sink, Table 1 (tails of ℓ_0, |a_0|, Dep).
7. The remaining gap: where the method stops; a length version of NSV Theorem 4.3 for gradient curves as the apparent
   missing step ("we have not checked the details"); upper side from NSV §9; no conjecture.

## Code (`code/`)
| script | output | runtime | result |
|---|---|---|---|
| `sim_flow.py` (`python3 sim_flow.py 8000000 8000000 > sim_flow.txt`) | `sim_flow.txt` | 14 min 22 s (8 threads) | all 8·10⁶ curves reach a sink, max \|Z\| = 3.25; τ_0: mean 0.50011, variance 0.25015, KS p = 0.53 against Exp(2); E ℓ_0 = 0.78546 ± 0.00013 (π/4 = 0.78540); \|corr(τ_0, ·)\| ≤ 2·10⁻⁴ for Dep, ρ, \|(T_{a_0}f)′(0)\|², χ² p = 0.65 and 0.25; \|(T_{a_0}f)′(0)\|² KS p = 0.85 against Gamma(2,1); Dep(a_0) against Palm Dep(0): KS p = 0.56; e^{2K} P(Dep > K) between 3.2 and 5.6 for K = 1..7; inequality (5.1) never violated |
| `check_constants.py` | `check_constants.txt` | ≈ 1 s | Part A: C_1 (half-sum 14617.99955 ≤ 14620); Part B: C′ = 108042.78; Part C: 2e⁴C_1/log 3 = 1453151.33, sup of the remaining factor 1.6301 at R = 3, so C = 1.5·10⁶ works; Part D: π/4; Part E: truncation error ≤ 8.1·10⁻¹⁷ e^{\|z\|²/2} for \|z\| ≤ 7.5 |

Script labels use the paper's numbering. A preliminary run with 4·10⁶ curves gave p = 0.052 for the comparison of
Dep(a_0) with the Palm model; the final run, whose first batches are those samples, gives p = 0.56.

## Scope decisions and checks
- Included only the verified material: Theorem 2(a) (known; proof given and attributed), Theorem 2(b) (Lemma I of the
  target notes), Cauchy–Schwarz, terminal disc with explicit ρ(a) and Dep(a), Kac–Rice/Palm formula, law of the sink,
  depth tail, Theorem 1, window, limit remark, rate-2 warm-up, Proposition 3.
- Excluded (numbering of the target notes): the constructor's Remark (b) (false), the Prop. 3 reduction, Lemma 5.1,
  Prop. 5.2, Lemma RS, Lemma SL, Cor. 3.1, Cor. 5.3, Conjecture 4.1, the R^{3/2} claim, and every conditional or
  heuristic statement except the clearly labelled parts of Remark 5.2 and the discussion in Section 7.
- Constants re-derived by hand and by `check_constants.py`; the monotonicity used in the proof of Theorem 1 is proved
  analytically in the text, not only checked on a grid.
- Citations checked against the sources: NSV (Thms 1.2, 1.4, 1.5, 4.3, Lemma 7.2, Prop. 8.2, §§8.1, 8.2, 9,
  Lemmas 2.4–2.6; §12.2 text compared with `data/src/P037/section12.tex`, pages from `data/pdf/P037.txt`); CPPR10a §4;
  CPPR10b Lemmas 4.1, 4.2; HPZ21 Lemma 12, (1.8), Prop. 6; AW09 Thm 6.4; [Iva] (Lemmas 2.1, 2.2, 6.1, 6.2, Props 4.1, 6.3,
  §§2.1, 2.3, 6.1, 6.2, (N2)) against `paper/gef-basins/main.tex`; [Iva2, §7] against `paper/basin-tails/main.tex`.
- Hygiene: author line, PDF metadata (title and author only; creator and producer empty) and companion citations as in
  `paper/basin-tails/main.tex`; the required acknowledgment sentence is the last line before the bibliography and
  appears nowhere else; no third-party sources saved in the repository; no git commands that write.

## Unresolved
- The order of decay in Question 12.2: the gap is between 4R − 4 log R and R^{8/5} in the exponent.
- Whether P(Dep(a_0) > K) is of exact order e^{−2K} (numerically supported; not proved; only needed for Remark 5.2).
- Paper audits 1 and 2: not yet run.

## Audits
- 2026-12-06 12:12 PT: paper audit 1 (bc-97bb028e…) and paper audit 2 (bc-1fcf428e…) launched.
- 2026-12-06 12:39 PT: paper audit 1: PASS WITH MINOR REVISIONS (R1–R4: soften the unproved lower bound P{Dep > K} ≳ e^{−2K} in the abstract,
  §1.3, Remark 5.2's title and §7, or add a proof; R5: [AW09, Thm 6.4] allows weights depending on the whole function — fix the reason given for
  proving Lemma 4.4; R6: credit the time-plus-Cauchy–Schwarz mechanism to NSV Prop. 8.2 and CPPR10b §4). To be applied with audit 2's list.
- 2026-12-06 13:42 PT: paper audit 2: PASS WITH MINOR REVISIONS (required: abstract 'tail at most 14620 e^{−2K}'; seven optional suggestions;
  independent 6·10⁶-curve simulation agrees). Writer resumed with both lists.
