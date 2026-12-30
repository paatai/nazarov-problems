Curated by Paata Ivanisvili

# Statements (setting and claims only)

**Setting.** For a convex body $K\subset\mathbb R^3$ and $u\in S^2$ let $M_K(u)=\max_{s\in\mathbb R}\operatorname{area}(K\cap\{x:\langle x,u\rangle=s\})$ (largest section orthogonal to $u$), $P_K(u)$ the area of the orthogonal projection of $K$ to the plane $u^\perp$, and $h_K(u)=\max_{x\in K}\langle x,u\rangle$.

For $\varphi\in C^1(S^2)$, $u\in S^2$ let $C_u=\{\theta\in S^2:\theta\perp u\}$, let $\partial_u\varphi(\theta)=\langle\nabla\varphi(\theta),u\rangle$ for $\theta\in C_u$ (the derivative of $\varphi$ at $\theta$ in the direction $u$, which is tangent to $S^2$ at $\theta$), and
$$V_\varphi(u)=\int_{C_u}(\partial_u\varphi)^2\,ds-\frac1{2\pi}\Big(\int_{C_u}\partial_u\varphi\,ds\Big)^2 .$$

For $\rho>0$ let
$$Q_\rho=\{z\in\mathbb C^3:\ z_1^2+z_2^2+z_3^2=1,\ |\operatorname{Im}z|<\sinh\rho\}.$$
This is a complex surface that contains $S^2$. A function on $S^2$ is called *holomorphic on $Q_\rho$* if it is the restriction of a holomorphic function on $Q_\rho$, which is then denoted by the same letter.

A function on $S^2$ is called *linear* if it is $\theta\mapsto\langle b,\theta\rangle$ for some $b\in\mathbb R^3$.

**Theorem A.** There is an absolute constant $\rho_0$ such that every real-valued odd function $\varphi$ on $S^2$ that is holomorphic on $Q_{\rho_0}$ and for which $V_\varphi$ is constant on $S^2$ is linear.

**Theorem B.** There are absolute constants $\rho_0<\infty$ and $\varepsilon_0>0$ such that the following holds. Let $K\subset\mathbb R^3$ be a convex body for which $M_K$ and $P_K$ are constant on $S^2$ (with possibly different constants), and suppose that $h_K=1+f$ on $S^2$, where $f$ is holomorphic on $Q_{\rho_0}$ and $|f|\le\varepsilon_0$ on $Q_{\rho_0}$. Then $K$ is a Euclidean ball.

**Theorem C.** Let $\rho>0$, and suppose that every real-valued odd function on $S^2$ that is holomorphic on $Q_\rho$ and has constant $V_\varphi$ is linear. Then there is $\varepsilon>0$ such that every convex body $K\subset\mathbb R^3$ with constant $M_K$ and constant $P_K$, and with $h_K=1+f$ on $S^2$, $f$ holomorphic on $Q_\rho$, $|f|\le\varepsilon$ on $Q_\rho$, is a Euclidean ball.

**Proposition D.** For $0<t<\rho$ there is a constant $B=B(t,\rho)$ such that every real-valued odd function $\varphi$ on $S^2$ that is holomorphic on $Q_\rho$ and has constant $V_\varphi$ satisfies $\sup_{Q_t}|\varphi|\le B\sup_{S^2}|\varphi|$.

**Proposition E.** There are a bounded odd function $m$ on the unit circle of $\mathbb R^2$ and a real-analytic function $g:\mathbb R^2\to\mathbb R$, not affine, such that $\nabla g$ is (Bohr) almost periodic with mean value $0$, all partial derivatives of $g$ of order at least one are bounded, and for every unit vector $u$ the mean value of $(\partial_ug-m(u))^2$ over the line $\{y:\langle y,u\rangle=z\}$ exists for every $z\in\mathbb R$ and does not depend on $z$. If $m(u)=\langle p,u\rangle$ for a fixed vector $p$, then there is no such $g$.

For each statement report: proved (with your proof), false (with a counterexample), or not reconstructed; and state any extra hypothesis you needed.
