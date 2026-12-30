Curated by Paata Ivanisvili

# STATUS — paper/semi-one-sided-sharp

Status: DRAFT, paper audit pending

Version 1.0 (draft 1), 29 December 2026, 17:50 PT. "The logarithm in Nazarov's semi-one-sided uniqueness theorem is superfluous". 23 pages, 27 references, `amsart`. Problem N134; target `targets/semi-one-sided-7`; source: F. L. Nazarov, Algebra i Analiz 5 (1993), no. 4, end of § 2.3 (Theorem 2.4 and the remark after it).

| File | md5 |
|---|---|
| `main.tex` | `1c8a8db3cb182b5216c5d73ffab73f48` |
| `main.pdf` | contains a time stamp, changes with every build |

Sources, folder `targets/semi-one-sided-7/`:

| File | md5 |
|---|---|
| `constructor_A.md` | `9caeda4cb7d8e2bb286d7161f1771861` |
| `audit_hostile_A.md` (all claims VALID; I1–I5) | `c45aa64d419145aeec75debdd994d7a7` |
| `blind_reconstruction_A.md` (all claims proved, level 1) | `ea4101009672fa100f249eae2d82c730` |
| `blind_statements_A.md` | `02574dcd19a35e633eb6e520b88ef1a9` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes.

## What is in the paper

- Section 1: the question, Theorem A, Corollary B, Theorem C, Corollaries C.1, D, E; literature; what is superseded in the older papers of the project.
- Section 2: the idea of the proof. Sections 3, 4: **main proof of Theorem A**.
- Section 5: Corollaries B, D (with linear prediction), E. Section 6: Theorem C and Corollary C.1. Section 7: what remains open.
- Appendix A: **second proof of Theorem A**.

| Statement | Source | Read by |
|---|---|---|
| Theorem A, main proof (Prop. 4.1, Lemma 4.2) | blind reconstruction, Section 1; constants slightly changed (q = 3·10⁸, c₁ = 1/(4·10⁵q)) | its author, the integrator |
| Theorem A, second proof (Appendix A) | constructor, Sections 4–8 | hostile auditor, integrator |
| Corollary B | both sources (the same proof) | hostile auditor, blind reader, integrator |
| Theorem C with C > 32C_A² (Lemma 6.2, Prop. 6.3) | blind reconstruction, Section 3 | its author, the integrator (the hostile auditor checked another proof, with 128C_A²) |
| Lemma 6.1 (majorants) | both sources | hostile auditor, blind reader, integrator |
| Corollary C.1 (Morgan type) | constructor, Section 11, there without proof | integrator only |
| Corollary D | blind reconstruction, Section 4 (duality, weak limits) | its author, the integrator (the hostile auditor checked another proof) |
| Prop. 5.1, Prop. 5.2 (general weights, prediction) | added by the integrator; the proof is that of Corollary D | integrator only |
| Corollary E in the general form | constructor, Section 9, with fix I1 of the hostile audit | hostile auditor, integrator |
| Remarks 4.3, 4.4, 4.5, 5.3 | added by the integrator (Remark 4.4: the example is the one of the source audit) | integrator only |

## Points that a paper auditor should attack

1. **Lemma 4.2, Step 1:** Harnack in the rectangle from *one* point x₀ + iY; the quotient of the Poisson kernels; the numbers 83, 1024q, 10⁵q and c₁.
2. **Lemma 4.2, Step 2:** the two bounds (4.10) for the same function Φ; r > m is where D₀ > 256m is used; the discs stay in the rectangle; (4.11) for products of only some of the operators.
3. **Lemma 4.2, Step 3:** harmonic majorant on all four sides; α = 1/(4q).
4. **Lemma 4.2, Step 4:** the direction of the integration, κ_i > 2α, and the factor e^{−D} at y = y₀.
5. **Lemma 4.2, Step 5:** Turán's lemma in the variable x₀/N; the set E does not depend on anything that is chosen later; the coefficient of index k₀; the last inequality.
6. **Section 4.2:** the choice of j (maximum of 2^{−i}d_i) and (4.3); the case D₀ = 0.
7. **Section 4.4, Case 2:** the measures ¾ + ¾ − 1; the mean of v′ on the smaller circle; N′ log(1/ρ) ≤ c₁D₀/8 needs that three blocks are removed.
8. **Induction in Section 4.1:** the coefficients of e^{−t}f₁ are at least e^{−t}|c_k|; the removed coefficients are bounded by e^t.
9. **Prop. 6.3:** all three expectations; |S| ≥ 1/(4P); the constant 8C_A²; the Lebesgue point argument in Section 6.4.
10. **Prop. 5.1:** f̂(0) = −1, and the weak limit for general λ. **Prop. 5.2:** conventions of the spectral representation, and the density of polynomials times an outer function.
11. **Appendix:** (A.8), (A.9), the chain (A.13), and Case 2 of Lemma A.10 (list of the constructor, Section 14).
12. **Section 1.3 and 1.4:** the description of the literature and of the older papers.

## Literature

*Opened by the integrator (original, full text or abstract page):* Nazarov's paper in the author's file (archived copy of 22 February 2007, md5 347f6f8b717c4c5e0c658726c2e49bb3, the same file as the one used by the constructor and by the auditor): Theorems 1.4, 2.2, 2.4, Corollary 2.3, Lemma 2.5, §§ 2.1–2.5; Kulikov–Nazarov–Sodin (introduction and word search); Jaming; Malman (Theorem A); Demange § 1.6 (contents, statement of the one-sided theorem); Aleksandrov (introduction); Douglas–Shapiro–Shields (Theorem 2.5.1); Kozma–Olevskii (end of § 4); Olevskii–Ulanovskii (introduction, Section 6); Bondon (Theorem 3.1); Pourahmadi–Inoue–Kasahara (Section 1); Beauzamy 1992 (Lemma 3.2) and 1995 (first pages); Volberg–Jöricke (Theorem 1); Shamoyan (first two pages of the Russian original).
*Only data and abstracts or reviews:* Amrein–Berthier, Benedicks, Morgan, Nazarov 2000, Volberg 1982, Beauzamy–Enflo, Jöricke, Garnett's book (standard facts on H²).

## Not in the paper

- The better exponent in Theorem C (every C > 8C_A²; remark in the blind reconstruction, 3.3).
- The numerical tests of the constructor, of the auditor and of the blind reader; no proof uses them.
