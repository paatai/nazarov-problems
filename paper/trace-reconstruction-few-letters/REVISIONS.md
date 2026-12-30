Curated by Paata Ivanisvili

# Revisions: paper/trace-reconstruction-few-letters

## Notes of 29 December 2026, 20:26 PT: a better upper bound for T(n); the paper stays FINAL

1. `main.tex`, line 54 (Section 1.1, after (1.1); inserted)
```
(Note added on 29 December 2026: the upper bound can be replaced by $C_{q,\delta}(\log n)^{2.55}$ \cite[Theorem~1.1]{UB}.)
```
2. `main.tex`, line 115 (Section 1.3, after Corollary 4; inserted)
```
(Note added on 29 December 2026: this is true for every fixed $A>2.55$ \cite[Theorem~1.2]{UB}.)
```
3. `main.tex`, line 486 (references, new entry [UB])
```
\bibitem[UB]{UB} Curated by Paata Ivanisvili, \emph{An improved upper bound for worst-case trace reconstruction}, companion paper, December 2026.
```

No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. `main.tex` md5 `d7a36ba8f5f6e6e5f1b0af57f0323071`, `main.pdf` md5 `bb0a61a741ef4bc7c13a544b9365a8a9`, 12 pages, 16 references. The text before: `main.tex` md5 `a0c7b90d86521fa138715213c29a9a99`, `main.pdf` md5 `fcc062eb950576df65bf8206298a25ed`. The changes are `targets/trace-reconstruction-window-2/pointer_trace-reconstruction-few-letters.diff`.

## Final version (10:41 PT, 22 December 2026), from draft 1 (`main.tex` md5 c94e8f798d99ddfd4b4ed0922a51b010)

Sources: `AUDIT_paper_1.md` (one major finding M1, four minor findings m1–m4) and `AUDIT_paper_2.md` (five minor findings, 1–5). "1.x" is finding x of audit 1, "2.k" is finding k of audit 2. All 10 are applied. No theorem and no step of a proof was changed; the major finding concerns credit.

| Finding | Subject | Treatment |
|---|---|---|
| 1.M1 (major) | earlier work with the same method was not cited: Holenstein–Mitzenmacher–Panigrahy–Wieder 2008 and Grigorescu–Sudan–Zhu 2022 (one scale, single letters); Dudík–Schulman 2003 (nested words, the number of controlled letters is doubled in each step) | applied: Sections 1.2 and 1.4, Remark 6, three new references. The cited statements were compared with the sources again at the merge: Theorem 3.1, (3.8) and Section 3.2 of the first paper, Theorems 2 and 4 of the second one (arXiv version 2), Lemma 11 of the third one (in a text version of the article) |
| 1.m1 | the goal of Chen et al. for k = 2 also follows from the unrefereed lower bound [QLB], Theorem 1.2 | applied: abstract, text after Corollary 3, Section 1.4. The theorem was compared with the text at the merge |
| 1.m2, 2.2 | Section 3.2 (iv): the case Λ = ∅ | the same finding in both audits; one wording |
| 1.m3 | "likelihood ratios, minus 1" | applied |
| 1.m4, 2.5 | Section 1.4, the power three in (1.1): real p; notation of the cited manuscript | applied, in the same paragraph |
| 2.1 | where the polynomials for single letters are small | applied |
| 2.3 | exponent 0 in the proof of Lemma 2.2 | applied |
| 2.4 | Section 6: k < 2^b is not needed for Lemma 3.2 | applied |
| optional, audit 1 | Section 1.6: a talk of Chase on two letters | not applied (optional) |
| optional, audit 2, Section 5 | three letters permit a larger tolerance than single letters | not applied; it has one check only |

## Exact changes (line of the final file; old → new)

**Line 38** (1.m1)
- Old: `For $k=2$ this proves a statement that Chen, De, Lee and Servedio posed as a goal;`
- New: `For $k=2$ this proves a statement that Chen, De, Lee and Servedio posed as a goal and that also follows from a recent unrefereed lower bound for unrestricted estimators;`

**Line 63** (1.M1)
- Old: `see also \cite[Theorem~1.2]{DOS19}.`
- New: `see also \cite[Theorem~1.2]{DOS19}, and Section~\ref{ss:known} for weaker bounds with other words.`

**Line 106** (1.m1)
- Old: (nothing)
- New: `This statement, but not the bound in (b), also follows from the unrefereed text \cite{QLB}; see Section~\ref{ss:known}.`

**Line 122** (1.M1)
- Old: `hold with the weaker bound $\exp(-c(\log n)^2)$, $c=c(k)>0$.`
- New: `hold with the weaker bound $\exp(-c(\log n)^2)$, $c=c(k)>0$; for $k=1$ a bound of this order for explicit words is contained in \cite[Theorem~2]{GSZ22}.`

**Line 126** (2.1, 1.M1)
- Old: `They are proved with polynomials that have coefficients $-1,0,1$ and are small on an arc of the unit circle.`
- New: `They are proved with polynomials that have coefficients $-1,0,1$ and are small in a neighbourhood of the point $1$. Our words for $k=1$, a sign pattern with vanishing moments behind a long run of zeros, are of a known type. Holenstein, Mitzenmacher, Panigrahy and Wieder \cite[Section~3.2]{HMPW08} took the signs of Thue and Morse; then the probabilities of $Y_s=1$ differ by less than every negative power of $n$. Grigorescu, Sudan and Zhu \cite[Theorem~4]{GSZ22} proved bounds for all such patterns.`

