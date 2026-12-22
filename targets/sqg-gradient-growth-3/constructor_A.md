Curated by Paata Ivanisvili

# N165 — Gradient growth in the critical SQG equation: a lower bound beyond the exponent 1/2

Constructor A. Started 02:14 PT, 22 December 2026. Times at the end of the file.

**STATUS: PARTIAL for the problem, all claims below PROVED.** We prove that the best constant G(M) in ‖∇θ(t)‖_∞ ≤ G(M)‖∇θ₀‖_∞ (critical SQG, ‖θ₀‖_∞ ≤ M) satisfies G(M) ≥ c_a M^a for every a < 4/7, on the torus and on the plane. The bound known before (paper of this project) was c(M/log M)^{1/2}, and 1/2 was a barrier for its method (winding) and for crude versions of the present one. The scenario is explicit: a thin monotone front along the unstable manifold of a hyperbolic point, compressed by the strain until its width is comparable with the viscous length. Not claimed: any new upper bound (the best published one is Ce^{CM}); the true order of G; the exponent 4/7 itself or a larger one. The question of the source, whether the double exponential is sharp, was already answered in the negative by the known bound Ce^{CM}; what is open is the true order of growth.

## 1. Claims

**Definitions.** On 𝕋² = (ℝ/2πℤ)² or ℝ² let Λ = (−Δ)^{1/2}, u = ∇^⊥Λ^{-1}θ = (−∂_yΛ^{-1}θ, ∂_xΛ^{-1}θ). The critical SQG equation is θ_t + u·∇θ + Λθ = 0, θ(0) = θ₀. It has a unique global smooth solution for θ₀ ∈ C^∞(𝕋²) and for θ₀ in the Schwartz class of ℝ². G_𝕋(M) is the supremum of sup_{t≥0}‖∇θ(t)‖_∞/‖∇θ₀‖_∞ over all non-constant θ₀ ∈ C^∞(𝕋²) with ‖θ₀‖_∞ ≤ M; G_ℝ(M) is the same supremum over non-zero Schwartz functions on ℝ².

**Theorem A.** For every a < 4/7 there are c_a > 0 and M_a such that G_𝕋(M) ≥ c_aM^a and G_ℝ(M) ≥ c_aM^a for all M ≥ M_a.

**Theorem B (the form that is proved).** For every η ∈ (0,1/14) there are κ₀, c, C > 0 such that for every κ ∈ (0,κ₀] there is θ₀ ∈ C^∞(𝕋²) with mean zero, ‖θ₀‖_∞ ≤ C, ‖∇θ₀‖_∞ ≤ C, for which the solution of θ_t+u·∇θ+κΛθ = 0, u = ∇^⊥Λ^{-1}θ, satisfies sup_{0≤t≤log(1/κ)}‖∇θ(t)‖_∞ ≥ cκ^{−1/2−η}.

**Proposition C (a functional for viscous fronts in a strain).** Let κ ≥ 0, λ ∈ C([0,T]), and let B(y,t) be smooth and bounded on ℝ×[0,T] with bounded derivatives, B_y > 0 and B_t−λ(t)yB_y+κΛB = 0 (Λ = |∂_y|). Let θ(z,t), z = (x,y), be smooth and bounded on ℝ²×[0,T] with bounded derivatives, inf B(·,t) < θ(z,t) < sup B(·,t), and θ_t+u·∇θ+κΛθ = 0 with a smooth field u. Let 𝒴(·,t) be the inverse function of B(·,t) and p(z,t) = ∫_{B(y,t)}^{θ(z,t)}(𝒴(q,t)−y)dq ≥ 0. At every time at which p(·,t) is bounded we have, pointwise,
 ∂_tp+u·∇p+κΛp ≤ −λ(t)p−(θ−B)(u₂+λ(t)y).

## 2. Claim ledger

- Theorem A, Theorem B, Proposition C: [proved] (Section 4; Proposition C is Lemma 11 with D_i = ℝ²; Theorem A for ℝ² uses Theorem 2 of the paper of this project).
- Lemmas 1–12, Propositions 13, 14: [proved].
- Exponent inequalities: [proved], and checked in exact arithmetic by `code_A/checks.py`.
- The identity and the transport formula behind Lemma 11, the constant σ (`code_A/checks.py`), the steady state of Lemma 1 and the identity of Lemma 2 (i) (`code_A/background.py`): also checked numerically; [numerical], not used.
- "1/2 is a barrier for soft arguments", "2/3 is the limit of the present scenario", "no bound exp(CM^k), k < 1, should be expected" (Section 5): [heuristic], not claimed.
- Direction 1 (a better upper bound): [not attempted] beyond the literature check and heuristics.

## 3. Conventions and parameters

z = (x,y), 𝕋² = (ℝ/2πℤ)², functions on 𝕋² are periodic functions on ℝ². Λ = (−Δ)^{1/2}, k(j) = 1/(2π|j|³),
 Λf(z) = ∫_{ℝ²} (f(z) − f(z+j)) k(j) dj (limit over |j| > r, r → 0).
ψ = Λ^{-1}θ, u = ∇^⊥ψ = (−∂_yψ, ∂_xψ). Viscosity κ = 1/M (up to a constant factor):
 (E) θ_t + u·∇θ + κΛθ = 0, D_t = ∂_t + u·∇.
Smooth data of mean zero have unique global smooth solutions (Kiselev–Nazarov–Volberg), and ‖θ(t)‖_∞ ≤ ‖θ(0)‖_∞. If β is convex (C¹ or Lipschitz), then Λβ(θ) ≤ β′(θ)Λθ pointwise (Córdoba–Córdoba), so ∂_tβ(θ) + u·∇β(θ) + κΛβ(θ) ≤ 0. In particular ‖θ(t)‖_1 and ‖θ(t)‖_2 do not increase.

Fix 0 < η < 1/14 and put
 ϵ = ν = (1/14 − η)/10 ≤ 1/140, ℒ = log(1/κ), b = h₀ = κ^{1/2−η}, Y₀ = bℒ², Y = bκ^{−ϵ}, ρ = κ^{2/9}, ℓ₁ = κ^{(1/2+η)/3+ϵ},
 H_* = κ^{5/4+η/2+6ϵ}, ε₂ = κ^{1/4+η/2+6ϵ}, b⁺ = b + 2H_*.
κ is small, depending on η only. C, c are positive constants that may depend on η, not on κ. For small κ: κ ≪ b ≪ Y₀ ≪ Y ≪ ρ ≪ ℓ₁ ≪ 1, and b² ≥ κ. s > 0 is a small absolute constant, fixed in Sections 4.1–4.3; constants may depend on s.
N_a = {z : |ψ_s(z)| < a}, where ψ_s is the function of Section 4.1. d(y) = distance from y to πℤ.

Symmetry class 𝒦: f(x,−y) = −f(x,y) and f(π−x, π−y) = f(x,y). If θ solves (E), then so do −θ(x,−y) and θ(π−x,π−y) (an isometry with determinant σ gives the solution σθ∘R). By uniqueness (E) preserves 𝒦. A function in 𝒦 is also odd about y = π, so ψ = 0 and u₂ = 0 on y ∈ πℤ.

The proof is by contradiction. From Section 4.2 on we take the datum θ₀ of 4.2 and assume, with a small constant c₂ > 0 to be fixed in 4.12,
 (H) ‖∇θ(t)‖_∞ ≤ K := c₂ b/κ (≤ κ^{-1}) for 0 ≤ t ≤ T,
where T ≤ ℒ is the time defined in 4.7. In 4.3–4.6 only K ≤ κ^{-1} on the time interval considered is used.

## 4. Proofs

### 4.1. The background
Let e = sin x sin y, f(r) = (|r|−s)₊ sgn r, g(r) = r − f(r) (so |g| ≤ s). Let X₀ be the space of L² functions that are odd in x, odd in y, and invariant under x ↦ π−x and under y ↦ π−y: the modes are sin jx sin ky with j, k odd; e is the only one with |(j,k)| < √10.

**Lemma 1.** For small s there are μ = 1+O(s) and ψ_s ∈ X₀ with Λψ_s = F := √2 μ f(ψ_s), ψ_s = e + φ, and
(a) ‖φ‖_∞ ≤ Cs, ‖φ‖_{C^{1,1/4}} ≤ Cs^{1/2}; so |∇ψ_s| ≤ 2 and F is Lipschitz;
(b) F = 0 on N_s, and all derivatives of ψ_s are bounded on N_{7s/8} (by constants depending on s);
(c) ∂_x∂_yψ_s = ∂_x∂_ye + O(s^{1/4}) at the points with x ∈ πℤ or y ∈ πℤ.
*Proof.* Put ψ = e+φ, φ ⊥ e. Projecting Λψ = √2μ(ψ − g(ψ)) on e and on e^⊥ gives μ = (1 − ⟨g(ψ),e⟩/π²)^{-1} and φ = −√2μ(Λ−√2μ)^{-1}P^⊥g(ψ). On X₀∩e^⊥ we have Λ ≥ √10, so for small s the right side is a continuous compact map of a ball {‖φ‖_2 ≤ Cs} of X₀∩e^⊥ into itself (g is odd, so g(ψ) ∈ X₀). Schauder's theorem gives a fixed point. From Λφ = √2μ(e+φ−g(ψ)) − √2e =: h we get successively φ small (O(s)) in L², H¹, L⁴, W^{1,4}, L^∞, so ‖h‖_∞ ≤ Cs, and φ ∈ C^{0,3/4}, h ∈ C^{0,3/4} with bounded norm. By interpolation ‖h‖_{C^{0,1/4}} ≤ Cs^{2/3}, and (a) follows since Λ^{-1}: C^{0,1/4} → C^{1,1/4}. (b): F ≠ 0 only where |ψ_s| > s, so for z ∈ N_{7s/8} the distance to supp F is at least s/16, and the kernel of Λ^{-1} is smooth away from the diagonal.
(c) Take z₀ = (0,y₀); the other lines are the same. φ is odd in x and vanishes on the lines x ∈ πℤ and y ∈ πℤ. Hence |φ| ≤ Cs^{1/2}d_x d_y^{1/4}, where d_x, d_y are the distances of x and y to πℤ, and ∂_yφ = 0 on x ∈ πℤ, so |∂_yφ| ≤ Cs^{1/2}d_x^{1/4}. We have ∂_x∂_yφ(z₀) = ∂_xΛ^{-1}(∂_yh)(z₀) and |∂_xΛ^{-1}-kernel(ζ)| ≤ C(|ζ₁||ζ|^{-3}+1). Where |ψ_s| > s, |∂_yh| = |√2μ∂_yψ_s − √2∂_ye| ≤ Cs^{1/2}d_x^{1/4}, and this part contributes ≤ Cs^{1/2}∫(|ζ|^{−2+1/4}+1) ≤ Cs^{1/2}. Where |ψ_s| < s, |∂_yh| = √2|∂_ye| ≤ Cd_x; there |sin x sin y| ≤ s + Cs^{1/2}d_xd_y^{1/4}, hence d_x ≤ s^{1/2} or d_y ≤ Cs^{1/2}. The strips d_x ≤ s^{1/2} contribute ≤ C∫_{|ζ₁|≤s^{1/2}}ζ₁²|ζ|^{-3}dζ + Cs^{1/2} ≤ Cs^{1/2}, and the strips d_y ≤ Cs^{1/2} contribute ≤ C∫_{strip}|ζ|^{-1}dζ ≤ Cs^{1/2}log(1/s). ∎

