Curated by Paata Ivanisvili

# Paper audit 1 (hostile): paper/busemann-k-intersection-full

Audited: `main.tex`, md5 62d63a03b7229bed42e7a0de28627910, 743 lines, 16 pages. Work 08:55–09:30 PT, 22 December 2026. The report of the other paper auditor was not opened.

## Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 1, MINOR 18

* Every theorem is correct as printed, and every proof is complete and correct. I derived all steps again, also those of part 2 of the target.
* MAJOR 1: Theorem 4 (stability) is called new without exception. For k = 1 it is known (Drouot 2015), and for n = 2 it follows from known results. No theorem or proof changes; the paper needs a few sentences and references.
* All fixes are in `code_audit1/fixes.diff`. It applies with `patch -p1`, compiles without warnings, and the paper keeps 16 pages.

## 1. Statements

"Checks before": the audit and the blind reconstruction of part 1 are finished. Of part 2 the hostile audit is finished (all claims valid, 09:20 PT). The blind reconstruction of part 2 is a first version: it announces proofs of all statements, but at 09:27 PT only the one of Theorem 4 was written out.

| Statement | Checks before | This audit |
|---|---|---|
| Theorem 1, inequality and constant (Lemmas 2.1, 2.2, 3.1, 3.2, Section 4.1) | two | correct |
| Theorem 1, equality cases, by Lemmas 4.1, 4.2, Section 4.3 | two for the statement; one for this proof | proof complete and correct |
| Corollaries 2, 3; Lemma 5.1; Remark 5.2 | two (Remark 5.2: one) | correct, with R2 and R3 (Section 3) |
| Term with c_1 in (3.2); Lemma 4.1; (4.3) | one | proof complete and correct |
| Theorem 4, Proposition 6.1 | one, and the first version of the blind proof | proof complete and correct; it uses Theorem 4(a) of the second companion paper, whose proof I also read: correct |
| Theorem 5, Lemma 7.1, reduction (7.2) | one | proof complete and correct |
| Theorem 6, Lemma 8.1, (8.1) | one | proof complete and correct |
| Corollary 7 | one | proof complete and correct |

## 2. Issues

The numbers are those of `code_audit1/make_fixes.py`, which contains for each issue the exact old text (it occurs once) and the new text. Line numbers refer to the audited file. The first version of this report (09:22 PT) had issues 1 (k = 1 only) and 2–17. After it was saved I read the hostile audit of part 2. From there come n = 2 in issue 1, the second half of issue 12, and issue 18; I checked them in the sources.

**1. MAJOR (line 116; Section 1.5, line 188). Theorem 4 is not new for k = 1 and n = 2.** The paper says that the results of Section 1.2 are new "beyond the cases that are quoted there and here"; these cases are not quoted.
* k = 1. A. Drouot, J. Funct. Anal. 268 (2015), 1241–1276, arXiv:1205.3251, Theorem 2 (opened), proves for the Radon transform on ℝ^d, for all f ∈ L^{(d+1)/d}, the endpoint inequality with the factor 1 − c·(distance to the extremizers)². A central projection with d = n−1 gives Theorem 4 for k = 1 and all star bodies. The second companion paper says so (Section 1.2, Remark 7.5), and so does Section 4 of the source of part 2.
* n = 2. By θ ↦ 2θ the inequality is Lieb's inequality on the circle. S. Chen, R. L. Frank and T. Weth (Indiana Univ. Math. J. 62 (2013), Theorem 1) have the quadratic remainder for the dual Sobolev inequality in all dimensions N ≥ 1, and E. A. Carlen (Ann. Fac. Sci. Toulouse Math. 26 (2017), Theorem 1.1) transfers it to the Hardy–Littlewood–Sobolev inequality. **Carlen states this for dimensions n ≥ 3 only**; his proof works on the line too. So the text must say "follows by the argument of Carlen", not "is Carlen's theorem". The same holds for the wording that the audit of part 2 proposes for the sheet.

The new text is in `fixes.diff`, with the entries [Car17], [CFW13], [Dro15] (data checked: Crossref).

**MINOR**

