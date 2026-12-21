# Issue #1 (opened by peteroupc): does the nonadaptive Bernoulli-moment manuscript resolve N186?

Recorded by the coordinator of the continuation run, 2026-12-20 (Pacific time). Curated by Paata Ivanisvili.
Per the owner's instruction, nothing was posted on the issue; it was neither commented on nor closed.

## The item
Issue #1 points to "Finite moments of nonadaptive Bernoulli factories: an exact approximation criterion", research manuscript
dated 25 November 2026, https://github.com/LUOLINGc325/EDGE-Public/blob/main/papers/nonadaptive-bernoulli-moment-characterization/paper.en.md .
The repository (created 2026-11-25) describes itself as "Research outputs from a collaborative multi-model research system"; its
README says inclusion "does not establish external peer review, publication, originality priority, or end-to-end formal
verification". The manuscript says it "has not undergone external peer review" and that its Lean formalization is incomplete.

## What it proves
Model (§1.1): "A rule first draws an integer N ≥ 0 with a law depending on the known function f, but independent of x and of the
entire input sequence. It then reads exactly N input coins and returns a bit." Only input calls are charged.
Theorem M: for r > 0 and continuous f: [0,1] → (0,1), an exact factory in this model with E(1+N)^r < ∞ exists if and only if
A_r(f) = Σ_j 2^{2rj} E_{2^j}(f) < ∞ (E_m = best uniform approximation by polynomials of degree ≤ m), with two-sided bounds on the
optimal cost.

With r = α, A_α(f) < ∞ is exactly our condition (B) Σ_k k^{2α−1} E_k(f) < ∞ (item (1) of the N186 sheet).

Our check (coordinator, line by line, 2026-12-20): the necessity part (a budget-n rule is a degree-n Bernstein polynomial with
coefficients in [0,1], which is approximable at degree ≍ √n up to C_K(√n/m)^K, followed by a dyadic sum) and the sufficiency part
(degree elevation to ≍ m² with uniformly bounded Bernstein coefficients, a Neumann-series inverse of the Bernstein operator, and a
positive baseline that turns the signed expansion into one probability mixture) looked correct to us. We did not commission a
full hostile audit, because the result does not affect the status of N186 either way (see below).

## Verdict: it does NOT resolve N186
1. Different model. HNP's question (Section 7 of Holtz–Nazarov–Peres, the source of N186) is about general simulation
   algorithms: N is a stopping time and the algorithm may decide adaptively, after each toss, whether to continue. The manuscript
   restricts to budgets fixed in advance, independent of the tosses. It says so itself (§1.4): "Theorem M treats the restricted
   nonadaptive, input-call model above; it does not solve that full adaptive question"; also §4.2 ("It is not an assertion about the
   optimal cost of arbitrary adaptive rules") and §6 ("adaptive stopping costs are outside Theorem M").
2. The adaptive answer is different. Item (2) of our N186 sheet (verified 2026-12-08 by hostile audit and blind reconstruction)
   gives, for every α > 0, a function f_ε with an ADAPTIVE factory satisfying sup_p E_p N^α < ∞ while E_k(f_ε) ≍ k^{−2α}, so
   A_α(f_ε) = ∞. By Theorem M, f_ε has no nonadaptive factory with E N^α < ∞. So the nonadaptive criterion is not the adaptive
   one, and item (4) of the sheet shows that for 0 < α < 1 no condition on the numbers E_k(f) alone characterizes the adaptive class.
3. What it adds for N186. Theorem M is the exact answer for the nonadaptive variant of the question. It overlaps with our item
   (1) ((B) is sufficient; in the nonadaptive model sufficiency is the harder direction) and is related literature for the sheet.
   Under our literature policy (unrefereed, AI-generated manuscript) it is recorded as a claim on a variant, not as a solution.

N186 therefore stays half red / half green (partial). The sheet's "Previous results" will cite the manuscript as related work on
the nonadaptive variant.

## Side finding: the Lean archive [TT] cited by the manuscript
The manuscript (§1.4, reference [TT]) mentions a public Lean source archive with "cusp and critical-moment lower bounds":
github.com/the-omega-institute/trureturing, files D5/S3/Estimation/SequentialDecisionRisk/BernoulliCommonEndpointCharge.lean and
NativeBernoulliFactoryCriticalMoment.lean (first committed 2026-10-12; automated, unrefereed; we did not compile it; no `sorry`
or `axiom` in the five relevant files). Its theorem `bernoulli_power_target_logarithmic_endpoint` states, for ADAPTIVE stopping
rules with seed randomness: if the output probability is within δ of a target with a one-sided non-integer power singularity of
order β at an interior point p0 (worlds p = p0 − p0 h/C, 0 < h ≤ 1/4), then E_{p0}[N^{β/2}] ≥ k log(1/δ). For an exact factory this
gives E_{p0} N^{β/2} = ∞ at the single point p0, for every non-integer β > 0.
If correct, this anticipates the cusp obstruction of our item (3) (proved 2026-12-08 for the uniform version and 0 < α < 1) and
goes further: the pointwise version, and orders β = 2α ≥ 2. Both are listed as open in our sheet. Follow-up in this run:
constructor C (targets/factory-moments/constructor_C.md) is writing a complete human-readable proof of the general-order
statement, to be hostile-audited and blind-reconstructed, and the sheet's credit paragraph will cite [TT].
