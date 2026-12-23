Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): `flotation-homothety-revolution` (N123)

Input used: the statements-only brief, `targets/ROLES.md`, the sheet N123, the literature. No other file of the target was opened.

## Verdicts

| Claim | Verdict | Remark |
|---|---|---|
| P1 (one δ ∈ (0,\|K\|/2), O(p)×O(q)-invariant K, K_δ = λK ⟹ ellipsoid) | **VALID** | complete proof, §1–§6: all p, q ≥ 1 (so n = 2 included), every δ and λ, no smoothness; self-contained, no theorem on floating bodies is imported |
| P2 (special cases) | **VALID** | §7 |
| P3 (body of buoyancy, one δ ∈ (0,\|K\|)) | **VALID** | complete proof, §8; shorter than P1 |
| P4 (literature, relation to the sheet) | **VALID WITH ONE CORRECTION** | §10. P1: nothing in print contains it. P3: the case δ = \|K\|/2 is the equation ΓK = λK for the centroid body; for n = 2 this is a theorem of Petty (1955), for n ≥ 3 an unrefereed preprint of November 2026 claims it for all K. For δ ≠ \|K\|/2 nothing in print contains P3 |

**Route.** (1) For a quadratic form Q = α|y|²+β|z|² the centroid condition turns K_δ = λK into an exact identity
λ|L_t| b_Q(t) = ∫_Γ W_t b_Q dν on the profile curve Γ. Here b_Q is the tangential derivative of Q, and the kernel W_t does not depend on Q.
(2) After averaging over the signs of the two coordinates, W_t ≥ 0; this is where both symmetries are used. (3) So the quotient f of the functions b_Q of two forms
is an average of its own values: a maximum principle. (4) At the maximum, one definite quadratic form is constant on an arc of Γ. The set of such points is
invariant under the chord map, and an elementary argument shows that it is all of Γ. (5) A definite form is constant on ∂K, so K is an ellipsoid.

---

## 1. Notation and preliminaries

h_K(θ) = max_{x∈K}⟨x,θ⟩; |·| is Lebesgue measure; H^{n−1} is Hausdorff measure. Fix unit vectors e ∈ ℝ^p, e' ∈ ℝ^q. Let K be a convex body invariant under
G = O(p)×O(q). Since −I ∈ G, K = −K and 0 ∈ int K.

