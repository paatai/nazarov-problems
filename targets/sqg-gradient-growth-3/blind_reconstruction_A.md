Curated by Paata Ivanisvili

# Blind reconstruction A: target `sqg-gradient-growth-3` (problem N165)

**Log (Pacific time, 22 December 2026).** 07:54 start; read: the rules and `blind_statements_A.md` (md5 dad8ef62fc83a5322bc945d04099027b), nothing else. 08:39 proof plan for A and B complete. 08:44–08:49 Sections 1–9 written (level 1, before any hint was opened).

## 0. Verdicts

| Statement | Verdict | Level |
|---|---|---|
| A | **VALID**; the proof gives every exponent a < 3/5 (claimed: a < 4/7) | 1 |
| B | **VALID**; the proof gives every η ∈ (0,1/10) (claimed: η < 1/14) | 1 |
| C | not opened yet | – |

**Route.** Base flow: a steady state θ̄ = F(ψ̄) of the inviscid equation close to 2(cos x₁ − cos x₂), with F(s) ~ s³ near 0, so θ̄ is negligible near the separatrices. An energy–Casimir functional gives L²-stability. Perturbation: a short strip w₀ of width and height a on the unstable manifold ℓ of a hyperbolic point, odd with respect to ℓ. Suppose that ‖∇θ‖_∞ ≤ K. Then the material near the separatrices carries only w. The first moment ∫_{x>0} x w dz (x = distance from ℓ) decays like e^{−2t}, because the self-interaction of w drops out exactly (∂_yΛ^{-1} is antisymmetric). On the other hand, a topological argument and the bound K give ∫ x w ≥ c a³/K². For large times this is a contradiction. No control of the shape of the filament is needed.

## 1. B implies A

Let θ be as in B, M = C/κ and Θ(x,t) = κ^{-1}θ(x,t/κ). Then Θ solves (E_1), ‖Θ₀‖_∞ ≤ M, Θ₀ is not constant, and
sup_t‖∇Θ(t)‖_∞/‖∇Θ₀‖_∞ ≥ cκ^{−1/2−η}/C = c′M^{1/2+η}.
So G_𝕋(M) ≥ c′M^{1/2+η} for M ≥ C/κ₀. As Θ₀ has mean zero, Fact (2) gives G_ℝ(M) ≥ c′M^{1/2+η}, too. If a ≤ 1/2, use any admissible η.

## 2. Setting

**Coordinates.** Rotate by 45°: x = (x₁+x₂)/√2, y = (x₂−x₁)/√2. Functions on 𝕋² are the functions on ℝ² with the periods Γ = ℤ(W,W)+ℤ(W,−W), W = √2π. The equation is invariant under rotations. Let 𝒳 be the class of Γ-periodic functions that are odd in x. If θ solves (E_κ), so does −θ(−x,y); hence 𝒳 is preserved. Functions in 𝒳 have mean zero, vanish on the closed line ℓ = {x = 0}, and u₁ = 0 on ℓ. The eigenfunctions of Λ with |k| = 1 in 𝒳 are
S₁ = 2 sin(x/√2) sin(y/√2) = cos x₁ − cos x₂ and T₁ = 2 sin(x/√2) cos(y/√2) = sin x₁ + sin x₂;
all other frequencies in 𝒳 have |k| ≥ √2.

**Kernels.** Λ^{-1} has the kernel 1/(2π|ζ|) + smooth. So u₁[g] = −∂_yΛ^{-1}g has the kernel k₁(ζ) = ϖ(|ζ|)ζ₂/(2π|ζ|³) + s₁(ζ), where ϖ is a cut-off that is nonincreasing, and s₁ is smooth, odd, and even in ζ₁. u₂[g] = ∂_xΛ^{-1}g has the kernel −ζ₁/(2π|ζ|³) + smooth. For smooth g, Λg(z) = ∫J(z−z′)(g(z)−g(z′))dz′ (principal value) with J ≥ 0, J ~ c|ζ|^{-3} at 0.

**Comparison (CP).** Let g be a smooth solution of g_t + V·∇g + κ′(z)𝓛g + αg = f with κ′, α ≥ 0, 𝓛 = Λ or a truncation of Λ (kernel J·1_{|ζ|≤ρ}). Let b = min_i b_i with C² functions b_i, g ≤ b at t = 0 and outside an open set 𝒰, and in 𝒰, wherever b_i = b, ∂_tb_i + V·∇b_i + κ′𝓛b_i + αb_i ≥ f. Then g ≤ b. (Add ς(1+t), look at the first zero of b+ς(1+t)−g; there b_i−g has a global minimum, since b ≤ b_i.)

**Constants.** ℒ = log(1/κ). C, c > 0 depend only on k, δ (Section 4) and on the numbers σ, L₁, h₀ chosen from them, not on κ. "κ is small" depends on the same numbers.

