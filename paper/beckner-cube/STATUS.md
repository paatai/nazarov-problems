# beckner-cube (P117-Q1): paper status

**Title.** Improved Beckner inequalities on the Hamming cube for all exponents between 1 and 2
**Author.** Curated by Paata Ivanisvili
**Files.** `main.tex` (617 lines), `main.pdf` (13 pages, amsart; pdflatex run twice in a fresh directory: identical
label data in both runs, no warnings, no undefined references, no overfull or underfull boxes), `code/` (library
`bc_lib.py`, nine scripts with outputs `.txt`; every file < 8 KB, about 67 KB in total), `REVISIONS.md` (record of the
revision round).
**Status.** **FINAL** (passed two independent paper audits; both confirmed the revised version, see the Audits list).

## Problem addressed
Ivanisvili, Nazarov, Volberg, *Hamming cube and martingales*, C. R. Math. Acad. Sci. Paris 355 (2017), 1072–1076,
Section 4 ("Questions"), first paragraph, p. 1075 (`data/pdf/P117.txt`), quoted verbatim in §1.1. It ends: "We still do
not know how to extend this to the discrete case of functions on the Hamming cube (except for the special case of
p = 3/2, where formula (16) saves the day)." The paper answers this affirmatively for every p ∈ (1,2), with the same
function M_p(x,y) = x^p F_{1/(p−1)}(y/x) as in Gauss space.

## Results (paper numbering; status from `targets/beckner-cube/AUDIT.md`)
| paper | statement | notes | status |
|---|---|---|---|
| Theorem 1.1(a) | two-point inequality 2M_p(x,‖y‖) ≥ Σ_± M_p(x±a, √(a²+‖y±b‖²)) for all N ≥ 1, x ± a ≥ 0, y, b ∈ ℝ^N | Theorem 1(a) | VERIFIED (hostile + blind) |
| Theorem 1.1(b) | E M_p(f,\|∇f\|) ≤ (E f)^p for all n and all f: {−1,1}^n → [0,∞) | Theorem 1(b) | VERIFIED (hostile + blind) |
| Theorem 1.3 (§2) | stochastic criterion: (i) A_M ⪯ 0, (ii) M_y ≤ 0, (iii) τ ↦ M(x,√τ) convex ⇒ two-point inequality | Lemma 2 | VERIFIED |
| Lemmas 3.1–3.4 | Hermite functions on the half-line: recurrences, asymptotics, positivity for ν < 0, largest zero R_k, Turán, monotonicity of t(z) and ψ(z) | Lemma 3 | VERIFIED (known in substance) |
| Lemma 4.1, Props 4.2, 4.3 | boundary behaviour of F_k and M_p; dual function U_k = −c s^{k+1} H_{k+1}(P/s); (i)–(iii) for M_p, A_{M_p} of rank one | §4 (i)–(iii) | VERIFIED |
| Corollary 1.2(a) | cube Beckner inequality with the improvement (outer inequality not claimed new) | Corollary 4 | VERIFIED |
| Corollary 1.2(b) | H_k'(R_k)^{p−1}(E f^p − (E f)^p) ≤ E\|∇f\|^p, f ≥ 0 | suggested by the hostile audit; new point is the constant (with s_{p'}^p it holds for all real f by [INV17, Thm 1.1]) | VALID (blind check 2; both paper audits) |
| Remark 5.3 | edge-isoperimetric consequence of 1.2(b) | now labelled an illustration, weaker than known results: [INV17, Thm 1.1] for 2·1_A − 1 (better at μ = 1/2) and sharp bounds [BIM27, DIR26, DIRX26] | VALID (blind check 2; both paper audits); wording revised |
| Corollary 1.4 | p = 3/2 for real-valued f, from Theorem 1.3 with J = ℝ (not new; "another proof") | credited to [IV20], [INV17, INV18], [NR23] | VALID (blind check 2; both paper audits) |
| Lemma 6.1, Prop 6.2 | for p < 3/2 the exact dual U_k violates the main inequality [INV17, (11)] near every point | Proposition 5 | hostile VALID; full proof checked by the paper writer |
| Remark 6.3 | 3/2 < p < 2: the local obstruction disappears; possible second proof via [INV17, Thm 2.3] | Remark 7.3 | not verified: stated **without claim** |
| Remark 6.4 | p > 2: (iii) fails and the cube inequality fails for 2 < p < 9/4 already for n = 1 | Remark 6 | hostile VALID; labelled "sketch"; expansions re-derived by hand and checked symbolically |

