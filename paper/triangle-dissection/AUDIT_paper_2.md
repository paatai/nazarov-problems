# Paper audit 2 — `paper/triangle-dissection/` (N230)

Auditor: paper auditor 2. Audited files: `main.tex` md5 `0fbc3511c019b5ceddab43aadcde3b65` (commit `e8fc9240`),
working-tree `main.pdf` md5 `3430a2d37dbf315dd8fa0e0412deceaa` (both confirmed at the start). Scripts of this audit:
`paper/triangle-dissection/code_audit2/` (`indep_enum.py`, `compare.py`, `run_compare.sh`, `misc_checks.py`, `oldcheck.py`, logs).
Not opened: `AUDIT_paper_1.md`, `code_audit1/`. No git write command; nothing outside this report and `code_audit2/` was written.

## Verdict: PASS WITH FIXES

The mathematics, the core reduction (Lemma 3.4), the statements of Theorems A and B, the markers † and ‡, Tables 1 and 2, the
literature, the build and the formalities are correct. Five minor required fixes concern accuracy of the verification record (two
places claim more than the record shows), one wrong description of the write-up's second encoding, and incomplete
regeneration instructions. None affects a theorem.

## 1. Independent check of the core reduction (done before reading the paper's proof)

**By hand.** From `code_A/sat_model.py` (generator of the six certified CNFs) and the definitions only. Variables `x_a` (unit a in
the prototype Q), `u_g` for g in G' (elements of G mapping some tile of Delta_s onto a tile of Delta_s), `z_{g,a} <-> u_g & x_a`
(`z_{id,a} = x_a`); clauses `-u_g | -x_a` if g(a) lies outside; every unit b covered exactly once by the z's with g(a) = b;
`sum x = k`, `sum u = n` (sequential counters); unit clauses `u_id`, `x_{a0}` (a0 = the tile of U(0,0) with vertices 0 and e1/2,
resp. the cell U(0,0)). Soundness: a model gives n elements whose images of Q are disjoint and cover every unit once, so their unions
form a member of the family. Completeness: take the piece containing a0 as prototype (phi_i -> phi_i phi_j^{-1}, still in G);
distinct pieces give distinct isometries, and each lies in G' because it maps a non-empty set of units into Delta_s. The only
symmetry breaking is (u_id, x_{a0}), and it loses no generality. A piece with stabiliser H gives |H|^{n-1} models per
dissection, never 0. The paper's Lemma 3.4 and its proof, read afterwards, say exactly this; clauses (C1)–(C5) match the code.

**By computer.** `indep_enum.py` is an exhaustive enumerator written from scratch, with no SAT solver and no code from `code/`:
- its own coordinates (Cartesian (X/12, Y·√3/12), not the lattice basis of `kgrid.py`);
- its own D6, and group elements derived from unit-to-unit maps, with assertions that each tile pair has exactly 1 map and each
  cell pair exactly 6;
- a depth-first search that reaches every pair (S, F) (prototype, isometry set) exactly once.

It counts these pairs and the distinct dissections, and checks that #pairs = Σ over dissections of |Stab(P)|^(n−1).
`compare.py` imports the paper's `Model` read-only and counts the paper's CNF models projected onto (x, u), using blocking clauses.
All 15 instances agree exactly. They were run with the anchor at vertex 0 and again at the top vertex; both give the same counts,
which confirms that the choice of corner does not matter:

| instance | paper CNF, projected models | independent (S,F) pairs | dissections |
|---|---|---|---|
| Fb(2,n), n = 2,3,4,6,8,12,24 | 6144, 2430, 216, 216, 2430, 6144, 1 | same | 6128, 2187, 1, 216, 244, 3, 1 |
| Fb(3,54) | 1 | 1 | 1 |
| Fu(2,2), Fu(2,4), Fu(3,3) | 0, 216, 18 | same | 0, 1, 9 |
| Fu(4,2), Fu(4,4), Fu(4,8) | 0, 216, 1536 | same | 0, 1, 12 |
| Fu(5,5) | 0 | 0 | 0 |

