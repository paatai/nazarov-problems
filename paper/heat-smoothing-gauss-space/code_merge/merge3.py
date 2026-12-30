# Curated by Paata Ivanisvili
# step 3 of the merge: planned texts (read by both paper auditors) and the changes that they require
EX="/cursor/stores/bc-1e1b46d6-99db-5083-8790-16a4527f3ca5/exchange/"; PP=EX+"integration/n213W/paper/"
s=open("/tmp/n213w/v1/m2.tex").read()
def rep(a,b,k=1):
    global s
    assert s.count(a)==k,(s.count(a),a[:90]); s=s.replace(a,b)
i=s.index("Both proofs use duality, as in"); j=s.index("\n",i)
s=s[:i]+r"For $p=2$ the claims are trivial, because $e^{-tN}H_d=e^{-dt}H_d$, and similarly in flat space. So let $p>2$. In Gauss space we use explicit functions without low degrees, on which the semigroup acts exactly. In flat space we use duality, as in \eqref{eq:dist}, and we show that a Gaussian function is far from the functions of low frequency in $L^q$, $q=p'\in(1,2)$."+s[j:]
new=open(PP+"planned_v1_section71.tex").read(); new=new[new.index(r"\subsection"):].rstrip("\n")+"\n\n"
i=s.index(r"\subsection{Gauss space, $n=1$}"); j=s.index(r"\subsection{Flat space}"+"\n"+r"\begin{lemma}\label{lem:inside}")
s=s[:i]+new+s[j:]
rep(r"Let $\lambda$ be as in the theorem. By density the bound holds for all real $f\in L^p(\gamma)$ without Hermite components of degree less than $d$.",r"Let $\lambda$ be as in the theorem. By density, see Section~\ref{ss:other}, the bound holds for all real $f\in L^p(\gamma)$ without Hermite components of degree less than $d$.")
rep(r"\subsection{Other functions}",r"\subsection{Other functions}\label{ss:other}")
rep(r"So Lemma~\ref{lem:inside} gives $\dist_q(G_{s'},\cP^q)\ge\frac12\|G_{s'}\|_q$ for large $n$, as in the proof for Gauss space.",
r"Let $P\in\cP^q$ be radial. By Lemma~\ref{lem:inside} $\|P\|_{L^q(S)}\le o(1)\|P\|_q\le o(1)\bigl(\|G_{s'}-P\|_q+\|G_{s'}\|_q\bigr)$, and therefore"+"\n"+r"""\[
\|G_{s'}-P\|_q\ge\|G_{s'}\|_{L^q(S)}-\|P\|_{L^q(S)}\ge(1-o(1))\|G_{s'}\|_q-o(1)\|G_{s'}-P\|_q .
\]
So $\dist_q(G_{s'},\cP^q)\ge\frac12\|G_{s'}\|_q$ for large $n$.""")
r8=open(PP+"planned_v1_remark81.tex").read(); r8=r8[r8.index("The best constant can also be obtained"):].rstrip("\n")
i=s.index("The direct proof gives more, because the functions $K$ on $\\C^n$"); j=s.index("\\end{remark}",i)
s=s[:i]+r8+r"""

In the other direction, the second transfer in \cite{HI26} leads from a torus to Gauss space, by functions of the form $F(\rho x)$ with a trigonometric polynomial $F$ and $\rho\to\infty$. For $p>2$ it turns the condition $|m|^2\ge d$ into the Gaussian level $b\rho^2d$, where $b$ can be chosen arbitrarily close to $\frac r2$. In this way Theorem~\ref{thm:gauss}(a) gives again Theorem~\ref{thm:flat}(a), with the constant $\frac2p\cdot\frac r2=\frac1{p-1}$. So the two best constants fit together. We omit the details here, too.
"""+s[j:]
open("/tmp/n213w/v1/main.tex","w").write(s); print("ok",len(s))
