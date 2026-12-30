Curated by Paata Ivanisvili

# STATUS: paper/pv-cauchy-gluing (problem N054)

Status: DRAFT, paper audit pending

"Positive measures with vanishing Cauchy transform: gluing data, hidden continua and typical solutions". **Version 1**, 30 December 2026, 04:27 PT, 14 pages, amsart, 13 references. Target: `targets/cauchy-transform-zero-6`. It is part (M) of the sheet.

main.tex md5 2d98e1c10a2f93b3d4cc850bb43070a7. Build: three runs of pdflatex, no errors, no undefined references, no overfull boxes.

## Why a separate paper

The results are independent of `pv-cauchy-arcs` (they quote only its Theorems 1.1, 1.2(d), 1.5) and of the theorem on all solutions with compact support (target -5, `paper/cauchy-combs`), which quotes Theorem 1.3 of this paper.

## Statements, sources, readers

H = `audit_hostile.md`, B = `blind_reconstruction.md`, A = `constructor_A.md`, I = integrator (author of the text).

| paper | target | printed proof | read by |
|---|---|---|---|
| Lemma 2.1 (complete metric) | Lemma 1 | A | H, I; B has an own proof |
| Lemma 2.2 (changes near finitely many points) | Lemma 3 | A, compactness as in Lemma E of B | H (A's version), I |
| Lemma 2.3 (cutting) | Lemma 4 | **B, Lemma D** (all vertices on the arcs are raised by h) | B (author), I |
| Lemma 2.4 (new arc) | Lemma 2 | **B, Lemma A** (T = cosh of the primitive) | B (author), I |
| Theorem 1.1 | Theorem 1 | construction as in both; (b) **B** (maximal arcs) | B (author), I |
| Theorem 1.2 | Theorem 2 | **B** (no theorem of Gołąb) | B (author), I |
| Lemma 5.1, Theorem 1.3 | Theorem 3, claim (5.2) | surface and capacity: B; the common Lemma 5.1 is **new text by I** for the two parts of Theorem 3, from (5.2) of A and Section 1 of B | I only in this form |
| Theorem 1.5(a) | Theorem 4(a) | A with C1, C2 of H | H, I; B has an own proof |
| Theorem 1.5(b), Remark 6.1 | Theorem 4(b), corrected last clause | **B** | B (author), I; H found the same error and the same example |
| Theorem 1.5(c) | Theorem 4(c) | B | B (author), I; H checked A's version |
| Definition 1.6, Proposition 1.7, Lemma 7.1 | Theorem 5, list of natural data | H (Claim R, F1; definition with (1.3) = O1 of H) | H (author), I |
| Theorem 1.8 | Theorem 5 | A = B | H, B, I |
| Section 1.8 | Section 0.1 | A with F4 of H | H, I |

## Points to attack

1. Lemma 2.3: the tree T_h, and the claim that the two surfaces agree off small discs.
2. Lemma 2.4, Steps 2 to 4: the order of the choices (first M, then a, b).
3. Lemma 5.1, last part, and the check of its hypotheses in Section 5.3 (new text).
4. Theorem 1.5(a): the coarea argument with (1.2).
5. Theorem 1.5(c): the classical results on parallel slit maps are quoted from [AB] and [AS]; [AS] was not opened.

## Changes compared with the target

F1 to F4 and C1, C2, C3, C5 of the hostile audit are built in. The remark on supports equal to R (C4) is not in the paper. O2 of the audit (typical solutions have no hidden continuum) is not in the paper; it needs a second reader. The numerical check of the constructor (`code_A/add_arc.py`) is a test and not part of a proof.

## References

[AB], [JN], [MPV], [Bis], [Bis2], [Ham], [ILRS]: data compared with the DOI registry or arXiv. [Ham]: Section 5 read. [Leu]: abstract read. [LR]: abstract and introduction read. [AS]: not opened. Companion papers: [Arc] version 2, [L] version 2.
