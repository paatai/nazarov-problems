Curated by Paata Ivanisvili

# Blind reconstruction A — projection-fixed-points-3 (statements file `blind_statements_A.md`)

Status: COMPLETE. First version Tuesday 29 December 2026, 4:05 PM PT (started 3:20 PM PT); self-checked line by line afterwards. Level: 1 for every claim (no lemma statements were requested).

Files read: `targets/CHECK_BRIEF.md`, `targets/projection-fixed-points-3/blind_statements_A.md`. Nothing else of the project.

## 0. Verdict table

| Claim | Verdict | Level |
|---|---|---|
| Theorem C(i) | PROVED (section 2) | 1 |
| Theorem C(ii) | PROVED (sections 3, 4, 5) | 1 |
| Theorem A | PROVED (section 6) | 1 |
| Claim 1 | PROVED (section 7) | 1 |
| Claim 3 | PROVED (section 8) | 1 |
| Claim 4 | PROVED (section 9) | 1 |
| Corollary B | PROVED from Theorem A and the quoted inputs (section 10) | 1 |
| Claim 2 | PROVED (section 11) | 1 |
| Claim 5 | PROVED (section 12) | 1 |
| Claim 6 | PROVED (section 13) | 1 |

## Main ideas

* **C(i):** induction on d by projecting from X_d. One step (2.1) uses only the conditional independence of X₁ and (X₂,…,X_d) given a₁, the invariant measure on flags, and the Jacobian of the projection a₁^⊥ → X₁^⊥.
* **C(ii):** write h(a₁)−h(X₁) = (gain) − (loss), gain = ΣE I₁ ≥ 0, loss = E log|det X| − E log|det a|. Suppose it is ≤ 0. Then gain ≤ loss ≤ C𝓐_j. (1) Configurations in which both X₁∨X₂ and a₁ are atypical, of total mass ε𝓐_j, would give gain ≥ cε𝓐_j log(1/𝓐_j); so they have mass o(𝓐_j). Only they can produce a loss of order 𝓐_j; so loss = o(𝓐_j) and gain = o(𝓐_j). (2) *Gain lemma* (Lemma 3.2, dimension 3): gain ≥ c·P(X₁, X₂ in the same cluster, X₃ in another one). If the gain were smaller, the law of the slope of X₁∨X₂ given (X₁,a₁) would be nearly independent of a₁; comparing with Ψ(line) = P(a point of the remaining cluster lies below the line), which is symmetric in X₁, X₂, one gets g(X₁)+g(X₂) ≈ 1 for almost all pairs, and the triangle inequality for |sin∠(X₁,X₂)| forces g to be concentrated at two values (Lemma 3.1); but g is a distribution function and hence spread out. (3) The median condition turns the right side into c𝓐_j. For d > 3 the gain lemma is applied to the last term m = d−3.
* **A:** for solutions near the cube all medians of S_K are made 0 by a linear map (Brouwer); S_K and S_{ΠK} then both satisfy the hypothesis of C(ii), both entropy differences are > 0, but their sum is 0 by C(i). For a prism that is no parallelepiped the same gain lemma gives gain ≥ c > 0 while the loss tends to 0.

## 1. Preliminaries

**1.1 Conventions.** N = f dx with f continuous, even, 0 < c_f ≤ f ≤ C_f on S^{d−1}, d ≥ 2. P (expectation E) is the law of (X₁,…,X_d) with density |det(x₁,…,x_d)|∏f(x_i)/Z_N, Z_N = ∫|det| dN^d; it is exchangeable and even in each variable. a_i is the unit normal of span(X_j : j ≠ i) with a random sign, the signs being independent of everything else. S(E) is the unit sphere of a Euclidean space E, P_E the orthogonal projection to E. For d = 2, S(E) with dim E = 1 is a two-point set with counting measure. |x₁∧…∧x_m| is the m-dimensional volume of the parallelepiped.

**1.2 Blaschke–Petkantschin.** For measurable G ≥ 0
 ∫ G dx₂…dx_d = ½ ∫_{S^{d−1}} da ∫_{S(a^⊥)^{d−1}} G(x₂,…,x_d) |x₂∧…∧x_d| dx₂…dx_d
(linear Blaschke–Petkantschin formula for d−1 points, Schneider–Weil, *Stochastic and Integral Geometry*, Thm. 7.2.1, written in polar coordinates; its constant is b_{d,d−1} = ω_d/ω₁ = ω_d/2 for the normalised invariant measure on hyperplanes, ω_k = |S^{k−1}|, i.e. ½ for da). Since |det(x₁,…,x_d)| = |x₁·a| |x₂∧…∧x_d| if a is the unit normal of x₂,…,x_d, the law of (X₁,a₁,X₂,…,X_d) is
 (1/(2Z_N)) f(x₁) |x₁·a| |x₂∧…∧x_d|² ∏_{j≥2} f(x_j) dx₁ da dx₂…dx_d (x_j ∈ S(a^⊥), j ≥ 2).  (1.1)
Consequences:
 (a) given a₁, the point X₁ is conditionally independent of (X₂,…,X_d); given a₁ = a the density of (X₂,…,X_d) on S(a^⊥)^{d−1} is |x₂∧…∧x_d|²∏f(x_j)/g̃(a), g̃(a) := ∫_{S(a^⊥)^{d−1}} |x₂∧…∧x_d|²∏f(x_j)dx_j.
 (b) the density of (X₁,a₁) with respect to dx da is f(x)|x·a|g̃(a)/(2Z_N).

**1.3 Relation with projection bodies.** Let L be the body with h_L(n) = ½∫|n·x|f(x)dx. The Hessian of the 1-homogeneous function ½∫|y·x|f(x)dx at a unit vector a is ∫_{S(a^⊥)} f(x) x⊗x dx (second derivative of ½|y·x| in y is δ(y·x)x⊗x); it is continuous in a, so S_L has the density
 g(a) = f_L(a) = det(∫_{S(a^⊥)} f(x)x⊗x dx restricted to a^⊥) = g̃(a)/(d−1)! (Cauchy–Binet), continuous and > 0.
So L ∈ 𝒦_+^d, and with ĥ := h_{ΠL}, ĥ(x) = ½∫|x·a|g(a)da:
 ∫fĥ dx = ½∬f(x)|x·a|g(a) = ∫h_L g da = d|L|, Z_N = d!|L|,
 law of (X₁,a₁) = f(x)|x·a|g(a)/(2d|L|) dx da, law of X₁ = fĥ/(d|L|) dx, law of a₁ = g h_L/(d|L|) da = V̄_L.  (1.2)
If N = S_K, then L = ΠK. If moreover Π²K = cK, then d|ΠK| = ∫h_{ΠK}dS_{ΠK} = ∫h_{Π²K}dS_K = c·d|K|, i.e. c = |ΠK|/|K|, and (1.2) gives
 for f = f_K: X₁ ~ V̄_K, a₁ ~ V̄_{ΠK}.  (1.3)
For f = f_{ΠK} the body is L = Π²K = cK and ĥ = h_{Π(cK)} = c^{d−1}h_{ΠK}, so X₁ ~ V̄_{ΠK}, a₁ ~ V̄_{cK} = V̄_K.  (1.4)

**1.4 Two elementary facts.** (α) If A : E → E′ is a linear isomorphism of n-dimensional Euclidean spaces, u ↦ Au/|Au| maps S(E) to S(E′) with Jacobian |det A|/|Au|^n. (β) The measures dx·d_{S(x^⊥)}a and da·d_{S(a^⊥)}x on the flags {(x,a) : x·a = 0} coincide (both are rotation invariant with the same mass).

## 2. Theorem C(i) — PROVED (level 1)

**2.1 Projection from X_d.** Let t = X_d, E = t^⊥, X′_i = P_E X_i/|P_E X_i| for i < d. As |det(x₁,…,x_{d−1},t)| = |det_E(P_E x₁,…,P_E x_{d−1})| = ∏_{i<d}|P_E x_i|·|det_E(x′₁,…,x′_{d−1})|, the tuple (X′₁,…,X′_{d−1}) is, given X_d = t, the random tuple belonging to N_t in E. N_t has the density f_t(u) = ∫_0^π f(cosθ t + sinθ u) sin^{d−1}θ dθ on S(E): continuous, even, between positive constants depending only on c_f, C_f, d. The normal a_i, i < d, is orthogonal to t and to X_j (j ≠ i, j < d), hence to X′_j; so a_i is the normal a′_i in E of the span of the X′_j, j ≠ i, j < d. Finally (N_t)_{t′} = N_{(x_{d−1},x_d)} for t = x_d, t′ = P_E x_{d−1}/|P_E x_{d−1}|: if F = (span(x_{d−1},x_d))^⊥ then P_F x = P_F P_E x, so |P_F x| = |P_F(P_E x/|P_E x|)||P_E x| and both sides are the image of |P_F x|dN(x) under x ↦ P_F x/|P_F x|. By iteration, all measures N_{T_m} are obtained by successive projections; they all have continuous densities between positive constants depending on c_f, C_f, d only. All entropies below are therefore finite, and log|x·a|, log|x∧y|, log|det| are integrable because the respective densities are bounded.

**2.2 One step.** Put Δ(N) = h(a₁) − h(X₁). *Claim:* for d ≥ 3
 Δ(N) = I₁(N) + E Δ(N_{X_d}) + E log|a₁·X₁| − (d−1) E log|X₁∧X₂|.  (2.1)
Let ℓ = P_{X₁^⊥}X₂/|P_{X₁^⊥}X₂| ∈ S(X₁^⊥); ±ℓ is equivalent to X₁∨X₂ when X₁ is given. The density is even in X₂, so given (X₁,a₁,±ℓ) the sign of ℓ is a fair coin; hence I₁(N) = I(ℓ;a₁|X₁) = h(ℓ|X₁) − h(ℓ|X₁,a₁). Given (X₁,a₁) the law of X₂ is its law given a₁ (1.2(a)). The map X₂ ↦ ℓ is the normalisation of the linear map P_{X₁^⊥} : a₁^⊥ → X₁^⊥, whose determinant is ±a₁·X₁, and |P_{X₁^⊥}X₂| = |X₁∧X₂|. By 1.4(α) with n = d−1:
 h(ℓ|X₁,a₁) = h(X₂|a₁) + E log|a₁·X₁| − (d−1)E log|X₁∧X₂|.
By 1.4(β) the density of the flag (X₂,a₁) can be disintegrated in both ways: h(a₁)+h(X₂|a₁) = h(X₂)+h(a₁|X₂), where h(a₁|X₂) refers to S(X₂^⊥). Therefore
 I₁(N) = h(ℓ|X₁) + h(a₁) − h(X₂) − h(a₁|X₂) − E log|a₁·X₁| + (d−1)E log|X₁∧X₂|.
By exchangeability h(X₂) = h(X₁), h(ℓ|X₁) = h(X′₁|X_d) and h(a₁|X₂) = h(a₁|X_d); by 2.1, h(a₁|X_d) − h(X′₁|X_d) = E Δ(N_{X_d}). This is (2.1).

**2.3 Induction.** For d = 2, a₁ is X₂ rotated by ±90°, so Δ(N) = h(X₂) − h(X₁) = 0, and |det(a₁,a₂)| = |det(X₁,X₂)|. So the formula of (i) (with an empty sum) holds for d = 2. Let d ≥ 3 and assume it in dimension d−1. Apply it to N_{X_d} in E = X_d^⊥; by 2.1 its terms are E I₁(N_{T_m}), m = 1,…,d−3, and
 E Δ(N_{X_d}) = Σ_{m=1}^{d−3} E I₁(N_{T_m}) + E log|det_E(a₁,…,a_{d−1})| − E log|det_E(X′₁,…,X′_{d−1})|.
Now |det(X₁,…,X_d)| = |det_E(X′₁,…,X′_{d−1})| ∏_{i<d}|X_i∧X_d| and, since a₁,…,a_{d−1} ⊥ X_d, |det(a₁,…,a_d)| = |a_d·X_d| |det_E(a₁,…,a_{d−1})|. Insert both in (2.1); by exchangeability the terms E log|a₁·X₁| and (d−1)E log|X₁∧X₂| cancel and the formula of (i) results in dimension d.

**2.4 Solutions.** By (1.3), (1.4) the two differences are h(V̄_{ΠK}) − h(V̄_K) and h(V̄_K) − h(V̄_{ΠK}); their sum is 0. ∎