Put θ_b = −F, ψ_b = Λ^{-1}θ_b = −ψ_s, u_b = ∇^⊥ψ_b = (∂_yψ_s, −∂_xψ_s). Since θ_b is a function of ψ_b, u_b·∇θ_b = 0. Let
 λ₀ = ∂_x∂_yψ_s(O) = 1+O(s^{1/4}), V₀(y) = u_{b,2}(0,y) = −∂_xψ_s(0,y).
By (c), V₀(y) = −sin y·(1+O(s^{1/4})) for 0 ≤ y ≤ π, and V₀(π−y) = V₀(y). Fix r₁ > 0 small (depending on s) so that {|x| ≤ r₁} ⊂ N_{s/8}. By (b) and the symmetries, for |x| ≤ r₁
 (4.1) u_{b,2}(x,y) = V₀(y) + O(x²d(y)), c|x|d(y) ≤ |ψ_s(z)| ≤ 2|x|d(y);
 (4.2) near O: ψ_s = λ₀xy + O(|x||y||z|²), so u_b = (λ₀x + O(|x||z|²), −λ₀y + O(|y||z|²)).
Let τ(y) = ∫_y^{π/2} dy′/|V₀(y′)| for 0 < y < π, extended by τ(−y) = τ(y), τ(0) = +∞. Then τ(π−y) = −τ(y), τ(y) = λ₀^{-1}log(1/y) + O(1) for small y > 0.
O is a hyperbolic point with the stable direction x = 0; the fluid comes down the axis x = 0 from the hyperbolic point O′ = (0,π).

### 4.2. The datum
Let f₀ be odd, smooth, non-decreasing on ℝ, concave on [0,∞), f₀ = 1 on [1,∞). Let P_a(y) = a/(π(y²+a²)) and Q = P_κ * f₀(·/h₀). Let q be the odd 2π-periodic function with q(π−y) = q(y) and q(y) = 1 − (1−Q(y))χ₀(y) for 0 ≤ y ≤ π/2, where χ₀ is a cut-off, 1 for y ≤ 1/10 and 0 for y ≥ 1/5. Since 0 ≤ 1−Q(y) ≤ Cκ/y for y ≥ 2h₀,
 (4.3) 0 ≤ 1−q(y) ≤ Cκ/d(y) for 0<y<π, d(y) ≥ 2h₀; |q| ≤ 1; |q′| ≤ C/h₀.
Let j be an even cut-off, j = 1 on [−s/16, s/16], j = 0 outside [−s/8, s/8], ϕ₀ = b q(y) j(ψ_s). The datum θ₀ is the convolution of θ_b+ϕ₀ with a radial mollifier at the scale κ^{10}. Then θ₀ ∈ C^∞∩𝒦 has mean zero, ‖θ₀‖_∞ ≤ C, ‖∇θ₀‖_∞ ≤ C(1+b/h₀) ≤ C, and |θ₀−θ_b−ϕ₀| ≤ Cκ^{9}. Errors of the size κ^{9} are far below everything that follows and will not be mentioned again. We write w_b = θ − θ_b.

### 4.3. Stability in L²: first bound
Let 𝒜(θ) = ∫_{𝕋²}(s|θ| + θ²/(2√2μ)) dz − ½⟨θ,Λ^{-1}θ⟩, Q_μ(w) = ½[‖w‖_2²/(√2μ) − ⟨w,Λ^{-1}w⟩], 𝒢(θ) = ∫(s|θ| − g(ψ_b)θ)dz ≥ 0.

**Lemma 2.** (i) 𝒜(θ) − 𝒜(θ_b) = 𝒢(θ) + Q_μ(θ−θ_b). (ii) Along (E): d/dt 𝒜(θ) ≤ κ‖θ‖_2² ≤ Cκ, d/dt⟨θ,Λ^{-1}θ⟩ = −2κ‖θ‖_2², and 𝓜(θ) := ∫_{(−π,π)²} yθ dz satisfies |d𝓜/dt| ≤ Cκℒ as long as ‖∇θ‖_∞ ≤ κ^{-1}. (iii) There is an absolute c₀ > 0 such that, for small s and w ∈ 𝒦, 2Q_μ(w) ≥ c₀‖w‖_2² − C(⟨w,e⟩² + 𝓜(w)²).
*Proof.* (i) With w = θ−θ_b, 𝒜(θ)−𝒜(θ_b) = ∫[s|θ|−s|θ_b| + (θ_b/(√2μ) − ψ_b)w] + Q_μ(w). Now θ_b/(√2μ) = f(ψ_b) = ψ_b − g(ψ_b), and s|θ_b| = g(ψ_b)θ_b, because θ_b ≠ 0 only where |ψ_b| > s, and there θ_b has the sign of ψ_b.
(ii) ‖θ‖_1 and ‖θ‖_2 do not increase; ⟨u·∇θ,ψ⟩ = 0. For 𝓜: u₂ = 0 at y = ±π, so ∫y u·∇θ = −∫u₂θ = −∫θ∂_xΛ^{-1}θ = 0. The 2π-periodic extension of y is Σ2(−1)^{k+1}sin(ky)/k, and Λ maps it to tan(y/2) (principal value). Hence ∫yΛθ = ∫tan(y/2)θ dz, and |θ| ≤ C min(1, κ^{-1}|y∓π|) near y = ±π, so the integral is ≤ Cℒ.
(iii) The modes in 𝒦 are cos jx sin ky (j+k odd) and sin jx sin ky (j+k even), k ≥ 1, j ≥ 0. So w = αe + Σ_{k odd}q_k sin ky + w₂, where w₂ has only frequencies ≥ √5, and ‖w‖_2² = π²α² + 2π²Σq_k² + ‖w₂‖_2². Further 𝓜(w) = 4π²Σ_{k odd}q_k/k, so |q₁| ≤ Σ_{k≥3 odd}|q_k|/k + C|𝓜(w)|. Let c_k = 1/√2 − 1/k. By Cauchy–Schwarz (Σ_{k≥3}|q_k|/k)² ≤ σΣ_{k≥3}c_kq_k² with σ = Σ_{k≥3 odd}(k²/√2−k)^{-1} < 0.52. Since (1−1/√2)·0.52 < 0.16 < 1, the negative term (1−1/√2)q₁² is absorbed: Σ_{k≥3}c_kq_k² − (1−1/√2)q₁² ≥ c(Σq_k²) − C𝓜(w)². The coefficient of ‖w₂‖² is at least 1/√2−1/√5−Cs > 0. Replacing 1/√2 by 1/(√2μ) changes the coefficients by O(s). ∎

**Lemma 3.** If s is small, then ‖w_b(t)‖_2² ≤ Cb for 0 ≤ t ≤ ℒ, as long as ‖∇θ‖_∞ ≤ κ^{-1}.
*Proof.* By Lemma 2 (i),(ii): Q_μ(w_b(t)) ≤ Q_μ(w_b(0)) + 𝒢(θ₀) − 𝒢(θ(t)) + Cκt. (4.4)
Here ‖w_b(0)‖_2 ≤ Cb and 𝒢(θ₀) ≤ 2s∫_{N_s}|θ₀| ≤ Cb. Next, ⟨θ,Λ^{-1}θ⟩ − ⟨θ_b,Λ^{-1}θ_b⟩ = 2⟨ψ_b,w_b⟩ + ⟨w_b,Λ^{-1}w_b⟩, ψ_b = −e−φ, and ⟨ψ_b,w_b(0)⟩ = 0 (ψ_b is odd in x and ϕ₀ is even in x). So
 (4.5) |⟨e,w_b(t)⟩| ≤ Cs‖w_b(t)‖_2 + C‖w_b(t)‖_2² + Cb² + Cκt.
Since θ_b is odd in x, 𝓜(θ_b) = 0, and |𝓜(w_b(t))| ≤ Cb + Cκℒt. (4.6)
Insert this in Lemma 2 (iii). For small s the term Cs²‖w_b‖² is absorbed, and c₀‖w_b‖²/2 ≤ C‖w_b‖⁴ + Cb as long as t ≤ ℒ. Since ‖w_b(0)‖_2 ≤ Cb, continuity in t gives the claim. ∎

### 4.4. The background material does not reach the grid
**Lemma 4.** Let n = 40. For 0 ≤ t ≤ ℒ, as long as ‖∇θ‖_∞ ≤ κ^{-1}, we have |θ| ≤ (n+4)b on N_{s/3}.
*Proof.* Let a_i = 3s/4 − (s/4)i/n (0 ≤ i ≤ n), a_i′ = (a_i+a_{i−1})/2, a_i″ = (a_i′+a_{i−1})/2 (i ≥ 1). Let χ_i be smooth and non-increasing on ℝ, χ_i = 1 for r ≤ a_i, χ_i = 0 for r ≥ a_i′ (for r ≥ 13s/16 if i = 0), χ̃_i = χ_i(ψ_s),
 v_i = (−θ−(2+i)b)₊, v_i⁺ = (θ−(2+i)b)₊, m_i(t) = ∫_{𝕋²}χ̃_iv_i dz, A_i = {−θ > (2+i)b}.
(In the cells with ψ_s > 0 the background is negative; m_i measures the negative material that has entered {ψ_s ≤ a_i}.) Let t* be the supremum of all t ≤ ℒ such that −θ ≤ (n+4)b on {ψ_s ≤ s/4} during [0,t]. By θ(x,−y) = −θ(x,y), ψ_s(x,−y) = −ψ_s(x,y),
 (4.7) θ ≤ (n+4)b on {ψ_s ≥ −s/4} for t < t*.
Let 1 ≤ i ≤ n and t < t*. We show
 (4.8) m_i′ ≤ C b^{1/3}(m_{i−1} + κ⁵).
