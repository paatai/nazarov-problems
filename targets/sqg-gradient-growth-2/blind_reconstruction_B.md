Curated by Paata Ivanisvili

# Blind reconstruction B (level 1): lower bound for the growth of the gradient, critical SQG

Read: `blind_statements_B.md` and the common rules. No other file of the project was opened. No literature search was made before the proof was written down.

| Claim | Verdict | Where |
|---|---|---|
| G_𝕋(M) ≥ c (M/log M)^{1/2} | **VALID**, complete proof | Sections 1–6 |
| G_ℝ(M) ≥ c (M/log M)^{1/2} | **VALID**, complete proof (from the torus example) | Section 7 |

The datum is M times one fixed function: θ₀ = M f(x₁) sin x₂.

## 0. Idea

Rescale: θ(x,t) = MΘ(x,Mt), κ = 1/M, Θ_t + U·∇Θ + κΛΘ = 0, U = ∇^⊥Λ^{-1}Θ, Θ(0) = g, |g| ≤ 1. The ratio of the gradients is the same for θ and Θ.

* In the class of functions that are odd in x₁ and odd in x₂ the function e = sin x₁ sin x₂ is the only lowest mode of Λ, so it is stable in L² for all times, also with dissipation (a Lyapunov functional).
  The square Q = (0,π)² is invariant and e is a vortex in Q; its closed streamlines {e = q} turn with an angular velocity Ω(q) that depends strictly monotonically on q, and the value of e determines the streamline. So a *typical* fluid particle keeps its streamline and its angular velocity.
* The datum g equals e except in a thin strip around the segment {x₁ = π/2}, which goes through the centre of the vortex and joins two boundary points; on the segment g = 0. A curve Γ beside the segment, on which g ≥ q₁ > 0, is wound up ≥ cT times until the time T.
  The image of the segment is trapped between the windings of Γ. So at time T there are two points at distance ≤ C/T where Θ ≥ q₁ − ε₁ and |Θ| ≤ ε₁, and ‖∇Θ(T)‖_∞ ≥ cT.
* ε₁ is the change of Θ along trajectories by dissipation, ε₁ ≤ κT sup‖ΛΘ‖_∞ ≤ CκTK log M if ‖∇Θ‖_∞ ≤ K on [0,T]. With K = c₂T this is small for T = (M/log M)^{1/2}. This is the only place where the logarithm is lost.

(Details follow in the next version of this file; all steps have been checked on paper.)
