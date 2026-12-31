Curated by Paata Ivanisvili

# INTEGRATION — `riesz-reflectionless-middle-range`, 30 December 2026

Stage 1 (text R10) below is unchanged. Stage 2 (text R11, all 1 < s ≤ 7/5) follows at the end and replaces the lists of the settled and of the open s. Stage 3 (texts R12 and R13, all 1 < s ≤ 1.471) follows after it and replaces them again.

# Stage 1 (text R10)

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

---

# Stage 2 (text R11), 30 December 2026

## (a) Problems and labels

| Problem | Label | What changes on the sheet |
|---|---|---|
| N052 | partial, unchanged | Theorem VI is now stated for 4/3 < s < 7/5 + ε₀; with Theorem I the answer to (a) is yes for d = 3 and all 1 < s ≤ 7/5. Outline of the proof, list of the open s, audit records, papers |
| N047 | partial, unchanged | the fifth Theorem is now stated for 1 < s < 7/5 + ε₀; with the case s = 1 the maximum principle holds in ℝ³ for all 1 ≤ s ≤ 7/5. List of the open s, papers |
| N055 | solved, unchanged | one sentence in the list of the s without nonzero reflectionless measures |

**Settled for d = 3 now:** 1 < s < 7/5 + ε₀; 2 − η(3) < s < 2. **Open for d = 3:** 7/5 + ε₀ ≤ s ≤ 2 − η(3). The numbers ε₀, η(3) > 0 are not explicit. For d ≥ 4 nothing changes.

The texts for `problems.yaml` are in the package: `yaml/yaml_fields_2.json`, program `yaml/apply_fields.py` with `--file yaml_fields_2.json`. The other records are in `records/` (files with the ending `_2`). In the final paper `reflectionless-cubic-identity` the third dated note in Section 1.6 is extended from the s near 7/5 to all 1 < s < 7/5 + ε₀; new `main.tex`, `main.pdf`, STATUS.md and REVISIONS.md, no theorem changed. Four other final papers whose text lists the open s get a dated note in their STATUS.md only.

## (b) The paper

`paper/reflectionless-middle-range`, draft 1, two paper audits pending. What differs from the audited texts is listed in its STATUS.md and in `AUDIT.md`, Part II. The auditors should begin with the conditions (4.5) and (5.5), which were formulated by the integrator, and with the two proofs that use them (Lemma 4.9, Proposition 5.7).

## (c) What the integrator checked as a third reader

The text and both reports were read completely. All three rigorous programs were run again completely, with the same numbers and 0 failures. The program of the constructor was corrected in one place (Fix 1 of the audit) for the paper and run once more. The identity behind Proposition 5.7 was tested with 80 digits, and the matrix was computed directly from the formula of the paper at random points (p,s).

## (d) Open points

1. Two paper audits.
2. Texts R12 (up to s = 1.45; delivered at 13:11 PT) and R13 (up to s = 1.471; 13:35 PT) have no hostile audit and no blind reconstruction yet. They use the same kernel and the same reduction, with other numbers, and another kind of certificate (one integral over a half-plane is positive, in place of a matrix that is positive at every point). If they pass, they can be new sections of the paper. Sections 2 to 5 of the paper would stay as they are: the numbers of both texts satisfy (4.1), (4.4) and (4.5), and Proposition 5.7 has the form that R12 needs. R13 adds further terms to the identity; they would be treated in the new section. (Compared by the integrator; the proofs in R12 and R13 were not checked.)
3. By-product of the hostile audit: ε₀ = 0.001 is possible (one program); see `AUDIT.md`, Part II. It is mentioned in the paper, Section 6.4, and not on the sheets.

---

# Stage 3 (texts R12 and R13), 30 December 2026

## (a) Problems and labels

| Problem | Label | What changes on the sheet |
|---|---|---|
| N052 | partial, unchanged | Theorem VI is now stated for 4/3 < s < 1.471 + ε₀, d = 3; outline of the new step; list of the open s, audit record |
| N047 | partial, unchanged | the fifth Theorem is now stated for 1 < s < 1.471 + ε₀, d = 3; list of the open s |
| N055 | solved, unchanged | two sentences |

**Settled for d = 3 now:** 1 < s < 1.471 + ε₀, and ε₀ = 0.0005 is possible; 2 − η(3) < s < 2. **Open for d = 3:** 1.471 + ε₀ ≤ s ≤ 2 − η(3). For d ≥ 4 see `targets/riesz-reflectionless-all-dimensions`.

## (b) Deviations from the audited texts

The six fixes of the hostile audit are carried out in `constructor_R_NR3_v2.md` and `constructor_R_NR4_v2.md`; the audited versions are kept. The sheets say that ε₀ = 0.0005 is possible; this is the blind reader's version of the theorem, and the auditor's by-product contains it. The larger range s < 1.477 (the auditor's analysis, two programs) is mentioned in `AUDIT.md` only.

## (c) What the integrator checked as a third reader

Both texts and both reports were read completely, and all three programs were run again, see `AUDIT.md`, Part III. The numbers of both texts satisfy the conditions (4.1), (4.4), (4.5) of the paper `reflectionless-middle-range`, and Proposition 5.7 of that paper has the form that R12 needs.

## (d) Open point

The part 7/5 < s ≤ 1.471 is not in a paper yet.
