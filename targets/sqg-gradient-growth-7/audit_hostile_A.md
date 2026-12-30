Curated by Paata Ivanisvili

# N165 (gradient growth for the critical SQG equation), target sqg-gradient-growth-7: hostile audit

Text: `n165_A7_audit_version.tex` = `targets/sqg-gradient-growth-7/proof_A.tex`, md5 c21b921b956a8ccd98573608d59ad23e (14 pages). Started: Wednesday 30 December 2026, 00:58 PT. I have not opened any blind reconstruction.

**Verdict: VALID.** Theorem 1.1 and Theorem 7.1 (every α < 1, torus and plane) are proved. I read every line, derived every estimate again and found no gap. Nothing has to be fixed for the proof; Section 4 has one remark for the integrator and five cosmetic points, each with its complete text. Finished: 01:29 PT.

*Correction:* a version of this file saved at about 01:21 PT listed a wrong issue ("B^{(0)} is not defined"; it is defined in Lemma 5.2) and had unchecked sentences in Sections 4–7. They are corrected here.

## 1. Claims
| Claim | Verdict |
|---|---|
| Theorem 1.1: datum odd in x₁, ‖Θ_0‖_∞ ≤ 1, ‖∇Θ_0‖_∞ ≤ Cℓ, gradient ≥ κ^{−1+3ε} before the time Cℓ | VALID (the proof gives cκ^{−1+2ε}, and ‖∇Θ_0‖_∞ ≤ C log D = O(log ℓ)) |
| Theorem 7.1: G_𝕋(M), G_ℝ(M) ≥ c_αM^α for every α < 1 | VALID |
| Remark after Theorem 7.1 (exponent 1 is the limit of one compression) | VALID as a remark: at the maximum of \|∇θ\| the nonlinear maximum principle (Constantin–Vicol) gives −\|∇θ\|³/(CM) against S\|∇θ\|² |

