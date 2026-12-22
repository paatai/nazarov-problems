Curated by Paata Ivanisvili

# Paper audit 1 — paper/nodal-count-variance-upper

"The variance of the number of nodal and level components of random waves: an upper bound and exact asymptotics", Tuesday 22 December 2026.

**Verdict: ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 10. All proofs are complete and correct. The ten fixes concern credit, wording and one missing definition; no theorem, constant or proof step changes.

## 1. Object

| | md5 |
|---|---|
| `main.tex` at the time of the order | 2112466d3fe4a9aa9e9e4cdff2e7153f |
| `main.tex` audited (in the folder since 03:39 PT) | 6b700d58831568fd246594c4b835825b |
| `main.tex` at the end of the audit | 6b700d58831568fd246594c4b835825b |
| `code_audit1/fixes.diff` | d977420d76fbe08c4c83302f2dacb89a |
| `code_audit1/optional.diff` | 450d9695dff5d518879e5b3bb0343fd6 |

The draft was replaced while I read it. The new version adds the lower bound c n² in Theorem 1.3 (c) (Lemma 6.6), replaces Lemma 6.4 (b) by a stronger statement (ν_ρ is real analytic), and allows shifts of any size in Lemmas 3.4 (b) and 6.2 (b). I compared the two versions line by line and audited the new one completely. It compiles without warnings (19 pages; 20 with the fixes).

## 2. The points of the order

- **Theorem 1.1.** The paper does not use the covariance formula by interpolation or a four-arm type event; that is the method of the older companion paper with the exponent 7/2. Here the components are sorted by diameter L, each count is an integral of a local functional that depends on about CL coefficients, and the correlations of two such functionals are bounded by Lemma 2.3. The sum over distances is Lemma 2.4. I checked this route step by step; it is correct, on the sphere and in the plane.
- **Theorem 1.2.** Correct in all three cases, including the logarithms: a = 1/2 gives (log n)^{3/2} for the norm, hence (log n)³. The comparison m(L) ≤ m_n(L) for L ≥ 2 is right with the stated radii and diameters.
- **Theorem 1.3.** Correct, with the constant 576 b². I recomputed 9 = (1/24)(6/16)24², (16/π) log n for the integral, and 4π·9·16/π = 576; the factor 8/3 in b_ρ comes from the mean 3/8 of cos⁴. The remainder O(n²), the central limit theorem and the new lower bound c n² are proved.
- **Theorem 1.4.** Correct: C¹ density away from 0, order two, the constant 𝓘(Ω)ℓ²ν′(ℓ)², joint limit law with one normal variable. No theorem from percolation theory is used.
- **Uniformity of the local limits.** All constants up to Section 5 are independent of n. The limits n → ∞ are used only in Section 6 (fixed ρ; Lemma 6.1 with a rate, dominated convergence in Lemma 6.6 with the bound min(1, D⁻³)) and in Proposition 7.1 (fixed L, then dominated convergence with the uniform bound C L^{-1/2}). Both uses are justified.
- **Nodal domains and components.** On the sphere there are N(f_n) + 1 nodal domains, so the variances agree. For excursion sets each bounded component is counted by its outer boundary curve; the bijection in Section 5.2 is right, and convexity of Ω is used correctly.
- **Sphere and plane.** On the sphere the parts of order 1 and 2 vanish by irreducibility and scaling. In the plane they do not vanish because of the boundary; Lemma 5.2 bounds them. At the level 0 the sum s_L vanishes by scaling. The antipodal points are treated correctly (D = n̄ sin θ is small there).
- **The two companion papers** do not contradict each other. The title, the statements c n and c R, and the citation of Theorem 1.1 with the exponent 5/2 agree in both. The notation N_LS(R,ℓ), N_ES(R,ℓ) is the same; the plane wave is called g here and F there.

## 3. Line-by-line check

| Statement | Result |
|---|---|
| Lemma 2.1 | correct |
| Lemma 2.2, (2.3)–(2.5) | correct. I rederived the operators L_±, both recurrences, the initial values and the energy identity; the numerical check for n = 30, 80 agrees to 1e-14 |
| Lemma 2.3 (correlation of isotropic functionals) | correct. Isotropy is used for one variable on each side, the norm of T for the other q − 2 variables. Largest quotient found numerically: 0.98 for q = 2 |
| Lemma 2.4 | correct; the three integrals recomputed |
| Lemmas 3.1–3.4, Proposition 3.5 | correct. Exponents recomputed: 4 − 3/100, 1.9, 2.9ϑ − 2.5, Q²β = ε^{1/5}; the four terms at the end of Proposition 3.5 |
| Proposition 4.1, Theorems 1.1 (a), 1.2 | correct |
| Lemma 5.1 | correct. (c) follows from scaling in finite dimension; the interchange of the limits is justified by Proposition 3.5 |
| Lemma 5.2 | correct. The measure on lines, the factor 1/(4π) and the split at \|η\| = 1/L were recomputed; the chord formula agrees with direct integration for squares |
| Theorems 1.1 (b), 1.4 | correct. The constant in (5.6) was confirmed by direct integration for squares and discs |
| Lemmas 6.1–6.3, (6.2)–(6.8) | correct; the formula with c_{n,k} agrees numerically to 1e-13 |
| Lemma 6.5, Theorem 1.3 | correct |

**Statements that had not been checked twice before.** For each of them the proof in the paper is complete and correct.

