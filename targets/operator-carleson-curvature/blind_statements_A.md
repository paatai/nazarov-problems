Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1): operator measures on the disc that embed analytic vector functions

This file contains statements only. A reader should be able to prove or refute them from this file alone.

## 1. Notation and definitions

- $\mathbb D$ is the open unit disc, $\mathbb T$ the unit circle, $m$ the normalized arc length on $\mathbb T$, $dA=\frac1\pi dx\,dy$ the normalized area measure on $\mathbb D$. $\partial=\frac12(\partial_x-i\partial_y)$, $\bar\partial=\frac12(\partial_x+i\partial_y)$, so $\partial\bar\partial=\frac14\Delta$.
- $\rho(z,w)=\left|\frac{z-w}{1-\bar wz}\right|$ is the pseudo-hyperbolic distance and $D(z)=\{w\in\mathbb D:\rho(z,w)<\frac12\}$.
- $H$ is a complex Hilbert space of arbitrary dimension; $(\cdot,\cdot)$ is linear in the first variable; $B(H)$, $B(H,H')$ are the spaces of bounded operators; inequalities between self-adjoint operators are in the sense of quadratic forms. An *absolute constant* depends on nothing (in particular not on $\dim H$).
- A **positive operator measure** $\mu$ on $\mathbb D$ assigns to every Borel set $E$ with compact closure in $\mathbb D$ an operator $\mu(E)\in B(H)$, $\mu(E)\ge0$, such that for all $x,y\in H$ and every compact $K\subset\mathbb D$ the function $\mu_{x,y}(E)=(\mu(E)x,y)$ is a complex Borel measure on $K$. For a polynomial $f(z)=\sum_{k=0}^Nz^kx_k$, $x_k\in H$, put
$$\int_{\mathbb D}(d\mu f,f)=\lim_{r\to1}\sum_{j,k=0}^N\int_{\{|z|<r\}}z^j\bar z^k\,d\mu_{x_j,x_k}(z)\in[0,\infty],\qquad\|f\|^2=\sum_{k=0}^N\|x_k\|^2 .$$
(The expression under the limit is nonnegative and increasing in $r$.)
- For a positive operator measure $\mu$ put
$$m_\mu(z)=(1-|z|^2)^{-3}\,\mu(D(z)),\qquad z\in\mathbb D .$$
- **Conformal martingales.** Let $(\Omega,\mathcal F,(\mathcal F_t)_{t\ge0},P)$ be a filtered probability space satisfying the usual conditions, $B$ a complex $(\mathcal F_t)$-Brownian motion with $B_0=0$ (real and imaginary parts are independent standard real Brownian motions), $\tau=\inf\{t:|B_t|=1\}$. If $H$ is separable, $x\in H$, and $G:[0,\infty)\times\Omega\to H$ is progressively measurable with $E\int_0^\tau\|G_t\|^2dt<\infty$, put $F_t=x+\int_0^{t\wedge\tau}G_s\,dB_s$. Let $\mathcal M(H)$ be the class of all pairs $(B,F)$ obtained in this way (all probability spaces, all $x$, all $G$).

## 2. Main statements

**Theorem 1.** Let $H$ be a separable complex Hilbert space, $\dim H\le\infty$, and $\mu$ a positive operator measure on $\mathbb D$ with values in $B(H)$. The following are equivalent.

(a) There is $C<\infty$ such that $\int_{\mathbb D}(d\mu f,f)\le C\|f\|^2$ for all polynomials $f$ with coefficients in $H$.

(b) There are a Hilbert space $H'$ and a bounded analytic function $\Psi:\mathbb D\to B(H,H')$ such that
$$\mu(D(z))\le(1-|z|^2)^3\,\Psi'(z)^*\Psi'(z)\qquad\text{for every }z\in\mathbb D .$$

(c) There are $c>0$ and a bounded function $\varphi:\mathbb D\to B(H)$ of class $C^2$ (for the operator norm) with self-adjoint values such that
$$\partial\bar\partial\varphi(z)\ \ge\ (\partial\varphi(z))^*\,(\partial\varphi(z))+c\,m_\mu(z)\qquad\text{for every }z\in\mathbb D .$$

(d) There is $C<\infty$ such that $E\int_0^\tau\bigl(m_\mu(B_t)F_t,F_t\bigr)dt\le C\,E\|F_\tau\|^2$ for all $(B,F)\in\mathcal M(H)$.

Moreover, let $C_a$, $C_d$ be the smallest constants in (a), (d), let $C_b=\inf\sup_{z\in\mathbb D}\|\Psi(z)\|^2$ over all $\Psi$ in (b), and $C_c=\inf\frac1c$ over all pairs $(\varphi,c)$ in (c) with $0\le\varphi\le I$. Then any two of $C_a,C_b,C_c,C_d$ are comparable with absolute constants.

**Theorem 2 (discrete measures, constant 1).** Let $H$ be a complex Hilbert space, $z_1,z_2,\dots$ a finite or infinite sequence of distinct points of $\mathbb D$, and $A_j\in B(H)$, $A_j\ge0$. If
$$\sum_j(1-|z_j|^2)\,(A_jf(z_j),f(z_j))\le\|f\|^2\qquad\text{for all polynomials }f\text{ with coefficients in }H,$$
then there are a Hilbert space $H'$ and an analytic function $\Psi:\mathbb D\to B(H,H')$ with $\|\Psi(z)\|\le1$ for all $z\in\mathbb D$ and
$$A_j\le(1-|z_j|^2)^2\,\Psi'(z_j)^*\Psi'(z_j)\qquad\text{for every }j .$$

