Curated by Paata Ivanisvili

# STATUS: paper/riesz-max-principle-integers

Status: DRAFT, paper audit pending

"The maximum principle for Riesz transforms of integer order". Version 1, 30 December 2026, 05:12 PT. 22 pages, 11 references, `amsart`. Problems N047 (stays partial) and N052, part (a) (one restriction).

| | |
|---|---|
| `main.tex` | md5 `bc86d446ddfdbda28a85e6e5168a4b11` |
| `main.pdf` | md5 `241234dbeb11d2d2956531731b842efc` (changes with every build) |
| Source | `targets/riesz-max-principle-integers/blind_reconstruction_2.md`, md5 7021941ed8b23b3ce79429e9d043f69a (second proof) |
| Checks of the source | `targets/riesz-max-principle-integers/AUDIT.md`: Theorem 1 has two independent proofs (hostile audit of the first one); Theorem 3 for all real s: hostile audit VALID WITH FIXES (audit_hostile_T.md); third reading of the whole second proof by the integrator |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, largest overfull box 3.4 pt |

## What is new (as far as we can tell)

1. Theorem 1 for s = n: the maximum principle for integers 2 <= n <= d-2 with (1.2). For n < s < n+eta it was known (`paper/reflectionless-near-integers`); the proof here covers these s, too.
2. Theorem 2: the density is bounded by the field on the support.
3. Theorem 3 for all real 1 < s <= d-2. For integers with (1.2): `paper/reflectionless-near-integers`, Proposition 8.1.

## Numbers in the paper and in the source

Section 2 = Part A (Lemma 2.1 = A3, 2.2 = (A7), 2.3 = Lemma A, 2.4 = (A8), Section 2.7 = A9). Section 3 = Part B (3.1 = B1, 3.2 = B2, 3.3 = B3, 3.4 = B4). Section 4 = Part C (4.1 = C1, 4.2 = C2, 4.3 = C4, 4.4 = C5, 4.5 = C6). Section 5 = Part D (Proposition 5.1 = D1, Lemma 5.2 = D3, 5.3 = D4 and D5). Section 6 = Part P (6.1 = P3, 6.2 = P4, 6.3 = P5, 6.4 = Steps 1 and 2 of P6). Section 7 = Part E.

## Differences from the source

- The three fixes of the hostile audit of Part A are built in (Lemma 2.3, Sections 2.6 and 2.7), and its two cosmetic remarks.
- Lemma 2.2: the error is C(k,N) eta + C k^3/N. Section 4.5, (3): the condition 2a_1 < d-s is stated. Lemma 6.3, Step 4: the tails of the heights are treated with the definition of the optimal plane and with the convergence to a flat measure.
- Notation: the codimension is s*, the weights of the test functions are `\varpi`, the length of the cut-off in Section 6 is Lambda.
- No other mathematical change.
