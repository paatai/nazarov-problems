Curated by Paata Ivanisvili

# Blind reconstruction (level 1, reader A): growth of the gradient for the critical SQG equation (N165)

Input: only `blind_statements_A.md` of this folder and published papers (listed in §8). Started 21 December 2026, 21:58 PT; first version saved 22:21 PT; final version 22:44 PT.

## 0. Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem A on ℝ² and on 𝕋²: G(M) ≤ C e^{CM} | **VALID** (complete proof; exact match in the literature for ℝ²) | §2, §8 |
| Theorem B on 𝕋² | **VALID**; the proof gives much more: G_𝕋(M) ≥ c (M/log M)^{1/2} | §3; second proof (exponent 1/4) in §5 |
| Theorem B on ℝ² | **VALID**; again G_ℝ(M) ≥ c (M/log M)^{1/2} | §4 |
| "In particular G → ∞" | **VALID** | §3, §4 |

**Theorem B⁺ (proved below).** There are absolute constants c > 0 and M₀ such that for all M ≥ M₀

  G_𝕋(M) ≥ c (M/log M)^{1/2} and G_ℝ(M) ≥ c (M/log M)^{1/2}.

This contains Theorem B with every exponent a > 0 (c and M₀ depending on a). Nothing is conditional.

Black boxes used: global existence, uniqueness and smoothness for the data (T) and (R); ‖θ(t)‖_∞ ≤ ‖θ₀‖_∞; boundedness of Riesz transforms on L⁴(𝕋²); Morrey's inequality; energy estimates in H^N(𝕋²). The inviscid black box 3 is not used.

**Idea of the lower bound.** In the variables Θ = θ/M, κ = 1/M, take the shear flow cos x₂ and cut it by two thin vertical slits on which Θ₀ = 0. In a symmetry class the first Fourier shell is one-dimensional, so the two quadratic invariants keep the solution L²-close to cos x₂ for all times, and the origin O is a stagnation point for all times. The total winding of the particles around O (and around the cylinder) up to time T is *exactly* 2π∫_0^Tψ(O,t)dt, ψ the stream function, hence ≥ cT. So one of the two regions between the slits, where Θ₀ ≥ 2v > 0, is wound ≥ cT times around O, and the slits are wound in between. On the vertical segment through O the solution then oscillates ≥ cT times between ≥ 3v/2 and ≤ v/2, as long as κT²log T is small. So the gradient is ≥ cT with T ~ (κ log(1/κ))^{−1/2}.

Notation: C, C₁, … are positive absolute constants (C may change from line to line). |E| is the Lebesgue measure of E.

---

## 1. Conventions

**1.1 The κ-form.** For κ > 0 consider

  (1.1) Θ_t + u·∇Θ + κΛΘ = 0, u = ∇^⊥Λ^{−1}Θ, Θ(·,0) = Θ₀.

If Θ solves (1.1), then θ(x,t) = κ^{−1}Θ(x, t/κ) solves the critical equation with datum κ^{−1}Θ₀, and conversely. The ratio sup_t‖∇·(t)‖_∞/‖∇·(0)‖_∞ is the same for Θ and θ. In case (R) "smooth solution" includes θ ∈ C([0,∞);H^m(ℝ²)) for all m; this is the class in which the solution is constructed (see also Miao–Xue, Theorem 1.1, quoted in §8).

**1.2 Singular integrals.** Let f be smooth and either periodic (with respect to some lattice cℤ²) or in ∩_sH^s(ℝ²). Then

  Λf(x) = (1/2π) PV∫_{ℝ²} (f(x) − f(x+z)) |z|^{−3} dz = (1/4π) ∫_{ℝ²} (2f(x) − f(x+z) − f(x−z)) |z|^{−3} dz,

  u(x) = ∇^⊥Λ^{−1}f(x) = lim_{R→∞} PV∫_{|z|<R} K(z) f(x+z) dz, K(z) = z^⊥/(2π|z|³), z^⊥ = (−z₂, z₁).

(Λ^{−1} is convolution with 1/(2π|x|); K has mean zero on circles, so constants give u = 0.) Using |2f(x) − f(x+z) − f(x−z)| ≤ min(‖∇²f‖_∞|z|², 2‖∇f‖_∞|z|, 4‖f‖_∞) for |z| < δ, δ < |z| < 1, |z| > 1 respectively, for 0 < δ ≤ 1/2

  (1.2) ‖Λf‖_∞ ≤ ½ [ δ‖∇²f‖_∞ + 2‖∇f‖_∞ log(1/δ) + 4‖f‖_∞ ].

**1.3** On 𝕋²: ‖∇^⊥Λ^{−1}f‖_{L²} = ‖f‖_{L²} if ∫f = 0; ‖∇^⊥Λ^{−1}f‖_{L⁴} ≤ C‖f‖_{L⁴} and ‖∇u‖_{L⁴} ≤ C‖∇f‖_{L⁴} (Calderón–Zygmund). Morrey: |g(x) − g(y)| ≤ C|x−y|^{1/2}‖∇g‖_{L⁴(𝕋²)} for g ∈ C¹(𝕋²), |x−y| ≤ 1; if moreover ∫g = 0 then ‖g‖_∞ ≤ C‖∇g‖_{L⁴}.

**Lemma 1.1 (Θ is almost transported).** Let Θ solve (1.1) on 𝕋², ‖Θ₀‖_∞ ≤ 2, and let Φ_t be the flow of u (∂_tΦ_t(x) = u(Φ_t(x),t), Φ₀ = id). Suppose ‖∇Θ(t)‖_∞ ≤ G for 0 ≤ t ≤ T, with G ≥ 1. Then for 0 < δ ≤ 1/2, all x and 0 ≤ t ≤ T

  |Θ(Φ_t(x),t) − Θ₀(x)| ≤ C [ T(κG log(1/δ) + G²δ^{1/2}) + Gδ ].

*Proof.* Let φ ≥ 0 be a smooth mollifier supported in the unit ball, φ_δ(z) = δ^{−2}φ(z/δ), Θ_δ = φ_δ∗Θ. Then

  ∂_tΘ_δ + u·∇Θ_δ = −κΛΘ_δ + r_δ, r_δ(x) = ∫φ_δ(z)(u(x) − u(x−z))·∇Θ(x−z)dz.

