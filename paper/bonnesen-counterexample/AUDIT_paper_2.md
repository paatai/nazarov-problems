Curated by Paata Ivanisvili

# Paper audit 2: `paper/bonnesen-counterexample` (N109)

**Audited:** `main.tex`, draft 1, 19 pages, md5 0b28e9a02698fd707e4c5ccc960ee24e at the start (03:46 PT) and at the end of the audit, 22 December 2026. FINAL VERSION.
`AUDIT_paper_1.md` and the folder `code_audit1/` were not opened.

## 1. Verdict

**ACCEPT WITH FIXES. 0 FATAL, 0 MAJOR, 11 MINOR.**

- I read every proof line by line as if it were new and derived every formula again. There is no gap. Both theorems, the corollary and all lemmas are correct as printed, except for a harmless slip about the domain of two kernels (finding 8).
- The abstract and the introduction claim what is proved. One sentence of the abstract is literally wrong, because the word "non-trivial" is missing (finding 1).
- The credits for the even dimensions and for equal central sections and projections are right; three sentences should be more exact (findings 2 to 4).
- I found no earlier or simultaneous solution in odd dimensions (Section 5).
- `code_audit2/fixes.diff` contains findings 1 to 10. It applies with `patch -p1`; three runs of pdflatex give 19 pages without warnings. Finding 11 is for the writer.

## 2. Points of the order

| Point | Result |
|---|---|
| Functional equation for bodies of revolution | Correct. Section formula (Lemma 2.3), first variation (Lemma 2.5), the signs in (3.2), and (4.6), (4.8), (4.9) derived again. The cancellation at z = 1 (Lemma 4.3) follows from M = P for u ⊥ e, and the argument with test functions E supported in (y₀,1) is complete |
| Linear equation (Proposition 5.1) | Correct. The weight (1−z)^{1/2} gives a contraction, because Ξ extends continuously to z = 1 with the value T′(1)^{1/2} < 1. The bounds are uniform in 𝔓_ρ: T−T₀ has three zeros, which costs three derivatives, and distance in C³ is assumed. In Step 3 the case k = 0, where w₀(1) = 1, is treated separately and correctly |
| Loss of derivatives, tame estimates | Correct. The points (l, k−l+1) lie on the line l+j = k+1 between (k−1,2) and (0,k+1), and [𝔭]₂ is bounded. So E loses one derivative against the coefficients, and η = D^{m+1}E loses ⌈m+1⌉ more |
| Nash–Moser theorem | The hypotheses hold: tame spaces (Lemma 7.3), smooth tame map (Lemma 7.5), unique solvability for **every** ζ in a neighbourhood, continuous tame family of inverses, hence smooth tame. The definitions and theorems were compared with the text of Hamilton's paper: II.1.3.2–II.1.3.8, II.2.1.1, II.2.1.5, II.2.1.6, II.2.2.1, II.2.2.2, II.2.2.6, II.2.3.3, II.3.1.1, III.1.1.1. All numbers are right |
| Why the linearization is solvable for all small ζ | Correct, and it is the decisive point: the conditions T(y₀) = y₀, T′(y₀) = 1 and the value ν(y₀) depend only on H₁ on [−y₀,y₀] (Lemma 4.4); T(1) = 1, ν(1) = 1 and (A3) hold for every body (Lemma 4.3) |
| Smoothness at the poles | Correct. h(v) = H(⟨v,e⟩) with H smooth on [−1,1], so h is smooth on the sphere, and p(±1) = q(±1) > 0. The factor 1/t² in (3.1) is harmless, since the integrand vanishes for \|t\| ≤ y₀ |
| Excluded case d = 4 | Correct. σ₄ = 0, and T′(y₀) = q(−y₀)/q(y₀) = ν(y₀) at every fixed point (Remark 6.4). For d = 3 and d ≥ 5 the number σ_d is positive (exact arithmetic with symbolic d) |
| Order of the choices in Proposition 6.3 | Correct: C₁, C₂, c_*, σ_d depend only on d (C₂ is uniform in s ∈ [½,1]); then y₀; then ε. The double zero is exact by the implicit function theorem; the determinant is not 0, because Δ″(1) ≠ 0 |
| Non-congruence | Correct; one sentence is too short (finding 9) |
| Positive curvature | Correct: p, q > ½ in the neighbourhood 𝒩, and all bodies stay in 𝒩 |
| "Every C^∞ neighbourhood" | Correct. The coefficients of a_ε are bounded, so H₁ → 1 in C^∞ as ε → 0, and K₂(c) → K₁ as c → 0 |
| Theorem 2 | Correct, for all d ≠ 4. The estimate \|Λ^{(k)}\| ≤ C_k(r−w₀)^{−2k}ϖ was derived again by induction |

