Curated by Paata Ivanisvili

# STATUS — paper/nodal-upper-tail-every-dimension

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Title:** "The upper tail of the number of nodal components of analytic Gaussian fields in every dimension". 24 pages, `amsart`, 31 references. **Date:** 22 December 2026, 07:55 PT.
- **Problem:** N095 (catalogue P100-Q3), parts (a) and (b); item (30)(a)–(c) of the sheet. **Target:** `targets/nodal-upper-tail-high-dimension`, verified by a hostile audit and a blind reconstruction (`AUDIT.md` there).
- **Paper audits** (both of draft 1, `main.tex` c1d4c96543de82004cba2944bcaf7918; both found every statement correct and every proof complete):

| File | md5 | Verdict |
|---|---|---|
| `AUDIT_paper_1.md` | f53d8948cf57ca8738bb5b4fc11501b0 | ACCEPT WITH FIXES, 0 fatal, 0 major, 6 minor |
| `AUDIT_paper_2.md` | 9c829381de5ff527bd0a62a18be640be | ACCEPT WITH FIXES, 0 fatal, 0 major, 6 minor |

| File | md5 |
|---|---|
| `main.tex` | 9e012b9ab7fa19c8b14ca719c7bf1cbb |
| `main.pdf` | 2763cb1974f4d77b89c47c92679942de (changes with every build) |

## Fixes applied (all of both audits; wording, notation and references only — no theorem, proof step, number of a statement or formula number changed)

- Audit 1: scope of the sentence on κ components in the abstract; hypothesis of [LP23] (nontrivial absolutely continuous part); the letter i in the proof of Lemma 2.7(ii); g = mD in the proof of Lemma 7.2; the new part of Theorem 1.1 for the class (C); C(g) before (4.4).
- Audit 2: scope of the abstract; the lower bounds in (T), (S) only for L ≥ L_0; definition of ℕ; reference [Kri06]; sentence on the dependence on ε with the reference [Iva26c]; g = mD.

## Deviations from the audits

None in substance. (1) Abstract: both audits treat the same point; the wording of audit 2 is used, because it names exactly the classes (A) and (B). (2) As a consequence of issue 5 of audit 1, the last sentence of the paragraph on novelty in Section 1.4 now names the case (C), m = 2, ℓ ≠ 0 as well.

## Not in the paper (optional diffs; the task did not ask for them)

- `code_audit1/optional_joint_tails.diff` (supplement S4; sheet (30)(d)) and `code_audit1/optional_many_components.diff` (supplement S1; sheet (30)(e)): complete proofs, each with an author and two further checks. Ready to be added in a later version.
- `code_audit2/optional.diff` (Lemma 2.1 without the logarithm; the exact orders in Theorem 1.4): checked only by its author, the second paper auditor. It needs an independent check.

## Paper statement → source → checked

| Paper | Source (target, `constructor_A.md`) | Checked by |
|---|---|---|
| Theorem 1.1, (A) and (B) | Theorems 1, 7, Corollary 4(a) | hostile audit, blind reconstruction, both paper audits |
| Theorem 1.1, (C), at every level and for every convex S | Theorem 3 (level 0, cubes); general form: Section 8.1 of the paper, supplement S3 of the hostile audit | two independent proofs; both paper audits |
| Theorem 1.2, Corollary 1.3 | Theorem 2, Corollary 4(b) | hostile audit, blind reconstruction, both paper audits |
| Theorem 1.4 | Theorem 5; upper bound for (C): remark in Section 9 | the same; the bound for (C): both paper audits |
| Theorem 1.5 | Theorem 6 | hostile audit, blind reconstruction, both paper audits |

The paper uses the simpler proofs of `constructor_A2.md`, part 1 (one notion of windows with algebraic polynomials; Chebyshev series in Proposition 3.3; rational charts in Section 7); both paper audits read them in full (points N1–N7 of the status file of draft 1).

## Build and hygiene

Three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, warnings, undefined references, overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. The merged text was read once from the beginning to the end, and an overview of all 24 pages was looked at. Author line and `pdfauthor` as in the rules; the acknowledgment sentence occurs once and is unchanged. No git command that writes was run.

## Links

- Sheet N095: the paper is named in the list of papers (item (30)(a)–(c)).
- `paper/nodal-concentration` and `paper/nodal-concentration-exponent` treat ensembles of eigenfunctions only; no statement there is outdated by this paper, so no note was added.
- `paper/nodal-upper-tail-plane` (abstract, Sections 1.3 and 10(2)) and `paper/nodal-upper-tail-ensembles` (Section 9(1)) call the natural speed for m ≥ 3 open. This is outdated by the present paper. Dated notes for both are written and tested, but not applied (they were not part of the task). *(Done on 22 December 2026, 19:35 PT: dated notes in both papers.)*
