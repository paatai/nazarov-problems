Curated by Paata Ivanisvili

# STATUS: `paper/constant-maximal-sections-analytic`

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

**Dated notes of 30 December 2026, 01:48 PT; the paper stays FINAL.** Section 10, questions (1) and (3), refers to `paper/constant-maximal-sections-rotations` (Theorems 1.3 and 1.6; both passed a hostile audit and a blind reconstruction; the paper is final, two independent paper audits), with one new reference. **The new sentences were not read by the paper auditors.** No theorem, proof or number of a statement changed. 19 pages as before (the last page is three lines longer); no errors, no undefined references, no overfull boxes. Exact text at the end of this file.

- **Title:** Real-analytic perturbations of the ball with constant maximal sections and constant projections. **Version:** 1.0, 29 December 2026, 21:06 PT (draft 1: 20:20 PT). **Pages:** 19, 20 references, `amsart`.
- **Problem:** N110 (Bonnesen's question). **The question stays open**, also near the ball; the abstract, Sections 1.1, 1.2 (1) and 10 say so.
- **Target:** `targets/constant-maximal-sections-2/`.

| File | md5 |
|---|---|
| `main.tex` | 0c5267b02878dd96d2bafd4c3c956143 (version 1.0 without the dated notes: 03f35389d248b47e4238adbf4d29f62f; draft 1: 35d3a49bfc82dd3e3813aefd41149b2a) |
| `main.pdf` | changes with every build |
| `AUDIT_paper_1.md` (0 fatal, 0 major, 5 minor, 2 cosmetic) | 53ecb304c0304a1b4c562999e1fec18b |
| `AUDIT_paper_2.md` (0 fatal, 0 major, 4 minor, 2 cosmetic) | ee936cb0d79758b3919f315ad83fe7b3 |

The programs of the audits are in `code_audit1/` and `code_audit2/` (in the reports: `n110_paper_audit1_code/`, `n110_paper_audit2_code/`); evidence only.

## Fixes

"1.2" means issue 2 of audit 1. No statement, proof step, constant or number of a statement was changed.

| Issue | Where | What |
|---|---|---|
| 1.1 | Section 1.2, comment (1) | only "no new case of Bonnesen's question" is said about smooth bodies |
| 1.2 = 2.1 | abstract; Section 1.5 | the gradient of g is almost periodic, not g; wording of audit 2 |
| 1.3 | Section 9, before Proposition 9.2 | hypotheses of 9.2(a) named |
| 1.4 | Remark 6.17 | reason why K is not a ball; w not 0 |
| 1.5, 2.4 | Lemma 2.5; Section 7.1 | the zero function is allowed, mu_0 = 0 (both places) |
| 1.6 | `code/check_second_order_c2.py` | numbers of the statements in the header |
| 2.2 | Section 1.1; new reference [Bon26] | equal constants for d = 3: Bonnesen 1926 |
| 2.3 | Section 1.3; new reference [BQ] | part (i) of Problem 8.9 and its negative answer |
| 1.7 = 2.5 | sheet N110, (viii) | bounded derivatives; wording of audit 2 |
| 2.6 | sheet N110, (viii) and list of papers | "checked again in the two paper audits"; "paper final" |

**Not applied:** the optional improvements. 2, no. 1 (g itself can be chosen almost periodic) is a sketch by one auditor that the other one has not checked; the others (1: (a), (b); 2: nos. 2, 3) are matters of taste.
**Checked at the merge:** the claims of 2.2 and 2.3 agree with the companion papers `paper/bonnesen-sections` (Section on equal constants) and `paper/bonnesen-counterexample` (Theorem 1 and its introduction). The paper of Bonnesen itself was not opened.

## Statements and checks

Both paper auditors derived every proof of the paper again. Audit 2: all statements VALID. Audit 1: all VALID, Lemma 2.5 and Remark 6.17 with small additions (1.5, 1.4), which are now in the text.

| Statement in the paper | Source | Checks before the paper audits |
|---|---|---|
| Theorems 1.3, 1.4, 1.5, Corollary 1.6 | A2, Theorems 1-3, Corollary 4 | hostile audit and blind reconstruction (level 1, different proof) |
| Lemma 2.7 | blind reconstruction, Lemma 1; (c) with a new proof by the integrator | (a), (b): both; (c): A2, (1.3) has another proof |
| Lemmas 3.2, 3.5, Proposition 4.1 | A2, Lemmas 1-3 | hostile audit |
| Lemma 6.4 | A2, Lemma 6; new bound of the inverse of Delta+n | hostile audit, without the new bound |
| Lemma 6.7 | blind reconstruction, Lemma 7 | integrator; A2, Lemma 7 has another proof (hostile audit) |
| Proposition 6.13 | A2, Corollary 8 | hostile audit |
| Proposition 6.15, Remark 6.17 | new, by the integrator | one author, numerical test; now read by both paper auditors, each with own tests |
| Propositions 8.1, 8.2, 8.3 | A, Proposition 7 and Corollary 8; A2, Remark 3 | hostile audit |
| Proposition 9.2 | A, Proposition 10 | hostile audit; now read by both paper auditors |

The integrator was the hostile auditor of the target. The merger was paper auditor 1.

**Sources (md5):** `constructor_A2.md` ef82d5b1f1b9dacd9549f57eb3e56340 (main text), `constructor_A.md` 75437e1d10c08623625aa26ba4c185ac; hostile audit 8986d780306c55a17a2bfcbbe70e1420; blind reconstruction 20983b514dcb19dce8979752bf59cf94 (state of 20:14 PT; its final version, 20:27 PT, has the md5 81beaf4724d5139e2985155232d37c0a).

**References not opened by the two paper auditors:** [Sch14], [Gro96], [Gar06], [Hay74], [Mac38], [MM96], [Bon26]. The integrator had checked [Hay74] and [Mac38] in the source or in the registry.

**Build:** four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull or underfull boxes. All 104 labels have the same numbers as in draft 1.

## Dated notes, 30 December 2026, 01:48 PT

Old:
```latex
the solutions on a given $Q_\rho$ form a compact set, up to their size.
```
New:
```latex
the solutions on a given $Q_\rho$ form a compact set, up to their size. (Note added on 30 December 2026: for every $\rho>0$ the answer is yes if $\varphi$ is holomorphic on $Q_\rho$ and has a rotational symmetry of sufficiently high order \cite[Theorem~1.3]{ROT}.)
```

Old:
```latex
\emph{Bodies far from the ball.} The methods of this paper do not apply to them.
```
New:
```latex
\emph{Bodies far from the ball.} The methods of this paper do not apply to them. (For bodies with a rotational symmetry of high order see \cite[Theorem~1.6]{ROT}.)
```

Old:
```latex
\bibitem[Hay74]{Hay74}
```
New:
```latex
\enlargethispage{3\baselineskip}
\bibitem[Hay74]{Hay74}
```

Old:
```latex
\bibitem[RYZ12]{RYZ12}
```
New:
```latex
\bibitem[ROT]{ROT}
Curated by Paata Ivanisvili, \emph{Constant maximal sections and constant projections: rotations of high order and almost counterexamples}, companion paper, 2026.

\bibitem[RYZ12]{RYZ12}
```
