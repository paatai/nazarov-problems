Curated by Paata Ivanisvili

# STATUS: `paper/operator-carleson-embedding`

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Title:** *Testing conditions for the Carleson embedding of vector-valued Hardy spaces*. **Pages:** 18, 20 references. **Final version:** 22 December 2026, 09:31 PT.
- **Problem:** N010 (Nazarov, Treil and Volberg 1997, Section 4, question 4). The problem stays **partial**: the paper gives no characterization, and it says so in the abstract and in Section 1.5.
- **Target:** `targets/operator-carleson-embedding-2/`.
- **Paper audits** (both read draft 1): audit 1 FATAL 0, MAJOR 3 (all on credit and novelty), MINOR 9, two optional additions; audit 2 FATAL 0, MAJOR 0, MINOR 8. Both say that all numbered statements are correct and all proofs complete. Every issue is answered in `REVISIONS.md`.

| file | md5 |
|---|---|
| `main.tex` (818 lines) | `6a52abf7a1443102301574580c950d8f` |
| `main.pdf` (18 pages) | `b31aaf1ace81b22611193d1a8b2a1768` |
| `AUDIT_paper_1.md` | `c673db2840db8943a4f84db6bd7dbf71` |
| `AUDIT_paper_2.md` | `3115213b4869fb684a06cb30b35eff85` |
| draft 1, `main.tex` (audited, 17 pages) | `2b9c3c112cbec65a8ec8740cec0f006a` |
| `targets/operator-carleson-embedding-2/constructor_A.md` with errata W1 to W7 | `c4e68ee0b5a9e5995b0ee93651e805b1` |
| `targets/operator-carleson-embedding-2/audit_hostile_A.md` | `5e5ac8bf9ed97f4e3171b74727716ee4` |
| `targets/operator-carleson-embedding-2/blind_reconstruction_A.md` | `682ba820c59ea4d9c72c8c25601b8175` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; 0 errors, 0 warnings, no undefined references, no overfull or underfull boxes. The whole merged text was read once from beginning to end, and the pages were looked at. No git command that writes was run.

## Deviations from the audits
None. Where both audits correct the same place, one text was taken (see `REVISIONS.md`). Both optional additions of audit 1 are in the paper:
1. **Remark 6.2** (the proof of Rydhe's Corollary 1.11, with Hilbert's matrix and lacunary exponents, gives another explicit measure with the loss log²d). Audit 1 recommends it, because the new sentence on novelty in Section 1.3 rests on it. The proof was checked line by line at the merge and is correct. So it has two readers.
2. One sentence on the theorem of Bickel, Culiuc, Treil and Wick (Section 1.3); compared with the arXiv version.

**Statements with one reader besides the writer of the merge:** none is a numbered theorem. Remark 8.4 (one measure on the bidisc for which the adjoint test on rectangles holds and the embedding fails) and the last four sentences of Remark 6.1 (densities of rank one) come from audit 2, and the author of audit 2 did the merge. Both follow in a few lines from Theorem 7 and from the proof of Theorem 5(b). They can be removed without any other change than the reference to Remark 8.4 after Theorem 7.

## State of the results
Every numbered theorem passed the hostile audit and the blind reconstruction of the target (S1 to S7 and S10 of `blind_statements_A.md`; partly level 2, see `AUDIT.md` there) and both paper audits.

| paper | target | sheet N010 |
|---|---|---|
| Theorem 1 (all bounded analytic functions on boxes suffice) | S1 | Theorem 2(a) |
| Theorem 2 (small families of test functions lose log²d) | S2 | Theorem 2(b) |
| Theorem 3 (families of operator functions, N columns) | S3 | Theorem 2(c) |
| Corollary 4 (low McMillan degree, products z^N; dim H infinite) | S4, S5 | Theorem 2(c), (d) |
| Theorem 5 (conditions with a symmetry lose log²d) | S6 | Theorem 3 |
| Theorem 6 (adjoint test on boxes loses exactly log d) | S7 | Theorem 4 |
| Theorem 7 (bidisc: adjoint test on rectangles is not sufficient) | S10 | Theorem 5 |

Items that were not checked twice in the target, and now have two complete checks by the paper audits: Appendix A; Lemmas 7.4 and 8.1; the constant 10 in Theorem 5(b); the proof of Lemma 8.3; the text after Theorem 5. In Remark 5.2 the count of the vectors was wrong; it is corrected (found by both audits), and the result did not change.

**Left out, because only the hostile audit of the target covers them:** S8 and S9 (Theorem 4(ii), Theorem 5(i) and Corollary 5A of `constructor_A.md`). The paper does not mention them.

## What is claimed as new
Theorems 2 and 3 with Corollary 4; the consequence (c) in Theorem 5; the upper bound in Theorem 6 for H²; all "as far as we know". Not claimed as new: the order log²d in Theorem 5(b) (Remark 6.2), the use of lacunary monomials in the example (Rydhe 2018), the construction for Theorem 7 and its two estimates (Limani, Perfekt and Rydhe, unrefereed), the symmetrization (Chalmoukis and Dayan).

## Literature
Opened and compared at the two audits or at the merge: [NTV], [Go], [Ry1], [Ry2], [BP], [CD], [LPR], [Ha], [Ma], [PTW], [BCTW] (theorems that are quoted), [Tr] (Section 2). Not opened: [Ca], [Ch], [DP], [Ka], [NPTV], [Pa] (cited through the papers above), [Ga], [Po] (standard theorems).
