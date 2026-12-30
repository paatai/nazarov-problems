Curated by Paata Ivanisvili

# STATUS — paper/trace-reconstruction-upper-bound

Status: DRAFT, paper audit pending

- **Title:** *An improved upper bound for worst-case trace reconstruction*. Version 0.1, 29 December 2026, 20:18 PT. 14 pages, 13 references, `amsart`.
- **Problem:** N203 (Nazarov–Peres 2017, Section 1), partial result: upper bound log T(n) ≤ C(log n)^2.55 for fixed q, δ. The order of growth stays open. Target: `targets/trace-reconstruction-window-2`.
- **Build:** three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, no overfull or underfull boxes; auxiliary files removed.

| File | md5 |
|---|---|
| `main.tex` | 9885b4ad03e8681da67aff95acf13dc2 |
| `code/constants.py` | 42ef37e139b5bff4dfeef660aa28eb1b (exact check of all numerical inequalities; the proofs do not need it) |
| `code/phase_test_on_words.py` | bad1cafee396d26c1ef84a26b1a09473 (Lemmas 3.2 and 4.1 on 847 real pairs of words, no violation; evidence only) |

## Statements and how they were checked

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

## What is new, and what is not

New as far as we can tell: the phase test of [UB1] inside the step of [UB2], which lowers the cost of one step from 7.98 to 5.84; geometric sums inside the disc for all letters, so that no factor n per letter is lost. From [UB1] and [UB2] (unrefereed manuscripts without named human authors): everything else in the proof; each statement is cited and proved.

## Points for the paper auditors

1. Lemma 3.2: the changed constants; the integration of (3.2) over J; the case λ < 0.
2. Lemma 4.1: that all products are balanced; the cases i = 1, i = L, L = 1 in (4.5); the values ∞ of g and h.
3. Section 5: the order of the constants; Lemma 5.4 (bent contour, bound (a)); the merging of the places with coincidences, (5.11).
4. Lemma 6.2: no circle between C₅ and the bound for the heights. Lemma 6.3: the number of factors.
5. Lemma 2.1: R may be very small (q < 1/n) or very large (q → 1).
6. Section 1.3: is the credit to [UB1] and [UB2] complete and fair? Section 8: is every remark marked as a remark?

## Sources

`targets/trace-reconstruction-window-2/`: `constructor_A.md` 57480c988c995082aa3d41b98272e7e0; hostile audit 67ab2ea888df2a31fd61efcd5a8ea42d; blind reconstruction f3eaea79dfbcf09fab2b92f7b0feb1aa. [UB2]: TeX source, `multiscale.tex` 6267be780b8f4df6b7eb3630ee5bcc21, `contour.tex` 350e52a7b62255c0806dcbf0e3f0fb87, `separation.tex` 5d4743c7b067099e0a424caeecc9a486. [UB1]: TeX source, `part-1.tex` 911049984866d60293bcba3df7efc9cf.
Opened for the references: Nazarov–Peres (arXiv v1, p. 1), Chen–De–Lee–Servedio (arXiv, Fact 20), Chen–De–Lee–Servedio–Sinha (arXiv, Theorem 6), Burudgunte–Valiant–Wang (arXiv page). Bibliographic data: Crossref, DataCite, arXiv. Not opened: the two papers of Chase, De–O'Donnell–Servedio, Hoeffding (quoted for well-known statements; data checked).
