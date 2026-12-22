Curated by Paata Ivanisvili

# Boundary points near which a harmonic function changes sign: dimension larger than $d-2$ in Lipschitz domains with small constant, infinite $(d-2)$-measure in $C^1$ domains

- **Problem.** Follow-up to N099 (catalog P132-Q1). J. M. Gallegos [G], "Further questions", first item: *"Is it true that $\dim_{\overline{\mathcal M}}\mathcal S'_\Sigma(u)\cap K$ is at most $d-2$ for any compact $K\subset\Sigma$ ($\epsilon_1\equiv1$)? What about the (slightly) easier case where $\Omega$ is a $C^1$ domain?"* The second sentence was answered positively for harmonic functions in `targets/boundary-singular-set-dimension` (verified). Here the first sentence is answered: **no**, for every $d\ge3$ and every positive bound for the Lipschitz constant. The same construction shows that in $C^1$ domains the $(d-2)$-dimensional measure can be infinite, so the bound $d-2$ for the dimension cannot be improved to finite measure.
- **Time (PT).** Tuesday 22 December 2026, 03:05–04:00.
- **STATUS: PROVED (constructor's proof, not yet audited).**
- **Not claimed.** The sharp dependence of the dimension on the Lipschitz constant; any modulus of continuity other than the one in Remark 2; non-rectifiability; explicit constants.

## Claims

> **Setting.** $d\ge3$, $y=(y',y_d)$. For a Lipschitz function $f:\mathbb R^{d-1}\to\mathbb R$ let $\Omega_f=\{|y|<1,\ y_d>f(y')\}$, $S_f=\{|y|<1,\ y_d=f(y')\}$. For $h\in C(\overline{\Omega_f})$, harmonic in $\Omega_f$, $h\not\equiv0$, $h=0$ on $S_f$, let
> $$\mathcal Z(h)=\{p\in S_f\cap B_{1/4}:\ h\text{ has a zero in }\Omega_f\cap B(p,r)\text{ for every }r>0\}.$$
>
> **Theorem 1.** There are $c>0$ and $\tau_0>0$ depending only on $d$ such that for every $\tau\in(0,\tau_0]$ there are $f$ with $\operatorname{Lip}f\le\tau$ and $h$ as above with
> $$\underline{\dim}_M\,\mathcal Z(h)\ \ge\ d-2+\frac{c\,\tau^2}{\log(1/\tau)}\ >\ d-2 .$$
>
> **Theorem 2.** For every $\tau>0$ there are $f\in C^1(\mathbb R^{d-1})$ with $|\nabla f|\le\tau$ and $h$ as above with $\mathcal H^{d-2}(\mathcal Z(h))=\infty$.

($\underline{\dim}_M$ is the lower Minkowski dimension. By the verified companion result $\overline{\dim}_M\mathcal Z(h)\le d-2$ in $C^1$ domains and $\le d-2+\varepsilon(d,\tau)$ for Lipschitz constant $\tau$, $\varepsilon(d,\tau)\to0$. For $C^{1,\mathrm{Dini}}$ domains the measure is finite, Kenig–Zhao.)

## 0. Idea

Let $d=3$ and start with $h_0=y_1y_3$ in the half-space; $\mathcal Z(h_0)$ is a line. Put a row of small bumps of height $\tau\sigma$ and width $\sigma/2$ on the boundary, on one side of the line, at distance $1.5\sigma$ from it and with period $4\sigma$ along it. To first order the line $\mathcal Z$ is replaced by the curve $y_1=\tau\sigma\,\psi(y_2/\sigma)$, where $\psi$ is a nonconstant periodic function. So its length grows by a factor $1+c\tau^2$. The boundary is flat near the new curve, so at a much smaller scale the curve is again a line and $h$ is again of the form $y_1y_3$. We repeat this at the scales $\sigma_k=s\,\sigma_{k-1}$ with $s\approx c\tau$. The bumps of different generations have disjoint supports, so the Lipschitz constant stays $\le\tau$. After $k$ steps the curve has length $\ge(1+c\tau^2)^k$ and is smooth at the scale $\sigma_k$; hence the dimension is at least $1+\log(1+c\tau^2)/\log(1/s)$. If the heights are $\tau_k\sigma_k$ with $\tau_k\to0$ and $\sum\tau_k^2=\infty$, the boundary is $C^1$ and the length is infinite. The estimates are uniform in $k$ because the doubling index at points of $\mathcal Z(h)$ stays between the values for the degrees $\frac32$ and $\frac52$ at all scales.

## 1. Quoted results (all verified in this project) and conventions

$d=3$ in Sections 1–5. $B'(p',r)$ are discs in $\mathbb R^2$; a point $p'\in\mathbb R^2$ is identified with $(p',0)$. $C\ge1$, $c>0$ are absolute constants that may change from line to line; numbered constants are fixed. A domain $D$ is $\tau$-flat in $B(p,s)$ if in an orthonormal frame centred at $p$ it is the region above the graph of a function $g$, $g(0)=0$, $\operatorname{Lip}g\le\tau$, inside $B(p,s)$. $H_u(p,r)=\int_{B(p,r)\cap D}u^2$, $N_u(p,r)=\log(H_u(p,2r)/H_u(p,r))$.

