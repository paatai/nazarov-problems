## Version 1.3 (15:10 PT, 29 December 2026): every multiple of 3 is admissible (others); the paper stays FINAL

The abstract and Section 1.2 say that S contains every multiple of 3, by public texts of others of 27 December 2026: two manuscripts of the account yingqi-z20 (unrefereed; read by one reader of this project, no error found) and a second proof of the account dtq1997, checked by a proof assistant (which we did not run). In particular 21 ∈ S, although Theorem A(d) excludes 21 pieces of the special kind studied here. The undecided values up to 20 are the same as before. Two new references. No theorem, proof or number of a statement changed. **The new sentences were not read by the paper auditors.** The paper stays FINAL. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `8272b3f61c3911aa26d5fa78b7bb3b46`, `main.pdf` md5 `1a408fe8d32f18be28f29094454b8598`, 10 pages (as before). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `4c02451175831faf79ce2b1b25658430`, `main.pdf` md5 `508ea764ba16c7b77301265c186b58b3`; the md5 sums and page numbers further below belong to it or to older versions.

**22 December 2026, 22:48 PT: outdated status sentences corrected.** Section 1.2, last item: congruent convex pieces are now excluded for p and 2p with a prime p ≥ 5 (`paper/congruent-convex-pieces`, Theorem 2), not only for 5; one reference. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 4c02451175831faf79ce2b1b25658430, `main.pdf` md5 508ea764ba16c7b77301265c186b58b3, 10 pages. Old and new text: `REVISIONS.md`.

## Version 1.2 (03:09 PT, 22 December 2026): five congruent convex pieces are impossible (He, unrefereed); a withdrawn reference; the paper stays FINAL

Section 1.2 no longer says that no impossibility result is known for polygonal pieces: by an unrefereed manuscript of Z. He (10 December 2026) an equilateral triangle cannot be cut into 5 congruent convex pieces. It also says that the paper [Bee26] on isosceles triangles was withdrawn, and names Bonfioli's proof. Two references added.
No theorem, proof or number of a statement changed. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.2". 10 pages. `main.tex` md5 `7744ab67955ba885e2668c7befa7606c`, `main.pdf` md5 `2fbc027948bad3d91568f1d4f004d60b`.

## Version 1.1 (01:01 PT, 22 December 2026): one credit added (Ferudun, OEIS A397706); the paper stays FINAL

For connected pieces, parts (a) and (c) of Theorem A are contained in an earlier computation of A. Ferudun (sequence A397706 in the On-Line Encyclopedia of Integer Sequences, 29 September 2026), which counts the tilings of the triangle of side n by n congruent polyiamonds moved by symmetries of the grid; there are none for n = 7 and n = 11. For disconnected cell-made pieces and for tile-made pieces nothing earlier is known to us. The paragraph on credits and novelty says so; one reference added.
No theorem, proof or number changed. The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
10 pages. `main.tex` md5 `d9dcbc7230cb5cc8b6f72803004cb328`, `main.pdf` md5 `e3bf0682412872b2c174098c316c5438`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
Version 1, the text before: `main.tex` md5 `03d44e00d34b89d14b3d333c8c6bd9fc`, `main.pdf` md5 `32b87c7b0a862d0ac9a7a5212833b228`; its record follows. The paper stays FINAL.

# **FINAL (version 1; 2026-12-10 13:13 UTC)**: both paper audits confirmed revision 1 (PASS, PASS); `main.tex` md5 `03d44e00d34b89d14b3d333c8c6bd9fc`,
# `main.pdf` md5 `32b87c7b0a862d0ac9a7a5212833b228`, 10 pages; main.pdf committed. Paper 98.

## Version 1, revision 1 (coordinator, 2026-12-10 13:10 UTC) — confirmed by both paper auditors (PASS, PASS)

