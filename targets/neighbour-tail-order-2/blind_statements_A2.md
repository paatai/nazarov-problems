Curated by Paata Ivanisvili

# Blind statements A2: target `neighbour-tail-order-2` (problem N066), second text. Setting and claims only, no proofs

**Setting.** f(z) = Σ ξ_k z^k/√k!, ξ_k independent standard complex Gaussian variables (density π^{-1}e^{-|u|²}) (Gaussian entire function, GEF). U = log|f| − |z|²/2, X = −∇U = z − conj(f'/f), D(w,r) = disc, P* = outer probability. Trajectories: dz/dr = X(z) off the zeros of f; div X = 2 there.
The basin B(a) of a zero a consists of a and of all points whose trajectory ends at a. A saddle s of U has two descending separatrices (trajectories that start at s for r → −∞). *Clock at ϱ:* a descending separatrix γ of s is parametrized by the time of the flow so that r = 0 is the first time with |γ − s| = ϱ; τ(γ) is the time at which γ reaches a zero.
For a given point z let a_z be the zero whose basin contains z. Two basins are neighbours if they have a common gradient curve on the boundary. D_z = max |b − a_z| over the zeros b whose basins are neighbours of B(a_z).

**Facts that may be used.** (1) Almost surely all zeros are simple, all critical points of U are nondegenerate (saddles or local maxima) and do not accumulate, all trajectories are bounded, there are no saddle connections. Two basins B(a), B(b) are neighbours if and only if some saddle has one descending separatrix that ends at a and one that ends at b.
(2) For fixed w the function f_w(ζ) = f(w+ζ)exp(−ζ conj(w) − |w|²/2) is again a GEF. (3) P{the trajectory from w lives longer than t} = e^{−2t}. (4) [NSV] = Nazarov, Sodin, Volberg, GAFA 17 (2007), 887–935, arXiv:math/0510654v3: Theorem 1.4 (no gradient curve joins ∂Q(0,R) with ∂Q(0,2R), outside probability C exp(−cR(log R)^{3/2})),
Lemma 4.1 (large values of U), Theorem 4.3 (long curves on which U < −M: probability ≤ exp(−cRM^{3/2}) for curves of diameter ≥ βR, log²R ≤ M ≤ R²). (5) For independent GEFs f, g the pair (cos θ·f + sin θ·g, −sin θ·f + cos θ·g) has the law of (f,g). (6) The Gaussian correlation inequality, the inequalities of Šidák and Anderson, the Cameron–Martin formula.
(7) The project's paper `paper/allocation-tails/main.tex`: Lemma 2.1 and Section 5 (model of a fork, trees of crests), whose Theorem 5.1 gives P{D_z ≥ R} ≥ exp(−CR^{14/5}).

**Claim 1 (Theorem 4, regular separatrices).** There are absolute constants C_1, C_4 ≥ 1 and C such that for M ≥ C and M^{C_4} ≤ T ≤ e^{M}: the outer probability that some saddle s ∈ D(0,1) has a descending separatrix γ, clock at K^{−5} with K = C_1M², such that U(γ(T)) ≥ −M and diam γ([T,τ(γ))) ≥ 1/2, is at most C exp(−T/M^{C_4}).

**Claim 2 (Corollary 7).** There are absolute constants c > 0 and C such that P{D_z ≥ R} ≤ C exp(−R^{1+c}) for all z ∈ ℂ and R ≥ 1. (Known before: C exp(−cR(log R)^{3/2}).)

**Claim 3 (Theorem 5).** There is an absolute constant C such that P{D_z ≥ R} ≥ exp(−CR^{8/5}) for all z ∈ ℂ and R ≥ 1.

**Claim 4 (Corollary 8).** If the small-ball hypothesis (SB) of `blind_statements_A.md` (Claim 5 there) holds, then P{D_z ≥ R} = exp(−Θ(R^{8/5})) for R ≥ 1.

*Not claimed:* (SB); the exponent 8/5 in the upper bound without (SB); any value of c in Claim 2; any new bound for the number N_z of neighbours.
