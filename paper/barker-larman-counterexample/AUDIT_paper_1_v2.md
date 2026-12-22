Curated by Paata Ivanisvili

# Paper audit 1 of version 2: `paper/barker-larman-counterexample`

"Planar convex bodies are not determined by the lengths of their chords tangent to a disc", version 2, 28 pages. Problem N116, target `barker-larman-analytic`.

Audited file: `main.tex`, md5 f2a4716ca0840132d61f1596fdb6ad52 (1289 lines). Start 03:32 PT, first version of this report 04:40 PT, 22 December 2026. `AUDIT_paper_2_v2.md` and `code_audit2_v2/` were not opened.

**FIRST VERSION. The proof reading is complete; the numerical part and the comparison with the target are still in progress.**

## 1. Verdict (preliminary)

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 2.** The two fixes are one clause each in Remark 12.4; the theorems and proofs do not change.

| New in version 2 | Result of this reading |
|---|---|
| Theorem 3 (real-analytic bodies), formula (1.4) | **proof complete and correct** |
| Proposition 11.1 and the proof of Theorem 3 from it | complete and correct |
| Lemma 11.2 (formal solution), (11.10) | complete and correct |
| Lemma 11.3 (approximate families, the time shift), (11.16), (11.17) | complete and correct |
| Lemma 11.4 (linear problem, poles on two arcs), uniform in the width | complete and correct |
| Lemma 11.5 (one step, quadratic error) | complete and correct |
| Proposition 11.6 (the limit) | complete and correct |
| Lemma 11.7 and the end of the proof | complete and correct |
| Remark 12.4 (the function f is never a trigonometric polynomial) | correct; two clauses should be added (issues 1 and 2) |
| Changed sentences in the abstract and in Sections 1.2-1.5 | correct |
| Sections 2-10 | identical with version 1 (lines 218-855 of commit 33850f4c = lines 236-873 of version 2) |
