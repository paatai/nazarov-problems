Curated by Paata Ivanisvili

# STATUS: paper/reflectionless-near-integers

Status: DRAFT, paper audit pending

"Reflectionless measures for Riesz transforms of dimension slightly larger than an integer". Version 1, 30 December 2026, 01:30 PT. 9 pages, 8 references, `amsart`. Problems N052, part (a), and N047; both stay partial.

| | |
|---|---|
| `main.tex` | md5 `05dc71a7cd158b2548123c4ee0499682` |
| `main.pdf` | md5 `53940d6262a5cb1b66ad9fa09aa8c0cc` (changes with every build) |
| Source | `targets/riesz-random-zoom/constructor_Z.md`, md5 eafe6004d736f798e43418f630e24bd4 |
| Checks of the source | `targets/riesz-random-zoom/AUDIT.md`: hostile audit VALID, blind reconstruction PROVED (level 1) |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no overfull boxes |

## What is new (as far as we can tell)

1. Theorem 1: for integers 2 <= n <= d-2 with the inequality (1.3) (all of them if d <= 11) there is no nonzero reflectionless measure with growth s for n < s < n+eta. Before: 0 < s < 1 (with an L2 bound), 1 < s < 4/3+eta_d, d-1 < s < d.
2. Theorem 2: the maximum principle of Eiderman and Nazarov for these s (by their argument).
3. Proposition 8.1: for the integer exponent n itself, a reflectionless measure that is regular at small scales in the sense of (8.1) is zero.

## Differences from the audited text

- The lower bound of the quadratic form is the pointwise bound of the hostile audit, Section 3(e) (Lemma 6.2 here). It replaces Lemmas 6 and 7 of the source, a compactness argument. The integrator checked it.
- Lemma 5.1 has a short proof (from the blind reconstruction, Section 7) next to the reference.
- Lemma 5.4 is stated for the radial term only; more is not needed.
- Remark R3 of the source (what one gets for all s) is left out.
- Proposition 8.1 is the cross-check of the hostile audit, Section 3(f); the blind reconstruction proves it in another way (its Sections 4 to 6).

## Points that a paper auditor should attack

1. Lemma 3.1: absolute integrability for 1 <= kappa < kappa_c, and the separate integration of the two braces.
2. Lemma 4.1: the constant must not depend on s-n (growth at large distances, normalization (4.1)).
3. Lemma 5.3 near (s,kappa) = (n,2), where a and xi are small at the same time.
4. Lemma 2.1: [1, Proposition 7.2] for the pairs with (1.3) that are outside the hypothesis (1.4) of [1].
5. The order of the choices in Section 7: kappa depends on s; no constant does.
6. Comparison with the literature in Section 1.3.

## Marks in the source file

Three comments "% AUDIT, BLIND (Theorem Y)" or "% AUDIT" in `main.tex` contain sentences that are not printed. They wait for the checks of Theorem Y (second paper) and of one claim of the blind reconstruction.
