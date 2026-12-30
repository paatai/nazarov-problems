Curated by Paata Ivanisvili

# STATUS — paper/trace-reconstruction-upper-bound

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"An improved upper bound for worst-case trace reconstruction". Version 1.0, 29 December 2026, 20:53 PT. Problem N203 (Nazarov–Peres 2017, Section 1), partial result: log T(n) ≤ C(log n)^2.55 for fixed q, δ; the order of growth stays open. Target: `targets/trace-reconstruction-window-2`.

| | |
|---|---|
| Pages | 14, 13 references, `amsart` |
| `main.tex` | md5 `4b81ff3389f69fb099448a50ec3291c0` (audited version 0.1: `9885b4ad03e8681da67aff95acf13dc2`) |
| `main.pdf` | md5 `cb1edff4750cd78e2766ee1c69f98b04` (contains a time stamp, changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 `6404e93bad1052f2d4caf0ad13ba666f`: ACCEPT WITH FIXES (0 fatal, 0 major, 4 minor, 2 cosmetic, paper and sheet together); programs in `code_audit1/` |
| Audit 2 | `AUDIT_paper_2.md`, md5 `6b428dfdc2943dc30d87e0c96832b342`: ACCEPT WITH FIXES (0 fatal, 0 major, 2 minor, 5 cosmetic, paper and sheet together); programs in `code_audit2/` |
| Changes | `code_audit1/merged_fixes.diff` (version 0.1 against version 1.0) |

Both auditors were new readers and derived every step of all proofs again, independently of each other. No theorem, lemma, constant or proof was wrong, and none was changed. In the proofs one definition (Lemma 5.4(a)) and one remark (Section 5.5) were added. No number of a section, theorem, lemma or equation changed. (In the reports the program folders are called `n203_paper_audit1_code/` and `n203_paper_audit2_code/`.)

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, no warnings, no undefined references, no overfull or underfull boxes.

## Fixes of the two paper audits

| Item | Place | What was done |
|---|---|---|
| Audit 1 P1, S1 (minor) = audit 2 nos. 1, 4 (minor) | Section 1.3; sheet, *Credits* | credit to Burudgunte, Valiant and Wang for the strategy; text of audit 2, with their Definition 3 (the means E_xT_I) from audit 1. Audit 1 also: [UB1, Theorem 1] has the same bound as [UB2] |
| Audit 1 P2 (minor), audit 2 no. 3 (cosmetic) | abstract | before, the exponent was 3; the methods come from two manuscripts; the lower bound is unrefereed; "for all n ≥ 2" |
| Audit 1 P3 (minor) = audit 2 optional 5 | Section 1.3; references [QLB], [UB1], [UB2]; the six corresponding places on the sheet | origin of the three manuscripts: the author line names an organization and no person; according to the accompanying documents they were produced by an automated system. The name is not given, because of the rules of this project |
| Audit 1 P4 (cosmetic) = audit 2 optional 2 | Section 8.1 | "about 2.47" by a numerical computation; both auditors found the same number 5.48 in place of 5.71 (`code_audit1/remark_8_1.py`, `code_audit2/d_witness.py`) |
| Audit 1 P5 (cosmetic) | Section 1.2 | the places depend only on x and y |
| Audit 2 no. 2 (cosmetic) | proof of Lemma 5.4(a) | \|u\| is the Euclidean norm |
| Audit 2 no. 7 (cosmetic) | Section 1.4 | "a weighted sum over families of at most 4k places" |
| Audit 2 no. 5 (cosmetic) | sheet, idea of the proof | the window of the Fourier sums is much longer than 1/S |
| Audit 2 no. 6 (cosmetic) | sheet, *The end*; list of papers | what is used of the disc \|u\| ≤ 1; the paper proves the parts of [UB1], too |

**Optional items that were applied:** audit 2, optional 3: (1.1) and Question (1) hold for every fixed δ in (0,1), as [QLB, Theorem 1.1] says and as the sheet already had it. Audit 2, optional 4: Section 5.5, the factor ζ_r⁰ = 1 if j_r = j_(r+1). Audit 1, optional 3: pointer to [UB2, (3.29)] at (5.11).

**Optional items that were not applied:** audit 1, optional 1 (the condition g(λ) ≤ 2.895 in Lemma 3.2(ii) is not needed; with two changes the exponent could be about 2.41): one reader, it would change constants, and the gain is only numerical; the proof of the first part is in the report. Audit 1, optional 2 (earlier refereed work for q ≤ n^(−κ), κ > 1/3): known to the auditor only from other introductions. Audit 2, optional 1 (b ≤ 1 is not used in Lemma 4.1): no error; the statement of the lemma would change without need.

Merged by paper auditor 1. Every changed place was read again in the compiled PDFs. The combined text in Section 1.3 was read by the merger only.

---

## Record of version 0.1 (29 December 2026, 20:18 PT; `main.tex` md5 `9885b4ad03e8681da67aff95acf13dc2`)

This is the record of the audited draft. Since then two new readers have checked every item of the table, including those that only the integrator had read (the constants 0.71, 250, 0.46 and Sections 1 and 8), and all points of the list "Points for the paper auditors".

- **Title:** *An improved upper bound for worst-case trace reconstruction*. Version 0.1, 29 December 2026, 20:18 PT. 14 pages, 13 references, `amsart`.
- **Problem:** N203 (Nazarov–Peres 2017, Section 1), partial result: upper bound log T(n) ≤ C(log n)^2.55 for fixed q, δ. The order of growth stays open. Target: `targets/trace-reconstruction-window-2`.
- **Build:** three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, no overfull or underfull boxes; auxiliary files removed.

| File | md5 |
|---|---|
| `main.tex` | 9885b4ad03e8681da67aff95acf13dc2 |
| `code/constants.py` | 42ef37e139b5bff4dfeef660aa28eb1b (exact check of all numerical inequalities; the proofs do not need it) |
| `code/phase_test_on_words.py` | bad1cafee396d26c1ef84a26b1a09473 (Lemmas 3.2 and 4.1 on 847 real pairs of words, no violation; evidence only) |

### Statements and how they were checked

"Record" = hostile audit and blind reconstruction, `targets/trace-reconstruction-window-2/AUDIT.md`.

| Item | Checked by |
|---|---|
| Theorem 1.1 (upper bound), Theorem 1.2 (pairs of words) | record (Theorem M, Proposition S) |
| Lemma 2.1 (transfer) | record (Lemma 6.1 = Lemma C) |
| Lemma 3.1 (matching) | record; it is Lemma 3.2 of [UB2], with proof |
| Lemma 3.2 (pairs and a witness) | record (Lemma A), but with the constants 0.715, 2600, 0.4615. The constants here (0.71, 250, 0.46) were checked by the integrator only |
| Lemma 4.1 (phase test) | record (Lemma B), with 2600 in place of 250 |
| Proposition 5.1 and Lemmas 5.2–5.5 (one step) | record (Proposition 5.1), with C₁ = 7804 in place of 754 |
| Lemmas 6.1–6.3 (induction) | record (proof of Proposition S) |
| Sections 1 and 8 (comparison, idea, remarks, questions) | new text; no check yet |

The writer is also the hostile auditor of the target. So the paper has had no reading by a new reader.

### What is new, and what is not

New as far as we can tell: the phase test of [UB1] inside the step of [UB2], which lowers the cost of one step from 7.98 to 5.84; geometric sums inside the disc for all letters, so that no factor n per letter is lost. From [UB1] and [UB2] (unrefereed manuscripts without named human authors): everything else in the proof; each statement is cited and proved.

### Points for the paper auditors

1. Lemma 3.2: the changed constants; the integration of (3.2) over J; the case λ < 0.
2. Lemma 4.1: that all products are balanced; the cases i = 1, i = L, L = 1 in (4.5); the values ∞ of g and h.
3. Section 5: the order of the constants; Lemma 5.4 (bent contour, bound (a)); the merging of the places with coincidences, (5.11).
4. Lemma 6.2: no circle between C₅ and the bound for the heights. Lemma 6.3: the number of factors.
5. Lemma 2.1: R may be very small (q < 1/n) or very large (q → 1).
6. Section 1.3: is the credit to [UB1] and [UB2] complete and fair? Section 8: is every remark marked as a remark?

### Sources

`targets/trace-reconstruction-window-2/`: `constructor_A.md` 57480c988c995082aa3d41b98272e7e0; hostile audit 67ab2ea888df2a31fd61efcd5a8ea42d; blind reconstruction f3eaea79dfbcf09fab2b92f7b0feb1aa. [UB2]: TeX source, `multiscale.tex` 6267be780b8f4df6b7eb3630ee5bcc21, `contour.tex` 350e52a7b62255c0806dcbf0e3f0fb87, `separation.tex` 5d4743c7b067099e0a424caeecc9a486. [UB1]: TeX source, `part-1.tex` 911049984866d60293bcba3df7efc9cf.
Opened for the references: Nazarov–Peres (arXiv v1, p. 1), Chen–De–Lee–Servedio (arXiv, Fact 20), Chen–De–Lee–Servedio–Sinha (arXiv, Theorem 6), Burudgunte–Valiant–Wang (arXiv page). Bibliographic data: Crossref, DataCite, arXiv. Not opened: the two papers of Chase, De–O'Donnell–Servedio, Hoeffding (quoted for well-known statements; data checked).
