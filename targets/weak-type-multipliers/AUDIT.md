Curated by Paata Ivanisvili

# AUDIT — target `weak-type-multipliers` (N026; 21–22 December 2026, PT)

**Question (N026, P099-Q2; Nazarov–Reznikov–Vasyunin–Volberg, arXiv:1506.04710, §3.4).** Does the weighted weak-type (1,1) constant of dyadic martingale transforms change if the multipliers ε_J = ±1 are replaced by all |ε_J| ≤ 1?
**Outcome.** No, it is the same, for both forms of the weak-type norm. For every Q ≥ 1 the best constants over all dyadic A_1 weights with [w]_{A_1} ≤ Q are equal for the two classes, for the one-sided level sets {T_εφ > λ} (the form of the source) and for the two-sided level sets {|T_εφ| > λ} (the usual quasi-norm of L^{1,∞}(w)), on ℝ and on one dyadic interval; the Bellman functions of the two classes coincide at all points with x_3 > |x_1|x_5. Recorded as **solved** (first part 22 December 2026, 01:07 PT; second part 02:21 PT).

## Files
| file | md5 | content |
|---|---|---|
| `constructor_A.md` | 7d0c6c1434beebd9fcdaaf2a87546eda | one-sided level sets: Theorems 1–3, Corollary 4; errata E1–E7 at the end (before the errata: 938cada9a8c5ea1bc8a9d5e8e33d5204) |
| `constructor_A_twosided.md` | 809f08ca80e6db96de37de15d40caa9f | two-sided level sets: Theorems 5–7; errata E1–E4 at the end (before the errata: 9d44d743134a689366ec08e22d09f271) |
| `audit_hostile_A.md` | 3b64904fe0d35669c9de625a293fd7f3 | hostile audit of both files; computations in `code_audit_A/` |
| `blind_statements_A.md` | de8751fe8d660fff513c8d5559429356 | statements of Theorems 1–3, Corollary 4 |
| `blind_reconstruction_A.md` | 765e3c3d9751ae61b447981a5cc74067 | blind reconstruction of the first part, level 1 |
| `blind_statements_A_twosided.md` | 7d052dcd3dee520d025c35acf2c8ae03 | statements of Theorems 5–7 |
| `blind_reconstruction_A_twosided.md` | 02c14987801a5f2c396e5910b9fa5760 | blind reconstruction of the second part, level 1; computations in `code_blind_A_twosided/` |

## Checks
* **Hostile audit A** (`audit_hostile_A.md`), 21 December 23:20 – 22 December 00:20 PT, both files: Theorems 1–3, 5–7 and Corollary 4 VALID; the text VALID WITH FIXES F1–F6 (wording, references, credits). Own computations: exact minimal costs in rational arithmetic (41 325 admissible pairs of positions, 0 violations of the key lemma), an explicit replacement of |ε_J| ≤ 1 by signs in rational arithmetic (972 876 nodes in the largest run), lattice computations for the two-sided problem (differences of order 1/N that tend to 0).
* **Blind reconstruction A, level 1, first part** (`blind_reconstruction_A.md`), from the statements only; proofs on file at 00:35 PT, before any literature search; complete at 00:51 PT. Theorems 1–3 and Corollary 4 VALID with own complete proofs, no correction.
* **Blind reconstruction A, level 1, second part** (`blind_reconstruction_A_twosided.md`), from the statements only (its author states that nothing else in this folder was opened), 22 December 00:59–02:01 PT. Theorems 5, 6, 7 VALID with own complete proofs; no correction of a claim; one remark on the word "hence" in Theorem 5(a). The proof is elementary and does not use the theorem on sums: a Lagrange multiplier for the cost, the property that no strictly concave quadratic function touches the value function for signs from above, its inheritance by means of a maximum principle, and an extremal choice of the best step. New there: Proposition 9.1 (the stronger form is false if the weight is not rearranged).
* **Third reading** (by the recorder, who is also hostile auditor A). First part, 01:00–01:06 PT; second part, finished at 02:17 PT: both reconstructions were read line by line, no error. Proposition 9.1 was checked with separate code: concavity of the closed formula on a rational lattice and by its second derivatives, the two maxima and the value −107/144 in exact arithmetic; the value function computed on lattices agrees with the closed formula up to 4·10⁻¹⁵. This reading is not independent of the hostile audit.

| claim | hostile audit | blind reconstruction | on the sheet |
|---|---|---|---|
| Theorem 1 (replacement weight by weight, {ψ ≥ 1}) | VALID | VALID | yes, with proof |
| Theorem 2 (constants, one-sided level sets, on dyadic intervals and on ℝ) | VALID | VALID | yes, with proof |
| Theorem 3 (one-sided Bellman functions, x_3 > \|x_1\|x_5) | VALID (with F3) | VALID | yes, with proof |
| Corollary 4 (factor 2 for the quasi-norm) | VALID | VALID | superseded by Theorem 6 |
| Theorem 5 (replacement weight by weight, {\|ψ\| ≥ 1}) | VALID | VALID | yes, main ideas |
| Theorem 6 (constants for the quasi-norm of L^{1,∞}(w)) | VALID | VALID | yes, main ideas |
| Theorem 7 (two-sided Bellman functions) | VALID | VALID | yes |
| Proposition 9.1 of the second reconstruction (w̃ = w is not possible) | proved there; checked independently by the recorder | – | yes, as an example |
| Remark on pairs of weights | valid for step weights | not covered | no |

## The question and its two forms
The sources write "weak norm", but define the estimate by one-sided level sets: arXiv:1506.04710, (3.2) (`> λ`); arXiv:1612.03958, (1.1) (`≥ λ`), and Corollary 2.7 there, written with ‖·‖_{L^{1,∞}}, is deduced from the one-sided Bellman functions; published version, (2-3) (`> λ`). The sheet has the one-sided estimate as the question and the quasi-norm as a second form, and answers both.

## Fixes
* F1–F6: applied as errata at the end of `constructor_A.md` (E1–E7) and `constructor_A_twosided.md` (E1–E4) and in the text of the sheet. The remark on "hence" is E7 and E3.
* Previous results on the sheet: numbers of the preprint arXiv:1612.03958 marked as such; added Burkholder 1984 (both constants are 2 for w ≡ 1; zigzag martingales), arXiv:1711.10578 (2017; lower bound cQ log Q for martingale transforms, with multipliers −1 and 0; one author is the curator); the factor 4(1+log 2) holds for one-sided level sets too.

## Known and new
*Known:* comparability with the factor 4(1+log 2) (Stein–Weiss lemma, arXiv:1612.03958, §2.6); w ≡ 1: equality of the constants (Burkholder 1984) and of the Bellman functions (arXiv:1612.03958, Corollary 2.7; Reznikov–Volberg 2019, seen only in abstract), through the exact formula. Continuous functions without strict touching are the subaffine functions of Harvey and Lawson. *New as far as we can tell:* equality with weights, for both kinds of level sets; a proof of the unweighted coincidence without the formula.

## What stays open
Nothing of the question. Not addressed: equality of the two best constants for one fixed weight (Proposition 9.1 shows that the method does not apply, not that they differ); the value of C(Q) (N027).

## Record
Sheet N026 (`problems/N026-*/problem.tex`, `problem.pdf`), `catalog/openness/A2_weights.md` (block P099-Q2), index entry, log and progress entries handed over. A paper with all proofs is in preparation (`paper/weak-type-multipliers`). No earlier paper of the project mentions the question.
