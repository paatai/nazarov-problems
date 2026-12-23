Curated by Paata Ivanisvili

# Paper audit 1: `paper/busemann-k-intersection-local`, draft 1

*Volume inequalities for k-intersection bodies near the middle dimension and near ellipsoids* (N118), `main.tex` md5 a7473b997ab2f9a40f497d79e80703d6, 12 pages. Audit of 22 December 2026, 06:09–06:30 PT (first version about 06:25). `main.tex` did not change during the audit. The other auditor's files were not opened.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 3, MINOR 17. All theorems are correct as printed and all proofs are complete. The three MAJOR issues are about the abstract and about credit; no proof changes. All replacements are in `code_audit1/fixes.diff` (tested: `patch -p1`, both values of the switch for part 3 compile without warnings, 12 and 9 pages).

Optional, after `fixes.diff`: `code_audit1/optional_theorem5.diff` (13 and 9 pages, no warnings) gives Theorem 5 with a quadratic remainder and a proof that does not use the unrefereed preprint; see Section 5.

## 2. Statements that the checks of the target do not cover twice

I checked these line by line.

| Statement in the paper | Result |
|---|---|
| Theorem 6(b), Theorem 7.3(b) (Theorem H, "ellipsoids attract"): one audit, no blind reconstruction | **proof complete and correct** (details in 3.7) |
| Remark 7.5 (Radon transform): one audit | formulas correct; the first sentence must be changed (m15) |
| Theorem 5, Lemmas 7.1, 7.2 (Theorem E) | **proof complete and correct**; in the meantime also checked twice in the target folder |
| Theorem 6(a), 7.3(a) (Proposition G) | **proof complete and correct**; also checked twice |

So Theorem H now has two independent checks (audit A3 of the target and this one).

## 3. What was checked

I re-derived every displayed formula.

1. **Section 2.** Multipliers (2.1); weak-type interpolation and the norm identity in L^{q,∞}; μ = 2(k−s) gives 2N/(2N−μ) = n/(n−k), the eigenvalues are Γ(l+μ/2)/Γ(l+N−μ/2) up to a constant; y²(x−s)(x+1−s)−x²(y−1+s)(y+s) = (x+y)(1−2s)(xy−k(n−k)/n) with y−x = n(1−2s); the equality case by duality. (2.3), (2.4), f_{MK} = (f_K)^{M^{−1}}.
2. **Theorem 2, Corollary 2.** Correct. [KPZ11, Theorem 1.3] is stated for star-shaped bodies, all k, with equality only for ellipsoids; so it can be used as in the text.
3. **Theorem 1.** Lemma 4.1 (Plancherel for one shift; the integral converges exactly for 0 < β < 2), Lemma 4.2 (layer cake for (a−b)², Riesz), the exponents (n+β)/n, 2k/n, β/n, linear invariance (2n−2k−n−β = 0), Burchard's theorem on an open set of levels, the sign argument, inversion. Correct.
4. **Theorem 3.** ∫_M F∗F = n|M|/(n−m), n−m = 2k; the two uses of [Ivk, Lemma 2.4]; the transform of F∗F. Correct. The remark that the case n = 2k+1 follows from [Ivk, Theorem 2] is correct (take K_1 = K_2 = K, K_3 = I(I_kK)).
5. **Theorem 6.1.** Kernels in (6.1) have degree −n; derivative −(n−k)θᵀXθ; (q−1)m_1² = p−1 and (q−1)m_2² = (1−4ε)(p−1); (1+ε)²(1−4ε) ≤ 1−2ε; all error exponents 2, q/2, 2/p, q/p are > 1; ‖φ‖_p² ≤ 2(a+b). Correct, also for signed f.
6. **Theorem 4.** Both comparisons of dist(f_K) and d(K); optimality of the exponent 2 (K_ε is smooth, so I_kK_ε exists); (b) with the constant 4n²/(n+2). Correct.
7. **Theorem 7.3(b).** Step 1: pointwise bounds with |u|^{1+s}+|u|^{q−1}, (1+s)p ≤ q, 1+s ≤ q−1. Step 2: induction with the monotonicity of R and Theorem 6.1. Step 3: ∫g_jχ_j = R(g_j)/R(T(g_j)), uniform convexity. Step 4: T²(f^A) is a positive multiple of T²(f)^A; |a_j||det A_j|^{−1/p} = 1/‖1+h_j‖_p is bounded below; μ_j = 1+O(‖h_j‖^{1+s})+o(1). Step 5: M is compact, 1−M is injective on Y because (q−1)|m_1| = 1 and |m_j| < |m_1|; Fredholm. The constants are chosen in the right order (δ_1 after all C, then δ_0). The passage to bodies uses only T(f_K) = c·f_{I_kK}, c > 0.
8. **Theorem 5.** Lemma 7.1: |χ_z|^{n/(n−x)} = |χ|^{n/(n−k)}, Φ analytic because ρ is smooth and χ is bounded, Cauchy's estimate. Lemma 7.2: both intermediate inequalities, convergence of the radii of {H_i > s}*, Christ's theorem (statement checked in arXiv:1506.00157v1: all dimensions, measurable sets, τ-admissible triples, one ellipsoid centred at 0). Proof by contradiction. Correct.
9. **Numerics** (`check_paper.py`, own code; zonal functions, 160 even harmonics): 150 bodies for each of (3,1), (5,2), (7,3), (4,1.5), (6,2.3). No violation of Theorems 1, 2, 4(b), 6(a). Iteration from f = 1+narrow spike, also with sign changes, for (5,2), (7,2), (8,3): 1−R → 0; for (5,2) the rate agrees with the factor ((2+k)/(2+n−k))² = 0.64 of Remark 7.4.