- **(Q1)** (`boundary-singular-set-dimension`, Lemma 2.2, $d=3$.) There are $\theta,\tau_1>0$: if $D$ is $\tau_1$-flat in $B(p,2r)$, $u\in C(\overline D)$, $u\not\equiv0$, is harmonic in $D$, $u=0$ on $\partial D\cap B(p,2r)$ and $N_u(p,r)\le6\log2$, then $u$ has no zero in $D\cap B(p,\theta r)$.
- **(Q2)** (`boundary-doubling-modulus`, Lemma 4, $d=3$, $k=2$, $\mu_2=8\log2$.) There is $c_1>0$: if $D$ is $\tau$-flat in $B(p,64r_0)$, $\tau\le c_1$, $u$ is as in (Q1) with $u=0$ on $\partial D\cap B(p,64r_0)$, and $N_u(p,r_0)\le8\log2-\frac12$, then $N_u(p,2^{-i}r_0)\le8\log2$ for all $i\ge0$.
- **(Q3)** Let $\nu(\gamma)$ be the exponent of the positive homogeneous harmonic function $|y|^{\nu}\Phi(\theta)$ in the circular cone $K=\{\theta<\gamma\}$, zero on $\partial K$ ($\theta$ = angle with $e_3$); $|y|^{-1-\nu}\Phi$ is harmonic in $K$ as well. $\nu$ is continuous and $\nu(\frac\pi2)=1$.

## 2. The class of domains; uniform local structure

