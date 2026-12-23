Curated by Paata Ivanisvili

# Sketch: variance of the number of nodal components for general ensembles (N094)

22 December 2026, 03:19 PT. Constructor A. Not a proof.

**Question (Nazarov–Sodin 2016, §1.5.2).** Asymptotic formula, or a decent estimate, for the variance of the total number N(f_L) of nodal components of a tame ensemble on a closed manifold X of dimension m.

**Main problem of the whole question.** N is not a local functional. (i) For short-range ensembles one has to show that its derivative (the jump at a singular zero) is local. (ii) For long-range ensembles one has to use the size of the correlations without a non-degeneracy at large distances.

## Ideas

1. **Upper bound by the L² size of the correlations.** Finite-dimensional pivotal identity (verified, `bandlimited-variance-upper`), but with the discriminant cut into pieces E_a (singular zero in a small cube Q_a). The form B_t(a,b) is positive semidefinite. So for the strongly correlated pairs of cubes one can use Cauchy–Schwarz and the near-diagonal bound; for the other pairs the two-point density is bounded. Result: Var N ≤ C[L^m + L^{2m}∬(|K_L| + |J_L|²)], J_L = covariance of the 1-jets, with uniform smoothness, one-point non-degeneracy and one condition on the Hessian. No condition at large distances, no local limits. Corollaries: power decay, spectral windows with D functions (L^{2m}D^{-1/2}), monochromatic windows on every closed manifold. *Survives.*

2. **Central limit theorem by smoothing in the coefficient space.** Replace N by S = E[N(sX + (1−s²)^{1/2}X′) | X]. By idea 1 the L² error is small uniformly in L as s → 1. S has a gradient ∫Θ(p)Y(p)dV(p) with a bounded density Θ(p), which involves only the field conditioned at ONE point p. If the jump at p is local with probability close to 1, Θ(p) is close to a local functional, and the second-order Poincaré inequality (Nourdin–Peccati–Reinert) gives the CLT. No blocks, no boundary terms, no two-point conditioning. The locality needs: a saddle of the conditioned local limit does not join two different unbounded components. This follows from Severo's uniqueness theorem if the spectral density at 0 is positive. *Survives; gives the open CLTs for Kostlan's ensemble and for real algebraic manifolds.*

3. **Locality without the condition at frequency 0.** Aizenman–Kesten–Newman argument (exploration of the boundary clusters, martingale) for moving averages q∗W with fast decaying q. It would give the limit theorems for all smooth spectral multipliers on closed manifolds, also for bands [αT,T] with smooth cut-offs. *To be tried.*

4. **The opposite direction: no decent estimate in the full generality.** (a) One plane wave with a small random amplitude s_L^{1/2}, s_L → 0 slowly, is tame in the limit, but the mean number of components depends on the amplitude: Var N ≥ ε(L)L^{2m} for any given ε(L) → 0. (b) With the C^{2,2} control that Nazarov and Sodin assume, the variance can even be infinite for m ≥ 3: small oscillations near one point. *Both survive on paper.* So a rate for the correlations is necessary, and o(L^{2m}) is the best general statement (true if the smoothness is of order 2m+2).

5. **Lower bounds.** Comparison of two laws of the field (Chapman–Robbins) as in `nodal-variance-lower`, files A5–A7, on a general closed manifold: Var N ≥ c/κ_L, κ_L = ∬|J_L|². For monochromatic windows this gives T^{m−1}. *To be written if time permits.*

6. *Rejected.* Blocks and characteristic functions for the CLT (boundary strata and arm events are needed); Stein's method with two conditioned points (works, but needs a count of the singular zeros of a conditioned field near the second point).

## Note on version 2 (04:35 PT)

The bounds of version 1 used the integral of $|K_L|$. Version 2 uses the signs of the kernel. (A) The derivative of the interpolated second moment is the mean square norm of one vector in the reproducing kernel space; by duality it is estimated by the Bessel constant $B_L$ of this space and by pairs of singular zeros in the same small cube. This gives $\operatorname{Var}N\le CB_LL^m$. (B) In the asymptotic formula and in the central limit theorem the operator norm of the covariance operator and the $L^2$ norm of the correlations at large distances suffice. (C) The Aizenman–Kesten–Newman argument needs only a small white noise component of the limit field; the rest of the field is a frozen environment.