We have m_i′ = ∫χ̃_i∂_tv_i, ∂_tv_i = −u·∇v_i + κ1_{A_i}Λθ.
*Viscosity.* For z ∈ A_i: Λθ(z) = ∫((−θ)(z′)−(−θ)(z))k(z−z′)dz′ ≤ ∫(v_i(z′)−v_i(z))k(z−z′)dz′. Let ω_i = ω_i(ψ_s) be a smooth cut-off, 1 for ψ_s ≤ a_i″, 0 for ψ_s ≥ a_{i−1}; so v_i = v_iω_i on supp χ̃_i. The part of v_i(z′) with the factor 1−ω_i(z′) lives at a distance ≥ c from supp χ̃_i; it contributes at most Cκ|A_i∩supp χ̃_i| ≤ C(κ/b)m_{i−1}, because v_{i−1} ≥ b on A_i and χ̃_{i−1} = 1 on supp χ̃_i. The rest is κ∫_{A_i}χ̃_i(−Λ(v_iω_i)) ≤ κ∫_{𝕋²}χ̃_i(−Λ(v_iω_i)) = −κ∫v_iω_iΛχ̃_i ≤ Cκm_{i−1}; we used that −Λ(v_iω_i) ≥ 0 at the points of supp χ̃_i outside A_i, where v_iω_i = 0.
*Transport.* ∫χ̃_i(−u·∇v_i) = ∫v_iu·∇χ̃_i = ∫v_i(u−u_b)·∇χ̃_i, since u_b·∇ψ_s = 0. The integration is over S_i = {a_i ≤ ψ_s ≤ a_i′} ⊂ {s/2 ≤ ψ_s ≤ 3s/4}, where χ̃_{i−1} = 1. Let ω̄ be a cut-off, 1 on N_{13s/16}, 0 outside N_{7s/8}. On N_s, θ_b = 0. Write w_b = (1−ω̄)w_b + ω̄θ and, with θ^{(i)} = max(−(2+i)b, min(θ,(2+i)b)), θ = θ^{(i)} − v_i + v_i⁺. The field u−u_b = ∇^⊥Λ^{-1}w_b is the sum of four parts.
 (1) From (1−ω̄)w_b: its support has a distance ≥ c from S_i, so the field is ≤ C‖w_b‖_2 ≤ Cb^{1/2} on S_i (Lemma 3). Contribution ≤ Cb^{1/2}m_{i−1}.
 (2) From ω̄[θ^{(i)} + min(v_i⁺,(n+4)b)], a function bounded by Cb: ∇^⊥Λ^{-1} has norm ≤ Cp on L^p, p ≥ 2. With p = ℒ the contribution is ≤ Cpb‖v_i1_{S_i}‖_{p′} ≤ Cℒb m_{i−1}^{1−1/ℒ} ≤ Cℒb(m_{i−1}+κ⁵) (if m_{i−1} ≥ κ⁵ then m_{i−1}^{−1/ℒ} ≤ e⁵; otherwise m_{i−1}^{1−1/ℒ} ≤ e⁵κ⁵).
 (3) From ω̄(v_i⁺−(n+4)b)₊: by (4.7) its support lies in {ψ_s < −s/4}, at a distance ≥ c from S_i. Contribution ≤ C‖w_b‖_2m_{i−1} ≤ Cb^{1/2}m_{i−1}.
 (4) From −ω̄v_i: let 𝐤 be the (odd) kernel of ∇^⊥Λ^{-1}, |𝐤(ζ)| ≤ C|ζ|^{-2}. Since ω̄ = 1 on S_i, antisymmetrization gives
 −½∬ω̄v_i(z)ω̄v_i(z′)𝐤(z−z′)·[∇χ̃_i(z)−∇χ̃_i(z′)]dzdz′, which is ≤ C∫_{S_i}v_i(z)∫ω̄v_i(z′)|z−z′|^{-1}dz′dz ≤ Cm_{i−1}‖ω̄v_i‖_{L³} ≤ Cm_{i−1}‖w_b‖_2^{2/3} ≤ Cb^{1/3}m_{i−1}; here |·|^{-1} ∈ L^{3/2}(𝕋²) and ω̄v_i ≤ |w_b| ≤ C.
This proves (4.8). At t = 0, −θ₀ ≤ 2b on {ψ_s ≤ 13s/16}, so m_i(0) = 0; also m_0 ≤ C. Hence m_i ≤ Cb^{1/3}ℒ(sup m_{i−1}+κ⁵), b^{1/3}ℒ ≤ κ^{1/8}, and m_n(t) ≤ Cκ⁵ for t < t*.
Suppose −θ(z,t) ≥ (n+3)b at a point with ψ_s(z) ≤ s/3, t < t*. By the Lipschitz bound v_n ≥ b/2 on the disc of radius bκ/2 about z, and this disc lies in {ψ_s ≤ s/2}. So m_n ≥ cb·b²κ² ≥ cκ^{7/2}, a contradiction. Hence −θ < (n+3)b on {ψ_s ≤ s/3} for t < t*, and by continuity t* = ℒ. The reflection y → −y gives the upper bound θ < (n+3)b on {ψ_s ≥ −s/3}. ∎

### 4.5. Sharper bounds
**Lemma 5.** For 0 ≤ t ≤ ℒ, as long as ‖∇θ‖_∞ ≤ κ^{-1}:
(i) ‖w_b(t)‖_2 ≤ Cbℒ; (ii) |u−u_b| ≤ Cbℒ on N_{s/4}; (iii) ∫_{N_{s/5}}|θ − b sgn(sin y)|dz ≤ Cb²ℒ².
*Proof.* Let W(t) = max_{[0,t]}‖w_b‖_2. *Step 1.* On N_{s/4}
 (4.9) |u−u_b| ≤ C(W+bℒ) =: ε_v.
Indeed, the part of w_b outside N_{s/3} is at a distance ≥ c and gives ≤ C‖w_b‖_2. On N_{s/3} we have w_b = θ, |θ| ≤ Cb by Lemma 4. In the singular integral the region |ζ| < κ³ gives ≤ Cκ³‖∇θ‖_∞ ≤ Cκ², the region κ³ < |ζ| < 1 gives ≤ Cbℒ.
*Step 2.* Let j₁ be an even cut-off, j₁ = 1 on [−s/8,s/8], j₁ = 0 outside [−s/5,s/5], 0 ≤ j₁ ≤ 1, let σ(y) = f₀(sin y/h₀), Ψ = j₁(ψ_s)(sσ(y)−ψ_b), and ℓ(t) = ∫Ψθ(t)dz. The integrand of 𝒢 is non-negative, |σ| ≤ 1 and g(ψ_b) = ψ_b on supp j₁(ψ_s); so 𝒢(θ(t)) ≥ ∫j₁(ψ_s)(s|θ|−ψ_bθ) ≥ ℓ(t). At t = 0, up to negligible errors, 𝒢(θ₀)−ℓ(0) = s∫(|ϕ₀|−σϕ₀) ≤ Cbh₀ = Cb², because σ = sgn(sin y) for |sin y| ≥ h₀ and ϕ₀σ ≥ 0. Therefore
 (4.10) 𝒢(θ₀) − 𝒢(θ(t)) ≤ Cb² + |ℓ(t)−ℓ(0)|.
We have ℓ′ = ∫θu·∇Ψ − κ∫θΛΨ. Since u_b·∇ψ_s = 0, u_b·∇Ψ = s j₁(ψ_s)u_{b,2}σ′(y), and |u_{b,2}| ≤ Cd(y), |σ′| ≤ Ch₀^{-1}1_{|sin y|≤h₀}; as |θ| ≤ Cb on N_{s/5}, this part of ∫θu·∇Ψ is ≤ Cb·h₀ = Cb². Further |∇Ψ| ≤ C(1+h₀^{-1}1_{|sin y|≤h₀}), so ∫|θ||u−u_b||∇Ψ| ≤ Cbε_v. Finally ∫|Ψ(z+j)+Ψ(z−j)−2Ψ(z)|dz ≤ C min(|j|²/h₀,|j|,1), hence ‖ΛΨ‖_1 ≤ Cℒ and κ|∫θΛΨ| ≤ Cκℒ. Altogether |ℓ(t)−ℓ(0)| ≤ Cℒ(b²+bε_v+κℒ).
*Step 3.* By (4.4), (4.10), Q_μ(w_b(0)) ≤ Cb², (4.5), (4.6), and Lemma 2 (iii), after absorbing Cs²‖w_b‖_2² and C‖w_b‖_2⁴ (Lemma 3), ‖w_b(t)‖_2² ≤ C(b²ℒ² + bℒW + κℒ²). As κ ≤ b², W² ≤ C(b²ℒ²+bℒW), so W ≤ Cbℒ. This is (i), and (4.9) gives (ii).
*Step 4.* Let j₂ be a cut-off, j₂ = 1 on [−s/5,s/5], j₂ = 0 outside [−s/4,s/4], Ξ = 1_{0<y<π}j₂(ψ_s), 𝓔(t) = ∫Ξ|θ−b|dz. The function β(θ) = |θ−b| satisfies ∂_tβ+u·∇β+κΛβ ≤ 0. Since u₂ = 0 for y ∈ πℤ, the transport term is ∫_{0<y<π}|θ−b|j₂′(ψ_s)(u−u_b)·∇ψ_s ≤ Cb·bℒ. The viscous term is κ·½∬(Ξ(z)−Ξ(z′))(β(z′)−β(z))k(z−z′)dzdz′; pairs on different sides of the lines y ∈ πℤ within N_{s/3} contribute ≤ Cκ∫_0^1r·min(κ^{-1}r,b)r^{-2}dr ≤ Cκbℒ, all other pairs contribute ≤ Cκ. So 𝓔(t) ≤ 𝓔(0)+Cℒ(b²ℒ+κ), and 𝓔(0) ≤ Cbh₀+Cκbℒ. With κ ≤ b² this gives (iii) for 0 < y < π, and the other half follows by oddness. ∎

### 4.6. A maximum principle with cut-offs
Let v be a smooth function near the axis, D_tv = −κΛv+S, where v is bounded and smooth on ℝ², and let χ(z,t) ≥ 0, χ ≤ 1, be a cut-off with compact support, smooth in z and Lipschitz in t, with
 (4.11) D_tχ ≤ 0 .
**Lemma 6.** V(t) = max(0, max_zχ(z,t)v(z,t)) satisfies for almost every t
 V′ ≤ sup_{supp χ(t)}|S| + κ sup_{z₀}J(z₀,t), J(z₀,t) = ∫(χ(z₀)−χ(z′))v(z′)k(z₀−z′)dz′ (principal value), where z₀ runs over the maximum points of χv with positive value.
*Proof.* V is Lipschitz, and at almost every t with V > 0, V′ = ∂_t(χv)(z₀) at every maximum point z₀. As ∇(χv)(z₀) = 0, V′ = vD_tχ+χD_tv ≤ χ(S−κΛv) at z₀, and −χ(z₀)Λv(z₀) = ∫[χ(z′)v(z′)−χ(z₀)v(z₀)]k + J ≤ J. ∎
If |v| ≤ m on the disc B(z₀,r) and v is Lipschitz with constant ≤ κ^{-2}, |∇²χ| ≤ κ^{-2}, then the part of J from B(z₀,r) is ≤ Cmℒ‖∇χ(t)‖_∞ + κ: for |z′−z₀| < κ⁴ write v(z′) = v(z₀)+O(κ^{-2}|z′−z₀|) and use the principal value, for |z′−z₀| > κ⁴ integrate |z′−z₀|^{-2}. (4.12)

