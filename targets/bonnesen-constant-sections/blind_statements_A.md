# Blind statements A — bonnesen-constant-sections (N110)

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_A.md` or any audit.

**Setting.** For a convex body $K\subset\mathbb R^d$ and $u\in S^{d-1}$: $A_K(u,t)=\mathrm{vol}_{d-1}(K\cap(u^\perp+tu))$,
$M_K(u)=\max_tA_K(u,t)$ (maximal section function), $P_K(u)=\mathrm{vol}_{d-1}(K|u^\perp)$ (brightness / projection function). Always
$M_K\le P_K$. On $S^2$: $C_u=S^2\cap u^\perp$, $H_k$ = spherical harmonics of degree $k$, $R$ = spherical Radon (Funk) transform
$Rf(u)=\int_{C_u}f\,ds$.

**R1.** Let $d\ge3$ and let $K$ be a convex body (no regularity assumed) with $M_K(u)=P_K(u)$ for every $u\in S^{d-1}$. Then $K$ is a
Euclidean ball.

**R2.** Let $d\ge3$ and let $K$ be a convex body that is symmetric with respect to some hyperplane. If $M_K\equiv c_1$ and $P_K\equiv c_2$
are constant, then $K$ is a ball. In particular, a convex body of revolution in $\mathbb R^d$ ($d\ge3$) with $M_K$ and $P_K$ both constant is a
ball. Moreover, a non-ball body in $\mathbb R^3$ with $M_K$, $P_K$ constant has a finite symmetry group that contains no reflection in a
plane and no point reflection (so it is a chiral group or a rotoreflection group $S_{4m}$).

**R3 (second-order defect, $d=3$).** Let $h_K=1+f$ with $f\in C^3(S^2)$ and $\varepsilon=\|f\|_{C^3}$ small. Then, uniformly in $u$,
$$P_K(u)-M_K(u)=\tfrac12V_f(u)+O(\varepsilon^3),\qquad V_f(u)=\int_{C_u}(\partial_uf-m_u)^2\,ds,\quad m_u=\frac1{2\pi}\int_{C_u}\partial_uf\,ds,$$
where $\partial_u$ is the derivative in the direction $u$ (normal to $C_u$ in $S^2$). Consequently, if $f=\varepsilon\varphi+\varepsilon^2\psi+O(\varepsilon^3)$
in $C^3$ with $\varphi,\psi$ smooth, then $M_K$ and $P_K$ are both constant up to $O(\varepsilon^3)$ if and only if (i) the even part of $\varphi$ is
constant, (ii) a condition on $\psi_{\rm even}$ that is always solvable, and (iii) $V_{\varphi_{\rm odd}}$ is constant. Also: $V_\varphi\equiv0$ iff
$\varphi\in H_0\oplus H_1$ (for $\varphi\in C^1$).

**R4 (polynomial rigidity).** Let $\varphi$ be an odd function on $S^2$ with a finite spherical-harmonic expansion. If $V_\varphi$ is
constant, then $\varphi\in H_1$. (Identify the top-degree component of $V_\varphi$ when the top-degree part of $\varphi$ lies in $H_L$, $L\ge3$ odd.)

**R5 (finite-dimensional local theorem).** For every $L\in\mathbb N$ there is $\varepsilon_L>0$ such that: if $K\subset\mathbb R^3$ is a convex
body whose support function, with respect to some origin, satisfies $h_K-1\in\bigoplus_{k\le L}H_k$ and $\|h_K-1\|_{L^2(S^2)}<\varepsilon_L$, and if
$M_K$ and $P_K$ are constant, then $K$ is a ball.

**R6 (families).** Let $K_\varepsilon$ be a family of convex bodies with $M_{K_\varepsilon}$, $P_{K_\varepsilon}$ constant, $K_0$ the unit ball, and
$\varepsilon\mapsto h_{K_\varepsilon}$ smooth into $C^3(S^2)$. If, after normalizing by translations and dilations, the first non-zero Taylor coefficient
of $h_{K_\varepsilon}-1$ is a spherical polynomial, then the family is flat at $\varepsilon=0$ (all Taylor coefficients vanish after normalization);
a real-analytic such family consists of balls.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; and state any extra hypothesis you needed.
