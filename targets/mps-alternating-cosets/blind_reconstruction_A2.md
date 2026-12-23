Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of `blind_statements_A2.md` — problem N138, second result

Tuesday 22 December 2026, times in Pacific time. Start 12:34; first version with complete proofs 12:38; read again line by line and completed 12:51–12:54. The statements and the proofs in Sections 1–4 did not change after 12:38. Statements: `blind_statements_A2.md`, md5 ce022b9128e148d1cb57e13d1417af56.

**What I read.** The statement file, the common rules, my own report `blind_reconstruction_A.md` on the first result (called [A] below), and `paper/mps-inequality/main.tex` ([P]). The hints `blind_hints_A2.md` were **not** opened: level 1. No constructor file, audit, sketch or code of the target folder was opened, and not the companion paper that [P] cites as [Iv2].

## Verdict

| Claim | Verdict | Remarks |
|---|---|---|
| Theorem 2 | **VALID** | complete proof in Sections 1–3 |
| Corollary 3 | **VALID** | Section 4, with η = min{θ, 1−θ} |

No correction of the statements is necessary.

## 0. Idea

After a translation λ_j = n_j+δ_j with distinct integers n_j ≥ 1 and |δ_j| ≤ η/2 < ¼. By Kadec's theorem the exponentials with these frequencies, completed by the missing integers, form a Riesz basis of L²(I). So for every dyadic block Λ_j the interpolation problem ∫_Ie_λF⁰ = u_λ/λ on Λ_j, = 0 at all other frequencies, has a solution with ‖F⁰‖₂ ≤ C2^{−j/2}. But F⁰ need not be bounded, and it has no decay at high frequencies. This is repaired by a change of the frequencies on the **negative** half-line only, where Λ has no points: the Fourier transform of F⁰ is multiplied by D(x)/D(2^{j+1}), where D is an explicit quotient of Gamma functions that decreases like x^{−2} for x > 2^j. The poles of D are negative integers; they are cancelled by the zeros of the generating function. Now the construction of McGehee, Pigno and Smith applies as in [A]. There is no leakage at all between different blocks.

## 1. Reduction

e_x(t) = e(xt), I = [−½,½], ℓ = η/2 < ¼. C and c denote positive constants that depend only on ℓ.

Let the residues lie in the image of [a,a+η]. Multiplication of the sum by e(−(a+ℓ+p)t), p ∈ ℤ, changes neither side of the inequality. So we may assume λ_j = n_j+δ_j with n_j ∈ ℤ, |δ_j| ≤ ℓ and n_1 = 1. Since n_{j+1}−n_j ≥ 1−2ℓ > ½, the integers n_j are strictly increasing. For n ∈ ℤ let μ_n = λ_j if n = n_j, and μ_n = n for all other n. So

 (1.1) |μ_n−n| ≤ ℓ for all n; μ_n = n for n ≤ 0 and for all but finitely many n; Λ ⊂ {μ_n : n ≥ 1}.

As λ_j ≤ λ_1+Qj ≤ (Q+2)j, we have 1/j ≤ (Q+2)/λ_j. So it suffices to prove Σ_{λ∈Λ}|a_λ|/λ ≤ C∫_I|f| for f = Σ_{λ∈Λ}a_λe_λ.

> **Lemma 2.** There are j₀ and C₁, depending only on ℓ, with the following property. Let μ_n be real numbers with (1.1), let j ≥ j₀, N = 2^j, 𝓡 = {n : N ≤ μ_n < 2N}, and let |u_n| ≤ 1 for n ∈ 𝓡. There is F ∈ L^∞(I) such that E(x) = ∫_IF(t)e(xt)dt satisfies:
> (a) ‖F‖_∞ ≤ C₁ and ‖F‖₂ ≤ C₁N^{−1/2};
> (b) E(μ_n) = u_n/μ_n for n ∈ 𝓡, and E(μ_n) = 0 for all n ≥ 1 with n ∉ 𝓡;
> (c) Σ_{k≥0}|E(x+k)|² ≤ C₁²N^{−1}(N/x)⁴ for all real x ≥ 2N.

