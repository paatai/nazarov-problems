Curated by Paata Ivanisvili

# N165 (critical SQG, growth of the gradient), statements A7: blind reconstruction

Started: 30 December 2026, 01:16 PT. Level 1, from Section 4 on level 2 (`blind_inputs/n165_A7_level2_hints.md`). Only other input on this subject: `blind_inputs/n165_A7_blind_statements.md` (md5 1704c44cae7791920fafa64fda0fc8f1) and CHECK_BRIEF.md. In a folder listing I saw the name of `n165_A7_audit_version.tex`; it was not opened.

| Claim | Result |
|---|---|
| Statement 1 | PROVED at level 2 (Sections 1 and 16) |
| Statement 2 | PROVED at level 2 (Sections 4–16); at level 1 NOT DONE |

## 0. Skeleton
Statement 2 gives Statement 1 by scaling (to be checked first). The main work is Statement 2.

## 1. Statement 2 implies Statement 1
Let α < 1. It is enough to consider α close to 1; put ε = min(1/100, (1−α)/4). Let M ≥ 1/κ₀ and κ = 1/M. Take Θ from Statement 2 on (ℝ/2D₂ℤ)², put ν = D₂/π and θ(x,t) = κ^{-1}Θ(νx, νt/κ).
- θ is 2π-periodic, smooth, and solves the first equation. |θ₀|_∞ ≤ κ^{-1} = M.
- Θ₀ is odd in x₁, so θ₀ has mean zero. θ₀ is not constant, because otherwise ∇Θ(t) = 0 for all t.
- The factor κ^{-1}ν cancels in the quotient. So for the time t of Statement 2
 sup_s|∇θ(s)|_∞ / |∇θ₀|_∞ ≥ κ^{-1+3ε}/(C log(1/κ)) ≥ c κ^{-1+4ε} = c M^{1−4ε} ≥ c M^α.
Hence G_T(M) ≥ cM^α. By Fact 2 the left side is at most G_R(M), so G_R(M) ≥ cM^α. ∎
So only Statement 2 has to be proved.

## 2. Notes on Statement 2 (plan, not yet a proof)
**Heuristic.** A hyperbolic point with strain a ~ 1 that survives for the time T = a^{-1}(1−ε)log(1/κ) compresses a scale 1 to the scale ℓ = κ^{1−ε}. The dissipation rate at the scale ℓ is κ/ℓ = κ^ε, and ∫₀^T κ/ℓ(t) dt = O(κ^ε). So a perturbation of amplitude δ = κ^ε reaches the gradient δ/ℓ = κ^{−1+2ε}. The point of the proof: the strain at the hyperbolic point has to survive although ∇u can be as large as ∇Θ.

**(A) On the axis.** Θ odd in x₁ is preserved. Then u₁ = 0, Θ = 0 on x₁ = 0, and g(x₂,t) = ∂₁Θ(0,x₂,t) satisfies
 g_t + u₂∂₂g = −(∂₁u₁)g − κ(Λ∂₁Θ)(0,x₂,t).

**(B) A stable steady state.** Let W be in the lowest eigenspace of Λ on a torus (eigenvalue μ). Then u_W·∇W = 0. For every solution of (E_κ) with mean zero put F = ½Σ_k(1−μ/|k|)|Θ̂_k|² ≥ 0. The two identities
 d/dt ½‖Θ‖₂² = −κ‖Λ^{1/2}Θ‖₂², d/dt ½⟨Θ,Λ^{-1}Θ⟩ = −κ‖Θ‖₂²
give dF/dt = −κΣ(|k|−μ)|Θ̂_k|² ≤ 0. So the part of Θ outside the eigenspace stays as small in L² as it is at the time 0 (up to a constant), for all times, also in the nonlinear problem.
*Example:* W = cos z₁ − cos z₂ on (ℝ/2πℤ)², μ = 1. In the coordinates x₁ = (z₁−z₂)/√2, x₂ = (z₁+z₂)/√2 it is odd in x₁, it lives on (ℝ/2D₂ℤ)² with D₂ = √2π, and the origin is a hyperbolic point whose axes are the coordinate axes.

**(C) What (B) gives.** The strain at the origin caused by the part of Θ−W at a distance ≥ r is O(δr^{-2}), uniformly in time. Only the part near the origin has to be controlled, and there one needs that Θ−W depends weakly on x₂.

**(D) The danger.** Near the axis let Θ−W look like δg(x₁/ℓ(t)) with a small dependence on x₂. For h = ∂₂Θ
 h_t + u·∇h = −(∂₂u₂)h + (R₂h)∂₁Θ − κΛh   (R₂ of order 0, up to the sign),
and ∂₁Θ ~ δ/ℓ ≫ 1. A sup-norm argument allows the growth exp(∫δ/ℓ dt), which is useless. If the profile g is not monotone, such a growth of modes with wave length ~ ℓ is a real shear instability. If g is monotone, the profile should be stable.

**(E) A functional for monotone layers.** Suppose ∂₁Θ > 0 in the region. The level sets are graphs x₁ = X_λ(x₂,t), with slope p_λ = ∂₂X_λ = −∂₂Θ/∂₁Θ. Without dissipation
 ∂_t X_λ = c∫dμ∫ (p_μ(s) − p_λ(x₂)) / D ds + (outer flow),  D² = (X_λ(x₂)−X_μ(s))² + (x₂−s)².
The leading part of the equation for p is skew-symmetric in L²(dλ dx₂). So
 𝓔 = ∫∫ p_λ² dx₂ dλ = ∫ (∂₂Θ)²/∂₁Θ dx
has no term of the size δ/ℓ·𝓔; the remaining self-interaction terms are cubic in p. In the outer flow (strain a) 𝓔 decays. *To be done:* the cubic terms with their singular kernel, the dissipation, the ends of the region. It is not clear yet that this closes; I look for a simpler design first.

**(F) Sizes in the layer.** Let ℓ(t) = e^{−at}. In the outer flow alone the slopes decay like ℓ². The far part of Θ−W gives, by oddness in x₁, only u₁ = x₁·O(δ), so in the layer |x₁| ≲ ℓ a forcing O(δℓ) for X_λ and for p_λ. So one expects |p_λ| ≲ δℓ. Then the self-interaction terms that are quadratic in the unknown p have the rate δ·|p|/ℓ ~ δ², which is ≪ a, and e^{Cδ² log(1/κ)} is harmless for δ = κ^ε. What remains is the linear term with the kernel (p_μ(s)−p_λ(x₂))/D, of the size δ/ℓ, and it is skew-symmetric (E).

**(G) What does not work.**
1. Sup-norm bounds for ∂₂Θ: rate δ/ℓ, see (D).
2. Testing Θ with weights w(x₁), for example x₁^{−1−s}: the quadratic term is ½∬ΘΘ (x₂−y₂)(w'(x₁)−w'(y₁))/|x−y|³. It has no sign, also not for data that are odd in both variables and ≥ 0 in the quadrant. Its trivial bound is δ² log, but one would need ≪ δℓ.

**(H) Open points of this plan.**
1. The picture of level sets that are graphs needs that the gradient of the layer dominates ∂₁W = O(1). At t = 0 this fails for a layer of width 1 and amplitude δ. (The factor log(1/κ) that is allowed for |∇Θ₀| may be meant for this.)
2. The ends of the layer: the skew-symmetric operator is nonlocal in x₂, and outside a neighbourhood of the origin the layer is no graph over x₂. One needs a localized version of 𝓔.
3. The dissipation in 𝓔.

**(I) A better regime.** κ₀ and C may depend on ε. So the layer can have amplitude 1 and the outer strain can be a small constant b = b(ε), with T = O(b^{-1} log(1/κ)). Then ∂₁Θ > 0 is dominated by the layer, and H1 disappears. Errors of the rate O(b²) cost only the exponent O(b) ≤ ε. New difficulty: the layer produces a jet u₂ ~ 1 on the axis. A particle on the axis moves over the length ~ T, so the strain must act along a distance of order log(1/κ). This suggests D₂ ~ log(1/κ).

## 3. The exact point where I am stuck (level 1)
Needed, for T = C_ε log(1/κ), as long as |∇Θ|_∞ ≤ κ^{−1+3ε}:

**Missing Lemma (stability of the layer).** Let Θ be odd in x₁ and increasing in x₁ near the axis, close to S(x₁/ℓ) at the time 0, in an outer flow with the strain b. Then up to the time T the strain −∂₁u₁ at the axis stays ≥ (1−ε)b along the particle on the axis, although |∇Θ| ~ 1/ℓ(t) → κ^{−1+3ε}.

