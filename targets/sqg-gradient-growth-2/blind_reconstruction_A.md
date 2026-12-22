Curated by Paata Ivanisvili

# Blind reconstruction (level 1, reader A): growth of the gradient for the critical SQG equation (N165)

Input: only `blind_statements_A.md` of this folder and published papers (listed in §7). Started 21 December 2026, 21:58 PT.

## 0. Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem A on 𝕋² and on ℝ²: G(M) ≤ C e^{CM} | **VALID** (complete proof given) | §2 |
| Theorem B on 𝕋² | **VALID**; the proof gives much more: G_𝕋(M) ≥ c (M/log M)^{1/4} | §3 |
| Theorem B on ℝ² | **VALID**; again G_ℝ(M) ≥ c (M/log M)^{1/4} | §4 |
| "In particular G → ∞" | **VALID** | §3, §4 |

Nothing is conditional. Black boxes used: global existence, uniqueness and smoothness for the data (T) and (R); the maximum principle ‖θ(t)‖_∞ ≤ ‖θ₀‖_∞; boundedness of Riesz transforms on L⁴(𝕋²); Morrey's inequality; energy estimates in H^N. The inviscid black box 3 is not needed.

**Theorem B⁺ (what is proved below).** There are absolute constants c > 0 and M₀ such that for all M ≥ M₀

  G_𝕋(M) ≥ c (M/log M)^{1/4} and G_ℝ(M) ≥ c (M/log M)^{1/4}.

This contains Theorem B with every exponent a > 0 (with c, M₀ depending on a).

**Idea of the lower bound.** Take the shear flow cos x₂ (orbitally stable in L² for all times by the two quadratic invariants, inside a symmetry class where the first Fourier shell is one-dimensional) and cut the line of maxima {x₂ = 0} by thin vertical slits, where the value is lowered by 10w². In time T ~ 1/w the shear moves the particles at height ~ w to the right and those at height ~ −w to the left by several periods. Hence at time T every typical vertical segment {b}×[−1.1w, 1.1w] must meet the image of a slit line, where the solution is ≤ 1 − 9w². But L²-stability forces the solution to be ≥ 1 − 2w² on this segment outside a set of length O(w³). So the gradient is ≥ c w²/w³ = c/w, while it was O(1) at time 0.

Notation: C, C₁, … are absolute constants (C may change from line to line); "w small" means 0 < w ≤ w₀ with an absolute w₀. |E| is the Lebesgue measure of E.

---

## 1. Conventions

**1.1 The κ-form.** For κ > 0 consider

  (1.1) Θ_t + u·∇Θ + κΛΘ = 0, u = ∇^⊥Λ^{-1}Θ, Θ(·,0) = Θ₀.

If Θ solves (1.1), then θ(x,t) = κ^{-1}Θ(x, t/κ) solves the critical equation with datum κ^{-1}Θ₀, and conversely. The ratio sup_t‖∇·‖_∞/‖∇·₀‖_∞ is the same for Θ and θ.

**1.2 Singular integrals.** Let f be smooth and either 2πℤ²-periodic or in ∩_s H^s(ℝ²). Then

  Λf(x) = (1/2π) PV∫_{ℝ²} (f(x) − f(x+z)) |z|^{-3} dz = (1/4π) ∫_{ℝ²} (2f(x) − f(x+z) − f(x−z)) |z|^{-3} dz,

  u(x) = ∇^⊥Λ^{-1}f(x) = lim_{R→∞} PV∫_{|z|<R} K(z) f(x+z) dz, K(z) = z^⊥/(2π|z|³), z^⊥ = (−z₂, z₁).

(Λ^{-1} is convolution with 1/(2π|x|); K has mean zero on circles, so constants give u = 0.) From the second formula for Λ, for 0 < δ ≤ 1/2,

  (1.2) ‖Λf‖_∞ ≤ ½ [ δ‖∇²f‖_∞ + 2‖∇f‖_∞ log(1/δ) + 4‖f‖_∞ ],

by using |2f(x) − f(x+z) − f(x−z)| ≤ min(‖∇²f‖_∞|z|², 2‖∇f‖_∞|z|, 4‖f‖_∞) for |z| < δ, δ < |z| < 1, |z| > 1.

**1.3** On 𝕋²: ‖∇^⊥Λ^{-1}f‖_{L²} = ‖f‖_{L²} if ∫f = 0; ‖∇u‖_{L⁴} ≤ C‖∇f‖_{L⁴} (Calderón–Zygmund). Morrey: for g ∈ C¹(𝕋²), 0 < ρ ≤ 1, |x−y| ≤ ρ: |g(x) − g(y)| ≤ Cρ^{1/2}‖∇g‖_{L⁴}; averaging in y over B(x,ρ) gives

  (1.3) ‖g‖_∞ ≤ ρ^{-1}‖g‖_{L²} + Cρ^{1/2}‖∇g‖_{L⁴}, 0 < ρ ≤ 1.

