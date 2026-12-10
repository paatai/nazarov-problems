# Paper audit 1 — paper/triangle-dissection (N230)

Auditor: paper auditor 1, 2026-12-10 (started 12:47 UTC).

**Version audited.** `main.tex` md5 `0fbc3511c019b5ceddab43aadcde3b65` (commit `e8fc9240`), working-tree `main.pdf`
md5 `3430a2d37dbf315dd8fa0e0412deceaa` (10 pages). Sources read: `targets/ROLES.md`, `targets/triangle-dissection/{AUDIT,NOTE,
constructor_A,audit_hostile_A,blind_reconstruction_A,blind_statements_A}.md`, `problems/N230-*/problem.tex`,
`paper/triangle-dissection/STATUS.md`, `code/`. All md5 sums of the sources equal those in the STATUS table.
Not opened: `AUDIT_paper_2.md`, `code_audit2/`. No git write command was run. My scripts and logs: `code_audit1/`
(listed in §6).

## Verdict: PASS WITH FIXES

The mathematics is sound. Theorems A and B are stated precisely within the grid-aligned scope. The † on
F_bary(7,21) = ∅ is handled correctly in the abstract, §1.3 and the proof of Theorem A, and Theorem B is credited as
known in substance. Every computation I reran reproduces exactly: CNF md5 sums, exact checkers, corner tests and
Laczkovich's arithmetic. The paper settles no open n and claims none.

The required fixes are wording, accuracy and attribution. Two are moderate:

- R1: one sentence says all blind cases were refuted, but one case was not.
- R2/R3: Lemma 5.2 and the abstract are false or overstated as literally written.

None of them changes a theorem. All 16 Old strings occur exactly once in `main.tex`. The paper with all fixes applied
builds cleanly (`code_audit1/check_fixes.py`, log `check_fixes_log.txt`): 4 passes, 0 errors, 0 warnings, no undefined
references, no bad boxes, no "??", 10 pages.

## Required fixes (graded: **M** = a sentence is false or overstated as written; **m** = imprecise or incomplete)

**R1 (M) §4.2.** Case a = 14 of F_bary(7,21) was not refuted. Table 2 and §1.4 say so, but this sentence says
"Every case".

Old:
```
Every case was refuted by CaDiCaL with an LRAT proof \cite{LRAT} checked by lrat-check from the drat-trim distribution (DRAT proofs checked by drat-trim for $\Fu(7,7)$).
```
New:
```
Every case except the case $a=14$ of $\Fb(7,21)$ was refuted by CaDiCaL with an LRAT proof \cite{LRAT} checked by lrat-check from the drat-trim distribution ($\Fu(7,7)$ was not split; its DRAT proofs were checked by drat-trim).
```

**R2 (M) Lemma 5.2 and its proof.** Read literally, for closed sets, a covering family with two or more copies is
never pairwise disjoint, because neighbouring copies share edges. Take P = one cell and r = 2: the hypothesis of (i)
holds, and the lemma would forbid the trivial tiling of Δ_L by cells. The families in §1.3 rightly use "pairwise
disjoint interiors".

The proof of (ii) has a second problem. A copy that only touches a cell of index r−1 along an edge can have cells of
index r+K−1, which is outside Δ_{r+K−1}. With "containing" in place of "meeting", the bound r+K−2 holds.

Four strings:

```
Old: If there is no family of pairwise disjoint copies $g(P)\subseteq W$, $g\in G$, covering
New: If there is no family of copies $g(P)\subseteq W$, $g\in G$, with pairwise disjoint interiors, covering
```
```
Old: If there is no family of pairwise disjoint copies $g(P)\subseteq\Delta_{r+K-1}$, $g\in G$, covering
New: If there is no family of copies $g(P)\subseteq\Delta_{r+K-1}$, $g\in G$, with pairwise disjoint interiors, covering
```
```
Old: are pairwise disjoint and cover $\Delta_r$
New: have pairwise disjoint interiors and cover $\Delta_r$
```
```
Old: a copy meeting a cell of index at most $r-1$
New: a copy containing a cell of index at most $r-1$
```

