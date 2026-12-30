Curated by Paata Ivanisvili

# Revisions — paper/mps-inequality

Response to `AUDIT_paper_1.md` (R1–R6) and `AUDIT_paper_2.md` (R1–R4). Both audits returned PASS WITH MINOR REVISIONS.
"Old l." refers to the audited `main.tex`; "new l." refers to the revised one.

| | `main.tex` (md5, lines) | `main.pdf` (md5, pages) |
|---|---|---|
| audited | `cfe35873e6c961bdd7ab85c274b8ffa4`, 461 | `d888c66651fb66844ce4d8429fdce36b`, 9 pp. |
| revised | `fbb5600deead59df7f04ba4a34bc4ee5`, 454 | `f630d1d4d782c6379c19e38ab2680f61`, 10 pp. |

- Three pdflatex passes give no warnings, no overfull boxes and no undefined references (`main.log`).
- `pdftotext` shows no "??".
- Auxiliary files were removed with `latexmk -c`.
- The extra page comes from the proof in Remark 2.1 and the longer §6 introduction and §6.5.
- The last line before the bibliography is unchanged (new l. 426).
- Every number below is taken from `code/verify_tables.txt`, except the Remark 5.3 values, which come from `code/hardy_family.txt`.

## Audit 1

**R1 (Remark 2.1 is false; reword l. 366).**
- Old l. 159–161 are replaced by new l. 146–156, Remark 2.1 (`\label{rem:lipschitz}`). It states that each C_N is Lipschitz on [1, ∞):
  for 1 ≤ Δ < Δ′,
  C_N(Δ) ≤ C_N(Δ′) ≤ (Δ/Δ′) C_N(Δ) + N(1 − Δ/Δ′) ≤ C_N(Δ) + N(Δ′ − Δ).
- The proof is audit 1's dilation argument. Dilate by κ = Δ′/Δ, and use |f_{Λ,a}| ≤ Σ|a_j| ≤ N·W(a) on [−κ/2, κ/2] \ I, a set of
  length κ − 1. The last inequality uses C_N ≥ 0 and 1 − Δ/Δ′ ≤ Δ′ − Δ.
- The remark ends: "The bound deteriorates as N → ∞, and we do not know whether C is left-continuous, for instance whether
  lim_{Δ↑2} C(Δ) = C(2)."
- Old l. 366, now new l. 359, reads: "The steep increases just below Δ=2 and Δ=4 match the mechanism of Lemma 3.1: steps slightly
  below 2m stop being admissible as Δ approaches 2m. By Remark 2.1, C_32 itself is continuous."
- As evidence, new searches at Δ = 1.96, 1.97, 1.98 and 1.99 were added. The best values at Δ = 1.95, 1.96 and 1.97 are 0.37897,
  0.39931 and 0.42525, attained by the arithmetic progressions with step Δ. They agree with the dilation table of audit 1.

**R2 (round upper bounds up).**
- *Convention.* New l. 328 (old l. 335) says that every value of ρ or of ∫_I|f| at an explicit configuration, in §6 and in
  Remark 5.3, is an upper bound for C_N(Δ) or L_N(Δ) and is rounded up in the last digit shown. Ratios and differences are rounded to
  the nearest digit.
- *Quadrature.* The same line says that `verify_tables.py` now uses Gauss–Legendre on panels graded geometrically toward the local
  minima of |f| (`core.breakpoints`, `core.l1norm_graded`). The 10-node and 20-node results agree to within 1e-12; the largest
  difference is 6e-13. It also says that the search logs use a coarser quadrature and can differ in the last digit. The old claims
  "10⁻¹⁵ / 10⁻⁵" are removed.
