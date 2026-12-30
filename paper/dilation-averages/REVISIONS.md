Curated by Paata Ivanisvili

# REVISIONS

## Version 1.0, 30 December 2026, 07:17 PT: final

Fixes of both paper audits (A1 = `AUDIT_paper_1.md`, A2 = `AUDIT_paper_2.md`). Every old text occurred exactly once in version 0.9 (md5 243e125b6c987edb5a2ac256e0e0a284). No number of a theorem, lemma, remark or equation has changed; Remark 4.5 is new.

### F0 (A1 issue 7): first line

Old:

```latex
\documentclass{amsart}
```

New:

```latex
% Curated by Paata Ivanisvili
\documentclass{amsart}
```

### F0b (merger): date line

Old:

```latex
\date{Version 0.9 (draft), 30 December 2026}
```

New:

```latex
\date{Version 1.0, 30 December 2026}
```

### F1 (A1 issue 1): new Remark 4.5: for the pair of Example 4.4 the exponent can be put into the map (remark 3 of panel_N104_v3_G)

Old:

```latex
\section{The sharp inequality, and other applications}\label{s:sharp}
```

New:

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
The function $yG'(y)/G(y)$ is nonincreasing on $(0,1)$; its reciprocal is $\frac1n\sum_{i=0}^{n-1}(1-y)^{-i}$. So $G(\delta x)/G(x)$ is nondecreasing in $x$, and for $\varrho=1$ it is equal to $\delta_1$.

In Section~\ref{s:discs} the condition $A\in\cA(C)$ is used in part (a) only through the inequality $|E\cap(0,h]|\le\delta h$ in step (ii). So \eqref{eq:df} for $D_{R+1}$, the set $D_R\cup T_R^{-1}(A)$ and the parameter $\delta_1$ gives $\sum_ip_i|E_i|\le\delta_1(1+c_0k\delta_1^{-2}R^{-1/2})$. Now let the measures $\sum_ip_i\delta_{\omega_i}$ converge to the normalized surface measure on the unit vectors in $\Gamma$. As in part (b) one gets $|K\setminus A|\le\delta_1|K\setminus C|=|\{x\in K:|x|\ge u\}|$ in the limit, because $r(\tau)\,\omega$ has the normalized volume on $K\setminus C$ as its law if $\tau\in[0,1]$ and $\omega$ are uniformly distributed and independent. This is \eqref{eq:sharp} for this pair. The exponent now comes from the change of variables $r(\tau)$. No localization is needed, because $K\setminus C$ is decomposed into segments by the polar coordinates. But \eqref{eq:df} gives again only a mean value of inequalities, $|E_i|\le\delta_1$, that follow from the definition of the core.
\end{remark}

\section{The sharp inequality, and other applications}\label{s:sharp}
```

### F1b (A1 issue 1): Section 6, the question

Old:

```latex
in which \eqref{eq:df} cannot be replaced by the definition of the core, or in which the exponent $1/n$ comes from a change of scale, as for the Brunn--Minkowski inequality, without localization or another proof of Theorem~\ref{thm:pair}?} We do not know a precise form of this question. By Theorem~\ref{thm:dual} every such derivation proves Theorem~\ref{thm:pair} for all pairs $(K,C)$.
```

New:

```latex
and all $K$ in which \eqref{eq:df} cannot be replaced by the definition of the core, or in which the exponent $1/n$ comes from a change of scale, as for the Brunn--Minkowski inequality, and no decomposition into segments is used?} We do not know a precise form of this question. By Theorem~\ref{thm:dual} every such derivation is also a proof of Theorem~\ref{thm:pair} for all pairs $(K,C)$. Remark~\ref{rem:map} shows for one pair that it depends on the presentation from which step the exponent comes.
```

### F1c (A1 issue 1): Section 1.4

Old:

```latex
In this sense Theorem~\ref{thm:main} answers the question in the affirmative only formally.
```

New:

```latex
In this sense Theorem~\ref{thm:main} answers the question in the affirmative only formally. For special pairs, for example a ball in a ball, one can put the exponent into maps like $T_R$ and does not need Theorem~\ref{thm:pair}; but then, too, \eqref{eq:df} can be replaced by the definition (Remark~\ref{rem:map}).
```

### F2 (A1 issues 2, 3; A2 correction 1): Section 1.5, earlier papers

Old:

```latex
\emph{Earlier papers on the same question.} In \cite{Obs} it is shown that formal properties of the operation $A\mapsto A_\delta$ (monotonicity, compatibility with affine maps, restrictions and liftings) do not suffice to derive \eqref{eq:sharp} from \eqref{eq:df} or \eqref{eq:lc}. In \cite{Seg} it is shown for $n\ge2$ that applications of \eqref{eq:df} and \eqref{eq:lc} to other bodies and measures through affine maps, with core points that serve for all $A\in\cA(C)$, do not suffice either, unless some of these measures are close to segments (or the parameter is close to $0$ and a part of the outside of $K$ is left out). There is no contradiction to Theorem~\ref{thm:main}. Its proof uses the definition of the core in order to find core points, the maps $T_R$ are not affine, and one needs a limit of infinitely many applications.
```

New:

```latex
\emph{Earlier papers on the same question.} In \cite{DL} it is shown that averages of \eqref{eq:lc} over liftings of $A$ give no more than \eqref{eq:lc}, and one gap on the line is studied with decompositions of $w$ into log-concave measures, a measure with a monotone density and a remainder. For $0<\kappa<1$ no such decomposition gives the sharp bound for the extremal measure \cite[Theorem~C]{DL}. In \cite{Obs} it is shown that formal properties of the operation $A\mapsto A_\delta$ (monotonicity, compatibility with affine maps, restrictions and liftings) do not suffice to derive \eqref{eq:sharp} from \eqref{eq:df} or \eqref{eq:lc}. In \cite{Seg} it is shown for $n\ge2$ and a pair $(K,C)$ as in Example~\ref{ex:cone} that applications of \eqref{eq:df} and \eqref{eq:lc} to other bodies and measures through affine maps, with one copy of $A$ in each of them and with core points that serve for all $A\in\cA(C)$, do not suffice either, unless some of these measures are close to measures on segments (or the parameter is close to $0$ and a part of the outside of $K$ is left out). With several copies of $A$ this is shown there for finitely many applications that are fixed before $A$.

