Curated by Paata Ivanisvili

# N165 — after the exponent 2/3: what blocks the next step

Constructor, 09:24–09:46 PT, 22 December 2026.

**STATUS: OBSTRUCTION. No new bound for G.** Both directions were examined: (1) an upper bound of smaller order than e^{CM}, (2) a lower bound far beyond M^{2/3}. For (1) there is one complete statement, Proposition 1 below. It shows that the known methods cannot give more than e^{CM}. It is **known in substance** (Silvestre–Vicol–Zlatoš 2012, Remark 3.7) and is recorded only as a remark. For (2) the note says exactly what is missing. Nothing here needs an audit unless Proposition 1 is to be used in the paper.

Notation as in `paper/sqg-gradient-growth/main.tex` (version 3, draft 2): κ = 1/M, Λ = (−Δ)^{1/2}, k(z) = 1/(2π|z|³), 𝐊 the kernel in (6.2).

## 1. Direction 1: a better upper bound

### 1.1 The statement
For a continuous function f on 𝕋² let ω_f(r) = sup{|f(z)−f(z′)| : |z−z′| ≤ r}.

**Proposition 1.** There is an absolute constant C such that for every κ > 0 there are T ∈ (0,C] and functions g, θ ∈ C^∞(𝕋²×[0,T]) of mean zero with
(a) θ_t + u·∇θ + κΛθ = 0, u = ∇^⊥Λ^{-1}g;
(b) |θ| ≤ 1, |g| ≤ 1, and |∇θ| + |∇g| ≤ C at t = 0;
(c) ω_{g(t)}(r) ≤ C ω_{θ(t)}(r) for all r > 0 and 0 ≤ t ≤ T;
(d) ‖∇θ(T)‖_∞ ≥ C^{-1} e^{1/(8κ)}.

**Meaning.** The proofs by moduli of continuity (Kiselev–Nazarov–Volberg, Miao–Xue, Dabkowski–Kiselev–Silvestre–Vicol) use about the drift only this: if θ has the modulus of continuity ω, then u = ∇^⊥Λ^{-1}θ has the modulus Ω that belongs to ω (KNV, Lemma in Section 2; Miao–Xue, Lemma 3.2; DKSV, Lemma 2.2). This holds up to a constant for u = ∇^⊥Λ^{-1}g under (c). Proofs that use only a bound of u in BMO are covered as well. So such a proof cannot give a bound for G of smaller order than e^{cM}. A better bound has to use that g and θ are the *same* function. (The nonlinear maximum principle of Constantin–Vicol does use this, at one point: it compares ∇u(x) with the dissipation of |∇θ|² at x. It has not given more than e^{CM^γ}, γ > 1, so far.)

**Credit.** The mechanism and the subsolution are those of L. Silvestre, V. Vicol, A. Zlatoš, *On the loss of continuity for super-critical drift-diffusion equations*, Arch. Ration. Mech. Anal. 207 (2013), no. 3, 845–877; arXiv:1205.4364. Their Remark 3.7 treats the critical case: for bounded divergence-free drifts the Hölder exponent is at most C/‖u‖_∞. The exponential growth of the gradient follows from the inequality in that remark. New here is only that the drift comes from a function g that is at every time as regular as θ (condition (c)); in their example the drift is irregular from the start.

### 1.2 Proof
*Step 1: the profile.* For ζ = (ξ,η) let ρ = (1+|ζ|²)^{1/2} and
 G(ζ) = −2ξη/(1+ρ)², U = ( (2/3)ξ(3+3ρ+2ξ²)/(1+ρ)³, −(2/3)η(3+3ρ+2η²)/(1+ρ)³ ).