---

## 2. Theorem A

The proof is the method of Kiselev–Nazarov–Volberg (KNV); the only change is the estimate of the velocity difference by the dissipation (Lemma 2.1(ii)), which allows a modulus of continuity with logarithmic instead of double logarithmic growth.

A *modulus* is a continuous increasing concave ω: [0,∞) → [0,∞), ω(0) = 0. "f has modulus ω" means |f(x) − f(y)| ≤ ω(|x−y|) for all x, y ∈ ℝ².

**Lemma 2.1.** Let f be as in 1.2 and bounded, with modulus ω, and let x ≠ y, ξ = |x−y|, f(x) − f(y) = ω(ξ). Put 𝒟 := Λf(x) − Λf(y). Then

(i) 𝒟 = (1/2π)∫_{ℝ²} (ω(ξ) − [f(x+z) − f(y+z)]) |z|^{-3} dz, and the integrand is ≥ 0;

(ii) |u(x) − u(y)| ≤ A ( ξ𝒟 + ω(ξ) + ξ∫_ξ^∞ ω(η)η^{-2} dη ), A absolute;

(iii) 𝒟 ≥ (1/π)∫_0^{ξ/2} [2ω(ξ) − ω(ξ+2η) − ω(ξ−2η)] η^{-2} dη + (1/π)∫_{ξ/2}^∞ [2ω(ξ) − ω(2η+ξ) + ω(2η−ξ)] η^{-2} dη, and both integrands are ≥ 0.

*Proof.* (i) f(x+z) − f(y+z) ≤ ω(ξ), with equality at z = 0; so the function ω(ξ) − [f(x+z) − f(y+z)] has a minimum at z = 0, is O(|z|²) there, and the integral converges absolutely. The formula is 1.2.

(ii) Split at |z| = 3ξ. As K has mean zero on circles, the part |z| < 3ξ of u(x) − u(y) equals ∫_{|z|<3ξ} K(z)([f(x+z) − f(y+z)] − ω(ξ))dz, which is at most ∫_{|z|<3ξ} (2π|z|²)^{-1}(ω(ξ) − [f(x+z) − f(y+z)])dz ≤ 3ξ𝒟 by (i). For the other part let x̄ = (x+y)/2, e = (x−y)/2, g(v) = f(x̄+v) − f(x̄), so |g(v)| ≤ min(ω(|v|), 2‖f‖_∞). For large R, since K annihilates constants on annuli,

  ∫_{3ξ<|z|<R} K(z)[f(x+z) − f(y+z)]dz = ∫ [K(v−e)1_{3ξ<|v−e|<R} − K(v+e)1_{3ξ<|v+e|<R}] g(v) dv.

For 4ξ ≤ |v| ≤ R − ξ both indicators are 1 and |K(v−e) − K(v+e)| ≤ Cξ|v|^{-3}; this gives ≤ Cξ∫_{4ξ}^∞ ω(η)η^{-2}dη. For |v| < 4ξ each kernel is ≤ (2π·9ξ²)^{-1} and |g| ≤ ω(4ξ) ≤ 4ω(ξ); this gives ≤ Cω(ξ). The region |v| > R − ξ contributes O(ξ‖f‖_∞/R) → 0.

(iii) This is KNV, Section 5. For completeness: let x = (ξ/2, 0), y = (−ξ/2, 0) and let P_h be the Poisson kernel of ℝ². Since P_h(ξ/2−η, ν) ≥ P_h(−ξ/2−η, ν) for η > 0,

  (P_h∗f)(x) − (P_h∗f)(y) = ∫dν∫_0^∞ [P_h(ξ/2−η,ν) − P_h(−ξ/2−η,ν)][f(η,ν) − f(−η,ν)]dη ≤ ∫_0^∞ [P_h^{(1)}(ξ/2−η) − P_h^{(1)}(ξ/2+η)] ω(2η)dη = (P_h^{(1)}∗ω̃)(ξ/2),

with P^{(1)}_h the one-dimensional Poisson kernel and ω̃ the odd function equal to ω(2η) for η > 0. There is equality of f(x) − f(y) and ω̃(ξ/2) at h = 0. Differentiating at h = 0+ (P_h = e^{−hΛ}; divide the difference by h, P_h^{(1)}(η)/h → 1/(πη²), monotonically increasing as h ↓ 0, all integrands of one sign) gives −𝒟 ≤ (1/π)∫_0^∞ [ω̃(ξ/2+η) + ω̃(ξ/2−η) − 2ω̃(ξ/2)]η^{-2}dη, which is (iii). Signs: concavity for the first integral; for the second, ω(2η+ξ) − ω(2η−ξ) ≤ ω(2ξ) ≤ 2ω(ξ) by concavity. ∎

