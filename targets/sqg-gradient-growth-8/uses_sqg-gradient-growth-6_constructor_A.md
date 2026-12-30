Curated by Paata Ivanisvili

# N165 — growth of the gradient in the critical SQG equation (target sqg-gradient-growth-6)

Constructor A. Work: 29–30 December 2026 (PT). A helper of the constructor read all proofs of Sections 1–3 and 7 line by line on 30 December (two reports: no fatal error; the gaps that were found are repaired in this version). This is not an independent audit.

**STATUS: PARTIAL.** Not decided: whether G(M) is bounded by a power of M. Proved here (self-checked):
(0) **New lower bound: G(M) ≥ c_αM^α for every α < 1** (Theorem 4, Section 7; before: α < 2/3). The three conditions that stopped the older proof at 2/3 are removed. A front that is compressed by a strain of the size of the initial gradient cannot give more than M¹ (Proposition 4), so this is the natural end of the constructions with one compression.
(1) e^{cM} is exactly the limit of the method of moduli of continuity, for the SQG equation with its true velocity (Theorems 1, 1′), and an oscillation lemma of De Giorgi type with a fixed ratio of scales, on cylinders of height r, has the same limit (Proposition 5; the published scheme of Caffarelli–Vasseur uses a ratio ≲ 1/M and higher cylinders and is not covered).
(2) For critical Burgers, where the same method applies, e^{cM} is attained, and the method gives the exact rate: log G_B(M) = (π/2)M+O(log M) (Theorem 2).
(3) Smooth bounded steady SQG flows on the plane with a hyperbolic point that is fed from infinity; in the class in which a front may sit on its outgoing axis they carry a conserved functional that is ≥ 0 and vanishes only at translates (Theorem 3). The version on a long cylinder (Section 7.1–7.3) is the background of Theorem 4.
Not claimed: a new upper bound for G; an exponent ≥ 1.

## 0. What the source asks
Kiselev–Nazarov–Volberg, Section 1, after the theorem: "At this moment we do not know how sharp the upper bound (1) is", (1) being C‖∇θ₀‖_∞ exp exp(C‖θ₀‖_∞).
- *Literal reading:* answered in the literature. (1) is not sharp; Ce^{CM} suffices (Miao–Xue 2012; Dabkowski–Kiselev–Silvestre–Vicol 2014).
- *What a reader wants to know:* the true size of G(M). Known before: c_αM^α ≤ G(M) ≤ Ce^{CM}, α < 2/3 (sheet N165); now α < 1. Is e^{CM} an artefact of the method? The results below say: it is the exact limit of the method of moduli of continuity, for a reason that can be written down (Section 1). It is the truth in the model where the method was found first (Section 2). For SQG the truth stays open: G lies between M^{1−} and e^{CM}.

## Claims
G(M), critical SQG, K(ω), "propagated", "preserved": see Section 1. G_B: Section 2.
- **Theorem 4.** For every α < 1 there are c_α, M_α > 0 with G_𝕋(M) ≥ c_αM^α and G_ℝ(2M) ≥ c_αM^α for M ≥ M_α. More precisely: for every ε ∈ (0,1/10) and small κ there is a smooth datum with |Θ₀| ≤ 1, |∇Θ₀| ≤ κ^{−ε}, periodic, whose solution of Θ_t+u·∇Θ+κΛΘ = 0 has a gradient ≥ ½κ^{−1+3ε} at a time ≤ C log(1/κ).
- **Theorem 1.** If a family of moduli of continuity ω_t, 0 ≤ t ≤ T₀, is propagated by (SQG_κ) and ω₀(ξ) ≥ min(ξ,1), then sup_tω_t'(0+) ≥ e^{c/κ}, for 0 < κ ≤ c.
- **Theorem 1′.** If ω is preserved, then ω(r)−ω((1−δ₀)r) ≤ C₀κ for r ≤ r₀, ω(r) ≥ κ. Invariant Hölder balls have exponent ≤ Cκ/A.
- **Proposition 5.** In an oscillation lemma for (SQG_κ) from the scale r to the scale δ₁r on cylinders of height r the gain is at most Cκ/δ₁.
- **Theorem 2.** cM^{−3}e^{(π/2)M} ≤ G_B(M) ≤ CM^{π/2−1}e^{(π/2)M} for critical Burgers, M ≥ 2.
- **Theorem 3 (a)–(d).** Steady states θ = F(ψ), Λψ = F(ψ), with a hyperbolic point; stability in the class "odd in x".
- **Proposition 4.** N(t) ≤ max(N(0), CMS), where S bounds the compression −e·∂_eu, e = ∇θ/|∇θ|, at the points where |∇θ| is largest.

## Ledger
| Claim | Tag |
|---|---|
| Theorem 4 | [proved]; no independent audit yet |
| Theorems 1, 1′, Lemma 1 | [proved] |
| Proposition 5 | [proved] |
| Theorem 2 | [proved]; the upper bound with an unspecified constant is known (KNS, Cor. 3.5) |
| Proposition 4 | [proved], elementary, known in substance (Constantin–Vicol) |
| Theorem 3 | [proved] |
| "No trapping" inequality in 4.3 | [proved], elementary; not used for Theorem 4 |
| exponents ≥ 1 for G | [heuristic], Section 4 |
| a polynomial or a sub-exponential upper bound | [fails for the method of moduli of continuity: Section 1] |
| tests in `code_A/` (steady states, coercivity gap, backward flow, identities for p, barrier and modulus for Burgers) | [numerical], not used in the proofs |

## 1. Theorem 1: the exponential is the exact limit of the method of moduli of continuity, for SQG itself

**Setting.** 𝕋² = (ℝ/2πℤ)², κ ∈ (0,1],
(SQG_κ) θ_t + u·∇θ + κΛθ = 0, u = ∇^⊥Λ^{-1}θ, ∇^⊥ = (−∂₂,∂₁).
S_κ(t) is the solution map on C^∞(𝕋²) (global by Kiselev–Nazarov–Volberg). In the original normalization (κ = 1) this is the case ‖θ₀‖_∞ ~ M = 1/κ.
A *modulus of continuity* is a continuous, non-decreasing, concave ω: [0,∞) → [0,∞) with ω(0) = 0 (the definition of KNV). K(ω) = {θ ∈ C^∞(𝕋²): |θ(x)−θ(y)| ≤ ω(|x−y|) for all x, y ∈ ℝ²}.
A family (ω_t)_{0≤t≤T} of moduli is *propagated* if S_κ(t−s)K(ω_s) ⊂ K(ω_t) for all 0 ≤ s ≤ t ≤ T.

*Why this is the method.* A proof by moduli of continuity (fixed ω as in KNV, Miao–Xue, DKSV; or depending on time) looks at a first time at which the modulus is reached and uses about θ(t) only that θ(t) ∈ K(ω_t). So it can be started at every time s with every datum in K(ω_s): it proves that the family is propagated.

**Theorem 1.** [proved] There are absolute constants c, T₀ > 0 such that for 0 < κ ≤ c: if (ω_t)_{0≤t≤T₀} is propagated and ω₀(ξ) ≥ min(ξ,1) for all ξ ≥ 0, then
 sup_{t≤T₀} ω_t'(0+) ≥ e^{c/κ}.
In particular every single modulus ω ≥ min(ξ,1) that is preserved by (SQG_κ) has ω'(0+) ≥ e^{c/κ}.

