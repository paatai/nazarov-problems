Curated by Paata Ivanisvili

# AUDIT: target `riesz-random-zoom` (problems N052, part (a), and N047; 30 December 2026, PT)

**Subject.** Jaye and Nazarov ask (JEMS 21 (2019), Question 1.2(a)): if s is not an integer and μ is a reflectionless measure for the s-Riesz transform with μ(B(x,r)) ≤ r^s for all balls, is μ = 0? Known before: 0 < s < 1 (with an L² bound), 1 < s < 4/3+η_d (`paper/reflectionless-cubic-identity`), d−1 < s < d. A pair (s,d) is *good* if ψ(s/2)+ψ((d−s)/2) < ψ(3/2)+ψ((d+1)/2), ψ = Γ′/Γ; integers 2 ≤ n ≤ d−2: d ≤ 11, or min(n,d−n) ≤ 3, or min(n,d−n) = 4 and d ≤ 15, or min(n,d−n) = 5 and d = 12.

## Verdict for Theorem Z and Corollary Z′: VERIFIED (hostile audit and blind reconstruction passed)

1. **Theorem Z.** Let 2 ≤ n ≤ d−2 be integers, (n,d) good. There is η(n,d) > 0 such that for n < s < n+η the only measure with μ(B(x,r)) ≤ r^s for all balls that is reflectionless for the s-Riesz transform is 0.
2. **Corollary Z′.** For these s the maximum principle of Eiderman and Nazarov (Conjecture 1.1 of arXiv:1701.04500) holds.

Both results use `paper/reflectionless-cubic-identity` (Theorem 7 and Proposition 7.2; paper final, not refereed).

## Verdict for Theorem Y, Corollary Y′ and Proposition 6: VERIFIED (hostile audit and blind reconstruction passed)

