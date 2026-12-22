Curated by Paata Ivanisvili

# Constructor A — growth of the gradient for the critical SQG equation: an explicit lower bound for G(M) on 𝕋² and ℝ² (problem N165)

Written 21 December 2026, from 21:37 PT; end time in MAIN_READY.txt.

**STATUS: Theorem B PROVED [claimed; hostile audit and blind reconstruction pending]; Theorem A is KNOWN, a complete proof is included for convenience.**
Theorem B: G_𝕋(M) ≥ c(log M)^a and G_ℝ(M) ≥ c(log M)^a for all large M, with absolute constants c, a > 0. So G is unbounded on the torus and on the plane, unconditionally and with an explicit rate. This removes two of the items listed as open on the sheet ("no explicit rate is known", "unbounded growth on ℝ²") and the condition in the third
("conditional on a corrected 2026 theorem"). Theorem A: G(M) ≤ Ce^{CM} on both domains. On ℝ² this is Theorem 1.1 of Miao–Xue (J. Differential Equations 252 (2012)) for α = 1; on 𝕋² it follows from the proof of Dabkowski–Kiselev–Silvestre–Vicol (Anal. PDE 7 (2014), Section 3); see Section 6. Not claimed: the true growth of G; any value of the constants (a is very small);
any polynomial lower bound; anything about singularities of the inviscid equation.

---

## 1. Claims

> **Setting.** θ_t + u·∇θ + Λθ = 0, u = ∇^⊥Λ^{−1}θ, Λ = (−Δ)^{1/2}, ∇^⊥ = (−∂₂,∂₁), θ(0) = θ₀, with (T) θ₀ ∈ C^∞(𝕋²), 𝕋² = (ℝ/2πℤ)², or (R) θ₀ ∈ 𝒮(ℝ²). G_𝕋(M), G_ℝ(M) := sup of sup_{t≥0}‖∇θ(t)‖_∞/‖∇θ₀‖_∞ over all non-constant θ₀ of the class with ‖θ₀‖_∞ ≤ M.
>
> **Theorem A (known).** There is an absolute constant C with G_𝕋(M) ≤ Ce^{CM}, G_ℝ(M) ≤ Ce^{CM} for all M > 0.
>
> **Theorem B.** There are absolute constants c > 0, a > 0, M₀ with G_𝕋(M) ≥ c(log M)^a and G_ℝ(M) ≥ c(log M)^a for all M ≥ M₀.
>
> **Proposition 3 (inviscid equation; the main step).** There are absolute constants C, c, a > 0, N₀ such that for every N ≥ N₀ there is Θ₀ (on 𝕋² or in C_c^∞(ℝ²)), odd in each variable, with ‖Θ₀‖_∞ ≤ 1, ‖∇Θ₀‖_∞ ≤ C, whose solution Θ of the inviscid equation Θ_t + u·∇Θ = 0 satisfies, for some T₁ ≤ CN^{−a},
> ‖∇Θ(T₁)‖_∞ = cN^a = max_{[0,T₁]}‖∇Θ(t)‖_∞ and ‖∇²Θ(T₁)‖_∞ ≤ e^{CN}.

**Claim ledger.**

| id | claim | tag | where |
|---|---|---|---|
| A | upper bound Ce^{CM}, 𝕋² and ℝ² | [known; proved here] | §3 |
| B | lower bound c(log M)^a, 𝕋² and ℝ² | [proved here; audit pending] | §§4, 5 |
| P3 | inviscid growth with explicit history | [proved here; audit pending] | §§4, 5.1, 5.2 |

**External input.** (W1) Global smooth solutions of the critical equation for data (T): Kiselev–Nazarov–Volberg, Invent. Math. 167 (2007), 445–453, Theorem (Section 1). (W2) Local theory: for θ₀ ∈ C^∞(𝕋²) or θ₀ ∈ 𝒮(ℝ²) and κ ≥ 0 the equation θ_t+u·∇θ+κΛθ = 0 has a unique maximal solution θ ∈ C([0,T*);H^s) for all s > 2, smooth in x with
time derivatives in all H^s, and ∫_0^{T*}‖∇θ(t)‖_∞dt = ∞ if T* < ∞: Constantin–Majda–Tabak, Nonlinearity 7 (1994), 1495–1533 (κ = 0); Choi, Nonlinearity 36 (2023), 2166–2192, Proposition 4 (κ > 0, ℝ²). (For κ = 0 the continuation criterion is re-derived in 5.2, after Lemma 4.) (W3) Maximum principle ‖θ(t)‖_∞ ≤ ‖θ₀‖_∞: Córdoba–Córdoba, Comm. Math. Phys. 249 (2004),
511–528. (W4) Commutator estimate of Kato–Ponce, Comm. Pure Appl. Math. 41 (1988), 891–907, Lemma X1: for s > 0, ‖J^s(fg)−fJ^sg‖_2 ≤ C_s(‖∇f‖_∞‖J^{s−1}g‖_2+‖J^sf‖_2‖g‖_∞), J = (1−Δ)^{1/2}; for even integers s it follows from the Leibniz rule and the Gagliardo–Nirenberg inequalities, on ℝ² and on 𝕋².
No theorem on ill-posedness or growth is used as a black box.

C, c denote absolute constants that may change from line to line.

---

## 2. Kernels

Functions on 𝕋² are regarded as 2π-periodic functions on ℝ². z^⊥ := (−z₂,z₁), K(z) := z^⊥/(2π|z|³): odd, homogeneous of degree −2, |K(z)| = 1/(2π|z|²), |∇K(z)| ≤ C|z|^{−3}. Let χ be a radial C^∞ function, 0 ≤ χ ≤ 1, χ = 1 for |z| ≤ 1, χ = 0 for |z| ≥ 2, and K_ρ^{in} := χ(·/ρ)K, K_ρ^{out} := (1−χ(·/ρ))K. Then K_ρ^{out}(z) = 0 for |z| ≤ ρ and |∇K_ρ^{out}(z)| ≤ C|z|^{−3}.
δ_hf(x) := f(x+h)−f(x).

**(2.1)** *Let θ be smooth and 2π-periodic (any period is allowed), or θ ∈ C^∞ ∩ H³(ℝ²), and u = ∇^⊥Λ^{−1}θ. For x, h ∈ ℝ², ρ > 0*
  δ_hu(x) = p.v.∫K_ρ^{in}(z)δ_hθ(x+z)dz + ∫[K_ρ^{out}(z−h)−K_ρ^{out}(z)]θ(x+z)dz, and ∫[K_ρ^{out}(z−h)−K_ρ^{out}(z)]dz = 0.
The second integrand is O(|z|^{−3}) at infinity, so the integral converges absolutely.
*Proof.* Since 1/(2π|z|) is the kernel of Λ^{−1} and K = −∇^⊥(1/(2π|z|)), the tempered distribution p.v. K satisfies ∫K(z)e^{ik·z}dz = ik^⊥/|k|, k ≠ 0, which is the symbol of ∇^⊥Λ^{−1}. For θ ∈ H³(ℝ²) this gives u(x) = p.v.∫K(z)θ(x+z)dz (absolutely convergent at infinity, as K ∈ L²(|z| > 1)), and (2.1) follows by a change of variables in the outer part. For periodic θ both sides
of (2.1) are continuous linear maps C³ → C⁰ that commute with translations; so it is enough to compare them on e^{ik·x}. The right side multiplies e^{ik·x} by (e^{ik·h}−1)m₁(k)+m₂(k), m₁(k) = p.v.∫K_ρ^{in}e^{ik·z}, m₂(k) = ∫[K_ρ^{out}(z−h)−K_ρ^{out}(z)]e^{ik·z}dz; both are continuous functions of k ∈ ℝ², and as distributions on ℝ²∖{0} their combination equals (e^{ik·h}−1)·ik^⊥/|k|. By
continuity this holds at every k ≠ 0. At k = 0: m₁(0) = 0 since K is odd, and m₂(0) = lim_R(∫_{B_R−h}−∫_{B_R})K_ρ^{out} = O(lim R|h|·R^{−2}) = 0; the left side vanishes for constants too. ∎