**R3 (M) Abstract.** Theorem B is proved only for grid-aligned tilings. The abstract's "tile no equilateral triangle
at all" drops that qualifier and so overclaims. In the first clause, "grid-aligned" qualifies the heptiamond instead of
the tiling.

Old:
```
We also show that no grid-aligned heptiamond tiles an equilateral triangle of side at most $42$, and that $22$ of the $24$ heptiamonds tile no equilateral triangle at all; this is known in substance.
```
New:
```
We also show that no heptiamond has a grid-aligned tiling of an equilateral triangle of side at most $42$, and that $22$ of the $24$ heptiamonds have no grid-aligned tiling of any equilateral triangle; this is known in substance.
```

**R4 (m) §1.2, Laczkovich (flagged item 1).** The arithmetic is right, but there are two problems:

- "The list also contains 11" reads as if 11 were on the [QA] list, which it is not.
- That 11 occurs is already public: MathOverflow question 435679 (1 Dec 2022) quotes Theorem 3.3 in the same form, and
  J. Rouse's answer lists the realised squarefree parts 11, 17, 19, 22, 23, 29, 33, ….

Reword and cite (two strings):

Old:
```
The list also contains $11$: $(x,y)=(-25,18)$ gives $158400=11\cdot120^2$ \newinpaper.
```
New:
```
Squarefree part $11$ also occurs, as do $17$ and $19$ \cite{MO22}: for example $(x,y)=(-25,18)$ gives $158400=11\cdot120^2$ \newinpaper.
```
Old:
```
\bibitem[Naz]{Naz}
```
New:
```
\bibitem[MO22]{MO22} MathOverflow question 435679 (squarefree parts of $xy(x+2y)(y+2x)$), with an answer by J.~Rouse (2022).

\bibitem[Naz]{Naz}
```

**R5 (m) §1.2, FLPT.** The criterion holds only for squarefree n > 3. The FLPT abstract omits this, but their
introduction states it. Without "squarefree" the sentence is false: for n = 4 and n = 8, the curves ±ny² = x(x−1)(x+3)
are isomorphic to those for n = 1 and n = 2, which have rank 0, yet 4 and 8 are tiling numbers.

```
Old: recall that $n>3$ is a \emph{tiling number}
New: recall that a squarefree integer $n>3$ is a \emph{tiling number}
```

**R6 (m) Remark 3.2 (flagged item 3).** The blind checker `code/code_blind_A/check.py` has the same gap as the
original write-up checker. I confirmed this: it accepts a v2_bary_5_5 record, and a v2_bary_5_30 record, in which a
tile was moved between the last two pieces and their isometries were deleted (`code_audit1/audit_checks.py`, part 4).
No verdict changes, because all 13 records list n isometries.

Old:
```
The checker in \texttt{code/} has the one-line assertion specified by the audit \newinpaper; all calibration records list exactly $n$ isometries, so their verdicts stand (\S\ref{sec:code}).
```
New:
```
The write-up's checker \texttt{check\_exact.py} in \texttt{code/} has the one-line assertion specified by the audit \newinpaper. The blind reconstruction's checker \texttt{check.py} has the same omission and is unchanged. All calibration records of both passes list exactly $n$ isometries, so their verdicts stand (\S\ref{sec:code}).
```

**R7 (m) §1.4, the verification record.** Lemma 3.1 concerns the main encoding Φ(s,n). Only the hostile audit
checked it. The blind proved the corresponding statement for its own encoding, and the AUDIT verdict does not list
Lemma 3.1 under "verified by both passes". Separately, the hostile audit checked the strip-index corner lemma, which
is Lemma 5.2(ii). Part (i) is the blind's lemma.

Two strings:

Old:
```
Theorems~\ref{thmA}(a)--(c) and~\ref{thmB} and Lemmas~\ref{lem:model} and~\ref{lem:colour} are therefore verified by both passes.
```
New:
```
Theorems~\ref{thmA}(a)--(c) and~\ref{thmB} and Lemma~\ref{lem:colour} are therefore verified by both passes; Lemma~\ref{lem:model} was checked by the hostile audit, and the blind reconstruction proved the corresponding statement for its own encoding.
```
```
Old: checked Lemmas~\ref{lem:colour}, \ref{lem:corner} and~\ref{lem:char};
New: checked Lemmas~\ref{lem:colour}, \ref{lem:corner}(ii) and~\ref{lem:char};
```

