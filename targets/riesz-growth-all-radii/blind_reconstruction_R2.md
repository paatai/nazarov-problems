Curated by Paata Ivanisvili

# N055-R2: second blind reconstruction (statements S1, S2)

Started: 30 December 2026, 02:18 AM PT. Input: EX/blind_inputs/n055_R2_blind_statements.md (md5 afeb888210e8a151f5565f69f95cf1e1). Used: constructor_G.md ([G]), reflectionless-square-function/constructor_A.md ([Ref]), the sheet of N055, my report EX/n055_R_blind_reconstruction.md ([B1]); if needed paper/reflectionless-all-dimensions/main.tex. No other file on this target was opened.

| Statement | Status | Level |
|---|---|---|
| S1 (one-centre form, X = \|x\|^{1-s}x; s <= 5, or s >= d-3, or d <= 15) | **PROVED**, and also for all s if d <= 19 (Theorem 1) | 1 |
| S2 (growth, all non-integer s > 2k/3 with (P)) | **PROVED** (Theorem 2); larger range in Section 5 | 1 |

## 0. Plan

- S1 is the limit case γ = 0 (κ = s-1) of Lemma 1 of [B1]: all multipliers are >= 0, the one for l = 0 is positive also at ξ = 0; the right side is the L²(dr/r)-norm of ν(B(0,r))r^{1-s}, which is controlled by the l = 0 part because ν >= 0.
- S2: [B1] with S1 in place of Lemma 1 (loss (log T)^{1/2} instead of T^{Cγ}); this covers all non-integer s > 2k/3 at once.
- Then: exact range of S1 (multipliers), and larger range for S2.

## 1. Statement S1: result

**Theorem 1.** Let d >= 3, 1 < s < d-1, and suppose that s <= 5, or s >= d-3, or **d <= 19**. Let ν >= 0 be a finite measure with compact support in R^d∖{0} and ∬|x-y|^{1-s}dνdν < ∞, X(x) = |x|^{1-s}x. Then
 𝒬(ν) := ½∬K(x-y)·(X(x)-X(y))dν(x)dν(y) >= c(d,s)∫_0^∞(ν(B(0,r))r^{1-s})²dr/r, c(d,s) > 0.
So **S1 is true** (there d <= 15), and it holds for all d <= 19. The exact range for signed measures is in Section 3.

Notation: h = (s-1)/2, D = (d-s+1)/2, so h+D = d/2; 𝒞 = R×S^{d-1}, x = e^τω, v = τ-τ', c = ω·ω', dist² = 2cosh v-2c = |x-y|²/(|x||y|).

## 2. Proof of Theorem 1