2. (lines 433, 445) Fix R2 of the audit of part 1. The proof of Lemma 5.1 needs that the identity in (c) holds as an identity of distributions on ℝⁿ, not only outside the origin. The argument in (a) gives this, because ∫r^{k−1}|Ψ̂(rξ)|dr ≤ C|ξ|^{−k} is locally integrable; the text did not say it.
3. (line 449) Fix R3. 𝒮_k is defined for smooth functions; it *extends* to a contraction on the even functions in L^{n/(n−k)}, and then the relation between the mean values holds for almost every H.
4. (line 177) Section 1.4: "its derivative at G is this linear functional". J has no derivative at G: J[(1+ε)G] = +∞ for all ε > 0. What is proved and used is a supporting functional (R1 of the audit of part 1).
5. (line 57) Busemann's inequality: "equality if and only if K is a centred ellipsoid" needs n ≥ 3. For n = 2, k = 1 = n/2 there is equality for every K.
6. (line 72) Yaskin's Question 1 has no absolute values in the integrals. The paper should say that it added them.
7. (line 91) The answer to the question of Koldobsky, Paouris and Zymonopoulou, which is asked for all 1 ≤ k ≤ n−1, should be stated: yes for k ≤ n/2, no for k > n/2.
8. (line 188) Known cases: for even n/k no sign of the Fourier transform is needed.
9. (line 190) Theorem 1 excludes k_i = n/2, so Parseval's formula is needed there; the statement on iterates needs "if all iterates exist".
10. (line 724) [LMZ26] is called "unrefereed", but it is accepted by Math. Ann. (publication list on the home page of an author).
11. (line 648) Credit for (8.1). The inequality is not only known for convex bodies: Haddad and Ludwig [HL25, Lemma 10] prove |S_αf| ≤ |S_αf*| for all nonnegative f ∈ L^{2n/(n+α)}, so for all measurable sets. New are only the equality cases for measurable sets, because their lemma has them only for strictly decreasing f*.
12. (lines 124, 134) Credits for Theorem 5. (a) [APPS24] has no statement on equality cases; this shows what Theorem 5 adds for p < 1. (b) For −1 < p < 0 and symmetric bodies Theorem 5 is Corollary 3(a). (c) For n = 2 and symmetric bodies it is the Hardy–Littlewood–Sobolev inequality on the circle: Lieb for p < 0, the logarithmic form for p = 0 (Carlen–Loss 1992, Beckner 1993), and the reversed inequality of Dou and Zhu (Int. Math. Res. Not. 2015, Theorem 1.2, opened: spheres of dimension n ≥ 1, with equality cases) for p > 0. (d) For −1 < p < 1 the bodies are those of Yaskin and Yaskina (2006).
13. (line 625) Equality in Theorem 5: Step 3 of Lemma 4.2 uses the formula for all θ and the integrability of g. Both are immediate (g and λ are continuous, ∫|g| = |S|^{−1}∫λⁿ = 1) and should be said.
14. (line 39) Abstract: for k < 1 the operators R_k are fractional integrals.
15. (line 193) Section 1.6 (2): k is an integer.
16. (Section 6) The sets V_i and the functional V_k(K) have the same letter. The sets become U_i.
17. (line 1) First line `% Curated by Paata Ivanisvili`, as in the latest papers of the project (comment only).
18. (line 170) Corollary 7: for 0 < k < 1 and integers (d+1)/k the best constant, without the extremizers, follows from [APPS24, Theorem 2.3] by the central projection of Section 8.2, because the kernel |s−t|^{−k} is positive (so |R_kg| ≤ R_k|g|) and the theorem holds for all bounded densities, in particular for all star-shaped sets of finite volume.
19. (line 188) The sentence on novelty must except known cases also for the best constant and the equality cases in Theorem 1 (even F: n = 2 Lieb; k = 1 Christ).

## 3. The fixes R1–R3 of the audit of part 1

R2 and R3 were missing (the proof of Lemma 5.1 differs from the source, but needs the same clause), and so was R1 in Section 1.4. All three are in `fixes.diff` (issues 2, 3, 4). R4 and R5 concern the sheet; the content of R4 is already in Section 1.5 of the paper.

## 4. Places that use part 2 (`constructor_A2.md`)

