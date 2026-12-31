Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (N129: the sharp constant in Turán's lemma for two intervals)

Audited file: `targets/turan-sharp-constant/constructor_A.md`, md5 4852aee22f8672ac0a22bbf9bdcab0a1 (checked before and after the audit).
Written 29 December 2026, 10:21 AM – 12:33 PM PT. The question: `problems/N129-sharp-constant-in-tur-n-s-lemma/problem.tex`. The files `blind_*` were not opened.
Scripts and outputs: `code_audit_A/` (tests 1a–10, Section 4).

## 0. Summary

I looked for a fatal error and did not find one. I re-derived every formula, inequality, limit and cited theorem of Sections 0–6. The proof of Theorem 2(a) is complete; the constants do not depend on R ∈ [1, ∞), on the frequencies, or on their separation. Theorems 1 and 2 and Corollaries 3 and 4 follow from it as written.

Two sentences need a correction (Section 5): C1 in Corollary 4 (the polynomial factor changes together with the constant 6) and C2 in Remark 2 (a wrong inference; the remark is not used anywhere). The other items are notation and credits. The verdicts are in Section 7.

## 1. Statements, reductions, corollaries

* **2(b) from 2(a).** q = e^{−Bx}p has the frequencies λ_j + iB, all in the closed upper half-plane. Going back costs sup_{x∈J} e^{B(t−x)} ≤ e^{B|I|}, because t, x ∈ I. The reflection for t to the left of J replaces λ_j by −λ_j and keeps B. Correct. 1 + d/|J| ≤ |I|/|J| and ρ increases. Correct.
* **Normalisation.** J = [−1, 1], R = 1 + 2d/|J| = 2r − 1 with r = 1 + d/|J|, and ρ(r) = R + √(R² − 1) = e^{E(R)}. Correct.
* **min Im λ_j = 0.** p̃ = e^{βt}p; the factor that remains is e^{−β(R−1)} ≤ 1. The direction is right.
* **Distinct frequencies.** Merging equal frequencies lowers n, and C n^C ρ^{n−1} increases with n. The case of one term is trivial. Correct.
* **Lower bound.** ((e^{iεt} − 1)/(iε))^k, k ≤ n − 1, uses only the frequencies 0, ε, …, (n−1)ε. So T_{n−1}(2r − 1) ≤ M_n(r). Correct.
* **Corollary 3.** ρ(r) = (√r + √(r−1))² ≤ 4r and ρ(r)/r → 4. Correct. Check against the sheet: for n = 2, 3 the lower bound 4·2^{−1/(n−1)} is 2 and 2√2, the known exact values.
* **Corollary 4.** With t = −x and λ_j = iμ_j we have Im λ_j = Re μ_j ≥ 0, J = [−a−1, −a], and the point 0 lies to the right of J at distance a. This is exactly the situation of Theorem 2(a), and it is the statement on the sheet. ρ(1 + a) = e^{2 arsinh √a} ≤ e^{2√a}. Correct. If c < 2 worked in place of 2, then for a fixed small a and n → ∞ the bound T_{n−1}(1 + 2a) ≥ ½e^{2(n−1) arsinh √a} would be violated. So 2 is best possible. Correct. Only the sentence about "his bound" needs C1.

## 2. The proof, line by line

**Lemma 1.** (a) (w − log(1 + w))′ = −s/(1 + w), and |s|² = |1 − w||1 + w| ≤ |1 + w|² because Re w ≥ 0. A non-real segment crosses ℝ at most once, and v is continuous there. So the Lipschitz constant is 1. Correct. (b) At the points of Γ∖{±1}: φ_0 = 0 and φ_0 ≥ 0 nearby. More precisely φ_0 ≈ |y|√(x² − 1)/|x|, so the Riesz mass on Γ has density √(x² − 1)/(π|x|) > 0. The points ±1 are removable, because φ_0 is continuous there. At 0, φ_0 = log|s| + a harmonic function. Correct; also for v, which has no mass at 0. (c) artanh u ≥ u. Correct. (d) I get ∂_xφ_0(x − iη) = x(a² − η²)/(a|s|²) with w = a + ib. The value of the quadratic polynomial at T = η² is −η² < 0, so a² > η². Correct. (e) Both ranges are correct; |x| > 1 uses (d) and the bound at x = 1. (f) h″ = 1/(x²√(1 + x²)) ≤ x_0^{−2} for x ≥ x_0, h(x_0) = arsinh √(R² − 1) = arcosh R. Correct.

**Lemma 2.** The integral converges because |v(s)| ≤ C + |Im s| + log(1 + |s|) and P_β(x) = O(x^{−2}); averages of translates keep subharmonicity (Fubini) and the Lipschitz constant. The formula for φ_β is right: log|s − iβ| − ∫log|s − x′|P_β(x′)dx′ is 0 for Im s ≤ 0 and log|(s − iβ)/(s + iβ)| ≤ 0 for Im s > 0. So nothing has to cancel: the unit mass stays at iβ, v_β carries only positive mass on ℝ, in the closed lower half-plane φ_β is the Poisson average of φ_0, and in the upper half-plane it is smaller. (b) and (c) follow. Jensen's inequality is used in the right direction.

**Lemma 3.** Σ_j |Im((s − α_j)/N)| = |Im s| (the shifts α_j are real), so the total type is 1 although every pole has its own function. (c) and (d) are Lemma 2(c) with η = y/N; the measure π in (d) depends only on λ_1, not on y or on the exponent, as needed when one integrates in x and y later. Correct.

**Lemma 4.** (i) Σ_{j<l}(j² − j³/l) = l(l² − 1)/12, and (l² − 1)/3 ≥ l²/4 exactly for l ≥ 2. F ≤ (l sin(π/2l))^{−2} ≤ ½ with equality for l = 2. The two integrals are (2/l)(1 + log 2) and at most 2/(3l). Fejér–Riesz with an outer factor and Jensen's formula give log|Q(0)|² = mean of log T ≥ −C/l. Correct. (ii) |z_j| = e^{β_jh} ≥ 1 and p(−mh) = Σ c_jz_j^m: the terms decay towards 0, the end of [−ε, 0] at which p is estimated. So the direction of time is right, and |z/z_j| ≤ 1 in the unit disc. |Q| ≤ (e^{C/n})^n. Q depends on h, but the bound Σ|q_m|² ≤ C does not, so averaging over h is allowed; mh ≤ ε. Correct. (iii) The span is n-dimensional since the λ_j are distinct. Correct.

**Theorem H.** In one variable ∫|g|²e^{−u} ≤ ∫|f|²e^{−u}/(∂∂̄u), and Δ = 4∂∂̄ gives the factor 4. In the approximation u_{1,δ} ≥ u_1 is used on the right and u_{1,δ} ≤ u_{1,δ₀} on the left; both directions are right. The weak limit is the same for every δ₀ (weak limits in L²_loc). f need not have compact support, and the weight may have logarithmic poles. So the theorem is correct for a weight whose first part is only subharmonic, and it is applied with u_1 = 2Φ and u_1 = 2Φ + 2φ_0(ε(s − a)), both subharmonic.

**(3.1), Lemma 5.** 4·5^{−3/2} = 0.357 > 1/3. The mean value property gives type b and F ∈ L²(ℝ), so the Paley–Wiener theorem applies. The bound for ‖h‖ from the strip 0 < y < 1 is correct.

**Section 4.** R|y| − Nφ_0(−i|y|/N) ≤ NE + Nθ²/2 with θ ≤ N^{−1/2}: correct, also for N = 1. (4.2): the powers are (N/η_0²)·(η_0N^{−1/2})·min{1, η_0} ≤ √N for all η_0 > 0. (4.3): Δϑ ≥ ε²/3 on S needs 2η_0 ≤ 2/ε, and this follows from R² − 1 ≥ 2ε, that is from R ≥ 1 + ε. g is smooth, e^{−ψ} is not integrable at λ_j, so g(λ_j) = 0. (4.4): for y > 0 the function e^{iRs}k decays like e^{−(R−ε)y}. Correct.

**Lemma 6.** g/ω − u is holomorphic in D(a, 1): f = 0 near the zeros of ω, because these lie in Im s ≥ 0 and S lies below. The mean value inequality, |ω|^{−1} ≤ e^{V(a)+2}e^{−Φ} on D(a, 2), and Young's inequality with ∫_{|z|≤3} dA/(π|z|) = 6 are correct. First term: (√N/η_0)·(η_0N^{−1/2})·∫Θ/(|x − a| + η_0)dx, and the last integral is bounded (I get 2 for the inner integral and 4/N for the second part). So there is no power of R and no logarithm.

**Lemma 7.** On supp ∂̄ζ one has |s − a| ≥ 1, so the extra weight 2φ_0(ε(s − a)) costs only ε^{−2}. g_2 vanishes at λ_1, …, λ_N (poles of 2Φ) and at a. ψ_2 ≤ 2(1 + 3ε)|y| + 4. |ω| = e^{Φ−V} ≤ e^{4−V(a)} on D(a, 2). Correct.

**Section 6.** g(a)G has norm ≤ C n^C e^{Φ(a)+NE}·e^{−Φ(a)}. Rescaling: 3ε(1 + ε)/√(2ε) ≤ 2.66√ε < 5√ε, so N(E(bR) − E(R)) < 5. For R < 1 + ε: N·E(1 + ε) ≤ √2. Correct.

## 3. The places attacked hardest

1. **Exponent n − 1, not n.** Only N = n − 1 poles enter the weight. The n-th condition is repaired by g(a)G, and e^{Φ(a)} cancels exactly. This holds when a is extremely close to some λ_j (Φ(a) → −∞) and when a is far from all of them (Φ(a) = 0 for real λ_j at distance ≥ N). Test 4 (quantity Q4) confirms the lower bound for the distance that Lemma 7 implies.
2. **R exponentially large.** 1/η_0 ~ R/N enters (4.1), but the strip has height ~η_0N^{−1/2}, and Lemma 3(d) gives another factor η_0 in L² and removes the kernel 1/|a − z| in Lemma 6. No loss. Tested with the true k for R up to 10^12 (test 4) and in the final inequality for R up to 10^30 (test 2).
3. **R near 1.** The condition R ≥ 1 + n^{−2} is what is needed for Δϑ on S; the change of R by the factor b costs at most e^5; for R < 1 + n^{−2} the claim is only a bound C n^C, and it follows from R = 1 + n^{−2} by shrinking.
4. **Separation of the frequencies.** It is used only qualitatively (simple zeros of ω, existence of k, a ≠ λ_j). No constant depends on it.
5. **Complex frequencies.** The lower bound of Φ below the real axis is the same as for real frequencies, by Lemma 2. The direction of time is right in Lemma 4, in the reduction min Im λ_j = 0, and in Corollary 4. A control computation (test 5) shows that with one Re μ_j < 0 there is no bound, as it must be.
6. **Independent check of the rate.** For the confluent case Φ(s) = Nφ_0(s/N) and min_y [Ry − Nφ_0(−iy/N)] = N arcosh R is the growth of T_N. For N coinciding zeros at 0, e^{Φ(a)} ≈ (e|a|/(2N))^N as a → 0, and dist(e^{iat}, polynomials of degree < N) in L²(−1, 1) is |a|^N 2^N N!/(2N)!·(2/(2N + 1))^{1/2}, the same up to a factor of order N^{−1/2}. So the weight has the right size.
7. **Does the method prove too much?** No. The exponential rate in the proof comes from three properties of φ_0: a simple logarithmic pole at 0, φ_0 ≤ |Im s|, and on each horizontal line below the real axis the minimum is attained at x = 0 (the other properties give only powers of n). The function log|sin s| has these three properties too. With it the same argument gives the rate min_η[Rη − log sinh η] = R arcoth R + ½ log(R² − 1) = log 2 + r log r − (r − 1) log(r − 1). This is exactly the rate of the sharp constant P_{m,n} of Makai and de Bruijn for n consecutive points, (m + n)/n = r, with the limit constant 2e (test 10). So the method reproduces the known sharp discrete result, and the gain from 2e to 4 comes only from the better block φ_0. By the maximum principle in ℂ∖Γ, φ_0 is the largest subharmonic function that has a logarithmic pole at 0 and is ≤ |Im s|; so arcosh R is the best rate the method can give, and it is the rate of polynomials.

## 4. Numerical tests (`code_audit_A/`)

Notation: K = sup |p(R)|²/∫_{−1}^1|p|² for fixed frequencies (= v*G^{−1}v), K_pol = Σ_{k<n}(k + ½)P_k(R)² its value for coinciding frequencies; K_pol ≤ (n²/2)ρ^{2(n−1)}. "Certified" means ball arithmetic.

| test | what | result |
|---|---|---|
| 1a | Lemma 1 (a)–(f), from the definitions, 200–400 bits; 100000 pairs, 60000 lines, R − 1 from 10^{−12} to 10^{30} | all claims hold; sup of the Lipschitz ratio 0.99999995; circle means ≥ centre up to 2·10^{−13} |
| 1b | Lemmas 2, 3: v_β by quadrature of its definition; 30000 samples for one pole, 1500 real and complex frequency sets with N ≤ 25 | the formulas of the proof agree with the definition to 1.1·10^{−14}; φ_β ≤ \|Im s\|, Φ ≤ \|Im s\| (60000 and 12000 points, both half-planes) and the lower bounds (c) hold everywhere; Lipschitz ratios ≤ 0.9999; circle means ≥ centre up to 1.1·10^{−14}; Jensen bound respected (ratio ≤ 0.999998) |
| 2 | K/K_pol for 14 families (equally spaced, arcsine, clusters, outliers, lacunary, random, imaginary axis, half circle, …), n = 2,…,30, R from 1 to 10^{30}, scales from 0.03/R to 3n (fewer for n ≥ 20) | 16114 certified values, none above K_pol(1 + 10^{−8}) |
| 3 | maximisation of K/K_pol over real and over complex frequencies, n = 2,…,6, R ∈ {1, 1 + n^{−2}, 1.05, 2, 50} | the supremum 1 is approached only when all frequencies coincide; for sets with diameter·R at least about 2 the largest √(K/K_pol) found is below 1 by 0.5% to 15% (for complex frequencies and n = 5, 6 the search stopped before it had converged, always below 1) |
| 4 | the estimates of Lemma 4, (4.2), the first term of Lemma 6 and the consequence of Lemma 7, with the true minimal multiplier k; n ≤ 16, R − 1 ∈ {n^{−2}, ½, 10³, 10^{12}}, frequencies on the scales 1/R to n and far apart, real and (n ≤ 5) complex; 216 cases | ‖κ‖²ε/(n² log 2n) ≤ 0.73; e^{−2NE}∫\|f\|²e^{−2Φ} ≤ 1100, growing like n^{2.5} and not with R; the first term of Lemma 6 divided by e^{V(a)+NE} is ≤ 0.75 and decreases with n; e^{Φ(a)}/dist(e^{iat}, span{e^{iλ_jt}, j ≤ N}) ≤ 5.6, growing like n^{0.6} |
| 5 | Corollary 4 in Halász's variables (no reflection) | 2688 certified values; sup\|f(0)\|/‖f‖_{L²(a,a+1)} ≤ n e^{2(n−1) arsinh √a} always; with one forbidden sign (Re μ = −50) this bound is exceeded by the factor 5·10^{20} |
| 6 | growth rate (1/2N) log K − arcosh R for spread·\|I\| = κN, κ from 0.03 to 10, r = 2, 5, 50, n up to 70 (the range in which only the constant 2e was known) | always below the value of polynomials, which is negative and tends to 0 like 1/n; the classical rate would be +0.62, +0.42, +0.32 |
| 7 | the polynomial Q_1 of Lemma 4(i), l = 2,…,16, from its zeros | l·log max\|Q_1\| between 0.888 and 1.010 (optimal polynomials: 0.64 to 0.86) |
| 8, 9 | Remark 2: known counterexamples, and a sup-norm search for n = 3, 5, 8 near R = 1 | T_{n−1} is exceeded (by a factor up to 1.20), ρ^{n−1} is not (the largest value found is 0.86 ρ^{n−1}) |
| 10 | item 7 of Section 3: the block log\|sin s\| against (1/n) log P_{m,n}, n up to 4000 | the two closed formulas agree to 10^{−28} for r ∈ (1, 200); limit constants 5.43656 = 2e and 4 |

So no frequencies beat C n^C ρ^{n−1}; in the L² version none beat the polynomials themselves. I do not claim that K ≤ K_pol is proved.

## 5. Corrections

**C1 (line 31, Corollary 4).** Old: "So the constant 6 in his bound 30n²e^{6n√a} can be replaced by 2, the constant that the Chebyshev polynomials give; 2 is best possible." New: "So the constant 6 in the exponent of his bound 30n²e^{6n√a} can be replaced by 2, if the factor 30n² is replaced by C n^C; 2 is the constant that the Chebyshev polynomials give, and it is best possible." Reason: the bound 30n²e^{2n√a} itself is not proved.

**C2 (line 227, Remark 2).** Old: "So a factor in front of ρ^{n−1} is needed in general; we did not try to find its true size." New: "So M_n(r) ≤ T_{n−1}(2r − 1) is false in general. This does not show that the factor C n^C in front of ρ(r)^{n−1} is needed, because T_{n−1}(2r − 1) < ρ(r)^{n−1} for r > 1; we do not know whether M_n(r) ≤ ρ(r)^{n−1} always holds." Reason: all known counterexamples to the Chebyshev value lie below ρ^{n−1} (for example n = 5, r = 1.025: M_n ≥ 2.009, ρ⁴ = 3.524; tests 8 and 9).

**C3 (notation).** κ is an exponent in Lemma 2(c), Lemma 3(d) and in the words "with κ = 2" (line 150), "with κ = 1" (line 192), and a function in Lemma 4. Write ν for the exponent (lines 84, 85, 105, 106, 150, 192).

**C4 (credit, Lemma 4(ii)).** The inequality |p(0)|² ≤ (C n²/ε)∫_{−ε}^0|p|² without the logarithm is known: G. Kós, Two Turán type inequalities, Acta Math. Hungar. 119 (2008), no. 3, 219–226, proves |f(0)| ≤ 2n‖f‖_{L²[0,1]} for f = Σ b_je^{μ_jx}, Re μ_j ≥ 0 (quoted as (1.2) in T. Erdélyi, Inequalities for exponential sums, arXiv:1602.02315). Add: "This is known in a sharper form (Kós 2008: 4n²/ε); we include a proof." The proof in the text is correct and can stay.

**C5 (credit, Section 0 or Remark 1).** The current version of R. Zhang, Optimal extrapolation bounds for sparse Fourier sums, arXiv:2607.10501v2 (13 October 2026), has |p(x)| ≤ C n e^{4n arcosh x}‖p‖_{L²[−1,1]} for real frequencies. It proves the exact comparison with polynomials only for a weighted norm on a half-line (its Theorem A.1), says that the sharp comparison on [−1, 1] is open, and asks whether sup_p |p(x)|²/‖p‖² = Σ_{k<n}(k + ½)P_k(x)² (Section 1.2.4). Remark 1 answers this question up to a factor C n^C. This should be said, and the sheet should cite v2.

**C6 (optional clarity).** (i) Line 47: "on every horizontal line at least as large as the value for coinciding points" should read "on every horizontal line in the lower half-plane at least as large as the minimum on that line for coinciding points". (ii) Theorem H: add "Δ = ∂_x² + ∂_y² = 4∂∂̄".

None of these touches the proof of a theorem.

## 6. Literature

Searched: arXiv listings and general web search (Turán's lemma, Turán–Nazarov, exponential sums, Remez, extrapolation of sparse Fourier sums, power sums), the 12 indexed works that cite Halász 1983, the text of Lorch–Russell II (1988), Friedland (arXiv:2606.24823), Zhang v2, Erdélyi (arXiv:1602.02315), and a preprint of 13 December 2026 on leverage bounds for sparse Fourier sums (points inside the interval; outside only a factor 256^n). I found no source with the constant 4 in Turán's lemma for all ratios, with the rate ρ(r)^{n−1}, or with the constant 2 in Halász's inequality. The list on the sheet is consistent with what I saw. The statement in the literature that 2e is best possible (Makai, de Bruijn) concerns n consecutive integer points, not intervals; there is no contradiction (Section 3, item 7). So the results are new as far as I can tell.

## 7. Verdict

* **Theorem 1: VALID.**
* **Theorem 2(a): VALID.**
* **Theorem 2(b): VALID.**
* **Corollary 3: VALID.** In particular A_∞ = 4.
* **Corollary 4: VALID WITH FIXES** (C1, a wording fix; the displayed inequality and the sharpness of 2 are correct as stated).

Outside these claims: C2 must be made in Remark 2; C3–C6 are notation, credits and clarity.
