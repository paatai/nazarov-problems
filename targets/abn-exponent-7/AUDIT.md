Curated by Paata Ivanisvili

# targets/abn-exponent-7: audit record (problem N131, results of 31 December 2026)

Levels of a blind reconstruction: 1 = from the statements alone; 2 = also with a list of the main steps. All readers are automated readers. N131 stays **partial**: the inequality kappa(E,Sigma) <= pi|E||Sigma| for all pairs of finite unions (FC) is open.

The status lines in the headings of the two texts of part A were written before the last reports; this table is the present state.

## Part A (A_all_sets): finite unions are enough, kappa* = kappa_fin
Texts: `ALL_SETS_FINAL_C.md` (md5 e9557da6cd1491254f7a3fc0f0c74550) and `ASSEMBLY_FINAL_B.md` (md5 34a418f5b203ba93d4f269a1790ade24; until 31 December, 15:00 PT: 2c07dafaeaed7f712cae07300f2ff21f), final versions of lines C and B with all fixes of the audits; lists of differences at the ends of the files. The audited versions are in `reports/`. `ALL_SETS_FINAL_C.md` quotes the assembly as ASSEMBLY_5_B.md (version 6); in `ASSEMBLY_FINAL_B.md` all numbers of lemmas and theorems are the same, and the exponent pi is replaced by a number kappa_0 >= pi for which the bound holds for boundedly many intervals (with kappa_0 = kappa_fin this is no hypothesis).

| Statement | Text | Hostile audit | Blind reconstruction |
|---|---|---|---|
| Lemma G, windows, Theorem 12, Theorem 12', Corollary 1 (price n^{1-c} of a cluster) | ALL_SETS, Parts 1, 2, 4 | auditor 1: VALID, Lemma G, Theorem 12' and Corollary 1 WITH FIXES (wording) | part 2: Theorem 12 (the reader found that n must be minimal; corrected), Lemma G, Theorem 12' PROVED, level 1, in stronger forms; the windows and Corollary 1 were not in the statements, the reader of part 3 used Corollary 1 as given |
| exact maximizers, Theorems 4, 5 | ALL_SETS, Part 3 | auditor 2: VALID WITH FIXES (F1, one line: cells below the mesh) | part 1: PROVED, level 1, with better constants |
| block lemma | ALL_SETS, Part 4 | auditor 2: VALID WITH FIXES (F2 to F4) | part 3: PROVED, level 1 |
| from the block lemma to all sets | ALL_SETS, Part 5 | auditor 2: VALID | part 1: PROVED, level 1 |
| Theorem A (scales in [T^{-2/5},T^{2/5}]) | ASSEMBLY, Part I | VALID after three repairs | not proved at level 1 (reduced there to one statement on removal); at level 2 PROVED by two readers, each with an own proof of the accounting step (31 December, 03:40 PT; reports in `../abn-exponent-8/A_theorem_A_blind/`: the first reader, Part 3, and a second reader, who also checked the reductions of the first one; the file reports/assembly3_thmA_blind_reconstruction.md in this folder is the older state of 01:31 PT) |
| Theorem 9 (scales in [e^{-R},e^R], R <= T^c) | ASSEMBLY, Part II | VALID WITH FIXES | PROVED, level 2, with Theorem A given; quoted without proof: the flux count (Theorem 11; its stronger form, Theorem 12, was proved by the reader of part 2) and Lemma 11 for one kind of windows (Section 5.6 of the report); instead of Lemma 11 the statement S4 on typical clusters is enough, if it holds for hulls up to Ah with a large absolute constant A in place of 20h (Section 5.7, in the final version of the report, 31 December, 01:20 PT, which is here since 11:51 PT) |
| Theorem 10, Corollaries 11, 12 | ASSEMBLY, Part III | VALID WITH FIXES (one clause) | PROVED, level 1 |
| kappa_fin in the place of pi (Theorem K) | ALL_SETS; table in C_classes/CLASSES_v2.md, Section 2 | auditor 2: yes; auditor of part C: the table is complete, the numbers are right | - |

