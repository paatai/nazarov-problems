Curated by Paata Ivanisvili

# Statements (setting and claims only)

**Setting.** $d\ge3$. For a real $C^1$ function $\varphi$ on $S^{d-1}$, $u\in S^{d-1}$, $C_u=S^{d-1}\cap u^\perp$, $|C|$ the $(d-2)$-dimensional measure of $C_u$, $\partial_u\varphi(\theta)=\langle\nabla\varphi(\theta),u\rangle$ for $\theta\in C_u$, let
$$V_\varphi(u)=\int_{C_u}(\partial_u\varphi)^2-\frac1{|C|}\Big(\int_{C_u}\partial_u\varphi\Big)^2 .$$
$H_k$ is the space of spherical harmonics of degree $k$, $\mathcal O_L=\bigoplus_{3\le k\le L,\,k\text{ odd}}H_k$, $\operatorname{osc}F=\max F-\min F$, $\|\varphi\|_{C^1}=\sup|\varphi|+\sup|\nabla\varphi|$. For a convex body $K\subset\mathbb R^d$: $h_K$ is the support function on $S^{d-1}$, $P_K(u)$ the volume of the projection to $u^\perp$, $M_K(u)=\max_t\operatorname{vol}_{d-1}(K\cap\{\langle x,u\rangle=t\})$, $\kappa_{d-1}$ the volume of the unit ball of $\mathbb R^{d-1}$. *Linear functions* on the sphere are $\theta\mapsto\langle b,\theta\rangle$.

You may use without proof the results of `constructor_A2.md`, and the following: for a convex body with $h_K=1+f$ and $\|f\|_{C^{12}}$ small, $\sup|P_K-M_K-\frac12V_f|\le C\|f\|_{C^{12}}^3$.

**Theorem 29.** For every $d\ge3$ there is $C_d<\infty$ such that $\operatorname{osc}V_p\ge e^{-C_dL}(\sup|p|)^2$ for all $L\ge3$ and all real $p\in\mathcal O_L$.

**Theorem 30.** There is $c_d>0$ such that for every real odd $C^1$ function $\varphi\ne0$ on $S^{d-1}$ that is orthogonal to the linear functions and has constant $V_\varphi$, and for every $L\ge3$: $\inf_{p\in\mathcal O_L}\|\varphi-p\|_{C^1}\ge c_de^{-C_dL}(\sup|\varphi|)^2/\|\varphi\|_{C^1}$.

**Theorem 31.** For every $d\ge3$ and $A<\infty$ there is $c=c(A,d)>0$ such that the following holds. Let $K\subset\mathbb R^d$ be a convex body, not a ball, with $M_K$ constant and $P_K\equiv\kappa_{d-1}$, and $h_K=1+f$, $f$ orthogonal to the linear functions, $\|f\|_{C^{12}}\le A\sup|f|$, $f_o$ the odd part of $f$. If $L\ge3$ and $\sup|f|\le ce^{-C_dL}$, then $\inf_{p\in\mathcal O_L}\|f_o-p\|_{C^1}\ge ce^{-C_dL}\sup|f|$.

For each statement report: proved (with your proof), false (with a counterexample), or not reconstructed; and state any extra hypothesis you needed.
