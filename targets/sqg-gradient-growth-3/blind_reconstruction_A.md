Curated by Paata Ivanisvili

# Blind reconstruction A: target `sqg-gradient-growth-3` (problem N165)

**Log (Pacific time, 22 December 2026).** 07:54 start; read: the rules and `blind_statements_A.md` (md5 dad8ef62fc83a5322bc945d04099027b), nothing else. 08:39 proof plan for A and B complete. 08:46 level-1 version saved (md5 f9a869a768c6c6eb5d6733a81c42fba7): Sections 1–9, before any hint was opened. 08:53 `blind_statements_A2.md` opened (md5 02a3aa3214f22ad0cc82da6e5dfc229b). Then Sections 10–13 and the repairs R1–R9 of Section 12; none of them uses Statement C.

## 0. Verdicts

| Statement | Verdict | Level |
|---|---|---|
| A | **VALID**; the proof gives every exponent a < 3/5 (claimed: a < 4/7) | 1 |
| B | **VALID**; the proof gives every η ∈ (0,1/10) (claimed: η < 1/14) | 1 |
| C | **VALID**, with an exact identity for the difference of the two sides (Section 10) | direct |
| Optional | natural limit of this proof: 3/5 (Section 11) | – |

**Route for A and B.** Base flow: a steady state θ̄ = F(ψ̄) of the inviscid equation close to 2(cos x₁ − cos x₂), with F(s) ~ s³ near 0, so θ̄ is negligible near the separatrices. An energy–Casimir functional gives L²-stability. Perturbation: a short strip w₀ of width and height a on the unstable manifold ℓ of a hyperbolic point, odd with respect to ℓ. Suppose that ‖∇θ‖_∞ ≤ K. Then the material near the separatrices carries only w. The first moment ∫_{x>0} x w dz (x = distance from ℓ) decays like e^{−2t}, because the self-interaction of w drops out (∂_yΛ^{-1} is antisymmetric). On the other hand, a topological argument and the bound K give ∫ x w ≥ c a³/K². For large times this is a contradiction. No control of the shape of the filament is needed.

## 1. B implies A

Let θ be as in B, M = C/κ and Θ(x,t) = κ^{-1}θ(x,t/κ). Then Θ solves (E_1), ‖Θ₀‖_∞ ≤ M, Θ₀ is not constant, and
sup_t‖∇Θ(t)‖_∞/‖∇Θ₀‖_∞ ≥ cκ^{−1/2−η}/C = c′M^{1/2+η}.
So G_𝕋(M) ≥ c′M^{1/2+η} for M ≥ C/κ₀. As Θ₀ has mean zero, Fact (2) gives G_ℝ(M) ≥ c′M^{1/2+η}, too. If a ≤ 1/2, use any admissible η.

## 2. Setting

**Coordinates.** Rotate by 45°: x = (x₁+x₂)/√2, y = (x₂−x₁)/√2. Functions on 𝕋² are the functions on ℝ² with the periods Γ = ℤ(W,W)+ℤ(W,−W), W = √2π. The equation is invariant under rotations. Let 𝒳 be the class of Γ-periodic functions that are odd in x. If θ solves (E_κ), so does −θ(−x,y); hence 𝒳 is preserved, and so it is by translations in y. Functions in 𝒳 have mean zero, vanish on the closed line ℓ = {x ∈ Wℤ} (one closed curve on the torus), and u₁ = 0 on ℓ. Near ℓ we use the coordinates (x,y), |x| < W/2, y ∈ ℝ/2Wℤ; so |x| is the distance from ℓ, and we write |x| for this distance on the whole torus, too. The points P₁ = (0,0) and P₂ = (0,W) of ℓ are different. The eigenfunctions of Λ with |k| = 1 in 𝒳 are
S₁ = 2 sin(x/√2) sin(y/√2) = cos x₁ − cos x₂ and T₁ = 2 sin(x/√2) cos(y/√2) = sin x₁ + sin x₂;
all other frequencies in 𝒳 have |k| ≥ √2.

**Kernels.** Λ^{-1} has an even kernel 1/(2π|ζ|) + smooth, even in ζ₁ and in ζ₂. So u₁[g] = −∂_yΛ^{-1}g has the kernel k₁(ζ) = ϖ(|ζ|)ζ₂/(2π|ζ|³) + s₁(ζ), where ϖ is a nonincreasing cut-off, ϖ = 1 near 0, and s₁ is smooth, odd, and even in ζ₁. u₂[g] = ∂_xΛ^{-1}g has the kernel −ζ₁/(2π|ζ|³) + smooth near 0. For smooth g, Λg(z) = ∫J(z−z′)(g(z)−g(z′))dz′ (principal value) with J ≥ 0, J = |ζ|^{-3}/(2π) + smooth near 0. We use |Λg| ≤ C(‖g‖_∞‖D²g‖_∞)^{1/2}+C‖g‖_∞.

**Comparison (CP).** Let g be a smooth solution of g_t + V·∇g + κ′(z)𝓛g + αg = f with κ′, α ≥ 0, 𝓛 = Λ or a truncation of Λ (kernel J·1_{|ζ|≤ρ}). Let b be a C² function, g ≤ b at t = 0 and outside an open set 𝒰, and ∂_tb + V·∇b + κ′𝓛b + αb ≥ f in 𝒰. Then g ≤ b. (Look at the first zero of b+ς(1+t)−g, ς > 0. It lies in 𝒰, and there b−g has a global minimum in z; so the left side of the equation for b+ς(1+t)−g is ≤ 0, but it is ≥ ς.)

**Constants.** ℒ = log(1/κ). C, c > 0 depend only on k, δ (Section 4) and on the numbers δ₁, σ, L₁, h₀ chosen from them, not on κ. "κ is small" depends on the same numbers.

## 3. The steady state

Fix an odd f ∈ C^∞(ℝ), f′(s) = s² for |s| ≤ ½, f′ nondecreasing on [0,1], f′ = 1 on [1,∞). Let F_σ(s) = σf(s/σ). So |F_σ(s)−s| ≤ σ, and F_σ(s)−s is constant on [σ,∞).

