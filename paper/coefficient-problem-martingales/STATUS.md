Curated by Paata Ivanisvili

# STATUS: "Martingale methods for the coefficient problem in Banach spaces", version 1.1

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

**30 December 2026, 12:20 PT: dated note.** Section 1.3 says now that the conjecture and the second question have positive answers also if Z has type 2, with a bound that is linear in the type 2 constant; for subspaces of L^p, 2 ≤ p < ∞, this gives the order p^(1/2) in place of p². Source: `paper/coefficient-problem-type-2` (draft at that time, final since 13:19 PT, version 1.1; its two paper auditors derived both statements again) and `targets/dual-type-2/AUDIT.md`. The new sentences were not read by the auditors of this paper. No theorem and no proof was changed; version number and status stay. One reference was added at the end of the list. `main.tex` md5 ddea26b6b030fa236400e0953dcb0942 (before: 62bf87b71efc385697d702811eea9538), `main.pdf` 20 pages.

Version 1.1, 30 December 2026, 02:10 PT. Problems N141 and N142; both stay open, and the paper says so.

| | |
|---|---|
| Pages | 20, 24 references; abstract 1627 characters |
| `main.tex` | md5 `62bf87b71efc385697d702811eea9538` |
| `main.pdf` | md5 `4314ee3f056acd60fec9b60cc9ad3c88` (contains a time stamp) |
| `main.tex` of version 1.0, the object of both audits | md5 `0a95187139530e05add63a7511327c6c` |
| `AUDIT_paper_1.md` (A1) | md5 `af5890cbc7af7e89d9d6da41817ac4ba`; no fatal or major issue, 4 minor and 2 cosmetic changes |
| `AUDIT_paper_2.md` (A2) | md5 `11e11909ea89bddbc9156a476969dee2`; no fatal or major issue, 3 minor and 4 cosmetic changes |
| `SECOND_CHECK_remark_9_2.md` (R) | md5 `c2b5f47ef2d8a08a0f48e1b9b847c56e`; second reading of the new Remark 9.2 and of the other new sentences: all 13 items VALID |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull boxes |

Both auditors derived every proof of version 1.0 again and found no mathematical error. There are no programs. All numbers of theorems, lemmas, remarks and equations are unchanged (three companion papers cite Theorem 1 and Corollary 4); only the references have new numbers.

## Fixes (version 1.0 to version 1.1)
Exact old and new texts: `REVISIONS.md`, with the same numbers.

| no. | source | class | place (page of version 1.1) | change |
|---|---|---|---|---|
| 1 | merge | version | date (p. 1) | version 1.1 |
| 2 | A1.1, A2.1 | minor | abstract (p. 1) | the case of C*-algebras is proved by Bang's method, not by the criterion; the criterion is for finite families |
| 3 | A1.5, A2.5(a) | cosmetic | Section 1.1 (p. 2) | the equivalence in [RED] is with absolutely convex bodies in K^m |
| 4 | A2.5(b), A2 optional 3 | cosmetic | Section 1.2, after (1.5) (p. 2) | closure of the coefficient set; L(V) as an infimum; min ∅ = ∞ |
| 5 | A1 recommendation 2 | optional | Theorem 9(a) (p. 3) | the bound C(Y)D⁸c⁻⁴, as the proof gives it, in place of C(Y,D)c⁻⁴ |
| 6 | A1.2, A2.4 | minor | Section 1.2, after Theorem 10 (p. 3) | the false sentence "The last class does not follow from the criterion" is replaced; order of the bounds for H^∞ |
| 7 | A1.6, A2.5(c) | cosmetic | Section 1.3 (p. 4) | [RED, Theorem 8] is for real scalars |
| 8 | A2.7 | cosmetic | Section 1.3, "Random signs" (p. 4) | the two theorems of Talagrand are separated |
| 9 | A1.3, A2.2 | minor (credit) | Section 1.3, "Tools" (p. 4) | what [CPB, Proposition 11] contains; Garling's own paper |
| 10 | A2 optional 1 | optional | Section 1.3, end (p. 4) | new positive cases of a question of Ball |
| 11 | A2 optional 4 | optional | Section 1.4 (p. 4) | the sketch is for z_j = 0 |
| 12 | A2.5(d) | cosmetic | Section 1.5 (p. 5) | what a counterexample needs, stated exactly |
| 13 | A2 optional 5 | optional | Section 2.1 (p. 5) | Helly's theorem is named |
| 14 | A1.4, A2.3, R | minor | Section 2.2 (p. 5) | Theorem 10 is taken out of the list "real case implies complex case" |
| 15 | A2.6 | cosmetic | Section 4, proof of Theorem 1 (p. 8) | number of the corollary on superreflexivity |
| 16 | A2.3 | minor | Section 8, first sentences (p. 12) | how the complex case is treated |
| 17 | A1.2 with recommendation 1, R | new | Remark 9.2 (p. 14) | for finite families Theorem 5(b) and a theorem of Junge and Parcet give Theorem 11 with the bound CD⁸c⁻⁴, for all z_j |
| 18–21 | A1, A2 optional 2, companion paper | references | preamble, references (p. 19) | [Gar], [JP] are new; the published version of [Jun]; version 1.1 of [RED] |

