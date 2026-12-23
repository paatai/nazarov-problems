Curated by Paata Ivanisvili

# The variance of the number of nodal components: $O(n^3)$ for random spherical harmonics, $o(R^3)$ for the random plane wave (N096, N088, N225 Q2)

Constructor A. Started Tuesday 22 December 2026, 01:05 PT.

**Status: PROVED (audit and blind reconstruction pending).** The number $N(f_n)$ of all nodal components of the random spherical harmonic of degree $n$ satisfies $\operatorname{Var}N(f_n)\le Cn^3$. For the random plane wave the number $N(R)$ of nodal components in the disc of radius $R$ satisfies $\operatorname{Var}N(R)=o(R^3)$. A reduction: if a disc of radius $3L/n$ contains only $L^{o(1)}$ nodal components of diameter about $L/n$ (in the second moment, uniformly for $L\le n$), then $\operatorname{Var}N(f_n)\le n^{2+o(1)}$, the conjectured upper bound.
**Not claimed:** any exponent below $3$ without a hypothesis; lower bounds; limit theorems.

---

## 1. Claims

*Notation.* $f_n$ is the centred Gaussian random function on the unit sphere $\mathbb S^2$ with covariance $P_n(\cos\angle(x,y))$; $N(f_n)$ is the number of connected components of $\{f_n=0\}$ (almost surely the number of nodal domains is $N(f_n)+1$). $g$ is the random plane wave, the centred Gaussian random function on $\mathbb R^2$ with covariance $J_0(|x-y|)$; $N(R)$ is the number of connected components of $\{g=0\}$ that are contained in the open disc $B_R=\{|x|<R\}$.

> **Theorem A.** There is an absolute constant $C$ with $\operatorname{Var}N(f_n)\le Cn^3$ for all $n\ge1$.
>
> **Theorem B.** $\operatorname{Var}N(R)\le CR^3$ for all $R\ge1$, and $\lim_{R\to\infty}R^{-3}\operatorname{Var}N(R)=0$.
>
> **Theorem C (reduction).** For $n\ge1$ and $1\le L\le n/40$ let $m_n(L)$ be the $L^2$ norm of the number of connected components of $\{f_n=0\}$ that are contained in a fixed geodesic disc of radius $4L/n$ and have a diameter in $[\frac L{4n},\frac{4L}n]$. Then $m_n(L)\le CL$. If there are $a\in[0,1]$ and $A\ge1$ with $m_n(L)\le AL^a$ for all $1\le L\le n/40$, then
> $$\operatorname{Var}N(f_n)\le C_aA^2n^{2+a}\quad(a>0),\qquad\operatorname{Var}N(f_n)\le CA^2n^2(\log n)^3\quad(a=0,\ n\ge2).$$

*Comments.* (i) For the levels $\ell\neq0$ the variance of the number of components of $\{g=\ell\}$ in $B_R$ is known to be at least $cR^3$ for most levels (Beliaev–McAuley–Muirhead 2022). So by Theorem B the nodal level is anomalous: the variance is of lower order there. (ii) In critical percolation the quantity corresponding to $m_n(L)$ is bounded; this is the prediction of the Bogomolny–Schmit picture.

## 2. Claim ledger and idea

| Claim | Tag |
|---|---|
| Section 3: modes, correlations at two points | [proved] |
| Section 4: length, the functionals $\psi^L$, stability | [proved] |
| Theorem A (Section 5), Theorem C (Section 6), Theorem B (Section 7) | [proved] |
| Hypothesis of Theorem C with $a<1$ | [open] |

*Idea.* Measure lengths in the unit $1/n$. The number $N_L$ of nodal components of diameter about $L$ is the integral over the sphere of a local functional $\psi_x^L$ of range $\approx3L$ and size $\approx L^{-2}\cdot(\text{number of such components near }x)\lesssim L^{-1}$, because each of them has length at least $L$ and the nodal length in a disc of radius $3L$ is $O(L^2)$. Up to exponentially small errors $\psi^L_x$ depends only on $CL$ modes of the field at $x$. The correlations of $CL$ modes at two points at distance $D$ form a matrix of norm at most $\min(1,CLD^{-1/2})$. The chaoses of order $1,2,3$ of $N_L$ vanish by invariance, so the correlation of the relevant parts of $\psi_x^L$ and $\psi_y^L$ is at most $\min(1,CLD^{-1/2})^4\|\psi^L\|^2$: there is no correlation beyond the distance $L^2$, except for a logarithm. This gives $\operatorname{Var}N_L\lesssim n^2\cdot L^4\cdot L^{-2}$ for $L\le\sqrt n$. The components of diameter $>\sqrt n$ are at most $Cn^2/\sqrt n$ in number.

---

## 3. Modes at a point

This section repeats what is needed from Section 3 of `targets/nodal-small-components-clt/constructor_A.md`.

*Conventions.* For $2\le n<\infty$ let $\nu=\nu_n=\sqrt{n(n+1)}$, $X=X_n=\{x\in\mathbb R^3:|x|=\nu\}$ with geodesic distance $d$ and area $dx$, $|X|=4\pi\nu^2$, and $f(x)=f_n(x/\nu)$ with covariance $K(x,y)=P_n(\cos\theta)$, $\theta=d(x,y)/\nu$. For $n=\infty$ let $X=\mathbb R^2$, $f=g$, $K(x,y)=J_0(|x-y|)$. Always $\Delta f=-f$. Let $D(x,y)=\nu\sin(d(x,y)/\nu)$ for $n<\infty$ and $D(x,y)=|x-y|$ for $n=\infty$. $B(x,r)$ is the open geodesic disc. $C,c$ denote absolute positive constants that may change; they do not depend on $n$, $L$, $K$, $R$. For small $n$ all claims about $f_n$ are trivial (constants), so we may assume that $n$ is large when it is convenient.

*Modes.* Let $x\in X$, $e$ a unit tangent vector at $x$, $(r,\varphi)$ geodesic polar coordinates at $x$ with $\varphi$ measured from $e$. For $n<\infty$ and $0\le k\le n$ let $\lambda_k(r)=\big(\frac{(n-k)!}{(n+k)!}\big)^{1/2}(\sin\theta)^kP_n^{(k)}(\cos\theta)$, $\theta=r/\nu$, and $\lambda_{-k}=(-1)^k\lambda_k$; for $n=\infty$ let $\lambda_k=J_k$. Let $E_k=\lambda_k(r)e^{ik\varphi}$. By the addition theorems $K(y,y')=\sum_kE_k(y)\overline{E_k(y')}$, so $(E_k)_{|k|\le n}$ is an orthonormal basis of the (complexified) Hilbert space $\mathcal H_n$ with reproducing kernel $K$, and
$$f=\sum_{|k|\le n}a_kE_k,\quad a_k=a_k(x,e)=\langle f,E_k\rangle,\quad\mathbb Ea_k\overline{a_l}=\delta_{kl},\quad a_{-k}=(-1)^k\overline{a_k}. \tag{3.1}$$
$\mathcal G_K^x$ is the $\sigma$-field generated by $a_k(x,e)$, $|k|\le K$; it does not depend on $e$.