**Lemma 1.** For every δ₁ > 0 there are σ ∈ (0,1), ϑ ∈ (1−δ₁,1+δ₁) and ψ̄ ∈ C^∞, Γ-periodic, odd in x and odd in y, such that with F = ϑF_σ, θ̄ = F(ψ̄):
(a) Λψ̄ = θ̄; so ū = ∇^⊥ψ̄ satisfies ū·∇θ̄ = 0, and θ̄ is a steady state of (E_0);
(b) ψ̄ = 2S₁+φ, φ ⊥ S₁, ‖φ‖_{H¹}+‖φ‖_∞ ≤ δ₁;
(c) |∂_x∂_yψ̄(0,y) − 2cos(y/√2)| ≤ δ₁ for all y.

*Proof.* Work in functions odd in x and y; there the only eigenfunction with |k| = 1 is S₁, and (Λ−1)^{-1} is bounded L^p→W^{1,p} and W^{1,p}→W^{2,p} on S₁^⊥, 1 < p < ∞. We need (Λ−1)φ = P^⊥N, N = ϑF_σ(ψ)−ψ, ψ = 2S₁+φ, with ϑ = ⟨ψ,S₁⟩/⟨F_σ(ψ),S₁⟩ = 1+O(σ). Since |N| ≤ Cσ(1+|ψ|), the map 𝒯φ = (Λ−1)^{-1}P^⊥N maps the ball {‖φ‖_{L⁴} ≤ C₀σ} to itself. It is a contraction: g = F_σ−id is constant on [σ,∞) and on (−∞,−σ], and g′ ∈ [−1,0]. So for φ, φ′ in the ball, g(ψ)−g(ψ′) vanishes outside Z = {min(|ψ|,|ψ′|) ≤ σ or ψψ′ < 0}, and it is at most |φ−φ′|. Z is contained in {|S₁| ≤ √σ} ∪ {|φ| ≥ ½√σ} ∪ {|φ′| ≥ ½√σ} for small σ, so |Z| ≤ C√σ log(1/σ). Hence |ϑ−ϑ′| ≤ C|Z|^{3/4}‖φ−φ′‖_{L⁴} and ‖N−N′‖_{L²} ≤ C(σ+|Z|^{1/4})‖φ−φ′‖_{L⁴}. As H¹ ⊂ L⁴, there is a fixed point. Bootstrapping in Λψ̄ = ϑF_σ(ψ̄) gives ψ̄ ∈ C^∞. Next ‖N‖_{L^p} ≤ C_pσ gives ‖φ‖_{W^{1,p}} ≤ C_pσ, and ∇N = (F′(ψ̄)−1)∇ψ̄ with |F′(ψ̄)−1| ≤ Cσ+C·1_{|ψ̄|≤σ} gives ‖φ‖_{W^{2,4}} ≤ C‖N‖_{W^{1,4}} → 0 as σ → 0. This proves (b) and ‖φ‖_{C^{1,1/2}} → 0.
(c) Let q̄ = θ̄−2S₁ = Λφ = N+φ. Then ∂_xφ(0,y) = ∫[x′/(2π|z′−(0,y)|³)+smooth]q̄(z′)dz′, so ∂_y∂_xφ(0,y) is the same integral with ∂_yq̄ = (F′(ψ̄)−1)∂_yψ̄+∂_yφ. As ∂_yψ̄ and ∂_yφ vanish on ℓ, |∂_yψ̄| ≤ C|x|^{1/2} and |∂_yφ| ≤ C‖φ‖_{C^{1,1/2}}|x|^{1/2}. So |∂_x∂_yφ(0,y)| ≤ C∫(σ+1_{|ψ̄|≤σ}+‖φ‖_{C^{1,1/2}})(1+|z′−(0,y)|^{−3/2})dz′, and by Hölder's inequality (|ζ|^{−3/2} ∈ L^{5/4}) this tends to 0 as σ → 0. Finally ∂_x∂_y(2S₁) = 2cos(y/√2) on ℓ. ∎

*Properties of F used below* (constants depend on σ): F is odd, smooth, strictly increasing, c min(1,s²) ≤ F′(s) ≤ C min(1,s²), F′ ≤ ϑ, |F″(s)| ≤ C min(1,|s|).

**Geometry near ℓ.** Let δ ∈ (0,1/300] be given (Section 4). Fix δ₁ ≤ δ (small enough for (4.2) below), then σ. ψ̄ is smooth and vanishes on ℓ and on {y = 0}. So there are L₁, h₀ ∈ (0,1/10) with
(3.1) ū₁ = −∂_yψ̄ satisfies |ū₁| ≤ (2+2δ)|x| for |x| ≤ h₀ and all y, and ū₁ sgn x ≤ −(2−2δ)|x| for |x| ≤ h₀, |y| ≤ 3L₁;
(3.2) ū₂ = ∂_xψ̄ satisfies (2−2δ)|y| ≤ ū₂ sgn y ≤ (2+2δ)|y| for |x| ≤ h₀, |y| ≤ 3L₁; and |ψ̄| ≤ C|x|.
(Mean value theorem for ∂_x∂_yψ̄, which is within 2δ of 2cos(y/√2) for small |x|.)

## 4. Data, parameters, hypothesis, L²-stability

Let k ∈ [4/3,3/2), 0 < δ ≤ (3−2k)/100, and
a = κ^{(1−3δ)/(1+k)}, K = a^{−k} = aκ^{−1+3δ}, ℓ_y = a^{1−δ}, x_c = aℒ³.
So κ ≤ a^{7/3} and a^{5/2} ≤ κ^{1−3δ}. Let g₀ ∈ C_c^∞ be odd with support in ½ ≤ |s| ≤ 2, 0 ≤ g₀ ≤ 1 on (0,∞), g₀(1) = 1, and k₀ ∈ C_c^∞ even, 0 ≤ k₀ ≤ 1, k₀ = 1 on [−1,1], support in [−2,2]. Put
w₀ = a g₀(x/a)k₀(y/ℓ_y) near P₁ (periodised), θ₀ = θ̄+w₀−c₀T₁, c₀ = ⟨w₀,T₁⟩/‖T₁‖².
As |T₁| ≤ √2|x|, |c₀| ≤ Ca^{4−δ} ≤ κ. Then θ₀ ∈ 𝒳∩C^∞, ‖θ₀‖_∞+‖∇θ₀‖_∞ ≤ C and ⟨θ₀,T₁⟩ = 0 (θ̄ is odd and T₁ even in y). Let t_f be given by e^{(2+4δ)t_f} = L₁h₀/(16ℓ_yx_c). Then t_f ≤ log(1/a) ≤ ½ℒ, and e^{−(2+4δ)t_f} ≤ a^{2−2δ}. We assume
**(H)** ‖∇θ(t)‖_∞ ≤ K for 0 ≤ t ≤ t_f,
and derive a contradiction for small κ. All times below are in [0,t_f].

