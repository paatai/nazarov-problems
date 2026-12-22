Curated by Paata Ivanisvili

# AUDIT — target `weak-type-supersolution` (N027; 21–22 December 2026, PT)

**Question (N027, P099-Q3 and P109-Q2).** (a) Nazarov–Reznikov–Vasyunin–Volberg, arXiv:1506.04710, end of §4: find a function B(F,f,λ,w,m) with the one-step inequality of the dyadic A_1 weak-type problem that dominates the one-step quantity N_0 and has the sharp size Q log Q · F/λ. (b) The same authors, arXiv:1612.03958, §3.2: find the exact Bellman function 𝐁_Q and C(Q).
**Outcome.** (a), and with it the weak form of the problem on the sheet, is answered by an explicit function; (b) is open. Recorded as **partial**.

## Files
| file | md5 | content |
|---|---|---|
| `constructor_A.md` | 318b33306d06747476db468869dee8f8 | the function, proofs; errata E1–E4 at the end (before the errata: 1909e241604e0d6d01a13ddbc9c379d9) |
| `audit_hostile_A.md` | e9f2bb4fbfb82b71403cdd3497770d07 | hostile audit; computations in `code_audit_A/` |
| `blind_statements_A.md` | abe12641c711e4d6988d69fdf449af96 | statements for the blind reconstruction |
| `blind_reconstruction_A.md` | 24270251bf2784299bde85810bf44c7c | blind reconstruction, level 1 (the section on tests and literature may still grow) |

## Checks
* **Hostile audit A** (`audit_hostile_A.md`), 21 December 23:20 – 22 December 00:25 PT: Theorem 1, Lemma 4, Corollary 2 VALID; the text VALID WITH FIXES F1–F5 (wording, references). The second derivative was derived again in other variables, with the better bound −10e²/ρ; interval arithmetic on boxes; the finite one-step inequality at 640 000 rational splittings with ball arithmetic for the logarithm (0 violations, 0 undecided).
* **Blind reconstruction A, level 1** (`blind_reconstruction_A.md`), 21 December 23:35 – 22 December 00:38 PT, from the statements only and before any literature search: Theorem 1 with all claims on B_1, the obstacle lemma and Corollary 2 VALID, with own complete proofs; no correction. (The function is given in the statement, so the proof is again a verification: concavity on slices m = const in the larger domain w ≤ 2Qm. The constant 42 is obtained as 32+6+4.)
* **Third reading** (by the recorder, who is also hostile auditor A): the blind reconstruction was checked line by line, no error. The proof printed on the sheet was written from both.

| claim | hostile audit | blind reconstruction | on the sheet |
|---|---|---|---|
| Theorem 1 (i)–(iv) (obstacle, one-step inequality, size, symmetries), also for B_1 | VALID | VALID | yes, with proof |
| Lemma 4 (N_0 ≤ B); N_0 ≤ B_1 | VALID | VALID (N_0 ≤ B) | yes, with proof |
| Corollary 2 (weak-type bound, two-sided level sets, all \|ε_J\| ≤ 1) | VALID | VALID | yes, with proof |
| "42 may be replaced by 32" | proved in the audit | not covered | no |

## Fixes
* F1–F5: applied as errata E1–E4 at the end of `constructor_A.md` and in the text of the sheet.
* The restatement (a) on the sheet repeated a misprint of the source (condition on the splittings in (4.1)); corrected, with reference to Theorem 3.1 of the source and Theorem 2.7 of the published version of the second source.
* Added to the previous results on the sheet: arXiv:1711.10578 (2017; first proof of the order Q log Q from below for martingale transforms; one author is the curator); Brzozowski's thesis (weak type (p,p), 1 < p < 2).

## Known and new
*Known:* C(Q) ≤ CQ log Q (Lerner–Ombrosi–Pérez 2009); a proof with explicit special functions for the dual L^p estimate and extrapolation (Osękowski 2017). *New as far as we can tell:* the explicit supersolution of the weak-type problem itself (in closed form for the level 1, and as an infimum over one parameter in homogeneous form).

## Record
Recorded on 22 December 2026, 00:42 PT: sheet N027 (`problems/N027-*/problem.tex`, `problem.pdf`), `catalog/openness/A2_weights.md` (block P099-Q3 / P109-Q2), index entry and progress entry handed over. No earlier paper of the project mentions the question.

## What stays open
The exact function 𝐁_Q, the Monge–Ampère boundary value problem, the exact C(Q).