**R1 (remark of the integrator).** I checked independently, before the audits were ready, that (FC) is used only in the last lines of the proof of Theorem A, that the number kappa of the maximizers is used only as a level between two absolute constants, and that the final estimates allow every exponent up to 5.7 (kappa_fin <= 8 log 2 = 5.545). This agrees with both auditors.

**A condition that was missing in the statement of Theorem 11 (entered 31 December 2026, 15:00 PT).** In `ASSEMBLY_FINAL_B.md` Theorem 11 (the flux count) was stated for every n with β < s_{n+1}. It has to be the smallest n ≥ 1 with this property: for a larger n the levels with s_k > β are empty, t_k = 1 is allowed there, and Θ could be made as large as one likes. A reader found this in Theorem 12 (`reports/allsets_part2_blind_reconstruction.md`, Remark 1.6). There it was corrected before the publication (`ALL_SETS_FINAL_C.md`, Part 2 and the table at the end); constructor C asked for the same sentence in Theorem 11, but it was not entered. Now it stands in both places where the theorem is stated (Section 6 and Appendix C), marked and dated. The proof (Step 6, "n minimal") and the applications (Lemma 5, Corollary 6) have used this n from the beginning; so no proof and no other statement changes. The hostile audit of Part I says that only β < s_{n+1} is needed; this is right for Steps 1 to 5, not for Step 6. The sheet does not print the theorem.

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

## Part S (S_small_defects): one set close to an interval is enough [version 7b]
Notation: d(S) = |S|-2 max u_S (the defect); on the sheet d is the quotient d(S)/|S|. (H): the inequality for all pairs with fewer components together. Main text: `ONE_SMALL_DEFECT_WITHOUT_H_v2.md`.

| Statement | Place | Hostile audit | Blind reconstruction |
|---|---|---|---|
| **Theorem U: there is an absolute d_* > 0 with A(S,T) <= (1/2)|S||T| for all finite unions with d(S) <= d_*|S| or d(T) <= d_*|T|** (no hypothesis (H)) | first proof: ONE_SMALL_DEFECT_WITHOUT_H_v2.md | VALID; five remarks of form, carried out (reports/smalldefect_withoutH_audit.md) | see the second proof |
| the same theorem | second proof: SECOND_PROOF_v2.md (Part B of reports/smalldefect_blind_reconstruction.md with the additions of its three readers) | VALID WITH FIXES; all of them are carried out (three readers: reports/smalldefect_partB_audit_1.md, _2.md, _3.md) | this is the proof of the blind reader, level 2. He was given the theorem with the hypothesis (H), and found that (H) is not needed |
| Theorem 7 (light parts have small contents, for every partner) | ONE_SMALL_DEFECT_v2.md | VALID | PROVED, level 2, in a stronger form |
| Theorem 8 (different defects; no hypothesis (H)) | the same | VALID | PROVED, level 2, with d(S) <= c d(T)^3 in the place of c d(T)^3/log(2/d(T)) |
| Theorem 5 (two small defects, with (H)), Corollary 9 (one small defect, with (H)); now contained in Theorem U | SMALL_DEFECTS_ABSOLUTE_v2.md, ONE_SMALL_DEFECT_v2.md | VALID | PROVED, level 2 |

