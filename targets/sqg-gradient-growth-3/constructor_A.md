Curated by Paata Ivanisvili

# N165 — Gradient growth in the critical SQG equation: a lower bound beyond the exponent 1/2

Constructor A. Started 02:14 PT, 22 December 2026. Times at the end of the file.

STATUS_PLACEHOLDER

## 1. Claims

CLAIMS_PLACEHOLDER

## 2. Claim ledger

LEDGER_PLACEHOLDER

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

The proof is by contradiction. From Section 4.2 on we take the datum θ₀ of 4.2 and assume, with a small constant c₂ > 0 to be fixed in 4.11,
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
