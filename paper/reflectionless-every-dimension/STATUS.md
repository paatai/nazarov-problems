Curated by Paata Ivanisvili

# STATUS: `paper/reflectionless-every-dimension`

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Non-existence of reflectionless measures for the s-Riesz transform in every dimension when 1 < s ≤ 7/5". **Version 1.0**, 30 December 2026, 22:52 PT (audited: draft 1, 19:43 PT). Problems N052, part (a), and N047; **both stay partial.** Open for d ≥ 4: the non-integer s in (1.4012, d − 1) that are not close to 1.4012, to d − 1 or, from above, to an integer of the known list. For d = 3 more is known, see Section 1.6.

| | |
|---|---|
| Pages | 19, 21 references (draft: 18 pages, 18 references), `amsart` |
| `main.tex` | md5 `acc05c72a9608f6f232d05e6d63e0b1f` (draft: `7c068cbb604417331f6dca51b62120c7`) |
| `main.pdf` | md5 `89864760c841a9a445fd9834cd5938bb` (changes with every build) |
| `AUDIT_paper_1.md` | md5 `55b88e325ca5207a13a205115c459a13`; ACCEPT WITH FIXES (3 minor, 2 cosmetic) |
| `AUDIT_paper_2.md` | md5 `2167e6d7fa1d2af065efa640a7bc9f44`; ACCEPT WITH FIXES (3 minor, 2 cosmetic) |
| Target | `targets/riesz-reflectionless-all-dimensions`, texts H and H2, with their audits and blind reconstructions |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no overfull boxes |

## What is proved, and with what help

- Theorem 1.3: for every d ≥ 3 and 1 < s < 1.4012 + η_d the only measure μ ≥ 0 with μ(B(x,r)) ≤ r^s that is reflectionless for the s-Riesz transform is 0. Theorem 1.4: the maximum principle for these s. The number η_d > 0 comes from compactness and is not computed. New are d ≥ 4 and 4/3 < s ≤ 1.4012 (for s close to 4/3 it was known).
- Used are (a) theorems of two final papers of this collection: `reflectionless-cubic-identity` (Theorems 1 and 5, Proposition 7.3, Lemma 2.2) and `riesz-max-principle` (Theorem E); (b) Proposition 8.1, which is **computer-assisted** and assumes that the processors follow the standard for floating point numbers, that the compilers are correct and, for the first program, that exp and log of the standard library are accurate.
- Both auditors read every proof and found no gap: all statements are VALID as printed. This includes the parts that only the integrator had read before: the reduction for every d ≥ 3 (Sections 2 to 4), Lemma 4.5 for both kernels, Lemma 7.6 and Proposition 7.9.
- Both auditors read both programs line by line and compared them with own evaluations of the functions in the text. Auditor 1 ran both programs completely: 4 × 84 + 215 + 264 tasks of the first one, 3,306,014 + 9,501,652 boxes of the second one, no failure, all result lines identical with the logs. Auditor 2 ran the second program for case (A) and the first one for `cert_d` completely, with the same result.
- For the quoted theorems both auditors checked that the hypotheses hold and that they are quoted correctly; they did not audit the proofs again. All readers and auditors were automated.

## Fixes (exact texts in `REVISIONS.md`)

| Fix | Where | Report |
|---|---|---|
| F1: for d ≥ 4 the sentence on what was known is about non-integer s in (1, d − 1) | abstract | 1, issue 1 |
| F2: the positivity of the symmetrization for 0 < s < 1 is due to Prat (2004); new reference [18] | Section 1.4 | 1, issue 2 |
| F3: special cases of the two positive kernels were known: Theorem 7 of `reflectionless-cubic-identity`, and Eilertsen (2000, 2001); new references [4], [5] | Section 1.4, Section 5 before Lemma 5.5 | 2, issue 1; 1, option 1 |
| F4: the error bounds of the programs at the three ends are stated, and all constants are derived in the new file `code/ENDS.md` | Sections 8.4, 8.5 | 1, issue 4; 2, issue 2 |
| F5: test charges that are used together have the same h₀, r and T₀ | Section 6.2 | 1, issue 3 |
| F6: the files B2_0 and B3_0 have no tail at 0; w_T < 0 in B2_i and B3_i | Sections 1.5, 8.1 | 2, issue 4; 1, option 2 |
| F7: the factor in (3.1) is called q_*, because q is an exponent later | (3.1), proofs of Lemmas 3.9 and 4.5 | 2, issue 5 |
| O1: continuity of the kernel for the Riemann sums | proof of Lemma 6.2 | 1, option 3 |
| O2: L has a minimum | after (7.5) | 2, option 2 |
| O3: why there is no logarithm | proof of Lemma 7.6(iii) | 1, option 4 |
| O4: the case s = 4/3 | proof of Proposition 7.9 | 2, option 1 |
| O5: the first interval begins below 4/3 | Section 8.4 | 2, option 3 |
| `code/`: `ENDS.md` and `check/check_ends.py` are new; commands, AVX-512 and the letters of the programs in `README.md`; first line of seven logs | `code/` | 1, issues 4, 5; 2, issue 3 |

Nothing was left out. No correction changes a theorem, lemma, proposition, formula, constant, program or data file, or the number of a statement, formula or section. Where the reports propose different texts for one place, the choice is explained at the end of `REVISIONS.md`.

After the fixes the integrator read every changed place again in the PDF. He compared the constants in Section 8.4 and in `ENDS.md` with `ends.h` and `endsB.h` for the first program and with the report of its author for the second one, and tested the bounds of Section 8.4 numerically (`code/check/check_ends.py`, not rigorous): at 3,000 random points for each bound the left side is at most half of the bound, and the omitted rings change the functions by less than 10⁻¹³. The data of the three new references agree with Crossref. The auditors did not hand over their own programs, so there are no folders `code_audit1`, `code_audit2`.

## Sources and older records

| Part of the paper | Source |
|---|---|
| Sections 2, 3, and 4 without the term Φ₁ | `paper/reflectionless-middle-range`, Sections 2 to 4, written there for d = 3; `theorem_R_prime_all_d.md` in the target for every d |
| Sections 4 to 7, case (A) and case (B) | `constructor_H_v2.md` and `constructor_H2_v2.md` in the target |
| Section 8 | data files, both programs and all logs of the target. The data files and programs in `code/data`, `code/first_program`, `code/second_program` are identical with the audited ones; `run_case_A.sh` and `run_case_B.sh` are new; seven logs have one more first line |

Draft 1 was written and checked by the integrator (30 December 2026, 18:33 to 19:43 PT): the programs in `code/check/` compare the formulas of the paper with each other and with the data (not rigorous), and both run scripts were run completely from a copy of the folder, with 3,306,014 and 9,501,652 boxes and no failure.
