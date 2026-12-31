Curated by Paata Ivanisvili

# Blind reconstruction: N131, all measurable sets, part 2 (Theorem 12, Lemma G, Theorem 12')

Start: Wed Dec 30 11:54 PM PT 2026. Read: briefs/OWN_VM_RULES.md, briefs/CHECK_BRIEF.md, blind_inputs/N131_allsets_level1_part2.md (md5 b043b5553b248f937aa2b3f40c8b375f). Nothing else about the problem was opened.

| statement | verdict | level |
|---|---|---|
| Theorem 12 | PROVED (even with a = Cℓ/h and +Cℓ; only the levels s_k ≤ β may count, Remark 1.6) | 1 |
| Lemma G | PROVED (even with at most Cn^{0.9} exceptional members) | 1 |
| Theorem 12' | PROVED (additive term C log T; same reading of the levels) | 1 |

**Idea of Theorem 12.** (1) It suffices to find Σ' ⊃ Σ+(−a,a), |Σ'| ≤ |Σ+(−a,a)|{1+Ce^{−c_6Θ}(1+β/h)}, outside of which (f1_I)^ is as small as f^ is outside Σ; then (N) is applied to f1_I and Σ'. (2) For a gap g the function that is (f1_{right of g})^ in the lower and −(f1_{left of g})^ in the upper half plane is analytic across every interval on which f^ is small, and it decays like e^{−2π·dist·|η|} on the side of the neighbours. So U_I = log|(f1_I)^| satisfies |D|U_I ≤ π|I| everywhere and −|D|U ≥ c·(distance of the blocks) away from Σ, and a maximum principle holds against potentials w. (3) w is built by successive obstacle problems (partial balayage of the measure Cβ1_{Σ_a} to the densities 16s_k, k = n,…,0); at a good level k the part ct̃_k of the mass may be absorbed. The measure that remains has density ≤ δ_0h, so its support has measure ≤ Ce^{−c_6Θ}(β/h)|Σ_a|.

## 0. Conventions and result

Scaling: h = 1. N = number of blocks. Only the levels with s_k ≤ β count (as in Lemma G), i.e. s_n ≤ max(β,1) < s_{n+1}; see Remark 1.6. *Proved is more than Theorem 12:* a = Cℓ/h and additive term Cℓ with ℓ = log(N+2) only; Σ any finite union of bounded intervals (or any measurable set with |Σ+(−a,a)| < ∞: then Σ_a is a finite union of bounded intervals).

**Potentials.** P_η = Poisson kernel. For bounded μ on ℝ, μ = O(ξ^{−2}), ∫μ = 0 let V_μ(ζ) = −(1/π)∫log|ζ−s|μ(s)ds. It is continuous on ℂ, harmonic off ℝ, → 0 at ∞; so V_μ(ξ+iη) = P_{|η|}*V_μ(ξ), ∂_ηV_μ = −P_η*μ (η > 0), and (circle means of log)
 (MV) avg_{|ζ−ξ|=ϱ}V_μ = V_μ(ξ)−(1/π)∫_{|s−ξ|<ϱ}log(ϱ/|s−ξ|)μ(s)ds; ∫_{|s|<ϱ}log(ϱ/|s|)ds = 2ϱ.
I write μ = |D|V_μ (|D| = (−d²/dξ²)^{1/2}); for ξ outside supp V: |D|V(ξ) = −(1/π)∫V(s)(s−ξ)^{−2}ds. 𝓟V := V(ξ+iη) = P_{|η|}*V.

**Lemma O (obstacle problem).** ν ≥ 0 bounded, O(ξ^{−2}), σ > 0. There are z ∈ C_c(ℝ), z ≥ 0, and μ with 0 ≤ μ ≤ σ, |D|z = ν−μ, μ = σ a.e. on {z > 0}, ∫μ = ∫ν.
*Proof.* (i) *Barrier.* q(x) = (1−x²)_+^{3/2} has |D|q = (3/2)(1−2x²) on [−1,1] (from |D|[(1−x²)^{1/2}U_{m−1}] = mU_{m−1}, 1−x² = (3−U_2)/4), and −3/2 ≤ |D|q < 0, O(x^{−2}) outside. Let ψ(ξ) = A_1∫_{R_0}^{R_1}q(ξ/ρ)dρ. Then |D|ψ(ξ) = A_1∫_{R_0}^{R_1}(|D|q)(ξ/ρ)dρ/ρ ≥ −C_1A_1 everywhere, and ≥ (3/2)A_1(log(R_1/R_0)−1) for |ξ| ≤ R_0. With ν ≤ σ/2 for |ξ| ≥ R_0, A_1 = σ/(2C_1), R_1 large: |D|ψ ≥ ν−σ, ψ ∈ C_c, ψ ≥ 0.
(ii) Let R > R_1, X = {u ∈ H^{1/2}(ℝ) : u = 0 outside (−R,R)}, 𝓔(u,v) = (1/2π)∬(u(x)−u(y))(v(x)−v(y))(x−y)^{−2}dxdy = ⟨|D|u,v⟩, coercive on X. For ε > 0 let q_ε(t) = min(1,t^+/ε), Q_ε = ∫_0^tq_ε, z_ε the minimiser in X of the convex functional ½𝓔(z)−∫(ν−σ)^+z+∫(σ−ν)^+Q_ε(z): |D|z_ε = g_ε := ν−σ+(σ−ν)^+(1−q_ε(z_ε)) on (−R,R), ν−σ ≤ g_ε ≤ (ν−σ)^+. Testing with z_ε^−: −𝓔(z_ε^−) ≥ ∫(ν−σ)^+z_ε^− ≥ 0, so z_ε ≥ 0. Testing with (z_ε−ψ−ε)^+ (there g_ε = ν−σ ≤ |D|ψ): z_ε ≤ ψ+ε.
(iii) For a sequence ε → 0: z_ε → z weakly in X and a.e., g_ε → g weakly* ; 0 ≤ z ≤ ψ, |D|z = g on (−R,R), ν−σ ≤ g ≤ (ν−σ)^+, g = ν−σ a.e. on {z > 0}. For |ξ| > R_1: |D|z = −(1/π)∫z(s)(s−ξ)^{−2}ds, of modulus ≤ σ/2 for |ξ| ≥ R, if R is large. So μ := ν−|D|z satisfies min(ν,σ) ≤ μ ≤ σ on (−R,R), 0 ≤ μ ≤ σ outside. |D|z ∈ L^1∩L^∞ has the Fourier transform 2π|τ|z^(τ), so ∫(ν−μ) = 0 and z = V_{ν−μ} (difference constant, both → 0). ∎

