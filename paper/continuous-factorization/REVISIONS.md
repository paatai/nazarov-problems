Curated by Paata Ivanisvili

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

## Version 1.1 (00:22 PT, 22 December 2026): one credit and status sentences

Reason: credit and results recorded on the problem sheet N215; see `catalog/recheck/paper_credit_updates_C.md`.

1. Abstract, last sentence.
   - Old: `and the annealed point-to-point kernel must replace the heat kernel, non-Gaussian fields, and weak disorder beyond the $L^2$ region remain open.`
   - New: `and the annealed point-to-point kernel must replace the heat kernel, non-Gaussian fields (see the note in Section~\ref{sec:open}), and weak disorder beyond the $L^2$ region are not treated.`
2. Section 1.3, scope.
   - Old: `\emph{Fields correlated in time, non-Gaussian fields, and the part of the weak-disorder region outside the $L^2$ region are not treated here and remain open} (Section~\ref{sec:open}).`
   - New: `\emph{Fields correlated in time, non-Gaussian fields, and the part of the weak-disorder region outside the $L^2$ region are not treated here} (Section~\ref{sec:open}); for the Poisson environment see the note after Problem~\ref{prob:nonG}.`
3. Section 1.5, credit to Vargas.
   - Old: `Vargas \cite[Theorem~2.9]{Va06} proved a local limit theorem at the diffusive scale, without a rate, in the whole $L^2$ region, for the Brownian polymer in a Poisson environment.`
   - New: `Vargas \cite[Theorem~2.9]{Va06} proved a local limit theorem in the whole $L^2$ region for the Brownian polymer in a Poisson environment, $d\ge3$: the factorization for $|y-x|\le A\sqrt{t-s}$, for every $A>0$, without a rate. Together with the shear invariance of the Poisson environment \cite[(4.1.3)--(4.1.5)]{CC18} and the Cameron--Martin formula this gives in a few lines, still without a rate and in the $L^2$ region, the tilted factorization for all endpoints and the untilted one for $|y-x|=o(t-s)$.`
4. Section 1.5, what is new.
   - Old: `its analogue for the Poisson environment, without a rate, is in \cite{Sh26}.`
   - New: `its analogue for the Poisson environment, without a rate, follows in the same way from the theorem of Vargas quoted above (see also \cite{Sh26}).`
5. Section 7, first paragraph.
   - Old: `in the whole open $L^2$ region and for $d\ge3$. The following cases are open.`
   - New: `in the whole open $L^2$ region and for $d\ge3$. The following cases are not covered.`
6. Note after Problem 7.2. Inserted: `\emph{Note added in version 1.1 (December 2026).} For the Poisson environment of \cite{Va06,CC18}, with unit intensity and balls of volume one, this has been written out \cite{N215}, and the answer is positive for $d\ge3$ in the whole $L^2$ region. For $t-s\ge1$ the tilted factorization holds for all endpoints with $L^1$ error at most $C(t-s)^{-(d-2)/(d+2)}$. The untilted one holds for $|y-x|\le t-s$ with $L^1$ error at most $C(t-s)^{-(d-2)/(d+2)}+C(|y-x|/(t-s))^{(d-2)/d}$, and for $\beta\ne0$ it fails along every ballistic ray. Other non-Gaussian environments are not treated there.`
7. Acknowledgment.
   - Old: the earlier acknowledgment line
   - New: `The proofs in this paper were generated using Grok Bot using Grok Build.`
8. Reference [N215]. Inserted: `\bibitem[N215]{N215} Curated by Paata Ivanisvili, \emph{Factorization formula in the fully continuous setting}, problem sheet N215 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.`
9. Version line "Version 1.1, 22 December 2026" on the first page.

md5: `main.tex` 5c16ff2e15ba917f5043f457f3422e22, `main.pdf` 3b4d706f64bcc3b8a58fa290681c9dbd. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.2 (02:25 PT, 22 December 2026): a note on the region beyond L²; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026, 02:09 PT (papers that mention newly recorded results); `targets/polymer-uniqueness-weak-disorder/AUDIT.md`, by-product; sheets N214 and N215.

1. Version line on the first page.
   - Old: `\date{Version 1.1, 22 December 2026}`
   - New: `\date{Version 1.2, 22 December 2026}`
