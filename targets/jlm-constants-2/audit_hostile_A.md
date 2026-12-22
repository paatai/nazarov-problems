Curated by Paata Ivanisvili

# Hostile audit A — target `jlm-constants-2` (problem N076, constants in the Jancovici–Lebowitz–Manificat law)

Audited file: `constructor_A.md`, md5 0f037cabbc70f9c81cb6f989be083db8 (checked before and after the audit). Also read: `blind_statements_A.md` (md5 1c99c8a10523aa7f94959d15f91eb810), the sheet `problems/N076-*/problem.tex`, block N076 of `catalog/recheck/sweep2_C1.md`. No other `blind_*` or `code_blind_*` file was opened.
Time of the audit: Monday 21 December 2026, 21:46 PT – (second save, 22:55 PT; Monte Carlo table still growing).

## 1. Verdicts

| Claim | Mathematics | Novelty |
|---|---|---|
| **(1)** 1 < α < 2, δ > 0: both one-sided limits of r^{−(3α−2)} log P exist and equal −(2/3)δ³ | **VALID** (every line checked, no gap; numerics agree) | **1 < α ≤ 4/3: NEW AS FAR AS CAN BE DETERMINED** (upper bound; the lower bound was announced without proof by Ghosh–Nishry). 4/3 < α < 2: constant known (Ghosh–Nishry, stated for point probabilities; their upper bound is a bound for tail events) |
| **(2)** α = 2: tail limits −Z_p; L(2,δ) = −min(Z_{1−δ}, Z_{1+δ}) for δ < 1, −Z_{1+δ} for δ ≥ 1 | **VALID**, but must be simplified: the minimum is always Z_{1+δ}, so **L(2,δ) = −Z_{1+δ} for every δ > 0** | **NOT NEW**: contained in Ghosh–Nishry (CPAM 2019), Theorem 6 together with the proof of its upper bound (§4.4), which is carried out for {n(r) ≤ pr²} and {n(r) ≥ pr²} |
| Lemma 0, Lemmas 1–3, 5, Propositions 4, 6, (3.1)–(3.4) | **VALID** | tools of Sodin–Tsirelson and Nishry; the new point is the number of sample points (Lemma 3 + Proposition 4) |
| "Stays open: α = 1 and α = ½" (§9) | **FIX**: α = ½ is not open | central limit theorem, Corollary 1.2 of the source |

**Overall: VALID WITH FIXES.** All fixes concern credit, wording and simplification (section 7). No fix touches a proof.
