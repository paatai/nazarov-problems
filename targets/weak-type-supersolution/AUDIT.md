Curated by Paata Ivanisvili

# AUDIT — target `weak-type-supersolution` (N027; 21–22 December 2026, PT)

**Dated note, 30 December 2026, 01:17 PT:** for the exact function B_Q and the constant C(Q), which are called open here, see `targets/a1-weak-type-exact/AUDIT.md`: the exact solution for all dimensions together, and for dyadic intervals a characterization with bounds that converge. The results recorded here stay true.

**Question (N027, P099-Q3 and P109-Q2).** (a) Nazarov–Reznikov–Vasyunin–Volberg, arXiv:1506.04710, end of §4: find a function B(F,f,λ,w,m) with the one-step inequality of the dyadic A_1 weak-type problem that dominates the one-step quantity N_0 and has the sharp size Q log Q · F/λ. (b) The same authors, arXiv:1612.03958, §3.2: find the exact Bellman function 𝐁_Q and C(Q).
**Outcome.** (a), and with it the weak form of the problem on the sheet, is answered by an explicit function. For (b) the leading term of the constant is found, C(Q) = (4/(8−e)+o(1)) Q log Q (Part 2 below); the exact 𝐁_Q and the exact C(Q) are open. Recorded as **partial**.

## Files
| file | md5 | content |
|---|---|---|
| `constructor_A.md` | 318b33306d06747476db468869dee8f8 | the function, proofs; errata E1–E4 at the end (before the errata: 1909e241604e0d6d01a13ddbc9c379d9) |
| `audit_hostile_A.md` | e9f2bb4fbfb82b71403cdd3497770d07 | hostile audit; computations in `code_audit_A/` |
| `blind_statements_A.md` | abe12641c711e4d6988d69fdf449af96 | statements for the blind reconstruction |
| `blind_reconstruction_A.md` | e0deb99792e74b70b7e2219a803c18e5 | blind reconstruction, level 1; final version of 22 December, 01:02 PT (the md5 at the time of the first record was 24270251bf2784299bde85810bf44c7c; the proofs, Sections 1–5, were read again by the recorder in the final version, no error; the list of files read and the section on literature were completed later) |
| `constructor_A_asymptotics.md` | 66eac77ad07b271f28dae5c6c03b75d0 at the time of both checks; now ee301904d31e53bfd0019ebec5d41caa (errata appended, nothing else changed) | Part 2: leading asymptotics of C(Q); `code_A/asymptotics_checks.*`, `limit_problem_lp.*`, `reduced_lattice.*`, `full_lattice.*` are evidence only |
| `audit_hostile_A_asymptotics.md` | 14a82c13c3f21131c922d59952cc09e0 | hostile audit of Part 2; `code_audit_A_asymptotics/` |
| `blind_statements_A_asymptotics.md` | 0370071b7d392cc40f414907330ff364 | statements of Part 2 for the blind reconstruction |
| `blind_reconstruction_A_asymptotics.md` | 81f1f016861dfa9143109ff7f8e368a9 | blind reconstruction of Part 2 |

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

