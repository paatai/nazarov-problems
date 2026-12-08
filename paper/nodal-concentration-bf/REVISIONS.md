# Revision 1 — paper/nodal-concentration-bf

- Audited draft: commit 66f34a7; `main.tex` md5 2386e815ca4bb25d8eefd7e793c85f60, `main.pdf` md5
  691c5282280bad2b0f6436494ba4b394 (15 pp.).
- Audits: `AUDIT_paper_1.md` (md5 fc64bb2a1e4b94fec99de9d1ee1ad6b5), PASS WITH FIXES, required R1–R4, optional O1–O7;
  `AUDIT_paper_2.md` (md5 8796bcdb580190058835dd055aa2b7da), PASS WITH FIXES, Required fixes 1–4, optional suggestions 1–5.
  Neither audit found a mathematical error or gap.
- Revised version: `main.tex` md5 9ede8b96cc6fcb7e975ad9abe65bcd42, `main.pdf` md5 d4c7d2e15d676fcd7b5b940cf0d77aaa; 15 pp.
- Build: `main.tex` copied to the scratch directory `/tmp/nbf_rev1_lYQd`, pdflatex run four times; final log clean (no
  warnings, no undefined references, no overfull or underfull boxes; `rerunfilecheck`: `main.out` unchanged); only `main.pdf`
  copied back. No auxiliary files in the paper directory.
- Word diff against commit 66f34a7 (`git diff --no-index --word-diff`): 13 lines changed (48, 70, 155, 162, 165, 184, 279,
  326, 472, 540, 546, 563, 605); every changed word belongs to one of items 1–15 below, and nothing else changed. All edits
  stay within lines, so the line numbers are the same in the audited draft and in the revision.
- No statement, proof or constant was changed.

## Required fixes (all applied with the auditors' exact texts)

**1. Abstract, line 48 — audit 2, Required fix 1.**
- Old: `We show that it would follow from a bound on joint exponential moments of the numbers of components in unit boxes, which we state as an open problem (Lemma~U),`
- New: `We show that for the Bargmann--Fock field it would follow from a bound on joint exponential moments of the numbers of components in unit boxes and of zeros on their edges, which we state as an open problem (Lemma~U),`

**2. §1.4 "Known results and credit", line 155 — audit 1 R1 = audit 2 Required fix 2** (identical texts; applied once).
- Old: `They note that for the Bargmann--Fock field the concentration inequality ``is not known (neither from below nor from above)''.`
- New: `They note that for the Kostlan polynomials, whose local limit is the Bargmann--Fock field, the analogue of the concentration inequality of \cite{NS09} ``is not known (neither from below nor from above)''.`

**3. §1.5 "Scope", line 162 — audit 2, Required fix 3.**
- Old: `It proves the lower tail (L) at the optimal speed for the planar fields $q*W$ with (W1)--(W3), including the Bargmann--Fock field.`
- New: `It proves the lower tail (L) at speed $R^2$ for the planar fields $q*W$ with (W1)--(W3), including the Bargmann--Fock field, for which this speed is optimal (Proposition~\ref{prop:optimal}).`

**4. §8 "Open problems", item (2), line 546 — audit 1 R2, verbatim.**
- Old: `is not addressed here; even the lower tail is open.`
- New: `is not addressed here; even the lower tail at this rate is open (for Kostlan's ensemble, Beliaev, Muirhead and Rivera \cite{BMR20} prove the lower-tail bound $c_1e^{-c_2n^{m/(m+2)}}$ for super-additive topological counts, among them the number of nodal components).`
- Audit 2's Required fix 4 corrects the same sentence with a different text
  (`... Beliaev, Muirhead and Rivera \cite[Corollary~2.18]{BMR20} prove the lower-tail bound $c_1e^{-c_2n^{m/(m+2)}}$).`).
  Audit 1's text is used instead because it does not depend on a corollary number (2.18 is the arXiv numbering, and audit 2
  itself suggests dropping it if the published numbering cannot be confirmed) and because it states the scope of the BMR20
  bound precisely (super-additive topological counts, among them the number of nodal components). Both texts make the same
  correction: the lower tail is open only at the natural rate, and BMR20 is credited. Checked against BMR20 (arXiv TeX,
  Corollary "Lower concentration for topological counts of the Kostlan ensemble" and the sentence after it): the bound is
  c₁e^{−c₂n^{d/(d+2)}} on 𝕊^d, and it applies to the number of components of {f_n = 0}.

