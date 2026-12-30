Curated by Paata Ivanisvili

# INTEGRATION — target `almost-intertwiners-testing` (problem N013), 29 December 2026, 21:37 PT

Base of all texts: commit 801b507b2 (sheet `problem.tex` md5 d575e501c6f9165f62cdb4886998f2b2, last changed in c754416f2). Status: "solved" by the vote of the panel, 3 to 0 (see `AUDIT.md`).

*Note, 29 December 2026, 23:05 PT:* the dated notes for the two older papers (Section on older papers below) are applied (versions of 29 December 2026); the two files `pointer_*.diff` were removed.

## (a) Fields in `problems.yaml`, block N013

Half disk → green. `literature_status` does not change. `recorded` and `recorded_commit`: coordinator. `matrix-two-weight-cauchy` is a draft (paper audit pending); leave the line out until the folder is in the repository. Add the keywords `matrix measures`, `testing conditions`, `two-weight inequality`. Complete new fields (checked with a yaml parser):

```yaml
  literature_status: PARTIALLY SOLVED
  our_status: 'verified (passed hostile audit and blind reconstruction) — solved in the sense of the source, which asks an open-ended question (“what can be said about Z if it almost intertwines two singular unitary operators?”) and points to the “two-weight Hilbert transform and to the critirea of its boundedness”. The source fixes no target, so the label is a judgment: a panel of three readers voted 3 to 0 for it on 29 December 2026. Write K = XU_1 − U_2X. Rank one, the only special case that the source names, is settled in the literature (Kapustin; Lacey, Sawyer, Shen, Uriarte-Tuero; Lacey; Hytönen). For compact K of infinite rank all X are described in (A), but no criterion in terms of the spectral measures says which K occur. (D) WHICH COMMUTATORS OF FINITE RANK OCCUR. Let K = BA* have finite rank r, and let M_A, M_B be the two r×r matrix spectral measures. A bounded X with XU_1 − U_2X = K exists if and only if M_A, M_B satisfy a joint Poisson-A₂ condition and the regularized Cauchy transforms T_ρf(ξ) = ∫dM_A(ζ)f(ζ)/(ξ − ρζ) from L²(M_A) to L²(M_B) and their adjoints are bounded, uniformly in ρ < 1, on indicators of arcs times vector polynomials of degree at most one. The least norm of X is comparable with the constants of these conditions, with factors that depend only on r. This rests on a two-weight theorem for the Cauchy transform with two matrix measures. For r = 1 it is known in substance; for r ≥ 2 it is new as far as we can tell (two hostile audits, blind reconstruction with a second proof; the scheme without energy condition is taken from the preprint of Li, Shen, Volberg and Wick, December 2026, no result of it is used). (A) If K is compact, then X is, up to a factor, the overlap J_2*J_1 of reducing subspaces of two unitary operators V_1, V_2 that extend U_1, U_2 (J_iU_i = V_iJ_i with isometries J_i); V_1 − V_2 is compact, has the same rank as K and lies in the same Schatten classes; if U_1, U_2 are singular and K is of trace class, V_1, V_2 are singular. Conversely every overlap of this kind with compact V_1 − V_2 has a compact commutator. Given K = BA* of finite rank r, with the matrix spectral measures M_A, M_B, the equation XU_1 − U_2X = K has a solution with ‖X‖ ≤ 1 if and only if there is an analytic r×r matrix function F in the unit disc with Re F ≥ P[M_A] and 4 Re F⁻¹ ≥ P[M_B], P the Poisson integral. For r = 1 and singular U_1 this criterion follows from theorems of Clark, Aleksandrov and Baranov–Bessonov–Kapustin on embeddings of model spaces; the rest of (A) is new as far as we can tell. (B) Kapustin''s conjecture: if U_1, U_2 are singular and K has finite rank, then the averages of U_2^n X U_1^(−n) and of U_2^(−n) X U_1^n are asymptotically equal in the weak operator topology. For rank ≤ 2 this is a theorem of Bessonov. For every rank r ≥ 3 it is false, by (A) even with X = I. There are also a singular measure μ whose Fourier coefficients tend to zero and, for every r ≥ 3, an X on L²(μ) with rank(XU − UX) = r for which the averages for the future converge weakly to zero while those for the past do not converge; so one averaged wave operator can exist without the other, and a stronger version of the conjecture for Rajchman measures (Bessonov–Kapustin) is false as well. New as far as we can tell. (C) Let U be the multiplication by z on L²(μ), μ a finite measure on the circle. The averages for the past and for the future are asymptotically equal for every bounded X if and only if μ(B(x,2r))/μ(B(x,r)) → 1 in μ-measure as r → 0; commutators of rank at most five are enough to test this (verified by hostile audit and blind reconstruction), and even rank at most three is enough (one proof, read line by line three times by two further readers; no blind reconstruction). Some singular measures without atoms have this property and others do not. Kapustin expected that the two averaged wave operators are equal whenever both exist; this is false for every r ≥ 3: on one singular measure without atoms there is for every r ≥ 3 an X with rank(XU − UX) = r for which the averages for the past converge weakly to I and those for the future to 0. There is a necessary condition on μ for two different limits; for the homogeneous Cantor measures with ratio at most 1/3, among them the classical one, the two limits are equal whenever both exist. If μ is singular, every bounded X with XU − UX of finite rank is a finite sum of products of a function of U and a function of V, where V is one fixed perturbation of U of rank one. (C) answers the two questions that were open after (B); new as far as we can tell. Not settled: a criterion in terms of the spectral measures for compact commutators of infinite rank; the growth of the factors in (D) with r; whether constant vectors suffice as test functions for r ≥ 2; for which measures the two averaged wave operators can be different; a question of Bessonov and Kapustin on commutators with symmetric kernels'
  papers:
  - almost-intertwiners-singular
  - averaged-wave-operators
  - matrix-two-weight-cauchy
  target: almost-intertwiners-testing
  progress: full
  result: solved
  short_title: 'Operators that intertwine two singular unitary operators up to a compact one (open-ended question): for every finite rank a two-weight testing criterion for the matrix spectral measures decides which commutators occur; all these operators are overlaps of two close unitary operators; for which spectral measures Kapustin''s conjecture on averaged wave operators holds'
```

