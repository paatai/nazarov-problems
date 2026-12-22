Curated by Paata Ivanisvili

# Blind statements A2: constant projections, and constant maximal sections on almost all directions, in dimension 3

Definitions, hypotheses and conclusions only. (If you want to work without any hint, do not open the other files of this folder.)

**Definitions.** A *convex body* in $\mathbb R^d$ is a compact convex set with interior points. For a convex body $K\subset\mathbb R^d$ and $u\in S^{d-1}$ let
$$M_K(u)=\max_{t\in\mathbb R}\mathrm{vol}_{d-1}\big(K\cap(u^\perp+tu)\big),\qquad P_K(u)=\mathrm{vol}_{d-1}(K|u^\perp),$$
where $K|u^\perp$ is the orthogonal projection of $K$ on $u^\perp$. $h_K$ is the support function of $K$ on $S^{d-1}$. A *body of revolution* with the axis $\mathbb Re$, $|e|=1$, is a convex body that is invariant under all $T\in O(d)$ with $Te=e$. $\kappa_n$ is the volume of the unit ball of $\mathbb R^n$, $|S^{d-2}|$ the surface measure of the unit sphere of $\mathbb R^{d-1}$. The angle between a line $\mathbb Re$ and a subspace $H$ is $\angle(e,H)\in[0,\frac\pi2]$.
For $d\ge3$ let $t$ be a random variable with values in $[0,1]$ and with the density $c_d(1-t^2)^{(d-4)/2}$.

**Claim 1.** Let $3\le d\le6$, $e\in S^{d-1}$, $0<a_0<a_1<1$, and let $\mathcal W$ be a neighbourhood of the constant function $1$ in $C^\infty(S^{d-1})$. There is $\delta>0$ such that for every $c_1\in(\kappa_{d-1}-\delta,\kappa_{d-1})$ there is a convex body of revolution $K\subset\mathbb R^d$ with the axis $\mathbb Re$, which is not a ball, with

* $h_K\in\mathcal W$,
* $P_K(u)=\kappa_{d-1}$ for all $u\in S^{d-1}$,
* $M_K(u)=c_1$ for all $u\in S^{d-1}$ with $a_0\le|\langle u,e\rangle|\le a_1$.

**Claim 2.** For every $\delta>0$ there are a convex body $K\subset\mathbb R^3$, not a ball, and constants $c_1<c_2$ such that $P_K\equiv c_2$ on $S^2$ and $M_K=c_1$ on a compact set of directions whose complement in $S^2$ has measure less than $\delta$.

**Claim 3.** Let $d\ge3$ and $0<S_0<S_1<1$. Suppose that there is $g_0\in C^\infty[0,1]$, constant near $0$, such that $\operatorname{Var}g_0(St)=(1-S^2)^{-1}$ and $g_0(S)\ne\mathbb E\,g_0(St)$ for all $S\in[S_0,S_1]$. Then for every neighbourhood $\mathcal W$ of $1$ in $C^\infty(S^{d-1})$ and every sufficiently small $\varepsilon>0$ there is a convex body of revolution $K\subset\mathbb R^d$ with the axis $\mathbb Re$, with $C^\infty$ boundary of positive curvature, $h_K\in\mathcal W$, $P_K\equiv\kappa_{d-1}$ and $M_K(u)=\kappa_{d-1}-\frac12|S^{d-2}|\varepsilon^2$ for all $u$ with $S_0\le\sqrt{1-\langle u,e\rangle^2}\le S_1$.

**Claim 4.** Let $3\le d\le6$ and $0<S_0<S_1<1$. Then there is a function $g_0$ as in Claim 3.

**Claim 5.** Let $2\le k\le5$, $n>k$, $e\in S^{n-1}$, $0<a_0<a_1<1$. There are a convex body of revolution $K\subset\mathbb R^n$ with the axis $\mathbb Re$, with $C^\infty$ boundary of positive curvature, not a ball, and constants $c_1<c_2$ such that for every $k$-dimensional linear subspace $H\subset\mathbb R^n$

* $\mathrm{vol}_k(K|H)=c_2$, and
* $\max_{x\in\mathbb R^n}\mathrm{vol}_k(K\cap(H+x))=c_1$ if $a_0\le\sin\angle(e,H)\le a_1$.

**Questions for the reader.** (a) Prove or refute each claim. (b) Do you know a source that contains Claim 1 or 2 for $d=3$? (c) Is Claim 4 true for all $d\ge3$?
