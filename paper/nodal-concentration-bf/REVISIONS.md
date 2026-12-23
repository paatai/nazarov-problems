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

## Version 1.1 (20:49 PT, 22 December 2026): three questions of the paper have been answered since, and one claim of novelty was too broad

1. Abstract.
   - Old: `The upper tail remains open. We show that for the Bargmann--Fock field it would follow from a bound on joint exponential moments of the numbers of components in unit boxes and of zeros on their edges, which we state as an open problem (Lemma~U), and that for finite-range fields an exponential tail of the count in a single box is necessary.`
   - New: `We show that for the Bargmann--Fock field the upper tail at the same speed follows from a bound on joint exponential moments of the numbers of components in unit boxes and of zeros on their edges (Lemma~U), which is proved in a later paper, and that for finite-range fields an exponential tail of the count in a single box is necessary.`
2. Abstract, last sentence.
   - Old: `We do not address the second part of the question, which concerns ensembles on compact manifolds that do not consist of eigenfunctions, such as Kostlan's ensemble.`
   - New: `The second part of the question, which concerns ensembles on compact manifolds such as Kostlan's, is treated in later papers.`
3. Section 1.4, credit.
   - Old: `As far as we can tell, Theorem~\ref{thm:lower} is new. Its probabilistic scheme`
   - New: `As far as we can tell, Theorem~\ref{thm:lower} is new if the covariance is not compactly supported; for compactly supported covariances it follows from the block argument of \cite{RV19,BMR20}, run at a fixed scale. (Added on 22 December 2026: the theorem also follows from the lower-deviation half of the argument of \cite{NS09}, that is, from Gaussian isoperimetry; see \cite[item~(16)]{N095}.) Its probabilistic scheme`
4. Section 1.5.
   - Old: `The upper tail (U) remains open for every planar field that is not an eigenfunction field: Theorem~\ref{thm:upper} is \emph{conditional} on Lemma~U (Problem~\ref{prob:U}), which we cannot prove, and`
   - New: `When this paper was written, the upper tail (U) was open for every planar field that is not an eigenfunction field: Theorem~\ref{thm:upper} is \emph{conditional} on Lemma~U (Problem~\ref{prob:U}), which we do not prove here, and`
5. Section 1.5, end.
   - Old: `or long-range fields, and the constant $c(\eps)$ in Theorem~\ref{thm:lower} is not explicit.`
   - New: `or long-range fields, and the constant $c(\eps)$ in Theorem~\ref{thm:lower} is not explicit. (Added on 22 December 2026: the upper tail and part (b) have been settled since for the main examples, in every dimension; see Section~\ref{sec:open}.)`
6. Section 7.3.
   - Old: `By Proposition~\ref{prop:necessary}, exponential moments of the local count cannot be avoided for finite-range fields; for the Bargmann--Fock field, which is real-analytic, it is natural to expect that both statements hold. For the edges one may try Jensen's formula for the entire functions $\zeta\mapsto F(c+\zeta\tau)$ along the edges, the Borell--TIS inequality for the complexified field, and bounds on the joint density of the values of $F$ at separated points. For the components inside unit boxes we do not know a proof; a natural missing deterministic ingredient would be a bound of the form $N(u;\operatorname{int}U)\le C(1+\log(M_2(u)/\sup_U|u|))^\kappa$ for functions $u$ that extend holomorphically to a complex neighbourhood of size $2$ of $U=[0,1]^2$, where $M_2(u)$ is the supremum of the extension, combined with a joint small-ball estimate for $\sup_{U_i}|F|$ over separated boxes. We have not proved either ingredient, and nothing in this paper depends on them. For fields that are only finitely smooth, Lemma~U may fail; we do not know whether the upper tail at speed $R^2$ holds for them.`
   - New: `By Proposition~\ref{prop:necessary}, exponential moments of the local count cannot be avoided for finite-range fields. We did not know a proof of Lemma~U when this paper was written. It is now proved in \cite[Theorem~1.6]{Iva26b}. For the upper tail of fields that are only finitely smooth see Section~\ref{sec:open}(1).`