**(2.2)** For bounded f ∈ C^∞ with bounded derivatives, Λf(x) = (1/2π)p.v.∫(f(x)−f(x+z))|z|^{−3}dz (this agrees with the Fourier definition for the functions in (2.1)). From 2f(x)(f(x)−f(y)) = (f(x)²−f(y)²)+(f(x)−f(y))²:
  2fΛf = Λ(f²)+D(f), D(f)(x) := (1/2π)∫(f(x)−f(x+z))²|z|^{−3}dz. If f² has a maximum at x then Λ(f²)(x) ≥ 0.

---

## 3. Theorem A

### 3.1 The modulus
Let 0 < δ ≤ 1/9 and 0 < γ < δ/2 (absolute constants, to be chosen: first δ, then γ). Let
  ω(ξ) = ξ−ξ^{3/2} for 0 ≤ ξ ≤ δ, ω(ξ) = ω(δ)+γ log(ξ/δ) for ξ > δ.
ω is continuous, increasing, unbounded, ω′(0) = 1, ω″(0+) = −∞. It is concave: ω′(δ−) = 1−(3/2)δ^{1/2} ≥ 1/2 > γ/δ = ω′(δ+). Moreover ω(ξ) ≤ ξ, γ < δ/2 ≤ ω(δ), and for ϱ ≥ δ
  ∫_ϱ^∞ω(s)s^{−2}ds = (ω(ϱ)+γ)/ϱ, ∫_ϱ^∞ω(s)s^{−3}ds = (ω(ϱ)+γ/2)/(2ϱ²).  (3.1)
We say that f has the strict modulus ω if |f(x)−f(y)| < ω(|x−y|) for all x ≠ y.

**Proposition 1.** δ and γ can be chosen (absolute) such that the following holds. Let θ be a smooth solution of the critical equation on [0,T), periodic with an arbitrary period or with data (R) as in (W2). If θ₀ has the strict modulus ω, so has θ(·,t) for all t ∈ [0,T). In particular ‖∇θ(t)‖_∞ ≤ 1.

*Proof.* **Step 0 (first contact).** (a) If θ(·,t) has the modulus ω in the weak sense (≤), then ‖∇θ(t)‖_∞ < 1: the maximum of |∇θ(t)| is attained (periodicity, or ∇θ(t) → 0 at infinity since θ(t) ∈ H^s); at such a point x, with g = |∇θ(x)| and e the direction of ∇θ(x), gξ−½‖∇²θ‖_∞ξ² ≤ θ(x+ξe)−θ(x) ≤ ξ−ξ^{3/2} for ξ ≤ δ, so g ≤ 1−ξ^{1/2}+½‖∇²θ‖_∞ξ < 1 for small ξ.
(b) The set of times at which θ(·,t) has the strict modulus is relatively open. Let t* be such a time. By (a) and the continuity of ∇θ in time (uniform in x) there are ε, ξ₀ > 0 with |θ(x,t)−θ(y,t)| < ω(|x−y|) for |t−t*| < ε, 0 < |x−y| < ξ₀, because ω(ξ)/ξ → 1. If ω(|x−y|) > 2‖θ₀‖_∞ the inequality is trivial by (W3); this covers |x−y| ≥ ξ₁. For ξ₀ ≤ |x−y| ≤ ξ₁ the function ω(|x−y|)−|θ(x,t*)−θ(y,t*)| is
bounded below by a positive constant: in the periodic case by compactness; in the case (R) by compactness for |x| ≤ R, and for |x| > R because |θ(x,t*)|+|θ(y,t*)| < ω(ξ₀)/2 for R large. By uniform continuity in t the inequality persists for t near t*.
(c) So, if the strict modulus is lost at some time < T, there is a first such time t₁ > 0; θ(·,t) has the weak modulus ω for t ≤ t₁, and there are points a₀ ≠ b₀ with θ(a₀,t₁)−θ(b₀,t₁) = ω(ξ), ξ := |a₀−b₀|. We show that this is impossible. Write h := a₀−b₀.

**Step 1 (ξ ≤ δ; Kiselev–Nazarov–Volberg, Sections 2, 4, 5, 7).** Since θ(a₀,t)−θ(b₀,t) ≤ ω(ξ) for t ≤ t₁, its time derivative at t₁ is ≥ 0. All functions are taken at time t₁.
*Velocity.* |u(a₀)−u(b₀)| ≤ A₀(∫_0^ξω(η)η^{−1}dη+ξ∫_ξ^∞ω(η)η^{−2}dη) with an absolute A₀. Indeed use (2.1) at x = b₀ with ρ = 2ξ. As K_ρ^{in} has mean 0 on circles, the first term is ∫K_ρ^{in}(z)[(θ(a₀+z)−θ(a₀))−(θ(b₀+z)−θ(b₀))]dz, of modulus ≤ 2∫_0^{4ξ}ω(η)η^{−1}dη ≤ C∫_0^ξω(η)η^{−1}dη (by concavity ω(4ξ) ≤ 4ω(ξ) and ω(ξ) ≤ ∫_0^ξω(η)η^{−1}dη). In the second term replace θ(b₀+z) by
θ(b₀+z)−θ(b₀) and use |K_ρ^{out}(z−h)−K_ρ^{out}(z)| ≤ C|h||z|^{−3}1{|z| ≥ ρ/2} for |h| ≤ ρ/2 (mean value theorem; if z−λh lies in the support, |z−λh| ≥ ρ, then |z| ≥ ρ/2 and |z−λh| ≥ |z|/2); it is ≤ Cξ∫_ξ^∞ω(η)η^{−2}dη.
For ξ ≤ δ we have ω(η) ≤ η, so by (3.1) |u(a₀)−u(b₀)| ≤ A₀ξ(1+log(δ/ξ)+(ω(δ)+γ)/δ) ≤ A₀ξ(3+log(δ/ξ)).
*Flow term.* −(u·∇θ)(a₀)+(u·∇θ)(b₀) = lim_{τ↓0}τ^{−1}[θ(a₀−τu(a₀))−θ(b₀−τu(b₀))−ω(ξ)] ≤ lim τ^{−1}[ω(ξ+τ|u(a₀)−u(b₀)|)−ω(ξ)] ≤ |u(a₀)−u(b₀)|, because ω′ ≤ 1.
*Dissipation.* Let P_s be the Poisson kernel of e^{−sΛ} in ℝ² and p_s(η) = s/(π(s²+η²)) the one-dimensional one; ∫P_s(η,ν)dν = p_s(η). By translation and rotation let a₀ = (ξ/2,0), b₀ = (−ξ/2,0). Pairing (η,ν) with (−η,ν), and since P_s(ξ/2−η,ν) ≥ P_s(ξ/2+η,ν) for η > 0 and θ(η,ν)−θ(−η,ν) ≤ ω(2η),
P_sθ(a₀)−P_sθ(b₀) ≤ ∫_0^∞[p_s(ξ/2−η)−p_s(ξ/2+η)]ω(2η)dη = ∫_0^{ξ/2}p_s(η)[ω(ξ+2η)+ω(ξ−2η)]dη+∫_{ξ/2}^∞p_s(η)[ω(2η+ξ)−ω(2η−ξ)]dη. Subtract ω(ξ) = 2∫_0^∞p_s ω(ξ), divide by s, let s ↓ 0. The brackets ω(ξ+2η)+ω(ξ−2η)−2ω(ξ) and ω(2η+ξ)−ω(2η−ξ)−2ω(ξ) are ≤ 0 by concavity; so Fatou's lemma applies and we may drop the second one:
  −Λθ(a₀)+Λθ(b₀) ≤ π^{−1}∫_0^{ξ/2}[ω(ξ+2η)+ω(ξ−2η)−2ω(ξ)]η^{−2}dη ≤ π^{−1}ξω″(ξ−) = −(3/(4π))ξ^{1/2}.
