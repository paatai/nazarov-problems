Curated by Paata Ivanisvili

# Second reader: new passages of the sheet N131, version 7. FINAL

md5 of the problem.tex that I read: 5e4d8d86cae877882ff80489b0076964 (working version; before that b190d50a5a5bc15ca3bc0d3e00485e45)
Time: Thu Dec 31 01:26:59 AM PST 2026
**Verdict: CORRECT WITH FIXES.** All statements of the new theorem, of the last statement on (h) and of formula (2) agree with the source texts. κ* = π is nowhere claimed as proved. The fixes concern sentences about the proof, the checks and the novelty.

## Findings 1 to 7 (first report): your new sentences
All right: page 1 with the bracket on π+ε; "In short" (4); Section 3.1 before (g); "at least" in the example on the gaps; Step 4; the table and the text below it. In Step 3 the statement is right, one word is not defined (fix 11). Not yet changed: the same point as finding 5 in the record scripts (fix 20).

## Checked, no fix needed
- (a) Part (i) = Theorem K together with Corollary 2 (fixed shapes, κ_f = κ_s), no hypothesis, one C(ε); the "if and only if" is right because κ_fin ≥ π. Part (ii) = Section 5, first item = Statement 2 of the blind reader; C(ε,h) does not depend on κ_0 (blind report, Section 2); "κ_0 ≥ π" is automatic.
- (b) α = e_R (right end), β = e_L (left end), both inequalities agree; the partner E is arbitrary; ϑ and C depend on ε only; |Σ_2| is compared with |Σ_1|, as in Proposition (d).
- (c) κ(b,h) ≤ π|Σ| suffices: κ(b,h) is homogeneous of degree 1, then ε → 0 in (i). Numbers 0.2577, 0.1222, 0.0491, rounded up correctly. Factor 2πL and κ(b,L−b): right (also numerically).
- (d) Steps 2, 5, 6 and the paragraph on bounded hulls agree with Theorems 4, 5, Part 5, Theorems 10, 9, A and with Section 4 (a), (b), (d) of CLASSES_v2.
- (e) All other new or changed rows in Sections 3.3, 3.6, 3.7 agree with the reports. "Theorem A: not proved at level 1, level 2 not finished" is right (S3, S4, S6 "in work").
- AUDIT.md, new paragraph in part C: the comparison of the four statements is right. I read the proof of Lemma R′ in the appendix of CLASSES_v2: correct. (I cannot check the names in version 2 of KAPPA_F_B.md; it is not in the folder.)
- (g) The sheet compiles without undefined references; no e-mail addresses; no product names except the two old lines in Section 3.12.

## New fixes on the sheet (each old text occurs exactly once; a copy with all of them compiles, 29 pages)

**8a. Section 3.6, table, row "Steps 1 to 5", last cell. Corollary 1 of Part 4 (the count seen through windows) was in no list of statements to prove: the reader of the block lemma got it as given ("(Count)"), and the reader of part 2 had only Theorems 12, 12' and Lemma G.**
Old:
```latex
proved, level~1 (three readers, one part each)
```
New:
```latex
proved, level~1 (three readers, one part each), except for the passage to windows (see below)
```

**8b. Section 3.6, text below the table (the same point; and the report on Theorem 9 takes Theorem A as given).**
Old:
```latex
The reader of Theorem~9 quotes the count of Step~3 (Theorem~11 of the text) and, for one kind of windows, Lemma~11 on the price of clusters seen through windows. Both passed the hostile audit, and the count was proved in a stronger form by a reader of Steps~1 to~5.
```
New:
```latex
The reader of Theorem~9 uses Theorem~A and quotes the count of Step~3 (Theorem~11 of the text) and, for one kind of windows, Lemma~11 on the price of clusters seen through windows. Both passed the hostile audit, and the count was proved in a stronger form by a reader of Steps~1 to~5. The reader of Step~4 was given the count in a form for windows (Corollary~1 in Part~4 of \texttt{ALL\_SETS\_FINAL\_C}); its deduction from the count has only the hostile audit.
```

**8c. Page 1 (the same point).**
Old:
```latex
the blind reconstruction of one step is not finished, see Section~\ref{ss:uniform}.)
```
New:
```latex
the blind reconstruction is not complete: one step is not finished, and two lemmas on windows were quoted, see Section~\ref{ss:uniform}.)
```

