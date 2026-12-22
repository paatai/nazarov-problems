Curated by Paata Ivanisvili

# Paper audit 1 of version 3 of `paper/gradient-curve-tail`

STATUS OF THIS FILE: first version (all proofs read once line by line; a second pass through Section 4 is under way).

* Audited file: `main.tex`, md5 `d6537d533ce24d67ba5a1feead8220f8` (start of the audit, 22 December 2026), 25 pages.
* Problem: N064 (Nazarov, Sodin, Volberg, GAFA 2007, Question 12.2).

## Verdict (preliminary): ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 1 (two places, one correction).

## 1. Statements

| Statement of version 3 | Checked before | My line-by-line check of the proof in this text |
|---|---|---|
| Theorem 1.1, upper bound | twice (two different proofs, each with a hostile audit and a cross-check, `targets/gradient-curve-tail-3`) | Section 4: complete and correct |
| Theorem 1.2 (Section 5) | twice (two paper audits of version 2.1, same text) | re-derived; complete and correct |
| Corollary 1.3 | once (problem sheet) | complete and correct |
| Theorem 1.4, Proposition 1.5 | twice (two paper audits) | complete and correct |
| Proposition 1.6, `5*10^4 R^3 e^{-4R}` | not checked before | complete and correct |
| Lemmas 3.3, 4.1, 4.4, 4.5, the Vitali argument, Section 4.5, form of Proposition 4.11 | rewritten steps, not checked before | each complete and correct |
| Remark after Proposition 4.9 | not checked before | the argument proves a statement for a more general `K`, see M1 |

## 2. Issues

### M1 (MINOR). Remark after Proposition 4.9, and the sentence about it in "Related work"

Proposition 4.9 is stated for the fixed `K` of (4.1). For this `K` an improved factor would give no contradiction with Theorem 1.2, because the bound for the travel time, `e^{-2T}`, dominates. The argument of the remark needs the inequality for the smaller level `K=(R/(psi sqrt(log R)))^{1/2}`. The proof of Proposition 4.9 works for all `K` between `R^{1/2}/log R` and `R^{1/2}`, so the remark becomes correct when this is said. Exact replacement texts: `code_audit1_v3/fixes.diff`.