In the last step: ω(ξ+2η) ≤ ω(ξ)+2ηω′(ξ−) by concavity, and ω(ξ−2η) ≤ ω(ξ)−2ηω′(ξ−)+2η²ω″(ξ−), as ω″ = −(3/4)s^{−1/2} is increasing on (0,ξ).
*Sum.* The time derivative is ≤ ξ^{1/2}[A₀ξ^{1/2}(3+log(δ/ξ))−3/(4π)]. The function ξ^{1/2}(3+log(δ/ξ)) is increasing on (0,δ], so the bracket is ≤ 3A₀δ^{1/2}−3/(4π) < 0 if δ is small. **Fix δ now** (absolute). This contradicts the lower bound 0.

**Step 2 (ξ > δ).** Let W(z,h′,t) := θ(z+h′,t)−θ(z,t). From the equation at z+h′ and at z,
  ∂_tW+u(z)·∇_zW+δ_{h′}u(z)·∇_{h′}W+Λ_zW = 0.
Multiply by 2W and use (2.2): ∂_tW²+u·∇_zW²+δ_{h′}u·∇_{h′}W²+Λ_z(W²)+D = 0, D = D(δ_{h′}θ)(z). For t ≤ t₁ and all z, h′ ≠ 0, W² ≤ ω(|h′|)², with equality at (b₀,h,t₁), and ω is differentiable at ξ > δ. Hence at this point ∂_tW² ≥ 0, ∇_zW² = 0, ∇_{h′}W² = 2ω(ξ)ω′(ξ)h/ξ, Λ_z(W²) ≥ 0, and so, with w := ω(ξ), f := δ_hθ(·,t₁), f(b₀) = w, D := D(f)(b₀), ω′(ξ) = γ/ξ:
  0 ≤ ∂_tW² ≤ 2wγξ^{−1}|δ_hu(b₀)|−D.  (3.2)
(i) *D ≥ c₁w²/ξ with an absolute c₁ > 0.* Let r = kξ, k ≥ 4, and g(z) := |z|^{−3}(1−χ(z/r)) ∈ L¹. Then D ≥ (1/2π)∫(w²−2wf(b₀+z))g(z)dz ≥ w²/(2r)−(w/π)|∫f(b₀+z)g(z)dz|, because ∫_{|z|≥2r}|z|^{−3}dz = π/r. Moving the difference to g and using ∫[g(z−h)−g(z)]dz = 0, ∫f(b₀+z)g(z)dz = ∫[g(z−h)−g(z)][θ(b₀+z)−θ(b₀)]dz. Since |∇g(z)| ≤ C|z|^{−4}1{|z| ≥ r} and |h| ≤ r/4, |g(z−h)−g(z)| ≤ Cξ|z|^{−4}1{|z| ≥ r/2}. So by (3.1)
with ϱ = r/2 = kξ/2 ≥ 2ξ > δ, where ω(ϱ) = w+γlog(k/2) and γ ≤ ω(δ) ≤ w,
  |∫f(b₀+z)g(z)dz| ≤ Cξ∫_{r/2}^∞ω(s)s^{−3}ds ≤ Cξ·w(2+log k)/(kξ)²·2.
Hence D ≥ (w²/(kξ))[1/2−C(2+log k)/k] ≥ w²/(4kξ) for a suitable absolute k; c₁ = 1/(4k). (c₁ does not depend on δ, γ.)
(ii) *|δ_hu(b₀)| ≤ C₂(ξD)^{1/2}+C₂w with an absolute C₂.* Use (2.1) at x = b₀ with ρ = 4ξ. In the first term replace f(b₀+z) by f(b₀+z)−f(b₀) (mean 0 on circles) and apply the Cauchy–Schwarz inequality: it is ≤ (∫_{|z|≤2ρ}|z|³|K|²dz)^{1/2}(2πD)^{1/2} ≤ C(ρD)^{1/2}. In the second term replace θ(b₀+z) by θ(b₀+z)−θ(b₀); it is ≤ Cξ∫_{2ξ}^∞ω(s)s^{−2}ds = Cξ(ω(2ξ)+γ)/(2ξ) ≤ Cw, since ω(2ξ) = w+γlog 2 and γ ≤ w.
(iii) Insert (ii) into (3.2): 2wγξ^{−1}C₂(ξD)^{1/2} ≤ D/2+2C₂²γ²w²/ξ. So 0 ≤ −D/2+(2C₂²γ²+2C₂γ)w²/ξ ≤ −(c₁/2−2C₂²γ²−2C₂γ)w²/ξ, which is < 0 if γ is small. **Fix γ now** (absolute; it also satisfies γ < δ/2). Contradiction. ∎

### 3.2 End of the proof
Let θ₀ be a non-constant datum of class (T) or (R), M := ‖θ₀‖_∞ > 0, L := ‖∇θ₀‖_∞ > 0. For B > 0 let ω_B(ξ) := ω(Bξ), θ_B(x,t) := θ(x/B,t/B). θ_B solves the same equation (with period 2πB in the case (T)), and θ has the strict modulus ω_B iff θ_B has the strict modulus ω. So by Proposition 1: *if θ₀ has the strict modulus ω_B then ‖∇θ(t)‖_∞ ≤ B on the whole interval of existence.* In the case (R) this and (W2) show again that the solution is global.
If ω(Bξ₀) > 2M for ξ₀ := 2M/L, then θ₀ has the strict modulus ω_B: for 0 < ξ ≤ ξ₀, by concavity ω_B(ξ) ≥ (ξ/ξ₀)ω_B(ξ₀) > Lξ ≥ |θ₀(x)−θ₀(y)|, |x−y| = ξ; for ξ ≥ ξ₀, ω_B(ξ) > 2M.
 – If M ≤ δ/4 take B = 2L: Bξ₀ = 4M ≤ δ and ω(4M) ≥ 4M(1−δ^{1/2}) ≥ (8/3)M > 2M.
 – If M > δ/4 take Bξ₀ = δe^{2M/γ}: ω(Bξ₀) = ω(δ)+2M > 2M, and B = δLe^{2M/γ}/(2M) ≤ 2Le^{2M/γ}.
In both cases sup_t‖∇θ(t)‖_∞/‖∇θ₀‖_∞ ≤ 2e^{2M/γ}, and 2e^{2M/γ} is increasing in M. This proves Theorem A. ∎

---

## 4. The velocity near a corner of odd–odd functions

**Sign convention for Sections 4 and 5.** We consider θ_t+v·∇θ+κΛθ = 0, κ ≥ 0, with
  v := −∇^⊥Λ^{−1}θ = (∂₂Λ^{−1}θ, −∂₁Λ^{−1}θ).
θ solves this equation iff −θ solves the equation with u. All norms are the same for θ and −θ, so G can be computed with v.

Q := (0,∞)². *Odd–odd* means odd in x₁ and odd in x₂. For an odd–odd bounded function θ and 0 < |x| ≤ 1/2 let
  J(x) = J[θ](x) := (6/π)∫_{y∈Q, 2|x|≤|y|≤1} y₁y₂|y|^{−5}θ(y)dy.

**Lemma 2.** There is an absolute constant C_* such that for every odd–odd θ ∈ C^∞ which is 2π-periodic in both variables or belongs to H³(ℝ²), with bounded derivatives, L := ‖∇θ‖_∞, m := ‖θ‖_∞, and every x with 0 < x₂ ≤ x₁, |x| ≤ 1/2:
  | v₁(x)/x₁ − J(x) | ≤ C_*(L+m), | v₂(x)/x₂ + J(x) | ≤ C_*(L+m)(1+log(x₁/x₂)).