By Morrey and Calderón–Zygmund |u(x) − u(x−z)| ≤ Cδ^{1/2}‖∇u‖_{L⁴} ≤ Cδ^{1/2}G for |z| ≤ δ, so ‖r_δ‖_∞ ≤ CG²δ^{1/2}. By (1.2) and ‖∇²Θ_δ‖_∞ ≤ CG/δ, ‖ΛΘ_δ‖_∞ ≤ CG log(1/δ). Integrate along the trajectory and use |Θ_δ − Θ| ≤ Gδ at the times 0 and t. ∎

---

## 2. Theorem A

The proof is the method of Kiselev–Nazarov–Volberg (KNV); the only change is that the velocity difference is estimated with the help of the dissipation (Lemma 2.1(ii)). This allows a modulus of continuity with logarithmic instead of double logarithmic growth.

A *modulus* is a continuous increasing concave ω: [0,∞) → [0,∞), ω(0) = 0. "f has modulus ω" means |f(x) − f(y)| ≤ ω(|x−y|) for all x, y ∈ ℝ².

**Lemma 2.1.** Let f be as in 1.2 and bounded, with modulus ω, and let x ≠ y, ξ = |x−y|, f(x) − f(y) = ω(ξ). Put 𝒟 := Λf(x) − Λf(y). Then

(i) 𝒟 = (1/2π)∫_{ℝ²} (ω(ξ) − [f(x+z) − f(y+z)]) |z|^{−3} dz, and the integrand is ≥ 0;

(ii) |u(x) − u(y)| ≤ A ( ξ𝒟 + ω(ξ) + ξ∫_ξ^∞ ω(η)η^{−2} dη ), A absolute;

(iii) 𝒟 ≥ (1/π)∫_0^{ξ/2} [2ω(ξ) − ω(ξ+2η) − ω(ξ−2η)] η^{−2} dη + (1/π)∫_{ξ/2}^∞ [2ω(ξ) − ω(2η+ξ) + ω(2η−ξ)] η^{−2} dη, and both integrands are ≥ 0.

*Proof.* (i) f(x+z) − f(y+z) ≤ ω(ξ), with equality at z = 0; so the smooth function ω(ξ) − [f(x+z) − f(y+z)] of z has a minimum at z = 0, is O(|z|²) there, and the integral converges absolutely. The formula is 1.2.

(ii) Split at |z| = 3ξ. As K has mean zero on circles, the part |z| < 3ξ of u(x) − u(y) equals ∫_{|z|<3ξ} K(z)([f(x+z) − f(y+z)] − ω(ξ))dz, which is at most ∫_{|z|<3ξ} (2π|z|²)^{−1}(ω(ξ) − [f(x+z) − f(y+z)])dz ≤ 3ξ𝒟 by (i). For the other part let x̄ = (x+y)/2, e = (x−y)/2, g(v) = f(x̄+v) − f(x̄), so |g(v)| ≤ min(ω(|v|), 2‖f‖_∞). For large R, since K annihilates constants on annuli,

  ∫_{3ξ<|z|<R} K(z)[f(x+z) − f(y+z)]dz = ∫ [K(v−e)1_{3ξ<|v−e|<R} − K(v+e)1_{3ξ<|v+e|<R}] g(v) dv.

For 4ξ ≤ |v| ≤ R − ξ both indicators are 1 and |K(v−e) − K(v+e)| ≤ Cξ|v|^{−3}; this gives ≤ Cξ∫_{4ξ}^∞ ω(η)η^{−2}dη. For |v| < 4ξ each kernel is ≤ (2π·9ξ²)^{−1} and |g| ≤ ω(4ξ) ≤ 4ω(ξ); this gives ≤ Cω(ξ). The region |v| > R − ξ contributes O(ξ‖f‖_∞/R) → 0.

(iii) This is KNV, Section 5. For completeness: let x = (ξ/2, 0), y = (−ξ/2, 0) and let P_h be the Poisson kernel of ℝ². Since P_h(ξ/2−η, ν) ≥ P_h(−ξ/2−η, ν) for η > 0,

  (P_h∗f)(x) − (P_h∗f)(y) = ∫dν∫_0^∞ [P_h(ξ/2−η,ν) − P_h(−ξ/2−η,ν)][f(η,ν) − f(−η,ν)]dη ≤ ∫_0^∞ [P_h^{(1)}(ξ/2−η) − P_h^{(1)}(ξ/2+η)] ω(2η)dη = (P_h^{(1)}∗ω̃)(ξ/2),

with P_h^{(1)} the one-dimensional Poisson kernel and ω̃ the odd function equal to ω(2η) for η > 0. For h = 0 both sides equal ω(ξ). Subtract ω(ξ), divide by h and let h ↓ 0 (P_h = e^{−hΛ}; P_h^{(1)}(η)/h = (π(η²+h²))^{−1} increases to 1/(πη²), and the integrand below has one sign): −𝒟 ≤ (1/π)∫_0^∞ [ω̃(ξ/2+η) + ω̃(ξ/2−η) − 2ω̃(ξ/2)]η^{−2}dη, which is (iii). Signs: concavity for the first integral; for the second, ω(2η+ξ) − ω(2η−ξ) ≤ ω(2ξ) ≤ 2ω(ξ) by concavity. ∎

**The modulus.** Let 0 < δ ≤ 1/16 and 0 < γ ≤ δ/4, and

  ω(ξ) = ξ − ξ^{3/2} for 0 ≤ ξ ≤ δ, ω(ξ) = ω(δ) + γ log(ξ/δ) for ξ > δ.

Then ω'(δ−) = 1 − (3/2)δ^{1/2} ≥ 5/8 > 1/4 ≥ γ/δ = ω'(δ+), so ω is concave, increasing, unbounded; ω'(0) = 1, ω''(0+) = −∞, ω(δ) ≥ (3/4)δ ≥ 3γ.

**Proposition 2.2.** δ and γ can be chosen absolute so that the following holds. If θ solves the critical equation with data (T) or (R), and B > 0 satisfies |θ₀(x) − θ₀(y)| < ω(B|x−y|) for all x ≠ y, then |θ(x,t) − θ(y,t)| < ω(B|x−y|) for all x ≠ y and t ≥ 0. In particular ‖∇θ(t)‖_∞ ≤ B for all t ≥ 0.

*Proof.* By the scaling θ(x,t) ↦ θ(x/B, t/B) (which only changes the period lattice; Lemma 2.1 is formulated on ℝ²) we may take B = 1.

