# Curated by Paata Ivanisvili
# Paper audit 1 of paper/dilation-homogeneous (draft 0.9): issues in main.tex with exact old and new texts (the five issues on the sheet are in AUDIT_paper_1.md).
I=[]
def add(L,no,cls,place,why,old,new): L.append(dict(no=no,cls=cls,place=place,why=why,old=old,new=new))
add(I,1,'minor','Section 1.4, after Theorem 1.3','As a sentence this is false: (1.6) for caps and one $\\delta$, or (1.6) for infinitely many $m$ only (the proof of Proposition 2.3 uses a sequence $m\\to\\infty$), are weaker and suffice. What is proved concerns the four listed forms.',
r"So in Theorem~\ref{thm:equiv}\,(ii) the inequality \eqref{eq:D} cannot be replaced by a weaker one: not by \eqref{eq:D} with a constant $c<1$, not by \eqref{eq:D} with an exponent $\delta'>\delta$, not by its first-order form near $\mu_m(A_\delta)=\mu_m(K)$, and not by \eqref{eq:D} in a bounded number of dimensions.",
r"So in Theorem~\ref{thm:equiv}\,(ii) the inequality \eqref{eq:D} cannot be replaced by any of the following four weaker ones: \eqref{eq:D} with a constant $c<1$, \eqref{eq:D} with an exponent $\delta'>\delta$, its first-order form near $\mu_m(A_\delta)=\mu_m(K)$, and \eqref{eq:D} in a bounded number of dimensions.")
add(I,2,'minor','Section 1.7, "The first two parts"','Credit. Balls of a growing dimension $m$ with the radius $1+ct/m$, which give the weight $e^{ct}$, are a well-known device. Klartag calls the method folklore and describes it as "to consider a geometric inequality in dimension $n+s$" and to let $s$ tend to infinity. The claim of novelty for Proposition 2.3 should say this.',
r"New, as far as we know, is that \eqref{eq:df} for caps in all dimensions gives the log-concave form (Proposition~\ref{prop:caps}), and that every exponent $\delta'<1$ is enough if the powers of the measure are used.",
r"New, as far as we know, is that \eqref{eq:df} for caps in all dimensions gives the log-concave form (Proposition~\ref{prop:caps}), and that every exponent $\delta'<1$ is enough if the powers of the measure are used. The bodies in this proof, with balls of a growing dimension that produce the weight $e^{ct}$, are a well-known device; see \cite{Kla}.")
add(I,3,'minor','Bibliography','New entry for issue 2 (data compared with Crossref; the text of the note was opened).',
r"\bibitem[KLS]{KLS}",
r"""\bibitem[Kla]{Kla} B.~Klartag, \emph{Marginals of geometric inequalities}, in: Geometric Aspects of Functional Analysis, Lecture Notes in Math. \textbf{1910}, Springer, 2007, 133--166.

\bibitem[KLS]{KLS}""")
add(I,4,'minor','Section 1.7, "The third part"','Missing reference: Bobkov and Melbourne (Probab. Surv. 13 (2016), Theorem 1.3) extended (1.3) and (1.5) of [BN] to locally convex spaces. I read the arXiv version: a converse is not discussed there, so the claims of novelty are not touched.',
r"The reduction of \eqref{eq:df} and \eqref{eq:sharp} to segments and the inequality on a segment are in \cite{NSV,BN,Fra}.",
r"The reduction of \eqref{eq:df} and \eqref{eq:sharp} to segments and the inequality on a segment are in \cite{NSV,BN,Fra}. Bobkov and Melbourne \cite[Theorem~1.3]{BM} extended the inequalities of \cite{BN,Fra} to locally convex spaces.")
add(I,5,'minor','Bibliography','New entry for issue 4 (data compared with Crossref).',
r"\bibitem[BN]{BN}",
r"""\bibitem[BM]{BM} S.~G.~Bobkov and J.~Melbourne, \emph{Hyperbolic measures on infinite dimensional spaces}, Probab. Surv. \textbf{13} (2016), 57--88; arXiv:1405.2961.

\bibitem[BN]{BN}""")
add(I,6,'minor','Proof of Proposition 5.1, first line','The function $M$ of Section 4 and (4.1) are defined for $\\alpha\\ge1$ only. This is true here by Lemma 3.2, but the proof does not say it.',
r"Suppose that \eqref{eq:S} is false for $K$, $A$ and $\delta$. This means",
r"By Lemma~\ref{lem:alpha} we have $\alpha\ge n\ge1$, so we can use the function $M$ of Section~\ref{s:segment}. Suppose that \eqref{eq:S} is false for $K$, $A$ and $\delta$. This means")
add(I,7,'cosmetic','Section 1.1, last sentence','Proposition 2.3 needs $m\\to\\infty$, and by Proposition 1.4 the dimension cannot be bounded for the class of homogeneous measures. "One dimension higher" says something else.',
r"We show that the missing parameter is found one dimension higher.",
r"We show that the missing parameter is found in higher dimensions: there \eqref{eq:df} can be applied to bodies with two ends that are chosen freely.")
add(I,8,'cosmetic','Proof of Proposition 6.2, Step 3','Step 1 is stated for $v\\ne0$.',
r"\emph{Step 3: $\alpha>n\ge2$.} Let $v\in\Gamma$ and $w\in\R^n$,",
r"\emph{Step 3: $\alpha>n\ge2$.} Then $0\notin\Gamma$, because $p(0)=r^{\alpha-n}p(0)$ would give $p(0)=0$. Let $v\in\Gamma$ and $w\in\R^n$,")
add(I,9,'cosmetic','Abstract','For $n=1$ the measure $|x|^d\\,dx$ on a half-line is log-concave.',
r"For $|x|^d\,dx$, $d>0$, on narrow cones both are false,",
r"For $|x|^d\,dx$, $d>0$, on narrow cones in $\R^n$, $n\ge2$, both are false,")
add(I,10,'cosmetic','Proof of Theorem 1.3 (d)','(c) is used, so its condition on $\\varepsilon$ has to be named.',
r"If $1-\tau\le r<1$, we use (c).",
r"If $1-\tau\le r<1$, we use (c), for $\eps$ as there.")