**Line 130** (1.m1)
- Old: `\emph{Unrestricted estimators.} By Hoeffding's inequality, $C_k\tau^{-2}\log n$ traces are enough to answer all statistical queries of a fixed size $k$ with tolerance $\tau$, with probability close to one. So the lower bound in \eqref{eq:Tn} implies that the tolerance must be below $n^{-c\log\log n}$ for fixed $k$.`
- New: `\emph{Unrestricted estimators.} By \cite[Theorem~1.2]{QLB}, for every $A>0$ and all large $n$ there are two different words of length $n$ such that the laws of their traces have total variation distance at most $n^{-A}$. So the tolerance of statistical queries of arbitrary size must be below every negative power of $n$.`

**Line 130** (1.m1)
- Old: `Theorem~\ref{thm:main} gives a much smaller tolerance, and its proof does not use \cite{QLB}.`
- New: `By \cite[Theorem~1.1]{QLB} and Hoeffding's inequality the tolerance must even be below $n^{-c\log\log n}$ for fixed $k$. Theorem~\ref{thm:main} gives a much smaller tolerance for few letters, and its proof does not use \cite{QLB}.`

**Line 132** (2.5)
- Old: `\emph{The upper bound in \eqref{eq:Tn}.} In \cite{UQT} the additional factor has the form $(1+\log\mathsf X)^6$, and it enters only in (4.23). The preceding bounds for $(1+R)E_h$ and $(1+R)4^hA_0$ contain $Y^{t+\alpha-1}$ and $Y^{1+\alpha}$, where $t=\log_27.98$ and $\alpha=0.001$.`
- New: `\emph{The upper bound in \eqref{eq:Tn}.} We use the notation of \cite{UQT}. There the additional factor has the form $(1+\log\mathsf X)^6$, and it enters only in (4.23). The preceding bounds for $(1+R)E_h$ and $(1+R)4^hA_0$ contain $Y^{t+\alpha-1}$ and $Y^{1+\alpha}$, where $\mathsf X\le Y\le2\mathsf X$, $t=\log_27.98$ and $\alpha=0.001$.`

**Line 132** (1.m4)
- Old: `This theorem, with the evaluation at a second word as moment functional, separates any two words by the mean of a product of letters of the trace, with an accuracy $\exp(-C_q(\log n)^3)$, and \eqref{eq:Tn} follows.`
- New: `This theorem is stated for all real $p\in(0,1)$. With the evaluation at a second word as moment functional it separates any two words by the mean of a product of letters of the trace, with an accuracy $\exp(-C_q(\log n)^3)$, and \eqref{eq:Tn} follows.`

**Line 134** (1.M1)
- Old: `\emph{The method.} Our words are modelled on \cite{QLB}:`
- New: `\emph{The method.} Nested words of this kind are known from the deck problem, which asks for different words with the same number of occurrences of every subword of length $k$, where the letters of a subword need not be consecutive. By a lemma of Dud\'ik and Schulman \cite[Lemma~11 with $t=1$]{DS03} a sign pattern with $k+1$ vanishing moments leads from two such words for $k$ to two longer ones for $2k+1$. The reason is the same as here: at most one of the smaller words contains more than $k$ of the $2k+1$ letters. For traces our words are modelled on \cite{QLB}:`

**Line 134** (1.m3)
- Old: `there the factors are likelihood ratios of shorter words.`
- New: `there the factors are likelihood ratios, minus $1$, of shorter words.`

**Line 134** (1.M1)
- Old: `Here the deletions themselves produce them.`
- New: `Here the deletions themselves produce them, as in \cite{HMPW08} for single letters.`

**Line 214** (2.3)
- Old: `By Lemma~\ref{lem:nu} each product is at most $(C_qS\sqrt{r/m_0})^r$.`
- New: `For the exponent $0$ the norm is $1$. So by Lemma~\ref{lem:nu} each product is at most $(C_qS\sqrt{r/m_0})^r$.`

**Line 362** (1.m2, 2.2)
- Old: (nothing)
- New: `We may assume that $\Lambda\ne\varnothing$; then $0\notin J$ by (iii).`

**Line 362** (1.m2, 2.2)
- Old: `Its hypotheses hold by \eqref{eq:isolated}, since $0\notin J$ and $r<L\le m_0$.`
- New: `Its hypotheses hold by \eqref{eq:isolated} and by $r<L\le m_0$.`

**Line 443** (2.4)
- Old: (nothing)
- New: `The hypothesis $k<2^b$ of Proposition~\ref{prop:main} is not used in the proof of Lemma~\ref{lem:few}, so it does not matter that $h+1$ may be equal to $2^b$.`

**Line 472** (1.M1)
- Old: (nothing)
- New: `\bibitem[DS03]{DS03} M.~Dud\'ik, L.~J.~Schulman, \emph{Reconstruction from subsequences}, J.\ Combin.\ Theory Ser.~A \textbf{103} (2003), no.~2, 337--348. \bibitem[GSZ22]{GSZ22} E.~Grigorescu, M.~Sudan, M.~Zhu, \emph{Limitations of mean-based algorithms for trace reconstruction at small edit distance}, IEEE Trans.\ Inform.\ Theory \textbf{68} (2022), no.~10, 6790--6801; arXiv:2011.13737 (theorem numbers of the arXiv version). \bibitem[HMPW]{HMPW08} T.~Holenstein, M.~Mitzenmacher, R.~Panigrahy, U.~Wieder, \emph{Trace reconstruction with constant deletion probability and related results}, Proceedings of the 19th Annual ACM-SIAM Symposium on Discrete Algorithms (SODA 2008), 389--398.`
