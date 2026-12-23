Curated by Paata Ivanisvili

# The number of small nodal components has a variance of order $n^2$ up to logarithms (N096, local part)

Constructor A, third file. Written 21 December 2026, 23:25–23:59 PT. It is independent of `constructor_A.md` and `constructor_A2.md`; what is needed from them is repeated.

**Status: PROVED (audit and blind reconstruction pending).** For every fixed $\rho$ larger than $2j$, $j=2.404\ldots$ the first zero of $J_0$, the number $N_\rho(f_n)$ of nodal components of diameter at most $\rho/n$ of the random spherical harmonic $f_n$ satisfies $c\,n^2\le\operatorname{Var}N_\rho(f_n)\le Cn^2(\log n)^5$. The lower bound also holds for the random plane wave in discs.
**Not claimed:** anything about the number $N(f_n)$ of all components (the constants depend on $\rho$), the exact power of $\log n$, limit theorems.

---

## 1. Claims

$f_n$ is the centred Gaussian random function on the unit sphere $\mathbb S^2$ with covariance $P_n(x\cdot y)$. $N_\rho(f_n)$ is the number of connected components $\gamma$ of $\{f_n=0\}$ with $\operatorname{diam}\gamma\le\rho/n$ (geodesic distance). $F$ is the random plane wave, the centred Gaussian random function on $\mathbb R^2$ with covariance $J_0(|x-y|)$; $N_\rho(R;F)$ is the number of connected components of $\{F=0\}$ of diameter at most $\rho$ that are contained in the open disc $B_R=\{|x|<R\}$. $j$ is the first positive zero of $J_0$.

> **Theorem C.** Let $\rho>2j$. There are $c,C>0$ and $n_0$, depending on $\rho$, such that $c\,n^2\le\operatorname{Var}N_\rho(f_n)\le C\,n^2(\log n)^5$ for all $n\ge n_0$.
>
> **Theorem C′.** Let $\rho>2j$. There are $c>0$ and $R_0$, depending on $\rho$, such that $\operatorname{Var}N_\rho(R;F)\ge c\,R^2$ for all $R\ge R_0$.

(For $\rho<2j$ and large $n$ there are no such components: the region enclosed by $\gamma$ contains a nodal domain, whose first Dirichlet eigenvalue is $n(n+1)$, so by the Faber–Krahn inequality its area is at least $(1-o(1))\pi j^2n^{-2}$, and by the isodiametric inequality $\operatorname{diam}\gamma\ge(1-o(1))2j/n$.)

## 2. Claim ledger and idea

| Claim | Tag |
|---|---|
| Section 4 (Fourier–Bessel modes: size, decay, cross-correlations) | [proved] |
| Section 5 (stability of the local count in the mean) | [proved] |
| Section 6 (decay of the correlations of the chaos components) | [proved] |
| Section 7 (infinitely many chaos components are not degenerate) | [proved] |
| Theorem C (Section 8), Theorem C′ (Section 9) | [proved] |

*Idea.* $N_\rho$ is the integral over the sphere of a local, bounded, isotropic functional $\psi_x$. The correlations of the parts of order $q\ge5$ in the Wiener chaos expansion are integrable. So the variance of the part of order $q$ is $\sim v_qn^2$ with $v_q\ge0$, and $v_q$ is the density at frequency $0$ of an explicit measure for the random plane wave. The point is to show that $v_q\neq0$ for some $q\ge5$. If $v_q=0$, then the coefficient of order $q$ of the function
$$\nu(T)=\text{mean number of small components per unit area for }g(y)+T\cos y_1,\qquad g\text{ the random plane wave},$$
vanishes. The function $\nu$ is an entire function of $T$. If $v_q=0$ for all large $q$, then $\nu$ is a polynomial. But $\nu$ is bounded on the real line, so it would be constant. This is false: $\nu(0)>0$, and $\nu(T)\to0$ as $T\to\infty$, because the zero lines of $\cos y_1$ are straight lines and no small component survives when $T$ is large.

---

## 3. The local functional

*Conventions.* For $n<\infty$ let $\nu_n=\sqrt{n(n+1)}$, $\mathbb X=\mathbb X_n=\{x\in\mathbb R^3:|x|=\nu_n\}$ with geodesic distance $d$, $f(x)=f_n(x/\nu_n)$, $K(x,y)=\mathbb Ef(x)f(y)=P_n(\cos(d(x,y)/\nu_n))$, and $\rho_n=\rho\nu_n/n$, so that $N_\rho(f_n)$ is the number of components of $\{f=0\}$ of diameter $\le\rho_n$; $\rho_n\to\rho$. Let $\bar d(x,y)=\min(d(x,y),d(x,-y))$. For $n=\infty$ let $\mathbb X=\mathbb R^2$, $f=F$, $K(x,y)=J_0(|x-y|)$, $\rho_\infty=\rho$, $\bar d(x,y)=d(x,y)=|x-y|$. In all cases $\Delta f=-f$. $\exp_x$ denotes the exponential map in an orthonormal frame at $x$ (for $n=\infty$: $y\mapsto x+y$), $(r,\varphi)$ polar coordinates of $y$, and $B(x,r)$ geodesic discs. $C,c$ are positive constants that depend on $\rho$ only (and on further quantities that are indicated); $n\ge n_0(\rho)$ always, $n=\infty$ included. $\|u\|_{C^k(E)}$ is defined by the derivatives of $u\circ\exp_x$ at $0$, $x\in E$. By [Lemma 4.1(a) of `constructor_A2.md`; proof in one line: $P_n(\cos\theta)$ is $\Phi_n(|x-y|^2)$ with entire functions $\Phi_n$ whose power series coefficients are dominated by $4^{-k}(k!)^{-2}$ and converge to those of $J_0(\sqrt z)$] the functions $K(\exp_xy,\exp_xy')$ converge to $J_0(|y-y'|)$ with all derivatives, uniformly for bounded $y,y'$, as $n\to\infty$.

*Solutions.* $\mathcal S$ is the space of real solutions of $\Delta u=-u$ on $\mathbb X$; for $n<\infty$, $\mathcal S=\mathcal H_n$, the spherical harmonics of degree $n$ (rescaled). For $u\in\mathcal S$ and $x\in\mathbb X$ with $u(x)\ne0$ let
$$\psi_x(u)=\sum_{\gamma}\frac1{|\operatorname{int}\gamma|},$$
where the sum is over all connected components $\gamma$ of $\{u=0\}$ that are smooth closed curves with $\nabla u\ne0$ on $\gamma$, $\operatorname{diam}\gamma\le\rho_n$ and $x\in\operatorname{int}\gamma$. Here $\operatorname{int}\gamma$ is the part of $\mathbb X\setminus\gamma$ of smaller area (the bounded part for $n=\infty$), and $|\cdot|$ is the area.

**Lemma 3.1.** (a) If $0$ is a regular value of $u$ and $n<\infty$, then $\int_{\mathbb X}\psi_x(u)\,dx$ is the number of components of $\{u=0\}$ of diameter $\le\rho_n$. (b) Only curves $\gamma\subset\overline{B(x,\rho_n)}$ contribute to $\psi_x(u)$. (c) $0\le\psi_x(u)\le C$ for all $u\in\mathcal S$. (d) $\psi_{\iota x}(u)=\psi_x(u\circ\iota)$ for isometries $\iota$ of $\mathbb X$, and $\psi_x(tu)=\psi_x(u)$ for real $t\ne0$.

