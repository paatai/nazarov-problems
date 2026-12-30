Curated by Paata Ivanisvili

# Blind reconstruction of Theorem H⁺ (N165, target sqg-gradient-growth-8)

Start: 2026-12-30 08:53 PST. Level: 1 (no level-2 request sent).
Read: only `briefs/OWN_VM_RULES.md`, `briefs/CHECK_BRIEF.md`, `blind_inputs/n165_Hplus_blind_statements.md` (md5 1e5ec604…813f), `blind_inputs/n165_8_blind_statements.md`, `blind_inputs/n165_8_level2.md`. Key lemma 2 of the last file is not used.

## 0. Verdict table

| Claim | Verdict | Level | Where |
|---|---|---|---|
| H⁺ | **PROVED** (from Lemma 7.1, Key lemma 1, Statements 7 and 8 as quoted; slightly better constants, see 9.4) | 1 | Sections 2–8; table of the quoted inputs in 9.1 |

## 1. Plan and its history (Sections 1–1c are working notes; the proof is in Sections 2–8)

### First version (saved 2026-12-30 09:21 PST)

**Mechanism.** The compression b/ρ (b = κ^ε) sits at the saddle O on the wall: Θ_in is odd-odd there, equal to ∓b up to a deficit d; if the deficit fills only a corner of size ρ, the self-induced strain at O is ≈ b/ρ. Statements 7 and 8 turn a bound "arriving deficit ≤ h₀R₀" into ρ ≤ h₀κ^{-o(1)}. So H⁺ needs: *the deficit that arrives at O along the line x = 0 has thickness ≤ κ^{1−O(ε)}*. This deficit is made at the saddle P = (0,0) of the big flow (inflow along the x-axis, strain λ_s ~ 1), where the smooth front b·S₁(x/x_p) is compressed.

**What is quoted.** Big flow and its stability for times 𝒦: Lemma 7.1, Key lemma 1 (u = V_e+∇^⊥Λ^{-1}(Θ_in+ρ_o) near the axes). Wall: Statement 7 (first cleaning of the wall layer, with a free parameter 𝓛 → 10 log(1/κ), so e^{−𝓛/3} is harmless), then Statement 8 with |I'| ≥ 200Λ₀ρ/b.

**What is missing (to be proved here).**
 (M1) *Layer at P*: ∫_{B(P,r₀)}(b−|Θ_in|) ≤ κ^{1−Cε} for t₁ ≤ t ≤ T_s. Production of deficit by κΛ is only κb𝒦 in total, so only the *initial* deficit matters; it has to be swept out in spite of the self-interaction (strain b/r at scale r). The x-moment (impulse) ∫xζ is not changed by the self-interaction; this alone gives thickness κ^{1/2}, with truncation κ^{2/3} (obstruction: one trapped dipole of size κ^{1/3}).
 To reach κ^{1−}: use that the datum near P does not depend on y (or is analytic in y). In units b/λ_s the y-dependence is slow (∂_y = O(b)); every loss of a y-derivative costs a factor b𝒦 = κ^{ε−o(1)}, and the strain damps ∂_y^j by e^{−jλt}. Two ways: (I) Cauchy–Kovalevskaya in a scale of spaces of functions analytic in y and in log x (b·T·𝒦 ≪ 1, so the radius hardly shrinks); (II) approximate solution up to b^J + exact weighted energy: for w = Θ−g with p = g_x: d/dt∫w²/p = −κ·½∬(p+p')(r−r')²K−λ∫w²/p, r = w/p, because ∫w∂_yΛ^{-1}w = 0.
 (M2) Transport of the layer from P to O (time 𝒦, mass balance; production κb𝒦).
 (M3) Checking the hypotheses of 7 and 8 at O with h₀ = κ^{1−Cε}; bookkeeping of ε by the scaling Θ(λz,λt), which keeps κ and multiplies gradients and rates by λ.


### 1a. Main idea for (M1), found 2026-12-30 10:17 PST (replaces ways (I), (II))

Let q ∈ (−b,b) be a level, x = γ(q,y,t) the level line of the front near P, x = γ_g(q,y,t) the level line of a **linear** reference solution g (same external velocity, self-velocity of the *perfect* front b·sgn x only). Use
 𝒜(t) = ½∫φ(y)∫(γ−γ_g)²dq dy,  φ(y) ≈ e^{−μ|y|}, μ = 𝓛²/r₁
(for non-monotone Θ: 𝒜 = ∫φ∫_{g}^{Θ}(x_g(q,y,t)−x)dq dz ≥ 0, x_g = inverse function of g in x). For fixed y the inner integral is ½W₂² of the measures Θ_xdx, g_xdx. Reasons why it closes *without any y-regularity of Θ*:
 1. strain: −λ𝒜; 2. diffusion κΛ: contraction (same jumps for both; joint convexity); 3. self-interaction of the deficit: ∫w∂_yΛ^{-1}w = 0 exactly (nonlinear: impulse and Casimirs are conserved), remainder only through ∂_yγ_g = O(γ_g) and φ', both cost a factor b𝓛^C; 4. any further velocity error of size κ𝒦 (no regularity needed) costs κ𝒦·‖w‖_{L¹} ≤ κ𝒦(b𝒜)^{1/2}.
 Expected result: 𝒜 ≤ bκ²𝒦, hence ∫(b−Θ_in) ≤ ∫(b−g)+(b𝒜)^{1/2}𝒦 ≤ κ𝒦 near P: thickness κ𝒦, better than needed.
 For g one needs g_x > 0 and |g_y| ≤ M|x|g_x: maximum principle for Mxg_x ± g_y (linear equation).