**The modulus.** Let 0 < δ ≤ 1/16 and 0 < γ ≤ δ/4, and

  ω(ξ) = ξ − ξ^{3/2} for 0 ≤ ξ ≤ δ, ω(ξ) = ω(δ) + γ log(ξ/δ) for ξ > δ.

Then ω'(δ−) = 1 − (3/2)δ^{1/2} ≥ 5/8 > 1/4 ≥ γ/δ = ω'(δ+), so ω is concave, increasing, unbounded; ω'(0) = 1, ω''(0+) = −∞, ω(δ) ≥ (3/4)δ ≥ 3γ.

**Proposition 2.2.** δ and γ can be chosen absolute so that the following holds. If θ solves the critical equation with data (T) or (R), and B > 0 satisfies |θ₀(x) − θ₀(y)| < ω(B|x−y|) for all x ≠ y, then |θ(x,t) − θ(y,t)| < ω(B|x−y|) for all x ≠ y and t ≥ 0. In particular ‖∇θ(t)‖_∞ ≤ B for all t ≥ 0.

*Proof.* By the scaling θ(x,t) ↦ θ(x/B, t/B) (which only changes the size of the torus; Lemma 2.1 is formulated on ℝ²) we may take B = 1.

*Step 1 (breakthrough scenario).* Suppose the strict inequality fails at some time and let t₁ be the infimum of such times. By continuity θ(t₁) has modulus ω. If a C² function f with bounded second derivatives has modulus ω then ‖∇f‖_∞ < 1: ‖∇f‖_∞ is attained (periodicity, resp. decay at infinity) at some x, and with e = ∇f(x)/|∇f(x)|, |∇f(x)|ξ − C_fξ² ≤ f(x+ξe) − f(x) ≤ ξ − ξ^{3/2} for ξ ≤ δ, so |∇f(x)| < 1. Hence ‖∇θ(t)‖_∞ ≤ 1 − 2ε for t in a neighbourhood of t₁ (θ is smooth; in case (R), θ ∈ C([0,T];H^s) for all s), and there the strict inequality holds for 0 < |x−y| ≤ r₁ for some r₁ > 0. It also holds for |x−y| ≥ r₂ if ω(r₂) > 2‖θ₀‖_∞. If at time t₁ the strict inequality held for all x ≠ y, then there would be t_n ↓ t₁ (or t_n = t₁) and x_n, y_n with r₁ ≤ |x_n−y_n| ≤ r₂ and |θ(x_n,t_n) − θ(y_n,t_n)| ≥ ω(|x_n−y_n|) ≥ ω(r₁) > 0. The points can be taken in a compact set: by periodicity in case (T); in case (R) because θ(x,t) → 0 as |x| → ∞ uniformly for t in compact sets. A limit point gives equality at t₁, a contradiction. (In particular t₁ > 0.) So there are x ≠ y with θ(x,t₁) − θ(y,t₁) = ω(ξ), ξ = |x−y|, while θ(x,t) − θ(y,t) < ω(ξ) for t < t₁. Therefore

  (2.1) ∂_t[θ(x,t) − θ(y,t)]_{t=t₁} ≥ 0.

*Step 2 (computation).* All functions are at time t₁. ξ ≠ δ: the function s ↦ θ(y+s(x−y)/ξ) − θ(y) − ω(s) has a maximum at s = ξ, which is impossible at a point where ω' jumps down. So ω is differentiable at ξ. The function z ↦ θ(z) − θ(y) − ω(|z−y|) has a maximum at z = x and the analogous statement holds in y, hence ∇θ(x) = ∇θ(y) = ω'(ξ)(x−y)/ξ. Consequently

  (2.2) ∂_t[θ(x) − θ(y)] = −(u(x) − u(y))·∇θ(x) − 𝒟 ≤ |u(x) − u(y)|ω'(ξ) − 𝒟 ≤ −𝒟(1 − Aξω'(ξ)) + Aω'(ξ)[ω(ξ) + ξ∫_ξ^∞ ω(η)η^{-2}dη].

Since ξω'(ξ) ≤ δ for all ξ ≠ δ, if Aδ ≤ 1/2 the right side is ≤ −½𝒟 + Aω'(ξ)[…].