*Proof.* (a) and (d) are clear. (b) Let $x\in\operatorname{int}\gamma$ and $a\in\gamma$. The geodesic from $a$ to $x$, continued beyond $x$, meets $\gamma$ at a point $b$ behind $x$, and $d(a,x)\le d(a,b)\le\rho_n$. (c) The nodal domain of $u$ that lies in $\operatorname{int}\gamma$ and has $\gamma$ in its boundary has $\gamma$ as its outer boundary. So different $\gamma$ have different such domains $\Omega_\gamma$. The first Dirichlet eigenvalue of $\Omega_\gamma\subset B(x,\rho_n)$ is $1$, so $|\Omega_\gamma|\ge c$ by the Faber–Krahn inequality in the plane (in the coordinates $\exp_x$ the metric is comparable to the Euclidean one). Hence there are at most $C$ curves in the sum, and $|\operatorname{int}\gamma|\ge c$. $\square$

---

## 4. Modes

For $n<\infty$ let $\langle\cdot,\cdot\rangle$ be the inner product of $\mathcal H_n$ for which $K$ is the reproducing kernel; explicitly $\langle u,v\rangle=\frac{2n+1}{4\pi\nu_n^2}\int_{\mathbb X}uv$. $f$ is a standard Gaussian vector in $\mathcal H_n$. For $n=\infty$ let $\mathcal H_\infty$ be the Hilbert space with the reproducing kernel $J_0(|x-y|)$. Fix $x$ and a frame at $x$. For $k\ge0$ (and $k\le n$ if $n<\infty$) let
$$\lambda_k(r)=\Big(\frac{(n-k)!}{(n+k)!}\Big)^{1/2}(\sin\theta)^kP_n^{(k)}(\cos\theta),\quad\theta=r/\nu_n\quad(n<\infty),\qquad\lambda_k(r)=J_k(r)\quad(n=\infty),$$
and let $e_0^x=\lambda_0(r)$, $e_{(k,c)}^x=\sqrt2\lambda_k(r)\cos k\varphi$, $e_{(k,s)}^x=\sqrt2\lambda_k(r)\sin k\varphi$ ($k\ge1$) in polar coordinates at $x$. The index is denoted by $i$, and $|0|=0$, $|(k,\cdot)|=k$. By the addition theorems
$$K(y,y')=\lambda_0(r)\lambda_0(r')+2\sum_{k\ge1}\lambda_k(r)\lambda_k(r')\cos k(\varphi-\varphi')=\sum_ie_i^x(y)e_i^x(y'),$$
so $(e_i^x)_i$ is an orthonormal basis of $\mathcal H_n$, and
$$f=\sum_i\zeta_i^xe_i^x\quad\text{with independent standard Gaussian variables }\zeta_i^x .$$

**Lemma 4.1.** (a) $|\lambda_k(r)|\le\frac{(r/2)^k}{k!}$ and $|\lambda_k|\le1$. Hence $\|e_i^x\|_{C^3(B(x,\rho+2))}\le\frac{C^k}{k!}$ for $|i|=k$.
(b) For fixed $i$, $e_i^x\circ\exp_x$ converges, as $n\to\infty$, to the function $e_i^0$ of the case $n=\infty$, in $C^3$ on compact sets.
(c) There is an absolute constant $c_5>0$ such that for $0\le k\le c_5\sqrt n$: $\lambda_k(r)^2\le\frac Cr$ for $8k+10\le r\le\frac{\pi\nu_n}2$, and $\int_r^{2r}\lambda_k(t)^2t\,dt\ge c\,r$ if $r\ge8k+10$ and $2r\le\frac{\pi\nu_n}2$. (For $n=\infty$ without upper restrictions.) Here $C,c$ are absolute.
(d) Let $m\ge1$ be an integer with $m\le c_5\sqrt n$, and $x,y\in\mathbb X$ with $D=\bar d(x,y)\ge100(m+2)$. Then the matrix $\mathcal R=(\langle e_i^x,e_{i'}^y\rangle)_{|i|,|i'|\le m}$ has the Hilbert–Schmidt norm at most $C\,mD^{-1/2}$, $C$ absolute.

*Proof.* (a) For $n<\infty$, $|P_n^{(k)}(t)|\le P_n^{(k)}(1)=\frac{(n+k)!}{2^kk!(n-k)!}$ on $[-1,1]$, and $\frac{(n+k)!}{(n-k)!}=\prod_{l=1}^k(\nu_n^2-l(l-1))\le\nu_n^{2k}$. So $|\lambda_k|\le\frac{(\nu_n\sin\theta)^k}{2^kk!}\le\frac{(r/2)^k}{k!}$. For $n=\infty$ this is the standard bound for $J_k$. $|\lambda_k|\le1$ follows from $\sum_ie_i(y)^2=K(y,y)=1$. The last claim follows by interior elliptic estimates.
(b) $\lambda_k(r)\lambda_k(r')=\frac1{2\pi}\int_0^{2\pi}K(\exp_x(r,\varphi),\exp_x(r',\varphi+t))\cos kt\,dt$ converges locally uniformly to $J_k(r)J_k(r')$. Moreover $\lambda_k>0$ on $(0,1]$ for all $n$, because $P_n^{(k)}(1)-P_n^{(k)}(t)\le(1-t)P_n^{(k+1)}(1)\le(1-t)\frac{\nu_n^2}{2(k+1)}P_n^{(k)}(1)$, and $J_k>0$ on $(0,1]$. With $r=r'\in(0,1]$ we get $\lambda_k(r')\to J_k(r')>0$, and then $\lambda_k(r)\to J_k(r)$ locally uniformly in $r$. By elliptic estimates the convergence holds in $C^3$.
(c) *Case $n<\infty$.* The associated Legendre equation gives for $w(\theta)=(\sin\theta)^{1/2}\lambda_k(\nu_n\theta)$
$$w''+\mathcal Qw=0,\qquad\mathcal Q(\theta)=(n+\tfrac12)^2-\frac{k^2-\frac14}{\sin^2\theta}.$$
Let $\theta_1=(8k+10)/\nu_n$. If $c_5$ is small, $\theta_1\le1$. For $\theta_1\le\theta\le\frac\pi2$, $\sin\theta\ge\frac2\pi\theta$, so $\frac{|k^2-1/4|}{\sin^2\theta}\le\frac{\pi^2\nu_n^2}{4\cdot64}\le0.04\,\nu_n^2$. Hence $\mathcal Q$ is between $0.95(n+\frac12)^2$ and $1.05(n+\frac12)^2$ on $[\theta_1,\frac\pi2]$, and $\mathcal Q$ is monotone there. Let $\Sigma=w^2+w'^2/\mathcal Q$. Then $\Sigma'=-\mathcal Q'w'^2/\mathcal Q^2$, $|\Sigma'|\le\frac{|\mathcal Q'|}{\mathcal Q}\Sigma$, so $\log\Sigma$ varies by at most $\log\frac{1.05}{0.95}\le0.11$ on $[\theta_1,\frac\pi2]$. Moreover $(ww'/\mathcal Q)'=w'^2/\mathcal Q-w^2-ww'\mathcal Q'/\mathcal Q^2$, and $|ww'|\mathcal Q^{-1/2}\le\frac12\Sigma$; so for $\theta_1\le a<b\le\frac\pi2$
$$\Big|\int_a^b\Big(\frac{w'^2}{\mathcal Q}-w^2\Big)d\theta\Big|\le\frac4n\max\Sigma,\qquad\text{hence}\quad\int_a^bw^2d\theta\ge\frac14\Sigma(\tfrac\pi2)(b-a)\ \text{ if }\ b-a\ge\frac{20}n .\tag{4.1}$$
The norm of $e_i^x$ is $1$, which means $\int_0^\pi w^2d\theta=\frac2{2n+1}$, and $w^2$ is even about $\frac\pi2$. From (4.1) with $a=\theta_1$, $b=\frac\pi2$ we get $\Sigma(\frac\pi2)\le\frac Cn$, so $\lambda_k(r)^2=w^2/\sin\theta\le\frac C{n\sin\theta}\le\frac Cr$. On the other hand $\int_0^{\theta_1}w^2d\theta\le\int_0^{\theta_1}\sin\theta\,d\theta\le\theta_1^2\le\frac1{4n}$ if $c_5$ is small and $n$ is large; so $\int_{\theta_1}^{\pi/2}w^2\ge\frac1{2n+1}-\frac1{4n}\ge\frac cn$ and $\Sigma(\frac\pi2)\ge\frac cn$. With (4.1), $\int_r^{2r}\lambda_k(t)^2t\,dt=\nu_n^2\int_{r/\nu_n}^{2r/\nu_n}w^2\frac\theta{\sin\theta}d\theta\ge\nu_n^2\cdot\frac cn\cdot\frac r{\nu_n}\ge cr$. (Here $b-a=r/\nu_n$; for $10\le r<40$ enlarge the constant: the integral over $[r,2r]$ converges to the one for $J_k$, which is positive, and there are finitely many $k$.)
*Case $n=\infty$.* The same argument for $w=r^{1/2}J_k(r)$, $w''+(1-(k^2-\frac14)r^{-2})w=0$ on $[8k+10,\infty)$; the normalization is $\Sigma(r)\to\frac2\pi$ as $r\to\infty$.
(d) Let $|i'|\le m$ and $r_0=8m+10$; then $2r_0\le D/4$. For $z$ in the annulus $\mathcal N=\{r_0\le d(z,x)\le2r_0\}$ we have $\bar d(z,y)\ge\frac34D\ge8m+10$, so $|e_{i'}^y(z)|^2\le\frac CD$ by (c) (replace $z$ by $-z$ if $d(z,-y)<d(z,y)$; the elements of $\mathcal H_n$ are even or odd). So $\int_{\mathcal N}|e_{i'}^y|^2\le Cr_0^2/D$. On the other hand $e_{i'}^y=\sum_i\langle e_{i'}^y,e_i^x\rangle e_i^x$, and the functions $e_i^x$ are orthogonal on every circle around $x$; by (c), $\int_{\mathcal N}|e_i^x|^2\ge cr_0$ for $|i|\le m$. Hence $\sum_{|i|\le m}\langle e_{i'}^y,e_i^x\rangle^2\le\frac{Cr_0}D\le\frac{Cm}D$. Sum over the $2m+1$ indices $i'$. $\square$

---

## 5. Stability of $\psi_x$ in the mean

For $1\le M\le\infty$ let $f_{<M}^x=\sum_{|i|<M}\zeta_i^xe_i^x$. It is independent of $f-f_{<M}^x$.

**Lemma 5.1.** There are $M_0$ and $C$ such that for all $n\in[n_0,\infty]$, $M\in[M_0,\infty]$, $x\in\mathbb X$ and all $v,v'\in\mathcal S$ with $\|v\|_{C^3(B)},\|v'\|_{C^3(B)}\le Q$, $Q\ge1$, $B=B(x,\rho+2)$,
$$\mathbb E\,|\psi_x(f_{<M}^x+v)-\psi_x(f_{<M}^x+v')|\le C\,Q^C\,\|v-v'\|_{C^2(B)}^{1/5} .$$

*Proof.* Let $\varepsilon=\|v-v'\|_{C^2(B)}$. As $\psi_x$ is bounded, we may assume that $\varepsilon\le c\,Q^{-40}$ with a small constant $c$. Let $h=f_{<M}^x$, $u=h+v$, $u'=h+v'$ and $u_s=u+s(v'-v)$, $s\in[0,1]$. Let $\mathcal G$ be the event that

(1) $\|h\|_{C^3(B)}\le\varepsilon^{-1/40}$;
(2) there is no $z\in B(x,\rho+1)$ with $|u(z)|\le\varepsilon^{1/4}$ and $|\nabla u(z)|\le\varepsilon^{1/4}$;
(3) $|u(x)|>\varepsilon^{1/4}$;
(4) there are no $a,b\in B(x,\rho+1)$ with $|d(a,b)-\rho_n|\le\varepsilon^{1/2}$, $u(a)=u(b)=0$ and $\partial_\perp u(a)=\partial_\perp u(b)=0$, where $\partial_\perp$ is the derivative orthogonal to the geodesic through $a$ and $b$.

*Probabilities.* By Lemma 4.1(a), $\mathbb E\|h\|_{C^3(B)}^p\le C_p$, so (1) fails with probability at most $C\varepsilon$. If (1) holds, then $\|u\|_{C^3(B)}\le Q_1:=2\varepsilon^{-1/40}$. For large $M_0$, $n_0$ the vectors $(h,\nabla h)(z)$, $z\in B$, and $(h(a),h(b),\partial_\perp h(a),\partial_\perp h(b))$, $a,b\in B$, $d(a,b)\ge\rho/2$, have densities bounded by $C$: for $n=M=\infty$ these vectors are non-degenerate (for the second one: a linear relation would give $c_1+c_2i\xi_2+(c_3+c_4i\xi_2)e^{i\ell\xi_1}=0$ on the unit circle, $\ell=|a-b|>0$, and the analytic continuation to $\xi=(\cos\zeta,\sin\zeta)$, $\zeta=\frac\pi2+it$, $t\to\pm\infty$, where $e^{i\ell\xi_1}=e^{\ell\sinh t}$, gives $c_1=\dots=c_4=0$), the set of the pairs $(a,b)$ is compact, and the covariances converge uniformly as $n,M\to\infty$. The same holds after adding a deterministic function. *(2):* if it fails, then at a point $z'$ of a net of $B$ with spacing $\varepsilon^{1/4}/Q_1$ we have $|u(z')|,|\nabla u(z')|\le C\varepsilon^{1/4}$; the probability is at most $C(Q_1\varepsilon^{-1/4})^2\varepsilon^{3/4}\le C\varepsilon^{1/5}$. *(3)* fails with probability at most $C\varepsilon^{1/4}$. *(4):* the set of the pairs $(a,b)$ with $|d(a,b)-\rho_n|\le\varepsilon^{1/2}$ is covered by $C\varepsilon^{1/2}\varepsilon^{-2}$ balls of radius $\varepsilon^{1/2}$ in $B\times B$. If (4) fails, then at one of their centres the four quantities are at most $CQ_1\varepsilon^{1/2}$. The probability is at most $C\varepsilon^{-3/2}(Q_1\varepsilon^{1/2})^4\le C\varepsilon^{2/5}$. Together $\mathbb P(\mathcal G^c)\le C\varepsilon^{1/5}$.

*On $\mathcal G$.* If $z\in B(x,\rho+1)$ and $u_s(z)=0$, then $|u(z)|\le\varepsilon$, so $|\nabla u(z)|>\varepsilon^{1/4}$ and $|\nabla u_s(z)|\ge\frac12\varepsilon^{1/4}$. Therefore the zero set of $u_s$ in $B(x,\rho+1)$ moves with $s$ by the flow of $-\partial_su_s\nabla u_s/|\nabla u_s|^2$, whose speed is at most $2\varepsilon^{3/4}$. Every component $\gamma$ of $\{u=0\}$ in $B(x,\rho+\frac12)$ that is a closed curve is carried to a component $\gamma'$ of $\{u'=0\}$, and its diameter changes by at most $4\varepsilon^{3/4}<\varepsilon^{1/2}$; the same holds with $u,u'$ exchanged. If $\operatorname{diam}\gamma=d(a,b)$, $a,b\in\gamma$, then $\nabla u(a)$ and $\nabla u(b)$ are parallel to the geodesic through $a,b$, that is, $\partial_\perp u(a)=\partial_\perp u(b)=0$. So by (4) no component $\gamma\subset B(x,\rho+1)$ of $\{u=0\}$ has a diameter in $[\rho_n-\varepsilon^{1/2},\rho_n+\varepsilon^{1/2}]$. By (3), $u_s(x)\ne0$ for all $s$, so $x\in\operatorname{int}\gamma$ if and only if $x\in\operatorname{int}\gamma'$. It follows (with Lemma 3.1(b)) that $\gamma\mapsto\gamma'$ is a bijection between the curves in the sums $\psi_x(u)$ and $\psi_x(u')$. The points in the symmetric difference of $\operatorname{int}\gamma$ and $\operatorname{int}\gamma'$ are zeros of $u_s$ for some $s$, so they belong to $\{|u|\le\varepsilon\}$. As the areas are at least $c$ and there are at most $C$ curves, $|\psi_x(u)-\psi_x(u')|\le C|\{z\in B(x,\rho+1):|u(z)|\le\varepsilon\}|$, and the mean of the right side is at most $C\varepsilon$. $\square$

