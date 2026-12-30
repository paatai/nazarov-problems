# Curated by Paata Ivanisvili
# replacements proposed by paper audit 2 of Section 12: (number, class, place, old, new)
F=[]
def add(i,c,p,o,n): F.append((i,c,p,o,n))
add('1a','minor','abstract',
 r"The constant $4$ is also sufficient for translates of a symmetric cluster of frequencies with a period of at most $2\pi/|I|$.",
 r"The constant $4$ is also sufficient if the frequencies are the consecutive translates of a symmetric cluster with a period $D\le2\pi/|I|$, and if the cluster is shorter than $D$.")
add('1b','minor','Section 1.2, last paragraph',
 r"we consider lists that consist of translates of one symmetric cluster of frequencies by the multiples of $D\le2\pi/|I|$, for example the pairs $Dj,\,Dj+\epsilon$.",
 r"we consider lists that consist of consecutive translates of one symmetric cluster of frequencies. The cluster lies in an open interval of length $D\le2\pi/|I|$, and it is translated by multiples of $D$. An example are the pairs $Dj,\,Dj+\epsilon$, $0\le j<N$.")
add('2','minor','Remark 12.6, first sentence',
 r"For pairs and $D|I|>2\pi$ we do not know whether the constant $4$ is sufficient for all sets.",
 r"For pairs and $D|I|>2\pi$ we do not know in general whether the constant $4$ is sufficient for all sets. It is sufficient if $n$ and $D|I|$ are larger than an absolute constant. This follows from \cite[Theorem~1.3]{L5}, a theorem on lists without concentration, because an interval of length $\ell$ contains at most $\frac{2\ell}D+2$ elements of the list.")
add('3','minor','after Proposition 12.2',
 r"For $K_i=\{0\}$ and $N_i\ge2$ the number $2\pi/D_i$ is best possible. The known general bounds for the length of such intervals depend only on the largest modulus of the frequencies, see Troch \cite{Tr}; for large $N_i$ they are much smaller than $2\pi/D_i$.",
 r"For one list with $K=\{0\}$ and $N\ge2$ the number $2\pi/D$ is best possible, as the function $\sin^{N-1}\frac{Dx}2$ shows. Two general bounds for the length of such intervals are known. One of them depends only on the largest modulus of the frequencies, see Troch \cite{Tr}; for large $N_i$ it is much smaller than $2\pi/D_i$. The other one is $\pi/h$ if the frequencies are different and all gaps are at most $h$; this is a theorem of Voorhoeve \cite[Corollary~3]{Vo}, also for complex coefficients. For pairs with $N\ge2$ and $\epsilon\ne\frac D2$ we have $h>\frac D2$, and Proposition~\ref{prop:chebyshev} gives more. For clusters with small gaps $\pi/h$ can be larger than $2\pi/D$.")
add('4','minor','after Theorem 12.4',
 r"The bound for general lists is the number $n-1$ plus the quotient of the spread and $D$, so about $\frac32(n-1)$.",
 r"For general lists the best bound that we know is due to Voorhoeve \cite[Corollary~2]{Vo}; here it is about $(\frac32-\theta)(n-1)$ with $\theta=\min\{\frac\epsilon D,1-\frac\epsilon D\}$. In the open strip $p$ is, up to a factor without zeros, of the form $A(u)+u^\sigma B(u)$ with $u=-e^{iD(x-\alpha)}$, $\sigma\in\{\frac\epsilon D,1-\frac\epsilon D\}$, polynomials $A$, $B$ and the principal branch of the power. If $A$ and $B$ are real, then the bound $n-1$ is classical. Its proof is the argument with residues in Step~2 below; compare \cite[Theorem~2.1]{LL} for Markov functions in place of the power. We did not find the case of complex coefficients in the literature.")
add('5','minor','Remark 12.6',
 r"For other lists it would be sufficient that the argument of a certain quotient has a modulus of at most $\frac\pi2$. We know this only for lists of small spread,",
 r"For other lists the gaps can be closed in the same way, and one obtains \eqref{eq:nazarov} with $A=4$ and an additional factor $n$, if no $p\not\equiv0$ in $H_\Lambda$ has $n$ zeros in an interval that is a little longer than $I$, and if the argument of a certain quotient has a modulus of at most $\frac\pi2$. We know the second condition only for lists of small spread,")
add('6','cosmetic','after Theorem 12.1',
 r"For $K_i=\{0\}$ the theorem is contained in \cite[Theorem~1.7]{L3}. That theorem says more:",
 r"For $K_i=\{0\}$ and $D_i<2\pi/|I|$ the theorem is contained in \cite[Theorem~1.7]{L3}, and also if the elements of $\Lambda$ are different and all gaps are smaller than $\pi/|I|$. That theorem says more:")
add('7','cosmetic','abstract',
 r"For progressions with missing terms we estimate the mean cost of the removal of one term. The exact constants",
 r"For progressions with missing terms we estimate the mean cost of the removal of one term. For clusters we count real zeros and use a theorem of a companion paper. The exact constants")
add('8','cosmetic','Step 3(c) of the proof of Theorem 12.4',
 r"The exponent is largest if $\Lambda_h,\Lambda_{h-1},\dots,\Lambda_1$ are consecutive blocks in this order.",
 r"The exponent is largest if $\Lambda_h,\Lambda_{h-1},\dots,\Lambda_1$ are consecutive blocks in this order, so that $\Lambda_h$ contains the smallest frequencies.")
add('9','cosmetic','proof of Proposition 12.5, first sentence',
 r"We may assume that $D=1$, $\Lambda=\Lambda_n(\epsilon)$, $n\ge2$, and that the numbers",
 r"If two of the $y_l$ are equal, then the right side is $0$. So we may assume that $D=1$, $\Lambda=\Lambda_n(\epsilon)$, $n\ge2$, and that the numbers")
add('ref-a','minor','bibliography (for issue 2)',
 r"\bibitem[LA]{LA}",
 r"\bibitem[L5]{L5}"+"\n"+r"Curated by Paata Ivanisvili, \emph{Tur\'an's lemma for measurable sets: dense sets and widely spread frequencies}, companion preprint, version~1.1, 2026."+"\n\n"+r"\bibitem[LA]{LA}")
add('ref-b','minor','bibliography (for issue 4)',
 r"\bibitem[Na1]{N1}",
 r"\bibitem[LL]{LL}"+"\n"+r"G.~L\'opez Lagomasino, \emph{An introduction to multiple orthogonal polynomials and Hermite--Pad\'e approximation}, in: Orthogonal Polynomials: Current Trends and Applications, SEMA SIMAI Springer Ser., vol.~22, Springer, Cham, 2021, pp.~237--271; arXiv:1910.08548."+"\n\n"+r"\bibitem[Na1]{N1}")
add('ref-c','minor','bibliography (for issues 3, 4)',
 r"P.~Tur\'an, \emph{Eine neue Methode in der Analysis und deren Anwendungen}, Akad\'emiai Kiad\'o, Budapest, 1953.",
 r"P.~Tur\'an, \emph{Eine neue Methode in der Analysis und deren Anwendungen}, Akad\'emiai Kiad\'o, Budapest, 1953."+"\n\n"+r"\bibitem[Vo]{Vo}"+"\n"+r"M.~Voorhoeve, \emph{A generalization of Descartes' rule}, J. London Math. Soc. (2) \textbf{20} (1979), no.~3, 446--456. We use the numbering of the preprint ZW 115/78, Mathematisch Centrum, Amsterdam, 1978.")
