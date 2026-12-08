# Revisions — paper/continuous-factorization

## Revision 1
- Audited draft: commit 57eda8f, 11 pp.
  - `main.tex` md5 `2c03e970d891d62d7341e9194fe47bae`
  - `main.pdf` md5 `8129ee876d58cbf1fd9d84e5ec7d17d2`
- Revision 1: 12 pp.
  - `main.tex` md5 `8c3d1489d0c29255d154da5416a74263`
  - `main.pdf` md5 `07fde04473a6e4750103690818990db1`
- Audits:
  - `AUDIT_paper_1.md` (md5 `8387f883b9d872d55c32d7c0548a7dae`): PASS WITH FIXES. Required fixes R1–R5; optional suggestions
    O1–O7.
  - `AUDIT_paper_2.md` (md5 `630cc6c66729ff26bed683a11e0e4304`): PASS WITH FIXES. Required fixes RF1–RF5; optional suggestions
    O1–O8.
  - Neither audit found a mathematical error.
- Line numbers are those of `main.tex` at md5 2c03e970…. Every edited passage stays on its line, so they are also the line
  numbers of revision 1.
- Where both audits fixed the same passage, exactly one text was used, as specified by the coordinator. Each choice is stated
  below.
- The texts of the auditors were inserted verbatim.

### Required fixes

**1. Abstract, line 38.** Audit 1 R1 (this also covers audit 2 O3, which asks for "a proof of").
Old:
```
For $\sigma<3/4$ the formula with a polynomial rate is due to Cosco, Nakajima and Nakashima. Our contributions are the rates for $3/4\le\sigma<1$, the full sub-ballistic statement, the exponent
```
New:
```
For $\sigma<3/4$ the formula with a polynomial rate is due to Cosco, Nakajima and Nakashima, who also assert the full sub-ballistic range. Our contributions are the rates for $3/4\le\sigma<1$, a proof of the full sub-ballistic statement, the exponent
```

**2. §1.5 "Continuous setting", line 121: the sentence on [CNN22, Remark B.2].** Audit 2 RF1 was used, being the more explicit of
the two. Audit 1 R1's text for line 121, "…, but the bound of \cite[Theorem~B.1]{CNN22} can be made small only when
$|y-x|=o((t-s)^{3/4})$.", says the same thing and was not used.
Old:
```
in \cite[Remark~B.2]{CNN22} they state that the range extends to $|y-x|=o(t-s)$.
```
New:
```
in \cite[Remark~B.2]{CNN22} they state that the range extends to $|y-x|=o(t-s)$, but the right side of the bound of \cite[Theorem~B.1]{CNN22} is, for every horizon, at least a positive constant times $\min\{1,|y-x|^2(t-s)^{-3/2}\}$, so it tends to zero only if $|y-x|=o((t-s)^{3/4})$.
```

**3. §1.5 "Continuous setting", line 121: the sentence on [Sh26].** Audit 2 RF2.
Old:
```
In an unrefereed preprint, Shmalo \cite{Sh26} uses shear invariance and a Cameron--Martin estimate, as we do, for the Brownian polymer in a Poisson environment, and obtains the tilted factorization for all endpoints and the untilted one for $|y-x|=o(t-s)$, without rates.
```
New:
```
In an unrefereed preprint, Shmalo \cite{Sh26} uses shear invariance and a Cameron--Martin estimate, as we do, for the Brownian polymer in a Poisson environment, and obtains, in the whole weak-disorder region and in $L^p$ for some $p>1$, with factors on disjoint time windows, the tilted factorization for all endpoints and the untilted one for $|y-x|=o(t-s)$, without rates; for $d\ge3$ he also shows that the $L^1$ form with two infinite, overlapping factors fails at some points of the weak-disorder region outside the $L^2$ region.
```

**4. §1.5 "What is new", line 123.** Audit 1 R1. Together with item 2, this is the coherence that audit 2 RF1 asks for.
Old:
```
the full sub-ballistic statement of Theorem~\ref{thm:hkln}(b), with the explicit bound \eqref{eq:main};
```
New:
```
a proof of the full sub-ballistic statement of Theorem~\ref{thm:hkln}(b), with the explicit bound \eqref{eq:main};
```

