Curated by Paata Ivanisvili

# Blind reconstruction, claim A (chemotaxis, delay: the log γ in t₁ can be removed)

**Verdict: PROVED, level 1 (no hints, no list of lemmas).**

31 December 2026, 05:49 to 06:01 PT. Opened: `blind_statements_A.md` (md5 b0433e471437aa4da7dcc752a6c433f6) only. Not opened: every other file of this folder, `EX/panels/strict_old2_N179.md`, `strict_old_*.md`, and not the paper arXiv:2004.06441; only what the statement quotes from it is used: its Theorem 6.2 = (1) with log γ, and its Theorem 3.1.

## 0. Notation, literature, reduction

*Notation.* κ = γ/8, r₀ = 1/√2, V = H(0) − H ≥ 0, ν = e^{−V}dx = e^{−H(0)}μ. So V = 0 for r ≤ r₀; V = (γ/4)v(r), v(r) = r² − log r − ½(1+log 2), for r₀ ≤ r ≤ 1; V = H(0) + (γ/4)log r for r ≥ 1; V(1) = H(0) = (γ/4)·0.1534…. V ∈ C^{1,1}, V′ = (γ/4)(2r−1/r) on [r₀,1], V′ = γ/(4r) for r ≥ 1; ΔV = γ on r₀ < r < 1 and ΔV = 0 elsewhere. X is the diffusion dX = −∇V(X)dt + √2 dB, generator L = Δ − ∇V·∇, P_t its semigroup; f(·,t) = P_t f₀. k_t(x,y) is the kernel with respect to ν: symmetric, k_{2t}(x,x) = ∫k_t(x,z)²dν(z) does not increase in t, k_t(x,y) ≤ (k_t(x,x)k_t(y,y))^{1/2}. A = e^{−H(0)}‖f₀‖²_{L¹(μ)}, M = ‖f₀‖_{L¹(μ)}, F = ‖f₀‖_∞. B_R is the disc |x| < R, τ_R the first entry into the closed disc B_R. Constants C, C₁, C₂, K₁, … are absolute; "γ large" means γ ≥ an absolute constant. ν(R²) ≤ 4, so μ(R²) ≤ 4e^{H(0)}. ρ = 4/5, R₁ = γ^{7/16}, θ = 3/4.

*Used from the literature.* (L1) the known theorem (1) with t₁ replaced by t₁° = C₀(1+log σ⁻¹+log γ), constant c₀. (L2) The bound ‖ρ(t)‖_∞ ≤ C₁max(t⁻¹,γ)‖ρ(0)‖₁. In terms of the kernel: **k_t(z,x) ≤ C₁max(t⁻¹,γ)e^{V(x)} for all z, x.** (L3) Wang's dimension-free Harnack inequality for convex potentials (short proof in Step 1). (L4) The Poincaré inequality of Payne and Weinberger for log-concave weights on a convex set of diameter D, constant D²/π² (Bobkov 1999; Ferone, Nitsch, Trombetti 2012; only "absolute constant" is needed).

*Reduction.* (R1) If σ < 1/γ, then log γ ≤ log σ⁻¹, so t₁° ≤ 2C₀(1+log σ⁻¹), and the claim is (L1). (R2) Let σ ≥ 1/γ and let t₁ ≥ 0 be any number. If t − t₁ > γ^{1/8}, then for large γ t₁° ≤ C₀(1+2log γ) ≤ ½γ^{1/8}, so t − t₁° ≥ ½(t−t₁), and (L1) gives (1) with t₁ and c = c₀/2. **So it is enough to prove (1) for 1/γ ≤ σ < 1 and 0 < t − t₁ ≤ γ^{1/8}, with t₁ = C(1+log σ⁻¹).** (If (1) holds with some t₁, it holds with every larger t₁.)

*Plan.* Step 1: the kernel is ≤ K₁ on B_ρ for t ≥ ½. Step 2: exit and entry times. Step 3: at a time s ≥ 3 we have |f(x,s)| ≤ a_* + F e(x,s), a_* = K₂e^{−H(0)}M, where e is small in L²(μ). Step 4: the variance of P_T a decays like e^{−cT} for bounded a. Step 5: conclusion.

## 1. The kernel is bounded on B_ρ after time ½

