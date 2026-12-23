# Status — paper/small-order-argument

- Target: small-order-argument (P031-Q1, problem N061). Nazarov and Sodin, "Coarse equidistribution of the argument of entire
  functions of finite order", Mat. Fiz. Anal. Geom. 11 (2004), 492–506, arXiv:math/0410341, §1 right after Theorem 1.1 (p. 2 of
  arXiv v1; `data/src/P031/main.tex`, lines 79–94): "Plausibly, the statement of Theorem 1.1 can be complemented by κ(ρ) → 1 as ρ → 0".
  **Answered affirmatively, with a linear rate: κ*(ρ) ≥ 1 − 86ρ.** The true order of 1 − κ*(ρ) remains open (Problem 1.5).
- Paper: `main.tex` / `main.pdf`, **13 pp.** (12 pp. before the revision), "On the coarse equidistribution of the argument of
  entire functions of small order", author line "Curated by Paata Ivanisvili" (PDF Author set to the same, Creator and Producer
  empty). Three pdflatex passes: no warnings, no undefined references, no overfull boxes. Auxiliary files removed with
  `latexmk -c`.
- Revised after both paper audits; every change, with what each auditor asked, is listed in `REVISIONS.md`.

## Contents and status of the results
| Item | Statement | Status |
|---|---|---|
| Thm. A (§1, proof §4) | f entire of order ρ < 1, ε > 0: arbitrarily large r with Area({arg f ∈ Ω} ∩ rD) ≥ (1 − C_Aρ − ε)\|Ω\|r²/2 for all measurable Ω ⊂ T simultaneously, C_A = 85.1856… < 85.19; two-sided sector bound (1.3) via the complement | verified (`targets/small-order-argument/AUDIT.md`: hostile audit and blind reconstruction) |
| Cor. 1.2 | κ*(ρ) ≥ 1 − C_Aρ > 1 − 86ρ, so κ*(ρ) → 1 as ρ → 0 | verified |
| Cor. 1.3 | order zero: (1 − ε)α/2π ≤ A(r,S,f) ≤ α/2π + ε for all sectors; multiplicative, strengthens NS04 Thm. 1.2 | verified |
| Cor. 1.4 | NS04 Thm. 1.1 holds with κ(ρ) = 1 − 86ρ for ρ < 1/86 | verified |
| Lemmas 2.1–2.3 | genus-0 factorization with Jensen applied to g = f/z^m, i.e. to n − m; smoothed counting function H, φ = log H(e^u), with (H3) stated as the identity H(t) = m + Σ_k min{1, t/\|a_k\|}; measurability of {arg f ∈ Ω} and Borel measurability of s ↦ X(s) | verified; audit fixes F2, F4 applied; (H3) identity and one-line proof added in the revision (paper audit 1 O7) |
| Lemma 3.1 | counting with bounded variation (Koksma type), parts (a)–(c), full proof | verified |
| Lemma 3.2 | per-circle lemma, δ = μ/η + 2μ/(1−η−β) + 12ημ/(1−η−β)² + V₀/λ², full proof in six steps | verified; fixes F1 (full-circle case), F5 (V₀/λ²), F6 (variation of the far series) applied |
| Prop. 3.4 | sharpness of the order μ on one circle: m zeros at 0 and M aligned zeros at (1−d)e^{iθ_j} give liminf_{d→0}(1 − X(1)) ≥ μ/(2+μ) | new in the revision (paper audit 1 R4/O10, paper audit 2 R2); full proof; confirmed by both auditors and by a blind check (see below) |
| Lemma 4.1, §4.3 | good circles; averaging over log r with weight 2e^{−2u} | verified |
| Thm. B (§5) | 1 − κ*(ρ) ≥ c₀(ρ) > 0 for every ρ ∈ (0,1), and ≥ exp(−3.85/ρ − 3.5) for 0 < ρ ≤ 1/2 (Fryntov-type function tested on the complement of a thin sector) | verified; κ* < 1 credited as implicit in NS04 (§1.4, Remark 5.3(ii)); only the explicit bound is claimed new, as elementary |
| Remark 5.3 | openings ≤ π; NS04's example for ρ > 1/2; T = e^{1/ρ} nearly optimizes the bound of this argument (limit constant 3.8387…); for T = 10, ρ = 1/2 the flat discs are much larger than the discs D_k of the proof | — |
| §6 | numerics, Table 1, from exact bin masses of the piecewise linear interpolant (regular configurations: deficiency < 10⁻⁴) | evidence only |
| §7 | the rate between e^{−3.85/ρ−3.5} and 86ρ; ρ² heuristic labelled "Nothing in this section is proved"; two missing lemmas | heuristic, no claim; the reconstruction's constant 43 is not claimed |

Audit items of `audit_hostile.md`: F1 Lemma 3.2 Step 6; F2 Lemma 2.3; F3 abstract, Thm. A and (4.1); F4 Lemma 2.1; F5 Lemma 3.2 and
Remark 3.3(i); F6 after (3.7); F7 Edrei [Ed] cited for Pólya peaks in §1.4, where the choice of r_δ in NS04 §4 is discussed, and
NS04's ρ > 1/2 example in §1.4 and Remark 5.3(ii); F8 configurations renamed in `code/percircle.py`. The forward-peak variant
(§6 of `constructor_A.md`) is not needed and is not included.

Novelty statement: "As far as we can tell" new (§1.4); zbMATH Open (ci:1076.30031) lists no works citing NS04, and a second citation
index gave none.