*Remark.* I₁ ≥ 0 always, and I₁(N) = ∫P(X₁∈dx, a₁∈da) D(P_{ℓ|x,a} ‖ ρ_x), where ρ_x is the law of ℓ given X₁ = x and P_{ℓ|x,a} is the image under y ↦ x∨y of κ_a := law of X₂ given a₁ = a.  (2.2)

## 3. The gain lemma (dimension 3) — PROVED (level 1)

**Lemma 3.1.** Let q be a finite measure, k ≥ 0 symmetric with k(x,y) ≤ k(x,z)+k(z,y), and let μ(dx,dy) = k(x,y)q(dx)q(dy) be a probability measure with marginal μ₁. Let g be bounded, ε > 0 and μ{|g(x)−g(y)| > ε} ≤ ε′ < 1/3. Then there is p ∈ ℝ with μ₁{p−ε ≤ g ≤ p+2ε} ≥ 1−6ε′.
*Proof.* Fix t; A = {g ≤ t}, C = {t < g ≤ t+ε}, B = {g > t+ε}. Then μ(A×B) ≤ ε′. Integrating the triangle inequality over x,y ∈ A, z ∈ B: q(B)μ(A×A) ≤ 2q(A)μ(A×B) ≤ 2q(A)ε′; likewise q(A)μ(B×B) ≤ 2q(B)ε′. Hence min(μ(A×A), μ(B×B)) ≤ 2ε′ (trivial if q(A)q(B) = 0). If g(x) ≤ t−ε and y ∈ C∪B, then |g(x)−g(y)| > ε; so μ₁(g ≤ t−ε) ≤ μ(A×A)+ε′. Likewise μ₁(g > t+2ε) ≤ μ(B×B)+ε′. So for every t: min(μ₁(g ≤ t−ε), μ₁(g > t+2ε)) ≤ 3ε′. Let p = sup{t : μ₁(g ≤ t−ε) ≤ 3ε′} (finite). Then μ₁(g < p−ε) ≤ 3ε′, and for t > p we have μ₁(g > t+2ε) ≤ 3ε′; let t ↓ p. ∎

**3.2 Geometry.** (e₁,e₂,e₃) is an orthonormal basis of ℝ³, H = e₃^⊥, U^θ = {x ∈ S² : |P_H x| ≤ θ|x₃|}. S(H)/± is a circle of length π. Let ω_J ∈ S(H) and let R′ be a closed arc of S(H)/± of positive length, ±ω_J ∉ R′. Let 2γ ≤ π/4 be at most the lengths of the two components of (S(H)/±) minus (R′ ∪ {±ω_J}), ±ω_∞ the midpoint of one of them, ω₀ ∈ S(H) orthogonal to ω_∞. Chart (for x·ω₀ ≠ 0): u(x) = x·ω_∞/x·ω₀, v(x) = x₃/x·ω₀. It identifies ±x with a point of ℝ²; great circles become straight lines, those through ±e₃ vertical lines; x̄ := x/(x·ω₀) = (1,u,v) in the basis (ω₀,ω_∞,e₃). For 0 < τ ≤ γ/2 let J_τ be the set of directions of S(H) with angle ≤ τ to ±ω_J. On R′∪J_τ we have |u| ≤ K₁ := cot(γ/2); R′ = [u₁,u₂], J_τ = [u₃,u₄] in the coordinate u, and after a reflection u₂ < u₃. As du/d(angle) ≥ 1: u₃−u₂ ≥ γ; and u₄−u₃ ≤ C_γ τ. For θ ∈ (0,1) put
 E^θ = {|v| ≤ θ}, M^θ = {θ < |v| < θ^{−1/2}}, V^θ = {|v| ≥ θ^{−1/2}}, E_R = {|v| ≤ θ, u ∈ [u₁,u₂]}, E_J = {|v| ≤ θ, u ∈ [u₃,u₄]},
 a(m,s) = unit normal (up to sign) of the great circle {u = m+sv}, K₂ = 2(1+K₁),
 𝒜_R = {±a(m,s) : u₁−K₂θ² ≤ m ≤ u₂+K₂θ², |s| ≤ K₂θ}, 𝒜_J the same with [u₃,u₄],
 M̂_θ = {x ∈ S² : |x₃| ≥ c₅θ, |P_H x| ≥ c₅θ}, c₅ = c₅(γ) > 0 small.
For θ smaller than a constant depending on γ:
 (F1) *y ∈ E_R (E_J), y′ ∈ U^θ ⟹ the normal of y∨y′ is in 𝒜_R (𝒜_J).* y′ ∝ (ξ₀,ξ₁,1), |ξ| ≤ θ, and y′−ξ₀ȳ = (0, ξ₁−ξ₀u_y, 1−ξ₀v_y), so s = (ξ₁−ξ₀u_y)/(1−ξ₀v_y), |s| ≤ K₂θ, |m−u_y| = |s v_y| ≤ K₂θ².
 (F2) *For a ∈ 𝒜_R∪𝒜_J: a^⊥∩V^θ ⊂ U^{K₃√θ}, a^⊥∩M^θ ⊂ M̂_θ, a^⊥ ⊂ E^θ∪M̂_θ∪U^θ.* On a^⊥: u = m+sv, |P_H y|/|y₃| = √(1+u²)/|v| ≤ (2+K₁)/|v| + K₂θ; this gives the first inclusion, and then y ∈ V^θ∖U^θ has |y₃| ≥ 1/2, |P_H y| ≥ θ/2, i.e. y ∈ M̂_θ. On M^θ we have |u| ≤ K₁+2, and |y₃| = |v|/√(1+u²+v²) ≥ c₅θ, |P_H y| ≥ 1/√(1+v²) ≥ c₅θ.
 (F3) For x ∈ E_R the great circles through x are parametrised by the slope λ_x(y) = (v_y−v_x)/(u_y−u_x) ∈ ℝ∪{∞} of x∨y. *If a ∈ 𝒜_J, y ∈ a^⊥∩E^θ: u_y > u_x+γ/2 and |λ_x(y)| ≤ 4θ/γ ≤ 1. If a ∈ 𝒜_R∪𝒜_J, y ∈ a^⊥∩V^θ: |λ_x(y)| > 1*, because |v_y−v_x| ≥ |v_y|/2, |u_y−u_x| ≤ 2K₁+1+K₂θ|v_y| and |v_y| ≥ θ^{−1/2}.
 (F4) *Let x ∈ E_R, a = a(m,s) ∈ 𝒜_R, D := m+sv_x−u_x ≠ 0, Q_{x,a} := {y ∈ a^⊥ : |λ_x(y)| ≤ 1}. On Q_{x,a} the slope λ_x is strictly increasing in v_y if D > 0 ("x is left of a") and strictly decreasing if D < 0 ("right").* With w = v_y−v_x: λ_x(y) = w/(D+sw). |λ_x| ≤ 1 and |s| ≤ 1/4 give |w| ≤ |D|+|w|/4, so |sw| ≤ |D|/2; on {|sw| ≤ |D|/2} the derivative D/(D+sw)² has the sign of D.
 (F5) *If x,y ∈ E_R, x₃ ∈ U^θ, a₁, a₂ the normals of y∨x₃, x∨x₃, then x is left of a₁ iff y is right of a₂.* Normalise x₃ = (ξ₀,ξ₁,1). ȳ×x₃ is the multiple −(1−v_yξ₀) of (−m,1,−s) if y∨x₃ = {u = m+sv}; so det(x̄,ȳ,x₃) = (1−v_yξ₀)(m+sv_x−u_x) is > 0 iff x is left of a₁; the determinant changes sign under x ↔ y.

**Lemma 3.2 (gain lemma).** Let H, ω_J, R′ be as in 3.2, N_n = f_n dx on S² with f_n continuous, even, positive, A_n ∈ (0,1], P_n the law of (X₁,X₂,X₃) for N_n. Put δ_n(θ) = P_n(X₁,X₂ ∈ E_R, X₃ ∈ U^θ) and
 𝒳_θ = {X₁ ∈ E_R, a₁ ∈ 𝒜_R} ∩ ({X₂ ∈ M̂_θ}∪{X₃ ∈ M̂_θ}∪{X₂,X₃ ∈ E^θ}∪{X₂ ∈ E^θ∖E_R}∪{X₃ ∈ E^θ∖E_R}).
Assume with constants C₀, c₀ > 0:
 (G1) N_n(S²) ≤ C₀, and for every small θ: liminf_n N_n(U^θ) ≥ c₀, lim_n N_n(M̂_θ) = 0;
 (G2) liminf_n N_n{x : min|x∓ω_J| ≤ t} > 0 for every t > 0;
 (G3) liminf_n δ_n(θ)/A_n ≥ c₀ for every small θ;
 (G4) lim_{θ→0} limsup_n P_n(𝒳_θ)/A_n = 0.
Then liminf_n I₁(N_n)/A_n > 0.

*Proof.* Suppose I₁(N_n) = η_n A_n with η_n → 0 along a subsequence, which we keep. **"err"** denotes any quantity whose absolute value is ≤ e(τ,θ,n) with lim_{τ→0} limsup_{θ→0} limsup_{n→∞} e(τ,θ,n) = 0, uniformly in all other variables (so: first τ, then θ, then n is chosen). C, c > 0 depend on C₀, c₀, γ only. ‖·‖ is the total variation distance sup_A|P(A)−Q(A)|; Pinsker: D(P‖Q) ≥ 2‖P−Q‖². We drop n. By (G1), N(E_J^{θ,τ}) changes only by o(1) (n → ∞) if θ is replaced by a smaller θ′ (the difference lies in M̂_{cθ′}); so by (G2) c_J(τ) := liminf_n N(E_J^{θ,τ}) > 0 does not depend on θ.

κ_a denotes the law of X₂ given a₁ = a, a measure on a^⊥; κ_a^{(2)} the law of (X₂,X₃) given a₁ = a, with density f(y)f(y′)|y×y′|²/g̃(a) (1.2). ρ_x is the law of the line x∨X₂ given X₁ = x, and pr_x is the map y ↦ x∨y. By (2.2), I₁(N) = ∫P(X₁∈dx,a₁∈da)D(pr_xκ_a‖ρ_x) = ∫P(X₁∈dx) I(x).

*Step 1 (comparison with a fixed measure σ).* For x ∈ E_R: P(a₁∈𝒜_J|X₁=x) ≥ P(X₂∈E_J, X₃∈U^θ|X₁=x) ≥ c N(E_J)N(U^θ) ≥ c₁(τ) > 0 for θ small, n ≥ n(τ,θ): indeed by (F1), (F5) |det(x,y,x₃)| ≥ c(u_y−u_x)−Cθ² ≥ c on this set, and ∫∫|det(x,·,·)|dN² ≤ C₀². Let σ_x be the law of x∨X₂ given X₁ = x, a₁ ∈ 𝒜_J. Pinsker, and convexity of D for σ_x, give
 ∫_{E_R×𝒜_R}P(dx,da)‖pr_xκ_a−ρ_x‖² ≤ I₁(N)/2, 2c₁(τ)‖σ_x−ρ_x‖² ≤ I(x), hence ∫_{E_R×𝒜_R}P(dx,da)‖pr_xκ_a−σ_x‖² ≤ (1+1/c₁(τ)) η_nA_n.
By Chebyshev P(X₁∈E_R, a₁∈𝒜_R, ‖pr_{X₁}κ_{a₁}−σ_{X₁}‖ > η_n^{1/4}) ≤ (1+1/c₁(τ))η_n^{1/2}A_n = err·A_n.
Given X₁ = x the joint density of (X₂,X₃,a₁) is proportional to |x·a| f(y)f(y′)|y×y′|² (1.1). For a = a(m,s): |x·a| = |x·ω₀||u_x−m−sv_x|/√(1+m²+s²). For x ∈ E_R and a ∈ 𝒜_J, |u_x−m−sv_x| ≥ γ/2, and m varies in an interval of length ≤ Cτ+Cθ², |s| ≤ Cθ; so |x·a| = w(x)(1+O(τ+θ)). Let σ^{(2)} be the probability measure ∝ ∫_{𝒜_J}da f(y)f(y′)|y×y′|²dydy′ (law of (X₂,X₃)) and σ its first marginal; they do not depend on x. Then ‖σ_x−pr_xσ‖ ≤ C(τ+θ) = err for all x ∈ E_R. Altogether
 ‖pr_xκ_a − pr_xσ‖ ≤ err for all (x,a) ∈ E_R×𝒜_R outside a set of P-measure err·A_n.  (3.1)

