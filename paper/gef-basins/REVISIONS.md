# Revisions after paper audits 1 and 2

Both audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`) returned PASS WITH MINOR REVISIONS. Every required item of both
audits is applied below, and so are the optional nits of audit 2. Items that overlap between the audits are treated once.
Line numbers refer to the new `main.tex`.

- `main.tex`: md5 `bfbaa470c9aff9c0f1d2285011c6b0d4`, 1006 lines.
- `main.pdf`: md5 `4661eebc0f365e29d653735a2bca531f`, 23 pages (previously 22; the bibliography now ends on page 23).
- The build `latexmk -pdf main.tex` gives no warnings: no undefined references or citations and no overfull boxes.
- Commands, exit codes and checksums of all re-runs are in `revision_runs.txt`.

## Check (d): the gradient cover of the tube (audit 1 item 1, audit 2 item 1)

**Request.** `cert_N.py` never certifies ∇U ≠ 0 inside the tube, so "for all f" was not proved for the double edge
of g_N. The preferred fix was to add a rigorous ∇U ≠ 0 cover of the tube polygon and keep "for all f"; the fallback
was to qualify the statement. Both audits also asked to correct the sup-norm disks: the code assumes
sup over |z| ≤ R0+1, that is 7/2 for g_N and 4 for g_M, and the certified region is |z| < R0.

**Outcome: the cover succeeds, so "for all f" is kept.**

Code changes:
- `code/cert_other/cert_core.py`, lines 474–539. Three new routines:
  - `_seg_meets_square` is an exact separating-axis test for a segment and a closed square, in Fractions.
  - `polygon_cells` selects exactly the grid squares [kh,(k+1)h]×[jh,(j+1)h] (h a power of 2) that meet the
    closed polygonal region. These are the squares meeting an edge, plus the squares whose centre has odd crossing
    number, computed in exact rational arithmetic with the half-open rule.
  - `cover_cells` certifies f ≠ 0 and ∇U ≠ 0 on each square. It uses `Fam.cell` on the circumscribed disk, that
    is, the f-enclosure bounded away from 0 and |G(c)| > (1+sup|ψ|)ρ, with outward rounding of the radius. The
    test is uniform over the ε-ball because `Fam.enc` encloses f^(j) as g^(j) + j!·ε and asserts |c|+ρ < R0.
    Squares that fail are split into four, up to depth 4.
- `code/cert_other/cert_N.py`:
  - The docstring (lines 1–19) states the claim for sup_{|z|≤7/2}|f−g_N| ≤ 2^-30 and the certified region
    |z| < 5/2, and lists the cover.
  - Line 36 adds an optional grid argument.
  - Lines 116–127 hold the cover. Every grid square that meets the closed tube T, and is not contained in the open
    target disk D(b, r_T), must satisfy f ≠ 0 and ∇U ≠ 0. A square is omitted only if its four corners lie in the
    open disk, which is tested exactly.
  - With `clean_disk` (no critical point in the closed disk) and Rouché (one zero b_f), the compact set
    K = T ∪ D̄(b, r_T) contains no critical point, and b_f is its only zero.
  - The separatrix enters T through T0. It can leave T only through the chord T_K, which lies in the trapping disk.
    So it stays in K, and by Lemma `flow`(b) and Lemma `sink` it terminates at b_f.
- `code/cert_other/test_core.py`, lines 1 and 26–35. Two new controls:
  - Control 7: the unit square with h = 1/4 has 32 edge squares and 4 interior squares.
  - Control 8: the cover must refuse squares around the saddle σ and the zero b, and accept squares right of T0.
- `code/cert_other/cert_M.py`, lines 4–5, docstring only. It now states sup_{|z|≤4}|f−g_M| ≤ 2^-30 and the
  certified region |z| < 3 explicitly.

Results:
- The cover passes: 448 edge squares plus 2081 interior squares, of which 18 lie inside the open disk and are
  omitted. All 2511 squares are certified at the first level, with no subdivision.
- Enclosure calls rise from 8226 to 13248, and the run takes 0.6 s.
- Margins: the cover also passes with h = 2^-6 (687 squares) and with ε = 2^-20.
- The cell selection was cross-checked against the independent routines of `cert_main/alib.py` (segment–rectangle
  clipping and exact parity). The edge sets agree (448) and so do the interior sets (2081). All 54,802 random
  points of the tube lie in selected squares.

Paper, line 776, check (d):
- The classes are now "sup_{|z|≤7/2}|f−g_N| ≤ 2^-30" and "sup_{|z|≤4}|f−g_M| ≤ 2^-30".
- New text: "all its sets lie in {|z|<5/2} and {|z|<3}, respectively".
- The method list now includes "a trapping tube checked by the argument principle and covered, as in (D5), by grid
  cells on which f≠0 and ∇U≠0".

## Audit 1, the other required items

2. **Proposition B, inward normal on A** (l. 728).
   - Request: justify the normal M_0−z on the arc A.
   - Change: one sentence added before "The inward normals are therefore …". Since α ⊂ {Im z ≥ d_y} and
     A ⊂ {Im z ≥ −r_m}, the point M_0−i(r_m+10^-3) lies outside J, because its downward ray misses J. The point
     M_0−i(r_m−10^-3) lies inside, because its downward ray meets J only at M_0−ir_m. As the interior of D_m does
     not meet J, D_m ⊂ T, and A is traversed counterclockwise about M_0.
   - The fact certified by the program as G5 follows here from α ⊂ {Im z ≥ d_y}, which the proof already derives
     from (G).
3. **Theorem B(ii) in the Introduction** (l. 129).
   - Request: say "almost surely".
   - Change: the text now reads "… and almost surely M(m) ≤ deg(m)−1 at the local maximum m of every bridge". This
     matches Theorem 10.2(ii) (l. 819).
4. **The [CPP18] sentence** (l. 164).
   - Request: soften "contradicts".
   - Change: it now reads "The identification of neighbours with saddles appears in [NSV07, NS10, Abr22] and, for
     peaks of other Gaussian fields, in the reading of [CPP18, eq. (9)] given in its abstract; Theorem B shows that
     it fails for the GEF potential." This is the auditor's wording, with the subject made explicit.
5. **Radius claim in Section 9** (l. 745 and the Table 1 caption, l. 766).
   - Request: (D4b) and (D4c) bypass the radius test, so either add the test or name the exception. Also explain
     17133 against 16585.
   - Code, `code/cert_main/cert_D.py`:
     - Lines 109–112 add `guard`, which raises unless the piece lies in |z| < 2.
     - `nocrit` (D4b) calls it at line 115.
     - Lines 141–143 add a new `rouche` function for (D4c) that calls it as well, and line 145 uses it.
     - Lines 22, 38 and 195–196 count the pieces. The program now prints "pieces evaluated 17133 (the 16585 Pert
       evaluations and the 548 pieces of D4b and D4c)".
     - A patched copy confirmed that the guard raises for pieces outside |z| < 2 in both checks.
   - Paper:
     - The sentence at l. 745 is now literally true. It names the two checks: "…; this includes the checks
       |f'| > |z||f| on D_+ and |g_D| > ε on ∂D_+ in (D4), which use e_0 and e_1 directly."
     - The Table 1 caption (l. 766) explains the count instead of a footnote: "The program for (D1)–(D5) counts the
       484+64 pieces of the last two checks of (D4) separately from its other 16585 evaluations."
6. **Reproducibility paragraph** (l. 781).
   - Request: only `negctl_iv.py` printed the "behave as expected" line.
   - Code: `code/cert_main/negctl.py` (lines 1–31) now records each control with its expected value. All controls
     are expected False, except "Re w<-1 on Q+ with eps=1e-2", which is expected True. The program ends with
     "ALL NEGATIVE CONTROLS BEHAVE AS EXPECTED" or "SOME NEGATIVE CONTROL DID NOT BEHAVE AS EXPECTED". The
     misleading comment before the True control is corrected. The controls themselves are unchanged.
   - Paper: "the two programs of `cert_main` compare each control with its expected value and end by stating that
     all controls behave as expected". The new `negative_controls_output.txt` shows the line after each program.
7. **Kupka–Smale** (l. 160).
   - Change: the text now reads "The Kupka–Smale theorem [PdM82, Ch. 3] and the genericity of Morse–Smale gradient
     flows [Sma61, Pei62, PdM82] are Baire-category statements …". Chapter 3 of Palis–de Melo is titled "The
     Kupka–Smale theorem".

Audit 1, optional nits:
- (a) and (b) coincide with nits of audit 2 and are applied below, at l. 618 and l. 157.
- (c) The citation [Per01, §4.10, Lemma 2] was **not applied**. It was not on the list of nits to apply, and Lemma 2
  of Perko §4.10 is stated for a homoclinic separatrix loop, while the text concerns connections in general. The
  section-level citation [Per01, §4.10] is kept.

## Audit 2, the other required items

2. **"second" → "fourth" sentence** (l. 155). Done. The "Clearly, N_z equals …" sentence is the fourth sentence of
   the quotation.
6. **The saddle window behind 2,506,802** (l. 847, l. 166, Table 3 ll. 862–863).
   - Checked against the Monte Carlo code and the stored per-sample data. The count is the sum of two searches,
     767,726 + 1,739,076:
     - run 1 (seeds 100000–103999) searched the window {|s|<12}, which held 767,726 saddles;
     - run 2 (seeds 200000–203999) searched all saddles in {|s|<18.5} whose four separatrices were resolved, that is
       `n_res_all` = 1,739,076.
   - Both double edges (samples 201963 and 203040) were found in run 2.
   - The other counts (1,152,023 zeros, 383,906 maxima, 1,919,769 critical points) refer to {|z|<12}.
   - §11 Method (l. 847) adds: "Loop saddles and double edges were searched for among the saddles in {|s|<12} in the
     first run and among all saddles in {|s|<18.5} whose four separatrices entered such disks in the second run,
     767,726+1,739,076 = 2,506,802 saddles in all; the rates per saddle in Table 3 refer to these saddles."
   - The Introduction (l. 166) now reads "No loop saddle was found among the 2.5 million saddles that were checked for
     loops."
   - The numbers in Table 3 are unchanged. `analyze.py main v2`, re-run on the stored data, reproduces them, and its
     summary file is byte-identical to the stored one.

Audit 2 items 1, 3, 4 and 5 are the same as audit 1 items 1, 2, 5 and 6 above.

## Audit 2, optional nits (all applied)

- **Connectedness** (l. 603). The text now reads "…, and removing a closed discrete set from a connected open subset
  of the plane leaves it connected, so C∖Y is connected."
- **Faces marked informal** (l. 157). The text now reads "Informally, the faces of G correspond to the maxima and the
  faces of K to the basins (compare Lemmas 7.1 and 7.4); we do not prove this, and it is not used in the proofs."
  This is also audit 1 nit (b).
- **binary64 endpoints** (l. 618). New sentence in the convention: "Sums of such data that define sets, such as the
  endpoints y*±d_y and S_0±d_x of the boxes and the corners d_x+kh and d_y+jh of the cells in (D5) and (B4), denote
  the binary64 results of these sums, which differ from the exact sums by less than 3·10^-16; adjacent cells share
  these corners, and (G) and the selection of the cells are decided on them."
  - The bound was computed exactly. The errors are 1.7e-17 for y*+d_y, 4.2e-17 for S_0±d_x, and at most 2.2e-16 for
    the cell corners.
  - This is also audit 1 nit (a).
- **Poisson wording** (l. 847, Table 3 l. 863).
  - The text now reads "intervals for rare events are exact two-sided Poisson 95% intervals, and for an event that
    was not observed we give the one-sided 95% upper bound".
  - The table row now reads "(one-sided 95% bound 1.2·10^-6)".
  - The values are unchanged: 3/2,506,802 = 1.2·10^-6, and the two-sided interval for 2 events is 0.97–29·10^-7.
- **Monte Carlo code shipped**. The new directory `code/montecarlo/` contains:
  - the programs of §11, copied from the computation: `gefms.py`, `pipeline.py`, `run_mc.py`, `analyze.py`,
    `validate.py`, `verify_bridges.py`, `inspect_double.py` and `verify_double.py`. Two kinds of edits were made:
    - three programs now create `results/` before writing to it;
    - the docstring of `validate.py` no longer refers to a file that is not shipped.
  - the outputs as .txt:
    - `analyze_output.txt`: the printed output of `analyze.py main v2`, `main` and `v2`, which documents the
      exposure;
    - `validation_output.txt`, `bridges_check_output.txt` and `double_edges_output.txt`: the results written by
      `validate.py`, `verify_bridges.py 400000 600 6` and `verify_double.py`.
  - The per-sample data (.npz) are not included.
  - Verification:
    - The shipped `run_mc.py` reproduces the stored per-sample results for seeds 100000 and 100001 exactly.
    - `validate.py` reproduces its stored output apart from the timings.
    - `verify_double.py` reproduces every numerical field for sample 201963.
  - Paper changes:
    - The directory and Numba 0.68.1 are named in the Reproducibility paragraph (l. 781).
    - Table 2 has three new rows (ll. 795–797) and a caption note (l. 801).
    - §11 points to the Reproducibility section (l. 847).

## Other changes

- **Table 2 times** (ll. 789, 793, 794). They now match the regenerated outputs: `cert_B.py` 1.8 → 1.7 s,
  `verify_D.py` 5.9 → 6.2 s, `cert_N.py` 0.4 → 0.6 s. The last change is due to the new cover.
- **Stored outputs.** All outputs in `code/cert_main`, `code/cert_design` and `code/cert_other` were regenerated by a
  full re-run of Table 2 from a clean copy, and every run passed. Apart from timings, they differ from the previous
  outputs only by the lines that the code changes add (see `revision_runs.txt`).
- **No other statement of the paper was changed.**

## Noted but not changed

- In `code/cert_main/ivcheck.py` (cross-check (a)), the disk check and the Rouché check also bypass its radius test.
  The auditors did not flag this, the sentence at l. 745 concerns the programs of the proof, and the sets lie in
  |z| ≤ 1.59.

## Second round (after the re-reviews)
- Audit 1 re-review, required item (l. 847): "the rates per saddle in Table~\ref{tab:mc} refer to these saddles" replaced, with the
  auditor's wording, by "the rates of loop saddles and double edges in Table~\ref{tab:mc} refer to these saddles, and the rate of bridges
  to the 1,535,863 saddles in the windows {|s|<12} of both runs".
- Audit 1 re-review, optional nit (d) (l. 776): "A separately written program certifies … It uses …" → "Two separately written
  programs, sharing one core module, certify … They use …".
- Audit 2 re-review: PASS (no change requested; the cosmetic placeholder in `double_edges_output.txt` left as is).
- Recompiled: 23 pages, no undefined references.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.

## Version 1.1 (00:20 PT, 22 December 2026): three questions of the last section have been answered

Reason: loop saddles occur with positive probability, and almost surely every local maximum has degree at least two (sheet N068; `targets/skeleton-topology-2/`); the question on $\deg(m)-M(m)$ is answered negatively in `paper/skeleton-topology`, Corollary 1.12; bounds for the tails of $N_z$ and $M$ are proved in `paper/basin-tails` and on the sheets N066 and N067. Places of `main.tex` that differ from version 1:

1. §1, after (L) and (D).
   - Old: "We do not know whether (L) does (Section~\ref{sec:open})."
   - New: "We do not know whether (L) does (it does, as has been proved since; see the note in Section~\ref{sec:open})."
2. Section "Open problems", loop saddles: added "(Note added in version~1.1: the answer is yes \cite{N068}.)"
3. The deficits: added "(Note added in version~1.1: the answer is no; with positive probability $\deg(m)-M(m)$ is larger than the number of bridges at $m$ for some local maximum $m$, by a computer-assisted proof \cite[Corollary~1.12]{Iva1}.)"
4. Tails: added "(Note added in version~1.1: it has been proved since that $\exp(-\frac12n^2\log n-4n^2)\le\P(N_0\ge n)\le Ce^{-cn}$ for $n\ge100$; see \cite{Iva2} for the lower bound and \cite{N066} for the upper bound. The order of decay is still open.)" and, after the sentence on $M$, "(Note added in version~1.1: it has been proved since that $e^{-Cm\log m}\le\P^0_\cM(M\ge m)\le Ce^{-cm}$ for $m\ge2$, where $\P^0_\cM$ is the Palm probability \cite{N067}.)" (Amended at 00:25 PT, after the new bounds had been recorded on the sheets N066 and N067; for five minutes version 1.1 had the earlier upper bound $C\exp(-c\sqrt n(\log n)^{3/2})$ from [Iva2].)
5. The skeleton: added "(Note added in version~1.1: loop saddles occur with positive probability; nevertheless, almost surely every local maximum has degree at least $2$ \cite{N068}.)"
6. Bibliography: new entries [Iva1], [Iva2], [N066], [N067], [N068].
7. Acknowledgments: the sentence prescribed for new versions (`targets/ROLES.md`, lines 7–9) replaces the earlier one.

No theorem, proof or number changed.
Build: four pdflatex passes in a scratch directory, `TZ=America/Los_Angeles`; no warnings, no overfull or underfull boxes, no undefined references. 23 pages, metadata unchanged.
md5: `main.tex` 7690eac9d0654f6b1f5bc9f6790182ca, `main.pdf` 8afa5cfddd284916940b37579f52f8e8.

## Version 1.2 (19:35 PT, 22 December 2026): sharper tail bounds; the paper stays FINAL

1. `main.tex`, line 907
   - Old:
```
… no lower bound. (Note added in version~1.1: it has been proved since that $\exp(-\frac12n^2\log n-4n^2)\le\P(N_0\ge n)\le Ce^{-cn}$ for $n\ge100$; see \cite{Iva2} for the lower bound and \cite{N066} for the upper bound. The order of decay is still open.) For $M$, Nazarov, Sodin …
```
   - New:
```
… no lower bound. (Note added in version~1.1 and revised in version~1.2: it has been proved since that $e^{-Cn^{7/5}}\le\P(N_0\ge n)\le Ce^{-cn}$ for $n\ge1$ \cite[Theorem~2]{Iva3}. An explicit lower bound, weaker for large $n$, is $\exp(-\frac12n^2\log n-4n^2)$ for $n\ge100$ \cite{Iva2}. The order of decay is still open; see also \cite{N066}.) For $M$, Nazarov, Sodin …
```
2. `main.tex`, line 907
   - Old:
```
… that of $N$. (Note added in version~1.1: it has been proved since that $e^{-Cm\log m}\le\P^0_\cM(M\ge m)\le Ce^{-cm}$ for $m\ge2$, where $\P^0_\cM$ is the Palm probability \cite{N067}.)
```
   - New:
```
… that of $N$. (Note added in version~1.1 and revised in version~1.2: it has been proved since that $e^{-Cm}\le\P^0_\cM(M\ge m)\le Ce^{-cm}$ for $m\ge1$, where $\P^0_\cM$ is the Palm probability \cite[Theorem~1]{Iva3}; see also \cite{N067}.)
```
3. `main.tex`, line 965 (inserted)
```
\bibitem[Iva3]{Iva3}
Curated by Paata Ivanisvili, \emph{Tail estimates for the basins of the gradient flow of a Gaussian entire function}, companion paper, 2026.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `93dc7ec9f0318aa5f22d61be7c6e0f90`, `main.pdf` md5 `85aa04fcbd2c70879f19fe913d6a4c90`, 23 pages.
