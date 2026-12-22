Curated by Paata Ivanisvili

# Statements for a blind reconstruction (problem N093, target `nodal-half-plane`)

Only definitions, hypotheses and conclusions. No hint of the proof is given. (This replaces the version of 01:01 PT.)

**Setting.** $F$ is a real centred stationary Gaussian field on $\mathbb R^2$ with spectral measure $\rho$ (finite, nonzero, symmetric): $\mathbb EF(x)F(y)=\int e^{i\langle x-y,\omega\rangle}d\rho(\omega)$. $Z(F)=\{F=0\}$, $H_t=\{x_2\ge t\}$.

**Hypothesis (G).** $\int|\omega|^6d\rho<\infty$; $\rho$ is not carried by a line through $0$; $\rho(\{\omega:\omega_1=c\})=0$ for every $c\in\mathbb R$.

**Theorem 1.** Assume (G) and that almost surely only finitely many components of $\mathbb R^2\setminus Z(F)$ are unbounded. Then almost surely, for all $t\in\mathbb R$ and $a\in\mathbb R$, all components of $\{x\in H_t:F(x)\ne0\}$ and of $\{x\in H_t:F(x)=a\}$ are bounded, and the same holds for the half-planes $\{x_2\le t\}$. No symmetry is assumed.
(The assumption is satisfied if $\int|\omega|^8d\rho<\infty$ and $\rho\ge c\,d\omega$ on $\{|\omega|<\delta\}$ for some $c,\delta>0$: F. Severo, IMRN 2024, no. 11, 9002–9009.)

**Corollary 2.** Under the assumptions of Theorem 1, for every $t$ almost surely every unbounded component of $Z(F)$ and every unbounded component of $\mathbb R^2\setminus Z(F)$ meets the line $\{x_2=t\}$ in an unbounded set.

**Theorem 3.** Let $\rho$ be a rotation-invariant probability measure on $\{a\le|\omega|\le b\}$, $0<a\le b<\infty$, and $H=\{x_2\ge0\}$. There are $c>0$, $C<\infty$ that depend only on $a,b$ such that for $R\ge2$
(i) $\mathbb P\{\text{some component of }Z(F)\cap H\text{ that meets }[0,1]\times\{0\}\text{ has diameter}>R\}\le CR^{-c}$;
(ii) $\mathbb P\{\text{the component of }\{x\in H:F(x)\ne0\}\text{ that contains }0\text{ has diameter}>R\}\le C(\log R)^{-c}$.

External results that may be used: for Theorem 3, the bound of the target `nodal-large-components` (for $R\ge1$ the maximal number $M_R$ of pairwise non-overlapping arcs of $Z(F)$ of span $R$, each with an endpoint $x$ in the disc of radius $R$ about $0$ and contained in the disc of radius $R$ about $x$, satisfies $\mathbb EM_R^2\le CR^{2-2c}$), and strong mixing of topological events
(D. Beliaev, S. Muirhead, A. Rivera, Ann. Probab. 48 (2020), Corollary 1.2); standard facts on Gaussian fields and plane topology.
