Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): doubled resonances, planar projections, a sufficient condition

DRAFT 1, Mon 21 Dec 2026, about 22:25 PT. Level 1: read only `blind_statements_A2.md`, `blind_statements_A.md`, my own `blind_reconstruction_A.md` and the rules file.

## 0. Verdicts (preliminary)

| Statement | Verdict |
|---|---|
| Theorem A (i), (ii), (iii) | VALID |
| Theorem B | VALID |
| Proposition C | VALID |
| Corollary D | VALID |
| Corollary D′ | VALID |
| Theorem E | VALID |
| Theorem E′ | VALID |
| Proposition F | VALID |

## Route (sketch; full text follows in the next version)

1. *Sub-self-similar measures.* If ν ≥ Σ_{a∈𝒜} m_aT_aν (T_a(x) = r_ax+b_a, 𝒜 countable), the same holds for every antichain of words over 𝒜. If after merging equal maps a finite antichain has Σ_C m_C^q r_C^{−T} ≥ 1, then D_q^+(ν) ≤ T/(q−1): use the stopping words of the merged finite system.
2. *Strict drop.* If Σ_𝒜 m_a^q r_a^{−T_0} = 1 and two different words a ≠ b have T_a = T_b, then the antichain of all children of proper prefixes of a, b has total weight 1, and merging a and b makes it > 1, because (x+y)^q > x^q+y^q. So D_q^+(ν) < T_0/(q−1).
3. *Theorem B.* 𝒜 = primitive resonant pairs (first common prefix ratio). Their product cylinders are disjoint and Σ m^q r^{−(τ+τ′)} = ψ(q) = 1. At λ_* the two words given by (D) have equal maps.
4. *Theorem A.* The four pairs (u_a,v_b), two of them merged; (iii) by domination of affine copies and Baire.
5. *C, D, D′.* Adding relations; residual-life Markov chain with finitely many states (ψ = 1 in the commensurable case); mean-zero walk (ψ = 1 in D′); p ↦ P is a bijection of the open simplex.
6. *E, E′.* 𝒜 = words whose rotation number returns to 0 for the first time; f_u is then a homothety and Π_e∘f_u = T_u∘Π_e. e_0 is orthogonal to b_u − b_{u′} for two rearrangements u, u′ of a word with rotation 0. In E: words 12 and 21, generating function 1−(1−z²)^{1/2}.
7. *F.* The average over t is ≤ C r^{min(D,1)}(1+log(1/r)) by the potential-theoretic argument; then cut μ or μ′ into cylinders to reach all λ ≠ 0.
