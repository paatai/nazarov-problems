Curated by Paata Ivanisvili

# AUDIT — target `trace-reconstruction-window-2` (problem N203; 29 December 2026, PT)

**Subject.** Nazarov and Peres (STOC 2017, Section 1) ask how many traces of the deletion channel are needed to recover every word of length n with probability at least 1 − δ. For fixed q and δ the sheet had c(log n) log log n ≤ log T(n) ≤ C(log n)³. This target lowers the upper power to 2.55. The order of growth stays open.

## Verdict (integrated on 29 December 2026, 20:11 PT): VERIFIED (hostile audit and blind reconstruction passed) — N203 stays PARTIAL

Notation: p = 1 − q, X = 1 + log n/(1 + log(1/q)), T_I = product of the letters of the trace at the places in I.

1. **Theorem M.** There is an absolute constant C with log T(n,q,1/3) ≤ C p⁻¹ (log n) X^1.55 for all n ≥ 2, 0 ≤ q < 1. So log T(n,q,δ) ≤ C_{q,δ}(log n)^2.55 for fixed q, δ in (0,1), n ≥ 3.
2. **Proposition S.** For 0 < q < 1 any two words x ≠ y in {0,1}ⁿ are separated by some E T_I with |I| ≤ C X² and a gap above exp(−C p⁻¹ (log n) X^1.55).
3. **Proposition 5.1.** For two words, one multiscale step of [UB2] (Prop. 3.1 there) costs the factor 5.84 in place of 7.98.
4. **Lemma 6.1 (transfer).** The passage to traces costs no factor n per letter.

**What this does not give.** Nothing on lower bounds; no exponent below 2 by this method in its present form (a remark, not a theorem); no better running time for the decoder of [UB2]; no statement for realistic n (the constants are absolute, but huge).

## Which text was checked

- The hostile audit is about `constructor_A.md` with md5 57480c988c995082aa3d41b98272e7e0. This is the version in the repository. The text had been frozen at 18:47 PT with md5 9cf725e8faa42a6d26a7a58ca86f586c (so in `MAIN_READY.txt`) and was changed once more at 18:52 PT, five minutes later. The frozen version was not found in the shared folder or in the repository, so the difference is not known.
- The blind reconstruction does not depend on any version of the constructor's text. It is about the statements in `blind_statements_A.md`, md5 38ceef0a5abf46eb6c0d7b61cc2fe345, written at 18:32 PT, before the freeze and not changed since. These statements agree with the claims of version 57480c98…: Theorem M, Proposition S and Proposition 5.1 have the same content; Lemmas A, B, C are Lemmas 5.2–5.3, 5.4 and 6.1 in abstract form.
- So both checks support the claims of the later version.

## Checks, claim by claim

| Claim | Hostile audit (19:13–19:54 PT) | Blind reconstruction (level 1; 19:13–19:26 PT) |
|---|---|---|
| Lemmas 5.2, 5.3 (pairs, witness) | VALID | PROVED (Lemma A) |
| Lemma 5.4 (phase chain) | VALID | PROVED (Lemma B; one hypothesis not needed) |
| Proposition 5.1 | VALID | PROVED, with all parts of [UB2] that are used |
| Lemma 6.1 | VALID | PROVED (Lemma C, C = 14; only sets with exactly k elements) |
| Proposition S, Theorem M | VALID | PROVED |
| parts of [UB2] used unchanged | quoted correctly, each step derived again, no gap | proved again, no error found |

Level 1 means here that no hints were requested. The statements file itself contains the three key lemmas (A, B, C) with their constants. The auditor had read `catalog/recheck/deep_check_N203_C.md` (an earlier check of [UB2]) before reading [UB2]. All checks were made by automated readers.

## Issues of the hostile audit and where they were carried out

Fatal: none. No proof step had to be changed.

| Issue | Carried out |
|---|---|
| 1. Credit: the device of Lemma 6.1 (stop strictly inside the trace disc, sum the gaps as geometric series) is in [UB1], for the gaps that are fixed to be 1 | sheet, "Credits"; paper, Section 1.3 |
| 2. "cannot give a power below 2" is a remark, not a theorem | sheet, "Limits"; paper, Section 8.2 |
| 3. X = 1 for q = 0 | sheet, theorem; paper, (1.2) |
| 4. "Literature status" keeps (log n)³ | sheet, first page: our bound is named separately |
| 5. wording on the functionals of [UB2] | sheet, "Limits"; paper, Remark 4.2 and Section 8.3 |
| 6. a line for the constant 8 in Lemma 5.4(b) | not needed: the paper follows the blind reconstruction (Lemma 4.1) |
| 7. shorter argument in Lemma 5.3 | paper, Lemma 3.2(ii) |
| 8. md5 in `MAIN_READY.txt` | for the coordinator; explained above |

## The paper and the audited texts

Paper: `paper/trace-reconstruction-upper-bound/main.tex` (version 1.0, final: two independent paper audits by new readers, both ACCEPT WITH FIXES, all fixes applied). It follows the blind reconstruction, whose proofs are complete without [UB2]. Changes against it:

- **Constants of Lemma A.** 0.71, 250 and 0.46 in place of 0.715, 2600 and 0.4615. The reserve in the matching step was 0.00004 and is now 0.0003; the minimum of the quadratic polynomial is 1.0062 in place of 1.0123 (needed: 1.002). So C₁ = 754 in place of 7804. The numbers 5.79, 5.8, 5.84 are unchanged. These numbers were checked by the integrator only: exact rational arithmetic (`code/constants.py` of the paper) and a test on real words (`code/phase_test_on_words.py`, no violation).
- The functions g and h (called q in the reports) may take the value ∞; the cap at 50 is not used. (Both reports note that it is not needed.)
- Theorem 1.2 says "at most C X² places" in place of 4^{⌈log₂Y⌉+H}. This is the same statement up to the constant.
- New text without a separate check: introduction, idea of the proof, remarks and open questions (Section 8).

**The integrator is the hostile auditor** (instruction of the coordinator). The rule that the integrator is a third reader does not apply here. The paper was audited by two readers who did not take part.

## Credits

Induction, contour integral, scales, damping lemma, passage to traces with one complex variable: [UB2], DOI 10.83295/wutv-gb4e. Phase test (chain of pairs, normalization by the values, quadratic minimization) and geometric sums inside the disc for fixed gaps: [UB1], DOI 10.83295/argy-99np. Generating identity: Chen–De–Lee–Servedio–Sinha (SODA 2021, Theorem 6 of the arXiv version), Chen–De–Lee–Servedio (RANDOM 2024, Fact 20). New as far as we can tell: the combination (cost 5.84) and the transfer without a factor n per letter. Search of 29 December 2026: arXiv listing, web, source folder of the manuscripts; no better upper bound found.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 57480c988c995082aa3d41b98272e7e0 | the audited text |
| `blind_statements_A.md` | 38ceef0a5abf46eb6c0d7b61cc2fe345 | statements for the blind reader |
| `audit_hostile_A.md` (EX/n203_audit_hostile_A.md) | 67ab2ea888df2a31fd61efcd5a8ea42d | hostile audit |
| `blind_reconstruction_A.md` (EX/n203_blind_reconstruction.md) | f3eaea79dfbcf09fab2b92f7b0feb1aa | own complete proofs |
| `code_A/`, `code_audit_A/`, `code_blind_A/` | – | numerical tests; evidence only |