The entries of `status_refs` stay. Please add (rank one is credited to others in the label, so its sources should be in the list):

```yaml
  - label: 'M. Lacey, E. T. Sawyer, C.-Y. Shen, I. Uriarte-Tuero, Duke Math. J. 163 (2014), and M. Lacey, ibid.; two-weight theorem for the Hilbert transform: Poisson-A₂ condition and tests on intervals (rank one)'
    url: https://doi.org/10.1215/00127094-2826690
  - label: T. Hytönen, Proc. London Math. Soc. 117 (2018); the two-weight theorem for general measures, common atoms allowed (rank one)
    url: https://doi.org/10.1112/plms.12136
  - label: 'M. Cotlar, C. Sadosky, Proc. Sympos. Pure Math. 35, Part 1 (1979); rank one: a criterion of Helson–Szegő type, with a function of class H¹; named in the source'
    url: https://doi.org/10.1090/pspum/035.1/545279
  - label: 'K. Bickel, A. Culiuc, S. Treil, B. D. Wick, Trans. Amer. Math. Soc. 371 (2019); testing conditions for matrix measures and well localized (dyadic) operators'
    url: https://arxiv.org/abs/1611.06667
  - label: 'J. Li, C.-Y. Shen, A. Volberg, B. D. Wick, arXiv preprint (December 2026, unrefereed); two-weight theorem for Riesz transforms, scalar measures; a part of the method of (D) is taken from it'
    url: https://arxiv.org/abs/2612.32079
```

## (b) Line for the block of N013 (P024-Q1) in `catalog/openness/A1_bellman.md`

```
- 2026-12-29 (21:37 PT): literature status unchanged (PARTIALLY SOLVED; rank one is settled there). **Status in this project: partial → solved, an open-ended question answered in the sense of the source; panel of three readers, 3 to 0 (`catalog/recheck/panel_N013_A.md`, `_B.md`, `_C.md`; the label is a judgment, because the source fixes no target).** New (sheet N013, Part D; `targets/almost-intertwiners-testing/AUDIT.md`: two hostile audits VALID, blind reconstruction with a second proof): for every finite rank r a bounded Z with ZU1 − U2Z = BA* exists if and only if the two r×r matrix spectral measures satisfy a joint Poisson-A₂ condition and the regularized Cauchy transforms between them are uniformly bounded on indicators of arcs times vector polynomials of degree ≤ 1. This is the piece that the three votes of 22 December named as missing. Searches of 29 December 2026 (constructor, two auditors, panel member C): no two-weight theorem for the Hilbert or Cauchy transform with two matrix measures and no testing criterion for commutators of rank ≥ 2 found; dyadic operators: Bickel–Culiuc–Treil–Wick 2019; scalar measures: arXiv:2612.32079, 2612.37913 (unrefereed). Not settled: compact commutators of infinite rank.
```

