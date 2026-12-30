Curated by Paata Ivanisvili

# Statements (setting and claims only)

**Setting.** $d\ge3$. For a real $C^1$ function $\varphi$ on $S^{d-1}$, $u\in S^{d-1}$, $C_u=S^{d-1}\cap u^\perp$, $|C|$ the $(d-2)$-dimensional measure of $C_u$, $\partial_u\varphi(\theta)=\langle\nabla\varphi(\theta),u\rangle$ for $\theta\in C_u$, let
$$V_\varphi(u)=\int_{C_u}(\partial_u\varphi)^2-\frac1{|C|}\Big(\int_{C_u}\partial_u\varphi\Big)^2 .$$
$Q=\{z\in\mathbb C^d:\sum z_i^2=1\}$, $Q_\rho=\{z\in Q:|\operatorname{Im}z|<\sinh\rho\}$, $t(z)$ is defined by $|\operatorname{Im}z|=\sinh t(z)$, $M_\varphi(t)=\max\{|\varphi(z)|:t(z)\le t\}$ for a function $\varphi$ that extends holomorphically to $Q_\rho$, $t<\rho$. $H_k$ is the space of spherical harmonics of degree $k$, $\mathcal O_L=\bigoplus_{3\le k\le L,\,k\text{ odd}}H_k$, $\operatorname{osc}F=\max F-\min F$, $\|\varphi\|_{C^1}=\sup|\varphi|+\sup|\nabla\varphi|$.
A *solution on $Q_\rho$* is a real odd function $\varphi\ne0$ on $S^{d-1}$ that is orthogonal to the linear functions, extends holomorphically to $Q_\rho$, and has constant $V_\varphi$. Let
$$\kappa_L=\min\{\operatorname{osc}V_p:\ p\in\mathcal O_L\text{ real},\ \sup|p|=1\},\qquad\rho_*=\sup\{\rho>0:\text{ there is a solution on }Q_\rho\}\quad(\rho_*=0\text{ if there is none}).$$

You may use without proof the results of `constructor_A2.md` (Sections 1 to 3; in particular $\kappa_L>0$ and $\rho_*<\infty$).

**Theorem 43.** For every $d\ge3$, $\ \rho_*\le\liminf_{L\to\infty}(-\frac1L\log\kappa_L)\le\limsup_{L\to\infty}(-\frac1L\log\kappa_L)\le2\rho_*$. In particular, every real-analytic odd function with constant $V_\varphi$ is linear if and only if $\kappa_L=e^{-o(L)}$ for $L\to\infty$.

**Theorem 44.** For $0<t<\rho$ there is $C=C(t,\rho,d)$ such that every solution $\varphi$ on $Q_\rho$ satisfies $M_\varphi(t)\le C\sup_{S^{d-1}}|\varphi|$. The solutions on $Q_\rho$ with $\sup|\varphi|=1$ form a normal family on $Q_\rho$, and every limit is again a solution on $Q_\rho$; if $\rho_*>0$, there is a solution on $Q_{\rho_*}$.

**Corollary 45.** Let $\rho>\rho_*$. There is $c=c(\rho,d)>0$ such that every real odd $C^1$ function $\varphi\ne0$ that is orthogonal to the linear functions, with $V_\varphi$ constant, satisfies $\inf_{p\in\mathcal O_L}\|\varphi-p\|_{C^1}\ge c\,e^{-2\rho L}(\sup|\varphi|)^2/\|\varphi\|_{C^1}$ for all $L\ge3$.

For each statement report: proved (with your proof), false (with a counterexample), or not reconstructed; and state any extra hypothesis you needed.
