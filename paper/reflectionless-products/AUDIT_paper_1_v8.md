# Paper audit 1, version 8 — N060

Paper: *Reflectionless measures for Riesz transforms of codimension smaller than one: product measures and concentric spheres*
(`paper/reflectionless-products/`). Paper auditor 1 for version 8, 2026-12-11.

## 1. Header

### Audited files (commit 1ab47ed2 = HEAD)

| File | md5 | Note |
|---|---|---|
| `main.tex` | `c2aa5bf7b15e9ca65f338ca1a5cf8ab4` | 3283 lines |
| `main.pdf` | `29727609c0fdf8047ec036c6fef87afa` | 96 pages, 1,169,360 bytes |
| `STATUS.md` | `c2ce59b29e78617932086e85d0a1c9dd` | top section "Version 8" |
| `code/` (item (s)) | 23 new files, md5s listed in §5.5 | all equal to the STATUS table |

### Compared with

- Version 7 (FINAL): commit 386705d0, `main.tex` md5 `dba85253df4256a2d16c12f68c498253`. I read
  `git diff 386705d0 1ab47ed2 -- paper/reflectionless-products/main.tex` (254 insertions, 16 deletions) passage by passage, using
  offsets and searches because of its size. All changed passages named in the brief were read in full in the final text.
- Tenth-pass records in `targets/reflectionless-products/`:
  - `constructor_J.md` (`b1d23aa0799102b6bb94d8327c591ea1`);
  - `audit_hostile_J.md` (`1e41393fd6fff713b16b6b2192ac694d`);
  - `blind_statements_J.md` (`c80bf84470c4d703e0ae51e0424a726a`);
  - `blind_reconstruction_J.md` (`91fcfd3b95397113421fbafb6721e59f`);
  - `AUDIT.md` (`05b77873a0866aeaaadfba50c3bb75c8`), section "Coordinator's verdict, tenth pass".
- `targets/ROLES.md` (`75d172d33b685f923181b853a76e43d5`).

### Process

- I did not open `AUDIT_paper_2_v8.md`, nor the other auditor's folder.
- No git write command was run.
- This report is the only file written in the repository. Builds and reruns were done in `/tmp/audit1_v8_*`, so no script was
  needed in `code_audit1_v8/`, and that folder was not created.

## 2. Verdict

**Verdict: PASS WITH FIXES**

**The mathematics is correct.**
- §1.10 and Section 15 are correct as stated, without (H1), and every cited result is used within its exact hypotheses.
- The (H1) claim of Theorem PS is exactly the last statement of Proposition FE.
- The markers (unmarked, †, ‡, [numerical]) are placed correctly, and nothing in the mathematics overclaims.

**The other checks pass.**
- The four new bibliography entries are correct in every field, including [SS, Proposition 4.3].
- The formalities are met, and the clean rebuild is byte-identical to `main.pdf` (96 pages).
- Every quoted number matches the stored outputs.

**Five text-level fixes are required.** None affects a theorem.
- R1–R3: three inaccuracies in the account of the tenth pass in §1.13.
- R4: a v7 sentence after Lemma 14.26 that now contradicts the restated (NS).
- R5: one description of stored outputs in item (s).

All five replacements were applied together to a scratch copy and built with four passes, with a clean result (§5.4).

## 3. Required fixes (exact replacements in `main.tex`)

Each old string occurs exactly once in `main.tex` (checked).

**R1 — line 622 (§1.13, version-8 paragraph): the blind's packet.**

- Old: `the audit record up to the seventh pass and the description of its role`
- New: `the audit record up to the ninth pass, with the summaries of the unaudited eighth and ninth passes but none of their write-ups, and the description of its role`

Reason:
- `blind_statements_J.md` (line 3) gives the packet as "`AUDIT_upto_pass9.md` (the audit record through the ninth pass)".
- `blind_reconstruction_J.md` (line 7) lists `AUDIT_upto_pass9.md` among the files read.
- `AUDIT.md` (line 344) says the same.
- Remark 8(f) of the blind reconstruction refers to the ninth-pass route that it saw recorded, and says it consulted no write-up.

