Curated by Paata Ivanisvili

# N131, folding the line modulo L: blind reconstruction, level 1

STATUS: FINAL, 12:33 to 12:41 AM PT, 31 December 2026. No level 2 request. Read: `blind_inputs/N131_folding_level1.md` (md5 0f17022308c30b1007a4b64a47d7ff07) only. From earlier work I knew the case "T an interval" (A(S,T) = |T| max u_S); it is used only in 5.2, not in the proofs.

## 0. Verdicts
| Claim | Verdict | Level |
|---|---|---|
| Statement 1 | **PROVED** (Section 4); the constant is sharp (5.2) | 1 |
| Statement 2 | **PROVED** (Sections 2 and 3), both inequalities | 1 |
| Statement 3 | **PROVED** (Section 1) | 1 |
| Corollary (the general statement) | **PROVED** (Section 4) | 1 |
| Numerical examples | **NOT RIGHT AS PRINTED** (rounded down). The hypothesis (2L/π)G(b/L) ≤ \|S\| holds for three intervals iff the gap is ≥ 0.012258…a and for two iff it is ≥ 0.073050…a. At .012a and .073a the left side is 3.0128a > 3a, 2.0004a > 2a. Correct: "≥ .0123a", "≥ .0731a" (Section 5) | 1 |
| Contradiction with a lower bound? | **None found**; equality in the limit for T an interval, S = many periods (5.2) | 1 |

Plan. Statement 3: explicit solution of the obstacle problem for an interval (harmonic measure of a slit domain). max H_T ≤ max H_J, |J| = |T|: discrete-time dynamic programming and Riesz' inequality. Statement 2: periodization gives trigonometric polynomials with frequencies in L(tT−ξ); the coefficients are values at integers of an entire function α of type πq that is small at the integers outside of L(tT−ξ); compare log|α| with a smoothed H by the maximum principle: at a maximum point outside of T α needs a zero near almost every integer, which is too much.

## 1. Statement 3 (interval J)
Notation: Λ = (−d²/dx²)^{1/2}, 𝓛 = −Λ, 𝓛φ(x) = (1/π)pv∫(φ(t)−φ(x))(t−x)^{−2}dt; f_{T,q} = 1_T−(1−q); G(q) = log tan(π/4+πq/4). For bounded continuous φ on ℝ with compact support let P[φ] be its Poisson integral in both half-planes; ∂_yP[φ](x+i0) = 𝓛φ(x).
Let J = [−c,c], α = πq/2 ∈ (0,π/2), d = c/cos α, Ω = (−d,d).
**1.1. The candidate.** Let Θ be the harmonic measure of (−d,−c)∪(c,d) in ℂ∖[−d,d] (both sides of the slit). Θ is symmetric, 0 ≤ Θ ≤ 1, and Θ(∞) is the mass of c < |x| < d for the equilibrium measure dx/(π(d²−x²)^{1/2}), that is (2/π)arccos(c/d) = q. In the upper half-plane let h be the harmonic function with ∂_yh = Θ, ∂_xh = −Θ~ (Θ+iΘ^{conj} analytic, normalized to be q at ∞), h(d) = 0. On |x| > d ∂_xh = 0 by symmetry (Θ is symmetric, so its conjugate is constant there; it is 0 by the behaviour O(1/z) at ∞, on both sides); so h = 0 on ℝ∖Ω [on x < −d as well, because ∂_xh is odd]. With x = d cos s, 0 < s < π, one has on the slit
(1.1) ∂_xh(x) = −(1/π)log|sin(s+α)/sin(s−α)|,
which is ≤ 0 for 0 < x < d, since sin²(s+α)−sin²(s−α) = sin 2s·sin 2α ≥ 0. So V_J := h|_ℝ is even, continuous, decreasing on [0,d], 0 off Ω, hence ≥ 0. Moreover h−q|y| is bounded, so h = q|y|+P[V_J] and
(1.2) q+𝓛V_J = ∂_yh(x+i0) = Θ: = 0 on (−c,c), = 1 on Ω∖J, ∈ (0,1) off Ω.
So 𝓛V_J = −f_{J,q} on Ω (a.e.), and 𝓛V_J ≤ 1−q = −f_{J,q} off Ω; 𝓛V_J is bounded.
**1.2. Verification.** Let τ be a stopping time with Eτ < ∞. By Dynkin's formula E_xV_J(X_τ) = V_J(x)+E_x∫_0^τ𝓛V_J(X_s)ds ≤ V_J(x)−E_x∫_0^τf_{J,q}(X_s)ds, so E_x∫_0^τf_{J,q} ≤ V_J(x), with equality for the exit time from Ω. Hence H_J^q = V_J, max H_J^q = V_J(0), and H_J^q = 0 off Ω.
**1.3. The maximum.** The Green function of Ω for X is (1/π)arccosh(d/|y|) for the start 0, and E_0τ_Ω = d. So
V_J(0) = (2/π)∫_0^c arccosh(d/y)dy−(1−q)d = (2/π)[c·arccosh(d/c)+d·arcsin(c/d)]−(1−q)d = (2c/π)arccosh(1/cos α),
because arcsin(c/d) = π/2−α = (π/2)(1−q). And arccosh(1/cos α) = log((1+sin α)/cos α) = log tan(π/4+α/2) = G(q). ∎ **Statement 3: PROVED.**

