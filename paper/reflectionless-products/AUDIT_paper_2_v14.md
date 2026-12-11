# Paper audit 2, version 14 — reflectionless-products (N060)

Auditor: paper auditor 2 (v14). Audited: commit c7441e3a, `main.tex` md5 6f55c0d7f44a7d14016f5bf877cf6e06 (4602 lines), `main.pdf` md5
8b433b0077a1686852a947dbe9928ebe (143 pp.). Compared with v13 FINAL (27996dac) via `git diff 27996dac c7441e3a -- main.tex` (163+/18−).
Record read: `targets/ROLES.md` (md5 75d172d3…), STATUS v14 section, `constructor_P.md` (f4a811a5…), `audit_hostile_P.md` (aa8a79af…),
`blind_reconstruction_P.md` (ba86921a…), `AUDIT.md` sixteenth-pass entries and coordinator verdict (23616e44…). I did not open
`AUDIT_paper_1_v14.md` or the other auditor's scratch. No git write command. Scratch: `code_audit2_v14/` (build script, diff).

## Verdict: PASS WITH FIXES

There is no mathematical gap. I found two required fixes: a false equality in the last line of the proof of Corollary 21.8 (the conclusion is unchanged), and the
§1.13 description of the blind's files, which is incomplete compared with the blind's own file list. I also make one recommendation, which is not blocking.

## (a) Proofs (read as a referee)

- **Lemma 21.1 (`lem:softpush`).** (a) The derivative of `V_β*μ_eq` at t<α is Π(t), because `V_β'=−k`. P is strictly convex on [a,α]: `V_β` is convex on (−∞,0],
  and `U_Ω'=−F` is strictly increasing. P ≥ ℓ = P(α), so P′ ≥ 0 at some t₀<α would give P(α) > P(t₀) ≥ ℓ, a contradiction. δ_ε > 0 follows. (b) uses monotone
  convergence and the fact that μ_eq has no atom at α. Correct. The strict form is also the blind's R1(ii) ("P′ < 0 on [a,α)").
- **Proposition 21.2 (no stragglers).** I checked the force balance (21.3): the interactions inside I_t cancel because k is odd, and f_i ≤ c holds below b. The
  split of the pairs at α−ε/2 is correct: φ_{q_i}(q_l) = (q_l−q_i)^{−β} because q_l−q_i ≥ ε/2, and ∫φ_s dμ_eq = Π(s). The family {φ_s} is uniformly bounded and
  equi-Lipschitz, so η_n → 0 by Arzelà–Ascoli. Dividing by Σ_{I_t} c_i > 0 is legitimate (1 ∈ I_t). The integration in t gives ≤ (2ε)^{1−β}/(1−β)·μ_n([a,α−ε/2]),
  since q_l − (α−2ε) < 3ε/2. Portmanteau on a closed set gives limsup ≤ 0, a contradiction. The uniform convergence on (0,u] (squeeze through u′) is correct.
- **Lemma 21.4 (uniqueness).** The Tonelli/Fubini bounds, the near-part bound 2s^{1−β}/(1−β), the dominant 2^β(y−c)^{−β} for y ≥ c+2s, and s^{−β} ≤ 2^β(y−c)^{−β}
  on (c,c+2s) are all correct. c₀ = −R₀, the mirror identity c₀ = L₀, hence ν₀ = 0. Correct. (The letters c, c₀ clash with the constant c and with c₀ of
  Prop. 20.10. The clash is harmless because the lemma is self-contained.)
- **Proposition 21.5 (soft-edge density).** Step (i) is correct. Step (ii) reuses the first two paragraphs of the proof of the † `lem:dirichlet`, which
  do not use (H1). The hostile audit P re-read this use, and the blind proved R2 by its own decomposition from unmarked lemmas, so the absence of a marker is
  consistent with the marker rule. In (iii), ν₀ ≤ μ_eq|_O gives the left push ≤ Π(α), and f_eq is bounded near α+h, so Lemma 21.4 applies. In (iv) I re-derived
  both Poisson-kernel bounds, `2c_β h^{−1}(t−α)^σ(y−α−h)^{−σ}` and `c_β h^σ(t−α)^σ(y−α−h)^{−1−β}`. With α+3h<α′ and restricted growth they give
  f_eq ≤ C′(t−α)^{β/2}. Correct.
