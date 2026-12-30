# Curated by Paata Ivanisvili
# Applies the fixes of n105_AUDIT_paper_2.md (issues 1-7) to a COPY of main.tex: python3 apply_fixes.py <main.tex> <copy.tex>
import re
import sys; src,dst=sys.argv[1:3]
s=open(src).read(); o=s
R=[]
def rep(tag,a,b):
    global s
    assert s.count(a)==1,(tag,s.count(a),a[:60]); s=s.replace(a,b); R.append((tag,a,b))
# --- abstract (issues 1,2,3)
rep('A1',"and remarked that it is not known whether sharp inequalities can be reached by suitable transference plans, even in dimension one. In such","and remarked that it is unknown whether sharp inequalities can be reached by suitable transference plans, even in dimension one. In such")
rep('A2',"In every dimension $n\\ge2$ it is false for the Knothe map and for the Brenier map, already for the uniform measure on a cube, but it is true for Monge's map for the cost $|x-y|$. The proof for Monge's map decomposes $\\mu$ into the transport rays, which are Klartag's needles, so it is also a localization argument. For general families of segments that start in $C$ we prove a duality:",
"For $n\\ge2$ it is false for the Knothe map and for the Brenier map, already for the uniform measure on a cube, but it is true for Monge's map, the optimal map for the cost $|x-y|$ that is monotone on transport rays. The proof decomposes $\\mu$ into these rays, which are Klartag's needles, so it is also a localization argument. For families of segments that start in $C$ we prove a duality:")
rep('A3',"In the strictly convex extremal cases every sufficient family contains, up to closure, the needles of localization. This does not exclude a proof that never mentions needles; whether there is one for $n\\ge2$ remains open. On the line the density on whole segments, as in Bobkov's arguments, does not suffice. We also give a second proof in dimension one, by increasing maps from an extremal measure.",
"In strictly convex model cases every sufficient family contains, up to closure, the needles of localization. This does not exclude a proof by transference plans that never mentions needles; whether there is one for $n\\ge2$ remains open. On the line the density on whole segments, as used by Bobkov, does not suffice. We also give a second proof on the line, by increasing maps from an extremal measure.")
# --- Section 1.6
rep('B1',"In the extremal pairs $(\\mu,C)$ that are strictly convex, the needles are those of localization, and the support of every sufficient plan contains all of them (Theorem~\\ref{thm:forced}).",
"We also consider three classes of strictly convex extremal pairs $(\\mu,C)$, for $\\kappa>0$, $\\kappa=0$ and $\\kappa<0$ (\\S\\ref{sec:seg-extremal}). There the needles are the parts outside $C$ of the needles of localization, and the support of every sufficient plan contains all of them (Theorem~\\ref{thm:forced}).")
# --- Section 13, introduction
rep('B2',"In the strictly convex cases of equality in \\eqref{eq:main} every sufficient family contains, up to closure, the needles of the localization method (Theorem~\\ref{thm:forced}).",
"For three classes of strictly convex cases of equality in \\eqref{eq:main} every sufficient family contains, up to closure, the needles of the localization method (Theorem~\\ref{thm:forced}; the exact meaning is explained in \\S\\ref{sec:seg-extremal}).")
rep('B0',"A duality, and forced needles in the strictly convex extremal cases}\\label{sec:segments}","A duality, and forced needles in strictly convex extremal cases}\\label{sec:segments}")
rep('B2b',"\\subsection{The strictly convex extremal pairs}\\label{sec:seg-extremal}","\\subsection{Three classes of strictly convex extremal pairs}\\label{sec:seg-extremal}")
# --- Section 13.3
rep('B3',"These are the transport rays of Monge's map from $\\mu_C$ to $\\mu$ (Remark~\\ref{rem:seg-samemap}), so they are the needles of the localization argument of \\S\\ref{sec:monge}.",
"The intersections of $K$ with these rays and lines are the transport rays of Monge's map from $\\mu_C$ to $\\mu$ (Remark~\\ref{rem:seg-samemap}), that is, the needles of the localization argument of \\S\\ref{sec:monge}. So the segments of $\\cN$ are the parts of these needles outside $C$, together with their initial points in $C$; for short we call them the needles of localization, too.\n\nThe list (E$_+$), (E$_0$), (E$_-$) does not contain all strictly convex pairs with equality in \\eqref{eq:main}, and we do not determine all of them. For example, in (E$_0$) the density $c\\,e^{t+\\chi(y)}$ with a continuous concave function $\\chi$ on $D$ is possible as well. Theorem~\\ref{thm:forced} and its proof remain true for such a pair, because the density enters only through its concavity and through \\eqref{eq:seg-product}.")
# --- Problem 12.1
rep('B4',"By Corollary~\\ref{cor:seg-plans} the segments of every plan that is sufficient for all closed sets $A$ carry a superposition of needles, so for such a plan there is also a proof by needles; and in the strictly convex extremal pairs the plan contains the needles of localization (Theorem~\\ref{thm:forced}).",
"By Corollary~\\ref{cor:seg-plans} the segments of every plan that is sufficient for all closed sets $A$ carry, up to closure, a superposition of needles in the wider sense of \\S\\ref{sec:seg-setting} (they may cross), so for such a plan the bound also follows by integration over these needles; and in the strictly convex extremal pairs of \\S\\ref{sec:seg-extremal} the support of the plan contains the needles of localization (Theorem~\\ref{thm:forced}).")
# --- cosmetic
rep('C1',"There are a $\\kappa$-concave probability measure $\\mu$ on $\\R^n$ with a density and a closed set $C$ with $\\mu(C)=u$ for which the following is true.",
"There are a closed convex set $K\\subset\\R^n$, a $\\kappa$-concave probability measure $\\mu$ with a density and with $\\mu(K)=1$, and a closed set $C\\subset K$ with $\\mu(C)=u$ for which the following is true.")
rep('C2',"In Theorem~\\ref{thm:duality} the equivalence of (i) and (ii) is true for closed families only, and the ``if'' parts",
"In Theorem~\\ref{thm:duality} the implication from (i) to (ii) is in general false for families that are not closed, and the ``if'' parts")
rep('C3',"So by Corollary~\\ref{cor:seg-full} every proof of \\eqref{eq:main}, by whatever method, shows that there is such a superposition of needles for every $\\kappa$-concave $\\mu$ with a density and every closed $C$.",
"By Corollary~\\ref{cor:seg-full} every proof of \\eqref{eq:main}, by whatever method, shows that for every $\\kappa$-concave $\\mu$ with a density and every closed $C$ there is a superposition of needles along $C\\times K$ that proves the sharp bound.")
open(dst,'w').write(s)
a=re.search(r'\\begin\{abstract\}\n(.*?)\n\\end\{abstract\}',s,re.S).group(1); print('abstract',len(a)); print(len(R),'replacements; lines',o.count('\n'),s.count('\n'))