| Place | Lines | What |
|---|---|---|
| Abstract | 39 | the sentence "For k < n/2 the deficit bounds …" and the last sentence |
| Keywords | 36 | stability, polar centroid body, Radon transform |
| Section 1.2 | 102–116 | from "The inequality for k < n/2 is stable" to the end: V_k, d(K), Theorem 4 |
| Section 1.3 | 118–171 | all: Theorems 5, 6, Corollary 7 |
| Section 1.4 | 183 | last paragraph (equality without Lieb's theorem; Theorem 4) |
| Section 1.5 | 188, 190 | "and so are the results of Sections 1.2 and 1.3"; "together with Theorem 5 it contains Theorem 1 of [Ivk2]"; "that we use for Theorem 4" |
| Section 1.6 | 192–193 | items (1) and (3) |
| Section 3 | 273–350 | only: the range −2 < k ≤ 0, Step 2 and the last term (constant c_1) of (3.2) |
| Section 4 | 354–375 | only: the last term in Lemma 4.1 and (4.3) |
| Sections 4.2, 4.3 | 384–420 | Lemma 4.2 and the "only if" part of the equality cases |
| Sections 6, 7, 8 | 466–684 | all |

The inequality in Theorem 1, the "if" part of its equality cases, the inequalities in Corollaries 2 and 3, Lemma 5.1 and Remark 5.2 do not use part 2. If Lemma 4.2 had to be withdrawn, the equality cases would follow from Lieb's theorem as in Section 4.5 of part 1. I see no reason for this.

## 5. The proofs: what was derived again

* **Lemma 2.1.** ∫e^{−πλN²} = λ^{−n/2} by (2.2). (b): g(√s·) is the transform of s^{−n/2}f(·/√s); s^{−n/2}(1+1/s)^{−n/2} = (1+s)^{−n/2}. (c): the powers of P cancel, Q^{−n/2} remains.
* **Lemma 2.2.** 2(k−1)−(n−1) = 2k−n−1 < −1. Both uses of Fubini's theorem are justified; the identity holds for distributions on ℝⁿ.
* **Lemma 3.1.** r = e^v, s = e^{−2t}: the factor is 2e^{−2κt+nt/2} = 2e^{−2βt}, β = (n−2k)/4, and the kernel has the transform 4β/(4β²+4π²τ²) > 0. In 𝓑(G,h) the powers give x^{n/2−κ−1} = x^{k/2−1}. The three terms add up to ∫₀^∞x^{κ−1}G^x dx = c_κ^{−1}r^{−(n−k)}. (3.5): Q−2 ∈ [1,2], so |t−t₀|^{Q−2} ≥ min{1,|t−t₀|²}; |h| ≤ 2 gives |h|⁴ ≤ 2|h|^{x+1}. J[G] is finite exactly for k > −2.
* **Section 4.1.** (4.4) and the constant: A[G]/m_k = π^{n/2−k}Γ(k/2)/Γ((n−k)/2), and the powers of |S| are 2k/n−1+(n−k)/n = k/n.
* **Lemma 4.2.** Step 1: ζ is constant and P continuous after a change on a null set; the case P = ∞ is excluded by |g(0)| = 1. Step 2 uses g₁ > 0 and ∫g₁ = 1. Step 3: a homogeneous function of degree 2 that is the second Taylor polynomial is a quadratic form.
* **Corollary 3(b).** A distribution at the origin has degree at most −n; exponents n/k = n/(n−k′).
* **Section 6.** Step 0: (g−G)² = g²−G²−2(g−G)G. Step 1: 1−|cos| ≥ ½sin²; the measure is at most 4; 2√2·n·s₀ = ½; ⅞+⅞ > 3/2; Cramer's rule; R₁ depends only on n; the change of variables. Step 3: |Θ| ≤ C|x|^{−n} and |Θ| ≥ cτ^{n−1}|x|^{−(n−1)}. Step 4: ∫f = 2^{n/2}∫f² and the same for |g|, so Lemma 4.2 applies. In the proof of Theorem 4: η exists because the quotient is at most 1 (Theorem 1), and d(K) ≤ 1.
* **Section 7.** (7.2): signs of 1+n/p for p > 0 and for −1 < p < 0; strict convexity for p = 0. (7.6): −½log(ε²+4π²s²)+C, dominated by |log 2π|s||+log(1+2π|s|)+C. (7.7): λ^{−k} = λ^p; for p = 0 the term −log λ (Frullani).
* **Section 8.** Exponents n/α = n/(n−p); the rearrangement of ‖·‖^{−(n−α)}; Burchard's theorem for the radii r_E, r_E, γ < 2r_E, that is, volume < 2ⁿ|E|; both sides of (b) scale with |det T|^{−2+p/n}. Corollary 7: dx′ = |x₁|^d dy gives |x₁|^{k−1}; ∫|F|^P = 2‖g‖_P^P; k < (d+1)/2 ≤ d.
* **Section 1.** The constant κ_n^{2k−n}κ_{n−k}^nκ_k^{−n}; the consequence of Theorem 4 for k > n/2; the Euler–Lagrange equation in 1.6; the comparison with the two companion papers (Theorem 2 of the second one follows because ∫_K|Ax|^{n−2k} ≥ ∫_{B_K}|x|^{n−2k} for det A = 1).

## 6. Numerical tests (evidence only; own programs, one process)

* `tangent_check.py`: (3.2) for 3350 random complex functions on a ray, nine pairs (n,k) with −1.3 ≤ k ≤ 3.3: it holds in all cases; J[G] = π^κΓ(k/2+1)/(|S|Γ(n/2+1)) to about seven digits, also for k ≤ 0.
* `theorems_check.py`, n = 2: Theorem 1 for complex F without symmetry (1500 samples for each of four k; largest quotient 0.9999989, ellipses 1.000000000000). Theorem 5 for bodies that are not symmetric, p = −0.95, −0.7, −0.3, 0, 0.4, 1, 1.6, 1.95 (1500 samples each): largest quotient 0.9999996, centred ellipses 1.000000000000, a disc that is not centred 0.78–0.92. Theorem 6(a): square/disc 0.9975–0.9883 for p = 0.15–1, and the same value for a rectangle 3 × 1/3. Corollary 7: the constant for six pairs (d,k), computed from the Bessel formula for the transform of the extremal function: quotient 1 to ten digits.

## 7. Citations and literature

* **Opened at the statements used:** Koldobsky–Paouris–Zymonopoulou (Section 6, Question 3; quoted correctly), Yaskin 2024 (Question 1, Theorems 2, 5), the survey (Section 4, (5), (6)), Gressman–Stein (Theorems 1, 2), Adamczak et al. (Theorems 2.1–2.3), Langharst–Manui–Zvavitch v3 (Definition 2, Theorems 14, 15, G, the two questions), Haddad–Ludwig (Theorem 1, Lemma 10, Section 6), Rubin (Theorem 6.1 and the remark on R_0^α), Christ, Drouot, Milman–Shabelman–Yehudayoff (Theorem 1.1), Saroglou–Wannerer, Lutwak–Zhang (Theorem B, in a full-text copy), both companion papers; for the new credits Carlen 2017, Chen–Frank–Weth, Dou–Zhu. The paper reports its sources correctly except for issues 1, 6, 8, 10, 11, 12.
* **Not opened:** Babenko, Beckner 1975 and 1993, Carlen–Loss 1992 (that the logarithmic inequality on the sphere is due to the last two is taken from Frank and Lieb, arXiv:1010.5821, Section 2; therefore the new text claims no equality cases for p = 0), Yaskin–Yaskina (seen in Yaskin 2024), Lieb 1983 and 1990, Burchard, Busemann, Petty, Oberlin–Stein, the books of Gardner and Koldobsky. The theorem numbers in the two books agree with the citations in the survey and in Yaskin's paper.
* All 21 DOIs of the audited bibliography and the 7 new ones agree with Crossref.
* **Novelty.** The priority check of today (Section 1) and my own searches (arXiv, web) give no earlier proof of Theorem 1, nor of Theorem 4 (n ≥ 3, k ≠ 1), of Theorem 5 in its new range and of its equality cases for p < 1, of Theorem 6 and of Corollary 7 beyond the cases that the paper names after the fixes. Works on the λ-cosine transform and on intertwining operators of SL(n,ℝ) treat boundedness and smoothing, without best constants. No search result came from a copy of this repository.

## 8. House style

Author line and pdfauthor: exact. Disclosure sentence: exactly once, exact, in an unnumbered Acknowledgments subsection. No other product or company name, no e-mail address, no internal jargon. The companion papers are cited under the project's author line. The source compiles without warnings.

## 9. Optional

* `code_audit1/optional_complex.diff` (applies after `fixes.diff`; needs a second check). Ellmeyer and Hofstätter, Adv. Math. 431 (2023), 109247, bound the volume quotient of their complex L_p-intersection bodies by that of the real ones for −1 ≤ p < 1, p ≠ 0, and take the real inequality from [APPS24]. Theorem 5 in ℝ^{2n} gives the complex inequality for all −1 < p < 1, p ≠ 0. *Proof.* Let N = 2n and ρ_{I_pK} = (∫_K|x·θ|^p dx)^{−1/p}. Then |Γ_pK| = |K|^{N/p}|I_pK|, and Theorem 5 says |I_pK||K|^{1+N/p} ≤ |I_pB||B|^{1+N/p}. With their inequality |I_{C,p}K|/|I_{C,p}B| ≤ |I_pK|/|I_pB| ≤ (|B|/|K|)^{1+N/p}, with equality for centred Hermitian ellipsoids by linear invariance. ∎
* The `AUDIT.md` of the target quotes a sentence from the journal version of [APPS24], p. 9, in which the authors hope for a solution for non-integer n/|p|. It would be a good motivation for Theorem 5. I could not open the journal version, so it is not in the diffs.
* Both companion papers still call the case k ∤ n open (the `AUDIT.md` of the target lists the lines). If the three papers are distributed together, one sentence in each of them should point to this paper.

## Files

| File | md5 |
|---|---|
| `code_audit1/fixes.diff` | be458750753889a18d17208066035001 |
| `code_audit1/make_fixes.py` | e64e596a20ad881805743dd68d16ee8c |
| `code_audit1/optional_complex.diff` | a238cad90d119e481310aa740295b325 |
| `code_audit1/tangent_check.py`, `theorems_check.py` with outputs `.txt` | — |
