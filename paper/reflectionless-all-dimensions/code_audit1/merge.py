# Curated by Paata Ivanisvili
# Merge of the fixes of both paper audits of paper/reflectionless-all-dimensions.  Usage: python3 merge.py AUDITED_MAIN_TEX NEW_MAIN_TEX
# (A1.n = issue n of audit 1, A2.n = issue n of audit 2, On = optional improvement).  Every old text has to occur exactly once.
import sys, hashlib
P=[
("A1.5, A2.2",r"although the same quadratic form is indefinite on signed measures if the dimension is large.",
 r"although for $s>7$ the same quadratic form is indefinite on signed measures if the dimension is large."),
("A2.5",r"We also show that the light parts of a reflectionless measure are nearly flat, that",
 r"We also show that the light parts of a reflectionless measure are concentrated near affine subspaces of dimension at most $s+1$, that"),
("A1.1",r"No other nice reflectionless measure $\mu\ne0$ is known for $s>1$; whether there are any is asked in \cite[Question~1.2]{JN19} and, for integers $s$, in \cite[Question~4.10]{Tol26}.",
 r"No other nice reflectionless measure $\mu\ne0$ is known for $s>1$. There is none if $d-1<s<d$ \cite[Proposition~3.3]{JN19} or if $1<s\le\frac43$ \cite[Theorem~1]{RM}; whether there are any for the other $s$ is an open question, asked in \cite[Question~1.2]{JN19} and, for integers $s$, in \cite[Question~4.10]{Tol26}."),
("A1.6, A2.4",r"This is known for $d-1<s<d$ \cite{JNRT20} and for many other pairs, among them all with $d\le57$, or $s\le14$, or $d-s\le14$ \cite{SF,SFR}.",
 r"The conjecture is known for $d-1<s<d$ \cite{JNRT20}. The inequality \eqref{eq:mpv}, and with it the conjecture, is known for many pairs, among them all with $d\le58$, or $s\le14$, or $d-s\le14$ \cite[Theorem~1.4]{SF}, \cite[Theorems~1.2 and~1.8(a)]{SFR}."),
("A2.5",r"So if $\nu$ is light in a ball, compared with the masses far away, then most of its mass in a smaller ball lies near a subspace of dimension at most $s+1$.",
 r"So if $\nu$ is light in the ball $B(x_0,Nr)$, compared with the masses far away, then all but a small fraction of the mass of this ball lies outside $B(x_0,r)$ or near an affine subspace of dimension at most $s+1$."),
("A2.1",r"For integers $s$ the theorem is false; an example is $\cH^s$ on a disc.",
 r"For $d-1<s<d$ another quantitative form of Vihtil\"a's theorem is due to Jaye, Nazarov and Volberg \cite[Proposition~3.1]{JNV}: if $\mu$ is finite and $\|K*\mu\|_{L^\infty(\R^d)}\le1$, then for every ball $B(x_0,r_0)$ and every $q\in\N$ the set of all $x\in B(x_0,\frac{r_0}2)$ with $\mu(B(x,r))>\eps_0r^s$ for all $r\in[2^{-q}r_0,\frac{r_0}4]$ has a $\mu$-measure of at most $\frac1q\exp(C\eps_0^{-\beta})\,\mu(B(x_0,r_0))$, $\beta=\frac{s-d+2}{s-d+1}$. The constants of Theorem~\ref{thm:frequent} come from a compactness argument and are not explicit. For integers $s$ Theorem~\ref{thm:frequent} is false; an example is $\cH^s$ on a disc."),
("A2.6",r"In general \eqref{eq:mtp} means that $\nu$ is a Palm version of a stationary random measure, see Mecke \cite[Satz~2.5]{Mec} and Last and Thorisson \cite{LTh}.",
 r"In general, if $\P(\nu\ne0)=1$, then \eqref{eq:mtp} holds if and only if the law of $\nu$ is the Palm measure of a $\sigma$-finite stationary measure on $\cM$, see Mecke \cite[Satz~2.5]{Mec} and Last and Thorisson \cite[Section~2]{LTh}."),
("A2, O1",r"\emph{for all sufficiently large} $R$? Theorem~\ref{thm:growth} gives such a bound for a sequence of radii only.",
 r"\emph{for all sufficiently large} $R$? They would be especially interested in $\eps=\frac s2$. Theorem~\ref{thm:growth} gives such a bound for a sequence of radii only, and with smaller $\eps$."),
("A1.2, A2.3",r"For all large $R$ it gives nothing. In this form, for a sequence of radii, the question was answered before",
 r"For all large $R$ it gives nothing; in that case the answer is known to be yes for $1<s<\frac{1+\sqrt{97}}6\approx1.81$, for $2<s<\frac{1+\sqrt{17}}2\approx2.56$ and, if $d\le11$, for $3<s<\frac{5+\sqrt{217}}6\approx3.29$ \cite[Corollary~4(a)]{RM}, and for every $s>1$ one has $\mu(B(0,R))\ge cR^b$ for all large $R$ with some small $b=b(s)>0$ \cite[Theorem~1]{Gr}. For a sequence of radii the question was answered before"),
("A1.3, A2.3",r"If $d\le19$ or $s\ge d-3$, then \cite[Theorem~3]{Gr} gives all $g<s-1$.",
 r"For $s<d-1$ part~(i) of \cite[Theorem~3]{Gr} gives all $g<s-1$ if $s\le5$, or $d\le19$, or $s\ge d-3$; so for $s<d-1$ Theorem~\ref{thm:growth} is new only if $s>5$. For non-integer $s<d-1$ with $s\le3$, or $s\ge d-3$, or $d\le11$, the exponent $g=\frac23\lceil s\rceil$ is known \cite[Theorem~3]{RM}; it is larger than $s-1$ if $2<s<\frac{11}3$ or $4<s<\frac{13}3$."),
("A1.7",r"By Theorem~\ref{thm:wolff} the Wolff energy is infinite in any case.",
 r"By Theorem~\ref{thm:wolff} the Wolff energy is infinite in any case. For all integers $s$ Chen, Liu and Liu \cite[Theorem~1.1]{CLL} refined \cite[Proposition~10.2]{JN19}: let $\mu$ be nice and reflectionless, with $R$ bounded on $L^2(\mu)$ and $\mu(B(0,r))\ge cr^s$ for large $r$; if the part of the Riesz energy in the directions orthogonal to an $s$-plane is finite, then $\supp\mu$ lies in a translate of this plane."),
("A2.1",r"and for non-integer $s$ this was done by Vihtil\"a \cite{Vih}.",
 r"and for non-integer $s$ this was done by Vihtil\"a \cite{Vih}. The proof of \cite[Proposition~3.1]{JNV} makes Vihtil\"a's argument quantitative and avoids limits of measures."),
("A1.4",r"We expand in powers of $t$ instead of spherical harmonics. This gives a short proof of Theorem~\ref{thm:virial}(a) with constants that do not depend on $d$.",
 r"For $0<\kappa\le4$ and $\kappa+1<s<d-1$ the positivity was proved in \cite[Lemma~14.4(a) and Proposition~14.9]{Gr}, with constants that depend on $d$. We expand in powers of $t$ instead of spherical harmonics. This gives a short proof of Theorem~\ref{thm:virial}(a) with constants that do not depend on $d$."),
("A2.8",r"The constant $\eta$ of this proof tends to $0$ very fast as $s\to\infty$. A more careful argument, with a computer-assisted check of inequalities for elementary functions, gives a constant that does not depend on $s$ either. We do not need this.",
 r"The constant $\eta$ of this proof tends to $0$ very fast as $s\to\infty$. We do not need a better one."),
("A1.8",r"(That a measure with constant Gaussian densities on its support is contained in a plane if one of its blow-downs is flat was proved by Pigati \cite{Pig}, without homogeneity.)",
 r"(A measure with constant Gaussian densities on its support is uniform. That a uniform measure is flat if one of its blow-downs is flat is due to Preiss \cite[Corollary~3.16]{Pre}; in the version of Pigati \cite[Theorem~1.1]{Pig} the Gaussian densities on the support have to be close to a constant at large scales only.)"),
("A1.1",r"For non-integer $s$ it is an open question whether there are nice reflectionless measures $\nu\ne0$ \cite[Question~1.2(a)]{JN19}. A proof that there are none has to use",
 r"For non-integer $s$ it is in general an open question whether there are nice reflectionless measures $\nu\ne0$ \cite[Question~1.2(a)]{JN19}; the cases in which the answer is known are named in Section~\ref{ss:def}. A proof that there are none has to use"),
("A2.7",r"is bounded. So we may apply \eqref{eq:mtp} to $h$.",
 r"is bounded, also if the integrand in the definition of $h$ is replaced by its modulus. So we may apply \eqref{eq:mtp} to $h$, and Fubini's theorem can be used below."),
("A2, O3",r"For every $\eps>0$ there is $\delta>0$, depending only on $s,d,\Lambda,\eps$, such that every measure $\mu$ that satisfies the assumptions of the corollary",
 r"For every $\eps>0$ there is $\delta>0$, depending only on $s,d,\Lambda,\eps$ and $\dist$, such that every measure $\mu$ that satisfies the assumptions of the corollary"),
("A1.2, A2.3",r"\emph{Question~10.4 of \cite{JN19} for all large $R$.} The proof",
 r"\emph{Question~10.4 of \cite{JN19} for all large $R$.} We do not know the answer for the $s\in(1,d-1)$ that are not covered by \cite[Corollary~4(a)]{RM}, in particular for integers $s\ge2$. The proof"),
("A1, O2",r"The kernel $k$ is negative at $(u,t_0)$, and $|k(u,t_0)|/k(0,t_0)$ is at least",
 r"For large $\lambda$ the kernel $k$ is negative at $(u,t_0)$, and $|k(u,t_0)|/k(0,t_0)$ is at least"),
("bookmark",r"\subsection{The comparison with $s_1$}\label{ss:compare}",r"\subsection{The comparison with \texorpdfstring{$s_1$}{s\textunderscore 1}}\label{ss:compare}"),
("A1.7","\\bibitem{ENV10}\n","\\bibitem{CLL}\nL.~Chen, H.~Liu, and H.~Liu, \\emph{Rigidity of reflectionless Riesz measures and Sobolev estimates for Riesz transforms on Lipschitz graphs}, preprint, arXiv:2609.32179 (2026).\n\n\\bibitem{ENV10}\n"),
("A2.1","\\bibitem{LTh}\n","\\bibitem{JNV}\nB.~Jaye, F.~Nazarov, and A.~Volberg, \\emph{The fractional Riesz transform and an exponential potential}, St. Petersburg Math. J. \\textbf{24} (2013), no.~6, 903--938, \\href{https://doi.org/10.1090/S1061-0022-2013-01272-6}{doi:10.1090/S1061-0022-2013-01272-6}; arXiv:1204.2135.\n\n\\bibitem{LTh}\n"),
("A1.8","\\bibitem{Tol25}\n","\\bibitem{Pre}\nD.~Preiss, \\emph{Geometry of measures in $\\R^n$: distribution, rectifiability, and densities}, Ann. of Math. (2) \\textbf{125} (1987), no.~3, 537--643, \\href{https://doi.org/10.2307/1971410}{doi:10.2307/1971410}.\n\n\\bibitem{Tol25}\n"),
]
def apply(t,L):
    for n,a,b in L:
        c=t.count(a); assert c==1,(n,c,a[:80]); print("%-12s line %4d"%(n,t[:t.index(a)].count('\n')+1)); t=t.replace(a,b)
    return t
if __name__=='__main__':
    src,dst=sys.argv[1:3]; t=open(src).read(); assert hashlib.md5(t.encode()).hexdigest()=='cf87ff32ddaf8a6b7f750aca744bbc0c','not the audited draft'
    open(dst,'w').write(apply(t,P)); print('fixes applied:',len(P))