## 3. The steady state

Fix an odd f ∈ C^∞(ℝ), f′(s) = s² for |s| ≤ ½, f′ nondecreasing on [0,1], f′ = 1 on [1,∞). Let F_σ(s) = σf(s/σ). So |F_σ(s)−s| ≤ σ, and F_σ(s)−s is constant on [σ,∞).

**Lemma 1.** For every δ > 0 there are σ ∈ (0,1), ϑ ∈ (1−δ,1+δ) and ψ̄ ∈ C^∞, Γ-periodic, odd in x and odd in y, such that with F = ϑF_σ, θ̄ = F(ψ̄):
(a) Λψ̄ = θ̄; so ū = ∇^⊥ψ̄ satisfies ū·∇θ̄ = 0, and θ̄ is a steady state of (E_0);
(b) ψ̄ = 2S₁+φ, φ ⊥ S₁, ‖φ‖_{H¹}+‖φ‖_∞ ≤ δ;
(c) |∂_x∂_yψ̄(0,y) − 2cos(y/√2)| ≤ δ for all y.

*Proof.* Work in functions odd in x and y; there the only eigenfunction with |k| = 1 is S₁, and (Λ−1)^{-1} is bounded L²→H¹ and W^{1,p}→W^{2,p} on S₁^⊥. We need (Λ−1)φ = P^⊥N, N = ϑF_σ(ψ)−ψ, ψ = 2S₁+φ, with ϑ = ⟨ψ,S₁⟩/⟨F_σ(ψ),S₁⟩ = 1+O(σ). Since |N| ≤ Cσ(1+|ψ|), the map 𝒯φ = (Λ−1)^{-1}P^⊥N maps the ball {‖φ‖_{L⁴} ≤ C₀σ} to itself. It is a contraction: F_σ−id is constant on [σ,∞) and on (−∞,−σ]. So for φ, φ′ in the ball, (F_σ−id)(ψ)−(F_σ−id)(ψ′) vanishes outside Z = {min(|ψ|,|ψ′|) ≤ σ or ψψ′ < 0}, and it is at most |φ−φ′| (F_σ−id has derivatives in [−1,0]). Z is contained in {|S₁| ≤ √σ} ∪ {|φ| ≥ ½√σ} ∪ {|φ′| ≥ ½√σ} for small σ, so |Z| ≤ C√σ log(1/σ). Hence |ϑ−ϑ′| ≤ C|Z|^{3/4}‖φ−φ′‖_{L⁴} and ‖N−N′‖_{L²} ≤ C(σ+|Z|^{1/4})‖φ−φ′‖_{L⁴}. As H¹ ⊂ L⁴, there is a fixed point. Bootstrapping in Λψ̄ = ϑF_σ(ψ̄) gives ψ̄ ∈ C^∞. Next ‖N‖_{L^p} ≤ C_pσ gives ‖φ‖_{W^{1,p}} ≤ C_pσ, and ∇N = (F′(ψ̄)−1)∇ψ̄ with |F′(ψ̄)−1| ≤ Cσ+C·1_{|ψ̄|≤σ} gives ‖φ‖_{W^{2,4}} ≤ C‖N‖_{W^{1,4}} → 0 as σ → 0. This proves (b) and ‖φ‖_{C^{1,1/2}} → 0.
(c) Let q̄ = θ̄−2S₁ = Λφ. Then ∂_xφ(0,y) = ∫[x′/(2π|z′−(0,y)|³)+smooth]q̄(z′)dz′, so ∂_y∂_xφ(0,y) is the same integral with ∂_yq̄ = (F′(ψ̄)−1)∂_yψ̄+∂_yφ. As ∂_yψ̄ and ∂_yφ vanish on ℓ, |∂_yψ̄| ≤ C|x|^{1/2} and |∂_yφ| ≤ C‖φ‖_{C^{1,1/2}}|x|^{1/2}. So |∂_x∂_yφ(0,y)| ≤ C∫(σ+1_{|ψ̄|≤σ}+‖φ‖_{C^{1,1/2}})(1+|z′−(0,y)|^{−3/2})dz′, and by Hölder's inequality (|ζ|^{−3/2} ∈ L^{5/4}) this tends to 0 as σ → 0. Finally ∂_x∂_y(2S₁) = 2cos(y/√2) on ℓ. ∎

*Properties of F used below:* F is odd, smooth, strictly increasing, c min(1,s²) ≤ F′(s) ≤ C min(1,s²), F′ ≤ ϑ, |F″(s)| ≤ C min(1,|s|).

