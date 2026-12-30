Curated by Paata Ivanisvili

# Blind statements A3: target `neighbour-tail-order-2` (problem N066), third text. Setting and claims only, no proofs

**Setting.** f(z) = Σ ξ_k z^k/√k!, ξ_k independent standard complex Gaussian variables (density π^{-1}e^{-|u|²}) (Gaussian entire function, GEF). U = log|f| − |z|²/2, X = −∇U = z − conj(f'/f), D(w,r) = disc. Trajectories: dz/dr = X(z) off the zeros of f; div X = 2 there.
A saddle s of U has two descending separatrices (trajectories that start at s for r → −∞). *Clock at ϱ:* a descending separatrix γ of s is parametrized by the time of the flow so that r = 0 is the first time with |γ − s| = ϱ; τ(γ) is the time at which γ reaches a zero of f.

**Facts that may be used.** (1) Almost surely all zeros are simple, all critical points of U are nondegenerate (saddles or local maxima) and do not accumulate, all trajectories are bounded, there are no saddle connections.
(2) For fixed w the function f_w(ζ) = f(w+ζ)exp(−ζ conj(w) − |w|²/2) is again a GEF. (3) P{the trajectory from w lives longer than t} = e^{−2t}. (4) For independent GEFs f, g the pair (cos θ·f + sin θ·g, −sin θ·f + cos θ·g) has the law of (f,g). (5) The Gaussian correlation inequality, the inequality of Šidák, the Rice formula.
(6) The results of `constructor_A.md` and `constructor_A2.md` of the same folder; in particular Theorem 4 of the second text: for M ≥ C and M^{C_4} ≤ T ≤ e^{M} the outer probability of the event in Claim 1 below is ≤ C exp(−T/M^{C_4}).

**Claim 1 (Theorem 6).** There are absolute constants C_1, C_6 ≥ 1 and C such that for M ≥ C and M^{C_6} ≤ T ≤ e^{M}: the outer probability that some saddle s ∈ D(0,1) has a descending separatrix γ, clock at K^{−5} with K = C_1M², such that U(γ(T)) ≥ −M and diam γ([T,τ(γ))) ≥ 1/2, is at most C e^{−T/2}.

**Claim 2 (Corollary 9).** There are absolute constants c_6 > 0 and C such that for T ≥ 1 the outer probability that some saddle s ∈ D(0,1) has a descending separatrix γ, clock at e^{−T/4}, with U(γ(T)) ≥ −T^{c_6} and diam γ([T,τ(γ))) ≥ 1/2, is at most C e^{−T/3}.

*Not claimed:* an exponential bound for separatrices that are at the time T below the level −T^{c_6} (hence not (L1), not (SB)); a better exponent for the farthest neighbour D_z; any new bound for the number N_z of neighbours; optimal rates.