### 1b. Structure of the proof of (M1) (saved 2026-12-30 10:25 PST)

 * Work in a box of size r₃ = κ^{c₃}, c₃ ≪ ε, around P (so b/r₃ ≪ 1 and the external flow is a linear strain −λ(t)x, λ(t)y+α₀(t) up to relative errors κ^{c₃}𝒦). Datum near P: (2b/π)arctan(x/x_p) (Cauchy profile; exact solution of the linear front equation is (2b/π)arctan(x/h), h' = −λh+κ).
 * f = solution on ℝ² of the *linear* equation with the true velocity (extended by the linear strain outside the box); Θ_in−f = O(𝒦(bh+κ)) in the box (barrier).
 * g = linear reference with velocity V + v_ν(x)e₂ (v_ν = velocity of the perfect front, regularized at ν = κ^{1−c}); barriers with B = xh/(x²+h²): B_t−λxB_x+κ|D|B = (κ/h)B; give g_x ≈ (2b/π)h/(x²+h²) and |g_y| ≤ 𝒦|x|g_x.
 * Functional 𝒜 for (f,g) with weight φ(y) = e^{−μ(|y|−y₀)^+}; far deficits act by a strain ≤ 𝒦J(t), J = impulse ∫xζ ≤ 𝒦κ^{-Cc₃}(e^{−cλt}+κ) (first moment, self-interaction antisymmetric).
 * After t₁ = C𝓛/λ_s all early errors are forgotten (rate e^{−λt/2}): 𝒜 ≤ bκ^{2−Cc₃}, so ∫_{box}ζ ≤ κ^{1−Cc₃}.

### 1c. Corrections of 1b after a first complete pass (saved 2026-12-30 10:34 PST)

 * Datum near P: bS(x/x_p), S' = c_m(1+s²)^{−m}, m = m(ε) large, x_p = κ^{2γ}, r = κ^γ, γ ≪ ε (then the inflow at |x| ≥ r/8 has deficit ≤ κ^{1−Cγ} for all t; ‖∇η₀‖ ≤ 1).
 * Everything of range > ℓ = r/𝓛² is *common* to f and g: jumps of Λ longer than ℓ enter as one given source κG_*, the potential N_l*(ζ̃) (range > ℓ) is put into the smooth external flow. So no separate impulse estimate is needed and the weight e^{−μ(|y|−y₀)^+}, μ = 1/ℓ, really localizes.
 * Φ(z) = sup_ξ ∫_x^ξ(f(x,y)−g(x',y))dx' is a supremum of functionals that are linear in (f,g); so Φ[T_sf,T_sg] ≤ T_sΦ[f,g] for every convolution Markov semigroup: diffusion is a contraction, pointwise.
 * Φ ≥ c w²/p⁰, w = f−g (true only outside {x ≥ h̄, ξ < x/2}, see (6.3)); (∫|w|dx)² ≤ 8b∫Φdx (true always, see (6.2)).
 * Result of the pass: 𝒜' ≤ −(λ−o(1))𝒜 + κ^{−Cγ}(b^{3/2}h̄(t)+κb^{1/2})𝒜^{1/2}, h̄ = x_pe^{−∫λ}+κ/λ, so 𝒜 ≤ bκ^{2−Cγ} for t ≥ C𝓛 and ∫_{box}ζ ≤ κ^{1−Cγ}.
 To do: write this out; then P → O and the wall.

## 2. Set-up

**2.1 Parameters.** ε ∈ (0,1/40) is fixed; κ is small. 𝓛 = log(1/κ), b = κ^ε, δ = κ^{ε/3}, δ₁ = κ^{ε/4}; γ = ε/200, m = ⌈2/γ⌉+1; r = κ^γ, ℓ = r/𝓛², μ = 1/ℓ, x_p = κ^{4γ}, q₂ = κ^{3γ}, q₃ = κ^{5γ/2}, q₁ = κ^{2γ}/𝓛². C, c > 0 depend only on ε and on the fixed functions F, χ₀, χ₁, S₁ and cut-offs; numbers of type 𝒦 as in the level-2 file (𝒦 ≤ κ^{−s} for every s > 0). Order of the choices: ε, γ, m; then C, c; then L, K₂, T₂, Y_w, T_* and the finitely many 𝒦's; last κ₀(ε). For functions on ℝ²: N(z) = 1/(2π|z|), Λ^{-1}h = N*h, z̃ = (−x,y). (On ℝ² a function odd in x is described by its values on x > 0; Λ^{odd} = Λ acting on the odd extension.)
S(s) = ∫₀^s(1+τ²)^{−m}dτ/∫₀^∞(1+τ²)^{−m}dτ: odd, increasing, 0 ≤ 1−S(s) ≤ C s^{1−2m} (s ≥ 1). S₁ = the smooth odd non-decreasing function with S₁ = 1 on [1,∞).

**2.2 Two elementary facts.**
(E1) *Let h_t+w·∇h+κΛh = 0, h smooth, |h| ≤ A, let |∇h(·,t)| attain its maximum N at z\*, e = ∇h/|∇h|(z\*). Then e·Λ∇h(z\*) ≥ N²/(10A) and D⁺N ≤ N·max(−e·∂_ew)−κN²/(10A) (max over the maximum points).* Proof. N−∂_eh ≥ 0 everywhere, so for every R: 2π e·Λ∇h(z\*) ≥ ∫_{|z'−z\*|>R}(N−∂_eh)|z'−z\*|^{−3}dz' ≥ 2πN/R−5πA/R² (one integration by parts); take R = 5A/N. The equation for ∂_eh at z\* has the terms −N e·∂_ew, −κe·Λ∇h; the transport term vanishes. ∎
Hence ‖∇h(t)‖_∞ ≤ max(‖∇h(0)‖_∞, 10A sup‖∇w‖_∞/κ). (If the maximum is not attained, add ϱ(1+|z|²)^{1/4}, ϱ → 0.)
(E2) *If ‖∇h‖_∞ ≤ κ^{−9} then |∇N_s*h(z)| ≤ C𝓛 sup_{|z'−z|<ℓ}|h|+κ^{20}, N_s = N·(radial cut-off at |z| < ℓ); for h ∈ 𝒳 also |∇Λ^{-1}h| ≤ C𝓛‖h‖_∞+κ^{20}.* (Split the singular integral at |z−z'| = κ^{30}; for h ∈ 𝒳 the far part converges, because h is odd and periodic in x, and log 𝒦 ≤ 𝓛.)
(E3) *If ‖∇Θ(t)‖_∞ ≤ K = κ^{−2} on [0,T], T ≤ κ^{−ε}, then ‖∇²Θ‖_∞ ≤ κ^{−6}, so ‖∇u‖_∞ ≤ C𝓛K ≤ κ^{−3} there.* Proof (method of Constantin–Vicol, GAFA 22 (2012) 1289–1321). Let G = ∇²Θ, D(z) = (1/2π)∫|G(z)−G(z')|²|z−z'|^{−3}dz'. Then (∂_t+u·∇+κΛ)|G|²+κD ≤ C|G|²|∇u|+C|G|K|∇²u|. At a maximum point of |G|, |G| = Γ: D ≥ cΓ³/K (as in (E1), applied to ∇Θ); ∇²u is a singular integral of G: its part |z−z'| < ρ is ≤ C(ρD)^{1/2} and the rest is ≤ CK/ρ; |∇u| ≤ CK(1+log⁺(Γ/K)+𝓛). With ρ = κ/K: CΓK(ρD)^{1/2} ≤ κD/4+CΓ²K. So (d/dt)Γ² ≤ −cκΓ³/K+CΓ²K(𝓛+log⁺Γ)+CΓK³/κ, hence Γ ≤ max(Γ(0),CK²𝓛/κ) ≤ κ^{−6}. ∎

**2.3 Reduction A.** *If ‖∇Θ(t)‖_∞ > κ^{−2} for some t ≤ κ^{−ε}, then (A) holds.* At the first time t\* with N(t\*) = κ^{−2} and a maximum point z\*: e·∇Θ(z\*,t) ≤ N(t) < N(t\*) for t < t\*, so ∂_t(e·∇Θ)(z\*,t\*) ≥ 0, and (E1) with A = 1 gives −e·∂_eu(z\*,t\*) ≥ κN/10 = κ^{−1}/10 ≥ κ^{−1+6ε}. ∎ (Here N(0) ≤ 𝒦, |Θ| ≤ 1, see 2.4.)
**From now on ‖∇Θ(t)‖_∞ ≤ κ^{−2} for t ≤ κ^{−ε}; (B) will be proved.**

**2.4 Big flow and datum.** L = 𝓛³, ψ from Lemma 7.1, Y_w ≥ max(Y⁰,L²) of type 𝒦 with 4Y_w ∈ 2πLℕ, ψ_g, 𝒳, 𝒞, N_p as in the level-2 file. Torus: (ℝ/2πLℤ)×(ℝ/4Y_wℤ). On 𝒞
 η₀ = b S(x/x_p) S₁((Y_w−|y|)/x_p) χ₀(ψ_g) χ₁(4x/L), Θ₀ = F(ψ_g)+η₀ (χ₁ = 1 on [0,1], = 0 on [2,∞)).
η₀ ∈ 𝒳 is smooth, 0 ≤ η₀ ≤ b on 𝒞, η₀ = 0 where |ψ_g| ≥ 1/8, ‖∇η₀‖_∞ ≤ Cb/x_p+𝒦b ≤ 1; F(ψ_g) = 0 where |ψ_g| ≤ 1. So |Θ₀| ≤ 1 and **‖∇Θ₀‖_∞ ≤ 𝒦 ≤ κ^{−5ε}**.

**2.5 Lemma (geometry).** *There is c > 0 (depending only on F) with (i) ψ_y ≥ c min(x,1) for 0 < x ≤ πL/2, |y| ≤ C₀; (ii) ψ_x ≥ c min(y,1) for |x| ≤ C₀, y > 0.*
Proof. Differentiate Λψ = F(ψ): Λψ_y = F'(ψ)ψ_y ≥ 0 in D, so ψ_y = ∫_D K_S F'(ψ)ψ_y dz', K_S = kernel of Λ^{-1} for functions on S odd in x = ∫₀^∞(πs)^{−1/2}p_s ds, p_s = Dirichlet heat kernel of D. Taking s ∈ [1,2]: K_S(z,z') ≥ c min(1,x)min(1,x') if |z−z'| ≤ 4C₀, x,x' ≤ 3πL/4. With x₁ = max(x,C₀) and 7.1(b),
 ψ_y(z) ≥ c min(1,x)∫_{x₁}^{x₁+C₀}[F(ψ(x',C₀))−F(ψ(x',−C₀))]dx' = 2cC₀min(1,x).
(ii) ψ_x is odd in y and odd about x = ±πL/2 (ψ is even about πL/2), positive for |x| < πL/2, y > 0, and Λψ_x = F'(ψ)ψ_x. The same argument with the Dirichlet heat kernel of (−πL/2,πL/2)×(0,∞), y₁ = max(y,C₀) and ∫₀^{C₀}F'(ψ)ψ_xdx' = F(ψ(C₀,y'))−F(0) = 1 for y' ≥ C₀ gives (ii). ∎
Consequences for ψ_g (C₀ ≥ 1; y' := Y_w−|y|): for 0 < y < Y_w, |x| ≤ C₀: ∂_xψ_g ≥ c min(y,1,y') **(2.1)**; for 0 < x ≤ πL/2: |ψ_g| ≥ c min(x,1)min(|y|,1,y') **(2.2)**; −∂_yψ_g ≤ −c min(x,1) for |y| ≤ 1 and ≥ c min(x,1) for 0 ≤ Y_w−y ≤ 1 **(2.3)**. Also |∂^jψ_g| ≤ 𝒦, ψ_g = 0 on x = 0 and y = 0, ±Y_w, λ_s = ∂_x∂_yψ_g(0,0) ∈ [c,C log L].

**2.6 What Key lemma 1 gives.** K₂ := C log L with C so large that |u| ≤ K₂ on N_{9/16} below; T₂ := L/(10K₂) (≥ 𝓛^{5/2} for small κ). T_* = T₂+τ+1 with the number τ of type 𝒦 from Section 7 (it depends only on ψ_g, i.e. on L, Y_w). By 2.3 the hypothesis ‖∇Θ‖_∞ ≤ κ^{−2} holds on [0,T_*], T_* ≤ κ^{−ε}, and Key lemma 1(b) gives for 0 ≤ t ≤ T_*:
(K1) |u−∇^⊥ψ_g| ≤ δ₁ and |u| ≤ K₂ on N_{9/16};
(K2) on N_{5/16}: u = ∇^⊥Ψ, Ψ = ψ_e+Λ^{-1}(Θ_in+ρ_o), |∂^j(ψ_e−ψ_g)| ≤ 𝒦δ (all j), |ρ_o| ≤ κ𝒦; Ψ, ψ_e, ρ_o are odd in x and odd about y = ±Y_w (this fixes the constant in Ψ);
(K3) 0 ≤ Θ_in ≤ b on 𝒞, and ∂_tΘ_in+u·∇Θ_in+κΛΘ_in = 0;
(K4) ‖∇Θ_in‖_∞, ‖∇ρ_o‖_∞ ≤ κ^{−5} (by (E1) with ‖∇u‖_∞ ≤ κ^{−3}, (E3)).
**ζ := b−Θ_in on 𝒞**, 0 ≤ ζ ≤ b (the deficit); ζ̃ := b sgn(x)−Θ_in near P (odd in x). For functions on 𝒞, Λ_𝒞h(z) = p.v.∫_𝒞(h(z)−h(z'))K_−(z,z')dz'+κ₀(z)h(z) is Λ for the extension in 𝒳 (Dirichlet problem on the rectangle 𝒞): 0 < K_− ≤ 1/(2π|z−z'|³), 0 ≤ κ₀(z) = Λ_𝒞1 ≤ C/dist(z,∂𝒞). So
 **(2.4)** ζ_t+u·∇ζ+κΛ_𝒞ζ = κbκ₀ on 𝒞.

**2.7 Comparison principle.** *Let ζ̂ ≥ 0 be continuous on 𝒞̄×[0,T'], ζ̂(0) ≥ ζ(0), let 𝒟(t) ⊂ 𝒞 be such that ζ̂ ≥ b outside 𝒟(t), and at all points of 𝒟(t) let ζ̂ be smooth with ζ̂_t+u·∇ζ̂+κΛ_𝒞ζ̂ > κbκ₀. Then ζ ≤ ζ̂.* (At a point where ζ−ζ̂ has a positive maximum over 𝒞: the point lies in 𝒟, the gradient vanishes, Λ_𝒞(ζ−ζ̂) ≥ 0.)
If J is smooth on 𝒞̄ with 0 ≤ J ≤ 1, |∂^jJ| ≤ Cϱ^{−j} (j ≤ 2), ϱ ≥ κ, and dist(z,∂𝒞) ≥ κ, then Λ_𝒞J(z) ≥ −C𝓛/ϱ **(2.5)** (split at |z−z'| = dist(z,∂𝒞) and at ϱ).

## 3. Regions that stay clean

Fix q₀ = c/16 with c ≤ 1 from (2.1)–(2.3) (so q₀ ≤ 1/16), and K_g = sup|∇ψ_g|+1 (type 𝒦). Let j₊ be a smooth non-decreasing function on ℝ, j₊ = 0 on (−∞,1/2], = 1 on [1,∞), j₋ = 1−j₊. On N_{9/16}: |u·∇|ψ_g|| = |(u−∇^⊥ψ_g)·∇ψ_g| ≤ K_gδ₁ (where ψ_g ≠ 0) **(3.1)**.

**Lemma 3.1 (inflow side of P).** *For 0 ≤ t ≤ T₂ and z = (x,y) ∈ 𝒞 with |y| ≤ 1/4, κ^{3γ} ≤ x ≤ L/50, |ψ_g(z)| ≤ q₀/4: ζ(z,t) ≤ κ^{1−4γ}.*
Proof. ζ̂ = b[J₀+J₂+J₄+J₇]+κ²+κ^{1−3.5γ}(1+t), J₀ = j₊((|ψ_g|+K_gδ₁t)/q₀), J₂ = j₊(4(x+K₂t)/L), J₄ = j₊(2|y|), J₇ = j₋(x/κ^{3γ}); 𝒟 = {J₀,J₂,J₄,J₇ < 1} ⊂ {|ψ_g| < q₀, |y| < 1/2, κ^{3γ}/2 < x < L/4}.
*t = 0:* in 𝒟 we have η₀ = bS(x/x_p), so ζ(0) ≤ Cb(x_p/x)^{2m−1} ≤ Cκ^{γ(2m−1)} ≤ κ².
*Transport in 𝒟:* (∂_t+u·∇)J₀ ≥ 0 by (3.1); (∂_t+u·∇)J₂ = j₊'·4(K₂+u₁)/L ≥ 0. J₄: where 1/4 ≤ |y| ≤ 1/2 and |ψ_g| < q₀, (2.2) gives min(x,1) < 4q₀/c ≤ 1/4, so x < 1 and sgn(y)u₂ ≥ sgn(y)∂_xψ_g−δ₁ ≥ c/4−δ₁ > 0 by (2.1): u₂∂_yJ₄ ≥ 0. J₇: for κ^{3γ}/2 ≤ x ≤ κ^{3γ}, |y| ≤ 1/2, (2.3) gives u₁ ≤ −cx+δ₁ < 0: u₁∂_xJ₇ ≥ 0.
*Diffusion:* the J's vary on scales ≥ κ^{3γ}/𝒦, and dist(z,∂𝒞) ≥ κ^{3γ}/2 in 𝒟, so κbΛ_𝒞ΣJ ≥ −κb𝒦𝓛κ^{−3γ} and κbκ₀ ≤ Cκbκ^{−3γ}. The derivative κ^{1−3.5γ} of the last term is larger than both. So 2.7 applies. In the region of the lemma J₀ = J₂ = J₄ = J₇ = 0 (K₂T₂ = L/10; L/50+L/10 < L/8). ∎

**3.2 The function u₂^{max}.** R₀ := C_R𝓛b, C_R a large constant that depends only on F and on the absolute constants of Statements 7, 8 (Section 8). Let u₂^{max}(y) be a smooth function on [−r,Y_w−R₀/64] with u₂^{max} = ∂_xψ_g(0,y)+κ^γ for r ≤ y ≤ Y_w−1/𝒦; |y|+2δ₁ ≤ u₂^{max} ≤ 𝒦(|y|+δ₁) for |y| ≤ r; Y_w−y ≤ u₂^{max} ≤ 𝒦(Y_w−y) for Y_w−y ≤ 1/𝒦, and |(d/dy)^ju₂^{max}| ≤ 𝒦(u₂^{max})^{1−j}κ^{−γ} (j = 1,2), such that
 **(3.2)** u₂ ≤ u₂^{max}(y) at all z ∈ 𝒞 with |ψ_g| ≤ q₁, −r ≤ y ≤ Y_w−R₀/64 and (x ≤ 1/2 or Y_w−y ≤ 1/𝒦).
This is possible: for |y| ≤ r, |∂_xψ_g| ≤ 𝒦|y| (ψ_g = 0 on y = 0) and (K1). For r ≤ y ≤ Y_w−1/𝒦, (2.2) gives x ≤ 𝒦q₁/r ≤ κ^γ/𝓛, so |∂_xψ_g(x,y)−∂_xψ_g(0,y)| ≤ 𝒦x², and u₂ differs from ∂_xψ_g(0,y) by ≤ δ₁+κ^{2γ} < κ^γ. For Y_w−y ≤ 1/𝒦: ∂_xψ_g ≤ 𝒦(Y_w−y), and by (K2), (E2) |u₂−∂_xψ_g| ≤ 𝒦δ(Y_w−y)+C𝓛b ≤ 𝒦(Y_w−y).
Z(y) := ∫_r^y dy'/u₂^{max}(y'), −r ≤ y ≤ Y_w−R₀/64.

**Lemma 3.3 (outflow tube).** *For 0 ≤ t ≤ T_* and z ∈ 𝒞 with r ≤ y ≤ Y_w−2κ^{3γ}, x ≤ 1/2, q₂ ≤ ψ_g(z) ≤ q₁/4 and t−Z(y) ≤ T₂−2: ζ(z,t) ≤ κ^{1−4γ}.*
Proof. Let 𝒯' = {z ∈ 𝒞: q₂/4 < ψ_g < q₁} (then y > 0). By (2.2), in 𝒯': if r ≤ x ≤ πL/2 and y ≤ Y_w/2, then y ≤ q₁/(cr) < r/𝓛. Put 𝒵(z) = 1_{x ≤ πL/2}∫₀^yθ(y')dy'/u₂^{max}(y')−1_{y ≤ Y_w/2}K₂^{−1}∫₀^xθ₁(x')dx' with smooth 0 ≤ θ,θ₁ ≤ 1: θ = 0 for y' ≤ r/𝓛 and for Y_w−y' ≤ κ^{3γ}, θ = 1 for r ≤ y' ≤ Y_w−2κ^{3γ}; θ₁ = 0 for x' ≤ r, = 1 for x' ≥ 2r. In 𝒯'∩{x ≤ πL/2} the two terms are never active at the same point, and near y = Y_w/2 the second one vanishes; so 𝒵 is smooth there and by (3.2) u·∇𝒵 ≤ max(u₂/u₂^{max},|u₁|/K₂) ≤ 1. Let
 ζ̂ = b[1−(1−J^{low})(1−J^{up})(1−J^{beh})(1−J^{w})]+κ²+κ^{1−3.5γ}(1+t), J^{low} = j₋((ψ_g+K_gδ₁(T_*−t))/q₂), J^{up} = j₊((ψ_g+K_gδ₁t)/q₁), J^{beh} = j₊((t−𝒵−T₂+3)/2), J^{w} = 1_{y>Y_w/2}j₊(4x/L); 𝒟 = {all four < 1} ⊂ 𝒯'. (Outside 𝒯' one of the first two is 1, so there ζ̂ ≥ b and the other two need not be defined; the bracket is smooth on 𝒞, and (∂_t+u·∇) of it is ≥ 0 if this holds for the four functions.)
In 𝒟, x < L/4: for y > Y_w/2 by J^w; for y ≤ Y_w/2, x ≥ 2r we have −𝒵 ≥ (x−2r)/K₂ (for x ≤ πL/2 because then y < r/𝓛), while J^{beh} < 1 means −𝒵 < T₂−1−t, so x < K₂T₂+2r < L/4. *t = 0:* |ψ_g| ≤ 𝒦min(x,y,Y_w−y), so x, Y_w−y ≥ κ^{3γ}/𝒦 in 𝒟, S₁ = χ₀ = χ₁ = 1 there and ζ(0) = b(1−S(x/x_p)) ≤ C(𝒦κ^γ)^{2m−1} ≤ κ². *Transport:* J^{low}, J^{up} by (3.1); (∂_t+u·∇)J^{beh} = ½j₊'(1−u·∇𝒵) ≥ 0; J^w: where L/8 ≤ x ≤ L/4, y > Y_w/2 in 𝒯', (2.2) gives Y_w−y ≤ q₁/c and (2.3) u₁ ≥ c−δ₁ > 0. *Diffusion:* all J's vary on scales ≥ κ^{3γ}/𝒦, dist(z,∂𝒞) ≥ κ^{3γ}/𝒦; as in 3.1. So ζ ≤ ζ̂ by 2.7; in the region of the lemma the four J's vanish (𝒵 ≥ Z(y), x < r or Y_w−y small). ∎

## 4. The model problem near P

**4.1 The velocity near P.** a(z) := a smooth radial cut-off, a = 1 for |z| ≤ 8r, a = 0 for |z| ≥ 16r; N_s := N·(smooth radial non-increasing cut-off, 1 for |z| ≤ ℓ/2, 0 for |z| ≥ ℓ), N_l := N−N_s.
v₀(x) := (b/π)log(1+r²/x²), v_ν(x) := (b/π)log(1+r²/(x²+ν²)), ν := κ³; Ξ₀, Ξ_ν := their primitives vanishing at 0.
**Lemma 4.1.** *For |z| ≤ 32r, 0 ≤ t ≤ T₂:* Ψ = x(α₀(t)+λ(t)y)+σ₀(z,t)+Ξ₀(x)−N_s*(ζ̃−ρ_o), *σ₀ odd in x, |∂^jσ₀| ≤ 𝒦|z|^{3−j} (j ≤ 3), |α₀| ≤ 𝒦δ, |λ(t)−λ_s| ≤ κ^{ε/5}.*
Proof. Let χ' be a cut-off, = 1 for |z| ≤ 64r, = 0 for |z| ≥ 128r. By (K2), Ψ = ψ_e+H₁+N*(χ'(Θ_in+ρ_o)), where H₁ collects the part of Λ^{-1}(Θ_in+ρ_o) from |z'| ≥ 64r and the smooth part of the periodic kernel; H₁ is odd in x and |∂^jH₁| ≤ 𝒦b r^{1−j} (1 ≤ j ≤ 3) for |z| ≤ 32r. Θ_in+ρ_o = b sgn x−(ζ̃−ρ_o). For |z| ≤ 32r: ∂_xN*(χ'b sgn x) = (b/π)∫χ'(0,y')dy'/√(x²+(y−y')²)+N*(b sgn(x)∂_xχ') = v₀(x)+bB₂, |∂^jB₂| ≤ Cr^{−j}, since (2/π)arsinh(16r/|x|) = (1/π)log(1+r²/x²)+(smooth even function of x/r). So N*(χ'b sgn x) = Ξ₀(x)+b∫₀^xB₂. Finally H₂ := −N_l*(χ'(ζ̃−ρ_o)): by Lemma 3.1 (|z'| ≤ 128r gives |ψ_g| ≤ 𝒦r² ≤ q₀/4) |ζ̃−ρ_o| ≤ 2b for |x'| ≤ κ^{3γ} and ≤ 2κ^{1−4γ} otherwise, and |∂^jN_l(z)| ≤ C min(ℓ^{−1−j},|z|^{−1−j}); so for 1 ≤ j ≤ 3: |∂^jH₂| ≤ C(bκ^{3γ}ℓ^{−j}+κ^{1−4γ}ℓ^{1−j}𝓛) ≤ 1 (κ^{3γ}ℓ^{−3} = 𝓛⁶). Hence Ψ = Ψ^{sm}+Ξ₀−N_s*(ζ̃−ρ_o) with Ψ^{sm} = ψ_e+H₁+b∫₀^xB₂+H₂ odd in x and |∂^jΨ^{sm}| ≤ 𝒦 for 1 ≤ j ≤ 3. Take the Taylor polynomial of degree 2 at 0; by oddness in x it is x(α₀+λy). |α₀| ≤ 𝒦(δ+b) because ∂_xψ_g(0) = 0; |λ−λ_s| ≤ 𝒦(δ+b/r)+Cb𝓛^4κ^{γ} ≤ κ^{ε/5}. ∎

