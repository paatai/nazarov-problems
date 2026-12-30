Curated by Paata Ivanisvili

# STATUS: paper/reflectionless-growth-small-order

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 07:57 PT: note on a later paper.** Dated note in Section 1.2 and in the list of open problems: Question 10.4 of Jaye and Nazarov is answered with yes for all d ≥ 3 and all s ∈ (1, d − 1), integer or not (`paper/reflectionless-growth-remaining-orders`, version 1.1, final); the strong form ε = s/2 is open. One reference added; no theorem and no proof changed. `main.tex` md5 71443630f49df35f8c859c98fef56d13 (before: da8e902574eec4a171e20f6a666fd010), `main.pdf` 14 pages.

**30 December 2026, 07:07 PT: note on a later paper.** Dated notes in Section 1.1 and at open problem (3): for s = d − 1 every nice reflectionless measure is a multiple of the Hausdorff measure on a hyperplane (`paper/reflectionless-codimension-one-growth`, version 1.0, draft of 30 December 2026). One reference added; no theorem and no proof changed. `main.tex` md5 da8e902574eec4a171e20f6a666fd010 (before: 9e9b121679086eb513880c4fb48b7bba), `main.pdf` 14 pages.

**30 December 2026, 04:49 PT: note on a later paper.** Dated note in Section 6: for s = 2 the answer to the question on all large radii is yes, and for s = 3 the exponent is 4/3 (`paper/reflectionless-growth-all-radii`, version 2.0, final). One reference added; no theorem and no proof changed. `main.tex` md5 9e9b121679086eb513880c4fb48b7bba (before: b70fa3347d46207be5a1b5e95bbe88c1), `main.pdf` 14 pages (before: 13).

"Growth of reflectionless measures for Riesz transforms of order at most three". Version 1.1, 30 December 2026, 00:00 PT (audited draft: version 1, 29 December 2026, 23:19 PT). Problem N055 (it stayed partial with this paper; solved since 30 December 2026, see the note above). No proof uses a computation.

| | |
|---|---|
| Pages | 13 (audited draft: 13), 12 references (10), `amsart` |
| `main.tex` | md5 `b70fa3347d46207be5a1b5e95bbe88c1` (audited draft: `9a40f4aea3ed7ae21f7f92042b357eea`) |
| `main.pdf` | md5 `ab69e8ff15397ccc4b17fbc953814f94` (changes with every build) |
| `AUDIT_paper_1.md` | md5 `4160bb998bea766968ea4118a923aa1a`; programs and outputs in `code_audit1/` (called `n055_AUDIT_paper_1_code/` in the report) |
| `AUDIT_paper_2.md` | md5 `bcab45a7315447e439d758a021913539`; it came without programs; its own tests are described in its Section 6 |

Build: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs: no errors, no warnings, no undefined references, no overfull boxes.

## Results

1. **Theorem 1.1** (1 < s ≤ 3, d > s): limsup R^{−2s/3}μ(B(0,R)) = ∞ for every nonzero nice reflectionless μ. New in the range 1 < s < d−1 for s = 2, and for s = 3 at the end point.
2. **Theorem 1.2** (1 < s ≤ 3, d > s): R^{−g}μ(B(0,R)) → ∞ for every g < 2s/(s+3); for s = 2 every g < 4/5, for s = 3 every g < 1. New for s = 2 and s = 3. Question 10.4 of Jaye and Nazarov stays open for these s, since 2s/(s+3) < s/2.
3. **Theorem 1.3**: the inequality ∬|U_r|²(dr/r)dν ≤ C∫|V|²dν without a term that contains the density.
4. **Remark 6.1**: the three theorems hold for all pairs (s,d) with the strict inequality (6.1), for example for s ≥ d−3 and for d ≤ 11. Both audits derived it again. The sheet N055 does not use it.

## Fixes of the two paper audits (merge of 30 December 2026)

Both audits found all statements and proofs VALID: no fatal and no major issue. No statement, no proof and no number of a theorem, lemma or equation was changed. The overlapping issues agree; where both reports give a text, the clearer one was taken.

