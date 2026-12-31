Curated by Paata Ivanisvili

# AUDIT — target `heat-smoothing-8` (N213; texts P4 and P4b; 30 December 2026, PT)

**Subject.** The heat smoothing conjecture of Mendel and Naor on the cube for exponents p > 2: the method for 2 < p ≤ 4 (sheet, item (ix); paper `heat-smoothing-one-logarithm`), written in a new way for p = 4 (P4) and iterated for all p > 2 (P4b).

## Verdict: VERIFIED (hostile audit: all proofs VALID; blind reconstruction PROVED at level 1). **No rate is new.** N213 stays PARTIAL.

**Main statement (P4b).** Let 2^k < p ≤ 2^{k+1}, k ≥ 1, and let f have no Walsh terms of degree less than d (values in a Hilbert space are allowed). For all A, τ > 0: ‖P_{(1+A)^kτ}f‖_p ≤ exp(−d∫_0^τ(1−e^{−2As})^{1/A}ds)·‖f‖_p, where P_t = e^{−tΔ}. Hence ‖P_tf‖_p ≤ exp(−dt/(4[e(2+log(1/t))]^k))·‖f‖_p for 0 < t ≤ 1 and ≤ exp(−dt/(8(2e)^k))·‖f‖_p for t ≥ 1. No constant depends on n or d.

| Claim | Hostile audit (15:52–16:12 PT) | Blind reconstruction (15:55–16:00 PT), level 1 |
|---|---|---|
| P4, Lemma 1 / S1 (local Bochner inequality) | VALID | PROVED (S1) |
| P4, Lemmas 2, 3 and Theorem 1 / S2 | VALID | PROVED |
| P4, Theorem 2 / S3, S4 | VALID | PROVED, with 1/(2e) in place of 3/20 and of 3/80 |
| P4b, Lemmas 1 to 3 (flows, squaring) | VALID | PROVED in his own arrangement (his Lemmas 3 and 4) |
| P4b, Lemma 4 / B1 (inequality for M and M^{q−1}) | VALID | PROVED (four-point formula of `heat-smoothing-7V`) |
| P4b, Lemma 5, **Theorem 1** / B2 | VALID | PROVED |
| P4b, **Theorem 2** / B3 | VALID | PROVED |
| "new result" | **CORRECTED** (Fix 1, Fix 2): no new rate for any p | novelty not checked by him |

**Third reading (integrator).** I derived Lemmas 1 to 5 and Sections 4 and 5 of P4b again and found no gap. `code_integrator/check_P4b.py`: the formula for J′ and the monotonicity in Section 4.2 hold for 4000 random functions (k = 1, 2, 3); no violation of Theorem 2; a table of the known bounds.

## What was known, and what is new (hostile auditor and integrator, independently)

| Range | Known before |
|---|---|
| t ≥ 1, all p ≥ 2 | a linear rate: Meyer 1984. Explicit, with the factor 1 in front, for all p ≥ 2 and t > 0: Mendel–Naor 2014, proof of Lemma 5.4, formula (105): ‖P_tf‖_p ≤ exp(−2(p−1)(e^{2t}−1)dt/(p((p−1)e^{2t}−1)))‖f‖_p, so the rate is at least (2/p)(1−e^{−2t})d; for t ≥ 1 this is better than Theorem 2 for every p > 2 (at least 19 times for 2 < p ≤ 4096). Also explicit, for all 1 < p < ∞ and t ≥ 0: Eskenazis–Ivanisvili 2020, Theorem 11, formula (24) |
| 0 < t ≤ 1, 2 < p ≤ 4 | item (ix): exp(−c·dt/log(e/t)). P4 and P4b for k = 1 are this result: Lemma 1, Lemma 4 and Theorem 1 of P4 are Lemmas 3.2, 3.1 and 5.1 of the paper `heat-smoothing-one-logarithm` (for q = 2) |
| 0 < t ≤ 1, all p ≥ 2, real f | the formal proofs that accompany the preprint of B. Cortooms (Hexagon 2612.03357, version 2, 17 December 2026), theorem `smallTimeBound`: exp(−(p−1)dt/(65536p²(1+log₂(1/t))²)). The integrator read the definitions and the statement in the source and compiled the formal proof; it uses only the three standard axioms (`code_integrator/formal_check_smallTimeBound.md`) |

So for 4 < p ≤ 8 the power of the logarithm is the same as in the last bound, and for p > 8 it is higher. **New** are the step from M_i to M_{i+1} (P4b, Lemma 3), which makes the method work for all p > 2 on the cube, without hypercontractivity and without random restrictions, and the explicit constants.

