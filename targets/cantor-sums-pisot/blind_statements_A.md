Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `cantor-sums-pisot`, problem(s) N190)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet(s) `problems/N190-*/problem.tex`; the literature (keep third-party sources in /tmp, in a folder with a unique name).

**Forbidden:** every other file in `targets/cantor-sums-pisot/` (constructor report, code, audits, `AUDIT.md`); every folder under `targets/` that is not listed above;
`STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`; the git history of this target.

**Write only** `targets/cantor-sums-pisot/blind_reconstruction_A.md` and code in `targets/cantor-sums-pisot/code_blind_A/`.

## Setting
For 0 < a < 1/2 let C_a = {(1−a)Σ_{j≥0}ω_ja^j : ω_j ∈ {0,1}} ⊂ [0,1], d_a = log 2/log(1/a) = dim_H C_a. Leb is Lebesgue measure on ℝ. A Pisot number is a real algebraic integer θ > 1 all of whose other conjugates have modulus < 1 (every integer ≥ 2 is one). The minimal polynomial P ∈ ℤ[x] of a Pisot
number is monic and has no zero on |z| = 1; write 1/P(z) = Σ_{n∈ℤ}p_nz^n for |z| = 1 (absolutely convergent) and Λ(P) = Σ_{n∈ℤ}|p_n|.

## Claims
**P1 (main claim).** Let a, b ∈ (0,1/2), let 1/a and 1/b be Pisot numbers with minimal polynomials P_1, P_2, and let log a/log b be irrational. If Λ(P_1)+Λ(P_2) < 1, then {λ ∈ ℝ∖{0} : Leb(C_a+λC_b) = 0} is a dense G_δ subset of ℝ∖{0}.
**P1′ (integer digit sets).** Let θ_1, θ_2 > 1 be Pisot numbers with minimal polynomials P_1, P_2 and log θ_1/log θ_2 irrational; D_1, D_2 ⊂ ℤ finite sets with at least two elements, w_i = max D_i − min D_i, K_i = {Σ_{j≥0}d_jθ_i^{−j} : d_j ∈ D_i}. If w_1Λ(P_1)+w_2Λ(P_2) < 1, then {λ ≠ 0 : Leb(K_1+λK_2) = 0} is a dense G_δ subset of ℝ∖{0}.
**P2 (values of Λ).** (i) If all conjugates of θ other than θ are positive reals (in particular if θ is an integer), Λ(P) = 1/|P(1)|; for θ = N ∈ ℤ this is 1/(N−1). (ii) If P = x²−Ax−B is the minimal polynomial of a Pisot number, A, B ≥ 1 integers, then Λ(P) = A/(Δ(Δ−B−1)), Δ = (A²+4B)^{1/2}.
(iii) Let D ≥ 2, A, a_0,…,a_{D−2} integers, a_0 ≠ 0, s = |a_0|+…+|a_{D−2}| and A > 1+s. Then Q = x^D−Ax^{D−1}+a_{D−2}x^{D−2}+…+a_0 is the minimal polynomial of a Pisot number θ of degree D, |θ−A| ≤ s/θ, and Λ(Q) ≤ 1/(A−1−s), with equality if all a_j ≥ 0.
**P3 (examples).** In each of the following cases 1/a, 1/b are Pisot numbers, log a/log b is irrational, d_a+d_b > 1, and Leb(C_a+λC_b) = 0 for a dense G_δ set of λ ≠ 0 (a polynomial below has exactly one root > 1; that root is meant): (i) 1/a = 3 and 1/b the root of x^D−5x^{D−1}+1 or of x^D−5x^{D−1}−1, every D ≥ 2; (ii) 1/a = 4 and 1/b the root of x^D−4x^{D−1}+1, every D ≥ 2;
(iii) neither number an integer: 1/a = (3+√13)/2 and 1/b = 2+√5; or 1/a = (3+√13)/2 and 1/b the root of x^D−5x^{D−1}+1, every D ≥ 2.
**P4 (every pair of independent Pisot numbers, larger digit sets).** Let θ_1, θ_2 > 1 be Pisot numbers with log θ_1/log θ_2 irrational and ε > 0. Then there are n, m_1, m_2 ∈ ℕ such that K_i = {Σ_{j≥0}d_jθ_i^{−nj} : d_j ∈ {0,1,…,m_i}} satisfy dim_H K_1+dim_H K_2 > 2−ε and Leb(K_1+λK_2) = 0 for a dense G_δ set of λ ≠ 0.
**P5 (opposite case).** Let a, b ∈ (0,1/2) with a/(1−a)+b/(1−b) ≥ 1, equivalently (1/a−2)(1/b−2) ≤ 1. Then for every λ ≠ 0 the set C_a+λC_b is a finite union of non-degenerate compact intervals. This applies to the Pisot numbers 1/a = 1+√2, 1/b = (3+√5)/2, for which log a/log b is irrational and d_a+d_b > 1.
**P6 (literature).** For integers 1/a, 1/b the statement P1 is known (J. Branch, preprint, December 2026; see the sheet). For pairs of Pisot numbers that are not both integers it is not in print. P5 is known in substance (Newhouse; Astels). Check this.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). The main claim has priority over the others.
- Partial success is useful: say exactly what is proved (which range of parameters, which special case).
- Constants are not to be chased; any constant with the stated dependence is fine.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For the literature claim: search yourself, and name anything in print that contains or implies a claim.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 1 core, `nice -n 10`).
