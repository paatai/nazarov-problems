Curated by Paata Ivanisvili

# STATUS: paper/reflectionless-growth-small-order

Status: DRAFT, paper audit pending

"Growth of reflectionless measures for Riesz transforms of order at most three". Version 1 (draft), 29 December 2026, 23:19 PT, 13 pages, `amsart`, 10 references. Problem N055 (stays partial). No proof uses a computation.

| file | md5 |
|---|---|
| `main.tex` | 9a40f4aea3ed7ae21f7f92042b357eea |
| `main.pdf` | 8db362b36cfe60f72fffed67d2826a13 (changes with every build) |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no undefined references, no overfull boxes.

## Results

1. **Theorem 1.1** (1 < s ≤ 3, d > s): limsup R^{−2s/3}μ(B(0,R)) = ∞ for every nonzero nice reflectionless μ. New in the range 1 < s < d−1 for s = 2, and for s = 3 at the end point.
2. **Theorem 1.2** (1 < s ≤ 3, d > s): R^{−g}μ(B(0,R)) → ∞ for every g < 2s/(s+3); for s = 2 every g < 4/5, for s = 3 every g < 1. New for s = 2 and s = 3. Question 10.4 of Jaye and Nazarov stays open for these s, since 2s/(s+3) < s/2.
3. **Theorem 1.3**: the inequality ∬|U_r|²(dr/r)dν ≤ C∫|V|²dν without a term that contains the density.

The numbers are those of the proposal (Theorem 2 = "Addition B").

## Sources and checks

| source | md5 | used in |
|---|---|---|
| `targets/riesz-s2-sequence/blind_reconstruction_S2.md` | fa1e6eb9be38c51a6f76c3971f185c69 | Sections 2 to 5 |
| `targets/riesz-s2-sequence/constructor_S2.md` | 5ae62542b3a670281adf2bc61db33be4 | idea of Lemma 4.2 (end point), Remark 6.2 |
| hostile audit of the constructor's text | 22124ee17dbe71e9844bf7eb03d5967d | VALID; fix F1 (credit) is in Section 1.3; F2 in Theorem 1.1 |
| second reader of Addition B, `n055_additionB_second_reader.md` | f466526cf98a4e695accee6a1f935964 | VALID; he also read the proof of the inequality; his remarks 1 to 3 are carried out in Lemma 5.1, Section 5.3 and Section 1.3 |

## Differences from the checked texts

- Notation: the small parameter is ϑ = −κ/2 = −β > 0; the multipliers are written with p, q and a = (s+1)/2.
- Lemma 4.2 (μ(B(0,R)) = o(R^{2s/3}) at the end point) has a new short proof. It is a simpler form of Section 3(b) of the constructor's text: the integral over the scales is split at R/T and TR, without a weight. **Nobody has checked this form yet.**
- Section 3.2: uniform convergence on [1/N, N] instead of Fatou's lemma. Section 4: the function ω(R) instead of the constant C₁, so that the end point and the smaller exponents are one case.
- **Remark 6.1 (orders larger than three) is new and unchecked.** It says that all three theorems hold for every pair (s,d) with the strict digamma inequality (6.1), for example for s ≥ d−3 and for d ≤ 11. For integers 4 ≤ s ≤ d−2 this would give the exponents g < 2s/(s+3) for all large radii. The sheet N055 does not use it.
- Remark 6.2 quotes the second proof (constructor, Step 4) without its proof.

## Points for a paper auditor

1. Lemma 3.1: the constant does not depend on ν; choice of the ball B_j; the pairs far from x.
2. Lemma 3.2: only weak convergence is available and only weak convergence is used.
3. The third term in (3.4) and the factor 1−ϑ in Lemma 3.4.
4. Lemma 3.6: integrability of L_l for l = 1 (here ϑ > 0 is needed) and the continuation of (3.12) for l = 0, 1.
5. Lemma 3.7 for l = 0, where the argument comes close to π: (3.15), (3.16), uniformity in ϑ.
6. Lemma 4.1 (no smallness of the density at small scales is assumed) and Lemma 4.2.
7. Lemma 5.1: renormalization at infinity, sign of the term with H, the vector q.
8. Section 5.3: V as a test function; the term with Δ^{1/2}; the choice of η.
9. Remark 6.1: uniformity for l → ∞, y → 0, y → ∞.
10. Section 1.3: the comparison with the companion papers and with Tolsa and Verdera.

## Tests (folder `code/`; no proof depends on them)

- `check_formula_3_7.py`: Lemma 3.6 against quadrature, 12 cases, d = 3 to 6, l = 0 to 3; largest relative error 3·10⁻¹³.
- `check_multipliers.py`: 0 < A < π, (3.14) and (3.16) for 1 < s ≤ 3 (14432 cases, d up to 2000, l up to 1000), and 0 < A < π for 20 pairs with s > 3 (Remark 6.1); no violation.

## Literature checked on 29 December 2026

Opened: arXiv:1507.08329v1 (Section 2.3, Lemma 10.1, Propositions 3.3 and 10.2, Question 10.4), arXiv:1409.8556v1 (Lemma 7.1), arXiv:2609.32179 (its (1.3)), Tolsa and Verdera (Theorem 2). One new web search for growth theorems of order 2: nothing found. Not exhaustive.
