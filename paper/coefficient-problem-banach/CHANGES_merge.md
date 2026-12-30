Curated by Paata Ivanisvili

# Merge of the two paper audits: `paper/coefficient-problem-banach`, version 2.1 (N142, N141)

Base: commit 17c220ff8 of `cursor/nazarov-48h-hunt-3ca5` (the paper and the sheet are unchanged since a7c12aa6e). Merged by paper auditor 1.

## Files (relative to the root of the repository)

| File | State |
|---|---|
| `paper/coefficient-problem-banach/main.tex`, `main.pdf` | changed (18 pages; version line unchanged: Version 2.1, 29 December 2026) |
| `paper/coefficient-problem-banach/STATUS.md` | changed: FINAL |
| `paper/coefficient-problem-banach/REVISIONS.md` | new section "Version 2.1, final version" at the top |
| `paper/coefficient-problem-banach/AUDIT_paper_1_v2_1.md`, `AUDIT_paper_2_v2_1.md` | new (the audits of versions 1 and 2 stay) |
| `paper/coefficient-problem-banach/code_audit1_v2_1/merged_fixes.diff` | new |
| `problems/N142-is-largeness-determined-by-finite-subsystems/problem.tex`, `problem.pdf` | changed (8 pages) |

## Changed sentences (all are outside proofs)

1. Abstract: "questions of Ball on cotype 2 and of Nazarov on finite subfamilies have positive answers up to powers of logarithms" (before: "up to such a factor"). 1918 characters.
2. After Corollary 5: "Nothing is lost if one allows two elements of X: if X and {x_j} satisfy (1.1) and X is finitely C_0-large with respect to {x_j}, then for all square-summable (a_j) there are F, F' ∈ X with …" (before: "under the assumptions of Corollary 5").
3. Before the proof of Proposition 8.1, new: "Indices with a_j = 0 can be omitted, and for a finite family one element is enough."
4. Before Remark 8.2: "The proposition has a consequence for the weak* topology" (before: "can be stated in terms of").
5. Before Remark 8.2, two new sentences (credit): Kadets' argument with the complex plank theorem of Ball gives two elements in a real Hilbert space without the Bessel inequality, with the factor 2^{-1/2}.
6. Remark 8.2(a), second sentence: "The simplest attempt, a combination F+λF' in which the scalar λ is found by measuring the set of bad values, gives nothing new." (before: "Combinations F+λF' with a scalar λ do not help.")
7. Remark 8.2(a), end: "Since X is finitely C_0-large, ‖x_j‖ ≥ 1/C_0 for all j" is added.
8. Remark 8.2(b), last sentence: "we have x_0(F) = 1 ≥ a_0 and x_{n,l}(F') = n/r_n = a_{n,l} for all n and l."

Sheet N142:
9. Last lines: "version 2.1, 18 pp.; paper final, passed two independent paper audits". Nothing else changed.

## Not applied
Nothing. (For Remark 8.2(a) both audits propose a text; the shorter one of audit 2 is used.)

## Remark for the coordinator
Sheet N141 quotes this paper as "version 2, 17 pp.; paper final, passed two independent paper audits". This is true for version 2; if you want the current numbers there, they are "version 2.1, 18 pp.". I did not touch the sheet of N141.