## 2. Table: step – what I checked – result
| Step | Checked | Result |
|---|---|---|
| Section 1, kernels (1.2) | subordination constants; k(z) = 1/(2π\|z\|³), 2/(πx₁) for the half-plane (Λ sgn = 2/(πx)); killing rate of (0,D) ≥ that of the half-line; decay e^{−c\|x−y\|/D} for odd functions | correct |
| (1.3) ⇒ ‖u‖_∞ ≤ Cℓ | oddness of the free kernel for \|x−y\| < κ, ∫_κ^D dr/r | correct. If (1.3) fails, the theorem is trivial |
| Prop. 2.1, existence | F ≤ 1 non-decreasing, positive Dirichlet kernel of Q ⇒ ψ_n decreasing; w_E ≥ c′A ≥ 2 on E (quarter disc at the corners), F(w_E) ≥ 1_E, so ψ_n ≥ w_E: the limit is not 0 | correct |
| (a) | ∂₁S = 2δ on Q′, ∂₁ψ_{n+1} = Λ^{−1}(F′(ψ_n)∂₁ψ_n) with the Dirichlet kernel of Q′ (odd in x₂ and about x₁ = ±D/2) | correct |
| (b), gradient | N ≤ C(1+log(ND)) | correct |
| (c) | normal derivatives of positive kernels; ∫_{−A}^{A} ∂₂Θ_* = 2 for y₁ ∈ [A,2A], ∫_{−A}^{A} ∂₁Θ_* = 2 for y₂ ∈ [A,2A]; φ_*′(0) = U₀′(0) = σ ≥ c, absolute | correct |
| (d) | Θ_* = 0 within c/log D; near O the kernel g^o is O(\|y\|^{−3}) for \|y\| ≥ 8 (two odd reflections), so all constants are absolute there | correct |
| Lemma 2.2 | {ψ_∞ < 2} ⊂ {min(x₁,D−x₁) ≤ C/log D}, there e ≥ c log D > 1 | correct; needs D large, which holds since D = ⌊ℓ⁸⌋ |
| Lemma 2.3 | identity ∫qfΛf = ∫qef² + ¼∬(q+q′)(f−f′)²k^− + ½∫f²∫(q−q′)k^−; second difference ≤ CDμ²q; e ≥ c/D absorbs it for μ = c′/D | correct |
| Periodic background (2.2) | ψ_*(x₁+D,·) = −ψ_*; the gluing at x₂ = ±D₂/2 is consistent with (2.1); D₂/4 ≥ D³ and D₂/(4D²) = κ^{−ε}/(4D) ≥ κ^{−ε/2} | correct |
| Leaves (3.1) | ordering by (a) and Lemma 2.2 (no gap between ψ_∞ and lim ψ_n^∞); ΛΨ ≥ F(Ψ) on the segments from ψ_{n+1}^∞ to ψ_n^∞ and for (λ−1)ψ_0^∞, λ ≥ 2; onto ℝ because ψ_0^∞ > 0 on H | correct |
| Lemma 3.1, pair inequality (3.2) | own derivation, D1 below; also for negative or mixed signs of ν, μ | correct |
| Lemma 3.1, integration | both sides O(\|x−y\|^{3/2}), kernel \|x−y\|^{−3}: convergent; separation of the two terms: truncated integrals of ψ_0^∞ (gradient log-singular at x₁ = 0) are ≤ C log²(1/x₁), so dominated convergence applies | correct |
| Lemma 3.1, weight | (ϱh−ϱ′h′) = ϱ̄(h−h′)+½(ϱ−ϱ′)(h+h′); R = ∫ϱhΛh+2∫ϱhΛψ_*−R₁−R₂; \|E_λ\|, \|R₂\| ≤ ℓ^C D₃^{−1}, \|R₁\| ≤ CDD₃^{−2} | correct |
| Prop. 3.2, (3.4), (3.5) | Γ = Φ* on [−1,1]; r is 1-strongly convex in θ, also at the end points and at the kink θ = 0; 𝒜 ≥ ½z₁²+J_ϱ(h) | correct |
| (3.6) growth of 𝒜 | 𝒜′ = ∫ϱ(Γ′(Θ)−ψ)Θ_t−½∫Θ_t𝒞ζ; transport = ∫r(Θ,ψ)u·∇ϱ; dissipation: Γ′(Θ)ΛΘ ≥ ΛΓ(Θ), ∫\|Λϱ\| ≤ C, commutators ≤ ℓ^C D₃^{−1}ϱ on odd functions (exponential decay of k^−) | correct |
| (3.7) growth of y | ∇·(uF(ψ)) = 0; Λ^{−1}∂_j bounded with the weight; decay of the kernel: ∂₁ kills the x₁-mean, u₂(Θ−F(ψ)) is odd | correct |
| Conclusion | 𝒜(0) ≤ ℓ^C aD₃ = ℓ^C κ^{ε/2}; Z, y, z ≤ ℓ^C κ^{ε/4}; squared κ^{ε/2−} ≤ κ^{ε/5} | correct, with room |
| z₀ near D₂ | translation by (D, D₂) keeps the class of odd functions and Θ_b | correct |
| Lemma 4.1, set-up | (4.1) from oddness; m_i(0) = 0 because Θ_b = F(ψ_b) ≤ 0 on {ψ_b ≤ 1} and \|Θ_0−Θ_b\| ≤ b; t_* > 0 by continuity | correct |
| – dissipation | Λ(ξv_i) ≤ 0 off A; −∫ϖχ_iΛ(ξv_i) moved to the weight; far part ≤ ℓ^C∫ϖχ_i1_A ≤ ℓ^C b^{−1}m_{i−1}; factor κ/b = κ^{1−ε}/4 | correct |
| – transport, f₁ | distance ≥ c/ℓ from Ω: (1−ξ̄) lives on \|ψ_b\| ≥ 27/32 > 13/16, the truncated negative part on ψ_b < −1/4 by (4.1); blocks: Prop. 3.2 gives κ^{ε/10} per block, Σ_j 1/(jD) ≤ ℓ | correct |
| – f₂ | \|f₂\| ≤ Cna, \|∇f₂\| ≤ Cκ^{−1}: field ≤ Cnaℓ² | correct |
| – f₃ | the kernel is odd, G Lipschitz: ½∬f₃f₃′𝐤·(G−G′); ∫f₃/\|x−y\| ≤ ‖f₃‖_{L⁴}·C ≤ κ^{ε/20} from f₃ ≤ 1 and ∫f₃² ≤ κ^{ε/5} | correct; ε/20 > c₁ = ε/25 |
| – conclusion | m_n ≤ (Cℓκ^{c₁})^n D^C ≤ κ⁵ for nc₁ > 5; a value ≥ (n+3)b would give m_n ≥ cκ²b³ ≥ κ³ | correct. The zero mode of the torus kernel (term C/(D(1+\|z₂\|))) is taken into account |
| (5.1) datum | \|Θ_0\| ≤ (1−2a)+a; Θ_b is C log D-Lipschitz, \|η_0′\| ≤ 2/π: ‖∇Θ_0‖ ≤ C log D ≤ Cℓ; mollified, so C^∞; odd; periods 2D, 2D₂ | correct |
| (5.2) localization | Θ_b = Θ_* = 0 within ι of 𝒟_♯; κΛ = κΛ₁+κ_ι−κ(k−k₁)∗ | correct |
| (5.3) | kernel of Λ^{−1}−q₁∗ smooth, decaying on odd functions; Prop. 3.2 for blocks: κ^{ε/10}ℓ^{C(C₁,k₀)} ≤ κ^{ε/11}; g ≤ ℓ^Cκ | correct |
| (5.4), (5.5), time T | d/ds log φ_*(X₂) = φ_*′(X₂), so h = rφ_*(X₂(0))/φ_*(x₂); ∂₂ log h = (φ_*′(X₂(0))−φ_*′(x₂))/φ_*(x₂), bounded near O because φ_*′ is even; h(0,t) = re^{−σt}: T ≤ (1−2ε)ℓ/σ ≤ T₀ | correct |
| Lemma 5.1, first order | matrix 𝔹 recomputed (all four entries); front zone: 𝔹₁₁ = O(e), ∫e ≤ C; channel: 𝔹₁₁ = U₀′+O(s₁^{1/2}) ≥ −O(s₁^{1/2}); 𝔹₂₁ is small because ∂₁²ψ_* is odd in x₁ and x₂ | correct; own test: M₁₁ ∈ [0.88, 4.5] for κ = 10^{−4}…10^{−16}, while ∂₁X₁ grows to 2.5·10^{14} (D3) |
| Lemma 5.1, higher orders, last statement | weights of the remainder ρ_s^{p−1}, ρ_s^p; for p = 0 the oddness of u_{*1}; Ξ·h/(x₁r) ∈ [c, CL] | correct |
| (5.6) | also where ρ = 1: a ≤ CL𝒢/h because 𝒢 ≥ ar/(4L), h ≤ r | correct |
| Domains 𝒟_t^{(n)} | backward invariant, ι-neighbourhoods nested, all in 𝒟_♯; λ_{N+1} ≥ 7/4 > 3/2 | correct |
| Lemma 5.2 | 𝒢 is constant along trajectories; ρ_s^{−p}·ρ_s^p cancel; \|η_0^{(p)}\| ≤ Car(r+\|Ξ\|)^{−1−p} | correct |
| Lemma 5.3 | splitting at R = ℓ^{−C}ρ; ∂₁v₁ = −∂₂v₂; v₁ odd; two derivatives are lost in each step | correct |
| Prop. 5.4 | see D3; orders: k_0−2n ≤ min(k_0−2i−2, k_0−2j−1) for i,j ≤ n−1, and k_0−2N = 4 ≥ 2 at the end | correct |
| (5.8), lower bound of b | η_0′(Ξ) ≥ c𝒢/(r+\|Ξ\|), ∂₁Ξ ≥ c(r+\|Ξ\|)/(Lρ); the corrections are ≤ κ^{nc₂} times the same size | correct |
| (6.1), (6.2) | P concave in e since b > 0; unique maximizer, sign of e = sign of w(x); formulas (6.2) by partial integration; p(x) = ∫_0^e(Θ(x)−B(x_s))ds | correct |
| Lemma 6.1 | comparability of 𝒢 at x and x+s𝐞₁, \|s\| ≤ ρ/2: r+\|Ξ\| ≈ min{1, r(\|x₁\|+h)/h} up to ℓ^C, by the last statement of Lemma 5.1 for \|Ξ\| ≤ ½, directly for \|Ξ\| > ½ (issue 5); both cases \|e\| ≤ ρ/2, > ρ/2; \|w₁\| ≤ 4a | correct |
| Lemma 6.2, I₁…I₄ | formula of the material derivative; I₃ ≤ −κΛ₁p for every B; I₄: the first term is −κ_ιp; e² ≤ ℓ^Cκ^{−2ε}p; I₁: only the one-sided bound ∂₁U₁ ≤ C is used | correct |
| C₃ independent of K, C₁ | C₃ = sup_{\|x\|≤2}(∂₁u_{*1})_+ + 3: outside \|x\| ≤ 2 (5.4) gives ∂₁u_{*1} ≤ γs₁; C₄ comes from B^{(0)} and first-order bounds of Lemma 5.1 (powers of ℓ and L without C₁), and s₁ = ℓ^{−C₁} beats ℓ^{C₄} | correct |
| Lemma 6.3 | the weight ρ ≈ \|x₁\|+h is not uniformly A₂, but the block norms C2^{−\|m−m′\|/2}·2^{\|m−m′\|/2} over Cℓ strips give ℓ^C; Hilbert–Schmidt bound recomputed | correct |
| Prop. 6.4 | (1)–(4) recomputed; ∫dy/(ρ(y)\|x−y\|) ≤ Cℓ² because h ≥ κ; 𝒲(0) ≤ κ^{8K}; loss e^{(C₃+2)T} = κ^{−(C₃+2)C₀}; K ≥ 40+4(C₃+2)C₀ | correct |
| End of proof | x₁* ≤ Cκ^{1−ε} with Ξ = r exists by continuity; B ≥ a/4; \|w\| ≥ a/8 would give 𝒲(T) ≥ cκ⁶ > κ^{10}; gradient ≥ (a/8)/x₁* ≥ cκ^{−1+2ε} | correct |
| Section 7, torus | θ = κ^{−1}Θ(νx,νκ^{−1}t): all terms scale with κ^{−2}ν; 2D divides 2D₂; quotient invariant; κ^{−1+3ε}/(Cℓ) ≥ M^{1−4ε} ≥ M^α | correct |
| Section 7, plane | step (vi) of the sheet = Theorem 1.3 of the paper, re-derived: slowly cut-off amplitude, multiplier bound \|m(ξ+k)−m(k)\| ≤ 2\|ξ\| for \|k\| ≥ 1, L² energy estimate, mean zero needed and present (Θ odd) | correct |