**Geometry near ℓ.** Fix δ, then σ. ψ̄ is smooth and vanishes on ℓ and on {y = 0}. So there are L₁, h₀ ∈ (0,1/10) with
(3.1) ū₁ = −∂_yψ̄ satisfies |ū₁| ≤ (2+2δ)|x| for |x| ≤ h₀ and all y, and ū₁ sgn x ≤ −(2−2δ)|x| for |x| ≤ h₀, |y| ≤ 3L₁;
(3.2) ū₂ = ∂_xψ̄ satisfies (2−2δ)|y| ≤ ū₂ sgn y ≤ (2+2δ)|y| for |x| ≤ h₀, |y| ≤ 3L₁; and |ψ̄| ≤ C|x|.
(Mean value theorem for ∂_x∂_yψ̄, which is within 2δ of 2cos(y/√2) for small |x|.)

## 4. Data, parameters, hypothesis, L²-stability

Let k ∈ [4/3,3/2), 0 < δ ≤ (3−2k)/100, and
a = κ^{(1−3δ)/(1+k)}, K = a^{−k} = aκ^{−1+3δ}, ℓ_y = a^{1−δ}, x_c = aℒ³.
So κ ≤ a^{7/3} and a^{5/2} ≤ κ^{1−3δ}. Let g₀ ∈ C_c^∞ be odd with support in [−2,2], 0 ≤ g₀ ≤ 1 on (0,∞), g₀(1) = 1, and k₀ ∈ C_c^∞ even, 0 ≤ k₀ ≤ 1, k₀ = 1 on [−1,1], support in [−2,2]. Put
w₀ = a g₀(x/a)k₀(y/ℓ_y) (periodised), θ₀ = θ̄+w₀.
Then θ₀ ∈ 𝒳∩C^∞ and ‖θ₀‖_∞+‖∇θ₀‖_∞ ≤ C. Let t_f be given by e^{(2+4δ)t_f} = L₁h₀/(16ℓ_yx_c). Then t_f ≤ log(1/a) ≤ ½ℒ, and e^{−(2+4δ)t_f} ≤ a^{2−2δ}. We assume
**(H)** ‖∇θ(t)‖_∞ ≤ K for 0 ≤ t ≤ t_f,
and derive a contradiction for small κ. All times below are in [0,t_f].

**Moving frame.** As long as the |k| = 1 part of θ is not 0, it equals (2+α)S₁(x,y−y₀(t)) with smooth y₀, α and 2+α > 0. Put Θ(x,y,t) = θ(x,y+y₀(t),t), r = Θ−θ̄, U = u[Θ]−y₀′e₂. Then Θ_t+U·∇Θ+κΛΘ = 0, ⟨Θ,T₁⟩ = 0, r = αS₁+r_>, where r_> has only frequencies ≥ √2.

**Lemma 2.** Under (H), ‖r(t)‖₂ ≤ ε := a^{31/20} and |y₀′| ≤ Cε on [0,t_f].

