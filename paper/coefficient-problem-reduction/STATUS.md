Curated by Paata Ivanisvili

**30 December 2026, 06:16 PT: a note in Section 1.6; the paper stays FINAL.** For a positive answer to the second question of Nazarov each of two finite-dimensional statements is enough that are formally weaker than a positive answer to the finite-dimensional question; both are open. Source: Theorems 2 and 3 of `paper/coefficient-problem-finite-subsystems` (draft, two paper audits running; problem N142, `targets/finite-subsystems-3/AUDIT.md`). One reference added. No theorem, proof or number of a statement changed; the new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 eed795e40429a477773fdb9a4bcb7a7a (before: 966c8229b2be512d222864a747692dc4), `main.pdf` 13 pages.

# STATUS: "The duality conjecture for the coefficient problem is a finite-dimensional question", version 1.1

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

Version 1.1, 30 December 2026, 01:28 PT. Problems N141 and N142; both stay open, and the paper says so.

| | |
|---|---|
| Pages | 13, 11 references; abstract 1751 characters |
| `main.tex` | md5 `187f786906352df7428fe0d7c86c5afc` |
| `main.pdf` | md5 `3296bd5fc1c5a064e9fc5791d18cc4e3` (contains a time stamp) |
| `main.tex` of version 1.0, the object of both audits | md5 `e85806c71d56366b2e11f03e7ef97c93` |
| `AUDIT_paper_1.md` | md5 `13c21019dc61bede966627dc2e5fd1c4`; no fatal or major issue, 9 minor changes (7 in the paper, 2 on the sheets); programs in `code_audit1/` |
| `AUDIT_paper_2.md` | md5 `aa1ffce1aad15ab6616bf8abccdd199f`; no fatal or major issue, 8 minor and 2 cosmetic changes |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull boxes |

Both auditors derived every step of every proof again. No statement of a theorem, corollary, proposition or lemma has changed, and no number of a statement or equation.

## Fixes of the paper audits (version 1.0 to version 1.1)
A1 = audit 1, A2 = audit 2, with the number of the change. Exact old and new texts: `REVISIONS.md`.

| no. | source | class | place (page of version 1.1) | change |
|---|---|---|---|---|
| 1 | A1.1 | minor | abstract (p. 1) | the functionals are x_j/τ_j with weights τ_j; not "slightly changed" |
| 2 | A1 optional 5, A2 optional 7 | optional | abstract (p. 1) | "adjoints of uniformly bounded … operators on X" |
| 3 | A2.7 | minor | Section 1.1, before (1.2) (p. 1) | large implies C-large for some C [Na, p. 272] |
| 4 | A2 optional 6 | optional | Section 1.2, after Theorem 2 (p. 3) | number of the statement in [MM] |
| 5 | A2.8 | minor (credit) | Section 1.2, completeness (p. 3) | the incomplete example is [LS, Proposition 3.7] |
| 6 | A1.5 | minor | Section 1.3, after Corollary 4 (p. 3) | a list of bounded length, not "a finite list" |
| 7 | A1.7 | minor | Section 1.3, after Theorem 5 (p. 4) | what condition (1.8) says about a wrong sign |
| 8 | A1 optional 6 | optional | Section 1.3, Example (1) (p. 4) | wording (expansions in spherical harmonics) |
| 9 | A2 optional 8 | optional | Section 1.3, Example (2) (p. 4) | "left translations", as in Section 4.1 |
| 10 | A1.4, A2.5 | minor (credit) | Section 1.3, last paragraph (p. 4) | the hypothesis inf‖x_j‖ > 0; real functions [Na], complex functions [CPB, Remark 4.1] |
| 11 | A2 optional 2 | optional | Section 1.4, after Proposition 9 (p. 4) | reference to Remark 6.1(a), the statement on the corrections w ± v themselves |
| 12 | A1.6, A2.6 | minor (credit) | Section 1.5 (p. 5) | in Bang's method the signs are not random; references |
| 13 | A2.9, A1 optional 7 | cosmetic | Section 2.2, proof of (c) (p. 6) | (1.1) is used, too; c₀ ≥ c/2 may be assumed |
| 14 | A2 optional 3 | optional | Section 3, before Proposition 3.2 (p. 8) | why S(u) is not empty (zero entries, normalization) |
| 15 | A2.10, A1 optional 1 | cosmetic | Section 3, after Proposition 3.2 (p. 8) | the norm of u₀ has to be less than 1 |
| 16 | A1 optional 4, A2 optional 1 | optional (both audits) | Remark 3.3(a) (p. 8) | 1-large instead of C-large for every C > 1 |
| 17 | A2 optional 3 | optional | Section 4, proof of Corollary 6 (p. 9) | normalization of the finite target |
| 18 | A1 optional 3 | optional | Section 4.1 (p. 9) | the products are divided by their integrals |
| 19 | A1 optional 2 | optional | Section 5, proof of (1.9) (p. 9) | the bars had two meanings in one line |
| 20 | A1.2, A2.1 | minor | Section 6, proof of Proposition 9 (p. 11) | strategies with a total cost below 1 |
| 21 | A2.4 | minor | Section 6, the answer to one move (p. 12) | the supplies for different k are disjoint |
| 22 | A1.3, A2.2 for (a); A2.3 for (b) | minor | Remark 6.1 (p. 12) | (a) complete argument with the numbers z_j; only the inequality in (1.9) is used; (b) the word "exactly" was wrong |
| 23 | A2 optional 6 | optional | References, [LS] (p. 12) | version of [LS] |
| 24 | merge | version | date (p. 1) | version and date |