**2.1. Diagonalization.** Let dH = |x|^{1-s}dν, a finite measure with compact support on 𝒞. Then 𝒬(ν) = ∬k dHdH, k = dist^{-s-1}[cosh((s-3)v/2)-c cosh((s-1)v/2)]; the bracket is O(dist²) for |v| <= 1, so |k| <= C_R(1+dist^{1-s}) for |v| <= R, and the integral converges absolutely.
Let first H have a bounded density. Put w = (1-s)^{-1}|·|^{1-s}*ν; ∇w = K*ν and K is odd, so 𝒬(ν) = ∫X·∇w dν = ∬∂_τw dH. As |x-z|^{1-s}|z|^{s-1} = A(v,c) := (e^{2v}-2ce^v+1)^{(1-s)/2}, ∂_τw = α*H with α = (1-s)^{-1}∂_vA. α is integrable on 𝒞: ∂_vA = O(e^v) at -∞, O(e^{(1-s)v}) at +∞, with the singularity dist^{-s}, s < d. By the Funk–Hecke formula (coefficients a_l(v) of A(v,·)) and Plancherel's formula in τ
(2.1) 𝒬(ν) = Σ_{l,m}∫m_l(ξ)|ĥ_{lm}(ξ)|²dξ, ĥ_{lm}(ξ) = ∫e^{-iξτ}Y_{lm}(ω)dH, m_l(ξ) = (2π(1-s))^{-1}Re∫a_l'(v)e^{-iξv}dv.
For 0 < γ < s-1, partial integration and [Ref, (3.3)] (with s for s', θ = s-1-γ+iξ) give ∫a_l'(v)e^{(γ-iξ)v}dv = -(γ-iξ)C_1G_l(s-1-γ+iξ). Let γ → 0 (dominated convergence on the left). With η = ξ/2, a = l/2, c_1 = C_1/(π(s-1)) > 0:
(2.2) m_l(ξ) = c_1Re{(-iη)Γ(a-iη)Γ(a+h+iη)/[Γ(a+D-iη)Γ(a+D+h+iη)]}; for l = 0 read (-iη)Γ(-iη) = Γ(1-iη).
As k is integrable on every {|v| <= R} and α on 𝒞, (2.1) holds for all bounded H with compact support.

**2.2. The phase.** Fix η > 0. For x >= 0 let 𝖠(x) = arg Γ(x+iη) and 𝖳(x) = arg(x+iη) in (0,π/2], continuous in x, so 𝖠(x+1) = 𝖠(x)+𝖳(x); 𝖠'(x) = Σ_{n>=0}η/((x+n)²+η²), and g := -𝖠'' = Σ_n2η(x+n)/((x+n)²+η²)² >= 0. The number in braces in (2.2) has the argument -π/2+Θ_l with
(2.3) Θ_l = [𝖠(a+h)-𝖠(a)]-[𝖠(a+D+h)-𝖠(a+D)] = ∫_0^h∫_0^Dg(a+x+y)dydx > 0,
and Re{·} = |·| sin Θ_l. *Claim:* 0 < Θ_l < π for all l >= 0, η > 0, if s <= 5, or s >= d-3, or d <= 19.
By (2.3) Θ_l is symmetric in (h,D) and increasing in h and in D. For fixed h+D = L it is largest for h = D = L/2: with G(x) = -𝖠'(x) (increasing), d/dh∫_0^h∫_0^{L-h}g(a+x+y)dydx = G(a+L-h)-G(a+h) >= 0 for h <= L/2.
(i) *s <= 5 or s >= d-3*, that is min(h,D) <= 2. By symmetry let h <= 2. Then Θ_l < 𝖠(a+2)-𝖠(a) = 𝖳(a)+𝖳(a+1) < π.
(ii) *d <= 19.* By the monotonicity, Θ_l(h,D) <= Θ_l(d/4,d/4) <= Θ_l(5,19/4) =: Θ^*_a, and since 5 is an integer
 Θ^*_a(η) = Σ_{j=0}^4[𝖳(a+j)-𝖳(a+19/4+j)] = arg Π_{j=0}^4(a+j+iη)(a+19/4+j-iη).
The imaginary part of the product is (95/1024)η q_a(η²) with (exact computation, `poly_S1.py`)
 q_a(y) = 256y⁴+(1024a²+8960a+4320)y³+(1536a⁴+26880a³+139040a²+187600a-22899)y²+(1024a⁶+26880a⁵+265120a⁴+1209600a³+2484542a²+1695680a-257975)y+(256a⁸+8960a⁷+130400a⁶+1022000a⁵+4663553a⁴+12476240a³+18608005a²+13475700a+3234168).
For a >= 1/2 all coefficients are positive. For a = 0, since y³ >= 9y²-108 (because (y-6)²(y+3) >= 0),
 q_0(y) = 256y⁴+4320y³-22899y²-257975y+3234168 >= 15981y²-257975y+2767608 > 0,
as 257975² < 6.66·10^{10} < 1.76·10^{11} < 4·15981·2767608. So for a = l/2, l >= 0, the imaginary part is positive for all η > 0. The continuous function Θ^*_a(η) therefore avoids πZ; for η → 0 it tends to 0 (a > 0) or to π/2 (a = 0). So 0 < Θ^*_a < π. This proves the claim. In these cases all m_l(ξ) are positive for ξ ≠ 0 (m_l is even in ξ).

**2.3. Size of m_0.** m_0 is continuous and even, m_0(0) = c_1Γ(h)/(Γ(D)Γ(D+h)) > 0, and m_0(ξ) > 0 for ξ ≠ 0 by the claim. For ξ → ∞ Stirling's formula gives |·| ~ η^{1-2D} = η^{s-d} and Θ_0(η) = hD/η+O(η^{-2}), so m_0(ξ) ~ c|ξ|^{s-d-1}. Hence
(2.4) m_0(ξ) >= c(1+|ξ|)^{s-d-1}, c = c(d,s) > 0.

**2.4. Conclusion for bounded densities H >= 0 with compact support.** Fix 0 <= φ_1 in C_c^∞(R), φ_1 = 1 on [0,log 2], and P(τ) = ∫φ_1(τ-τ')dH(τ',ω'). By Plancherel's formula and (2.1), (2.4), with all m_l >= 0,
(2.5) ∫_RP²dτ = (|S^{d-1}|/2π)∫|φ̂_1|²|ĥ_{00}|²dξ <= C∫m_0|ĥ_{00}|²dξ <= C𝒬(ν).
Let N(r) = r^{1-s}ν(B(0,r)), r = e^τ. Since dν = |x|^{s-1}dH, ν({2^{-j-1}r <= |x| < 2^{-j}r}) <= (2^{-j}r)^{s-1}P(τ-j log 2). So N(e^τ) <= Σ_{j>=0}2^{-j(s-1)}P(τ-j log 2), and by Minkowski's inequality ∫_0^∞N²dr/r <= C∫P²dτ <= C𝒬(ν). *(Here ν >= 0 is used. For signed ν the inequality is false: N̂(ξ) = ĥ_{00}·const/(s-1+iξ), and m_0(ξ) = O(|ξ|^{s-d-1}) is much smaller than |ξ|^{-2}, as s < d-1.)*

**2.5. General ν.** Let ψ_ε be a smooth approximate identity on the group R×SO(d), which acts on 𝒞, and H_ε = ∫ψ_ε(g)(g_*H)dg, a bounded density with support in a fixed compact set. Means of dist^{1-s} over small neighbourhoods are <= C dist^{1-s} (s-1 < d), and ∬(1+dist^{1-s})dHdH <= C(ν)(1+∬|x-y|^{1-s}dνdν) < ∞; ν has no atoms. So ∬k dH_εdH_ε → ∬k dHdH = 𝒬(ν) by dominated convergence. P_ε → P pointwise, so (2.5) holds for H by Fatou's lemma, and then 2.4 applies. ∎

**2.6. Corollary (used for S2).** Under the hypotheses of Theorem 1 on (d,s), let ν be a finite measure with compact support, ν(B(x,r)) <= C_0r^s for all balls, p in R^d, X_p(x) = |x-p|^{1-s}(x-p). Then
 ½∬K(x-y)·(X_p(x)-X_p(y))dνdν >= c(d,s)∫_0^∞(ν(B(p,r))r^{1-s})²dr/r, and the left side converges absolutely.
*Proof.* p = 0. If |x-y| <= max(|x|,|y|)/2, |X(x)-X(y)| <= C|x|^{1-s}|x-y|; otherwise |X(x)-X(y)| <= |x|^{2-s}+|y|^{2-s}, |x-y|^{-s} <= 2^s max(|x|,|y|)^{-s}. So the integral of the absolute value is <= C∫|x|^{2-s}(1+|log|x||)dν < ∞, as ν(B(0,r)) <= C_0r^s and s+2-s > 0. Apply Theorem 1 to ν restricted to {|x| > δ} and let δ → 0 (dominated and monotone convergence; ν({0}) = 0). ∎

## 3. The range of S1

**3.1. A third sufficient condition, all d.** *Theorem 1 also holds if h, D > 2 and*
(3.1) Ψ(h)+Ψ(D) < Ψ(2)+Ψ(d/2), Ψ = Γ'/Γ.
*Proof.* Let D <= h (otherwise exchange them, (2.3) is symmetric); then 2 < D <= h < d/2. Write Θ_l = [𝖠(a+D)-𝖠(a)]-[𝖠(a+h+D)-𝖠(a+h)] = 𝖳(a)+𝖳(a+1)-E, E = ∫_h^{d/2}𝖠'(a+v)dv-∫_2^D𝖠'(a+v)dv. By the lemma in [Ref, 3.3], H(v) = 𝖠'(a+v)/Ψ'(v) is increasing. With (3.1), that is ∫_2^DΨ' < ∫_h^{d/2}Ψ', ∫_2^D𝖠'(a+v)dv <= H(D)∫_2^DΨ' < H(h)∫_h^{d/2}Ψ' <= ∫_h^{d/2}𝖠'(a+v)dv. So E > 0 and Θ_l < π. The rest of Section 2 does not change. ∎
*(By concavity (3.1) holds for all s if Ψ(2)+Ψ(d/2) > 2Ψ(d/4), that is for d <= 15: the difference is 0.00447 for d = 15 and -0.0738 for d = 16. This explains the bound d <= 15 in the statement; 2.2(ii) gives d <= 19.)*

**3.2. Exact range for signed measures.** Let W_d(h) = sup_{l,η}Θ_l(η) for D = d/2-h. By 2.2 it is non-decreasing in h on (0,d/4]. If W_d > π, then, as Θ_l(η) is continuous in η and has the limits 0 or π/2 at η = 0 and 0 at η = ∞, Θ_l takes values slightly above π, some m_l(ξ) is negative, and 𝒬(ν) < 0 for a signed ν. So there is h_c(d) with: 𝒬 >= 0 on signed measures if and only if min(s-1,d-s+1) <= 2h_c(d) (all s if h_c(d) = d/4). *Computed values* (`tables.py`; the supremum is always at l = 0; evidence, not proof, except where 2.2 or 3.1 applies):
 max_sΘ/π = 0.830, 0.873, 0.915, 0.958 for d = 16, 17, 18, 19. For d >= 20 the excluded s form the open interval about d/2+1:

| d | 20 | 21 | 22 | 23 | 24 | 26 | 30 | 40 | 60 | 100 |
|---|---|---|---|---|---|---|---|---|---|---|
| from | 10.636 | 9.086 | 8.531 | 8.170 | 7.903 | 7.521 | 7.052 | 6.482 | 6.029 | 5.700 |
| to | 11.364 | 13.914 | 15.469 | 16.830 | 18.097 | 20.479 | 24.948 | 35.518 | 55.971 | 96.300 |

For d → ∞ the interval tends to (5,d-3) (heuristically its lower end is 5+(16/π)d^{-1/2}(1+o(1))). For *positive* ν and d >= 20 I do not know whether S1 holds inside these intervals; it is not needed for S2.

## 4. Statement S2: result and proof

**Theorem 2.** Let d >= 3, let s in (1,d-1) be not an integer, k = ⌈s⌉, u = 3s-2k > 0, and s <= 3 or s >= d-3 or d <= 11. Let μ ≠ 0 be nice and reflectionless. Then R^{-g}μ(B(0,R)) → ∞ for every g < g_1(s) = [3s+u(s-1)]/(3+2u), and g_1(s)-s/2 = (4k-3s)/(2(3+6s-4k)) > 0. So **S2 is true.** (u > 0 means s > 4/3 for k = 2; for k >= 3 it always holds, since 2k/3 <= k-1.)

**Structure of the proof.** It is the proof of Theorem R in [B1] (my first report), with Corollary 2.6 in place of [B1, Lemma 1]. The hypotheses on (d,s) enter in two places only: (P) in [Ref], that is in [G, Section 4]; and Theorem 1 above, whose range (s <= 5, or s >= d-3, or d <= 19) contains (P). I list all steps, with the changes for the full range of s.

*Step 0: normalization and [G, Section 4].* θ <= 1, 0 in supp μ, κ_0 in (0,2(k-s)), κ_0 < 2, s+κ_0 < 2k-s < k+1 <= d. [Ref, 6.1–6.3] need (P), and s+κ/2 < k for κ <= κ_0; so [G, 4.1, 4.2] hold for all s of the theorem (I checked that neither s >= 3/2, nor s < 3, nor A < 1 is used there):
 h(R) <= C_λΣ_i4^{-λi}𝔇(4^iR)²μ(B(0,2·4^iR))(4^iR)^{-κ_0}, h(R) <= C𝔇(R)³R^{s-κ_0}, 𝔇(R)³R^{s-κ_0} >= c for R >= R_μ.
*Step 1: scales* ([B1, 4.1]). M, a, t, ε_0, ε_1 = ε_0(s-1)/(2s) < ε_0/2, T_1 = T^{1-ε_1}, ε_2 = ε_0/12, ε_3 = ε_2/2, t_+ = T^{ε_2}t; the case t >= T^{1-ε_0} is impossible for small ε_0 and κ_0 close to 2(k-s), because 2k/3-g_1(s) = u(2k-u)/(3(3+2u)) > 0 (0 < u < k). The local equation [B1, (4.1)], the bounds [B1, (4.2), (4.3)] and the bound |q| <= CT^{ε_3}at [B1, Lemma 2] hold for all these s; their proofs do not use s > 3.
*Step 2: the potential at every point.* This replaces [B1, Lemma 3 and Corollary 4].

**Proposition 3.** For large T, t_+ <= ρ <= T^{1-ε_1/2}/32 and p in B(0,2ρ), with δ_0 = M/(aρ^{s+1}) = (t/ρ)^{s+1} <= 1 and s' = max(s,2):
(4.1) A_p := (∫_0^ρ(μ(B(p,r))r^{1-s})²dr/r)^{1/2} <= C aρ²δ_0^{1/s'}, and
(4.2) ∫_{|p-y|<4ρ}|p-y|^{1-s}dμ(y) <= C aρ²T^{-ε_2/2}.

*Proof.* Let ϕ in C_c^∞(B(0,2)), 0 <= ϕ <= 1, ϕ = 1 on B(0,1), ϕ_ρ = ϕ((·-p)/ρ), X_p(x) = |x-p|^{1-s}(x-p), X = ϕ_ρ²X_p in the local equation (X is not Lipschitz at p; multiply by 1-ϕ((·-p)/δ) and let δ → 0, the bounds in the proof of 2.6 are uniform in δ). Since
 (ϕ_ρ²X_p)(x)-(ϕ_ρ²X_p)(y) = ϕ_ρ(x)ϕ_ρ(y)(X_p(x)-X_p(y))+(ϕ_ρ(x)-ϕ_ρ(y))(ϕ_ρ(x)X_p(x)+ϕ_ρ(y)X_p(y)),
the left side of [B1, (4.1)] is ½∬K(x-y)·(X_p(x)-X_p(y))d(ϕ_ρμ)d(ϕ_ρμ)+𝓔, 𝓔 = ∬_{B(0,T/8)²}K(x-y)·X_p(x)ϕ_ρ(x)(ϕ_ρ(x)-ϕ_ρ(y))dμ(x)dμ(y). By 2.6 the first term is >= cA_p². Let J = ∫_{B(p,2ρ)}|x-p|^{2-s}dμ(x).
*𝓔:* if |x-p| < ρ/2 and ϕ_ρ(x) ≠ ϕ_ρ(y), then |x-y| > ρ/2; this part is <= CMρ^{-s}J <= CaρJ. If ρ/2 <= |x-p| < 2ρ, then |X_p(x)| <= Cρ^{2-s}, and this part is <= Cρ^{2-s}[ρ^{-1}E(8ρ)+M²ρ^{-s}] with E(8ρ) <= CMaρ² ([B1, (4.2), (4.3)]).
*Field:* |q+F| <= Caρ on supp X (ρ >= t_+, ε_3 < ε_2), so |∫(q+F)·X dμ| <= CaρJ.
As M = δ_0aρ^{s+1}, all this gives
(4.3) A_p² <= C{δ_0(aρ²)²+aρJ}.
*s <= 2:* J <= Cρ^{2-s}M = Cδ_0aρ³, so A_p² <= Cδ_0(aρ²)².
*s > 2:* for 0 < η <= 1, J <= (s-2)∫_0^{ηρ}μ(B(p,r))r^{1-s}dr+2(ηρ)^{2-s}M (integrate |x-p|^{2-s} by layers over B(p,ηρ)), and by the Cauchy–Schwarz inequality the first integral is <= A_p(∫_0^{ηρ}r²dr/r)^{1/2} <= A_pηρ. Put A_p = αaρ² (α < ∞, because μ(B(p,r))r^{1-s} <= r). Then α² <= C{δ_0+αη+δ_0η^{2-s}}, so α <= C{η+(δ_0η^{2-s})^{1/2}}; η = δ_0^{1/s} gives α <= Cδ_0^{1/s}. This proves (4.1).
*(4.2).* The left side is <= C∫_0^{8ρ}μ(B(p,r))r^{-s}dr. For r <= r_0 = T^{-s-1}ρ it is <= r_0 <= CT^{-1}aρ², as θ <= 1 and aρ >= at = Mt^{-s} >= cT^{-s}. For r_0 <= r <= ρ it is ∫_{r_0}^ρ[μ(B(p,r))r^{1-s}]dr/r <= A_p(log(ρ/r_0))^{1/2} <= Caρ²δ_0^{1/s'}(log T)^{1/2}, and δ_0^{1/s'} = (t/ρ)^{(s+1)/s'} <= T^{-ε_2}, because (s+1)/s' >= 1. For ρ <= r <= 8ρ, μ(B(p,r))r^{-s} <= Mρ^{-s} = δ_0aρ. ∎
*(For s <= 5 and s <= 2 alike no condition on κ is needed here; the loss is only (log T)^{1/2}.)*

*Step 3: the inner cluster is thin.* [B1, Section 5] (Lemma 5, 5.1, Proposition 6) uses only: the local equation, |q| <= CT^{ε_3}at, θ <= 1, s > 1 (convergence of Σ_l4^l2^{-l(s+1)}), k+1 <= d, (s-1)ε_0 >= sε_1, and [B1, (4.5)], which is (4.2) above. So for all s of the theorem: there is a subspace L with dim L <= k such that supp μ∩B(0,t_+) lies within w = 16T^{ε_1+2ε_2-1}t² of L.
*Step 4: Liouville theorem.* [B1, Theorem L] holds for all k >= 2, k-1 < s < k: if κ^*(k,s) <= κ_0 < 2(k-s), a measure ν on R^k with ν(B(0,ρ)) <= Cρ^{s-a'} (ρ >= 1, a' > 0), h(χ_ρν) < ∞ for all ρ, and ∬K(x-y)·(X(x)-X(y))dνdν = 0 for all X in Lip_0(R^k;R^k) is zero. (For s < 1+2k/3 this is also [G, 7.1].)
*Step 5: end.* [B1, Section 7], with a' = ε_0/4, ε_4 = ε_0/2, h_+ = T^{ε_1+3ε_2-1}t², h_* = max(h_+,R_μ). Proposition 7 there, 𝔇(h_*) <= T^{ε_4}at(t/h_*)^{a'}, follows from Steps 0, 1, 3, 4 by compactness; no condition on s enters. If h_+ < R_μ, then c <= 𝔇(R_μ) <= CT^{ε_4+a'-ε_0} → 0, impossible. If h_+ >= R_μ, then 𝔇(h_+)³h_+^{s-κ_0} >= c and s-κ_0 > u > 0 lead to
 (2g'+1-s)(s-κ_0)-3(1-a')(s-g') >= -Cε_0-o(1), M = T^{g'}, g' <= g+o(1),
whose left side is increasing in g' and equals (3+2u)(g'-g_1(s)) for κ_0 = 2(k-s), a' = 0. For g < g_1(s), κ_0 close to 2(k-s) and ε_0 small this is false for large T. ∎

**What was new compared with [B1]:** s in (4/3,3) is treated by the same proof (κ = s-1 may be < 1; then the case s <= 2 of Proposition 3 is used), so [G] is not needed separately for A < 1; and s > 5 for d <= 11 or s >= d-3 (this was [B1, Section 8], now with a proof through Theorem 1).

## 5. A larger range for S2

**Theorem 2'.** Theorem 2 holds, with the same proof, if (P) is replaced by
(P') s <= 3, or s >= d-3, or Ψ(s/2)+Ψ((d-s)/2) < Ψ(3/2)+Ψ((d+1)/2).
(P) implies (P'). For d >= 12, (P') means s < s_0(d) or s > d-s_0(d), where s_0(d) in (3,d/2) is the root of Ψ(s/2)+Ψ((d-s)/2) = Ψ(3/2)+Ψ((d+1)/2) (the left side increases in s on (0,d/2]):

| d | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 20 | 25 | 30 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| s_0(d) | 5.355 | 4.585 | 4.276 | 4.084 | 3.948 | 3.844 | 3.763 | 3.642 | 3.462 | 3.362 | 3.254 |

So for d = 12 S2 holds for all non-integer s in (1,11) outside [5.355,6.645], for d = 13 outside [4.585,8.415], for d = 14 outside [4.276,9.724], and so on; s_0(d) → 3 for d → ∞.

*Proof.* The hypotheses on (d,s) are used in [Ref] and in Theorem 1 only.
(a) *[Ref] under (P').* By the remark at the end of [Ref, 3.4], (P) is used there only through: for every κ in [0,κ_1], M <= 2, or N <= 2, or F(κ) := Ψ(p)+Ψ(q)-Ψ(σ_1)-Ψ(σ_2) > 0, where M = (s+1)/2, N = (d+1-s-κ)/2, p = 3/2+κ/4, q = (d+1)/2-κ/4, {σ_1,σ_2} = {(s+κ/2)/2,(d-s-κ/2)/2}, σ_1 <= σ_2. Let s > 3, s < d-3; then F(0) > 0 by (P'). N decreases in κ, so the κ with N > 2 form an interval that starts at 0. There M, N > 2 give p < σ_1 <= σ_2 < q ([Ref, 3.3]), and since Ψ' is positive and decreasing, 4F'(κ) >= [Ψ'(p)-Ψ'(q)]-[Ψ'(σ_1)-Ψ'(σ_2)] > 0. So F > 0 there.
(b) *Theorem 1 under (P').* For d <= 19, s <= 5 or s >= d-3 see Theorem 1. Let d >= 20, 5 < s < d-3.
 The left side of (P') is symmetric under s → d-s and increasing in s on (0,d/2]. At s = 5 (P') fails, because Ψ(5/2)-Ψ(3/2) = 2/3, while Ψ((d+1)/2)-Ψ((d-5)/2) = 2/(d-5)+2/(d-3)+2/(d-1) <= 2/15+2/17+2/19 < 0.36. So (P') gives min(s,d-s) < 5, and as s > 5, t := d-s is in (3,5). Let D = (t+1)/2 in (2,3), h = (d-t-1)/2 > 7. (P') says ∫_{3/2}^{t/2}Ψ' < ∫_{(d-t)/2}^{(d+1)/2}Ψ'. Shift the first integral by +1/2 and the second by -1/2; as Ψ' decreases,
 ∫_2^DΨ' < ∫_{3/2}^{t/2}Ψ' < ∫_{(d-t)/2}^{(d+1)/2}Ψ' < ∫_h^{d/2}Ψ',
 which is (3.1). So Theorem 1 holds by 3.1. ∎

## 6. Self-check

**Used without a new proof.** [Ref]: 3.3 (lemma), (3.3), and through [G, Section 4] and [B1, Theorem L] the results listed in [B1, Section 9]. [G]: as listed there. [B1]: 4.1, Lemma 2, Section 5, Theorem L, Section 7; I went through these again for 4/3 < s < 3 and for s > 5: they use only s > 1, s not an integer, k+1 <= d, u > 0 and (4.2).

**Numerical checks (evidence only; EX/code_n055_R2_blind/).** `check_S1.py`: the transform of the kernel k, computed directly, agrees with (2.2) to 12 digits for (d,s) = (4,1.5), (5,2.5), (8,5.5), (12,7), (19,10.5), (24,13), l = 0,1,3, ξ = 0,1,5. For (24,13), l = 0, ξ = 5 the multiplier is negative, in agreement with 3.2. `poly_S1.py`: exact coefficients of q_a. `tables.py`, `range_S1.py`: the tables in Sections 3 and 5. `check_Pprime.py`: the phase of [Ref, (3.4)] stays in (0,π) for d = 12,…,25, 30, 40, all κ in [0,2(k-s)] and s up to 0.01 from the end points s_0(d), d-s_0(d); for d = 12, κ = 0, s = 5.5, 6, 6.5 it leaves (0,π), so (P') is sharp for this method.

**Points to attack.**
1. (2.2) for l = 0: the factor (-iη)Γ(-iη) = Γ(1-iη) has no zero at ξ = 0, so m_0(0) > 0, while m_l(0) = 0 for l >= 1. Only l = 0 is used for the lower bound, so the zeros of the other m_l do no harm.
2. 2.4: positivity of ν is used to pass from smooth to sharp cut-offs of the balls.
3. 2.2(ii): monotonicity along h+D = const and in d, and the exact polynomial.
4. Proposition 3: J is estimated by A_p itself; the case s <= 2 (|X_p| bounded near p) is separate.
5. Theorem 2: for s < 3 all dimensions d > s+1 are allowed, since both (P) and Theorem 1 allow s <= 3.

**Consequence for Question 10.4.** For 1 < s <= 4/3 there is no nonzero nice reflectionless measure (sheet of N052). So by Theorem 2 the answer is YES for every non-integer s in (1,d-1) if d <= 11, and for every d if s < 3 or s >= d-3; by Theorem 2' also for d >= 12 and all non-integer s outside [s_0(d),d-s_0(d)].

**Not claimed:** integer s; the strong form ε = s/2; non-integer s in [s_0(d),d-s_0(d)] for d >= 12; S1 for positive ν and d >= 20 inside the intervals of 3.2.

Finished: 30 December 2026, 02:28 AM PT.