- *Table 1, best ρ* (new l. 342–349): 0.42710, 0.35908, 0.33102, 0.31475, 0.29571, 0.28439, 0.27086, 0.26264.
- *Table 1, consecutive integers:* 0.62560, 0.56436, 0.53685, 0.52015, 0.49987, 0.48739, 0.47201, 0.46242.
- *Table 1, other columns:* the ratios and gaps are unchanged.
- *Table 2, best found* (new l. 370–375): 1.33355, 1.46491, 1.59929, 1.75078, **1.89197**, 2.03142.
- *Table 2, best dilation:* the column is now evaluated at the displayed step g, the optimal step rounded to three decimals (stated at
  new l. 362). The values are 1.40175, 1.57016, 1.73521, 1.89673, 2.05520, 2.21153. The ‖D_N‖₁ and difference columns are unchanged.
- *§6.3* (new l. 359):
  - C_32(Δ) ≤ 0.31475 for Δ ≤ 1.641.
  - 0.31476, 0.31695, 0.32547 at Δ = 1.65, 1.75, 1.85.
  - 0.37897, 0.39931, 0.42525 at Δ = 1.95, 1.96, 1.97.
  - 0.43096 for 1.98 ≤ Δ ≤ 3, from one set with gaps 3.726–3.931.
  - 0.43894 at Δ = 3.9 and 0.46424 at Δ = 4.
- *Remark 5.3* (new l. 323): 0.3652 and 0.2041 for N = 10⁶; 0.4849 and 0.3013 for N = 64. These are compared with 0.46242 and 0.26264
  from Table 1.

**R3 (§6.5: the Ingham-type sets are translates).**
- New l. 383 (old l. 390) states that Ingham's sets {±(n + (1+α)/2) : 0 ≤ n < N/2} are translates of Λ_{N/2}^α, and that
  translation does not change ρ.
- It also states that Λ_{N/2}^{1/2} is a translate of {±(n + 3/4)}, and that the standard starts give r_N = 1.001, 1.009, 1.010,
  1.011.
- The genuine Ingham family α = 0.2 is added: r_N = 0.989, 0.995, 0.998, 1.001 (`fam_ingham60.txt`).
- The random-phase values (audit 2, R3) are given in the same paragraph.
- The conclusion now refers only to these sets: "all values found for them have r_N > 0.95, while the ratios in Table 1 are below
  0.64 for N ≥ 16." The dyadic family and the dilations are listed afterwards.

**R4 (interior gaps).** New l. 362 (old l. 369) now reads "between 1.75 and 1.98 inside". After dropping N/8 gaps at each end, the
interior gaps lie in [1.755, 1.973] (`verify_tables.txt`).

**R5 ("Nazarov's constants").** Both places now read "the best constants c(Δ) in Nazarov's inequality": new l. 39 (abstract, old
l. 50) and new l. 99 (Proposition 1.1(c), old l. 110).

**R6 (bibliography).**
- [Na], new l. 448 (old l. 455): the title is now "On a proof of the Littlewood conjecture by McGehee, Pigno and Smith". Verified on
  Math-Net.Ru: Algebra i Analiz 7:2 (1995), 106–120, and the English translation in St. Petersburg Math. J. 7:2 (1996), 265–275.
- [Na], provenance note at new l. 60 (old l. 71): the added clause reads "where the paper is titled 'Some remarks on the
  Smith-Pinio-McGehee proof of Littlewood's conjecture'". This is verbatim from the TeX file, l. 27–28.
- [Du], new l. 430 (old l. 437): "Academic Press, New York and London, 1970". Verified: MR0268655, Zbl 0215.20203.

**Optional items applied.**
- S1: new l. 120 reads "This gives C_Z ≤ 1/π, which also follows from the classical fact that the constant π in Hardy's inequality is
  sharp". New l. 282 reads "Proposition 5.2(a) below is a quantitative form of this classical fact".
- S2: new l. 86 reads "0 < δ < δ_*".
- S3: new l. 203 notes that Zygmund's (12.1) is stated for odd N, and that even N follow from |‖D_{N+1}‖₁ − ‖D_N‖₁| ≤ 1.
- S4: new l. 277 reads "which, by Ingham's example, cannot hold for all 1-separated Λ with a fixed η > 0 and a fixed bound on
  ‖φ‖_∞".
