# Revisions — paper/bounded-onb-exponentials

## Revision 1 (2026-12-08)

- Starting point: revision 0 (commit 187843e7), `main.tex` md5 f22458014a4df7d41ef8b71992c1bff0, `main.pdf` md5
  acb2bf8fe593d7e49be9d59e1bf52c09, 13 pages.
- Result: revision 1, `main.tex` md5 **294b91b8c3804a7ecb828d002659f1e2**, `main.pdf` md5
  **5ee41c453300803c76b3bce33ba244b6**, **13 pages**.
- Audits applied:
  - `AUDIT_paper_1.md` (md5 38be2e03858ee6047fd4996dfa88478a): PASS WITH FIXES, required fixes R1 and R2, optional
    suggestions O1–O5.
  - `AUDIT_paper_2.md` (md5 479790dd11369c3d879dd80a390784b6): PASS WITH FIXES, required fix G1 (three places),
    optional suggestions S1–S5.
- No theorem, lemma, proof, constant or table entry changed. All three required fixes are applied with the auditors'
  texts. The only addition to them is S2's wording plus a short clause in the R2 paragraph (see R2).
- Every change lies inside one source line, and no line was added or removed (597 lines before and after), so the old
  and new line numbers coincide. PDF pages refer to revision 1 (they are the same as in revision 0).
- Build: fresh directory in /tmp, four `pdflatex -interaction=nonstopmode` passes (pdfTeX 1.40.25, TeX Live 2023).
  - The log is clean: no warnings, no undefined references or citations, no overfull or underfull boxes.
  - The PDF has 13 pages. Its metadata: Title is the paper title, Author is "Curated by Paata Ivanisvili", and Subject,
    Keywords, Creator and Producer are empty.
  - A second build in another /tmp directory is byte-identical after masking /CreationDate, /ModDate and /ID.