*Case ξ < δ.* ω(η) ≤ η, and ∫_δ^∞ ω(η)η^{-2}dη = ω(δ)/δ + γ/δ ≤ 2, so […] ≤ ξ(3 + log(δ/ξ)), ω' ≤ 1. By Lemma 2.1(iii) (first integral), ω(ξ+2η) ≤ ω(ξ) + 2ηω'(ξ), ω(ξ−2η) ≤ ω(ξ) − 2ηω'(ξ) − (3/2)η²ξ^{-1/2} (Taylor, ω'' = −(3/4)s^{-1/2} ≤ −(3/4)ξ^{-1/2} on (0,ξ)), so 𝒟 ≥ (1/π)(ξ/2)(3/2)ξ^{-1/2} = (3/4π)ξ^{1/2}. As s^{1/2}(3 + log(1/s)) ≤ 3 for 0 < s ≤ 1, Aξ(3 + log(δ/ξ)) ≤ 3Aδ^{1/2}ξ^{1/2}, which is < (3/8π)ξ^{1/2} if δ is small. So (2.2) is negative.

*Case ξ > δ.* ω'(ξ) = γ/ξ, ξ∫_ξ^∞ω(η)η^{-2}dη = ω(ξ) + γ ≤ 2ω(ξ), so Aω'(ξ)[…] ≤ 3Aγω(ξ)/ξ. In the second integral of Lemma 2.1(iii), 2ω(ξ) − ω(2η+ξ) + ω(2η−ξ) ≥ 2ω(ξ) − ω(2ξ) = ω(ξ) − γ log 2 ≥ ½ω(ξ), so 𝒟 ≥ (1/π)·½ω(ξ)·(2/ξ) = ω(ξ)/(πξ). Hence (2.2) is ≤ (3Aγ − 1/(2π))ω(ξ)/ξ < 0 if γ is small.

In both cases (2.1) is contradicted. The bound ‖∇θ(t)‖_∞ ≤ B = Bω'(0) follows by letting y → x. ∎

**Proof of Theorem A.** Let ‖θ₀‖_∞ ≤ M, L = ‖∇θ₀‖_∞ > 0, a₀ = 2M/L, and choose B by Ba₀ = δe^{2M/γ}. Then ω(Ba₀) = ω(δ) + 2M > 2M. For ξ ≥ a₀, ω(Bξ) > 2M ≥ |θ₀(x) − θ₀(y)|; for 0 < ξ < a₀, ω(Bξ) ≥ (ξ/a₀)ω(Ba₀) > Lξ by concavity. So Proposition 2.2 applies:

  sup_t‖∇θ(t)‖_∞ ≤ B = (δ/(2M)) e^{2M/γ} ‖∇θ₀‖_∞.

For M ≥ 1 this is G(M) ≤ (δ/2)e^{2M/γ}; for M < 1 use G(M) ≤ G(1). ∎

---

## 3. Theorem B⁺ on the torus

### 3.1 The datum

Let χ ∈ C_c^∞(ℝ) be even, 0 ≤ χ ≤ 1, χ = 1 on [−1/2,1/2], supp χ ⊂ [−1,1]. For small w let

  p(x) = 10w² Σ_{j∈ℤ} χ((x₁ − πj)/w²) · Σ_{l∈ℤ} χ((x₂ − 2πl)/(10w)), m_p = (2π)^{-2}∫_{𝕋²}p, Θ₀ = cos x₂ − p + m_p.

Facts: 0 ≤ p ≤ 10w²; |supp p| ≤ 80w³; ‖p‖_{L²}² ≤ 8000w⁷; 0 ≤ m_p ≤ 21w⁵; ∫Θ₀ = 0; ‖Θ₀‖_∞ ≤ 2; ‖∇Θ₀‖_∞ ≤ C₀. Moreover

  (3.1) Θ₀(πj, x₂) ≤ 1 − 10w² + m_p for all j ∈ ℤ, x₂ ∈ ℝ.

Indeed for |x₂| ≤ 5w (mod 2π), p = 10w² there; for 5w ≤ |x₂| ≤ π, cos x₂ ≤ cos 5w ≤ 1 − 10w² for small w.

Let Θ be the solution of (1.1) on 𝕋² with this datum, 0 < κ ≤ w⁴, and T = 20/w.

### 3.2 Orbital stability in L² for all times

Θ₀ belongs to the class 𝒮 of functions with mean zero, f(−x) = f(x), f(x₁+π, x₂) = f(x). If Θ solves (1.1), so do Θ(−x,t) and Θ(x₁+π,x₂,t) (the symbol of u is odd in k and that of Λ is even). By uniqueness Θ(t) ∈ 𝒮 for all t. The nonzero Fourier modes of a function in 𝒮 are k = (2m, n) ≠ 0; the only ones with |k| = 1 are (0,±1), with equal real coefficients; all others have |k| ≥ 2. So

  Θ(t) = A(t) cos x₂ + Θ^⊥(t), Θ^⊥(t) ∈ span of modes with |k| ≥ 2.