## 3. The deciding points, own derivations
**D1. Stability of the background without a spectral gap (Lemma 3.1, Prop. 3.2).** Let a_λ = Ψ^λ(x), b_λ = Ψ^λ(y) be continuous and non-decreasing, ψ(x) = a_ν, ψ(y) = b_μ, μ ≤ ν. Then
½(a_ν−b_μ)²−½(a_0−b_0)² = ∫_0^μ(a_λ−b_λ)d(a_λ−b_λ)+∫_μ^ν(a_λ−b_μ)da_λ, while ∫_0^ν(a_λ−b_λ)da_λ+∫_0^μ(b_λ−a_λ)db_λ = ∫_0^μ(a_λ−b_λ)d(a_λ−b_λ)+∫_μ^ν(a_λ−b_λ)da_λ. The difference is ∫_μ^ν(b_λ−b_μ)da_λ ≥ 0. Integration against k^−, plus the killing term, gives without weight
∫ψΛψ−∫ψ_*Λψ_* ≥ 2∫_H∫_0^{λ(x)}ΛΨ^λ d_λΨ^λ dx ≥ 2∫_H∫_0^{λ(x)}F(Ψ^λ)d_λΨ^λ dx = 2∫_H[Φ(ψ)−Φ(ψ_*)],
because ΛΨ^λ−F(Ψ^λ) has the sign of λ. This is J(h) ≥ 0: ψ_* minimizes ½∫ψΛψ−∫Φ(ψ) among all odd competitors, not only near ψ_*. No smallness of h is used, so the usual objection (a formally stable state with a neutral direction, the translation) does not apply; the neutral direction only appears as the linear growth of y in (3.7). The evolution inequality closes because y enters (3.6) with the factor δ = ℓ^C D₃^{−1/2} only.
*Own test* (`kink.py`, own code; tori 32×160 and 64×256): the monotone iteration converges in 63 and 49 steps to a kink with strain 0.188 and 0.248 at O; all signs in Prop. 2.1(a), (c) hold; J(h) ≥ 0 for 400 trial functions each (bumps, large amplitudes, translates, localized −ψ_*), with J ≈ 0 only for translates.

