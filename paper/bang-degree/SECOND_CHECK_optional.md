Curated by Paata Ivanisvili

# Second check of the optional additions, paper/bang-degree

Tuesday, 22 December 2026, 04:02–04:20 PT. The checker is the author of the draft; the additions are due to the two paper auditors, except Section 4.
Checked files: `code_audit1/optional_1.diff` (md5 4cd9024f1ddf1c4657b191705bc69c9e), `code_audit1/optional_2.diff` (md5 5f35e06c809c8a0238587ee8eafe26d6), `code_audit2/optional.diff` (md5 d41918dc58765c47e875c8de9bceba8b). Numbers of statements are those of the final paper.

| Addition | Source | Result | In the paper |
|---|---|---|---|
| Theorem 1.2 for all weights, exponent 𝔫_f+1, constant 200, with the new Lemmas 3.1 and 3.2 | audit 1, `optional_1.diff` | **VALID** | yes |
| Theorem 1.5 and Remark 5.5 for all weights | audit 1, `optional_1.diff` | **VALID** | yes |
| Theorem 1.4 for every compact G that contains the closed r-neighbourhood | audit 1, `optional_2.diff` | **VALID** | yes |
| Theorem 1.2 for I = [0,1] with the constant 128e in place of 200 | Section 4 below, own proof | second proof for I = [0,1] | no |
| ‖f‖_E ≥ (\|E\|/96e)^{3(𝔫_f+1)} for all weights | audit 2, (O1) | **VALID**; third proof of a bound for all weights | no (weaker exponent) |
| exponent 2max(𝔫_f,1) for regular weights | audit 2, (O2) | not checked in full, contained in the new Theorem 1.2 for 𝔫_f ≥ 1 | no |

So the new Theorem 1.2 has one proof with a complete check for all intervals, and two further independent proofs of bounds with an absolute constant for I = [0,1].

## 1. Theorem 1.2 (audit 1): every line derived again

**Lemma 3.1 with the parameter t.** B(j) = (1/A(j)−t)^{−1} = A(j)/(1−tA(j)), so A = (1−tA)B ≤ B, B is nondecreasing, h_{i−1}−h_i = 1/(eB(i)).
- Ψ_j(0) = Ψ_j(h_N) = e^{−(N−j)}, so the hypothesis is v_j(0) ≤ tA(j+1)·e^{−1}Ψ_j(0). With (3.3) and (3.1): v_j(h) ≤ [tA(j+1)+A(j+1)/B(j+1)]e^{−1}Ψ_j(h) = e^{−1}Ψ_j(h). Correct.
- Start: B(N)h = x/e ≤ e^{x−2}. Correct.
- Step on [0,h_{j+1}]: (e^{−1}Ψ_j)′ = B(i)Ψ_j = B(i)e^{−1}Ψ_{j+1} ≥ B(j+2)v_{j+1}; the integral is at most r·e^{−1}(Ψ_j(h)−Ψ_j(0)). At h_{j+1} the value is at most r·e^{−2}. Correct.
- Step on [h_{j+1},h_j]: v_{j+1}(h_{j+1}+s/(eB(j+1))) ≤ e^{−1}+A(j+2)s/(eB(j+1)) ≤ e^{−1}(1+s/r). This uses (3.1) for j+1 ≤ N−1 and v_{j+2} ≤ 1. For x ≥ (e−1)r, G = ex+r(1−(e−1)²/2) ≤ ex ≤ e^x. For 0 < x ≤ (e−1)r, G = r+x+x²/(2r) is convex in r; the values at both ends are at most e^x. Correct.

**Lemma 3.2.** δ_j = tA(j+1)e^{j−N−1} < 1, because tA(j+1) ≤ tA(N) < 1. The functions v_j satisfy (3.1): if τ_j > h′, both sides start from δ_j; if τ_j ≤ h′, the integral starts at s₀ = max(h,τ_j), and |f^{(j)}(ψ(s₀))| ≤ M_jv_j(h) in both cases. The integrand is at most M_{j+1}v_{j+1}(u), because u ≥ τ_j ≥ τ_{j+1}. As H ≥ τ_0, |f(ψ(H))| ≤ v_0(H). For H = 0 the claim follows from (3.4) with j = 0, because tA(1)e^{−N−1} ≤ e^{−k}. Correct.