**Profile.** K̂ = {(r,s) ∈ ℝ² : (re,se') ∈ K} is a planar convex body, symmetric in both axes, independent of e, e', and
K = {(y,z) : (|y|,|z|) ∈ K̂}. If (r,s) ∈ K̂, |r₁| ≤ |r| and |s₁| ≤ |s|, then (r₁,s₁) ∈ K̂ (symmetry and convexity). Let R > 0 be the radial function of K̂ as a function of
the polar angle φ; it is Lipschitz, even, and R(π−φ) = R(φ). Let
Γ = {R(φ)(cos φ, sin φ) : 0 ≤ φ ≤ π/2} be the part of ∂K̂ in the closed first quadrant, with end points e₁ = (a,0), e₂ = (0,b), a = R(0), b = R(π/2).

**Directions.** Every unit vector is (cos t ω, sin t ω') with t ∈ [0,π/2], ω ∈ S^{p−1}, ω' ∈ S^{q−1}. Put θ_t = (cos t e, sin t e'),
τ_t = (−sin t e, cos t e') ⊥ θ_t, and h(t) = h_K(θ_t) = max_{(r,s)∈K̂}(r cos t + s sin t). The functions h_K and t_δ are G-invariant. Note h(0) = a, h(π/2) = b.

**Normals.** Let (r,s) ∈ Γ, r,s > 0, and let (η,ζ) be an outer normal of K at (rω,sω'). Then
r⟨ω,η⟩+s⟨ω',ζ⟩ = h_K(η,ζ) ≥ r|η|+s|ζ|, so η = |η|ω, ζ = |ζ|ω'. Hence the outer unit normals of K at (rω,sω') are the vectors
(cos ψ ω, sin ψ ω'), ψ ∈ [0,π/2], with (cos ψ, sin ψ) normal to K̂ at (r,s). A boundary point is *regular* if it has exactly one outer unit normal;
H^{n−1}-almost all points of ∂K, and almost all points of Γ, are regular. For a regular x ∈ Γ∖{e₁,e₂} let ψ(x) ∈ [0,π/2] be its normal angle.

**Surface measure.** For a bounded Borel function F on ∂K,

  ∫_{∂K} F dS = ∫_Γ ∫_{S^{p−1}} ∫_{S^{q−1}} F(rω,sω') dω' dω dν(r,s),  dν = r^{p−1}s^{q−1} dℓ,        (1.1)

where dℓ is arclength on Γ and S⁰ = {±1} carries the counting measure. (The tangent directions along Γ, S^{p−1}, S^{q−1} are
mutually orthogonal, and ∂K∩({y = 0}∪{z = 0}) is a null set.) On Γ∖{e₁,e₂}, ν and dφ have the same null sets.
Write ω₁ = ⟨ω,e⟩, ω'₁ = ⟨ω',e'⟩. For p ≥ 2, ω₁ has under dω the density κ_p(1−ξ²)^{(p−3)/2} on (−1,1), κ_p > 0; for p = 1, ω₁ = ±1. The same for ω'₁ and q.

## 2. Good directions

The theorem of Meyer and Reisner (for symmetric K every support hyperplane of K_δ cuts off exactly δ) is not needed; the following elementary lemma suffices.
(It is known, see Schütt–Werner 1990 and Prop. 12(i),(ii) in the survey of Nagy, Schütt and Werner, *Statist. Surv.* 13 (2019). I give the proof.)

**Lemma 1.** Let K be a convex body, 0 ∈ int K, 0 < δ < |K|, and K_δ := ⋂_θ{⟨x,θ⟩ ≤ t_δ(θ)} = λK with λ > 0. Let
Θ = {θ ∈ S^{n−1} : t_δ(θ) = λh_K(θ)}. Then
(i) λ < 1, Θ is closed, and every x ∈ ∂K has an outer unit normal that belongs to Θ (so the normal at a regular point belongs to Θ);
(ii) for θ ∈ Θ the face {x ∈ K : ⟨x,θ⟩ = h_K(θ)} is one point x(θ), and λx(θ) is the centroid of K ∩ {⟨x,θ⟩ = λh_K(θ)}.

*Proof.* V(θ,t) = |K ∩ {⟨x,θ⟩ ≥ t}| is continuous in (θ,t) ∈ (ℝⁿ∖0)×ℝ (dominated convergence; hyperplanes are null sets) and strictly decreasing in t for −h_K(−θ) ≤ t ≤ h_K(θ).
So t_δ is well defined, continuous, and t_δ < h_K. From λh_K = h_{K_δ} ≤ t_δ < h_K we get λ < 1. Θ is closed by continuity.
Let z ∈ ∂(λK) = ∂K_δ and z_k → z with z_k ∉ K_δ. There are unit θ_k with ⟨z_k,θ_k⟩ > t_δ(θ_k); for a limit point θ of (θ_k),
⟨z,θ⟩ ≥ t_δ(θ) ≥ h_{K_δ}(θ) ≥ ⟨z,θ⟩. Hence θ ∈ Θ, and θ is a normal of λK at z, i.e. of K at z/λ. This proves (i).

(ii) Let θ ∈ Θ and let z ∈ λK with ⟨z,θ⟩ = λh_K(θ). Then z ∈ int K because λ < 1. For θ' ≠ 0 put V_z(θ') = |K ∩ {⟨x−z,θ'⟩ ≥ 0}|. With the 1-homogeneous extensions of t_δ and h_K,
⟨z,θ'⟩ ≤ λh_K(θ') ≤ t_δ(θ'), so V_z(θ') ≥ δ, with equality at θ' = θ. So V_z has a minimum at θ. For τ ⊥ θ write x = z+w+ρθ with w ⊥ θ; then for ε > 0

  V_z(θ+ετ) − V_z(θ) = ∫_{θ^⊥}∫ 1_K(z+w+ρθ){1[−ε⟨w,τ⟩ ≤ ρ < 0] − 1[0 ≤ ρ < −ε⟨w,τ⟩]} dρ dw.

Divide by ε and let ε → 0⁺. For almost every w the point z+w is not in ∂K (as z ∈ int K, ∂K∩(z+θ^⊥) is the relative boundary of the section, a null set of the hyperplane), and the inner integral is at most ε|⟨w,τ⟩|. So dominated convergence gives
the derivative ∫_{θ^⊥}1_K(z+w)⟨w,τ⟩dw. It is ≥ 0 for τ and for −τ, so it vanishes for every τ ⊥ θ: z is the centroid of K ∩ {⟨x,θ⟩ = λh_K(θ)}. So z is unique. ∎

**The set T.** Until the end of §6, K is as in P1. Put T = {t ∈ [0,π/2] : θ_t ∈ Θ}, a closed set; by invariance Θ = {(cos t ω, sin t ω') : t ∈ T}.
For t ∈ T, h(t) is attained at a point of K̂ with non-negative coordinates, so by uniqueness x(θ_t) = (r(t)e, s(t)e') with x(t) := (r(t),s(t)) ∈ Γ. We have:

(2.1) t ↦ x(t) is continuous on T (compactness of Γ and uniqueness of the face).
(2.2) If 0 ∈ T then x(0) = e₁; if π/2 ∈ T then x(π/2) = e₂. (If (r,s) is in the face for t = 0, so is (r,−s); so s = 0. The same for π/2.)
(2.3) If x ∈ Γ∖{e₁,e₂} is regular, then ψ(x) ∈ T∩(0,π/2) and x(ψ(x)) = x. (ψ(x) ∈ T by Lemma 1(i), and x lies in the one-point face of θ_{ψ(x)}; ψ(x) = 0 would give x = e₁, and ψ(x) = π/2 would give x = e₂, by (2.2).)

In particular T∩(0,π/2) ≠ ∅. For t ∈ T put c_t = λh(t) and L_t = K∩{⟨x,θ_t⟩ = c_t}; since 0 < c_t < h(t), |L_t| := H^{n−1}(L_t) > 0.

## 3. The identity

For Q(y,z) = α|y|²+β|z|² let B_Q((y,z),(y',z')) = α⟨y,y'⟩+β⟨z,z'⟩. For (r,s) ∈ Γ and an angle ψ let

  b_Q = βs cos ψ − αr sin ψ  (= B_Q((re,se'), τ_ψ)).

Write b_Q(x) for x ∈ Γ∖{e₁,e₂} regular (with ψ = ψ(x)), and b_Q(t) for t ∈ T (with (r,s) = x(t), ψ = t). By (2.3), b_Q(x) = b_Q(t) for t = ψ(x).

**Lemma 2.** Let K be a G-invariant convex body, t ∈ [0,π/2], |c| < h(t). Then

  (I₁) ∫_{K∩{⟨x,θ_t⟩ = c}} B_Q(x,τ_t) dH^{n−1} = ∫_Γ W_{t,c} b_Q dν,  W_{t,c}(r,s) = ∫∫ ω₁ω'₁ 1[r cos t ω₁ + s sin t ω'₁ > c] dω dω';
  (I₂) ∫_{K∩{⟨x,θ_t⟩ ≥ c}} B_Q(x,τ_t) dx = ∫_Γ W̃_{t,c} b_Q dν,  W̃_{t,c}(r,s) = ∫∫ ω₁ω'₁ (r cos t ω₁ + s sin t ω'₁ − c)₊ dω dω'.

*Proof.* Write θ = θ_t, τ = τ_t. The vector field Y = (∂_τQ)θ − (∂_θQ)τ has div Y = ∂_θ∂_τQ − ∂_τ∂_θQ = 0 and ⟨Y,θ⟩ = ∂_τQ = 2B_Q(x,τ). Apply the divergence theorem on the
convex body C = K∩{⟨x,θ⟩ ≥ c} (a Lipschitz domain) to Y, and to (⟨x,θ⟩−c)Y, whose divergence is ⟨θ,Y⟩ = ∂_τQ. The flat part of ∂C has outer normal −θ, and the second field vanishes on it. With
S = ∂K∩{⟨x,θ⟩ > c} and N the outer normal of K,

  ∫_{K∩{⟨x,θ⟩=c}} ∂_τQ dH^{n−1} = ∫_S ⟨Y,N⟩dS,  ∫_C ∂_τQ dx = ∫_S (⟨x,θ⟩−c)⟨Y,N⟩dS.

At a regular point x = (rω,sω'), N = (cos ψ ω, sin ψ ω'), and with ξ = ω₁, η = ω'₁,

  ½⟨Y,N⟩ = B_Q(x,τ)⟨θ,N⟩ − B_Q(x,θ)⟨τ,N⟩
   = (−αrξ sin t + βsη cos t)(ξ cos t cos ψ + η sin t sin ψ) − (αrξ cos t + βsη sin t)(−ξ sin t cos ψ + η cos t sin ψ).

The coefficients of ξ² and of η² vanish, and the coefficient of ξη is −αr sin ψ(sin²t+cos²t) + βs cos ψ(cos²t+sin²t) = b_Q. So ½⟨Y,N⟩ = ω₁ω'₁ b_Q(x).
Insert this, ⟨x,θ⟩ = r cos t ω₁ + s sin t ω'₁ and (1.1). ∎

For t ∈ T take c = c_t. The left side of (I₁) is |L_t|·B_Q(centroid of L_t, τ_t) = |L_t|B_Q(λx(θ_t),τ_t) = λ|L_t|b_Q(t) by Lemma 1(ii). With W_t := W_{t,c_t}:

  λ|L_t| b_Q(t) = ∫_Γ W_t(x) b_Q(x) dν(x)  for t ∈ T and all α, β ∈ ℝ.        (3.1)

(In the plane, with u, v the end points of the chord: Q(v)−Q(u) = 2B_Q((u+v)/2, v−u) and (u+v)/2 = λx(θ_t) is on the tangent chord; (3.1) is this formula with Q(v)−Q(u) written as the integral of dQ along ∂K.)

## 4. The kernel is non-negative

**Lemma 3.** Let c > 0, t ∈ [0,π/2], (r,s) ∈ Γ, A = r cos t, B = s sin t. Then

  W_{t,c}(r,s) = ∫_{ω₁>0}∫_{ω'₁>0} ω₁ω'₁ χ(Aω₁,Bω'₁) dω' dω,  χ(u,v) = 1[u+v > c and |u−v| ≤ c].        (4.1)

In particular W_{t,c} ≥ 0. Moreover, for r,s > 0 and t ∈ (0,π/2), W_{t,c}(r,s) > 0 in the following cases:
(a) p,q ≥ 2 and A+B > c; (b) p = 1, q ≥ 2, A+B > c and A−B < c; (c) p ≥ 2, q = 1, A+B > c and B−A < c; (d) p = q = 1, A+B > c and |A−B| < c.

*Proof.* Collect the four sign choices of (ω₁,ω'₁). With u = A|ω₁|, v = B|ω'₁| ≥ 0 we get |ω₁ω'₁| times
1[u+v > c] − 1[v−u > c] − 1[u−v > c] + 1[−u−v > c]. The last term is 0. The second and the third are not both 1, and if one of them is 1 then so is the first. So the sum is χ(u,v).

(a) Take ω₁ = ω'₁ = κ ∈ (0,1) slightly larger than c/(A+B). Then κ(A+B) > c, and κ|A−B| < c because |A−B| < A+B. These conditions are open and (ω₁,ω'₁) has a positive density on (0,1)².
(b) ω₁ = 1. We have |A−c| < B by assumption and |A−c| < A+c since A, c > 0. For ω'₁ ∈ (0,1) with |A−c| < Bω'₁ < A+c (a non-empty open set) we get A+Bω'₁ > c, A−Bω'₁ < c and Bω'₁−A < c.
(c) is (b) with the roles interchanged, and (d) is clear. ∎

## 5. The maximum principle

For t ∈ T∩(0,π/2) put g(t) = s(t)cos t + r(t)sin t, which is > 0 (r(t),s(t) ≥ 0, not both 0), and

  f(t) = s(t)cos t / g(t) ∈ [0,1].

g and f are continuous on T∩(0,π/2). g is b_Q for (α,β) = (−1,1), and fg is b_Q for (α,β) = (0,1). So by (3.1) and (2.3), for t ∈ T∩(0,π/2),

  f(t) = ∫_Γ f(ψ(x)) dμ_t(x),  dμ_t = W_t(x) g(ψ(x)) dν(x) / (λ|L_t| g(t)),  μ_t a probability measure on Γ.        (5.1)

**Lemma 4.** M := sup_{T∩(0,π/2)} f is attained.

*Proof.* (a) *Claim: if 0 ∈ T, there are a compact Γ₀ ⊂ Γ∖{e₁,e₂}, ε > 0 and t₁ > 0 with μ_t(Γ₀) ≥ ε for all t ∈ T∩(0,t₁).* Note c_t → λa as t → 0. Fix λa < r₁ < r₂ < a and Γ₀ = {(r,s) ∈ Γ : λa/2 ≤ r ≤ r₂}.

*p = 1:* by (4.1), W_t(r,s) ≠ 0 forces |r cos t − c_t| ≤ s sin t ≤ b sin t. So for small t, W_t = 0 outside Γ₀ and μ_t(Γ₀) = 1.

*p ≥ 2:* let (r,s) ∈ Γ, r ≥ r₁, A = r cos t, v = s sin t ω'₁ ≤ b sin t. For small t the condition χ = 1 means (c_t−v)/A < ω₁ ≤ (c_t+v)/A, an interval of length 2v/A, which lies in a fixed compact subinterval of (0,1), since
(c_t−b sin t)/a → λ > 0 and (c_t+b sin t)/(r₁cos t) → λa/r₁ < 1. The density of ω₁ is bounded above and below by positive constants there. So C^{−1}s sin t ≤ W_t(r,s) ≤ C s sin t for r ≥ r₁, with C independent of t and (r,s). For r < λa/2 and small t, W_t(r,s) = 0, since r+b sin t < c_t. Hence for small t

  ∫_{Γ∖Γ₀} W_t g(ψ)dν ≤ C b sin t ∫_Γ g(ψ)dν,  ∫_{Γ₀} W_t g(ψ)dν ≥ C^{−1} sin t ∫_{Γ∩{r₁≤r≤r₂}} s g(ψ)dν,

and the last integral is positive. This proves the claim. Interchanging y and z (t ↔ π/2−t; this preserves W_t, g, ν and μ_t) gives the same statement near π/2 if π/2 ∈ T.

(b) Suppose M is not attained. Let t_j ∈ T∩(0,π/2), f(t_j) → M, t_j → t_* ∈ T. If t_* ∈ (0,π/2), then f(t_*) = M by continuity, a contradiction. So t_* ∈ {0,π/2}; let Γ₀, ε be as in (a). The closure Ψ of {ψ(x) : x ∈ Γ₀ regular} is a compact subset of
T∩(0,π/2): if x_k ∈ Γ₀ and ψ(x_k) → 0, then 0 ∈ T, and a limit point of (x_k) lies in Γ₀ and in the face of θ₀, which is {e₁} by (2.2), a contradiction; similarly at π/2. So m := min_Ψ(M−f) > 0, and by (5.1) M−f(t_j) = ∫(M−f(ψ))dμ_{t_j} ≥ εm for large j, a contradiction. ∎

**Lemma 5.** 0 < M < 1.

*Proof.* For a regular x ∈ Γ∖{e₁,e₂} we have r,s > 0 and ψ(x) ∈ (0,π/2), so 0 < f(ψ(x)) < 1. So M > 0. If f(t₀) = M = 1, then by (5.1) f(ψ(x)) = 1 for μ_{t₀}-almost every x, a contradiction. ∎

**Normalisation.** Let D = diag(√M I_p, √(1−M) I_q). K' = DK is G-invariant and K'_{δ'} = D K_δ = λK', δ' = δ det D. The half-space {⟨x,θ⟩ ≥ c} is mapped to {⟨x',D^{−1}θ⟩ ≥ c}; so Θ(K') consists of the vectors D^{−1}θ/|D^{−1}θ|, θ ∈ Θ(K), and the face point x(θ) is mapped to Dx(θ).
If θ_t goes to θ_{t'}, then (cos t', sin t') is proportional to (cos t/√M, sin t/√(1−M)), and
f'(t') = (1−M)f(t)/((1−M)f(t)+M(1−f(t))): an increasing function of f(t) which is ½ at f(t) = M. So **we may assume M = ½.** Then for b(t) := s(t)cos t − r(t)sin t (this is b_Q for Q = |x|²):

  b(t) ≤ 0 for all t ∈ T, and b(t₀) = 0 for some t₀ ∈ T∩(0,π/2).        (5.2)

## 6. The contact set is everything

Let F = {t ∈ T : b(t) = 0}. For t ∈ T: t ∈ F iff x(t) = R(t)(cos t, sin t), i.e. t is a normal angle in Θ at the point of Γ with polar angle t. F is closed, and F∩(0,π/2) ≠ ∅. For t ∈ F: h(t) = R(t), c_t = λR(t) < R(t).

**Chords.** Let t ∈ F. The set of φ ∈ (t−π,t+π] for which the point of ∂K̂ with polar angle φ satisfies r cos t + s sin t > c_t is an open interval (φ_u,φ_v) ∋ t, where φ_u ∈ (t−π/2,t), φ_v ∈ (t,t+π/2) are the polar angles of the end points u, v of the chord of K̂ on the line
r cos t + s sin t = c_t; φ_v−φ_u < π since the chord does not contain 0. The functions φ_u(t), φ_v(t) are continuous on F (c_t = λh(t) is continuous, and the line meets int K̂).

Let t ∈ F∩(0,π/2), and let (r,s) ∈ Γ have polar angle φ ∈ (0,π/2); A = r cos t, B = s sin t. A+B is the value of the linear function at (r,s), A−B its value at (r,−s) (polar angle −φ), and B−A its value at (−r,s) (polar angle π−φ). Hence:
A+B > c_t iff φ_u < φ < φ_v; A−B < c_t iff −φ < φ_u; B−A < c_t iff π−φ > φ_v (in the last two up to equality, i.e. up to one value of φ). By Lemma 3, W_t > 0 at all points of Γ with polar angle in the open interval (j₋,j₊), where

  j₋ = max(φ_u,0) if p ≥ 2,  j₋ = |φ_u| if p = 1;  j₊ = min(φ_v,π/2) if q ≥ 2,  j₊ = min(φ_v,π−φ_v) if q = 1.        (6.1)

This interval is non-empty. It is enough to check |φ_u| < min(φ_v,π−φ_v). If φ_u < 0, then |φ_u| < π/2 and cos(|φ_u|−t) > cos(|φ_u|+t), so the point with polar angle |φ_u| is strictly above the line and |φ_u| < φ_v. If φ_v > π/2, then π−φ_v ∈ (0,π/2), and
cos(π−φ_v−t) = −cos(φ_v+t) > cos(φ_v−t) because cos(φ_v−t)+cos(φ_v+t) = 2cos φ_v cos t < 0; so the point with polar angle π−φ_v is strictly above the line and φ_u < π−φ_v. If φ_u < 0 and φ_v > π/2, then |φ_u| < π−φ_v because φ_v−φ_u < π. The remaining cases are trivial.

**Lemma 6.** For t ∈ F∩(0,π/2), J(t) := [j₋(t),j₊(t)] ⊂ F, and R is constant on J(t).

*Proof.* By (3.1) for Q = |x|², ∫_Γ W_t b(ψ(x)) dν = λ|L_t|b(t) = 0, with W_t ≥ 0 and b ≤ 0. So b(ψ(x)) = 0 for almost all x ∈ Γ with polar angle in (j₋,j₊). At a point of differentiability φ of R the boundary point is regular, R'(φ)/R(φ) = tan(φ−ψ) (the tangent vector is orthogonal to (cos ψ,sin ψ)) and b = R sin(φ−ψ).
So R' = 0 a.e. on (j₋,j₊), and the Lipschitz function R is constant there. The arc is circular, so its points are regular with ψ = φ; so φ ∈ F for φ ∈ (j₋,j₊) by (2.3). F is closed and R is continuous. ∎

(6.2) If I ⊂ F is an interval, then R is constant on I: for φ ∈ I the angle φ is a normal angle at the point with polar angle φ, so R'(φ) = 0 wherever R is differentiable.

**Case p, q ≥ 2.** For t ∈ F∩(0,π/2), φ_u < t < φ_v gives t ∈ (j₋(t),j₊(t)) ⊂ F. So F∩(0,π/2) is non-empty, open and closed in (0,π/2), and F ⊃ (0,π/2).

**Case p = 1, q ≥ 2.** J(t) = [|φ_u(t)|, min(φ_v(t),π/2)].

*Step 1: π/2 is a limit of points of F∩(0,π/2).* Otherwise t* = max(F∩(0,π/2)) exists. J(t*) ⊂ F is a non-degenerate interval whose right end is > t*, so F contains points of (t*,π/2), a contradiction.

*Step 2.* So π/2 ∈ F, and for t = π/2 the chord is horizontal, at the height λb < b; so φ_u(π/2) = γ ∈ (0,π/2) and φ_v(π/2) = π−γ. For t_j ∈ F∩(0,π/2), t_j → π/2, continuity gives J(t_j) = [φ_u(t_j),π/2] for large j, and φ_u(t_j) → γ. So [γ,π/2] ⊂ F.

*Step 3.* Let [p₁,π/2] be the component of F that contains [γ,π/2], and suppose p₁ > 0. If φ_u(t) ≤ 0 for some t ∈ [p₁,π/2), then by continuity (φ_u(π/2) = γ > 0) φ_u(t') = 0 for some t' ∈ [p₁,π/2), and J(t') = [0,min(φ_v(t'),π/2)] ∋ t', so [0,π/2] ⊂ F, a contradiction. Otherwise 0 < φ_u(p₁) < p₁ < φ_v(p₁), and
J(p₁)∪[p₁,π/2] ⊂ F is a strictly larger interval, a contradiction. So p₁ = 0 and F = [0,π/2].

**Case p ≥ 2, q = 1.** Reflect, φ ↦ π/2−φ, t ↦ π/2−t. This interchanges the two cases in (6.1), and the previous case used only Lemma 6, the closedness of F, and the continuity and the ranges of φ_u, φ_v.

**Case p = q = 1.** For t ∈ F∩(0,π/2), J(t) = [|φ_u|, min(φ_v,π−φ_v)] and R is constant on J(t). R is even and R(π−φ) = R(φ), so R(φ_u) = R(φ_v) =: R₁. Both end points of the chord satisfy R₁cos(φ−t) = c_t > 0, so

  φ_u = t−α, φ_v = t+α with α = α(t) ∈ (0,π/2),  J(t) = [|t−α|, min(t+α,π−t−α)].        (6.3)

The component of F that contains J(t₀) has positive length, and for every ε > 0 only finitely many components of F are longer than ε; so there is a component J = [p₁,p₂], p₁ < p₂, of maximal length. For t ∈ J∩(0,π/2) the number |φ_u(t)| ∈ F depends continuously on t, so it stays in one component of F, on which R is constant by (6.2). R(t) is constant on J too. So cos α(t) = λR(t)/R(φ_u(t)) is constant: α does not depend on t ∈ J.
The intervals J(t) depend continuously on t ∈ J∩(0,π/2), a connected set; so the closure of their union is an interval J' ⊂ F. Since min(t+α,π−t−α) = π/2−|t−(π/2−α)|,

  J' = [min_J|t−α|, π/2 − min_J|t−(π/2−α)|],  |J'| = π/2 − E,  E := dist(α,J)+dist(π/2−α,J).

*Claim: |J'| > |J| unless J = [0,π/2].* We need E < π/2−p₂+p₁. Recall 0 < α < π/2 and 0 ≤ p₁ < p₂ ≤ π/2.

- E = 0: true unless p₁ = 0 and p₂ = π/2.
- Exactly one distance is positive: E is one of p₁−α < p₁, α−p₂ < π/2−p₂, p₁−(π/2−α) < p₁, (π/2−α)−p₂ < π/2−p₂, and both p₁ and π/2−p₂ are ≤ π/2−p₂+p₁.
- Both are positive: (p₁−α)+(p₁−π/2+α) = 2p₁−π/2 < π/2−p₂+p₁ since p₁+p₂ < π; (p₁−α)+(π/2−α−p₂) = π/2−p₂+p₁−2α; (α−p₂)+(p₁−π/2+α) = 2α−π/2−p₂+p₁ < π/2−p₂+p₁ since 2α < π; (α−p₂)+(π/2−α−p₂) = π/2−2p₂ < π/2−p₂+p₁ since p₁+p₂ > 0.

Since J has maximal length among the components of F and J' ⊂ F is an interval, J = [0,π/2] = F.

**End of the proof of P1.** In all cases F ⊃ (0,π/2), so R is constant on [0,π/2] by (6.2) and continuity. So K̂ is a disc and K is a ball, after the linear map D; the original K is an ellipsoid {|y|²/a²+|z|²/b² ≤ 1}. ∎

## 7. P2

(a) Let K ⊂ ℝ², K = −K, and let σ be the reflection in an axis of symmetry ℓ. σ fixes the centroid 0 of K, so 0 ∈ ℓ. After a rotation ℓ is the first axis; σ and −I generate O(1)×O(1). So P1 with p = q = 1 applies.
If SK = K with S linear, S² = I, S ≠ ±I, then S is diagonalisable with eigenvalues 1 and −1. Let A be a linear map that takes the eigenvectors to the coordinate vectors. AK is invariant under diag(1,−1) and −I, and (AK)_{δ|det A|} = A K_δ = λAK. So AK is an ellipse, and so is K.

(b) Let K = −K ⊂ ℝⁿ, n ≥ 2, be a body of revolution with axis ℓ. The centroid 0 lies on ℓ. Each section orthogonal to ℓ is a ball centred on ℓ (n = 2: a segment with midpoint on ℓ), so K is invariant under O(n−1) acting on ℓ^⊥. Together with −I this gives invariance under
O(n−1)×O(1). So P1 with p = n−1, q = 1 applies. ∎

## 8. P3 (body of buoyancy)

Let K be G-invariant, 0 < δ < |K|, C_θ = K∩{⟨x,θ⟩ ≥ t_δ(θ)}, and let B_δ(K) = λK, λ > 0.

**Lemma 7.** For every θ the face of B_δ(K) in the direction θ is one point, the centroid of C_θ. Moreover B_{δ|det A|}(AK) = A B_δ(K) for A ∈ GL(n).

*Proof.* Let Z = {δ^{−1}∫_K ρ(x)x dx : 0 ≤ ρ ≤ 1, ∫_Kρ = δ}, a compact convex set (weak* compactness). For such ρ,
∫_K(1_{C_θ}−ρ)⟨x,θ⟩dx = ∫_K(1_{C_θ}−ρ)(⟨x,θ⟩−t_δ(θ))dx ≥ 0, because the integrand is ≥ 0, with equality iff ρ = 1_{C_θ} a.e. (the hyperplane is a null set). So h_Z(θ) = δ^{−1}∫_{C_θ}⟨x,θ⟩dx, i.e. Z = B_δ(K), and the face in the direction θ is {centroid of C_θ}. The last statement is clear for Z. ∎

So for **every** t ∈ [0,π/2] the face of K in the direction θ_t is one point x(t) = (r(t),s(t)) ∈ Γ, and λx(t) is the centroid of C_{θ_t}. (2.1)–(2.3) hold with T = [0,π/2], with the same proofs. Put c_t = t_δ(θ_t); it is continuous in t and |c_t| < h(t). By (I₂), with W̃_t = W̃_{t,c_t},

  λδ b_Q(t) = ∫_Γ W̃_t b_Q dν  for all t ∈ [0,π/2] and α, β ∈ ℝ.        (8.1)

**Lemma 8.** For every real c and t ∈ [0,π/2], with A = r cos t, B = s sin t,
W̃_{t,c}(r,s) = ∫_{ω₁>0}∫_{ω'₁>0} ω₁ω'₁ G_c(Aω₁,Bω'₁) dω'dω,  G_c(u,v) = (u+v−max(|c|,|u−v|))₊ for u,v ≥ 0.
So 0 ≤ G_c(u,v) ≤ 2min(u,v), and W̃_{t,c}(r,s) > 0 if A, B > 0 and A+B > |c|.

*Proof.* Collecting signs, the integrand is |ω₁ω'₁| times G_c(u,v) := (u+v−c)₊ − (v−u−c)₊ − (u−v−c)₊ + (−u−v−c)₊. Let c ≥ 0 and u ≥ v. Then the second and the fourth term are 0, and (u+v−c)₊−(u−v−c)₊ equals u+v−max(c,u−v) if c ≤ u+v and 0 otherwise. The case v ≥ u is the same. For c < 0 use x₊ = x+(−x)₊: the linear terms add up to
(u+v−c)−(v−u−c)−(u−v−c)+(−u−v−c) = 0, and the remaining terms are G_{−c}(u,v). If A, B > 0 and A+B > |c|, then for (ω₁,ω'₁) near (1,1) we have u+v > |c| and u+v > |u−v|, so G_c > 0. ∎

Define g, f on (0,π/2) as in §5. By (8.1), f(t) = ∫_Γ f(ψ)dμ̃_t with the probability measure dμ̃_t = W̃_t g(ψ)dν/(λδg(t)).

*M = sup f is attained.* As in Lemma 4 it is enough to find a compact Γ₀ ⊂ Γ∖{e₁,e₂} and ε > 0 with μ̃_t(Γ₀) ≥ ε for small t > 0 (the end π/2 follows by interchanging y and z). By Lemma 8, W̃_t(r,s) ≤ C s sin t on all of Γ. Choose |c₀| < r₁ < r₂ < a = h(0), Γ₀ = {(r,s) ∈ Γ : r₁ ≤ r ≤ r₂}, and ξ₀ < 1 with ξ₀r₁ > |c₀|. For ω₁ ∈ [ξ₀,1], (r,s) ∈ Γ₀ and small t,
Aω₁ − Bω'₁ ≥ ξ₀r₁cos t − b sin t > |c_t|, so G_{c_t}(Aω₁,Bω'₁) = 2Bω'₁, and W̃_t(r,s) ≥ C^{−1}s sin t on Γ₀. So μ̃_t(Γ₀) ≥ C^{−2}∫_{Γ₀}s g(ψ)dν/∫_Γ s g(ψ)dν > 0. Part (b) of Lemma 4 applies without change.

*0 < M < 1* as in Lemma 5, and we may assume M = ½ as in §5. Let F = {t ∈ [0,π/2] : b(t) = 0}; it is closed and meets (0,π/2). For t ∈ F∩(0,π/2), (8.1) with Q = |x|² gives b(ψ(x)) = 0 a.e. on {W̃_t > 0} ⊃ {(r,s) ∈ Γ : r,s > 0, r cos t+s sin t > |c_t|}. This set is relatively open in Γ and contains x(t) = R(t)(cos t,sin t), since h(t) > |c_t|. As in the proof of Lemma 6, F contains a neighbourhood of t.
So F∩(0,π/2) is non-empty, open and closed in (0,π/2); F ⊃ (0,π/2), R is constant, and K is an ellipsoid. ∎

No case distinction in p, q is needed, and δ < |K|/2, δ = |K|/2, δ > |K|/2 are all covered. (For K = −K, B_{|K|−δ}(K) = (δ/(|K|−δ))B_δ(K), in agreement with G_c = G_{−c}.)

## 9. Tests

* **Not vacuous, not trivial.** Ellipsoids satisfy the hypotheses for every δ, and f is constant on them. For p = q = 1 the class contains all planar bodies with two axes of symmetry, e.g. the unit balls of ℓ_p² for all p.
* **The limit λ → 0 (δ → |K|/2) in P1 for n = 2.** The argument must break down there: the limiting condition h_K(θ)|K∩θ^⊥| = const (Radon curves) has non-elliptic solutions with two axes of symmetry, e.g. the regular hexagon. It does: for λ = 0 we have α = π/2 in (6.3), J(t) = {π/2−t} is one point, and |J'| > |J| fails (2α < π was used). For every λ > 0 the argument works; no uniformity in λ is claimed.
* **−I cannot be dropped.** The counterexamples in Theorem 1.2 of the source of N123 have the symmetries of a regular l-gon, l = 4k+1 ≥ 5 (their §4). They have axes of symmetry but are not origin-symmetric. So one axis of symmetry alone is not enough in P2(a). In the proof, both reflections are used in Lemma 3.
* **Corners and segments** are covered because only directions in Θ and regular points are used. (Lemma 1 excludes segments in ∂K: a point in the relative interior of a segment has a normal in Θ whose face contains the segment.)
* **Numerics** (evidence only). `code_blind_A/check_identities.py`: (I₁), (I₂) and the signs of the kernels for r^{m₁}+s^{m₂} ≤ 1, (p,q) = (1,1), (2,1), (3,1), (2,2), several (t,c), including c < 0 in (I₂); agreement up to the quadrature error (relative difference at most 2·10^{−3}). `code_blind_A/check_interval_claim.py`: the claim |J'| > |J| in 2·10⁵ random cases. `code_blind_A/search_solutions_plane.py` (p = q = 1, 9 Fourier modes of the support function, λ = 0.08, 0.2, 0.4, 0.6): least squares for K_δ = λK, started for each λ from 393 smoothed random polygons with two axes of symmetry and from the square, rhombus, hexagon and octagon. All starts end at the disc (coefficients at most about 10^{−5}), except one at λ = 0.08. That one stops, with residual 3·10^{−3}, at the artificial lower bound for the curvature radius; it is not a solution, and all 18 small perturbations of it that I tried end at the disc.

## 10. P4: literature and relation to the sheet

Statements read in the source, except: (q) = quoted from another paper, (a) = abstract or summary only.

| Source | What it proves | Contains P1 or P3? |
|---|---|---|
| Schütt–Werner, Geom. Dedicata 49 (1994) (q) | K_{δ_k} homothetic to K (same centre) for a sequence δ_k → 0 ⟹ ellipsoid | no |
| Stancu 2006, 2009 (q) | smooth K, δ < δ(K) | no |
| Werner–Ye, arXiv:0911.0642v1, Thm 2 | all K, some δ < δ(K) | no; δ(K) depends on K |
| same, Thm 1 | (B_p^n)_δ = cB_p^n (0 < δ < half the volume) iff p = 2 | only this family; its planar case is a special case of P1 |
| Alfonseca–Nazarov–Ryabogin–Stancu–Yaskin 2026, Thms 1.1, 1.2 | planar, K = −K near ellipses, D in a compact subset of (0,½); non-symmetric counterexamples | no; local |
| Zawalski, arXiv:2507.11850v1 | K_δ homothetic to B_δ(K) (planar, C²), Theorems 1–3; poses K_δ ~ K and B_δ(K) ~ K as Questions 1 and 2, with remarks on the limit δ = \|K\|/2 | no |
| Fish–Ryabogin–Sun–Yaskin, arXiv:2610.10229v1, §5 (two theorems) | K_δ = λ(δ)K for all δ in an interval (n ≥ 3: K = −K, C^∞, interval ending at \|K\|/2; n = 2: any interval) | no; intervals of δ |
| Shaw, lecture of 30 April 2026, DOI 10.14288/1.0452427 (a) | planar, B_δ(K) homothetic to K, K near the disc (depending on δ), no symmetry assumed | no; local. It should be cited for P3 |
| Petty, Riv. Mat. Univ. Parma 6 (1955), Thm 5.6 (q, from Reuter, arXiv:2312.10574) | n = 2: ΓK = cK (centroid body) ⟹ ellipse | **yes: P3 for n = 2, δ = \|K\|/2** |
| Reuter, arXiv:2312.10574, Thm 1 | n ≥ 3: ΓK = cK, K near the ball | P3 for δ = \|K\|/2 locally |
| Unrefereed preprint, 3 November 2026, DOI 10.5281/zenodo.23913895, Thm 1.1 | claims: ΓK = cK ⟹ ellipsoid, all n. A second preprint of the same month (record 23903158) claims it for 3 ≤ n ≤ 25 and for large n. I did not check the proofs | **would contain P3 for δ = \|K\|/2** |
| Rodriguez Marcondes–Stancu 2026, Prop. 2.1, Thms 3.3, 3.5 | homotheties between K, K_δ and related bodies for small δ | no |
| Alfonseca–Ryabogin–Stancu–Yaskin 2025 (bodies of revolution), Thm 1.4 | n = 4, K_δ and the body of centres are concentric balls ⟹ ball | no; another equation |
| Ulam's problem 19: Ryabogin 2022 (a); Florentin–Schütt–Werner–Zhang, arXiv:2010.09006; Huang–Slomka–Werner, arXiv:1803.08224; planar papers of 2026 (arXiv:2604.10330, 2607.08338, 2611.18381, 2611.11309) (a) | B_δ(K) is a *ball*, or K floats in equilibrium in every direction | no; the condition is B_δ(K) = ball, not B_δ(K) = λK |
| Meyer–Reisner, Geom. Dedicata 37 (1991), Thm 3; Bárány–Larman 1988 (q) | existence and strict convexity of the floating body of symmetric K; the convex floating body | no homothety result |
| Dann–Herscovici–Myroshnychenko, arXiv:2605.09776 (a); Prochno, arXiv:2612.25009 (a) | polytopes determined by flotation data; "melting bodies" | no |
| Outer billiards (for p = q = 1, K_δ = λK says that ∂K is an invariant curve of the outer billiard about λK): Bialy 2024 (a) and the survey arXiv:2510.03790, Thm 2 | rigidity if the exterior is *foliated* by invariant curves | no; one invariant curve is not treated |

The correction: for K = −K, h_{B_{|K|/2}(K)}(θ) = |K|^{−1}∫_K|⟨x,θ⟩|dx = h_{ΓK}(θ). So P3 with δ = |K|/2 is the fixed-point equation ΓK = λK of the centroid body operator, and the sentence "P3 is not in print" must be restricted to δ ≠ |K|/2 (or P3 must be stated with these references). The proof in §8 also covers δ = |K|/2 and does not depend on them.

Searches made on 21 December 2026: arXiv ("homothety conjecture", "body of flotation", "body of buoyancy", "floating body/bodies" in math.MG, "outer billiards", "Busemann–Petty", ellipsoid characterisations), works citing Schütt–Werner 1994, Stancu 2006, Werner–Ye 2011 and Zawalski 2025, and web searches with "bodies of revolution", "axis of symmetry", "unconditional", O(p)×O(q). Nothing contains P1, or P3 for δ ≠ |K|/2. I found no paper on flotation by an author named Angst (arXiv author search and web), so I cannot comment on that item of the brief. The 1994, 2006, 2009 and 1955 papers were not read in the original.

**The Question on the sheet N123** (K = −K ⊂ ℝ², K^D = λK for one D ∈ (0,½), no closeness to the disc: is K an ellipse?) is answered **affirmatively for all K that have, in addition, an axis of symmetry, or that are invariant under a linear involution S ≠ ±I**, for every single D and without smoothness. It stays open for origin-symmetric K without such an extra symmetry. For "the analogous questions in ℝⁿ, n ≥ 3", also listed as open on the sheet, the answer is affirmative for origin-symmetric bodies of revolution and for all linear images of O(p)×O(q)-invariant bodies. Consequence for the last open item of the sheet: a sequence of symmetric solutions with D → ½ whose normalised limits are non-elliptic Radon bodies (e.g. the hexagon) cannot consist of bodies with such an extra symmetry.

## 11. Corrections and remarks

1. P1, P2, P3 are correct as stated. The only correction is the one to P4 in §10 (P3 at δ = |K|/2; lecture of Shaw for the local planar case).
2. P1 needs only that the centroid condition holds for the normals at regular points; it does not need the Meyer–Reisner theorem.
3. *Suggestion only; not requested, not checked in detail, not to be quoted as proved.* Dividing (I₁) by c and letting c → 0 suggests the same maximum principle for the fifth Busemann–Petty problem, h_K(θ)|K∩θ^⊥| = const, in the class of G-invariant bodies with n = p+q ≥ 3 (bodies of revolution included): the limiting kernel is 2∫∫_{ω₁,ω'₁>0} ω₁ω'₁ δ₀(Aω₁−Bω'₁)dωdω' ≥ 0 (δ₀ the Dirac mass). For n = 2 it degenerates to a point mass, in agreement with the Radon curves. This may deserve a separate check.