Both paper audits: PASS WITH FIXES (audit 1 `AUDIT_paper_1.md`: R1–R11; audit 2 `AUDIT_paper_2.md`: R1–R5); no theorem affected. Revision 1 = 18 exact
replacements (each Old occurred once), merging both audits: §4.2 case a = 14 of F_bary(7,21) not refuted (a1 R1); Lemma 5.2 'pairwise disjoint interiors' and
'containing' (a1 R2, four strings); abstract 'no grid-aligned tiling' (a1 R3); squarefree parts 11, 17, 19 occur, with [MO22] (a1 R4); FLPT 'squarefree integer'
(a1 R5); Remark 3.2: the blind checker has the same omission (a1 R6) and 'every dissection reported in this paper' (a2 R5); §1.4 verification sentence (a1 R7 =
a2 R1, audit 2's wording) and 'Lemma 5.2(ii)' (a1 R7); §4.2 characters det and det·χ_c (a1 R8); §8 certify/recertify roles and tool paths (a1 R9 = a2 R4,
audit 2's wording); §4.1 'same sizes in bytes' (a1 R10); Theorem B(b) second route 'as a cross-check … solver only, without certificate' (a1 R11 = a2 R2, audit 2's
wording); §4.3 ladder and totalizer encodings (a2 R3). STATUS: '25 steps'. Coordinator decision: Math.SE / MathOverflow question citations kept.
`main.tex` md5 `03d44e00d34b89d14b3d333c8c6bd9fc`; `main.pdf` md5 `32b87c7b0a862d0ac9a7a5212833b228`; clean four-pass build.

# STATUS — paper/triangle-dissection

Status: **Version 1: written, not yet audited** (2026-12-10). `main.tex` md5 `0fbc3511c019b5ceddab43aadcde3b65`,
`main.pdf` md5 `3430a2d37dbf315dd8fa0e0412deceaa`, **10 pages**. Not committed: the writer ran no git command that writes.
Nothing under `targets/` was edited.

- Title: *Congruent dissections of the equilateral triangle: certified impossibility for grid-aligned pieces*
- Problem: N230 (W001-Q2), Nazarov's "Unsolved problems" web page, problem 2 (quoted verbatim in §1.1): for which n can an
  equilateral triangle be divided into n congruent polygons (not necessarily connected)? **Not solved.** The paper follows
  the coordinator's verdict (`targets/triangle-dissection/AUDIT.md`, "Coordinator's verdict"): N230 PARTIAL (modest).
- Main results: **Theorem A** (a) F_unit(7,7) = ∅; (b) F_bary(7,n) = ∅ for n = 7, 14, 42; (c) F_unit(11,11) = ∅;
  (d) † F_bary(7,21) = ∅. **Theorem B** (a) no heptiamond has a grid-aligned tiling of Δ_L, L ≤ 42; (b) 22 of the 24
  heptiamonds have no grid-aligned tiling of any Δ_L (exceptions: straight and zigzag). Lemmas 3.1 (encoding sound and
  complete), 5.1 (no colouring obstruction for straight (2m+1)-iamonds), 5.2 (corner test, grid-aligned), 3.3 (character
  identities).