## 1. Theorem 12

**1.1 Stages.** r := K_1ℓ (K_1 ≥ 1 absolute, chosen in 1.4), a := 8r, Σ_a := Σ+(−a,a), δ_0 := 1/10. We have t̃_i ≤ 2^{(i'−i)/2}t̃_{i'} for i < i' in 𝒢, so t̃_is_i ≤ 2^{−(i'−i)/2}t̃_{i'}s_{i'} and
 (1) Σ_{i∈𝒢,i≤k}t̃_is_i ≤ 3.5·t̃_js_j, j = max{i ∈ 𝒢 : i ≤ k}.
Put d_k := δ_0t̃_ks_k (k ∈ 𝒢), d_k := 0 (1 ≤ k ≤ n, k ∉ 𝒢), σ_k := 16s_k+d_k (1 ≤ k ≤ n), σ_0 := δ_0; Z_{n+1} := Σ_a, ν_n := 16s_{n+1}1_{Σ_a}. For k = n, n−1, …, 0 let (z_k,μ_k) be the pair of Lemma O for (ν_k,σ_k), Z_k := {z_k > 0}, and for k ≥ 1
 ν_{k−1} := μ_k−d_k1_{A_k}, A_k := {ξ : dist(ξ,ℝ∖Z_{k+1}) ≥ 4r} if k ∈ 𝒢, A_k := ∅ otherwise.

**1.2 Lemma 1.** (a) Z_{n+1} ⊂ Z_n ⊂ … ⊂ Z_0, and ν_k ≥ 16s_{k+1} a.e. on Z_{k+1} (0 ≤ k ≤ n). (b) If k ≥ 1 and dist(ξ,ℝ∖Z_{k+1}) ≥ ϱ, then z_k(ξ) ≥ 9s_kϱ. (c) Every component of Z_k has a length ≥ 2a. (d) |Z_0| ≤ C e^{−c_6Θ}(1+β)|Σ_a|, c_6 := δ_0/204.
*Proof.* (a) For k = n the bound is the definition; for k < n: μ_{k+1} = σ_{k+1} on Z_{k+1}, so ν_k ≥ σ_{k+1}−d_{k+1} = 16s_{k+1} (in particular ν_k ≥ 0 everywhere, as A_{k+1} ⊂ Z_{k+2} ⊂ Z_{k+1}). Hence on Z_{k+1}: |D|z_k = ν_k−μ_k ≥ 16s_{k+1}−σ_k ≥ 15s_k (k ≥ 1), ≥ 31 (k = 0). By (MV) on a small circle and 𝓟z_k ≥ 0, z_k > 0 there.
(b) (MV) with the radius ϱ: z_k(ξ) ≥ (1/π)·2ϱ·15s_k.
(c) V_k := Σ_{i=k}^nz_i is > 0 exactly on Z_k, and
 (2) |D|V_k = ν_n−Σ_{i=k+1}^{n}d_i1_{A_i}−μ_k.
Let e ∉ Z_k. dist(e,A_i) ≥ 4r for i > k (e ∉ Z_{i+1}), so −|D|V_k ≤ σ_k on (e−4r,e+4r), and since V_k(e) = 0, V_k(e+iη) = ∫_0^ηP_y*(−|D|V_k)(e)dy ≤ (σ_k+o(1))η. Therefore
 (3) T(e) := (1/π)∫V_k(s)(s−e)^{−2}ds ≤ σ_k for all e ∉ Z_k.
