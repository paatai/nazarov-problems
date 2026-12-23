# Curated by Paata Ivanisvili
# Audit A: exact replacements for short_proofs.tex (old text -> new text). Usage: python3 fixes.py IN.tex OUT.tex
# Every old text must occur exactly once. The script never writes to IN.tex.
import sys

FIXES = [
# F1. Section on forms, proof of Proposition prop:open
(r"""Let $Q_0\in S$ be a multiple of $y\mapsto\ip y{e(0)}^2$. As $K$ is strictly convex,""",
 r"""Let $Q_0\in S$ be a positive multiple of $y\mapsto\ip y{e(0)}^2$. As $K$ is strictly convex,"""),

# F2. Flotation: why E_+ and E_- lie on the two arcs between X(phi) and X(phi+pi)
(r"""So $K$ satisfies the assumptions of Section~\ref{s:forms}. There are unique numbers $\alpha_\pm(\ph)$ with""",
 r"""So $K$ satisfies the assumptions of Section~\ref{s:forms}. The line through $0$ and $X(\ph)$ meets $\partial K$ in $X(\ph)$ and $X(\ph+\pi)=-X(\ph)$, and it contains $\lambda X(\ph)$. If it is directed from $0$ to $X(\ph)$, then $e'(\ph)$ points to its left side, because $\ip{X(\ph)}{e(\ph)}=h(\ph)>0$. So $E_+(\ph)$ lies on the open arc of $\partial K$ that runs counterclockwise from $X(\ph)$ to $X(\ph+\pi)$, and $E_-(\ph)$ lies on the complementary open arc. Hence there are unique numbers $\alpha_\pm(\ph)$ with"""),

# F3. Flotation, proof of Lemma lem:alpha: continuity and injectivity
(r"""Continuity is clear, and the formula for $\ph+\pi$ follows from $E_\pm(\ph+\pi)=-E_\pm(\ph)$.""",
 r"""The functions $\alpha_\pm$ are continuous, since $E_\pm$ and the inverse of the homeomorphism $X$ are continuous. The formula for $\ph+\pi$ follows from $E_\pm(\ph+\pi)=-E_\pm(\ph)$."""),
(r"""So $p$ determines $\ph$ modulo $2\pi$, and the continuous function $\alpha_-$ is injective. As $\alpha_-(\ph+\pi)=\alpha_-(\ph)+\pi$, it is increasing.""",
 r"""So $p$ determines $\ph$ modulo $2\pi$. As $\alpha_-(\ph+\pi)=\alpha_-(\ph)+\pi$, the continuous function $\alpha_-$ is injective on $\R$, and it is increasing."""),

# F4. Flotation, Step 3 of Lemma lem:open: the two intervals have to be disjoint modulo pi
(r"""Let $U_1,U_2$ be disjoint compact intervals with $\ph_1$ and $\ph_2$ in their interiors, so small that $G>0$""",
 r"""Let $U_1,U_2$ be compact intervals with $\ph_1$ and $\ph_2$ in their interiors, so small that they are disjoint modulo $\pi$ and that $G>0$"""),

# F5. Flotation, remark: complete list of the places where the hypotheses are used
(r"""The hypothesis $\lambda>0$ is used in \eqref{eq:main} and in $\alpha_+-\alpha_-<\pi$. For $\lambda=0$,""",
 r"""The hypothesis $\lambda>0$ is used in the proof of Lemma~\ref{lem:normal}, in \eqref{eq:main} and in $\alpha_+-\alpha_-<\pi$; the symmetry $K=-K$ is used in Lemma~\ref{lem:eq}, in Lemma~\ref{lem:normal} and through the period $\pi$ of $f_Q$. For $\lambda=0$,"""),

# F6. Buoyancy, first paragraph: the factor for the complementary caps
(r"""we get $\delta\,B_\delta(K)=-(|K|-\delta)B_{|K|-\delta}(K)$. So we may assume that $\lambda>0$.""",
 r"""we get $\delta\,B_\delta(K)=-(|K|-\delta)B_{|K|-\delta}(K)$. Hence $B_{|K|-\delta}(K)=\lambda^*K$ with $\lambda^*=-\lambda\delta/(|K|-\delta)$, and we may assume that $\lambda>0$."""),

# F7. Buoyancy, Lemma lem:cap: continuity of t, and a proof of the formula for the derivative in phi for general convex bodies
(r"""Let $c(\ph)$ be the midpoint and $2l(\ph)>0$ the length of its chord; $c$ and $l$ are continuous.""",
 r"""Let $c(\ph)$ be the midpoint and $2l(\ph)>0$ the length of its chord."""),
(r"""$t$ is of class $C^1$ and $t'(\ph)=\ip{c(\ph)}{e'(\ph)}$. If $F$ is a continuous function on $K$,""",
 r"""The functions $c$ and $l$ are continuous, $t$ is of class $C^1$, and $t'(\ph)=\ip{c(\ph)}{e'(\ph)}$. If $F$ is a continuous function on $K$,"""),
(r"""Let $J(\ph,s)=\int_{\{y\in K:\,\ip y{e(\ph)}\ge s\}}F(y)\,dy$. When $\ph$ increases, the point $s\,e(\ph)+\tau e'(\ph)$ of the line $\{\ip y{e(\ph)}=s\}$ enters the half-plane with the speed $\tau$. So, as long as the line meets the interior of $K$, $J$ is of class $C^1$ with $\partial_\ph J=\int F\,\tau\,d\tau$ and $\partial_sJ=-\int F\,d\tau$, where the integrals are taken over the chord. For $F=1$ and $J(\ph,t(\ph))=\delta$ the implicit function theorem gives $t\in C^1$, and $t'$ is the mean value of $\tau$ over the chord.""",
 r"""Let $J(\ph,s)=\int_{\{y\in K:\,\ip y{e(\ph)}\ge s\}}F(y)\,dy$, and let $U$ be the open set of all $(\ph,s)$ for which the line $\{\ip y{e(\ph)}=s\}$ meets the interior of $K$. For $(\ph,s)\in U$ the chord of $K$ on this line depends continuously on $(\ph,s)$. We write its points as $s\,e(\ph)+\tau e'(\ph)$. We claim that $J$ is of class $C^1$ on $U$ with $\partial_\ph J=\int F\,\tau\,d\tau$ and $\partial_sJ=-\int F\,d\tau$, where the integrals are taken over the chord. The second formula follows from Fubini's theorem. For the first one let $\eps>0$ be small, and let $q$ be the intersection point of the lines that belong to $(\ph,s)$ and $(\ph+\eps,s)$. The two half-planes differ by the points $q+\tau e'(\ph+\omega)$ with $0<\omega<\eps$, where $\tau>0$ for the points that enter and $\tau<0$ for the points that leave when $\ph$ is replaced by $\ph+\eps$. So in polar coordinates
\[
J(\ph+\eps,s)-J(\ph,s)=\int_0^\eps\int F(q+\tau e'(\ph+\omega))\,\tau\,d\tau\,d\omega ,
\]
where the inner integral is taken over all real $\tau$ with $q+\tau e'(\ph+\omega)\in K$. As $q\to s\,e(\ph)$ for $\eps\to0$, this gives the right derivative; it is continuous on $U$, and so $J$ is of class $C^1$. For $F=1$ we have $J(\ph,t(\ph))=\delta$ and $\partial_sJ<0$. So the implicit function theorem gives $t\in C^1$, hence $c$ and $l$ are continuous, and $t'$ is the mean value of $\tau$ over the chord."""),

# F8. Buoyancy: X is injective
(r"""So $X$ is a $C^1$ diffeomorphism of $\R/2\pi\Z$ onto $\partial K$, and $h=\ip Xe>0$, since $0$ is an interior point of $K$.""",
 r"""If a point of $\partial K$ had two different outer unit normals, then $X$ would be constant on an interval, contrary to $X'\ne0$. So $X$ is a $C^1$ diffeomorphism of $\R/2\pi\Z$ onto $\partial K$. We have $h=\ip Xe>0$, since the centroid $0$ is an interior point of $K$."""),

# F9. Buoyancy: definition of the number of sign changes
(r"""A zero $\ph$ of $G_Q$ is called degenerate if $G_Q'(\ph)=0$, and simple otherwise.""",
 r"""A zero $\ph$ of $G_Q$ is called degenerate if $G_Q'(\ph)=0$, and simple otherwise. We say that a continuous function on $\R/2\pi\Z$ has at most four sign changes if there are no six points in cyclic order at which it is alternately positive and negative. This property is preserved under uniform limits."""),

# F10. Buoyancy, proof of the theorem: what was used in Lemma lem:notell
(r"""The proof of Lemma~\ref{lem:notell}(i), (iii) did not use the symmetry of $K$.""",
 r"""In the proof of Lemma~\ref{lem:notell}(i), (iii) we used only that $0$ is an interior point of $K$ and that $X$ is injective on $\R/2\pi\Z$."""),
]

if __name__ == "__main__":
    s = open(sys.argv[1]).read()
    for k, (a, b) in enumerate(FIXES):
        n = s.count(a)
        assert n == 1, (k, n, a[:80])
        s = s.replace(a, b)
    assert sys.argv[1] != sys.argv[2]
    open(sys.argv[2], "w").write(s)
    print("applied", len(FIXES), "replacements")
