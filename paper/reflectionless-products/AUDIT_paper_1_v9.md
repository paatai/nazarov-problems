# Paper audit 1, version 9 (reflectionless-products, problem N060)

Auditor: paper auditor 1 (version 9). Audit of 2026-12-11.

Audited: commit 24864869, `main.tex` md5 96d2667b5eac08bb5d11b8e1480d7d2e,
`main.pdf` md5 1f9dc0bdec5cccb2bca67929e03a1608, 104 pages. Compared with
version 8 (FINAL, commit b99f5342) via
`git diff b99f5342 24864869 -- paper/reflectionless-products/main.tex`
(saved in `code_audit1_v9/diff_v8_v9.txt`).

Record compared against: `targets/reflectionless-products/constructor_K.md`,
`audit_hostile_K.md` (F1–F7), `blind_reconstruction_K.md`, and the
eleventh-pass verdict at the end of `targets/reflectionless-products/AUDIT.md`.
I did not open `AUDIT_paper_2_v9.md` or the other auditor's scratch folder.

## Verdict: PASS WITH FIXES

Section 16 has no mathematical error. Every proof in it is complete and
correct and agrees with the verified record. The markers match the
eleventh-pass verdict. Nothing is overclaimed: (NS) under (H1) is called open
everywhere, and Theorem 16.12 is stated as conditional on (LG). The build is
clean and byte-identical to the committed PDF.

There are six required fixes. None of them changes a statement, a proof or the
marker of a result. They correct the following:

- R1, R2: what the stored bound 1.008 measures;
- R3: a false sentence about the audit's runs;
- R4: a hypothesis of [GK] that the paper leaves out;
- R5: the marker bookkeeping in the introduction of Section 16;
- R6: the list of output files that contain a warning.

## Required fixes (exact replacements in `main.tex`)

I checked each old string with `str.count`: it occurs exactly once in the v9
`main.tex`. The script `code_audit1_v9/apply_fixes.py` applies all six and
asserts uniqueness. I built the result in a fresh /tmp directory with four
pdflatex passes and the same SOURCE_DATE_EPOCH setting. Every pass exits with
0, and the log has 0 warnings, no overfull or underfull boxes and no undefined
references. The PDF has 104 pages and no `??`. The fixed `main.tex` has md5
c8658266494ed3c5dec882ed7c325844.

**R1 (Remark 16.16).** The stored "medium-min" in `k8_test_b*.txt` is computed
in `k8_test.py` only over gaps between two of the particles `T_n(x_{n,i})`. The
particle `T_n(r_n)` also has weight `2^{-n}`. Including the gaps next to it,
the minimum over all gaps between two particles of weight `2^{-n}` is 1.0033
(β = 0.2, n = 2, at the two gaps next to `T_n(r_n)`). I computed this with
`code_audit1_v9/k8_light_gaps.py`, which uses the same solver, for n = 2–11 and
the four values of β. The output is in `code_audit1_v9/k8_light_gaps.txt`, and
its other columns reproduce the stored medium-min and all-min. The sentence as
written is false, so it must be narrowed to what was computed.

old:
```
The ratios of the gaps between two particles of weight $2^{-n}$ are at least $1.008$.
```
new:
```
The ratios of the gaps between two of the particles $T_n(x_{n,i})$ are at least $1.008$.
```

**R2 (item (t), description of `k8_test.py`).** This is the same correction.

old:
```
over all gaps and over the gaps between two particles of weight $2^{-n}$, the one-sided
```
new:
```
over all gaps and over the gaps between two of the particles $T_n(x_{n,i})$, the one-sided
```

