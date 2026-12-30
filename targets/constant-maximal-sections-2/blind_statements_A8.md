Curated by Paata Ivanisvili

# Statements (setting and claims only)

**Setting.** $d\ge3$. For a real $C^1$ function $\varphi$ on $S^{d-1}$, $u\in S^{d-1}$, $C_u=S^{d-1}\cap u^\perp$, $|C|$ the $(d-2)$-dimensional measure of $C_u$, $\partial_u\varphi(\theta)=\langle\nabla\varphi(\theta),u\rangle$ for $\theta\in C_u$, let
$$V_\varphi(u)=\int_{C_u}(\partial_u\varphi)^2-\frac1{|C|}\Big(\int_{C_u}\partial_u\varphi\Big)^2 .$$
$H_k$ is the space of spherical harmonics of degree $k$, $\mathcal O_L=\bigoplus_{3\le k\le L,\,k\text{ odd}}H_k$, $\operatorname{osc}F=\max F-\min F$, $\|\varphi\|_{C^1}=\sup|\varphi|+\sup|\nabla\varphi|$. For a convex body $K\subset\mathbb R^d$: $h_K$ is the support function on $S^{d-1}$, $P_K(u)$ the volume of the projection to $u^\perp$, $M_K(u)=\max_t\operatorname{vol}_{d-1}(K\cap\{\langle x,u\rangle=t\})$, $\kappa_{d-1}$ the volume of the unit ball of $\mathbb R^{d-1}$. *Linear functions* on the sphere are $\theta\mapsto\langle b,\theta\rangle$.

You may use without proof the results of `constructor_A2.md`, and the following: for a convex body with $h_K=1+f$ and $\|f\|_{C^{12}}$ small, $\sup|P_K-M_K-\frac12V_f|\le C\|f\|_{C^{12}}^3$.

**Theorem 32.** For every $d\ge3$ there is $C_d<\infty$ such that the following holds for all odd $L\ge3$.
(a) If $p\in\mathcal O_L$ is real and $p_L$ is its component in $H_L$, then $\operatorname{osc}V_p\ge C_d^{-1}L^{-C_d}(\sup|p_L|)^2$.
(b) If $\varphi$ is a real odd $C^1$ function that is orthogonal to the linear functions, with $V_\varphi$ constant, and $\varphi_L$ is its component in $H_L$, then $(\sup|\varphi_L|)^2\le C_dL^{C_d}\|\varphi\|_{C^1}\inf_{p\in\mathcal O_L}\|\varphi-p\|_{C^1}$.
(c) For every $A<\infty$ there are $s_0>0$ and $C<\infty$, depending on $A,d$, such that the following holds. Let $K\subset\mathbb R^d$ be a convex body with $M_K$ constant and $P_K\equiv\kappa_{d-1}$, $h_K=1+f$, $f$ orthogonal to the linear functions, $s=\sup|f|\le s_0$, $\|f\|_{C^{12}}\le As$, let $f_o$ be the odd part of $f$ and $f_{o,L}$ its component in $H_L$. Then $(\sup|f_{o,L}|)^2\le C\,L^{C_d}\big(s\inf_{p\in\mathcal O_L}\|f_o-p\|_{C^1}+s^3\big)$.

For each statement report: proved (with your proof), false (with a counterexample), or not reconstructed; and state any extra hypothesis you needed.
