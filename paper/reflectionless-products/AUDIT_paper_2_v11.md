# Paper audit 2, version 11 — reflectionless-products (N060)

Curated by Paata Ivanisvili

Audited: commit `1219e8c5`; `main.tex` md5 `2ee613a5b7ddb88d0444de959476d034`; `main.pdf` md5
`1080f5e61fb678cc0b072bd883c96139`, 121 pp. Record compared: `constructor_M.md` (`616ea16f…`), `audit_hostile_M.md` (`4dab5861…`),
`blind_statements_M.md` (`58c79e07…`), `blind_reconstruction_M.md` (`c7805d19…`) and the thirteenth-pass verdict at the end of
`AUDIT.md` (`f8286db3…`); these md5s agree with `STATUS.md`. Diff against version 10 (commit `493f7357`). I did not open the other
auditor's report or scratch folder. Scratch files are in `code_audit2_v11/`.

## Verdict: PASS WITH FIXES

Section 18 is correct as written: every notion is defined before it is used, and every proof is complete. The four references are
accurate, the formalities hold, and the clean build reproduces the committed `main.pdf` byte for byte. Two fixes are required. Both
concern the verification record; none concerns the mathematics.

1. **Markers (R1–R8).** The two ‡ steps must lose their markers. The marker sentences in §1.13 and at the starts of Sections 16–18
   change with them, and the legend must state the rule that this version already applies.
2. **Record (R9).** The file list of the blind reconstruction in §1.13 omits the description of its role.

## Required fixes

All replacements are exact strings in `main.tex`. The script `code_audit2_v11/apply_fixes.py` (output in `apply_fixes.out`) contains
them verbatim. It checks that each old string occurs exactly once (it does, for all nine) and that each new string occurs once after
the replacement. Applied to a copy, the nine replacements change only lines 646, 648, 2873, 2903, 3044, 3236 and 3481; the copy has
md5 `504e9b474a7c2ce4148eb8e1bbe5574f`. The copy builds clean with the same four-pass procedure: 0 errors, 0 warnings, no undefined
references, no `??`, no overfull or underfull boxes. It has **120 pages** instead of 121, so `STATUS.md` needs the new page count.

### Fix 1 (R1–R8). The two ‡ steps lose their markers

Decision: yes. The legend, as this version applies it, requires the removal.

- **Both checks of the thirteenth pass checked both steps.**
  - The audit re-checked both (`audit_hostile_M.md`, "Auditor's re-checks of the two ‡ steps"). It checked the periodicity and, for
    the term count, the vanishing for |m| ≥ N+R_1, the 4R_1 remaining values of m, the bound 4R_1‖g‖_∞ and (M_N−1)^{−β}.
  - The blind re-proved the periodicity (its (V2)) and states that it checked the ‡ step of Lemma 15.4; `AUDIT.md` records both.
  - I re-derived both steps. With M_N = N−R_1−1 the remaining case M_N < |m| < N+R_1 has exactly 4R_1 < 4R_1+2 values of m.
