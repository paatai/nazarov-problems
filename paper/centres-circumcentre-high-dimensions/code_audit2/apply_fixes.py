# Curated by Paata Ivanisvili
# Inserts all replacement texts of n121_AUDIT_paper_2.md (issues 1-10, 12, O1, O2) into COPIES of main.tex and problem.tex in the current folder.
import re
P='../AUDIT_paper_2.md'
rep=open(P,encoding='utf-8').read(); B=[b.rstrip('\n') for b in re.findall(r'```latex\n(.*?)```',rep,re.S)]
print(len(B),'blocks'); s=open('main.tex',encoding='utf-8').read()
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
R(r"for which the angle $\varphi$ between $x-o$ and $s-o$ satisfies $\tan\varphi<\bigl(d\int_0^{\pi/2}\sin^d\psi\dd\psi\bigr)^{-1}$.",B[0])
R(r"satisfies $\tan\varphi<\frac1{dI_d}$",r"satisfies $\varphi<\frac\pi2$ and $\tan\varphi<\frac1{dI_d}$")
i=s.index(r"and let $f$ be the largest function on $L$ such that"); j=s.index(r"\]",i)+2; s=s[:i]+B[1]+s[j:]
R(r"By \cite[Theorem~2]{Two} there is a convex body $K\subset\R^d$ with $o=0$, $R=1$ and $|b|=\beta_d$. We write $\beta=\beta_d$.",B[2])
R(r"we have $\beta_d\le1-\frac1d-(\varkappa-o(1))\,d^{-4/3}$",B[3])
R(r"For $d=2$ the values $\alpha_2=\frac1\pi$ and $\frac1{2\pi}$ and $\varkappa_0$ are from \cite[Theorem~7]{Five}.",B[4])
R(r"\cite[Theorem~2]{Two}, where the lower bound comes from thin cylinders over the extremal bodies for $c_{d-1}$.",B[5])
R(r"\textup{(}If $\theta=0$, the second term in $D$ is omitted.\textup{)}",B[6])
R(r"$c_0(t)\le c\le1$, $0\le y\le1$, $0\le h\le1$",r"$c_0(t)\le c\le1$, $0\le y\le1$, where $y>0$ if $t>0$, $0\le h\le1$"); R(r"all $y,h\in[0,1]$",r"all $y\in(0,1]$, $h\in[0,1]$")
R(r"Hence \cite[Lemma~6.11]{High} gives",B[7])
i=s.index(r"(5) For every $d\ge2$ we find"); j=s.index("these points.",i)+13; s=s[:i]+B[10]+s[j:]
i=s.index("For such a function $F$ let $Q_F="); j=s.index("Steiner symmetrization of $Q_F$ about",i); k=s.index(r"by \eqref{e:cn} for $n=d$.\qed",j)+len(r"by \eqref{e:cn} for $n=d$.\qed"); s=s[:j]+B[11]+r"\qed"+s[k:]
i=s.index(r"\subsection{Proof of (c)}"); s=s[:i]+B[12]+"\n\n"+s[i:]
R(r"\hypersetup{pdftitle={The circumcentre, the boundary centroid and the Steiner point of a convex body in high dimensions}",r"\hypersetup{pdftitle={The centroids, the Steiner point and the circumcentre of a convex body in high dimensions}")
open('main.tex','w',encoding='utf-8').write(s); s=open('problem.tex',encoding='utf-8').read()
i=s.index("Rigorous computations are a part of the proofs of Theorem~\\ref{t:hi}(a)"); j=s.index("only elementary numbers occur.",i)+30; s=s[:i]+B[8]+s[j:]
i=s.index(r"By Theorem~\ref{t:orth} $C\ge h^*_d$, and $h^*_d$ is the best"); j=s.index("other bodies are better.",i)+24; s=s[:i]+B[9]+s[j:]; open('problem.tex','w',encoding='utf-8').write(s)