What I have: the unlocalized functional 𝓔 = ∫(∂₂Θ)²/∂₁Θ, formally without a term of the size (1/ℓ)𝓔.
What is missing:
 (a) a localized or global version of 𝓔 (ends of the layer in x₂; the region where Θ is not increasing in x₁);
 (b) the passage from 𝓔 to the pointwise bound of ∂₁u₁ on the axis, with a loss of at most ℓ^{−O(ε)};
 (c) the sign or size of the term from κΛ in the equation for 𝓔;
 (d) data for which the outer strain b lasts for the time T although the layer has amplitude 1. The L² stability (B) gives this only if the layer is small in L².

**State:** Statement 2 ⟹ Statement 1 is proved (Section 1). Statement 2 is NOT DONE; nothing in Section 2 except (A) and (B) is a proof. No refutation found.

# LEVEL 2 (hints: blind_inputs/n165_A7_level2_hints.md, md5 07eea4111a550e8e58d4a99a5dca702a; notation from there)

## 4. Proposition 2.1 (steady flow): PROVED
Q = (0,D)×(0,∞). For functions odd in x₁, x₂ let g_Q be the kernel of Λ^{-1} = π^{-1/2}∫s^{-1/2}e^{sΔ}ds on Q (Dirichlet heat kernel). It is > 0 and increases with the domain.

**Existence.** ψ₀ = Λ^{-1}(sgn x₁ sgn x₂), ψ_{n+1} = Λ^{-1}F(ψ_n). F ≤ 1 is non-decreasing and g_Q > 0, so ψ_n decreases on Q to some ψ_* ≥ 0, and ψ_* = Λ^{-1}F(ψ_*) by dominated convergence.
*Barrier.* For x ∈ E the disc B(x,A) lies in Q, and E contains a disc of radius A/8 at a distance ≤ A/2 from x (D ≥ 4A). Since g_Q ≥ g_{B(x,A)} ≥ c/|x−y| for |x−y| ≤ 3A/4, we get Λ^{-1}1_E ≥ cA on E. Choose A with cA ≥ 2. If ψ_n ≥ Λ^{-1}1_E, then F(ψ_n) ≥ F(2) = 1 on E, hence ψ_{n+1} ≥ Λ^{-1}1_E. So ψ_* ≥ 2 and Θ_* = 1 on E.

**(b).** |ψ_*| ≤ ∫g ≤ CD by the decay of g. ψ_* is C^{1,α} (Θ_* bounded, then Hölder, then Lipschitz with the constant m = sup|∇ψ_*|). Splitting at |x−y| = r: m ≤ C(log(D/r) + rm); a small r gives m ≤ C log D. *Lower bound:* for 0 < x₁ ≤ D/2, x₂ > 0 there is a disc in E of radius A at a distance ≤ 4A from x; a fixed rectangle or half-strip in Q contains both, and its kernel is ≥ c min{1,x₁}min{1,x₂} (Hopf). So ψ_* ≥ Λ^{-1}1_E has this bound.

**(a).** Let f be odd in x₁, x₂ and non-decreasing in x₂ on H. Then ∂₂Λ^{-1}f = Λ^{-1}∂₂f ≥ 0 on H, because g > 0 there. If moreover f is even about x₁ = D/2 and non-decreasing in x₁ on (0,D/2)×(0,∞), then ∂₁f is odd about x₁ = ±D/2 and in x₂, and ≥ 0 on (−D/2,D/2)×(0,∞); the Dirichlet kernel of this half-strip gives ∂₁Λ^{-1}f ≥ 0 there. F preserves these properties, so ψ_n and ψ_* have them. (A jump of f is a positive measure in ∂_jf.)

**(c).** φ_*′(x₂) = ∂₁(∂₂ψ_*)(0,x₂) ≥ 0, since ∂₂ψ_* ≥ 0 on H and = 0 on x₁ = 0. Moreover ∂₂ψ_* = ∫_H g ∂₂Θ_*, and ∫₀^A∂₂Θ_*(y₁,y₂)dy₂ = 1 for A ≤ y₁ ≤ D−A. For |x₂| ≤ 1 and y ∈ [A,2A]×[0,A] we have ∂_{x₁}g(0,x₂;y) ≥ c. So φ_*′ ≥ c on [−1,1]. In the same way U₀′ = ∂₂(∂₁ψ_*)(x₁,0) ≥ 0 on [0,D/2), and U₀′ ≥ c on [0,1], from ∫₀^A∂₁Θ_*dy₁ = 1 for y₂ ≥ A. Integrate; φ_*(0) = U₀(0) = 0.

**(d).** Θ_* = 0 where |ψ_*| ≤ 1. The set {|ψ_*| ≤ ¾} has a distance ≥ c/log D from {|ψ_*| > 1}. So for m ≥ 2 ∇^mψ_*(x) = ∫∇^m_x g Θ_* over |x−y| ≥ c/log D is ≤ C(log D)^{m−1}. If |x| ≤ 3, the odd reflections give |∇_x g_Q(x,y)| ≤ C|y|^{-3} for |y| ≥ 10, so |∇ψ_*| ≤ C there; then the distance is ≥ c for |x| ≤ 2, and all derivatives are ≤ C. ∎

## 5. Lemma 2.2 (ψ_m = ψ_∞) and Lemma 2.3 (convergence as x₂ → ∞): PROVED
**The strip.** Since ψ_* ≥ Λ^{-1}1_E and g(x,y) ≥ c x₁/|x−y|² for y ∈ E, 4A ≤ |x−y| ≤ D/8, y₁ ≥ |x−y|/2, we have for 0 < x₁ ≤ 1, x₂ ≥ D
 ψ_*(x) ≥ c x₁ ∫_{4A}^{D/8} dr/r ≥ c x₁ log D, and the same for ψ_∞, ψ_m.
As ψ_* is monotone in x₁ on (0,D/2) and symmetric, ψ_* ≥ 2 for δ ≤ x₁ ≤ D−δ, x₂ ≥ D, with δ = C/log D. There F(ψ) = 1 for every ψ ≥ ψ_*.

**Kernel bound (K).** With S = {y₁ < δ or y₁ > D−δ} and β = c₀/D (c₀ small):
 sup_x ∫_{y∈S} g(x,y) e^{β|x₂−y₂|} dy ≤ Cδ.
*Proof.* By the Dirichlet condition g ≤ C min{|x−y|^{-1}, y₁|x−y|^{-2}} e^{−c|x−y|/D} near y₁ = 0. Integration in y₂ gives C(1 + log⁺(y₁/|x₁−y₁|)), and the integral over y₁ < δ is ≤ Cδ. The other end is the same.

**Lemma 2.2.** Let d = ψ_m − ψ_∞ ≥ 0. Then Λd = F(ψ_m) − F(ψ_∞), which is between 0 and d, and it is 0 outside S. So d ≤ ∫_S g d ≤ Cδ sup d. For large D Cδ < 1, hence d = 0. ∎

**Lemma 2.3.** Let d = ψ_∞ − ψ_* ≥ 0 on H (bounded by CD) and q = F(ψ_∞) − F(ψ_*). Then 0 ≤ q ≤ min{d,2} for all x₂, and q = 0 outside S for x₂ ≥ D. So for x₂ ≥ D
 d(x) ≤ ∫_{y∈S, y₂≥D} g d dy + 2∫_{y₂<D} g(x,y) dy.
For R > 0 let m_R = sup_{x₂≥D} d(x) e^{β min(x₂,R)} < ∞. As min(x₂,R) − min(y₂,R) ≤ |x₂−y₂|, (K) gives m_R ≤ Cδ m_R + CD e^{βD}, so m_R ≤ CD uniformly in R. Hence d ≤ CD e^{−c₀x₂/D} for x₂ ≥ D.
*Gradient.* q is Lipschitz with the constant C log D, and 0 ≤ q ≤ d. For ν = sup of d over |x₂−y₂| ≤ x₂/2 the part |x−y| ≤ ν of ∇Λ^{-1}q is ≤ Cν log D, the part ν ≤ |x−y| ≤ x₂/2 is ≤ Cν log(D/ν), and the rest is ≤ Ce^{−cx₂/D}. So |∇d| ≤ C D² e^{−cx₂/D}. For x₂ ≥ D³ and large D both are ≤ ½e^{−x₂/D²}.
*Higher derivatives.* If |ψ_∞(x)| ≤ ¾, then ψ_* ≤ ψ_∞ ≤ 1 on B(x, c/log D), so q = 0 there, and ∇^m d = ∫_{|x−y| ≥ c/log D} ∇^m g q ≤ C(log D)^m sup d + Ce^{−cx₂/D} ≤ Ce^{−x₂/D²}. ∎

