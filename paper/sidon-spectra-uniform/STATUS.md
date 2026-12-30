Curated by Paata Ivanisvili

# STATUS — paper/sidon-spectra-uniform

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"A uniform Zygmund theorem for Sidon sets". Version 1.1, 29 December 2026, 19:16 PT (version 1.0, the text after the paper audits: 18:01 PT). Problems N132, N233, N127. Target: `targets/sidon-spectra-uniform`, Part A.

| | |
|---|---|
| Pages | 17 (audited draft: 16), 33 references (version 1.0: 32), `amsart` |
| `main.tex` | md5 `67b49eb40089f5da73b993b41b321851` (version 1.0: `301bd87129319f997aea245fed9df1b7`; audited draft: `2a92be889fbbec1660e439e2b55c42c9`) |
| `main.pdf` | md5 `a5e62042468183d082bc034691910a48` (version 1.0: `82a35e82e6a6df4d3b10f5ce03d18695`; contains a time stamp, changes with every build) |
| Audit 1 | `AUDIT_paper_1.md`, md5 `b0db3e335a6aa703a644e560c9d94181`: ACCEPT WITH FIXES (0 fatal, 1 major, 2 minor, 9 cosmetic or optional); program in `code_audit1/` |
| Audit 2 | `AUDIT_paper_2.md`, md5 `3b41b02b772c6f4e0aff08cb4b212e28`: ACCEPT WITH FIXES (0 fatal, 1 major, 4 minor, 4 cosmetic); program in `code_audit2/` |
| Changes | `code_audit1/merged_fixes.diff` (audited draft against the final text) |

**Version 1.1: three dated notes, the paper stays FINAL.** The question on random spectra (N233), to which Corollary 1.4 contributes, has a positive answer for all polynomials: `paper/random-spectra-zygmund` (final, passed two independent paper audits; problem N233, `targets/random-spectra-compactness/AUDIT.md`). Notes in Section 1.4 (before Corollary 1.4), in Section 1.7 (last sentence) and at the beginning of Section 5 (a finite version of the argument with small shifts is in Section 7 of that paper); new reference [Iv4]; 17 pages, 33 references. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes.

Both auditors re-derived every step of all proofs, independently of each other; no theorem, proof or constant was wrong. (The proof of Theorem 1.2(b) is now written for μ(E) ≥ m instead of μ(E) = m.) The one major issue (in both reports) was a sentence of the abstract that claimed more than Corollary 1.5 proves.
In the reports the program folders are called `sidon_code_audit1/` and `sidon_code_audit2/`; the patches named in report 1 are contained in `code_audit1/merged_fixes.diff`.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, no warnings, no undefined references, no overfull or underfull boxes.

## Fixes of the two paper audits

| Item | Place | What was done |
|---|---|---|
| Audit 1 no. 1 = audit 2 no. 1 (major) | abstract | the hypothesis R(Λ_j) ≤ R of Corollary 1.5, the size n^p, p < 1, of the random set and "with probability tending to 1" are now in the sentence; text of audit 2 (abstract: 1772 characters) |
| Audit 2 no. 2 (minor) | after Theorem 1.2; Section 5.1; sheet N132 (xiv) | F can be chosen nonincreasing, i.e. the bound is uniform for μ(E) ≥ m; the proof in 5.1 is written for μ(E) ≥ m; one clause with the reason was added in the merge |
| Audit 1 no. 2 (minor) | after Theorem 1.2 | "sums of two elements" with the condition on R |
| Audit 1 no. 3 = audit 2 no. 4 (minor) | end of Section 8.3 | [Iv2, Theorem 3] instead of Theorem 2 |
| Audit 1 no. 4 = audit 2 no. 3 (minor) | Section 8.2 | Pisier's criterion for Λ ⊂ Γ∖{0} |
| Audit 1 no. 8 = audit 2 no. 6 (minor) | Section 9.3 | four additions: how (9.1) follows from [Wa, (3.4)]; X_n is real without frequency 0; the 2k Sidon sets in the limit group; the last statement is conditional; texts of audit 2 |
| Audit 1 no. 5 (credit) | Section 8.3 | (8.1) is credited to Bonami, Chapter II, Theorem 5, for all groups |
| Audit 1 no. 9 (credit) | end of Section 8.2 | Rudin's corollary; Stechkin and Helson |
| Audit 1 no. 6 = audit 2 no. 5 (cosmetic) | Section 9.2 | where connectedness is used; text of audit 2 |
| Audit 1 no. 7 = audit 2 no. 7 (cosmetic) | Section 1.2 | the trivial group; text of audit 2 |
| Audit 1 no. 12 (cosmetic) | Theorem 1.2(a) | q ≥ 2 |
| Audit 2 no. 8 (cosmetic) | proof of Lemma 4.1 | I_1 = ℕ |
| Audit 1 no. 11, audit 2 no. 9 (cosmetic) | sheet N132 | "B₂-set" instead of "Sidon set" in (vii), (x) and the credit line; "and also if" in the summary |
| Audit 1 no. 10 (optional) | – | not applied: a reference to Chapter 9 of López and Ross, *Sidon sets* (1975); neither auditor has seen the book |