- S5: new l. 313 reads "The rank of n in {0,…,2N−2} is n+1, and a_n > 0 by Lemma 5.1(i), so W(a) = S_N."
- S6: new l. 331 drops the unlogged claim about N = 16 and 24 and the intermediate numbers. It now reads "For N = 32, 48 and 64 it
  improved the multi-start values, and for N = 96 and 128 only continuation was used."
  - The multi-start values 0.31653, 0.30523 and 0.29576 are in `search_small.txt` and `search_large.txt`.
  - The continuation results are the stored configurations `configs/mps_N{32,48,64}.txt`, with sources `cont_N*.json`.
  - The N = 32 continuation run log is not stored.
- S7: new l. 356 now reads "to within 4.2·10⁻³ radians"; the maximum is 4.16·10⁻³ at N = 24.

**Not applied.** S8 is optional context; the unrefereed preprint it mentions is not cited.

## Audit 2

- **R1 (Remark 2.1).** See audit 1, R1. Audit 1's bound is stated and proved, as permitted ("prove whichever bound you state"). It is
  sharper than C_N(Δ) + πN(N−1)(Δ′ − Δ) in its dependence on N.
- **R2 (l. 366).** See audit 1, R1. The sentence uses "steep increases … as Δ approaches 2m", followed by "By Remark 2.1, C_32 itself is
  continuous."
- **R3 (§6.5).**
  - (a) The translate identity is stated; see audit 1, R3.
  - (b) `two_block.py` reruns N = 16, 32, 64 and 128. It uses the common-phase start, a translated-window start and six
    random-phase starts, and every value is recomputed with `l1norm_graded`. The resulting bounds are r_16 ≤ 0.9506 (ρ =
    0.536448516596), r_32 ≤ 0.9585 (ρ = 0.498550345017), r_64 ≤ 0.9634 and r_128 ≤ 0.9670.
  - The new optima are slightly below audit 2's (0.536449327505 and 0.498550672857), and the configurations are stored in
    `configs/twoblock_N*.txt`.
  - New l. 383 also records that the phases of consecutive coefficients differ by nearly π (median 0.89π to 0.99π in absolute value).
    Since Λ_{N/2}^{1/2} ⊂ ½Z, f is 2-periodic, and multiplying a_j by e(λ_j/2) replaces I by I + ½.
- **R4 (Hardy switch).**
  - Old l. 8–18 (the comment block, `\newif\ifHardy`, `\Hardytrue` and a blank line) are deleted.
  - All markers are removed and the enclosed text is kept: old l. 50, 131, 133, 208, 285, 331 and 341.
  - The inline conditionals at old l. 208 and 341 became plain text (new l. 203 and 334).
  - §5 is now unconditional (new l. 280–324).
- **Optional items.**
  - O2 = S2 and O5 = S3 are applied.
  - O4: both titles of [Na] are given (new l. 60 and 448).
  - O1 is not applied; the coefficient 1/π of log log N is still a valid bound.
  - O3 is not applied; Remark 2.1 covers continuity, and Proposition 1.1(c) is unchanged apart from R5.

## Code changes (`code/`, all files < 1 MB)

