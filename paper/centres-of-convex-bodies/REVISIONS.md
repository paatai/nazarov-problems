Curated by Paata Ivanisvili

# REVISIONS — paper/centres-of-convex-bodies

## Version 2, final (29 December 2026, 17:43 PT): fixes of both paper audits

Both audits of the new parts of version 2 (`audit1_v2.md`, `audit2_v2.md`): ACCEPT WITH FIXES, no fatal or major point. `main.tex` md5 bb94205b02d96a92c62a80a9003d0d22, 32 pages (audited draft: 4f5184e4a55226280d63d6ad270c8d49). No statement, constant, proof idea or number changed. The table in `STATUS.md` gives the source of every fix.

1. **Abstract:** the constant for s, g and the mean width is best possible; the bound by the circumradius for s, g is named among the results that rest on a computation.
2. **Section 1.6:** two sentences after Theorem 6: the proof of (a) uses no computation, the last step of (b) does. The bound by 1/12 of the perimeter for g, b is credited to [NRY].
3. **Section 1.7, first paragraph (old text):** [NRY] treat for d = 2 also the perimeter, that is, the entry for the mean width.
4. **Section 1.8:** "For Theorem 6(a)", "For Theorem 6(b)", "For Theorem 7" at the beginning of three sentences.
5. **Section 9.2:** the case s = 0. **Remark 9.2(b):** for d = 2 the lower number is 0.
6. **Section 9.3, Step 3:** three reasons added (A is an arc; the whole arc up to the bisector lies in N; the second derivative is negative except for at most two values).
7. **Section 9.5:** rounding of the library functions in the second program.
8. **Remark 9.4:** the conclusion is written out.
9. **New files:** the two reports, `code_audit1_v2/`, `code_audit2_v2/`. The folder `code/` is unchanged.

## Version 2 (29 December 2026, 15:33 PT): the Steiner point against the centroid and the circumcentre

Version 1 (22 December 2026, 14:32 PT, final after two paper audits): `main.tex` md5 a17707275490ab1e39f966c4a76a98ae, 26 pages. Version 2: `main.tex` md5 4f5184e4a55226280d63d6ad270c8d49, 32 pages. All numbers of theorems, lemmas, propositions, sections and formulas of version 1 are unchanged, except that "Open questions" is now Section 10. No proof of version 1 was changed.

**Source.** `targets/centres-revolution-positivity`, Part A (hostile audit and blind reconstruction passed; `AUDIT.md` there).

1. **Title page:** the line "Version 2, 29 December 2026".
2. **Abstract:** three sentences on the Steiner point; the last sentence (computations) now names three proofs instead of two.
3. **Table 1:** new entries: row s, g: diam K: 1/6 (d = 2); mean width: (d−1)/(2(d+1)γ_d), every d; R: 1/3 (d = 2). Row s, o: mean width: ϰ = 0.1945… (d = 2). Caption: ϰ. Sentence after the table: equality in the last entry.
4. **New Section 1.6** with Theorem 6 (s and g: (a) mean width, every d ≥ 2; (b) diameter and circumradius, d = 2) and Theorem 7 (s and o, mean width, d = 2, with the bodies of equality). The old Sections 1.6 and 1.7 are now 1.7 and 1.8.
5. **What was known:** credit to McMullen (Mathematika 31 (1984)) for Theorem 5(b) with ≤ in place of <, and so for the upper bound in the row s, i, mean width. "The pair s, g … are in [Iva]" now says that these are the bounds by the width.
6. **Organization:** five sentences on Section 9.
7. **New Section 9** (5.5 pages): 9.1 Lemma 9.1, d∫w_K(θ)|⟨θ,e⟩|dσ < w̄(K)/γ_d; 9.2 proof of Theorem 6(a); Remark 9.2: (a) second proof of Theorem 5(b), (b) |s−b| < ((d−1)/(2dγ_d))·w̄(K); 9.3 proof of Theorem 7; 9.4 and 9.5 proof of Theorem 6(b); 9.6 Remark 9.4: for d → ∞ the best constants for s, g relative to the diameter and R tend to 1 and 2.
8. **Section 10 (open questions), item on the Steiner point:** the settled entries are removed; references to Remarks 9.2(b) and 9.4; for s, i and R the lower bound is now 1.2017… if d ≥ 4 (Durocher's thesis, Theorem 4.22; the formula 1+ζ−ζ²−ζ³+ζ⁴ is given) in place of 1.1153….
9. **References:** two new ones, [Dur] and [McM]; the later ones are renumbered.
10. **Code:** `cert_N121_diam.py`, `check_A3_laststep.cpp` and their outputs. Only comment lines at the beginning of the two programs were changed against the versions of the target; both were run again after the change.