*Step 1 (breakthrough scenario).* Suppose the strict inequality fails at some time and let t₁ be the infimum of such times. By continuity θ(t₁) has modulus ω. If a C² function f with bounded second derivatives has modulus ω and |∇f| attains its supremum, then ‖∇f‖_∞ < 1: at a maximum point x with e = ∇f(x)/|∇f(x)|, |∇f(x)|ξ − C_fξ² ≤ f(x+ξe) − f(x) ≤ ξ − ξ^{3/2} for ξ ≤ δ. The supremum is attained for θ(t) (periodicity, resp. decay at infinity; in case (R), θ ∈ C([0,∞);H^s) for all s). Hence ‖∇θ(t)‖_∞ ≤ 1 − 2ε for t in a neighbourhood of t₁, and there the strict inequality holds for 0 < |x−y| ≤ r₁ for some r₁ > 0. It also holds for |x−y| ≥ r₂ if ω(r₂) > 2‖θ₀‖_∞. So there are t_n → t₁, t_n ≥ t₁, and x_n, y_n with r₁ ≤ |x_n−y_n| ≤ r₂ and |θ(x_n,t_n) − θ(y_n,t_n)| ≥ ω(|x_n−y_n|) ≥ ω(r₁) > 0. The points can be taken in a compact set: by periodicity in case (T); in case (R) because θ(x,t) → 0 as |x| → ∞ uniformly for t in compact sets. A limit point gives equality at time t₁, so t₁ > 0, and after exchanging x and y there are x ≠ y with θ(x,t₁) − θ(y,t₁) = ω(ξ), ξ = |x−y|, while θ(x,t) − θ(y,t) < ω(ξ) for t < t₁. Therefore

  (2.1) ∂_t[θ(x,t) − θ(y,t)]_{t=t₁} ≥ 0.

*Step 2 (computation).* All functions are at time t₁. ξ ≠ δ: the function s ↦ θ(y+s(x−y)/ξ) − θ(y) − ω(s) has a maximum at s = ξ, which is impossible at a point where ω' jumps down. So ω is differentiable at ξ. The function z ↦ θ(z) − θ(y) − ω(|z−y|) has a maximum at z = x and the analogous statement holds in y, hence ∇θ(x) = ∇θ(y) = ω'(ξ)(x−y)/ξ. Consequently, by Lemma 2.1(ii),

  (2.2) ∂_t[θ(x) − θ(y)] = −(u(x) − u(y))·∇θ(x) − 𝒟 ≤ |u(x) − u(y)|ω'(ξ) − 𝒟 ≤ −𝒟(1 − Aξω'(ξ)) + Aω'(ξ)[ω(ξ) + ξ∫_ξ^∞ ω(η)η^{−2}dη].

Since ξω'(ξ) ≤ δ for all ξ ≠ δ, if Aδ ≤ 1/2 the right side is ≤ −½𝒟 + Aω'(ξ)[…].

*Case ξ < δ.* ω(η) ≤ η, and ∫_δ^∞ ω(η)η^{−2}dη = ω(δ)/δ + γ/δ ≤ 2, so […] ≤ ξ(3 + log(δ/ξ)); and ω' ≤ 1. By concavity ω(ξ+2η) ≤ ω(ξ) + 2ηω'(ξ), and by Taylor's formula ω(ξ−2η) ≤ ω(ξ) − 2ηω'(ξ) − (3/2)η²ξ^{−1/2} for 0 < η < ξ/2 (ω''(s) = −(3/4)s^{−1/2} ≤ −(3/4)ξ^{−1/2} on (0,ξ)). So the first integral in Lemma 2.1(iii) gives 𝒟 ≥ (1/π)(ξ/2)(3/2)ξ^{−1/2} = (3/4π)ξ^{1/2}. As s^{1/2}(3 + log(1/s)) ≤ 3 for 0 < s ≤ 1, Aξ(3 + log(δ/ξ)) ≤ 3Aδ^{1/2}ξ^{1/2}, which is < (3/8π)ξ^{1/2} if δ is small. So (2.2) is negative.

*Case ξ > δ.* ω'(ξ) = γ/ξ, ξ∫_ξ^∞ω(η)η^{−2}dη = ω(ξ) + γ ≤ 2ω(ξ), so Aω'(ξ)[…] ≤ 3Aγω(ξ)/ξ. In the second integral of Lemma 2.1(iii), 2ω(ξ) − ω(2η+ξ) + ω(2η−ξ) ≥ 2ω(ξ) − ω(2ξ) = ω(ξ) − γ log 2 ≥ ½ω(ξ), so 𝒟 ≥ (1/π)·½ω(ξ)·(2/ξ) = ω(ξ)/(πξ). Hence (2.2) is ≤ (3Aγ − 1/(2π))ω(ξ)/ξ < 0 if γ is small.

In both cases (2.1) is contradicted. The bound ‖∇θ(t)‖_∞ ≤ B = Bω'(0) follows by letting y → x. ∎

**Proof of Theorem A.** Let ‖θ₀‖_∞ ≤ M, L = ‖∇θ₀‖_∞ > 0, a₀ = 2M/L, and choose B by Ba₀ = δe^{2M/γ}. Then ω(Ba₀) = ω(δ) + 2M > 2M. For ξ ≥ a₀, ω(Bξ) > 2M ≥ |θ₀(x) − θ₀(y)|; for 0 < ξ < a₀, ω(Bξ) ≥ (ξ/a₀)ω(Ba₀) > Lξ by concavity. So Proposition 2.2 applies:

  sup_t‖∇θ(t)‖_∞ ≤ B = (δ/(2M)) e^{2M/γ} ‖∇θ₀‖_∞.

For M ≥ 1 this gives G(M) ≤ (δ/2)e^{2M/γ}; for M < 1 use G(M) ≤ G(1). ∎

---

## 3. Theorem B⁺ on the torus

### 3.1 Symmetries and the datum

Let 𝒮 be the set of f ∈ C^∞(𝕋²) with

  (S1) f(−x) = f(x), (S2) f(x₁+π, x₂) = f(x₁, x₂), (S3) f(x₁, π−x₂) = −f(x₁, x₂).