The two proofs of Theorem U have in common the lemma on sequences, by which the number of the components does not matter, and the case of very different defects. The central inequality (one long component in each set, small parts in boundedly many places) is proved in two different ways: Proposition M of `NEAR_PAIRS_WITHOUT_H_v2.md` (`abn-exponent-6`, part X; also without (H)), and Sections B3, B4 of the second proof.
*Consequence for measurable sets.* A finite union G with d(G) < d_*|G| is good in the sense of the sheet (Remark 2 of the main text); so the first statement of the theorem on fixed shapes holds for G. On the sheet: items (ii) and (iii) of the theorem on special pairs, and a sentence after the theorem on fixed shapes. The constants are not explicit. No computer.
*Names of quoted texts.* The older files of this part use the names of the working versions. Published are: DECOUPLING_FINAL_D = `DECOUPLING_v2.md`, SMALL_PARTS_FINAL_D = `SMALL_PARTS_v2.md`, NEAR_PAIRS_FINAL_A = `NEAR_PAIRS_v2.md` (all in `abn-exponent-6/X_extremal_pairs/`), HULLS_12_E = `abn-exponent-6/H2_hulls_1_2/HULLS_12_v2.md`, near_intervals.md in `abn-exponent-4/E_two_intervals/`, CLUSTER_GAPS and MINIMAL_PAIR_REDUCTION in `abn-exponent-6/M_minimal_pairs/`. Theorems 2 and 3 of SMALL_DEFECTS_FINAL_A.md are not used and were not audited; Theorem 3 quotes a text (ONE_SHORT_HULL) that is not published.
*Literature.* Short searches of 31 December 2026 (integrator, two queries): no result on the exponent if no set is an interval. Related: L. D. Abreu, M. Speckbacher, arXiv:2607.19192, and D. Zelent, arXiv:2610.01299 (one set is an interval: extremal property and stability for a fixed product of the measures).

## Part K (K_short_clusters): contents of short clusters between long ones [hostile audit only, not on the sheet]
`SHORT_CLUSTERS_v2.md`: a bound for the short clusters of a set in which the numbers of long and short clusters do not enter, and the length of the long clusters only together with the density of the short ones. Hostile audit: VALID WITH FIXES (S1, S2, S5; carried out). No blind reconstruction.
*Added on 2026-12-31, 19:26 PT: the list FINITE_CASE.md.* The second part of the hostile report (rows C1 to C21, items R1 to R6) is not about `SHORT_CLUSTERS_v2.md`. It is about FINITE_CASE.md, a working list of the cases in which question (A) is settled for finite unions, with the theorem for each case. The list is not published. The published texts name it only in remarks and lists, and no proof uses it. It says itself that question (A) is not settled for all finite unions. The items R1 to R6 concern version 3 of the list. According to its author, version 4 (31 December, 04:00 PT) has the corrections; no check of version 4 is recorded.

## Not proved
- kappa_fin = pi, that is, kappa(E,Sigma) <= pi|E||Sigma| for all pairs of finite unions (question (A) on the sheet). So kappa* = pi is not proved.

## Changes on the sheet (version 7)
- New: theorem "finite unions are enough" (Section 3.1), last statement on (h), consequences of the gap theorem and folding, new Section 3.6. Section 3.2 has only question (A).
- The statements of version 6 that are special cases of the new theorem are named in Section 3.6 with their sources, but no longer printed: sets in at most K intervals of length at most K times the measure; dust of small measure; isolated pieces; two regular families; the implication from (MS).

## Changes in version 7b of the sheet
- New: items (ii) and (iii) of the theorem on special pairs in the new form, item (i) in Section 3.8, ideas of the proofs, rows of the tables.

## Recorded

31 December 2026, 01:40 PT, commit 531985507. Entered: sheet N131 (tex and pdf), `problems.yaml` (N131), `catalog/openness/E1_uncertainty.md` (P005-Q1), `PROGRESS.md`, `STATE.md`, `catalog/recheck/LOG.md`, pointers in the STATUS files of `targets/abn-exponent-4`, `-5`, `-6`. N131 stays **partial**, literature status STILL OPEN; no count changed.

## Recorded, version 7b

31 December 2026, 02:51 PT, commit 0289da8c7. Entered: sheet N131 (tex and pdf), `problems.yaml` (N131), `catalog/openness/E1_uncertainty.md` (P005-Q1), `PROGRESS.md`, `STATE.md`, `catalog/recheck/LOG.md`. N131 stays **partial**, literature status STILL OPEN; no count changed.

**Paper (31 December 2026, 11:12 PT, commit 231f1b205).** The theorem that (A) is true if one set is close to an interval (part S) is in `paper/abn-exponent-near-interval`, version 1.0, final after two paper audits. The printed proof is a shorter form of `SECOND_PROOF_v2`: all components are treated in one main estimate, far components are removed outside of confocal ellipses, and the case of different defects has no logarithm. New in the paper: Theorem 1.3 (quantitative inequality for two sets with long components).
