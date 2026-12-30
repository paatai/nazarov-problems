Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Read: paper/dilation-averages/main.tex, version 0.9, md5 243e125b6c987edb5a2ac256e0e0a284 (commit 1c98d6647), and main.pdf, 9 pages; sheet N104, md5 d462206818bb2a71d40f7278a4c56d8e. Auditor 1. Started 2026-12-30 06:54 PT, finished 2026-12-30 07:08 PT. The report of auditor 2 was not opened. (An older report with this file name, on dilation-from-dimension-free 1.1, is in the repository, same md5.)

All theorems, lemmas, propositions, remarks and the example are true as printed, and the proofs are complete. No fatal and no major issue. Three minor issues: the open question in Section 6 is worded so that it contradicts the next sentence, and remark 3 of the panel belongs there (a new Remark 4.5 with proof is written out); the older paper `dilation-lifting` is not mentioned; the result of `dilation-only-segments` is described too broadly. Five cosmetic ones. Every old text occurs exactly once; paper (10 pages) and sheet (12 pages) compile with the new texts, and no number changes.

# N104, paper audit 1 of 2: "From the dimension-free dilation inequality to the sharp one: duality and averages over segments"

## 1. Verdict per item

| item | verdict | what I checked |
|---|---|---|
| (1.4), (1.5), (1.6) | VALID | end points as in [NSV]; x = y; only C in A and one average are used |
| Theorem 1.1 | VALID | A minus core is analytic; C compact in the core; m = 0; limit abs(C) to abs(core); all parameters above delta are available |
| Theorem 1.2 = 4.1 for kappa = 1/n | VALID | also n = kappa = 1, z = 1 |
| Theorem 1.3(a) | VALID | small R; (3.1); (i)-(iii); area of Q_R (factor 3 pi (2+1/R)^(1/2) <= 16.33); X <= 1.125 q; constant 14 |
| Theorem 1.3(b) | VALID | choice of eta by compactness; first j to infinity, then eps to 0; maps depend on m only |
| Theorem 1.4 | VALID | Step 1: M convex and weak* compact, L affine and continuous in m, both sides of the minimax identity, b delta = w(K) >= v; Step 2: (2.1) for all segments and all theta with one j, Fubini |
| Lemmas 2.1, 2.2, Remark 2.3 | VALID | 2.2 also numerically: 0.69 in place of 7 |
| Remark 3.1 | VALID | |
| Theorem 4.1, Lemmas 4.2, 4.3 | VALID | gaps, infinitely many gaps, u_0 = 0, kappa < 0 (density then bounded); chord of Phi; compactness; Choquet, Milman, [FG, Theorem 1] |
| Example 4.4 | VALID | with equality |
| Propositions 5.1, 5.3, Corollary 5.2 | VALID | (b) of 5.1: Borel selection of i(z); beta >= 0 |
| Section 1.4, abstract | VALID (one word, issue 5) | neither too much nor too little is said about what (1.1) contributes |
| Section 6, question | VALID WITH FIX | issue 1 |
| Section 1.5 | VALID WITH FIXES | issues 2, 3, 4 |
| remark 3 of the panel (ball in a ball) | RIGHT, deserves a remark | Section 2 |

## 2. Remark 3 of the panel (catalog/recheck/panel_N104_v3_G.md)

It is right. The core condition with delta_1 = (1-u^n)/(1-s^n) needs that q(r) = (r^n-(r-delta(r-s))^n)/(r^n-s^n) increases. With G(y) = 1-(1-y)^n and x = 1-s/r we have q = G(delta x)/G(x), and (log q)' = (f(delta x)-f(x))/x with f(y) = yG'(y)/G(y). The reciprocal of f is the mean of (1-y)^(-i), i < n, so f is nonincreasing. Steps (i) to (iii) of Section 3.1 use A only through abs(E cap (0,h]) <= delta h; so they hold with delta_1 and any paths. The limit is as in Section 3.2. (Also tested on chords with a program.)

It deserves a remark for two reasons. The paper says that the exponent comes from Theorem 1.2; this is true for the proof that is given, but for this pair the exponent can be put into the map. And the question in Section 6 asks for just such a derivation. The remark does not change the main point: (1.1) again only returns an average of the definition. (With localization the same works for all pairs: if a needle nu with nu(C) = z is parametrized by nu itself, then each gap satisfies the condition with (1-Phi(z))/(1-z), because the slopes of the chords of Phi from (Y, Phi(Y)) to (1,1) decrease in Y. I do not propose this for the paper.)

