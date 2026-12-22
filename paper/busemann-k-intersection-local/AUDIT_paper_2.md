Curated by Paata Ivanisvili

# Paper audit 2 of `paper/busemann-k-intersection-local` (N118)

22 December 2026, 06:10–06:28 PT. Audited: `main.tex`, md5 a7473b997ab2f9a40f497d79e80703d6 (draft 1, 12 pages); the file did not change during the audit. `AUDIT_paper_1.md` and `code_audit1/` were not opened. Read for context: `STATUS.md`, `AUDIT.md` of the target, the reports on part 3, sheet N118, the companion paper.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 1, MINOR 18. All theorems, corollaries, lemmas and remarks are correct, and all proofs are complete. The MAJOR issue is a false priority claim in the introduction; no theorem is concerned. All fixes are in `code_audit2/fixes.diff` (37 replacements, tested: `patch -p1`, 12 pages, no warnings).

## 2. Statements that were checked less than twice when the draft was written

I checked these line by line.

| Statement | Result |
|---|---|
| Lemma 7.1 (Lipschitz in k) | proof complete and correct |
| Lemma 7.2 (stability at k = n/m) | proof complete and correct, given Theorem 1.1 of Christ, arXiv:1506.00157; I read this theorem in the source, and the hypotheses fit (every dimension, measurable sets, triples that are strictly admissible with a fixed margin) |
| Theorem 5 | proof complete and correct |
| Theorem 6(a), Theorem 7.3(a) | proof complete and correct |
| **Theorem 6(b), Theorem 7.3(b)** (ellipsoids attract) | **proof complete and correct**, all five steps |
| Remarks 7.4, 7.5 | correct |

Theorem 5 and Theorem 6(a) now also have the hostile audit A3 and the blind reconstruction A3 (both positive). Theorem 6(b) has the hostile audit A3 and this check.

Details for Theorem 7.3(b). Step 1: with s = min{1,q−2}, (1+s)p ≤ q and 1+s ≤ q−1, so both terms of the remainder are O(‖h‖_p^{1+s}). Step 2: the induction uses R(T^{j+1}(f)) ≥ R(f) and Theorem 6.1 for T^{j+1}(f), which is allowed because C₂δ₁ ≤ δ. Step 3: ∫g_jΛT(g_j) = ‖Λg_j‖_q^q and ‖ΛT(g_j)‖_q = R_{j+1}‖Λg_j‖_q^{q−1}, so θ_j = R_j/R_{j+1}. Step 4: T²(f^A) is a positive multiple of T²(f)^A, because the inverse transpose is applied twice; the factor |a_j||det A_j|^{−1/p} = 1/‖1+h_j‖_p stays away from 0. Step 5: (q−1)|m₁| = 1, |m_j| < |m₁| for j ≥ 2, Fredholm alternative on Y.

## 3. The other statements

* **Lemma 2.1.** Multipliers, the exponents of the inequality on the sphere (N/p = n−k−1+k/n, N/q = k−k/n), the identity for y²(x−s)(x+1−s)−x²(y−1+s)(y+s), the equality case: recomputed, correct, also for n = 2.
* **Section 2.2, Theorem 2, Corollary 2.** Correct. The lower bound in Corollary 2 is Theorem 1.3 of Koldobsky, Paouris and Zymonopoulou for star bodies, with the equality cases (read in the source; convexity is assumed there only for the upper bound). It also follows in one line from ‖T_kf‖_q ≥ ∫T_kf dσ = λ_k∫f dσ and Hölder's inequality ∫ρⁿ ≤ (∫ρ^{n−k})^{2/(k+2)}(∫ρ^{n+2})^{k/(k+2)} in isotropic position, for all k < n/2.
* **Theorem 1.** Lemma 4.1, Lemma 4.2, the constants, the linear invariance (exponent 2n−2k−n−β = 0), the equality case with signs: correct. Smoothness is not used.
* **Theorem 3.** Lemma 5.1; the Fourier transform of F^ε*F^ε by the splitting F₁+F₂; the use of Lemma 2.4(b) of the companion with m = n−2k: correct.
* **Theorem 6.1 (and Lemmas 6.2, 6.3).** (q−1)m₁² = p−1; the two elementary inequalities; the components of φ₁ in H₀ and H₂; all exponents in the error terms are > 1; ‖f^A‖_p and the normal form; uniformity for k in compact sets: correct.
* **Theorem 4.** |x−y|^p ≤ |x^p−y^p|, the inverse estimate, optimality of the exponent, part (b) with the constant 4n²/(n+2): correct.
* **Numerical check** (`code_audit2/check_theorems.py`, own program, bodies of revolution with spikes, (n,k) = (5,2), (7,3), (8,3), (7,2), (3,1), (4,0.7), 1500 bodies each): no violation of Theorems 1–4, 6(a), of m_j² < γ_{2j}, or of the conjecture. No proof depends on it.

## 4. Issues

**MAJOR 1 (Section 1.3 after Theorem 5, and Section 1.4).** "For n ≥ 3 these seem to be the first real k with n/k ∉ ℤ for which the inequality is known for all star bodies." This is false. If n is a power of 2, the inequality is known for all real 0 < k < 1 by Remark 7.3 of the companion paper. New text: exception for these n and k; the same exception in the list of new results.

