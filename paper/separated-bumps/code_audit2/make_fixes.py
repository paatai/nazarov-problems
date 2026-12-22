# Exact old/new texts of fixes.diff (F1-F17). Usage: put the audited main.tex into a/, make b/, run; writes b/main.tex. Every old text occurs exactly once.
s=open('a/main.tex',encoding='utf-8').read(); n=0
def rep(old,new):
    global s,n
    assert s.count(old)==1,(s.count(old),old[:90]); s=s.replace(old,new); n+=1
# F1 MAJOR: credit for the weights of Section 7.3
rep(r"For Orlicz bumps and fractional integrals the analogous failure was shown by He \cite{He} (unrefereed preprint) with weights of the same kind.",
    r"Up to rounding, our weights are those with which Sawano, Sugano and Tanaka \cite{SST} disproved the Muckenhoupt--Wheeden conjectures for fractional integrals; see also \cite[Proposition~2.4]{Tan}. For Orlicz bumps and fractional integrals the analogous failure is due to He \cite{He} (unrefereed preprint), who points out that a part of it follows from the example in \cite{SST}.")
rep(r"mentioned above; and Theorem~\ref{thm:averages}.",
    r"mentioned above; Theorem~\ref{thm:averages}; and the failure of Rahm's conjecture for positive order in Section~\ref{ss:fractional}, for which we use known weights.")
rep(r"""\bibitem{Tr}
S.~Treil,""",r"""\bibitem{SST}
Y.~Sawano, S.~Sugano, and H.~Tanaka, \emph{Muckenhoupt--Wheeden conjectures for fractional integral operators}, J. Math. Anal. Appl. \textbf{449} (2017), no.~1, 456--463, \href{https://doi.org/10.1016/j.jmaa.2016.11.074}{doi:10.1016/j.jmaa.2016.11.074}.

\bibitem{Tan}
H.~Tanaka, \emph{Muckenhoupt--Wheeden conjectures for fractional integral operators}, RIMS K\^oky\^uroku \textbf{2041} (2017), 134--143.

\bibitem{Tr}
S.~Treil,""")
# F2 credit, Pavlov
rep(r"the properties (A)--(C) in Proposition~\ref{prop:principle}."+"\n\n"+r"\emph{Zhou's theorem.}",
    r"the properties (A)--(C) in Proposition~\ref{prop:principle}. For Young functions these are the properties in \cite[Lemma~2.2]{Pa}, and our Lemma~\ref{lem:rich} is proved by the counting argument that gives \cite[(13) and (24)]{Pa}."+"\n\n"+r"\emph{Zhou's theorem.}")
# F3 credit, Zhou
rep(r"In \cite[Section~8]{Zh} he states it for all Young functions $\Phi_1$, $\Phi_2$ with \eqref{eq:I} and all $1<p<\infty$, and he outlines the proof, which is based on a good-$\lambda$ inequality.",
    r"In \cite[Section~8]{Zh} he states it for all finite Young functions $\Phi_1$, $\Phi_2$ with \eqref{eq:I} and all $1<p<\infty$; he proves two auxiliary estimates for $p=2$ and outlines the other changes. His proof is based on a good-$\lambda$ inequality.")
# F4
rep(r"The weak type inequality is not mentioned in these preprints.",r"The weak type inequality \eqref{eq:weak} is not treated in these preprints.")
# F5
rep(r"Lerner \cite[\S6.3]{Le22} wrote in 2022 that the conjecture is still open.",r"According to Lerner \cite[\S6.3]{Le22} the conjecture was still open in 2020.")
# F6 abstract
rep(r"The constants depend linearly on these integrals, and this is optimal.",r"The dependence of the constants on these integrals is optimal.")
# F7
rep(r"So the following result is contained in \cite{Pa}, up to this remark.",r"So the following result is a consequence of \cite{Pa} and \cite{LSU}.")
# F8
rep(r"For every $N<\sup_t\Phi(t)$ there are bounded weights",r"For every $N\ge1$ there are bounded weights")
# F9
rep(r"Let $M$ be the Hardy--Littlewood maximal operator and",r"Let $Mf(x)=\sup_{Q\ni x}\ave{|f|}_Q$ be the Hardy--Littlewood maximal operator, and")
# F10
rep(r"Bounds for general Orlicz bumps with an additional factor were proved by Lacey \cite{La}, Li \cite{Li} and Lerner \cite{Le22}.",
    r"Bounds for general Orlicz bumps with an additional factor are due to Lacey \cite{La} and Li \cite{Li}; see also Lerner \cite[\S5.1]{Le22}. Kakaroumpas \cite{Ka} showed that two-weight bounds for sparse square functions, uniform in the sparse family, do not imply the two-weight bound for the Hilbert transform, so that one possible approach to the conjecture fails.")
