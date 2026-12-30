Curated by Paata Ivanisvili

# STATUS: `paper/szego-all-weights/` (problem N149, fourth paper)

Status: DRAFT, paper audit pending

**Version 0.9 (draft)**, 29 December 2026, 21:13 PT. "An exact higher-order Szegő condition for every polynomial weight". 26 pages, 29 references, `amsart`. Target: `targets/szego-all-weights/` (record of the checks of the proofs: `AUDIT.md` there).

| File | md5 |
|---|---|
| `main.tex` | f33475cda70a1d417f528645021ad6aa |
| `main.pdf` (contains a time stamp, changes with every build) | f48548f7e0df8dbe64efe78f7954e551 |
| `code/check_formulas.py` (evidence only), output in `check_formulas_output.txt` | e4651363366993b4570178cf191eb9c7 |
| `code/check_linear_part.py` (evidence only), output in `check_linear_part_output.txt` | 6cf217f4df7795247ecfbce59c75840c |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, no overfull boxes; auxiliary files removed.

## Sources

| Source | md5 |
|---|---|
| `targets/szego-all-weights/constructor_A.md` | f65642c865493b4994faca8d014317b9 |
| `targets/szego-all-weights/blind_statements_A.md` | 7698f8356f60edbf375d64502129ea25 |
| blind reconstruction 1 (Claims A, B, C, D, G) | ece4d8dc994acedec3001de9010d97a3 |
| blind reconstruction 2 (Claims E, F) | d5e3f92b77a19fb2cc44dd146c80feac |
| hostile audit (final; no fatal issue; D(3′) valid for every A) | b70658264775476a8bf1b7ae66827041 |

## Theorems, and where the proofs come from

| Paper | Sheet | Claim | Proof taken from |
|---|---|---|---|
| Theorem 1.1 (minimizers), Section 3 | Theorem 19 | A | blind 1, Section 2 |
| Theorem 1.2 (exact condition), Section 4 | Theorem 19(a) | B | blind 1, Section 3 |
| Theorem 1.3 (linear part, every A), Section 6.2 | Theorem 19(b) | D(3) | blind 1, Section 6. For A(2)A(−2) = 0 this is the only proof |
| Theorem 1.4 (one sufficient condition), Section 5 | Theorem 19(c) | C | blind 1, Section 5 |
| Proposition 6.1, example after it | text after Theorem 19 | D(1), D(2) | blind 1; example: constructor, II.9 |
| Proposition 6.3 (A = x²) | text after Theorem 19 | D(4) | blind 1 |
| Corollary 6.5 (theorem of Laptev, Naboko and Safronov) | – | consequence of II.15 | constructor, rewritten with Lemma 6.4 |
| Theorem 1.7 (circle), Section 7 | Theorem 21 | G | blind 1, Section 4 |
| Proposition 7.4, Section 7.4 | text after Theorem 21 | remarks in Part I | constructor, Part I |
| Theorem 1.5 (classification), Section 8 | Theorem 20 | E | Lemma 8.2 and Lemma 8.3(ii): blind 2, Sections 12–14; Lemma 8.3(i), (iii) and Lemma 8.4: constructor, Lemmas III.3, III.6, III.8 |
| Theorem 1.6 (A = (2−x)⁴), Section 9 | Theorem 20(d) | F | constructor, Theorem III.9 |

Sections 2–7 are self-contained; they quote only standard theorems (Weyl, Fejér–Riesz, Geronimus, invariance of domain, Denisov–Rakhmanov, Rakhmanov, Boole's identity is proved). Sections 8 and 9 quote the papers `jacobi-higher-order-szego` [I], `-2` [II] and `simon-one-critical-point` [III]; the list is in Section 8.1 (F1–F5), Section 9.1 (F6–F8) and in the proof of Theorem 1.5.

## Points for a paper auditor

1. Theorem 1.3 for A(2)A(−2) = 0: one proof only (Section 6.2, Step 4: the weak limit g, no concentration at the zeros of A). The hostile auditor (Section 3.4 of his report: VALID), two readers of the status panel and the integrator checked it line by line, and all of them tested it with own programs (A = (x−2)², the integrator also A = (4−x²)²).
2. Lemma 4.3: Boole's identity for the next state, the constant 1/18, the sets E_0, E_1.
3. Lemma 4.4, Steps 2 and 5: the cut-off function and the sign of the perturbation at both edges.
4. Texts that were written or changed by the integrator: Lemma 6.4 and the proof of Corollary 6.5; (F1), last sentence (semicontinuity along a subsequence); Lemma 8.1(b); the uniform convergence in Lemma 8.3(iii); Step 2 of Lemma 9.1 (written out from the proof of [III, Lemma 8.1]); the reduction of Theorem 1.6(a) to (b).
5. The quoted statements of [I], [II], [III] (numbers and hypotheses).
6. The credits to systems theory in Section 1.5.
