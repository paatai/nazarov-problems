# Curated by Paata Ivanisvili
# Fixes of both paper audits of turan-measurable-progressions (N129), applied to version 1.1 (md5 43e3da86c8f1ebd6ee07ebca3364da80).
# Use: python3 merged_fixes.py old.tex new.tex   (needs section10.tex in the same folder)
import sys,os,hashlib
s=open(sys.argv[1]).read()
assert hashlib.md5(s.encode()).hexdigest()=="43e3da86c8f1ebd6ee07ebca3364da80"
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# abstract: n >= 2
rep(r"Let $p$ be a sum of $n$ exponentials whose real frequencies",r"Let $p$ be a sum of $n\ge2$ exponentials whose real frequencies")
# audit 1, Issue 2 = audit 2, m1
rep(r"For intervals $E$ they are the extremal case.",
r"For intervals $E$ they are extremal in the $L^2$ form of the inequality \cite[Theorem~1.1]{L2}, and they show that no absolute constant smaller than $4$ is possible. For the supremum and a fixed ratio $|I|/|E|$ they are not always extremal, see Section~\ref{s:open}.")
# audit 1, Issue 1 = audit 2, m2
rep(r"In this paper we show that the inequality with $A=4$ is true for all sums of this type, and we determine the best constant for every $n$.",
r"In this paper we show that the inequality with $A=4$ is true, for all measurable sets, if the $n$ frequencies belong to an arithmetic progression with $n$ terms, and for these sums we determine the best constant for every $n$. If the frequencies belong to $(2\pi/d)\Z$ but have gaps, then we do not know this. In that case Nazarov \cite[Theorem~1.4]{N2} has $A=\frac{16e}\pi<14$ for intervals $I$ of length $d$.")
# new Section 10 announced after Theorem 1.1
rep(r"This is the same value as for algebraic polynomials of degree $n-1$ (Section~\ref{s:sharp}).",
r"This is the same value as for algebraic polynomials of degree $n-1$ (Section~\ref{s:sharp}). In Section~\ref{s:exact} we give the best constant for all values of $N$, $h$, $|I|$ and $|E|$. It is never larger than the constant of Remez for algebraic polynomials of degree $N$.")
# Section 1.3, Polynomials
rep(r"We do not know whether it is true also for the sums in Theorem~\ref{thm:progression}; see Section~\ref{s:open}.",
r"It is true also for the sums in Theorem~\ref{thm:progression}, see Section~\ref{s:exact}.")
# Section 1.3, One period: audit 1, Issue 5; audit 2, M1 (replacement 1); audit 1, O4
rep(r"is at most $(32e/b)^N$. For the maximum",r"is at most $(32e/b)^N$; his theorem holds for arbitrary integer frequencies, with the number of terms minus $1$ in place of $N$. For the maximum")
rep(r"for trigonometric polynomials this had been conjectured by Erd\'elyi, see \cite{TY}.",
r"for trigonometric polynomials this had been conjectured by Erd\'elyi and, in \cite[Conjecture~3.1]{Ga1}, by Ganzburg, see \cite{TY}.")
rep(r"and for $|E|/|I|\to0$ even by $4/\pi$.",
r"and for $|E|/|I|\to0$ even by $4/\pi$. Gorbachev and Tikhonov \cite{GT} showed recently that arcs are the extremal sets also if both suprema are replaced by $L^q$ means, $0\le q<\infty$; for $q=0$ these are geometric means.")
# Section 1.3, other intervals: audit 2, M1 (replacement 2); audit 1, Issue 3. Both texts are combined; Section 10 is taken into account.
i=s.index("We did not find in the literature an inequality with an explicit good constant"); e="so do the results on products."; j=s.index(e,i)+len(e)
s=s[:i].rstrip()+r"""

\emph{Other intervals.} For intervals that are shorter than the period we know one sharp result. Let $N$ be even, let $|I|=\pi/h$, and let $t_0$ be an end point of $I$. Then
\[
|p(t_0)|\le T_N\Bigl(\cot\frac{h|E|}4\Bigr)\sup_E|p|\le\frac12\Bigl(\frac{8\,|I|}{\pi\,|E|}\Bigr)^N\sup_E|p|
\]
for all measurable sets $E\subset I$ with $|E|>0$. This is a theorem of Ganzburg \cite[Theorem~3.4]{Ga1} for real trigonometric polynomials; if the coefficients are complex, one applies it to the real part of $\gamma e^{-i(a+Nh/2)t}p(t)$ with a suitable constant $\gamma$, $|\gamma|=1$. There are also a conference paper of Lukashov and Akt\"urk \cite{LA} and a part of the thesis of Akt\"urk \cite{Ak} on inequalities of Remez type for trigonometric polynomials on intervals that are shorter than the period. We know only the abstracts of these two texts, and they do not state the inequality. For long intervals an inequality with an explicit constant follows from the results on the circle, see Remark~\ref{rem:long}. Apart from this we did not find in the literature an inequality with an explicit good constant for the supremum over intervals $I$ that are shorter or longer than the period, and we did not find the results on products."""+s[j:]
# audit 2, c2
rep(r"is the maximum of the monic polynomial $\prod_k|v-\tau_k|$ over $[0,\beta]$,",r"is the maximum over $[0,\beta]$ of $\prod_k|v-\tau_k|$, the modulus of a monic polynomial,")
# audit 1, Issue 7 = audit 2, c1
rep(r"or let $f$ be a constant, let $L\le d$ (no condition if $f$ is constant),",r"or let $|f|$ be constant, let $L\le d$ (no condition if $|f|$ is constant),")
rep(r"If $f$ is not constant, then this inequality is strict",r"If $|f|$ is not constant, then this inequality is strict")
rep(r"If $f$ is constant or $\rho(t_0)=0$,",r"If $|f|$ is constant or $\rho(t_0)=0$,")
rep(r"Let $f$ be not constant and $r_0=\rho(t_0)>0$.",r"Let $|f|$ be not constant and $r_0=\rho(t_0)>0$.")
rep(r"This is clear if $f_k$ is constant or if $t^*=t_0$.",r"This is clear if $|f_k|$ is constant or if $t^*=t_0$.")
# audit 2, optional 3 (credit), checked by the merger
rep(r"Hence $g(S)$ is distributed like $S$.",r"Hence $g(S)$ is distributed like $S$. (That such functions $g$ preserve the Cauchy law is well known, see Letac \cite{Le}.)")
# audit 2, optional 1 (strict inequality in Theorem 1.2(a)), checked by the merger
rep(r"because $\mu$ is a probability measure on $E$. For $p\equiv0$ there is nothing to prove.",
r"because $\mu$ is a probability measure on $E$. For $p\equiv0$ there is nothing to prove. If $p\not\equiv0$, then the inequality in Theorem~\ref{thm:products}(a) is strict. Otherwise \eqref{eq:logmean} would give $|p|=\sup_E|p|$ almost everywhere on $E$, because $\mu$ has a positive density on $E$. Then $|p|$ would be constant on $\R$, since $|p|^2$ is real-analytic. But for $|p|$ constant there is no equality, because $4|I|/|E|>1$.")
# audit 1, Issue 6
rep(r"So, if the best constant is attained, then the extremal sum leaves its maximum point exactly as the polynomial $(1-\frac tT)^N$ does.",
r"So, if the best constant is attained, then near its maximum point the extremal sum is at most $(1-\frac tT)^N$, and its modulus has the same derivative there.")
# Section 9, last item: the question is answered in the new Section 10 (audit 1, O1). The equation (9.1) stays in its place.
i=s.index(r"\emph{The bound of Remez.} Let $r=|I|/|E|$."); j=s.index(r"\subsection*{Acknowledgments}")
s=s[:i]+r"""\emph{The bound of Remez.} Let $r=|I|/|E|$. The inequality
\begin{equation}\label{eq:remez}
\sup_I|p|\le T_N(2r-1)\,\sup_E|p|
\end{equation}
contains the inequality of Remez and \eqref{eq:main}. In Section~\ref{s:exact} we prove it for all sums in Theorem~\ref{thm:progression}. For $N=1$ it is \cite[Corollary~1.7]{L2}. For general real frequencies \eqref{eq:remez} is false for every $N\ge2$, even for intervals $E$ \cite[Proposition~H]{L1}.

"""+open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"section10.tex")).read().split("\n",1)[1].strip()+"\n\n"+s[j:]
# bibliography
rep(r"\bibitem[An]{An}",r"""\bibitem[Ak]{Ak}
M.~A.~Akt\"urk, \emph{Generalization of the classical polynomial inequalities for several intervals case}, Ph.D. thesis, Fatih University, Istanbul, 2014; no.~382767 of the national thesis center of Turkey.

\bibitem[An]{An}""")
rep(r"\bibitem[Fr]{Fr}",r"""\bibitem[BS]{BS}
F.~Brock and A.~Yu.~Solynin, \emph{An approach to symmetrization via polarization}, Trans. Amer. Math. Soc. \textbf{352} (2000), no.~4, 1759--1796.

\bibitem[Fr]{Fr}""")
rep(r"\bibitem[Ga]{Ga}",r"""\bibitem[Ga1]{Ga1}
M.~I.~Ganzburg, \emph{Polynomial inequalities on measurable sets and their applications}, Constr. Approx. \textbf{17} (2001), no.~2, 275--306.

\bibitem[Ga2]{Ga}""")
rep(r"\bibitem[L1]{L1}",r"""\bibitem[GT]{GT}
D.~V.~Gorbachev and S.~Yu.~Tikhonov, \emph{Remez inequality in $L^p$}, preprint, hexagon:2612.11544v1 (2026), \url{https://hexagonmath.org/2612.11544v1}.

\bibitem[L1]{L1}""")
rep(r"\bibitem[Na1]{N1}",r"""\bibitem[LA]{LA}
A.~Lukashov and M.~A.~Akt\"urk, \emph{Remez type inequality for trigonometric polynomials on an interval}, AIP Conf. Proc. \textbf{1470} (2012), 42--44.

\bibitem[Le]{Le}
G.~Letac, \emph{Which functions preserve Cauchy laws?}, Proc. Amer. Math. Soc. \textbf{67} (1977), no.~2, 277--286.

\bibitem[Na1]{N1}""")
open(sys.argv[2],"w").write(s); print(hashlib.md5(s.encode()).hexdigest())
