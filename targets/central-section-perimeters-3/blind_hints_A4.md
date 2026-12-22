Curated by Paata Ivanisvili

# Hints for the reconstruction of statement A4

Notation: $\rho$ the radial function of $K$ on $S^2$, $y=\log\rho$, $v=\nabla y$, $X=|v|^2$, $Q=g+v\otimes v-\nabla^2y\ge0$ (convexity), $R$ the Funk transform, $C_u=S^2\cap u^\perp$, $\mathrm{per}_K\equiv2\pi$.

1. *Two equations.* Not only $\mathrm{per}_K(u)=\int_{C_u}\rho\sqrt{1+y_\tau^2}$ is known, but also $\Delta_u\mathrm{per}_K=0$; write it as an integral over $C_u$. Second derivatives of $y$ enter only linearly and through $\det Q$.
2. *Free identities.* $\int_{C_u}\partial_\tau G(y,y_\tau)=0$ for every function $G$; divergence identities for $\Phi(y,X)v$ on $S^2$; the null-Lagrangian identity for $\int G(y,X)\det Q$; and the identity that comes from $\int_{C_u}f(y)y_\tau^2$, because $\int_{u\perp\theta}u\otimes u\,(\mathcal C^{-1}w)(u)du=\nabla^2w+wg$ ($\mathcal C$ the cosine transform).
3. *Pairing.* Integrate everything that lives on great circles against $R^{-1}w$ with $w=\rho-1$. For fixed $\theta$ only one nonlocal object appears: $A_\theta(\varphi)=\int_{-\pi/2}^{\pi/2}(\rho(r,\varphi)-\rho(\theta))\frac{dr}{|\sin r|}$ in polar coordinates $(r,\varphi)$ around $\theta$. Constants in $\varphi$ do not matter.
4. *The planar problem.* For fixed $\theta$ all sections by planes through $\theta$ are symmetric convex curves of perimeter $2\pi$ through the same point. How large and how small can $\int(\rho-\rho_0)\frac{dr}{|\sin r|}$ be for such a planar curve? Use $\sqrt{\rho^2+\rho'^2}\ge\rho\cos\zeta+\rho'\sin\zeta$ for the upper bound. For the lower bound: $\lambda\cdot$length minus the integral is convex in the distance of a vertex from $0$, so the extremal curves are polygons with a few vertices.
5. *A priori bounds* from $\mathrm{per}_K\equiv2\pi$: rhombi in sections give $\rho\le\sqrt{\pi^2/4-1}$; if $|V|$ is large for a point $V\in\partial K$, then the section $K\cap V^\perp$ is almost a disc.
6. *End.* The sum over $\theta$ is affine in $Q$ and $\det Q$ with coefficients that depend on $\rho,X$ and on $A_\theta$. Look for multipliers (linear programming) such that the constant term is $\ge t\,X$, $t>0$, and the coefficient of $Q$ (as a quadratic form) and of $\det Q$ are $\ge0$ for all admissible $\rho,X,A_\theta$. A finite verification by interval arithmetic is to be expected.
