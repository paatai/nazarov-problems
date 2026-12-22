# Revisions — paper/nodal-concentration (after paper audits 1 and 2)

Both audits: PASS WITH MINOR REVISIONS, no mathematical error. All changes below are wording, notation or citation changes; no
statement, constant or proof step changed in substance. Rebuilt with pdflatex (three passes); clean log (no errors, warnings,
overfull/underfull boxes or undefined references); auxiliary files removed. The paper now has **19 pages** (was 18; the last page
holds the final two references).

Numbering note: audit 1 calls the remark on constants "Remark 1.3"; in the paper it is Remark 1.4 (audit 2 uses 1.4).

## Required changes

| Audit | Item | Request | Done |
|---|---|---|---|
| 1 | R1 | Remark on constants, item (c): say that the prefactor depends on ε after passing from the median a_n to a | Remark 1.4(c) now uses the auditor's wording: "costs a factor 2 in ε, and the prefactor then depends on ε (non-effectively, through the unknown rate of convergence of a_n to a), as is allowed in [NS09, Theorem 1.1] (Lemma 6.3)". |
| 1 + 2 | R2 / R1 | §1.3 item (b′) and the opening of §7: C_m, c_m clash with the small-ball constant C_m (Lemma 7.6) and with c_m of Theorem 1.1 | Both places now read C^{ML}_m θ log(e/θ) n² and 3e^{−c^{ML}_m θ^{3+6/m} n}; the opening of §7 also points to Proposition 7.10. |
| 1 | R3 | Rename the exponent q in the proof of Corollary 1.3 (clash with q in (7.1)) | Renamed to p_γ throughout that proof. |
| 1 | R4 | Proof of Lemma 7.1: "half-strip" → "strip" | Done ("On the strip S_+ = {0 < Im ζ < β}"). |
| 1 | R5 | §1.3 (ii): c(ε) ≃ min(ρ², τ²) is stated in NS09 §4.4, not only §4.1 | Citation changed to [NS09, §§4.1 and 4.4]. |
| 1 | R6 | §9: make "p_* ≥ 1/2" explicitly conditional | Now: "If this heuristic is correct, then c(ε) ≲ ε^{1/2}, which would give p_* ≥ 1/2; we have not verified it." |
| 2 | R2 | Remark 1.4(a): only C′_m depends on n_m; c_m is explicit | Replaced by the auditor's wording: "The constant c_m in Theorem 1.1 is explicit in terms of C_m (Lemma 7.6) and the constants C_0, C_1, c_FK, C_B, C_J. The prefactor C′_m is not effective, because it depends on a threshold n_m that comes from the Mehler–Heine asymptotics (Lemma 7.6)." |

## Optional suggestions

