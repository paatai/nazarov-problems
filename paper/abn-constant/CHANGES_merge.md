Curated by Paata Ivanisvili

# Merge of the two paper audits: `paper/abn-constant`, version 2.0 (N131)

Base: commit 17c220ff8 of `cursor/nazarov-48h-hunt-3ca5` (the paper and the sheet are unchanged since a7c12aa6e). Merged by paper auditor 1.

## Files (relative to the root of the repository)

| File | State |
|---|---|
| `paper/abn-constant/main.tex`, `main.pdf` | changed (11 pages; version line unchanged: Version 2.0, 29 December 2026) |
| `paper/abn-constant/STATUS.md` | changed: FINAL |
| `paper/abn-constant/REVISIONS.md` | new section "Version 2.0, final" |
| `paper/abn-constant/AUDIT_paper_1_v2.md`, `AUDIT_paper_2_v2.md` | new (the audits of version 1, `AUDIT_paper_1.md` and `AUDIT_paper_2.md`, stay) |
| `paper/abn-constant/code_audit1_v2/` (`abn_checks.py`, `turan_large_sets_induction.py`, their outputs, `merged_fixes.diff`), `code_audit2_v2/` (`n131_checks.py`, output) | new |
| `problems/N131-sharp-exponent-in-the-amrein-berthier-nazarov-in/problem.tex`, `problem.pdf` | changed (7 pages) |

## Changed sentences outside proofs

1. Introduction, last paragraph: "with a bound for the coefficients of sparse polynomials by Mahler measures (Dobrowolski and Smyth, Akhtari and Vaaler) in place of his Turán lemma".
2. After Theorem 6.1: Theorem 1 of Dobrowolski and Smyth is quoted, and it is said that it would also be sufficient for Theorem 6.3.
3. After Theorem 6.3: new sentence, for small δ the bound is better than Nazarov's 130e^{66|E||Σ|} only if |E||Σ| is large.
4. Remark 6.4(a): "in the first inequality of (6.1)".
5. Remark 6.4(b): the sentence with "A ≥ 24" is deleted; reference to Proposition 6.6 for A = 9 log 2; "with the values of A that we can prove this does not improve 8 log 2" (before: "this does not improve 8 log 2"; the best A is not known; wording of the merger).
6. Before Corollary 6.5: "improves the exponents …; the factor A_δ^{-1} … is much smaller than his factor 1/130, so the gain is for large ab".
7. End of Section 6: two introductory sentences, Proposition 6.6 with proof (new; from audit 2, checked by auditor 1; auditor 1 has a second proof in its report).

Inside proofs: Theorem 6.3, step (iii) (N_v < ∞ almost everywhere); Corollary 6.5(a) (a set of measure exactly a).

Sheet N131:
8. "Hence, if f ≠ 0, then Φ and Ψ cannot decay …". 9. Last lines: "version 2.0, 11 pp.; paper final, passed two independent paper audits".

## Not applied
The additional sentence in audit 1 no. 2 (the method with |E| = 1/2 cannot give less than 4 log(1+√2) = 3.525…): optional, only one reader; the shorter text of audit 2 is used.

## Remark for the coordinator
The credit to Dobrowolski and Smyth (item 2) is not on the sheet of N131, where the result is called "a short consequence of a theorem of Akhtari and Vaaler on Mahler measures". This is true; no report asks for a change of the sheet.