**9. Section 3.6, table, row "Steps 1 to 5", audit. Not only wording: auditor 2 has a false inequality (F2, harmless) and a count that had to be redone (F4); blind reader 2 found that Theorem 12 as printed is false unless n is minimal.**
Old:
```latex
valid after fixes of wording (two auditors)
```
New:
```latex
valid after fixes (two auditors)
```

**10. Section 3.6, Step 3. Misleading: |Sigma'| can be much larger than |Sigma|; this is the reason for Theorem 12' (solid part cut out).**
Old:
```latex
up to powers of $\log T$; here $\Sigma'$ is a little larger than $\Sigma$.
```
New:
```latex
up to powers of $\log T$; here $\Sigma'$ is the neighbourhood of $\Sigma$ of radius $(\log T)^C/h$, and its measure can be much larger than $|\Sigma|$.
```

**11. Section 3.6, Step 3, your new sentence: correct, but "the type" is not defined on the sheet.**
Old:
```latex
but the total source, the type times the measure of this set, decreases by a fixed factor;
```
New:
```latex
but the total source, roughly the length at the current scale times the measure of this set, decreases by a fixed factor;
```

**12a. Section 3.6, Step 1. The class is finite only if the grids are finite (Part 3, Section 1).**
Old:
```latex
Consider all pairs of unions of cells of two fixed fine grids with $|E||\Sigma|\le T_1$.
```
New:
```latex
Fix two fine grids with finitely many cells, and consider all pairs of unions of their cells with $|E||\Sigma|\le T_1$.
```

**12b. Section 3.6, Step 1. The text maximizes log(1/delta)-kappa T, and there the constant is 1. With L = log C, as on the sheet, the same test function gives up to log 4 = 1.39.**
Old:
```latex
\le\log(1+\frac1\delta\int_K|f|^2)+1$
```
New:
```latex
\le\log(1+\frac1\delta\int_K|f|^2)+2$
```

**13. Section 3.1, after formula (2). Theorem F has stopping times with finite expectation, and the factor 2 pi L is right only for the process with generator -|d/dx|.**
Old:
```latex
here $X$ is the Cauchy process that starts at $x$, and $\theta$ runs over its stopping times.
```
New:
```latex
here $X$ is the Cauchy process with the generator $-|\frac d{dx}|$ that starts at $x$, and $\theta$ runs over its stopping times with finite expectation.
```

**14. Section 3.3, last sentence. It can be read as if the reduction and the new theorem were exceptions, that is, not new. Also, the auditor of part C writes "No new search of the literature" (if you made one yourself, keep the date).**
Old:
```latex
New as far as we can tell (short searches of 30~December 2026): all statements in the three theorems on special sets, on fixed shapes and on the gaps, except for one interval, the reduction to one set, and (short searches of 31~December 2026) the theorem ``finite unions are enough'', the last statement on (h) and the first bound in \eqref{eq:fold}.
```
New:
```latex
New as far as we can tell: the statements in the three theorems on special sets, on fixed shapes and on the gaps (except for one interval) and the reduction to one set (short searches of 30~December 2026); the theorem ``finite unions are enough'' and the first bound in \eqref{eq:fold} (short searches of 31~December 2026); the last statement on (h) (no separate search).
```

**15. Section 3.6, before "localization". False for (i) and (ii) of "any number of pieces": there E is a union of N intervals.**
Old:
```latex
Next we list results that do not use finite unions. They hold for arbitrary measurable sets.
```
New:
```latex
Next we list results that do not depend on the question on finite unions. The sets are measurable if nothing else is said.
```

**16. Section 3.6, partial results. The first statement was "reductions, (i)" with its proof in part E; the table row with this source is deleted now.**
Old:
```latex
are in part~U of \texttt{targets/abn-exponent-4} and part~V of \texttt{targets/abn-exponent-5}.
```
New:
```latex
are in part~E (the first one, \texttt{near\_intervals.md}, Proposition~13) and part~U of \texttt{targets/abn-exponent-4} and in part~V of \texttt{targets/abn-exponent-5}.
```

**17. Section 3.1, after the new theorem. Too strong: (e) and Section 3.6 have constants that do not depend on the numbers of components, for special classes.**
Old:
```latex
but nothing about its size for $M,N\to\infty$.
```
New:
```latex
but, except for special classes of sets, nothing about its size for $M,N\to\infty$.
```

**18. Section 3.12 (older sentence, now incomplete: the results of 31 December in Section 3.1 are not in a paper either).**
Old:
```latex
The results of 30~December in Sections~\ref{ss:proved} to~\ref{ss:short} are not yet in a paper.
```
New:
```latex
The results of 30 and 31~December in Sections~\ref{ss:proved} to~\ref{ss:short} are not yet in a paper.
```