| Audit | Item | Suggestion | Done |
|---|---|---|---|
| 1 | O1 | Reduce notation overload (e.g. point set in Lemma 4.2, interval centre in Lemma 7.1) | Applied: the point set of Lemma 4.2 is now Q (also in the proof of Theorem 1.2); in Lemma 7.1 the interval is J = [b − ℓ, b + ℓ] and the distance D is now d₀ (it clashed with the disks D̄(a_j, β) in the proof of Lemma 7.2, which now says "with b = φ₀ + 2jℓ and d₀ = 2\|j\|ℓ"); the dummy inequality "cosh a − cos b ≤ 2e^{\|a\|}" is written as cosh(πx/β) − cos(πy/β) ≤ 2e^{π\|x\|/β}. Other overloads (P, K, η, L, A) left as they are; each is local to one section. |
| 1 | O2 | Lemma 7.1: use cosh(πX/(2β)) on the vertical sides (the X − 1 is unexplained slack) | Applied (also audit 2, item 3); the sentence now notes that the corners belong to the horizontal sides, where the boundary behaviour already gives upper limits ≤ 0. |
| 1 | O3 | Add the rigorous bound p_* ≥ 0 from NS09 Remark 1.2 | Applied in §9: P{N(f) < κn²} ≥ e^{−C(κ)n} forces c(ε) ≤ C(κ) for ε < a − κ. |
| 1 | O4 | Say that ρ² ≃ τ² ≃ ε^{15} is NS09's own optimisation in §4.4 | Applied in §1.3 ("this is the outcome of the optimisation in [NS09, §4.4]"). |
| 1 | O5 | State in Lemma 7.6 that n_m is not effective | Applied in the proof of Lemma 7.6 ("Since (MH) is used only qualitatively, this argument gives no explicit value of n_m"). |
| 1 | O6 | Spot-check LP26, BMM25 journal data and the page numbers p. 2 (NS09), p. 25 (NS10) | Checked, no change needed: Crossref gives LP26 = Ann. Inst. Henri Poincaré Probab. Stat. 62 (2026), no. 3, 1926–1968 (DOI 10.1214/25-AIHP1574) and BMM25 = same journal 61 (2025), no. 1, 713–745 (DOI 10.1214/23-AIHP1430), as in the bibliography. NS09 Theorem 1.1 is on p. 2 of arXiv:0706.2409v1; the NS10 quote is on p. 25 of arXiv:1003.4237, inside §5.4 (which starts on p. 24). |
| 2 | 1 | The proof gives log^{3+6/m} instead of log⁵ | Applied: one sentence at the end of the first paragraph of the proof of Theorem 1.1 (ε^{6/m}L^{2−6/m} is bounded on (0,1)) and a new item Remark 1.4(d). The statement of Theorem 1.1 is unchanged. |
| 2 | 2 | Say that n^{4−2/15} needs an ε-independent prefactor | Applied in §1.2: "the bound n^{4−2/15} recorded in [NS20, §1]; that bound follows from the proof of [NS09], which gives c(ε) ≳ ε^{15} with a prefactor independent of ε for the concentration around the median." |
| 2 | 3 | cosh(πX/(2β)) on the vertical sides in Lemma 7.1 | Applied (see audit 1, O2). |
| 2 | 4 | Verify the NS10 quote and page, and the LP26 / BMM25 journal data | Done (see audit 1, O6); the quote matches the arXiv PDF verbatim. |
| 2 | 5 | Table 2: frequencies over overlapping disks of one sample are strongly correlated | Applied in the caption of Table 2, with the checked example "all 26 disks with s_A ≤ 0.4 at n = 40 come from a single sample" (in `code/multiplicity_n40.txt` only one of the 20 samples has min s_A < 0.43). |

## Files changed
- `main.tex`, `main.pdf` (rebuilt), `STATUS.md` (status and page count), this file. `code/` unchanged.

## Version 1.1 (02:58 PT, 22 December 2026): a better bound for the variance is known; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026, 02:46 PT; part (3); commit 3d228e3a (N096); `targets/nodal-variance-lower/AUDIT.md`, `targets/nodal-variance-cubic/`; sheet N096.

1. Version line on the first page.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 1.1, 22 December 2026}`
2. Abstract, sentence on the variance.
   - Old: `which improves the bound $Cn^{7/2}$ of a companion paper.`
   - New: `which improves the bound $Cn^{7/2}$ of a companion paper. (The bound $Cn^3$ has been proved since by another method; see the note after Corollary~\ref{cor:var}.)`
3. Section 1, dated note after the paragraph that follows Corollary 1.3.
   - Old: `does not improve $n^{7/2}$, while Theorem~\ref{thm:main} does.`
   - New: `does not improve $n^{7/2}$, while Theorem~\ref{thm:main} does.

\emph{Note added in version~1.1 (December 2026).} Corollary~\ref{cor:var} is no longer the best bound: $c\,n\le\Var N(f_n)\le C\,n^3$ for all large $n$, with absolute constants $c,C>0$ \cite{N096}. The proof does not use concentration. Theorems~\ref{thm:main} and~\ref{thm:nine} are not affected.`
4. Section 9, question (3).
   - Old: `Corollary~\ref{cor:var} gives $n^{10/3+\gamma}$; the conjectured order is $n^2$ \cite{BS02,NS20}.`
   - New: `Corollary~\ref{cor:var} gives $n^{10/3+\gamma}$, and it is known now that the variance lies between $cn$ and $Cn^3$ (see the note after Corollary~\ref{cor:var}); the conjectured order is $n^2$ \cite{BS02,NS20}.`
5. Bibliography, new entry.
   - Old: `\bibitem[NS09]{NS09}`
   - New: `\bibitem[N096]{N096}
