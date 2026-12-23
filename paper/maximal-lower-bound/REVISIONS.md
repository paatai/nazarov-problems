# Revisions: `paper/maximal-lower-bound/main.tex`

Paper: *Sharpness of Lerner's lower bound for uncentered maximal functions in all dimensions*, Curated by Paata Ivanisvili.
Revisions made on 2026-12-06 in response to `AUDIT_paper_1.md` (6 required items, 6 optional suggestions) and `AUDIT_paper_2.md`
(5 required items, 7 optional suggestions). Both audits gave the verdict PASS WITH MINOR REVISIONS.

## Versions

| | `main.tex` | `main.pdf` |
|---|---|---|
| Audited | md5 `13cedeff8f7dd2a630d0661287ac03f6` (sha256 `e116f81a…6f6`, as in audit 1), 600 lines | md5 `b87f52ead5a0129c68b435d305814794`, 12 pages |
| Revised | md5 `ee169f38b284288149d48d83800caa73`, 606 lines | md5 `bb61321bf93a58477c934b37f03bbed5`, **12 pages** |

- **Build.** `latexmk -pdf` (pdflatex) exited with code 0. The log has no errors or warnings, no undefined references or citations, and no overfull or underfull boxes. `latexmk -c` was run afterwards.
- **PDF metadata.** Author "Paata Ivanisvili"; Creator and Producer are empty. The PDF embeds its build date (2026-12-06 13:50 UTC), so a recompile produces a different md5.
- **Checks of the output.**
  - Every changed passage was found in the `pdftotext` output.
  - Pages 1, 2, 6, 11 and 12 (all pages with changes) were rendered to images and inspected.
- **Writing rule.** The only mention of a company in the TeX source or the PDF text is the existing acknowledgment, l. 576.
- **Scope.** No theorem, lemma, proposition, proof or constant was changed. The statements of the verified record (`targets/maximal-lower-bound/AUDIT.md`: M1, M2, claim C) are untouched, and non-attainment is still only an open problem.
- **Line numbers.** All edits before the bibliography are in-place, so lines 1–577 keep their numbers. The bibliography grew by 6 lines (two new entries).

## Required revisions

### 1. Abstract (audit 1 R1 = audit 2 R1), l. 45
- **Request.** "The near-extremizers" reads as a characterization of all near-extremizers.
- **Change.** "The near-extremizers are indicator functions of multiscale ``Swiss cheeses''" → "**Our** near-extremizers are indicator functions of multiscale ``Swiss cheeses''".

### 2. Attribution order (audit 1 R2), l. 61
- **Request.** The sentence parsed as "a question of Lerner, Ivanisvili, Jaye and Nazarov".
- **Change.** "Answering a question of Lerner, Ivanisvili, Jaye and Nazarov \cite{IJN} proved that …" → "Ivanisvili, Jaye and Nazarov \cite{IJN}, answering a question of Lerner, proved that …".

### 3. The poster (audit 2 R2): dead URL and unsupported year; l. 69, l. 578, l. 586–587
- **Request.** Cite the archived copy of 2015-08-11, drop the year 2013, and write "undated poster (PDF dated April 2015)".
- **Changes.**
  - **l. 69.** "the 2013 poster \cite{IJN13}" → "the poster \cite{IJNP}".
  - **l. 586–587 (entry text).** "poster, 2013, \url{https://users.math.msu.edu/users/ivanisvi/PaataPoster.pdf}" → "undated poster (PDF dated April 2015), \url{https://web.archive.org/web/20150811005626/http://users.math.msu.edu/users/ivanisvi/PaataPoster.pdf}".
  - **l. 586 (label).** The printed label [IJN13] encoded the unsupported year. It is now [IJNP] (key `IJNP`).
  - **l. 578.** The label-width argument of `thebibliography` changed from `{IJN13}` to `{IJNP}`.