**R8 (m) §4.2, the formula description.** For tiles, `enc.py --chars` (lines 165–169) adds the same counters and
exclusion clauses for all three characters: χ_c, det and det·χ_c. The md5 sums in Table 2 identify these larger
formulas, which the text describes only for χ_c. Soundness is unaffected, because Lemma 3.3 covers all three
characters.

```
Old: that violates Lemma~\ref{lem:char}; every model
New: that violates Lemma~\ref{lem:char} (for tiles, likewise for the characters $\det$ and $\det\cdot\chi_c$); every model
```

**R9 (m) §8.** `certify.sh` only records the md5 sums in `cert_log.txt`. It is `recertify.sh` that compares against
them.

Old:
```
\texttt{certify.sh} and \texttt{recertify.sh} do this and compare md5 sums with Table~\ref{tab:main}.
```
New:
```
\texttt{certify.sh} does this and records the md5 sums of Table~\ref{tab:main}, and \texttt{recertify.sh} does it again and compares the md5 sums with these.
```

**R10 (m) §4.1.** Only the byte counts of the proofs were compared; no proof hashes were recorded. "Byte for byte"
normally means identical contents.

```
Old: The proofs of the two runs have identical sizes, byte for byte.
New: The proofs of the two runs have the same sizes in bytes; their contents were not compared.
```

**R11 (m) Proof of Theorem B(b).** The second route (SAT encodings of Lemma 5.2(ii) with r = 7, then Theorem A(a)) is
solver output without certificates. By the paper's own convention, such output is "never used in a proof". The
certified route (the blind DFS together with Lemma 5.2(i)) suffices on its own, so the second route needs a label.

```
Old: are unsatisfiable for the same $22$ heptiamonds;
New: are unsatisfiable for the same $22$ heptiamonds (solver only, without certificates; a cross-check of the first route);
```

## Optional suggestions

1. Theorem B(b): "The two exceptions are" → "The two heptiamonds not covered are". It is not known that they tile
   anything grid-aligned.
2. Remark 3.2: "Every satisfying assignment found in the project was converted…" is broader than the logged records,
   which are the 5 write-up records and the 8 blind records. Suggest "Every dissection used in this paper was
   converted…".
3. §6: "F_bary(14,7) without symmetry" was not attempted according to the record. Since F_unit(14,7) ⊆ F_bary(14,7),
   it is simply undecided. Consider "F_unit(14,7) and F_bary(14,7) (not attempted)".
4. §1.4: the blind was also given the locked problem note NOTE.md. Consider "given only the definitions of §1.3, the
   statements and the problem note".
5. R4: also add the positive pair (x,y) = (11,32), which gives 1425600 = 11·360² (the 60° triangle (825,1728,1497),
   three times the (−25,18) triangle). This avoids any reliance on signs.
6. §1.2: cite the original source of the elliptic-curve criterion, which FLPT cite as their [15] (Discrete Comput.
   Geom., 2019/20), not only FLPT.
7. §1.3: "The converse fails in general" → "The converse need not hold".
8. §8: "All files are copies of the originals except check_exact.py" → "All files in the three subdirectories are
   copies of the originals except check_exact.py". `run_checks.sh`, `rerun_helpers.py` and `rerun_log.txt` are new.
9. Reproducibility: `certify.sh`, `recertify.sh` and `run.py` hard-code solver paths under `/tmp`. One sentence in §8
   would help.
10. Theorem B proof: only the write-up and the hostile audit verified the free-polyiamond counts 1,1,1,3,4,12,24,66
    (A000577). The blind checked 24 heptiamonds and 4 pentiamonds.
11. `\begin{thebibliography}{WHH14}`: the widest label is [FLPT24]. This is cosmetic only; there are no bad boxes.

## For the coordinator

1. **Names.** "Math.SE" and "MathOverflow" appear in the bibliography ([QA16], [QA21], [MO17], and [MO22] if R4 is
   applied). The problem sheet uses the neutral "a public mathematics question-and-answer site". The [Naz] entry names
   the host as "Department of Mathematics, University of Wisconsin–Madison". That is bibliographic data, not an author
   affiliation. Please decide whether either is acceptable.
