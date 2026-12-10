# Blind statements A — busemann-petty-5-8 (N112, N113), first pass

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_A.md`, `code_A/` or any audit
of them. You may read `NOTE.md` §1–§3 and cite published results with exact references (Alfonseca–Nazarov–Ryabogin–Yaskin 2021, 2023;
Schneider, *Convex Bodies*, 2nd ed.; Gardner, *Geometric Tomography*; Koldobsky, *Fourier Analysis in Convex Geometry*; Caffarelli's regularity
theory for Monge–Ampère; Petty's theorem on constant centro-affine curvature; Milman–Shabelman–Yehudayoff 2025 on $I^2K=cK$; Zhang 1999).

**Setting.** $n\ge3$, $K\subset\mathbb R^n$ an origin-symmetric convex body, $h=h_K$ its support function, $\rho=\rho_K$ its radial function, $A(\theta)=\mathrm{vol}_{n-1}(K\cap\theta^\perp)$,
$S_K$ its surface area measure. (BP5): $h(\theta)A(\theta)\equiv C$ on $S^{n-1}$ (equivalently $IK=CK^\circ$). (BP8): $S_K$ is absolutely continuous and
$dS_K/d\sigma=C\,A^{n+1}$ $\sigma$-a.e.

**R1 (faces of (BP5) bodies).** If $K$ satisfies (BP5), then every face of $K$ is either a single point or an $(n-1)$-dimensional strictly convex body;
in particular $K$ has no faces of dimension $1,\dots,n-2$, no polytope satisfies (BP5), and a (BP5) body with $C^1$ boundary is strictly convex.
(Suggested mechanism, to be justified or replaced: one-sided directional derivatives of $A$ at a direction $u$ produce a zonoid in $u^\perp$ with absolutely
continuous generating measure.)

**R2 (regularity and relations).** (a) Every (BP8) body has $C^\infty$ boundary with positive Gauss curvature. (b) If $K$ satisfies both (BP5) and (BP8), $K$ is an
ellipsoid. (c) If $K$ and $K^\circ$ both satisfy (BP5), $K$ is an ellipsoid.

**R3 (bodies of revolution in $\mathbb R^4$: low order).** Let $K\subset\mathbb R^4$ be a body of revolution about $e_4$ satisfying (BP5), with equatorial radius $R$ and
polar height $Z$. Then the equator is not a ridge (the meridian has a unique tangent there), $K$ has no polar facet, so $K$ is strictly convex; if the meridian is
$C^2$ at the equator its curvature radius there is $Z^2/R$, and if also $C^2$ at the pole its curvature radius there is $R^2/Z$ — the values of the ellipse with
semi-axes $R,Z$.

**R4 (bodies of revolution in $\mathbb R^4$: all orders).** Under R3, if the meridian is $C^\infty$ with positive curvature near the pole and near the equator, then at both
points it has contact of infinite order with the ellipse $E_{R,Z}$; if the meridian is real-analytic, $K$ is the ellipsoid of revolution with semi-axes $R,R,R,Z$.

**R5 (Radon meridians).** If a body of revolution $K\subset\mathbb R^4$ satisfies (BP5) and its meridian is a Radon curve (it satisfies the planar (BP5)), then $K$ is an
ellipsoid.

**R6 (optional).** For bodies close to the ball, the Santaló functional $\Psi(K)=\mathrm{vol}(K)\mathrm{vol}(K^\circ)$ satisfies $\Psi(IK)>\Psi(K)$ to second order unless $K$ is an
ellipsoid to first order. Decide whether this holds as a formal second-order statement.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis. Priority: R1, R3, R4,
R5, R2, then R6.