*Step 2 (the measure σ).* By 1.2, for every G ≥ 0: ∫da∫∫_{(a^⊥)²}G f f|y×y′|²dydy′ = 2∫∫G|y×y′|dN(y)dN(y′). So the normalising constant of σ^{(2)} is ≥ 4∫_{E_J}∫_{U^θ}|y×y′|dNdN ≥ 2N(E_J)N(U^θ) ≥ c·c_J(τ) (F1). Hence:
 σ(M^θ) ≤ C N(M̂_θ)/c_J(τ) = err (F2, G1); σ^{(2)}(V^θ×V^θ) ≤ C√θ/c_J(τ) = err, because y,y′ ∈ U^{K₃√θ} implies |y×y′| ≤ C√θ.
Since 2σ(E^θ) ≥ σ^{(2)}(y or y′ ∈ E^θ) ≥ 1−σ^{(2)}(V^θ×V^θ)−2σ(M^θ), we get σ(E^θ) ≥ 1/2−err.
For a line ℓ = {v = α+λu} put Ψ(ℓ) = σ{y ∈ E^θ : v_y ≤ α+λu_y}. If x ∈ ℓ∩E_R and |λ| ≤ 1, then by (F3), for σ-a.e. y: y ∈ E^θ has |λ_x(y)| ≤ 1 and (u_y > u_x) lies below ℓ iff λ_x(y) ≤ λ, while y ∈ V^θ has |λ_x(y)| > 1. So
 |(pr_xσ)([−1,λ]) − Ψ(ℓ)| ≤ σ(M^θ) = err for x ∈ ℓ∩E_R, ℓ of slope λ ∈ [−1,1].  (3.2)

*Step 3 (good pairs).* For x ∈ E_R, a ∈ 𝒜_R put e(a) = P(𝒳_θ | X₁=x, a₁=a); by 1.2(a) this is a κ_a^{(2)}-probability and does not depend on x. By (G4) ∫_{E_R×𝒜_R}P(dx,da)e(a) = P(𝒳_θ) = ε₀A_n, ε₀ = err. Let 𝒢 be the set of the (x,a) ∈ E_R×𝒜_R for which x ∉ a^⊥, (3.1) holds and e(a) ≤ √ε₀. Then
 P((X₁,a₁) ∈ (E_R×𝒜_R)∖𝒢) ≤ err·A_n.  (3.3)
Let (x,a) ∈ 𝒢, Q = Q_{x,a}. By (F2) κ_a(M^θ) ≤ e(a) = err; by (F3) Q∩V^θ = ∅, so κ_a(Q∖E^θ) = err. By (3.1) and (F3) κ_a(Q) = (pr_xκ_a)([−1,1]) ≥ (pr_xσ)([−1,1])−err ≥ σ(E^θ)−err ≥ 1/2−err. On the other hand 2κ_a(E^θ) ≤ 1+κ_a^{(2)}(E^θ×E^θ) ≤ 1+e(a). Consequently
 κ_a(E^θ) = 1/2+err, κ_a(Q_{x,a} Δ E^θ) = err.  (3.4)
If y ∈ E^θ and (y,y′) is not in the exceptional set of 𝒳_θ, then y ∈ E_R and y′ ∉ M̂_θ∪E^θ, i.e. y′ ∈ U^θ (F2). So κ_a^{(2)}(E_R×U^θ) ≥ κ_a(E^θ)−e(a) ≥ 1/4, and therefore
 P((X₁,a₁) ∈ 𝒢) ≤ 4P((X₁,a₁) ∈ 𝒢, X₂ ∈ E_R, X₃ ∈ U^θ) ≤ 4δ_n(θ).  (3.5)
Put G_a(y) = κ_a{y′ ∈ E^θ : v_{y′} ≤ v_y} for y ∈ a^⊥. Let (x,a) ∈ 𝒢, y ∈ Q_{x,a}, λ = λ_x(y). By (3.1), (3.2): Ψ(x∨y) = κ_a{y′ ∈ Q : λ_x(y′) ≤ λ} + err. By (F4) the set on the right is {y′ ∈ Q : v_{y′} ≤ v_y} if x is left of a and {y′ ∈ Q : v_{y′} ≥ v_y} if x is right of a. With (3.4) (κ_a has no atoms):
 Ψ(x∨y) = G_a(y)+err if x is left of a, Ψ(x∨y) = 1/2−G_a(y)+err if x is right of a.  (3.6)

*Step 4 (contradiction).* Let P_s = P(· | X₁,X₂ ∈ E_R, X₃ ∈ U^θ). It is symmetric in X₁,X₂, and on the conditioning event a₁,a₂ ∈ 𝒜_R by (F1). By (3.3) and (G3), P_s((X₁,a₁) ∉ 𝒢) = err. By (3.4), (3.5), P_s((X₁,a₁) ∈ 𝒢, X₂ ∉ Q_{X₁,a₁}) ≤ δ_n^{−1}∫_𝒢P(dx,da)κ_a(E^θ∖Q_{x,a}) ≤ err·P(𝒢)/δ_n = err. So, with P_s-probability 1−err, (3.6) holds for (x,a,y) = (X₁,a₁,X₂), and by symmetry also for (X₂,a₂,X₁). By (F5) exactly one of the statements "X₁ is left of a₁", "X₂ is left of a₂" is true. The two formulas for the same number Ψ(X₁∨X₂) give
 2G_{a₁}(X₂) + 2G_{a₂}(X₁) = 1+err with P_s-probability 1−err.  (3.7)
For x₃ ∈ U^θ, y ∈ E_R let g_{x₃}(y) = 2G_a(y), a the normal of y∨x₃, and ĝ = min(g,1−g). If g+g′ = 1+e then |ĝ−ĝ′| ≤ |e|. So there is ε = err with P_s(|ĝ_{X₃}(X₁)−ĝ_{X₃}(X₂)| > ε) ≤ ε. Given X₃ = x₃, the P_s-law of (X₁,X₂) is proportional to |det(x,y,x₃)|dN(x)dN(y) = |x∧x₃||y∧x₃||sin∠(x′,y′)|dN(x)dN(y) on E_R×E_R, where x′,y′ are the normalised projections to x₃^⊥; and |sin∠(x′,y′)| ≤ |sin∠(x′,z′)|+|sin∠(z′,y′)|. Lemma 3.1 (for the x₃ for which its ε′(x₃) is < 1/3; the others have P_s-probability ≤ 3ε) yields a measurable function p with
 P_s(p(X₃)−ε ≤ ĝ_{X₃}(X₂) ≤ p(X₃)+2ε) ≥ 1−9ε.  (3.8)
On the other hand let (x,a) ∈ 𝒢. For p ∈ ℝ let S_p = {y ∈ a^⊥∩E^θ : p−ε ≤ min(2G_a(y),1−2G_a(y)) ≤ p+2ε}. It is contained in two sets of the form {G_a ∈ I}, |I| = 3ε/2, and G_a is the distribution function (in the variable v) of the atomless measure κ_a restricted to E^θ; so κ_a(S_p) ≤ 3ε. Write f_a(B) = ∫_{B∩a^⊥}f. For y ∈ E^θ the density of κ_a is f(y)∫f(y″)|y×y″|²dy″/g̃(a) ≥ f(y)f_a(U^θ)/(2g̃(a)), since |y×y″|² ≥ 1/2 for y″ ∈ U^θ. So f_a(S_p) ≤ 6εg̃(a)/f_a(U^θ), and for every function p(·)
 κ_a^{(2)}{(y,y′) : y′ ∈ U^θ, y ∈ S_{p(y′)}} ≤ g̃(a)^{−1}∫_{U^θ∩a^⊥}f(y′)f_a(S_{p(y′)})dy′ ≤ 6ε.
Hence the left side of (3.8) is at most P_s((X₁,a₁) ∉ 𝒢)+δ_n^{−1}P((X₁,a₁) ∈ 𝒢)·6ε ≤ err+24ε = err. For τ small, then θ small, then n large this contradicts (3.8). ∎

## 4. Theorem C(ii), first part: the loss and the bad masses (level 1)

**4.0 Notation.** N_j → N_∞ = Σw_i(δ_{e_i}+δ_{−e_i}) weakly. d(x) = dist(x,{±e₁,…,±e_d}) (Euclidean), so 𝓐_j = ∫d dN_j → 0. B_i^r = {x ∈ S^{d−1} : min|x∓e_i| ≤ r}, F^r = S^{d−1}∖∪B_i^r; N_j(F^r) ≤ 𝓐_j/r. Constants C, c > 0 depend on d and the w_i (and on r_*), further dependence is indicated by indices; r₀ = r₀(d) > 0 is a small fixed radius; j is large. ∫|det(x,x₂,…,x_d)|dN_j^{d−1} converges uniformly in x to (d−1)!2^{d−1}Σ_i|x_i|∏_{l≠i}w_l ≥ c, and Z_{N_j} → Z_{N_∞} > 0. Hence the law of X₁ is between cN_j and CN_j, and given X₁ = x the density of (X₂,…,X_d) with respect to N_j^{d−1} is between c|det| and C|det|.
Write L = log|det(X₁,…,X_d)| − log|det(a₁,…,a_d)|. By C(i): h(a₁)−h(X₁) = Σ_m E I₁(N_{T_m}) − E L.
The dual basis of (x_i) is a_i/(a_i·x_i), and |a_i·x_i| = |det x|/|∧_{l≠i}x_l|. Hence |det a| = ∏|a_i·x_i|/|det x| and
 L = Σ_i log|∧_{l≠i}x_l| − (d−2)log|det(x₁,…,x_d)| ≤ (d−2)log(1/|det x|).  (4.1)
So ζ := |det|·L⁺ satisfies ζ ≤ (d−2)|det|log(1/|det|) ≤ C|det|^{3/4}; it extends to a continuous function on (S^{d−1})^d, zero where det = 0, invariant under permutations and sign changes; E L⁺ = Z_{N_j}^{−1}∫ζdN_j^d.

**4.1 Defects.** Fix a radius r ≤ r₀. A point of B_i^r has label i, a point of F^r is far. For (x₁,…,x_d) let k be the number of labels that do not occur. *Then* ∫1_{k≥2}|det|^{3/4}dN_j^d ≤ C_r𝓐_j^{3/2}, ∫1_{k≥2}|det|dN_j^d ≤ C_r𝓐_j², ∫1_{k≥1}|det|dN_j^d ≤ C_r𝓐_j. *Proof.* For every occurring label choose the point x with this label and smallest d(x); k points y₁,…,y_k remain. If y_m is not far, subtract ± the chosen point with the same label from y_m: |det| does not change and the new vector has length ≤ 2d(y_m). A far y_m has length 1 ≤ d(y_m)/r. By Hadamard |det| ≤ ∏_m(2/r)d(y_m), and ∫d^s dN_j ≤ C𝓐_j^s for s ≤ 1. ∎

**4.2 Definition of the bad sets.** 𝒞 = ∪_{i<k}S^{d−1}∩span(e_i,e_k), D_ρ = {y : dist(y,𝒞) ≥ ρ}. For i ≠ p, 0 < r ≤ r₀ let 𝒟^r_{ip} be the set of pairs x,y ∈ B_i^{r₀}, signs chosen such that both are near +e_i, for which ν = (x−y)/|x−y| satisfies |ν_p| ≥ r and max_{k≠i,p}|ν_k| ≥ √r. Put 𝔠_j(r) = Σ_{i≠p}∬_{𝒟^r_{ip}}|x−y|dN_jdN_j (non-increasing in r).

**Lemma 4.1 (loss).** For r ∈ (0,r₀] there is ρ(r) > 0 such that for j ≥ j(r)
 E L⁺ ≤ C√r𝓐_j + C N_j(D_{ρ(r)}) + C𝔠_j(r) + C_r𝓐_j^{3/2}. In particular E L⁺ ≤ C𝓐_j.