**5. §1.3 "Scope", line 79: the uses of exact δ-correlation in time.**
- Text used: audit 2 RF4(a), with the second item worded as in audit 1 R3.
- This also covers audit 1 O2 (the fourth use, independence of disjoint windows).
- The rest of the sentence ("then the annealed path measure is a Brownian motion with a self-interaction, …, and shear
  invariance fails.") is unchanged.

Old:
```
our proofs use the exact $\delta$-correlation in time in three places: the annealed point-to-point function equals $p_{t-s}(y-x)$; second moments are exact functionals of two independent Brownian motions; and the law of the noise is invariant under shears $(r,w)\mapsto(r,w+ru)$. None of these survives correlations in time:
```
New:
```
our proofs use the exact $\delta$-correlation in time in four places: the annealed point-to-point function equals $p_{t-s}(y-x)$; second moments are exponential functionals, local in time, of the difference of two independent Brownian motions; the law of the noise is invariant under shears $(r,w)\mapsto(r,w+ru)$; and the noise in disjoint time windows is independent (Section~\ref{sec:wiener}). The first three do not survive correlations in time (the fourth survives only for windows farther apart than the range of the correlations):
```

**6. Remark 5.3, title, line 363.** Audit 2 RF5. Audit 1 R4, "[A lower bound in $d=3$]", is equivalent and was not used.
Old:
```
\begin{remark}[The exponent is not sharp in $d=3$]\label{rem:lower}
```
New:
```
\begin{remark}[An upper bound for the drift exponent in $d=3$]\label{rem:lower}
```

**7. Lemma 2.2, lines 176–177.** Audit 1 R5. This also covers audit 2 O1.
- Line 176. Old: `If $\beta^2K<1$, then \textup{(A)} holds with $M=1$ and $\varrho=\beta^2K$.`
  New: `If $0<\beta^2K<1$, then \textup{(A)} holds with $M=1$ and $\varrho=\beta^2K$.`
- Line 177. Old:
```
\item[(ii)] If $\beta^2<\bL^2$, then \textup{(A)} holds: for every $\gamma\in(\beta^2,\bL^2)$ one can take $\varrho=\beta^2/\gamma$ and $M=\sup_xE_xe^{\gamma I_\infty}$, which is finite by Lemma~\ref{lem:unif}.
```
  New:
```
\item[(ii)] If $0<\beta^2<\bL^2$, then \textup{(A)} holds: for every $\gamma\in(\beta^2,\bL^2)$ one can take $\varrho=\beta^2/\gamma$ and $M=\sup_xE_xe^{\gamma I_\infty}$, which is finite by Lemma~\ref{lem:unif}. If $\beta=0$, \textup{(A)} holds with $M=1$ and any $\varrho\in(0,1)$.
```

**8. §7, Problem 7.3, line 409.** Audit 1 R2. It replaces the first two sentences; the last sentence ("What is missing is …")
stays. Audit 2 RF3's additional sentence was not added: R2 already contains its content, with the theorem numbers of [Sh26].
Old:
```
Does Theorem~\ref{thm:hkln} hold in the whole weak-disorder region of our model, where $Z^\infty_{0,0}>0$ almost surely \cite{MSZ16}? Lemma~\ref{lem:shear} still reduces the tilted statement to zero displacement in every phase.
```
New:
```
Does Theorem~\ref{thm:hkln} hold in the whole weak-disorder region of our model, where $Z^\infty_{0,0}>0$ almost surely \cite{MSZ16}? In weak disorder the factors are non-negative and the point-to-line martingales are uniformly integrable, so $\la Z^\infty_{0,0}Z^{0,t}_{-\infty}\ra=\la Z^t_{0,0}Z^{0,t}_0\ra$; since $\la\cZ^{0,t}_{0,0}\ra=1$, the convergence $\la|\delta^{0,t}_{0,0}|\ra\to0$ requires $\la Z^t_{0,0}Z^{0,t}_0\ra\to1$. For the Poisson environment the unrefereed preprint \cite{Sh26} shows that this fails at some weak-disorder points outside the $L^2$ region, while an $L^p$ form with factors on disjoint time windows still holds there \cite[Theorems~1.3 and~1.5]{Sh26}. Beyond the $L^2$ region the natural question is therefore the one for factors on disjoint windows, as in Corollary~\ref{cor:L2}. Lemma~\ref{lem:shear} still reduces the tilted statement to zero displacement in every phase.
```

### Optional suggestions applied (wording, citation precision, one-line justification of an existing step)

**9. §1.3, line 79.** Audit 1 O3.
- Old: `For these fields the question is answered completely,`
- New: `For these fields and in this region the question is answered completely,`

**10. §1.3, line 79: Kifer's setting.** Audit 2 O7.
- The parenthetical could not be confirmed. The publisher's page is paywalled, and Crossref has no abstract.
- The secondary sources say only that Kifer "considered the continuous space-time setting" (HKN26b TeX, lines 239–240) and
  that his formula is "similar" (HKLN TeX, line 664).
- The parenthetical was therefore removed, as suggested.
- Old: `This is the continuous setting of Kifer \cite{Ki97} (Gaussian, white in time, fast-decaying spatial covariance), to which \cite{HKLN} compare their formula,`
- New: `This is the continuous setting of Kifer \cite{Ki97}, to which \cite{HKLN} compare their formula,`

**11. §2.1, line 138: L² convergence of the product series.** Audit 1 O1's argument was used (partial sums, independence,
continuity of the chaos projections). Audit 2 O6's orthogonality argument is the alternative and was not used.
- Old (end of the paragraph): `and $FG=\sum_nI_n(\sum_{k+m=n}g_k\otimes h_m)$ in $L^2(Q)$.`
- New:
```
and $FG=\sum_nI_n(\sum_{k+m=n}g_k\otimes h_m)$ in $L^2(Q)$. Indeed, the partial sums $F_K,G_K$ satisfy $\|FG-F_KG_K\|_{L^2}\le\|F-F_K\|_{L^2}\|G\|_{L^2}+\|F_K\|_{L^2}\|G-G_K\|_{L^2}\to0$ by independence, and the projection onto each chaos is continuous.
```