7. Section 8, items (1)-(3).
   - Old: `\item[(1)] \emph{The upper tail.} Prove (U) at speed $R^2$ for the Bargmann--Fock field, for instance by proving Lemma~U (Problem~\ref{prob:U}); by Theorem~\ref{thm:upper} this would complete part (a) of the question for this field. For which fields $q*W$ does (U) hold at speed $R^2$? By Proposition~\ref{prop:necessary}, for finite-range fields an exponential tail of the count in a unit box is necessary.
\item[(2)] \emph{Part (b) of the question.} Exponential concentration for ensembles on compact manifolds that do not consist of eigenfunctions, such as Kostlan's ensemble of degree $n$ on $\mathbb S^m$ (where the natural rate is $e^{-cn^{m/2}}$) or the trigonometric ensemble on the torus, is not addressed here; even the lower tail at this rate is open (for Kostlan's ensemble, Beliaev, Muirhead and Rivera \cite{BMR20} prove the lower-tail bound $c_1e^{-c_2n^{m/(m+2)}}$ for super-additive topological counts, among them the number of nodal components). The white-noise representation with a finite-range truncation used in Section~\ref{sec:lower} is not available for these ensembles in the same form.
\item[(3)] \emph{Higher dimensions and other levels.} We expect that the proof of Theorem~\ref{thm:lower} extends to stationary fields $q*W$ on $\R^m$ with enough derivatives of $q$ in $L^2$ and $|q(x)|\le A(1+|x|)^{-\beta}$, $\beta>m$, giving speed $R^m$, and to components of level sets $\{F=t\}$ for which a law of large numbers is available; we have not written out these extensions.`
   - New: `\item[(1)] \emph{The upper tail.} For which stationary fields does (U) hold, at the speed $R^m$ in dimension $m$? When this paper was written, this was open for every planar field that is not an eigenfunction field. \emph{Added on 22 December 2026:} (U) holds for the Bargmann--Fock field and for other analytic fields, in every dimension $m\ge2$ and at every level (\cite[Theorem~1.1]{Iva26b} for $m=2$, \cite[Theorem~1.1]{Iva26d} for all $m$). It also holds if the spectral density is bounded and comparable to $|\xi|^{-2s}$ at infinity with $s>\frac m2+2$; some of these fields have finite range \cite[item~(29)]{N095}.
\item[(2)] \emph{Part (b) of the question} concerns ensembles on compact manifolds that do not consist of eigenfunctions, such as Kostlan's ensemble of degree $n$ on $\mathbb S^m$, where the natural rate is $e^{-cn^{m/2}}$. It is not addressed here. When this paper was written, even the lower tail at this rate was open; Beliaev, Muirhead and Rivera \cite{BMR20} proved the lower-tail bound $c_1e^{-c_2n^{m/(m+2)}}$. \emph{Added on 22 December 2026:} exponential concentration at the natural rate, in both directions and for all $m\ge2$, holds for Kostlan's ensemble, for random trigonometric polynomials on the torus and for band-limited functions on the round sphere (\cite{Iva26c} for $m=2$, \cite[Theorem~1.2]{Iva26d} for all $m$).
\item[(3)] \emph{Higher dimensions and other levels.} The proof of Theorem~\ref{thm:lower} extends to $\R^m$, $m\ge2$, with the speed $R^m$, and to the components of $\{F=t\}$ for every $t\in\R$, if $q\not\equiv0$ is of class $C^3$, its derivatives up to order three are in $L^2$ and $|q(x)|\le A(1+|x|)^{-\beta}$ with $\beta>m$ \cite[item~(11)]{N095}.`
8. References.
   - Old: `\bibitem[Iva26b]{Iva26b}
Curated by Paata Ivanisvili, \emph{Exponential concentration of the number of nodal components of planar Gaussian fields}, companion paper, 2026.`
   - New: `\bibitem[Iva26b]{Iva26b}
Curated by Paata Ivanisvili, \emph{Exponential concentration of the number of nodal components of planar Gaussian fields}, companion paper, 2026.

\bibitem[Iva26c]{Iva26c}
Curated by Paata Ivanisvili, \emph{Exponential concentration of the number of nodal components for Kostlan's ensemble and for band-limited ensembles}, companion paper, 2026.

\bibitem[Iva26d]{Iva26d}
Curated by Paata Ivanisvili, \emph{The upper tail of the number of nodal components of analytic Gaussian fields in every dimension}, companion paper, 2026.`
9. References.
   - Old: `\bibitem[NS09]{NS09}`
   - New: `\bibitem[N095]{N095}
Curated by Paata Ivanisvili, \emph{Exponential concentration of the number of nodal components}, problem sheet N095 of a collection of open problems found in the papers of F.~Nazarov, 2026.

\bibitem[NS09]{NS09}`
10. First page, version line.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 1.1, 22 December 2026}`

No theorem, proof or number of a statement changed.

md5: `main.tex` 094ffdf8b0c0621ed9de67e99f02ee57, `main.pdf` 1278d83da51339a1485bd93719e99622. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. 15 pages.