- **Theorem 21.6.** The choices s₂, b′, δ, b, a are correct, and u₂ < m_Ω. ε₀(h) → 0 by contradiction with Prop. 21.2 (u₃ < m_Ω). Step A: s = 0 is allowed through
  the extension Q_eq(0)=α. Step B(1): F_Ω(p_j−) = ν((x,p_j)) > 0, and the "cells on both sides" argument is the audit's F5.2. B(4): the left alternative extends
  past a because ν((−∞,a]) = 0. Step C: the bound for left empty intervals extending below a uses only mass in (a,s). r = min(x−a, b′−x). I could not re-run every
  line of the Section 19–20 proofs in the time box. Every edge-specific change I checked agrees with the record (audit §5, blind R4).
- **Corollary 21.7.** Correct. The single-atom case uses k(0) = 0; the product statement follows from Theorem A.
- **Corollary 21.8 (self-similar).** "Not a multiple of δ₀" excludes single atoms, because a self-similar atom must sit at 0. E_ν ⊂ {0}. Admissibility at 0
  (`thm:IPs`, `thm:Ts`(i)) gives κ > β. Scaling gives E(λ^{−j}B) = λ^{−j(2κ−β)}E(B). The near-diagonal blocks lie in λ^{−j}(λ^{−2},λ]², and the far blocks are separated by
  λ^{−j−1}(1−λ^{−1}). These steps are correct. **The last line is not:** E((−1,1)) = E((0,1)), and this is *strictly smaller* than E((0,1]) whenever ν({1}) > 0,
  which is possible (for example, atoms at λ^{j}). The equality must be an inequality (Fix 1). The conclusion is unaffected. The remark before the proof is
  correct: Theorem S holds without (H1), since Theorem S assumes κ > 0 and ν ≠ 0, so ν is not a multiple of δ₀.

## (b) Markers

`lem:pinned`, `lem:semidiscrete` and `prop:edgewall` lose their dagger: each has \onepass in v13 and none in v14. This is justified by the record. The coordinator's
verdict says they were "checked by the hostile audits of passes 15–16 and re-proved by blind P". The blind's file states that its †-results were "NOT used as black
boxes … prop:edgewall (re-proved, R1(i)); lem:pinned and lem:semidiscrete (re-proved in condensed form, R4 Step 2)". `rem:blindR3` (Remark 20.7) keeps its dagger.
The ‡ on the list in Remark 21.9(a) is correct, since that list was compiled in writing.

## (c) Consistency

- No present-tense sentence says that (H1-loc), or (H1) for k-reflectionless measures, is open. I scanned every sentence that contains "open", "whether",
  "can fail" or "H1-loc". The remaining ones are historical ("In the tenth version, three questions were left open…", "which was then open") or concern
  other questions.
- The scope fix is applied everywhere I looked: the abstract, §1.5, §1.9, §1.10, §1.12, Remark 21.9 and Section 22. (H1) is dropped only "as far as it assumes
  (H1) for a k-reflectionless measure". The four exceptions are listed, with t₊^{β/2−1}dt from Prop. G. Theorem S and Prop. `selfsimedge` both assume
  k-reflectionless, so dropping (H1) from them is legitimate. The sentence "Lemma pointwise applies to every k-reflectionless measure" covers only the forward
  direction, and the converse is exception (b).
- Nothing overclaims: N060 stays partial ("the full description … remains open", abstract and Section 22).
- §1.13 "Results added in version 14" agrees with AUDIT.md: no fatal error, valid with fixes, the scope fix, F5.2, Step B resting on Lemmas 20.4–20.5, and the
  blind's five statements, all proved. It is right that the blind proved Lemma 21.1(a) along the way (R1(ii)) and proved Lemma 21.4 under a weaker hypothesis.
  **However,** it does not match the blind's file list in two respects. The blind's "Files read" includes `targets/ROLES.md` (its role description), which every
  earlier §1.13 paragraph lists. The blind also states that it did *not* open `constructor_N/O.md` or `blind_reconstruction_N/O.md` ("allowed, not needed"),
  and the v12 and v13 paragraphs record exactly this kind of statement. See Fix 2.
- The §1.5 paragraph after Theorem S is stale but not false (Recommendation R1).

## (d) Formalities