*Proof.* **Representation.** Λ^{−1}θ is odd–odd, so v(0) = 0. Apply (2.1) at the point 0 with h = x (recall v = −u): the terms K_ρ^{in}(z)θ(z) and K_ρ^{out}(z)θ(z) are odd in z (θ(−z) = θ(z)), so they give 0 when integrated over discs, and
  v(x) = −lim_{R→∞} p.v.∫_{|y|<R}K(y−x)θ(y)dy.  (4.1)
With g(z) := z₂|z|^{−3}, g̃(z) := z₁|z|^{−3}: K(y−x) = (2π)^{−1}(x₂−y₂, y₁−x₁)|x−y|^{−3}, so v₁(x) = −(2π)^{−1}∫g(x−y)θ(y)dy and v₂(x) = (2π)^{−1}∫g̃(x−y)θ(y)dy (in the sense of (4.1)). Let ỹ = (−y₁,y₂), ȳ = (y₁,−y₂). Folding the integrals to Q,
  v₁(x) = −(2π)^{−1}∫_Q G₁(x,y)θ(y)dy, v₂(x) = (2π)^{−1}∫_Q G₂(x,y)θ(y)dy,
  G₁(x,y) = g(x−y)−g(x−ỹ)−g(x−ȳ)+g(x+y), and G₂ is the same expression with g̃.

**Far part, |y| ≥ 2|x|.** G₁ is odd in x₁ and even in x₂; G₂ is even in x₁ and odd in x₂. ∂₁g(z) = ∂₂g̃(z) = −3z₁z₂|z|^{−5}; evaluating at −y, −ỹ, −ȳ, y with the signs above gives ∂_{x₁}G₁(0,y) = ∂_{x₂}G₂(0,y) = −12y₁y₂|y|^{−5}. The functions ∂_{x₁}G₁(·,y) and ∂_{x₂}G₂(·,y) are even in both variables, so their gradients vanish at 0; third derivatives of g and g̃ are O(|z|^{−5}), |z| ≥ |y|/2 at all points used, and G₁ = 0 for x₁ = 0, G₂ = 0 for x₂ = 0. Hence
  |G₁(x,y)+12x₁y₁y₂|y|^{−5}| ≤ Cx₁|x|²|y|^{−5}, |G₂(x,y)+12x₂y₁y₂|y|^{−5}| ≤ Cx₂|x|²|y|^{−5}.  (4.2)
For y ∈ Q, |θ(y)| ≤ L min(y₁,y₂) ≤ L|y| (θ vanishes on the axes) and |θ(y)| ≤ m. The part 2|x| ≤ |y| ≤ 1 of v₁(x)/x₁ is therefore J(x)+O(∫_{|y|≥2|x|}|x|²|y|^{−5}L|y|dy) = J(x)+O(L), and that of v₂(x)/x₂ is −J(x)+O(L). The part |y| ≥ 1 is at most C∫_{|y|≥1}(|y|^{−3}+|x|²|y|^{−5})m dy ≤ Cm in both cases (in particular all integrals converge absolutely at infinity).

**Near part of v₁, |y| < 2|x|.** Unfold again: it is −(2π)^{−1}p.v.∫_{|y|<2|x|}g(x−y)θ(y)dy. On the disc B(x,|x|) ⊂ B(0,2|x|) subtract θ(x) (g is odd): this part is ≤ ∫_{B(x,|x|)}|x−y|^{−2}L|x−y|dy ≤ CL|x|. On the rest |x−y| ≥ |x| and |θ(y)| ≤ L|y|: ≤ C|x|^{−2}L|x|³. Since x₂ ≤ x₁, |x| ≤ √2x₁, and the near part of v₁/x₁ is O(L).

**Near part of v₂.** Fold only in y₂: it is (2π)^{−1}∫_{|y|<2|x|,y₂>0}[g̃(x−y)−g̃(x−ȳ)]θ(y)dy. Let d = |x−y| ≤ d̄ = |x−ȳ|; d̄²−d² = 4x₂y₂. Then
  |g̃(x−y)−g̃(x−ȳ)| = |x₁−y₁|·(d̄−d)(d̄²+d̄d+d²)/(d³d̄³) ≤ d·(4x₂y₂/d̄)·3d̄²/(d³d̄³) = 12x₂y₂/(d²d̄²).
 – On {|x−y| ≥ x₂/2}: |θ(y)| ≤ Ly₂ and y₂ ≤ d̄, so the integrand is ≤ 12x₂L/d², and x₂/2 ≤ d ≤ 3|x|. The contribution is ≤ Cx₂L log(6|x|/x₂) ≤ Cx₂L(1+log(x₁/x₂)).
 – On {|x−y| < x₂/2} (contained in {y₂ > 0, |y| < 2|x|}): p.v.∫g̃(x−y)θ(y)dy = ∫g̃(x−y)(θ(y)−θ(x))dy is ≤ L∫_{d<x₂/2}d^{−1}dy ≤ CLx₂; and |g̃(x−ȳ)| ≤ d̄^{−2} ≤ x₂^{−2}, |θ(y)| ≤ 2Lx₂ on a set of area ≤ x₂², which gives ≤ CLx₂.
So the near part of v₂/x₂ is ≤ CL(1+log(x₁/x₂)). ∎

*Check of the constant 6/π.* For θ = sin x₁ sin x₂, v = 2^{−1/2}(sin x₁cos x₂, −cos x₁sin x₂), so v₁/x₁ → 2^{−1/2} at 0. On the other hand y₁y₂|y|^{−5} = (1/3)∂₁∂₂|y|^{−1} has the Fourier transform −(2π/3)k₁k₂/|k|, whence ∫_Qy₁y₂|y|^{−5}sin y₁sin y₂dy = ¼·(2π/3)·2^{−1/2} and (6/π) times this is 2^{−1/2}. ✓

---

## 5. Theorem B

### 5.1 The inviscid solution with a chain of bubbles

**Data.** Fix φ ∈ C_c^∞(B(0,1/32)), 0 ≤ φ ≤ 1 = φ(0), φ ≥ 1/2 on B(0,1/64). λ_n := 4^{−n}, p_n := λ_n(1,1/4), Ω_n := closed disc of centre p_n and radius λ_n/32, ψ_n(x) := λ_nφ((x−p_n)/λ_n). For x ∈ Ω_n:
  (31/32)λ_n ≤ x₁ ≤ (33/32)λ_n, (7/32)λ_n ≤ x₂ ≤ (9/32)λ_n.  (5.1)
The Ω_n are pairwise disjoint and lie in Q. For α ∈ (0,1/4] and N ≥ 4 let θ₀ = θ₀^{(N)} be the odd–odd function which on Q (case ℝ²), respectively on (0,π)² (case 𝕋², then extended 2π-periodically), is
  θ₀ = Σ_{n=3}^N n^{−α}ψ_n.
Then ‖θ₀‖_∞ ≤ λ₃ = 1/64, ‖∇θ₀‖_∞ ≤ Λ_φ := ‖∇φ‖_∞, the support (in one period cell) has area ≤ 1, ‖θ₀‖_2 ≤ 1, and ‖θ₀‖_{H⁴} ≤ C16^N (∂^β ψ_n has the L² norm Cλ_n^{2−|β|}).

**Proposition 3′.** There are absolute constants α, a ∈ (0,1/4], c₁ ∈ (0,1] with the following property. Let N ≥ 4, K ≥ 1, and suppose that the inviscid equation θ_t+v·∇θ = 0 with the datum θ₀^{(N)} has a smooth solution on [0,T], T := c₁/K, with ‖∇θ(t)‖_∞ ≤ K for t ∈ [0,T]. Then K ≥ N^a/12.