SAT status also agrees on Fb(3,n) for n = 2,3,6,9,18,27 and on Fb(4,2) and Fb(4,3) (`compare_status_log.txt`). I stopped the rest of
that batch because my search is slow at side 4. A solver-free run on Fu(6,18), to be followed by Fu(7,7), was started but stopped at
the time box with no result. Nothing in this report rests on it. The independent geometry gives |G'| = 1230 (s = 7, both families) and 3246 (s = 11),
as stated in §3. The empty cases Fu(2,2), Fu(4,2), Fu(5,5) agree with §4.3.

**Rest of §§2–3, checked line by line.** Lemma 2.1 holds, including the converse (an isometry preserving the tiles preserves Λ, the
set of 30° vertices, so it lies in G). Lemma 2.2 holds (interior points of a unit lie in no other unit; the union of unit boundaries
is nowhere dense). The definition of G' and the cell remark hold. In Lemma 3.3 the signs, the right-hand sides s, 6s, 0 and the
F_bary(7,7) list are correct. I recomputed the surviving blind cases from (2P−n)(2a−k) = Σε, with 1 ≤ P ≤ n and a ≥ 1:
{14,24,28,42}, {7,12,14,21}, {4,8,10,14} (P = 12 at a = 14), {2,4,5,7} and {6,11}. All match Table 2.

## 2. Statements and markers versus the record

- **Theorem A** matches the coordinator's verdict. Parts (a)–(c) are by both passes; (d) carries † everywhere: abstract, §1.3,
  proof, §7. No sentence presents (d) as checked by two passes.
- **Theorem B** is stated "known in substance" in §1.4, as the record says. The divisor discussion after Theorem A is correct:
  {7,14,21,42} are the divisors of 294 whose squarefree part contains 7, and the other eight are realised by halves, thirds and
  sixths of Δ_7 and of the cells.
- **Not claimed (§6).** The symmetric families are restricted to "exactly one invariant piece" and to the stated orbit type. The
  tilted families and the 11-iamonds are marked [numerical]. The numbers match the record (376 MB, 33 min, 1230, 1186).
- **Proofs.** Lemma 5.1 checks: the strip formulas, (H)/(V)/(T), the periods and the gcd steps, and m = 0. Lemma 5.2 (i) and (ii)
  check, including the index bound r+K−2. The free K-iamond counts 1,1,1,3,4,12,24,66 are correct.
- **Literature.** 7j² ∈ S for j ≥ 36 (7j ≥ 252) is presented as public but unrefereed, together with the side ≤ 49 solver claim.
  The undecided n ≤ 20 are {7,11,13,14,17,19}, which is correct. SWW91 is stated correctly.
- **Laczkovich's theorem and 11 (‡).** With Theorem 3.3 as quoted in the problem sheet, (x,y) = (−25,18) gives x+2y = 11 ≠ 0,
  y+2x = −32 ≠ 0 and |xy(x+2y)(y+2x)| = 450·11·32 = 158400 = 11·120². This is the smallest |x|,|y| that gives squarefree part 11;
  13 comes from (−9,−8) and 17 from (−17,9), and 7 and 19 do not occur for |x|,|y| ≤ 60.
- **Consistency check of the 11 claim.** 11y² = x(x−1)(x+3) has the point (−16/9, 20/27). In the integral model
  Y² = X(X−11)(X+33) its X-coordinate −176/9 is not an integer, so by Nagell–Lutz the point is not torsion. The rank is therefore
  positive, and 11 is a tiling number by the criterion of [FLPT], consistent with ‡.

## 3. Reproducibility

- **Rerun of the paper's checks.** I ran `run_checks.sh` from a copy in `/tmp/audit2-rerun-Y01LTm`, so the original
  `rerun_log.txt` was not touched.
  - All 25 steps exit 0, with no MISMATCH, BAD or traceback.
  - The six main CNFs reproduce their md5 sums and headers.
  - The two blind F_unit(7,7) CNFs and the five blind `--chars` bases match, as do all 100 case CNFs and the 12 heptiamond
    tiling CNFs.
  - `check_exact.py` accepts the 5 records, and `test_check_exact.py` behaves as described (12 records).
  - The blind `check.py` accepts its 8 records, and the corner tests give 22 failures at r = 1,2,3,4 (12, 2, 4, 4).
