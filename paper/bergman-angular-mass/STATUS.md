Curated by Paata Ivanisvili

**30 December 2026, 14:17 PT: the legend of the marks; the paper stays FINAL.** Section 1.4 said that the statements marked ‡ "await audit". Both paper audits checked all statements with this mark (audit 1, Sections 3 to 5, S10 and the confirmation round; audit 2: "all checked"), and since then no new one was added. No theorem, proof or number changed. `main.tex` md5 `18933d755a8b7bc4f48489f9726b7d2f` (before: `9d58e6148cee8576c48f1d730feacb55`), `main.pdf` md5 `560da734a9b4e65ab394789a9799bcfe` (changes with every build), 12 pages as before.

## Version 1.3 (15:19 PT, 29 December 2026): dead link marked; the paper stays FINAL

The public repository github.com/aadrianvv/kiwi-math-slopdrop is no longer accessible (error 404 on 28 and 29 December 2026). The reference to it now says so; commit and date are kept. Nothing else changed. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `9d58e6148cee8576c48f1d730feacb55`, `main.pdf` md5 `8cd47ba69a03230051cb05c3a4cd63f7`, 12 pages (as before). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes, 2 cosmetic underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `db4fb55a0dc82b5713ed6b6c29ed3ded`, `main.pdf` md5 `5aebe9b3ebb7a92ff33d972513087706`; the md5 sums and page numbers further below belong to it or to older versions.

## Version 1.2 (17:03 PT, 22 December 2026): credit for the first answer to the Question; the paper stays FINAL

The Question was first answered by A. Vázquez Velasco (public text of 18 December 2026, not refereed; https://github.com/aadrianvv/kiwi-math-slopdrop, commit 28440f42b0; read completely by two readers of this project: `catalog/recheck/deep_check_N062_A.md`, `catalog/recheck/deep_check_N062_B.md`), three days before the proof in `bergman-angular-mass-sectors`. Changed: the last sentence of the abstract, one sentence after the Question, the dated note at the end of Section 7; reference [Vaz26] added. No theorem, proof or number of a statement changed. The results of this paper are of 9 December 2026 and are not contained in his text. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`.
12 pages, as before. `main.tex` md5 `db4fb55a0dc82b5713ed6b6c29ed3ded`, `main.pdf` md5 `5aebe9b3ebb7a92ff33d972513087706`. Build: pdfTeX, four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no warnings, no undefined references, no overfull boxes; two slightly underfull lines in the list of programs in Section 9, the same as before.

## Version 1.1 (01:34 PT, 22 December 2026): the Question of the paper is answered; the paper stays FINAL

The Question of Marshall and Smith and of Nazarov and Sodin has the answer yes, for every sector (sheet N062; paper `bergman-angular-mass-sectors`, Theorem 1). Changed: the end of the abstract, one sentence after the Question, the first sentence of Section 7; a dated note at the end of Section 7; reference [Iv26] added. 12 pages, 11 before.
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
Acknowledgments: standard acknowledgment sentence.
Added at 01:41 PT: Section 1.4 said that none of the works citing Marshall and Smith treats functions that are not univalent; this is not correct (two results of Pérez-González and Ramos Fernández, see Section 1.3 of `bergman-angular-mass-sectors`), and the sentence is corrected (before: `main.tex` md5 `cf5b481513b24cc4bb4581ed39f45e4b`, `main.pdf` md5 `df39acf2cdfda6b14cced67e166e1426`).
12 pages. `main.tex` md5 `9fe749ffc4b53bb34a7482da0e6eaeee`, `main.pdf` md5 `a630f1bd845ce5b3ffbdc4c14472a5b3`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; two slightly underfull lines in the list of programs in Section 9, the same as in version 1; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `d374b9de67ecdb06faa28a6a0439b1d4`, `main.pdf` md5 `c2e3342360a4ca893b180534670ad5cb`; its record follows.

# STATUS — paper/bergman-angular-mass

Status: **FINAL (version 1; 2026-12-09 11:57 PT). Version 1, revision 1 passed both paper audits: audit 1 (`AUDIT_paper_1.md`) PASS WITH FIXES → confirmation PASS; audit 2 (`AUDIT_paper_2.md`) PASS WITH FIXES → confirmation PASS (sections "Confirmation round (revision 1)").** Paper 91. Earlier status line: Version 1, revision 1: the fixes of both paper audits applied (2026-12-09, 19:39–19:50 UTC).
`main.tex` md5 `d374b9de67ecdb06faa28a6a0439b1d4`, `main.pdf` md5 `c2e3342360a4ca893b180534670ad5cb`, **11 pp.** Both paper
audits returned PASS WITH FIXES: `AUDIT_paper_1.md` (R1–R4) and `AUDIT_paper_2.md` (R1–R4), committed in d534f196. Every required
fix is applied; see "Revision 1" below. Not committed: the writer ran no git commands that write and did not touch the audit
files or `code_audit1/`, `code_audit2/`.

History: **Version 1: draft (awaiting two paper audits)** (2026-12-09, 18:02–18:57 UTC, source commit b5344ff4). `main.tex` md5
`02c691f885a5d55a5686025119477126`, `main.pdf` md5 `38d55cea17ec615648d58c1496de1b90`, 11 pp. The sections below describe version 1
unless they say otherwise.

- Title: *The angular distribution of mass by Bergman functions without univalence: explicit bounds for wide sectors*
- Problem: N062. Nazarov–Sodin (Mat. Fiz. Anal. Geom. 11 (2004), §1) and Marshall–Smith (Rev. Mat. Iberoam. 15 (1999), p. 94) ask
  whether μ_f(Σ_ε) ≥ δ(ε)‖f‖₁ holds for every f ∈ L¹_a with f(0) = 0, without univalence. The question is **not** answered
  in this paper (AUDIT.md: PARTIAL, modest, incremental); it has been answered since, see the entry on version 1.1 above. The paper proves Theorem 1 (C₀₀ ≤ g(α), C₀ < 5.0543), Theorem 2 (the sharp form of the
  Ortel–Smith bound, δ(ε) > 0 explicitly for ε > 83.70°, δ(π/2) ≥ 0.098927, Table 1), Proposition 3 (two opposite sectors),
  Proposition 4 (linear-moment arguments cannot reach ε ≤ 30°), Proposition 5 (bounded degree, bounded doubling), Remark 6.1
  (conditional duality route), Proposition 7.1 (half-plane model), and states the half-plane lemma as Problem 7.2. The numerics are
  presented as evidence only (§8).
- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`. The
  acknowledgment is exactly the prescribed acknowledgment sentence. There are no affiliations, addresses or e-mail
  addresses. A grep of `main.tex` and `code/` for company and product names, e-mail patterns, `\address`, `\email`, `\thanks` and
  absolute paths finds only the acknowledgment line. The only URL is the DLMF chapter in the bibliography.

## Files and checksums

| file | md5 | notes |
|---|---|---|
| `main.tex` | `d374b9de67ecdb06faa28a6a0439b1d4` | amsart, 441 lines (revision 1; version 1: `02c691f885a5d55a5686025119477126`) |
| `main.pdf` | `c2e3342360a4ca893b180534670ad5cb` | **11 pages** (revision 1; version 1: `38d55cea17ec615648d58c1496de1b90`) |
| `STATUS.md` | | this file |
| `code/` | full list at the end | 75 text files (28 `.py`, 36 `.txt`, 11 `.json`), 176 KB in total, largest 14 KB; revision 1 changed only `table_thm2.py` and `table_thm2.txt` |
| `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `code_audit1/`, `code_audit2/` | | the two paper audits (not modified by the writer) |

- Build (revision 1): pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian), three passes in `/tmp/bam-build-r1`, all exit 0.
  No LaTeX or hyperref warnings, no undefined references or citations, **no overfull box**. The same two underfull `\hbox`es
  (badness 1082, 1264) in the file list of §9, cosmetic. Author line, `pdfauthor` and acknowledgment unchanged; the grep for
  company and product names and e-mail patterns in `main.tex` and `code/` again finds only the acknowledgment.