The text says "up to the seventh pass", which overstates the isolation of the blind. The claim "nothing from them is used in this
paper" (line 610) is unaffected.

**R2 — line 622 (§1.13): the black boxes of the blind.**

- Old: `Theorems~\ref{thm:IPs} and~\ref{thm:Ts}(iii) and Corollary~\ref{cor:ACs}, none of which assumes \eqref{eq:H1} or carries a marker.`
- New: `Theorems~\ref{thm:IPs} and~\ref{thm:Ts}(iii), Corollary~\ref{cor:ACs} and, for the statement in $\R^d$, Theorem~\ref{thm:A}, none of which assumes \eqref{eq:H1} or carries a marker.`

Reason:
- `blind_reconstruction_J.md` (lines 32–33) lists among its black boxes "Theorem A (reduction) for the statement in ℝ^d".
- Its Remark 8(a) (line 336) uses Theorem A.
- §1.13 says "From the paper it used only …" and then omits Theorem A.
- Theorem A is a two-pass result and has no marker, so the rest of the sentence stays true.

**R3 — line 622 (§1.13): the description of fix F4.**

- Old: `the finite levels in Remark~\ref{rem:finitelevels} have finitely many slabs per period;`
- New: `the uniqueness statement of the write-up for finite sets $C$ holds when $C$ has finitely many points per period, where it is Theorem~\ref{thm:discreteunique}, and is not claimed for the finite levels of Remark~\ref{rem:finitelevels}, which have finitely many slabs per period;`

Reason:
- F4 (`audit_hostile_J.md`, lines 60–64) concerns the write-up's O3 sentence "For finite C (and Q ∈ 𝒦_C^♭) the answer is yes":
  - it is correct when C ∩ [0,1) is finite;
  - for C a finite union of intervals per period, uniqueness among the k-reflectionless competitors is **not** proved.
- The paper is consistent with F4:
  - it asserts such uniqueness only for purely atomic configurations (Theorem 15.12; Lemma 15.10 is uniqueness of the
    minimizer);
  - Remark 15.13 makes no uniqueness claim for the finite levels.
- The old wording misstates what F4 asked for and how it was applied.
- The same misdescription is in `STATUS.md`, discrepancy item 8 (see O8).

**R4 — line 2824 (after Lemma 14.26): stale sentence on (NS).**

- Old: `So, by Corollary~\ref{cor:structureH1free}, the statement (NS) of \S\ref{subsec:problems} is equivalent to $\nu(A'')=0$, with or without \eqref{eq:H1}.`
- New: `So, with or without \eqref{eq:H1}, $\nu(A'')=0$ holds if and only if $\nu|_{A'}=0$, that is, by Corollary~\ref{cor:structureH1free}, if and only if $\nu=\sum_{a\in A}\nu(\{a\})\delta_a+\rho\one_{\operatorname{int}S}\dd t$; the statement (NS) of \S\ref{subsec:problems} asserts this under \eqref{eq:H1}.`

Reason:
- This sentence is unchanged from v7. In v8, (NS) (line 3037) assumes (H1).
- Read literally, "(NS) is equivalent to ν(A'')=0, with or without (H1)" makes the open statement (NS) equivalent to a statement
  that Theorem ND refutes. That contradicts §1.10 and §16.1 ("under (H1) it remains open").