- **Code folder.** No file exceeds 1 MB (largest 16.6 KB).
- **Tables.** Table 1 matches `cert_log.txt` and `recert_log.txt` digit for digit, and Table 2 matches
  `blind_reconstruction_A.md` §3.
- **Gaps in the regeneration paragraph of §8.**
  - `certify.sh` does not compare md5 sums; it only records them. Only `recertify.sh` compares.
  - `certify.sh`, `recertify.sh` and `run.py` hard-code `/tmp/cadical/build/cadical`, `/tmp/drat-trim/drat-trim` and
    `/tmp/blindA/lrat-check`, and the paper does not say so (fix R4).
  - Otherwise the commands and interfaces are correct: `sat_model.py dimacs s n mode out.cnf`, `enc.py … --out … --chars`,
    `cases.py BASE PREFIX`, and `run.py CNF --lrat`.

## 4. Build and formalities

- **Build.** Four pdflatex passes in `/tmp/audit2-build-LKUL8J` all exit 0. The log has 0 errors and 0 warnings (the only grep
  hit is the `infwarerr` package banner), no undefined references or citations, and no overfull or underfull boxes. `pdftotext`
  shows no "??".
- **PDF.** The text of the committed `main.pdf` is identical to my build. It has 10 pages, and its metadata give Author
  "Curated by Paata Ivanisvili" and empty Creator/Producer.
- **Author and acknowledgment.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. The acknowledgment sentence is exact and
  occurs once, and it is the only place "an AI assistant" or "an AI assistant" appears.
- **No contact data.** There are no `\url`, http, www, @, `\email`, `\address` or `\thanks`. The tool names are CaDiCaL, drat-trim
  and lrat-check.
- **Borderline names.** "Math.SE" (twice) and "MathOverflow" (once) appear in the bibliography. The problem sheet itself uses the
  neutral form for [QA]; see the coordinator items.
- **Bibliography, checked online.** Crossref confirms Lac95, SWW91, Pat17 and the four tool papers that STATUS says were added
  from memory (CaDiCaL 2.0, CAV 2024, 133–152; CADE 26, 220–236; CP 2005, 827–831; SAT 2014, 422–429): titles, authors, volumes,
  pages, years and DOIs. The arXiv pages confirm 1811.09723, 1812.07014 (Beeson, v1–v4), 2607.19572 (Beeson, 2026) and
  2405.11132 (Feng, Liu, Pan, Tian).

## 5. Required fixes (each Old occurs exactly once in `main.tex`; checked by `code_audit2/oldcheck.py`)

**R1 (minor; marker accuracy, §1.4).** The blind pass was level 1 and never saw the write-up's encoding, so it did not verify
Lemma 3.4. It proved the analogue for its own encoding. The verdict's "both passes" list does not contain the lemma.
- Old: `Theorems~\ref{thmA}(a)--(c) and~\ref{thmB} and Lemmas~\ref{lem:model} and~\ref{lem:colour} are therefore verified by both passes.`
- New: `Theorems~\ref{thmA}(a)--(c) and~\ref{thmB} and Lemma~\ref{lem:colour} are therefore verified by both passes. Lemma~\ref{lem:model} was checked by the hostile audit; the blind reconstruction, which did not see the write-up, proved the same statement for its own encoding (\S\ref{sec:cert}).`

**R2 (minor; proof of Theorem B(b) uses solver output).** `wedge_test.py` (CaDiCaL) and `my_corner_test.py` (MiniSat) produce no
certificate. Under the paper's own rule ("[numerical] … never used in a proof"), route (ii) can only be a cross-check. The proof
stays complete through the blind pass's solver-free search for Lemma 5.2(i).
- Old: `In the write-up and in the hostile audit, two different SAT encodings of the hypothesis of Lemma~\ref{lem:corner}(ii) with $r=7$ are unsatisfiable for the same $22$ heptiamonds;`
- New: `As a cross-check, in the write-up and in the hostile audit two different SAT encodings of the hypothesis of Lemma~\ref{lem:corner}(ii) with $r=7$ are unsatisfiable for the same $22$ heptiamonds (solver only, without certificate);`

