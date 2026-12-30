Curated by Paata Ivanisvili

# INTEGRATION — `riesz-reflectionless-middle-range`, stage 1 (text R10), 30 December 2026

## (a) Problems and labels

| Problem | Label | What is new on the sheet |
|---|---|---|
| N052 | partial, unchanged | Theorem VI: d = 3, abs(s − 7/5) < ε₀, no nonzero reflectionless measure with μ(B(x,r)) ≤ r^s; outline of the proof; credits; the list of the open s; bibliography (five entries) |
| N047 | partial, unchanged | fifth Theorem: the maximum principle for d = 3, abs(s − 7/5) < ε₀; the list of the open s; round 3-spheres for these s in (F) |
| N055 | solved, unchanged | two sentences that list the s for which there is no nonzero reflectionless measure |

N041 and N045 do not mention the range of s for d = 3 (both are settled for d = 3 by other results), so they are not changed.

**Exactly settled for d = 3 now** (question (a) of N052, and N047 for non-integer s): 1 < s < 4/3 + η₃; abs(s − 7/5) < ε₀; 2 − η(3) < s < 2. **Open for d = 3:** 4/3 + η₃ ≤ s ≤ 7/5 − ε₀ and 7/5 + ε₀ ≤ s ≤ 2 − η(3). The numbers η₃, ε₀, η(3) > 0 are not explicit; each of the two intervals might be empty, but this is not known.

The texts for `problems.yaml` (fields `our_status`, `short_title`, two keywords for N052 and N047) are in the package: `yaml/yaml_fields_1.json`, program `yaml/apply_fields.py`. The lines for `catalog/openness/B_riesz.md`, `LOG.md`, `PROGRESS.md`, `STATE.md` are in `records/`.

## (b) Deviations from the audited text

1. The sheets describe the kernel by its parts and not with the notation of the text; they state the result for abs(s − 7/5) < ε₀ only, as proved.
2. `reduction_R9_S3.md` is given in the corrected version (Fix 1 of the audit). Section 8 of the working file is left out: it was added after the audit and was not checked.
3. The hypothesis e + j₀ < s + 1, which the blind reader missed in his statement, follows in the text from (H2); see `AUDIT.md`.

## (c) What the integrator checked as a third reader

Both texts and all three reports were read completely. The logic of Theorem R, the exact square (3.4) and the count of the exponents were followed by hand; no gap was found. The two facts that are quoted from `paper/reflectionless-cubic-identity` were compared with the paper. The rigorous programs of the auditor (4 minutes) and of the blind reader (2 minutes) were run again: 0 failures, the same numbers of boxes.

## (d) Open points

1. No paper yet. Stage 2: text R11 (all 1 < s ≤ 7/5 in ℝ³) in place of the neighbourhood of 7/5, then a paper with complete proofs, two paper audits, and dated notes in the older papers that list the open s.
2. The log of the group (`LOG_common.md`) and its search programs stay in the shared folder for the time being.
