Curated by Paata Ivanisvili

# STATUS: paper/sqg-gradient-growth-2 (problem N165)

Status: FINAL (version 1.1, two paper audits merged)

**30 December 2026, 09:45 PT: dated note in Remark 8.1.** The remark says that an exponent above 1 needs a large ‖∇u‖_∞. This is true but weak, because ‖∇u‖_∞ is large in every thin front (found by the hostile auditor of `targets/sqg-gradient-growth-8`). The note names the quantity that matters, −e·∂_eu at the points of largest gradient. No theorem and no proof changed. `main.tex` md5 93cde3261a59bdf9bc83489151b7e718 (before: cd1976b0b03fd9c4b9578155f1689a7b), `main.pdf` 13 pages.

"Every power below one for the gradient growth in the critical surface quasi-geostrophic equation". Version 1.1, 30 December 2026, 03:11 PT, 13 pages, amsart, 18 references. Target: `targets/sqg-gradient-growth-7`. N165 stays partial.

| file | md5 |
|---|---|
| main.tex | cd1976b0b03fd9c4b9578155f1689a7b |
| main.pdf | f3039eb15689f31472bca9eb643bc4b5 (contains a time stamp) |
| AUDIT_paper_1.md: ACCEPT WITH FIXES, 0 fatal, 0 major, 3 minor, 2 cosmetic | 797390b66cb96c1175e799372dd483c4 |
| AUDIT_paper_2.md: ACCEPT WITH FIXES, 0 fatal, 1 major (a wrong sentence on the work of others), 5 minor, 4 cosmetic | eeeb540b570026ab72dc4019ddda5bea |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no undefined references, no overfull lines (one page 1.5 pt too high).

## Paper audits
The two auditors are different readers; neither saw the other report before the merge. Both derived all steps again and found all statements valid, among them the places that only the integrator had read before (new proof of Lemma 7.1, constant 1 in Lemma 7.2, K ≥ 40+12C₀ in Proposition 7.4). All necessary fixes of both reports are applied, and three explanations. Old and new texts, reasons and the optional items that were left out: `REVISIONS.md`.

| fix | place |
|---|---|
| M1: A2 issue 1 (major), A1 issue 2 | Section 1.2, Chen and Zhang |
| M2: A2 issue 5, A1 issue 1 | Section 1.2, [KN] and [HK] |
| M3: A2 issue 4 | Section 1.3, first sentence |
| M4: A2 issue 6, A1 optional 2 | Section 1.3 |
| M5: A2 issue 10 | Section 1.3 |
| M6a: A2 issue 3, A1 issue 5 | proof of Lemma 3.2 |
| M6b: A2 issue 3, A1 issue 5 | proof of Lemma 3.3 |
| M7: A2 issue 2 | proof of Lemma 3.3, function q |
| M8: A2 issue 8 | proof of Lemma 5.1, Conclusion |
| M9: A2 issue 7, A1 issue 4 | Section 6.2 |
| M10: A2 issue 9, A1 issue 3 | References, [CEF2] |
| O1: A2 optional 1 | Remark 8.1 |
| O2: A2 optional 2, A1 optional 1 | proof of Lemma 6.1, front zone |
| O3: A2 optional 3; A1, table, Lemma 7.2 | proof of Lemma 7.2 |

Programs of the audits (small tests, no part of a proof): `code_audit1/` (elementary inequalities, steady flow, sign of J; `fixes.diff` is the patch proposed in A1), `code_audit2/` (steady flow, trajectories).

## Sources
| source | md5 |
|---|---|
| T: proof_A.tex, the audited text | c21b921b956a8ccd98573608d59ad23e |
| H: hostile audit, VALID | 667a802dff37c3af3251fa78c34e812d |
| B: blind reconstruction, PROVED at level 2 (statements of the lemmas known, no proofs) | 5d33788cfbbe77dd8eb5084c2f422c2f |

The integrator (writer of version 1) is the author of B. So B and the integrator count as one reader.

**Numbering.** Section k of T is Section k+1 here (T, Lemma 3.1 = Lemma 4.1, and so on). T, Theorem 1.1 = Theorem 1.2; T, Theorem 7.1 = Theorem 1.1.

## Deviations from T
1. *Lemma 7.1:* new proof of the first inequality, from B (bathtub principle). Checked by both paper auditors.
2. *Lemma 7.2:* the constant C₃ of T is 1, by the signs on the axes, from B. *Proposition 7.4:* K ≥ 40+12C₀ accordingly. Checked by both paper auditors.
3. Issues 2, 3, 4, 6 of H (cosmetic) are carried out with his texts; issue 1: the paragraph after Theorem 1.2; issue 5 does not arise.
4. The comparison theorem of the earlier paper is Theorem 3 of version 3 (T calls it Theorem 1.3, which is wrong).
5. Version 1.1: the function q and the range of x₁ in Lemmas 3.2, 3.3 (the texts in T, Lemmas 2.2, 2.3, have the same two inaccuracies), and the set {ψ_b ≤ 7/8} in Lemma 5.1.
6. Introduction, credits (Section 1.2) and Remark 8.1 are not in T.
All other proofs are those of T, word for word (compared by both auditors).
