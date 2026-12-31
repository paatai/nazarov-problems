Curated by Paata Ivanisvili

# INTEGRATION — `riesz-reflectionless-all-dimensions` (text H; stage 2: text H2), 30 December 2026

Stage 1 (text H) below is unchanged. Stage 2 follows at the end and replaces the lists of the settled and of the open s.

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

1. Paper: `paper/reflectionless-every-dimension` (version 1.0, 30 December 2026, final after two independent paper audits). The proof is also complete in the folder: `constructor_H_v2.md`, `theorem_R_prime_all_d.md`, and Sections 1 to 5 of `reduction_R9_S3.md` in `targets/riesz-reflectionless-middle-range`.
2. Final papers whose text lists the open s for d ≥ 4 are not changed. Dated notes for their STATUS.md are prepared in the package (block NOTES).
3. Text H2 (every d ≥ 3, up to s = 1.4012) is in the checks. It is not a part of this record.

---

# Stage 2 (text H2), 30 December 2026

## (a) Problems and labels

| Problem | Label | What changes on the sheet |
|---|---|---|
| N052 | partial, unchanged | Theorem VII, its comment and the summary now with 1.4012 in place of 1.3712; new item (4) in the outline of the proof; list of the open s; audit record |
| N047 | partial, unchanged | sixth Theorem now with 1.4012 in place of 1.3712; round m-spheres; list of the open s; audit record |
| N055 | solved, unchanged | two sentences on the s without nonzero reflectionless measures |

**Settled now, for non-integer 1 < s < d − 1.** Every d ≥ 3: 1 < s < 1.4012 + η′_d and d − 1 − η(d) < s < d − 1. d = 3 in addition: 1.4012 ≤ s < 1.471 + ε₀. d ≥ 4 in addition: n < s < n + η(n,d) for the integers 2 ≤ n ≤ d − 2 with the condition on (n,d). **Open:** d = 3: 1.471 + ε₀ ≤ s ≤ 2 − η(3); d ≥ 4: all other non-integer s with 1.4012 + η′_d ≤ s ≤ d − 1 − η(d).

## (b) Deviations from the audited text

All six issues of the hostile audit are carried out in `constructor_H2_v2.md`; the audited version is kept unchanged. Two sentences in Section 1 were added by the integrator: how Theorem R is applied to the sum of the terms. They repeat what the auditor says in Step 1 of his report.

## (c) What the integrator checked as a third reader

Text H2 and both reports were read completely. The identity that turns the new kernel into the new part of the quadratic form, its degree, and the values of the exponents in (1.3) were recomputed. The program of the blind reader was run completely, see `AUDIT.md`, Part II. The md5 values of all files of the delivery note agree.

## (d) Open points

1. Done: paper for texts H and H2, `paper/reflectionless-every-dimension` (version 1.0, 30 December 2026, final after two independent paper audits).
2. The written form of the reduction for every d ≥ 3 (`theorem_R_prime_all_d.md`) needs a second reader. (Done for the version in Sections 2 to 4 of the paper: both paper auditors read it line by line.)
3. The constructor works on larger s.