**Corollary 5.2.** For $M\ge1$ let $\psi_x^{(M)}=\psi_x(f_{<M}^x)$ if $M\ge M_0$ and $\psi_x^{(M)}=0$ if $M<M_0$. Then $\|\psi_x(f)-\psi_x^{(M)}\|_{L^2}\le\epsilon_M:=C\Big(\dfrac{C^M}{M!}\Big)^{1/10}$, for all $n\in[n_0,\infty]$.

*Proof.* For $M\ge M_0$ let $v=f-f_{<M}^x$, which is independent of $f_{<M}^x$. By Lemma 4.1(a) $\mathbb E\|v\|_{C^3(B)}^p\le C_p(C^M/M!)^p$ for every $p$. Apply Lemma 5.1 conditionally on $v$, with $v'=0$, and use that $\psi_x$ is bounded. For $M<M_0$ the claim holds with a large $C$. $\square$

*Almost sure continuity.* The estimates in the proof of Lemma 5.1 (with $\varepsilon\to0$) show that for $n=\infty$ almost surely $F$ has no zero with $\nabla F=0$ in $B(0,\rho+1)$, $F(0)\ne0$, and no component of $\{F=0\}$ in $B(0,\rho+1)$ has the diameter $\rho$. If $F$ has these properties and $u_n\in\mathcal H_n$ are functions with $u_n\circ\exp_x\to F$ in $C^3(B(0,\rho+2))$ as $n\to\infty$, then $\psi_x(u_n)\to\psi_0(F)$, by the same deformation argument, since the metric in the coordinates $\exp_x$ converges to the Euclidean one and $\rho_n\to\rho$.

