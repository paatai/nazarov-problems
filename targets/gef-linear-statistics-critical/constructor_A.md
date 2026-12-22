Curated by Paata Ivanisvili

# N078 (P067-Q8): the rate function of smooth linear statistics at the critical scale t ≍ r

Target `gef-linear-statistics-critical`. Constructor A, Tuesday 22 December 2026 (Pacific time; started 01:14 PT).

**Status: PROVED (awaiting hostile audit and blind reconstruction).** For every real h ∈ C²_0, h ≢ 0, and every κ > 0 the limit lim r^{−2}log P{±r n̄(r,h) > κr} exists and equals −J_±(κ), where J_+ is the Legendre-type transform of θ ↦ ∫_ℂp(θΔh/2π)dA over 0 ≤ θ < 4/A_+, A_+ = max(−Δh), and p is the pressure p(s) = lim L^{−2}log E exp(s∫_{[0,L]²}(U−E U)dA), which is finite for s > −2/π and infinite for s < −2/π. The linear part of the rate is identified: J_+(κ) = 4κ/A_+−P_+(4/A_+) beyond an explicit κ_c ∈ (0,∞], and J_+ is the minimum of a functional with a "spread" part ∫p*(m) and a concentrated part (4/A_+)μ. Not claimed: a closed formula, differentiability of p, finiteness of p(−2/π) or of κ_c. Together with the target `gef-linear-statistics-2` (t = cr³, under review) and the project's verified results for all other ranges of t ≳ r this answers both questions left open on the sheet. Nothing from the other target is used.

---

## 1. Claims

> **Definitions.** ζ_k independent standard complex Gaussian (density π^{−1}e^{−|w|²}), F(z) = Σζ_kz^k/√k!, 𝒵 its zero set; Ū(z) = log|F(z)|−|z|²/2+γ/2 (so E Ū = 0); Q_L = [0,L]²; Z_L(s) = E exp(s∫_{Q_L}Ū dA) ∈ (0,∞]. h ∈ C²(ℂ) real with compact support, h ≢ 0; A_+ = max(−Δh), A_− = max Δh (both > 0); n(r,h) = Σ_{a∈𝒵}h(a/r), n̄ = n−E n.
>
> **Theorem 1.** (a) For s > −2/π the limit p(s) = lim_{L→∞}L^{−2}log Z_L(s) exists and is finite; for s < −2/π the limit is +∞. (b) p is convex, p(0) = 0, p ≥ 0. (c) For s < 0, s ≠ −2/π, p(s) = sup_{L>0}L^{−2}log Z_L(s).
>
> **Theorem 2.** Let P_+(θ) = ∫_ℂp(θΔh/2π)dA, 0 ≤ θ < 4/A_+. For every κ > 0
>  lim_{r→∞}r^{−2}log P{r n̄(r,h) > κr} = −J_+(κ), J_+(κ) = sup_{0≤θ<4/A_+}(θκ−P_+(θ)),
> and the same with ≥. J_+ is finite, convex, continuous and strictly increasing on (0,∞), J_+(0+) = 0, J_+(κ) ≤ 4κ/A_+, J_+(κ)/κ → 4/A_+ as κ → ∞. Similarly lim r^{−2}log P{r n̄(r,h) < −κr} = −J_−(κ), J_− being the function J_+ of −h (with A_− in place of A_+).
>
> **Theorem 3.** Let P_+(4/A_+) = lim_{θ↑4/A_+}P_+(θ), κ_c ∈ (0,∞] the limit of the left derivative of P_+ at θ ↑ 4/A_+, p*(m) = sup_{s>−2/π}(sm−p(s)), D an open disc containing supp h.
> (a) If κ_c < ∞, then P_+(4/A_+) < ∞ and J_+(κ) = 4κ/A_+−P_+(4/A_+) for κ ≥ κ_c. For κ < κ_c the supremum is attained at some θ < 4/A_+.
> (b) J_+(κ) = min{∫_Dp*(m)dA+(4/A_+)μ : m ∈ L¹(D), μ ≥ 0, (1/2π)∫_DmΔh dA+μ = κ}; the minimum is attained, with μ = 0 if κ ≤ κ_c, κ < ∞, and with μ = κ−κ_c if κ > κ_c.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Lemmas 1–6, 8–11, 14, Propositions 7, 12, 13, Theorems 1–3 | [proved]; the finiteness of p on all of (−2/π,∞) uses the Seip–Wallstén theorem |
| heuristics on p near −2/π (Section 12) | [heuristic], not used |

*Black boxes.* (SW) Seip–Wallstén (K. Seip, J. Reine Angew. Math. 429 (1992) 91–106; K. Seip, R. Wallstén, ibid. 107–113), for square lattices: if L_1² > π there is c(L_1) > 0 such that for every finite set {z_1,…,z_N} in a translate of L_1ℤ² all eigenvalues of (K(z_j,z_k))_{j,k}, K(z,w) = exp(zw̄−|z|²/2−|w|²/2), are ≥ c(L_1). (The deduction from the interpolation theorem is written out in the project's paper `paper/gef-deviations/main.tex`, Lemma 3.4(b).) (GE) the Gärtner–Ellis theorem.

*Notation.* C, c > 0: absolute constants that may change. In Sections 6 and 7 the letter κ denotes a small parameter C_δε, not the size of the deviation, which is called x there. g = Δh, g_r(z) = g(z/r), G = ‖g‖_∞, supp h ⊂ D(0,R_0), R_0 ≥ 1. g_± are the positive and negative parts, both not identically 0. θ_c := 2/(πA_+). F̂(z) = F(z)e^{−|z|²/2}, U = log|F̂|. By Green's formula and ∫g dA = 0, almost surely
 (2.1) X_r := 2πr²n̄(r,h) = ∫g_rŪ dA = ∫g_r log|F̂|dA.
So {r n̄ > κr} = {X_r > 2πκr²}. For ε ≥ 0 and v ∈ ℂ let ψ_ε(v) = ½log(|v|²+ε²), ψ̄_ε = ψ_ε+γ/2, R_ε(v) = ψ_ε(v)−log|v| = ½log(1+ε²/|v|²) ≥ 0.

## 3. Preliminaries
**3.1. Splitting.** Let W be a complex white noise on ℂ (E W(φ)W(χ)‾ = ∫φχ̄, E W(φ)W(χ) = 0). With e_k(z) = z^ke^{−|z|²/2}/√k! we realize ζ_k = π^{−1/2}W(ē_k), and for a Borel set Σ we put ζ_k^Σ = π^{−1/2}W(1_Σē_k), F_Σ = Σζ_k^Σz^k/√k!, F̂_Σ = F_Σe^{−|z|²/2}. As in Section 3 of `targets/jlm-critical-scale/constructor_A.md` (short computation: K(z,w) = Σe_k(z)ē_k(w), π^{−1}∫e_kē_l = δ_kl) F_Σ is entire, F̂_Σ(z) = π^{−1/2}W(1_ΣK(z,·)) a.s. for each z, and
- (N1) F_{Σ∪Σ'} = F_Σ+F_{Σ'} for disjoint Σ,Σ', F_Σ and F_{Σ'} are independent, F_ℂ = F;
- (N2) E F̂_Σ(z)F̂_{Σ'}(z')‾ = π^{−1}∫_{Σ∩Σ'}K(z,y)K(z',y)‾dA(y), Var F̂_Σ(z) ≤ min{1,e^{−dist(z,Σ)²}}, |K(z,y)| = e^{−|z−y|²/2};
- (N3) the law of |F̂_Σ(·+w)| is that of |F̂_{Σ−w}|, w ∈ ℂ (because K(z+w,y+w) = K(z,y)e^{i Im(zw̄)}e^{−i Im(yw̄)}).

