Curated by Paata Ivanisvili

# Blind reconstruction 2, target `projection-fixed-points-petty` (N108, d = 3): statements only

Notation as in `blind_statements_A.md`: ΠK is the projection body (h_{ΠK}(u) = |K|u^⊥|), Π²K = Π(ΠK), a *solution* is a convex body K ⊂ R³ with Π²K = cK for some c > 0, a *prism* is a linear image of C×[−1,1], C = −C ⊂ R² a convex body, d(K,L) is the Banach–Mazur distance. [a b c] is the determinant.

**D1.** For every prism L there is ε > 0 such that every solution K with d(K,L) < 1+ε is a prism. (Separate verdicts for: (a) bases that are not parallelograms; (b) parallelepipeds.)
**D2.** There are absolute constants ε₀, δ₀ > 0 such that every solution K that is not a prism has d(K,L) ≥ 1+ε₀ for all prisms L, and c ≤ (8−δ₀)|K|.
**D3.** Let K be a zonoid with even generating measure N on S², h_K(x) = ∫|x·v|dN(v). For v₁,…,v₆ let q₁ = [v₂v₃v₄][v₁v₅v₆], q₂ = −[v₁v₃v₄][v₂v₅v₆], q₃ = [v₁v₂v₄][v₃v₅v₆], q₄ = −[v₁v₂v₃][v₄v₅v₆], and let m = min|q_i| if two of the q_i are positive and two are negative, m = 0 otherwise. Then 8|K|²−|ΠK| = (64/9)∫⁶m dN⁶.
**D4.** Let K be a solution that is not a prism, W(N) = ∫⁶m dN⁶ as in D3, θ = 8|K|−c. Let N_t be a variation of N, ∫ΦdN_t = ∫Φ(v+tξ(v))(1+tρ(v))dN(v) for even Φ of degree 1, with a bounded odd Borel field ξ and a bounded even Borel function ρ on S², and K_t the zonoid of N_t. Then |K_t| and W(N_t) are differentiable at t = 0, and dW/dt = (9/32)θ·d|K_t|/dt.

You may use: every solution is an origin-symmetric zonoid; c ≤ 8|K| with equality only for prisms; if a solution is not a prism, S_K and S_{ΠK} vanish on all great circles.
Say for each claim: PROVED (with a complete proof), FALSE (with a counterexample) or OPEN. Do not open `constructor_A.md`, `constructor_A2.md`, `constructor_A3.md`, `NOTE.md`, `SKETCH*.md`, `MAIN_READY*.txt` or `code_A/` of this folder. Report: `blind_reconstruction_A2.md`.