- Build (version 1): pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian), three passes in `/tmp/bam-build`. No LaTeX or hyperref warnings,
  no undefined references or citations. **No overfull box** (an earlier draft had two, 9.9pt and 23.8pt; both fixed). Two
  underfull `\hbox`es (badness 1082, 1264) in the `sloppypar` file list of §9, cosmetic.
- PDF metadata: Title as above (ASCII), Author "Curated by Paata Ivanisvili"; Creator and Producer empty.
- No PDF, download, image or build product is in `code/` (the constructor's `sector_min_eps45.png` and `plot_opt.py`, and the
  hostile audit's `lit_search.py`, were not copied). Build files stayed in `/tmp/bam-build`, reruns in `/tmp/bam-work` and `/tmp/bam-stage`. `main.pdf` was copied into the
  paper folder, as for the other papers.

## Revision 1 (fixes from the two paper audits)

Line numbers refer to `main.tex` of revision 1 (each changed line is one paragraph, so they are also the version 1 lines).

### Required fixes

| audit | item | location | done |
|---|---|---|---|
| 1 | R1: abstract, open range | abstract, l. 48 | yes, as written: "the question remains open for every ε ≤ 83.69°" |
| 2 | R2: abstract, "show no sign that δ(ε) vanishes" | abstract, l. 48 | yes, as written: "do not decide whether δ(ε) vanishes" (supersedes audit 1 S2) |
| 1, 2 | R2 (audit 1) = R3 (audit 2): §7 contradicts Theorem 2 on (83.6969°, 83.70°] | §7, first sentence, l. 340 | yes, merged, **in a slightly different form**: "open for ε ≤ ε_C = 83.6968975…°, the threshold of Theorem 2 with C = inf_α g(α), the best constant that Theorem 1(a) allows; it agrees with the threshold for C = g(α_*) in all digits shown (‡) (`table_thm2.py`)". Reason: Theorem 1(a) gives C₀₀ ≤ inf g < g(α_*), so the audits' wording with C = g(α_*) still overstates the open range, by less than 10⁻¹⁸ degrees (audit 2: g(α_*) − inf g < 5.1·10⁻¹⁹). The threshold for C = inf g is certified in `table_thm2.py` to lie in [83.6968975650665°, 83.6968975650668°] |
| — | consistency of the open range (task item 2) | §8, l. 363 | yes: "nothing below 83.7°" became "none for ε ≤ 83.6968975…°". The other range statements ("δ(ε) > 0 for every ε > 83.70°" in the abstract, Theorem 2 and §1.4; "every ε > 83.697°" in Remark 6.1) are correct statements of the proved range, as both audits say, and stay |
| 1, 2 | R3 (audit 1) = R4 (audit 2): Table 1 caption, 96.30° | Table 1 caption, l. 125 | yes, as written: 96.31°. Recomputed in `table_thm2.py`: the crossover 180° − ε_C is 96.3030000656° (C = 5.0543) and 96.3031024349° (C = g(α_*)). At 96.30°, \|c\|/(1+\|c\|) = 0.0988834 < 1/(2C); at 96.31° it is 0.0990243 > 1/(2C), for both C |
| 1 | R4: "(1.1)" in the MS99 quotation | §1.1, l. 62 | yes, as written: "and wrote [MS99, p. 94], where their (1.1) is this inequality:" |
| 2 | R1: novelty relative to Huang | §1.4, l. 159 | yes, as written: "whose threshold is Huang's (his proof [Hu93], which we have not seen, may contain the same argument)" |

### Optional suggestions

| audit | item | location | done |
|---|---|---|---|
| 1 | S1: δ(ε) notation in the abstract | abstract, l. 48 | applied as written (δ_u for the univalent constant; δ(ε) defined as the best constant over all f) |
| 1 | S4: g(α) is the exact norm only for part (a) | §1.3, l. 100 | applied as written |
| 1, 2 | S3 (audit 1) = S1 (audit 2): "that is" → "and indeed" | Theorem 2, l. 109 | applied |
| 2 | S7: the sign identity holds for 0 < ε < π/2 | after Theorem 2, l. 112 | applied ("for 0 < ε < π/2 and t = tan(ε/2)") |
| 1 | S5: the symmetry claim holds within the linear program | §3, l. 284 | applied as written |
| 2 | S5: upgrade the LP statements to proofs | §4, l. 294 | only the phrase "exact rational atoms would make them rigorous" corrected to "exact balance (restored by a small correcting atom) and ball arithmetic at the breakpoints would make them rigorous", which is what audit 2's `a2_lp.py` does. The statements stay labelled numerical; no new certificate added |
| 1 | S7: n₀ undefined | Remark 6.1 proof, l. 331 | applied ("Put s₀ = 1/2 and n₀ = 0") |
| 2 | S4: "optimizer noise" undefined | §8, l. 363 | applied: "rms residuals 4 and 8 times those of the best fit with a positive limit" (`extrap.txt`: 1.57e-3 / 3.88e-4 = 4.05 at 30°, 2.74e-3 / 3.50e-4 = 7.83 at 45°) |
| 2 | S9: the unstored run 0.0958 | §8, l. 383 | applied: sentence dropped; "degree about 25" became "about 20–25" (0.1018 at 45° lies between the n = 16 and n = 24 entries of Table 3, 0.0452 at 30° between n = 24 and n = 32) |
| 1, 2 | S6 (audit 1) = S2 first part (audit 2): 2.1354 superseded | §8, l. 389 | applied as written ("gave, before the rerun described below, best-found values") |
| 2 | S3: name the scripts not rerun | §9, l. 393 | applied ("The optimization scripts of §8 and locuni_check.py, extrap.py and analyse_opt.py were not rerun for this paper") |
| — | §9 entry for `table_thm2.py` | §9, l. 404 | updated for the two new checks |
| 1 | S8: DLMF access date | bibliography | not applied: cosmetic, and the writer did not access the page in this revision |
| 1 | S9: certify the C₀₀ witness | §8 | not applied: new work. The witness stays numerical; both audits reproduce 2.1457727–2.1457728 |
| 1 | S10, and audit 2 "Marked statements": update the markers | throughout | not applied: the marks record which pre-paper pass checked each statement. The paper audits' confirmations are recorded below |
| 2 | S2 second part: one value of the C₀₀ lower bound; `c00_lower_deg16.py` docstring | §4, Table 2, code | not applied: the LP of §4 was computed with C = 2.135, which remains a valid weaker bound. The docstring's "C00 >= 2.135" is true, and the script stays byte-identical to the version both audits reran |
| 2 | S6: "(as cited in [OS88])" for Ax88 | §1.2 | not applied: §1.2 already says that Ortel and Smith quote C₀ < 7 from [Ax88, Theorem 1.21], and §1.4 says that Ax88 was not accessed |
| 2 | S8: thin margins in Table 3 | Table 3 | not applied: every entry is correctly rounded up from the converged values (both audits), and the table is evidence only |
| 2 | S10: mention 85.59° in the abstract | abstract | not applied: length; the introduction gives it |
| 2 | S11: two underfull boxes | §9 | not applied: cosmetic (badness 1082, 1264) |

### Code changed in revision 1

- `code/table_thm2.py` (md5 `fb7ad43e596a852b0d77453ca524bd02`) and its rerun output `code/table_thm2.txt` (md5
  `0aaa764e45bf4f23c0c72983debe0019`). The first 35 output lines are identical to version 1. Two sections were added:
  - The crossover of Theorem 2(ii), for both C.
  - The threshold for C = inf g. The sign of (log g)′ is certified by bisection on [0.45, 1.1407800605907] (1445 pieces,
    negative) and on [1.1407800605908, 2.45] (1495 pieces, positive). This gives inf g ≥ 5.0542263317320342792, which is
    within 2.5·10⁻¹³ of g(1.140780061). The reductions from (0, ∞) to [0.45, 2.45] are the ones certified in
    `r2_c00_kernel.py`.
- The run takes 0.2 s. No other file in `code/` changed.

### Confirmations by the paper audits (for the record)

- Theorem 1(b) (∗) was checked independently by both paper audits, each with its own Arb certificate:
  - audit 1: monotone split, 4000 pieces, 200 bits;
  - audit 2: an adaptive cover of 133 balls, 128 bits, plus robustness in β and x₂.
- The ‡ items of version 1 were all checked by audit 2: the sign identity, Table 1, 83.697°, the cross-check quadrature and
  the degree-16 witness. Audit 1 checked Table 1, the cross-check values and the witness.
- All short scripts in `code/` reproduce their stored outputs byte for byte (audit 1: 18 scripts; audit 2: 19).

### Flagged items (revision 1)

1. **The §7 fix is applied in a slightly different form** from the audits' text: C = inf_α g(α) instead of C = g(α_*), with a new
   certificate in `table_thm2.py`, marked ‡. The value 83.6968975…° is the same; the reason is in the fix table above.
2. **Changes beyond the required fixes:** the optional suggestions applied above, all short. The change to `table_thm2.py`
   appends output only (13 lines; version 1 output unchanged).
3. **Unchanged caveats:**
   - Hu93 was not seen; §1.4 now also says that its proof may contain the same argument.
   - Ax88 was not accessed.
   - The LP thresholds of §4 are numerical.
4. In this file, the code md5 list at the end is current. The item table and the version 1 flagged list below describe
   version 1.

## Contents (paper numbering)

- §1: the question with the verbatim quotes of MS99 p. 94 and NS04 §1; known results (§1.2: C₀ < 204 and < 7, OS88 Thm 1,
  Hu93/Hu94 Thm 3, MS99 (1.2), the Ortel–Smith bound (1.2) with its range 85.91°, NS04 Thm 1.5, NPS05 Thm 2.2); Theorems 1, 2,
  Table 1, Propositions 3, 4, 5 (§1.3); credits, novelty and verification (§1.4); organization (§1.5).
- §2: Lemma 2.1 (reproducing formulas (2.2), (2.3)), Lemma 2.4 (column integrals), Lemma 2.5 (Liu), proof of Theorem 1(a),
  Remark 2.6 † (C₀ < 5.6114; C₀ ≤ 5.358 ∗), §2.4 proof of Theorem 1(b) ∗ with Lemma 2.8 ∗ and the certificate, cross-check ‡,
  Remark 2.11 (exactness), Remark 2.12 † (C₀₀ ≥ π/2 and C₀₀ > π/2).
- §3: proof of Theorem 2, Remark 3.1 † (the linear program, four-atom measure), proof of Proposition 3.
- §4: proof of Proposition 4 †; the linear program (numerical, Table 2).
- §5: proof of Proposition 5.
- §6: HKRS, hypothesis (H) (Huang), Remark 6.1 † (conditional duality route, n_j increasing) with proof.
- §7: Proposition 7.1 † (half-plane model), Problem 7.2 (the half-plane lemma), other intermediate problems.
- §8: numerical evidence (polynomials, Table 3; explicit families; low valence; real coefficients; half-plane probe; C₀₀).
- §9: computations (each file and its origin; which scripts were rerun).

## Numbering map (paper ↔ verification passes)

| paper | constructor A | blind reconstruction A | hostile audit A | proof followed |
|---|---|---|---|---|
| Lemma 2.1, (2.2), (2.3) | Lemma 1.2 | §0 (F1, F2) | item 2: VALID | blind |
| Lemma 2.4 | Lemma 1.3 (part) | §0 (F3) | item 2: VALID | blind |
| Lemma 2.5 | Lemma 1.3 | §0 Lemma K (F3, F4), R2 | item 2: VALID (m4: Liu 2015) | blind; credited to Liu 2015 |
| Theorem 1(a) | A2 | R2 | item 2: VALID | blind |
| Remark 2.6 | A4 (5.6114) | R3 (elementary route, 5.358) | item 3: VALID | constructor (5.6114), blind (5.358) |
| Theorem 1(b), Lemma 2.8, certificate | — (A4 had 5.6114) | R3 (strong form) | — | blind |
| Remark 2.11 | §4 (choice of kernel) | R3 | — | blind |
| Remark 2.12 | A5 | — | item 7 / m6 | constructor |
| Theorem 2 | A1, A2′ | R1, R4 | items 1, 4 (S1, m1) | blind R1 (same as constructor) |
| Table 1 | A1 table | R4 (list) | m1 | recomputed ‡ (`table_thm2.py`) |
| (1.2) and its row in Table 1 | — | — | S1, `os88_direct.py` | hostile |
| Remark 3.1 | A1 remark | — | m2 | hostile's description |
| Proposition 3 | C2 | R5 (first part and C₀ variant) | item 6: VALID | blind R5; constructor for real coefficients |
| Proposition 4, Table 2 | A6 | — | item 5: VALID (m7) | constructor; hostile's certified measures |
| Proposition 5 | C1, C3 | R6 | item 6: VALID | blind R6 |
| Remark 6.1 | A3 | — | item 4: VALID WITH FIXES (m3) | constructor, with m3 |
| Proposition 7.1 | B1 | — | item 6: VALID | constructor |
| Problem 7.2 | §4 (L) | — | — | — |
| §8 | B2, B3, C4, C5, A5 | — | item 7 (m5, m6) | constructor; hostile's re-evaluation |

## Fixes from `audit_hostile_A.md`

| fix | where in the paper |
|---|---|
| S1: A1 credited to OS88 §2, presented as the sharp form of their argument; OS88's own argument with C < 7 gives 85.91°, with 5.0543 gives 84.35° | §1.2 (1.2) and range; Theorem 2 title; discussion after Theorem 2; §1.4 first paragraph; Remark 3.1 (how (1.2) arises); Table 1 row (1.2) |
| m1: table entries rounded down | Table 1 (all entries certified ≤ the bound in Arb, `table_thm2.txt`; 84° printed 0.005290, 86° printed 0.03877) |
| m2: four-atom LP measure, "sharp for the LP only" | Remark 3.1 |
| m3: n_j increasing | Remark 6.1, proof ("choose n_j > n_{j−1}", and "n_j → ∞ because the n_j increase") |
| m4: Lemma 1.3 credited to Liu 2015 | Lemma 2.5 heading (Thm 1.3(ii) and Cor. 3.2, checked online by the writer); §1.4 |
| m5: 90° polynomial bound 0.3843, δ(90°) ≤ 0.385, half-plane 0.1789 | Table 3; §8 text; discussion after Theorem 2 |
| m6: C₀₀ lower-bound table "best found", oddness claim dropped, degree-16 maximizer stored with phases | §8 "The constant C₀₀" (no oddness claim; best-found values, the hostile's 1.8442 at degree 4); `code/c00_lower_deg16_coeffs.txt` ‡ |
| m7: `linear_cap.out` line 19 artifact | `code/linear_cap.py` prints "eps_lin = 30 deg (exact tie)"; rerun output `code/linear_cap.txt` |

Also from the blind reconstruction: C₀ < 5.0543 (Theorem 1(b), verified by the writer, see below), the exact threshold
83.69699993° for C = 5.0543, and δ(π/2) ≥ 0.098927 (Theorem 2).

## Item table

Marks in the paper: unmarked = established by both the hostile audit and the blind reconstruction; † = hostile audit only;
(∗) = blind reconstruction only; ‡ = new in the paper (awaits audit).

| class | items |
|---|---|
| **both** | Lemmas 2.1, 2.4, 2.5; Theorem 1(a) (C₀₀ ≤ g(α), 16/π, g(1.14) < 5.0543; inf g ∈ [5.0542262499, 5.0542263318] from the blind, α_* and g(α_*) certified by both); Theorem 2 (i), (ii), the thresholds 83.69699993° (C = 5.0543) and 83.6968975…° (C = g(α_*)), δ(π/2) ≥ 0.098927; Proposition 3, first part and its C₀ variant; Proposition 5 (a), (b); in Remark 2.11, the exactness of g(α) for the operator of (2.2), an immediate consequence of Lemma 2.5 |
| **hostile only (†)** | the Ortel–Smith bound (1.2), its range (85.91° with C = 7, 84.35° with C = 5.0543) and its row in Table 1; the range 85.59° (Huang's threshold with C₀ < 7); Remark 2.6 (C₀ < 5.6114); Remark 2.12 (C₀₀ ≥ π/2 and C₀₀ > π/2); Remark 3.1 (four-atom LP measure); Proposition 3 for real coefficients; Proposition 4 and the LP numerics of §4 (70.7° with C = 2.135, 83.65° with C = 5.0543); Remark 6.1 (conditional on (H)); Proposition 7.1; the remark in §1.4 that α = 2 gives C₀ ≤ g(2) + 1 = 7, so Axler's 7 is "probably" obtained in the same way (unverified: Axler not accessed); the re-evaluated numerics of §8 (evidence only) |
| **blind only (∗)** | Theorem 1(b) (C₀ ≤ 16/π, C₀ ≤ g(1.14) < 5.0543), Lemma 2.8 and the certificate of §2.4; in Remark 2.11, the exactness of g(α) for the operator of (2.3); the elementary C₀ ≤ 5.358 (Remark 2.6) |
| **new in the paper (‡)** | Table 1, recomputed and certified entry by entry (`table_thm2.py`); the floating-point cross-check of Theorem 1(b) (`c0_column_norm_check.py`); in Remark 6.1, the combination with Theorem 1(b) (83.697°, conditional); the degree-16 C₀₀ witness with phases, ratio 2.145773 on the optimization grid and 2.145773 / 2.145772 on two independent grids (`c00_lower_deg16.py`), hence C₀₀ ≥ 2.1457 numerically; the inequality "(i) ≥ (1.2) wherever (1.2) > 0" with its one-line proof (after Theorem 2; the hostile audit compared the two bounds only at 85°, 86°, 88°, 90°) |

## Verification by the writer

- **Theorem 1(b) (blind only).** I reviewed every step of the blind's R3 proof: (2.3) via Lemma 2.1; Tonelli; the
  Cauchy–Schwarz expansion of |2K − 1|²|1 − ζ|^β and the four ₂F₁ values via Lemma 2.4 with the principal branches; the bounds
  (2.9); and the convexity argument on [x₂, 1) (needs α ≥ 1). I reran `r3_c0_exact_kernel.py` (output identical). As an
  independent floating-point check I wrote `c0_column_norm_check.py`, a polar quadrature of Φ_α centred at z = 1 with a
  logarithmic radial variable. For α = 1.14 it gives Φ below B at the sampled points and Φ increasing to 2G(1) = 2.3617885108.
  The maximum of B on a 2001-point grid of [0, 0.95] is 2.322565765 < 2G(1), and the maximum of 2G + (1−x)^α on a 1001-point
  grid of [0.95, 1 − 10⁻¹²] is 2.361788511 ≤ 2G(1). The same holds for α = 1 (2.474507476 and 2.546479089 against
  2G(1) = 2.54647908947). The values agree to 5 digits with the blind's `phi_quadrature_check.py` at x = 0.9 and 0.95. So I state
  C₀ < 5.0543 in Theorem 1(b), marked (∗).
- **Table 1.** `table_thm2.py` (Arb, 256 bits) checks that each printed entry is at most the lower end of the ball of the bound
  ("all printed entries certified: True"). It also certifies values at 87° and 89°, which are not printed in the table.
  The constructor's table printed 0.0053 at 84° and 0.0388 at 86° (m1). The paper prints 0.005290 and 0.03877.
- **(i) ≥ (1.2).** Checked algebraically: the difference is 2cC(t − 1 + 1/C)/(2C(1−c)) with t = tan(ε/2), and (1.2) > 0
  forces t > (√(1+4C²) − 1)/(2C) ≥ 1 − 1/C. Also checked numerically for C ∈ {1, 1.5, 2.135, 5.0543, 7, 50}.
- **Reruns** (the outputs in `code/` are the reruns, done in `/tmp/bam-work`):
  - Identical to the stored outputs: r2_c00_kernel, r3_c0_exact_kernel, r3_c0_bound, r4_threshold, sanity_checks,
    phi_quadrature_check, interval_constants, os88_direct, lp_cap_check, c00_spot, kernel_bounds.
  - Identical apart from a trailing "EXIT=0" status line in the stored file: lemma_checks, spot_numerics.
  - linear_cap: identical except for line 19 (the m7 fix).
  - c00_lower: two lines differ. At n = 12 the ratios are 2.089323 / 2.089324 against the stored 2.089324 / 2.089325. At n = 8
    the ratio is 1.992060 against 1.992061, with the diagnostic c0/|c| printed as 0.0 against 0.001. The stored file also
    has a trailing "DONE" line. This is optimizer noise.
  - Not rerun: sector_min, sector_min_hi, families, locuni_min, locuni_check, real_min, halfplane_min, extrap and analyse_opt
    (long optimizations). Their stored logs are included byte-identical, renamed `.out` → `.txt`.
- **Sources checked by the writer.** Liu, JFA 268 (2015), no. 2, 255–277, doi 10.1016/j.jfa.2014.09.027: Theorem 1.3(ii) (the
  bound) and Corollary 3.2 (the exact supremum), checked online. The other bibliographic data come from NOTE.md, the
  constructor, the hostile audit (which read OS88 and Hu94 and checked the citing literature) and the problem file.
- **Code changes when copying.** `spot_numerics.py`: data path set to `./`. `locuni_check.py`: optional file argument, so the
  stored 45° map is checked with `python3 locuni_check.py 45 locuni_eps45_deg4.json`. `linear_cap.py`: the m7 fix. Docstrings of
  the blind scripts: output names `.out` → `.txt`. Outputs renamed `.out` → `.txt`.

## Flagged items

1. **Theorem 1(b) is blind-only (∗).** The coordinator's verdict lists C₀ < 5.0543 as verified, but the hostile audit did not
   check the blind's R3 strong form. It rests on Lemma 2.8 and a ball-arithmetic certificate over 4000 pieces
   (`r3_c0_exact_kernel.py`), reviewed and cross-checked by me only. Nothing else in the paper depends on it except Remark 6.1's
   83.697° (conditional anyway). If it fails, Remark 2.6 (C₀ < 5.6114, hostile-verified) remains.
2. **‡ items await audit:**
   - the recomputed Table 1;
   - the floating-point cross-check of Theorem 1(b);
   - the degree-16 C₀₀ witness (2.1457, numerical);
   - Remark 6.1 combined with Theorem 1(b);
   - the inequality (i) ≥ (1.2) with its proof.
3. **Remark 6.1 is conditional on Huang's theorem (H).**
   - Hu93 was not seen by anyone.
   - The statement was checked at the source in Hu94, Theorem 3 (NOTE.md). The hostile audit notes that the case k′ = 0 is
     the one used.
4. **Axler's survey [Ax88] was not accessed.** §1.4 says that Axler's C₀ < 7 is "probably" the case α = 2 of the same
   estimate and that we could not check it; the remark is marked †.
5. **The LP statements of §4** are numerical (discretized LP, floating-point atoms), as the paper says: δ_lin(ε; 2.135) = 0 for
   ε ≤ 70.7°, and δ_lin(83.65°; 5.0543) = 0. The hostile audit certified feasible measures for the two thresholds.
6. **Sources of quotes and page references.**
   - The MS99 p. 94 and NS04 §1 quotes are verbatim as recorded in NOTE.md. MS99 was read in full there; NS04 was quoted from
     arXiv:math/0410341.
   - The OS88 page references (§2, pp. 500–501; §3; p. 498) come from the hostile audit's reading.
   - The writer did not re-read these papers.
7. **Not rerun:** the long optimizations of §8 (see above). They are evidence only.
8. **Changes made at the end of writing** (after the last full proofread, all in the final build):
   - Remark 2.12 and the Axler remark of §1.4 are now marked †.
   - The numerical C₀₀ bound in §1.3 is updated to 2.1457.
   - The proof of (i) ≥ (1.2) is added (‡).
   - The rerun list in §9 now includes lemma_checks.py.

## Sources read (md5)

| file | md5 |
|---|---|
| `targets/ROLES.md` | `29591905c29f7e8ce274ec770f358e29` |
| `targets/bergman-angular-mass/AUDIT.md` | `5d6039646baba8d26ed3a996cb383fc1` |
| `targets/bergman-angular-mass/NOTE.md` | `0da63b662b670034e9aaade603bff1ae` |
| `targets/bergman-angular-mass/constructor_A.md` | `daf9254e5828d9c30e62be1e716fdcb1` |
| `targets/bergman-angular-mass/audit_hostile_A.md` | `aa037667603f6fdb8b7b4df95b8aaec7` |
| `targets/bergman-angular-mass/blind_reconstruction_A.md` | `53b9cf1be34b330321bb177da22cc01e` |
| `targets/bergman-angular-mass/blind_statements_A.md` | `dff97df19022cfc37e8400c2d17a7007` |
| `problems/N062-marshall-smith-angular-mass-inequality-without-u/problem.tex` | `91ad3d2c875fd7625ecbbfa6b1f564d0` |
| `paper/poincare-cube-lp/main.tex` (house style) | `9495575877e7d4d8e362222d6af3d6a2` |
| `paper/poincare-cube-lp/STATUS.md` (house style) | `65d785d054cb7ba175626373de5be491` |

## Code (md5)

Origin: blind reconstruction (`code_blind_A/`): r2_c00_kernel, r3_c0_exact_kernel, r3_c0_bound, r4_threshold, sanity_checks,
phi_quadrature_check. Hostile audit (`code_hostile_A/`): interval_constants, os88_direct, lemma_checks, lp_cap_check, c00_spot,
spot_numerics. New in the paper: table_thm2, c0_column_norm_check, c00_lower_deg16 (+ coeffs). Everything else: constructor
(`code_A/`).

```
86339f09b6942db86e9cdad96d932634  analyse_opt_hi.txt
3455f2518dc825509eeb805002ab3d1b  analyse_opt.py
7d0c78cd3b7626fe52053c586f698cde  analyse_opt.txt
d370fa66d91a60b926f4b65eb9c84928  c00_lower_deg16_coeffs.txt
1fb3fbd7153ae3a06afe844048ba8149  c00_lower_deg16.py
adac90aa1830019ffe7fec647fb4d1ca  c00_lower_deg16.txt
a04c28618be5424b5c2016acfd85fa30  c00_lower.py
9a74ebce20073e6fd886b1690765bba3  c00_lower.txt
2c3d990e7470fb7361195049fb498dc3  c00_spot.py
e7e17676388e4be944269328030c905a  c00_spot.txt
152dcbfd233b896a5bedd711d051361b  c0_column_norm_check.py
818a5615483794239c1bb5fca502780b  c0_column_norm_check.txt
7b15ec042233b0f8d6258c41779b74b3  extrap.py
3f8fa544aa3da1155ec2591cb8725614  extrap.txt
0d6bde06ef2f8d9e99e344538c5347cf  families.py
dbc6663428b45a71dfe111cc1267ee46  families.txt
29601c84a89e55d6093bb19f8e63d93b  halfplane_eps45.json
e3bdd89f7c30eeb6fc66331d9abeab15  halfplane_eps45.txt
d8d0b8b60b086873d275b6441725ac89  halfplane_min.py
08c8bc61b964ce06551624c48bc1d65a  interval_constants.py
e1bf008b3fa52823ddd3322228eba0c3  interval_constants.txt
3485d4b56f37186fe093741d0ff3490f  kernel_bounds.py
f8bc64ef8fbbf14e6c8f2eed9697747b  kernel_bounds.txt
4cfbafb488b56dbc724b6299d78330eb  lemma_checks.py
e9d9bd28df85df1a25d5fe9433ff9433  lemma_checks.txt
09ddbec3fb2b70deb25a5e0086e39b72  linear_cap.py
9f8f610773ebd10a31193e72b45aa507  linear_cap.txt
8364a84ba547f267478f3c178e2b4032  locuni_check_eps30.txt
6b5aacee35866012bd7a6e450dedebde  locuni_check_eps45_deg4.txt
38c75fc72a86feb3548cd59686ca3952  locuni_check.py
ab36bb37f9aea77c1c92dde1985179d2  locuni_eps30.json
d4666bc994f21398dd99537d2f83f181  locuni_eps30.txt
a9e476e99e6d3525cf59ce933f0ff5d7  locuni_eps45_deg4.json
45f7e9bb2bb5171c179ac80b7d9048a2  locuni_eps45.txt
e7c455a2d8ca46a08da00b2e367e51ab  locuni_min.py
2c40202891fc8cc470e0bf57fc2fe404  lp_cap_check.py
c10af8e1ec5cd401d08a4c07ba7673df  lp_cap_check.txt
088c5445027d6f710681f40abf7fd4dd  os88_direct.py
92e7963687230bb067590e0ab2fc0ff0  os88_direct.txt
6ed64781208b98afc6fdc55fe180520e  phi_quadrature_check.py
1753d6a99c7a7a1ef1b2c3581e84a5e4  phi_quadrature_check.txt
24c128e3945839c70ca693f105ee72c3  quad.py
b0e50e0d96afdfdd30fb1c14e07e9ace  r2_c00_kernel.py
ec93475188c26844293457bf5ca37430  r2_c00_kernel.txt
dc10f211aab7e284c5288b4b230d218b  r3_c0_bound.py
04392a58891ff9a94dc729210c9ca638  r3_c0_bound.txt
332ae26c37609db45750b69a8994b0f2  r3_c0_exact_kernel.py
cdf272e923c984260ed828ed7053ccc4  r3_c0_exact_kernel.txt
4d8d704ea55f290a43181e4d81ea4187  r4_threshold.py
149581f592df624b377c98ac808e3632  r4_threshold.txt
dcd40ed960a961ff2dca0fc68b793749  real_min_eps45.json
7ad551a76da1d571fec94ff423570e7b  real_min_eps45.txt
868e531f5b85e9f5eaca6c98d2398f4c  real_min.py
0766bd9a62a326586da015fe6af6f602  sanity_checks.py
0342cfb3a00d3bf588ddebf397948f66  sanity_checks.txt
78e41dd39f014c857a5cf021c17017e3  sector_min_eps30_hi.json
d37cf754a7745092bfd2b44210039345  sector_min_eps30_hi.txt
e0f40285b67279959b68630116093b95  sector_min_eps30.json
618961655bc170d3aaab60dca0c6aa1b  sector_min_eps30.txt
30cc52c7f5647fa4c63fef028c32f15a  sector_min_eps45_hi2.json
1f4ce9c0006efd4750855a0c3b71246b  sector_min_eps45_hi2.txt
b6f1dc021ec43911226f021734bed6c2  sector_min_eps45_hi.json
c20551a8ed5f01a06e0da0e22cd2059e  sector_min_eps45_hi.txt
76465ba617477c810a6eac881ed12615  sector_min_eps45.json
9d56abc66f55e6f1bebecf025b253583  sector_min_eps45.txt
269078b17a2ba344f62eb5792cdc2571  sector_min_eps60.json
697f6751f8f3a2aaa650508c0c1ffac3  sector_min_eps60.txt
8e7535f03247dee67c21628a8ca42856  sector_min_eps90.json
8f77ea2c5e78668e166699ca73db0e5d  sector_min_eps90.txt
c0c279ae3ed336d1725bfbbb0e7e6f55  sector_min_hi.py
9e6fa23da1176a2cc72964fc21742e87  sector_min.py
876db0a25c869037965516866e524110  spot_numerics.py
2da085039ff02d59f083209fdee21725  spot_numerics.txt
fb7ad43e596a852b0d77453ca524bd02  table_thm2.py
0aaa764e45bf4f23c0c72983debe0019  table_thm2.txt
```