*The cut-offs.* They are supported in {|x| < r₁, |y| < π} and are products of factors of the following kinds. On N_{s/4} we use |u−u_b| ≤ Cbℒ.
 (a) χ_a = χ⁰(ψ_s/a(t)), χ⁰ even, 1 on [−1,1], 0 outside [−2,2], non-increasing in |r|, a(t) = a(2−t/ℒ), a ≥ bℒ³. With r = ψ_s/a(t), sgn(r)D_tr ≥ −Cbℒ/a(t) + |r|a/(ℒa(t)) ≥ 0 for |r| ≥ 1. So D_tχ_a ≤ 0.
 (b) χ_X(x), even, 1 for |x| ≤ X, 0 for |x| ≥ X′, where X < X′ ≤ 2X, X ≥ bℒ², X ≥ C₀a; it is used for |y| ≤ π/2 only. On the support of χ_a we have |x| ≤ Ca ≤ X for π/4 ≤ |y| ≤ 3π/4, so the factor may be dropped for |y| ≥ π/2. Where χ_X′ ≠ 0 and |ψ_s| ≤ 4a, |y| ≤ Ca/X is small, and by (4.2) x u₁ ≥ λ₀x²/2 − Cbℒ|x| > 0. So D_tχ_X = u₁χ_X′ ≤ 0 (X′ ≤ r₁ small).
 (c) χ_c = χ¹(τ(|y|)−(1+ν)t+A), χ¹ non-decreasing, 0 for r ≤ 0, 1 for r ≥ 1. By (4.1), D_tτ(y) = −u₂/|V₀(y)| ≤ 1+C(x²+bℒ/d(y)) for y > 0. So D_tχ_c ≤ 0 if x² and bℒ/d(y) are small compared with ν where χ_c′ ≠ 0.
 (d) χ_b = χ²(y/y_b(t)) (only for functions on y > 0), χ² non-decreasing, 0 for r ≤ 1/2, 1 for r ≥ 1; y_b is Lipschitz, bℒ² ≤ y_b ≤ 1/4 and y_b′ ≥ −(λ₀/2)y_b, y_b′ ≤ 0. For y_b/2 ≤ y ≤ y_b and |x| ≤ r₁, u₂ ≤ −0.8λ₀y, so D_t(y/y_b) = (u₂ − y y_b′/y_b)/y_b < 0 and D_tχ_b ≤ 0.

### 4.7. The strain at O, the time T, and the comparison front
For z′ = (x′,y′) let z̄′ = (x′,−y′), r = |z−z′|. For bounded f, odd in y, Lipschitz near z,
 u₂[f](z) = ∫_{y′>0}𝒦(z,z′)f(z′)dz′, 𝒦(z,z′) = −((x−x′)/2π)(|z−z′|^{-3} − |z−z̄′|^{-3}) (principal value at z).
Since |z−z̄′|² = r²+4yy′, for y,y′ > 0
 (4.13) |𝒦| ≤ C min(r^{-2}, yy′r^{-4}), |k(z−z′)−k(z−z̄′)| ≤ C min(r^{-3}, yy′r^{-5}).
The integral converges absolutely at infinity. For f ∈ L² it is ∂_xΛ^{-1}f. For θ it is u₂: apply this to θχ(·/R) and let R → ∞ (θ has no zero mode; each exponential e^{iξ·z}, ξ ≠ 0, converges locally uniformly on the Fourier side as well). If f depends on y only, u₂[f] = 0. (4.14)
Moreover 𝒦(z,z′) = yK₁(z′)+O(|y||z||z′|^{-4}) for |z| ≤ |z′|/2, K₁(z′) = 3x′y′/(π|z′|⁵). (4.15)

*Definition.* λ(t) = −∫_{y′>0, max(|x′|,y′)>ℓ₁}K₁(z′)θ(z′,t)dz′.
Since θ_b = 0 near O, (4.2) and (4.15) give λ₀ = −∫_{y′>0}K₁θ_b. In λ(t)−λ₀ we may subtract b sgn(sin y′) on N_{s/5}, a set that is symmetric in x′, because K₁ is odd in x′. By Lemma 5
 (4.16) |λ(t)−λ₀| ≤ C(ℓ₁^{-3}b²ℒ²+bℒ) ≤ κ^{1/5}, 0 ≤ t ≤ ℒ;
the exponent of ℓ₁^{-3}b² is 1/2−3η−3ϵ ≥ 2/7.
Let R_t = exp∫_0^tλ and define T by R_T = b/κ = κ^{−1/2−η}. As λ ≥ 0.9 and 1/2+η < 4/7, T < ℒ; and ½e^{λ₀t} ≤ R_t ≤ 2e^{λ₀t} on [0,T].
Let κ̃′ = −λκ̃+κ, κ̃(0) = κ; then κ/2 ≤ κ̃ ≤ 2κ. Put h_t = h₀/R_t (so h_T = κ), δ = δ_t = h_t+κ, and
 B(y,t) = b⁺(P_{κ̃(t)} * f₀(·/h_t))(y), y ∈ ℝ, w = θ−B.
On the Fourier side one checks that
 (4.17) B_t − λ(t)yB_y + κΛB = 0.
**Lemma 7.** B is odd and increasing in y, B_y is even and decreasing in |y|, |B| < b⁺, and
 (a) cκb(|y|+δ)^{-2} ≤ B_y ≤ Cb(|y|+δ)^{-1}, and B_y ≤ Cκb/y² for |y| ≥ 2h_t;
 (b) cκb/y ≤ b⁺−B(y) ≤ Cκb/y for y ≥ 2δ.
*Proof.* B_y = b⁺P_{κ̃}*g_h with g_h = f₀′(·/h_t)/h_t, which is even, decreasing in |y|, supported in [−h_t,h_t] and has the integral 2; a convolution of two even functions decreasing in |y| has the same properties. Lower bound in (a): P_{κ̃}(y−y′) ≥ cκ/((|y|+h_t)²+κ²) for |y′| ≤ h_t. Upper bounds: B_y ≤ Cb min(1/κ,1/h_t) ≤ Cb/δ, |y|B_y(y) ≤ ∫_0^{|y|}B_y ≤ 2b, and P_{κ̃}(y−y′) ≤ Cκ/y² if |y| ≥ 2h_t, |y′| ≤ h_t. (b): b⁺−B(y) = b⁺∫(1−f₀((y−y′)/h_t))P_{κ̃}(y′)dy′, where the first factor vanishes for y′ ≤ y−h_t, is at most 2, and is at least 1 for y′ ≥ y. ∎
At t = 0, θ₀ = bQ and B = b⁺Q for |x| ≤ r₁, |y| ≤ 1/10, so w(0) = −2H_*Q there. (4.18)

### 4.8. The plateau: first bound
From now on r₁ is so small, depending on s and η, that Cr₁² ≤ ν/4 in (c) of 4.6.
**Lemma 8.** Let t₁ ∈ [0,T], y_c ∈ [κ^{−ϵ/2}Y₀,π), A = (1+ν)t₁−τ(y_c), d_A = min(1,e^{−λ₀A}), and let bℒ³ ≤ a ≤ κ^{2ϵ}d_A, C₀a ≤ X ≤ r₁/2. Let U be the set of all z with |x| ≤ r₁/2, |ψ_s| ≤ a, |y| ≤ y_c, and |x| ≤ X if |y| ≤ π/2. Then θ(·,t₁) ≤ b+Cκℒ on U and θ(·,t₁) ≥ b−Cκℒ on U∩{y ≥ Y₀}. The constant C does not depend on t₁, y_c, a, X.
*Proof.* Take χ = χ_aχ_Xχ_c with X′ = 2X and with A+1 in place of A in χ_c, and v = θ−b; for the lower bound v = b−θ and the additional factor χ_b with y_b = Y₀. At the time t₁ and on U all factors are 1 (for χ_c because τ(|y|)−(1+ν)t₁+A+1 ≥ 1 if |y| ≤ y_c). On supp χ(t), τ(|y|) ≥ (1+ν)t−A−1 ≥ −A−1, so π−|y| ≥ cd_A, and for |y| ≥ π/2 we get |x| ≤ Ca/d_A ≤ Cκ^{2ϵ}. Where χ_c′ ≠ 0, τ(|y|) ≤ (1+ν)t−A ≤ τ(y_c), so |y| ≥ y_c, d(y) ≥ c min(y_c,d_A) and bℒ/d(y) ≤ C(κ^{ϵ/2}+κ^{2ϵ}); so (4.11) holds. All scales of χ are ≥ cY₀: a ≥ Y₀, X ≥ a, d_A ≥ a, y_c ≥ Y₀. So ‖∇χ‖_∞ ≤ C/Y₀. Since |v| ≤ Cb on N_{s/3} and |v| ≤ C elsewhere, at a distance ≥ c from supp χ, (4.12) gives J ≤ C(bℒ/Y₀+1) ≤ C. Here S = 0. Finally θ₀ ≤ b near the grid and, by (4.3), b−θ₀ ≤ Cκb/d(y) ≤ Cκb/min(Y₀,d_A) ≤ κ on supp χ(0) if y ≥ Y₀/2. Lemma 6 gives V(t₁) ≤ κ+CκT. ∎

**Corollary.** (α) For t ≤ T, |x| ≤ ℓ₁, |y| ≤ ℓ₁: θ ≤ b+Cκℒ, and |θ−b| ≤ Cκℒ if y ≥ Y₀.
(β) Let a₂ = κ^{2η+4ϵ}. For 0 ≤ t ≤ t₁ ≤ T and all z with |x| ≤ r₁/2, |ψ_s| ≤ a₂, |y| < π, τ(|y|) ≥ τ(8Y)−2−(1+ν)(t₁−t): θ(z,t) ≤ b+Cκℒ, and |θ(z,t)−b| ≤ Cκℒ if y ≥ Y₀.
*Proof.* (α) y_c = X = ℓ₁, a = 8ℓ₁² (|ψ_s| ≤ 2ℓ₁² there). Since e^{λ₀T} ≤ 2b/κ, d_A ≥ c min(1,κ^{(1+ϵ)(1/2+η)}/ℓ₁), and 8ℓ₁³ = 8κ^{1/2+η+3ϵ} ≤ κ^{2ϵ}cκ^{(1+ϵ)(1/2+η)} because 3ϵ > 2ϵ+ϵ(1/2+η); also ℓ₁² ≥ bℒ³. (β) Apply the lemma at the time t with X = r₁/2, a = a₂ and τ(y_c) = τ(8Y)−2−(1+ν)(t₁−t). Then y_c ≥ 8Y, A = (1+ν)t₁−τ(8Y)+2, d_A ≥ cκ^{(1+ϵ)(1/2+η)}/Y = cκ^{2η+ϵ+ϵ(1/2+η)}, and a₂ ≤ κ^{2ϵ}d_A. ∎
By oddness −θ satisfies the same bounds at the reflected points. With Lemma 7 (b): |w| ≤ Cκℒ at all points of (α), (β) with |y| ≥ Y₀. (4.19)

