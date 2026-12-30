Curated by Paata Ivanisvili

# INTEGRATION: target `small-exceptional-sets` (problem N234; 29 December 2026, 17:56 PT)

Note, 29 December 2026: the paper is final. The sentences on the best order of B in Sections 2 and 3, and points 1 to 3 of Section 7, are superseded; see `paper/small-exceptional-sets/CHANGES_merge.md`.

Contents: 1. state of the checks; 2. entry for `problems.yaml`; 3. lines for `catalog/openness/*`; 4. notes for other sheets and for the older papers; 5. lines for the project lists; 6. files; 7. points for the coordinator; 8. the new sheet text, every changed place as a LaTeX block.

## 1. State of the checks

N234 has passed both checks: hostile audit A (29 December 2026, 4:04 PM PT, all claims valid) and blind reconstruction B (level 2; 29 December 2026, 5:52 PM PT, md5 b27fa7216abdf415fd152d3690773bde, Theorems 1 and 2, Corollary 3 and the rate proved). Blind reconstruction A was not finished and is not used. **Solved: yes** (29 December 2026, 17:56 PT). Record: `AUDIT.md` of this target.

The rate B(x) = C(log log(1/x))²/log(1/x), which is better than the one in the audited text, was found independently by the blind reader and by the writer of the paper, with the same filter kernel.

## 2. `problems.yaml`, entry N234 (complete; replaces the present entry)

Parsed with a YAML parser; the fields from `slug` to `solution_citation`, `openness_file` and the four old `status_refs` are unchanged. `recorded_commit` has to be filled in at the commit.

