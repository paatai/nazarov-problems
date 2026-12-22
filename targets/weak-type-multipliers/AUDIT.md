Curated by Paata Ivanisvili

# AUDIT — target `weak-type-multipliers` (N026; 21–22 December 2026, PT)

**Question (N026, P099-Q2; Nazarov–Reznikov–Vasyunin–Volberg, arXiv:1506.04710, §3.4).** Does the weighted weak-type (1,1) constant of dyadic martingale transforms change if the multipliers ε_J = ±1 are replaced by all |ε_J| ≤ 1?
**Outcome.** No, it is the same. For every Q ≥ 1 the best constant in w{T_εφ > λ} ≤ (C/λ)∫|φ|w over all dyadic A_1 weights with [w]_{A_1} ≤ Q is equal for the two classes, on ℝ and on one dyadic interval, and the Bellman functions of the two classes coincide at all points with x_3 > |x_1|x_5. Recorded as **solved**, for the weak-type estimate as the sources state it (one-sided level sets). For the usual quasi-norm of L^{1,∞}(w) (level sets {|T_εφ| > λ}) equality up to the factor 2 is on record.

## Files
| file | md5 | content |
|---|---|---|
| `constructor_A.md` | feee99328e7cbe5136ff49af3a5e8513 | one-sided level sets: Theorems 1–3, Corollary 4; errata E1–E6 at the end (before the errata: 938cada9a8c5ea1bc8a9d5e8e33d5204) |
| `constructor_A_twosided.md` | 9d44d743134a689366ec08e22d09f271 | two-sided level sets: Theorems 5–7; **second check not finished** |
| `audit_hostile_A.md` | 3b64904fe0d35669c9de625a293fd7f3 | hostile audit of both files; computations in `code_audit_A/` |
| `blind_statements_A.md` | de8751fe8d660fff513c8d5559429356 | statements of Theorems 1–3, Corollary 4 for the blind reconstruction |
| `blind_reconstruction_A.md` | 765e3c3d9751ae61b447981a5cc74067 | blind reconstruction of Theorems 1–3, Corollary 4, level 1 |
| `blind_statements_A_twosided.md` | 7d052dcd3dee520d025c35acf2c8ae03 | statements of Theorems 5–7 for the second blind reconstruction |

## Checks
* **Hostile audit A** (`audit_hostile_A.md`), 21 December 23:20 – 22 December 00:20 PT. `constructor_A.md`: Theorems 1–3 and Corollary 4 VALID; the text VALID WITH FIXES F1–F6 (wording, references, credits). Own computations: exact minimal costs in rational arithmetic (41 325 admissible pairs of positions, 0 violations of the key lemma), an explicit replacement of |ε_J| ≤ 1 by signs in rational arithmetic (972 876 nodes in the largest run).
* **Blind reconstruction A, level 1** (`blind_reconstruction_A.md`), from the statements only; proofs (Sections 1–6) on file at 00:35 PT, before any literature search, and unchanged since then; complete at 00:51 PT, last edit 01:02 PT (one numerical test and the line on what was read: the two statements files of N026 and N027 and the common rules). Theorems 1–3 and Corollary 4 VALID with own complete proofs, no correction. The route is related but independently written: sets of attainable pairs (level set, cost) instead of minimal costs, both rescaled splits on one line, a perturbation in the case where one of the two positions has already reached the level, another passage from ℝ to an interval and another correction of the third datum in Theorem 3.
* **Third reading** (22 December 01:00–01:06 PT, by the recorder, who is also hostile auditor A): the blind reconstruction was checked line by line (Lemma 0, Lemma 1 (S1)–(S5), Lemma 2, Proposition 3, Sections 4–6); no error. The proof on the sheet is that of `constructor_A.md`, with the two simplifications of the reconstruction just named.

| claim | hostile audit | blind reconstruction | on the sheet |
|---|---|---|---|
| Theorem 1 (replacement weight by weight, {ψ ≥ 1}) | VALID | VALID | yes, with proof |
| Theorem 2 (C_{[−1,1]}(Q) = C_±(Q), on dyadic intervals and on ℝ) | VALID | VALID | yes, with proof |
| Theorem 3 (Bellman functions, x_3 > \|x_1\|x_5) | VALID (with F3) | VALID | yes, with proof |
| Corollary 4 (quasi-norm: factor 2) | VALID | VALID | yes |
| Remark on pairs of weights | valid for step weights | not covered | no |
| **Theorems 5–7** (`constructor_A_twosided.md`: equality for the quasi-norm) | VALID | **not finished** (started 22 December, 01:00 PT) | **no: one check only** |

## The question and its two forms
The sources write "weak norm", but define the estimate by one-sided level sets: arXiv:1506.04710, (3.2) (`> λ`); arXiv:1612.03958, (1.1) (`≥ λ`), and Corollary 2.7 there, written with ‖·‖_{L^{1,∞}}, is deduced from the one-sided Bellman functions; published version, (2-3) (`> λ`). The sheet had restated the question with the usual quasi-norm only. It now has the one-sided estimate as the question and the quasi-norm as a second form. The wording proposed in `audit_hostile_A.md` covers both parts of the work; the sheet uses only what has both checks.
**When the reconstruction of Theorems 5–7 is finished and positive:** replace "equality up to the factor 2" by equality in the head, in the Corollary and in "What remains open" of the sheet, in the index entry and in the openness file; add the errata F3, F4 to `constructor_A_twosided.md`; complete the table above.

## Fixes
* F1–F6: applied as errata E1–E6 at the end of `constructor_A.md` and in the text of the sheet.
* The sheet quoted the published version of arXiv:1612.03958 with the numbers of the preprint; now stated. Added: Burkholder 1984 (both constants are 2 for w ≡ 1; zigzag martingales); arXiv:1711.10578 (2017; lower bound cQ log Q for martingale transforms, with multipliers −1 and 0; one author is the curator); the factor 4(1+log 2) holds for one-sided level sets too.

## Known and new
*Known:* comparability with the factor 4(1+log 2) (Stein–Weiss lemma, arXiv:1612.03958, §2.6); w ≡ 1: equality of the constants (Burkholder 1984) and of the Bellman functions (arXiv:1612.03958, Corollary 2.7; Reznikov–Volberg 2019, seen only in abstract), through the exact formula. *New as far as we can tell:* equality with weights; a proof of the unweighted coincidence without the formula.

## What stays open
Exact equality for the quasi-norm of L^{1,∞}(w), until Theorems 5–7 have their second check. Not addressed: equality of the two best constants for one fixed weight (the proof rearranges the weight); the value of C(Q) (N027).

## Record
Recorded on 22 December 2026, 01:07 PT: sheet N026 (`problems/N026-*/problem.tex`, `problem.pdf`), `catalog/openness/A2_weights.md` (block P099-Q2), index entry and progress entry handed over. No earlier paper of the project mentions the question.