**Lemma 3.1.** $|\lambda_k(r)|\le\min\big(1,\frac{(r/2)^{|k|}}{|k|!}\big)$.

*Proof.* $\sum_k|E_k(y)|^2=K(y,y)=1$. For $0\le k\le n<\infty$, $|P_n^{(k)}|\le P_n^{(k)}(1)=\frac{(n+k)!}{2^kk!(n-k)!}$ on $[-1,1]$ and $\frac{(n+k)!}{(n-k)!}=\prod_{l=1}^k(\nu^2-l(l-1))\le\nu^{2k}$; so $|\lambda_k|\le\frac{(\nu\sin\theta)^k}{2^kk!}$. For $J_k$ the bound is standard. $\square$

For $x,y\in X$, $y\ne\pm x$, let $e$ be the direction at $x$ of the geodesic from $x$ to $y$, $e'$ its parallel transport to $y$, and $t_{kl}=\mathbb Ea_k(x,e)\overline{a_l(y,e')}$.

**Lemma 3.2.** There are absolute $c_0\in(0,1)$, $C$ such that for $D=D(x,y)\ge1$ and integers $K\ge1$ with $K^2\le c_0D$: $|t_{kl}|\le CD^{-1/2}$ for all $|k|,|l|\le K$. For $n=\infty$, $t_{kl}=J_{k-l}(D)$, and if $m\in\mathbb Z$, $m^2\le c_0D$, $D\ge1$, then
$$J_m(D)^2=\frac{1+(-1)^m\sin2D}{\pi D}+O\Big(\frac{1+m^2}{D^2}\Big). \tag{3.2}$$