*Proof.* Let γ = F^{-1}, G(s) = ∫₀^sγ, 𝓙(θ) = ∫G(θ)−½⟨θ,Λ^{-1}θ⟩. G is C¹ and convex. 𝓙 is translation invariant and conserved by (E_0).
*(i) Coercivity.* Write γ(Θ) = ψ̄+h, so r = F(ψ̄+h)−F(ψ̄), |r| ≤ ϑ|h|, |h| ≤ C. Let 𝓑 = ∫[G(Θ)−G(θ̄)−ψ̄r] = ∫∫₀^{h}τF′(ψ̄+τ)dτ. As γ′ ≥ 1/ϑ, 𝓑 ≥ ‖r‖₂²/(2ϑ). As ∫₀^hτ(ψ̄+τ)²dτ ≥ h⁴/36, 𝓑 ≥ c∫h⁴. Since γ(θ̄) = ψ̄ = Λ^{-1}θ̄, 𝓙(Θ)−𝓙(θ̄) = 𝓑−½⟨r,Λ^{-1}r⟩ ≥ 𝓑−½α²‖S₁‖²−‖r_>‖²/(2√2). For δ small and a fixed small c₁ > 0, (1−c₁)/(2ϑ) > 1/(2√2), and so
(4.1) c₁𝓑 ≤ 𝓙(Θ)−𝓙(θ̄)+Cα².
*(ii) α.* ‖Θ‖²−‖θ̄‖² = 4α‖S₁‖²+2⟨Λφ,r_>⟩+‖r‖², since θ̄ = 2S₁+Λφ, and ‖Λφ‖₂ ≤ δ. Hence α² ≤ C(‖Θ‖²−‖θ̄‖²)²+Cδ²𝓑+C𝓑².
*(iii) Initial values.* γ is ⅓-Hölder, so 𝓙(θ₀)−𝓙(θ̄) ≤ C∫|w₀|^{4/3} ≤ Ca^{10/3−δ}. On the support of w₀ |θ̄| ≤ C(aℓ_y)³, so |‖θ₀‖²−‖θ̄‖²| ≤ Ca^{4−δ}.
*(iv) Dissipation.* d‖θ‖²/dt = −2κ‖θ‖²_{Ḣ^{1/2}}, and by (H) ‖θ‖²_{Ḣ^{1/2}} ≤ C+C‖r‖₂‖∇r‖₂ ≤ C+CK𝓑^{1/2}. Next d𝓙/dt = −κ𝓓, 𝓓 = ∫γ(θ)Λθ−‖θ‖². With Λψ̄ = θ̄,
𝓓 = ∫hΛθ̄−∫θ̄r+∫hΛr−‖r‖².
Claim: ∫hΛr ≥ −C‖h‖₁. We have ∫hΛr = ½∬(h−h′)(r−r′)J(z−z′) (primes: values at z′). Pairs with |z−z′| ≥ 1 contribute at least −C‖h‖₁. For |z−z′| ≤ 1 let 𝓡(p,h) = F(p+h)−F(p). Then (h−h′)(r−r′) = (h−h′)[𝓡(ψ̄,h)−𝓡(ψ̄,h′)]+(h−h′)[𝓡(ψ̄,h′)−𝓡(ψ̄′,h′)]. The first term is (h−h′)² times the mean of F′ over an interval of length |h−h′|, hence ≥ c(h−h′)⁴. The second one is at most C|h−h′||h′||z−z′| in modulus, hence ≥ −c(h−h′)⁴−C|h′|^{4/3}|z−z′|^{4/3}. As |ζ|^{4/3−3} is integrable at 0 in the plane, the claim follows (|h| ≤ C). So 𝓓 ≥ −C‖h‖₁ ≥ −C𝓑^{1/4}, and d𝓙/dt ≤ Cκ𝓑^{1/4}.
*(v) End.* Let 𝓑* = sup_{s≤t}𝓑(s). As κK ≤ a, (4.1) and (ii)–(iv) give, while 𝓑* is below a small constant, 𝓑* ≤ C[a^{10/3−δ}+κℒ𝓑*^{1/4}+κ²ℒ²], so 𝓑* ≤ C[a^{10/3−δ}+(κℒ)^{4/3}] ≤ a^{31/10}/C (κ ≤ a^{7/3}, 28/9 > 31/10). By continuity this holds on [0,t_f], and |α| < 1. Finally, ⟨Θ,T₁⟩ = 0 gives y₀′∫Θ∂_yT₁ = ∫Θu[Θ]·∇T₁. Here |∫Θ∂_yT₁| ≥ c, and ∫θ̄ū·∇T₁ = 0, so |y₀′| ≤ C‖r‖₂. ∎

At t = 0, |y₀(0)| ≤ C‖w₀‖₁ ≤ a². This shift is included tacitly below.

## 5. Velocity near the separatrices; the passive scalar Σ

By (H) and Lemma 2, ‖r‖_∞ ≤ C(ε(K+C))^{1/2} ≤ μ₀ := a^{1/50} (a function with gradient ≤ K′ and maximum m has L²-norm ≥ cm²/K′; εK ≤ a^{1/20}). Write Θ = Σ+w with
Σ_t+U·∇Σ+κΛΣ = 0, w_t+U·∇w+κΛw = 0, w(0) = w₀. So |w| ≤ a. Let μ = ℒ⁴μ₀ and V(s) = C₃ℒ(a+s²μℒ).

**Lemma 3.** If C₃ is large, then for all z and t
(5.1) |U−ū|(z,t)·(1+‖∇ψ̄‖_∞) ≤ V(|ψ̄(z)|),
(5.2) |Σ−θ̄|(z,t) ≤ C(|ψ̄(z)|+D)²D+Cκℒ, D = Cℒ²(a+ψ̄(z)²μℒ).

