# Curated by Paata Ivanisvili
"""Applies the replacements of AUDIT_paper_1.md to a copy of main.tex; every old text must occur exactly once."""
import sys, re
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:120])
    s = s.replace(a, b)
# 1 (MAJOR): Theorem 4 is known for k=1, and for n=2 it follows from known results
rep(r"The exponent $2$ is optimal \cite[Theorem~4(a)]{Ivk2}. If $k>n/2$",
    r"The exponent $2$ is optimal \cite[Theorem~4(a)]{Ivk2}. In two cases Theorem~\ref{thm:stab} follows from known results. For $k=1$ a central projection transforms it into Drouot's quantitative form of the endpoint inequality for the Radon transform \cite[Theorem~2]{Dro15}, see \cite[Section~1.2 and Remark~7.5]{Ivk2}. For $n=2$ the substitution $\theta\mapsto2\theta$ leads to Lieb's inequality on the circle \cite{Lie83}; a quadratic remainder term for it follows from a theorem of Chen, Frank and Weth \cite[Theorem~1]{CFW13} by the duality argument of Carlen \cite[Theorem~1.1]{Car17}, who states the result for dimensions at least $3$. If $k>n/2$")
rep(r"\bibitem[Chr14]{Chr14}",
    r"""\bibitem[Car17]{Car17} E.~A.~Carlen, \emph{Duality and stability for functional inequalities}, Ann. Fac. Sci. Toulouse Math. (6) \textbf{26} (2017), no.~2, 319--350, \href{https://doi.org/10.5802/afst.1535}{doi:10.5802/afst.1535}; arXiv:1609.00936 (theorem number of the arXiv version).

\bibitem[CFW13]{CFW13} S.~Chen, R.~L.~Frank and T.~Weth, \emph{Remainder terms in the fractional Sobolev inequality}, Indiana Univ. Math. J. \textbf{62} (2013), no.~4, 1381--1397, \href{https://doi.org/10.1512/iumj.2013.62.5065}{doi:10.1512/iumj.2013.62.5065}; arXiv:1205.5666.

\bibitem[Chr14]{Chr14}""")
rep(r"\bibitem[Gar06]{Gar06}",
    r"""\bibitem[Dro15]{Dro15} A.~Drouot, \emph{Quantitative form of certain $k$-plane transform inequalities}, J. Funct. Anal. \textbf{268} (2015), no.~5, 1241--1276, \href{https://doi.org/10.1016/j.jfa.2014.11.014}{doi:10.1016/j.jfa.2014.11.014}; arXiv:1205.3251 (theorem number of the arXiv version).

\bibitem[Gar06]{Gar06}""")
# 2 (R2 of the audit of the target)
rep(r"We show that $\widehat\Phi$ is continuous on $\R^n\setminus\{0\}$ and that for every",
    r"We show that the distribution $\widehat\Phi$ is a locally integrable function, continuous on $\R^n\setminus\{0\}$, and that for every")
rep(r"By (b), $\widehat{(F_K)_\eta}=\frac{n-k}k(\|\cdot\|_L^{-k})_\eta$. If",
    r"By (b), $\widehat{(F_K)_\eta}=\frac{n-k}k(\|\cdot\|_L^{-k})_\eta$ on $\sph$. Both sides are homogeneous of degree $-k>-n$ and locally integrable, the left side by (a); so they are equal as distributions on $\R^n$. If")
# 3 (R3 of the audit of the target)
rep(r"says that $\mathcal S_k$ is a contraction from $L^{n/(n-k)}$ to $L^{n/k}$, with respect to the normalized measure on $\sph$; compare \cite[Section~4, formula~(6)]{ANRY23}.",
    r"says that $\mathcal S_k$ extends to a contraction from the space of even functions in $L^{n/(n-k)}$ to $L^{n/k}$, with respect to the normalized measure on $\sph$; compare \cite[Section~4, formula~(6)]{ANRY23}. By approximation, the relation between the mean values holds for all even $f\in L^{n/(n-k)}(\sph)$ and almost every $H$.")
# 4 (R1 of the audit of the target)
rep(r"with two properties: its derivative at $G$ is this linear functional, and its integral over all rays can be compared with the value for the ball.",
    r"with two properties: this linear functional is a supporting functional of $J$ at $G$, and the integral of $J$ over all rays can be compared with the value for the ball.")
