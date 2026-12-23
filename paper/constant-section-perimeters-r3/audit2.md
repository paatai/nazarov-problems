Curated by Paata Ivanisvili

# Paper audit 2 — `paper/constant-section-perimeters-r3` (draft 1, 14:09 PT)

Tuesday 22 December 2026, 14:19 PT to 14:37 PT. Audited: `main.tex` md5 `1be22960086bfe55fde1dfd396fed972` (same md5 at the end), 15 pages, and the programs in `anc/`.
I know the problem from a proof of my own (`targets/central-section-perimeters-3/blind_reconstruction_A4.md`), which has another reduction, other multipliers, another lower planar bound and other programs. I had not seen the reduction of this paper before. The other audit was not opened.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 11. Theorem 1 and Corollary 2 are correct as printed, and the proof is complete. It is computer-assisted (Propositions 5.3 and 6.1). All replacements are in `code_audit2/fixes.diff`; with them the paper compiles without warnings (15 pages).

## 2. Statements (every step derived again)

| Statement | Proof complete and correct? | Additional check |
|---|---|---|
| Theorem 1, Corollary 2 | yes | |
| Lemma 2.1 (a)–(d) | yes; the hypothesis "not the unit ball" in (c), (d) is superfluous (m6) | q(0.54) = −0.00775, r = 0.57780 |
| Lemma 3.1, (3.2), (3.3), (3.4) | yes | |
| Lemma 3.2, Lemma 3.3 (factor 1/4π and sign (−1)^j) | yes; the recursion for β_j(−2) is correct | |
| Lemma 3.4, (3.10) | yes | (3.7), (3.8) by quadrature, relative error 4·10⁻¹³ |
| Proposition 4.1 | yes | for a body without further symmetry both sides are 0.559068514 (own code, from the definitions) |
| (4.4)–(4.7) | yes, each term derived again | own code from the definitions (4.2), (4.3), see Section 3 |
| (5.3), Lemma 5.1 | yes | 4000 random polygons; smallest bound − 𝒜 is 0.03 |
| Lemma 5.2 | yes: Step 1 (i)–(iii), the concavity of log Y + Y′Λ, Step 2 with the constant 2; one trivial case is not mentioned (m8) | |
| Proposition 5.3 | yes; `verify_lower.cpp` read line by line, it proves (5.8) | Section 3 |
| Proposition 6.1 | yes; Steps 1–5 describe `verify_point.cpp`, which was read line by line together with `gen_tables.py` | Section 3 |
| Section 7, (7.1)–(7.5) | yes; the order of the limits is correct (first ε → 0, then ε′ → 0), the limit data are admissible | (7.4) by quadrature, 10 digits |

## 3. Computations

1. *Rerun.* `run_all.sh` gives VERIFIED three times with the printed numbers: 68 684 rectangles, 139 299 513 boxes, 36 715 rectangles. Table 1 agrees with `certificate.txt` (41 integers and c₂).
2. *Compiler.* Optimization could move operations across a change of the rounding mode. A build without optimization gives the same numbers: for `verify_point.cpp` completely (36 715 rectangles, same smallest bounds), for `verify_lower.cpp` on 49 of the 127 intervals (8 630 940 boxes).
3. *Inequalities (6.3).* Own code that uses only the definitions (3.3), (3.4), (3.7)–(3.10), (4.1)–(4.3), Lemma 5.1 and the table. At 60 random points the values lie above the certified bounds of the program by at least 4·10⁻⁵ and are close to them. After a local search the smallest left sides are 0.0109 (needed: 2⁻⁹), 0.0154 and 0.0199.
4. *Table of Proposition 5.3.* The best bound that Lemma 5.2 can give was computed on a fine grid for 381 values of ρ₀. It exceeds the table everywhere, by at least 0.0086. Negative control: if the table is raised by 0.012 on the intervals 113–115, the program answers NOT VERIFIED. In 2740 local searches over admissible polygons (all conditions of Lemma 2.1 in the plane) the smallest value of 𝒜 minus the table is 0.009, and the smallest value of A⁺ − 𝒜 is 0.016.
5. *Interval arithmetic* (`iv.h`): products, quotients, squares, roots, the widening of log, sin, cos, and the monotonicity used in `sini`, `cosi` are correct.
6. *Second proof of the table on 114 of the 127 intervals* (added 15:11 PT, after the verdict; interval arithmetic, reduction of `blind_reconstruction_A4.md`). For the intervals 0–78 and 119–124 the table follows from the verified lower bound of that proof (`own_table_compare.py`). For the intervals 79–106 and 125 my program with this table as the target accepts it (`own_table.cpp`, output `own_table.txt`). So ρ₀ ≤ 1.112 and 1.172 ≤ ρ₀ ≤ 1.207 are covered; the other intervals were not run to the end.

My programs are in `code_audit2/` (`own_*`); they use the files of `anc/` and of `targets/central-section-perimeters-3/code_blind_A4/`.

## 4. Citations and claims

Opened: the survey [ANRY23] (Problem 3 word for word, p. 22), Gardner's update [Gar26] (report on Problem 7.6), Rusu's thesis (Conjecture 2, Theorem 7), [Yas10] (§1), [RY13] (Theorem 2.4), [RYZ13] (§3), and both companion papers (Theorems 1, 3, C and Corollary B.1 of [CSP]; Theorem 1 of [NU]). All are cited correctly. Not opened: [Gar06], [Gro96], [Joh17]; [HNRZ] is unpublished, and the paper says so.
A search on 22 December 2026 found no earlier or competing proof. "New as far as we know" is fair. The abstract and the introduction claim nothing beyond the theorems.
House style: author line, pdfauthor and the sentence in the Acknowledgments are as required.

## 5. Minor issues (all in `fixes.diff`)

- **m1** Abstract: "the existence form of Problem 7.6" is not defined. New: "the case of Problem 7.6 … in which one of the two bodies is a ball".
- **m2** Section 1.1: "non-convex …, different from balls" says the same thing twice.
- **m3** Section 1.3: an integral identity cannot be multiplied by a function. New: "Each of these identities contains a function that can be chosen freely."
- **m4** Section 1.3: the polygons of Lemma 5.2 also have vertices on the axes.
- **m5** Section 1.4: star bodies with C¹ radial functions are missing in the list of open cases. Readers will ask, because Section 1.1 says that convexity cannot be omitted for Lipschitz radial functions.
- **m6** Lemma 2.1(c), (d), Sections 5 and 7: the hypothesis that K is not the unit ball is not needed, since the unit ball contains the ball of radius 0.577. Without it the proof is direct (six replacements).
- **m7** Before (4.3) and before (6.1): "bounded function A" must be "bounded measurable function A".
- **m8** Lemma 5.2, Step 1 (i): the case that d is the lower end of the interval is not mentioned (then W_i is flat, so it is not a vertex).
- **m9** Sample values after Proposition 5.3: the upper bounds are rounded up, two of the lower bounds (−0.28, −2.16) are not rounded down. New: −0.29, −2.17, and a remark on the rounding.
- **m10** Section 7.2: the bound for det H uses (3.2) too.
- **m11** Section 8 and a comment in `run_all.sh`: `gen_tables.out` does not end with VERIFIED; only the outputs of the two C++ programs do.

No optional additions.
