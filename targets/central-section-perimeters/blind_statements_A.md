# Blind statements A — central-section-perimeters (N114; also relevant to N115)

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_A.md` or any audit.

**Setting.** $S^2$ with normalized measure $\bar\sigma$; $SS^2=\{(\theta,\tau):\theta\in S^2,\ \tau\perp\theta,\ |\tau|=1\}\cong SO(3)$ with normalized
Haar (Liouville) measure $\bar\mu$. For $u\in S^2$, $\gamma_u(t)$ parametrizes the great circle $C_u=S^2\cap u^\perp$ by arc length. X-ray transform on
$SS^2$: $IF(u)=\int_0^{2\pi}F(\gamma_u(t),\dot\gamma_u(t))\,dt$; $\partial_\psi$ = derivative along the fibre rotation of $SS^2$ (rotation of $\tau$ in
$T_\theta S^2$). $\|h\|^2_{H^s}=\sum_l(1+l(l+1))^s\|h_l\|^2_{L^2(\bar\sigma)}$. For an origin-symmetric star body with even radial function $\rho>0$, $C^1$
along great circles: $\mathrm{per}_\rho(u)=\int_0^{2\pi}\sqrt{\rho^2+\rho_t^2}\,dt$ ($\rho_t$ = derivative along $\gamma_u$), the perimeter of $K\cap u^\perp$.

**R1 (smoothing of the X-ray transform on $SS^2$).** There is an absolute constant $C_X$ (the claim: $C_X=4\sqrt{\pi(2\zeta(3/2)-1)}\approx14.57$
works) such that $\|IF\|_{H^{1/2}(S^2)}\le C_X(\|F\|_{L^2(\bar\mu)}+\|\partial_\psi F\|_{L^2(\bar\mu)})$ for $F$ with $F,\partial_\psi F\in L^2(SS^2)$.

**R2 ($C^2$-local uniqueness).** Let $\rho_1,\rho_2\in C^2(S^2)$ be even and positive, $m=\min(\min\rho_1,\min\rho_2)$, and suppose
$\|\nabla\rho_i\|_\infty\le0.1\,m$ and $\|\nabla^2\rho_i\|_\infty\le0.1\,m$ for $i=1,2$ (operator norm of the Hessian). If
$\mathrm{per}_{\rho_1}\equiv\mathrm{per}_{\rho_2}$ on $S^2$, then $\rho_1=\rho_2$. (A stability estimate $\|\rho_1-\rho_2\|_{L^2}\le C\|\mathrm{per}_{\rho_1}-
\mathrm{per}_{\rho_2}\|_{H^{1/2}}$ with an explicit $C$ is also claimed; prove it if you can.) In particular, an origin-symmetric star body with
$\|\rho/r-1\|_{C^2}\le0.09$ for some $r>0$ and constant section perimeters is $rB$.

**R3 (families).** Every one-parameter family of origin-symmetric star bodies through the unit ball, continuous in $C^2$ and with constant section
perimeters for every parameter value, consists of balls.

**R4 (bodies of revolution).** An origin-symmetric star body of revolution whose radial function is $C^1$, and every origin-symmetric convex body of
revolution (no smoothness assumed), with all central sections of equal perimeter, is a ball.

**R5 (convexity is needed).** For every $\varepsilon>0$ there is a non-convex, origin-symmetric Lipschitz star body of revolution $K_\varepsilon$, not a
ball, with $(1-\varepsilon)B\subset K_\varepsilon\subset(1+\varepsilon)B$ and all central sections of perimeter $2\pi$.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis.