*𝒮 is invariant under (1.1).* Λ^{±1} commute with isometries of 𝕋², and with ψ = Λ^{−1}Θ, u = (−∂₂ψ, ∂₁ψ), the nonlinear term is the Poisson bracket u·∇Θ = {ψ,Θ} = ∂₁ψ∂₂Θ − ∂₂ψ∂₁Θ. For an isometry R with linear part of determinant ε = ±1, {ψ∘R, Θ∘R} = ε{ψ,Θ}∘R. So with Θ also Θ∘R solves (1.1) if ε = 1, and −Θ∘R solves (1.1) if ε = −1. Apply this to x ↦ −x, x ↦ (x₁+π,x₂) and x ↦ (x₁,π−x₂) and use uniqueness.

By (S3) functions in 𝒮 have mean zero. By (S2) their Fourier modes k = (k₁,k₂) have k₁ even; so the only modes with |k| = 1 are (0,±1), all others have |k| ≥ 2, and by (S1) the part with |k| = 1 is a multiple of cos x₂.

*Datum.* Let χ ∈ C_c^∞(ℝ) be even, 0 ≤ χ ≤ 1, χ = 1 on [−1/2,1/2], supp χ ⊂ [−1,1]. Let 0 < ρ ≤ 1/20 be an absolute constant, fixed in 3.4, and

  Θ₀(x) = cos x₂ · (1 − q(x₁)), q(x₁) = Σ_{j∈ℤ} χ((x₁−πj)/ρ).

Then Θ₀ ∈ 𝒮, |Θ₀| ≤ 1, ‖∇Θ₀‖_∞ ≤ C₀, and

  (3.1) Θ₀ = 0 if |x₁−πj| ≤ ρ/2 for some j ∈ ℤ; Θ₀ = cos x₂ if |x₁−πj| ≥ ρ for all j ∈ ℤ;

  (3.2) ‖cos x₂ − Θ₀‖²_{L²(𝕋²)} = ∫q²cos²x₂ ≤ 4πρ.

Let Θ be the solution of (1.1) with this datum, ψ = Λ^{−1}Θ. Then Θ(t), ψ(t) ∈ 𝒮 for all t, and ‖Θ(t)‖_∞ ≤ 1.

### 3.2 Stability for all times

Write Θ(t) = A(t)cos x₂ + Θ^⊥(t), Θ^⊥ in the span of the modes |k| ≥ 2. Let I = ‖Θ‖²_{L²}, H = ⟨Θ,Λ^{−1}Θ⟩, E = I − H. Since ⟨{ψ,Θ},Θ⟩ = ⟨{ψ,Θ},ψ⟩ = 0,

  I' = −2κ⟨Θ,ΛΘ⟩ ≤ 0, H' = −2κI, E' = −2κ(⟨Θ,ΛΘ⟩ − ⟨Θ,Θ⟩) ≤ 0 (all |k| ≥ 1).

1 − 1/|k| is 0 for |k| = 1 and lies in [1/2,1] for |k| ≥ 2, so for all t ≥ 0

  (3.3) ‖Θ^⊥(t)‖²_{L²} ≤ 2E(t) ≤ 2E(0) ≤ 2‖Θ₀^⊥‖²_{L²} ≤ 2‖cos x₂ − Θ₀‖²_{L²} ≤ 8πρ.

*Lower bound for A.* A(0) = 1 − (2π²)^{−1}∫q cos²x₂ ≥ 1 − 2ρ/π, I(0) ≤ 2π², and

  2π²A(t)² + ½‖Θ^⊥(t)‖²_{L²} ≥ H(t) ≥ H(0) − 2κtI(0) ≥ 2π²A(0)² − 4π²κt,

so A(t)² ≥ 1 − 6ρ/π − 2κt ≥ 0.8 for κt ≤ 1/20. By continuity A(t) > 0, i.e. A(t) ≥ 0.89. Also |A(t)| ≤ 1 because 2π²A(t)² ≤ I(0), so ‖Θ^⊥(t)‖_∞ ≤ 2.

*The stream function at O = (0,0).* By 1.3, ‖Λ^{−1}Θ^⊥‖_∞ ≤ C‖Θ^⊥‖_{L⁴} ≤ C‖Θ^⊥‖_{L²}^{1/2}‖Θ^⊥‖_∞^{1/2} ≤ Cρ^{1/4}. As Λ^{−1}cos x₂ = cos x₂, for ρ small

  (3.4) ψ(O,t) ≥ 0.8 whenever κt ≤ 1/20.

### 3.3 Invariant strip, stagnation points, and the winding identity

Let S = {x ∈ 𝕋² : |x₂| ≤ π/2}. By (S3) ψ = 0 on {x₂ = π/2} and on {x₂ = −π/2} (−π/2 ≡ π − (−π/2) mod 2π). Hence u₂ = ∂₁ψ = 0 there and the flow Φ_t of u maps S onto itself; it preserves Lebesgue measure. By (S1), u(−x,t) = −u(x,t); with (S2), u vanishes for all times at O = (0,0), at P₁ = (π/2,0) and at P₂ = (3π/2,0). These points are fixed by Φ_t.

Let z = x₁ + ix₂ and

  g(x) = log|2 sin(z/2)|, α(x) = arg sin(z/2).

g is 2π-periodic in x₁, harmonic on S∖{O}, g(x) = log|x| + O(|x|²) at O, and |∇g| ≤ C/|x|, ∇g ∈ L^{3/2}(S). When x₁ increases by 2π, sin(z/2) changes sign; so α is well defined on S∖{O} modulo π, and ∇α is a smooth single-valued field. By the Cauchy–Riemann equations for log sin(z/2), ∇α = ∇^⊥g.

For x ∈ S∖{O} (the trajectory never meets O) put

  Δ_tα(x) = ∫_0^t (u·∇α)(Φ_s(x),s) ds,

the total change of α along the trajectory.

**Lemma 3.1 (winding identity).** −∫_SΔ_Tα dx = 2π∫_0^Tψ(O,t)dt.

*Proof.* By Fubini (|u||∇α| ≤ ‖u‖_∞|∇g| ∈ L¹(S)) and measure preservation the left side is −∫_0^T∫_S u·∇α dx dt, and for each t

  ∫_S u·∇α dx = ∫_S∇^⊥ψ·∇^⊥g dx = ∫_S∇ψ·∇g dx = ∫_{∂S}ψ∂_ng dσ − lim_{ε→0}∫_{|x|=ε}ψ∂_rg dσ = 0 − 2πψ(O,t),

since g is harmonic, ψ = 0 on ∂S and ∂_rg = 1/r + O(r). ∎

