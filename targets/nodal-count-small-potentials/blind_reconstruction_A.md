Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): nodal domains of eigenfunctions of −Δ+tV on S²

First version, 21 December 2026, Pacific time (skeleton; a complete write-up follows in later versions).
Read for this work: the common rules file and `blind_statements_A.md`, nothing else of the repository.

## Verdict table (preliminary)

| Claim | Verdict | Status of the proof |
|---|---|---|
| Theorem 1 | VALID (preliminary), even with a C¹-neighbourhood instead of a C²-neighbourhood | route complete, details being written |
| Corollary 2 | VALID (preliminary) | follows from Theorem 1 and N(φ) ≤ D(φ) − 1 |

## Route

1. K_V(ζ) = mean of V over the great circle ζ^⊥. A normalized eigenfunction ψ of −Δ+tV in the n-th cluster with eigenvalue n(n+1)+tE satisfies, with h = (n(n+1))^{-1/2}, (−h²Δ−1)ψ = O(h²) and (Op_h(K_V(x×ξ/|ξ|)) − E)ψ = O(h). Only the homological equation and the spectral gap of −Δ are used.
2. Over a point x whose great circle x^⊥ meets {K_V = E} transversally in exactly four points ±ζ₁, ±ζ₂, these two equations give ψ = Σ_{i=1,2} 2Re(A_i e^{iS_i/h}) + O(h) in L², with A_i bounded in H¹, hence compact in L².
3. The semiclassical measure is invariant under the geodesic flow and under the Hamiltonian flow of K_V (exact commutation of −Δ with polynomials in the angular momenta). Hence |A_i(x)|² = c/J_i(x), J_i = |derivative of K_V along x^⊥ at ζ_i|, with one constant c > 0 if {K_V = E} consists of two antipodal closed curves.
4. If J₁(x) ≠ J₂(x), then near x at scale 1/n the eigenfunction is C¹-close to a₁cos u + a₂cos v with a₁ ≠ a₂; the zero set of such a function consists of graphs, so a disc of radius r/n meets only O(r) nodal domains.
5. For V_ε one computes: J₁ = J₂ only on a null set of x, independent of E, if ε ≠ 0. For E close to the saddle value of K_V the set of x whose great circle misses {K_V = E} has small area.
6. A localized Faber–Krahn argument bounds the number of nodal domains by C·(area of the exceptional set)·n² + (C/r)n².
7. The proportion of eigenvalues with E in a fixed window is bounded below by the area of {K_V in the window} (Weinstein; short proof included later).
