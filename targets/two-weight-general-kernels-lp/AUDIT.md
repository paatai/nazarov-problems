Curated by Paata Ivanisvili

# AUDIT — target `two-weight-general-kernels-lp` (problem N017, the line, all 1 < p < ∞; 30 December 2026, 00:11 PT; the check of the case p = 2 entered on 30 December 2026, 01:48 PT)

**Subject.** Two-weight inequalities L^p(σ) → L^p(w) on ℝ for all Calderón–Zygmund kernels with bounds for two derivatives in each variable; σ, w are arbitrary locally finite measures, common point masses allowed. Theorem 2: for |k(x,y)| ≥ c₀/|x−y| the two local quadratic tests on indicators of intervals characterize boundedness. Theorem 1: for all kernels of the class the norm is bounded by the quadratic tests and the two quadratic Muckenhoupt–Poisson conditions.

## Verdict: hostile audit VALID; blind reconstruction of Theorem 2 PROVED (level 1); both take the case p = 2 as given, and this case is now checked twice as well

| Claim (`constructor_A.md`) | Hostile audit | Blind reconstruction | Where |
|---|---|---|---|
| Proposition 0: p = 2, all kernels, A₂ and tests on intervals | VALID, given Theorem 3 of `two-weight-general-kernels/constructor_S2.md` | taken as a given fact | paper 2.4 |
| Proposition 3: two-weight Tb theorem, p = 2 | VALID | not in the statements | paper 4.2 |
| Theorem 1: all kernels, 1 < p < ∞ | VALID | not in the statements | sheet Theorem 4(ii), paper 1.1 |
| Theorem 2: non-degenerate kernels, tests alone | VALID | PROVED, other organization of the proof | sheet Theorem 4(i), paper 1.2 |
| Proposition 9: a dyadic model, the method for p = 2 fails for p ≠ 2 if p′−1 ∉ {2,…,N} | VALID | not in the statements | paper 8.1, there with an example for every p ≠ 2 |
| Credits (Sections 0, 10, 11) | three corrections, texts in the audit | – | sheet, paper 1.4 |

**Dependence on the case p = 2.** Everything rests on Proposition 0. Two sources:
1. Our proof: Theorem 3 of `two-weight-general-kernels/constructor_S2.md` for n = 1 (hostile audit passed after one repair; blind reconstruction passed on 30 December 2026, 01:28 PT, with the statements of the key lemmas given: `targets/two-weight-general-kernels/blind_reconstruction.md`), and the step from affine functions to indicators (proved in `constructor_A.md`, (1.3), and in `two-weight-t1-corollaries`).
2. Corollary 5.5 of the preprint arXiv:2612.37913 (22 December 2026, not refereed, read but not checked line by line), for real kernels. This is enough, because the theorem is applied to the real components.

So source 1 has passed both checks, and no result of another preprint is needed. Source 2 is a second, independent way.

**Third reading** by the integrator (29–30 December, 23:50–00:10 PT): all steps of Sections 1 to 9 of `constructor_A.md` re-derived, no error found. In the blind reconstruction Sections 5 to 8 were checked step by step and Sections 1 to 4 read once, no error found. The paper `paper/two-weight-quadratic-tests-line` is final (version 1.0, two independent paper audits merged on 30 December 2026); both auditors derived every step again, also Theorem 1 and Proposition 3, which the blind reader did not have. All checks were made by automated readers, not by human referees.

## Files

| File | md5 |
|---|---|
| `constructor_A.md` (version 2, audited; frozen) | 635cbec7f122c3b1536cec595a62cb90 |
| `blind_statements_A.md` | d11528d87fc391676d16d0ea5797435d |
| `audit_hostile_A.md` (29 December, 23:20 PT; in the exchange folder `n017_lp_audit_hostile.md`) | e09307a8ce4b5748efaf481c527dcf35 |
| `blind_reconstruction_A.md` (29 December, 23:29 PT; in the exchange folder `n017_lp_blind_reconstruction.md`) | c074524435a93df9fb8407522b72b034 |
| `log_A.md` (log of the constructor; its notes on n ≥ 2 are not audited and not used) | e8dd92cdaccb2b623ec50d00a94f7ef5 |
| `code_A/`, `code_audit_A/` | numerical experiments, evidence only |

Version 1 of the constructor's text (md5 1e15b60184ce9750569636f58e472f91) has the same statements and proofs and wrong credits; it is not in this folder.

## Fixes and where they are carried out

| Issue of the hostile audit | Class | Carried out |
|---|---|---|
| 1. Sections 2–5 and 7 follow Sections 2 and 3 of arXiv:2612.37913 lemma by lemma; the text named only "two ideas" | to be fixed (credit) | paper 1.4 (list of the corresponding lemmas), sheet "Credits for Theorem 4" |
| 2. Sawyer–Wick, doubling measures: only fractional vector Riesz transforms; for other Stein elliptic kernels a pivotal condition is assumed | to be fixed (attribution) | paper 1.4, sheet |
| 3. Conjecture 4.2 of Hytönen–Vuorinen has global tests; (4.10) there for the local ones; reference Mathematika 73 (2027), e70158 | to be fixed (attribution) | paper 1.4, sheet Section 2 and credits |
| 4. Hardy's inequality for measures with atoms | cosmetic | paper, Lemma 2.2, with a proof |
| 5. Trivial cases (F = ∞, K = 0, dependence on χ, ζ, ξ) | cosmetic | paper 4.1, 6.1, 1.6 |
| 6. "every kernel for which a condition of A_p type is necessary" is not defined | cosmetic | paper 8.2 |

In `constructor_A.md` the paragraph "Known" of Section 0, the paragraph "Ideas from the literature" of Section 10 and the text of Section 11 are superseded by the texts in issues 1 to 3 of the audit.

## Known and new

- *Known (unrefereed preprint of Li, Sawyer, Shen and Wick, 22 December 2026):* Theorem 2 for the Hilbert transform; the scheme of the proof for p ≠ 2; Proposition 0 for real kernels.
- *New as far as we can tell:* Theorem 1 for general kernels and p ≠ 2 (given the case p = 2, an observation on their method); Theorem 2 for p ≠ 2 and kernels other than 1/(x−y), also for doubling measures. The additional step is short: the tests imply the A₂ condition for the auxiliary measures for every non-degenerate kernel.
- Searches: two web queries of the auditor, and on 30 December the arXiv listing for "two weight" (newest entries 17, 19 and 22 December 2026, all three cited). Nothing newer.

## Open

n ≥ 2 and p ≠ 2 for operators other than the vector of Riesz transforms; degenerate kernels, where Theorem 1 gives only a sufficient condition. The label of N017 is not decided here; see INTEGRATION.md.