| File | Change | md5 |
|---|---|---|
| `core.py` | adds `breakpoints` and `l1norm_graded` | `63086847a0f988db95f9fbd4da7b41d0` |
| `verify_tables.py` | rewritten: graded quadrature at 10 and 20 nodes; upper bounds rounded up; Table 2 dilation at the 3-decimal step; §6.3 from `configs/delta_N32_D*.txt`, with separation checked exactly on the decimal frequencies; §6.5 two-block values | `c5a38f23d6964085aa0d936809683570` |
| `verify_tables.txt` | its output | `53b35ccdca2c50bc85282e4a23c3cf42` |
| `delta_profile.py` | stores the best configuration for each Δ | `d3af70ab4c2946ede288ac634ed860a2` |
| `delta_profile_N32.txt` | rerun for 17 values of Δ (adds 1.96, 1.97, 1.98 and 1.99 to the previous 13); the 17 configurations are in `configs/delta_N32_D*.txt` | `2d46f3221973f9fee23738a8e19d5ace` |
| `two_block.py` | new | `46aeeb50c7391b755655141bf9fc0f00` |
| `two_block.txt` | its output; the configurations are in `configs/twoblock_N{16,32,64,128}.txt` | `f655b180b56f57c3cf48f1937335871d` |
| `hardy_family.py` | prints more digits; "removable" removed from the docstring | `ca87f6f7be60827b294084bb9be25572` |
| `hardy_family.txt` | its output | `8d04bdf660ded484a092502907b5c46e` |

## Second round (after audit 1's re-review)
- Table 2: ‖D_N‖₁ now rounded up like every other integral value (l. 328 rule): N = 8: 1.83238 → 1.83239 (exact 1.832384077); N = 32:
  2.39405 → 2.39406 (exact 2.394052838); the other entries already agree with rounding up (recomputed with mpmath to 12 digits). Recompiled.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.

## Version 2, revision 1 (2026-12-09 03:49 PT, coordinator)
Applied with auditor 1's exact texts (`AUDIT_paper_1_v2.md`, F1–F5); auditor 2's two required fixes are F3 and F4:
- F1: Lemma 6.2, \cite[Theorem~2, inequality~(1.6)]{MV}.
- F2: Remark 6.11, 76.15… (was 76.16).
- F3: Remark 6.11, upward leakage at most 0.214 for runs of length ≥ 32 (was 0.117; dual_indep.txt shows 0.2132).
- F4: Remark 6.11, the contribution 0.511 of T_0 (was 0.512; exact 0.51149993).
- F5: survey [JS] in its published numbering (§3.2; Lemmas 3.9, 3.10–3.15, 3.13), arXiv v1 numbers in parentheses.
No other change. Clean build, 17 pp.

## Version 3, revision 1 (2026-12-09 09:05 PT, coordinator)
Merged `AUDIT_paper_1_v3.md` (F1–F6, C1–C2) and `AUDIT_paper_2_v3.md` (R1–R5), with their exact texts:
- Lemma 7.1 proof and after Lemma 7.3: '≤' / 'at most' κ log 2 (F1, valid at κ = 0).
- Remark 7.7: 'κ < 0.010598' (R1; covers F2).
- Abstract: 'the drift may be unbounded' (F3). Credits §1.6: the easy cases of Remark 1.3 (F4).
- Remark 7.8: Nazarov's theorem gives ρ ≥ C(1+δ_N) → C(1), not known to be positive (R2). Remark 7.9: uncut leakage grows by 0.13–0.17 per doubling of m (R3).
- §8.6: the sets {2j − log(j+10)} with ratios 0.660 (N = 64) and 0.607 (N = 256), script mellin_C.py (F5); gaps between 1.47 and 1.78 (F6 ⊃ R4).
- Code (R5; covers C1, C2): shipped `code/large_search/cont_N128.json`, `out_free.json`, `fft_int.json` (from the target folders, md5 283f2822…, 0ba10c36…, 3a4f699b…); path edits in dense_C.py (line 63) and free_check.py (line 32); docstrings of free_check.py and export_free.py.
No other change. Clean build, 25 pp.

## Version 3, revision 2 (2026-12-09 09:12 PT, coordinator)
Audit 2's confirmation of revision 1 FAILED on one point (the new credits phrase also covered {2j + κ log j}, which is 2-separated). Applied its exact fix in §1.6:
'which do not apply to the sets of Remark~\ref{rem:class}' → 'which do not apply to the sets $\{j+\kappa\log j:1\le j\le N\}$ of Remark~\ref{rem:class}'.
No other change. Clean build, 25 pp.


## Version 4 (22 December 2026)

