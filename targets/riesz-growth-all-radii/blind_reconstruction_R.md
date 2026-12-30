Curated by Paata Ivanisvili

# N055-R: blind reconstruction (statements S1, S2, S3)

Started: 30 December 2026, 01:33 AM PT. Input: EX/blind_inputs/n055_R_blind_statements.md (md5 ad97704acf3a94aa74836e5aba2da439). Used: constructor_G.md (md5 b310cdc00297e49d5ea6b9a956a3f375, quoted as [G]), targets/reflectionless-square-function/constructor_A.md (quoted as [Ref]), the sheet of N055. No other file of the project on this target was opened.

| Statement | Status | Level |
|---|---|---|
| S1 (11/3 <= s < 4, 5 <= d <= 11) | **PROVED** (true; every ε < (16-3s)/(2(6s-13))): Theorem R | 1 |
| S2 (4 < s < 5, 6 < d <= 11) | **PROVED for all non-integer s in (4,5)** (also d = 6; every ε < (20-3s)/(2(6s-17))): Theorem R | 1 |
| S3 (Liouville without pointwise bound) | **PROVED** (ν = 0, for κ in [κ^*(k,s),2(k-s)), k >= 2): Theorem L | 1 |

## 0. Idea

**Idea.** [G] uses A = (s-κ_0)/3 < 1 only for *pointwise* bounds of ∫|x-y|^{1-s}dμ(y). For s >= 1+2k/3 this fails. Two replacements:
1. (for S1, S2) a pointwise bound from the field X_p(x) = |x-p|^{-κ}(x-p) with κ < s-1 close to s-1: its quadratic form is positive for κ <= 4, and it gives θ(p,r) <= C a ρ (small) (ρ/r)^{1+γ} for every point p, γ > 0 as small as we like; with niceness (θ <= 1) this bounds the potential at every point. Then Sections 5, 6 of [G] go through.
2. (for S3) in Section 7 of [G] replace "V^χ bounded" by "∇V^χ in L^3, V^χ in L^1(ω)" and the pointwise bound by finite energy.
Result: S1 true, S2 true for ALL non-integer s in (4,5), S3 true (ν = 0). No level 2 request was needed.

## 1. Results

(P): d <= 11 or s >= d-3 (condition of [Ref] for s > 3). k = ⌈s⌉, u = 3s-2k.

**Theorem R (S1, S2).** Let s in (3,4) or s in (4,5), d > s+1, and let (P) hold. Let μ ≠ 0 be nice and reflectionless for the s-Riesz transform in R^d. Then for every g < g_1(s)

  lim_{R→∞} R^{-g} μ(B(0,R)) = ∞,  g_1(s) = [3s+u(s-1)]/(3+2u).

Here g_1(s)-s/2 = (4k-3s)/(2(3+6s-4k)) > 0. So:
- **S1 is true** for all s in [11/3,4), 5 <= d <= 11: g_1 = (3s²-8s+8)/(6s-13), every ε < (16-3s)/(2(6s-13)) works.
- **S2 is true for ALL non-integer s in (4,5)**, 6 <= d <= 11: g_1 = (3s²-10s+10)/(6s-17), every ε < (20-3s)/(2(6s-17)) works.

**Theorem L (S3).** Let k >= 2, k-1 < s < k. There is κ^*(k,s) < 2(k-s) such that: if κ^* <= κ < 2(k-s) and ν is a measure on R^k with
(L1) ν(B(0,ρ)) <= C_1ρ^{s-a} for ρ >= 1, some a > 0; (L2) h(χ_ρν) < ∞ for every ρ >= 1; (L3) ∬K(x-y)·(X(x)-X(y))dν(x)dν(y) = 0 for all X in Lip_0(R^k;R^k),
then ν = 0. So **S3: yes, ν = 0** (the growth of the double integral in ρ is not even needed; k >= 2 because s > 1 in N055).

*(Section 8: the same proof gives Theorem R for all non-integer s in (5,d-1) with (P).)*

## 2. Conventions, and where [G] uses s < 3 or A < 1

Notation, quoted facts (Q1)–(Q5) and Section 4 of [G] (Prop. 4.1, Cor. 4.2) are used as they stand; I re-derived them, and no condition on A = (s-κ_0)/3 enters there. κ_0 in (0,2(k-s)) is the exponent of h, K = K_s, θ(x,r) = μ(B(x,r))r^{-s} <= 1, 𝔇(ρ) = Σ_j2^{-j}θ(0,2^jρ), 0 in supp μ. The places of [G] that need a change:

| Place in [G] | used | here |
|---|---|---|
| 5.1: ε_1 = ε_0(s-1)/(2s) < ε_0/3 | s < 3 | ε_1 < ε_0/2; this suffices for t_+ < T_1 and h_+ <= T^{-ε_0/4}t |
| 5.1: g_1 <= 2k/3 | k = 2, 3 | 2k/3-g_1 = u(2k-u)/(3(3+2u)) > 0, as 0 < u < k |
| (5.3) and its use in 6.2, 6.3 | A < 1 | Lemma 3 and (4.5) below |
| Lemma 5.2 | (5.3) | Lemma 2 below |
| Prop. 7.1 | A < 1 | Theorem L |
| 8.1: t²/T → ∞; limit equation; q = 0 | s < 3, A < 1 | Section 7 below |

## 3. A positive form (for S1, S2)

**Lemma 1.** Let 3 < s < 5, s < d, 0 < γ <= 1/4, κ = s-1-2γ (so 1 < κ < 4), β = s-1-γ, X_p(x) = |x-p|^{-κ}(x-p). There is c_γ > 0, depending only on d, s, γ, such that for all p and all finite measures ν with compact support and sup ν(B(x,r))r^{-s} < ∞
(3.1) Q_p(ν) := ∬(X_p(x)-X_p(y))·K(x-y)dν(x)dν(y) >= c_γ sup_{r>0}(r^{-β}ν(B(p,r)))²; the integral converges absolutely.

*(For κ < s-1 this form is in the sheet, "second Theorem"; here is a short complete proof for κ <= 4.)*