- Formalities: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}`; unnumbered
  "Acknowledgments" subsection with exactly the prescribed acknowledgment sentence (once). A grep of `main.tex`
  for URL patterns, `\url`, `\email`, `\address`, `\thanks`, "@", company/product names finds only the acknowledgment line.
  Tool names in the paper: CaDiCaL, drat-trim, lrat-check (and the file names of the scripts). "Math.SE" and "MathOverflow"
  appear only with question numbers. No URLs; arXiv numbers and DOIs only in the bibliography.
- Build: pdfTeX (TeX Live 2023), four passes in the fresh directory `/tmp/tri-paper-build-d12jPO`; only `main.pdf` copied
  back. Log: 0 errors, 0 LaTeX/package warnings, no undefined references or citations, no overfull or underfull boxes;
  `pdftotext` shows no "??". PDF metadata: Title as above, Author "Curated by Paata Ivanisvili", Creator/Producer empty.
  The PDF md5 changes with every build (creation date); the value above is that of the copied file.

## Sources (read only; md5 at the time of writing)

| file | md5 | used for |
|---|---|---|
| `targets/ROLES.md` | `75d172d33b685f923181b853a76e43d5` | protocol, writing rule |
| `targets/triangle-dissection/NOTE.md` | `a6d7fc085fd3170c8fb66153df47f144` | problem, literature (corrected §3), families |
| `targets/triangle-dissection/constructor_A.md` | `377670fc31caf0b2d04bed5d0b7a8c96` | write-up: all statements and proofs |
| `targets/triangle-dissection/AUDIT.md` | `73e39239f926f05972e3f415b75ba3d9` | verdict (authoritative) |
| `targets/triangle-dissection/audit_hostile_A.md` | `fe8d93e0a52e774e462bff4d760b201e` | fixes F1–F9, re-certification, novelty labels |
| `targets/triangle-dissection/blind_reconstruction_A.md` | `8442bcf193c3b427c2d9bc9cf203c70f` | own encoding, case splits, LRAT, R5, R6 |
| `targets/triangle-dissection/blind_statements_A.md` | `a58400084e23c54f65721bd1c02c38b0` | what the blind was given |
| `problems/N230-…/problem.tex` | `6e62ecd1acf663c5219a474e54ea7107` | statement, source, bibliographic data |
| `paper/bm-energy-real-variable/main.tex` | `00fea530c416f3a966f42c599a7268e9` | preamble and macros (format only) |

Bibliographic data from `problem.tex`/`NOTE.md`; Patrakeev's title and the Snover–Waiveris–Williams data (Discrete Math. 91
(1991), no. 2, 193–200, DOI 10.1016/0012-365X(91)90110-N; statement N = n², n²+m², 3n²) were checked by a web search.
[Sin05], [WHH14], [CHH+17], [BFF+24] (tool papers) were added by the writer from memory and **not checked**.

## Contents (paper numbering ↔ write-up ↔ passes)

| paper | write-up (`constructor_A.md`) | hostile | blind |
|---|---|---|---|
| Def. 1.1, families | §1 | §1 | definitions |
| Theorem A (a)–(c) | C1, Prop. 4.1, C5 (first half) | VALID, DRAT re-certified, own encoding agrees | R1, R2 (n=7,42,14), R3: proved, LRAT/DRAT |
| Theorem A (d) † | Prop. 4.1 (n=21) | VALID, DRAT re-certified | 14 of 15 cases only |
| Theorem B | Cor. 8.3, P1 | VALID WITH FIXES (grid-aligned, F8) | R6 proved |
| Lemma 2.1 (simply transitive) | §1 | §1 | — |
| Lemma 2.2 (partition of units) | — | — | Lemma 1.1 |
| Lemma 3.1 (encoding) | Lemma 2.1 | VALID | Prop. 2.1 (own encoding) |
| Remark 3.2 (exact checker) | §3 | F4 (count of isometries), F5 | own checker |
| Lemma 3.3 (characters) | Lemma 9.1 | VALID (F9 signs) | Lemma 2.2 |
| Lemma 5.1 (colouring) | Lemma 8.1 | VALID | R5 proved by hand |
| Lemma 5.2 (corner test) (i) / (ii) | — / Lemma 8.2 | (ii) VALID WITH FIXES (F8) | (i) = Lemma 6.1 |
| §6 not claimed | §§5, 6, 8 (11-iamonds), 10 | F2, F3, F6 | — |

## Markers (as defined in §1.4)

- † (`\onepass`): Theorem A(d) (F_bary(7,21) = ∅): main encoding only, DRAT-checked by the write-up and re-certified by the
  hostile audit; the blind certified 14 of 15 cases.
- ‡ (`\newinpaper`): the remark that Laczkovich's theorem gives squarefree part 11 ((x,y) = (−25,18), 158400 = 11·120²),
  computed by the writer (§1.2); the one-line fix in `code/code_A/check_exact.py` (Remark 3.2; the fix itself was specified by
  the hostile audit, F4); the reruns for this paper (`run_checks.sh`, `rerun_helpers.py`, `rerun_log.txt`, §8).
- [numerical]: everything in §6 (symmetric sub-families, tilted families, 11-iamonds, zigzag heptiamond for L = 49..84).
- [failed]: colouring arguments for straight (2m+1)-iamonds (after Lemma 5.1).
- Unmarked: Theorems A(a)–(c) and B, Lemmas 2.1, 2.2, 3.1, 3.3, 5.1, 5.2, and the calibrations. Lemma 3.3 was checked by the
  hostile audit in the write-up's form and proved independently by the blind (its Lemma 2.2, used in its encoding); the
  verdict lists it under neither heading, and the paper says exactly this in §1.4.

## Code inventory (`code/`, 46 files, 328 KB, largest 16.6 KB)

All files are byte-identical copies of the originals in `targets/triangle-dissection/code_A/`, `code_hostile_A/`,
`code_blind_A/` (checked with `cmp`), except `code_A/check_exact.py` (original md5 `fa6b28a706800ddf7aad091874b0b634`), which
differs by the single inserted line 187 `assert len(rec["isometries"]) == n, "wrong number of isometries"` (hostile fix F4).
The subdirectory layout is kept so that relative paths (`../code_A` in `test_check_exact.py`) work unchanged. No proof files.

| file | md5 |
|---|---|
| `code_A/certify.sh` | `143ca41a8dc075191efb490288ed176e` |
| `code_A/cert_log.txt` | `2f6f854e3a255fe0c94689649c8e773c` |
| `code_A/check_exact.py` (fixed) | `1b39845a808843c211694e60daaaa26a` |
| `code_A/ext_solver.py` | `950bfbe00408675306eea7c48f48b3e4` |
| `code_A/kgrid.py` | `14dd964c0235c3474053f67551b35734` |
| `code_A/polyiamond_all.py` | `2ac6cc9fe3058ea2cc5ef27732a96a85` |
| `code_A/polyiamond_sym.py` | `50ed5035b5b59bfafc0b44eac6d23b4b` |
| `code_A/polyiamond_tiling.py` | `92a8d8d852976f5cbc852ee5dd430f25` |
| `code_A/sat_model.py` | `f14e6408332b3cd7db18643adcd37fbc` |
| `code_A/sol_s5_n5_bary.json` | `893ba568f6893529232fa30d89795def` |
| `code_A/sol_s5_n10_bary.json` | `fe62d67c9df683fab2ff66d35f625f6b` |
| `code_A/sol_s5_n15_bary.json` | `aa8306ff55299524980fc2f0b3e708b9` |
| `code_A/sol_s5_n15_bary_c3_0.json` | `df6928b7c003428f97e2466e6d17908e` |
| `code_A/sol_s5_n30_bary.json` | `f1e8b5753474b3753e931bbfa63b224a` |
| `code_A/wedge7_log.txt` | `2d8a099a8ea16ae75006828200fdb9c8` |
| `code_A/wedge_test.py` | `71631d079f78b0dd0ba5d3b5991813d2` |
| `code_hostile_A/mine_log.txt` | `afc6b44cb6b3285e1e106e862152566a` |
| `code_hostile_A/my_corner_test.py` | `a5e8658e70614a0d24be9c6be29440ad` |
| `code_hostile_A/my_model.py` | `40cf95b964366017f29bd7b9bd7d4509` |
| `code_hostile_A/recertify.sh` | `f5243f061c373119e9beaf02c3be5746` |
| `code_hostile_A/recert_log.txt` | `f0c753816e5ea2d8528f199d01416cda` |
| `code_hostile_A/run_mine.sh` | `a1df9f14063b343b8d695a9b369ea367` |
| `code_hostile_A/test_check_exact.py` | `d1e2a403bc451394644aba22490a7d6c` |
| `code_hostile_A/test_check_exact_log.txt` (original run, shows the bug) | `648a26484f59551eb1502436688c6d64` |
| `code_blind_A/cases.py` | `1db3b852849a6c52bc9671522d2dd38d` |
| `code_blind_A/check.py` | `443ea56b7b860939b0e47f87e34e1330` |
| `code_blind_A/decode.py` | `77996e3d4017aa0432500b68f096fb68` |
| `code_blind_A/enc.py` | `a345d192c9aedd4f9d7f79fb0f5f209b` |
| `code_blind_A/iamonds.py` | `052699348bfc009d02ae846e131d58d6` |
| `code_blind_A/results_cases.txt` | `cc3f9a556fd387193c60c0a9bb07dd23` |
| `code_blind_A/results.jsonl` | `d210e6ebffa7d4948abb1f46a4f4798b` |
| `code_blind_A/run.py` | `463d8c797cd9820a67196b7d77c1476c` |
| `code_blind_A/worker.sh` | `808de997553cbc2615da169e3e92ef23` |
| `code_blind_A/sols/v2_bary_5_5.json` = `v3b_bary_5_5.json` | `d8c1df4ba70502d20f80fffba26ff989` |
| `code_blind_A/sols/v2_bary_5_10.json` | `41194f8cfb1b16c5b681ed25be948295` |
| `code_blind_A/sols/v2_bary_5_15.json` | `cc869b4965d4043b3c301ca577d909a0` |
| `code_blind_A/sols/v2_bary_5_30.json` | `5a442b4b5e8fb2b333928af4b557ea48` |
| `code_blind_A/sols/v3b_bary_5_10.json` | `8726680f3b2901cf0079efd794f33c99` |
| `code_blind_A/sols/v3b_bary_5_15.json` | `e42f37e6bd7b09b2c160d2db0e264d25` |
| `code_blind_A/sols/v3b_bary_5_30.json` | `c233c146be3bcb772543a986ee387671` |
| `run_checks.sh` (‡) | `c5e60b970671693dc262450d9f229746` |
| `rerun_helpers.py` (‡) | `597128e99f8fde34b03579ce061203c2` |
| `rerun_log.txt` (‡, output) | `d040ec6735b0b0a032d6d93245c70a03` |

## CNF md5 sums (all reproduced by `run_checks.sh`, 2026-12-10 12:32–12:33 UTC)

Main encoding (`sat_model.py dimacs s n mode`; refs `code_A/cert_log.txt`, `code_hostile_A/recert_log.txt`):

| instance | header | md5 |
|---|---|---|
| F_unit(7,7) | p cnf 47703 167428 | `19d39bf24adc5452d58a97a1d668492a` |
| F_bary(7,7) | p cnf 212098 868618 | `9e4bb7511e5e350736306ad8513a1dfe` |
| F_bary(7,14) | p cnf 219322 883066 | `0a341a9a95b2d96ec183c37904e34926` |
| F_bary(7,21) | p cnf 232426 909274 | `29ddb8183d4ae0a2b3b4ed44949b3412` |
| F_bary(7,42) | p cnf 277618 999658 | `9d662f08473c98afcb9c34aa7f926e2e` |
| F_unit(11,11) | p cnf 252407 978452 | `350d4f01665d2639f4c68b7cc62f7c0f` |

Blind encoding (`enc.py`; refs `blind_reconstruction_A.md`, `code_blind_A/results_cases.txt`): F_unit(7,7) v1 (`--no-anchor`)
`6a3fb8b7b03007d8263b45ec2e6d247c` (27480/102857), v2 `8c0d334b34df70454381fabb3ea62ed5` (7194/26195); `--chars` bases
F_bary(7,7) `b03e4780cbd90beb65d81ee04d9cdeaa`, F_bary(7,42) `a80554660797eed6c466b66cbdf8452b`, F_bary(7,14)
`2e5864606ac9f20eea45dd5e54901024`, F_bary(7,21) `11d7a61ced840b24ba6f39b7482c2b89`, F_unit(11,11)
`6ea7f7229742e911297d2a3a3dcb9ae8`; all 100 case CNFs (43+8+22+15+12) match the lists in `results_cases.txt`; the 12 heptiamond
tiling CNFs (straight and zigzag, L = 7..42) match the r6 records there.

## Reruns (§8; `run_checks.sh`, fresh `mktemp -d /tmp/tri-paper-rerun-XXXXXX`, one thread, `nice -n 10`, `timeout 900`)

Python 3.12.3, python-sat 1.9.dev26. All 25 steps exit 0; total wall time 26 s (log `code/rerun_log.txt`). CNF generation
0.1–1.7 s per instance; `check_exact.py` 0.2 s per record (5 VALID); `test_check_exact.py` 1.5 s (all 12 behave as expected,
including the 2 omitted-isometry records the original checker accepted); blind `check.py` 9.7 s (8 records ok); counts of
pieces/isometries = n for all 13 records; corner tests 0.2 s (write-up), 0.7 s (hostile), 0.1 s (blind; 22 fail at
r = 1,2,3,4: 12,2,4,4); tiling CNFs 1.3 s. No SAT solver run for a certificate and no proof checked.

## Items for the two paper auditors

1. **Theorem A(d)** is marked † per the verdict. Check that no sentence (abstract, §1.3, proof of Theorem A) presents it as
   verified by both passes.
2. **Lemma 3.3 (characters)** is unmarked: hostile VALID (write-up's Lemma 9.1) and the blind's own Lemma 2.2; the verdict lists
   it under neither heading. Decide whether it should carry †.
3. **Laczkovich and 11** (‡, §1.2): (x,y) = (−25,18) gives |xy(x+2y)(y+2x)| = 158400 = 11·120², so with Theorem 3.3 as quoted in
   NOTE.md, 11j² ∈ S for some j. Check against [Lac95, Thm 3.3] (hypotheses on x, y; sign conventions). The writer also
   found 17 ((−17,9): 3825 = 17·15²) and 13 ((−9,−8)); not in the paper except 11.
4. **Exact checkers**: the blind's `check.py` also loops over the listed isometries without checking their number (same gap as
   F4). The paper's reruns check the counts separately (`rerun_helpers.py counts`); Remark 3.2 states the fix for the
   write-up's checker only. Check the wording.
5. **Blind encoding description** (§4.2, Table 2): "only Σx = k is imposed", the anchor condition, and the character
   clauses with the bounds P ≤ n, A ≤ k — check against `blind_reconstruction_A.md` §2.
6. **Lemma 2.1 proof** (simple transitivity) and the converse "isometries preserving the tiles lie in G" (via the 30° vertices)
   were rewritten by the writer from the hostile §1 and the blind §1. Check.
7. **Lemma 5.2(i)** is the blind's Lemma 6.1, (ii) the write-up's Lemma 8.2 with "grid-aligned" (F8). The sentence on fault-line
   offsets follows F8. In the proof of Theorem B, (ii) at r = 7 plus Theorem A(a) and (i) at r ≤ 4 are two independent routes.
8. **Table 1 times**: "write-up / hostile" columns from `cert_log.txt` and `recert_log.txt`. Table 2 from
   `blind_reconstruction_A.md` §3. Check digits.
9. **Literature**: 7j² for j ≥ 36 (Cain via Sicherman's page, Sirgedas's trapezium), the side ≤ 49 solver claim, and the
   pentiamond statements are taken from NOTE.md §3 (corrected after hostile F1); "5k² for k ≥ 6" is attributed to [QA] with
   [Sic] for all sides ≥ 30. The Feng–Liu–Pan–Tian criterion is described as "recalled" there, as in `problem.tex`.
10. **Bibliography**: the four tool papers ([Sin05], [WHH14], [CHH+17], [BFF+24]) were added from memory; check volumes and pages.
    [Naz] gives the archived copies by date only (no URL, no archive name).
11. **§6 scope**: the m_1 results are stated as "exactly one σ-invariant piece" (F2); the c3_1 results as "exactly one
    r-invariant piece / orbit type"; all solver-only (F3). Check that nothing there reads as a claim.
12. **Calibration sentence** (§3): the isometries of the 5-piece dissection (identity, 240°, 240°, 120°, one reflection; all
    preserve cell orientation) are from the write-up and the hostile §3.