| statement | status | level |
|---|---|---|
| Proposition 2.1 | PROVED | 2 |
| Lemma 2.2, Lemma 2.3 | PROVED | 2 |

## 6. Lemma 3.1 (l:min, weighted energy-Casimir inequality): PROVED
**Set-up.** f^λ = Ψ^λ − ψ_*. For x ∈ H choose λ(x) with Ψ^{λ(x)}(x) = ψ_*(x) + h(x), so f^{λ(x)}(x) = h(x), f⁰ = 0, and λ ↦ f^λ(x) is continuous and non-decreasing. Integrals ∫₀^{λ}…d f^λ(x) are Stieltjes integrals. Everything is written on H (all integrands are even).
*Lipschitz bound:* |f^λ(x) − f^λ(y)| ≤ ℓ^C min{1,|x−y|} for λ between 0 and λ(x) or λ(y). For |λ| ≤ 2 this is |∇Ψ^λ| ≤ C log D. If λ(x) > 2, then (λ(x)−1)ψ₀^∞(x) = ψ_*(x)+h(x) ≤ ℓ^C min{1,x₁} (near x₁ = D symmetric) and ψ₀^∞ ≥ c min{1,x₁}; so λ(x) ≤ ℓ^C.

**Step 1 (sign of the leaves).** By (leaf), F(Ψ^λ) ≤ ΛΨ^λ for λ ≥ 0 and ≥ for λ ≤ 0. So in both cases
 Φ(ψ_*+h) − Φ(ψ_*) − F(ψ_*)h = ∫₀^{λ(x)}(F(Ψ^λ) − F(ψ_*)) df^λ(x) ≤ ∫₀^{λ(x)} Λf^λ(x) df^λ(x) =: R(x).

**Step 2 (pairs).** Insert Λf = ∫(f(x)−f(y))k⁻dy + ef. The killing term of R is ∫₀^{λ(x)} e f df = ½eh², the same as in ½hΛh. Let A(x,y) = ∫₀^{λ(x)}(f^λ(x) − f^λ(y))df^λ(x). *Claim:* A(x,y) + A(y,x) ≤ ½(h(x)−h(y))².
Let λ(x) ≥ λ(y) and G(λ) = f^λ(x) − f^λ(y). Suppose first 0 ≤ λ(y). The part 0 ≤ λ ≤ λ(y) of the sum is ∫G dG = ½(f^{λ(y)}(x) − h(y))². For λ(y) ≤ λ ≤ λ(x) only A(x,y) contributes, f^λ(y) ≥ h(y) and df^λ(x) ≥ 0, so this part is ≤ ∫(f^λ(x) − h(y))df^λ(x) = ½(h(x)−h(y))² − ½(f^{λ(y)}(x)−h(y))². The case λ(x) ≤ 0 follows by exchanging signs. If λ(y) < 0 < λ(x), then A(x,y) ≤ ∫₀^{λ(x)} f^λ(x)df^λ(x) = ½h(x)², because f^λ(y) ≥ 0, and A(y,x) ≤ ½h(y)²; the sum is ≤ ½(h(x)−h(y))², because h(x) ≥ 0 ≥ h(y).

**Step 3 (weight).** All integrals are first taken over |x−y| > δ, then δ → 0. With ϱ̄ = ½(ϱ(x)+ϱ(y))
 ½∫ϱhΛh = ½∫ϱeh² + ¼∬ϱ̄ (h(x)−h(y))²k⁻ + ⅛∬(ϱ(x)−ϱ(y))(h(x)²−h(y)²)k⁻,
 ∫ϱR = ½∫ϱeh² + ½∬ϱ̄ [A(x,y)+A(y,x)]k⁻ + ¼∬(ϱ(x)−ϱ(y))[A(x,y)−A(y,x)]k⁻.
By Step 2 the main parts have a difference ≥ 0. For the errors: |ϱ(x)−ϱ(y)| ≤ (|x−y|/D₃)e^{|x−y|/D₃}min{ϱ(x),ϱ(y)}, and |h(x)²−h(y)²| + |A(x,y)−A(y,x)| ≤ ℓ^C min{1,|x−y|}(|h(x)|+|h(y)|). As ∫|x−y|min{1,|x−y|}|x−y|^{-3}e^{−c|x−y|/D}dy ≤ C log D, both errors are ≤ (ℓ^C/D₃)∫ϱ|h|. With Step 1 J_ϱ(h) ≥ −(ℓ^C/D₃)∫ϱ|h|. ∎

## 7. Proposition 3.2 (p:stab): PROVED
By the invariance (per) let |z₀| ≤ ½D₂. For |x₂| ≥ ¾D₂ ϱ ≤ exp(−κ^{-ε/3}), and on |x₂| ≤ ¾D₂ Θ_b, ψ_b agree with Θ_*, ψ_* up to exp(−κ^{-ε/2}). So Θ_b may be replaced by Θ_* with errors smaller than every power of κ. Put θ = Θ−Θ_*, h = ψ−ψ_*, θ = Λh; |h| ≤ CD, |∇h| ≤ Cℓ, and h ∈ C^{1,1/4} with a finite norm (qualitatively).

**The functional.** Let Φ* be the convex conjugate of Φ: Φ*(q) = |q| + ½q² for |q| ≤ 1. Since F = Φ′ is 1-Lipschitz, the Fenchel gap satisfies
 𝔤 := Φ*(Θ) + Φ(ψ) − Θψ ≥ ½(Θ − F(ψ))².
Let 𝓗(t) = ∫ϱ[Φ*(Θ) − Φ*(Θ_*) − ψ_*θ − ½hθ]. From Φ*(Θ_*) = Θ_*ψ_* − Φ(ψ_*) one gets exactly
 𝓗 = ∫ϱ𝔤 + J_ϱ(h).
Put q = Θ − F(ψ), y = (∫ϱh²)^{1/2}. By Lemma 3.1 and ∫ϱ ≤ CDD₃: ½∫ϱq² ≤ ∫ϱ𝔤 ≤ 𝓗 + ℓ^C D₃^{-1/2} y.   (7.1)

**h_t.** As u·∇ψ = 0, u·∇Θ = ∇·(uΘ) = ∇·(uq) + ∇·(uF(ψ)) = ∇·(uq). So h_t = −Λ^{-1}∇·(uq) − κΘ. Λ^{-1}∇ is a Calderón–Zygmund operator, and its commutator with ϱ^{1/2} has the kernel ≤ C|x−y|^{-1}D₃^{-1}e^{−c|x−y|/D}ϱ^{1/2}. With |u| ≤ Cℓ:
 (∫ϱh_t²)^{1/2} ≤ Cℓ(∫ϱq²)^{1/2} + κℓ^C D₃^{1/2}, so |y′| ≤ the same.   (7.2)

**𝓗′.** 𝓗′ = ∫ϱ[(Φ*)′(Θ) − ψ]Θ_t + ½∫ϱ(hΛh_t − h_tΛh).
- *Commutator:* the last term is ½∫h_t[Λ,ϱ]h, with a kernel ≤ C|x−y|^{-2}D₃^{-1}e^{−c|x−y|/D}ϱ after symmetrization, plus an operator of order 0 with norm C/D₃; so it is ≤ (ℓ^C/D₃) y (∫ϱh_t²)^{1/2}.
- *Transport:* since u·∇ψ = 0, it gives ∫ϱ′u₂(Φ*(Θ) − ψΘ) = ∫ϱ′u₂𝔤 − ∫ϱ′u₂Φ(ψ). The last integral is ∫ϱ′(x₂)∂₁[∫₀^ψΦ]dx = 0 (periodic in x₁). So this part is ≤ (Cℓ/D₃)∫ϱ𝔤.
- *Dissipation:* Φ* is convex, so (Φ*)′(Θ)ΛΘ ≥ ΛΦ*(Θ) (at Θ = 0 approximate |q| by smooth convex functions), and −κ∫ϱΛΦ*(Θ) = −κ∫Φ*(Θ)Λϱ ≤ κℓ^C D₃. Also κ|∫ϱψΛΘ| = κ|∫ΘΛ(ϱψ)| ≤ κℓ^C D₃.

