Curated by Paata Ivanisvili

# CHANGES: merge of the two paper audits of `constant-maximal-sections-analytic` (N110)

Base: commit 6803ee8d2 (paper and sheet unchanged since 1d4988c7e). No label number changed; paper 19 pages, sheet 13 pages.

## Files
- `paper/constant-maximal-sections-analytic/`: `main.tex`, `main.pdf`, `STATUS.md`, `code/check_second_order_c2.py` (two numbers in the header) changed; `code/check_second_order_c2.txt` unchanged; new: `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `code_audit1/` (9 files), `code_audit2/` (10 files). No older file had these names.
- `problems/N110-constant-maximal-sections-together-with-constant/`: `problem.tex`, `problem.pdf` changed.

## Changed sentences of the paper
1. Abstract: "nontrivial almost periodic solutions" -> "nontrivial solutions with almost periodic gradients".
2. Section 1.1: after the case of equal constants: "for d = 3 this is already in a paper of Bonnesen [Bon26, p. 271]".
3. Section 1.2, comment (1): "We prove nothing new for bodies near the ball that are only smooth" -> "For bodies near the ball that are only smooth we prove no new case of Bonnesen's question".
4. Section 1.3: two new sentences on part (i) of Problem 8.9 and its negative answer ([NRZ13, Theorem 2], [BQ, Theorem 1]).
5. Section 1.5: "real-analytic almost periodic solutions that are not affine" -> "real-analytic solutions that are not affine and have almost periodic gradients".
6. Lemma 2.5: the second function may be 0, with mu_0 = 0.
7. Remark 6.17: new sentence with the reason why K is not a ball; "w" -> "w not 0".
8. Section 7.1: "with mu_0 = 0" added.
9. Section 9, before Proposition 9.2: the sentence on other solutions names bounded derivatives and an almost periodic gradient.
10. References: [Bon26] and [BQ] added (now 20).

## Changed sentences of the sheet
1. (viii): "all derivatives of g of order at least 1 are bounded" added to the description of g.
2. (viii), last sentence: "by one reader only" -> "by one reader, and again in the two paper audits".
3. List of papers: "draft of 29 December 2026, paper audit pending" -> "paper final, passed two independent paper audits".

## Not applied
The optional improvements of both audits (see `STATUS.md`).

## For the coordinator (not changed here; state of commit 6803ee8d2)
- `problems.yaml`, block N110: the list `papers` does not contain `constant-maximal-sections-analytic` yet; `README.md`, `REPORT.md` and `catalog/openness` do not name the paper either.
- `targets/constant-maximal-sections-2/AUDIT.md`, line 52, says that Proposition 6.15, Remark 6.17 and Lemma 2.7(c) were seen by one author only. Both paper auditors have now checked them (VALID); a dated line would be enough.
- `targets/constant-maximal-sections-2/INTEGRATION.md` calls the paper a draft (history).
