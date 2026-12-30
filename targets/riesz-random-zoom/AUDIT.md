Curated by Paata Ivanisvili

# AUDIT: target `riesz-random-zoom` (problems N052, part (a), and N047; 30 December 2026, PT)

**Subject.** Jaye and Nazarov ask (JEMS 21 (2019), Question 1.2(a)): if s is not an integer and μ is a reflectionless measure for the s-Riesz transform with μ(B(x,r)) ≤ r^s for all balls, is μ = 0? Known before: 0 < s < 1 (with an L² bound), 1 < s < 4/3+η_d (`paper/reflectionless-cubic-identity`), d−1 < s < d. A pair (s,d) is *good* if ψ(s/2)+ψ((d−s)/2) < ψ(3/2)+ψ((d+1)/2), ψ = Γ′/Γ; integers 2 ≤ n ≤ d−2: d ≤ 11, or min(n,d−n) ≤ 3, or min(n,d−n) = 4 and d ≤ 15, or min(n,d−n) = 5 and d = 12.

## Verdict for Theorem Z and Corollary Z′: VERIFIED (hostile audit and blind reconstruction passed)

1. **Theorem Z.** Let 2 ≤ n ≤ d−2 be integers, (n,d) good. There is η(n,d) > 0 such that for n < s < n+η the only measure with μ(B(x,r)) ≤ r^s for all balls that is reflectionless for the s-Riesz transform is 0.
2. **Corollary Z′.** For these s the maximum principle of Eiderman and Nazarov (Conjecture 1.1 of arXiv:1701.04500) holds.

Both results use `paper/reflectionless-cubic-identity` (Theorem 7 and Proposition 7.2; paper final, not refereed).

## Verdict for Theorem Y and Corollary Y′ (d−1−η < s < d−1): NOT CHECKED YET

The text `constructor_Z2.md` is complete; its hostile audit and blind reconstruction are missing. Nothing in version 1 of the package depends on it.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_Z.md` | eafe6004d736f798e43418f630e24bd4 | version 2, 00:40 PT, the audited text |
| `blind_statements_Z.md` | 2ff52306018976f25dce733d0b4408df | statements for the blind reader (a first version covered n = 2, n ≥ d−3, d ≤ 11: md5 27871a9727172c6329ac380d16df8b7c) |
| `audit_hostile_Z.md` | 41f31a6116e3dc47daca55151c0e5397 | hostile audit, 00:27–00:45 PT; versions 1 (md5 22924bcc29cc5c27db625ca58331ceb3) and 2 |
| `blind_reconstruction_Z.md` | b0d3e4d53f65db9db647e98b6601c5ad | blind reconstruction, 00:28–01:12 PT |
| `code_Z/`, `code_audit_Z/`, `code_blind_Z/` | | numerical illustrations; no proof uses them |

## Checks

- **Hostile audit:** Theorem Z VALID (both versions), Corollary Z′ VALID, Lemma 3(i) (sign of the multipliers for good pairs) VALID, Remark R2 (n = 1) VALID, Remark R3 VALID WITH FIXES, text for the sheets to be corrected. No fatal issue.
- **Blind reconstruction (level 1, statements only):** Theorem Z for all good pairs and Corollary Z′ PROVED. The proof is different: a uniform estimate as s ↓ n, a limit measure at s = n, zooms at typical points, an entropy count, and the sign of the trace of the derivative of the kernel. It confirms the statement, not the lemmas of the constructor.
- **Third reading:** the integrator read the constructor's proof line by line and found no gap. He was the blind reader, so this is not an independent third check.
- All checks were made by automated readers.

## Issues of the hostile audit and where they were carried out

| Issue (Section 5 of the audit) | What was done |
|---|---|
| 1 (to be fixed): the proposed sheet text said "any integer", and the open list was not complete | The sheets say "slightly larger than an integer n for the pairs (n,d) in the theorem". The open lists name s slightly smaller than an integer and, for d ≥ 12, the right neighbourhoods of the n with a pair that is not good; the first such pair is (6,12) |
| 2 (no action): proof of the sign for good pairs | in the paper as Lemma 5.2 |
| 3 (recommended): pointwise lower bound in place of Lemmas 6 and 7 | done: Lemma 6.2 of the paper. The bound is the auditor's; the integrator derived it again |
| 4 (to be fixed, a remark only): R3 needs the normalization (1.1) | R3 is not used in the paper and not on the sheets |
| 5 (cosmetic): name the source of the device "centre over the full measure" | Section 1.4 of the paper: "an unpublished text of the same project on integer exponents". It is Theorem T in `n047_integers_text.md` (md5 9f222f735fb066ed0fc2282d99a30613), not yet in the repository |
| 6 (cosmetic): D(·,z) is locally integrable | in the proof of Lemma 2.2 |
| Section 7: sentences of the sheets | all carried out on N052 and N047; the sentences for N055 are proposed in INTEGRATION.md |

## Paper against the audited text

Paper: `paper/reflectionless-near-integers` (draft, 9 pages): Theorem 1 = Theorem Z, Theorem 2 = Corollary Z′. The proof is the constructor's; it is shorter than the blind one, which is described in Remark 8.2. Lemma 5.1 (monotone quotient, quoted from `paper/riesz-square-function`, Lemma 4.2) has a short proof, taken from the blind reconstruction. Proposition 8.1 (for the integer exponent n, regularity at small scales implies μ = 0) is Section 3(f) of the hostile audit. It is also proved in Sections 4 to 6 of the blind reconstruction, by the other method.

**Claim that waits for a second reader (not printed, marked `% AUDIT` in the paper).** Sections 4 to 6 of the blind reconstruction do not use the condition on (n,d). So they prove Proposition 8.1 for all integers 2 ≤ n ≤ d−2. This is Theorem T of `n047_integers_text.md` for integer s without its hypothesis (H). The blind reader did not know that text.

## Known and new

Known: the class of reflectionless measures, the pairing and the limit theorems (Jaye–Nazarov); the reduction of the maximum principle (Eiderman–Nazarov); the quadratic form, its positivity and the regularity at small scales (`paper/reflectionless-cubic-identity`, after `paper/riesz-square-function`). New as far as we can tell: Theorem Z and Corollary Z′, by integrating the centre over the whole measure for all κ < 2(n+1−s) and by bounds that are uniform as s ↓ n. Searches by the constructor and by the auditor on 30 December 2026 found no result on part (a) for 1 < s < d−1.

## What stays open

Part (a) of N052 and the maximum principle N047 for the other s ∈ [4/3+η_d,d−1), in particular for s slightly smaller than an integer, and for d ≥ 12 to the right of the n with a pair that is not good; N047 for all integers 2 ≤ s ≤ d−2. Both problems stay partial.