**End.** Initially |θ₀| ≤ 5a, |h₀| ≤ CDa, so 𝓗(0) ≤ ℓ^C aD₃ = ℓ^Cκ^{ε/2} and y(0) ≤ ℓ^C aD₃^{1/2} ≤ κ^{ε/2}. Let Y = max_{[0,t]}y, Z = max_{[0,t]}∫ϱ𝔤. For t ≤ T₀ = C₀ℓ: Z ≤ ℓ^Cκ^{ε/2} + (ℓ^C/D₃)(Z + Y(Z^{1/2}+κ^{1/2})) + ℓ^Cκ^{ε/4}Y and Y ≤ κ^{ε/2} + ℓ^C Z^{1/2} + κ^{1/2}. Insert Y: Z ≤ ℓ^Cκ^{ε/2} + ℓ^Cκ^{ε/4}Z^{1/2} + ½Z, so Z ≤ ℓ^Cκ^{ε/2} and Y² ≤ ℓ^Cκ^{ε/2}. Finally |θ| ≤ |q| + |F(ψ)−F(ψ_*)| ≤ |q| + |h|, and ϱ ≥ e^{-2} for |x₂−z₀| ≤ D₃. So the integral is ≤ ℓ^Cκ^{ε/2} ≤ κ^{ε/5}. ∎

## 8. Lemma 4.1 (l:size): in work
**8.1 ψ is close to ψ_b in the sup norm.** With h = ψ−ψ_b, |∇h| ≤ Cℓ and Proposition 3.2: if |h(x)| = η, then |h| ≥ η/2 on a disc of radius cη/ℓ, so η⁴ ≤ Cℓ²κ^{ε/5} and |h| ≤ κ^{ε/21}. (PROVED)

**8.2 Conditional statement (PROVED).** Suppose that |Θ| ≤ ℓ^{-5} on {|ψ_b| ≤ ¾} for t ≤ t₁ ≤ T₀. Then |Θ| ≤ 5a on {|ψ_b| ≤ ½} for t ≤ t₁.
*Proof.* Let r = ℓ^{-3}. For |ψ_b(x)| ≤ ⅔ write ∇h(x) = ∫∇g(x,y)(Θ−Θ_b)(y)dy. The part |x−y| ≤ κ is ≤ C (gradient bound κ^{-1}), more precisely ≤ Cℓ^{-5} after splitting at |x−y| = κℓ^{-5}. The part up to r is ≤ C sup|Θ| log(1/κ) ≤ Cℓ^{-4}, since B(x,r) ⊂ {|ψ_b| ≤ ¾} and Θ_b = 0 there. The part |x−y| ≥ r is ≤ r^{-1}κ^{ε/11}. So |∇h| ≤ Cℓ^{-4}, and along a trajectory of u
 |Dψ_b/Dt| = |(u−u_b)·∇ψ_b| ≤ Cℓ^{-4}log D (up to exponentially small terms).
Over the time T₀ ψ_b changes by less than 1/20. Let s(t) = ½ + (T₀−t)/(10T₀) and m(t) = sup{|Θ(x,t)| : |ψ_b(x)| ≤ s(t)}. The set {|ψ_b| ≤ s(t)} is not entered from outside. At a maximum point the dissipation gives d m/dt ≤ κ∫_{|ψ_b(y)|>s(t)}k(x−y)dy, or, with r-distance, ≤ κ/r, where the points within the distance r of the boundary of the set are treated by the time-dependent margin. So m(t) ≤ 4a + Cκℓ^C ≤ 5a. ∎

**8.3 What is missing.** The hypothesis of 8.2. The L² bound allows a set of the area κ^{ε/5} where |Θ| ~ 1. The velocity near such a set is of order 1 (up to logarithms), so a small dipole could travel. One has to show that no such piece enters {|ψ_b| ≤ ¾}. An iteration for J_k = ∫(|Θ|−4a)₊² ζ_k(ψ) with nested cut-offs gives only J ≤ ℓ^Cκ^{c}, not J ≪ κ², because ψ_t is small only in L².

| statement | status | level |
|---|---|---|
| Lemma 3.1 (energy-Casimir), Proposition 3.2 (stability) | PROVED | 2 |
| Lemma 4.1 (size near the axes) | PROVED in Section 9 (Section 8 contains the way to it) | 2 |

**8.4 Idea for the hypothesis of 8.2 (one sign, symmetrization).** Work on H; the case ψ_b < 0 is symmetric. Large positive values start in {ψ_b ≥ 1}, large negative values in {ψ_b ≤ −1}. A small dipole that travels by itself needs both signs. So follow the first time at which a large value of the wrong sign, or any large value, is seen in a layer {s−δ ≤ ψ_b ≤ s} ⊂ {¼ ≤ ψ_b ≤ 1}, δ = ℓ^{-C}. Before this time Θ ≥ −Ca on {ψ_b ≥ ¼}.

**8.5 Key estimate (PROVED).** Let ζ be a smooth function with support in an open set 𝒪 on which Θ_b = 0, |∇^mζ| ≤ ℓ^C (m ≤ 2), and let 𝒪′ be its ℓ^{-C}-neighbourhood, where also Θ_b = 0. Let f = Θ on 𝒪′ and J = ∫_{𝒪′}|Θ|dx. Then
 |∫Θ (u−u_b)·∇ζ dx| ≤ ℓ^C (κ^{ε/11} J + J^{3/2}).
*Proof.* Write u−u_b = ∇^⊥Λ^{-1}(Θ−Θ_b), and split the kernel g = g₁ + g₂ with g₁ supported in |x−y| ≤ ℓ^{-C}/4 and g₂ smooth at the scale ℓ^{-C}. By Proposition 3.2 the velocity from g₂ is ≤ ℓ^Cκ^{ε/10}; this gives the first term. In the part with g₁ only the values of Θ in 𝒪′ enter, and symmetrization gives
 ½∬Θ(x)Θ(y) ∇^⊥g₁(x−y)·(∇ζ(x)−∇ζ(y)) dx dy,
whose kernel is ≤ ℓ^C|x−y|^{-1}. For |Θ| ≤ 1 we have ∫_{𝒪′}|Θ(y)||x−y|^{-1}dy ≤ C J^{1/2} (rearrangement). (The part of g − 1/(2π|x−y|) that is smooth is put into g₂.) ∎
So in contrast to 8.3 the transport of the *linear* quantity ∫Θζ out of its region is small of higher order: J^{3/2} instead of J.

**8.6 Iteration (to be written out next).** With nested cut-offs ζ_k = ζ_k(ψ_b), Θ₊ = Θ + O(a) in the layer, and M_k = sup_t ∫(Θ+C_ka)ζ_k: M_{k+1} ≤ ℓ^C(a + κ^{ε/11}M_k + M_k^{3/2}+κ). The term a (the small values themselves) has to be separated from the large values before one can reach M ≪ κ². This is the point to be settled.

## 9. Lemma 4.1 (l:size): PROVED, with C = 7 (8.2 and 8.6 are not needed)
*Claim:* |Θ| ≤ 7a on {|ψ_b| ≤ ½} for t ≤ T₀. Work on H and consider
 (A₋) Θ ≥ −7a on {ψ_b ≥ 0},  (A₊) Θ ≤ 7a on {ψ_b ≤ 0}.
At t = 0 they hold with 4a, because Θ_b ≥ 0 on the first set and ≤ 0 on the second one. Suppose that both hold on [0,t₁], t₁ ≤ T₀. I show Θ ≤ 6.1a on {ψ_b ≤ ¾}, and by symmetry Θ ≥ −6.1a on {ψ_b ≥ −¾}. By continuity (A±) then hold up to T₀, and the claim follows.

**Functional.** N = ⌈48/ε⌉. For 0 ≤ k ≤ N let ζ_k be a smooth function of ψ_b, ζ_k = 1 for ψ_b ≤ ¾ + (N−k+1)/(8N+16), ζ_k = 0 for ψ_b ≥ ¾ + (N−k+2)/(8N+16) (≤ ⅞), monotone in between. So ζ_{k−1} = 1 on a neighbourhood (of width ℓ^{-C}) of supp ζ_k, and |∇^mζ_k| ≤ ℓ^C. Let λ(t) = 5a + κℓ^{C}t ≤ 5.1a, β = (Θ−λ)₊, J_k = sup_{t≤t₁,z₀}∫_Hϱβζ_k dx.

**Start.** On {ψ_b ≤ ⅞} we have ψ ≤ 0.9 by 8.1. Let Θ > 0. If 0 ≤ ψ ≤ 0.9, then 𝔤 ≥ Θ − Θψ ≥ Θ/10; if ψ < 0, then 𝔤 ≥ Θ + Θ|ψ| ≥ Θ. So β ≤ 10𝔤 there, and ∫ϱ𝔤 ≤ ℓ^Cκ^{ε/2} (Section 7) gives J₀ ≤ ℓ^Cκ^{ε/2}.

