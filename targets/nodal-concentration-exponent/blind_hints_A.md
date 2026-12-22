Curated by Paata Ivanisvili

# Level 2: statements of intermediate results, without proofs. Target nodal-concentration-exponent, constructor_A.md

Read `blind_statements_A.md` first. Use this file only after an attempt without it.

*Notation.* $D=2n+1$; $H$ is the real space of spherical harmonics of degree $n$ with the inner product whose reproducing kernel is the covariance of $f_n$; $P$ is the law of $f_n$ on $H$ (standard Gaussian). $H(Q|P)=\int\log\frac{dQ}{dP}dQ$. The sphere is scaled to radius $\nu=\sqrt{n(n+1)}$, so that $\Delta f=-f$. For a point $x$ and a unit tangent vector $e$, $\Pi_x:H\to\mathbb R^d$, $d=2K+1$, is the map to the real coordinates of the Fourier modes $|k|\le K$ of $f$ in geodesic polar coordinates at $x$, normalized by $\Pi_x\Pi_x^*=I_d$. $\operatorname{avg}_x$ is the average over $(x,e)$. $\gamma_d$ is the standard Gaussian measure on $\mathbb R^d$.

**H1 (reduction).** There are absolute $C,\eta_0$ such that for $\eta\le\eta_0$, $n\ge n_1(\eta)$ and all $Q$ with $H(Q|P)\le\eta D$: $|\mathbb E_QN-\mathbb E_PN|\le C\eta\log^{5/2}(1/\eta)\,n^2$.

**H2 (averaging).** $\operatorname{avg}_x\Pi_x^*\Pi_x=\frac dDI_H$.

**H3 (local entropies).** If $H(Q|P)\le\eta D$ and $Q_x$ is the law of $\Pi_xf$ under $Q$, then $\operatorname{avg}_xH(Q_x|\gamma_d)\le d\eta$.

**H4 (second-order entropy inequality).** Let $F:\mathbb R^d\to\mathbb R$ be measurable and even, $|F|\le M$, $0<s_0\le\frac12$, $\bar F(a)=\int F(a+\sqrt{s_0}z)d\gamma_d(z)$, $\bar G(h)=\operatorname{avg}_x\bar F(\Pi_xh)$, $\varpi=\int\bar F(z)(|z|^2-d)d\gamma_d(z)$, $\tau_3=\operatorname{avg}_x\operatorname{avg}_y\|\Pi_x\Pi_y^*\|^3_{op}$, $\ell_0=\log\frac2{s_0}$. If $H(Q|P)\le\eta D$, then
$$|\mathbb E_Q\bar G-\mathbb E_P\bar G|\le C\big(\sqrt\eta|\varpi|+M\sqrt{\eta D\tau_3\ell_0}+Md\,\eta\sqrt{\ell_0}\big).$$

**H5.** $D\tau_3\le CK^3n^{-1/2}$ for $K^2\le n$.

**H6 (scales).** The number of components of diameter about $L$ (on the sphere of radius $\nu$) is $\int\psi_x^Ldx$ for a bounded local functional $\psi_x^L$ of $f$ on $B(x,3L)$. Up to errors $C(1+\ell/L)\eta$ in $\mathbb E_Q\operatorname{avg}_x$, $\ell=\log(1/\eta)$, it can be replaced by $\bar F(\Pi_xf)$ with $K\le C(L+\ell)$, $0\le F\le C\ell/L$, and $|\varpi|\le\eta^2$.

**H7 (Theorem 2).** Let $P'$ be the law under which the coefficients of the harmonics of order $m$ (with respect to a fixed axis), $|m|\ge n\cos\varrho$, have the variance $C_0/\varrho$ and the others $1$. Then $H(P'|P)\le C_0\varrho n$, and the mean of the number of points in the band $\{|\text{latitude}|<\varrho\}$ where $f$ and its derivative along the parallel vanish is at most $\frac{C\varrho}{C_0}n^2+o(n^2)$ under $P'$.
