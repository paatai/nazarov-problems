Curated by Paata Ivanisvili

# Statements for a blind reconstruction (problem N093, target `nodal-slit-plane`)

Only definitions, hypotheses and conclusions. No hint of the proof is given.

**Setting.** $F$ is a real centred stationary Gaussian field on $\mathbb R^2$ whose law is invariant under rotations. Its spectral measure $\rho$ (a finite, nonzero, rotation-invariant measure on $\mathbb R^2$ with $\mathbb EF(x)F(y)=\int e^{i\langle x-y,\omega\rangle}d\rho(\omega)$) satisfies $\rho(\{0\})=0$ and $\int|\omega|^6d\rho<\infty$. (Example: the random plane wave, $\rho$ uniform on the unit circle.) $Z(F)=\{F=0\}$.
A *path to infinity* is a continuous map $\gamma:[0,\infty)\to\mathbb R^2$ with $|\gamma(t)|\to\infty$. For $x\in\mathbb R^2$ let $\vartheta_x(t)$ be a continuous branch of the argument of $\gamma(t)-x$, defined for all large $t$. A *ray* is a closed half-line $\{x+se:s\ge0\}$, $|e|=1$.

**Theorem 1.** Almost surely the following holds: for every path to infinity $\gamma$ that is contained in $\mathbb R^2\setminus Z(F)$ or in $Z(F)$, and for every $x\in\mathbb R^2$,
$$\limsup_{t\to\infty}\vartheta_x(t)=+\infty,\qquad\liminf_{t\to\infty}\vartheta_x(t)=-\infty .$$

**Theorem 2.** Almost surely, simultaneously for all rays $r\subset\mathbb R^2$: all components of $\mathbb R^2\setminus(Z(F)\cup r)$ are bounded, and for all $a\in\mathbb R$ all components of $\{F=a\}\setminus r$ are bounded.
In particular, almost surely, simultaneously for all closed half-planes $H$, all components of $\{x\in H:F(x)\ne0\}$ are bounded.
More generally, almost surely, simultaneously for all injective paths to infinity $\zeta$ whose argument about some point is bounded above or bounded below (rays, spirals), every path to infinity in $\mathbb R^2\setminus Z(F)$ or in $Z(F)$ meets $\zeta$.

**Corollary 3.** Let $f_n$ be the random spherical harmonic of degree $n$ on $\mathbb S^2$ (centred Gaussian, covariance $P_n(\cos d(x,y))$). Let $\sigma\subset\mathbb S^2$ be a great-circle arc of length $l\in(0,\pi)$ with endpoint $p$, and $q_n\notin\sigma$ the point at distance $1/n$ from $p$ on the great circle that contains $\sigma$. Let $D_n$ be the diameter of the component of $\{x\in\mathbb S^2\setminus\sigma:f_n(x)\ne0\}$ that contains $q_n$.
Then $\lim_{R\to\infty}\limsup_{n\to\infty}\mathbb P\{D_n\ge R/n\}=0$.

**Theorem 4.** Let $F$ be a real centred stationary Gaussian field on $\mathbb R^2$ (not necessarily isotropic) with $\int|\omega|^6d\rho<\infty$ whose spectral measure $\rho$ has no atoms. Assume that the law of $F$ is invariant under the rotation by $\pi/2$ or by $2\pi/3$ and under the reflection in some line, and that almost surely at most one component of $\{F>0\}$ is unbounded. Then the conclusions of Theorems 1 and 2 hold.
(The last assumption is satisfied if $\int|\omega|^8d\rho<\infty$ and $\rho\ge c\,d\omega$ near $0$ with some $c>0$: F. Severo, IMRN 2024, no. 11, 9002–9009.)

External results that may be used: standard facts on Gaussian fields (Bulinskaya's lemma, Rice's formula, Maruyama's criterion for ergodicity), plane topology, elementary percolation theory on amenable graphs.