Then |G| < 1, G is odd in ξ and in η, and U₂(ζ) = ∫_{η′>0}𝐊(ζ,ζ′)G(ζ′)dζ′; the same holds for U₁ with ξ and η exchanged (U₁(ξ,η) = −U₂(η,ξ)).
Indeed, put Z = 1+z₃ and ρ = (|ζ|²+Z²)^{1/2} for z₃ ≥ 0. The functions ξη(ρ+Z)^{-2} and ξη(Z+2ρ)(ρ+Z)^{-2} are harmonic, and ∂_{z₃} of the second one is −3 times the first one (direct computation). So H = −(2/3)ξη(Z+2ρ)(ρ+Z)^{-2} is harmonic in the half-space, −∂_{z₃}H = G at z₃ = 0, and there (−∂_ηH, ∂_ξH) = U. The function ∂_ξH and the harmonic extension of the integral above are bounded and have the same normal derivative ∂_ξG at z₃ = 0. Their difference, extended evenly in z₃, is a bounded harmonic function on ℝ³, so it is constant, and it is odd in η, so it is 0.

*Step 2: the drift.* Let χ be a smooth radial function, χ = 1 for |z| ≤ 1, χ = 0 for |z| ≥ 2, 0 ≤ χ ≤ 1. For 0 < ℓ ≤ 1 let g_ℓ be the 2π-periodic function with g_ℓ(z) = G(z/ℓ)χ(z) on [−π,π]², and u_ℓ = ∇^⊥Λ^{-1}g_ℓ. The function g_ℓ(z′) − G(z′/ℓ) is bounded by 2 and vanishes for |z′| ≤ 1. By Step 1, the scaling of 𝐊, the bound |𝐊(z,z′)| ≤ C|y||z′|^{-3} for |z| ≤ ½, |z′| ≥ 1, and the same with x and y exchanged,
 (1) |u_{ℓ,1}(z) − U₁(z/ℓ)| ≤ C₁|x|, |u_{ℓ,2}(z) − U₂(z/ℓ)| ≤ C₁|y| for |z| ≤ ½.
Let ℓ(t) = ℓ₀ − t/8 for 0 ≤ t < 8ℓ₀, where ℓ₀ is a small absolute constant, and g(·,t) = g_{ℓ(t)}, u = ∇^⊥Λ^{-1}g.

*Step 3: a function Φ.* Let T₀ ∈ C^∞(ℝ) be odd, T₀′(0) > 0, T₀ > 0 on (0,33), non-decreasing on [0,1], T₀ = 1 on [1,32], non-increasing on [32,33], T₀ = 0 on [33,∞). Let X₀ ∈ C^∞(ℝ) be even, X₀ > 0 on (−1,1), X₀(0) = 1, non-increasing on [0,∞), X₀ = 0 on [1,∞). Let Φ(ζ) = T₀(η)X₀(ξ).
There are C₂, c₂ > 0 with
 (2) ΛΦ ≤ C₂Φ − c₂η on Q = [−1,1]×[0,33].
Proof: q₁ = ΛΦ/η and q₂ = Φ/η extend to continuous functions on Q. The zero set of q₂ in Q is {|ξ| = 1} ∪ {η = 33}. There ΛΦ(ζ) = −∫_{η′>0}Φ(ζ′)[k(ζ−ζ′) − k(ζ−ζ̄′)]dζ′, so q₁ < 0 on this compact set, also at η = 0. Hence q₁ ≤ −c₂ near it, and q₂ ≥ c on the rest of Q, where q₁ is bounded.

*Step 4: a subsolution.* Let τ(t) = ∫₀ᵗdt′/ℓ(t′) = 8 log(ℓ₀/ℓ(t)) and
 S(z,t) = e^{−C₂κτ(t)} Σ_{n∈ℤ²} Φ((z−2πn)/ℓ(t)).
For small ℓ₀ the supports are disjoint and lie in {|z−2πn| ≤ ½}. S is odd in y. We claim ∂_tS + u·∇S + κΛS ≤ 0 for 0 < y < π.
On the support, z = ℓζ with ζ ∈ Q and
 ∂_tS + u·∇S = (e^{−C₂κτ}/ℓ)[ −C₂κΦ + (u(ℓζ,t) + ζ/8)·∇Φ ].