2. **The 11 of R4 is known** (MO 435679, 2022; 17 and 19 likewise). NOTE.md §3 and `problem.tex` list the Laczkovich
   squarefree parts without 11, 17 and 19; please update them and add the reference. The FLPT "squarefree" point (R5)
   also affects `problem.tex` and NOTE.md. The list of undecided n ≤ 20 (7, 11, 13, 14, 17, 19) is unaffected,
   because Laczkovich gives 11j² only for some unknown j.
3. **Novelty of Lemma 5.1.** The paper follows the hostile's finer label ("new as far as we can tell for all odd K").
   The AUDIT verdict says "KNOWN IN SUBSTANCE" for the colouring lemma, so please confirm the phrasing.
4. **Unmarked one-pass lemmas.** Lemmas 2.1 and 2.2 and Lemma 5.2 (i) and (ii) were each checked by one pass and carry
   no marker; their proofs are writer rewrites. I checked all of them (§1), so with this audit they have two checks.
   Lemma 3.3 needs no marker (flagged item 2): the hostile checked it, the blind proved it independently, and I
   verified it numerically.
5. **STATUS.md** says "All 26 steps"; `run_checks.sh` has 25 (26 s is the wall time). Running `run_checks.sh` in place
   overwrites `code/rerun_log.txt` by design. I ran it from a /tmp copy.
6. The AUDIT verdict's fix list names only the write-up checker for F4. The blind checker has the same gap (R6).

## 1. Mathematics (check item 1)

- **Definitions.** Cells U(i,j) and D(i,j), tiles (the 6 barycentric 30-60-90 triangles per cell),
  G = {x ↦ Mx + t : M ∈ D6, t ∈ Λ} (p6m), F_unit(s,n) and F_bary(s,n) (pieces with pairwise disjoint interiors,
  P_i = φ_i(P_1), φ_i ∈ G, possibly disconnected): consistent with the record and with the code (corner unit, R, F).
- **Lemma 2.1** (G acts simply transitively on tiles): correct. The stabiliser is trivial because a tile's three angles
  are distinct. The 12 tiles at a lattice point are permuted freely by the 12-element point stabiliser, hence
  transitively. The converse is also correct: an isometry mapping tiles to tiles maps the 30° vertices (= Λ) to Λ, so
  M(Λ) = Λ and M ∈ D6.
- **Lemma 2.2**: correct.
- **G′.** G′ = {f_{t′} f_t^{-1}} is complete. A brute force over all of G restricted to a window gives |G′| = 582,
  1230 and 3246 for s = 5, 7 and 11, matching the paper (`audit_checks.py`, part 2).
- **Lemma 3.1** (soundness and completeness of (C1)–(C5)): both directions are correct. The rewritten transitivity
  argument holds: each unit b is covered exactly once by (C3), using z_{id,a} = x_a and the remark that z_{g,g^{-1}b}
  is absent when g^{-1}b ∉ U. Symmetry breaking is justified by Lemma 2.1 (choose φ_1 = id and the piece containing the
  corner unit). A non-trivial stabiliser causes no double counting, by (C3). Counting n isometries in the checker
  (F4) is necessary, and the fixed line `assert len(rec["isometries"]) == n` is the only difference from the original.
- **Lemma 3.3** (character identities (p_χ − q_χ)Σ_Q ε_χ = Σ_U ε_χ): correct. I checked it exactly on all 5 write-up
  records for χ_c, det and det·χ_c (`audit_checks.py`, part 3). For example, the n = 5 record has isometries rot 0,
  rot 240, rot 240, rot 120, refl, and p − q = 5 for χ_c. The surviving-case sets follow from the identities:
  - F_b(7,7): {14, 24, 28, 42};
  - F_b(7,14): {7, 12, 14, 21};
  - F_b(7,21): {4, 8, 10, 14};
  - F_b(7,42): {2, 4, 5, 7};
  - F_u(11,11): {6, 11}.

  The case counts are 43 + 8 + 22 + 15 + 12 = 100.
