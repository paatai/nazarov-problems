Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of `blind_statements_A.md` — problem N138, `mps-alternating-cosets`

Tuesday 22 December 2026, times in Pacific time. Start 11:58; complete proof found 12:09; first version of this file 12:14; after an interruption by other tasks read again line by line and completed 12:45–12:54. The statements and the proofs in Sections 1–5 did not change after 12:14, except for one corrected section number in a reference. Statements: `blind_statements_A.md`, md5 96c1f1f88c7281dbef6b6f6762251876.

**What I read.** The statement file, the common rules, and `paper/mps-inequality/main.tex` (md5 619ac8a62f85a515aa32962bdaf48f16), called [P] below. The hints were **not** opened: everything here is level 1. No other file of the target folder and nothing in `targets/mps-critical-length` was opened, and I did not open the companion paper that [P] cites as [Iv2]. *Disclosure:* between the first and the final version, at 12:34, I was given the statement file of the second result (`blind_statements_A2.md`); it had no influence on this report.

## Verdict

| Claim | Verdict | Remarks |
|---|---|---|
| Theorem 1 | **VALID** | complete proof in Sections 1–4 |
| Corollary 2 | **VALID** | Section 5, with Q = 2, κ = 1 |

No correction of the statements is necessary. Nazarov's inequality for lengths > 1 is not used; Ingham's inequality is used only for boundedly many small frequencies.

## 0. Idea

1. By the density hypothesis 1/rank is comparable to 1/λ (after a translation with λ₁ = 1), and the first elements α_i of the runs grow geometrically. So the claim is a Hardy inequality with weights 1/λ, and in every range [A^{−1}N, AN] there are only boundedly many places where the coset changes.
2. For each dyadic block Λ_j = Λ ∩ [2^j,2^{j+1}) and arbitrary phases there is a function F_j on I that solves the interpolation problem ∫_I e_λF_j = u_λ/λ on Λ_j and = 0 on the neighbouring blocks **exactly**, although the L² lower bound fails. The reason: only bounded data (not ℓ² data) have to be interpolated. F_j is given by a Lagrange formula with an explicit entire function S of type π, a polynomial divided by two Gamma functions. At a change of coset with the gap 1+β it behaves like |x−α|^{−β}. If β > ¼, one more zero is put into the gap; this changes the exponent to 1−β. So all exponents that matter lie in [−¼, ¾), where bounded data are harmless. β = ½ is not special.
3. The functions F_j satisfy ‖F_j‖_∞ ≤ C, ‖F_j‖₂ ≤ C2^{−j/2} and decay fast above the frequency 2^j. This is all that the construction of McGehee, Pigno and Smith needs: T = ΣF_jG_j with outer functions G_j is bounded, and the errors are O(η)/λ. The number of runs does not enter.

## 1. Reduction

e_λ(t) = e(λt), I = [−½,½]. C, c > 0 denote constants that may change from line to line; it is always said on what they depend.

Multiplication of the sum by e(−(λ₁−1)t) changes neither side, so let λ₁ = 1. Let α_i = min Γ_i, so α_1 = 1 and α_i = λ_{r_i}. The elements of Γ_{i−1} are at most α_i−1. Let β_i ∈ [0,1) be the number with α_i−1−β_i ∈ α_{i−1}+ℤ (2 ≤ i ≤ s). Let

 Γ̃_i = {α_i, α_i+1, …, α_{i+1}−1−β_{i+1}} for i < s, Γ̃_s = {α_s, α_s+1, …, λ_N}, Λ̃ = ⋃Γ̃_i.

Then Γ_i ⊂ Γ̃_i, and Λ̃ is finite and 1-separated; its gaps are 1 inside of the Γ̃_i and 1+β_i at the **junctions** α_2 < … < α_s. We put a_λ = 0 for λ ∈ Λ̃∖Λ.

*The junctions are lacunary.* For 2 ≤ i < s, α_{i+1}−α_i ≥ r_{i+1}−r_i ≥ κr_i, and α_i = 1+(λ_{r_i}−λ_1) ≤ 1+Qr_i ≤ (Q+1)r_i. So α_{i+1} ≥ (1+κ′)α_i with κ′ = κ/(Q+1).

*The weights.* If λ = λ_j, then λ ≤ 1+Qj ≤ (Q+1)j, so 1/j ≤ (Q+1)/λ.