rep(r"""\bibitem{La}
M.~T.~Lacey,""",r"""\bibitem{Ka}
S.~Kakaroumpas, \emph{Two-weight estimates for sparse square functions and the separated bump conjecture}, Trans. Amer. Math. Soc. \textbf{375} (2022), no.~5, 3003--3037, \href{https://doi.org/10.1090/tran/8524}{doi:10.1090/tran/8524}; arXiv:1908.02867.

\bibitem{La}
M.~T.~Lacey,""")
# F11
rep(r"Let $M$ be the maximum of the numbers",r"We may assume that $\cG$ is not empty. Let $M$ be the maximum of the numbers")
# F12
rep(r"""It is finite because $v(Q)>0$ and $K<\infty$. By monotone convergence
\begin{equation}\label{eq:lux}
\frac1{|Q|}\int_Q\Phi\Bigl(\frac u{\lambda_Q}\Bigr)dx\le1 .
\end{equation}
Since $s\le1+\Phi(s)$ for all $s\ge0$, we have $u_Q\le2\lambda_Q$; in particular $\lambda_Q>0$. We put""",
r"""It is finite because $v(Q)>0$ and $K<\infty$. Since $s\le1+\Phi(s)$ for all $s\ge0$, we have $u_Q\le2\lambda$ for all $\lambda>\lambda_Q$, and so $\lambda_Q\ge\frac12u_Q>0$. By monotone convergence
\begin{equation}\label{eq:lux}
\frac1{|Q|}\int_Q\Phi\Bigl(\frac u{\lambda_Q}\Bigr)dx\le1 .
\end{equation}
We put""")
# F13
rep(r"because $u=\lambda_Q\,g(u/\lambda_Q)\,\Phi(u/\lambda_Q)$ on this set.",r"because $\Phi(u/\lambda_Q)$ is finite almost everywhere, and so $u=\lambda_Q\,g(u/\lambda_Q)\,\Phi(u/\lambda_Q)$ almost everywhere on this set.")
# F14
rep("Since $\\Phi(t)/t^\\theta$ is nondecreasing,\n\\begin{equation}\\label{eq:doubling}","Since $\\Phi(t)/t^\\theta$ is nondecreasing, we have $\\Phi(t)\\le t^\\theta$ for $0<t\\le1$; so $\\Phi(0)=0$, and\n\\begin{equation}\\label{eq:doubling}")
rep(r"and $\Phi(A^{-1/\theta}s)\le A^{-1}\Phi(s)$ for all $s\ge0$;",r"and $\Phi(A^{-1/\theta}s)\le A^{-1}\Phi(s)$ for all $s\ge0$, since $\Phi(0)=0$ as above;")
# F15
rep(r"The proof in \cite{NRV} uses a Bellman function of four variables. The authors describe a function whose existence",
    r"In \cite{NRV} the condition \eqref{eq:eps} is used in the construction of a function of four variables, which is one part of a Bellman function. The authors describe a function of the same variables whose existence")
# F16
rep(r"\href{https://doi.org/10.1007/s11856-017-1613-9}{doi:10.1007/s11856-017-1613-9}.",r"\href{https://doi.org/10.1007/s11856-017-1613-9}{doi:10.1007/s11856-017-1613-9}; arXiv:1609.08214.")
# F17 unused macros
rep("\\newcommand{\\cT}{\\mathfrak{T}}\n","")
rep("\\newcommand{\\Dini}{\\mathrm{Dini}}\n","")
open('b/main.tex','w',encoding='utf-8').write(s); print("replacements",n)
