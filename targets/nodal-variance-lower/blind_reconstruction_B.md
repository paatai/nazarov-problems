Curated by Paata Ivanisvili

# Blind reconstruction B — lower bounds for the variance of the number of nodal components (random spherical harmonics, random plane wave)

Level 1 (statements only). FIRST SAVED VERSION, 21–22 December 2026 (Pacific time). To be refined.

## Reading record

| time (PT) | file |
|---|---|
| 23:40, 21 Dec | rules file for blind reconstructions (outside the repository) |
| 23:40, 21 Dec | `targets/nodal-variance-lower/blind_statements_B.md` |
| 23:42, 21 Dec | `targets/nodal-variance-lower/blind_statements_C.md` (allowed by the second task) |

No other file of the target folder and no other file on nodal counts was opened. No literature search before the proofs were written.

## Verdicts (preliminary)

| Claim | Verdict | Status |
|---|---|---|
| Theorem B (sphere, c n/log n) | VALID (proof found) | being written |
| Theorem B′ (plane, c R/log R) | VALID (same proof) | being written |

## Skeleton

1. Write f = h + αg with h = (1−α²)^{1/2} f₁, f₁ and g independent copies of f, α = ε/(n log n). Then Var N(f) ≥ E Var(N(f) | f₁).
2. Let W be the set of the critical points p of h with |h(p)| ≤ w = Aα(log n)^{1/2}. Since Δh = −n(n+1)h they are saddles. With high probability N(h+αg) depends only on the signs of h+αg at the points of W: every such saddle is resolved in one of two ways, the nodal set does not change its topology elsewhere.
3. A positive proportion J of the saddles with |h(p)| ≤ α carries a small nodal loop that starts and ends at p. The resolution at such a point changes N by exactly 1, whatever happens at the other saddles. So N = Ψ(g(p), p ∈ W∖J) + Σ_{p∈J} 1{±(g(p) − θ_p) > 0}, |θ_p| ≤ 1.
4. Gaussian algebra: let G = (P_n(p·q)) be the covariance matrix. If the sum of G_{pq}² over all pairs p ≠ q in W is at most a small multiple of |J|, then the conditional variance of the sum over J, given all g(p) with p ∈ W∖J, is at least c|J|. Here one uses the second and third Hermite coefficients of the indicator functions, not the first one. No bound for the operator norm of G is needed.
5. Kac–Rice: E|J| ≥ cαn², and the expected sum of G_{pq}² is at most C(wn²)²/n = CA²ε·αn². So for small ε the condition in 4 holds with positive probability, and Var N ≥ c·αn² = c' n/log n.