**1.1 A convex potential.** Let Ṽ = V for r ≤ 1 and Ṽ = V(1) + (γ/4)(r−1) for r > 1. As a function of r it is C^{1,1}, nondecreasing and convex (v″ = 2+r^{−2} > 0 on [r₀,1], v′(r₀) = 0, and the slope at 1 is γ/4 from both sides). So Ṽ is convex on R². Let P̃_t, ν̃ = e^{−Ṽ}dx, k̃_t belong to it. *Harnack (Wang 1997):* for bounded f ≥ 0
 (P̃_t f(x))² ≤ P̃_t(f²)(y)·exp(|x−y|²/(2t)) for all x, y.
Proof. Two solutions with the same Brownian motion do not move apart, because ∇Ṽ is monotone; so |∇P̃_s h| ≤ P̃_s|∇h|. For smooth f put g_s = P̃_{t−s}f, x_s = x+(s/t)(y−x), ψ(s) = P̃_s(g_s²)(x_s), d = |x−y|. As L̃(g²)−2gL̃g = 2|∇g|², we get ψ′(s) ≥ P̃_s(2|∇g_s|² − 2(d/t)g_s|∇g_s|)(x_s) ≥ −(d²/(2t²))ψ(s). Integrate from 0 to t; general f by approximation. ∎
Let |x| ≤ 1. Integrate the inequality over y ∈ B_{r₀} with respect to ν̃ (there Ṽ = 0, the area is π/2, and |x−y|² < 3): (π/2)e^{−3/(2t)}(P̃_t f(x))² ≤ ∫P̃_t(f²)dν̃ = ∫f²dν̃. By duality ∫k̃_t(x,z)²dν̃(z) = k̃_{2t}(x,x) ≤ (2/π)e^{3/(2t)}. Hence
 (1.1) k̃_t(x,x′) ≤ (2/π)e^{3/t} for |x|, |x′| ≤ 1, t > 0. **No γ occurs here.**

**1.2 A Lyapunov function.** W = e^{θV} ≥ 1, θ = 3/4: LW = θW(ΔV − (1−θ)|∇V|²). *Claim:* LW ≤ C₂γ on R², C₂ = e⁴. Only r₀ < r < 1 matters (for r < r₀ LW = 0, for r > 1 LW < 0). There v″ ≥ 3, so v′ ≥ 3(r−r₀) and v ≤ (r−r₀)v′ ≤ v′²/3. If LW > 0, then ¼V′² < γ, so V = (γ/4)v ≤ (γ/12)v′² = (4/(3γ))V′² < 16/3, W < e⁴ and LW ≤ θγW ≤ e⁴γ. ∎ So E_x W(X_{t∧ζ}) ≤ W(x)+C₂γt for every stopping time ζ (localize, then Fatou). With σ₁ = the exit time from B₁ this gives
 (1.2) P_x(σ₁ ≤ t) ≤ (e^{θV(x)}+C₂γt)e^{−θV(1)} (|x| < 1),  (1.3) P_x(|X_t| ≥ R) ≤ (e^{θV(x)}+C₂γt)e^{−θV(R)} (all x, R).

**1.3 Lemma 1.** *There is an absolute K₁ with k_t(x,x′) ≤ K₁ for |x|, |x′| ≤ ρ and t ≥ ½ (γ large).*
Proof. By Cauchy–Schwarz and monotonicity in t it is enough to take t = ½. Let k⁰ be the kernel (with respect to ν) of X killed at σ₁. In B₁ both potentials agree, so k⁰_t ≤ k̃_t on B₁×B₁. Let δ = sup_{|x|≤ρ}P_x(σ₁ ≤ ¼). Then k_{1/2}(x,x′) = E_x[k_{1/4}(X_{1/4},x′)] is the sum of the parts with σ₁ ≤ ¼ and with σ₁ > ¼. By (L2) the first one is ≤ δC₁γe^{V(ρ)}. The second one is
 ∫_{B₁}k⁰_{1/4}(x,z)k_{1/4}(x′,z)dν(z) = E_{x′}[k⁰_{1/4}(x,X_{1/4}); |X_{1/4}| < 1] ≤ k⁰_{1/2}(x,x′) + δ sup_{z∈B₁}k⁰_{1/4}(x,z) ≤ (2/π)(e⁶+e¹²),
where the paths from x′ were again split into σ₁ > ¼ and σ₁ ≤ ¼, and (1.1) was used. Finally by (1.2) δγe^{V(ρ)} ≤ γ(1+C₂γ)e^{(1+θ)V(ρ)−θV(1)} = γ(1+C₂γ)e^{−0.0215γ} → 0, since (1+θ)v(4/5)−θv(1) = −0.0860…. ∎