*Proof.* θ(·,t) is odd–odd by uniqueness. Let Φ_t be the flow of v; it is a smooth measure preserving homeomorphism of ℝ², and θ(Φ_t(x),t) = θ₀(x). The axes x₁ = 0, x₂ = 0 are invariant (v₁ = 0 for x₁ = 0, v₂ = 0 for x₂ = 0), in the case 𝕋² also the lines x₁ = π, x₂ = π (an odd 2π-periodic function is odd about π). So Q, respectively (0,π)², is invariant, and
for y ∈ Q, |y| ≤ 1: 0 ≤ θ(y,t) ≤ K min(y₁,y₂) ≤ K|y|, and θ(y,t) ≠ 0 only if y ∈ ⋃_nΦ_t(Ω_n).  (5.2)
Write J(t,x) := J[θ(·,t)](x) ≥ 0 and E := 2C_*K. As ‖∇θ(t)‖_∞+‖θ(t)‖_∞ ≤ K+1 ≤ 2K, Lemma 2 gives for a trajectory X(t) = Φ_t(x), x ∈ Q, as long as X₂ ≤ X₁ and |X| ≤ 1/2:
  |d/dt log X₁ − J(t,X)| ≤ E, |d/dt log X₂ + J(t,X)| ≤ E(1+log(X₁/X₂)).  (5.3)
**Choice of c₁:** c₁ ∈ (0,1] is absolute with (6+4C_*)c₁ ≤ 1/8. So (6K+2E)T ≤ 1/8 and ET ≤ 1/16.

**Step 1 (the sector).** Let x ∈ Ω_n and ℓ := log(X₁/X₂). By (5.1) ℓ(0) ≥ log(31/9) > 1.23. By (5.3) and J ≥ 0, ℓ′ ≥ −E−E(1+ℓ) ≥ −2E(1+ℓ), so 1+ℓ(t) ≥ 2.23e^{−2ET} ≥ 2.23e^{−1/8} > 1.96, i.e. ℓ(t) > log 2, as long as |X| ≤ 1/2 on [0,t]. So X₂ < X₁/2 and
  X₁ ≤ |X| ≤ 1.12X₁.  (5.4)

**Step 2 (order of the bubbles).** Let s_n(t), S_n(t) be the minimum and the maximum of the first coordinate on Φ_t(Ω_n). *Claim:* for all t ∈ [0,T]
  S_n ≤ 2s_n (3 ≤ n ≤ N), 2S_{n+1} ≤ s_n (3 ≤ n < N), S₃ ≤ 1/8.  (5.5)
At t = 0: S_n/s_n = 33/31 < 1.07, s_n/S_{n+1} = 4·31/33 > 3.75, S₃ = (33/32)/64 < 1/60. Let t* be the largest time ≤ T such that (5.5) holds on [0,t*]; t* > 0 by continuity. On [0,t*] all points X of all bubbles satisfy |X| ≤ 1.12/8 < 1/2, so Step 1, (5.3) and (5.4) apply.
(a) *One annulus costs at most 2K:* by (5.2), for 0 < ϱ ≤ ϱ′ ≤ 2.24ϱ, ϱ′ ≤ 1,
  (6/π)∫_{y∈Q,ϱ≤|y|≤ϱ′}y₁y₂|y|^{−5}θ(y,t)dy ≤ (6/π)(K/2)∫_{Q∩{ϱ≤|y|≤ϱ′}}|y|^{−2}dy ≤ (3/2)K log 2.24 ≤ 2K.  (5.6)
In particular, for I_n(t) := (6/π)∫_{Φ_t(Ω_n)}y₁y₂|y|^{−5}θ(y,t)dy we have 0 ≤ I_n(t) ≤ 2K, because |y| ∈ [s_n,1.12S_n] ⊂ [s_n,2.24s_n] on Φ_t(Ω_n) by (5.4), (5.5).
(b) *Two points X, X′ of the same bubble n:* |J(t,X)−J(t,X′)| is the integral over an annulus with ratio of radii ≤ 1.12S_n/s_n ≤ 2.24, so ≤ 2K. By (5.3) |d/dt log(X₁/X₁′)| ≤ 2K+2E, and S_n/s_n ≤ 1.07e^{1/8} < 1.3.
(c) *Neighbours:* let X belong to the bubble n+1, Y to the bubble n. |X| ≤ 1.12S_{n+1} ≤ 0.56s_n < |Y|, so J(t,X)−J(t,Y) is the integral over 2|X| ≤ |y| < 2|Y|. A bubble k ≤ n−2 does not meet this annulus: there |y| ≥ s_k ≥ s_{n−2} ≥ 2S_{n−1} ≥ 2s_{n−1} ≥ 4S_n ≥ 4Y₁ > 2|Y|. A bubble k ≥ n+2 does not meet it: there |y| ≤ 1.12S_{n+2} ≤ 0.56s_{n+1} < 2|X|. So only the
bubbles n−1, n, n+1 contribute, and J(t,X)−J(t,Y) ≤ 6K by (a). By (5.3) d/dt log(Y₁/X₁) ≥ −6K−2E, so Y₁/X₁ ≥ 3.75e^{−1/8} > 3 and s_n > 3S_{n+1}.
(d) *The largest bubble:* for X in the bubble 3 only this bubble meets {|y| ≥ 2|X|} (for k ≥ 4: |y| ≤ 1.12S₄ ≤ 0.56s₃), so J(t,X) ≤ 2K, and X₁(t) ≤ (1/60)e^{(2K+E)T} < 1/50.
By (b), (c), (d) the inequalities (5.5) are strict at t*; by continuity t* = T. The claim is proved, and (5.3), (5.4), (a) hold for all bubbles on [0,T].

**Step 3 (J as a sum).** *For X in the bubble n and t ∈ [0,T]:* |J(t,X)−Σ_{j=3}^{n−1}I_j(t)| ≤ 2K.  (5.7)
The bubbles k ≤ n−2 lie in {2|X| ≤ |y| ≤ 1} (as in (c): |y| ≥ 4S_n ≥ 4X₁ > 2|X|), the bubbles k ≥ n+1 in {|y| < 2|X|} (|y| ≤ 0.56s_n). The bubble n−1 contributes a number in [0,I_{n−1}] ⊂ [0,2K], the bubble n a number in [0,2K]. So J = Σ_{k≤n−2}I_k+(a number in [0,I_{n−1}])+(a number in [0,2K]), and (5.7) follows.

**Step 4 (almost invariant times).** Let C₃, c₃ > 0 be absolute constants with the property: *if ½ ≤ Φ_{t,k}(x)/x_k ≤ 2 for k = 1,2 and all x ∈ Ω_j, then c₃j^{−α} ≤ I_j(t) ≤ C₃j^{−α}.*  (5.8)
They exist: by the change of variables y = Φ_t(x), I_j(t) = (6/π)j^{−α}∫_{Ω_j}Φ_{t,1}Φ_{t,2}|Φ_t|^{−5}ψ_jdx, and under the hypothesis Φ_{t,1}Φ_{t,2} is comparable to λ_j², |Φ_t| to λ_j, while ∫ψ_j is comparable to λ_j³. Let C₄ := max{C₃, 2+8C_*}, c₂ := 1/(2C₄), and
  T_n := min{ T, c₂/(K+Σ_{j=3}^{n−1}j^{−α}) }, 3 ≤ n ≤ N; T_n is non-increasing in n.
*Claim:* for t ≤ T_n and x ∈ Ω_n, ½ ≤ Φ_{t,k}(x)/x_k ≤ 2, k = 1,2. Induction on n. Let it be true for all j < n (nothing to assume for n = 3). Let X(t) = Φ_t(x), and let t′ ≤ T_n be maximal such that the claim holds for x on [0,t′]. On [0,t′]: log(X₁/X₂) ≤ log(4x₁/x₂) ≤ log(4·33/7) < 3; as T_j ≥ T_n for j < n, (5.8) gives I_j ≤ C₃j^{−α}; so by (5.3) and (5.7)
  |d/dt log X_k| ≤ J+4E ≤ C₃Σ_{j<n}j^{−α}+2K+8C_*K ≤ C₄(K+Σ_{j=3}^{n−1}j^{−α}),