```yaml
- id: N234
  slug: tur-n-s-lemma-with-exponent-b-e-n-b-0-0-when-e-h
  title: Turán's lemma with exponent B(|E|)n, B(0+)=0, when E has small measure
  area: Problems from Nazarov's own problem page
  catalog_ids:
  - W001-Q6
  source: F. Nazarov, Unsolved problems (web page, archived 2006–2010)
  source_short: Nazarov (web page)
  year: 2008
  literature_status: PARTIALLY SOLVED
  solution_citation: ''
  our_status: 'verified (passed hostile audit and blind reconstruction) — solved: yes, for all real frequencies and all measurable E at the same time, and the term o(n) of the question is not needed. There is an absolute function B with B(x) → 0 as x → 0 such that sup_I|P| ≤ e^{B(|E|)n}·sup_{I∖E}|P| for all n ≥ 1, all sums P of n exponentials with real frequencies and complex coefficients, and all measurable E ⊂ I = [0, 1]. One can take B(x) = C·(log log(1/x))²/log(1/x) for x ≤ 1/10, with an absolute constant C. The same holds for the L^q norms, 0 < q < ∞, with a constant that depends on q; this is an estimate of the kind that Nazarov asks for in the closing remark (i) of his preprint of 1995, with a weaker rate than on the circle (a rate linear in |E| is not possible on an interval). The only theorem that the proof quotes is Nazarov''s Turán lemma for measurable sets (1993). Method: P is filtered around a point of the frequency axis, scale by scale. The set where the filtered sum exceeds a suitable level keeps its measure at all but C(β) scales, however many scales there are, and at these it keeps a fixed proportion; the decay of every filter is adapted to the jump of the levels. New as far as we can tell. Open: the best order of B, between 2√x (Chebyshev polynomials) and the function above; it is not even known whether B(x) = O(x^c) for some c > 0; a linear rate for the value at the centre of an interval; complex exponents. Earlier results stay on the sheet, because they have better rates in special cases (Λ is the spread of the frequencies): the exponent 7.2·max{|E|^{1/2}, (Λ|E|/(n−1))^{1/3}}·(n−1) if this maximum is at most 1/2, and the sharp rate log((1+√x)/(1−√x)) for Λ = o(n); powers of |E| for a fixed number of polynomial-like clusters of frequencies and for dense progressions of clusters of size o(n); up to a power of n as a factor, C·(m|E|)^{1/3}·n for unions E of m intervals and C·max{|E|^{1/4}, (Λ|E|²/n)^{1/6}}·n for all measurable E; C·(m|E|)^{1/2}·n with the factor (30n²)^m for unions of m intervals; and the linear exponent C·n·|E| for all measurable E ⊂ [2/5, 3/5]. The last one follows from a Turán inequality across a gap in the middle, |f(0)| ≤ C·n·e^{C·n·a}·max_{a≤|x|≤1}|f(x)| for 0 < a ≤ 1/2 and complex exponents, which G. Halász expected in 1983. The sup form is equivalent to an L² concentration form and to its version at the centre of an interval. The paper on the general theorem is a draft (paper audit pending); the two papers on the special cases are final'
  openness_file: catalog/openness/W001_unsolved_page.md
  status_refs:
  - label: 'G. Halász, in: Studies in Pure Mathematics (1983) — settles the case of an interval E, with B(x) = O(√x); expects a linear rate for a gap in the middle (p. 260)'
    url: https://doi.org/10.1007/978-3-0348-5438-2_24
    locator: Thm 1
  - label: R. Zhang, arXiv:2607.10501 (accepted at SODA 2027) — another proof for an interval E; extrapolation bound for k-term sums with real frequencies
    url: https://arxiv.org/abs/2607.10501
    locator: Thm 1.1
  - label: 'L. Lorch, D. Russell, On some contributions of Halász to the Turán power-sum theory, II, in: Constructive Theory of Functions (Varna 1987), Sofia 1988 — for an interval E the best exponent found in print (3.3·n√a in place of 6·n√a), with a complete proof'
    url: https://www.math.bas.bg/mathmod/Proceedings_CTF/CTF-1987/files_CTF-1987/CTF-1987-297-304.pdf
    locator: Cor. 2.1
  - label: 'P. Borwein, T. Erdélyi, Math. Ann. 316 (2000) — real exponents only: the value at the centre of an interval is at most e^(cn|E|) times the supremum outside E, for every measurable E of small measure'
    url: https://doi.org/10.1007/s002080050003
    locator: Thm 2.1
  - label: 'F. L. Nazarov, Algebra i Analiz 5 (1993), no. 4, 3–66 — the Turán lemma for measurable sets, with a constant A > 1 in the base; the only theorem that our proof quotes'
    url: https://www.mathnet.ru/php/archive.phtml?issue=4&jrnid=aa&option_lang=eng&volume=5&wshow=issue&year=1993
    locator: Thm 1.5
  papers:
  - small-exceptional-sets
  - turan-small-sets
  - turan-small-sets-2
  target: small-exceptional-sets
  progress: full
  result: solved
  short_title: 'Turán''s lemma with a small exceptional set: sup_I|P| ≤ e^{B(|E|)n}·sup_{I∖E}|P| with B(0+) = 0, for all real frequencies, all measurable E and all n, also in L^q; the best order of B is open'
  keywords:
  - Turán lemma
  - exponential sums
  - Remez inequality
  - small exceptional sets
  - level sets
  - multi-scale filtering
  - Nikolskii inequality
  - sharp constants
  - Chebyshev polynomials
  - gap in the middle of an interval
  - unions of intervals
  recorded: '2026-12-29 17:56 PT'
  recorded_commit: 'to be filled in by the coordinator'
```

## 3. Lines for `catalog/openness/*`

`catalog/openness/W001_unsolved_page.md`, block **W001-Q6**, at the end (after the update of 2026-12-22, 06:30 PT):

```markdown
- **Update 2026-12-29 (17:56 PT):** answered affirmatively by this project, for all real frequencies and all measurable E at once, and without the term o(n): sup_I|P| ≤ e^(B(|E|)n)·sup_(I∖E)|P| for all n ≥ 1, with an absolute function B, B(0+) = 0; for example B(x) = C(log log(1/x))²/log(1/x) for x ≤ 1/10. The same holds for the L^q norms, 0 < q < ∞ (hostile audit and blind reconstruction; `targets/small-exceptional-sets/AUDIT.md`). The only quoted theorem is Nazarov's Turán lemma for measurable sets. Still open: the best order of B, between 2√x and this function; the expected bound e^(A(n−1)√ε) is not proved. No solution in the literature was found (searches of 29 December 2026: web, arXiv). Literature status unchanged: PARTIALLY SOLVED (intervals E, Halász 1983).
```