## 3. Issues

**Issue 1 (minor). Section 6, the question; Section 1.4; new Remark 4.5.** The text asks for a derivation "without ... another proof of Theorem 1.2" and then says that every such derivation proves Theorem 1.2. So the question as printed has the answer no for a trivial reason. "For n >= 2" should be "for n >= 2 and all K", because of Section 2 above.

Old (1a):

```latex
\section{The sharp inequality, and other applications}\label{s:sharp}
```

New (1a):

```latex
\begin{remark}[the exponent in the map]\label{rem:map}
For the pair of Example~\ref{ex:cone} one can put the exponent into the map and into the parameter. Then Theorem~\ref{thm:pair} is not needed. Let
\[
\delta_1:=\frac{1-u^n}{1-s^n},\qquad r(\tau):=\bigl(s^n+\tau(1-s^n)\bigr)^{1/n}\quad(0\le\tau\le1).
\]
For unit vectors $\omega_1,\dots,\omega_k\in\Gamma$ and arcs $L_i$ as in Theorem~\ref{thm:discs}\,(a) let $T_R(z):=r(|z|-R)\,\omega_i$ if $z/|z|\in L_i$. Let $A\in\cA(C)$ and $E_i:=\{\tau\in(0,1]:r(\tau)\,\omega_i\notin A\}$. \emph{We have $|E_i\cap(0,h]|\le\delta_1h$ for $0<h\le1$.} Indeed, let $\varrho:=r(h)$. By \eqref{eq:def} the set of all $r\in[s,\varrho]$ with $r\omega_i\notin A$ has a length of at most $\delta(\varrho-s)$, and $d\tau/dr=nr^{n-1}/(1-s^n)$ is nondecreasing in $r$. Hence, with $G(y):=1-(1-y)^n$ and $x:=1-s/\varrho$,
\[
\frac{|E_i\cap(0,h]|}h\le\frac{\varrho^n-(\varrho-\delta(\varrho-s))^n}{\varrho^n-s^n}=\frac{G(\delta x)}{G(x)} .
\]
The function $yG'(y)/G(y)$ is nonincreasing on $(0,1)$, because its reciprocal is $\frac1n\sum_{i=0}^{n-1}(1-y)^{-i}$. So $G(\delta x)/G(x)$ is nondecreasing in $x$, and for $\varrho=1$ it is equal to $\delta_1$.

In Section~\ref{s:discs} the condition $A\in\cA(C)$ is used in part (a) only through the inequality $|E\cap(0,h]|\le\delta h$ in step (ii). So \eqref{eq:df} for $D_{R+1}$, the set $D_R\cup T_R^{-1}(A)$ and the parameter $\delta_1$ gives $\sum_ip_i|E_i|\le\delta_1(1+c_0k\delta_1^{-2}R^{-1/2})$. Now let the measures $\sum_ip_i\delta_{\omega_i}$ converge to the normalized surface measure on the unit vectors in $\Gamma$. As in part (b) one gets $|K\setminus A|\le\delta_1|K\setminus C|=|\{x\in K:|x|\ge u\}|$ in the limit, because $r(\tau)\,\omega$ has the normalized volume on $K\setminus C$ as its law if $\tau\in[0,1]$ and $\omega$ are uniformly distributed and independent. This is \eqref{eq:sharp} for this pair. The exponent now comes from the change of variables $r(\tau)$. No localization is needed, because $K\setminus C$ is decomposed into segments by the polar coordinates. But \eqref{eq:df} gives again only a mean value of inequalities, $|E_i|\le\delta_1$, that follow from the definition of the core.
\end{remark}

\section{The sharp inequality, and other applications}\label{s:sharp}
```

Old (1b):

```latex
in which \eqref{eq:df} cannot be replaced by the definition of the core, or in which the exponent $1/n$ comes from a change of scale, as for the Brunn--Minkowski inequality, without localization or another proof of Theorem~\ref{thm:pair}?} We do not know a precise form of this question. By Theorem~\ref{thm:dual} every such derivation proves Theorem~\ref{thm:pair} for all pairs $(K,C)$.
```

New (1b):

