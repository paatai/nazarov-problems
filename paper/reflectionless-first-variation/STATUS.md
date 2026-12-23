Curated by Paata Ivanisvili

# STATUS: paper/reflectionless-first-variation

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Title:** The first variation of the support of a reflectionless measure. **Pages:** 17, 18 references, `amsart`. **Final version:** 22 December 2026, 10:54 PT.
- **Problems:** N051 and N052(b); both stay partial. The case 2 ≤ n ≤ d−2 stays open in general; the paper says so in the abstract and in Sections 1.1 and 1.8.
- **Target:** `targets/reflectionless-positive-pairs/` (record of 22 December 2026, 09:10 PT: VERIFIED, partial).

## Files

| File | md5 |
|---|---|
| `main.tex` (815 lines) | ae4b8d7fecfbdf557574dd85ef3f0c55 |
| `main.pdf` (17 pages) | d7602730c826beec4c2d7005312dc50c |
| `AUDIT_paper_1.md` (0 FATAL, 0 MAJOR, 8 MINOR) | 540fecbbf9c768ed182a9107a63ef146 |
| `AUDIT_paper_2.md` (0 FATAL, 0 MAJOR, 6 MINOR) | ec23cd16c38c80c460915b4554f0e6dc |
| draft 1, the audited version of `main.tex` | 68fc8b58a04b61cd1a7a74d637ae833b |
| source: `constructor_A.md` | a5387290b5be1f99da2ec438b918231d |
| source: `audit_hostile_A.md` | 0f11c69a4ea31febcb6c36446683a578 |
| source: `blind_reconstruction_A.md` | 5d14bcd0afaab0a23fb99d66df663214 |
| source: `AUDIT.md` | 262992bf819e5477cd73350be8317e9c (with the dated update of 22 December 2026, 23:18 PT: 3dc8a4e8aa383acf783c987ee8c7a0cb) |
| quoted: `paper/flat-reflectionless-measures/main.tex` = [Flat] | 78e1248686ea3304008118bb7c45750e |
| quoted: `paper/reflectionless-higher-codimension/main.tex` = [HC] | 6c44dd35d8df12f56497da89d95ffb22 |
| quoted: `paper/riesz-square-function/main.tex` = [RSF] | b8ca2dae8913cc8caa06d9163398a2be |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, warnings, undefined references, overfull or underfull boxes. No git command that writes was run. **No proof uses a computation, so there is no program folder** (`code_audit1/` contains checks of auditor 1; they are evidence only).

## Merge of the two audits (auditor 2)

No theorem, constant or step of a proof was changed. All 14 findings (one is common to both audits) are applied:
- *Audit 1:* the bound for ∫_{B(x,r)}|x−y|^(1−n)dμ in (2.1); normalization of the Hausdorff measure; notation E_μ; Corollary 4 is also empty if all measures are flat; the L² bound in Tolsa's definition; non-integer dimensions, with the new reference [PT15]; "n-dimensional" polyhedra in the abstract.
- *Audit 2:* reference for the scaling in Lemma 5.1(ii); reason for 0 ∈ S(ν) in Lemma 5.1(i); two missing reasons in Remark 6.2; notation of the kernel of [RSF]; the sentence on Theorem 1(c).
- *Both audits:* the bounds of the weight in Lemma 5.4.

*Deviations from the wording of the audits (these sentences were read only by the merger):*
1. Lemma 5.4: one sentence for the proposals of both audits.
2. Section 1.1, non-integer s: the text of audit 1 could be read as if the L² bound were a separate case. It now says that Prat and Tolsa assume this bound, that Jaye and Nazarov ask about measures with μ(B(x,r)) ≤ Cr^s, and "among the known cases". The next sentence says "The interest of the question for integers s".
3. [PT15] without an issue number: Crossref has none.

