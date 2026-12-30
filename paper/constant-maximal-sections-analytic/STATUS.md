Curated by Paata Ivanisvili

# STATUS: `paper/constant-maximal-sections-analytic`

Status: DRAFT, paper audit pending

- **Title:** Real-analytic perturbations of the ball with constant maximal sections and constant projections. **Version:** draft 1, 29 December 2026, 20:20 PT. **Pages:** 19, 18 references, `amsart`.
- **Problem:** N110 (Bonnesen's question). **The question stays open**; the abstract, Sections 1.1, 1.2 (1) and 10 say so.
- **Target:** `targets/constant-maximal-sections-2/`.

**md5:** `main.tex` 35d3a49bfc82dd3e3813aefd41149b2a; `main.pdf` 263f1f16915133152d963712bde13a41.

**Sources (md5):** `constructor_A2.md` ef82d5b1f1b9dacd9549f57eb3e56340 (main text); `constructor_A.md` 75437e1d10c08623625aa26ba4c185ac (Propositions 7, 10, Corollary 8); hostile audit `n110_audit_hostile_A.md` 8986d780306c55a17a2bfcbbe70e1420; blind reconstruction `n110_blind_reconstruction.md` 20983b514dcb19dce8979752bf59cf94 (final version; the two lemmas used here are the same as in the version of 19:44 PT).

## Statements and checks

| Statement in the paper | Source | Checks |
|---|---|---|
| Theorems 1.3, 1.4, 1.5, Corollary 1.6 | A2, Theorems 1-3, Corollary 4 | hostile audit and blind reconstruction (level 1, different proof) |
| Lemma 2.7 | blind reconstruction, Lemma 1; part (c) by the integrator (limit t to infinity in (2.10)) | (a), (b): both; (c): A2, (1.3) has another proof; the proof here is **new** |
| Lemmas 3.2, 3.5, Proposition 4.1 | A2, Lemmas 1-3 | hostile audit (F2 carried out) |
| Lemma 6.4 | A2, Lemma 6 | hostile audit; the bound of the inverse of Delta+n is **new** (Lemma 2.7 in place of the heat kernel; larger power of delta) |
| Lemma 6.7 | blind reconstruction, Lemma 7 (in place of A2, Lemma 7) | read line by line by the integrator; A2, Lemma 7 has another proof (hostile audit, F1 not needed here) |
| Proposition 6.13 | A2, Corollary 8 | hostile audit |
| **Proposition 6.15** (second order for bodies of class C^2, relative error, all d) | **new**, by the integrator; replaces F3 of the audit and Remark 2 of A2 | one author only; numerical test |
| **Remark 6.17** (explicit bodies with constant projections in the class) | **new**, by the integrator | one author only; numerical test |
| Propositions 8.1, 8.2, 8.3 | A, Proposition 7; A, Corollary 8 with 6.15 (all d); A2, Remark 3 | hostile audit only |
| Proposition 9.2 | A, Proposition 10; proof written out in more detail | hostile audit only, numerical test |

## Points for a paper auditor

1. The integrator was also the hostile auditor of the target. So the integration is not a third independent reading; please read everything as new.
2. Section 6.3 and Proposition 6.15: these proofs differ from the text that the hostile audit checked.
3. Proposition 4.1: uniformity in t in [t_*, infinity); Step 5 for all d (powers of N, the set |sigma|^2 > l near the equator).
4. Lemma 3.5 for d > 6; order of the constants in the proof of Theorem 1.3 and in Section 7.2.
5. Section 7.2: that all powers of N are harmless, (7.3); the use of (6.14) with delta = 1/N.
6. Section 9: lists of representations, order of J, eta, M.
7. References: [GRYZ12, Section 4], [Gar26, p. 37], [BRS08, Section 2], [Hay74], [Mac38] were checked in the source or in the registry; the locators for [Sch14] and [Gro96] are those of audited companion papers; the books were not opened.

**Scripts (evidence only):** `code/check_second_order_c2.py` (Proposition 6.15, Remark 6.17), output in the `.txt` file. Other tests: `n110_audit_code/`.

**Build:** three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull boxes.