**D2. The velocity near the axes up to T ≤ T₀ = C₀ℓ.** On 𝒟_♯ (\|ψ_*\| < 2ℓ^{−C₁}, \|x_i\| < 5ℓ⁴/2): u = u_*+V+v[Θ].
(a) *V:* all derivatives of order ≤ k₀ are ≤ κ^{ε/11}. Source: Prop. 3.2 (L² distance κ^{ε/10} on every block of length D₃ = κ^{−ε/2}, so also in all blocks of length D), smooth kernel at distance ≥ ι = ℓ^{−3C₁}. V₁ is odd in x₁, so \|V₁\| ≤ κ^{ε/11}\|x₁\|: it does not move the front off the axis, it only changes the strain by κ^{ε/11}, and κ^{ε/11}·T → 0.
(b) *v[Θ]:* field of the fluid within ι. Only \|Θ\| ≤ Ca there (Lemma 4.1) and \|∇Θ\| ≤ κ^{−1}: \|v[Θ]\| ≤ Caℓ. Its derivative is not small by this argument; it is treated through B and w: v[B] has \|v₁[B]\| ≤ ℓ^C a\|x₁\| (Lemma 5.3), and v[w] enters only Lemma 6.2 and Proposition 6.4, quadratically in w.
(c) *Return of fluid:* speed ≤ C log D ≤ Cℓ^{o(1)}, so in the time C₀ℓ no particle of 𝒟_♯ travels farther than ℓ^{1+o(1)} ≪ L = ℓ⁴ ≪ D = ℓ⁸. A particle near the x₂-axis has come along the x₁-axis from \|x₁\| ≤ 3L and never meets the region Θ_* ≠ 0. This is why Θ_* = 0 is a clean environment during the whole compression.
(d) *Circularity?* No: Prop. 3.2 uses (1.3) and \|Θ_0−Θ_b\| ≤ 4a only; Lemma 4.1 uses Prop. 3.2; Section 5 uses both; T is defined by the steady flow alone.