*Proof.* *Case $n<\infty$.* For $u\in\mathbb R^3$ let $L_u\phi(z)=\nabla\phi(z)\cdot(u\times z)$, the generator of the rotations about $u$. It is skew-adjoint on $\mathcal H_n$ and linear in $u$. Let $\hat x=x/\nu$, $\hat y=y/\nu$, $e^\perp=\hat x\times e$, $L_\pm=L_e\pm iL_{e^\perp}$, $\alpha_k=\sqrt{(n+k)(n-k+1)}$. We have $L_{\hat x}E_k^x=ikE_k^x$, and in polar coordinates at $x$, $L_+=ie^{i\varphi}(\partial_\theta+i\cot\theta\,\partial_\varphi)$; the definition of $\lambda_k$ gives $L_+E_k=-i\alpha_{k+1}E_{k+1}$ for $k\ge0$. Because of $L_-=-L_+^*$, $\overline{L_+\phi}=L_-\overline\phi$ and $E_{-k}=(-1)^k\overline{E_k}$ we get $L_+E_k=-i\alpha_{k+1}E_{k+1}$ and $L_-E_k=-i\alpha_kE_{k-1}$ for all $|k|\le n$, so $L_eE_k=-\frac i2(\alpha_{k+1}E_{k+1}+\alpha_kE_{k-1})$. Since $\hat y=\cos\theta\,\hat x+\sin\theta\,e$, $ilE^y_l=L_{\hat y}E_l^y=\cos\theta L_{\hat x}E_l^y+\sin\theta L_eE_l^y$. Taking the inner product with $E^x_k$ ($t_{kl}=\langle E_l^y,E_k^x\rangle$) we obtain the first of the two recurrences
$$\tfrac12(\alpha_{k+1}t_{k+1,l}+\alpha_kt_{k-1,l})=\tfrac{k\cos\theta-l}{\sin\theta}t_{kl},\qquad\tfrac12(\alpha_{l+1}t_{k,l+1}+\alpha_lt_{k,l-1})=\tfrac{k-l\cos\theta}{\sin\theta}t_{kl}; \tag{3.3}$$
the second follows from $\hat x=\cos\theta\,\hat y-\sin\theta\,e'$. (All $t_{kl}$ are real, by the reflection in the plane through $0,x,y$.)
*Initial values.* $E_0^y=K(y,\cdot)$ gives $t_{00}=\lambda_0(d)$, $t_{10}=\lambda_1(d)$, $t_{01}=-\lambda_1(d)$, $d=d(x,y)$. From $\lambda_1(r)=\frac r2+O(r^3)$, $a_1(x,e)=(\partial_e-i\partial_{e^\perp})f(x)$; computing the covariances of the derivatives from $\kappa(s)=P_n(\cos\frac s\nu)$, $\kappa'=-\lambda_1$, $\kappa''+\frac{\cot\theta}\nu\kappa'+\kappa=0$, one finds $t_{11}=\lambda_0+\frac{1-\cos\theta}{\nu\sin\theta}\lambda_1$. By Szegő, *Orthogonal Polynomials*, Theorem 8.21.13 (for $P_n$ and $P_n'=\frac{n+1}2P^{(1,1)}_{n-1}$), $|\lambda_0|,|\lambda_1|\le CD^{-1/2}$ for $D\ge1$. As $\frac{1-\cos\theta}{\nu\sin\theta}\le\frac2D$, the four numbers $t_{kl}$, $k,l\in\{0,1\}$, are at most $CD^{-1/2}$ in modulus.
*Induction.* If $c_0$ is small then $K\le n/2$, so $\alpha_{k+1}^2=\nu^2-k(k+1)\ge\nu^2/4$ and $|1-\alpha_k/\alpha_{k+1}|\le8K/\nu^2$ for $|k|<K$. Let $l\in\{0,1\}$ and $M=\max_{|k|\le K}|t_{kl}|$. By (3.3), $|t_{k+1,l}+t_{k-1,l}|\le\frac{16K}DM$ for $|k|<K$. At most $K$ steps lead from $\{0,1\}$ to any $|k|\le K$, so $M\le\max(|t_{0l}|,|t_{1l}|)+\frac{16K^2}DM$, and $M\le CD^{-1/2}$ if $16c_0\le\frac12$. Now fix $|k|\le K$ and use the second recurrence, starting from $l=0,1$.
*Case $n=\infty$.* With $\xi(\vartheta)=(\cos\vartheta,\sin\vartheta)$ and $g(y)=\int e^{iy\cdot\xi(\vartheta)}dW(\vartheta)$, $\mathbb EdW(\vartheta)\overline{dW(\vartheta')}=\delta(\vartheta-\vartheta')\frac{d\vartheta}{2\pi}$, the Jacobi–Anger formula gives $a_k(x)=\int e^{ix\cdot\xi(\vartheta)}i^ke^{-ik\vartheta}dW(\vartheta)$ and $t_{kl}=J_{k-l}(D)$. By the asymptotics of $J_0,J_1$ and $J_{m+1}+J_{m-1}=\frac{2m}DJ_m$, the same induction shows $J_m(D)=\sqrt{\frac2{\pi D}}\cos(D-\frac{m\pi}2-\frac\pi4)+O((1+m^2)D^{-3/2})$ for $m^2\le c_0D$. Square this. $\square$

**Corollary 3.3.** There is an absolute $C_1$ such that for all $n\in[2,\infty]$, $x,y\in X$, $D=D(x,y)>0$, $K\ge1$, $q\ge1$ and $\Phi\in L^2(\mathcal G_K^x)$, $\Phi'\in L^2(\mathcal G^y_K)$ in the Wiener chaos of order $q$: $|\mathbb E\Phi\overline{\Phi'}|\le\min(1,C_1KD^{-1/2})^q\|\Phi\|_2\|\Phi'\|_2$.

*Proof.* The matrix $(t_{kl})_{|k|,|l|\le K}$ is a contraction, and by Lemma 3.2 its Hilbert–Schmidt norm is at most $(2K+1)CD^{-1/2}$ if $K^2\le c_0D$; if $K^2>c_0D$, then $C_1KD^{-1/2}\ge1$ for $C_1\ge c_0^{-1/2}$. So its operator norm $\tau$ is at most $\min(1,C_1KD^{-1/2})$. By the singular value decomposition there are orthonormal bases $(\xi_i)$, $(\eta_i)$ of the real Gaussian spaces spanned by the modes at $x$ and at $y$ with $\mathbb E\xi_i\eta_{i'}=\tau_i\delta_{ii'}$, $0\le\tau_i\le\tau$. In the bases of the products of normalized Hermite polynomials of total degree $q$ the form $\mathbb E\Phi\Phi'$ is diagonal with entries $\prod\tau_i^{\beta_i}$, $\sum\beta_i=q$. $\square$

**Lemma 3.4.** For $K\ge1$: $\int_X\min(1,C_1KD(x,y)^{-1/2})^4dy\le CK^4(1+\log^+\frac n{K^2})$ if $n<\infty$, and $\int_{\{|y-x|\le2R\}}\min(1,C_1K|x-y|^{-1/2})^4dy\le CK^4(1+\log^+\frac R{K^2})$ if $n=\infty$, $R\ge1$.

*Proof.* For $n<\infty$ the integral is twice the integral over $\{\theta\le\frac\pi2\}$, where $D\ge\frac2\pi d(x,y)$. In both cases use polar coordinates and $\int_0^{A}\min(1,CK^2/r)^2r\,dr\le CK^4(1+\log^+\frac A{K^2})$. $\square$

---

## 4. Length, and the functionals $\psi^L$

A *solution* is a real function $u\not\equiv0$ on $X$ with $\Delta u=-u$ (for $n<\infty$: a real element of $\mathcal H_n$). A *closed nodal curve* of $u$ is a connected component $\gamma$ of $\{u=0\}$ that is a smooth Jordan curve with $\nabla u\ne0$ on $\gamma$. For $E\subset X$ let $\Lambda(u;E)$ be the length of $\{u=0\}\cap E$.

**Lemma 4.1 (length).** $\|\Lambda(f;B(z,1))\|_2\le C$ for all $n\in[2,\infty]$, $z\in X$. Hence $\|\Lambda(f;E)\|_2\le C\,\mathcal N$ if $E$ is covered by $\mathcal N$ discs of radius $1$.

*Proof.* Let $\mathbf c$ be a complete geodesic, parametrized by arc length, $\mathbf c(0)=z'$, and $h(t)=f(\mathbf c(t))$. $h$ extends to an entire function of $t$, and $\mathbb Eh(t)\overline{h(s)}=P_n(\cos\frac{t-\bar s}\nu)$ ($J_0(t-\bar s)$ for $n=\infty$) for all $t,s\in\mathbb C$, by analytic continuation. So $\mathbb E|h(t)|^2=P_n(\cosh\frac{2\operatorname{Im}t}\nu)\le e^{2|\operatorname{Im}t|}$ by Laplace's integral for $P_n$ (for $n=\infty$: $I_0(2\operatorname{Im}t)$). Since $|h|^2$ is subharmonic, $M:=\sup_{|t|\le4}|h(t)|$ satisfies $\mathbb EM^2\le\frac1\pi\int_{|t|\le5}\mathbb E|h|^2\le C$. By Jensen's formula $h$ has at most $\frac1{\log2}\log\frac M{|h(0)|}$ zeros in $\{|t|\le2\}$, and $h(0)=f(z')\sim N(0,1)$. So the number of zeros of $f$ on $\mathbf c([-2,2])$ has an $L^2$ norm at most $C$. Every geodesic $\mathbf c$ that meets $B(z,1)$ has $\mathbf c\cap B(z,1)\subset\mathbf c([-2,2])$ if $\mathbf c(0)\in B(z,1)$. By Crofton's formula $\Lambda(f;B(z,1))$ is an integral of $\#(\{f=0\}\cap B(z,1)\cap\mathbf c)$ over the geodesics $\mathbf c$ that meet $B(z,1)$, with respect to a measure of total mass $\le C$ (for $n<\infty$: $\pi\nu$ times the uniform probability measure on great circles, for which the probability to meet $B(z,1)$ is $\sin\frac1\nu$). Minkowski's inequality. $\square$

**Lemma 4.2 (number).** For $1\le r\le\nu/10$, $x\in X$ and every solution $u$, at most $Cr^2$ closed nodal curves of $u$ are contained in $B(x,r)$.

*Proof.* Let $B'=B(x,r)$. For a closed nodal curve $\gamma\subset B'$ let $\operatorname{int}\gamma\subset B'$ be the component of $X\setminus\gamma$ that does not contain the connected set $X\setminus B'$, and let $\Omega_\gamma$ be the nodal domain in $\operatorname{int}\gamma$ with $\gamma\subset\partial\Omega_\gamma$. If $\Omega_\gamma=\Omega_{\gamma'}$, $\gamma\neq\gamma'$, then $\gamma'\subset\operatorname{int}\gamma$ and $\gamma\subset\operatorname{int}\gamma'$; but $\gamma'\subset\operatorname{int}\gamma$ implies that the connected set $X\setminus\operatorname{int}\gamma\supset\gamma\cup(X\setminus B')$ does not meet $\gamma'$, so it is disjoint from $\operatorname{int}\gamma'$, a contradiction. So the $\Omega_\gamma$ are disjoint. Their first Dirichlet eigenvalue is $1$. In the coordinates $\exp_x$ the metric on $B'$ is comparable to the Euclidean one with a factor at most $2$, so $|\Omega_\gamma|\ge c$ by the Faber–Krahn inequality. $\square$