## 2. Theorem 2 from Lemma 2

This is the argument of [A], Section 2, and it is simpler, because there is no leakage. Let u_λ = ā_λ/|a_λ| (u_λ = 1 if a_λ = 0, and u_n = 0 if μ_n ∉ Λ). For j ≥ j₀ let F_j, E_j be the functions of Lemma 2, if Λ has points in [2^j,2^{j+1}), and F_j = 0 otherwise. All sums are finite. For 0 < ε ≤ 1/C₁ let

 G_j = exp(−ε(Σ_{l>j}|F_l|)^♮), T = Σ_jF_jG_j on I,

where ψ^♮ = ψ̂(0)+2Σ_{k≥1}ψ̂(k)e_k for real 1-periodic ψ. As in [A]: |T| ≤ 2/ε; G_j−1 = Σ_{k≥0}g_{j,k}e_k with (Σ_k|g_{j,k}|²)^{1/2} ≤ 4εC₁2^{−j/2}.

Let λ ∈ Λ, λ ≥ 2^{j₀}. By (b), Σ_jE_j(λ) = u_λ/λ. So

 |∫_Ie_λT−u_λ/λ| = |Σ_jΣ_{k≥0}g_{j,k}E_j(λ+k)| ≤ Σ_j4εC₁2^{−j/2}(Σ_{k≥0}|E_j(λ+k)|²)^{1/2}.

The numbers E_j(λ+k), k ∈ ℤ, are the Fourier coefficients of e_λF_j ∈ L²(I). So by (a) the terms with 2^j > λ/2 are at most 4εC₁²2^{−j}, together at most 16εC₁²/λ. By (c) the terms with 2^j ≤ λ/2 are at most 4εC₁²2^{−j}(2^j/λ)² = 4εC₁²2^j/λ², together at most 4εC₁²/λ. We take ε = min{1/C₁,1/(40C₁²)}. Then |∫_Ie_λT−u_λ/λ| ≤ 1/(2λ) for all λ ∈ Λ with λ ≥ 2^{j₀}.

Λ has at most 2^{j₀}+1 elements λ < 2^{j₀}; for them |∫_Ie_λT| ≤ 2/ε, |a_λ| ≤ 2∫_I|f| by Ingham's inequality, and λ ≥ λ_1 ≥ ¾. Hence

 (2/ε)∫_I|f| ≥ Re∫_IfT ≥ ½Σ_{λ≥2^{j₀}}|a_λ|/λ − (2^{j₀}+1)(4/ε)∫_I|f|,

and Σ_{λ<2^{j₀}}|a_λ|/λ ≤ 3(2^{j₀}+1)∫_I|f|. This proves Theorem 2. ∎

## 3. Proof of Lemma 2

**3.1. Kadec's theorem.** Let κ = 1−cos πℓ+sin πℓ < 1. By Kadec's theorem the functions e_{μ_n}, n ∈ ℤ, form a Riesz basis of L²(I), and ‖Σc_ne_{μ_n}‖₂ ≥ (1−κ)‖c‖_{ℓ²}. Let B = {n : μ_n ≠ n}, a finite set of positive integers, and

 P(ζ) = Π_{n∈B}(ζ−μ_n)/(ζ−n), S₀(ζ) = P(ζ)sin πζ.

S₀ is an entire function of exponential type π, bounded on ℝ and real there. Its zeros are simple, namely the numbers μ_n, n ∈ ℤ. For finitely supported v = (v_n) let

 E⁰[v](ζ) = Σ_nv_nS₀(ζ)/(S₀′(μ_n)(ζ−μ_n)).