**Moving frame.** As long as the |k| = 1 part of θ is not 0, it equals (2+α)S₁(x,y−y₀(t)) with smooth y₀, α and 2+α > 0; y₀(0) = 0. Put Θ(x,y,t) = θ(x,y+y₀(t),t), r = Θ−θ̄, U = u[Θ]−y₀′e₂. Then Θ_t+U·∇Θ+κΛΘ = 0, ⟨Θ,T₁⟩ = 0, r = αS₁+r_>, where r_> has only frequencies ≥ √2.

**Lemma 2.** Under (H), ‖r(t)‖₂ ≤ ε := a^{31/20} and |y₀′| ≤ Cε on [0,t_f].

*Proof.* Let γ = F^{-1}, G(s) = ∫₀^sγ, 𝓙(θ) = ∫G(θ)−½⟨θ,Λ^{-1}θ⟩. G is C¹ and convex. 𝓙 is translation invariant and conserved by (E_0).
*(i) Coercivity.* Write γ(Θ) = ψ̄+h, so r = F(ψ̄+h)−F(ψ̄), |r| ≤ ϑ|h|, |h| ≤ C. Let 𝓑 = ∫[G(Θ)−G(θ̄)−ψ̄r] = ∫∫₀^{h}τF′(ψ̄+τ)dτ. As γ′ ≥ 1/ϑ, 𝓑 ≥ ‖r‖₂²/(2ϑ). As ∫₀^hτ(ψ̄+τ)²dτ ≥ h⁴/36, 𝓑 ≥ c∫h⁴. Since γ(θ̄) = ψ̄ = Λ^{-1}θ̄, 𝓙(Θ)−𝓙(θ̄) = 𝓑−½⟨r,Λ^{-1}r⟩ ≥ 𝓑−½α²‖S₁‖²−‖r_>‖²/(2√2) ≥ (1−ϑ/√2)𝓑−½α²‖S₁‖². So with an absolute constant c₁ > 0
(4.1) c₁𝓑 ≤ 𝓙(Θ)−𝓙(θ̄)+Cα².
*(ii) α.* ‖Θ‖²−‖θ̄‖² = 4α‖S₁‖²+2⟨Λφ,r_>⟩+‖r‖², since θ̄ = 2S₁+Λφ, and ‖Λφ‖₂ ≤ δ₁. Hence α² ≤ C(‖Θ‖²−‖θ̄‖²)²+Cδ₁²𝓑+C𝓑² with absolute constants C. We choose δ₁ so small that the term with δ₁² can be absorbed in (4.1):
(4.2) ½c₁𝓑 ≤ 𝓙(Θ)−𝓙(θ̄)+C(‖Θ‖²−‖θ̄‖²)²+C𝓑².
*(iii) Initial values.* r(0) = w₀−c₀T₁. γ is ⅓-Hölder on bounded sets, so 𝓙(θ₀)−𝓙(θ̄) ≤ 𝓑(0) ≤ C∫|r(0)|^{4/3} ≤ Ca^{10/3−δ}. On the support of w₀ |θ̄| ≤ C(aℓ_y)³, and ⟨θ̄,T₁⟩ = 0, so |‖θ₀‖²−‖θ̄‖²| ≤ Ca^{4−δ}.
*(iv) Dissipation.* d‖θ‖²/dt = −2κ‖θ‖²_{Ḣ^{1/2}}, and by (H) ‖θ‖²_{Ḣ^{1/2}} ≤ C+C‖r‖₂‖∇r‖₂ ≤ C+CK𝓑^{1/2}. Next d𝓙/dt = −κ𝓓, 𝓓 = ∫γ(θ)Λθ−‖θ‖². With Λψ̄ = θ̄,
𝓓 = ∫hΛθ̄−∫θ̄r+∫hΛr−‖r‖².
Claim: ∫hΛr ≥ −C‖h‖₁. We have ∫hΛr = ½∬(h−h′)(r−r′)J(z−z′) (primes: values at z′; h is ⅓-Hölder and r is smooth, so the integral converges absolutely). Pairs with |z−z′| ≥ 1 contribute at least −C‖h‖₁. For |z−z′| ≤ 1 let 𝓡(p,h) = F(p+h)−F(p). Then (h−h′)(r−r′) = (h−h′)[𝓡(ψ̄,h)−𝓡(ψ̄,h′)]+(h−h′)[𝓡(ψ̄,h′)−𝓡(ψ̄′,h′)]. The first term is (h−h′)² times the mean of F′ over an interval of length |h−h′|, hence ≥ c(h−h′)⁴. The second one is at most C|h−h′||h′||z−z′| in modulus, hence ≥ −c(h−h′)⁴−C|h′|^{4/3}|z−z′|^{4/3}. As |ζ|^{4/3−3} is integrable at 0 in the plane, the claim follows (|h| ≤ C). So 𝓓 ≥ −C‖h‖₁ ≥ −C𝓑^{1/4}, and d𝓙/dt ≤ Cκ𝓑^{1/4}.
*(v) End.* Let 𝓑* = sup_{s≤t}𝓑(s). As κK ≤ a, (4.2), (iii) and (iv) give, while 𝓑* is below a small constant, 𝓑* ≤ C[a^{10/3−δ}+κℒ𝓑*^{1/4}+κ²ℒ²], so 𝓑* ≤ C[a^{10/3−δ}+(κℒ)^{4/3}] ≤ a^{31/10}/C (κ ≤ a^{7/3}, 28/9 > 31/10). By continuity this holds on [0,t_f], and |α| < 1. Finally, ⟨Θ,T₁⟩ = 0 gives y₀′∫Θ∂_yT₁ = ∫Θu[Θ]·∇T₁. Here ∫Θ∂_yT₁ = −(2+α)‖S₁‖²/√2, and ∫θ̄ū·∇T₁ = 0, so |y₀′| ≤ C‖r‖₂. ∎

## 5. Velocity near the separatrices; the passive scalar Σ

By (H) and Lemma 2, ‖r‖_∞ ≤ C(ε(K+C))^{1/2} ≤ μ₀ := a^{1/50} (a function with gradient ≤ K′ and maximum m has L²-norm ≥ cm²/K′; εK ≤ a^{1/20}). Write Θ = Σ+w with
Σ_t+U·∇Σ+κΛΣ = 0, Σ(0) = θ̄−c₀T₁; w_t+U·∇w+κΛw = 0, w(0) = w₀. So |w| ≤ a. Let μ = ℒ⁴μ₀ and V(s) = C₃ℒ(a+s²μℒ).

