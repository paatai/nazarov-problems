Curated by Paata Ivanisvili

# Blind reconstruction B (negative part): local Tb without buffer, 1/p + 1/q > d/(d-1)

Version 0, 22 December 2026, 01:36 PT. Work in progress; no claim is proved or refuted yet.

| Claim | Status | Level |
|---|---|---|
| A (p, q in (1,2)) | open, in work | 1 so far |
| B (all exponents) | open | – |
| C (all cubes) | open | – |
| D (truncations, positive range) | open | – |

## Disclosure (contamination before this task)
Earlier today (21 December 2026, about 23:50 PT), while recording problems N051 and N052, I opened `targets/local-tb-unbuffered/AUDIT.md` as a model for the format (the version of 23:43 PT, read completely), and a search across all targets showed me the errata section of `constructor_A.md` of this target. I had also read the entries of N049 in `PROGRESS.md` and in the index. So before this task I knew:
- the positive range (d <= 2: all exponents; d >= 3: 1/p + 1/q <= d/(d-1)) and the route of the positive proof: a cut-off that is constant where b_Q is concentrated (a product of functions of one variable, constant on slabs), which makes the test functions buffered, then Theorem 2.10 of the source; for truncations, Theorem 2.13 of the source;
- that this route cannot be extended to 1/p + 1/q > d/(d-1) (called there "a limit of the method, not a counterexample");
- one example of a rank-one kernel concerning the remark after "Lemma 1".
Nothing about the negative part (Claims A–C) was in these texts. Side question D is affected: its positive statement was described there. I do not use any of this without proof.