- **This version already lifts markers after later checks.** The ‡ on the proof of Lemma 15.10 was removed after one later check (the
  audit's M.3, which is Lemma 15.10 for a general reference measure). The † on the first statement of Remark 16.4(a) was removed after
  both later checks (as Lemma 18.1). Keeping ‡ on two steps that both later checks saw contradicts this. Under the literal legend, by
  contrast, the ‡ on the proof of Lemma 15.10 would have to stay. So the draft is inconsistent under either reading.
- **The ‡ steps currently qualify all of Sections 16–18.** The legend says "Statements that rest on marked statements carry the same
  qualification". So the ‡ steps inside the proofs of Lemmas 15.1 and 15.4 qualify Proposition 15.6, Proposition 16.2 and, through
  them, every result of Sections 16–18; the section introductions say so with "none of these carries a marker, but …". This
  contradicts §1.13, which says Lemma 18.1 through Corollary 18.12 "were confirmed by both checks" with no qualification.
- **R5 makes the rule explicit.** It agrees with the version-10 precedent after Corollary 17.4: both checks of the twelfth pass
  confirmed the first statement of Theorem 15.12, and the real-analytic dependence keeps its marker.

**R1** (proof of Lemma 15.1):
```
\newinpaper\ The derivative of $\cV(\cdot+1)-\cV$ vanishes
```
→
```
The derivative of $\cV(\cdot+1)-\cV$ vanishes
```

**R2** (proof of Lemma 15.4, Step 2):
```
\newinpaper\ If $|m|\ge N+R_1$, then
```
→
```
If $|m|\ge N+R_1$, then
```

**R3** (§1.13, version 11, the audit):
```
it rechecked the two steps marked \newinpaper\ in the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit}, and it tested
```
→
```
it checked the two steps of the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit} that were added in writing the eighth version, and it tested
```

**R4** (§1.13, version 11, the marker sentence):
```
The two steps marked \newinpaper\ in the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit} keep their markers, which record that the checks of the pass in which they were added did not see them; both checks of the thirteenth pass checked them.
```
→
```
The derivation of the periodicity of $\cV$ in Lemma~\ref{lem:potential} and the count of the terms in Step~2 of the proof of Lemma~\ref{lem:periodiccrit}, which carried the marker \newinpaper\ in versions 8 to 10, were checked by both checks of the thirteenth pass and no longer carry a marker.
```

**R5** (§1.13, Markers):
```
which no proof uses. Statements that rest on marked statements carry the same qualification.
```
→
```
which no proof uses. Statements that rest on marked statements carry the same qualification. A marked statement or step that both checks of a later pass checked no longer carries a marker, and an addition marked \newinpaper\ that one check of a later pass checked carries the qualification \onepass\ instead, as listed above.
```

**R6** (start of Section 16; the ‡ on the consequence of Theorem IP\* in R^d stays):
```
none of these carries a marker, except one step in each of the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit}, marked \newinpaper, and the consequence of Theorem~\ref{thm:IPs} in $\R^d$, also marked \newinpaper, which we do not use.
```
→
```
none of these carries a marker, except the consequence of Theorem~\ref{thm:IPs} in $\R^d$, marked \newinpaper, which we do not use.
```

**R7** (start of Section 17):
```
none of these carries a marker, but, as in Section~\ref{sec:LG}, the proofs of Lemma~\ref{lem:potential}, which gives the periodicity of $\cV$ used in Theorem~\ref{thm:stretch}, and of Lemma~\ref{lem:periodiccrit}, on which Proposition~\ref{prop:minrefl} rests, each contain one step marked \newinpaper.
```
→
```
none of these carries a marker.
```

**R8** (start of Section 18):
```
none of these carries a marker, but, as in Sections~\ref{sec:LG} and~\ref{sec:gaplaw}, the proofs of Lemma~\ref{lem:potential} and of Lemma~\ref{lem:periodiccrit}, on which Propositions~\ref{prop:minrefl} and~\ref{prop:straddlechar} rest, each contain one step marked \newinpaper; the audit and the blind reconstruction of the thirteenth pass both checked these two steps.
```
→
```
none of these carries a marker.
```

The historical sentence in the version-8 paragraph of §1.13 ("The count of the terms … were added in writing this version") stays,
and so does the sentence after the proof of Lemma 15.4 ("the count of the terms in Step 2 is ours"). After R1–R8, ‡ still marks 12
items, listed under (b) below. No later check saw any of them.

### Fix 2 (R9). The blind reconstruction's files

The blind's own file list starts with `targets/ROLES.md`, and the paragraphs for versions 8 and 10 list "the description of its role".

**R9** (§1.13, version 11):
```
the blind reconstructions of the eleventh and twelfth passes, and the statements. It did not see
```
→
```
the blind reconstructions of the eleventh and twelfth passes, the statements and the description of its role. It did not see
```

## Optional suggestions

Each old string below occurs exactly once.

- **O1 (proof of Theorem 18.2, Step 4).** The differences X^∓(p) − X(p) are formed before their finiteness is cited. Replace
  `is $X_\nu^-(p)-X_\nu(p)$, and over the pairs with $l(u,v)=p$ it is $X_\nu^+(p)-X_\nu(p)$. So Tonelli's theorem gives`
  with
  `is $X_\nu^-(p)-X_\nu(p)$, and over the pairs with $l(u,v)=p$ it is $X_\nu^+(p)-X_\nu(p)$; these differences are finite by Lemma~\ref{lem:straddleall}. So Tonelli's theorem gives`.
- **O2 (credits, §1.11 and end of Section 18).** [CCH, Remark 3.4] states the one-dimensional criterion (convexity of w on (0,∞)
  gives displacement convexity, credited to its reference [10] = [CFP]) and uses it for uniqueness of minimizers. It does not discuss
  critical points.
  - In §1.11, `goes back to McCann \cite{Mc}, and it is used in \cite[Remark~3.4]{CCH}, \cite{CFP} and \cite{CCELM};` could read
    `goes back to McCann \cite{Mc}; the convexity criterion for pair potentials on the line is stated in \cite[Remark~3.4]{CCH}, with credit to \cite{CFP}, and \cite{CCELM} use displacement convexity to show that critical points are minimizers;`.
  - In Section 18, `for pair potentials on the line it is stated by` could read
    `for pair potentials on the line the convexity is stated by`.
  - In arXiv:1403.7420v1 the remark is unnumbered (it follows Theorem 3.3). I did not check the number 3.4 against the journal version.
- **O3 (after the proof of Lemma 15.4).** `The blind reconstruction estimates the terms with $|m|>M_N$` names no pass, although four blind
  reconstructions are now cited in Sections 15–18. Name the pass.
- **O4 (R^d paragraph after Theorem 17.18, ‡).** The decomposition into weighted hyperplanes isolated in the support, plus a part with a
  bounded density, is now also an instance of Corollary 18.11, which both checks confirmed. A pointer would show that only the empty
  interior and the mass on the hyperplanes over A'' rest on writing alone.
- **O5 (abstract).** "Some of these measures also satisfy the local integrability condition." is now weaker than the "In fact" sentence
  that follows. It is correct as the historical route; no change is needed.

## Checks performed

**(a) Section 18, read first as a referee without the record, then against it.**
- **Lemma 18.1.** Fatou's lemma for the possibly infinite measure |Φ_1| ν⊗ν, with one-sided sequences for X^±; it holds at every
  point, as needed.
- **Theorem 18.2.**
  - Step 1: convexity of 𝒱 on [0,1]; the increments lie in [0,1].
  - Step 2: monotone convergence for the difference quotients; D^+ ∈ [−∞,∞); f′(0) = −F with F bounded below.
  - Step 3: both sign cases give F = |Φ_1|(Δ − |u−v|_ℤ), independent of the lifts.
  - Step 4: T_1(r) − T_1(l) = μ((l,r)) + j^−(r) + j^+(l). The jump terms pair j^∓ with X^∓ − X, so
    A = ∫X dμ_c + Σ(j^−X^− + j^+X^+) ≤ ℰ_ν.
  - Step 5: D^+ = ½(ℰ_ν − A) ≥ 0. Sign, constants and the case "id is a minimizer" are correct.
  - (b) follows from Proposition 15.6.
  - The F2 paragraph after the theorem is correct: the class of Theorem ND without (★) is exactly the periodic reflectionless measures
    with ν_na ≠ 0.
- **Lemma 18.3.** Strict convexity at the midpoint plus Fubini's theorem.
- **Remark 18.4.** Exact identity; pairs at distance ½ are handled by the "short for the identity" convention.
- **Proposition 18.5.** ν_⋆^{(n)} ≠ 0; finite or empty atom lists are allowed. The particles of weight w_j sit at T_{n_k}(p_j) − c → p_j
  (F1).
- **Remark 18.6.** Whole-sequence convergence.
- **Theorem 18.7.** PLG(2M/κ_β²) from (DG_{2κ_β²}) and Lemma 16.8; Lemma 16.5; Lebesgue decomposition; the support bound.
- **Theorem 18.8.** (a) the summed law in the limit; (b) g_a ≤ κ_β² < 1; (c) the disjoint arcs.
- **Remark 18.9.** (a) density M/(2κ_β²); (b) constant 2κ_β².
- **Corollary 18.10.** Dilation; (H1) transfers with the factor P^{−β}.
- **Corollary 18.11.** O(L) = ℝ^{d−1}×{0}; ⟨Ov, e_d⟩ = ⟨v, n⟩, P = |⟨v,n⟩|; the decomposition for O_#μ and for μ (F3).
- **Corollary 18.12** and **Remark 18.13**: correct; t_+^{β/2} has an unbounded density.
- The (H1-loc) statement of §19.1 is implied by (H1), as Corollary 18.12 says.

**(a′) Record.**
- The blind's R1–R6 match the statements listed in §1.13. Lemma 18.3 is stated for the reference measure ν (R3); R4(a) is the content
  of Proposition 18.5, proved there with the same discretization.
- `AUDIT.md`: VERIFIED, with the single-pass items Remark 18.9(a) (audit), Remark 18.9(b) and Remarks 18.4, 18.6 (blind), and Remark
  18.13 (audit). These carry † in the paper; the unmarked items match the two-pass list.
- Constructor M's Lemma M.3, which the audit checked, is Lemma 15.10 for a general reference measure. So the sentence on its
  transcription in §1.13 is accurate.
- The blind's write-up spells out only the vanishing part of the term-count step. It states that it checked the step, and the audit
  and I checked the remaining count, so "both checks … checked them" is supported.

**(b) Markers.**
- †: on Remarks 18.4, 18.6, 18.9(a),(b) and 18.13, and on Lemma 15.10.
- No marker: Lemma 18.1 through Corollary 18.12 and the first statement of Remark 16.4(a).
- ‡: listed by `grep`. After Fix 1, the 12 remaining ‡ marks are:
  - the consequences in ℝ^d (§§1.8–1.10 and Sections 13, 14, 17);
  - the alternative argument in Corollary V\* (Section 14);
  - one addition in Section 8 and two in Section 11;
  - the proof of Theorem 15.11;
  - the non-minimality argument in Remark 15.14.

  The other occurrences of `\newinpaper` are mentions: the macro definition, l. 324, the record and the legend in §1.13, and the
  Section 16 intro.

**(c) Consistency.**
- I searched (`code_audit2_v11/open_grep.txt`) for (H1-loc), singular, continuum, "open", "do not know", "We know no" and similar.
  Every statement of (H1-loc), of the singular-part question or of the continuum gap law as open carries the periodic qualification or
  is historical. This covers:
  - the abstract;
  - §1 intro (l. 86);
  - after Theorem S (l. 321);
  - §1.9 (ll. 549, 553);
  - §1.10 (l. 595);
  - §1.12 (l. 625);
  - Remark 17.19;
  - the Section 18 intro;
  - Section 19 intro;
  - the (H1-loc), ninth-version and (LG) paragraphs of §19.1;
  - the Problem 2 discussion (l. 3712).
- The κ_β²/2 multiple in §19.1 is right (M_⋆ = 2 for the first example).
- Checked as immediate consequences:
  - ρ bounded after Theorem 15.11 and in §19.3 (Theorem 18.7 with ρ continuous);
  - the energy remark in Remark 15.14 (Theorem 18.2 for ½Σδ_{j/2});
  - "excludes no periodic measure" (Corollary 18.12);
  - l. 3005 (Lemma 18.3 contains Lemma 15.10 when ν_⋆ is reflectionless).
- "Theorem 18.2 is the periodic analogue of Remark 12.2(c)" matches Remark 12.2(c).
- The novelty claim matches audit M §7: the 2026 preprint it found does not contain the result and is rightly not cited.
- The abstract does not overclaim.

**(d) References.** I compared the following with Crossref and arXiv; the metadata were not saved in the repository.
- [Mc]: Adv. Math. 128 (1997), no. 1, 153–179, doi:10.1006/aima.1997.1634.
- [CCH]: Phil. Trans. R. Soc. A 372 (2014), no. 2028, 20130399, doi:10.1098/rsta.2013.0399, arXiv:1403.7420. The remark content
  matches the citation.
- [CFP]: Adv. Math. 231 (2012), no. 1, 306–327, doi:10.1016/j.aim.2012.03.036, arXiv:1110.6513.
- [CCELM]: ARMA 194 (2009), no. 3, 823–847, doi:10.1007/s00205-008-0190-9, arXiv:0706.0133. The paper's sentence paraphrases the
  abstract.
- Authors, titles, volumes, issues, pages and DOIs all agree.

**(e) Formalities.**
- Title, author line `Curated by Paata Ivanisvili` and `pdfauthor` are identical to version 10.
- The acknowledgment sentence occurs exactly once and is unchanged.
- The 29 URLs are all `https://doi.org/`; there are no `\url`, no e-mail addresses, and no company or model names.

**(f) Build.**
- `main.tex` alone, in a fresh `/tmp` directory, four pdflatex passes with `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`, at
  nice 10.
- 0 errors, 0 LaTeX or package warnings, no undefined or multiply defined references, no `??` in `pdftotext`, no overfull or underfull
  boxes, and passes 3 and 4 identical.
- md5 `1080f5e61fb678cc0b072bd883c96139`, equal to the committed `main.pdf`. 121 pages; Author "Curated by Paata Ivanisvili".

## Confirmation of revision 1

Revision 1: commit `3ef54062`; `main.tex` md5 `b126f465c2824a2386b1d59112704d2e`; `main.pdf` md5
`9456fe727c15f655b504576b1f60c050`, 121 pp. I compared it with the pre-revision source (commit `1219e8c5`, md5 `2ee613a5…`) and with my
own fixed copy (md5 `504e9b47…`), and read the new top section of `STATUS.md`. I did not open the other auditor's report.

**Verdict: PASS.**

**(a) My required fixes are applied verbatim.**
- The revised source differs from the pre-revision source only in lines 646, 648, 2873, 2903, 3044, 3236, 3481, 3562, 3607 and 3677.
  These contain the 13 replacements listed in `STATUS.md`.
- It differs from my fixed copy only in lines 646, 3562, 3607 and 3677. Within line 646 the only difference is the other auditor's
  wording "no statement or step marked in the tenth version".
- With the strings of `code_audit2_v11/apply_fixes.py`:
  - each new string of R1–R9 occurs in the revised source (R7 and R8 share the new string "none of these carries a marker.", which
    occurs twice);
  - no old string remains, except R5's, which is a prefix of its new string.
- So R1, R2 and R5–R8 are character-identical to my copy, and R3, R4 and R9 are verbatim within line 646.

**(b) The other four changes are correct and do not overclaim.**
- **§1.13, blind M.** "It used no statement or step marked in the tenth version as a black box" is accurate: the blind's black-box
  list is "all unmarked in version 10", and it re-proved or checked the two former ‡ steps. The new wording is needed now that those
  steps are unmarked.
- **Proof of Proposition 18.5.** The second paragraph of the proof of Theorem 16.12(a) applies (i)–(v) of Theorem ND to the limit T,
  which needs (★). For T_n it uses only (i), (ii) and the first statement of (iii). The remark after the proof of Theorem ND says (★)
  is used only in (iv) and (v), and (ν_⋆)_na ≠ 0 only in the last statement of (iii) and in (v), so these hold for every minimizer of
  a nonzero reference measure. With ν_⋆^{(n)} ≠ 0, this gives every claim of (a): reflectionless, discrete, particles distinct
  modulo 1, the weights in cyclic order, M_n ≤ M, and the weights w_j at T_n(p_j). The limit T is handled by Lemma 18.3. The old
  sentence, which said the whole paragraph is free of (★), was inaccurate.
- **§19.1.** "so that |S| > 0 if this part is nonzero" is correct. Corollary 18.12 gives ν_na ≪ m_1, carried by S, and a purely
  atomic periodic measure such as Σδ_j has |S| = 0, so the old sentence overclaimed. The other |S| > 0 claims in the paper concern
  measures with ν_na ≠ 0: the measures of Theorem ND, Remark 15.13(a), and Theorem 16.12(b) and its limit.
- **Remark 18.9(b).** Take two atoms a < b < a+1. Theorem 18.8(a) gives b − a ≥ κ_β²(w_a + w_b + 2ν((a,b)))/M ≥ g_a + g_b, and
  applying it to b < a+1 gives a+1 − b ≥ g_a + g_b. Together with 2g_a < 1, this makes all the arcs (a−g_a, a) and (a, a+g_a)
  pairwise disjoint on ℝ/ℤ. The old "consecutive atoms" need not exist when atoms accumulate.

**(c) Build.**
- `main.tex` alone, in a fresh `/tmp` directory, four pdflatex passes with `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`, at
  nice 10.
- 0 errors, 0 LaTeX or package warnings, no undefined or multiply defined references, no `??` in `pdftotext`, no overfull or underfull
  boxes, and passes 3 and 4 identical.
- md5 `9456fe727c15f655b504576b1f60c050`, equal to the committed `main.pdf`. 121 pages; Author "Curated by Paata Ivanisvili".
- All six new or changed sentences appear in the PDF as written.
