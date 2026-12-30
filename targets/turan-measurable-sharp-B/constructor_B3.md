Curated by Paata Ivanisvili

# N129, measurable sets: well spread frequencies have a constant smaller than 4

Problem sheet: `problems/N129-sharp-constant-in-tur-n-s-lemma/`. Target (T) (see `constructor_B2.md`). Constructor B, third (short) report, 6:56–7:10 PM PT, 29 December 2026.

**Status: PARTIAL (Theorem E PROVED, unconditional).** If the frequencies are well spread at the scale (n−1)/|I| (no interval of length K_1(n−1)/|I| contains more than a small proportion of them), then for all measurable E ⊂ I with |E| ≤ |I|/2 the inequality of (T) holds with the constant 4 and an exponentially small factor. The proof removes the extreme frequencies one by one. Together with `constructor_B2.md` this leaves, for |E| ≤ |I|/2, only the case |E| > δ_0|I| in which a fixed proportion of the frequencies, but not almost all of them, lies in an interval of length K_1(n−1)/|I|. **Not claimed:** (T) in this remaining case.

## 0. Claims

Notation: n ≥ 2, m = n − 1, H_Λ = span{e^{iλt} : λ ∈ Λ}, Λ ⊂ ℝ, |Λ| = n;

 c(δ) = (1/δ)∫_0^δ −log sin(πv/(4 + 2v)) dv, 0 < δ ≤ 1.

> **Theorem E.** There are absolute constants K_1 ≥ 1, η_1 ∈ (0,1), c_1 > 0 such that the following holds. Let I be a bounded interval, E ⊂ I measurable, 0 < |E| ≤ |I|/2, and suppose that every interval of length K_1m/|I| contains at most max(1, η_1m) points of Λ. Then
>
> sup_I|p| ≤ e^{−c_1m}(4|I|/|E|)^{m} sup_E|p| for all p ∈ H_Λ.
>
> If |E| > |I|/2, the same holds with (4.4|I|/|E|)^m in place of e^{−c_1m}(4|I|/|E|)^m.

> **Proposition E1 (one step).** For every η > 0 there is K(η) with the following property. Let I = [0,1], p = Σ_{j=1}^nc_je^{iλ_jt}, λ_1 < … < λ_n, all c_j ≠ 0, S = λ_n − λ_1 ≥ K(η)m, x ∈ I, p(x) ≠ 0. Then for one of the two choices e ∈ {1, n} the function p̃ = p′ − iλ_ep (a sum with the n − 1 frequencies Λ ∖ {λ_e}) satisfies |p̃(x)| ≥ (S/2)|p(x)| and, for every measurable E ⊂ I, |E| = δ > 0,
>
> (1/δ)∫_E log|p̃| dt ≤ (1/δ)∫_E log|p| dt + log(S/2) + c(δ) + η.