## (c) Notes for older papers, for N010 and for other places

1. `paper/almost-intertwiners-singular` (final, version 1.2; main.tex md5 908cef667cdcfad643615c45076caf8b). Its note of version 1.1 ends "A criterion by testing conditions on the spectral measures is still missing for r ≥ 2". Dated note and one reference: `pointer_almost-intertwiners-singular.diff` (tested: applies, 16 pages, no warnings, new md5 f01e6631a2618a3ba40c78fbcb78870c, version 1.3). No statement of the paper changes. `STATUS.md` and `REVISIONS.md` there need a line, the PDF a new build.
2. `paper/averaged-wave-operators` (final; main.tex md5 f12d43dfc1a9acaaec6a5d503346d7dd). Section "What stays open", item (1), asks for which a_j, b_j a bounded X exists. Dated note and one reference: `pointer_averaged-wave-operators.diff` (tested: applies, 27 pages, no warnings, new md5 4277c262c505af954ceb924d25667afe). `STATUS.md`, line "The status of N013 does not change (partial)", describes 22 December; add a dated line instead of changing it.
3. Both diffs quote the new paper as an unrefereed preprint. Apply them when that paper is in the repository.
4. **N010.** The sheet does not name N013, so nothing has to be changed there. The votes on N010 (`panel_N010_A.md`, `panel_N010_C.md`) use N013 as an example of "partial"; this describes the state of 22 December, before Part D. The comparison does not help N010 now: N013 became green because a test on the given measures was found, and for N010 the criteria still ask for an auxiliary function. `panel_N054_1.md` and `reverse_audit_1.md` are records too; leave them.
5. `REPORT.md` (table of the results, row N013, "partial"), `README.md` (rows of N013; they come from `short_title`), `OPEN_STATUS.md`, `PROGRESS.md`, `STATE.md`, and the counts of solved and partial problems: coordinator.
6. No other sheet and no other paper quotes N013 (searched for "N013" and "almost intertwin" in `problems/`, `paper/`, `targets/`, `catalog/`; the files in `targets/` and `catalog/recheck/` are records).

## (d) Files

Changed: `problems/N013-operators-that-almost-intertwine-two-singular-un/problem.tex`, `problem.pdf` (md5 in `SHEET_READY.txt`).
New: `targets/almost-intertwiners-testing/AUDIT.md`, `INTEGRATION.md`, `pointer_almost-intertwiners-singular.diff`, `pointer_averaged-wave-operators.diff`; `paper/matrix-two-weight-cauchy/` (in work, not final).
To be copied into the target folder: EX/targets/almost-intertwiners-testing/constructor_S.md, blind_statements_S.md, level2_hints_S.md; EX/n013_audit_hostile_1.md → `audit_hostile_1.md`; EX/n013_audit_hostile_2.md → `audit_hostile_2.md`; EX/n013_blind_reconstruction.md → `blind_reconstruction.md`; EX/n013_audit1_code/ → `code_audit_1/`; EX/n013_audit2_code/ → `code_audit_2/`; when finished, EX/n013_Diii_second_reader.md → `second_reader_Diii.md`.
To be copied to `catalog/recheck/`: EX/panels/panel_A_N013.md, panel_B_N013.md, panel_C_N013.md → `panel_N013_A.md`, `panel_N013_B.md`, `panel_N013_C.md`.

## (e) Not done

- Part D (iii): the second reading is finished (VALID, 21:42 PT). The change of three lines on the sheet is in `SHEET_READY.txt`, UPDATE 1.
- The paper is a draft. It contains two statements that go beyond the sheet and are not checked (`constant_tests.md`): constant test vectors suffice for every r; the constants must grow with r, and for trace class commutators of infinite rank the tests are not sufficient. If they are confirmed, Part D, item 2 and the paragraph "Not settled" on the first page, open items (a) and (a′), and the fields `our_status` and `short_title` should be changed; texts can then be prepared in a few minutes.
- The archived preprint of the source could not be opened tonight (the archive returned an error page); the quotations on the sheet were not changed.
- The unchecked remarks of the panel on infinite rank are not on the sheet.