*Proof.* Labels with respect to r. *k ≥ 2:* contribution ≤ C_r𝓐_j^{3/2} by 4.1.
*k = 0:* we may take x_i = (e_i+M_i)/|e_i+M_i|, M_i ⊥ e_i, |M_i| ≤ 2r. L is a smooth function of M = (M_ik)_{i≠k} near 0, L(0) = 0. Its differential at 0 vanishes: log det(I+M) and log|e_i+M_i| are O(|M|²) (tr M = 0), and the rows of (I+M)^{−T} = I−M^T+O(|M|²), after normalisation, have determinant 1+O(|M|²). So ζ ≤ C|M|² ≤ CrΣd(x_i); contribution ≤ Cr𝓐_j.
*k = 1, one far point y, the label q does not occur:* let ω be the modulus of continuity of ζ and r′ < r with ω(Cr′) ≤ r². If another point is not in ∪B_i^{r′}, then k ≥ 2 with respect to r′: contribution ≤ C_r𝓐_j^{3/2}. Otherwise ζ ≤ ζ_q(y)+r², where ζ_q(y) is the value of ζ at (e₁,…,y,…,e_d) with y at place q. By (4.1) ζ_q(y) = ½|y_q|(Σ_{k≠q}log(y_q²+y_k²)−(d−2)log y_q²)⁺; this vanishes if y ∈ 𝒞 (either y_q = 0, or at most one y_k, k ≠ q, is ≠ 0). By continuity ζ_q(y) ≤ r² if dist(y,𝒞) ≤ ρ(r). Contribution ≤ C∫_{F^r}(2r²+C1_{D_ρ})dN_j+C_r𝓐_j^{3/2} ≤ Cr𝓐_j+CN_j(D_ρ)+C_r𝓐_j^{3/2}.
*k = 1, no far point:* two points x,y have the label i, a label p does not occur, x_l ∈ B_l^r for l ≠ i,p; signs such that x,y are near e_i, x_l near e_l. In (4.1) the terms of x and y are ≤ 0, so L ≤ Σ_{l≠i,p}log(|∧_{(l)}|/|det|), ∧_{(l)} the product of all points except x_l. Both |∧_{(l)}| = |x−y||x∧ν∧…| ≤ |x−y| and |det| = |x−y||det(x,ν,(x_l))| contain the factor |x−y|; |det(x,ν,(x_l))| = |ν_p|+O(r); ν ⊥ x+y gives |ν_i| ≤ Cr. (a) If |ν_k| < √r for all k ≠ i,p, then |det(x,ν,(x_l))| ≥ 1−Cr, L ≤ Cr, ζ ≤ Cr|x−y|. (b) If |ν_p| < r, then with t = |det|/|x−y| ≤ Cr: ζ ≤ (d−2)|x−y| t log(1/t) ≤ C√r|x−y|. (c) Otherwise (x,y) ∈ 𝒟^r_{ip} and ζ ≤ C|x−y|. As |x−y| ≤ d(x)+d(y), the contribution is ≤ C√r𝓐_j+C𝔠_j(r). The last claim follows with r = r₀, since N_j(D_ρ) ≤ 𝓐_j/ρ and 𝔠_j(r₀) ≤ C𝓐_j. ∎

**Lemma 4.2 (bad masses).** Suppose that I₁(N_j) ≤ C₁𝓐_j along a subsequence. Then, along it, N_j(D_ρ) = o(𝓐_j) and 𝔠_j(r) = o(𝓐_j) for all fixed ρ > 0, r ∈ (0,r₀].
*Proof.* Let I(x) = I(X₁∨X₂;a₁|X₁=x), so I₁(N_j) = ∫P(X₁∈dx)I(x). If A is an event determined by X₁∨X₂, 𝓑 one determined by ±a₁ and π = P(A∩𝓑|X₁=x), α = P(A|X₁=x), β = P(𝓑|X₁=x), then by the data processing inequality for the indicator of A∩𝓑
 I(x) ≥ π log(π/(αβ))+(1−π)log((1−π)/(1−αβ)) ≥ π log(π/(eαβ)).  (4.2)
For i ≤ d, κ > 0 let A_i^κ = {X₁∨X₂ meets no B_l^κ, l ≠ i}, 𝓑_i^κ = {a₁ ∉ B_i^κ}. *For x ∈ B_i^t, t ≤ r₀:*
 P(A_i^κ|X₁=x) + P(𝓑_i^κ|X₁=x) ≤ C_κ(t+𝓐_j).  (4.3)
Indeed there is κ′ ≤ κ such that neither event occurs if X₂,…,X_d lie in ∪_{l≠i}B_l^{κ′} with different labels. Otherwise some X_m ∈ F^{κ′} (probability ≤ C𝓐_j/κ′), or some X_m ∈ B_i^{κ′} (then |det| ≤ |x∧X_m| ≤ t+d(X_m)), or X_m, X_{m′} have the same label (|det| ≤ d(X_m)+d(X_{m′})); integrate the conditional density, which is ≤ C|det|.

(i) Suppose N_j(D_ρ) ≥ ε𝓐_j for infinitely many j. A point of D_ρ has at least three coordinates of modulus ≥ ρ₁ := ρ/(4√d). Passing to a subsequence and relabelling, N_j(D′) ≥ cε𝓐_j, D′ = {y : |y₁|,|y₂|,|y₃| ≥ ρ₁}. Let t_j = K𝓐_j with K so large that N_j(B_1^{t_j}) ≥ w₁ (possible: N_j(B_1^{r₀}) → 2w₁, N_j(B_1^{r₀}∖B_1^{t_j}) ≤ 1/K). Let x ∈ B_1^{t_j}, X₂ = y ∈ D′, X_l ∈ B_l^{κ₁} for l ≥ 3. If x = e₁ and X_l = e_l, then the unit vector of the projection of y to e₁^⊥ has two coordinates of modulus ≥ ρ₁, so span(e₁,y) has distance ≥ c(ρ₁) from every e_l, l ≥ 2; a₁ ∝ (y₂,−y₁,0,…,0) has distance ≥ c(ρ₁) from ±e₁; |det| = |y₂| ≥ ρ₁. By uniform continuity A_1^κ∩𝓑_1^κ occurs and |det| ≥ ρ₁/2, if κ, κ₁ are small depending on ρ₁ and j is large. So π ≥ c(ρ)ε𝓐_j =: c₂𝓐_j, while αβ ≤ C_ρ𝓐_j² by (4.3). As s ↦ s log(s/(eαβ)) increases for s ≥ αβ, (4.2) gives I(x) ≥ c₂𝓐_j log(c₂/(C_ρ𝓐_j)) for all x ∈ B_1^{t_j}, a set of P-probability ≥ c. Hence I₁(N_j)/𝓐_j → ∞, a contradiction.

(ii) Suppose 𝔠_j(r) ≥ ε𝓐_j for infinitely many j. For a subsequence and fixed i ≠ p, ∬_{𝒟}|x−y|dN_jdN_j ≥ cε𝓐_j with 𝒟 = 𝒟^r_{ip}; by symmetry at least half of it comes from d(x) ≤ d(y). The part with K𝓐_j < d(x) ≤ d(y) is ≤ ∬1[d(x) > K𝓐_j]2d(y) ≤ 2𝓐_j/K. Take K = K(ε) such that this is ≤ cε𝓐_j/4 and put t_j = K𝓐_j, J(x) = ∫1_𝒟(x,y)|x−y|dN_j(y). Then ∫_{B_i^{t_j}}J dN_j ≥ (cε/4)𝓐_j. Let x ∈ B_i^{t_j}, X₂ = y with (x,y) ∈ 𝒟, X_l ∈ B_l^{κ₁} for l ≠ i,p, with κ₁ small depending on r. Then |det| = |x−y||det(x,ν,(X_l))| = |x−y|(|ν_p|+O(t_j+κ₁)) ≥ (r/2)|x−y|. The plane span(x,y) = span(x,ν) is close to span(e_i,ν′), ν′ the normalised projection of ν to e_i^⊥ (|ν_i| ≤ Cr₀ ≤ 1/2); |ν′_p| ≥ r and |ν′_k| ≥ √r for some k ≠ i,p, so its distance from every e_l, l ≠ i, is ≥ r−Ct_j. Since a₁ ⊥ y, X_l, it is within C(r₀+κ₁) of ±e_p. So for κ = r/2 and j large A_i^κ∩𝓑_i^κ occurs, and π ≥ c_rJ(x), whereas αβ ≤ C_{K,r}𝓐_j². With ε₁ = c′ε small, {x ∈ B_i^{t_j} : J(x) ≥ ε₁𝓐_j} still carries ∫J dN_j ≥ (cε/8)𝓐_j, and there I(x) ≥ c_rJ(x)log(c_rε₁/(C_{K,r}𝓐_j)). So again I₁(N_j)/𝓐_j → ∞, a contradiction. ∎

**4.3 Consequence.** Suppose that (ii) fails: Δ(N_j) = h(a₁)−h(X₁) ≤ 0 for infinitely many j. From now on j runs through these indices. All I₁ are ≥ 0, so by C(i) and Lemma 4.1: Σ_m E I₁(N_{T_m}) ≤ E L ≤ E L⁺ ≤ C𝓐_j. The term m = 0 is I₁(N_j); so Lemma 4.2 applies, and Lemma 4.1 gives limsup E L⁺/𝓐_j ≤ C√r for every r. Hence E L⁺ = o(𝓐_j) and
 E I₁(N_{j,T}) = o(𝓐_j), T := T_{d−3} = (X₄,…,X_d) (for d = 3: I₁(N_j) = o(𝓐_j));  N_j(D_ρ) = o(𝓐_j), 𝔠_j(r) = o(𝓐_j) for all fixed ρ, r.  (4.4)

## 5. Theorem C(ii), second part: spread and projection to dimension 3 — PROVED (level 1)

We are in the situation of 4.3. For t > 0 the N_j/𝓐_j-mass of {d ≥ t} is ≤ 1/t. Passing to a subsequence, N_j/𝓐_j → N_⋆ vaguely on S^{d−1}∖{±e₁,…,±e_d}. By (4.4) N_⋆ is carried by 𝒞. For compact Y in this open set and φ ≥ 0 continuous on Y: limsup 𝓐_j^{−1}∫_Yφ dN_j ≤ ∫_Yφ dN_⋆.
For i ≠ p, θ ∈ (0,1) let R_ip(θ) = {x ∈ S^{d−1} : x_i ≠ 0, |x_p| ≤ |x_i|, |x_k| ≤ θ|x_i| for k ≠ i,p} and
 Z_ip(θ) = ∬_{R_ip(θ)²}|x_p/x_i − y_p/y_i|dN_j(x)dN_j(y) (non-decreasing in θ).

**Lemma 5.1.** Under the median condition of (ii) there is c_* > 0 (depending on d, w, r_*) with liminf_j Σ_{i≠p}Z_ip(θ)/𝓐_j ≥ c_* for every small θ.
*Proof.* (a) Let Y₀ be the closure of S^{d−1}∖∪U_i. If ρ = ρ(θ,r_*) is small and x ∈ Y₀, dist(x,𝒞) ≤ ρ, then x is near a circle in span(e_i,e_p); let |x_i| ≥ |x_p|. Then |x_i| ≥ 1/2, |x_k| ≤ ρ ≤ θ|x_i| for k ≠ i,p, so x ∈ R_ip(θ); as x is not in the interior of U_i, |x_p/x_i| ≥ r_*. Moreover Z_ip(θ) ≥ (r_*/2)N_j(R_ip(θ)∩{|x_p/x_i| ≥ r_*})N_j(R_ip(θ)∩{|x_p/x_i| ≤ r_*/2}), and the last factor tends to 2w_i. So N_j(Y₀) ≤ N_j(D_ρ)+CΣZ_ip(θ) = CΣZ_ip(θ)+o(𝓐_j).
(b) On U_i: ξ_k(x) = x_k/x_i and d(x) ≤ CΣ_{k≠i}|ξ_k(x)|. If ξ_k(x) > β_j𝓐_j, the condition with s = 1 gives ∫_{U_i}|ξ_k(x)−ξ_k(y)|dN_j(y) ≥ 0.4N_j(U_i)(ξ_k(x)−β_j𝓐_j); similarly for ξ_k(x) < −β_j𝓐_j with s = −1. Hence ∫_{U_i}|ξ_k|dN_j ≤ C∬_{U_i²}|ξ_k(x)−ξ_k(y)|dN_jdN_j+Cβ_j𝓐_j. Let W = U_i∖R_ik(θ) ⊂ {|ξ_l| > θ for some l ≠ i,k}. Then
 ∬_{U_i²}|ξ_k(x)−ξ_k(y)| ≤ Z_ik(θ)+C∫_W|ξ_k|dN_j+2N_j(W)∫_{U_i}|ξ_k|dN_j, and the last term is ≤ C_θ𝓐_j². A point of 𝒞∩W̄ has x_i ≠ 0 and |ξ_l| ≥ θ for an l ≠ i,k, so it lies in span(e_i,e_l) and ξ_k = 0; thus limsup 𝓐_j^{−1}∫_W|ξ_k|dN_j ≤ ∫_{W̄}|ξ_k|dN_⋆ = 0. So ∫_{U_i}d dN_j ≤ CΣ_kZ_ik(θ)+o(𝓐_j).