## 2. Entry times

**2.1 Lemma 2.** *For large γ:* (a) ε₁ := sup_{|y|≤R₁}P_y(τ_ρ > ½) ≤ 2γ^{−3γ/512}; (b) ε₃ := sup_{|y|≤1}P_y(τ_ρ > 1) ≤ 2γ^{−45γ/512}; (c) P_y(|X_t| ≥ R₁) ≤ ε₂(t) := (1+C₂γt)γ^{−21γ/256} for |y| ≤ ρ.
Proof. On ρ < r < 1 we have V′ ≥ (γ/4)(8/5−5/4) = 0.0875γ, so LW ≤ θW(γ−0.0019γ²) ≤ −0.001γ²W for large γ. For r > 1 LW = −(3/256)(γ²/r²)W. Let R₂ = γ^{15/32} and λ = 0.001γ²/R₂² = 0.001γ^{17/16}. Then LW ≤ −λW for ρ < r < R₂. Let η be the first time with |X| ≤ ρ or |X| ≥ R₂. Up to η e^{λt}W(X_t) is a supermartingale; so P_y(η > t) ≤ e^{−λt}W(y), P_y(|X_η| ≥ R₂) ≤ W(y)/W(R₂), and
 P_y(τ_ρ > t) ≤ e^{−λt}W(y) + W(y)/W(R₂).
For r ≥ 1 W = e^{θH(0)}r^{3γ/16}. (a) W(y) ≤ e^{θH(0)}γ^{(7/16)(3/16)γ} and W(y)/W(R₂) ≤ (R₁/R₂)^{3γ/16} = γ^{−3γ/512}; as γ^{17/16} is much larger than γ log γ, the first term is smaller than the second for large γ. (b) W(y) ≤ e^{θH(0)}, W(y)/W(R₂) ≤ R₂^{−3γ/16} = γ^{−45γ/512}, and again the first term is smaller. (c) (1.3) with V(ρ) < H(0) and e^{−θV(R₁)} ≤ R₁^{−3γ/16} = γ^{−21γ/256}. ∎

**2.2 Lemma 3 (far points).** *Let G have the Gamma distribution with density s^{κ−1}e^{−s}/Γ(κ), and Q(r,t) = P(G < r²/(4t)). Then P_x(τ₁ > t) ≤ Q(|x|,t) for |x| > 1, and for all t > 0*
 (2.1) ∫_{|x|>1}Q(|x|,t)²dμ ≤ (16π/(γ−8))·(γt/(2e))^{−(γ−8)/8}.
Proof. For r > 1 L acts on radial functions as ∂_r²+((1−2κ)/r)∂_r. With s = r²/(4t) and φ′(s) = s^{κ−1}e^{−s}/Γ(κ) one has sφ″+(1−κ)φ′ = −sφ′, and this is ∂_tQ = ∂_r²Q+((1−2κ)/r)∂_rQ for Q = φ(r²/4t). So Q(|X_u|,t−u) is a bounded martingale up to τ₁∧t; Q ≥ 0, and Q → 1 for u → t on {τ₁ > t}. Hence Q(|x|,t) ≥ P_x(τ₁ > t). Next Q ≤ min(1, z^κ/Γ(κ+1)), z = r²/(4t), and dμ = r^{−2κ}dx for r > 1. Let s₀ = 4tΓ(κ+1)^{1/κ}. With s = r² the integral is at most
 π∫₀^{s₀}(s/4t)^{2κ}Γ(κ+1)^{−2}s^{−κ}ds + π∫_{s₀}^∞s^{−κ}ds = πs₀^{1−κ}(1/(κ+1)+1/(κ−1)) ≤ 2πs₀^{1−κ}/(κ−1).
Γ(κ+1) ≥ (κ/e)^κ gives s₀ ≥ 4tκ/e = γt/(2e), and κ−1 = (γ−8)/8. ∎

## 3. The solution at a time s ≥ 3

Put K₂ = K₁+1, a_* = K₂e^{−H(0)}M and e(x,s) = ε₂(s) + ε₃ + Q(|x|,s−2)1_{|x|>1}.

