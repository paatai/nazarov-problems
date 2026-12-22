Curated by Paata Ivanisvili

# STATUS — paper/bang-degree

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

Version 1.0, 22 December 2026, 04:17 PT. "On the Bang degree of smooth functions: polynomials, arithmetic operations and changes of variable". 18 pages, 20 references, `amsart`. Problems N143, N144, N145; targets `targets/bang-degree`, `targets/bang-degree-2`; source: Nazarov, Sodin, Volberg, Math. Scand. 95 (2004), 59–79, Section 1, p. 63.

| File | md5 |
|---|---|
| `main.tex` (785 lines) | `d3a76e9787cffc6e2a512883d889ff0b` |
| `main.pdf` (18 pages) | `ddf4f29f8646b72dcf64652c0284dffd` |
| `AUDIT_paper_1.md` (0 fatal, 0 major, 5 minor; final version of 04:14 PT) | `aabcfd215d2a65bf0594daa7c43191a6` |
| `code_audit1/fixes.diff` | `cae4be8009940822e2bdbb5f481eda96` |
| `code_audit1/optional_1.diff` (in the paper) | `4cd9024f1ddf1c4657b191705bc69c9e` |
| `code_audit1/optional_2.diff` (in the paper) | `5f35e06c809c8a0238587ee8eafe26d6` |
| `AUDIT_paper_2.md` (0 fatal, 0 major, 11 minor) | `08020982a8f780630e689fff04d1a1f3` |
| `code_audit2/fixes.diff` | `e7c7311a8e8003268bce9d8020b7d484` |
| `code_audit2/optional.diff` (**not** in the paper, contained in the stronger Theorem 1.2) | `d41918dc58765c47e875c8de9bceba8b` |
| `SECOND_CHECK_optional.md` (VALID) | `6ab74db85f6629c7cecacecd7a019eb5` |
| `REVISIONS.md` | `e7f117c1404b8bd542b265a1d346d9f5` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The list of all changes is in `REVISIONS.md`. The audited draft 1 has md5 `25cb1e3b4424744bcee4ff489ff06f37`.

## Deviations from the audits

None in substance. Where both audits treat the same point, the texts were merged (abstract, Rainer's results, quotients). Audit 2, issue 3 ("Theorem 1.2 is Theorem B of the source for regular weights") has no object any more, because Theorem 1.2 now holds for all weights. The abstract is shorter than in both patches (1890 characters).

## How often the statements were checked

BD = `targets/bang-degree`, BD2 = `targets/bang-degree-2`. "Both" = hostile audit and blind reconstruction of the target. Every statement except the lines marked with (*) was also read line by line in both paper audits.

| In the paper | Source | Checks |
|---|---|---|
| Theorem 1.1 (zeros), Lemmas 3.4, 3.5 | end-point case: BD2, Lemmas 1, 2 and Theorem 2; interior maximum: sheet N143 | end-point case: both. Interior maximum: author, second reader with an own proof (`catalog/recheck/second_check_N143_repair.md`), both paper audits |
| (*) Lemmas 3.1, 3.2 with the parameter t | audit 1, `optional_1.diff` | proof of auditor 1, checked line by line by the writer. The case t = 0: BD2, both, and both paper audits |
| Proposition 3.3 | BD2, Theorem 1 | both |
| (*) **Theorem 1.2** (inequality of Remez type for all weights, exponent 𝔫_f+1, constant 200) | audit 1, `optional_1.diff` | proof of auditor 1, checked line by line by the writer. For I = [0,1] there are two further independent proofs of a bound for all weights with an absolute constant: by the writer (same exponent, constant 128e) and by auditor 2 (exponent 3(𝔫_f+1)); see `SECOND_CHECK_optional.md` |
| (*) Theorem 1.5 (products, all weights), Remark 5.5 | audit 1, `optional_1.diff`; in another form audit 2, `optional.diff` | found independently by both auditors with different proofs; checked by the writer |
| Theorem 1.3 (polynomials) | BD, Proposition 5.1, Corollary 5.2 | both |
| Theorem 1.4 (Bernstein degree) | BD, Remark 5.3, claim B9; for general compact G audit 1, `optional_2.diff` | both; the general G is a remark on the same proof |
| Theorem 1.6 (quotients) | BD2, Theorem 5 | both; the constants in (2) and (3) were confirmed in both paper audits |
| Theorem 1.7 (derivatives) | BD2, Theorem 6 | both |
| Theorem 1.8 (Wronskian), Remark 5.4 | BD2, Theorem 11 with the erratum E1 | both; Remark 5.4: sheet N144 |
| Theorem 1.9 (upper bounds) | BD2, blind reconstruction, Section 8.1; BD, Theorem 4.3, Proposition 4.4 | both; the shorter proof of (3) in both paper audits |
| Theorem 1.10 (threshold), Corollary 8.3 | BD, Theorems 4.8, 4.13, Corollary 4.9 | both |
| Theorem 1.11 (lower bounds) | BD2, Theorem 8 | both |
| Theorem 1.12, Lemma 9.1 | BD2, Theorems 7, 9, 10, Proposition 8 | both |
| Lemmas 8.1, 8.2 | BD2, Lemmas 6, 7; BD, Lemma 4.7 | hostile audits, in part blind reconstructions, both paper audits |
| Remark 2.2 | BD, Section 2 of the constructor | both |
| Remarks 5.2, 6.1 | hostile audits of BD2 and BD | both paper audits |

## Consequences outside the paper

- Theorem B of the source is correct as printed for 1 ≤ 𝔫_f < ∞ (sheets N143, N144 changed).
- The product rule holds in every class, not only in regular ones (sheet N144 changed).

## Bibliography

- Read, and the statements used compared with the text: [NSV] in the journal version; Bang 1953 (Theorem V, (25)); Novikov–Yakovenko 1997; Feinstein–Kamowitz 2004 (both papers); Gröchenig–Klotz II, Theorem 2.14; Rainer 2606.08183, 2610.21725, 2208.04006; Rainer–Schindl 2016, Theorem 1; Rudin 1962 (Theorems A, B, 2.1; p. 799); Borwein–Erdélyi, Section 5.2; Jaye–Mitkovski (Section 2.1, Remark 2.6); Martin ((2.1), Lemma 5.4). Auditor 2 also read Bruna (Definition 1.1, Theorems A–C) and Siddiqi (introduction, Theorem 1).
- Not opened: Kamowitz 1998 (quoted from Feinstein–Kamowitz 2004, Theorem A); V. A. Markov 1916; Roytvarf's thesis (cited only "as quoted in [NSV]").
- arXiv:2606.08183 and arXiv:2610.21725 are marked as unrefereed preprints.