Hence Theorem 1 follows from the next theorem, applied with κ′ in place of κ.

> **Theorem 1′.** Let 0 < κ ≤ 1. There is C(κ) such that Σ_{λ∈Λ̃}|a_λ|/λ ≤ C(κ)∫_I|Σ_{λ∈Λ̃}a_λe_λ| for all a and for every finite Λ̃ ⊂ [1,∞) as above, with min Λ̃ = 1 and junctions α_2 < … < α_s with α_{i+1} ≥ (1+κ)α_i for 2 ≤ i < s.

## 2. The main lemma, and Theorem 1′ from it

Let Λ_j = Λ̃∩[2^j,2^{j+1}).

> **Lemma 1.** Let 0 < κ ≤ 1. There are j₀ and C₁, depending only on κ, such that for every Λ̃ as in Theorem 1′, every j ≥ j₀ and all complex u_λ with |u_λ| ≤ 1 (λ ∈ Λ_j) there is F ∈ L^∞(I) with the following properties. Let E(x) = ∫_IF(t)e(xt)dt for x ∈ ℝ.
> (a) ‖F‖_∞ ≤ C₁ and ‖F‖₂ ≤ C₁2^{−j/2}.
> (b) E(λ) = u_λ/λ for λ ∈ Λ_j, and E(λ) = 0 for all λ ∈ Λ̃∖Λ_j with 2^{j−16} ≤ λ < 2^{j+16}.
> (c) |E(x)| ≤ ⅛2^{−j} for 1 ≤ x < 2^{j−16}, and |E(x)| ≤ (1/(8x))(2^j/x)² for all real x ≥ 2^{j+16}.

**Proof of Theorem 1′.** Let f = Σa_λe_λ, u_λ = ā_λ/|a_λ| (u_λ = 1 if a_λ = 0). For j ≥ j₀ with Λ_j ≠ ∅ let F_j, E_j be as in Lemma 1; for the other j let F_j = 0. All sums over j are finite. We regard functions on I as 1-periodic functions.

*Outer functions.* For a bounded real ψ ≥ 0 on 𝕋 let ψ^♮ = ψ̂(0)+2Σ_{k≥1}ψ̂(k)e_k. Then Re ψ^♮ = ψ and ‖ψ^♮‖₂ ≤ √2‖ψ‖₂, and exp(−ψ^♮) ∈ H^∞(𝕋) (only frequencies k ≥ 0) with modulus e^{−ψ} (see [P], Section 6.1). As |1−e^{−w}| ≤ |w| for Re w ≥ 0, ‖exp(−ψ^♮)−1‖₂ ≤ √2‖ψ‖₂. Let 0 < η ≤ 1/C₁ and

 G_j = exp(−η(Σ_{l>j}|F_l|)^♮), T = Σ_jF_jG_j on I.

So G_j−1 = Σ_{k≥0}g_{j,k}e_k in L², (Σ_k|g_{j,k}|²)^{1/2} = ‖G_j−1‖₂ ≤ √2ηC₁Σ_{l>j}2^{−l/2} ≤ 4ηC₁2^{−j/2}.

*T is bounded.* Let s_j = Σ_{l≥j}|F_l|. For 0 ≤ v ≤ C₁, by concavity, v ≤ C₁(1−e^{−ηC₁})^{−1}(1−e^{−ηv}) ≤ (2/η)(1−e^{−ηv}). So |T| ≤ Σ_j|F_j|e^{−ηs_{j+1}} ≤ (2/η)Σ_j(e^{−ηs_{j+1}}−e^{−ηs_j}) ≤ 2/η.

*Pairings.* Let λ ∈ Λ̃, λ ≥ 2^{j₀}. By (b), (c), with 2^{j(λ)} ≤ λ < 2^{j(λ)+1},

 |Σ_jE_j(λ)−u_λ/λ| ≤ Σ_{2^j>2^{16}λ}⅛2^{−j}+Σ_{2^j≤2^{−16}λ}(1/(8λ))(2^j/λ)² ≤ 1/(4λ).