**Lemma 3.** If C₃ is large, then for all z and t
(5.1) |U−ū|(z,t)·(1+‖∇ψ̄‖_∞) ≤ V(|ψ̄(z)|),
(5.2) |Σ−θ̄|(z,t) ≤ C(|ψ̄(z)|+D)²D+Cκℒ, D = Cℒ²(a+ψ̄(z)²μℒ).

*Proof.* Let (5.1) hold on [0,t₀) (nothing is assumed if t₀ = 0). We show that (5.2) holds on [0,t₀] and that (5.1) holds at t₀ with a strict inequality. By continuity this proves the lemma.
*Barrier.* Let X(s,t) solve X_t = V(X), X(s,0) = s (V is even). Then X_t = V(s)X_s, and X_s = exp∫V′(X) is close to 1, X_ss is bounded, 0 ≤ X−s ≤ Cℒ²(a+s²μℒ), since V′ ≤ Cμℒ² and μℒ^C → 0. For b = F(X(ψ̄(z),t))+C₂κ(1+t) we get b_t+U·∇b+κΛb ≥ F′(X)(X_t−X_sV(|ψ̄|))−Cκ+C₂κ ≥ 0, because ū·∇ψ̄ = 0, |(U−ū)·∇ψ̄| ≤ V(|ψ̄|), and F∘X∘ψ̄ is bounded in W^{2,∞}. As |c₀T₁| ≤ 2κ, Σ(0) ≤ b(0) for C₂ ≥ 2. By (CP) Σ ≤ b, and in the same way from below. As F′(s) ≤ Cs², this is (5.2).
*Velocity.* Let s = |ψ̄(z)| and ρ₂ = ε/a = a^{11/20}. In u[r](z) the part |z−z′| ≥ ρ₂ is at most C‖r‖₂/ρ₂ ≤ Ca; the part |z−z′| ≤ κ is at most CKκ ≤ Ca by (H) (the kernel is odd); the rest is at most Cℒ·sup{|r(z′)|: |z−z′| ≤ ρ₂}. Moreover |y₀′| ≤ Cε ≤ a. For s ≥ ℒ^{−2} use |r| ≤ μ₀: the sum is ≤ C(a+ℒμ₀), which is much smaller than V(s) ≥ C₃ℒ²μ₀. For s ≤ ℒ^{−2} use |r| ≤ a+|Σ−θ̄| and (5.2) on the ball, where |ψ̄| ≤ s+Cρ₂ and ρ₂²μℒ ≤ a: |Σ−θ̄| ≤ Cℒ^{−4}·C₃ℒ²(a+s²μℒ)+Cκℒ. So the sum is ≤ Cℒa+CC₃ℒ^{−1}(a+s²μℒ), where the first C does not depend on C₃. For large C₃ and small κ this is < V(s)/(2+2‖∇ψ̄‖_∞). ∎

**Consequences.** By |ψ̄| ≤ C|x|, for |x| ≤ h₀ we have |U−ū| ≤ Cℒ(a+x²μℒ). So |U−ū| ≤ Cℒa for |x| ≤ 4x_c, and |U−ū| ≤ δ|x| for x_c ≤ |x| ≤ h₀. With (3.1), (3.2):
(5.3) |U₁| ≤ (2+3δ)|x| for x_c ≤ |x| ≤ h₀, all y; U₁ sgn x ≤ −(2−3δ)|x| for x_c ≤ |x| ≤ h₀, |y| ≤ 3L₁;
(5.4) (2−3δ)|y| ≤ U₂ sgn y ≤ (2+3δ)|y| for |x| ≤ 2x_c, ℓ_y ≤ |y| ≤ 3L₁; and U₂ sgn y > 0 for |x| ≤ h₀, L₁ ≤ |y| ≤ 3L₁.
Also U₁ = 0 on ℓ.

## 6. Where w is

Let w = w⁺−w⁻, where w^± solve the equation of w with the initial data w₀⁺ = w₀1_{x>0} (near P₁) and w₀⁻(x,y) = w₀⁺(−x,y); they are smooth, as g₀ = 0 near 0. So 0 ≤ w^± ≤ a and w⁻(x,y) = w⁺(−x,y).

**Lemma 4.** Let τ₀ = C₄κ. For all t ∈ [0,t_f], w^± ≤ τ₀ on {|x| ≥ h₀/4} (that is, at distance ≥ h₀/4 from ℓ), and on {2x_c ≤ |x| ≤ h₀/4, |y| ≤ 2L₁}.

*Proof.* Let ζ ∈ C^∞(ℝ) be nonincreasing, ζ = 1 on (−∞,1], ζ = 0 on [2,∞). All barriers are of the form aβ+(multiple of C₄(κ/ℒ)t), where β is smooth on the torus and |Λβ| ≤ C/x_c. As κa/x_c = κℒ^{−3}, the second term compensates κaΛβ for small κ.
*Stage I.* Let Υ(t) = 2ℓ_ye^{(2+4δ)t} and Υ(t₁) = L₁. For t ≤ t₁ let β = ζ(|x|/x_c)ζ(|y|/Υ) near P₁, β = 0 elsewhere. The function ζ(|x|/x_c) is not constant only for x_c ≤ |x| ≤ 2x_c, and there |y| ≤ 2Υ ≤ 2L₁ on the support of β; so U₁∂_xζ(|x|/x_c) ≥ 0 by (5.3). On the support of β we have |x| ≤ 2x_c, so by (5.4) ∂_tζ(|y|/Υ)+U₂∂_yζ(|y|/Υ) = |ζ′|Υ^{-1}(|y|Υ′/Υ−U₂sgn y) ≥ 0. Hence β_t+U·∇β ≥ 0. As w₀^± ≤ aβ(0), (CP) gives w^± ≤ aβ+C₄(κ/ℒ)t.
*Stage II.* For t₁ ≤ t ≤ t_f let ξ(t) = x_ce^{(2+4δ)(t−t₁)} and β = ζ(|x|/ξ), a function of the distance from ℓ. By the choice of t_f, ξ(t_f) = h₀/8. For ξ ≤ |x| ≤ 2ξ ≤ h₀/4 and all y, |U₁| ≤ (2+3δ)|x| ≤ |x|ξ′/ξ, so β_t+U·∇β ≥ 0 and w^± ≤ aβ+C₄(κ/ℒ)t. Stages I and II give w^± ≤ C₄(κ/ℒ)t for |x| ≥ h₀/4 and all t ≤ t_f.
*Near P₁.* Let 𝒰 = {|x| < h₀/4, |y| < 3L₁} and β = ζ(|x|/x_c)+1−ω₃(|x|)ζ(|y|/L₁−1), where ω₃ is a cut-off, 1 for |x| ≤ h₀/4 and 0 for |x| ≥ h₀/2 (the product is 0 away from P₁). Let b = aβ+2C₄(κ/ℒ)t. Outside 𝒰 b ≥ w^±: for |x| ≥ h₀/4 by the first statement; for |x| < h₀/4, |y| ≥ 3L₁ because β ≥ 1. In 𝒰, U₁∂_xζ(|x|/x_c) ≥ 0 by (5.3) and −U₂∂_yζ(|y|/L₁−1) ≥ 0 by (5.4) (inflow in x, outflow in y; the last function varies only for 2L₁ ≤ |y| ≤ 3L₁). So w^± ≤ b. For 2x_c ≤ |x| ≤ h₀/4, |y| ≤ 2L₁ β = 0. As t ≤ ℒ/2, 2C₄(κ/ℒ)t ≤ C₄κ. ∎