## Part 2: leading asymptotics of C(Q) (recorded 2026-12-22 03:17 PT): VERIFIED
**Statements.** (A) C(Q)/(Q log Q) → 4/(8−e) = 0.757329… as Q → ∞, for |ε_J| ≤ 1 and for ε_J = ±1, for {T_εφ ≥ λ} and for {|T_εφ| ≥ λ}, on a dyadic interval and on ℝ. (B) For every θ > 4/(8−e) and Q ≥ Q_θ there is an explicit supersolution (formula (9) of `constructor_A_asymptotics.md`) with B ≤ (θQ log Q+C_θQ)F/λ; for θ < 4/(8−e) there is none.
* **Hostile audit A** (22 December, 01:01–01:50 PT): both theorems VALID, no gap in either direction. Own computations: dynamic programming for the original problem (growth 0.755 per unit of log for the finest lattices; predictions 0.7547 and 0.7567 for the grids used), the limit problem as a linear program, the maximum over an explicit family of strategies (0.7573293141 = 4/(8−e)), 5.7·10⁷ tests of the supersolution, explicit dyadic examples in rational arithmetic. A direct proof for signs (without N026). Fixes F1–F4 (wording).
* **Blind reconstruction A** (22 December, final version 03:07 PT): level 1, from the statements alone, with its own complete proofs of both directions; black boxes 1 (the a priori bound) and 2 (C_± = C) are not used. Theorem A VALID for all four constants. Theorem B VALID: existence with the Bellman function itself (even with C_θ = 0), and non-existence. No correction of the statements. The lower bound is proved directly for ε_J = ±1, by an explicit strategy (a finite tree of dyadic steps with a computed gain) and integration in λ. The upper bound uses another explicit supersolution, with an additional term QF + (small)·w that is removed by a stopping argument; it contains a proof of C^{(2)}(Q) = O(Q log Q). Formula (9) of the constructor is not in the statements, so it was not checked there. Computer checks: `code_blind_A_asymptotics/`. Literature (after the proofs): new as far as the reader can tell.
* **Third reading** by the recorder (who is also the hostile auditor of Part 2): the blind reconstruction was read line by line before the record was made (the moves and the bookkeeping of the strategy, Lemmas 1–7, Proposition 8, Corollary 9, the stopping argument); no error.

| claim | hostile audit | blind reconstruction | on the sheet |
|---|---|---|---|
| limit 4/(8−e), \|ε_J\| ≤ 1 and ε_J = ±1, one- and two-sided level sets | VALID | VALID, other proofs | yes, main ideas of the first proof |
| supersolutions exist for θ > 4/(8−e), none for θ < 4/(8−e) | VALID | VALID | yes |
| formula (9) gives such a supersolution | VALID (line by line; 5.7·10⁷ tests) | not covered (another explicit function) | yes; the sheet says "checked by one independent reader" |
| the same limit on ℝ | VALID (routine) | not covered | yes, as a remark |

* **Known:** the order Q log Q (Lerner–Ombrosi–Pérez; Ivanisvili–Volberg; Osękowski, liminf ≥ 1/432 for signs). **New as far as we can tell:** the value of the limit and the supersolutions.
* **Fixes:** F1, F2 and the direct proof for signs: errata of `constructor_A_asymptotics.md`. F3, F4: the sheet says nothing about continuous paths, and says that C_θ, Q_θ are not estimated.

## Fixes
* F1–F5: applied as errata E1–E4 at the end of `constructor_A.md` and in the text of the sheet.
* The restatement (a) on the sheet repeated a misprint of the source (condition on the splittings in (4.1)); corrected, with reference to Theorem 3.1 of the source and Theorem 2.7 of the published version of the second source.
* Added to the previous results on the sheet: arXiv:1711.10578 (2017; first proof of the order Q log Q from below for martingale transforms; one author is the curator); Brzozowski's thesis (weak type (p,p), 1 < p < 2).

## Known and new
*Known:* C(Q) ≤ CQ log Q (Lerner–Ombrosi–Pérez 2009); a proof with explicit special functions for the dual L^p estimate and extrapolation (Osękowski 2017). *New as far as we can tell:* the explicit supersolution of the weak-type problem itself (in closed form for the level 1, and as an infimum over one parameter in homogeneous form).

## Record
Recorded on 22 December 2026, 00:42 PT: sheet N027 (`problems/N027-*/problem.tex`, `problem.pdf`), `catalog/openness/A2_weights.md` (block P099-Q3 / P109-Q2), index entry and progress entry handed over. No earlier paper of the project mentions the question.
Part 2 recorded on 22 December 2026, 03:17 PT: the same places, and the last sentence of "What remains open" on sheet N026. The paper `paper/weak-type-multipliers` (N026, draft 1, Section "What stays open") says that the exact values of C_±(Q) and C*_±(Q) for Q > 1 are not known; this stays true. An addition on the leading term, with a reference to sheet N027, was handed over as a proposal; the paper was not changed, because it was waiting for its audits. The final version (04:26 PT) says the same as the draft here and does not mention the leading term.

## What stays open
The exact function 𝐁_Q, the Monge–Ampère boundary value problem, the exact C(Q) for a given Q, the second term of C(Q). (C_θ and Q_θ in Part 2 are not estimated.)