### 4.9. The velocity near O
Let N be a large integer depending on ϵ, ρ_i = 2ρ−iρ/N (−1 ≤ i ≤ N), ρ_i⁺ = ρ_i+ρ/(2N), D_i = {|x| ≤ ρ_{i−1}, |y| ≤ 2Y} (i ≥ 0), and
 𝗆_i(t) = ‖∫_0^{Y/8}y|w(·,y,t)|dy‖_{L²(|x|≤ρ_{i−1})}.
**Lemma 9.** Let t ≤ T, 0 ≤ i ≤ N, |x| ≤ ρ_i⁺.
(i) For |y| ≤ Y: u₂(z)+λ(t)y = u₂[w1_{D_i}](z)+E(z), |E(z)| ≤ ε₂|y|.
(ii) For Y/4 ≤ |y| ≤ ρ: |u₂(z)+λ(t)y| ≤ ε₂|y|+C|y|^{−5/2}𝗆_i(t).
(iii) For |y| ≤ Y: |∫_{z′∉D_i}w(z′)k(z−z′)dz′| ≤ Γ|y| with κYΓ ≤ κ^{1/6}H_*.
*Proof.* Let y > 0. By (4.14) u₂ = u₂[w]. We split {y′ > 0}∖D_i into
 (A) |x′| ≤ ρ_{i−1}, 2Y < y′ ≤ ℓ₁; (B) ρ_{i−1} < |x′| ≤ ℓ₁, y′ ≤ ℓ₁; (C) max(|x′|,y′) > ℓ₁.
In (A) |w| ≤ Cκℒ by (4.19). In (B) |x−x′| ≥ cρ, |w| ≤ Cb for y′ ≤ Y₀ and |w| ≤ Cκℒ for y′ ≥ Y₀. In (C)∩N_{s/5}, w = (θ−b sgn(sin y′))+(b sgn(sin y′)−B); the first term is controlled by Lemma 5 (iii), the second is ≤ 3b1_{|y′|≤4h₀}+Cκb/|y′|+2H_* for |y′| ≤ π and ≤ 3b for |y′| > π. In (C)∖N_{s/5}, w = θ_b+w_b−B.
(i) By (4.13), (A) gives ≤ Cyκℒ/Y, (B) gives ≤ Cy(bY₀²ρ^{-3}+κℒ/ρ). In (C) we use (4.15). The main term is y∫_{(C)}K₁w = y∫_{(C)}K₁θ = −λ(t)y, since B is even in x′. The remainder is the sum of: O(yρ²) from θ_b (u₂[θ_b] = u_{b,2} is odd in y, even in x, smooth near O); O(yρbℒ) from w_b and B outside N_{s/5}; O(yρℓ₁^{-4}b²ℒ²) from θ−b sgn(sin y′); O(yρ(bh₀ℓ₁^{-3}+κbℒℓ₁^{-3}+H_*ℓ₁^{-2}+b)) from b sgn(sin y′)−B. The largest exponents: ρℓ₁^{-4}b² has the exponent 2/9+1−2η−(4/3)(1/2+η)−4ϵ, which exceeds 1/4+η/2+6ϵ by 11/36−23η/6−10ϵ ≥ 1/36+28ϵ; bY₀²ρ^{-3}: 5/6−3η > 0.6; κ/Y: 1/2+η+ϵ; ρ²: 4/9. All are larger than 1/4+η/2+6ϵ ≤ 0.3.
(ii) Now z may lie near points of (A) or D_i. The disc |z′−z| ≤ y/2 contains only points with y′ ≥ Y/8 ≥ Y₀, |w| ≤ Cκℒ, and w is Lipschitz with a constant ≤ κ^{-2}; it gives ≤ Cκℒ². The set |x′| ≤ ρ_{i−1}, y′ ≤ Y/8 gives, since r ≥ y/2 and |𝒦| ≤ Cy′r^{-3} there, ≤ C∫r^{-3}(∫_0^{Y/8}y′|w|dy′)dx′ ≤ Cy^{−5/2}𝗆_i. The rest of |x′| ≤ ρ_{i−1}, y′ ≤ ℓ₁ gives ≤ Cκℒ∫_{r>y/2}min(r^{-2},yy′r^{-4})dz′ ≤ Cκℒ². (B) and (C) are as in (i). Finally κℒ² ≤ κ^{ϵ/2}ε₂Y.
(iii) By the second bound in (4.13): (A) gives ≤ CyκℒY^{-2}; (B) gives ≤ Cy(bY₀²ρ^{-4}+κℒρ^{-2}); (C)∩N_{s/5} gives ≤ Cy(ℓ₁^{-4}b²ℒ²+bh₀²ℓ₁^{-4}+κbℒℓ₁^{-3}+H_*ℓ₁^{-2}+b); outside N_{s/5} the function ∫θ_b(z′)k(z−z′)dz′ is smooth near O and odd in x and in y, so it is O(|x|y) = O(ρy), and w_b, B give O(ybℒ). So Γ is C times the sum of these coefficients. The exponents of κY·κ/Y², κY·b³ρ^{-4}, κYℓ₁^{-4}b², κYρ are 3/2+η+ϵ, 19/9−4η−ϵ, 11/6−13η/3−5ϵ, 31/18−η−ϵ. They exceed the exponent 5/4+η/2+6ϵ of H_* by more than 1/6. The other terms are smaller. ∎

### 4.10. The plateau near the box: sharp bound
**Lemma 10.** Let t₁ ≤ T.
(i) θ(·,t₁) ≤ b+H_* on {|x| ≤ ρ_{−1}, |y| ≤ 4Y}.
(ii) Let 0 ≤ i ≤ N, |x₁| ≤ ρ_i, Y/2 ≤ |y₁| ≤ 4Y. Then
 |w(z₁,t₁)| ≤ 4H_* + Cκ∫_0^{t₁}y_b(t)^{−7/2}𝗆_i(t)dt, y_b(t) = min(1/4, (Y/2)e^{λ₀(t₁−t)/2}).
(iii) In (ii), |w(z₁,t₁)| ≤ ½(b⁺−B(|y₁|,t₁)).
*Proof.* Let A₁ = (1+ν)t₁−τ(4Y)+1, d₁ = min(1,e^{−λ₀A₁}). As in Corollary (β), d₁ ≥ cκ^{2η+2ϵ}. Let χ = χ_aχ_Xχ_c, where χ_a has a = bℒ³, χ_c has the constant A₁, and X = ρ_{−1}, X′ = 2.5ρ in (i), X = ρ_i, X′ = ρ_i⁺ in (ii). At t₁ these factors are 1 at the points in question (|ψ_s| ≤ 2|x||y| ≤ 24ρY ≤ bℒ³). On supp χ(t): |ψ_s| ≤ 4bℒ³, τ(|y|) ≥ τ(4Y)−1−(1+ν)(t₁−t), so π−|y| ≥ cd₁; for |y| ≥ π/2, |x| ≤ Cbℒ³/d₁ is small. Where χ_c′ ≠ 0, |y| ≥ cY and d(y) ≥ c min(Y,d₁), so bℒ/d(y) → 0; there |x| ≤ 2.5ρ or |x| ≤ Cbℒ³/d₁. So (4.11) holds. All scales of χ (bℒ³, ρ/(2N), Y, d₁) are ≥ cb, so ‖∇χ‖_∞ ≤ C/b.
*A remark on discs.* Let z₀ ∈ supp χ(t) and c₃ small. If |y₀| ≤ ℓ₁/2, then B(z₀,ℓ₁/4) ⊂ {|x′|,|y′| ≤ ℓ₁}, because |x₀| ≤ 2.5ρ. If |y₀| > ℓ₁/2, then B(z₀,c₃ℓ₁) is contained in the set of Corollary (β) (at the time t): |ψ_s(z′)| ≤ 4bℒ³+2c₃ℓ₁ ≤ a₂, and |τ(|y′|)−τ(|y₀|)| ≤ Cc₃ℓ₁/d(y₀) ≤ 1, while τ(4Y)−1 > τ(8Y)−2+1. Here d(y₀) ≥ c min(ℓ₁,d₁) ≥ cℓ₁. (4.20)

(i) v = θ−b. Let N′ = N_{s/5} and v₊ = max(v,0). At a maximum point z₀ of χv with value V > 0, χv₊ ≤ V, so
 −χ(z₀)Λv(z₀) = ∫(χ(z₀)v(z′)−V)k ≤ ∫_{N′}(χ(z₀)−χ(z′))v₊(z′)k dz′ + χ(z₀)∫_{ℝ²∖N′}v(z′)k dz′ (k = k(z₀−z′), principal values). Discs of radius c₃ℓ₁: v₊ ≤ Cκℒ by (4.20), contribution ≤ Cκℒ²/b by (4.12) (v₊ is Lipschitz). Outside the disc, in N′: v₊ ≤ |θ−b sgn(sin y)|, contribution ≤ Cℓ₁^{-3}b²ℒ² by Lemma 5 (iii). Outside N′: v = θ_b+w_b−b; ∫_{ℝ²∖N′}θ_b(z′)k(z₀−z′)dz′ is smooth near the axis and odd in x₀, y₀ and about y₀ = π, so it is ≤ C|x₀|d(y₀) ≤ C|ψ_s(z₀)| ≤ Cbℒ³; the rest is ≤ C(‖w_b‖_2+b) ≤ Cbℒ. Hence V′ ≤ C(κ²ℒ²/b+κℓ₁^{-3}b²ℒ²+κbℒ³). The exponents are 3/2+η, 3/2−3η−3ϵ, 3/2−η, and 3/2−3η−3ϵ−(5/4+η/2+6ϵ) = (7/2)(1/14−η)−9ϵ = 26ϵ. As V(0) = 0 up to negligible errors, V(t₁) ≤ H_*.