**Proof of Theorem 1.2.** a = |I|, λ = |E|/a, ν = 𝔫_f+1, K = ⌊log(1/‖f‖)⌋ < ν, Σ_{K<j≤ν}1/A(j) ≥ e.
- *Step 1.* t = |E|/(4ν). From e ≤ (ν−K)/A(K+1) we get A(K+1) ≤ ν/e < 2ν ≤ 1/(2t), because |E| ≤ 1. So N exists, N ≥ K+1, and tA(N) ≤ ½ < 1. The terms with N < j ≤ ν are less than 2t. Σ_{K<j≤N}(1/A(j)−t) ≥ e−2t(ν−N)−t(N−K) ≥ e−2νt, and 2νt/e = |E|/(2e) ≤ |E|/4. Correct.
- *Step 2.* The part of [x_*,1] outside [x_*,x_*+1−|E|/4] has length at most |E|/4−x_* or 0. So |E′| ≥ |E|/2−|E|/4. All points x_i lie in E ⊂ I, so |x−x_m| ≤ a on [x_1,x_N]. (4.3): Σ_i|Q′(x_i)|^{−1} ≤ (8e/|E|)^{N−1}, C(N−1,j) ≤ 2^{N−1}, and (a/|E|)^{N−1} = λ^{−(N−1)}. Correct. Rolle's theorem for the N zeros of f−P gives ξ_0 = x_1 ≤ ξ_1 ≤ … ≤ ξ_{N−1} ≤ x_N.
- *Step 3.* x_* ≤ x_1, so the path passes all ξ_j before it ends at x_*, and H ≤ 1−|E|/4. By (4.2) the length condition of Lemma 3.2 holds with k = K+1 ≤ N. The conclusion |f(x_*)| ≤ e^{−(K+1)} contradicts log(1/‖f‖) < K+1. So (3.4) fails for some j < N, and M_{j+1}a^{j+1}/(j+1)! ≤ (a/t)e^{N+1−j}(j!/(j+1)!)(16e/λ)^{N−1}ε with a/t = 4ν/λ. Correct.
- *End.* Lemma 4.1 with n = j (for j = 0: |f(x)−f(y)| ≤ M_1a). (16e)^{ν−1}·5νe^{ν+1} = (5ν/16)(16e²)^ν. 5ν/16 ≤ e^{ν/2}, because νe^{−ν/2} ≤ 2/e. 16e^{5/2} = 194.92 < 200. Powers of 1/λ: at most ν. Correct.

**Remark after Theorem 1.2.** A(1) = 1/e, f = (1−x)/e+η: log(1/‖f‖) < 1 and 1/A(1) = e, so 𝔫_f = 0. ‖f‖/‖f‖_E → 1/s as η → 0. So the exponent is at least 1. Correct.

**Comparison with the source.** Theorem B there has the exponent 2𝔫_f and Γ = 4e^{4+γ(2𝔫_f)} ≥ 4e⁴ = 218.39 > 200. For 𝔫_f ≥ 1, 𝔫_f+1 ≤ 2𝔫_f. So (1.8) of the source holds as printed for 1 ≤ 𝔫_f < ∞. Correct.

## 2. Theorem 1.5 and Remark 5.5 (audit 1)

- τ_f = 800^{−(𝔫_f+1)}. If |E_f| ≥ 1/3, then ‖f‖ ≤ 600^{𝔫_f+1}τ_f‖f‖ < ‖f‖. log(1/‖fg‖) ≤ (𝔫_f+𝔫_g+2)(1+log 800), 1+log 800 = 7.685 < 8. In the Cauchy classes Lemma 2.1(5) with α = 1/r, θ = 2e. Correct.
- Remark 5.5: 200/ρ ≤ 200(1+2A(1))/ν and 𝔫_h ≤ N_A(ν). So log(1/‖W‖) ≤ (N_A(ν)+1)log(C/ν)+log(1/ν)+2log(1/ν)+log 4. Correct.

## 3. Theorem 1.4 for compact G (audit 1, optional_2)

The proof uses only that the closed disc of radius r about x ∈ [0,1] lies in G and that ‖f‖_G = 1. Correct.

## 4. A second proof for I = [0,1] (own)

**Theorem R.** Let A be any weight, f ∈ 𝒞_A, f ≢ 0, 𝔫_f < ∞, and let E ⊂ [0,1] be measurable, |E| > 0. Then ‖f‖ ≤ (128e/|E|)^{𝔫_f+1}‖f‖_E.

**Proof.** Let s = |E|, N = 𝔫_f+1, l = log(1/‖f‖), K = ⌊l⌋, τ = ‖f‖_E. By Lemma 2.1(1),(3), K < N and S_A(l,N) ≥ e. We may replace E by the closed set {x : |f(x)| ≤ τ}; this only increases |E|. Let |f(x_*)| = ‖f‖. If x_* ∈ E, then ‖f‖ ≤ τ. So let x_* ∉ E. By reflection we may assume that E₊ = E∩[x_*,1] has |E₊| ≥ s/2.