Let I = ‖Θ‖²_{L²}, H = ⟨Θ,Λ^{-1}Θ⟩, E = I − H ≥ 0. Since u is divergence free and u = ∇^⊥Λ^{-1}Θ is orthogonal to ∇Λ^{-1}Θ,

  I' = −2κ⟨Θ,ΛΘ⟩ ≤ 0, H' = −2κI, E' = −2κ(⟨Θ,ΛΘ⟩ − ⟨Θ,Θ⟩) ≤ 0 (all |k| ≥ 1).

As 1 − 1/|k| vanishes for |k| = 1 and lies in [1/2,1] for |k| ≥ 2,

  (3.2) ‖Θ^⊥(t)‖²_{L²} ≤ 2E(t) ≤ 2E(0) ≤ 2‖Θ₀^⊥‖² ≤ 2‖p‖²_{L²} ≤ C₁w⁷ for all t ≥ 0.

*The coefficient A(t).* A(0) = 1 − (2π²)^{-1}∫p cos x₂ ∈ [1 − 41w⁵, 1]. We have 2π²A(t)² ≤ I(t) ≤ I(0) ≤ 2π²A(0)² + ‖p‖², and 2π²A(t)² + ½‖Θ^⊥(t)‖² ≥ H(t) ≥ H(0) − 2κtI(0) ≥ 2π²A(0)² − 8π²κt (I(0) ≤ ‖cos x₂ − p‖² ≤ 4π²). With κT ≤ 20w³ this gives |A(t)² − 1| ≤ 100w³ for 0 ≤ t ≤ T and small w; by continuity A(t) > 0, so

  (3.3) |A(t) − 1| ≤ 100w³ for 0 ≤ t ≤ T.

The velocity is u = A(t)(sin x₂, 0) + u^⊥, u^⊥ = ∇^⊥Λ^{-1}Θ^⊥, and ‖u^⊥(t)‖_{L²} = ‖Θ^⊥(t)‖_{L²} ≤ C w^{7/2}.

### 3.3 The alternative

If ‖∇Θ(t)‖_∞ > 1/w for some t ∈ [0,T], there is nothing to prove. **From now on assume**

  (3.4) ‖∇Θ(t)‖_∞ ≤ 1/w for all t ∈ [0,T].

*Sup-bound of u^⊥.* By (1.3) with g = u^⊥, ρ = w³, and ‖∇u^⊥‖_{L⁴} ≤ C‖∇Θ^⊥‖_{L⁴} ≤ C/w:

  (3.5) ‖u^⊥(t)‖_∞ ≤ C(w^{-3}w^{7/2} + w^{3/2}w^{-1}) ≤ V := C₂w^{1/2}, 0 ≤ t ≤ T.

*Θ is almost transported.* Let Φ_t be the flow of u: ∂_tΦ_t(x) = u(Φ_t(x),t), Φ₀ = id; it preserves Lebesgue measure.

**Lemma 3.1.** Under (3.4), for all x and 0 ≤ t ≤ T: |Θ(Φ_t(x),t) − Θ₀(x)| ≤ e* := C₃(κw^{-2}log(1/w) + w⁶).

*Proof.* Let φ ≥ 0 be a smooth mollifier supported in the unit ball, φ_δ(z) = δ^{-2}φ(z/δ), Θ_δ = φ_δ∗Θ, δ = w^{20}, g₀ = 1/w. Then ∂_tΘ_δ + u·∇Θ_δ = −κΛΘ_δ + r_δ with r_δ(x) = ∫φ_δ(z)(u(x) − u(x−z))·∇Θ(x−z)dz. By Morrey, |u(x) − u(x−z)| ≤ Cδ^{1/2}‖∇u‖_{L⁴} ≤ Cδ^{1/2}g₀, so ‖r_δ‖_∞ ≤ Cg₀²δ^{1/2} = Cw⁸. By (1.2) with ‖∇²Θ_δ‖_∞ ≤ Cg₀/δ, ‖ΛΘ_δ‖_∞ ≤ Cg₀log(1/δ) ≤ Cw^{-1}log(1/w). Integrating along the trajectory over a time ≤ T = 20/w, |Θ_δ(Φ_t(x),t) − Θ_δ(x,0)| ≤ C(κw^{-2}log(1/w) + w⁷). Finally |Θ_δ − Θ| ≤ g₀δ = w^{19}. ∎

We now fix the relation between κ and w: with a small absolute c₄,

  (3.6) κ = c₄w⁴/log(1/w), so that (κ ≤ w⁴ and) e* ≤ 0.004w² for small w.

### 3.4 Most particles with x₂ ∈ [w/2, w] stay at height ~ w and move to the right

Write h(t) = h(t,x) for the second coordinate of the lifted trajectory. For x with x₂ ∈ [w/2,w] let J₊ be the set of those x for which h leaves the interval (0.4w, 1.1w) at some time ≤ T.

**Claim 1.** |J₊| ≤ C w^{3/2}.