The title, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor`, and the acknowledgment sentence (it occurs once) are byte-identical to v13. `pdfinfo`
gives Author "Curated by Paata Ivanisvili". There are no URLs except doi.org and no e-mail addresses. Company and product names appear only in the acknowledgment
line (4479).

## (e) Build

Build directory: fresh `/tmp/refl_v14_audit2_2464975_1797000155/`. I ran four passes of `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex
-interaction=nonstopmode -halt-on-error main.tex`, and all four exited with status 0. The final log has 0 errors and 0 warnings (the only match is the package
name `infwarerr`). It has 0 undefined and 0 multiply defined references, 0 Overfull and 0 Underfull boxes, and `rerunfilecheck` reports that `main.out` is
unchanged. `pdftotext` shows no `??`. The PDF has 143 pages. **The PDF md5 is 8b433b0077a1686852a947dbe9928ebe, identical to the committed `main.pdf`.**

## Required fixes (each old string occurs exactly once in `main.tex`; checked)

**Fix 1** (proof of Corollary 21.8, last line).
old: `So $E((-1,1))=E((0,1])<\infty$.`
new: `So $E((-1,1))\le E((0,1])<\infty$.`

**Fix 2** (§1.13, "Results added in version 14", the blind's files).
old: `the write-ups and the blind reconstructions of the fourteenth and fifteenth passes, and the statements. It did not see the write-up of the sixteenth pass`
new: `the write-ups and the blind reconstructions of the fourteenth and fifteenth passes, the statements and the description of its role; it reports that it did not need, and did not open, the write-ups and the blind reconstructions of the earlier passes. It did not see the write-up of the sixteenth pass`

## Recommendation (not required)

**R1** (§1.5, after Theorem S). The paragraph still says "it does not cover, for κ≥β, restrictions with a density comparable to |t−t₀|^{−γ}…" and "For κ≥β,
(H1) can be replaced by the hypothesis that the atoms … accumulate only at 0". This is true of Theorem S as stated, but it is superseded by Corollary 21.8. One
sentence fixes it (the old string occurs once).
old: `\onepass\ For $\kappa\ge\beta$, \eqref{eq:H1} can be replaced by the hypothesis that the atoms of $\nu$ accumulate only at $0$`
new: `By Corollary~\ref{cor:selfsimH1}, Theorem~\ref{thm:S} holds without \eqref{eq:H1} for every $\kappa$, so the self-similar measures that it does not cover, as described above, are not $k$-reflectionless. \onepass\ For $\kappa\ge\beta$, \eqref{eq:H1} can be replaced by the hypothesis that the atoms of $\nu$ accumulate only at $0$`

## Confirmation of revision 1

**PASS.** Checked 2026-12-11 14:55 UTC. Commit b5229a82: `main.tex` md5 49d68b493ea3774895ab0252c0a82914, `main.pdf` md5 66a89c0da370f3e2b39c786e0eef054b,
143 pages. I did not open the other auditor's report. No git write command.

- **The five changes.** `git diff c7441e3a b5229a82 -- main.tex` has exactly four hunks with five changes and nothing else. Each new string occurs exactly once
  in `main.tex`.
  - Fix 1 (proof of Corollary 21.8, `E((-1,1))\le E((0,1])`) is verbatim, and the old equality is gone.
  - Fix 2 (§1.13, the blind's files) is verbatim.
  - R1 (Corollary 21.7): `\onepass` now precedes the sentence on product measures.
  - R2 (§1.13): "…confirmed by both checks, except the statement on product measures in Corollary~\ref{cor:H1all}, which the reconstruction was not given and
    which was checked by the audit only."
  - R3 (§1.10): "…satisfies \eqref{eq:H1}, and, \onepass\ by Theorem~\ref{thm:A}, so does the second factor…".
  - The optional §1.5 sentence was not adopted, which is acceptable because it was not required.
- **The marker in R1–R3 agrees with the record.** `constructor_P.md` (l. 225) and `audit_hostile_P.md` (l. 210) state the product consequence by Theorem A,
  while `blind_statements_P.md` never mentions product measures or Theorem A. So the product statement was checked by the audit only, and `\onepass` is correct
  under the Markers rule.
- **The other mentions of the product consequence are consistent.** The abstract carries no markers, as in every version. The sentence after Corollary 20.9
  (l. 4155) keeps its `\newinpaper`. The title, author line, `pdfauthor` and acknowledgment are untouched, since the diff has no other hunks.
- **Clean build.** I built in a fresh `/tmp/refl_v14r1_audit2_1797000871/` from `git show b5229a82:…/main.tex`, with four passes of
  `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`. All four passes exited with status 0.
  The log has 0 errors and 0 warnings (the only match is `infwarerr`), 0 undefined and 0 multiply defined references, and 0 Overfull and 0 Underfull boxes.
  `pdftotext` shows no `??`, and `pdfinfo` gives Author "Curated by Paata Ivanisvili" and 143 pages. **The PDF md5 is 66a89c0da370f3e2b39c786e0eef054b,
  identical to the committed `main.pdf`.**
