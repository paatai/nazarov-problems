Curated by Paata Ivanisvili

# Hostile audit of `constructor_A2.md` (target `jacobi-higher-order-general`, problem N149)

Audited file: `constructor_A2.md`, md5 05340a309ce51aa41ed3104d154f8ba9. Tuesday 22 December 2026, 09:08 PT to 09:40 PT (final). I did not open any `blind_*` file, `constructor_A.md` or its audit. Own code: `code_audit_A2/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem C (circle, all m_k ≤ 2, complex coefficients) | **VALID** |
| Theorem D (line, decomposition form) | **VALID** |
| Theorem D′ (line, local form) | **VALID** |
| Corollary 1 (Lukic's modified conjecture for J(α)) | **VALID** |
| Corollary 2 (one zero of multiplicity 4, explicit form) | **VALID** |
| Lemmas 1–4, 5′, 6–8, 10, Propositions 5, 9 | **VALID**, no proof step needs repair |

Novelty: **new as far as I can tell** (Section 6). Required fixes: only two, both editorial (Section 5). Accepted wording for the sheet: Section 7.

## 2. The proof, step by step

I derived every formula again by hand from the text. Notes only where something could go wrong.

**Section 3.** The Schur recursion (3.3), the density h and H = Σh follow from (3.2) as stated. Only terms with equally many α and \bar α occur, so there is no term of degree 5 or 7.
**Lemma 1.** Bookkeeping checked: triples with n_1 = n or n_3 = n contribute −½α_nΣ|α_k|²+¼|α_n|²α_n, and the factor ∏ρ_k^{−1} gives +½α_nΣ|α_k|²; this leaves ¼|α_n|²α_n. The symmetrization to (s_{12}+s_{34})(s_{14}+s_{32}) is right; the kernel has finite range; the geometric sum holds for Δ < 0 too. For four equal indices the four indicators give ½c_0|α|⁴, as −c_0log(1−|α|²) requires.
**Lemma 2.** All Hölder exponents add up correctly, also for mixed orders; ‖z‖_p ≤ δ^{1−6/p}N^{1/p} holds for both types because δ ≤ 1.
**Lemma 3.** (i) covers all resonances ω_1+ω_3 ≡ ω_2+ω_4 of points in general position with ω_1 ≠ ω_2, ω_4: each of the four terms carries a factor a(φ_j) = O(ξ_j^{2m_j}). So such resonances do not contribute at the critical scale. (ii) Both differences are divisible by d; for mixed orders (1,2) the critical term ∫|z_1'||z_1||z_3|² is ≤ δ^{1/2}N. (iii) The mean over the rectangle is c²+(d²+d'²)/12; the signs in the translation ξ → derivatives are right, so the form is D(6|z|²|z'|²+((|z|²)')²) and it is nonnegative.
**Lemma 4.** The coefficients ¼ (from Q(V)) and −½ (from T_4) give −¼; terms of order ε³, ε⁴ vanish because a(ω_k+εξ) = O(ε⁴) and τ_4 = O(ε²) at critical points of order 4. The Möbius flow for r, the independence of r(R) of R and the integral π/16 are right. The use of Fatou's lemma (first ε → 0, then R → ∞) is correct, since all integrands are ≥ 0.
**Proposition 5.** (a) The mixed term of Q is ≥ 0. (c) At a critical sum the product of the low parts has frequencies ≤ 3κ/8 and v̂ vanishes up to κ/2; correct. (d) Completing the square with the factor 1−η costs only CηN. (f) The components of multiplicity 1 cost ≤ Cδ^{1/2}N. The order of the choices (κ = η first, then δ) is consistent: constants marked C do not depend on κ.
**Theorem C.** The passage from w to the Schur function uses only that 1−zf_0 is outer with log|1−zf_0| ∈ L¹. (⇒) Fatou is applied to pointwise limits of z_k^{(n)}, v^{(n)}. (⇐) The semicontinuity of Z follows from weak convergence of (f_0^{(n)})^j. Both are correct. The convention for α is Lukic's.
**Lemma 6.** (8.3) and the comparison of the two transfer matrix products are right; 𝔞 has no zero in the closed disc because |Ψ_n| > |Φ_n| for |z| ≤ 1. The hypotheses of SR (recorded Lemma 3.1) and TR (recorded Lemma 6.2) are met; I compared both statements with the recorded text.
**Lemma 7.** The splitting is a contraction in ℓ^∞ and in ℓ¹ and is compatible with bounded pointwise convergence.
**Lemma 8.** (9.3), (9.4) are the terms of degree 2 and 3 of the differentiated identity of Lemma 6. Step 2: the recursion g_{i−1,j}+g_{i,j−1} = 0 gives all vanishing coefficients that are claimed. Step 3: the intermediate frequency χ is never near πℤ; for ∇T_4 the quadruple is of type (i) because ω_4 ∈ {0,π} is different from ω_1, ω_3. So g_3 = 0 at the resonant triples.
**Proposition 9.** ⟨𝒢_1(α),r⟩ = (1/2π)∫A(2cos φ)ψ(1−ψ)|ŷ|² ≥ 0. Eigenvalues of J outside [−2,2] need no separate treatment: H_A contains their contribution, and (9.6) holds for all small x.
**Theorems D, D′.** (10.1), (10.2) and the products ℓ³·ℓ⁶ ⊂ ℓ² are right. "⇐" of Theorem D: the truncated sequences have uniformly bounded norms (boundary terms are finitely many and bounded). "⇐" of Theorem D′: the Bezout decomposition gives y^{(ω)} ∈ ℓ⁴ for m_ω = 1 because b_2 divides b_A/(z−e^{iω}).
**Corollary 2.** Coefficients (1+c²)/(4(1−c²)²) and c/(2(1−c²)²) derived again; for c = 0 one gets Theorem 8 of the sheet.

## 3. Numerical attacks

All with own code, written from the definitions. They are evidence, not proof.

| Attack | Result | File |
|---|---|---|
| H from transfer matrices against the density h | 12 digits | `circle.py` |
| (3.7) against the quartic part of the energy of periodic sequences, including d, d' ∈ 2πℤ; random weights without symmetry | 18 digits | `periodic_mp.py` |
| Lemma 4 for resonant critical sets (roots of unity with ω_1+ω_4 = ω_2+ω_3, arithmetic progressions, some multiplicities 1) | F_6 = 2ΣD_k\|ζ_k\|⁶, with equality | `periodic_mp.py` |
| Slow waves with complex envelopes at 0.3, 1.1, 2.0, 2.8 (0.3+2.8 = 1.1+2.0) and at 0.4, 1.3, 2.2; mixed multiplicities | H tends to the sum of the single-point functionals; deviations O(ε) | `scaling.py` |
| Best further perturbation v on the circle, from the exact gradient | gain/H = O(ε²) | `worst_case_circle.py` |
| Direct minimization of R = H/(quadratic form of the waves + ΣD_k‖z_k‖_{2m_k+2}^{2m_k+2}) from random and resonant starting points; R ≥ 1 without interaction | smallest values 0.62, 0.83, 0.97, 0.99 for ‖α‖_∞ ≤ 0.2, 0.1, 0.05, 0.025 (multiplicities 2, 1, 1, 2): the possible gain by interaction tends to 0 with δ, as Proposition 5 needs | `minimize_ring.py`, `minimize_waves.py`, `minimize.py` |
| Sum rule SR with up to four eigenvalues outside [−2,2] | 10 digits | `line.py` |
| Lemma 6 for four polynomials A, one not even and one with complex zeros | 12 digits | `line.py` |
| Decoupling of r when 3θ = π, 3θ = 2π, 2θ_1+θ_2 = π (also with θ_2 a double zero), θ_1+θ_2+θ_3 = π: best r from the exact gradient | gain/H_A = O(ε²) in all cases | `worst_case.py` |
| Corollary 2, 2c = 0.6, x_j ~ j^{−1/5} on 2^{21} indices, with tB in place of B | growth (1−t)²·const·Σj^{−4/5}: 1.00, 0.251, 0.002, 1.003 for t = 0, ½, 1, 2 | `worst_case.py` |
| The same with r_j = 0.4j^{−0.6} ∈ ℓ² (infinitely many eigenvalues above 2) and r_j = 0.4j^{−0.45} ∉ ℓ² | bounded; respectively growth with the predicted constant ½A(2)·0.16 | `worst_case.py` |

*False alarms, for later readers.* (i) Two mismatches in the sum rule test were errors in my code (a starting value of the Jost solution, one site of padding). (ii) A gain that did not decrease in `worst_case.py` came from a window that violated the condition on κ_1 (3θ = 3 is only 0.14 away from π). (iii) If D_k‖z_k^{(m_k)}‖² is used as the quadratic part (`minimize.py`), values below 1 occur for κ = 0.2, because a(ω_k+ξ) < D_kξ^{2m_k} there; this is the factor 1−Cκ in step (a). (iv) For ‖α‖_∞ ≈ 0.001 the minimization in double precision reported R = 0.74 and 0.54; with 40 digits the same sequences have R = 1.27 and 1.28 (H ≈ 10^{−17} is a difference of terms of size 10^{−6}).

## 4. Consistency with recorded results

- *Theorem 11 of the sheet.* −½n_σ is exactly the cubic term 𝒩_3 (symmetrized, for complex coefficients), since the mean of w_1w_2/((1−w_1w_2)(1−w_2w_3)) over the exchange of 1 and 3 is −¼(1+cot·cot). For m_k ≤ 2, 𝒩_3(β) ∈ ℓ², so Theorem C agrees with Theorem 11(a).
- *Theorem 3 of the sheet.* For the wave with amplitude j^{−1/4}, b_A(S)B(dj) ~ j^{−1/2} ∉ ℓ², so Theorem D′ gives Λ_A(J) = ∞; for x_0 = 0 with phase 0 one has B = 0 and Λ_A(J) < ∞, in agreement with the condition on the phase there.
- *Theorem 8* is Corollary 2 with c = 0; *Theorem 2* for A(±2) ≠ 0 is the case b_2 = 1; *Theorems 4 and 9* are contained in Theorem C.
- *Theorem 10 and Yan's example* have a critical point of multiplicity 3; there β ∈ ℓ⁸ only, products of three components need not be in ℓ², and step (d) of Proposition 5 is no longer an estimate by N. No contradiction.

## 5. Required fixes

- **F1 (credits, Section 12).** Add to the known cases: Golinskii–Zlatoš 2007, Theorem 1.4 (all multiplicities under the assumption α ∈ ℓ⁴); Z. Du, arXiv:2312.01323, Theorem 4.52: multiplicities (2,2) at opposite points, if α ∈ ℓ⁶ and (S−1)α ∈ ℓ³. For one critical point of any order: Yan 2018 (one direction); the other direction is claimed in the unrefereed preprint of D. Piao, arXiv:2605.06722.
- **F2 (wording, Section 9).** Before Lemma 8 replace "‖α‖_∞ ≤ ½·(small)" by "‖α‖_∞ so small that ‖Γ(α)‖_∞ < 1 and ‖α‖_∞ ≤ ½".

Optional remark for a later paper: Lemma 4 seems to hold with equality; the proof needs only "≥".

## 6. Literature (22 December 2026, 09:22–09:25 PT)

arXiv (six queries, among them "Lukic conjecture": 4 papers, "higher-order Szegő": 4, "Killip–Simon": 8, "Verblunsky" with "sum rule": 4), the works that cite Lukic 2013 (13), Breuer–Simon–Zeitouni (17), Yan 2018 (7), Golinskii–Zlatoš, Simon–Zlatoš, Nazarov–Peherstorfer–Volberg–Yuditskii, Denisov–Kupin, Kupin 2003 and 2005, Lukic 2016, and two web searches.
- No paper proves Lukic's modified conjecture for two or more critical points with a multiplicity 2, apart from (2,1) at opposite points for real α in one direction (Breuer–Simon–Zeitouni, Theorem 9.1) and results under a priori assumptions (F1).
- arXiv:2601.12332, which claimed all multiplicities, is withdrawn; its author writes that the proofs of Theorem 3.9 and Lemma 4.1 are incorrect.
- On the line nothing was found for weights with interior zeros of multiplicity 4. arXiv:2612.15714 (December 2026) treats block operators and the weight A = 1 only.
- The remark on the nonlinear Schrödinger equation is right: ∫|z''|²+6|z|²|z'|²+((|z|²)')²+2|z|⁶ is conserved for iz_t = −z_xx+2|z|²z (checked symbolically).

**Verdict: Theorems C, D, D′ and Corollaries 1, 2 are new as far as I can tell**, except for the known special cases listed on the sheet and in F1.

## 7. Accepted wording for the sheet

> **Theorem 12** (the circle, multiplicities at most 2). *Let θ_1,…,θ_K ∈ ℝ/2πℤ be distinct and m_k ∈ {1,2}. Let w be the density of the absolutely continuous part of a probability measure on the circle with infinite support, and α its (complex) Verblunsky coefficients. Then ∫∏_k(1−cos(θ−θ_k))^{m_k}log w dθ/2π > −∞ if and only if α = Σ_kβ^{(k)} with (S−e^{−iθ_k})^{m_k}β^{(k)} ∈ ℓ² and β^{(k)} ∈ ℓ^{2m_k+2} for all k.*
>
> **Theorem 13** (interior zeros of multiplicity at most 4). *Let A ≥ 0 be a polynomial with A(±2) ≠ 0 whose zeros in [−2,2] are 2cos θ_1,…,2cos θ_K, 0 < θ_k < π, K ≥ 1, with the multiplicities 2m_k, m_k ∈ {1,2}. Put Ω = {±θ_1,…,±θ_K}, m_{±θ_k} = m_k, b_A(z) = ∏_{ω∈Ω}(z−e^{iω})^{m_ω}, and let b_2 be the product of the factors with m_ω = 2 (b_2 = 1 if there are none). Let ℓ_ω, ω ∈ Ω, be polynomials with ℓ_ω(e^{iω'}) = 1 if ω' = ω and 0 for the other ω' ∈ Ω, the coefficients of ℓ_{−ω} being conjugate to those of ℓ_ω, and for real x let*
>  B(x)_j = ⅛(Σ_ωcot(ω/2)(ℓ_ω(S)x)_j)²+⅛(−1)^j(Σ_ωtan(ω/2)(ℓ_ω(S)x)_j)².
> *Then for every J ∈ 𝒥: Λ_A(J) < ∞ if and only if dj ∈ ℓ⁶, b_A(S)(dj−B(dj)) ∈ ℓ² and b_2(S)(dj−B(dj)) ∈ ℓ⁴. If all zeros have multiplicity 4, the third condition follows from the second. If 2c is the only zero in [−2,2], with multiplicity 4, the condition is dj ∈ ℓ⁶ and y_{j+4}−4cy_{j+3}+(4c²+2)y_{j+2}−4cy_{j+1}+y_j ∈ ℓ², where*
>  y_{2n} = 2(p_n−1)+(1+c²)/(4(1−c²)²)·(q_n−2c(p_n−1))², y_{2n+1} = q_n+c/(2(1−c²)²)·(2(p_{n+1}−1)−cq_n)².

To be added: Theorem 12 contains Theorems 4 and 9, and it settles Lukic's modified conjecture for multiplicities at most 2; it is false in general if multiplicity 3 is allowed (Theorem 10; Yan). Theorem 13 contains Theorem 8, and Theorem 2 if A(±2) ≠ 0. Eigenvalues outside [−2,2] are allowed. So for these weights (r2) is right after dj has been replaced by dj minus an explicit quadratic expression.
*Not to be claimed:* anything for zeros at ±2 together with a zero of multiplicity ≥ 4, or for multiplicity ≥ 6; a two-sided inequality in terms of dj (it is proved in terms of the splitting of Lemma 7 only).

**What remains** (new item (i)): all J ∈ 𝒥 if A has a zero of multiplicity ≥ 6 in (−2,2), or a zero of multiplicity ≥ 4 in [−2,2] and A(2)A(−2) = 0. Items (ii), (iii) are unchanged. N149 stays partial.

*Statements that become outdated* in `paper/jacobi-higher-order-szego/main.tex` (md5 46313e319d855798f3564dbb7a6d77b7): lines 211–212 (Section 1.6: "open even for one zero of multiplicity 4 at a point x_0 ≠ 0") and lines 1078, 1080 (Section 10, items 1 and 2: the same statement, for all J and for J(α), and "we also do not know a formulation in terms of p_n and q_n, or a version for matrices with eigenvalues outside [−2,2]").