3. **Theorem Y.** Let d ≥ 3. There is η(d) > 0 such that for every real s with d−1−η(d) < s < d−1 the only measure with μ(B(x,r)) ≤ Λr^s for all balls, for some Λ < ∞, that is reflectionless for the s-Riesz transform is 0.
4. **Corollary Y′.** For these s the maximum principle holds with a constant C(d,s), which is not bounded as s ↑ d−1.
5. **Proposition 6.** Let s = d−1 and μ ≠ 0 be reflectionless with μ(B(x,r)) ≤ Λr^{d−1}. If the length of its field attains its supremum over ℝ^d off the support, then μ is a multiple of ℋ^{d−1} on a hyperplane. No lower density bound.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_Z.md` | eafe6004d736f798e43418f630e24bd4 | version 2, 00:40 PT, the audited text |
| `blind_statements_Z.md` | 2ff52306018976f25dce733d0b4408df | statements for the blind reader (a first version covered n = 2, n ≥ d−3, d ≤ 11: md5 27871a9727172c6329ac380d16df8b7c) |
| `audit_hostile_Z.md` | 41f31a6116e3dc47daca55151c0e5397 | hostile audit, 00:27–00:45 PT; versions 1 (md5 22924bcc29cc5c27db625ca58331ceb3) and 2 |
| `blind_reconstruction_Z.md` | b0d3e4d53f65db9db647e98b6601c5ad | blind reconstruction, 00:28–01:12 PT |
| `code_Z/`, `code_audit_Z/`, `code_blind_Z/` | | numerical illustrations; no proof uses them |
| `constructor_Z2.md` | 0e62e68ddcc9c24a559855532ca2d608 | Theorem Y, 01:24 PT, the audited text |
| `blind_statements_Z2.md` | 83eb9845bbe49d608445ea4f77962b02 | statements for the blind reader |
| `audit_hostile_Y.md` | 13225a578c792b25d15b6f29f0e5ee5a | hostile audit, 01:32–01:52 PT |
| `blind_reconstruction_Y.md` | 3bbb13974e890ce79c24e1e5807f3aa4 | blind reconstruction, 01:33–01:58 PT |
| `code_audit_Y/`, `code_blind_Y/` | | tests and computer algebra; no proof uses them |

## Checks

- **Hostile audit:** Theorem Z VALID (both versions), Corollary Z′ VALID, Lemma 3(i) (sign of the multipliers for good pairs) VALID, Remark R2 (n = 1) VALID, Remark R3 VALID WITH FIXES, text for the sheets to be corrected. No fatal issue.
- **Blind reconstruction (level 1, statements only):** Theorem Z for all good pairs and Corollary Z′ PROVED. The proof is different: a uniform estimate as s ↓ n, a limit measure at s = n, zooms at typical points, an entropy count, and the sign of the trace of the derivative of the kernel. It confirms the statement, not the lemmas of the constructor.
- **Third reading:** the integrator read the constructor's proof line by line and found no gap. He was the blind reader of Theorem Z, so this is not an independent third check. For Theorem Y he took no part in the checks. He read that proof line by line before their results were known, and found no gap.
- **Theorem Y, hostile audit:** VALID, with all claims Y1 to Y7 and Corollary Y′; no fatal issue, nothing to be repaired, five cosmetic remarks. Every step was derived again in two complete readings; tests on hyperplanes, planar densities |y|^{s−(d−1)}, parallel hyperplanes and products.
- **Theorem Y, blind reconstruction (level 1, statements only):** Proposition 6, Theorem Y and Corollary Y′ PROVED; no statement had to be changed. The proof follows the same line (field, tensor F⊗F−½|F|²I, first order deviation from a hyperplane, Liouville's theorem) with other details: almost extremal points in place of an attained supremum, a double blow-up at touching balls, Hopf's lemma for the other side, weights that decay polynomially.
- All checks were made by automated readers.

## Theorem Z: issues of the hostile audit and where they were carried out

| Issue (Section 5 of the audit) | What was done |
|---|---|
| 1 (to be fixed): the proposed sheet text said "any integer", and the open list was not complete | The sheets say "slightly larger than an integer n for the pairs (n,d) in the theorem". The open lists name s slightly smaller than an integer and, for d ≥ 12, the right neighbourhoods of the n with a pair that is not good; the first such pair is (6,12) |
| 2 (no action): proof of the sign for good pairs | in the paper as Lemma 5.2 |
| 3 (recommended): pointwise lower bound in place of Lemmas 6 and 7 | done: Lemma 6.2 of the paper. The bound is the auditor's; the integrator derived it again |
| 4 (to be fixed, a remark only): R3 needs the normalization (1.1) | R3 is not used in the paper and not on the sheets |
| 5 (cosmetic): name the source of the device "centre over the full measure" | Section 1.4 of the paper: "an unpublished text of the same project on integer exponents". It is Theorem T in `n047_integers_text.md` (md5 9f222f735fb066ed0fc2282d99a30613), not yet in the repository |
| 6 (cosmetic): D(·,z) is locally integrable | in the proof of Lemma 2.2 |
| Section 7: sentences of the sheets | all carried out on N052 and N047; the sentences for N055 are proposed in INTEGRATION.md |

## Theorem Y: cosmetic remarks of the hostile audit and where they were carried out

| Remark (Section 3 of the audit) | What was done |
|---|---|
| 1: "known" for 1 < s < 4/3+η_3 is a result of this project | the sheets and the paper refer to Theorem I of the sheet N052 and to `paper/reflectionless-cubic-identity` |
| 2: say in the statement that C(d,s) is not bounded as s ↑ d−1 | in the fourth Theorem of N047 and in Theorem 2 of the paper |
| 3: Lemma 7(a), start of the chain | Lemma 7.1 of the paper |
| 4: Lemma 5, the spherical mean is defined for a.e. ρ | Lemma 5.1 of the paper |
| 5: Lemma 9, the choice of r | Lemma 8.2 of the paper |
| Section 8: Serfaty's lectures for the stress–energy tensor; Tolsa's Question 4.10 | both cited in the paper; Question 4.10 also on the sheet N052 |

Credits found by the blind reader and checked in the source (arXiv:1409.8556): the field is bounded by Corollary 7.2 of Jaye and Nazarov I, and the statement "no dust" (Lemma 3) is a form of their Collapse Lemma, Proposition 6.1. The constructor had called Lemma 3 new; the paper and the sheet do not. What is new in Lemma 3 is only that the constants do not depend on s.

## Papers against the audited texts

*Theorem Z:* `paper/reflectionless-near-integers` (version 1.1, 9 pages, final, two independent paper audits): Theorem 1 = Theorem Z, Theorem 2 = Corollary Z′. The proof is the constructor's; it is shorter than the blind one, which is described in Remark 8.2. Lemma 5.1 (monotone quotient, quoted from `paper/riesz-square-function`, Lemma 4.2) has a short proof, taken from the blind reconstruction. Proposition 8.1 (for the integer exponent n, regularity at small scales implies μ = 0) is Section 3(f) of the hostile audit. It is also proved in Sections 4 to 6 of the blind reconstruction, by the other method.

*Theorem Y:* `paper/reflectionless-below-codimension-one` (final, version 1.1, 11 pages): Theorem 1 = Theorem Y, Theorem 2 = Corollary Y′, Theorem 3 = Proposition 6. The proof is the constructor's; no mathematical change. A table of the numbers is in its STATUS.md.

**Claim that waits for a second reader (not printed, marked `% AUDIT` in the first paper).** Sections 4 to 6 of the blind reconstruction do not use the condition on (n,d). So they prove Proposition 8.1 for all integers 2 ≤ n ≤ d−2. This is Theorem T of `n047_integers_text.md` for integer s without its hypothesis (H). The blind reader did not know that text. *(Added on 31 December 2026: the statement is proved and checked now, by another proof. It is the case of integer s in Theorem 3 of `paper/riesz-max-principle-integers`, which covers all real 1 < s ≤ d−2; final, version 1.1, 30 December 2026, 07:05 PT. That proof has passed a hostile audit, `targets/riesz-max-principle-integers/audit_hostile_T.md`, and both paper audits.)*

## Sheets against the statements for the blind reader of Theorem Y (compared word by word, 30 December 2026)

| Point | Blind statement | Sheets |
|---|---|---|
| class of measures | nice: μ(B(x,r)) ≤ Λr^s for all x, r, some Λ < ∞ | N052, Theorem V: the same, written out |
| exponents | every real s with d−1−η < s < d−1, d ≥ 3, η depends only on d | the same in Theorem V and in the fourth Theorem of N047 |
| reflectionless | the pairing with 1 vanishes for all Lipschitz f with compact support and mean 0 | N052, Section 1: the same definition, first for test functions, then extended to 1 |
| maximum principle | C depends on s and d; μ = ρdx, ρ ≥ 0 continuous with compact support | N047: the same |
| s = d−1 | μ ≠ 0 nice and reflectionless; F bounded, smooth off the support, curl F = 0, div F = ω_d μ, pointwise limit of cut-off integrals minus constants, 0 on μ in the regularized sense; sup over ℝ^d attained off the support | N052, statement after Theorem V: the same |

One addition: "C*(d,s) is not bounded as s ↑ d−1" is not in the blind statements. It is item (B) of the sheet N047 with m = d−1 (`paper/riesz-max-principle`), verified earlier.

Changes of the sheet N052 that come from the two paper audits of `reflectionless-near-integers`: for 0 < s < 1 the answer of Prat and Tolsa needs no extra hypothesis (audit 2, items 5a and 5b). The integrator checked the reason: Lemma 7.1 of Jaye and Nazarov I bounds the truncated transforms uniformly, the kernel is odd, so the T(1) theorem for non-homogeneous spaces gives the L² bound. The quotation from the published version of the paper of 2019 was read by audit 2 only. In item (viii) one sentence on the form was made exact (audit 1, issue 3).

## Known and new

Known: the class of reflectionless measures, the pairing and the limit theorems (Jaye–Nazarov); the reduction of the maximum principle (Eiderman–Nazarov); the quadratic form, its positivity and the regularity at small scales (`paper/reflectionless-cubic-identity`, after `paper/riesz-square-function`). New as far as we can tell: Theorem Z and Corollary Z′, by integrating the centre over the whole measure for all κ < 2(n+1−s) and by bounds that are uniform as s ↓ n. Searches by the constructor and by the auditor on 30 December 2026 found no result on part (a) for 1 < s < d−1.

Theorem Y. Known: the field and its boundedness, the Collapse Lemma, the convergence theorem (Jaye–Nazarov I); the reduction of the maximum principle (Eiderman–Nazarov); the tensor F⊗F−½|F|²I (a standard notion; for s = d−1 and AD-regular measures `paper/flat-reflectionless-measures`); touching balls (Vihtilä, Jaye–Nazarov). New as far as we can tell: the estimate of the divergence of the tensor for s < d−1, Proposition 6 without a lower density bound, the passage across the support, Theorem Y and Corollary Y′. The hostile auditor made four searches on 30 December 2026 and found no result on part (a) for exponents near d−1.

## What stays open

- **N052, part (a), 1 < s < d−1:** exactly the non-integer s with 4/3+η_d ≤ s ≤ d−1−η(d) that lie in no interval (n,n+η(n,d)) with an integer 2 ≤ n ≤ d−2 for which (n,d) is good. For d = 3: 4/3+η_3 ≤ s ≤ 2−η(3). For 4 ≤ d ≤ 11 all these n are good. The numbers η are not explicit. With a lower mass bound the answer is yes for all non-integer s.
- **N052, part (b):** not touched by Theorems Z and Y; settled for s = 1 and s = d−1, open for the integers 2 ≤ s ≤ d−2 as on the sheet.
- **N047, 1 ≤ s < d−1:** all integers 2 ≤ s ≤ d−2 and the same non-integer s. (A text on the integers has passed its hostile audit; its blind reconstruction is not finished.)
- Tolsa's Question 4.10 without a lower mass bound, also for n = d−1 (Proposition 6 is a partial answer).

Both problems stay partial.
