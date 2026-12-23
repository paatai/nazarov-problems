Curated by Paata Ivanisvili

# Statements for a blind reconstruction (problem N093, target `nodal-slit-plane`)

Only definitions, hypotheses and conclusions. No hint of the proof is given. (This replaces the versions before 01:50 PT.)

**Setting.** $F$ is a real centred stationary Gaussian field on $\mathbb R^2$ with spectral measure $\rho$ (finite, nonzero, symmetric): $\mathbb EF(x)F(y)=\int e^{i\langle x-y,\omega\rangle}d\rho(\omega)$. $Z(F)=\{F=0\}$.

**Hypothesis (R).** $\int|\omega|^6d\rho<\infty$; $\rho$ has no atoms; there is $\alpha\in\mathbb R\setminus\pi\mathbb Z$ such that $\rho$ is invariant under the rotation by $\alpha$ about $0$.
(Examples: the random plane wave, $\rho$ uniform on the unit circle; every isotropic field with $\rho(\{0\})=0$ and six spectral moments; fields with the symmetries of the square.)

A *path to infinity* is a continuous map $\gamma:[0,\infty)\to\mathbb R^2$ with $|\gamma(t)|\to\infty$. For $x\in\mathbb R^2$ let $\vartheta_x(t)$ be a continuous branch of the argument of $\gamma(t)-x$, defined for all large $t$. A *ray* is a closed half-line $\{x+se:s\ge0\}$, $|e|=1$.

**Theorem 1.** Assume (R). Almost surely, for every path to infinity $\gamma$ contained in $\mathbb R^2\setminus Z(F)$ or in $Z(F)$ and for every $x\in\mathbb R^2$, both $\limsup_{t\to\infty}\vartheta_x(t)$ and $\liminf_{t\to\infty}\vartheta_x(t)$ are infinite (each is $+\infty$ or $-\infty$).
If $\rho$ is also invariant under the reflection in some line through $0$, then almost surely for all such $\gamma$ and $x$: $\limsup_{t\to\infty}\vartheta_x(t)=+\infty$ and $\liminf_{t\to\infty}\vartheta_x(t)=-\infty$.

**Theorem 2.** Assume (R). Almost surely, simultaneously for all rays $r\subset\mathbb R^2$: all components of $\mathbb R^2\setminus(Z(F)\cup r)$ are bounded, and for all $a\in\mathbb R$ all components of $\{F=a\}\setminus r$ are bounded.
In particular, simultaneously for all closed half-planes $D$ and all closed sectors $D$ of angle $<2\pi$, all components of $\{x\in D:F(x)\ne0\}$ are bounded.
If $\rho$ is also invariant under a reflection, then almost surely, simultaneously for all injective paths to infinity $\zeta$ whose argument about some point is bounded above or bounded below (rays, spirals), every path to infinity in $\mathbb R^2\setminus Z(F)$ or in $Z(F)$ meets $\zeta$.

**Corollary 3.** Let $f_n$ be the random spherical harmonic of degree $n$ on $\mathbb S^2$ (centred Gaussian, covariance $P_n(\cos d(x,y))$). Let $\sigma\subset\mathbb S^2$ be a great-circle arc of length $l\in(0,\pi)$ with endpoint $p$, and $q_n\notin\sigma$ the point at distance $1/n$ from $p$ on the great circle that contains $\sigma$. Let $D_n$ be the diameter of the component of $\{x\in\mathbb S^2\setminus\sigma:f_n(x)\ne0\}$ that contains $q_n$.
Then $\lim_{R\to\infty}\limsup_{n\to\infty}\mathbb P\{D_n\ge R/n\}=0$.

External results that may be used: standard facts on Gaussian fields (Bulinskaya's lemma, Rice's formula, Maruyama's criterion for ergodicity), plane topology, elementary percolation theory on amenable graphs.