**D3. The dissipation and all error terms, with exponents.** a = r = κ^ε, width h ≥ κ^{1−ε}, amplitude class 𝒢 = ar/(r+\|Ξ\|) ∈ [κ^{2ε}/(4L), κ^ε].
| Term of the equation of the front | Size relative to 𝒢 (up to powers of ℓ) | Exponent |
|---|---|---|
| κΛ₁B^{(0)} | κ·a/ρ ≤ κ·𝒢L/h | **κ^ε**; it is this large only at the end, where h = κ^{1−ε} |
| V·∇B | V₁∂₁B ≤ κ^{ε/11}\|x₁\|·𝒢/ρ, V₂∂₂B ≤ κ^{ε/11}𝒢 | κ^{ε/11} |
| v[B]·∇B | aρ·𝒢/ρ, a·𝒢 | κ^ε |
| κ_ιB, g | κa/𝒢 ≤ κ^{1−ε}, κ/𝒢 ≤ κ^{1−2ε} | ≥ 1−2ε |
| after N iterations | S_B ≤ κ^{Nε/12}𝒢 | arbitrary K |
So up to the width κ^{1−ε} the dissipation is a perturbation of relative size κ^ε during the *whole* evolution, not only at the start; it is integrated over the time Cℓ with the propagator of the steady flow, whose scaled norm is ℓ^C (Lemma 5.1), and is then removed to every order by iteration. The loss of derivatives is 2 per step and N is finite, so all constants are ℓ^{C(N)}. The price is exactly the factor κ^{−ε} in the final width; the exponent 1 itself is not reached, because at h ≈ κ the relative size would be 1.
In the comparison with Θ the dissipation has a sign for *every* B: p(x) = max_e P(x;e) gives p(x)−p(x+z) ≤ P(x;e)−P(x+z;e) for the maximizing e, hence −κ[eΛ₁Θ(x)−∫_0^eΛ₁B(x_s)ds] ≤ −κΛ₁p(x), and −∫ωΛ₁p ≤ −∫pΛ₁ω (issue 6) costs κℓ^C only.
*Own test of Lemma 5.1* (`flow.py`, explicit flow ψ = arsinh x₁·arsinh x₂ with the symmetries used): 90 random points per κ, κ = 10^{−4}, 10^{−8}, 10^{−12}, 10^{−16}: \|M₁₁\| ≤ 4.5, M₁₁ ≥ 0.88, \|M₁₂\| ≤ 1.7, \|M₂₁\| ≤ 0.006, Ξh/(x₁r) ∈ [0.98, 1.00]: no growth with 1/κ.