**12. Remark 5.3, line 368.** Audit 1 O4, which is identical to audit 2 O4.
- Old: `for $d=3$: the $L^2$ exponent is at most`
- New: `for $d=3$ and $\beta>0$: the $L^2$ exponent is at most`

**13. Bibliography, [CNN22], line 428: one note on the numbering.**
- This covers audit 1 O6 and audit 2 O2.
- The note is in the bibitem, so it covers both citations of (4.16) (lines 121 and 260) consistently. Audit 2 O2's in-text form,
  "((4.17) in the arXiv version)" at lines 121 and 260, was not used.
- Old (end of the entry): `doi:10.1016/j.spa.2022.05.010}; arXiv:2005.12689.`
- New: `doi:10.1016/j.spa.2022.05.010}; arXiv:2005.12689. Theorem and equation numbers are those of the published version; its (4.16) is (4.17) in the arXiv version.`

**14. Bibliography, [Nu06], line 458: publisher and place.** Audit 1 O5.
- The publisher is "Springer-Verlag" per Crossref, and the place is Berlin.
- Scientific publishers are not covered by the writing rule, and the project's other papers name them.
- Old: `2nd ed., Probability and its Applications, 2006,`
- New: `2nd ed., Probability and its Applications, Springer-Verlag, Berlin, 2006,`

### Suggestions for STATUS.md only (applied there)
- Audit 1 O7: which parts of the paper mention [CNN22, Rem. B.2].
- Audit 2 O8, in three parts:
  - the source line numbers of the remarks: 376–377 and 381–382; the same correction applies to Theorem 2.3, at lines 647–660;
  - flagged item 5, now "four places";
  - the description of [Sh26].

### Declined or not used, with the reason
- **Audit 2 O5** (add to Problem 7.4 that the large-t limit of the tilted coefficient is about 0.0348). Declined: it adds a new
  numerical value. The text keeps "≈ 0.035", which both audits confirmed.
- **Audit 2 RF3** (a sentence appended to Problem 7.3). Not added, as instructed: audit 1 R2 (item 8) already contains its content,
  with the theorem numbers.
- **Audit 1 R1, line-121 text.** Not used: audit 2 RF1 (item 2) was used for the same passage.
- **Audit 1 R4** ("[A lower bound in $d=3$]"). Not used: audit 2 RF5 (item 6) was used for the same title.
- **Audit 2 O1, alternative forms** (a sentence on β = 0 in the proofs of Theorems 1.1 and 1.2, or ϱ ∈ [0,1) in (A)). Not used:
  audit 1 R5 (item 7) covers the point.
- **Audit 2 O6** (the orthogonality argument). Not used: one argument suffices, and audit 1 O1 was used (item 11).
- **Audit 2 O2, in-text form.** Not used: it was replaced by the single note in the bibitem (item 13).
- **Audit 1 O2** and **audit 2 O3.** Covered by items 5 and 1 respectively.

### Build and checks
- `main.tex` was copied alone into `/tmp/cf_rev1_build/` and compiled with four pdflatex passes (all exit 0).
  - The log is clean: no warnings, no undefined references or citations, no over- or underfull boxes.
  - Only `main.pdf` was copied back. There are no auxiliary files in the paper directory.
- The PDF has 12 pages, against 11 before: the bibliography now ends on p. 12.
- `pdfinfo`: Title as before, Author "Curated by Paata Ivanisvili", Creator and Producer empty.
- Word diff against commit 57eda8f (`git diff --word-diff 57eda8f -- paper/continuous-factorization/main.tex`):
  - 12 lines changed: 38, 79, 121, 123, 138, 176, 177, 363, 368, 409, 428 and 458.
  - Every changed word belongs to items 1–14 above. Nothing else changed.
- The audited draft was rebuilt from commit 57eda8f in `/tmp` and its `.aux` was compared with that of revision 1.
  - All 48 labels have the same numbers.
  - Both have 17 bibliography entries.
  - So the numbering of every theorem, proposition, lemma, corollary, remark, problem, equation and section is unchanged.
- A name scan of `main.tex`, `STATUS.md`, `REVISIONS.md` and `code/` finds no company, product or AI-lab name, apart from the
  required acknowledgment line in `main.tex`.
