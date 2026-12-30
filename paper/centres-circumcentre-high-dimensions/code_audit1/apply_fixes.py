# Curated by Paata Ivanisvili
# Applies the replacement texts of the report n121_AUDIT_paper_1.md (issues 1-10 and O1) to a COPY of main.tex; test that they fit and compile.
# Usage: python3 apply_fixes.py copy_of_main.tex
import sys, os
p=sys.argv[1]; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
rep(r"satisfies $\tan\varphi<\bigl(d\int_0^{\pi/2}",r"satisfies $\varphi<\frac\pi2$ and $\tan\varphi<\bigl(d\int_0^{\pi/2}")
rep(r"satisfies $\tan\varphi<\frac1{dI_d}$",r"satisfies $\varphi<\frac\pi2$ and $\tan\varphi<\frac1{dI_d}$")
rep("let $f$ be the largest function on $L$ such that","let $f$ be the smallest function on $L$ such that")
rep(r"For $d\ge3$ it is known that $c_{d-1}<\beta_d<\frac d{d+1}$ \cite[Theorem~2]{Two}, where the lower bound comes from thin cylinders over the extremal bodies for $c_{d-1}$.",r"For $d\ge3$ it is known that $c_{d-1}<\beta_d<\frac d{d+1}$ \cite[Theorem~2]{Two}. Thin cylinders over bodies of $\R^{d-1}$ for which $|g-o|/R$ is close to $c_{d-1}$ give the lower bound $\beta_d\ge c_{d-1}$ \cite[Section~10]{Five}.")
rep(r"For $d=2$ the values $\alpha_2=\frac1\pi$ and $\frac1{2\pi}$ and $\varkappa_0$ are from \cite[Theorem~7]{Five}.",r"For $d=2$ the values $\alpha_2=\frac1\pi$ and $\frac1{2\pi}$ are from \cite[Proposition~5.3]{Five}, and $\varkappa_0$ is from \cite[Theorem~7]{Five}.")
i=s.index(r"\subsection{End of the proof}")
s=s[:i]+r"""\begin{remark}
The constant $\sqrt3$ in Lemma~\ref{l:proj} is sharp. Let $e$ and $-e$ be the contact points, and let $z=te$, where $t$ is uniformly distributed in $[-\sqrt3\,\sigma,\sqrt3\,\sigma]$. Then $\E|z|^2=\sigma^2$. For $0<c<\sqrt3\,\sigma$ the condition $\E\,\pi_c(z-x_0)=0$ holds only for $x_0=0$, and $\operatorname{Prob}(z\in D_c)=c/(\sqrt3\,\sigma)$.
\end{remark}

"""+s[i:]
rep("For $y=1$ let $h=0$.)","For $y=1$ let $h=0$.) If $t>0$, then $\\tau_j=-t$ for some $j$, so $\\theta>0$ and $y>0$.") if s.count("For $y=1$ let $h=0$.)")==1 else None
rep(r"$c_0(t)\le c\le1$, $0\le y\le1$, $0\le h\le1$, $\theta=ty$",r"$c_0(t)\le c\le1$, $0\le y\le1$ (and $y>0$ if $t>0$), $0\le h\le1$, $\theta=ty$")
rep(r"and all $y,h\in[0,1]$. The right side",r"and all $y\in(0,1]$, $h\in[0,1]$. The right side")
rep(r"As in \cite[Section~6.8]{High} the function $\varrho(a)$",r"(We use some facts from \cite[Sections~6.4--6.10]{High}. Their proofs do not use the standing assumptions made there, $d\ge12$ and the special direction; they hold for every convex body, every direction and every $d\ge3$. If $K_a=\emptyset$, that is, $a<1-h_K(e)$, we put $v(a)=p(a)=\varrho(a)=0$.) As in \cite[Section~6.8]{High} the function $\varrho(a)$")
rep(r"(5) For every $d\ge2$ we find the best constant, relative to the diameter, for the component of $g-o$ that is orthogonal to contact points of $K$ with its circumscribed sphere, if $o$ is in the convex hull of these points.",r"(5) For every $d\ge2$ we express the best constant, relative to the diameter, for the component of $g-o$ that is orthogonal to contact points of $K$ with its circumscribed sphere, if $o$ is in the convex hull of these points, by extremal problems for concave functions on simplices.")
rep("$k=1.6000\\ldots$","$k=\\frac85$",2)
rep("pdftitle={The circumcentre, the boundary centroid and the Steiner point of a convex body in high dimensions}","pdftitle={The centroids, the Steiner point and the circumcentre of a convex body in high dimensions}")
a=s.index("Steiner symmetrization of $Q_F$ about"); b=s.index(r"by \eqref{e:cn} for $n=d$.\qed"); b+=len(r"by \eqref{e:cn} for $n=d$.\qed")
o=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'O1_shorter_proof.md')).read(); t=o.split("```latex\n")[1].split("```")[0]
s=s[:a]+t+s[b:]
open(p,'w').write(s); print("all replacements fit")
