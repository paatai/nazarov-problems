Curated by Paata Ivanisvili

# STATUS: paper/reflectionless-first-variation

Status: draft 1, before the paper audits

- **Title:** The first variation of the support of a reflectionless measure. **Pages:** 17, 17 references, `amsart`. **Date:** 22 December 2026, 09:42 PT.
- **Problems:** N051 and N052(b); both stay partial. The case 2 ≤ n ≤ d−2 stays open in general; the paper says so in the abstract and in Sections 1.1 and 1.8.
- **Target:** `targets/reflectionless-positive-pairs/` (record of 22 December 2026, 09:10 PT: VERIFIED, partial).

## Files

| File | md5 |
|---|---|
| `main.tex` (812 lines) | 68fc8b58a04b61cd1a7a74d637ae833b |
| `main.pdf` (17 pages) | 19d4992fec9153dc53c73cb17d57a24d |
| source: `constructor_A.md` | a5387290b5be1f99da2ec438b918231d |
| source: `audit_hostile_A.md` | 0f11c69a4ea31febcb6c36446683a578 |
| source: `blind_reconstruction_A.md` | 5d14bcd0afaab0a23fb99d66df663214 |
| source: `AUDIT.md` | 262992bf819e5477cd73350be8317e9c |
| quoted: `paper/flat-reflectionless-measures/main.tex` = [Flat] | 78e1248686ea3304008118bb7c45750e |
| quoted: `paper/reflectionless-higher-codimension/main.tex` = [HC] | 6c44dd35d8df12f56497da89d95ffb22 |
| quoted: `paper/riesz-square-function/main.tex` = [RSF] | b8ca2dae8913cc8caa06d9163398a2be |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, warnings, undefined references, overfull or underfull boxes. No git command that writes was run. **No proof uses a computation, so there is no program folder.**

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

## What is new against the checked reports (please check first)

1. **Section 5, proof of Theorem 2, is a merge of the two proofs.** From the blind reconstruction: the reduction (5.1), the blow-up at a typical point of |δV| on S, the class 𝒳 with S(ν) = supp λ, and the stationary weight from the bounded truncated transforms (Lemma 5.4). From the constructor: the average at one scale (Lemma 5.2), the second blow-up at a Lebesgue point (Lemma 5.3), and the flows (Section 5.5). So Stiemke's lemma, the lemma on touching balls and the averages over many scales are not needed. All pieces were checked before, the junctions were not.
2. **Section 8.1, Step 3:** the multipliers of all degrees l ≠ 1 at all τ are computed as in [RSF, Lemma 3.1], with (3.3) there; the reports do this only for τ = 0 (constructor) or in another way (blind). Only τ = 0 is used.
3. Lemma 7.1 (iii) gives the potential of the cross-section up to an affine function, which is enough here.

## Statements with one check only so far (hostile audit), printed with complete proofs

- the list (1.6) of the pairs in Theorem 5 (Section 7.3);
- Remark 6.2 (polyhedra) and Remark 6.3 (one minimal component; minimal cones).

They are on the sheets already.

## Other points for a referee

- Section 3: the cancellation of the mixed terms in (3.4), the sign in (3.2), and the boundary term as s₁ → 0, which uses f ≤ Λs on G.
- Section 3.2: V lives on G only, but D contains all of μ.
- For good pairs the examples in Remarks 6.1 and 6.2 follow from [HC, Theorem 3(iii)]; the text says this after Corollary 3.
- Numbers of theorems and formulas in [Flat], [HC], [RSF] were compared with compiled copies of the versions above.
- Sources opened by the writer: arXiv:2501.13869 (Theorem 1.1, for the new sentence on Engelstein and Guillén-Mola), arXiv:2010.08723 (introduction). Data of Allard 1972, De Masi 2021 and Federer 1970 compared with Crossref (for Federer it gives the pages 767–772; the paper prints 767–771). The other entries are copied from [HC] and [Flat].

## Numerical check of the writer (evidence only, not in the folder)

Formula (8.3) against direct quadrature of the kernel (1.8): (s,d) = (2,4), (2.5,4), (3,7), l = 0, 2, 3, three choices of (τ,α,β); agreement up to 1·10⁻⁶. The checks of (3.4) and of the monotonicity formula are in the folders `code_*` of the target.

## Not in the paper

The addition to Theorem 6 for nonnegative densities (s ≥ 2), the version of Theorem 1(a) with a first variation that is finite in a weighted sense, the improved lower bound u ≥ ℓ−C(1+|y|)^{1−δ} for good pairs, and identity (9.1) for cones: one check only (`AUDIT.md`, items 3–6). The larger range of pairs with other positive kernels: it does not apply at a fixed point (Section 1.5).

## After acceptance

Sheets N051 and N052: add this paper to the list of papers. The sentences in `paper/reflectionless-higher-codimension`, end of Section 1.7 and Section 8, stay true; Theorems 1, 2, 5 and 6 here give partial answers.
