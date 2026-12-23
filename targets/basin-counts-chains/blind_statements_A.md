Curated by Paata Ivanisvili

# Statements for a blind reconstruction: tails of the numbers N_z and M for the basins of the Gaussian entire function

This file contains statements only. Reconstruct complete proofs from the definitions and the allowed facts.

## Definitions
- ξ_0, ξ_1, … are independent standard complex Gaussian variables (density π^{−1}e^{−|u|²} on ℂ); f(z) = Σ_{k≥0}ξ_kz^k/√k!; 𝒵_f is the zero set of f; U(z) = log|f(z)|−½|z|².
- ∇U = U_x+iU_y. A *gradient curve* is a maximal solution of dZ/dτ = −∇U(Z) in ℂ∖𝒵_f, not constant. It *starts* at p if Z(τ) → p as τ decreases to the left end of its interval of existence, and *terminates* at p if Z(τ) → p as τ increases to the right end.
- For a zero a, the *basin* B(a) is the set consisting of a and of all points whose gradient curve terminates at a.
- Two basins are *neighbours* if they have a common gradient curve on their boundaries. N_z is the number of basins that are neighbours of the basin that contains z (almost surely z lies in a basin; the law of N_z does not depend on z).
- For a local maximum p of U, M(p) is the number of basins whose closure contains p. The local maxima of U form a stationary point process with intensity 1/(3π), and P⁰ denotes its Palm probability: P⁰{M ≥ m} = 3π·E #{p ∈ [0,1)² : p is a local maximum of U and M(p) ≥ m}.
- P* denotes outer probability.

## Claims
**Theorem 1.** There are absolute constants C, c > 0 such that P{N_z ≥ N} ≤ C e^{−cN} for all z ∈ ℂ and all integers N ≥ 1.

**Theorem 2.** There are absolute constants C, c > 0 such that e^{−C m log m} ≤ P⁰{M ≥ m} ≤ C e^{−cm} for all integers m ≥ 2.

**Theorem 3.** Call *gradient arc* the closure of a connected piece of a gradient curve that has limits at both ends (or a single point). Let 𝒦_N be the event that there is a compact connected set K ⊂ ℂ with the properties
(K1) K meets [0,1]²; (K2) K contains at least N zeros of f; (K3) there is a point o ∈ K such that for every z ∈ K there are a point q and gradient arcs β_1 from z to q and β_2 from q to o.
There are absolute constants C, c > 0 such that P*(𝒦_N) ≤ C e^{−cN} for all N ≥ 1.

**Proposition 4 (deterministic).** Suppose that all zeros of f are simple, that every basin has area π and that the basins cover ℂ up to a null set. If p is a local maximum of U and A(p) is the set of points whose gradient curve starts at p, then M(p) ≥ |A(p)|/π.

## Facts that may be used without proof
[NSV] = F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, Geom. Funct. Anal. 17 (2007), 887–935; numbers of arXiv:math/0510654v3.
1. [NSV], Lemmas 2.4–2.6: for w ∈ ℂ the function T_wf(ζ) = f(w+ζ)e^{−ζw̄−|w|²/2} has the law of f, and U(w+ζ) = log|T_wf(ζ)|−½|ζ|².
2. [NSV], Lemma 3.1: if T_wf(ζ) = Σξ_k(w)ζ^k/√k!, then |E ξ_j(w')ξ̄_k(w'')| ≤ 5^{(j+k)/2}e^{−|w'−w''|²/4} for w' ≠ w''.
3. [NSV], Theorem 1.2, Theorem 1.4 and Lemma 7.2: almost surely every basin is bounded by finitely many gradient curves and has area π, the basins cover ℂ up to a null set, all critical points of U are nondegenerate and do not accumulate; the probability that a gradient curve joins the boundaries of the squares with centre 0 and half-sides R and 2R is at most Ce^{−cR(log R)^{3/2}}.
4. (Companion paper on neighbouring basins, `paper/gef-basins/main.tex`; verified in the project.) Almost surely all zeros are simple, every gradient curve is bounded and has limits at both ends, there is no gradient curve that joins two saddles, and only finitely many gradient curves that terminate at saddles start at a given local maximum. The basins B(a) and B(b), a ≠ b, are neighbours if and only if there is a saddle s such that one of the two gradient curves that start at s terminates at a and the other one at b. A basin B(a) has the local maximum p in its closure if and only if some gradient curve starts at p and terminates at a.
5. The eigenvalues of the Hessian of U at a point with f ≠ 0 are −1±|(f'/f)'|.
6. The second moment of the number of local maxima of U in [0,1)² is finite (L. Gass, M. Stecconi, Probab. Theory Related Fields 190 (2024), 1167–1197, Theorem 1.1, applied to the Gaussian field f'−z̄f).
7. Any standard theorem of analysis, geometry or probability, with a precise citation.

## Not claimed
- The exact order of −log P⁰{M ≥ m} (between m and m log m), and explicit constants.
- Any improvement of the known lower bound P{N_z ≥ N} ≥ exp(−½N² log N−4N²); the order of −log P{N_z ≥ N}.
- Statements about the means of N_z and M.