(The hypothesis ω₀ ≥ min(ξ,1) says that the method is applied to all data with oscillation ≤ 1 and gradient ≤ 1. By KNV/Miao–Xue/DKSV there are preserved moduli with ω'(0+) ≤ Ce^{C/κ}. So the exponential is exact for the method.)

**Theorem 1′ (local form).** [proved] There are absolute constants δ₀, r₀ ∈ (0,1), C₀ ≥ 1 such that every modulus ω that is preserved by (SQG_κ) satisfies
 ω(r) − ω((1−δ₀)r) ≤ C₀κ for all 0 < r ≤ r₀ with ω(r) ≥ κ.
So ω may grow only by O(κ) from one dyadic scale to the next. Consequence: if {osc θ ≤ A, [θ]_{C^α} ≤ H} is invariant under (SQG_κ), κ ≤ A ≤ Hr₀^α, then α ≤ Cκ/A. (A Hölder exponent of size c/M is the best that can be propagated.)

### 1.1 One step
**Lemma 1.** There are F ∈ C_c^∞(ℝ²), τ > 0, δ₀ ∈ (0,1), C₀, ℓ₀ ≥ 1 with |F| ≤ ½, |∇F| ≤ 1 such that for all ν ∈ [0,1] and all periods ℓ ≥ ℓ₀ the solution Φ on (ℝ/ℓℤ)² with viscosity ν and Φ(0) = F (periodized) is smooth on [0,τ], and there are points P, Q with
 |P−Q| ≤ 1−δ₀, Φ(P,τ) − Φ(Q,τ) ≥ 1 − C₀ν.

(At time 0 two points with Φ-difference 1 have distance ≥ 1.)

### 1.2 Proof of Theorems 1 and 1′ from Lemma 1
Let r₀ = 2π/ℓ₀' with ℓ₀' ≥ ℓ₀ so large that supp F lies in the cell of period ℓ₀'. *Scaling:* if Φ solves the equation with viscosity ν = κ/a and period 2π/r, then θ(x,t) = aΦ(x/r, at/r) solves (SQG_κ) on 𝕋².
*One step.* Let ω_s(r) = a ≥ κ, 0 < r ≤ r₀. As ω_s is concave and non-decreasing, ω_s(ξ) ≥ a·min(ξ/r,1). So θ⁰ = aF(·/r) lies in K(ω_s), because its oscillation is ≤ a and its gradient is ≤ a/r. With t = s+τr/a we have S_κ(t−s)θ⁰ ∈ K(ω_t), and Lemma 1 with ν = κ/a gives
 (1.1) ω_t((1−δ₀)r) ≥ a(1−C₀κ/a) = ω_s(r) − C₀κ.
For a preserved ω this is Theorem 1′. (Hölder balls: take ω(ξ) = min(Hξ^α,A) and r with Hr^α = A; then A(1−(1−δ₀)^α) ≤ C₀κ.)
*Iteration.* Let r_n = (1−δ₀)^n r₀, t₀ = 0, a_n = ω_{t_n}(r_n), t_{n+1} = t_n+τr_n/a_n. Then a₀ ≥ r₀, and by (1.1) a_{n+1} ≥ a_n−C₀κ as long as a_n ≥ κ. So a_n ≥ r₀/2 for n ≤ n_* = ⌊r₀/(2C₀κ)⌋ (if κ ≤ r₀/2), and t_n ≤ Σ_k 2τr_k/r₀ ≤ 2τ/δ₀ =: T₀. At the time t = t_{n_*} concavity gives ω_t'(0+) ≥ ω_t(r_{n_*})/r_{n_*} ≥ ½(1−δ₀)^{−n_*} ≥ e^{c/κ} for κ ≤ c. ∎

**Corollary (original normalization, κ = 1).** Let ω be preserved by the critical SQG equation on 𝕋², ω(ξ) ≥ min(N₀ξ,M) for all ξ, M ≥ C and N₀ ≥ M/r₀. Then ω'(0+) ≥ ½N₀e^{cM}. *Proof.* ω/M is preserved by (SQG_{1/M}). Start the iteration at r = M/N₀ ≤ r₀ with the value ≥ 1. ∎
So a proof that gives ‖∇θ(t)‖_∞ ≤ B(M)‖∇θ₀‖_∞ for all data by means of preserved moduli has B(M) ≥ ¼e^{cM}. (The modulus may depend on the datum. Take θ₀ = MF(·/r), r = M/N₀, with the bump F of Lemma 1. Every ω with θ₀ ∈ K(ω) has ω((1+η)r) ≥ M, hence ω(ξ) ≥ (1+η)^{−1}min(N₀ξ,M) by concavity, and the iteration starts with a₀ ≥ M/(1+η).)

### 1.3 Proof of Lemma 1
C, c denote constants that do not depend on ν ∈ [0,1], on the period ℓ ≥ 1, nor on the parameter η below.

**The function.** Let R(s) = max(−½,min(½,s)). For 0 < η ≤ 1/10 let R_η = R∗φ_{η/2}, φ_h an even mollifier supported in [−h,h]. So R_η is odd, 0 ≤ R_η' ≤ 1, |R_η−R| ≤ η, R_η(s) = ½ for s ≥ ½(1+η), |R_η^{(k)}| ≤ C_kη^{1−k}.
Let m₂ ∈ C_c^∞(ℝ) be even, non-increasing on [0,∞), m₂ = 1 on [0,1], |m₂'| ≤ 1. Let m₁ ∈ C_c^∞(ℝ), 0 ≤ m₁ ≤ 1, |m₁'| ≤ 1, |m₁''| ≤ 2, m₁ = 1 on [−5,20], m₁ = 0 on (−∞,−15] and on [40,∞), monotone on [−15,−5] and on [20,40]. So m₁(y) ≥ m₁(−y) for y ≥ 0, with strict inequality on (15,20). Put
 F_η(x) = R_η(x₁)m₂(x₁)m₁(x₂), F₀(x) = R(x₁)m₂(x₁)m₁(x₂).
*|∇F_η| ≤ 1:* with n = 1−m₁ ≥ 0 we have n'² ≤ 2‖n''‖_∞ n ≤ 4n, so m₁²+¼m₁'² ≤ 1−n+n = 1 (as 1−m₁² ≥ n). For |x₁| ≤ 1, |∇F_η|² = R_η'²m₁²+R_η²m₁'² ≤ m₁²+¼m₁'² ≤ 1. For |x₁| ≥ 1, R_η = ±½ and |∇F_η|² ≤ ¼(m₂'²+m₁'²) ≤ ½. So |F_η| ≤ ½, |∇F_η| ≤ 1, and F_η is odd in x₁.
Let p_η = (½(1+η),0), q_η = −p_η. Then F_η(p_η) = ½, F_η(q_η) = −½.

**The strain.** For f on ℝ², (∇^⊥Λ^{-1}f)₁(x) = (1/2π)PV∫(x₂−y₂)|x−y|^{−3}f(y)dy. At p = (½,0) and f = F₀, integration first in y₂ gives
 (∇^⊥Λ^{-1}F₀)₁(p) = −(1/2π)∫_ℝ R(s)m₂(s)J(½−s)ds, J(d) = ∫₀^∞ y[m₁(y)−m₁(−y)](d²+y²)^{−3/2}dy.
(The integrand of J vanishes for y ≤ 5, so there is no singularity.) J is even, positive and strictly decreasing in |d|; Rm₂ is odd and ≥ 0 for s > 0; and |½−s| < ½+s for s > 0. So the value is −(1/2π)∫₀^∞Rm₂(s)[J(½−s)−J(½+s)]ds =: −3c₁ < 0.
On (ℝ/ℓℤ)² the kernel is the sum of the translates in pairs ±ℓk; it differs from the planar one by O(|z|ℓ^{−3}) for |z| ≤ ℓ/2. So for ℓ ≥ ℓ₀ the value is ≤ −2c₁.

**Standard estimates** on (ℝ/ℓℤ)², ℓ ≥ 1, for smooth f, and u = ∇^⊥Λ^{-1}f:
 (F1) ‖u‖_∞ ≤ C(‖f‖₂+‖f‖_∞ log(e+‖∇f‖_∞/‖f‖_∞));
 (F2) ‖∇u‖_∞+‖Λf‖_∞ ≤ C(1+‖f‖₂+‖f‖_∞+‖∇f‖_∞) log(e+‖f‖_{H⁴});
 (F3) for a solution Φ with viscosity ν ≥ 0: d/dt‖Φ‖_{H⁴} ≤ C(‖∇u‖_∞+‖∇Φ‖_∞)‖Φ‖_{H⁴}, d/dt‖∇Φ‖₂² ≤ 2‖∇u‖_∞‖∇Φ‖₂², D⁺‖∇Φ‖_∞ ≤ ‖∇u‖_∞‖∇Φ‖_∞.
(F1): split the kernel O(|z|^{−2}) at |z| = min(1,‖f‖_∞/‖∇f‖_∞) and at |z| = 1. (F2): the same for ∇f in place of f; for |z| > 1 integrate by parts. (F3): the fourth derivatives of u·∇Φ, by the homogeneous (scale invariant) inequality ‖D^igD^{3−i}h‖₂ ≤ C(‖g‖_∞‖D³h‖₂+‖D³g‖₂‖h‖_∞) with g = ∇u, h = ∇Φ; the dissipation has the good sign in all three.

**Short time.** Let ℓ ≥ ℓ₀, ν ∈ [0,1], Φ the solution with Φ(0) = F_η, u its velocity, λ = log(1/η), g(t) = ‖∇Φ(t)‖_∞, y(t) = log(e+‖Φ(t)‖_{H⁴}). We have ‖Φ‖_∞ ≤ ½, ‖Φ‖₂ ≤ C, g(0) ≤ 1, 1 ≤ y(0) ≤ Cλ. As long as g ≤ 2 and y ≤ 2y(0), (F2) gives ‖∇u‖_∞+‖ΛΦ‖_∞ ≤ Cλ, and (F3) gives D⁺g ≤ Cλ, y' ≤ Cλ. So both conditions hold on [0,c/λ], and Φ is smooth there. On this interval ‖∇Φ‖₂ ≤ C by (F3), and ‖u‖_∞ ≤ C by (F1).
Let τ_η = λ^{−2} (≤ c/λ for small η) and t ≤ τ_η. For w = Φ(t)−F_η we get
 ‖w‖_∞ ≤ t·sup(‖u‖_∞g+ν‖ΛΦ‖_∞) ≤ Cλt ≤ C/λ, ‖w‖₂ ≤ t·sup(‖u‖₂g+ν‖∇Φ‖₂) ≤ C/λ², ‖∇w‖_∞ ≤ 3.
By (F1), ‖∇^⊥Λ^{-1}w‖_∞ → 0 as η → 0, uniformly in t ≤ τ_η, ν and ℓ. Also ‖F_η−F₀‖_∞+‖F_η−F₀‖₂ ≤ Cη with Lipschitz constant ≤ 2, so ‖∇^⊥Λ^{-1}(F_η−F₀)‖_∞ ≤ Cηλ → 0. The field ∇^⊥Λ^{-1}F₀ is continuous, uniformly in ℓ, because F₀ is Lipschitz with compact support. Let X_t be the flow of u. As |X_t(p_η)−p| ≤ η+Cτ_η → 0, it follows from the value at p that for all sufficiently small η
 (1.2) u₁(X_t(p_η),t) ≤ −c₁ for 0 ≤ t ≤ τ_η, all ν ∈ [0,1], all ℓ ≥ ℓ₀.

**Conclusion.** Fix η so small that (1.2) holds and η ≤ c₁τ_η = c₁/log²(1/η). Put F = F_η, τ = τ_η, δ₀ = c₁τ_η, P = X_τ(p_η), Q = X_τ(q_η). The solution is odd in x₁ (this symmetry is preserved), so Q is the mirror image of P and
 |P−Q| = 2(X_τ(p_η))₁ ≤ 1+η−2c₁τ_η ≤ 1−δ₀.
Along the trajectory dΦ/dt = −νΛΦ ≥ −Cνλ. So Φ(P,τ) ≥ ½−Cν, Φ(Q,τ) = −Φ(P,τ), and Φ(P,τ)−Φ(Q,τ) ≥ 1−C₀ν. ∎

### 1.4 Remarks
1. The same proof works on ℝ² (K(ω) in the class of C_c^∞ or Schwartz data).
2. *More information does not help.* The data used at the times t_n are r_n-dilates of one bump of size ≤ 1. Their L^p norms (p < ∞), their energy and their Hamiltonian ‖Λ^{−1/2}θ‖₂ tend to 0. So the conclusion stays true if K(ω_t) is replaced by its intersection with bounds ‖θ‖_p ≤ A_p, ‖Λ^{−1/2}θ‖₂ ≤ A (if these are small, the iteration has to start at a smaller r, and c, T₀ depend on them). Some versions of the method also use ‖θ(t)‖_∞ ≤ ‖θ₀‖_∞ and test only distances with ω(ξ) ≤ 2‖θ₀‖_∞ (so in Dabkowski–Kiselev–Silvestre–Vicol). This is the class K(ω_t)∩{osc θ ≤ A_∞}, A_∞ ≥ 1; the proof covers it with a_n = min(ω_{t_n}(r_n),A_∞) in place of ω_{t_n}(r_n).
3. *What the theorem does not say.* It does not give a lower bound for G. The data are chosen anew at every scale. It says that an improvement of e^{CM} must use the history of the solution: a set of the form {modulus of continuity + integral norms} is not enough.
4. *Same proof for other equations of the class of KNV.* Only the one-step Lemma 1 depends on the equation. So the limit e^{cM} of the method is common to SQG, Burgers and the equation of Córdoba–Córdoba–Fontelos, although the true growth can be different (Section 2).

### 1.5 The oscillation lemma of De Giorgi type with a fixed ratio of scales
**Proposition 5.** [proved] Let 0 < δ₁ ≤ ½ and 0 < δ < 1. Suppose that for all r ∈ (0,1] every smooth solution of (SQG_κ) on 𝕋²×[−r,0] with osc θ ≤ 1 satisfies osc_{B(x,δ₁r)}θ(·,0) ≤ 1−δ for all x. Then δ ≤ Cκ/δ₁.
*Proof.* θ(x,t) = f(x₁,t) with f_t+κ|D|f = 0 is a solution, since u·∇θ = 0. Let f(·,−r) be the square wave with the values ±½, smoothed at a scale ε. As e^{−κr|D|} is convolution with the Poisson kernel at height κr, f(δ₁r/2,0) ≥ ½−C(κr+ε)/(δ₁r). The oscillation on B(0,δ₁r) is ≥ 1−2C(κr+ε)/(δ₁r); let ε → 0. ∎
So an improvement of oscillation from one scale to the next *with a fixed ratio δ₁*, on cylinders of height r (the time in which the fluid crosses the ball), for data of oscillation A, gains at most the factor 1−Cκ/A; the iteration then gives a Hölder exponent ≤ C/M and a gradient bound not better than e^{cM}. *Restriction.* For ratios that tend to 0 with κ the proposition says less, and for δ₁ ≤ κ nothing. The scheme of Caffarelli and Vasseur as published (arXiv:math/0608447, Section 7, Step 1: C_pμ̃^{1−N/p}‖v‖_BMO must be small) uses a ratio ≲ 1/M and cylinders of height r in the normalization κ = 1, that is r/κ here; so it is not covered. Whether a step from the scale r to the scale cκr with a fixed gain is possible stays open here; it would give exp(C log²M). (Pointed out by a second reader.)
Together with Theorem 1′ (invariant Hölder balls, the way of Constantin–Vicol) this explains why the methods that compare one scale with the next one end at e^{CM}: they gain at one scale at most O(κ), and nothing is carried over from one scale to the next.

## 2. Theorem 2: for critical Burgers the exponential is the truth, and the method gives the exact rate

Critical Burgers on ℝ: θ_t + θθ_x + Λθ = 0, Λ = (−∂_x²)^{1/2}, data in C_c^∞(ℝ). The method of KNV applies word for word (Kiselev–Nazarov–Shterenberg 2008). Let
 G_B(M) = sup{ sup_{t≥0}‖θ_x(t)‖_∞/‖θ₀'‖_∞ : 0 < ‖θ₀‖_∞ ≤ M }.

**Theorem 2.** [proved] There are absolute constants c, C > 0 such that for M ≥ 2
 c M^{−3} e^{(π/2)M} ≤ G_B(M) ≤ C M^{π/2−1} e^{(π/2)M}.
So log G_B(M) = (π/2)M + O(log M). The upper bound comes from one preserved modulus of continuity. The same holds for smooth periodic data. (Upper bound: same proof. Lower bound: G_B is invariant under θ(x,t) → θ(λx,λt), so the period is irrelevant; extend the datum v₀ of 2.1 with the period P → ∞; the solutions converge locally uniformly together with one derivative.)

The number π/2 comes from an exact singular steady state: for β = 2κ/π and every α the odd function W(x) = sgn(x)(α+β log|x|) satisfies −WW' + κΛW = 0 for x ≠ 0.

### 2.1 Lower bound
Put κ = 1/M, v(x,t) = −κθ(x,κt). Then v_t − vv_x + κΛv = 0, and we need |v₀| ≤ 1. All functions are odd. For odd f and x > 0
 (2.1) Λf(x) = 2f(x)/(πx) + PV∫₀^∞(f(x)−f(y))k(x,y)dy, k(x,y) = (4/π)xy/(x²−y²)² > 0.

**The barrier.** Let κ ≤ ε < 1/20 (at the end ε = κ), μ = εκ, β = (2/π)(κ+μ), δ₀ = εκ/16, δ(t) = δ₀−μt, α(t) = (1−2ε)−4C₃κt (C₃ absolute, chosen below; no constant C_j depends on ε), A(s) = (2/π)arctan s and
 w(x,t) = A(x/δ)L, L = α+(β/2)log(x²+δ²), δ = δ(t), α = α(t).
For fixed α the function (x,δ) ↦ w is harmonic in the upper half-plane δ > 0 (it is α(1−2φ/π)+β(1−2φ/π)log|ζ|, ζ = x+iδ = |ζ|e^{iφ}). So
 (2.2) Λw = −∂_δw = (2/π)xL/(x²+δ²) − Aβδ/(x²+δ²), w_x = [(2/π)δL + Aβx]/(x²+δ²), w_t = μΛw+α'A.
*Claim 1.* If L ≥ (π/2)(κ+μ), then (κ+μ)Λw ≤ ww_x for x > 0.
Proof. Put s = x/δ. By (2.2) it is enough that (κ+μ)(2/π)s ≤ A[(2/π)L+Aβs], that is (κ+μ)s(1−A²)/A ≤ L. With t = arctan s ∈ (0,π/2), s(1−A²)/A = (π/2)(tan t/t)(1−4t²/π²) ≤ π/2, because tan t/t ≤ 1/(1−4t²/π²) (Becker–Stark inequality; equality at t = 0; by the products for sin and cos, (1−4t²/π²)tan t/t = Π_{k≥1}(1−t²/(kπ)²)/(1−t²/((k+½)π)²), and every factor is ≤ 1). ∎

**Cut-off.** Let Z ∈ C^∞(ℝ) be non-decreasing, Z = 0 on (−∞,½], Z = 1 on [¾,∞). For 0 ≤ t ≤ 1/16 let w̄(x,t) = max(w(x,t)−Z(x+2t),0) for 0 ≤ x ≤ 1, w̄ = 0 for x ≥ 1, extended oddly. L ≤ 1−2ε+(β/2)δ₀² ≤ 1 for x ≤ 1. So 0 ≤ w̄ ≤ A(x/δ) and w̄ = 0 for x ≥ ¾.
*Claim 2.* Let α(t)+β log δ(t) ≥ 2(κ+μ). At every x > 0 with w̄(x,t) > 0: w̄_t − w̄w̄_x + κΛw̄ ≤ −C₃κx < 0.
Proof. Let z(x,t) = Z(x+2t) for 0 ≤ x ≤ 1, z = max(1,w) for x > 1, z odd. Then w̄ ≥ w−z on (0,∞) with equality at the point x, so by (2.1) Λw̄(x) ≤ Λw(x)−Λz(x). As z = 0 on [0,3/8] and z(y) ≤ 2+log(1+y²), (2.1) gives −Λz(x) ≤ PV∫₀^∞(z(y)−z(x))k(x,y)dy ≤ C₁x for 0 < x < ¾. With (2.2) the left side is at most
 [(κ+μ)Λw−ww_x] + α'A − 2Z' + wZ' + zw_x − zZ' + κC₁x.
The bracket is ≤ 0 by Claim 1; −2Z'+wZ' ≤ 0 since w ≤ 1; zw_x ≤ C₂κx, because z ≠ 0 only for x ≥ 3/8, where w_x ≤ C(δ+β) ≤ Cκ. Let C₃ = C₁+C₂. Since A(x/δ) ≥ ½min(1,x/δ) ≥ x/2, α'A ≤ −2C₃κx. ∎

**Comparison.** Let v₀(x) = A(x/δ₀)χ(x), χ ∈ C_c^∞ an even cut-off, χ = 1 on [−1,1], 0 ≤ χ ≤ 1. Then |v₀| ≤ 1, |v₀'| ≤ C/δ₀, and v₀ ≥ w̄(·,0) for x > 0. Let v be the solution; it is odd, smooth, and v → 0 as |x| → ∞. By (2.1) and the maximum principle v > 0 for x > 0.
*Claim 3.* v ≥ w̄ on x > 0 as long as t ≤ 1/16 and α+β log δ ≥ 2(κ+μ).
Proof. Let t₁ be the last time up to which v ≥ w̄. If t₁ is not the end, then v = w̄ at some (x₀,t₁) with w̄(x₀,t₁) > 0 (as v > 0), or v_x = w̄_x at (0,t₁). [If v > w̄ on (0,¾] and v_x(0) > w̄_x(0) at t₁, then v ≥ w̄ a little longer.]
(i) At (x₀,t₁) with q = w−Z we have v_x = q_x, (v−q)_t ≤ 0 and Λ(v−w̄)(x₀) = −∫₀^∞(v−w̄)k(x₀,·)dy ≤ 0. So q_t ≥ v_t = vv_x−κΛv ≥ w̄q_x−κΛw̄, against Claim 2.
(ii) Let d = v−w̄; near x = 0 it is smooth and odd, d ≥ 0 for x > 0, d_x(0,t₁) = 0, so d = O(x³), and ∂_td_x(0,t₁) ≤ 0. With E = w̄_t−w̄w̄_x+κΛw̄ ≤ −C₃κx near 0 the equations give
 ∂_td_x(0) = v_x(0)²−w̄_x(0)²−κ∂_xΛd(0)−E_x(0) ≥ (4κ/π)∫₀^∞d(y)y^{−3}dy+C₃κ > 0, a contradiction. ∎

**Conclusion.** At t = 0, α+β log δ₀ ≥ 1−2ε−Cκ log(1/κ) ≥ ½ for small κ, since ε ≥ κ; as δ → 0 it tends to −∞. So there is t_e < δ₀/μ = 1/16 with α+β log δ = 2(κ+μ) at t_e, and Claim 3 holds up to t_e. Let δ_e = δ(t_e). Then v(δ_e,t_e) ≥ w(δ_e,t_e) = ½[α+(β/2)log(2δ_e²)] ≥ κ, while v(0) = 0. So ‖v_x(t_e)‖_∞ ≥ κ/δ_e, and
 log(1/δ_e) = (α(t_e)−2(κ+μ))/β ≥ (1−2ε−Cκ)·π/(2(1+ε)κ) ≥ (π/2)(1−3ε)/κ−C.
The ratio to ‖v₀'‖_∞ ≤ C/δ₀ is at least cεκ²e^{(π/2)(1−3ε)/κ}. With ε = κ = 1/M this is ≥ cM^{−3}e^{(π/2)M}. (For all κ ≤ κ₀; for the other M ≥ 2 use G_B ≥ 1 and change c.) ∎

### 2.2 Upper bound
Let b(s) = max(1/100,(4/π)(1−2/s)) for s > 0. Let ω(ξ) = (1/10)(ξ−½ξ^{3/2}) for 0 ≤ ξ ≤ 1, ω(1) = 1/20, and ω' = b(ω)/ξ for ξ ≥ 1.
*ω is concave:* ω'(1−) = 1/40 ≥ 1/100, and for ξ > 1 ω'' = b(b'−1)/ξ² < 0, because b' ≤ (8/π)/s² with s > 2 where b is not constant.
*ω is preserved.* By the lemmas of KNV (dissipation at a pair of points at distance ξ) and KNS it is enough that ωω'(ξ−) < D(ξ) for all ξ > 0, where πD(ξ) is
 ∫₀^{ξ/2}[2ω(ξ)−ω(ξ+2η)−ω(ξ−2η)]η^{−2}dη + ∫_{ξ/2}^∞[2ω(ξ)−ω(2η+ξ)+ω(2η−ξ)]η^{−2}dη,
and both integrands are ≥ 0.
(a) ξ ≤ 1. As ω'' is increasing on (0,1], ω(ξ+2η)+ω(ξ−2η)−2ω(ξ) ≤ 2η²ω''(ξ−) = −(3/40)η²ξ^{−1/2}. So D ≥ (3/(80π))ξ^{1/2} > ξ/100 ≥ ωω'.
(b) ξ > 1 and b(ω(ξ)) = 1/100. Concavity gives ω(2η+ξ)−ω(2η−ξ) ≤ ω(2ξ), so D ≥ (2/(πξ))(2ω(ξ)−ω(2ξ)). As b' ≤ 2/π, b ≤ 1/50 on [ω(ξ),ω(2ξ)], so ω(2ξ) ≤ ω(ξ)+1/50 ≤ (3/2)ω(ξ) and D ≥ ω/(πξ) > ω/(100ξ).
(c) ξ > 1 and b(ω(ξ)) = (4/π)(1−2/ω). For all r > 0, ω'(r) ≤ 4/(πr). So ω(2η+ξ)−ω(2η−ξ) ≤ (4/π)log((2η+ξ)/(2η−ξ)), and with ∫₁^∞log((σ+1)/(σ−1))σ^{−2}dσ = 2 log 2 we get D ≥ (4/(πξ))(ω−(4/π)log 2) > (4/(πξ))(ω−2) = ωω'.
*Conclusion.* Let ω(ξ_M) = 2M. Then log ξ_M = ∫_{1/20}^{2M}ds/b(s) ≤ C+(π/4)∫₃^{2M}s/(s−2)ds ≤ (π/2)M+(π/2)log M+C. Let ‖θ₀‖_∞ ≤ M, N₀ = ‖θ₀'‖_∞ and B > ξ_MN₀/(2M). By concavity ω(Bξ) > min(N₀ξ,2M), so θ₀ has the modulus ω(B·), which is preserved by scaling. Hence ‖θ_x(t)‖_∞ ≤ Bω'(0) = B/10, and G_B(M) ≤ ξ_M/(20M). ∎

## 3. Two facts for the lower side

### 3.1 The power 1 is the limit for a bounded strain
**Proposition 4.** [proved, elementary] Let θ be a smooth periodic solution of the critical SQG equation (κ = 1), ‖θ₀‖_∞ ≤ M, N(t) = ‖∇θ(t)‖_∞. At a point x with |∇θ(x,s)| = N(s) > 0 let e = ∇θ/|∇θ| and call c(x,s) = −e·(∂_eu)(x,s) the compression at x (the rate at which the velocity brings the level lines of θ together). If c(x,s) ≤ S at all such points for 0 ≤ s ≤ t, then N(t) ≤ max(N(0), C·M·S), C absolute.
*Proof.* Let N(t) = |∇θ(x,t)| and g = ∂_eθ ≤ N with e fixed. Then g_t + u·∇g = −(∂_eu)·∇θ − Λg, and −(∂_eu)·∇θ = c(x,t)N at x. For ρ > 0, Λg(x) ≥ (1/2π)∫_{|y−x|>ρ}(N−g(y))|x−y|^{−3}dy ≥ N/ρ − C₁M/ρ², by integration by parts. With ρ = 2C₁M/N, Λg(x) ≥ N²/(4C₁M). So D⁺N ≤ SN − N²/(4C₁M). ∎
So a gradient above K·C·M·N(0) needs, at some earlier time, a compression above K·N(0) at the points where the gradient is largest. (The full gradient of u is always large in a thin front, because of the shear along the front; the shear does not count.) In constructions in which one front is compressed by a flow whose strain keeps the size of the initial gradient (up to logarithms), in particular in Theorem A of the sheet and in Theorem 4 below, the exponent 1 is not passed by this mechanism. A growth faster than every power needs an unbounded number of generations of stronger and stronger strains, each of which gains at most the factor CM.

### 3.2 Stable hyperbolic points with unlimited supply
**Theorem 3.** [proved] Let F ∈ C^∞(ℝ) be odd, non-decreasing, F(s) = 1 for s ≥ 1. There is a function ψ ∈ C^∞(ℝ²), odd in x and odd in y, such that θ = F(ψ) is a bounded smooth steady solution of the inviscid equation u·∇θ = 0, u = ∇^⊥Λ^{-1}θ = ∇^⊥ψ, and
 (a) ψ_y > 0 for x > 0 (all y) and ψ_x > 0 for y > 0 (all x). So u₁ < 0 for x > 0: the fluid moves everywhere towards the line x = 0, and it leaves along this line;
 (b) O = (0,0) is a hyperbolic point, ∇u(0) = diag(−λ,λ), λ = (6/π)∫_{x,y>0}xy|z|^{−5}F(ψ)dz > 0;
 (c) (stability in the class of functions that are odd in x, no symmetry in y) for all f ∈ C_c^∞(ℝ²) that are odd in x, Q(f) := ⟨f,Λf⟩ − ∫F'(ψ)f² ≥ 0, and for the linearized equation ζ_t + u·∇ζ + ∇^⊥h·∇θ = 0, h = Λ^{-1}ζ, the conserved quantity
 𝒜(ζ) = ½∫ζ²/F'(ψ) − ½⟨ζ,h⟩ is equal to ½∫(ζ−F'(ψ)h)²/F'(ψ) + ½Q(h) ≥ 0 (for ζ ∈ C_c^∞, odd in x, supported in {F'(ψ) > 0}).

