# Paper audit 2, version 9 (N060, `paper/reflectionless-products/`)

* **Version audited.** Commit `24864869`.
  * `main.tex`: md5 `96d2667b5eac08bb5d11b8e1480d7d2e`.
  * `main.pdf`: md5 `1f9dc0bdec5cccb2bca67929e03a1608`, 104 pages.
  * HEAD has since moved to `458a9f65`, a checkpoint that changes `STATE.md` only. `git diff 24864869 HEAD` is empty for `main.tex` and `main.pdf`, and both md5s were re-confirmed at the end of the audit.
* **Record files used, with md5:**

  | File | md5 |
  |---|---|
  | `targets/reflectionless-products/AUDIT.md` | `6cc370961d2ee32f79c39f6c69ef33f6` |
  | `blind_statements_K.md` | `03895627b11309cecee83d58cb6b94f1` |
  | `blind_reconstruction_K.md` | `08f8c11dae8a142f9ce7c098d69dd541` |
  | `audit_hostile_K.md` | `509a0dd91708703ca29f04d3f5839644` |

  I also used `code/` and `code_hostile_K/`, and read `targets/ROLES.md` and the "Version 9 (draft…)" section of `STATUS.md`.
* **Independence.**
  * I read Section 16 first, as a referee, without the record, and only then compared it with the record.
  * I did not open `AUDIT_paper_1_v9.md` or `code_audit1_v9/`.
  * I ran no git write command.
  * All computations ran at nice 10 with at most 2 threads.

## Verdict: **PASS WITH FIXES**

Every proof in Section 16 is complete and correct except one missing case in the proof of Lemma 16.14 (fix R1, a one-clause fix). Three factual statements are inaccurate (fixes R2–R4):

* R2: the summary of Lemma 16.10 in §1.10;
* R3: the account of the audit's random tests in Remark 16.16;
* R4: the "no marker" claim at the start of Section 16.

None of the four affects the statement of a theorem, the conditional status of Theorem 16.12, or the status of (NS), which stays OPEN under (H1).

Checks on the fixes:

* Each old string below occurs **exactly once** in `main.tex`, checked by `code_audit2_v9/apply_fixes_check.py`, which counts occurrences rather than lines.
* A copy patched with all four fixes was built in `/tmp/audit2v9_fix.zT55` (four passes, exit code 0). It has 0 warnings, 0 undefined references, 0 overfull or underfull boxes, no `??`, and 104 pages. `main.tex` itself was not modified.

## Required fixes (old → new in `main.tex`)

**R1 (line 3204; proof of Lemma 16.14, first statement): a missing case.**

* The first statement is derived from the second through the displayed bound. That needs \(\rho_2(\gamma_r)\ge\rho_\beta\), which the lemma proves only for \(\gamma_r\le\frac18\).
* As \(\gamma_r\to\frac12\), \(\rho_2(\gamma_r)\to0\), so for \(\gamma_r>\frac18\) the second statement alone gives nothing.
* That case is covered by the first case of the proof of the second statement: \(\lambda=\gamma/(pm)\ge2\gamma>\frac14\).
* The fix is to cite that case.

old:
```tex
since $2-\frac1p\ge1$, it gives $\lambda\ge\min\{\frac14,\rho_\beta\min(1,\lambda')\}$.
```
new:
```tex
since $2-\frac1p\ge1$, it gives $\lambda\ge\min\{\frac14,\rho_\beta\min(1,\lambda')\}$ if $\gamma_r\le\frac18$, as then $\rho_2(\gamma_r)\ge\rho_\beta$, while its proof gives $\lambda>\frac14$ if $\gamma_r>\frac18$.
```

**R2 (line 587; §1.10): the normalization is missing.**

* The ratios are scale-invariant (§16.3), but the bound \(1/(1+m)\) is not.
* Lemma 16.10 assumes \(\sum_rc_r=1\), with \(K=1/m\in\mathbb Z\).
* As written, with \(m\) the smallest raw weight, the sentence claims more than Lemma 16.10 proves when the weights add up to less than 1. Only the †-marked Remark 16.11 would cover that case.

