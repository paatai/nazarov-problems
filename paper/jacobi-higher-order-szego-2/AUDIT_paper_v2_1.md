Curated by Paata Ivanisvili

# Reading of the new Section 8 for version 2 of `paper/jacobi-higher-order-szego-2`

Read: `section_EF.tex`, md5 a392423da04b85d873624dc034c05b90, against `main.tex` (version 1), md5 4f87533b2cee0a04e7f8fdab91e70766. 22 December 2026, 13:38–13:50 PT. Numbers as in the test build (Theorems 5, 6, Section 8).

## 0. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 4.**

All statements are correct as printed and all proofs are complete, also in the four places that go beyond the verified files. The four fixes concern credit (three) and one awkward formula. They are in `code_audit1/fixes_section_EF.diff` (`patch -p1`, file name `section_EF.tex`).

## 1. The four places that nobody had checked

1. **Condition (8.1), order at least ½m_ω: correct.** R enters only through B_R(x) = Γ_2(R(S)x). By (G2) an error ρ ∈ ℓ³ in R(S)x changes Γ_2 only by ℓ³·ℓ⁶ ⊂ ℓ². So R(S)Γ_1(α)−α ∈ ℓ³ is all that is needed. For i = ⌈m_ω/2⌉ Lemma 8.3 gives (S−e^{iω})^iξ ∈ ℓ^{p_i} with 1/p_i = 1/6+i/(3m_ω) ≥ 1/3, that is, ℓ³. Both directions of Theorem 6 use R in no other way. For m_ω ≤ 2 the condition concerns the values only. Numerically order 1 is too small for m = 3, 4 (the quotient grows with the length of the wave), and order 2 is enough.
2. **Remark after Theorem 6: correct.** B_R(dj) ∈ ℓ³ ⊂ ℓ⁴ gives the equivalence with b_{≥2}(S)dj ∈ ℓ⁴. For dj ∈ ℓ⁴, B_R(dj) ∈ ℓ² and the second condition is automatic. Independence of R follows from the theorem.
3. **Corollary 8.2: correct.** (z^{−1}−z^{−3})·¼(z−z³) = sin²φ, and −cos²φ has double zeros at ±π/2, so the order is 2 ≥ 3/2. The formulas for y_{2n}, y_{2n+1} were derived again and compared numerically (error 10^{−20}). The index range n ≥ 2 is right.
4. **Proposition 8.1: correct.** W(±3π/4) = 8. For τ = 3π/4 the only resonant quadruple is (τ,−π/4;π/4,π/4), where cot(u/2)cot(u'/2) = −1 and κ_4 = ¼W(τ) = 2. Four places and two values of τ give 16v, and H_2 gives 16v². So k_6+16(v²+v) ≥ 0 for all real v and k_6 ≥ 4. In the second part the errors a_n^{2j−1}n^{−7/6} are summable (n^{−4/3} for j = 1), and Abel summation applies because a_n^{2j} is decreasing. My own computation gives k_6 = 4.

## 2. Line-by-line check of the rest

| Place | Result |
|---|---|
| Theorem 5, (ii) ⇔ (iii) | correct; for m_k ≥ 2 the condition β^{(k)} ∈ ℓ^{2m_k+2} is automatic in ℓ⁶ |
| Existence of a real R | correct; conj R has the property at −ω, and m_{−ω} = m_ω |
| Lemma 8.3 | correct; 1/p_i is an arithmetic progression, Hölder's exponents add up to 1, p_i > 2 for i < m, and the correction ½i(m−i)log C_1 makes log N_i convex |
| 8.3, list of the parts used without m_k ≤ 2 | correct. (2.4), Lemma 2.1, Lemma 2.2 and (a)–(c) do not see the multiplicities; (K1), (K2) are proved for all m_k. The proofs of Lemma 4.2 and Theorem 1, which are quoted later, do not use m_k ≤ 2 either |
| (8.4) | correct; ΣW has order 2m_k, the double integral of W'' has order 2m_k−2 |
| Proposition 8.4 | correct. Degree 4: in (K1), (K2) one factor has at least m_k derivatives. In (K3) Σ1/p = 4/6+(2m−2)/(3m) = 4/3−2/(3m) ≥ 1 exactly for m ≥ 2, and the power of ‖∂^mβ_k‖_2 is 2−2/m < 2. The constant in Cδ² does not depend on ε, so the choice ε, then δ, is possible |
| Lemma 8.5, proof of Theorem 5 | correct |
| 8.4: Lemma 6.1, (6.3), Lemmas 5.1–5.3 for all multiplicities; (8.6) | correct; these statements hold for every polynomial A, respectively for all m_ω; the fixed point map contracts in ℓ⁶ |
| Lemma 8.6, (8.7) | correct, also for m_1 ≠ m_2. The recursion g_{i−1,j+1}+g_{ij} = 0 holds for i ≤ 2m_1−1, j ≤ 2m_2−2. The two triangles i+j ≤ 2m_2−2 and i+j ≤ 2m_1−2 together contain the rectangle i < m_1, j < m_2. Checked numerically for (3,3), (3,1), (2,4), for both sets (sum 0 and sum π) |
| Proposition 8.7 | correct; the term Cλ³‖r‖_2 goes into C(λ) |
| (G1), (G2) | correct; also for m_ω = 1 (i = 1, p_1 = 2) |
| Theorem 6, necessity | correct |
| Theorem 6, sufficiency | correct: R(S)dj = R(S)y+R(S)B_R(dj) ∈ α+ℓ³, hence B_R(dj) ≈ Γ_2(α) and dj ≈ Γ_1(α)+Γ_2(α). Lemma 5.2 absorbs the ℓ² error uniformly in n |

The results do not contradict the known counterexamples. In the companion paper, Theorem 6(a), (b), and in Yan 2026 the coefficients are not in ℓ⁶.

## 3. Issues (all MINOR)

- **V1 (after Proposition 8.1).** For small c_0 the proposition is contained in Theorem 6(a) of the companion paper (A = (x−√2)⁶, θ_0 = π/4, s = 1/6). Indeed 4sin²θ·A(2cosθ) = 256 sin²θ·W(θ) ≤ 256 W(θ), with the weight W of the proposition. The text should say so. The direct proof can stay.
- **V2 (known results).** "It was known" refers to a result in an unrefereed preprint (Du, Theorem 5.9). New: "the preprint … contains it", as in the introduction. The content is right: his condition (5.40) says W''(0) = 0.
- **V3 (known results).** Lukic 2016, Theorem 1.1, is a known case with arbitrary multiplicity (one critical point, first difference in ℓ²). It is missing in the list that defines what is new. Added.
- **V4 (line after (8.4)).** "the proof of Lemma 2.3 8κ_4 = …": two numbers side by side; "we have" inserted.

## 4. Literature

Checked at the source today (Du's Theorems 5.4 and 5.9 for this reading, the others already for audit 1): Yan 2026 (same sequence with 3/20 after a rotation; his remark on the exponent 1/6 is quoted correctly), Du, Lukic 2013 (Theorem 2.1), Breuer–Simon–Zeitouni (Theorems 2.1, 2.4, 2.5 with the remark on the general inequality), Yan 2018 (Theorem 4), Golinskii–Zlatoš (Theorem 1.4). The credits are right, apart from V1–V3. I know of no earlier proof of Theorem 5 with a multiplicity at least 3, or of Theorem 6 for multiplicity at least 6, beyond the cases listed.

## 5. For the merger

The block of comments at the top must go. The sentence that it proposes for the abstract needs the assumption A(±2) ≠ 0. Texts that I tested together with the section (26 pages, no warnings):

- Abstract, after "one additional ℓ⁴ condition holds.": `If $A(\pm2)\ne0$ and $\ddj\in\ell^6$, we find the exact condition for zeros of arbitrary multiplicity in $(-2,2)$.`
- Abstract, after "if multiplicity 3 is allowed.": `For coefficients in $\ell^6$ it is true for all multiplicities, and here $\ell^6$ cannot be replaced by the intersection of the spaces $\ell^p$, $p>6$.`
- Section 1.2, after "both directions fail, also for real coefficients.": `For $\alpha\in\ell^6$ the equivalence holds for all multiplicities; see Theorem~\ref{thm:circle6}.`
- Section 1.7(1): replace `Then products of three slowly varying waves need not be in $\ell^2$, so terms of degree three` by `If $A(\pm2)\ne0$, the case $\ddj\in\ell^6$ is settled by Theorem~\ref{thm:line6}. If $\ddj\notin\ell^6$, then products of three slowly varying waves need not be in $\ell^2$, so terms of degree three`.
- Section 1.7, last sentence: replace `\cite[Theorem~15]{N149}` by `by Theorem~\ref{thm:line6}` (with a comma before it), and delete the bibliography item N149.

The title may stay: it describes the results without a priori assumption.

## 6. Numerical checks

`code_audit1/check_section8.py`, `.txt` (evidence only): Proposition 8.1, the vanishing of g_{ij} in Lemma 8.6, condition (8.1) for multiplicities 6 and 8, Corollary 8.2 (with the quadratic correction changed by 20 per cent the energy is larger by a factor that grows with the length of the wave).