Next, ∫_Ie_λF_j(G_j−1) = Σ_{k≥0}g_{j,k}E_j(λ+k), so its modulus is at most 4ηC₁2^{−j/2}(Σ_{k≥0}|E_j(λ+k)|²)^{1/2}. The numbers E_j(λ+k), k ∈ ℤ, are the Fourier coefficients of e_λF_j ∈ L²(I). So for 2^j > 2^{−16}λ this is at most 4ηC₁2^{−j/2}‖F_j‖₂ ≤ 4ηC₁²2^{−j}, and the sum over these j is at most 2^{20}ηC₁²/λ. If 2^j ≤ 2^{−16}λ, then by (c) Σ_{k≥0}|E_j(λ+k)|² ≤ 2^{4j}Σ_{k≥0}(λ+k)^{−6} ≤ 2·2^{4j}λ^{−5}, so the modulus is at most 8ηC₁2^{3j/2}λ^{−5/2} = (8ηC₁/λ)(2^j/λ)^{3/2}, and the sum over these j is at most 8ηC₁/λ. Together

 |∫_Ie_λT−u_λ/λ| ≤ 1/(4λ)+C(C₁)η/λ ≤ 1/(2λ) (λ ∈ Λ̃, λ ≥ 2^{j₀}),

if η = η(C₁) is small. η depends only on κ.

*Conclusion.* At most 2^{j₀} elements of Λ̃ are smaller than 2^{j₀}, and |a_λ| ≤ 2∫_I|f| by Ingham's inequality. So

 (2/η)∫_I|f| ≥ Re∫_IfT ≥ Σ_{λ≥2^{j₀}}|a_λ|/(2λ) − Σ_{λ<2^{j₀}}|a_λ|·(2/η) ≥ ½Σ_{λ≥2^{j₀}}|a_λ|/λ − (2^{j₀+2}/η)∫_I|f|,

and Σ_{λ<2^{j₀}}|a_λ|/λ ≤ 2^{j₀+1}∫_I|f|. ∎

## 3. The interpolating function

**3.1. Gamma quotients.** For 0 ≤ b < 1 let g_b(y) = Γ(1+y)/Γ(1+b+y) for y > −1 and h_b(y) = Γ(y−b)/Γ(y) for y > b. The logarithmic convexity of Γ gives, for x > 0 and 0 ≤ s ≤ 1, x(x+s)^{s−1} ≤ Γ(x+s)/Γ(x) ≤ x^s (Wendel). Hence

 (3.1) (1+y)^{−b} ≤ g_b(y) ≤ 2(1+y)^{−b} (y ≥ 0), (1+y)^{−b} ≤ h_b(y) ≤ 3(1+y)^{−b} (y ≥ 1+b).

[g_b(y) ≤ (1+y)^{−b}((1+b+y)/(1+y))^{1−b}; h_b(y) ≤ y^{1−b}/(y−b), and (1+y)^by^{1−b}/(y−b) ≤ (1+y)/(y−b) ≤ 2+b.] Since Γ′/Γ has the derivative Σ_{k≥0}(z+k)^{−2} ≤ 2/z for z ≥ 1,

 (3.2) |g_b′/g_b| ≤ 2/(1+y) (y ≥ 0), |h_b′/h_b| ≤ 2/(y−b) ≤ 6/(1+y) (y ≥ 1+b).

**3.2. The function Z.** Let ξ₁ < … < ξ_n be real, b_1,…,b_n ∈ [0,1), ξ_l−ξ_{l−1} ≥ 4 and R_{l−1} := ξ_l−b_l−ξ_{l−1} ∈ ℤ for 2 ≤ l ≤ n. Let

 Z(ζ) = π·Π_{l=1}^{n−1}Π_{r=0}^{R_l−1}(ξ_l+r−ζ) / (Γ(1−ξ₁+b_1+ζ)Γ(ξ_n−ζ)).

Z is entire, and its zeros are simple: ξ₁−b_1−1−r (r ≥ 0), ξ_l+r (0 ≤ r < R_l, l < n), ξ_n+r (r ≥ 0). By the functional equation and the reflection formula of Γ,

 Z(ζ) = ±sin π(ζ−ξ₁+b_1)·Π_{l=1}^nΓ(ξ_l−b_l−ζ)/Γ(ξ_l−ζ).