*Proof.* Let p = 0, X = X_0.
(a) *Convergence.* If |x-y| <= max(|x|,|y|)/2, then |x| ~ |y| and |X(x)-X(y)| <= C|x|^{-κ}|x-y|; otherwise |X(x)-X(y)| <= |x|^{1-κ}+|y|^{1-κ} and |x-y|^{-s} <= 2^s max(|x|,|y|)^{-s}. As ν(B(x,r)) <= Cr^s and κ < s+1, the integral is at most C∫|x|^{1-κ}(1+|log|x||)dν < ∞.
(b) *Polar coordinates.* x = e^τω, y = e^{τ'}ω', v = τ-τ', c = ω·ω', D² = 2cosh v-2c; dH = |x|^{-β}dν is a finite measure on 𝒞 = R×S^{d-1} (β < s). Then |x-y|² = |x||y|D², (X(x)-X(y))·(x-y) = 2(|x||y|)^{1-κ/2}[cosh((κ/2-1)v)-c cosh(κv/2)] and 1-κ/2-(s+1)/2 = -β. So
 Q_0(ν) = ∬k dHdH, k = 2D^{-s-1}[cosh((κ/2-1)v)-c cosh(κv/2)], |k| <= k_* := C(D^{1-s}1_{|v|<=1}+e^{-|v|})
(the bracket is O(D²) for |v| <= 1 and O(e^{κ|v|/2}) for |v| >= 1, where D² >= ce^{|v|}).
(c) *Diagonalization.* Let first H have a bounded density with compact support. Put w = (1-s)^{-1}|·|^{1-s}*ν; ∇w = K*ν, and K is odd, so Q_0(ν) = 2∫X·∇w dν = 2∫|x|^{-κ}∂_τw dν. By homogeneity w(e^τω) = e^{-γτ}f, f = α*H, α(v,c) = (1-s)^{-1}e^{γv}(e^{2v}-2ce^v+1)^{(1-s)/2}, because 1-s+β = -γ. As -κ-γ+β = 0, Q_0(ν) = 2∬(∂_τf-γf)H dτdω. α and ∂_vα are integrable on 𝒞 (exponential decay; singularities D^{1-s}, D^{-s}, s < d). The Funk–Hecke formula, Plancherel's formula in τ and [Ref, (3.3)] (with s for s', at θ = β+iξ, 0 < β < s-1) give
(3.2) Q_0(ν) = Σ_{l,m}∫m_l(ξ)|ĥ_{lm}(ξ)|²dξ, ĥ_{lm}(ξ) = ∫e^{-iξτ}Y_{lm}(ω)dH,
 m_l(ξ) = c_1Re{(γ-iξ)Γ(a+κ/2+iη)Γ(a-iη)/[Γ(b-iη)Γ(b+κ/2+iη)]}, η = ξ/2, a = (l+γ)/2, b = (l+d-β)/2, c_1 = c_1(d,s) > 0.
k_* is integrable on 𝒞, so both sides are continuous in the norm of L², and (3.2) holds for all H in L¹∩L²(𝒞).
(d) *Signs.* Let ξ > 0 and A_η(x) = Im log Γ(x+iη) for x > 0 (continuous, 0 for η = 0). A_η'(x) = Σ_{n>=0}η/((x+n)²+η²) is positive and strictly decreasing, and A_η(x+2)-A_η(x) = arctan(η/x)+arctan(η/(x+1)). The number in braces in (3.2) has the argument
 Φ_l = -arctan(ξ/γ)+Θ_l, Θ_l = [A_η(a+κ/2)-A_η(a)]-[A_η(b+κ/2)-A_η(b)].
b-a = (d+1-s)/2 > 0, so Θ_l > 0. As κ/2 <= 2 and a >= γ/2, Θ_l < A_η(a+2)-A_η(a) <= arctan(2η/γ)+arctan(η/(a+1)), and 2η = ξ. Hence
(3.3) -arctan(ξ/γ) < Φ_l < arctan(η/(a+1)),
so |Φ_l| < π/2 and m_l(ξ) > 0. Moreover m_l is even and m_l(0) > 0.
(e) *Size of m_0.* By (3.3) cos Φ_0 >= c/ξ for ξ >= 1; by Stirling's formula the modulus of the number in braces is ~ cξ^{s-d}. So m_0(ξ) >= c(1+|ξ|)^{s-d-1}, c = c(d,s,γ) > 0.
(f) *Conclusion.* Let 0 <= φ_1 in C_c^∞(R), φ_1 = 1 on [-log 2,0], r > 0. For 0 <= H in L¹∩L² Plancherel's formula, the Cauchy–Schwarz inequality, (e) and (3.2) with all m_l >= 0 give
 (∫φ_1(τ-log r)dH)² <= C(∫|φ̂_1(ξ)||ĥ_{00}(ξ)|dξ)² <= C_γ∫m_0|ĥ_{00}|²dξ <= C_γ∬k dHdH.
For general ν let H_ε = ∫ψ_ε(g)(g_*H)dg with a smooth approximate identity ψ_ε on the group R×SO(d), which acts on 𝒞. H_ε is in L¹∩L^∞. Means of k_* over small neighbourhoods are <= Ck_* (s-1 < d), and ∬k_*dHdH <= C∫|x|^{1-κ}dν+C H(𝒞)² < ∞; so ∬k dH_εdH_ε → ∬k dHdH by dominated convergence, and the inequality holds for H. Hence r^{-β}ν({r/2 <= |x| < r}) <= C_γQ_0(ν)^{1/2} for all r > 0. Add this for r, r/2, r/4, …; ν({0}) = 0. ∎

*Numerical check (evidence only; scripts in EX/n055_R_blind_code/):* k̂_l(ξ)/(2π), computed directly from the kernel in (b), agrees with the formula for m_l in (3.2) to 5 digits for (d,s,γ) = (5,3.8,0.1), (6,4.5,0.2), (7,4.9,0.05), l = 0,1,2,5, ξ = 0,0.3,2,5; on a grid 3 < s < 5, 5 <= d <= 23, γ in {10^{-3},…,1/4}, l <= 40, ξ <= 10^4 all m_l are positive.

## 4. The inner cluster: bounds at every point

