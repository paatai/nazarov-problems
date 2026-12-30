Curated by Paata Ivanisvili

# AUDIT — target `two-weight-general-kernels` (problem N017, p = 2; 29 December 2026, 22:40 PT; blind reconstruction entered on 30 December 2026, 01:48 PT)

**Subject.** On the sheet N017 the characterizations for p = 2, Theorem 1(a), (b), (c), were conditional on (H): for every smooth kernel the norm is bounded by the one-tailed A₂ constants and by tests on polynomials of degree ≤ n times indicators of cubes. (H) is contained in Theorem 3.1 of the unrefereed preprint of Li, Shen, Volberg and Wick (arXiv:2612.32079). This target proves (H) without that preprint, for all pairs of locally finite measures, common point masses included. So Theorem 1 of the sheet is unconditional.

## Verdict: VERIFIED (hostile audit passed after one repair; blind reconstruction: all claims PROVED, 30 December 2026, 01:28 PT)

| Claim | Hostile audit | Blind reconstruction | Where |
|---|---|---|---|
| Part I, Theorem 1: matrix measures, A₂ without hole, constant independent of the truncation | VALID | PROVED (Claim 1), level 2 | paper 1.5 |
| Part I, Corollary 2: (H) without common point masses | VALID | PROVED (Claims 1 and 2; Claim 2 at level 1) | – |
| Part II, Lemmas 9, 10 | VALID | not in the statements and not needed there | paper 3.2, 3.3 |
| Part II, Theorem 3, Corollary 4: (H) for all pairs | VALID WITH FIXES (one gap: choice of L in 12.1) | PROVED (Claim 3), level 2, by another argument for the common point masses | sheet Theorem 1(H); paper 1.1 |
| Sheet Theorem 1(a), (b), (c), given (H) | VALID: no other unrefereed result is used | done on 21–22 December (targets below) | sheet Theorem 1; paper 1.2 |

*Level 2* means: the blind reader had been given the statements of the key lemmas (`level2_hints_S.md`), without proofs. At level 1 it had proved Claim 2 and had a scheme for Claim 1 for r = 1 with constants in place of polynomials. The hints say nothing about common point masses (Claim 3).

*Comparison of the statements* (by the blind reader, after its report was final; Addendum of the report): Claim 1 is Theorem 1.5 of the paper, and Claim 3, applied to the components of k_{a,b}, is Theorem 1.1 of the paper and (H) on the sheet. No difference in the hypotheses or in the dependence of the constants. The report had expressed a doubt whether the terms ‖a_{P,Q}y_P‖², Q ⊊ P, can be summed one by one; the blind reader withdrew it after reading Lemmas 4.4(b), 4.6, 5.6 and 6.2 of the paper line by line.

Third reading by the integrator (29 December, 22:05–22:25 PT): all steps of both parts re-derived; no error except the gap found by the auditor; the repair is correct. The paper `paper/two-weight-general-kernels` is final (version 1.0, two independent paper audits merged on 30 December 2026); both auditors derived every step again and found no gap.

## Files

| File | md5 |
|---|---|
| `constructor_S.md` (Part I; audited version) | cc35427a79524fd69be50a4b9f8eaa2e |
| `constructor_S2.md` (Part II; audited version) | 42724b53e945be54d2a3b4ede9f43da9 |
| `blind_statements_S.md`, `blind_statements_S2.md` | 78ddd832834822ed3cdcae151d7fb873, b0623f0751369d8d3f04ac762d94e176 |
| `level2_hints_S.md` | 99ceba8a4c5933436a133df459b9f928 |
| `n017_audit_hostile.md` (29 December, 21:51 PT) | c0406449d47efe8c7bda60e89d921607 |
| `blind_reconstruction.md` (30 December, with an addendum; in the exchange folder `n017_blind_reconstruction.md`; without the addendum 77c32fdfee55f8b7848cdd678dd7c671) | 92c6d3441d896c27511da1a55e90149f |
| `code_blind/` (in the report: `n017_blind_code/`) | numerical test of three lemmas of the blind proof, evidence only |

## Fixes and where they are carried out

| Item of the hostile audit | Class | Sheet | Paper |
|---|---|---|---|
| 1. Choice of L (12.1): K₀ depends on L, so "L larger than all ℓ_t, t ∈ K₀" is circular | to be fixed | not visible in the outline; mentioned in "State of the checks" | Lemma 3.1(b), text of the audit |
| 2. 0 ≤ χ₀ ≤ 1 | cosmetic | – | Section 3.3 |
| 3. Hardy's inequality for measures with atoms | cosmetic | – | Lemma 2.3, with a proof |
| 4. All phrases "conditional on (H)" on the sheet | integration | first page, beginning of Section 3, titles of Theorems 1–3, text after Theorem 2, consequence after Theorem 3, credits, open questions | – |

`constructor_S.md` and `constructor_S2.md` stay frozen. Erratum to 12.1 of Part II (text of the audit): "There are arbitrarily large L = 2^{M₀} with ℓ_t < L for all t ∈ D∩K₀(L); only such L are used, and this is enough in 2.1. Indeed, let L be given and suppose that ℓ_t ≥ L for some t ∈ D∩K₀(L). Take the power L′ of 2 with ℓ_t < L′ ≤ 2ℓ_t, so L′ > L. If ℓ_{t′} ≥ L′ for some t′ ∈ D∩K₀(L′), then t′ ≠ t, and K₀(L′), a cube of side L′/2, contains two points of D with ℓ ≥ L′/2. This contradicts (10.3)."

## Known and new

- *Known (unrefereed):* the statement (H) for scalar measures, Theorem 3.1 of Li, Shen, Volberg and Wick; also theirs: tests on polynomials together with cancellation of order n, so that no energy condition is needed, and the coefficients a_{P,Q} with their rearrangement. Weighted wavelets with vanishing moments: Rahm, Sawyer and Wick. Random grids and good cubes: Nazarov, Treil and Volberg. The parameter s with Cramer's rule: Culiuc and Treil.
- *New as far as we can tell:* the proof (the averages g_P with one square sum estimate and two embedding theorems in place of stopping cubes; the length ℓ_t at common point masses); the version for matrix measures in ℝⁿ. For the consequences (a), (b), (c) see the credits on the sheet; they were found on 21–22 December and are unconditional now.
- A search on 29 December 2026 (one web query, and the two preprints of December 2026 read again for general kernels) found no other result for general kernels. No separate search was made for matrix measures in ℝⁿ.

## Related targets

`two-weight-t1-corollaries` (deduction of (a), (b), (c) from (H); hostile audits and blind reconstructions VALID), `two-weight-tests-2` (local tests and A_p; VALID), `almost-intertwiners-testing` (N013; the same method on the circle for matrix measures). `two-weight-general-kernels-lp` (all 1 < p < ∞ on the line) uses Part II, Theorem 3, for n = 1 and has its own AUDIT.md; it is not used here.

## Status of N017

Not decided here. The label on the sheet stays "partial"; see INTEGRATION.md, (c) and (d). All checks were made by automated readers.
