Curated by Paata Ivanisvili

# Statements in dimension $d\ge3$ (setting and claims only)

**Setting.** Let $d\ge3$. For a convex body $K\subset\mathbb R^d$ and $u\in S^{d-1}$ let $M_K(u)=\max_{s\in\mathbb R}\operatorname{vol}_{d-1}(K\cap\{x:\langle x,u\rangle=s\})$, let $P_K(u)$ be the $(d-1)$-dimensional volume of the orthogonal projection of $K$ to $u^\perp$, and $h_K(u)=\max_{x\in K}\langle x,u\rangle$.

For $\varphi\in C^1(S^{d-1})$, $u\in S^{d-1}$ let $C_u=\{\theta\in S^{d-1}:\theta\perp u\}$ with its $(d-2)$-dimensional measure $\sigma$ (for $d=3$ the arc length), $|C|=\sigma(C_u)$, let $\partial_u\varphi(\theta)=\langle\nabla\varphi(\theta),u\rangle$ for $\theta\in C_u$ (the derivative of $\varphi$ at $\theta$ in the direction $u$, which is tangent to $S^{d-1}$ at $\theta$), and
$$V_\varphi(u)=\int_{C_u}(\partial_u\varphi)^2\,d\sigma-\frac1{|C|}\Big(\int_{C_u}\partial_u\varphi\,d\sigma\Big)^2 .$$

For $\rho>0$ let
$$Q_\rho=\{z\in\mathbb C^d:\ z_1^2+\dots+z_d^2=1,\ |\operatorname{Im}z|<\sinh\rho\}.$$
A function on $S^{d-1}$ is called *holomorphic on $Q_\rho$* if it is the restriction of a holomorphic function on the complex manifold $Q_\rho$, which is then denoted by the same letter. A function on $S^{d-1}$ is called *linear* if it is $\theta\mapsto\langle b,\theta\rangle$ for some $b\in\mathbb R^d$.

**Theorem 1.** For every $d\ge3$ there is $\rho_d<\infty$ such that every real-valued odd function $\varphi$ on $S^{d-1}$ that is holomorphic on $Q_{\rho_d}$ and for which $V_\varphi$ is constant on $S^{d-1}$ is linear.

**Theorem 2.** For every $d\ge3$ there are $\rho_d<\infty$ and $\varepsilon_d>0$ such that the following holds. Let $K\subset\mathbb R^d$ be a convex body with $h_K=1+f$ on $S^{d-1}$, where $f$ is holomorphic on $Q_{\rho_d}$ and $|f|\le\varepsilon_d$ on $Q_{\rho_d}$. If $M_K$ and $P_K$ are constant (with possibly different constants) on some non-empty open subset of $S^{d-1}$, then $K$ is a Euclidean ball.

**Theorem 3.** Let $d\ge3$, $\rho>0$, and suppose that every real-valued odd function on $S^{d-1}$ that is holomorphic on $Q_\rho$ and has constant $V_\varphi$ is linear. Then there is $\varepsilon>0$ such that every convex body $K\subset\mathbb R^d$ for which $M_K$ and $P_K$ are constant on some non-empty open subset of $S^{d-1}$, and for which $h_K=1+f$ on $S^{d-1}$, $f$ holomorphic on $Q_\rho$, $|f|\le\varepsilon$ on $Q_\rho$, is a Euclidean ball.

**Corollary 4.** Let $d\ge3$. There is $\rho_d<\infty$ such that for all $\rho>\rho_d$ and $A<\infty$ there is $\eta>0$ with the following property: a convex body $K\subset\mathbb R^d$ with constant $M_K$ and constant $P_K$, for which $h_K$ is holomorphic on $Q_\rho$ with $|h_K|\le A$ there, and whose Hausdorff distance to the unit ball is at most $\eta$, is a Euclidean ball.

For each statement report: proved (with your proof), false (with a counterexample), or not reconstructed; and state any extra hypothesis you needed.
