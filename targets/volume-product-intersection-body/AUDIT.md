Curated by Paata Ivanisvili

# AUDIT: target `volume-product-intersection-body` (N113 = eighth, N112 = fifth Busemann–Petty problem; 22 December 2026, PT)

> **Note of 28 December 2026, 13:43 PT (literature).** The statement of part A for n = 3 is also Theorem 3 of D. Ryabogin, K. Tatarko, V. Yaskin and A. Zvavitch, *Solutions to the sixth and eighth Busemann-Petty problems in ℝ³*, arXiv:2612.37716v1 (submitted on 22 December 2026, 10:52 PT, twenty minutes before part A was recorded; public since the evening of that day). The proofs are different and were found independently; the inequality for all bodies in isotropic position is not in the preprint. Two readings: `catalog/recheck/deep_check_N113_n3_A.md`, `catalog/recheck/deep_check_N113_N114_B.md`.

**Results on record.**
- **Part A (N113):** Problem 8 of Busemann and Petty has a positive answer in ℝ³: every origin-symmetric convex body K ⊂ ℝ³ whose surface area measure has the density C·|K∩u^⊥|⁴ is an ellipsoid. No smoothness, no closeness to an ellipsoid. It follows from a new inequality for all bodies in isotropic position.
- **Part A2 (N112, N113; all n ≥ 3):** near ellipsoids the intersection body operator I multiplies 𝒟(K) = log(κ_n²/(|K||K°|)) by at most c, for every c > (3/(n+1))² and for no smaller c. So the conjecture |IK||(IK)°| ≥ |K||K°| holds near ellipsoids, with a stability estimate for the local theorem on Problems 5 and 8.

Both problems stay **partial**. Open: Problem 8 for n ≥ 4 and Problem 5 for n ≥ 3, for bodies without symmetries.

## 1. Files

| file | md5 |
|---|---|
| `constructor_A.md` | audited 37ffcb93feaa3850c086c29df02af498; with errata 900c5e5aeb830b458c80421526cd768c |
| `constructor_A2.md` | audited 58138fb0e6dc28a7a577471375d93e12; with errata 0333f285cb77f1541d4815f1b154a69d |
| `blind_statements_A.md` | 1e40d4e678b7478e816cb6740b97b0bd |
| `audit_hostile_A.md` (part A) | a9f6a87d5ae1a6ee2adf7d4a19d95f5a |
| `blind_reconstruction_A.md` (part A) | c6ace5172683180e09408dcf7b97c2b2 |
| `audit_hostile_A2.md` (part A2) | 0378bdfc1fd51ab191e36fe7c95b9e97 |
| `blind_reconstruction_A2.md` (part A2) | 3f9abe63f3bee1f96eee847d879ec0c0 |

## 2. Verdicts

