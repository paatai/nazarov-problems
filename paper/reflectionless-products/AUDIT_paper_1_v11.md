# Paper audit 1, version 11 — `paper/reflectionless-products/` (N060)

Curated by Paata Ivanisvili

Paper auditor 1 (v11), 2026-12-11. Audited: commit 1219e8c5, `main.tex` md5 2ee613a5b7ddb88d0444de959476d034, `main.pdf` md5
1080f5e61fb678cc0b072bd883c96139 (121 pp.), against v10 FINAL (commit 493f7357; `git diff 493f7357 1219e8c5 -- main.tex`, 20 hunks).
Record read: `targets/ROLES.md`, top section of `STATUS.md`, `constructor_M.md`, `audit_hostile_M.md` (F1–F4 and the re-checks of
the two ‡ steps), `blind_reconstruction_M.md`, coordinator's verdict "thirteenth pass" in `AUDIT.md`. Not opened: `AUDIT_paper_2_v11.md`, `code_audit2_v11/`.
Scratch: `code_audit1_v11/` (diffs, `fixes.py`, `fixes_check.txt`, `build_log.txt`, `crossref_check.txt`). No git write command was run.

## Verdict: **PASS WITH FIXES**

Section 18 has no mathematical error: every proof is complete and correct and matches the verified record. The required fixes are
two wording inaccuracies (F1, F3), one overclaim (F2), and the ‡ decision (F4, yes). All 12 old strings occur exactly once in
`main.tex` (checked by `code_audit1_v11/fixes.py`). After all 12 replacements, a four-pass build of a /tmp copy is clean: 0 errors,
0 warnings, 0 overfull/underfull boxes, no undefined references, no `??`, 121 pp. (patched md5 7a2846a332c4f73570f3eb21b729f50e).

## Required fixes (exact old → new in `main.tex`)

**F1 (proof of Proposition 18.5).** The second paragraph of the proof of Theorem LG(a) does use (★): it says "(i)–(v) hold for every
minimizer, in particular for the limit T", by the proof of Theorem ND with (★). Only its part on T_n and ν_n is free of (★).
- old: `The second paragraph of that proof uses neither \eqref{eq:star} nor $\mu\ne0$, and $\nu_\star^{(n)}\ne0$ for $n\ge1$; so it gives (a).`
- new: `Except for its statement on the limit $T$, the second paragraph of that proof uses neither \eqref{eq:star} nor $\mu\ne0$: for $T_n$ it uses only (i), (ii) and the first statement of (iii) of Theorem~\ref{thm:ND}, which hold for every minimizer of the energy of a nonzero reference measure; and $\nu_\star^{(n)}\ne0$ for $n\ge1$. So it gives (a).`

**F2 (§19.1, ninth-version paragraph; overclaim).** "The same holds" picks up "so $|S|>0$" from the previous sentence. That is false for
purely atomic periodic measures, e.g. those of Theorems C and D.
- old: `By Corollary~\ref{cor:H1locperiodic}, the same holds for every periodic $k$-reflectionless measure.`
- new: `By Corollary~\ref{cor:H1locperiodic}, every periodic $k$-reflectionless measure satisfies \eqref{eq:H1}, and its non-atomic part is absolutely continuous, with a bounded density, so that $|S|>0$ if this part is nonzero.`

**F3 (Remark 18.9(b), †).** When atoms accumulate there may be no consecutive atoms. The argument needs b − a ≥ g_a + g_b for every
pair of lifts a<b<a+1, which is how the blind argued (R5(c)).
- old: `by Theorem~\ref{thm:gaplawall}(a) for consecutive atoms and since $2g_a<1$`
- new: `by Theorem~\ref{thm:gaplawall}(a) for any two atoms $a<b<a+1$, which gives $b-a\ge g_a+g_b$, and since $2g_a<1$`

**F4 (the two ‡ steps): decision YES, remove the markers.** Reasons:
1. The legend's last sentence ("Statements that rest on marked statements carry the same qualification") makes the markers
   qualifications of verification status. As long as the two ‡ steps keep their marks, every unmarked result built on
   Propositions minrefl and straddlechar is formally ‡-qualified: Theorems ND, PS and LG, Section 17 and all of Section 18.