*Proof.* At t = 0 (5.1) holds with a strict inequality. Let it hold on [0,t₀].
*Barrier.* Let X(s,t) solve X_t = V(X), X(s,0) = s (V even). Then X_t = V(s)X_s, and X_s = exp∫V′(X) is close to 1, X_ss is bounded, 0 ≤ X−s ≤ Cℒ²(a+s²μℒ), since V′ ≤ Cμℒ² and μℒ^C → 0. For b = F(X(ψ̄(z)+a²,t))+C₂κt we get b_t+U·∇b+κΛb ≥ F′(X)(X_t−X_sV)−Cκ+C₂κ ≥ 0, because |(U−ū)·∇ψ̄| ≤ V and F∘X∘ψ̄ is bounded in W^{2,∞}. (The shift a² covers y₀(0).) By (CP) Σ ≤ b, and in the same way from below. As F′(s) ≤ Cs², this is (5.2).
*Velocity.* Let s = |ψ̄(z)| and ρ₂ = ε/a ≤ a^{11/20}. In u[r](z) the part |z−z′| ≥ ρ₂ is at most C‖r‖₂/ρ₂ = Ca; the part |z−z′| ≤ κ is at most CKκ ≤ Ca by (H); the rest is at most Cℒ·sup{|r(z′)|: |z−z′| ≤ ρ₂}. Moreover |y₀′| ≤ Cε ≤ a. For s ≥ ℒ^{−2} use |r| ≤ μ₀: the sum is ≤ Cℒμ₀, which is much smaller than V(s) ≥ C₃ℒ²μ₀. For s ≤ ℒ^{−2} use |r| ≤ a+|Σ−θ̄| and (5.2) on the ball, where |ψ̄| ≤ s+Cρ₂ and ρ₂²μℒ ≤ a: |Σ−θ̄| ≤ Cℒ^{−4}·C₃ℒ²(a+s²μℒ)+Cκℒ. So the sum is ≤ Cℒa+CC₃ℒ^{−1}(a+s²μℒ) < ½V(s). Hence (5.1) holds with a strict inequality at t₀, and t₀ = t_f. ∎

**Consequences.** By |ψ̄| ≤ C|x|, for |x| ≤ h₀ we have |U−ū| ≤ Cℒ(a+x²μℒ). So |U−ū| ≤ Cℒa for |x| ≤ 4x_c, and |U−ū| ≤ δ|x| for x_c ≤ |x| ≤ h₀. With (3.1), (3.2):
(5.3) |U₁| ≤ (2+3δ)|x| for x_c ≤ |x| ≤ h₀, all y; U₁ sgn x ≤ −(2−3δ)|x| for x_c ≤ |x| ≤ h₀, |y| ≤ 3L₁;
(5.4) (2−3δ)|y| ≤ U₂ sgn y ≤ (2+3δ)|y| for |x| ≤ 2x_c, ℓ_y ≤ |y| ≤ 3L₁.
Also U₁ = 0 on ℓ.

## 6. Where w is

Let w = w⁺−w⁻, where w^± solve the equation of w with the initial data w₀⁺ = w₀1_{x>0} (near P₁ = 0) and w₀⁻(x,y) = w₀⁺(−x,y). So 0 ≤ w^± ≤ a and w⁻(x,y) = w⁺(−x,y).

**Lemma 4.** Let τ₀ = C₄κ. For all t ∈ [0,t_f], w^± ≤ τ₀ on {|x| ≥ h₀/4} (that is, at distance ≥ h₀/4 from ℓ), and on {2x_c ≤ |x| ≤ h₀/4, |y| ≤ 2L₁}.

*Proof.* Let ζ ∈ C^∞(ℝ) be nonincreasing, ζ = 1 on (−∞,1], ζ = 0 on [2,∞). All barriers contain the term C₄(κ/ℒ)t, which compensates κ|Λ(aζ(…))| ≤ Cκa/x_c = Cκℒ^{−3}.
*Stage I.* Let Υ(t) = 2ℓ_ye^{(2+4δ)t} and Υ(t₁) = L₁. For t ≤ t₁ let b = a min{ζ(|x|/x_c), ζ(|y|/Υ)}+C₄(κ/ℒ)t. Where the first term is active and not constant, x_c ≤ |x| ≤ 2x_c and |y| ≤ 2Υ ≤ 2L₁, so U₁∂_xζ(|x|/x_c) ≥ 0 by (5.3). Where the second one is active, |x| ≤ 2x_c, and ∂_tζ(|y|/Υ)+U₂∂_yζ(|y|/Υ) = |ζ′|Υ^{-1}(|y|Υ′/Υ−U₂sgn y) ≥ 0 by (5.4). So (CP) gives w^± ≤ b.
*Stage II.* For t₁ ≤ t ≤ t_f let ξ(t) = x_ce^{(2+4δ)(t−t₁)} and b = aζ(|x|/ξ)+C₄(κ/ℒ)t (as a function of the distance from ℓ). By the choice of t_f, ξ(t_f) = h₀/8. For ξ ≤ |x| ≤ 2ξ ≤ h₀/4 and all y, |U₁| ≤ (2+3δ)|x| ≤ |x|ξ′/ξ, so b is a supersolution. This gives the first statement.
*Near P₁.* On {|x| < h₀/4, |y| < 3L₁} compare with b = a[ζ(|x|/x_c)+1−ζ(|y|/L₁−1)]+2τ₀-type term. Outside this set b ≥ w^±: for |x| ≥ h₀/4 by the first statement, for |y| ≥ 3L₁ because the second function is 1. Inside, U₁∂_xζ(|x|/x_c) ≥ 0 and −U₂∂_yζ(|y|/L₁−1) ≥ 0 (inflow in x, outflow in y). For |x| ≥ 2x_c, |y| ≤ 2L₁ both functions vanish. ∎