---

## 6. Decay of correlations

Let $J_q$ denote the projection of $L^2$ of the Gaussian space onto the Wiener chaos of order $q$. For $x,y\in\mathbb X$ let $\kappa_q(x,y)=\mathbb E[J_q\psi_x(f)\,J_q\psi_y(f)]$. It depends only on $d(x,y)$ (and on $n$), by Lemma 3.1(d).

*A standard inequality.* Let $X,Y$ be standard Gaussian vectors in $\mathbb R^p$, jointly Gaussian, with the cross-covariance matrix $\mathcal R=\mathbb EXY^T$ of operator norm $\tau\le1$. If $\Phi(X)$, $\Phi'(Y)$ belong to the chaos of order $q$, then
$$|\mathbb E\,\Phi(X)\Phi'(Y)|\le\tau^q\|\Phi(X)\|\,\|\Phi'(Y)\| .\tag{6.1}$$
(By the singular value decomposition we may assume $\mathcal R=\operatorname{diag}(\tau_1,\dots,\tau_p)$, $0\le\tau_l\le\tau$. In the basis of the products of normalized Hermite polynomials the form is then diagonal with the entries $\prod\tau_l^{\alpha_l}$, $\sum\alpha_l=q$.)

**Lemma 6.1.** Let $q_1\ge1$. There are $D_0,C$, depending on $\rho$ and $q_1$, such that for all $n\in[n_0,\infty]$ and $x,y$ with $D=\bar d(x,y)\ge D_0$
$$\sum_{q\ge q_1}|\kappa_q(x,y)|\le C\,(\log D)^{q_1}D^{-q_1/2}.$$

