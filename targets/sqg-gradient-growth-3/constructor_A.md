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