Novelty is stated as "as far as we can tell": Theorem 1.1 and Corollary 1.2(b) for p ≠ 3/2 (for 1.2(b): the constant
H_k'(R_k)^{p−1}); Theorem 1.3 "as a general criterion" for b ≠ 0. For Re(x+iy)^{3/2} the conclusion of Theorem 1.3 is a
known two-point inequality, whose case N = 1 has a short direct proof in Nayar–Rutkowski [NR23, Lemma 1]. Only pp.
291–292 of [NR23] were accessible (no arXiv version, not open access); its proof section could not be read, hence the
cautious wording (details in `REVISIONS.md`, Section 1).
Attributions: the case b = 0 of Theorem 1.3 is the Barthe–Maurey lemma ([INV18, Lemma A.4], after Davis); Lemmas 3.1–3.4
are known in substance ([IV17, Lemmas 7, 8, Corollary 10]; the Turán inequality is [IV17, Lemma 8] = Lemma 2 of
arXiv:1606.08500, after Madhava Rao–Thiruvenkatachar); Corollary 1.4 is credited to [IV20] (computer assisted),
[INV17, INV18] (duality) and [NR23] (short direct proof); the paper calls the proof via Theorem 1.3 "another proof,
without duality and without computer assistance".

## Contents
1. Introduction: Beckner's inequality and the Ivanisvili–Volberg improvement in Gauss space; cube normalization of [INV17];
   verbatim quotation of the question with its location; H_ν(x) = E Re(x+iY)^ν, F_k, M_p; Theorem 1.1, Corollary 1.2
   (with the qualified comparison with [INV17, Thm 1.1]: larger constant for f ≥ 0, not stronger in general), Theorem
   1.3, Corollary 1.4 (credited to [IV20], [INV17, INV18], [NR23]); idea of the proof and related work (quotation from
   arXiv:1608.04021 that the case b ≠ 0 "creates difficulty [...]"; a 2026 preprint with a different Gaussian improvement
   for 4/3 ≤ p < 2); novelty; organization.
2. Proof of Theorem 1.3: reduction to N = 1 ([INV18, Cor. 2.3]); shift s_0 > 0; supermartingale
   g(B_t, t) = M(x + B_t, √((y + (b/a)B_t)² + s_0 + t)) with the drift identity (2.3); exit time from (−a, a) and E τ = a²;
   symmetry of the exit distribution and Jensen's inequality. Remark 2.1: necessity of (i) and of (ii) (already for
   N = 1); relation to Barthe–Maurey; (iii) cannot simply be dropped (citing the sketch in Remark 6.4).
3. Hermite functions: Lemma 3.1 (recurrences, Hermite equation, asymptotics to O(x^{−6}), Gamma-integral positivity for
   ν < 0, identification with [IV17]); Lemma 3.2 (largest zero R_k > 0; H_{k−1}, H_{k−2}, H_{k−3} > 0 on [R_k, ∞));
   Lemma 3.3 (Turán identities; T_k, T_{k−1} > 0 on [R_k, ∞)); Lemma 3.4 (t(z) decreasing bijection; ψ increasing, < 1).
4. The function M_p: constants C = (k/(k+1))^k, c = C/(k+1); Lemma 4.1 (F_k' = −p H_k^{−1/k}; boundary behaviour; continuity
   of M_p on [0,∞)²); Prop. 4.2 (derivatives of U_k, backward heat equation U_PP + U_s/s = 0, Ψ = (−U_P, U_s) a
   diffeomorphism, ∇M_p = (P, −s)); Prop. 4.3 (A_{M_p} = v vᵀ/(U_PP det DΨ), (ii), (iii)); Remark 4.4 (relation to [IV17];
   p = 3/2).
