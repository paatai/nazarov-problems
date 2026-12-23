Curated by Paata Ivanisvili

# Hostile audit of Theorem S (the exponent 2 is attained) — target `rademacher-exponent-2`, problem N080

Audited text: Section 8 of `audit_hostile_A.md`, final version of 22:42 PT, md5 66d89339ba951f4e9ec4fa48864a7225 (I read the version 67a898f11767f65a0fd94a6f274e05e5 and compared the two: in Section 8 only the words "(b = 0)" and further numerical checks were added; no statement and no proof changed), together with the parts of `constructor_A.md` (md5 b81f2aac68deb6edf0e0061ea90be83b) on which it rests. Monday 21 December 2026, 22:38–22:43 PT.

**Independence.** I am the author of `constructor_A.md`, not of Section 8. So this audit is independent for Lemmas S1, S2, Propositions S3, S4 and the final iteration, but not for Lemmas 1–6 of `constructor_A.md`; for those the check is that of hostile auditor A. I have not opened `blind_reconstruction_A.md` or `code_blind_A/`.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Lemma S1 (mean of W_t(d) is ≤ C_0) | **VALID** |
| Lemma S2 (1 ≤ 4KΣρ²(z)/Θ²) | **VALID** |
| Proposition S3 (approximate spectrum of 2n+1 integers, loss C_1^n) | **VALID** |
| Proposition S4 (local approximation, loss C^n·Me^M) | **VALID**; a shorter version without maximal functions is given in §5 |
| Theorem S: ‖f‖² ≤ exp(C log²(2/μ(E)))∫_E\|f−b\|² | **VALID** |
| "κ\* = 2 is a minimum" | **VALID** |
| Tail 2e^{−c√λ} and moments (Cp)^{2p}, with random constants b | **VALID** |
| "By the example, all three are sharp up to the values of the constants" | **VALID**, but only asserted there; proof supplied in §3.6 |

No fix in the mathematics is needed. Wording points are in §6.

## 2. What is claimed

f ∈ L²_RF, b ∈ L^∞(Ω) with ‖b‖_∞ < ‖f‖/20, E ⊂ Q = Ω×𝕋 measurable, μ(E) > 0. Then ‖f‖² ≤ exp(C log²(2/μ(E)))∫_E|f−b|²dμ, C absolute. The published inputs that remain are the Hanson–Wright inequality (in the dimension lemma) and Nazarov's L² Turán-type lemma (in Lemma 7). The local approximation lemma of Nazarov–Nishry–Sodin [NNS] is no longer used; only their Definition 2.2 is.

## 3. Line-by-line check

### 3.1. Lemma S1
- τ|d| ≤ ½: for t ∈ (τ/2,τ), 0 < t|d| < ½, so 2|sin πtd| ≥ 4t|d| ≥ 2τ|d| = 2θ(d), and W_t(d) = 0. Correct.
- τ|d| > ½: θ ≤ 1 and log⁺ is monotone, so W_t(d) ≤ ℓ(td). The variable u = t|d| runs over an interval of length s = τ|d|/2 > ¼ with constant speed. An interval of length s is covered by ⌈s⌉ periods, so the mean of ℓ over it is ≤ (⌈s⌉/s)∫_0^1ℓ, and ⌈s⌉/s < 4 (for s ≤ 1 it is 1/s < 4; for s > 1 it is < 1+1/s < 2). Correct.
- C_0 = 4∫_0^1log⁺(1/(2|sin πu|))du = (4/π)Cl_2(π/3) = 1.2923. The value is not used.