Let x ∈ J₊ \ supp p and let t₁ be the first exit time, h(t₁) ∈ {0.4w, 1.1w}. Since |h'| ≤ V (the shear has no vertical component), t₁ ≥ 0.1w/V, and for t ∈ [t₁ − 0.05w/V, t₁] ⊂ [0,T] we have h(t) ∈ [0.35w,0.45w] ∪ [1.05w,1.15w]. So |h − x₂| ≥ 0.05w, h + x₂ ≥ 0.85w and

  |cos h − cos x₂| = 2 sin((h+x₂)/2) sin(|h−x₂|/2) ≥ 0.02w² (w small).

By Lemma 3.1, A(t)cos h(t) + Θ^⊥(Φ_t(x),t) = cos x₂ − p(x) + m_p + O(e*), with p(x) = 0. By (3.3), (3.6): |Θ^⊥(Φ_t(x),t)| ≥ 0.02w² − 100w³ − 21w⁵ − 0.004w² ≥ 0.01w² on that time interval. Hence ∫_0^T|Θ^⊥(Φ_t(x),t)|²dt ≥ (0.05w/V)·10^{-4}w⁴. Integrating in x and using that Φ_t preserves measure and (3.2),

  |J₊ \ supp p| · 5·10^{-6}w⁵/V ≤ ∫_0^T‖Θ^⊥(t)‖²_{L²}dt ≤ T·C₁w⁷ = 20C₁w⁶,

so |J₊ \ supp p| ≤ C w V ≤ C w^{3/2}; and |supp p| ≤ 80w³. ∎

**Claim 2.** Let 𝒯 be the set of x ∈ 𝕋², x₂ ∈ [w/2,w], x ∉ J₊, whose lifted first coordinate increases by at least 6 during [0,T]. Then |𝒯| ≥ πw(1 − C w^{1/2}).

For x ∉ J₊, h(t) ∈ (0.4w,1.1w) for all t ≤ T, so A(t) sin h(t) ≥ 0.39w and the displacement is ≥ 0.39wT − Z(x) = 7.8 − Z(x) with Z(x) = ∫_0^T|u^⊥(Φ_t(x),t)|dt, ‖Z‖_{L²} ≤ T·Cw^{7/2} ≤ Cw^{5/2}. So |{Z > 1}| ≤ Cw⁵. Since |{x₂ ∈ [w/2,w]}| = πw, Claim 1 finishes the proof. ∎

By the symmetry Φ_t(−x) = −Φ_t(x) (Θ is even, u is odd), the set −𝒯 ⊂ {x₂ ∈ [−w,−w/2]} has the same measure, its points stay in −(0.4w,1.1w) and move to the left by at least 6.

### 3.5 Choice of a vertical line

Φ_T(𝒯) ⊂ {y : y₂ ∈ (0.4w,1.1w)} has measure |𝒯|, and each vertical section of this strip has length 0.7w. So the set of b ∈ ℝ/2πℤ for which {y₁ = b} meets Φ_T(𝒯) has measure ≥ πw(1−Cw^{1/2})/(0.7w) ≥ 4.4 for small w. The same holds for Φ_T(−𝒯). As 2·4.4 − 2π > 2.5, the set of b for which {y₁ = b} meets both has measure ≥ 2.5.

Let 𝓑 = {y ∈ 𝕋² : |y₂| ≤ 1.1w, Θ(y,T) < 1 − 2w²}. For |y₂| ≤ 1.1w, A(T)cos y₂ ≥ (1−100w³)(1 − 0.605w²) ≥ 1 − 0.7w², so |Θ^⊥(y,T)| ≥ w² on 𝓑 and by (3.2) |𝓑| ≤ C₁w³. Hence for a suitable C₅ the set of b for which the section 𝓑_b has length > C₅w³ has measure ≤ 1.

So **there is b** such that {y₁ = b} meets Φ_T(𝒯) and Φ_T(−𝒯), and |𝓑_b| ≤ C₅w³.

### 3.6 Crossing, and conclusion

Let Ψ: ℝ² → ℝ² be the lift of Φ_T (a homeomorphism, continuous path of lifts from the identity). By the choice of b there are y⁺ = (b, y₂⁺), 0.4w < y₂⁺ < 1.1w, and y⁻ = (b, y₂⁻), −1.1w < y₂⁻ < −0.4w, with

  (Ψ^{-1}(y⁺))₁ ≤ b − 6, (Ψ^{-1}(y⁻))₁ ≥ b + 6.

On the segment [y⁻,y⁺] the continuous function y ↦ (Ψ^{-1}(y))₁ takes all values between; the interval (b−6,b+6) has length 12 > π, so there is y* ∈ [y⁻,y⁺] with (Ψ^{-1}(y*))₁ = πj, j ∈ ℤ. By Lemma 3.1 and (3.1)

  Θ(y*,T) ≤ Θ₀(Ψ^{-1}(y*)) + e* ≤ 1 − 10w² + m_p + 0.004w² ≤ 1 − 9w².