5. Proofs: Lemma 5.1 (tensorization [INV17, Thm 1.4], with proof); Theorem 1.1; Lemma 5.2 (F_k ≥ 1 − p(p−1)t²/2 and
   F_k ≥ 1 − κ_p t^p); Corollary 1.2; Remark 5.3 (an illustration only: compared with [INV17, Thm 1.1] applied to
   2·1_A − 1 and with the sharp edge-isoperimetric inequalities of [BIM27, DIR26, DIRX26]); Corollary 1.4.
6. Duality method and p > 2: the main inequality [INV17, (11)]; Lemma 6.1 (fourth-order expansion for solutions of
   V_PP + V_s/s = 0); Prop. 6.2; Remark 6.3 (no claim); Remark 6.4 (sketch, with the intermediate expansions).
7. Numerical evidence (explicitly not used in the proofs): list of the nine scripts; Table 1 (R_k, κ_p, H_k'(R_k)^{p−1},
   s_{p'}^p for ten values of p; ratio strictly decreasing on a 101-point grid, from 99.4 to 1.0008).
Acknowledgments (the required sentence, last line before the bibliography); bibliography (14 entries).

## Code (`code/`, run as `python3 -B name.py > name.txt`; shared library `bc_lib.py`)
| script | runtime | result |
|---|---|---|
| `check_hermite.py` | ≈ 37 s | three evaluations of H_ν agree to ≈ 10⁻⁴⁰ (Kummer formula, quadrature of the definition, Tricomi function); Gamma integral for ν < 0 to 8·10⁻³⁶; recurrences and Hermite equation to 8·10⁻⁴⁰; asymptotic coefficient of x^{−6} consistent; sign facts of Lemmas 3.2–3.4 on grids for nine p; closed forms for k = 2, 3, 4, 5; F_2(t) = Re(1+it)^{3/2} to 10⁻³⁴ |
| `check_conditions.py` | ≈ 22 s | eleven p ∈ [1.02, 1.98], y ∈ [10⁻³, 10³]: finite-difference gradient and Hessian match Prop. 4.2(c) and the formula for ∇²M_p in the proof of Prop. 4.3 (relative differences ≤ 4·10⁻²⁶ and ≤ 2·10⁻¹²); A_{M_p} (from finite differences) has one negative eigenvalue and the other is ≤ 1.3·10⁻¹⁸ times it in modulus; M_y < 0; convexity of τ ↦ M_p(1, √τ) |
| `check_two_point.py` | ≈ 25 s (6 processes) | 11 275 evaluations of (1.6) (N = 1, 2, 3; random and special configurations): 0 violations; deficit along the null direction of A_{M_p} is of order ε⁴ with a positive stable coefficient |
| `check_cube.py` | ≈ 24 s (6 processes) | 2 200 nonconstant f ≥ 0 on cubes with n ≤ 5 (uniform, log-normal, with zeros, near-constant, Boolean): largest relative value of E M_p(f,\|∇f\|) − (E f)^p is −2.309·10⁻²⁰ (−2.307·10⁻²⁰ before the guard-digit fix); ratios in (1.8), (1.9) below 1 (largest 0.98) |
| `check_three_halves.py` | ≈ 2 s | Re(x+iy)^{3/2}: (i)–(iii) on a grid with x ∈ [−3, 3]; 6 000 two-point tests with x, a ∈ ℝ; 1 500 real-valued cube functions: no violation |
| `check_duality.py` | ≈ 2 s | deficit of [INV17, (11)] for U_k divided by a⁴ equals (1/6)∂_P⁴U_k to seven digits; negative for p < 3/2, positive for p > 3/2, ≤ 1.2·10⁻³⁸ for p = 3/2 |
| `check_p_gt_2.py` | ≈ 7 s | sympy confirms all expansions of Remark 6.4 (in z and in t; coefficient p(p−1)(p−2)(9−4p)/12 of a⁴); numerics agree (e.g. 0.01155 at p = 2.1; sign change between 2.24 and 2.26); concavity for p ∈ {2.05, 2.1, 2.2, 2.24} |
| `ito_drift.py` | ≈ 1 s | sympy: drift identity (2.3) holds for a generic C² function |
| `compare_constants.py` | ≈ 21 s | Table 1; ratio H_k'(R_k)^{p−1}/s_{p'}^p > 1 and strictly decreasing on p = 1.01, …, 1.99, 1.995, 1.999 (99.41 → 1.0008); indicator sets: at μ = 1/2 the bound from [INV17, Thm 1.1] (2·1_A − 1) beats Remark 5.3 at every grid p, the bound of Remark 5.3 wins for small μ; crossover μ_* = 0.25026 at p = 3/2 |

All outputs were regenerated on 2026-12-06 (revision round, after the guard-digit fix in `bc_lib.H_pcfd` suggested
by paper audit 2) from the final scripts; all nine exit with status 0 and empty stderr. Changes against the audited
outputs: only `check_cube` (fourth digit of the maximum), `check_duality` (noise-level values at p = 3/2) and the
extended `compare_constants`.

## Checks made by the paper writer
- Citations compared with the sources: [INV17] (`data/pdf/P117.txt`): the quotation, (8), (11), (12), (16), Theorems 1.4
  and 2.3, and the attribution of the cube inequality E f^{3/2} − (E f)^{3/2} ≤ (3/8) E f^{−1/2}\|∇f\|² to Beckner;
  [INV18] (`data/pdf/P120.txt`, `data/src/P120/`): (29), (33), (34)–(35), Corollary 2.3, Lemma A.4, Proposition 3.3;
  [IV17] (published version): (2), (5)–(6), Theorem 1, Proposition 2, (11), Corollary 3, (14), (17), (29), Lemmas 7, 8,
  Corollary 10, Sections 1.2 and 2.2; [IV20] (arXiv:1608.04021): the quoted sentence on b ≠ 0 and "Our proof is computer
  assisted".
- Re-derived by hand: all identities of Sections 3–4 (derivatives of U_k, det DΨ, the Legendre relations, the rank-one
  form of A_{M_p}, the formula for s/y), the drift identity (2.3), the coefficients in Lemma 6.1, and the expansions of
  Remark 6.4.
- Deviations from the notes: published numbering of [IV17] is used (Proposition 2 = Proposition 1 of the arXiv version;
  Lemma 8 = Lemma 2 of the arXiv version). Theorem 1.3 is stated for a general closed interval J (the notes' remark (b)
  on Lemma 2 says the proof works verbatim) and is used with J = [0,∞) and J = ℝ. The p = 3/2 corollary and Corollary
  1.2(b) are additions to the verified list (see the table above).
- Hygiene: the required acknowledgment sentence is the last line before the bibliography and appears nowhere else; PDF
  metadata contains only title and author (creator and producer empty); no third-party sources saved; no file > 1 MB.
- Revision round (2026-12-06): [NR23] pp. 291–292 read (statements of its Lemmas 1–2, introduction, reference list);
  [IV17, Lemmas 7, 8] re-read in the published text; [INV17] (10)–(12) and Theorem 1.1 and the [INV18] footnote on
  p. 8 checked in `data/pdf/`; the main theorems of [BIM27], [DIR26], [DIRX26] read in their arXiv sources and the
  journal data of [BIM27] checked on the journal's page (all downloads kept in `/tmp`).

## Unresolved
- Revisions applied (see `REVISIONS.md`) and confirmed by both auditors: **FINAL**.
- The proof section of [NR23] (pp. 292–296) could not be accessed; the novelty claim for Theorem 1.3 is therefore
  phrased cautiously ("as far as we can tell, new as a general criterion for b ≠ 0").
- Remark 6.3 (a possible second proof for 3/2 < p < 2 through the duality theorem of [INV17]) is not verified and carries
  no claim. Remark 6.4 (p > 2) is a sketch and not part of the main results.
- Optimality of the constant H_k'(R_k)^{p−1} in Corollary 1.2(b) on the cube is not addressed (now said in the paper).

## Audits (2026-12-06 11:47 PT)
- Paper audit 1 (bc-1bbbf66a…) and paper audit 2 (bc-c9553ec6…) launched.
- Blind check (level 1) of the three statements beyond the verified list — Corollary 1.2(b) with Remark 5.3, Corollary 1.4, Proposition 6.2 —
  launched (bc-c3345a89…, `targets/beckner-cube/blind_reconstruction_2.md`). Any item that fails it is removed or relabelled before the paper
  can become final.
- 2026-12-06 12:15 PT: blind check of Corollary 1.2(b) with Remark 5.3, Corollary 1.4 and Proposition 6.2: all VALID. For the revision round:
  qualify the comparison of H_k'(R_k)^{p−1} with s_{p'}^p (for indicators at μ = 1/2 the [INV17] bound is better: ≈ 0.773 vs ≈ 0.586 at p = 3/2).