*Proof.* Let $m$ be the smallest integer $\ge\log D$. For large $D_0$ and $n_0$, $m\le c_5\sqrt n$ and $D\ge100(m+2)$. Let $a=\psi_x^{(m+1)}$ and $b=\psi_y^{(m+1)}$. By Corollary 5.2 and the Cauchy–Schwarz inequality
$$\sum_q|\mathbb E J_q\psi_xJ_q\psi_y-\mathbb EJ_qa\,J_qb|\le\|\psi_x-a\|\,\|\psi_y\|+\|a\|\,\|\psi_y-b\|\le C\epsilon_{m+1}\le CD^{-q_1/2},$$
because $\epsilon_{m+1}$ decays faster than every power of $e^{-m}$. The variable $a$ is a function of $(\zeta_i^x)_{|i|\le m}$ and $b$ a function of $(\zeta_{i'}^y)_{|i'|\le m}$. The cross-covariance matrix of these two standard Gaussian vectors is the matrix $\mathcal R$ of Lemma 4.1(d); its operator norm is at most $\tau=CmD^{-1/2}\le1$. By (6.1) and the Cauchy–Schwarz inequality $\sum_{q\ge q_1}|\mathbb EJ_qa\,J_qb|\le\tau^{q_1}\|a\|\,\|b\|$. $\square$

---

## 7. The random plane wave: non-degenerate chaos components

In this section $n=\infty$, $g=F$, $\psi=\psi_0(g)$, $\zeta_i=\zeta_i^0$, $e_i=e_i^0$. For $q\ge1$ and $I=(i_1,\dots,i_q)$ let
$$A_I=\mathbb E\big[\psi\,{:}\zeta_{i_1}\cdots\zeta_{i_q}{:}\big],$$
where ${:}\cdot{:}$ is the Wick product (projection to the chaos of order $q$). $A_I$ is symmetric in $i_1,\dots,i_q$, and $J_q\psi=\frac1{q!}\sum_IA_I{:}\zeta_{i_1}\cdots\zeta_{i_q}{:}$. We have
$$|A_I|\le C_q\,\epsilon_{\max_l|i_l|}\quad\text{if }\max_l|i_l|\ge1.\tag{7.1}$$
In fact, for $M=\max|i_l|$ the variable $\psi^{(M)}$ does not depend on the $\zeta_i$ with $|i|=M$, so $\mathbb E[\psi^{(M)}{:}\zeta_{i_1}\cdots\zeta_{i_q}{:}]=0$; now use Corollary 5.2 and $\|{:}\zeta_{i_1}\cdots\zeta_{i_q}{:}\|\le(q!)^{1/2}$. The number of $I$ with $\max|i_l|=M$ is at most $(2M+1)^q$, and $\epsilon_M$ decays faster than every exponential function of $M$. So $\sum_I|A_I|<\infty$ for every $q$.

*Fourier representation.* For $\theta\in\mathbb R/2\pi\mathbb Z$ let $\xi(\theta)=(\cos\theta,\sin\theta)$. The Jacobi–Anger formula is $e^{i\xi(\theta)\cdot y}=\sum_i\hat e_i(\theta)e_i(y)$ with
$$\hat e_0=1,\quad\hat e_{(k,c)}(\theta)=\sqrt2\,i^k\cos k\theta,\quad\hat e_{(k,s)}(\theta)=\sqrt2\,i^k\sin k\theta .$$
(Here $i^k$ is a power of the imaginary unit.) Define
$$\Psi_q(\theta_1,\dots,\theta_q)=\sum_IA_I\prod_{l=1}^q\hat e_{i_l}(\theta_l).$$
By (7.1) the series converges uniformly, so $\Psi_q$ is a continuous symmetric function on the torus.

**Lemma 7.1.** $\displaystyle\kappa_q(0,x)=\frac1{q!}\int|\Psi_q(\theta_1,\dots,\theta_q)|^2\,e^{-ix\cdot(\xi(\theta_1)+\dots+\xi(\theta_q))}\prod_l\frac{d\theta_l}{2\pi}$ for $x\in\mathbb R^2$.

*Proof.* The covariance of $g$ is $J_0(|y-y'|)=\int e^{i\xi(\theta)\cdot(y-y')}\frac{d\theta}{2\pi}$. So $g(y)=\int e^{i\xi(\theta)\cdot y}dW(\theta)$ with a complex Gaussian measure, $\mathbb E\,dW(\theta)\overline{dW(\theta')}=\delta(\theta-\theta')\frac{d\theta}{2\pi}$. Then $g(x+y)=\sum_ie_i(y)\int e^{i\xi(\theta)\cdot x}\hat e_i(\theta)dW(\theta)$, that is, $\zeta_i^x=\int e^{i\xi(\theta)\cdot x}\hat e_i(\theta)dW(\theta)$, and $\mathbb E\zeta_i^0\zeta_{i'}^x=\int\hat e_i\overline{\hat e_{i'}}e^{-i\xi(\theta)\cdot x}\frac{d\theta}{2\pi}$. Since $\psi_x(g)=\psi_0(g(x+\cdot))$, $J_q\psi_x=\frac1{q!}\sum_IA_I{:}\zeta^x_{i_1}\cdots\zeta^x_{i_q}{:}$. By Wick's formula and the symmetry of $A$, $\kappa_q(0,x)=\frac1{q!}\sum_{I,I'}A_IA_{I'}\prod_l\mathbb E\zeta^0_{i_l}\zeta^x_{i'_l}$. Insert the last formula. $\square$

For even $q$ let
$$b_q=\Psi_q(\underbrace{0,\dots,0}_{q/2},\underbrace{\pi,\dots,\pi}_{q/2}),\qquad b_0=\mathbb E\psi .$$

**Lemma 7.2.** Let $q\ge6$ be even and $b_q\ne0$. Then $v_q:=\int_{\mathbb R^2}\kappa_q(0,x)\,dx$ is finite and positive.

*Proof.* By Lemma 6.1 with $q_1=q$, $\kappa_q(0,\cdot)$ is integrable. By Lemma 7.1 it is the Fourier transform of the finite measure $\mu_q\ge0$ on $\mathbb R^2$ that is the image of $\frac1{q!}|\Psi_q|^2\prod\frac{d\theta_l}{2\pi}$ under $s(\theta_1,\dots,\theta_q)=\sum_l\xi(\theta_l)$. So $\mu_q$ has a continuous density $G_q$, and $v_q=(2\pi)^2G_q(0)$. Let $\theta^*=(0,\dots,0,\pi,\dots,\pi)$, and let $V$ be a neighbourhood of $\theta^*$ in which $|\Psi_q|^2\ge\frac12b_q^2$. For small $\alpha\ne0$ the point $\theta'=(\alpha,0,\dots,0,\pi+\alpha,\pi,\dots,\pi)$ belongs to $V$, $s(\theta')=0$, and the differential of $s$ at $\theta'$ has rank $2$, because $\xi(\alpha)$ and $\xi(0)$ are not parallel. So the volume of $\{\theta\in V:|s(\theta)|<\epsilon\}$ is at least $c\epsilon^2$ for small $\epsilon$, and $G_q(0)=\lim_{\epsilon\to0}\mu_q(\{|\eta|<\epsilon\})/(\pi\epsilon^2)>0$. $\square$

**Lemma 7.3.** If $\rho>2j$, then $b_q\ne0$ for infinitely many even $q$.

*Proof.* For $\phi\in\mathbb R$ let $w^\phi(y)=\cos(y_1+\phi)$, and for $T\in\mathbb R$ let
$$\nu(T)=\frac1{2\pi}\int_0^{2\pi}\mathbb E\,\psi_0(g+Tw^\phi)\,d\phi .$$