This function is entire of exponential type at most π and O(1/|x|) on ℝ. By the theorem of Paley and Wiener E⁰[v](x) = ∫_IF⁰[v]e_x with F⁰[v] ∈ L²(I). We have E⁰[v](μ_n) = v_n for all n ∈ ℤ. For finite sums g = Σc_ne_{μ_n} this gives |∫_IF⁰[v]g| = |Σc_nv_n| ≤ (1−κ)^{−1}‖g‖₂‖v‖_{ℓ²}. These g are dense in L²(I). Hence, with Parseval's identity for e_τF⁰[v],

 (3.1) Σ_{k∈ℤ}|E⁰[v](τ+k)|² = ‖F⁰[v]‖₂² ≤ C‖v‖²_{ℓ²} for all τ ∈ ℝ.

**3.2. A pointwise bound on the left.** *If v is supported on 𝓡, then |E⁰[v](x)| ≤ CN^{−1/2}‖v‖_{ℓ²} for all x ∈ X₀ := (½+ℤ)∩[−5N,−N].*

*Proof.* For x < 0 we have P(x) > 0, and |P′(x)/P(x)| = |Σ_{n∈B}(μ_n−n)/((x−μ_n)(x−n))| ≤ ¼Σ_{n≥1}(|x|+n−¼)^{−2} ≤ 1/|x| for x ≤ −1. So P(x) ≤ 5P(x′) for x, x′ ∈ [−5N,−N]. On X₀ we have |S₀| = P. Let A = Σ_{n∈𝓡}S₀′(μ_n)^{−2}. We apply (3.1) with τ = ½ to v_n = 1/S₀′(μ_n), n ∈ 𝓡. Then ‖v‖² = A, and all terms of the sum E⁰[v](x)/S₀(x) = −Σ_{n∈𝓡}S₀′(μ_n)^{−2}/(μ_n−x) have the same sign, so |E⁰[v](x)| ≥ P(x)A/(7N) for x ∈ X₀. As X₀ has more than N elements, N·(P(x₀)A/(35N))² ≤ CA for every x₀ ∈ X₀, that is, P(x₀)²A ≤ CN. For arbitrary v supported on 𝓡 we get, as μ_n−x₀ ≥ 2N,

 |E⁰[v](x₀)| ≤ P(x₀)Σ_{n∈𝓡}|v_n|/(|S₀′(μ_n)|·2N) ≤ P(x₀)A^{1/2}‖v‖_{ℓ²}/(2N) ≤ CN^{−1/2}‖v‖_{ℓ²}. ∎

**3.3. The decay factor.** Let N ≥ 32. Choose ν_8 < … < ν_1 in [−4N,−2N] with ν_a ∈ −¼(a−1)+ℤ and mutual distances ≥ N/8, and let Z be the function of [A], 3.2, with (ξ₁,…,ξ_8) = (ν_8,…,ν_1) and b_1 = … = b_8 = ¼. (Z = π·polynomial/(Γ(1−ν_8+¼+ζ)Γ(ν_1−ζ)).) By [A], 3.2, 3.3, Z is entire of exponential type π, and the integers n ≥ ν_1 are its zeros in [ν_1,∞), all of them simple. By [A], (3.3), Z(x) = ±D(x)sin πx for x ≥ ν_1 with a constant sign and

 D(x) = Π_{a=1}^8g(x−ν_a), g(y) = Γ(1+y)/Γ(5/4+y), (1+y)^{−1/4} ≤ g(y) ≤ 2(1+y)^{−1/4} for y ≥ 0.

g is decreasing, because Γ′/Γ is increasing. We define D(ζ) = ±Z(ζ)/sin πζ for all ζ; the poles of D are integers less than ν_1. Let D_* = D(2N). For x ≥ 0, 1+x−ν_a lies between 1+x+2N and 1+x+4N, so D_* ≥ (7N)^{−2} and

 (3.2) 0 < D(x) ≤ CD_* for x ≥ 0, D(x) ≤ CD_*(N/x)² for x ≥ N.

For x ∈ ½+ℤ, x < 0, [A], (3.4) gives |D(x)| = |Z(x)| ≤ CΠ_a(1+|x−ν_a|)^{−1/4}. Hence for these x

 (3.3) |D(x)| ≤ CD_* if x ≥ −N, |D(x)| ≤ CD_*(N/|x|)² if x ≤ −5N, |D(x)|² ≤ CD_*²(1+Σ_a(N/(1+|x−ν_a|))^{1/2}) if x ∈ X₀.

