Curated by Paata Ivanisvili

# STATUS: paper/reflectionless-below-codimension-one

Status: DRAFT, paper audit pending

"Reflectionless measures for Riesz transforms of codimension slightly larger than one". Version 1, 30 December 2026, 02:12 PT. 11 pages, 14 references, `amsart`. Problems N052, part (a), and N047; both stay partial.

| | |
|---|---|
| `main.tex` | md5 `7be9fc73a92255816a0c5f6ca268e3ec` |
| `main.pdf` | md5 `d6bc48d5dcef87f77e7efbc41d8451aa` (changes with every build) |
| Source | `targets/riesz-random-zoom/constructor_Z2.md`, md5 0e62e68ddcc9c24a559855532ca2d608 |
| Checks of the source | `targets/riesz-random-zoom/AUDIT.md`: hostile audit VALID (five cosmetic remarks), blind reconstruction PROVED (level 1) |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no overfull boxes |

## What is new (as far as we can tell)

1. Theorem 1: for every d >= 3 there is eta(d) > 0 such that there is no nonzero nice reflectionless measure for the s-Riesz transform if d-1-eta(d) < s < d-1.
2. Theorem 2: the maximum principle of Eiderman and Nazarov for these s (by their argument). The constant is not bounded as s tends to d-1.
3. Theorem 3: for s = d-1 a nice reflectionless measure is flat if the length of its field attains its supremum off the support; no lower bound for the density. A partial answer to Question 4.10 of Tolsa's survey of 2026 for n = d-1.
4. Lemma 5.1: the stress-energy tensor of the field of a reflectionless measure is divergence free up to an explicit error O(d-1-s).

## Numbers in the paper and in the source

Lemmas 2.1, 2.2 = Lemmas 1, 2; Lemma 3.1, Corollaries 3.2, 3.3 = Lemma 3, (2.2), (2.3); Lemma 4.1 = Lemma 4; Lemma 5.1 = Lemma 5; Lemma 6.1 = Proposition 6; Lemma 7.1 = Lemma 7; Lemmas 8.1, 8.2 = Lemmas 8, 9; Section 9 = Section 8.

## Differences from the source

- The cosmetic remarks 2 to 5 of the hostile audit are carried out (remark 1 concerns the sheet).
- Credits added: boundedness of the field is Corollary 7.2 of Jaye and Nazarov I, and Section 3 is a form of their Collapse Lemma (Proposition 6.1 there); both sources opened. The stress-energy tensor: Serfaty's lectures, Section 6.1. For d = 2 Jaye and Nazarov use the resolvent identity.
- One sentence in Step 2 of Lemma 6.1 is written out. The proof of Theorem 2 is given in full.
- No other mathematical change.

## Points that a paper auditor should attack

1. Lemma 5.1(i): the kernel averaged over spheres, and the use of <X.F> = 0; (ii): the interchange of limits.
2. Lemma 6.1, Step 2 (blow-up at a touching point without a lower density bound) and Step 4 (passage across the support).
3. Lemma 7.1: the number of balls in the Harnack chains against the power of eps_j; the position of the limit plane.
4. Lemma 8.2: the unknown rate eta_j, exp(C tau_j) = eps_j^(-o(1)), Step 3 (heights over the distance log(1/eps_j)).
5. Section 9, (b) and (c): no mass on the hyperplane; the same w on both sides.
6. The comparison with the literature in Sections 1.1, 1.2 and Remark 10.3.