Where the two reports propose different texts for one place (10, 12, 20, 22) the choice is explained in `REVISIONS.md`. Changes 8 and 9 of audit 1 concern the sheets; they are in `CHANGES.md` of the merge.

**Not applied** (optional items of audit 2 only): no. 4, the better bound φ(c) for finite families (it can be read in the proof of Theorem 2(a)); no. 5, a remark on the second proof with L(V) ≤ (1+Cε^(1/4))(ln(em))^(Cε) (its additional statements have no blind reconstruction, see item (xix) of the sheet N141); of no. 6 the version number of [MM], because that paper is being revised at the same time (the number of the quoted statement is given).

**Read again in the PDF after the changes:** the whole paper, pages 1 to 13.

## Checks
The numbered theorems, corollaries and propositions passed a hostile audit and a blind reconstruction in the working texts named below, and two paper audits. Three texts that only their author had read in version 1.0 (Remark 6.1(a), the remark on completeness after Theorem 2, Section 4.1) were derived again by both paper auditors; Remark 6.1(a) is printed in the corrected form. Not opened by either auditor: the papers of de Leeuw, Katznelson and Kahane and of Bang, and the Russian original of [Na] (its page numbers were compared in the audit of the paper `coefficient-problem-u`).

## Sources (record of version 1.0)

| Text (`targets/duality-coefficient-problem-8/`) | md5 | Used for |
|---|---|---|
| `constructor_A.md` | 44068e8b112fd12c7483a00052645b8f | Theorems 1, 2, 3, 5, Corollaries 4, 6, 7, Proposition 9, proofs |
| `audit_hostile_main.md` | 9ab6c847a67933670703598a63bbd59f | Theorem 2(d), wording in Sections 1.2 and 2 |
| `audit_hostile_A.md` | 042b0470735b576ba5428422efd953a4 | sentence after Theorem 3, complex scalars, examples, Section 6, credits |
| `blind_reconstruction_A.md` | 300876dd8c3696b0ba8d25bb44f3626b | proofs of Lemma 3.1, Corollary 4, Theorem 5 (all δ in (0,1)), Corollary 6 |
| `blind_reconstruction_E.md` | 1ed4a43b618116506ade5e5fe7475f43 | Theorem 8 with its proof (Section 5); second reading: `second_reading_E.md` |
| `audit_hostile_E.md` | 733b32366db4bd8b9310b2ae8b71776e | b with zero entries in (1.9), comparison with `coefficient-problem-banach`; its Theorem E⁺ is not used |

New in version 1.0 in comparison with these texts: Theorem 1 for real and complex scalars in one statement; the remark on completeness (Baire's theorem); Theorem 2(a) for finite families; Proposition 3.2 as a statement; Section 4.1 with the operators written out.