(For x ∈ X₀ at most one of the factors N/(1+|x−ν_a|) is larger than 16.) In particular Σ_{x∈½+ℤ}|D(x)|² ≤ CD_*²N.

**3.4. The function F.** Let w_n = (u_n/μ_n)·D_*/D(μ_n) for n ∈ 𝓡 and w_n = 0 otherwise. As D is decreasing, D(μ_n) ≥ D_* and |w_n| ≤ 1/N, so ‖w‖²_{ℓ²} ≤ 2/N. Let

 E(ζ) = (D(ζ)/D_*)·E⁰[w](ζ) = Σ_{n∈𝓡}(u_n/μ_n)·D(ζ)S₀(ζ)/(D(μ_n)S₀′(μ_n)(ζ−μ_n)).

Here DS₀ = ±ZP. Since Z vanishes at all integers n ≥ ν_1, in particular on B, the function ZP is entire. So E is entire, of exponential type at most π, and E(x) = O(|x|^{−3}) for |x| → ∞ on ℝ by [A], (3.4). By the theorem of Paley and Wiener E(x) = ∫_IFe_x with F ∈ L²(I). D is finite at the points μ_n, n ≥ 1. So (b) follows from E⁰[w](μ_n) = w_n.

*Proof of (a).* We use the points x ∈ ½+ℤ. By Parseval's identity ‖F‖₂² = Σ_x|E(x)|². The x ∉ X₀ contribute at most CΣ_x|E⁰[w](x)|² ≤ C‖w‖² ≤ C/N, by (3.2), (3.3), (3.1). For x ∈ X₀ we have |E⁰[w](x)| ≤ CN^{−1/2}‖w‖ ≤ C/N by 3.2, so by (3.3) these x contribute at most (C/N²)Σ_{x∈X₀}(1+Σ_a(N/(1+|x−ν_a|))^{1/2}) ≤ C/N. By the Cauchy–Schwarz inequality

 ‖F‖_∞ ≤ Σ_x|E(x)| ≤ (Σ_x|D(x)/D_*|²)^{1/2}(Σ_x|E⁰[w](x)|²)^{1/2} ≤ (CN)^{1/2}(C/N)^{1/2} = C.

*Proof of (c).* Let x ≥ 2N. As D is decreasing on [0,∞), by (3.2) and (3.1)

 Σ_{k≥0}|E(x+k)|² ≤ (D(x)/D_*)²Σ_{k∈ℤ}|E⁰[w](x+k)|² ≤ C(N/x)⁴/N. ∎

This proves Lemma 2 and Theorem 2.

## 4. Corollary 3

The residues of Λ ⊂ ℤ∪(θ+ℤ) are 0 and θ. They lie in an arc of length η = min{θ,1−θ} < ½. Theorem 2 gives the inequality with c(θ,Q) = c(η,Q). ∎

## 5. Special cases and remarks

