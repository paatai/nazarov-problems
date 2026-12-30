# Curated by Paata Ivanisvili
# audit 1: applies the proposed fixes of n189_AUDIT_paper_1.md to a copy of main.tex (every old text must occur exactly once)
import sys
src,dst=sys.argv[1],sys.argv[2]
F=[
("1a", r"for every $\lambda\neq0$, and they asked whether $|C_a+C_b|>0$.",
 r"for every $\lambda\neq0$, and in the last section of \cite{PS} they call it natural to conjecture that $|C_a+C_b|>0$."),
("1b", r"For $\lambda=1$ they left open whether $\mu_a*\mu_b$ is always absolutely continuous, and they repeated the question on $|C_a+C_b|$ \cite[Sections~4 and~5]{NPS}.",
 r"For $\lambda=1$ they left the question open: ``It is still possible that $\mu_a*\mu_b$ is absolutely continuous whenever $d_a+d_b>1$ and $\log b/\log a\notin\Q$'' \cite[after Theorem~4.1]{NPS}. They also recalled the question of \cite{PS} ``whether $C_a+C_b$ has positive Lebesgue measure whenever $d_a+d_b>1$ and $\log b/\log a\notin\Q$'' \cite[Section~5]{NPS}."),
("2", r"it contains the reciprocals of all Pisot and Salem numbers, and we know of no number",
 r"it contains the reciprocals of all integers $\ge3$, of all Pisot numbers and of all Salem numbers, and we know of no number"),
("3", r"for a dense $G_\delta$ set of $\lambda$ \cite{Bra,CS}.",
 r"for a dense $G_\delta$ set of $\lambda$ \cite{Bra,CS}; for $(a,b)=(\frac13,\frac14)$ this is also proved in \cite[Section~1.3]{H1} and \cite[Theorem~1.6]{H4}."),
("4a", r"which treats two integer bases with arbitrary digit sets and weights at every algebraic $\lambda$.",
 r"which treats two integer bases $b,b'$, arbitrary sets of at least two of the digits $0,\dots,b-1$ and $0,\dots,b'-1$ with arbitrary positive weights, and every algebraic $\lambda$."),
("4b", r"(In \cite{H1} the digit sets and weights are arbitrary; there blocks",
 r"(In \cite{H1} arbitrary sets of ordinary digits and arbitrary weights are allowed; there blocks"),
("5", r"the condition $M(\theta)>\theta$ plays a similar role in \cite{H3}.",
 r"the condition $M(\theta)>\theta$ plays a similar role in \cite{H3}; there, too, it is used through a second place at which $\theta$ has absolute value greater than $1$ \cite[Section~4.2]{H3}."),
("6", r"For almost every $\lambda$, and outside a set of $\lambda$ of Hausdorff dimension $0$, absolute continuity of $\nu^\lambda_{a,b}$ is due to Shmerkin and Solomyak \cite[Theorem~D]{ShSo}, for all pairs with $d_a+d_b>1$.",
 r"Let $d_a+d_b>1$. For almost every $\lambda$ the measure $\nu^\lambda_{a,b}$ is absolutely continuous by the classical projection theorem for measures (Marstrand, Kaufman, Mattila); Shmerkin and Solomyak \cite[Theorem~D]{ShSo} proved that the set of the exceptional $\lambda$ has Hausdorff dimension $0$."),
("8a", r"$(2+\sqrt3,3)$ & $1.157\ldots$ & Pisot numbers & algebraic\\",
 r"$(2+\sqrt3,3)$ & $1.157\ldots$ & $2+\sqrt3$ Pisot & algebraic\\"),
("8b", r"& $\ge1.001\ldots$ & Pisot numbers, $q\in\Z$ & algebraic\\",
 r"& $\ge1.001\ldots$ & $1+\sqrt2$ Pisot, $q\in\Z$ & algebraic\\"),
]
s=open(src).read()
for k,a,b in F:
    n=s.count(a); print(k,'occurrences of the old text:',n); assert n==1,k
    s=s.replace(a,b)
open(dst,'w').write(s)