*Why it matters.* The earlier constructions use cellular flows. There the fluid near a saddle comes back after a time ~ log(1/b), and in every symmetry class with a non-zero plateau at the saddle the energy–Casimir form has negative directions. Here the saddle is fed from infinity along the x-axis for ever, F may vanish on [−s₀,s₀] (a flat plateau along the whole incoming axis), and the form is non-negative in the class in which a front may sit on the outgoing axis x = 0.

### 3.3 Proof of Theorem 3
*Notation.* 𝖰 = {x > 0, y > 0}, H = {x > 0}; X(x,y) = (−x,y), Y(x,y) = (x,−y). For bounded θ, odd in x and in y,
 (Λ^{-1}θ)(z) = (1/2π)∫_𝖰 G(z,z')θ(z')dz', G(z,z') = |z−z'|^{-1}−|z−Xz'|^{-1}−|z−Yz'|^{-1}+|z+z'|^{-1}.
From r^{-1} = π^{−1/2}∫₀^∞s^{−1/2}e^{−sr²}ds, G = π^{−1/2}∫₀^∞s^{−1/2}(e^{−s(x−x')²}−e^{−s(x+x')²})(e^{−s(y−y')²}−e^{−s(y+y')²})ds. So G > 0 on 𝖰×𝖰. Also G ≤ C xx'yy'|z'|^{−5} for |z'| ≥ 2|z|. So the integral converges, |Λ^{-1}θ(z)| ≤ C|z|‖θ‖_∞, and Λ^{-1}θ is the locally uniform limit of Λ^{-1}(θχ(·/R)); the same holds for the gradients. So ∇^⊥Λ^{-1}θ is the SQG velocity of θ.