**5. §1.6 "Organization", line 165 — audit 1 R3(a).**
- Old: `Section~\ref{sec:upper} proves Proposition~\ref{prop:necessary} and Theorem~\ref{thm:upper} and discusses Lemma~U.`
- New: `Section~\ref{sec:upper} proves Proposition~\ref{prop:necessary} and Theorem~\ref{thm:upper} (conditional on Lemma~U) and discusses Lemma~U.`

**6. §7.2 heading, line 472 — audit 1 R3(b).**
- Old: `\subsection{Proof of Theorem~\ref{thm:upper}}`
- New: `\subsection{Proof of Theorem~\ref{thm:upper} (conditional on Lemma~U)}`

**7. Proof of Lemma 2.1, line 184 — audit 1 R4 (primary text; the alternative text was not used).**
- Old: `and Kolmogorov's theorem \cite[Appendix~A.9]{NS16} gives continuous versions of the $Z_\alpha$.`
- New: `and the Kolmogorov--Chentsov continuity theorem gives continuous versions of the $Z_\alpha$.`

## Optional suggestions applied
These are pure wording or citation precision; none adds an argument or changes a statement, proof or constant. The
auditors' texts are used verbatim except in item 15.

**8. §1.4, line 155 — audit 1 O1 (hypotheses of RV19 Theorem 1.4).**
- Old: `Rivera and Vanneuville \cite[Theorem~1.4]{RV19} proved, for normalized non-degenerate planar fields with $|\kappa(x)|\le Ce^{-c|x|^2}$`
- New: `Rivera and Vanneuville \cite[Theorem~1.4]{RV19} proved, for normalized non-degenerate planar fields with $\kappa\in C^8$ that satisfy the spectral conditions of \cite{NS16} and $|\kappa(x)|\le Ce^{-c|x|^2}$`
- Checked against the RV19 arXiv TeX: Theorem 1.4 assumes the NS16 spectral conditions (their Condition 1.10) and
  Condition 1.11 (κ ∈ C⁸ and ∂^βκ → 0 at infinity for |β| ≤ 2). The text, applied verbatim, does not spell out the
  derivative-decay part of Condition 1.11 (neither did the old text); the Bargmann–Fock field satisfies all of these
  conditions.

**9. §1.4, line 155 — audit 1 O1 (BMR20 Corollary 1.6).**
- Old: `proved, for super-additive topological counts in $\R^d$, the bound`
- New: `proved, for super-additive topological counts in $\R^d$ that satisfy a law of large numbers, the bound`
- Checked: BMR20 Corollary 1.6 assumes a law of large numbers with limiting constant c_N > 0.

**10. §1.4, line 155 — audit 1 O1 (McAuley).**
- Old: `McAuley \cite{McA26} proved two-sided bounds`
- New: `McAuley \cite{McA26} proved, for covariances decaying faster than every power, two-sided bounds`
- Checked: his Corollary "Superpolynomial concentration" assumes the polynomial covariance decay assumption for all β > d.

**11. §1.1, line 70, after the quotation — audit 1 O6.**
- Old: `... and Theorem~1 is the law of large numbers quoted above. We read the question as follows.`
- New: `... and Theorem~1 is the law of large numbers quoted above. References in the quotation are given in our numbering; for Rozenshein the source cites his Master's thesis of the same title (Tel Aviv University, 2015), whose results are published in \cite{Roz17}. We read the question as follows.`
- Checked: NS16 arXiv v1, reference [YR] (`data/src/P100/main.tex` lines 3997–3999): Y. Rozenshein, *The Number of Nodal
  Components of Arithmetic Random Waves*, Master Thesis, Tel Aviv University, May 2015.