So λ_s/2 ≤ λ(t) ≤ 2λ_s. Put σ := aσ₀. Then σ is odd in x, supported in |z| ≤ 16r and **(4.1)** |∂^jσ| ≤ 𝒦r^{3−j} (j ≤ 3), |∂_yσ| ≤ 𝒦r|x|, |∂_xxσ|, |∂_yyσ| ≤ 𝒦|x|.
**Two stream functions on ℝ²:**
 Ψ_# := x(α₀+λy)+σ+Ξ_ν(x), Ψ̃ := (1−a)[x(α₀+λy)+Ξ_ν(x)]+aΨ; u_# := ∇^⊥Ψ_#, ũ := ∇^⊥Ψ̃ (smooth).
Ψ̃ = Ψ for |z| ≤ 8r, and **(4.2)** R := Ψ̃−Ψ_# = a[Ξ₀−Ξ_ν−N_s*(ζ̃−ρ_o)]. By (E2), |ũ−∇^⊥(x(α₀+λy))| ≤ 𝒦r²+C𝓛b (v₀ and ∂_xN_s*(b sgn x) have the same logarithmic singularity at x = 0, their difference is ≤ Cb𝓛), and |ũ₁+λx| ≤ 𝒦r|x|+C𝓛b. As κ^{3γ} ≫ 𝓛b+δ₁ and r ≫ 𝒦δ+𝓛b, also with (K1), (2.1), (2.3) for |z| ≤ 16r:
 **(4.3)** ũ₁ ≤ −(λ_s/4)x for x ≥ κ^{3γ}/2, y ∈ ℝ; sgn(y)ũ₂ > 0 for |y| ≥ 2r, x ∈ ℝ. ‖∇ũ‖_∞ ≤ Cκ^{−3}.

