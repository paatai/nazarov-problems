Curated by Paata Ivanisvili

# N158: a self-contained proof of Sogge's local smoothing conjecture (Euclidean half-wave, all dimensions)

Written Monday, December 21, 2026 (Pacific time), for the second check of N158; companion of `second_check_N158.md`, where the sources are cited. The strategy is that of the manuscript of 25 October 2026. The text below can be checked without it. Changes with respect to the manuscript: the conservation law (Lemma 2) is verified directly, the two auxiliary constants $\epsilon,\lambda$ are chosen by compactness, and the comparison lemma (Lemma 7) needs only one mean value inequality. Standard theorems that are used without proof are listed at the end.

## 0. Statement and plan

$n\ge2$, $d=n-1$, $p_c=\frac{2n}{n-1}=\frac{2n}{d}$, $s(p)=\max\{0,\frac{n-1}{2}-\frac np\}$, and $U(T)=e^{-iT\sqrt{-\Delta}}$ is the Fourier multiplier $e^{-iT|\xi|}$.

**Theorem A.** For $n\ge2$, $2\le p<\infty$, $\varepsilon>0$: $\ \|U(T)f\|_{L^p(\mathbb R^n\times[1,2])}\le C_{n,p,\varepsilon}\|(1-\Delta)^{(s(p)+\varepsilon)/2}f\|_{L^p(\mathbb R^n)}$.

**Theorem B.** Let $\varphi\in C_c^\infty(\mathbb R^n\setminus\{0\})$. For $N\ge2$: $\ \|U(T)\varphi(D/N)f\|_{L^{p_c}(\mathbb R^n\times[1,2])}\le C_{n,\varphi}(\log N)^{2/p_c}\|f\|_{L^{p_c}(\mathbb R^n)}$.

For $p\ge p_c$ we have $s(p)=n(\frac12-\frac1p)-\frac12$, so Theorem A is the conjecture; $e^{iT\sqrt{-\Delta}}f=\overline{U(T)\bar f}$ gives the other sign.

*Plan.* Put $h=1/N$. (1) From a wave with frequencies $\sim1/h$ we build a matrix field $A\ge0$ with divergence-free columns, on a space with three real coordinates for each of the $n+1$ space-time coordinates. Its $TT$ entry $\mu$ at auxiliary time $\tau\in\mathbb C$ is the square of the wave, localized in direction at scale $(h/|\tau|)^{1/2}$. (2) On the fibre over $z=(T,\tau)\in\mathbb R^3$ we solve $\det H(\lambda|\Phi|^2+u)=\lambda\mu$, $u=0$ on the boundary, where $H$ is a quaternionic Hessian. (3) An energy $\mathcal F(z)\approx\int(-u)\mu$ is superharmonic in $z\in\mathbb R^3$ up to an exponentially small flux, and $\mathcal F(T,\tau)\approx h^2\|U(T)f\|_{p_c}^{p_c}$ for $|\tau|\sim h$. (4) For superharmonic functions in $\mathbb R^3$ the values near $(0,0)$ control the integral over $1\le T\le2$ near the axis $\tau=0$, with a loss $(\log\frac1h)^2$.

