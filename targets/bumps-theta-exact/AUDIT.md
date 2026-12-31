Curated by Paata Ivanisvili

# AUDIT — target `bumps-theta-exact` (problem N019; 29 December 2026, PT)

**Subject.** The exact condition for bumps that are functions of the averages: Propositions 7.1–7.3 and Theorem 1.2 of `paper/bumps-for-measures/main.tex` and, for p = 2, their short form with Φ(t) = tθ(t). Statements: `blind_statements_A.md` (Statements 1–3).

## Verdict: VERIFIED (hostile audits and blind reconstruction passed)

1. **Statement 1.** Bumping one of the two measures by a function ψ of its averages, Σ_k 1/ψ(2^k) < ∞, is enough for all Calderón–Zygmund operators: for p = 2 either measure, for p ≤ 2 and p ≥ 2 the measure named there.
2. **Statement 2.** Let 1 < p < ∞, q = max{1, p−1}. A nondecreasing function θ ≥ 1 of the larger one of the two averages can be used as a bump, for all measures and all Calderón–Zygmund operators, if and only if ∫_1^∞ dt/(tθ(t)^{1/q}) < ∞.
3. **Statement 3.** For p = 2 the same in the form of the Orlicz bumps of the source: sup_Q Φ(⟨μ⟩_Q)Φ(⟨ν⟩_Q) < ∞ with Φ(t) = tθ(t) is sufficient if and only if ∫_1^∞ dt/Φ(t) < ∞.

## Checks

- **Hostile audits.** The proofs were read line by line in the two paper audits (`paper/bumps-for-measures/AUDIT_paper_1.md`, `AUDIT_paper_2.md`). The author of `catalog/recheck/forward_audit_1.md` knew only the statements; he has another proof for p = 2 of the condition on one measure and of the condition on θ, and he did not open the proof in the paper. (Corrected 31 December 2026, 13:36 PT: before, this record said that he, too, had read the proofs line by line. The verdict does not change.) Statement 3 was derived from Statement 2 by a reader of the status panel (`catalog/recheck/panel_12.md`) and checked by the coordinator.
- **Blind reconstruction** (`blind_reconstruction_A.md`, md5 0cd2500be46427b5a7d0a1d2a7d6e107; level 1, statements only; 29 December 2026): VALID for all three statements, in the stated generality, without a correction. The proof is independent of the paper: averaging of the measures and pointwise sparse domination, then two testing conditions for positive dyadic operators, with a gain in the distance of the levels from the inequality of Kolmogorov. For the converse one Riesz transform and pairs in which one measure is a point mass are enough.
- By-products (one reader, not on the sheet): one-sided bumps for all p with Σ ψ(2^k)^{−1/q} < ∞; the restrictions on p in Statement 1(b) cannot be omitted.
- All checks were made by automated readers.
