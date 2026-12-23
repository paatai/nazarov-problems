Curated by Paata Ivanisvili

# STATUS — paper/bumps-for-measures

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

Version 1.0, 22 December 2026, 04:16 PT. "Bump conditions for arbitrary measures in the two-weight problem". 18 pages, 35 references, `amsart`. Problem N019; target `targets/bumps-for-measures`; source: Nazarov–Reznikov–Treil–Volberg, J. Anal. Math. 121 (2013), arXiv:1202.2406, Section 5.2.

| File | md5 |
|---|---|
| `main.tex` | `b724827c6644ea992aa2a9e69a3372ae` |
| `main.pdf` | `bac04e9ec7058cb2f61936be1c551711` (contains a time stamp, changes with every build) |
| `AUDIT_paper_1.md` (0 fatal, 0 major, 11 minor) | `1da95a355c0814feabb647a6f3b7ef15` |
| `code_audit1/fixes.diff` | `3623e488265890ee7b463c24867d1374` |
| `AUDIT_paper_2.md` (0 fatal, 2 major on the description of the literature, 12 minor) | `f48fa4382501ce22a2787421adfd9e57` |
| `code_audit2/fixes.diff` | `b293c682196e2ffb342be2cb94cc866a` |
| `code_audit2/optional_1.diff` (in the paper) | `a1da05a1eccd05b2ed165bd539215721` |
| `SECOND_CHECK_optional.md` (VALID) | `8eaa157c8936c3a95d342b8003ee6094` |
| `optional_main_theorem.diff` (**not** in the paper, see below) | `b00ca1077f6f1021e785712ad4505a05` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The list of all changes is in `REVISIONS.md`.

## How often the statements were checked

- Theorems 1.1–1.4 and the rest of Sections 2–6: hostile audit and blind reconstruction of the target (details below), and both paper audits.
- Sections 7 and 8, (1.5), Lemma 2.2, Lemma 2.5 for p ≠ 2, Remark 3.2, Section 6.3 (densities), last paragraph of Example 6.1, Theorem 1.4(a) for general ν: added by the writer, checked line by line in both paper audits.
- Proposition 7.2 for p ≠ 2 and Remark 7.4: found by auditor 2, checked line by line by the writer (`SECOND_CHECK_optional.md`). Proposition 7.2 for p ≠ 2 was also found by auditor 1, independently.
- Remark 7.5 depends on Theorem 1.2 of Pavlov's unrefereed preprint; the remark says that the theorem is his. Nothing else in the paper depends on an unrefereed source.

| Statement | Target reports |
|---|---|
| Theorem 1.1 | (A3) of the hostile audit; blind report |
| Theorem 1.2, Theorem 1.4(b), (c), (d) | Theorems 1–3 of the constructor; hostile audit; blind report |
| Theorem 1.3 | (A1) of the hostile audit; blind reports A and A2 |
| Theorem 1.4(a) | the same for ν = v dx and for the atomic ν in (6.1) |
| Example 6.1, first part | blind report (9.7) |
| Example 6.2 | hostile audit and blind report |
| Example 6.3, Remark 6.4 | hostile audit (3.7) |

## Points where an audit was not followed literally

1. Where the audits word the same fix differently, one version was taken (see `REVISIONS.md`).
2. Fix 11 of audit 1: Treil and Volberg do not "ask for a simple sufficient condition that is also necessary". They write that it would be "extremely interesting to find a sufficient condition that is also necessary". The paper now says this.
3. Not used: `optional_2_*.diff` and `optional_3_one_condition.diff` of audit 1. The second one contains a new remark that only its author has checked.

## Open editorial point

Both audits recommend to state the exact condition (Proposition 7.2 for p = 2) and the one-sided condition (Proposition 7.1(b) for p = 2) as a theorem in Section 1.3 and in the abstract. This was not part of the merge. `optional_main_theorem.diff` does it; it applies to the present `main.tex` (`patch -p1`), contains no new mathematics, and was compiled without warnings (18 pages).

## Notes

- References [4] and [5] are companion papers of this project: `paper/mini-observations` (final) and `paper/separated-bumps` (final since 22 December 2026, 04:43 PT; the title in [5] is the final one). Audit 2 suggests that `paper/separated-bumps` should cite Proposition 7.3 of the present paper, since it proves the same inequality for weights by another method.
- Not opened: Zygmund's book, Pérez 1995, Nazarov–Treil–Volberg 1999 (quoted for well-known facts).