**Lemma 1.** ξ denotes a standard complex Gaussian variable.
(a) |ψ_ε(v)−ψ_ε(v')| ≤ |v−v'|/(2ε). For 0 ≤ ε ≤ 1, |ψ_ε(v)| ≤ log_−|v|+|v|, and |ψ_ε(v)| ≤ log(1/ε)+|v| if ε > 0.
(b) For b ∈ ℂ, κ > 0: max{log|b|, log κ−γ/2} ≤ E log|b+κξ| ≤ ψ_κ(b), and Var log|b+κξ| ≤ C.
(c) For every δ > 0 there is C_δ ≥ 1 with ψ_ε(b) ≤ E log|b+C_δεξ|+δ for all b ∈ ℂ and ε > 0.
*Proof.* (a) |∇ψ_ε(v)| = |v|/(|v|²+ε²) ≤ 1/(2ε); log|v| ≤ ψ_ε(v) ≤ ½log(1+|v|²) ≤ |v| and ψ_ε ≥ log ε. (b) Averaging over arg ξ gives max(log|b|,log(κ|ξ|)), whose mean is ≥ both terms (E log|ξ| = −γ/2). The upper bound is Jensen's inequality: E log|b+κξ| ≤ ½log E|b+κξ|². For the variance let κ = 1 (scaling), c_b = log max(1,|b|). Then log|b+ξ|−c_b ≤ log(1+|ξ|) ≤ |ξ|. For t ≥ log 2, P{|b+ξ| ≤ e^{−t}max(1,|b|)} ≤ 2e^{−2t}: if |b| ≤ 1 because the density of ξ is ≤ 1/π; if |b| > 1 because on this event |ξ| ≥ |b|/2, where the density is ≤ π^{−1}e^{−|b|²/4}, and |b|²e^{−|b|²/4} ≤ 2. So E(log|b+ξ|−c_b)² ≤ C. (c) By scaling let ε = 1. If 1+|b|² ≤ C_δ²e^{−γ}, then ψ_1(b) ≤ log C_δ−γ/2 ≤ E log|b+C_δξ|. Otherwise ψ_1(b)−log|b| = ½log(1+|b|^{−2}) ≤ ½(C_δ²e^{−γ}−1)^{−1} ≤ δ if C_δ is large, and log|b| ≤ E log|b+C_δξ|. ∎

**Lemma 2 (lattices).** Let L_1² > π. There is C_* = C_*(L_1) such that for distinct points z_1,…,z_N of a translate of L_1ℤ² the density of (F̂(z_j))_j at v ∈ ℂ^N is ≤ Π_jφ(v_j), φ(v) = C_*e^{−|v|²/C_*}. Let A ⊂ ℂ be a bounded Borel set, θ : A×ℂ → [−∞,∞) Borel with ∫_A|θ(z,F̂(z))|dA < ∞ a.s. Then
 (3.1) E exp∫_Aθ(z,F̂(z))dA ≤ sup_yΠ_{z∈A∩(y+L_1ℤ²)}∫_ℂe^{L_1²θ(z,v)}φ(v)dA(v),
and if θ ≥ 0 each factor on the right may be replaced by 1+∫_ℂ(e^{L_1²θ(z,v)}−1)φ(v)dA(v). The number of factors is ≤ L_1^{−2}|A+[0,L_1)²|.
*Proof.* The covariance matrix (K(z_j,z_k)) has eigenvalues ≥ c(L_1) by (SW) (for L_1 = 3 Gershgorin's theorem suffices, because Σ_{m≠0}e^{−9|m|²/2} < 0.05) and ≤ Σ_me^{−L_1²|m|²/2}; this gives the density bound, for every subset of the points as well. ∫_Aθ dA is the mean over y ∈ [0,L_1)² of L_1²Σ_{z∈A∩(y+L_1ℤ²)}θ(z,F̂(z)); apply Jensen's inequality to exp, take expectations and use the density bound. If θ ≥ 0, write e^{L_1²θ} = 1+(e^{L_1²θ}−1), expand the product over subsets of the points and use the density bound for each subset. ∎

**Lemma 3.** (a) For every s > −2/π there is C(s), locally bounded in s, with log Z_L(s) ≤ C(s)L² for L ≥ 1. (b) For all bounded Borel A and 0 ≤ ε ≤ 1, log E exp(⅛∫_A|ψ̄_ε(F̂)|dA) ≤ C|A+[0,3)²|; for ε ∈ (0,1], λ ≥ 0, log E exp(λ∫_A|ψ̄_ε(F̂)|dA) ≤ C(λ,ε)|A+[0,3)²|. (c) log E exp(⅛∫_AR_ε(F̂)dA) ≤ ω_0(ε)|A+[0,3)²| with ω_0(ε) → 0 as ε → 0.
*Proof.* Use (3.1). (a) If s < 0 choose L_1 with π < L_1² < 2/|s|; then ∫|v|^{sL_1²}φ(v)dA < ∞. If s ≥ 0 take L_1 = 3. (b) L_1 = 3, Lemma 1(a), 9/8 < 2. (c) L_1 = 3 and the second form of (3.1): e^{(9/8)R_ε} = (1+ε²/|v|²)^{9/16}, and ∫[(1+ε²/|v|²)^{9/16}−1]φ dA → 0 by dominated convergence. ∎

## 4. Exact supermultiplicativity for negative s
**Lemma 4.** Let s < 0, ε ≥ 0, and let A, B be disjoint bounded Borel sets. Then
 E exp(s∫_{A∪B}ψ̄_ε(F̂)dA) ≥ E exp(s∫_Aψ̄_ε(F̂)dA)·E exp(s∫_Bψ̄_ε(F̂)dA) (values in (0,∞]).
*Proof.* It suffices to treat ψ_ε. Let first ε > 0. For δ > 0 divide ℂ into squares of side δ with centres z_j and put a_j = |A∩square_j|, b_j = |B∩square_j|. As F̂ is continuous, Σ_ja_jψ_ε(F̂(z_j)) → ∫_Aψ_ε(F̂) as δ → 0, similarly for B, and exp(s·) of these sums is bounded, since ψ_ε ≥ log ε. So it suffices to prove the inequality for the sums. Let V_i, i ∈ I = I_A⊔I_B, be the variables F̂(z_j), listed once for A and once for B, and β_i = |s|a_j or |s|b_j; we may assume β_i > 0. For x ≥ 0, (x+ε²)^{−β/2} = ∫_0^∞e^{−u(x+ε²)}dν_β(u), dν_β(u) = u^{β/2−1}du/Γ(β/2). So for I' ⊂ I
 E Π_{i∈I'}(|V_i|²+ε²)^{−β_i/2} = ∫Π_{i∈I'}e^{−u_iε²}dν_{β_i}(u_i) E exp(−Σ_{I'}u_i|V_i|²), E exp(−Σ_{I'}u_i|V_i|²) = det(1+M_{I'})^{−1}, M = (√(u_iu_k)E V_iV̄_k)_{i,k}.
By Fischer's inequality det(1+M_I) ≤ det(1+M_{I_A})det(1+M_{I_B}). Integrate. For ε = 0 let ε ↓ 0: e^{sψ_ε} increases to e^{s log|·|}, and monotone convergence applies. ∎

For s ∈ ℝ, ε ≥ 0, L > 0 let a_L^ε(s) = L^{−2}log E exp(s∫_{Q_L}ψ̄_ε(F̂)dA), a_L = a_L^0 = L^{−2}log Z_L. All a_L^ε are convex in s and vanish at s = 0. Let m_ε = E ψ̄_ε(F̂(z)) = ½E log(1+ε²/|ξ|²) ≥ 0; m_0 = 0 and m_ε → 0 as ε → 0. By Jensen's inequality a_L^ε(s) ≥ sm_ε, in particular a_L ≥ 0.

**Corollary.** For s < 0 and ε ≥ 0, lim_{L→∞}a_L^ε(s) = sup_{L>0}a_L^ε(s) =: p_ε(s) ∈ (−∞,∞], and for s < 0
 (4.1) p_ε(s) ↑ p_0(s) as ε ↓ 0.
*Proof.* Q_L contains ν² disjoint translates of Q_ℓ, ν = ⌊L/ℓ⌋, and the rest B of Q_L has E exp(s∫_Bψ̄_ε) ≥ e^{−|s|m_ε|B|}. By Lemma 4 and (N3) L²a_L^ε(s) ≥ ν²ℓ²a_ℓ^ε(s)−|s|m_ε(L²−ν²ℓ²), so liminf_La_L^ε(s) ≥ a_ℓ^ε(s) for every ℓ. For (4.1): for s < 0 a_L^ε(s) increases to a_L(s) as ε ↓ 0 (monotone convergence), and suprema may be interchanged. ∎

The interchange of the limits L → ∞ and ε → 0 in (4.1) is the point of Lemma 4.

## 5. Regularized functionals: independent blocks and large deviations
Let w_1,w_2 : ℂ → ℝ be bounded Borel functions with bounded supports, ε_1,ε_2 ∈ (0,1], ε = min(ε_1,ε_2), |w_1|+|w_2| ≤ B. For ℓ ≥ 1 and k ∈ ℤ² let Q_{(k)} = ℓ(k+(0,1)²). Put
 S = ∫(w_1ψ̄_{ε_1}(F̂)+w_2ψ̄_{ε_2}(F̂))dA, S^{(ℓ)} = Σ_kY_k, Y_k = ∫_{Q_{(k)}}(w_1ψ̄_{ε_1}(F̂_{Q_{(k)}})+w_2ψ̄_{ε_2}(F̂_{Q_{(k)}}))dA.
By (N1) the Y_k are independent. Let Ω be the union of the squares Q_{(k)} on which w_1,w_2 do not both vanish.

**Lemma 5.** log E exp(λ|S−S^{(ℓ)}|) ≤ C(1+λ²B²/ε²)|Ω|/ℓ for λ ≥ 0, ℓ ≥ 1.
*Proof.* For z ∈ Q_{(k)} let Ĝ(z) = F̂(z)−F̂_{Q_{(k)}}(z) = F̂_{ℂ∖Q_{(k)}}(z) and d(z) = dist(z,∂Q_{(k)}). By Lemma 1(a) |S−S^{(ℓ)}| ≤ (B/2ε)∫_Ω|Ĝ|dA. By (N2), for z ∈ Q_{(k)}, z' ∈ Q_{(j)} (k = j allowed),
 |E Ĝ(z)Ĝ(z')‾| ≤ π^{−1}∫_{|y−z|≥d(z),|y−z'|≥d(z')}e^{−|y−z|²/2−|y−z'|²/2}dA(y) ≤ e^{−d(z)²/4−d(z')²/4}π^{−1}∫e^{−|y−z|²/4−|y−z'|²/4}dA(y) = 2e^{−d(z)²/4−d(z')²/4−|z−z'|²/8}.
Let H(z) = e^{d(z)²/8}Ĝ(z) on Ω. Its covariance operator T on L²(Ω) has a kernel bounded by 2e^{−d(z)²/8−d(z')²/8−|z−z'|²/8}; so ‖T‖ ≤ 16π by Schur's test and tr T ≤ 2∫_Ωe^{−d²/4}dA ≤ C|Ω|/ℓ (on a square of side ℓ, ∫e^{−d²/4} ≤ 4ℓ∫_0^∞e^{−x²/4}dx). For λ' ≥ 0 and μ = 1/(32π), λ'|Ĝ| = λ'e^{−d²/8}|H| ≤ (λ'²/4μ)e^{−d²/4}+μ|H|², hence
 E exp(λ'∫_Ω|Ĝ|dA) ≤ exp((λ'²/4μ)∫_Ωe^{−d²/4}dA)·E exp(μ∫_Ω|H|²dA), E exp(μ∫_Ω|H|²dA) = det(1−μT)^{−1} ≤ e^{2μ tr T}.
Put λ' = λB/(2ε). ∎

By Jensen's inequality E e^{λY} ≤ (E e^Y)^λ for Y ≥ 0 and 0 ≤ λ ≤ 1; so also
 (5.1) log E exp(λ|S−S^{(ℓ)}|) ≤ λC(1+B²/ε²)|Ω|/ℓ for 0 ≤ λ ≤ 1.

**Lemma 6** (large deviations without differentiability; Lemma 7 of `targets/jlm-critical-scale/constructor_A.md`). Let t = t(r) → ∞ as r → ∞. Let Z_r, Z_{r,ℓ} (ℓ = 1,2,…, r ≥ r_ℓ) be real random variables, for each r on one probability space, with
(H1) Λ_ℓ(θ) = lim_rt^{−1}log E e^{θtZ_{r,ℓ}} exists and is finite for all θ ∈ ℝ, and Λ_ℓ is differentiable;
(H2) limsup_rt^{−1}log E e^{λt|Z_r−Z_{r,ℓ}|} → 0 as ℓ → ∞, for every λ ≥ 0.
Then Λ(θ) = lim_rt^{−1}log E e^{θtZ_r} exists, is finite and equals lim_ℓΛ_ℓ(θ) for all θ ∈ ℝ. If Λ* is finite on ℝ, (Z_r) satisfies the large deviation principle with speed t and good rate function Λ*.
*Proof.* Write ε_ℓ(λ) for the upper limit in (H2), Λ̄, Λ̲ for the upper and lower limits of t^{−1}log E e^{θtZ_r}. For p > 1, q = p/(p−1), Hölder's inequality gives Λ̄(θ) ≤ p^{−1}Λ_ℓ(pθ)+q^{−1}ε_ℓ(q|θ|) and Λ_ℓ(θ/p) ≤ p^{−1}Λ̲(θ)+q^{−1}ε_ℓ(q|θ|/p). So Λ̄, Λ̲ are finite and, with λ⁺ = limsup_ℓΛ_ℓ, λ⁻ = liminf_ℓΛ_ℓ, λ⁺(θ/p) ≤ p^{−1}Λ̲(θ), Λ̄(θ/p) ≤ p^{−1}λ⁻(θ). λ⁺ and Λ̄ are finite and convex, hence continuous; p ↓ 1 gives λ⁺ ≤ Λ̲ ≤ Λ̄ ≤ λ⁻ ≤ λ⁺.
Upper bound for closed sets: (GE), first part. Lower bound: let y ∈ ℝ. *limsup_ℓΛ_ℓ*(y) ≤ Λ*(y):* with B = max Λ*(y±1) one has yθ−Λ(θ) ≤ B−|θ|, so for Θ = B+2 and large ℓ the concave function yθ−Λ_ℓ(θ), which is 0 at 0, is ≤ −1 at ±Θ and thus negative for |θ| ≥ Θ; hence Λ_ℓ*(y) = max_{|θ|≤Θ}(yθ−Λ_ℓ(θ)) → max_{|θ|≤Θ}(yθ−Λ(θ)). If (y−2η,y+2η) lies in the open set O, then P{Z_r ∈ O} ≥ P{|Z_{r,ℓ}−y| < η}−P{|Z_r−Z_{r,ℓ}| ≥ η}; by (GE) the first term has exponential rate ≥ −Λ_ℓ*(y), the second ≤ −λη+ε_ℓ(λ) for every λ. Take λ = (Λ*(y)+2)/η, then ℓ → ∞. ∎

For ε ∈ (0,1] let ã_ℓ^ε(s) = ℓ^{−2}log E exp(s∫_{(0,ℓ)²}ψ̄_ε(F̂_{(0,ℓ)²})dA). It is finite for all s ∈ ℝ (Lemma 1(a) and Gaussian tails), hence real-analytic and convex.

**Proposition 7.** (a) For ε ∈ (0,1] and every s ∈ ℝ, p_ε(s) := lim_{L→∞}a_L^ε(s) exists, is finite, and equals lim_{ℓ→∞}ã_ℓ^ε(s). (For s < 0 it is the function of the Corollary.)
(b) Let ε_1,ε_2 ∈ (0,1] and S_r = ∫[(g_r)_+ψ̄_{ε_1}(F̂)−(g_r)_−ψ̄_{ε_2}(F̂)]dA. As r → ∞, S_r/r² satisfies the large deviation principle with speed r² and rate function Λ*, where for θ ∈ ℝ
 Λ(θ) = lim_{r→∞}r^{−2}log E e^{θS_r} = ∫_ℂ[p_{ε_1}(θg_+)+p_{ε_2}(−θg_−)]dA,
and Λ* is finite on ℝ.
*Proof.* (a) Lemma 6 with r = L, t = L², Z_L = L^{−2}∫_{Q_L}ψ̄_ε(F̂)dA, Z_{L,ℓ} = L^{−2}Σ_k∫_{Q_{(k)}}ψ̄_ε(F̂_{Q_{(k)}})dA, k ∈ {0,…,ν−1}², ν = ⌊L/ℓ⌋. By (N3) the ν² summands are identically distributed; so (H1) holds with Λ_ℓ = ã_ℓ^ε. (H2): L²|Z_L−Z_{L,ℓ}| is at most the error of Lemma 5 for w_1 = 1_{νQ_ℓ} plus ∫|ψ̄_ε(F̂)| over a set of area ≤ 2ℓL; use the Cauchy–Schwarz inequality, Lemma 5 and Lemma 3(b): the limit superior is ≤ C(λ,ε)/ℓ.
(b) Lemma 6 with t = r², Z_r = S_r/r², Z_{r,ℓ} = S_r^{(ℓ)}/r². (H2) follows from Lemma 5, as |Ω| ≤ C R_0²r² for r ≥ ℓ. (H1): for constants or bounded functions w_1,w_2 on Q = (0,ℓ)² let Φ(w_1,w_2) = log E exp∫_Q(w_1ψ̄_{ε_1}(F̂_Q)+w_2ψ̄_{ε_2}(F̂_Q))dA; it is continuous for the uniform norm, uniformly on bounded sets. By (N3) log E e^{θY_k} = Φ(θ(g_r)_+(ℓk+·),−θ(g_r)_−(ℓk+·)) = Φ(θg_+(ℓk/r),−θg_−(ℓk/r))+o(1) uniformly in k, since g is uniformly continuous; and as g_+g_− = 0 the last Φ equals ℓ²[ã_ℓ^{ε_1}(θg_+)+ã_ℓ^{ε_2}(−θg_−)](ℓk/r). Summing over the O(r²/ℓ²) relevant k, r^{−2}log E e^{θS_r^{(ℓ)}} → Λ_ℓ(θ) = ∫[ã_ℓ^{ε_1}(θg_+)+ã_ℓ^{ε_2}(−θg_−)]dA, a differentiable function. As ℓ → ∞, ã_ℓ^ε → p_ε pointwise, hence locally uniformly (convexity), which gives the formula for Λ.
*Finiteness of Λ*.* By Lemma 8 below p_ε(s)/s → ∞ as s → +∞ for every ε ∈ (0,1], and p_ε(s) ≥ sm_ε for all s. As g_+ and g_− are not identically 0, Λ(θ)/|θ| → ∞ as θ → ±∞, so Λ* < ∞. ∎

**Lemma 8.** For M ≥ 1, s > 0, L ≥ 1, ε ∈ [0,1]: a_L^ε(s) ≥ s(M−1)−Ce^{2M}.
*Proof.* a_L^ε(s) ≥ a_L(s). For a probability measure Q ≪ P, log E e^X ≥ E_QX−H(Q|P). Let Q be the law under which ζ_k ~ N_ℂ(0,e^{2M}) for k < n := ⌈16L²⌉, ζ_k ~ N_ℂ(0,1) for k ≥ n, independent. H(Q|P) = n(e^{2M}−1−2M) ≤ CL²e^{2M}. For z ∈ Q_L, |z|² ≤ 2L², Var_QF̂(z) ≥ e^{2M}P{Poisson(|z|²) < n} ≥ ½e^{2M}, so E_QŪ(z) = ½log Var_QF̂(z) ≥ M−½log 2. ∎

## 6. Proof of Theorem 1
**Lemma 9 (a well).** If s < −2/π, then sup_La_L(s) = ∞.
*Proof.* Let ϱ ≥ 9, D = D(0,ϱ), S = ϱ, n_0 = ⌈ϱ²+3ϱ^{3/2}⌉, and let 𝒲 be the event |ζ_k| ≤ e^{−S} for all k < n_0. As 1−e^{−x} ≥ x/2 on [0,1], P(𝒲) ≥ (½e^{−2S})^{n_0}. Given 𝒲, for |z| ≤ ϱ, E[|F̂(z)|²|𝒲] ≤ e^{−2S}+P{Poisson(|z|²) ≥ n_0} ≤ 2e^{−2S}: by Chernoff's bound P{Poisson(ϱ²) ≥ ϱ²+x} ≤ exp(−x²/(2(ϱ²+x/3))) with x = 3ϱ^{3/2} ≤ ϱ², the exponent is ≥ 27ϱ/8. By concavity of log E[∫_DU dA|𝒲] ≤ −|D|(S−½log 2). By Jensen's inequality for P(·|𝒲)
 log E exp(s∫_DŪ dA) ≥ log P(𝒲)+|s|πϱ²(S−½log 2−γ/2) ≥ (π|s|−2)ϱ³−C(1+|s|)ϱ^{5/2},
which is ≥ cϱ³ for large ϱ, c = c(s) > 0. By (N3) and Lemma 4 (the rest B of a square of side 2ϱ that contains a translate of D has E exp(s∫_BŪ) ≥ 1 by Jensen's inequality), a_{2ϱ}(s) ≥ cϱ/4. ∎

*Proof of Theorem 1.* **s < 0:** by the Corollary with ε = 0 the limit exists in [0,∞] and equals sup_La_L(s); this is (c) with p = p_0. It is finite for s > −2/π by Lemma 3(a), and infinite for s < −2/π by Lemma 9. **s > 0:** let δ > 0, ε ∈ (0,1], κ = C_δε (Lemma 1(c)), and let F' be a Gaussian entire function independent of F. Then F'' = (F+κF')/√(1+κ²) is a Gaussian entire function. By Lemma 1(c), with E' the expectation over F', ψ_ε(F̂(z)) ≤ E'log|F̂(z)+κF̂'(z)|+δ = E'log|F̂''(z)|+½log(1+κ²)+δ. By Jensen's inequality for E'
 E exp(s∫_{Q_L}ψ̄_ε(F̂)dA) ≤ e^{sL²(δ+κ²/2)}E E'exp(s∫_{Q_L}(log|F̂''|+γ/2)dA) = e^{sL²(δ+κ²/2)}Z_L(s).
With ψ̄_ε ≥ Ū:
 (6.1) a_L(s) ≤ a_L^ε(s) ≤ a_L(s)+s(δ+½C_δ²ε²), s ≥ 0, L > 0.
As lim_La_L^ε(s) = p_ε(s) exists (Proposition 7(a)), limsup_La_L(s)−liminf_La_L(s) ≤ s(δ+½C_δ²ε²); let ε → 0, then δ → 0. So p(s) = lim a_L(s) exists, is finite, and
 (6.2) p(s) ≤ p_ε(s) ≤ p(s)+s(δ+½C_δ²ε²), s ≥ 0; in particular p_ε(s) → p(s) as ε → 0.
**(b)** The a_L are convex, vanish at 0 and are ≥ 0; so is p. ∎

We extend p to ℝ by p(s) = sup_La_L(s) = lim_La_L(s) ∈ [0,∞] for all s < 0 (Corollary). As a limit of convex functions p is convex on ℝ. On (−∞,0] it is lower semicontinuous, because p = sup_{L,ε}a_L^ε there and each a_L^ε, ε > 0, is finite and continuous on (−∞,0]; on (−2/π,∞) it is finite and continuous. By (4.1)
 (6.3) p_ε(s) ↑ p(s) as ε ↓ 0 for every s < 0.

**Lemma 10.** p(s)/|s| → 0 as s → 0.
*Proof.* Let |s| ≤ 1/64, ε ∈ (0,1], ℓ ∈ ℕ, L = νℓ, S = ∫_{Q_L}ψ̄_ε(F̂)dA and S^{(ℓ)} its block version, Y = ∫_{Q_L}R_ε(F̂)dA. As |∫_{Q_L}Ū−S^{(ℓ)}| ≤ Y+|S−S^{(ℓ)}|,
 log Z_L(s) ≤ ½log E e^{2sS^{(ℓ)}}+½log E exp(2|s|(Y+|S−S^{(ℓ)}|)) ≤ ½L²ã_ℓ^ε(2s)+|s|·C[ω_0(ε)+C(ε)/ℓ](L+3)²,
by the Cauchy–Schwarz inequality, Lemma 3(c), (5.1) and E e^{λX} ≤ (E e^{λ_0X})^{λ/λ_0} (0 ≤ λ ≤ λ_0, X ≥ 0). So p(s) ≤ ½ã_ℓ^ε(2s)+C|s|[ω_0(ε)+C(ε)/ℓ]. The derivative of ã_ℓ^ε at 0 is the mean of E ψ̄_ε(F̂_{(0,ℓ)²}(z)) over z ∈ (0,ℓ)², and |E ψ̄_ε(F̂_{(0,ℓ)²}(z))−m_ε| ≤ E|Ĝ(z)|/(2ε) ≤ e^{−d(z)²/2}/(2ε), whose mean over the square is ≤ C/(εℓ). Hence limsup_{s→0}p(s)/|s| ≤ m_ε+Cω_0(ε)+C'(ε)/ℓ. Let ℓ → ∞, then ε → 0. ∎

## 7. Lower bound for the probabilities
For θ ∈ [0,θ_c), θ_c = 2/(πA_+), let Λ_0(θ) = ∫_ℂp(θg)dA; it is finite, because θg takes values in a compact subset of (−2/π,∞). For x > 0 let J_0(x) = sup_{0≤θ<θ_c}(θx−Λ_0(θ)). As Λ_0 ≥ 0, J_0(x) ≤ θ_cx; so J_0 is finite and convex on (0,∞), hence continuous.

**Lemma 11.** Let ε(n) → 0, κ(n) → 0, positive, and let Λ_n be the function Λ of Proposition 7(b) for ε_1 = ε(n), ε_2 = κ(n). Then limsup_nΛ_n*(y) ≤ J_0(y) for every y > 0.
*Proof.* For θ ≥ 0, by (6.2), Λ_n(θ) ≥ M_{κ(n)}(θ), M_κ(θ) := ∫p(θg_+)dA+∫p_κ(−θg_−)dA. M_κ is finite, convex and continuous on [0,∞), M_κ(0) = 0. By (6.3), p_κ(−|s|) ≥ −|s|m_1 for κ ≤ 1, and monotone convergence, M_κ(θ) ↑ M_0(θ) := ∫p(θg)dA ∈ (−∞,∞] as κ ↓ 0. M_0 is convex and lower semicontinuous, M_0 = Λ_0 on [0,θ_c), and M_0(θ) = ∞ for θ > θ_c, because {θg_− > 2/π} is a non-empty open set. By lower semicontinuity and convexity M_0(θ_c) = lim_{θ↑θ_c}Λ_0(θ).
For θ < 0, Jensen's inequality gives Λ_n(θ) ≥ θμ_n, μ_n = m_{ε(n)}∫g_+dA−m_{κ(n)}∫g_−dA → 0, so θy−Λ_n(θ) ≤ 0 as soon as μ_n < y. Fix T > θ_c. For large n M_{κ(n)}(T) ≥ Ty+1; so the concave function θy−M_{κ(n)}(θ) is negative for θ ≥ T, and Λ_n*(y) ≤ max_{0≤θ≤T}(θy−M_{κ(n)}(θ)) = θ_ny−M_{κ(n)}(θ_n) with θ_n ∈ [0,T]. (M_κ can only increase when κ decreases; so we may assume that κ(n) is monotone.) Along a subsequence realizing the upper limit, θ_n → θ_*. For fixed κ' > 0, M_{κ(n)} ≥ M_{κ'} for large n, hence the upper limit is ≤ θ_*y−M_{κ'}(θ_*); let κ' ↓ 0: it is ≤ θ_*y−M_0(θ_*). As the upper limit is ≥ 0 (take θ = 0) or there is nothing to prove, θ_* ≤ θ_c, and θ_*y−M_0(θ_*) ≤ J_0(y) (for θ_* = θ_c by the formula for M_0(θ_c)). ∎

**Proposition 12.** For x > 0, liminf_{r→∞}r^{−2}log P{X_r > xr²} ≥ −J_0(x).
*Proof.* Let τ > 0. Choose δ > 0 with 2δπR_0²G ≤ τ, and let ε ∈ (0,1], κ = C_δε ≤ 1 be so small that κ² ≤ 2δ. Let F', F'' be as in Section 6. By (2.1) for F'', X_r has the law of X_r'' := ∫g_rlog|F̂''|dA. By Lemma 1(b),(c), given F,
 ψ_ε(F̂(z))−δ−κ²/2 ≤ E'log|F̂''(z)| ≤ ψ_κ(F̂(z)).
Multiply by g_r = (g_r)_+−(g_r)_− and integrate (∫g_r = 0, ∫(g_r)_+ ≤ πR_0²Gr²):
 E'X_r'' ≥ S_r−τr², S_r := ∫[(g_r)_+ψ̄_ε(F̂)−(g_r)_−ψ̄_κ(F̂)]dA.
By Minkowski's inequality and Lemma 1(b) the conditional variance of X_r'' given F is ≤ (∫|g_r|(Var'log|F̂''(z)|)^{1/2}dA)² ≤ C(R_0²G)²r⁴. By Cantelli's inequality P'{X_r'' > E'X_r''−τr²} ≥ c_τ := τ²/(τ²+C(R_0²G)²) > 0 for every F. Therefore
 P{X_r > xr²} ≥ E[1{S_r > (x+2τ)r²}P'{X_r'' > E'X_r''−τr²}] ≥ c_τP{S_r > (x+2τ)r²}.
By Proposition 7(b), with Λ_{ε,κ} the function Λ for ε_1 = ε, ε_2 = κ, and since Λ*_{ε,κ} is finite and convex, hence continuous, liminf r^{−2}log P{X_r > xr²} ≥ −inf_{y>x+2τ}Λ*_{ε,κ}(y) ≥ −Λ*_{ε,κ}(x+2τ). Let ε → 0 with δ,τ fixed (κ = C_δε → 0) and use Lemma 11: the lower limit is ≥ −J_0(x+2τ). Let τ → 0. ∎

## 8. Wells of depth r^{1.2} do not matter
**Lemma 14.** There are absolute T_0 and c > 0 such that for T ≥ T_0, σ = e^{−T} and w ∈ ℂ, P{∫_{D(w,1)}R_σ(F̂)dA ≥ T^{−4}} ≤ exp(−cT²/log³T).
*Proof.* By (N3) let w = 0. Let η = 10^{−3}/log T and let 𝓗 be the event max_{|z|≤6}log|F(z)| ≤ ηT, max_{|z|≤1}log|F(z)| ≥ −ηT.
*P(𝓗^c).* By subharmonicity of |F|² and Jensen's inequality P{max_{|z|≤6}|F| ≥ t} ≤ Ce^{−ct²}, and e^{2ηT} ≥ T³ for large T. If max_{|z|≤1}|F| < e^{−ηT}, Cauchy's inequalities give |ζ_k| ≤ √k!e^{−ηT} for all k; for n = ⌊ηT/log T⌋ this has probability ≤ Π_{k<n}k!e^{−2ηT} ≤ exp(n(n log n−2ηT)) ≤ e^{−nηT}. So P(𝓗^c) ≤ exp(−cT²/log³T).
*On 𝓗.* Let |z_0| ≤ 1, log|F(z_0)| ≥ −ηT, and v = ηT−log|F| ≥ 0 on D(z_0,5) ⊂ D(0,6); v(z_0) ≤ 2ηT. Let ν be the counting measure of the zeros. By the Poisson–Jensen formula v = ∫g_5(·,ξ)dν(ξ)+h_0 in D(z_0,5), g_5 the Green function and h_0 ≥ 0 harmonic. As g_5(z_0,ξ) ≥ log(5/4) for |ξ−z_0| ≤ 4, m := ν(D(z_0,4)) ≤ 9ηT. For |z−z_0| ≤ 2 Harnack's inequality gives h_0(z) ≤ (7/3)2ηT, and the same inequality in D(z_0,4) for the potential of the zeros outside D(z_0,4) gives ≤ 3·2ηT; for |ξ−z_0| ≤ 4, g_5(z,ξ) ≤ log(10/|z−ξ|). So on D(0,1) ⊂ D(z_0,2)
 −log|F(z)| ≤ v(z) ≤ 11ηT+u(z), u(z) = ∫_{D(z_0,4)}log(10/|z−ξ|)dν(ξ) ≥ 0.
By Jensen's inequality ∫_{D(0,1)}e^{u/m}dA ≤ sup_ξ∫_{D(0,1)}10|z−ξ|^{−1}dA ≤ 20π (if m = 0, u = 0), and ‖u‖_{L²(D(0,1))} ≤ Cm. Let E = {z ∈ D(0,1) : |F(z)| < e^{−T/2}} ⊂ {u ≥ T/4}. Then |E| ≤ 20πe^{−T/(4m)} ≤ 20πe^{−1/(36η)} ≤ CT^{−27}. On D(0,1), |F̂| ≥ e^{−1/2}|F|. Off E, R_σ(F̂) ≤ ½σ²e·e^T ≤ 2e^{−T}. On E, R_σ(F̂) ≤ ½log 2+log_+(σe^{1/2}/|F|) ≤ 1+v. So ∫_{D(0,1)}R_σ(F̂)dA ≤ 2πe^{−T}+|E|(1+11ηT)+|E|^{1/2}‖u‖_{L²} ≤ CT^{−12} < T^{−4}. ∎

For r ≥ 1 let σ_r = exp(−r^{1.2}) and 𝓖_r = {∫_{D(0,R_0r)}R_{σ_r}(F̂)dA ≤ 1}. Covering D(0,R_0r) by C(R_0r)² unit discs, Lemma 14 with T = r^{1.2} gives, for r ≥ r_0(h),
 (8.1) P(𝓖_r^c) ≤ exp(−r^{2.3}).

## 9. Upper bound for the probabilities
**Proposition 13.** For x > 0, limsup_{r→∞}r^{−2}log P{X_r ≥ xr²} ≤ −J_0(x).
*Proof.* On 𝓖_r, X_r = ∫g_rψ̄_{σ_r}(F̂)dA−∫g_rR_{σ_r}(F̂)dA ≤ V_r+G, V_r := ∫g_rψ̄_{σ_r}(F̂)dA. By (8.1) and Markov's inequality it suffices to prove, for fixed θ ∈ (0,θ_c),
 (9.1) limsup_{r→∞}r^{−2}log E e^{θV_r} ≤ Λ_0(θ).
(The value θ = 0 contributes 0 to the supremum defining J_0(x), and J_0(x) ≥ 0; so the supremum over 0 < θ < θ_c suffices.)
*Parameters:* σ = σ_r, ρ = r^{0.7}, ℓ = r^{0.9}, η = (1−2ρ/ℓ)^{−2} → 1, p = 1+1/r, q = r+1. b := θg_r.
*Step 1 (corridors).* For y ∈ [0,ℓ)² let Σ_k = y+ℓk+(0,ℓ)² and Q_k' = y+ℓk+[ρ,ℓ−ρ]², k ∈ ℤ². Every z ∈ ℂ lies in ⋃_kQ_k' for a proportion (1−2ρ/ℓ)² of the y; so θV_r is the mean over y of ηΣ_k∫_{Q_k'}bψ̄_σ(F̂)dA, and by Jensen's inequality E e^{θV_r} ≤ sup_yE exp(ηΣ_k∫_{Q_k'}bψ̄_σ(F̂)dA). Fix y. Only O((r/ℓ)²) indices k matter; let Ω be the union of the corresponding Q_k', |Ω| ≤ C(h)r².
*Step 2 (decoupling).* For z ∈ Q_k' let Ĝ(z) = F̂(z)−F̂_{Σ_k}(z) = F̂_{ℂ∖Σ_k}(z); Var Ĝ(z) ≤ e^{−ρ²}. As a|ξ| ≤ ½a²+½|ξ|², E e^{a|ξ|} ≤ 2e^{a²/2}. By Jensen's inequality, for μ ≥ 0,
 E exp(μ∫_Ω|Ĝ|dA) ≤ sup_{z∈Ω}E exp(μ|Ω||Ĝ(z)|) ≤ 2exp(½μ²|Ω|²e^{−ρ²}) ≤ 3 if μ ≤ e^{r^{1.3}} and r ≥ r_1(h),
because ρ² = r^{1.4}. By Lemma 1(a), |∫_{Q_k'}b(ψ̄_σ(F̂)−ψ̄_σ(F̂_{Σ_k}))dA| ≤ (θG/2σ)∫_{Q_k'}|Ĝ|dA, and 2pηq·θG/(2σ) ≤ e^{r^{1.3}} for large r. Hölder's inequality with exponents p, q, independence of the F_{Σ_k}, and Hölder's inequality again in each factor give
 log E exp(ηΣ_k∫_{Q_k'}bψ̄_σ(F̂)) ≤ p^{−1}Σ_klog E exp(pη∫_{Q_k'}bψ̄_σ(F̂_{Σ_k}))+log 3 ≤ p^{−2}Σ_klog E exp(p²η∫_{Q_k'}bψ̄_σ(F̂))+O((r/ℓ)²)+O(1).
*Step 3 (one block).* Let x_k be r^{−1} times the centre of Q_k', s_k = θg(x_k), and p²ηb = s_k+β on Q_k'. By uniform continuity of g, |β| ≤ β_r with β_r → 0, uniformly in k and y; we may take β_r > 0. Let P' = max(2,β_r^{−1/2}), 1/P+1/P' = 1; P → 1 and P'β_r → 0. By Hölder's inequality
 log E exp(∫_{Q_k'}(s_k+β)ψ̄_σ(F̂)) ≤ P^{−1}log E exp(Ps_k∫_{Q_k'}ψ̄_σ(F̂))+P'^{−1}log E exp(P'β_r∫_{Q_k'}|ψ̄_σ(F̂)|).
By Lemma 3(b) and E e^{λX} ≤ (E e^{X/8})^{8λ} for 0 ≤ λ ≤ ⅛, X ≥ 0, the last term is ≤ C P'β_rℓ² = o(ℓ²). For the first term let ℓ' = ℓ−2ρ be the side of Q_k'. Fix β_0 with θA_+ < β_0 < 2/π; for large r, P|s_k| ≤ β_0 if s_k ≤ 0.
– If s_k ≤ 0: ψ̄_σ ≥ Ū, so E exp(Ps_k∫_{Q_k'}ψ̄_σ(F̂)) ≤ Z_{ℓ'}(Ps_k) ≤ exp(ℓ'²p(Ps_k)) by Theorem 1(c) and (N3).
– If s_k > 0: by (6.1) with ε = σ and any δ > 0, it is ≤ exp(ℓ'²[a_{ℓ'}(Ps_k)+Ps_k(δ+½C_δ²σ²)]); and a_{ℓ'} → p uniformly on [0,2θA_−] (pointwise convergence of convex functions).
So in both cases P^{−1}log E exp(Ps_k∫_{Q_k'}ψ̄_σ(F̂)) ≤ ℓ²(p(s_k)+o(1)), uniformly in k and y, by the uniform continuity of p on [−β_0,2θA_−].
*Step 4.* Altogether log E e^{θV_r} ≤ Σ_kℓ²(p(θg(x_k))+o(1))+O((r/ℓ)²), where k runs over O((r/ℓ)²) indices, and the x_k form a square grid of mesh ℓ/r → 0. As p∘(θg) is continuous with compact support (p(0) = 0), the sum is r²(Λ_0(θ)+o(1)), uniformly in y. This is (9.1). ∎

*Remark.* The deep wells are the reason for the scales. With σ fixed, the regularization error in (9.1) could not be separated from the main term by Hölder's inequality, because exp(λ∫R_σ) has moments of size e^{O(r²)} only for λ < 2/π. A well of depth r^{1.2} in a single unit disc already costs r^{2.4} ≫ r².

## 10. Proof of Theorem 2
X_r = 2πr²n̄(r,h), so P{r n̄ > κr} = P{X_r > 2πκr²}, and J_0(2πκ) = sup_{0≤θ<θ_c}(2πθκ−∫p(θg)dA) = sup_{0≤θ'<4/A_+}(θ'κ−∫p(θ'Δh/2π)dA) = J_+(κ) with θ' = 2πθ, 2πθ_c = 4/A_+. Propositions 12 and 13 give the limit, for > and for ≥.
*Properties.* J_+ is convex as a supremum of affine functions; 0 ≤ J_+(κ) ≤ 4κ/A_+ since P_+ ≥ 0; so J_+ is finite, continuous, and J_+(0+) = 0. By Lemma 10 and p∘0 = 0, P_+(θ) = o(θ) as θ → 0 (for |s| ≤ s_1, p(s) ≤ ϵ|s|, so P_+(θ) ≤ ϵθ(2π)^{−1}‖Δh‖_{L¹} for small θ). So J_+(κ) > 0 for κ > 0; with convexity and J_+(0+) = 0, J_+ is strictly increasing. For fixed θ < 4/A_+, J_+(κ)/κ ≥ θ−P_+(θ)/κ → θ; so J_+(κ)/κ → 4/A_+. The other sign is the statement for −h. ∎

*Remark (full large deviation principle).* X_r/r² satisfies the large deviation principle with speed r² and rate function J_+(x/2π) for x ≥ 0, J_−(|x|/2π) for x ≤ 0 (value 0 at 0): closed sets are handled by the two half-lines, and P{X_r/r² ∈ (a,b)} ≥ P{X_r > ar²}−P{X_r ≥ br²}, where the second term is negligible because J_+ is strictly increasing.

## 11. Proof of Theorem 3
Let θ_1 := 4/A_+, so that θ_1Δh/2π ≥ −2/π. For s in (−2/π,∞) let p'_−(s) ≤ p'_+(s) be the one-sided derivatives. p decreases on (−2/π,0] and increases on [0,∞); by Lemma 10 p'(0) = 0. For θ ∈ (0,θ_1) let m_θ^+(x) = p'_+(θg/2π) if g(x) > 0, p'_−(θg/2π) if g(x) < 0, 0 if g(x) = 0, and m_θ^−(x) the same with p'_+ and p'_− interchanged. These functions are bounded for fixed θ, (g/2π)m_θ^± ≥ 0 is non-decreasing in θ, and by monotone convergence of difference quotients D^±P_+(θ) = ∫(g/2π)m_θ^±dA are the one-sided derivatives of P_+.

**(a)** κ_c > 0: for s < 0, p(s) ≥ a_1(s) > 0 by the strict Jensen inequality, so P_+(θ) > 0 for θ > 0, and D^−P_+(θ) ≥ P_+(θ)/θ. If κ_c < ∞, then P_+(θ) = ∫_0^θD^−P_+ ≤ κ_cθ_1. If κ ≥ κ_c, the function θκ−P_+(θ) is non-decreasing on [0,θ_1), so its supremum is θ_1κ−P_+(θ_1). If κ < κ_c, there is θ' < θ_1 with D^−P_+(θ') > κ; then θκ−P_+(θ) decreases on [θ',θ_1) and the supremum is attained in [0,θ'].

**(b)** *Lower bound.* Let (m,μ) be admissible, θ ∈ [0,θ_1). As p(0) = 0, P_+(θ) = ∫_Dp(θg/2π)dA, and
 θκ−P_+(θ) = ∫_D[(θg/2π)m−p(θg/2π)]dA+θμ ≤ ∫_Dp*(m)dA+θ_1μ.
*Attainment, κ < κ_c, or κ = κ_c with the supremum attained at some θ_0 < θ_1.* Let θ_0 be a maximum point; θ_0 > 0, because P_+(θ) = o(θ). Then D^−P_+(θ_0) ≤ κ ≤ D^+P_+(θ_0), so κ = ∫(g/2π)m dA with m = tm_{θ_0}^++(1−t)m_{θ_0}^− for some t ∈ [0,1]; m is bounded, and m(x) is a subgradient of p at θ_0g(x)/2π. So p*(m) = (θ_0g/2π)m−p(θ_0g/2π) pointwise, and ∫_Dp*(m)dA = θ_0κ−P_+(θ_0) = J_+(κ); take μ = 0.
*Attainment, κ ≥ κ_c, κ_c < ∞.* Let m = lim_{θ↑θ_1}m_θ^− (monotone limit, finite or −∞). By monotone convergence ∫(g/2π)m dA = κ_c < ∞. Hence m is finite almost everywhere on {g ≠ 0}; where |g| ≥ A_+/2, |m| ≤ 2|gm|/A_+, and where |g| < A_+/2, θg/2π stays in a compact subset of (−2/π,∞) and m is bounded. So m ∈ L¹(D). Almost everywhere p*(m) = (θ_1g/2π)m−p(θ_1g/2π), where p(−2/π) := lim_{s↓−2/π}p(s): if θ_1g/2π > −2/π, then m is a subgradient there (one-sided derivatives are continuous from the corresponding side); if θ_1g/2π = −2/π, then m = p'_+(−2/π+) is finite, so p(−2/π) < ∞, and s ↦ sm−p(s) is non-increasing on (−2/π,∞), so that its supremum is the limit at −2/π. Integrate: ∫_Dp(θ_1g/2π)dA = P_+(θ_1) by monotone convergence (p(θg/2π) is non-decreasing in θ), so ∫_Dp*(m)dA = θ_1κ_c−P_+(θ_1). With μ = κ−κ_c the functional equals θ_1κ_c−P_+(θ_1)+θ_1(κ−κ_c) = θ_1κ−P_+(θ_1) = J_+(κ). ∎

*Meaning of the two parts.* p* is the cost per unit area of a mean value m of Ū (over a region of area ≫ 1), and p*(m) ~ (2/π)|m| as m → −∞. In the minimizer the field Ū has mean m(z/r) near z: this is the spread deviation. The part μ stands for one region of area o(r²) near a point where −Δh is maximal, over which ∫|Ū|dA = 2πμr²/A_+: there |F| is much smaller than its typical size (a well), and the zeros are displaced inwards (a layer without zeros around the region, and a crowd of zeros just inside). The well costs 2/π per unit of ∫|Ū|dA, that is (4/A_+)μr² in total, and adds μ to n̄. So for κ > κ_c the cheapest way is the critical spread deviation κ_c together with one well that carries the excess κ−κ_c; for κ ≤ κ_c no well is needed. The proof does not need this picture: the wells are produced automatically by the regularized functionals of Section 5 as ε_2 → 0, since p_{ε_2}(s) → ∞ for s < −2/π.

## 12. Edge cases, checks, heuristics
1. *Consistency with the project's earlier (verified) results.* J_+(κ)/κ → 4/A_+ is the constant of Theorem 1.1(c) of `paper/gef-deviations`; J_±(κ) ≤ 4κ/A_± is its Corollary 4.7. By Theorem 1 of `paper/tsirelson-moderate`, |log E e^{λX_r}−½λ²Var X_r| ≤ C|λ|^{1/8}·½λ²Var X_r for r ≥ r_1, |λ| ≤ λ_0, and Var X_r/r² → (πζ(3)/4)‖Δh‖²_{L²}; so p(s) = (πζ(3)/8+o(1))s² as s → 0 (take, e.g., the bounds for Λ_0(λ) = lim r^{−2}log E e^{λX_r}), and J_±(κ) ~ κ²/(2σ²‖Δh‖²_{L²}), σ² = ζ(3)/16π, as κ → 0, in agreement with Corollary 3 there.
2. *(9.1) is an equality.* The proof of Theorem 1 and Lemma 4 give the matching lower bound for the moment generating function; it is not needed.
3. *Where s > −2/π is sharp.* For one-point lattices the condition would be sL_1² > −2 with L_1² > π.
4. *Why ε_1 ≠ ε_2 in Section 7.* Averaging over an independent copy F' raises log|F̂| to at least ψ_ε where g_r > 0 and to at most ψ_κ where g_r < 0, κ = C_δε.
5. *Behaviour of p at −2/π* [heuristic]. For a Gaussian vector F of dimension N with values in the sections of degree N on a torus of area πN, polar coordinates give E exp(s∫log|F̂|dA) = Γ(N(1+πs/2))/Γ(N) times the average of exp(s∫log|F̂|dA) over the unit sphere. The first factor is finite exactly for s > −2/π, and per unit area it suggests a finite value at s = −2/π with a derivative that tends to −∞ like ½log(s+2/π) (entropic repulsion of a height function from a wall). If this is right, κ_c < ∞ when −Δh has only non-degenerate maxima, and κ_c = ∞ when −Δh = A_+ on a set of positive measure. We do not use or claim this.
6. *h with Δh of one sign* does not occur, since ∫Δh = 0.

## 13. Match with the sheet
Open items on the sheet: "the exact rate function for t ≍ r, and the existence and value of the limit of r^{−4}log P{±r n̄(r,h) > cr³} for fixed c". **The first item is settled here:** for every κ > 0 (t = κr; in the normalization of the source κ = Kσ‖Δh‖_{L²} for t = Kr) the limit exists, for both signs, and is given by a variational formula in terms of the thermodynamic function p. The second item is the target `gef-linear-statistics-2`. With both, the asymptotics of log P{±r n̄ > t} is known for all t ≫ 1: t ≪ r (Tsirelson; N077), t ≍ r (here), r ≪ t ≪ r³, t = cr³, t ≫ r³. *Stays open:* a closed formula or numerical values for p; smoothness of p; whether κ_c is finite.

## 14. Literature and novelty
*Read (22 December 2026):* F. Nazarov, M. Sodin, Proc. ICM 2010, vol. III, 1450–1484, arXiv:1003.4237, Section 1.4.4 (Tsirelson's theorem and the remark that nothing is known for t comparable with or larger than r). B. Tsirelson, arXiv:1909.03238, introduction (linear response and moderate deviations under λ log²r → 0); arXiv:math/0703289, *Moderate deviations for log-like functions of stationary Gaussian processes* (introduction; the logarithm is allowed, moderate deviations only). S. Ghosh, A. Nishry, Constr. Approx. 48 (2018) 101–136, arXiv:1810.03268 (large deviations at speed r⁴). W. Bryc, *Large deviations for quadratic functionals of Gaussian processes*, preprint version of 1993, Proposition 2.1: a large deviation principle for n^{−1}ΣF(X_k), X a stationary Gaussian sequence with continuous spectral density and ∫log f > −∞, F continuous with F(x) = o(x²); the logarithm is excluded, because it is unbounded below, and so are inhomogeneous weights. The project's papers `gef-deviations`, `tsirelson-moderate`.
*Searched:* arXiv abstracts: "linear statistics" with zeros and "large deviations" (1 item, unrelated scale), "stationary Gaussian" with "large deviation principle" (3), "Bargmann–Fock" with "large deviation" (1, a hole-type estimate), "additive functionals" of "Gaussian fields" (4, limit theorems), "Gaussian entire function" (22, all titles), "Gaussian correlation inequality" (25); two web searches; the searches recorded in the sweep report for this problem. No statement at the scale t ≍ r was found.
*Verdict:* Theorems 1, 2, 3: NEW AS FAR AS WE CAN TELL. *Credit.* The form of Theorem 2 was conjectured in lead 3 of the sweep; order r², slope 4/A_± at infinity and the threshold 4/A_+ are the project's earlier results. Jensen's inequality over lattices, the use of the Seip–Wallstén theorem and the well are from `paper/gef-deviations`. Lemma 4 is an elementary case of a correlation inequality: exp(s ψ_ε) is a mixture of centred Gaussian weights, for which Fischer's inequality is enough; for general symmetric quasi-concave functions one would use the Gaussian correlation inequality (T. Royen 2014). Blocks and exponentially good approximations are standard. New here: supermultiplicativity as the way to exchange the regularization and the thermodynamic limit, the transfer by an independent copy (Sections 6 and 7), the exclusion of wells of depth r^{1.2} (Section 8), and the variational form of the linear part (Theorem 3).

## 15. Steps an auditor should attack hardest
1. Lemma 4: Riemann sums, the Laplace representation, Fischer's inequality for the matrix 1+M (points listed twice).
2. (6.1): that F'' is again a Gaussian entire function and that Jensen's inequality is applied to E' only.
3. Lemma 5: the bound for the covariance of Ĝ and the choice of μ; that the constant is absolute.
4. Lemma 11: the case θ_* = θ_c, and lower semicontinuity of M_0.
5. Section 9: order of the choices σ, ρ, ℓ, p, q, P; uniformity in y and k; that no regularization error is left.
6. Lemma 14: the estimate of |E| and the choice η = 10^{−3}/log T.
7. Theorem 3(b), points with −Δh = A_+.

## 16. Proposed sheet text
```latex
\textbf{Theorem.} Let $\bar U=\log|F|-\frac12|z|^2+\frac\gamma2$. The limit $p(s)=\lim_{L\to\infty}L^{-2}\log\mathbb E\exp\bigl(s\int_{[0,L]^2}\bar U\,dA\bigr)$
exists and is finite for $s>-\frac2\pi$ and is $+\infty$ for $s<-\frac2\pi$. For every real $h\in C^2_0$, $h\not\equiv0$, and every $\kappa>0$,
\[
\lim_{r\to\infty}\frac1{r^2}\log\mathbb P\{r\,\bar n(r,h)>\kappa r\}=-\sup_{0\le\theta<4/A_+}\Bigl(\theta\kappa-\int_{\mathbb C}p\Bigl(\frac{\theta\Delta h}{2\pi}\Bigr)dA\Bigr),
\qquad A_+=\max(-\Delta h),
\]
and similarly for the other sign, with $-h$ in place of $h$. The rate is linear with slope $4/A_+$ beyond a point $\kappa_c\in(0,\infty]$.

\emph{Proof in brief.} For $s<0$ the moments $\mathbb E\exp(s\int_A\bar U)$ are exactly supermultiplicative in $A$ (complete monotonicity and Fischer's
inequality), so $p(s)$ is a supremum, and the limit commutes with replacing $\log|\cdot|$ by $\frac12\log(|\cdot|^2+\varepsilon^2)$. The regularized
functionals are compared with sums of independent blocks built from the white noise in disjoint squares; this gives a large deviation principle for them.
An independent copy of $F$ with a small coefficient transfers the lower bound to $\log|\cdot|$. For the upper bound wells of depth $r^{1.2}$ are
excluded, at a cost $r^{2.4-o(1)}\gg r^2$, and blocks of side $r^{0.9}$ separated by corridors of width $r^{0.7}$ are decoupled.
```

## Errata after the audit (22 December 2026; nothing above was changed)
From `audit_hostile_A.md`, Section 4. No statement of Theorems 1–3 and no proof changes.
- **F1 (Section 13, scope).** "The asymptotics of log P{±r n̄ > t} is known for all t ≫ 1" has one exception: if ±h ≤ 0 (M_± = 0) and t/r³ tends to the largest possible value ‖h‖_{L¹}/π, the event approaches a hole event, and the answer can depend on the boundary of {h ≠ 0}. See `constructor_A3.md`, Section 10, item 3.
- **F2 (end point).** p(s) < ∞ exactly for s ≥ −2/π, and P_+(4/A_+) < ∞ for every h (`constructor_A2.md`, Theorem 4). The black box (SW) is then not needed.
- **F3 (Section 11, "Meaning of the two parts").** "One well carries the excess κ−κ_c" is an interpretation of the formula for the rate, not a proved statement on the field conditioned on the event.
- **F4 (Section 12, item 1).** The cited theorem gives J_±(κ) ~ κ²/(2σ²‖Δh‖²_{L²}) directly. For p(s) = (πζ(3)/8+o(1))s² one more step is needed: put q(s) = p(s)/s², c = πζ(3)/8, and take functions g close to a step function with the values 1 and −M on sets of areas proportional to M and 1; then q(λ)+Mq(−Mλ) = c(1+M)+o(1) for M = 1, 2, so q(λ)−c = 2(q(2λ)−c)+o(1), and q → c because q is bounded.
- **F5 (Section 14, credit).** Add M. D. Donsker, S. R. S. Varadhan, Comm. Math. Phys. 97 (1985), 187–210; W. Bryc, A. Dembo, J. Theoret. Probab. 10 (1997), 307–332; B. Bercu, F. Gamboa, A. Rouault, Stochastic Process. Appl. 71 (1997), 75–90. For quadratic functionals of stationary Gaussian processes the principle with the Legendre transform, and rate functions with a linear part, are known there.