**Step k−1 → k.** At t = 0 β = 0 on supp ζ_k. Let Λ₁ be the part of Λ with |x−y| ≤ ℓ^{-C}, which acts inside {ζ_{k−1} = 1}. The rest of κΛΘ is ≥ −κℓ^C, and λ′ = κℓ^C absorbs it. β is a convex function of Θ, so β′Λ₁Θ ≥ Λ₁β. As u_b·∇ζ_k = 0,
 d/dt∫ϱβζ_k ≤ ∫ϱβ(u−u_b)·∇ζ_k + ∫βζ_ku₂ϱ′ − κ∫βΛ₁(ϱζ_k).
The last two terms are ≤ ℓ^C(D₃^{-1}+κ)J_{k−1}. In the first one x lies in the layer {¾ ≤ ψ_b ≤ ⅞}. Split u−u_b = ∇^⊥(g₁+g₂)(Θ−Θ_b) as in 8.5.
- g₂: the velocity is ≤ ℓ^Cκ^{ε/11} (Proposition 3.2).
- g₁: only Θ near the layer enters; there Θ_b = 0, ζ_{k−1} = 1, and Θ = β + τ with τ = min(Θ,λ), |τ| ≤ 7a by (A₋). τ has the Lipschitz constant κ^{-1}, so the velocity from τ is ≤ Caℓ (split at |x−y| = aκ).
- the part of g₁ with β: symmetrization with the weight ϱζ_k gives ≤ ℓ^C∬ϱ(x)β(x)β(y)|x−y|^{-1} ≤ ℓ^C J_{k−1}^{3/2}.
So J_k ≤ ℓ^C(κ^{ε/11} + a + κ^{ε/2} + J_{k−1}^{1/2})J_{k−1} ≤ κ^{ε/12}J_{k−1}, and J_N ≤ κ^{Nε/12} ≤ κ⁴.

**Pointwise.** Suppose Θ(x,t) ≥ λ + a and ψ_b(x) ≤ ¾. Then ζ_N = 1 and β ≥ a/2 on B(x,aκ/2)∩H, by |∇Θ| ≤ κ^{-1}. (Θ = 0 on ∂H, so this disc lies in H.) With z₀ = x₂ we get J_N ≥ ca³κ² > κ⁴, a contradiction. So Θ ≤ λ + a ≤ 6.1a on {ψ_b ≤ ¾}. ∎

## 10. Lemma 5.1 (l:flow), first derivatives: PROVED
Notation: u_* = (u₁,u₂), α = −∂₁u₁ = ∂₂u₂; m(x) = min{1,|x₁|}·min{1,|x₂|} ≤ Cs₁ on 𝒟*. By oddness |u₁| + |∂₂u₁| ≤ γ|x₁|, |u₂| + |∂₁u₂| ≤ γ|x₂|. On the axes α ≥ 0. ∇²u is ≤ γ, and α is even in x₁ and in x₂; so α ≥ −γ min{x₁²,x₂²} ≥ −γs₁ on 𝒟*, and ∫₀^t α₋(X)ds ≤ 1.
Let E(s) = exp∫_s^t α(X(τ))dτ. So E(σ) ≤ 3E(s) for s ≤ σ.   (10.1)

**X₁.** X₁′ = u₁(X) = −(α(X) + O(γ|X₁|·min{|X₁|,1}))X₁ (Taylor in x₁, where |X₁| ≤ 1). While |X₁| ≤ 1 this quantity expands backward at a rate ≥ −γs₁; the part of the time with X₁ ∈ [2^{-j-1},2^{-j}], 2^{-j} ≥ s₁^{1/2}, has |X₂| ≤ Cs₁^{1/2}, U₀ ≥ c|X₁| there, so it lasts ≤ C, and ∫γ|X₁|²ds ≤ γ. For |X₁| ≤ s₁^{1/2} the integral is ≤ ℓγs₁. Hence
 γ^{-1}E(s)|x₁| ≤ |X₁(s)| ≤ γE(s)|x₁| while |X₁| ≤ 1.   (10.2)
(More precisely the exponent of the error is ≤ C on |x| ≤ 2 by Proposition 2.1(d); so the constant is C if the part with |X₁| ≥ s₁^{1/2} lies in |x| ≤ 2, which is the case for |X₁| ≤ ½.)

**Constants in (10.2).** u₁ is odd in x₁, so −u₁/x₁ − α = O(x₁²) for |x| ≤ 2 (Proposition 2.1(d)), and O(γx₁²) otherwise. If |X₁| ≥ s₁^{1/2}, then |X₂| ≤ Cs₁^{1/2}, so |X| ≤ 2 while |X₁| ≤ 1. Hence ∫|(−u₁/x₁) − α|(X)ds ≤ C + γℓs₁ ≤ C, and (10.2) holds with C in place of γ.
**The width.** On the axis (∂_t+φ_*∂₂)h = −φ_*′h. As u₂(X) − φ_*(X₂) = O(X₁²|X₂|) and α(X) − φ_*′(X₂) = O(X₁²) (with the same constants) and |∂₂log h| ≤ γ (≤ C for |x₂| ≤ 2), d/ds log h(X₂(s),s) = −α(X) + O(X₁²). So, while |X₁| ≤ 1, h(X₂(s),s) = h(x₂,t)E(s)e^{O(1)}, and with (10.2)
 cE(s)ρ ≤ ρ_s ≤ CE(s)ρ while |X₁| ≤ 1.   (10.3)
If |X₁(s_e)| = 1 at an exit time s_e, then for s ≤ s_e ρ_s = 1 and E(s) ≥ cE(s_e) ≥ c/ρ; and E(s)/E(s_e) ≤ γ, because along the x₁-axis ∫U₀′ds = log of a quotient of values of U₀. So always cρ_s/ρ ≤ E(s) ≤ γρ_s/ρ.

**P = ∂₁X₁, Q = ∂₁X₂** (P(t) = 1, Q(t) = 0): P′ = −αP + (∂₂u₁)Q, Q′ = αQ + (∂₁u₂)P. Put P = E·p. Then
 Q(s) = −∫_s^t (E(σ)/E(s)) ∂₁u₂ E(σ)p dσ, p′ = E^{-1}(∂₂u₁)Q.
By (10.1) |Q| ≤ γℓ·3L·max_{σ≥s}E(σ)|p| ≤ ℓ^C max|p|/ρ. Moreover |p′(s)| ≤ γ|X₁(s)|∫_s^t(E(σ)/E(s))²|X₂(σ)||p|dσ, and |X₁(s)|E(σ)/E(s) ≤ γ|X₁(σ)|, E(σ)/E(s) ≤ 3; so |p′| ≤ γ∫|X₁(σ)X₂(σ)||p|dσ ≤ ℓ^C s₁ max|p|, because |X₁X₂| ≤ 9L²·Cs₁. Hence |p−1| ≤ ℓ^C s₁ ≤ ½ for large C₁. So P ≥ cρ_s/ρ, P ≤ γρ_s/ρ, |Q| ≤ ℓ^C/ρ.
**∂₂X:** R = ∂₂X₁, S = ∂₂X₂ (0,1 at s = t): S ≈ 1/E, more precisely |S| ≤ C, and |R(s)| ≤ ∫_s^t(E(s)/E(σ))γ|X₁(σ)||S(σ)|dσ ≤ ℓ^C|X₁(s)| ≤ ℓ^Cρ_s, with the same smallness for the feedback. ∎ (first order)

**Higher derivatives (PROVED).** Induction on |β| = i+j. Z = ∂^βX solves Z′ = Du_*(X)Z + F_β, Z(t) = 0, where F_β is a sum of terms ∇^k u_*(X)·∏∂^{β_l}X, k ≥ 2, |β_l| < |β|, Σβ_l = β. *First component:* a term with at least one factor ∂^{β_l}X₁ is ≤ ℓ^Cρ_sρ^{-i}; a term without such a factor contains ∂₂^k u₁(X) = O(γ|X₁|) and is ≤ ℓ^Cρ_sρ^{-i}, too (|X₁| ≤ 3Lρ_s). *Second component:* ≤ ℓ^Cρ^{-i}. The first order estimates, applied from the time σ to the time s, bound the propagator: entry 11 ≤ γρ_s/ρ_σ, entry 12 ≤ ℓ^Cρ_s, entry 21 ≤ ℓ^C/ρ_σ, entry 22 ≤ C. Duhamel's formula over a time ≤ T gives |∂^βX₁| ≤ ℓ^Cρ_sρ^{-i}, |∂^βX₂| ≤ ℓ^Cρ^{-i}. ∎

