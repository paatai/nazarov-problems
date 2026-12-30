Curated by Paata Ivanisvili

# N066, Proposition 25: blind reconstruction (level 2)

Started 30 December 2026, 08:53 PT; this version 30 December 2026, 09:26 PT. Blind reconstructor, own machine. Read: the statement file (Parts A and B), the first text [A] = `n066_T3_audit_version.md` with proofs. Not read: `n066_D2_*`, `n066_A3_*`, all audits and blind reports on N066, `targets/neighbour-tail-order*`, `problems/N066-*`. Level: 2 (the lemmas of Part B were known as statements).

**Result: Proposition 25 is PROVED, and every item of Part B is PROVED as stated** (some in a stronger form). Taken as given, as allowed: 3.2 and 3.3 of the statement file (the lemmas 8(i), 9(i), 14–19 and the bounds (7.2) of [A] for curves of length up to (2MT)^{1/2}), and [A] with its proofs.

## 0. Verdict table

| Item of Part B | Verdict | Section here | Remark |
|---|---|---|---|
| 4.1: norms, p_f/f, (4.1), (4.2), reduction to (4.3) | PROVED | 2 | I use only \|p_f/f\| ≤ e^{5M}; e^{4M} is also true |
| Lemma 26 | PROVED | 3 | (Z1') even for all r ∈ [0,r_2] |
| Type B | PROVED | 4 and Appendix A | proof of [A], 7.9; all estimates re-derived, changes listed |
| Lemma 27 | PROVED | 5 | constants 6.4K instead of 13K, ε_A instead of 2ε_A |
| Claim S | PROVED | 6 | the conditions are needed only at the two points |
| Lemma 28 | PROVED | 6 | (ii) by the drop of U between two visits |
| Lemma 29 | PROVED | 7 | |
| 6.1, (6.1), (6.2) | PROVED | 8 | |
| 6.2: A_Π, 𝔄, (a), (b), (c) | PROVED | 8 | one estimate (8.b) for all three |
| 7.1: (7.b), exit phases, slow and fast times | PROVED | 9 | one has to cut V̇_ξ, not E_ξ |
| 7.2: (7.c)–(7.f) | PROVED | 10 | \|ξ\| instead of Ω in (7.f) |
| Lemma 30 | PROVED | 10 | |
| 8.1, (8.1) | PROVED | 11 | |
| 8.2, (8.2) | PROVED | 11 | algebra also checked numerically |
| 9.1: (9.1), (9.2), bounds for 1/τ, xτ | PROVED | 12 | |
| 9.2: the cell, μ_tot ≥ Λ^{−20}𝔄², 𝓡 | PROVED | 13 | μ_tot ≥ Λ^{−5}𝔄² |
| 9.3, (9.3) | PROVED | 13 | C_8 = 3000 |
| Case (I), Case (II), Conclusion | PROVED | 14 | |
| **Proposition 25** | **PROVED** | 14 (type A), 4 (type B) | |

**The idea in five lines.** For long curves the near-maximal points of J_ζ do not lie in one tiny disc, so Im y may have different signs at different places. One takes all test functions e^{ζu}u²Πp_ξ, |ξ| ≤ Ω, with one polynomial Π that satisfies the k+2 side conditions for all ξ at once, and averages the Hermitian form over ξ with Fourier weights. This multiplies the density of the form by a function ψ(u), and so localizes it in a disc of radius ϖ, up to errors of the relative size |1−c| (slow times) or 1/|y| (fast times). By Lemmas 28, 29 the curve visits this disc essentially once; there either Im y has a sign (ψ = cut-off), or the curve is slow and straight and ψ = ⟨X,e_b⟩·cut-off gives a definite term from ∂_{iX}ψ.

## 1. Conventions, order of the constants, facts used

**Order of the constants.** C, c: absolute constants. First C_1' ≥ 10^5, then C_2' ≥ 10C_1', C_3' ≥ 4C_2', then C_4' (m = K^{C_4'} ≥ K^{1000}Y_0², m ≥ 100D_1), then C_5' (Λ = K^{C_5'} ≥ m^{20}K^{1000}), then C_6' ≥ 10C_5'+61; the order j of the smoothness in 8.1 is chosen after C_5'. At last M, and with it K = C_1M², is large depending on all these numbers. So log Λ = C_5' log K ≤ K^{1/10}.
*The time T enters only in two ways:* log T ≤ M ≤ K^{1/2}, and r_2 > r_a ≥ 8Δ = 8T/K^{60} ≥ 8Λ^{10}K.

**Notation on γ.** x, α = arg X, c = F(γ)e^{2iα}, ρ = r − log x, w^{1/2} = e^{ρ}, y = ζX, J' = Re y − 1. By (7.3) of [A] (log X)' = 1−conj c, so
(1.0)  x'/x = 1−c_R, α' = c_I, ẏ = (1−conj c)y, ẇ = 2c_Rw, |c| ≤ 2K², |1−conj c| ≤ 3K².

**Used from [A]** (allowed; valid here by 3.2, 3.3): (7.2) on γ((−∞,T]), (7.3), Lemmas 8(i), 9(i), 14, 15, 16, 19, 21, 23, formula (7.17), Section 7.9. Lemma 23 and (7.17) are consequences of (7.2), (7.3), Lemma 8(i), 14 only.

**Tools.** Let I be an interval of times on which x ≤ 20η. By Lemma 14(i) |c| ≥ 0.99 on I.
(1.1) *If c_R(r_1) ≥ ½, r_1 ∈ I, then c_R ≥ ½ at all earlier times v ∈ I, and |c_I(v)| ≤ e^{−(r_1−v)}|c_I(r_1)|+CK³x(v) ≤ 2K²e^{−(r_1−v)}+CK³x(v).*
 Where |c_R| ≤ ½ we have c_R' ≤ −1 (Lemma 14(ii)); so once c_R < ½ it never returns to ½. The bound for c_I is in the proof of Lemma 14(iii).
(1.2) *Let r < r_1 be in I, c_R > 0 on [r,r_1), and let the length of γ([r,r_1]) be ≤ K^{−4}. Then x(v)^{1/2} ≤ 1.4x(r)^{1/2}+3K^{3/2}·length γ([r,v]) for v ∈ [r,r_1]. If x(r) ≤ K^{−100} and r_1−r ≤ x(r)^{−1/4}, then x ≤ 3x(r) on [r,r_1] (the length is then automatically ≤ 3x(r)^{3/4}).*
 Proof: 1−c_R = (1−|c|)+c_I²/(|c|+c_R) with 1−|c| ≤ 3K^{3/2}x^{1/2}. Let N be the set of the v ∈ [r,r_1] with c_R < 1. There c_I²/(|c|+c_R) ≤ (−½c_R'+CK³x)/0.99 by (7.3). N consists of intervals; on those with c_R = 1 at both ends ∫c_R' = 0, on the last one −∫c_R' ≤ 1, on a first one that ends with c_R = 1, −∫c_R' ≤ 0. So the integral of b_1 := 1_N c_I²/(|c|+c_R) is ≤ 0.51+CK³K^{−4} ≤ 0.6.
 Since (x^{1/2})' ≤ ½x^{1/2}(3K^{3/2}x^{1/2}+b_1), we get x(v)^{1/2} ≤ e^{0.3}(x(r)^{1/2}+1.5K^{3/2}∫_r^v x), which is the first claim. As long as x ≤ 3x(r), the term with x^{1/2} contributes to log x at most 6K^{3/2}x(r)^{1/2}(r_1−r) ≤ 6K^{3/2}x(r)^{1/4} ≤ 0.1; so x ≤ e^{0.7}x(r) < 3x(r), and the second claim follows by continuity.
(1.3) *After the stop t of I x'/x ≥ 1; so the length of γ([t,r]) is ≤ x(r) for r ∈ I, r ≥ t* (Lemma 14(iii)). A slow interval without a stop has c_R > 0, and c_R ≥ ½ except in its last unit of time; one with the stop t has c_R ≥ ½ at the times ≤ t−1.
(1.4) *If |F(z)| ≥ ½, the slow eigenline of DX(z) is spanned by e^{iβ} with F(z)e^{2iβ} = |F(z)|. So at γ(r) with c_R ≥ ½ the angle between X and the slow eigenline is ½|arg c| ≤ |c_I|, and the slow eigenlines at two points of D(γ(r),1/K) where |F| ≥ ½ differ by ≤ CK³·(distance)*, because |F'| ≤ K³.

## 2. Section 4.1: test functions, (4.1), (4.2), reduction to (4.3)  — PROVED

**Norms.** ‖z^je^{ζz}‖² = π^{-1}∫|z|^{2j}e^{2Re ζz−|z|²}dA ≤ (2j/e)^j π^{-1}∫e^{2Re ζz−|z|²/2}dA = 2(2j/e)^je^{2|ζ|²}. By (g1) hf = e^{ζ(z−s)}(z−s)²Υ(z−s)p_f(z) is a sum of ≤ CΛ^5 terms a z^{i+k}e^{ζz}ξ_k/√k! with i ≤ Λ+2, k ≤ Λ⁴, |a| ≤ e^{2Λ}2^{Λ+3}A_Υ (A_Υ = largest coefficient of Υ), |ξ_k| ≤ e^M(1+k). As (2(k+i)/e)^{(k+i)/2}(k/e)^{−k/2} ≤ (2e)^{k+i}(k+i)^{i/2} ≤ e^{CΛ⁴}, we get ‖hf‖ ≤ e^{CΛ⁴}A_Υ.

**The factor p_f/f.** Let z be in the 1/K-neighbourhood of γ(r), r ≤ T. By (7.2) |f(z)| ≥ e^{−M−2+|z|²/2}. By Cauchy–Schwarz Σ(1+k)|z|^k/√k! ≤ C(1+|z|²)²e^{|z|²/2}, and |z| ≤ R_T+1 ≤ 3(MT)^{1/2}, T ≤ e^M. So |p_f/f| ≤ CM²e^{4M} ≤ e^{5M}. (The bound e^{4M} of the statement is also true: with the weight 1+(k−|z|²)²/(1+|z|²) in Cauchy–Schwarz one gets C(1+|z|)^{5/2} instead of C(1+|z|²)². Only a bound e^{CM} is used.) If r ≤ r_Λ, then |z| ≤ 16MΛ by (4.1), and for k > Λ⁴ |z|^k/√k! ≤ (e|z|²/k)^{k/2} ≤ Λ^{−k/2}; so |p_f/f−1| ≤ e^{2M+3}Σ_{k>Λ⁴}(1+k)Λ^{−k/2} ≤ e^{−Λ³}. By Cauchy's estimate (p_f/f)' = O(e^{−Λ³/2}) on the 1/(2K)-neighbourhood.

**(4.1).** |u(0)| = ϱ_0 and (3.1) give |u(r)| ≤ 1+(2Mr)^{1/2}; for r ≤ r_Λ = 100MΛ² this is ≤ 1+14.2MΛ ≤ 15MΛ. For r ≥ r_Λ we have Λ ≤ r^{1/2}/(10M^{1/2}), so J(r) ≤ 2Λ+2Λ(2Mr)^{1/2}−r ≤ 0.01r+0.29r−r ≤ −r/2.

**(4.2).** The proof of Lemma 9(i) works for |γ−s| ≤ 100ϱ_0, because K³·100ϱ_0 = 100K^{−2} is small: there d|u|/dr ≥ (3/2)|u|, and the direction of u differs from e_s by O(K^{−2}). So γ reaches |u| = 100ϱ_0 at a time ≤ (2/3)log 100 < 4, and there Re(ζu) ≥ |ζ||u|(½−CK^{−2}) ≥ 49Λϱ_0. Hence Ψ ≥ 49Λϱ_0−4 ≥ 40Λϱ_0. If J(r) ≥ Ψ−Λϱ_0 ≥ 39Λϱ_0, then 2Λ|u(r)| ≥ 39Λϱ_0, so |u(r)| ≥ 10ϱ_0; as |X| ≤ K²|u| near s, γ needs at least the time (log 10)/K² ≥ 2/K² to go from |u| = ϱ_0 to 10ϱ_0; and r ≤ r_Λ, because J < 0 for r ≥ r_Λ. We use (4.2) for J ≥ Ψ−4d; note 4d ≤ Λϱ_0. In particular Ψ ≥ 0 and r_Λ+Λ < r_a < r_2.

**Reduction.** 𝔔 is conjugate linear in the first and linear in the second argument, conj 𝔔(h_1,h_2) = 𝔔(h_2,h_1), and 𝔔(h,h) = ∫w[Im(conj(V)V̇)+α̇|V|²]dr = −𝔮(h)/4. Hence 4𝔔(h_1,h_2) = Σ_{j=0}^3 i^{−j}𝔔(h_1+i^jh_2,h_1+i^jh_2), and |𝔔(h,h)| ≥ |𝔔(h_1,h_2)| for one of the h = h_1+i^jh_2.
Let |𝔔(h_1,h_2)| ≥ e^{−Λ²} and A_Υ ≤ e^{Λ²} for h_1, h_2. Then ‖hf‖ ≤ e^{CΛ⁴}, and g = hf/‖hf‖ has V_g(t_i) = 0 for i ≤ k+2, g/f vanishes at s to the order ≥ 2, |𝔮(g/f)| ≥ 4e^{−Λ²−2CΛ⁴} ≥ 2exp(−Λ⁵). By Lemma 19 φ''_{f,γ,g}(0)+φ''_{f,γ,ig}(0) = 𝔮(g/f) (φ'' is a quadratic form in g, so the normalization ‖g‖_* ≤ M is no restriction; it even holds, ‖g‖_* ≤ e^{32}). So g_1 = g or g_1 = ig has |φ''(0)| ≥ exp(−Λ⁵) and V_{g_1}(t_i) = 0. ∎

## 3. Lemma 26  — PROVED (in a slightly stronger form: (Z1') holds for all r ∈ [0,r_2])

Ψ(ζ) = max_{[0,r_2]}J_ζ is a maximum of affine functions of ζ ∈ ℂ = ℝ², so it is convex. |𝒜| = πΛ².

**Lipschitz constant on D(0,3Λ).** Let |ζ| ≤ 3Λ and J_ζ(r_*) = Ψ(ζ). As J_ζ(0) ≥ −3Λϱ_0, (4.1) gives r_* ≤ 3Λ(2+(2Mr_*)^{1/2}), so r_*^{1/2} ≤ 3Λ(2M)^{1/2}+(6Λ)^{1/2} ≤ 4.3ΛM^{1/2} and |u(r_*)| ≤ 7MΛ. So Ψ has the Lipschitz constant 7MΛ on D(0,3Λ).

**(Z1').** Let μ = ΔΨ ≥ 0 (a measure). By Jensen's formula (1/2π)∫_0^{3Λ}μ(D(0,t))dt/t = mean of Ψ on |ζ| = 3Λ minus Ψ(0) ≤ 21MΛ²; so μ(D(0,2.5Λ)) ≤ 21MΛ²·2π/log 1.2 ≤ 10³MΛ². Put A' = K³/3 and let 𝒜_1 be the set of the ζ ∈ 𝒜 with μ(D(ζ,t)) > πA't² for some t ∈ (0,Λ/2]. By Vitali's covering lemma |𝒜_1| ≤ 25μ(D(0,2.5Λ))/A' ≤ 10^5MK^{−3}Λ² ≤ K^{−1}Λ².
Let ζ ∈ 𝒜∖𝒜_1, J_ζ(r_0) = Ψ(ζ), u_0 = u(r_0), and ℓ(τ) = Ψ(ζ+τ)−Ψ(ζ)−Re(τu_0). As Ψ(ζ+τ) ≥ J_{ζ+τ}(r_0) = Ψ(ζ)+Re(τu_0), ℓ ≥ 0; ℓ(0) = 0, ℓ is convex, Δℓ = μ(ζ+·). For 0 < |τ| ≤ Λ/4 put R = 2|τ|. By the Poisson formula (kernel ≤ 3 at |τ| = R/2) and Jensen's formula
  ℓ(τ) ≤ 3·mean_{|τ'|=R}ℓ = (3/2π)∫_0^Rμ(D(ζ,t))dt/t ≤ (3/2π)πA'R²/2 = 3A'|τ|² = K³|τ|².
For r ∈ [0,r_2] this gives J_ζ(r)+Re(τu(r)) = J_{ζ+τ}(r) ≤ Ψ(ζ+τ) ≤ Ψ(ζ)+Re(τu_0)+K³|τ|². Let D = |u(r)−u_0|.
— If D ≤ K³Λ/2, take τ = conj(u(r)−u_0)/(2K³): J_ζ(r) ≤ Ψ−D²/(2K³)+D²/(4K³) = Ψ−(κ_1/4)D².
— If D > K³Λ/2: |u_0| ≤ 15MΛ by (4.2), (4.1), so |u(r)| ≥ D/2 > 15MΛ, hence r > r_Λ and J_ζ(r) ≤ −r/2, while (κ_1/4)D² ≤ K^{−3}|u(r)|² ≤ K^{−3}(2+4Mr) ≤ r/2. As Ψ ≥ 0, again J_ζ(r) ≤ Ψ−(κ_1/4)D².
So (Z1') holds for all r ∈ [0,r_2]; in particular r_0 and u_0 are unique. (Near ζ we used only ζ+τ ∈ D(0,2.5Λ).)

**(Z2)** fails for a given t only in four sectors of total angle ≤ 9φ_1, i.e. on a set of area ≤ 14φ_1Λ² of 𝒜. There are at most m_0+1 = K^{44}+1 times t (one stop in each slow interval, and r_a). Total ≤ 15K^{−6}Λ².

**(Z3)** (as in [A]). 𝒦_i = {ζ ∈ ℂ : Ψ(ζ)−J_ζ(t_i^♯) ≤ D_1} is closed and convex. If ζ±νΛe ∈ 𝒦_i for e = 1 and e = i, then for all r: J_ζ(r)±νΛRe(eu(r)) ≤ J_ζ(t_i^♯)±νΛRe(eu(t_i^♯))+D_1, so J_ζ(r) ≤ J_ζ(t_i^♯)+D_1−νΛmax_e|Re(e(u(r)−u(t_i^♯)))| ≤ Ψ+D_1−½νΛ|u(r)−u(t_i^♯)|, the second alternative of (Z3). If ζ ∉ 𝒦_i, the first alternative holds. The remaining ζ ∈ 𝒦_i∩𝒜 have a distance ≤ νΛ from ∂𝒦_i, hence from the boundary of the convex set 𝒦_i∩D(0,3Λ), whose perimeter is ≤ 6πΛ; the inner νΛ-neighbourhood of this boundary has an area ≤ 6πνΛ². Sum over i ≤ m_0+1: ≤ 20K^{−6}Λ².

The exceptional set has the area ≤ (K^{−1}+35K^{−6})Λ² ≤ ¼|𝒜|. ∎

## 4. Type B  — PROVED (proof of [A], Section 7.9, with the changes listed here)

Let ζ be generic of type B: J_ζ(t_i^♯) ≥ Ψ−D_1 for some i ≤ k+1, so by (Z3) also (7.24) of [A]: J_ζ(r) ≤ Ψ+D_1−½νΛ|u(r)−u(t_i^♯)| on [0,r_2]. I re-derived every estimate of 7.9. The argument there is local near q = γ(t_i): it uses (7.24), (Z2), Lemmas 14, 16, 21, 23, (7.17), and never (Z1), (Z4). The places where the size of the curve, the length T, or (g4) could enter are the following.

1. *x(t_i) ≤ 2x_d.* For i ≤ k by definition of 𝔇. Let i = k+1. By (4.2) (D_1 ≤ Λϱ_0) t^♯ ≤ r_Λ, while r_a ≥ 8Λ^{10}K, and γ([t^♯,r_a]) has the length ≤ 1/Λ. So x ≤ Λ^{−2} at some time in between, and by (1.2) x(r_a)^{1/2} ≤ 1.4Λ^{−1}+3K^{3/2}Λ^{−1}, x(r_a) ≤ K^4Λ^{−2} ≤ x_d.
2. *Test functions* h_j = e^{ζu}u²(z−q)^{m_j}p_f/f, m_j = m+j⌊m^{3/4}⌋ ≤ 2m, 0 ≤ j ≤ k+2. They are of the form 4.1 with Υ = (u−(q−s))^{m_j}, of degree ≤ 2m ≤ Λ. As |q−s| ≤ 15MΛ+1, their coefficients are ≤ (16MΛ+2)^{2m} ≤ e^{Λ}; so ‖h_jf‖ ≤ e^{CΛ⁴} by Section 2. For r ≤ r_Λ the factor p_f/f changes h_j'/h_j by O(e^{−Λ³/2}).
3. *Localization.* Ψ_j ≥ J_j(t^♯) ≥ Ψ−D_1−m_jlog(2Λ) as in [A]. For D' = |γ(r)−q| ≥ ϖ_2 = K^{60}m/Λ, (7.24) gives J_j(r) ≤ Ψ+D_1+1−½νΛD'+m_jlog D'. The right side decreases for D' ≥ 2m_j/(νΛ), so it is largest at D' = ϖ_2, *no matter how far γ travels*, and J_j(r) ≤ Ψ_j+2D_1+1−½K^{10}m+2m log(2K^{60}m) ≤ Ψ_j−K⁹m.
4. *The points with |γ(r)−q| < ϖ_2 lie in the slow interval of t_i:* otherwise U decreases between the two times by ≥ η²(log 2)/(3K²), but |U−U(q)| ≤ K^{123}m²Λ^{−2} on D(q,ϖ_2). As |q−s| ≥ 9ϱ_0 by (4.2), no times r ≤ 0 occur here. For i = k+1 the times r ≥ r_a are irrelevant, since J_ζ(r) ≤ −r/2 ≤ −4Δ and log|γ−q| < 0.
5. *Incoming side, exit side:* (7.26)–(7.31) are local statements at q; they use only (7.24), J_ζ ≤ Ψ, Lemma 23, |a|, |b| ≥ φ_1Λ and |u| ≥ 9ϱ_0 near q. Nothing changes. (In the case κ_tb < 0 the time r_3 with B(r_3) = K^{−80} lies in the slow interval of the stop t_i, i ≤ k, hence before r_a.)
6. *Negligible quantities.* In [A] products are called negligible if they are ≤ e^{Ψ_j+Ψ_l−K/3}. A factor T²Λ^{C}e^{−K/2} is still ≤ e^{−K/3}, since log T ≤ M ≤ (K/C_1)^{1/2} and log Λ ≤ K^{1/10}. For r ≥ r_Λ we have J_j(r) ≤ −r/2+2m log(3+2(2Mr)^{1/2}+16MΛ) ≤ −r/4, which beats |p_f/f| ≤ e^{5M} and |u|² ≤ e^{3M}; and Ψ_j ≥ 40Λϱ_0−D_1−2m log(2Λ) ≥ 30Λϱ_0.
 For r < 0: |h_j'| ≤ Λ^{C}|u|e^{2Λϱ_0}(16MΛ+2)^{2m}; with |u(r)| ≤ ϱ_0e^{3r/2} the contribution to 𝔔(h_j,h_l) is ≤ Λ^{C}e^{4Λϱ_0+4m log(17MΛ)} ≤ e^{Ψ_j+Ψ_l−K}.
7. *Positivity.* The kernels and the constants (powers of K, m, Y_0) are those of [A]; there T does not occur. With M_j = φ_1⁴∫_{𝒩_j}𝔞_j²(1+Λx)dr ≥ Λ^{−3}e^{2Ψ_j} ≥ 1 one gets σ𝔔(h,h) ≥ Σ|c_j|²M_j for h = Σ_{j≤k+2}c_jh_j, σ = sign Im(ζe_a(t_i)).

**Conclusion.** The k+2 linear equations V_h(t_i) = 0 have a solution c ≠ 0, max|c_j| = 1. Then |𝔔(h,h)| ≥ 1, ‖hf‖ ≤ e^{CΛ⁴}, and the reduction in Section 2 (with one function h) gives Proposition 25. ∎

## 5. Lemma 27  — PROVED

ζ is generic of type A, J(r) ≥ Ψ−4d; so 2/K² ≤ r ≤ r_Λ by (4.2). The scheme is that of Lemma 24 of [A] with 4d instead of K; the new point is that no estimate may contain the factor T; see (5.a).

**(hf).** Let |y(r)| ≥ Y_0/20, δ = |Re y(r)−1| ≤ 1.01|y(r)|, τ = δ/(7K²|y(r)|) ≤ 0.15/K². By (1.0) |y(v)−y(r)| ≤ |y(r)|(e^{3K²|v−r|}−1) ≤ 3.8K²|y(r)||v−r| for |v−r| ≤ τ. So Re y−1 has one sign on [r−τ,r+τ] ⊂ [0,r_2], and at one of the points r±τ J exceeds J(r) by at least δτ−1.9K²|y(r)|τ² ≥ 0.1δ²/(K²|y(r)|). This is ≤ 4d, so δ ≤ 6.4K(d|y(r)|)^{1/2}.

**(sl), step 1: leg times.** Let |y(r)| < Y_0/10. So x(r) < x_d/10 (x_d = Y_0/Λ), and r lies in a slow interval I. *I has no stop at a time ≤ r+21 log Λ, and r+21 log Λ ∈ I.*
— Let t ≤ r be a stop of I. By (1.3) x(t) ≤ x(r) and the length of γ([t,r]) is ≤ x(r). As t < r_a, t is one of the t_i (deep), and t_i^♯ ≤ r, |u(r)−u(t_i^♯)| ≤ (Y_0/10+1)/Λ. So J(t_i^♯) ≥ J(r)−2Λ|u(r)−u(t_i^♯)| ≥ Ψ−4d−Y_0 > Ψ−D_1, impossible for type A.
— Let r < t < r+21 log Λ. By (1.2) x ≤ 3x(r) on [r,t]; so x(t) < x_d/2, t = t_i, the length of γ([r,t]) is ≤ 6.3x_dlog Λ and t_i^♯ ≤ r+21 log Λ; J(t_i^♯) ≥ Ψ−4d−14Y_0log Λ > Ψ−D_1, impossible.
— By (1.2) x ≤ 3x(r) < 2η up to the time r+21 log Λ; so I does not end before.
We call r' ∈ I a *leg time* if r'+20 log Λ ∈ I and c_R ≥ ½ at all times ≤ r'+20 log Λ of I. By (1.3) r is a leg time; all earlier times of I are leg times too. By (1.1) |c_I| ≤ CK³x+Λ^{−19} at leg times: the last claim of (sl). If r' < r'' are leg times of I, then (1.1) with r_1 = r''+20 log Λ gives ∫_{r'}^{r''}2c_I²dv ≤ 8K⁴Λ^{−40}+CK⁶∫x²dv, and x ≤ 2η; so by c_R' = −2c_I²+O(K³x)
(5.a)  |c_R(r'')−c_R(r')| ≤ Λ^{−39}+CK³·length γ([r',r'']).   (*No factor r''−r'.*)

**Step 2: the distance to the end of the leg.** Put b = c_R−1; so x' = −bx, dx = −b dl along γ. For a leg time r' let l(r') be the length of γ from γ(r') to γ(r_a) if r_a ∈ I and r' ≤ r_a, and otherwise to the stop of I; l = ∞ if I has no stop. (If r_a ∈ I, I has no stop before r_2, and all times ≤ r_a of I are leg times, by Lemma 15 and r_2−r_a ≥ Δ/(2K²).) *Claim: l(r) ≥ L_1.* Suppose l(r) < L_1.
(i) If l ends at a stop t ∉ 𝔇, then t < r_a and x(t) > x_d/2; but (1.2) gives x(t)^{1/2} ≤ 1.4(x_d/10)^{1/2}+3K^{3/2}L_1 < (x_d/2)^{1/2}. So l ends at γ(t_i), i ≤ k+1.
(ii) l(t_i^♯) = 1/Λ: the part of I before t_i is longer than 1/Λ, because x falls there from 2η to a value ≤ 2x_d (i ≤ k), or it lasts ≥ K^{13}Δ, by the proof of Lemma 15 (i = k+1; if its length were ≤ 1/Λ, x would be ≤ 1/Λ somewhere), and |dx/dl| ≤ 3K².
(iii) If l(r) ≤ 1/Λ, then t_i^♯ ≤ r and J(t_i^♯) ≥ Ψ−4d−2, impossible. So r < t_i^♯, and type A gives D_1−4d ≤ J(r)−J(t_i^♯) ≤ 2ΛL_1+t_i^♯−r. As ΛL_1 = K^{C_2'} ≤ D_1^{1/4}, t_i^♯−r ≥ D_1/2.
Let r_7 = t_i−21 log Λ if i ≤ k, r_7 = r_a if i = k+1, r_6 = min(t_i^♯,r_7), β_0 = K^{−2C_2'}. So r_6−r ≥ D_1/3, l(r_6) ≥ 1/Λ, all times ≤ r_7 of I are leg times, and by (5.a) b varies by ≤ β_0/100 on the set of those times ≤ r_7 with l ≤ 10L_1.

*Case b(r) ≥ β_0.* Then b ≥ β_0/2 on [r,r_7]. So x decreases there, and x(r_6)−x(r_7) ≥ (β_0/2)(l(r_6)−l(r_7)). By (1.2) (for i ≤ k; note x(r_7) ≤ x(r) < x_d) l(r_7) ≤ 63x(r_7)log Λ ≤ 63x(r_6)log Λ; for i = k+1 l(r_7) = 0. Hence 1/Λ ≤ l(r_6) ≤ (3/β_0)x(r_6), and x(r) ≥ x(r_6)exp(β_0(r_6−r)/2) ≥ (β_0/(3Λ))exp(β_0D_1/6) > x_d, because β_0D_1 ≥ K^{2C_2'}. Contradiction.
*Case b(r) < β_0.* Then b < 2β_0 at all times ≤ r_7 of I with l ≤ 10L_1. As the length of γ([r,r_6]) is ≤ L_1, x(r_8) ≤ 3L_1/D_1 ≤ β_0L_1 for some r_8 ∈ [r,r_6]. Going back from r_8, as long as l ≤ 10L_1, x ≤ β_0L_1+2β_0·10L_1 ≤ 21β_0L_1. This is far below 2η, so the beginning of I is not reached, and there is r_9 ∈ I, r_9 < r, with l(r_9) = 10L_1. On [r_9,r] |y| ≤ 2Λx ≤ 42K^{−C_2'} < ½, so J' < −½, and r−r_9 ≥ 9L_1/(21β_0L_1) ≥ 0.4K^{2C_2'}. So J(r) ≤ Ψ−0.2K^{2C_2'} < Ψ−4d. Contradiction. This proves l(r) ≥ L_1.

**Step 3: |b(r)| ≤ ε_A/8.** Note ε_AL_1 = 4Y_0/Λ = 4x_d, and CK³L_1+Λ^{−39} ≤ ε_A/100.
— Let b(r) > ε_A/8. We follow γ forward from r. As long as the times are leg times and the length is ≤ L_1/2, b ≥ ε_A/9 by (5.a), so x decreases, x ≤ x(r)−(ε_A/9)·length. The leg times do not end before the length L_1/2: at the last leg time r'' the stop of I would follow within 21 log Λ (I cannot end, since x ≤ 3x(r'') < 2η by (1.2)), so l(r) ≤ L_1/2+6.3x_dlog Λ < L_1. The length L_1/2 is reached: if r_a ∈ I, because l(r) ≥ L_1; if not, because I ends before r_a with x = 2η > x(r). At the length L_1/2 we get 0 ≤ x(r)−ε_AL_1/18 < x_d/10−2x_d/9 < 0, a contradiction.
— Let b(r) < −ε_A/8. We go backward; all earlier times of I are leg times, and as long as the length is ≤ L_1/2, b ≤ −ε_A/9 and x ≤ x(r)−(ε_A/9)·length. As I begins with x = 2η > x(r), the length L_1/2 is reached, with the same contradiction.
By step 1 also |c_I(r)| ≤ CK³x_d+Λ^{−19} ≤ ε_A/8.

**Step 4: the times |r'−r| ≤ 4τ_A = 1/(5ε_A).** Consider the largest interval around r in {|r'−r| ≤ 4τ_A} that consists of leg times r' of I with x(r') ≤ 1.3x(r). On it the length from r is ≤ 1.3(x_d/10)/(5ε_A) ≤ L_1/100. So |b| ≤ ε_A/7 by (5.a) and |log(x(r')/x(r))| ≤ (ε_A/7)(1/(5ε_A)) = 1/35. As in step 3 neither the leg times nor I end there (otherwise l(r) < L_1, resp. x = 2η). So this interval is {|r'−r| ≤ 4τ_A}; on it r' ∈ I, c_R ≥ ½, |1−c_R|+|c_I| ≤ ε_A, 0.97 ≤ x(r')/x(r) ≤ 1.03. This is (sl) with room.
*Re y.* On this interval |ẏ| ≤ ε_A·1.03|y(r)| ≤ ε_AY_0/9. Let δ = |Re y(r)−1| and τ = min(4τ_A,4δ/(ε_AY_0)). Then Re y−1 has one sign and |Re y−1| ≥ δ/2 for |r'−r| ≤ τ, so J exceeds J(r) at r+τ or r−τ by ≥ δτ/2, and δτ ≤ 8d. If τ = 4τ_A, then δ ≤ 2d/τ_A = 40ε_Ad ≤ δ_A; otherwise δ² ≤ 2ε_AY_0d ≤ δ_A². So |Re y(r)−1| ≤ δ_A = 10(ε_AY_0d)^{1/2} ≤ Y_0^{−3}, because ε_A ≤ Y_0^{−8} and 100d ≤ Y_0. In particular |y(r)| ≥ 1−δ_A and x(r) ≥ 1/(5Λ); at points (hf) x(r) ≥ Y_0/(40Λ).

**Step 5: constraint times and exit phases.** If J(t_i) ≥ Ψ−4d for some i ≤ k+1, then J(t_i^♯) ≥ J(t_i)−2Λ/Λ ≥ Ψ−4d−2, impossible for type A. For r_2 use r_2 > r_Λ.
Let r ∈ E_i = [t_i,t_i^+] and J(r) ≥ Ψ−4d. As x ≤ K^{−70} on E_i, r lies in the slow interval of the stop t_i ≤ r; so |y(r)| ≥ Y_0/10 by step 1. By (1.3) the length of γ([t_i,r]) is ≤ x(r) ≤ |y(r)|/Λ. So J(t_i^♯) ≥ Ψ−4d−2|y(r)|−2, and type A gives |y(r)| ≥ D_1/3, hence x(t_i)/x(r) ≤ (2Y_0/Λ)(6Λ/D_1) = 12Y_0/D_1.
Let q = γ(t_i) and X = X_ae_a+X_be_b, where e_a = e_a(t_i), e_b = ±ie_a are eigenvectors of DX(q). On [t_i,r] Ẋ_a = (1−|F(q)|)X_a+O(K³x²), because |γ−q| ≤ x; here 1−|F(q)| ≤ 3K^{3/2}x(t_i)^{1/2} by Lemma 14(i). As x'/x ≥ 1, r−t_i ≤ log(1/x(t_i)) and ∫x²dv ≤ x(r)²/2. So |X_a(r)| ≤ 2x(t_i)+CK³x(r)², and the angle between X(γ(r)) and ℝe_b is ≤ 48Y_0/D_1+CK³K^{−70} ≤ φ_1/10. By (Z2) |Re(ζe_b)| = |Im(ζe_a)| ≥ φ_1|ζ|, so |Re y(r)| ≥ ½φ_1|y(r)|. But (hf) gives |Re y(r)| ≤ 1+13K(d|y(r)|)^{1/2}. So |y(r)|^{1/2} ≤ 30Kd^{1/2}/φ_1 = 30K^{481}, which contradicts |y(r)| ≥ D_1/3. This finishes the proof of Lemma 27. ∎

## 6. Claim S and Lemma 28  — PROVED

**Claim S (stronger form: the conditions are needed only at the two points).** *Let r' ≠ r'' ≤ r_2, γ(r'')−γ(r') = δν, ν a unit vector ⟂ X(γ(r')), |δ| ≤ K^{−12}. It is impossible that c_R ≥ ½ and |c_I| ≤ K^{−6} at both times.*
*Proof.* U decreases strictly along γ, so δ ≠ 0; let δ > 0. Write z' = γ(r'), z'' = γ(r''). At both points |F| = |c| ≥ ½, and by (1.4) the angle between X and the slow eigenline is ≤ K^{−6}; the two slow eigenlines differ by ≤ CK³δ ≤ K^{−8}. So the lines ℝX(z'), ℝX(z'') differ by ≤ 3K^{−6}, and |⟨X(z''),ν⟩| ≤ 3K^{−6}|X(z'')|. As ν has the angle ≤ K^{−6} to the fast eigenline of DX(z') (eigenvalue 1+|F| ≥ 1.5),
  ⟨X(z''),ν⟩ = ⟨X(z'')−X(z'),ν⟩ ≥ δ⟨DX(z')ν,ν⟩−K³δ² ≥ (1.5−CK²K^{−12}−K^{−9})δ ≥ 1.4δ.
So δ ≤ 3K^{−6}|X(z'')|, |X(z')−X(z'')| ≤ K²δ ≤ 3K^{−4}|X(z'')|, and with x_+ = |X(z'')| we have |X(z)−X(z'')| ≤ 6K^{−4}x_+ on D(z'',2δ). Hence γ passes z' in the direction of X(z''), up to 6K^{−4}, and z'−z'' = −δν has an angle ≤ 4K^{−6} to the normal line of γ at z''. So γ crosses this normal line at a time r''' near r', at a point z''' with |z'''−z'| ≤ 5K^{−6}δ, |z'''−z''| ≤ 2δ ≤ x_+/(20K²). This point lies on the segment Σ_{z''} of Lemma 8(i), and z''' ≠ z''. By Lemma 8(i) (valid up to the time T > r_2+1) this is impossible. ∎

**Lemma 28.** Let z_0 = γ(r_0), x_0 = x(r_0), |z_0−s| ≥ 2ϱ_0. Since |γ−s| ≤ ϱ_0 for r ≤ 0, all times that occur below are > 0.

*(i) x_0 ≥ ω³ = K^{−180}.* In D(z_0,3ϖ) |X−X(z_0)| ≤ 3K²ϖ = 3K^{−188} ≤ x_0/50. Let e = X(z_0)/x_0. In this disc ⟨X,e⟩ ≥ 0.98x_0, and the component of X orthogonal to e is ≤ x_0/50. Let r ≤ r_2, |γ(r)−z_0| < ϖ. If ⟨γ(r)−z_0,e⟩ ≤ 0, follow γ forward, otherwise backward: it reaches the line z_0+ℝie before it leaves D(z_0,2ϖ), after a time ≤ ϖ/(0.98x_0) ≤ 1, at a point at the distance ≤ 1.1ϖ ≤ x_0/(20K²) from z_0. By Lemma 8(i) this point is z_0 and the time is r_0. So every such r is joined to r_0 by a piece of γ in D(z_0,2ϖ). On such pieces γ(r)−z_0 = ∫_{r_0}^rX has the angle ≤ 1/40 to ±e, so |γ(r)−z_0| is strictly increasing in |r−r_0|. Hence {r ≤ r_2 : |γ(r)−z_0| < ϖ} is an interval around r_0.

*(ii) x_0 < ω³.* On D(z_0,ω) |X| ≤ ω³+K²ω ≤ 2K^{−58}; this is the first claim. Let r_1 ≤ r_2, |γ(r_1)−z_0| < ω², and suppose r_1 ∉ S. Let r_− < r_+ be the two times r_0, r_1. Between them γ leaves D(z_0,ω); so the length of γ([r_−,r_+]) is ≥ 2(ω−ω²) ≥ ω.
 *Step 1: γ is extremely slow on [r_−,r_+].* On D(z_0,ω²) |X| ≤ ω³+K²ω² ≤ 2K^{−118}, so |U−U(z_0)| ≤ 2K^{−238} there, and ∫_{r_−}^{r_+}x²dr = U(γ(r_−))−U(γ(r_+)) ≤ 4K^{−238}. Let x(r') = X_0 for some r' ∈ [r_−,r_+]. As |dx/dl| ≤ 3K², x ≥ X_0/2 on a piece of γ([r_−,r_+]) of length ≥ min(X_0/(6K²),ω/2), and ∫x²dr = ∫x dl. If the minimum were ω/2, then X_0 ≤ 16K^{−178} and X_0/(6K²) < ω/2, a contradiction. So X_0² ≤ 48K^{−236}, i.e.
(6.a)  x ≤ 7K^{−118} on [r_−,r_+].
 *Step 2: the stop.* So [r_−,r_+] lies in one slow interval I. If I has a stop t ≤ r_−, then by (1.3) the length of γ([r_−,r_+]) is ≤ x(r_+) < ω, a contradiction. If the stop t is in (r_−,r_+], the length of γ([t,r_+]) is ≤ 7K^{−118} for the same reason. Let r_g < r_+ be the time for which γ([r_g,r_+]) has the length K^{−110}; so r_− < r_g. By (6.a) the time from r_g to t (if t ≤ r_+), or to r_+, is ≥ (K^{−110}−7K^{−118})/(7K^{−118}) ≥ K^7. By (1.3) c_R ≥ ½ at all times ≤ r_g+K^7−1 of I, and by (1.1), for all times v ≤ r_g of I,
(6.b)  |c_I(v)| ≤ 2K²e^{−(r_g−v)−K^7+1}+CK³x(v).
 *Step 3: two aligned strands.* Let 𝒢_− be the piece of γ of the length ω/2 before and after γ(r_−). On its first half x ≤ 7K^{−118}+3K²ω ≤ 4K^{−58}, so 𝒢_− belongs to times ≤ r_g of I (the length from r_− to r_g is ≥ ω−K^{−110}). By (6.b) α varies on 𝒢_− by ≤ ∫|c_I|dr ≤ e^{−K^6}+CK³ω ≤ K^{−50}: 𝒢_− is almost straight. By (1.4) X(γ(r_g)) and X(γ(r_−)) are parallel, as lines, up to an angle ≤ |c_I(r_g)|+|c_I(r_−)|+CK³·2K^{−110} ≤ K^{−50}. As |γ(r_g)−γ(r_−)| ≤ K^{−110}+2ω² ≤ 1.1K^{−110}, the normal line of γ at γ(r_g) meets 𝒢_− in a point γ(r'') with |γ(r'')−γ(r_g)| ≤ 2K^{−110} and with a length ≤ 3K^{−110} between γ(r_−) and γ(r''). So r'' ≠ r_g, and c_R ≥ ½, |c_I| ≤ K^{−6} at r_g and r''. This contradicts Claim S with r' = r_g. ∎

## 7. Lemma 29  — PROVED

J(r_c) ≥ Ψ−4d, z_c = γ(r_c), x_c = x(r_c). By (4.2) |z_c−s| ≥ 10ϱ_0; so Lemma 28 applies with r_0 = r_c. All r ∈ 𝒩_c have the properties of Lemma 27; "(hf)" means |y| ≥ Y_0/20, "(sl)" |y| < Y_0/10. At points (hf), by Lemma 27,
(7.i)  |cos arg y| ≤ (1+13K(d|y|)^{1/2})/|y| ≤ 100K^{431}Y_0^{−1/2} ≤ K^{−1000}, so |sin arg y| ≥ 0.99.

**Case 1: x_c ≥ ω³.** By Lemma 28(i) |X(γ(r))−X(z_c)| ≤ x_c/50 on 𝒩_c, so |y| ≥ 0.98Λω³ ≥ Y_0, all points are (hf), and arg y varies by ≤ 1/20. By (7.i) arg y is K^{−999}-close to ±π/2, always with the same sign σ. So σIm y ≥ 0.99|y|: (I) holds.

**Case 2: x_c < ω³.** As ϖ < ω², Lemma 28(ii) gives 𝒩_c ⊂ S, a time interval with γ(S) ⊂ D(z_c,ω), x ≤ 2K^{−58} on S; so S lies in one slow interval I. On 𝒩_c x ≤ ω³+K²ϖ ≤ 2K^{−180}. Points (sl) have c_R ≥ ½, |c_I| ≤ CK³x+Λ^{−19} ≤ K^{−176}, so they are aligned.

**Case 2a: all r ∈ 𝒩_c are aligned.** Let r < r' be in 𝒩_c. By (1.1) c_R ≥ ½ on [r,r'] and |c_I(v)| ≤ K^{−7}e^{−(r'−v)}+CK³x(v). So α varies on a piece of γ([r,r']) that ends at r' and has the length l by ≤ K^{−7}+CK³l. If the length of γ([r,r']) were > 3ω, its last piece of length 3ω would have a chord ≥ 2.9ω, more than the diameter of D(z_c,ω). So the length is ≤ 3ω, and arg X, hence arg y, varies by ≤ 2K^{−7} on 𝒩_c.
— If 𝒩_c contains a point (hf), then by (7.i) arg y is 3K^{−7}-close to one of the numbers ±π/2 on 𝒩_c, and (I) holds.
— Let all points be (sl). On D(z_c,ω) |F| ≥ |F(z_c)|−K³ω ≥ 0.9, so there is a smooth unit vector field e_a of slow eigendirections. By (1.4) the angle between X(γ(r)) and the line ℝe_a(γ(r)) is ≤ |c_I| ≤ K^{−176}, and e_a varies by ≤ CK³ϖ on D(z_c,ϖ). As arg X varies by ≤ 2K^{−7} on 𝒩_c, ⟨X(γ(r)),e_a(γ(r))⟩ has one sign on 𝒩_c; we choose e_a so that it is positive. Then arg y(r) = χ_c+O(K^{−176}) on 𝒩_c, χ_c := arg(ζe_a(z_c)), and cos arg y(r) > 0 because Re y ≥ 1−δ_A.
 If |sin χ_c| ≥ φ_1/5, then σIm y ≥ (φ_1/5−K^{−175})|y| ≥ φ_1|y|/10 with σ = sign sin χ_c: (I).
 If |sin χ_c| < φ_1/5, then |cos arg y| ≥ 0.99, so |y| = Re y/cos arg y ≤ (1+δ_A)/0.99 ≤ 2, and (sl) gives c_R ≥ ½, |c_I| ≤ CK³x+Λ^{−19}: (II).

**Case 2b: some r_n ∈ 𝒩_c is not aligned.** As x(r_n) ≤ 2K^{−180}, this means c_R(r_n) < ½ or |c_I(r_n)| > K^{−7}; r_n is a point (hf).
*(α) I has a stop t < r_a, and the piece of γ between γ(r_n) and q := γ(t) has a length ≤ K^{−179}, x(t) ≤ 6K^{−180}.*
— c_R(r_n) ≤ 0: by (1.3) (a slow interval without stop has c_R > 0) I has a stop t ≤ r_n, and the length is ≤ x(r_n), x(t) ≤ x(r_n).
— 0 < c_R(r_n) < ½: as c_R' ≤ −1 where |c_R| ≤ ½, there is a stop t ∈ (r_n,r_n+½) (by (1.2) x ≤ 3x(r_n) until then, so I does not end).
— c_R(r_n) ≥ ½, |c_I(r_n)| > K^{−7}: as long as c_R ≥ ½, (1.2) gives x ≤ 3x(r_n) ≤ 6K^{−180}, and by (7.3) |c_I|' ≥ |c_I|−CK³x ≥ 0.9|c_I|. As |c_I| ≤ 2K², c_R < ½ happens before the time 11 log K has passed, and then the stop t follows within ½ unit of time. The length is ≤ 6K^{−180}·12 log K ≤ K^{−179}.
In all cases |t−r_n| ≤ 12 log K or t < r_n, so t < r_a. Moreover |q−z_c| ≤ ϖ+K^{−179} ≤ 2K^{−179}, and t ∈ S.
*(β) All r ∈ 𝒩_c lie on the piece of γ of length ≤ K^{−178} on each side of q.* For r ≥ t this follows from (1.3). Let r < t. As r, t ∈ S, γ([r,t]) ⊂ D(z_c,ω) ⊂ D(q,2ω), and Lemma 23(a) (with 2ω ≤ K^{−20} in place of ϖ) gives for the component A of q−γ in the direction e_a := e_a(t): dA/dr = −X_a ≤ −x/2. So the length of γ([r,t]) is ≤ 2A(r) ≤ 2|q−γ(r)| ≤ 2(ϖ+2K^{−179}) ≤ K^{−178}.
*(γ) The direction of X on this piece.* There F = F(q)(1+O(K³K^{−178})). Let κ = κ_t = sign c_I(t) and X = xe^{iκθ}e_a. As F(q)e_a² = |F(q)|, c = |F(q)|e^{2iκθ}(1+O(K^{−175})), and by α' = c_I
(7.ii)  θ' = |F(q)|sin 2θ+O(K^{−172}),  |F(q)| ≥ 0.99.
At t c_R = 0 and κc_I > 0, so θ(t) = π/4+O(K^{−175}). By (7.ii) θ' > 0 for K^{−170} ≤ θ ≤ π/2−K^{−170}, and θ' < 0 at θ = π/2+K^{−170}, θ' < 0 at θ = −K^{−170}. So θ ∈ [π/8,π/2+K^{−170}] at the later and θ ∈ [−K^{−170},3π/8] at the earlier times of the piece.
*(δ) The sign.* Let χ_0 = arg(ζe_a). So arg y = χ_0+κθ, −K^{−170} ≤ θ ≤ π/2+K^{−170}, and |cos χ_0|, |sin χ_0| ≥ φ_1 = K^{−50} by (Z2).
At a point (sl) c_R ≥ ½ and |c_I| ≤ K^{−176}, so |sin 2θ| ≤ K^{−170}, cos 2θ > 0, θ = O(K^{−170}), and Im y has the sign of sin χ_0 and |Im y| ≥ ½φ_1|y|.
At a point (hf) arg y is K^{−999}-close to π/2 or −π/2 (mod 2π). By the symmetry y → conj y (it changes the signs of χ_0 and κ) let κ = 1. If χ_0 ∈ (0,π/2), the arc [χ_0−K^{−170},χ_0+π/2+K^{−170}] contains near points only of π/2; if χ_0 ∈ (π,3π/2), only of 3π/2; if χ_0 ∈ (π/2,π) or (3π/2,2π), it has a distance ≥ φ_1/2 from both, so there are no points (hf). In all cases Im y has the sign of sin χ_0, and |Im y| ≥ 0.99|y|.
So (I) holds with σ = sign sin χ_0. ∎

## 8. Section 6 (constraint space, sizes)  — PROVED

**6.1.** V_h(t) is linear in h and finite, because h = O(|u|²) at s and |u(r)| ≤ ϱ_0e^{3r/2} for r ≤ 0. As k ≤ m_0 = K^{44}, there are (k+2)(n_3+1) < K^{858} = n_2 homogeneous linear equations for the n_2+1 coefficients of Π; so Π ≠ 0 exists. p_ξ is a polynomial of degree ≤ n_3 in u, so h_ξ is a linear combination of the functions with u^jΠ, j ≤ n_3, and V_{h_ξ}(t_i) = 0, i ≤ k+2.
(6.2) of the statement: let v = ξ(u−u_0), |v| ≤ ΩW = n_3/K. Then |Σ_{j>n_3}v^j/j!| ≤ Σ_{j>n_3}(e|v|/j)^j ≤ 2(e/K)^{n_3} ≤ e^{−n_3}e^{−|v|}Ω^{−1}, and p_ξ' = ξΣ_{j≤n_3−1}v^j/j! is treated in the same way. For all u: |p_ξ(u)| ≤ e^{Ω|u−u_0|}.

**6.2, A_Π.** r_0 is an interior maximum of J, so Re y(r_0) = 1, x(r_0) ≥ 1/(2Λ). On [r_0,r_0+K^{−3}Λ^{−1}] |J'| ≤ 3ΛK, so J ≥ Ψ−1; x ≥ x(r_0)/2, arg X varies by ≤ 1/K; so diam σ_0 ≥ K^{−3}Λ^{−2}/5 ≥ Λ^{−3}. For a continuum E of diameter D_E with u_0 ∈ E the Green function with pole ∞ is g_E(u) = ∫log|u−v|dμ_E(v)−log cap E ≤ log(4(|u−u_0|+D_E)/D_E). As diam σ_0 ≤ 1, Bernstein–Walsh gives
(8.a)  |Π(u)| ≤ A_Π(CΛ³(1+|u−u_0|))^{n_2} for all u.
Since the largest coefficient of Π is 1, |Π| ≥ 1 somewhere on |u| = 1 (Cauchy), and there |u−u_0| ≤ 16MΛ. So A_Π ≥ (CMΛ⁴)^{−n_2} ≥ e^{−Λ}, and 𝔄 = e^ΨA_Π ≥ e^{−Λ}.

**One bound for (a), (b), (c).** Let D = |u(r)−u_0|, r ≤ T. By Cauchy's estimate on the circle |z−γ(r)| = 1/(2Λ) and (8.a), for |ξ| ≤ Ω
(8.b)  |h_ξ|+|h_ξ'| ≤ e^{Re ζu(r)}A_Πe^{B(D)},  B(D) = n_2log(CΛ³(2+D))+Ω(D+1)+5M+2log(20MΛ+D)+log(CΛ).
*B(D) ≤ d/K+(κ_1/16)D² for all D ≥ 0:* for D ≤ W the four parts of B are ≤ K^{858}·CC_5'log K, 2K^{812}, 5M, C log Λ; so B(W) ≤ K^{859} = d/K. For D > W, B'(D) ≤ n_2/D+Ω+2/D ≤ 2K^{426} ≤ κ_1D/8.

*(a)* Let J(r) ≤ Ψ−d. By (Z1') (Section 3, all r) also J(r) ≤ Ψ−(κ_1/4)D². So J(r) ≤ Ψ−d/2−(κ_1/8)D², and e^{−r}(|h_ξ|+|h_ξ'|) ≤ e^{J(r)}A_Πe^{B(D)} ≤ 𝔄e^{−d/2+d/K} ≤ 𝔄e^{−d/4}.
*(b)* If J(r) ≥ Ψ−4d, then (κ_1/4)D² ≤ 4d, D ≤ 4K^{431.5} ≤ W/2, and e^{−r}(|h_ξ|+|h_ξ'|) ≤ 𝔄e^{B(W)} ≤ 𝔄e^{d/K}.
*(c)* Let r ≤ 0, D_0 = |u(0)−u_0|. Then Re ζu(r) ≤ 2Λϱ_0 ≤ Ψ−38Λϱ_0, and by (Z1') at the time 0 Re ζu(r) ≤ Re ζu(0)+4Λϱ_0 ≤ Ψ−(κ_1/4)D_0²+4Λϱ_0; the mean of the two is Ψ−17Λϱ_0−(κ_1/8)D_0². Write h_ξ = u²k_ξ. For |u| ≤ ϱ_0 we have |u−u_0| ≤ D_0+1, so |k_ξ|+|k_ξ'| ≤ 𝔄exp(−17Λϱ_0−(κ_1/8)D_0²+B(D_0+1)+C log Λ) ≤ 𝔄' := 𝔄e^{−Λϱ_0}. Hence |V̇_ξ| = e^{−2r}|h_ξ'|x ≤ 3K²𝔄'|u|²e^{−2r}. As |u(v)| ≤ |u(r)|e^{−3(r−v)/2} for v ≤ r (Lemma 9(i)), |V_ξ(r)| ≤ 3K²𝔄'|u(r)|²e^{−2r}. With x ≥ |u| and |α̇| ≤ 2K² the integrand of (4.3) is ≤ CK^6𝔄'²|u|²e^{−2r} ≤ CK^6𝔄'²e^{r}; so the times r < 0 contribute ≤ 𝔄²e^{−Λϱ_0}. ∎

*Negligible terms.* (N1) A factor T²Λ^{C}K^{C} is absorbed: log T ≤ M ≪ d. (N2) At times with J(r) ≥ Ψ−4d we have x ≥ 1/(5Λ), so by (b) w^{1/2}|E_ξ|, w^{1/2}|V̇_ξ| ≤ 5Λ𝔄e^{d/K}; the product of such a quantity and a negligible one is negligible.

## 9. Section 7.1 and slow/fast times  — PROVED

|χ_j'| ≤ C|J'|/d ≤ CΛK/d, since |J'| ≤ |y|+1 ≤ 3ΛK. On supp χ_1 ∪ supp χ_2 (⊂ {J ≥ Ψ−3d}) Lemma 27 applies. By Lemma 16(a)
(9.a)  w(r)^{1/2} ≤ Λ³e^{−(v−r)/2}w(v)^{1/2} for r ≤ v ≤ t(r), r ∈ [0,r_2] outside the exit phases.
*Warning.* Where J ≤ Ψ−d, 6.2(a) makes w^{1/2}V̇_ξ = e^{−r}h_ξ'·(unimodular) negligible, but *not* w^{1/2}E_ξ, because w^{1/2}|E_ξ| = e^{−r}|h_ξ|/x and x may be as small as e^{−T}. So one has to cut V̇, not E.

**(7.b).** As V_ξ(t(r)) = 0, V_ξ(r) = −∫_r^{t(r)}V̇_ξdv. We write V̇_ξ = χ_1(Ė_ξ+2E_ξ)+(1−χ_1)V̇_ξ and integrate χ_1Ė_ξ by parts; χ_1(t(r)) = 0 by Lemma 27. So
  V_ξ(r) = χ_1(r)E_ξ(r)+2𝓟_ξ(r)+∫_r^{t(r)}χ_1'E_ξdv−∫_r^{t(r)}(1−χ_1)V̇_ξdv.
On supp χ_1' J ≤ Ψ−2d and x ≥ 1/(5Λ), so w^{1/2}|E_ξ| ≤ 5Λ𝔄e^{−d/4} there; on supp(1−χ_1) J ≤ Ψ−2d and w^{1/2}|V̇_ξ| ≤ 𝔄e^{−d/4}. By (9.a) the last two integrals, multiplied by w(r)^{1/2}, are ≤ Λ³·2·(CΛK·5Λ+1)𝔄e^{−d/4}: negligible. This is (7.b).
*Exit phases.* J < Ψ−4d on E_i, so w^{1/2}V̇_ξ is negligible by (a). V_ξ(r) = ∫_{t_i}^rV̇_ξdv, |V̇_ξ(v)| = e^{−2v}x(v)|h_ξ'| ≤ e^{−2v}x(v)e^{v}𝔄e^{−d/4}, and e^{−2v}x(v) ≤ 3e^{−2r}x(r) by Lemma 16(b); so w(r)^{1/2}|V_ξ(r)| ≤ 3𝔄e^{−d/4}e^{−r}∫_{t_i}^re^{v}dv ≤ 3𝔄e^{−d/4}. ∎

**Slow and fast times.** Let r' ∈ 𝒮. As |y(r')| ≤ Y_0/16 < Y_0/10, (sl) holds at r': all times v with |v−r'| ≤ 4τ_A lie in the slow interval of r', c_R ≥ ½, |1−c_R|+|c_I| ≤ 2ε_A, x(v)/x(r') ∈ [0.8,1.25], so |y(v)| ≤ Y_0/12. If r ∈ 𝒮^+, |r−r'| ≤ τ_A, |v−r| ≤ τ_A, then x(v) ≤ (1.25/0.8)x(r) ≤ 2x(r) and |γ(v)−γ(r)| ≤ 2x(r)|v−r|. No constraint time and no exit phase meets [r'−4τ_A,r'+4τ_A] (r_a > r_Λ+4τ_A, and there is no stop and c_R > 0 on this interval); so
(9.b)  t(r) > r+τ_A for r ∈ 𝒮^+, and w(v)/w(r) = exp(2∫_r^vc_R), c_R = 1+O(ε_A), so w(r)^{1/2} ≤ 1.2e^{−(v−r)}w(v)^{1/2} for r ≤ v ≤ r+τ_A,
because 2ε_Aτ_A = 1/10. If J(r) ≥ Ψ−4d and r ∉ 𝒮^+, then r ∉ 𝒮, so |y(r)| > Y_0/16 (fast). ∎

## 10. Section 7.2: the local primitive  — PROVED

y_♯ = y+2X/u+X(p_f/f)'/(p_f/f), and |2X/u| ≤ 2x/(10ϱ_0) ≤ K^5|y|/(5Λ) for J(r) ≥ Ψ−4d; with |y| ≥ ½ this gives |y_♯−y| ≤ K^6|y|/Λ. Let now |y(r)| ≥ Y_0/20.
**(7.c).** 3K²τ_J = 3K/(100(d|y|)^{1/2}) ≤ K^{−400}; so by (1.0) x, |y|, arg X change by less than 2% on I(r), and |Re y(v)−Re y(r)| ≤ 4K²|y|τ_J ≤ (|y|/d)^{1/2}K. With (hf) |J'| ≤ 14K(d|y|)^{1/2} on I(r), so J changes by ≤ 1.
**(7.d).** For any continuum E of diameter D_E the Green function satisfies g_E(v) ≤ C(dist(v,E)/D_E)^{1/2} if dist(v,E) ≤ D_E: let p ∈ E be the nearest point, R = D_E/2; E joins p to ∂D(p,R), g_E ≤ log(4(R+D_E)/D_E) ≤ 2 on ∂D(p,R), and by the Beurling–Nevanlinna projection theorem the harmonic measure of ∂D(p,R) in D(p,R)∖E at v is ≤ C(|v−p|/R)^{1/2}. So |Υ(v)| ≤ e^{ng_E(v)}max_E|Υ| ≤ 3max_E|Υ| if dist(v,E) ≤ D_E/(C'n²). The arc u(I(r)) has a diameter ≥ 1.9xτ_J. This is (7.d) with an absolute constant C_7.

**Complex time.** Let A = f'/f, A^#(z*) = conj(A(conj z*)). We write v ∈ ℂ for a complex increment of the time r. The system dz/dv = z−A^#(z*), dz*/dv = z*−A(z) is analytic on {|z−γ(r)|, |z*−conj γ(r)| < 1/K} with Lipschitz constant ≤ 3K² (|A'| = |F| ≤ 2K²), and for real v (γ(r+v), conj γ(r+v)) solves it. So u(r+v) and X(r+v) := du(r+v)/dv extend analytically to |v| ≤ 1/(10K²), with |u(r+v)−u(r)| ≤ 2x(r)|v| and |X(r+v)−X(r)| ≤ 6K²x(r)|v|. For |v| ≤ ρ_t := τ_J/(4C_7n²) this gives |y_♯(r+v)−y(r)| ≤ K^{−100}|y(r)|, hence |y_♯(r+v)−2| ≥ |y(r)|/2 (|y(r)| ≥ Y_0/20).

**(7.e).** Let deg Υ ≤ n ≤ 2n_2. For |v| ≤ ρ_t the point u(r+v) has a distance ≤ xτ_J/(2C_7n²) from the arc; by (7.d) |Υ(u(r+v))| ≤ 3Υ^*(r), so |a_0| ≤ 6Υ^*/|y| there. If |a_j| ≤ A_j in the disc |v| ≤ ρ_t(1−j/N), then by Cauchy |ȧ_j| ≤ (N/ρ_t)A_j and |a_{j+1}| ≤ (2/|y|)(N/ρ_t)A_j = θA_j in |v| ≤ ρ_t(1−(j+1)/N). So |a_j(r)| ≤ (6Υ^*/|y|)θ^j for j < N and |ȧ_{N−1}(r)| ≤ (N/ρ_t)(6Υ^*/|y|)θ^{N−1} = 3Υ^*θ^N. Here
  θ = 2N/(ρ_t|y|) = 800C_7Nn²K(d/|y|)^{1/2} ≤ C·K^{860+1716+1+430}Y_0^{−1/2} ≤ Y_0^{−1/4},  as Y_0^{1/4} ≥ K^{25000}.
The telescoping identity (E_♯a[Υ])' = E_♯Σ_{j<N}((y_♯−2)a_j+ȧ_j) = E_♯(Υ+ȧ_{N−1}) is immediate from the definition of the a_j.

**(7.f).** Let J(r) ≥ Ψ−4d, so |u(r)−u_0| ≤ W/2. As x = |y|/|ζ| ≤ |y|/Λ and |y| ≤ 2ΛK, xτ_J ≤ |y|^{1/2}/Λ ≤ Λ^{−2/5}, so Ω|u(r+v)−u(r)| ≤ 2Ωxρ_t ≤ 1 for |v| ≤ ρ_t. Hence, by (6.2) of the statement, p_ξ(u(r+v)) = e^{ξ(u(r)−u_0)}(1+q(v)), |q(v)| ≤ C|ξ|xρ_t+Ce^{−n_3/2}, |q(0)| ≤ Ce^{−n_3/2}. The a_j are linear in Υ and p_0 = 1, so ã_ξ(r)−ã_0(r) = Σ_{j<N}a_j[Πq](r). By (7.e) (its proof uses only a bound for |Πq| in |v| ≤ ρ_t) the terms j ≥ 1 are ≤ (6Π^*/|y|)θ^jsup|q|, and |a_0[Πq](r)| ≤ (2/|y|)Π^*|q(0)|. Thus
  |ã_ξ−ã_0| ≤ C(Π^*/|y|)(θ|ξ|xρ_t+e^{−n_3/2}) ≤ CN|ξ|xΠ^*/|y|²+Λ^{−20}Π^*/|y|,   (ρ_tθ = 2N/|y|),
and |ã_ξ| ≤ 7Π^*/|y|. (Slightly better than (7.f): |ξ| instead of Ω.) ∎

**Lemma 30 — PROVED.** Let |ξ| ≤ Ω, r ∈ [0,r_2] outside the exit phases.

*(b)* Let r ∈ 𝒮^+. By (9.b) t(r) > r+τ_A. By (9.a) and (N2) w(r)^{1/2}∫_{r+τ_A}^{t(r)}χ_1|E_ξ|dv ≤ Λ³·2e^{−τ_A/2}·5Λ𝔄e^{d/K}, which is negligible, because τ_A = 1/(20ε_A) ≥ Y_0^8/20 ≥ 100d.

*(a)* Let r ∉ 𝒮^+. 𝒮 is closed. If 𝒮 meets (r,t(r)), let r' = min(𝒮∩(r,∞)); otherwise put r' = t(r). In the first case r' > r+τ_A, because r ∉ 𝒮^+. *At all v ∈ [r,r') with χ_1(v) ≠ 0 we have J(v) ≥ Ψ−3d and v ∉ 𝒮, so |y(v)| > Y_0/16*, and Section 10 applies at v — also for those v that belong to 𝒮^+. There E_ξ = E_♯Πp_ξ and, with a = a[Πp_ξ],
  χ_1E_ξ = χ_1((E_♯a)'−E_♯ȧ_{N−1}) = (χ_1E_♯a)'−χ_1'E_♯a−χ_1E_♯ȧ_{N−1}.
Hence −∫_r^{r'}χ_1E_ξdv = χ_1(r)E_♯(r)a(r)−χ_1(r')E_♯(r')a(r')+∫_r^{r'}(χ_1'E_♯a+χ_1E_♯ȧ_{N−1})dv, where at r' we take the limit from the left. (If χ_1(r) = 0, the first term is absent.) The error terms are multiplied by w(r)^{1/2} and estimated by (9.a). On I(v) J, x, |u| change by bounded factors (J by ≤ 1), so
(10.1)  w^{1/2}|E_♯|(Πp_ξ)^*(v) ≤ C max_{I(v)}w^{1/2}|E_ξ| ≤ CΛ𝔄e^{d/K}, and ≤ CΛ𝔄e^{−d/4} if J(v) ≤ Ψ−2d (then J ≤ Ψ−d on I(v), and x ≥ 1/(6Λ)).
— The term at r': zero if r' = t(r) (χ_1 = 0 near constraint times); otherwise ≤ Λ³e^{−τ_A/2}CΛ𝔄e^{d/K} by (7.e). The missing piece ∫_{r'}^{t(r)}χ_1E_ξ is estimated in the same way.
— The term with χ_1': there J ≤ Ψ−2d; so it is ≤ Λ³·(CΛK/d)·CΛ𝔄e^{−d/4}.
— The term with ȧ_{N−1}: |ȧ_{N−1}| ≤ 3(Πp_ξ)^*θ^N and θ^N ≤ Y_0^{−d/4} ≤ e^{−d} (N = d); so it is ≤ CΛ⁴𝔄e^{d/K−d}.
All are negligible. This is (a).

*(c)* Let J(r) ≤ Ψ−5d/2. w^{1/2}V̇_ξ is negligible by 6.2(a). If r ∉ 𝒮^+, then (7.b) and (a) give w^{1/2}V_ξ = χ_1w^{1/2}(E_ξ+2E_♯a)+negligible, which is negligible by (10.1). Let r ∈ 𝒮^+. V_ξ(r) = −∫_r^{t(r)}V̇_ξdv, and by (9.a) the times v ≥ r+d contribute, after multiplication with w(r)^{1/2}, ≤ 2Λ³e^{−d/2}𝔄e^{d/K}. *For r ≤ v ≤ r+d we have J(v) < Ψ−d.* Otherwise let v be a time in [r,r+d] with J(v) = Ψ−d. As d ≤ τ_A, |y| ≤ Y_0/12 and |ẏ| ≤ 2ε_AY_0/12 on [r,v]; so (sl) holds at v, |Re y(v)−1| ≤ δ_A, |J'| ≤ δ_A+ε_AY_0d ≤ Y_0^{−2} on [r,v], and J(v)−J(r) ≤ dY_0^{−2} < 1, a contradiction. So w^{1/2}|V̇_ξ| ≤ 𝔄e^{−d/4} on [r,r+d], and w(r)^{1/2}|V_ξ(r)| ≤ 2Λ³𝔄(e^{−d/4}+e^{−d/2+d/K}). ∎

## 11. Section 8 (average over frequencies)  — PROVED

**8.1.** For ξ = (π/(4W))(a+ib), v−u_0 = p+iq, 2Im(ξ(v−u_0)) = (2π/(4W))(aq+bp); so the functions e^{2iIm(ξ(v−u_0))}, ξ ∈ (π/(4W))ℤ[i], are the exponentials of the Fourier series on the square Q_W of side 4W, with real frequency vector of length 2|ξ|. By 6.2(b) and |z_c−s−u_0| ≤ W/2 supp ψ_0 lies inside Q_W; so ψ_0 is the sum of its full Fourier series, with gradient. ψ is real, since 𝒟 = −𝒟 and ψ^(−ξ) = conj ψ^(ξ). Integration by parts with Δ^l gives |ψ^(ξ)| ≤ C_{2l}(4W)^{−2}ϖ²(2|ξ|ϖ)^{−2l}. The lattice has (4W/π)² points per unit area. Hence on Q_W
  |ψ−ψ_0|+|∇(ψ−ψ_0)| ≤ Σ_{|ξ|>Ω}|ψ^(ξ)|(1+2|ξ|) ≤ C_{2l}'ϖ^{2−2l}∫_{|ξ|>Ω/2}|ξ|^{1−2l}dA ≤ C_{2l}''ϖ^{2−2l}Ω^{3−2l} = C_{2l}''ϖ^{2l−4} = C_{2l}''K^{−190(2l−4)} ≤ Λ^{−20}  (Ω = ϖ^{−2}),
if l is chosen with 190(2l−4) > 20C_5'. With l = 0 for |ξ| ≤ ϖ^{−1} and l = 2 for |ξ| > ϖ^{−1} we get C_ψ ≤ C(ϖ²·ϖ^{−2}·ϖ^{−1}+ϖ^{−2}·ϖ) ≤ Cϖ^{−1} ≤ ϖ^{−2}, where C depends only on C_0,…,C_4. Also |ψ| ≤ C_0+1 and |∇ψ| ≤ Cϖ^{−1} ≤ ϖ^{−2} on Q_W. ∎

**8.2.** *Step 1: cut-off.* By Lemma 30(c) and (N1) the integrand of (4.3) for h_{−ξ}, h_ξ is negligible where J ≤ Ψ−5d/2, i.e. where χ_2 < 1, and in the exit phases; for r < 0 use 6.2(c). So we may insert χ_2. On supp χ_2 (7.b) gives V_ξ = E_ξ+2𝓟_ξ up to a function Q with w^{1/2}Q negligible (where χ_1 < 1 we have J ≤ Ψ−2d, x ≥ 1/(5Λ), so w^{1/2}E_ξ is negligible), and w^{1/2}|𝓟_ξ| ≤ CΛ⁴𝔄e^{d/K} by (9.a), (N2). By (N2) this replacement changes the integral by a negligible number.
*Step 2: algebra.* On supp χ_2 t(r) is locally constant; so 𝓟̇_ξ = χ_1E_ξ. Write E_1 = E_{−ξ}, P_1 = 𝓟_{−ξ}, E_2 = E_ξ, P_2 = 𝓟_ξ. Then
  conj(V_1)V̇_2−V_2conj(V̇_1)+2ic_Iconj(V_1)V_2 = [conj(E_1)Ė_2−E_2conj(Ė_1)+2ic_Iconj(E_1)E_2] + [2conj(P_1)Ė_2−2P_2conj(Ė_1)] + 4conj(P_1)E_2−4P_2conj(E_1)+4ic_I(conj(P_1)E_2+conj(E_1)P_2)+8ic_Iconj(P_1)P_2.
In the second bracket we integrate by parts against χ_2w, ẇ = 2c_Rw:
  ∫χ_2w(2conj(P_1)Ė_2−2P_2conj(Ė_1)) = −∫χ_2w·4c_R(conj(P_1)E_2−P_2conj(E_1)) − 2∫χ_1χ_2w(conj(E_1)E_2−E_2conj(E_1)) − 2∫χ_2'w(conj(P_1)E_2−P_2conj(E_1)).
The middle integral vanishes; the last one is negligible (J ≤ Ψ−5d/2, x ≥ 1/(5Λ) on supp χ_2'). Collecting, conj(P_1)E_2 has the coefficient 4(1−c_R+ic_I) = 4(1−conj c) and conj(E_1)P_2 the coefficient −4(1−c_R−ic_I) = −4(1−c). Division by 2i gives exactly the integrand of 𝓔 (before averaging). *This cancellation is the point: the coupling between E and 𝓟 is of the size |1−c|, which is ≤ 2ε_A at slow times.*

*Step 3: the main term.* Let E = E_♯Π and e_ξ = e^{ξ(u−u_0)}, so conj(e_{−ξ})e_ξ = e^{2iIm(ξ(u−u_0))} =: ϵ_ξ, |ϵ_ξ| = 1. If p_ξ is replaced by e_ξ, then E_ξ = Ee_ξ, Ė_ξ = (Ė+ξXE)e_ξ and
  (1/2i)[conj(E_{−ξ})Ė_ξ−E_ξconj(Ė_{−ξ})+2ic_Iconj(E_{−ξ})E_ξ] = ϵ_ξ[Im(conj(E)Ė)+c_I|E|²−iRe(ξX)|E|²].
As ∂_{iX}ϵ_ξ = 2iIm(ξiX)ϵ_ξ = 2iRe(ξX)ϵ_ξ, the last term is −½∂_{iX}ϵ_ξ|E|². With e = e^{r}E/conj(X): |e|² = w|E|² = 𝔞², e'/e = 1+Ė/E−(1−c) = Ė/E+c, so Im(conj(e)e') = w[Im(conj(E)Ė)+c_I|E|²]. The sum over ξ with the weights ψ^(ξ) gives χ_2[ψIm(conj(e)e')−½∂_{iX}ψ|e|²]. (Where Π = 0 read these identities as limits; both sides are polynomial in Π, Π̇.)
*Step 4: p_ξ instead of e_ξ.* On supp χ_2 |u−u_0| ≤ W/2. By (6.2) of the statement p_ξ = e_ξ(1+O(e^{−n_3/2})), Ė_ξ = Ėp_ξ+EXp_ξ' = e_ξ[Ė+ξXE+O(e^{−n_3/2})(|Ė|+(1+|ξ|)K|E|)]. So the error is ≤ C_ψCK³e^{−n_3/2}∫χ_2w(|E||Ė|+|E|²)dr, and w|E||Ė| ≤ |e||e'|+2K²|e|². As n_3 = K^{813} ≫ log Λ, this is ≤ Λ^{−19}∫χ_2(|e||e'|+|e|²)dr. The negligible terms of steps 1, 2, multiplied by C_ψ ≤ ϖ^{−2}, give 𝔄²e^{−d/10}. This proves (8.2) of the statement. ∎
(Numerical check of steps 2, 3 with synthetic data, including the χ_2'-term: relative error 5·10^{−15}, `n066_P25_blind_code/check_identity_82.py`.)

## 12. Section 9.1: Π is a slowly varying amplitude  — PROVED

Let r ∈ supp χ_2. *Fast r:* Section 10. *Slow r ∈ 𝒮^+:* |y(r)| ≤ Y_0/12 and J(r) ≥ Ψ−3d, so (sl) holds at r. τ_S = 1/δ_A < τ_A, because 2ε_A < (ε_AY_0d)^{1/2}. For |v−r| ≤ τ_S: |ẏ| ≤ 2ε_A·1.25Y_0/12 ≤ ε_AY_0/4, |J'(v)| ≤ δ_A+ε_AY_0|v−r|/4, so J changes by ≤ 1+ε_AY_0/(8δ_A²) ≤ 2; x changes at most by the factor 1.25; arg X varies by ≤ 2ε_A·2τ_S ≤ 0.01. So the arc u(I(r)) has a diameter ≥ 1.5xτ_S, and (7.d) holds with τ_S (after a change of C_7). In both cases Π^*(r) = max_{I(r)}|Π(u(·))|, J ≥ Ψ−3d−2 on I(r), and 𝔞_♯ = |u|²e^{J}|p_f/f|/x changes on I(r) at most by an absolute factor.
**(9.1).** By (7.d) and Cauchy's estimate |Π'(u(v))| ≤ Cn_2²Π^*(r)/(x(r)τ(r)) for v ∈ I(r); so |(d/dv)Π(u(v))| ≤ Cn_2²Π^*(r)/τ(r) on I(r), which is the first claim. If |Π(u(v_*))| = Π^*(r), then |Π| ≥ Π^*/2 for v ∈ I(r), |v−v_*| ≤ τ(r)/(2Cn_2²), a set of length ≥ τ(r)/(2Cn_2²) (one side of v_* at least). This gives the second claim.
**(9.2).** By (9.1), 𝔞_♯(r)²Π^*(r)²Φ(r) ≤ (Cn_2²/τ(r))∫_{I(r)}𝔞(v)²(2Φ(v)+Φ_1(v))dv for r ∈ 𝒰∩supp χ_2. We integrate over r and exchange the integrals. For fixed v the slow r with v ∈ I(r) contribute ∫dr/τ_S ≤ 2; for the fast r with v ∈ I(r) |y(r)| = |y(v)|(1+O(0.02)), so τ_J(r) is constant up to 2% and ∫dr/τ_J(r) ≤ 3. As J(v) ≥ Ψ−4d for v ∈ I(r), (9.2) follows.
**Last claims.** Fast: 1/τ_J = 100K(d|y|)^{1/2} = 100K^{431}|y||y|^{−1/2} ≤ K^{500}Y_0^{−1/2}|y|, and xτ_J ≤ |y|^{1/2}/Λ ≤ Λ^{−2/5}. Slow: 1/τ_S = δ_A ≤ Y_0^{−3} ≤ K^{500}Y_0^{−1/2}|y| (|y| ≥ ½), and xτ_S ≤ (Y_0/Λ)/δ_A ≤ Λ^{−2/5}, because 1/δ_A ≤ ε_A^{−1/2} ≤ K^{C_2'}. ∎

## 13. Section 9.2 (the cell) and 9.3 (the error 𝓔)  — PROVED (with C_8 = 3000)

**9.2.** The points u(r) with J(r) ≥ Ψ−4d lie in {|u−u_0| ≤ W/2}, which is covered by n_c ≤ C(W/ϖ)² = CK^{1244} ≤ K^{1250} discs of radius ϖ/8. One of them has μ-measure ≥ μ_tot/n_c > 0; so it contains a point z_c = γ(r_c) with J(r_c) ≥ Ψ−4d and is contained in D(z_c,ϖ/4).
*μ_tot ≥ Λ^{−5}𝔄².* On σ_0 (Section 8) J ≥ Ψ−1. Let |Π(u(v_*))| = A_Π, v_* ∈ [r_0,r_0+K^{−3}Λ^{−1}]. As in (9.1), |Π'| ≤ Cn_2²Λ³A_Π on σ_0; so |Π| ≥ A_Π/2 on a set of times of length ≥ Λ^{−4}. There x𝔞² = (e^{J}|u|²|Π||p_f/f|)²/x ≥ e^{2Ψ−2}(10ϱ_0)⁴A_Π²/(5K).
*𝓡 ≤ Λ^{−15}μ_tot.* As x ≥ 1/(5Λ), ∫_{{J≥Ψ−4d}}𝔞²dr ≤ 5Λμ_tot. With e_♯ = e^{r}E_♯/conj X we have e' = (y_♯−2+c)e+e_♯Π̇, so |e||e'| ≤ 3ΛK𝔞²+𝔞_♯²|Π||Π̇|, and by (9.1), 1/τ ≤ Λ and (9.2) with Φ = 1: ∫χ_2𝔞_♯²|Π||Π̇|dr ≤ Cn_2⁴Λ·5Λμ_tot. So ∫χ_2(|e||e'|+|e|²)dr ≤ Λ^{3}μ_tot, and 𝔄²e^{−d/10} ≤ Λ^{5}e^{−d/10}μ_tot. ∎

**9.3.** By (N1), (N2) the negligible terms in Lemma 30 contribute to 𝓔 at most 𝔄²e^{−d/10} ≤ Λ^{−15}μ_tot.
*Fast r ∈ supp χ_2.* Lemma 30(a): 𝓟_ξ = χ_1E_♯e_ξã_ξ+negl., E_ξ = E_♯Πe_ξ(1+O(e^{−n_3/2})). So conj(𝓟_{−ξ})E_ξ = χ_1|E_♯|²Πconj(ã_{−ξ})ϵ_ξ(1+O(e^{−n_3/2})). We replace ã_{−ξ} by ã_0 and use Σψ^(ξ)ϵ_ξ = ψ(u) and Section 10 (with |ξ|, so that C_ψ appears): 
  |⟨conj(𝓟)E⟩| ≤ |E_♯|²|Π|{7|ψ|Π^*/|y|+CC_ψ(NxΠ^*/|y|²+Λ^{−20}Π^*/|y|)},
and |⟨conj(𝓟)𝓟⟩| has the same bound with |Π| replaced by CΠ^*/|y|. As |c_I|, |1−c| ≤ 3K², the integrand of 𝓔 is ≤ CK²𝔞_♯²Π^{*2}{|ψ|/|y|+C_ψNx/|y|²+C_ψΛ^{−20}/|y|}. Now (9.2) with 𝒰 = {fast r}:
— Φ(v) = 1_{{|y(v)|≥Y_0/25}}|ψ(u(v))|/|y(v)|. For v ∈ I(r) |ψ(u(r))| ≤ |ψ(u(v))|+ϖ^{−2}·2x(r)τ_J(r), τ_J ≤ 1, |y(v)| ≥ 0.98Y_0/16; so Φ_1 = Cϖ^{−2}x/Y_0. Contribution ≤ CK²n_2²{∫_{{J≥Ψ−4d}}𝔞²|ψ|1_{{|y|≥Y_0/25}}|y|^{−1}dr+ϖ^{−2}Y_0^{−1}μ_tot}.
— Φ = x (Φ_1 = 0), |y|^{−2} ≤ 256Y_0^{−2}: contribution ≤ CK²C_ψNn_2²Y_0^{−2}μ_tot ≤ K^{2960}Y_0^{−2}μ_tot.
— Φ = 1 ≤ 5Λx: contribution ≤ CK²C_ψn_2²Λ^{−19}μ_tot.
*Slow r ∈ 𝒮^+∩supp χ_2.* |c_I|, |1−c| ≤ 2ε_A. Lemma 30(b): 𝓟_ξ(r) = −∫_0^{τ_A}(χ_1E_ξ)(r+s)ds+negl. (s ≥ 0 is here a time). Where χ_1(r+s) ≠ 0, E_ξ(r+s) = (Ee_ξ)(r+s)(1+O(e^{−n_3/2})), and conj(e_{−ξ}(r+s))e_ξ(r+s') = ϵ_ξ(r)(1+O(|ξ|x(r)(s+s'))) for 0 ≤ s, s' ≤ τ_A, because |ξ||u(r+s)−u(r)| ≤ 2Ωx(r)s ≤ ΩY_0τ_A/Λ ≤ 1. Hence
  Σ_ξψ^(ξ)conj(E_{−ξ}(r+s))E_ξ(r+s') = conj(E(r+s))E(r+s'){ψ(u(r))+O(C_ψ(x(r)(s+s')+e^{−n_3/2}))}.
By (9.b) w(r)^{1/2}|E(r+s)| ≤ 1.2e^{−s}𝔞(r+s). *The factor e^{−s} makes ∫s e^{−s}ds = 1, so no factor τ_A appears.* With 2𝔞(r+s)𝔞(r+s') ≤ 𝔞(r+s)²+𝔞(r+s')², |ψ(u(r))| ≤ |ψ(u(r+s))|+2ϖ^{−2}x(r)s, x(r) ≤ 2x(r+s) and |y(r+s)| ≤ Y_0/12 we get
  ∫_{𝒮^+}χ_2w(|⟨conj(𝓟)E⟩|+|⟨conj(𝓟)𝓟⟩|)dr ≤ C∫_{{J≥Ψ−4d}}𝔞²|ψ|1_{{|y|≤Y_0/12}}dr+C(C_ψ+ϖ^{−2}+C_ψΛe^{−n_3/2})μ_tot.
Multiplication with Cε_A and addition of the two parts gives (9.3) with C_8 = 3000 (Λ^{−15} ≤ Y_0^{−1}). ∎

## 14. End of the proof  — cases (I), (II), conclusion PROVED

On supp χ_2 e' = (y_♯−2+c)e+e_♯Π̇, |e_♯| = 𝔞_♯; so (8.2) of the statement reads
(14.1)  Σ_ξψ^(ξ)𝔔(h_{−ξ},h_ξ) = ∫χ_2{ψ𝔞²(Im y_♯+c_I)+ψ𝔞_♯²Im(conj(Π)Π̇)−½∂_{iX}ψ𝔞²}dr+𝓔+𝓡.
(The left side is real, because 𝒟 = −𝒟, ψ^(−ξ) = conj ψ^(ξ) and 𝔔 is Hermitian.) By (8.1) of the statement and Section 13, ψ may be replaced by ψ_0 in the integral with an error ≤ Λ^{−20}∫χ_2(|e||e'|+K𝔞²)dr ≤ Λ^{−16}μ_tot. Where J ≥ Ψ−4d and χ_2 < 1 we have J ≤ Ψ−5d/2 and x𝔞² = (e^{−r}|h_0|)²/x ≤ 5Λ𝔄²e^{−d/2}; so
(14.2)  ∫_{{J≥Ψ−4d}}(1−χ_2)x𝔞²dr ≤ e^{−d/4}μ_tot.

**Case (I).** ψ_0 = −σχ_c (C_0 = 1). Let 𝔐 = ∫_{{J≥Ψ−4d}}χ_c𝔞²|y|dr. As |y| ≥ Λx and χ_c = 1 on the disc of radius ϖ/4, 𝔐 ≥ Λμ_c ≥ ΛK^{−1250}μ_tot. All r with J(r) ≥ Ψ−4d, χ_c(u(r)) ≠ 0 belong to 𝒩_c.
1. *Main part.* There σIm y ≥ φ_1|y|/10, |y_♯−y| ≤ K^6|y|/Λ, and |c_I| ≤ φ_1|y|/100: for |y| ≥ Y_0/20 because |c_I| ≤ 2K², for |y| < Y_0/10 because |c_I| ≤ CK³x+Λ^{−19}, x ≤ |y|/Λ, |y| ≥ ½. So −∫χ_2ψ_0𝔞²(Im y_♯+c_I)dr ≥ (φ_1/12)∫χ_2χ_c𝔞²|y|dr ≥ (φ_1/13)𝔐, by (14.2) and |y| ≤ 2Λx.
2. *The term with Π̇.* By (9.1) it is ≤ Cn_2²∫χ_2𝔞_♯²Π^{*2}χ_cτ^{−1}dr. We use (9.2) for the fast r with Φ(v) = 1_{{|y(v)|≥Y_0/25}}100K(d|y(v)|)^{1/2}χ_c(u(v)) (for v ∈ I(r) |y(v)| ≥ 0.98Y_0/16 and Φ(v) is, up to 2%, χ_c(u(v))/τ_J(r)) and for the slow r with Φ(v) = χ_c(u(v))/τ_S. Since |χ_c(u(r))−χ_c(u(v))| ≤ C_1ϖ^{−1}2x(r)τ(r) for v ∈ I(r), Φ_1 = Cϖ^{−1}x is admissible in both cases. By Section 12 both functions Φ are ≤ K^{501}Y_0^{−1/2}|y|χ_c where J ≥ Ψ−4d (for the second one δ_A ≤ Y_0^{−3}, |y| ≥ ½). So the term is ≤ Cn_2⁴(K^{501}Y_0^{−1/2}𝔐+ϖ^{−1}μ_tot) ≤ K^{4000}(Y_0^{−1/2}𝔐+μ_tot).
3. ½∫χ_2|∂_{iX}ψ_0|𝔞²dr ≤ C_1ϖ^{−1}μ_tot ≤ K^{200}μ_tot.
4. *𝓔.* By (9.3) with |ψ| ≤ χ_c+Λ^{−20}, 1/|y| ≤ 625Y_0^{−2}|y| for |y| ≥ Y_0/25, 1 ≤ 2|y|: |𝓔| ≤ K^{3000}{(625Y_0^{−2}+2ε_A)𝔐+(Y_0^{−1}+ε_A+Λ^{−18})μ_tot} ≤ K^{3000}Y_0^{−1}(𝔐+3μ_tot).
As Y_0^{1/2} ≥ K^{50000}, items 2 and 4 are ≤ (φ_1/100)𝔐+K^{4001}μ_tot, and with 𝓡 ≤ Λ^{−15}μ_tot
  −(8.2) ≥ (φ_1/20)𝔐−K^{4002}μ_tot ≥ (K^{−50}ΛK^{−1250}/20−K^{4002})μ_tot ≥ μ_tot,  since Λ ≥ K^{10^5}. ∎

**Case (II).** *Admissibility of ψ_0 = δχ_c.* In D(z_c,K^{−4}) A = f'/f is analytic and |F−F(z_c)| ≤ K^{−1}, |F(z_c)| ≥ 0.99. So |D^jX| ≤ C_jK^{1+4j} and e_a = exp(−(i/2)Im log F) (up to the sign) has |D^je_a| ≤ C_jK^{4j} on D(z_c,ω). Moreover |δ| ≤ |X| ≤ 2K^{−58} there. As K^{1+4j} ≤ ϖ^{−j} for j ≥ 1, |∂^jψ_0| ≤ C_jϖ^{−j} for all j ≥ 0, with C_0 = 1.
*On 𝒩_c:* |y| ≤ 2, so r ∈ 𝒮 (slow), x ≤ 2/Λ. Write X = x(cos θ e_a+sin θ e_b). By (1.4) and ⟨X,e_a⟩ > 0, |θ| ≤ |c_I| ≤ CK³x+Λ^{−19} ≤ CK³/Λ. So
(14.3)  |δ(γ(r))| = x|sin θ| ≤ CK³x/Λ.
Since iX = x(cos θ e_b−sin θ e_a), DXe_b = (1+|F|)e_b, DXe_a = (1−|F|)e_a and |∂_{iX}e_b| ≤ K³x,
(14.4)  ∂_{iX}δ = ⟨DX(iX),e_b⟩+⟨X,∂_{iX}e_b⟩ ≥ (1+|F|)x cos θ−K³x² ≥ 1.9x.
1. *Main part.* ∂_{iX}ψ_0 = χ_c∂_{iX}δ+δ∂_{iX}χ_c ≥ 1.9xχ_c−CK³(x/Λ)ϖ^{−1}x ≥ 1.9xχ_c−Λ^{−1}x (as x ≤ 2/Λ). So with (14.2) −½∫χ_2∂_{iX}ψ_0𝔞²dr ≤ −0.95μ_c+2Λ^{−1}μ_tot.
2. As |Im y_♯+c_I| ≤ 3 on 𝒩_c, |∫χ_2ψ_0𝔞²(Im y_♯+c_I)dr| ≤ CK³Λ^{−1}μ_tot.
3. As |Π||Π̇| ≤ Cn_2²δ_AΠ^{*2} ≤ Π^{*2} for slow r, (14.3) and (9.2) with Φ = x give |∫χ_2ψ_0𝔞_♯²Im(conj(Π)Π̇)dr| ≤ CK³Λ^{−1}n_2²μ_tot.
4. *𝓔.* |ψ| ≤ CK³x/Λ+Λ^{−20} at all times with J ≥ Ψ−4d; so (9.3) gives |𝓔| ≤ K^{3000}(Λ^{−1/2}+Y_0^{−1}+ε_A)μ_tot ≤ 3K^{3000}Y_0^{−1}μ_tot ≤ μ_tot/(100n_c), because n_c ≤ K^{1250} and Y_0 ≥ K^{10^5}. *Here C_1' > C_8+1260 is needed.*
Together with 𝓡 and the error Λ^{−16}μ_tot: (8.2) ≤ −0.95μ_c+0.02μ_tot/n_c ≤ −0.9μ_tot/n_c < −μ_tot/(2n_c), since μ_c ≥ μ_tot/n_c. ∎

**Conclusion.** By Lemma 29 one of the two cases occurs. So |Σ_{ξ∈𝒟}ψ^(ξ)𝔔(h_{−ξ},h_ξ)| ≥ μ_tot/(2n_c) ≥ Λ^{−5}𝔄²/(2K^{1250}) ≥ Λ^{−6}e^{−2Λ} ≥ e^{−3Λ}. As Σ|ψ^(ξ)| ≤ C_ψ ≤ ϖ^{−2}, there is ξ ∈ 𝒟 with |𝔔(h_{−ξ},h_ξ)| ≥ e^{−4Λ}. The functions h_{±ξ} are of the form 4.1 with Υ = Πp_{±ξ}, of degree ≤ n_2+n_3 ≤ Λ; the coefficients of p_{±ξ} are ≤ Σ_j(Ω(1+|u_0|))^j/j! ≤ exp(16ΩMΛ), so those of Υ are ≤ (n_3+1)exp(16ΩMΛ) ≤ e^{Λ²}. They satisfy V_{h_{±ξ}}(t_i) = 0 for 1 ≤ i ≤ k+2. By the reduction in Section 2, Proposition 25 holds if there is a generic ζ of type A. A generic ζ exists by Lemma 26; if it is of type B, use Section 4. **This proves Proposition 25.** ∎

## Appendix A. The estimates of [A], Section 7.9 (type B), re-derived in compact form

Notation of Section 4; t = t_i, q = γ(t), x_c = x(t) ≤ 2x_d, κ = κ_t (κ = 1 if t = r_a), e_b = κie_a, ζe_a = a+ib, ζe_b = κ(−b+ia), φ_1Λ ≤ |a|, |b| ≤ 2Λ. ϵ = K^{70}m/Λ bounds all errors "K³ϖ" of Lemma 23. y_j = (ζ+m_j/(γ−q)+2/u)X; V̇_j = y_jE_j, Ė_j = (y_j−2)E_j, ẏ_j = (1−conj c)y_j−m_jX²/(γ−q)²−2X²/u².

**A.1 Incoming side,** r_0 ≤ r ≤ t: q−γ = Ae_a+Be_b, dA/dr = −X_a. With G(A) = a−1/X_a, dJ_ζ/dA = −G+κbX_b/X_a, and ∫2Λ|X_b|X_a^{−1}dA ≤ CΛ(x_c+ϵϖ_2) ≤ D_1/2 by Lemma 23(a). So (7.24) and J_ζ(t^♯) ≥ Ψ−D_1 give ∫_{A(t^♯)}^{A}G ≥ ½νΛ(A−A(t^♯))−3D_1. For A = ϖ_2 the right side is ≥ ⅓K^{10}m; so G(A_3) ≥ νΛ/4 for some A_3 ≤ ϖ_2, and a > 0.
X_a increases with A up to an error CK^{3/2}x_c^{1/2}ϖ_2+Cϵϖ_2 ≤ Λ^{−1.4} (Λ ≥ m^{20}K^{1000}). Hence, for A' ≤ A'' ≤ 40ϖ_2: G(A')^+ ≤ G(A'')^++Λ^{2/3} (if X_a(A') < 1/(4Λ), then G(A') < 0). In particular G ≥ νΛ/5 on [ϖ_2,40ϖ_2].
For A ≥ m/(10Λ) (so x_c/A ≤ 20Y_0/m): y_j = X_a[(a−m_j/A)+ib+O(ΛKY_0/m)], dJ_j/dA = −G+m_j/A+O(ΛY_0/m). The derivative is > 0 for A ≤ m/(4Λ) and < 0 for A ≥ ϖ_2. So the maximum of J_j over [m/(10Λ),40ϖ_2] is at an interior point A_j with G(A_j) = m_j/A_j+O(ΛY_0/m) > 0, X_a(A_j) ≥ 1/(2Λ), m_j/(2.1Λ) ≤ A_j ≤ ϖ_2. Integration from A_j gives, with p(τ) = τ−1−log τ,
 J_j(A) ≤ J_j(A_j)−m_jp(A/A_j)+K^{62}Y_0 for A ≥ m/(10Λ), and J_j(A) ≤ J_j(A_j)+m_j+m_jlog(0.11/0.47)+K^{62}Y_0+D_1 ≤ J_j(A_j)−m/4 for A < m/(10Λ).
So 𝒩_j∩{r<t} ⊂ {|A/A_j−1| ≤ δ_p}, δ_p = K^{33}(Y_0/m)^{1/2}. For ½ ≤ A/A_j ≤ 2: X_a ≥ 1/(5Λ), |Im y_j| ≥ ½φ_1ΛX_a with the sign of b, |y_j| ≤ 12ΛX_a, |y_j−2| ≥ (φ_1/20)S with S = ΛX_a+m_jX_a/A+2 (use Im y_j if 8ΛX_a ≥ m_jX_a/A+2, otherwise Re(2−y_j)), and |1−conj c| ≤ 2X_a/A. As X_a/A ≤ S/m_j and |y_j| ≤ 12S,
(A.1)  2|ẏ_j||y_j−2|^{−2} ≤ Cφ_1^{−2}m_j^{−1} ≤ ε_B := K^{103}/m.

**A.2 Exit side,** r ≥ t, i ≤ k: γ−q = Ae_a+Be_b, dB/dr = X_b ≥ 1.9B, Re ζ(γ−q) = aA−κbB.
*κb < 0:* at the time r_3 with B = K^{−80}, J_ζ(r_3) ≤ Ψ ≤ J_ζ(t^♯)+D_1 forces r_3−t^♯ ≥ ½K^{−130}Λ−D_1−4, and r_3−t ≤ C+log(1/x_c). The curve needs ≤ D_1+4 units of time for the length 1/Λ before t^♯ (J_ζ ≤ Ψ there), so x(t^♯) ≥ exp(−K³D_1), log(1/x_c) ≤ 3K²(t−t^♯)+K³D_1. Hence t−t^♯ ≥ K^{−134}Λ, and J_j(r) ≤ J_ζ(t^♯)+2+2Λϖ_2−K^{−134}Λ < Ψ_j−K for r ≥ t, |γ(r)−q| < ϖ_2: 𝒩_j has no times ≥ t.
*κb > 0:* for B ≥ m/(10Λ) y_j = X_b[(m_j/B−|b|)+iκa+O(ΛK²Y_0/m)], dJ_j/dB = m_j/B−|b|−1/X_b+O(ΛK²Y_0/m), 0 < 1/X_b ≤ 0.53/B. So there is a maximum point B_j = (m_j/|b|)(1+O(K^{52}Y_0/m)), 𝒩_j∩{r ≥ t} ⊂ {|B/B_j−1| ≤ δ_p}, and there ΛX_b ≥ m/5, |Im y_j| ≥ ½φ_1ΛX_b with the sign of κa, i.e. of b (a > 0), |y_j−2| ≥ |y_j|/2, and (A.1) holds again.

**A.3 Positivity.** So Im y_j has the sign σ = sign b on all of 𝒩_j. As h_j(q) = 0, for r < t (r after the last exit phase before t) Ṽ_j = −∫_r^tdV and for r ∈ E_i Ṽ_j = ∫_t^rdV are, after two integrations by parts, V_0+R_1+R_2 with V_0 = E_j(1+2χ_j/(y_j−2)), R_1 = ∓2∫E_jχ_jẏ_j(y_j−2)^{−2}du over [r,t] resp. [t,r], and w^{1/2}|R_2| ≤ Λ^Ce^{Ψ_j−K/2}. The main term has the density 𝔞_j²|y_j|²|y_j−2|^{−2}(Im y_j+c_I), 𝔞_j = w^{1/2}|E_j|. On 𝒩_j |y_j| ≥ φ_1/20, |c_I| ≤ K^5Y_0/m, Λx ≥ 1/5; so σ·density ≥ (φ_1²/1700)(φ_1Λx/4)𝔞_j² ≥ 4φ_1⁴𝔞_j²(1+Λx), and σ·(main term) ≥ 4M_j up to negligible terms.
w(r)^{1/2}|R_1(r)| ≤ ε_B∫Θ(r,v)𝔞_j(v)dv with Θ(r,v) = (w(r)/w(v))^{1/2} = e^{r−v}x(v)/x(r) ≤ 2e^{−(v−r)} for r_0 ≤ r < v < t (monotonicity of X_a), ≤ 3e^{−(r−v)} for t < v < r (Lemma 16(b)), ≤ K^{70}(m/Y_0)e^{−(v−r)/2} for r < r_0, v ∈ 𝒩_j (if x(r) ≥ x_d/10 because x(v) ≤ K^{64}m/Λ; if x(r) < x_d/10 because c_R ≥ ½, up to one unit of time, until x = x_d/10). As x and |y_j| are comparable on each side of 𝒩_j,
 ∫_{𝒩_j}w|R_1||y_jE_j|dr ≤ Cε_B∫_{𝒩_j}Λx𝔞_j²dr ≤ K^{310}m^{−1}M_j, ∫w(|V_0||R_1|+|R_1|²)|α̇|dr ≤ (K^{420}m^{−1}+K^{560}Y_0^{−2})M_j.
Both are ≤ K^{−50}M_j. So σ𝔔(h_j,h_j) ≥ 3M_j.
**A.4 Different j.** 0 ≤ d(AG)/dA ≤ 5Λ between A_j and A_l (up to small errors; use λ'A ≤ X_a+ϵA and X_a ≥ 1/(2Λ)−Λ^{−1.4} there), and A_jG(A_j) = m_j+O(K^{61}Y_0). So |A_j−A_l| ≥ m_1/(6Λ), m_1 = ⌊m^{3/4}⌋, which is ≥ K^{−61}m^{−1/4}max(A_j,A_l) ≫ δ_pmax(A_j,A_l), because m ≥ K^{1000}Y_0². The same holds for B_j, B_l. So 𝒩_j∩𝒩_l = ∅, only the terms with R_{1j} or R_{1l} are left in 𝔔(h_j,h_l), and as in A.3 |𝔔(h_j,h_l)| ≤ K^{−46}(M_jM_l)^{1/2} (x differs on 𝒩_j, 𝒩_l at most by a factor K^{65}). With k+3 ≤ 2K^{44} functions σ𝔔(h,h) ≥ Σ|c_j|²M_j(3−2K^{−2}−e^{−K/4}) ≥ Σ|c_j|²M_j. ∎

## 15. Remarks for the authors

1. *No statement of Part B had to be corrected.* Points at which the text must be careful: (i) in 7.1 the function w^{1/2}E_ξ is not negligible where J ≤ Ψ−d, because x can be as small as e^{−T}; only w^{1/2}V̇_ξ is; so (7.b) must be proved by cutting V̇_ξ (Section 9). (ii) In the analogue of Lemma 24, step 2, the variation of c_R must be estimated by (1.1), i.e. with the factor e^{−(r_1−v)}, and not by "Λ^{−38}·time", because T may be as large as e^{M} (see (5.a)). (iii) In 9.3 the factor e^{−s} from w(r)^{1/2} is needed; a bound with τ_A instead of ∫s e^{−s}ds would lose the factor ε_A. (iv) In 6.2(c) the property (Z1') is used at the time r = 0, and in 6.2(a) for all r ≤ r_2, also for r > r_Λ.
2. *Where the size of the constants is used:* C_1' > C_8+1260 only in Case (II), item 4; Y_0^{1/2} ≥ K^{5000} in Case (I), item 2, and in (7.e); C_2' ≥ 10C_1' for ε_A ≤ Y_0^{−8}, τ_A ≥ 100d and δ_A ≤ Y_0^{−3}; C_3' ≥ 4C_2' in step 2 of Lemma 27; Λ large against all other powers in Lemma 27, (14.1), Case (I).
3. *What was not checked:* the given statements 3.2, 3.3 (that Lemmas 14–19 of [A] hold for the longer curves and with (g4) of 3.1), and the use of Proposition 25 for a probability estimate.