No number of a theorem, lemma or equation changed. Merged by paper auditor 1; every changed place was read again in the compiled PDF.

---

## Record of the draft (29 December 2026, 16:52 PT; `main.tex` md5 `2a92be889fbbec1660e439e2b55c42c9`)

### Sources (folder `targets/sidon-spectra-uniform/`)

| File | md5 | Used for |
|---|---|---|
| `constructor_A.md` | `e1336b58edd164d869075b03a0eebc67` | statements; the argument with small shifts (Step 3), the largest approximable zero set |
| `audit_hostile_A.md` | `aca7446817cdd8bf77cf53fc860e2c26` | all fixes; Sections 1.7, 1.8, 1.9 (examples, second proof, random spectra with B log n terms) |
| `blind_reconstruction_A.md` | `85ef825c4a021e74dbc8d68dc0d53193` | dimension bound, limit objects without nonstandard analysis, Sidon facts, by-product 6 |
| `blind_statements_A.md` | `63857fa1843f7e02ee0c4b9e263b6c81` | statements A1–A5 |

### Which statement was checked by whom

| Paper | Target | Checked by |
|---|---|---|
| Theorem 1.1 | Theorem 1; A1, A2 | hostile audit (two proofs); blind reconstruction (own proof) |
| Theorem 1.2(b) | Theorem 2; A3 | hostile audit; blind reconstruction |
| Theorem 1.2(a) | by-product 6 of the blind reconstruction (its Section 13) | blind reader and the writer; not seen by the hostile auditor in this form |
| Proposition 3.1 | Proposition 2 of the blind reconstruction; it replaces Step 2 of the constructor | blind reader (proof, numerical test), the writer line by line |
| Lemmas 4.1–4.4 | Lemmas 3–6 of the blind reconstruction; Step 0 of the constructor | blind reader; shorter proof of Lemma 4.1 and uniform form of Lemma 4.3 by the writer |
| Proposition 5.1 | Step 3 of the constructor; Theorem 7 of the blind reconstruction | hostile audit (this argument); blind reader (another argument) |
| Section 5.2 | Step 1 of the constructor; Section 7 of the blind reconstruction | both; the version in one real variable by the writer |
| Lemmas 6.1–6.4 | Lemmas 8–11 of the blind reconstruction | blind reader, the writer |
| Proposition 7.1(a) | example in Theorem 2 | hostile audit (arcs, dilates); Fejér means and Boolean combinations by the writer |
| Proposition 7.1(b) | example (3) of the constructor (Hadamard spectra, ratio ≥ 3) | hostile audit for that case; all Sidon spectra: only the writer |
| Corollary 1.3 | A4 | hostile audit; blind reconstruction |
| Corollary 1.4, Lemma 8.1 | Section 1.9 of the hostile audit | the auditor (proof); the writer line by line |
| Corollary 1.5, (8.1) | – | only the writer; the inequality is Bonami's |
| Section 9.1 | Remark in Section 5 of the blind reconstruction | blind reader, the writer |
| Example 9.1 and the text after it | A5; Section 1.7 of the audit, Section 13 of the blind reconstruction | both |
| Section 9.3 | Section 1.8 of the hostile audit | the auditor (proof); the writer, who also read the quoted parts of Wang's preprint |

### Literature opened by the writer

Bourgain 1983 and 1985 (Numdam, complete), Kahane arXiv:0709.4386 (complete), Rudin 1960 (Theorems 3.1 and 3.6, scan), Bonami 1970 (statements of Chapters II, III, IV), Hare 1988 (introduction, Theorems A and B, Lemmas 2.1 and 2.2; the constant of Lemma 2.2 depends on an open set that depends on the spectrum and on the set, so it is not a uniform estimate), Déchamps-Gondim 1972 (Numdam, Sections 1 and 6 with Remarque 6.2), Nazarov 1993 (author's English text: Theorems 1.4, 3.6, Corollary 3.7 and the remark after it), Nazarov–Nishry–Sodin arXiv:1301.0529 (introduction, Theorem 1.1), Wang (complete), Bonami–Révész arXiv:0711.0676 (Sections with Miheev's theorem), Bonami–Demange 2006 (Theorem 2.12). Only the abstract: Hare 1994 (publisher's page), Fan–Zhang 2005 (also the zbMATH review). Bibliographic data of the other references: zbMATH or Crossref. Not opened: Zygmund 1948, Miheev 1975, Fournier 1987, Pisier 1983, Drury 1970, Horn 1955, Offord 1967, Ullrich 1988, Favorov 1998, Asmar–Montgomery-Smith 1993, Kovrizhkin 2003, Saucedo–Tikhonov 2026, Nazarov 1995 (bound for Hadamard gaps, see `paper/rademacher-fourier-exponent-two`). These are quoted from the audit, from the other papers of this project or from the texts named above.