**Not applied:** A1, recommendation 4 (to look up the numbers of theorems in the books [LT79] and [HNVW]): the books were not available. Everything else in both reports is applied.

**Read again in the PDF after the changes:** pages 1 to 5, 8, 12 to 15, 19 and 20.

## What is new in version 1.1 and who has checked it
- *Remark 9.2* was derived by paper auditor 1 (recommendation 1 of A1) and written out at the merge. One reader who had not seen it before derived it again (R): VALID. It rests on a published theorem, Theorem 1.1(a) in the arXiv version of M. Junge, J. Parcet, *Rosenthal's theorem for subspaces of noncommutative L_p* (Duke Math. J. 141, 2008). Both readers read the statement in the arXiv text; the journal version was not opened. Paper auditor 2 has not read the remark.
- *The sentence on Ball's question* is from A2; it was checked at the merge and by R.
- *Theorem 9(a) with D⁸:* A1, R; the proof is unchanged.

## Checks and sources (record of version 1.0)
All theorems (claims A to H3 of the working text) passed a hostile audit and a blind reconstruction before the paper was written (Theorems 2 and 3: blind reconstruction of level 2, with hints). See `targets/duality-coefficient-problem-7/AUDIT.md`.

| Text | md5 | Used for |
|---|---|---|
| `targets/duality-coefficient-problem-7/constructor_A.md` | 5a9fcc44ad8df4e2a42083e38f117bbb | all theorems and proofs |
| `audit_hostile_A.md` | fd0dcf038a329d53dbab325835226a39 | Remark 5.1(a) (finite families), comparison and credits in Section 1.3, Section 1.5 |
| `blind_reconstruction_A.md` | 36816fb671c2ec35c96a391f2719d96b | second proofs; not used for the text. Its better constant C·D⁶c⁻³ in Theorem 11 has been read by one person only and is not in the paper |

Names: Theorem 1 = A, 2 = B, 3 = C, Corollary 4 = the bounds for L(K), Theorem 5 = E, Proposition 6 = D, Theorem 7 = F, Theorem 8 = Corollary 1 (H1), Theorem 9 = Corollary 2 (H2), Theorem 10 = Corollary 3 (H3), Theorem 11 = G.

Differences from the audited working text: order of the sections and names of constants (D is the isomorphism constant, ρ the mass of the exceptional set, H₀, H₁, H₂ the constants of Lemma 10.3), introduction; Theorem 11 uses the criterion of `paper/coefficient-problem-u`, Proposition 5.2, by quotation; part 2 of the constructor's text (limits of the criterion) is not in the paper, because it has no blind reconstruction.

Sources that no auditor could open: the original of [Na] (page numbers 272, 273, 282; the quotation agrees with the extract in the catalog), [LT79], [LT], [HNVW] (numbers checked through texts that quote them, not all of them).
