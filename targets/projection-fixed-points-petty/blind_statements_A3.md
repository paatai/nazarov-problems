Curated by Paata Ivanisvili

# Blind reconstruction 3, target `projection-fixed-points-petty` (N108, d ≥ 3): statements only

For a convex body K ⊂ R^m let ΠK be the origin-symmetric body with h_{ΠK}(u) = vol_{m−1}(K|u^⊥), Π²K = Π(ΠK). A *solution* in R^m is a convex body Q with Π²Q = cQ for some c > 0 (m = 1: every segment [−s,s]). Q has a *segment summand* if Q is a segment or a linear image of M⊕[−1,1], M ⊂ R^{m−1}. d(K,L) is the Banach–Mazur distance, ⊕ the orthogonal direct sum.

**E1.** Let Q_a ⊂ R^{m_a}, a = 1,…,s, be solutions, at most one of which has a segment summand, and L = Q₁⊕…⊕Q_s ⊂ R^d. Then there is ε > 0 such that every solution K ⊂ R^d with d(K,L) < 1+ε is a linear image of Q'₁⊕…⊕Q'_s with solutions Q'_a ⊂ R^{m_a}.
**E2.** Let ν be a finite even measure on S^{m−1}, m ≥ 2, not supported in a hyperplane, and not the sum of a measure on {±u} and a measure on a hyperplane that does not contain u, for any u. Let ω be a probability measure on R^m with ∫|ℓ|dω < ∞ and mean 0; ℓ₁,…,ℓ_m ~ ω and (u₁,…,u_m), with the law proportional to |det(u₁,…,u_m)|dν^m, independent; ℓ' the vector with ℓ'·u_i = ℓ_i·u_i, i = 1,…,m. Then ∫E|ℓ'·u|dν(u) > ∫E|ℓ₁·u|dν(u), unless ω = δ₀.
**E3.** With ν as in E2 let H(p) = ∫|det(p,x₂,…,x_m)|dν^{m−1}, Z = ∫Hdν. There is κ₁ > 0 such that for all p ≠ 0, y > 0: ∫Σ_{i=1}^mmin(y|det(u₁,…,u_m)|, |det(u₁,…,p,…,u_m)|H(u_i))dν^m ≥ (1+κ₁)Zmin(y,H(p)) (p stands at the i-th place).
**E4.** Let L = C₁⊕…⊕C_k⊕E₁⊕…⊕E_t⊕[−1,1]^r, where the C_i = −C_i ⊂ R² are not parallelograms, the E_i are three-dimensional ellipsoids and r ≤ 3. Then every solution close to L is a linear image of a direct sum of planar bodies, three-dimensional ellipsoids and segments.

You may use: every solution is an origin-symmetric zonoid; Π(K⊕M) = |M|ΠK⊕|K|ΠM; for E4: a solution in R³ close to an ellipsoid is an ellipsoid, and a solution in R³ close to a parallelepiped is a linear image of C×[−1,1], C = −C ⊂ R².
Say for each claim: PROVED (with a complete proof), FALSE (with a counterexample) or OPEN. Do not open `constructor_A*.md`, `NOTE.md`, `SKETCH*.md`, `MAIN_READY*.txt`, `code_A/` or the other `blind_*` and `audit_*` files of this folder. Report: `blind_reconstruction_A3.md`.
