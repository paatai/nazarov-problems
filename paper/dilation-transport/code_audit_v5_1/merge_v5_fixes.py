# Curated by Paata Ivanisvili
# Merges the fixes of both paper audits of version 5 (AUDIT_v5_1.md = "A", AUDIT_v5_2.md = "B") into the audited draft
# (main.tex md5 cbb6b07102099aa45d44afae49049a4a). Usage: python3 merge_v5_fixes.py <audited main.tex> <new main.tex>
import re, sys, hashlib
src, dst = sys.argv[1:3]
s = open(src, encoding='utf-8').read()
assert hashlib.md5(s.encode()).hexdigest() == 'cbb6b07102099aa45d44afae49049a4a', 'not the audited draft'
n_lines = s.count('\n'); R = []
def rep(tag, a, b):
    global s
    assert s.count(a) == 1, (tag, s.count(a), a[:70])
    s = s.replace(a, b); R.append(tag)

# ---- abstract: B1 (with A1a, B2)
rep('abstract, B1 (shortening)', r"be the set of points $x\in A$ such that $A$ occupies", r"be the set of $x\in A$ such that $A$ occupies")
rep('abstract, B1 (shortening)', r"and remarked that it is not known whether sharp", r"and remarked that it is unknown whether sharp")
rep('abstract, B1', r"In every dimension $n\ge2$ it is false for the Knothe map and for the Brenier map, already for the uniform measure on a cube, but it is true for Monge's map for the cost $|x-y|$. The proof for Monge's map decomposes $\mu$ into the transport rays, which are Klartag's needles, so it is also a localization argument. For general families of segments that start in $C$ we prove a duality:",
    r"For $n\ge2$ it is false for the Knothe map and for the Brenier map, already for the uniform measure on a cube, but it is true for Monge's map, the optimal map for the cost $|x-y|$ that is monotone on transport rays. The proof decomposes $\mu$ into these rays, which are Klartag's needles, so it is also a localization argument. For families of segments that start in $C$ we prove a duality:")
rep('abstract, A1a = B2', r"In the strictly convex extremal cases every sufficient family contains, up to closure, the needles of localization.",
    r"In some strictly convex extremal cases every sufficient family contains, up to closure, the needles of localization.")
rep('abstract, B1', r"This does not exclude a proof that never mentions needles; whether there is one for $n\ge2$ remains open. On the line the density on whole segments, as in Bobkov's arguments, does not suffice. We also give a second proof in dimension one, by increasing maps from an extremal measure.",
    r"This does not exclude a proof by transference plans that never mentions needles; whether there is one for $n\ge2$ remains open. On the line the density on whole segments, as used by Bobkov, does not suffice. We also give a second proof on the line, by increasing maps from an extremal measure.")

# ---- end of Section 1.6: A1b = B2, A2 = B3
rep('1.6, A1b = B2', r"In the extremal pairs $(\mu,C)$ that are strictly convex, the needles are those of localization, and the support of every sufficient plan contains all of them (Theorem~\ref{thm:forced}).",
    r"We also consider three classes of strictly convex extremal pairs $(\mu,C)$, for $\kappa>0$, $\kappa=0$ and $\kappa<0$ (\S\ref{sec:seg-extremal}). There the needles are the parts outside $C$ of the needles of localization, and the support of every sufficient plan contains all of them (Theorem~\ref{thm:forced}).")

# ---- Problem 12.1: A3b, A1d = B4
rep('12.1, A3b = B4', r"By Corollary~\ref{cor:seg-plans} the segments of every plan that is sufficient for all closed sets $A$ carry a superposition of needles, so for such a plan there is also a proof by needles; and in the strictly convex extremal pairs the plan contains the needles of localization (Theorem~\ref{thm:forced}).",
    r"By Corollary~\ref{cor:seg-plans} the segments of every plan that is sufficient for all closed sets $A$ carry, up to closure, a superposition of needles whose cost is small enough. Here the word needle has the wider sense of \S\ref{sec:seg-setting}, and the needles may cross. So for such a plan the bound also follows by integration over these needles; and in the strictly convex extremal pairs of \S\ref{sec:seg-extremal} the support of the plan contains the needles of localization (Theorem~\ref{thm:forced}).")

# ---- Section 13: title and introduction
rep('13, title, B2', r"A duality, and forced needles in the strictly convex extremal cases}\label{sec:segments}", r"A duality, and forced needles in strictly convex extremal cases}\label{sec:segments}")
rep('13, introduction, A3a', r"Theorem~\ref{thm:duality} gives a criterion: the family has to carry a superposition of needles.",
    r"Theorem~\ref{thm:duality} gives a criterion: the family has to carry a superposition of needles whose cost is small enough.")
rep('13, introduction, A1c = B2', r"In the strictly convex cases of equality in \eqref{eq:main} every sufficient family contains, up to closure, the needles of the localization method (Theorem~\ref{thm:forced}).",
    r"For three classes of strictly convex cases of equality in \eqref{eq:main} every sufficient family contains, up to closure, the needles of the localization method (Theorem~\ref{thm:forced}; the exact meaning is explained in \S\ref{sec:seg-extremal}).")
rep('13.1, A6b', r"but for plans and for other families it does (Remark~\ref{rem:seg-borel}).", r"but for plans and for other families it can make a difference (Remark~\ref{rem:seg-borel}).")