There is no contradiction to Theorems~\ref{thm:main} and~\ref{thm:pair}. In the proof of Theorem~\ref{thm:main} a disc is added to the preimage of $A$, which is not done for the liftings in \cite{DL}; the definition of the core is used in order to find core points, which is not allowed in \cite{Obs}; and the maps $T_R$ are not affine, as they are in \cite{Seg}. Moreover, one needs a limit of infinitely many applications. In Theorem~\ref{thm:pair} the measure $\lambda_m$ may be larger than $w$ on a part of $K$, while the parts of a decomposition of $w$ are at most $w$; in the proof of Lemma~\ref{lem:needle} this happens on $(\delta u_0,u_0]$.
```

### F2b (A1 issue 2, A2 correction 1): references

Old:

```latex
\bibitem[Fan]{Fan}
```

New:

```latex
\bibitem[DL]{DL} Curated by Paata Ivanisvili, \emph{Deriving dimensional dilation inequalities from the log-concave one: liftings, barriers and gap certificates}, companion preprint, 2026.

\bibitem[Fan]{Fan}
```

### F2c (A2 correction 1): Section 1.5, duality: claim of novelty

Old:

```latex
New, as far as we know, are the use of duality for the operation $A\mapsto A_\delta$ and the step from functions to sets, which has to respect the conditions on all segments at the same time.
```

New:

```latex
New, as far as we know, are Theorem~\ref{thm:dual} and the step from functions to sets, which has to respect the conditions on all segments at the same time. A weak duality for one gap on the line is in \cite[Section~7]{DL}.
```

### F3 (A2 correction 2): Lemma 4.3: credit

Old:

```latex
\begin{lemma}[Borell \cite{Bor}]\label{lem:compact}
```

New:

```latex
\begin{lemma}[Borell {\cite[Theorem~2.2]{Bor}} for $\kappa\le0$]\label{lem:compact}
```

### F3b (A2 correction 2, A1 issue 6): references: Borell

Old:

```latex
Ark. Mat. \textbf{12} (1974), 239--252; see Theorem~2.2, as quoted in \cite{FG}.
```

New:

```latex
Ark. Mat. \textbf{12} (1974), 239--252.
```

### F4 (A1 issue 4, A2 correction 3): Section 1.5: unimodal densities

Old:

```latex
treat general densities on an interval, with one exceptional gap and a decreasing rearrangement.
```

New:

```latex
treat unimodal densities on an interval, with one exceptional gap and a decreasing rearrangement.
```

### F5 (A1 issue 5, A2 correction 4): abstract: supremum

Old:

```latex
we show that the largest value of $w(K\setminus A)$ over all $A$ with $C\subset A_\delta$ is given by a dual problem:
```

New:

```latex
we show that the supremum of $w(K\setminus A)$ over all $A$ with $C\subset A_\delta$ is given by a dual problem:
```

### F6 (A2 correction 5): proof of Lemma 4.2: the measure is finite

Old:

```latex
almost everywhere, with a measure $\eta$ on $(c,c']$. Hence
```

New:

```latex
almost everywhere, with a measure $\eta$ on $(c,c']$. (It is finite, because the density of a $\kappa$-concave measure on a segment is bounded.) Hence
```

### F7 (A2 correction 6): Section 5: sets that are not compact

Old:

```latex
$\mu'$ a log-concave probability measure on $K'$ and $\delta'\in(0,1)$. Let $D\subset K'$
```

New:

```latex
$\mu'$ a log-concave probability measure on $K'$ and $\delta'\in(0,1)$. (The set $K'$ need not be compact; \eqref{eq:lc} holds in this case, too \cite[Theorem~1.1]{BN}.) Let $D\subset K'$
```

### F8 (A2 correction 7): Section 1.5: origin of the localization

Old:

```latex
The reduction to segments goes back to Lov\'asz and Simonovits \cite{LS} and Kannan, Lov\'asz and Simonovits \cite{KLS}.
```

New:

```latex
The reduction to segments originates in the bisection method of Payne and Weinberger (see \cite[p.~56]{BN}); as a localization lemma it is due to Lov\'asz and Simonovits \cite{LS} and Kannan, Lov\'asz and Simonovits \cite{KLS}.
```

### F9 (A1 issue 6): Section 2: minimax theorem

Old:

```latex
By the minimax theorem \cite{Kne,Fan}
```

New:

```latex
By the minimax theorem \cite{Kne}, \cite[Theorem~2]{Fan}
```

### F10 (A1 issue 8): Section 6: other values of kappa

Old:

```latex
The inequality is known for it \cite[Theorem~1.1]{BN}, so by Theorem~\ref{thm:dual} there is a measure $m$ with \eqref{eq:kappa} in this case, too. But we have not written down a proof of this that does not quote \cite{BN}.
```

New:

```latex
The inequality is known for it \cite[Theorem~1.1]{BN}, \cite[Theorem~1]{Fra}, so by Theorem~\ref{thm:dual} there is a measure $m$ with \eqref{eq:kappa} in this case, too. But we have not written down a proof of this that does not quote \cite{BN} or \cite{Fra}.
```

### O1 (optional: A2 O1, as an alternative): proof of Theorem 4.1: the other theorem of Fradelizi and Guedon

Old:

```latex
We integrate over $P$ and get $\int g\,dw\le1-\Phi_\kappa(z)$ for every admissible $g$.
```

New:

```latex
We integrate over $P$ and get $\int g\,dw\le1-\Phi_\kappa(z)$ for every admissible $g$. (Instead of the integral representation one can use \cite[Theorem~2]{FG}, see also \cite[Section~4]{Fra}: the maximum of the affine and weak* continuous function $\nu\mapsto\int g\,d\nu$ on $\cP$ is attained at a measure of one of these two kinds.)
```

### O2 (optional: A2 O2): Theorem 1.3(a): the constant

Old:

```latex
with an absolute constant $c_0$. \textup{(b)}
```

New:

```latex
with the constant $c_0=14$. \textup{(b)}
```

### O3 (optional: A2 O3): Section 1.1: page of the quotation

Old:

```latex
Bobkov and Nazarov write about the converse \cite[Section~1]{BN}:
```

New:

```latex
Bobkov and Nazarov write about the converse \cite[p.~55]{BN}:
```

## Dated note, 30 December 2026, 12:29 PT (version number and status unchanged)

N104 is solved since 12:21 PT by another derivation (`paper/dilation-homogeneous`, draft; `targets/dilation-self-improvement-3/AUDIT.md`). `main.tex` md5 d2a76f32417efb8b401da906b80b5128, before 691c51791f90a7be132b7172d0b471b6. No theorem, no proof and no number of a statement changed; one reference is new. The new sentences were not read by the paper auditors.

**Section 6, first paragraph.** Old:

```latex
it depends on the presentation from which step the exponent comes.
```

New:

```latex
it depends on the presentation from which step the exponent comes.

\emph{Note added on 30~December 2026:} this question is answered in part: \eqref{eq:df}, used for half-space cuts of convex bodies in all higher dimensions and not for sets made from $A$, gives the Brunn--Minkowski inequality for convex bodies, with the exponent $1/n$ by a change of scale, and from it \eqref{eq:sharp}, and no other inequality is used \cite[Theorem~1.1]{Hom}. But the last step is still the known decomposition into segments, a derivation without it is not known, and for the volume alone the Brunn--Minkowski inequality can be quoted in place of \eqref{eq:df}.
```

**References, new entry [Hom].** Old:

```latex
\bibitem[KLS]{KLS}
```

New:

```latex
\bibitem[Hom]{Hom} Curated by Paata Ivanisvili, \emph{The sharp dilation inequality from the dimension-free one: homogeneous measures and a converse}, companion preprint (draft), 2026.

\bibitem[KLS]{KLS}
```

## Dated note, 30 December 2026, 12:48 PT (version number and status unchanged)

`paper/dilation-homogeneous` is final (version 1.0, two independent paper audits, commit feecf0353). `main.tex` md5 6ca2d073145482fc7c7895df994c89a5, before d2a76f32417efb8b401da906b80b5128. One word is removed; no other change. The dated note in the text does not call that paper a draft and stays as it is.

**References, entry [Hom].** Old:

```latex
\bibitem[Hom]{Hom} Curated by Paata Ivanisvili, \emph{The sharp dilation inequality from the dimension-free one: homogeneous measures and a converse}, companion preprint (draft), 2026.
```

New:

```latex
\bibitem[Hom]{Hom} Curated by Paata Ivanisvili, \emph{The sharp dilation inequality from the dimension-free one: homogeneous measures and a converse}, companion preprint, 2026.
```
