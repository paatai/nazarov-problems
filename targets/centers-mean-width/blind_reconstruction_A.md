**STATUS (2026-12-07): FINAL. Verdicts: A1 VALID, A2 VALID (including the refined form, with T read via section widths), A3 VALID, A4 VALID (even with strict inequality). Comparison with the written proof not done (forbidden by the blindness rule).**

# Blind reconstruction A (level 1) — target centers-mean-width

Level: **1** (statements only). Sources used: `blind_statements_A.md`, `NOTE.md` §§1–5, standard convex geometry. No other
file of this target was opened (in particular not `constructor_A.md`, `NOTE.md` §6, any audit file, `blind_statements_B.md`,
`code_A/`, or any other agent's file). Consequently the step "compare with the written proof" of the protocol is **not** done
here; it is left to the coordinator. Own code: `code_blindA/` (numerical evidence only, §9).

| claim | verdict | key idea of my proof |
|---|---|---|
| A1 (d = 2, s vs c and s vs c(∂K), constant 1/2, sharp) | **VALID** | Lemma 1 (pairing θ ↔ −θ) gives s₁ ≤ (1+T)/2; c₁ ≥ T/2 (monotone section length); c(∂K)₁ ≥ T/2 via a Crofton formula, a shear, and concavity of the "right projection" π(t); sharpness: tall trapezoids |
| A2 (S_d = (d−1)/d, not attained; refined form) | **VALID** | Lemma 1 + Lemma 2: A(t)/(T−t)^{d−2} is nondecreasing on [0,T) (Minkowski sum with a segment of K_T realizing the width), hence c₁ ≥ T/d; sharpness: wedges conv({0}×B^{d−2}×[0,n²], {1}×{0}×[−n,n²+n]) |
| A3 ((2d−3)/(2d−2) ≤ B_d ≤ 1, d ≥ 3) | **VALID** | upper: s₁ < 1, c(∂K)₁ ≥ 0; lower: wedges with base radius n, slope n², length n³: s₁ → 1, c(∂K)₁ → 1/(2d−2) |
| A4 (bodies of revolution: ≤ w/2, sup = 1/2) | **VALID** (even strict) | Lemma 1 + Chebyshev (section volume κ r(t)^{d−1} nondecreasing up to the peak T of r); sharpness: frusta r(t) = n² + nt |

Precision note (§8.1): the refined form of A2 is true when T := max over directions v ∈ u^⊥ of the **largest** maximizer of
t ↦ w_{K_t}(v) (the width). If "width" were replaced by the support function h_{K_t}(v), the centroid half ⟨c,u⟩ ≥ T/d
would be **false** (oblique cones). With the width reading everything below is proved.

---

## 0. Normalization, notation, elementary facts

s, c(K), c(∂K) are equivariant under rigid motions, translations and dilations, and w_K(u) is translation invariant and
1-homogeneous. Hence for the ratios ⟨s − c, u⟩/w_K(u), ⟨s − c(∂K), u⟩/w_K(u) we may assume **u = e₁ and P_uK = [0,1]**, i.e.
h_K(−u) = 0, h_K(u) = 1, w_K(u) = 1. Replacing u by −u (equivalently K by −K) turns the one-sided bounds into the bounds for
|⟨·,u⟩|.

Write x = (t, x′), t = x₁, x′ ∈ ℝ^{d−1} ≅ u^⊥. Sections: K_t := {x′ : (t,x′) ∈ K}, t ∈ [0,1] (nonempty, compact, convex).
For v ∈ S^{d−2} (unit vectors of u^⊥): f_v(t) := h_{K_t}(v), w_v(t) := f_v(t) + f_{−v}(t) = w_{K_t}(v); A(t) := H^{d−1}(K_t).
T_v := max{t ∈ [0,1] : w_v(t) = max w_v} (largest peak time), **T := sup_v T_v**. Write s₁ = ⟨s(K),u⟩, c₁ = ⟨c(K),u⟩,
b₁ = ⟨c(∂K),u⟩. σ is the normalized measure on S^{d−1}.

**(F1)** f_v is concave and upper semicontinuous on [0,1]; hence so is w_v ≥ 0, the maximum of w_v is attained, the set of
maximizers is a closed interval (so T_v is well defined), and max w_v > 0.
*Proof.* If (t,x′), (s,y′) ∈ K then λ(t,x′)+(1−λ)(s,y′) ∈ K, so f_v(λt+(1−λ)s) ≥ λf_v(t)+(1−λ)f_v(s). If t_n → t and
x′_n ∈ K_{t_n} attain f_v(t_n), a subsequence converges to some x′ ∈ K_t (K compact), so limsup f_v(t_n) ≤ f_v(t). A usc concave
function on [0,1] attains its maximum on a closed interval. Finally K has an interior point p, 0 < p₁ < 1, and K_{p₁} contains a
(d−1)-ball around p′, so w_v(p₁) > 0. ∎

**(F1′)** v ↦ T_v is upper semicontinuous on S^{d−2}, so **T = max_v T_v is attained** at some v*.
*Proof.* With ρ := max_{x∈K}|x′|, |w_v(t) − w_{v′}(t)| ≤ 2ρ|v − v′| for all t. Let v_n → v, T_{v_n} → t*. Then, using usc of
w_v, w_v(t*) ≥ limsup w_v(T_{v_n}) ≥ limsup (max w_{v_n} − 2ρ|v_n−v|) ≥ max w_v. So t* is a maximizer of w_v and t* ≤ T_v. ∎
(For d = 2, S⁰ = {±1} and w_{+1} = w_{−1} =: w, the length of the vertical section.)

**(F2)** (Steiner point as mean support point.) h_K is convex, 1-homogeneous, Lipschitz, differentiable on a cone D of full
measure, and for θ ∈ D the support set F(K,θ) is the single point x_K(θ) := ∇h_K(θ) (Schneider, *Convex Bodies*, 2nd ed.,
Cor. 1.7.3). Then **s(K) = ∫ x_K(θ) dσ(θ)**: ∇h_K is 0-homogeneous, so ∫_{B^d} ∇h_K dx = (1/d)∫_{S^{d−1}} ∇h_K dH^{d−1}, while the
Gauss–Green formula for the Lipschitz function h_K on the unit ball gives ∫_{B^d} ∇h_K dx = ∫_{S^{d−1}} h_K(θ)θ dH^{d−1}(θ).
Normalizing, ∫∇h_K dσ = d∫h_K θ dσ = s(K). ∎ (This is the "equivalently" formula of `NOTE.md` §2.)

**(F3)** **0 < s₁ < 1.** For θ ∈ D, x_K(θ) ∈ K so x_K(θ)₁ ∈ [0,1]. There is a neighbourhood U of −u with x_K(θ)₁ ≤ 1/2 for
θ ∈ U ∩ D: otherwise θ_n → −u, x_K(θ_n) → x ∈ K (subsequence) with x₁ ≥ 1/2, but ⟨x,−u⟩ = lim h_K(θ_n) = h_K(−u) = 0. Hence
s₁ ≤ 1 − σ(U)/2 < 1; symmetrically s₁ > 0. ∎ (This is the elementary part of "s(K) ∈ int K".)

**(F4)** For 0 < t < 1, K_t contains a (d−1)-ball; hence A(t) > 0 and w_v(t) > 0 on (0,1).
*Proof.* Let B(p,ρ) ⊂ K. If p₁ = t we are done. If p₁ > t, pick q ∈ K with q₁ = 0 and λ := t/p₁ ∈ (0,1); then
λB(p,ρ) + (1−λ)q = B(λp + (1−λ)q, λρ) ⊂ K is a ball centred on {x₁ = t}. If p₁ < t use q ∈ K with q₁ = 1. ∎

---

## 1. Lemma 1 (Steiner point): s₁ ≤ (1 + T)/2

More precisely: for σ-a.e. θ, writing θ = (θ₁, r v) with r = |θ′| > 0, v ∈ S^{d−2},
x_K(θ)₁ + x_K(−θ)₁ ≤ 1 + T_v.

*Proof.* The set of θ with θ ∈ D, −θ ∈ D, θ′ ≠ 0 has full measure. Put τ := θ₁/r and
φ₊(t) := f_v(t) + τt, φ₋(t) := f_{−v}(t) − τt (concave on [0,1] by (F1)).
For (t,x′) ∈ K, ⟨(t,x′),θ⟩ = θ₁t + r⟨x′,v⟩ ≤ rφ₊(t), with equality for suitable x′ ∈ K_t; hence h_K(θ) = r max φ₊. If
x_K(θ) = (a, x′) then x′ ∈ K_a and rφ₊(a) ≥ ⟨x_K(θ),θ⟩ = h_K(θ), so **a ∈ argmax φ₊**. Likewise, since −θ = (−θ₁, r(−v)),
b := x_K(−θ)₁ ∈ argmax φ₋.
A concave function is nondecreasing to the left of any maximizer (if t₁ < t₂ ≤ a, t₂ = λt₁ + (1−λ)a with λ ∈ [0,1), so
φ(t₂) ≥ λφ(t₁) + (1−λ)φ(a) ≥ φ(t₁)). So φ₊ is nondecreasing on [0,a], φ₋ on [0,b], and w_v = φ₊ + φ₋ is nondecreasing on
[0,m], m := min(a,b). If m > T_v we would get w_v(m) ≥ w_v(T_v) = max w_v, i.e. a maximizer larger than T_v — impossible. So
m ≤ T_v and a + b = m + max(a,b) ≤ T_v + 1. Finally, by the symmetry θ ↦ −θ of σ and (F2),
s₁ = ∫ x_K(θ)₁ dσ = ½∫ (x_K(θ)₁ + x_K(−θ)₁) dσ ≤ ½(1 + T). ∎

(Only the fact that T_v is the *largest* maximizer of the *width* w_v is used; see §8.1.)

## 2. Lemma 2 (centroid): c₁ ≥ T/d, with strict inequality if T < 1

**Lemma 2a (section volumes decay at most like (τ − t)^{d−2}).** Let v ∈ S^{d−2} and let τ ∈ (0,1] be a maximizer of w_v
(e.g. τ = T_v). Then for 0 ≤ s < t < τ,
A(t) ≥ ((τ − t)/(τ − s))^{d−2} A(s); equivalently t ↦ A(t)(τ − t)^{−(d−2)} is nondecreasing on [0,τ).

*Proof.* Put λ := (τ − t)/(τ − s) ∈ (0,1), so t = λs + (1−λ)τ and, by convexity of K, K_t ⊇ λK_s + (1−λ)K_τ. Pick p, q ∈ K_τ with
⟨q,v⟩ = f_v(τ), ⟨p,v⟩ = −f_{−v}(τ); then ⟨q − p, v⟩ = w_v(τ) > 0 (F1). Let e := (q−p)/|q−p|, so ⟨e,v⟩ = w_v(τ)/|q−p| > 0, and
K_t ⊇ λK_s + (1−λ)p + [0, (1−λ)|q−p|] e.
Two elementary facts in ℝ^{d−1} (for d = 2, H⁰ is counting measure):
(i) for compact convex X and ℓ ≥ 0, H^{d−1}(X + [0,ℓ]e) = H^{d−1}(X) + ℓ H^{d−2}(P_{e^⊥}X) (Fubini along lines parallel to e: a line
meeting X in y + [α,β]e meets X + [0,ℓ]e in y + [α, β+ℓ]e);
(ii) H^{d−1}(K_s) ≤ H^{d−2}(P_{e^⊥}K_s) · w_v(s)/⟨e,v⟩, since a chord y + [0,ℓ]e ⊂ K_s satisfies ℓ⟨e,v⟩ ≤ w_{K_s}(v) = w_v(s).
If w_v(s) = 0 then A(s) = 0 and there is nothing to prove. Otherwise, by (i) applied to X = λK_s and then (ii),
A(t) ≥ λ^{d−1}A(s) + (1−λ)|q−p| λ^{d−2} H^{d−2}(P_{e^⊥}K_s) ≥ λ^{d−1}A(s) + (1−λ)λ^{d−2} (w_v(τ)/w_v(s)) A(s) ≥ λ^{d−2}A(s),
because |q−p|⟨e,v⟩ = w_v(τ) ≥ w_v(s). ∎

**Proof of Lemma 2.** By (F1′) take v* with T_{v*} = T. If T = 0, c₁ > 0 = T/d by (F4). Let T > 0 and
φ(t) := A(t)(T − t)^{−(d−2)}, nondecreasing on [0,T) by Lemma 2a. Since ∫₀^T t(T−t)^{d−2}dt = T^d/(d(d−1)) and
∫₀^T (T−t)^{d−2}dt = T^{d−1}/(d−1), we have ∫₀^T (t − T/d)(T − t)^{d−2} dt = 0, hence
∫₀^T (t − T/d) A(t) dt = ∫₀^T (t − T/d)(φ(t) − φ(T/d))(T − t)^{d−2} dt ≥ 0
(the integrand is ≥ 0 pointwise; T/d < T). Moreover ∫_T^1 (t − T/d)A(t)dt ≥ 0, and > 0 if T < 1 by (F4). So
∫₀^1 (t − T/d)A(t)dt ≥ 0 (> 0 if T < 1), i.e. c₁ = ∫tA/∫A ≥ T/d (> if T < 1). ∎

## 3. Claim A2: S_d = (d−1)/d for every d ≥ 2, not attained; the refined form holds

*Refined form.* Lemma 1 and Lemma 2 are exactly "⟨s(K),u⟩ ≤ (1+T)/2 and ⟨c(K),u⟩ ≥ T/d" (normalized P_uK = [0,1]).

*Upper bound, strict.* If T < 1: s₁ − c₁ < (1+T)/2 − T/d = (d−1)/d − (1−T)(d−2)/(2d) ≤ (d−1)/d (strict by Lemma 2).
If T = 1: s₁ − c₁ < 1 − 1/d by (F3) and Lemma 2. Hence ⟨s(K) − c(K), u⟩ < ((d−1)/d) w_K(u) for every K, u (and by u ↦ −u,
|⟨s − c, u⟩| < ((d−1)/d) w_K(u)).

*Sharpness (wedges).* For n ≥ 1 let (coordinates (t, y, z) ∈ ℝ × ℝ^{d−2} × ℝ; for d = 2 omit y)
K_n := {0 ≤ t ≤ 1, |y| ≤ 1 − t, −nt ≤ z ≤ n² + nt} = conv({0} × B^{d−2} × [0,n²], {1} × {0} × [−n, n² + n]),
a convex body with P_uK_n = [0,1] (a wedge over the edge at t = 1; for d = 2 a tall trapezoid).
- Centroid: A(t) = κ_{d−2}(1−t)^{d−2}(n² + 2nt), so c₁ = ∫₀¹t(1−t)^{d−2}(1 + 2t/n)dt / ∫₀¹(1−t)^{d−2}(1 + 2t/n)dt → 1/d.
- Steiner point: for θ = (θ₁, θ_y, θ_z), h_{K_n}(θ) = max_{t∈[0,1]} [ |θ_y| + (θ_z)₊n² + t β(θ) ], β(θ) := θ₁ − |θ_y| + n|θ_z|
  (for fixed t the section is (1−t)B^{d−2} × [−nt, n²+nt]). If β(θ) > 0 every support point has t = 1. Since |θ₁| + |θ_y| ≤ √2,
  β > 0 whenever |θ_z| > 2/n, so (with x_K(θ)₁ ≥ 0) s₁ ≥ σ{|θ_z| > 2/n} → 1 − σ{θ_z = 0} = 1.
Hence ⟨s − c, u⟩/w → (d−1)/d, so S_d = (d−1)/d, and by the strict upper bound the supremum is not attained. ∎

(Numerically, d = 3: s₁ − c₁ = 0.580, 0.658, 0.6658 for n = 10, 100, 1000; `code_blindA/check3d.py`.)

## 4. Lemma 3 (planar boundary centroid): for d = 2, b₁ ≥ T/2, strictly if T < 1

Here d = 2, w(t) is the length of the vertical section, T its largest maximizer.

**Step 1 (Crofton-type representation).** For e ∈ S¹ and y ∈ e^⊥ let x_±(e,y) be the endpoints of the chord K ∩ (y + ℝe).
For every bounded Borel g on ℝ²,
∫_{∂K} g |⟨n,e⟩| dH¹ = ∫_{P_{e^⊥}K} [g(x₊) + g(x₋)] dy,  hence  (2/π) ∫_{∂K} g dH¹ = ∫_{S¹} dσ(e) ∫_{P_{e^⊥}K} [g(x₊) + g(x₋)] dy.
Proof: in coordinates (η, ζ) along e^⊥ and e, ∂K consists of the graphs of a convex γ₋ and a concave γ₊ over P_{e^⊥}K = [η₀,η₁]
(both continuous, Lipschitz on compact subintervals of (η₀,η₁)) and at most two segments parallel to e over η₀, η₁, on which
⟨n,e⟩ = 0. On the graphs dH¹ = (1+γ′²)^{1/2}dη and |⟨n,e⟩| = (1+γ′²)^{−1/2} a.e.; monotone convergence gives the first identity.
For y in the open interval the line meets int K, so its intersection with ∂K is exactly {x₊, x₋}. The second identity follows
from ∫_{S¹}|⟨n,e⟩|dσ(e) = 2/π and Tonelli.

Apply this with g(x) = x₁ − T/2: it suffices that I(e) := ∫_{P_{e^⊥}K}[x₊₁ + x₋₁ − T] dy ≥ 0 for every e (> 0 if T < 1).

**Step 2 (reduction to horizontal chords by a shear).** If e = ±e₂ the chords are the vertical sections {t} × K_t, so
I(e) = ∫₀¹(2t − T)dt = 1 − T. If e = ±(cos α, sin α) with cos α ≠ 0, the shear Φ(t,y) = (t, y − t tan α) maps lines parallel to e
onto horizontal lines, preserves first coordinates, maps K to a planar convex body Φ(K) with P_uΦ(K) = [0,1] whose vertical
sections are translates of those of K (same w, same T), and the transversal parameters satisfy dy = |cos α| dc. Hence
I(e) = |cos α| ∫ [α(c) + β(c) − T] dc, where {α(c) ≤ t ≤ β(c)} × {c} is the horizontal chord of L := Φ(K) at height c.

**Step 3 (horizontal chord lemma).** Let L be a planar convex body with P_uL = [0,1], section length w, T a maximizer of w,
P_{e₂}L = [c₀,c₁], W := c₁ − c₀, horizontal chords [α(c), β(c)]. Then
∫_{c₀}^{c₁} (α + β − T) dc ≥ [T w(T) − ∫₀^T w] + ∫_T^1 w ≥ ∫_T^1 w ≥ 0.
*Proof.* Let π(t) := H¹(P_{e₂}(L ∩ {x₁ ≥ t})), t ∈ [0,1].
(a) π is concave: for t = λt₁ + (1−λ)t₂, L ∩ {x₁ ≥ t} ⊇ λ(L ∩ {x₁ ≥ t₁}) + (1−λ)(L ∩ {x₁ ≥ t₂}), and lengths of projections are
Minkowski linear.
(b) π(0) = W; π(t) ≥ w(T) for t ≤ T (L ∩ {x₁ ≥ t} ⊇ section at T); π(t) ≥ w(t) for all t.
(c) ∫β dc = ∫₀¹ π(t) dt: β(c) = ∫₀¹ 1{β(c) > t} dt and, for t < 1, {c : β(c) > t} = P_{e₂}(L ∩ {x₁ > t}), an interval whose
closure is P_{e₂}(L ∩ {x₁ ≥ t}) (the closure of L ∩ {x₁ > t} is L ∩ {x₁ ≥ t}, a convex body); Tonelli.
(d) ∫(β − α)dc = |L| = ∫₀¹ w (Fubini).
So ∫(α + β − T)dc = 2∫₀¹π − ∫₀¹w − TW. If T > 0, (a),(b) give π(t) ≥ (1 − t/T)W + (t/T)w(T) on [0,T], hence
∫₀^T π ≥ T(W + w(T))/2, and ∫_T^1 π ≥ ∫_T^1 w. Therefore ∫(α + β − T)dc ≥ T(W + w(T)) + 2∫_T^1 w − ∫₀¹w − TW
= [Tw(T) − ∫₀^T w] + ∫_T^1 w, and Tw(T) ≥ ∫₀^T w since w ≤ w(T). If T = 0 the claim reads ∫(α+β)dc ≥ ∫w, true as α ≥ 0. ∎

**Conclusion.** I(e) ≥ 0 for every e, and if T < 1 then I(e) > 0 for every e (∫_T^1 w > 0 by (F4), and 1 − T > 0). By Step 1,
∫_{∂K}(x₁ − T/2) dH¹ ≥ 0 (> 0 if T < 1), i.e. b₁ ≥ T/2 (> if T < 1). ∎

## 5. Claim A1 (d = 2)

(i) |⟨s − c, u⟩| < w_K(u)/2 and S₂ = 1/2: this is A2 with d = 2 (§3; the sharp family is the trapezoid
conv{(0,0),(0,n²),(1,n²+n),(1,−n)}).
(ii) ⟨s − c(∂K), u⟩ < w_K(u)/2: if T < 1, s₁ ≤ (1+T)/2 (Lemma 1) and b₁ > T/2 (Lemma 3); if T = 1, s₁ < 1 (F3) and b₁ ≥ 1/2. In
both cases s₁ − b₁ < 1/2. With u ↦ −u we get the absolute value.
(iii) B₂ ≥ 1/2: for the same trapezoid (vertices (0,0), (1,−n), (1,n²+n), (0,n²)), s₁ ≥ σ{θ₁ + n|θ₂| > 0} → 1 (as in §3), and
the boundary consists of the left side (length n², at t = 0), the right side (length n² + 2n, at t = 1) and two slanted sides
(length (1+n²)^{1/2} each, centroid t = 1/2), so b₁ = (n² + 2n + (1+n²)^{1/2}) / (2n² + 2n + 2(1+n²)^{1/2}) → 1/2.
Hence s₁ − b₁ → 1/2 and B₂ = 1/2 (not attained). Numerically: s₁ − b₁ = 0.4919, 0.49918, 0.499918 for n = 100, 1000, 10⁴. ∎

## 6. Claim A3 (d ≥ 3): (2d−3)/(2d−2) ≤ B_d ≤ 1

*Upper bound.* ∂K ⊂ K ⊂ {x₁ ≥ 0} gives b₁ ≥ 0, and s₁ < 1 (F3); so ⟨s − c(∂K), u⟩ < w_K(u) for all K, u and B_d ≤ 1.

*Lower bound.* With R, H, M > 0 let K = {(t,y,z) ∈ ℝ × ℝ^{d−2} × ℝ : 0 ≤ t ≤ 1, |y| ≤ R(1−t), −Ht ≤ z ≤ M + Ht}, and take
R = n, H = n², M = n³. Let κ := κ_{d−2} (so H^{d−3}(S^{d−3}) = (d−2)κ).
- Steiner point: as in §3, h_K(θ) = max_t [R|θ_y| + (θ_z)₊M + tβ(θ)] with β = θ₁ − R|θ_y| + H|θ_z|, so
  s₁ ≥ σ{|θ_z| > (R+1)/H} = σ{|θ_z| > (n+1)/n²} → 1.
- Boundary (up to H^{d−1}-null sets; the face t = 1 is a segment, null since d ≥ 3):
  (i) base {t = 0}: area κR^{d−2}M, at t = 0;
  (ii) lateral part {|y| = R(1−t)} = (lateral surface Σ of the cone {|y| ≤ R(1−t)} ⊂ ℝ^{d−1}) × z-interval of length M + 2Ht;
  parametrizing Σ by y = R(1−t)ω, ω ∈ S^{d−3}, the tangent ∂_t = (1, −Rω) is orthogonal to the sphere directions and has length
  (1+R²)^{1/2}, so dH^{d−2}_Σ = (1+R²)^{1/2}(R(1−t))^{d−3} dt dω; area ∫₀¹ (1+R²)^{1/2}R^{d−3}(d−2)κ(1−t)^{d−3}(M + 2Ht) dt;
  (iii) the two faces z = M + Ht, z = −Ht: graphs over the cone (volume κR^{d−2}/(d−1)) with area factor (1+H²)^{1/2}: total
  area 2(1+H²)^{1/2}κR^{d−2}/(d−1), first moment 2(1+H²)^{1/2}κR^{d−2}/(d(d−1)).
  Dividing area and first moment ∫ x₁ dH^{d−1} by κR^{d−2}M:
  area/(κR^{d−2}M) = 1 + (1+R^{−2})^{1/2}(d−2)∫₀¹(1−t)^{d−3}(1 + 2Ht/M)dt + 2(1+H²)^{1/2}/((d−1)M) → 1 + 1 = 2,
  moment/(κR^{d−2}M) = (1+R^{−2})^{1/2}(d−2)∫₀¹t(1−t)^{d−3}(1 + 2Ht/M)dt + 2(1+H²)^{1/2}/(d(d−1)M) → 1/(d−1),
  using H/M = 1/n → 0, R → ∞, ∫₀¹(1−t)^{d−3} = 1/(d−2), ∫₀¹t(1−t)^{d−3} = 1/((d−2)(d−1)). So b₁ → 1/(2d−2).
Hence ⟨s − c(∂K), u⟩/w_K(u) → 1 − 1/(2d−2) = (2d−3)/(2d−2), i.e. B_d ≥ (2d−3)/(2d−2). ∎
(Numerically, d = 3: s₁ − b₁ = 0.663, 0.721, 0.741, 0.747 for n = 10, 30, 100, 300.)
(For d = 2 the same family is the trapezoid of §5 and gives 1/2 = (2d−3)/(2d−2), consistent with B₂ = 1/2.)

## 7. Claim A4 (bodies of revolution)

Let K be a body of revolution about an axis a + ℝu. For d ≥ 3 the rotations fixing the axis act transitively on the spheres of
u^⊥ centred at a, so each K_t is a (d−1)-ball a + r(t)B^{d−1} (possibly a point); for d = 2, "revolution" means reflection
symmetry in the axis and K_t is an interval centred at a. In all cases w_v(t) = 2r(t) for every v, so r is concave, T_v = T :=
the largest maximizer of r for every v, and A(t) = κ_{d−1}r(t)^{d−1} is nondecreasing on [0,T]. Then:
- s₁ ≤ (1+T)/2 (Lemma 1);
- c₁ ≥ T/2, strictly if T < 1: ∫₀^T (t − T/2)A dt = ∫₀^T (t − T/2)(A(t) − A(T/2))dt ≥ 0 (Chebyshev), and ∫_T^1 (t − T/2)A dt ≥ 0,
  > 0 if T < 1 (F4);
- hence s₁ − c₁ < 1/2 (if T < 1 by the strict centroid bound; if T = 1 by s₁ < 1).
K ↦ −K (again a body of revolution) gives |⟨s − c, u⟩| < w_K(u)/2 — slightly stronger than the claimed "≤".
*Supremum 1/2.* Frusta K = {(t,x′) : 0 ≤ t ≤ 1, |x′| ≤ n² + nt}: h_K(θ) = n²|θ′| + max_t t(θ₁ + n|θ′|), so s₁ ≥ σ{|θ′| > 1/n} → 1,
and c₁ = ∫₀¹t(1 + t/n)^{d−1}dt / ∫₀¹(1 + t/n)^{d−1}dt → 1/2. So s₁ − c₁ → 1/2, and 1/2 is the supremum (not attained). ∎

## 8. Remarks

**8.1 Meaning of T (precision check of the refined form).** For the oblique cone K = conv({0} × B, (1, p)), B ⊂ ℝ^{d−1} a
(d−1)-body and p ∉ B, the sections are (1−t)B + tp: the *widths* (1−t)w_B(v) all decrease (T = 0, no contradiction), but the
*support functions* h_{K_t}(v) = (1−t)h_B(v) + t⟨p,v⟩ increase for v with ⟨p,v⟩ > h_B(v) (peak time 1), while
c₁ = 1/(d+1) < 1/d. So "⟨c,u⟩ ≥ T/d" is false if T is read with support functions; it is true (Lemma 2) with widths. The Steiner half
s₁ ≤ (1+T)/2 holds under both readings (in Lemma 1, for τ ≤ 0 one has a ≤ largest maximizer of f_v, for τ ≥ 0 one has
b ≤ largest maximizer of f_{−v}). The *largest* maximizer is what Lemma 1 needs; Lemma 2 holds for any maximizer.

**8.2 What the proofs use.** Only: concavity of t ↦ h_{K_t}(v) (convexity of K), the mean-support-point formula (F2), the
Minkowski-sum-with-a-segment volume formula, Fubini/Tonelli, a Crofton-type identity on the planar boundary (proved in Step 1),
Chebyshev's integral inequality. No Brunn–Minkowski inequality is needed (Lemma 2a is a substitute that uses the width peak).

**8.3 Where the d ≥ 3 boundary-centroid problem stands (not part of the claims; unaudited).** The A3 family has T = 1 and
b₁ → 1/(2d−2). So "b₁ ≥ T/(2d−2)" (the d-dimensional analogue of Lemma 3) would combine with Lemma 1 to give
**B_d = (2d−3)/(2d−2)** (since (1+T)/2 − T/(2d−2) ≤ (2d−3)/(2d−2)). What I can show:
- *[proved here] Reduction.* Exactly as in Steps 1–2 of §4 (Crofton in ℝ^d: γ_d ∫_{∂K} g = ∫dσ(e)∫_{P_{e^⊥}K}[g(x₊)+g(x₋)]dy;
  the directions e ⊥ u are σ-null; for e₁ ≠ 0 the shear (t,x′) ↦ (t, x′ − t e′/e₁) maps e-chords to u-chords and keeps all
  section widths, hence T), "b₁ ≥ T/(2d−2) for all K" follows from the **chord lemma CHL_d**: *for every convex body L with
  P_uL = [0,1], with u-chords y + [α(y), β(y)]u over P := P_{u^⊥}L, ∫_P (α + β) dy ≥ (T/(d−1)) |P|.* CHL₂ is Step 3 of §4.
- *[proved here] Two cases of CHL_d (d ≥ 3).* With π(t) := H^{d−1}(P_{u^⊥}(L ∩ {x₁ ≥ t})) one has ∫_P(α+β) = 2∫₀¹π − ∫₀¹A
  (as in Step 3). Let S = [p,q] ⊂ L_T realize w_{v*}(T), ℓ := |q−p|, e := (q−p)/ℓ, Q := H^{d−2}(P_{e^⊥}P), W := |P|. From
  P_{u^⊥}(L ∩ {x₁ ≥ t}) ⊇ λP + (1−λ)S (λ = 1 − t/T) and the segment formula, π(t) ≥ λ^{d−1}W + λ^{d−2}(1−λ)ℓQ on [0,T]; from
  (ii) of Lemma 2a, A(t) ≤ ℓQ on [0,T]; and π ≥ A. Integrating: CHL_d holds if **W ≤ ℓQ** (use 2π − A ≥ π) or if
  **W ≥ (d+1)ℓQ** (use 2π − A ≥ 2π − ℓQ). The case W ≤ ℓQ contains the A3 wedges and the prisms (cone over B^{d−2}) × [0,M]
  (for d = 3 the triangular prism {|y| ≤ R(1−t), 0 ≤ z ≤ M} is an *exact* equality case of CHL₃ with T = 1).
- *[open] The window ℓQ < W < (d+1)ℓQ* (sections sheared along e relative to S) is the smallest missing piece; the crude bounds
  above provably do not close it (for W = (1+ε)ℓQ the needed gain is of order ε, the bounds supply only order ε²). Numerically
  (§9) CHL₃ is not violated.

## 9. Numerical evidence (not proof) — `code_blindA/`

- `check2d.py`: 4000 random polygons and directions (several shape distributions): max(s₁−c₁) = 0.289, max(s₁−b₁) = 0.213,
  max(s₁ − (1+T)/2) = −3.8·10⁻⁴, max(T/2 − c₁) = −0.026, max(T/2 − b₁) = −1.1·10⁻⁴ (no violation of Lemmas 1–3; Lemma 3 is
  nearly tight on some random bodies); the horizontal chord lemma checked on 900 (body, direction) pairs (min gap +0.006 after
  quadrature). Trapezoid family: s₁ − c₁ → 0.49995, s₁ − b₁ → 0.49992 (n = 10⁴).
- `check3d.py`: 400 random polytopes in ℝ³ (Steiner point via angular defects, T over 720 directions at exact breakpoints):
  max(s₁ − c₁) = 0.257, max(s₁ − (1+T)/2) = −0.010, max(T/3 − c₁) = −0.130. Wedge families as quoted in §3 and §6.
- `climb.py`: adversarial random-search hill-climbing with multi-scale vertex coordinates: best s₁ − c₁ = 0.480 (d = 2, bound
  1/2), s₁ − b₁ = 0.427 (d = 2, bound 1/2), s₁ − c₁ = 0.495 (d = 3, bound 2/3). No value above the claimed suprema.
- `bdry3d.py`, `chl3d.py` (remark 8.3 only): hill-climbing min of b₁ − T/4 in ℝ³ = +0.091 (no violation; weak search);
  CHL₃ gap mean(α+β) − T/2: random polytopes min +0.37, hill-climbing min +0.16, wedge (R, H, M) = (50, 50², 50³) +0.012
  (near equality, as predicted). The hill-climbs do not reach the degenerate extremal shapes, so this is weak evidence.