1. *η = 0* is the case of one coset of ℤ, a consequence of the theorem of McGehee, Pigno and Smith. The theorem of Nazarov for lengths > 1 does not apply for η > 0, because the gaps may be 1.
2. *Where η < ½ is used:* only in Kadec's theorem, that is, in (3.1). For η → ½ its constant κ tends to 1, and the constant of the proof tends to 0. This agrees with the remark in the statement file that the lower L² bound can fail for η ≥ ½. (In [A] the gap 3/2 is allowed, but there the changes of the coset are lacunary, and other interpolating functions are used.)
3. *The density condition* is used only to replace the weights 1/j by 1/λ_j. Without it the proof gives the inequality with the weights 1/(λ_j−λ_1+1).
4. *The 1-separation* is used only for the distinctness of the integers n_j and for Ingham's inequality. **It can be dropped** (one reader so far): *for 0 ≤ ℓ < ¼ there is C(ℓ) with Σ_j|a_j|/λ_j ≤ C(ℓ)∫_I|Σ_ja_je(λ_jt)|dt for all λ_j = n_j+δ_j with distinct integers n_j ≥ 1 and |δ_j| ≤ ℓ.* In Section 2 only the frequencies λ < 2^{j₀} need another argument. Take N = 2^{j₀} in 3.4 and replace 𝓡 by {n ≥ 1 : μ_n < 2N} and w by a unit vector. D is positive and at least D_* at these μ_n, and |D(x)|/D_* ≤ C(N)(1+|x|)^{−2} on ½+ℤ. So the same formula gives F with ‖F‖_∞ ≤ C(N), E(μ_n) = D(μ_n)/D_* ≥ 1 for one n ∈ 𝓡 and E(μ_l) = 0 for all other l ≥ 1. Hence |a_λ| ≤ |∫_IfF| ≤ C(N)∫_I|f| for λ = μ_n.
5. *Relation to [P].* Corollary 3 answers Question 9.4(a) of [P] for θ ≠ ½ and for sets with λ_j−λ_1 ≤ Qj, with a constant that depends on Q. Theorem 2 with Q = G answers Question 9.4(b) (all gaps at most G) for the sets whose residues lie in an arc of length η < ½. In both cases the number and the length of the runs are arbitrary.
6. *What the proof really needs* is a Riesz basis {e_{μ_n}} of L²(I) with μ_n = n for n ≤ 0 and with bounded μ_n−n. So other theorems on Riesz bases of exponentials could replace Kadec's theorem. I have not carried this out.

## 6. Numerical tests (evidence only; no proof uses them)

`code_blind_A/kadec_dual.py`, `kadec_dual.txt` (my code folder for the first result; one process). ℓ = 0.1, 0.2, 0.24; δ_n random, a step ±ℓ in the middle of the block, or two residues ±ℓ with random runs.
1. *Lemma 2, one block,* N = 64, 256, 512, three phase patterns: N^{1/2}‖F‖₂ and ‖F‖_∞ do not depend on N; the largest values are 6.89, 6.95, 6.96 and 10.07, 10.06, 10.06 (ℓ = 0.24, a step in the bad direction). The errors in (b) are at most 2·10⁻⁴ (quadrature).
2. *All blocks from 2⁴ to 2^J,* J = 7, 8, 9, 10, alternating phases: Σ_jE_j(λ) = u_λ/λ up to 2·10⁻⁴, so there is no leakage; with εC₁ = 0.1 the largest relative error of T is between 0.07 and 0.15 and sup|T| is between 4.8 and 6.5. As a control, outer functions with the frequencies −k in place of k give errors that grow with J, from 0.27 to 0.69.

## 7. Literature (searched after the proofs were written down, 12:44–12:46)

The search is the one of [A], Section 8 (14 queries on arXiv, among them Kadec's theorem and Riesz bases of exponentials together with L¹ norms and Hardy's inequality, and one web search). No text from an older copy of this repository appeared. I found no statement like Theorem 2 or Corollary 3; the case of the length 1 is called open in arXiv:2311.17714 and arXiv:2409.07093. Known tools: Kadec's theorem (1964), the theorem of Paley and Wiener, the construction of McGehee, Pigno and Smith (1981). The combination, in particular the decay factor from frequencies on the free half-line, is *new as far as I can tell*.

## 8. Summary

**Theorem 2: VALID. Corollary 3: VALID.** No correction. **Route:** (1) λ_j = n_j+δ_j with |δ_j| ≤ η/2 < ¼, weights 1/λ_j; (2) Kadec's theorem solves the interpolation problem of each dyadic block exactly at all frequencies, with the L² bound C2^{−j/2}; (3) multiplication of the transform by D(x)/D(2^{j+1}), a change of the frequencies on the negative half-line only, gives ‖F_j‖_∞ ≤ C and the decay (2^j/x)² without any leakage; the pointwise bound 3.2 on the negative half-line, which is needed near the singular points of D, follows from Kadec's theorem itself; (4) the outer functions of McGehee, Pigno and Smith, as in [A]; (5) Ingham's inequality for boundedly many small frequencies.
