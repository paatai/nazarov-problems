# Curated by Paata Ivanisvili
# Applies the corrections of n017_AUDIT_paper_dcs_1.md (issues 1-12 and the optional items marked O) to a COPY of main.tex
# (md5 5b9741ac7294dff3ba3d0ab716eff352). Usage: python3 apply_corrections.py main.tex out.tex [--optional]
import sys,hashlib
src,out=sys.argv[1:3]; opt='--optional' in sys.argv
t=open(src,encoding='utf-8').read()
assert hashlib.md5(t.encode()).hexdigest()=='5b9741ac7294dff3ba3d0ab716eff352','other version of main.tex'
def rep(tag,a,b):
    global t
    assert t.count(a)==1,(tag,t.count(a),a[:70]); t=t.replace(a,b); print('ok',tag)
# 1, 12 (abstract)
rep('1',r'''We determine all such quadratic forms for every homogeneous multiplier operator with a smooth symbol in $\R^n$, $n\ge2$, for the vector of the Riesz transforms and for individual Haar multipliers. There are so few of them that the pointwise inequality holds only for trivial pairs of weights. So the criterion has no analogue of the same form for these operators. For larger systems, for example all Riesz transforms of order two in $\R^3$, such conditions are not trivial, but they are only sufficient.''',
r'''We determine all such quadratic forms for every homogeneous multiplier operator in $\R^n$, $n\ge2$, whose symbol is smooth and not constant, for the vector of the Riesz transforms, and for the Haar multipliers with coefficients $\pm1$ whose signs change infinitely often at almost every point. There are so few of them that the pointwise inequality holds only for trivial pairs of weights. So for these operators the criterion has no analogue of the same form, that is, with quadratic forms in $f$ and the images of $f$ under the given operators. For some larger systems this is different: for the system of all Riesz transforms of order two in $\R^3$ such conditions are not trivial, but they are only sufficient.''')
rep('12',r'for $p=2$ these are the two usual tests. Without a doubling measure',r'for $p=2$ these are the two usual tests, with norms over all of $\R^n$. Without a doubling measure')
# 2
rep('2a',r'''A certificate for $T$ and $u,v$ exists if and only if there are constants $b,C$ with $v\le b\le Cu$ a.e.
\end{theorem}''',r'''A certificate for $T$ and $u,v$ exists if and only if there are constants $b,C$ with $v\le b\le Cu$ a.e. This remains true if only some of the $R_j$, at least one, have the weight $v$, for example if $\diag(Cu,-v,0,\dots,0)$ is used in Definition~\textup{\ref{def:annihilator}(b)}.
\end{theorem}''')
rep('2b',r'give $v\le-\alpha\le Cu$ a.e. The affine function',r'give $v\le-\alpha\le Cu$ a.e.; for this the entry of one $R_j$ with the weight $v$ is enough. The affine function')
rep('2c',r'not even for one weight $u=v$. For one operator the difference',r'''not even for one weight $u=v$. In the cases (i) and (ii) of Theorem~\ref{thm:one} there is no certificate even for $u=v=1$. This has a simple reason: the annihilators are constant, so a certificate with $v\ne0$ would express $\int|Tf|^2\,dx$ as a linear combination of $\int f^2\,dx$ and $\int f\,Tf\,dx$, and this is not possible. For one Riesz transform this defect disappears if the other Riesz transforms are admitted as auxiliary operators, but then, too, there is a certificate only for $v\le b\le Cu$ (Theorem~\ref{thm:riesz}). Certificates for one operator with further auxiliary operators are not excluded if $n\ge3$; see Section~\ref{ss:notexcluded}.

For one operator the difference''')
# 3
rep('3',r'''The identities behind the annihilators in Theorem~\ref{thm:riesz} are Rellich identities for the half-space (Remark~\ref{rem:killing}).''',
r'''The identities behind the annihilators in Theorem~\ref{thm:riesz} are Rellich identities \cite{Rel} for the half-space (Remark~\ref{rem:killing}). For the Hilbert transform the identities $\int\ip{NF}F\,dx=0$ with \eqref{eq:NH} and $h=1/\Phi'$, where $\Phi$ is a conformal map of the half-plane onto the domain above a Lipschitz graph, are proved in this way in \cite[Theorem~1.2]{CNS} and are used there for weighted estimates.''')
rep('3 bib',r'\bibitem[CS]{CS1}',r'''\bibitem[CNS]{CNS} M.~J.~Carro, V.~Naibo, and M.~Soria-Carro, \emph{Rellich identities for the Hilbert transform}, J. Funct. Anal. \textbf{286} (2024), no.~4, 110271, \doi{10.1016/j.jfa.2023.110271}; arXiv:2405.02725.
\bibitem[CP]{CP} D.~Cruz-Uribe and C.~P\'erez, \emph{On the two-weight problem for singular integral operators}, Ann. Sc. Norm. Super. Pisa Cl. Sci. (5) \textbf{1} (2002), no.~4, 821--849.
\bibitem[CS]{CS1}''')
rep('3 bib2',r'\bibitem[S08]{Sad08}',r'''\bibitem[R]{Rel} F.~Rellich, \emph{Darstellung der Eigenwerte von $\Delta u+\lambda u=0$ durch ein Randintegral}, Math. Z. \textbf{46} (1940), 635--636, \doi{10.1007/BF01181459}.
\bibitem[S08]{Sad08}''')
# 4
rep('4a',r'''Cotlar and Sadosky asked for an extension of their results to $\R^n$ \cite[last remark]{CS75}. We found no theorem that excludes a condition of this kind. Sadosky writes''',
r'''In a paper on one measure Cotlar and Sadosky call it ``the most important question'' to extend their results to $L^p$ and $\R^n$ \cite[Section~5, remark~(e)]{CS75}. We found no theorem that excludes a condition of this kind. Cruz-Uribe and P\'erez write in the introduction of \cite{CP} that the results of Cotlar and Sadosky ``do not extend to higher dimensions or more general operators''; no proof is given there. In the introduction of \cite{CMP} it is said that the condition ``does not readily extend to higher dimensions and general singular integrals''. Sadosky writes''')
rep('4b',r'''; this explains why the method fails. In the introduction of \cite{CMP} it is said that the condition ``does not readily extend to higher dimensions and general singular integrals''. Ba''',r'''; this explains why the method fails. Ba''')
# 5 - 11
rep('5',r'By Theorem~\ref{thm:one} there is none without auxiliary operators if $a\ne0$.',r'By Theorem~\ref{thm:one} there is none without auxiliary operators, not even for $a=0$.')
rep('6a',r'For larger systems in $\R^n$, $n\ge3$, this rigidity fails, and certificates are of use.',r'For some larger systems in $\R^n$, $n\ge3$, this rigidity fails, and certificates are of use.')
rep('6b',r'For systems of more operators in $\R^n$, $n\ge3$, there are more annihilators, and they are of use for weights.',r'For systems of more operators in $\R^n$, $n\ge3$, there can be more annihilators, and they can be of use for weights.')
rep('7',r'are not uniformly bounded \cite[Proposition~12.4]{IT}.',r'are not uniformly bounded \cite[Proposition~12.4 and Remark~12.5(b)]{IT}.')
rep('8',r'and finite systems of iterated Riesz transforms.',r'''and finite systems of iterated Riesz transforms. (If $1,m_1,\dots,m_M$ are linearly dependent, one applies the theorem to a maximal linearly independent subsystem that contains an operator $T_j$, not a multiple of the identity, with the weight $v$: if one inserts the relations, a certificate becomes an annihilator $N'$ of the subsystem with $v\le N'_{jj}$.)''')
rep('9',r'for each of the $D$ terms $m_P^i\xi_\eta^i$ in place of $X_\eta(P)$, and if',r'for each of the $D$ terms $m_P^i\xi_\eta^i$ in place of $X_\eta(P)$ (and with the sum over all $\eta\in P$, as in \cite[(6.1)]{IT}), and if')
rep('10',r'of the components of $\operatorname{curl}\operatorname{curl}A$.',r'of the components of the tensor $\operatorname{curl}(\operatorname{curl}A)^{\mathsf T}$.')
rep('11a',r'For \emph{one} doubling measure there are two earlier results.',r'For \emph{one} doubling measure we know of two earlier results.')
rep('11b',r'it needs smooth kernels, but no hypothesis on the maximal function',r'it needs smooth kernels with \eqref{eq:WN}, but no hypothesis on the maximal function')
if opt:
    rep('O-a',r'The tests are global, that is, the norms',r'''The proof shows more: under the hypotheses of the theorem the tests imply the quadratic $A_p$ condition \eqref{eq:Ap}, \eqref{eq:Apdual}. So this condition is necessary for the boundedness, although the kernel may vanish; without a doubling measure this is false, for example for one Riesz transform and $\sigma=w=$ surface measure on $\{x_i=0\}$, $n\ge2$. The tests are global, that is, the norms''')
    rep('O-b',r'So for the Beurling--Ahlfors transform, where $|m|=1$,',r'For the line $\re(\beta z)=c$, $\beta\in\C$, $c\in\R$, they are given by $\ip{NF}F=b\,(2\re(\beta\,\overline f\,Tf)-2c|f|^2)$. So for the Beurling--Ahlfors transform, where $|m|=1$,')
    rep('O-c',r'''over the cylinder $\{|x_1|<1,\ x_2^2+x_3^2<\delta^2\}$.''',r'''over the cylinder $\{|x_1|<1,\ x_2^2+x_3^2<\delta^2\}$, first in $x_1$; for almost all $(x_2,x_3)$ the line of integration avoids $0$.''')
    rep('O-e',r'''\emph{Not excluded} are certificates''',r'''\begin{remark}\label{rem:alln}
The first part of Proposition~\ref{prop:second} holds for all $n\ge3$: for the system of all $R_jR_k$ in $\R^n$ and $u=v=|x|^{-a}$, $-n<a<n-2$, there is a certificate. In the proof one replaces $\operatorname{cof}G$ by $N_2(G)=\sigma_2(G)\cdot1-(\operatorname{tr}G)\,G+G^2$, where $\sigma_2(G)=\frac12((\operatorname{tr}G)^2-|G|^2)$. This matrix is divergence free for $G=D^2g$, and it is $\operatorname{cof}G$ for $n=3$. If $\operatorname{tr}G=0$, then $-E:N_2(G)=|x|^{-a}\bigl(\frac{n-2-a}2|G|^2+a|Ge|^2\bigr)$, and $|Ge|^2\le\frac{n-1}n|G|^2$. The rest of the proof does not change.
\end{remark}

\emph{Not excluded} are certificates''')
open(out,'w',encoding='utf-8').write(t); print('written',out)
