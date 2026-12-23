Curated by Paata Ivanisvili

# Blind statement, second part — N165, target sqg-gradient-growth-3

Definitions, hypotheses and conclusion only. This statement is independent of the first part (`blind_statements_A.md`), but it says something about the method there. So it should be given to a reconstructor only after his attempt at the first part.

**Definitions.** Λ = (−Δ)^{1/2} on ℝ², Λf(z) = (1/2π)∫_{ℝ²}(f(z)−f(z+j))|j|^{-3}dj (principal value); on functions of y alone this is Λ = |∂_y|.

**Statement C.** Let κ ≥ 0, T > 0, λ ∈ C([0,T]). Let B(y,t) be smooth and bounded on ℝ×[0,T] with bounded derivatives, B_y > 0, and
 B_t − λ(t)yB_y + κΛB = 0 (Λ = |∂_y| on ℝ).
Let θ(z,t), z = (x,y), be smooth and bounded on ℝ²×[0,T] with bounded derivatives, and θ_t + u·∇θ + κΛθ = 0 with a smooth vector field u = (u₁,u₂) on ℝ²×[0,T]. Suppose inf B(·,t) < θ(z,t) < sup B(·,t) for all z, t. Let 𝒴(·,t) be the inverse function of B(·,t), and
 p(z,t) = ∫_{B(y,t)}^{θ(z,t)}(𝒴(q,t) − y)dq.
Then p ≥ 0, and at every time t at which p(·,t) is bounded we have at every point z
 ∂_tp + u·∇p + κΛp ≤ −λ(t)p − (θ−B)(u₂ + λ(t)y).