*Statements that had not been checked twice before:*
- **Section 1.4 (a), c_L → 0:** true, but the printed argument omits the linear parts of a and b (finding 6).
- **Remark 8.1, d = 4:** proof complete and correct.
- **Remark 6.4:** proof complete and correct.
- **Remark 8.2:** correct as an explanation; it is not used.
- **Lemma 3.2, directions with x < 1/8** (slab argument): proof complete and correct.
- **Lemmas 7.4 and 7.5:** proofs complete and correct. In (d) the bound uses that ‖Φ(ζ)‖₂ is bounded near a given point; this holds since Φ is continuous.

## 3. Findings (all MINOR)

The exact old and new texts are in `code_audit2/fixes.diff`.

1. **Abstract, last sentence.** "… has zero divisors among smooth functions, although it has none among polynomials" is literally false: B(a,b) ≡ 0 if a is even and b odd, or if a is linear, also for polynomials. New: "the bilinear form on odd functions that describes the problem there has non-trivial zero divisors among smooth functions, although it has none among polynomials."
2. **After Theorem 1, "Theorem 2 of [NRZ13] gives more".** That theorem states neither smoothness nor closeness to the ball. Both follow from its proof; Section 6 of [ANRY23] says that the bodies are close to the ball in C². New: "Theorem 2 of [NRZ13] and its proof give more: the bodies constructed there are smooth, have positive curvature and can be taken as close to the ball as we like …"
3. **Section 1.3, Projections.** "there are even non-congruent convex bodies" can be read as "even bodies", which would be false. Reworded. The idea is credited to Gardner–Volčič and Goodey–Schneider–Weil, as [RY13] does itself.
4. **Section 1.3, Even dimensions.** "the maximal sections agree in most directions" is not what is proved. They agree if ⟨u,e⟩² ≥ 7/16, that is, for directions near the axis; for large d these are few. New: "for all directions that are close enough to the axis". Also added: [NRZ13] takes the general idea from [RY13].
5. **Section 1.4 (a).** Version 1.1 of [Iv] says itself that Lemma U is false. Added.
6. **Section 1.4 (a), c_L → 0.** c_L is defined with functions orthogonal to the linear ones, but a and b of Theorem 2 have linear parts. One has to subtract them first, which is possible because B(ℓ,·) ≡ 0. One sentence added.
7. **Figure 1.** The point τ and the values 0.85 and 0.74 are those of d = 3 (recomputed: 0.845 and 0.736; for d = 4 they are 0.861 and 0.719). The caption should say "in ℝ³".
8. **Section 4.2.** κ_±(x,t) = κ[k_±](x,y_±(x),t) and (4.5) need y_±(x) ∈ J = [3/8,1]. For x near 1/8 this fails, since there y_± ≈ 0.354. It is harmless: later only x = x(z) with z ≥ 2/5 occurs, and then y_± ≥ 3/8. One sentence added.
9. **Section 7, "No two of the bodies are congruent".** The orbits are said to be open "because they contain with a point its parallels with respect to both axes". At a point in the plane of the two axes the two parallels have the same tangent space. The argument works at the other points of the orbit. Two sentences added.
10. **Section 7.3.** 𝒲 has to be open, so that the bodies K₂(c) near K₁ belong to it. Added: "we may assume that it is open".
11. **For the writer (not in the diff).** The source contains a long internal comment ("PLACE RESERVED FOR THE COMPLEMENTS", lines 131–144); it must be removed before the file is given away. The checks it waits for are recorded (sheet N109, part "Complements"). So open question (2) of Section 1.6 is no longer up to date: if one of the two bodies is a body of revolution and both boundaries are real-analytic with positive curvature, then the bodies are congruent. Question (1) should mention what is known near the ball. If the complements are added, their proofs need a new reading; I have not read them.

*Optional:* the letters κ (volume of a ball) and ϰ (kernel) are close to each other in Section 4.

## 4. Numerical tests (evidence only; `code_audit2/`, output in `results.txt`)

All programs are my own and were written from the printed text.

