Curated by Paata Ivanisvili

# Statements for functions and bodies with a rotational symmetry (setting and claims only)

**Setting.** Let $d\ge3$. For a convex body $K\subset\mathbb R^d$ and $u\in S^{d-1}$ let $M_K(u)=\max_{s\in\mathbb R}\operatorname{vol}_{d-1}(K\cap\{x:\langle x,u\rangle=s\})$, let $P_K(u)$ be the $(d-1)$-dimensional volume of the orthogonal projection of $K$ to $u^\perp$, and $h_K(u)=\max_{x\in K}\langle x,u\rangle$.

For $\varphi\in C^1(S^{d-1})$, $u\in S^{d-1}$ let $C_u=\{\theta\in S^{d-1}:\theta\perp u\}$ with its $(d-2)$-dimensional measure $\sigma$, $|C|=\sigma(C_u)$, $\partial_u\varphi(\theta)=\langle\nabla\varphi(\theta),u\rangle$ for $\theta\in C_u$, and
$$V_\varphi(u)=\int_{C_u}(\partial_u\varphi)^2\,d\sigma-\frac1{|C|}\Big(\int_{C_u}\partial_u\varphi\,d\sigma\Big)^2 .$$
For $\rho>0$ let $Q_\rho=\{z\in\mathbb C^d:z_1^2+\dots+z_d^2=1,\ |\operatorname{Im}z|<\sinh\rho\}$. A function on $S^{d-1}$ is *holomorphic on $Q_\rho$* if it is the restriction of a holomorphic function on $Q_\rho$, denoted by the same letter; it is *linear* if it is $\theta\mapsto\langle b,\theta\rangle$, $b\in\mathbb R^d$.

A *rotation of order $n$ in a plane $E$* ($E\subset\mathbb R^d$ a two-dimensional linear subspace) rotates $E$ by the angle $2\pi/n$ and is the identity on $E^\perp$.

You may use the following statement without proof, if you want.

(S) *Let $d\ge3$, $0<t<\rho$. There is $B=B(t,\rho,d)$ such that $\sup_{Q_t}|\varphi|\le B\sup_{S^{d-1}}|\varphi|$ for every real odd function $\varphi$ on $S^{d-1}$ that is holomorphic on $Q_\rho$ and has constant $V_\varphi$.*

**Theorem 9.** For every $d\ge3$ and $\rho>0$ there is $n_0$ such that every real odd function $\varphi$ on $S^{d-1}$ that is holomorphic on $Q_\rho$, has constant $V_\varphi$ and is invariant under a rotation of order $n\ge n_0$ in some plane, is linear.

**Theorem 10.** For every $d\ge3$ and $\rho>0$ there are $n_0$ and $\varepsilon>0$ such that the following holds. Let $K\subset\mathbb R^d$ be a convex body that is invariant under a rotation of order $n\ge n_0$ in some plane, with $h_K=1+f$, $f$ holomorphic on $Q_\rho$, $|f|\le\varepsilon$ on $Q_\rho$. If $M_K$ and $P_K$ are constant on a non-empty open subset of $S^{d-1}$, then $K$ is a ball.

**Corollary 11.** For every $\rho>0$ there are $N_0$ and $\varepsilon>0$ such that the following holds. Let $K\subset\mathbb R^3$ be a convex body with $h_K=1+f$, $f$ holomorphic on $Q_\rho$, $|f|\le\varepsilon$ on $Q_\rho$, and with constant $M_K$ and constant $P_K$. If at least $N_0$ isometries of $\mathbb R^3$ map $K$ onto itself, then $K$ is a ball.

For each statement report: proved (with your proof), false (with a counterexample), or not reconstructed; and state any extra hypothesis you needed.