old:
```tex
whose weights are multiples of the smallest one, $m$, the smallest ratio
```
new:
```tex
whose weights are multiples of the smallest one, $m$, and add up to $1$ per period, the smallest ratio
```

**R3 (line 3214; Remark 16.16): a numerical claim that is false as worded.**

* The paper says that in the audit's "60 random and 96 adversarial configurations … in none of which the smallest ratio was at a gap between two particles of the smallest weight".
* The audit's own output says otherwise. `code_hostile_K/test1_K7_K9p_K8.txt`, line 42, reads: `[K.7] 60 trials: min over trials of (min ratio - bound) = 0.000e+00; global min at an m-m gap in 4 trials`.
* My rerun, `code_audit2_v9/k7_mm_rerun.py`, uses the same seed and draws and reproduces the count 4. Its output is in `k7_mm_rerun.txt`.
* The four trials are t = 17, 29, 37 and 49, all with equal weights (n = 7, 3, 6, 12) and every ratio equal to 1.000000000000. They are trivial and agree with Remark 16.11.
* The 96 adversarial configurations, and the 56 random ones that have a heavier particle, never had the minimum at an m–m gap. That is consistent with `audit_hostile_K.md`.

old:
```tex
in none of which the smallest ratio was at a gap between two particles of the smallest weight;
```
new:
```tex
in none of which, apart from four random ones with equal weights, where all ratios equal $1$, the smallest ratio was at a gap between two particles of the smallest weight;
```

**R4 (line 3026; start of Section 16): a false provenance claim.**

* The paper lists the earlier results used, "and the proofs of Lemma 15.4 and Theorem ND, none of which carries a marker".
* The proof of Lemma 15.4 (`lem:periodiccrit`) contains a step marked ‡ at line 2887, the case \(|m|\ge N+R_1\) in Step 2.
* Proposition 16.2 uses Steps 1–3 of that proof.
* The proof of Lemma 15.1 (`lem:potential`), which is used, also contains a ‡ step, at line 2857 (periodicity of \(\mathcal V\)). Both lines are inside the proofs, which begin at lines 2874 and 2856.
* The proof of Theorem ND has no marker, so that part of the claim is true.

old:
```tex
and the proofs of Lemma~\ref{lem:periodiccrit} and Theorem~\ref{thm:ND}, none of which carries a marker.
```
new:
```tex
and the proofs of Lemma~\ref{lem:periodiccrit} and Theorem~\ref{thm:ND}; none of these carries a marker, except one step in each of the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit}, marked \newinpaper.
```

## Optional suggestions (not required)

* **O1 (Lemma 16.14 statement).**
  * The clause "\(\rho_2(\gamma)\ge\rho_\beta\) for \(0<\gamma\le\frac18\)" and the explicit \(\rho_\beta\) of the first statement are unmarked.
  * Their only proof, however, is the † paragraph: the value is the blind reconstruction's, and the write-up has another constant.
  * One could put `\onepass` at the clause. The text after the proof already explains the situation, so this is a matter of taste.
* **O2 (Theorem 16.12(a), proof, line 3145).** "Fix an enumeration \(p_1,p_2,\dots\) of the atoms" comes before the argument that there are infinitely many atoms. One could add "(there are infinitely many, see below)" or say where this is shown.
* **O3 (notation).** \(n\) is the number of particles in §16.3 and Lemma 16.14, but the level in Theorem 16.12 and in (LG\(_\kappa\)).
* **O4 (the word "reduces").** In the abstract (line 67), line 3168 ("(NS) under (H1) reduces to (LG)") and §17.1 (line 3239), "reduces to" means "would follow from" or "would be refuted by". It is not an equivalence. "Would be refuted by (LG)" would be unambiguous.
* **O5 (§16.3, line 3136, [GK]).**
  * The arXiv abstract (1604.01649) qualifies the circle result with "under very broad assumptions on the force".
  * One could add "under broad assumptions on the force" to "with a repelling force that depends only on the distance".
* **O6 (§1.13, line 630).**
  * "Given … the write-up of the tenth pass and its programs" agrees with `AUDIT.md`, which reports that the blind read code_J.
  * But the blind's own list of files read (`blind_reconstruction_K.md`, lines 42–47) names `ROLES.md`, `blind_statements_K.md`, `constructor_J.md` and parts of `main.tex` v8.
  * This is not a contradiction ("given", not "read"), but it could be worded more precisely.