and |log(X_k(t)/x_k)| ≤ C₄c₂ = 1/2 < log 2 for t ≤ t′. So t′ = T_n. Consequently
  I_n(t) ≥ c₃n^{−α} for t ≤ T_n.  (5.9)

**Step 5 (compression along one trajectory).** Let X(t) = Φ_t(p_n), 𝒥(t) := ∫_0^tJ(s,X(s))ds, ℓ = log(X₁/X₂) > 0. By (5.3) ℓ′ ≥ 2J−2E−Eℓ, so (e^{Et}ℓ)′ ≥ e^{Et}(2J−2E), and since ℓ(0) > 0 and ET ≤ 1/16,
  ℓ(t) ≥ 2e^{−Et}𝒥(t)−2Et ≥ (3/2)𝒥(t)−1/8, log X₁(t) ≤ log λ_n+𝒥(t)+1/16.
Hence X₂(t) = X₁(t)e^{−ℓ(t)} ≤ λ_ne^{3/16}e^{−𝒥(t)/2} ≤ 2λ_ne^{−𝒥(t)/2}. Now θ(X(t),t) = θ₀(p_n) = n^{−α}λ_n and θ(·,t) = 0 on the axis x₂ = 0. Therefore K ≥ ‖∇θ(t)‖_∞ ≥ n^{−α}λ_n/X₂(t), i.e.
  K ≥ ½n^{−α}e^{𝒥(t)/2} for all 3 ≤ n ≤ N, t ∈ [0,T].  (5.10)

**Step 6 (summation).** Let ℓ* := max{3,⌈K^{1/(1−α)}⌉} ≤ 3K^{1/(1−α)}, and suppose first N > ℓ*. Take n = N, t = T_{ℓ*} ≤ T in (5.10). For ℓ* ≤ j < N we have T_j ≤ t, K ≤ j^{1−α} and Σ_{i=3}^{j−1}i^{−α} ≤ j^{1−α}/(1−α) ≤ (4/3)j^{1−α}; so T_j ≥ c₄j^{α−1}, c₄ := min{c₁,3c₂/7}. By (5.7), (5.9) and 2KT ≤ 2c₁ ≤ 1,
  𝒥(t) ≥ Σ_{j=ℓ*}^{N−1}∫_0^{T_j}I_j(s)ds−1 ≥ Σ_{j=ℓ*}^{N−1}c₃c₄/j−1 ≥ c₃c₄log(N/ℓ*)−1.
Let c₀ := min{c₃c₄/2, 1/2}. The constants C_*, c₁, C₃, c₃, C₄, c₂, c₄, c₀ do not depend on α ∈ (0,1/4], K, N. **Now fix α := c₀/2.** From (5.10): K ≥ ½e^{−1/2}N^{−α}(N/ℓ*)^{c₀} ≥ ¼N^{c₀/2}(3K^{1/(1−α)})^{−c₀}, so K^{1+c₀/(1−α)} ≥ N^{c₀/2}/12, and
  K ≥ N^a/12, a := (c₀/2)/(1+c₀/(1−α)) ∈ (0,1/4].
If N ≤ ℓ*, then N ≤ 2K^{1/(1−α)} because N ≥ 4, so K ≥ (N/2)^{1−α} ≥ (N/2)^{3/4} ≥ N^a/12. ∎

### 5.2 A time of large gradient with controlled second derivatives

**Lemma 4.** Let θ be a smooth solution of the inviscid equation on [0,T₁], ‖∇θ(t)‖_∞ ≤ K, K ≥ 1, KT₁ ≤ 1, ‖θ₀‖_2 ≤ 1. Then log(e+‖θ(T₁)‖_{H⁴}) ≤ C(1+log(e+‖θ₀‖_{H⁴})).

*Proof.* (i) *‖∇v‖_∞ ≤ C(1+‖∇θ‖_∞(1+log(e+‖θ‖_{H⁴})))* at each time (the L² norm of θ is conserved). Take a Littlewood–Paley decomposition ∇v = S₀∇v+Σ_{j≥1}Δ_j∇v. ‖S₀∇v‖_∞ ≤ C‖θ‖_2 ≤ C. The map ∇θ ↦ Δ_j∇v is convolution with 2^{2j}g(2^j·), g ∈ 𝒮, so ‖Δ_j∇v‖_∞ ≤ C‖∇θ‖_∞; also ‖Δ_j∇v‖_∞ ≤ C2^j‖Δ_j∇v‖_2 ≤ C2^{−2j}‖θ‖_{H⁴}. Use the first bound for j ≤ log₂(e+‖θ‖_{H⁴}) and the second for the other j.
(ii) Since div v = 0, (W4) with s = 4 gives d/dt‖θ‖²_{H⁴} ≤ C(‖∇v‖_∞‖θ‖_{H⁴}+‖v‖_{H⁴}‖∇θ‖_∞)‖θ‖_{H⁴} ≤ C(‖∇v‖_∞+‖∇θ‖_∞)‖θ‖²_{H⁴}. With (i), Y := 1+log(e+‖θ‖_{H⁴}) satisfies Y′ ≤ C(1+‖∇θ‖_∞)Y ≤ CKY, so Y(T₁) ≤ e^{CKT₁}Y(0) ≤ CY(0). ∎
(The same computation shows that ‖θ‖_{H⁴} stays bounded as long as ∫‖∇θ‖_∞dt < ∞; this is the continuation criterion in (W2) for κ = 0.)

**Proof of Proposition 3.** Let α, a, c₁ be as in Proposition 3′, Θ₀ := θ₀^{(N)}, K := N^a/24, and N ≥ N₀ so large that K ≥ max{1, 2Λ_φ}. By Proposition 3′ it is impossible that the solution Θ is smooth on [0,c₁/K] with ‖∇Θ‖_∞ ≤ K there. If the maximal time of existence is ≤ c₁/K, then ‖∇Θ(t)‖_∞ is unbounded on it by (W2). In all cases ‖∇Θ(t)‖_∞ exceeds K at some time ≤ c₁/K at which the solution is
smooth. Since ‖∇Θ(t)‖_∞ is continuous in t and ‖∇Θ₀‖_∞ ≤ Λ_φ < K, there is a first time T₁ ≤ c₁/K with ‖∇Θ(T₁)‖_∞ = K. By Lemma 4 and ‖Θ₀‖_{H⁴} ≤ C16^N, ‖∇²Θ(T₁)‖_∞ ≤ C‖Θ(T₁)‖_{H⁴} ≤ e^{C₆N}. (Θ solves the equation with v; −Θ solves the equation with u.) ∎

### 5.3 Transfer to the critical equation

Let N ≥ N₀, Θ, K, T₁ as in 5.2, KT₁ ≤ c₁ ≤ 1. For ε > 0 let Θ^ε be the solution of Θ^ε_t+v^ε·∇Θ^ε+εΛΘ^ε = 0 with the same datum Θ₀; it is global and smooth ((W1), respectively Section 3.2, after rescaling).
**(a) L² distance.** w := Θ^ε−Θ satisfies w_t+v^ε·∇w+(v^ε−v)·∇Θ+εΛw = −εΛΘ. Multiply by w and integrate; div v^ε = 0, ∫wΛw ≥ 0, ‖v^ε−v‖_2 ≤ ‖w‖_2 (the symbol has modulus ≤ 1), ‖ΛΘ‖_2 = ‖∇Θ‖_2: d/dt‖w‖_2 ≤ ‖∇Θ‖_∞‖w‖_2+ε‖∇Θ‖_2. The support of Θ(t) in a period cell has the area of the support of Θ₀, which is ≤ 1; so ‖∇Θ(t)‖_2 ≤ K, and
  ‖w(T₁)‖_2 ≤ εKT₁e^{KT₁} ≤ 3ε.