The changes from version 3 to version 4 are listed in `STATUS.md`. Draft 1 of version 4 (`main.tex` 35b80a6d127817e308b3d769ad4b47c8, 995 lines) was read by the two paper auditors of `paper/mps-critical-length`; their reports are in that folder. A1 = `AUDIT_paper_1.md`, A2 = `AUDIT_paper_2.md`. These are all changes between draft 1 and the final version 4 (`main.tex` 619ac8a62f85a515aa32962bdaf48f16, 06:12 PT):

| Place | Change | Source |
|---|---|---|
| Abstract; introduction, last paragraph before Section 1.1; after Question 9.2 | "if the arguments of the nonzero coefficients lie in a fixed arc of length less than π"; before: "for coefficients in a half-plane". The theorem of the second paper bounds the integral by ΣRe(ω̄a_j)/j, and for real coefficients of both signs this is 0 | A1-I1, A2-M1 |
| After Proposition 1.1 | the example of a known bound is C(1+δ) ≥ cδ³; before: cδ^{15/2} | A2-m5 |
| Remark 7.6 | "with a script in the directory `twisted_sets`"; before, the text gave a file name with internal jargon. The file itself keeps its name, because older records quote it | A1, Section 3 |

## Version 5 (22 December 2026)

Basis: version 4 (`main.tex` 619ac8a62f85a515aa32962bdaf48f16). Result: `main.tex` b7797638290c2877de835fbae8b2bc02, 25 pages. Only passages on the open cases and one bibliography entry change. No theorem, proof, table, constant or number changes. The abstract is not changed. [Iv2] = version 2 of `paper/mps-critical-length`.

The draft (`main.tex` 83ac6764f12f88e8e2d1ee71665c07bd) was read by both readers of version 2 of that paper (`paper/mps-critical-length/AUDIT_paper_v2_1.md`, `AUDIT_paper_v2_2.md`; 0 fatal, 0 major, 1 minor each). Both fixes are applied: "version 2" in the entry [Iv2] (v2_1), and the condition λ_j − λ_1 ≤ Qj in the last sentence after Question 9.1 (v2_2, I5).

| Version 4, line | Change | Basis |
|---|---|---|
| 68 (introduction, last sentence of the paragraph) | the inequality at Δ = 1 for all coefficients now in three cases: blocks outside one coset that are short or sparse; chains of runs with geometrically growing starting ranks; residues modulo 1 in an arc of length less than ½ (the last two if λ_j − λ_1 ≤ Qj) | [Iv2], Theorems 1.5, 1.9, 1.11 |
| 926 (after Question 9.1) | two more cases in which the constant does not depend on the number of runs; what is missing | [Iv2], Theorems 1.9, 1.11 |
| 932 (after Question 9.2) | the question is answered: positive for all coefficients, with an absolute constant; new simplest open case | [Iv2], Corollary 1.10, Question 10.2 |
| 941 (after Question 9.3) | "another answer to Question 9.2"; Question 9.3 itself is not answered | [Iv2], Section 9 |
| 943 (before Question 9.4, last sentence) | the discussion of the jump ½ concerns one junction; with many junctions other jumps can be difficult, too | [Iv2], Section 10 (gaps 5/3) |
| 952 (after Question 9.4, (a)) | positive for every θ ≠ ½ for sets with λ_j − λ_1 ≤ Qj; for θ = ½ if the starting ranks grow geometrically; the two cases that remain open | [Iv2], Corollary 1.12, Theorem 1.9 |
| 952 (after Question 9.4, (b)) | positive if the residues modulo 1 lie in an arc of a fixed length less than ½ | [Iv2], Theorem 1.11 with Q = G |
| 975 (bibliography, [Iv2]) | "version 2" added | the numbers above are those of version 2 |

**Full texts.** Each old text occurs exactly once in version 4.

