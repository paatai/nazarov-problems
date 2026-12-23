Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `singular-almost-intertwiners`, problem(s) N013)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet(s) `problems/N013-*/problem.tex`; the literature (keep third-party sources in /tmp).

**Forbidden:** every other file in `targets/singular-almost-intertwiners/` (constructor report, code, audits, `AUDIT.md`); every folder under `targets/` that is not listed above;
`STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`; the git history of this target.

**Write only** `targets/singular-almost-intertwiners/blind_reconstruction_A.md` and code in `targets/singular-almost-intertwiners/code_blind_A/`.

## Setting
U_1, U_2 are unitary operators with singular spectral measures, X is bounded, K = XU_1−U_2X. For a Borel probability measure μ on the unit circle 𝕋, U is multiplication by z on L²(μ); (·,·) is linear in the first variable.
**Conjecture** (Kapustin; stated in Bessonov–Kapustin, arXiv:1504.03820). If K has finite rank, the Cesàro means of U_2^nXU_1^{−n}−U_2^{−n}XU_1^n, n ≥ 1, tend to zero in the weak operator topology. Known for rank K ≤ 2 (Kapustin; Bessonov, arXiv:1106.5203).

## Claims
**P1 (main).** The conjecture is false for every rank r ≥ 3. There are a probability measure μ on 𝕋 without atoms and singular with respect to Lebesgue measure and a bounded X on L²(μ) with rank(XU−UX) = 3 for which the Cesàro means of ((U^nXU^{−n}−U^{−n}XU^n)z,1) do not converge to 0. (Any
nonzero limit along a subsequence is fine; −64/(15π) is one possible value.) For r > 3 take direct sums with finite-dimensional blocks.

**P2 (one-sided averages).** There are a singular continuous μ and a bounded X on L²(μ) with rank(XU−UX) ≤ 4 such that (1/N)Σ_{n=0}^{N−1}U^{−n}XU^n → 0 in the weak operator topology while (1/N)Σ_{n=1}^NU^nXU^{−n} does not converge in the weak operator topology.

**P3.** Consequently there are finite-rank commutators XU−UX that are not finite sums of commutators K_ν = X_νU−UX_ν (X_ν bounded) with kernels satisfying γ_ν(ω)k_ν(ω',ω) = −γ_ν(ω')k_ν(ω,ω'), γ_ν ≠ 0 a.e. (property (3) of arXiv:1504.03820).

**P4 (rank one).** Let ZU_1−U_2Z = (·,a)b, Z bounded, at least one of U_1, U_2 singular, μ_a = (E_1(·)a,a), ν_b = (E_2(·)b,b). Then μ_a and ν_b are mutually singular; if the Borel set A carries μ_a and 𝕋∖A carries ν_b, then Z = Z_0+T with Z_0U_1 = U_2Z_0 and T = E_2(𝕋∖A)ZE_1(A), and the averages
(1/N)Σ_{n=M+1}^{M+N}U_2^{−n}ZU_1^n tend to Z_0 in the weak operator topology, uniformly in M ∈ ℤ.

**P5 (literature).** P1–P3 are not in print; P4 is known in substance. Check this (Kapustin; Bessonov; Kapustin–Poltoratski; Poltoratski; Clark measures; Liaw–Treil; Alexandrov).

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). Order of priority: P1, P2, P3, P4, P5.
- Partial success is useful: say exactly what is proved (which range of parameters, which special case).
- Constants are not to be chased; any constant with the stated dependence is fine.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For the literature claim: search yourself, and name anything in print that contains or implies a claim.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