(ii) By oddness let y₁ > 0. Take v = ±w on y > 0 and the additional factor χ_b with the y_b(t) of the lemma; it is 1 at (z₁,t₁), and y_b′ ≥ −(λ₀/2)y_b. By (4.17), D_tw = −κΛw−(u₂+λy)B_y. We estimate the three sources in Lemma 6 at z₀ ∈ supp χ(t); note y₀ ≥ y_b(t)/2 ≥ Y/4.
 *(1) S = −(u₂+λy)B_y.* B_y ≤ Cκb/y₀² by Lemma 7. If y₀ ≤ ρ, Lemma 9 (ii) gives |S| ≤ Cκbε₂/y₀+Cκb y₀^{−9/2}𝗆_i ≤ Cκ^{1+ϵ}ε₂+Cκy₀^{−7/2}𝗆_i, and κ^{1+ϵ}ε₂ = κ^ϵH_*. If y₀ ≥ ρ, then |u₂+λy₀| ≤ C(y₀³+x₀²y₀+bℒ+κ^{1/5}y₀) by (4.1), (4.2), (4.16) and Lemma 5, and |S| ≤ C(κb+κb²ℒρ^{-2}+κ^{6/5}bρ^{-1}); the exponents 3/2−η, 14/9−2η, 1.47−η are larger than that of κ^ϵH_*.
 *(2) J from the disc about z₀ of radius r₀ = min(y₀/4,c₃ℓ₁).* There y′ ≥ 3Y/16 ≥ Y₀ and by (4.20), (4.19) |w| ≤ Cκℒ. Contribution to κJ: ≤ Cκ(κℒ²/b+κ), of size κ^{3/2+η}ℒ².
 *(3) J from |z′−z₀| ≥ r₀.* First let y₀ ≤ ℓ₁/2 and consider the points with |x′|, |y′| ≤ ℓ₁. The set |x′| ≤ ρ_{i−1}, |y′| ≤ Y/8, where χ = 0, contributes χ(z₀)∫w k; by oddness and (4.13) this is ≤ C∫∫_0^{Y/8}y₀y′|w|(|x₀−x′|²+y₀²)^{−5/2}dy′dx′ ≤ Cy₀^{−7/2}𝗆_i. The set ρ_{i−1} < |x′| ≤ ℓ₁, |y′| ≤ Y₀ contributes in the same way ≤ Cb y₀Y₀²max(ρ,y₀)^{−4} ≤ CbY₀²ρ^{-3}, since |x₀−x′| ≥ cρ if y₀ ≤ ρ and by the distance y₀/2 if y₀ > ρ. At the remaining points |w| ≤ Cκℒ and the distance is ≥ cY; contribution ≤ Cκℒ/Y. Next, the points outside this square, or, if y₀ > ℓ₁/2, all points: the distance is ≥ cℓ₁. In N′ we write w = (θ−b sgn(sin y′))+(b sgn(sin y′)−B): the first term gives ≤ Cℓ₁^{-3}b²ℒ²; the second is ≤ 3b1_{|y′|≤4h₀}+Cκb/|y′|+2H_* for |y′| < π and gives ≤ C(bh₀ℓ₁^{-2}+κbℒℓ₁^{-2}+H_*ℓ₁^{-1}), and ≤ 3b for |y′| > π, where the distance is ≥ π−y₀ ≥ cd₁, and gives ≤ Cb/d₁. Outside N′, as in (i): ≤ Cbℒ³. So these points contribute to κJ at most C(κ^{5/2−3η}ρ^{-3}ℒ⁴ + κ²ℒ/Y + κℓ₁^{-3}b²ℒ² + κb²ℓ₁^{-2} + κH_*ℓ₁^{-1} + κb/d₁ + κbℒ³) plus Cκy₀^{−7/2}𝗆_i. The exponents (without ℒ) are 11/6−3η, 3/2+η+ϵ, 3/2−3η−3ϵ, 2−2η−(1+2η)/3−2ϵ, (that of H_*)+0.8, 3/2−3η−2ϵ, 3/2−η; all exceed the exponent of H_* by at least 26ϵ or by 1/10.
 *Initial value.* On supp χ(0): for y ≤ 1/10, w = −2H_*Q; for y ≥ 1/10, |w| ≤ 2H_*+Cκb+Cκb/(π−y) ≤ 2H_*+Cκb/d₁. So V(0) ≤ 3H_*.
 With Lemma 6, y₀ ≥ y_b(t)/2 and t₁ ≤ ℒ we get (ii).
(iii) In (ii) we may replace Cy₀^{−7/2}𝗆_i by Cy₀^{-3}sup_x∫_0^{Y/8}y|w|dy ≤ CY^{-3}(bY₀²+κℒY²) ≤ CY^{-3}bY₀². So |w(z₁,t₁)| ≤ 4H_*+Cκℒ·κ^{3ϵ}ℒ⁴, while b⁺−B ≥ cκb/Y = cκ^{1+ϵ} by Lemma 7 (b). ∎

### 4.11. The functional
Let t ≤ T. By Lemma 10 (i) and oddness |θ| ≤ b+H_* < b⁺ on {|x| ≤ ρ_{−1}, |y| ≤ 4Y}. Let 𝒴(·,t): (−b⁺,b⁺) → ℝ be the inverse function of B(·,t), Z = 𝒴(θ(z,t),t), so θ = B(Z,t), and
 (4.21) p(z,t) = ∫_{B(y,t)}^{θ(z,t)}(𝒴(q,t)−y)dq = ∫_y^Z(θ−B(y′))dy′ = |∫_y^Z|y′−y|B_y(y′)dy′| ≥ 0.
(The second form follows by the substitution q = B(y′) and integration by parts.) p is even in y. By Lemma 7 (b) and b⁺−θ ≥ H_*, |Z| ≤ Z_max := Cκb/H_*. (4.22)

**Lemma 11.** Let 0 ≤ i ≤ N, p^♭ = p on D_i, p^♭ = 0 outside D_i. At the interior points z of D_i
 D_tp + κΛp^♭ ≤ −λ(t)p − w(u₂+λ(t)y) + κ(Z−y)∫_{z′∉D_i}w(z′)k(z−z′)dz′.
*Proof.* *Transport.* From (4.21), ∂p/∂θ = Z−y, ∂p/∂y|_{θ,t} = −(θ−B) = −w, and the t-derivative at fixed θ, y is ∫_B^θ𝒴_tdq. Differentiating B(𝒴(q,t),t) = q and using (4.17), 𝒴_t = −λ𝒴+κ(ΛB/B_y)(𝒴), so ∫_B^θ𝒴_tdq = −λ(p+yw)+κ∫_y^ZΛB(y′)dy′. With D_tθ = −κΛθ:
 D_tp = −λp − w(u₂+λy) − κ[(Z−y)Λθ − ∫_y^ZΛB dy′].
*Dissipation.* Let θ^♭ = θ on D_i, θ^♭ = B outside, Z^♭ = 𝒴(θ^♭), so Z^♭ = y and p^♭ = 0 outside D_i. Let 𝔅 be a primitive of B, z′ = z+(a,σ), Z′ = Z^♭(z′), θ′ = θ^♭(z′) = B(Z′). From p = (Z−y)θ−𝔅(Z)+𝔅(y), and the same for z′,
 (Z−y)(θ−θ′) − ∫_y^Z(B(s)−B(s+σ))ds − (p(z)−p^♭(z′)) = 𝔅(Z+σ)−𝔅(Z′)−B(Z′)(Z+σ−Z′) ≥ 0,
because 𝔅 is convex. (All terms with 𝔅(y), 𝔅(Z), 𝔅(y+σ) cancel.) Multiply by k and integrate: (Z−y)Λθ^♭(z)−∫_y^ZΛB ≥ Λp^♭(z). Finally Λθ(z)−Λθ^♭(z) = −∫_{z′∉D_i}w(z′)k(z−z′)dz′. ∎

**Lemma 12.** Let |x| ≤ ρ_{−1}, |y| ≤ 2Y, L = |Z−y|, a_y = |y|+δ_t.
(a) w² ≤ Cbp/a_y. (b) |w||y| ≤ C(κbp)^{1/2}+8p if |y| ≥ 4h_t, and |w||y| ≤ C(bh_tp)^{1/2} if |y| ≤ 4h_t.
(c) p ≥ cκb min(1,L²/a_y²). (d) If |y| ≥ Y/2 and |w| ≤ ½(b⁺−B(|y|)), then p ≤ Cw²y²/(κb).
(e) ∫_{−2Y}^{2Y}p dy ≤ CbY₀². (f) (∫_0^{Y/8}y|w|dy)² ≤ CbY₀²∫_0^{Y/8}p dy.
*Proof.* Let y ≥ 0. From the first form in (4.21), p ≥ w²/(2sup B_y), the supremum over the segment between y and Z. (4.23)
If Z < y/2, then |y′−y| ≥ y/4 for y′ ∈ [Z,3y/4], and ∫_{3y/4}^yB_y ≤ ∫_{y/2}^{3y/4}B_y since B_y decreases; so |w| = ∫_Z^yB_y ≤ 2∫_Z^{3y/4}B_y ≤ 8p/y. (4.24)
(a) For y ≤ δ use (4.23) and B_y ≤ Cb/δ. For y > δ, Z ≥ y/2 use (4.23) and B_y ≤ Cb/y on [y/2,∞). For Z < y/2 use (4.24) and |w| ≤ 3b. (b) For y ≥ 4h_t, Z ≥ y/2: B_y ≤ Cκb/y² on [y/2,∞), and (4.23); for Z < y/2: (4.24). For y ≤ 4h_t: (a) and y²/a_y ≤ y.
(c) If |y′−y| ≤ min(L,a_y), then B_y(y′) ≥ cκb/a_y² by Lemma 7 (a); integrate |y′−y|. (d) The number b⁺−θ = b⁺−B(Z) lies between ½ and 3/2 times b⁺−B(y), so Z ≍ y by Lemma 7 (b), B_y ≥ cκb/y² on the segment, L ≤ C|w|y²/(κb), and p ≤ L|w|.
(e) If |y| ≤ Y₀: p ≤ ∫_{|q|≤b+H_*}|𝒴(q)|dq+|y||w| ≤ 2∫_0^{Z_max}sB_y(s)ds+CbY₀ ≤ C(bδ+κbℒ+bY₀) ≤ CbY₀. If Y₀ ≤ y ≤ 2Y: θ ≥ b−Cκℒ by (4.19), so Z > 0; if Z ≥ y then p ≤ ∫_y^{Z_max}(b⁺−B) ≤ Cκbℒ, if Z < y then p = ∫_Z^y(B−θ) ≤ y(b⁺−θ) ≤ Cκℒy. So the integral is ≤ C(bY₀²+κℒY²) ≤ CbY₀². (f) By (b), Cauchy–Schwarz and (e): the left side is ≤ C(κbY+bh_t²)∫p+128(∫p)² ≤ CbY₀²∫p, as κY ≤ Y₀². ∎

Let χ_i(x) be an even cut-off, non-increasing in |x|, 1 for |x| ≤ ρ_i, 0 for |x| ≥ ρ_i⁺, with derivatives of the order m bounded by Cρ^{−m}, and ζ(y) even, non-increasing in |y|, 1 for |y| ≤ Y/2, 0 for |y| ≥ Y, |ζ^{(m)}| ≤ CY^{−m}. Let
 𝒫_i(t) = ∫∫χ_iζp dz (0 ≤ i ≤ N), 𝒫_{−1}(t) = ∫∫_{|x|≤ρ_{−1},|y|≤Y}p dz, I_i(t) = ∫∫_{|x|≤ρ_i,Y/2≤|y|≤2Y}p dz.