The counts at the top of that file are counts of the literature status; they do not change.

`catalog/openness/E1_uncertainty.md`, block **P017** (note; no catalogued question), at the end:

```markdown
- **Update 2026-12-29 (17:56 PT):** remark (i) is answered by this project in the form asked for, with φ(ε) → 0: ‖p‖_(L^q(I)) ≤ e^(C_q·ψ(ε)·n)·‖p‖_(L^q(E)) for all 0 < q ≤ ∞, all real frequencies and all measurable E ⊂ I with μ(I∖E) = ε·μ(I), ε ≤ 1/10, where ψ(ε) = (log log(1/ε))²/log(1/ε) (`targets/small-exceptional-sets/AUDIT.md`, sheet N234). The Remez-type rate √ε is not proved. Remark (ii) is not touched.
```

## 4. Notes for other sheets and for the older papers

**Other sheets.** No other sheet names N234. One sentence is useful on the sheet **N129** (sharp constant in Turán's lemma), at the end of its paragraph *Open*; it does not change the status of N129:

```latex
For measurable sets $E$ that are close to $I$ the inequality holds with a base close to $1$: $\sup_I|p|\le e^{B(1-|E|/|I|)\,n}\sup_E|p|$ with
$B(0+)=0$, for all real frequencies (theorem on the sheet N234). So for the constants $A_n^{\rm meas}$ only ratios $|I|/|E|$ that stay away from $1$ matter. The theorem gives no information on the value of $A$.
```

**`paper/turan-small-sets`** (version 2.1, final) and **`paper/turan-small-sets-2`** (version 1, final). One sentence for each STATUS.md, as a dated line at the top:

```markdown
Note, 29 December 2026, 17:56 PT: the question (Problem Q) has been answered: yes, for all pairs (P, E), with B(x) = C(log log(1/x))²/log(1/x) and ε_n = 0 (`paper/small-exceptional-sets`, Theorem 1.1). The sentences "the question remains open" in this paper describe the state of 22 December 2026. The rates of this paper for its special classes are better and are not superseded.
```

If the texts of the two final papers are to be changed at all, one dated note is enough. In the first paper after the note of 22 December at the end of its Section 1.5, in the second one at the end of its Section 1.3:

```latex
\emph{Note added on 29 December 2026.} Problem~Q has a positive answer for all pairs $(P,E)$, with $B(x)=C(\log\log\frac1x)^2/\log\frac1x$ for $x\le\frac1{10}$ and with
$\eps_n=0$; see Curated by Paata Ivanisvili, \emph{Tur\'an's lemma with a small exceptional set}, companion preprint, December 2026, Theorem~1.1. The better rates that the present paper proves for special classes
are not contained in that result.
```

In both abstracts the sentence "The question remains open." should then read "The question has been answered in the meantime; see the note at the end of Section 1.5" (second paper: "Section 1.3").

## 5. Lines for the project lists (README, REPORT, OPEN_STATUS, PROGRESS)

- Problem table: N234 — **solved: yes** (29 December 2026, 17:56 PT); short title as in Section 2.
- Paper list: *Turán's lemma with a small exceptional set* (`paper/small-exceptional-sets/main.pdf`) | N234 | 15 pages | draft, paper audit pending.
- Progress line: "2026-12-29 17:56 PT — N234 SOLVED (W001-Q6; small-exceptional-sets: hostile audit A and blind reconstruction B both VALID): the answer to problem 6 of Nazarov's page is yes, sup_I|P| ≤ e^{B(|E|)n} sup_{I∖E}|P| with B(0+) = 0 for all real frequencies, all measurable E and all n; also in L^q. Paper draft written, 15 pages."

## 6. Files

All files are in `exchange/integration/n234/` with the same relative paths as in the repository.

Created:
- `paper/small-exceptional-sets/main.tex`, `main.pdf`, `STATUS.md`
- `paper/small-exceptional-sets/code/`: `check_constants.py`, `check_levels.py`, `check_tools.py` and their three output files (evidence only; the paper does not depend on them)
- `targets/small-exceptional-sets/AUDIT.md`, `targets/small-exceptional-sets/INTEGRATION.md`

Changed (complete new version, built from the sheet with md5 f04faea43c1953c7dac013d637b8a0ae):
- `problems/N234-tur-n-s-lemma-with-exponent-b-e-n-b-0-0-when-e-h/problem.tex`, `problem.pdf`

To be copied by the coordinator into `targets/small-exceptional-sets/`: `constructor_A.md`, `audit_hostile_A.md`, `blind_statements_A.md`, the level 2 statements (`blind_inputs/n234_blind_statements_level2.md`; suggested name `blind_statements_B_level2.md`) and `n234_blind_reconstruction_B.md` as `blind_reconstruction_B.md`.

Not touched: `problems.yaml`, `README.md`, `REPORT.md`, `OPEN_STATUS.md`, `PROGRESS.md`, `STATE.md`, `catalog/openness/*`, the sheet N129, the two older papers.

## 7. Points for the coordinator

1. **Two paper audits are pending.** The points to attack are listed in `paper/small-exceptional-sets/STATUS.md`, Section 3. The header of the sheet and the last lines of its section "Our progress" say "draft, paper audit pending"; both places have to be changed when the audits are finished.
2. **What has been read by one reader only:** the proof that the better rate holds for all n ≥ 1 without an error term (Proposition 8.1 of the paper: the auditor's argument with powers of P, with the new x(β)), and the second case in the proof of the L^q form (small n). The answer to the question and the rate for n → ∞ do not depend on them.
3. **Archive.** The Internet Archive refused access on 29 December 2026 (error 429), so the quotations from Nazarov's page and from his preprint of 1995 could not be compared again; they are copied from the present sheet and from `paper/turan-small-sets`.
4. **Sheet N129 and the two older papers** are not changed; the proposed sentences are in Section 4.
5. New bibliographic datum: Yu–Huang, SIAM J. Control Optim. 64 (2026), no. 6, pages 4623–4646 (Crossref); it is in the sheet and in the paper.

## 8. New sheet text for N234: every changed place

The complete new file is `problems/N234-tur-n-s-lemma-with-exponent-b-e-n-b-0-0-when-e-h/problem.tex`; it differs from the present one only in the following places. Everything else is unchanged, in particular the rest of items (i)–(viii), the proofs of (vii) and (viii), and the rest of Section 2.

### S0. First lines (TeX comments)

Replaces

```latex
% Nazarov problem collection, problem N234 (catalog id W001-Q6).
```

New text:

```latex
% Curated by Paata Ivanisvili
% Nazarov problem collection, problem N234 (catalog id W001-Q6).
```

### S1. Preamble

Replaces

```latex
\newtheorem*{question*}{Question}
```

New text:

```latex
\newtheorem*{question*}{Question}
\newtheorem*{theorem*}{Theorem}
```

### S2. Header, line ``Our progress''

Replaces the text from

```latex
\textbf{Our progress:} verified (passed hostile audit and blind reconstruction); partial result: if the freque ...
```

to

```latex
... 2.1; versions~1 and~2 passed two independent paper audits each) --- see the section \emph{Our progress} below.
```

New text:

```latex
\textbf{Our progress:} verified (passed hostile audit and blind reconstruction); solved --- yes (29 December 2026, 5:56 PM PT): for all real frequencies and all
measurable $E$ at the same time, and even without the term $o(n)$, there is an absolute function $B$ with $B(x)\to0$ as $x\to0$ such that
$\sup_I|P|\le e^{B(|E|)n}\sup_{I\setminus E}|P|$ for all $n\ge1$. One can take $B(x)=C(\log\log\frac1x)^2/\log\frac1x$ for $x\le\frac1{10}$. The same holds for the
$L^q$ norms, $0<q<\infty$. The best order of $B$ remains open; it lies between $2\sqrt x$ and this function. Items (i)--(viii) below contain earlier results
with better rates for special classes: bounded spread of the frequencies, clusters of frequencies, few intervals, sets in the middle of $I$, sets with small
neighbourhoods. Two papers on these classes are final; the paper on the general theorem is a draft (paper audit pending) --- see the section \emph{Our progress} below.
```

### S3. Section 2, the last three items

Replaces the text from

```latex
\item \emph{Literature.} For general measurable $E$ no result with $B(0+)=0$ was found (searches of 6~Dec 2026 ...
```

to

```latex
$B(x)=Ax$ in the periodic setting.
```

New text:

```latex
\item \emph{Literature.} For general measurable $E$ no result with $B(0+)=0$ was found in the literature (searches of 6~Dec 2026 in arXiv and
MathOverflow; re-checks of 21~Dec and 29~Dec 2026).
\item \emph{Most recent confirmation of openness} (general $E$, before the theorem of the next section): the 1995 remark above; the December 2026 check found no proof of the
expected bound $e^{A(n-1)\sqrt\varepsilon}$ for complex coefficients ($\varepsilon=|E|/|I|$), and the 2026 paper
\cite{Fri} does not address it. That expected bound is still not proved.
\item \emph{Best known results now:} $2\sqrt x\,(1+o(1))\le B_{\mathrm{opt}}(x)\le C(\log\log\frac1x)^2/\log\frac1x$ for general $E$ and $x\le\frac1{10}$, by the theorem of the next section; in print
there is only $B_{\mathrm{opt}}(x)\le\log A+O(x)$ with $A=316$. Better rates in special cases:
$B(x)=O(\sqrt x)$ when $E$ is an interval \cite{Hal83}, $B(x)=O(x)$ when $E\subset[\frac25,\frac35]$ (item~(vii) of the next section), and a rate $O((m|E|)^{1/3})$ for unions of $m$ intervals (item~(viii) there);
$B(x)=Ax$ in the periodic setting.
```

### S4. Section 3, beginning: theorem, outline of the proof, status of the checks; new first sentence of the list (i)--(viii)

Replaces the text from

```latex
\section{Our progress}
```

to

```latex
spread of its frequencies, let $x=|E|$, and let $L(x)=\log\frac{1+\sqrt x}{1-\sqrt x}=2\sqrt x\,(1+O(x))$.
```

New text:

```latex
\section{Our progress}
verified (passed hostile audit and blind reconstruction) --- solved: the answer is yes (29 December 2026, 5:56 PM PT).

\subsection*{The answer to the question}
\begin{theorem*}
There is an absolute constant $C$ such that for all $n\ge1$, all $P(t)=\sum_{k=1}^nc_ke^{i\rho_kt}$ with $c_k\in\C$ and $\rho_k\in\R$, all
$x\in(0,\frac1{10}]$ and all measurable $E\subset I$ with $|E|\le x$,
\[
\sup_I|P|\ \le\ \exp\Bigl\{\frac{C\,(\log\log\frac1x)^2}{\log\frac1x}\,n\Bigr\}\ \sup_{I\setminus E}|P| .
\]
For every $q\in(0,\infty)$ the same holds with the norms of $L^q(I)$ and $L^q(I\setminus E)$ in place of the suprema, with a constant $C_q$ in place of $C$.
\end{theorem*}
\noindent For $|E|>\frac1{10}$ one can use Nazarov's theorem. So there is a nondecreasing function $B:(0,1)\to(0,\infty)$ with $B(0+)=0$ such that
$\sup_{I\setminus E}|P|\ge e^{-B(|E|)n}\sup_I|P|$ for all $n\ge1$, all $P$ and all measurable $E\subset I$ with $0<|E|<1$. There is no condition on the frequencies, on
the structure of $E$, or on the relation between $n$, $|E|$ and the spread. The question has the answer yes, and the term $o(n)$ is not needed. The statement for the
$L^q$ norms gives an estimate of the kind that the closing remark (i) of the 1995 preprint asks for, but with a weaker rate than on the circle; a rate that is linear in $|E|$ is not possible on an interval, by the lower bound in
Section~\ref{sec:prev}.

\medskip
\noindent\emph{Outline of the proof} (details in the paper \texttt{paper/small-exceptional-sets}). The only quoted result is Nazarov's Tur\'an lemma for measurable sets \cite[Theorem~1.5]{Naz93}. Let $0<\beta<1$ and
$\sup_{I\setminus E}|P|=1$. One shows that
\[
\sup_I|P|\ \le\ C\,n^{5/2}e^{3\beta n}\qquad\text{if }|E|\le x(\beta),\qquad\text{where}\quad\log\frac1{x(\beta)}\le\frac C\beta\Bigl(\log\frac e\beta\Bigr)^2 .
\]
For $n\ge C\beta^{-1}\log\frac e\beta$ the power of $n$ is harmless. For smaller $n$ one applies the inequality $\sup_I|f|\le Cm^{3/2}\|f\|_{L^2(I)}$ for sums $f$ of $m$ exponentials to $f=P^k$ with
$k\approx C\beta^{-1}\log\frac e\beta$. The theorem follows if $\beta$ is chosen as a function of $x$. The statement for $L^q$ follows from the theorem for the sup norm and Chebyshev's inequality.

\emph{Filtered sums.} Fix a point of the frequency axis, the centre. Let $w_j=KnQ^j$ for $0\le j\le J$, where $K$ and $Q$ are bounded by powers of $1/\beta$, and $w_J$ exceeds the distances of all frequencies from the
centre. From fine to coarse one constructs sums $P_J=P$ and $P_j=P_{j+1}*\nu_j$. The filter $\nu_j$ keeps the frequencies at distance at most $2w_j$ from the centre and removes those at
distance at least $Qw_j$; its $L^1$ norm is at most $1+\frac\kappa{16}$ with $\kappa=c\beta$, and it decays like $\exp\{-(M_jw_j|\tau|/H)^{1/2}\}$ with $H\approx\beta^{-2}$. Let $\lambda_J=0$, and let $\lambda_j\ge0$ be the smallest number such that
each of the functions $|P_J|,\dots,|P_j|$ is larger than $e^{\lambda_j}$ on a set of measure at most $\varrho=\varrho(\beta)$ only (up to small intervals at the ends of $I$). The difference $P_{j+1}-P_j$ has $z_j$
terms, $\sum_jz_j\le2n$, and it is at most $2e^{\lambda_j}$ outside a set of measure $2\varrho$; so by Nazarov's theorem it is at most $e^{\lambda_j+Cz_j}$ on all of $I$. The numbers $M_j$ are
chosen by a continuity argument such that $M_j=\max\{z_j,\lambda_j-\lambda_{j+1}\}$; hence $\sum_jM_j\le Cn$.

\emph{High level sets persist.} (1)~If $g=\mu-\lambda_j$ is large compared with $z_j$, then $|P_{j+1}|>\exp\{\mu-2e^{-g/2}\}$ at all points where $|P_j|>e^\mu$. No measure is lost, and the number of
such steps does not matter. (2)~In a critical step, that is, if $\mu-\lambda_j\le\Gamma M_j$ with $\Gamma\approx C\log\frac e\beta$, one has $|\{|P_{j+1}|>e^{\mu-\kappa M_j}\}|\ge\vartheta\,|\{|P_j|>e^\mu\}|$, where $\vartheta$ is a power of
$\beta$. For the proof, let $|P_j(t)|>e^\mu$. Since $P_j=P_{j+1}*\nu_j$, there is a peak: a point $s$ with $\log|P_{j+1}(s)|=\mu-\kappa M_j+X$, $X>0$, and $|t-s|\le HX^2/(M_jw_j)$. The same peak is present in
$P_{j-l}$, where $2^l\approx X/M_j$, and $P_{j-l}$ has the much smaller exponential type $Q^{1-l}w_j$. A mean value inequality for $\log|P_{j-l}|$ shows that $\log|P_{j+1}|>\mu-\kappa M_j$ on a set near $s$ whose measure
is comparable with $|t-s|$. A covering lemma completes the proof. (3)~By averaging over $\mu\in[\frac{\beta n}2,\beta n)$ one finds a level for which at most $C\beta^{-1}\log\frac e\beta$ steps are critical, and for which
all losses in the level are small compared with the gaps $\mu-\lambda_j$.

\emph{Conclusion.} If $\lambda_0\ge\beta n$, then $|P_j|>e^\mu$ on a set of measure larger than $\varrho$ for some $j$, and by (1)--(3) $|P|>1$ on a set of measure at least $2x(\beta)$. This is a contradiction. So
$|P_0|\le e^{\beta n}$ outside a set of measure $\varrho$. Since $P_0$ has the exponential type $KQn$, it follows that $|P_0|\le e^{2\beta n}$ in the interior of $I$, for every centre, and $P$ is a combination of at most $3n$
such sums. The ends of $I$ are reached with a weak form of the theorem of Hal\'asz quoted in Section~\ref{sec:prev}; it is derived from Nazarov's theorem in a few lines. \hfill$\square$

\medskip
\noindent\emph{Checks.} The theorem passed a hostile audit (29 December 2026, 4:04 PM PT) and a blind reconstruction (29 December 2026, 5:52 PM PT); the blind reader was given the statements of three key lemmas, without
their proofs. The audited text had the weaker rate $C(\log\log\frac1x/\log\frac1x)^{1/2}$ and a term $o(n)$, and it quoted the theorem of Hal\'asz and a Nikolskii-type inequality. The better rate was found
independently by the blind reader and by the writer of the paper. The auditor found short arguments that make the term $o(n)$ and the two quoted results unnecessary; two further readers checked them.

\noindent\emph{Known and new.} The question, the theorem that is used, and the theorem on the circle are Nazarov's. The case of an interval $E$ is due to Hal\'asz. Filters of de la Vall\'ee-Poussin type,
products of sinc functions, mean values of $\log|P|$ and covering lemmas are standard tools. New as far as we can tell: the theorem for all measurable sets $E$ and all real frequencies, and the scheme of
its proof (level sets that persist at all but a bounded number of scales, and filters whose decay is adapted to the jumps of the levels).

\subsection*{Earlier results with better rates for special classes}
The following results were obtained before the theorem; they passed their own checks, see the audit records at the end of this section. That one can take some $B$ with $B(0+)=0$ in all these cases is now contained in the theorem. The rates below are better and are not contained in it.
\begin{quote}
For $P(t)=\sum_{k=1}^nc_ke^{i\rho_kt}$ let $\Lambda=\max_k\rho_k-\min_k\rho_k$ be the
spread of its frequencies, let $x=|E|$, and let $L(x)=\log\frac{1+\sqrt x}{1-\sqrt x}=2\sqrt x\,(1+O(x))$.
```

### S5. Item (i), last sentence

Replaces the text from

```latex
$\epsilon_n=0$. Consequently, a family of counterexamples with $\sup_{I\setminus E}|P|\le e^{-cn}\sup_I|P|$ fo ...
```

to

```latex
must have $\Lambda|E|\ge\min\{\frac18,(c/7.2)^3\}(n-1)$.
```

New text:

```latex
$\epsilon_n=0$. Consequently, if $\sup_{I\setminus E}|P|\le e^{-cn}\sup_I|P|$ with $c>0$ and $|E|<\min\{\frac14,(c/7.2)^2\}$, then
$\Lambda|E|\ge\min\{\frac18,(c/7.2)^3\}(n-1)$.
```

### S6. Item (vii), sentence on the question

Replaces the text from

```latex
1983 (``A gap in the middle'' in Section~\ref{sec:prev}), and it answers the question of this sheet (problem~6 ...
```

to

```latex
remark of his preprint of 1995) for some sets $E$. By $C$ we denote absolute constants.
```

New text:

```latex
1983 (``A gap in the middle'' in Section~\ref{sec:prev}), and it answers the question of this sheet (problem~6 of Nazarov's page and the closing
remark of his preprint of 1995) for some sets $E$, with a linear rate. By $C$ we denote absolute constants.
```

### S7. Item (vii), paragraph ``Not covered''

Replaces the text from

```latex
\emph{Not covered:} general measurable sets $E$ that come near the ends of $I$, or that have positive density  ...
```

to

```latex
point of $|P|$; item (viii) treats some of them.
```

New text:

```latex
\emph{Not covered} by this linear rate: general measurable sets $E$ that come near the ends of $I$, or that have positive density at all distances from a maximum
point of $|P|$; item (viii) treats some of them, with other rates.
```

### S8. Item (viii)(c), last sentence

Replaces the text from

```latex
$30\,n^2e^{6\sqrt{2\rho}\,n}$. The converse follows by scaling.
```

to

```latex
\end{itemize}
```

New text:

```latex
$30\,n^2e^{6\sqrt{2\rho}\,n}$. The converse follows by scaling. By the theorem at the beginning of this section both statements are true. In the central version one may expect a linear rate
$B(x)=Cx$; this is known for sets $X\subset[-\frac15,\frac15]$, by (vii).
\end{itemize}
```

### S9. Paragraph ``Open''

Replaces the text from

```latex
\noindent\emph{Open:} the question itself. It asks for one function $B$ for all real frequencies and all measu ...
```

to

```latex
Mechanism: around a point
```

New text:

```latex
\end{quote}

\noindent\emph{Open.} The question of the source is answered. What remains open is quantitative.
\begin{itemize}
\item \emph{The best order of $B$.} Let $B_\infty(x)$ be the upper limit, as $n\to\infty$, of $\frac1n$ times the logarithm of the largest possible quotient $\sup_I|P|/\sup_{I\setminus E}|P|$ with $|E|\le x$. Then
$\log\frac{1+\sqrt x}{1-\sqrt x}\le B_\infty(x)\le C(\log\log\frac1x)^2/\log\frac1x$ for $x\le\frac1{10}$. Is $B_\infty(x)=O(\sqrt x)$? It is not even known whether $B_\infty(x)=O(x^c)$ for some $c>0$. The proof allows about $\beta^{-1}\log\frac e\beta$ critical steps, and
in each of them the measure of the set may go down by a factor that is a power of $\beta$; this gives the logarithms. For quadratic and Cantor-type sets of frequencies, small fixed $|E|$ and general measurable $E$, a case that was open before, no better rate than that of the theorem is known.
\item \emph{A linear rate at the centre.} Is $|f(0)|\le Cn^Ce^{C|X|n}\sup_{[-1,1]\setminus X}|f|$ for all $n$-term sums $f$ with real frequencies and all measurable $X\subset[-1,1]$ with $|X|\le\frac12$? By the argument of (viii)(c), with $\rho=|E|^{2/3}$, this would give $B_\infty(x)=O(x^{1/3})$.
\item \emph{Complex exponents.} The proof of the theorem uses that the frequencies are real. Complex exponents $\lambda_k$, with the additional factor $e^{\max_k|\mathrm{Re}\,\lambda_k|}$, were not studied.
\item The theorem says nothing about the best constant $A$ in Nazarov's lemma (problem N129).
\end{itemize}
The conditions that a family of counterexamples would have to satisfy, which stood here in earlier versions of this sheet, are in Section~12 of the first and in Theorem~1.7 of the second paper named below. There is no such family.

\medskip
\noindent Mechanism of (i)--(v): around a point
```

### S10. After the proofs: checks and records

Replaces the text from

```latex
Audit records: \texttt{targets/turan-small-sets/AUDIT.md} (first and second pass; for item (vi) the last secti ...
```

to

```latex
... Paata Ivanisvili, \emph{Tur\'an's lemma with small exceptional sets: partial results on a question of Nazarov}
```

New text:

```latex
Audit records: \texttt{targets/small-exceptional-sets/AUDIT.md} (the theorem);\\
\texttt{targets/turan-small-sets/AUDIT.md} (first and second pass; for item (vi) the last section);\\
\texttt{targets/halasz-gap-inequality/AUDIT.md} (item (vii));\\
\texttt{targets/turan-small-sets-3/AUDIT.md} (item (viii)).\\
Paper on the theorem: Curated by Paata Ivanisvili, \emph{Tur\'an's lemma with a small exceptional set}
(\texttt{paper/small-exceptional-sets/main.pdf}, version~1, 15~pp.; draft, paper audit pending). The two papers named next contain earlier results. That the question has a positive answer for their special classes is now a
consequence of the theorem, but their rates are better and remain of interest.\\
Paper: Curated by Paata Ivanisvili, \emph{Tur\'an's lemma with small exceptional sets: partial results on a question of Nazarov}
```

### S11. Bibliography, item YH26 (pages added)

Replaces

```latex
(2026), no.~6, DOI~10.1137/25M181605X; arXiv:2607.17505.
```

New text:

```latex
(2026), no.~6, 4623--4646, DOI~10.1137/25M181605X; arXiv:2607.17505.
```