2. Both checks of the thirteenth pass checked the two steps, so they now have exactly the verification an unmarked statement has.
   - The audit re-checked both in full ("Auditor's re-checks of the two ‡ steps").
   - The blind reproved the periodicity of 𝒱 independently (its (V2)). For the term count it checked the vanishing for
     |m| ≥ N+R₁ in full. The remaining count (fewer than 4R₁+2 values of m, inner sums ≤ 4R₁‖g‖∞, |k| ≤ (M_N−1)^{−β}) is elementary;
     the audit checked it, and so did I (|m| ranges over N−R₁,…,N+R₁−1, which is 4R₁ values; each inner sum has at most 4R₁ nonzero
     terms; |x−y+m| > M_N).
3. Keeping the marks is inconsistent with v11 itself. v11 removed the ‡ from the proof of Lemma unique after one later check (the
   audit M), and the marker of Remark 16.4(a) after both checks of pass 13.

The legend sentence gets one clause (F4f), so that the removal follows the legend. "As recorded above" limits it to cases recorded in §1.13.
- F4a (proof of Lemma potential) old: `continuously differentiable on $(-1,1)$. \newinpaper\ The derivative` → new: `continuously differentiable on $(-1,1)$. The derivative`
- F4b (Step 2 of Lemma periodiccrit) old: `=G(y)-G(x)$. \newinpaper\ If $|m|\ge N+R_1$` → new: `=G(y)-G(x)$. If $|m|\ge N+R_1$`
- F4c (§1.13, audit M) old: `it rechecked the two steps marked \newinpaper\ in the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit},` → new: `it rechecked the periodicity of $\cV$ in the proof of Lemma~\ref{lem:potential} and the count of the terms in Step~2 of the proof of Lemma~\ref{lem:periodiccrit},`
- F4d (§1.13, blind M) old: `It used no marked statement as a black box:` → new: `It used no statement or step marked in the tenth version as a black box:`
- F4e (§1.13) old: `The two steps marked \newinpaper\ in the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit} keep their markers, which record that the checks of the pass in which they were added did not see them; both checks of the thirteenth pass checked them.` → new: `The periodicity of $\cV$ in the proof of Lemma~\ref{lem:potential} and the count of the terms in Step~2 of the proof of Lemma~\ref{lem:periodiccrit}, added in writing the eighth version, carried the marker \newinpaper\ in versions 8 to 10, since neither check of the tenth pass saw them; both checks of the thirteenth pass checked them, so they no longer carry a marker.`
- F4f (§1.13, Markers) old: `\newinpaper\ marks an addition made in writing up a pass that neither check of that pass saw;` → new: `\newinpaper\ marks an addition made in writing up a pass that neither check of that pass saw, unless both checks of a later pass checked it, as recorded above;`
- F4g (start of Section 16) old: `none of these carries a marker, except one step in each of the proofs of Lemmas~\ref{lem:potential} and~\ref{lem:periodiccrit}, marked \newinpaper, and the consequence of Theorem~\ref{thm:IPs} in $\R^d$, also marked \newinpaper, which we do not use.` → new: `none of these carries a marker, except the consequence of Theorem~\ref{thm:IPs} in $\R^d$, marked \newinpaper, which we do not use.`
- F4h (start of Section 17) old: `none of these carries a marker, but, as in Section~\ref{sec:LG}, the proofs of Lemma~\ref{lem:potential}, which gives the periodicity of $\cV$ used in Theorem~\ref{thm:stretch}, and of Lemma~\ref{lem:periodiccrit}, on which Proposition~\ref{prop:minrefl} rests, each contain one step marked \newinpaper.` → new: `none of these carries a marker.`
- F4i (start of Section 18) old: `none of these carries a marker, but, as in Sections~\ref{sec:LG} and~\ref{sec:gaplaw}, the proofs of Lemma~\ref{lem:potential} and of Lemma~\ref{lem:periodiccrit}, on which Propositions~\ref{prop:minrefl} and~\ref{prop:straddlechar} rest, each contain one step marked \newinpaper; the audit and the blind reconstruction of the thirteenth pass both checked these two steps.` → new: `none of these carries a marker; the audit and the blind reconstruction of the thirteenth pass both checked the periodicity of $\cV$ in the proof of Lemma~\ref{lem:potential} and the count of the terms in Step~2 of the proof of Lemma~\ref{lem:periodiccrit} (\S\ref{subsec:verification}).`

