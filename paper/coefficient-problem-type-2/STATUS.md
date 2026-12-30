Curated by Paata Ivanisvili

# STATUS: "The coefficient problem for Banach spaces whose dual has type 2", version 1.1

**Status: FINAL (version 1.1; two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

Version 1.1, 30 December 2026, 12:50 PT. Problems N141 and N142; both stay open, and the paper says so.

| | |
|---|---|
| Pages | 11, `amsart`, 21 references |
| `main.tex` | md5 `d65f4b537d02e35be2145ce7e6ef1dbd` (the md5 of the PDF changes with every build) |
| Build | `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, four runs; no undefined references, no overfull boxes |
| Audits | `AUDIT_paper_1.md` (md5 37a84fa85212548f891de595de2332b8, programs in `code_audit1/`), `AUDIT_paper_2.md` (md5 70867ddeb14170a2666d90992cad8ad0); both read draft 1, md5 5a83b8d0b8708a9cc6ef71195bc308c5 |
| Target | `targets/dual-type-2/` |
| Sources | `constructor_A.md` (audited md5 e2b7a8e85b697c944818a349c427f1d8), `audit_hostile.md` (c7dd6bb88218c1e854705ef4f1e923ca), `blind_reconstruction_1.md` (400dcd11f57e0e3d7736529358acf2b2), `blind_reconstruction_2.md` (4cc12faec583146a4cbbfd7f9b131992) |

## Who read what

Both paper auditors derived every proof of draft 1 again, with all constants, and found no gap. This also holds for the parts that only the integrator had seen before: Proposition 4.1 for infinite systems, Corollary 2, Theorem 3(a), Proposition 5 in the form for ellipsoids, Remarks 1.1 and 6.2.

**Section 7.2 (Proposition 7.1 and the text around it), inserted at the merge, had two readers of the text and the merger (auditor 1) as its only paper auditor.** The two readers are the blind reader, who found and proved the proposition (`blind_reconstruction_2.md`, Section 8), and the integrator, who read the proof, tested the statement and wrote the text on the meaning for L(K). The merger checked proof and text, found no error, and made three changes: K is specified twice, and two sentences say what a combination with a number C(d(K)) would give and why C cannot be an absolute constant.

**Theorem 6(a) is stronger than in draft 1:** 1/(1+r) in place of e^(-r), with one shorter proof for (a) and (b). Statement and proof are by auditor 2 (option 1 of his report); the merger derived the proof again and tested the statement (`code_audit1/test_merge.py`). Nobody else has read it.

Read by the merger only: the exact wording of F7, F8b, F10, F11 and F12 (F11 joins both reports).

| Paper | Text of the target | Proof printed in the paper |
|---|---|---|
| Lemma 2.1 | Lemma 1 | blind reconstruction, Section 2, written with random signs first |
| Proposition 3.1 | Theorem 3 | blind reconstruction, Section 1, for all J and all Z at once |
| Proposition 4.1 | Theorem 1; for infinite systems stronger, only Z has type 2 | blind reconstruction, Section 1; infinite systems: integrator |
| Theorem 1 | Theorem 1; complex scalars: hostile report, issue 4 | as described |
| Corollary 2, Theorem 3(a) | hostile report, Point 3 | integrator |
| Corollary 4 | Corollary 4 | blind reconstruction, Section 4 |
| Proposition 5 | Section 3.5, Remark 4; hostile report, issue 5 | integrator, from the hostile report |
| Theorem 6 | Theorem 5; (a) stronger | auditor 2; for (b) this is the argument of the blind reconstruction, Section 5 |
| Proposition 7.1 | Theorem 6, stronger form | blind reconstruction, Section 8 |
| Remarks 1.1, 6.1, 6.2 | hostile report, issue 3; Theorems 2, 3; - | integrator |

## Changes from draft 1 to version 1.1 (old and new texts: `REVISIONS.md`)

A1 = audit 1, A2 = audit 2. The merger was auditor 1. Except for Theorem 6(a) no statement has changed; new is Proposition 7.1.

| No. | Source | Place |
|---|---|---|
| F0 | merger | date line |
| F1 | A1 issue 1 | abstract |
| F2 | A2 issue 1, A1 issue 9 | abstract, last sentence |
| F3 | A2 option 2 | Section 1.2, after Theorem 3 |
| F4 | A1 issue 1 | Section 1.2, before Proposition 5 |
| F5 | A1 issue 7 | Section 1.2, after Proposition 5 |
| F6 | A2 option 1 | Theorem 6(a), statement |
| F7 | A2 issue 5; addition, Edit 3 | Section 1.2, after Theorem 6 |
| F8 | A2 issue 3, A1 issue 5 | Section 1.3, first sentence |
| F8b | A1 issue 5, A2 issue 3 | Section 1.3, first paragraph |
| F9 | A2 issue 2 | Section 1.3, second paragraph |
| F10 | A1 issue 6 | Section 1.3, nonreflexive spaces |
| F11 | A1 issue 2, A2 issue 4 | Section 1.3, related results |
| F12 | A1 issue 3 | Section 1.3, what is new |
| F13 | A1 issue 10 | Section 2, proof of Lemma 2.1 |
| F14 | A1 issue 4 | Section 4, last paragraph |
| F15 | addition, Edit 1 | Section 7, headings |
| F16 | A2 option 1 | Section 7.1, proof of Theorem 6 |
| F17 | addition, Edit 2, with three changes of the merger | Section 7.2 (new) |
| F18 | A1 issue 8 | Section 8, question (3) |
| F19 | A1 issue 5 | references |
| F20 | A1 issue 2, A2 issue 5 | references |
| F21 | A1 issue 3, A2 issue 5 | references |

**Applied in another form.** A1 issue 9 and A2 issue 1 concern the same words: text of A2. A1 issue 5 and A2 issue 3: "among others" from A2, the list from A1. A1 issue 2 and A2 issue 4: one text (F11), because the remark after Theorem 7 of [STV] already gives the lower l^2 estimate that A1 took from [RV]. A2 issue 5: without the words on the scheme of Rump's proof, which the report itself calls unnecessary after option 1.

**Not applied.** A1 O1 (an example with a nonreflexive span Z that satisfies the dual condition) and A1 O2 (a number for L(K) in Proposition 5): read by one auditor only (the merger); the texts are in `AUDIT_paper_1.md`. A1 O3: superseded by A2 option 1. A2 options 3, 4, 5 (the power of c as an open question, numerical values for question (3), a reference to Lust-Piquard for condition (1.3)): remarks without a text for the paper.

## Programs

`code/check_paper.py` with output: constants, the choice of signs with errors in a later block, Theorem 6 on random maps; for (a) it tests the construction of draft 1, with e^(-r). `code_audit1/`: `tests.py` with `logs.txt` (audit 1, draft 1), `apply_corrections.py` (the corrections of audit 1 as replacements in draft 1), `test_merge.py` with output (Theorem 6(a) with 1/(1+r), Proposition 7.1). None is used in the proofs.

## References

Compared with Crossref: [Ball], [Bang], [DU], [Ja], [Kw], [LT], [Pi] (first page), [Ro], [Ru], [RV], [STV], [Sz]. Opened by at least one auditor: Ball (arXiv version), Nazarov (the author's English text; the page numbers of the Russian original could not be compared), [MO], [STV] (author's version), [RV] (arXiv version), [TJ] (Section 12 of the book), [Ru] (author's version), [Zh] (arXiv version 2), and the companion papers. Not opened: [dLKK], [DU], [Ja], [Kw], [LT], [Pi], [Ro], [Sz] (standard results).

## Older record

Draft 1 ("Version 1.0"), 30 December 2026, 11:23 PT, `main.tex` md5 5a83b8d0b8708a9cc6ef71195bc308c5, 10 pages, 16 references, commit bbf0e40f6; written by the integrator of the target. Its STATUS.md (md5 893f6582fc7679746b69f9cf95956338) listed seven points to attack; both reports answer all of them. **Why a separate paper:** all other papers on N141 and N142 are final, and the result is one theorem with a short complete proof.