## 7. The copy w₁

Let M = 20ℒ/L₁², ρ = 1/M. Let Λ^{(ρ)} be the operator with the kernel |ζ|^{−3}1_{|ζ|≤ρ}/(2π) (as in the formula for Λ), so that Λ−Λ^{(ρ)} is bounded on L^∞ with norm ≤ C/ρ. Let ω₂(|x|) be a smooth cut-off, 1 for |x| ≤ h₀/3 and 0 for |x| ≥ h₀/2. Let 𝒢 be the union of the two sets of Lemma 4. Let α ≥ 0 be smooth, even in x, supported in 𝒢, with α = κ^{−20} on 𝒢′ = {|x| ≥ h₀/3.8} ∪ {3x_c ≤ |x| ≤ h₀/3.8, |y| ≤ 1.9L₁}. Let w₁ = w₁⁺−w₁⁻, where w₁^± solve
∂_tw₁^±+ω₂U·∇w₁^±+κω₂Λ^{(ρ)}w₁^±+αw₁^± = 0, w₁^±(0) = w₀^±.
(This linear problem has smooth solutions: 2⟨ω₂Λ^{(ρ)}g,g⟩ ≥ ∫g²Λ^{(ρ)}ω₂ ≥ −C‖g‖₂², and derivatives of ω₂Λ^{(ρ)}g give only commutators of lower order.) Let w₂^± = w^±−w₁^±, w₂ = w−w₁.

**Lemma 5.** (a) 0 ≤ w₁^± ≤ a; w₁ is odd in x, |w₁| ≤ a, w₁ = 0 for |x| ≥ h₀/2, and w₁ ≥ 0 for 0 < x < h₀/2. (b) w₁^± ≤ κ^{18} for |x| ≥ h₀/3.6, and for 4x_c ≤ |x| ≤ h₀/3.6, |y| ≤ 1.8L₁. (c) |w₂| ≤ Cκ.

*Proof.* (a) The bounds for w₁^± follow from (CP). The equation is invariant under (x,y) → (−x,y), so w₁⁻(x,y) = w₁⁺(−x,y) and w₁ is odd. For |x| ≥ h₀/2 the equation is ∂_tw₁ = −αw₁. For the sign of w₁ look at the first zero of w₁+ς(1+t) in {0 ≤ x ≤ h₀/2}, ς > 0. It has 0 < x < h₀/2, and it is a minimum of w₁ over this set with w₁ < 0. For functions g odd in x that vanish for |x| ≥ h₀/2, Λ^{(ρ)}g(z) = ∫_{x′>0}(g(z)−g(z′))(j_−−j_+)dz′+2g(z)∫_{x′>0}j_+dz′ with j_∓ = |z−z′_∓|^{−3}1_{|z−z′_∓|≤ρ}/(2π), z′_− = z′, z′_+ = (−x′,y′); and j_− ≥ j_+ as |z−z′| ≤ |z−z′_+|. So Λ^{(ρ)}w₁ ≤ 0 and αw₁ ≤ 0 at this point, but ∂_tw₁ ≤ −ς. This contradicts the equation.
(b) In the interior of 𝒢′ compare w₁^± with aυ+κ^{18}, where υ is a cut-off, υ = 1 outside 𝒢′ and υ = 0 on the set in (b), with derivatives ≤ C/x_c, C/x_c². There α·κ^{18} = κ^{−2} dominates the other terms, which are at most C(1+κ)a/x_c.
(c) On {|x| ≥ h₀/3.5} we have |w₂^±| ≤ max(w^±,w₁^±) ≤ τ₀+κ^{18} by Lemma 4 and (b). In {|x| < h₀/3.5} ω₂ = 1, and w₂^± solves ∂_tw₂^±+U·∇w₂^±+κΛw₂^± = αw₁^±−κ(Λ−Λ^{(ρ)})w₁^±, where the last term is at most CκaM. *Lower bound:* αw₁^± ≥ 0; so by (CP) −w₂^± ≤ τ₀+κ^{18}+CκaMt. *Upper bound:* let b(t) = τ₀+κ^{18}+(CκaM+ς)(1+t). At a first point where w₂^± = b we have |x| < h₀/3.5. If α > 0 there, then the point is in 𝒢, and w₂^± ≤ w^± ≤ τ₀ < b, a contradiction. If α = 0 there, then ∂_tw₂^± ≤ CκaM < b′, a contradiction, too. As aMℒ → 0, (c) follows. ∎

## 8. The first moment: upper bound

Let φ ∈ C_c^∞(−h₀/4,h₀/4) be odd, φ(x) = x for |x| ≤ h₀/8, φ ≥ 0 for x > 0. Let χ(y) = e^{−My²}η(y), η an even cut-off, nonincreasing in |y|, η = 1 for |y| ≤ 1.5L₁, 0 for |y| ≥ 1.7L₁. For |y| ≥ 1.4L₁, χ, |χ′| and |χ″| are ≤ κ^{38}. Let
Q(t) = ∫_{x>0}φ(x)χ(y)w₁(z,t)dz ≥ 0 (integral near P₁).

**Lemma 6.** Q(t_f) ≤ C(a^{6−20δ}+κ^{2−4δ}a).

