Curated by Paata Ivanisvili

# Blind statements A3: constant projections, and constant maximal sections on almost all directions, in every dimension

Definitions, hypotheses and conclusions only. (If you want to work without any hint, do not open the other files of this folder.) You may use the statements of `blind_statements_A2.md` as known.

**Definitions.** A *convex body* is a compact convex set with interior points. For a convex body $K\subset\mathbb R^d$ and $u\in S^{d-1}$ let $M_K(u)=\max_t\mathrm{vol}_{d-1}(K\cap(u^\perp+tu))$ and $P_K(u)=\mathrm{vol}_{d-1}(K|u^\perp)$. $h_K$ is the support function on $S^{d-1}$, $\kappa_n$ the volume of the unit ball of $\mathbb R^n$. A *body of revolution* with the axis $\mathbb Re$, $|e|=1$, is a convex body invariant under all $T\in O(d)$ with $Te=e$.

**Claim 1.** Let $d\ge3$, $e\in S^{d-1}$, $\delta>0$, and let $\mathcal W$ be a neighbourhood of the constant $1$ in $C^\infty(S^{d-1})$. There are a closed set $\mathcal D\subset S^{d-1}$ whose complement has surface measure less than $\delta$, and $\delta'>0$, such that for every $c_1\in(\kappa_{d-1}-\delta',\kappa_{d-1})$ there is a convex body of revolution $K\subset\mathbb R^d$ with the axis $\mathbb Re$ and $C^\infty$ boundary of positive curvature, not a ball, with $h_K\in\mathcal W$, $P_K=\kappa_{d-1}$ on $S^{d-1}$ and $M_K=c_1$ on $\mathcal D$.

**Claim 2.** Let $d\ge3$, let $t$ be a random variable on $[0,1]$ with the density $c_d(1-t^2)^{(d-4)/2}$, and let $I_1,\dots,I_J\subset(0,1)$ be disjoint closed intervals. Suppose that $g_0\in C^\infty[0,1]$ is constant near $0$ and that $\operatorname{Var}g_0(St)=(1-S^2)^{-1}$, $g_0(S)\ne\mathbb E\,g_0(St)$ for all $S\in I_1\cup\dots\cup I_J$. Then for every $\mathcal W$ as in Claim 1 and every sufficiently small $\varepsilon>0$ there is a body of revolution $K\subset\mathbb R^d$ with $C^\infty$ boundary of positive curvature, $h_K\in\mathcal W$, $P_K\equiv\kappa_{d-1}$ and $M_K(u)=\kappa_{d-1}-\frac12|S^{d-2}|\varepsilon^2$ for all $u$ with $\sqrt{1-\langle u,e\rangle^2}\in I_1\cup\dots\cup I_J$.

**Claim 3.** Let $d\ge7$, $0<S_0<S_1<1$, $\delta_1>0$. There are $g_0$ and $I_1,\dots,I_J\subset[S_0,S_1]$ as in Claim 2 such that $[S_0,S_1]\setminus\bigcup I_j$ has length less than $\delta_1$.

**Claim 4.** Let $2\le k<n$ and $\delta>0$. There are a convex body $K\subset\mathbb R^n$, not a ball, and constants $c_1<c_2$ such that $\mathrm{vol}_k(K|H)=c_2$ for all $k$-dimensional subspaces $H$, and $\max_x\mathrm{vol}_k(K\cap(H+x))=c_1$ for all $H$ outside a set of invariant probability measure less than $\delta$ in the Grassmannian.