The transport terms are ≤ 0: (i) where T₀′ > 0, that is 0 < η < 1, |ξ| ≤ 1, we have ρ ≤ √3 and U₂ ≤ −2η/(1+√3)² ≤ −0.267η, so by (1) u₂ + η/8 ≤ (−0.267 + 1/8 + C₁ℓ₀)η ≤ 0. (ii) Where T₀′ < 0, that is η ≥ 32, |U₂| ≤ 2, so u₂ + η/8 ≥ (1/8 − C₁ℓ₀)η − 2 ≥ 0 if C₁ℓ₀ ≤ 1/16. (iii) ξ(u₁ + ξ/8) ≥ (1/8 − C₁ℓ₀)ξ² ≥ 0 and ξX₀′ ≤ 0.
For the dissipation, the translates with n ≠ 0 contribute to ΛS a function that is odd in y and at most C e^{−C₂κτ}ℓ²|y|. With (2), ΛS ≤ (e^{−C₂κτ}/ℓ)[C₂Φ − c₂η + Cℓ₀⁴η] ≤ (e^{−C₂κτ}/ℓ)C₂Φ for small ℓ₀. This proves the claim on the support.
Off the support, for 0 < y < π, S = 0 and ∇S = 0, and ΛS(z) = −∫_{0<y′<π}S(z′)k₁(z,z′)dz′ ≤ 0, where k₁ is the kernel for periodic functions that are odd in y. It is non-negative, because r ↦ (a²+r²)^{-3/2} is a superposition of Gaussians, and the periodization of a Gaussian is even and decreasing on [0,π].

*Step 5: conclusion.* Let θ be the solution of (a) with θ(0) = S(0). It is odd in y, and u₂ = 0 for y ∈ πℤ. By the comparison principle for odd functions, θ ≥ S for 0 < y < π. (At a negative minimum of θ−S over the strip, Λ(θ−S) ≤ 0, since k₁ ≥ 0.) So θ(0,ℓ(t),t) ≥ e^{−C₂κτ(t)}, while θ(0,0,t) = 0. Let T be defined by τ(T) = 1/κ. Then ℓ(T) = ℓ₀e^{−1/(8κ)}, T ≤ 8ℓ₀, and ‖∇θ(T)‖_∞ ≥ e^{−C₂}/ℓ(T). This is (d); (b) is clear.
(c): |∇g(t)| ≤ C/ℓ(t), so ω_{g(t)}(r) ≤ C min{r/ℓ(t),1}. On the other hand ω_{θ(t)}(ℓ(t)) ≥ e^{−C₂} for t ≤ T, and ω(r) ≥ (r/(2ℓ))ω(ℓ) for r ≤ ℓ by subadditivity. ∎
`code_A/check_model.py` checks the formulas of Step 1 and the inequalities (i), (ii).

### 1.3 Is e^{CM} the truth?
Heuristic: in the numerical cascades of filaments (R. K. Scott, D. G. Dritschel, Phys. Rev. Lett. 112 (2014), 144505) the amplitude of the filament is a transported value, so it stays constant from one generation to the next. If each generation loses only O(κ) of it by dissipation, growth e^{cM} results. So a bound e^{CM^k}, k < 1, should not be expected. There is no proof in either direction.

## 2. Direction 2: beyond M^{2/3}

**2.1 Between 2/3 and 1.** The present construction needs b³ ≪ κ twice (paper, Section 1.5). With a background strain of order 1 the width of a front cannot go below about κ, so M¹ is the limit of every construction of this kind. To come close to 1 one needs b = κ^{δ} with small δ. Then two things fail: the front fluid returns to O after a time of about 3λ^{-1}log(1/b) ≪ T (each cell of a cellular flow has only four saddles), and the L² distance to the steady state is b^{3/2} = κ^{3δ/2} at the start, so even slow growth of the unstable modes is too much. This would be an improvement of the exponent only, and it needs a new background flow. Not pursued.