*Existence.* Let W = Λ^{-1}(sgn x sgn y); W > 0 on 𝖰, W = 0 on the axes, W(rz) = rW(z), and W(1,s)/s → ∞ as s → 0+ (logarithm). For ψ odd in x, y and ≥ 0 on 𝖰 put 𝒯ψ = Λ^{-1}F(ψ). As G > 0 and F is non-decreasing, 𝒯 is monotone on 𝖰, and 𝒯ψ ≤ W.
*Subsolution.* Let D_a = {z ∈ 𝖰: W(z) ≥ a} = aD₁ and w_a = Λ^{-1}1_{D_a} (odd extension). Then w_a(az) = a w₁(z). Claim: c₁ := inf_{D₁}w₁ > 0. The bounded parts of D₁ are compact in 𝖰, and w₁ > 0 is continuous. For |z| → ∞ in D₁: w₁(z) = W(z)−Λ^{-1}1_{𝖰∖D₁}(z) ≥ 1−Λ^{-1}1_{𝖰∖D₁}(z), and the last term tends to 0: the part of 𝖰∖D₁ in {|z'| < R} contributes O_R(1/|z|); the rest lies in two strips along the axes of width η_R → 0, and a strip of width η contributes at most (1/π)∫₀^η log|(y+y')/(y−y')|dy' ≤ Cη. This proves the claim. For a = 1/c₁ we get w_a ≥ 1 on D_a, so F(w_a) = 1 there and 𝒯w_a ≥ w_a. Also w_a ≤ W.
So ψ₀ = W, ψ_{n+1} = 𝒯ψ_n is a decreasing sequence with ψ_n ≥ w_a, and ψ = lim ψ_n satisfies ψ = 𝒯ψ ≥ w_a > 0 on 𝖰. Local regularity (Λ^{-1} gains one derivative) gives ψ ∈ C^∞. With θ = F(ψ), u·∇θ = F'(ψ)∇^⊥ψ·∇ψ = 0.

*(a)* If θ is bounded, odd in x and y, and non-decreasing in y for x > 0, then Λ^{-1}θ has the same monotonicity: for h > 0 the function d = θ(·+he₂)−θ is odd in x, ≥ 0 on H, ∫d(x',y')dy' ≤ 2h‖θ‖_∞, and
 Λ^{-1}θ(z+he₂)−Λ^{-1}θ(z) = (1/2π)∫_H(|z−z'|^{-1}−|z−Xz'|^{-1})d(z')dz' ≥ 0 for z ∈ H
(convergence: the kernel is O(xx'|z'|^{−3})). By induction ψ_n and ψ are non-decreasing in y for x > 0. So φ := ψ_y ≥ 0 on H and φ = (1/2π)∫_H(|z−z'|^{-1}−|z−Xz'|^{-1})∂_yθ dz' with ∂_yθ = F'(ψ)φ ≥ 0, not identically 0. Hence φ > 0 on H, φ(z)/x has a positive limit at x = 0, and Λφ = F'(ψ)φ. By symmetry ψ_x > 0 for y > 0.
*(b)* ∂_x∂_y at z = 0 of the four terms of G gives 12x'y'|z'|^{−5}. The integral converges at 0, since F(ψ) ≤ Cψ ≤ C'xy there.
*(c)* Let k(z) = 1/(2π|z|³), k⁻(z,z') = k(z−z')−k(z−Xz') > 0 on H×H, e(z) = 2∫_Hk(z−Xz')dz'. For odd f: Λf(z) = PV∫_H(f(z)−f(z'))k⁻dz'+e(z)f(z) on H, so ⟨f,Λf⟩ = ∬_{H²}(f−f')²k⁻+2∫_He f². Let g = f/φ on H (bounded, with compact support). From (gφ−g'φ')² = φφ'(g−g')²+(φ−φ')(g²φ−g'²φ') and the symmetry of k⁻,
 ⟨f,Λf⟩ = ∬_{H²}φφ'(g−g')²k⁻dzdz' + 2∫_Hg²φΛφ = ∬_{H²}φφ'(g−g')²k⁻dzdz' + ∫_{ℝ²}F'(ψ)f².
So Q(f) = ∬_{H²}φφ'(g−g')²k⁻ ≥ 0; it vanishes only if f is a multiple of ψ_y, the translation in y.
With J(a,b) = ∇^⊥a·∇b the linearized equation is ζ_t = −J(ψ,ζ−F'(ψ)h). For q = ζ/F'(ψ), 𝒜' = ∫(q−h)ζ_t = −∫(q−h)F'(ψ)J(ψ,q−h) = 0. The formula for 𝒜 follows from ⟨h,Λh⟩ = ∫ζh. (For t > 0 the solution has no compact support, since h is not local. But q satisfies q_t = −J(ψ,q)+J(ψ,h), so q stays smooth and bounded, ζ stays supported in {F'(ψ) > 0}, and q = O(|z|^{−3}log|z|) far away in the strips; this justifies the integrations by parts. Q(h) ≥ 0 for h = Λ^{−1}ζ follows by density in H^{1/2}, as h = O(|z|^{−2}), ∇h = O(|z|^{−3}).) ∎

### 3.4 Perturbations of any size
**Theorem 3 (d).** [proved] Let Φ*(p) = ∫₀^pF, Φ(q) = sup_p(pq−Φ*(p)) for |q| ≤ 1, D(q,p) = Φ(q)+Φ*(p)−pq ≥ 0. Let θ be smooth, odd in x, |θ| ≤ 1, ζ = θ−F(ψ) ∈ C_c^∞(ℝ²), h = Λ^{-1}ζ, and
 𝒜(θ) = ∫[Φ(θ)−Φ(F(ψ))−ψζ] − ½∫ζh.
Then 𝒜(θ) = ∫D(θ,ψ+h) + 𝒬(h) with 𝒬(h) ≥ 0, and 𝒬(h) = 0 only if ψ+h is a translate of ψ in y. As long as a smooth solution of the inviscid equation with ζ compactly supported (more generally decaying) exists, 𝒜 is constant along it.
*Proof.* Since Φ(F(ψ))+Φ*(ψ) = ψF(ψ), the definition of D gives Φ(θ)−Φ(F(ψ))−ψζ = D(θ,ψ+h)+ζh−R, R = Φ*(ψ+h)−Φ*(ψ)−F(ψ)h. As ∫ζh = ⟨h,Λh⟩, the formula holds with 𝒬(h) = ½⟨h,Λh⟩−∫R.
*𝒬 ≥ 0 (calibration by the translates).* First let h ∈ C_c^∞(ℝ²), odd in x; then all integrals below converge absolutely (near the diagonal after symmetrization). For σ ∈ ℝ let ψ^σ(x,y) = ψ(x,y−σ), φ^σ = −∂_σψ^σ > 0 on H; Λψ^σ = F(ψ^σ). For x > 0, ψ(x,·) increases from −∞ to ∞ (as y → ∞, ψ ≥ w_a and w_a(x,y) → ∞ logarithmically). So for z ∈ H there is exactly one Y(z) with ψ^{Y(z)}(z) = ψ(z)+h(z). For z, z' ∈ H put a = ψ^{Y}(z), b = ψ^{Y'}(z'), and write Λψ^σ(z) = ∫_H(ψ^σ(z)−ψ^σ(z'))k⁻dz'+eψ^σ(z) in 2∫_H[Φ*(ψ+h)−Φ*(ψ)] = 2∫_H∫₀^{Y(z)}Λψ^σ(z)∂_σψ^σ(z)dσdz. With ½⟨f,Λf⟩ = ½∬_{H²}(f−f')²k⁻+∫_He f² the terms with e cancel, and after symmetrization
 𝒬(h) = ∬_{H²}k⁻(z,z')G(z,z')dzdz',
 G = ½(a−b)²−½(ψ(z)−ψ(z'))²−∫₀^{Y}(ψ^σ(z)−ψ^σ(z'))∂_σψ^σ(z)dσ−∫₀^{Y'}(ψ^σ(z')−ψ^σ(z))∂_σψ^σ(z')dσ.
G = 0 for Y = Y' (its derivative along Y = Y' = σ vanishes), and ∂_YG = (ψ^Y(z')−ψ^{Y'}(z'))∂_Yψ^Y(z). So for Y ≥ Y' G = ∫_{Y'}^{Y}φ^σ(z)∫_{Y'}^{σ}φ^τ(z')dτdσ ≥ 0, and symmetrically for Y < Y'. Equality for all pairs means that Y is constant.
For h = Λ^{−1}ζ, ζ ∈ C_c^∞ odd in x, some of these integrals converge only conditionally (h ~ mx|z|^{−3} at infinity). Take h_n = hχ(·/n) with a cut-off function χ. As h ∈ H¹ and |R| ≤ Ch², 𝒬(h_n) → 𝒬(h), so 𝒬(h) ≥ 0. If 𝒬(h) = 0, Fatou's lemma gives ∬k⁻G = 0 for h, and Y is constant.
*Conservation.* With P = ψ+h we have θ_t = −J(P,θ). The function Φ(θ) is transported, so ∫[Φ(θ)−Φ(F(ψ))]dz does not change, and the rest gives 𝒜' = −∫(ψ+h)θ_t = ∫PJ(P,θ) = ∫J(½P²,θ) = 0. ∎
*Remark.* So these flows are formally stable in the class "odd in x", modulo translations along the line x = 0: 𝒜 is conserved, 𝒜 ≥ c‖θ−F(ψ+h)‖²_{L²}, and 𝒬 vanishes only at translates. (A bound for the distance to the translates does not follow on the plane.) For the use in N165 one needs this with viscosity and for times ~ log(1/κ). On the plane this is not done (the translation has no spectral gap there); on a long cylinder it is done in Sections 7.1–7.3.

## 4. Bearing on the question, and what stays open

**4.1 Upper side.** The proofs that give e^{CM} improve the oscillation from one dyadic scale to the next and use only the bounds at the present time (moduli of continuity) or on one parabolic cylinder (De Giorgi). For moduli of continuity the gain per scale is at most O(κ) = O(1/M) (Theorem 1), and so it is for an oscillation lemma with a fixed ratio of scales (Proposition 5). To pass from the oscillation 2M at the scale M/‖∇θ₀‖ to the linear regime one needs ~M scales, so the result is e^{cM}. The one-step loss is real for SQG (Lemma 1), not only for general drifts. An upper bound e^{o(M)} must use that the configuration which loses at the scale r cannot be followed at once by the same configuration at the scale r/2. No such argument is known.

**4.2 The model.** For Burgers the configurations can follow each other: new fluid with full amplitude arrives at the front all the time. The method then gives the truth, with the exact constant. In the family u = ∇^⊥Λ^{-1}θ+εθe₁, 0 < ε ≤ 1 (all in the class of KNV with uniform constants; not divergence free), functions of x₁ alone solve Burgers with the factor ε, so the growth is at least e^{cεM}. So no polynomial bound for SQG can follow from an argument that is stable under these small changes of the law for the drift.

**4.3 Lower side** (all [heuristic] except Theorems 3, 4 and Proposition 4).
- *One compression* by a strain of the size of the initial gradient gives at most M¹ (Proposition 4), and Theorem 4 reaches every exponent below 1. So the exponent 1 is where constructions with one compression end. The limit 2/3 of Theorem A of the sheet came from the change of the plateau by the viscosity, from fluid that returns to the saddle, and from the interaction of the front with itself; Section 7.10 says how each of them is removed.
- *Why the front has to be monotone.* A layer of amplitude b and width h whose profile is not monotone amplifies perturbations at the scale h at the rate b/h (Kelvin–Helmholtz). For h ~ κ^{1−ε} this is a growth by exp(κ^{−1+…}); so rounding errors of size κ^N are not harmless. For a monotone profile the density p (Section 7.7) gives stability with errors κ. Every construction with several compressions has to face this point, since the filaments that it produces are not monotone.
- *Two generations: what an exponent above 1 needs.* Let a front F₁ with the jump J, the core value m ≠ 0 (m ≪ J) and the thickness h₁ run into a line of oddness at a point O. There it meets its mirror image; the strain becomes S ~ J/h₁, and because of the core value the oddness makes a jump 2m on the line, which S compresses: gradient ~ mS/κ. So one needs S ≫ N(0) = initial gradient. F₁ has to be made by another hyperbolic point O₁, by compression, from content that is c₊ on one side and c₋ on the other side of its outflow axis.
 (a) *O₁ on a line of oddness does not work.* (In the background of Section 7.1 the point O' = (πL,0) is of this kind; its outflow axis leads to O.) There J changes its sign across the line. So F₁ itself makes a strain J/ρ at the distance ρ from O₁; within the distance J of O₁ (up to logarithms) the fluid is replaced after the time log(1/J)/λ by fluid from the neighbourhood of the line of oddness, where the content is 0. Hence h₁ ≥ w₀J, w₀ = initial thickness, and S ≲ J/w₀ ≤ N(0): no gain.
 (b) *So O₁ must lie off the lines of oddness.* Then J is constant along F₁, O₁ is only shifted by O(J log), and it can work for a long time. But then ψ_x and ψ_y both vanish at O₁, both translations change their sign in the fundamental domain, and the energy–Casimir form of the background has a negative direction. One needs a background with such a point in which perturbations grow more slowly than the compression acts. (For the cellular flow of the proof for α < 2/3 the bound is 0.18 times the strain, in one symmetry class.)
 (c) *The collision* has to be followed for a power of 1/κ of turnover times h₁/J, while h₁ decreases slowly. The steady collision states θ = F(ψ)+(J/2)P(ψ/q), P odd and increasing, exist and are stable in the class "odd in x" (as in Lemmas 7.1, 7.2).
 *A tool for (c)* [proved, elementary; "no trapping"]. Let Θ = c−d in the quarter plane Q = {x,y > 0}, odd in x and in y, c > 0 constant, 0 ≤ d ≤ c, d with compact support at t = 0 (then ∫d|z|dz < ∞ for all t) and transported without dissipation by u = ∇^⊥ψ, ψ = ψ_e+Λ^{-1}Θ, where ψ_e is a given stream function, odd in x and y, with (∂_x+∂_y)ψ_e ≥ 0 on Q. Let ψ₁ = Λ^{-1}(sgn x sgn y). Then
 d/dt ∫_Q d·(y−x) dz ≥ ∫_Q d·[(∂_x+∂_y)ψ_e + (c/2)(∂_x+∂_y)ψ₁] dz ≥ 0.
 So the fluid with low values moves on, in the mean, from the incoming to the outgoing axis. As ∂_xψ₁ = (2/π)arsinh(y/x), ∂_yψ₁ = (2/π)arsinh(x/y), (∂_x+∂_y)ψ₁ ≥ (4/π)log(1+√2) > 1.12; since ∫d is conserved, the low values cannot all stay in |z| ≤ R for a time longer than 3.6R/c. *Proof.* The left side is ∫d(ψ_x+ψ_y). The kernel of Λ^{-1} on Q is G = (2π)^{-1}(1/r−1/r_x−1/r_y+1/r_{xy}), where r_x² = (x+x')²+(y−y')², r_y² = (x−x')²+(y+y')², r_{xy}² = (x+x')²+(y+y')². So (∂_x+∂_{x'})G = π^{-1}(x+x')(r_x^{-3}−r_{xy}^{-3}) ≥ 0, and the same for y. With ψ_d = ∫_QGd': ∫d(∂_x+∂_y)ψ_d = ½∬dd'(∂_x+∂_{x'}+∂_y+∂_{y'})G ≤ (c/2)∫_Qd∫_Q(∂_x+∂_{x'}+∂_y+∂_{y'})G dz'dz = (c/2)∫d(∂_x+∂_y)ψ₁, because d' ≤ c and ∫∂_{x'}G dx' = ∫∂_{y'}G dy' = 0. Insert ψ = ψ_e+cψ₁−ψ_d. ∎
 *Why the class matters.* A front on a line of oddness has the core value 0 and gives no jump at the next saddle; so in classes defined by reflections there are at most two generations.
- *Seeds from the datum* give at most two generations: let R₁ < R₂ < … be the total stretchings of the successive strips. The wave that makes strip j+1 roll up has the wave number ~R_{j+1}² at time 0; its damping exp(−κR_{j+1}²) must be made up by the growth exp(cR_{j+1}/R_j). So R_jR_{j+1} ≤ 1/κ.
- *More generations* need structure that the flow makes itself. Two counts, both only heuristic. (1) The numerical cascades of filaments (Scott–Dritschel 2014) suggest a fixed factor in the scale per generation at a loss O(κ) of the amplitude; that would be growth e^{cM}. (2) If the new front of each generation is made by the dissipation limit of the strain of the generation before, the scale drops by a factor ~ κ and the amplitude by a fixed factor; then ~ log(1/κ) generations are possible and log G(M) ~ (log M)². The missing step in the remark after Proposition 5 (from the scale r to the scale cκr with a fixed gain) would give the same size as an upper bound. In both counts G is larger than every power of M. There is no proof.

**4.4 Open.** The true growth of G; in particular whether G is bounded by a power of M. Now known: c_αM^α ≤ G(M) ≤ Ce^{CM} for every α < 1. The next step would be an exponent above 1; what is missing for it is listed in (b) and (c) of 4.3.

## 5. Literature and credit
Read: Kiselev–Nazarov–Volberg (Invent. Math. 167 (2007); arXiv:math/0604185); Kiselev–Nazarov–Shterenberg, *Blow up and regularity for fractal Burgers equation*, Dyn. Partial Differ. Equ. 5 (2008), 211–240, arXiv:0804.3549 (Section 3); Kiselev, *Regularity and blow up for active scalars*, Math. Model. Nat. Phenom. 5 (2010), 225–255, arXiv:1009.0540 (Sections 2, 3); Choi, Nonlinearity 36 (2023); M. Caselli, arXiv:2608.24375 (2026). From the sheet: Miao–Xue, DKSV, Constantin–Vicol, Silvestre–Vicol–Zlatoš.
- The definition "the evolution preserves ω" is the one of Kiselev's survey (Section 2 there), also for moduli that depend on time.
- *Theorems 1, 1′:* no statement on the limits of the method was found (web search of 29 December, four phrasings). For passive scalars with a given divergence-free drift the bound C/‖u‖_∞ for the Hölder exponent is Silvestre–Vicol–Zlatoš (ARMA 207 (2013), Remark 3.7); Proposition 1 of `sqg-gradient-growth-5/NOTE.md` is of this type. New as far as we can tell: the statement for the SQG equation itself (drift and scalar are the same function), the restart at every scale, families that depend on time.
- *Proposition 5:* elementary; we did not find it stated.
- *Theorem 2:* upper bound with some constant: KNS, Corollary 3.5. That the critical case has an exponentially small scale is remarked in lecture notes of A. Boritchev. New as far as we can tell: the lower bound, the constant π/2 on both sides, the singular steady states sgn(x)(α+β log|x|), β = 2κ/π, and the barrier.
- *Theorem 3:* saddle-shaped solutions of semilinear equations with the half-Laplacian are known for bistable nonlinearities (E. Cinti, Ann. Sc. Norm. Super. Pisa 2013). The calibration of nonlocal functionals by a foliation is X. Cabré, I. U. Erneta, J.-C. Felipe-Navarro, Adv. Calc. Var. 17 (2024), 1067–1093, arXiv:2211.16536; our computation is the version for functions that are odd in x. Traveling pairs for (g)SQG, odd about their axis, and their orbital stability: P. Gravejat, D. Smets (IMRN 2019); D. Cao, G. Qin, W. Zhan, C. Zou (IMRN 2023, 4761–4804). The energy–Casimir functional is Arnold's. New as far as we can tell: these steady SQG flows and their stability in the class "odd in x". (Only a short search was made.)
- *Theorem 4:* builds on the proof for α < 2/3 (`sqg-gradient-growth-4`): the density p with its convexity argument for the dissipation and the barrier lemma are taken from there (p is, up to the sign, the finite-amplitude wave activity of Killworth–McIntyre 1985 and McIntyre–Shepherd 1987; pseudomomentum and Casimirs). New here: the background on a long cylinder with a quantitative coercivity (Lemma 7.2), the datum without a plateau, the comparison front that depends on both variables and contains the self-interaction to a high order (Sections 7.5, 7.6), p for such fronts, and the energy 𝓔. The use of the antisymmetry of ∂_yΛ^{-1} with the weight 1/B_x is the analogue of the cancellation for the hydrostatic Euler equations under the Rayleigh condition (Brenier; Masmoudi–Wong). New as far as we can tell: Theorem 4 itself (search of 29 December; no lower bound beyond the ones of the sheet was found).
- *Proposition 4:* contained in the nonlinear maximum principle of Constantin–Vicol.

## 6. What an auditor should attack first
*Theorem 4:*
(a) Lemma 7.2, Step 1 (ii): the sign of the bracket for −πL/2 < x' < 0, and that log L beats 2 sup F'; Step 2: |J| ≤ 1/8.
(b) Proposition 7.3: that every error of the weighted functional has a factor ν and that the factors 𝒦 do not depend on ν; the cubic term for y₀ far away; the choice of Y.
(c) Lemma 7.4 (i): t_*, and the part of v_i^− near E_i.
(d) Lemma 7.5 (iii): ∂_xX(0) > 0 for trajectories that come from the far part of the outflow arm.
(e) Lemma 7.6 and 7.7 (a): that the class with the weight H is preserved by the flow, by κΛ/(κ/h) and by u[·]·∇; that only finitely many derivatives are used.
(f) Lemma 7.9 (b): the derivatives of p when B depends on y, the identity for the dissipation, and the terms with z' ∉ 𝒟.
(g) Proposition 7.11, item 2, main term: the antisymmetry and Lemma 7.10 (i); the sign of the flux at r₁ < |x| < 2r₁.
(h) Proposition 7.12: the comparison κ²b against κ^{2−2ε}b.
*The other results:*
1. Lemma 1: that all constants are uniform in the period ℓ and in ν ∈ [0,1]; the order of the choices (first η small, then τ_η = log^{−2}(1/η), and η ≤ c₁τ_η); (F1)–(F3).
2. Theorem 1: that θ⁰ = aF(·/r) lies in K(ω_s) uses the concavity of ω_s only; a method with moduli that are not concave is not covered.
3. Theorem 2, Claim 2: the comparison of w̄ with w−z on the whole half-line (z = max(1,w) for x > 1), and the sign of the terms with Z'. Claim 3 (ii): the touching at x = 0.
4. Theorem 2, upper bound: case (b), and the use of the lemma of KNV with the one-sided derivative at ξ = 1.
5. Theorem 3: the claim c₁ > 0 (behaviour of D₁ along the axes); the derivation of the formula for 𝒬(h) and the approximation of h = Λ^{-1}ζ by functions with compact support.

## 7. Theorem 4: G(M) >= c_α M^α for every α < 1   [proved; self-checked]

**Theorem 4.** For every α < 1 there are c_α, M_α > 0 with G_T(M) >= c_α M^α for M >= M_α. (Known before: α < 2/3. Since G_T(M) <= G_R(2M), the same holds on the plane.)

### 7.0 Conventions
Equation: Θ_t + u·∇Θ + κΛΘ = 0, u = ∇^⊥Λ^{-1}Θ, ∇^⊥ = (−∂_y,∂_x), |Θ| <= 1, κ small, 𝓛 = log(1/κ). Fix ε in (0,1/10). Parameters: L = 𝓛², b = κ^ε. S = (R/2πLZ) × R, D = (0,πL) × R, d(x) = min(x, πL−x, 1). "Odd" means odd in x (hence also odd about x = πL); the class of odd functions is preserved. 𝒦 denotes factors >= 1 that are at most exp((log 𝓛)^C) with C depending only on ε and on the numbers of derivatives; they may change from line to line. So 𝒦 <= κ^{-ε'} for every ε' > 0 if κ is small, and every power of L, 𝓛 is a 𝒦.
We show: there is an odd datum on S with |Θ_0| <= 1, |∇Θ_0| <= 𝒦 and sup_{t<=t1}|∇Θ(t)| >= κ^{-1+3ε}, where t1 <= C𝓛 (Proposition 7.12). Section 7.9 goes from S to the torus and to G.
**Standing assumption (7.0):** |∇Θ(t)| <= κ^{-1} on [0,t1]; otherwise there is nothing to prove.

On odd functions Λ^{-1} and Λ have on D the kernels G(z,z') = ∫_0^∞(πt)^{-1/2}h_t dt and −k(z,z'), k = c∫_0^∞t^{-3/2}h_t dt (h_t = Dirichlet heat kernel of D), both G, k > 0:
 Λf(z) = ∫_D k(z,z')(f(z)−f(z'))dz' + β(z)f(z), β >= c/min(x,πL−x) >= c/d(x) − C. (7.1)
Bounds for r = |z−z'|: G <= C r^{-1}min(1, xx'/r²), k <= C r^{-3}min(1, xx'/r²) (and the same with πL−x), and both have the extra factor e^{-c r/L} for r >= L.
F: R → [−1,1] is a fixed smooth odd non-decreasing function, F = 0 on [0,1], F = 1 on [2,∞).

### 7.1 The background
**Lemma 7.1.** For L >= L0 there is a smooth ψ on S, odd in x, odd in y, even about x = πL/2, with Λψ = F(ψ) and
(a) ψ_y > 0 in D; ψ_x > 0 for 0 < x < πL/2, y > 0;
(b) ψ >= 2 on A = {C0 <= x <= πL−C0, y >= C0};
(c) |ψ| <= CL, |∇ψ| <= C log L, |∂^jψ| <= C_j(log L)^{C_j}; ψ_x >= c log min(y,L) for 0 <= x <= C0, y >= C0²;
(d) λ_s := ψ_xy(0,0) satisfies c <= λ_s <= C log L.

Proof. For functions odd in x and y, Λ^{-1} has a positive kernel on Q = (0,πL)×(0,∞). So φ → Λ^{-1}F(φ) is monotone (order on Q). Let ψ^0 = Λ^{-1}(sgn(y)sgn(sin(x/L))), ψ^{n+1} = Λ^{-1}F(ψ^n). Since F <= 1 the sequence decreases on Q and is >= 0. If ψ^n >= 2 on A then F(ψ^n) >= 1_A on Q, so ψ^{n+1} >= Λ^{-1}1_A, and by scaling Λ^{-1}1_A >= c1 C0 >= 2 on A for large C0 (the heat kernel of Q is bounded below for times in [1/4,1] and points at mutual distance <= 1/2 and at distance >= 1 from the boundary). The limit ψ solves the equation and has (b). ∂_yψ^0 >= 0 in D and ∂_yψ^{n+1} = Λ^{-1}(F'(ψ^n)∂_yψ^n) >= 0 in D because G > 0. So ψ_y >= 0 and ψ_y = Λ^{-1}(F'(ψ)ψ_y) > 0 in D. The same argument in the cell (0,πL/2)×(0,∞) with functions even about x = 0, odd about x = πL/2 and odd in y gives ψ_x > 0. (c) |F(ψ)| <= 1 gives |ψ| <= CL and a log-Lipschitz bound with constant C log L; then F(ψ) is Hölder continuous and one bootstraps. Lower bound of ψ_x: on functions that are even about x = 0, odd about x = πL/2 and odd in y, Λ^{-1} has a positive kernel G_N, and ψ_x = Λ^{-1}(Vψ_x), V = F'(ψ), is of this class. For 0 <= x,x' <= C0, y >= C0² and |y−y'| <= c'min(y,L) the heat kernel of the corresponding quarter gives G_N(z,z') >= c/(C0+|y−y'|). For y' >= C0 we have ∫_0^{C0}Vψ_x dx' = F(ψ(C0,y'))−F(0) = 1. So ψ_x(z) >= c∫_{|y'−y|<c'min(y,L)}(C0+|y−y'|)^{-1}dy' >= c log min(y,L). (d) ψ_xy(0) = (3/2π)∫x'y'|z'|^{-5}F(ψ(z'))dz' (kernel made periodic in x') has a non-negative integrand; A gives the lower bound; F(ψ) = 0 for |z'| < c/log L gives the upper bound. □

### 7.2 Coercivity
Let V = F'(ψ) >= 0 and Q(f) = <Λf,f> − ∫_S V f² for odd f in H^{1/2}(S). Differentiating Λψ = F(ψ): Λψ_y = Vψ_y and Λψ_x = Vψ_x.

**Lemma 7.2.** For every odd f there is a number a with ||f − aψ_y||²_{H^{1/2}} <= 𝒦 Q(f).

Proof. Y0 = L(log L)^4, B0 = D ∩ {|y| <= Y0}. For functions on D the operators act on the odd extension.

*Step 1 (the arms).* Let τ(x) = 1 for x <= πL/8 and x >= 7πL/8, τ = 0 for πL/4 <= x <= 3πL/4, |τ^{(j)}| <= C_jL^{-j}, and h = |ψ| + τ|ψ_x| on D. Claim: (Λ−V)h >= 1/2 for |y| >= Y0/4. By symmetry let y > 0, x <= πL/2.
 (i) |ψ| = ψ for y > 0, so Λ|ψ|(z) = F(ψ) − 2∫_{y'<0} k(z,z')|ψ(z')|dz' >= F(ψ) − e^{−c log²L}, by the exponential decay of k.
 (ii) Let E = ψ_x (even about x = 0; E > 0 for |x| < πL/2, y > 0) and let H be the odd extension of τ|E|. Since ΛE = VE and H = τE at z, 
 (Λ−V)H(z) = ∫_S K(z−z')[τ(x)E(z') − H(z')]dz', K = periodic kernel of Λ.
 For y' > 0, −πL/2 < x' < 0 the bracket is (τ(x)+τ(x'))E(z') >= 0. For y' > 0, 0 < x' < πL/2 it is (τ(x)−τ(x'))E(z'), and its integral is O((log L)^C/L) (Taylor expansion of τ and E for |z−z'| < 1). For y' > 0 and |x'| > πL/2, and for y' < 0, the bracket is O(log L) and vanishes unless |z−z'| >= cL [if x > 3πL/8 then τ(x) = 0, and H(z') ≠ 0 only for |x'| >= 3πL/4], so the integral is O(log L/L). Hence
 (Λ−V)H(z) >= ∫_{y'>0, −πL/8<x'<0}K(z−z')E(z')dz' − (log L)^C/L.
 If x <= C0, then E >= c log L for |x'| <= C0 near y (Lemma 7.1(c)), and the integral is >= c log L ∫_0^{C0}(x+x')^{-2}dx' >= c' log L. As F(ψ) − Vψ >= −2 sup F', we get (Λ−V)h >= c' log L − C >= 1 for large L. If x >= C0, then ψ >= 2, V = 0, F(ψ) = 1, and (Λ−V)h >= 1 − o(1).

*Step 2.* Let φ0(y) = 0 for |y| <= Y0/2, = 1 for |y| >= Y0, |φ0^{(j)}| <= C_jY0^{-j}, and W = ψ_y + φ0h > 0 on D. Then
 (Λ−V)W = φ0(Λ−V)h + J, J(z) = ∫_D k(z,z')(φ0(y)−φ0(y'))h(z')dz'.
 From h <= C(1+x)log L, |h_y| <= (log L)^C and k <= Cr^{-3}min(1,xx'/r²)e^{−cr/L} we get |J| <= CL(log L)³/Y0 <= 1/8 and |J| <= (log L)^C d(x)log(2/d(x)). [For r < 1 use φ0(y)−φ0(y') = φ0'(y)(y−y') + O(r²Y0^{-2}) and that k is even in y−y'.] So (Λ−V)W >= 1/4 for |y| >= Y0, and (Λ−V)W >= −|J| on B0.

*Step 3 (lower bounds on B0).* For t >= L² the Dirichlet heat kernel is >= cL^{-3} d(x)d(x') e^{−t/L²}t^{-1/2}e^{−(y−y')²/4t}. With t ~ LY0 this gives G, k >= 𝒦^{-1}d(x)d(x') on B0×B0. For C0 <= x' <= πL−C0 we have ∫_{|y'|<C0}Vψ_y dy' = 2 by Lemma 7.1(b). So ψ_y = Λ^{-1}(Vψ_y) >= 𝒦^{-1}d(x) on B0. Also ψ_y <= 𝒦d(x).

*Step 4.* For W > 0 on D and f = Wg: ∫_D fΛf = ∫_D f²ΛW/W + ½∬k WW'(g−g')². So with c1 = inf_{|y|>Y0}(4W)^{-1} >= 𝒦^{-1}: Q(f) >= 2c1∫_{D∖B0}f² − 𝒦∫_{B0}f² log(2/d). Also Q(f) >= c∫_D f²/d − C∫_D f², by (7.1). We add a small multiple (𝒦^{-1}) of the second inequality, use log(2/d) <= η/d + C_η, and get
 2Q(f) >= c1∫_D f² − 𝒦∫_{B0}f². (7.2)

*Step 5.* With g = f/ψ_y and (Λ−V)ψ_y = 0: Q(f) = ∬_{D×D}kψ_yψ_y'(g−g')² >= 𝒦^{-1}∬_{B0×B0}(g−g')²d²d'²dzdz' >= 𝒦^{-1}∫_{B0}(g−a)²d²dz >= 𝒦^{-1}∫_{B0}(f−aψ_y)²dz, a = mean of g for the measure d²dz on B0. Since Q(f−aψ_y) = Q(f) [ψ_y is in H^{1/2}(S): ψ_y >= 0 on D, ∫ψ_y dy <= 2CL, ψ_y <= C log L, so ψ_y ∈ L², and ∇ψ_y = ∇Λ^{-1}(Vψ_y) ∈ L²], (7.2) for f−aψ_y gives ||f−aψ_y||²_{L²} <= 𝒦Q(f), and <Λ(f−aψ_y),f−aψ_y> <= Q(f) + C||f−aψ_y||². □

**Corollary.** If ∫fρ dz = 0 where ρ = Vψ_y, then ||f||²_{H^{1/2}} <= 𝒦Q(f). (Since ∫ψ_yρ = ∫Vψ_y² >= 𝒦^{-1} and ||ρ||_{L²} <= 𝒦.)

**Decay of ψ_y.** There is μ = 1/𝒦 with ∫_S e^{2μ|y|}(ψ_y²+|∇ψ_y|²)dz <= 𝒦.
Proof. Let s(y) = μ min((1+y²)^{1/2},M). As (Λ−V)ψ_y = 0, Q(e^sψ_y) = ½∬_{S×S}K(z−z')(e^{s}−e^{s'})²ψ_yψ_y' dzdz'; after the reduction to D×D the kernel is k, which decays like e^{−cr/L}, so this is <= 𝒦μ²||e^sψ_y||². With (7.2) for f = e^sψ_y: c1||e^sψ_y||² <= 2𝒦μ²||e^sψ_y||² + 𝒦e^{2μ(Y0+1)}∫_{B0}ψ_y². For μ² <= c1/(4𝒦) and M → ∞ this gives the bound for ψ_y; the bound for ∇ψ_y follows from ψ_y = Λ^{-1}(Vψ_y). □

### 7.3 The datum and its stability
θs = F(ψ), u_s = ∇^⊥ψ. Datum: Θ_0 = θs + η_0, η_0 = (b/L) x χ_0(ψ)χ_1(x/L) for |x| <= πL, where χ_0, χ_1 are smooth and even, χ_0(q) = 1 for |q| <= 1/16, = 0 for |q| >= 1/8; χ_1(s) = 1 for |s| <= 1/4, = 0 for |s| >= 1/2. So |Θ_0| <= 1 (θs = 0 where η_0 ≠ 0), |∇Θ_0| <= 𝒦, Θ_0 is odd in x. Let t1 <= C𝓛.

For ν > 0 and y0 in R let χ(y) = χ_{y0}(y) = exp(−ν(1+(y−y0)²)^{1/2}). ν = 1/𝒦_1 with a factor 𝒦_1 of the type 𝒦 that is fixed at the end of the proof; before that, the factors 𝒦 in this section do not depend on ν <= μ/4 (μ from Section 7.2), and factors 1/ν are written explicitly.

**Proposition 7.3.** For 0 <= t <= t1: sup_{y0}∫χ_{y0}|Θ(t)−θs|²dz <= 𝒦 b. In particular ||Θ(t)−θs||_{L²(|y−y0|<1)} <= δ := κ^{ε/3} for all y0.

Proof. Let 𝓕(q) = ∫_0^qF and Φ(θ) = sup_q(qθ − 𝓕(q)); for |θ| <= 1 the supremum is attained with |q| <= 2, so Φ is convex, even, 0 <= Φ(θ) <= 2|θ| and Φ is Lipschitz with constant 2 on [−1,1]. Let D(θ,P) = Φ(θ)+𝓕(P)−Pθ. Then D >= 0 and D(θ,P) >= c(θ−F(P))², because 𝓕' = F is Lipschitz. By the maximum principle |Θ| <= 1. For Y in R put ψ^Y(x,y) = ψ(x,y−Y), θs^Y = F(ψ^Y), ζ = Θ−θs^Y, h = Λ^{-1}(χ^{1/2}ζ) and
 𝒜^{y0}_Y = ∫χD(Θ,ψ^Y) − ½<χ^{1/2}ζ,Λ^{-1}χ^{1/2}ζ>, N(t)² = sup_{y0}∫χ_{y0}ζ².
Y = Y(t) is chosen such that ∫χ_{0}^{1/2}ζψ_y^Y dz = 0. This is possible, with |Y| small and Y smooth in t, as long as N <= 𝒦^{-1}, since ∂_Y of the left side is ∫χ_0^{1/2}Vψ_y² + O(𝒦N) >= 𝒦^{-1}.

*(1) Lower bound.* D(θ,P) >= (P+q)θ − 𝓕(P+q) + 𝓕(P) − Pθ for every q. With q = χ^{-1/2}h, multiplication by χ and integration:
 𝒜 >= ½[<Λh,h> − ∫V^Yh²] − C∫χ^{-1/2}|h|³. (7.3)
Moreover 𝒜 >= c∫χζ² − ½<Λh,h>. As G <= Cr^{-1}e^{−cr/L}, χ^{-1/2}|h|(z) <= C∫r^{-1}e^{−cr/2L}|ζ(z')|dz' <= 𝒦N^{1/2} (use |ζ| <= 2 for r < N^{1/2}). So the cubic term is <= 𝒦N^{1/2}||h||². Lemma 7.2 gives Q_Y(h) >= 𝒦^{-1}||h−aψ_y^Y||²_{H^{1/2}}, with |a| <= 𝒦(|σ|+||h−aψ_y^Y||), σ = ∫hρ^Y = ∫χ^{1/2}ζψ_y^Y (as in the Corollary). For m0 = (χ_{y0}/χ_0)^{1/2}(0) <= C we have |χ_{y0}^{1/2} − m0χ_0^{1/2}| <= Cν|y|e^{ν|y|}, so the choice of Y and the decay of ψ_y (with ν <= μ/4) give |σ| <= ν𝒦N. Hence <Λh,h> <= 𝒦(Q_Y(h)+ν²N²), and a convex combination of the two lower bounds yields
 ∫χ_{y0}ζ² <= 𝒦𝒜^{y0}_Y + 𝒦(ν² + N^{1/2})N². (7.4)

*(2) Time derivative.* Let first Y be fixed; we drop it. Let h_0 = Λ^{-1}ζ; so u = ∇^⊥(ψ+h_0), |u| <= C𝓛 by (7.0). Let e = χ^{1/2}(h − χ^{1/2}h_0). The kernel of h−χ^{1/2}h_0 is G(z,z')(χ^{1/2}(y')−χ^{1/2}(y)), so ||χ^{-1/2}e||_{L²}+||χ^{-1/2}∇e||_{L²} <= ν𝒦N; also ∫χ(h_0²+|∇h_0|²) <= 𝒦N². Without viscosity
 d/dt∫χD(Θ,ψ) = ∫χ'u_2D − ∫χζ∇^⊥h_0·∇ψ,
 −½ d/dt<χ^{1/2}ζ,h> = ∫(χh_0+e)(∇^⊥h_0·∇θs + u·∇ζ),
because u_s·∇θs = 0. Here ∫χh_0∇^⊥h_0·∇θs = O(ν∫χh_0²|∇θs|); ∫χh_0u·∇ζ = −∫χζu·∇h_0 − ∫ζu_2χ'h_0 and u·∇h_0 = −∇^⊥h_0·∇ψ, so the first term cancels −∫χζ∇^⊥h_0·∇ψ; the terms with e are O(ν𝓛𝒦N²) after an integration by parts; and ∫χD = 𝒜 + ½<χ^{1/2}ζ,h> <= 𝒜+𝒦N². Hence the inviscid part of d𝒜/dt is <= ν𝒦(|𝒜|+N²).
 Viscosity: for convex Φ, Φ'(Θ)ΛΘ >= ΛΦ(Θ) (approximate Φ by smooth convex functions), so −κ∫χΦ'(Θ)ΛΘ <= −κ∫Φ(Θ)Λχ <= κ𝒦/ν. The other terms are κ∫ΘΛ(χψ) and κ∫ΘΛ(χ^{1/2}h), and they are <= κ𝒦/ν as well.
 Moving Y: ∂_Y𝒜 = ∫χ^{1/2}ζ[χ^{1/2}ψ_y^Y − Λ^{-1}(χ^{1/2}∂_yθs^Y)] = O(ν𝒦N). Differentiating the condition for Y and using Θ_t = −∇·(uΘ)−κΛΘ, ∫θs u_s·∇(χ_0^{1/2}ψ_y) = 0 and the decay of ψ_y and ∇ψ_y, we get |Y'| <= 𝒦(N+κ).
 Together: d𝒜/dt <= ν𝒦(|𝒜|+N²) + κ𝒦/ν.

*(3) End.* 𝒜^{y0}(0) <= ∫χ(Φ(η_0) + |ψη_0|) <= 𝒦b/ν (at t = 0, Y = O(𝒦b), which changes 𝒜 by O(ν𝒦b)). With (7.4), t1 <= C𝓛 and ν = 1/𝒦_1 small enough a continuity argument gives N² <= 𝒦b/ν and |𝒜| <= 𝒦b/ν on [0,t1], and |Y| <= 𝒦b^{1/2}. Finally ||θs^Y−θs|| <= 𝒦|Y|. □

### 7.4 The tube around the axes
For p > 0 let N_p = {z ∈ S: |ψ(z)| < p}. For p <= 1 we have θs = 0 on N_p, and for p < p' <= 1 the distance of N_p from the complement of N_{p'} is at least (p'−p)/(C log L).
Split Θ = Θ_out + Θ_in, where both functions solve the LINEAR equation f_t + u·∇f + κΛf = 0 (u = velocity of Θ), Θ_out(0) = θs, Θ_in(0) = η_0. Both are odd in x, |Θ_out| <= 1, |Θ_in| <= 2b.

**Lemma 7.4.** For 0 <= t <= t1:
(i) |Θ| <= Cb on N_{5/8}, and |u−u_s| <= δ1 := κ^{ε/4} on N_{9/16};
(ii) |Θ_out| <= κ𝒦 on N_{1/2};
(iii) |Θ_in| <= κb𝒦 on S ∖ N_{1/4}.

Proof. (i) This is the barrier argument of Lemma 5.3 in the proof for α < 2/3 (targets/sqg-gradient-growth-4), with a weight in y. All functions are odd in x, so we work on D: for z ∈ D, Λf and ∇Λ^{-1}f are given by the kernels k, β and ∇_zG(z,z') = O(r^{-2}e^{−cr/L}) on D×D. Let n be large (depending on ε), a_i = 3/4 − i/(8n) (i = −1, 0, …, n), χ_i non-increasing and smooth, χ_i(q) = 1 for q <= a_i, = 0 for q >= (a_i+a_{i−1})/2, v_i^± = (±Θ−(3+i)b)_+ on D, and
 m_i = ∫_Dχ_{y0}(y)[χ_i(ψ)v_i^+ + χ_i(−ψ)v_i^-]dz, M_i(t) = sup_{y0}m_i.
On D∩{ψ <= 1} we have Θ_0 <= 2b, on D∩{ψ >= −1} −Θ_0 <= 2b; so M_i(0) = 0; and M_0 <= 𝒦. Let t_* <= t1 be the largest time such that for t < t_*: Θ <= (n+5)b on D∩{ψ <= 1/4} and −Θ <= (n+5)b on D∩{ψ >= −1/4}. Claim, for t < t_*:
 M_i(t) <= κ^{c0}∫_0^t(M_{i−1}+κ^5)dt', c0 = ε/5 (i = 1,…,n). (7.5)
We treat v_i = v_i^+; the other part is the same with −Θ, −ψ.
Viscosity: where v_i > 0, −ΛΘ <= −Λv_i, where Λv_i is taken with the kernel k and β on D (for the odd extension; the term −βv_i <= 0 may be dropped). Let ω be a cut-off function of ψ, ω = 1 near supp χ_i(ψ), ω = 0 for ψ >= a_{i−1}. The part (1−ω)v_i has distance >= 1/𝒦 from supp χ_i(ψ); it contributes at most κ𝒦|{v_i > 0}∩supp χ_i(ψ)| (with weight) <= κ𝒦b^{-1}M_{i−1}, because v_{i−1} >= b where v_i > 0. The part ωv_i contributes at most κ𝒦M_{i−1} (put Λ on χ_{y0}χ_i(ψ), which costs 𝒦).
Transport: ∫_Dv_iu·∇(χ_{y0}χ_i(ψ)) = O(ν𝓛)m_i + ∫_Dv_iχ_{y0}(u−u_s)·∇χ_i(ψ), since u_s·∇ψ = 0. Here u−u_s = ∇^⊥∫_DG(z,z')ϑ(z')dz', ϑ = Θ−θs. The last integral is over E_i ⊂ D∩{5/8 <= ψ <= 3/4}, which has distance >= 1/𝒦 from the axes x = 0, πL. Let ω̄ be a cut-off function of |ψ|, = 1 for |ψ| <= 13/16, = 0 for |ψ| >= 7/8. On its support ϑ = Θ, and Θ = Θ^{(i)} + v_i − v_i^- with |Θ^{(i)}| <= (3+i)b. So on D
 ϑ = [(1−ω̄)ϑ − ω̄(v_i^-−(n+5)b)_+] + ω̄[Θ^{(i)} − min(v_i^-,(n+5)b)] + ω̄v_i.
The first bracket is supported at distance >= 1/𝒦 from E_i (for its second part we use t < t_*) and is bounded by |ϑ|, so by Proposition 7.3 its velocity on E_i is <= 𝒦δ. The second bracket is O(b); its velocity has L^p norms <= Cpb𝒦 on unit cells, and with p = 𝓛 Hölder's inequality gives the contribution 𝒦b(M_{i−1}+κ^5). For ω̄v_i write ∇_z^⊥G(z,z') = **k**(z−z')ρ(|z−z'|) + O(𝒦e^{−cr/L}) for z ∈ E_i, where **k** is the odd kernel of ∇^⊥Λ^{-1} on the plane and ρ is a cut-off function supported in r < 1/𝒦. The second part contributes 𝒦M_{i−1}sup∫_{unit cell}|ϑ| <= 𝒦δM_{i−1}. The first part contributes, by oddness, −½∬ω̄v_i ω̄'v_i' **k**ρ·(X(z)−X(z')), X = χ_{y0}∇χ_i(ψ), at most 𝒦∫χ_{y0}1_{E_i}v_i(∫_{r<1}ω̄'v_i'r^{-1}dz')dz <= 𝒦δ^{2/3}M_{i−1}, since ||v_i||_{L³} <= ||ϑ||_{L³} <= Cδ^{2/3} on unit cells. As ν𝓛t1 <= 1, (7.5) follows by Gronwall.
Hence M_n <= 𝒦κ^{c0n} + κ^{4.9} <= κ^{4.8} for n >= 5/c0. If Θ(z,t) >= (n+4)b with z ∈ D, ψ(z) <= 5/8, then by (7.0) v_n >= b/2 in a disc of radius bκ/2 (a fixed part of it lies in D∩{ψ <= 5/8}), so M_n >= cb³κ², a contradiction. So Θ <= (n+4)b on D∩{ψ <= 5/8}, and in the same way −Θ <= (n+4)b on D∩{ψ >= −5/8}; hence t_* = t1 and the first claim follows. On N_{9/16}: u−u_s = ∇^⊥Λ^{-1}ϑ; the part of ϑ outside N_{5/8} gives 𝒦δ, the part inside is O(b) and has a gradient <= κ^{-1}, which gives Cb𝓛.

(ii) Let 1/2 = p_n < … < p_0 = 9/16, H_i smooth, even, non-decreasing in |q|, H_i = 0 for |q| <= p_{i+1}, = 1 for |q| >= (p_i+p_{i+1})/2, and suppose |Θ_out| <= A_i on N_{p_i} (A_0 = Cb). The function Z = A_iH_i(ψ) + (κ+A_iδ1)𝒦t satisfies Z_t + u·∇Z + κΛZ >= κ𝒦/2 on N_{p_i}, because |u·∇ψ| <= Cδ1 log L there. In N_{p_i} the function Θ_out − Z can be positive only where |ψ| < (p_i+p_{i+1})/2, that is, at distance >= 1/𝒦 from the complement of N_{p_i}; there |Θ_out| <= 1, which contributes at most κ𝒦 to κΛ. So the maximum principle gives |Θ_out| <= Z on N_{p_i}, so |Θ_out| <= A_{i+1} = 𝒦(κ+A_iδ1) on N_{p_{i+1}}. After n steps A_n <= κ𝒦.
(iii) The same with functions H_i that are 1 for |q| <= (q_i+q_{i+1})/2, 0 for |q| >= q_{i+1}, 1/8 = q_0 < … < q_n = 1/4: here Z = A_iH_i(ψ) + (κb+A_iδ1)𝒦t, A_0 = 2b, on the set {|ψ| > q_i}; outside it |Θ_in| <= 2b, which contributes κb𝒦. The function H_i(ψ) is constant outside N_{1/4}, so u·∇ψ is only used in N_{1/4}; and κΛH_i(ψ) = O(κ𝒦). □

### 7.5 The external flow
Let χ_o be a smooth function of ψ, χ_o = 0 on N_{3/8}, = 1 outside N_{7/16}; Ψ_e = Λ^{-1}(χ_oΘ_out), ρ_o = (1−χ_o)Θ_out; ψ_e = ψ + ω_e(ψ)(Ψ_e−ψ) with ω_e = 1 on N_{5/16}, = 0 outside N_{11/32}; V_e = ∇^⊥ψ_e. Since θs = χ_oθs, Ψ_e−ψ = Λ^{-1}(χ_o(Θ_out−θs)), and Θ_out−θs = (Θ−θs)−Θ_in is O(δ) in L² of unit cells. The support of χ_o has distance >= 1/𝒦 from N_{11/32}. So for all derivatives
 |∂^j(ψ_e−ψ)| <= 𝒦δ on S; u = V_e + ∇^⊥Λ^{-1}(Θ_in+ρ_o) on N_{5/16}, |ρ_o| <= κ𝒦. (7.6)
V_e is smooth, divergence free, ψ_e is odd in x. Put A_0(y,t) = ∂_x∂_yψ_e(0,y,t), U_0(y,t) = ∂_xψ_e(0,y,t); so ∂_yU_0 = A_0, and U_0 is the velocity on the axis x = 0.

*Facts.* (F1) ψ_xy >= 0 for |x| <= c/log L: ψ_y = ∫_D G(z,z')V ψ_y dz', V = 0 for x' < c/log L, and G(·,z') is non-decreasing in x for x <= min(x',πL/2) (the Dirichlet heat kernel of an interval is log-concave in x with its maximum between x' and the centre). So ∂_xV_e^x = −∂_x∂_yψ_e <= 𝒦δ there. (F2) A_0 >= λ_s/2 for |y| <= r0. (F3) |u_s| >= 1/𝒦 on N_{1/2}∩{|x| <= πL/2} outside the box {|x|,|y| < r0} (r0 = 1/𝒦): near the x-axis ψ_y >= d(x)/𝒦; near the y-axis ψ_x >= |y|/𝒦 for |y| <= C0² by the positivity argument for ψ_x, and ψ_x >= c further out by Lemma 7.1(c).

Let h(y,t) solve h_t+U_0h_y = −A_0h, h(y,0) = 1, and H(z,t) = h(y,t)+min(|x|,1). Let t1 be the first time with h(0,t1) = κ^{1−ε}; by (F2) t1 <= C𝓛.

**Lemma 7.5.** Let z ∈ N_{3/8}, |x| <= L, 0 <= τ <= t <= t1, Φ_{τ,t}(z) = (X,Y) the flow of V_e backwards from time t to time τ, and H_τ = H(Φ_{τ,t}(z),τ). Then
(i) |∂_y^jh| <= 𝒦h, h(y,t) >= 𝒦^{-1}κ^{1−ε}, h(y,t) ∈ [½,2]h(0,t) for |y| <= r0, and H_τ >= 𝒦^{-1}H(z,t);
(ii) |∂_x^i∂_y^jX| <= 𝒦H_τH^{-i}, |∂_x^i∂_y^jY| <= 𝒦H^{-i} for i+j >= 1;
(iii) there is r1 = 1/𝒦 (and every smaller r1 is allowed, with the same factors 𝒦 below) such that for |x| <= 10r1 the point Φ_{0,t}(z) lies in N_{1/16}∩{|x| <= L/8} and ∂_xX(0) >= 1/(𝒦H).

Proof. (i) g = h_y/h satisfies g_t+U_0g_y = −∂_yA_0−A_0g with A_0 >= −𝒦δ, so |g| <= 𝒦t1 <= 𝒦; higher derivatives by induction. On the axis, for the steady flow, ∫A_0dτ along a trajectory piece outside |y| < r0 is the logarithm of the ratio of two values of ψ_x(0,·), that is, at most log 𝒦; the perturbation adds 𝒦δ𝓛. Inside |y| < r0 it differs from ∫A_0(0,τ)dτ by at most 𝒦r0, since |Y| decreases exponentially backwards. This gives the bounds for h. Along a trajectory with |X| <= r0: (log h(Y,τ))' = −A_0+O(𝒦X²) and (log|X|)' = −A_0+O(𝒦X²) (forward in time), and ∫X²dτ <= 𝒦r0²; so both are non-increasing in time up to a factor 2.
(ii), first derivatives. Let ' = d/ds, s = t−τ. Write ∂_yψ_e = xA, ∂_xψ_e = U. For |X| <= r0 let p = (derivative of X)/H_τ and q = derivative of Y, for one of the fields H∂_x, ∂_y at z. Then
 p' = O(𝒦X²)p + O(𝒦)q, q' = −(∂_yU)q + O(𝒦|X|H_τ)p, ∂_yU >= −𝒦δ. (7.7)
[A−A_0 and XA_x are O(𝒦X²) because A is even in x; ∂_xU = ∂_x²ψ_e = O(𝒦|X|) because ψ_e is odd.] As long as |X| <= r0 we have ∫X²ds <= 𝒦r0², ∫|X|H_τds <= 𝒦r0 max H_τ. For small r0 this gives |p|,|q| <= 𝒦; for the field H∂_x (p = 1, q = 0 at s = 0) it gives p ∈ [½,2] and |q| <= 𝒦r0H_τ. For |X| >= r0 or |Y| >= r0 the steady flow maps u_s to u_s and preserves area; by (F3) its derivative is bounded by 𝒦 (stretching <= 𝒦, shear <= 𝒦𝓛), and V_e−u_s = O(𝒦δ) changes this by 𝒦δ. Backwards in time |X| increases (up to 𝒦δ), by at most C𝓛 log L < L/2; so the trajectory first has |X| <= r0 (outflow arm, box) and then |X| >= r0, and it stays in |X| <= πL/2. Higher derivatives satisfy the same linear equations with right-hand sides that are polynomials in lower ones; induction.
(iii) ψ changes by at most 𝒦δ along trajectories, and |ψ| <= 𝒦r1 at z; speeds are <= C log L, so |X| <= C𝓛 log L <= L/8. If |X| <= r0 up to τ = 0, then ∂_xX(0) = pH_0/H >= 1/(2H)·H_0 and H_0 >= 1. Otherwise the trajectory leaves {|X| <= r0} backwards at a point z_1 = (r0,Y_1). In the rest of the proof 𝒦° denotes factors that do not depend on r0 and r1. At z_1 the vector v = ∂_x(X,Y) satisfies v_1 >= r0/(2H), |v_2| <= 𝒦°r0v_1, and |Y_1| <= 𝒦°(r1+𝒦δ)/r0, because |ψ| <= 𝒦°r1 at z and ψ_y >= X/𝒦°. Write v = αu_s+β∇ψ/|∇ψ|² at z_1. Since u_s = (−ψ_y,ψ_x), ψ_y(z_1) = λ_sr0(1+O(𝒦°r0)) and |ψ_x(z_1)| <= 𝒦°|Y_1|, we get −α = (v_1/(λ_sr0))(1+O(𝒦°r0)) and |β| <= 𝒦°v_1(|Y_1|+r0²). Let z_0 be the end point at the time 0. By (D3) the steady flow maps u_s(z_1) to u_s(z_0) and (∇ψ/|∇ψ|²)(z_1) to (∇ψ/|∇ψ|²)(z_0)+a u_s(z_0) with |a| <= 𝒦°r0^{-2}. So the first component of the image of v is
 ψ_y(z_0){−α − aβ + βψ_x(z_0)/(ψ_y(z_0)|∇ψ(z_0)|²)}.
Here −α >= v_1/(2λ_sr0), |aβ| <= 𝒦°v_1(1+|Y_1|r0^{-2}), and the last term is <= 𝒦°v_1(|Y_1|+r0²)(r1+𝒦δ)r0^{-4}. We choose first r0 <= 1/𝒦° and then r1 <= r0⁴/𝒦°; then the first component is >= ψ_y(z_0)v_1/(4λ_sr0) >= v_1/𝒦°, because ψ_y(z_0) >= r0/𝒦°. Replacing u_s by V_e costs 𝒦δ|v|. □

### 7.6 The approximate front
For smooth f on S let |f|_{n,t} = max_{i+j<=n} sup_z H(z,t)^i|∂_x^i∂_y^jf(z)|.

**Lemma 7.6.** Let f be odd in x and supported in {|x| <= πL/2, |y| arbitrary}, and let i+j <= n, t <= t1. With v = ∇^⊥Λ^{-1}f = (v_1,v_2):
(a) H^{1+i}|∂_x^i∂_y^jΛf| <= 𝒦|f|_{n+2,t};
(b) H^i|∂_x^i∂_y^jv_2| <= 𝒦|f|_{n+1,t}; |∂_y^jv_1| <= 𝒦min(|x|,1)|f|_{n+2,t} and H^{i}|∂_x^i∂_y^jv_1| <= 𝒦H|f|_{n+2,t} for i >= 1.

Proof. ∂_y commutes with the operators, so let j = 0. All kernels are O(r^{-2-m}) (m = 1 for Λ, m = 0 for ∇Λ^{-1}), their derivatives of order i are O(r^{-2-m-i}), and they decrease like e^{−cr/L} for r >= L. Fix z and H = H(z,t). For |y'−y| <= 1/𝒦 we have h(y',t) ∈ [½,2]h(y,t) by Lemma 7.5(i). The part |y'−y| > 1/𝒦 contributes at most 𝒦 sup|f|. In the part |y'−y| <= 1/𝒦, |x'−x| > H/2 the x-derivatives are put on the kernel: the integral of r^{−2−m−i} over it is <= C H^{−m−i} if m+i >= 1, and C𝓛 if m = i = 0. In the part |y'−y| <= 1/𝒦, |x'−x| <= H/2 (smooth cut-off) they are put on f; there H(z',t) >= H/8, f varies in x' on the scale H and in y' on the scale 1; Taylor's formula for r < H and the bound O(r^{-2-m}) for r > H (where |x'−x| <= H/2, so the integral is <= C H·H^{−1−m}) give C H^{−m−i}|f|_{i+2}. For v_1 note that v_1 = 0 for x = 0 and that ∂_xv_1 = −∂_xΛ^{-1}∂_yf is covered by the bound for v_2 applied to ∂_yf. □

**Construction.** Let χ_t be the product of a smooth function of ψ (= 1 on N_{1/4}, = 0 outside N_{5/16}) and of a smooth even function of x/L (= 1 for |x| <= 5L/8, = 0 for |x| >= 3L/4). Put B^{(0)}(z,t) = η_0(Φ_{0,t}(z)), and for j >= 0
 ∂_tB^{(j+1)} + V_e·∇B^{(j+1)} = −χ_t[κΛB^{(j)} + Σ_{i+l=j}(∇^⊥Λ^{-1}B^{(i)})·∇B^{(l)}], B^{(j+1)}(0) = 0.
Let B = Σ_{j=0}^mB^{(j)}, m = m(ε) = ⌈12/ε⌉, u_B = ∇^⊥Λ^{-1}B.

**Lemma 7.7.** B is odd in x and supported in N_{11/32}∩{|x| <= L}, and for 0 <= t <= t1:
(a) |B^{(j)}|_{n,t} <= 𝒦_n b(κ^ε𝒦_n)^j for all n; so |B|_{n,t} <= 𝒦b.
(b) B_t + (V_e+u_B)·∇B + κΛB = R, |R| <= κ^{10} on N_{1/4}∩{|x| <= 1}, |R| <= κb𝒦 on S.
(c) |B|+|∇B| <= κb𝒦 outside N_{1/4}∩{|x| <= L/2+1}.
(d) For |x| <= 10r1 and all y: b/(𝒦H) <= B_x <= 𝒦b/H and |B_y| <= 𝒦|x|B_x.

Proof. (a) Induction on j. For j = 0 use Lemma 7.5(ii) and the chain rule (η_0 has derivatives <= 𝒦b, H_τ <= 2). If g is a source term with H^i|∂_x^i∂_y^jg| <= M_gH^{−μ}, μ ∈ {0,1}, at each time, then by Lemma 7.5 the solution ∫_0^tg(Φ_{τ,t}(z),τ)dτ satisfies the same bounds with 𝒦M_gt1, because H_τ >= 𝒦^{-1}H. By Lemma 7.6(a) κΛB^{(j)} satisfies this with μ = 1, M_g = κ𝒦|B^{(j)}|_{n+2}, and κ/H <= 𝒦κ^ε. By Lemma 7.6(b) the product v·∇B^{(l)} = v_1∂_xB^{(l)}+v_2∂_yB^{(l)} satisfies it with μ = 0 and M_g = 𝒦|B^{(i)}|_{n+2}|B^{(l)}|_{n+1}; the factor b = κ^ε is gained. The number of derivatives that is used is finite, since j <= m.
(b),(c) Summation of the equations gives R = χ_t[κΛB^{(m)}+Σ_{i+l>=m; i,l<=m}…] + (1−χ_t)[κΛB+u_B·∇B]. The first part is at most 𝒦κ^{ε(m+1)}κ^{−1} <= κ^{10}. B^{(0)} is supported in N_{1/8+𝒦δ}, since η_0 is supported in N_{1/8} and ψ changes by at most 𝒦δ along trajectories of V_e. Outside N_{3/16}∩{|x| <= L/2} we have B^{(0)} = 0 (trajectories move towards x = 0 up to 𝒦δ) and H >= 1/𝒦, and the sources of B^{(1)} are κχ_tΛB^{(0)} = O(κb𝒦) there, with derivatives; trajectories that are outside N_{1/4}∩{|x| <= L/2+1} at time t were outside N_{3/16}∩{|x| <= L/2} before. By induction (with nested sets between N_{3/16} and N_{1/4}, one for each j <= m) the B^{(j)}, j >= 1, are O(κb𝒦) with derivatives outside N_{1/4}. This gives (c) and the bound for the second part.
(d) By Lemma 7.5(iii) B^{(0)} = (b/L)X(0) near such z. So B^{(0)}_x >= b/(𝒦H), and the other terms are at most 𝒦bκ^ε/H. The upper bound is (a). B_y is odd in x and |∂_xB_y| <= 𝒦b/H, |B_y| <= 𝒦b by (a). So |B_y| <= 𝒦b|x|/h <= 2𝒦b|x|/H if |x| <= h, and |B_y| <= 𝒦b <= 2𝒦b|x|/H if |x| > h. □

### 7.7 The density p
**Lemma 7.8 (range).** If r1 is small enough, then |Θ_in(z,t)| < B(4r1,y,t) for |x| <= 3r1 and all y, t <= t1.

Proof. Θ_in >= 0 for x > 0. Let m(x) be smooth, even, convex, m = 3.5r1 for |x| <= 3r1, m = |x| for |x| >= 4r1; so m >= |x| and m−|x||m'| >= 0. Let Z(z,t) = B^{(0)}(m(x),y,t) + bE(t), E(t) = κ𝒦 + 𝒦(r1²+δ1/r1)t. At t = 0 Z >= Θ_in, outside N_{1/4} Z >= κb𝒦 >= Θ_in (Lemma 7.4(iii)), and Z >= 0 >= Θ_in for x < 0. On N_{1/4}, x > 0,
 Z_t + u·∇Z = bE' + [m'u_1(z) − V_e^x(m,y)]B^{(0)}_x(m,y) + [u_2(z) − V_e^y(m,y)]B^{(0)}_y(m,y).
Here |u−V_e| <= 2δ1 (Lemma 7.4(i), (7.6)), −V_e^x(m)+m'V_e^x(x) = (m−xm')A(m) + xm'(A(m)−A(x)) >= −𝒦δ−𝒦r1³, and |V_e^y(x)−V_e^y(m)| <= 𝒦r1²; moreover B^{(0)}_x(m,y) <= 𝒦b/r1, |B^{(0)}_y| <= 𝒦b, κ|ΛZ| <= κ𝒦b/r1². So Z_t+u·∇Z+κΛZ >= 0, and Θ_in <= Z by the maximum principle. For |x| <= 3r1 this is B^{(0)}(3.5r1,y,t)+bE(t). By Lemma 7.7(d) (for B^{(0)}) B^{(0)}(4r1,y)−B^{(0)}(3.5r1,y) >= br1/𝒦_a with a factor 𝒦_a that does not depend on r1, and |B−B^{(0)}| <= 𝒦bκ^ε. As E <= 𝒦r1²+𝒦δ1/r1+κ𝒦, the claim follows if r1 is small. The lower bound follows by oddness. □

Let 𝒟 = {|x| < 3r1}. For z ∈ 𝒟 let Z = Z(z,t) ∈ (−4r1,4r1) be the number with B(Z,y,t) = Θ_in(z,t), w = Θ_in−B, and
 p(z,t) = ∫_x^Z(s−x)B_x(s,y,t)ds >= 0; p = 0 outside 𝒟.

**Lemma 7.9.** (a) In 𝒟, with H = H(z,t): w² <= 𝒦bp/H; (b/𝒦)(Z−x)² <= p; |∫_x^ZB_y(s,y)ds| <= 𝒦(H|w|+p); and p <= (𝒦/b)w² if |x| >= r1.
(b) Let V = V_e+u_B and u−V = 𝐡 on N_{5/16}; so 𝐡 = ∇^⊥Λ^{-1}(w+ρ_o), |𝐡| <= 3δ1. In 𝒟
 p_t+u·∇p+κΛp <= (𝒦(δ+b)+𝒦_br1²)p − 𝐡_1w − 𝐡_2∫_x^ZB_yds + κ|Z−x|·|∫_{S∖𝒟}w(z')K(z−z')dz'| + κ^9,
where 𝒦_b does not depend on r1.

Proof. (a) Let x >= 0. By Lemma 7.7(d) b/(𝒦(h+|s|)) <= B_x(s,y) <= 𝒦b/(h+|s|) for |s| <= 10r1. If Z >= x/2, then p >= w²/(2sup B_x) over the segment, which gives the first claim. If Z < x/2, then |w| = ∫_Z^xB_x <= 𝒦∫_Z^{3x/4}B_x, because ∫_{3x/4}^xB_x <= 𝒦∫_{x/2}^{3x/4}B_x; so p >= x|w|/𝒦 and p >= hw²/(𝒦b), and |w| <= 𝒦b. The second claim holds since B_x >= b/𝒦. Third: |B_y| <= 𝒦|s|B_x, so the integral is <= 𝒦max(x,|Z|)|w|; if |Z| > 2H then |w| <= 𝒦|∫_{3Z/4}^ZB_xds| (sizes of B_x, up to a factor 𝓛), and |s−x| >= |Z|/4 there, so p >= |Z||w|/𝒦. Fourth: p <= |Z−x||w|, and |Z−x| <= 𝒦|w|/b.
(b) As p = p(Θ_in,x,y,t) with p = (Z−x)Θ_in−∫_x^ZBds: ∂p/∂Θ_in = Z−x, p_x = −w, p_y = −∫_x^ZB_yds, p_t = −∫_x^ZB_tds. With the equations of Θ_in and B
 p_t+u·∇p = −κ[(Z−x)ΛΘ_in − ∫_x^ZΛB(s,y)ds] + ∫_x^Z[V_1(s,y)−V_1(x,y)]B_xds + ∫_x^Z[V_2(s,y)−V_2(x,y)]B_yds − 𝐡_1w − 𝐡_2∫_x^ZB_yds − ∫_x^ZR ds.
*Strain:* ∂_xV_1 <= 𝒦δ+𝒦b by (F1) and Lemma 7.6(b); so the second term is <= 𝒦(δ+b)p. *Shear:* |V_e^y(s)−V_e^y(x)| <= 𝒦r1|s−x| and |B_y| <= 𝒦r1B_x give 𝒦_br1²p. For u_B: |∂_xu_{B,2}| <= 𝒦b/(h+|s|), and |s|·|∫_x^sds'/(h+|s'|)| <= C𝓛|s−x|, so this part is <= 𝒦bp.
*Viscosity:* for z' ∈ S put Θ^♭ = Θ_in, Z^♭ = Z on 𝒟, Θ^♭(z') = B(z'), Z^♭(z') = x' outside 𝒟, and σ = x'−x. As in Section 3.1 of the proof for α < 2/3 (where B depends on one variable only) one finds the identity
 (Z−x)(Θ_in(z)−Θ^♭(z')) − ∫_x^Z[B(s,y)−B(s+σ,y')]ds − (p(z)−p(z')) = ∫_{Z^♭(z')}^{Z+σ}[B(s,y')−B(Z^♭(z'),y')]ds.
If z' ∈ 𝒟 or |σ| <= r1/2, then the segment of integration lies in |s| <= 10r1, where B(·,y') increases, and the right side is >= 0. If z' ∉ 𝒟 and |σ| > r1/2, its modulus is <= 𝒦b(Z−x)²/r1 <= 𝒦p/r1 [for |Z−x| <= r1 the segment lies in |s| >= 2r1, where |B_x| <= 𝒦b/r1; for |Z−x| > r1 use |B| <= 𝒦b], and ∫_{|σ|>r1/2}K <= C/r1. Multiplication by K(z−z') and integration give (Z−x)ΛΘ^♭−∫_x^ZΛBds >= Λp−𝒦p/r1², and κ𝒦/r1² <= δ. Finally ΛΘ_in−ΛΘ^♭ = −∫_{S∖𝒟}wK. □

### 7.8 The energy estimate and the end of the proof on S
Let g(y) = (1+ν²y²)^{-1} with ν = 1/𝒦 so small that Cν𝓛² <= 1, ν <= c/L; then |g'| <= νg, g(y) <= 2(1+ν²r²)g(y'), and |Λ(g g_*)| <= 𝒦g for every smooth function g_*(x) with bounded derivatives (this is why g decays only like y^{-2}). Let g_1(x) be smooth, even, non-increasing in |x|, g_1 = 1 for |x| <= r1, = 0 for |x| >= 2r1. Let ϖ = 𝒦_c/b with 𝒦_c such that p <= ½ϖw² for r1 <= |x| < 3r1 (Lemma 7.9(a)). Put
 𝓔(t) = ∫_S g[g_1p + (1−g_1)ϖw²]dz, 𝒲(f)² = ∫_S g min(H,1)f²dz.
By Lemma 7.9(a): 𝒲(w)² <= 𝒦b𝓔, ∫_{|x|>=r1}gw² <= 𝒦b𝓔, ∫_𝒟gp <= 𝒦𝓔. (7.8)

**Lemma 7.10.** Let f be odd in x, v = ∇^⊥Λ^{-1}f. Then
(i) ∬_{D×D}(g+g')|f||f'|r^{-1}min(1,xx'/r²)e^{−cr/L}dzdz' <= 𝒦𝒲(f)²;
(ii) ∫g min(H,1)|v|² <= 𝒦𝒲(f)², and ∫_{|x|>=r1}g|v|² <= 𝒦𝒲(f)²;
(iii) if |f| <= M, then ∫g min(H,1)^{-1}|v|² <= 𝒦M².
Proof. (i) Schur's test with the function x^{-1/2}: ∫r^{-1}min(1,xx'/r²)(x/x')^{1/2}dz' <= Cx for the integral over the half plane, and x <= C L min(H,1). (ii) Since ∫min(H,1)^{-1}dx <= 𝒦, the L¹ norm of f on unit strips |y−y0| < 1 is at most 𝒦 times its weighted L² norm; this bounds the contribution of |y−y'| > 1/𝒦, where the kernel is bounded by 𝒦e^{−cr/L}, and for |x| >= r1 also that of |x'| < r1/2. For |y−y'| <= 1/𝒦 the values of h(·,t) are comparable. The part H/2 <= H' <= 2H is bounded in L² without weight. For H' > 2H the kernel is O(r^{-2}), for H' < H/2 it is O(r^{-2}x'/r) because f is odd; Schur's test with the weight (H/H')^{1/2} applies to both. (iii) ||v||_{L^{2q}} <= CqM𝒦 on unit cells; take q = 𝓛 and Hölder's inequality; ∫(h+|x|)^{-q/(q−1)}dx <= C𝓛 as h >= κ. □

**Proposition 7.11.** Under (7.0), 𝓔(t) <= 𝒦κ²b for 0 <= t <= t1.
Proof. w(0) = 0, so 𝓔(0) = 0. On N_{5/16} 𝐡 = 𝐡[w]+𝐡[ρ_o] with 𝐡[f] = ∇^⊥Λ^{-1}f. We collect d𝓔/dt.
1. *Weights.* ∫g'u_2[…] <= Cν𝓛𝓔. For x > 0: g_1' <= 0, p−ϖw² <= 0 where g_1' ≠ 0, and u_1 <= 𝒦δ+2δ1 because −∂_yψ <= 0. So ∫gu_1g_1'(p−ϖw²) <= 𝒦δ1𝓔.
2. *Inner part*, by Lemma 7.9(b). The first term gives (𝒦(δ+b)+𝒦_br1²)𝓔.
 The main term: −∫gg_1𝐡_1[w]w = ∫gg_1w∂_yΛ^{-1}w = ½∬ww'(gg_1−g'g_1')∂_yG_S(z−z')dzdz', where G_S is the kernel of Λ^{-1} on S. **For gg_1 = const it would vanish.** Since |gg_1−g'g_1'| <= 𝒦(g+g')r and w is odd, it is at most the expression in Lemma 7.10(i) times 𝒦, hence <= 𝒦𝒲(w)² <= 𝒦b𝓔.
 −∫gg_1𝐡_1[ρ_o]w <= 𝒲(w)(∫g min(H,1)^{-1}|𝐡[ρ_o]|²)^{1/2} <= 𝒦κ(b𝓔)^{1/2} by Lemma 7.10(iii).
 ∫gg_1|𝐡_2|·|∫_x^ZB_yds| <= 𝒦∫gg_1|𝐡_2|H|w| + 𝒦δ1∫gg_1p <= 𝒦b𝓔+𝒦κ(b𝓔)^{1/2}+𝒦δ1𝓔 by Lemma 7.10(ii),(iii).
 −κ∫gg_1Λp = −κ∫pΛ(gg_1) <= κ𝒦𝓔. The term with S∖𝒟: |Z−x| <= (𝒦p/b)^{1/2} and |z−z'| >= r1, so it is <= κ𝒦(𝓔/b)^{1/2}(b𝓔)^{1/2}.
3. *Outer part.* w_t+u·∇w+κΛw = −R−(u−V_e−u_B)·∇B. For |x| >= r1 on N_{5/16}: |∇B| <= 𝒦b and u−V_e−u_B = 𝐡; so by Lemma 7.10 and ϖb = 𝒦_c this contributes 𝒦b𝓔+𝒦κ(b𝓔)^{1/2}. Outside N_{1/4}∩{|x| <= L/2+1}: |R|+|∇B| <= κb𝒦, |u−V_e−u_B| <= C𝓛, which contributes ϖκb𝒦∫g|w| <= 𝒦κ(b𝓔)^{1/2}. In the rest |R| <= κ^{10} or κb𝒦, the same. Viscosity: −2wΛw <= −Λ(w²), so it contributes at most −κϖ∫w²Λ(g(1−g_1)) <= κϖ𝒦∫gw² <= κ𝒦𝓔/min h, because w² <= 𝒦bp/H for |x| <= r1; and κ/h <= 𝒦κ^ε.
Together d𝓔/dt <= ρ𝓔 + 𝒦κ(b𝓔)^{1/2} + κ^8, ρ = Cν𝓛 + 𝒦(δ1+b+κ^ε) + 𝒦_br1². With r1² <= 1/(𝒦_b𝓛²) we have ρt1 <= C. Gronwall. □

**Proposition 7.12.** sup_{0<=t<=t1}||∇Θ(t)||_∞ >= κ^{−1+3ε} for small κ.
Proof. Suppose not. Then (7.0) holds. Let h_* = κ^{1−ε}, t = t1, |y| <= r0, h_* <= x <= 2h_*. By Lemma 7.5(i) h(y,t1) <= 2h_*, so by Lemma 7.7(d) B(z) >= ∫_0^xb ds/(𝒦(h+s)) >= b/𝒦. Since Θ = 0 for x = 0, Θ(z) <= 2h_*κ^{−1+3ε} = 2κ^{2ε}, and |Θ_out(z)| <= κ𝒦. So w = Θ−Θ_out−B <= −b/(2𝒦) (recall b = κ^ε). Then p >= Hw²/(𝒦b) >= h_*b/𝒦, and 𝓔(t1) >= r0h_*·h_*b/𝒦 >= κ^{2−2ε}b/𝒦. This contradicts Proposition 7.11. □

### 7.9 From S to the torus: proof of Theorem 4
Let κ be small and Θ_0 the datum of Section 7.3. As ψ_y >= 0 and ψ is bounded with all derivatives, Θ_0(x,y) → θ_±(x) as y → ±∞, with all derivatives. For large R change Θ_0 for R−2 <= |y| <= R into θ_±(x) by a cut-off function, and extend it by Θ_0^R(x,2R−y) = Θ_0^R(x,y) to −R <= y <= 3R. This gives a smooth function with the periods 2πL in x and 4R in y, odd in x, |Θ_0^R| <= 1, ||∇Θ_0^R||_∞ <= ||∇Θ_0||_∞+o(1) <= 𝒦. Let Θ^R be its solution. By the theorem of Kiselev, Nazarov and Volberg ||∇Θ^R(t)||_∞ <= C(κ), with a bound that does not depend on R (it depends only on the sup norms of the datum and of its gradient), and then all derivatives are bounded on [0,C𝓛] uniformly in R. A subsequence converges, with all derivatives and locally uniformly, to a solution Θ on S with the datum Θ_0, odd in x and bounded with all its derivatives. Sections 7.3–7.8 apply to every such solution. So by Proposition 7.12 sup_t||∇Θ^R(t)||_∞ >= ½κ^{−1+3ε} for some large R; we may take 4R = 2πLn, n a positive integer.
Now θ(x,t) = κ^{-1}Θ^R(Lnx, κ^{-1}Lnt) is a 2π-periodic solution of the critical SQG equation with κ = 1, with mean zero, ||θ_0||_∞ <= κ^{-1} and
 sup_t||∇θ(t)||_∞/||∇θ_0||_∞ >= κ^{−1+3ε}/𝒦 >= κ^{−1+4ε}.
With κ = 1/M this is G_T(M) >= M^{1−4ε} for all large M. Since ε ∈ (0,1/10) is arbitrary, Theorem 4 follows for the torus; G_T(M) <= G_R(2M) (sheet, step (vi)) gives the plane. □

### 7.10 Remarks
1. **What is new against the proof for α < 2/3.** Three conditions limited that proof (its Section 5). (a) The dissipation changes the plateau by about κb. Here the density p is used only for |x| < r1 and the weight at the inflow is ϖ = 𝒦/b, so an error κ in Θ_in costs only κ²/b. (b) Fluid returned to the hyperbolic point. Here the period in x is long (L = log²(1/κ)) and the cylinder is infinite in y; the coercivity of the energy–Casimir functional has constants 𝒦 = κ^{-o(1)}. (c) b³ << κ was needed for the interaction of the front with itself. Here the comparison function B contains this interaction to a high order, and the rest is controlled by the exact antisymmetry of ∂_yΛ^{-1}. The antisymmetry replaces the analyticity that the instability of thin non-monotone layers would require; it needs the front to be monotone up to |x| ~ r1, and this is why the datum is linear in x and why the supply of fluid must last for the time log(1/κ).
2. **Why the exponent 1 is natural here.** By Proposition 4 the gradient N(t) is at most max(N(0), CMS), S = the compression at the points of largest gradient. In this construction S is the strain of the background at O plus O(b𝒦), so it is of size κ^{-o(1)}. To pass the power M^1 the compressing strain itself has to grow; that needs a front that creates a new saddle at its own scale (Section 4).
3. The construction gives more than stated: b, L are free; with b = 1/log^C and an analytic version of Section 7.6 one may hope for M/exp((log log M)^C). Not done.

### 7.11 Details that were used without comment
**(D1) The maximum principle on S.** All functions here are bounded with bounded derivatives on S for each t. If f_t+u·∇f+κΛf <= 0 at all points of a set where f > 0, f <= 0 for t = 0 and f <= 0 outside the set, then f <= 0: apply the usual argument to f − η(1+y²)^{1/4} − η't and let η, η' → 0 (Λ(1+y²)^{1/4} is bounded).

**(D2) The commutators in Section 7.3.** h−χ^{1/2}h_0 = ∫G_S(z−z')(χ^{1/2}(y')−χ^{1/2}(y))ζ(z')dz'. By oddness G_S may be replaced by G on D×D, and |χ^{1/2}(y')−χ^{1/2}(y)| <= νr e^{νr}χ^{1/2}(y'), |∇G| <= Cr^{-2}e^{−cr/L}. So h−χ^{1/2}h_0 and its gradient are, up to the term −∇(χ^{1/2})h_0, integral operators with kernels <= Cν(1+r^{-1})e^{−cr/2L} acting on χ^{1/2}ζ; Young's inequality gives the bound ν𝒦||χ^{1/2}ζ||_{L²} <= ν𝒦N. In the same way ||χ^{1/2}h_0||+||χ^{1/2}∇h_0|| <= 𝒦||χ^{1/2}ζ|| (for ∇h_0 one also uses that ∇Λ^{-1} is bounded in L² and the commutator with χ^{1/2} is of the first kind).

**(D3) The derivative of the steady flow.** Let Φ^s be the flow of u_s, z_2 = Φ^s(z_1), both points and the trajectory in N_{1/2}∩{|x| <= πL/2} and outside the box {|x|,|y| < r0/2}. With e = u_s/|u_s|, n = ∇ψ/|∇ψ| (|∇ψ| = |u_s|): DΦ^su_s(z_1) = u_s(z_2) and ∇ψ(z_2)·DΦ^sv = ∇ψ(z_1)·v. So DΦ^se_1 = (|u_s(z_2)|/|u_s(z_1)|)e_2, DΦ^sn_1 = Se_2+(|u_s(z_1)|/|u_s(z_2)|)n_2. Since (log|u_s|)' = e·(∇u_s)e along the trajectory, σ = S/|u_s| satisfies |σ'| <= C|∇u_s|·|u_s(z_1)|/|u_s|² <= 𝒦. Hence |DΦ^s| <= 𝒦(1+|s|), with a factor that depends on the lower bound for |u_s|. In the frame u_s, ∇ψ/|∇ψ|² this reads: DΦ^s(∇ψ/|∇ψ|²)(z_1) = (∇ψ/|∇ψ|²)(z_2)+a u_s(z_2) with |a| <= ∫2|∇u_s||u_s|^{-2}ds. On the inflow arm |u_s| >= |X|/𝒦 and |X'| >= |X|/𝒦 for |X| <= 1, so |a| <= 𝒦r0^{-2} if |X| = r0 at z_1; this is used in Lemma 7.5(iii). The flow of V_e = u_s+O(𝒦δ) (with all derivatives) differs from Φ^s by at most 𝒦δ in C^1 for |s| <= C𝓛 (Gronwall in the form of Duhamel, with the bound just proved as the bound of the propagator), and in the same way for higher derivatives.

**(D4) Higher derivatives in Lemma 7.5(ii).** Let |X| <= r0. For a product Z^α of n >= 2 fields from {H∂_x, ∂_y} at the point z (H is constant for these fields), the pair (Z^αX/H_τ, Z^αY) solves the system (7.7) with additional terms: sums of products of derivatives ∂_X^a∂_Y^c of XA(X,Y), resp. of U(X,Y), a+c >= 2, with a factors Z^βX and c factors Z^γY of lower order. By induction Z^βX = O(𝒦H_τ), Z^γY = O(𝒦). Since |∂_Y^c(XA)| <= 𝒦|X| <= 𝒦H_τ, the additional terms are O(𝒦) in both equations. The propagator of (7.7) between any two times is bounded by 𝒦, and the time is at most C𝓛.

**(D5) Lemma 7.10(ii), the comparable part.** For |y−y'| <= 1/𝒦 put f_k = f·1{2^{−k−1} < H <= 2^{−k}}. On {2^{−k−2} < H <= 2^{−k+1}} the contribution of f_{k−2},…,f_{k+2} to v has an L² norm <= C Σ||f_j||_{L²} (∇Λ^{-1} is bounded in L²; the truncation in y costs a kernel O(𝒦e^{−cr/L}), which was estimated before). Multiply by 2^{−k} and sum over k. For the other part, with H' >= 4H or H' <= H/4 we have |x−x'| >= c max(H,H') and the kernels |k| <= Cr^{-2}, resp. <= Cr^{-2}(x'/r); integration in y' gives C|x−x'|^{-1}, resp. Cx'|x−x'|^{-2}. The one-dimensional kernels (H/H')^{1/2}/x' (x' > x) and (H/H')^{1/2}x'/x² (x' < x) satisfy Schur's test with constants independent of h.

**(D6) p and the weights.** p is a Lipschitz function in 𝒟 and is only used where g_1 ≠ 0 (|x| <= 2r1); it is set to 0 for |x| >= 3r1, and −κ∫gg_1Λp = −κ∫pΛ(gg_1) holds in the sense of distributions, with |Λ(gg_1)| <= 𝒦g (g decays like y^{-2}, as Λ(gg_1) does).

## 8. Proposed text for the sheet (LaTeX)
```latex
\subsection*{The limit of the method of moduli of continuity}
For $0<\kappa\le1$ let $S_\kappa(t)$ be the solution map of $\theta_t+u\cdot\nabla\theta+\kappa\Lambda\theta=0$, $u=\nabla^\perp\Lambda^{-1}\theta$, on $\T^2$, and for a modulus of continuity $\omega$ (continuous, non-decreasing, concave, $\omega(0)=0$) let $K(\omega)$ be the set of all $\theta\in C^\infty(\T^2)$ with $|\theta(x)-\theta(y)|\le\omega(|x-y|)$.
\begin{theorem*}[C]
There are absolute constants $c,T_0>0$ with the following property. Let $0<\kappa\le c$ and let $\omega_t$, $0\le t\le T_0$, be moduli of continuity with $S_\kappa(t-s)K(\omega_s)\subset K(\omega_t)$ for $0\le s\le t\le T_0$ and $\omega_0(\xi)\ge\min(\xi,1)$. Then $\sup_t\omega_t'(0+)\ge e^{c/\kappa}$.
\end{theorem*}
\noindent So the method of \cite{KNV}, also with moduli that depend on time, cannot give a bound for $G(M)$ below $e^{cM}$, and $Ce^{CM}$ is what it gives. \emph{Proof in brief.} There is one bump $F$ with oscillation $1$ and Lipschitz constant $1$ whose solution, for every viscosity $\nu\in[0,1]$, has after a fixed time two points at distance $\le1-\delta_0$ with values that differ by at least $1-C_0\nu$: a front between two plateaus, with a larger plateau on one side of the axis, so that the velocity compresses it. If $\omega_s(r)=a$, then $aF(\cdot/r)\in K(\omega_s)$ by concavity; hence $\omega_t((1-\delta_0)r)\ge a-C_0\kappa$ at the time $t=s+\tau r/a$. This is repeated $c/\kappa$ times; the times form a geometric series.

\begin{theorem*}[D]
Let $G_B(M)$ be the function $G(M)$ for the critical Burgers equation $\theta_t+\theta\theta_x+\Lambda\theta=0$ on $\R$. Then $\log G_B(M)=\frac\pi2M+O(\log M)$ as $M\to\infty$.
\end{theorem*}
\noindent The upper bound comes from one preserved modulus of continuity (with an unspecified constant: Kiselev, Nazarov and Shterenberg). The lower bound comes from the barrier $\frac2\pi\arctan\frac x\delta\,\bigl(\alpha+\frac\beta2\log(x^2+\delta^2)\bigr)$ with $\delta=\delta(t)$ decreasing and $\beta$ slightly larger than $2\kappa/\pi$. So in the model for which the method was found first the exponential is the truth.

\subsection*{The lower side: every exponent below $1$}
\begin{theorem*}[A$'$]
For every $\alpha<1$ there is $c_\alpha>0$ such that $G(M)\ge c_\alpha M^\alpha$ for all large $M$, on $\T^2$ and on $\R^2$. More precisely, for $0<\eps<\frac1{10}$ and small $\kappa$ there is a smooth periodic datum with $|\Theta_0|\le1$ and $|\nabla\Theta_0|\le\kappa^{-\eps}$ whose solution of $\Theta_t+u\cdot\nabla\Theta+\kappa\Lambda\Theta=0$ has a gradient of size at least $\frac12\kappa^{-1+3\eps}$ at a time $t\le C\log\frac1\kappa$.
\end{theorem*}
\noindent\emph{Mechanism.} The background is a steady state $\theta_s=F(\psi)$, $\Lambda\psi=F(\psi)$, of the equation without dissipation on the cylinder $(\R/2\pi L\mathbb Z)\times\R$, $L=\log^2\frac1\kappa$; it is odd in $x$ and in $y$, $F$ is non-decreasing and vanishes near $0$. The origin is a hyperbolic point; the fluid comes along the $x$-axis and leaves along the $y$-axis to infinity, so no fluid returns, and the supply lasts for the time $\log\frac1\kappa$. Since $\psi_y>0$ for $0<x<\pi L$, the function $\psi_y$ is the ground state of $\Lambda-F'(\psi)$ among all functions that are odd in $x$; so the flow is stable in this class up to a translation in $y$, with constants $\kappa^{-o(1)}$, for times $O(\log\frac1\kappa)$. The datum is $\theta_s+\frac bLx$ near the axes, $b=\kappa^\eps$. The second part is compressed towards the $y$-axis and forms a front of the width $h(t)\approx e^{-\lambda t}$, which is increasing in $x$. This part $\Theta_{\mathrm{in}}$ of the solution (it solves the linear equation with the same velocity) is compared with an approximate solution $B(x,y,t)$ that contains the interaction of the front with itself and the dissipation up to an error $\kappa^{10}$. For the difference $w=\Theta_{\mathrm{in}}-B$ one uses the density $p=\int_{B}^{\Theta_{\mathrm{in}}}(B^{-1}(q)-x)\,dq\ge0$, where $B^{-1}$ is the inverse function in $x$. In the equation for $\int p$ the dangerous term is $\int w\,\partial_y\Lambda^{-1}w=0$. The result is $\int p\le\kappa^{2-o(1)}b$, while a gradient below $\kappa^{-1+3\eps}$ at the time when $h=\kappa^{1-\eps}$ would give $\int p\ge\kappa^{2-2\eps+o(1)}b$.

\emph{The limit of one compression.} If the compression $-e\cdot\partial_eu$, $e=\nabla\theta/|\nabla\theta|$, is at most $S$ at the points where $|\nabla\theta|$ is largest, then $\|\nabla\theta\|_\infty\le\max(\|\nabla\theta_0\|_\infty,CMS)$. So exponents above $1$ need a compressing strain that grows with $M$. Now $M^{1-}\le G(M)\le e^{CM}$.
```
