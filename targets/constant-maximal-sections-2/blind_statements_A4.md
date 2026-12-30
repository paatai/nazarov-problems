Curated by Paata Ivanisvili

# Statements (setting and claims only)

**Setting.** Let $d\ge3$. For a convex body $K\subset\mathbb R^d$ and $u\in S^{d-1}$ let $M_K(u)=\max_{s\in\mathbb R}\operatorname{vol}_{d-1}(K\cap\{x:\langle x,u\rangle=s\})$, let $P_K(u)$ be the $(d-1)$-dimensional volume of the orthogonal projection of $K$ to $u^\perp$, and $h_K(u)=\max_{x\in K}\langle x,u\rangle$. $\kappa_m$ is the volume of the unit ball of $\mathbb R^m$, $|S^{d-1}|$ the surface area of the unit sphere. $\|\cdot\|_{C^\alpha}$ is the usual Hölder norm (for $\alpha=0$ the maximum norm).

A *rotation of order $N$ in a plane $E$* ($E\subset\mathbb R^d$ a two-dimensional linear subspace) rotates $E$ by the angle $2\pi/N$ and is the identity on $E^\perp$.

For $\rho>0$ let $Q_\rho=\{z\in\mathbb C^d:z_1^2+\dots+z_d^2=1,\ |\operatorname{Im}z|<\sinh\rho\}$. A function on $S^{d-1}$ is *holomorphic on $Q_\rho$* if it is the restriction of a holomorphic function on $Q_\rho$, denoted by the same letter.

You may use without proof: a convex body with $M_K\equiv P_K\equiv$ const is a ball; and the following statement.

(S) *For every $d\ge3$ and $\rho>0$ there are $n_0$ and $\varepsilon>0$ such that a convex body $K\subset\mathbb R^d$ is a ball if it is invariant under a rotation of order $n\ge n_0$ in some plane, $M_K$ and $P_K$ are constant, and $h_K=1+f$ with $f$ holomorphic on $Q_\rho$, $|f|\le\varepsilon$ on $Q_\rho$.*

**Theorem 14.** Let $d\ge3$, $0\le\alpha<\frac{d-2}2$, $\eta>0$, and let $\mathcal W$ be a neighbourhood of the constant function $1$ in $C^\infty(S^{d-1})$. There are a convex body $K\subset\mathbb R^d$ with $C^\infty$ boundary of positive curvature, not a ball, with $h_K\in\mathcal W$, and constants $c_1<c_2$ such that $P_K(u)=c_2$ for all $u\in S^{d-1}$ and $\|M_K-c_1\|_{C^\alpha(S^{d-1})}\le\eta(c_2-c_1)$.

**Theorem 15.** Let $d\ge3$, and let $K\subset\mathbb R^d$ be a convex body that is invariant under a rotation of order $N\ge2$ in some plane, with $M_K\equiv c_1$ and $P_K\equiv c_2$. Then
$$c_2-c_1\le\frac{|S^{d-1}|}{\pi\kappa_{d-1}}\Big(1-\cos\frac\pi N\Big)c_2 .$$

**Theorem 16.** For every $d\ge3$, $\rho>0$, $A<\infty$ there is $N_1$ such that the following holds. Let $K\subset\mathbb R^d$ be a convex body that is invariant under a rotation of order $N\ge N_1$ in some plane, with $P_K\equiv\kappa_{d-1}$ and $M_K$ constant, such that $h_K$ is holomorphic on $Q_\rho$ and $|h_K|\le A$ on $Q_\rho$. Then $K$ is a ball.

For each statement report: proved (with your proof), false (with a counterexample), or not reconstructed; and state any extra hypothesis you needed.