**4.1. Scales ([G], 5.1, 5.2).** Let g < g_1(s) and μ(B(0,T)) <= C_*T^g for a sequence T → ∞. M = μ(B(0,T)), a = ∫_{|y|>=T/8}|y|^{-s-1}dμ <= C/T, t = (M/a)^{1/(s+1)} → ∞, and 𝔇(ρ) <= Caρ for t <= ρ <= T/8. For ε_0 small and κ_0 close to 2(k-s) we have t < T^{1-ε_0} (only g < g_1 <= 2k/3 is used). ε_1 = ε_0(s-1)/(2s) < ε_0/2, T_1 = T^{1-ε_1}, ε_2 = ε_0/12, ε_3 = ε_2/2, t_+ = T^{ε_2}t < T_1. For X in Lip_0(R^d;R^d), supp X ⊂ B(0,T/16),
(4.1) ½∬_{B(0,T/8)²}K(x-y)·(X(x)-X(y))dμdμ = -∫(q+F)·X dμ, |F(x)| <= Ca|x|, |F(x)-𝐀x| <= C(a/T)|x|².
The first part of the proof of [G, Lemma 5.1] (up to "So h(ρ') <= …") does not use A:
(4.2) h(ρ) <= C(aρ)²Mρ^{-κ_0} for t <= ρ <= T^{1-ε_1/2}.
Let E(R) = ∬_{B(0,R)²}|x-y|^{1-s}1_{|x-y|<R}dμdμ. Since ∫_{|x-y|<R}|x-y|^{1-s}dμ(y) <= C∫_0^{2R}θ(x,r)dr and B(x,r) ⊂ B(0,4R) here, the Cauchy–Schwarz inequality with the weight r^{-κ_0} gives for all R > 0
(4.3) E(R) <= C[μ(B(0,R))h(4R)]^{1/2}R^{1+κ_0/2}.

**Lemma 2.** |q| <= CT^{ε_3}at for large T.

*Proof (without pointwise bounds).* Let λ_1 = s+2s/ε_3, and let i >= 0 maximize 4^{-λ_1i}μ(B(0,4^it)) (a maximum exists, as μ(B(0,r)) <= r^s and λ_1 > s). Put ρ = 4^it, m = μ(B(0,ρ)). Then μ(B(0,4^lρ)) <= 4^{λ_1l}m for l >= 0. Comparison with i = 0 gives 4^{i(λ_1-s)} <= t^s/μ(B(0,t)) <= CT^s, so ρ <= T^{ε_3}t for large T. By [G, 4.1] with λ = λ_1+3, and 𝔇(4^jρ) <= C4^j𝔇(ρ) <= C4^jaρ,
 h(16ρ) <= CΣ_i4^{-λi}(4^iaρ)²4^{λ_1i}mρ^{-κ_0} <= C(aρ)²mρ^{-κ_0}, and so E(4ρ) <= Cmaρ² by (4.3).
Use X = fe in (4.1), |e| = 1, f = 1 on B(0,ρ), f = 0 off B(0,2ρ), Lipschitz constant 1/ρ. The pairs with |x-y| < 2ρ contribute at most ρ^{-1}E(4ρ) <= Cmaρ to the left side. The pairs with |x-y| >= 2ρ contribute at most C(2ρ)^{-s}Mμ(B(0,2ρ)) <= Caρm, because Mρ^{-s} = at^{s+1}ρ^{-s} <= aρ. And |∫F·X dμ| <= Caρm. So |q|m <= |q|∫f dμ <= Caρm, |q| <= Caρ <= CT^{ε_3}at. ∎

**Lemma 3 (density at every point).** Fix 0 < γ <= 1/4. For large T, t_+ <= ρ <= T^{1-ε_1/2}/32, p in B(0,2ρ), 0 < r <= ρ:
(4.4) θ(p,r) <= C_γ aρ (t/ρ)^{(s+1)/s} (ρ/r)^{1+γ}.

*Proof.* κ, β, X_p as in Lemma 1. Let ϕ in C_c^∞(B(0,2)), 0 <= ϕ <= 1, ϕ = 1 on B(0,1), ϕ_ρ(x) = ϕ((x-p)/ρ). Use X = ϕ_ρ²X_p in (4.1); supp X ⊂ B(0,4ρ). (X is not Lipschitz at p. Take (1-ϕ((x-p)/δ))X and let δ → 0: the bounds of step (a) in the proof of Lemma 1 hold uniformly in δ, so dominated convergence applies.) Since
 (ϕ_ρ²X_p)(x)-(ϕ_ρ²X_p)(y) = ϕ_ρ(x)ϕ_ρ(y)(X_p(x)-X_p(y))+(ϕ_ρ(x)-ϕ_ρ(y))(ϕ_ρ(x)X_p(x)+ϕ_ρ(y)X_p(y))
and K is odd, the left side of (4.1) is ½Q_p(ϕ_ρμ)+𝓔, 𝓔 = ∬_{B(0,T/8)²}K(x-y)·X_p(x)ϕ_ρ(x)(ϕ_ρ(x)-ϕ_ρ(y))dμ(x)dμ(y).
Let J = ∫_{B(p,2ρ)}|x-p|^{1-κ}dμ(x) and δ_0 = M/(aρ^{s+1}) = (t/ρ)^{s+1} <= 1; so Mρ^{-s} = δ_0aρ.
*The error 𝓔.* If |x-p| < ρ/2, then ϕ_ρ(x) ≠ ϕ_ρ(y) only for |y-p| > ρ, so |x-y| > ρ/2: this part is <= CMρ^{-s}J <= CaρJ. If ρ/2 <= |x-p| < 2ρ, then |X_p(x)| <= Cρ^{1-κ} and |ϕ_ρ(x)-ϕ_ρ(y)| <= C min(1,|x-y|/ρ): this part is <= Cρ^{1-κ}[ρ^{-1}E(8ρ)+M²ρ^{-s}], and E(8ρ) <= CMaρ² by (4.3) and (4.2).
*The field.* |q+F| <= Caρ on supp X, by Lemma 2 and ρ >= t_+, ε_3 < ε_2. So |∫(q+F)·X dμ| <= CaρJ.
With A_p := sup_{0<r<=ρ}r^{-β}μ(B(p,r)) (finite, since μ is nice and β < s) Lemma 1 gives
 c_γA_p² <= Q_p(ϕ_ρμ) <= C{Maρ^{2-κ}+M²ρ^{1-κ-s}+aρJ}.