- The new sentence states what is proved:
  - Lemma 14.26 gives ν(A')=ν(A'');
  - Corollary 14.13 gives ν = Σ_a ν({a})δ_a + ρ1_{int S}dt + ν|_{A'};
  - A' misses A and int S.

**R5 — line 3168 (item (s)): what `finite_levels_*.txt` reproduce.**

- Old: `which reproduce the lengths and densities above`
- New: `which reproduce the lengths and maximal densities of the write-up for $L\le5$ ($\beta=0.5$) and $L\le4$ ($\beta=0.3,0.8$)`

Reason:
- `finite_levels_b05.txt` stops at L=5, and `finite_levels_b03_b08.txt` stops at L=4.
- The values quoted "above" are at L=6 or L=7: 0.5436, 0.5702, 0.6115 and 0.932. They do not occur in these files.
- At the common levels, every length and maximal density agrees with `run2_*`/`run3_*` to the digits shown, for example:
  - β=0.5: 0.6952/0.6257/0.5927/0.5778/0.5719 and 0.981/0.966/0.964/0.964/0.964;
  - β=0.8, L=4: 0.6128 and 0.934.

## 4. Optional suggestions

**O1 — line 2879 (‡ Step 2 of Lemma 15.4): state Λ_m exactly.**

- Old: `the admissible $j$ form an integer interval $\Lambda_m$ that contains $[-N+|m|,N-1-|m|]$`
- New: `the admissible $j$ form the integer interval $\Lambda_m=[-N+\max(0,-m),\,N-1-\max(0,m)]$`

The argument is correct for the exact Λ_m. With M_N = N−R_1−1, the next two inferences use the exact form, not the stated
containment:
- the full sum for |m| ≤ M_N needs [−R_1,R_1−1] ∪ ([−R_1,R_1−1]−m) ⊂ Λ_m, and the containment gives this only for
  |m| ≤ (N−R_1)/2;
- the vanishing for |m| ≥ N+R_1 needs an upper bound on Λ_m.

This step was checked by no pass (‡), so it should be self-contained. I recounted it: there are 4R_1 < 4R_1+2 remaining values,
and the bounds 4R_1‖g‖_∞ and (M_N−1)^{−β} hold.

**O2 — line 571: periodic atom positions.**

- Old: `plus one atom in each component of $\R\setminus C$, with weights that are $1$-periodic and summable over a period`
- New: `plus one atom in each component of $\R\setminus C$, at points and with weights that are $1$-periodic, the weights summable over a period`

This is needed for ν⋆ to be 1-periodic. Remark 15.9 has x_{I+1}=x_I+1.

**O3 — line 2969 (Remark 15.9).** The remark assumes |C∩[0,1)|>0 at its start, so the last sentence leaves that standing
hypothesis.

- Old: `For Lebesgue-null uncountable $C$, the minimizer is purely atomic`
- New: `If instead $C$ is uncountable and Lebesgue-null, so that $\nu_\star=\sum_I|I|\,\delta_{x_I}$, the minimizer is purely atomic`

**O4 — line 604 (§1.11, the [SY] description).** Sodin–Yuditskii treat general homogeneous spectra, and Cantor sets of positive
length are one case.

- Old: `whose spectrum is a homogeneous Cantor set of positive length`
- New: `with homogeneous spectrum, for instance a Cantor set of positive length`

**O5 — lines 3047 and 3078: the breadth of the "remaining question".** Line 3047 says that a singular non-atomic part of the
measures of Theorem ND "would answer the remaining question after Problem mixed". This is right only if "examples" at line 3078
means k-reflectionless measures in general, not mixed ones: a singular non-atomic part has no absolutely continuous component. To
make this explicit:

- line 3078, old `We do not know whether there are examples whose singular part is not purely atomic;`
  → new `We do not know whether there are $k$-reflectionless measures, mixed or not, whose singular part is not purely atomic;`
- optionally, line 3047, old `or can be singular,` → new `or can have a nonzero singular continuous part,`

**O6 — lines 622 and 3014 versus line 3168: one value for the check_JB_JD agreement.** §1.13 and Remark 15.15 say 4·10^{-12},
and item (s) says 3.5·10^{-12}. The output has max |B−C| = 3.5e−12 and max |A−B| = 1.7e−13, so both statements are true, but one
value would be cleaner.

**O7 — line 610.** "checked in passes, each consisting of an adversarial audit … and an independent blind reconstruction" sits next
to "The eighth and ninth passes were not audited". A possible rewording: "… in passes; each audited pass consisted of …".

**O8 — `STATUS.md`, Discrepancies, item 8** (not part of the paper). It describes F4 as "'finite C' … means finitely many
intervals per period". F4 says the opposite: the claim is correct for finitely many **points** per period, and it is open for
finitely many intervals. Correct this alongside R3.

## 5. Checks performed

### 5.1 Mathematics

All steps were checked, together with the hypotheses of every cited result and every limit interchange, without (H1).

**§1.10, Theorem ND (i)–(v) and condition (1.7).**
- Existence of a minimizer T ∈ 𝒯 follows from Helly's selection theorem, with lower semicontinuity of ℐ by the boundedness and
  continuity properties of 𝒱 from Lemma 15.1. Lemma periodic (i)–(v) is used within its hypotheses.
- Proposition 15.6 (minimizers are reflectionless):
  - the first variation is taken along (id+εG)∘T for both signs of ε, with G periodic and Lipschitz;
  - differentiation under the integral is justified by dominated convergence, using 𝒱′ = −Φ₁ and the bound (15.2);
  - the vanishing derivative is identified with the pairing through the periodic criterion, Lemma 15.4. That lemma is derived from
    Lemma local(b), which needs no (H1), and its Step 2 was recounted (O1).
- Lemma 15.7 (no merging) shows that a minimizer merges no mass at a point: splitting gains an energy of order δ^{1−β} at a cost
  O(δ). Theorem IP* is applied to the already reflectionless minimizer, which is within its hypotheses. Hence (ii) holds:
  injectivity on the atoms, with the weights kept.
- (iii) follows from Lemma 15.7 and Lemma 15.5(a).
- Lemma 15.8 (countability of A'∖A'') holds.
- Condition (★) is used only in (iv)–(v):
  - (iv): IP* makes every atom isolated, (★) gives S = Ā, and so int S = ∅;
  - (v): ν_na is carried by A' and hence, by Lemma 15.8, by A''. The set A'' is Borel and misses A by IP*.
- Theorem PS uses only (i)–(iii), together with T*(iii) and AC*. The set K = S∩(p,p+1) is compact, and the case analysis gives one
  atom and one slab per period for every b > 0.
- The (H1) claim of PS is the last statement of Proposition FE (locally finitely many atoms), whose hypotheses hold.
- Both reference measures in line 571 satisfy (1.7); for the second, see O2.
- The ℝ^d consequence follows by Theorem A, used within its hypotheses. The hyperplanes over A'' carry m_{d−1}⊗ν_na, of infinite
  mass.

**Section 15.**
- Lemma 15.1 (‡ periodicity of 𝒱), (15.2), (15.3), Lemma 15.4 (‡ Step 2), Lemma 15.5, Proposition 15.6, Lemmas 15.7–15.8 and
  §15.3 are correct.
- † items:
  - Remark 15.9 (see O3);
  - Lemma 15.10 (strict convexity, hence uniqueness up to translation; ‡ transcription to rearrangements);
  - Theorem 15.11, with n slabs and atoms in alternating order and the even case for n=1 via Lemma 15.10 (‡ transcription);
  - Theorem 15.12, where the Hessian is a weighted Laplacian with 𝒱″ = −Φ₁′ > 0, so it is nondegenerate on {q₀=0}, and the
    real-analytic implicit function theorem applies; the paragraph on Theorem D holds over U;
  - Remark 15.13 (finite levels; Fatou and lower semicontinuity; FE for (H1));
  - Remark 15.14 (‡ the map is not a minimizer).
- All are correct as stated, with no overclaim.
- The ‡ markers are at Lemma 15.1 (periodicity), Lemma 15.4 Step 2, the proofs of Lemma 15.10 and Theorem 15.11, and Remark 15.14.
  This matches the list at the end of §1.13.

**Changed v7 passages.**
- Abstract, §1.1, §1.8, §§1.11–1.14 and Remark 4.4(b) are accurate, apart from R1–R3 in §1.13.
- §16.1:
  - (NS) is stated under (H1) (line 3037), and its v7 form is said to be false only without (H1);
  - Corollary 14.13 is nowhere called false (grep for "false", "refute"); line 3039 says it is consistent with the measures of
    Theorem ND (F5 applied);
  - the (H1-loc) logic (line 3043ff.) and the two new open questions (line 3047) are correct, with O5 as wording.
- §16.2: Problem mixed is answered by Theorems J, Z, IA and PS, and the periodic sub-question is answered by PS and Theorem 15.11.
- The one leftover inconsistency is R4 (line 2824).

### 5.2 Markers and the record

- Theorem ND, Theorem PS (one atom and one slab, every b>0) and the ℝ^d consequence are unmarked. They were confirmed by both checks:
  - the blind's Theorem 6 is general under (★), and its Remark 8(a)–(b) gives the ℝ^d statement and PS;
  - the hostile audit's verdict table marks them VALID.
- † is on Theorems 15.11 and 15.12, Remarks 15.9, 15.13 and 15.14, and Lemma 15.10, as required.
- The hostile audit found "No fatal, serious or moderate error", as §1.13 says.
- Fixes F1, F2, F3 and F5, and cosmetic remarks C1 and C2, are applied as described. The description of F4 is R3.
- The ten passes are described correctly: the eighth and ninth were unaudited and are unused (line 610).
- The blind had clean access and used its own construction (rearrangements of a reference measure with dense atoms), apart from R1
  and R2.

### 5.3 Bibliography

All fields were checked against the publications.
- [Ve]: Crossref, DOI 10.1016/0378-4371(78)90136-X. Author W. J. Ventevogel, the exact title, Physica A **92** (1978), no. 3–4,
  343–361. All correct. The abstract could not be retrieved, since the publisher blocked access, so the content summary on
  line 3003 is unverified by me.
- [SS]: Crossref and the publisher page. E. Sandier, S. Serfaty, the exact title, Probab. Theory Related Fields **162** (2015),
  no. 3–4, 795–846, DOI 10.1007/s00440-014-0585-5. The **Proposition 4.3** cited is "(Minimization in the periodic case) … W(E_{a_i})
  ≥ W(E_ℤ) = −π log 2π", proved by a convexity argument, which is exactly what is cited. The hostile audit's "Prop. 2.3" is not the
  published numbering, and the paper rightly uses 4.3.
- [SY]: Crossref. M. Sodin, P. Yuditskii, the exact title, J. Geom. Anal. **7** (1997), no. 3, 387–435, DOI 10.1007/BF02921627.
  All correct.
- [NVY]: arXiv listing for 0711.0948. The title "Reflectionless measures with a point mass and singular continuous component",
  authors F. Nazarov, A. Volberg, P. Yuditskii, submitted 2007-11-06, no journal reference. Correct. The PDF header reads
  "Reflectionless measures with singular components", but the listing title cited is the standard one. Its definition of "weakly
  reflectionless" (C_ν(x+i0) purely imaginary for dx-a.e. x ∈ E) matches the description in §1.11.
- [Mc] and [CCH] are unchanged from v7. Nothing in the bibliography is invented, and nothing correct was removed.

### 5.4 Formalities and build

- The author line is exactly `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, with `pdfauthor={Curated by Paata Ivanisvili}`;
  pdfinfo shows the Author field as "Curated by Paata Ivanisvili".
- The acknowledgment sentence occurs exactly once (line 3172).
- No other company, AI or product names appear (grep), and there are no e-mail addresses or affiliations ("University" occurs only
  in "Cambridge University Press").
- All 26 URLs are `https://doi.org/…`.
- Clean rebuild in a fresh `/tmp/audit1_v8_build`, four passes of `pdflatex -interaction=nonstopmode -halt-on-error` with
  `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`:
  - all exit codes were 0, with 0 errors and 0 warnings (the only match is the `infwarerr` package banner);
  - there were no undefined references or citations, and no overfull or underfull boxes;
  - `rerunfilecheck` reports `main.out` unchanged, `pdftotext` finds no "??", and the PDF has 96 pages;
  - the PDF md5 is `29727609c0fdf8047ec036c6fef87afa`, byte-identical to the repository's `main.pdf`.
- R1–R5 applied together to a scratch copy (`/tmp/audit1_v8_fixtest`) also build cleanly in four passes: 0 errors, no undefined
  references, no over- or underfull boxes, 96 pages, no "??".

### 5.5 Numerics (item (s))

All 23 files exist in `code/`, and their md5s equal the STATUS table:
- qmin.py 343c719f…, pot.py a323d6d3…;
- run2_b05_t05_K10.txt 494bf991…, run3_b03 cd982918…, run3_b08 b1740dbc…, run3_b05_L7 35cf400f…, run_b05_t05 0a4e64b6…;
- pot_b05 71e7a715…, pot_b08 751dafbc…;
- check_JB_JD.py 21c5b93c…, .txt 336b1c79…;
- finite_levels.py dda31778…, _b05 183af349…, _b03_b08 dfce6317…;
- check_JE.py c0581c9f…, _b05 7c2d4d25…, _b08 f92f5786…;
- check_field_energy.py 849902ff…, _b05 9676e5c3…;
- rearr_min.py aace1d43…, run0 f2c103f9…, run_a 06ffd6e6…, run_b d495571a….

Quoted numbers against the outputs:
- Lengths 0.5436, 0.5702 and 0.6115, and maximal densities 0.981, 0.964 and 0.932: match.
- Residuals: at most 4.3e−10 except L=5,6 at β=0.5 (1.4e−7, 5.0e−7) and some K=6,12 runs (≤ 7.7e−8), so "of order 10^{-10},
  at most 5·10^{-7}" is right.
- Punctured energies 2.0786 and 4.1290 at L=6, with increments 0.132, 0.084, 0.054, 0.035, 0.024 and 0.389, 0.307, 0.243, 0.198,
  0.165 (decreasing): match. The RuntimeWarning lines are present in both pot files.
- K=20 versus K=10: changes of 0.141 (L=1) to 0.023 (L=5), matching "0.14 to 0.02".
- check_JB_JD: closed form against series, periodicity, evenness, and three seeds for β ∈ {0.3, 0.5, 0.8}; max |B−C| = 3.5e−12 (see
  O6).
- check_JE: K up to 80, and the split of a forced atom: match.
- check_field_energy: K up to 160 and K=10,20: match.
- rearr_min:
  - n ∈ {200, 400, 800};
  - weights 0.4·2^{−l}, and 207 = 200+1+2+4 atoms for L=3;
  - max residual 1.59e−8 ≤ 1.6e−8;
  - mean gaps 0.00712 to 0.0711, decreasing with the weight.
- "Seven scripts": correct.
- finite_levels: see R5.

Short reruns, each in `/tmp/audit1_v8_rerun`:
- `check_JB_JD.py` (4 s): every numerical line is identical to `check_JB_JD.txt`, apart from the RuntimeWarning echo line.
- `finite_levels.py 0.5 0.5 5 10` (0.5 s): identical to `finite_levels_b05.txt`, apart from the timing.
- `check_field_energy.py 0.5` (1.3 s): identical to `check_field_energy_b05.txt`, apart from the timing.

Per the owner directive, constants were not pursued.

## Confirmation of revision 1

**PASS.**

Checked:
- Commit 70931b24.
- `main.tex` md5 `120da43e1c13a64baec3fbc57989d51e`, equal to `git show 70931b24:…`.
- `main.pdf` md5 `8432fafd3b58da2edcd70af9f147d24b`.
- `git diff 1ab47ed2 70931b24 -- paper/reflectionless-products/main.tex`: 7 lines changed (65, 622, 2824, 2879, 3014, 3047, 3168),
  which carry exactly the 10 replacements listed in the STATUS section "Version 8, revision 1".
- I did not open the other auditor's report. No git write command was run.

### (a) My required fixes

All are applied. No old string remains (each one checked by search).
- **R1, R2, R3** (line 622) are present verbatim, each exactly once.
- **R4** (line 2824) uses the other auditor's wording, which is equivalent and correct:
  - Corollary 14.13 gives ν = Σ_a ν({a})δ_a + ρ1_{int S}dt + ν|_{A'};
  - ν|_{A'} = 0 if and only if ν(A') = 0, and Lemma 14.26 gives ν(A') = ν(A'');
  - A' misses A and int S, so the decomposition with ρ as in Corollary 14.13 holds exactly when ν(A'') = 0, with or without (H1);
  - "(NS) … asserts this for every ν that satisfies (H1)" matches (NS) at line 3037.
- **R5** (line 3168) uses the other auditor's wording, which is accurate. The `qmin.py` outputs are `run2_*`/`run3_*`, and the
  finite-level runs compute L ≤ 5 (β=0.5) and L ≤ 4 (β=0.3, 0.8). At those levels the slab lengths (`len(S_L)`) and maximal densities
  (`rho_max`) agree with those outputs to the digits shown.
- **O1** (line 2879) is present verbatim. Step 2 sums over −N ≤ i, j ≤ N−1 with i = j+m (lines 2875–2877), so the admissible j are
  exactly [−N+max(0,−m), N−1−max(0,m)]. The "Hence" for |m| ≤ M_N and the vanishing for |m| ≥ N+R_1 follow from this.

### (b) The other changes

None of the 10 changes introduces an error or an overclaim.
- **Abstract** (line 65): "can fail near the hyperplanes at which weighted hyperplanes accumulate" restores the v7 wording (386705d0,
  line 61).
  - It has the scope of (H1-loc), which is stated for x ∈ A' (line 3043).
  - Line 3041 says "(H1) can fail only near points of A'".
  - The question is open (line 3045: "We know no argument and no counterexample in general").
- **§16.1** (line 3047): a measure of Theorem ND whose non-atomic part has nonzero absolutely continuous and singular continuous parts
  would be a mixed example whose singular part is not purely atomic. That answers the question at line 3078 under either reading of
  "examples". The sentence states a sufficient condition only, so it does not overclaim.
- **Lines 3014 and 3168**, "increase(ing) with the weight": correct.
  - The mean gaps next to the heavy atoms are 0.0482, 0.0248, 0.0131 and 0.00712 for weights 0.2, 0.1, 0.05 and 0.025
    (`rearr_min_run_b.log`, L=4, n=400), and 0.0711 for weight 0.2 at L=1. The L=3 runs show the same order, for example 0.0557,
    0.0292 and 0.0158 at n=200.
  - The heavier the atom, the larger the gap, so v8's "decrease(ing) with the weight" was wrong. §5.5 of this report wrongly
    accepted that direction; the revision corrects it.

### (c) Clean build

Fresh `/tmp/audit1_v8r1_build`, four passes of `pdflatex -interaction=nonstopmode -halt-on-error` with
`SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`:
- all exit codes were 0, with 0 errors and 0 warnings (the only match is the `infwarerr` package banner);
- there were no undefined references or citations, and no overfull or underfull boxes;
- `rerunfilecheck` reports `main.out` unchanged, and `pdftotext` finds no "??";
- the PDF has 96 pages, and its Author field is "Curated by Paata Ivanisvili";
- the PDF md5 is `8432fafd3b58da2edcd70af9f147d24b`, byte-identical to the repository's `main.pdf`.

The formalities are unchanged: the acknowledgment sentence occurs once, `\author` and `pdfauthor` are exact, and all URLs are
doi.org links.