**R3 (minor; factual, §4.3).** The write-up's `indep_model.py` uses ladder and totalizer encodings, not the sequential counters of
Φ (constructor_A.md §7(ii); hostile F7 says it shares the pysat *library*).
- Old: `it shares the cardinality encodings with the main encoding.`
- New: `its cardinality constraints use other encodings (ladder and totalizer) from the same library as the main encoding.`

**R4 (minor; reproducibility, §8).**
- Old: `\texttt{certify.sh} and \texttt{recertify.sh} do this and compare md5 sums with Table~\ref{tab:main}.`
- New: `\texttt{certify.sh} does this and records the md5 sums in \texttt{cert\_log.txt}, and \texttt{recertify.sh} also compares them with that log, whose values are those of Table~\ref{tab:main}; these scripts and \texttt{run.py} expect CaDiCaL, drat-trim and lrat-check (compiled from the drat-trim distribution) at the paths set at their top.`

**R5 (minor; overstatement, Remark 3.2).** Many satisfying assignments in the project were never exact-checked. Examples are the 24
satisfiable brute-force comparison instances and the corner-test solutions of the two surviving heptiamonds. The write-up's
actual claim (§11) covers every dissection produced.
- Old: `Every satisfying assignment found in the project was converted into an explicit dissection and checked by an exact checker with arithmetic in $\Q(\sqrt3)$.`
- New: `Every dissection reported in this paper (the calibrations below) was converted from a satisfying assignment into an explicit list of triangles and checked by an exact checker with arithmetic in $\Q(\sqrt3)$.`

## 6. Optional suggestions

- O1 (§4.1). Old `The proofs of the two runs have identical sizes, byte for byte.` → New `The proofs of the two runs have the
  same size in bytes.` The proofs were deleted, and only their sizes were compared.
- O2 (§1.4, after R1). Lemmas 2.1, 2.2 and 5.2 are elementary, and each was checked by only one of the passes: Lemma 2.1 by the
  hostile, Lemma 2.2 by the blind, Lemma 5.2(i) by the blind and (ii) by the hostile. One clause saying so would complete the
  record. I checked all three.
- O3 (§8). Say that `sat_model.py` must be run inside `code_A/`, which it needs for `kgrid.py`.

## 7. For the coordinator

1. **"Math.SE" and "MathOverflow" in [QA16], [QA21] and [MO17].** These are site names of a technology company's network. The
   problem sheet writes [QA] neutrally but keeps "MathOverflow" and "Mathematics Stack Exchange". You should decide whether the
   writing rule applies to them. If it does, here are neutral replacements (each Old occurs once):
   - `Math.SE question 1838617 (2016)` → `question 1838617 on a public mathematics question-and-answer site (2016)`
   - `\bibitem[QA21]{QA2} Math.SE question 2215781` → `\bibitem[QA21]{QA2} Question 2215781 on a public mathematics question-and-answer site`
   - `MathOverflow question 267095 (2017)` → `question 267095 on a public research-mathematics question-and-answer site (2017)`
2. **Theorem B(b), "both passes".** The hostile pass's confirmation of B(b) is solver-only: a SAT corner test with r = 7, plus
   Theorem A(a). The exhaustive solver-free route is the blind pass's alone. The verdict counts B(b) as verified by both passes;
   with R2 the paper states this accurately.
3. **STATUS.md** says "All 26 steps exit 0". `run_checks.sh` has 25 steps (26 s is the wall time). The paper itself is correct.
4. **Lemma 3.3 needs no †.** It was checked in the write-up's form by the hostile pass and proved as the blind pass's Lemma 2.2,
   and I re-derived all the case lists from it.
5. **The ‡ items are now checked by this audit.** These are the value 158400 = 11·120² (plus the Feng–Liu–Pan–Tian consistency
   check above), the fixed `check_exact.py` (it rejects the omitted-isometry records), and the reruns. The ‡ marker can stay,
   since it records provenance, or you can note this audit.