- *Proposition 5.3* (error O(R^{5/4} log R)): the boundary costs C R for each L, orders ≥ 3 cost C R min{R^{1/4}, (R/L)^{1/2}}, order two costs C R^{3/4}L^{1/4}. The sum over L is right.
- *Remark 5.4* (Var N(R) = o(R^{5/2})): each curve is counted for at most two L; Σ p_L² < ∞; dominated convergence applies after the substitution L = 2^{-j}√R.
- *Remark 5.5* (rates): correct. The error term can be improved, see Section 5.
- *(6.8)* (mean of N_ρ h_n): polarization of Lemma 6.3; the constants are uniform in n.
- *Lemma 6.4 (b)*, new version: the Taylor coefficients b_q/(2^q((q/2)!)²) are right (tested on the functional \|a_1\|⁴, which gives 3/8). The bound C exp((m+1)(Im T)²) for the truncated functions is exact Gaussian computation. The number δ in the two-constants argument does not depend on T_0, so the argument works at every real point.
- *Lemma 6.6* (lower bound c n²): Step 1 uses that ν_ρ is bounded, positive at 0 and tends to 0 at infinity; all three are proved. Step 2: the bound D⁻³ holds because q ≥ 6. Step 3: Θ(ϑ*) = b_q, and s is a submersion at ϑ′ because q/2 ≥ 2.
- *Proposition 7.1*: 2(2n+1)β_L = \|X\| s_L^{(n)}, hence β_L ≈ π n s_L and the variance 4π²ℓ²ν′²n³. Agrees with the simulation data in `code/sphere_level.out` at ℓ = 2 (0.0274 against 0.0271).

**Statements quoted without proof** (comments only, used in no proof). Sheet N088 contains the proposition b_ρ < 0 for ρ slightly larger than 2j_0. Sheets N091 and N096 contain the exponent 5/2 − c, with c not explicit. Both are quoted correctly.

## 4. Issues (all MINOR)

The exact replacements are in `code_audit1/fixes.diff`. Each old text occurs exactly once in `main.tex`. All replacements together compile without warnings.

- **M1. Section 1.6, credit.** The sentence says that in [MM25] the part of order 2 dominates and is given by the derivative in the direction of scaling. This is not so: there the leading part at generic levels has order 1 and is given by the derivative with respect to the level (Theorem 1.4 there). Also, that the fluctuations at all levels come from one random variable was shown before for the Euler characteristic by Cammarota and Marinucci (Ann. Probab. 46 (2018), 3188–3228). New text, and a new reference [CM18].
- **M2. Abstract.** The conjecture of [BMM22] has a constant that depends only on the area; here it depends on the shape. The introduction says so, the abstract does not. Added.
- **M3. Section 1.4.** Theorem 1.4 also answers parts of [BMM22, Question 2.23] for the random plane wave: exceptional levels exist, and all levels in {0} ∪ {ν′ = 0} are exceptional. Added.
- **M4. Section 1.4.** The introduction does not mention Proposition 7.1. It should also say that Proposition 5.3 bounds the variance at the exceptional levels. Added.
- **M5. List of new results.** Proposition 7.1 added.
- **M6. Section 1.6.** (i) That the plane wave in a disc of radius R is given by O(R) coefficients is already the basis of the lower bound in [BMM22] (Remark 2.16 there); credit added. (ii) "also follows from" [BMM20, Theorem 2.11] is replaced by "can also be derived from", because the hypothesis there concerns the field conditioned on a saddle point, and a short extra argument is needed.
- **M7. Proof of Lemma 6.5.** "There is a better rate" made precise: 1/log n, total variation distance, even n, [MW14, Proposition 3.4].
- **M8. Section 2.1.** The norm of C^i(B) is used but not defined. Definition added.
- **M9. References.** Theorem numbers for [Gas25]; pages 275–299 for [DST26].
- **M10. Section 7.3.** "3 ≤ K ≤ √n" is more than was computed; replaced by the values K = 3, 4, 6, 8, 12.

I compared the bibliographic data of all published references with the publishers' records; except for the missing pages in M9 they are right. The cited theorem and question numbers in [BMM20], [BMM22], [BMM25], [GMPPS25], [MRV23], [NP09], [NS09], [NS20] agree with the arXiv versions, and the quotation from [NS20] is literal. A search for newer results found nothing that contradicts the claims of novelty.

## 5. Optional improvement

`code_audit1/optional.diff`: in Remark 5.5 the error term O(R^{11/4} log R) can be replaced by O(R^{5/2}(log R)²). The reason is that the parts of different order are orthogonal, so the part of order ≥ 3 enters only through its square. The complete proof (five lines) is in the diff. It can be applied with or without `fixes.diff`; both together were compiled.

## 6. House style

Author line and pdfauthor are "Curated by Paata Ivanisvili". The disclosure sentence occurs exactly once, in the unnumbered Acknowledgments. There are no other names of products, companies or project members and no e-mail addresses in the paper or in `code/`. Numerical results are marked as evidence. The numbers in Section 7 agree with the files in `code/`.

## 7. Programs in `code_audit1/`

| File | Content |
|---|---|
| `two_point.py`, `.txt` | Lemma 2.2 for finite n by quadrature: (2.3), (2.4), (2.5), and the size of τ and κ² in (2.7) |
| `more_checks.py`, `.txt` | formula in Lemma 6.1; largest correlation in Lemma 2.3 for q = 2, 3, 4; E h_n²; chord formula in Lemma 5.2 |
| `energy_const.py`, `.txt` | constant in (5.6) for squares and discs |
| `order4_symmetric.py`, `.txt` | Section 7.3: the supremum over symmetric tensors, which are the ones that belong to the chaos of order 4, equals the number printed by `code/check_order4.py` in all cases tested (n ≤ 160, K ≤ 8) |
| `fixes.diff`, `optional.diff` | `patch -p1` inside the paper folder |