**Last statement (PROVED).** If |X₁| ≤ 1 on [0,t], then r = h(X₂(0),0) = h(x₂,t)E(0)e^{O(1)}, and (10.2) gives c|x₁|r/h ≤ |X₁(0)| ≤ C|x₁|r/h. If there is an exit time s_e, then 1 ≤ C|x₁|E(s_e) and E(s_e) ≤ Cr/h, since h(X₂(s_e),s_e) ≤ r; so |X₁(0)| ≤ 3L ≤ CL|x₁|r/h. ∎

| statement | status | level |
|---|---|---|
| Lemma 5.1 (flow near the axes) | PROVED | 2 |

## 11. Lemma 5.2 (l:transport) and Lemma 5.3 (l:ops): PROVED
**(Grho).** By Lemma 5.1 |Ξ| ≤ CL|x₁|r/h, so 𝒢 ≥ ah/(h+CL|x₁|) ≥ ah/(CLρ) if |x₁|+h ≤ 1. If ρ = 1, then 𝒢 ≥ ar/(4L) ≥ ah/(4L). Since h ≥ κ^{1−ε}: a/ρ ≤ CL𝒢/h ≤ ℓ^Cκ^{−1+ε}𝒢. ✓

**Lemma 5.2.** f(x,t) = ∫₀^t S(X(s;t,x),s)ds; the domains are backward invariant. By the chain rule ∂₁^i∂₂^j[S(X,s)] is a sum of terms (∂₁^p∂₂^qS)(X,s)·∏(p derivatives of X₁)·∏(q derivatives of X₂) of total order (i,j). By Lemma 5.1 such a term is ≤ 𝖬ρ_s^{−p}𝒢(X,s)·ℓ^Cρ_s^pρ^{−i} = ℓ^C𝖬ρ^{−i}𝒢(x,t), because 𝒢 is constant along trajectories. Integrate over t ≤ C₀ℓ. Oddness is preserved.
For B⁽⁰⁾ = η₀(Ξ), |Ξ| ≤ 3L < D/4: |η₀^{(p)}(ξ)| ≤ C a r (r+|ξ|)^{−p−1} for p ≥ 1. With |∂^{β_l}Ξ| ≤ ℓ^Cρ₀ρ^{−i_l}, ρ₀ ≤ r+|Ξ|, each term of ∂₁^i∂₂^jB⁽⁰⁾ is ≤ ℓ^C a r(r+|Ξ|)^{−1}ρ^{−i} = ℓ^C𝒢ρ^{−i}, and |B⁽⁰⁾| ≤ a. The equation holds because Ξ is constant along trajectories. ∎

**Lemma 5.3.** Fix x ∈ 𝒟^{(n+1)}_t, ρ′ = ℓ^{−C}ρ(x,t) ≤ ι; on B(x,ρ′) ρ and 𝒢 change by a factor ≤ 2, and everywhere in B(x,ι) |f| ≤ 𝖬a and |∂₂^jf| ≤ 𝖬𝒢 ≤ 𝖬a. Split a kernel K = K′ + K″ with a cut-off at |z| ~ ρ′, K′ supported in |z| ≤ ρ′. In K′*f all derivatives fall on f, in K″*f ∂₁ falls on K″ and ∂₂ on f.
- *v₁ = −q₁*∂₂f, i ≥ 1:* near part ≤ ρ′·𝖬aρ^{−i}, far part ≤ C𝖬a∫_{ρ′<|z|<ι}|z|^{−1−i}dz ≤ ℓ^C𝖬aρ^{1−i} (a logarithm ≤ Cℓ for i = 1). For i = 0: v₁ and ∂₂^jv₁ are odd in x₁, so |∂₂^jv₁| ≤ |x₁| sup|∂₁∂₂^jv₁| ≤ ℓ^C𝖬a|x₁| along the segment to the axis (which lies in the domain, since |ψ_*| is increasing in |x₁|); for j = 0 this is the first estimate, and |x₁| ≤ Lρ. (For the points where |x₁| > 1 use |v₁| ≤ Cι𝖬a.)
- *v₂ = ∂₁q₁*f:* near part ≤ ρ′·𝖬aρ^{−i−1}, far part ≤ C𝖬a∫_{ρ′<|z|<ι}|z|^{−2−i}dz ≤ ℓ^C𝖬aρ^{−i}.
- *Λ₁f:* near part, second differences: ≤ C∫_{|z|<ρ′}|z|^{−1}dz·𝖬ρ^{−i−2}a ≤ ℓ^C𝖬aρ^{−1−i}; far part ≤ C𝖬a∫_{|z|>ρ′}|z|^{−3−i}dz ≤ ℓ^C𝖬aρ^{−1−i}. (∂₂-derivatives are bounded by the ones listed.) By (Grho) κaρ^{−1−i} ≤ κ^εℓ^C𝒢ρ^{−i}.
Orders used: at most m+2. ∎

| statement | status | level |
|---|---|---|
| Lemma 5.2 (transport), Lemma 5.3 (operators) | PROVED | 2 |

## 12. The local equation and Proposition 5.4 (p:front): PROVED
**(loc), (Vg).** Within the distance ι of 𝒟_♯ Θ_b = Θ_* = 0, so q₁*Θ_b = 0 there and u = u_* + ∇^⊥Λ^{-1}(Θ_b−Θ_*) + ∇^⊥(Λ^{-1}−q₁*)(Θ−Θ_b) + v[Θ]. Splitting k = k₁+(k−k₁) gives κΛΘ = κΛ₁Θ + κ_ιΘ − g. The kernel of Λ^{-1}−q₁* is smooth at the scale ι = ℓ^{−C} and decays like e^{−c|x−y|/D}; Proposition 3.2 and Cauchy–Schwarz on windows of length D₃ give |∇^mV| ≤ ℓ^Cκ^{ε/10} ≤ κ^{ε/11}. |∇^mg| ≤ ℓ^Cκ is clear. V₁ is odd in x₁, so |∂₂^jV₁| ≤ κ^{ε/11}|x₁|.

**Two lower bounds for 𝒢.** 𝒢 ≥ ar/(4L) = κ^{2ε}/(4ℓ⁴). So κ ≤ ℓ^Cκ^{1−2ε}𝒢 and κa ≤ ℓ^Cκ^{1−ε}𝒢.

**Induction.** Let M₀ = ℓ^C, M_n = κ^{nc₂}, c₂ = ε/12, and suppose B⁽ʲ⁾ ∈ 𝔖_{k₀−2j}(M_j) on 𝒟⁽ʲ⁾ for 1 ≤ j < n, B⁽⁰⁾ ∈ 𝔖′_{k₀}(M₀). For i+j ≤ k₀−2n I estimate ∂₁^i∂₂^jS⁽ⁿ⁾ on 𝒟⁽ⁿ⁾, always in units of ρ^{−i}𝒢:
1. V₁∂₁B⁽ⁿ⁻¹⁾: if no ∂₁ falls on V₁, use |∂₂^qV₁| ≤ κ^{ε/11}|x₁| ≤ κ^{ε/11}3Lρ and ∂₁B ~ ρ^{−1}; if i′ ≥ 1 of them fall on V₁, a factor ρ^{i′−1} ≤ 1 is gained. V₂∂₂B⁽ⁿ⁻¹⁾ is direct. Together ≤ ℓ^Cκ^{ε/11}M_{n−1}.
2. κΛ₁B⁽ⁿ⁻¹⁾ ≤ κ^εℓ^CM_{n−1} (Lemma 5.3), κ_ιB⁽ⁿ⁻¹⁾ ≤ ℓ^Cκ^{1−ε}M_{n−1}.
3. v[B⁽ᵖ⁾]·∇B⁽ᵠ⁾, p+q = n−1: |∂₁^{i′}∂₂^{j′}v₁| ≤ ℓ^CM_p aρ^{1−i′} times M_qρ^{−(i−i′)−1}𝒢, and v₂ with ρ^{−i′} times ρ^{−(i−i′)}: ≤ ℓ^C a M_pM_q ≤ ℓ^Cκ^εM_{n−1}.
4. g (only n = 1): ≤ ℓ^Cκ^{1−2ε}.
So S⁽ⁿ⁾ ∈ 𝔖_{k₀−2n}(ℓ^Cκ^{ε/11}M_{n−1}), and Lemma 5.2 gives B⁽ⁿ⁾ ∈ 𝔖_{k₀−2n}(ℓ^Cκ^{ε/11}M_{n−1}) ⊂ 𝔖_{k₀−2n}(M_n), as ε/11 > ε/12. (Two derivatives and one domain are lost in each step, by Lemma 5.3.)

