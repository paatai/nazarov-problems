Curated by Paata Ivanisvili

# Statements for a blind reconstruction (problem N093, target `nodal-half-plane`)

Only definitions, hypotheses and conclusions. No hint of the proof is given.

**Setting.** $F$ is a real centred stationary Gaussian field on $\mathbb R^2$ with spectral measure $\rho$: $\mathbb EF(x)F(y)=\int e^{i\langle x-y,\omega\rangle}d\rho(\omega)$, $\rho$ finite, nonzero, $\rho(-A)=\rho(A)$. $Z(F)=\{F=0\}$.

**Hypothesis (G).** $\int|\omega|^6d\rho<\infty$, and $\rho(\ell)=0$ for every affine line $\ell\subset\mathbb R^2$.
(For a rotation-invariant $\rho$ the second condition means $\rho(\{0\})=0$. The random plane wave, $\rho$ uniform on the unit circle, satisfies (G).)

**Theorem 1.** Assume (G) and that the law of $F$ is invariant under all rotations about $0$, or only under the rotation by $\pi/2$, or only under the rotation by $2\pi/3$. Then for every closed half-plane $H\subset\mathbb R^2$, almost surely all components of $\{x\in H:F(x)\ne0\}$ are bounded, and for all $a\in\mathbb R$ simultaneously all components of $\{x\in H:F(x)=a\}$ are bounded.
In particular this holds for the random plane wave.

**Theorem 2.** Assume (G) and that almost surely only finitely many components of $\mathbb R^2\setminus Z(F)$ are unbounded. (This is true if $\int|\omega|^8d\rho<\infty$ and $\rho\ge c\,d\omega$ on $\{|\omega|<\delta\}$ for some $c,\delta>0$: F. Severo, IMRN 2024, no. 11, 9002–9009.) Then the conclusion of Theorem 1 holds. No symmetry is assumed.

**Corollary 3.** (i) Under the hypotheses of Theorem 1 or of Theorem 2, for every line $\ell$, almost surely every unbounded component of $Z(F)$ and every unbounded component of $\mathbb R^2\setminus Z(F)$ meets $\ell$ in an unbounded set.
(ii) Let $f_n$ be the random spherical harmonic of degree $n$ on $\mathbb S^2$ (centred Gaussian, covariance $P_n(\cos d(x,y))$), $S$ a closed hemisphere, $p\in\partial S$, and $D_n$ the diameter of the component of $\{x\in S:f_n(x)\ne0\}$ that contains $p$. Then $\lim_{R\to\infty}\limsup_{n\to\infty}\mathbb P\{D_n\ge R/n\}=0$.

**Theorem 4.** Let $\rho$ be a rotation-invariant probability measure on $\{a\le|\omega|\le b\}$, $0<a\le b<\infty$, and $H=\{x_2\ge0\}$. There are $c>0$, $C<\infty$ that depend only on $a,b$ such that for $R\ge2$
(i) $\mathbb P\{\text{some component of }Z(F)\cap H\text{ that meets }[0,1]\times\{0\}\text{ has diameter}>R\}\le CR^{-c}$;
(ii) $\mathbb P\{\text{the component of }\{x\in H:F(x)\ne0\}\text{ that contains }0\text{ has diameter}>R\}\le C(\log R)^{-c}$.

External results that may be used: for Theorem 4, the bound of the target `nodal-large-components` (for $R\ge1$ the maximal number $M_R$ of pairwise non-overlapping arcs of $Z(F)$ of span $R$, each with an endpoint $x$ in the disc of radius $R$ about $0$ and contained in the disc of radius $R$ about $x$, satisfies $\mathbb EM_R^2\le CR^{2-2c}$), and strong mixing of topological events
(D. Beliaev, S. Muirhead, A. Rivera, Ann. Probab. 48 (2020), Corollary 1.2); standard facts on Gaussian fields and plane topology.
