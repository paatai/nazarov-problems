Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `bernstein-constant-exponent`, problem(s) N156)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet(s) `problems/N156-*/problem.tex`, `problems/N155-*/problem.tex`; `targets/bernstein-extremal-structure/constructor_A.md` (verified structure theorem for the extremal function of N155; you may quote it by statement number after checking the hypotheses); the literature (keep third-party sources in /tmp).

**Forbidden:** every other file in `targets/bernstein-constant-exponent/` (constructor report, code, audits, `AUDIT.md`); every folder under `targets/` that is not listed above;
`STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`; the git history of this target.

**Write only** `targets/bernstein-constant-exponent/blind_reconstruction_A.md` and code in `targets/bernstein-constant-exponent/code_blind_A/`.

## Setting
For p > 0, E_n(p) = error of the best uniform approximation of |x|^p on [−1,1] by polynomials of degree at most n; μ(p) = lim n^pE_n(p) (p not an even integer; Bernstein). E_1 = entire functions of exponential type at most 1. Bernstein:
μ(p) = inf{sup_ℝ| |x|^p − F | : F ∈ E_1}. Put R(p) = πμ(p)/(Γ(p)|sin(πp/2)|), p > 0, p not an even integer.
For p > 0 let λ(p) be the largest eigenvalue of the positive integral operator on L²(0,∞) with kernel (2/Γ(p))·(xy)^{p/2}e^{−(x+y)/2}/(x+y); its trace is 1.

## Claims
**P1 (p → 0).** μ(p) = 1/2 − (p/4)log(e/(2p)) + O(p²log²(1/p)) as p → 0+. Hence μ coincides on no interval (0,ε) with a function meromorphic at 0. (Any error term o(p log(1/p)) is already useful.)

**P2 (analyticity).** R extends to a positive real-analytic function on (0,∞), also through the even integers. The points where the extremal error function | |x|^p − F | attains its maximum are real-analytic functions of p.

**P3 (p → ∞).** lim_{p→∞}3^p(R(p) − λ(p)) = 3/16.

**P4 (even integers).** As p → 2k, k ≥ 1: μ(p)/|p−2k| → Γ(2k)R(2k)/2, and this limit is the distance from x^{2k}log|x| to E_1 in the sup norm on ℝ.

**P5 (literature).** The value μ(0+) = 1/2 is Bernstein's (1938). The second term in P1, P2, P4 and the constant 3/16 in P3 are not in print; that R − λ is exponentially small is a claim of an unrefereed deposit of 2026 (H. Wu). Check this.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). Order of priority: P1, P3, P2, P4, P5.
- Partial success is useful: say exactly what is proved (which range of parameters, which special case).
- Constants are not to be chased; any constant with the stated dependence is fine.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For the literature claim: search yourself, and name anything in print that contains or implies a claim.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