### 3.2. Lemma S2
- *Bad points.* The mean of S_t(z) is ≤ (N−1)C_0. By Markov's inequality z is bad for at most a quarter of the t's. So the mean number of bad points is ≤ N/4, and by Markov again more than N/2 points are bad for at most half of the t's. Hence |T_Z| ≥ ½·(τ/2) = τ/4. For t ∈ T_Z at least N−N/2 = n+1 points are good. **The count is right:** N = 2n+2, n+1 nodes needed, n+1 available.
- *From Y_t to Z.* By definition 2|sin πtd| ≥ θ(d)e^{−W_t(d)} (also when the left side is 0, since then W_t = ∞). The product over z' ∈ Y_t∖{z} of θ(z−z') is ≥ the product over the larger set Z∖{z} because θ ≤ 1; the sum of W_t over Y_t∖{z} is ≤ S_t(z) because W_t ≥ 0. Correct, and both monotonicities go in the needed direction.
- *Nodes.* The products are positive, so the n+1 nodes e(tz) are distinct. Lagrange interpolation holds for every polynomial of degree ≤ n; q_t may have a_n = 0 or a_0 = 0, or be divisible by a power of z. No perturbation of the coefficients is needed (the source needs one).
- *Lower bound.* sup_{|ζ|=1}|q_t| ≥ ‖q_t‖_{L²(𝕋)} = (Σ|a_k|²)^{1/2} = 1. Each factor |ζ−e(tz')| is ≤ 2; there are n of them.
- *Integration.* After squaring (n+1 terms) and enlarging the sum to z ∈ Z the inequality holds for every t ∈ T_Z and no longer contains Y_t; so no measurable choice of Y_t is needed. ∫_{T_Z}|q_t(e(tz))|²dt ≤ τρ²(z). So τ/4 ≤ KτΣρ²(z)/Θ_{Z∖{z}}(z)². Correct; Θ_{Z∖{z}}(z) > 0 because the points are distinct.

### 3.3. Proposition S3
- *Quantifiers in Exp(n,τ,ε).* [NNS], Definition 2.2: "if for each t ∈ (0,τ) there exist complex numbers a_k = a_k(t), k ∈ {0,…,n}, with Σ|a_k|² = 1, such that ‖Σa_kg_{kt}‖ < κ." So the coefficients may depend on t arbitrarily. *Measurable choice:* for fixed a the map t ↦ ‖Σa_kg_{kt}‖ is continuous, and the inequality is strict, so a(t_0) also works for t near t_0; by Lindelöf's theorem countably many a(t_j) suffice, and one takes the first that works. Correct. This is the only place where the strict inequality is used.
- *Parseval.* The m-th coefficient of g(·+kt) is ĝ(m)e(ktm). So ‖Σa_kg_{kt}‖² = Σw(m)|q_t(e(tm))|² < ε², and after integration over (τ/2,τ) (length τ/2) and division by τ, Σw(m)ρ²(m) ≤ ε²/2. Correct.
- *The weights.* The identity (\*) w(Z)Δ(Z)² = w(z)Θ_{Z∖{z}}(z)²·w(Z∖{z})Δ(Z∖{z})² is the splitting of a product over pairs. It uses only that θ is even. **No property of determinants is used** (Δ is a Vandermonde determinant only where θ is linear), so nothing is hidden in the word "determinantal".
- *Finiteness and positivity.* D_r ≤ e_r(w) ≤ (Σw)^r/r!, since θ ≤ 1. D_{N−1} > 0 because at least N of the w(m) are positive and θ > 0 on ℤ∖{0}. All sums have non-negative terms, so the interchanges are allowed.
- *Upper bound for D_N.* (Z,z) ↔ (Y,z), Y = Z∖{z}, z ∉ Y, is a bijection. So D_N ≤ 4KΣ_Yw(Y)Δ(Y)²Σ_{z∉Y}w(z)ρ²(z) ≤ 4K·(ε²/2)·D_{N−1}. Correct.
- *Lower bound.* Summing (\*) over z ∈ Z counts every Z exactly N times; Θ_Y(m) = 0 for m ∈ Y, so F(Y) may be extended to all m. So N·D_N = Σ_Yw(Y)Δ(Y)²F(Y). Correct.
- *Choice of Λ.* The mean of F with respect to positive weights of total mass D_{N−1} is N·D_N/D_{N−1} ≤ 2NKε²; so some Y with w(Y) > 0 has F(Y) ≤ 2NKε² = 4(n+1)²4^ne^{8C_0(2n+1)}ε². This is ≤ C_1^nε² for all n ≥ 1. |Λ| = N−1 = 2n+1. Correct.
- *Degenerate case.* If at most 2n+1 of the w(m) are positive, F(Λ) = 0. Correct.
- τ is arbitrary positive here; values in a Hilbert space enter only through w(m) = ‖ĝ(m)‖².

### 3.4. Proposition S4
- *E_0:* |m−λ_k| ≥ 1/τ for all k gives Θ_Λ(m) = 1 (also at distance exactly 1/τ). So ‖g_0‖ ≤ ε̃.
- *E_k:* |m−λ| < 3/τ for λ ∈ Λ_k, and |m−λ| ≤ (3/τ)θ(m−λ) in both cases τ|m−λ| ≤ 1 and > 1; for λ ∈ Λ∖Λ_k, |m−λ| > 1/τ, so θ = 1. Hence |ĥ_k(m)| ≤ (6π/τ)^rΘ_Λ(m)|ĝ(m)| and ‖τ^rh_k‖ ≤ (6π)^rε̃. Correct. g_k is a trigonometric polynomial with coefficients in L²(Ω), because E_k is bounded.
- *Integration.* V_λψ(θ) = ∫_a^θe(λ(θ−s))ψ(s)ds satisfies (∂−2πiλ)V_λψ = ψ. The r factors commute as differential operators, so φ = V_{λ_1}⋯V_{λ_r}h_k solves the equation. The kernels are unimodular, and Cauchy's formula for repeated integration gives |φ(θ)| ≤ ∫_a^θ((θ−s)^{r−1}/(r−1)!)|h_k(s)|ds. **The factor 1/(r−1)! is right.** (θ−s)^{r−1} ≤ (Mτ)^{r−1} and ∫_{J_i}|h_k| ≤ Mτ·𝔐h_k(θ) give (M^r/(r−1)!)𝔐(τ^rh_k)(θ).
- ***M^n versus e^M.*** M^r/(r−1)! = M·M^{r−1}/(r−1)! ≤ Me^M for every r ≥ 1 and M > 0, uniformly in r ≤ 2n+1. In the source the factor is M^n, which is e^{n log n} for M ≍ n; here it is e^{O(n)}. Correct, and it is used only with M ≤ Cn.
- *Homogeneous solution.* Λ_k consists of distinct integers, so g_k−φ is a combination of e(λθ), λ ∈ Λ_k, without polynomial factors; its coefficients are linear in the numbers g_k^{(j)}(ω,a), j < r, hence measurable and in L²(Ω).
- *Sum.* p_i = Σ_{k≥1}(g_k−φ_k) has frequencies in Λ, and |g−p_i| ≤ |g_0|+Me^MΣ_k𝔐(τ^{r_k}h_k) ≤ Me^MΦ because Me^M ≥ 1. ‖Φ‖ ≤ (1+CK(6π)^K)C_1^{n/2}ε ≤ C_2'^nε, K = 2n+1, n ≥ 1. Correct.

### 3.5. The iteration
- *Lemma 7 with 2n+1 frequencies.* p_i−b has at most 2n+2 distinct frequencies (those of Λ and 0). The Turán-type lemma with q terms has the exponent 2q−1 for squares of L² norms, hence **4n+3**. With e = J∩E_ω, m(e) ≥ γm(J): ∫_J|g−b|² ≤ 4(A/γ)^{4n+3}∫_{J∩E_ω}|g−b|²+(4(A/γ)^{4n+3}+2)M²e^{2M}∫_JΦ². With C_W = 6A this is the stated inequality. Correct.
- *Lemmas 3–6 do not use the spectral lemma.* Lemma 3 uses Lemma 2 (dimension lemma, hence Lemma 1 and Hanson–Wright); Lemma 4 is combinatorial; Lemma 5 combines Lemmas 3 and 4 and gives membership in Exp(n,τ,ε) for every ε > ε_0, ε_0² = e^{3n}I(E); Lemma 6 is a statement about sets. In `constructor_A.md` the local approximation lemma occurs only in the proof of Lemma 7. The constants c_0, η, B, j_0, γ_0 are fixed before and independently of it. So nothing upstream changes.
- *Case 0:* M = 2n, N = 1, γ = ½: the factor is (2C_W)^{4n+3}[1+4n²e^{4n}C_2'^{2n}e^{3n}] ≤ e^{Cn}; 2/x ≤ e^L; n ≤ 2BL. So ‖f‖² ≤ e^{C_3L}I(E).
- *(7.1):* in both choices of N, M < 2M_n = 8n/(ηγ_0), so M²e^{2M} ≤ e^{Cn} with C depending on η, γ_0 only. So I(Ẽ) ≤ γ^{−(4n+3)}e^{Cn}I(E).
- *Case C:* γ = γ_0: cost e^{C_3L}, gain g ≥ log(1+η/2). *Case S:* γ = 2^{−j−1}: γ^{−(4n+3)} = 2^{(j+1)(4n+3)} ≤ e^{C n j} since j ≥ j_0 ≥ 1; cost e^{C_3Lj}, gain g ≥ (j/2)log 2. The sets Ẽ and their measures depend only on E, N, γ, so the gains are those of Proposition 8.
- *Sum.* In both cases log(I(E_{i+1})/I(E_i)) ≤ C_4g_iL_i, g_i = L_i−L_{i+1}. As L_i decreases, Σg_iL_i ≤ L_0Σg_i ≤ L_0². (The left end point L_i is used, so large steps in Case S are covered.) Termination: every step multiplies the measure by at least 1+η/2. Last step (0). L_0 = log(12/μ(E)) ≤ 3.6 log(2/μ(E)). Hence Theorem S.
- *Random constants* enter in Lemma 3 (one extra dimension), Lemma 7 (one extra frequency) and Case 0 (‖b‖_∞ < ‖f‖/20), as before.

### 3.6. Consequences
- *Minimum:* the inequality with κ = 2 holds, and by the example it fails for κ < 2.
- *Tail:* with F = {|f−b| < e^{−λ}}, ν = μ(F) > 0: 1 ≤ exp(C log²(2/ν))·νe^{−2λ}, so log(2/ν) ≥ (2λ/C)^{1/2}. Correct for λ ≥ 0. In particular f ≠ b almost everywhere.
- *Moments:* ∫_0^∞pλ^{p−1}2e^{−c√λ}dλ = 2Γ(2p+1)c^{−2p} (substitute λ = u²) and Γ(y+1) ≤ y^y for y ≥ 1; on {|f−b| ≥ 1}, (log u)^p ≤ (p/2e)^pu² and ∫|f−b|² ≤ (21/20)². The sum is ≤ (Cp)^{2p} for all real p ≥ 1. Correct.
- *Sharpness (proof supplied).* Let f_N, E_N be the example (f_N = Σ_{|k|≤N}ξ_{2k}α_ke(2kθ), Σα_ke(2kθ) = (sin 2πθ)^{2N}, E_N = {ξ_{2k} = 1, |k| ≤ N}×{|θ| ≤ e^{−N}}), κ_1 = 1+2log 2, so μ(E_N) = e^{−κ_1N}. On E_N, |f_N|² ≤ (2πe^{−N})^{4N}, and ‖f_N‖² ≥ 1/(4N+1). For N ≥ 3, 3N² ≥ 4N log 2π+log(4N+1) (true for N = 3: 27 ≥ 24.7; the difference increases), so |f_N|²/‖f_N‖² ≤ e^{−N²} on E_N.
  (i) Let 0 < ν ≤ e^{−3κ_1} and let N ≥ 3 be the largest integer with μ(E_N) ≥ ν. Then log(2/ν) ≤ log 2+κ_1(N+1) ≤ 3.42N, and for E ⊂ E_N with μ(E) = ν, ∫_E|f_N|² ≤ e^{−N²}‖f_N‖² ≤ exp(−log²(2/ν)/12)‖f_N‖². So for *every* small ν the factor exp(C log²(2/ν)) cannot be replaced by exp(c log²(2/ν)) with c < 1/12.
  (ii) For λ > 0 take N = max{3,⌊√(2λ)⌋+1}; f = f_N/‖f_N‖ has |f| ≤ e^{−N²/2} < e^{−λ} on E_N, so μ{|f| < e^{−λ}} ≥ e^{−κ_1(√(2λ)+3)}.
  (iii) For p ≥ 1 take N = 3⌈p⌉: ∫|log|f||^p ≥ e^{−κ_1N}(N²/2)^p ≥ (c'p)^{2p}. ∎

## 4. Attempts to break the statements
1. *Too few good points.* With N = 2n+1 points the argument would give only n good points; 2n+2 is the first number that works with the threshold 4C_0(N−1). With other thresholds one could take N = (1+δ)n+O(1) at the price of a larger C_1. Harmless.
2. *Resonances.* Spectra in an arithmetic progression of difference about 1/t make |q_t(e(tm))| small for a single t. The average over (τ/2,τ) removes this; S1 is uniform in d.
3. *Large τ* (τ ≥ 1): θ = 1 on ℤ∖{0}; S3 then says that all but C_1^nε² of the energy sits on 2n+1 frequencies. No contradiction found.
4. *Small τ, spectrum in {0,…,R}, τR ≪ 1:* ε² is of order (τR)^{2n}, F(Λ) of order (τR)^{4n+2}. Consistent.
5. *Large steps in Case S* (j up to 2log₂(1/x)): the cost e^{O(L²)} is paid by a gain of order L.
6. *b with |b| close to ‖f‖/20, infinite spectrum, N = 1, x close to 1, I(E) = 0:* covered as in `constructor_A.md`.
7. *The earlier paper's expectation* that the loss (Cn)^{4n} "is necessary for general functions in the class Exp" is not contradicted for n frequencies; S3 avoids it by allowing 2n+1.

*Numerical sanity check (evidence only; own code, one niced process, 36 s, scratch file outside the repository).* For n = 1, 2, 3, supports of 7, 9, 10 random integers in [0,60), τ from 0.02 to 1.5, weights chosen by hill climbing to maximize min_ΛF(Λ)/ε², and at every t the *optimal* relation (least eigenvector): 444 cases; the identity N·D_N = Σw(Y)Δ(Y)²F(Y) holds to 1.5·10^{−15}; no violation of S2 or of the mean bound; the largest value of min_ΛF(Λ)/ε² was 0.51, 0.22, 0.07 for n = 1, 2, 3. So S3 holds with a large margin there.

## 5. A shorter form of S4 (optional)
Maximal functions are not needed, because Lemma 7 uses only integrals over whole intervals. Let p = p_i on Ω×J_i. **S4′.** *‖g−p‖_{L²(Q)} ≤ C^ne^Mε.* Proof: the kernel of V_{λ_1}⋯V_{λ_r} on J_i is bounded by u^{r−1}/(r−1)! at distance u, so by Schur's test its norm on L²(J_i) is ≤ (Mτ)^r/r!. Hence ‖φ_k‖_{L²(Ω×J_i)} ≤ (M^r/r!)‖τ^rh_k‖_{L²(Ω×J_i)}; square and sum over i: ‖φ_k‖_{L²(Q)} ≤ e^M(6π)^rε̃. Add ‖g_0‖ ≤ ε̃ and sum over k ≤ 2n+1. ∎ In the proof of Lemma 7 replace M^nΦ by |g−p| and use ∫_{J∩E_ω}|g−p|² ≤ ∫_J|g−p|².

## 6. Wording points for the sheet and the paper
- State S3 and S4 for n ≥ 1 (then C^n absorbs the factors that are polynomial in n).
- In S3 say that the a_k(t) are chosen first, by the Lindelöf argument, and that they are the same for all Z.
- "Sharp" should come with the short proof of §3.6, since the source states only that no exponent below 2 is possible.
- With Theorem S the lines "Still open: the inequality with exponent exactly 2" and all log log factors are to be removed (fix F4 of audit A).

## 7. Consequences for the project's earlier paper (checked against its text)
- "Is κ\* = 2, that is, does (DI₂) hold?" (its Problem `prob:two`): **yes**. "Determine κ\* ∈ [2,3]" (`prob:three`): κ\* = 2, attained.
- Doubling lemma (`prob:DL`): **yes**, trivially: D(ν) ≤ exp(C log²(2/ν)) and D ≥ 1.
- Twisted product sets with the power 2 and random constants (`prob:twisted`): **yes**, since Theorem S has no hypothesis on E. By its Proposition `prop:worstequiv`, the power-2 form of the worst-rotation Turán lemma (`prob:worst`) holds. The *bilinear* forms (exponent log(2/p)·log(2/g)) are not covered and stay open.
- The question about discarding an event of small probability (`prob:discard`) is not touched.
- The heuristics there against a power below 3 for single-scale steps, and the expectation that the loss (Cn)^{4n} is necessary, have to be corrected.

## 8. Points not checked
Novelty of S3 and S4 in the literature on exponential sums (no search made for this audit). Lemmas 1–6 of `constructor_A.md` were re-read only for the way in which Theorem S uses them (see "Independence").