- **Verification (done by me, 2026-12-06).**
  - **Archived copy.** Both the https and the http forms of the URL return HTTP 200 with `application/pdf`, 115756 bytes. The md5 is `d32262aa013e905d5c99211db7b12af5`, and `cmp` shows the file is byte-identical to `data/pdf/P089.pdf`. The https form is cited.
  - **Archive index.** It lists the capture `20150811005626` (2015-08-11 00:56:26 UTC, status 200, PDF) and a 2020 revisit with the same digest. A 2026-04-05 capture of the original URL has status 404. A direct request to the original URL today returns a 212-byte HTML bot-check page, not the PDF.
  - **Date.** The PDF's CreationDate and ModDate are both 2015-04-14 04:15:49 UTC. The poster itself carries no date. The only year printed on it is 2013, in its reference to [MNS].
  - **Quotation.** The quoted question is in the archived file, in the panel "Conclusions and Questions": "… the best possible? The same question in the case of parallelepipeds."
  - **"preceded \cite{IJN}" is kept.** The PDF dates from April 2015 and the capture from August 2015, while arXiv:1602.05895 dates from February 2016.

### 4. "almost every coordinate line" (audit 1 R3 = audit 2 R3), l. 106
- **Request.**
  - Lemma 2.5 gives the domination only on almost every line.
  - The consequence for near-extremizers holds only in an averaged sense.
- **Change.** Audit 1's wording, which contains audit 2's fix:
  - Old: "By slicing, $M_Sf$ dominates the one-dimensional maximal function of $f$ along every coordinate line, so a near-extremizer must be near-extremal along almost every line in each coordinate direction;"
  - New: "By slicing (Lemma~\ref{lem:slice}), $M_Sf$ dominates the one-dimensional maximal function of $f$ along **almost every** coordinate line, so a near-extremizer must be near-extremal, **in an averaged sense**, along the lines in each coordinate direction;"

### 5. Integer K ≥ 2 (audit 1 R4 = audit 2 R4), l. 314
- **Request.** For K = 1 the choice of m divides by log 1 = 0.
- **Change.** "Given $K$ with $(p-1)K>\log K$" → "Given **an integer $K\ge2$** with $(p-1)K>\log K$".

### 6. Rate not uniform in p (audit 1 R5; also audit 2 S2), l. 318 and l. 572
- **Request.** The old form $O\big(\frac{\log\log N}{(p-1)\log N}\big)$ suggests a constant uniform in p. Give the p-dependent form, or say "for fixed p".
- **Changes.**
  - **l. 318.**
    - Old: "Since $E_{m,K}$ consists of $N=2^K$ intervals, $\eps=O\big(\frac{\log\log N}{(p-1)\log N}\big)$ is achieved by unions of $N$ intervals."
    - New: "Since $E_{m,K}$ consists of $N=2^K$ intervals, unions of $N$ intervals achieve $\eps\le\frac{\log2}{\log N}\big(1+\frac{2\log\log_2N}{p-1}\big)$ whenever $N\ge4$ and $(p-1)\log_2N>\log\log_2N$; for fixed $p$ this is $O\big(\frac{\log\log N}{\log N}\big)$."
  - **l. 572 (Problem 6.3).** "Remark~\ref{rem:rate1} gives $\eps_p(N)=O\big(\frac{\log\log N}{\log N}\big)$." → "… $\eps_p(N)=O\big(\frac{\log\log N}{\log N}\big)$ **for each fixed $p$**."
- **Check of the formula (mine).**
  - With $2m+1=\frac{(p-1)K}{\log K}$, we have m > 0 exactly when (p−1)K > log K, and K ≥ 2 makes log K > 0.
  - Then $\frac1{m+1}=\frac2{2m+2}<\frac2{2m+1}=\frac{2\log K}{(p-1)K}$ and $e^{-(p-1)K/(2m+1)}=e^{-\log K}=\frac1K$. This gives the unchanged display $\eps\le\frac1K\big(1+\frac{2\log K}{p-1}\big)$ (ll. 315–317).
  - Substituting $K=\log_2N$ gives $\frac1K=\frac{\log2}{\log N}$ and $\log K=\log\log_2N$. The condition K ≥ 2 becomes N ≥ 4, and (p−1)K > log K becomes $(p-1)\log_2N>\log\log_2N$.
  - The old form held with a uniform constant only for bounded p, because the term 1/K dominates when p − 1 is large compared with log K.
  - Since $\eps_p(N)$ is nonincreasing in N, the O-bound for fixed p holds for all N, not only for powers of 2.