**D4. Why crude growth is enough, and where the exponent comes from.** Let w = Θ−B. Lemma 6.2, integrated against ω, gives 𝒲′ ≤ (C₃+2)𝒲+κ^{K/3}. The terms:
(i) strain of the background: ∫_0^e(U₁(x_s)−U₁(x))b ≤ sup(∂₁U₁)_+·∫_0^e s b ds ≤ Cp. This is the only term with a constant that is not small; it costs κ^{−C₃C₀} in total.
(ii) velocity of the perturbation: −∫ωw v₁[w]: v₁ = −∂₂(q₁∗w) has an odd kernel, so only (ω(x)−ω(y))/\|x−y\|² remains, and \|ww′\| ≤ ℓ^C a(p/ρ′+p′/ρ)/2: ≤ ℓ^C a𝒲. The component v₂ meets ∂₂B ≤ ℓ^Cρb only: ≤ ℓ^C a𝒲 by Lemma 6.3. Both need the factor a = κ^ε; this is where the front has to be *weak*.
(iii) error of B: κ^{Nε/12}; initial error κ^{9K}. Both are smaller than any power that (i) loses, since N and K are chosen after C₀ and C₃.
Hence 𝒲(T) ≤ κ^{10}, although nothing better than exponential growth in time is used. The final gradient is a/h = κ^ε/κ^{1−ε}. The two losses κ^ε are: the weakness of the front, (ii) and D3, and the width at which the dissipation stops being perturbative.
**Check against a possible contradiction.** Upper bound Ce^{CM}: no conflict. A front that is compressed by a strain S in the presence of −κΛ cannot be thinner than ≈ κ/S (balance Sx₁∂₁ against κΛ); with S ≈ 1 the text stays above this by κ^{−ε}. With ‖∇Θ_0‖ ≤ Cℓ and S ≤ C log D this agrees with the remark after Theorem 7.1.