*Interpolation.* Let 1 ≤ i ≤ N. As in the proof of Lemma 4.1, applied to the points x ∈ E₊ with |E₊∩[x_*,x]| ≤ ½|E₊|, there are points x₁ < … < x_i in E₊ with x_{k+1}−x_k ≥ s/(4(i−1)) and x_i ≤ 1−s/4 (for i = 1 take x₁ = min E₊). Let P be the polynomial of degree at most i−1 with P(x_k) = f(x_k). As in that proof, ‖P‖ ≤ (8e/s)^{i−1}τ and ‖f−P‖ ≤ M_i/i!.

*Case 1: M_i ≤ ½·i!·‖f‖ for some i with 1 ≤ i < N.* Then ‖f‖ ≤ ‖P‖+½‖f‖, so ‖f‖ ≤ 2(8e/s)^{i−1}τ.

*Case 2: M_i > ½·i!·‖f‖ for all i with 1 ≤ i < N.* Take i = N and put δ = 16^{N−1}‖P‖. We show δ > (s/32)‖f‖. Then ‖f‖ < (32/s)(128e/s)^{N−1}τ, which proves the theorem.

By V. A. Markov's inequality and (6.1), ‖P^{(j)}‖ ≤ 2^jT_d^{(j)}(1)‖P‖ ≤ j!·4^j·C(d+j,2j)·‖P‖ ≤ j!·16^d·‖P‖ = j!δ for 0 ≤ j ≤ d := N−1 (for d = 0 this is trivial). Suppose that δ ≤ (s/32)‖f‖. Let g = f−P. Then
- |g| ≤ ‖f‖+δ on [0,1];
- for 1 ≤ j < N, |g^{(j)}| ≤ M_j+j!δ ≤ M_j+(s/32)·j!·‖f‖ < (1+s/16)M_j;
- for j ≥ N, g^{(j)} = f^{(j)}.

Let A′ = (1+s/16)²A.
- If ‖f‖ < ½, put G = (1+s/16)g. Then |G| ≤ (17/16)(½+1/64) < 1 and |G^{(j)}| ≤ (1+s/16)²M_j for j ≥ 1; so G ∈ 𝒞_{A′}. Moreover |G(x_*)| ≥ (1+s/16)(1−s/32)‖f‖ ≥ ‖f‖.
- If ‖f‖ ≥ ½, then K = 0. Put G = g/(1+δ); then G ∈ 𝒞_{A′} and |G(x_*)| ≥ (‖f‖−δ)/(1+δ) ≥ ½·(31/32)/(33/32) > e^{−1}.

In both cases G(x_*) ≠ 0 and k := ⌊log(1/|G(x_*)|)⌋ ≤ K. G vanishes at x₁,…,x_N, and these points lie in J = [x_*,x_N], |J| ≤ 1−s/4. The point x_* is an end-point of J. Lemma 3.4 for the weight A′ gives (1+s/16)^{−2}S_A(l,N) ≤ Σ_{k<j≤N}1/A′(j) < e|J| ≤ e(1−s/4). So S_A(l,N) < e(1−s/4)(1+s/16)² ≤ e, because log(1−s/4)+2log(1+s/16) ≤ −s/8. This contradicts S_A(l,N) ≥ e. ∎

## 5. (O1) of audit 2

Every line derived again: the gaps σ/(8N); N^{N−1}/(N−1)! ≤ e^N; Bernstein–Walsh with 3+2√2 < 6 and Cauchy's estimates on discs of radius 1; Step 2 (lower bound for M_j/j! by the Remez inequality for the Taylor polynomial); |G(x_*)| ≥ (1−4θ/3)‖f‖; the factor λ = e^{min(l,s)} and e^s(1−s) ≤ 1; the final constant. The statement is right. The mechanism (f−P is a function of a slightly larger class with N zeros on one side of the maximum) is that of Section 4; the proof in Section 1 is different.

## 6. An earlier form of `optional_1.diff`

The version of 03:55 PT (md5 e076ef6a57182fad8346324a171df122; regular weights, exponent max(1,⌈(1+η)𝔫_f⌉), constant C(γ,η)) was also checked and is right. It has a better exponent than Theorem 1.2 only if η𝔫_f < 1, and then only for regular weights. It is not used.

## 7. Tests (evidence only)

- `code_audit1/remez_checks.py` was run again: all assertions hold.
- Own test for I = [0,1]: 20,640 pairs (f,E), polynomials f, minimal weights and weights with jumps, E a sublevel set: no violation.
- Own test for intervals I of length 10^{−3} to 1: 70,864 pairs with E a sublevel set in I, zeros clustered in I, minimal weights with random jumps up to 10⁴: no violation; the largest constant that was needed in place of 200 was 1.12.