**4.2 Short and long jumps.** ν_<(ζ) := h(ζ/ℓ)/(2π|ζ|³), ν_> := (1−h(ζ/ℓ))/(2π|ζ|³), h a smooth radial non-increasing cut-off (1 for |ζ| ≤ 1/2, 0 for |ζ| ≥ 1); c₁ := ∫ν_> = C/ℓ. For bounded smooth functions on ℝ²: Λ = Λ₁+c₁−ν_>*, Λ₁k(z) = p.v.∫(k(z)−k(z+ζ))ν_<(ζ)dζ. On functions odd in x and on x > 0, Λ₁ has the kernel ν_<(z−z')−ν_<(z−z̃') ≥ 0 (z' in x' > 0) plus a non-negative killing term; for k depending on x only, Λk = |D|k.
g⁰(x,t) := solution of g⁰_t−λ(t)xg⁰_x+κ|D|g⁰ = 0, g⁰(x,0) = g₀(x) := bS(x/x_p). Explicitly (check by differentiation, with P_s*(xk') = x(P_s*k)'−s|D|P_s*k):
 g⁰(·,t) = P_{s(t)}*[g₀(e^{𝔩(t)}·)], 𝔩 = ∫₀^tλ, s' = −λs+κ, s(0) = 0, P_s(x) = s/(π(x²+s²)). So 0 ≤ s ≤ 2κ/λ_s; h₁ := x_pe^{−𝔩(t)}, **h̄ := h₁+s ≤ x_pe^{−λ_st/2}+2κ/λ_s**.
 p⁰ := g⁰_x > 0, even in x, non-increasing in |x|, ∫p⁰dx = 2b.
G_* := aν_>*Θ_in+(1−a)ν_>*g⁰. On ℝ²×[0,T₂] let f, g be the solutions of the *linear* problems
 **(4.4)** f_t+ũ·∇f+κΛ₁f+κc₁f = κG_*, f(0) = g₀; **(4.5)** g_t+u_#·∇g+κΛ₁g+κc₁g = κG_*, g(0) = g₀.
Both are smooth and odd in x. In |z| < 8r, Θ_in satisfies (4.4) as well.

**Lemma 4.2.** *(i) |∂_xG_*−ν_>*p⁰| ≤ κ^γν_>*p⁰, |∂_yG_*| ≤ κ^{γ/2}|x|ν_>*p⁰, ν_>*p⁰ ≥ cb min(ℓ^{−2},x^{−2}); in particular G_* is increasing in x, 0 ≤ G_* ≤ c₁b for x > 0. (ii) 0 ≤ f,g ≤ b for x > 0; b−f, b−g ≤ κ^{1−4γ} for x ≥ κ^{3γ}, y ∈ ℝ; f, g → b for x → ∞, uniformly in y. (iii) f₂ := Θ_in−f satisfies |f₂| ≤ κ^{1−5γ} for |y| ≤ 5r, |x| ≤ 17r. (iv) ‖∇f‖_∞ ≤ κ^{−5}.*
Proof. (i) E := Θ_in−g⁰ is odd in x; |E| ≤ 2b; for |z'| ≤ 1/𝒦, |x'| ≥ κ^{3γ}: |E| ≤ 2κ^{1−4γ} (Lemma 3.1; (5.2) below for b−g⁰). For |z| ≤ 16r, i+j ≤ 1: |∂_x^i∂_y^jν_>*E| ≤ C|x|^{1−i}∫_{x'>0}|E|min(ℓ^{−4−j},|z−z'|^{−4−j})dz' ≤ C|x|^{1−i}(bκ^{3γ}ℓ^{−3−j}+κ^{1−4γ}ℓ^{−2−j}+𝒦b) ≤ 𝒦|x|^{1−i}b r^{−j} (κ^{3γ}ℓ^{−3} = 𝓛⁶). Since at least half of the mass of p⁰ lies in |x| ≤ κ^{3γ}, ν_>*p⁰ ≥ cb min(ℓ^{−2},x^{−2}) ≥ cb r^{−2}/256 on supp a. As G_* = ν_>*g⁰+a·ν_>*E, |∂a| ≤ C/r, |x| ≤ 16r on supp a and 𝒦 ≤ κ^{−γ/4}, (i) follows; the bounds for G_* follow from |Θ_in|,|g⁰| ≤ b.
(ii) 0 ≤ f,g ≤ b for x > 0: the constants 0 and b are a sub- and a supersolution on x > 0, because 0 ≤ G_* ≤ c₁b. k := b−f satisfies on x > 0: k_t+ũ·∇k+κΛ₁^{odd}k+κc₁k = κ(Λ₁^{odd}b+c₁b−G_*), and for x ≥ κ^{3γ}/2 the right side is ≤ Cκb(1/x+1/ℓ) ≤ κ^{1−3.5γ}/2. Supersolution: b j₋(x/κ^{3γ})+κ²+κ^{1−3.5γ}(1+t) (transport: (4.3); Λ₁^{odd}j₋ ≥ −C𝓛κ^{−3γ}; t = 0: b(1−S) ≤ κ²). The same for g (u_{#1} = −λx−∂_yσ ≤ −(λ/2)x). With j₋(x/X), X → ∞, instead of j₋(x/κ^{3γ}) one gets b−f, b−g → 0 for x → ∞ (for x > 17r: Λ₁^{odd}b = 0, and G_* = ν_>*g⁰ → c₁b).
(iii) For κ^{3γ} ≤ x ≤ 17r, |y| ≤ 8r: |f₂| ≤ (b−Θ_in)+(b−f) ≤ 2κ^{1−4γ} by 3.1 and (ii). In {0 < x < κ^{3γ}, |y| < 7r} ⊂ {|z| < 8r} f₂ satisfies the homogeneous equation (4.4) with f₂(0) = 0. H := 2κ^{1−4γ}+κ^{1−2γ}t+2bJ₅(|y|), J₅ = 0 for |y| ≤ 5r, = 1 for |y| ≥ 7r, non-decreasing in |y|: there ũ₂∂_yJ₅ ≥ 0 by (4.3), Λ₁^{odd}J₅ ≥ Λ₁J₅ ≥ −C/r, so H is a supersolution; ±f₂ ≤ H on the rest of x > 0. So |f₂| ≤ H.
(iv) (4.4) is f_t+ũ·∇f+κΛf = κ(G_*−ν_>*f); by (E1) N' ≤ ‖∇ũ‖_∞N−κN²/(10b)+Cκbℓ^{−2} for N = ‖∇f‖_∞, so N ≤ κ^{−5}. ∎

## 5. The linear reference solution g

**5.1 The profile p⁰ = g⁰_x.** p⁰ = P_s*p₁, p₁(x) = (bc_m/h₁)(1+x²/h₁²)^{−m}, ∫p₁ = 2b, h̄ = h₁+s. Convolutions of even functions that are non-increasing in |x| have the same property; so p⁰ is even and non-increasing in |x|. Further
 **(5.1)** |xp⁰_x| ≤ Cp⁰ (so p⁰(x) ≤ Cp⁰(2x)); p⁰ ≍ b/h̄ for |x| ≤ h̄; p⁰(x) ≍ b(h₁^{2m−1}x^{−2m}+sx^{−2}) for |x| ≥ h̄;
 **(5.2)** q(x) := xp⁰(x) ≤ Cb min(x/h̄,h̄/x) (x > 0); ∫_x^∞p⁰ ≤ C min(b, bh̄/x), and ≤ Cxp⁰(x) if x ≥ h̄.
Proof. x(P_s*p₁)' = (xP_s')*p₁+P_s*(xp₁)' and |xP_s'| ≤ 2P_s, |(xp₁)'| ≤ (1+2m)p₁. For |x| ≤ h̄ ≤ 2max(h₁,s): bounded above by min(sup p₁, 2b sup P_s) and below by restricting the convolution to |x−x'| ≤ s (if s ≤ h₁) or to |x'| ≤ h₁ (if s > h₁). For |x| ≥ h̄: split at |x'| = |x|/2 for the upper bound; |x'| ≤ h₁ and |x−x'| ≤ s give the two lower bounds. (5.2) follows by integration. ∎ (With (5.2): b−g⁰ ≤ κ^{1−4γ} for x ≥ κ^{3γ}, used in 4.2(i).)

**Lemma 5.1.** *There is M of type 𝒦 such that on ℝ²×[0,T₂]: ½p⁰ ≤ g_x ≤ 2p⁰ and |g_y| ≤ M|x|p⁰.*
Proof. p = g_x, w₁ = g_y. Differentiating (4.5) (u_{#1} = −λx−∂_yσ, u_{#2} = α₀+λy+∂_xσ+v_ν):
 𝖫_pp := p_t+u_#·∇p+κΛ₁p+κc₁p−(λ+∂_xyσ)p = κ∂_xG_*−(∂_xxσ+v_ν')w₁,
 𝖫_ww₁ := w₁,_t+u_#·∇w₁+κΛ₁w₁+κc₁w₁+(λ+∂_xyσ)w₁ = κ∂_yG_*+(∂_yyσ)p.
From g⁰: p⁰_t−λxp⁰_x+κΛ₁p⁰+κc₁p⁰ = λp⁰+κν_>*p⁰. Let E(t) = (1+2κ^γ)e^{κ^{γ/2}t} ≤ 3/2. By (4.1), (5.1):
 𝖫_p(Ep⁰) = E'p⁰+Eκν_>*p⁰−E(∂_yσp⁰_x+∂_xyσp⁰) ≥ (κ^{γ/2}−𝒦r)Ep⁰+Eκν_>*p⁰, 𝖫_p(E^{−1}p⁰) ≤ −(κ^{γ/2}−𝒦r)E^{−1}p⁰+E^{−1}κν_>*p⁰.
As long as |w₁| ≤ M|x|p⁰: |(∂_xxσ+v_ν')w₁| ≤ (𝒦r²+2b)Mp⁰ ≤ ¼κ^{γ/2}E^{−1}p⁰, because |xv_ν'| ≤ 2b/π. With 4.2(i): **𝖫_p(Ep⁰−p) > 0, 𝖫_p(p−E^{−1}p⁰) > 0** (E ≥ 1+2κ^γ, E^{−1} ≤ 1−κ^γ).
For x > 0: Λ₁(xp⁰)−xΛ₁p⁰ = ∫₀^∞ξ[p⁰(x−ξ)−p⁰(x+ξ)]ν̄_<(ξ)dξ ≥ 0 (ν̄_< = ∫ν_<dy; |x−ξ| ≤ x+ξ). Hence, using the equation of p⁰,
 𝖫_w(Mxp⁰) ≥ M{λxp⁰+κxν_>*p⁰}+M{∂_xyσxp⁰−∂_yσ(xp⁰)_x} ≥ M(λ−𝒦r)xp⁰+Mκxν_>*p⁰,
while |𝖫_ww₁| ≤ κ·κ^{γ/2}|x|ν_>*p⁰+𝒦|x|p for |x| ≤ 16r (0 otherwise). So **𝖫_w(Mxp⁰∓w₁) > 0 on x > 0** if M ≥ 8𝒦/λ_s and p ≤ 2p⁰.
At t = 0: p = p⁰, w₁ = 0. *Maximum principle.* Let Q = e^{κ^{−9}t}(1+|z|²)^{1/4}, ϱ > 0. Suppose one of the four functions Ep⁰−p+ϱQ, p−E^{−1}p⁰+ϱQ (on ℝ²), Mxp⁰∓w₁+ϱQ (on x ≥ 0) becomes negative; since Q → ∞ at infinity, there are a first time t₀ > 0 and a finite point z₀ where one of them vanishes and is minimal; for the last two x₀ > 0. There the gradient is 0, ∂_t ≤ 0, Λ₁ ≤ 0 (for the last two: the values at z̃' enter with ν_<(z₀−z̃') ≤ ν_<(z₀−z') and the odd part is ≥ −ϱQ on x > 0, so Λ₁ ≤ −2ϱ∫_{x'>0}Qν_<(z₀−z̃') ≤ 0), so 𝖫 ≤ 0. But 𝖫 of it is > 0: the terms computed above are positive up to errors ≤ Cκ^{−5}ϱQ caused by the ϱQ in the bounds for p, w₁, and ϱ𝖫Q ≥ ϱ(κ^{−9}−Cκ^{−1})Q. Contradiction; let ϱ → 0. ∎

*Consequences.* For fixed (y,t), x ↦ g is an increasing bijection ℝ → (−b,b) (4.2(ii)); let **x_g(q,y,t)** be its inverse. ∂_yx_g = −(g_y/g_x)(x_g,y), so **(5.3)** |∂_yx_g| ≤ 2M|x_g|; and b−g = ∫_x^∞g_x ≤ 2∫_x^∞p⁰.

## 6. The functional: comparison of f and g

w := f−g. For z = (x,y), x > 0, let **ξ(z) := x_g(f(z),y)** (finite, since f < b for x > 0: b−f ≥ κ^Ce^{−κ^{−4}t}x(1+x²)^{−m−1/2} by comparison, this odd function being a subsolution of the equation for b−f because |ũ₁| ≤ Cκ^{−3}|x|). Define (time suppressed)
 **(6.1)** Φ(z) := ∫_{g(z)}^{f(z)}(x_g(q,y)−x)dq = ∫_x^{ξ}(x'−x)g_x(x',y)dx' = ∫_x^ξ(f(z)−g(x',y))dx' = sup_{ξ'∈ℝ}∫_x^{ξ'}(f(z)−g(x',y))dx' ≥ 0
(substitution q = g(x',y), integration by parts; the integrand f(z)−g(x',y) decreases in x' and vanishes at x' = ξ). The same formulas hold for x ≤ 0; Φ is even in x and smooth. For x ≥ 16r: |w| ≤ Cbe^{−(x−16r)/ℓ} (supersolution of the equation of w, which has no source there; ũ₁ = −λx), and b−g ≥ κ^Cx^{1−2m} for x ≥ 1 by (5.1); so |w| ≤ (b−g)/2, ξ ≤ Cx and Φ ≤ Cx|w| for x ≥ 1; for 0 < x ≤ 1 the lower bound for b−f bounds ξ uniformly in y (κ fixed). Hence all integrals below converge, and 𝒜 is C¹ for t > 0 and continuous at t = 0.

**6.1 Pointwise and one-dimensional facts.** Let A(y) := ∫_ℝΦ(x,y)dx, Y₁(z) := ∫_{g(z)}^{f(z)}∂_yx_g(q,y)dq.
**(6.2)** (∫_ℝ|w|dx)² ≤ 8bA(y). *Proof.* For |q| < b let E_q = {x: q lies between g(x,y) and f(x,y)}. Then ∫|w|dx = ∫|E_q|dq and A(y) = ∫∫_{E_q}|x−x_g(q)|dx dq ≥ ¼∫|E_q|²dq; Cauchy–Schwarz on q ∈ (−b,b). ∎
**(6.3)** For x > 0: (a) *if x/2 ≤ ξ ≤ 2x, then w² ≤ Cp⁰(x)Φ, |w| ≤ Cq(x), |Y₁| ≤ 4Mx|w|;* (b) *otherwise x|w| ≤ CΦ and |Y₁| ≤ CMΦ;* (c) *w² ≤ Cp⁰(x)Φ except possibly if x ≥ h̄ and ξ < x/2.*
*Proof.* |w| = |∫_x^ξg_x|, Φ = |∫_x^ξ|x'−x|g_xdx'|, ½p⁰ ≤ g_x ≤ 2p⁰, |Y₁| ≤ 2M∫_{[g,f]}|x_g|dq ≤ 2M(x|w|+Φ) by (5.3). (a) On [x/2,2x] g_x ≍ p⁰(x), so |w| ≍ p⁰(x)|ξ−x|, Φ ≍ p⁰(x)(ξ−x)², and |x_g| ≤ 2x. (b) If ξ > 2x: Φ ≥ ∫_{3x/2}^{2x}(x'−x)g_x ≥ cx²p⁰(x), so x∫_x^{2x}g_x ≤ CΦ, and x∫_{2x}^ξg_x ≤ ∫_{2x}^ξ(x'−x)g_x ≤ Φ. If ξ < x/2: Φ ≥ ∫_{x/2}^{3x/4}(x−x')g_x ≥ cx²p⁰(x), so x∫_{x/2}^xg_x ≤ Cx²p⁰(x) ≤ CΦ, and x∫_ξ^{x/2}g_x ≤ 2∫_ξ^{x/2}(x−x')g_x ≤ 2Φ. (c) If ξ > 2x, x ≥ h̄: |w| ≤ 2∫_x^∞p⁰ ≤ Cxp⁰(x), so w² ≤ Cp⁰(x)·x²p⁰(x) ≤ Cp⁰(x)Φ. If x < h̄: g_x ≍ b/h̄ on [0,2h̄]; for ξ ≤ 2h̄ argue as in (a); for ξ > 2h̄: Φ ≥ cbh̄, w² ≤ 4b², p⁰(x) ≥ cb/h̄. ∎

**6.2 The weight.** φ = φ(y) smooth, even, φ = 1 for |y| ≤ 2r, yφ' ≤ 0, φ ≤ Ce^{−μ(|y|−2r)} , |φ'| ≤ Cμφ, |φ''| ≤ Cμ²φ, φ(y') ≤ Cφ(y) for |y−y'| ≤ 2ℓ (μ = 1/ℓ = 𝓛²/r). So φ ≤ κ^{100} for |y| ≥ 4r, ∫φdy ≤ 5r.
 **𝒜(t) := ∫_{ℝ²}φΦdz = ∫φ(y)A(y)dy**, 𝒜(0) = 0. By (6.2): **(6.4)** ∫φ|w|dz ≤ C(br)^{1/2}𝒜^{1/2}, ∫φ(∫|w|dx)²dy ≤ 8b𝒜.

**6.3 The time derivative.** *With R from (4.2), 𝒜' = T₁+T₂+T₃+𝒫+𝒟, where*
 T₁ = ∫φ∫_g^f[u_{#1}(x_g,y)−u_{#1}(x,y)]dq dz, T₂ = −∫φ∫_g^f[u_{#2}(x_g,y)−u_{#2}(x,y)]∂_yx_g dq dz, T₃ = ∫φ'ũ₂Φdz,
 𝒫 = ∫φ{∂_yR·w+∂_xR·Y₁}dz,
 𝒟 = κ∫φ{∫_x^ξ𝖦(x',y)dx'−(ξ−x)(Λ₁f+c₁f−G_*)(z)}dz, 𝖦 := Λ₁g+c₁g−G_*.
*Proof.* Φ = Φ̂(z,t,f(z,t)), Φ̂(z,t,θ) = ∫_{g(z,t)}^θ(x_g(q,y,t)−x)dq. ∂_θΦ̂ = x_g(θ)−x; since x_g(g(z)) = x, ∂_xΦ̂ = −(θ−g), ∂_yΦ̂ = ∫_g^θ∂_yx_gdq, ∂_tΦ̂ = ∫_g^θ∂_tx_gdq. From g(x_g(q,y,t),y,t) = q: ∂_yx_g = −g_y/g_x, ∂_tx_g = −g_t/g_x = u_{#1}−u_{#2}∂_yx_g+κ𝖦/g_x at (x_g,y), by (4.5). By (4.4) f_t = −ũ·∇f−κ(Λ₁f+c₁f−G_*). Because div ũ = 0, ∫φ∂_θΦ̂(−ũ·∇f)dz = ∫φũ·(∇_zΦ̂)(z,f)dz+∫φ'ũ₂Φdz (no boundary terms at infinity by the decay of Φ), and ũ·∇_zΦ̂ = −ũ₁w+ũ₂Y₁. Insert ũ₁ = u_{#1}−∂_yR, ũ₂ = u_{#2}+∂_xR. In the κ-terms substitute q = g(x',y): ∫_g^f(𝖦/g_x)(x_g)dq = ∫_x^ξ𝖦(x',y)dx'. ∎

**6.4 Diffusion: 𝒟 ≤ Cκμ𝒜.** Split 𝖦 and Λ₁f+c₁f−G_*. *c₁-part:* κc₁∫φ{∫_x^ξg dx'−(ξ−x)f}dz = −κc₁𝒜 ≤ 0. *G_*-part:* κ∫φ∫_x^ξ[G_*(x,y)−G_*(x',y)]dx'dz ≤ 0, since G_* increases in x. *Λ₁-part:* for each jump ζ = (ζ₁,ζ₂),
 (ξ−x)f(z+ζ)−∫_x^ξg(x'+ζ₁,y+ζ₂)dx' = ∫_{x+ζ₁}^{ξ+ζ₁}[f(z+ζ)−g(x'',y+ζ₂)]dx'' ≤ Φ(z+ζ)
by the supremum in (6.1), with equality for ζ = 0. Therefore ∫_x^ξΛ₁g dx'−(ξ−x)Λ₁f(z) ≤ ∫ν_<(ζ)[Φ(z+ζ)−Φ(z)]dζ = −Λ₁Φ(z) (principal values; pair ζ and −ζ). Integrating against φ: ≤ −κ∫(Λ₁φ)Φ dz ≤ Cκℓμ²∫φΦ dz = Cκμ𝒜. ∎

**6.5 Transport by u_#.** All integrals are over q between g(z) and f(z), where x_g−x has a fixed sign and ∫_g^f(x_g−x)dq = Φ.
*T₁ ≤ −(λ−𝒦r)𝒜*, since u_{#1}(x_g,y)−u_{#1}(x,y) = −λ(x_g−x)−[∂_yσ(x_g,y)−∂_yσ(x,y)] and |∂_xyσ| ≤ 𝒦r.
*T₂ ≤ (𝒦r²+CMb𝓛)𝒜.* u_{#2}(x_g,y)−u_{#2}(x,y) = [∂_xσ(x_g,y)−∂_xσ(x,y)]+[v_ν(x_g)−v_ν(x)], |∂_yx_g| ≤ 2M|x_g|. First bracket: if |x_g| ≤ 32r, it is ≤ 𝒦r|x_g−x|, and |x_g| ≤ 32r; if |x_g| > 32r, it is ≤ 𝒦r² and vanishes unless |x| ≤ 16r, i.e. |x_g| ≤ 2|x_g−x|. Second bracket (x, x_g ≥ 0): if x ≥ x_g/2, |v_ν(x_g)−v_ν(x)|x_g ≤ (2b/π)|log(x/x_g)|x_g ≤ Cb|x−x_g|, because |xv_ν'| ≤ 2b/π; if x < x_g/2, |v_ν(x_g)−v_ν(x)| ≤ v_ν(0) ≤ Cb𝓛 and x_g ≤ 2|x_g−x|.
*T₃ ≤ 0*, since φ' = 0 for |y| ≤ 2r and yφ' ≤ 0, sgn(y)ũ₂ > 0 for |y| ≥ 2r (4.3). ∎

**6.6 The perturbation 𝒫.** Put ζ̃_g := b sgn(x)−g and ρ₂ := f₂+ρ_o. Since Θ_in = f+f₂, ζ̃−ρ_o = ζ̃_g−w−ρ₂, so R = R₁+R₂+R₃+R₄, R₁ = a(Ξ₀−Ξ_ν), R₂ = −aN_s*ζ̃_g, R₃ = aN_s*w, R₄ = aN_s*ρ₂; 𝒫 = Σ𝒫_i. On supp a: |x| ≤ 16r and |Y₁| ≤ 2M(|x||w|+Φ).

*𝒫₄.* For |y| ≤ 4r: |ρ₂| ≤ 2κ^{1−5γ} on the ball of radius ℓ (4.2(iii)), so |∇R₄| ≤ κ^{1−6γ} by (E2); for |y| > 4r: |∇R₄| ≤ C𝓛b, but φ ≤ κ^{100}. With (6.4): |𝒫₄| ≤ κ^{1−6γ}b^{1/2}𝒜^{1/2}+CM𝓛b𝒜.

*An inequality.* **(6.5)** ∬_{|z−z'|<ℓ}φ(y)|w(z)||w(z')||z−z'|^{−1}dzdz' ≤ C𝓛b𝒜+κ^{20}𝒜^{1/2}. With W(y) = ∫|w|dx: the part |y−y'| ≥ κ^{30} is ≤ ∬φ(y)W(y)W(y')|y−y'|^{−1}dydy' ≤ C𝓛∫φW² ≤ C𝓛b𝒜; for |y−y'| < κ^{30} use |w(z')| ≤ 2b, ∫_{|x−x'|<ℓ}|z−z'|^{−1}dx' ≤ C log(1/|y−y'|) and (6.4).

*𝒫₃, first term.* ∫φ∂_yR₃w = ∫φa w ∂_yN_s*w+∫φ(∂_ya)(N_s*w)w. ∂_yN_s is odd in y; so the first integral is ½∬[φ(y)a(z)−φ(y')a(z')]w(z)w(z')∂_yN_s(z−z')dzdz', |[…]| ≤ Cμ|z−z'|φ(y), |∂_yN_s(ζ)| ≤ C|ζ|^{−2}. By (6.5) both integrals are ≤ Cμ𝓛b𝒜+κ^{15}𝒜^{1/2}, μ𝓛b = 𝓛³b/r. **(Here the self-interaction disappears.)**

*𝒫₃, second term* ∫φ∂_xR₃Y₁. On the set (b) of (6.3): |Y₁| ≤ CMΦ, |∇R₃| ≤ C𝓛b; contribution ≤ CM𝓛b𝒜. On the set (a): |Y₁| ≤ 4Mx|w₁|, w₁ := w·1_{(a)} (take x > 0). By (E2)-splitting and |∂_xN_s(ζ)| ≤ C|ζ₁||ζ|^{−3}+C/(ℓ|ζ|), |∂_xa| ≤ C/r,
 |∂_xR₃(z)| ≤ C∫_{κ^{30}<|z−z'|<ℓ}|w(z')|{|x−x'||z−z'|^{−3}+(𝓛²/r)|z−z'|^{−1}}dz'+κ^{20}.
As x ≤ 16r, the second kernel gives ≤ CM𝓛³b𝒜+κ^{15}𝒜^{1/2} by (6.5). For the first one we need
 **(6.6)** 𝖨 := ∬_{κ^{30}<|z−z'|<ℓ, x,x'>0}φ(y) x|w₁(z)||w(z')||x−x'||z−z'|^{−3}dzdz' ≤ Cb𝓛𝒜
(for x' < 0 the same estimates hold, because after the integration in y' the kernel C/|x−x'| is smaller than at −x'). Note ∫|x−x'||z−z'|^{−3}dy' ≤ C/|x−x'|, and the integral over |x−x'| < κ^{30} of the restricted kernel is ≤ C. Write w = w_I+w_II, w_II = w on {x' ≥ h̄, ξ < x'/2}, so |w_II(z')| ≤ CΦ(z')/x' by (6.3)(b) and w_I² ≤ Cp⁰Φ by (c); also w₁² ≤ Cp⁰Φ, |w₁(z)| ≤ Cq(x) by (a).
 – *w_I:* put ω₁ = |w₁|(p⁰)^{−1/2}, ω_I = |w_I|(p⁰)^{−1/2}; ∫φω₁², ∫φω_I² ≤ C𝒜. The kernel becomes xp⁰(x)^{1/2}p⁰(x')^{1/2}|x−x'||z−z'|^{−3}; after the integration in y' (or y), x p⁰(x)^{1/2}p⁰(x')^{1/2} = (q(x)q(x'))^{1/2}(x/x')^{1/2}. Schur's test with the weight θ(x) = x^{−1/2}, using q(x) ≤ Cb min(x/h̄,h̄/x): ∫(q q')^{1/2}(x/x')^{1/2}|x−x'|^{−1}x'^{−1/2}dx' ≤ Cb𝓛x^{−1/2} and ∫(q q')^{1/2}(x/x')^{1/2}|x−x'|^{−1}x^{−1/2}dx ≤ Cb𝓛x'^{−1/2} (near the diagonal the logarithm; for x' < x/2, x' > 2x etc. use ∫min(x'/h̄,h̄/x')^{1/2}dx'/x' ≤ C).
 – *w_II:* ≤ C∫φΦ(z'){x'^{−1}∫₀^{17r}xq(x)|x−x'|^{−1}dx}dz' (logarithmic cut-off at κ^{30}), and for x' ≥ h̄ the brace is ≤ Cb𝓛: x ~ x' gives q(x')𝓛; x < x'/2 gives x'^{−2}∫₀^{x'}xq ≤ Cbh̄/x'; x > 2x' gives x'^{−1}∫_{x'}^{17r}q ≤ Cbh̄𝓛/x'. ∎(6.6)
Altogether **|𝒫₃| ≤ CM𝓛³(b/r)𝒜+κ^{10}𝒜^{1/2}+κ^{10}𝒜.**

*𝒫₂.* n(d) := ∫_ℝN_s(d,y)dy is even, non-increasing in |d|, 0 ≤ n(d₁)−n(d₂) ≤ C log(d₂/d₁) for 0 < d₁ < d₂. For x > 0:
 |∂_y(N_s*ζ̃_g)| = |N_s*g_y| ≤ M∫₀^∞q(x')[n(x−x')−n(x+x')]dx' ≤ CMb∫₀^∞min(x'/h̄,h̄/x')log((x+x')/|x−x'|)dx' ≤ CMb min(x,h̄);
 |N_s*ζ̃_g| ≤ ∫₀^∞2(∫_{x'}^∞p⁰)[n(x−x')−n(x+x')]dx' ≤ Cbh̄ (by (5.2) and ∫₀^∞log((1+s)/|1−s|)ds/s = π²/2);
 ∂_x(N_s*ζ̃_g) = 2bn(x)−N_s*g_x = ∬g_x(z')[N_s(x,y−y')−N_s(z−z')]dz' (because ∫g_xdx' = 2b for every y'), so
 |∂_x(N_s*ζ̃_g)| ≤ 2∫p⁰(x')|n(x)−n(x−x')|dx' ≤ Cb𝓛min(1,h̄/x) for x ≥ κ^{30}, ≤ Cb log(1/x) for x < κ^{30} (for |x'| ≤ x/2 the difference is ≤ C|x'|/x; for |x'| > x/2 it is ≤ C+|log|1−x'/x||).
Hence, with (6.4): |∫φ∂_yR₂w| ≤ CMb(h̄/r)∫φ|w|dz, and, since |∂_xR₂| ≤ Cb𝓛min(1,h̄/x)·C (h̄/r ≤ 16h̄/x on supp a), |∫φ∂_xR₂Y₁| ≤ CMb𝓛∫φ min(1,h̄/x)(x|w|+Φ)dz+κ^{50} ≤ CMb𝓛(h̄∫φ|w|dz+𝒜)+κ^{50}. (For x < κ^{30}: |f|,|g| ≤ κ^{−5}x, so |x_g(q)| ≤ C|q|h̄/b ≤ κ^{24} for q between them and |Y₁| ≤ κ^{40}.)
 **|𝒫₂| ≤ CM𝓛b^{3/2}r^{−1/2}h̄𝒜^{1/2}+CM𝓛b𝒜+κ^{50}.**
*𝒫₁.* |v₀−v_ν| ≤ (b/π)log(1+ν²/x²) ≤ Cb𝓛min(1,ν/x) for x ≥ κ^{30}, |Ξ₀−Ξ_ν| ≤ Cbν, and ν = κ³ ≤ h̄ (h̄ ≥ cκ/λ_s always). So 𝒫₁ has the same bound as 𝒫₂. ∎

**6.7 Proposition.** *For t₁ := 12𝓛/λ_s ≤ t ≤ T₂: 𝒜(t) ≤ bκ^{2−14γ}, and*
 **(6.7)** ∫_{0<x≤8r,|y|≤2r}ζ(z,t)dz ≤ κ^{1−8γ}.
Proof. Collect 6.3–6.6: with M,𝒦 ≤ κ^{−γ/4}, b/r = κ^{ε−γ}, r = κ^γ,
 𝒜' ≤ −(λ_s/3)𝒜+B(t)𝒜^{1/2}+κ^{50}, B(t) := κ^{−γ}b^{3/2}h̄(t)+κ^{1−6.5γ}b^{1/2}.
For Y := (𝒜+κ^{50})^{1/2}: 2YY' ≤ −(λ_s/3)Y²+BY+C𝓛κ^{50}, so Y' ≤ −(λ_s/6)Y+B/2+C𝓛κ^{25}, Y(0) = κ^{25}. Since h̄(τ) ≤ x_pe^{−λ_sτ/2}+2κ/λ_s, Y(t) ≤ κ^{24}+C{κ^{−γ}b^{3/2}(x_pe^{−λ_st/6}+κ)+κ^{1−6.5γ}b^{1/2}}, and e^{−λ_st/6} ≤ κ² for t ≥ t₁. So Y ≤ κ^{1−7γ}b^{1/2}. In the box, ζ = b−f−f₂ ≤ (b−g)+|w|+|f₂|, hence with (5.3), (5.2), (6.4), 4.2(iii): ∫ζ ≤ 4r∫₀^{8r}2∫_x^∞p⁰+C(br)^{1/2}𝒜^{1/2}+32r²κ^{1−5γ} ≤ Cr𝓛bh̄+Cbκ^{1−7γ}+κ^{1−5γ} ≤ κ^{1−8γ}. ∎

*Remark.* Only the bound κ𝒦 of the errors (velocity errors without any smoothness) and the smooth size κ^{γ} of the box enter; up to κ^{−O(γ)} this is the thickness κ/λ_s of the stationary front, i.e. the best possible one.

## 7. From P to the wall

Let A_O := {0 < x < R₀/4, R₀/8 < Y_w−y < R₀/4}.
**Proposition 7.1.** *There are τ of type 𝒦 and a constant C₄ such that for t ∈ I₀ := [t₁+τ, T₂+τ−C₄𝓛]: ∫_{A_O}ζ(z,t)dz ≤ 2κ^{1−8γ}.*
**Two travel times.** Z is the function of 3.2 (velocity u₂^{max}). Let u₂^{min}(y) := ∂_xψ_g(0,y)−κ^γ for 1 ≤ y ≤ Y_w−1/𝒦, := c₂min(y,Y_w−y) for r/8 ≤ y < 1 and for R₀/64 ≤ Y_w−y < 1/𝒦, c₂ = c/2 ≤ ½. Then 0 < u₂^{min} ≤ u₂ if x ≤ 1/2, |ψ_g| ≤ q₁: by (2.1) and |u₂−∂_xψ_g| ≤ δ₁ ≪ r, and near the wall |u₂−∂_xψ_g| ≤ 𝒦δ(Y_w−y)+C𝓛b ≤ (c/2)(Y_w−y), as C_R is large. Z_max(y) := ∫_r^ydy'/u₂^{min}. Since u₂^{max}−u₂^{min} = 2κ^γ in the long middle part, 0 ≤ Z_max−Z ≤ C₃𝓛 for r ≤ y ≤ Y_w−R₀/64. Put **τ := Z_max(Y_w−R₀/8)+2**.
**Test function.** Fix t ∈ I₀, s := t−τ ∈ [t₁,T₂−C₄𝓛]. j := smooth non-decreasing, 0 on (−∞,0], 1 on [1,∞). For s ≤ s' ≤ t let χ = α₁α₂J_ψJ_xJ_y,
 α₁ = j(Z(y)−s'+θ₁), θ₁ = t+1−Z(Y_w−R₀/4); α₂ = 1−j(Z_max(y)−s'+θ₂), θ₂ = t−Z_max(Y_w−R₀/8) (α₂ := 1 for y ≤ r/8);
 J_ψ = j₋(|ψ_g|/(2q₃)), J_x = j₋(2x), J_y = j(2+2y/r) (0 for y ≤ −r, 1 for y ≥ −r/2).
(1) *At s' = t, χ = 1 on A_O* (there |ψ_g| ≤ 𝒦R₀² ≤ q₃), and supp χ stays in Y_w−y > R₀/64 (c₂^{−1}log 8 > 1).
(2) *At s' = s, supp χ ⊂ {|y| ≤ r, 0 < x < 1/2, |ψ_g| ≤ 2q₃}*, since α₂ ≠ 0 gives Z_max(y) < −1. So ∫ζχ(s) ≤ κ^{1−8γ}+κ^{1−4γ} by (6.7) (x ≤ 8r; s ∈ [t₁,T₂]) and Lemma 3.1 (x ≥ 8r).
(3) α₁ ≠ 0 implies s'−Z(y) < θ₁ = s+3+Z_max(Y_w−R₀/8)−Z(Y_w−R₀/4) ≤ s+C₄𝓛−2 ≤ T₂−2 (this defines C₄). In particular s' ≤ T₂−2 on the part |y| ≤ r of the support (Z(y) ≤ 0 there).
**The derivative.** On 𝒞: ζ_t+u·∇ζ = κΛΘ_in; so (d/ds')∫ζχ = ∫ζ(∂_{s'}+u·∇)χ dz+κ∫_𝒞χΛΘ_indz (u₁ = 0 on x = 0). Factor by factor:
 α₁: j'·(u₂/u₂^{max}−1) ≤ 0 by (3.2). α₂: −j'·(u₂/u₂^{min}−1) ≤ 0; here Z_max(y) ≥ −2, so y ≥ r/8. J_y: on −r ≤ y ≤ −r/2: ∂_xψ_g ≤ −c|y|, u₂ < 0, so ≤ 0.
 J_x: 1/4 ≤ x ≤ 1/2, |ψ_g| ≤ 2q₃, so by (2.2) z is either near the wall, where u₁ > 0 by (2.3): ≤ 0; or |y| ≤ 𝒦q₃ < r, where ζ ≤ κ^{1−4γ} by (3) and Lemma 3.1.
 J_ψ: |u·∇J_ψ| ≤ CK_gδ₁/q₃ ≤ 1 by (3.1), only where q₃ ≤ |ψ_g| ≤ 2q₃. There ζ ≤ κ^{1−4γ}: for |y| ≤ r, x ≥ q₃/(𝒦r) ≥ κ^{3γ}, Lemma 3.1; for y ≥ r Lemma 3.3 (q₂ ≤ q₃, 2q₃ ≤ q₁/4; Y_w−y ≥ q₃/𝒦 ≥ 2κ^{3γ}; and (3)).
So the first integral is ≤ 𝒦κ^{1−4γ}. For the second one: ΛΘ_in = −div∇Λ^{-1}Θ_in, hence ∫_𝒞χΛΘ_in = ∫_𝒞∇χ·∇Λ^{-1}Θ_in+∫_{x=0}χ∂_xΛ^{-1}Θ_indy ≤ C𝓛b(∫|∇χ|dz+𝒦) ≤ 𝒦b by (E2) (∫|∇χ| ≤ 𝒦: each factor changes monotonically from 0 to 1 across a strip). **(The whole production of deficit is ≤ κ𝒦.)** Integrating over [s,t], |t−s| = τ ≤ 𝒦: ∫_{A_O}ζ(t) ≤ ∫ζχ(t) ≤ κ^{1−8γ}+𝒦κ^{1−4γ}+𝒦κ ≤ 2κ^{1−8γ}. ∎
|I₀| ≥ T₂/2 ≥ ½𝓛^{5/2}, I₀ ⊂ [0,T_*].

## 8. The wall; end of the proof of H⁺

**8.1 Coordinates at O = (0,Y_w).** y' := Y_w−y, ϑ(x,y',t) := −Θ_in(x,Y_w−y',t), û(x,y',t) := (u₁,−u₂)(x,Y_w−y',t). With Ψ̂(x,y') := −Ψ(x,Y_w−y'): û = ∇^⊥Ψ̂. ϑ is odd in x and in y'; û is smooth, divergence free, û₁ odd in x and even in y', û₂ even in x and odd in y'; ϑ_t+û·∇ϑ+κΛϑ = 0; |ϑ| ≤ b, and −b ≤ ϑ ≤ 0 on Q∩{|z| < 1} by (K3). **d := 1+ϑ/b = ζ/b.** ‖∇ϑ‖_∞ ≤ κ^{−5}. Λ₀-, 𝓛- and R₀-notation of Statements 7, 8 gets an index: 𝓛₇, R₇, R₈.
For 0 < R' ≤ 1 let E^{R'} := û−∇^⊥N*(ϑ1_{|z|<R'}) (N* on ℝ²). For z ∈ Q the subtracted field is −∫_{Q_{R'}}V(z,z')ϑ(z')dz' = b(∫_{Q_{R'}}V(z,·)−W[d1_{Q_{R'}}](z)), as V = −∇^⊥G; this is the form required in Statements 7 and 8.
**Lemma 8.1.** *Let C_R'𝓛b ≤ R' ≤ κ^{ε/2}, C_R' a large constant. Then for z ∈ Q, |z| ≤ R'/2, t ≤ T_*: E₁^{R'} ≥ 0.9λ_sx−τ₀, E₂^{R'} ≤ −0.9λ_sy'+τ₀, |E^{R'}| ≤ 2λ_s|z|+τ₀ with τ₀ := κ𝒦 ≤ 0.01b.*
Proof. By (K2), Ψ̂ = −ψ̂_e+Λ^{-1}ϑ−Λ^{-1}ρ̂_o near O (hats: argument (x,Y_w−y')). −ψ̂_e = −ψ_g(x,Y_w−y')+O(𝒦δ in C²) = −λ_sxy'+(terms with second derivatives ≤ 𝒦(|z|+δ)), all odd in x and in y'; so its ∇^⊥ is (λ_sx,−λ_sy') up to (𝒦(R'+δ)x, 𝒦(R'+δ)y'). F := Λ^{-1}ϑ−N*(ϑ1_{|z|<R'}) is odd in x and y' and for |z| ≤ R'/2 has second derivatives ≤ Cb∫_{|z'|>R'}|z−z'|^{−3}dz'+𝒦b ≤ C'b/R' ≤ C'/(C_R'𝓛) ≤ 0.01λ_s; so |∂_{y'}F| ≤ 0.01λ_sx, |∂_xF| ≤ 0.01λ_sy'. |∇Λ^{-1}ρ_o| ≤ κ𝒦 by (E2). ∎

**8.2 Cleaning of the wall layer (Statement 7).** 𝓛₇ := 10𝓛, λ := λ_s, X := C_*𝓛₇b/λ_s, R₇ := R₀ = C_R𝓛b. As c ≤ λ_s ≤ C log L, CX ≤ R₇ ≤ e^{𝓛₇}X for large C_R; ‖∇ϑ‖_∞ ≤ κ^{−5} ≤ e^{𝓛₇}b/X; (H1) holds, (H2) is Lemma 8.1 with R' = R₇ (for |z| ≤ R₇/2). The function α of Statement 7 is b^{−1}∫_{A_O}ζ ≤ 2κ^{1−8γ−ε} on I₀ (7.1). Time origin := min I₀ =: t₂. For t ∈ I₀, t ≥ t₂+C₅𝓛², (3.4) with s = t₂ gives, since c₀λ_s(t−t₂)/𝓛₇ ≥ 3𝓛 for C₅ large,
 a(t) = ∫_{0<x,y'<X}d dz ≤ C[κ³𝓛₇R₇²+𝓛₇²·2κ^{1−8γ−ε}+κ𝓛₇³R₇/λ_s+κ^{10/3}X²] ≤ κ^{1−9γ−ε}.

**8.3 The corner (Statement 8).** R₈ := X/2, so Q_{R₈} ⊂ (0,X)². I := I₀∩[t₂+C₅𝓛²,∞); |I| ≥ ¼𝓛^{5/2} ≥ 3R₈/b = 15C_*𝓛/λ_s. Lemma 8.1 with R' = R₈ (R₈ = 5C_*𝓛b/λ_s; the proof needs only C'b/R₈ = C'λ_s/(5C_*𝓛) ≤ 0.01λ_s) gives on Q_{R₈/8}: E₁ ≥ −τ₀, E₂ ≤ τ₀, |E| ≤ E_* := C𝓛b. h₀ := κ^{1−9γ−ε}/R₈ ≥ (κ/b)R₈(1+log⁺(‖∇ϑ‖_∞R₈/b)); Λ₀ = 2+log(R₈/h₀) ≤ C𝓛; K = C(Λ₀+E_*/b)^C ≤ 𝓛^{C}; h₀ ≤ R₈/K; ∫_{Q_{R₈}}d ≤ a(t) ≤ h₀R₈ on I. So there are
 ρ ≤ h₀K^{C log Λ₀} = h₀exp(C(log 𝓛)²) ≤ κ^{1−2ε−10γ} ≤ κ^{1−5ε}
and an interval I' ⊂ I, |I'| ≥ 200Λ₀ρ/b, with û₁(ρ,0,t) ≥ 0.01b for t ∈ I'. Since h₀ ≤ κ^{1−2ε−10γ}, R₈ ≥ κ^{ε}: Λ₀ ≥ (1−3ε−10γ)𝓛 ≥ 0.9𝓛, so **|I'| ≥ 180𝓛ρκ^{−ε} ≥ log(1/κ)·ρκ^{−ε}**.

**8.4 Conclusion.** ℓ := {y = Y_w}, e := (0,1). Θ and u₂ = ∂_xΨ are odd about ℓ: Θ = 0, u·e = 0 on ℓ for all times. For t ∈ I', û₁(0,0,t) = 0 and the mean value theorem give x ∈ (0,ρ) with a := ∂_xu₁(x,Y_w,t) ≥ 0.01b/ρ ≥ 0.01κ^{−1+3ε+10γ} ≥ κ^{−1+6ε}. At z = (x,Y_w): ∂_xu₂ = 0 (u₂ = 0 on ℓ), ∂_yu₁ = 0 (u₁ is even about ℓ), ∂_yu₂ = −a. So ∇u(z,t) is diagonal in the directions (ℓ,e) with the entries (a,−a). I' ⊂ [0,T_*] ⊂ [0,κ^{−ε}]. This is (B); together with 2.3 (alternative (A)) and 2.4 (|Θ₀| ≤ 1, ‖∇Θ₀‖_∞ ≤ 𝒦 ≤ κ^{−5ε}) **H⁺ is proved.** ∎

## 9. What was used, what was checked, what is open

**9.1 Quoted statements (used as given, not re-proved).**
| Quoted | Where | Remark |
|---|---|---|
| Lemma 7.1 (a)–(d) | 2.5, 2.6 | lower bounds for ψ_x, ψ_y are derived in 2.5 |
| Key lemma 1 (b) with (7.6) | 2.6 | for the datum 2.4; ‖∇η₀‖_∞ ≤ 1; window T_* of type 𝒦 |
| Statement 7 | 8.2 | with its free parameter 𝓛 := 10log(1/κ) |
| Statement 8 with ∣I'∣ ≥ 200Λ₀ρ/b | 8.3 | h₀ = κ^{1−9γ−ε}/R₈ |
Not used: Statement 5, Lemmas 7.2, 7.4 (only through Key lemma 1), Key lemma 2. If one of the four quoted statements is changed, only the place in the table is affected.

**9.2 New estimate.** Proposition 6.7: at P the front has deficit ≤ κ^{1−8γ} for t₁ ≤ t ≤ T₂ (Key lemma 2 of the level-2 file has κ^{2/3}b^{4/3}). A trapped dipole of size κ^{1/3} (the obstruction for first-moment arguments) is excluded because 𝒜 compares the front with a linear solution that has the *same* algebraic tail κ/x; the first moment alone does not see the difference between the tail and a dipole.

**9.3 Points that decide the validity (each re-derived twice).**
 1. Identity 6.3. Numerical test (`n165_Hplus_blind_code/check_functional.py`, κ = 0, f not monotone in x, general stream functions): dA/dt = −0.367265 by differences, −0.367270 from T₁+T₂+T₃+𝒫. The same file tests the pointwise inequalities (6.3) for the model of p⁰ in (5.1): for m = 8 and h₁/s from 10^{−3} to 10^{3} all quotients are ≤ 80 (the constants depend on m, i.e. on ε, through the doubling constant 2^{2m+3} of p⁰).
 2. 6.4: the supremum formula (6.1) makes Φ jointly convex in (f,g); hence diffusion with the same jumps for f and g cannot increase 𝒜. The long jumps enter f and g through the same source G_*, which must increase in x (4.2(i)).
 3. 6.6, 𝒫₃: antisymmetry of ∂_yN_s; the remaining term contains ∂_yx_g = O(M|x_g|) and costs only the factor Mb𝓛³/r = κ^{ε−O(γ)}.
 4. Lemma 5.1: Mxp⁰ is a supersolution for g_y because p⁰ is even and non-increasing in |x|.
 5. Order of the constants: ε → γ = ε/200 → m → C, c → C_R → 𝒦's (L, Y_w, T₂, τ, T_*, M) → κ₀. No constant depends on a later one: Y_w is chosen before T_*, and τ depends only on ψ_g, b, γ.

**9.4 Constants.** The proof gives slightly more than H⁺: ‖∇Θ₀‖_∞ ≤ 𝒦 instead of κ^{−5ε}, ρ ≤ κ^{1−2ε−10γ}, a ≥ 0.01κ^ε/ρ ≥ 0.01κ^{−1+3ε+10γ}.

**9.5 Remarks on the statement.** (a) In (B) the number ρ is only bounded from above and is not tied to a or z; read literally, the condition on |I'| could be met by taking ρ very small. The proof gives the meaningful version: the same ρ satisfies a ≥ 0.01κ^ε/ρ and |I'| ≥ 180 log(1/κ)ρκ^{−ε}. (b) Θ(λz,λt) solves (SQG_κ) with the same κ; so the exponents of ‖∇Θ₀‖_∞, a, ρ can be shifted against each other. (c) Nothing is said about the growth of ‖∇Θ‖_∞.

**9.6 Not checked.** The proofs of the quoted statements; no numerical simulation of the full equation was made.

## Log
- 2026-12-30 08:58 PST: skeleton.
- 2026-12-30 09:21 PST: plan saved.
- 2026-12-30 10:17 PST: idea 1a (Wasserstein/impulse functional with a linear reference solution) saved.
- 2026-12-30 10:25 PST: structure 1b saved.
- 2026-12-30 10:34 PST: corrected structure 1c saved (P-layer estimate closes on paper).
- 2026-12-30 10:47 PST: all steps closed on paper; writing out starts
- 2026-12-30 10:47 PST: Section 2.1-2.4 written
- 2026-12-30 10:48 PST: Section 2.2 corrected (E2,E3), 2.5 written
- 2026-12-30 10:49 PST: Sections 2.6, 2.7 written
- 2026-12-30 10:49 PST: Section 3: Lemma 3.1 written, Lemma 3.2 begun
- 2026-12-30 10:50 PST: Section 3 complete (Lemmas 3.1, 3.3)
- 2026-12-30 10:51 PST: Section 4.1 written
- 2026-12-30 10:51 PST: Section 4.2 written, proof of Lemma 4.2 begun
- 2026-12-30 10:52 PST: Lemma 4.2 proved
- 2026-12-30 10:52 PST: Section 5 (reference solution g) written
- 2026-12-30 10:53 PST: Sections 6.1, 6.2 written
- 2026-12-30 10:54 PST: Sections 6.3-6.5 written
- 2026-12-30 10:55 PST: Section 6.6: P4, P3 written
- 2026-12-30 10:55 PST: Section 6 complete: layer at P has deficit <= kappa^{1-8 gamma}
- 2026-12-30 10:57 PST: Section 7 (transport to the wall) written
- 2026-12-30 10:57 PST: Section 8 (wall, conclusion) written: proof complete, checking starts
- 2026-12-30 10:58 PST: small corrections in 3.3 and 6.6
- 2026-12-30 11:02 PST: Section 9 (checks) written; verdict PROVED, level 1; final reading starts
- 2026-12-30 11:03 PST: code: test of (6.3) with the correct model of p0
- 2026-12-30 11:03 PST: final version
