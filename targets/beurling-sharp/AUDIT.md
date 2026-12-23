Curated by Paata Ivanisvili.

# Target `beurling-sharp` (N148, second request of the source)

Claim: a quantitative form of Beurling's theorem that is two-sided for every regular sequence, contains a quantitative form of Theorem A of the source (very lacunary classes), and has the order of Theorem B of part I (Nazarov–Sodin–Volberg) for regular quasianalytic sequences. It continues `targets/beurling-constructive`, whose two checks both named this gap.

- Statements for the blind reconstruction: `blind_statements_A.md` (level 1: statements only).
- Proofs: `constructor_A.md`.
- Status: under review. Nothing from this folder is on the sheet before a hostile audit and a blind reconstruction have passed.

## Verdict (21 December 2026, 17:21 PT): BOTH CHECKS PASSED

- Hostile audit: `audit_hostile_A.md` (md5 4c48a9f7d28af156cade4ac8489ec2cf) of `constructor_A.md` (md5 4e77d7081b645e1c95d400187c09113a). No mathematical error; fixes F1–F7 on wording and credits.
- Blind reconstruction, level 1 (statements only): `blind_reconstruction_A.md` (md5 d74e8c26194eb257cdfe351f44e3ffcc). Q1–Q4 proved independently. Q5: valid; it adds that the upper bound for regular sequences follows from Theorem B of part I and Bernstein's inequality. This is said on the sheet.
- Label: solved in the following sense. A constructive proof for all sequences; a quantitative version for all sequences that contains Theorem A of the source with a rate and has the order of Theorem B of part I for regular sequences; two-sided for regular sequences up to the value of a constant, and for level sets of measure π for all sequences. The source does not define "sharp form". For irregular sequences and small level sets no matching lower bound is claimed, and the sheet says so.
- Not on the sheet: the statements S1, S2 in Section 6 of the audit (very lacunary sequences); they have one check only.

## Addition (22 December 2026, 16:19 PT): the Bernstein classes. BOTH CHECKS PASSED

This replaces the last line above ("Not on the sheet: the statements S1, S2").

Reports: `blind_reconstruction_S.md` (md5 8fed129ea3d3e2a3fb899ad8b1b6c436), `audit_hostile_Q.md` (md5 c8edfc87032d42d6148aa84d319641c3, final, 16:25 PT; this record was made with the version of 16:14 PT, md5 4469f5eb34850d5b645aa4380ec570f3. The final version has the same verdicts, a longer proof of (a) and a more exact text in its Section 8.5; Theorem 5 on the sheet was compared with that text on 22 December 2026, 20:10 PT, and agrees with it), `blind_reconstruction_Q.md` (md5 a7f7c494aac22265ce71ff4c95cbca35). Both blind reconstructions are of level 1 (statements only): `blind_statements_S.md`, `blind_statements_Q.md`.

| Statement | First proof | Second reading | Blind reconstruction |
|---|---|---|---|
| S1: under the hypotheses of Theorem 4 also log(1/m′) ≥ cβ·min(n′/n, 1/m) | `audit_hostile_A.md`, Section 6 | `catalog/recheck/forward_audit_17.md`, Appendix: valid | S: valid; a second proof there does not use Theorem 2 |
| S2: an example for n_(j+1) ≥ max(2n_j, 144βn_j/ρ_j) | same place | same place: valid | S: valid, with other polynomials |
| S3: for n_(j+1)/n_j ≥ 144/ρ_j both bounds for 1/M_j are iterated exponentials | same place, there "of height j" | `catalog/recheck/panel_7.md`, `panel_8.md`: correct | S: valid in the form "height j up to a number that depends on β" |
| Q1–Q3: Theorem 5 (a), (b), (c) | `catalog/recheck/panel_7.md`, Appendix (for Q3 also `panel_8.md`, `panel_9.md`) | `audit_hostile_Q.md`: valid, fixes F1–F5 | Q: valid, own functions and proofs |
| Theorem 5 (d), and b_j/a_j → ∞ for β ≤ 1/30 and very large gaps | `blind_reconstruction_Q.md`, Sections 4.2 and 4.3 (b) | `audit_hostile_Q.md`, Section 8: valid | — |

- *The summary was corrected.* The statement Q4 ("the recursion for M_j is known at each step up to a factor") is right for the functions in the two recursions only, not for the numbers M_j; both reports say so. The sheet has the wording of Section 8.5 of the hostile audit. Not to be claimed: "sharp at each step for M_j", "two-sided up to a constant".
- *Sheet:* Theorem 4 has the second bound (S1). Theorem 5 is Q with the constants of the blind reconstruction, for n_(j+1) ≥ 8n_j (F2). S3 is contained in (d); its growth condition is printed, and the sheet says that it is much stronger than the hypothesis n_(j+1)/n_j → ∞ of Theorem A of the source. The unit of length h in Theorem 2 is explained. "What remains" is adapted. The proof of (a) on the sheet uses the polynomials of `blind_reconstruction_S.md` and the induction of `blind_reconstruction_Q.md`; this version was read by the recorder and tested numerically (80 random sequences, 47 steps with large gaps and 264 other steps, no violation).
- *Label:* solved in the following sense. Beurling's theorem has a proof by constructive function theory for every sequence, and a quantitative form for every sequence that contains Theorem A of the source and has the order of Theorem B of part I. It is two-sided for regular sequences. For the Bernstein classes of the source (approximation of order e^(−βn) along any sequence of degrees n_j) the largest level sets are bounded from both sides by recursions of the same form; explicitly log(1/M_j) = n_j^(1+o(1)) if n_(j+1) ≤ n_j^γ, and log(1/M_j) is known up to a bounded shift of the index for very large gaps. Not covered: irregular sequences with slower approximation, and the exact constants. The source does not define "sharp form".
- *Not on the sheet:* R1 of `catalog/recheck/forward_audit_17.md`, which removes the logarithm in the comparison for R_j ≤ M_j^(−1+η) (several readers, no blind reconstruction).