## 4. Issues

### MAJOR

* **M1 (abstract claims more than Theorem 5).** "the inequality holds for all star bodies if n/k is close to an even integer". This includes the even integer 2, that is k close to n/2, where the inequality is not proved for all star bodies and where the open integer cases n = 2k+1 lie for large n. Theorem 5 needs m ≥ 4, and the neighbourhood depends on n and m.
* **M2 (Theorem 4 is known for k = 1).** By the correspondence of Remark 7.5, R(f) for k = 1 is the quotient in the endpoint inequality for the Radon transform on R^{n−1}, and multiples of f_E correspond to its extremizers. For this inequality A. Drouot, *Quantitative form of certain k-plane transform inequalities*, J. Funct. Anal. 268 (2015), 1241–1276, Theorem 2, proves ‖Rf‖_q/‖f‖_p ≤ A(1−c(d(f,𝓔)/‖f‖_p)²) for **all** f ∈ L^p. So for k = 1 Theorem 4(a) and Theorem 6.1(a) are known, even without the smallness assumption. The sentence "Theorems 1, 3 and 4 … are new" is wrong for k = 1, and the credit is missing. The fix also restricts the sentence to n ≥ 3, because for n = 2 everything is contained in Lieb's inequality on the circle and its stability.
* **M3 (credit for Theorems 5 and 6(a); an unrefereed source).** (i) The plan of the proof of Theorem 5 (even exponent by rearrangement, stability there, local analysis uniform in the exponent) is that of M. Christ, *On an extremization problem concerning Fourier coefficients*, arXiv:1506.00153, Theorem 2.6. (ii) Theorem 6(a) is an instance of the class reduction of Schneider and Lutwak. For polar centroid bodies of star bodies the same inequality, with the same proof (self-adjointness and Hölder's inequality), is Proposition 2.7 of Lutwak and Zhang [LZ97], a paper that is already in the list; for projection bodies see Ortega-Moreno and Schuster, Adv. Math. 392 (2021), 108017, Proposition 1.1. The audit of the target asked for the credits (i) and (ii); the draft does not have them. (iii) Theorem 5 depends on an unrefereed preprint (Christ, arXiv:1506.00157). This is said only in the list of references; it belongs in the introduction.

### MINOR

* m1. Section 1.1: "For a real number 0<k<n the Fourier transform of ‖x‖_K^{−n+k} is a function" is false for k > n/2 if ρ_K is only continuous (the multipliers grow like j^{k−n/2}). All results are for k < n/2; restrict to 0 < k < n/2, here and in "every real k".
* m2. Abstract: "has the k-dimensional volume of the section of K by H^⊥" (the section has dimension n−k); "asked … for k<n/2" (they asked for all k); "has volume at most that of I_kB_K" can be misread; the last sentence needs "if all iterates exist".
* m3. Section 1.2: the union of a ball and a (truncated) cone has a discontinuous radial function, so it is not a star body in the sense of the paper. Take a long thin ellipsoid.
* m4. Theorem 4(a): "with equality" refers to the inequality with exp(−c·d(K)²). What is proved, and meant, is V_k(K) = V_k(B_K) only for ellipsoids.
* m5. Section 1.3: "If n/k is an integer" should be "If n/k ≥ 3 is an integer".
* m6. The question for real k is Yaskin's Question 1; say so where V_k is introduced.
* m7. Section 1.3: "If all bodies were attracted by the ellipsoids, the conjecture would follow from Theorem 6(a)". The iterates I_k^jK need not exist. The correct statement is about T^j(f_K) and Theorem 7.3(a).
* m8. Section 1.4: no reference for Bianchi and Egnell; ρ_K^{n−k} is a *multiple* of 1+φ; "the second set" is unclear.
* m9. Section 4, equality: "u takes both signs on sets of positive measure near εx_+ and εx_−" should say u > 0 near εx_+ and u < 0 near εx_−.
* m10. Proof of Theorem 6.1: "The constants … depend continuously on k" is not a reason. Say what is used: p, q in compact subsets of (1,2), (2,∞), ϑ away from 1, smooth kernels.
* m11. Lemma 7.1: "This function has the same modulus" seems to refer to T_zg; the closed r-neighbourhood is needed.
* m12. Lemma 7.2: no reference for the Brascamp–Lieb–Luttinger inequality.
* m13. Theorem 7.3, Step 1: T(1+u) := |1+u|^{q−2}(1+u) conflicts with the operator T, for which T(1+h) = |1+Λh|^{q−2}(1+Λh). Use another letter.
* m14. Remark 7.4: for k = 1 the numbers are in S. Spektor, arXiv:2607.09412, Theorem 1.2.
* m15. Remark 7.5: "the conjecture is a sharp endpoint estimate". The estimate is R(f) ≤ 1 for all f; it implies the conjecture, which is only about bodies K for which I_kK exists.
* m16. The references FZ22, FNRZ11, FLZ26 are not in alphabetical order.
* m17. Proof of Lemma 2.1: "the kernel … is mapped to the exponent" should be "corresponds to the exponent".

## 5. Optional: `optional_theorem5.diff`

The proof of Lemma 7.2 is correct, but it needs Christ's theorem from an unrefereed preprint and two intermediate rearrangement gaps. The diff replaces the statement of Theorem 5 and Section 7.1 after Lemma 7.1:

* **Theorem 5 becomes** V_k(K)/V_k(B_K) ≤ exp(−c·d(K)²) for all star bodies K and all real k with |k−n/m| ≤ ε, with c > 0, and equality of the volumes only for ellipsoids. Proof: for d(K) ≤ δ use Theorem 6.1, uniformly in k; for d(K) ≥ δ use N_{k_0}(K) ≤ 1−2ζ (Lemma 7.2) and Lemma 7.1. No argument by contradiction is needed.
* **Lemma 7.2 gets an elementary proof.** With H = F∗…∗F (m−2 factors), homogeneous of degree −2k_0, and L = {H > 1}, one Riesz inequality for the sets K, tK, rL is enough. Near equality and star-shapedness give tightness after a linear map; compactness of T_k: L² → L^q and Burchard's theorem finish the proof.

*Checks.* Both arguments are in the blind reconstruction A3 of the target (Sections 3, 4 and 6; the remainder also in audit A3, 4.1). I checked them line by line while I rewrote them for the paper: the degree −n+(m−2)k = −2k of H, the bound ℓ ≤ ℓ_1, the Lipschitz bound for D_i, 2n²τ = 1/2 for τ = 1/(4n²), |S|+|S+λ| ≥ 7/4 > 3/2, Cramer's rule, m_j²/γ_{2j} ~ j^{−1+2k/n} → 0, and the equality case for the bounded limit function. Numerically (`check_optional.py`, m = 6, n = 2, 3, 5, 8, 300 bodies each) both inequalities of the new (7.2) hold. So the statement and the proof have two independent checks. The new wording should be read once by the other auditor.

## 6. Sources opened

KPZ11 (Theorem 1.3, Question 3), Yas24 (Question 1, Theorems 3, 5), APPS24 (Theorem 2.2: all p ≥ 0, bounded densities), Christ arXiv:1506.00157 (Theorem 1.1), 1506.00153 (Theorem 2.6), 1406.1210, 1106.0719, Drouot arXiv:1205.3251 (Theorems 1, 2, 4), FNRZ11, MSY25, FLZ26 and Lan26 (Proposition 5: the L² identity, as cited), LZ97 (Theorem B: star bodies, 1 ≤ p ≤ ∞, with equality cases; Proposition 2.7), OS21, Spektor. Christ's higher-dimensional paper on near equality is not published as far as Crossref shows (the paper in Acta Math. Sinica 2019 is about dimension one). Bibliographic data of all references with a DOI agree with Crossref.

## 7. House style

Author line, pdfauthor and the acknowledgment sentence are exact; no other names of tools or companies, no e-mail addresses. No warnings, no overfull lines.

After the fixes, `STATUS.md` should record the second check of Theorem 6(b) and the new references (Bianchi–Egnell, Christ 1506.00153, Drouot, Ortega-Moreno–Schuster, Spektor).