## 7. The copy w₁

Let M = 20ℒ/L₁², ρ = 1/M. Let Λ^{(ρ)} be the operator with the kernel c|ζ|^{−3}1_{|ζ|≤ρ}, normalised so that Λ−Λ^{(ρ)} has a kernel bounded by C/ρ in L¹. Let ω₂(|x|) be a smooth cut-off, 1 for |x| ≤ h₀/3 and 0 for |x| ≥ h₀/2. Let α ≥ 0 be smooth, even in x, supported in the union 𝒢 of the two sets of Lemma 4, with α = κ^{−20} on {h₀/3.5 ≤ |x|} ∪ {3x_c ≤ |x| ≤ h₀/3.5, |y| ≤ 1.9L₁}. Let w₁ = w₁⁺−w₁⁻, where w₁^± solve
∂_tw₁^±+ω₂U·∇w₁^±+κω₂Λ^{(ρ)}w₁^±+αw₁^± = 0, w₁^±(0) = w₀^±.
(This linear problem is well posed in H^s; [Λ^{1/2},ω₂]Λ^{1/2} is bounded.) Let w₂ = w−w₁.

**Lemma 5.** (a) w₁ is odd in x, |w₁| ≤ a, w₁ = 0 for |x| ≥ h₀/2, and w₁ ≥ 0 for 0 < x < h₀/2. (b) |w₁^±| ≤ κ^{18} for |x| ≥ h₀/3.2, and for 4x_c ≤ |x| ≤ h₀/3.2, |y| ≤ 1.8L₁. (c) |w₂| ≤ Cκ.

*Proof.* (a) For |x| ≥ h₀/2 the equation is ∂_tw₁ = −αw₁. For the sign use the comparison principle on {0 < x < h₀/2}: for functions g odd in x that vanish for |x| ≥ h₀/2, Λ^{(ρ)}g(z) = ∫_{x′>0}(g(z)−g(z′))(j_−−j_+)dz′+2g(z)∫_{x′>0}j_+dz′ with j_∓ = c|z−z′_∓|^{−3}1_{|z−z′_∓|≤ρ}, z′_− = z′, z′_+ = (−x′,y′); and j_− ≥ j_+ as |z−z′| ≤ |z−z′_+|.
(b) In {α = κ^{−20}} compare w₁^± with aυ+κ^{18}, where υ is a cut-off that is 1 where α ≠ κ^{−20}, 0 on the sets in (b), with derivatives ≤ C/x_c, C/x_c²: α·κ^{18} = κ^{−2} dominates a(C+Cκ)/x_c².
(c) On {|x| ≥ h₀/3.5} |w₂^±| ≤ τ₀+κ^{18} by Lemma 4 and (b). In {|x| < h₀/3.5} ω₂ = 1, and w₂^± = w^±−w₁^± solves ∂_tw₂^±+U·∇w₂^±+κΛw₂^± = αw₁^±−κ(Λ−Λ^{(ρ)})w₁^±, where the last term is at most CκaM. *Lower bound:* αw₁^± ≥ 0. *Upper bound:* at a maximum point with α > 0 we have w₂^± ≤ w^± ≤ τ₀, because α > 0 only in 𝒢 and w₁^± ≥ 0; at a maximum point with α = 0 the maximum grows at most with the speed CκaM. ∎

## 8. The first moment: upper bound

Let φ ∈ C_c^∞(−h₀/4,h₀/4) be odd, φ(x) = x for |x| ≤ h₀/8, φ ≥ 0 for x > 0. Let χ(y) = e^{−My²}η(y), η an even cut-off, nonincreasing in |y|, η = 1 for |y| ≤ 1.5L₁, 0 for |y| ≥ 1.7L₁. For |y| ≥ 1.5L₁, χ and its derivatives are ≤ κ^{40}. Let
Q(t) = ∫_{x>0}φ(x)χ(y)w₁(z,t)dz ≥ 0.

**Lemma 6.** Q(t_f) ≤ C(a^{6−20δ}+κ^{2−4δ}a).

