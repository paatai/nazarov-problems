Curated by Paata Ivanisvili

# Sketch — sqg-gradient-growth-3 (problem N165), constructor

Started 02:14 PT, 22 December 2026 (interrupted 02:58–03:01 PT by the merge of the paper). Working notes, not a proof. Last change 04:02 PT.

## 0. The question in the form of the source
Kiselev–Nazarov–Volberg, after the Theorem: "At this moment we do not know how sharp the upper bound (1) is." (1) is ‖∇θ‖_∞ ≤ C‖∇θ₀‖_∞ exp exp{C‖θ₀‖_∞}. So the source asks for the sharpness of the double exponential.
Literally this is answered: it is not sharp (Miao–Xue 2012 on ℝ²; torus by comparison). What is open is the true order of G(M), now between c(M/log M)^{1/2} and Ce^{CM}.

## 1. Direction 1 (better upper bound): not attempted beyond heuristics
Best published power: exp(CM) (Miao–Xue; Dabkowski–Kiselev–Silvestre–Vicol). exp(CM^k) with k < 1 is not in the literature.
Heuristic against k < 1: a cascade of filaments of constant amplitude (numerics of Scott–Dritschel) loses only O(κ) of its amplitude per generation, κ = 1/M; this would give growth e^{cM}, as for the critical Burgers equation. Any proof of k < 1 must exclude this cascade.

## 2. Direction 2 (better lower bound). What limits the present example
Units: κ = 1/M, background of size 1, hyperbolic point O of rate λ, R = stretching factor at O.
- Winding stretches linearly in time: width 1/T at time T, and κT² ≲ 1.
- Odd–odd corner (θ = 0 on the stable manifold): θ ≈ const·x₁x₂ is almost steady; the ratio is at most κ^{-1/2}.
- Hyperbolic point with θ NOT constant on the stable manifold: exponential stretching. Main candidate.

## 3. Why 1/2 is a barrier for soft arguments
- Layer of amplitude b, initial width h. Its own velocity is up to b·log, tangential. At distance < b from O it exceeds λ|x|. Without information on the regularity of the layer along itself, stretching is guaranteed only from length b to length 1: R = 1/b, h ≥ b, final width h/R ≥ κ. This gives M^{1/2} again.
- As long as the layer (length hR) stays where the background is linear: R ≤ 1/h and h/R ≥ κ. This gives M^{1/2} again. So one has to follow the layer into the nonlinear part of the background.
- Bump-shaped (non-monotone) layer: gradient ratio g means shear rate g ≫ log M, and perturbations along the layer grow like e^{cg}. A proof needs errors below e^{-g}: only analytic data and analytic norms can do this (Cauchy–Kovalevskaya in Lagrangian variables of the background).
- Monotone front: stable. The linearized equation conserves ∫φ²/θ₀′, and the equation for the level curves, ∂_t h = (1/2π)∬(h_x−h_x′)/√((x−x′)²+(h−h′)²) dx′dq′, is antisymmetric in L²(dx dq). Errors that are powers of 1/M are harmless. Best candidate for a proof with Sobolev norms.

## 4. A background that is flat near the saddles
Checkerboard of small vortices ±Γ of radius r_v = (log M)^{-1/2} at (±π/2, ±π/2). Each centre is a 4-fold point, so the strain there vanishes to leading order; the second moment grows only at the rate O(r_v²), and the vortices stay confined for the time log M. θ = const near the grid lines, so a perturbation there is exactly transported (no viscosity). No stability theory for a steady state is needed. Cost: a power of log M in the gradient.

## 5. Front scenario
θ = vortices + b·sgn(sin y) smoothed at width h₀. At O = (0,0) the front along y = 0 is compressed exponentially; the plateaus ±b persist until front material returns to O, that is for R ≤ h₀^{-3+}. Viscosity: h₀/R ≥ κ·polylog. This would give the ratio R = M^{3/4-}.
Needed: (a) regularity of the front along itself near O (energy estimate for h); (b) no return before the time T; (c) viscosity.

## 5a. KEY LEMMA (04:20 PT): a Lyapunov functional for viscous fronts in a strain
Exact solution: in the linear strain u = (λx, −λy) an x-independent odd increasing profile B(y,t) with B_t − λyB_y + κΛB = 0 solves the full equation (its own velocity is tangential). Let Y(·,t) be the inverse function of B(·,t), θ = B∘Z (so Z = Y(θ) is the height of the level of θ in the front B), w = θ − B, and
 p(z,t) = ∫_{B(y,t)}^{θ(z,t)} (Y(q,t) − y) dq ≥ 0, 𝒫 = ∫p dz ( = ½∬(h−Y)² dq dx if the level curves of θ are graphs y = h(x,q,t)).
