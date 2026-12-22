Curated by Paata Ivanisvili

# Level 2: key statements without proofs

To be given to a blind reconstructor only if level 1 (`blind_statements_A.md`) is inconclusive. Record the level that was used.

## Definitions
g(S) = 2arctan S − π/2. F_f(u,S) = (u − g(S+f(u)), S+f(u)) for a function f. K₊(t) = tan(t/2+π/4) − 1, K₋(t) = −K₊(−t), k_± = (K_±)^{-1}. For ς = ± and a function φ: 𝔽_{ς,φ}(y,q) = (y + k_ς(q'), q'), q' = q + φ(y). φ₀(y) = δ² sin 4y, sinh(κ/2) = δ > 0, λ = e^{−κ}.

## Statement A (exact reduction)
Let R > 0 be π-periodic and C² with |R−1|, |R'|, |R''| ≤ 1/10. Then u ↦ (1+iR(u))e^{iu} bounds a centrally symmetric strictly convex body K_R that contains the closed unit disc in its interior. Let D[R](u) = R(θ) − R(u), where θ + g(R(θ)) = u. Then ℓ_{K_R}(u+π/2) − ℓ_{K_R}(u) = D[R](u) − D[R(·−π/2)](u), and the rotation of K_R by π/2 is K_{R(·−π/2)}. If f has period π/2 and the graph of R is invariant under F_f, then D[R] = f.

## Statement B (what has to be constructed)
For all small δ > 0 there are f ∈ C^∞(ℝ) of period π/2 and continuous U, L on [0,π/2], equal to 1 at both ends, L < 1 < U inside, whose graphs are mapped onto themselves by F_f, such that the π-periodic function R that equals U on [0,π/2] and L(·−π/2) on [π/2,π] is C^∞, and ‖R−1‖_{C^k} ≤ C_kδ for δ ≤ δ(k).

## Statement C (standard form)
With A₊(u,S) = (−u,S−1), φ(y) = f(−y), and A₋(u,S) = (u,1−S), φ(y) = −f(y), one has A_ς∘F_f = 𝔽_{ς,φ}∘A_ς. Orbits satisfy K_ς(y_{n+1}−y_n) − K_ς(y_n−y_{n−1}) = φ(y_n), and reversed orbits satisfy the same recurrence with −ς.

## Statement D (local curves and drift)
There are absolute constants such that for small δ and ς = ± there is an analytic 𝒴_ς(ζ) = ζ + O(ζ²) on a disc whose radius does not depend on δ, such that y_n = Y_ς(x+n), Y_ς(x) = 𝒴_ς(e^{−κx}), satisfies the recurrence of Statement C with φ = φ₀. If ψ is defined by Y_ς(x) = Y_{−ς}(ψ(x)), then ψ(x) = x + O(e^{−κx}), and a₁(x) = ψ(x+1) − ψ(x) − 1 has constant sign and is comparable to κe^{−κx} for large x.

## Statement E (almost closed separatrix)
For φ = φ₀ let w_in be the invariant curve {q = w_in(y)} of 𝔽_{ς,φ₀} that leaves the fixed point (π/2,0) towards smaller y with q < 0, and w⁰_ς the invariant curve that arrives at (0,0) from y > 0 with q < 0. For every N, w_in − w⁰_ς = O(δ^N) on a complex neighbourhood, independent of δ, of a fixed interval [ρ₁/4,ρ₁].

## Statement F (closing by corrections near the fixed point)
For small δ and ς = ± there is φ_ς = φ₀ + φ₁, with φ₁ ∈ C^∞, supported in 0 < y ≤ 2δ⁶ and vanishing to infinite order at y = 0, such that for 𝔽_{ς,φ_ς} (with φ = φ₀ for larger y)
1. the invariant curve that leaves (0,0) towards larger y with q > 0 is unchanged for y ≥ 3δ⁶ and differs from the unperturbed one near 0 by a function that is flat at 0;
2. the curve q = w_in(y) of Statement E continues, under iteration, to a C^∞ graph over (0,π/2) that converges to (0,0) and differs from w⁰_ς near 0 by a function that is flat at 0.
