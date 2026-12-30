# Curated by Paata Ivanisvili
# Usage: python3 fix.py main.tex new_main.tex
# Applies the corrections of n121_AUDIT_paper_td_2.md to a copy of main.tex; every old text must occur exactly once.
P=r'''1a@@In this section we prove Theorem~\ref{t:D}. The letter $C$ denotes positive absolute constants that may change from line to line.
@>In this section we prove Theorem~\ref{t:D}. The proof of the upper bound in (a) and the proof of (b) follow the plan of \cite[Section~8]{Five}, where the same statements are proved for $g$ in place of $b$: contact points with weights, the inequality \eqref{e:N} (it is \cite[Lemma~8.4(b)]{Five}; we give another proof), contact points of small height, a field with quadratic weights, and one inequality for the means. Lemma~\ref{l:div} replaces \cite[Lemma~8.2]{Five}, which is the analogous inequality for the volume. The normalization of the weights and the pointwise inequality \eqref{e:point} are different here. The letter $C$ denotes positive absolute constants that may change from line to line.
@@1b@@For a smooth boundary the lemma follows from the divergence theorem on $\partial K$, since the mean curvature is nonnegative. We also use
@>For a smooth boundary the lemma follows from the divergence theorem on $\partial K$, since the mean curvature is nonnegative. For polytopes and for the fields $(h_K(u)-\ip xu)(x-Nx)$, where $u$ is a unit vector and $N$ is a symmetric matrix with $NK\subset K$, the inequality is \cite[Lemma~2.3]{Five}. We also use
@@2a@@Then $\Delta_n\ge\frac12c_n$; for $n=2$ Eggleston \cite{Egg} and for $n=3$ \cite{N121} proved $\Delta_n=\frac12c_n$, and $\Delta_n>\frac1{\sqrt2}\cdot\frac{n-1}{n+3}$ for $n\ge3$ \cite[Theorem~4]{Five}.
@>Then $\Delta_n\ge\frac12c_n$, and $\Delta_n>\frac1{\sqrt2}\cdot\frac{n-1}{n+3}$ for $n\ge3$ \cite[Theorem~4]{Five}. Eggleston \cite{Egg} proved $\Delta_2=\frac12c_2$. We also have $\Delta_3=\frac12c_3$; the proof in \cite{N121} contains a rigorous computation. In this paper the value of $\Delta_3$ is used only in Theorem~\ref{t:D}(c) for $d=4$.
@@2b@@By \eqref{e:halfc} $\beta_d'>\frac12c_{d-1}$, and $\Delta_{d-1}=\frac12c_{d-1}$. Let $K_j$ be
@>By \eqref{e:halfc} $\beta_d'>\frac12c_{d-1}$, and $\Delta_{d-1}=\frac12c_{d-1}$ by \cite{Egg} for $d=3$ and by \cite{N121} for $d=4$. Let $K_j$ be
@@2c@@problem sheet N121 of a collection of open problems found in the papers of F.~Nazarov, December 2026.
@>problem sheet N121 of a collection of open problems found in the papers of F.~Nazarov, December 2026. The proof of $\Delta_3=\frac12c_3$ is in the folder \texttt{targets/centroid-circumcentre-diameter} of the collection.
@@3a@@For the width in a given direction and for the mean width the sharp constants for $s$ and $i$ are in \cite{Five}.
@>For the width in a given direction and for the mean width the sharp constants for $s$ and $i$ are in \cite{Five}; for the mean width the inequality $|s-i|\le\wb(K)/(2\gamma_d)$, where $\gamma_d$ is the mean width of a segment of length $1$, follows from a theorem of McMullen \cite{McM}.
@@3b@@\bibitem{MRTY}
@>\bibitem{McM}
P. McMullen, \emph{The Hausdorff distance between compact convex sets}, Mathematika \textbf{31} (1984), no.~1, 76--82, DOI 10.1112/S0025579300010676.

\bibitem{MRTY}
@@4@@The bounds $c_{d-1}\le\beta_d\le1-\frac1{2d}$ are in \cite[Section~10]{Five}.
@>The bounds $c_{d-1}\le\beta_d\le1-\frac1{2d}$ are in \cite[Section~10]{Five}, and the limits $\beta_d\to1$ and $\beta_d'\to\frac1{\sqrt2}$ for $d\to\infty$ are in \cite[Theorem~6(c)]{High}.
@@5a@@The constant $\beta_d$ is attained, and we describe the bodies for which this happens.
@>The constant $\beta_d$ is attained, and we prove some properties of the bodies for which this happens.
@@5b@@The last theorem describes the bodies for which $\beta_d$ is attained.
@>The last theorem contains some properties of the bodies for which $\beta_d$ is attained.
@@6@@The proof needs no computer; the explicit numbers in Lemmas \ref{l:loc} and~\ref{l:num} are elementary.
@>The proof for $d\ge8$ needs no computer; the explicit numbers in Lemmas \ref{l:loc}, \ref{l:diff} and~\ref{l:num} are elementary. (For $3\le d\le7$ the proof in \cite{High} uses three digits of the numbers $\cE_m$ and $\cE_m'$, $2\le m\le7$.)
@@7a@@For $n\ge2$ let $c_n$ be the only solution $\gamma\in(0,\frac n{n+1})$ of
@>For $n\ge2$ let $c_n$ be the only solution $\gamma\in(0,\frac n{n+1})$ (see \cite[Section~6.1]{Five}) of
@@7b@@and $c_n=1-\frac{1+o(1)}n$ as $n\to\infty$. Let $\Delta_n$
@>and $c_n=1-\frac{1+o(1)}n$ as $n\to\infty$ \cite[Section~6.1]{Five}. Let $\Delta_n$
@@8@@upper bound $\frac d{d+1}$&$0.750$&$0.800$&$0.834$&$0.858$
@>upper bound $\frac d{d+1}$&$0.75$&$0.8$&$0.833\ldots$&$0.857\ldots$'''
import sys
t=open(sys.argv[1]).read(); src=t; parts=P.split('@@'); fixes=[]
for i in range(0,len(parts),2):
    old,new=parts[i+1].split('\n@>'); new=new.rstrip('\n'); n=src.count(old); line=src[:src.index(old)].count('\n')+1 if n else 0
    fixes.append((parts[i],line,old,new)); assert n==1,(parts[i],n); t=t.replace(old,new)
open(sys.argv[2],'w').write(t)
if __name__=='__main__':
    for a,l,o,n in fixes: print(a,'line',l,'ok')