*Proof.* On the support of φχ, ω₂ = 1. So
Q′ = ∫_{x>0}w₁(U₁φ′χ+U₂φχ′)−κ∫_{x>0}w₁Λ^{(ρ)}(φχ)−∫_{x>0}αφχw₁.
The last term is ≤ 0. By Lemma 5(b) the region x ≥ 4x_c contributes O(κ^{16}) to every term, and so does |y| ≥ 1.5L₁. So we may put φ = x, φ′ = 1.
*(1) ū₁:* ∫w₁χū₁ ≤ −(2−2δ)Q.
*(2) U₂:* χ′ = −2Myχ and yU₂ ≥ (2−2δ)y²−Cℒa|y| for x ≤ 4x_c, so xχ′U₂ ≤ 2Mxχ(Cℒa|y|−(2−2δ)y²) ≤ CMℒ²a²xχ. The contribution is ≤ δQ.
*(3) Dissipation:* for |x| ≤ 4x_c, Λ^{(ρ)}(xχ) = c x∫_{|ζ|≤ρ}(χ(y)−χ(y+ζ₂))|ζ|^{−3}dζ (the term with ζ₁ cancels), and |χ″| ≤ CM²χ(y) within the distance ρ = 1/M of y. So |Λ^{(ρ)}(xχ)| ≤ CMxχ, and the contribution is ≤ CκMQ ≤ δQ.
*(4) u₁[w₁]:* let Ψ = φ′χ, even in x. As k₁ is odd, ∫_{𝕋²}Ψw₁u₁[w₁] = ½∬(Ψ(z)−Ψ(z′))k₁(z−z′)w₁w₁′. So ∫_{x>0}w₁Ψu₁[w₁] = ½∬_{x,x′>0}(Ψ−Ψ′)w₁w₁′[k₁(z−z′)−k₁(z−z′_+)]dzdz′. The smooth part s₁ is even in ζ₁, so its bracket is O(x) and O(x′); it contributes ≤ CaQ+O(κ^{16}). In the singular part the bracket is (y−y′)/(2π) times a number in [0, |z−z′|^{−3}−|z−z′_+|^{−3}] (ϖ(s)s^{−3} is decreasing). By symmetry let χ(y′) ≤ χ(y). Then χ(y)−χ(y′) ≤ χ(y)min(1,CM|y−y′|), since log χ(y)−log χ(y′) = M(y′²−y²) for |y|, |y′| ≤ 1.5L₁. With B(s) = ∫_{|η|≤1}min(1,CM|η|)|η|(s²+η²)^{−3/2}dη, which is decreasing in s and ≤ CM log(2+1/s),
∫_{0<x′<h₀}[B(|x−x′|)−B(x+x′)]dx′ ≤ ∫_{−x}^{x}B(|s|)ds ≤ CMx log(2+1/x).
As |w₁′| ≤ a, the contribution is ≤ CaMℒQ+κ^{10} ≤ δQ+κ^{10} (points with x ≤ κ^{20} contribute at most κ^{10}).
*(5) The rest of the velocity.* U₁−ū₁−u₁[w₁] = u₁[w₂]+u₁[q], q = Σ−θ̄. Let ρ₃ = a^{1−δ} and q = q_n+q_f, q_n = q·1{|x′| ≤ ρ₃, |y′| ≤ 3L₁}. By (5.2) |q_n| ≤ Cρ₃³+Cκℒ ≤ κ^{1−δ}, because a^{3−3δ} ≤ κ^{1−δ}. For z with |x| ≤ 4x_c, |y| ≤ 1.5L₁, by (5.2) and Lemma 2,
|∇u[q_f](z)| ≤ C∫_{ρ₃}^{c}sup_{y′}|q(x′,y′)|dx′/x′²+C(‖r‖₂+‖w‖₂) ≤ C∫_{ρ₃}^c[(x′²+D²)D+κℒ]dx′/x′²+Ca ≤ δ,
with D ≤ Cℒ²(a+x′²μℒ). As q_f is odd, |u₁[q_f]| ≤ δ|x|. So q_f contributes ≤ δQ. For w₂ and q_n we use that the Riesz transforms are bounded on L^p: for every p < ∞ the contribution is at most C_pκ^{1−δ}‖χw₁‖_{L^{p′}(x>0)} ≤ C_pκ^{1−δ}a^{1/p}(∫_{x>0}χw₁)^{1−1/p}. Moreover, as 0 ≤ w₁ ≤ a, ∫w₁dx ≤ (2a∫xw₁dx)^{1/2} for each y, hence ∫_{x>0}χw₁ ≤ C(aQ)^{1/2}+κ^{16}.
*Sum.* Q′ ≤ −(2−7δ)Q+C_pκ^{1−δ}a^{1/p+β}Q^β+κ^{7}, β = (1−1/p)/2. For Z = Q+κ^{6} this gives Z′ ≤ −(2−7δ)Z+C_pκ^{1−δ}a^{1/p+β}Z^β (the constants of size κ^{6} are absorbed, as κ^{6(1−β)} ≤ κ^{3}). Then Z^{1−β} satisfies a linear inequality, and
Z(t) ≤ C_p[e^{−(2−7δ)t}Z(0)+(κ^{1−δ}a^{1/p+β})^{1/(1−β)}], (κ^{1−δ}a^{1/p+β})^{1/(1−β)} = κ^{2(1−δ)p/(p+1)}a ≤ κ^{2−4δ}a for large p.
Finally Q(0) ≤ Ca³ℓ_y = Ca^{4−δ} and e^{−(2−7δ)t_f} ≤ (a^{2−2δ})^{(2−7δ)/(2+4δ)} ≤ a^{2−14δ}. (κ^{6} is smaller than both terms.) ∎