Adding (a) and (b): 𝓐_j ≤ CΣ_{i≠p}Z_ip(θ)+o(𝓐_j) with C independent of θ. ∎

**5.1 Choice of the pair.** For every small θ some pair (i,p) satisfies Z_ip(θ) ≥ (c_*/2d²)𝓐_j for infinitely many j. There are finitely many pairs and Z_ip(θ) is monotone in θ; so one pair works for all θ, and a diagonal choice (j_n with Z_ip(1/n) ≥ (c_*/2d²)𝓐_{j_n}, j_n ↑ ∞) gives a subsequence along which, after relabelling the coordinates so that (i,p) = (1,2),
 for every small θ: Z₁₂(θ) ≥ c𝓐_j for j ≥ j(θ), c independent of θ.  (5.1)

**5.2 Projection along T.** (For d = 3 omit this: T = ∅, Q_j = id, N′_j = N_j.) By (4.4) and monotonicity there are r_j → 0, ε_j → 0 with 𝔠_j(r_j) ≤ ε_j²𝓐_j. Let t_j = K𝓐_j with N_j(B_l^{t_j}) ≥ w_l for all l, J_l(y) = Σ_{p≠l}∫1[(x,y) ∈ 𝒟^{r_j}_{lp}]|x−y|dN_j(x), and
 𝒯_j = {(x₄,…,x_d) : x_l ∈ B_l^{t_j}, J_l(x_l) ≤ ε_j𝓐_j}. Since N_j{y : J_l(y) > ε_j𝓐_j} ≤ ε_j, P(T ∈ 𝒯_j) ≥ c > 0.
*Claim:* for every choice T_j ∈ 𝒯_j (j in any subsequence), liminf I₁(N_{j,T_j})/𝓐_j > 0.  (5.2)
Then inf_{T∈𝒯_j}I₁(N_{j,T}) ≥ c𝓐_j for some c > 0 and all large j (otherwise a sequence T_j would violate (5.2)), so E I₁(N_{j,T}) ≥ c′𝓐_j, contradicting (4.4). **This proves Theorem C(ii)**, once (5.2) is shown.

Let T_j = (x₄,…,x_d) ∈ 𝒯_j, E₀ = span(e₁,e₂,e₃). There is a rotation O_j with |O_j−I| ≤ C𝓐_j mapping (span T_j)^⊥ to E₀. Q_j := O_jP_{(span T_j)^⊥} : ℝ^d → E₀ satisfies Q_jx_l = 0 (l ≥ 4), ‖Q_j−P_{E₀}‖ ≤ C𝓐_j. Let N′_j be the image of |Q_jx|dN_j(x) under x ↦ x′ := Q_jx/|Q_jx| ∈ S(E₀) = S². It is a rotated copy of N_{j,T_j}, so I₁(N′_j) = I₁(N_{j,T_j}), its density is continuous, even, positive, and N′_j → Σ_{i≤3}w_i(δ_{e_i}+δ_{−e_i}) weakly. Let d′(x′) = dist(x′,{±e₁,±e₂,±e₃}).
 ∫d′dN′_j ≤ C𝓐_j:  (5.3)
for x ∈ B_i^{r₀}, i ≤ 3, x′ is within C(d(x)+𝓐_j) of ±e_i; for x ∈ B_l^{r₀}, l ≥ 4, |Q_jx| = |Q_j(x∓x_l)| ≤ d(x)+t_j; for x ∈ F^{r₀}, d′ ≤ 2 ≤ 2d(x)/r₀. So, for a further subsequence, N′_j/𝓐_j → N_* vaguely on S²∖{±e₁,±e₂,±e₃}, ∫d′dN_* < ∞.

**5.3 N_* is carried by the three coordinate circles C₁₂, C₁₃, C₂₃ of S².**  (5.4)
(For d = 3 this is (4.4).) Let ρ₁ > 0, Y = {x′ ∈ S² : |x′_i| ≥ ρ₁, i = 1,2,3}; we show N′_j(Y) = ∫1[x′∈Y]|Q_jx|dN_j(x) = o(𝓐_j). Let ρ₂ ∈ (0,1), and r ≤ r₀ so small that r ≤ cρ₁ and √r ≤ ρ₁ρ₂/2. For j large:
 – x ∈ B_i^r, i ≤ 3: x′ is near ±e_i, so x′ ∉ Y.
 – x ∈ B_l^{r₀}, l ≥ 4 (signs such that x, x_l are near +e_l), ν = (x−x_l)/|x−x_l|: Q_jx = |x−x_l|Q_jν. The part |Q_jν| ≤ ρ₂ contributes ≤ ρ₂∫|x−x_l|dN_j ≤ Cρ₂𝓐_j. If |Q_jν| > ρ₂ and x′ ∈ Y, then |(Q_jν)_i| ≥ ρ₁ρ₂ (i ≤ 3), so |ν₁|,|ν₂| ≥ ρ₁ρ₂/2 ≥ √r and (x,x_l) ∈ 𝒟^r_{l1} ⊂ 𝒟^{r_j}_{l1}; this part contributes ≤ J_l(x_l) ≤ ε_j𝓐_j.
 – All other x have d(x) ≥ r, a set of N_j-mass ≤ 𝓐_j/r. The part |Q_jx| ≤ ρ₂r contributes ≤ ρ₂𝓐_j. If |Q_jx| > ρ₂r and x′ ∈ Y, then |x_i| ≥ ρ₁ρ₂r/2 for i = 1,2,3; every point of 𝒞 has one of these three coordinates equal to 0, so x ∈ D_{ρ₁ρ₂r/2}: contribution o(𝓐_j) by (4.4).
So limsup N′_j(Y)/𝓐_j ≤ Cρ₂ for every ρ₂ > 0. ∎

**5.4 The hypotheses of Lemma 3.2.** We apply Lemma 3.2 to N′_j with A_j = 𝓐_j, the basis (e₁,e₂,e₃), ω_J = e₂ and R′ = {±(cosφ,sinφ,0) : |tanφ| ≤ b}, where b ∈ (1,1.1) is chosen such that N_* does not charge the four points q_b = ±(1,±b,0)/√(1+b²) (all but countably many b are possible). γ = 1/3 is admissible. (G1) and (G2) follow from the weak limit of N′_j.
*(G3).* Let θ be small and θ₁ = c′θ, c′ a small absolute constant. For x ∈ R₁₂(θ₁) and j ≥ j(θ) we have x′ ∈ E_R (note 1 < b). Put u′(x) = (Q_jx)₂/(Q_jx)₁. With y = x/x₁ = (1,y₂,…,y_d): u′ = (y₂+Σ_lq_{2l}y_l)/(1+Σ_lq_{1l}y_l), |q_{il}| ≤ C𝓐_j. So |u′(x)−u′(x̃)| ≥ |y₂−ỹ₂|−C𝓐_j|y−ỹ|, and |y−e₁| ≤ Cd(x) on R₁₂(θ₁) (points of R₁₂(θ₁) outside B_1^{r₀} are far). Since |Q_jx||x′₁| = |(Q_jx)₁| ≥ 1/2:
 ∬_{E_R²}|det(x′,y′,e₃)|dN′_jdN′_j ≥ ¼∬_{R₁₂(θ₁)²}|u′(x)−u′(x̃)|dN_jdN_j ≥ ¼Z₁₂(θ₁)−C𝓐_j² ≥ c″𝓐_j, c″ independent of θ (5.1).
Since |x′∧y′| ≤ C(d′(x′)+d′(y′)) on E_R² (points of E_R are near ±e₁ or have d′ ≥ c), ∬_{E_R²}|x′∧y′|dN′dN′ ≤ C𝓐_j. And |det(x′,y′,x₃)| ≥ |det(x′,y′,e₃)|−|x′∧y′||x₃∓e₃|. So for x₃ in a ball B_3^κ, κ ≤ min(θ/2,κ₀), κ₀ depending only on c″, C, the integral of |det(x′,y′,x₃)| over E_R² is ≥ (c″/2)𝓐_j. As N′_j(B_3^κ) → 2w₃: δ_j(θ) ≥ c𝓐_j for j ≥ j(θ), c independent of θ.
*(G4).* Fix θ. Labels for N′_j are taken with a radius r = r(θ) so small that the B_i^r (i ≤ 3) do not meet M̂_θ, B_2^r and B_3^r do not meet E_R, and no B_i^r meets the "shell" (E^θ∖E_R)∩∪_{a∈𝒜_R}a^⊥, whose points satisfy dist(u,{u₁,u₂}) ≤ 2K₂θ². By 4.1 and (5.3), P′_j(k ≥ 2) ≤ C_r𝓐_j² = o(𝓐_j) (k = number of missing labels among 1,2,3). Let 𝒳_θ occur and k ≤ 1. X₁ ∈ E_R has label 1 or is far.
 – If X₂,X₃ ∈ E^θ, then by a₁ ∈ 𝒜_R both have u within 2K₂θ² of R′, so they too have label 1 or are far; then k ≥ 2, excluded.
 – Otherwise X₂ or X₃, say X₂, lies in Y_θ := (M̂_θ∪(E^θ∖E_R))∩∪_{a∈𝒜_R}a^⊥, so it is far; X₁ has label 1, and X₃ label 2 or 3. a₁^⊥ does not meet B_2^r (its points with |v| ≤ θ have u near R′), so X₃ ∈ B_3^r. Using 4.1 with a radius κ < r we may even assume X₁ ∈ B_1^κ, X₃ ∈ B_3^κ, up to probability C_κ𝓐_j². Then |det(X₁,X₂,X₃)| ≤ |X₂·e₂|+Cκ. So limsup_j 𝓐_j^{−1}P′_j(𝒳_θ) ≤ C∫_{Ȳ_θ}(|y·e₂|+Cκ)dN_*(y), and κ → 0 gives limsup_j 𝓐_j^{−1}P′_j(𝒳_θ) ≤ C∫_{Ȳ_θ}|y·e₂|dN_*.
It remains to see that ∫_{Ȳ_θ}|y·e₂|dN_* → 0 as θ → 0. By (5.4) only the three circles matter. On C₁₃, y·e₂ = 0. Points of C₁₂∩Ȳ_θ have y₃ = 0, so they are in the closed shell, which shrinks to the four points q_b, and N_*({q_b}) = 0. Let y ∈ C₂₃∩Ȳ_θ, y ∈ a^⊥, a ∈ 𝒜_R. If |v_y| ≤ θ^{−1/2}, then u_y = m+sv_y is within C√θ of [u₁,u₂]; but u_y = u(e₂) ∉ [u₁,u₂] on C₂₃; impossible for small θ. So |v_y| ≥ θ^{−1/2}, and by (F2) y is within C√θ of ±e₃. Hence ∫_{C₂₃∩Ȳ_θ}|y·e₂|dN_* ≤ C∫_{0<dist(y,±e₃)≤C√θ}d′dN_* → 0, because ∫d′dN_* < ∞.
So Lemma 3.2 applies and gives (5.2). **Theorem C(ii) is proved.** ∎

## 6. Theorem A — PROVED (level 1)

**6.0 Standard facts.** K_j → K (bodies, Hausdorff metric) implies S_{K_j} → S_K weakly and ΠK_j → ΠK. For A ∈ GL(d): Π(AK) = |det A|A^{−T}ΠK, hence Π²(AK) = |det A|^{d−2}AΠ²K, so linear images of solutions are solutions. S_{AK} is |det A| times the image of |A^{−T}x|dS_K(x) under x ↦ A^{−T}x/|A^{−T}x|; so A(𝒦_+^d) = 𝒦_+^d. Δ(N) = h(a₁)−h(X₁) as before.

**6.1 The cube, normalisation.** Suppose there are solutions K_j ∈ 𝒦_+^d with distance → 1 from Q = [−1,1]^d. After linear maps K_j → Q, so S_{K_j} → S_Q = 2^{d−1}Σ(δ_{e_i}+δ_{−e_i}). *We may assume in addition that for all i ≠ k*
 S_{K_j}{x ∈ U_i : ξ_k(x) ≤ 0} = S_{K_j}{x ∈ U_i : ξ_k(x) ≥ 0} = ½S_{K_j}(U_i).  (6.1)
