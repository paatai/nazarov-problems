Curated by Paata Ivanisvili

# Statements (setting and claims only)

**Setting.** For a convex body $K\subset\mathbb R^d$ and $u\in S^{d-1}$ let $P_K(u)$ be the $(d-1)$-dimensional volume of the orthogonal projection of $K$ to $u^\perp$ and $M_K(u)=\max_{t\in\mathbb R}\operatorname{vol}_{d-1}(K\cap\{x:\langle x,u\rangle=t\})$. $\mathbb R^d=E\oplus F$ is an orthogonal decomposition ($F=0$ is allowed), $S(E)$ is the unit sphere of $E$. A group $G\subset O(E)$ acts on $\mathbb R^d$ by $g(x,y)=(gx,y)$, $x\in E$, $y\in F$. No smoothness of $K$ is assumed.

You may use without proof: a convex body with $M_K\equiv P_K\equiv$ const on $S^{d-1}$ is a ball; the results of the folder `targets/maximal-sections-cartan` (the case $F=0$); Theorems 19, 20, 21 and Corollary 28 of `constructor_A5.md`.

**Theorem 39.** Let $E$ be the space of traceless Hermitian $3\times3$ matrices over $\mathbb H$ with $\langle x,y\rangle=\operatorname{Re}\operatorname{tr}xy$ and $G=Sp(3)$ acting by $gxg^*$ ($\dim E=14$), or the space of the elements of trace $0$ in the Albert algebra $H_3(\mathbb O)$ with $\langle x,y\rangle=\operatorname{tr}(x\circ y)$ and $G=F_4$, its automorphism group ($\dim E=26$); $d\ge\dim E$. Let $K\subset\mathbb R^d$ be a $G$-invariant convex body.
(a) If there are constants $c_1,c_2$ with $P_K=c_2$ and $M_K=c_1$ on $S(E)$, then $K$ is invariant under $O(E)$, and $c_1=c_2$.
(b) If $P_K$ and $M_K$ are constant on $S^{d-1}$, then $K$ is a ball.

**Corollary 40.** Let $d\ge3$, let $E\subset\mathbb R^d$ be a subspace with $\dim E\ge3$, and let $\Gamma\subset O(E)$ be a closed group that has an orbit of codimension at most one in $S(E)$. If a convex body $K\subset\mathbb R^d$ is invariant under $\Gamma$ and $P_K,M_K$ are constant, then $K$ is a ball.

**Proposition 41.** Let $d\ge3$, and let $K\subset\mathbb R^d$ be a convex body with $P_K$ constant. Then for every $u\in S^{d-1}$ there is exactly one $s(u)\in\mathbb R$ with $\operatorname{vol}_{d-1}(K\cap\{\langle x,u\rangle=s(u)\})=M_K(u)$, and $s$ is a continuous odd function on $S^{d-1}$.

For each statement report: proved (with your proof), false (with a counterexample), or not reconstructed; and state any extra hypothesis you needed.
