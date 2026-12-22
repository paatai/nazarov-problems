Curated by Paata Ivanisvili

# Blind statements A2: convex bodies with the symmetry of Cartan's cubic, near the ball in the Hausdorff metric (problem N110)

Definitions, hypotheses and conclusions only. Definitions and notation of `blind_statements_A.md` (the bodies in $\mathbb R^{3m+2}$, $m=1,2,4,8$, invariant under $G=SO(3),SU(3),Sp(3),F_4$ on traceless Hermitian $3\times3$ matrices; $M_K$, $P_K$, $A_K$; $s=F(u)$). The claims of that file may be used as known. $B$ is the unit ball, $n=3m+1$, $\sigma$ the normalized surface measure of $S^n$. No smoothness of the bodies is assumed.

**Claim 1.** For each $m\in\{1,2,4,8\}$ there is $\varepsilon>0$ such that every invariant convex body $K$ with $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$ for which $P_K$ and $M_K$ are constant is a ball.

**Claim 2.** For every $\eta>0$ there are $\varepsilon>0$ and $t_0>0$ such that for every invariant convex body $K$ with $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$ and every $u\in S^n$ the function
$$t\mapsto\mathrm{vol}_n\big(K\cap(u^\perp+tu)\big)+\frac{1-\eta}2\,|S^{n-1}|\,t^2$$
is concave on $[-t_0,t_0]$.

**Claim 3.** Let $K\subset\mathbb R^{n+1}$ be any convex body with $0$ in its interior such that $P_K$ is equal to the volume $\kappa_n$ of the unit ball of $\mathbb R^n$ for all directions. For almost every $x\in\partial K$ let $\alpha(x)$ be the angle between $x$ and the outer normal at $x$. Then $\partial K$ has the surface area $|S^n|$ and
$$\int_{S^n}(P_K-A_K)\,d\sigma=\frac{\kappa_n}{|S^n|}\int_{\partial K}(1-\cos\alpha)\,d\mathcal H^n .$$

**Claim 4.** Let $d\ge3$, and let $\Gamma\subset O(d)$ be a closed group with an orbit of codimension at most one in $S^{d-1}$. Let $K$ be a $\Gamma$-invariant convex body with $P_K$ and $M_K$ constant. If $d\notin\{5,8,14,26\}$, then $K$ is a ball. There is $\varepsilon>0$ such that for $d\in\{5,8,14,26\}$ the same holds if $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$.

**Questions for the reader.** (a) Prove or refute each claim. (b) Can closeness to the ball in Claim 1 be omitted?