* **O7 (Remark 16.16).**
  * "About 300 configurations" comes from `constructor_K.md`, line 53 ("~300 configurations"). The stored files do not let me count them exactly: about 133 DG rows, 90 in dgmin, 12 in check_medium, 12 in k9p, plus the adversarial restarts.
  * One could add "according to the write-up". It may also help to say that the punctured energies in `k8_test.py` are computed with normalized weights.
* **O8 (Lemma 16.14 proof).** The split points \(m,2m,\dots,(K-2p)m\) use \(K=1/m\), which is defined in Lemma 16.10. Recalling "\(K=1/m\)" in the lemma would help.

## Checks performed

### (a) Rigor of Section 16

I read everything from line 3025 to line 3216 in full, together with the material it relies on: Section 15 (lines 2842–3024) and the definitions (lines 88–131).

**Definitions before use.** Each of the following is defined before it is used: \(X_\nu\), \(\mathcal E_\nu\) (`\cE_\nu`), \(\Pi_\nu\), PLG(\(M\)), (DG\(_\kappa\)), (LG\(_\kappa\)), the ratio \(\gamma_r/\hat\mu_r\), discrete configurations, \(\tau_\gamma\), \(h_\gamma\), \(\rho_2\) and \(\rho_\beta\). The one gap is \(K\) in Lemma 16.14 (see O8).

**Proposition 16.2.**
* The three cases \(z\in(0,\frac12)\), \(z\in(\frac12,1)\) and \(z\in\{0,\frac12\}\) of the straddle function are correct.
* Fubini applies, with the bound \(L\cdot\mathcal E_\nu\).
* (b)⇒(c): \(G=\int(1_B-|B|)\).
* (a)⇒(b):
  * the construction uses the hat function \(\chi\), with \(\sum_j\chi(\cdot+j)=1\), and \(g=(G-c)\chi\), with \(\int g\,d\nu=0\);
  * \(\ell_\nu(g)=-\frac12\Pi_\nu(G)\) follows from Steps 1–3 of the proof of Lemma 15.4;
  * so reflectionless implies \(\Pi\equiv0\).
* All correct.

**Lemma 16.5.**
* The layer-cake computation gives \(M+M\beta/(1-\beta)=M/(1-\beta)\).
* The density bound by outer regularity is correct.
* It holds for non-periodic measures too; the blind noted that periodicity is not needed.

**Lemma 16.6.** The steps are correct:
* \(G_m\) is u.s.c.;
* \(G_m\to h\) on \(E\), by contradiction along a subsequence;
* decreasing continuous approximations;
* dominated convergence;
* Stone–Weierstrass for the product statement.

"Confirmed by both checks" rests on Step B of K.5 in the write-up, which is the same u.s.c. argument ("uniform in m", as `AUDIT.md` says). I accept this.

**Lemma 16.7.**
* The three facts are correct.
* The claim holds for the atomic and the non-atomic parts.
* The limit is a minimizer.
* The vague-convergence equivalence is correct; the converse follows trivially through \(\chi\).

**Lemma 16.8.** \(U_s\) lies inside the punctured interval when \(|t_n-t|<s/2\). Correct.

**§16.3.**
* The gap balance (16.9) is derived correctly, with \(E(q_r)=0\) since \(\Phi_1\) is odd.
* \(\psi\) is positive, convex and symmetric (by termwise differentiation).
* \(\tau_\gamma\) is convex and symmetric about \(h_\gamma\), and nonincreasing on \((0,h_\gamma]\).

**Lemma 16.10.**
* The split-point count and Jensen's inequality on \(m,2m,\dots\) are correct.
* The telescoping is exact.
* The bound \(1/(1+m)\) and the "Consequently" form are correct.
* The edge case \(K=2\) is correct.