Curated by Paata Ivanisvili, \emph{Order of growth of $\operatorname{Var}N(f_n)$ (Bogomolny--Schmit: $n^{2\pm\epsilon}$)}, problem sheet N096 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[NS09]{NS09}`
6. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 2aa4cd0c4aa741d719978e92da18f7a4, `main.pdf` 08ec763ea3a954d73d72eb63709eb726. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.2 (03:01 PT, 22 December 2026): the bound for the variance is now C n^{5/2}; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026, 02:46 PT, part (3); record of N096, N225, N088, N094 of 02:59 PT; `targets/nodal-variance-cubic/AUDIT.md`; sheets N096 and N225.

1. Version line on the first page.
   - Old: `\date{Version 1.1, 22 December 2026}`
   - New: `\date{Version 1.2, 22 December 2026}`
2. Abstract, sentence in brackets.
   - Old: `(The bound $Cn^3$ has been proved since by another method;`
   - New: `(The bound $Cn^{5/2}$ has been proved since by another method;`
3. Section 1, dated note after Corollary 1.3.
   - Old: `\emph{Note added in version~1.1 (December 2026).} Corollary~\ref{cor:var} is no longer the best bound: $c\,n\le\Var N(f_n)\le C\,n^3$ for all large $n$,`
   - New: `\emph{Note added in versions~1.1 and~1.2 (December 2026).} Corollary~\ref{cor:var} is no longer the best bound: $c\,n\le\Var N(f_n)\le C\,n^{5/2}$ for all large $n$,`
4. Section 9, question (3).
   - Old: `the variance lies between $cn$ and $Cn^3$ (see`
   - New: `the variance lies between $cn$ and $Cn^{5/2}$ (see`
5. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` fb91b4fdaab8be9616b085a7202f8808, `main.pdf` 793b981e8fad5aec1381b3c84103a77e. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.3 (03:08 PT, 22 December 2026): the optimal exponent is known, p_* = 1; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026, 02:46 PT, part (3); record of N087 of 03:07 PT (`targets/nodal-concentration-exponent/AUDIT.md`); sheet N087, Theorem A.

1. Version line on the first page.
   - Old: `\date{Version 1.2, 22 December 2026}`
   - New: `\date{Version 1.3, 22 December 2026}`
2. Abstract, last sentence.
   - Old: `We explain heuristically why the exponent $3$ is a natural limit of this one-sided scheme; the optimal exponent remains open.`
   - New: `We explain heuristically why the exponent $3$ is a natural limit of this one-sided scheme. The optimal exponent was open when this paper was written; it is $1$, by a different method (see the note after Corollary~\ref{cor:var}).`
3. Section 1, dated note after Corollary 1.3, heading.
   - Old: `\emph{Note added in versions~1.1 and~1.2 (December 2026).} Corollary~\ref{cor:var} is no longer the best bound:`
   - New: `\emph{Note added in versions~1.1--1.3 (December 2026).} Corollary~\ref{cor:var} is no longer the best bound:`
4. Section 1, dated note after Corollary 1.3, last sentence.
   - Old: `The proof does not use concentration. Theorems~\ref{thm:main} and~\ref{thm:nine} are not affected.`
   - New: `The proof does not use concentration. The optimal exponent has been determined as well: $p_*=1$ \cite{N087}. There are absolute constants $c,C>0$ such that for all small $\eps$ and all $n\ge n_0(\eps)$
\[
\Prob\Bigl\{\Bigl|\frac{N(f_n)}{n^2}-a\Bigr|>\eps\Bigr\}\le2\exp\Bigl(-\frac{c\,\eps\,n}{\log^{5/2}(1/\eps)}\Bigr),\qquad\Prob\Bigl\{\frac{N(f_n)}{n^2}<a-\eps\Bigr\}\ge e^{-C\eps n}.
\]
So \cite[Theorem~1.1]{NS09} holds with $c(\eps)=c_p\,\eps^p$ for every $p>1$ and for no $p<1$. The proof compares two laws of $f_n$ and not two functions. It does not contain Theorems~\ref{thm:main} and~\ref{thm:nine}, whose prefactors do not depend on $\eps$ and which hold for all $n\ge1$.`
5. Section 1.5 (limitations), first two sentences.
   - Old: `We do not determine $p_*$. Theorem~\ref{thm:main} gives $p_*\le3$, but we do not know whether the exponent $3$ itself is admissible.`
   - New: `This paper does not determine $p_*$. Theorem~\ref{thm:main} gives $p_*\le3$, and the method does not decide whether the exponent $3$ itself is admissible. (Both points are settled by \cite{N087}, see the note after Corollary~\ref{cor:var}.)`
6. Section 9, sentence on the trivial lower bound.
   - Old: `Rigorously we only know that $p_*\ge0$:`
   - New: `Our methods give rigorously only that $p_*\ge0$:`
7. Section 9, sentence before the list of questions.
   - Old: `We close with the questions that remain open.`
   - New: `We close with the questions that this paper leaves open. Questions~(1) and~(2) have been answered since \cite{N087}: $p_*=1$, and for small $\eps$ one can take $c(\eps)=c\,\eps/\log^{5/2}(1/\eps)$.`
8. Bibliography, new entry.
   - Old: `\bibitem[N096]{N096}`
   - New: `\bibitem[N087]{N087}
Curated by Paata Ivanisvili, \emph{Improve $c(\varepsilon)\gtrsim\varepsilon^{15}$ in the exponential concentration of $N(f_n)/n^2$}, problem sheet N087 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[N096]{N096}`
9. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` c98f13ae49a9e4fe396e260194cf1063, `main.pdf` e52c6da9c9fd51483ac071cb3c76cddb. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.4 (04:50 PT, 22 December 2026): the optimal exponent is quoted from its paper; the paper stays FINAL

Reason: the result p_* = 1 (problem N087) now has a final paper, `paper/nodal-concentration-exponent`; it replaces the citation of the problem sheet. That paper has the power 3/2 of the logarithm in the upper bound, in place of 5/2.

1. Version line on the first page.
   - Old: `\date{Version 1.3, 22 December 2026}`
   - New: `\date{Version 1.4, 22 December 2026}`
2. Section 1, dated note after Corollary 1.3, heading.
   - Old: `\emph{Note added in versions~1.1--1.3 (December 2026).}`
   - New: `\emph{Note added in versions~1.1--1.4 (December 2026).}`
3. The same note, citation of the optimal exponent.
   - Old: `The optimal exponent has been determined as well: $p_*=1$ \cite{N087}.`
   - New: `The optimal exponent has been determined as well: $p_*=1$ \cite{Iva26b}.`
4. The same note, power of the logarithm (as in the final paper).
   - Old: `\le2\exp\Bigl(-\frac{c\,\eps\,n}{\log^{5/2}(1/\eps)}\Bigr)`
   - New: `\le2\exp\Bigl(-\frac{c\,\eps\,n}{\log^{3/2}(1/\eps)}\Bigr)`
5. Section 1.5 (limitations), citation.
   - Old: `(Both points are settled by \cite{N087}, see the note after Corollary~\ref{cor:var}.)`
   - New: `(Both points are settled by \cite{Iva26b}, see the note after Corollary~\ref{cor:var}.)`
6. Section 9, sentence before the list of questions: citation and power of the logarithm.
   - Old: `Questions~(1) and~(2) have been answered since \cite{N087}: $p_*=1$, and for small $\eps$ one can take $c(\eps)=c\,\eps/\log^{5/2}(1/\eps)$.`
   - New: `Questions~(1) and~(2) have been answered since \cite{Iva26b}: $p_*=1$, and for small $\eps$ one can take $c(\eps)=c\,\eps/\log^{3/2}(1/\eps)$.`
7. Bibliography: the problem sheet is replaced by the paper.
   - Old: `\bibitem[N087]{N087}
Curated by Paata Ivanisvili, \emph{Improve $c(\varepsilon)\gtrsim\varepsilon^{15}$ in the exponential concentration of $N(f_n)/n^2$}, problem sheet N087 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.`
   - New: (removed)
8. Bibliography, new entry after [Iva26].
   - Old: `\emph{An $n^{7/2}$ bound for the variance of the number of nodal domains of random spherical harmonics}, companion preprint, 2026.`
   - New: `\emph{An $n^{7/2}$ bound for the variance of the number of nodal domains of random spherical harmonics}, companion preprint, 2026.

\bibitem[Iva26b]{Iva26b}
Curated by Paata Ivanisvili, \emph{The optimal exponent in the exponential concentration of the number of nodal domains of random spherical harmonics}, companion preprint, 2026.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 6a51e682827e84db4023a1b8e93356b7, `main.pdf` 89931654d6f9216ecd74f712e7164976. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