1. **Section 1, paragraph after the question, last sentence.** Version 4 l. 68, version 5 l. 68.
   - Old: `in particular for $a_j=1$, and for all coefficients if the frequencies outside one coset of $\Z$ form blocks that are short or locally sparser than the integers.`
   - New: `in particular for $a_j=1$, and for all coefficients in three cases: if the frequencies outside one coset of $\Z$ form blocks that are short or locally sparser than the integers; if $\lambda_j-\lambda_1\le Qj$ and the frequencies form a chain of lattice runs in arbitrary cosets whose starting ranks grow geometrically; and if $\lambda_j-\lambda_1\le Qj$ and the residues of the frequencies modulo $1$ lie in an arc of length less than $\frac12$.`
2. **Section 9, after Question 9.1, last sentence.** Version 4 l. 926, version 5 l. 926.
   - Old: `There the pairings are cancelled and not absorbed. What is missing at a fast gap is discussed after Question~\ref{q:junction}.`
   - New: `There the pairings are cancelled and not absorbed. By \cite[Theorems~1.9 and~1.11]{Iv2} such a bound, whatever the number of the runs is, holds in two more cases, if $\lambda_j-\lambda_1\le Qj$ for all $j$: if the ranks $r_1<r_2<\cdots$ at which the runs begin satisfy $r_{i+1}\ge(1+\kappa)r_i$ for $i\ge2$, with a constant $c(Q,\kappa)$, and if the residues of the elements of $\Lambda$ modulo $1$ lie in an arc of length $\eta<\frac12$, with a constant $c(\eta,Q)$. What is missing, for sets with $\lambda_j-\lambda_1\le Qj$, is a dual function for many fast gaps at comparable ranks when the residues do not lie in such an arc.`
3. **Section 9, after Question 9.2.** Version 4 l. 932, version 5 l. 932.
   - Old: `which is weaker than Proposition~\ref{prop:reduction}(a). This seems to be the first open case; we cannot decide it even if $\theta_i$ alternates between $0$ and $\frac12$ (see \cite[Section~9]{Iv2}). Corollary~\ref{cor:I} does not help`
   - New: `which is weaker than Proposition~\ref{prop:reduction}(a). In the earlier versions of this paper the question was open. The answer is positive for all coefficients, with an absolute constant, by \cite[Corollary~1.10]{Iv2}. Now the simplest open case seems to be that of many runs of equal length that lie alternately in $\Z$ and in $\frac12+\Z$, see \cite[Question~10.2]{Iv2}. Corollary~\ref{cor:I} does not help for the sets of Question~\ref{q:dyadic}`
4. **Section 9, after Question 9.3, end of the paragraph.** Version 4 l. 941, version 5 l. 941.
   - Old: `if the constants are favourable, this would settle Question~\ref{q:dyadic} for jumps $\frac12$. We have not carried this out.`
   - New: `if the constants are favourable, this would give another answer to Question~\ref{q:dyadic} for jumps $\frac12$. We have not carried this out. The proof in \cite{Iv2} interpolates the dyadic pieces exactly and does not use functions of this form, and it does not answer Question~\ref{q:junction}.`
5. **Section 9, last paragraph before Question 9.4, last sentence.** Version 4 l. 943, version 5 l. 943.
   - Old: `This is why Question~\ref{q:junction} asks for an $L^1$ estimate at the jump $\frac12$.`
   - New: `This is why Question~\ref{q:junction} asks for an $L^1$ estimate at the jump $\frac12$. This discussion concerns a single junction. If there are many junctions at comparable ranks, other jumps can be difficult, too; see the last open case in \cite[Section~10]{Iv2}.`
