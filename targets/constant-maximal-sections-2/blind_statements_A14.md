Curated by Paata Ivanisvili

# Statements (setting and claims only)

**Setting.** For a convex body $K\subset\mathbb R^d$ and $u\in S^{d-1}$: $P_K(u)$ is the $(d-1)$-dimensional volume of the projection of $K$ to $u^\perp$, $M_K(u)=\max_{t}\operatorname{vol}_{d-1}(K\cap\{\langle x,u\rangle=t\})$, $C_u=S^{d-1}\cap u^\perp$. For a Lipschitz function $\varphi$ on $S^{d-1}$, $\partial_u\varphi=\langle\nabla\varphi,u\rangle$ on $C_u$,
$$V_\varphi(u)=\int_{C_u}(\partial_u\varphi)^2-\frac1{|C_u|}\Big(\int_{C_u}\partial_u\varphi\Big)^2\quad\text{(for almost every }u).$$

You may use without proof: a convex body with $M_K\equiv P_K\equiv$ const is a ball; Harish-Chandra's formula for $\int_Ge^{\langle x,\operatorname{Ad}(g)u\rangle}dg$. The proof under review uses exact computer algebra and interval arithmetic for finitely many explicit functions of two variables; a reconstruction may use computations of the same kind (please say what is rigorous).

**Proposition 51.** Let $G$ be a compact connected simple Lie group with Lie algebra $\mathfrak g$ and an $\operatorname{Ad}$-invariant scalar product, $\mathfrak t$ a maximal abelian subalgebra, $W$ the Weyl group, $\pi(u)=\prod_{\alpha>0}\alpha(u)$, and $f^{(u)}(x)=\int_G|\langle x,\operatorname{Ad}(g)u\rangle|\,dg$. There is $c>0$ with
$$\pi(\partial_u)\big[\pi(u)f^{(u)}(x)\big]=c\sum_{w\in W}|\langle x,wu\rangle|\qquad(x,u\in\mathfrak t).$$
If $q\in\mathfrak t$ is proportional to a root, then the right side is, at $u=q$, a function of $x$ that is linear on every closed Weyl chamber.

**Theorem 52.** Let $G=SU(4)$ act by conjugation on the space $E\cong\mathbb R^{15}$ of traceless Hermitian $4\times4$ matrices, $\langle x,y\rangle=\operatorname{tr}xy$.
(a) An odd $G$-invariant Lipschitz function $\varphi$ on $S^{14}$ for which $V_\varphi$ is constant almost everywhere is $0$.
(b) There is $\varepsilon>0$ such that every $G$-invariant convex body $K\subset E$ with $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$, $B$ the unit ball, and with $P_K$ and $M_K$ constant, is a ball.

For each statement report: proved (with your proof), false (with a counterexample), or not reconstructed; and state any extra hypothesis you needed.