### 7. Problem 6.1 (audit 1 R6 = audit 2 R5), l. 564
- **Request.**
  - The reduction to the real line works only for non-attainment.
  - The identity $Mf=M_Rf=M_Lf$ holds almost everywhere.
- **Change.**
  - Old: "… (or vanishes), so it suffices to treat the real line. There, by Lemmas~\ref{lem:maxLR} and~\ref{lem:lerner}, an extremizer would have to satisfy $Mf=M_Rf=M_Lf$ and …"
  - New: "… (or vanishes); **hence, if the infimum is not attained for $n=1$, it is not attained for any $n$. For $n=1$,** by Lemmas~\ref{lem:maxLR} and~\ref{lem:lerner}, an extremizer would have to satisfy $Mf=M_Rf=M_Lf$ **almost everywhere** and …"

## Optional suggestions

### Audit 2
- **S1 (title): not applied.**
  - The title follows the terminology of [IJN] and of the poster. The abstract and Theorem 1.1 state the scope precisely (boxes and parallelepipeds).
  - A new title changes how the paper is identified, so it is left to the author. Audit 1 S6 is the same suggestion.
- **S2 (uniformity in p): applied** as required item 6.
- **S3 (label the sketch in §5.3): applied**, l. 545.
  - "There is a second route to Theorem~\ref{thm:main}, … We only sketch it." → "We sketch a second route to Theorem~\ref{thm:main}, …; for $n=2$ it works with diagonal strips. The details of steps (i) and (ii) below are omitted."
  - Two further changes in the same paragraph, from audit 1's optional suggestions:
    - (A1 S1) The side lengths $\lambda_1,\dots,\lambda_n$ are renamed $h_1,\dots,h_n$, since $\lambda_i$ are the error terms of Section 4.
    - (A1 S3) "one has $Mg\le T_ng\le n\,Mg$" → "one has $T_ng\le n\,Mg$; letting all side lengths but one tend to $0$ gives $Mg\le T_ng$".
- **S4 (later work): applied**, with one sentence at the end of l. 69 and two new entries, [Le2] (l. 592–593) and [PD] (l. 598–599).
  - **New sentence.** "Later work includes lower $L^p$ bounds greater than $1$ for uncentered maximal operators with respect to Radon measures satisfying mild conditions, with constants independent of the measure \cite{PD}, and an improved restricted reverse weak-type bound for the maximal operator over cubes \cite{Le2}, proved with the method of \cite{IJN}; neither addresses the sharpness of the constant $(\frac{p}{p-1})^{1/p}$."
  - **[PD]**, arXiv:2210.00526: W.-Y. Pan and X.-H. Dong, "Lower bounds for uncentered maximal functions on metric measure space", 2 Oct 2022. No journal version was found in DOI metadata.
    - The abstract gives lower $L^p$ bounds greater than 1, independent of μ, if μ satisfies a mild continuity assumption and μ(ℝ^d) = ∞.
    - I searched the text: it makes no sharpness claim. In one dimension it recovers $(\frac{p}{p-1})^{1/p}$ for measures, with no statement on optimality.
  - **[Le2]**, arXiv:2601.19272 (27 Jan 2026): A. K. Lerner, "On an improved restricted reverse weak-type bound for the maximal operator", Bull. London Math. Soc. 58 (2026), no. 6, Paper No. e70419, DOI 10.1112/blms.70419.
    - The journal data come from DOI metadata.
    - Its Theorem 1.1 is $C_n(\lambda)\ge1+\frac{1-\lambda}{B_n\lambda}$ for the cube maximal operator localized to a cube. Its text says that the proof follows a method from [IJN]. It contains no $L^p$ sharpness statement.
  - **Not added.** The derived bound $\|M\mathbf 1_E\|_p^p\ge(1+\frac{1}{B_n(p-1)})|E|$ mentioned in S4. It is not in the verified record, and the paper does not need it.
  - **Label change.** Because [Le2] was added, the printed label of Lerner 2010 changed from [Le] to [Le1] (l. 589); its key `Le` is unchanged.