Since |𝓑_b| ≤ C₅w³ and |y₂*| ≤ 1.1w, for small w there is y** = (b,y₂**) with |y₂**| ≤ 1.1w, |y** − y*| ≤ 2C₅w³ and Θ(y**,T) ≥ 1 − 2w². Therefore

  ‖∇Θ(T)‖_∞ ≥ 7w²/(2C₅w³) = c/w.

Together with the alternative in 3.3 and ‖∇Θ₀‖_∞ ≤ C₀ we have proved:

**Proposition 3.2.** For 0 < w ≤ w₀, κ = c₄w⁴/log(1/w), the solution of (1.1) with the datum of 3.1 satisfies sup_{0≤t≤20/w}‖∇Θ(t)‖_∞ ≥ (c₅/w)‖∇Θ₀‖_∞.

**Proof of Theorem B⁺ on 𝕋².** θ₀ = κ^{-1}Θ₀ has ‖θ₀‖_∞ ≤ 2/κ = 2log(1/w)/(c₄w⁴) =: M(w), which is continuous and tends to ∞ as w → 0. Given M ≥ M₀ choose w ≤ w₀ with M(w) = M. Then log(1/w) ≤ log M and w ≤ (2log M/(c₄M))^{1/4}, so by 1.1 G_𝕋(M) ≥ c₅/w ≥ c(M/log M)^{1/4}. ∎

---

## 4. The plane: G_ℝ(M) dominates the torus ratios

**Proposition 4.1.** Let θ be the solution of the critical equation on 𝕋² with datum θ₀ ∈ C^∞(𝕋²), ∫θ₀ = 0, θ₀ ≢ 0, ‖θ₀‖_∞ ≤ M. Then sup_{t≥0}‖∇θ(t)‖_∞ ≤ G_ℝ(M)‖∇θ₀‖_∞.

Since the data in §3 have mean zero, Proposition 3.2 and Proposition 4.1 give Theorem B⁺ on ℝ². (Also G_𝕋(M) ≤ G_ℝ(2M) for all M: subtract the mean.)

*Proof.* Fix T' > 0. C' denotes constants depending on θ₀ and T' only.