**Theorem 16.12.**
* (a):
  * there are infinitely many atoms;
  * the modulus-of-continuity bound \(\omega_\varphi(2^{-n})\,\mu([0,1))\) holds;
  * properties (i)–(v) hold for every minimizer, including the limit minimizer via Theorem ND (F4: \(T_\#\nu_\star\));
  * the discrete \(\nu_n\) are correct;
  * PLG(\(4M_\star/\kappa\)) follows from \(\sum(c_l+c_{l+1})/2\ge\frac12\sum_{l=i+1}^{j}c_l\).
* (b):
  * the parameters are \(M_\star=2\), \(M_n=2-2^{-n}\) and \(m=1/(2^{n+1}-1)\);
  * \(1-2^{-n-1}\ge\frac34\), which gives the constant \(\min(\kappa,\frac34)\).
* The theorem is stated conditionally ("Suppose that, for some \(\kappa>0\), (LG\(_\kappa\)) …"). Correct.

**Lemma 16.14.**
* Second statement:
  * the case \(n=2\) is correct;
  * the case \(\gamma>\frac18\) is correct;
  * \(\phi\) on \((0,1-2pm]\) is concave, with \(\max\phi\le\frac12(\gamma+\lambda'(1-2pm))\le h_\gamma\);
  * the split points are \(m,\dots,(K-2p)m\);
  * the two groups of integral comparisons hold;
  * \(\int_{h}^{h+\gamma}\Phi_1=0\);
  * \(W=(2-\frac1p)\gamma/\lambda\);
  * all correct.
* The \(\rho_\beta\) computation is correct: \(\gamma\le\frac18\) gives \((1-\gamma)^{-\beta}\le7^{-\beta}\gamma^{-\beta}\).
* First statement: correct after R1. The reflection step, the case \(\lambda>\min(1,\lambda')\), and \(\lambda'=+\infty\) only for \(n=2\) are all fine.

**† items, checked for mathematical correctness.**
* the jump formula \(-2c_rE(q_r)\);
* the Cantor-obstruction exponent;
* the converse PLG(\(2M_1+2/\kappa\));
* Remark 16.13;
* the form for all multiples after Lemma 16.14;
* the limit \(\rho_2\to2^{\beta-1}(1-\beta)\);
* the packing ratio \(2^{-\beta}/(1-\beta)>1\), checked by computation.

### (b) Consistency

**(NS) is OPEN under (H1).** This is stated:
* in §17.1 ("we know no argument and no counterexample");
* in §1.12;
* in §1.10 ("we have no proof");
* in the last sentence of the abstract, which lists the open questions;
* in the introduction to §17;
* in item (t).

Theorem 16.12(b) is conditional.

**(LG) and the numbers.**
* (LG) in §17.1 is equivalent to (LG\(_\kappa\)), since ratio \(=2\gamma M_n/(c+c')\).
* The figures 0.94, 0.84, 0.70 and 0.67 match the stored \(n=11\) values.

**Markers against the coordinator's verdict.** I compared them with the "eleventh pass" verdict at the end of `AUDIT.md`.

The single-pass items carry †:

| Single-pass item | Where it carries † |
|---|---|
| K.6(b) | Remark 16.13 |
| the stronger K.7 | Remark 16.11 |
| K.9′ even multiples | paragraph after Lemma 16.14 |
| K.2 and K.3 | Remark 16.4 |

The jump formula, the converse, the \(\rho_\beta\) value and the items of Remark 16.15 also carry †.

The two-pass items are unmarked, as they should be: Proposition 16.2, Lemmas 16.5, 16.7, 16.8 and 16.10, Theorem 16.12, and Lemma 16.14 for odd multiples.

The only marker inaccuracy is the one in fix R4.

**The §1.13 record against `AUDIT.md` and `audit_hostile_K.md`.** These match:
* the verdict "VALID WITH FIXES (F1–F7, wording/scope/attribution only)";
* the checks listed;
* the reproduction:

  | n | β | LG-min | medium-min |
  |---|---|---|---|
  | 5 | 0.5 | 0.8948 | 1.0401 |
  | 6 | 0.9 | 0.7701 | — |

* 60 random and 96 squeeze configurations (but see R3).

**The §1.13 record against `blind_statements_K.md` and the blind's file list.**

| Blind statement | Result in the paper |
|---|---|
| R1 | Lemma 16.5 |
| R2(a), R2(b) | Lemmas 16.7, 16.8 |
| R3 | Lemma 16.10 |
| R4 | Theorem 16.12 |
| R5 | Proposition 16.2 |
| R6 (optional) | second statement of Lemma 16.14 |

* All are PROVED, with no correction; R3 in the stronger form.
* R6 is proved without \(\lambda\le\lambda'\le1\), with the same \(\rho_\beta\).
* The blind tested 450 random configurations (`blind_reconstruction_K.md`, line 192).
* For the file list, see O6.

**v8 → v9 word diff.** I made a word-level diff (`code_audit2_v9/worddiff.py`) between the two commits.
* Outside Section 16 it touches only:
  * the macros `\cE` and `\TT`;
  * the abstract;
  * §§1.10–1.14;
  * the introduction to §17 and §17.1;
  * item (t);
  * [GK] and [IK].
* Everything is consistent with the above.

### (c) Fixes F1–F7 of `audit_hostile_K.md`

All are applied:

| Fix | How it is applied |
|---|---|
| F1 | \(r\le\frac18\), \(\lvert I\rvert\le\frac1{16}\) in Remark 16.4(a) |
| F2 | the bound is not reproduced, and §1.13 says so |
| F3 | Remark 16.4(b) reworded |
| F4 | \(T_\#\nu_\star\) for the limit minimizer |
| F5 | the atom of weight \(\frac12\) at \(r_1=0\) |
| F6 | odd multiples, plus the † general paragraph |
| F7 | the [IK], [GK] and [Ma] credits in §16 and §1.11 |

F5 also matches the code: kind 1 is \(r_1\), kind 0 is medium, and all rows are labelled (1,0) or (0,1).

### (d) Bibliography

Crossref, arXiv and the publisher's book page were all reachable.

* **[GK]:** Crossref doi:10.1090/proc/13492 agrees with the entry:
  * title "On particles in equilibrium on the real line";
  * authors A. Georgakopoulos and M. (N.) Kolountzakis, where arXiv:1604.01649 gives "Mihail N.";
  * Proc. Amer. Math. Soc. 145 (2017), no. 8, 3501–3511.
  * The paper's description of the result matches the arXiv abstract (see O5).
* **[IK]:** Crossref doi:10.1063/1.1747782 agrees with the entry:
  * "The Statistical Mechanical Theory of Transport Processes. IV. The Equations of Hydrodynamics";
  * authors J. H. Irving and J. G. Kirkwood;
  * J. Chem. Phys. 18 (1950), no. 6, 817–829.
* **[Ma]:** Crossref doi:10.1017/CBO9780511623813, a 1995 monograph by P. Mattila, together with the book page reached through doi.org, gives:
  * the subtitle "Fractals and Rectifiability";
  * the series Cambridge Studies in Advanced Mathematics, number 44;
  * Chapter 2 "Covering and differentiation" and Chapter 8 "Energies, capacities and subsets of finite measure".

  These agree with the entry and with the citation "Chapters 2 and 8" at line 3076.

### (e) Formalities

* The title (line 58) is unchanged from v8.
* The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 60), and `pdfauthor={Curated by Paata Ivanisvili}` (line 5).
* In the PDF metadata, Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty.
* The single acknowledgment sentence occurs exactly once (line 3377) and is unchanged from v8.
* Every `\href` points to `https://doi.org/…`. There is no `\url` and no e-mail address.
* The only name match is the acknowledgment line.

### (f) Clean build

* **Setup.** Fresh `/tmp/refl_v9_audit2_build_SSaQTA` (`code_audit2_v9/builddir.txt`), `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`, four `pdflatex` passes, all with exit code 0.
* **Pass 4.**
  * 0 errors, 0 warnings: the only "warning" matches are the `infwarerr` package line and the `rerunfilecheck` "has not changed" line;
  * 0 undefined references;
  * 0 overfull or underfull boxes;
  * no `??` in the `pdftotext` output.
* **Earlier passes.** Pass 1 had the usual unresolved references and one overfull box; both are gone by passes 3 and 4.
* **Result.**
  * 104 pages.
  * The md5 is `1f9dc0bdec5cccb2bca67929e03a1608`, byte-identical to the committed `main.pdf` (`cmp`).

### (g) Remark 16.16 against the stored outputs in `code/`

I parsed the outputs with `code_audit2_v9/parse_dg.py` and by hand.

**Run parameters and residuals.**
* \(n=2,\dots,11\), with \(N=2059\) at \(n=11\).
* Maximum residual \(3.5\cdot10^{-10}\le4\cdot10^{-10}\); for \(n\ge3\), \(9.6\cdot10^{-12}\le10^{-11}\).
* LG-min equals all-min in every row.

**Minima for \(n=8\)–\(11\).**

| β | n = 8 | n = 9 | n = 10 | n = 11 |
|---|---|---|---|---|
| 0.2 | 0.9426 | 0.9406 | 0.9395 | 0.9388 |
| 0.5 | 0.8528 | 0.8472 | 0.8437 | 0.8416 |
| 0.9 | 0.7254 | 0.7133 | 0.7054 | 0.7003 |
| 0.97 | 0.7021 | 0.6886 | 0.6798 | 0.6740 |

The increment ratios are about 0.55–0.66. The extrapolated limits, about 0.94, 0.84, 0.69 and 0.66, are consistent with the paper's "about".

**Other quantities.**
* Medium minimum: 1.0081.
* PLG1 at \(n=11\): 2.128, 2.374, 2.853, 2.964.
* Punctured energy at \(\beta=0.5\): 2.1689, 2.1874, 2.2003, 2.2094. The increment ratio is about 0.70, which is about \(2^{-1/2}\).

**Further tests.**
* Minimum 0.6815 ≥ 0.674, apart from the excluded run. That run has weights \(9.33\cdot10^{-11}\) and \(1.39\cdot10^{-12}\) and printed ratio 0.0000.
* β ∈ [0.1, 0.97], with log-uniform weights in \([10^{-12},1]\).
* check_medium ≥ 1.0004; worst dgmin 0.9749.
* 2g/W extrapolates to about 0.84 (β = 0.5) and 0.65–0.68 (β = 0.97).

All are consistent with the paper.

**Rerun.** I did one short rerun, of the audit's K.7 random check, for R3. I did not rerun `code/k8_test.py`; the writer reports a byte-identical rerun for β = 0.5, n = 11.

## Scratch files (`code_audit2_v9/`)

* `builddir.txt`, `fixbuilddir.txt`: the two build directories.
* `worddiff.py`: the v8 → v9 word diff.
* `parse_dg.py`: parser for the stored DG outputs.
* `k7_mm_rerun.py`, `k7_mm_rerun.txt`: the rerun behind R3.
* `apply_fixes_check.py`: uniqueness check for the old strings, and the patched copy for the test build.

## Confirmation of revision 1

**Verdict: PASS.**

* **Version checked.** Commit `08dabc3f`; `main.tex` md5 `406947e832a21335098b69f51776fc7e`; `main.pdf` md5 `2021ad24032d39e8b0f1e29b491a9ea6`, 104 pages. HEAD's `main.tex` and `main.pdf` are identical to those of `08dabc3f`. Pre-revision commit: `24864869`.
* **Independence.** I did not open the other auditor's report or its scratch folder, and I ran no git write command.

### (a) My required fixes

* R1–R4 are applied verbatim.
* In the committed `main.tex`, each new string occurs exactly once and each old string does not occur. This was checked by `code_audit2_v9/rev1_check.py` (output in `rev1_check.txt`) and by the word diff between `24864869` and `08dabc3f`.

### (b) The 11 changes

The diff touches only nine lines (67, 587, 3026, 3136, 3168, 3204, 3214 twice, 3239, 3373 twice). Title, author line and acknowledgment are untouched. None of the 11 changes introduces an error or an overclaim.

1. **Abstract (O4).**
   * New text: "That some of these measures also satisfy the local integrability condition, …, would follow from an explicit linear lower bound …".
   * It claims sufficiency only, which is what Theorem 16.12(b) proves.
   * "These measures" are those of the preceding sentence (support with empty interior, positive mass on the hyperplanes of accumulation). So such a measure satisfying (H1) answers the second listed question positively.
   * The sentence is grammatical.
2. **§1.10 (R2).** Verbatim.
3. **Start of Section 16 (R4).** Verbatim. The two ‡ steps, at lines 2857 and 2887, lie inside the proofs of Lemmas 15.1 and 15.4, which begin at lines 2856 and 2874.
4. **[GK] (line 3136).** New text: "a repelling force that is a strictly decreasing function of the distance". I checked it against the arXiv text of [GK] (1604.01649):
   * Their standing hypothesis is "an arbitrary strictly monotone decreasing function F : R+ → R+" (Introduction).
   * Their Theorem 1 says that an equilibrium with a gap of maximal or minimal length is an arithmetic progression. Their Corollary 3 covers finitely many particles on the circle.
   * Both are proved by comparing the forces from one side at the two endpoints of the extremal gap.
   * The sentence is accurate.
5. **After Theorem 16.12 (O4).** "For this reference measure, (LG) would refute (NS) under (H1)" is exactly Theorem 16.12(b).
6. **Lemma 16.14 (R1).** Verbatim.
7. **Remark 16.16.** New text: "The ratios of the gaps between two of the particles \(T_n(x_{n,i})\) are at least 1.008".
   * `code/k8_test.py`, line 80, computes medium-min over `(kind == 0) & (nxt == 0)`. Kind 0 is the points \(x_{n,i}\) and kind \(j\) is \(r_j\), so the statement now matches the computation.
   * The stored minimum over the four outputs is 1.0081 (the next value is 1.0113).
   * The gaps next to \(T_n(r_n)\) are no longer covered by a numerical claim. The bound proved in Lemma 16.10, stated at line 3251, covers them, and it still holds.
8. **Remark 16.16 (R3).** Verbatim.
9. **§17.1 (O4).** New text: "by Theorem LG, the statement (LG) below, which holds numerically, would give a counterexample". Given the preceding sentence, this means a counterexample to (NS) under (H1). Correct.
10. **Item (t).** Same wording as change 7. Correct.
11. **Item (t).** New text: "Nine of the output files, all except those of `k8_test.py`, `check_medium.py`, `dgmin_test.py` and `k9p_check.py`, also contain one floating-point warning of `qmin.py`".
    * Item (t) lists 16 output files.
    * Exactly nine contain one warning each, `qmin.py:32: RuntimeWarning: invalid value encountered in multiply`: `dg_test_run1`, `dg_test2_heavy`, `dg_test2_random`, `dg_test2_cantor`, `dg_refine_atom`, `dg_refine_random`, `dg_adv_b05_n8`, `dg_adv_b09_n8` and `dg_adv_b09_n14`.
    * The other seven (the four `k8_test` outputs, `check_medium`, `dgmin_test` and `k9p_check`) contain none.
    * `pot_b05.txt` and `pot_b08.txt` also contain one, but they belong to item (s).
    * Correct.

### (c) Clean build

* **Setup.**
  * fresh directory `/tmp/refl_v9r1_audit2_build_sh81Pg` (`code_audit2_v9/rev1_builddir.txt`);
  * `main.tex` taken from `git show 08dabc3f:` (md5 `406947e8…`);
  * `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`;
  * four `pdflatex` passes, each with exit code 0.
* **Pass 4.**
  * 0 errors;
  * 0 warnings (the only match for "warning" is the `infwarerr` package banner);
  * 0 undefined references;
  * 0 overfull or underfull boxes;
  * no `??` in the `pdftotext` output.
* **Result.**
  * 104 pages.
  * Author is "Curated by Paata Ivanisvili"; Creator and Producer are empty.
  * The md5 is `2021ad24032d39e8b0f1e29b491a9ea6`, byte-identical to the committed `main.pdf` (`cmp`).

### Optional (not required)

* Line 613 (§1.12) still reads: "The ninth version reduces the question whether …, and with it the statement (NS) under (H1), to the gap law (LG) …, which it does not prove".
  * This is the standard usage of "reduce a question to", and "which it does not prove" already rules out reading it as an equivalence.
  * It could be aligned with the O4 wording at the next revision.
* The other uses of "reduction" or "reduce" (the Section 16 title, lines 587, 3026, 3143 and 3247) are fine.

## Confirmation of revision 2

**Verdict: PASS.**

* **Version checked.** Commit `77c6798a`; `main.tex` md5 `14af7aba30ed65835be1b215b6092b0b`; `main.pdf` md5 `a9ae7f5b94144cefa2c37400e93284ae`, 104 pages. HEAD's files are identical to those of `77c6798a`.
* **Independence.** I did not open the other auditor's report or its scratch folder, and I ran no git write command.
* **Scope of the revision.** The word diff from `08dabc3f` touches only lines 613 and 3026. The rest of `main.tex` is unchanged from revision 1, which I confirmed above.

### Change 1: start of Section 16, line 3026

The marker sentence now ends "…, marked ‡, and the consequence of Theorem IP* in \(\mathbb R^d\), also marked ‡, which we do not use."

I checked the claim with `code_audit2_v9/rev2_markers.py` (output in `rev2_markers.txt`) and, for the two `thmL` statements in §1, by hand. The sentence is accurate and complete.

* **Statements carry no marker, except the one named.** This holds for every result on the list:
  * Lemmas `local`, `periodic`, `potential`, `periodiccrit`, `rearr`, `nomerge` and `countable`;
  * Corollary `periodic`;
  * Proposition `minrefl`;
  * Theorem ND (lines 558–571).

  The one exception is Theorem IP* (lines 509–511), whose \(\mathbb R^d\) consequence carries ‡ in the statement ("… isolated point of \(S\). ‡ Consequently, if \(m_{d-1}\otimes\nu\) is a reflectionless product measure, …"). The step proving that consequence in the proof of IP* is also marked ‡ (line 2603).
* **Proofs carry no marker, except the ones named.** The listed proofs are those of Lemma `periodiccrit` and Theorem ND (lines 2953–2965); the proofs of the other listed lemmas, the corollary and the proposition carry no marker either. The only markers are the two ‡ steps the sentence names, at line 2857 (proof of `potential`) and line 2887 (proof of `periodiccrit`).
* **"Which we do not use" is correct.** Section 16 uses Theorem IP* only on the line, in the proof of Theorem 16.12(a) at line 3157 ("every atom is an isolated point of \(S\)").

### Change 2: §1.12, line 613

The new sentence is: "The ninth version shows that the gap law (LG) for finite periodic configurations, which it does not prove, would imply that the first example after Theorem ND satisfies (H1), and so would refute the statement (NS) under (H1) (Theorem LG)."

* The first example after Theorem ND (line 572) is Lebesgue measure plus atoms of weight \(2^{-j}\) at \(r_j+\mathbb Z\). This is the \(\nu_\star\) of Theorem 16.12(b), where \(\mu=m_1\) and \(M_\star=2\).
* Theorem 16.12(b) concludes that, under (LG\(_\kappa\)), \(\nu\) satisfies (H1), its non-atomic part is absolutely continuous with a bounded density, and \(\nu(A'')>0\), "so (NS) is false". §17.1 agrees: "If one of these measures satisfies (H1), then (NS) is false".
* So the sentence states exactly the conditional result, keeps "which it does not prove", and no longer reads as an equivalence. It is grammatical.

### Clean build

* **Setup.**
  * fresh directory `/tmp/refl_v9r2_audit2_build_*` (`code_audit2_v9/rev2_builddir.txt`);
  * `main.tex` taken from `git show 77c6798a:` (md5 `14af7aba…`);
  * `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`;
  * four `pdflatex` passes, each with exit code 0.
* **Pass 4.**
  * 0 errors;
  * 0 warnings (the only match for "warning" is the `infwarerr` package banner);
  * 0 undefined references;
  * 0 overfull or underfull boxes;
  * no `??`.
* **Result.**
  * 104 pages.
  * Author is "Curated by Paata Ivanisvili"; Creator and Producer are empty.
  * The md5 is `a9ae7f5b94144cefa2c37400e93284ae`, byte-identical to the committed `main.pdf` (`cmp`).
  * Both new sentences render correctly in the `pdftotext` output.