## 9. The first moment: lower bound, and the end of the proof

**Lemma 7.** Under (H), ‖κΛθ(t)‖_∞ ≤ CκKℒ on [0,t_f].

*Proof.* Let Y = ‖θ‖²_{Ḣ⁴}. By the Kato–Ponce commutator estimate and the logarithmic bound ‖∇u‖_∞ ≤ C(1+‖∇θ‖_∞)log(2+Y), Y′ ≤ CK log(2+Y)Y−2κ‖θ‖²_{Ḣ^{9/2}}, and by interpolation ‖θ‖²_{Ḣ^{9/2}} ≥ Y^{7/6}‖θ‖_{Ḣ¹}^{−1/3} ≥ cK^{−1/3}Y^{7/6}. So Y′ < 0 if Y ≥ κ^{−C}, with a suitable C, and Y(0) ≤ κ^{−C}. Hence ‖D²θ‖_∞ ≤ κ^{−C}. In Λθ(z) = ∫J(ζ)(θ(z)−θ(z+ζ))dζ use the second derivatives for |ζ| ≤ κ^{C} and (H) for the other ζ. ∎

**Lemma 8.** Q(t_f) ≥ c ℒ^{−1/2}a³K^{−2}.

*Proof.* Let L₂ = M^{−1/2}. Follow the points z_s(0) = (a,sℓ_y), −1 ≤ s ≤ 1, with the velocity U. While |y| ≤ L₂, they stay in 0 < x < 2x_c by (5.3) and U₁ = 0 on ℓ. At |y| = L₂ the velocity U₂ points outwards by (5.4), and z_{±1} leave {|y| ≤ L₂} before t_f, z₁ through y = L₂ and z_{−1} through y = −L₂, since |y| grows at least like e^{(2−3δ)t} for |y| ≥ ℓ_y and log(L₂/ℓ_y)/(2−3δ) < t_f. So the sets I_± of the parameters s for which z_s has crossed y = ±L₂ (strictly) before the time t_f are open, disjoint and not empty. Let s₁ < s₂ be such that [s₁,s₂] does not meet I_+∪I_−, s₁ is a limit of points of one of these sets and s₂ of the other one. Then z_s(t) ∈ {|y| ≤ L₂, 0 < x ≤ 2x_c} for s ∈ [s₁,s₂], t ≤ t_f, and y(z_{s₁}(t_f)) = ∓L₂, y(z_{s₂}(t_f)) = ±L₂. By continuity, for every |y| ≤ L₂ there is an s ∈ [s₁,s₂] with z_s(t_f) = (X,y), 0 < X ≤ 2x_c. Along these curves dΘ/dt = −κΛΘ, so by Lemma 7
Θ(X,y,t_f) ≥ a−|θ̄(a,sℓ_y)|−CκKℒ² ≥ a/2, since κK = aκ^{3δ}.
As Θ = 0 on ℓ and |∇Θ| ≤ K, we get X ≥ a/(2K), and Θ ≥ a/4 on the interval [X−a/(4K),X], which is contained in {x ≥ a/(4K)}. There w₁ = Θ−Σ−w₂ ≥ a/4−C(aℒ^C)³−Cκℒ ≥ a/8 by (5.2) and Lemma 5(c). As w₁ ≥ 0 and χ ≥ e^{−1} for |y| ≤ L₂, Q(t_f) ≥ cL₂·a·(a/K)². ∎

**Conclusion.** Lemmas 6 and 8 give cℒ^{−1/2}a³K^{−2} ≤ C(a^{6−20δ}+κ^{2−4δ}a). But a³K^{−2} = a^{3+2k} with 3+2k ≤ 6−100δ, and a³K^{−2} = aκ^{2−6δ}. So both terms on the right are smaller than the left side by a power of κ. This is a contradiction for small κ. So (H) is false:
sup_{0≤t≤ℒ}‖∇θ(t)‖_∞ > K = κ^{−k(1−3δ)/(1+k)}.
As k ↑ 3/2 and δ ↓ 0 the exponent tends to 3/5. So **B holds for every η < 1/10, and A for every a < 3/5.** The data depend on κ only through w₀; ‖θ₀‖_∞, ‖∇θ₀‖_∞ ≤ C, and θ₀ has mean zero because it is odd. ∎

## 10. Statement C

(To be written after the second file is opened.)