| claim | tag |
|---|---|
| Proposition E1, Theorem E | [proved] (uses Nazarov's lemma with some absolute constant) |
| c(δ) < log(4/δ) for δ ≤ ½, e^{c(1)} = 4.378 | [proved] for δ ≤ ½ (Section 3); value c(1) = 1.4765 [numerical integration] |
| test of the step inequality on random sums (`code_B/spread_step.py`) | [numerical]: left side − right side ≤ −0.8 for n = 3, 5, κ = 20 … 200 |

*Idea.* At a maximum point x of |p| one of the numbers p′(x)/p(x) − iλ_1, p′(x)/p(x) − iλ_n has modulus ≥ S/2. On the other hand |p′/p − iλ_e| ≤ |F| on ℝ, where F is analytic in the upper half-plane, −F has its values in {Im w ≥ S/2}, and −F ≈ iS at height Y ≫ m/S above the line, because log|p| has BMO norm O(m). So harmonic measure gives the sharp distribution function of |F| on I, and one step costs less than the factor 4|I|/|E| if |E| ≤ |I|/2.

## 1. Proof of Proposition E1

C denotes absolute constants.

**(a) The outer function.** By Nazarov's lemma |{t ∈ J : |p(t)| ≤ e^{−s}sup_J|p|}| ≤ 316e^{−s/m}|J| for every interval J; so the mean over J of log sup_J|p| − log|p| is ≤ m(1 + log 316), and log|p| ∈ BMO(ℝ) with norm ≤ Cm. Let 𝒰 be the Poisson extension of log|p| to ℂ_+ = {Im z > 0}, 𝒱 a conjugate function, O = e^{𝒰+i𝒱}. The gradient of the Poisson extension of a BMO function gives

(1.1) |O′/O(ξ + iY)| = |∇𝒰(ξ + iY)| ≤ C_1m/Y (ξ ∈ ℝ, Y > 0).

Let F = O′/O − iS, analytic in ℂ_+.

**(b) Boundary values.** p(z)e^{−iλ_1z} is bounded in ℂ_+ and tends to c_1 ≠ 0 as Im z → ∞, and it is entire; so p e^{−iλ_1z} = γb_+O in ℂ_+, b_+ the Blaschke product of the zeros in ℂ_+, |γ| = 1. In the same way p e^{−iλ_nz} = γ′b_−O_− in the lower half-plane, O_−(z) = conj O(z̄). Let t ∈ ℝ, p(t) ≠ 0, O′/O(t) = A + iB, and σ_± = Σ|Im z_k|/|t − z_k|² ≥ 0, the sum over the zeros z_k in ℂ_+, respectively in ℂ_−. Then b_+′/b_+ = 2iσ_+, b_−′/b_− = −2iσ_−, and

 p′/p = iλ_1 + 2iσ_+ + A + iB = iλ_n − 2iσ_− + A − iB.

So B = S/2 − σ_+ − σ_−, and

(1.2) p′/p − iλ_1 = A + i(S/2 + σ_+ − σ_−), p′/p − iλ_n = A − i(S/2 − σ_+ + σ_−).

Both have modulus ≤ (A² + (S/2 + σ_+ + σ_−)²)^{1/2} = |A + i(B − S)| = |F(t)|. For t = x one of the two imaginary parts has modulus ≥ S/2; choose e accordingly. Then |p̃(x)| ≥ (S/2)|p(x)|, and |p̃/p| ≤ |F| on ℝ.

**(c) −F has values in {Im w ≥ S/2}.** The boundary function v of 𝒱 has the derivative B ≤ S/2 between the real zeros of p and jumps by −π·(multiplicity) at a real zero (O behaves there like (z − t_0)^ν up to a nonvanishing factor); so v(t) − St/2 is nonincreasing. v ∈ BMO, and 𝒱 is the Poisson integral of v. Hence 𝒱(ξ + s + iY) − 𝒱(ξ + iY) ≤ Ss/2 for s > 0, Im(O′/O) = 𝒱_x ≤ S/2 in ℂ_+, and Im(−F) ≥ S/2.

**(d) Harmonic measure.** Let u ≥ S, β = arcsin(S/2u) ∈ (0, π/6], c_u = (u² − S²/4)^{1/2}. For Im w > S/2 let φ_u(w) ∈ (0, π) be the angle under which the segment from −c_u + iS/2 to c_u + iS/2 is seen from w. The function Ψ_u = (π − φ_u)/(π/2 − β) is positive and harmonic in {Im w > S/2}, it is 1 on the arc {|w| = u, Im w > S/2} (inscribed angle π/2 + β), and ≥ 1 for |w| ≥ u. Hence Ψ_u∘(−F) is positive and harmonic in ℂ_+ with boundary values ≥ 1 on A_u := {t : |F(t)| ≥ u}, and the harmonic measure of A_u in ℂ_+ satisfies

(1.3) ω(z_0, A_u) ≤ Ψ_u(−F(z_0)) (z_0 ∈ ℂ_+).

At w = iS: tan(φ_u/2) = 2c_u/S = cot β, so φ_u = π − 2β and Ψ_u(iS) = 4β/(π − 2β).

Let ε ∈ (0, 1/10), Y = ε², K = ε^{−4}, S ≥ Km. By (1.1) |−F(ξ + iY) − iS| ≤ C_1m/Y ≤ C_1ε²S, and Harnack's inequality in {Im w > S/2} gives Ψ_u(−F(ξ + iY)) ≤ (1 + Cε²)Ψ_u(iS). Integrate (1.3) for z_0 = ξ + iY over ξ ∈ [−ε, 1 + ε]. For t ∈ I the Poisson kernel at height Y centred at t has mass ≥ 1 − Y/ε on [−ε, 1 + ε]. So

(1.4) |A_u ∩ I| ≤ (1 + 2ε)(1 + Cε²)(1 − ε)^{−1}Ψ_u(iS) ≤ (1 + Cε)·4β/(π − 2β), u = S/(2 sin β) ≥ S.

**(e) Rearrangement.** Let F^*(v), 0 < v ≤ 1, be the decreasing rearrangement of |F| on I. Let v′ = v/(1 + Cε) and β = πv′/(4 + 2v′) (≤ π/6); then 4β/(π − 2β) = v′, and (1.4) gives F^*(v) ≤ S/(2 sin β). As sin is concave and v′ ↦ v′/(4 + 2v′) is concave, sin(πv′/(4 + 2v′)) ≥ (v′/v)sin(πv/(4 + 2v)). So

 (1/δ)∫_E log|p̃/p| dt ≤ (1/δ)∫_0^δ log F^*(v) dv ≤ log(S/2) + c(δ) + log(1 + Cε). ∎

## 2. Proof of Theorem E

Let I = [0,1], |E| = δ. We may assume that all coefficients of p are ≠ 0 (otherwise Λ becomes smaller; m is kept in the hypothesis and in the conclusion). Let p_0 = p, let x_k ∈ I be a point with |p_k(x_k)| = sup_I|p_k|, and let p_{k+1} be the function p̃ of Proposition E1 for p_k and x = x_k; its coefficients are again ≠ 0. We go on as long as the set Λ_k of the frequencies of p_k has more than max(1, η_1m) points. Then Λ_k does not lie in an interval of length K_1m, so its length S_k is ≥ K_1m ≥ K_1(|Λ_k| − 1), and the proposition applies if K_1 = K(η). With M_k = log sup_I|p_k| − (1/δ)∫_E log|p_k| dt we get

 log sup_I|p_{k+1}| ≥ log|p_{k+1}(x_k)| ≥ log(S_k/2) + log sup_I|p_k|, hence M_k ≤ M_{k+1} + c(δ) + η.

Let p_l be the last function; it has at most m_* + 1 terms, m_* ≤ η_1m, l ≤ m − m_*. By Nazarov's lemma |{t ∈ I : |p_l| ≤ e^{−s}sup_I|p_l|}| ≤ 316e^{−s/m_*}, so M_l ≤ m_*(1 + log(316/δ)) (M_l = 0 if m_* = 0). Since (1/δ)∫_E log|p| ≤ log sup_E|p|,

(2.1) log sup_I|p| ≤ log sup_E|p| + (m − m_*)(c(δ) + η) + m_*(1 + log(316/δ)).

Let δ ≤ ½. By Section 3, c(δ) ≤ log(4/δ) − 0.02. Take η = 0.01. The right side of (2.1) is at most log sup_E|p| + m log(4/δ) − 0.01(m − m_*) + 6m_*, and with η_1 = 10^{−3} this is ≤ log sup_E|p| + m log(4/δ) − 0.003m. For δ > ½ use c(δ) ≤ log(4.379/δ) (Section 3) and a small η, η_1. ∎

## 3. The function c(δ)

Let g(δ) = δlog(4/δ) − δc(δ), g(0+) = 0, β(δ) = πδ/(4 + 2δ). Then g′(δ) = log(4/δ) − 1 + log sin β(δ) and g″(δ) = −1/δ + β′cot β ≤ −1/δ + β′/β = −1/δ + 4/(δ(4 + 2δ)) < 0. So g is concave and g(δ)/δ = log(4/δ) − c(δ) is decreasing. At δ = ½: for 0 < v ≤ ½ we have β ≤ πv/4, β ≤ 0.315, log(β/sin β) ≤ 1.0035β²/6 ≤ 0.1035v² and log(1 + v/2) ≤ v/2 − v²/8 + v³/24; so −log sin β(v) = −log(πv/4) + log(1 + v/2) + log(β/sin β) gives

 c(½) ≤ 2[½(1 − log(π/8)) + 1/16 − 1/192 + 1/1536 + 0.1035/24] ≤ 2.0593 < log 8 − 0.02

(numerically c(½) = 2.0565). So log(4/δ) − c(δ) ≥ 0.02 for δ ≤ ½. For δ ≤ 1, δe^{c(δ)} = 4e^{−g(δ)/δ} is increasing, with the value e^{c(1)} = 4.378 (numerical integration) at δ = 1.

## 4. How this bears on the question of the sheet

Let κ_0, δ_0 be the constants of `constructor_B2.md`. For measurable E ⊂ I and real frequencies the inequality sup_I|p| ≤ e^{o(n)}(4|I|/|E|)^{n−1}sup_E|p| is now known
* if all frequencies lie in an interval of length κ_0(n−1)/|I| (Theorem C, any ratio);
* if |E| ≤ δ_0|I| (Theorem D, any frequencies; conditional on constructor_A.md);
* if |E| ≤ |I|/2 and no interval of length K_1(n−1)/|I| contains more than η_1(n−1) frequencies (Theorem E); here the constant is even smaller than 4.

Open: δ_0|I| < |E|, and at least η_1(n−1) frequencies, but not all, are concentrated at the scale (n−1)/|I|. For the removal of extreme frequencies one needs there, for the remaining part of bounded normalized spread, an inequality for ∫_E log|p| (or for a mean of log|p| with bounded density) with the constant 4; with the Lebesgue mean this is false already for polynomials ((t − t_0)^m, t_0 the centre of an interval E, gives 2e in place of 4).

## 5. Literature

Used: F. Nazarov, Algebra i Analiz 5 (1993), Theorem 1.5; standard facts on BMO, Poisson integrals and Blaschke products. The weak type estimate for p′/p (Nazarov 1993, Lemma 1.6) is the model; the new points are the use of the extreme frequency for which |p′/p − iλ_e| ≥ S/2 and the sharp constant from harmonic measure. Verdict: NEW AS FAR AS WE CAN TELL (searches as in `constructor_B2.md`, Section L).

## 6. Steps an auditor should attack hardest

1. (1.2) and |p′/p − iλ_e| ≤ |F|: signs of σ_± and of B.
2. Part (c): 𝒱 is the Poisson integral of its boundary function v (BMO), and the jumps −π at real zeros.
3. (1.3): Ψ_u ≥ 1 for |w| ≥ u (inscribed angles), F real zeros and boundary values.
4. Theorem E: the inequality M_k ≤ M_{k+1} + c(δ) + η uses only the value of p_{k+1} at the old maximum point x_k.

## 7. Proposed sheet text (LaTeX)

```latex
\item \emph{Well spread frequencies: a constant smaller than $4$.} There are absolute constants $K_1,\eta_1,c_1>0$ such that if $E\subset I$ is measurable, $0<|E|\le|I|/2$, and every
interval of length $K_1(n-1)/|I|$ contains at most $\max(1,\eta_1(n-1))$ of the real numbers $\lambda_1,\dots,\lambda_n$, then
$\sup_I|p|\le e^{-c_1(n-1)}(4|I|/|E|)^{n-1}\sup_E|p|$ for $p(t)=\sum_jc_je^{i\lambda_jt}$. (Remove the extreme frequencies one by one: at a maximum point $x$ of $|p|$ one of the numbers
$p'(x)/p(x)-i\min\lambda_j$, $p'(x)/p(x)-i\max\lambda_j$ has modulus $\ge S/2$, $S$ the spread, while harmonic measure in the half-plane gives
$|\{t\in I:|p'/p-i\lambda_e|>u\}|\le(1+o(1))\,4\beta/(\pi-2\beta)\,|I|$, $\sin\beta=S/(2u)$, if $S|I|/n\to\infty$. So the mean of $\log|p'/p-i\lambda_e|-\log(S/2)$ over $E$ is smaller than
$\log(4|I|/|E|)$.)
```