# 5
rep(r"says that $|I_1K|\le|I_1B_K|$, with equality", r"says that $|I_1K|\le|I_1B_K|$ for $n\ge3$, with equality")
# 6
rep(r"is the constant that gives equality for balls." + "\n\n" + r"\subsection{Results}",
    r"is the constant that gives equality for balls. We have added the absolute values, because $\widehat{F_K}$ may change its sign." + "\n\n" + r"\subsection{Results}")
# 7
rep(r"Neither $K$ nor $I_kK$ is assumed to be convex. By",
    r"So the answer to the question of \cite{KPZ11} is yes for $k\le n/2$ and no for $k>n/2$: in the second case every body $K$ that is not an ellipsoid and for which $I_kK$ exists is a counterexample, and there are such bodies \cite[Remark~1.1]{Ivk1}. Neither $K$ nor $I_kK$ is assumed to be convex. By")
# 8
rep(r"integers $n/k\ge3$ if $\widehat{F_K}\ge0$ \cite{Ivk1}", r"integers $n/k\ge3$ if $n/k$ is even or $\widehat{F_K}\ge0$ \cite{Ivk1}")
# 9
rep(r"it follows from Theorem~\ref{thm:main} and H\"older's inequality if all $k_i\le n/2$, but not if one of them is larger.",
    r"if all $k_i\le n/2$, it follows from Theorem~\ref{thm:main}, H\"older's inequality and, for $k_i=n/2$, Parseval's formula, but it does not follow if one of the $k_i$ is larger.")
rep(r"and if $K$ is close to an ellipsoid, then $d(I_k^jK)\to0$.", r"and if $K$ is close to an ellipsoid and all iterates exist, then $d(I_k^jK)\to0$.")
# 10
rep(r"unrefereed preprint, arXiv:2601.20117 (2026; version~3).", r"to appear in Math. Ann.; arXiv:2601.20117 (theorem and section numbers of version~3, 2026).")
# 11
rep("For convex bodies the following inequality is due to Haddad and Ludwig, see \\cite{HL25} and \\cite[Section~1.4]{LMZ26}. We include the proof, because we need it for all measurable sets:",
    "The following inequality is contained in a lemma of Haddad and Ludwig \\cite[Lemma~10]{HL25}; for convex bodies they also determined the equality cases, see \\cite[Section~1.4]{LMZ26}. We include the proof, because we need the equality cases for all measurable sets:")
rep(r"arXiv:2212.12194 (theorem number of the arXiv version)", r"arXiv:2212.12194 (theorem and lemma numbers of the arXiv version)")
# 12
rep(r"For $p\ge1$ this is a dilate of the polar $L_p$ centroid body of $K$.", r"For $p\ge1$ this is a dilate of the polar $L_p$ centroid body of $K$; for $-1<p<1$ see \cite{YY06}.")
rep(r"if $n/|p|$ is an integer, the inequality is due to Adamczak, Paouris, Pivovarov and Simanjuntak \cite[Theorems~2.2 and~2.3]{APPS24}; for $-1<p<0$ and symmetric bodies it was also known if $n$ is a power of $2$ (Section~\ref{ss:known}).",
    r"if $n/|p|$ is an integer, the inequality (without the equality cases) is due to Adamczak, Paouris, Pivovarov and Simanjuntak \cite[Theorems~2.2 and~2.3]{APPS24}. For $-1<p<0$ and symmetric bodies Theorem~\ref{thm:centroid} is Corollary~\ref{cor:yaskin}(a) with $k=-p$, and the inequality was also known if $n$ is a power of $2$ (Section~\ref{ss:known}). For $n=2$ and symmetric bodies the substitution $\theta\mapsto2\theta$ leads to the sharp Hardy--Littlewood--Sobolev inequality on the circle: for $p<0$ this is Lieb's theorem \cite{Lie83}, for $p>0$ the reversed inequality of Dou and Zhu \cite[Theorem~1.2]{DZ15}, both with the equality cases, and for $p=0$ the logarithmic form \cite{CL92,Bec93}.")
