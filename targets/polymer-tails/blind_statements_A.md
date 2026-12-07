# Blind reconstruction A — statements only (target polymer-tails, problem N216)

Setting, model and notation: `NOTE.md` §§1–5 only (do not read `NOTE.md` §6, `constructor_A.md`, any audit file, `code_A/`, or
`blind_statements_B.md`). In particular: directed polymer in ℤ^d (simple random walk γ, discrete time), i.i.d. environment ξ(x,t), weights
w(x,t) = e^{βξ(x,t)}/c(β) with c(β) = ⟨e^{βξ}⟩ < ∞, point-to-line partition functions Z^t = E_{0,0}[∏_{j=0}^t w(γ_j, j)], Z = lim_t Z^t (a.s.), Φ = −ln Z,
weak disorder meaning Q(Z > 0) = 1; Q is the law of the environment. Use `NOTE.md`'s conventions exactly (starting site included, etc.).

Tools you may use without proof (with precise references): random walk estimates (local CLT, Hoeffding/Doob maximal inequalities, return
probability π_d), the martingale property of Z^t, Talagrand's concentration inequality for convex Lipschitz functions of bounded independent
variables, standard facts on directed polymers in weak disorder and in the L² region (α_dλ < 1, λ = c(2β)/c(β)² − 1).

## Claims to reconstruct (prove or refute each, with your own proof)

**A1 (right tail, lower bound).** Let β > 0 with c(β) < ∞ and ξ non-degenerate. There are C_A, u_A > 0 (depending on d, β and the law of ξ)
such that Q(Φ > u) ≥ ½ exp(−C_A u^{1+d}) for u ≥ u_A. (No compact support and no weak-disorder assumption needed.) The exponent 1 + d is the one
conjectured by Hurth–Khanin–Lameda–Nazarov.

**A2 (left tail and moments).** Let ξ be non-degenerate, c(β) < ∞, and assume weak disorder. Then there are c_C, C_C > 0 with
Q(Φ < −u) ≥ c_C e^{−C_C u} for large u, and ⟨Z^l⟩ = ∞ for l > C_C. Consequently the conjectured left-tail decay exp(−c u^{1+d/2}) and the moment
growth ln⟨Z^l⟩ ≍ l^{1+2/d} (statements (L) and (M) of `NOTE.md` §2) are false. (Say whether this is already known, e.g. from Junk–Lacoin 2025.)