- 2026-12-06 12:16 PT: paper audit 1: PASS WITH MINOR REVISIONS (cite Nayar–Rutkowski 2023 and reword the 'direct proof' claims for p = 3/2;
  Remark 5.3 weaker than known sharp isoperimetric inequalities — say so or delete; mark the cut in the [IV20] quote; fix 'interlacing' for
  [IV17, Lemma 7]; \texorpdfstring in two section titles). Revisions to be applied together with audit 2's list.
- 2026-12-06 14:09 PT: paper audit 2: PASS WITH MINOR REVISIONS (no errors; 6,720 two-point and 6,735 cube tests clean). Required: cite Nayar–Rutkowski
  2023 (earlier short direct proof of the p = 3/2 case), reword the abstract and 'direct proof' lines, check their text before claiming Theorem 1.3 new
  for b ≠ 0; [IV17, Lemma 7] states monotonicity of zeros, not interlacing. Writer resumed with both lists plus the comparison caveat.
- 2026-12-06 14:30 PT: **revisions applied, awaiting confirmation by both auditors.** All required changes of both audits (R1–R5 of audit 1,
  R1–R2 of audit 2) and the comparison caveat are applied; optional suggestions applied except audit 1 O7 (and O5 only in part).
  [NR23]: only pp. 291–292 accessible; its Lemma 1 is the N = 1 two-point inequality for Re(x+iy)^{3/2} with b ≠ 0, proved
  "directly"; no sign of a general or stochastic criterion in the readable pages or its 3 references; Theorem 1.3 now claimed
  new only "as a general criterion", cautiously. Remark 5.3 kept as an illustration with the [INV17] comparison and [BIM27, DIR26,
  DIRX26]. 13 pages; two pdflatex runs from scratch give a clean log. Full record in `REVISIONS.md`.
