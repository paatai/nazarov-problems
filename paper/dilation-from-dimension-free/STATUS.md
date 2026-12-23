Curated by Paata Ivanisvili

# STATUS: "From the dimension-free dilation inequality to the sharp one: an obstruction and a sufficient property"

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Date:** 06:59 PT, 22 December 2026. **Pages:** 10, `amsart`, 12 references. **Problem:** N104 (Bobkov and Nazarov 2007, Section 1, p. 55). The paper presents a PARTIAL result. It does not claim to answer the question of Bobkov and Nazarov; for n >= 2 the question stays open.
- **Target:** `targets/dilation-from-dimension-free-2` (hostile audit final at 06:13 PT and blind reconstruction, both VALID; `AUDIT.md`: verified as a partial result). On the sheet N104 the results are Theorems 1-3 and the case n = 1.
- **md5:** `main.tex` f161e92aab79110cdac5b593064abed9, `main.pdf` 2fa32c57ee2ab09b896b02104adcad24. The md5 of the PDF changes with every build.
- **Paper audits:** `AUDIT_paper_1.md` c3372bf7afde4f08168dc65ecd961e88 (ACCEPT, 0 fatal, 0 major, 2 minor); `AUDIT_paper_2.md` 49a98bf750f976b21e250b142a6e26ba (ACCEPT WITH FIXES, 0 fatal, 0 major, 5 minor). Both read all of draft 1, `main.tex` 9796681a3834044759782e6331dcbc8d, and found all proofs complete and correct.
- **Changes against draft 1:** `REVISIONS.md` (all 7 points, with the text that was used). They concern one page number, one sentence of the abstract, two clarifications in proofs, two references inside proofs, and the wording of one remark. No theorem, proof or constant changed. Deviations from the audits: none. There are no optional additions.
- **Compilation:** `TZ=America/Los_Angeles nice -n 10 pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. Abstract: 1860 characters. The final PDF was read completely after the merge.
- The paper relies on no computation. `code_audit1/` and `code_audit2/` contain the numerical tests of the two paper auditors.
- Companion papers that are cited: `paper/dilation-lifting` and `paper/dilation-transport`, both final. No proof uses them; they are used in the discussion only.

## The open point of draft 1 is closed
From 05:37 to 06:13 PT the hostile auditor had suspended his verdict on Theorem 1.3, because a numerical test gave the quotient 0.985 < 1. This was an error of the test: it checked only finitely many instances of the condition (5.1), so that it accepted points that do not belong to the set A^♯ of the paper. Tests without a grid in the condition were written independently by the writer, by the hostile auditor and by both paper auditors. In all of them the smallest quotient is 1 up to rounding, and it is attained in cases of equality. Both paper auditors also derived every step of the proof again and found no gap.

## Source reports (md5)

| File in `targets/dilation-from-dimension-free-2` | md5 |
|---|---|
| `constructor_A.md` | e7ab5448481701650becb1291776c27c as audited, 716a9a862ed4689bfe19f6f1824f446b with errata |
| `blind_statements_A.md` | 2ab261a433b6a37b2eefe928a90882d0 |
| `audit_hostile_A.md` (final) | 0707649929da5aaa7e712df1cdf88e53 |
| `blind_reconstruction_A.md` (final) | 5f77382863ebc7d3c1e7f2e1ad8d6e7c |
| `ADDENDUM_A.md` (not checked as a file) | 00749de4e0c9d0f8e3c04403e00329de |
| `AUDIT.md` | 02031e620ba99b2b890135b1f90f6848 |

## Map and checks

Every line was checked by both paper auditors. The last column gives the checks of the target before that.

| Paper | Source | Earlier checks |
|---|---|---|
| Theorem 1.1, Section 4 | `constructor_A.md`, Theorem 1 | both |
| Section 3 | `constructor_A.md`, Lemmas 1 and 2, Proposition 4. Lemma 3.1 has 1/a, 1/b instead of a, b; the proof of Lemma 3.2 is a variant; the proof of Proposition 3.3 is shorter (`ADDENDUM_A.md`, Section 3) | both, in the other form |
| Theorem 1.3, Section 5 | `constructor_A.md`, Theorem 2, items 1-7 | both |
| Remark 5.1 | `ADDENDUM_A.md`, Section 4 (a) | none |
| Theorem 1.4, Lemma 6.1, Section 6.1 | `constructor_A.md`, Proposition 3 and Corollary 5 | both |
| Section 6.2, proof of (6.2) from the definition | `constructor_A.md`, second half of the proof of Proposition 6; `audit_hostile_A.md`, 2.2 | both |
| Section 6.2, derivation from (1.1) by insertion | `constructor_A.md`, Section 7 | hostile audit |
| Remark 6.2 | `ADDENDUM_A.md`, Section 1 | none |
| Remarks 6.3 and 6.4 | `audit_hostile_A.md`, Section 2.5 | the writer |
| Remark 6.5 | `ADDENDUM_A.md`, Section 4 (b) | none |

## Deviations from the reports

1. The headings "with (E): yes" and "one property decides" of the first report are not used. The paper says that adding (E) is sufficient, that for n >= 2 this leads to the sharp inequality only through the known theorem, and that for n = 1 the sharp inequality is elementary.
2. The paper does not say "whether (E) can be removed remains open" without a qualification, because by Theorem 1.3 the properties (M), (P), (S) and (1.2) alone do not imply (1.3). It says that (E) cannot be dropped without a substitute, and that for n >= 2 it remains open whether (E) can be removed by using the definition of the core in another way.
3. Not in the paper: the example in Section 7 of the first report; Proposition A and Section 5 of `ADDENDUM_A.md` (a proof of (1.3) for n >= 2 by localization, which is the known proof in a short form, and relations between different values of delta). Nobody has checked these parts of the addendum.