Then ∫∫_{D_i}p ≤ 𝒫_{i−1}+I_{i−1} for 1 ≤ i ≤ N, since D_i = {|x| ≤ ρ_{i−1}, |y| ≤ 2Y}.

**Proposition 13.** For 1 ≤ i ≤ N and 0 ≤ t ≤ T
 𝒫_i′ ≤ −(λ−Cκ^ϵ)𝒫_i + Cκ^ϵ𝒫_{i−1} + CI_{i−1} + Cκ^{−ϵ}ε₂²ρb(κY+h_t²) + Cκ^{−ϵ}ρY³H_*²/(κb).
*Proof.* 𝒫_i′ = ∫∫χ_iζD_tp+∫∫p u·∇(χ_iζ). Insert Lemma 11 and Lemma 9 (i), (iii).
 1. −λ∫∫χ_iζp = −λ𝒫_i.
 2. ∫∫pζu₁χ_i′ ≤ 0: for ρ ≤ |x| ≤ ρ_i⁺, |y| ≤ Y we have xu₁ ≥ λ₀x²/2−Cbℒ|x| > 0 by (4.2) and Lemma 5 (ii).
 3. ∫∫pχ_iu₂ζ′ ≤ CI_{i−1}, since |u₂| ≤ C(|y|+bℒ) ≤ CY.
 4. −∫∫χ_iζwE ≤ ε₂∫∫χ_iζ|w||y| ≤ Cε₂𝒫_i+Cε₂(ρb(κY+h_t²))^{1/2}𝒫_i^{1/2} by Lemma 12 (b) and Cauchy–Schwarz (the set |y| ≤ 4h_t has the measure ≤ Cρh_t). This is ≤ κ^ϵ𝒫_i+Cκ^{−ϵ}ε₂²ρb(κY+h_t²).
 5. *Self-interaction.* u₂[w1_{D_i}](z) = ∫_{D_i}𝐤₂(z−z′)w(z′)dz′ with the odd kernel 𝐤₂(ζ) = −ζ₁/(2π|ζ|³), and supp χ_iζ ⊂ D_i. Antisymmetrization, and then folding to y,y′ > 0 (w is odd in y, χ_iζ is even), give
 −∫∫χ_iζw u₂[w1_{D_i}] = −∬_{D_i×D_i; y,y′>0}w(z)w(z′)𝒦(z,z′)[χ_iζ(z)−χ_iζ(z′)]dzdz′.
 As |χ_iζ(z)−χ_iζ(z′)| ≤ Cr/Y, r = |z−z′|, and r|𝒦| ≤ CK̂, K̂ = min(r^{-1},yy′r^{-3}), Lemma 12 (a) bounds this by (Cb/Y)∬p(z)^{1/2}p(z′)^{1/2}K̂(z,z′)(a_ya_{y′})^{-1/2}. We have ∫K̂dx′ ≤ C(1+log₊(y/|y−y′|)) for y/2 ≤ y′ ≤ 2y and ∫K̂dx′ ≤ C min(y,y′)/max(y,y′) otherwise, so
 sup_z∫K̂(z,z′)(a_ya_{y′})^{-1/2}dz′ ≤ C(y·a_y^{-1} + ∫_0^{y/2}(y′/y)(yy′)^{-1/2}dy′ + ∫_{2y}^∞(y/y′)(yy′)^{-1/2}dy′) ≤ C.
 By Schur's test the term is ≤ C(b/Y)∫∫_{D_i}p ≤ Cκ^ϵ(𝒫_{i−1}+I_{i−1}).
 6. −κ∫∫χ_iζΛp^♭ = −κ∫∫p^♭Λ(χ_iζ) ≤ C(κ/Y)∫∫_{D_i}p.
 7. κ∫∫χ_iζL|∫_{z′∉D_i}wk| ≤ ∫∫χ_iζLκΓ|y|. Where L ≤ a_y, Lemma 12 (c) gives L ≤ Ca_y(p/(κb))^{1/2}, and LκΓ|y| ≤ κ^ϵp+Cκ^{−ϵ}(κΓ|y|a_y)²/(κb) ≤ κ^ϵp+Cκ^{−ϵ}H_*²Y²/(κb). Where L > a_y, p ≥ cκb and L ≤ 2Z_max+Y ≤ Cκb/H_*, so LκΓ|y| ≤ Cκb·κ^{1/6} ≤ Cκ^{1/6}p. ∎

**Proposition 14.** If N is large (depending on ϵ), then ∫∫_{|x|≤ρ,|y|≤Y/2}p(z,T)dz ≤ Cκ^{2ϵ}bρκ².
*Proof.* Let Ŝ(t) = κ^{2ϵ}bρκ²R_T/R_t, so R_tŜ(t) does not depend on t. Let α_i = sup_{[0,T]}𝒫_i/Ŝ. By Lemma 12 (e), 𝒫_{−1}, 𝒫_0 ≤ CρbY₀², so α_{−1}, α_0 ≤ κ^{−2}. We show for 1 ≤ i ≤ N
 (4.25) α_i ≤ C+Cκ^{ϵ/2}(α_{i−1}+α_{i−2}).
*The top of the box.* By Lemma 10 (ii), (iii) with the index i−1, Lemma 12 (d) and (f),
 I_{i−1}(t) ≤ CρY³(κb)^{-1}[H_*²+κ²bY₀²(∫_0^ty_b(t′)^{−7/2}𝒫_{i−2}(t′)^{1/2}dt′)²], y_b(t′) = min(1/4,(Y/2)e^{λ₀(t−t′)/2}).
 Now 𝒫_{i−2}(t′) ≤ α_{i−2}Ŝ(t)R_t/R_{t′} ≤ 4α_{i−2}Ŝ(t)e^{λ₀(t−t′)}, and y_b(t′)^{−7/2} ≤ CY^{−7/2}e^{−7λ₀(t−t′)/4}+C, so the time integral is ≤ C(α_{i−2}Ŝ(t))^{1/2}(Y^{−7/2}+R_T^{1/2}) ≤ C(α_{i−2}Ŝ(t))^{1/2}Y^{−7/2}. Hence I_{i−1} ≤ CρY³H_*²/(κb)+CρκY₀²Y^{−4}α_{i−2}Ŝ(t). Here ρκY₀²Y^{−4} = κ^{2/9+2η+4ϵ}ℒ⁴.
*The other terms.* ρY³H_*²/(κb) = κ^{9ϵ}bρκ². Further κ^{−ϵ}ε₂²ρbκY = κ^{10ϵ}bρκ² and κ^{−ϵ}ε₂²ρbh_t² = κ^{11ϵ}bρκ²R_T/R_t². All these are ≤ Cκ^{5ϵ}Ŝ(t), also after multiplication by κ^{−ϵ} of the first one.
*Initial value.* By (4.18), |w(0)| ≤ 2H_*, which is much smaller than b⁺−B(2Y) ≥ cκ^{1+ϵ}; so |Z| ≤ C(|y|+δ) for |y| ≤ Y, B_y ≥ cκb/Y² on the segment, and p ≤ CH_*²Y²/(κb), 𝒫_i(0) ≤ CρY³H_*²/(κb) ≤ Ŝ(0).
 By Proposition 13, (R_t𝒫_i)′ ≤ Cκ^ϵR_t𝒫_i + C[κ^ϵα_{i−1}+κ^{1/5}α_{i−2}+κ^{4ϵ}]R_tŜ(t). As T ≤ ℒ and R_tŜ(t) is constant, Gronwall's inequality gives (4.25).
 After 2m steps of (4.25), max(α_{2m−1},α_{2m}) ≤ 2C+κ^{mϵ/3−2}. With m ≥ 7/ϵ and N ≥ 2m we get α_N ≤ 3C, and Ŝ(T) = κ^{2ϵ}bρκ². ∎

### 4.12. Conclusion of the proof on the torus
At the time T, h_T = κ, δ_T = 2κ, and by Lemma 7 (b) there is C₅, depending on η only, with B(y,T) ≥ b/2 for y ≥ C₅κ. Let c₂ = 1/(8C₅). By (H) and oddness |θ(x,y,T)| ≤ c₂b|y|/κ ≤ b/4 for |y| ≤ 2C₅κ. For 3C₅κ/2 ≤ y ≤ 2C₅κ this gives θ ≤ b/4 < B(C₅κ), so Z < C₅κ and p ≥ ∫_{C₅κ}^y(B(y′)−θ)dy′ ≥ (b/4)(C₅κ/2). So ∫∫_{|x|≤ρ,|y|≤Y/2}p(z,T)dz ≥ cbκ²ρ. For small κ this contradicts Proposition 14. Hence (H) is false:
 (4.26) sup_{0≤t≤T}‖∇θ(t)‖_∞ > c₂b/κ = c₂κ^{−1/2−η}, while ‖θ₀‖_∞ ≤ C, ‖∇θ₀‖_∞ ≤ C.

### 4.13. The functions G
If θ solves (E), then κ^{-1}θ(z,t/κ) solves the equation with κ = 1; the quotient sup_t‖∇θ(t)‖_∞/‖∇θ(0)‖_∞ is the same. With C₀ = sup_κ‖θ₀‖_∞ and κ = C₀/M, (4.26) gives data of mean zero and size ≤ M on 𝕋² with the quotient ≥ cM^{1/2+η}. This is the claim for G_𝕋. For the plane we use Theorem 2 of the paper of this project (`paper/sqg-gradient-growth/main.tex`): for a non-zero datum of mean zero on 𝕋² with ‖θ₀‖_∞ ≤ M, sup_t‖∇θ(t)‖_∞ ≤ G_ℝ(M)‖∇θ₀‖_∞. So G_ℝ(M) ≥ cM^{1/2+η}. ∎

## 5. Bearing on the question of the sheet

**The form of the question in the source.** After the theorem with the bound (1), ‖∇θ‖_∞ ≤ C‖∇θ₀‖_∞exp exp{C‖θ₀‖_∞}, Kiselev, Nazarov and Volberg write (arXiv:math/0604185v1, page 2): "At this moment we do not know how sharp the upper bound (1) is." So they ask for the sharpness of the double exponential for periodic smooth data. In this literal form the answer is known: (1) is not sharp, since a single exponential Ce^{CM} suffices (Miao–Xue on ℝ²; on 𝕋² by the moduli of Dabkowski–Kiselev–Silvestre–Vicol or by comparison with ℝ²). The natural reading, "what is the order of growth of G(M)?", stays open: now c_aM^a (a < 4/7) ≤ G(M) ≤ Ce^{CM}.