- `t1_exact.py`: exact algebra for (2.1), (2.2), (2.6), the bracket in the proof of Lemma 2.5, all steps of Lemma 6.1 for a general odd polynomial of degree 9 and symbolic d, Lemma 6.2, and the formulas of Remarks 6.4 and 8.1.
- `t2_geom.py`: Lemma 2.3 against a computation that uses only the support function and radial integration in the hyperplane, d = 3, …, 6: relative error 10⁻¹⁴. The derivatives (2.5) and Lemma 2.5 against difference quotients.
- `t3_formula.py`: both sides of (4.6) for d = 3, …, 6; formula (4.5); the relations of Lemma 4.3 at x = 1; the first-order formulas (6.3) and (6.4) for d = 3, …, 6.
- `t4_chain.py`: the whole linear mechanism for d = 3 and d = 5. A body K₁ with an exact double zero and ν(y₀) > 1 is computed (with another polynomial than in the paper, for which σ is larger), the functional equation (4.8) with f = 0 and E(1) = 1 is solved, and the result is inserted into the bodies (3.1). The contributions of the two ends of the maximal section cancel up to a relative error of 10⁻¹¹ for d = 3 and 4·10⁻⁹ for d = 5, wherever they are larger than the rounding errors. The maximal sections change only at second order: the change is divided by about 4.0 if the perturbation is halved. All bodies used are convex, and for d = 3 the projections agree up to 3·10⁻¹³.
- `t5_zero.py`: Theorem 2 with the polynomial of the paper and y₀² = ½. B(a,b)(u), computed from the definition on the circles C_u, is at most 1.2·10⁻¹⁰ in the nine directions tested, while ∫|∂_u a ∂_u b| lies between 5·10⁻³ and 7·10⁻².

## 5. Credits, literature, novelty

*Read in the sources:* [NRZ13] complete; [NRZ14] introduction; [RY13] complete; [GRYZ12] introduction, Theorem 3.1, Section 4; [ANRY23] Sections 6 and 7; [RYZ12] Sections 4 and 7; [Gar26] pages 5, 36, 37; [BIRS26] Section 1; [Bon26a] pages 270 and 271; [Ham82] as listed above; the companion papers [Iv] and [CS] for every statement that is quoted. All quotations are literal, and all theorem numbers are right. The case of equal constants is indeed in [Bon26a, p. 271], for ℝ³, with a theorem of Blaschke.
*Not seen:* page 51 of Bonnesen–Fenchel, the Danish paper of 1926, the two papers of Klee, Gardner's book, and the numbers of the theorems in [MM96] and [MMO00]. The abstract of [MM96] contains the statement that is quoted. The paper says for the date 1929 that it relies on a quotation.
*Bibliography:* compared with Crossref; no error. Every entry is cited.

*Search for other solutions (22 December 2026):* arXiv (key words, and all papers of Ryabogin, Zvavitch and Yaskin since 2023), Crossref, zbMATH, HAL, Zenodo and the other repositories in DataCite, OpenAlex (all works that cite [NRZ13] or [ANRY23]), World Research State (index of the full text of 12382 papers; no hit for Bonnesen), Hexagon (no hit for Bonnesen, maximal sections, or sections and projections), web search. **No solution in odd dimensions was found.** Near misses:
- Z. He, *What maximal section perimeters fail to determine* (World Research State P004127, December 2026): perimeters instead of areas, no projections. A tame right inverse and an iteration near the ball are used there, for another problem. No credit is needed; a mention is possible.
- A. Zvavitch, arXiv:2608.29505 (August 2026): quotes [NRZ13] for the even dimensions only.
- The report [BIRS26] says that harmonic analysis "has led to the resolution of … the Klee and Bonnesen problems", without a reference. The paper quotes this and says how it understands it. I agree with this reading; asking one of the authors of the report before the result is announced remains a good idea.

## 6. House style

Author line and pdfauthor are right; the disclosure sentence stands exactly once; no names of products, companies or assistants; no e-mail address; no internal words in the printed text (in the source only the comment of finding 11). No overfull lines, no undefined references.

## 7. Comparison with the sheet and the target

The theorems agree with sheet N109 and with `AUDIT.md` of the target. The paper contains more than the sheet in three places: the case of all d ≠ 4 in Theorem 2 with the counter-statement for d = 4 (Remark 8.1), c_L → 0 (Section 1.4), and Remark 8.2. The proofs are in the paper; see Section 2.