*Proof.* For a matrix B with zero diagonal and |B|_∞ := max|B_ki| ≤ ε₀ (small compared with r_*) let N_j^B be the image of |(I+B)x|dS_{K_j}(x) under x ↦ (I+B)x/|(I+B)x|; it is proportional to S_{A K_j}, A = (I+B)^{−T}. It has a positive continuous density depending continuously on B; so the median m_ik(B) of ξ_k on U_i with respect to N_j^B is unique and continuous in B. If x = ±(e_i+ξ)/|e_i+ξ|, |ξ| ≤ ε, and y = (I+B)x/|(I+B)x|, then ξ_k(y) = (ξ_k+B_ki+Σ_lB_klξ_l)/(1+Σ_lB_ilξ_l), |ξ_k(y)−B_ki| ≤ C₁ε. The S_{K_j}-mass of all other x tends to 0, uniformly in B; so for j ≥ j(ε): |m_ik(B)−B_ki| ≤ C₁ε for all |B|_∞ ≤ ε₀. The continuous map B ↦ (B_ki−m_ik(B))_{k≠i} sends the cube {|B|_∞ ≤ C₁ε} into itself; a fixed point (Brouwer) has all m_ik(B) = 0. With ε = ε_j → 0 we get A_j → I; replace K_j by A_jK_j. ∎

**6.2 Transfer to ΠK_j.** Put N_j = S_{K_j}, N′_j = S_{ΠK_j}, 𝓐_j = ∫d dN_j, 𝓐′_j = ∫d dN′_j. As ΠK_j → ΠQ = 2^{d−1}Q, N′_j → 2^{d(d−1)}Σ(δ_{e_i}+δ_{−e_i}). By 1.2, 1.3, for even Borel sets Y (a = normal of x₂,…,x_d)
 N′_j(Y) = (2/(d−1)!)∫1[a ∈ Y]|x₂∧…∧x_d|dN_j^{d−1}.  (6.2)
*c𝓐_j ≤ 𝓐′_j ≤ C𝓐_j.* (6.3) If x₂,…,x_d ∈ ∪B_i^{r₀} have different labels, then d(a) ≤ CΣd(x_l); otherwise some x_l is far (d(a) ≤ 2 ≤ 2d(x_l)/r₀) or two of them have the same label (|x₂∧…∧x_d| ≤ d(x_l)+d(x_m)). So 𝓐′_j ≤ C𝓐_j by (6.2). The same estimate for ΠK_j in place of K_j gives ∫d dS_{Π²K_j} ≤ C𝓐′_j, and S_{Π²K_j} = c_j^{d−1}S_{K_j}, c_j = |ΠK_j|/|K_j| → 2^{d(d−1)}.
*N′_j satisfies the median condition of C(ii).* Take Λ_j → ∞ with Λ_j²𝓐_j → 0. By symmetry let i = 1. Let 𝒮_j ⊂ U₂×…×U_d be the set of (x₂,…,x_d) with |ξ(x_l)| ≤ Λ_j𝓐_j for all l; N_j^{d−1}(∏_{l≥2}U_l∖𝒮_j) ≤ C/Λ_j. On 𝒮_j write M_l = ξ(x_l) ⊥ e_l; the normal is a ∝ e₁+ξ, ξ ⊥ e₁, with M_{l1}+ξ_l+Σ_{k≠1,l}M_{lk}ξ_k = 0. So |ξ_l(a)+M_{l1}| ≤ CΛ_j²𝓐_j² ≤ β_j𝓐′_j with β_j := C′Λ_j²𝓐_j → 0, a ∈ U₁, and |x₂∧…∧x_d| = 1+o(1). In (6.2) with Y ⊂ U₁, all (x₂,…,x_d) that are not permutations of points of 𝒮_j contribute o(1): some x_l outside ∪U_i, or two in the same U_i (|x₂∧…∧x_d| ≤ d(x_l)+d(x_m)), or |ξ(x_l)| > Λ_j𝓐_j for some l, or a near e_q, q ≠ 1. Hence N′_j(U₁) = 2∏_{l≥2}N_j(U_l)+o(1), and for s = ±1, l ≥ 2, by (6.1) for the index pair (l,1)
 N′_j{a ∈ U₁ : sξ_l(a) ≤ β_j𝓐′_j} ≥ 2N_j^{d−1}{(x₂,…,x_d) ∈ 𝒮_j : sξ₁(x_l) ≥ 0}−o(1) ≥ ∏_{l≥2}N_j(U_l)−o(1) = ½N′_j(U₁)−o(1) ≥ 0.4N′_j(U₁).

**6.3 End of the proof for the cube.** By (6.1) N_j satisfies the hypothesis of C(ii) (β_j = 0), by 6.2 N′_j does. So for large j Δ(S_{K_j}) > 0 and Δ(S_{ΠK_j}) > 0. But their sum is 0 by C(i). Contradiction; so ε_d > 0 exists. ∎

**6.4 Prisms (d = 3).** *Lemma 6.1.* Let N_j → N_∞ = w(δ_{e₃}+δ_{−e₃})+ν weakly, w > 0, ν an even measure on S(H), H = e₃^⊥, whose support contains three pairwise non-proportional vectors ω₁,ω₂,ω₃. Then liminf Δ(N_j) > 0.
*Proof.* ζ = |det|L⁺ is continuous (4.1), so E L⁺ → Z_{N_∞}^{−1}∫ζdN_∞³. For N_∞³-almost every triple with det ≠ 0 the points are, in some order, ±e₃, ω, ω′ ∈ S(H), and (4.1) gives L = log(|ω∧ω′|·1·1/|ω∧ω′|) = 0. So E L⁺ → 0, and Δ(N_j) = I₁(N_j)−E L ≥ I₁(N_j)−o(1). We apply Lemma 3.2 with A_j = 1, ω_J = ω₃ and a closed arc R′ of S(H)/± which contains ω₁, ω₂ in its interior, does not contain ω₃, and whose end points are not charged by ν. (G1): the compact set M̂_θ does not meet supp N_∞. (G2): ω₃ ∈ supp ν. (G3): liminf δ_j(θ) ≥ (2w/Z_{N_∞})∬_{(int R′)²}|ω∧ω′|dνdν > 0, a bound independent of θ. (G4): P_j(𝒳_θ) ≤ CN_j(M̂_θ)+Cθ+CN_j{|v| ≤ θ, dist(u,{u₁,u₂}) ≤ 2K₂θ²}: if a₁ ∈ 𝒜_R and X₂,X₃ ∈ E^θ, then |det| ≤ |X₂∧X₃| ≤ Cθ. The first term tends to 0 for fixed θ, the limsup of the third is ≤ Cν{dist(u,{u₁,u₂}) ≤ 2K₂θ²} → 0 (θ → 0). So liminf I₁(N_j) > 0. ∎

Suppose now that solutions K_j ∈ 𝒦_+³ and prisms P_j have distances → 1. Normalising the planar bases (John position) and passing to a subsequence, we may assume K_j → P = C×[−1,1]. If C is a parallelogram, P is a linear image of the cube: excluded by 6.3. Otherwise S_{K_j} → S_P = |C|(δ_{e₃}+δ_{−e₃})+2S_C, S_C the length measure of C on S(H); supp S_C contains three pairwise non-proportional directions (else C is a parallelogram). Also ΠK_j → ΠP = 2ΠC×|C|[−1,1], where ΠC is C rotated by 90° and dilated by 2; so S_{ΠK_j} has a limit of the same kind. By Lemma 6.1 Δ(S_{K_j}) > 0 and Δ(S_{ΠK_j}) > 0 for large j, contradicting C(i). ∎ **Theorem A is proved.**

## 7. Claim 1 — PROVED (level 1)

**7.0 The two remarks about S.** For A ∈ GL(d), φ(x) = A^{−T}x/|A^{−T}x|: V̄_{AK} = φ_*V̄_K, h_{AK}(φ(x)) = h_K(x)/|A^{−T}x|, f_{AK}(φ(x)) = |det A|²|A^{−T}x|^{d+1}f_K(x) (6.0 and 1.4). So f_{AK}h_{AK}^{d+1}∘φ = |det A|²f_Kh_K^{d+1} and S(AK) = S(K). By Jensen −∫log(f_Kh_K^{d+1})dV̄_K ≤ log∫(f_Kh_K^{d+1})^{−1}dV̄_K = log(∫h_K^{−d}dx/(d|K|)) = log(|K°|/|K|), so S(K) ≥ −log(|K||K°|) ≥ −2log|B| = S(B) by Blaschke–Santaló, with equality exactly for ellipsoids.

**7.1 First part.** Let K ∈ 𝒦_+^d, Π²K = cK. L = ΠK ∈ 𝒦_+^d is a solution too: Π²L = Π(cK) = c^{d−1}L. If (H_d) holds for the solutions K and L, then by invariance S(K) = S(cK) = S(ΠL) ≤ S(L) = S(ΠK) ≤ S(K). So S(ΠK) = S(K), and K is an ellipsoid by the equality case.

**7.2 The bodies in 𝓛_d are solutions.** *Products of solutions are solutions:* let K_i ⊂ ℝ^{d_i}, Π²K_i = c_iK_i, c_i = |ΠK_i|/|K_i| (1.3; also for d_i = 1, where Π[−a,a] = [−1,1]). From S_{K₁×K₂} = |K₂|S_{K₁}⊗δ₀+|K₁|δ₀⊗S_{K₂}: Π(K₁×K₂) = |K₂|ΠK₁×|K₁|ΠK₂. Apply this twice, with Π(sK_i) = s^{d_i−1}ΠK_i:
 Π²(K₁×K₂) = |K₁|^{d₂}|ΠK₂||K₂|^{d₁−1}Π²K₁ × |K₂|^{d₁}|ΠK₁||K₁|^{d₂−1}Π²K₂ = |K₁|^{d₂−1}|K₂|^{d₁−1}|ΠK₁||ΠK₂|·(K₁×K₂).
Segments are solutions; in ℝ² ΠK is 2K rotated by 90°, so Π²K = 4K; balls are solutions; linear images of solutions are solutions (section 6). So all bodies of 𝓛_d are solutions.

**7.3 Second part.** Let (H_j) hold for 3 ≤ j ≤ d. We show by induction on n ≤ d that every solution K ⊂ ℝ^n is in 𝓛_n (n = 1,2 trivial). For n ≥ 3, by [Ab1] either K ∈ 𝒦_+^n, and then K is an ellipsoid by 7.1; or K is a linear image of a product of two solutions of lower positive dimensions, which are in the respective classes 𝓛 by induction; then K ∈ 𝓛_n, since a product of linear images is a linear image of the product. ∎

## 8. Claim 3 (d = 3) — PROVED (level 1)

Notation of 1.3: k = h_L, g = f_L, ĥ = h_{ΠL}; by (1.2) m is the law of X₁ and m′ the law of a₁ for f.

**(a)** Let f = f_K, Π²K = cK, L = ΠK, c = |L|/|K|. Then ĥ = ch_K, m = V̄_K, m′ = V̄_L, |ΠL| = |cK| = c³|K| = c²|L|. So
 R(f_K) = ∫log(f_Kh_K⁴)dV̄_K+4log c−∫log(f_Lh_L⁴)dV̄_L−2log c = S(K)+2log|K|−S(L)−2log|L|+2log c = S(K)−S(ΠK).
ΠK is also a solution, hence R(f_{ΠK}) = S(ΠK)−S(Π²K) = S(ΠK)−S(K).

**(b)** *Jacobian.* The Haar measure dX/|det X|^d of GL(d) is invariant under X ↦ X^{−T}. If X has the rows r_iu_i (r_i > 0, |u_i| = 1), then dX/|det X|^d = ∏(dr_i/r_i)·du₁…du_d/|det(u)|^d, and X^{−T} has the rows ±ρ_ia_i, a_i the unit normal of the u_l, l ≠ i, ρ_i = 1/(r_i|a_i·u_i|). For fixed u, ∏dρ_i/ρ_i = ∏dr_i/r_i. Hence, modulo signs,
 du₁…du_d/|det(u₁,…,u_d)|^d = da₁…da_d/|det(a₁,…,a_d)|^d.  (8.1)
For d = 3: with normalisations 6|L| (1.3) and 6|ΠL| (the body with density g has h = h_{ΠL}), the P₁-density with respect to da db dc is f(X)f(Y)f(Z)|det(X,Y,Z)|⁴/(6|L||det(a,b,c)|³). So
 D(P₁‖P₂) = 3∫log f dm−3∫log g dm′+4E log|det(X,Y,Z)|−4E log|det(a,b,c)|+log(|ΠL|/|L|).
C(i) for d = 3 (with X₁∨X₂ = X∨Y, a₁ = Y∨Z): 4I(X∨Y;Y∨Z|X) = 4(h(a₁)−h(X₁))−4E log|det(a,b,c)|+4E log|det(X,Y,Z)|, where h(X₁) = −∫log(fĥ/(3|L|))dm, h(a₁) = −∫log(gk/(3|L|))dm′. Subtract:
 4I−D = 4∫log(fĥ)dm−4∫log(gk)dm′−3∫log f dm+3∫log g dm′−log(|ΠL|/|L|) = R(f). ∎