- **Lemma 5.1** (colouring, K = 2m+1 odd): I re-derived the shift relations (H), (V) and (T) from the strip orderings
  and checked every step. The periods are m+1 and 2m+1 in the first variable, and m and 2m+1 in the second; the gcd
  steps hold; Kc = 0; m = 0 is treated separately. The windows are exactly the grid copies of the straight K-iamond.
  Correct.
- **Lemma 5.2** (corner tests): the logic is correct with "disjoint interiors" and "containing" (R2). The strip index is
  ι(U(a,b)) = a+b and ι(D(a,b)) = a+b+1. A copy containing a cell of index ≤ r−1 has all its cells of index
  ≤ r+K−2. Theorem B(b) uses only (i), with r ≤ 4 ≤ 7 ≤ L.
- **Theorems A and B.** The statements are precise. Theorem A is restricted to F_unit and F_bary; F_bary(7,21) = ∅
  carries † with the reason (1 of 22 cases certified by the blind) in the abstract, §1.3 and the proof. The divisor
  list of 294 is correct. Theorem B is grid-aligned and "known in substance", and the abstract is fixed by R3.
  Tables 1 and 2 agree digit for digit with `cert_log.txt`, `recert_log.txt` and the blind logs.

## 2. The writer's flagged items (check item 2)

1. **Laczkovich, squarefree part 11.** Recomputed (`audit_checks.py`, part 1, log `audit_checks_log.txt`):
   - f(−25,18) = (−25)·18·11·(−32) = 158400 = 11·120², with x+2y = 11 ≠ 0 ≠ y+2x = −32, as Theorem 3.3 is quoted.
   - The associated triangle (|x(x+2y)|, |y(y+2x)|, x²+xy+y²) = (275, 576, 499) has a 60° angle (275² − 275·576
     + 576² = 499²).
   - The point (X,Y) = (−16/9, 20/27) lies on 11Y² = X(X−1)(X+3). In the integral model v² = u(u−11)(u+33) it becomes
     (−176/9, 2420/27), which is non-integral, so by Nagell–Lutz it has infinite order. Hence E^(11) has positive
     rank, consistent with the FLPT criterion.
   - The positive pair (11,32) gives 1425600 = 11·360², so no sign convention matters.
   - Further checks: (3,2) gives 336 = 21·4², and (1,−3) gives −15, a 120° triangle (5,3,7). The squarefree parts ≤ 40
     realised with |x|,|y| ≤ 200 are 1, 5, 6, 10, 11, 13, 14, 15, 17, 21, 22, 23, 30, 33, 34, 35, 39.
   - The consequence "11j² ∈ S for some j, while 11 itself is open" is correct. The undecided list (7, 11, 13, 14, 17,
     19) and Problem 7.1 are unaffected.
   - Attribution and literature: see R4.
2. **Does the character lemma need a marker?** No: see "For the coordinator", item 4.
3. **The blind checker lacks the isometry count.** Confirmed by a negative test; see R6.
4. **Tool references.** All four are exact (checked by web search):
   - Sinz, CP 2005, LNCS 3709, 827–831;
   - Wetzler–Heule–Hunt Jr., SAT 2014, LNCS 8561, 422–429;
   - Cruz-Filipe–Heule–Hunt Jr.–Kaufmann–Schneider-Kamp, CADE 26, LNCS 10395 (2017), 220–236;
   - Biere–Faller–Fazekas–Fleury–Froleyks–Pollitt, "CaDiCaL 2.0", CAV 2024, LNCS 14681, 133–152.

   The run used CaDiCaL 3.1.0, and citing the 2.0 tool paper is standard. The DOI and pages of [Lac95] are right
   (Discrete Math. 140 (1995) 79–94), and the FLPT title and arXiv number are right.
5. **The writer's rewrites.** The proofs of Lemmas 2.1, 2.2, 3.1, 3.3, 5.1 and 5.2 and the descriptions in §§4 and 8
   were checked against the record. The issues found are R1, R2, R6–R11; no mathematical error was found.

## 3. Literature and honesty (check item 3)

- **The quote and its location.** The quote matches the problem sheet word for word (problem 2 of Nazarov's page; the
  2006-09-02, 2008-08-28 and 2010-06-16 captures are identical). The URL is correctly omitted.