- 2026-12-06 14:31 PT: revisions applied (REVISIONS.md; 13 pp.; Nayar–Rutkowski cited — their Lemma 1 is the N = 1 two-point inequality for p = 3/2
  with b ≠ 0, so Theorem 1.3 is claimed new only as a general criterion; Remark 5.3 now an illustration with the [INV17] comparison). Confirmations
  requested from audit 1 (bc-1bbbf66a…) and audit 2 (bc-c9553ec6…).
- 2026-12-06 14:44 PT: audit 1 re-review: **PASS** (all five items fixed; novelty wording 'new as a general criterion' accurate). Awaiting audit 2.
- 2026-12-06 14:46 PT: audit 2 re-review: **PASS** (the [NR23] preview confirms its Lemma 1 is exactly the N = 1 case; scripts byte-identical).
  **FINAL**: both paper audits PASS on the current version (13 pp.).

**Acknowledgments (22 December 2026, 21:59 PT).** The earlier acknowledgment sentence is replaced by the standard one. Nothing else changed: the texts of the old and the new PDF were compared word by word. `main.tex` md5 b1853bd782a79721fb8db918881a7f90 (before: a45f1e09fccacb73f055a36c84d09884), `main.pdf` 13 pages, md5 9d6dd01a440e8c1f5b6fed2ef694e66c (before: d436966fc5ff7b8cf195896455cae4cc); four runs, clean log. Checksums further up belong to earlier versions. The paper stays FINAL.
