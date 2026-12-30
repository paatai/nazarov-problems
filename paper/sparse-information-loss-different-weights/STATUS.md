Curated by Paata Ivanisvili

# STATUS: paper/sparse-information-loss-different-weights

**Status: DRAFT, paper audit pending** (version 0.4, 29 December 2026, 21:56 PT).

"Multilinear sparse operators and multilinear Riesz transforms with different weights". 37 pages. Problem N028 (Lerner and Nazarov, *Intuitive dyadic calculus: the basics*, Section 14). Record: `targets/sparse-information-loss-5B/AUDIT.md`.

| | |
|---|---|
| `main.tex` | md5 c14e48111f676bf84d4f62ddff938e4b |
| source of the proofs | `constructor_B.md`, md5 d783d3b0ce14e9d7b3d3c949bb4fdaab |
| hostile audit | md5 6f1f4076236b09a3fbf8d61d6d6a7ee0: Theorems 1, 3 VALID, Theorem 2 VALID WITH FIXES |
| blind reconstruction | state of 21:37 PT, md5 0329b7eeda07dc211f29f043f3531542: Theorems 1, 2 PROVED, level 1; the upper bound in Theorem 3 (Claim 7) in progress |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no undefined references, no overfull boxes.

**Reader.** The integrator is the same person who made the hostile audit. So the integration is not a third independent reading. The paper auditors should be other readers.

## What is new against the audited text

1. All fixes of the hostile audit (list in AUDIT.md): the choice of gamma in (5.1), "for n >= 2" after Theorem 1, the credits in Section 1.4, the interval arithmetic in Appendix A.
2. **One logarithm in the upper bounds** of Theorems 1(b), 2(a) and 3 (before: the powers 2, m, and 2 and 3). The idea is from the blind reconstruction: do not split into about log K families, but keep one family with a larger Carleson constant ("spread with constant B"). The text was written by the integrator; **nobody else has read it** (he derived it a second time after writing it, 29 December, 21:56 PT, and found no error). It changes Section 3.1, Lemmas 3.2 and 3.3, the end of Section 3.7, Section 5.2, the cases in Section 5.3, and Section 6.4.
3. Remark 6.2 of the constructor (Claim 8, the maximal function), which had circular constants, is **not in the paper**. The companion paper `paper/multilinear-llogl` contains a stronger form (Corollary 2 there); see Remark 6.6.
4. Corollary 4 and its proof (Section 7.3), Sections 1.4 to 1.6, and the text of Appendix A.
5. New letters: words omega for the tree, D_n for the function R_n of the constructor, phi_n for p_n.

## Points that a paper auditor should attack

1. Lemma 2.1: the mean over the random signs, and absolute convergence of the integrals.
2. Lemma 2.5 (dilated cubes): the number of pairs in the Claim; the factor k+1.
3. Lemma 3.3 with different constants A_k, and the end of Section 3.7: the union over all levels is i-spread with constant B, U' is k-spread with constant B^2, the power 1/2+1/m.
4. Lemma 3.5: the order of the parameters, two distances from the slab, the part V from far away.
5. Proposition 5.2: the induction keeps the factor B; the index i keeps the constant 1; the case k = i in (beta); the choice of C_3 does not depend on the step.
6. Lemma 6.1: the sign in the Cauchy-Riemann defect and the orientation in Green's formula.
7. Lemma 6.3: (C1), (C2), (C3) are used exactly in the form in which Appendix A proves them. Run the programs in `code/`.
8. Lemma 6.4: the constants c_6, c_7 must not depend on the length of the short interval.
9. Propositions 4.1, 5.4, 7.1: all terms of the operators, the characteristic for cubes that meet a peak, both sides of the core.
10. Corollary 4: the case 1 < Lambda < 2.
11. The comparison with the literature (Section 1.4). No source was found for the exponents; the search was short.

## Open for the integrator

Update the row "blind reconstruction" and the sheet when Claim 7 is finished. (Claim 8 is not used.)