**(Beq).** Add the equations for 0 ≤ n ≤ N. The terms with V, Λ₁, κ_ι are complete except for B⁽ᴺ⁾, and the quadratic terms are complete except for p+q ≥ N. So S_B = (V·∇+κΛ₁+κ_ι)B⁽ᴺ⁾ + Σ_{p,q≤N, p+q≥N} v[B⁽ᵖ⁾]·∇B⁽ᵠ⁾, and as before |S_B| ≤ ℓ^Cκ^{ε/11}κ^{Nc₂}𝒢 ≤ κ^{Nc₂}𝒢.

**(Bprop).** |B| ≤ a + ℓ^Cκ^{c₂}a ≤ 2a; the upper bounds are the definition of the classes. *Lower bound:* η₀′(Ξ) = (2a/π)r/(r²+Ξ²) and ∂₁Ξ ≥ cρ₀/ρ with ρ₀ = min{1,|Ξ|+r} ≥ (r+|Ξ|)/(4L). So ∂₁B⁽⁰⁾ ≥ ℓ^{−C}𝒢/ρ, while |∂₁(B−B⁽⁰⁾)| ≤ 2κ^{c₂}𝒢/ρ. ∎

| statement | status | level |
|---|---|---|
| (loc), (Vg), Proposition 5.4 (approximate front) | PROVED | 2 |

## 13. Lemma 6.1 (l:pw): PROVED
Let e > 0 (e < 0 is the same) and β = 𝒢/ρ at x_s. By (Bprop) ℓ^{−C}β ≤ b ≤ ℓ^Cβ. ρ and |Ξ| are even and increasing in |x₁| (∂₁Ξ > 0), so β is an even, decreasing function of |x₁| on the horizontal line; also β ≤ a/ρ.
From (pw): w = I + δ_w, I = ∫₀^e b ds, and p = ∫₀^e s b ds + eδ_w, both terms ≥ 0 (δ_w ≠ 0 only for e = d).

**(i) ρI² ≤ ℓ^C a ∫₀^e s b ds.** *Bathtub principle:* if 0 ≤ β ≤ m on a set 𝒮 ⊂ [0,e], then ∫_𝒮 sβ ≥ (∫_𝒮β)²/(2m).
- On the set where ρ(x_s) ≥ ρ(x)/2 we have β ≤ 2a/ρ(x), so ρ(∫β)² ≤ 4a∫sβ there. If x₁ ≥ 0 or |x₁| ≤ h, this is all of [0,e].
- If x₁ < 0 and |x₁| > h, this set contains s ≤ |x₁|/2. For s ≥ |x₁|/2 let I₂ = ∫β ds over this part. I₂ ≤ a∫ds/ρ(x_s) ≤ Caℓ, and ∫sβ ≥ (|x₁|/2)I₂ ≥ (ρ/4)I₂. So ρI₂² ≤ Caℓ·ρI₂ ≤ Caℓ∫sβ.
**(ii) δ_w.** If δ_w ≠ 0, then e = d = ℓ^{−2C₁} and p ≥ dδ_w. So |δ_w| ≤ ℓ^C p, and since |δ_w| ≤ |w| ≤ Ca and ρ ≤ 1, ρδ_w² ≤ Ca|δ_w| ≤ ℓ^C a p.
(i) and (ii) give ρw² ≤ ℓ^C a p and a|δ_w| ≤ ℓ^C a p.
**(iii)** 𝒢 ≥ ar/(4L) and ρ ≤ 1, so b ≥ ℓ^{−C}κ^{2ε} and p ≥ ℓ^{−C}κ^{2ε}e²/2. ∎

**Properties of p stated in the hints (checked).** P(x,t;e) has ∂_eP = Θ(x) − B(x_e), and B(x_e) is increasing in e, so P is strictly concave in e and the maximum point is unique. It has the sign of w(x) = Θ(x)−B(x). p is a maximum of functions that are Lipschitz in (x,t), hence Lipschitz.

| statement | status | level |
|---|---|---|
| Lemma 6.1 (l:pw) | PROVED | 2 |

## 14. Lemma 6.2 (l:I): PROVED (even with C₃ = 1)
Let e > 0 be the maximum point at x ∈ 𝒟_{5/4}. Inserting (loc) and (Beq) into P_t + u(x)·∇P with e fixed gives I₁+…+I₄ as in the hints (checked: u(x) = U(x)+v[w](x)).

**I₃ (exact sign).** For small z the points x+z and x_s+z are admitted, and p(x+z) ≥ P(x+z;e). So
 p(x) − p(x+z) ≤ P(x;e) − P(x+z;e) = e(Θ(x)−Θ(x+z)) − ∫₀^e(B(x_s)−B(x_s+z))ds.
Integrate against κk₁(z)dz ≥ 0: κΛ₁p(x) ≤ −I₃, that is, **I₃ + κΛ₁p ≤ 0**.

**I₁, first component.** ∫₀^e(U₁(x_s)−U₁(x))b(x_s)ds with b > 0. For u_*: u_{*1}(x_s)−u_{*1}(x) = −∫₀^sα ≤ γs₁s, because α ≥ −γs₁ on 𝒟* (Section 10). (Here only the sign is used; |α| itself is bounded only by γ, and this would be too much for the time T.) The parts V₁ and v₁[B] have |∂₁·| ≤ κ^{ε/11}+ℓ^Ca. So this part is ≤ (γs₁+κ^{ε/12})∫₀^e s b ds ≤ ¼p.
**I₁, second component.** |∂₂B(x_s)| ≤ ℓ^C𝒢 ≤ ℓ^Cρ(x_s)b(x_s).
- u_{*2}: |∂₁u_{*2}| ≤ γ|x₂|, and |x₂|ρ(x_s) ≤ |x₂|min{1,|x₁+s|}+3Lh ≤ ℓ^C(s₁+r). For x₁ between x and x_s the point stays in 𝒟*, and |u_{*2}(x_s)−u_{*2}(x)| ≤ γ|x₂|s. Contribution ≤ ℓ^C(s₁+r)∫s b ds.
- V₂: ≤ ℓ^Cκ^{ε/11}∫s b ds.
- v₂[B]: |∂₁v₂[B]| ≤ ℓ^Ca/ρ, and ρ(x_s)∫₀^s ds′/ρ(x_{s′}) ≤ s + ∫₀^s|s−s′|/ρ(x_{s′})ds′ ≤ Cℓs. Contribution ≤ ℓ^Ca∫s b ds.
If C₁ is large, all together ≤ ¼p.

**I₂.** ∫₀^e b(x_s)ds = w−δ_w. So I₂ = −w v₁[w] + δ_wv₁[w] − v₂[w]∫₀^e∂₂B ds. The second term is ≤ Caℓ|δ_w| ≤ ℓ^Ca p (Lemma 6.1). As ρ(x_s) ≤ ρ(x)+s, |∫₀^e∂₂B ds| ≤ ℓ^C(ρ|w| + ∫₀^e s b ds) ≤ ℓ^C(ρ|w|+p), and |v₂[w]| ≤ Caℓ. So I₂ ≤ −w v₁[w] + ℓ^Cρ|w||v₂[w]| + ¼p.

**I₄.** For 0 ≤ s ≤ e: Θ(x)−B(x_s) = B(x_e)−B(x_s)+δ_w ≥ 0, so the first term is ≤ 0. |∫₀^e(g(x)−g(x_s))ds| ≤ ℓ^Cκe² ≤ ℓ^Cκ^{1−2ε}p by Lemma 6.1. |∫₀^eS_B ds| ≤ κ^{Nc₂}a d ≤ κ^{Nc₂}.

Sum: p_t+u·∇p+κΛ₁p ≤ p − w v₁[w] + ℓ^Cρ|w||v₂[w]| + κ^{Nc₂}, at every point of differentiability, that is, almost everywhere. ∎

| statement | status | level |
|---|---|---|
| Lemma 6.2 (l:I) | PROVED | 2 |

## 15. Lemma 6.3 (l:A2) and Proposition 6.4 (p:W): PROVED
**Lemma 6.3.** v₂[w] = ∂₁q₁*w is a Calderón–Zygmund operator with a kernel supported in |z| ≤ ι. Cover 𝒟_{9/8} by discs B_j of radius ι with bounded overlap; on B_j v₂[w] depends only on w in 2B_j, and there ω changes by a constant factor up to errors ≤ κ^{2K}. So it is enough to have ∫ρ v₂[f]² ≤ ℓ^C∫ρf² for f supported in 2B_j. On 3B_j ρ is comparable with min{1,|x₁|+h_j}, h_j constant (|∂₂log h| ≤ γ), κ^{1−ε} ≤ h_j. The A₂ constant of this weight is ≤ C log(1/h_j) ≤ Cℓ: the only critical case are intervals around 0, where the mean of |x₁|+h_j times the mean of its inverse is ≤ C log(1/h_j). By the A₂ theorem with a bound that is a power of the A₂ constant (S. M. Buckley, Trans. Amer. Math. Soc. 340 (1993), 253–272) the claim follows; |v₂[w]|,|w| ≤ ℓ give the error κ^K. ∎