*Not applied:* `code_audit1/optional_stationary.diff` (Theorem 1(a) without the assumption that u is constant on G; Theorem 1(d) with a lower limit smaller than c_*; one sentence in Remark 6.1). It is a stronger statement and not a fix. Auditor 2 has read its proofs line by line: complete and correct. So it has one proof and one independent check. The same change for the final text: `code_audit2/optional_stationary_on_final.diff` (md5 fe2e9e1a06d5011359d8338de89c4b05; `patch -p1`; 18 pages, no warnings). The sheets N051 (Theorem 6(i), (ii)) and N052 (Theorem 5(i), (ii)) could then be strengthened, too.

## Deviation from the order: the main result

The order names as main result that every (d−1)-AD-regular reflectionless measure on ℝ^d is flat, without the L² bound. This is Theorem 1 of the final paper `paper/flat-reflectionless-measures`; it belongs to `targets/constant-potential-flat`, not to this target. It is quoted here in Section 1.1 as known, with the two questions that it answers, and it is not claimed again. The paper contains the statements of this target. Therefore also the other folder name.

## Theorems and sources

| Paper | Record (`AUDIT.md` of the target) | Sheet | Printed proof |
|---|---|---|---|
| Theorem 1 (a)–(d) | Theorem 3 (a)–(d) | N051 Theorem 6 (i), (ii); N052 Theorem 5 | (a), (b): constructor, 6.2, 6.3, with E3; (c), (d): both; compactness (Lemma 2.2): blind, Lemma 4.1 |
| Theorem 2 | Theorem 4 | N051 Theorem 6 (iii) | merged from both, see below |
| Corollary 3 | Corollary 5 | N051 Theorem 6 (iv) | both |
| Corollary 4 | remark after Corollary 5 | N051, after Theorem 6 | both |
| Theorem 5 | Theorem 2 | N051 Theorem 7 | constructor, Section 5; end as in the blind reconstruction |
| Theorem 6 | Theorem 1, with erratum E1 | N051, "What remains open" | rewritten, see below |
| Theorem 7 | Proposition 6 | – | both |

Fixes of the hostile audit: F1 (real densities; the text after Theorem 6 says so twice), F2 (the withdrawn remark is not used), F3 (Remark 3.2). Credit from the blind reconstruction (De Masi) in Section 1.6.

## What is new against the checked reports

1. **Section 5, proof of Theorem 2, is a merge of the two proofs.** From the blind reconstruction: the reduction (5.1), the blow-up at a typical point of |δV| on S, the class 𝒳 with S(ν) = supp λ, and the stationary weight from the bounded truncated transforms (Lemma 5.4). From the constructor: the average at one scale (Lemma 5.2), the second blow-up at a Lebesgue point (Lemma 5.3), and the flows (Section 5.5). So Stiemke's lemma, the lemma on touching balls and the averages over many scales are not needed. All pieces were checked before, the junctions by both paper audits.
2. **Section 8.1, Step 3:** the multipliers of all degrees l ≠ 1 at all τ are computed as in [RSF, Lemma 3.1], with (3.3) there; the reports do this only for τ = 0 (constructor) or in another way (blind). Only τ = 0 is used.
3. Lemma 7.1 (iii) gives the potential of the cross-section up to an affine function, which is enough here.

## Statements with at most one check before the paper audits

List (1.6) in Section 7.3, Remarks 6.2 and 6.3, the junctions of the two proofs in Section 5, all τ in Step 3 of Section 8.1, and Lemma 7.1(iii): complete and correct according to both paper audits (audit 2: Remark 6.2 with the two added reasons). The list and the two remarks had passed the hostile audit of the target before.

## Not in the paper

The addition to Theorem 6 for nonnegative densities (s ≥ 2), the version of Theorem 1(a) with a first variation that is finite in a weighted sense, the improved lower bound u ≥ ℓ−C(1+|y|)^{1−δ} for good pairs, and identity (9.1) for cones: one check only (`AUDIT.md`, items 3–6). The larger range of pairs with other positive kernels: it does not apply at a fixed point (Section 1.5).

## Links

Sheets N051 and N052 link this paper. The sentences in `paper/reflectionless-higher-codimension`, end of Section 1.7 and Section 8, stay true; Theorems 1, 2, 5 and 6 here give partial answers.
