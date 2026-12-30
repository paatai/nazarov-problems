Curated by Paata Ivanisvili

# AUDIT: target `zygmund-exponent-7` (problem N133, catalog id P005-Q4)

**Dated note, 29 December 2026, 23:09 PT:** the paper `paper/zygmund-exponent-one` is final (version 1.2, 22:55 PT; two independent paper audits, by other readers than the integrator). It uses the blind reader's proof of the local estimate and has log^17 in place of log^20 in Theorem A and in Corollary D, and log^14 in the local estimate.

All times are Pacific time, 29 December 2026. All checks were made by automated readers, not by human referees.

## 1. Result

**β\* = 1.** Theorem A: log C(E,Λ) ≤ C·(R/μ(E))·log^20(2eR/μ(E)) for all R ≥ 1, all Λ ⊂ ℤ with R(Λ) ≤ R and all measurable E ⊂ 𝕋 with μ(E) > 0; C absolute.
Corollary D: for ‖f‖₂ = 1 and spec f ⊂ Λ, μ{|f| ≤ e^{−t}} ≤ C·R·log^20(2eRt²)/t for t ≥ 1; so ∫log^s(1+1/|f|)dμ ≤ C(s,R) for every s < 1. For s = 1 this is false (theorem on the sheet N128).
Theorem B (local theorem): if p is a sum of n exponentials with real frequencies, |H| ≤ ρ|5W|, ρ ≤ 1/100, then sup_W|p| ≤ exp{C(nρ+1)log^17(en)}·sup_{5W∖H}|p|.

## 2. Proofs and checks

| Part | Text | Hostile audit | Blind reconstruction |
|---|---|---|---|
| Theorem B, version A (log^17) | `constructor_A.md`, Part III | `audit_hostile_A_local.md`: FINAL, VALID, 8:37 PM; six cosmetic points | `blind_reconstruction_local.md`: Theorem LF, PROVED, **level 2**, 9:16 PM; log^14 in place of log^17 |
| Theorem B with C_ε n^ε(nρ+1), version B (Turán's lemma only) | `theorem_LF1_B.md` | `audit_hostile_B.md`: FINAL, VALID; eight cosmetic points | contained in Theorem LF |
| the same, version C (Turán's lemma only, induction on n), with a second reduction | `constructor_C.md` | `audit_hostile_C.md`: FINAL, PASSED, 8:40 PM; ten sentences to add | not needed |
| Reduction (Theorem R), Theorem A, Corollary D, necessity of nρ | `constructor_A.md`, Part I, III.0, Sections 4 and 5 | `audit_hostile_A_reduction.md`: VALID; six points of wording | `blind_reconstruction_reduction.md`: PROVED, **level 1**, 8:30 PM, with a different proof |
| Comparison of versions A and B by constructor B | `comparison_B.md` | no gap found in either; corrections C1–C5 | |

No gap was found in any of the texts.

**Level 1**: the reader saw only the statements (for the reduction also the older power 2 without loss, with proof, on the sheet). **Level 2**: the reader saw the statements and, in `blind_hints_A.md` and `blind_hints_B.md`, the statements of the key lemmas of versions A and B, but no proof.

**Disclosure.** The integrator (author of this file, of the sheet and of the new paper) is also the hostile auditor of the reduction. The paper auditors should be other readers.

## 3. The blind proof of the local theorem

`blind_reconstruction_local.md` (reader local_3) proves: if p is a sum of n exponentials with real frequencies, |p| ≤ 1 on I∖H, |H| = ρ|I|, ρ ≤ 1/100, then log sup|p| ≤ C(nρ+1)log^14(en) on the middle fifth of I. This contains the upper half of Theorem B and all of the version with n^ε.
It uses only Nazarov's two theorems (Turán's lemma for measurable sets; the uncertainty principle on the line). What is its own: a duality lemma for exponential polynomials, a two-sided search in place of the recurrence of version A (Theorem 3), the damping of the Fourier transform away from the spectrum by a Gevrey window (Lemmas 5, 6), one lemma for a step with two thresholds (Lemma 9). From the hints: the typical point, the charged frequencies, the jump lemma.
The integrator read this proof completely on 29 December, 9:15 to 9:20 PM, and re-derived every estimate: no gap. A hostile audit of it is running (`n133_LF_audit_hostile.md` of the shared folder); it is not needed for the status of the sheet, because Theorem 3 of the sheet is stated with log^17.

## 4. Corrections

- **C1** (comparison_B): s = 1 in Corollary D is not open; the theorem of N128 excludes it, even with R = 1. Carried out on the sheet.
- **C2** (comparison_B): Theorem B with the supremum and without any logarithm is false (p = Σ_{k≤n}e(N^k t), ρ = 1/n). For the mean of |p|² over W the question stays open. Carried out.
- **E1–E4** (errata of A): times and extent of A's own reading; theorem numbers of the two cited results; two wrong powers in the proposed sheet text. The proofs are not concerned.
- Points of the audit of Part III, carried out in the paper: I1 (existence of the cut-off function) proof of Lemma 5.1; I2 (sum over the intervals) proof of Lemma 5.4, (T2); I3 (fewer than n frequencies, ρ = 0) Section 5.1; I4 (credit to Borwein and Erdélyi) Section 1.4; I5 (the term nρ) Proposition 7.1(i); I6 (theorem number of the uncertainty principle) Section 2.1.
- Points of the audit of the reduction: I1 and I5 (single functions and uniform bounds) Theorem 1.3 and Section 8; I2 (Λ(p)-sets) Theorem 1.5; I3 (power of n in the averaged inequality) formula (3.6) and Lemma 3.6; I4 (short proof of the lower bound) Section 7.1. I6 (a slip in a thesis) is not mentioned in the paper.
- Points of the audits of proofs 2 and 3 concern texts that are not printed in the paper; they stay in the reports.

## 5. Statements with fewer checks

- Exponent 2/p for spectra whose differences form a Λ(p)-set (Theorem 4 of the sheet): found by the auditor of the reduction, read by one reader only.
- (For one spectrum with R = 1 and a sequence of arcs the order 1/μ(E) is attained by Proposition 6.3 of `paper/zygmund-exponent`, version 1.4, which passed two paper audits. The sheet cites it; the function of N128, mentioned in comparison_B, is not needed for this.)