**2.2 Beyond 1: a second, stronger strain is needed.** One needs a hyperbolic point with a strain Λ₁ ≫ 1 at a small scale. The ways I tried, and why each fails:
1. *From a monotone front.* It is stable: the integral of p (paper, Proposition 3.1) decreases. For the same reason a perturbation along the front never becomes comparable with its width at a wavelength comparable with its width. So no new hyperbolic point appears.
2. *At a saddle that is fixed by two reflections* (θ odd in x and in y about it). For κ = 0 the number θ_{xy} at the saddle is conserved, since the linearized flow there is diag(e^{−a}, e^{a}). The incoming fluid has the value 0 on the axis, so the outgoing front is as thick as the incoming one. Thin fronts can produce a strong strain b/w at such a point, but no further compression.
3. *At the same saddle with a small part b₃ that breaks the symmetry.* The strong strain is unstable under exactly this part: the shift of the picture grows like (b₃/b)e^{∫Λ₁}. Compression by the factor b/κ needs e^{∫Λ₁} ≥ b/κ, so b₃ ≤ κ, and the gain is cancelled.
4. *From a layer that is not monotone.* Its shear b/w grows only like e^{λt} with the old strain λ. Its unstable waves grow at a rate comparable with the shear. So when the new strain reaches Λ₁, errors have been multiplied by about exp(cΛ₁/λ). A gain Λ₁/λ = κ^{−c} needs errors below exp(−κ^{−c}). Sobolev norms and L² stability cannot give this. With errors that are powers of κ, one generation gains only a factor log(1/κ).
Item 2 is a short computation. Item 1 follows from Proposition 3.1 of the paper in the model of an exact linear strain. Items 3 and 4 are heuristic counts, not proofs.

**2.3 The only route I see.** Analytic data. Then the noise at the wavelength w is e^{−c/w}, and the growth is only e^{Cb/(λw)}; for b ≪ 1 the noise wins. J generations would give M^{J−o(1)}, so G would not be bounded by any power of M. The smallest missing statement is:

**Missing lemma.** *Near the line y = 0 of the steady state of the paper add a layer bφ(y/h₀), φ ∈ C_c^∞ not monotone, b ≪ 1. In the coordinates X = xe^{−λ₀t}, Y = ye^{λ₀t} the solution stays analytic in X in a strip of fixed width up to the time at which the layer has the width κ^{c}, with errors at most e^{−c/w} from the rest of the flow.*
Evidence for it: with R = e^{λ₀t} the layer satisfies ∂_tΦ + J(Λ_R^{-1}Φ,Φ) = 0, where Λ_R^{-1} has the symbol (R^{−2}ξ²+R²η²)^{−1/2}. The velocities are O(b/R) and O((b/R)|∂_X|), which is integrable in time. So a Cauchy–Kovalevskaya argument loses only O(b/λ₀) of the width of the strip.
What it does not give: (i) the roll-up of a prescribed small wave into a configuration with a hyperbolic point, (ii) the control of this configuration for C log(1/κ) turnover times. For κ = 0 this is, as far as I understand it, the main work of the unrefereed preprint of Silvestre (December 2026), about 56 pages. With viscosity one would have to redo it with bounds that are uniform in κ.

## 3. Recommendation
Do not start this now as a side task: it is a long separate project, and it would rest on methods from an unrefereed preprint. The present state, c_α M^α ≤ G(M) ≤ Ce^{CM} for α < 2/3, is a natural stopping point for the method of the paper.
Possible addition to Section 1.5 of the paper, after the audits: "An upper bound of smaller order than e^{cM} cannot follow from an argument that uses only that u = ∇^⊥Λ^{−1}g with a function g that is bounded by M and as regular as θ. For bounded divergence-free drifts this is contained in [SVZ, Remark 3.7]." With the first sentence the paper would need the proof of Proposition 1 (one page) and its check; the second sentence alone needs only the citation.
