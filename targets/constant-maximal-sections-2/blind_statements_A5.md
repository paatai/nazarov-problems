Curated by Paata Ivanisvili

# Statements (setting and claims only)

**Setting.** For a convex body $K\subset\mathbb R^d$ and $u\in S^{d-1}$ let $P_K(u)$ be the $(d-1)$-dimensional volume of the orthogonal projection of $K$ to $u^\perp$ and $M_K(u)=\max_{t\in\mathbb R}\operatorname{vol}_{d-1}(K\cap\{x:\langle x,u\rangle=t\})$. $\mathbb R^d=E\oplus F$ is an orthogonal decomposition ($F=0$ is allowed), $S(E)$ is the unit sphere of $E$. A group $G\subset O(E)$ acts on $\mathbb R^d$ by $g(x,y)=(gx,y)$, $x\in E$, $y\in F$.
No smoothness of $K$ is assumed.

You may use without proof: a convex body with $M_K\equiv P_K\equiv$ const on $S^{d-1}$ is a ball.

**Theorem 19.** Let $d\ge5$, $\dim E=5$; identify $E$ with the space of real symmetric $3\times3$ matrices with trace $0$, with $|x|^2=\operatorname{tr}x^2$. Let $K\subset\mathbb R^d$ be a convex body with $(gxg^T,y)\in K$ for all $(x,y)\in K$ and all $g\in SO(3)$.
(a) If there are constants $c_1,c_2$ with $P_K=c_2$ and $M_K=c_1$ on $S(E)$, then $K$ is invariant under $O(E)$, and $c_1=c_2$.
(b) If $P_K$ and $M_K$ are constant on $S^{d-1}$, then $K$ is a ball.
(The proof under review is computer-assisted: a two-parameter family of one-dimensional integral inequalities is checked with interval arithmetic. A reconstruction may use computations of the same kind; please state clearly what is rigorous.)

**Theorem 20.** Let $\dim E\ge2$, $d\ge3$, and let $G\subset O(E)$ be a compact connected group that acts on $E$ polarly (some linear subspace of $E$ meets every orbit, and meets it orthogonally at each common point), with $-x\in Gx$ for all $x\in E$. Let $K\subset\mathbb R^d$ be a $G$-invariant convex body with $P_K$ and $M_K$ constant on $S^{d-1}$. Then $K$ is a ball.

**Theorem 21.** Theorem 19 holds also with $\dim E=8$, $d\ge8$, $E$ the space of Hermitian $3\times3$ matrices with trace $0$, $|x|^2=\operatorname{tr}x^2$, and $SU(3)$ instead of $SO(3)$, $gxg^*$ instead of $gxg^T$. (For $F=0$ this is known from the folder `targets/maximal-sections-cartan`, constructor_A3.md, whose results you may use.)

**Corollary 28.** Let $d\ge3$, and let $K\subset\mathbb R^d$ be a convex body with $P_K$ and $M_K$ constant. Let $\dim E\ge3$, and let $K$ be invariant under a closed group $\Gamma\subset O(E)$ that has an orbit of codimension at most one in $S(E)$. Then $K$ is a ball, except possibly if $\dim E\in\{14,26\}$, $E\ne\mathbb R^d$, and the identity component of $\Gamma$ is, up to an isometry, $Sp(3)$ or $F_4$ on the traceless Hermitian $3\times3$ matrices over the quaternions or the octonions. (For $E=\mathbb R^d$, $d\ne5$, this is known from the same folder.)

For each statement report: proved (with your proof), false (with a counterexample), or not reconstructed; and state any extra hypothesis you needed.
