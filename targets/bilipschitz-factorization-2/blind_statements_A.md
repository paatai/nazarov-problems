Curated by Paata Ivanisvili

# Blind statements A (N082, second folder): definitions, hypotheses, conclusions only

Notation. $\mathbb D$ unit disc, $dA$ area, $\partial_z=\frac12(\partial_x-i\partial_y)$, $\partial_{\bar z}=\frac12(\partial_x+i\partial_y)$. All functions $\varphi,F,U,u,\psi,\Theta,\rho,q$ are real valued. A map $h$ is $L$-bi-Lipschitz on $E$ if $L^{-1}|z_1-z_2|\le|h(z_1)-h(z_2)|\le L|z_1-z_2|$ for $z_1,z_2\in E$.

**Statement A.** There is an absolute constant $c>0$ such that for every $a\in(0,\frac12]$ there are a polynomial $f$ (complex) and $\psi,\Theta\in C_c^\infty(\mathbb D)$ with
$$\int_{\mathbb D}|f||\psi|\,dA\ \ge\ \frac ca\Bigl(\int_{\mathbb D}|\Delta\Theta|\,dA+\int_{\mathbb D}|f\,\partial_z\psi-\partial_z^2\Theta|\,dA\Bigr)>0 .$$
Consequently there is no constant $C$ such that for every polynomial $f$ and every measurable $\rho$ with $|\rho|\le|f|$ in $\mathbb D$ there is a complex-valued $V\in W^{1,1}_{loc}(\mathbb D)$ with $4\operatorname{Re}\partial_z(V_{\bar z}f)=\rho$ in $\mathcal D'(\mathbb D)$ and $\|V_{\bar z}\|_\infty+\|\operatorname{Re}V_z\|_\infty\le C$.

**Statement B.** Let $q\in C^\infty(\overline{\mathbb D})$ and let $\varphi>0$ be a solution of $\Delta\varphi+q\varphi=0$ in $\mathbb D$ which is not constant in $\frac12\mathbb D$. For every $L<\infty$ there is a solution $F$ of $\Delta F+qF=0$ in $\mathbb D$ with the following property: if $h$ is an $L$-bi-Lipschitz homeomorphism of $\frac12\mathbb D$ onto a plane domain, then $(F/\varphi)\circ h^{-1}$ is not harmonic.
(Order: $q,\varphi,L$ are given, then $F$ is chosen, then $h$ is arbitrary.) In particular, if $h$ is a homeomorphism of $\mathbb D$ onto a plane domain, $U$ is harmonic in $h(\mathbb D)$ and $F=\varphi\,(U\circ h)$ in $\mathbb D$, then $h$ is not $L$-bi-Lipschitz on $\frac12\mathbb D$.

**Statement B'.** Let $q\in C^\infty(\overline{\mathbb D})$, $q\not\equiv0$ in $\frac12\mathbb D$, and $L<\infty$. There are finitely many solutions $F_1,\dots,F_m$ of $\Delta F+qF=0$ in $\mathbb D$ such that for every positive solution $\varphi$ of the same equation in $\mathbb D$ there is an index $j$ such that $(F_j/\varphi)\circ h^{-1}$ is not harmonic for any $L$-bi-Lipschitz homeomorphism $h$ of $\frac12\mathbb D$ onto a plane domain.

**Statement C.** Let $C_0,M<\infty$. There is $\lambda_0>0$ such that for every $\lambda$ with $0<|\lambda|<\lambda_0$ there is a solution $F$ of $\Delta F+\lambda F=0$ in $\mathbb R^2$ with the following property. If $\varphi>0$, $\Delta\varphi+\lambda\varphi=0$ in $\mathbb D$, $|\varphi-1|\le C_0|\lambda|$ in $\mathbb D$, $h$ is a homeomorphism of $\mathbb D$ onto a plane domain, $U$ is harmonic in $h(\mathbb D)$ and $F=\varphi\,(U\circ h)$ in $\mathbb D$, then $h$ is not $(1+M|\lambda|)$-bi-Lipschitz on $\frac12\mathbb D$.
(Here $\varphi$ may depend on $F$.)

**Statement D (used for B; may be checked separately).** *Data:* a pair $(b,F)$ of bounded holomorphic functions in the upper half plane $\mathbb H$ with $\sup_{\mathbb H}2y|b'|\le\frac12$; $\phi$ is a primitive of $e^b$ (it is univalent), $\Omega=\phi(\mathbb H)$, $\mathbf u+i\mathbf v$ is a primitive of $F$, $u=\mathbf u\circ\phi^{-1}$. *Response with constant $L$:* an orientation preserving $L$-bi-Lipschitz homeomorphism $h$ of $\overline\Omega$ onto the closure of a domain such that $U=u\circ h^{-1}$ is harmonic in $h(\Omega)$; with a harmonic conjugate $V$ of $U$ put $\mathbf m(x)=V(h(\phi(x)))-\mathbf v(x)$, $x\in\mathbb R$. *Structure:* $(b,g)$, both $2\pi$-periodic, holomorphic in $\mathbb H$, smooth on $\overline{\mathbb H}$, tending to $0$ as $y\to\infty$, $\sup2y|b'|<\frac12$.
Claim: for every $L<\infty$, $\varepsilon>0$ and $F_0\in\mathbb C\setminus\{0\}$ there are a structure $(b,g)$ and $R\in\mathbb N$ such that for every response $h$ with constant $L$ to the data $(b,F_0e^{g})$ and every $x\in\mathbb R$
$$\mathbf m(x+2\pi R)-\mathbf m(x)\le2\pi R\,\varepsilon .$$
