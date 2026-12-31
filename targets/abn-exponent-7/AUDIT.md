Curated by Paata Ivanisvili

# targets/abn-exponent-7: audit record (problem N131, results of 31 December 2026)

Levels of a blind reconstruction: 1 = from the statements alone; 2 = also with a list of the main steps. All readers are automated readers. N131 stays **partial**: the inequality kappa(E,Sigma) <= pi|E||Sigma| for all pairs of finite unions (FC) is open.

The status lines in the headings of the two texts of part A were written before the last reports; this table is the present state.

## Part A (A_all_sets): finite unions are enough, kappa* = kappa_fin
Texts: `ALL_SETS_FINAL_C.md` (md5 e9557da6cd1491254f7a3fc0f0c74550) and `ASSEMBLY_FINAL_B.md` (md5 2c07dafaeaed7f712cae07300f2ff21f), final versions of lines C and B with all fixes of the audits; lists of differences at the ends of the files. The audited versions are in `reports/`. `ALL_SETS_FINAL_C.md` quotes the assembly as ASSEMBLY_5_B.md (version 6); in `ASSEMBLY_FINAL_B.md` all numbers of lemmas and theorems are the same, and the exponent pi is replaced by a number kappa_0 >= pi for which the bound holds for boundedly many intervals (with kappa_0 = kappa_fin this is no hypothesis).

| Statement | Text | Hostile audit | Blind reconstruction |
|---|---|---|---|
| Lemma G, windows, Theorem 12, Theorem 12', Corollary 1 (price n^{1-c} of a cluster) | ALL_SETS, Parts 1, 2, 4 | auditor 1: VALID, Lemma G, Theorem 12' and Corollary 1 WITH FIXES (wording) | part 2: Theorem 12 (the reader found that n must be minimal; corrected), Lemma G, Theorem 12' PROVED, level 1, in stronger forms; the windows and Corollary 1 were not in the statements, the reader of part 3 used Corollary 1 as given |
| exact maximizers, Theorems 4, 5 | ALL_SETS, Part 3 | auditor 2: VALID WITH FIXES (F1, one line: cells below the mesh) | part 1: PROVED, level 1, with better constants |
| block lemma | ALL_SETS, Part 4 | auditor 2: VALID WITH FIXES (F2 to F4) | part 3: PROVED, level 1 |
| from the block lemma to all sets | ALL_SETS, Part 5 | auditor 2: VALID | part 1: PROVED, level 1 |
| Theorem A (scales in [T^{-2/5},T^{2/5}]) | ASSEMBLY, Part I | VALID after three repairs | not proved at level 1 (reduced there to one statement on removal); the reading at level 2 was not finished when this file was written |
| Theorem 9 (scales in [e^{-R},e^R], R <= T^c) | ASSEMBLY, Part II | VALID WITH FIXES | PROVED, level 2, with Theorem A given; quoted without proof: the flux count (Theorem 11; its stronger form, Theorem 12, was proved by the reader of part 2) and Lemma 11 for one kind of windows (Section 5.6 of the report) |
| Theorem 10, Corollaries 11, 12 | ASSEMBLY, Part III | VALID WITH FIXES (one clause) | PROVED, level 1 |
| kappa_fin in the place of pi (Theorem K) | ALL_SETS; table in C_classes/CLASSES_v2.md, Section 2 | auditor 2: yes; auditor of part C: the table is complete, the numbers are right | - |

**R1 (remark of the integrator).** I checked independently, before the audits were ready, that (FC) is used only in the last lines of the proof of Theorem A, that the number kappa of the maximizers is used only as a level between two absolute constants, and that the final estimates allow every exponent up to 5.7 (kappa_fin <= 8 log 2 = 5.545). This agrees with both auditors.

## Part C (C_classes): measurable sets with one constant
Text: `CLASSES_v2.md` = KAPPA_F_B.md, version 1 (audited, md5 faeeb6128abaf0a4855041e473536c16), with the fixes F1 to F3 and the remarks C1 to C5 of the audit (script `fix_C.py` of the integration package).