*Step 1: $\nu$ is the restriction of an entire function, and $\nu(T)=\sum_{q\ \mathrm{even}}\dfrac{b_q}{2^q((q/2)!)^2}\,T^q$.* Fix $\phi$ and write $w=w^\phi=\sum_iw_ie_i$. By the Jacobi–Anger formula $w_i=\frac12(e^{i\phi}\hat e_i(0)+e^{-i\phi}\hat e_i(\pi))$, so $|w_i|\le\sqrt2$. For $m\ge1$ let $w_{\le m}=\sum_{|i|\le m}w_ie_i$ and $\sigma_m^2=\sum_{|i|\le m}w_i^2\le2(2m+1)$. By the Cameron–Martin formula
$$G_m(T):=\mathbb E\,\psi_0(g+Tw_{\le m})=\mathbb E\Big[\psi\,\exp\Big(T\sum_{|i|\le m}w_i\zeta_i-\frac{T^2\sigma_m^2}2\Big)\Big]\qquad(T\in\mathbb R).$$
The right side defines an entire function of $T\in\mathbb C$ with the Taylor coefficients $\frac1{q!}\sum_{|i_l|\le m}A_I\prod_lw_{i_l}$, and $|G_m(T)|\le C\exp(\frac12(\operatorname{Im}T)^2\sigma_m^2)\le C\exp(5m(\operatorname{Im}T)^2)$. For real $T$, Lemma 5.1 ($n=M=\infty$) and Lemma 4.1(a) give
$$|G_{m+1}(T)-G_m(T)|\le C(1+|T|)^C\Big(\frac{C^m}{m!}\Big)^{1/5}.$$
Let $T_0>0$. In the disc $\{|T|<4T_0\}$ the function $G_{m+1}-G_m$ is bounded by $C\exp(C T_0^2m)$, and on the diameter $(-4T_0,4T_0)$ by $C(T_0)(C^m/m!)^{1/5}$. The harmonic measure of the diameter in each of the two half discs, at points with $|T|\le T_0$, is at least an absolute constant $\omega>0$. By the two-constants theorem $|G_{m+1}-G_m|\le C(T_0)\exp(CT_0^2m)(C^m/m!)^{\omega/5}$ for $|T|\le T_0$. This is summable. So $G_m$ converges locally uniformly on $\mathbb C$ to an entire function $G$. For real $T$, $G(T)=\mathbb E\psi_0(g+Tw)$ by Lemma 5.1. By (7.1) the Taylor coefficients of $G$ are $\frac1{q!}\sum_IA_I\prod_lw_{i_l}=\frac1{q!2^q}\sum_{\pm}e^{i\phi(\pm1\pm\dots\pm1)}\Psi_q(\theta_1,\dots,\theta_q)$, where $\theta_l=0$ for the sign $+$ and $\theta_l=\pi$ for the sign $-$. The estimates are uniform in $\phi$. The mean over $\phi$ keeps the terms with equally many signs $+$ and $-$; there are $\binom q{q/2}$ of them, all equal to $b_q$ by symmetry. This proves the claim, since $\binom q{q/2}/q!=((q/2)!)^{-2}$.

*Step 2: $\nu$ is bounded on $\mathbb R$, $\nu(0)>0$, and $\nu(T)\to0$ as $T\to\infty$.* Boundedness is Lemma 3.1(c). *$\nu(0)=\mathbb E\psi_0(g)>0$:* The function $J_0(|y|)$ belongs to the Cameron–Martin space of $g$, hence to the support of its law in $C^3(B(0,\rho+2))$. Its zero set contains the circle $\{|y|=j\}$, which has the diameter $2j<\rho$ and $0$ in its interior, and the gradient does not vanish there. So every function that is close to $J_0(|y|)$ in $C^1$ has a closed zero curve near this circle, and $\psi_0>0$ with positive probability. *$\nu(T)\to0$:* Suppose that $|g|+|\nabla g|\le T/10$ on $B(0,\rho+1)$, and let $u=g+Tw^\phi$. At a zero of $u$ in $B(0,\rho+1)$ we have $|\cos(y_1+\phi)|\le\frac1{10}$, so $|\partial_1u|\ge T(\frac9{10}-\frac1{10})>0$. A smooth closed curve in $\{u=0\}$ would have a point at which $y_2$ is maximal on the curve; there $\nabla u$ is parallel to $e_2$ and $\partial_1u=0$, a contradiction. So $\psi_0(u)=0$. The probability of the assumption tends to $1$ as $T\to\infty$, and $\psi_0$ is bounded.

*Step 3.* If $b_q=0$ for all large even $q$, then $\nu$ is a polynomial by Step 1. A polynomial that is bounded on $\mathbb R$ is constant. This contradicts Step 2. $\square$

---

## 8. Proof of Theorem C

*Lower bound.* By Lemma 7.3 there is an even $q\ge6$ with $b_q\ne0$; fix it. By Lemma 3.1(a), $N_\rho(f_n)=\int_{\mathbb X_n}\psi_x(f)\,dx$ almost surely. So
$$\operatorname{Var}N_\rho(f_n)\ge\operatorname{Var}J_qN_\rho(f_n)=\iint\kappa_q^{(n)}(x,y)\,dx\,dy=4\pi\nu_n^2\int_{\mathbb X_n}\kappa_q^{(n)}(x_0,y)\,dy$$
with a fixed $x_0$; the index $n$ is written now. We have $\psi_{-y}(f)=\psi_y(f(-\cdot))=\psi_y(\pm f)=\psi_y(f)$ by Lemma 3.1(d). So the integral is $2\int_{\{d(x_0,y)\le\pi\nu_n/2\}}\kappa_q^{(n)}(x_0,y)dy$, and there $\bar d=d$. We claim that for every fixed $t>0$, $\kappa_q^{(n)}(x_0,y)$ with $d(x_0,y)=t$ converges to $\kappa_q^{(\infty)}(0,te_1)$ as $n\to\infty$. Given this, Lemma 6.1 with $q_1=q\ge6$ (an integrable majorant for $D\ge D_0$; for $D\le D_0$ the functions $\kappa_q$ are bounded) and dominated convergence give
$$\lim_{n\to\infty}\frac{\operatorname{Var}J_qN_\rho(f_n)}{n^2}=8\pi\,v_q>0 ,$$
by Lemma 7.2. This is the lower bound.