**Three sentences that were proposed for "what is new", checked by the integrator against the sheet and the sources (16:27 PT):**
1. "Exponential decay with the full rate d for t ≥ 1, for all p > 2, with explicit constants and the constant 1 in front": **not new** in any part, see the first line of the table. It is not used.
2. "The explicit form exp(−dt/(4[e(2+log(1/t))]^k))": **new as a formula, not as a rate.** For 2 < p ≤ 4 an explicit form was known, exp(−dt/(27·log(e/t))) (paper `heat-smoothing-one-logarithm`, Theorem 1.1(a)). For 4 < p ≤ 8 the constant is more than 1000 times larger than in `smallTimeBound`, with the same power of the logarithm.
3. "Another proof": **right for p > 4.** For p ≤ 4 it is the proof of item (ix), in another form.

**Fixes**, all carried out in version 2 of the texts: Fix 1 (P4: relation to item (ix)) · Fix 2 (P4b: comparison with the known rates) · Fix 3 (times t ≥ 1): the auditor proposed the bound ‖P_{t+log(π/2)}f‖_p ≤ e^{−dt/(p−1)}‖f‖_p from the theorem on the torus; the integrator put formula (105) of Mendel and Naor in its place, because it is better for all p ≥ 2 and t ≥ 0 · three references inside the project.

**Why logarithms are lost.** The error term κ(ρ) = 1/(e^{2ρ}−1) in the local inequality forces A to be of the order log(1/t), and each of the k averages costs a factor 1+A in the time. In Gauss space the iteration of `heat-smoothing-7Q` loses only one logarithm for every p.

## Files
| File | md5 | |
|---|---|---|
| `constructor_P4.md` | b2bec6f896cb95a85d9e4f438d151c37 | P4, audited version |
| `constructor_P4_v2.md` | 916635e6f9f7a266fe5a70d828eeaf45 | P4 with the fixes |
| `constructor_P4b.md` | 68959c69f19d87ee4908e03cb875bb7f | P4b, audited version |
| `constructor_P4b_v2.md` | bc2ecc45148be24909ad5263407ae455 | P4b with the fixes |
| `audit_hostile_P4.md` | f8d7c12228951c039cd3fb0896c10ed8 | hostile audit of both texts, final version of 18:01 PT (this record uses its Sections 0 to 5; for Section 6 see the note below) |
| `blind_reconstruction_P4.md` | 31845ae82c8fa74e249fd5f047b14238 | blind reconstruction of both texts |
| `blind_statements_P4.md` | 700ed6a41dce58ccd04f6ae149dc8b4d | input of the blind reader, P4 |
| `blind_statements_P4b.md` | fb0b0e66f07f5b1060560554763dac66 | input of the blind reader, P4b |
| `code_audit_P4/` | – | programs of the hostile auditor |
| `code_integrator/check_P4b.py`, `.out` | – | check of the integrator |
| `code_integrator/formal_check_smallTimeBound.md` | – | record of the check of the formal proof of Cortooms' bound for small times |

The programs `code_P4/` that the texts name were not in the audited folder and are not available here. No proof uses them.

**Section 6 of the audit (added on 31 December 2026).** Until then this folder had the state of 16:12 PT of the audit (md5 a7e35a42e83927426f552ee9cbe08723), in which Section 6 on the last logarithm was empty. The auditor did not remove the last logarithm. He states two inequalities on the cube and proves what they would imply. (III): the logarithm of a certain iterated average is convex along the heat flow, with constants that do not depend on n; this would give the linear rate, that is, the conjecture of Mendel and Naor, for every p > 2. (I): a convexity statement with an arbitrary function in the place of the time derivative; this would give one logarithm for every p > 2. Both inequalities are only tested numerically (`code_audit_P4/`: small n, symmetric functions, Gauss space; a control with wrong parameters does find failures). In the tests of (III) the smallest admissible slope grows slowly with n; a growth like log n, with which (III) would be false, is not excluded. The integrator derived the first implication again on 31 December 2026 (a few lines: Jensen, and a convex function that is bounded above does not increase); the second one was read by nobody else. No verdict changes.
The blind reader knew his own earlier reports on N213, in particular the four-point formula in `heat-smoothing-7V`; he repeats its proof.

All checks were made by automated readers, not by human referees.

## Recorded
30 December 2026, 18:23 PT. Published at 17:57 PT in commit ae7bef682. Entered: `problems.yaml` (N213), `catalog/openness/G_prob_comb.md` (P125-Q2), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N213 stays **partial**; no count changed.