*Proof.* On the support of φχ, ω₂ = 1. By div U = 0, U₁ = 0 on ℓ, and since φχ and w₁ are odd in x,
Q′ = ∫_{x>0}w₁(U₁φ′χ+U₂φχ′)−κ∫_{x>0}w₁Λ^{(ρ)}(φχ)−∫_{x>0}αφχw₁.
The last term is ≤ 0. By Lemma 5(b) the region 4x_c ≤ x, |y| ≤ 1.8L₁, which contains the part x ≥ 4x_c of the supports, contributes O(κ^{16}) to every term, and so does |y| ≥ 1.4L₁. So we may put φ = x, φ′ = 1, |y| ≤ 1.4L₁, x ≤ 4x_c.
*(1) ū₁:* ∫w₁χū₁ ≤ −(2−2δ)Q.
*(2) U₂:* χ′ = −2Myχ and yU₂ ≥ (2−2δ)y²−Cℒa|y| for x ≤ 4x_c, so xχ′U₂ ≤ 2Mxχ(Cℒa|y|−(2−2δ)y²) ≤ CMℒ²a²xχ. The contribution is ≤ δQ.
*(3) Dissipation:* for |x| ≤ 4x_c, Λ^{(ρ)}(xχ) = (x/2π)∫_{|ζ|≤ρ}(χ(y)−χ(y+ζ₂))|ζ|^{−3}dζ (the term with ζ₁ cancels), and |χ″| ≤ CM²χ(y) within the distance ρ = 1/M of y. So |Λ^{(ρ)}(xχ)| ≤ CMxχ, and the contribution is ≤ CκMQ ≤ δQ.
*(4) u₁[w₁]:* let Ψ = φ′χ, even in x. As k₁ is odd, ∫_{𝕋²}Ψw₁u₁[w₁] = ½∬(Ψ(z)−Ψ(z′))k₁(z−z′)w₁w₁′. By the symmetry in x, ∫_{x>0}w₁Ψu₁[w₁] = ½∬_{x,x′>0}(Ψ−Ψ′)w₁w₁′[k₁(z−z′)−k₁(z−z′_+)]dzdz′. Let A₋ = |z−z′| ≤ A₊ = |z−z′_+|; so A₊−A₋ ≤ 2min(x,x′). In the singular part of k₁ the bracket is (y−y′)/(2π) times ϖ(A₋)A₋^{−3}−ϖ(A₊)A₊^{−3}, which is ≥ 0 and at most A₋^{−3}−A₊^{−3}+C min(x,x′). The bracket of s₁ is at most C min(x,x′), as s₁ is even in ζ₁. The terms with C min(x,x′) contribute at most C∬(Ψx+Ψ′x′)w₁w₁′ ≤ CaQ+O(κ^{16}). For the main part let χ(y′) ≤ χ(y), by symmetry; as before we may assume |y| ≤ 1.4L₁, x ≤ 4x_c. Then χ(y)−χ(y′) ≤ χ(y)min(1,CM|y−y′|): for |y′| ≤ 1.5L₁ since log χ(y)−log χ(y′) = M(y′²−y²), and for |y′| ≥ 1.5L₁ since then CM|y−y′| ≥ 1. With B(s) = ∫_{|η|≤1}min(1,CM|η|)|η|(s²+η²)^{−3/2}dη, which is decreasing in s and ≤ CM log(2+1/s),
∫_{0<x′<h₀}[B(|x−x′|)−B(x+x′)]dx′ ≤ ∫_{−x}^{x}B(|s|)ds ≤ CMx log(2+1/x)
(pairs with |y−y′| ≥ 1 belong to the terms with C min(x,x′)). As |w₁′| ≤ a, the contribution is ≤ CaMℒQ+κ^{10} ≤ δQ+κ^{10} (points with x ≤ κ^{20} contribute at most κ^{10}).
*(5) The rest of the velocity.* U₁−ū₁−u₁[w₁] = u₁[w₂]+u₁[q], q = Σ−θ̄. Let ρ₃ = a^{1−δ} and q = q_n+q_f, q_n = q·1{|x′| ≤ ρ₃, |y′| ≤ 3L₁}. By (5.2) |q_n| ≤ Cρ₃³+Cκℒ ≤ κ^{1−δ}, because a^{3−3δ} = a^{5/2}a^{1/2−3δ} ≤ κ^{1−3δ}κ^{3δ}. For z with |x| ≤ 4x_c, |y| ≤ 1.5L₁, by (5.2) and Lemma 2,
|∇u[q_f](z)| ≤ C∫_{ρ₃}^{c}sup_{y′}|q(x′,y′)|dx′/x′²+C(‖r‖₂+‖w‖₂) ≤ C∫_{ρ₃}^c[(x′²+D²)D+κℒ]dx′/x′²+Ca ≤ δ,
with D ≤ Cℒ²(a+x′²μℒ). As q_f is odd in x, |u₁[q_f]| ≤ δ|x|. So q_f contributes ≤ δQ. For w₂ and q_n we use that the Riesz transforms are bounded on L^p: for every p < ∞ the contribution is at most C_pκ^{1−δ}‖χw₁‖_{L^{p′}(x>0)} ≤ C_pκ^{1−δ}a^{1/p}(∫_{x>0}χw₁)^{1−1/p}. Moreover, as 0 ≤ w₁ ≤ a, ∫w₁dx ≤ (2a∫xw₁dx)^{1/2} for each y, hence ∫_{x>0}χw₁ ≤ C(aQ)^{1/2}+κ^{16}.
*Sum.* Q′ ≤ −(2−7δ)Q+C_pκ^{1−δ}a^{1/p+β}Q^β+κ^{7}, β = (1−1/p)/2, p ≥ 2. For Z = Q+κ^{6} this gives Z′ ≤ −(2−7δ)Z+2C_pκ^{1−δ}a^{1/p+β}Z^β (the terms of size κ^{6} are absorbed, as Z^β ≥ κ³ and a ≥ κ^{3/7}). Then Z^{1−β} satisfies a linear inequality, and
Z(t) ≤ C_p[e^{−(2−7δ)t}Z(0)+(κ^{1−δ}a^{1/p+β})^{1/(1−β)}], (κ^{1−δ}a^{1/p+β})^{1/(1−β)} = κ^{2(1−δ)p/(p+1)}a ≤ κ^{2−4δ}a for large p.
Finally Q(0) ≤ Ca³ℓ_y = Ca^{4−δ} and e^{−(2−7δ)t_f} ≤ (a^{2−2δ})^{(2−7δ)/(2+4δ)} ≤ a^{2−14δ}. (κ^{6} is smaller than both terms.) ∎