**Part A.**
- *Hostile audit* (final 10:48 PT): Theorem A (Problem 8 in ℝ³), Theorem B (the inequality) and Proposition 1 VALID. No gap. Five fixes of wording, credits and rounding.
- *Blind reconstruction* (level 1, final 10:42 PT): Statements 1.1–1.3 VALID, with an own proof of the inequality. It works with ρ instead of ω(ρ), uses max ρ/min ρ ≤ √(10/3) from the start, replaces the logarithms by the inequality between the arithmetic and the geometric mean, and ends with a polynomial in one variable (table with five rows; also Sturm's theorem).

**Part A2.**
- *Hostile audit* (final 10:57 PT): Theorem 1 with its equality case, sharpness, and Corollaries 2–4 VALID. No gap. Fixes F1–F4 (wording, two numerical remarks, credits).
- *Blind reconstruction* (level 1, final 11:00 PT): Statements 2.1–2.4 VALID, with an own direct proof (two estimates of ∫log(h_K/ρ_K) by the Dirichlet energy, from convexity and the maximal theorem, instead of the compactness argument). Addition: the factor c = (3/(n+1))² itself is not possible, for every n ≥ 3.
- *The addition* was found independently by the auditor for 3 ≤ n ≤ 40. The numbers agree: for n = 3 the auditor's β = 217488369/103307776, divided by 9/16, is 3.7427, the value of the blind report. For n > 40 it rests on one computation (symbolic in n).

**Fixes.** All are listed in the sections "Errata after the audit" at the end of the two constructor files and are applied on the sheets.

## 3. What is on the sheets

- **N113.** Theorem 1 (Problem 8 in ℝ³) and Theorem 2 (the inequality), with a complete proof. It is the proof of the blind reconstruction, Section 3, with rounder constants: 7/20 for 0.3538, 10 for 9.83, and the interval [1/2, 37/20] for [0.547, 1.826].
  *Third reading (recorder, 22 December):* every step was derived again. `code_record/sheet_exact.py`: 22 exact checks of the constants, of the identity (11) and of ψ > 0 (Sturm's theorem; ψ > 7/5 on [1/2, 37/20], ψ > 2 on [1/Q, Q]); `table.py`: the printed table. `sheet_steps.py`: 17 separate checks for each of 9 named bodies and 120 random polytopes in isotropic position, no failure.
- **N113, remark on approximate solutions.** If the surface area measure of K ⊂ ℝ³ has a density between C₁A_K⁴ and C₂A_K⁴, then the isotropic image TK satisfies E(ρ_{TK}/Eρ_{TK} − 1)² ≤ (C₂/C₁)³ − 1. This is Section 6 of the blind report. The recorder checked it, but it has no second blind reconstruction. The sheet says so.
- **N112, item (xi):** the text accepted by audit A2, with the borderline case c = (3/(n+1))², consequence (c) (iteration) and the credits of both reports.
- **N112, previous results:** a paragraph on the public notes of 16–18 December 2026, as proposed in `catalog/recheck/sweep3_E.md`, Section 1.1.

## 4. Known and new

- *Known:* the affine isoperimetric inequality (Proposition 1); a linear position without harmonics of degree 2 (Fish–Nazarov–Ryabogin–Zvavitch 2011), and that the isotropic position has this property for ρ_K^{n+2} (Alfonseca–Nazarov–Ryabogin–Yaskin 2021); the local theorems for Problems 5 and 8 (2021); the bound 3/(n+1) for the linearization of I and the convergence of I^mK near the ball (2011; for the rate see also Spektor, arXiv:2607.09412); L² stability for Problem 5 near the ball (implicit in the paper of 2021; de Melo, DOI 10.5281/zenodo.24842078).
- *New as far as we can tell:* Problem 8 in ℝ³; the inequality of Theorem 2; the inequality for 𝒟 near ellipsoids with its consequences.

## 5. Priority search for "Problem 8 in ℝ³" (22 December 2026, 10:25–11:02 PT)

**Result: no proof, announcement or partial global result was found.** Every source that mentions Problem 8 names the local theorem of 2021, the planar case, or our own files.

| source | queries | result |
|---|---|---|
| arXiv | 20 queries (one timed out), among them "Busemann-Petty problem 8" (0), "eighth Busemann" (1, the source), "intersection body" with "surface area measure" (1), "Busemann-Petty" with "ellipsoid" (2), "curvature function" with "central sections" (0) | nothing on Problem 8 |
| zbMATH Open | "Busemann-Petty problem 8" (0), eighth Busemann-Petty (1, the source), "Busemann-Petty" with ellipsoid (16), "intersection body" with "surface area measure" and ellipsoid (1, a textbook), "intersection body" with "curvature function" (1, of 1994), titles with "Busemann-Petty" since 2021 (19) | one paper to be read, see below |
| Semantic Scholar | "eighth Busemann-Petty problem" since 2021 (27 hits, filtered by title); the papers citing the source (8) | nothing |
| OpenCitations | papers citing the source (6) | nothing |
| DataCite (Zenodo, figshare, arXiv) | records since 2025 with "Busemann" and "Petty" (24), "eighth Busemann" (0), "surface area measure" with ellipsoid (0) | nothing |
| Crossref, HAL, figshare | title searches | nothing |
| MathOverflow, Mathematics Stack Exchange | three queries each | nothing |
| public code and note repositories | "eighth Busemann-Petty"; catalogue of the notes cited as [OMN26] on the sheet N112 (380 entries) | only Problem 5 |
| web | seven searches | nothing |

Google Scholar has no interface for such queries and was not used. OpenAlex (daily limit) and Zenodo (blocked) were not reachable; the third sweep of the same day (`catalog/recheck/sweep3_E.md`, N113: "no hit") had covered both.

**To be read before a publication:** M. A. Alfonseca, D. Ryabogin, A. Stancu, V. Yaskin, *Characterizations of balls and ellipsoids by infinitesimal homothetic conditions*, Acta Math. Sci. Ser. B 45 (2025), 280–290, DOI 10.1007/s10473-025-0122-x. Its full text was not accessible. Abstract: "for a smooth convex body K ⊂ ℝ^d, d ≥ 2, with positive Gauss curvature, its homothety with a certain associated convex body implies that K is either a ball or an ellipsoid"; the paper of Busemann and Petty is in its list of references. A manuscript of February 2026 by one of its authors (Rodriguez Marcondes–Stancu, Concordia University, eprint 997132, read) says that it follows the same approach: conditions with a small parameter δ, "boundary-based techniques" that "do not extend farther in the interior of the body". So central sections, and Problem 8, are very probably not treated there.

**Note (28 December 2026, 12:26 PT).** The full text has been read (22 December, see `paper/busemann-petty-8/STATUS.md`, and 28 December; copy on the web page of D. Ryabogin, https://www.math.kent.edu/~ryabogin/AlinaETC.pdf). Its Section 4 treats an infinitesimal version of Problem 5: Proposition 4.1 concerns sections near the boundary for which the cones have a small constant volume δ. Central sections and Problem 8 are not treated.

**Near misses.** Bodies homothetic to their centroid bodies (Chen, unrefereed preprints of 2026): in the plane this is Problem 8; for n ≥ 3 the equation has the determinant of the inertia matrix of K∩u^⊥ in place of |K∩u^⊥|^{n+1}, so it is another problem. Balestro–Martini–Teixeira (arXiv:1709.01397, Theorem 4.2): the equation f_K = c·h_K^{−n−1} of Petty.

## 6. What stays open

1. Problem 8, n ≥ 4. By the affine isoperimetric inequality it is enough to prove, for bodies in isotropic position, S(K)ⁿ(∫A_Kⁿ)^{n+1} ≥ n^{n+1}κ_n²|K|^{n−1}(∫A_K^{n+1})ⁿ with equality only for balls. Tests for n = 4, 5, 6 agree with it.
2. Problem 5, n ≥ 3. The method of part A gives nothing: the equation does not determine the surface area measure.
3. |IK||(IK)°| ≥ |K||K°| for all bodies; with its equality case it is equivalent to a uniform factor c_n < 1.

## 7. Sentences in earlier papers that are now outdated (not changed)

- `paper/busemann-petty-revolution/main.tex`, line 124: "Problems 5 and 8 are open in every dimension n ≥ 3, except near the ellipsoids." For Problem 8 this is no longer true in ℝ³.
- `paper/busemann-petty-5/main.tex`, line 145: "so no local monotonicity follows" (still true for the formal expansion; the local inequality is now a theorem), and line 1348 (open problem "Conjecture S").

## 8. Later results

- 22 December 2026, 12:11 PT: Problem 8 is answered also for n = 4 (`targets/busemann-petty-8-small-n/AUDIT.md`). In this file "open: n ≥ 4" (head, Section 6) is to be read as "open: n ≥ 5". On the sheet N113 Theorems 1 and 2 are now stated for n = 3 and n = 4; the proof for n = 3 is unchanged.
- 22 December 2026, 12:29 PT: Problem 8 is answered also for all n ≥ n₀ (`targets/volume-product-global/AUDIT.md`, Section 9). Open: 5 ≤ n < n₀, for bodies without symmetries.
- 22 December 2026, 14:20 PT: Problem 8 is answered also for n = 5 (`targets/busemann-petty-8-small-n/AUDIT.md`, Section 8). Open: 6 ≤ n < n₀, for bodies without symmetries.
- 22 December 2026, 15:40 PT: Problem 8 is answered also for n = 6 (`targets/busemann-petty-8-small-n/AUDIT.md`, Section 9). Open: 7 ≤ n < n₀, for bodies without symmetries.

## Dated note, 2026-12-30 05:37 PT
Problem 5 of Busemann and Petty is solved in the literature for every n ≥ 3: S. Shao, arXiv:2612.41854v1 (submitted on 24 December 2026, 23:00 PT; unrefereed; computer-assisted), Theorem 1.1. Two readers of this project checked the proof independently, repaired one wrong constant (90 ≤ n ≤ 164) and, because the data of the computer tests are not public, the project proved n = 3, 4 and n ≥ 14 again with own certificates (`catalog/recheck/deep_check_N112_A.md`, `catalog/recheck/deep_check_N112_B.md`, `catalog/recheck/code_deep_check_N112_A/`). The inequality |IK||(IK)°| ≥ |K||K°| for all origin-symmetric convex bodies is not contained in that preprint and stays open; it would give another proof. N112 is now listed as solved in the literature.