```latex
and all $K$ in which \eqref{eq:df} cannot be replaced by the definition of the core, or in which the exponent $1/n$ comes from a change of scale, as for the Brunn--Minkowski inequality, and no decomposition into segments is used?} We do not know a precise form of this question. By Theorem~\ref{thm:dual} every such derivation is also a proof of Theorem~\ref{thm:pair} for all pairs $(K,C)$. Remark~\ref{rem:map} shows for one pair that it depends on the presentation from which step the exponent comes.
```

Old (1c):

```latex
In this sense Theorem~\ref{thm:main} answers the question in the affirmative only formally.
```

New (1c):

```latex
In this sense Theorem~\ref{thm:main} answers the question in the affirmative only formally. For special pairs, for example a ball in a ball, one can put the exponent into maps like $T_R$ and does not need Theorem~\ref{thm:pair}; but then, too, \eqref{eq:df} can be replaced by the definition (Remark~\ref{rem:map}).
```

**Issue 2 (minor). Section 1.5.** The third older paper on the same question, `paper/dilation-lifting` (final), is not mentioned; both other papers cite it. Its result (averages over liftings give nothing better than (1.2)) could look like a contradiction to Theorem 1.1.

Old (2a):

```latex
\emph{Earlier papers on the same question.} In \cite{Obs}
```

New (2a):

```latex
\emph{Earlier papers on the same question.} In \cite{DL} it is shown that averages of \eqref{eq:lc} over liftings of $A$ give nothing better than \eqref{eq:lc}, by Jensen's inequality. In \cite{Obs}
```

Old (2b):

```latex
\bibitem[Fan]{Fan}
```

New (2b):

```latex
\bibitem[DL]{DL} Curated by Paata Ivanisvili, \emph{Deriving dimensional dilation inequalities from the log-concave one: liftings, barriers and gap certificates}, companion preprint, 2026.

\bibitem[Fan]{Fan}
```

**Issue 3 (minor). Section 1.5, last paragraph.** Theorem 1(b) of [Seg] is about one copy of A in each application; for several copies only finite families are treated (Theorem 2 there). Both theorems are for one kind of pairs. The reasons why there is no contradiction are different for the three papers.

Old (3):

```latex
In \cite{Seg} it is shown for $n\ge2$ that applications of \eqref{eq:df} and \eqref{eq:lc} to other bodies and measures through affine maps, with core points that serve for all $A\in\cA(C)$, do not suffice either, unless some of these measures are close to segments (or the parameter is close to $0$ and a part of the outside of $K$ is left out). There is no contradiction to Theorem~\ref{thm:main}. Its proof uses the definition of the core in order to find core points, the maps $T_R$ are not affine, and one needs a limit of infinitely many applications.
```

New (3):

```latex
In \cite{Seg} it is shown for $n\ge2$ and a pair $(K,C)$ as in Example~\ref{ex:cone} that applications of \eqref{eq:df} and \eqref{eq:lc} to other bodies and measures through affine maps, with one copy of $A$ in each of them and with core points that serve for all $A\in\cA(C)$, do not suffice either, unless some of these measures are close to measures on segments (or the parameter is close to $0$ and a part of the outside of $K$ is left out). With several copies of $A$ this is shown there for finitely many applications that are fixed before $A$. There is no contradiction to Theorem~\ref{thm:main}. In its proof a disc is added to the preimage of $A$, which is not done in \cite{DL}; the definition of the core is used in order to find core points, which is not allowed in \cite{Obs}; and the maps $T_R$ are not affine, as they are in \cite{Seg}. Moreover, one needs a limit of infinitely many applications.
```

**Issue 4 (cosmetic). Section 1.5.** [BN, Section 4] assumes unimodal densities ("In this section, we ... assume more generally that mu is unimodal").

Old (4):

```latex
treat general densities on an interval, with one exceptional gap and a decreasing rearrangement.
```

New (4):

```latex
treat unimodal densities on an interval, with one exceptional gap and a decreasing rearrangement.
```

**Issue 5 (cosmetic). Abstract.** The supremum need not be attained (Remark 2.3(4)).

Old (5):

```latex
we show that the largest value of $w(K\setminus A)$ over all $A$ with $C\subset A_\delta$ is given by a dual problem:
```

New (5):

```latex
we show that the supremum of $w(K\setminus A)$ over all $A$ with $C\subset A_\delta$ is given by a dual problem:
```