## 9. The first moment: lower bound, and the end of the proof

**Lemma 7.** Under (H), ‖κΛθ(t)‖_∞ ≤ CκKℒ on [0,t_f].

*Proof.* Let Y = ‖θ‖²_{Ḣ⁴}. By the Kato–Ponce commutator estimate and the logarithmic bound ‖∇u‖_∞ ≤ C(1+‖∇θ‖_∞)log(2+Y), Y′ ≤ CK log(2+Y)Y−2κ‖θ‖²_{Ḣ^{9/2}}, and by interpolation ‖θ‖²_{Ḣ^{9/2}} ≥ Y^{7/6}‖θ‖_{Ḣ¹}^{−1/3} ≥ cK^{−1/3}Y^{7/6}. So Y′ < 0 if Y ≥ κ^{−C}, with a suitable C, and Y(0) ≤ κ^{−C}. Hence ‖D²θ‖_∞ ≤ κ^{−C}. In Λθ(z) = ∫J(ζ)(θ(z)−θ(z+ζ))dζ use the second derivatives for |ζ| ≤ κ^{C} and (H) for the other ζ. ∎

**Lemma 8.** Q(t_f) ≥ c ℒ^{−1/2}a³K^{−2}.

*Proof.* Let L₂ = M^{−1/2}. Follow the points z_s(0) = (a,sℓ_y), −1 ≤ s ≤ 1, with the velocity U. As long as |y| ≤ 3L₁, they stay in 0 < x ≤ x_c, by (5.3) and U₁ = 0 on ℓ. For ℓ_y ≤ |y| ≤ 3L₁, |y| grows along them at least like e^{(2−3δ)t}, by (5.4). In particular, a point that reaches y = L₂ (or y = −L₂) crosses this line at once and transversally. Let I_± be the set of s such that z_s crosses y = ±L₂ before the time t_f, and does not cross the other line earlier. These sets are open in [−1,1] and disjoint, and ±1 ∈ I_±, since log(L₂/ℓ_y)/(2−3δ) < t_f. Let s₁ = sup I_−, s₂ = inf(I_+∩(s₁,1]). As I_± are open and disjoint, s₁ and s₂ do not belong to I_+∪I_−, and [s₁,s₂] does not meet I_+∪I_−. So |y(z_s(t))| ≤ L₂ for s ∈ [s₁,s₂], t ≤ t_f. As s₁ is a limit of points of I_−, z_{s₁} reaches y = −L₂ at a time ≤ t_f, hence at the time t_f: y(z_{s₁}(t_f)) = −L₂. In the same way y(z_{s₂}(t_f)) = L₂. By continuity, for every |y| ≤ L₂ there is an s ∈ [s₁,s₂] with z_s(t_f) = (X,y), 0 < X ≤ x_c. Along these curves dΘ/dt = −κΛΘ, so by Lemma 7
Θ(X,y,t_f) ≥ a−|θ̄(a,sℓ_y)|−Cκ−CκKℒ² ≥ a/2, since κK = aκ^{3δ}.
As Θ = 0 on ℓ and |∇Θ| ≤ K, we get X ≥ a/(2K), and Θ ≥ a/4 on the interval [X−a/(4K),X], which is contained in {x ≥ a/(4K)}. There w₁ = Θ−Σ−w₂ ≥ a/4−C(aℒ^C)³−Cκℒ ≥ a/8 by (5.2) and Lemma 5(c). As w₁ ≥ 0 and χ ≥ e^{−1} for |y| ≤ L₂, Q(t_f) ≥ cL₂·a·(a/K)². ∎

**Conclusion.** Lemmas 6 and 8 give cℒ^{−1/2}a³K^{−2} ≤ C(a^{6−20δ}+κ^{2−4δ}a). But a³K^{−2} = a^{3+2k} with 3+2k ≤ 6−100δ, and a³K^{−2} = aκ^{2−6δ}. So both terms on the right are smaller than the left side by a power of κ. This is a contradiction for small κ. So (H) is false:
sup_{0≤t≤ℒ}‖∇θ(t)‖_∞ > K = κ^{−k(1−3δ)/(1+k)}.
As k ↑ 3/2 and δ ↓ 0 the exponent tends to 3/5. So **B holds for every η < 1/10, and A for every a < 3/5.** The data depend on κ only through w₀ and c₀; ‖θ₀‖_∞, ‖∇θ₀‖_∞ ≤ C, and θ₀ has mean zero because it is odd in x. ∎

## 10. Statement C

For inf B(·,t) < q < sup B(·,t) let P(q,y,t) = ∫_{B(y,t)}^{q}(𝒴(b,t)−y)db. So p(z,t) = P(θ(z,t),y,t).

**Lemma 9.** (i) P(q,y) = ∫_y^{𝒴(q)}(q−B(e))de ≥ 0. (ii) For all y, η: P(q,y) = (η−y)q−∫_y^ηB(e)de+P(q,η).

*Proof.* With b = B(e), P(q,y) = ∫_y^{𝒴(q)}(e−y)B_e(e)de, and an integration by parts gives the formula in (i). As B is increasing, q−B(e) has the sign of 𝒴(q)−e, so P ≥ 0. For (ii) split ∫_y^{𝒴(q)} = ∫_y^η+∫_η^{𝒴(q)}. ∎

**Proposition.** Under the hypotheses of C let Y(z,t) = 𝒴(θ(z,t),t). At every time at which p(·,t) is bounded, for all z,
∂_tp+u·∇p+κΛp = −λp−(θ−B)(u₂+λy)−κ𝓔, 𝓔(z,t) = (1/2π)∫_{ℝ²}P(θ(z+j,t),Y(z,t)+j₂,t)|j|^{−3}dj ∈ [0,∞).
So p ≥ 0 and the inequality of C hold.