*Proof of the claim.* Let $A_I^{(n)}$ be defined as in Section 7 for $\mathbb X_n$ and the point $x_0$. The bound (7.1) holds with the same constants for all $n\in[n_0,\infty]$. Take the same variables $\zeta_i$ for all $n$: $f^{(n)}\circ\exp_{x_0}=\sum_i\zeta_ie_i^{(n)}\circ\exp_{x_0}$. By Lemma 4.1(a),(b) this converges almost surely in $C^3(B(0,\rho+2))$ to $g=\sum_i\zeta_ie_i$. So $\psi_{x_0}(f^{(n)})\to\psi_0(g)$ almost surely (end of Section 5), and $A_I^{(n)}\to A_I$ by dominated convergence. As in the proof of Lemma 7.1, $\kappa_q^{(n)}(x_0,y)=\frac1{q!}\sum_{I,I'}A_I^{(n)}A_{I'}^{(n)}\prod_l\langle e_{i_l}^{x_0},e_{i'_l}^y\rangle$, where the frame at $y$ is the parallel transport of the frame at $x_0$ along the geodesic. The inner products are at most $1$ in modulus, so by (7.1) the sums are dominated uniformly in $n$. It remains to see that $\langle e_i^{x_0},e_{i'}^y\rangle$ converges for fixed $i,i',t$. For $i=(k,c)$, $k\ge1$, and small fixed $r>0$ we have $\int_0^{2\pi}e_{i'}^y(\exp_{x_0}(r,\varphi))\cos k\varphi\,d\varphi=\sqrt2\pi\lambda_k(r)\langle e_{i'}^y,e_i^{x_0}\rangle$, and in the same way for the other indices. By Lemma 4.1(b) the left side and $\lambda_k(r)$ converge, and $J_k(r)\ne0$. $\square$

*Upper bound.* $N_\rho(f_n)$ is a function on $\mathcal H_n\setminus\{0\}$ that is invariant under $SO(3)$ and under multiplication by non-zero constants. So its chaos components of odd order vanish (use $f\mapsto-f$), and the component of order $2$ vanishes: it is of the form $\langle Mf,f\rangle-\operatorname{tr}M$ with a symmetric $M$ that commutes with $SO(3)$; since $\mathcal H_n$ is irreducible, $M=\beta I$; and $\beta\,\mathbb E[(|f|^2-(2n+1))^2]=\mathbb E[N_\rho(f_n)(|f|^2-(2n+1))]=0$, because $|f|$ and $f/|f|$ are independent. Hence, by Lemma 6.1 with $q_1=4$,
$$\operatorname{Var}N_\rho(f_n)=\sum_{q\ge4}\operatorname{Var}J_qN_\rho(f_n)\le8\pi\nu_n^2\int_{\{d(x_0,y)\le\pi\nu_n/2\}}\sum_{q\ge4}|\kappa_q^{(n)}(x_0,y)|\,dy\le Cn^2\Big(D_0^2+\int_{D_0}^{Cn}\frac{(\log D)^4}{D^2}D\,dD\Big)\le Cn^2(\log n)^5 .\qquad\square$$

---

## 9. Proof of Theorem C′

Here $n=\infty$. Let $\mathcal N_R=\int_{B_R}\psi_x(F)\,dx$. A component $\gamma$ of $\{F=0\}$ with $\operatorname{diam}\gamma\le\rho$ and $\gamma\subset B_R$ contributes $1$ to $\mathcal N_R$, because $\operatorname{int}\gamma\subset B_R$. Hence $\mathcal N_R=N_\rho(R;F)+\Delta_R$ with $\Delta_R=\int_{B_R}\psi_x'(F)\,dx$, where $\psi_x'$ is defined like $\psi_x$, but the sum is restricted to the curves $\gamma\not\subset B_R$. $\psi_x'\ne0$ is possible only for $x$ in $\mathcal N'=\{R-\rho\le|x|<R\}$, by Lemma 3.1(b).

*Lemma 5.1 and Corollary 5.2 hold for $\psi_x'$, $x\in\mathcal N'$, with constants that do not depend on $R\ge R_0$ and $x$.* We add to the event $\mathcal G$ the condition

(5) there is no $a\in\partial B_R\cap B(x,\rho+1)$ with $|u(a)|\le\varepsilon$ and $|\partial_tu(a)|\le\varepsilon$, where $\partial_t$ is the derivative along $\partial B_R$.

Given (1), it fails with probability at most $C\frac{Q_1}\varepsilon(\varepsilon)^2\le C\varepsilon^{1/2}$ (a net on $\partial B_R\cap B(x,\rho+1)$ with spacing $\varepsilon/Q_1$, and a bounded density of $(h,\partial_th)(a)$). If $\gamma_s$ is the curve that is carried by the flow from $\gamma\subset\{u=0\}$ to $\gamma'\subset\{u'=0\}$, then the property $\gamma_s\subset B_R$ can change only at a value $s$ at which $\gamma_s$ touches $\partial B_R$ at a point $a$; then $u_s(a)=0$ and $\partial_tu_s(a)=0$, so $|u(a)|,|\partial_tu(a)|\le\varepsilon$, which is excluded by (5). The rest of the proof is unchanged, and Corollary 5.2 follows as before.

*Consequence.* The proof of Lemma 6.1 uses only Corollary 5.2 and the boundedness of $\psi_x$, $\psi_y$. So for $q\ge5$ and $x,y\in\mathcal N'$, $|x-y|\ge D_0$, $|\mathbb E[J_q\psi_x'J_q\psi_y']|\le C(\log|x-y|)^q|x-y|^{-q/2}$, with $C$ independent of $R$, and
$$\operatorname{Var}J_q\Delta_R=\iint_{\mathcal N'\times\mathcal N'}\mathbb E[J_q\psi_x'J_q\psi_y']\,dx\,dy\le C_qR .$$
On the other hand, for an even $q\ge6$ with $b_q\ne0$ (Lemma 7.3), Lemma 6.1 and Lemma 7.2 give
$$\operatorname{Var}J_q\mathcal N_R=\iint_{B_R\times B_R}\kappa_q(0,x-y)\,dx\,dy=\pi R^2(v_q+o(1))\qquad(R\to\infty).$$
Therefore $\operatorname{Var}N_\rho(R;F)\ge\operatorname{Var}J_q(\mathcal N_R-\Delta_R)\ge\big((\operatorname{Var}J_q\mathcal N_R)^{1/2}-(\operatorname{Var}J_q\Delta_R)^{1/2}\big)^2\ge cR^2$ for large $R$. $\square$

---

## 10. Remarks

1. *What was used of $N_\rho$.* Boundedness and locality of $\psi_x$, stability in the mean (Lemma 5.1), and that $\nu(T)$ is not constant. So the proof gives a variance of at least the order of the volume for every functional of the random plane wave with these properties. The last property cannot be dropped: if $\psi_x=\Delta_x\varphi_x$ with a smooth local functional $\varphi_x$, then $\int_{\mathbb X_n}\psi_x\,dx=0$, and the corresponding function $\nu$ is constant.
2. *The factor $(\log n)^5$.* The component of order $4$ can contribute a term of the exact order $n^2\log n$. I have not tried to decide whether its coefficient $A_\rho\ge0$ is positive; if $A_\rho>0$, then $\operatorname{Var}N_\rho(f_n)\sim A_\rho n^2\log n$.
3. *Dependence on $\rho$.* The constant $c(\rho)$ comes from a compactness argument. No statement for $\rho=\rho(n)\to\infty$ is made. So nothing follows for $N(f_n)$: the remaining components number at most $Cn^2/\rho$ (they have length at least $c\rho/n$), but no good bound for their variance is known.
4. *Relation to Theorem B of `constructor_A2.md`.* There the lower bound $n/\log n$ is for all components, by a different method. Theorem C shows that the local part of the count has the conjectured order, so a much smaller variance of $N(f_n)$ would need an almost complete cancellation between the small and the large components.

## 11. Sanity checks

1. *Nodal length instead of the count.* For the nodal length the corresponding $\nu(T)$ is not constant either, but the variance of the nodal length of $f_n$ (in the scaled sphere) is of order $n^2\log n$, in agreement with the general statement in Remark 1 (Wigman: $\sim\frac1{32}\log n$ on the unit sphere, which is $\frac1{32}\nu_n^2\log n$ after scaling lengths by $\nu_n$).
2. *$q=2$.* The coefficient $b_2$ must vanish, since $J_2N_\rho=0$ on the sphere. This agrees (formally) with the plane: $\psi_0(tg)=\psi_0(g)$ gives $\sum_iA_{(i,i)}=0$, i.e. $\int\Psi_2(\theta,\theta+\pi)d\theta=0$, and by isotropy $\Psi_2(\theta,\theta+\pi)=b_2$ is constant. So one expects $\nu(T)=\nu(0)+O(T^4)$. This is not used.
3. *Large $T$.* $\nu(T)\to0$ and $\nu$ entire and bounded on $\mathbb R$: compatible (as for $e^{-T^2}$).
4. *Numerics (evidence only).* Monte Carlo for $\operatorname{Var}N_\rho(f_n)/n^2$ (own code, 16 grid points per wavelength; relative standard errors about $4$, $5$ and $7$ per cent for the three rows; the domains next to the two poles of the grid are not counted):

   | $n$ (samples) | $\rho=6$ | $\rho=8$ | $\rho=12$ | $\rho=20$ |
   |---|---|---|---|---|
   | 20 (1500) | 0.093 | 0.111 | 0.115 | 0.125 |
   | 40 (800) | 0.092 | 0.118 | 0.125 | 0.135 |
   | 80 (400) | 0.091 | 0.114 | 0.120 | 0.126 |

   The mean values $\mathbb EN_\rho/n^2$ are $0.032$–$0.036$, $0.041$–$0.043$, $0.046$–$0.049$, $0.054$–$0.058$. No growth of the ratio with $n$ is visible, in agreement with the order $n^2$ (a small coefficient of $n^2\log n$ cannot be excluded in this way).