(Check: for ψ = cos x₂, ∫_0^{2π}∂₂g dx₁ = π sgn x₂ and −∫_Su·∇α = ∫π|sin x₂|dx₂ = 2π.)

### 3.4 A region between the slits is wound at least cT times

Let N₁ = {ρ ≤ x₁ ≤ π−ρ, |x₂| ≤ π/2−ρ} and N₂ = N₁ + (π,0). Put 2v := sin ρ. By (3.1)

  (3.5) Θ₀ ≥ cos(π/2−ρ) = 2v on N₁∪N₂.

The set B = S∖(N₁∪N₂) has measure 2π² − 2(π−2ρ)² ≤ 8πρ. By Hölder's inequality (1/4 + 2/3 + 1/12 = 1), measure preservation, and ‖u(s)‖_{L⁴} ≤ C‖Θ(s)‖_{L⁴} ≤ C,

  ∫_B|Δ_Tα|dx ≤ ∫_0^T∫_{Φ_s(B)}|u||∇g|dx ds ≤ T sup_s‖u(s)‖_{L⁴}‖∇g‖_{L^{3/2}(S)}|B|^{1/12} ≤ C₁Tρ^{1/12}.

**Now fix the absolute constant ρ** so small that (3.4) holds and C₁ρ^{1/12} ≤ 0.6π. For κT ≤ 1/20, Lemma 3.1 and (3.4) give −∫_SΔ_Tα dx ≥ 1.6πT, hence ∫_{N₁∪N₂}(−Δ_Tα)dx ≥ πT. As |N₁∪N₂| ≤ 2π², there is

  (3.6) x* ∈ N₁∪N₂ with Δ_Tα(x*) ≤ −T/(2π).

Let N be the one of N₁, N₂ that contains x*, and P ∈ {P₁,P₂} the stagnation point in N. Then Δ_Tα(P) = 0.

### 3.5 Oscillation on the vertical segment through O

Let L = ({0}×[−π/2,π/2])∖{O} = L⁺ ∪ L⁻ (upper and lower half). By (3.1), Θ₀ = 0 on L.

Since Re sin(z/2) = sin(x₁/2)cosh(x₂/2), α ≡ π/2 (mod π) exactly on L, and on S∖(L∪{O}) = (0,2π)×[−π/2,π/2] there is a continuous branch α₀ of α with values in (−π/2,π/2); α₀(P) = 0.

*The covering.* Let X̂ = {(x,a) : x ∈ S∖{O}, a ∈ ℝ, a ≡ α(x) mod π}, a covering of S∖{O}; the function a is continuous on X̂. For m ∈ ℤ let

  ℓ_m = {a = π/2 + πm} (it projects homeomorphically onto L), E_m = {−π/2 + πm < a < π/2 + πm}.

X̂ is the disjoint union of all ℓ_m and E_m. The flow lifts to homeomorphisms Φ̂_t(x,a) = (Φ_t(x), a + Δ_tα(x)) of X̂. Let N̂_m = {(x, α₀(x)+πm) : x ∈ N} ⊂ E_m; it is connected.

*Crossings.* The connected set Φ̂_T(N̂_m) contains (P, πm), and by (3.6) a point with a ≤ π/2 + πm − T/(2π). So the function a takes on it the value π/2 if 1 ≤ m ≤ J := ⌊T/(2π²)⌋. Hence for m = 1, …, J there is ẑ_m ∈ Φ̂_T(N̂_m) ∩ ℓ_0; let z_m ∈ L be its projection. The sets Φ̂_T(N̂_m) are pairwise disjoint, so the z_m are distinct.

*Separation.* Let m < m' and let z_m, z_{m'} lie on the same half L^±. The segment between them lifts to a segment in ℓ_0 from ẑ_m to ẑ_{m'}. The function b = a∘Φ̂_T^{−1} is continuous on X̂, b(ẑ_m) ∈ (−π/2+πm, π/2+πm) and b(ẑ_{m'}) ∈ (−π/2+πm', π/2+πm'). So b takes the value π/2 + πm between them: there is y on L^± between z_m and z_{m'} with y = Φ_T(x'), x' ∈ L.