**(c)** ⟨·⟩ is the mean over S², ‖φ‖² = ⟨φ²⟩ = 1, Δφ = −λφ, λ = l(l+1), r = r_l, κ = κ_l; so κ(2−λ) = 2r. The operator Cf(n) = (2π)^{−1}∫|n·x|f(x)dx has C1 = 1 and (Δ+2)C = 2·(normalised Funk transform), since (Δ+2)|n·x| = 2δ_{n^⊥}; so Cφ = κφ, and C preserves means. All functions below are smooth in (x,t). With f = 1+tφ:
 k = πCf = π(1+tκφ); g = det(∇²k+kI) = π²(1+2trφ+t²g₂+…); ĥ = πCg = π³(1+2trκφ+t²ĥ₂+…).
Means: ∫g dx = ∫k(k+½Δk)dx (symmetry of mixed volumes), so ⟨g₂⟩ = κ²(1−λ/2) = κr, and ⟨ĥ₂⟩ = ⟨g₂⟩ = κr. Expanding the volume of a body with support function 1+tψ₁+t²ψ₂: |·|/|B| = 1+3t⟨ψ₁⟩+3t²⟨ψ₂⟩+3t²⟨ψ₁(ψ₁+½Δψ₁)⟩+O(t³). So |L|/(π³|B|) = 1+3rκt²+O(t³), |ΠL|/(π⁹|B|) = 1+(3rκ+12r³κ)t²+O(t³), log(|ΠL|/|L|) = 6log π+12r³κt²+O(t³). Next
 log(fĥ⁴) = 12log π+t(1+8rκ)φ+t²(4ĥ₂−½φ²−8r²κ²φ²)+…, fĥ/⟨fĥ⟩ = 1+t(1+2rκ)φ+O(t²) (mean 1),
 ∫log(fĥ⁴)dm = 12log π+t²[(1+2rκ)(1+8rκ)+4rκ−½−8r²κ²] = 12log π+t²[½+14rκ+8r²κ²],
 ∫log(gk⁴)dm′ = 6log π+t²[(2r+κ)(2r+4κ)+κr−2r²−2κ²] = 6log π+t²[2r²+11rκ+2κ²] (mod O(t³)).
R(f) = t²[½+3rκ−2κ²−2r²+8r²κ²−12r³κ]+O(t³) = ½t²(1−4r²)(1+6rκ−4κ²)+O(t³).
For l = 2: r₂ = P₂(0) = −½, coefficient 0. For even l ≥ 4: r² ≤ P₄(0)² = 9/64, so 1−4r² > 0, and |6rκ| = 12r²/((l−1)(l+2)) ≤ 12·(9/64)/18 < 0.1, 4κ² < 0.01; the coefficient is positive. ∎

## 9. Claim 4 (d = 3) — PROVED (level 1)

Π²K = cK, L = ΠK; so c = |L|/|K|, Π²L = c²L, ΠL = cK, f_{ΠL} = c²f_K, h_{ΠL} = ch_K. dū is the uniform probability measure on S², av_{u^⊥} the mean over the circle S(u^⊥).

**(a)** *Reduction to E = B.* For A ∈ GL(3) and φ(x) = A^{−T}x/|A^{−T}x| the quotients f_{AK}/f_{AE}, h_{AK}/h_{AE} at φ(x) equal f_K/f_E, h_K/h_E at x (7.0), V̄_{AE} = φ_*V̄_E, and c_{AK} = |det A|c_K, c_{AE} = |det A|c_E (section 6). So all three terms are invariant and we may take E = B: f_E = h_E = 1, V̄_E = dū, ΠB = πB, c_B = π³. Put F = ∫log f_K dū, F′ = ∫log f_L dū, H = ∫log h_K dū, H′ = ∫log h_L dū.
*First inequality.* By 1.3 f_L(u) = ½∬_{S(u^⊥)²}|y×y′|²f_K(y)f_K(y′)dydy′, and |y×y′|²dydy′/(2π²) is a probability measure with uniform marginals. Jensen: log f_L(u) ≥ 2log π+2av_{u^⊥}log f_K. Integrate over u: F′ ≥ 2log π+2F. The same for L in place of K (f_{ΠL} = c²f_K): 2log c+F ≥ 2log π+2F′. Together 2log c+F ≥ 6log π+4F, i.e. F ≤ ⅔log(c/π³).
*Second inequality.* h_L(u) = |M|, M = K|u^⊥ ⊂ u^⊥, a symmetric planar body with h_M = h_K on u^⊥. By Blaschke–Santaló in the plane and Jensen
 |M| ≤ π²/|M°|, |M°| = ½∫_{S(u^⊥)}h_K^{−2} = π av_{u^⊥}(h_K^{−2}) ≥ π exp(−2av_{u^⊥}log h_K).
So log h_L(u) ≤ log π+2av_{u^⊥}log h_K and H′ ≤ log π+2H. The same for L (h_{ΠL} = ch_K): log c+H ≤ log π+2H′ ≤ 3log π+4H, i.e. 2H ≥ ⅔log(c/π³).
*Equality* in the first (second) inequality forces f_K (h_K) to be constant on every great circle (continuity), hence constant, and K is a dilate of B = E. ∎

**(b)** Write E′ = ΠE, ϕ = log(f_K/f_E), ψ = log(f_L/f_{E′}), α = ∫ϕdV̄_K, β = ∫ψdV̄_L. By (1.2), (1.3) 𝒪^K is the law of (X₁,a₁) for f = f_K; its marginals are V̄_K and V̄_L. So D(𝒪^K‖𝒪^E) = α+β−log(|L|/|E′|). β_a^K is the law of (X₂,X₃) given a₁ = a for f = f_K (1.2(a), g̃ = 2f_L). As X₂, X₃ ~ V̄_K:
 ∫D(β_a^K‖β_a^E)dV̄_L(a) = E(ϕ(X₂)+ϕ(X₃))−∫ψdV̄_L = 2α−β.
The same with L in place of K: here a₁ ~ V̄_{ΠL} = V̄_K, X₂ ~ V̄_L (1.4), f_{ΠL} = c²f_K, f_{ΠE′} = c_E²f_E: ∫D(β_x^L‖β_x^{ΠE})dV̄_K(x) = 2β−α−2log(c/c_E). The sum of the last two integrals is α+β−2log(c/c_E). Finally P(K)/P(E) = (|L|/|E′|)(|E|/|K|)² and c/c_E = (|L|/|E′|)(|E|/|K|), so log(P(K)/P(E))−2log(c/c_E) = −log(|L|/|E′|). This is (b). ∎

**(c)** *p_a is the density of X₂ given a₁ = a:* for y ∈ S(a^⊥), ∫f(y′)|y×y′|²dy′ = trΣ_a−y^TΣ_ay = det(Σ_a)y^TΣ_a^{−1}y (2×2 matrices) and g̃(a) = 2g(a) = 2detΣ_a (1.3). Hence ∫(∫p_aφ)dm′(a) = Eφ(X₂) = ∫φdm. The functional w(p) is finite and bounded in terms of sup p: if 𝓔 ⊂ M ⊂ √2𝓔 (John), 𝓔 with half-axes s₁ ≥ s₂, then log|M|−2∫p log h_M ≤ log(2πs₁s₂)−2∫p log(s₁|cosθ|) ≤ log 2π+2sup p∫|log|cosθ||dθ; so Y(f) is well defined.
Let f = f_K. Take M = K|a^⊥ in the definition of w(p_a): |M| = h_L(a) = k(a), h_M = h_K on a^⊥. So ∫w(p_a)dm′(a) ≥ ∫log k dm′−2∫log h_K dm and, with ĥ = ch_K, m = V̄_K, m′ = V̄_L,
 Y(f_K) ≤ ∫log(f_Kĥ²h_K²)dm−∫log(gk⁴)dm′ = W(K)+2log c−W(L), W(K) := ∫log(f_Kh_K⁴)dV̄_K.
L is a solution with constant c² and ΠL = cK; W(cK) = W(K)+6log c. So Y(f_L) ≤ W(L)+4log c−W(cK) = W(L)−W(K)−2log c. Adding, Y(f_K)+Y(f_L) ≤ 0. ∎

## 10. Corollary B — PROVED from Theorem A and the quoted inputs (level 1)

Used throughout: the space of symmetric bodies modulo GL(d) is compact, and the set of solutions is closed in it (K_j → K, Π²K_j = c_jK_j ⟹ c_j = |ΠK_j|/|K_j| → c and Π²K = cK). For d = 3, [Ab1] says: a solution is either in 𝒦_+³ (real-analytic boundary, positive curvature; strictly convex) or a linear image of a product of solutions of dimensions 1 and 2, i.e. a prism (not strictly convex).

**(a), first statement.** Induction on d; for d = 1, 2 every solution is a segment, respectively a planar body. Let d ≥ 3 and suppose there are solutions K_j → Q = [−1,1]^d (after linear maps) which are not of the asserted form. By Theorem A K_j ∉ 𝒦_+^d for large j, so by [Ab1] K_j = A_j(K′_j×K″_j) with solutions K′_j ⊂ ℝ^m, K″_j ⊂ ℝ^{d−m}; for a subsequence m is constant, 1 ≤ m ≤ d−1. We may put K′_j, K″_j in John position; then for a subsequence K′_j → K′, K″_j → K″, and A_j, A_j^{−1} are bounded, A_j → A, so Q = A(K′×K″). Hence K′×K″ has exactly 2d facets; so K′, K″ are polytopes with 2m′ and 2m″ facets, m′+m″ = d. A symmetric polytope in ℝ^m with interior points has at least 2m facets, with equality only for parallelotopes. So m′ = m, m″ = d−m and K′, K″ are parallelotopes, i.e. K′_j, K″_j converge modulo linear maps to cubes. By induction they are, for large j, linear images of products of segments and planar symmetric bodies; so is K_j. Contradiction. ∎
**(a), second statement.** Let ε = ε₃ of Theorem A. A solution in ℝ³ with distance < 1+ε from a prism is not in 𝒦_+³, so it is a prism by [Ab1]. ∎

**(b)** By [Ab1] the strictly convex solutions in ℝ³ are exactly those in 𝒦_+³. Let K_j be such solutions, K_j → K modulo linear maps (subsequence). K is a solution, and not a prism by Theorem A; so K ∈ 𝒦_+³ by [Ab1]. This is compactness. P(K) = |ΠK|/|K|² is continuous and GL(3)-invariant (|Π(AK)| = |det A|²|ΠK|); so it attains its maximum on this (non-empty) compact set, and the maximum is < 8 by the quoted inequality. ∎

**(c)** Let K_j ∉ 𝓛_d be solutions, K_j → K modulo linear maps. K is a solution; we show K ∉ 𝓛_d. Suppose K ∈ 𝓛_d. Collect all segments, including the two segments of every parallelogram, in one cube: K is a linear image of L = Q₁⊕…⊕Q_s, where at most one Q_a is a cube [−1,1]^m, m ≥ 1, and the others are balls of dimension ≥ 3 or planar symmetric bodies that are not parallelograms. Only the cube is a segment or has a segment as direct summand.
 *s = 1:* L is a cube, then K_j ∈ 𝓛_d for large j by (a); or L is a ball, then K_j is an ellipsoid for large j by [Ab2] (d = 3: by the local statement assumed in (c)), so K_j ∈ 𝓛_d.
 *s ≥ 2, d = 3:* L = segment ⊕ planar body is a prism, and K_j is a prism for large j by (a), so K_j ∈ 𝓛₃.
 *s ≥ 2, d ≥ 4:* by [Sh], for large j, K_j is a linear image of Q′_{1,j}⊕…⊕Q′_{s,j} with solutions Q′_{a,j} of the same dimensions, Q′_{a,j} → Q_a modulo linear maps. If Q_a is a cube of dimension ≥ 3, Q′_{a,j} is in 𝓛 by (a); in dimensions 1, 2 every solution is in 𝓛; if Q_a is a ball of dimension ≥ 3, Q′_{a,j} is an ellipsoid by [Ab2]. So K_j ∈ 𝓛_d.
In all cases there is a contradiction. So the set of the classes of solutions outside 𝓛_d is closed in a compact space. ∎

## 11. Claim 2 — PROVED (level 1)