**MINOR**
1. Section 1.1: for n/2 < k < n and continuous ρ_K the Fourier transform of ‖·‖_K^{−n+k} need not be a function. Read 0 < k < n/2; only this range is used.
2. Section 1.1, credit: the question for all star bodies and real k is Question 1 of Yaskin; the negative answer for k > n/2 follows from his Theorem 5.
3. Abstract: "the intersection body of I_kK has volume at most that of I_kB_K" can be read as |I(I_kK)| ≤ |I_kB_K|.
4. Abstract: "close to an even integer" includes 2, which Theorem 5 does not cover; "small volume" must be relative to |K|.
5. "β < n" follows from β < 2 ≤ n (two places); "n even, k = n/2−1" needs n ≥ 4.
6. After Corollary 1: V_k(K) ≤ V_k(B_K) alone implies the inequality (1.4), not the equality cases.
7. The example for d(K): a cone is unbounded, and a truncated cone does not give a continuous radial function.
8. Theorem 4(a): "with equality if and only if" stands after the inequality with exp(−c d(K)²); it is meant for V_k(K) ≤ V_k(B_K).
9. Section 1.3: for integers n/k the condition on the sign is needed only for odd n/k; for k < 1 the result is Theorem 2.3 of Adamczak, Paouris, Pivovarov and Simanjuntak.
10. Theorem 5, credit: the scheme is that of Christ, arXiv:1506.00153, Theorem 2.6 (norms of the Fourier transform of indicator functions for exponents near even integers). Say also that the theorem on near equality that is used in Lemma 7.2 is an unrefereed preprint.
11. Theorem 6(a), credit: this is the class reduction of Schneider and Lutwak (there for projection bodies). "If all bodies were attracted …": the iterates need not exist as bodies; the statement has to be about functions (Theorem 7.3).
12. Section 1.4: no reference for Bianchi and Egnell; the sentence on Theorem 3 ("the choice of … as the second set") is not clear.
13. Section 1.4, novelty: Theorem 1 follows from known inequalities for n = 2 and for n = 3, k ∈ {1, 3/4, 3/5}; the audit record of the result (`AUDIT.md` of the target) claims Theorem 3 as new only for k ≥ 2.
14. Proof of Lemma 2.1: "the kernel … is mapped to the exponent".
15. Proof of Lemma 7.2: no reference for the Brascamp–Lieb–Luttinger inequality.
16. Theorem 7.3: the hypotheses are missing in the statement; δ₀ depends only on n and k.
17. Proof of Theorem 7.3(b): T(1+u) for numbers u is a second meaning of T; (7.3) holds for small ‖h‖_p; in Step 5 the regularity argument is not needed, and H^s uses the letter s again.
18. Bibliography: alphabetical order (Fan before Figalli); the switch `\ifpartthree` and its comment are not needed any more.

## 5. Sources opened

arXiv versions of Koldobsky–Paouris–Zymonopoulou (Theorem 1.3 with proof, Question 3), Yaskin (Question 1, Theorem 5), Adamczak et al. (Theorems 2.2, 2.3), Christ 1506.00157 (Theorem 1.1) and 1506.00153v2 (Theorem 2.6), Fan–Li–Zhang and Langharst (the L² identity), Haddad–Ludwig (Theorems 11–13), Fish et al. and Milman–Shabelman–Yehudayoff (main theorems), Christ 1106.0719, Ortega-Moreno–Schuster (Proposition 1.1). All bibliographic data agree with Crossref or arXiv. All numbers of statements of the companion paper are right.

## 6. Optional: `code_audit2/optional_theorem5.diff` (apply after `fixes.diff`; 13 pages, no warnings)

It replaces the proof of Lemma 7.2 by a self-contained one and gives Theorem 5 with the remainder that is on the sheet, V_k(K) ≤ e^{−c d(K)²}V_k(B_K).
* Then Theorem 5 no longer depends on an unrefereed preprint; Christ's theorem is only mentioned.
* Steps 1–3 follow the blind reconstruction A3, Sections 3 and 4, and I checked them line by line. Step 4 (the limit set, by the bathtub principle and Burchard's theorem) is mine. The remainder is in the hostile audit A3, Section 4.1, and in the blind reconstruction A3, Section 6.
* I recommend it. Step 4 needs a second reader (five lines).

## 7. For the sheet N118, item (9)

The sentence "For n ≥ 3 these are, as far as we know, the first real k with n/k ∉ ℤ for which the inequality is known for all star bodies; for n = 2 it is Lieb's inequality on the circle, for all 0 < k < 1" has the same error. Proposed text: "If n is a power of 2, the inequality is known for all 0 < k < 1 (n = 2: Lieb's inequality on the circle; in general: Remark 7.3 of the paper on the case k | n). In all other cases these are, as far as we know, the first real k with n/k ∉ ℤ for which it is known for all star bodies."

## 8. Files

`code_audit2/`: `fixes.diff`, `optional_theorem5.diff`, `check_theorems.py`, `check_theorems.txt`.