## Confirmation of revision 1 (2026-12-10, 13:10–13:20 UTC)

**Verdict: PASS.**

**Files.** `main.tex` md5 `03d44e00d34b89d14b3d333c8c6bd9fc`, the same as `git show 2a099878:…/main.tex`. Working-tree `main.pdf` md5
`32b87c7b0a862d0ac9a7a5212833b228`, 10 pages. The audited version was `0fbc3511…` (`e8fc9240`). Between the two commits nothing under
`paper/triangle-dissection/code/` changed. In `main.tex` 13 lines were modified and 2 added (the [MO22] item and a blank line).

**(a) My fixes R1–R5 are in place exactly.** `code_audit2/newcheck_rev1.py` reports each Old string 0 times and each New string
exactly once. My optional O1 was applied in an equivalent form ("the same sizes in bytes; their contents were not compared").

**(b) The other changes are correct.**
- **Abstract.** The new heptiamond sentence (grid-aligned tilings, side ≤ 42; 22 of 24 have no grid-aligned tiling of any
  equilateral triangle) matches Theorem B.
- **§1.2, squarefree parts 11, 17, 19 and [MO22].** MathOverflow question 435679 is titled "Squarefree parts of integers of the
  form xy(x+2y)(y+2x)". It was asked on 2022-12-01, and Jeremy Rouse answered it on 2022-12-01. The question body quotes
  Laczkovich's Theorem 3.3 and lists 11, 17 and 19 among the realisable squarefree parts for |x|,|y| < 10000, with smallest
  solution (578, −225) for 19. The bibliographic entry (question number, topic, answerer, year) is accurate, and it is placed
  alphabetically between [MO17] and [Naz]. I recomputed all three examples. Each satisfies x+2y ≠ 0 ≠ y+2x:
  - (578, −225) gives 15497798400 = 19·28560²;
  - (−17, 9) gives 3825 = 17·15²;
  - (−25, 18) gives 158400 = 11·120².
- **FLPT for squarefree n > 3.** The arXiv abstract states the criterion for "an integer n > 3". The squarefree form is the correct
  reading: n = 4 is a tiling number, but its curves are isomorphic to ±y² = x(x−1)(x+3), which have rank 0. The change is right.
- **Remark 3.2.** It is true that the blind `check.py` has the same omission: it loops over `isos` with no count check against
  `len(pieces)`. The rerun's `counts` step shows 5 + 8 records with n isometries. Optional wording: "of both passes" means the
  write-up's and the blind's records, and the hostile pass has none, so "all calibration records in `code/`" would be more exact.
  The statement is true either way.
- **§1.4.** Lemma 5.2(ii) for the hostile pass agrees with the record.
- **§4.2.**
  - "(for tiles, likewise for the characters det and det·χ_c)" agrees with `enc.py`. For `bary` it builds counters, the bounds
    P ≤ n and A ≤ k, and the exclusion clauses for the characters `ud`, `ch` (det) and `pr` (det·χ_ud).
  - "Every case except the case a = 14 of F_bary(7,21)" and "F_unit(7,7) was not split; its DRAT proofs (v1, v2) were checked
    by drat-trim" agree with the blind record.
- **Lemma 5.2 and its proof.** "with pairwise disjoint interiors" is correct. In (ii), "a copy containing a cell" is the needed
  correction: a copy that only touches a cell of index r−1 at a vertex can reach index r+K−1, outside Δ_{r+K−1}.
- **STATUS.md** now says 25 steps.

**(c) Nothing else changed.** The word-level diff consists of exactly the 18 listed replacements.

**(d) Fresh build** in `/tmp/audit2-rev1-build-uCX7Sv`.
- Four pdflatex passes all exit 0: 0 errors, 0 warnings (excluding the `infwarerr` banner), 0 undefined references or
  citations, 0 overfull or underfull boxes, and no "??".
- 10 pages; Author "Curated by Paata Ivanisvili"; empty Creator and Producer.
- The `pdftotext` output is identical to that of the working-tree `main.pdf`.
- The acknowledgment sentence occurs once and is the only mention of an AI assistant or an AI assistant. There are no URLs, e-mails or `\thanks`.