**19a. Section 3.1, last statement on (h). In (h) l is the length of a component; here [a,b] is only an interval in Sigma_1.**
Old:
```latex
with $e_L,e_R$ as in \textup{(h)}, and
```
New:
```latex
with $e_L,e_R$ as in \textup{(h)} for $l=b-a$, and
```

**19b. Section 3.3, table ((ii) has its own row above).**
Old:
```latex
finite unions are enough & see Section~\ref{ss:uniform}
```
New:
```latex
finite unions are enough, (i) & see Section~\ref{ss:uniform}
```

## New fixes in the records and in the target
**20. `make_record_pairs.py` (CH), `make_status.py`, `make_yaml_pairs.py`: finding 5 and fix 8 there.**
- Old: `(four reports)` New: `(four reports for the theorem on finite unions)` [E1 and PR also contain the special set, which has its own report]
- Old: `of all steps for sets with structure at many scales,` New: `of the steps for sets with structure at many scales (one lemma on windows was given),`
- Old: `with one quoted lemma` New: `with two quoted statements`
- Old: `(level 2, one lemma quoted)` New: `(level 2, from Theorem A, two statements quoted)`
- Old: `the blind reconstruction of one step, for sets with a moderate range of scales, is not finished.` New: `the blind reconstruction is not complete: one step, for sets with a moderate range of scales, is not finished, and two lemmas on windows were quoted.`
- Old: `Section 3.6 is new written.` New: `Section 3.6 is newly written.`

**21. Pointers P4 and P5: the sentences that follow the replaced words become false** (nothing but (A) is left; (MS) and the section "Uniformity" are no longer on the sheet). Replace the longer texts:
- P4, old: `(B) constants that do not depend on K for sets Σ in K intervals of length at most K|Σ|. If (A) is given, what is left for κ* = π are pairs in which, for every K, each of the two sets has a part of relative measure more than θ(ε,K) outside of any K intervals of length at most K times its measure. The exact list, and two statements that would be sufficient, are in the section "Uniformity" of the sheet and in Section 6 of `uniformity_v2.md`.`
  New: `(B) constants that do not depend on K for sets Σ in K intervals of length at most K|Σ|: answered on 31 December 2026 in `targets/abn-exponent-7`. So only (A) is left for κ* = π. (The state before this: Section 6 of `uniformity_v2.md`.)`
- P5, old: `(B) constants that are uniform in the numbers of components: (MS) or the weaker (MS*) would settle all pairs with a moderate range of scales, if (A) is given; pairs with a very large range of scales are not covered. The exact statements are in Sections 3.2 and 3.6 of the sheet.`
  New: `(B) constants that are uniform in the numbers of components: answered on 31 December 2026 in `targets/abn-exponent-7`, for all ranges of scales. (MS) and (MS*) are not proved, but no longer needed. Question (A) is in Section 3.2 of the sheet.`

**22. AUDIT.md of `abn-exponent-7` (three cells differ from the reports).**
- Old: `auditor 2: VALID (one line added)` New: `auditor 2: VALID WITH FIXES (F1, one line: cells below the mesh)`
- Old: `part 2: Theorem 12, Lemma G, Theorem 12' PROVED, level 1, in stronger forms` New: `part 2: Theorem 12 (the reader found that n must be minimal; corrected), Lemma G, Theorem 12' PROVED, level 1, in stronger forms; the windows and Corollary 1 were not in the statements, the reader of part 3 used Corollary 1 as given`
- Old: `the same correction` New: `the same correction for .0123 and .0731; the other three numbers were not in the statements`

## Remarks (optional)
1. The status lines in the headings of two texts are out of date: ASSEMBLY_FINAL_B, "Theorems A and 9 in work" (Theorem 9 is finished, level 2); ALL_SETS_FINAL_C, "So every part has an independent proof" (not Corollary 1 of Part 4). One sentence in AUDIT.md is enough.
2. Auditor 2 asks for one sentence of credit for the principle of Step 1 (Alt, Caffarelli, J. reine angew. Math. 325 (1981), 105-144). It is neither in the texts nor on the sheet.
3. "(h) for fixed shapes and all E" in Section 3.3 is now a special case of the last statement on (h); it no longer needs a remark of the integrator (the same in problems.yaml, Y5).
4. Section 3.2, (A) is true, but the bound (i) and formula (2) also settle pairs; one could name them there.
5. INTEGRATION.md: the list is numbered 1, 2, 3, 5.
