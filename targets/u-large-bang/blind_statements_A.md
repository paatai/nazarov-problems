Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `u-large-bang`, problem(s) N139)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet(s) `problems/N139-*/problem.tex`; the literature (keep third-party sources in /tmp).

**Forbidden:** every other file in `targets/u-large-bang/` (constructor report, code, audits, `AUDIT.md`); every folder under `targets/` that is not listed above;
`STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`; the git history of this target.

**Write only** `targets/u-large-bang/blind_reconstruction_A.md` and code in `targets/u-large-bang/code_blind_A/`.

## Setting
𝕋 is the unit circle with normalized Lebesgue measure μ, (F,ψ) = ∫Fψ dμ, S_{m,n}f = Σ_{m≤k≤n}f̂(k)z^k, ‖f‖_U = sup_{m≤n}‖S_{m,n}f‖_∞, U = U(𝕋) = closure of the trigonometric polynomials in ‖·‖_U.
A countable system of real functions ψ_j ∈ L²(𝕋) has property (B) if ‖Σc_jψ_j‖_2 ≤ (Σc_j²)^{1/2} for all finitely supported real c. "U is large with respect to {ψ_j}" means: for all a_j ≥ 0 with Σa_j² ≤ 1
there is a real F ∈ U with |(F,ψ_j)| ≥ a_j for all j.

## Claims
**P1 (criterion).** Let p > 2, M ≥ 1, 0 < κ ≤ 1, n ≥ 1. There is C = C(p,M,κ,n) such that the following holds. Let {ψ_j}_{j∈J}, J countable, be real functions with (B), let J = ⊔_iJ_i with nonempty J_i of at most n elements, and suppose
there are real G_i ∈ L^p with ‖G_i‖_p ≤ M, |(G_i,ψ_j)| ≥ κ for j ∈ J_i, and (G_i,ψ_j) = 0 for j ∉ J_i. Then U is large with respect to {ψ_j}, with solutions of norm ‖F‖_U ≤ C.

**P2 (boundedly many functions per spectral block).** Let 0 < β ≤ 1, n, K ≥ 1. Let ψ_j be real with ‖ψ_j‖_2 ≤ 1 and ∫|ψ_j|dμ ≥ β. Suppose there are pairwise disjoint symmetric sets Λ_i ⊂ ℤ, each a union of at most K intervals of ℤ, such that every
ψ_j has its spectrum in one of the Λ_i and each Λ_i contains the spectra of at most n of the ψ_j. Then U is large with respect to {ψ_j}, with ‖F‖_U ≤ C(β,n,K). (More generally for symmetric Λ_i whose spectral projections are bounded in L^p,
uniformly in i, for some p > 2.)

**P3 (uniformly minimal systems).** Let {ψ_j} be real with (B), and suppose that for some 1 < q < 2 and ρ > 0, ‖ψ_j − Σ_{k≠j}c_kψ_k‖_q ≥ ρ for all j and all finitely supported real c. Then U is large with respect to {ψ_j}, with ‖F‖_U ≤ C(q,ρ).

**P4 (examples).** There are (i) systems covered by P2 with n = 1 that are unbounded in every L^p, p > 2; (ii) non-orthogonal systems covered by P3; (iii) an orthonormal system with ∫|ψ| ≥ 1/3 covered by P2 with n = 2 but not by P3.

**P5 (literature).** P1–P3 are not in print in this generality; for orthonormal systems bounded in L^p, p > 2, the result is essentially in Kislyakov (1988). Check this.

The general question of the sheet (every real Bessel system with ∫|ψ_j| ≥ β) is not claimed. You may use Kislyakov's correction theorem; state the version you use.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). Order of priority: P1, P2, P3, P4, P5.
- Partial success is useful: say exactly what is proved (which range of parameters, which special case).
- Constants are not to be chased; any constant with the stated dependence is fine.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For the literature claim: search yourself, and name anything in print that contains or implies a claim.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
