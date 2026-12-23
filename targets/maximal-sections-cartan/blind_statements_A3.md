Curated by Paata Ivanisvili

# Blind statements A3: $SU(3)$-invariant convex bodies in $\mathbb R^8$ (problem N110)

Definitions, hypotheses and conclusions only. This file is self-contained. (If you want to work without any hint, do not open the other files of this folder.)

**Definitions.** $\mathbb R^8$ is the space of traceless Hermitian $3\times3$ matrices with the scalar product $\langle x,y\rangle=\operatorname{tr}xy$. $SU(3)$ acts by $g\cdot x=gxg^*$; *invariant* means $SU(3)$-invariant. A *convex body* is a compact convex set with interior points; no smoothness is assumed. For a convex body $K\subset\mathbb R^8$ and $u\in S^7$ let
$$M_K(u)=\max_{t\in\mathbb R}\mathrm{vol}_7\big(K\cap(u^\perp+tu)\big),\quad P_K(u)=\mathrm{vol}_7(K|u^\perp),\quad A_K(u)=\mathrm{vol}_7(K\cap u^\perp).$$
Let $q=\frac1{\sqrt2}\operatorname{diag}(1,0,-1)$, $q'=\frac1{\sqrt6}\operatorname{diag}(-1,2,-1)$, $u_\varepsilon=\cos\varepsilon\,q+\sin\varepsilon\,q'$, and $a(\varepsilon,t)=\mathrm{vol}_7(K\cap(u_\varepsilon^\perp+tu_\varepsilon))$.

**Claim 1.** Let $K\subset\mathbb R^8$ be an invariant convex body such that $P_K$ and $M_K$ are constant on $S^7$. Then $K$ is a ball.

**Claim 2.** The conclusion of Claim 1 holds if $P_K$ and $M_K$ are constant only in a neighbourhood of $\{u\in S^7:\det u=0\}$.

**Claim 3.** For every invariant convex body $K\subset\mathbb R^8$ the functions $\varepsilon\mapsto P_K(u_\varepsilon)$, $A_K(u_\varepsilon)$ are twice differentiable at $0$, $a$ is of class $C^2$ near $(0,0)$, $a_{tt}(0,0)<0$, and
$$\frac{d^2}{d\varepsilon^2}\Big|_{\varepsilon=0}(P_K-A_K)(u_\varepsilon)=9\,(P_K-A_K)(q),\qquad\frac{a_{t\varepsilon}(0,0)^2}{|a_{tt}(0,0)|}\le4\,(P_K-A_K)(q).$$

**Questions for the reader.** (a) Prove or refute each claim. (b) Is the constant $4$ in Claim 3 best possible? (c) Does your proof work for the groups $SO(3)$, $Sp(3)$, $F_4$ on traceless Hermitian $3\times3$ matrices over $\mathbb R,\mathbb H,\mathbb O$?