For 0 < η <= 1, dyadic shells give J <= C{A_p(ηρ)^{1+γ}+(ηρ)^{1-κ}M}, because 1-κ+β = 1+γ > 0 and κ > 1. Write A_p = α·aρ^{2+γ}. As s+3-κ = 4+2γ, every term contains the factor a²ρ^{4+2γ}, and
 α² <= C_γ{δ_0+δ_0²+αη^{1+γ}+δ_0η^{1-κ}} <= C_γ'{αη^{1+γ}+δ_0η^{1-κ}}, so α <= C_γ''{η^{1+γ}+(δ_0η^{1-κ})^{1/2}}.
For η = δ_0^{1/(κ+1)} both terms are <= δ_0^{1/(κ+1)} <= δ_0^{1/s}, because κ+1 = s-2γ < s. As θ(p,r) <= A_pr^{β-s} = A_pr^{-1-γ}, this is (4.4). ∎

**Corollary 4.** Let γ = ε_2/(2(s+1)). For large T, t_+ <= ρ <= T^{1-ε_1/2}/32 and all x in B(0,2ρ):
(4.5) ∫_{|x-y|<4ρ}|x-y|^{1-s}dμ(y) <= Caρ²T^{-ε_2/2}.
*Proof.* The left side is <= C∫_0^{8ρ}θ(x,r)dr. For r <= r_0 := T^{-s-1}ρ use θ <= 1 (niceness): this part is <= T^{-s-1}ρ <= CT^{-1}aρ², since aρ >= at = Mt^{-s} >= cT^{-s}. For r_0 <= r <= ρ use (4.4): it is <= C_γγ^{-1}aρ²(t/ρ)^{(s+1)/s}(ρ/r_0)^γ <= Caρ²T^{-ε_2+(s+1)γ} = Caρ²T^{-ε_2/2}. For ρ <= r <= 8ρ, θ(x,r) <= Mρ^{-s} = aρ(t/ρ)^{s+1}. ∎

## 5. The inner cluster is thin

*(With (4.5) in place of (5.3), [G, 6.2 and 6.3] hold word for word. I give a different, shorter proof, which needs neither the barrier function nor the gap of eigenvalues.)*

**Lemma 5 ([G, 6.1]; small mass in a strong field).** Let B(p,ϱ) ⊂ B(0,T/16), |n| = 1, E_0 > 0, and n·(q+F(x)+∫_{B(0,T/8)∖B(p,ϱ)}K(x-y)dμ(y)) >= E_0 for x in B(p,ϱ/2). There is c_1 = c_1(d,s) > 0 such that m := μ(B(p,ϱ)) <= c_1min{(ϱE_0)^s, ϱ^sE_0} implies μ(B(p,ϱ/4)) = 0.

*Proof.* ϱ_i = ϱ(1/4+2^{-i-2}), m_i = μ(B(p,ϱ_i)), i >= 0. Use X = f_in in (4.1), f_i = 1 on B(p,ϱ_{i+1}), f_i = 0 off B(p,(ϱ_i+ϱ_{i+1})/2), Lipschitz constant 2^{i+4}/ϱ. The pairs with one point outside B(p,ϱ) are part of the field, so
 E_0m_{i+1} <= ∬|x-y|^{-s}min(1,2^{i+4}|x-y|/ϱ)dμ(y)dμ(x) over x in supp f_i, y in B(p,ϱ).
For y in B(p,ϱ_i) use ∫_{B(p,ϱ_i)}|x-y|^{1-s}dμ(y) <= Cm_i^{1/s} (from μ(B(x,r)) <= min(r^s,m_i)); for y in B(p,ϱ_l)∖B(p,ϱ_{l+1}), 0 <= l < i, |x-y| >= c2^{-l}ϱ; for y in B(p,ϱ)∖B(p,ϱ_0), |x-y| >= cϱ. So
 E_0m_{i+1} <= Cm_i{2^iϱ^{-1}m_i^{1/s}+ϱ^{-s}(m+Σ_{l<i}2^{ls}m_l)}.
If m_l <= 2^{-2sl}m for l <= i, the brace is <= C(ϱ^{-1}m^{1/s}+ϱ^{-s}m) <= C(c_1^{1/s}+c_1)E_0, so m_{i+1} <= 2^{-2s}m_i for small c_1. Since m_0 <= m, induction gives m_i → 0. ∎

**5.1. Splitting ([G], 6.1).** For a (k+1)-dimensional subspace P, tr_P𝐀 >= (k-s)a. So the (k+1)-st smallest eigenvalue of 𝐀 is >= c_sa, c_s = (k-s)/(k+1) (k+1 <= d); all eigenvalues are <= a. Let N be the span of the eigenvectors with eigenvalue >= c_sa, and L = N^⊥; **dim L <= k**. Let b in N with 𝐀b = -q_N, and z(x) = x_N-b. Then (q+𝐀x)_N = 𝐀z(x), and |b| <= CT^{ε_3}t by Lemma 2. Let Y(r) = sup{|z(x)| : x in supp μ, |x| <= r}.

**Proposition 6 (thinness).** For large T, Y(r) <= 8T^{ε_1-1}r² for t_+ <= r <= T_1. Hence supp μ∩B(0,t_+) ⊂ {|x_N| <= w}, w = 16T^{ε_1+2ε_2-1}t².

*The last statement:* 0 in supp μ, so |b| = |z(0)| <= Y(t_+) and |x_N| <= 2Y(t_+). *For the first* it is enough to show, for r_i = 2^{-i}T_1 >= t_+,
(5.1) Y(r_i) <= 2r_i²/T_1.
For i = 0 this holds, as |z(x)| <= T_1+|b| <= 2T_1. Let i >= 1, r = r_i, and suppose (5.1) for all smaller indices. Put Y_* = 2r²/T_1 <= r. So
(5.2) |z(x)| <= 4^lY_* for x in supp μ, |x| <= 2^lr, 1 <= l <= i.