## 4. Issues
No fatal issue, and none that has to be fixed for the proof.
1. **(wording, for the integrator)** On a *fixed* torus with viscosity κ the datum is Θ_0(νx), ν = D₂/π. Its gradient has the size κ^{−ε} (up to powers of ℓ), not O(1). So the result must not be put into the form of Theorem 1.2 of the paper `sqg-gradient-growth`, where ‖∇Θ_0‖_∞ ≤ C on 𝕋². Only the quotient is claimed, and it is scale invariant. Suggested text: "On the torus (ℝ/2D₂ℤ)², D₂ = D₂(κ) = κ^{−ε+o(1)}, … Since the quotient of the gradients does not change under scaling, this gives the bound for G_𝕋."
2. **(cosmetic)** Lemma 4.1, range of ψ_b. The text has Ω ⊂ {5/8 ≤ ψ_b ≤ 13/16} and a cut-off ξ̄ up to 7/8, but Prop. 2.1(d) is stated for \|ψ\| ≤ 3/4 only. This is harmless: the recursion is used for i ≥ 1, and there supp χ_i′ ⊂ [5/8, 3/4−1/(16n)]; χ_0 is never differentiated; for ξ̄ only ∇ψ_b is needed (in ∇f₂), and \|∇ψ_b\| ≤ C log D holds everywhere by (b). Replace 13/16 by 3/4 in the line on Ω.
3. **(cosmetic)** Proof of Lemma 3.1, after "δ → 0". Add: "The truncated integrals ∫_{\|x−y\|>δ}(Ψ^λ(x)−Ψ^λ(y))k^−dy are in modulus at most ℓ^C(1+log²(1/min(x₁,D−x₁))), uniformly in δ and λ; so dominated convergence applies."
4. **(cosmetic)** Prop. 3.2: Γ is not differentiable at 0. Add: "Γ′(Θ) = sgn Θ+Θ with sgn 0 = 0. This is a subgradient, so Γ′(Θ)ΛΘ ≥ ΛΓ(Θ); 𝒜 is Lipschitz in t, and the formula for 𝒜′ holds for almost every t."
5. **(cosmetic)** Lemma 6.1, comparability of 𝒢. The last statement of Lemma 5.1 gives the lower bound only for \|Ξ\| ≤ ½. Add: "r+\|Ξ\| is comparable, up to ℓ^C, with min{1, r(\|x₁\|+h)/h}: for \|Ξ\| ≤ ½ by Lemma 5.1; for \|Ξ\| > ½ because ½ < \|Ξ\| ≤ 3L and \|x₁\|r/h ≥ \|Ξ\|/(CL)."
6. **(cosmetic)** Prop. 6.4, (2): p is only Lipschitz. Add: "p(·,t) is a maximum of functions with uniformly bounded second derivatives, hence semiconvex. So the truncated integrals of Λ₁p are bounded from above, and Fatou's lemma gives −∫ωΛ₁p ≤ −∫pΛ₁ω, the direction that is used."

## 5. Order of the constants
ε → A, c, σ (kink, absolute) → C₀ = 1/c, C₃ (absolute: \|x\| ≤ 2 only) → K ≥ 40+4(C₃+2)C₀ → N ≥ K/c₂, c₂ = ε/12 → k₀ = 2N+4 → C₄ (powers in (5.8); independent of C₁) → C₁ → all exponents C of ℓ → κ₀. In Section 4: n > 125/ε, c₁ = ε/25. No circle: K enters the datum only through the scale κ^{10K} of the mollifier, and none of the constants before K depends on the datum beyond ‖Θ_0‖ ≤ 1, \|Θ_0−Θ_b\| ≤ 4a.
*The size D₂ = D⌈κ^{−ε}⌉* is needed only for (2.2) (background error e^{−κ^{−ε/2}}) and for the tail of ϱ in 𝒜(0). It enters upper bounds only as log D₂ ≤ Cℓ (Lemma 4.1); m₀ ≤ D^C does not contain it. For viscosity 1 it disappears by scaling.