**(b) Gradient of Θ^ε.** Let x* be a point where |∇Θ(T₁)| = K, e := ∇Θ(x*,T₁)/K, H := max{K,‖∇²Θ(T₁)‖_∞} ≤ e^{C₆N}. Let η ∈ C_c^∞(B(0,1)), η ≥ 0, ∫η = 1, η_r(x) := r^{−2}η((x−x*)/r), r := K/(4H) ≤ 1/4. On B(x*,r), ∂_eΘ(T₁) ≥ K−Hr = 3K/4. Therefore
  ‖∇Θ^ε(T₁)‖_∞ ≥ ∫∂_eΘ^ε(T₁)η_r = ∫∂_eΘ(T₁)η_r−∫w(T₁)∂_eη_r ≥ 3K/4−3ε‖∇η_r‖_2 ≥ 3K/4−C₇εr^{−2}.
Since r ≥ e^{−C₆N}/4 and K ≥ 1, there is an absolute C₈ such that ε := e^{−C₈N} makes the last term ≤ K/4 (for N ≥ N₀, after enlarging N₀). So ‖∇Θ^ε(T₁)‖_∞ ≥ K/2.
**(c) Rescaling.** θ(x,t) := ε^{−1}Θ^ε(x,t/ε) solves θ_t+v·∇θ+Λθ = 0 (each term is multiplied by ε^{−2}), ‖θ(0)‖_∞ = ε^{−1}‖Θ₀‖_∞ ≤ e^{C₈N}, and
  ‖∇θ(εT₁)‖_∞/‖∇θ(0)‖_∞ = ‖∇Θ^ε(T₁)‖_∞/‖∇Θ₀‖_∞ ≥ K/(2Λ_φ) = c′N^a, c′ := 1/(48Λ_φ).
The datum is in C^∞(𝕋²), respectively in C_c^∞(ℝ²) ⊂ 𝒮(ℝ²). So G(e^{C₈N}) ≥ c′N^a for G = G_𝕋, G_ℝ and all N ≥ N₀. For M ≥ M₀ := e^{C₈N₀} let N := ⌊(log M)/C₈⌋ ≥ N₀; as G is non-decreasing, G(M) ≥ c′N^a ≥ c′((log M)/(2C₈))^a. This is Theorem B. ∎

---

## 6. Sources, credit, novelty

**What is modified in Jeong–Kim.** The mechanism (a logarithmic series of bubbles at the scales 4^{−n} near an odd–odd corner; the n-th bubble is almost invariant for a time of order n^{α−1}, during which it strains all smaller bubbles by a factor e^{c/n}) is due to I.-J. Jeong, J. Kim, *Strong ill-posedness for SQG in critical Sobolev spaces*, Anal. PDE 17 (2024), 133–170, DOI 10.2140/apde.2024.17.133, proof of Theorem B
(Part 3: Claims I, II; Part 4: Claim III; Part 5) and Remark 4.3 (the W^{1,∞} endpoint with α < 1/4). Nothing is quoted from that proof; the steps correspond as follows.

| Jeong–Kim | here | difference |
|---|---|---|
| Lemma 3.4 (velocity) | Lemma 2 | both domains at once; one logarithm instead of two; all error terms in terms of ‖∇θ‖_∞+‖θ‖_∞ |
| (4-4): support of the bump of radius 1/8, centres 4^{−n}(1/4,1/16) | 5.1: centres 4^{−n}(1,1/4), radius 4^{−n}/32 | with the printed radius the n-th bubble crosses the axis x₂ = 0 (1/16 < 1/8) and the order relations used in Lemma 4.2 and Claim I fail; in their normalization our radius is 1/128 |
| Lemma 4.2, Claim I | Steps 1, 2 | proof by continuity for all bubbles simultaneously; dependence on K explicit |
| Claim III: "Φ(t,Ω_n) ∼ Ω_n" as inclusion in a disc | Step 4: Φ_{t,k}(x)/x_k ∈ [½,2] | the inclusion does not bound Φ_{t,2} from below, which is needed for I_n(t) ≥ cI_n(0) |
| Claim II (top points of the bubbles) | Step 5 | one trajectory p_n suffices; the exponent 1/2 in place of 10/12 |
| contradiction, qualitative | Proposition 3′ | the assumption ‖∇θ‖_∞ ≤ K is used only on [0,c₁/K]; this gives K ≥ cN^a |

**Theorem A is known.** ℝ²: C. Miao, L. Xue, *Global well-posedness for a modified critical dissipative quasi-geostrophic equation*, J. Differential Equations 252 (2012), 792–818, DOI 10.1016/j.jde.2011.08.018, arXiv:0901.1368v6, Theorem 1.1 with α = 1 (Remark 1.1 there), data in H^m, m > 2. 𝕋²: from M. Dabkowski, A. Kiselev, L. Silvestre, V. Vicol, *Global well-posedness of slightly supercritical active scalar equations*, Anal. PDE 7 (2014), 43–72,
DOI 10.2140/apde.2014.7.43, Section 3 with m(r) = c/r (the bound is not stated there). Both control the drift by the directional part of the dissipation (A. Kiselev, Adv. Math. 227 (2011), 1806–1826). The proof in Section 3 uses instead the pointwise quantity D of P. Constantin, V. Vicol, Geom. Funct. Anal. 22 (2012), 1289–1321, for finite differences, as in P. Constantin, A. Tarfulea, V. Vicol, Comm. Math. Phys. 335 (2015), 93–141. H. Choi, Nonlinearity 36 (2023),
Main Theorem 2, has exp(C_γM^γ), γ > 1, on ℝ² and does not mention the case α = 1 of Miao–Xue.

**Theorem B: NEW AS FAR AS WE CAN TELL.** Known before: G_𝕋(M) > 1, G_ℝ(M) > 1 for M > 32/3 and G_𝕋(M) → ∞ without rate, conditional on arXiv:2305.09582v3 (the project's earlier paper on N165; nothing of this is used or claimed here). From Jeong–Kim, Remark 4.3, one can derive G(M) → ∞ on both domains without rate by compactness. *Searches* (6 December 2026 for the project's earlier target; 21 December 2026 for this one): arXiv API abs:"quasi-geostrophic" together with growth / inflation / ill-posedness / lower bound (all years, about 40 entries, titles read), new postings since 1 November 2026, four web queries, Zenodo, Hexagon. *Texts consulted:* Kiselev–Nazarov (arXiv:1106.4591), He–Kiselev (arXiv:1903.07485), Guo–Luo (arXiv:2512.08816: H¹ and W^{β,p}, 1 ≤ β < 2/p,
for the critical equation), Córdoba–Martínez-Zoroa (arXiv:2107.07463), Elgindi–Masmoudi (arXiv:1405.2478), and Y.-P. Choi, J. Jung, J. Kim, J. Differential Equations 443 (2025), 113521 (arXiv:2405.01245), who use the bubble method for the inviscid α-SQG equation in C^{0,α}, α ∈ (0,1), and for α = 1 refer to Jeong–Kim. *Abstracts only:* arXiv:2409.18900, 2502.06357, 2507.02247. None states a lower bound for the ratio of Lipschitz norms for the
critical equation, or an explicit rate for the Lipschitz norm in the inviscid case. (This search was repeated after I had first overlooked that Miao–Xue contains Theorem A.)

---

## 7. Match with the question

Verbatim (Kiselev–Nazarov–Volberg, remark after the Theorem): "At this moment we do not know how sharp the upper bound (1.2) is." The sheet asks: "What is the true growth of G(M) as M → ∞? In particular, is the bound G(M) ≤ C exp exp(CM) sharp, or can it be improved (e.g. to a single exponential or a polynomial in M), and what lower bounds hold?"