*Step 1: almost no mass at height Y_*/2.* Let p >= 2 and I >= 1 be integers, R_j = 2r-jr/(2I), 0 <= j <= I; φ_j = 1 on B(0,R_{j+1}), φ_j = 0 off B(0,(R_j+R_{j+1})/2), 0 <= φ_j <= 1, Lipschitz constant 4I/r. Use X = φ_j²|z|^{p-2}z (with values in N) in (4.1).
(i) *Field.* (q+F)·X >= φ_j²{c_sa|z|^p-C(a/T)r²|z|^{p-1}}, and r²/T = ½T^{-ε_1}Y_*.
(ii) *Pairs in B(0,R_j)².* For z, z' in N and φ, φ' >= 0
(5.3) (z-z')·(φ²|z|^{p-2}z-φ'²|z'|^{p-2}z') >= -½(φ-φ')²(|z|^p+|z'|^p).
Proof: let S_1 = |z|^{p-2}+|z'|^{p-2}, S_2 = |z|^p+|z'|^p. The left side is ½(φ²+φ'²)(z-z')·(|z|^{p-2}z-|z'|^{p-2}z')+½(φ²-φ'²)(z-z')·(|z|^{p-2}z+|z'|^{p-2}z'). The first term is >= ¼(φ²+φ'²)|z-z'|²S_1. The second is >= -AB, A = ½(φ²+φ'²)^{1/2}|z-z'|S_1^{1/2}, B = √2|φ-φ'|S_2^{1/2} (Cauchy–Schwarz), and AB <= A²+B²/4.
Since (x-y)·(X(x)-X(y)) = (z(x)-z(y))·(X(x)-X(y)), these pairs contribute at least -C_Ir^{-2}∫_{B(0,R_j)}|z(x)|^p∫_{|x-y|<4r}|x-y|^{1-s}dμ(y)dμ(x) >= -C_IaT^{-ε_2/2}∫_{B(0,R_j)}|z|^pdμ, by (4.5) with ρ = r.
(iii) *Pairs x in supp φ_j, R_j <= |y| < T/8.* |x-y| >= c_I|y| and K(x-y)·X(x) >= -φ_j²|z(x)|^{p-1}|z(y)||x-y|^{-s-1}. By (5.2) for |y| < T_1 and by |z(y)| <= 2|y| for |y| >= T_1
(5.4) ∫_{R_j<=|y|<T/8}|z(y)||y|^{-s-1}dμ(y) <= C{Y_*Mr^{-s-1}+MT_1^{-s}} <= Ca{Y_*T^{-ε_2}+t²/T} <= CaT^{-ε_5}Y_*, ε_5 = min(ε_1,ε_2):
the sum Σ_l4^l2^{-l(s+1)} converges, Mr^{-s-1} = a(t/r)^{s+1}, and t^{s+1}T_1^{-s} <= t²/T as (s-1)ε_0 >= sε_1.
(iv) So (4.1), and Young's inequality for the terms with |z|^{p-1}, give
 ∫φ_j²|z|^pdμ <= C_IT^{-ε_2/2}∫_{B(0,R_j)}|z|^pdμ+C_{I,p}(T^{-ε_5}Y_*)^pM.
As |z| <= 4Y_* on supp μ∩B(0,2r), iteration over j = 0,…,I-1 yields
(5.5) μ{x in B(0,3r/2) : |z(x)| >= Y_*/2} <= C_{I,p}(T^{-Iε_2/2}+T^{-pε_5})M.
So for every Λ_0 the left side is <= T^{-Λ_0} for large T (choose I and p). The constants, and how large T must be, do not depend on the index i; so the induction over i is legitimate.

*Step 2: conclusion.* Suppose x_1 in supp μ, |x_1| <= r, |z(x_1)| > Y_*. Let n = z(x_1)/|z(x_1)|, ϱ = c_sY_*/8 <= r/8. On B(x_1,ϱ): n·(q+𝐀x) = n·𝐀z(x) >= c_sa|z(x_1)|-aϱ >= (7/8)c_saY_*, |F-𝐀x| <= CaT^{-ε_1}Y_*, |z| >= 7Y_*/8; so μ(B(x_1,ϱ)) <= T^{-Λ_0}. A charge y in B(0,T/8)∖B(x_1,ϱ) acts on x in B(x_1,ϱ/2) as follows. If |y| < 3r/2 and |z(y)| < Y_*/2, then n·(z(x)-z(y)) > 0, so n·K(x-y) > 0. The y with |y| < 3r/2, |z(y)| >= Y_*/2 give together at most T^{-Λ_0}(ϱ/2)^{-s}. For |y| >= 3r/2, |n·K(x-y)| <= C(Y_*+|z(y)|)|y|^{-s-1}; by (5.4) these give at most CaT^{-ε_5}Y_*. Since a >= cT^{-s-1} and Y_* >= T^{-1}, for Λ_0 large (depending on s) and T large the hypotheses of Lemma 5 hold with p = x_1, E_0 = ½c_saY_*. So μ(B(x_1,ϱ/4)) = 0, against x_1 in supp μ. ∎

## 6. The Liouville theorem (S3): proof of Theorem L

Notation of [G, 7.1]: κ_0 is the exponent κ of the theorem, α = k+1-s in (1,2), κ_* in (2(k-s),α), ζ = (2(k-s)-κ_0)/6, ω = χν, p_σ the heat kernel, ω_σ = p_σ∗ω, V[·] = K∗·, W[·] = K_{s+κ}∗·, g(σ) = ‖∇ω_σ‖_{L³(R^k)}. ν(λ·), λ >= 1, satisfies the same hypotheses (other constants). [G, 7.1–7.3] are statements on smooth densities; I checked them and use them unchanged. (L1) with A < 1 enters [G, 7.4, 7.5, 7.8]; these steps are replaced as follows.

**6.1. Finite energy.** As in (4.3), (L2) gives ∬_{B(0,ρ)²}|x-y|^{1-s}dνdν < ∞ for all ρ. With (L1) the integral in (L3) converges absolutely. Let k_η(v) = |v|^{1-s}1_{|v|<η}. As 0 < s-1 < k, |·|^{1-s}∗p_δ <= C|·|^{1-s}. So for finite measures ω_1, ω_2 <= Cχ_{16}ν and all η > 0 outside a countable set, by dominated convergence,
(6.1) ∬(k_η∗p_{2δ})(x-y)dω_1(x)dω_2(y) → ∬k_η(x-y)dω_1dω_2 (δ → 0), and the limit tends to 0 as η → 0.

**6.2. The commutator [G, 7.4].** A < 1 was used once: for ∫ω_δV_δ·X_δdx → ⟨𝒱,X_0⟩, X_δ = e^{(τ-δ)Δ}X, δ → 0. The left side is ½∬K(x-y)·(X_δ(x)-X_δ(y))ω_δ(x)ω_δ(y)dxdy with integrand <= C|x-y|^{1-s}ω_δω_δ. The part |x-y| < η is at most C∬(k_η∗p_{2δ})(x-y)dωdω, small by (6.1); on |x-y| >= η use ω_δ⊗ω_δ → ω⊗ω weakly. So [G, (7.5), (7.6)] hold.

**6.3. The boundary term [G, 7.5].** V^χ(x) = ∫K(x-y)(χ(y)-χ(x))dν(y).
(a) ⟨𝒱,X⟩ = ∫X·V^χdω for bounded Lipschitz fields X: the computation of [G, 7.5(a)] ((L3) for χ²X); all integrals converge absolutely by 6.1. In particular V^χ is in L¹(ω).
(b) (L2) alone gives ∫(r^{-s}ω(B(y,r)))²dω(y) <= Cr^{κ_0}, hence ∫ω_σ³dx <= CΣ_le^{-c4^l}∫(σ^{-k/2}ω(B(y,2^l√σ)))²dω(y) <= Cσ^{s-k+κ_0/2} = Cσ^{-3ζ}: ‖ω_σ‖_3 <= Cσ^{-ζ} for σ <= 1, also for χ_{16}ν in place of ω; so g(σ) <= Cσ^{-1/2-ζ}.
*V^χ is perhaps unbounded, but ∇V^χ is in L³(R^k), and V^χ is in L³_loc.* For each y the function x ↦ K(x-y)(χ(y)-χ(x)) is locally in W^{1,1} (s < k), so V^χ is in L¹_loc and its gradient is computed under the integral: |∇V^χ(x)| <= C|x|^{-s-1} for |x| >= 4, and |∇V^χ(x)| <= C+C∫_{|x-y|<=12}|x-y|^{-s}dν(y) for |x| <= 4 (the far part converges by (L1)). As |v|^{-s}1_{|v|<=12} <= C∫_0^Cσ^{(k-s)/2}p_σ(v)dσ/σ, the L³(B(0,4))-norm of the last integral is <= C∫_0^Cσ^{(k-s)/2-ζ}dσ/σ < ∞ if ζ < (k-s)/2.
(c) *Claim.* With V^χ_u = p_u∗V^χ, for σ > 0,
(6.2) p_σ∗(V^χω) = V^χ_σω_σ+2∫_0^σe^{(σ-u)Δ}(∂_iV^χ_u∂_iω_u)du.
Proof. For ∫_δ^σ in place of ∫_0^σ and e^{(σ-δ)Δ}(V^χ_δω_δ) on the left this is the product rule. The integral converges in L^{3/2}, as ‖∂_iV^χ_u∂_iω_u‖_{3/2} <= C‖∇V^χ‖_3g(u) and g is integrable at 0 (ζ < 1/2). So we need V^χ_δω_δdx → V^χω weakly. Split K = K^{(η)}+K_{(η)} with K_{(η)} = Kϕ(·/η), ϕ a cut-off with support in B(0,2), and V^χ = V^{(η)}+V_{(η)} accordingly. V^{(η)} is bounded and continuous, so p_δ∗V^{(η)}·ω_δdx → V^{(η)}ω weakly. Moreover |V_{(η)}(x)| <= C∫k_{2η}(x-y)dν(y) and V_{(η)} = 0 off B(0,4), so
 ∫(p_δ∗|V_{(η)}|)ω_δdx = ∫|V_{(η)}|ω_{2δ}dx <= C∬(k_{2η}∗p_{2δ})(x-y)dω(x)d(χ_{16}ν)(y),
which by (6.1) is small for small η, uniformly for small δ; the same holds for ∫|V_{(η)}|dω. This proves the claim.
(d) By (6.2), ∫V^χ·∇ω_{2σ}dω = ∫p_σ∗(V^χω)·∇ω_σdx = -½∫(div V^χ_σ)ω_σ²dx+2∫_0^σ∫(∂_iV^χ_u∂_iω_u)·∇ω_{2σ-u}dxdu, so
(6.3) |∫V^χ·∇ω_{2σ}dω| <= C‖∇V^χ‖_3{‖ω_σ‖_3²+g(σ)∫_0^σg(u)du} <= Cσ^{-2ζ} for σ <= 1,
and it is <= C‖∇ω_{2σ}‖_∞‖V^χ‖_{L¹(ω)} <= Cσ^{-(k+1)/2} for σ >= 1. By (a) and the formula for W in [G, (7.1)], ⟨𝒱,W[ω_{2τ}]⟩ = -c_4∫_0^∞v^{(α-κ)/2-1}(∫V^χ·∇ω_{2τ+v}dω)dv, which is bounded for 0 < τ <= 1, κ in (2(k-s),κ_*], if 2ζ < (α-κ_*)/2. This is the statement of [G, 7.5].

**6.4. Regularity [G, 7.6, 7.7].** These two steps use only 7.3, (7.5), (6.3) and the L³-bounds in (b); I checked them, they hold unchanged. κ_*, and then κ^*(k,s), are chosen there and depend only on k and s. Result: ω = χν has a density in L³ and I_e(0) < ∞. Applied to ν(λ·), λ >= 1, this gives ν = n dx, n in L³_loc(R^k).

**6.5. The density is subharmonic [G, 7.8].** One line changes. There V^χ_τ → V^χ uniformly; now V^χ_τ → V^χ in L³_loc, by (b). This is used only for ∫G_δ(ω_τ)∇φ·V^χ_τdx → ∫G_δ(n_1)∇φ·V^χdx, where 0 <= G_δ <= 1, G_δ(ω_τ) → G_δ(n_1) almost everywhere and φ has compact support; so convergence in L³_loc is enough. The identity V = V^χ almost everywhere on {n_1 > 0} follows from (a), because V = K∗n_1 is in L³_loc. For ⟨𝒱,e^{τΔ}X⟩ = ∫p_τ∗(V^χω)·X dx use (6.2). So for all 0 <= φ in C_c^∞(R^k)
(6.4) ∫n(y)𝓛φ(y)dy <= 0, 𝓛φ(y) = ∫(φ(y)-φ(x))|x-y|^{-s-1}dx.

**6.6. End [G, 7.9].** By (6.4) the mollifications n_ε satisfy (-Δ)^{(s+1-k)/2}n_ε <= 0, and the mean value inequality gives n_ε(p) <= CR_0^{-k}Σ_i2^{-(s+1)i}ν(B(0,2^{i+2}R_0)) <= CR_0^{s-a-k} → 0 as R_0 → ∞, by (L1) for balls about 0 only. So ν = 0. ∎

## 7. Compactness and end of the proof of Theorem R

**7.1. Parameters.** Let g < g_1(s). First take κ_0 in [κ^*(k,s),2(k-s)) close to 2(k-s), then ε_0 small, a' = ε_0/4, ε_4 = ε_0/2 (how close and how small is seen from "t < T^{1-ε_0}" in 4.1 and from (7.3)); ε_1, ε_2, ε_3 as in 4.1, γ = ε_2/(2(s+1)). Let R_μ >= 1 be as in [G, 4.2(c)]: 𝔇(R)³R^{s-κ_0} >= c for R >= R_μ. Put h_+ = T^{ε_1+3ε_2-1}t² and h_* = max(h_+,R_μ). As ε_1+3ε_2 < 3ε_0/4, h_+ <= T^{-ε_0/4}t; so h_* < t for large T.

**Proposition 7.** For all large T: 𝔇(h_*) <= T^{ε_4}at(t/h_*)^{a'}.

*Proof.* Suppose that this fails for T = T_j → ∞. Choose r_j in [h_*,t] with 𝔇(r)r^{a'} <= 2𝔇(r_j)r_j^{a'} for all r in [h_*,t]. Then 2𝔇(r_j) >= T^{ε_4}at(t/r_j)^{a'}, while 𝔇(r_j) <= Cat(t/r_j)^s ([G, (5.1)]); so J_j := t/r_j → ∞. Let ν_j(F) = μ(r_jF)/(r_j^s𝔇(r_j)). For 1 <= ρ <= J_j, 𝔇(ρr_j) <= 2ρ^{-a'}𝔇(r_j), so by [G, (4.1), 4.2(a)]
(7.1) ν_j(B(0,ρ)) <= Cρ^{s-a'}, h(χ_ρν_j) <= Cρ^{s-κ_0-3a'}, ∫_{|y|>=ρ}|y|^{-s-1}dν_j <= Cρ^{-1-a'},
and ν_j(B(0,ρ_0)) >= c for a fixed ρ_0 ([G, 8.1]). As in (4.3), for fixed ρ, large j and 0 < τ <= 1
(7.2) ∬_{B(0,ρ)²}|x-y|^{1-s}1_{|x-y|<τ}dν_jdν_j <= C_ρτ^{1+κ_0/2}.
By Proposition 6, after a rotation (L into R^k×{0}, as dim L <= k), supp ν_j∩B(0,J_j) ⊂ {|x''| <= w/r_j}, and w/r_j <= w/h_+ = 16T^{-ε_2} → 0. So a subsequence converges weakly to a measure ν ≠ 0 on R^k. (L1) holds with a = a', and (L2) holds because h is lower semicontinuous ([G, 8.1]).
*(L3).* Let X in Lip_0(R^k;R^k), supp X ⊂ B(0,ρ_1), X̂(x',x'') = X(x')χ(x''), and n >= 4ρ_1+8, n < J_j. Write (4.1) in the variable x/r_j and move the charges with nr_j <= |y| < T/8 to the right side:
 ½∬_{B(0,n)²}K(x-y)·(X̂(x)-X̂(y))dν_jdν_j = -∫(q_j+F_j)·X̂dν_j,
 F_j(x) = ∫_{|y|>=n}[K(x-y)-K(-y)]dν_j(y), |F_j| <= C(ρ_1+2)n^{-1-a'} on supp X̂, q_j = 𝔇(r_j)^{-1}{q+∫_{nr_j<=|y|<T/8}K(-y)dμ(y)}.
In the last integral the dyadic shells inside B(0,t) give at most CΣ_l𝔇(2^lnr_j) <= Cn^{-a'}𝔇(r_j), the others at most CMt^{-s} = Cat. By Lemma 2 and 𝔇(r_j) >= ½T^{ε_4}at: |q_j| <= C{T^{ε_3-ε_4}+n^{-a'}}, and ε_3 < ε_4. Let j → ∞ (weak convergence and (7.2), n outside a countable set), then n → ∞: this gives (L3) for ν. (So the constant field q of [G, 8.1] is 0 for a simple reason.) By Theorem L, ν = 0, a contradiction. ∎

**7.2. End.** *Case h_+ < R_μ.* Then h_* = R_μ, and c <= 𝔇(R_μ) <= CT^{ε_4}at·t^{a'} <= CT^{ε_4+a'}t/T <= CT^{ε_4+a'-ε_0} = CT^{-ε_0/4}, which is impossible for large T. (For s >= 1+2k/3 this case has to be considered; in [G] t²/T → ∞.)
*Case h_+ >= R_μ.* Here s-κ_0 > s-2(k-s) = u > 0. By [G, 4.2(c)] at h_+ and Proposition 7, with t/h_+ <= T/t and h_+ <= T^{ε_0}t²/T,
 c <= 𝔇(h_+)³h_+^{s-κ_0} <= T^{3ε_4+(s-κ_0)ε_0}(at)³(T/t)^{3a'}(t²/T)^{s-κ_0}.
Write M = T^{g'}, t = T^τ, a = Mt^{-s-1}. Then g' <= g+o(1), and a <= C/T means τ >= τ_0-o(1), τ_0 = (g'+1)/(s+1). So
 E(τ) := 3(g'-sτ)+3a'(1-τ)+(s-κ_0)(2τ-1) >= -C_sε_0-o(1).
E is decreasing in τ, so E(τ_0) >= -C_sε_0-o(1). Multiply by s+1:
(7.3) (2g'+1-s)(s-κ_0)-3(1-a')(s-g') >= -C_s'ε_0-o(1).
The left side is increasing in g', and for κ_0 = 2(k-s), a' = 0 it equals (3+2u)(g'-g_1(s)). As g < g_1(s), (7.3) is false for large T if κ_0 is close enough to 2(k-s) and ε_0 is small enough. This contradiction proves Theorem R, hence S1 and S2 (condition (P) holds for d <= 11; d > s+1 means d >= 5 in S1 and d >= 6 in S2). ∎

**Order of the constants:** g; κ_* and κ^*(k,s) (Theorem L); κ_0; ε_0 (then a', ε_4, ε_1, ε_2, ε_3); λ, λ_1 (depending on ε_1, ε_3); γ, c_γ; Λ_0; I, p; last T → ∞ along the sequence of radii with μ(B(0,T)) <= C_*T^g. All constants C may depend on μ, but not on T.

## 8. Extension: all non-integer s with (P)

**Theorem R'.** Theorem R holds for all non-integer s in (3,d-1) with (P). With [G] (3/2 <= s < 3) and the sheet (1 < s < 1.808): **for d <= 11, and for s >= d-3 in every dimension, Question 10.4 has a positive answer for every non-integer s in (1,d-1).**

*Proof.* Sections 2 and 4–7 do not use s < 5, except through Lemma 1. So let 5 < s < d-1 satisfy (P), κ = s-1-2γ; if κ <= 4, Lemma 1 holds as before, so let κ > 4. In the proof of Lemma 1 the condition κ <= 4 was used only for the upper bound in (3.3). With a, b, η as there,
 Φ_l = -arctan(ξ/γ)+arctan(η/a)+arctan(η/(a+1))-E_l, E_l = [A_η(b+κ/2)-A_η(b)]-[A_η(a+κ/2)-A_η(a+2)].
So it is enough to show E_l > 0; then (3.3) holds again.
*s >= d-3.* Then b-(a+2) = (d+1-s)/2-2 <= 0. As A_η' is positive and decreasing, ∫_{a+2}^{a+κ/2}A_η' <= ∫_b^{b+κ/2-2}A_η' < ∫_b^{b+κ/2}A_η'.
*s < d-3, d <= 11.* Let P = 2+γ/2, S_1 = β/2, S_2 = (d-β)/2, R = (d-γ)/2; these are a+2, a+κ/2, b, b+κ/2 for l = 0; for general l add l/2. Put σ_1 = min(S_1,S_2), σ_2 = max(S_1,S_2). Then P < σ_1 <= σ_2 < R (since κ > 4 and (d+1-s)/2 > 2) and σ_1+σ_2 = d/2. Let Ψ = Γ'/Γ (concave). For γ → 0
 Ψ(P)+Ψ(R)-Ψ(σ_1)-Ψ(σ_2) >= Ψ(P)+Ψ(R)-2Ψ(d/4) → Ψ(2)+Ψ(d/2)-2Ψ(d/4) >= Ψ(2)+Ψ(11/2)-2Ψ(11/4) = 0.396… > 0,
because the expression decreases in d. So for small γ, ∫_P^{σ_1}Ψ' < ∫_{σ_2}^RΨ'. By the lemma in [Ref, 3.3], H(v) = A_η'(v+l/2)/Ψ'(v) is increasing; so ∫_P^{σ_1}A_η'(v+l/2)dv <= H(σ_1)∫_P^{σ_1}Ψ' < H(σ_2)∫_{σ_2}^RΨ' <= ∫_{σ_2}^RA_η'(v+l/2)dv, that is E_l > 0. This needs γ <= γ_1(d,s); since γ = ε_2/(2(s+1)), it is one more condition on ε_0. ∎

*(This is the positivity of the sheet's "second Theorem" for κ near s-1. It was not asked in S1–S3 and should get its own check. Numerically: all m_l > 0 for 3 <= d <= 11, 1.6 <= s < d-1, γ in {10^{-3},10^{-2},0.05,0.25}, l <= 40, 10^{-6} <= ξ <= 10^4.)*

## 9. Self-check

**What is used without a new proof.** [Ref]: Lemmas 6.1, 6.2, Prop. 6.3(a), 4.1–4.3, Theorem 4, (3.3), (3.6), (3.7), the lemma in 3.3, 5.1, 5.2 (through [G]). [G]: Section 4; 5.1, 5.2, (5.1), the first half of the proof of 5.1; the facts on ρ_0 and on h in 8.1; Sections 7.1–7.3, 7.6, 7.7, 7.9 and the parts of 7.4, 7.5, 7.8 not mentioned in Section 6. I went through all these proofs of [G] line by line for the present range of s; none of them uses s < 3 or A < 1 apart from the places in the table of Section 2.
*One harmless slip in [G, Lemma 6.1]:* the induction hypothesis m_l <= δ_02^{-2s(l+1)} is not true for l = 0 at the start (only m_0 <= δ_0 is known). It has to read m_l <= δ_02^{-2sl} for l >= 0; the rest does not change (done in Lemma 5 above).

**Points to attack.**
1. Lemma 1(d): the sign for l >= 1 near ξ = 0 needs κ < s-1 (γ > 0): m_l(0) is a positive multiple of γ. For κ > s-1 the form is indefinite. So the exponent 1+γ in (4.4) cannot be lowered below 1 in this way, and the small loss T^{(s+1)γ} in Corollary 4 is paid by the gain (t/ρ)^{(s+1)/s} <= T^{-ε_2}; therefore γ is chosen after ε_2.
2. Lemma 3: the field term is linear in μ, the form is quadratic. This is why a bound for A_p follows at every point p, on or off the slab.
3. Corollary 4 is the only place where niceness (θ <= 1) at small scales is used, besides Lemma 5.
4. Proposition 6, Step 2: the charges of the slab push a point above the slab further away (favourable sign), so no density bound near x_1 is needed.
5. Theorem L: all steps after 6.3 use L³-bounds only.
6. Section 7.2, case h_+ < R_μ (it can occur only for s >= 1+2k/3, and it is excluded).

**Why s >= 14/3 is not an obstacle.** With (L2) alone, thin dense threads (thickness r_1, density ~ 1/r_1) of length 1 have finite energy ∬θ²r^{-κ_0}(dr/r)dμ ~ r_1^{s-κ_0-4} as r_1 → 0 if s-κ_0 > 4, that is for s > (4+2k)/3 (= 14/3 for k = 5). So energy bounds alone could not exclude them there. Lemma 3 excludes them, because a thread is not in equilibrium in the directions across it.

**Test of Theorem L.** H^{k-1} on a hyperplane of R^k satisfies (L1) and (L3) (it is symmetric about each of its points, and s-1 < k-1 < s gives absolute convergence), but (L2) fails for it, because θ(x,r) ~ r^{k-1-s}. So (L2) cannot be dropped; the pointwise bound of [G] with A < 1 can.

**Not claimed:** integer s; the strong form ε = s/2; S3 for k = 1; s > 3 without (P).

Finished: 30 December 2026, 02:04 AM PT.