| issue | class | place | what was done |
|---|---|---|---|
| A1.1 = A2.2 | minor | 1.3, sequences of radii | the non-existence for 1 < s < 4/3+η_d, d ≥ 3 is stated; for these s Theorems 1.1 and 1.2 are empty (text of audit 2) |
| A1.2 | minor | 1.3, all large radii | third range 3 < s < (5+√217)/6, d ≤ 11, of the companion paper added |
| A1.3 = A2.1 | minor | 1.3, the inequality | θ is defined as the density with respect to length (factor 2 in the formula of Tolsa and Verdera) |
| A1.4 | minor, credit | 1.3, the inequality; references | Tolsa's memoir, Theorems 1.3 and 19.1, cited as the closest earlier result (new [10]); in the merge the word "finite" was added and ℝ^d was corrected to ℝ² |
| A1.5 | cosmetic | 1.1 | independence of ψ: Part I, Section 3.3, cited, too |
| A1.6 | cosmetic, credit | 1.3, the method | Lemma 5.2 is a simple version of [2, Lemma 5.1] |
| A1.7 | cosmetic | heading 5.3 | PDF string warning removed |
| A1.8 | cosmetic | line 1 | "Curated by Paata Ivanisvili" as a comment |
| A1.9 = A2 optional 1 | cosmetic | Remark 6.1 | the example s = 4 holds for d ≤ 15, not only d ≤ 11; for strictness parts (c) and (d) of [6, Corollary 1.3] are cited |
| A2.3 | cosmetic | abstract | C depends also on the function that defines the density at a given scale |
| A2.4 | cosmetic | 1.3, the inequality | reference for the positivity added |
| A2.5 | cosmetic | open problem (3) | Tolsa's question assumes a bounded Riesz transform, too |
| A2.6 | cosmetic | sheet N055, step 4 | the outline now follows Lemma 4.2 of the paper |

Optional items:

| item | decision |
|---|---|
| A1 O1 = A2 optional 2: Ahlfors–David regular case of open problem (3) | done, one sentence; new reference [5] (`paper/flat-reflectionless-measures`, Theorem 1) |
| A1 O2: continuous cut-off in Section 3.2 | not done; only one report asks for it, and the proof is correct as it stands |
| A1 O3: range of s and d in open problem (2) | not done; only one report asks for it |

## Sources and earlier checks

| source | md5 | used in |
|---|---|---|
| `targets/riesz-s2-sequence/blind_reconstruction_S2.md` | fa1e6eb9be38c51a6f76c3971f185c69 | Sections 2 to 5 |
| `targets/riesz-s2-sequence/constructor_S2.md` | 5ae62542b3a670281adf2bc61db33be4 | idea of Lemma 4.2, Remark 6.2 |
| hostile audit of the constructor's text | 22124ee17dbe71e9844bf7eb03d5967d | VALID; its fixes are in Section 1.3 and Theorem 1.1 |
| second reader of Theorem 1.2, `n055_additionB_second_reader.md` | f466526cf98a4e695accee6a1f935964 | VALID; remarks carried out in Lemma 5.1, Sections 5.3 and 1.3 |

Three passages were new in the paper and had no earlier check: the short proof of Lemma 4.2, Remark 6.1, and the form of the argument in Section 3.2. Both paper auditors derived them again: VALID. Remark 6.2 quotes a second proof without giving it, and it is not used; both auditors call it plausible.

## Tests (no proof depends on them)

- `code/check_formula_3_7.py`: Lemma 3.6 against quadrature, 12 cases, d = 3 to 6, l = 0 to 3; largest relative error 3·10⁻¹³.
- `code/check_multipliers.py`: 0 < A < π, (3.14) and (3.16) for 1 < s ≤ 3 (14432 cases), and 0 < A < π for 20 pairs with s > 3 (Remark 6.1); no violation.
- `code_audit1/`: `a1.py` (output `o1.txt`) Lemma 3.6 for radial densities in ℝ³; `a2.py`, `a2f.py` (`o2.txt`) Lemma 3.7 in 10350 cases and the lower bound for m_0; `a3.py` (`o3.txt`) Remark 6.1 for eight pairs that satisfy (6.1) and for two pairs that do not.
- Merge: the difference of the two sides of (6.1) for s = 4 is 0.018 for d = 15 and −0.012 for d = 16.

## Literature

Opened during the writing or in the audits: arXiv:1507.08329v1, arXiv:1409.8556v1, arXiv:2607.16457 (Section 4 with Question 4.10), arXiv:2609.32179, arXiv:1408.6979 (Theorems 1.3 and 19.1), Tolsa and Verdera (Theorem 2), and the companion papers. Not opened: Stein's book; the Fourier formula was checked through Lemma 3.6. The web search of 29 December 2026 for growth theorems of order 2 found nothing; it was not exhaustive.