**R3 (Remark 16.16, the audit's runs).** The stored output
`targets/reflectionless-products/code_hostile_K/test1_K7_K9p_K8.txt` reports
the global minimum at a gap between two particles of the smallest weight in 4
of the 60 random trials. The paper's "in none of which" is therefore false. The
96 adversarial configurations report 0 (`test2_k7_squeeze.txt`).

I replayed the trials with `code_audit1_v9/replay_hostile_K7.py`; the output is
in `replay_hostile_K7.txt`. The 4 trials (17, 29, 37, 49) have all weights
equal and all ratios 1 ± 1e-15, so they are harmless. The replacement states
only what the stored outputs show.

old:
```
and found no violation of Lemma~\ref{lem:DMP} in $60$ random and $96$ adversarial configurations with integer weights, in none of which the smallest ratio was at a gap between two particles of the smallest weight;
```
new:
```
and found no violation of Lemma~\ref{lem:DMP} in $60$ random and $96$ adversarial configurations with integer weights; in the adversarial ones, the smallest ratio was never at a gap between two particles of the smallest weight;
```

**R4 (after Lemma 16.10, the citation of [GK]).** Georgakopoulos and
Kolountzakis assume that the repelling force is a strictly decreasing function
of the distance. Their abstract, arXiv:1604.01649, says "We allow an arbitrary
strictly monotone decreasing" force function. "Depends only on the distance"
leaves out this hypothesis. The citation of [GK] in §1.10 makes no claim about
the hypotheses and is fine.

old:
```
For identical particles with a repelling force that depends only on the distance, Georgakopoulos and Kolountzakis
```
new:
```
For identical particles with a repelling force that is a strictly decreasing function of the distance, Georgakopoulos and Kolountzakis
```

**R5 (introduction of Section 16, marker bookkeeping).** The introduction says
that the results used from earlier sections carry no marker. The proof of
Lemma `periodiccrit`, which Section 16 uses, contains a sentence marked
`\newinpaper` (Step 2, the case |m| ≥ N+R_1). That sentence was added in
writing and verified once. The `\newinpaper` sentence in the proof of Lemma
`potential` (periodicity of 𝒱) is not used by Section 16, and the ‡ part of
Theorem IP* (the R^d consequence) is not used either; "in the parts that we
use" covers both. The statement and the proof are not affected.

old:
```
and the proofs of Lemma~\ref{lem:periodiccrit} and Theorem~\ref{thm:ND}, none of which carries a marker.
```
new:
```
and the proofs of Lemma~\ref{lem:periodiccrit} and Theorem~\ref{thm:ND}, none of which carries a marker in the parts that we use, except the sentence marked \newinpaper\ in Step~2 of the proof of Lemma~\ref{lem:periodiccrit}.
```

**R6 (item (t), warnings in the outputs).** Item (t) names two output files
with a floating-point warning. In fact nine of the sixteen stored outputs
contain exactly one warning each, `qmin.py:32: RuntimeWarning: invalid value
encountered in multiply`:

- `dg_test_run1.txt`;
- the three `dg_test2_*.txt`;
- the two `dg_refine_*.txt`;
- the three `dg_adv_*.txt`.

The outputs of `k8_test.py`, `check_medium.py`, `dgmin_test.py` and
`k9p_check.py` contain none.

old:
```
The output files \texttt{dg\_refine\_atom.txt} and \texttt{dg\_refine\_random.txt} also contain a floating-point warning.
```
new:
```
Nine of the output files, all except those of \texttt{k8\_test.py}, \texttt{check\_medium.py}, \texttt{dgmin\_test.py} and \texttt{k9p\_check.py}, also contain one floating-point warning of \texttt{qmin.py}.
```

## Optional suggestions

- **O1 (abstract, §1.10, §17.1).** "reduces to … which holds numerically"
  could read "would follow from … which holds numerically for the computed
  levels (n ≤ 11)". The text nearby already makes clear that Theorem 16.12 is
  conditional, so this is not an overclaim.
- **O2 (§1.10).** "the weights are multiples of the smallest one, m" should
  add that the weights are normalized to total mass 1 per period. The bound
  1/(1+m) depends on that normalization, as in Lemma 16.10.
- **O3 (§1.11).** The novelty of Theorem 16.12 is attributed to the audit's
  literature search, but that search covered only K.1, K.4 and K.7 (Prop 16.2,
  Lemma 16.5 and Lemma 16.10). Either narrow the attribution or say "we know
  of no reference".
- **O4 (Lemma 16.7).** "this gives the equivalence with vague convergence"
  proves one direction explicitly. The converse (test with a hat function)
  could be added in one line.
- **O5 (Lemma 16.14, proof).**
  - The case n = 1 (all weights equal) is trivial but not mentioned.
  - For γ_r > 1/8, the first statement uses λ ≥ 2γ_r > 1/4 from the proof;
    one sentence would make this explicit.
- **O6 (Lemma 16.6).** This is a form of the extended continuous mapping
  theorem (Billingsley); a reference could be given. Its two-pass status rests
  on the audit's check of the same envelope argument (K.5, Step B). I accept
  that.
- **O7 (Remark 16.16).** Optionally report the full light–light minimum
  1.0033 (R1). That would require copying a script such as
  `code_audit1_v9/k8_light_gaps.py` to `code/`.
- **O8 (Remark 16.16).** "In further tests … no ratio was smaller than
  0.674" is true, but 0.674 is the K.8 value (n = 11, β = 0.97). The
  minimum over the further tests alone is 0.698 (`dg_test2_heavy.txt`), so the
  remark could say which runs the number covers.
- **O9 (introduction, line 587).** "the sum of the pair forces
  $|\Phi_1(u-v)|$ over the pairs of points whose short arc straddles a given
  point" should say "ordered pairs". Otherwise it is off by a factor of 2: the
  definition (16.1) integrates over 𝕋², and §16.1 says "ordered pairs".

## Checks performed

**(a) Proofs.** I read Section 16 (lines 3025–3216) line by line against the
record:

- **Prop 16.2 (K.1, (a)⇔(b)⇔(c)).** Complete and correct. The formula after
  it, for crossing a particle of a discrete configuration, is a consequence and
  is marked †.
- **Remark 16.4 (K.2 and K.3, both single pass).** Marked †.
- **Lemma 16.5 (K.4).** PLG(M) ⇒ (H1) and ν_na ≤ M m_1. Correct.
- **Lemmas 16.6–16.8 (K.5).** Correct, including Helly selection over 𝒯 and
  the passage of PLG to the limit ν = T_#ν⋆.
- **Lemma 16.10 (K.7).**
  - Checked the gap balance (16.9) with τ_γ.
  - Checked the packing comparison, which gives λ ≥ 1/(1+m).
  - The DMP bound min{1/(1+m), λ_*} is correct. Remark 16.11 (λ = 1) is †.
- **Theorem 16.12 (K.8).**
  - (a): |S∩[0,1)| ≥ κμ([0,1))/(4M⋆) checked.
  - (b): M_n = 2 − 2^{−n}, m = 2^{−n}/M_n = 1/K with K = 2^{n+1}−1. Then
    1/(1+m) = K/(K+1) ≥ 3/4, which gives κ′ = min(κ, 3/4). The case n = 1
    holds trivially.
  - The converse remark is †.
- **Lemma 16.14 (K.9, R6 of the blind reconstruction).** Odd multiples carry
  no marker. The even multiples (K.9′) are †.
  - I verified ρ_2(γ) = γΦ_1(γ)/∫_0^{2γ}Φ_1 ≥ ρ_β = (1−β)(1−7^{−β})2^{β−1}
    by the blind's derivation.
  - The ρ_β paragraph is †.
- **Remarks 16.13 (K.6(b)) and 16.15.** Marked † (twice in Remark 16.15).
- **The (LG) statement in §17.1.** Same as (LG_κ) in Theorem 16.12(b): gap
  length ≥ κ(c+c′)/(2M_n) is the same as ratio ≥ κ.

**(b) Markers and claims.**

- The single-pass list in the verdict is K.6(b), K.7 with λ = 1, K.9′ for even
  multiples, K.3 and K.2. All of these are marked †; the paper is, if anything,
  more conservative than the verdict.
- Section 16 has nine † markers:
  - line 3043, the crossing formula after Prop 16.2;
  - line 3058, Remark 16.4 (K.2, K.3);
  - line 3139, Remark 16.11 (K.7 with λ = 1);
  - line 3168, the converse after Theorem 16.12;
  - line 3171, Remark 16.13 (K.6(b));
  - line 3198, the ρ_β paragraph;
  - line 3207, all multiples (K.9′);
  - line 3210, two in Remark 16.15.
- Two-pass results (Prop 16.2, Lemmas 16.5–16.8, 16.10, Theorem 16.12, Lemma
  16.14 for odd multiples) carry no marker.
- Remark 16.16, item (t) and §17.1 are marked [numerical].
- The abstract, §§1.10–1.14, §17 and §17.1 call (NS) under (H1) open, and they
  state Theorem 16.12 as conditional on (LG). The §17 introduction says that
  (LG) "would refute (NS)".
- The one marker issue is R5.

**(c) F1–F7.** Checked against the text of `audit_hostile_K.md`:

- F1: Remark 16.4 has the scope restrictions 0 < r ≤ 1/8 (product bound) and
  |I| ≤ 1/16 (Frostman bound).
- F2: does not apply. The parenthetical it corrects (D(u,v)) is not in the
  paper.
- F3: Remark 16.4 credits the upper bound (a) only with the three bounds that
  follow from it.
- F4: Section 16 never says "the measure of Theorem ND"; it says
  ν = T_#ν⋆ for the limit minimizer T.
- F5: Remark 16.16 says "the atom of weight 1/2, at r_1 = 0".
- F6: Lemma 16.14 is stated for odd multiples W = (2p−1)m, and the extension
  to all multiples is a separate † paragraph.
- F7: [IK] is credited in §1.10 and after Prop 16.2, and [GK] in §1.10 and
  after Lemma 16.10.

**(d) Bibliography.**

- [GK]: PAMS 145 (2017), no. 8, 3501–3511, doi:10.1090/proc/13492. Agrees with
  Crossref, and the arXiv version gives the same title and authors. See R4 for
  the hypotheses.
- [IK]: J. Chem. Phys. 18 (1950), no. 6, 817–829, doi:10.1063/1.1747782.
  Agrees with Crossref.
- Mattila `\cite[Chapters~2 and~8]{Ma}`: Crossref's chapter records
  10.1017/CBO9780511623813.004 and .010 are Chapters 2 and 8. The topics match
  the citing sentence.

**(e) Formalities.**

- The title is unchanged.
- The author line is exactly `Curated by Paata Ivanisvili`, and pdfauthor is
  the same.
- The single acknowledgment sentence is byte-identical to v8.
- All `\href`/`\url` targets are doi.org.
- There are no e-mail addresses and no company or model names.

**(f) Build.** I ran four pdflatex passes in a fresh /tmp directory with
`SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1` at nice 10.

- Every pass exits with 0.
- The final log has 0 errors, 0 warnings, no undefined references and no
  overfull or underfull boxes. The PDF has 104 pages and no `??`.
- The md5 is 1f9dc0bdec5cccb2bca67929e03a1608, identical to the committed
  `main.pdf`.

**(g) Numerics.**

- I reran `code/k8_test.py` for β = 0.9 and n ≤ 9 at nice 10. The output is
  identical to lines n = 2–9 of the stored `code/k8_test_b0.9.txt`. The rerun
  is saved as `code_audit1_v9/k8_test_b0.9_n9_rerun.txt`, md5
  1e86364df84da9ebb9e0f2a6ee036fb1.
- The eight scripts in `code/` are byte-identical to
  `targets/reflectionless-products/code_K/`.
- These numbers in Remark 16.16 agree with the stored `k8_test_b*.txt`:
  - the minima for n = 8–11 and the four values of β;
  - LG-min = all-min in every run;
  - N = 2059 particles per period;
  - the residuals: ≤ 3.5e-10 overall and ≤ 9.6e-12 for n ≥ 3;
  - the PLG constants 2.13/2.37/2.85/2.96;
  - the energies for β = 0.5.
- The exception is "1.008" (R1, R2).
- `k9p_check.txt` agrees with the description in item (t).

## Scratch files (`code_audit1_v9/`)

- `diff_v8_v9.txt`: the v8→v9 diff of `main.tex`.
- `apply_fixes.py`: applies R1–R6 and asserts that each old string is unique.
- `k8_light_gaps.py` and its output `k8_light_gaps.txt`: R1.
- `replay_hostile_K7.py` and its output `replay_hostile_K7.txt`: R3.
- `k8_test_b0.9_n9_rerun.txt`: (g).
- `builddir.txt` and `fixbuilddir.txt`: the /tmp build directories.

## Confirmation of revision 1

Checked: commit 08dabc3f, `main.tex` md5 406947e832a21335098b69f51776fc7e,
`main.pdf` md5 2021ad24032d39e8b0f1e29b491a9ea6, 104 pages.

The diff from 24864869 changes nine lines of `main.tex` (67, 587, 3026, 3136,
3168, 3204, 3214, 3239, 3373), and these changes are exactly the 11
replacements listed in `STATUS.md`. Nothing else changed: the title, the
author line and the acknowledgment are as before. I did not open the other
auditor's report or scratch folder.

### Result: FAIL

There is one remaining fix, given below. Everything else passes.

### (a) My required fixes

- **R1, R2, R4, R6.** Applied verbatim: each new string occurs once in the
  revised `main.tex`, and each old string does not occur.
- **R3.** Applied in equivalent wording ("in none of which, apart from four
  random ones with equal weights, where all ratios equal $1$, …"). This is
  accurate. It agrees with my replay in `replay_hostile_K7.txt`: trials 17,
  29, 37 and 49 have all weights equal and all ratios 1 ± 1e-15.
- **R5, part correctly applied.** The new wording also names the ‡ step in
  the proof of Lemma `potential`, and that is right.
  - Section 16 uses this step: the proof of Lemma 16.7 says "Since
    $(u,v)\mapsto\cV(u-v)$ is continuous on $\TT^2$ (Lemma
    potential)".
  - That continuity needs the periodicity of 𝒱, which is the ‡ step.
  - My statement in the original report that this step is not used was wrong.
- **R5, part not applied.** The new wording drops my qualifier "in the parts
  that we use", and that qualifier was what covered Theorem IP*.
  - Theorem IP* is in Section 16's list of results it uses.
  - Its second sentence, the consequence in R^d (line 510), and the last
    sentence of its proof (line 2603) are marked ‡.
  - Section 16 uses only the first sentence of IP*, through the proofs of
    Lemma `nomerge` and Theorem ND, so nothing mathematical is affected.
  - But the claim "none of these carries a marker, except one step in each of
    the proofs of Lemmas potential and periodiccrit" is now false.
- **Marker inventory.** I mapped all 17 `\newinpaper` and all `\onepass` and
  `\numerical` markers to their environments with
  `code_audit1_v9/marker_envs.py`. Within the listed results there are exactly
  three markers: the step in the proof of Lemma `potential`, the step in the
  proof of Lemma `periodiccrit`, and the R^d consequence of Theorem IP*.

**Remaining required fix (start of Section 16).** The old string occurs
exactly once in the `main.tex` of 08dabc3f.

old:
```
none of these carries a marker, except one step in each of the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit}, marked \newinpaper.
```
new:
```
none of these carries a marker, except one step in each of the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit}, marked \newinpaper, and the consequence of Theorem~\ref{thm:IPs} in $\R^d$, also marked \newinpaper, which we do not use.
```

I applied this with `code_audit1_v9/apply_fix_rev1.py` and built the result
with four passes in a fresh /tmp directory and the same SOURCE_DATE_EPOCH
setting:

- every pass exits with 0;
- 0 warnings, no overfull or underfull boxes, no undefined references;
- 104 pages and no `??`;
- the fixed `main.tex` has md5 84100eee83684182fbef21f37f0381db.

### (b) The other changes

None of them introduces an error or an overclaim.

- **Lemma 16.14, the case γ_r > 1/8.** Correct. The inequality
  λ = γ_r/(pm) ≥ 2γ_r > 1/4 holds because pm = μ_r ≤ 1/2, and it is stated
  in the proof of the second statement.
- **§1.10, "and add up to $1$ per period".** Correct; it matches the
  normalization of Lemma 16.10.
- **"would follow from" (abstract), "would refute" (after Theorem 16.12),
  "would give a counterexample" (§17).** Each states one direction only, the
  grammar is correct, and none overclaims.

### (c) Build

I ran four pdflatex passes on the committed `main.tex` in a fresh /tmp
directory with `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`:

- every pass exits with 0;
- 0 errors, 0 warnings, 0 undefined references, no overfull or underfull boxes;
- 104 pages and no `??`;
- Author in the PDF metadata is "Curated by Paata Ivanisvili";
- the md5 is 2021ad24032d39e8b0f1e29b491a9ea6, identical to the committed
  `main.pdf`.

New scratch files in `code_audit1_v9/`:

- `rev1_diff.py`: extracts the changed segments between two commits.
- `marker_envs.py`: maps each marker to its enclosing environment.
- `apply_fix_rev1.py`: applies the remaining fix and asserts that the old
  string is unique.

## Confirmation of revision 2

Checked: commit 77c6798a, `main.tex` md5 14af7aba30ed65835be1b215b6092b0b,
`main.pdf` md5 a9ae7f5b94144cefa2c37400e93284ae, 104 pages.

The diff from 08dabc3f changes exactly two lines of `main.tex` (613 and 3026),
extracted with `code_audit1_v9/rev1_diff.py`. I did not open the other
auditor's report.

### Result: PASS

- **Change 1 (start of Section 16).** My remaining fix is applied verbatim:
  the new string occurs once and the old string does not occur. The marker
  sentence now names all three markers in the results that Section 16 lists
  (Lemma `potential`, Lemma `periodiccrit`, and the R^d consequence of
  Theorem IP*), and it says correctly that the last one is not used.
- **Change 2 (§1.12, line 613).** Correct, and it does not overclaim.
  - The new sentence states the implication in one direction, says that
    (LG) is not proved, and cites Theorem 16.12.
  - "The first example after Theorem ND" refers to the reference measure that
    is Lebesgue measure plus atoms of weight 2^{-j} at the rationals. This is
    the ν⋆ of Theorem 16.12(b), and the same referent as in the earlier
    wording.
  - Theorem 16.12(b) gives (H1) under (LG) for the measure of the limit
    minimizer. Lemma `unique` (†) shows that every minimizer gives a
    translate of it, and (H1) is invariant under translation, so the
    sentence is exact.
  - It agrees with the abstract, the introduction of Section 16 and §17.
- **Build.** I ran four pdflatex passes on the committed `main.tex` in a fresh
  /tmp directory with `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`:
  - every pass exits with 0;
  - 0 errors, 0 warnings, 0 undefined references, no overfull or underfull
    boxes;
  - 104 pages and no `??`;
  - Author in the PDF metadata is "Curated by Paata Ivanisvili";
  - the md5 is a9ae7f5b94144cefa2c37400e93284ae, identical to the committed
    `main.pdf`.
