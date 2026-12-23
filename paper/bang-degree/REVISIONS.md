Curated by Paata Ivanisvili

# REVISIONS: "On the Bang degree of smooth functions: polynomials, arithmetic operations and changes of variable"

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 (03:18 PT, 22 December 2026, 18 pages) | `25cb1e3b4424744bcee4ff489ff06f37` | read completely by both paper auditors |
| **version 1.0, final** (04:17 PT, 22 December 2026, 18 pages) | `d3a76e9787cffc6e2a512883d889ff0b` | this version |

## A. Fixes of the two paper audits

A1 = `AUDIT_paper_1.md` (5 minor points), A2 = `AUDIT_paper_2.md` (11 minor points). Both: ACCEPT WITH FIXES, fatal 0, major 0. All points are applied. No proof of draft 1 had an error.

| Place | Change | A1 | A2 | Text used |
|---|---|---|---|---|
| Preamble | unused macros removed (`\Z`, `\dist`; also the unused environment "Definition") | 4 | – | A1 |
| Abstract | at most 1920 characters (now 1890); the class M_j = j! r^{−j} of the Bang degree of an analytic function is named | 1 | 1 | both, shortened |
| Abstract | "For other φ, if M_j/j! is supermultiplicative, …": for φ(x) = x, 1−x a linear bound always holds | – | 1 | A2 |
| Section 1.2 | convention for 𝔫_f = ∞ | – | 2 | A2 |
| after Theorem 1.2 | relation to Theorem B of the source stated exactly | – | 3 | new text, because the theorem is stronger now |
| Theorem 1.3 | the maximum can be +∞ if A is not quasianalytic | – | 4 | A2 |
| before Theorem 1.11 | part (1) is not used in the other proofs | – | 5 | A2 |
| Section 1.4 (2) | with log(1/‖f‖) rounded up, the inequality is in [Rai3, Theorem 5.1], [Rai1, Theorem B.1] | – | 6 | A2 |
| Section 1.4, Variants | [Rai3, (15)] (bound n for the number of zeros in the case of an outer maximum); [Rai3, Theorem 5.1]; [Rai3, Section 6.2] (analytic degree of A. Brudnyi) | 2 | 7 | A1 for (15), A2 for Section 6.2 |
| Section 1.4, Variants | Jaye–Mitkovski and Martin use the degree with a uniform lower bound and with a general threshold; Martin, Lemma 5.4 | – | 8 | A2 |
| Section 1.4, Quotients | necessity in the quasianalytic case: Hörmander, [Rud, p. 799] | 3 | – | A1 |
| Section 1.4, Quotients | Bruna treats the classes ⋂_λ⋃_C | – | 9 | A2, one sentence |
| Section 1.4, Compositions | restriction to an interval of length 1; 1 ≤ q < κ | – | 10 | A2 |
| Section 1.5 | the item with two questions | 5 | – | both questions are answered now, the item is gone |
| References | title of [NSV] without question mark; new entries [JMi], [Mrt] | – | 8, 11 | A2 |

The new citations were compared with the originals before they were used: Rainer 2208.04006, (15), Theorem 5.1, Section 6.2; Rainer 2606.08183, Theorem B.1; Rudin 1962, p. 799; Jaye–Mitkovski 1808.02149, Section 2.1 and Remark 2.6; Martin 2112.01788, (2.1) and Lemma 5.4; the title page of [NSV].

## B. New mathematics (optional additions of the auditors, checked completely before use: `SECOND_CHECK_optional.md`)

| Place | Old | New | Source |
|---|---|---|---|
| Theorem 1.2 | A regular with constant γ; ‖f‖_I ≤ (C(γ)\|I\|/\|E\|)^{2(𝔫_f+C(γ))}‖f‖_E | every weight; ‖f‖_I ≤ (200\|I\|/\|E\|)^{𝔫_f+1}‖f‖_E; the exponent 1 is best possible for 𝔫_f = 0 | A1, `optional_1.diff` |
| Lemma 3.1, Lemma 3.2 | exact zeros of the derivatives; a second part for regular weights | one statement with a parameter t that also covers small values of the derivatives | A1 |
| Proposition 3.3 | second part for regular weights | removed; the first part is a special case of Lemma 3.2 | A1 |
| Section 4 | proof by short intervals and V. A. Markov's inequality for coefficients | interpolation at N points, Rolle's theorem, Lemma 3.2 | A1 |
| Theorem 1.5 (products) | regular weights, C(γ)(𝔫_f+𝔫_g+1) | every weight, 8(𝔫_f+𝔫_g+2) | A1 (A2 has the same result with another constant) |
| Remark 5.5 | regular weights, C(γ,A(1)) | every weight, C = 200(1+2A(1)) | A1 |
| Theorem 1.4 | G = closed r-neighbourhood | every compact G that contains it | A1, `optional_2.diff` |
| Section 1.2 | definition of regular weights | removed, not needed any more | A1 |
| Section 1.4 (2), Section 1.5 | "we do not know whether (1.8) of the source holds as printed for 𝔫_f ≥ 1"; two open questions | it holds as printed for 1 ≤ 𝔫_f < ∞; both questions are removed | A1 |
| Section 1.4, "new as far as we know" | – | "the exponent and the absolute constant in Theorem 1.2" | A1 |

## C. Wording by the merger

- after Theorem 1.2: "improves" in place of "is a stronger form of" (for 𝔫_f = 0 the printed Theorem B is false); "(so 𝔫_f = 0)" in the example;
- proof of Lemma 3.2: the case H = 0;
- Section 1.4: one sentence on [JMi, Remark 2.6] (compactness; A2 has it in `optional.diff`); "the rounded degree" in place of "his degree" in two places;
- abstract: last sentence, and "up to a bounded error".

Numbers that changed: Lemma 3.2 is now the lemma on paths (before 3.3), Proposition 3.3 the form of Bang's lemma (before 3.2); the formula (1.3) is now the linear bound (before (1.4)); the formulas in Sections 3 and 4. All other statements keep their numbers.
Build: three pdflatex runs, no warnings, no overfull or underfull boxes, no undefined references.
