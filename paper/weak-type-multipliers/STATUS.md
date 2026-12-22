Curated by Paata Ivanisvili

# STATUS: paper/weak-type-multipliers

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

Version 1.0, Tuesday 22 December 2026, 04:26 PT. *Martingale transforms by signs and by multipliers in [−1,1]: the weighted weak-type constants coincide*. 19 pages, 16 references, `amsart`. Problem N026; target `targets/weak-type-multipliers/` (hostile audit and blind reconstruction VALID for both parts, see `AUDIT.md` there).

**New against draft 1:** the best constants for signs and for multipliers in [−1,1] are equal for every single weight (Theorem 4, Section 6). Draft 1 had this as an open question. The proof was found by paper auditor 2 and checked completely by the writer.

| File | md5 |
|---|---|
| `main.tex` (889 lines) | `7ee7a2dc39ed1f03029e3ded2fcf8fba` |
| `main.pdf` (19 pages) | `883cdfc7ede254bffabfd95bda40fcc3` |
| `AUDIT_paper_1.md` (0 fatal, 0 major, 8 minor) | `e308115d86c8f429275a65d10fade396` |
| `code_audit1/fixes.diff` | `b12ffd95bc44f6f330308f1e6852355c` |
| `AUDIT_paper_2.md` (0 fatal, 0 major, 12 minor) | `1ef9b115fa84c9c88cc11b481ac82381` |
| `code_audit2/fixes.diff` | `372d3d244b58a3cfed43ec64a541c91d` |
| `code_audit2/optional_1_onesided_example.diff` (in the paper) | `30bf2fbff04caa63e77db76243098415` |
| `code_audit2/optional_2_boundary_points.diff` (in the paper) | `03eb8d2453377b5114e244323273bfbf` |
| `code_audit2/optional_3_value_function.diff` (in the paper) | `4e4d7e84be985b5e4248483c9a475f36` |
| `code_audit2/optional_4_single_weight.diff` (in the paper) | `96d4062eeeaab37e5447c9593c8c04ad` |
| `code_audit1/optional_constant_weight.diff` (in the paper) | `5f603a265eea99c2f7007023d593b1fa` |
| `SECOND_CHECK_optional.md` (all five additions VALID) | `18ae63689635a75c1f5fb822648cbe69` |
| `REVISIONS.md` | `ca32271ee4694e7af758b5bfc282e1fc` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The PDF contains a time stamp, so its md5 changes with every build. The audited draft 1 has md5 `3cad5455de7355e494a0af7f3a149263` (`main.tex`). No git command that writes was run.

## Deviations from the audits

No fix was rejected. Where both audits treat the same point:
- *Lower bound with s < 1/5 in [NRVV15].* Audit 1 says that it is not proved there for signs; audit 2 found the old sentence correct. The source decides for audit 1: the function (3.2) of [NRVV15] admits |ε_J| ≤ 1, and Theorem 3.8 uses Theorem 3.2, whose proof has a step with ε = 0. The text of audit 1 is used.
- *Points with x₃ = |x₁|x₅ in Theorem 3.* Both audits ask for a sentence that they are left out. With optional addition 2 they are included, so the sentence is not needed.
- *Abstract.* Written again from both texts. "For two-sided level sets an example shows …" (audit 2) became "examples show …", because the paper now has an example for each kind.
- Credits in Section 1.3 and the sentence on the maximum of B in Section 8: both texts combined.

## How often the statements were checked

"Twice" = hostile audit and blind reconstruction of the target. Both paper auditors read draft 1 completely and found every proof complete.

| Paper | Source | Checked |
|---|---|---|
| Theorem 1, Theorem 2 | target, both parts | twice, and both paper audits |
| Theorem 3 for x₃ > \|x₁\|x₅ | target | twice for step weights; reduction to step weights: hostile audit and both paper audits |
| Theorem 3 for x₃ = \|x₁\|x₅ (end of Section 7) | paper audit 2, addition 2 | auditor 2 and the writer |
| **Theorem 4**, Lemma 6.1, Proposition 6.2 (a single weight) | paper audit 2, addition 4 | auditor 2 and the writer (`SECOND_CHECK_optional.md`, Section 1) |
| Paragraph after Proposition 6.2 (both means prescribed: at most one step is not axis-parallel) | count of auditor 2, written out by the writer | auditor 2 and the writer |
| Lemmas 2.1, 2.2, Proposition 2.3, Lemmas 3.1, 3.2 | target | twice, and both paper audits |
| Lemma 4.1 | target | hostile audit and both paper audits |
| Remark 4.2 (g_J = −V_J) | paper audit 2, addition 3 | auditor 2 and the writer |
| Lemmas 4.4, 4.5 | blind reconstruction; Harvey–Lawson | both paper audits |
| Propositions 4.6, 4.7 | target, new combination of two proofs | both paper audits |
| Remark 4.8 (one-sided from two-sided) | writer | both paper audits |
| Proposition 8.1 (example, two-sided) | writer; same phenomenon in the blind reconstruction | both paper audits, exact arithmetic |
| Proposition 8.2 (example, one-sided) | paper audit 2, addition 1 | auditor 2 and the writer, exact arithmetic |
| Remark 8.3 (two weights) | target | hostile audit and both paper audits |
| Section 1.3, w ≡ 1 and two-sided level sets | paper audit 1, optional addition | auditor 1 and the writer |

The writer is also hostile auditor A and the recorder of N026; the additions of the paper auditors were not read by a third person.

## What a further reader should look at first

1. Proposition 6.2: the choice of the smallest tree, the directions (6.2), the count of the equations, the extremal choice.
2. Propositions 4.6 and 4.7.
3. The last part of Section 7: continuity of β, the functions φ₀, φ̂.

## Sources

| File in `targets/weak-type-multipliers/` | md5 |
|---|---|
| `constructor_A.md` | `7d0c6c1434beebd9fcdaaf2a87546eda` |
| `constructor_A_twosided.md` | `809f08ca80e6db96de37de15d40caa9f` |
| `audit_hostile_A.md` | `3b64904fe0d35669c9de625a293fd7f3` |
| `blind_reconstruction_A.md` | `765e3c3d9751ae61b447981a5cc74067` |
| `blind_reconstruction_A_twosided.md` | `02c14987801a5f2c396e5910b9fa5760` |

*Section 4.* One proof of the target works with a prescribed set T of leaves and uses the theorem on sums of Crandall, Ishii and Lions; the other one is elementary, but needs a Lagrange multiplier. The paper takes the functions V_J of the first proof and the maximum principle and the extremal choice of the second one.

*Numerical checks* (not used in the paper): `code_audit1/`, `code_audit2/`, `code_second_check/`, and `targets/weak-type-multipliers/code_audit_A/paper_checks/`. Small violations of Proposition 4.7 that the last program shows for trees of depth 3 are an effect of the lattice; they disappear when it is refined, and they do not occur in the programs of the two auditors.

*Literature seen for this version:* the texts of [NRVV15], [NRVV18], [Bu84], [Os14], [Os17], [IV], [LNO] (abstract and introduction), [RVV]; Crossref for [Bu79] and [LNO]. Not seen: the text of [Bu79] (quoted through [Bu84]), [LOP] (through [NRVV18] and [Os17]), [RV] (abstract), [BD].
