Curated by Paata Ivanisvili

# STATUS — paper/averaged-wave-operators

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**Dated notes added.** 29 December 2026, 23:00 PT: one dated note in open question (1) and one reference (paper `matrix-two-weight-cauchy`). No theorem and no proof changed. Now `main.tex` md5 4277c262c505af954ceb924d25667afe, `main.pdf` md5 1a83dd63f4b276290d022467072145ea (other values in this file belong to the version before).

- **Title:** *A criterion for Kapustin's conjecture on averaged wave operators*. **Pages:** 27, 24 references. **Final version:** 22 December 2026, 09:33 PT.
- **Problem:** N013 (target `averaged-wave-operators-2`; Nazarov–Volberg 2002, Section 7, item 1). The paper answers both questions of Section 1.5 of `paper/almost-intertwiners-singular`; that paper has a dated note on it (version 1.2). The status of N013 does not change (partial).
- **Paper audits** (both read draft 1, `main.tex` md5 589bbee4e3a89502b32f40df75ed4efd): `AUDIT_paper_1.md` 43941b5bbb18b960f0476cf2b0ba7e5b (ACCEPT WITH FIXES, 0 fatal, 0 major, 7 minor); `AUDIT_paper_2.md` 1cb5536f96790e1bc4a8bf7e5ac69eaa (ACCEPT WITH FIXES, 0 fatal, 0 major, 14 minor).
- **Applied fixes:** all 21. Complete list with the exact texts: `REVISIONS.md`.

| File | md5 |
|---|---|
| `main.tex` | f12d43dfc1a9acaaec6a5d503346d7dd |
| `main.pdf` | 2f8f6e5fcf53fbcf4817ceb7eb117501 (changes with every build) |
| `REVISIONS.md` | f68e8ad53eae8e63dfac1d1821fd75c9 |

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here.

## How far the statements are checked

**Rank three: three complete line-by-line readings, no blind reconstruction. Rank five: hostile audit and blind reconstruction.** This concerns the number three in Theorem 1 (b), the last sentence of Theorem 1, the number three in Corollary 2 and in Theorem 6 (i), that is, Sections 6–8 of the paper.
- The three readings were made by **two** readers: the hostile audit of the target (`audit_hostile_A_v2.md`, which covers `supplement_A3.md`) and paper audit 2 are by the same person; paper audit 1 is by another person. Neither of them is the writer. All three say: complete and correct.
- `blind_reconstruction_A3.md` ended without a proof of (b) ⇒ (c) with rank three ("NOT RECONSTRUCTED", "no sign that it is false"). It confirms by its own derivations the algebra of Section 5 (the rank, G_μG_ν = 1, the exact formula of Lemma 5.3 (c)), reduces the claim to a statement at one scale, and proves the claim for sufficiently lacunary Bernoulli measures.
- If the number three should ever fail, Theorem 1 remains true with five: `constructor_A.md`, Sections 5 and 6, and `blind_reconstruction_A.md`, Sections 2 and 3, contain two independent proofs.

| Item | Checked by |
|---|---|
| Theorem 1, (a) ⇔ (c) ⇔ (d) and (b) with rank ≤ 5 | hostile audit; blind reconstruction A |
| Theorem 1 (b) with rank ≤ 3, last sentence; Corollary 2 and Theorem 6 (i) with rank three | see above |
| Corollary 3 | hostile audit; blind reconstruction A; both paper audits |
| Theorem 4 | the result: hostile audit (another proof), blind reconstruction A; the proof printed here is the one of the reconstruction, rewritten with another example for one generation: both paper audits line by line, each with an own program |
| Theorem 5; Theorem 6 (ii) | hostile audit; blind reconstructions C, E; both paper audits. The scale σ in Theorem 6 was added at the merge, after finding 1 of audit 1, which had checked it |
| Theorem 7, Corollary 8 | hostile audit; blind reconstruction D; both paper audits |
| Theorem A (Bessonov), short proof | known; both paper audits |
| Remarks 9.1 and 16.1, last sentence of Section 3 | observations of the hostile audit; derived again by the writer; both paper audits |

## Deviations from the audits

1. Finding 1 of audit 1 (scale of the Cantor measures): the scale is in the statement of Theorem 6, not in the text after it. Its name is σ, because t is a variable in Section 16.2.
2. Findings on the same sentences are combined: 1.2 with 2.9, 1.7 with 2.1; for 1.3 = 2.11 the letter of audit 1 (q) is used.
3. The two optional additions of audit 1 are not in the paper, since the order did not include them. O1: the words "has no atoms" can be dropped in the last sentence of Theorem 1. O2: for the measures of Theorem 6 not every commutator with a symmetric kernel has averaged wave operators; this is a partial answer to the question of Bessonov and Kapustin in Section 1.6 (3), if the question is read literally. The author of audit 2 has checked both proofs at the merge: correct. So each of them has two checks, and they can be added in a later version (`code_audit1/optional_additions.diff`, written against draft 1).

After the merge the introduction and all changed passages were read again in the PDF. The rest of the text is identical with draft 1, which both auditors read completely.

## Sources

`targets/averaged-wave-operators-2/`: `constructor_A_v2.md`, `supplement_C.md`, `supplement_D.md`, `supplement_E.md`, `blind_reconstruction_A.md` (proof of Theorem 4); record of all checks with md5 values: `AUDIT.md` there. Programs (evidence only; the paper does not rely on them): `code_A/`, `code_audit_A/`, `code_blind_*/` of the target, `code_audit1/`, `code_audit2/` here.

Literature opened by the writer or by the auditors: Bessonov, Bessonov–Kapustin, Kapustin 2010, 2012, 2013, 2015, Cima–Ross–Wogen, Sarason, Liaw–Treil 2016 (arXiv version, Section 8), Nazarov–Volberg (authors' preprint). Not opened: Clark, Donoghue, Feller, Hytönen, Kakutani, Kapustin 2005 (quoted as in the older paper, where it was checked), Lacey, Lacey–Sawyer–Shen–Uriarte-Tuero, Mattila, Poltoratski–Sarason, Stein, Wiener; Bickel–Culiuc–Treil–Wick: abstract only. Bibliographic data compared with Crossref, except the books of Feller and Stein.

## What stays open

Testing conditions for commutators of rank r ≥ 2; for which measures the two limits can be different, for example for the Cantor measures with 1/3 < λ < 1/2; the question of Bessonov and Kapustin (see above).