# ---- Section 13.3
rep('13.3, title, B2', r"\subsection{The strictly convex extremal pairs}\label{sec:seg-extremal}", r"\subsection{Three classes of strictly convex extremal pairs}\label{sec:seg-extremal}")
rep('13.3, A2 = B3, A1e = B2', r"These are the transport rays of Monge's map from $\mu_C$ to $\mu$ (Remark~\ref{rem:seg-samemap}), so they are the needles of the localization argument of \S\ref{sec:monge}.",
    r"The intersections of $K$ with these rays and lines are the transport rays of Monge's map from $\mu_C$ to $\mu$ (Remark~\ref{rem:seg-samemap}), that is, the needles of the localization argument of \S\ref{sec:monge}. So the segments of $\cN$ are the parts of these needles outside $C$, together with their initial points in $C$; for short we call them the needles of localization, too."
    "\n\n"
    r"The list (E$_+$), (E$_0$), (E$_-$) does not contain all strictly convex pairs with equality in \eqref{eq:main}, and we do not determine all of them. For example, in (E$_0$) the density $c\,e^{t-V(y)}$ with a continuous convex function $V$ on $D$ is possible as well. Theorem~\ref{thm:forced} and its proof remain true for such a pair, because the density enters only through its positivity, its concavity and \eqref{eq:seg-product}.")
rep('13.3, A8', r"So in these cases a family or a plan that is sufficient for the sharp bound contains \emph{at least} the needles of $\cN$, up to closure.",
    r"The first statements imply that \eqref{eq:main} is an equality for $A=A_0\cap K_0$, where $K_0$ is the interior of $K$: we have $C\cap K_0\subset A_\delta$, so Theorem~\ref{thm:BN} gives $b=\mu(A)\ge\varphi_{\kappa,\delta}(\mu(A_\delta))\ge\varphi_{\kappa,\delta}(\mu(C))=b$. In these cases a family or a plan that is sufficient for the sharp bound contains \emph{at least} the needles of $\cN$, up to closure.")
rep('13.6 (Corollary), B5 = A5', r"There are a $\kappa$-concave probability measure $\mu$ on $\R^n$ with a density and a closed set $C$ with $\mu(C)=u$ for which the following is true.",
    r"There are a closed convex set $K\subset\R^n$, a $\kappa$-concave probability measure $\mu$ with a density and with $\mu(K)=1$, and a closed set $C\subset K$ with $\mu(C)=u$ for which the following is true.")

# ---- Section 13.4
rep('13.4(a), A9, A3', r"Suppose that the density of $A$ on the segments of a plan implies the sharp bound for closed sets $A$. Then these segments carry, up to closure, a superposition of needles, and integration over these needles is a proof of the bound (Corollary~\ref{cor:seg-plans}).",
    r"Suppose that the density of $A$ on the initial pieces of the segments of a plan implies the sharp bound for closed sets $A$. Then these pieces carry, up to closure, a superposition of needles with value at most $1-\varphi_{\kappa,\delta}(\mu(C))$. Its existence is deduced from the bound, and conversely integration over these needles gives the bound (Corollary~\ref{cor:seg-plans}).")
rep('13.4(a), B7', r"So by Corollary~\ref{cor:seg-full} every proof of \eqref{eq:main}, by whatever method, shows that there is such a superposition of needles for every $\kappa$-concave $\mu$ with a density and every closed $C$.",
    r"By Corollary~\ref{cor:seg-full} every proof of \eqref{eq:main}, by whatever method, shows that for every $\kappa$-concave $\mu$ with a density and every closed $C$ there is a superposition of needles along $C\times K$ that proves the sharp bound.")
rep('13.4(c), A4', r"then the needles are not forced (Remark~\ref{rem:seg-flat}).", r"then the needles need not be forced (Remark~\ref{rem:seg-flat}).")

# ---- Section 13.7
rep('13.16, B6 = A6a', r"In Theorem~\ref{thm:duality} the equivalence of (i) and (ii) is true for closed families only, and the ``if'' parts",
    r"In Theorem~\ref{thm:duality} the implication from (i) to (ii) is in general false for families that are not closed, and the ``if'' parts")
rep('13.17, A7a', r"So $[x,V(x)]\subset C$ and $V(x)\in F$ for $x\in N_0$.",
    r"If $x\in N_0$, then the distance between $x$ and $G$ is less than $R$; so $|x_2|<R+1$, and $V(x)\in K$ because $L\ge2R+4$. Hence $[x,V(x)]\subset C$ and $V(x)\in F$ for $x\in N_0$.")
rep('13.17, A7b', r"The first marginal of $\gamma$ is $\mu|_C+q(\mu|_{N_0}+\sum_i\mu|_{S_i}+\mu|_F)=\mu_C$,",
    r"The points of $S_i$ have a distance less than $\eta<R$ from $G$, so $C$ is the disjoint union of $N_0$, $S_1$, $S_2$, $S_3$ and $F$. Therefore the first marginal of $\gamma$ is $\mu|_C+q(\mu|_{N_0}+\sum_i\mu|_{S_i}+\mu|_F)=\mu_C$,")
rep('13.19, B optional (iv)', r"If $2\eps(1+a)<a$, then $g$ increases in $\lambda$, and $g(v,1-\delta)=g_1$.",
    r"If $2\eps(1+a)<a$, then $2\eps<1$, so for every $\lambda$ the map $v\mapsto v+(\lambda-1+\delta)\eps\zeta(v)$ is an increasing bijection of $[-1,1]$, and $(v,\lambda)$ are indeed coordinates on $G$; moreover $g$ increases in $\lambda$, and $g(v,1-\delta)=g_1$.")

open(dst, 'w', encoding='utf-8').write(s)
a = re.search(r'\\begin\{abstract\}\n(.*?)\n\\end\{abstract\}', s, re.S).group(1)
print(len(R), 'replacements; abstract', len(a), 'characters; lines', n_lines, '->', s.count('\n'))