**Lemma 4.** *For large γ, s ≥ 3 and all x: |f(x,s)| ≤ a_* + F·e(x,s).*
Proof. |f| ≤ u := P_t|f₀|. Let h = |f₀|1_{|y|<R₁}, g = |f₀|−h.
(i) *Let |x| ≤ ρ, |y| ≤ R₁, t ≥ 1. Then k_t(y,x) ≤ K₂.* Indeed k_t(y,x) = E_y[k_{t−1/2}(X_{1/2},x)]. On {τ_ρ ≤ ½} the strong Markov property gives E_y[1_{τ_ρ≤1/2}k_{t−τ_ρ}(X_{τ_ρ},x)] ≤ K₁ by Lemma 1, because t−τ_ρ ≥ ½. On {τ_ρ > ½} (L2) gives at most ε₁C₁γe^{V(ρ)} ≤ 2C₁γ^{1−3γ/512}e^{0.0042γ} ≤ 1 for large γ. So P_t h(x) = ∫k_t(x,y)h(y)dν(y) ≤ K₂∫|f₀|dν = a_*.
(ii) For |x| ≤ ρ: P_t g(x) ≤ F·P_x(|X_t| ≥ R₁) ≤ Fε₂(t). So u(x,t) ≤ a_*+Fε₂(t) for |x| ≤ ρ, t ≥ 1.
(iii) Let |x| > ρ. The strong Markov property at τ_ρ gives
 u(x,s) = E_x[u(X_{τ_ρ},s−τ_ρ); τ_ρ ≤ s−1] + E_x[|f₀(X_s)|; τ_ρ > s−1] ≤ a_* + Fε₂(s) + F·P_x(τ_ρ > s−1),
since ε₂ increases. If |x| ≤ 1, the last probability is ≤ ε₃. If |x| > 1 and τ_ρ > s−1, then τ₁ > s−2, or after τ₁ more than one unit of time is needed to reach B_ρ; so it is ≤ Q(|x|,s−2)+ε₃. ∎
By (2.1) and μ(R²) ≤ 4e^{H(0)}
 (3.1) ∫e(x,s)²dμ ≤ 8e^{H(0)}(ε₂(s)+ε₃)² + (32π/(γ−8))·(γ(s−2)/(2e))^{−(γ−8)/8}.

## 4. Decay of the variance for bounded data

Var(g) = ∫(g−ḡ)²dμ, ḡ the mean with respect to μ.

**Lemma 5.** *There is an absolute C_P such that for γ large, |a| ≤ 1, T ≥ 0: Var(P_T a) ≤ 4e^{H(0)}e^{−2T/C_P} + 4πγ^{1−κ}/(κ−1).*
Proof. Let W₁ = e^{V/2}; −LW₁/W₁ = ¼|∇V|²−½ΔV. For Lipschitz φ with compact support ∫(−LW₁/W₁)φ²dμ = ∫(2φ∇φ·∇W₁/W₁ − φ²|∇W₁|²/W₁²)dμ ≤ ∫|∇φ|²dμ, and by cut-off functions (μ is finite, ∇V is bounded) the same is true for bounded g with ∫|∇g|²dμ < ∞. Hence
 ¼∫|∇V|²g²dμ ≤ ∫|∇g|²dμ + ½γ∫_{B₁}g²dμ.
For 1 < r < γ^{1/2} we have |∇V|² = γ²/(16r²) ≥ γ/16. So ∫_{1<r<√γ}g²dμ ≤ (64/γ)∫|∇g|²dμ + 32∫_{B₁}g²dμ. Apply this to g−m, m the mean of g over B₁. On the convex set B₁ the density e^H is log-concave; so by (L4) ∫_{B₁}(g−m)²dμ ≤ (4/π²)∫_{B₁}|∇g|²dμ, and ∫_{r<√γ}(g−m)²dμ ≤ C_P∫|∇g|²dμ with C_P = 33·4/π²+8. If |g| ≤ 1, then Var(g) ≤ ∫(g−m)²dμ ≤ C_P∫|∇g|²dμ + 4μ(|x| > √γ), and μ(|x| > √γ) = πγ^{1−κ}/(κ−1). For g = P_T a, D(T) = Var(P_T a), D′ = −2∫|∇P_T a|²dμ ≤ −(2/C_P)(D−4πγ^{1−κ}/(κ−1)); D(0) ≤ μ(R²) ≤ 4e^{H(0)}. ∎

## 5. End of the proof

Let 1/γ ≤ σ < 1, T = ½C_P log(32K₂²/σ), **t₁ = T+3** (≤ C(1+log σ⁻¹)), 0 < t−t₁ ≤ γ^{1/8}, s = t−T > 3. Cut f(·,s) at the height a_*: a = max(−a_*, min(f(·,s), a_*)), b = f(·,s)−a. By Lemma 4 |b| ≤ F·e(·,s). As f̄ does not change and P_T is a contraction in L²(μ),
 Z(t) = Var(P_T f(·,s)) ≤ 2Var(P_T a) + 2∫b²dμ.