*Consequence.* Suppose |Θ(Φ_T(x),T) − Θ₀(x)| ≤ e* ≤ v/2 for all x. Then Θ(z_m,T) ≥ 2v − v/2 = 3v/2 by (3.5) and Θ(y,T) ≤ v/2, because Θ₀(x') = 0. At least J/2 of the points z_1,…,z_J lie on the same half L^±, a segment of length π/2; between two neighbours of them there is such a y. So the variation of Θ(0,·,T) over this segment is at least v(J/2 − 1), and

  (3.7) ‖∇Θ(T)‖_∞ ≥ (2v/π)(J/2 − 1) ≥ c₁T for T ≥ T₀, c₁ = v/(4π³), T₀ = 12π².

### 3.6 Conclusion

For T ≥ T₀ let κ = c₂/(T²log T). Either ‖∇Θ(t)‖_∞ > T for some t ∈ [0,T], or Lemma 1.1 applies with G = T, δ = T^{−10} and gives

  e* ≤ C(κT²log T + T^{−2}) ≤ C(c₂ + T^{−2}) ≤ v/2

if c₂ is a small absolute constant and T ≥ T₁. (Then also κT ≤ 1/20.) In the second case (3.7) holds. So:

**Proposition 3.2.** There are absolute constants c₂, c₃ > 0 and T₁ such that for T ≥ T₁ and κ = c₂/(T²log T) the solution of (1.1) with the datum of 3.1 satisfies sup_{0≤t≤T}‖∇Θ(t)‖_∞ ≥ c₃T‖∇Θ₀‖_∞.

**Proof of Theorem B⁺ on 𝕋².** θ₀ = κ^{−1}Θ₀ has ‖θ₀‖_∞ ≤ 1/κ = T²log T/c₂. This is a continuous increasing function of T ≥ T₁ with limit ∞. Given M ≥ M₀ choose T with T²log T = c₂M. Then log T ≤ log M, so T ≥ (c₂M/log M)^{1/2}, and by 1.1 G_𝕋(M) ≥ c₃T ≥ c(M/log M)^{1/2}. ∎

*Remark (κ = 0).* If e* = 0 the argument needs no upper bound for the gradient: for the fixed datum of 3.1 the inviscid solution satisfies ‖∇Θ(T)‖_∞ ≥ c₁T for all T ≥ T₀ as long as it is smooth on [0,T]. This is the known linear growth for the inviscid equation, see §8.

---

## 4. The plane: G_ℝ(M) dominates the torus ratios

**Proposition 4.1.** Let θ be the solution of the critical equation on 𝕋² with datum θ₀ ∈ C^∞(𝕋²), ∫θ₀ = 0, θ₀ ≢ 0, ‖θ₀‖_∞ ≤ M. Then sup_{t≥0}‖∇θ(t)‖_∞ ≤ G_ℝ(M)‖∇θ₀‖_∞.

Since the data in §3 have mean zero, Propositions 3.2 and 4.1 give Theorem B⁺ on ℝ². (Also G_𝕋(M) ≤ G_ℝ(2M) for all M > 0: subtract the mean, which does not change u, Λθ and ∇θ.)

*Proof.* Fix T' > 0. C' denotes constants depending on θ₀ and T' only.

*Step 1 (amplitude family).* For s ∈ [0,1] let Θ(·,t;s) be the periodic solution of the critical equation with datum sθ₀. For every N,

  (4.1) sup_{s∈[0,1], t≤T'}‖Θ(·,t;s)‖_{H^N} ≤ C'_N, ‖Θ(·,t;s) − Θ(·,t;s')‖_{H^N} ≤ C'_N|s−s'| (t ≤ T').

Let N ≥ 3. d = Θ(s') − Θ(s) solves d_t + (u[Θ(s)] + u[d])·∇d + u[d]·∇Θ(s) + Λd = 0. The standard commutator and product estimates in H^N(𝕋²) give (d/dt)‖d‖_{H^N} ≤ C_N(‖Θ(s)‖_{H^{N+1}} + ‖d‖_{H^N})‖d‖_{H^N}. For fixed s, sup_{t≤T'}‖Θ(s)‖_{H^{N+1}} < ∞ by smoothness, so for |s'−s| small (depending on s) ‖d(t)‖_{H^N} ≤ 1 on [0,T']. Thus the first bound in (4.1) holds locally uniformly in s, hence uniformly by compactness of [0,1]. Using it with N+1 in the differential inequality (‖d‖_{H^N} ≤ 2C'_N) gives the second bound.

Write Θ(x,t;s) = Σ_{k≠0}c_k(t,s)e^{ik·x}. By (4.1), |c_k(t,s) − c_k(t,s')| ≤ C'(1+|k|)^{−4}|s−s'|, and c_k(t,0) = 0.

*Step 2 (cut-off with small Dirichlet energy).* Let g ∈ C^∞(ℝ), 0 ≤ g ≤ 1, g = 1 on (−∞,1], g = 0 on [2,∞), and χ_R(x) = g(log|x|/log R), R ≥ 3. Then χ_R ∈ C_c^∞(ℝ²), χ_R = 1 on B(0,R), ‖∇χ_R‖_∞ ≤ C/(R log R), and ‖∇χ_R‖²_{L²(ℝ²)} ≤ C(log R)^{−2}∫_R^{R²}dr/r = C/log R → 0.

*Step 3 (approximate solution).* Multiplying θ by χ_R is not enough, because the equation is nonlinear in the amplitude; instead let a(x,t) = Θ(x,t;χ_R(x)) = Σ_k g_k(x,t)e^{ik·x}, g_k(x,t) = c_k(t,χ_R(x)). The g_k are Lipschitz with compact support and ‖∇g_k(t)‖_{L²} ≤ C'(1+|k|)^{−4}‖∇χ_R‖_{L²}. Let m be a symbol with |m(ξ+k) − m(k)| ≤ 2|ξ| for all ξ ∈ ℝ², k ∈ ℤ²∖{0}. By Plancherel, m(D)(g_ke^{ik·x}) = m(k)g_ke^{ik·x} + r_k with ‖r_k‖_{L²(ℝ²)} ≤ 2‖∇g_k‖_{L²}. This applies to m(ξ) = |ξ| and to m(ξ) = iξ^⊥/|ξ| (because |v/|v| − k/|k|| ≤ 2|v−k|/|k|). Summing over k,

  Λa = (ΛΘ)(x,t;χ_R(x)) + r₁, u[a] = u[Θ](x,t;χ_R(x)) + r₂, ∇a = (∇Θ)(x,t;χ_R(x)) + r₃,

where r₃ = (∂_sΘ)∇χ_R, and ‖r_i(t)‖_{L²(ℝ²)} ≤ C'‖∇χ_R‖_{L²}. For fixed x the number s = χ_R(x) does not depend on t, so ∂_ta = −(u[Θ]·∇Θ)(x,t;χ_R(x)) − (ΛΘ)(x,t;χ_R(x)). Hence

  F := ∂_ta + u[a]·∇a + Λa = r₂·∇a + u[Θ](x,t;χ_R(x))·r₃ + r₁, ‖F(t)‖_{L²(ℝ²)} ≤ C'‖∇χ_R‖_{L²}, t ≤ T',

because ∇a and u[Θ] are bounded by C'.

*Step 4 (comparison).* Let θ^R be the solution on ℝ² with datum χ_Rθ₀ ∈ C_c^∞(ℝ²) ⊂ 𝒮(ℝ²). Since a(·,0) = χ_Rθ₀, v = θ^R − a satisfies v(0) = 0 and v_t + u[θ^R]·∇v + u[v]·∇a + Λv = −F. Pairing with v in L²(ℝ²) (u[θ^R] is bounded and divergence free, ⟨v,Λv⟩ ≥ 0, ‖u[v]‖_{L²} = ‖v‖_{L²}): (d/dt)‖v‖_{L²} ≤ ‖∇a‖_∞‖v‖_{L²} + ‖F‖_{L²}. So sup_{t≤T'}‖v(t)‖_{L²} ≤ C'‖∇χ_R‖_{L²} → 0 as R → ∞.

*Step 5.* On B(0,R), a(x,t) = Θ(x,t;1) = θ(x,t). So θ^R(t) → θ(t) in L²(B(0,10)) for every t ≤ T', and a.e. along a subsequence. As ‖χ_Rθ₀‖_∞ ≤ M, θ^R(t) is Lipschitz with constant G_ℝ(M)‖∇(χ_Rθ₀)‖_∞ ≤ G_ℝ(M)(‖∇θ₀‖_∞ + M‖∇χ_R‖_∞). Passing to the limit, θ(t) is Lipschitz on B(0,10), which contains a period cell in its interior, with constant G_ℝ(M)‖∇θ₀‖_∞. T' was arbitrary. ∎

---

## 5. A second, independent proof of Theorem B (exponent 1/4 instead of 1/2)

This proof uses thin shallow slits near the line of maxima and typical particles only; it uses neither the winding identity nor a covering space. It is included as a cross-check of the main claim. "w small" means 0 < w ≤ w₀, w₀ absolute.

**5.1 Datum.** With χ as in 3.1 let p(x) = 10w² Σ_jχ((x₁−πj)/w²)·Σ_lχ((x₂−2πl)/(10w)), m_p = (2π)^{−2}∫_{𝕋²}p, Θ₀ = cos x₂ − p + m_p. Then 0 ≤ p ≤ 10w², |supp p| ≤ 80w³, ‖p‖²_{L²} ≤ 8000w⁷, 0 ≤ m_p ≤ 21w⁵, ‖Θ₀‖_∞ ≤ 2, ‖∇Θ₀‖_∞ ≤ C₀, ∫Θ₀ = 0, and

  (5.1) Θ₀(πj,x₂) ≤ 1 − 10w² + m_p for all j ∈ ℤ, x₂ ∈ ℝ

(for |x₂| ≤ 5w mod 2π, p = 10w² there; for 5w ≤ |x₂| ≤ π, cos x₂ ≤ cos 5w ≤ 1 − 10w²). Θ₀ satisfies (S1) and (S2). Let Θ be the solution of (1.1), κ ≤ w⁴, T = 20/w.

**5.2 Stability.** (S1), (S2) and mean zero suffice for the decomposition Θ = A cos x₂ + Θ^⊥ and for the monotonicity of E in 3.2. So ‖Θ^⊥(t)‖²_{L²} ≤ 2‖p‖² ≤ C₄w⁷ for all t; A(0) ∈ [1−41w⁵, 1], 2π²A(t)² ≤ I(0) ≤ 2π²A(0)² + ‖p‖², 2π²A(t)² ≥ 2π²A(0)² − 8π²κt − ‖p‖², hence |A(t) − 1| ≤ 100w³ for t ≤ T. The velocity is u = A(t)(sin x₂,0) + u^⊥, ‖u^⊥(t)‖_{L²} = ‖Θ^⊥(t)‖_{L²} ≤ Cw^{7/2}.

**5.3 Alternative.** If ‖∇Θ(t)‖_∞ > 1/w for some t ≤ T we are done. Otherwise, by Morrey, for ρ' = w³: ‖u^⊥‖_∞ ≤ ρ'^{−1}‖u^⊥‖_{L²} + Cρ'^{1/2}‖∇u^⊥‖_{L⁴} ≤ C(w^{1/2} + w^{3/2}w^{−1}) ≤ V := C₅w^{1/2}; and by Lemma 1.1 with G = 1/w, δ = w^{20}, |Θ(Φ_t(x),t) − Θ₀(x)| ≤ e* := C(κw^{−2}log(1/w) + w⁶) for t ≤ T. Fix κ = c₆w⁴/log(1/w), so that e* ≤ 0.004w².

**5.4 Particles with x₂ ∈ [w/2,w].** Let h(t) be the second coordinate of the lifted trajectory and J₊ the set of x with x₂ ∈ [w/2,w] for which h leaves (0.4w,1.1w) before time T. *Then |J₊| ≤ Cw^{3/2}.* Let x ∈ J₊∖supp p and t₁ the first exit time. As |h'| ≤ V (the shear is horizontal), t₁ ≥ 0.1w/V, and on [t₁−0.05w/V, t₁] we have h ∈ [0.35w,0.45w]∪[1.05w,1.15w], so |h−x₂| ≥ 0.05w, h+x₂ ≥ 0.85w and |cos h − cos x₂| = 2 sin((h+x₂)/2) sin(|h−x₂|/2) ≥ 0.02w². From A(t)cos h + Θ^⊥(Φ_t(x),t) = cos x₂ + m_p + O(e*) we get |Θ^⊥(Φ_t(x),t)| ≥ 0.02w² − 100w³ − 21w⁵ − 0.004w² ≥ 0.01w² on this time interval. Integrating the square over t and x, |J₊∖supp p|·(0.05w/V)·10^{−4}w⁴ ≤ ∫_0^T‖Θ^⊥(t)‖²_{L²}dt ≤ Cw⁶, so |J₊∖supp p| ≤ CwV. (Crossings from height w to −w, which are invisible for the function cos x₂, are excluded for most particles by this argument, because a crossing takes time ≥ cw/V.)

For x ∉ J₊, A sin h ≥ 0.39w, so the first coordinate increases during [0,T] by at least 7.8 − Z(x), ‖Z‖_{L²} ≤ ∫_0^T‖u^⊥‖_{L²}dt ≤ Cw^{5/2}. So for a set 𝒯 of measure ≥ πw(1−Cw^{1/2}) of points with x₂ ∈ [w/2,w] the trajectory stays in heights (0.4w,1.1w) and moves to the right by at least 6. By oddness of u, −𝒯 stays in heights −(0.4w,1.1w) and moves to the left by at least 6.

**5.5 A good vertical line.** Φ_T(𝒯) lies in a strip of width 0.7w, so {y₁ = b} meets it for b in a set of measure ≥ πw(1−Cw^{1/2})/(0.7w) ≥ 4.4; the same for Φ_T(−𝒯); both happen for b in a set of measure ≥ 8.8 − 2π > 2.5. Let 𝓑 = {|y₂| ≤ 1.1w, Θ(y,T) < 1−2w²}. There A(T)cos y₂ ≥ 1−0.7w², so |Θ^⊥| ≥ w² on 𝓑 and |𝓑| ≤ C₄w³; so for b outside a set of measure 1 the section 𝓑_b has length ≤ C₇w³. Choose b with all three properties.

**5.6 Crossing.** Let Ψ be the lift of Φ_T to ℝ². There are y^± = (b,y₂^±), y₂⁺ ∈ (0.4w,1.1w), y₂⁻ ∈ −(0.4w,1.1w), with (Ψ^{−1}(y⁺))₁ ≤ b−6 and (Ψ^{−1}(y⁻))₁ ≥ b+6. By continuity there is y* on the segment [y⁻,y⁺] with (Ψ^{−1}(y*))₁ ∈ πℤ. By (5.1), Θ(y*,T) ≤ 1 − 10w² + m_p + e* ≤ 1 − 9w². By the bound for 𝓑_b there is y** on the same line with |y**−y*| ≤ 2C₇w³ and Θ(y**,T) ≥ 1−2w². So ‖∇Θ(T)‖_∞ ≥ 7w²/(2C₇w³) = c/w. With M ~ 1/κ ~ w^{−4}log(1/w) this gives G_𝕋(M) ≥ c(M/log M)^{1/4}. ∎

---

## 6. Tests of the statement

- *Not trivial from above:* Theorem A shows G(M) < ∞ for each M, so Theorem B is a statement about unbounded growth in M, not about G = ∞.
- *Not trivial from below:* for shear flows f(x₂) and for radial data the ratio is 1. The growth needs the shear and the slits.
- *Normalisation:* M bounds ‖θ₀‖_∞ and the ratio is scale invariant; in §3, ‖∇θ₀‖_∞ ≤ C₀κ^{−1} and ‖θ₀‖_∞ ≤ κ^{−1} are comparable, and later the gradient is ≥ c₁Tκ^{−1}.
- *Where the viscosity enters §3:* κT ≤ 1/20 in 3.2, and κT²log T ≤ c₂ in 3.6. The second condition is the binding one. It is natural for linear winding: after time T the filaments have width ~ 1/T and are dissipated at rate κT.
- *Numerical sanity check* (`code_blind_A/slit_winding.py`, one process, 256² modes; not part of the proof): for the datum of 3.1 with wide slits the identity of Lemma 3.1 (in the form −(2π)^{−1}∫_Su·∇α dx = ψ(O,t)) holds along the computed nonlinear solution up to an absolute error ≤ 2.5·10^{−4} for t ≤ 10.5 and ≤ 5·10^{−4} at t ≈ 12, when the filaments reach the grid scale (ψ(O,t) lies between 0.2 and 0.52); ‖Θ^⊥(t)‖² stays below the bound (3.3), u(O,t) = 0 and u₂ = 0 on ∂S up to rounding, and the gradient grows from 3.3 to 18 at t ≈ 12 (κ = 2·10^{−4}). `code_blind_A/sqg_slits.py` treats shallow slits as in §5: there the gradient grows about linearly, from 1.0 to 3.1 at t ≈ 14, before the grid is exhausted. The outputs are in `code_blind_A/runs.txt`.

## 7. Corrections to the statements

- Theorems A and B are correct as stated; no correction is needed.
- Theorem B is far from optimal: (log M)^a can be replaced by (M/log M)^{1/2}. The sentence "No polynomial or exponential lower bound is claimed" is only a restriction of the claim; a polynomial lower bound is true.
- The list "What is known" can be sharpened: the bound G_ℝ(M) ≤ Ce^{CM} is a published theorem (Miao–Xue, see §8), older than the weaker bound quoted there.

## 8. Literature

*Theorem A.*
- C. Miao, L. Xue, *Global well-posedness for a modified critical dissipative quasi-geostrophic equation*, J. Differential Equations 252 (2012), 792–818; arXiv:0901.1368v6, **Theorem 1.1**: for ν > 0, α ∈ ]0,2[, θ₀ ∈ H^m(ℝ²), m > 2, the equation θ_t + u·∇θ + ν|D|^αθ = 0, u = |D|^{α−1}R^⊥θ has a unique global solution and sup_t‖∇θ(t)‖_∞ ≤ C‖∇θ₀‖_∞exp(C‖θ₀‖_∞), C depending on α, ν only. For α = ν = 1 this is the critical SQG equation (up to the sign convention θ ↦ −θ) and an exact match of Theorem A on ℝ²; Remark 1.1 there points out the case α = 1. (I read version v6. In the versions v1–v5 Theorem 1.1 is restricted to α < 1 or does not contain this bound.)
- For 𝕋²: it follows from the ℝ² statement by Proposition 4.1 (G_𝕋(M) ≤ G_ℝ(2M)). It is also implied by the proof of Theorem 1.1 in M. Dabkowski, A. Kiselev, L. Silvestre, V. Vicol, *Global well-posedness of slightly supercritical active scalar equations*, arXiv:1203.6302, Section 3, with m(r) = C/r: the moduli ω_B constructed there have ω_B' = c/ξ for ξ ≥ δ(B) ~ 1/B. The improved velocity estimate goes back to A. Kiselev, *Nonlocal maximum principles for active scalars*, arXiv:1009.0542, Lemma 5.2. §2 above is self-contained and treats both domains.
- Kiselev–Nazarov–Volberg (double exponential, 𝕋²; they write that they do not know how sharp it is) and Choi, arXiv:2112.06416, Main Theorem 2 (exp(C_γM^γ), γ > 1, ℝ²) are weaker, as stated in the task.

*Theorem B.*
- I found no published lower bound for G_𝕋 or G_ℝ, i.e. for the critical dissipative equation in terms of ‖θ₀‖_∞.
- Inviscid equation: T. Drivas, T. Elgindi, I.-J. Jeong, *Twisting in Hamiltonian flows and perfect fluids*, Invent. Math. 238 (2024), arXiv:2305.09582, Theorem 3.10, and in the correction appended to the arXiv version Theorem A.9: smooth data L²-close to sin x₂ whose solutions blow up or satisfy ‖∇ω(t)‖_{L¹} ≥ ct. The idea to compute the total winding around a symmetry point from the stream function is theirs (Theorem A.8 there); §3 uses a version on the cylinder with an exact boundary-free identity, a quantitative topological step on one segment, and the viscous estimate of Lemma 1.1. The correction concerns particles that change sides across the shear; in §3 this problem does not arise because only the exact total winding is used, and in §5 it is treated in 5.4.
- S. He, A. Kiselev, *Small-scale creation for solutions of the SQG equation*, Duke Math. J. 170 (2021), 1027–1041: exponential growth of ‖∇²ω‖_∞ for the inviscid equation; A. Kiselev, F. Nazarov: arbitrarily large finite growth of high Sobolev norms.
- arXiv:2512.08816 (*Norm inflation for the critical SQG equation*): for the dissipative critical equation the ratio of H¹ norms can be made arbitrarily large for large data; no bound in terms of ‖θ₀‖_∞ is stated.