| part of the question | status |
|---|---|
| is the double exponential sharp? | **No** (known: Miao–Xue 2012 on ℝ²; Dabkowski–Kiselev–Silvestre–Vicol 2014 on 𝕋² by specialization); Theorem A |
| can it be improved to a single exponential? | yes, on both domains (same references) |
| to a polynomial? | open |
| what lower bounds hold? | G(M) ≥ c(log M)^a on both domains, unconditional (Theorem B) |
| the true growth | **open**; now c(log M)^a ≤ G(M) ≤ Ce^{CM} |

The missing "Lemma Q" of the project's earlier target (an inviscid example with explicit Lipschitz history and final Hessian) is provided by Proposition 3: growth K = cN^a at a time T₁ ≤ C/K, Lipschitz history ∫_0^{T₁}‖∇Θ‖_∞ ≤ 1, Hessian ≤ e^{CN}. The logarithm in Theorem B comes from the Hessian e^{CN}, i.e. from the N separated scales of the datum.

---

## 8. Edge cases and sanity checks

- *Mean value.* On 𝕋² all data used in Section 5 are odd, hence of mean 0. Section 3 allows any mean.
- *K close to 1 or large compared with N.* Proposition 3′ holds for all K ≥ 1; for large K the case N ≤ ℓ* is trivial.
- *n = 3 and n = N in Step 2.* For n = 3 there are no bubbles 1, 2; for n = N there is no bubble N+1. The arguments (c), (5.7) remain true with fewer terms.
- *Consistency with Theorem A.* c(log M)^a ≤ Ce^{CM}. ✓
- *Consistency with the trivial bound.* For a smooth inviscid solution ‖∇Θ(t)‖_∞ can only grow fast if ‖∇v‖_∞ is large; here ‖∇v‖_∞ is of order up to KN near the origin although ‖∇Θ‖_∞ ≤ K, which is the logarithmic unboundedness of Riesz transforms on L^∞ that drives the mechanism.
- *Scaling of Theorem B.* The ratio is invariant under x ↦ μx, and adding constants on 𝕋² does not change it.

---

## 9. The steps an auditor should attack hardest

1. Lemma 2: the representation (4.1) for periodic functions; the single logarithm in the near part of v₂.
2. Step 2(c) and Step 3: which bubbles meet the annulus {2|X| ≤ |y| < 2|Y|}.
3. Step 4: the induction uses (5.8) for all j < n at times t ≤ T_n ≤ T_j.
4. Step 6: the constants c₃, c₄, c₀ are independent of α, so that α := c₀/2 is allowed.
5. Section 3, Step 2: ∇_{h′}W² at the contact point; c₁ and C₂ do not depend on δ and γ.
6. Section 5.3(b): the choice of r and ε.

---

## 10. Proposed sheet text (LaTeX)

```latex
\textbf{Upper bound (known).} $G(M)\le C\exp(CM)$ on $\R^2$ and on $\T^2$, so the double exponential in \cite{KNV} is not sharp. On $\R^2$ this is Theorem~1.1 of Miao and Xue \cite{MX} for $\alpha=1$; on $\T^2$ it follows from Section~3 of \cite{DKSV} with $m(r)=c/r$.

\textbf{Lower bound.} There are absolute constants $c,a,M_0>0$ such that
\[ G_{\T}(M)\ge c(\log M)^a,\qquad G_{\R}(M)\ge c(\log M)^a\qquad(M\ge M_0). \]
In particular $G$ is unbounded on the torus and on the plane; no unproved statement is used.

\emph{Proof in brief.} For $\Theta(x,s)=M^{-1}\theta(x,s/M)$ the equation has viscosity $1/M$. The inviscid equation is solved with the odd--odd datum $\sum_{n\le N}n^{-\alpha}4^{-n}\varphi(4^n(x-p_n))$, a chain of bubbles at the scales $4^{-n}$ near the origin (Jeong and Kim \cite{JK}). If $\|\nabla\Theta\|_\infty\le K$ on $[0,c/K]$, the $n$-th bubble hardly moves for a
time of order $(K+n^{1-\alpha})^{-1}$ and in this time compresses all smaller bubbles towards the axis by the factor $e^{-c/n}$; the product of these factors forces $K\ge cN^a$. So the gradient reaches the size $cN^a$ at a time $T_1\le CN^{-a}$, while the second derivatives are at most $e^{CN}$. With viscosity $e^{-CN}$ the $L^2$ distance to the inviscid solution at time $T_1$ is so small
that the gradient is still at least $\frac12cN^a$; hence $M=e^{CN}$ gives the claim.

\emph{Still open:} the true growth of $G(M)$, between $(\log M)^a$ and $e^{CM}$; for instance a polynomial bound from either side.

\bibitem{MX} C.~Miao, L.~Xue, \emph{Global well-posedness for a modified critical dissipative quasi-geostrophic equation}, J.\ Differential Equations \textbf{252} (2012), 792--818.
\bibitem{DKSV} M.~Dabkowski, A.~Kiselev, L.~Silvestre, V.~Vicol, \emph{Global well-posedness of slightly supercritical active scalar equations}, Anal.\ PDE \textbf{7} (2014), 43--72.
\bibitem{JK} I.-J.~Jeong, J.~Kim, \emph{Strong ill-posedness for SQG in critical Sobolev spaces}, Anal.\ PDE \textbf{17} (2024), 133--170.
```

---

## Errata after the audit (22 December 2026, 00:49 PT)

The hostile audit (`audit_hostile_A.md`) and the blind reconstruction (`blind_reconstruction_A.md`) confirm Theorems A and B. The text above is unchanged; the following corrections apply.

1. **Theorem B is superseded.** The blind reader proved Theorem B⁺: G_𝕋(M), G_ℝ(M) ≥ c(M/log M)^{1/2} for M ≥ M₀ (`blind_reconstruction_A.md`, Sections 1, 3, 4). It contains Theorem B for every exponent a. It has passed its own hostile audit (`audit_hostile_B.md`) and its own blind reconstruction (`blind_reconstruction_B.md`, with a different proof). The sheet N165 uses Theorem B⁺; the sheet text in Section 10 above is not used. Proposition 3′ remains as a quantitative statement on the inviscid equation: growth of the gradient by a power of N within the short time C/K.
2. **Credit (Section 6, "Known before").** That G(M) → ∞ on 𝕋² and on ℝ², without a rate and unconditionally, already follows from the estimates in the proof of D. Guo, X. Luo, IMRN 2026, no. 11, rnag108 (β = 1; (3.28) with q = ∞, and (4.12)), although it is not stated there. See also Remark 5 of D. Córdoba, L. Martínez-Zoroa, Adv. Math. 407 (2022), 108570, and Remark 4.3 of Jeong–Kim, on ill-posedness of the inviscid equation in W^{1,∞}.
3. **Table in Section 6.** Row "Claim III": the criticism is wrong. The relation Φ(t,Ω_n) ⊂ B(4^{−n}(1/4,1/16), 4^{−n}/4) of Jeong–Kim does give I_n(t) ≥ cI_n(0), because Φ_t preserves area. Read instead: "we use the stronger relation Φ_{t,k}(x)/x_k ∈ [½,2], which is what the Gronwall argument gives". Row "contradiction, qualitative": Proposition 5.1 of Jeong–Kim is a quantitative version for the H² norm; Proposition 3′ is its analogue for the Lipschitz norm, with a power of N.
4. **Proposition 3′, Step 2.** "On [0,t*] all points X satisfy |X| ≤ 1.12/8 < 1/2" is circular as written. Read: "Let t′ ≤ t* be maximal such that |X| ≤ 1/2 for all points of all bubbles on [0,t′]. On [0,t′] Step 1 applies and |X| ≤ 1.12X₁ ≤ 1.12S₃ < 1/2, so t′ = t* by continuity."
5. **Size of a.** With the constants of the written proof a < 10^{−5}. It was not optimized, and it is not a limit of known methods (see 1).
6. **Numbering.** In arXiv version 1 of Kiselev–Nazarov–Volberg the double exponential bound has the number (1), not (1.2).