## code/
All files are < 1 MB; every output is `.txt`. Nothing in `code/` is used in the proofs.
- `check_constants.py` → `check_constants.txt`: the constants (4.1) in exact rational arithmetic (C₁ = 13782050/912247,
  C₂ = 334800/130321) and 40-digit logarithms, C_A = 85.18568 < 85.19; minimum of C_A over (K, μ₀, η) ≈ 85.13; Γ(e^{1/ρ}, ρ) by
  closed form and by series for 14 values of ρ ∈ [0.001, 1/2], the bounds on Γ and the final inequality of the proof of Thm. B
  (smallest margin 0.3175); numerical c₀(ρ) for Remark 5.3(iii).
- `thmB_check.py` → `thmB_check.txt`: max of log|P| on ∂D_k against the bound in the proof of Lemma 5.2 for (T, ρ) = (10, 0.5),
  (10, 0.3), (6, 0.8), (e⁴, 0.25), k ≤ 6; all pass; truncation tail ≤ 2.83e−27.
- `percircle.py` → `percircle.txt`: observed deficiency δ_obs, from the exact masses of B bins under the piecewise linear
  interpolant of the branch, against δ of Lemma 3.2 (K = 9, η = 0.14) for regular, equispaced and cluster configurations;
  values for (J, B), (2J, B) and (2J, 4096); doubling J changes δ_obs by ≤ 3.0e−7; 0 violations. Regular: 1.6e−7 to 5.6e−5.
- `aligned.py` → `aligned.txt`: the polynomials f_d of Proposition 3.4 (L = 5), same estimator; for d = 1e−4 the deficiency is
  within 0.004 of μ/(2+μ); doubling J changes δ_obs by ≤ 1.0e−7.
- `flat_discs.py` → `flat_discs.txt`: for T = 10, ρ = 1/2, the largest relative radii of discs around T^k with
  |P| < sin(π/128): 0.4320, 0.3873, 0.3603 for k = 3, 4, 5, against e^{−Γ} = 0.0606 (Remark 5.3(iii)).
- `cage.py` → `cage.txt`: the "cage" of zeros of §7 (oscillation of arg f 4e−8 for (4000, 0.1), at rounding level for
  (16000, 0.05)).

## Status
**FINAL**: both paper audits PASS on the current version (13 pp.; re-reviews 2026-12-06 14:57 and 14:58 PT, see Audits below).

## Audits
- 2026-12-06 13:18 PT: paper audit 1 (bc-233517cb…) and paper audit 2 (bc-c4e079c9…) launched.
- 2026-12-06 13:44 PT: paper audit 1: PASS WITH MINOR REVISIONS (C_A recomputes to 85.18568; quotation verbatim). Required: 'non-constant' in the
  abstract; §1.3: only the middle-zero part has O(M) monotone pieces; §1.3: only the logarithm of n(Ks)/n(s/K) averages to O(ρ log K); Remark 3.3(iii)
  'cannot be improved' rests on numerics — reword or prove. Optional C_A ≈ 67.4 via (H3) NOT adopted (unverified). To be applied with audit 2's list.
- 2026-12-06 14:10 PT: paper audit 2: PASS WITH MINOR REVISIONS (R1: Table 1 regular/cluster deficiencies are histogram noise — recompute with exact
  bin masses; R2: prove or label as numerical the sharpness claim of Remark 3.3(iii)). Writer resumed with both lists.
- 2026-12-06 14:40 PT: revisions applied (`REVISIONS.md`). All required changes of both audits: 'non-constant' in the abstract; §1.3 corrected
  (and it now says that only logarithms are averaged, which is what Lemma 4.1 and §4.3 do); sharpness on one circle proved as the new Proposition 3.4
  (liminf (1 − X(1)) ≥ μ/(2+μ)); Table 1, §6 and §7 recomputed with exact bin masses (regular deficiencies < 1e−4, "more than 9000 times smaller than
  μ"). Optional items adopted except audit 1 O1 (C_A ≈ 67.4; C_A ≈ 85.19 and κ* ≥ 1 − 86ρ kept, as instructed) and O9; audit 2 O6 only in part
  (flat-disc radii recomputed, area fractions not used). New references [MR], [ZK]. 13 pp.; clean log. Awaiting confirmation by both auditors.
- 2026-12-06 14:42 PT: revisions applied (REVISIONS.md; 13 pp.). NEW: Proposition 3.4 (proof of the one-circle sharpness claim). Blind check of
  Proposition 3.4 launched (bc-28f7da01…); confirmations requested from audit 1 (bc-233517cb…) and audit 2 (bc-c4e079c9…), both checking Prop. 3.4.
  If Proposition 3.4 fails, revert to labelling the claim as numerical.
- 2026-12-06 14:55 PT: blind check of Proposition 3.4: **VALID** (X_d(1) → 2/(2+μ) from above; keep the liminf wording). Awaiting the auditors' re-reviews.
- 2026-12-06 14:57 PT: audit 2 re-review: **PASS** (Proposition 3.4 correct and complete; nine (m, M, L) checked by two methods). Proposition 3.4 verified
  (audit 2 + blind). Awaiting audit 1's re-review.
- 2026-12-06 14:58 PT: audit 1 re-review: **PASS** (R1–R4 resolved; Proposition 3.4 correct and complete). **FINAL**: both paper audits PASS on the
  current version (13 pp.).

**Acknowledgments (22 December 2026, 21:59 PT).** The earlier acknowledgment sentence is replaced by the standard one. Nothing else changed: the texts of the old and the new PDF were compared word by word. `main.tex` md5 cb07277c65082157956390a3d1152a2f (before: 5e0b5fdbafb3eb4fb9f28ac37eac21a2), `main.pdf` 13 pages, md5 2543909c58e83387e274e3b55ddac488 (before: 979a8a1055ef9696ff72a1ac99d89d16); four runs, clean log. Checksums further up belong to earlier versions. The paper stays FINAL.