## 3. Secondary statements

**Theorem 3 (an explicit solution of the inequality in (c)).** Let $\mu$ satisfy (a). Put $M(z)=(1-|z|^2)^{-3}\mu(\{w:\rho(z,w)<\frac78\})$. Then there is $\lambda>0$, $\lambda\ge c/C_a$ with an absolute constant $c>0$, such that $\lambda\int_{\mathbb D}(M(z)f(z),f(z))(1-|z|^2)dA(z)\le\frac12\|f\|^2$ for all $f$ in the Hardy space $H^2(H)$; and for every such $\lambda$ the operators $Q(z)$, $z\in\mathbb D$, defined by
$$(Q(z)x,x)=\frac1{1-|z|^2}\inf\Bigl\{\|f\|^2-\lambda\int_{\mathbb D}(Mf,f)(1-|w|^2)dA(w):\ f\in H^2(H),\ f(z)=x\Bigr\},\qquad x\in H,$$
are bounded, $\frac12I\le Q(z)\le I$, $Q$ is real-analytic on $\mathbb D$, and with an absolute constant $c_0>0$
$$\partial\bar\partial Q-(\bar\partial Q)\,Q^{-1}\,(\partial Q)\ \ge\ c_0\lambda\,m_\mu\qquad\text{on }\mathbb D .$$

**Corollary 4 (antianalytic and harmonic functions).** (i) $\int_{\mathbb D}(d\mu f,f)\le C\|f\|^2$ holds for all antianalytic polynomials $f(z)=\sum_{k=0}^N\bar z^kx_k$ if and only if there is a bounded antianalytic function $\Psi:\mathbb D\to B(H,H')$ with $\mu(D(z))\le(1-|z|^2)^3(\bar\partial\Psi(z))^*(\bar\partial\Psi(z))$ on $\mathbb D$; equivalently, if and only if there are $c>0$ and a bounded self-adjoint $\varphi$ of class $C^2$ with $\partial\bar\partial\varphi\ge(\partial\varphi)(\partial\varphi)^*+c\,m_\mu$. (ii) The embedding holds for all harmonic polynomials $\sum_{k=0}^Nz^kx_k+\sum_{k=1}^N\bar z^ky_k$ if and only if both the condition in (b) and the condition in (i) hold.

**Corollary 5 (a class of Hankel-type operators).** For an analytic $\phi(z)=\sum\hat\phi(n)z^n$ with values in $B(H)$, $H$ separable, let $\Gamma_\phi f(z)=\sum_n\bigl(\sum_m\hat\phi(m+n)\hat f(m)\bigr)z^n$ and $D^\alpha f(z)=\sum_n(1+n)^\alpha\hat f(n)z^n$. Let $\alpha>0$. Then $D^\alpha\Gamma_\phi$ is bounded on $H^2(H)$ if and only if there is a bounded analytic $\Psi:\mathbb D\to B(H,H')$ with
$$\|(D^{1+\alpha}\phi)(\bar z)x\|\le\|\Psi'(z)x\|\qquad(x\in H,\ z\in\mathbb D).$$
(Allowed as a black box: E. Rydhe, *Vectorial Hankel operators, Carleson embeddings, and notions of BMOA*, Geom. Funct. Anal. 27 (2017), 427--451, Theorem 1.4: for $\alpha>0$, $D^\alpha\Gamma_\phi$ is bounded on $H^2(H)$ if and only if $\int_{\mathbb D}\|(D^{1+\alpha}\phi)(z)f(\bar z)\|^2(1-|z|^2)dA(z)\le C\|f\|^2$ for all $f\in H^2(H)$.)

**Proposition 6 (comparison with the Carleson intensity).** For a positive operator measure $\mu$ the following are equivalent: (i) $\sup_{a\in\mathbb D}\sup_{\|x\|=1}\int_{\mathbb D}\frac{1-|a|^2}{|1-\bar aw|^2}d\mu_{x,x}(w)<\infty$ (that is, $\mu$ has finite Carleson intensity); (ii) there is a bounded self-adjoint function $\varphi:\mathbb D\to B(H)$ of class $C^2$ with $\partial\bar\partial\varphi\ge m_\mu$ on $\mathbb D$.

## 4. Published theorems that may be used

- The factorization theorem of Wiener--Masani and Helson--Lowdenslager: if $V\in L^1(\mathbb T;M_n)$, $V\ge0$ and $\log\det V\in L^1(\mathbb T)$, then $V=F^*F$ a.e. on $\mathbb T$ with an outer function $F\in H^2(M_n)$.
- Fatou's theorem on peak sets: for a closed set $E\subset\mathbb T$ of measure zero there is a function $p$ in the disc algebra with $p=1$ on $E$ and $|p|<1$ on $\overline{\mathbb D}\setminus E$.
- Standard facts on Hardy spaces, reproducing kernels, It\^o's formula in finite dimensions, the Hahn--Banach theorem.
- For Corollary 5 only: Rydhe's Theorem 1.4 quoted above.

## 5. What is not claimed

- No explicit values of the constants (except the constant 1 in Theorem 2).
- No characterization by testing on a small family of functions, and no packing condition on $\mu$ is claimed.
- Nothing is claimed about bounded Hankel operators themselves ($\alpha=0$ in Corollary 5), about $H^p$ with $p\ne2$, or about Banach spaces in place of $H$.
