Curated by Paata Ivanisvili

# Merge of the two paper audits: `paper/zygmund-union-few-scales` (N132)

Base: commit 6803ee8d2 of `cursor/nazarov-48h-hunt-3ca5`; the paper and the sheet are unchanged since 801b507b2. Merged by paper auditor 1.

## Files (relative to the root of the repository)

| File | State |
|---|---|
| `paper/zygmund-union-few-scales/main.tex`, `main.pdf` | changed (15 pages, before 14) |
| `paper/zygmund-union-few-scales/STATUS.md` | changed: FINAL |
| `paper/zygmund-union-few-scales/AUDIT_paper_1.md`, `AUDIT_paper_2.md` | new, identical with the reports in the shared folder |
| `paper/zygmund-union-few-scales/code_audit1/` (three programs with their outputs, `merged_fixes.diff`) | new |
| `problems/N132-quantitative-zygmund-theorem-for-a-union-of-two/problem.tex`, `problem.pdf` | changed (15 pages, as before) |

`paper/zygmund-union-few-scales/code/` is unchanged and not repeated here.

## Changed sentences outside proofs (no proof was changed)

Paper:
1. Abstract: "If no k ≠ 0 has many representations together with −k".
2. Section 1.1: new sentence, the two forms of the question are equivalent [Iv1, Theorem 1.1].
3. Section 1.2, graph example: "a finite simple graph without 4-cycles".
4. Section 1.2, last paragraph: the exact version exists with arbitrarily many pairs in groups with torsion, but only with at most two pairs in torsion-free groups.
5. Section 1.3, first paragraph: constants depend on "the numbers and sequences named here".
6. Section 1.3, first paragraph: "boundedly many nonzero digits, of bounded size".
7. Section 1.3, first paragraph: R(Λ_1), R(Λ_2) ≤ R in the case of Λ(q)-constants O(q).
8. Section 1.4, last paragraph: "one third of a Fejér kernel".
9. Section 2, after Lemma 2.2: [Iv2, Sections 2.2 and 2.3].
10. Title of Section 6: only the PDF bookmark.
11. Section 8, first sentence: disjoint spectra, singular values larger than μ(E) − δ.
12. Remark 8.2, last sentence: mean value 0, norm at most 1, Lemma 4.2.
13. Before Proposition 8.4: "an exact version with more than two pairs of sets".
14. After the proof of Proposition 8.4: new sentence, the number 2 is attained for every K.

Sheet N132:
15. (xvi)(c): 0 < δ ≤ 1.
16. (xix), heading: Theorem 8.1, Remark 8.2, Propositions 8.3–8.5.
17. (xix), second sentence: singular values larger than μ(E) − δ.
18. (xix): the arithmetic statement, without "from which the count would follow".
19. (xix): three new sentences on indicator functions (Proposition 8.3) and on the exact structure (Proposition 8.4).
20. Outline of the proofs, "Reduction", first sentence: "the condition μ(E) > 1 − 1/J".
21. Outline of the proofs, (xvii): "one third of a Fejér kernel".
22. List of papers: "paper final, passed two independent paper audits".

## Not applied
Optional items O1, O2, O4, O5, O6 of audit 2 and optional items 1, 3 of audit 1; reasons in `STATUS.md`.

## Not part of the merge, but out of date after it
- `targets/union-two-spectra-3/AUDIT.md`, line 63 ("draft, 14 pages, paper audit pending") and lines 53, 56 (writer-only statements).
- `targets/union-two-spectra-3/INTEGRATION.md`, lines 42, 48, 50.
