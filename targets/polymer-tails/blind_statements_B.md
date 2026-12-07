# Blind reconstruction B — statements only (target polymer-tails, problem N216)

Setting, model and notation: `NOTE.md` §§1–5 only (do not read `NOTE.md` §6, `constructor_A.md`, any audit file, `code_A/`, or
`blind_statements_A.md`). In particular: directed polymer in ℤ^d (simple random walk γ, discrete time), i.i.d. environment ξ(x,t), weights
w(x,t) = e^{βξ(x,t)}/c(β), point-to-line partition functions Z^t = E_{0,0}[∏_{j=0}^t w(γ_j, j)], Z = lim_t Z^t (a.s.), Φ = −ln Z; Q is the law of the
environment; the L² region is α_dλ < 1, i.e. (1+λ)π_d < 1 with λ = c(2β)/c(β)² − 1 and π_d the return probability of the walk (d ≥ 3). Use
`NOTE.md`'s conventions exactly.

Tools you may use without proof (with precise references): random walk estimates (local CLT, Hoeffding/Doob maximal inequalities, Gaussian
bounds, return probability, renewal arguments), the martingale property of Z^t, the replica (second-moment) formula
⟨(E_Π ∏ w)²⟩ = E_{Π⊗Π}[(1+λ)^{#collisions}], Talagrand's concentration inequality (convex-distance form, or for convex Lipschitz functions of
independent bounded variables), changes of measure for random walks (Girsanov-type densities for drifted walks).

## Claims to reconstruct (prove or refute each, with your own proof)

**B1 (warm-up).** If d ≥ 3, ξ ∈ [a,b] a.s. (a < b) and α_dλ < 1, then Q(Φ > u) ≤ 2 exp(−c u^d) for large u.

**B2 (right tail, upper bound with the conjectured exponent).** If d ≥ 3, ξ ∈ [a,b] a.s. (a < b) and α_dλ < 1, there are u_D, c_D > 0 (depending only
on d, β and the law of ξ) such that Q(Φ > u) ≤ 2 exp(−c_D u^{1+d}) for all u ≥ u_D; the same bound holds for Q(Z^N < e^{−u}), uniformly in N ≥ 1.
Together with a matching lower bound exp(−C u^{1+d}) this gives −ln Q(Φ > u) ≍ u^{1+d} (the right-tail exponent conjectured by
Hurth–Khanin–Lameda–Nazarov), in this regime.