**Issue 6 (cosmetic). Theorem numbers.** I opened Borell 1974: Theorem 2.2 is the weak closedness of the class, with the proof that is printed for Lemma 4.3; the number is right. The theorem of Fan that is used is his Theorem 2 (compact Hausdorff space, arbitrary second set, lower semicontinuous and convex in the first, concave in the second variable).

Old (6a):

```latex
By the minimax theorem \cite{Kne,Fan}
```

New (6a):

```latex
By the minimax theorem \cite{Kne}, \cite[Theorem~2]{Fan}
```

Old (6b):

```latex
239--252; see Theorem~2.2, as quoted in \cite{FG}.
```

New (6b):

```latex
239--252; see Theorem~2.2.
```

**Issue 7 (cosmetic, formal).** The first line of main.tex is missing.

Old (7):

```latex
\documentclass{amsart}
```

New (7):

```latex
% Curated by Paata Ivanisvili
\documentclass{amsart}
```

**Issue 8 (cosmetic). Section 6.** [Fra, Theorem 1] is also stated for all s in (-infinity, 1].

Old (8):

```latex
The inequality is known for it \cite[Theorem~1.1]{BN}, so by Theorem~\ref{thm:dual} there is a measure $m$ with \eqref{eq:kappa} in this case, too. But we have not written down a proof of this that does not quote \cite{BN}.
```

New (8):

```latex
The inequality is known for it \cite[Theorem~1.1]{BN}, \cite[Theorem~1]{Fra}, so by Theorem~\ref{thm:dual} there is a measure $m$ with \eqref{eq:kappa} in this case, too. But we have not written down a proof of this that does not quote \cite{BN} or \cite{Fra}.
```

## 4. Sheet N104

It agrees with the paper (statements, constants, credits). One change, for the same reason as issue 1 (last section, item "A wish without a precise form"):

Old (S1):

```latex
in which the exponent $1/n$ comes from a change of scale, as for the Brunn--Minkowski inequality, without localization or another proof of Theorem~\ref{t:pair}. Theorem~\ref{t:dual} is about bounds and not about proofs, so it does not exclude such a derivation, and we do not know whether there is one.
```

New (S1):

```latex
in which the exponent $1/n$ comes from a change of scale, as for the Brunn--Minkowski inequality, and no decomposition into segments is used. Theorem~\ref{t:dual} is about bounds and not about proofs, so it does not exclude such a derivation, and we do not know whether there is one. (From which step the exponent comes depends on the presentation. For the pair of Theorems~A and~B it can be put into the map: if $T_R$ carries the ring $D_{R+1}\setminus D_R$ along the rays to the volume on $K\setminus C$, then (1.1) with the parameter $(1-u^n)/(1-s^n)$ gives (1.3) for this pair in the limit, without Theorem~\ref{t:pair}. The proof is in the paper. But (1.1) gives again only an average of the definition.)
```

At the merge: "(draft, paper audit pending)".

## 5. Quotations

| source | opened | result |
|---|---|---|
| [BN] | yes, homepage of the first author | quotation on p. 55 exact, with "opposit"; (1.1)-(1.3) and Theorem 1.1 (all kappa in (-infinity, 1]) as used; Sections 4, 5: issue 4 |
| [Fra] | yes, arXiv 0807.0080 | Theorem 1, Section 4 as described; independence of [BN] is stated there |
| [FG] | yes, publisher text | Theorem 1 as used, s in [-infinity, 1/2]; extreme points as in the proof of its Theorem 2 |
| [Bor] | yes, copy of the journal | Theorem 2.2, right |
| [NSV] | yes, arXiv | closed sets, end points, log-concave measures: right |
| [Kne] | no | statement (affine in both variables, one compact convex set) from two surveys on minimax theorems (repub.eur.nl/pub/6558; doi 10.1016/j.ejor.2003.08.013): as used |
| [Fan] | text of the theorem in a search result | Theorem 2, as used |
| [Seg], [Obs], dilation-lifting | yes | Remark 6.1 of [Seg] right; issues 2, 3 |
| [KLS], [LS], [Kla] | bibliographic data (Crossref) | right |

## 6. Formal points

