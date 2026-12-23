Curated by Paata Ivanisvili

# Blind statements A: constant projections, and constant maximal sections on almost all directions

Definitions, hypotheses and conclusions only. (If you want to work without any hint, do not open the other files of this folder.)

**Definitions.** A *convex body* in $\mathbb R^d$ is a compact convex set with interior points. For a convex body $K\subset\mathbb R^d$ and $u\in S^{d-1}$ let
$$M_K(u)=\max_{t\in\mathbb R}\mathrm{vol}_{d-1}\big(K\cap(u^\perp+tu)\big),\qquad P_K(u)=\mathrm{vol}_{d-1}(K|u^\perp),$$
where $K|u^\perp$ is the orthogonal projection of $K$ on the hyperplane $u^\perp$ through the origin. $h_K$ is the support function of $K$ on $S^{d-1}$. A *body of revolution* with the axis $\mathbb Re$, $|e|=1$, is a convex body that is invariant under all $T\in O(d)$ with $Te=e$. The angle between a line $\mathbb Re$ and a subspace $H$ is denoted by $\angle(e,H)\in[0,\frac\pi2]$.

**Claim 1.** Let $e\in S^3$, let $0<a_0<a_1<1$, and let $\mathcal W$ be a neighbourhood of the constant function $1$ in $C^\infty(S^3)$. There are a convex body of revolution $K\subset\mathbb R^4$ with the axis $\mathbb Re$, which is not a ball, and a number $c_1<\frac{4\pi}3$ such that

* $h_K\in\mathcal W$,
* $P_K(u)=\frac{4\pi}3$ for all $u\in S^3$,
* $M_K(u)=c_1$ for all $u\in S^3$ with $a_0\le|\langle u,e\rangle|\le a_1$.

**Claim 2.** For every $\delta>0$ there is a convex body $K\subset\mathbb R^4$, not a ball, and there are constants $c_1<c_2$ such that $P_K\equiv c_2$ on $S^3$ and $M_K=c_1$ on a compact set of directions whose complement in $S^3$ has (surface) measure less than $\delta$.

**Claim 3.** Let $K\subset\mathbb R^d$, $d\ge3$, be a body of revolution with the axis $\mathbb Re$. Then $M_K(u)=P_K(u)$ for $u=\pm e$ and for all $u\in S^{d-1}$ with $u\perp e$.

**Claim 4.** Let $d\ge4$, $e\in S^{d-1}$, $0<a_0<a_1<1$. There are a convex body of revolution $K\subset\mathbb R^d$ with the axis $\mathbb Re$, with a $C^\infty$ boundary of positive curvature, which is not a ball, and constants $c_1<c_2$ such that for every 3-dimensional linear subspace $H\subset\mathbb R^d$

* $\mathrm{vol}_3(K|H)=c_2$, and
* $\max_{x\in\mathbb R^d}\mathrm{vol}_3(K\cap(H+x))=c_1$ if $a_0\le\sin\angle(e,H)\le a_1$.

**Questions for the reader.** (a) Prove or refute each claim. (b) Do you know a source that contains Claim 1 or 2? (c) Does your method give Claim 1 in $\mathbb R^3$?