If θ solves the equation with velocity u = (λx,−λy) + ∇^⊥Λ^{-1}θ + ũ, then
 D_t p = −λp − w·(u₂+λy) − κ[(Z−y)Λθ − ∫_y^Z ΛB].
- Self-interaction: ∫w ∂_xΛ^{-1}w = 0 (antisymmetry). With a cut-off χ(x) the error is ≤ C‖χ′‖_∞ b∫p, because w² ≤ C b p/(|y|+δ) and Schur's test applies.
- Dissipation: ∫[(Z−y)Λ(B∘Z) − ∫_y^ZΛB] dz ≥ 0 for EVERY Z. Proof: symmetrize; with 𝔅′ = B, τ = y′−y, D = Z′−Z−τ the integrand is (B(Z′)−B(Z))D − ∫_0^D[B(Z′−D+s)−B(Z+s)]ds ≥ 0 because B increases.
So 𝒫 decays at the rate λ, whatever the front does along itself. No derivative in x is needed. This removes the instability problem for monotone fronts.

## 5b. Parameters
Front of amplitude b and width h₀, b = h₀ = M^{-β}; final width κ·polylog; ratio M^{1-β}. Constraints seen so far: errors at the top of the box from the front on y = π: β ≥ 3/7 with the simplest B; β > 1/3 with a refined B. For β = 1/2 − ε all constraints have power-type room. Needed: a background with θ = const near the segment from O′ = (0,π) to O, and ‖θ − background‖₂ ≤ M^{-c} up to the time T = (1−β)λ^{-1}log M.

## 5c. Architecture of a proof of G(M) ≥ cM^{1/2+c₀} (plan, 05:00 PT)
Class 𝒦: 2π-periodic, odd in y, invariant under z ↦ (π,π)−z.
1. *Background.* f_s odd nondecreasing, f_s = 0 on [−s,s], 0 ≤ f_s′ ≤ 1. Schauder gives an odd–odd solution of Λψ_s = √2μ f_s(ψ_s), μ = 1+O(s), ψ_s = sin x sin y + O(s^{1/2}) in C¹. θ_b = −√2μf_s(ψ_s) is steady and vanishes on N_s = {|ψ_s| < s}, a neighbourhood of the grid.
2. *L² stability for all times ≤ T.* 𝒜(θ) = ∫Φ(θ) − ½⟨θ,Λ^{-1}θ⟩, Φ the Legendre transform of ∫√2μf_s, satisfies 𝒜(θ_b+w) − 𝒜(θ_b) ≥ ½[‖w‖²/(√2μ) − ⟨w,Λ^{-1}w⟩]. In 𝒦 the only bad modes are sin x sin y (controlled by the energy ⟨θ,Λ^{-1}θ⟩) and sin y (controlled by the momentum ∫yθ). With dissipation 𝒜 grows at most by Cκt. Result: ‖θ−θ_b‖₂² ≤ C(‖w₀‖₁ + κT log M).
3. *Barrier.* The mass of the background scalar that enters N_{s/2} gains a power of 1/M at each of finitely many nested levels (antisymmetric kernel; the rate is ε_w, not O(1)); with a Lipschitz bound this gives |θ| ≤ 3b on N_{s/4}. So N_{s/4} contains only material of the plateau and of the fronts.
4. *Datum.* θ_b + b·sgn(sin y) in N_s, smoothed at width h₀ = b on the lines y ∈ πℤ. b = M^{-1/2+η}.
5. *Front near O.* Functional 𝒫 of 5a in the box |x| ≤ ρ, |y| ≤ Y = bM^ε, ρ between b^{1/2} and M^{-1/8}. Error at the top of the box: viscous tail κb/y; its deviation is controlled in L²_x by 𝒫 itself with the factor κ/b; the haze from upstream is x-independent up to negligible terms and is put into B.
6. *Conclusion.* 𝒫(T) ≪ bκ²ρ forces a gradient ≥ c b/κ·M^{-ε}, ratio M^{1/2+η-ε}.

## 5d. Two simplifications (about 05:00 PT)
(1) *Pointwise dissipation inequality.* For z′ = z+(a,τ), θ = B(Z), θ′ = B(Z′):
 (Z−y)(θ−θ′) − ∫_y^Z (B(s)−B(s+τ)) ds − [p(z)−p(z′)] = 𝔅(Z+τ) − 𝔅(Z′) − B(Z′)(Z+τ−Z′) ≥ 0 (𝔅′ = B increasing).
Integrate against the kernel of Λ: (Z−y)Λθ − ∫_y^ZΛB ≥ Λp. Hence
 **D_t p + κΛp ≤ −λp − w(u₂+λy).**
