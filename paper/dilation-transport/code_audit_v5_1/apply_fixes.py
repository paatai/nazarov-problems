# Curated by Paata Ivanisvili
src=open('/agent/repos/nazarov-problems/paper/dilation-transport/main.tex').read()
R=[]
def rep(tag,old,new):
    global src
    n=src.count(old)
    assert n==1,(tag,n)
    src=src.replace(old,new); R.append((tag,len(new)-len(old)))
# 1a abstract
rep('1a',r"In the strictly convex extremal cases every sufficient family contains, up to closure, the needles of localization.",
         r"In certain strictly convex extremal cases every sufficient family contains, up to closure, the needles of localization.")
# 1b end of 1.6
rep('1b',r"In the extremal pairs $(\mu,C)$ that are strictly convex, the needles are those of localization, and the support of every sufficient plan contains all of them (Theorem~\ref{thm:forced}).",
         r"In three families of strictly convex extremal pairs $(\mu,C)$ the needles are those of localization, and the support of every sufficient plan contains all of them (Theorem~\ref{thm:forced}).")
# 1c + 3a intro of Section 13
rep('1c',r"In the strictly convex cases of equality in \eqref{eq:main} every sufficient family contains, up to closure, the needles of the localization method (Theorem~\ref{thm:forced}).",
         r"For three families of strictly convex pairs $(\mu,C)$ with equality in \eqref{eq:main}, every sufficient family contains, up to closure, the needles of the localization method (Theorem~\ref{thm:forced}).")
rep('3a',r"Theorem~\ref{thm:duality} gives a criterion: the family has to carry a superposition of needles.",
         r"Theorem~\ref{thm:duality} gives a criterion: the family has to carry a superposition of needles whose cost is small enough.")
# 1d + 3b Problem 12.1
rep('1d',r"By Corollary~\ref{cor:seg-plans} the segments of every plan that is sufficient for all closed sets $A$ carry a superposition of needles, so for such a plan there is also a proof by needles; and in the strictly convex extremal pairs the plan contains the needles of localization (Theorem~\ref{thm:forced}).",
         r"By Corollary~\ref{cor:seg-plans} the segments of every plan that is sufficient for all closed sets $A$ carry a superposition of needles whose cost is small enough, so for such a plan the bound also follows by integration over needles; and in the strictly convex extremal pairs of \S\ref{sec:seg-extremal} the support of the plan contains the needles of localization (Theorem~\ref{thm:forced}).")
# 1e + 2 in 13.3
rep('1e',"Let $\\cN\\subset C\\times K$ be the set of the extremal needles.",
         "These are not all strictly convex cases of equality. For instance, replace the density $c\\,e^t$ in (E$_0$) by $c\\,e^{t-V(y)}$ with a continuous convex function $V$ on $D$. Then \\eqref{eq:main} is still an equality for some set $A$, and Theorem~\\ref{thm:forced} is still true, with the same proof (at the end of the proof of Lemma~\\ref{lem:seg-pairs} the logarithm of the density is then concave and not affine). We consider only the three families above.\n\nLet $\\cN\\subset C\\times K$ be the set of the extremal needles.")
rep('2',r"These are the transport rays of Monge's map from $\mu_C$ to $\mu$ (Remark~\ref{rem:seg-samemap}), so they are the needles of the localization argument of \S\ref{sec:monge}.",
        r"The intersections of $K$ with these rays and lines are the transport rays of Monge's map from $\mu_C$ to $\mu$ (Remark~\ref{rem:seg-samemap}), that is, the needles of the localization argument of \S\ref{sec:monge}. So an extremal needle is the closure of the part outside $C$ of such a needle. In this sense the extremal needles are the needles of localization.")
# 3c + 9 in 13.4(a)
rep('3c',r"Suppose that the density of $A$ on the segments of a plan implies the sharp bound for closed sets $A$. Then these segments carry, up to closure, a superposition of needles, and integration over these needles is a proof of the bound (Corollary~\ref{cor:seg-plans}).",
         r"Suppose that the density of $A$ on the initial pieces of the segments of a plan implies the sharp bound for closed sets $A$. Then these pieces carry, up to closure, a superposition of needles with value at most $1-\varphi_{\kappa,\delta}(\mu(C))$, and integration over these needles gives the bound (Corollary~\ref{cor:seg-plans}). Here the existence of the superposition is deduced from the bound.")
# 4 in 13.4(c)
rep('4',r"And if strict convexity is dropped in (E$_0$), then the needles are not forced (Remark~\ref{rem:seg-flat}).",
        r"And if strict convexity is dropped in (E$_0$), then the needles need not be forced (Remark~\ref{rem:seg-flat}).")
# 5 Corollary 13.6
rep('5',r"There are a $\kappa$-concave probability measure $\mu$ on $\R^n$ with a density and a closed set $C$ with $\mu(C)=u$ for which the following is true.",
        r"There are a $\kappa$-concave probability measure $\mu$ on $\R^n$ with a density and, in its support $K$, a closed set $C$ with $\mu(C)=u$ for which the following is true.")
# 6 Remark 13.16 and 13.1
rep('6a',r"In Theorem~\ref{thm:duality} the equivalence of (i) and (ii) is true for closed families only, and",
         r"In Theorem~\ref{thm:duality} the equivalence of (i) and (ii) can fail if the family is not closed, and")
rep('6b',r"but for plans and for other families it does (Remark~\ref{rem:seg-borel}).",
         r"but for plans and for other families it can make a difference (Remark~\ref{rem:seg-borel}).")
# 7 Proposition 13.17
rep('7a',r"So $[x,V(x)]\subset C$ and $V(x)\in F$ for $x\in N_0$.",
         r"If $x\in N_0$, then the distance between $x$ and $G$ is less than $R$; so $|x_2|<R+1$, and $V(x)\in K$ because $L\ge2R+4$. Hence $[x,V(x)]\subset C$ and $V(x)\in F$ for $x\in N_0$.")
rep('7b',r"The first marginal of $\gamma$ is $\mu|_C+q(\mu|_{N_0}+\sum_i\mu|_{S_i}+\mu|_F)=\mu_C$,",
         r"The points of $S_i$ have a distance less than $\eta<R$ from $G$, so $C$ is the disjoint union of $N_0$, $S_1$, $S_2$, $S_3$ and $F$. Therefore the first marginal of $\gamma$ is $\mu|_C+q(\mu|_{N_0}+\sum_i\mu|_{S_i}+\mu|_F)=\mu_C$,")
# 8 after Theorem 13.4
rep('8',r"So in these cases a family or a plan that is sufficient for the sharp bound contains \emph{at least} the needles of $\cN$, up to closure.",
        r"The first statements imply that \eqref{eq:main} is an equality for $A=A_0\cap K_0$, where $K_0$ is the interior of $K$: we have $C\cap K_0\subset A_\delta$, so Theorem~\ref{thm:BN} gives $b=\mu(A)\ge\varphi_{\kappa,\delta}(\mu(A_\delta))\ge\varphi_{\kappa,\delta}(\mu(C))=b$. In these cases a family or a plan that is sufficient for the sharp bound contains \emph{at least} the needles of $\cN$, up to closure.")
open('/tmp/main_v5_with_fixes_audit1.tex','w').write(src)
a=src[src.index(r'\begin{abstract}')+len(r'\begin{abstract}'):src.index(r'\end{abstract}')].strip()
print(R); print('abstract',len(a))
