# Curated by Paata Ivanisvili
# Puts the replacement texts of the report into a scratch copy of main.tex (never into the repository).
# usage: python3 apply_fixes.py <main.tex> <out.tex>; every old text must occur exactly once.
import sys
F=[]
def fix(name,old,new): F.append((name,old,new))
fix('m1',r"\textup{(b)} If $n\ge R_1$, then",r"\textup{(b)} If $n\ge10R_1$, then")
fix('m2',r"in a disc of radius $100R_1$.",r"in a disc of radius $10R_1$.")
fix('m3',r"for $J\le q'\le Q_0$, where $Q_0$ is as large as we like if $\delta_6$ is small.",
 r"for $J\le q'\le Q_0$, where $Q_0$ is as large as we like if $\delta_6$ is small; the exceptional event in Lemma~\ref{lem:clusters} comes from (Q4), so its probability is $O(R^{-A})$ for every $A$.")
fix('m4a',r"If there is one, then $q$ is $(a,\rho)$-harmful for $\mathbb G$, with $\chi=\mathbb F-uK_q$, and $x\in\mathrm{NC}_{b_+}(\mathbb G)\cap Q$.",
 r"Suppose that there is one, and let $\chi=\mathbb F-uK_q$. In the common coordinates the distances of the two spaces differ on $B(q,5R_1)$ by at most $CR_1^3n^{-2}\le1$. So the disc of radius $\rho-1$ about $x$ in the space of $\mathbb G$ is contained in the disc $B(x,\rho)$ of the space of $\mathbb F$, and $\chi$ has the property $A_{\rho-1}(x)$ in the space of $\mathbb G$. Hence $q$ is $(a,\rho-1)$-harmful for $\mathbb G$, and $x\in\mathrm{NC}_{b_+}(\mathbb G)\cap Q$.")
fix('m4b',r"We sum over $Q$ and use Proposition~\ref{prop:harmful} for $\mathbb G$:",
 r"We sum over $Q$ and use Proposition~\ref{prop:harmful} for $\mathbb G$ and $\rho-1$; its proof gives $\pi_4^{\mathbb G}(\eta\rho)$ on the right side, because $\frac w2-1\ge\eta\rho$ in the proof of Lemma~\ref{lem:monotone} also for $w=\frac{\rho-1}{8J+4}-1$:")
fix('m4c',r"c\,a\,\pi_4^{\mathbb F}(\rho)-O(R^{-27})\le C\,\P\{q\text{ is }(a,\rho)\text{-harmful for }\mathbb G\}",
 r"c\,a\,\pi_4^{\mathbb F}(\rho)-O(R^{-27})\le C\,\P\{q\text{ is }(a,\rho-1)\text{-harmful for }\mathbb G\}")
fix('m5',r"Nazarov and Sodin \cite[Question~6.2]{NS10} asked for the mean of this number, in particular for $R=n^{1-\alpha}$ with $0<\alpha<1$.",
 r"Nazarov and Sodin \cite[Question~6.2]{NS10} asked: ``Estimate the mean number of large components of the nodal set whose diameter is much bigger than $1/n$. For instance, of those whose diameter is comparable to $n^{-\alpha}$ with $0<\alpha<1$.'' We study $\E N_R(f_n)$, in particular for $R=n^{1-\alpha}$.")
fix('m6a',r"Known are $cn^{1+\kappa}\le\Var N(f_n)\le Cn^{5/2}$ with a very small $\kappa>0$ \cite{NFA,VU}, and",
 r"Known are $cn^{1+\kappa}\le\Var N(f_n)\le Cn^{5/2}$ for large $n$, with a very small $\kappa>0$ \cite{NFA,VU}, and")
fix('m6b',r"with an absolute constant $\kappa_0>0$ \cite[Theorem~1.3]{NFA}.",r"for $n\ge n_0(\eps)$, with an absolute constant $\kappa_0>0$ \cite[Theorem~1.3]{NFA}.")
fix('c1',r"where $C$ is an absolute constant that comes from the position of the centre and is at most $5$.",r"where the first factor comes from the position of the centre, and $C\le7$ in the exponent.")
P=r"(a) Let $s=s_0=R^{-\delta_6}$, and let $e_0=x,e_1,\dots,e_q$ be a maximal subset"
fix('c2a',P,P.replace(r"$e_0=x,e_1,\dots,e_q$",r"$p_0=x,p_1,\dots,p_q$"))
fix('c2b',r"There are less than $J^2+1$ distances $|e_j-e_l|$,",r"There are less than $J^2+1$ distances $|p_j-p_l|$,")
fix('c2c',r"For this type $|e_j-e_l|<s_{i-1}$ is an equivalence relation",r"For this type $|p_j-p_l|<s_{i-1}$ is an equivalence relation")
fix('c3',r"does not meet $\{d(\cdot,\mathfrak c)\le2r_0\}$. Then $g^+=g^-$ in a neighbourhood of its closure, so it is a component",
 r"does not meet the open set $\{d(\cdot,\mathfrak c)<2r_0\}$. Then $g^+=g^-=h$ on its closure, so it is a component")
fix('c4a',r"By \cite[Lemma~2.2]{LNC}, in the units of $X$,",r"By \cite[Lemma~2.2(b)]{LNC}, in the units of $X$,")
fix('c4b',r"at the points of $B(y,4)$ is at most $e^{-2k}$.",r"at the points of $B(y,4)$ is at most $e^{-2k}$, by the proof of \cite[Lemma~2.2(d)]{LNC}.")
if __name__=='__main__':
    s=open(sys.argv[1]).read()
    for name,old,new in F:
        assert s.count(old)==1,(name,s.count(old))
        s=s.replace(old,new)
    open(sys.argv[2],'w').write(s); print(len(F),'replacements')
