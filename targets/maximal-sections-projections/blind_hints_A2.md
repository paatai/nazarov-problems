Curated by Paata Ivanisvili

# Hints A2 (level 2) for `blind_statements_A2.md`

Read them one after the other, and only if you are stuck.

1. *Coordinates.* Use the latitude $y=\langle v,e\rangle$ of the outer normal $v$, and the principal radius of curvature $p(y)$ along the parallels. $P_K$ is constant if $p(y)^{d-1}+p(-y)^{d-1}$ is constant. So there is one free function $w$ on $[0,1]$: $p(\pm y)^{d-1}=1\pm\varepsilon w(y)$.
2. *Second order.* For bodies with $P_K\equiv\kappa_{d-1}$ at the distance $\varepsilon$ from the ball, $h=1+\varepsilon\varphi+\dots$ with $\varphi$ odd, $M_K(u)=\kappa_{d-1}-\frac{\varepsilon^2}2\int(\partial_u\varphi-m_u)^2+\dots$, the integral over $S^{d-1}\cap u^\perp$, $m_u$ the mean value. For $\varphi=F(\langle\cdot,e\rangle)$ this is the variance in Claim 3 with $g_0=F'$.
3. *The lag.* Compute to first order the difference of the latitudes of the normals at the two ends of the meridian chord of the maximal section. It is proportional to $\varepsilon\,(g_0(S)-\mathbb E\,g_0(St))$.
4. *Linearization.* The equation $M_K=$ const, linearized at a body near the ball, relates a fractional integral $E$ of the unknown function at the two end latitudes: $E(z)=E(z-\varepsilon\lambda(z))+\varepsilon(\text{Volterra terms}+f)$. If $\lambda>0$, solve it from the left to the right. Look for estimates that are uniform as $\varepsilon\to0$ (an exponential weight is enough).
5. *Exact solutions.* Apply a Nash–Moser theorem in which the smallness of the initial error depends only on the constants in the tame estimates.
6. *Claim 4.* Start with $g=A\log z+\sum a_kz^{2k}$ near $z=0$. For $d=3$ invert the Abel transform $g\mapsto\mathbb E\,g(St)$ and differentiate the equation: with $G=zg'$, $v=\mathbb E\,G(St)$, $W=g(S)-\mathbb E\,g(St)$ it becomes $W\,G=\frac12S\frac{d}{dS}(\dots)+\iint v(S\alpha)v(S\beta)d\mu$ with a positive measure $\mu$. For $d=4,5,6$ write $W^2$ as a positive function plus a square or an integral of squares. At the end remove the logarithm at $0$ by a small change of $g$ near $0$.
7. *Claim 5.* Intersect with $(k+1)$-dimensional subspaces that contain the axis.