2. Section 7, dated note after the problem "Beyond the L^2 region".
   - Old: `in $L^1$ or $L^p$ with $1<p<2$, in the spirit of the discrete results \cite{Ju25,JL26}.
\end{problem}`
   - New: `in $L^1$ or $L^p$ with $1<p<2$, in the spirit of the discrete results \cite{Ju25,JL26}.
\end{problem}

\emph{Note added in version 1.2 (December 2026).} Below the critical value this has been answered for our model, with factors on disjoint windows \cite{N215}. Let $\beta_c$ be the supremum of all $\beta\ge0$ for which the variables $Z^T_{0,0}$, $T\ge0$, are uniformly integrable; so $\beta_c\ge\bL$. For $0\le\beta<\beta_c$ there are $\theta\in(0,1]$ and $C$ such that for all $x,y,a\in\R^d$ and all $s<t$ with $T=t-s\ge16$ and $\tau=\sqrt T$
\[
\Bigl\la\Bigl|\cZ^{y,t}_{x,s}-Z^{s+\tau,(a)}_{x,s}Z^{y,t,(a)}_{t-\tau}\Bigr|\Bigr\ra\le C\Bigl(T^{-\theta}+\Bigl|a-\frac{y-x}T\Bigr|^\theta\Bigr).
\]
With $a=0$ it follows that $\delta^{y,t}_{x,s}\to0$ in probability as $t-s\to\infty$, uniformly for $|x-y|\le(t-s)^\sigma$, for every $\sigma<1$; convergence in $L^1$ is not claimed outside the $L^2$ region. The case $\beta=\beta_c$ is open.`
3. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` f612d548cea9772bd5fafb291e35e277, `main.pdf` 579d7b9ed7808157bebfd74ee91130af. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.3 (04:17 PT, 22 December 2026): fields correlated in time; the paper stays FINAL

Reason: sheet N215, `targets/factorization-coloured-noise/AUDIT.md` (22 December 2026): the question for fields that are correlated in time (Problem 7.1) is answered for small β; for white-in-time noise the formula is false in L¹ between the two thresholds (`targets/polymer-uniqueness-weak-disorder/remark_L1_failure.md`, `second_check_remark_L1.md`).

1. Version line on the first page.
   - Old: `\date{Version 1.2, 22 December 2026}`
   - New: `\date{Version 1.3, 22 December 2026}`
2. Abstract, last sentence.
   - Old: `non-Gaussian fields (see the note in Section~\ref{sec:open}), and weak disorder beyond the $L^2$ region are not treated.`
   - New: `non-Gaussian fields, and weak disorder beyond the $L^2$ region are not treated here. Since this paper was written, the formula has been proved for small $\beta$ for fields that are correlated in time, and there are results in the other two cases; see the notes in Section~\ref{sec:open}.`
3. Section 1.3 (scope), last sentence.
   - Old: `are not treated here} (Section~\ref{sec:open}); for the Poisson environment see the note after Problem~\ref{prob:nonG}.`
   - New: `are not treated here} (Section~\ref{sec:open}). There are later results in all three cases, in the first one for small $\beta$; see the dated notes after Problems~\ref{prob:time}, \ref{prob:nonG} and~\ref{prob:wd}.`
4. Section 7 (open problems), first paragraph.
   - Old: `The following cases are not covered.`
   - New: `The following cases are not covered; dated notes say what has been proved since.`
5. Section 7, dated note after the problem "Fields correlated in time".
   - Old: `together with the continuity in $v$ of the normalized limits.
\end{problem}`
   - New: `together with the continuity in $v$ of the normalized limits.
\end{problem}