*Proof.* As B_y > 0, the set of (q,t) with inf B(·,t) < q < sup B(·,t) is open and 𝒴 is smooth there (implicit function theorem); so Y and p are smooth. By (i) p = ∫_y^{Y}(θ−B(e,t))de, and the integrand vanishes at e = Y. So
∂_tp = (Y−y)θ_t−∫_y^YB_tde, ∇p = (Y−y)∇θ−(θ−B(y,t))e₂.
Insert B_t = λeB_e−κΛB and the equation for θ. As ∫_y^YeB_ede = y(θ−B)+∫_y^Y(e−y)B_ede = y(θ−B)+p,
∂_tp+u·∇p = −λp−(θ−B)(u₂+λy)−κ[(Y−y)Λθ(z)−∫_y^Y(ΛB)(e)de].
Now use (ii) for the point z+j, that is, with q = θ(z+j), with y+j₂ in place of y, and with η = Y(z)+j₂:
p(z+j) = (Y−y)θ(z+j)−∫_y^YB(e+j₂)de+P(θ(z+j),Y+j₂).
For j = 0 the last term is 0. Subtract this from the formula for j = 0:
(Y−y)(θ(z)−θ(z+j))−∫_y^Y(B(e)−B(e+j₂))de = p(z)−p(z+j)+P(θ(z+j),Y+j₂).
Integrate against |j|^{−3}/(2π) over |j| ≥ ϱ and let ϱ → 0. The limits of the terms with θ and with B exist (these functions are bounded with bounded derivatives, so the convergence is uniform for e between y and Y), and so does the limit of the term with p, because p(·,t) is smooth and bounded. So the last term, which is ≥ 0, has the finite limit 𝓔(z,t), and
(Y−y)Λθ(z)−∫_y^Y(ΛB)(e)de = Λp(z)+𝓔(z).
(On functions of y, ∫|j|^{−3}dj₁/(2π) = 1/(πj₂²) is the kernel of |∂_y|.) ∎

**Remarks.** (1) For κ > 0 equality holds in C at a point z only if θ(z+j) = B(Y+j₂) for all j, that is, if θ(·,t) is a translate of B(·,t) in y. (2) The assumption that p(·,t) is bounded is only needed to define Λp. (3) If u₂ = −λy+(small terms), C says that p decays like e^{−λt} along the flow. This is a pointwise counterpart of Lemma 6 (decay of the first moment in the contracting direction). I did not need it: A and B were proved before, with larger exponents.

## 11. Optional: the natural limit of the method

*This section is heuristic; proved is only what is stated in Section 0.* The proof uses two inequalities for K. (α) K ≪ a/κ: the value of θ on a material point must not change by more than a/2 (Lemma 8), and the errors of size κ in w₂ and q_n contribute aκ² to Q (Lemma 6). (β) K² ≪ a³/Q(t_f), and Q(t_f) ~ Q(0)e^{−2t_f} ~ a⁴e^{−2t_f}. The strip has the length ~ a at the beginning. It needs a time with e^{2t} ~ a^{−1} to reach P₂, and again a time with e^{2t} ~ a^{−1} to leave the neighbourhood of ℓ; this is t_f, and e^{−2t_f} ~ a². So K ~ a^{−3/2}. Equality in (α) and (β) gives a = κ^{2/5}, K = κ^{−3/5}. **So 3/5 is the natural limit of the proof as it is written:** the whole argument takes place before the filament leaves ℓ. Changing the shape of the strip does not help: for amplitude A, width a_x ≥ A (bounded gradient) and length ℓ_y ≥ A one gets K² ~ A²/(a_x²ℓ_y²(A+a_x)), and the best choice is A = a_x = ℓ_y.
If one could control the filaments that return to P₁, t_f could be larger. The next obstacle is the L²-stability: with a ≪ 1 and κ ≤ a^{5/2}, Lemma 2 gives at best ε ~ a^{5/3}, and Section 5 needs εK ≪ 1. With K = a/κ this is the exponent 5/8. I see no reason why any of the numbers 4/7, 3/5, 5/8 should be a limit of the problem itself.

## 12. Repairs after the level-1 version, and numerical evidence

Repairs made on re-reading (all local): R1 the closeness number in Lemma 1 is now δ₁ ≤ δ, chosen small for (4.2). R2 the term −c₀T₁ in θ₀, so that y₀(0) = 0. R3 supp g₀ ⊂ {½ ≤ |s| ≤ 2}, so that w₀^± are smooth. R4 in Stage I of Lemma 4 a product of cut-offs near P₁ instead of a minimum of functions on the torus (the minimum would not vanish near P₂). R5 the constant term in the last barrier of Lemma 4 is written out, and the sign of U₂ for |x| ≤ h₀/4 is recorded in (5.4). R6 numbers 3.8, 3.6, 3.5 in Section 7, so that Lemma 5(b) covers the set needed in (c). R7 the cut-off ϖ in item (4) of Lemma 6 gives an additional term C min(x,x′). R8 pairs with |y′| ≥ 1.5L₁ in item (4) are mentioned. R9 the topological argument in Lemma 8 is written out.

Numerics (evidence only, folder `code_blind_A`). `steady_and_moment.py`: the steady state of Lemma 1 is computed (N = 256, σ = 0.3; residual 2·10^{−13}, ϑ = 1.085, max|φ| = 0.15); then the equation with a = 0.15, κ = 0.002 is solved with the strip as perturbation. The first moment Q decreases at least like e^{−λt} (λ = mixed derivative of ψ̄ at P₁): Qe^{λt}/Q(0) falls from 1 to 0.013 while e^{λt} grows to 39.5; the late times are not resolved well. `check_C.py`: the identity in the proof of Statement C holds at 20000 random points with an error 2·10^{−15}; the integrated identity and the equation for p with the term 𝓔 agree with quadrature to 4·10^{−6} at five points.

## 13. Literature and disclosures

Four web searches at 09:05 PT, after the proofs were written (key words: critical SQG, gradient growth, lower bound, small dissipation, κ^{−1/2}, hyperbolic saddle, sharpness). Found: the upper bound C‖∇θ₀‖exp exp(C‖θ₀‖_∞) of Kiselev, Nazarov and Volberg (2007), who say that they do not know how sharp it is; the bound C‖∇θ₀‖exp(C_γ‖θ₀‖_∞^{1+γ}), γ > 0 (Choi, arXiv 2112.06416); H¹ norm inflation for the critical equation (arXiv 2512.08816), which gives no lower bound for ‖∇θ‖_∞ by a power of ‖θ₀‖_∞; growth for the inviscid equation (He and Kiselev). **I found no lower bound for G(M) by a power of M in the literature**, and nothing like Statement C. The upper bound Ce^{CM} in Fact (1) is slightly stronger than what I found; it is not used here.

Disclosures: no forbidden file was opened; no text of an older copy of this repository appeared in the search results. While I wrote Sections 10–13 I received the message that a second reader will check Sections 1–9; it had no mathematical content.
