Curated by Paata Ivanisvili

# STATUS — paper/bumps-for-measures

Status: FINAL, version 1.3. (Version 1.1: two paper audits, ACCEPT WITH FIXES, all fixes applied; its statements and proofs are unchanged since then. The new parts of version 1.2, that is Theorem 1.6, Section 9 and Section 10: one paper audit, `AUDIT_paper_3.md`, ACCEPT WITH FIXES; the fixes concern the text around the theorems, no proof was changed. Fixes 1–11 are applied in version 1.3; the optional addition 12 is not used.)

Version 1.3, 29 December 2026, 16:32 PT (version 1.2: 29 December 2026, 12:44 PT; version 1.1: 22 December 2026, 20:32 PT; version 1.0: 22 December 2026, 04:16 PT). "Bump conditions for arbitrary measures in the two-weight problem". 31 pages, 44 references, `amsart`. Problem N019; targets `targets/bumps-for-measures` and, for Theorem 1.6 and Section 9, `targets/bumps-no-exact`; source: Nazarov–Reznikov–Treil–Volberg, J. Anal. Math. 121 (2013), arXiv:1202.2406, Section 5.2.

New in version 1.2: Theorem 1.6 (introduction) and Section 9, "The limits of one-cube conditions". No condition sup_Qβ_Q(μ)γ_Q(ν) < ∞ with β_Q(σ), γ_Q(σ) ≥ ⟨σ⟩_Q, and no family of such conditions (all of them required), is both necessary and sufficient, also not for weights; if all T_μ are bounded, then ⟨μ⟩_Q⟨ν⟩_Q → 0 at almost every point of the singular parts; what sufficient bumps must do on singular measures. The open points are now Section 10. All changes: `REVISIONS.md`, part E.

| File | md5 |
|---|---|
| `main.tex` | `ed5b1ecfd1199584766ec475e7e3ac65` (version 1.2: `edd6203e06ff727ccc7e76829da6b62b`; version 1.1: `8867853816293eb81a11d83783806604`; version 1.0: `b724827c6644ea992aa2a9e69a3372ae`) |
| `main.pdf` | `1ef40fe14a7e0462110a759d67c2864a` (contains a time stamp, changes with every build) |
| `AUDIT_paper_1.md` (0 fatal, 0 major, 11 minor; draft 1) | `1da95a355c0814feabb647a6f3b7ef15` |
| `code_audit1/fixes.diff` | `3623e488265890ee7b463c24867d1374` |
| `AUDIT_paper_2.md` (0 fatal, 2 major on the description of the literature, 12 minor; draft 1) | `f48fa4382501ce22a2787421adfd9e57` |
| `code_audit2/fixes.diff` | `b293c682196e2ffb342be2cb94cc866a` |
| `code_audit2/optional_1.diff` (in the paper) | `a1da05a1eccd05b2ed165bd539215721` |
| `SECOND_CHECK_optional.md` (VALID) | `8eaa157c8936c3a95d342b8003ee6094` |
| `optional_main_theorem.diff` (in the paper since version 1.1, see below) | `b00ca1077f6f1021e785712ad4505a05` |
| `AUDIT_paper_3.md` (0 fatal, 0 major in the mathematics, 2 major in the text, 10 minor or optional; version 1.2) | `65b2d3418b9357c15490b2df288423e6` |

Sources of the new parts, folder `targets/bumps-no-exact/`:

| File | md5 |
|---|---|
| `constructor_A_v2.md` | `59d1d362f82b9a8fb89fc3c2cd94079b` |
| `blind_reconstruction_A.md` | `8d27d40b4017830120a332338cfe6ca5` |
| `audit_hostile_A.md` | `a7667d82e82996c654df0af83de15b03` |
| `audit_hostile_A_supplement.md` | `5188fe98fc9046b976427d997ec68909` |
| `cross_check_additions.md` | `69a4b69f3e86be0d28f45c7b9e0482f9` |
| `AUDIT.md` | `a66fa46c864095acaab5ecf864a39f06` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The list of all changes is in `REVISIONS.md`.

## How often the statements were checked

The numbers are those of version 1.2. For Sections 1–8.2 they are the same as in version 1.1.

- Theorems 1.1, 1.3, 1.4, 1.5 and the rest of Sections 2–6: hostile audit and blind reconstruction of the target (details below), and both paper audits.
- Theorem 1.2 is the case p = 2 of Propositions 7.1(b) and 7.2, so for p = 2 the next line applies.
- Sections 7 and 8, (1.6), Lemma 2.2, Lemma 2.5 for p ≠ 2, Remark 3.2, Section 6.3 (densities), last paragraph of Example 6.1, Theorem 1.5(a) for general ν: added by the writer, checked line by line in both paper audits.
- Proposition 7.2 for p ≠ 2 and Remark 7.4: found by auditor 2, checked line by line by the writer (`SECOND_CHECK_optional.md`). Proposition 7.2 for p ≠ 2 was also found by auditor 1, independently.
- Remark 7.5 depends on Theorem 1.2 of Pavlov's unrefereed preprint; the remark says that the theorem is his. Nothing else in the paper depends on an unrefereed source.
- **Theorem 1.6 and Section 9:** the statements were checked by two readers in the target, see the second table. The text of the paper was compared line by line with the sources by its writer, and it was read by a paper auditor (`AUDIT_paper_3.md`, 29 December 2026: ACCEPT WITH FIXES, all fixes applied in version 1.3, no proof changed).