*First term.* By Lemma 5 and a_*² = K₂²e^{−2H(0)}M² = K₂²e^{−H(0)}A it is at most 8K₂²e^{−2T/C_P}A + 8πK₂²e^{−H(0)}γ^{1−κ}A/(κ−1). The first summand is σA/4 by the choice of T, the second one is ≤ A/(4γ) ≤ σA/4 for large γ. Together ≤ ½σA.
*Second term.* Let N = (γ(t−t₁)/(2e))^{−(γ−8)/8}. Since s−2 = t−t₁+1 > t−t₁, (3.1) gives
 2∫b²dμ ≤ F²[16e^{H(0)}(ε₂(s)+ε₃)² + (64π/(γ−8))N],
and 64π/(γ−8) ≤ ¼ for large γ. From t−t₁ ≤ γ^{1/8} we get N ≥ (γ^{9/8})^{−γ/8} = γ^{−18γ/128}. On the other hand s ≤ γ^{1/8}+3 ≤ γ, so by Lemma 2 16e^{H(0)}(ε₂(s)+ε₃)² ≤ Cγ⁴e^{0.04γ}(γ^{−21γ/128}+γ^{−22.5γ/128}) ≤ ¼N for large γ. Together ≤ ½NF².
So Z(t) ≤ ½σA+½NF² ≤ max{σA, NF²}, which is (1) with c = 1/(2e). With (R1) and (R2) the claim holds for all σ ∈ (0,1) and all t > t₁, with t₁ = C(1+log σ⁻¹), C the maximum of 2C₀ and the constant of this section, and c = min(c₀/2, 1/(2e)). ∎

## 6. Why the counterexample to ‖ρ(t)‖_∞ ≤ C‖ρ(0)‖₁ does no harm

Mass that starts at |x|² ≈ γt/2 arrives at time t in a thin beam, so ρ(·,t) can be of the size √γ·‖ρ(0)‖₁. Here such data are not estimated by their L¹ norm but by F: only data in |y| < γ^{7/16} (they arrive before time ½, up to a tiny probability) enter a_*, and data outside enter only through F·P(|X_t| ≥ R₁) and F·P(τ₁ > s−2). These are small because the L¹ norm of far data is of the size F·R^{−γ/4}, and in Z it occurs squared.

*Remark.* "Large γ" is very large here (γ^{1/16} has to beat a multiple of log γ); no attempt was made to improve this.

## 7. Second reading and tests

*What a checker should look at first.* (1) Step 1.1: V is convex exactly on r ≤ 1 (outside it is γ/4·log r), therefore the modified Ṽ; the constant in (1.1) contains no γ because the flat disc has distance ≤ 1+r₀ from every point of B₁. (2) Lemma 1: two errors of the size e^{−θ(V(1)−V(ρ))} are multiplied by γe^{V(ρ)} from (L2); this needs (1+θ)V(ρ) < θV(1), true for ρ = 4/5, θ = 3/4. (3) Lemma 2: ε₂² and ε₃² have to beat (γ^{9/8})^{−γ/8} = γ^{−18γ/128}; the exponents are 21/128 and 22.5/128. (4) The known theorem (L1) is used only for σ < 1/γ and for t−t₁ > γ^{1/8}. (5) In Lemma 4 (iii) the time s−τ_ρ is ≥ 1, so (i) and (ii) apply at the point X_{τ_ρ}.
*Order of the constants.* K₁, C₂, C_P, C₁, C₀, c₀ are absolute; T depends on σ only; γ₀ is chosen last. Nothing depends on f₀ or t.
*Numerical tests (not part of the proof).* (2.1) for γ = 20 … 800 and t = 0.3, 1, 5: true. LW ≤ C₂γ on (r₀,1): the maximum of LW/γ is below 0.92 for γ = 50 … 20000; LW ≤ −0.001γ²W on (ρ,1) from γ = 5000 on (at 1000 the factor is −0.0007). The claim itself for radial data (indicator functions of r > R and of thin rings, R from 0.2 to 1.5√γ, γ = 100, 200, 400, t = 2.5 … 9), with C = 2, c = 0.18 and the best σ for each t: true in all cases, the smallest quotient bound/Z is e^{14}.
*Not used:* anything on the case γ close to 8; the claim is only for large γ.