⟨·⟩ is the mean over S^{d−1}. For small t, 1+tψ is the support function of a body in 𝒦_+^d, and everything below is smooth in (x,t).
**Eigenvalues.** By Funk–Hecke r_l = C_l^ν(0)/C_l^ν(1), ν = (d−2)/2. With l = 2n, C_l^ν(0) = (−1)^n(ν)_n/n!, C_l^ν(1) = (2ν)_{2n}/(2n)!, (2ν)_{2n} = 4^n(ν)_n(ν+½)_n, (2n)!/n! = 4^n(½)_n: r_l = (−1)^n∏_{m=0}^{n−1}(2m+1)/(d−1+2m). So μ_2 = −1 and |μ_l| = ∏_{m=1}^{n−1}(2m+1)/(d−1+2m) < 1 for l ≥ 4 (d ≥ 3).
**Second variation.** Let h = 1+tψ₁+t²ψ₂+O(t³), ⟨ψ₁⟩ = 0. Then f = det(∇²h+hI) = 1+tf₁+t²f₂+O(t³), f₁ = (d−1)ψ₁+Δψ₁, f₂ = (d−1)ψ₂+Δψ₂+σ₂(∇²ψ₁+ψ₁I), and ⟨σ₂(∇²ψ₁+ψ₁I)⟩ = (d/2−1)⟨ψ₁f₁⟩ (symmetry of mixed volumes). As V̄ = hf dx/∫hf and |K| = |B|⟨hf⟩:
 S(K)−S(B) = ⟨hf log(fh^{d+1})⟩/⟨hf⟩−2log⟨hf⟩.
 ⟨hf⟩ = 1+t²(⟨ψ₂⟩+⟨f₂⟩+⟨ψ₁f₁⟩), log(fh^{d+1}) = t(f₁+(d+1)ψ₁)+t²(f₂−½f₁²+(d+1)ψ₂−½(d+1)ψ₁²). Insert ⟨f₂⟩ = (d−1)⟨ψ₂⟩+(d/2−1)⟨ψ₁f₁⟩: the terms with ψ₂ cancel ((d−1)+(d+1)−2−2(d−1) = 0) and
 S(K)−S(B) = ½t²⟨f₁²+(d+2)ψ₁f₁+(d+1)ψ₁²⟩+O(t³) = ½t²⟨(f₁+ψ₁)(f₁+(d+1)ψ₁)⟩+O(t³).  (11.1)
On harmonics of degree l, f₁ = (d−1−λ_l)ψ₁, and (d−λ_l)(2d−λ_l) = (λ_l−d)(λ_l−2d). With ψ₁ = ψ, ψ₂ = 0 this is the first formula.
**ΠK_t.** h_{ΠK_t} is a constant times Cf_{K_t}, C the cosine transform with C1 = 1. As (Δ+d−1)|u·x| = 2δ_{x^⊥}, (Δ+d−1)C = (d−1)·(normalised Funk transform); so C has the eigenvalue κ_l with (d−1−λ_l)κ_l = μ_l. Thus h_{ΠK_t} = const·(1+tψ₁+t²ψ₂+O(t³)), ψ₁ = Σκ_l(d−1−λ_l)ψ_l = Σμ_lψ_l. S is invariant under dilations; (11.1) gives the second formula. ∎

## 12. Claim 5 (d = 3) — PROVED (level 1)

Fix i and drop it: n_j ∈ x_i^⊥ ≅ ℝ² are unit vectors, ρ_j > 0, μ a density on ℝ², μ^{(j)} the law of ξ·n_j. As (x_i×x_j)×(x_i×x_l) = det(x_i,x_j,x_l)x_i, we have |det(x_i,x_j,x_l)| = s_ijs_il|n_j×n_l|, so n_j×n_l ≠ 0 for j ≠ l, and the conditional law of the last two indices is π(j,l) = ρ_jρ_l|n_j×n_l|/Z (j ≠ l), Z = Σ_{j≠l}ρ_jρ_l|n_j×n_l|; p(j) = Σ_lπ(j,l).
*Step 1.* G_jl(ξ) = |n_j×n_l|μ^{(j)}(ξ·n_j)μ^{(l)}(ξ·n_l) is a probability density on ℝ² (change of variables), and D = (Z/2)Ḡ with the probability density Ḡ = Σ_{j≠l}π(j,l)G_jl. Since H(μ) and H(μ^{(j)}) are finite and Ḡ ≥ π(j,l)G_jl, ∫μ log Ḡ is finite; by Gibbs' inequality −∫μ log Ḡ ≥ H(μ). So −½∫μ log D ≥ ½H(μ)−½log(Z/2).
*Step 2.* For j ≠ l the linear map ξ ↦ (ξ·n_j,ξ·n_l) has determinant ±|n_j×n_l|; so H(μ) ≤ H(μ^{(j)})+H(μ^{(l)})−log|n_j×n_l|. Averaging with the symmetric law π: Σ_jp(j)H(μ^{(j)}) ≥ ½H(μ)+½Σπ(j,l)log|n_j×n_l|.
*Step 3.* Insert both in the definition of t = t_i:
 t ≥ 2H(p)+Σ_jp(j)log ρ_j+½Σπ log|n_j×n_l|−½log(Z/2)−2log 2.
Here Σ_jp(j)log ρ_j+½Σπ log|n_j×n_l| = ½Σπ(j,l)log(ρ_jρ_l|n_j×n_l|) = ½log Z−½H(π). So t ≥ 2H(p)−½H(π)−(3/2)log 2.
*Step 4.* H(π) = 2H(p)−D(π‖p⊗p). The diagonal has π-probability 0 and (p⊗p)-probability s := Σp(j)²; by data processing D(π‖p⊗p) ≥ −log(1−s). By Jensen H(p) ≥ −log s. So
 t ≥ H(p)−½log(1−s)−(3/2)log 2 ≥ −½log(s²(1−s))−(3/2)log 2.
π is symmetric and vanishes on the diagonal, so 2p(j) = Σ_lπ(j,l)+Σ_lπ(l,j) ≤ 1, p(j) ≤ ½ and s ≤ ½. s²(1−s) increases on [0,2/3], so s²(1−s) ≤ 1/8 and t ≥ 0. Hence R′_at = 2Σm_it_i ≥ 0. (Equality in steps 3, 4 for two indices j with p = (½,½), i.e. n = 3.) ∎

## 13. Claim 6 (d = 3) — PROVED (level 1)

The statement also follows from C. Saroglou, A. Zvavitch, "Iterations of the projection body operator and a remark on Petty's conjectured projection inequality", J. Funct. Anal. 272 (2017), no. 2, 613–630, Theorem 1.1: for d ≥ 3 there is ε_d > 0 such that, if S_K is absolutely continuous and ‖f_{TK}−1‖_∞ < ε_d for some T ∈ GL(d), then Π^mK → B in the Banach–Mazur distance. (For a solution Π^{2m}K is a dilate of K, so K is an ellipsoid.) Here is a direct proof.
**Step 1 (normalisation).** By linear invariance (7.0) E = B, so 1−ε₀ ≤ f_K ≤ 1. C denotes absolute constants. For a symmetric traceless 3×3 matrix S with |S| ≤ 1/4 put G = (I+S)^{−1}, A = G^{−T}. By 7.0, f_{AK}(y) = |det(I+S)|²|(I+S)y|^{−4}f_K((I+S)y/|(I+S)y|). Let 𝓟₂ be the orthogonal projection to the harmonics of degree 2, identified with the symmetric traceless matrices T by y ↦ y^TTy. If f_K = 1, then f_{AK}(y) = 1−4y^TSy+O(|S|²); so in general |𝓟₂(f_{AK})+4S| ≤ C(|S|²+ε₀). Thus the continuous map S ↦ S+¼𝓟₂(f_{AK}) sends the ball |S| ≤ 2Cε₀ into itself if ε₀ is small; at a fixed point (Brouwer) 𝓟₂(f_{AK}) = 0. After a dilation we may therefore assume that the solution K satisfies
 f_K = 1+φ, φ even and continuous, ⟨φ⟩ = 0, 𝓟₂φ = 0, ‖φ‖_∞ ≤ C₁ε₀.
**Step 2 (the equation).** Let 𝓑(f,g)(u) = ½∬_{S(u^⊥)²}|y×y′|²f(y)g(y′)dydy′. By 1.3 f_{ΠK} = 𝓑(f_K,f_K). With the normalised Funk transform R: 𝓑(1,1) = π², 𝓑(1,φ) = π²Rφ. Hence f_{ΠK} = π²(1+φ′), φ′ = 2Rφ+q(φ), q(φ) = π^{−2}𝓑(φ,φ), |q(φ)| ≤ ‖φ‖_∞R|φ|. R is a contraction in L² and L^∞ (its eigenvalues satisfy |r_l| ≤ 1). So with the L²-norm: ‖q(φ)‖ ≤ ‖φ‖_∞‖φ‖, ‖φ′‖_∞ ≤ 3‖φ‖_∞, ‖φ′‖ ≤ 3‖φ‖. Again by 1.3 and Π²K = cK:
 c²(1+φ) = f_{cK} = 𝓑(f_{ΠK},f_{ΠK}) = π⁶(1+2Rφ′+q(φ′)) = π⁶(1+4R²φ+e), e = 2Rq(φ)+q(φ′), ‖e‖ ≤ 11‖φ‖_∞‖φ‖ ≤ Cε₀‖φ‖.
Taking means, c²π^{−6} = 1+⟨e⟩. For even l ≥ 4 the component of degree l gives (1+⟨e⟩−4r_l²)φ_l = e_l, where 4r_l² ≤ 4r_4² = 9/16. For small ε₀ the bracket is ≥ 1/4, so ‖φ_l‖ ≤ 4‖e_l‖. As φ has only components of degree l ≥ 4: ‖φ‖ ≤ 4‖e‖ ≤ Cε₀‖φ‖. So φ = 0 if ε₀ is small, f_K is constant, K is a ball (uniqueness in Minkowski's theorem), and the original body is an ellipsoid. ∎

## 14. Order of the constants

* Lemma 3.2: C₀, c₀, γ (hence K₁, K₂, K₃, c₅) are given; then τ, then θ, then n; the number ε of (3.7)–(3.8) is an "err" and is determined by them. The contradiction needs only 1−9ε > err+24ε.
* Lemma 4.1: r₀(d) → r → r′(r), ρ(r) → j. Lemma 4.2 (i): ρ, ε → ρ₁, K(w) → κ, κ₁ → j; (ii): r, ε → K(ε) → κ, κ₁, ε₁ → j. In 4.3 first j → ∞ with r fixed, then r → 0.
* Lemma 5.1: r_* is given; c_* does not depend on θ; θ → ρ(θ,r_*) → j. 5.1–5.2: K(w) → (r_j, ε_j) → 𝒯_j. 5.3: ρ₁ → ρ₂ → r → j, then ρ₂ → 0. 5.4: T_j → subsequence and N_* → b → θ → r(θ), κ → j, then κ → 0, then θ → 0.
* Section 6: ε → j(ε), then ε_j → 0 slowly; Λ_j → ∞ with Λ_j²𝓐_j → 0.

## 15. Remarks, and what was not checked

* All claims were proved without any lemma statements from the coordinator (level 1). No constants in the statements had to be changed; ε_d, ε₃, ε₀ are not explicit (compactness arguments).
* C(ii) uses of the sum Σ_m E I₁(N_{T_m}) only the terms m = 0 (bad masses) and m = d−3 (gain lemma); for d = 3 they coincide.
* The claim that the solutions near a prism need no normalisation of medians is not an omission: for three or more facet directions of the base the gain is bounded below by a positive constant, while the loss tends to 0.
* Not verified: the quoted inputs [Ab1], [Ab2], [Sh], "P(K) < 8 for solutions in ℝ³ that are not prisms", and "solutions in ℝ³ close to an ellipsoid are ellipsoids" were used exactly as stated, only in Claim 1 (second part) and Corollary B. The formal claim that R′_at is the leading term of an analogue of R (Claim 5) was not examined. (H_d) is an assumption, not a claim.
* Standard facts used without proof: weak continuity of K ↦ S_K, uniqueness in Minkowski's theorem, symmetry of mixed volumes, Blaschke–Santaló, John's theorem, Pinsker's and the data processing inequality, Brouwer's theorem, Funk–Hecke.
* Numerics: only one quick check (d = 3, axisymmetric f, l = 2, 4, 6) of the second order coefficients in Claims 2 and 3(c); agreement to 6 digits (e.g. l = 4: R/t² → 0.196723, S: 119, S(Π): 66.9375).