Put ξ_0 = −∞, ξ_{n+1} = ∞, D_0 = (−∞,ξ₁−1−b_1], D_k = [ξ_k,ξ_{k+1}−1−b_{k+1}] for 1 ≤ k < n, D_n = [ξ_n,∞). For 1 ≤ k ≤ n the zeros of Z in [ξ_k,ξ_{k+1}) are the points of (ξ_k+ℤ)∩D_k. For ξ_k ≤ x < ξ_{k+1}−b_{k+1}

 (3.3) Z(x) = ±sin π(x−ξ_k)·Π_{l≤k}g_{b_l}(x−ξ_l)·Π_{l>k}h_{b_l}(ξ_l−x),

where the sign depends only on k (for k = 0 replace sin π(x−ξ_0) by sin π(x−ξ₁+b_1)). Indeed, by the reflection formula Γ(−b−y)/Γ(−y) = (sin πy/sin π(y+b))g_b(y) for y = x−ξ_l ≥ 0, and sin π(x−ξ_l+b_l) = ±sin π(x−ξ_{l−1}); the sines cancel successively.

 (3.4) |Z(x)| ≤ C_a·2^{#{l:ξ_l≤x}}·3^{#{l:ξ_l>x}}·Π_l(1+|x−ξ_l|)^{−b_l} for all x ∈ ℝ, with an absolute constant C_a.

Let ξ_k ≤ x < ξ_{k+1}. If k = n or y := ξ_{k+1}−x ≥ 2, this is (3.3) with (3.1). Let 0 < y < 2 and b = b_{k+1}. Then |sin π(x−ξ_k)| = |sin π(y−b)|, and |sin π(y−b)Γ(y−b)/Γ(y)| = π/|Γ(y)Γ(1+b−y)| is bounded, because 1/Γ is bounded on [−1,2]. The other factors are as before.

**3.3. The points at the scale N = 2^j.** Let n₀ = n₀(κ) be an integer that is at least 1+32/log₂(1+κ). So at most n₀ junctions lie in the *window* [2^{−16}N,2^{16}N); let them be α_{p+1} < … < α_q (perhaps none; then p is the index with α_p < 2^{−16}N maximal, or p = 1). Then Λ̃∩[2^{−16}N,2^{16}N) ⊂ Γ̃_p∪…∪Γ̃_q. Let m ≥ 32 be an integer that depends only on κ and is chosen in 3.4, and M = 8(m+n₀).

Choose ν_M < … < ν_1 in [−4N,−2N] with ν_a ∈ α_p−¼(a−1)+ℤ and mutual distances ≥ N/M; this is possible for N ≥ M. Let (ξ₁,…,ξ_n) = (ν_M,…,ν_1,α_{p+1},…,α_q), with b = ¼ at every ν_a and b = β_i at α_i. The conditions of 3.2 hold for large N: ν_a−¼−ν_{a+1} ∈ ℤ, α_{p+1}−β_{p+1}−ν_1 ∈ ℤ since both α_{p+1}−β_{p+1} and ν_1 are in α_p+ℤ, and α_{i+1}−β_{i+1}−α_i ∈ ℤ. All |ξ_l| ≤ 2^{16}N, and

 (3.5) |ξ_l−ξ_{l′}| ≥ c₀N for l ≠ l′, c₀ = min{2^{−16}κ,1/M}.

We take j₀ so large that c₀2^{j₀} ≥ 4. By 3.2 all points of Λ̃ in the window are zeros of Z: for α_i in the window Γ̃_i is the set of zeros in the D_k that begins with α_i, and below α_{p+1} the zeros in [ν_1,α_{p+1}) are ν_1+r.

*Exponents.* We say that α_i is *near* if α_i ∈ [N/2,4N]. Let 𝓔 be the set of the l for which ξ_l is an α_i that is not near, or a near α_i with β_i > ¼. Let σ_l = 1−b_l for l ∈ 𝓔 and σ_l = −b_l otherwise. So σ_l = −¼ at the ν_a, σ_l ∈ (0,1] at the α_i that are not near, and σ_l ∈ [−¼,¾) at the near α_i. Let

 S(ζ) = Z(ζ)ζ^mΠ_{l∈𝓔}(ζ−ξ_l+½), Ω(x) = |x/N|^mΠ_l((1+|x−ξ_l|)/N)^{σ_l}, D = m+Σσ_l.

The additional zeros ξ_l−½ lie in the gaps (ξ_l−1−b_l,ξ_l). For x ∈ ⋃D_k we have ¼(1+|x−ξ_l|) ≤ |x−ξ_l+½| ≤ 1+|x−ξ_l|; the upper bound holds for all real x. With (3.4), (3.3), (3.1) we get for all real x and all μ ∈ Λ_j

 (3.6) |S(x)| ≤ C_a3^nN^DΩ(x), for x ≥ 0 even |S(x)| ≤ C_a2^M3^{n₀}N^DΩ(x); |S′(μ)| ≥ π4^{−n₀}N^DΩ(μ).

Define E(ζ) = Σ_{μ∈Λ_j}(u_μ/μ)·S(ζ)/(S′(μ)(ζ−μ)). This is an entire function. Since the zeros are simple, (b) holds. By Stirling's formula log|Z(ζ)| ≤ π|Im ζ|+O(log|ζ|) for |ζ| → ∞ outside of two small sectors about the real axis, and by the Phragmén–Lindelöf principle in these sectors Z, S and E have exponential type at most π. By (3.6) and Σσ_l ≤ −M/4+n₀, |E(x)| = O(|x|^{−1−(m+n₀)}) for |x| → ∞. So E ∈ L²(ℝ), and by the theorem of Paley and Wiener E(x) = ∫_IF(t)e(xt)dt with F ∈ L²(I).

**3.4. Proof of (c), and the choice of m.** In this step C(κ) depends only on κ, not on m. For x ≥ 0 and μ ∈ Λ_j, by (3.6), |S(x)/S′(μ)| ≤ C(κ)2^MΩ(x)/Ω(μ), and

 Ω(x)/Ω(μ) = (x/μ)^m·Π_{a≤M}((1+μ−ν_a)/(1+x−ν_a))^{1/4}·Π_{p<i≤q}((1+|x−α_i|)/(1+|μ−α_i|))^{σ_i}.

Let P(μ) = Π(8N/(1+|μ−α_i|))^{3/4} over the near α_i with σ_i ≥ 0. The near junctions have distances ≥ κN/2. So for each μ at most one factor exceeds (32/κ)^{3/4}, and Σ_{μ∈Λ_j}P(μ) ≤ C(κ)N, because Λ_j is 1-separated.

*Let 1 ≤ x < 2^{−16}N.* The first factor is at most (x/N)^m, the second at most ((1+4N)/(1+2N))^{M/4} ≤ 2^{M/4}. In the third product the factor is at most 2 if α_i > 4N, at most 1 if α_i < N/2, at most 2 if α_i is near and σ_i < 0, and at most (8N/(1+|μ−α_i|))^{3/4} otherwise. As μ ≥ N and |x−μ| ≥ N/2,

 |E(x)| ≤ C(κ)2^{5M/4}(x/N)^m·(2/N²)·Σ_μP(μ) ≤ C(κ)2^{10(m+n₀)}2^{−16m}/N ≤ C(κ)2^{10n₀}2^{−6m}/N.

*Let x ≥ 2^{16}N.* The first factor is at most (x/N)^m, the second at most (8N/x)^{M/4} = (8N/x)^{2(m+n₀)}. In the third product the factor is at most 4x/N if α_i is not near, at most 1 if α_i is near and σ_i < 0, and at most (x/N)(8N/(1+|μ−α_i|))^{3/4} otherwise. As |x−μ| ≥ x/2,

 |E(x)| ≤ C(κ)2^{8(m+n₀)}(x/N)^{m+n₀}4^{n₀}(8N/x)^{2(m+n₀)}·(2/(Nx))·Σ_μP(μ) ≤ (C(κ)4^{n₀}/x)(2^{14}N/x)^{m+n₀} ≤ (C(κ)4^{n₀}/x)(N/x)^{(m+n₀)/8},

since 2^{14} ≤ (x/N)^{7/8}. Here N/x ≤ 2^{−16}. So (c) holds if m = m(κ) is large enough. We fix such an m. From now on constants C, c may depend on m, M and c₀, that is, on κ only.

**3.5. Proof of (a).** *Sampling.* For every τ ∈ ℝ the numbers E(τ+k), k ∈ ℤ, are the Fourier coefficients of e_τF on I. So ‖F‖₂² = Σ_k|E(τ+k)|² and ‖F‖_∞ ≤ Σ_k|E(τ+k)|. Let X be the set of all x ∈ ℝ whose distance from ξ_l+ℤ is at least 1/(4n) for every l. X is 1-periodic and |X∩[0,1)| ≥ ½. We average over τ ∈ X∩[0,1):

 (3.7) ‖F‖₂² ≤ 2∫_X|E|², ‖F‖_∞ ≤ 2∫_X|E|.

If x ∈ X and μ ∈ Λ_j, then |x−μ| ≥ 1/(4n), so 1/|x−μ| ≤ C/(1+|x−μ|).

*Large |x|.* As in 3.4, Σ_{μ∈Λ_j}1/Ω(μ) ≤ CN. If |x| ≥ 2^{17}N, then |x|/2 ≤ |x−ξ_l| ≤ 2|x|, so Ω(x) ≤ C(|x|/N)^{m−M/4+n₀} = C(|x|/N)^{−(m+n₀)} and |E(x)| ≤ (C/|x|)(N/|x|)^{m+n₀} ≤ CN/x². These x contribute at most C/N to ∫|E|² and at most C to ∫|E|. So by (3.7) and the Cauchy–Schwarz inequality (a) follows from

 (3.8) ∫_{X,|x|<2^{17}N}|E(x)|²dx ≤ C/N.

*Decomposition.* Let d(x) = min{N,1+min_l|x−ξ_l|}. This function is 1-Lipschitz, 1 ≤ d ≤ N. Let

 Θ(x) = (1/N)Σ(1+Ω(x)/Ω(μ))/(1+|x−μ|), sum over the μ ∈ Λ_j with 1+|x−μ| ≥ ¼d(μ).

Let x ∈ X, |x| < 2^{17}N. *If x ∉ ⋃D_k*, then |x−ξ_{k+1}| < 2 for some k, d(μ) ≤ 1+|μ−ξ_{k+1}| ≤ 3+|x−μ| for all μ, and |E(x)| ≤ CΘ(x) by (3.6). *Let x ∈ D_k.* If μ ∈ Λ_j∖D_k, then a point ξ_l lies between x and μ, or is one of them. So d(μ) ≤ 1+|x−μ|, and these μ contribute at most CΘ(x). For μ ∈ Λ_j∩D_k we have by (3.3)

 S(x)/(S′(μ)(x−μ)) = (A(x)/A(μ))·sin π(x−μ)/(π(x−μ)), A(x) = x^mΠ_{l∈𝓔}(x−ξ_l+½)Π_{l≤k}g_{b_l}(x−ξ_l)Π_{l>k}h_{b_l}(ξ_l−x),

because μ−ξ_k ∈ ℤ. We write A(x)/A(μ) = 1+(A(x)/A(μ)−1).

 – The terms with 1 add up to Σ^{(k)}(x) = Σ_{μ∈Λ_j∩D_k}(u_μ/μ)sin π(x−μ)/(π(x−μ)). The functions sin π(x−μ)/(π(x−μ)), μ ∈ ξ_k+ℤ, are orthonormal in L²(ℝ). So Σ_k∫_ℝ|Σ^{(k)}|² ≤ Σ_{μ∈Λ_j}μ^{−2} ≤ 2/N.
 – If |x−μ| > ½d(μ), the term with A(x)/A(μ)−1 is at most C(1+Ω(x)/Ω(μ))/(N(1+|x−μ|)); it is contained in CΘ(x).
 – Let |x−μ| ≤ ½d(μ). The segment between x and μ lies in D_k, there all points v satisfy v ≥ N/2 and d(v) ≥ ½d(μ), and by (3.2) |A′/A|(v) ≤ C(Σ_l1/(1+|v−ξ_l|)+1/N) ≤ C/d(μ). So |A(x)/A(μ)−1| ≤ C|x−μ|/d(μ), and the term is at most C/(Nd(μ)). For these μ we have d(μ) ≤ 2d(x), d(x) ≤ 2d(μ) and |x−μ| ≤ d(x), so there are at most 3d(x) of them. Together they contribute at most C/N.

Hence |E(x)| ≤ |Σ^{(k)}(x)|+C/N+CΘ(x), and (3.8) follows from

 (3.9) Θ(x) ≤ (C/N)(1+Σ_l(N/(1+|x−ξ_l|))^{1/4}) for |x| < 2^{17}N,

because the integral of the square of the right side over |x| < 2^{17}N is at most C/N.

*Proof of (3.9).* By (3.5) at most one of the numbers 1+|x−ξ_l| is less than ½c₀N. Since σ_l ≥ −¼, Ω(x) ≤ C(1+Σ_l(N/(1+|x−ξ_l|))^{1/4}) for |x| < 2^{17}N.

(i) The μ with d(μ) ≥ ¼c₀N: here Ω(μ) ≥ c and 1+|x−μ| ≥ cN. They contribute at most (C/N)(1+Ω(x)).

(ii) The μ with d(μ) < ¼c₀N: here d(μ) = 1+|μ−ξ_l| =: s for one l, and ξ_l is a near junction, because N ≤ μ < 2N. So σ := σ_l ∈ [−¼,¾) and Ω(μ) ≥ c(s/N)^σ. We fix l; there are at most n₀ possibilities. Let r = 1+|x−ξ_l|. From 1+|x−μ| ≥ ¼s and 1+|x−μ| ≥ r−s we get 1+|x−μ| ≥ (r+s)/10. In every interval [i,i+1), i ≥ 1, there are at most 4 of the numbers s.

If r ≤ ½c₀N, then Ω(x) ≤ C(r/N)^σ. The contribution is at most (C/N)Σ_{1≤i≤N}(1+(r/i)^σ)/(r+i). If σ ≥ 0, the terms with i ≤ r add up to at most CΣ_{i≤r}(r/i)^{3/4}/r ≤ C and those with i > r to at most C(1+log(N/r)). If σ < 0, the terms with i ≤ r add up to at most C and those with i > r to at most CΣ_{i≤N}(i/r)^{1/4}/i ≤ C(N/r)^{1/4}. In all cases the contribution is at most (C/N)(N/r)^{1/4}.

If r > ½c₀N, then 1+|x−μ| ≥ cN and 1/Ω(μ) ≤ C(N/s)^{3/4}. The contribution is at most (C/N²)Σ_{i≤N}(1+Ω(x)(N/i)^{3/4}) ≤ (C/N)(1+Ω(x)). ∎

This proves Lemma 1, Theorem 1′ and Theorem 1.

## 4. Where the hypotheses are used

- *Lacunary junctions:* for the bound n₀ of the number of junctions in a window and for the separation (3.5). This is the only place where the number of runs could enter.
- *Density:* only in Section 1, to replace the weights 1/j by 1/λ. Theorem 1′ holds without it.
- *1-separation:* β_i ≥ 0 is needed for the 1-separation of Λ̃. The exponent at a junction matters only modulo 1.

## 5. Corollary 2

Let Γ_i = θ_i+{2^i,…,2^{i+1}−2}, 1 ≤ i ≤ m. The gap between Γ_i and Γ_{i+1} is 2+θ_{i+1}−θ_i > 1. The set Γ_i has 2^i−1 elements, so r_i = 1+Σ_{l<i}(2^l−1) = 2^i−i, and r_{i+1} = 2^{i+1}−i−1 = 2r_i+i−1 ≥ 2r_i. If λ_j ∈ Γ_i, then j ≥ r_i and λ_j−λ_1 = θ_i−θ_1+2^i+(j−r_i)−2 < 2^i+j−r_i−1 = j+i−1 ≤ 2j, because i−1 ≤ 2^i−i ≤ j. So Theorem 1 applies with Q = 2 and κ = 1. ∎

## 6. Special cases, sharpness, remarks

1. *Not trivial.* Ingham's inequality gives only the factor 1/log N. The number of runs may be of the order log N, so the bound 1/(260.1k) for k runs in [P], Corollary E, is not better.
2. *One or two runs.* For s ≤ 2 the lacunarity condition is empty, and the position of the single junction is arbitrary. This is in agreement with Theorem A of [P].
3. *The gap 3/2.* For β = ½ the lower L² bound fails: near a junction α the inverse weight is |μ−α|^{−1/2}, and Σ|μ−α|^{−1} over a block diverges like log N. For bounded data only the ℓ¹ norm of the inverse weight near α and the L² norm of the weight matter, and both are harmless. So there is no contradiction with the remark at the end of the statement file.
4. *Dependence on κ.* The constant of the proof tends to 0 for κ → 0. This cannot be avoided by this method, and I do not claim more: a bound that is uniform in κ would answer the question of Nazarov for all 1-separated sets of positive density, because the runs may be single points.
5. *Slightly more than stated* (contained in the proof). (a) Theorem 1′: without the density condition the inequality holds with the weights 1/(λ_j−λ_1+1), if the first elements α_i of the runs satisfy α_{i+1}−λ_1+1 ≥ (1+κ)(α_i−λ_1+1) for i ≥ 2. (b) In (c) of Lemma 1 the factor ⅛ can be replaced by any ε > 0.
6. *Relation to [P].* Corollary 2 answers Question 9.2 of [P] (dyadic twists) positively. The dual function has the form asked for in Question 9.3 there, except that its pieces F_j are not the pieces f_j of McGehee, Pigno and Smith.

## 7. Numerical tests (evidence only; no proof uses them)

`code_blind_A/`, one process. The parameters are much smaller than in the proof.
1. `one_scale.py`: Lemma 1 for one block and one junction at 1.4N, β ∈ {0.05, 0.25, 0.26, 0.5, 0.75, 0.95}, N = 64, 256, 1024, 4096, four phase patterns. The interpolation is exact up to the quadrature error (≤ 10⁻⁴). The numbers N^{1/2}‖F‖₂ and ‖F‖_∞ do not grow with N; for β = ½ and the worst phases they are 11.4, 11.9, 12.2, 12.4 and 10.6, 11.0, 11.2, 11.3. With two near and four far junctions they are of the order 6·10³, again independent of N.
2. `window_dual.py`: the whole function T for the sets of Corollary 2 with 6 to 12 blocks, F_j from the junctions in [2^{j−3},2^{j+3}) only.
   For θ_i alternating between 0 and ½ and the worst of four phase patterns, C₁ = max_j‖F_j‖_∞ is 137, 141, 145 for 8, 10, 12 blocks, the linear leakage λ|Σ_jE_j(λ)−u_λ/λ| is at most 0.22, and for small η the total relative error of T is at most 0.21. So the errors do not grow with the number of blocks. For random θ_i the leakage is at most 0.35. There C₁ depends strongly on the shifts (up to 1.4·10⁴), but only on the window: for periodic sequences of shifts the norms ‖F_j‖_∞ repeat with the period (`local_window.py`; for the shifts 0, 0.37, 0, 0.37, … they are 7192, 7073, 7438 for j = 4, 6, 8).
3. `all_junctions.py`: as 2, but with all junctions in every F_j; there is no linear leakage, and the error of T is proportional to η (for 9 blocks and θ_i alternating 0, ½: 0.430, 0.100, 0.026 for ηC₁ = 0.5, 0.1, 0.02).
4. *Control.* If the outer functions G_j are built with the frequencies −k in place of k, the error grows with the number of blocks. (A first version of my test had this error; the comparison with the bound in Section 2 showed it. The proof has the right sign.)

## 8. Literature (searched after the proofs were written down, 12:44–12:46)

arXiv (14 queries: Littlewood problem and McGehee–Pigno–Smith inequality for real frequencies, non-harmonic series and L¹ norms, Ingham's inequality, Hardy's inequality for exponential sums, Kadec's theorem with L¹, interpolation in Paley–Wiener spaces) and one web search. No text from an older copy of this repository appeared.
- I found no statement like Theorem 1 or Corollary 2. Jaming and Saba (arXiv:2311.17714) and Jaming, Kellay, Saba and Wang (arXiv:2409.07093) state that the case of the length 1 is open.
- Known tools: the construction of McGehee, Pigno and Smith (1981), Ingham's inequality (1950), Lagrange interpolation with power weights in Paley–Wiener spaces. That bounded data can be interpolated across a gap 3/2 by functions with good L² and L^∞ bounds, and the combination with outer functions, I have not found; *new as far as I can tell*.

## 9. Summary

**Theorem 1: VALID. Corollary 2: VALID.** No correction. **Route:** (1) by density the weights are 1/λ and the junctions are lacunary; (2) for each dyadic block an explicit entire function of type π (polynomial over two Gamma functions, one additional zero in a gap 1+β with β > ¼, auxiliary zeros on the negative half-line for the decay) solves the interpolation problem for bounded data exactly on 32 neighbouring dyadic blocks, with ‖F_j‖_∞ ≤ C and ‖F_j‖₂ ≤ C2^{−j/2} and with small leakage elsewhere; (3) T = ΣF_jG_j with the outer functions of McGehee, Pigno and Smith is bounded, and its errors are at most 1/(2λ); (4) Ingham's inequality for the boundedly many small frequencies.