| Statement | Place | Hostile audit | Blind reconstruction |
|---|---|---|---|
| both hulls at most 1.2 times the measures, all measurable sets | Section 4 (a) | VALID | PROVED, level 1 (from the case of finite unions, abn-exponent-6, part H2) |
| the same for every bound h of the hulls and every exponent kappa_0 ("finite unions are enough", (ii)) | Section 5, first item | VALID | PROVED, level 1 (Statement 2) |
| one set contains a long interval, the other one is arbitrary (last statement on (h)) | Section 4 (b) | VALID | PROVED, level 1 (from Proposition 3 of HULLS_12) |
| the same with an additional set of small measure anywhere | Proposition (d) | VALID WITH FIXES: the complete proof F1 of the auditor is printed | PROVED, level 1 (Statement 3), by another proof |

The appendix of the text is Lemma R' (the reduction to dense cells with a constant c_0 that depends on q, eta, kappa' only), taken from version 2 of KAPPA_F_B.md (md5 25548e6fb55042bcea16c742b12630de). The blind reader found that this uniform form is needed and proved it as Lemma 1 of his report; the hostile auditor checked the same point for the statement (R) of the sheet (his remark C1).

**Comparison of the statements (integrator, 31 December).** Blind statement 1(a) = Section 4 (a) = sheet, theorem on special pairs, (i), measurable sets. 1(b) = Section 4 (b) = last statement on (h) without the small set. 2 = Section 5, first item = "finite unions are enough", (ii). 3 = Proposition (d) = last statement on (h). In version 2 of KAPPA_F_B.md these are the Corollary in Section 3, Theorem D, Theorem C and the "Addition" after Theorem D. Hypotheses, quantifiers and the dependence of the constants agree. The "Addition" is only sketched in version 2; the complete proof is F1, and the blind reader has another proof (his Sections 4 and 5).

## Part F (F_folding): folding the line modulo L
Text: `FOLDING_v2.md` = folding_C.md (audited, md5 060ccde0e48e4d2efdec9404406d0b0d) with the corrections C1 to C6 of the audit.

| Statement | Hostile audit | Blind reconstruction |
|---|---|---|
| Theorem F (both bounds in (2.1)), formula (2.3) for intervals | VALID | PROVED, level 1; the constant is sharp |
| Corollaries F1, F2 | VALID | PROVED, level 1 |
| numerical examples | rounded down in the audited text; corrected (.258, .123, .050; .0123, .0731) | the same correction for .0123 and .0731; the other three numbers were not in the statements |
| Theorem B (Boole maps, one interval T) | VALID | not in the list of statements |

**R2 (remark of the integrator): what is new in Theorem F.** With h = L-b the second bound in (2.1) is the number kappa(b,h) of the theorem on the gaps, part (i) (sheet, Section 3.1; `targets/abn-exponent-4`, part B): 2L log tan(pi/4+pi b/(4L)) = kappa(b,L-b) (checked at 100,000 points, relative error 3e-14). A finite union in I+LZ lies in finitely many intervals of length b with distances >= L-b, so this bound and Corollary F1 are contained in that theorem. New are the first bound, which uses more about the other set than its measure, the part R with bound c_R, and the proof. The sheet says so.

## Not proved
- kappa_fin = pi, that is, kappa(E,Sigma) <= pi|E||Sigma| for all pairs of finite unions (question (A) on the sheet). So kappa* = pi is not proved.

## Changes on the sheet (version 7)
- New: theorem "finite unions are enough" (Section 3.1), last statement on (h), consequences of the gap theorem and folding, new Section 3.6. Section 3.2 has only question (A).
- The statements of version 6 that are special cases of the new theorem are named in Section 3.6 with their sources, but no longer printed: sets in at most K intervals of length at most K times the measure; dust of small measure; isolated pieces; two regular families; the implication from (MS).

## Recorded

31 December 2026, 01:40 PT, commit 531985507. Entered: sheet N131 (tex and pdf), `problems.yaml` (N131), `catalog/openness/E1_uncertainty.md` (P005-Q1), `PROGRESS.md`, `STATE.md`, `catalog/recheck/LOG.md`, pointers in the STATUS files of `targets/abn-exponent-4`, `-5`, `-6`. N131 stays **partial**, literature status STILL OPEN; no count changed.