Let O = (e_1,e_2) be a component of Z_k that does not meet Σ_a, u := V_k1_O, ξ_1 ∈ O a maximum point of u. T_O(ξ) := (1/π)∫_{ℝ∖O}V_k(s)(s−ξ)^{−2}ds is convex on O and by (3) < σ_k at e_1, e_2, so sup_OT_O =: κ < σ_k. For small ϱ, by (2) (−|D|V_k ≥ σ_k on O): V_k(ξ_1)+(2ϱ/π)σ_k ≤ avg_{|ζ−ξ_1|=ϱ}V_k ≤ u(ξ_1)+avg(κ|η|) = V_k(ξ_1)+(2ϱ/π)κ, a contradiction. So O meets Σ_a and contains a component of Σ_a.
(d) By (2) μ_k(ξ) = (1/π)∫V_k(s)(s−ξ)^{−2}ds a.e. outside Z_k. For a component O = (e_1,e_2): ∫_{ℝ∖O}(s−ξ)^{−2}dξ = (s−e_1)^{−1}+(e_2−s)^{−1} ≤ |O|[(s−e_1)^{−2}+(e_2−s)^{−2}], so with (3): ∫_{ℝ∖Z_k}μ_k ≤ Σ_O2σ_k|O| and
 (4) ∫μ_k ≤ 3σ_k|Z_k|.
Let m_k := ∫ν_k = ∫μ_k. For k ∈ 𝒢: m_k ≤ 3σ_{k+1}|Z_{k+1}| ≤ 102s_k|Z_{k+1}| (k < n: ν_k ≤ μ_{k+1} and (4); k = n: directly), and |A_k| ≥ ½|Z_{k+1}| by (c) (2a = 16r). So m_{k−1} = m_k−d_k|A_k| ≤ m_k(1−δ_0t̃_k/204), and m_0 ≤ 16s_{n+1}|Σ_a|e^{−c_6Θ}. Finally δ_0|Z_0| ≤ ∫μ_0 = m_0, s_{n+1} ≤ 2(1+β). ∎

**1.3 Comparison functions.** The class of a block J: k(J) = 0 if |J| < 2, otherwise s_{k(J)} ≤ |J| < s_{k(J)+1}; k(J) ≤ n. w_k := Σ_{i=0}^{k}z_i, 𝒲_k := 𝓟w_k; 0 ≤ w_0 ≤ … ≤ w_n, w_n = 0 outside Z_0,
 (5) |D|w_k = ν_k−Σ_{i=1}^kd_i1_{A_i}−μ_0.
F_J := (f1_J)^, F = f^ = Σ_JF_J, G := |F|²1_{ℝ∖Σ}, ε² := ∫G > 0 (f ≠ 0), E := (P_r*G)^{1/2}, 𝓗 := L²(−r,r), 𝐅_J(ζ)(y) := F_J(ζ+y), ‖·‖ = norm of 𝓗. ζ ↦ 𝐅_J(ζ) is an entire 𝓗-valued function, so log‖𝐅_J(ζ)‖ is subharmonic in ℂ.

**Proposition 2.** ‖𝐅_J(ξ)‖ ≤ e^{4K_1ℓ}e^{w_{k(J)}(ξ)}E(ξ) for all blocks J and all ξ ∈ ℝ.

