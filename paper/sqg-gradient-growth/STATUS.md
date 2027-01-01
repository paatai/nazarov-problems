Curated by Paata Ivanisvili

# Status — paper/sqg-gradient-growth, version 3

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- Merged 10:13 PT, final 13:41 PT, 22 December 2026. Title: Lower bounds for gradient growth in the critical surface quasi-geostrophic equation (unchanged). 23 pages.
- `main.tex` md5 `6403fb03c1bfeac030a501c09ff29f97`, `main.pdf` md5 `2caf0e3ca408164044727fa4c1c7937e` (the PDF changes with every build). Before the note of 31 December 2026 (end of this file): `fd7b1b40107199de638f3915a84ef0f6` and `130d3a1b4134fb88cf18b694788eb5ca`.
- Problem N165, which stays partial. Target: `targets/sqg-gradient-growth-4` (hostile audit VALID, blind reconstruction VALID; record in `AUDIT.md` there).
- Replaces version 2 (`main_v2.tex` md5 077bc4faf5dbc00844b0e69fe63b63f2, `main_v2.pdf` md5 45e154a8dbbdcb0b66e6dd28ef914bf9, 11 pages, record in `STATUS_v2.md`). **`main_v2.pdf` has to stay in this folder:** Remark 1.1 quotes three results whose proofs are only there.

## Paper audits (both of draft 2, `main.tex` md5 9fbc012852d9a26f7630fbd94134977d, 22 pages)
- `AUDIT_paper_3_1.md` (md5 e25dbfd1abc726b25a1cd2e337fd2be4): ACCEPT WITH FIXES, 0 fatal, 0 major, 9 minor. `code_audit_v3_1/fixes.diff` md5 715e0f6245ef9c6dc3476fbfafb1a305.
- `AUDIT_paper_3_2.md` (md5 bf8c2618b12836a5241318c06574b3a7): ACCEPT WITH FIXES, 0 fatal, 0 major, 10 minor. `code_audit_v3_2/fixes.diff` md5 60ab3ecd66e37f165b2c1ac42d10db36.

Both auditors derived every statement and every proof again and found them correct and complete. The merger is the author of audit 3_2.
**Applied:** all 19 fixes, and one wording that the hostile audit of the target asks for. The answer to every finding is in `REVISIONS.md`, section "Version 3, merged".
**Deviations from the audits:** three, all in wording; see `REVISIONS.md`.
**Added after the audits:** Remark 1.2 (which results have two independent proofs). No auditor has seen it; nothing in the paper depends on it.

## Results, and what covers them
| in the paper | content | first proof (printed) | second, independent proof |
|---|---|---|---|
| Theorem 1, lower bounds | G(M) ≥ c_α M^α for every α < 2/3, on 𝕋² and ℝ² | from Theorems 2 and 3; hostile audit VALID, both paper audits | from the second proofs of Theorems 2 and 3 |
| Theorem 1, upper bounds | G(M) ≤ Ce^{CM} | known (Miao–Xue), as in version 2 | – |
| Theorem 2 | torus, viscosity κ: gradient ≥ cκ^{−2/3+10ε} before the time log(1/κ) | Sections 3–7; hostile audit VALID, both paper audits | `targets/sqg-gradient-growth-4/blind_reconstruction_A.md` (level 1, hints not opened) |
| Theorem 3 | sup_t‖∇θ(t)‖_∞ ≤ G_ℝ(M)‖∇θ₀‖_∞ for periodic data of mean zero; G_𝕋(M) ≤ G_ℝ(2M) | Section 8; Theorem 2 of version 2 (final), proof unchanged | `targets/sqg-gradient-growth-2/blind_reconstruction_B.md`, Section 7 |
| Remark 1.1 | three facts from version 2, quoted | version 2 (final) | see `STATUS_v2.md` |

**How far the second proof of Theorem 2 has been checked.** It was read completely by two readers, each once: by the recorder of the target (see `AUDIT.md` there) and by the merger, before Remark 1.2 was written. Both found no gap. The merger also recomputed the comparisons of powers of κ (its Sections 0, 3 and 5–8) in exact arithmetic. This is not a hostile audit. The paper does not depend on this proof.

A proof of a weaker result (every exponent below 3/5) by a third method is in `targets/sqg-gradient-growth-3/blind_reconstruction_A.md` (by the merger). It is not used and not mentioned in the paper.

## Sources
| file | md5 |
|---|---|
| `targets/sqg-gradient-growth-4/proof_A.tex` | 24a8c78163f9b2cc7f594879b2e3d167 |
| `targets/sqg-gradient-growth-4/constructor_A.md`, audited version (errata were appended later) | ec5f9fdb1d0544f0ae35fce822c92f82 |
| `targets/sqg-gradient-growth-4/audit_hostile_A.md` | 2a8d37dbfb6856014bf7f30ca4d5d5cb |
| `targets/sqg-gradient-growth-4/blind_reconstruction_A.md` | 4f8b42631de264741611f1a723b8fe48 |
| `targets/sqg-gradient-growth-2/blind_reconstruction_B.md` | fc4638b7ac8f2e97d6bc4759ebe592d0 |
| `main_v2.tex` | 077bc4faf5dbc00844b0e69fe63b63f2 |

## Literature
References that are new against version 2, data compared with Crossref on 22 December 2026: Constantin–Majda–Tabak 1994, Denisov 2009, Dritschel 1988, Holm–Marsden–Ratiu–Weinstein 1985, Killworth–McIntyre 1985, McIntyre–Shepherd 1987, Wang–Zuo 2023; Jeong–Yao–Zhou 2025 is a preprint. Opened: Killworth–McIntyre (formula (5.15), p. 478, is the density p), McIntyre–Shepherd ((7.11) is −p), Denisov, Jeong–Yao–Zhou, Wang–Zuo, He–Kiselev, Kiselev–Nazarov. Of Dritschel only the abstract, of Holm et al. only the data. No lower bound for G was found in the literature.

## Build
pdfTeX, three runs in /tmp of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull or underfull boxes. No proof uses a computation; the scripts in `code_v3/`, `code_audit_v3_1/` and `code_audit_v3_2/` are checks. No git command that writes was run.

## Note on a later result (31 December 2026, 21:39 PT; the paper stays FINAL)
The lower bound G(M) ≥ c_α M^α is proved for every α < 1 since 30 December 2026: Theorem A on the sheet N165, `targets/sqg-gradient-growth-7/AUDIT.md` (hostile audit and blind reconstruction), `paper/sqg-gradient-growth-2` (final, two paper audits). Until now this paper did not say so; it said only that a larger power than 2/3 had not been tried. One dated note was added at the end of Section 1.5. No theorem, no proof and no number changed, and the version number stays. **The new sentences were not read by the paper auditors.** Exact text: `REVISIONS.md`, last section. The old and the new PDF were compared word by word; there is no other difference; 23 pages as before. Build: three runs of pdflatex; no warning, no undefined reference, no overfull box.