- **Known results.** k², 2k², 3k², 5k², 6k², 10k², 15k² and 30k² ∈ S, and Laczkovich's multiples, are cited (the [QA]
  list, now with R4). The public unrefereed straight-heptiamond tilings giving 7j² for j ≥ 36 are credited to
  Damásdi and Sicherman and labelled "public but unrefereed". The prime results of Beeson for triangular pieces and the
  FLPT criterion are cited (FLPT fixed by R5).
- **No overclaim.** No open n is claimed: 7 ∈ S is stated as open; §6 "What is not claimed" is accurate; Theorem A is
  limited to grid families; F_bary(7,21) has the †. The one overstatement is the abstract's "at all" (R3).

## 4. Code (check item 4)

`code_audit1/audit_rerun.sh` copies `code/` to a fresh `mktemp -d /tmp/tri-audit1-XXXXXX` and does three things:

- runs the paper's `run_checks.sh` inside the copy, so its log stays in /tmp;
- regenerates the six main CNFs directly with `sat_model.py dimacs`;
- runs the blind encoder for its seven base formulas.

Log: `code_audit1/audit_rerun_log.txt`. Wall time 35 s, one core, `nice -n 10`. I did not rerun the long solver runs.

- **Main CNFs.** The headers and md5 sums of all six equal Table 1 and STATUS.md:
  - unit(7,7): 47703/167428, `19d39bf2…`;
  - bary(7,7): `9e4bb751…`;
  - bary(7,14): `0a341a9a…`;
  - bary(7,21): `29ddb818…`;
  - bary(7,42): `9d662f08…`;
  - unit(11,11): `350d4f01…`.
- **Blind encoder.** The headers and md5 sums of F_unit(7,7) (both variants) and of the five `--chars` bases equal
  Table 2 and STATUS.md. All 100 case CNFs (43 + 8 + 22 + 15 + 12) match `results_cases.txt`, and so do the 12
  heptiamond tiling CNFs.
- **Exact checkers.**
  - `check_exact.py` (with the F4 line) accepts the five records.
  - `test_check_exact.py` accepts 5 and rejects 7, including the two omitted-isometry records.
  - The blind `check.py` accepts its 8 records.
  - For all 13 records, n = number of pieces = number of isometries.
  - My own negative test of the blind checker is R6.
- **Corner tests.**
  - The write-up's `wedge_test.py 7 7` leaves #16 and #22.
  - The hostile's `my_corner_test.py 7 7` leaves 2 of 24.
  - The blind DFS: 22 heptiamonds fail at first r = 1, 2, 3, 4 (12, 2, 4 and 4 of them); the survivors are [0, 9].
- `run_checks.sh`: 25 steps, all exit 0 (see "For the coordinator", item 5).
- **File sizes.** All files in `code/` (328 KB in total; the largest is < 17 KB) and in `code_audit1/` are < 1 MB.

## 5. Build (check item 5)

Four `pdflatex` passes in `/tmp/tri-audit1-build-25vhLA`, each exiting with 0:

- 0 errors and 0 LaTeX or package warnings (the only "warning" match is the infwarerr package banner);
- no undefined references, no "??", no overfull or underfull boxes; 10 pages.

Metadata and text:

- pdfinfo: Title is correct, Author is exactly "Curated by Paata Ivanisvili", and Creator and Producer are empty. The
  author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` is exact.
- "This work was done with Grok Bot and Cursor agents." occurs exactly once (line 343, and once in the PDF text).
- No e-mail addresses, no URLs, and no author affiliations.
- Product names are limited to the tools needed for reproducibility (CaDiCaL, drat-trim, lrat-check, DRAT, LRAT).
  For the site names in the bibliography, see "For the coordinator", item 1.

The patched build (all of R1–R11 applied, by `check_fixes.py`) is equally clean.

## 6. Files in `code_audit1/`

- `audit_rerun.sh`, `audit_rerun_log.txt`: the reruns of §4.
- `audit_checks.py`, `audit_checks_log.txt`: Laczkovich and elliptic-curve checks; the brute-force |G′|; the
  calibration isometries and Lemma 3.3 on the records; the negative test of the blind checker.
- `check_fixes.py`, `check_fixes_log.txt`: each Old occurs exactly once; all fixes applied to a /tmp copy and built
  with four passes.

## Confirmation of revision 1

Auditor 1, 2026-12-10 13:10 UTC. **Result: PASS.**

**Version checked.** `main.tex` md5 `03d44e00d34b89d14b3d333c8c6bd9fc`, which equals the blob in commit `2a099878`;
working-tree `main.pdf` md5 `32b87c7b0a862d0ac9a7a5212833b228`, 10 pages. Following "edit only your report", the
script is outside the repository: `/tmp/tri-confirm1/confirm_rev1.py`. It reuses the fix list in
`code_audit1/check_fixes.py` without modifying it.

**(a) My fixes are in place.**

- These 13 strings are in exactly as I specified: R1, R2 (all four strings), R3, R4 (sentence and `[MO22]` bibitem),
  R5, R6, R7 (second string), R8 and R10. Each New occurs once in revision 1, and no Old remains. The one apparent
  exception is `\bibitem[Naz]{Naz}`, which R4's New deliberately keeps.
- The other three are in audit 2's wording, and each makes my point:
  - R7, first string: Lemma 3.1 is no longer listed as verified by both passes. It is now "checked by the hostile
    audit", and the blind "proved the same statement for its own encoding" (§4.2 says the same).
  - R9: `certify.sh` "records the md5 sums in `cert_log.txt`", and `recertify.sh` "also compares them".
  - R11: the second route of Theorem B(b) is "As a cross-check … (solver only, without certificate)".

**(b) The other changes are correct.** I checked each against the record and the code:

- **§1.4.** "Which did not see the write-up" matches the blind's level-1 input (`blind_statements_A.md`), and §4
  states the analogue of Lemma 3.1.
- **Remark 3.2.** "Every dissection reported in this paper (the calibrations below) … checked by an exact checker"
  is accurate. The only dissections the paper reports are in the Calibration paragraph:
  - F_bary(5,n) for n = 5, 10, 15, 30, from both passes;
  - the straight-pentiamond tiling of Δ_30 (n = 180), which the hostile audit also confirmed lists 180 isometries
    (`audit_hostile_A.md`, line 175).

  So my R6 sentence, "All calibration records of both passes list exactly n isometries", holds for that record too.
- **§4.3.** The new text says the second encoding uses ladder and totalizer encodings from the same library as the
  main encoding. This is correct:
  - `constructor_A.md` (line 159) gives ladder at-most-one, totalizer cardinalities and Glucose 4;
  - `audit_hostile_A.md` (line 156) says "pysat's ladder and totalizer encodings, the same library";
  - the main encoding uses the sequential counter (`sat_model.py`, lines 101–105).

  The old text ("shares the cardinality encodings") was wrong.
- **Theorem B(b)** reads correctly.
- **§8.**
  - `certify.sh` appends its summary to `cert_log.txt` and compares nothing.
  - `recertify.sh` compares the md5 sums with `cert_log.txt`.
  - The tool paths are set at the top of `certify.sh` and `recertify.sh` (`CAD`, `DT`) and of `run.py` (`CADICAL`,
    `DRATTRIM`, `LRATCHECK`).
  - lrat-check is compiled from `lrat-check.c` of the drat-trim distribution.

**(c) Nothing else changed.** I applied my 13 exact replacements to the audited file (`e8fc9240`) and diffed the
result word by word against revision 1. What remains is 20 word-level hunks, all inside exactly five sentences:
§1.4, the first sentence of Remark 3.2, §4.3, Theorem B(b) and §8. In `paper/triangle-dissection/` between `e8fc9240`
and `2a099878`, apart from the audit reports and audit folders, only `main.tex` and `STATUS.md` changed. `code/` is
unchanged.

**(d) Build.** Four `pdflatex` passes in the fresh directory `/tmp/tri-confirm1-build-WJmmtR`:

- every pass exits with 0; 10 pages;
- 0 errors and 0 LaTeX or package warnings (the only "warning" match is the infwarerr banner);
- no undefined references, no overfull or underfull boxes, no "??".

The `pdftotext` output of the fresh PDF is **identical** to that of the working-tree `main.pdf`. pdfinfo gives Author
"Curated by Paata Ivanisvili" with Creator and Producer empty, and the acknowledgment occurs exactly once.