**Proposition 6.4.** Multiply Lemma 6.2 by ω and integrate (p is Lipschitz and semiconvex, being a maximum of functions with bounded second derivatives; so ∫ωΛ₁p = ∫pΛ₁ω holds by truncation of the kernel).
1. *Transport:* −∫ωu·∇p = ∫p u·∇ω. u_*·∇|ψ_*| = 0; the factors with |x₁|/L, |x₂|/L give ≤ CKℓ·log D/L·ω ≤ ω. (u−u_*)·∇ω ≤ (κ^{ε/11}+Caℓ)ℓ^{C}ω ≤ ω. Where χ_c is not 1, ω ≤ κ^{2K}, the error is ≤ ℓ^Cκ^{2K}.
2. *Dissipation:* −κ∫pΛ₁ω ≤ κℓ^C(𝒲+κ^{2K}) ≤ 𝒲+κ^K.
3. *The term −∫ωw v₁[w].* v₁[w] = −∂₂q₁*w has an odd kernel, |∂₂q₁(z)| ≤ C|z|^{−2}. So the integral is ½∬(ω(x)−ω(y))w(x)w(y)∂₂q₁(x−y)dxdy, and it is ≤ ℓ^C∬_{|x−y|≤ι}(ω(x)ω(y))^{1/2}|w(x)w(y)||x−y|^{−1}dxdy + κ^K. By Lemma 6.1 |w| ≤ (ℓ^Ca p/ρ)^{1/2}. The operator with the kernel (ρ(x)ρ(y))^{−1/2}|x−y|^{−1}1_{|x−y|≤ι} is bounded on L² by Schur's test with the function ρ^{−1/2}:
 ∫_{|x−y|≤ι}ρ(y)^{−1}|x−y|^{−1}dy ≤ C∫(1+log(1/|x₁−y₁|))dy₁/(|y₁|+h) ≤ Cℓ².
 So the term is ≤ ℓ^C a𝒲 + κ^K.
4. *The last term:* ℓ^C∫ωρ|w||v₂[w]| ≤ ℓ^C∫ωρw² + ℓ^Cκ^K ≤ ℓ^Ca𝒲 + ℓ^Cκ^K, by Lemmas 6.3 and 6.1.
Together 𝒲′ ≤ 5𝒲 + ℓ^C(κ^{K}+κ^{Nc₂}).

*Start.* On 𝒟_{3/2} and nearby Θ_b = 0, so w(·,0) = η₀ mollified − η₀, |w(·,0)| ≤ κ^{9K}. By (pw) 0 ≤ p ≤ |e||w|, so 𝒲(0) ≤ κ^{8K}. Gronwall on [0,T], T ≤ C₀ℓ: 𝒲(T) ≤ κ^{−5C₀}ℓ^C(κ^{8K}+κ^K+κ^{Nc₂}). With K ≥ 5C₀+12 and then N ≥ (5C₀+12)/c₂ this is ≤ κ^{10}. ∎

| statement | status | level |
|---|---|---|
| Lemma 6.3, Proposition 6.4 | PROVED (A₂ theorem quoted) | 2 |

## 16. End of the proof of Statement 2 (Theorem t:main): PROVED
If (hyp) fails, then |∇Θ(t)|_∞ > κ^{−1} ≥ κ^{−1+3ε} for some t ≤ T₀ = C₀ℓ, and nothing is left to prove. So let (hyp) hold.
**Time and point.** h(0,t) = re^{−σt}, so T ≤ σ^{−1}ℓ ≤ C₀ℓ. If |x₂| ≥ ℓ², then |X₂(0)| ≥ ℓ² − Cℓ log D ≥ 1 and h ≥ cr/log D ≫ κ^{1−ε}. So h* := h(x₂*,T) = κ^{1−ε} for some |x₂*| ≤ ℓ². The points (x₁,x₂*), |x₁| ≤ h*, lie well inside 𝒟_{1/2}, where ω = 1.
**p is small there.** |∇p| ≤ |e||∇Θ| + ∫|∇B| ≤ 2κ^{−1}. If p(x,T) ≥ κ² at such a point, then p ≥ κ²/2 on a disc of radius cκ³, and 𝒲(T) ≥ cκ⁸ > κ^{10}, against Proposition 6.4. So p ≤ κ², and Lemma 6.1 gives |w| ≤ (ℓ^Caκ²/ρ)^{1/2} ≤ κ^{1/2}.
**The gradient.** For 0 ≤ x₁ ≤ h*: |Ξ| ≤ CLr, so 𝒢 ≥ a/(CL), ρ ≤ 2h*, and by (Bprop) b ≥ ℓ^{−C}a/h*. Since B(0,·) = 0, B(h*,x₂*) ≥ ℓ^{−C}a, hence Θ(h*,x₂*) ≥ ℓ^{−C}κ^ε − κ^{1/2} ≥ ½ℓ^{−C}κ^ε. As Θ(0,x₂*) = 0,
 |∇Θ(T)|_∞ ≥ ½ℓ^{−C}κ^ε/κ^{1−ε} = ½ℓ^{−C}κ^{−1+2ε} ≥ κ^{−1+3ε}.
**The data.** |Θ₀| ≤ (1−2a)+a ≤ 1, |∇Θ₀| ≤ C log D + 1 ≤ Cℓ, Θ₀ is smooth and odd in x₁. D₂ is a multiple of D, so Θ₀ and the solution (uniqueness) are functions on (ℝ/2D₂ℤ)². ∎
With Section 1 **Statement 1** follows. ∎

**Order of the constants.** ε; A, C₀; K; N; k₀; C₁; κ₀. The exponents C that C₁ has to beat (Sections 10 and 14) come from L = ℓ⁴, log D and Lemma 5.1 only: (Bprop) is determined by B⁽⁰⁾ = η₀(Ξ), and the corrections B−B⁽⁰⁾ are O(κ^{c₂}). So they do not depend on C₁, although ι = ℓ^{−3C₁} and d = ℓ^{−2C₁} do.

## 17. Summary
| statement | status | level | remark |
|---|---|---|---|
| Prop. 2.1, Lemmas 2.2, 2.3 | PROVED | 2 | monotone iteration, positivity of Dirichlet kernels |
| Lemma 3.1, Prop. 3.2 | PROVED | 2 | leaves as calibration; Fenchel gap controls Θ−F(ψ) |
| Lemma 4.1 | PROVED | 2 | statement holds with C = 7; symmetrization, one sign |
| Lemmas 5.1–5.3, Prop. 5.4 | PROVED | 2 | |
| Lemmas 6.1–6.3, Prop. 6.4 | PROVED | 2 | A₂ theorem quoted (Buckley 1993), not checked |
| Statement 2, Statement 1 | PROVED | 2 | Facts 1, 2 used as given |

No error was found in the statements of the hints. **Least detailed places of this report** (to be read first by a checker): kernel bounds for g on H and Q (Sections 4, 5); the commutator bounds in Section 7; (10.2), (10.3); the higher derivatives in Section 10; the coverings in Section 15. Sections 2, 3 and 8 are the level 1 notes and are not part of the proof, except 8.1 and 8.5.
Finished: 30 December 2026, 01:58 PT

## 18. Clarifications after a second reading
1. Proposition 2.1(d) is stated for |ψ_*| ≤ ¾. Section 9 uses it for |ψ_b| ≤ ⅞; the proof in Section 4 is the same for every level < 1.
2. Section 9, symmetrization: g₁ is the translation invariant part ϑ(·/ι₀)/(2π|x−y|). The layer {¾ ≤ ψ_b ≤ ⅞} has a distance ≥ c/log D from ∂H, because ψ_b = 0 on ∂H and |∇ψ_b| ≤ C log D. So the reflected part of g is smooth there and belongs to g₂.
3. Section 9, signs: Θ_b ≥ 0 where ψ_b ≥ 0 also near x₂ = ±D₂, by (per). (A±) refer only to the sign of ψ_b, so no other change is needed.
4. Section 10: α = −∂₁u₁ is even in x₁ and in x₂, and one of |x₁|, |x₂| is ≤ (Cs₁)^{1/2} on 𝒟*. This gives α ≥ −γs₁ there.
5. Section 15: p may have Λ₁p = −∞ at single points (it is semiconvex, not C²). The inequality of Lemma 6.2 is only used from above and after integration against ω ≥ 0.
6. All numerical constants were kept only as far as the logic needs them. No numerical experiment was made.
