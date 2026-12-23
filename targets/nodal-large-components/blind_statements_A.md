Curated by Paata Ivanisvili

# Statements for a blind reconstruction (problem N091, target `nodal-large-components`)

Only definitions, hypotheses and conclusions. No hint of the proof is given.

## Setting on the sphere

Let $\mathbb S^2$ be the unit sphere with geodesic distance $d$, $P_n$ the Legendre polynomial, and $f_n$ the centred Gaussian random spherical
harmonic of degree $n\ge1$, normalized by $\mathbb E f_n(x)f_n(y)=P_n(\cos d(x,y))$. Let $u\in\mathbb R$. Almost surely $u$ is a regular
value of $f_n$, so $\{f_n=u\}$ is a finite union of disjoint smooth closed curves (its *components*). For $R>0$ let
$$N_R(f_n;u)=\#\{\text{components of }\{f_n=u\}\text{ of diameter at least }R/n\}.$$

**Theorem 1.** There are absolute constants $c>0$ and $C<\infty$ such that for all $n\ge1$, all $1\le R\le\pi n$ and all $u\in\mathbb R$
$$\bigl(\mathbb E\,N_R(f_n;u)^2\bigr)^{1/2}\le C\,n^2R^{-1-c}.$$
In particular, for $0<\alpha<1$ the mean number $M_\alpha(n)$ of nodal components of $f_n$ (level $u=0$) with diameter in
$[n^{-\alpha},2n^{-\alpha}]$, and also the mean number of those with diameter $\ge n^{-\alpha}$, is at most $C\,n^{1+\alpha-c(1-\alpha)}$.
(The bound $Cn^{1+\alpha}$ is the trivial one: the total nodal length is at most $Cn$.)

## Setting in the plane

Let $0<a\le b<\infty$, let $\rho$ be a rotation-invariant Borel probability measure on $\mathbb R^2$ supported in $\{a\le|\omega|\le b\}$, and let $F$ be
the real centred stationary Gaussian field on $\mathbb R^2$ with covariance $\mathbb E F(x)F(y)=\int e^{i\langle x-y,\omega\rangle}d\rho(\omega)$ (a.s. real analytic). The random
plane wave is the case where $\rho$ is the uniform measure on the unit circle, $\mathbb E F(x)F(y)=J_0(|x-y|)$. Let $u\in\mathbb R$ and $Z=\{F=u\}$; almost surely $Z$ is a
closed one-dimensional smooth submanifold of $\mathbb R^2$. An *arc* is a subset $\sigma\subset Z$ homeomorphic to $[0,1]$; its *span* is the Euclidean distance of its two
endpoints. Two arcs are *non-overlapping* if every common point is an endpoint of both. For $r>0$ let $M_r$ be the maximal number of pairwise
non-overlapping arcs of $Z$ of span $r$ such that each of them has an endpoint $x$ with $|x|\le r$ and is contained in the closed disc of radius $r$ about $x$.

**Theorem 2.** There are $c>0$ and $C<\infty$, depending only on $a$ and $b$, such that for all $R\ge1$ and $u\in\mathbb R$
$$\mathbb E\,M_R^2\le C\,R^{2-2c}.$$

**Corollary 3.** With the same $c$ and some $C=C(a,b)$, for all $u\in\mathbb R$:
(a) for $T\ge R\ge1$ the mean number of components of $Z$ that meet $\{|x|<T\}$ and have diameter $\ge R$ (unbounded components included) is at most $C\,T^2R^{-1-c}$;
(b) for $A\ge R\ge1$ the probability that some arc of $Z$ of span $R$ and length at most $A$ has an endpoint in $\{|x|\le1\}$ is at most $C\,A\,R^{-1-c}$;
(c) for every $c'<c$, almost surely: for every unbounded component $\Gamma$ of $Z$ (if there is one) and every $x\in\Gamma$ there is $R_0$ such that for all $R\ge R_0$ each
arc of $\Gamma$ that starts at $x$ and ends at its first point at distance $R$ from $x$ has length at least $R^{1+c'}$.

**Proposition 4.** Let $n\ge1$, $0<r<r'<\pi/2$, and let $\pi_+(r,r')$ be the probability that some component of $\{f_n>0\}\cap\{y\in\mathbb S^2:r\le d(x,y)\le r'\}$ meets both boundary circles. The mean number of nodal components of $f_n$ with diameter in $[r,2r']$ is at least
$c_0r'^{-2}(1-2\pi_+(r,r'))$ with an absolute $c_0>0$.

No positivity of the covariance is assumed. Nothing is claimed about unconditional lower bounds or about the value of $c$.
