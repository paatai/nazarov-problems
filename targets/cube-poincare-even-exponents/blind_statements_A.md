Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `cube-poincare-even-exponents`, problem(s) N205, N207)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet(s) `problems/N205-*/problem.tex`, `problems/N207-*/problem.tex`, `problems/N206-*/problem.tex`; `paper/poincare-cube-lp/main.tex` (verified; it contains the Ehrhard reduction to one dimension); the literature (keep third-party sources in /tmp).

**Forbidden:** every other file in `targets/cube-poincare-even-exponents/` (constructor report, code, audits, `AUDIT.md`); every folder under `targets/` that is not listed above;
`STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`; the git history of this target.

**Write only** `targets/cube-poincare-even-exponents/blind_reconstruction_A.md` and code in `targets/cube-poincare-even-exponents/code_blind_A/`.

## Setting
γ_N is the standard Gaussian measure on ℝ^N, W^{1,p}(γ_N) the space of weakly differentiable φ with ∫(|φ|^p+|∇φ|^p)dγ_N < ∞. Ω = {−1,1}^n with the uniform probability, expectation 𝔼, D_jf(x) = (f(x)−f(S_jx))/2, ∇f = (D_jf)_j, Δ = Σ_jD_j, Tg = ∇Δ^{−1}(g−𝔼g).
c_p and T_p are the largest constants with c_p(𝔼|f|^p−|𝔼f|^p) ≤ 𝔼|∇f|^p and T_p𝔼|f−𝔼f|^p ≤ 𝔼|∇f|^p for all n and all real f.

You may use as given the following inequality, which is under separate verification:
(Q) |𝔼g|⁴ + 𝔼|Tg|⁴ ≤ 𝔼g⁴ for all n and all real g on Ω.

## Claims
**P1 (Gauss space, every dimension).** For all p ∈ [8/7, 2], all N ≥ 1 and all φ ∈ W^{1,p}(γ_N): ∫|φ|^pdγ_N − |∫φ dγ_N|^p ≤ ∫|∇φ|^pdγ_N.
Equivalent dual form in one variable: for 2 ≤ q ≤ 8 and g bounded and continuous on ℝ with mean m, let Bg(x) = e^{x²/2}∫_x^∞(g(y)−m)e^{−y²/2}dy; then |m|^q + ∫|Bg|^qdγ_1 ≤ ∫|g|^qdγ_1.
(A computer-assisted proof is fine if the final verification is in exact arithmetic. If you obtain a smaller range of p, say which; a proof for p ∈ [6/5, 2] would already be useful.)

**P2 (cube, given (Q)).** For all 1 < p ≤ 4/3, all n and all f: Ω → ℝ: 𝔼|f|^p − |𝔼f|^p ≤ (π/2)^{4−3p}𝔼|∇f|^p. So c_p, T_p ≥ (2/π)^{4−3p} for 1 < p ≤ 4/3, and c_p, T_p → 1 as p ↑ 4/3.

**P3 (literature).** P1 for p < 4/3 and P2 are not in print. Check this (Ehrhard; Beckner; Ledoux; Ivanisvili–Volberg; Ivanisvili–Li–van Handel–Volberg; Durcik–Ivanisvili–Roos; 2024–2026 preprints).

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). Order of priority: P2, P1 (first q = 6, that is p ≥ 6/5; then q = 8), P3.
- Partial success is useful: say exactly what is proved (which range of parameters, which special case).
- Constants are not to be chased; any constant with the stated dependence is fine.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For the literature claim: search yourself, and name anything in print that contains or implies a claim.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
