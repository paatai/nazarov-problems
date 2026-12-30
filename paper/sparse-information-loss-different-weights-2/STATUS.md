Curated by Paata Ivanisvili

# STATUS: paper/sparse-information-loss-different-weights-2

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)** (version 1.0, 30 December 2026, 11:35 PT).

"Multilinear sparse operators and multilinear Riesz transforms with different weights, II: all components". 15 pages, 6 references (4 published, 2 companion papers), `amsart`. Problem N028 (Lerner and Nazarov, *Intuitive dyadic calculus: the basics*, Section 14). It continues `paper/sparse-information-loss-different-weights` (Part I, final, not changed; md5 of its `main.tex` 513f8e839c9961f21f94cf74cfc9e65b) and uses its lemmas by number. Record: `targets/sparse-information-loss-6/AUDIT.md`.

| | |
|---|---|
| `main.tex` | md5 48c77d4c9c9f5637147ef74f5198f24b |
| `AUDIT_paper_1.md` | ACCEPT WITH FIXES (paper: 0 fatal, 0 major, 1 minor, 1 cosmetic; sheet: 1 cosmetic), md5 63d8fe2ff314ce12bdc7d24808f8df2f; its programs are printed in the report |
| `AUDIT_paper_2.md` | ACCEPT WITH FIXES (paper: 0 fatal, 0 major, 1 minor, 3 cosmetic; sheet: 1 minor), md5 a60d904be8f7392cc201f9ac4a216590; programs in `code_audit2/` |
| audited version | 0.1, md5 15a739288a4e776ce3d2450f600cd154 |
| sources | `constructor_B2.md` (audited text fc2e30835ea9d282f16297bebf7309fe), `constructor_B3.md` (7a4c5fadaa9c080f79bb0adaa8eed595) |
| hostile audit | of the constructor's proofs: all claims VALID, nothing to be fixed |
| blind reconstruction | Sections 1 to 7: all claims PROVED at level 1, with smaller powers of the logarithm |

**Checks.** Both paper auditors derived every statement and every proof again, line by line. This includes the printed proofs of Theorems 1(a), 3(a) and 3(c) and the smaller powers of the logarithm, which before had been read, besides their author, only by the integrator: VALID. Both compared all quotations from Part I with the source, and both tested the exponents in exact arithmetic (60000 random exponent vectors each) and the combinatorial lemmas on random dyadic trees. Theorem 3(c), and with it the value of β₂ for n = 1 in Corollary 4(c), is computer-assisted (Part I, Lemma 6.3); everything else is not.

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no undefined references, no overfull boxes. The numbers of all statements, equations and sections are those of version 0.1.

## Fixes (merged by the integrator, who is not one of the auditors)

"1-2" is issue 2 of audit 1; "O" marks an optional item.

| Fix | Place |
|---|---|
| 1-1 = 2-1: "computer-assisted" in the statements (last sentence of the remark: text of audit 1) | Theorem 3(c), Corollary 4(c), Remark 5.6 |
| 1-2: the exponent is exact by [I, Theorem 3 and Corollary 4(b)] | Section 1.3, after Corollary 2 |
| 2-3: the small number of [I, Lemma 5.1] is called ε_*, because ε₁ is an exponent here | Section 2.2 |
| 2-4: β_l, γ_l(R) for l = 2 are not the infima β₂, γ₂ | Section 2.1 |
| 2-5: Hölder's inequality for Ξ also for disjoint measurable sets | Section 5.2 |
| 1-O2 = 2-O1: why 2/q_{m+1} can be replaced by 2/max p_i for n = 1. Taken because both reports give the same reason; checked at [I, (6.13), (6.14)] | Section 7, item 1 |
| 1-S1, 2-2 | sheet N028 (page 2, first paragraph; main steps of Theorem 13) |

**Not applied** (optional items only): 1-O1, the comparison with one weight for p < 2 (only in one report, needs a new reference); 1-O3, the reminder |H_R| ≥ c|R| in Section 2.4 (only in one report; it stands in Section 1.4 and in Part I); 2-O2, the question of Lerner and Nazarov word by word (audit 1 finds the quotation in Part I sufficient); 2-O3, another letter for the index b of a node (only in one report).

## How often the statements were checked

| Statement | Hostile audit (constructor's proof) | Blind reconstruction (own proof) | Printed proof, read by both paper auditors |
|---|---|---|---|
| Theorem 1(a) | VALID, with log^m | PROVED, one logarithm | blind reader |
| Theorem 1(b) | VALID, with log^(-2) | PROVED, with log^(-3/2) | blind reader (the constructor's example in another notation) |
| Corollary 2 | VALID (m ≥ 3) | PROVED (for m = 4 with 1/q₁+1/q₂ ≥ ½) | blind reader; the exact condition for m = 4: hostile auditor; m = 2: integrator |
| Theorem 3(a) | VALID, with log^(m+1) | PROVED, with log² | blind reader |
| Theorem 3(b), Corollary 4 | VALID | PROVED | blind reader |
| Theorem 3(c) | VALID, with Part I, Lemma 6.3 | PROVED, with the same lemma | blind reader |

## Older record (version 0.1, 30 December 2026, 10:46 PT)

Written by the integrator, who derived every printed step again. Test of the exponents: `targets/sparse-information-loss-6/code_integrator/exponents.py`. Bibliographic data: DOI records of the four published references. Not opened in the two paper audits: the full texts of Burkholder, of Grafakos and Torres, and of Lerner, Ombrosi, Pérez, Torres and Trujillo-González; only standard facts are used.