*Step 1 (amplitude family).* For s ∈ [0,1] let Θ(·,t;s) be the periodic solution with datum sθ₀. For every N,

  (4.1) sup_{s∈[0,1], t≤T'}‖Θ(·,t;s)‖_{H^N} ≤ C'_N, ‖Θ(·,t;s) − Θ(·,t;s')‖_{H^N} ≤ C'_N|s−s'| (t ≤ T').

Let N ≥ 3. d = Θ(s') − Θ(s) solves d_t + (u[Θ(s)] + u[d])·∇d + u[d]·∇Θ(s) + Λd = 0. The standard commutator and product estimates in H^N(𝕋²) give (d/dt)‖d‖_{H^N} ≤ C_N(‖Θ(s)‖_{H^{N+1}} + ‖d‖_{H^N})‖d‖_{H^N}. For fixed s, sup_{t≤T'}‖Θ(s)‖_{H^{N+1}} < ∞ by smoothness, so for |s'−s| small (depending on s) ‖d(t)‖_{H^N} ≤ 1 on [0,T']. Thus the first bound in (4.1) holds locally uniformly in s, hence uniformly by compactness of [0,1]. Using it with N+1 in the differential inequality (‖d‖_{H^N} ≤ 2C'_N) gives the second bound.

Write Θ(x,t;s) = Σ_{k≠0}c_k(t,s)e^{ik·x}. By (4.1), |c_k(t,s) − c_k(t,s')| ≤ C'(1+|k|)^{-4}|s−s'|, c_k(t,0) = 0.

*Step 2 (cut-off with small Dirichlet energy).* Let g ∈ C^∞(ℝ), 0 ≤ g ≤ 1, g = 1 on (−∞,1], g = 0 on [2,∞), and χ_R(x) = g(log|x|/log R), R ≥ 3. Then χ_R ∈ C_c^∞(ℝ²), χ_R = 1 on B(0,R), ‖∇χ_R‖_∞ ≤ C/(R log R), and ‖∇χ_R‖²_{L²(ℝ²)} ≤ C(log R)^{-2}∫_R^{R²}dr/r = C/log R → 0.

*Step 3 (approximate solution).* Let a(x,t) = Θ(x,t;χ_R(x)) = Σ_k g_k(x,t)e^{ik·x}, g_k(x,t) = c_k(t,χ_R(x)). The g_k are Lipschitz with compact support and ‖∇g_k(t)‖_{L²} ≤ C'(1+|k|)^{-4}‖∇χ_R‖_{L²}. Let m be a symbol with |m(ξ+k) − m(k)| ≤ 2|ξ| for all ξ ∈ ℝ², k ∈ ℤ²\{0}. By Plancherel, m(D)(g_ke^{ik·x}) = m(k)g_ke^{ik·x} + r_k with ‖r_k‖_{L²(ℝ²)} ≤ 2‖∇g_k‖_{L²}. This applies to m(ξ) = |ξ| and to m(ξ) = iξ^⊥/|ξ| (because |v/|v| − k/|k|| ≤ 2|v−k|/|k|). Summing over k,

  Λa = (ΛΘ)(x,t;χ_R(x)) + r₁, u[a] = u[Θ](x,t;χ_R(x)) + r₂, ∇a = (∇Θ)(x,t;χ_R(x)) + r₃,

where r₃ = (∂_sΘ)∇χ_R, and ‖r_i(t)‖_{L²(ℝ²)} ≤ C'‖∇χ_R‖_{L²}. For fixed x the number s = χ_R(x) does not depend on t, so ∂_ta = −(u[Θ]·∇Θ)(x,t;χ_R(x)) − (ΛΘ)(x,t;χ_R(x)). Hence

  F := ∂_ta + u[a]·∇a + Λa = r₂·∇a + u[Θ](x,t;χ_R(x))·r₃ + r₁, ‖F(t)‖_{L²(ℝ²)} ≤ C'‖∇χ_R‖_{L²}, t ≤ T',

because ∇a and u[Θ] are bounded by C'.

*Step 4 (comparison).* Let θ^R be the solution on ℝ² with datum χ_Rθ₀ ∈ C_c^∞(ℝ²) ⊂ 𝒮(ℝ²). Since a(·,0) = χ_Rθ₀, v = θ^R − a satisfies v(0) = 0 and v_t + u[θ^R]·∇v + u[v]·∇a + Λv = −F. Pairing with v in L²(ℝ²) (u[θ^R] is bounded and divergence free, ⟨v,Λv⟩ ≥ 0, ‖u[v]‖_{L²} = ‖v‖_{L²}): (d/dt)‖v‖_{L²} ≤ ‖∇a‖_∞‖v‖_{L²} + ‖F‖_{L²}. So sup_{t≤T'}‖v(t)‖_{L²} ≤ C'‖∇χ_R‖_{L²} → 0 as R → ∞.

*Step 5.* On B(0,R), a(x,t) = Θ(x,t;1) = θ(x,t). So θ^R(t) → θ(t) in L²(B(0,10)) for every t ≤ T', and a.e. along a subsequence. As ‖χ_Rθ₀‖_∞ ≤ M, θ^R(t) is Lipschitz with constant G_ℝ(M)‖∇(χ_Rθ₀)‖_∞ ≤ G_ℝ(M)(‖∇θ₀‖_∞ + M‖∇χ_R‖_∞). Passing to the limit, θ(t) is Lipschitz on B(0,10), which contains a period cell in its interior, with constant G_ℝ(M)‖∇θ₀‖_∞. T' was arbitrary. ∎

---

## 5. Tests of the statement

- *Not trivial from above:* Theorem A shows G(M) < ∞ for each M, so the lower bound is a statement about unbounded growth in M, not about G = ∞.
- *Not trivial from below:* shear flows f(x₂) and radial data have ratio 1; the growth needs both the shear and the slits.
- *Normalisation:* M bounds ‖θ₀‖_∞, and the ratio is scale invariant, so the initial gradient cannot be hidden: in §3 it is ≤ C₀κ^{-1} and at the later time it is ≥ (c/w)κ^{-1}.
- *Consistency:* the lower bound (M/log M)^{1/4} is compatible with the upper bound e^{CM}; a large gap remains.
- *Where the viscosity enters:* only in (3.3) (κT ≪ w²) and Lemma 3.1 (κT‖ΛΘ‖_∞ ≪ w²). The second condition is the binding one; it corresponds to filaments of width w³ and height w², which dissipate at rate κ/w³ during a time 1/w.
- *Inviscid corollary (κ = 0):* as long as the inviscid solution with the datum of 3.1 is smooth, sup_{t≤20/w}‖∇Θ(t)‖_∞ ≥ c/w; i.e. growth by a factor ≥ cT in time T for a datum depending on T.

## 6. Corrections to the statements

- Theorems A and B are correct as stated. In Theorem B the function (log M)^a can be replaced by (M/log M)^{1/4}. The sentence "No polynomial … lower bound is claimed" is a restriction of the claim, not an obstruction.
- For Theorem A see the literature remark below: a displayed statement with exponent exactly 1 was not found; the proof in §2 closes this point.

## 7. Literature

(to be completed in the refined version)