| Statement | Target reports (`targets/bumps-for-measures`) |
|---|---|
| Theorem 1.1 | (A3) of the hostile audit; blind report |
| Theorem 1.3, Theorem 1.5(b), (c), (d) | Theorems 1–3 of the constructor; hostile audit; blind report |
| Theorem 1.4 | (A1) of the hostile audit; blind reports A and A2 |
| Theorem 1.5(a) | the same for ν = v dx and for the atomic ν in (6.1) |
| Example 6.1, first part | blind report (9.7) |
| Example 6.2 | hostile audit and blind report |
| Example 6.3, Remark 6.4 | hostile audit (3.7) |

| New statement (version 1.2) | Statement in `targets/bumps-no-exact` | Checked by |
|---|---|---|
| Theorem 1.6(a) | Theorems 1 and 1′ | see Theorem 9.1, Corollary 9.2, Theorem 9.14 |
| Theorem 1.6(b) | Theorem 2 | see Theorem 9.15 |
| Theorem 9.1, Corollary 9.2 | Theorem 1 | hostile audit (3.1–3.5); blind reconstruction (Section 1, with another pair, and 8.1, 8.4) |
| Remark 9.3 | F4, F8 of the audit; S1 | auditor; wording from the supplement |
| Lemmas 9.4, 9.5 | Lemma 1; Lemma 1 of the blind reconstruction and its form for densities (7.5) | hostile audit (3.1); blind reconstruction; supplement (7.5) |
| Proposition 9.6 | remark on Lemma 1 = (H2) | auditor (proof); cross check, 6.2 |
| Lemma 9.7 | Lemma 2 | hostile audit (3.2); blind reconstruction, 8.4 |
| Lemma 9.8 | porosity for n = 1; (1.3), (1.5), (1.7), (7.4) of the blind reconstruction | both, for each of the two pairs; the common form (c) is new |
| Remark 9.9 | Remark 2 of the blind reconstruction, S3 | blind reader; supplement |
| Lemma 9.10, Proposition 9.12(b) | Proposition 4; (H1), Step 2 | hostile audit (3.11); blind reconstruction (Section 4); cross check, 6.1 |
| Theorem 9.11, Proposition 9.12(a) | Theorem 5 = (H1) | auditor (proof); cross check, 6.1 |
| Remark 9.13 | F4, (H4) | auditor (proof); cross check, 8 |
| Theorem 9.14 | Theorem 1′ | blind reader (proof); supplement, line by line |
| Theorem 9.15 | Theorem 2 | hostile audit (3.7); blind reconstruction (Section 2) |
| Theorem 9.16 | Theorem 3 (a)–(d), (a′), (b′), (d′) | hostile audit (3.8–3.10); blind reconstruction (Section 3, Remark 8); cross check, 5 and 9; supplement (Remarks 7, 8) |
| Remark 9.17 | F3, F6 | auditor (proof); cross check, 4; Remark 9 of the blind reconstruction |
| Remark 9.18 | F1 | auditor (example); cross check, 2.1, 2.3 |

The places where the writer changed or completed an argument of the sources are listed in `REVISIONS.md`, E3. They should be read first in the paper audit.

## Points where an audit was not followed literally

1. Where the audits word the same fix differently, one version was taken (see `REVISIONS.md`).
2. Fix 11 of audit 1: Treil and Volberg do not "ask for a simple sufficient condition that is also necessary". They write that it would be "extremely interesting to find a sufficient condition that is also necessary". The paper now says this.
3. Not used: `optional_2_*.diff` and `optional_3_one_condition.diff` of audit 1. The second one contains a new remark that only its author has checked.

## The exact condition in the introduction (version 1.1)

Both audits recommend to state the exact condition (Proposition 7.2 for p = 2) and the one-sided condition (Proposition 7.1(b) for p = 2) as a theorem in Section 1.3 and in the abstract. This was not part of the merge. It was done on 22 December 2026, 20:32 PT, by decision of the coordinator, with `optional_main_theorem.diff`: the new Theorem 1.2. It contains no new mathematics. The coordinator compared the statement with the two propositions and read the changed text; the two paper auditors have not read it. The old Theorems 1.2–1.4 are now 1.3–1.5 (`REVISIONS.md`, D).

## Notes

- References [5] and [6] (in version 1.1: [4] and [5]) are companion papers of this project: `paper/mini-observations` (final) and `paper/separated-bumps` (final since 22 December 2026, 04:43 PT; the title in [6] is the final one). Audit 2 suggested that `paper/separated-bumps` should cite Proposition 7.3 of the present paper, since it proves the same inequality for weights by another method; it does so since its version 1.1.
- Not opened: Zygmund's book, Pérez 1995, Nazarov–Treil–Volberg 1999 (quoted for well-known facts); Nikolski–Treil 2002 (see `REVISIONS.md`, E4).