rep(r"\bibitem[Dro15]{Dro15}", r"""\bibitem[CL92]{CL92} E.~A.~Carlen and M.~Loss, \emph{Competing symmetries, the logarithmic HLS inequality and Onofri's inequality on $S^n$}, Geom. Funct. Anal. \textbf{2} (1992), no.~1, 90--104, \href{https://doi.org/10.1007/BF01895706}{doi:10.1007/BF01895706}.

\bibitem[Dro15]{Dro15}""")
rep(r"\bibitem[Gar06]{Gar06}", r"""\bibitem[DZ15]{DZ15} J.~Dou and M.~Zhu, \emph{Reversed Hardy--Littlewood--Sobolev inequality}, Int. Math. Res. Not. IMRN \textbf{2015}, no.~19, 9696--9726, \href{https://doi.org/10.1093/imrn/rnu241}{doi:10.1093/imrn/rnu241}; arXiv:1309.1974 (theorem number of the arXiv version).

\bibitem[Gar06]{Gar06}""")
rep(r"\bibitem[Bur96]{Bur96}", r"""\bibitem[Bec93]{Bec93} W.~Beckner, \emph{Sharp Sobolev inequalities on the sphere and the Moser--Trudinger inequality}, Ann. of Math. (2) \textbf{138} (1993), no.~1, 213--242, \href{https://doi.org/10.2307/2946638}{doi:10.2307/2946638}.

\bibitem[Bur96]{Bur96}""")
rep("\n\\end{thebibliography}", r"""
\bibitem[YY06]{YY06} V.~Yaskin and M.~Yaskina, \emph{Centroid bodies and comparison of volumes}, Indiana Univ. Math. J. \textbf{55} (2006), no.~3, 1175--1194, \href{https://doi.org/10.1512/iumj.2006.55.2761}{doi:10.1512/iumj.2006.55.2761}.

\end{thebibliography}""")
# 13
rep(r"If equality holds, then $g(r\theta)=e^{-\pi r^2/\lambda(\theta)^2}$ for almost every $\theta$ and all $r>0$. Since $f$ has a Gaussian bound and $g(0)=1$,",
    r"If equality holds, then $g(r\theta)=e^{-\pi r^2/\lambda(\theta)^2}$ for almost every $\theta$ and all $r>0$, and hence for all $\theta$, because $g$ and $\lambda$ are continuous; moreover $\int_{\R^n}|g|\,d\xi=\frac1{|\sph|}\int_{\sph}\lambda^n\,d\theta=1$. Since $f$ has a Gaussian bound and $g(0)=1$,")
# 14
rep(r"and a sharp endpoint inequality for fractional derivatives of the Radon transform.", r"and a sharp endpoint inequality for fractional integrals and derivatives of the Radon transform.")
# 15
rep(r"(2) Let $1<k<n/2$ and suppose", r"(2) Let $1<k<n/2$ be an integer and suppose")
# 18
rep(r"and the best constant and the extremizers were found by Christ \cite{Chr14}. For one-sided",
    r"and the best constant and the extremizers were found by Christ \cite{Chr14}. For $0<k<1$ and integers $\frac{d+1}k$ the best constant (without the extremizers) follows from \cite[Theorem~2.3]{APPS24} by the central projection of Section~\ref{ss:projection}, because the kernel is positive. For one-sided")
rep(r"\subsection{Proof of Corollary~\ref{cor:radon}}", r"\subsection{Proof of Corollary~\ref{cor:radon}}\label{ss:projection}")
# 19
rep(r"As far as we know, the best constant in Theorem~\ref{thm:main} and its equality cases are new, and so are the results of Sections~\ref{ss:results} and~\ref{ss:neighbours} beyond the cases that are quoted there and here.",
    r"As far as we know, the best constant in Theorem~\ref{thm:main}, its equality cases and the results of Sections~\ref{ss:results} and~\ref{ss:neighbours} are new, except for the cases that are quoted there and here.")
# 16: the sets V_i of Section 6 become U_i, because V_k(K) is the functional of Theorem 4
i, j = s.index(r"\section{Stability}"), s.index(r"\section{Polar centroid bodies}")
sec = s[i:j]
sec = sec.replace("V_i", "U_i").replace(r"\texorpdfstring{$U_i$}{V}", r"\texorpdfstring{$U_i$}{U}")
sec, n1 = re.subn(r"\btV\b", "tU", sec)
sec, n2 = re.subn(r"\bDV\b", "DU", sec)
assert not re.search(r"(?<![A-Za-z\\])V(?!_k)", sec), re.findall(r".{20}(?<![A-Za-z\\])V(?!_k).{10}", sec)
s = s[:i]+sec+s[j:]
# 17
assert s.startswith(r"\documentclass{amsart}")
s = "% Curated by Paata Ivanisvili\n"+s
open(dst, 'w', encoding='utf-8').write(s)
print("replacements applied; sets renamed:", sec.count("U_i"), n1, n2)
