Curated by Paata Ivanisvili

# Statements for a blind reconstruction (problem N093, target `nodal-domain-bounded`)

Only definitions, hypotheses and conclusions. No hint of the proof is given.

**Setting.** $F$ is a real centred stationary Gaussian field on $\mathbb R^2$ with covariance $\kappa(x-y)=\mathbb E F(x)F(y)=\int e^{i\langle x-y,\omega\rangle}d\rho(\omega)$, where the spectral measure $\rho$ is a finite Borel measure with $\rho(-A)=\rho(A)$. $Z(F)=\{F=0\}$; $G_0$ is the component of
$\mathbb R^2\setminus Z(F)$ that contains $0$. For $0<\theta\le1$ we say that $\kappa$ is *$\theta$-close to a nonnegative covariance* if there is a symmetric Borel measure $\rho_1$ with
$$\theta\rho\le\rho_1\le\rho\qquad\text{and}\qquad\kappa_1(x):=\int e^{i\langle x,\omega\rangle}d\rho_1(\omega)\ge0\quad\text{for all }x\in\mathbb R^2 .$$

**Hypotheses (S).** $\int|\omega|^8d\rho<\infty$; $\rho$ has no atoms; there are $c,\delta>0$ with $\rho\ge c\cdot$Lebesgue measure on $\{|\omega|<\delta\}$.

**Theorem 1.** Assume (S) and that $\kappa$ is $\theta$-close to a nonnegative covariance for some $\theta>\frac89$. Then almost surely all components of $\mathbb R^2\setminus Z(F)$ are bounded; in particular $\mathbb P\{\operatorname{vol}(G_0)<\infty\}=1$. Moreover, almost surely all components of all level sets $\{F=a\}$,
$a\in\mathbb R$, are bounded. (No symmetry of $F$ and no rate of decay of $\kappa$ is assumed.)

**Corollary 2 (an example with a sign-changing covariance that tends to 0).** Let
$$\kappa(x)=\tfrac{13}{12}e^{-|x|^2/2}-\tfrac1{12}\,e^{-(|x|^2+16)/2}I_0(4|x|),$$
$I_0$ the modified Bessel function. This is an isotropic covariance function, $\kappa(x)<0$ for $|x|=4$, $\kappa(x)=O(e^{-|x|^2/4})$, the field is real analytic, and all its nodal domains are bounded almost surely.

**Theorem 3.** There is an absolute constant $\theta_0<1$ with the following property. Assume (S), that $\kappa$ is $\theta_0$-close to a nonnegative covariance, that the law of $F$ is invariant under $(x_1,x_2)\mapsto(-x_1,x_2)$ and $(x_1,x_2)\mapsto(x_2,x_1)$, that
$\partial^\alpha\kappa(x)\to0$ as $|x|\to\infty$ for $|\alpha|\le2$, and that $|\kappa(x)|\le C|x|^{-\beta}$ for $|x|\ge1$ with some $\beta>4$. Then there are $c'>0$, $C'<\infty$ with
$$\mathbb P\{\operatorname{diam}(G_0)>R\}\le C'R^{-c'},\qquad\mathbb P\{\operatorname{vol}(G_0)>t\}\le C't^{-c'/2}\qquad(R,t\ge1).$$

**Lemma 4 (approximate positive association).** Let $\kappa$ be $\theta$-close to a nonnegative covariance and let $A,B$ be increasing events of $F$ (determined by countably many operations from events of the form $\{F>0\text{ on }K\}$, $K$ compact, as crossing events are). Then
$$\mathbb P(A\cap B)\ge\mathbb P(A)\mathbb P(B)-(1-\theta)\bigl[\mathbb P(A)\mathbb P(A^c)\mathbb P(B)\mathbb P(B^c)\bigr]^{1/2}.$$

External results that may be used: Pitt's theorem (Gaussian vectors with nonnegative covariances are positively associated); uniqueness of the unbounded component of $\{F\ge\ell\}$ under (S) (F. Severo, IMRN 2024, no. 11, 9002–9009, Theorem 1.1); strong mixing of topological events
(D. Beliaev, S. Muirhead, A. Rivera, Ann. Probab. 48 (2020), Corollary 1.2).