\emph{Note added in version 1.3 (December 2026).} For small $\beta$ this has been answered \cite{N215}: the factorization holds, in general for end points with $y-x$ near $m(t-s)$, where $m$ is a drift vector. Suppose that $|C(r,z)|\le C_0e^{-c_0|r|}(1+|z|)^{-q}$ with some $q>2$ and $c_0>0$, and let $\hat Z^\infty_{x,s}$ and $\hat Z^{y,t}_{-\infty}$ be the $L^2$ limits of the forward and backward point-to-line functions divided by their means. If $|\beta|$ is small enough, there is $m\in\R^d$ such that for every $\sigma<1$ there are $\theta>0$ and $C_\sigma$ with
\[
\la|\delta^{y,t}_{x,s}|\ra\le C_\sigma(t-s)^{-\theta}\qquad\text{for all }t-s\ge1\text{ and }|y-x-m(t-s)|\le(t-s)^\sigma;
\]
moreover $\la|\delta^{y,t}_{x,s}|\ra\to0$ uniformly for $|y-x-m(t-s)|=o(t-s)$. If $C(r,-z)=C(r,z)$, then $m=0$, and the answer is yes as the question stands. In general $m\ne0$; then a tilted form of the factorization covers the end points with $|x-y|\le(t-s)^\sigma$. There are similar theorems for fields that are not Gaussian: for fields that have a finite range of dependence in time and an exponential moment, if the dependence decays fast enough in space, and for certain functionals of a space-time noise. The proof, of which \cite{N215} describes the idea, does not use shears; it uses tilts $e^{\theta\cdot(y-x)}$, which depend on the end points only. For fields correlated in time the case of all $\beta$ in the $L^2$ region is open, and so is decay in time like a power.`
6. Section 7, dated note after the problem "Beyond the $L^2$ region", beginning.
   - Old: `\emph{Note added in version 1.2 (December 2026).} Below the critical value`
   - New: `\emph{Note added in versions 1.2 and 1.3 (December 2026).} Below the critical value`
7. Section 7, the same note, end.
   - Old: `for every $\sigma<1$; convergence in $L^1$ is not claimed outside the $L^2$ region. The case $\beta=\beta_c$ is open.`
   - New: `for every $\sigma<1$. In $L^1$ this is false for $\bL<\beta<\beta_c$: then $\la|\delta^{y,t}_{x,s}|\ra\to\infty$ as $t-s\to\infty$, already for $y=x$ \cite{N215}. (That $\bL<\beta_c$ is known for polymers on $\Z^d$ and expected for our model.) The case $\beta=\beta_c$ is open.`
8. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 4b742d05d1cfae74d302b3421038d34f, `main.pdf` 90c2963a7ce110d149b58afdc0d71403. Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.4 (19:35 PT, 22 December 2026): two credits and exact references; the paper stays FINAL

1. `main.tex`, line 33
   - Old:
```
\date{Version 1.3, 22 December 2026}
```
   - New:
```
\date{Version 1.4, 22 December 2026}
```
2. `main.tex`, line 122
   - Old:
```
… tends to zero only if $|y-x|=o((t-s)^{3/4})$. Shear invariance of white-in-time …
```
   - New:
```
… tends to zero only if $|y-x|=o((t-s)^{3/4})$. For noise that is white in time, with a smooth spatial covariance that decays exactly like $|x|^{-\kappa}$, $2<\kappa<d$, Gerolla, Hairer and Li \cite[Theorem~1.5]{GHL26} proved the factorization with the two infinite limits in every $L^p$, $p<\infty$, if $\beta$ is small depending on $p$, with a polynomial rate for $|y-x|\le(t-s)^\sigma$, $\sigma<1-\frac1\kappa$. Shear invariance of white-in-time …
```
3. `main.tex`, line 124
   - Old:
```
… the polynomial rates of Theorem~\ref{thm:hkln}(a) for $3/4\le\sigma<1$; a proof of the …
```
   - New:
```
… the polynomial rates of Theorem~\ref{thm:hkln}(a) for $3/4\le\sigma<1$ (for covariances of exact order $|x|^{-\kappa}$, $4<\kappa<d$, and small $\beta$ the rates of \cite[Theorem~1.5]{GHL26} cover a part of this range); a proof of the …
```
4. `main.tex`, line 405
   - Old:
```
\emph{Note added in version 1.3 (December 2026).} For small $\beta$ this has been answered \cite{N215}: the factorization holds, in …
```
   - New:
```
\emph{Note added in versions 1.3 and 1.4 (December 2026).} For small $\beta$ this has been answered \cite[Theorem~3]{CNF26}: the factorization holds, in …
```
5. `main.tex`, line 409
   - Old:
```
… functionals of a space-time noise. The proof, of which \cite{N215} describes the idea, does not use shears; …
```
   - New:
```
… functionals of a space-time noise. The proof does not use shears; …
```
6. `main.tex`, line 421
   - Old:
```
\emph{Note added in versions 1.2 and 1.3 (December 2026).} Below the …
```
   - New:
```
\emph{Note added in versions 1.2, 1.3 and 1.4 (December 2026).} Below the …
```
7. `main.tex`, line 425
   - Old:
```
… $\la|\delta^{y,t}_{x,s}|\ra\to\infty$ as $t-s\to\infty$, already for $y=x$ \cite{N215}. (That $\bL<\beta_c$ is known …
```
   - New:
```
… $\la|\delta^{y,t}_{x,s}|\ra\to\infty$ as $t-s\to\infty$, already for $y=x$ \cite[Theorem~4]{CNF26}. (That $\bL<\beta_c$ is known …
```
8. `main.tex`, line 442 (inserted)
```
\bibitem[CNF26]{CNF26}
Curated by Paata Ivanisvili, \emph{The factorization formula for Brownian polymers in random fields correlated in time}, companion preprint, 2026.
```
9. `main.tex`, line 448 (inserted)
```
\bibitem[GHL26]{GHL26}
L.~Gerolla, M.~Hairer and X.-M.~Li, \emph{Scaling limit of the KPZ equation with non-integrable spatial correlations}, Nonlinearity \textbf{39} (2026), no.~11, Paper No.~115016; arXiv:2407.13215.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `5818b74034e7e7122e2d0110cedb529a`, `main.pdf` md5 `cc3a56a56a3e5659ff1576a9c592ef9e`, 12 pages.