## 6. The sheet: what is still open
The source says: "At this moment we do not know how sharp the upper bound (1) is." Known upper bound (line 30 of the sheet): G(M) ≤ Ce^{CM}, on ℝ² by Miao–Xue, on 𝕋² from Dabkowski–Kiselev–Silvestre–Vicol or from the plane. The lower bound was c_αM^α for α < 2/3. Now **c_αM^α ≤ G(M) ≤ Ce^{CM} for every α < 1**, on 𝕋² and ℝ². The question is **not** answered; the status stays partial. Open:
(a) whether G is bounded by a power of M, or grows faster than every power. The text gives nothing for or against e^{CM};
(b) G(M) ≥ cM. The proof loses κ^{−ε} twice (weakness a = κ^ε of the front; final width κ^{1−ε}), and n ≥ C/ε (Lemma 4.1) and N ≥ 12K/ε grow as ε → 0. I did not look for the best rate;
(c) any exponent > 1. By the remark after Theorem 7.1 this needs a time at which ‖∇u‖_∞ exceeds ‖∇θ_0‖_∞ by a power of M: a second compression, or a strain produced by the front itself. In this construction the front is passive to leading order;
(d) the threshold inf{M : G(M) > 1} ∈ [0.112, 32/3], untouched.
Lines of the sheet that change: 31; 70–99 (Theorem A, also line 77); 163. In line 163 the clause "for more one would need repeated compression" is no longer right: one compression gives every exponent below 1 if Θ_* = 0 near the axes. It remains right for exponents above 1, see (c).

## 7. Novelty and credit
*Search* (30 December 2026; four web searches, not exhaustive): no lower bound for G with a rate except those of this project. So Theorem 7.1 is new as far as I can tell. That G is unbounded, without a rate, follows from estimates of Guo and Luo (arXiv:2512.08816); the sheet (line 63) and the paper say so already.
*Credited in the paper already:* compression at hyperbolic points (Constantin–Majda–Tabak, Denisov, Kiselev–Nazarov, He–Kiselev), energy–Casimir functionals (Arnold; Holm–Marsden–Ratiu–Weinstein), wave activity (Killworth–McIntyre, McIntyre–Shepherd, Dritschel).
*To be added with this text:*
1. **X. Cabré, I. U. Erneta, J. C. Felipe-Navarro**, A Weierstrass extremal field theory for the fractional Laplacian, Adv. Calc. Var. 17 (2024), 1067–1093, Theorem 1.3(b). Without the weight ϱ, Lemma 3.1 is in substance this theorem for s = ½: the right side of (3.3) is their calibration (1.10), and (3.1) is their condition on super- and subsolutions. This has to be said at Lemma 3.1. New in the text are the weight, the odd periodic setting without fixed exterior values, leaves that fill all of ℝ, and the use for the evolution. General non-local functionals: the same authors, arXiv:2312.11636.
2. G. Alberti, L. Ambrosio, X. Cabré, Acta Appl. Math. 65 (2001), 9–33: local minimality of monotone solutions, local case.
3. X. Chen, Z. Zhang, arXiv:2611.11705 (9 November 2026): growth of the vorticity gradient for the Euler equation on ℝ² at the hyperbolic point behind a travelling dipole, controlled by an energy–Casimir argument with a coercive second variation. A related strategy for another equation, without dissipation.
Of 1 I read the introduction with Theorem 1.3, of 2 the abstract, of 3 the abstract and the outline; no proofs. The constructor named 1 and 2 from memory; both exist and fit.

## 8. Not checked
Quoted standard facts (global regularity, maximum principle, heat kernel bounds in strips, L² bounds of truncated Riesz kernels); the constructor's log and programs. No simulation of the whole evolution. Own programs, support only: `n165_A7_audit_code/kink.py`, `flow.py`.