- Unchanged: the author line (l. 39 `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, l. 5
  `pdfauthor={Curated by Paata Ivanisvili}`) and the acknowledgment line (l. 555), which is still the only mention of
  software agents. A case-insensitive scan of `main.tex`, the PDF text, `code/`, `STATUS.md` and this file for company,
  lab and product names and for e-mail addresses finds only that acknowledgment line.

## Required fixes

### R1 (audit 1) — Remark 6.1, last sentence; `main.tex` l. 519 → l. 519; PDF p. 11

Applied verbatim with the auditor's text.

Old:

> Hence the fixed-weight version of Problem~\ref{prob:main} with $w_0=\one_{3I}$ asks whether every $\cH(\Xi)$ has an orthonormal basis in $L^2(3I)$ that is \emph{flat} on $I$, i.e.\ bounded by a constant multiple of the barrier $\lambda_{\one_{3I}}(\Xi)$; the inequality \eqref{eq:BE} gives the size of the barrier, and what is missing is flatness.

New:

> Hence the fixed-weight version of Problem~\ref{prob:main} with $w_0=\one_{3I}$ has a positive answer if every $\cH(\Xi)$ has an orthonormal basis in $L^2(3I)$ that is \emph{flat} on $I$, i.e.\ bounded by a constant multiple of the barrier $\lambda_{\one_{3I}}(\Xi)$ (the converse would need $\inf_\Xi\lambda_{\one_{3I}}(\Xi)>0$, which we do not prove); the inequality \eqref{eq:BE} bounds the barrier by $1$, and what is missing is flatness.

### R2 (audit 1), combined with S2 (audit 2) and the first part of O1 (audit 1) — §6, paragraph "The gluing method stops at the scale $n^2$"; `main.tex` l. 530 → l. 530; PDF p. 12

The ten numbers are exactly those of R2, and they agree with the rerun script (below). There are three changes beyond
the numbers:
- S2: "$\eta(n)=\dots$" becomes "$\eta(D)$ at $D=n$ equals $\dots$".
- To remove the ambiguity of the letter, the definition of $\eta(D)$ now says that it is the quantity $\eta$ of
  Proposition 5.1 for these two blocks.
- First part of O1: "So the scale" becomes "So, numerically, the scale".

Old:

> For the Chebyshev blocks of Lemma~\ref{lem:cheb}, let $\eta(D)$ be the column-sum norm of the cross-Gram matrix of two blocks of size $n$ at distance $D$. Numerically (script \texttt{check\_clusters.py}), $\eta(n)=1.040$, $1.498$, $1.995$, $2.751$, $3.714$ for $n=2,4,8,16,32$, and the smallest $D_*$ with $\eta(D)\le1/2$ for all $D\ge D_*$ is $0.905n^2$, $0.841n^2$, $0.733n^2$, $0.707n^2$, $0.691n^2$ for the same $n$. So the scale $n^2$ in Theorem~\ref{thm:C} cannot be lowered within this method (Chebyshev blocks, the weight $W_0$ and the criterion $\eta\le1/2$).

New:

> For the Chebyshev blocks of Lemma~\ref{lem:cheb}, let $\eta(D)$ be the column-sum norm of the cross-Gram matrix of two blocks of size $n$ at distance $D$ (the quantity $\eta$ of Proposition~\ref{prop:glue} for these two blocks). Numerically (script \texttt{check\_clusters.py}), $\eta(D)$ at $D=n$ equals $1.040$, $1.496$, $1.983$, $2.720$, $3.669$ for $n=2,4,8,16,32$, and the smallest $D_*$ with $\eta(D)\le1/2$ for all $D\ge D_*$ is $0.905n^2$, $0.840n^2$, $0.733n^2$, $0.714n^2$, $0.698n^2$ for the same $n$. So, numerically, the scale $n^2$ in Theorem~\ref{thm:C} cannot be lowered within this method (Chebyshev blocks, the weight $W_0$ and the criterion $\eta\le1/2$).

#### Code change: part (6) of `code/check_clusters.py` (with the method of `code_audit1/audit1_gluing_scale.py`)

Revision 0 behaviour:
- D was sampled at 3000 equally spaced points of [0.02n², 3n²], a step of up to 1.02.
- η was printed at the grid point nearest to D = n.
- D_* was the first grid point after the last grid point with η > 1/2.

Revision 1:
- New function `eta_many(n, Ds)`: the existing `cross_block` formula vectorised over D. Against `cross_block` at
  n ∈ {2, 7, 16} and D ∈ {0.3, 5, 77.7, 900}, the maximum deviation is 5.6e−17 (printed). A wrapper `eta1(n, D)`
  evaluates it at a single D.
- η is evaluated at D = n itself.
- D_* is found as follows:
  - scan of [0.02n², 3n²] with step 0.01;
  - every local maximum of the scan after the last sampled crossing of 1/2 that exceeds 0.45 is refined by bounded
    Brent (`scipy.optimize.minimize_scalar`, xatol 1e−9) on the two neighbouring steps;
  - if a refined maximum exceeded 1/2, the crossing would move behind it (none does);
  - the last crossing is located by bisection (`scipy.optimize.brentq`, xtol 1e−10) between the last point with
    η > 1/2 and the next scan point.
- For each n the script also prints:
  - whether η > 1/2 at the start of the scan;
  - the largest local maximum of η after D_*;
  - the largest sampled slope |η(D + h) − η(D)|/h after the last crossing;
  - whether the scan extends past Dg = (2/3)(2K_W n²(n+1))^{2/3} with 3Dg/2 ≥ 2(2n − 1). Beyond Dg, the estimate in
    the proof of Theorem C, η(D) ≤ K_W n²(n+1)(3D/2)^{−3/2}, gives η ≤ 1/2.
- Other code changes: `from scipy.optimize import brentq, minimize_scalar` is imported, and item (6) of the module
  docstring describes the new method.
- Rerun: `timeout 600 nice -n 10 python3 check_clusters.py` (one thread), exit 0, total time 79.3 s (63.0 s in
  revision 0). `code/check_clusters_output.txt` was regenerated.
  - Parts (1)–(5) are byte-identical to revision 0.
  - Part (6) replaces the five old lines (η(D = n) = 1.040, 1.498, 1.995, 2.751, 3.714; D_* = 0.905, 0.841, 0.733,
    0.707, 0.691 n²). It has a four-line description of the method, the deviation check and, for each n, the following
    result line:

```
  n =  2: eta(D) at D = n: 1.040; D* =    3.621 = 0.905 n^2
  n =  4: eta(D) at D = n: 1.496; D* =   13.447 = 0.840 n^2
  n =  8: eta(D) at D = n: 1.983; D* =   46.930 = 0.733 n^2
  n = 16: eta(D) at D = n: 2.720; D* =  182.905 = 0.714 n^2
  n = 32: eta(D) at D = n: 3.669; D* =  714.813 = 0.698 n^2
```

  The largest local maxima of η after D_* are 0.3656, 0.4247, 0.4976, 0.4964 and 0.4989, all below 1/2. The sampled
  slopes after the last crossing are at most 0.52. The scan extends past Dg in every case (Dg = 1.252, 1.108, 1.033,
  0.994 and 0.975 times n²).
- The paper's numbers agree with the script's output, and with `code_audit1/audit1_gluing_scale_output.txt`. For
  n = 32, η at D = n is 3.66852, so 3.669.

### G1 (audit 2) — "smallest open case" removed at three places; the auditor's replacement texts are used verbatim

1. Abstract, `main.tex` l. 46 → l. 46; PDF p. 1.
   - Old: `and isolate the smallest open case, two clusters of $n$ frequencies at distance comparable to $n$, for which we report numerical evidence.`
   - New: `and isolate a basic open case, two clusters of $n$ frequencies at distance comparable to $n$, for which we report numerical evidence.`
2. §1.4, `main.tex` l. 119 → l. 119; PDF p. 3.
   - Old: `whereas the smallest open case concerns gaps of order $n_*$ (Section~\ref{sec:open}).`
   - New: `whereas the open case of Problem~\ref{prob:two} concerns gaps of order $n_*$ (Section~\ref{sec:open}).`
3. §6, `main.tex` l. 522 → l. 522; PDF p. 11.
   - Old: `The smallest configuration not covered by them is the following.`
   - New: `A basic configuration not covered by them is the following (already the point $0$ with multiplicity $n\ge2$ together with the single point $D=n$ is not covered).`

## Adopted optional suggestions

- **O2 (audit 1)**, abstract, first sentence, `main.tex` l. 46 → l. 46; PDF p. 1. The auditor's wording.
  - Old: `could be estimated with an orthonormal basis of $\operatorname{span}\{e^{i\xi_jx}\}_{j\le N}$, after a bounded change of density on the tripled interval, that consists of functions bounded by a constant independent of $N$.`
  - New: `could be estimated with an orthonormal basis of $\operatorname{span}\{e^{i\xi_jx}\}_{j\le N}$, after an appropriate perturbation of the Hilbert space, here a bounded change of density on the tripled interval, that consists of functions bounded by a constant independent of $N$.`
- **O4 (audit 1)**, §1.2, comment (a), `main.tex` l. 85 → l. 85; PDF p. 2.
  - Old: `the proofs in \cite[\S\S2--4]{NOT} also contain $e^{2\pi i\xi x}$.`
  - New: `the proofs in \cite[\S\S2--5]{NOT} also contain $e^{2\pi i\xi x}$.`
  - The same correction was made, for consistency, in Remark 3.3, `main.tex` l. 259 → l. 259; PDF p. 6. Old:
    `In the normalisation $e^{2\pi i\xi x}$ of \cite[\S\S2--4]{NOT},`; new:
    `In the normalisation $e^{2\pi i\xi x}$ of \cite[\S\S2--5]{NOT},`.
  - Check: §5 of the arXiv source of [NOT] ("The $L^p$ bound") uses $e^{-2\pi i\xi_\omega y}$, and audit 1 checked §5 of
    the published version.
- **S3 (audit 2)**, Remark 4.11(b), last sentence, `main.tex` l. 421 → l. 421; PDF p. 9.
  - Old: `and $C_\delta$ decreases from $1.029884$ at $\delta=10^{-4}$ to $1$ at $\delta=2\pi/3$ along these steps.`
  - New: `and $C_\delta$ decreases from $1.029884$ at $\delta=10^{-4}$ along these steps and tends to $1$ as $\delta\to2\pi/3$.`
  - The limit follows from Remark 4.11(a): a → 0, so M_δ/m_δ → 1 and B_δ → 1. The largest step in the script is
    δ = 2.09439 < 2π/3.
- **S1 (audit 2) = O5 (audit 1)**, proof of Lemma 5.4(a), `main.tex` l. 473 → l. 473; PDF p. 10. S1's text.
  - Old: `(a) Watson \cite[\S13.74, inequality (1), p.~447]{Wa} proves`
  - New: `(a) Watson \cite[\S13.74, inequality (1), p.~447 of the 1922 edition]{Wa} proves`
- **S5 (audit 2)**, §6, "What is known about Problem 2", `main.tex` l. 528 → l. 528; PDF p. 12. S5's text, inserted as
  the second sentence of the paragraph.
  - Old: `What is known about Problem~\ref{prob:two} is the following. For $D\ge4.6n^2$`
  - New: `What is known about Problem~\ref{prob:two} is the following. For $n=1$ the multiset $\{0,D\}$ is a progression, covered by Theorem~\ref{thm:A}. For $D\ge4.6n^2$`
- **S4 (audit 2)**, §6, closing list of open questions, `main.tex` l. 552 → l. 552; PDF p. 12. The wording is the
  writer's: "not an instance of Problem 2" replaces S4's "not implied by Problem 2", because neither an implication nor
  its failure is proved. The configuration itself is already named in G1's replacement text at l. 522.
  - Old: `separated sets with separation between $1$ and $\gamma_0$ in the normalisation $e^{i\xi x}$; and Problem~\ref{prob:two}.`
  - New: `separated sets with separation between $1$ and $\gamma_0$ in the normalisation $e^{i\xi x}$; Problem~\ref{prob:two}; and, as a further test case that is not an instance of Problem~\ref{prob:two}, the point $0$ with multiplicity $n\ge2$ together with one point at distance of order $n$.`
- **S2 (audit 2)** and **the first part of O1 (audit 1)**: applied together with R2 above.

## Suggestions not adopted

- **O1, second part** (state in the paper that the estimate of Theorem C gives D_* ≤ (2/3)(2K_W n²(n+1))^{2/3}): this
  adds a new estimate to the paper. Instead, the script checks that its scan extends past this threshold.
- **O3** (§1.4: "open for all gaps below $4.6n_*^2$"): G1's required replacement of the same sentence is used verbatim.
  O3 would restate the open range, and for each fixed n sufficiently small D are covered, non-uniformly, by
  Proposition 3.1 and Lemma 5.6. So it is not a pure correction.
- **S3, optional addition** ("C_δ is decreasing on the whole range"): this is a numerical claim from audit 2's grid,
  not computed by `code/`. The paper keeps "along these steps".
- **S2, renaming η elsewhere**: in §6, η is the quantity of Proposition 5.1, and the text now says so. Renaming the
  other uses of the letter (a frequency in Proposition 3.1 and Lemma 5.2, cluster centres in Theorem C, multisets in
  Proposition 2.8) would touch five statements, so it is not an easy change.
- **Audit 2, §F, last item** ("smallest" in `STATUS.md` l. 31 and in the coordinator's verdict in `AUDIT.md`):
  `STATUS.md` contains no "smallest", and `targets/bounded-onb-exponentials/AUDIT.md` is outside the files this
  revision may edit.

## `STATUS.md`

The following entries were updated:
- revision 1 md5s and page count;
- the [NOT] sections cited ("§§2–5");
- the scope paragraph (the further test case);
- the build note;
- the contents-table rows for Remark 4.11, Remark 6.1, Problem 2 and the §6 gluing paragraph;
- flagged item 3 (the corrected gluing numbers) and item 4 ([Wa], 1922 edition);
- the [Wa] reference line;
- the reproducibility entries of `check_ap_construction.py` (largest step δ = 2.09439) and `check_clusters.py` (part (6)
  and its runtime);
- the audit record (both paper audits and revision 1);
- the status, which is now "revision 1 — awaiting confirmation by both paper auditors".

## Version 2, revision 1 (2026-12-08 23:04 PT, coordinator)
Applied with the auditors' exact texts (`AUDIT_paper_1_v2.md`, `AUDIT_paper_2_v2.md`):
- Remark 6.10(b): "is, numerically, not uniformly bounded (we do not prove this): in part~(6), the maximum of" (audit 2 R1; audit 1 fix 1a).
- §1.3: "The switch appears to be needed" (audit 1 fix 1b).
- Proof of Theorem D: r = r_θ = 0.4296559…; B_g ≤ … = 3.709798… < 3.7098 (audit 1 fix 2).
- Abstract and §1.3: the bounded basis spans the orthogonal complement of the first cluster in the span of both clusters (audit 2 R2 a, b; audit 1 fix 3).
- Remark 6.10(a): n ∈ {2, 3, 4, 8, 16, 64, 256, 1024} (audit 2 R3; audit 1 fix 5).
- §7, last sentence: no bound uniform in D/n for D < 1.56n; for √2 n < D < 1.56n a bound depending on D/n; none for l = n − 1 when D ≤ √2 n (audit 1 fix 4 wording; audit 2 R4).
No other change. Clean build, 18 pp.

## Version 3.1 (00:51 PT, 22 December 2026): the question has been answered in a companion paper

Reason: N187 is solved for a general perturbed inner product, and for two clusters and the localized case also with the weight 1 on 3I (`targets/flat-orthonormal-bases/AUDIT.md`; `paper/bounded-onb-all-frequencies`, cited as [Iv]). The sentences that call these cases open, and the passages on a "missing lemma", are replaced. No theorem, lemma, proof, constant, table entry or script changed. Problem 3 stays as a question about explicit bases. Places of `main.tex` that differ from version 3:

1. *version line.*
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}} \date{Version 3.1, 22 December 2026}`
2. *abstract, end.*
   - Old: `We give complete proofs with explicit constants of the separated case and of several known reductions, and isolate a basic open case, two clusters of $n$ frequencies at distance $D$ comparable to $n$. For it we state a missing lemma, the existence of a flat orthonormal basis of the part of the second cluster orthogonal to the first, show that its kernel condition holds, and report numerical evidence of slow growth of our bases. The general question remains open.`
   - New: `We give complete proofs with explicit constants of the separated case and of several known reductions, and we discuss, with numerical evidence, how far these explicit constructions reach for two clusters of $n$ frequencies at distance $D$ comparable to $n$. The question itself is answered in a companion paper, by a proof that does not give explicit bases: for every finite set of frequencies there is an inner product that lies between constant multiples of those of $L^2(I)$ and $L^2(3I)$ and has an orthonormal basis bounded on $I$ by an absolute constant, and for two clusters one can take the inner product of $L^2(3I)$. The existence of a density with this property for every finite set of frequencies is still open.`
3. *1.2, reading of the question.*
   - Old: `We read the passage of \cite{NOT} as Problem~\ref{prob:main}. Three comments on this reading.`
   - New: `In this paper we read the passage of \cite{NOT} as Problem~\ref{prob:main}. Three comments on this reading, and one on the state of the question.`
4. *1.2, new comment (d).*
   - Old: `so Problem~\ref{prob:main} asks for the removal of the factor $N^{1/2}$.`
   - New: `so Problem~\ref{prob:main} asks for the removal of the factor $N^{1/2}$. (d) \emph{State of the question.} If every inner product $\ip\cdot\cdot_*$ on $\cH(\Xi)$ with $C^{-1}\|v\|_{L^2(I)}^2\le\ip vv_*\le C\|v\|_{L^2(3I)}^2$ is admitted as a perturbation, then the question of \cite{NOT} has a positive answer for all finite multisets $\Xi$, with an absolute constant \cite[Theorem~1]{Iv}. For the weight $w=\one_{3I}$ the following is known \cite[Theorem~4]{Iv}. If $\Xi$ has $N$ points and lies in a union of $k$ intervals of total length at most $KN$, $K\ge1$, then $\cH(\Xi)$ has an orthonormal basis in $L^2(3I)$ that is bounded on $I$ by an absolute constant times $(Kk)^{1/2}$. For every $\Xi$ there is such a basis with the bound $C(1+\log^+(\ell/N))^{1/2}$, where $\ell$ is the length of the shortest interval that contains $\Xi$. So Problem~\ref{prob:main} has a positive answer for the localized case of \cite{NOT} and for two clusters of any sizes at any distance. For general $\Xi$ it is open. The proofs in \cite{Iv} give the existence of the bases, but no formulas and no explicit constants. The present paper is about special sets for which weights and bases can be written down.`
5. *1.3, after Theorem D.*
   - Old: `for the semicircle weight on $3I$ (Proposition~\ref{prop:remainders}); what is missing for Problem~\ref{prob:two} is its orthonormalisation with control on $I$.`
   - New: `for the semicircle weight on $3I$ (Proposition~\ref{prop:remainders}); an explicit orthonormalisation with control on $I$ is not known to us.`
6. *1.3, after Theorem H.*
   - Old: `So a uniform bound for two clusters can fail, if at all, only when both clusters are large: the essential open case is $\min(n,m)\to\infty$, and Problem~\ref{prob:two} is the case $m=n$. The constructions are`
   - New: `The proof gives no bound for $\tilde C(k)$ that is uniform in $k$. By \cite[Corollary~5]{Iv} an absolute constant suffices for all $n$, $m$ and $D$, with the weight $\one_{3I}$ and a basis that is not explicit. The constructions for Theorems~\ref{thm:E}--\ref{thm:H} are`
7. *1.4, Theorem C.*
   - Old: `whereas the open case of Problem~\ref{prob:two} concerns in particular gaps of order $n_*$ (Section~\ref{sec:open}).`
   - New: `whereas Problem~\ref{prob:two} concerns in particular gaps of order $n_*$ (Section~\ref{sec:open}).`
8. *1.4, last paragraph.*
   - Old: `We do not solve Problem~\ref{prob:main}. Its general case, the localized case of \cite{NOT} beyond arithmetic progressions, and the two-cluster case of Problem~\ref{prob:two} below remain open.`
   - New: `The methods of this paper do not solve Problem~\ref{prob:main} beyond the sets in the theorems above. For its present state see comment~(d) in Section~\ref{subsec:formulation}.`
9. *1.6, organisation.*
   - Old: `and Section~\ref{sec:open} discusses the open case of two large clusters, with numerical evidence.`
   - New: `and Section~\ref{sec:open} discusses two large clusters, with numerical evidence.`
10. *title of Section 8.*
   - Old: `\section{The open case}\label{sec:open}`
   - New: `\section{Two large clusters}\label{sec:open}`
11. *Remark 8.1, end.*
   - Old: `the inequality \eqref{eq:BE} bounds the barrier by $1$, and what is missing is flatness.`
   - New: `the inequality \eqref{eq:BE} bounds the barrier by $1$, and what one needs in addition is flatness.`
12. *before Problem 8.2.*
   - Old: `A basic configuration not covered by these results is the following.`
   - New: `A basic configuration not covered by these constructions is the following.`
13. *after Problem 8.2.*
   - Old: `In the notation of Section~\ref{sec:twoclusters} this is the multiset $\Xi_{n,n,D}$. What is known about Problem~\ref{prob:two} is the following. For $n=1$`
   - New: `The answer is yes. By \cite[Corollary~5]{Iv} there is an absolute constant $C$ such that $\cP_{n-1}\oplus e_D\cP_{m-1}$ has, for all $n,m\ge1$ and $D\ne0$, an orthonormal basis in $L^2(3I)$ that is bounded by $C$ on $I$. The proof does not give a formula for the basis. In the rest of this section we describe how far the explicit constructions of this paper reach. In the notation of Section~\ref{sec:twoclusters} the multiset of Problem~\ref{prob:two} is $\Xi_{n,n,D}$. For $n=1$`
14. *after Problem 8.2, constant of Theorem H.*
   - Old: `but the constant $\tilde C(n)$ of Theorem~\ref{thm:H}(b) is not known to be bounded.`
   - New: `but the proof of Theorem~\ref{thm:H}(b) gives no constant that is independent of $n$.`
15. *after Problem 8.2, last sentences.*
   - Old: `(Proposition~\ref{prop:remainders}), but we cannot orthonormalise it with control on $I$. A negative answer to Problem~\ref{prob:two} would give a negative answer to Problem~\ref{prob:main}, since by Proposition~\ref{prop:limits} a positive answer to Problem~\ref{prob:main} with constant $C$ gives $C$-good pairs for all multisets. A positive answer would not settle Problem~\ref{prob:main}: one would also need a mechanism that can be iterated over many clusters without loss in the constant.`
   - New: `(Proposition~\ref{prop:remainders}), but we have no explicit orthonormalisation of it with control on $I$.`
16. *second cluster at distance D >= 1.56n.*
   - Old: `An orthonormal basis of $\operatorname{span}\{r_l:l<n\}$ in $L^2(\mu)$ that is bounded on $[-1/3,1/3]$ by an absolute constant would therefore answer Problem~\ref{prob:two} positively for $D\ge1.56n$, by \eqref{eq:CV}. This is what is missing.`
   - New: `An explicit orthonormal basis of $\operatorname{span}\{r_l:l<n\}$ in $L^2(\mu)$ that is bounded on $[-1/3,1/3]$ by an absolute constant would therefore give an explicit solution of Problem~\ref{prob:two} for $D\ge1.56n$, by \eqref{eq:CV}. We do not have one.`
17. *two large clusters.*
   - Old: `\emph{Two large clusters: what is missing.} By Theorem~\ref{thm:H}(b) the essential open case is that of two large clusters, $\min(n,m)\to\infty$ (for example $m\asymp\log n$, or $m\asymp n$); we discuss $m\asymp n$, which contains Problem~\ref{prob:two}. Both proofs`
   - New: `\emph{Bases that extend a basis of the first cluster.} Both proofs`
18. *before Problem 8.3.*
   - Old: `is about $2.7\cdot10^{-36}$ at $n=64$ (\texttt{equal\_kernel.py}). The following would suffice.`
   - New: `is about $2.7\cdot10^{-36}$ at $n=64$ (\texttt{equal\_kernel.py}). For bases of this form a uniform bound amounts to the following question.`
19. *after Problem 8.3.*
   - Old: `in particular it answers Problem~\ref{prob:two} positively. It is not known to be necessary for Problem~\ref{prob:two}, since a good pair may use another weight. A necessary condition is that`
   - New: `so it would give a second proof of the positive answer to Problem~\ref{prob:two}, with a basis that contains the Chebyshev block of the first cluster. A necessary condition for a positive answer to Problem~\ref{prob:flat} is that`
20. *after Problem 8.3, last sentence.*
   - Old: `We know of no general theorem that produces a bounded orthonormal basis from a bound on the kernel alone, so a solution of Problem~\ref{prob:flat} will presumably have to use the structure of $V$.`
   - New: `A bound on the kernel together with a Bessel inequality for point evaluations gives the existence of bounded orthonormal bases \cite[Theorem~3]{Iv}. An explicit basis of $V$ will presumably have to use the structure of $V$.`
21. *cancellation.*
   - Old: `if this persists, a proof for $m\asymp n$ has to use cancellation in $\sum_kQ_{kj}U_k(t)$,`
   - New: `if this persists, a proof with this basis for $m\asymp n$ has to use cancellation in $\sum_kQ_{kj}U_k(t)$,`
22. *numerical evidence for m=n.*
   - Old: `This is consistent with growth like $c\log n$; the data neither support nor refute a uniform bound.`
   - New: `This is consistent with growth like $c\log n$; the data neither support nor refute a uniform bound for these bases.`
23. *last paragraph.*
   - Old: `This is evidence, not proof, that Problem~\ref{prob:two}, and even its version with the fixed weight $\one_{3I}$, has a positive answer, with bases whose supremum on $I$ is close to the barrier; it says nothing about $N\gg128$, and it does not suggest a construction. The open questions are therefore: Problem~\ref{prob:main} in general; the localized case of \cite{NOT}, $\xi_N-\xi_1\le C_\epsilon N^{1-\epsilon}$, beyond arithmetic progressions; separated sets with separation between $1$ and $\gamma_0$ in the normalisation $e^{i\xi x}$; and Problem~\ref{prob:two}, the case $m=n$ of two large clusters ($\min(n,m)\to\infty$), for which a positive answer to Problem~\ref{prob:flat} would suffice. There, for $D\ge1.56n$ it remains`
   - New: `That bounded orthonormal bases in $L^2(3I)$ exist for two clusters is proved in \cite[Corollary~5]{Iv}. The table is evidence, not proof, for more, namely for bases whose supremum on $I$ is close to the barrier; it says nothing about $N\gg128$, and it does not suggest a construction. \emph{What stays open.} The first question is Problem~\ref{prob:main} for general sets, that is, whether the perturbed inner product can always be given by a weight; this includes separated sets with separation between $1$ and $\gamma_0$ in the normalisation $e^{i\xi x}$. The second one is to find explicit bases where only the existence is known, for instance for localized sets that are not progressions, $\xi_N-\xi_1\le C_\epsilon N^{1-\epsilon}$, and for two large clusters. In the case $m=n$ of Problem~\ref{prob:two}, for $D\ge1.56n$ it remains`
24. *acknowledgment.* The sentence prescribed for new versions replaces the earlier one.
25. *reference.*
   - Old: `\bibitem[La]{La}`
   - New: `\bibitem[Iv]{Iv} Curated by Paata Ivanisvili, \emph{Bounded orthonormal bases for exponential sums with arbitrary frequencies}, companion preprint, 2026. \bibitem[La]{La}`
26. *preamble, line and page breaking only.*
   - Old: `\begin{document}`
   - New: `\emergencystretch=3em \raggedbottom \begin{document}`

`\emergencystretch` and `\raggedbottom` remove the two overfull boxes of 2 pt and the underfull page of version 3.

Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; 29 pages; only `main.tex` and `main.pdf` were copied here.
md5: `main.tex` 2749e3437128f8776eb0e3e5b551539a, `main.pdf` 7c6cd540e6834179322d705d4739d9b1. Version 3, the audited text: `main.tex` 65bc3400fdda55a6ec4150aed4f8e71e, `main.pdf` ae906f60d5a5ea67629b70db9efb15ad.

## Version 3.2 (02:27 PT, 22 December 2026): the main problem is solved, with the weight 1 on 3I

Reason: Theorem U of `targets/flat-orthonormal-bases` (hostile audit and blind reconstruction: VALID; `AUDIT.md` there, 02:21 PT) gives for every finite multiset of frequencies a basis that is orthonormal in L²(3I) and bounded on I by an absolute constant. So Problem 1 of this paper has a positive answer with the weight 1 on 3I, and the sentences of version 3.1 that call it open for general sets are outdated. The companion paper [Iv] (`paper/bounded-onb-all-frequencies`) has this as its main theorem since revision 2; the numbers of its statements changed, so all citations of it are adapted. No theorem, lemma, proof, constant, table entry or script changed. Places of `main.tex` that differ from version 3.1:

1. *version line.*
   - Old: `\date{Version 3.1, 22 December 2026}`
   - New: `\date{Version 3.2, 22 December 2026}`
2. *abstract, end.*
   - Old: `The question itself is answered in a companion paper, by a proof that does not give explicit bases: for every finite set of frequencies there is an inner product that lies between constant multiples of those of $L^2(I)$ and $L^2(3I)$ and has an orthonormal basis bounded on $I$ by an absolute constant, and for two clusters one can take the inner product of $L^2(3I)$. The existence of a density with this property for every finite set of frequencies is still open.`
   - New: `The question itself is answered in a companion paper: for every finite set of frequencies there is a basis that is orthonormal in $L^2$ of the tripled interval, without any change of density, and bounded on $I$ by an absolute constant. The present paper gives explicit densities, bases and constants for special sets of frequencies.`
3. *1.2, comment (d).*
   - Old: `(d) \emph{State of the question.} If every inner product $\ip\cdot\cdot_*$ on $\cH(\Xi)$ with $C^{-1}\|v\|_{L^2(I)}^2\le\ip vv_*\le C\|v\|_{L^2(3I)}^2$ is admitted as a perturbation, then the question of \cite{NOT} has a positive answer for all finite multisets $\Xi$, with an absolute constant \cite[Theorem~1]{Iv}. For the weight $w=\one_{3I}$ the following is known \cite[Theorem~4]{Iv}. If $\Xi$ has $N$ points and lies in a union of $k$ intervals of total length at most $KN$, $K\ge1$, then $\cH(\Xi)$ has an orthonormal basis in $L^2(3I)$ that is bounded on $I$ by an absolute constant times $(Kk)^{1/2}$. For every $\Xi$ there is such a basis with the bound $C(1+\log^+(\ell/N))^{1/2}$, where $\ell$ is the length of the shortest interval that contains $\Xi$. So Problem~\ref{prob:main} has a positive answer for the localized case of \cite{NOT} and for two clusters of any sizes at any distance. For general $\Xi$ it is open. The proofs in \cite{Iv} give the existence of the bases, but no formulas and no explicit constants. The present paper is about special sets for which weights and bases can be written down.`
   - New: `(d) \emph{State of the question.} Problem~\ref{prob:main} has a positive answer. By \cite[Corollary~2]{Iv} there is an absolute constant $C$ such that for every finite multiset $\Xi$ of real numbers $\cH(\Xi)$ has a basis that is orthonormal in $L^2(3I)$ and bounded by $C$ on $I$. So one can take the weight $w=\one_{3I}$ for all $\Xi$, and the Hilbert space need not be perturbed at all. The basis is obtained in \cite{Iv} from the eigenfunctions of a self-adjoint operator that differs from $-i\,d/dx$ by boundary terms, by means of the Carleson--Hunt theorem, and no value of the constant is given. The present paper is about special sets for which other weights lead to bases that can be written down and to explicit constants.`
4. *1.3, after Theorem H.*
   - Old: `By \cite[Corollary~5]{Iv} an absolute constant suffices for all $n$, $m$ and $D$, with the weight $\one_{3I}$ and a basis that is not explicit.`
   - New: `By \cite[Corollary~2]{Iv} an absolute constant suffices for all $n$, $m$ and $D$, with the weight $\one_{3I}$.`
5. *1.4, last paragraph.*
   - Old: `The methods of this paper do not solve Problem~\ref{prob:main} beyond the sets in the theorems above. For its present state see comment~(d) in Section~\ref{subsec:formulation}.`
   - New: `The methods of this paper do not solve Problem~\ref{prob:main} beyond the sets in the theorems above. It is solved in \cite{Iv}; see comment~(d) in Section~\ref{subsec:formulation}.`
6. *Remark 8.1, end.*
   - Old: `Hence the fixed-weight version of Problem~\ref{prob:main} with $w_0=\one_{3I}$ has a positive answer if every $\cH(\Xi)$ has an orthonormal basis in $L^2(3I)$ that is \emph{flat} on $I$, i.e.\ bounded by a constant multiple of the barrier $\lambda_{\one_{3I}}(\Xi)$ (the converse would need $\inf_\Xi\lambda_{\one_{3I}}(\Xi)>0$, which we do not prove); the inequality \eqref{eq:BE} bounds the barrier by $1$, and what one needs in addition is flatness.`
   - New: `We call a basis \emph{flat} on $I$ if it is bounded on $I$ by a constant multiple of the barrier. By \cite[Corollary~2]{Iv} every $\cH(\Xi)$ has an orthonormal basis in $L^2(3I)$ that is bounded on $I$ by an absolute constant; so it is flat if $\lambda_{\one_{3I}}(\Xi)$ is bounded from below. We do not know whether $\inf_\Xi\lambda_{\one_{3I}}(\Xi)>0$.`
7. *after Problem 2.*
   - Old: `The answer is yes. By \cite[Corollary~5]{Iv} there is an absolute constant $C$ such that $\cP_{n-1}\oplus e_D\cP_{m-1}$ has, for all $n,m\ge1$ and $D\ne0$, an orthonormal basis in $L^2(3I)$ that is bounded by $C$ on $I$. The proof does not give a formula for the basis.`
   - New: `The answer is yes. By \cite[Corollary~2]{Iv} there is an absolute constant $C$ such that $\cP_{n-1}\oplus e_D\cP_{m-1}$ has, for all $n,m\ge1$ and $D\ne0$, an orthonormal basis in $L^2(3I)$ that is bounded by $C$ on $I$. The proof does not give a formula for the basis.`
8. *after Problem 3.*
   - Old: `gives the existence of bounded orthonormal bases \cite[Theorem~3]{Iv}.`
   - New: `gives the existence of bounded orthonormal bases \cite[Theorem~5]{Iv}.`
9. *after Table 1.*
   - Old: `That bounded orthonormal bases in $L^2(3I)$ exist for two clusters is proved in \cite[Corollary~5]{Iv}.`
   - New: `That bounded orthonormal bases in $L^2(3I)$ exist for all sets of frequencies is proved in \cite[Corollary~2]{Iv}.`
10. *What stays open.*
   - Old: `\emph{What stays open.} The first question is Problem~\ref{prob:main} for general sets, that is, whether the perturbed inner product can always be given by a weight; this includes separated sets with separation between $1$ and $\gamma_0$ in the normalisation $e^{i\xi x}$. The second one is to find explicit bases where only the existence is known, for instance for localized sets that are not progressions, $\xi_N-\xi_1\le C_\epsilon N^{1-\epsilon}$, and for two large clusters.`
   - New: `\emph{What stays open.} Problem~\ref{prob:main} is solved in \cite{Iv}. What we do not know are bases in closed form and good constants beyond the sets treated here, for instance for localized sets that are not progressions, $\xi_N-\xi_1\le C_\epsilon N^{1-\epsilon}$, for separated sets with separation between $1$ and $\gamma_0$ in the normalisation $e^{i\xi x}$, and for two large clusters.`

Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; 29 pages; only `main.tex` and `main.pdf` were copied here.
md5: `main.tex` 9d84e17c5ebfac74cafae88315ecc5cc, `main.pdf` 4658a7c998825baa1255fdbe145d322a. Version 3.1: `main.tex` 2749e3437128f8776eb0e3e5b551539a. Version 3, the audited text: `main.tex` 65bc3400fdda55a6ec4150aed4f8e71e.