6. **Section 9, after Question 9.4, part (a).** Version 4 l. 952, version 5 l. 952.
   - Old: `the number and the lengths of the runs in the other coset are arbitrary. So the open case is that of sets with unboundedly many long runs in both cosets.`
   - New: `the number and the lengths of the runs in the other coset are arbitrary. For every $\theta\ne\frac12$ it is positive for all sets with $\lambda_j-\lambda_1\le Qj$, with a constant that depends only on $\theta$ and $Q$, by \cite[Corollary~1.12]{Iv2}. For $\theta=\frac12$ it is positive if $\lambda_j-\lambda_1\le Qj$ and the starting ranks of the runs grow geometrically, by \cite[Theorem~1.9]{Iv2}. So two cases are open, both for sets with unboundedly many long runs in both cosets: $\theta=\frac12$ without geometric growth of the starting ranks, and arbitrary $\theta$ without a bound for the quotients $(\lambda_j-\lambda_1)/j$.`
7. **Section 9, after Question 9.4, part (b).** Version 4 l. 952, version 5 l. 952.
   - Old: `have a gap of length at least $1+\eta$ between them. In the open case there are, for every coset, long stretches of elements outside the coset with gaps close to $1$.`
   - New: `have a gap of length at least $1+\eta$ between them. By \cite[Theorem~1.11]{Iv2} with $Q=G$ it is also enough that the residues of the elements of $\Lambda$ modulo $1$ lie in an arc of a fixed length less than $\frac12$. In the open case there are, for every coset, long stretches of elements outside the coset with gaps close to $1$, and the residues do not lie in such an arc.`
8. **Bibliography, entry [Iv2].** Version 4 l. 975, version 5 l. 975.
   - Old: `for real frequencies}, companion paper, 2026.`
   - New: `for real frequencies}, companion paper, version~2, 2026.`

## Version 5.1 (29 December 2026, 18:21 PT): notes on the later paper only

Nazarov's question, which this paper calls open, has a negative answer: `paper/mps-critical-length-counterexample`, Theorem 1.1 (sheet N138). No theorem, proof, table, constant or number of a statement changed. The new sentences were not read by the paper auditors.

Basis: version 5, final, `main.tex` md5 `b7797638290c2877de835fbae8b2bc02`, 25 pages. Result: `main.tex` md5 `363b00181d7625fabc54b77f09aad57a`, 26 pages.

1. **Abstract.** Old: `For general frequencies and coefficients this question remains open.` New: `For general frequencies and coefficients the answer is negative, as is shown in a later paper.`
2. **Introduction,** new paragraph after the one that begins "In general the question in parentheses is open": `\emph{Added on 29 December 2026.} The question in parentheses has a negative answer \cite[Theorem~1.1]{Iv3}. The theorems of this paper are not affected, but the sentences that call the question open are outdated.`
3. **Section 9,** new paragraph after its first one: `\emph{Added on 29 December 2026.} By \cite{Iv3} we have $C(1)=0$, and $C^{(k)}$ tends to $0$ as $k\to\infty$, at least like a negative power of $\log k$. So the answer is no to the first part of Question~\ref{q:runs}, to Question~\ref{q:interleaved}(b) for $G\ge2$, and to Question~9.5. The second part of Question~\ref{q:runs}, Question~\ref{q:interleaved}(a) for $\theta=\frac12$ and Question~\ref{q:interleaved}(b) for $1<G<2$ remain open.`
4. **Bibliography, new entry** [Iv3] after [Iv2]: `Curated by Paata Ivanisvili, \emph{The McGehee--Pigno--Smith inequality for real frequencies fails at the critical length}, 2026.`

## Correction of the notes of version 5.1 (29 December 2026, 19:49 PT)

Two places. Abstract: `So the frequency sets of counterexamples have unboundedly many gaps` in place of `So a negative answer would require unboundedly many gaps`. Section 9, note of 29 December: the answer to Question 9.4(b) is no for every G > 1 (before: G ≥ 2), by Proposition 3.2 of the later paper, and the example does not decide the second part of Question 9.1 and Question 9.4(a) (before: these questions "remain open"). Reason: the paper audits of `paper/mps-critical-length-counterexample`. No theorem, proof, table, constant or number changed. `main.tex` md5 `5483bbb35e4d4a58fc19cf735a36f8e6`, 26 pages.
