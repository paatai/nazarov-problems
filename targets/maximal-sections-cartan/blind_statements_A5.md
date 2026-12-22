Curated by Paata Ivanisvili

# Statements for the blind reader: maximal-sections-cartan, part A5 ($\mathbb R^{26}$)

(From `constructor_A5.md`, 22 December 2026, 13:13 PT. No proofs, no hints.)

**Setting.** $\mathbb R^{26}$ is the space of elements of trace $0$ in the Albert algebra of Hermitian $3\times3$ matrices over the octonions, $\langle x,y\rangle=\operatorname{tr}(x\circ y)$; $G=F_4$ is its automorphism group. For a convex body $K\subset\mathbb R^d$ and $u\in S^{d-1}$:
$P_K(u)=\mathrm{vol}_{d-1}(K|u^\perp)$, $A_K(u)=\mathrm{vol}_{d-1}(K\cap u^\perp)$, $M_K(u)=\max_t\mathrm{vol}_{d-1}(K\cap(u^\perp+tu))$.
$q=\frac1{\sqrt2}\operatorname{diag}(1,0,-1)$, $q'=\frac1{\sqrt6}\operatorname{diag}(-1,2,-1)$. For an invariant $K$ the boundary points $\xi q+\eta q'$ with $\xi>\sqrt3|\eta|$ form a graph $\xi=\xi(\eta)$, $\eta_-<\eta<\eta_+$; $z(\eta)=\xi(\eta)^2-3\eta^2$.

**Statement 1.** Let $K\subset\mathbb R^{26}$ be a $G$-invariant convex body for which $P_K$ and $M_K$ are constant. Then $K$ is a ball. (No smoothness, no closeness to a ball is assumed.)

**Statement 2.** The section formula of `blind_statements_A4.md` (Statement 2) is true for $m=8$ and $\mathbb F=\mathbb O$, $G=F_4$.

**Statement 3.** With a constant $U>0$ that does not depend on the invariant convex body $K\subset\mathbb R^{26}$,
$$A_K(q)=\frac U{16}\int z^9\big(539z^3+5024z^2\eta^2+15840z\eta^4+16896\eta^6\big)d\eta,\qquad(P_K-A_K)(q)\ge14\,U\int\frac{\xi^6z^9}{z+\eta^2}\Big(\frac{z'}2+4\eta\Big)^2d\eta .$$

**Statement 4.** Let $d\ge3$, and let $K\subset\mathbb R^d$ be a convex body with $P_K$ and $M_K$ constant whose symmetry group has an orbit of codimension at most one in $S^{d-1}$. Then $K$ is a ball, except possibly if $d=5$ and $K$ is not close to a ball.

Known results that may be used: parts A, A2, A3, A4 of this folder. In particular: for an invariant convex body with $P_K$ and $M_K$ constant, $N=M_K-A_K$ is an even function of $F(u)=\sqrt6\operatorname{tr}u^3$, of class $C^8$ near $F=0$, and $P_K-M_K=8[N]_2-16[N]_4+\frac{64}5[N]_6-\frac{128}{35}[N]_8$, where $[N]_k$ is the Taylor coefficient of $F^k$ at $F=0$.