**What limited the earlier example.** There the filaments are produced by winding; after the time t their width is about 1/t, and the dissipation acts on them at the rate κt. So κT² ≲ 1 and the exponent is at most 1/2. For a hyperbolic point the stretching is exponential in time, but there are two traps at the same exponent 1/2. (i) A layer of amplitude b has its own velocity of size b (up to a logarithm), which exceeds the strain velocity at distances below b; without information on the regularity of the layer one can only use the stretching from the length b to the length 1, that is, the ratio 1/b, while the final width must stay above κ and the initial width must be at least b. (ii) The deviations of the plateau caused by the unknown position of the front (about κbY₀/y² at the height y) and by the other end of the plateau (about κbR_Ty) can be kept below the tolerance simultaneously exactly up to R_T = κ^{−1/2}. The functional p removes (i): it decays whatever the front does along itself. And it controls the first deviation in (ii) (Lemma 10 (ii), Proposition 14).

**What limits the present proof.** The constraint η < 1/14 comes from the deviation of the plateau that is produced at the other hyperbolic point O′: the terms κb/d₁ and κb²/ℓ₁³ in Lemma 10. The scenario itself should work up to the exponent 2/3: the layer that starts at O′ reaches the height h₀ above O when R_t = h₀^{−2}, and the compression to the width κ needs R_T = h₀/κ, so h₀ ≥ κ^{1/3} and the ratio is h₀/κ ≤ κ^{−2/3}. To go beyond M^{2/3}, or beyond every power, one needs repeated compression.

**Direction 1.** We found no published bound exp(CM^k) with k < 1. A heuristic argument against such a bound: numerical simulations of Scott and Dritschel show cascades of filaments of almost constant amplitude; if each generation loses only O(κ) of the amplitude, such a cascade gives growth e^{cM}, as for the critical Burgers equation. A proof of k < 1 would have to exclude this.

**What stays open.** The true order of G(M); in particular whether G is bounded by a power of M.

## 6. Literature

*Read (relevant parts):* Kiselev–Nazarov–Volberg (math/0604185v1); Miao–Xue (0901.1368v6, Theorem 1.1 and Remark 1.1); Dabkowski–Kiselev–Silvestre–Vicol (1203.6302); Constantin–Vicol (1110.0179); Choi (2112.06416); Drivas–Elgindi–Jeong (2305.09582v3); He–Kiselev (1903.07485); Kiselev–Nazarov (1106.4591); Jeong–Kim (2107.07739); Guo–Luo, *Norm inflation for the critical SQG equation* (2512.08816; Int. Math. Res. Not. 2026); a preprint on finite-time singularities for the inviscid equation (Silvestre, December 2026, unrefereed), Sections 1–5; McIntyre–Shepherd (J. Fluid Mech. 181 (1987), 527–565), the parts on wave activity; the paper of this project.
*Searched (22 December 2026, web and arXiv full texts):* lower bounds for ‖∇θ‖_∞ in terms of ‖θ₀‖_∞ for critical SQG, sharpness of the double exponential, front compression at a hyperbolic point with dissipation, stability of SQG fronts in a strain, wave activity with dissipation. No lower bound for G(M) by a power was found except the one of this project, and no statement like Theorem A or B.

*Verdict.* Theorem A, Theorem B: NEW AS FAR AS WE CAN TELL. Proposition C: the density p is KNOWN: up to the sign it is the finite-amplitude pseudomomentum (Eliassen–Palm wave activity) of Killworth and McIntyre (J. Fluid Mech. 161 (1985), 449–492), written in the same form in McIntyre–Shepherd, formula (7.11); its use as a Liapunov functional for monotone profiles is due to Dritschel (J. Fluid Mech. 191 (1988), 575–581). In the inviscid case without strain its integral is conserved. We did not find the evolution with a time-dependent viscous profile in a strain, nor the pointwise inequality for the fractional dissipation; these two points seem to be new.
*Credit for other parts of the method.* The functional 𝒜 is an energy–Casimir functional in the sense of Arnold; stability in a symmetry class through energy and momentum follows the pattern of Kiselev–Nazarov and Drivas–Elgindi–Jeong. That a hyperbolic point compresses fronts exponentially is classical for SQG (Constantin–Majda–Tabak, Nonlinearity 7 (1994)); He and Kiselev used it for exponential growth of ‖∇²θ‖_∞ in the inviscid modified equation. The pointwise inequality for convex functions of θ is due to Córdoba and Córdoba. The idea to split off negligible mass by nested cut-offs is standard.

## 7. The steps an auditor should attack hardest
1. Lemma 4: the gain b^{1/3} in (4.8). Check the separation of signs (part (3)), the L^p step with p = ℒ (part (2)) and the viscous term (threshold i−1 against i).
2. Lemma 5, Step 2: the linear functional ℓ(t) and the identity 𝒢(θ₀)−ℓ(0) = O(b²).
3. The signs D_tχ ≤ 0 in 4.6, in particular χ_c near O′ and near O, and the choice of A in Lemma 8 and A₁ in Lemma 10.
4. Lemma 9: the definition of λ(t); B drops out by parity in x′; the exponent of ρℓ₁^{−4}b².
5. Lemma 10 (ii): the list of sources; the lower cut-off y_b(t), which moves; the factor y_b^{−7/2} against the growth of 𝒫^{1/2} backwards in time.
6. Lemma 11: B(Z′) for z′ outside D_i, and the sign of the convexity defect.
7. Proposition 13, Step 5 (folding and Schur's test) and Step 7 (L > a_y).
8. The logic of (H): all estimates are used only on [0,T], and T < ℒ follows from (4.16).

## 8. Proposed text for the sheet (LaTeX)
```latex
\begin{theorem*}
For every $a<\frac47$ there are $c_a,M_a>0$ such that $G_\T(M)\ge c_aM^a$ and $G_\R(M)\ge c_aM^a$ for all $M\ge M_a$.
\end{theorem*}
\noindent So $c_aM^a\le G(M)\le Ce^{CM}$ for every $a<\frac47$ and all large $M$ on both domains. The lower bound is new as far as we can tell; it improves the bound $c\,(M/\log M)^{1/2}$ below.

\emph{Mechanism.} Put $\kappa=1/M$ and consider $\theta_t+u\cdot\nabla\theta+\kappa\Lambda\theta=0$ with data of size $O(1)$. The datum is the sum of a steady state of size one, which vanishes in a neighbourhood of the lines $x\in\pi\Z$ and $y\in\pi\Z$ and has a hyperbolic point $O=(0,0)$ with $u\approx(\lambda x,-\lambda y)$, and of a plateau of height $\pm b$, $b=\kappa^{1/2-\eta}$, near these lines, which changes its sign across $y=0$ in a front of width $b$. The front is compressed near $O$ by the factor $e^{\lambda t}$. At the time $T\approx\lambda^{-1}(\frac12+\eta)\log\frac1\kappa$ its width is about $\kappa$, and the gradient is about $b/\kappa=\kappa^{-1/2-\eta}$. The proof works for $\eta<\frac1{14}$.

\emph{Proof in brief.} (i) The steady state $\theta_b=-\sqrt2\mu f(\psi_s)$, $f(r)=(|r|-s)_+\operatorname{sgn}r$, comes from Schauder's theorem. The functional $\int(s|\theta|+\theta^2/(2\sqrt2\mu))-\frac12\langle\theta,\Lambda^{-1}\theta\rangle$, the energy and the momentum $\int y\theta$ give $\|\theta-\theta_b\|_2\le Cb\log\frac1\kappa$ up to the time $\log\frac1\kappa$, in the class of functions that are odd in $y$ and invariant under $z\mapsto(\pi,\pi)-z$. (ii) Nested cut-offs show that the material of size one stays away from the lines. A maximum principle with cut-offs that move inwards faster than the perturbation of the flow shows that the plateau is intact up to small errors. (iii) Let $B(y,t)$ be the exact viscous front in the strain, $B_t-\lambda yB_y+\kappa\Lambda B=0$, let $Y(\cdot,t)$ be its inverse function, $w=\theta-B$, and
\[
p(z,t)=\int_{B(y,t)}^{\theta(z,t)}(Y(q,t)-y)\,dq\ \ge0 .
\]
Then pointwise $\partial_tp+u\cdot\nabla p+\kappa\Lambda p\le-\lambda p-w\,(u_2+\lambda y)$. In the integral over a box around $O$ the velocity of the front itself cancels by antisymmetry, up to a small multiple of $\int p$. So $\int p$ decays at the rate $\lambda$, whatever the front does along itself, and at the time $T$ it is much smaller than $b\kappa^2$ times the length of the box. This is impossible if $\|\nabla\theta(T)\|_\infty\le c\,b/\kappa$. (iv) The plane follows by step~(vi) below.

\emph{Credit.} Up to the sign $p$ is the density of the finite-amplitude wave activity of Killworth and McIntyre \cite{KM}, see \cite[(7.11)]{McS}; Dritschel \cite{Dr} used it for the stability of monotone profiles. The functional in (i) is an energy--Casimir functional in the sense of Arnold. The use of energy and momentum in a symmetry class follows \cite{KN} and \cite{DEJ}. New as far as we can tell: the inequality for $p$ with the fractional dissipation and the strain, and its use for a lower bound.

\emph{What remains open.} The true order of $G$; in particular, whether $G$ is bounded by a power of $M$. The exponent $\frac47$ is a limit of the estimates; the scenario itself should give every exponent below $\frac23$.

\bibitem{Dr} D.~G.~Dritschel, \emph{Nonlinear stability bounds for inviscid, two-dimensional, parallel or circular flows with monotonic vorticity, and the analogous three-dimensional quasi-geostrophic flows}, J.\ Fluid Mech.\ \textbf{191} (1988), 575--581.
\bibitem{KM} P.~D.~Killworth, M.~E.~McIntyre, \emph{Do Rossby-wave critical layers absorb, reflect, or over-reflect?}, J.\ Fluid Mech.\ \textbf{161} (1985), 449--492.
\bibitem{McS} M.~E.~McIntyre, T.~G.~Shepherd, \emph{An exact local conservation theorem for finite-amplitude disturbances to non-parallel shear flows, with remarks on Hamiltonian structure and on Arnol'd's stability theorems}, J.\ Fluid Mech.\ \textbf{181} (1987), 527--565.
```

**Times (Pacific, 22 December 2026).** Start 02:14; interrupted 02:58–03:01 (merge of the paper); plan of the proof 03:01–07:37; first complete version of this report 07:48; re-read as a hostile referee 07:48–08:01 (no change of a statement).
**Files.** `SKETCH.md` (ideas, discarded approaches), `blind_statements_A.md` (Statements A, B), `blind_statements_A2.md` (Proposition C; it hints at the method of A and B, so give it later), `code_A/checks.py` with `output_checks.txt` (exponents in exact arithmetic, identity and transport formula of Lemma 11), `code_A/background.py` with `output_background.txt` (illustration of Lemma 1 and Lemma 2 (i)), `code_A/simulation.py` with `output_simulation.txt` (a small simulation with κ = 0.001, b = 0.03, h₀ = 0.3: the slope at O grows by the factor 6.8 up to t = 3, like e^{λ₀t}, the slope at O′ decays like e^{−λ₀t}, the plateau and the L² distance to the background stay stable; illustration only).