*Conventions.* $C,c>0$ are constants that may change from line to line. $\|A\|$ is the operator norm of a matrix. The unit $j$ is never used as an index. Letters with a fixed meaning: $n,d,p_c$; $T$ time; $X=(x',x_n)$ space; $(\tau,P,Z)$ the attached complex variables, $(Y,P,S)$ the same in the null frame; $y=|Y|$, $e=Y/y$, $W=P/Y$, $\Phi$, $Q=\Phi/a$; $s=|\tau|$, $a=Kh$, $\sigma=s/h$; $\mu$ the density, $u$ the potential, $\nu$ the encoded normal. Other letters are local to their section.

## 1. Quaternionic Hermitian matrices

$\mathbb H=\mathbb C\oplus\mathbb Cj$ with $j^2=-1$, $jz=\bar zj$ for $z\in\mathbb C$; $\overline{z_1+z_2j}=\bar z_1-z_2j$; $\mathrm{Re}(qq')=\mathrm{Re}(q'q)$; $\mathrm{Re}(q\overline{q'})$ is the Euclidean inner product, for which $1,i,j,ij$ are orthonormal. Vectors in $\mathbb H^m$ are columns, scalars act from the right, $v^*w=\sum\bar v_kw_k$. For Hermitian $A,B$ put $A:B=\mathrm{Re}\,\mathrm{tr}(AB)$; then $A:vv^*=v^*Av$, and $A:B\ge0$ if $A,B\ge0$. A Hermitian $A$ is a symmetric operator on $\mathbb R^{4m}$ commuting with right multiplications, so it has an orthonormal quaternionic basis of eigenvectors, with real eigenvalues $\lambda_1,\dots,\lambda_m$. Put $\det A=\lambda_1\cdots\lambda_m$ (Moore determinant).

**(1.1)** $\det$ is a homogeneous polynomial of degree $m$ in the real entries (Newton's identities, $\sum\lambda_k^q=\mathrm{Re}\,\mathrm{tr}A^q$); $(\det A)^4=\det_{\mathbb R^{4m}}A$; it is invariant under quaternionic unitary conjugation; for complex Hermitian $A$ it is the usual determinant.

**(1.2)** Let $D>0$, $M=\begin{pmatrix}\ell&c^*\\c&D\end{pmatrix}$, $\sigma_0=\ell-c^*D^{-1}c$. Then $\det M=\sigma_0\det D$ and $M-\sigma_0e_0e_0^*\ge0$ ($e_0$ the first basis vector). *Proof.* The form of $M$ at $(q,w)$ is $\sigma_0|q|^2+(w+D^{-1}cq)^*D(w+D^{-1}cq)$. This is the second claim, and gives the fourth power of the first one; for $\sigma_0>0$ take the positive root; both sides are polynomials in $\ell$.

**(1.3)** For a unit vector $v$ and real $t$: $\det(A+tvv^*)=\det A+t\det(A|_{v^\perp})$, where $A|_{v^\perp}$ is the compression to $v^\perp=\{w:v^*w=0\}$ (empty determinant $=1$). *Proof.* (1.2) in a basis beginning with $v$, if $A|_{v^\perp}>0$; then polynomiality in $A$.

**(1.4)** The cofactor $C(A)$ is the Hermitian matrix with $C(A):B=\frac{d}{dt}\det(A+tB)|_{t=0}$ for all $B$. Hence $C(A):A=m\det A$; $v^*C(A)v=\det(A|_{v^\perp})$ for unit $v$; $C(A)\ge0$ if $A\ge0$. For $A>0$: $C(A)=(\det A)A^{-1}$, and $\log\det$ is concave and increasing on $\{A>0\}$ (use $4\log\det=\log\det_{\mathbb R^{4m}}$; the real trace of a quaternionic matrix is $4\,\mathrm{Re}\,\mathrm{tr}$). If $A\ge0$ and $\det A=0$, then $C(A)A=0$ (let $\delta\downarrow0$ in $C(A+\delta)(A+\delta)=\det(A+\delta)I$).

**(1.5)** If $B\ge0$ has rank one with positive eigenvalue $\beta$, then by (1.3) $\det(tD+(1-t)B)=t^m\det D+(1-t)t^{m-1}C(D):B$ and $\det(B+\alpha I)=(\beta+\alpha)\alpha^{m-1}$.

## 2. Hessians and conserved fields

For each index $k$ in a set of $m$ indices let $X_k\in\mathbb R$ and $\omega_k\in\mathbb C$ be coordinates (three real slots per index). Encode a real covector $\zeta$ with components $\zeta^0_k,\zeta^1_k,\zeta^2_k$ (dual to $X_k,\mathrm{Re}\,\omega_k,\mathrm{Im}\,\omega_k$) by $\hat\zeta\in\mathbb H^m$, $\hat\zeta_k=\zeta_k^0+(\zeta_k^1+i\zeta_k^2)j$. Then $\mathrm{Re}(\hat\zeta^*\hat\zeta')=\zeta\cdot\zeta'$. Let $\mathcal H$ be the linear map from real quadratic forms to Hermitian matrices with $\mathcal H(\zeta\zeta^{T})=\hat\zeta\hat\zeta^*$. For real functions $\phi$ put
$$G(\phi)=\widehat{\nabla\phi},\ \text{ i.e. }\ G_k(\phi)=\partial_{X_k}\phi+2(\partial_{\bar\omega_k}\phi)j,\qquad H(\phi)=\mathcal H(D^2\phi).$$

**(2.1)** $\mathcal H(S)\ge0$ if $S\ge0$; $\mathrm{tr}\,H(\phi)=\Delta\phi$; $H(\phi\psi)=\phi H(\psi)+\psi H(\phi)+G(\phi)G(\psi)^*+G(\psi)G(\phi)^*$.

**(2.2)** If $\phi$ depends only on $X$, then $G(\phi)=\nabla_X\phi$, $H(\phi)=D_X^2\phi$. If $\phi$ depends only on $\omega$, then $G(\phi)=2(\partial_{\bar\omega_k}\phi)_k\,j$ and $H(\phi)=4(\partial_{\bar\omega_k}\partial_{\omega_l}\phi)_{kl}$ (because $j\overline{ij}=-i$, $(ij)\bar j=i$). So for a holomorphic map $F$ of $\omega$ with Jacobian matrix $J=(\partial_{\omega_l}F_k)$: $H(|F|^2)=4J^*J$, $G(|F|^2)=2J^*Fj$, and $G(\rho\circ F)=2J^*(\partial_{\bar F_k}\rho)_k\,j$ for real $\rho$.

**(2.3)** For Hermitian $A$ let $A^{\mathbb R}$ be the real symmetric matrix with $\zeta^TA^{\mathbb R}\zeta'=\mathrm{Re}(\hat\zeta^*A\hat\zeta')$. Then $A:H(\phi)=A^{\mathbb R}:D^2\phi$ (test on $\zeta\zeta^T$). A smooth Hermitian field $A$ is **conserved** if $\mathrm{div}(A^{\mathbb R}\zeta')=0$ for every constant $\zeta'$. (div runs over all real variables.) Then $A:H(\phi)=\mathrm{div}(A^{\mathbb R}\nabla\phi)$. Let $\Omega=\{r<0\}$, $\nabla r\ne0$ on $\partial\Omega$, $\nu=G(r)/|G(r)|$ (the encoded outward unit normal). If $\overline\Omega$ is compact, or if $\eta$ has compact support, and all functions are smooth up to $\partial\Omega$, then
$$\int_\Omega\big(\eta\,A:H(u)-u\,A:H(\eta)\big)=\int_{\partial\Omega}\mathrm{Re}\big(\eta\,\nu^*AG(u)-u\,\nu^*AG(\eta)\big)dS .$$

**(2.4)** If $A$ is conserved, $\psi$ is real and $AG(\psi)=0$, then $\psi A$ is conserved, since $\mathrm{div}(\psi A^{\mathbb R}\zeta')=\mathrm{Re}(G(\psi)^*A\hat\zeta')=0$. Averages over translations of conserved fields are conserved. A real orthogonal change $O$ of the index $k$, applied in all slots, turns conserved $A$ into conserved $OAO^T$.

**(2.5)** Write $A=A'+A''j$ with complex matrices ($A'$ Hermitian, $A''$ antisymmetric). $A$ is conserved if and only if for every $l$
$$\mathrm{Re}\sum_k\big(\partial_{X_k}A'_{kl}+2\partial_{\omega_k}A''_{kl}\big)=0,\qquad \sum_k\big(2\partial_{\omega_k}A'_{kl}-\partial_{X_k}\overline{A''_{kl}}\big)=0 .$$
*Proof.* Let $\hat\zeta'=a+bj$, $a$ real, $b$ complex, and let $\psi$ be a test function; $G(\psi)^*=\psi_X^T-2\psi_{\bar\omega}^Tj$. Multiplying out, $\mathrm{Re}(G(\psi)^*A\hat\zeta')=\mathrm{Re}[\psi_X^TA'a+2\psi_\omega^TA''a+2\psi_\omega^TA'b-\psi_X^TA''\bar b]$. Integrate by parts and use $\mathrm{Re}(\partial A''\bar b)=\mathrm{Re}(\overline{\partial A''}\,b)$.

**Lemma 1.** For every smooth real $\phi$ the field $C(H(\phi))$ is conserved.

*Proof.* For $m=1$, $C=1$. Let $m\ge2$ and let $Q(M_1,\dots,M_{m-1})$ be the coefficient of $t_1\cdots t_{m-1}$ in $C(\sum t_lM_l)$; it is multilinear and $Q(M,\dots,M)=(m-1)!\,C(M)$. If $M_l=g_lg_l^*$ and $t_l>0$, then $\sum t_lM_l\ge0$ is singular and its image is the span of the $g_l$; by (1.4) $C(\sum t_lM_l)g_k=0$, hence $Qg_k=0$ for all $k$. For $\phi_l=e^{\zeta_l\cdot x}$ ($x$ all real coordinates) $H(\phi_l)=\phi_l\hat\zeta_l\hat\zeta_l^*$, so for constant $\zeta'$
$$\mathrm{div}\big(Q(H(\phi_1),\dots,H(\phi_{m-1}))^{\mathbb R}\zeta'\big)=\phi_1\cdots\phi_{m-1}\,\mathrm{Re}\Big(\big(\textstyle\sum_l\hat\zeta_l\big)^*Q(\hat\zeta_1\hat\zeta_1^*,\dots)\hat\zeta'\Big)=0 .$$
The left side is a multilinear differential expression with constant coefficients in $\phi_1,\dots,\phi_{m-1}$. Its symbol vanishes identically, so it is zero for all smooth $\phi_l$. Take $\phi_l=\phi$. $\square$

**(2.6)** If $u=\rho r$ near $\{r=0\}$ with $\rho$ smooth, then on $\{r=0\}$: $G(u)=\rho G(r)$, and by (2.1) $H(u)|_{\nu^\perp}=\rho H(r)|_{\nu^\perp}$, because the terms $G(\rho)G(r)^*$ and $G(r)G(\rho)^*$ vanish on $\nu^\perp$.

## 3. The current of a wave

Let $\mathbb T=\mathbb R^n/100\mathbb Z^n$. Choose an orthonormal frame, $X=(x',x_n)\in\mathbb R^d\times\mathbb R$ (not necessarily aligned with the lattice), and let
$$g(T,X)=\sum_\xi|c_\xi|e^{i\theta_\xi},\qquad \theta_\xi=X\cdot\xi-T|\xi|+\arg c_\xi ,$$
be a finite sum over frequencies with $\xi_n+|\xi|>0$. (For functions on $\mathbb T$ the $\xi$ lie in the dual lattice $\frac{2\pi}{100}\mathbb Z^n$, written in the chosen frame. Lemma 2 does not need this; from Section 6 on it is assumed, so that $A^0$ is a function on $\mathbb T$ for fixed $(T,\tau,P,Z)$.) Put $\kappa_\xi=(\xi_n+|\xi|)/\sqrt2>0$ and $v_\xi=\xi'/\kappa_\xi\in\mathbb R^d$. To the $n+1$ real coordinates $(T,x',x_n)$ attach the complex coordinates $(\tau,P,Z)\in\mathbb C\times\mathbb C^d\times\mathbb C$. We also use the null frame: $X_\pm=(x_n\pm T)/\sqrt2$, $Y=(Z+\tau)/\sqrt2$, $S=(Z-\tau)/\sqrt2$, i.e. real coordinates $(X_+,x',X_-)$ with attached $(Y,P,S)$. This is an orthogonal change of the index in all slots. Since $(\xi_n-|\xi|)/\sqrt2=-|\xi'|^2/(2\kappa_\xi)$,
$$\theta_\xi=\kappa_\xi\big(X_-+v_\xi\cdot x'-\tfrac12|v_\xi|^2X_+\big)+\arg c_\xi .\tag{3.1}$$
Where $Y\ne0$ put $y=|Y|$, $e=Y/y$, $W=P/Y\in\mathbb C^d$, $\Phi=S+\frac{P\cdot P}{2Y}$ (dots are bilinear), and, with components in the order $(+,{}',-)$,
$$V^\xi=\Big(1,\frac{v_\xi+W}{2},-\frac{v_\xi\cdot W}{2}\Big),\quad w_\xi=\Big(\frac{\kappa_\xi}{y}\Big)^{d/2}e^{-\frac12\kappa_\xi y|W-v_\xi|^2},\quad \chi=\sum_\xi|c_\xi|w_\xi V^\xi(\cos\theta_\xi-\sin\theta_\xi\,ej),\quad A^0=\chi\chi^* .\tag{3.2}$$

**Lemma 2.** On $\{Y\ne0\}$ the field $A^0\ge0$ is smooth and conserved, and $(\partial_\omega\Phi)\chi=0$, where $\partial_\omega\Phi$ is the row of complex derivatives. For every index $k$, $|\chi_k|^2=|S^0_kg|^2+|S_k^1g|^2$, where $S_k^0,S_k^1$ are the Fourier multipliers in $X$ with symbols $w_\xi\mathrm{Re}V_k^\xi$, $w_\xi\mathrm{Im}V_k^\xi$. In the physical frame $V^\xi_T=(1+\frac12v_\xi\cdot W)/\sqrt2$.

*Proof.* The last formula is $V_T=(V_+-V_-)/\sqrt2$. For the formula for $|\chi_k|^2$ write $\chi_k=q_0+iq_1$, $q_\iota=\mathrm{Re}(S^\iota_kg)-\mathrm{Im}(S^\iota_kg)\,ej$; since $1,ej,i,iej$ are orthonormal, $|\chi_k|^2=|q_0|^2+|q_1|^2$ and $|q_\iota|=|S_k^\iota g|$.

*Notation.* In double sums over ordered pairs $(\xi,\eta)$, quantities of $\xi$ are written $v,\kappa,w,\theta,V$ and those of $\eta$ $\tilde v,\tilde\kappa,\tilde w,\tilde\theta,\tilde V$; $\varpi=|c_\xi c_\eta|w\tilde w$. Since $(ej)^2=-1$ and $\overline{ej}=-ej$, we get $A^0=A'+A''j$ with
$$A'_{kl}=\sum_{\xi,\eta}\varpi\cos(\theta-\tilde\theta)V_k\overline{\tilde V_l},\qquad A''_{kl}=-\sum_{\xi,\eta}\varpi\sin(\theta-\tilde\theta)\,e\,V_k\tilde V_l .$$
Let $\partial_V=\sum_kV_k\partial_{\omega_k}$ (null frame). From $\partial_\omega\Phi=(-\frac{W\cdot W}2,W,1)$ and (3.2),
$$\partial_V\Phi=0,\quad \partial_VY=1,\quad \partial_VW=\frac{v-W}{2Y},\quad \partial_Vy=\frac{y}{2Y},\quad \partial_Ve=\frac1{2y},\quad \sum_k\partial_{\omega_k}V_k=\frac d{2Y}.$$
The first identity is $(\partial_\omega\Phi)\chi=0$. Hence
$$\partial_V\log\tilde w=-\frac{d}{4Y}-\frac{\tilde\kappa}{2}\Big[\frac{y}{2Y}|W-\tilde v|^2+y\frac{(v-W)\cdot\overline{(W-\tilde v)}}{2Y}\Big]=-\frac d{4Y}-\frac{\tilde\kappa y}{4Y}(v-\tilde v)\cdot\overline{(W-\tilde v)} ,$$
and $\partial_V\log w=-\frac d{4Y}$ (case $\eta=\xi$). With $\beta=\frac{\tilde\kappa}2(v-\tilde v)\cdot(W-\tilde v)$ and $y/Y=\bar e$ this gives
$$2\sum_k\partial_{\omega_k}(\varpi V_k)=-\bar e\,\bar\beta\,\varpi .\tag{3.3}$$
Let $p=\kappa(-\frac{|v|^2}2,v,1)$, $\tilde p$ be the gradients of $\theta,\tilde\theta$ in $(X_+,x',X_-)$. Then $\tilde p\cdot V=-\frac{\tilde\kappa}2(|\tilde v|^2-\tilde v\cdot v-\tilde v\cdot W+v\cdot W)=-\beta$, and $p\cdot V=0$; so
$$(p-\tilde p)\cdot V=\beta .\tag{3.4}$$
We check (2.5). *Second equation:* $\overline{\tilde V_l}$ is antiholomorphic, so (3.3) gives $\sum_k2\partial_{\omega_k}A'_{kl}=-\sum\varpi\cos(\theta-\tilde\theta)\bar e\bar\beta\,\overline{\tilde V_l}$, and (3.4) gives the same value for $\sum_k\partial_{X_k}\overline{A''_{kl}}$. *First equation:* by (3.4) and (3.3)
$$\sum_k\partial_{X_k}A'_{kl}=-\sum\varpi\sin(\theta-\tilde\theta)\beta\overline{\tilde V_l},\qquad \sum_k2\partial_{\omega_k}A''_{kl}=-\sum\varpi\sin(\theta-\tilde\theta)\big\{-\bar\beta\tilde V_l+2\partial_V(e\tilde V_l)\big\}.$$
Here $2\partial_V(e\tilde V)=\frac1y\tilde V+\frac1{2y}(0,v-W,-(v-W)\cdot\tilde v)=\frac1{2y}(2,v+\tilde v,-v\cdot\tilde v)$ is symmetric in $(\xi,\eta)$, while $\sin(\theta-\tilde\theta)$ is antisymmetric: this part sums to $0$. What remains is $-\sum\varpi\sin(\theta-\tilde\theta)\big(\beta\overline{\tilde V_l}-\overline{\beta\overline{\tilde V_l}}\big)$, which is purely imaginary. $\square$

*Remark.* $w_\xi$ localizes $v_\xi$ to a ball of radius $\sim(\kappa y)^{-1/2}$ about $W$. The square is taken after summation in $\xi$.

## 4. The Dirichlet problem

**Theorem 3.** Let $\Lambda\subset\mathbb R^m$ be a full lattice, $\mathcal V\subset\mathbb C^m$ a bounded domain with smooth boundary, $\Omega=(\mathbb R^m/\Lambda)\times\mathcal V$ with coordinates $(X,\omega)$. Let $r\in C^\infty(\overline{\mathcal V})$ be real, $r<0$ in $\mathcal V$, $r=0$ and $dr\ne0$ on $\partial\mathcal V$, $H(r)>0$ on $\overline{\mathcal V}$. Let $B_0,g\in C^\infty(\overline\Omega)$ be real with $H(B_0)\ge0$ and $g>\det H(B_0)$ on $\overline\Omega$.

(i) *Comparison.* Let $\mathcal O$ be $\Omega$, or an embedded Euclidean ball with closure in $\Omega$. If $\psi_1,\psi_2\in C^2(\overline{\mathcal O})$, $H(\psi_1),H(\psi_2)>0$ on $\overline{\mathcal O}$, $\det H(\psi_1)\ge\det H(\psi_2)$ in $\mathcal O$ and $\psi_1\le\psi_2$ on $\partial\mathcal O$, then $\psi_1\le\psi_2$ in $\mathcal O$.
(ii) There is exactly one $u\in C^\infty(\overline\Omega)$ with $\det H(B_0+u)=g$, $H(B_0+u)>0$ on $\overline\Omega$, $u=0$ on $\partial\Omega$. Moreover $u\le0$.
(iii) If $\mathcal V,r,B_0,g$ depend smoothly on parameters, then so does $u$, up to the boundary (after a smooth identification of the domains with a fixed one).

(For $m\ge2$ (ii) is also a special case of Ma–Zhu, arXiv:2611.03214, Corollary 1.2, with the subsolution $B_0+br$, $b$ large. This is not used.)

*Proof.* *Fourth slot.* Replace $\Omega$ by $\tilde\Omega=\Omega\times(\mathbb R/\mathbb Z)^m$ with new coordinates $X_k'$, and add $\zeta^3_ki$ to $\hat\zeta_k$. Now $\zeta\mapsto\hat\zeta$ is an isometry of $\mathbb R^{4m}$ onto $\mathbb H^m$; all statements of Section 2 except (2.2), (2.5) keep their form, and for functions independent of $X'$ nothing changes. If $U$ is quaternionic unitary, acting on points $q\in\mathbb H^m=\mathbb R^{4m}$ by $q\mapsto Uq$, its transpose acts on encoded covectors by $U^*$; so $H(\phi\circ U)=U^*(H(\phi)\circ U)U$. We solve the problem on $\tilde\Omega$; by uniqueness the solution does not depend on $X'$.

*(i)* Let $Q_\iota=H(\psi_\iota)$. By (1.4) $\log\det Q_1-\log\det Q_2=\bar A:H(\psi_1-\psi_2)$, $\bar A=\int_0^1(tQ_1+(1-t)Q_2)^{-1}dt>0$. The operator $\phi\mapsto\bar A:H(\phi)=\bar A^{\mathbb R}:D^2\phi$ is uniformly elliptic without zero order term. The maximum principle gives (i), and uniqueness in (ii).

*Continuity method.* Let $g_t=(1-t)\det H(B_0+r)+tg$, $0\le t\le1$; then $g_t>\det H(B_0)$ on the closure, uniformly in $t$. Let $I$ be the set of $t$ for which the problem with right side $g_t$ has a solution $u\in C^\infty$. $0\in I$ ($u=r$). $I$ is open: at a solution, with $\psi=B_0+u$, $Q=H(\psi)$, the linearization of $\log\det H(B_0+\cdot)$ is $L\phi=Q^{-1}:H(\phi)$, elliptic with smooth coefficients and without zero order term, hence an isomorphism from $\{\phi\in C^{k+2,\alpha}:\phi|_{\partial\tilde\Omega}=0\}$ to $C^{k,\alpha}$ for every $k\ge0$ (Schauder theory). Apply the implicit function theorem with $k=0$; a $C^{2,\alpha}$ solution with $H(\psi)>0$ is smooth up to the boundary by Schauder theory. $I$ is closed if the $C^{2,\alpha}$ norms of the solutions are bounded uniformly in $t\in I$ (the eigenvalues of $Q$ are then bounded, and their product is $g_t\ge c$; limits are smooth by Schauder theory). Below $C,c$ do not depend on $t$. Let $\Sigma_Q=\mathrm{tr}\,Q^{-1}$. Since $\det Q=g_t\le C$, $\Sigma_Q\ge c$; since $H(r)\ge c$, $Lr\ge c\,\Sigma_Q$.

(a) *Barriers.* Choose $0<b'<1<b$ with $\det H(B_0+b'r)<g_t<\det H(B_0+br)$ for all $t$. By (i), $br\le u\le b'r\le0$. So near $\partial\tilde\Omega$ $u=\rho r$, $\rho$ smooth, and $b'\le\rho\le b$, $\nabla u=\rho\nabla r$ on $\partial\tilde\Omega$.

(b) *Gradient.* For a constant unit vector field $e$, $L(\partial_e\psi)=\partial_e\log g_t$, so $L(\pm\partial_e\psi+Cr)\ge0$ for large $C$, and $\pm\partial_e\psi+Cr$ has its maximum on the boundary, where it is bounded by (a).

(c) *Second derivatives, reduction to the boundary.* By concavity of $\log\det$, $L(\partial_e^2\psi)\ge\partial_e^2\log g_t\ge-C$. So $\partial_e^2\psi+Cr$ has its maximum on the boundary. If $|D^2\psi|\le C$ on $\partial\tilde\Omega$, all $\partial_e^2\psi$ are bounded above in $\tilde\Omega$, and since $\Delta\psi=\mathrm{tr}\,Q>0$ they are bounded below.

(d) *Second derivatives on the boundary.* Put the origin of a flat chart at a boundary point; $\mathbf n$ is the outward unit normal there, $\nu=\hat{\mathbf n}$; $e$, $\mathbf t$ are real unit tangent vectors.
 *Tangential:* $u=\rho r$ gives $D^2u(e,\mathbf t)=\rho D^2r(e,\mathbf t)$.
 *Mixed:* let $v$ be the tangential part of the vector $D^2r(e,\cdot)/|\nabla r|$ at $0$. Since $\mathrm{Re}(\nu^*\hat v)=0$, the matrix $M=\hat v\nu^*-\nu\hat v^*-\nu(\nu^*\hat v)\nu^*$ satisfies $M^*=-M$, $M\nu=\hat v$. Let $\mathcal X$ be the vector field with (encoded) value $\hat e+Mq$ at $q$. Its flow consists of maps $q\mapsto Uq+b$ with $U$ quaternionic unitary; differentiating $\log\det H(\psi\circ\mathrm{flow})=\log g_t\circ\mathrm{flow}$ gives $L(\mathcal X\psi)=\mathcal X\log g_t$. Also $\mathcal Xr(0)=0$ and $\partial_{\mathbf t}(\mathcal Xr)(0)=D^2r(e,\mathbf t)+|\nabla r|\mathrm{Re}(\nu^*M\hat{\mathbf t})=D^2r(e,\mathbf t)-|\nabla r|\,v\cdot\mathbf t=0$. Hence on $\partial\tilde\Omega$ near $0$ $|\mathcal Xu|=|\rho\,\mathcal Xr|\le C|q|^2$, and $|L(\mathcal Xu)|=|\mathcal X\log g_t-L(\mathcal XB_0)|\le C\Sigma_Q$. In $\tilde\Omega\cap\{|q|<\delta\}$ compare with $C_1|q|^2-C_2r$: here $H(|q|^2)=8I$, so $L(C_1|q|^2-C_2r)\le(8C_1-cC_2)\Sigma_Q$. Choose first $C_1$ with $C_1|q|^2\ge|\mathcal Xu|$ on $\partial\tilde\Omega\cap\{|q|\le\delta\}$ and on $\{|q|=\delta\}$ (use (b)), then $C_2$ with $L(C_1|q|^2-C_2r\pm\mathcal Xu)\le0$. By the maximum principle $|\mathcal Xu|\le C_1|q|^2-C_2r$, with equality at $0$, so $|\partial_{\mathbf n}(\mathcal Xu)(0)|\le C$. But $\partial_{\mathbf n}(\mathcal Xu)(0)=D^2u(\mathbf n,e)+\nabla u(0)\cdot v=D^2u(\mathbf n,e)$, because $\nabla u(0)$ is normal.
 *Normal:* by (2.6) $Q|_{\nu^\perp}=(H(B_0)+\rho H(r))|_{\nu^\perp}\ge b'c$. In an orthonormal basis beginning with $\nu$, $Q=\begin{pmatrix}\partial^2_{\mathbf n}\psi+O(1)&c^*\\c&D\end{pmatrix}$ with $c,D$ bounded and $D\ge b'c$; (1.2) gives $g_t=(\partial_{\mathbf n}^2\psi+O(1)-c^*D^{-1}c)\det D$, so $\partial^2_{\mathbf n}\psi$ is bounded. (For $m=1$ the equation $Q=g_t$ gives this at once.)

(e) *$C^{2,\alpha}$.* By (c), (d) $D^2\psi$ takes values in a compact convex set $\mathcal C=\{S:\ c\le\mathcal H(S)\le C,\ |S|\le C\}$ of real symmetric matrices, independent of $t$. The function $F(S)=\log\det\mathcal H(S)$ is smooth and concave on the convex open set $\{\mathcal H(S)>0\}$, and for $S_0\in\mathcal C$, $P\ge0$ we have $DF(S_0)[P]=\mathcal H(S_0)^{-1}:\mathcal H(P)\in[C^{-1}\mathrm{tr}P,\ c^{-1}\mathrm{tr}P]$, because $\mathcal H(P)\ge0$ and $\mathrm{tr}\,\mathcal H(P)=\mathrm{tr}P$. Put $\bar F(S)=\min_{S_0\in\mathcal C}\big(F(S_0)+DF(S_0)[S-S_0]\big)$. $\bar F$ is concave and uniformly elliptic on all real symmetric matrices, and $\bar F=F$ on $\mathcal C$. So $\psi$, which is smooth up to the boundary, solves $\bar F(D^2\psi)=\log g_t$, $\psi=B_0$ on $\partial\tilde\Omega$. The interior Evans–Krylov estimate and Krylov's boundary estimate, in local form in a finite cover of $\tilde\Omega$ by flat charts, give the $C^{2,\alpha}$ bound ([SS, Theorems 1.2 and 1.4(b)]; for $F$ itself see [GT, Theorems 17.14, 17.26′], whose hypotheses are ellipticity and concavity on the range of $D^2\psi$). This proves (ii).

(iii) follows from the implicit function theorem and the isomorphism property of $L$, for each $k$ separately (smoothness in the parameters is a local property). $\square$

## 5. The fibres

Let $0<h<1$, $K\ge1$, $a=Kh$, $z=(T,\tau)\in\mathbb R\times\mathbb C$, $s=|\tau|\in(a,10)$. Put $Q=\Phi/a$, $F=(10W,10Q)\in\mathbb C^n$, $r=|F|^2-1$, and let $\Omega_z$ be the set of $(X,P,Z)\in\mathbb T\times\mathbb C^d\times\mathbb C$ with $Y\ne0$, $r<0$. Since $S=Y-\sqrt2\tau$, $\Phi=Y(1+\frac12W\cdot W)-\sqrt2\tau$, so
$$Y=\frac{\sqrt2\,\tau+aQ}{1+\frac12W\cdot W},\qquad P=YW,\qquad Z=\sqrt2\,Y-\tau .\tag{5.1}$$
Hence for fixed $\tau$ the map $(P,Z)\mapsto(W,Q)$ is biholomorphic from $\{r<0\}$ onto the ball $|F|<1$, up to the boundary, and $1.3\,s\le y\le1.6\,s$ on $\overline\Omega_z$ (as $|aQ|\le s/10$, $|W\cdot W|\le1/100$). $G,H$ denote gradient and Hessian in all $3(n+1)$ variables, $G_f,H_f$ those in the fibre variables $(X,P,Z)$; $H_f(\phi)$ is the block of $H(\phi)$ without the index $T$. Let $d\zeta=dX\,dP\,dZ$ (Lebesgue measure).

**Lemma 4.** On $\overline\Omega_z$, with constants depending only on $n$:
(a) $H_f(r)\ge cs^{-2}I$ and $G_f(r)G_f(r)^*\le H_f(r)$;
(b) $dP\,dZ=\Big|\dfrac{\sqrt2\,aY^d}{1+W\cdot W/2}\Big|^2dW\,dQ\approx a^2s^{2d}\,dW\,dQ$ and $\det H_f(r)\le Ca^{-2}s^{-2d}$;
(c) $H_f(|\Phi|^2)$ has rank one, with positive eigenvalue in $[c,C]$; $|G(|W|^2)|\le C/s$;
(d) $H(r)$, of size $n+1$, has kernel $k_0\mathbb H$ with some $k_0\in\mathbb C^{n+1}$, and $k_0^*G(r)=0$, $(\partial_\omega\Phi)k_0=0$.

*Proof.* Let $J$ be the $n\times(n+1)$ Jacobian of $F$ in $(\tau,P,Z)$ and $J_f$ its $(P,Z)$ block. By (2.2) $H(r)=4J^*J$, $G(r)=2J^*Fj$, and the same with $J_f$. By (5.1) the derivatives of $(P,Z)$ in $W$ are $O(s)$ and in $Q$ are $O(a)$; so $|J_f^{-1}|\le Cs$, $H_f(r)=4J_f^*J_f\ge cs^{-2}$, and $G_fG_f^*=4J_f^*FF^*J_f\le4J_f^*J_f$. (b): $dP_k=Y\,dW_k+W_k\,dY$, $dZ=\sqrt2\,dY$, so $dP_1\wedge\dots\wedge dP_d\wedge dZ=\sqrt2\,Y^d\,dW_1\wedge\dots\wedge dW_d\wedge dY$, and $dY=a(1+\frac12W\cdot W)^{-1}dQ$ modulo $dW$; $\det H_f(r)=4^n|\det J_f|^2$. (c): let $\partial_f\Phi=(\partial_P\Phi,\partial_Z\Phi)=(W,(1-\frac12W\cdot W)/\sqrt2)$; then $H_f(|\Phi|^2)=4(\partial_f\Phi)^*\partial_f\Phi$; first derivatives of $W=P/Y$ are $O(1/s)$. (d): let $k_0$ be the derivative of $(\tau,P,Z)$ in $\tau$ at fixed $(W,Q)$. $Jk_0=0$, $J$ has rank $n$, and $J$ acts on $\mathbb H^{n+1}=\mathbb C^{n+1}\oplus\mathbb C^{n+1}j$ componentwise, so $\ker J=k_0\mathbb H$; $k_0^*G(r)=2(Jk_0)^*Fj=0$; $\partial_\omega\Phi$ is a multiple of the last row of $J$. $\square$

## 6. The energy

Fix $0<c_1<c_2$. Let $f\ne0$ be a trigonometric polynomial on $\mathbb T$ whose frequencies satisfy $c_1\le h|\xi|\le c_2$ and $|v_\xi|\le\gamma\le\frac1{80}$ (a cap around the $x_n$ axis), and $g_T=U(T)f$. Let $\mathcal K_\ell$ be the periodization of $c_n\ell^{-n}(1+|X/\ell|^2)^{-n-2}$, normalized by $\int_{\mathbb T}\mathcal K_\ell=1$. Let $\vartheta\in C_c^\infty(\mathbb C)$, $0\le\vartheta\le1$, $\vartheta=1$ on $|Q|\le\frac1{100}$, $\vartheta=0$ on $|Q|\ge\frac1{20}$. With $A^0$ from (3.2) for the wave $g_T$ and constants $\epsilon,\lambda>0$ to be chosen in Section 7 put
$$A_w=\vartheta(Q)\,(\mathcal K_h*_XA^0),\qquad A=A_w+\epsilon\,C(H(r)),\qquad \mu=A_{TT},\qquad B_0=\lambda|\Phi|^2 .$$

**(6.1)** *$A\ge0$ is conserved; $\mu>0$; $A:H(B_0)=0$; $A_w(\partial_\omega\Phi)^*=0$; $C(H(r))G(r)=0$.* *Proof.* By Lemma 2 $\mathcal K_h*A^0\ge0$ is conserved and is annihilated by $\partial_\omega\Phi$, which does not depend on $X$. By (2.2) $G(\vartheta(Q))=(\partial_\omega\Phi)^*q$ with $q\in\mathbb H$, so (2.4) applies. $C(H(r))\ge0$ is conserved by Lemma 1. $H(r)\ge0$ is singular, so by (1.4) $C(H(r))H(r)=0$ and $C(H(r))=c\,k_0k_0^*$, $c\ge0$. Lemma 4(d) gives $C(H(r))G(r)=0$ and $C(H(r)):H(|\Phi|^2)=4c|(\partial_\omega\Phi)k_0|^2=0$. Finally $C(H(r))_{TT}=\det H_f(r)>0$ by (1.4).

Apply Theorem 3 on $\Omega_z$ ($m=n$; $H_f(r)>0$; $H_f(B_0)\ge0$ has rank one, so $\det H_f(B_0)=0<\lambda\mu$ because $n\ge2$). We get a unique $u$, smooth in all variables $(z,\zeta)$ up to $r=0$ (use the coordinates $(X,W,Q)$), with
$$\det H_f(B_0+u)=\lambda\mu,\quad H_f(B_0+u)>0\ \text{ on }\overline\Omega_z,\quad u=0\ \text{ on }\partial\Omega_z,\quad u\le0.\tag{6.2}$$
Let $D_t=H_f(B_0+tu)=(1-t)H_f(B_0)+tD_1$ for $0\le t\le1$, and
$$\mathcal F(z)=\mathcal E_0(z)+\mathcal E_1(z),\qquad \mathcal E_0=\int_{\Omega_z}(-u)\mu\,d\zeta,\qquad \mathcal E_1=\frac1\lambda\int_{\Omega_z}u\int_0^1\det D_t\,dt\,d\zeta .\tag{6.3}$$

**Proposition 5.** (a) $\frac{n-1}{n+1}\mathcal E_0\le\mathcal F\le\mathcal E_0$. (b) $\mathcal F$ is smooth and, with $\Delta_z=\partial_T^2+\Delta_\tau$ (the Laplacian of $\mathbb R^3$) and $\rho=u/r\ge0$ on $\{r=0\}$,
$$\Delta_z\mathcal F\le\int\rho\;G(r)^*A_wG(r)\,\delta(r)\,d\zeta,\qquad \delta(r)d\zeta=dS_f/|\nabla_fr|\ \text{ on }\partial\Omega_z .$$
($G(r)$ is the full gradient.)

*Proof.* (a) By (1.5) $\det D_t=t^n\lambda\mu+(1-t)t^{n-1}C(D_1):H_f(B_0)$. Put $I=\int(-u)C(D_1):H_f(B_0)d\zeta\ge0$. Integrating in $t$, $\mathcal F=\frac n{n+1}\mathcal E_0-\frac{I}{\lambda n(n+1)}$. Moreover $C(D_1):D_1=n\lambda\mu$, and $C(D_1)$ is conserved in the fibre variables (Lemma 1), so
$$n\lambda\mathcal E_0-I=\int(-u)\,C(D_1):H_f(u)\,d\zeta=\int G_f(u)^*C(D_1)G_f(u)\,d\zeta\ge0 .$$
Hence $0\le I\le n\lambda\mathcal E_0$, and (a) follows.

(b) Let $\Omega=\{(z,\zeta):T\in\mathbb R,\ a<|\tau|<10,\ \zeta\in\Omega_z\}$ and let $\eta=\eta(z)\ge0$, $\eta\in C_c^\infty(\{a<|\tau|<10\})$. $H(\eta)=(\Delta_z\eta)e_Te_T^*$. Let $M$ be a conserved field, smooth up to $\{r=0\}$. On $\{r=0\}$ we have $u=0$, $G(u)=\rho G(r)$, and $dS/|\nabla r|=\delta(r)\,dz\,d\zeta$ (coarea formula). So (2.3) gives
$$\int_\Omega uM_{TT}\Delta_z\eta=\int_\Omega\eta\,M:H(u)-\int\eta\,\rho\,G(r)^*MG(r)\,\delta(r)\,dz\,d\zeta .\tag{6.4}$$
*First, $M=A$.* Write $H(B_0+u)=\begin{pmatrix}\ell&c^*\\c&D_1\end{pmatrix}$ and $\sigma_0=\ell-c^*D_1^{-1}c$. By (6.1), (1.2) and $A\ge0$,
$$A:H(u)=A:H(B_0+u)\ge\sigma_0A_{TT}=\sigma_0\mu,\qquad \det H(B_0+u)=\sigma_0\det D_1=\lambda\mu\sigma_0 .$$
So $A:H(u)\ge\lambda^{-1}\det H(B_0+u)$. As $C(H(r))G(r)=0$, (6.4) gives
$$\int\mathcal E_0\Delta_z\eta\,dz\le-\frac1\lambda\int_\Omega\eta\det H(B_0+u)+\int\eta\,\rho\,G(r)^*A_wG(r)\,\delta(r)\,dz\,d\zeta .$$
*Second, $M_t=C(H(B_0+tu))$*, conserved by Lemma 1. By (1.4) $(M_t)_{TT}=\det D_t$ and $M_t:H(u)=\frac d{dt}\det H(B_0+tu)$. The wall term is zero: for $\nu=G(r)/|G(r)|$, (1.4) and (2.6) give
$$\nu^*M_t\nu=\det\big(H(B_0+tu)|_{\nu^\perp}\big)=\det\big((H(B_0)+t\rho H(r))|_{\nu^\perp}\big)=0,$$
because $k_0\in\nu^\perp$ is a null vector of $H(r)$ and of $H(B_0)=4\lambda(\partial_\omega\Phi)^*\partial_\omega\Phi$ (Lemma 4(d)). Integrate (6.4) over $t\in[0,1]$, divide by $\lambda$, and use $\det H(B_0)=0$ (rank one, size $n+1$):
$$\int\mathcal E_1\Delta_z\eta\,dz=\frac1\lambda\int_\Omega\eta\,\det H(B_0+u) .$$
Add the two formulas: the determinant cancels. In the coordinates $(X,W,Q)$ the domain is fixed, so $\mathcal F$ and the wall integral are smooth in $z$, and the inequality holds pointwise. $\square$

## 7. Estimates on one fibre

**Proposition 6.** There are $\gamma\in(0,\frac1{80}]$, $K\ge1$, $h_0\in(0,1)$, $C,c>0$, depending only on $n,c_1,c_2$, such that for $0<h\le h_0$ and every $f$ as in Section 6 the constants $\epsilon,\lambda$ can be chosen so that for $|T|\le10$
$$\mathcal F(T,\tau)\le Ca^2\|g_T\|_{L^{p_c}(\mathbb T)}^{p_c}\ \ (|\tau|=4a),\qquad \mathcal F(T,\tau)\ge ca^2\|g_T\|_{L^{p_c}(\mathbb T)}^{p_c}\ \ (|\tau|=2a),\tag{7.1}$$
$$\Delta_z\mathcal F\le V(|\tau|)\,\mathcal F,\quad V(s)=Cs^{-2}e^{-cs/h}\qquad(2a\le|\tau|\le9.5).\tag{7.2}$$

*Proof.* Let $2a\le s\le9.5$, $\sigma=s/h\ge2K\ge2$. $C,c$ depend only on $n,c_1,c_2$; $C_\gamma,c_\gamma$ also on $\gamma$; $m\ge0$ is an exponent depending only on $n$; all may change from line to line.

*Step 1 (kernels).* (α) If $\mathsf m\in C_c^\infty(\mathbb R^n)$ is supported in $|\eta|\le2c_2$ and $|\partial^\alpha\mathsf m|\le B$ for $|\alpha|\le2n+4$, then $|\mathsf m(hD)G|^2\le CB^2\,\mathcal K_h*|G|^2$ for functions $G$ on $\mathbb T$. Indeed the kernel on $\mathbb R^n$ is $\le CBh^{-n}(1+|X/h|^2)^{-n-2}$ (integrate by parts with $(1-\Delta_\eta)^{n+2}$); periodize and use Cauchy–Schwarz. (β) $\mathcal K_h*\mathcal K_h\le C\mathcal K_h$; $\mathcal K_h\le(\ell/h)^n\mathcal K_\ell$ for $\ell\ge h$; $\mathcal K_h(X+X')\le C\mathcal K_h(X)$ for $|X'|\le h$; $|\nabla^q\mathcal K_\ell|\le C\ell^{-q}\mathcal K_\ell$, $q=1,2$. These are checked before periodization (for the first one: $|Y|\ge|X|/2$ or $|X-Y|\ge|X|/2$).

*Step 2 (size of $A_w$).* Let $D\ge1$ be a constant depending only on $n$. It is fixed in Step 4 in terms of the constants in (7.3) and Lemma 4(a), which do not depend on $D$; the constants in (7.4) and later may depend on it. Put $P_*=(\mathcal K_{Ds}*|g_T|^2)^{1/d}$, a positive function of $X$. By (β), and by Young's inequality with exponent $\frac{d+1}d=\frac{p_c}2$,
$$|\nabla_XP_*|\le\frac C{Ds}P_*,\qquad |D_X^2P_*|\le\frac C{(Ds)^2}P_*,\qquad \int_{\mathbb T}P_*^{d+1}dX\le\|g_T\|_{p_c}^{p_c}.\tag{7.3}$$
*Claim:*
$$\|A_w\|\le Cs^{-2d}\sigma^mP_*^d\ \text{ on }\overline\Omega_z,\qquad \|A_w\|\le Cs^{-2d}\sigma^me^{-c_0\sigma}P_*^d\ \text{ on }\{r=0\},\tag{7.4}$$
with $c_0>0$ depending only on $n,c_1,c_2$. By Lemma 2 $\|A^0\|=|\chi|^2$ is a sum of squares $|\mathsf m(hD)g_T|^2$, where, with $\eta=h\xi$, $\bar\kappa=h\kappa_\xi$ and $v=v_\xi$ (smooth functions of $\eta$ alone),
$$\mathsf m(\eta)=\phi_0(\eta)\cdot\{\mathrm{Re}V_k\text{ or }\mathrm{Im}V_k\}\cdot\Big(\frac{\bar\kappa}{hy}\Big)^{d/2}e^{-\Psi},\qquad \Psi=\frac{\bar\kappa}2\,\frac yh\,|W-v|^2,$$
and $\phi_0$ is a fixed cutoff, $\phi_0=1$ on $\{c_1\le|\eta|\le c_2,|v|\le\frac1{80}\}$, supported in $\{\frac{c_1}2\le|\eta|\le2c_2,|v|\le\frac1{30}\}$. As $y\approx s$, every derivative costs at most $C\sigma$, so $|\partial^\alpha\mathsf m|\le C(hs)^{-d/2}\sigma^me^{-\inf\Psi}$, the infimum over $\mathrm{supp}\,\phi_0$. By (α), (β) and $(hs)^{-d}=s^{-2d}\sigma^d$, $\|A_w\|\le C(hs)^{-d}\sigma^me^{-2\inf\Psi}\,\mathcal K_h*\mathcal K_h*|g_T|^2\le Cs^{-2d}\sigma^me^{-2\inf\Psi}P_*^d$. On $\{r=0\}$, where $\vartheta(Q)\ne0$, $|Q|\le\frac1{20}$, so $|W|^2\ge\frac1{100}-\frac1{400}$, $|W|>0.086$, $|W-v|>0.05$ on $\mathrm{supp}\,\phi_0$, and $\Psi\ge c\sigma$. This proves (7.4).

*Step 3 (choice of $\epsilon,\lambda$).* On the compact set of all closed fibres over $|T|\le10$, $2a\le|\tau|\le9.5$ the function $P_*$ has a positive minimum. By Lemma 4(b) we can choose $\epsilon>0$ so small that $\epsilon\det H_f(r)\le s^{-2d}P_*^d$ there; then
$$\mu\le Cs^{-2d}\sigma^mP_*^d .\tag{7.5}$$
Then choose $\lambda$ so large that $\mu\le\lambda^d$ on this compact set. No constant below depends on $\epsilon$ or $\lambda$.

*Step 4 (upper bound for $-u$).* By (2.1), (2.2), Lemma 4(a) and (7.3), for a unit vector $\mathbf e\in\mathbb H^n$, with $R=\mathbf e^*H_f(r)\mathbf e\ge cs^{-2}$ and $|r|\le1$,
$$\mathbf e^*H_f(rP_*)\mathbf e\ \ge\ P_*R-2R^{1/2}\frac{C}{Ds}P_*-\frac C{(Ds)^2}P_*\ \ge\ \Big(1-\frac CD\Big)P_*R .$$
Fix $D$ with $1-C/D\ge\frac12$. For $u_*=C_1\sigma^{m_1}rP_*$ we get $H_f(B_0+u_*)\ge H_f(B_0)+\alpha I$, $\alpha=cC_1\sigma^{m_1}s^{-2}P_*$, and by (1.5), Lemma 4(c) and (7.5)
$$\det H_f(B_0+u_*)\ge c\lambda\alpha^d\ge\lambda\mu ,$$
if $C_1,m_1$ are large (depending only on $n,c_1,c_2$). Since $u_*=u=0$ on $\partial\Omega_z$, Theorem 3(i) gives $u_*\le u\le0$, i.e.
$$0\le-u\le C\sigma^m|r|P_*,\qquad 0\le\rho\le C\sigma^mP_* .\tag{7.6}$$

*Step 5 (upper bounds).* By Proposition 5(a), (7.6), (7.5), Lemma 4(b), (7.3):
$$\mathcal F\le\int(-u)\mu\,d\zeta\le C\sigma^ms^{-2d}\,a^2s^{2d}\int P_*^{d+1}dX\le C\sigma^ma^2\|g_T\|_{p_c}^{p_c}.\tag{7.7}$$
For the flux note that $G(100|Q|^2)=(\partial_\omega\Phi)^*q$ is annihilated by $A_w$, so by Lemma 4(c) $G(r)^*A_wG(r)\le Cs^{-2}\|A_w\|$; also $\int\delta(r)\,dP\,dZ\le Ca^2s^{2d}\int\delta(|F|^2-1)\,dW\,dQ\le Ca^2s^{2d}$. With Proposition 5(b), (7.4) on $\{r=0\}$, (7.6), (7.3):
$$\Delta_z\mathcal F\le C a^2s^{-2}\sigma^me^{-c_0\sigma}\|g_T\|_{p_c}^{p_c}.\tag{7.8}$$

*Step 6 (lower bound).* Let $(X_0,P_0,Z_0)$ be a point with $|W|\le\gamma$, $|Q|\le\frac1{400}$ and let $\mathcal B$ be the ball of radius $h$ about it in the $3n$ real variables $(X,P,Z)$. On $\overline{\mathcal B}$ we have $|Y|\ge1.3s-h\ge\frac12s$; hence $W=P/Y$ varies there by at most $Ch/s\le C/K$, and $Q=\Phi/a$ by at most $Ch/a=C/K$. So if $K\ge K_0(\gamma)$, then $|W|\le2\gamma$ and $|Q|\le\frac1{100}$ on $\overline{\mathcal B}$; $\overline{\mathcal B}\subset\Omega_z$ and $\vartheta(Q)=1$ there. *Claim:*
$$\mu\ \ge\ \mathsf q:=c_\gamma(hs)^{-d}\sigma^{-m}e^{-C\gamma^2\sigma}|g_T(X_0)|^2\quad\text{on }\mathcal B .\tag{7.9}$$
Fix $(P,Z)$ such that $(X,P,Z)\in\mathcal B$ for some $X$. By Lemma 2 $\mu\ge\mathcal K_h*|S^0_Tg_T|^2$, where $S_T^0$ has symbol $\frac{1+\frac12v\cdot\mathrm{Re}W}{\sqrt2}(\bar\kappa/hy)^{d/2}e^{-\Psi}$. On $|v|\le2\gamma$ we have $\Psi\le C\gamma^2\sigma$. Multiply the reciprocal of this symbol by a cutoff equal to $1$ on the frequencies of $g_T$ and supported in $\{\frac{c_1}2\le|\eta|\le2c_2,|v|\le2\gamma\}$: the derivatives up to order $2n+4$ are $\le C_\gamma(hs)^{d/2}\sigma^me^{C\gamma^2\sigma}$, with $C$ in the exponent independent of $\gamma$. This multiplier maps $S^0_Tg_T$ to $g_T$, so (α) and the third property in (β) give, for $|X-X_0|\le h$, $|g_T(X_0)|^2\le C_\gamma(hs)^d\sigma^me^{C\gamma^2\sigma}(\mathcal K_h*|S_T^0g_T|^2)(X)$. This is (7.9).
Let $\mathsf q>0$, let $l$ be the distance to the centre, and $u_b=\delta_0\mathsf q^{1/d}(l^2-h^2)$. Three slots give $H_f(l^2)=6I$. With $\alpha=6\delta_0\mathsf q^{1/d}$, (1.5) gives $\det H_f(B_0+u_b)\le(C\lambda+\alpha)\alpha^d\le\lambda\mathsf q\le\lambda\mu$ on $\mathcal B$ for a small $\delta_0=\delta_0(n)$, since $\mathsf q^{1/d}\le\mu^{1/d}\le\lambda$. On $\partial\mathcal B$ $u\le0=u_b$. By Theorem 3(i) $u\le u_b$ in $\mathcal B$. At the centre
$$(-u)\mu\ge\delta_0h^2\mathsf q^{1+1/d}=\delta_0h^2\mathsf q^{n/d},\qquad \mathsf q^{n/d}=c_\gamma(hs)^{-n}\sigma^{-m}e^{-C\gamma^2\sigma}|g_T(X_0)|^{p_c},$$
which is trivial if $\mathsf q=0$. Integrate over all such centres; the volume in $(P,Z)$ is $\ge c_\gamma a^2s^{2d}$ by Lemma 4(b), and $h^2s^{2d}(hs)^{-n}=\sigma^{n-2}\ge1$. With Proposition 5(a):
$$\mathcal F\ge\frac{n-1}{n+1}\mathcal E_0\ge c_\gamma\,a^2\sigma^{-m}e^{-C_2\gamma^2\sigma}\|g_T\|_{p_c}^{p_c},\qquad C_2=C_2(n,c_1,c_2).\tag{7.10}$$

*Step 7 (parameters).* Choose $\gamma$ with $C_2\gamma^2\le c_0/2$, then $K\ge K_0(\gamma)$, then $h_0$ with $8Kh_0\le1$. From (7.8) and (7.10), $\Delta_z\mathcal F\le C_\gamma s^{-2}\sigma^{2m}e^{-c_0\sigma/2}\mathcal F$, which is (7.2). For $|\tau|=4a$, $2a$ we have $\sigma=4K$, $2K$, fixed numbers; (7.7) and (7.10) give (7.1). $\square$

## 8. Superharmonic functions near a line in $\mathbb R^3$

**Lemma 7.** Let $0<b\le\frac14$, $M\ge1$, let $V:[b,9.5]\to[0,\infty)$ be continuous, $\int_b^9s\log(s/b)V(s)ds\le M$, $V\le\frac1{20}$ on $[\frac12,9.5]$. Let $E\ge0$ be $C^2$ near $\{|T|\le10,\ b\le|\tau|\le9.5\}\subset\mathbb R\times\mathbb C$ with $\Delta E\le V(|\tau|)E$, and let $\bar E(T,s)$ be the mean of $E(T,\cdot)$ over the circle $|\tau|=s$. Then
$$\bar E(0,2b)\ \ge\ c(M)\Big(\log\frac1b\Big)^{-2}\int_1^2\bar E(T,b)\,dT .$$

*Proof.* $\bar E(T,|\tau|)$ satisfies the same inequality.

*Radial solutions.* Let $S\in\{5,9\}$, $0<k\le2$, and let $\mathsf u''+\mathsf u'/s=(V+k^2)\mathsf u$ on $[b,S]$ with $(\mathsf u(b),\mathsf u(S))=(0,1)$ or $(1,0)$. Then $\mathsf u\ge c(M)\ell$, where $\ell$ is affine in $\log s$ with the same boundary values. Indeed in $x=\log(s/b)\in[0,A]$, $A=\log(S/b)$, the equation is $\mathsf u_{xx}=q\,\mathsf u$ with $q=s^2(V+k^2)\ge0$. Let $\psi_{xx}=q\psi$, $\psi(0)=0$, $\psi_x(0)=1$. Then $\psi(x)\ge x$ and
$$\frac{\psi(x)}x=1+\int_0^x\frac{z(x-z)}xq(z)\frac{\psi(z)}zdz,\qquad \frac{z(x-z)}x\le\min(z,A-z).$$
By Gronwall $\psi(A)/A\le\exp\int_0^A\min(z,A-z)q\,dz\le\exp\big(M+k^2S^2\int_0^\infty te^{-2t}dt\big)$. So $\mathsf u=\psi/\psi(A)\ge c(M)x/A$ in the first case; the second follows by the reflection $x\mapsto A-x$, since the bound is symmetric.

*Outwards.* Let $m(s)=\int_0^3\sin(\frac{\pi T}3)\bar E(T,s)dT$. Two integrations by parts give $\int_0^3\sin(\frac{\pi T}3)\partial_T^2\bar E\,dT=-\frac{\pi^2}9m+\frac\pi3(\bar E(0,s)+\bar E(3,s))$, so $m''+m'/s\le(V+\frac{\pi^2}9)m$. As $m(9)\ge0$, the maximum principle gives $m\ge m(b)\mathsf u$ on $[b,9]$ with the radial solution for $S=9$, $k=\frac\pi3$, values $(1,0)$. Hence $m(s)\ge c(M)m(b)/\log\frac1b$ for $4.5\le s\le5.5$.

*At radius $5$.* Let $|T|\le1$, $|\tau|=5$. On the ball $\mathbf B\subset\mathbb R^4$ of radius $4.5$ about $(T,\tau,0)$ the function $\bar E(T',|\tau'|)\cos(\frac{3}{10}v)$ is defined, nonnegative, and superharmonic, because its Laplacian is $\le(V-0.09)\bar E\cos(\frac3{10}v)\le0$ (note $\frac12\le|\tau'|\le9.5$, $|\frac3{10}v|\le1.35<\frac\pi2$). $\mathbf B$ contains all $(T',\tau',v)$ with $0\le T'\le3$, $|\tau'-\tau|\le1$, $|v|\le1$, since $16+1+1<4.5^2$. The mean value inequality gives
$$\bar E(T,5)\ge c\int_0^3\int_{|\tau'-\tau|\le1}\bar E(T',|\tau'|)d\tau'dT'\ge c\int_{4.5}^{5.5}m(s)ds\ge c(M)\frac{m(b)}{\log\frac1b}\qquad(|T|\le1).$$

*Inwards.* Let $\mathsf u$ be the radial solution for $S=5$, $k=\frac\pi2$, values $(0,1)$. The function $E_1=c(M)\frac{m(b)}{\log(1/b)}\cos(\frac{\pi T}2)\mathsf u(|\tau|)$ satisfies $\Delta E_1=VE_1$ in $\{|T|<1,\ b<|\tau|<5\}$ and $E_1\le\bar E$ on the boundary. By the maximum principle for $\Delta-V$, $\bar E\ge E_1$; at $T=0$, $|\tau|=2b$ this is $\bar E(0,2b)\ge c(M)\frac{m(b)}{\log(1/b)}\cdot\frac{\log2}{\log(5/b)}$. Finally $m(b)\ge\frac{\sqrt3}2\int_1^2\bar E(T,b)dT$. $\square$

## 9. Proof of Theorem B

*One cap, torus.* Let $f$ be as in Section 6 with $\gamma,K,h_0$ from Proposition 6. We may decrease $h_0$ (depending on $n,c_1,c_2$) so that $V\le\frac1{20}$ on $[\frac12,9.5]$. Put $b=2a=2Kh$. The substitution $s=bt$ gives $\int_b^9s\log(s/b)V(s)ds\le M:=\max\{1,C\int_1^\infty\frac{\log t}te^{-2cKt}dt\}$, which does not depend on $h$. By Proposition 5(a) $\mathcal F\ge0$. Lemma 7 with $E=\mathcal F$, together with (7.1) at $T=0,|\tau|=4a=2b$ and at $1\le T\le2,|\tau|=2a=b$, yields after division by $a^2$
$$\int_1^2\|U(T)f\|_{L^{p_c}(\mathbb T)}^{p_c}dT\le C\Big(\log\frac2h\Big)^2\|f\|_{L^{p_c}(\mathbb T)}^{p_c}\qquad(0<h\le1).\tag{9.1}$$
(For $h_0<h\le1$ only finitely many frequencies occur and (9.1) is trivial.) The constants do not depend on the frame.

*All directions.* For a frame with last vector $\mathbf e$ the condition $|v_\xi|\le\gamma$ holds if the angle between $\xi$ and $\mathbf e$ is at most $\gamma$, since $|v_\xi|=\sqrt2\tan(\frac12\angle(\xi,\mathbf e))$. Let $\varphi\in C_c^\infty(\mathbb R^n\setminus0)$ and choose $c_1,c_2$ with $\mathrm{supp}\,\varphi\subset\{c_1\le|\eta|\le c_2\}$. Write $\varphi=\sum_\nu\varphi_\nu$, a finite smooth decomposition subordinate to such caps. $\varphi_\nu(hD)$ is bounded on $L^{p_c}(\mathbb T)$ uniformly in $h$ (periodized kernel). Hence for every $f\in L^{p_c}(\mathbb T)$
$$\|U(T)\varphi(hD)f\|_{L^{p_c}([1,2]\times\mathbb T)}\le C\big(\log\tfrac2h\big)^{2/p_c}\|f\|_{L^{p_c}(\mathbb T)}.\tag{9.2}$$

*From $\mathbb T$ to $\mathbb R^n$.* The kernel of $U(T)\varphi(hD)$ on $\mathbb R^n$ is $k_T(X)=(2\pi h)^{-n}\int e^{i(X\cdot\eta-T|\eta|)/h}\varphi(\eta)d\eta$. For $1\le T\le2$, $|X|\ge3$ the gradient of the phase $X\cdot\eta-T|\eta|$ is at least $|X|/3$, so $|k_T(X)|\le C_qh^q|X|^{-q}$ for all $q$. Divide $\mathbb R^n$ into unit cubes $\mathsf Q$; $\mathsf Q^*$ is the concentric cube of side $10$, $f_{\mathsf Q}=f\mathbf 1_{\mathsf Q^*}$. On $\mathsf Q$, $|U(T)\varphi(hD)(f-f_{\mathsf Q})|\le C\,(1+|\cdot|)^{-n-1}*|f|$, whose $L^{p_c}(\mathbb R^n)$ norm is $\le C\|f\|_{p_c}$. Extend $f_{\mathsf Q}$ to a function with period $100$ in each variable. On $\mathsf Q$ the periodic solution differs from $U(T)\varphi(hD)f_{\mathsf Q}$ by the sum over $k\in\mathbb Z^n\setminus\{0\}$ of the terms with kernel $k_T(X-Y+100k)$, $Y\in\mathsf Q^*$. In every coordinate with $k_i\ne0$ we have $|X_i-Y_i+100k_i|\ge100|k_i|-5.5\ge94|k_i|$, so $|X-Y+100k|\ge94|k|$, and the sum is at most $C\|f_{\mathsf Q}\|_{L^1}\le C\|f_{\mathsf Q}\|_{p_c}$. Apply (9.2) to the periodic function, take $p_c$-th powers and sum over $\mathsf Q$ (the cubes $\mathsf Q^*$ have bounded overlap). With $h=1/N$ this is Theorem B. $\square$

## 10. Proof of Theorem A

*Two trivial bounds.* $\|U(T)\varphi(hD)f\|_{L^2(\mathbb R^n\times[1,2])}\le\|\varphi\|_\infty\|f\|_2$. And $\|U(T)\varphi(hD)\|_{L^\infty\to L^\infty}\le Ch^{-d/2}$ for $1\le T\le2$: decompose $\varphi$ smoothly into $O(h^{-d/2})$ pieces supported in caps of aperture $\sqrt h$; in coordinates $\eta=(\sqrt h\,\eta',\rho)$ about the axis of a cap the piece is a bump function with uniform bounds, and after removal of the linear phase $T\rho/h$ (a translation) the phase is $\frac Th(\sqrt{\rho^2+h|\eta'|^2}-\rho)=\frac{T|\eta'|^2}{\sqrt{\rho^2+h|\eta'|^2}+\rho}$, with bounded derivatives; so each kernel has bounded $L^1$ norm.

*Interpolation* with Theorem B: for $p\ge p_c$ with weight $p_c/p$ on Theorem B, for $2\le p\le p_c$ with weight $n(1-\frac2p)$ (as $\frac12-\frac1{p_c}=\frac1{2n}$):
$$\|U(T)\varphi(hD)f\|_{L^p(\mathbb R^n\times[1,2])}\le C\,h^{-s(p)}\big(\log\tfrac2h\big)^{\beta(p)}\|f\|_p,\qquad \beta(p)=\min\{\tfrac2p,d(1-\tfrac2p)\},\quad 0<h\le\tfrac12,\tag{10.1}$$
because $\frac d2(1-\frac{p_c}p)=\frac d2-\frac np$.

*Summation.* Let $1=\chi_0(\xi)+\sum_{l\ge1}\varphi(2^{-l}\xi)$ be a smooth dyadic partition and $\tilde\varphi=1$ on $\mathrm{supp}\,\varphi$. By (10.1) and the boundedness of $2^{l(s(p)+\varepsilon)}\tilde\varphi(2^{-l}D)(1-\Delta)^{-(s(p)+\varepsilon)/2}$ on $L^p$, uniformly in $l$,
$$\|U(T)\varphi(2^{-l}D)f\|_{L^p(\mathbb R^n\times[1,2])}\le C2^{-l\varepsilon}(1+l)^{\beta(p)}\|(1-\Delta)^{(s(p)+\varepsilon)/2}f\|_p ,$$
which is summable in $l$. The symbol $e^{-iT|\xi|}\chi_0(\xi)(1+|\xi|^2)^{-(s(p)+\varepsilon)/2}$ satisfies Mihlin's condition uniformly in $T\in[1,2]$. This proves Theorem A for Schwartz $f$, and then in general by density. $\square$

*Other time intervals.* If $\delta\le1$, then $\|(1-\Delta)^{\alpha/2}[f(\delta\,\cdot)]\|_p=\delta^{-n/p}\|(1-\delta^2\Delta)^{\alpha/2}f\|_p\le C\delta^{-n/p}\|(1-\Delta)^{\alpha/2}f\|_p$ for $\alpha\ge0$; so Theorem A for $f(\delta\,\cdot)$ gives $\|U(T)f\|_{L^p(\mathbb R^n\times[\delta,2\delta])}\le C\delta^{1/p}\|(1-\Delta)^{\alpha/2}f\|_p$, $\alpha=s(p)+\varepsilon$, which can be summed over $\delta=2^{-l}$. For $\delta\ge1$ the same argument gives the constant $C\delta^{\alpha+1/p}$, and complex conjugation gives negative times. So Theorem A holds for every compact interval $I$, with a constant $C_I$.

## 11. Remarks (not part of the proof)

1. *A single plane wave.* For $h\ll s$ the density concentrates at $W=v$ and the total mass $\int\mu\,dP$ on a level of $\Phi$ is constant, so $u$ looks like a multiple of $\log|W-v|$, cut off at $|W-v|\sim(h/s)^{1/2}$, and $\mathcal F\approx a^2(c_1+c_2\log\frac sh)$. This is harmonic in $\tau$, as (b) of Proposition 5 predicts (equality up to the wall flux). Checked numerically for $n=2$.
2. *A focusing wave.* If $U(T)f$ focuses at $T_0$, then $\|U(T)f\|_{p_c}^{p_c}\approx|T-T_0|^{-1}\|f\|^{p_c}_{p_c}$ for $h\le|T-T_0|\le1$. This is the restriction to $\tau=0$ of $1/|z-(T_0,0)|$, harmonic in $\mathbb R^3$. So the exponent $p_c$ and the dimension $3$ of the base fit together. This wave also shows that the constant in Theorem B is at least $c(\log N)^{1/p_c}$.
3. The two logarithms come from Lemma 7, which is sharp for general superharmonic functions. The true power for the wave lies between $1/p_c$ and $2/p_c$.
4. The proof uses that the wave extends holomorphically to complex space-time (constant coefficients) and that the Gaussian exponent $|W-v|^2$ is positive definite (all principal curvatures of the cone have the same sign). So it does not contradict the known counterexamples for variable coefficients or for other signatures.

## Standard theorems used

[GT] D. Gilbarg, N. S. Trudinger, *Elliptic partial differential equations of second order*, reprint of the 1998 edition, Springer 2001: maximum principles (Theorems 3.1, 3.3, 3.5), linear Dirichlet problem and Schauder estimates (Theorems 6.6, 6.14, 6.19), interior and boundary $C^{2,\alpha}$ estimates for concave fully nonlinear equations (Theorems 17.14, 17.26′; the boundary estimate is Krylov's). [SS] L. Silvestre, B. Sirakov, *Boundary regularity for viscosity solutions of fully nonlinear elliptic equations*, Comm. Partial Differential Equations 39 (2014), 1694–1717: Theorem 1.2 (local boundary estimate) and Theorem 1.4(b) (global estimate for convex or concave operators). Implicit function theorem in Banach spaces. Mean value inequality for superharmonic functions. Riesz–Thorin interpolation, Mihlin's multiplier theorem.