## 2. max H_T^q ≤ (|T|/π)G(q) for every finite union T
P_s = e^{s𝓛} is the convolution with a symmetric decreasing kernel. Fix q, f_T = f_{T,q}. For h > 0 let r_T = ∫_0^hP_sf_Tds = ∫_0^hP_s1_Tds−(1−q)h, and
V_0 = 0, V_{n+1} = max(0,r_T+P_hV_n).
V_n(x) = V_n^{h,T}(x) is the supremum of E_x∫_0^τf_T(X_s)ds over the stopping times with values in {0,h,…,nh} (dynamic programming). V_n increases with n.
**2.1. Approximation.** H_T(x) = sup_{h,n}V_n^{h,T}(x). *Proof.* ≥ is clear. If Eτ < ∞, let τ_h = min(h⌈τ/h⌉,nh). As |f_T| ≤ 1, |E_x∫_0^τf_T−E_x∫_0^{τ_h}f_T| ≤ h+E(τ−nh)^+ → 0 (n → ∞, then h → 0). ∎
**2.2. Comparison.** Let J be the interval with the centre 0 and |J| = |T|; Z_n := V_n^{h,J}. For functions u, w on ℝ, bounded above, write u ≺ w, if w is symmetric decreasing and ∫_Au ≤ ∫_{A*}w for all measurable A with |A| < ∞ (A* = the centred interval with |A*| = |A|). *Claim: V_n^{h,T} ≺ Z_n for all n.* (V_n ≤ H_T ≤ H_{J_1} for an interval J_1 ⊃ T, so by 1.2 V_n is bounded with bounded support, and Riesz' inequality applies.) Induction; n = 0 is clear. Let V_n ≺ Z_n. All functions Z_n are symmetric decreasing, because r_J is (Riesz), P_h preserves this class, and so does max(0,·).
(i) *P_hV_n ≺ P_hZ_n:* ∫_AP_hV_n = ∫V_n·P_h1_A ≤ ∫V_n*·P_h1_{A*} (Riesz), and P_h1_{A*} is symmetric decreasing, a superposition of indicators of centred intervals B; ∫_BV_n* = sup_{|A′|=|B|}∫_{A′}V_n ≤ ∫_BZ_n. So ∫_AP_hV_n ≤ ∫Z_nP_h1_{A*} = ∫_{A*}P_hZ_n.
(ii) *r_T ≺ r_J:* ∫_A∫_0^hP_s1_Tds ≤ ∫_{A*}∫_0^hP_s1_Jds (Riesz), and the constants are the same: −(1−q)h|A|.
(iii) By (i), (ii) u := r_T+P_hV_n ≺ w := r_J+P_hZ_n. *Then max(0,u) ≺ max(0,w):* ∫_Amax(0,u) = ∫_{A∩{u>0}}u ≤ ∫_{(A∩{u>0})*}w ≤ ∫_{A*}max(0,w). ∎
**2.3. Conclusion.** V_n^{h,T} is continuous (n ≥ 1). For a point x and A = (x−ϱ,x+ϱ), ϱ → 0, ≺ gives V_n^{h,T}(x) ≤ Z_n(0) ≤ H_J(0). By 2.1 and Statement 3
(2.1) sup H_T^q ≤ H_J^q(0) = (|T|/π)G(q). ∎
**2.4. Two simple properties used below.** (a) H_T is bounded, lower semicontinuous (a supremum of continuous functions), and H_T ≤ H_{J_1} for T ⊂ J_1, J_1 an interval; so H_T = 0 outside of a bounded set (1.2). (b) For dyadic h: H_T ≥ r_T^{(h)}+P_hH_T, r_T^{(h)} = ∫_0^hP_sf_Tds. (V_{n+1} ≥ r_T+P_hV_n for steps h2^{−k}, 2^k times iterated, and n, k → ∞.) Divide by h, test with σ ∈ C_c^∞, σ ≥ 0, and let h → 0: 𝓛H_T ≤ −f_T as distributions.

## 3. Statement 2
**3.1. Reductions.** (i) Let E_* = I+LZ, S ⊂ E_*∪R. If F ∈ PW_{tT}, ∫_{ℝ∖S}|F|² = 1, then ∫_{S∩R}|F|² ≤ C|S|e^{2πt(c_R+ε)}, so ∫_{ℝ∖E_*}|F|² ≤ 1+C|S|e^{2πt(c_R+ε)} and ‖F‖² ≤ δ(E_*,tT)^{−1}(1+C|S|e^{2πt(c_R+ε)}). So A(S,T) ≤ c_R+A(E_*,T), where A(E_*,T) = limsup(1/2πt)log(1/δ(E_*,tT)) (here c_R ≥ 0 is used). It remains to show A(E_*,T) ≤ L·max H_T^q. Let I = [−b/2,b/2].
(ii) *Periodization.* Let F ∈ PW_{tT}, f = F^. For ξ ∈ [0,1/L) let Λ_ξ = {j ∈ ℤ: ξ+j/L ∈ tT}, a finite set, p_ξ(y) = Σ_{j∈Λ_ξ}f(ξ+j/L)e^{2πijy/L}. Then F(y+nL) = ∫_0^{1/L}e^{2πiξy}p_ξ(y)e^{2πinLξ}dξ, so by Parseval Σ_n|F(y+nL)|² = L^{−1}∫_0^{1/L}|p_ξ(y)|²dξ. Integration over y gives δ(E_*,tT) ≥ inf_ξδ_ξ, where δ_ξ is the minimum of ∫_{[−L/2,L/2]∖I}|p|² over the L-periodic p with frequencies in Λ_ξ and ∫_{−L/2}^{L/2}|p|² = 1. (δ_ξ > 0, because p is analytic; put δ_ξ = 1 if Λ_ξ = ∅.)
**3.2. The entire function.** Fix t, ξ, λ := tL, and let p be a minimizer, p = Σc_je^{2πijy/L}, δ_1 = δ_ξ, N = #Λ_ξ ≤ λ|T|+#T. Let
α(z) = L^{1/2}δ_1^{−1/2}·L^{−1}∫_Ip(y)e^{−2πizy/L}dy.
α is entire, |α(z)| ≤ C_αe^{πq|Im z|}, α(x) → 0 for x → ±∞. For j ∈ ℤ the j-th Fourier coefficient of p·1_{[−L/2,L/2]∖I} has a modulus ≤ L^{−1/2}δ_1^{1/2}. So |α(j)| ≤ 1 for j ∈ ℤ∖Λ_ξ, and |c_j−L^{−1/2}δ_1^{1/2}α(j)| ≤ L^{−1/2}δ_1^{1/2} for j ∈ Λ_ξ. As Σ|c_j|² = 1/L, some j ∈ Λ_ξ has |c_j| ≥ (LN)^{−1/2}; hence
(3.1) max_{j∈Λ_ξ}|α(j)| ≥ (Nδ_1)^{−1/2}−1.
Put w(z) = (z+Lξ)/λ. For an integer j: j ∈ Λ_ξ iff w(j) ∈ T.
**3.3. The comparison function.** Let ε, s ∈ (0,1) be small, q+ε < 1, T_s = T+[−s,s], and let V be the convolution of H_{T_s}^{q+ε} with a smooth probability density on [−s/2,s/2]. V is smooth, ≥ 0, has compact support, sup V ≤ sup H_{T_s}^{q+ε}, and by 2.4(b)
(3.2) q+𝓛V ≤ q+(1−q−ε)−1_{T_{s/2}} = 1−ε−1_{T_{s/2}} on ℝ.
Let h(w) = q|Im w|+P[V](w): a Lipschitz function on ℂ (constant C_V), harmonic off ℝ, Δh = 2(q+𝓛V)dx on ℝ. Let
W(z) = log|α(z)|−πλh(w(z)), K = sup_ℂW.
W is bounded above, since πλh(w(z)) ≥ πq|Im z|; it is subharmonic off ℝ, so K = sup_ℝW (Phragmén–Lindelöf in the half-planes). On ℝ W → −∞ at ±∞ and W is upper semicontinuous; so K = W(x_0) for some x_0 ∈ ℝ (α is not identically 0).
**Proposition 3.1.** For every ε′ > 0 there is t_0 = t_0(ε′,ε,s,V,L) with K ≤ ε′λ for all t ≥ t_0 and all ξ.
*Proof.* Let n(ϱ) be the number of zeros of α in B(x_0,ϱ). W ≤ K = W(x_0), so all circle means of W around x_0 are ≤ W(x_0). Jensen's formula for log|α| and for h (Δh = 2(q+𝓛V)dx) gives for all r > 0
(3.3) ∫_0^r[n(ϱ)−s(ϱ)]dϱ/ϱ ≤ 0, s(ϱ) = ∫_{|x−x_0|<ϱ}(q+𝓛V)(w(x))dx ≤ ∫_{|x−x_0|<ϱ}(1−ε−1_{T_{s/2}}(w(x)))dx.
*w(x_0) ∉ T_{s/4}.* Otherwise s(ϱ) ≤ −2εϱ for ϱ ≤ sλ/4, and (3.3) is violated.
Suppose K > ε′λ. Let r = ε_1λ with ε_1 ≤ s/8; ε_1 is chosen below, depending on ε′, ε, s, C_V only. For |x−x_0| ≤ r w(x) ∉ T; so |α(j)| ≤ 1 for all integers j with |j−x_0| ≤ r, and s(ϱ) ≤ 2(1−ε)ϱ for ϱ ≤ r.
*A positive superharmonic function.* A_0 := log|α(x_0)| = K+πλV(w(x_0)) ≥ K. In B(x_0,r) log|α| ≤ K+πλh∘w ≤ A_0+κλ, κ := πC_Vε_1. So v := A_0+κλ−log|α| ≥ 0 in B(x_0,r), v(x_0) = κλ, and v(j) ≥ A_0 ≥ ε′λ for the integers j ∈ B(x_0,r).
Let B′ = B(x_0,r/2). As v(x_0) ≥ Σ_ζlog(r/|ζ−x_0|) over the zeros in B(x_0,r), there are n_1 ≤ κλ/log 2 zeros in B′. In B′ v = u_1+Σ_{ζ∈B′}g(·,ζ), u_1 ≥ 0 harmonic, u_1(x_0) ≤ κλ, g the Green function of B′, g(z,ζ) ≤ log(r/|z−ζ|). By Harnack's inequality u_1 ≤ 3κλ in B(x_0,r/4). Let κ ≤ ε′/6. Then
Σ_{ζ∈B′}log(r/|j−ζ|) ≥ ½ε′λ for every integer j ∈ B(x_0,r/4).
*Zeros near integers.* Let 𝒥 be the set of these j that have no zero in B(j,¼). Summation over 𝒥: ½ε′λ#𝒥 ≤ Σ_ζΣ_{|j−x_0|<r/4}log(r/max(|j−ζ|,¼)) ≤ n_1·C_1r (r ≥ 2, C_1 absolute). So #𝒥 ≤ η_1r with η_1 := 2C_1κ/(ε′log 2). The discs B(j,¼) are disjoint; so
(3.4) n(ϱ) ≥ 2ϱ−2−η_1r for ¼ ≤ ϱ ≤ r/4.
*Contradiction.* Insert (3.4) and s(ϱ) ≤ 2(1−ε)ϱ into (3.3) with r/4 in the place of r; use n ≥ 0 for ϱ < ϱ_1 := η_1r+2:
0 ≥ ∫_{ϱ_1}^{r/4}[2ε−(2+η_1r)/ϱ]dϱ−2ϱ_1 ≥ ½εr−2εϱ_1−ϱ_1log(r/(4ϱ_1))−2ϱ_1.
Choose ε_1 so small that η_1 satisfies 8η_1(1+log(1/η_1)) ≤ ε/8 (and κ ≤ ε′/6); then for r ≥ 2/η_1 ϱ_1 ≤ 2η_1r and the right side is ≥ ½εr−4ϱ_1−ϱ_1log(r/ϱ_1) > 0, a contradiction. r = ε_1λ ≥ 2/η_1 holds for t ≥ t_0; all choices are uniform in ξ. ∎
**3.4. End of the proof.** By Proposition 3.1 log|α(j)| ≤ K+πλV(w(j)) ≤ λ(ε′+π·sup V) for all j. With (3.1): (Nδ_ξ)^{−1/2} ≤ 1+e^{λ(ε′+π sup V)}, so
(1/(2πt))log(1/δ_ξ) ≤ L(sup V+ε′/π)+(1/(2πt))log(4N), uniformly in ξ, t ≥ t_0.
As N ≤ tL|T|+#T, 3.1(ii) gives A(E_*,T) ≤ L(sup H_{T_s}^{q+ε}+ε′/π) for all small ε′, ε, s > 0.
*Continuity: sup H_{T_s}^{q+ε} → sup H_T^q for ε, s → 0.* Let q+ε ≤ q_1 < 1, T_1 ⊂ J_1 (an interval). H := H_{T_s}^{q+ε} ≤ H_{J_1}^{q_1} is 0 outside of a bounded interval Ω_1; let τ_1 be the exit time from Ω_1. For a stopping time τ the strong Markov property gives E_x∫_0^τf_{T_s,q+ε} ≤ E_x∫_0^{τ∧τ_1}f_{T_s,q+ε}+E_xH(X_{τ_1}), and the last term is 0. As f_{T_s,q+ε} = f_{T,q}+ε+1_{T_s∖T}, H(x) ≤ H_T^q(x)+εE_xτ_1+∫_{T_s∖T}G_{Ω_1}(x,y)dy. The Green function has a logarithmic singularity, so the last two terms tend to 0 uniformly in x. ∎
Together with 3.1(i): A(S,T) ≤ c_R+L·max_xH_T^q(x); the second inequality is (2.1). (The supremum is attained: H_{T_s}^{q+ε}(x−u) = H_{T_s+u}^{q+ε}(x) lies between H_T^q(x) and H_{T_{2s}}^{q+ε}(x) for |u| ≤ s/2, so H_T^q ≤ V ≤ H_{T_{2s}}^{q+ε}, and H_T^q is a uniform limit of the smooth functions V; it is continuous with bounded support.) **Statement 2: PROVED.**

## 4. Statement 1 and the corollary
**Statement 1** is Statement 2 with R = ∅, c_R = 0, and (2.1): A(S,T) ≤ L(|T|/π)G(b/L). **PROVED.** Nazarov's inequality is not needed.
**Corollary.** If (2L/π)G(b/L) ≤ |S|, then A(S,T) ≤ |T|(L/π)G(b/L) ≤ ½|S||T|. **PROVED.**

## 5. The two questions
**5.1. The numerical examples.** n equal intervals of length a with equal gaps γa: b = a, L = (1+γ)a, |S| = na; the hypothesis of the corollary is (2(1+γ)/π)G(1/(1+γ)) ≤ n. The left side is (2/π)G(q)/q with q = 1/(1+γ); G is convex and G(0) = 0, so G(q)/q increases in q and the left side decreases in γ. It is equal to n for γ = 0.0122582 (n = 3) and γ = 0.0730498 (n = 2). So ".012a" and ".073a" are rounded in the wrong direction; the corollary gives the examples with ".0123a" and ".0731a". (This does not say that A(S,T) ≤ ½|S||T| is false for the slightly smaller gaps.)
**5.2. Lower bounds.** I found no contradiction; Statement 1 is even sharp.
– *T an interval.* It is known that then A(S,T) = |T|·max u_S, u_S(x) = E_xτ_S the mean exit time from S. The function (L/π)arccosh(cos(πx/L)/cos(πb/(2L))) on I, continued with the period L, is u_{E_*} for E_* = I+LZ (it is the real part of (L/π)log(ω+(ω²−1)^{1/2}), ω = cos(πz/L)/cos(πb/(2L)), which is harmonic off ℝ∖E_*, 0 on ℝ∖E_* and |Im z|+O(1)). Its maximum is (L/π)arccosh(1/cos(πb/(2L))) = (L/π)G(b/L). For S_M = ∪_{|n|≤M}(I+nL) max u_{S_M} increases to this value for M → ∞. So A(S_M,T)/|T| → (L/π)G(b/L): the constant cannot be improved, and the bound is never violated.
– *T = S = I (one interval).* A = ½b². As G(0) = 0 and G′(q) = (π/2)/cos(πq/2) ≥ π/2, G(q) ≥ πq/2, so b(L/π)G(b/L) ≥ ½b², with equality in the limit L → ∞; for L → b the right side tends to ∞.
– *T = S_M, S = S_M, L close to b.* The lower bounds that come from intervals J ⊂ T, A(S,T) ≥ |J|·max u_S, are at most b(L/π)G(b/L), a factor #T below the bound of Statement 1. If b, L → ∞ with fixed b/L, both sides scale in the same way (A(aS,T) = aA(S,T)).
**5.3. Numerical attempt to refute (not a part of the proof).** Periodic form: log(1/δ) for N frequencies and an arc of proportion q, slope between N = 30 and N = 60, divided by 2G(q). One block: 0.988, 0.995, 0.998, 0.998 for q = 0.3, 0.6, 0.9, 0.97; the largest value for 14 random unions of 2 to 4 blocks (scaled): 0.928, 0.963, 0.984, 0.996. The formulas of Section 1 were checked for q = 0.2, 0.5, 0.9 (V_J(0) to six digits; q+𝓛V_J = 0, 1 on J, Ω∖J).

End: 12:41 AM PT, 31 December 2026.
