# Curated by Paata Ivanisvili
# Audit 1 of paper/a1-weak-type-exact: list of issues with exact old and new texts (applied to a copy by apply.py).
I=[]
def add(no,cls,place,why,old,new,f='main'): I.append(dict(no=no,cls=cls,place=place,why=why,old=old,new=new,f=f))
add(1,'minor','Lemma 2.1(e), proof','For the multipliers $\\pm1$ the function $U$ is concave only on horizontal and vertical segments of the $(a,b)$-plane (Lemma 2.1(c)), and the segment with fixed $y$ is neither. So "for fixed $y$, $U$ is concave in $x$" is not available for this class. The conclusion is true: with $a+b=2c$, $U(c,b,s)\\ge\\frac12U(a,b,s)+\\frac12U(b,b,s)$, $U(c,a,s)\\ge\\frac12U(a,a,s)+\\frac12U(b,a,s)$, $U\\ge0$ on the diagonal, and then concavity in the second variable at $c$.',
r"For fixed $y$, $U$ is even and concave in $x$, so $x=0$ is the worst case; and $0\le U(0,-c,s)\le\frac sQU(0,-c,Q)$ by (b), (d).",
r"Here $x=0$ is the worst case: if $a+b=2c$ in the coordinates \eqref{eq:ab}, then concavity in $a$ and in $b$, symmetry and $U\ge0$ on the diagonal give $U(c,c,s)\ge\frac12U(c,a,s)+\frac12U(c,b,s)\ge\frac12U(a,b,s)$. Moreover $0\le U(0,-c,s)\le\frac sQU(0,-c,Q)$ by (b), (d).")
add(2,'minor','Lemma 2.1(d), proof','The choice $\\varepsilon=0$ is not allowed in the class $\\varepsilon_J=\\pm1$. It is not needed: if $\\psi<0$ on $J$, the gain of $J$ was 0, and the construction in (b) keeps the cost for every choice of the signs.',
r"use the construction in (b), with $\eps=0$ if $\psi<0$ on $J$.",
r"use the construction in (b); if $\psi<0$ on $J$, the signs can be chosen arbitrarily, because the gain of $J$ was $0$ and the cost does not change.")
add(3,'minor','Section 12, upper bounds in decimals','Lemma 3.9 works with $U(\\cdot,Q)$ only and gives $C\\le a_0+C\\eta/(2\\Lambda)$, that is, $c_1(1-\\eta/\\theta)^{-1}$ in the present notation, without the factor $Q$. The bound with $Q$ needs the hypothesis for all $s$ and the barrier $\\frac\\eta QV(\\nu(z-p),w,m)$ of Section 2.7.',
r"As in the proof of Lemma~\ref{lem:rescaled}, a bound of this form for $U$ gives $C(Q)\le c_1\bigl(1-\frac\eta{Q\theta}\bigr)^{-1}$.",
r"A bound of this form for $U$ gives $C(Q)\le c_1\bigl(1-\frac\eta{Q\theta}\bigr)^{-1}$. Indeed, let $p=(c_1,c_1)$, $\nu=\frac{Q\theta}\eta$ and $L(z,w,m)=\frac\eta Q\,V(\nu(z-p),w,m)$. If $\min(a,b)\le c_1\le\max(a,b)$, then $L=\frac wQ\eta-\theta m|x|\ge V$. In a splitting of a point with $a,b>c_1$ every child has a coordinate larger than $c_1$; so Step~4 of the proof of Theorem~\ref{thm:const}(a) applies without Step~3.")
add(4,'minor','Section 1.9, credits','The order $Q\\log Q$ from below was first proved for the Hilbert transform by Lerner, Nazarov and Ombrosi (Anal. PDE 13 (2020), 1939-1954); [IV17] says in its abstract that it follows their ideas, and the printed [NRVV18] cites them (Remark 2.4 there). The paper does not name them.',
r"Lower bounds: $\frac1{515}Q(\log Q)^{1/3}$ for $Q\ge4$ in \cite{NRVV18}, the order $Q\log Q$ in \cite{IV17}, and $\liminf",
r"Lower bounds: $\frac1{515}Q(\log Q)^{1/3}$ for $Q\ge4$ in \cite{NRVV18}, the order $Q\log Q$ in \cite{IV17}, following the ideas of Lerner, Nazarov and Ombrosi \cite{LNO} for the Hilbert transform, and $\liminf")
add(5,'minor','Bibliography','New entry for issue 4.',
r"\bibitem[LOP]{LOP}",
r"""\bibitem[LNO]{LNO} A.~K. Lerner, F.~Nazarov, and S.~Ombrosi, \emph{On the sharp upper bound related to the weak Muckenhoupt--Wheeden conjecture}, Anal. PDE \textbf{13} (2020), no.~6, 1939--1954, \href{https://doi.org/10.2140/apde.2020.13.1939}{doi:10.2140/apde.2020.13.1939}; arXiv:1710.07700.
\bibitem[LOP]{LOP}""")
add(6,'cosmetic','Remark 5.8 (and (1.21) for $a=b$)','(1.21) is stated for $0<a\\le b$, the reason is given for $a<b$ only. For $a=b<c^*$ formula (5.13) gives the same, and for $a=b\\ge c^*$ one has $U^*(b,b,s)=0$ for all $s$, and both sides are 0.',
r"(for $a<b$ by the proof of Proposition~\ref{prop:foliation}).",
r"(for $a<b$ by the proof of Proposition~\ref{prop:foliation}; for $a=b<c^*$ in the same way, and for $a=b\ge c^*$ both numbers are $0$).")
add(7,'cosmetic','Section 2.10, taut string','The mesh $h$ is not used.',
r"let $0<s_1<\dots<s_M=C'$ be nodes with the mesh $h$.",
r"let $0<s_1<\dots<s_M=C'$ be finitely many nodes.")
add(8,'cosmetic','Section 12, lower bounds','The stored number for $Q=1.2$ is $1.2-4.4\\cdot10^{-17}$; the text names only 1.05 and 1.1. The bound holds by monotonicity.',
r"For $Q=1.05$ and $1.1$ the computation was made with a number $Q'>Q$, $Q'-Q<10^{-16}$.",
r"For $Q=1.2$ the computation was made with a number $Q'<Q$, $Q-Q'<10^{-16}$, and $C(Q)\ge C(Q')$. For $Q=1.05$ and $1.1$ it was made with a number $Q'>Q$, $Q'-Q<10^{-16}$.")

add(9,'cosmetic','Section 3, first paragraph (used in Lemma 3.1(b))','Lemma 3.1(b) uses that $f$ is continuous. The text says "continuous if it is locally bounded", but a lower bound for $f$ is not mentioned. It is automatic: on a rectangle a separately concave function is at least the minimum over the four corners.',
r"A function on $\R^2$ is called \emph{separately concave} if it is concave in $a$ and in $b$; it is then continuous if it is locally bounded.",
r"A function on $\R^2$ is called \emph{separately concave} if it is concave in $a$ and in $b$. On a rectangle it is at least the minimum of its values at the four corners; so it is continuous if it is locally bounded above.")