## 12. Match with the sheets

- **N096.** The conjecture $n^{2-\varepsilon}<\operatorname{Var}N(f_n)<n^{2+\varepsilon}$ is proved for the number of components of diameter at most $\rho/n$, for every fixed $\rho$ (Theorem C). For $N(f_n)$ itself it stays open; what is missing is a control of the components of diameter $\gg1/n$.
- **N225, Q2.** Theorem C′ is the lower half of the volume order for the small components of the random plane wave; the variance of $N(R;F)$ itself stays open.

## 13. Novelty and credit

*Known.* The chaos expansion of local functionals, the spectral formula of Lemma 7.1 and the principle "the variance of the component of order $q$ is governed by the density at $0$ of the measure $\mu_q$" are known for functions of the value of a finite-dimensional stationary Gaussian field at a point: L. Gass, *Spectral criteria for the asymptotics of local functionals of Gaussian fields and their application to nodal volumes and critical points*, arXiv:2501.07356 (2025), Theorem 1.1 and Section 1; he proves positivity for nodal volumes and critical points. For additive functionals of one Gaussian variable see L. Maini, I. Nourdin, Ann. Probab. 52 (2024), 737–763. The vanishing of the orders $1$, $2$ for invariant functionals of random spherical harmonics: Gass–Marinucci–Peccati–Pistolato–Stecconi, arXiv:2512.17076.
*New as far as I can tell:* Theorems C and C′, and the way in which the non-degeneracy is proved (Lemma 7.3): the generating function of the resonant coefficients is an entire function that is bounded on $\mathbb R$ and not constant, so it is not a polynomial. $N_\rho$ is not a function of finitely many derivatives of $f$ at a point, so the criteria in the literature do not apply directly.
*Searches (21 December 2026):* web and arXiv searches for the variance of the number of small, bounded or local nodal components of random plane waves and spherical harmonics; positivity of the limiting variance of local functionals of random waves; the papers above. For short-range fields the volume order of the variance of the full count is known (Beliaev–McAuley–Muirhead). Nothing was found for the small components of the random plane wave.

## 14. Steps an auditor should attack hardest

1. Lemma 4.1(c),(d): the bounds are uniform in $k\le c_5\sqrt n$, and only $k\le\log D$ is used.
2. Lemma 5.1: item (4) (the threshold $\operatorname{diam}\gamma=\rho_n$), and the independence of $f_{<M}^x$ and $v$ in Corollary 5.2.
3. (7.1): that $\psi^{(M)}$ gives no contribution when $\max|i_l|=M$.
4. Lemma 7.3, Step 1: the two-constants argument, the exchange of the limit $m\to\infty$ with the Taylor coefficients, and the identification of the coefficient with $b_q$.
5. Lemma 7.2: $\mu_q$ has a continuous density, and it is positive at $0$ if $b_q\ne0$.
6. Section 8: dominated convergence on the sphere up to distances of order $n$ (Lemma 6.1 is uniform in $n$), and the factor $2$ from the antipodal points.
7. Section 9: the additional condition (5).

## 15. Proposed sheet text (LaTeX)

For N096:

```latex
\textbf{Theorem (small components).} Let $j$ be the first positive zero of $J_0$ and $\rho>2j$. Let $N_\rho(f_n)$ be the number of components of
$\{f_n=0\}$ of diameter at most $\rho/n$. There are $c,C>0$ depending on $\rho$ such that $c\,n^2\le\operatorname{Var}N_\rho(f_n)\le
Cn^2(\log n)^5$ for all large $n$. (For $\rho<2j$ and large $n$ there are no such components.) So the small components fluctuate as the
Bogomolny--Schmit heuristics predicts; what is not controlled is the number of large components. For the random plane wave and the small
components in a disc of radius $R$ the lower bound $cR^2$ holds as well.

\emph{Proof in brief.} $N_\rho$ is the integral of a bounded local functional. In its Wiener chaos expansion the orders $1$, $2$, $3$ vanish by
symmetry, and the correlations of the parts of order $q$ decay like the $q$-th power of the correlations of $f_n$, up to logarithms. So the
part of order $q\ge5$ has a variance $\sim v_qn^2$, and $v_q$ is computed from the random plane wave $g$. If $v_q=0$, then the coefficient of
$T^q$ in $\nu(T)$ vanishes, where $\nu(T)$ is the mean number of small components per unit area for $g(y)+T\cos y_1$. The function $\nu$ extends
to an entire function, it is bounded on $\mathbb R$, positive at $T=0$, and tends to $0$ as $T\to\infty$, because the perturbed straight lines
of $\cos y_1$ leave no small components. So $\nu$ is not a polynomial, and $v_q>0$ for infinitely many $q$.

\emph{Credit.} The spectral formula for the variance of a chaos component of a local functional and its use for positivity are in Gass
\cite{Gass25}. The theorem and the argument with the entire function $\nu$ are new as far as we can tell.
```

Bibliography entry: L. Gass, *Spectral criteria for the asymptotics of local functionals of Gaussian fields and their application to nodal volumes and critical points*, arXiv:2501.07356 (2025).

## Errata after the audit

Added on 22 December 2026, 01:47 PT, when parts B and C were recorded. The text above is unchanged (md5 7c4bcf536e76d9cc27965a18b9317c82). No theorem, lemma or proof is affected. G1–G6 are the fixes of `audit_hostile_C.md`.

1. *Better upper bound.* In Theorem C the factor $(\log n)^5$ can be replaced by $\log n$: $c\,n^2\le\operatorname{Var}N_\rho(f_n)\le Cn^2\log n$. Two independent proofs: `blind_reconstruction_C.md`, Section 4, and `audit_hostile_C.md`, Section 3, parts (a) and (b) of Proposition M. The sheets state this form.
2. (G1; Section 15.) With the $v_q$ of Lemma 7.2 the variance of the part of order $q$ is $\sim8\pi v_qn^2$, not $\sim v_qn^2$.
3. (G2; Section 15.) "So the small components fluctuate as the Bogomolny–Schmit heuristics predicts" says too much. Correct: for the components of diameter $O(1/n)$ the variance has the order $n^{2+o(1)}$; nothing follows for $N(f_n)$.
4. (G3; Lemma 4.1(a).) For $k=0$ the bound $C^k/k!$ equals $1$; read $C^{k+1}/k!$.
5. (G4; Section 9.) In condition (5) read $\le2\varepsilon$ in both places, because $|\partial_t(v-v')|\le\sqrt2\,\|v-v'\|_{C^2}$. The probability estimate is unchanged.
6. (G5; Section 11.) The values for $\rho=6$ in the table are 15–20 per cent too high (probably a bias of diameters measured on grid points); other values are in `audit_hostile_C.md`, G5.
7. (G6; Section 13.) Add: F. Grotto, arXiv:2606.06489 (2026), limit theorems for all chaos components of integrals of a function of the value of the random plane wave at one point. L. Gass (arXiv:2501.07356) states his criterion for functions of a finite-dimensional field and remarks in the abstract that the results extend to any local functional.