*Proposition 2 implies Theorem 12.* For ξ ∉ Z_0: ‖𝐅_I(ξ)‖² ≤ e^{8K_1ℓ}E(ξ)². Let Σ' := Σ_a∪(Z_0+(−r,r)). If s ∉ Σ', then (s−r,s+r)∩Z_0 = ∅, so
 2r∫_{ℝ∖Σ'}|F_I|² ≤ ∫_{ℝ∖Z_0}‖𝐅_I(ξ)‖²dξ ≤ e^{8K_1ℓ}∫E² = e^{8K_1ℓ}ε².
By Lemma 1(c),(d) |Σ'| ≤ |Σ_a|+(9/8)|Z_0| ≤ |Σ_a|{1+Ce^{−c_6Θ}(1+β)}. (N) for f1_I ∈ L²(S∩I) and Σ' gives log(∫_I|f|²/ε²) ≤ C_0|S∩I||Σ'|+log C_0+8K_1ℓ. ∎

**1.4 Proof of Proposition 2.** *(i) The maximum.* For fixed δ_1 ∈ (0,1/(1+log r)) consider Φ_J(ξ) = log‖𝐅_J(ξ)‖−log E(ξ)−w_{k(J)}(ξ)−δ_1log(1+ξ²). E is continuous, > 0. ‖𝐅_J‖/E is bounded on ℝ: take φ ∈ C_c^∞ with φ = 1 on J, φ = 0 on the other blocks; F_J = φ^*F; for large |ξ| the part F1_Σ contributes O(|ξ|^{−3}) and E(ξ) ≥ c/|ξ|, and the part F1_{ℝ∖Σ} contributes (Cauchy–Schwarz) at most C(φ,r)(∫G(u)(1+|ξ−u|)^{−2}du)^{1/2} ≤ C'E(ξ). So max_JsupΦ_J =: m is attained, at I and ξ_0; k := k(I). Suppose m ≥ 4r; I derive a contradiction. (Then m < 4r = 4K_1ℓ, and δ_1 → 0 gives the claim.)

*(ii) Bounds off the real line.* Let J = [p_J,q_J]. log‖𝐅_J(ζ)e^{2πiq_Jζ}‖ is subharmonic and bounded above in Im ζ ≥ 0, so for η > 0 it is ≤ P_η*log‖𝐅_J‖(ξ) at ξ+iη; the same with p_J in the lower half plane. By Jensen P_η*log E ≤ ½log(P_{r+η}*G), and P_{r+η}(s−ξ) ≤ CP_r(s−ξ_0) for |ξ−ξ_0|, η ≤ r; P_η*log(1+s²)(ξ) = log((1+η)²+ξ²). Hence, with Λ := e^{m+C_3}E(ξ_0)(1+ξ_0²)^{δ_1}, C_3 absolute: for |ζ−ξ_0| ≤ r
 (6) ‖𝐅_J(ζ)e^{2πiq_Jζ}‖ (Im ζ ≥ 0), ‖𝐅_J(ζ)e^{2πip_Jζ}‖ (Im ζ ≤ 0) ≤ Λe^{𝒲_{k(J)}(ζ)}; ‖𝐅_I(ξ_0)‖ = Λe^{−C_3+w_k(ξ_0)}.

*(iii) ξ_0 ∉ Z_{k+1}.* Let ξ_0 ∈ Z_{k+1} (open), c_I the midpoint of I. log‖𝐅_I(ζ)e^{2πic_Iζ}‖ ≤ P_{|η|}*log‖𝐅_I‖(ξ)+π|I||η|. Take the mean over |ζ−ξ_0| = ϱ → 0. The means of ½log(P_{r+|η|}*G), δ_1log((1+|η|)²+ξ²), π|I||η| exceed the values at ξ_0 by at most ϱ/(πr)+O(ϱ²), 4δ_1ϱ/π+O(ϱ²), 2|I|ϱ (|∂_ylog(P_y*G)| ≤ 1/y). By (5), (1) and Lemma 1(a) |D|w_k ≥ 16s_{k+1}−3.5δ_0s_k−δ_0 ≥ 15s_{k+1} on Z_{k+1}, so by (MV) the mean of 𝒲_k is ≤ w_k(ξ_0)−(30/π)s_{k+1}ϱ. Since |I| ≤ s_{k+1}: 0 ≤ (−9.5+2)s_{k+1}ϱ+2ϱ+O(ϱ²) < 0, a contradiction (s_{k+1} ≥ 2).
In particular ξ_0 ∉ Z_{n+1} = Σ_a: dist(ξ_0,Σ) ≥ 8r. Moreover z_i(ξ_0) = 0 for i > k, so w_n(ξ_0) = w_k(ξ_0) =: w.

*(iv) Loss and gain.* Let 𝒲 := 𝒲_n, i_1 := the largest i ∈ 𝒢, i ≤ k, with A_i∩(ξ_0−r,ξ_0+r) ≠ ∅, τ := t̃_{i_1}s_{i_1} (τ := 0 if there is no such i). For i > k the set A_i has distance ≥ 4r from ξ_0 (ξ_0 ∉ Z_{i+1}). So on (ξ_0−r,ξ_0+r), by (5) (k = n) and (1): −|D|w_n ≤ 3.5δ_0τ+δ_0, and by (MV)
 (7) avg_{|ζ−ξ_0|=r}𝒲 ≤ w+3δ_0(1+τ)r.
*Claim:* for J ≠ I, |ζ−ξ_0| ≤ r, η = |Im ζ|: 𝒲_{k(J)}(ζ)−2π dist(I,J)η ≤ 𝒲(ζ)−3(1+τ)η.
 If there is no i_1, then dist(I,J) ≥ 1 suffices. If k(J) ≥ i_1, then |I|, |J| ≥ s_{i_1}, so dist(I,J) ≥ max(1,t_{i_1}s_{i_1}) ≥ ½(1+τ). If k(J) < i_1: 𝒲−𝒲_{k(J)} ≥ 𝓟z_{i_1}; every s with |s−ξ_0| ≤ 2r satisfies dist(s,ℝ∖Z_{i_1+1}) ≥ r (because dist(ξ_0,A_{i_1}) ≤ r), so z_{i_1}(s) ≥ 9s_{i_1}r by Lemma 1(b), and 𝓟z_{i_1}(ζ) ≥ ½·9s_{i_1}r ≥ 4.5τη (at least half of the Poisson mass lies in |s−Re ζ| ≤ r ≤ 2r−|Re ζ−ξ_0|); with 2πη from dist ≥ 1 the claim follows. In the case that i_1 exists we see also
 (8) 𝒲(ζ) ≥ 4.5τr for |ζ−ξ_0| ≤ r.

*(v) Gluing.* Write J < I for the blocks on the left of I. For |ζ−ξ_0| < 2r let
 𝐇(ζ) := −e^{2πip_Iζ}Σ_{J<I}𝐅_J(ζ) (Im ζ > 0), 𝐇(ζ) := e^{2πip_Iζ}Σ_{J≥I}𝐅_J(ζ) (Im ζ < 0).
By (6): for J < I, Im ζ = η > 0: ‖𝐅_J(ζ)e^{2πip_Iζ}‖ ≤ Λe^{𝒲_{k(J)}(ζ)−2πdist(I,J)η}; for J ≥ I, Im ζ < 0: ‖𝐅_J(ζ)e^{2πip_Iζ}‖ ≤ Λe^{𝒲(ζ)}. So with (iv), for |ζ−ξ_0| ≤ r:
 (9) ‖𝐇(ζ)‖ ≤ NΛexp(𝒲(ζ)−3(1+τ)(Im ζ)^+).
The jump of 𝐇 on (ξ_0−2r,ξ_0+2r) is 𝐇(s+i0)−𝐇(s−i0) = −e^{2πip_Is}𝐅(s), 𝐅(s)(y) = F(s+y). Let Ψ(ζ) := (1/2πi)∫_{|s−ξ_0|<2r}e^{2πip_Is}𝐅(s)(s−ζ)^{−1}ds; its jump is +e^{2πip_Is}𝐅(s) (𝐅 is smooth). So 𝐇+Ψ is analytic in |ζ−ξ_0| < 2r.
 (10) ‖Ψ(ζ)‖ ≤ C_4r^{1/2}E(ξ_0) for |ζ−ξ_0| ≤ r (for real ζ: both boundary values).
Proof: with ζ = ξ+iη, s = ξ+s', Ψ(ζ)(y) is, up to a factor of modulus 1/2π, the integral ∫κ(s')F(ξ+y+s')ds', κ(s') = 1_{(α_1,α_2)}(s')e^{2πip_Is'}/(s'−iη), α_1 ∈ [−3r,−r], α_2 ∈ [r,3r]. Its L²(dy)-norm is ≤ ‖κ^‖_∞(∫_{|s−ξ_0|≤3r}|F|²)^{1/2}, and ‖κ^‖_∞ is bounded by an absolute constant (truncated Hilbert and Poisson kernels). Since (ξ_0−3r,ξ_0+3r)∩Σ = ∅ and P_r ≥ 1/(10πr) on (−3r,3r), ∫_{|s−ξ_0|≤3r}|F|² ≤ 10πrE(ξ_0)².

*(vi) End.* If K_1 is large, C_4r^{1/2} ≤ e^r. Since m ≥ 4r, C_4r^{1/2}E(ξ_0) ≤ e^{r−m}Λ ≤ e^{−3r}Λ, and by (8) 𝒲−3(1+τ)η ≥ −3r for |ζ−ξ_0| ≤ r. So ‖𝐇+Ψ‖ ≤ 2NΛexp(𝒲−3(1+τ)(Im ζ)^+), and by subharmonicity, (7) and avg (Im ζ)^+ = r/π:
 log‖(𝐇+Ψ)(ξ_0)‖ ≤ log(2NΛ)+w+(3δ_0−3/π)(1+τ)r ≤ log(2NΛ)+w−0.6r.
With (10): ‖Σ_{J≥I}𝐅_J(ξ_0)‖ ≤ 3NΛe^{w−0.6r}. By the reflection x → −x also ‖Σ_{J≤I}𝐅_J(ξ_0)‖ ≤ 3NΛe^{w−0.6r}. As 𝐅_I = Σ_{J≥I}𝐅_J+Σ_{J≤I}𝐅_J−𝐅 and ‖𝐅(ξ_0)‖ ≤ (10πr)^{1/2}E(ξ_0) ≤ Λe^{−3r}: ‖𝐅_I(ξ_0)‖ ≤ 7NΛe^{w−0.6r}. But ‖𝐅_I(ξ_0)‖ = Λe^{w−C_3} by (6). So 0.6K_1ℓ ≤ log(7N)+C_3, which is false for K_1 large. ∎

**1.5 What was used.** The number N of blocks (ℓ ≥ log(N+2)), Σ finite union of bounded intervals (qualitatively: E(ξ) ≥ c/|ξ|, components of Σ_a), (N) only at the end for f1_I. The number of components of Σ, the ratios of lengths and the bound for log(‖f‖²/ε²) are not needed. Constants in the order: δ_0 = 1/10, c_6 = δ_0/204, C_3, C_4 absolute, K_1.

**1.6 Remark: the levels with s_k > β must not count.** The Setting requires only β < s_{n+1}. If n could be larger than log_2(β/h), one could put empty levels k (s_k > β, t_k = 1) into 𝒢, Θ → ∞, and the statement would read log(∫_I|f|²/ε²) ≤ C_0|S∩I||Σ_a|+Cℓ². *This is false.* So s_n ≤ max(β,h) (as in Lemma G) is a necessary hypothesis.
*Example* (h = 1, B = 2m large, α = B^{−1/4}, κ = ⌈B^{1/2}⌉). P(e^{iθ}) := 2cos(α/2)^{2m}e^{imθ}T_{2m}(cos(θ/2)/cos(α/2)) is a polynomial of degree 2m in z = e^{iθ}, P(0) = 1, |P| ≤ 2e^{−mα²/4} for α ≤ |θ| ≤ π, |P| ≤ 2e^{mα} on |z| = 1. p := 1−(1−P)^κ = 1+Σ_{j≥κ}c_jz^j has the degree Bκ, |p| ≤ 4κe^{−mα²/4} ≤ e^{−√B/10} for |θ| ≥ α, and |p| ≤ e^X on |z| = 1, X ≤ CB^{5/4}. Let θ = −4πξ/κ (points 2j/κ on the x-axis), and
 F := b^·{1+χ·(p−1)}, b^ = a translate factor times sinc(wξ/2q)^{2q}, q = ⌈√B⌉, supp b = [0,w]; χ = 1_{(−3R/2,3R/2)}*κ_1^, supp κ_1 ⊂ [−1/8,1/8], κ_1^ = c·sinc(ξ/8q_1)^{2q_1}, q_1 = ⌈2X⌉, R = Cq_1, w = Cq/R ≤ 1/8.
Then f = b+f_2, supp f_2 ⊂ [2−1/8, 2B+1/4]: two blocks with distance ≥ 1, I = [0,w], β ≈ 2B. 1−χ = O(e^{−√B}) on (−R,R), χ = O(e^{−2X}) for |ξ| > 2R, ∫_{|ξ|>R}|b^|² ≤ e^{−2√B}‖b‖². With Σ := {|ξ| < 2R, |θ(ξ)| < α mod 2π} we get ∫_{ℝ∖Σ}|F|² ≤ e^{−√B/6}‖b‖², i.e. log(∫_I|f|²/ε²) ≥ √B/6. The components of Σ have length ακ/2π ≥ cB^{1/4} ≫ a, so |S∩I||Σ_a| ≤ CwRα ≤ C√B·α = CB^{1/4}; all numbers are powers of B, ℓ ≤ C log B. For B → ∞: √B/6 > C_0·CB^{1/4}+C(log B)^2. (The example also shows that for 𝒢 = ∅ the factor {…} must be at least c(β/h)^{1/4}.) ∎

## 2. Theorem 12'

h = 1. The blocks have mutual distances ≥ 1 and lie in an interval of length ≤ T², so N ≤ T²+1, β ≤ T², ℓ := log(N+2) ≤ C log T. r := K_1ℓ, a_0 := 8r ≤ a = (log T)^5, ρ = T(log T)^{10} ≥ 4a, 16r (T ≥ C). We may assume |Z|, |Σ_a∖Z| < ∞ (otherwise nothing is to be shown); so Z, Σ_a are finite unions of bounded intervals. Changes in Section 1:

**2.1 Data.** G := |F|²1_{ℝ∖Σ}+e^{−3C_0T}Σ_J|F_J|², E := (P_r*G)^{1/2}; ∫E² = ∫G = Λ_0 (Σ_J‖F_J‖² = ‖f‖²). *Trivial bound:* since P_r ≥ 1/(10πr) on (−r,r), ‖𝐅_J(ξ)‖² ≤ 10πr e^{3C_0T}E(ξ)², so for T ≥ C
 (11) log‖𝐅_J(ξ)‖ ≤ log E(ξ)+2C_0T for all ξ, J.
Z_{n+1} := (Σ∖Z)+(−a_0,a_0), ν_n := 16s_{n+1}1_{Z_{n+1}}, all other definitions of 1.1 unchanged. The components of Z_{n+1} have length ≥ 2a_0 = 16r, so Lemma 1 holds with Z_{n+1} in place of Σ_a (only this property was used):
 |Z_0| ≤ Ce^{−c_6Θ}(1+β)|Z_{n+1}|. *And |Z_{n+1}| ≤ 2|Σ_a∖Z|:* a point of Z_{n+1}∩Z has distance < a_0 from some s ∈ Σ∖Z, so it lies within a_0 of an end point e of Z and s lies on the other side of e, |s−e| < a_0. The component of ℝ∖Z at e has length ≥ ρ ≥ 4a, so (s−a,s+a)∖Z contains an interval of length ≥ a within the distance 2a from e. These intervals lie in Σ_a∖Z and are disjoint for different e. So |Z_{n+1}∩Z| ≤ |Σ_a∖Z|, and Z_{n+1}∖Z ⊂ Σ_a∖Z.

**2.2 The set Z.** Let κ ∈ C_c^∞(−1,1), κ ≥ 0, ∫κ = 1, κ_ρ(s) = (4/ρ)κ(4s/ρ), w_Z := 2C_0T·1_{Z+(−3ρ/4,3ρ/4)}*κ_ρ. Then w_Z = 2C_0T on Z+(−ρ/2,ρ/2), w_Z = 0 outside Z^♯ := Z+(−ρ,ρ), and
 (12) | |D|w_Z | ≤ 2C_0T·(4/ρ)‖|D|κ‖_{L^1} ≤ C(log T)^{−10} ≤ δ_0/10 (T ≥ C).

**Proposition 2'.** ‖𝐅_J(ξ)‖ ≤ e^{4K_1ℓ}e^{w_{k(J)}(ξ)+w_Z(ξ)}E(ξ) for all J, ξ.
*Proof.* As in 1.4 with w_k+w_Z in place of w_k (𝒲_k+𝓟w_Z in place of 𝒲_k). (i) ‖𝐅_J‖/E is bounded by (11), so the maximum m is attained at some (I,ξ_0); let m ≥ 4r. By (11) and m > 0: ξ_0 ∉ Z+(−ρ/2,ρ/2). (ii) unchanged. (iii) By (12) |D|(w_k+w_Z) ≥ 15s_{k+1} on Z_{k+1}, so ξ_0 ∉ Z_{k+1}; in particular ξ_0 ∉ Z_{n+1}. Together: dist(ξ_0,Σ) ≥ min(a_0,ρ/2) = 8r. (iv) (7) holds for 𝒲+𝓟w_Z and w+w_Z(ξ_0) (the additional term is ≤ (2r/π)δ_0/10 and (2/π)(1.1+3.5τ) ≤ 3(1+τ)); the claim and (8) are unchanged, because w_Z ≥ 0 is the same for all classes. (v), (vi) unchanged: (10) needs only ∫_{|s−ξ_0|≤3r}|F|² ≤ ∫_{|s−ξ_0|≤3r}G ≤ 10πrE(ξ_0)². ∎

**2.3 Conclusion.** Let Σ' := (Z_0∪Z^♯)+(−r,r). For ξ ∉ Z_0∪Z^♯: ‖𝐅_I(ξ)‖ ≤ e^{4K_1ℓ}E(ξ), so as in 1.3 2r∫_{ℝ∖Σ'}|F_I|² ≤ e^{8K_1ℓ}Λ_0. |Σ'| ≤ (9/8)|Z_0|+4|Z| ≤ 4|Z|+Ce^{−c_6Θ}(1+β)|Σ_a∖Z|. (N) for f1_I and Σ':
 log(∫_I|f|²/Λ_0) ≤ C_0|S∩I|{4|Z|+Ce^{−c_6Θ}(1+β/h)|Σ_a∖Z|}+C log T.