**12. Proof of Lemma 2.6(a), line 279 — audit 1 O3 = audit 2 optional suggestion 3** (applied once).
- Old: `\cite[\S4.1]{Sch14}`
- New: `\cite[\S4.2]{Sch14}`
- In the 2nd edition (the one in the bibliography), §4.2 is "Steiner formula and support measures".

**13. Paragraph after Corollary 3.2, line 326 — audit 1 O4.**
- Old: `the events that involve them are measurable by Corollary~\ref{cor:count}(d), because`
- New: `the events that involve them are measurable by the proof of Corollary~\ref{cor:count}(d), with $\Omega'$ replaced by the event below, because`

**14. §7.3, last sentence, line 540 — audit 2 optional suggestion 4.**
- Old: `For fields that are only finitely smooth, Lemma~U may fail, and with it the upper tail at speed $R^2$.`
- New: `For fields that are only finitely smooth, Lemma~U may fail; we do not know whether the upper tail at speed $R^2$ holds for them.`
- Audit 1's O5 addresses the same sentence; see the declined list.

**15. Bibliography, BMR20 (line 563) and RV19 (line 605) — audit 1 O7, adapted.**
- BMR20, old: `... Ann. Probab. \textbf{48} (2020), no.~6, 2845--2893; arXiv:1811.08169.`
  New: `... Ann. Probab. \textbf{48} (2020), no.~6, 2845--2893; arXiv:1811.08169. Corollaries are cited with the numbering of the arXiv version.`
- RV19, old: `... \textbf{55} (2019), no.~3, 1679--1711; arXiv:1711.05009.`
  New: `... \textbf{55} (2019), no.~3, 1679--1711; arXiv:1711.05009. Theorems are cited with the numbering of the arXiv version.`
- The suggested sentence was "Theorems and corollaries are cited with the numbering of the arXiv version". It is adapted to
  the kind of item actually cited from each paper (RV19: Theorem 1.4; BMR20: Corollary 1.6), in the form already used for
  NS09 ("Claims are cited ...") and NS16.

## Declined suggestions
- **Audit 1 O2** (Lemma 2.6(a): add "since $d$ is concave on $K$, so that $\{d=u\}$ is contained in the boundary of the convex
  set $\{d\ge u\}$"): adds an argument to a proof. Both audits found the existing sketch correct.
- **Audit 1 O5** (§7.3, last sentence: "for finite-range fields whose one-box count has no exponential moment,
  Proposition~\ref{prop:necessary} shows that the upper tail at speed $R^2$ fails as well"): adds a claim (a consequence of
  Proposition 1.3). The same sentence is fixed by audit 2's pure-wording text (item 14).
- **Audit 1 R4, alternative text** (keep the NS16 App. A.9 citation and add the C^{1,1} remark): not used; the primary text
  of R4 is applied (item 7), as instructed.
- **Audit 2 optional suggestion 1** (change the title to "... at speed $R^2$", or add a sentence to §1.3 with a label on
  Remark 6.1): the title is the one suggested in the task, and changing it would change the paper's identity and metadata;
  the alternative adds a statement. The scope of the optimality is now stated precisely in the abstract, Proposition 1.2,
  §1.3 and §1.5 (item 3).
- **Audit 2 optional suggestion 2** (Kolmogorov–Chentsov "(see also \cite[Appendix~A.9]{NS16})"): superseded by R4's
  primary text (item 7), which the task prescribes.
- **Audit 2 optional suggestion 5** (Corollary 3.2(d): a half-sentence on completing the probability space): would change
  the statement or the proof of Corollary 3.2(d). The σ-algebras 𝓕(V) are already defined as completed (§2.2), and both
  audits found (d) correct as used.