*Definition of $\psi^L$.* Let $\chi:[0,\infty)\to[0,1]$ be $1$ on $[0,1]$, $0$ on $[2,\infty)$ and linear on $[1,2]$; $\chi_1=\chi$ and $\chi_L(s)=\chi(s/L)-\chi(2s/L)$ for $L=2^i$, $i\ge1$. So $0\le\chi_L\le1$, $\chi_L$ is supported in $[\frac L2,2L]$ for $L\ge2$, it has the Lipschitz constant $\frac3L$, and $\sum_{L\le L_1}\chi_L(s)=\chi(s/L_1)$ for dyadic $L_1$ (sums over $L$ are over the powers $1,2,4,\dots$ of $2$). For a solution $u$, $L\le\nu/40$ and $x\in X$ let
$$\psi^L_x(u)=\sum_\gamma\chi_L(\operatorname{diam}\gamma)\,w_\gamma^L(x),\qquad w_\gamma^L(x)=\frac{(1-d(x,\gamma)/L)_+}{\int_X(1-d(z,\gamma)/L)_+dz},$$
the sum over the closed nodal curves of $u$. Only curves with $\gamma\subset B(x,3L)$ contribute. Let
$$m_n^\circ(L)=\Big\|\#\big\{\gamma\text{ closed nodal curve of }f:\ \gamma\subset B(x,3L),\ \tfrac L2<\operatorname{diam}\gamma<2L\big\}\Big\|_2\quad(L\ge2),\qquad m^\circ_n(1)=1 .$$

**Lemma 4.3.** (a) $\int_X\psi_x^L(u)dx=\sum_\gamma\chi_L(\operatorname{diam}\gamma)$. (b) $0\le\psi_x^L\le C$. (c) $\|\psi_x^L(f)\|_2\le CL^{-2}m_n^\circ(L)\le CL^{-1}$. (d) $\psi_{\iota x}^L(u)=\psi_x^L(u\circ\iota)$ for isometries $\iota$, $\psi_x^L(tu)=\psi_x^L(u)$ for real $t\ne0$.

*Proof.* (a), (d) are clear. If $p\in\gamma$, then $d(\cdot,\gamma)\le\frac L2$ on $B(p,\frac L2)$, so $w_\gamma^L\le CL^{-2}$. With Lemma 4.2 for $r=3L$ this gives (b) and the first inequality in (c). A closed curve of diameter $>\frac L2$ has length $>L$, so the number in the definition of $m_n^\circ(L)$ is at most $L^{-1}\Lambda(f;B(x,3L))$, whose $L^2$ norm is at most $CL$ by Lemma 4.1. $\square$

**Lemma 4.4 (stability).** Let $L\le\nu/40$ be dyadic, $B=B(x,4L+4)$, let $u$ have the law of $f$ and let $u'$ be another random solution on the same probability space. For $\varepsilon\in(0,1)$
$$\mathbb E|\psi_x^L(u)-\psi_x^L(u')|^2\le C\big(\mathbb P(\|u-u'\|_{C^2(B)}>\varepsilon)+L^2\varepsilon^{1/5}\big).$$