Three runs, 9 pages, same text as main.pdf, no undefined references, no overfull boxes; no label twice, all entries cited. Author line, pdfauthor and acknowledgment in order; no other names of products, no e-mail address. STATUS.md, points 1 to 7: all attacked, nothing found except what is listed above. Program: `n104_AUDIT_paper_1_code/checks.py` (Lemma 2.2, 40,000 cases; Lemma 4.2, 20,000 cases with random closed sets and seven values of kappa; remark 3). Evidence only.

## Log
- 06:54 PT: rules, STATUS.md; reading started.
- 06:55 PT: lines 1-150 (Section 1, Lemmas 2.1, 2.2): (1.4)-(1.6) and both lemmas derived, correct.
- 06:56 PT: Section 2 (Theorem 1.4, minimax with compactness, step from functions to sets, Remark 2.3) derived: correct. Start of Section 3 (small R, (3.1)): correct.
- 06:56 PT: Section 3 (Theorem 1.3 (a), (b)) derived with all constants: correct ((3.2): factor 3 pi (2+1/R)^(1/2) <= 16.33; X <= 1.125 q; c_0 = 14).
- 06:57 PT: Section 4 up to Lemma 4.2 (one segment) derived: correct (gaps, infinitely many gaps, unbounded density cannot occur, kappa < 0, u_0 = 0).
- 06:57 PT: rest of Section 4 (Lemma 4.3, Theorem 4.1 with Choquet, Milman and [FG], Example 4.4) and the proof of Theorem 1.1 derived: correct, with [FG, Theorem 1] as quoted (to be compared with the source).
- 06:58 PT: Sections 5, 6 (Propositions 5.1, 5.3, Corollary 5.2) derived: correct. Whole paper read once. Next: remark 3 of the panel, quotations, older papers.
- 06:59 PT: remark 3 of the panel checked by hand: RIGHT. G(y)=1-(1-y)^n, q = G(delta x)/G(x), x = 1-s/r, elasticity y G'/G decreasing, so q increases to delta_1 = (1-u^n)/(1-s^n); steps (i)-(iii) of Section 3.1 only use |E cap (0,h]| <= delta_1 h. Extends to all pairs with localization (chord slope of Phi: (1-Phi(Y))/(1-Y) <= (1-Phi(z))/(1-z)). Wording problem in Section 6: "without ... another proof of Theorem 1.2" against "every such derivation proves Theorem 1.2".
- 07:00 PT: [Fra] (arXiv 0807.0080) opened: Theorem 1 holds for all s in (-infinity, 1]; Section 4 as described in 1.5; independence of [BN] stated there. [NSV] (arXiv math/0108212) opened: remark on end points is there.
- 07:01 PT: [BN] opened (first author's homepage, 25 pages): Theorem 1.1 for all -infinity < kappa <= 1, quotation on p. 55 exact ("opposit"), (1.1)-(1.3) as in the paper. Section 4 there assumes UNIMODAL densities; the paper says "general densities". 
- 07:01 PT: [FG] opened (publisher text on a paper server): Theorem 1 as quoted (s in [-infinity,1/2], K compact convex, f u.s.c.); the proof of Theorem 2 there quotes "Theorem 2.2 of [2]" = Borell 1974 for the w*-compactness: number correct.
- 07:01 PT: [Bor] opened (copy of the journal PDF): Theorem 2.2 = weak closedness of the s-concave Radon probabilities on a metrizable space: number and content correct; its proof is the one printed for Lemma 4.3.
- 07:02 PT: [Seg] (1.1) and [Obs] (1.1) read again and compared with 1.5: right in substance; the description of [Seg] does not say "one copy of A, or finite families". The third older paper, dilation-lifting, is not mentioned at all (issue). Kneser and Fan, Theorem 2: statements as used (survey of Frenk et al. and the text of Fan).
- 07:03 PT: sheet N104 (md5 d4622068) read completely: agrees with the paper; same wording of the open wish ("without ... another proof of Theorem 1.2"). Decision on remark 3: right, and it deserves a remark (after Example 4.4, number 4.5) and a more careful question in Section 6; text drafted.
- 07:07 PT: build in order (9 pages, same text, no missing labels or citations); main.tex has no first line "Curated by ...". Programs (code folder, checks.py): Lemma 2.2 constant 0.69 <= 7; Lemma 4.2, 20000 cases, no violation; remark 3: monotonicity and core condition on chords confirmed. Texts are being written.
- 07:08 PT: report final.
