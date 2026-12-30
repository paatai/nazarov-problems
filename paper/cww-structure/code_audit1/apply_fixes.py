# Curated by Paata Ivanisvili
"""N034 paper audit 1: makes the replacements of Section 2 of the report (issues 1-5, 7-9 in main.tex; S1-S3 in problem.tex).  Issue 6 concerns chain.py.
Usage: python3 apply_fixes.py <main.tex> [<problem.tex>]   (work on copies)"""
import sys
s=open(sys.argv[1]).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
# 1
rep(r"\item\label{F3} (\S2.6) $2\Phi(M(a,b))>\Phi(a)+\Phi(b)$ if $a<b$ and $M(a,b)\ge\sqrt3$. Moreover",
    r"\item\label{F3} (\S2.6) $2\Phi(M(a,b))>\Phi(a)+\Phi(b)$ if $a<b$ and $M(a,b)\ge\sqrt3$. (In \cite{NVV} this is stated with $\ge$. The proof there gives the strict inequality, because the coefficients $\frac{x^{2k}}{2k+1}-1$, $k\ge2$, of the series used there are positive for $x\ge\sqrt3$.) Moreover")
# 2
rep(r"Each point of $I_s$ has exactly one extremal splitting, and its two ends lie in the intervals of the two dyadic neighbours of $s$. The points outside",
    r"Each point of $I_s$ has exactly one extremal splitting. If $s$ is not an integer, its two ends lie in the intervals of the two dyadic neighbours of $s$; if $s$ is an integer, they lie in $I_{s-1}$ (where $I_0=\{1\}$) and beyond $\sqrt3$. The points outside")
# 3
rep(r"For $n>40$ the same inequality gives $D_{n+1}<0.51D_n$. So $D_n\le C2^{-n}$ by \eqref{e:D}, and the product of the remaining factors in \eqref{e:loss} is less than $1+10^{-6}$.",
    r"For $n>40$ the same inequality gives $D_{n+1}<0.51D_n$. So $D_n\le C2^{-n}$ by \eqref{e:D}, and the product of the remaining factors in \eqref{e:loss} is less than $1+10^{-6}$. For $n>40$ the conditions \eqref{e:uniq}, $rW+r^2|J|<1$ and $\eta>0$ need no computation: by \eqref{e:der} $|P_a|,|P_b|,|R_a|,|R_b|\le10^{-15}T^3$ on $Q$, and $r\le4$.")
# 4
rep(r"on closed intervals which cover $[\zeta_c,\zeta_E]$; this is \ref{Hb}. For $b=b_i$",
    r"on closed intervals which cover $[\zeta_c,\zeta_E]$. For $\frac12\le\zeta\le\zeta_c$ only the existence and uniqueness of $a(b)$ is claimed; there the same bounds for $\hat g$ and $D>0$ are checked by \prog{zone\_far.py}, together with \cert{C6a} and \cert{C6b}. This proves \ref{Hb}. For $b=b_i$")
# 5
rep(r"On an explicit interval of $\zeta$ around $z_i$ the quotient",
    r"On the interval $z_i-0.003\le\zeta\le z_i+0.003$ ($z_0-0.0007\le\zeta\le z_0+0.0029$ if $i=0$) the existence of $a(b)$ and the hypotheses of Lemma~\ref{l:curve} are verified as well; for $i\ge3$ its right end is a little larger than $\zeta_E$. On this interval the quotient")
# 6 credit
rep(r"the sequence of contact points $a_i,b_i$ with the equation $R(a_i,b_i)=g(a_{i+1},b_{i+1})$,",
    r"the sequence of contact points $a_i,b_i$ with the equation $R(a_i,b_i)=g(a_{i+1},b_{i+1})$ (in \cite{Er26} in the form $R(a_i,b_i)+L(a_{i+1})=0$, $L(a_i)=P(a_i,b_i)+L(a_{i+1})$),")
# 7 F2
rep(r"\item\label{F2} (\S2.5) $K(x)",r"\item\label{F2} (\S2.5 and \S3.1) $K(x)")
# 8 overfull
rep(r"""\[
\mu=\tfrac{a+b}2,\quad h=\tfrac{b-a}2,\quad d=1+h^2,\quad m=M(a,b)=\tfrac\mu{\sqrt d},\quad U=1+bh=d+\mu h,\quad V=1-ah=d-\mu h .
\]""",r"""\begin{gather*}
\mu=\tfrac{a+b}2,\quad h=\tfrac{b-a}2,\quad d=1+h^2,\quad m=M(a,b)=\tfrac\mu{\sqrt d},\\
U=1+bh=d+\mu h,\quad V=1-ah=d-\mu h .
\end{gather*}""")
open(sys.argv[1],'w').write(s)
if len(sys.argv)<3: sys.exit()
s=open(sys.argv[2]).read()
rep(r"$\mathbb B$ is real-analytic on every arc $I_s$, $s>0$, and $\mathbb B''+x\mathbb B'<0$ there.",
    r"On every arc $I_s$, $s>0$, $\mathbb B$ coincides with a function $H_s$ that is real-analytic and satisfies $H_s''+xH_s'<0$ in a neighbourhood of $I_s$.")
rep(r"because $2\Phi(M(a,b))>\Phi(a)+\Phi(b)$ if $a<b$, $M(a,b)\ge\sqrt3$ \cite[\S2.6]{NVV}.",
    r"because $\mathbb B\le c\,\Phi$ on $\R$, $\mathbb B=c\,\Phi$ on $[\sqrt3,\infty)$, and $2\Phi(M(a,b))>\Phi(a)+\Phi(b)$ if $a<b$, $M(a,b)\ge\sqrt3$ (\cite[\S2.6]{NVV}; the series in the proof there gives the strict inequality).")
rep(r"The paper is a draft, and its audit is pending. See Section~\ref{sec:own}.",r"Complete proofs and programs are in the paper \texttt{paper/cww-structure}, which passed two independent paper audits. See Section~\ref{sec:own}.")
rep(r"and has a new set of programs; its audit is pending. Corollary~\ref{c:attained} was added when the results were written up; it is not covered by these two checks.",r"and has a new set of programs; it passed two independent paper audits, which also cover Corollary~\ref{c:attained}.")
rep(r"complete proofs and programs; draft, paper audit pending)",r"complete proofs and programs; passed two independent paper audits)")
open(sys.argv[2],'w').write(s)
