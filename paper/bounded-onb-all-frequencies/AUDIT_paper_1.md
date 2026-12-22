Curated by Paata Ivanisvili

# Paper audit 1: `paper/bounded-onb-all-frequencies`

- Paper: "Bounded orthonormal bases for exponential sums with arbitrary frequencies", 16 pages.
- Audited file: `main.tex`, md5 bac6b093a9312d2828c2e441cb6aaf4f (22 December 2026, 01:06 PT).
- State of this report: FIRST VERSION, 01:36 PT. The mathematics is checked completely. Literature searches and an optional addition are still running.

## 1. Verdict (first version)

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 1 (credit), MINOR 7. Every numbered statement is correct as printed, and every proof is complete. The fixes concern credit and wording only.

## 2. Statement by statement

Every step was derived again by hand. "Once" and "new" refer to the table and the list in STATUS.md (checked only once in the target, or proof new in the paper).

| Statement | Status before | Result of this audit |
|---|---|---|
| Theorem 1, Section 6 | twice | correct, complete |
| Theorem 2, Sections 3 and 4 | twice | correct, complete |
| Theorem 3(a) | twice | correct, complete |
| Theorem 3(b) with exponent 1/2, Proposition 2.6 | once | **proof complete and correct** |
| Theorem 4(a) | twice | correct, complete |
| Theorem 4(b) with exponent 1/2 | once | **proof complete and correct** |
| Corollary 5 | twice | correct, complete |
| Lemmas 2.1, 2.2 (Haar matrices) | twice | correct; the constant 8 holds, $(4\sqrt2+2)A<8A$ |
| Lemmas 2.3, 2.4, 2.5 | once (RA, recorder) | **proofs complete and correct** |
| Remark 2.7 (order in $B$) | short version new | **correct** |
| Remark 2.8 (Gram matrices) | new | **correct** |
| Propositions 3.1, 3.2 | twice | correct, complete |
| Remark 4.1 ($J^\varepsilon$ is necessary) | proof new | **proof complete and correct** |
| Remark 4.2 (long gaps are not enough) | once | **proof complete and correct** |
| Lemmas 5.1, 5.2 | combination new | **proofs complete and correct** |

## 3. Issues

See `code_audit1/fixes.diff` (all replacements together; applies with `patch -p1`, compiles without warnings, 17 pages).

1. **MAJOR (credit).** Section 1.4 does not mention the literature on uniformly bounded orthonormal bases of finite-dimensional function spaces: Rudin's problem, Bourgain (1985, 2016), Shiffman (2015), Marzo and Ortega-Cerdà (2015), and three preprints of October to December 2026. Theorem 3 is a general existence theorem for exactly such bases.
2. MINOR. The older paper [P] treats *two* clusters of which one has bounded size, not several clusters "of which all but one have bounded size".
3. MINOR. The replacement of a Riesz measure by point masses (Proposition 3.2) is a standard method (Yulmukhametov 1985; Lyubarskii and Malinnikova 2001) and has no credit.
4. MINOR. There is only one arXiv version of the source, so "the first arXiv version" is misleading.
5. MINOR. "[BP, Theorem 3]" is the numbering of the authors' preprint, not of the journal.
6. MINOR. The convention on the letters $c$, $C$ is stated for Section 2 only.
7. MINOR. (S3) is Jensen's formula and should be called so.
8. MINOR. In Section 4 the letter $m_j$ denotes both the multipliers and the multiplicities of Remark 4.2.

(Details, exact texts and the list of sources opened follow in the final version.)