This is stronger than Theorem 12'. ∎

## 3. Lemma G

h = 1. *Constants:* φ := c_6/10, q := max(40,⌈log_2(20/c_6)⌉) (so 2^q ≥ 2/φ), t := 2^{−q}, η := 1/200, c := c_6t/(6q). Proved: at most Cn^{0.9} exceptional members.

**3.1 The process 𝓑_E.** k_0 := ⌊η log_2n⌋+1, 𝒢_0 := {k_0+iq : i ≥ 0, k_0+iq ≤ 2log_2n}, M := |𝒢_0| ≤ (2/q)log_2n+1. Let E ⊂ 𝒢_0. Start with the family of all members and go through k ∈ 𝒢_0 in increasing order. *Active* at k: the blocks of the present family of length ≥ s_k; N_k = their number, L_k = their total length. If k ∈ E, or if s_kN_k > φL_k ("skip"), or if N_k = 0, nothing is changed. Otherwise ("merging level") every maximal chain of consecutive active blocks with distances < ts_k is replaced by its convex hull (inactive blocks inside of the hull disappear). All families consist of disjoint intervals with distances ≥ 1 that cover all members.
(F1) With k^+ = k+q: L_{k^+} ≤ (1+tφ)L_k at a merging level (at most N_k gaps < ts_k are added, N_ks_k ≤ φL_k); L_{k^+} ≤ (1−φ/2)L_k at a skip level (at most φL_k/(2s_k) < N_k/2 blocks have length ≥ 2s_k/φ; so ≥ N_k/2 active blocks are shorter than 2s_k/φ ≤ s_{k^+}, their total length is ≥ s_kN_k/2 > φL_k/2, and they are inactive at k^+); L_{k^+} ≤ L_k for k ∈ E. As L_{k_0} ≤ n: all L_k ≤ L_max := n(1+tφ)^M ≤ Cn^{1+1/q} < n² (n ≥ C).
(F2) After a merging level k two different blocks of lengths ≥ s_k have distance ≥ ts_k, and this stays true: later hulls are formed from blocks of lengths ≥ s_{k'} ≥ s_k, so their end points are end points of old blocks of length ≥ s_k.

**3.2 The process of K.** Let |K| ≤ n^η < s_{k_0}. K is never active. If K is a block of the present family at the level k, let g_k(K) be the open interval between the nearest active blocks on the left and on the right of K (unbounded, if one is missing). K is *trapped* at k if |g_k(K)| < ts_k. Define E(K) recursively: k ∈ E(K) iff K is trapped at k in the process 𝓑_{E(K)∩[k_0,k)}. At a merging level k ∉ E(K) K lies in no hull (otherwise its two neighbouring active blocks would be in one chain, i.e. at distance < ts_k). So K remains a block. Take the final family of 𝓑_{E(K)}, β = its longest block, 𝒢 := {merging levels k with s_k ≤ β}, t_k := t. By (F2) the separation property holds; t̃_k = t, Θ = t|𝒢|.

**3.3 The estimate.** If β ≤ n^{1/2}, then e^{−c_6Θ}(1+β) ≤ 2n^{1/2} suffices. Let β > n^{1/2}, k' := max{k ∈ 𝒢_0 : s_k ≤ β}, M' := |𝒢_0∩[k_0,k']| ≥ (log_2β−k_0)/q ≥ (2/5q)log_2n (n ≥ C). Block lengths never decrease, so N_k > 0 for k ≤ k' (otherwise the final lengths were < s_k ≤ β) and nothing happens after k'. Let a_1, a_2, a_3 be the numbers of merging levels, skip levels, levels in E(K) up to k'; a_1+a_2+a_3 = M'. The longest block is counted after the step k', so by (F1) β ≤ n(1+tφ)^{a_1}(1−φ/2)^{a_2−1} (≤ n(1+tφ)^{a_1} if a_2 = 0). With Θ = ta_1, φ = c_6/10, t ≤ 1/20:
 e^{−c_6Θ}(1+β) ≤ 4n·exp(−0.9c_6ta_1−(c_6/20)a_2) ≤ 4n·exp(−0.9c_6t(a_1+a_2)).
If a_3 ≤ M'/2, this is ≤ 4n·exp(−0.18c_6t(log_2n)/q) ≤ 4n^{1−c}. So K is not exceptional unless |E(K)| ≥ M_0 := (log_2n)/(5q).

**3.4 Counting the exceptional members.** Fix E = {k_1 < … < k_j} ⊂ 𝒢_0, j ≥ M_0, and let 𝒦_E be the set of members K with |K| ≤ n^η, E(K) = E. For all K ∈ 𝒦_E the process is the *same* process 𝓑_E, and K is trapped at k_1, …, k_j. Let g_i(K) := g_{k_i}(K), formed with the active blocks at k_i; |g_i(K)| < ts_{k_i}.
(a) For fixed i the g_i(K), K ∈ 𝒦_E, are equal or disjoint (gaps between consecutive active blocks of one family).
(b) g_i(K) ⊂ g_{i+1}(K), and if they are different, g_{i+1}(K) contains one of the two active blocks at k_i adjacent to g_i(K). Indeed, let J be the active block adjacent to g_i(K) on the left. The blocks between J and K are shorter than s_{k_i}, so they are never active later, and the right end of the block that contains J stays the same as long as it exists. So the nearest active block on the left at k_{i+1} either contains J (same end point), or the block containing J is not active and lies in g_{i+1}(K). The same on the right.
*Type* of K: the set of all i < j with g_i(K) ≠ g_{i+1}(K); at most 2^{j−1} types. Fix a type; it cuts {1,…,j} into p ≤ j chains of lengths b_1, …, b_p, Σb_c = j, on which g_i(K) =: G_c(K) is constant. If the chain c is {i',…,i''}, then
 |G_c(K)| < ts_{k_{i'}} ≤ t2^{−q(b_c−1)}s_{k_{i''}} = 2^{−qb_c}s_{k_{i''}}.
Let 𝒰_c be the union of all G_c(K), K of this type. For c < p let Q = G_{c+1}(K_0) be one of the disjoint intervals of 𝒰_{c+1}. By (b) every G_c(K) with G_{c+1}(K) = Q is adjacent to an active block at k_{i''} contained in Q; there are at most |Q|/s_{k_{i''}} such blocks, each is adjacent to at most two gaps. So |𝒰_c∩Q| ≤ 2(|Q|/s_{k_{i''}})2^{−qb_c}s_{k_{i''}}, and |𝒰_c| ≤ 2^{1−qb_c}|𝒰_{c+1}|. For c = p there are at most N_{k_j} ≤ L_max/s_{k_j} bounded gaps, so |𝒰_p| ≤ 2^{−qb_p}L_max. Together |𝒰_1| ≤ 2^{j}2^{−qj}L_max. The members in one gap g between two active blocks are disjoint and have distances ≥ 1, so there are at most |g| of them. Therefore
 #𝒦_E ≤ 2^{j−1}·2^j2^{−qj}L_max ≤ 2^{−(q−2)j}L_max.
Summation over E with |E| ≥ M_0: the number of exceptional members is at most
 2^M·2^{−(q−2)M_0}L_max ≤ C n^{2/q}·n^{−(q−2)/(5q)}·n^{1+1/q} ≤ Cn^{4/5+4/q} ≤ Cn^{0.9} ≤ Cn^{1−η/2}. ∎

(The lemma holds for every η ∈ (0,1/100): only k_0 changes.)

## 4. Summary

| statement | result | hypotheses, changes |
|---|---|---|
| Theorem 12 | proved, with a = Cℓ/h and additive term Cℓ, ℓ = log(N+2), c_6 = 1/2040 | the levels k ∈ 𝒢 must satisfy s_k ≤ β; with the literal text of the Setting (β < s_{n+1} only, n arbitrary) the statement is false (1.6) |
| Lemma G | proved for every η < 1/100, with ≤ Cn^{0.9} exceptional members, t_k = t(c_6) constant | none |
| Theorem 12' | proved, additive term C log T | the same reading of the levels |

Used from outside: (N); the standard facts on subharmonic functions, on H^{1/2} and on Chebyshev polynomials. Not used: any bound for |Σ|, the number of components of Σ. A test on a grid of the stages in 1.1 (nested sets, every component of Z_k meets Σ_a, mass outside Z_k ≤ 2σ_k|Z_k|, 0 ≤ μ_k ≤ σ_k) showed no exception; it is not part of the proof.
End: Thu Dec 31 12:35:13 AM PST 2026
