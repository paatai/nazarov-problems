Curated by Paata Ivanisvili

# INTEGRATION — `riesz-reflectionless-all-dimensions` (text H), 30 December 2026

## (a) Problems and labels

| Problem | Label | What is new on the sheet |
|---|---|---|
| N052 | partial, unchanged | Theorem VII: in every dimension d ≥ 3 no nonzero reflectionless measure with μ(B(x,r)) ≤ r^s for 1 < s < 1.3712 + η′_d; a summary which s are settled for which d; outline of the proof; credits (one new reference, Schoenberg 1942); the list of the open s; audit record |
| N047 | partial, unchanged | sixth Theorem: the maximum principle for the same d and s, by the proof of the first Theorem; round m-spheres for these s; the list of the open s |
| N055 | solved, unchanged | three sentences that list the s without nonzero reflectionless measures |

N041, N045, N050 and N051 do not list the ranges of s in part (a) of N052, so they are not changed.

**Settled now, for non-integer 1 < s < d − 1.** Every d ≥ 3: 1 < s < 1.3712 + η′_d and d − 1 − η(d) < s < d − 1. d = 3 in addition: 1.3712 ≤ s < 1.471 + ε₀ (ε₀ = 0.0005 is possible; Part III of `riesz-reflectionless-middle-range`, published together with this text). d ≥ 4 in addition: n < s < n + η(n,d) for the integers 2 ≤ n ≤ d − 2 with the condition on (n,d) (for d ≤ 11 all of them). **Open:** d = 3: 1.471 + ε₀ ≤ s ≤ 2 − η(3); d ≥ 4: all other non-integer s with 1.3712 + η′_d ≤ s ≤ d − 1 − η(d). The numbers η′_d, η(d), η(n,d) are positive and not computed; some of the open intervals might be empty, but this is not known.

## (b) Deviations from the audited text

1. Theorem R′ has its own complete text for every d ≥ 3, `theorem_R_prime_all_d.md` (fix 1 of the hostile audit). The estimates of the auditor were followed line by line; the notation is his, and the text says where each case is used.
2. The other fixes are carried out in `constructor_H_v2.md`; the audited version is kept unchanged.
3. The sheets state the result for 1 < s < 1.3712 + η′_d. The part beyond 1.3712 follows from the openness of the set of good s (`paper/reflectionless-cubic-identity`, end of the proof of Theorem 1); the auditor names it (issue 8), and the blind reader did not get it.

## (c) What the integrator checked as a third reader

Text H, both reports, Theorem R and its application were read completely. The bounds of condition (M) for the kernel were recomputed in all cases for every d ≥ 3 and tested numerically (`code_integrator_H/`). The certified programs were run: see `AUDIT.md`. The md5 values of all files of the delivery note agree.

## (d) Open points

1. No paper yet. The proof is complete in the folder: `constructor_H_v2.md`, `theorem_R_prime_all_d.md`, and Sections 1 to 5 of `reduction_R9_S3.md` in `targets/riesz-reflectionless-middle-range`.
2. Final papers whose text lists the open s for d ≥ 4 are not changed. Dated notes for their STATUS.md are prepared in the package (block NOTES).
3. Text H2 (every d ≥ 3, up to s = 1.4012) is in the checks. It is not a part of this record.