For $\tau>0$ let $\mathcal G_\tau$ be the set of all $f:\mathbb R^2\to[0,\infty)$ with $\operatorname{Lip}f\le\tau$ and $f(y')=0$ for $|y'|\ge\frac34$. Let $\tau\le\frac1{10}$. If $|y|=1$ and $y_3=f(y')$, then $f(y')=0$; so there is a unique $h_f\in C(\overline{\Omega_f})$, harmonic in $\Omega_f$, with
$$h_f=0\ \text{ on }\overline{S_f},\qquad h_f=y_1y_3\ \text{ on }\partial\Omega_f\cap\{|y|=1\}.$$
We extend $h_f$ by $0$. $M_f(p,r)=\sup_{B(p,r)}|h_f|$. $Z(f)$ is the set of all $p\in S_f$ such that $h_f$ has a zero in $\Omega_f\cap B(p,r)$ for all $r>0$.

**Lemma 2.1.** There are $\tau_0,c,C>0$ such that for $\tau\le\tau_0$, $f\in\mathcal G_\tau$, $h=h_f$, $M=M_f$:
(a) $|h-y_1y_3|\le\tau$ in $\Omega_f$; $M(p,2^{-8})\ge c$ for $p\in S_f$, $|p'|\le\frac12$.
(b) If $p\in Z(f)$, $|p'|\le\frac12$, then $6\log2<N_h(p,r)\le8\log2$ for $0<r\le2^{-8}$.
(c) If $p\in Z(f)$, $|p'|\le\frac12$ and $0<r\le\rho\le2^{-8}$, then $c\,(\frac\rho r)^{3/2}\le\frac{M(p,\rho)}{M(p,r)}\le C(\frac\rho r)^{5/2}$.

*Proof.* (a) On $S_f$ we have $|y_1y_3|\le f\le\tau$ (as $f=0$ for $|y'|\ge\frac34$ and $\operatorname{Lip}f\le\tau$), so (a) is the maximum principle. (b) The lower bound is (Q1). For the upper bound let $2^{-9}\le r_0\le2^{-8}$. Let $q=(p',0)$. For $h_0=y_1y_3$ in the half-space $\int_{B(q,r)\cap\{y_3>0\}}h_0^2=\alpha p_1^2r^5+\beta r^7$ with $\alpha,\beta>0$, so the index of $h_0$ at $q$ is at most $7\log2$. By (a), and because $\Omega_f$ and the half-space differ in the unit ball by a set of volume $O(\tau)$, $N_h(p,r_0)\le7\log2+C\tau\le8\log2-\frac12$. Now (Q2) applies, since $\Omega_f$ is $\tau$-flat in $B(p,\frac14)$ and $h=0$ on $S_f$. Every $r\le2^{-8}$ has the form $2^{-i}r_0$. (c) $M(p,r)^2\le Cr^{-3}H_h(p,2r)$ (subharmonicity of $h^2$) and $H_h(p,r)\le Cr^3M(p,r)^2$. By (b), $H_h(p,2^jr)/H_h(p,r)$ lies between $2^{6j}$ and $2^{8j}$ if $2^jr\le2^{-7}$. $\square$

**Lemma 2.2 (degree 2 at all scales).** For every $\delta\in(0,\frac12)$ there is $\tau(\delta)>0$ such that for $\tau\le\tau(\delta)$, $f\in\mathcal G_\tau$, $p\in Z(f)$, $|p'|\le\frac38$, $0<r\le2^{-9}$ there are a unit vector $e\in\mathbb R^2$ and $a>0$ with
$$|h_f(p+x)-a\,x_3(e\cdot x')|\le\delta\,ar^2\qquad(|x|\le r,\ p+x\in\Omega_f).\tag{2.1}$$
If also $q\in Z(f)$ and $|q-p|\le\frac r2$, then $|e\cdot(q'-p')|\le C\sqrt\delta\,r$.

*Proof.* If (2.1) is false for some $\delta$, there are $\tau_i\to0$, $f_i\in\mathcal G_{\tau_i}$, $p_i$, $r_i$ for which it fails. Let $u_i(x)=h_{f_i}(p_i+r_ix)/M_{f_i}(p_i,r_i)$. *Case $r_i\to0$.* By Lemma 2.1(c) $|u_i(x)|\le C(1+|x|)^{5/2}$ for $|x|\le2^{-8}/r_i$. By the uniform exterior cone condition the $u_i$ are equicontinuous on compact sets, so a subsequence converges locally uniformly to $v$, harmonic in $\{x_3>0\}$, zero in $\{x_3\le0\}$, $|v|\le C(1+|x|)^{5/2}$. The odd extension of $v$ is a polynomial of degree at most $2$: $v=\alpha x_3+\beta x_3(e\cdot x')$. By Lemma 2.1(c) $\sup_{B_\rho}|v|\le C\rho^{3/2}$ for $\rho\le1$, so $\alpha=0$; and $\sup_{B_1}|v|=1$, so $\beta\ne0$; we may take $\beta>0$. This contradicts the failure of (2.1). *Case $r_i\to r_\infty>0$, $p_i\to p$.* By Lemma 2.1(a) $u_i$ converges to a multiple of $(p_1+r_\infty x_1)x_3$, and again $p_1=0$ by Lemma 2.1(c); the same contradiction.

For the second statement let $E=|e\cdot(q'-p')|$ and suppose $E\ge K\sqrt\delta\,r$. Let $\rho=\frac EK$. For $|x|\le2\rho$ (2.1) gives $h_f(q+x)=a\,x_3\,e\cdot(q'-p'+x')+O(\delta ar^2+\tau ar^2)$, and here $|e\cdot x'|\le\frac{2E}K$. The error is at most $\frac CKa\rho E$ if $\tau\le\delta$, because $\delta r^2\le E^2K^{-2}=\rho EK^{-1}$. So $N_{h_f}(q,\rho)\le5\log2+\frac CK<6\log2$ if $K$ is a large absolute constant. This contradicts Lemma 2.1(b) for $q$. $\square$

**Corollary 2.3 (counting).** There is $\tau_0>0$ such that for $\tau\le\tau_0$, $f\in\mathcal G_\tau$, $p\in Z(f)$, $|p'|\le\frac5{16}$ and $0<\varrho\le r\le2^{-10}$ the set $Z(f)\cap B(p,r)$ is covered by $C(r/\varrho)^{5/4}$ balls of radius $\varrho$ with centres in $Z(f)$.

*Proof.* Let $\delta'=C\sqrt\delta$. By Lemma 2.2 (with $2r$ in place of $r$) the projection of $Z(f)\cap B(p,r)$ to $\mathbb R^2$ lies in the $2\delta'r$-neighbourhood of a segment of length $2r$. So $Z(f)\cap B(p,r)$ is covered by $\frac{C_2}{\delta'}$ balls of radius $20\delta'r$ with centres in $Z(f)$. Iterate with the factor $20\delta'$; if $\delta'$ is a small absolute constant, then $\frac{C_2}{\delta'}\le(20\delta')^{-5/4}$. $\square$

**Lemma 2.4 (where the boundary is flat).** Let $\tau\le\tau_0$, $f\in\mathcal G_\tau$, $p\in Z(f)$, $|p'|\le\frac38$, $0<R\le2^{-9}$ and $f=0$ on $B'(p',R)$. Then $h=h_f$ extends to a harmonic function in $B(p,R)$, odd in $y_3$, and there are $A>0$ and a unit vector $e\in\mathbb R^2$ such that $\mathcal E(x):=h(p+x)-A\,x_3(e\cdot x')$ satisfies
$$|D^j\mathcal E(x)|\le\frac{CA}R|x|^{3-j}\quad(|x|\le\tfrac R2,\ j=0,1,2,3),\qquad M_f(p,r)\le CAr^2\ \ (r\le R),\qquad M_f(p,r)\ge cAr^2\ \ (r\le R).\tag{2.2}$$
Moreover $Z(f)\cap B'(p',R)=\{q'\in B'(p',R):\partial_3h(q',0)=0\}$. There is an absolute $c_3\in(0,\frac18)$ such that $Z(f)\cap B'(p',c_3R)$ is an analytic arc through $p'$: the graph of a function with slope at most $\frac1{10}$ and curvature at most $\frac CR$ over a segment of the line $p'+e^\perp$. The unit normal of the arc at $p'$ is $e$, and $h>0$ near the arc on the side of $e$.

*Proof.* The extension is the reflection principle. Let $h(p+x)=\sum_{j\ge1}P_j(x)$ be the expansion in homogeneous harmonic polynomials, odd in $x_3$, and $M_R=M_f(p,R)$. By Lemma 2.1(c) $M_f(p,r)\le C(r/R)^{3/2}M_R$, so $P_1=0$. The harmonic polynomials of degree $2$ that are odd in $x_3$ are $x_3(b\cdot x')$, so $P_2=A\,x_3(e\cdot x')$ with $A\ge0$. By Cauchy estimates $|\sum_{j\ge3}P_j|\le C(|x|/R)^3M_R$ for $|x|\le\frac R2$. By Lemma 2.1(c) $Ar^2+C(r/R)^3M_R\ge c(r/R)^{5/2}M_R$ for $r\le\frac R2$; with $r=c'R$, $c'$ small, $AR^2\ge cM_R$. Also $AR^2\le CM_R$. This gives (2.2); the lower bound for $M_f(p,r)$, $r\le R$, follows from $\sup_{B_r}|P_2|\le C\sup_{B_r}|h(p+\cdot)|$. Let $q'\in B'(p',R)$. If $\partial_3h(q',0)\ne0$, then $h\ne0$ in $\{y_3>0\}$ near $q'$, so $q'\notin Z(f)$. If $\partial_3h(q',0)=0$, the lowest nonzero homogeneous term of $h$ at $q'$ has degree $\ge2$ and is odd in $y_3$; it takes both signs in $\{y_3>0\}$, because a positive harmonic function in the half-space with zero boundary values is a multiple of $y_3$; so $q'\in Z(f)$. Finally $F(x')=\partial_3h(p'+x',0)$ satisfies $F=A(e\cdot x'+O(|x'|^2/R))$, $\nabla F=A(e+O(|x'|/R))$, $|D^2F|\le CA/R$ for $|x'|\le\frac R2$. So for small $c_3$ the zero set of $F$ in $\{|x'|<c_3R\}$ is a graph $e\cdot x'=\varphi(e^\perp\cdot x')$ with $\varphi(0)=0$, $|\varphi'|\le\frac1{10}$, $|\varphi''|\le\frac CR$; it is connected, because $s^2+\varphi(s)^2$ is increasing in $|s|$. $\square$

## 3. Harmonic measure of a small piece of the boundary

**Lemma 3.1.** There is $\tau_0>0$ such that for $\tau\le\tau_0$, $f\in\mathcal G_\tau$, $q\in S_f$ and $0<\sigma\le1$ the harmonic measure $\omega^x$ of $S_f\cap B(q,\sigma)$ in $\Omega_f$ satisfies $\omega^x\le C(\sigma/|x-q|)^{15/8}$ for $x\in\Omega_f$. If $p\in S_f$, $D=|p-q|\ge4\sigma$ and $x\in\Omega_f\cap B(p,\frac D2)$, then
$$\omega^x\le C\Bigl(\frac{|x-p|}D\Bigr)^{7/8}\Bigl(\frac\sigma D\Bigr)^{15/8}.\tag{3.1}$$

*Proof.* Choose $\gamma\in(\frac\pi2,\frac34\pi)$ with $\nu(\gamma)\ge\frac78$ (Q3), and $\nu=\nu(\gamma)$, $u_+=|y|^\nu\Phi$, $u_-=|y|^{-1-\nu}\Phi$ in the cone $K=\{\theta<\gamma\}$. If $\tau$ is small, then $\Omega_f\subset q+K$ and $\Phi(\theta(y-q))\ge c$ for $y\in\Omega_f$, $q\in S_f$. The function $C\sigma^{1+\nu}u_-(x-q)$ is harmonic and positive in $\Omega_f$ and $\ge1$ on $\Omega_f\cap\partial B(q,\sigma)$; so it majorizes $\omega^x$ in $\Omega_f\setminus B(q,\sigma)$. In $\Omega_f\cap B(p,\frac D2)$ the function $\omega^x$ vanishes on $S_f\cup\{|y|=1\}$ and is at most $C(\sigma/D)^{1+\nu}$; so it is majorized by $C(\sigma/D)^{1+\nu}D^{-\nu}u_+(x-p)$. $\square$

## 4. One generation of bumps

*The profile.* Fix a radial $\eta\in C_c^\infty(\{|\xi|<\frac14\})$, $\eta\ge0$, $\eta\not\equiv0$, $|\nabla\eta|\le1$, $\eta\le1$. For $\xi\in\mathbb R^2$ let $\beta_0(\xi)=\sum_{i\in\mathbb Z}\eta(\xi-(\frac32,4i))$ and
$$\psi(t)=\frac1{2\pi}\int_{\mathbb R^2}\frac{\beta_0(\xi)\,\xi_1}{|\xi-(0,t)|^3}\,d\xi .$$
$\psi$ is positive, smooth and has period $4$. It is not constant: by the radial symmetry of $\eta$, with $k(t)=\frac1{2\pi}\int\eta(\xi-(\frac32,0))\,\xi_1|\xi-(0,t)|^{-3}d\xi$ we have $\psi=\sum_ik(\cdot-4i)$, and the Fourier transform of $k$ does not vanish: for fixed $\xi_1>0$ the transform of $t\mapsto(\xi_1^2+t^2)^{-3/2}$ is positive, so $\hat k(\zeta)=\int m(\xi_1,\zeta)\,\xi_1\hat g_{\xi_1}(\zeta)d\xi_1$ with $m>0$ and $g_{\xi_1}=\eta(\xi_1-\frac32,\cdot)$; for $\zeta=\frac{2\pi}4$ all $\hat g_{\xi_1}(\zeta)=\int g_{\xi_1}(t)\cos\frac{\pi t}2dt\ge0$ because $g_{\xi_1}$ is supported in $|t|\le\frac14$, and they are not all zero. So the first Fourier coefficient of $\psi$ is not zero. Let $c_6=\frac14\int_0^4\psi'(t)^2dt>0$.

**Proposition 4.1.** There are absolute constants $\tau_0,c_5,c_7>0$ and $C_4$ with the following property. Let $f\in\mathcal G_{\tau_0}$, let $\Gamma\subset Z(f)$ be an analytic arc in $\{|p'|\le\frac5{16}\}$, let $0<\sigma'\le2^{-9}$ and $f=0$ on $\{y':\operatorname{dist}(y',\Gamma)<\sigma'\}$, $\operatorname{length}(\Gamma)\ge\frac14$. Let $0<\tau\le\tau_0$, $0<s\le c_5\tau$ and $\sigma=s\sigma'$. Then there are $\hat f\in\mathcal G_{\tau_0}$ and an analytic arc $\hat\Gamma\subset Z(\hat f)$ such that:
(i) $\hat f=f+b$, $b\in C_c^\infty(\mathbb R^2)$, $0\le b\le\tau\sigma$, $|\nabla b|\le\tau$, $|D^2b|\le C\tau/\sigma$, $\operatorname{supp}b\subset\{\sigma<\operatorname{dist}(y',\Gamma)<2\sigma\}$; the supports of $b$ and $f$ are disjoint;
(ii) $\hat f=0$ on $\{y':\operatorname{dist}(y',\hat\Gamma)<\sigma\}$;
(iii) there is a homeomorphism $\Gamma\to\hat\Gamma$ that moves points by at most $C_4\tau\sigma$;
(iv) $\operatorname{length}(\hat\Gamma)\ge(1+c_7\tau^2)\operatorname{length}(\Gamma)$.

*Proof.* Let $\Gamma$ be parametrized by arc length, $\Gamma(t)$, $0\le t\le\ell$, and let $\mathbf n(t)$ be the unit normal of Lemma 2.4 (it points to the side where $h_f>0$, so it is continuous in $t$). By Lemma 2.4 with $R=\sigma'$, for each $p\in\Gamma$ the set $Z(f)\cap B'(p,c_3\sigma')$ is a flat arc with curvature $\le C/\sigma'$. So the map $(t,n)\mapsto\Gamma(t)+n\,\mathbf n(t)$ is a diffeomorphism of $[0,\ell]\times[-10\sigma,10\sigma]$ onto its image, if $s$ is small.

**4.1. The bumps.** Let $q_i=\Gamma(4\sigma i)$, $0\le i\le\frac\ell{4\sigma}$, $c_i=q_i+\frac32\sigma\,\mathbf n(4\sigma i)$ and
$$b(y')=\tau\sigma\sum_i\eta\Bigl(\frac{y'-c_i}\sigma\Bigr).$$
The supports of the terms are disjoint discs of radius $\frac\sigma4$. Their distance from $\Gamma$ lies between $1.2\sigma$ and $1.8\sigma$, so they are disjoint from $\operatorname{supp}f$. This gives (i), and $\hat f\in\mathcal G_{\tau_0}$ since $|\nabla\hat f|\le\tau_0$ almost everywhere.

**4.2. The size of the perturbation.** Let $h=h_f$, $\hat h=h_{\hat f}$ and $w=\hat h-h$ in $\Omega_{\hat f}\subset\Omega_f$. $w$ is harmonic in $\Omega_{\hat f}$, it is zero on $\partial\Omega_{\hat f}$ except on the parts $\mathfrak b_i$ of the graph over $B'(c_i,\frac\sigma4)$, where $w=-h$. Let $p\in\Gamma$, let $A=A(p)$, $e=\mathbf n$ be as in Lemma 2.4 with $R=\sigma'$. We use coordinates $X$: $y=p+\sigma X$, $X_1$ in the direction $e$, $X_2$ in the direction of the tangent, $X_3$ vertical. By (2.2)
$$h=A\sigma^2\bigl(X_1X_3+E(X)\bigr),\qquad|D^jE(X)|\le Cs|X|^{3-j}\quad(|X|\le\tfrac1{2s},\ j\le3).\tag{4.1}$$
*Claim: for every $L\ge4$ there is $C_L$ such that for small $s$ and all $x\in\Omega_{\hat f}$, $|x-p|\le L\sigma$: $|w(x)|\le C_L\tau A\sigma^2$, and the part of $w$ that comes from the $\mathfrak b_i$ with $|q_i-p|\ge L'\sigma$ is at most $C_LL'^{-1/2}\tau A\sigma^2$ for $L'\ge2L$.*

Let $D_i=|q_i-p|$, $\rho_i=\max(1,D_i/\sigma)$. By (2.2) at $q_i$, $|h|\le\tau\sigma\sup_{B(q_i,2\sigma)}|\nabla h|\le C\tau M_f(q_i,\sigma)$ on $\mathfrak b_i$. If $D_i\le2^{-10}$, Lemma 2.1(c) at $q_i$ and at $p$ gives $M_f(q_i,\sigma)\le C\rho_i^{-3/2}M_f(q_i,D_i+\sigma)\le C\rho_i^{-3/2}M_f(p,2D_i+2\sigma)\le C\rho_i^{-3/2}\rho_i^{5/2}M_f(p,\sigma)\le C\rho_iA\sigma^2$. If $D_i>2^{-10}$, then $M_f(q_i,\sigma)\le C\sigma^{3/2}$ and $M_f(p,\sigma)\ge c\sigma^{5/2}$, and we get the same bound $C\rho_iA\sigma^2$. By Lemma 3.1 (for $\hat f$; note $p\in S_{\hat f}$) the harmonic measure of $\mathfrak b_i$ at $x$ is at most $C_L\rho_i^{-7/8-15/8}$. Finally the number of $i$ with $D_i\le\rho\sigma$ is at most $C\rho^{5/4}$ for $\rho\ge1$: for $\rho\sigma\le\frac{c_3}2\sigma'$ it is $\le C\rho$, because $\Gamma\cap B'(p,\rho\sigma)$ is contained in one flat arc; for $\frac{c_3}2\sigma'<\rho\sigma\le2^{-10}$ cover $Z(f)\cap B(p,\rho\sigma)$ by $C(\rho\sigma/\sigma')^{5/4}$ balls of radius $\frac{c_3}4\sigma'$ (Corollary 2.3), each of which contains at most $C\sigma'/\sigma=\frac Cs$ points $q_i$, and $(\rho s)^{5/4}s^{-1}\le\rho^{5/4}$; for larger $\rho$ use a finite cover. So
$$|w(x)|\le C_L\tau A\sigma^2\sum_i\rho_i^{1-\frac{22}8}\le C_L\tau A\sigma^2\sum_{j\ge0}2^{\frac54j-\frac74j},$$
which converges, and the sum over $\rho_i\ge L'$ is at most $CL'^{-1/2}$.