The tenth-pass history sentence in §1.13 ("The count of the terms … were added in writing this version") stays as it is: it is accurate history.
After F4, `\newinpaper` occurs 17 times (23 before).

## Optional suggestions
- In Remark 18.13, "let $\nu_k$ be $P_k$-periodic $k$-reflectionless measures" uses k both as an index and as the kernel. A different index (j) would read better.
- In Step 4 of Theorem 18.2, $X_\nu^\pm(p)-X_\nu(p)$ is written before Lemma 18.1 is invoked. Adding "(finite by Lemma~\ref{lem:straddleall})" would make that explicit.
- In the last paragraph of Proposition 18.5, "$w_1,\dots,w_{n_k}$" means the weights $w_j$ with $j\le n_k$ in the list, which may be finite.
- The arXiv API was not reachable from here, so the arXiv numbers were not rechecked (Crossref was).

## Checks performed
**(a) Section 18, line by line, against the record.**
- *Lemma 18.1.* G is dense by Proposition straddlechar. The one-sided choices give the lsc bounds for Λ^±. Fatou applies without finiteness.
- *Theorem 18.2, Step 1.* z₁ ∈ [0,1], and convexity on the closed interval [0,1].
- *Step 2.* The q_xy are monotone; monotone convergence applies to q(1) − q(s) on a finite measure space; D⁺ ∈ [−∞,∞). f′(0) = −F
  for x ≠ y, with the sign for x<y by oddness. F is bounded below.
- *Step 3.* Both sign cases re-derived. F = 0 at distances 0 and ½.
- *Step 4.* T₁(r) − T₁(l) = μ((l,r)) + j⁻(r) + j⁺(l) holds identically and uses the values of T₁ at its jumps (no normalization).
  j⁺ pairs with left endpoints (Λ⁺ = [l,r)), and the coefficient of a jump at p is j⁻X⁻(p) + j⁺X⁺(p). This also covers atoms of ν at
  jumps of T₁, partial jumps (j⁻ and j⁺ both positive), and singular continuous μ_c. Total mass μ_c(𝕋) + Σμ({p}) = 1.
- *Step 5.* The signs are correct. (b) follows from Proposition minrefl with ν⋆ = ν ≠ 0.
- *Paragraph after Theorem 18.2.* The F2 wording matches the record. Theorem ND's hypotheses are (★) and (ν⋆)_na ≠ 0.
- *Lemma 18.3.* Strict midpoint convexity, then the Fubini step, then periodicity; T(a) = a + c at atoms.
- *Proposition 18.5.* The hypotheses of Lemma discreteapprox hold for finite or empty atom lists. No merging gives the exact weight
  at T_n(p_j). ν⋆^(n) ≠ 0. max μ(I_{n,i}) → 0. See F1.
- *Theorem 18.7.* Corollary DG is normalized by M_n ≤ M. PLG(4M/(2κ_β²)) = PLG(2M/κ_β²). Lemma PLGlimit applies along a subsequence
  and is translation invariant. Lemma PLG and the Lebesgue decomposition give the rest.
- *Paragraph after Theorem 18.7.* It reproduces exactly the conclusions and constants of Theorem NSfalse, using Lemma rearr(a) and
  Theorem ND(iii).
- *Theorem 18.8(a).* Particle choice: exact weight at atoms, diagonal choice otherwise. The identity Σ(c_l + c_{l+1}) = c_i + c_j + 2ν′_k((y_k,y′_k))
  holds. Vague lower semicontinuity on (t+s, t′−s) gives the limit.