- **S5 (bibliography): applied.**
  - DOIs added to [GMS] (l. 581), [IJN] (l. 584), [Le1] (l. 590), [MNS] (l. 596) and [Ri] (l. 602).
  - "no. 1" added to [Le1] and [Ri]. The volume of [Ri] is still printed as 7 (first series); its DOI `10.1112/jlms/s1-7.1.10` carries the series designation s1-7.
  - Checked against DOI metadata:
    - [GMS]: Bull. London Math. Soc. 29, no. 1, 60–64.
    - [IJN]: DOI 10.1093/imrn/rnw106; zbMATH gives IMRN 2017, no. 8, 2464–2479.
    - [Le1]: J. Anal. Math. 112, no. 1, 329–349.
    - [MNS]: Proc. Amer. Math. Soc. 141, no. 9, 3171–3181.
    - [Ri]: J. London Math. Soc. s1-7, no. 1, 10–13.
- **S6 (notation): applied.**
  - The sequence of Proposition 4.8 is renamed $E_j\to E^{(j)}$ (l. 506, 508, 514, 538).
  - The convex body of Problem 6.2 is renamed $K\to\mathcal K$ (l. 568; also audit 1 S2). This removes the clash with the number of levels K and with $K_{n,p}$.
  - Kept: N (number of intervals in Remark 3.8 and Problem 6.3, scale parameter in Section 4), δ, and $N_j$ in Proposition 4.8. These uses are local to separate sections.
- **S7 (layout): resolved by the added text**, with no layout commands. Page 12 now holds the end of Problem 6.1, Problems 6.2–6.3, the acknowledgment and the full bibliography.

### Audit 1 (optional, not requested by the task; applied where cheap)
- **S1** ($h_i$ in §5.3): applied, see audit 2 S3.
- **S2** (notation): the convex body is renamed $\mathcal K$. The other overloads are kept.
- **S3** ($Mg\le T_ng$): applied, see audit 2 S3.
- **S4** (numbering of [IJN]): applied, l. 584. The [IJN] entry now ends with "Theorem, corollary and section numbers and page references are those of the arXiv version."
- **S5** (layout): this is audit 2 S7, resolved.
- **S6** (title): this is audit 2 S1, not applied.

## After both re-reviews (both PASS)
- Optional wording nit of audit 1's re-review applied (l. 69): "the maximal operator over cubes [Le2]" → "the maximal operator over cubes
  contained in a fixed cube [Le2]" (matches the setting of [Le2]; no other change). Recompiled, 12 pages.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.

## Version 1.1 (02:25 PT, 22 December 2026): Problems 6.1 and 6.2: attainment, and the constant for balls; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026, 02:09 PT (papers that mention newly recorded results); list `outdated_N029.md`; `targets/uncentered-balls-sharp/AUDIT.md`; sheet N029, item (ix).

1. Version line on the first page.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 1.1, 22 December 2026}`
2. Problem 6.1, end.
   - Old: `i.e., $M_Rf=f$ almost everywhere on $\{f>0\}$.
\end{problem}`
   - New: `i.e., $M_Rf=f$ almost everywhere on $\{f>0\}$. (Note added in version~1.1, December 2026: the answer is no, for every $n$. For $n=1$ the infimum is not attained \cite[item~(ix)]{N029}; by the reduction above it is then not attained for any $n$.)
\end{problem}`
3. Problem 6.2, last sentence.
   - Old: `For the ball we do not even know whether $c_{\mathcal K}(p)\le\frac{p}{p-1}$.`
   - New: `(Note added in version~1.1, December 2026: for the Euclidean ball $c_{\mathcal K}(p)=\frac{p}{p-1}$ in every dimension, and $c_{\mathcal K}(p)\le\frac{p}{p-1}$ for every $\mathcal K$ as above \cite[item~(ix)]{N029}. For cubes the question is still open.)`
4. Bibliography, new entry.
   - Old: `\bibitem[PD]{PD}`
   - New: `\bibitem[N029]{N029}
Curated by Paata Ivanisvili, \emph{The true dependence of $A(n,p,\lambda)-1$ on the dimension $n$ and on $\lambda$}, problem sheet N029 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[PD]{PD}`
5. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` c3320cbc742e0710b45b5d6189028e7a, `main.pdf` d5f0812fbe83ce7468a1e84f60509bcb. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
