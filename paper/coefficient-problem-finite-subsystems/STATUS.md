Curated by Paata Ivanisvili

# STATUS: "Finite subsystems and large Banach spaces in the coefficient problem", version 1.1

**Status: FINAL (version 1.1; two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 12:20 PT: dated note.** Section 1.7 says now that the question has a positive answer also if the closed linear span of the functionals has type 2; this span need not be reflexive. Source: `paper/coefficient-problem-type-2` (draft at that time, final since 13:19 PT, version 1.1; its two paper auditors derived both statements again) and `targets/dual-type-2/AUDIT.md`. The new sentences were not read by the auditors of this paper. No theorem and no proof was changed; version number and status stay. One reference was added at the end of the list. `main.tex` md5 8befebb1ae8a2dd536acd9752eebef36 (before: 3da1da6e1c1c61ce3abac789d0d8458f), `main.pdf` 15 pages.

Version 1.1, 30 December 2026, 06:26 PT. Problem N142 (and N141 where it is touched); both stay open, and the paper says so.

| | |
|---|---|
| Pages | 15, `amsart`, 12 references |
| md5 | `main.tex` 3da1da6e1c1c61ce3abac789d0d8458f (the md5 of the PDF changes with every build) |
| Build | `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no undefined references; one page is 4.0 pt too high, no other overfull box |
| Audits | `AUDIT_paper_1.md` (md5 0e567582ce679b047c383622343ad8ec, programs in `code_audit1/`), `AUDIT_paper_2.md` (md5 56368f235853c60e06764d5ae70380a9, programs in `code_audit2/`); both read draft 1, md5 6cb9cadeb665feb75040de9daa7dd47f |
| Target | `targets/finite-subsystems-3/` |
| Sources | `constructor_A.md` (audited md5 600cd032aa337d3568764558fb3b3848), `audit_hostile.md` (fb44dd05f22c44384dd8a7d2e5ffa36f), `blind_reconstruction.md` (d365777c682830b2ec7212989a7f456b) |

## Who read what

Both paper auditors derived every proof again, with all constants, and found no gap. This also holds for the proofs of the blind reader, which the hostile audit of the target had not seen, and for the additions of the integrator (Theorem 7 for all non-summable a, Remarks 8.1 and 8.2, Section 10 (1)).

| Paper | Text F3 of the target | Proof taken from |
|---|---|---|
| Theorem 1 | A, A′ | blind reconstruction, Sections 1, 2, 8 |
| Theorem 2 | B | blind reconstruction, Section 5; constant 12C² in place of 128C² |
| Theorem 3, Lemma 6.1, Remark 6.2 | F, Corollary 4 | blind reconstruction, Section 6 |
| Theorem 4, Corollary 5 | C, Corollaries 1, 2 | blind reconstruction, Section 3 |
| Theorem 6 | G, Corollary 5 (without the hypothesis d^i_j = 0 for large j) | blind reconstruction, Section 7 |
| Theorem 7 | D, sharper: every non-summable a, norms 1 | blind reconstruction, Section 4; general case by the integrator |
| Theorem 8, Corollary 9 | E, Corollary 3 | text F3, Section 7 |

Read by the merger only: the exact wording of F1, F3, F5, F6 (joined from both reports), and the last sentence of F2b (from audit 1). The rest of F2b is the proof of (UP) ⇒ (FD-U) in the target, Theorem B, which passed the hostile audit.

## Changes from draft 1 to version 1.1 (old and new texts: `REVISIONS.md`)

A1 = audit 1, A2 = audit 2. No theorem has changed. The merger was auditor 1.

| No. | Source | Place |
|---|---|---|
| F0 | merger | date line |
| F1 | A2 issue 1, A1 issue 3 | Section 1.1: words of the source, relation of the two settings, completeness, what is answered |
| F2 | A1 issue 2 | Section 1.2, last sentence |
| F2b | A1 issue 2 | Section 1.3, after Theorem 2: the bound in (b) is automatic |
| F3 | A1 issue 1, A2 issue 2 | Section 1.4, after Corollary 5: credits |
| F3b | A1 issue 1 | Section 1.7: claim of novelty |
| F4 | A2 issue 3, A1 issue 4 | Section 1.6: Bang's method needs a lower bound for the norms |
| F4b | A2 issue 3 | Section 1.6: the constant |
| F5 | A1 issue 4, A2 optional O3 | Section 1.6, after Theorem 8: relation to Bang's argument |
| F6 | A1 issue 5, A2 issue 4 | Section 1.7: UMD spaces |
| F7 | A1 issue 6, A2 issue 5 | abstract: complex scalars |
| F7b | A2 issue 5 | abstract: two theorems, not one hypothesis |
| F8 | A1 issue 7 | Section 3.2: sum of the terms |
| O1 | optional: A2 O1 | Section 1.5: reflexive spans; Theorem 7 in the setting of the source |
| O2 | optional: A1 O2, A2 O2 | Section 1.7: exponent for C close to 1 |
| O2b | optional: A1 O2, A2 O2 | references |

**Not applied.** A1 optional O1: a proof that the finite-dimensional parts of the space of Kalton and Peck satisfy (T1)–(T3) in suitable coordinates (a new Remark 9.2). The text is in `AUDIT_paper_1.md`; it was left out because only one auditor has read it. A1 optional O3 (a comment without a text) and A2 optional O4 (a better numerical factor in Theorem 2(a), no text). Where both reports had a text for the same place, one text was made or the clearer one was taken: F1, F3, F4, F5, F6, F7.

## Programs

`code/check_constants.py` with output: explicit constants of Sections 2, 3, 4, 6, 8 and 9 (not used in the proofs; both auditors ran it again). `code_audit1/twisted.py` and `code_audit2/check_bang.py`: the process of Section 9.1 with maps V that are not linear; no violation. Programs of the hostile audit: `targets/finite-subsystems-3/code_audit/`.

## References

[Na]: both auditors compared the quotation with the author's text (on two different servers); it is exact. The page numbers of the Russian original could not be compared with a scan. [Ball], [Bang], [ELP], [KP]: Crossref. [dLKK]: data of the earlier papers.

## Older record

Draft 1, 30 December 2026, 05:31 PT, `main.tex` md5 6cb9cadeb665feb75040de9daa7dd47f, 14 pages, commit 8836104f8; written by the integrator of the target.
