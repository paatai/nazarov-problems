Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `positivity-volume-analytic`, problem(s) N084, N227)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet(s) `problems/N084-*/problem.tex`, `problems/N227-*/problem.tex`, `problems/N081-*/problem.tex`; the literature (keep third-party sources in /tmp).

**Forbidden:** every other file in `targets/positivity-volume-analytic/` (constructor report, code, audits, `AUDIT.md`); every folder under `targets/` that is not listed above;
`STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`; the git history of this target.

**Write only** `targets/positivity-volume-analytic/blind_reconstruction_A.md` and code in `targets/positivity-volume-analytic/code_blind_A/`.

## Setting
n ≥ 3. 𝔹 is the unit ball of ℝ^n. (M^n,g) is a compact connected real-analytic Riemannian manifold without boundary; eigenfunctions are real, Δ_gf+λf = 0. c, C > 0 depend on n only unless stated otherwise.

## Claims
**P1 (main).** There is a = a(M,g) > 0 such that for every λ ≥ 3, every eigenfunction f ≢ 0 with eigenvalue λ and every metric ball D of radius less than the injectivity radius with {f > 0} ∩ ½D ≠ ∅: Vol({f > 0} ∩ D)/Vol(D) ≥ a(log λ)^{1−n}.

**P2 (harmonic functions).** Let u ≢ 0 be harmonic in 𝔹 ⊂ ℝ^n, continuous on the closed ball, u(0) = 0, β = log(max_𝔹|u|/max_{½𝔹}|u|). Then Vol({u > 0} ∩ ½𝔹) ≥ c_n(log(3+β))^{1−n}. (Claimed also in an unrefereed preprint, arXiv:2609.11444; do not rely on it.)

**P3 (harmonic polynomials).** If P is a harmonic polynomial of degree N ≥ 2 in ℝ^n with P(0) > 0, then |{x ∈ 𝔹: P(x) > 0}| ≥ c_n(log N)^{1−n}, and this order is attained; so for n = 3 the smallest possible volume is of the exact order (log N)^{−2}.

**P4 (optimality on spheres).** On the round sphere 𝕊^n there are eigenfunctions f_i with eigenvalues λ_i → ∞ and balls D_i centred at zeros of f_i with Vol({f_i > 0} ∩ D_i)/Vol(D_i) ≤ C_n(log λ_i)^{1−n}. So the order in P1 is optimal for the class of real-analytic manifolds.

**P5 (literature).** P1 and the statement on spheres in P4 are not in print; the best bound for n ≥ 3 was λ^{−(n−1)/2} (Mangoubi) for smooth metrics. Check this (Nazarov–Polterovich–Sodin 2005; Mangoubi 2008–2013; Logunov; Logunov–Malinnikova; the 2026 preprint above and its versions).

You may use the doubling estimate of Donnelly–Fefferman for eigenfunctions and the quantitative analyticity of solutions of elliptic equations with analytic coefficients; state the versions you use.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). Order of priority: P2, P1, P3, P4, P5.
- Partial success is useful: say exactly what is proved (which range of parameters, which special case).
- Constants are not to be chased; any constant with the stated dependence is fine.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For the literature claim: search yourself, and name anything in print that contains or implies a claim.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