*Proof.* We may assume $\varepsilon\le\varepsilon_0$ (absolute), by Lemma 4.3(b). Let $Q=\varepsilon^{-1/40}$, $\beta=\varepsilon^{1/4}$ and consider the events (1) $\|u\|_{C^2(B)}\le Q$; (2) $|u|+|\nabla u|\ge\beta$ on $B(x,3L+2)$; (3) $\|u-u'\|_{C^2(B)}\le\varepsilon$. (1) fails with probability at most $CL^2e^{-cQ^2}\le CL^2\varepsilon$ (cover $B$ by $CL^2$ unit discs; the $C^2$ norm of $f$ on a unit disc has a Gaussian tail uniformly in $n$, by Lemma 3.1, (3.1) and elliptic estimates). If (1) holds and (2) fails, then $|u|,|\nabla u|\le3\beta$ at a point of a net of spacing $\beta/Q$; as $u(z),\partial_1u(z),\partial_2u(z)$ are independent with variances $1,\frac12,\frac12$, this has probability at most $CL^2(Q/\beta)^2\beta^3=CL^2\varepsilon^{1/5}$. On (1)–(3) let $u_s=u+s(u'-u)$. Where $u_s=0$ in $B(x,3L+2)$ we have $|u|\le\varepsilon$, so $|\nabla u|\ge\beta-\varepsilon$ and $|\nabla u_s|\ge\beta/2$. The zero sets move by the flow of $-(u'-u)\nabla u_s/|\nabla u_s|^2$ with speed at most $2\varepsilon^{3/4}\le\frac1{10}$. So the closed nodal curves of $u$ in $B(x,3L+1)$ and those of $u'$ that contribute to the two sums correspond to each other, with Hausdorff distance at most $2\varepsilon^{3/4}$ and diameters that differ by at most $4\varepsilon^{3/4}$; and then $\chi_L(\operatorname{diam}\gamma)w_\gamma^L(x)$ changes by at most $CL^{-3}\varepsilon^{3/4}$. There are at most $CL^2$ curves, so $|\psi_x^L(u)-\psi_x^L(u')|\le C\varepsilon^{3/4}$. On the complement use Lemma 4.3(b). $\square$

**Corollary 4.5.** There is an absolute constant $C_2$ such that for dyadic $L\le\nu/40$ and all integers $K\ge C_2L$: $\|\psi_x^L(f)-\mathbb E[\psi_x^L(f)|\mathcal G_K^x]\|_2\le C2^{-K/12}$.

*Proof.* Let $f_{\le K}=\sum_{|k|\le K}a_kE_k$, a solution that is $\mathcal G_K^x$-measurable; the left side is at most $\|\psi_x^L(f)-\psi_x^L(f_{\le K})\|_2$. By Lemma 3.1, elliptic estimates on unit discs and $k!\ge(k/e)^k$, $\|E_k\|_{C^2(B)}\le C\big(\frac{e(4L+5)}{2|k|}\big)^{|k|}\le C8^{-|k|}$ for $|k|\ge C_2L$. So $\mathbb E\|f-f_{\le K}\|_{C^2(B)}\le C8^{-K}$. Lemma 4.4 with $\varepsilon=2^{-K}$ and Markov's inequality give $\|\cdot\|_2^2\le C(4^{-K}+K^22^{-K/5})\le C2^{-K/6}$. $\square$

---

## 5. Random spherical harmonics: the basic estimate and Theorem A

In this section $2\le n<\infty$. $J_q$ is the projection onto the Wiener chaos of order $q$, $J_{\ge4}=\sum_{q\ge4}J_q$.

**Lemma 5.1.** For dyadic $L\le\nu/40$ let $N_L=\sum_\gamma\chi_L(\operatorname{diam}\gamma)$, the sum over the components of $\{f=0\}$ on $X$. Then
$$\|N_L-\mathbb EN_L\|_2\le C\,n\,\Big(m_n^\circ(L)\big(1+\log^+\tfrac n{L^2}\big)^{1/2}+2^{-cL}\sqrt{\log n}\Big).$$

*Proof.* Almost surely $0$ is a regular value of $f$ and $N_L=\int_X\psi_x^L(f)dx$. $N_L$ is a function of $f/|f|$ that is invariant under rotations and under $f\mapsto-f$. Therefore $J_qN_L=0$ for odd $q$, and $J_2N_L=\langle Mf,f\rangle-\operatorname{tr}M$ with a symmetric operator $M$ that commutes with $SO(3)$, so $M=\beta I$ by irreducibility, and $\beta\,\mathbb E(|f|^2-2n-1)^2=\mathbb EN_L(|f|^2-2n-1)=0$, since $|f|$ and $f/|f|$ are independent. (This is known: L. Gass, D. Marinucci, G. Peccati, F. Pistolato, M. Stecconi, arXiv:2512.17076, Corollaries 2.18–2.20.) Hence $N_L-\mathbb EN_L=J_{\ge4}N_L$.

Let $K_0=\lceil C_2L\rceil$, $K_i=2^iK_0$, $\Delta_0(x)=\mathbb E[\psi_x^L|\mathcal G_{K_0}^x]$ and $\Delta_i(x)=\mathbb E[\psi_x^L|\mathcal G^x_{K_i}]-\mathbb E[\psi_x^L|\mathcal G^x_{K_{i-1}}]$, $i\ge1$. As $\mathcal G^x_K$ contains all information for $K\ge n$, the sum $\psi_x^L=\sum_i\Delta_i(x)$ is finite. By Lemma 4.3(c) and Corollary 4.5, $\|\Delta_0\|_2\le CL^{-2}m_n^\circ(L)$ and $\|\Delta_i\|_2\le C2^{-K_{i-1}/12}$ for $i\ge1$. By Corollary 3.3 and the Cauchy–Schwarz inequality,
$$|\mathbb EJ_{\ge4}\Delta_i(x)J_{\ge4}\Delta_i(y)|\le\min\big(1,C_1K_iD(x,y)^{-1/2}\big)^4\|\Delta_i\|_2^2 .$$
With Lemma 3.4, and since $\|\Delta_i(x)\|_2$ does not depend on $x$,
$$\Big\|\int_XJ_{\ge4}\Delta_i(x)dx\Big\|_2\le Cn\,K_i^2\Big(1+\log^+\frac n{K_i^2}\Big)^{1/2}\|\Delta_i\|_2 .\tag{5.1}$$
Sum over $i$. The term $i=0$ gives $CnL^2\cdot L^{-2}m_n^\circ(L)(1+\log^+\frac n{L^2})^{1/2}$. The terms $i\ge1$ give at most $Cn\sqrt{\log n}\sum_{i\ge1}K_i^22^{-K_{i-1}/12}\le Cn\sqrt{\log n}\,2^{-cL}$. $\square$

*Proof of Theorem A.* Let $n$ be large, let $L_1$ be the dyadic number with $L_1\le\sqrt n<2L_1$, and write $N(f_n)=\sum_{L\le L_1}N_L+N_>$, $N_>=\sum_\gamma(1-\chi(\operatorname{diam}\gamma/L_1))$. Every component counted in $N_>$ has a diameter $>L_1$ and hence a length $>2L_1>\sqrt n$. A great circle that is not contained in $\{f=0\}$ meets $\{f=0\}$ in at most $2n$ points, so by Crofton's formula the total length of $\{f=0\}$ is at most $2\pi\nu n\le Cn^2$. So $0\le N_>\le Cn^{3/2}$. By Lemma 5.1 and $m_n^\circ(L)\le CL$ (Lemma 4.3(c)),
$$\|N(f_n)-\mathbb EN(f_n)\|_2\le Cn\sum_{L\le L_1}L\Big(1+\log\frac n{L^2}\Big)^{1/2}+Cn\sqrt{\log n}+Cn^{3/2}\le Cn^{3/2},$$
because with $L=2^{-i}L_1$ the first sum is at most $C\sqrt n\sum_{i\ge0}2^{-i}(1+i)^{1/2}$. $\square$

---

## 6. Proof of Theorem C

If $\gamma\subset B(x,3L)$ is a closed nodal curve of $f$ on $X$ with $\frac L2<\operatorname{diam}\gamma<2L$, then $\gamma/\nu$ is a component of $\{f_n=0\}$ in a disc of radius $3L/\nu\le4L/n$ with a diameter between $\frac L{2\nu}\ge\frac L{4n}$ and $\frac{2L}\nu\le\frac{4L}n$. So $m_n^\circ(L)\le m_n(L)$ for $L\ge2$. That $m_n(L)\le CL$ is proved as in Lemma 4.3(c): such a component has length $\ge\frac L{2n}$.

Let $L_2$ be the largest dyadic number $\le n/40$. As in the proof of Theorem A, $N(f_n)=\sum_{L\le L_2}N_L+N_>'$ with $0\le N_>'\le Cn^2/L_2\le Cn$. For $L\le\sqrt n$ use Lemma 5.1. For $\sqrt n<L\le L_2$ use $\|N_L\|_2\le|X|\,\|\psi_x^L(f)\|_2\le Cn^2L^{-2}m_n^\circ(L)$. Therefore
$$\|N(f_n)-\mathbb EN(f_n)\|_2\le C\,n\sum_{L\le\sqrt n}m_n^\circ(L)\Big(1+\log\frac n{L^2}\Big)^{1/2}+C\,n^2\!\!\sum_{\sqrt n<L\le L_2}\!\!L^{-2}m_n^\circ(L)+Cn\sqrt{\log n} .\tag{6.1}$$
If $m_n(L)\le AL^a$ with $0<a\le1$, both sums are geometric up to the logarithm and dominated by $L\approx\sqrt n$: the right side is at most $C_aA\,n^{1+a/2}$. If $a=0$, the first sum has at most $C\log n$ terms, each at most $CA\sqrt{\log n}$, and the second one is at most $CA/n$. So the right side is at most $CAn(\log n)^{3/2}$. $\square$

---

## 7. The random plane wave: Theorem B

In this section $n=\infty$. $\Lambda_L(E)$ is the length of the part of $\{g=0\}\cap E$ that belongs to closed nodal curves of diameter in $(\frac L2,2L)$, $L$ dyadic, and
$$p_L=\|\Lambda_L(B(0,1))\|_2 .$$

**Lemma 7.1.** $\sum_Lp_L^2\le C$. In particular $p_L\to0$ as $L\to\infty$. For $L\ge2$, $m_\infty^\circ(L)\le CL\,p_L$ and $\|\psi_x^L(g)\|_2\le CL^{-1}p_L$.

*Proof.* A closed nodal curve belongs to at most two of the classes. So $\sum_L\Lambda_L(E)\le2\Lambda(g;E)$ and $\sum_Lp_L^2=\mathbb E\sum_L\Lambda_L(B(0,1))^2\le4\mathbb E\Lambda(g;B(0,1))^2\le C$ by Lemma 4.1. A curve in the definition of $m^\circ_\infty(L)$ has length $>L$, so $m_\infty^\circ(L)\le L^{-1}\|\Lambda_L(B(x,3L))\|_2\le CLp_L$ by Minkowski's inequality, covering $B(x,3L)$ with $CL^2$ unit discs. Use Lemma 4.3(c). $\square$

**Lemma 7.2 (second chaos).** Let $\sigma_k=\sigma_k^L=\mathbb E[\psi_0^L(g)(|a_k(0)|^2-1)]$, $k\in\mathbb Z$. Then
(a) $J_2\psi_0^L=\frac12\sum_k\sigma_k(|a_k|^2-1)$, $\frac12\sum_k\sigma_k^2=\|J_2\psi_0^L\|_2^2$, and $\mathbb EJ_2\psi_0^LJ_2\psi_y^L=\frac12\sum_{k,l}\sigma_k\sigma_lJ_{k-l}(|y|)^2$;
(b) $|\sigma_k|\le C2^{-|k|/12}$ for $|k|>C_2L+1$;
(c) $\sum_k\sigma_k=0$.

*Proof.* (a) By rotation about $0$, $\mathbb E[\psi_0^L:\!\overline{a_k}\,\overline{a_{k'}}\!:]=0$ unless $k'=-k$, and $\overline{a_k}\,\overline{a_{-k}}=(-1)^k|a_k|^2$. This gives the first formula. Since $\operatorname{Cov}(|a_k(0)|^2,|a_l(y)|^2)=|\mathbb Ea_k(0)\overline{a_l(y)}|^2+|\mathbb Ea_k(0)a_l(y)|^2=J_{k-l}(|y|)^2+J_{k+l}(|y|)^2$ (in the adapted frames; $|a_k|$ does not depend on the frame) and $\sigma_{-l}=\sigma_l$, the other two follow.
(b) $\sigma_k=\mathbb E\big[(\psi_0^L-\mathbb E[\psi_0^L|\mathcal G_{|k|-1}])(|a_k|^2-1)\big]$; use Corollary 4.5.
(c) Let $g'$ be an independent copy of $g$, $s\in(0,\frac12)$ and $m\ge C_2L$. $g+\sqrt sg'$ has the law of $\sqrt{1+s}\,g$, so $\mathbb E\psi_0^L(g+\sqrt sg')=\mathbb E\psi_0^L(g)$ by Lemma 4.3(d). Lemma 4.4 for $u=(g+\sqrt sg')/\sqrt{1+s}$ and $u'=(g+\sqrt sg'_{\le m})/\sqrt{1+s}$ gives, as in Corollary 4.5, $|\mathbb E\psi_0^L(g+\sqrt sg'_{\le m})-\mathbb E\psi_0^L(g)|\le C2^{-m/12}$. The law of $g+\sqrt sg'_{\le m}$ has a density $\varrho_s$ with respect to the law of $g$, the product over the $2m+1$ real standard Gaussian coordinates of the modes $|k|\le m$ of the density ratios of $N(0,1+s)$ and $N(0,1)$. The chaos components of $\varrho_s$ of order $1$ and $2$ are $0$ and $\frac s2\sum_{|k|\le m}(|a_k|^2-1)$, and $\|\varrho_s\|_2^2=(1-s^2)^{-(2m+1)/2}$, so $\|\varrho_s-1-\frac s2\sum_{|k|\le m}(|a_k|^2-1)\|_2^2=(1-s^2)^{-(2m+1)/2}-1-\frac{(2m+1)s^2}2\le C(ms^2)^2$ if $ms^2\le1$. Hence $\frac s2|\sum_{|k|\le m}\sigma_k|\le C2^{-m/12}+Cms^2$. Put $s=2^{-m/24}$ and let $m\to\infty$. $\square$

**Lemma 7.3.** Let $R\ge1$, $L\le\sqrt R$ dyadic and $\tilde N_L=\int_{B_R}\psi_x^L(g)dx$. Then $J_q\tilde N_L=0$ for odd $q$ and
$$\|J_{\ge4}\tilde N_L\|_2\le CR\big(m_\infty^\circ(L)(1+\log^+\tfrac R{L^2})^{1/2}+2^{-cL}(1+\log R)^{1/2}\big),$$
$$\|J_2\tilde N_L\|_2\le CR\big(m_\infty^\circ(L)+(1+\log R)^{1/2}(L^{-1/2}m_\infty^\circ(L)+2^{-cL})\big).$$

*Proof.* The statement about odd $q$ follows from $\psi_x^L(-u)=\psi_x^L(u)$. The first estimate is proved as Lemma 5.1, with $\int_{B_R}$ instead of $\int_X$ and the second part of Lemma 3.4.
*The second chaos.* Let $\|\psi^L\|$ denote $\|\psi_0^L(g)\|_2\le CL^{-2}m_\infty^\circ(L)$, $K_0=\lceil C_2L\rceil+1$ and $\Gamma(D)=\mathbb EJ_2\psi_0^LJ_2\psi_y^L$, $D=|y|$. Let $\mathsf T=\sqrt L\,\|\psi^L\|+2^{-cL}$ with a small absolute $c$. By Lemma 7.2(a),(b) and Cauchy–Schwarz for $|k|\le K_0$,
$$\sum_k|\sigma_k|\le C\mathsf T,\qquad\sum_kk^2|\sigma_k|\le CL^2\mathsf T .$$
Let $D_0=4K_0^2/c_0$ and $D\ge D_0$, and let $K$ be the integer part of $\frac12\sqrt{c_0D}$, so $K\ge K_0$. In Lemma 7.2(a) the terms with $|k|>K$ or $|l|>K$ contribute at most $C\mathsf T\sum_{|k|>K}|\sigma_k|\le C\mathsf T2^{-K/12}\le C\mathsf T^2D^{-2}$, if $c$ is small. In the other terms use (3.2). By Lemma 7.2(c), $|\sum_{|k|\le K}\sigma_k|=|\sum_{|k|>K}\sigma_k|\le C2^{-K/12}$, so the non-oscillating main term is negligible, too:
$$\Gamma(D)=\frac{\mathsf s^2}{2\pi D}\sin2D+O\big(L^2\mathsf T^2D^{-2}\big),\qquad\mathsf s=\sum_k(-1)^k\sigma_k,\quad|\mathsf s|\le C\mathsf T\qquad(D\ge D_0).$$
Now $\|J_2\tilde N_L\|_2^2=\iint_{B_R\times B_R}\Gamma(|x-y|)dxdy$. The part $|x-y|\le D_0\le CL^2$ is at most $CR^2L^4\|\psi^L\|^2\le CR^2m_\infty^\circ(L)^2$. In the part $|x-y|>D_0$ the oscillating term gives, in polar coordinates around $x$ (the disc $B_R$ is convex), $\int_{B_R}dx\int_0^{2\pi}d\varphi\int_{D_0}^{r_x(\varphi)}\frac{\mathsf s^2}{2\pi}\sin2r\,dr$ (or $0$ if $r_x(\varphi)<D_0$), which is at most $CR^2\mathsf T^2$ in modulus; the error term gives at most $CR^2L^2\mathsf T^2(1+\log R)$. Finally $L^2\mathsf T^2\le C(L^3\|\psi^L\|^2+L^22^{-2cL})\le C(L^{-1}m_\infty^\circ(L)^2+2^{-cL})$. $\square$

*Proof of Theorem B.* Let $R$ be large and $L_1$ dyadic with $L_1\le\sqrt R<2L_1$. Then $N(R)=\sum_{L\le L_1}N_L+N_>$, where $N_L=\sum_{\gamma\subset B_R}\chi_L(\operatorname{diam}\gamma)$ and $N_>=\sum_{\gamma\subset B_R}(1-\chi(\operatorname{diam}\gamma/L_1))$, the sums over the components $\gamma\subset B_R$ of $\{g=0\}$; almost surely these are closed nodal curves.

*(i) Large components.* Every $\gamma$ counted in $N_>$ has $\frac L2<\operatorname{diam}\gamma\le L$ for some dyadic $L\ge2L_1$, and length $>L$. So by Minkowski's inequality
$$\|N_>\|_2\le\sum_{L\ge2L_1}L^{-1}\|\Lambda_L(B_R)\|_2\le CR^2\sum_{L\ge2L_1}L^{-1}p_L\le CR^{3/2}\sup_{L>\sqrt R}p_L .$$
*(ii) The boundary.* $|N_L-\tilde N_L|\le\#\{\gamma:\ \chi_L(\operatorname{diam}\gamma)>0,\ \gamma\subset\{R-4L<|x|<R+4L\}\}$, because $\int_{B_R}w_\gamma^L(x)dx$ is $1$ if $\gamma\subset B_{R-L}$ and $0$ if $\gamma\cap B_{R+L}=\emptyset$. For $L\ge2$ the $L^2$ norm of this number is at most $L^{-1}\cdot CRL=CR$, by Lemma 4.1; for $L=1$ it is at most $CR$ by Lemma 4.2. The sum over $L\le L_1$ is $\le CR(1+\log R)$.
*(iii) The main part.* By Lemma 7.3 and $m_\infty^\circ(L)\le CLp_L$ ($L\ge2$), $p_L\le C$,
$$\sum_{L\le L_1}\|\tilde N_L-\mathbb E\tilde N_L\|_2\le CR\sum_{2\le L\le L_1}Lp_L\Big(1+\log\frac R{L^2}\Big)^{1/2}+CR(1+\log R)^{1/2}\Big(1+\sum_{L\le L_1}L^{1/2}\Big).$$
With $L=2^{-i}L_1$ the first term is at most $CR^{3/2}\sum_{i\ge0}2^{-i}(1+i)^{1/2}p_{2^{-i}L_1}$ (with $p_{L}:=0$ for $L<1$), and the second one is at most $CR^{5/4}(1+\log R)^{1/2}$.

Together $\|N(R)-\mathbb EN(R)\|_2\le CR^{3/2}$ for all $R\ge1$, since $p_L\le C$ (for bounded $R$, $N(R)\le C$ by Lemma 4.2). As $p_L\to0$, dominated convergence shows that the first term in (iii) and the bound in (i) are $o(R^{3/2})$; so $R^{-3}\operatorname{Var}N(R)\to0$. $\square$

*Remark.* For $f_n$ the same argument gives $\operatorname{Var}N(f_n)=o(n^3)$ if almost surely $g$ has no unbounded nodal component (Question 5 on the sheet of N225): then $\sup_{L\ge M}m_n^\circ(L)/L$ is small for large $M$ and $n\ge n(M)$, because the nodal length in a unit disc that belongs to components of diameter $\ge M$ converges in $L^2$ as $n\to\infty$ (local convergence of $f_n$ to $g$). Without this input one has to exclude that nodal components of $f_n$ of diameter $\approx n^{-1/2}$ correspond to unbounded components of $g$.

---

## 8. Match with the sheets, literature, novelty

*N096* conjectures $\operatorname{Var}N(f_n)=n^{2+o(1)}$; goal (a) is an upper bound $n^{4-\sigma}$ with $\sigma$ as large as possible. Theorem A gives $\sigma=1$; before, every $\sigma<\frac23$ was known (this project), $\sigma=\frac12$ (this project, $n^{7/2}$) and $\sigma=\frac2{15}$ (Nazarov–Sodin 2009). Theorem C reduces the upper half of the conjecture to a bound for the number of components of diameter $\approx L/n$ in a disc of radius $\approx L/n$, which is a form of problem N091. *N225, Question 2* asks for the asymptotics of the variance of $N(R;F)$; for the random plane wave Theorem B improves $R^{10/3+\gamma}$ to $o(R^3)$. *N088* is not settled; Theorem A gives the upper bound $Cn^3$ there.

*What was known.* F. Nazarov, M. Sodin (Amer. J. Math. 131 (2009) 1337–1357): $n^{4-2/15}$. D. Beliaev, M. McAuley, S. Muirhead (Ann. Inst. H. Poincaré Probab. Stat. 61 (2025) 713–745, Corollary 2): $R^{7/2}$ for the plane wave at all levels, by a covariance formula and absolute values of the covariance; the chaos of order $2$ is not separated there, and the bound uses $|J_0|$ and not $J_0^4$. This project: $n^{10/3+\gamma}$ and $R^{10/3+\gamma}$, by concentration of measure (problems N087, N096, N225). D. Beliaev, M. McAuley, S. Muirhead (Probab. Math. Phys. 3 (2022) 105–144): lower bound $cR^3$ at most levels $\ell\ne0$. The vanishing of the second chaos for invariant functionals: arXiv:2512.17076.

*New as far as we can tell:* Theorems A, B, C; the decomposition of the count by the size of the components combined with the truncation to $CL$ modes and the bound $\min(1,CLD^{-1/2})$ for the correlation of two local functionals of range $L$. The proof does not use concentration of measure, covariance formulas for topological events, or two-point Kac–Rice formulas. *Searches:* those of `catalog/recheck/sweep2_C2.md` (21 December 2026) for N088, N096, N225, which include the works citing Nazarov–Sodin 2020 and Kurlberg–Wigman; the full texts of arXiv:2303.07823 (its bound for the plane wave is $cR^{7/2}$, called there the best known), 2601.04002, 1908.10708 and 2501.07356 were searched on 22 December 2026 and contain no better upper bound for component counts of the plane wave. In 1908.10708, Question 2.26 asks for the order of the variance at the level $0$, and Conjecture 2.22 implies that it is of lower order than $R^3$ there; Theorem B proves this.

*Sharpness of the method.* At a level $\ell\neq0$ the second chaos does not vanish and has variance of exact order $n^3$; the same proof gives the upper bound $n^3$ there. At the level $0$ the loss is only in the bound $m_n(L)\le CL$ for $L\approx\sqrt n$.

## 9. Steps an auditor should attack hardest

1. Corollary 3.3 with $K\approx L$: two functionals of range $L$ at a distance between $L$ and $L^2$ may be fully correlated; the bound is trivial there. The integral over this region gives the main term $n^2L^4\|\psi^L\|_2^2$.
2. Lemma 5.1: the chaoses of order $1,2,3$ vanish for $N_L=\int\psi^L_x$, not for $\psi_x^L$. The invariance of $N_L$ (a function of the diameters of the components only) is essential.
3. Lemma 4.3(c): $\|\psi^L\|_2\le CL^{-1}$ needs the second moment of the nodal length.
4. Corollary 4.5: truncation error for $K\ge C_2L$, uniformly in $L\le\sqrt n$; $f_{\le K}$ is again a spherical harmonic of degree $n$, so Lemma 4.2 applies to it.
5. Lemma 7.2(c) and Lemma 7.3: cancellation in the second chaos in the plane, for each $L$ separately; the uniformity in $L\le\sqrt R$ of the error $L^2\mathsf T^2D^{-2}$.
6. Lemma 7.1: $\sum_Lp_L^2<\infty$. Unbounded nodal components of $g$ (if any) do not matter, since $N(R)$ counts only components contained in $B_R$.

## 10. Proposed text for the sheets

For N096 (and, with the obvious changes, N088 and N225):

```latex
\begin{quote}
\textbf{Theorem.} There is an absolute constant $C$ such that the number $N(f_n)$ of nodal components (equivalently, nodal domains) of
the random spherical harmonic of degree $n$ satisfies $\operatorname{Var}N(f_n)\le Cn^3$ for all $n\ge1$; that is, goal (a) holds with
$\sigma=1$. For the random plane wave, the number $N(R)$ of nodal components contained in the disc of radius $R$ satisfies
$\operatorname{Var}N(R)=o(R^3)$ as $R\to\infty$.

\noindent\textbf{Reduction.} For $1\le L\le n/40$ let $m_n(L)$ be the $L^2$ norm of the number of nodal components of $f_n$ that are
contained in a fixed disc of radius $4L/n$ and have diameter between $\frac L{4n}$ and $\frac{4L}n$ (always $m_n(L)\le CL$). If
$m_n(L)\le AL^a$ for all these $L$, with some $a\in[0,1]$, then $\operatorname{Var}N(f_n)\le C_aA^2n^{2+a}$ for $a>0$ and
$\operatorname{Var}N(f_n)\le CA^2n^2(\log n)^3$ for $a=0$. In critical percolation the corresponding quantity is bounded.
\end{quote}
\noindent\emph{Mechanism.} Split the components by diameter, $L/n$ with $L=1,2,4,\dots$. The number of components of size $L$ is the
integral of a local functional that depends, up to exponentially small errors, on $CL$ Fourier--Bessel modes of the field at a point.
Two such functionals at distance $D/n$ have correlation at most $(CL/\sqrt D)^q$ in the chaos of order $q$, and the chaoses of order
$1,2,3$ vanish by invariance. Since a disc of radius $3L/n$ contains $O(L)$ such components (nodal length), the variance of their number
is at most $Cn^2L^2(1+\log\frac n{L^2})$ for $L\le\sqrt n$, and there are at most $Cn^{3/2}$ larger components. In the plane the nodal length per unit area that belongs to
components of diameter about $L$ is square summable over $L=1,2,4,\dots$, which gives $o(R^3)$. \emph{Open:} the conjectured order
$n^{2+o(1)}$; by the reduction the upper half is a statement about large nodal components (problem N091).
```

---

## Errata after the audit (22 December 2026, PT)

The text above is the audited version (md5 462c9e57a3b615ca1e9f723850774ad1). F = item of `audit_hostile_A.md`, Section 5. No statement and no proof changes; these corrections replace the sentences in question, also in Section 10. The texts on the sheets are new ones.

- **E1 (F1; Section 1, comment (i)).** Read: for the levels $|\ell|\ge1$ the variance of the number of components of $\{g=\ell\}$ in rectangles of size $R$ is known to be at least $cR^3$ (Beliaev-McAuley-Muirhead 2022, Corollary 2.17), and this order is expected for most levels. (Since then: `targets/level-count-clt` has the exact asymptotics at every level $\ell\ne0$ at which the mean density has a non-zero derivative.)
- **E2 (F2; Section 8).** Conjecture 2.22 of the 2022 paper allows a finite, possibly empty set of anomalous levels; it does not imply that $0$ is one of them. Question 2.23 (1) there asks whether this set is non-empty; by Theorem B the level $0$ belongs to it for the level-set count. The components are counted in rectangles there; the proof of Theorem B works for the dilates of a bounded convex domain.
- **E3 (F3; Sections 8, 10).** Credit: M. McAuley, S. Muirhead, arXiv:2501.14707, expanded the number of clusters of the Gaussian free field on $\mathbb Z^d$, $d\ge3$, in Wiener chaoses and found that the leading term cancels at the symmetric level.
- **E4 (F4; Section 7, last remark; Section 8, "Sharpness of the method").** The remark on $o(n^3)$ and the claims about levels $\ell\ne0$ are not proved here. For $\ell\neq0$ see `targets/level-count-clt`; for the nodal level see E5.
- **E5 (exponents superseded).** The bounds $Cn^3$, $CR^3$, $o(R^3)$ and the exponent $2+a$ in Theorem C are improved to $Cn^{5/2}$, $CR^{5/2}$ and $\max(2,\frac32+a)$ (up to logarithms for $a\le\frac12$), with two independent proofs: `blind_reconstruction_B.md` and Section 2 of `targets/nodal-large-components/audit_lead_variance.md`. Only the estimate of the correlations (Corollary 3.3, Lemma 3.4) changes. See `AUDIT.md`.