No symmetrization is needed, and cut-offs are harmless.
(2) *Better L² bound.* The plateau contributes the linear term 𝒢 = ∫_{N_s}(s|θ| − ψ_bθ) ≥ 0 to 𝒜(θ)−𝒜(θ_b). By the barrier the plateau fluid stays on its streamlines, so 𝒢(t) ≥ 𝒢(0) − C(bε_v + b²log + κ)T. Subtracting it gives ‖θ−θ_b‖₂ ≤ C b log(1/κ) instead of Cb^{1/2}. Then all upstream errors are far below the tolerance.
(3) Top of the box: backward stochastic representation with jumps below Y/8; the source is estimated in L²_x by 𝒫.

## 5e. Parameters for the target G(M) ≥ c_ε M^{4/7−ε} (all constraints meet at η = 1/14)
κ = 1/M, 0 < η < 1/14, ϵ ≪ 1/14 − η, ℒ = log(1/κ).
- b = h₀ = κ^{1/2−η}; stretching R_T = h₀/κ = κ^{−1/2−η}; contradiction hypothesis ‖∇θ‖_∞ ≤ K = b/(κℒ³) on [0,T].
- box |x| ≤ 4ρ, |y| ≤ 4Y with Y = bκ^{−ϵ}, ρ = κ^{1/8+η/4+2ϵ}; layer |y| ≤ Y₀ = bℒ².
- true plateau b₁ = b − κ^m, m = 5/4+η/2+4.5ϵ (the comparison front has plateau b, so |θ| < b in the box and p is finite).
- velocity errors: relative size κ^{1/4+η/2+4ϵ} = ρ²; upstream haze κ^{3/2−3η−ϵ}; far part of the plateau (y ≥ κ^{2η+ϵ}) relative size κ^{1/2−3η−ϵ}.
- target 𝒫(T) ≤ κ^{5ϵ} bκ²ρ.
Check of the constraints: ρ⁴ ≤ κ^{1/2+η}, b²/ρ² ≤ κ^{1/2+η}, κ^{2m−2} ≤ κ^{1/2+η}, 3/2−3η > m: each one is equivalent to η < 1/14 up to multiples of ϵ.

## 5f. Simplified architecture (07:25 PT): only a maximum principle at the top of the box
Trivial bounds at the top of the box give exactly the barrier 1/2 again (haze κbR_T·y against the response κbY₀/y² of the unknown front). What helps: the response of the tail to the front is controlled by 𝒫 itself, even in L^∞:
 |w|(y~Y) ≤ haze + κY^{−7/2}Y₀(b𝒫)^{1/2}, and the inflow is then ρκ^{2η+4ϵ}𝒫 ≪ 𝒫.
So no L² estimate and no stochastic representation: one maximum principle with cut-offs whose material derivative has the good sign.
Steps: (1) background, exact functional 𝒜 = ∫ s|θ| + θ²/(2√2μ) − ½θΛ^{-1}θ (Legendre transform explicit, no regularity of θ_b needed); (2) L² stability; (3) barrier with thresholds (|θ|−(2+i)b)₊ and nested cut-offs, no splitting into transported parts; (4) improved L² bound; (5) crude plateau lemma for |x|, y ≤ ℓ₁ = κ^{1/6+}, all backward trajectories stay near the axis; (6) refined lemma at y ~ Y; (7) functional 𝒫 with nested cut-offs in x.
Constraint from (5),(6): κb/ℓ₁ ≤ κ^{5/4+η/2+}, that is η < 1/22, exponent a < 6/11. (Going round the corners of the cell would give 4/7.)

## 6. Beyond M
Active layers (Silvestre, December 2026, unrefereed): a layer with a slowly growing wave creates a new hyperbolic point with the much larger rate b/width. J generations would give M^{J-}; nested layers present at time 0 give at most exp(c log² M). Needs control of the unstable modes at each generation.

## 7. Outcome (07:52 PT)
The plan of 5f works: complete proof in `constructor_A.md` for every η < 1/14, exponent a < 4/7. Two changes against 5f: the L¹ bound ∫|θ − b sgn(sin y)| ≤ Cb²ℒ² near the grid replaces the trivial bound at distances ≥ ℓ₁, so the constraint η < 1/22 disappears; the plateau of the comparison front is b + 2H_*, so that |θ| < b⁺ in the box and p is finite.
Not done: 2/3 (needs the plateau lemma round the corners of the cell and the linear part c₁(t)y of the haze put into B); beyond 2/3 (repeated compression, or a stable background whose stable manifold at O does not end on another front; in the classes considered here the oddness about y = 0 forces a front at O′).
