# Curated by Paata Ivanisvili
# Replacements proposed by auditor 1 (N104, dilation-averages); every old text must occur exactly once.
import glob, sys, os
R = '/agent/repos/nazarov-problems/'
P = R+'paper/dilation-averages/main.tex'
S = glob.glob(R+'problems/N104-*/problem.tex')[0]
L = []
def rep(key, f, old, new): L.append((key, f, old, new))

rep('1a', P, r"\section{The sharp inequality, and other applications}\label{s:sharp}",
r"""\begin{remark}[the exponent in the map]\label{rem:map}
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

\section{The sharp inequality, and other applications}\label{s:sharp}""")

rep('1b', P, r"in which \eqref{eq:df} cannot be replaced by the definition of the core, or in which the exponent $1/n$ comes from a change of scale, as for the Brunn--Minkowski inequality, without localization or another proof of Theorem~\ref{thm:pair}?} We do not know a precise form of this question. By Theorem~\ref{thm:dual} every such derivation proves Theorem~\ref{thm:pair} for all pairs $(K,C)$.",
r"and all $K$ in which \eqref{eq:df} cannot be replaced by the definition of the core, or in which the exponent $1/n$ comes from a change of scale, as for the Brunn--Minkowski inequality, and no decomposition into segments is used?} We do not know a precise form of this question. By Theorem~\ref{thm:dual} every such derivation is also a proof of Theorem~\ref{thm:pair} for all pairs $(K,C)$. Remark~\ref{rem:map} shows for one pair that it depends on the presentation from which step the exponent comes.")

rep('1c', P, r"In this sense Theorem~\ref{thm:main} answers the question in the affirmative only formally.",
r"In this sense Theorem~\ref{thm:main} answers the question in the affirmative only formally. For special pairs, for example a ball in a ball, one can put the exponent into maps like $T_R$ and does not need Theorem~\ref{thm:pair}; but then, too, \eqref{eq:df} can be replaced by the definition (Remark~\ref{rem:map}).")

rep('2a', P, r"\emph{Earlier papers on the same question.} In \cite{Obs}",
r"\emph{Earlier papers on the same question.} In \cite{DL} it is shown that averages of \eqref{eq:lc} over liftings of $A$ give nothing better than \eqref{eq:lc}, by Jensen's inequality. In \cite{Obs}")
rep('2b', P, r"\bibitem[Fan]{Fan}",
r"""\bibitem[DL]{DL} Curated by Paata Ivanisvili, \emph{Deriving dimensional dilation inequalities from the log-concave one: liftings, barriers and gap certificates}, companion preprint, 2026.

\bibitem[Fan]{Fan}""")

rep('3', P, r"In \cite{Seg} it is shown for $n\ge2$ that applications of \eqref{eq:df} and \eqref{eq:lc} to other bodies and measures through affine maps, with core points that serve for all $A\in\cA(C)$, do not suffice either, unless some of these measures are close to segments (or the parameter is close to $0$ and a part of the outside of $K$ is left out). There is no contradiction to Theorem~\ref{thm:main}. Its proof uses the definition of the core in order to find core points, the maps $T_R$ are not affine, and one needs a limit of infinitely many applications.",
r"In \cite{Seg} it is shown for $n\ge2$ and a pair $(K,C)$ as in Example~\ref{ex:cone} that applications of \eqref{eq:df} and \eqref{eq:lc} to other bodies and measures through affine maps, with one copy of $A$ in each of them and with core points that serve for all $A\in\cA(C)$, do not suffice either, unless some of these measures are close to measures on segments (or the parameter is close to $0$ and a part of the outside of $K$ is left out). With several copies of $A$ this is shown there for finitely many applications that are fixed before $A$. There is no contradiction to Theorem~\ref{thm:main}. In its proof a disc is added to the preimage of $A$, which is not done in \cite{DL}; the definition of the core is used in order to find core points, which is not allowed in \cite{Obs}; and the maps $T_R$ are not affine, as they are in \cite{Seg}. Moreover, one needs a limit of infinitely many applications.")

rep('4', P, r"treat general densities on an interval, with one exceptional gap and a decreasing rearrangement.",
r"treat unimodal densities on an interval, with one exceptional gap and a decreasing rearrangement.")

rep('5', P, r"we show that the largest value of $w(K\setminus A)$ over all $A$ with $C\subset A_\delta$ is given by a dual problem:",
r"we show that the supremum of $w(K\setminus A)$ over all $A$ with $C\subset A_\delta$ is given by a dual problem:")

rep('6a', P, r"By the minimax theorem \cite{Kne,Fan}", r"By the minimax theorem \cite{Kne}, \cite[Theorem~2]{Fan}")
rep('6b', P, r"239--252; see Theorem~2.2, as quoted in \cite{FG}.", r"239--252; see Theorem~2.2.")

rep('7', P, r"\documentclass{amsart}", "% Curated by Paata Ivanisvili\n"+r"\documentclass{amsart}")

rep('8', P, r"The inequality is known for it \cite[Theorem~1.1]{BN}, so by Theorem~\ref{thm:dual} there is a measure $m$ with \eqref{eq:kappa} in this case, too. But we have not written down a proof of this that does not quote \cite{BN}.",
r"The inequality is known for it \cite[Theorem~1.1]{BN}, \cite[Theorem~1]{Fra}, so by Theorem~\ref{thm:dual} there is a measure $m$ with \eqref{eq:kappa} in this case, too. But we have not written down a proof of this that does not quote \cite{BN} or \cite{Fra}.")

rep('S1', S, r"in which the exponent $1/n$ comes from a change of scale, as for the Brunn--Minkowski inequality, without localization or another proof of Theorem~\ref{t:pair}. Theorem~\ref{t:dual} is about bounds and not about proofs, so it does not exclude such a derivation, and we do not know whether there is one.",
r"in which the exponent $1/n$ comes from a change of scale, as for the Brunn--Minkowski inequality, and no decomposition into segments is used. Theorem~\ref{t:dual} is about bounds and not about proofs, so it does not exclude such a derivation, and we do not know whether there is one. (From which step the exponent comes depends on the presentation. For the pair of Theorems~A and~B it can be put into the map: if $T_R$ carries the ring $D_{R+1}\setminus D_R$ along the rays to the volume on $K\setminus C$, then (1.1) with the parameter $(1-u^n)/(1-s^n)$ gives (1.3) for this pair in the limit, without Theorem~\ref{t:pair}. The proof is in the paper. But (1.1) gives again only an average of the definition.)")

txt = {}
for key, f, old, new in L:
    t = txt.setdefault(f, open(f, encoding='utf-8').read())
    if t.count(old) != 1: print('PROBLEM', key, t.count(old)); sys.exit(1)
    txt[f] = t.replace(old, new)
os.makedirs('/tmp/w104/new', exist_ok=True)
for f, name in ((P, 'main'), (S, 'N104')): open(f'/tmp/w104/new/{name}.tex', 'w', encoding='utf-8').write(txt[f])
print('all old texts occur once:', len(L))