- *Theorem 18.8(b), (c).* g_a ≤ κ_β² < 1; disjointness on 𝕋.
- *Remark 18.9(a).* t < t′, and ν_na(J) = ν_na((t,t′)); outer regularity gives the bound.
- *Corollary 18.10.* Scaling of PLG, density, gaps and (H1) (k is homogeneous of degree −β).
- *Corollary 18.11.* ⟨Ov,e_d⟩ = ⟨v,n⟩, and O⁻¹ maps ℝ^{d−1}×{a} onto {⟨x,n⟩ = a} with density ρ(⟨x,n⟩) (F3 of the record).
- *Corollary 18.12 and Remark 18.13.* P_k ≥ 1 covers r ≤ 1. Implication only; no reflectionlessness of the limit is claimed.
- *Remark 18.4 and Remark 18.6.* Both agree with the blind's (2.2)–(2.5) and its §5.

**(b) Markers.**
- Two-pass items are unmarked: Lemma 18.1, Theorem 18.2, Lemma 18.3, Proposition 18.5, Theorems 18.7 and 18.8, Corollaries 18.10–18.12.
- † marks the single-pass items listed in the coordinator's verdict: Remark 18.9(a) (density M/(2κ_β²)), 18.9(b) (2κ_β²), Remark 18.6
  (whole sequence), Remark 18.13 (§5.4), and Remarks 18.4 and 18.6 (the blind's routes).
- Remark straddlebounds: (a), first statement, unmarked with its history; † on the derived bounds and on (b).
- Remark notmin: "fails for a given reference measure", and the converse with the image measure. Consistent with Theorem 18.2.
- Remark gaplawopen: rewritten, with the three questions answered for periodic measures only.
- Lemma unique: keeps †; Fubini step written out; the pointer to Lemma 18.3 is correct.
- The extension after Theorem NSfalse now rests on Theorem 18.7. The † on Lemma unique is used only for "translates".
- The ‡ decision is F4.

**(c) Consistency.**
- The abstract, §1 (summary, after Theorem S, §1.9), §§1.10–1.14 and Section 19 state (H1-loc) and the singular question as settled for
  periodic measures and open for non-periodic ones. N060 stays partial: the full description remains open, "also for product measures".
- The (LG) paragraph is right: multiple κ_β²/2 with ν([0,1)) = 2 = M⋆.
- "ρ is bounded" after Theorem slabs and in §19.3 holds by Theorem 18.7.
- No stale sentence found other than F2.

**(d) References.**
- Crossref confirms authors, title, journal, volume, issue, pages and DOI for [CCELM] (online 2008-11-12; the volume-194 issue is
  2009), [CCH] (Philos. Trans. R. Soc. A 372 (2014), no. 2028, 20130399), [CFP] (Adv. Math. 231 (2012), no. 1, 306–327) and [Mc]
  (Adv. Math. 128 (1997), no. 1, 153–179).
- [Mc], [CCH, Remark 3.4] and [CFP] were cited the same way in v10. Only [CCELM] is new. The paper cites it only for the
  abstract-level claim.

**(e) Formalities.**
- Title, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor` and the single acknowledgment sentence are unchanged (no diff hunk touches them). `pdfinfo` Author: Curated by Paata Ivanisvili.
- There are 29 links, all to `https://doi.org/`. No other URL, no e-mail address, and no company or model name outside the acknowledgment.

**(f) Build.**
- Fresh `/tmp/refl_v11_audit1_101820`, four passes of `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex
  -interaction=nonstopmode -halt-on-error main.tex`, one core.
- All passes exit 0. Passes 3 and 4 have 0 errors, 0 LaTeX warnings, 0 overfull/underfull boxes and 0 undefined references. Pass 1's
  one overfull box comes from the unresolved references and is gone from pass 2 on.
- No `??` in `pdftotext`. 121 pp. `main.pdf` md5 1080f5e61fb678cc0b072bd883c96139, byte-identical to the committed PDF.

## Confirmation of revision 1

Revision 1: commit 3ef54062, `main.tex` md5 b126f465c2824a2386b1d59112704d2e, `main.pdf` md5 9456fe727c15f655b504576b1f60c050, 121 pp. Both md5s match the
committed files. I read the new top section of `STATUS.md` and `git diff 1219e8c5 3ef54062 -- main.tex` (9 hunks, 13 replacements). The other
auditor's report was not opened. Scratch: `code_audit1_v11/rev1_word.diff`, `rev1_changes.txt`, `build_log_rev1.txt`.

**Verdict: PASS.**

**(a) My required fixes.** Checked by running my `fixes.py` strings against both versions: each old string occurs once in 1219e8c5 and zero times in 3ef54062.
- F1, F2, F3, F4d, F4g and F4h are applied verbatim; each new string occurs once.
  - F4h's "none of these carries a marker." occurs twice. That is intended: the new end of the Section 18 sentence is the same phrase.
- F4a and F4b have the same effect as mine. `continuously differentiable on $(-1,1)$. The derivative` and
  `=G(y)-G(x)$. If $|m|\ge N+R_1$` each occur once, with no double spaces.
- F4c, F4e, F4f and F4i are replaced equivalently by the other auditor's wording (checked under (b)).
- `\newinpaper` now occurs 18 times (23 before). Six were removed: the two ‡ marks, and the mentions in the §1.13 audit-M sentence
  and at the starts of Sections 16, 17 and 18. The new legend sentence adds one; the rewritten history sentence keeps one.

**(b) The 13 changes introduce no error and no overclaim.**
- *§1.13, audit M* ("it checked the two steps … that were added in writing the eighth version"). True: `audit_hostile_M.md`
  re-checks both steps. The paper's own version-8 paragraph lists exactly these two additions to the two proofs.
- *Blind's files* ("the statements and the description of its role"). Matches the blind's file list (`ROLES.md` and
  `blind_statements_M.md`). The extract of `constructor_K.md` it read is part of the eleventh-pass write-up, which is in the list.
- *F4d.* Accurate: in the tenth version the two steps were marked.
- *Marker history sentence.* Accurate: the marks were in versions 8 to 10, and both checks of the thirteenth pass checked both steps
  (for the term count the blind checked the vanishing part, which I accepted in my audit).
- *New legend sentence.* I tested it against every later-check case recorded in §1.13 and found no conflict:
  - Remark straddlebounds(a), first statement: both checks of pass 13 checked it, and it is unmarked.
  - The two steps: both checks of pass 13 checked them, and they are unmarked.
  - The transcription of the proof of Lemma unique was ‡; the audit of pass 13 checked it. Its ‡ is gone and the statement keeps †,
    which matches "carries the qualification † instead".
  - Lemma unique for a general ν⋆ keeps †. Correct: only the audit of pass 13 checked it; the blind proved only the case ν⋆ = ν.
  - Theorem discreteunique keeps †. Correct: the "existence and uniqueness without the marked Theorem discreteunique" of pass 12 does
    not cover its real-analyticity statement.
  - No other remaining ‡ (§1, Sections 11–15, after Theorem NSfalse, Remark notmin, the proof of Theorem slabs) has a later check recorded in §1.13.
- *Section 16 and 17 starts.* Correct. *Section 18 start* ("none of these carries a marker."): now true.
- *F1–F3* are as audited.
- No stale reference to the removed marks remains (no "steps marked", "keep their markers", "contain one step").
- Title, author line, `pdfauthor`, the acknowledgment sentence and the links are not touched; all links are still doi.org.

**(c) Build.**
- Fresh `/tmp/refl_v11r1_audit1_104100`, four passes of `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex
  -interaction=nonstopmode -halt-on-error main.tex`, one core.
- All passes exit 0. Passes 3 and 4 have 0 errors, 0 warnings, 0 overfull/underfull boxes and 0 undefined references. Pass 1's
  overfull box and pass 2's rerun warning are the usual unresolved-reference effects.
- No `??` in `pdftotext`. 121 pp. `pdfinfo` Author: Curated by Paata Ivanisvili.
- `main.pdf` md5 9456fe727c15f655b504576b1f60c050, byte-identical to the committed PDF.
