Curated by Paata Ivanisvili

# Bodies with the symmetry of Cartan's cubic: uniqueness near the ball in the Hausdorff metric

Problem id: N110. Second report of Constructor A in this folder, 22 December 2026, 12:10–12:20 PT. It continues `constructor_A.md` (cited as [A], md5 832951492ca7398cd0c36d4324e37073), which is not changed. Notation of [A].

**Status: PARTIAL for N110 (the question stays open).** Theorem 3 of [A] needs closeness to the ball in $C^k$. Here closeness is needed only in the form in which the question is asked on the sheet, $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$, and no smoothness of $K$ is assumed.
Not claimed: anything for invariant bodies that are not close to the ball; Lemma V; N110.

## 1. Claims

> **Theorem 5.** Let $m\in\{1,2,4,8\}$. There is $\varepsilon>0$ such that every $G$-invariant convex body $K\subset\mathbb R^{3m+2}$ with $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$ for which $P_K$ and $M_K$ are constant is a ball.

> **Corollary 6.** Let $d\ge3$, and let $\Gamma\subset O(d)$ be a closed group with an orbit of codimension at most one in $S^{d-1}$. Let $K$ be a $\Gamma$-invariant convex body with $P_K$ and $M_K$ constant. If $d\notin\{5,8,14,26\}$, then $K$ is a ball. There is $\varepsilon>0$ such that for $d\in\{5,8,14,26\}$ the same holds if $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$.

**Ledger.** Theorem 5, Corollary 6, Lemmas 7–10 [proved], given [A]. The Sobolev estimate for the Radon transform in Lemma 10 [literature, Nat86, Section II.5]. Numerical checks (Section 7) [numerical, not used].

**The idea.** In [A] the lower bound for $P_K-M_K$ was pointwise in $u$ and used that the curvature is almost constant. This fails for rough bodies. But the *mean value* of $P_K-A_K$ over all $u$ is given by an exact formula, and so is $\int|\nabla\Phi|^2$; both are integrals over $\partial K$, and the integrands can be compared pointwise. What remains is an upper bound for $M_K-A_K$, and for this only a one-sided bound for the second derivative of the section function is needed. It follows from the fact that the angle of the normal and the angle of the position of a boundary point are almost equal.

## 2. Notation and exact formulas

$\varkappa=|S^{n-1}|$, $\kappa_n=\varkappa/n$, $A(u,t)=\mathrm{vol}_n(K\cap(u^\perp+tu))$, $A_K=A(\cdot,0)$. $K$ is an invariant convex body with $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$. $\rho=\rho_K$ is the radial function, $\Phi=\rho^{n-1}/(n-1)$ on $S^n$, $\beta=m_\Phi$. For almost every $x\in\partial K$ let $N(x)$ be the outer normal and $\alpha(x)$ the angle between $x$ and $N(x)$. As $\langle x,N\rangle=h_K(N)\ge1-\varepsilon$ and $|x|\le1+\varepsilon$,
$$\cos\alpha\ge\frac{1-\varepsilon}{1+\varepsilon}.\tag{2.1}$$
$o(1)$ denotes quantities that tend to $0$ as $\varepsilon\to0$ (and $t_0\to0$, if $t_0$ occurs), uniformly in $K$, $u$ and all other variables.

*Smooth approximation.* Averaging $h_K$ over rotations close to the identity with a smooth kernel on $SO(d)$ that is invariant under conjugation, and adding a small constant, we get invariant convex bodies $K_i\to K$ with $C^\infty$ boundary of positive curvature.

**Lemma 7.** Let $P_K\equiv\kappa_n$. Then $\mathcal H^n(\partial K)=|S^n|$, and
$$\int(P_K-A_K)\,d\sigma=\frac{\kappa_n}{|S^n|}\int_{\partial K}(1-\cos\alpha)\,d\mathcal H^n,\qquad\int|\nabla\Phi|^2d\sigma=\frac1{|S^n|}\int_{\partial K}|x|^{n-2}\,\frac{\sin^2\alpha}{\cos\alpha}\,d\mathcal H^n .\tag{2.2}$$
Consequently
$$\int(P_K-A_K)\,d\sigma\ \ge\ (1-o(1))\,\frac\varkappa{2n}\int|\nabla\Phi|^2d\sigma .\tag{2.3}$$

*Proof.* By Cauchy's formula $\int P_K\,d\sigma$ is a constant multiple of the surface area, so $K$ and $B$ have the same surface area. The radial projection $\partial K\to S^n$ is bi-Lipschitz with the Jacobian $\langle x,N\rangle|x|^{-n-1}$. So $\int F(\frac x{|x|})\,d\sigma=\frac1{|S^n|}\int_{\partial K}F(\frac x{|x|})\frac{\cos\alpha}{|x|^n}d\mathcal H^n$. For $F=\rho^n$ this gives $\int\rho^nd\sigma=\frac1{|S^n|}\int_{\partial K}\cos\alpha\,d\mathcal H^n$. As $\int A_Kd\sigma=\kappa_n\int\rho^nd\sigma$, the first formula follows. $\rho$ is Lipschitz, and at almost every direction $x/|x|$ we have $|\nabla\rho|=\rho\tan\alpha$. So $|\nabla\Phi|^2=|x|^{2n-2}\tan^2\alpha$, and the second formula follows.
Finally $|x|^{n-2}\frac{\sin^2\alpha}{\cos\alpha}=|x|^{n-2}\frac{1+\cos\alpha}{\cos\alpha}(1-\cos\alpha)\le(2+o(1))(1-\cos\alpha)$ by (2.1). $\square$

**Lemma 8 (Theorem 2 of [A] without smoothness).** Let $P_K\equiv c_2$ and $M_K\equiv c_1$. Then $N:=M_K-A_K=c_1-A_K\ge0$ is in $H^t_{\rm inv}$, $t=1+\frac{3m}2>m+\frac12$, $N=0$ at $s=0$, and $c_2-c_1=-\ell_m(N)$, where $\ell_m$ is given by the formulas (1.1) of [A].

*Proof.* (6.2) of [A] holds for $K_i$. $S_{K_i}\to S_K$ weakly, $f_1$ is continuous, $\rho_{K_i}\to\rho_K$ uniformly, and $(\Delta+n)f_1\in L^1$. So (6.2) holds for $K$. Since $P_K$ is constant, $S_K(E)+S_K(-E)$ is a constant multiple of $\mathcal H^n(E)$ for Borel sets $E\subset S^n$ (injectivity of the cosine transform on even measures); so $S_K$ has a bounded density. Therefore (6.3) of [A] holds. $\rho^n$ is Lipschitz, so it is in $H^1$ and $A_K=\kappa_n\mathcal R[\rho^n]\in H^{1+\frac{3m}2}_{\rm inv}$. As in [A], $\ell_m(c_2-A_K)=0$, and $\ell_m(1)=1$.
For the formulas (1.1): on $\{|F|<\frac12\}$ the functions in $H^t_{\rm inv}$ are functions of one variable $s$ in $H^t(-\frac12,\frac12)$, which is contained in $C^m$ for even $m$ and in $C^{1,\alpha}$, $\alpha<1$, for $m=1$; moreover $H^{5/2}(S^4)\subset C^0$. If $F(u)=0$, then $A(u,\cdot)$ is even, so its maximum is at $0$ and $N(u)=0$. $\square$

## 3. A one-sided bound for the second derivative of the section function

**Lemma 9.** For every $\eta>0$ there are $\varepsilon>0$ and $t_0>0$ such that for every invariant convex body $K$ with $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$ and every $u\in S^n$ the function $t\mapsto A(u,t)+\frac{1-\eta}2\varkappa t^2$ is concave on $[-t_0,t_0]$.

*Proof.* By approximation we may assume that $\partial K$ is smooth with positive curvature. Let $|t|\le t_0$, $\omega\in C_u$, $X=X_\omega(t)=\max\{x>0:x\omega+tu\in K\}$, $y=X\omega+tu\in\partial K$, $N=N(y)$. By (2.1) $X=1+o(1)$, $N=y/|y|+o(1)=\omega+o(1)$, and the tangent vector $\gamma'=u+X'\omega$ of the curve $t\mapsto y$ has $X'=-\langle u,N\rangle/\langle\omega,N\rangle=o(1)$. Let $Q=\nabla^2h_K+h_Kg$ at $N$, a positive quadratic form on $N^\perp$; $Q^{-1}$ is the second fundamental form. Differentiating $\langle\gamma',N\rangle=0$ we get $-X''\langle\omega,N\rangle=Q^{-1}(\gamma',\gamma')$. Since $A(u,t)=\frac1n\int_{C_u}X^nd\omega$,
$$-A_{tt}(u,t)=-\int_{C_u}\big(X^{n-1}X''+(n-1)X^{n-2}X'^2\big)d\omega\ \ge\ (1-o(1))\int_{C_u}Q^{-1}(\gamma',\gamma')\,d\omega-o(1).\tag{3.1}$$

*The integrand.* Let $\kappa>0$ be small and fixed; $o_\kappa(1)$ is like $o(1)$, but may depend on $\kappa$. Let $\omega\in C_u$ with $\kappa\le\theta(\omega)\le\frac\pi3-\kappa$, where $\theta=\frac13\arccos F$; let $\nu=\nabla\theta$ be the unit field of [A, (C2)] and $a(\omega)=\langle u,\nu(\omega)\rangle^2$. Write $h(\theta)$ for $h_K$. At $N$ the form $Q$ has the eigenvalue $r_0=h+h''$ in the direction $\nu(N)$; the other eigenvalues are $h+h'\cot(\theta-\frac{k\pi}3)=1+o_\kappa(1)$, because $|h'|=h\tan\alpha=o(1)$. As $\nu(N)=\nu(\omega)+o_\kappa(1)$, for small $\varepsilon,t_0$ (depending on $\kappa$)
$$Q^{-1}(\gamma',\gamma')\ \ge\ \frac{(a-\kappa)_+}{r_0}+1-a-\kappa .\tag{3.2}$$

*Position and normal.* Let $\hat\alpha(\omega)=\theta(y/|y|)$ be the parameter of the position of $y$ and $\hat\theta=\theta(N)$. In the plane of $y$ and $N$ we have $\hat\alpha=\hat\theta+\arctan\frac{h'}h(\hat\theta)$, so $\frac{d\hat\alpha}{d\hat\theta}=\frac{h\,r_0}{h^2+h'^2}$. Hence $\hat\theta=\hat\alpha+\zeta(\hat\alpha)$ with a function $\zeta$ on $[0,\frac\pi3]$,
$$|\zeta|=o(1),\qquad1+\zeta'(\hat\alpha)=\frac{h^2+h'^2}{h\,r_0}=\frac{1+o(1)}{r_0}\ >0 .\tag{3.3}$$

*Integration by parts.* Let $\psi=\psi_{\kappa,u}$ be a smooth function on $C_u$ of the form $\chi_1(a)\chi_2(\theta)$, with $0\le\chi_1(a)\le(a-\kappa)_+$, $\chi_1(a)=0$ for $a\ge1-\kappa$, $\chi_1(a)\ge a-3\kappa$ for $a\le1-2\kappa$, and $\chi_2$ a cut-off function with support in $[\kappa,\frac\pi3-\kappa]$, equal to $1$ on $[2\kappa,\frac\pi3-2\kappa]$, $0\le\chi_2\le1$. Let $\nabla^C$ be the gradient on $C_u$. Then $|\nabla^C\theta|^2=1-a\ge\kappa$ on the support of $\psi$. For fixed $t$, $\omega\mapsto X_\omega(t)$ is the radial function of the section, a convex body in $u^\perp$ close to the unit ball, so $|\nabla^CX|=o(1)$ and $\nabla^C\hat\alpha=\nabla^C\theta+o_\kappa(1)$ on $\operatorname{supp}\psi$. Let $V=\psi\,|\nabla^C\theta|^{-2}\nabla^C\theta$. This is a smooth vector field on $C_u$ with $|\operatorname{div}V|\le C_\kappa$, uniformly in $u$. So with $b=\langle\nabla^C\hat\alpha,\nabla^C\theta\rangle|\nabla^C\theta|^{-2}=1+o_\kappa(1)$
$$\int_{C_u}\zeta'(\hat\alpha)\,b\,\psi\,d\omega=\int_{C_u}\langle\nabla^C(\zeta\circ\hat\alpha),V\rangle d\omega=-\int_{C_u}(\zeta\circ\hat\alpha)\operatorname{div}V\,d\omega=o_\kappa(1).$$
Therefore $\int(1+\zeta'(\hat\alpha))\,b\,\psi=\int\psi+o_\kappa(1)$, and because $(1+\zeta')\psi\ge0$ and $b\le1+o_\kappa(1)$,
$$\int_{C_u}\big(1+\zeta'(\hat\alpha)\big)\psi\,d\omega\ \ge\ \int_{C_u}\psi\,d\omega-o_\kappa(1).\tag{3.4}$$

*Conclusion.* By (3.2), (3.3), (3.4), and $Q^{-1}\ge0$ on the rest of $C_u$,
$$\int_{C_u}Q^{-1}(\gamma',\gamma')\,d\omega\ \ge\ \int_{C_u}\psi\,d\omega+\int_{\{\kappa\le\theta\le\frac\pi3-\kappa\}}(1-a-\kappa)\,d\omega-o_\kappa(1)\ \ge\ \varkappa-\delta(\kappa)-o_\kappa(1),$$
where $\delta(\kappa)$ is at most $C\kappa$ plus twice the measure of $\{\omega\in C_u:\ \theta(\omega)\notin[2\kappa,\frac\pi3-2\kappa]\text{ or }a(\omega)>1-2\kappa\}$. For each $u$ these sets decrease, as $\kappa\to0$, to $\{\omega\in C_u:|F(\omega)|=1\text{ or }\nu(\omega)=\pm u\}$. This is a null set of $C_u$: $F$ is not constant on $C_u$, and $\nu(\omega)=\pm u$ means that $\omega$ lies in one of the 2-planes of commuting matrices through $u$ (conjugates of $D$), orthogonal to $u$; these $\omega$ form a set of dimension at most $m<n-1$. The measures are upper semicontinuous in $u$ (for the second set we restrict $\theta$ to a compact subinterval of $(0,\frac\pi3)$ first), so by Dini's theorem $\delta(\kappa)\to0$ uniformly in $u$. Choose first $\kappa$, then $\varepsilon$ and $t_0$. With (3.1) we get $-A_{tt}\ge(1-\eta)\varkappa$. $\square$

**Corollary (upper bound for $M_K-A_K$).** For almost every $u\in S^n$: $\displaystyle0\le M_K(u)-A_K(u)\le\frac\varkappa2(1+o(1))\,\beta(u)^2$.

*Proof.* $|A(u,t)-\kappa_n(1-t^2)_+^{n/2}|=o(1)$ uniformly, so the maximum of $A(u,\cdot)$ is attained in $[-t_0,t_0]$ if $\varepsilon$ is small. For almost every $u$ the function $\rho$ is differentiable at almost all $\omega\in C_u$, and then $A_t(u,0)=\int_{C_u}\partial_u\Phi\,d\omega=\varkappa\beta(u)$ (compare [A, Section 7]). By Lemma 9 $A(u,t)\le A(u,0)+\varkappa\beta(u)t-\frac{1-\eta}2\varkappa t^2$ for $|t|\le t_0$. Take the maximum over $t$. $\square$

*Regularity of $\beta$ near $s=0$.* $\Phi\in H^1_{\rm inv}$ and $|\lambda_k|\le Ck^{1-\frac{3m}2}$, so $\beta\in H^{\frac{3m}2}_{\rm inv}$; for $|s|<\frac12$ it is a function of one variable in $H^{\frac{3m}2}(-\frac12,\frac12)$, which is contained in $C^{m-1}$ (and in $C^0$ for $m=1$). $\beta$ is odd in $s$, so $\beta=0$ at $s=0$.

## 4. The jet at $s=0$ for $m=4,8$

For $m=4,8$ the functional $\ell_m$ contains derivatives of order $4,\dots,m$, and an upper bound for $N$ is not sufficient.

**Lemma 10.** Let $m\in\{4,8\}$. Then $\frac2\varkappa N=\beta^2(1+e)$ for $|s|\le\frac14$, where $e$ is a function of $s$ with $\|e\|_{C^{m-2}}=o(1)$. Consequently $-\ell_m(N)\le\frac\varkappa2\big[-\ell_m(\beta^2)+o(1)\max_{1\le i\le m-1}|\beta^{(i)}(0)|^2\big]$.

*Proof.* Let $f=1_K-1_B$. $\|f\|_{L^2}=o(1)$, and $f$ is bounded in $BV\cap L^\infty$; so $\|f\|_{H^\tau(\mathbb R^d)}=o(1)$ for every $\tau<\frac12$. The Radon transform is bounded from $H^\tau$ (functions with support in a fixed ball) to $H^{\tau+\frac n2}(S^n\times\mathbb R)$ [Nat86, II.5]. So $A-A_B$ is $o(1)$ in $H^{\tau+\frac n2}$. For $|F(u)|<\frac12$ and $|t|<\frac12$ it is a function $a(s,t)-a_B(t)$ of two variables, so it is $o(1)$ in $C^{m+1}$, because $\tau+\frac n2-1>m+1$ for $\tau$ close to $\frac12$ ($n=3m+1$, $m\ge4$).
Now $a_t(s,0)=\varkappa\beta(s)$ with $\beta(0)=0$, and $a(s,t)=a(s,0)+\varkappa\beta(s)t-\frac\varkappa2t^2\tilde Q(s,t)$ with $\tilde Q=-\frac2\varkappa\int_0^1(1-\xi)a_{tt}(s,\xi t)d\xi$ close to the corresponding function $\tilde Q_B(t)=1+O(t^2)$ of the ball in $C^{m-1}$. The maximum point $t(s)$ of $a(s,\cdot)$ is $o(1)$ in $C^m$ by the implicit function theorem for $a_t=0$. As in [A, Section 7], $t(s)=\beta(s)\eta(s)$, $\eta=(\tilde Q+\frac t2\tilde Q_t)^{-1}|_{t=t(s)}=1+o(1)$ in $C^{m-2}$, and $N=\varkappa\beta^2(\eta-\frac12\eta^2\tilde Q)$. This is the first claim. Write $\beta=s\,b(s)$. Then $\beta^2e=s^2\,b^2e$, and its Taylor coefficients at $0$ up to the order $m$ contain only derivatives of $b$ and $e$ of order $\le m-2$, that is, derivatives of $\beta$ of order $1,\dots,m-1$. $\square$

## 5. Proof of Theorem 5

After a dilatation (which changes $\varepsilon$ by a bounded factor) $P_K\equiv\kappa_n=c_2$. Let $M_K\equiv c_1$, and
$$I=\int V_\Phi\,d\sigma=\frac1n\int|\nabla\Phi|^2d\sigma-\int\beta^2d\sigma .$$
$\Phi$ is invariant and Lipschitz. With $\Phi=\Phi_{\rm odd}+\Phi_{\rm ev}$ we have $I=\int V_{\Phi_{\rm odd}}d\sigma+\frac1n\int|\nabla\Phi_{\rm ev}|^2d\sigma$, and by (2.3) of [A] $I\ge c\int|\nabla\Phi|^2d\sigma$ with $c>0$.

*Lower bound.* By (2.3) and the Corollary in Section 3
$$c_2-c_1=\int(P_K-A_K)\,d\sigma-\int(M_K-A_K)\,d\sigma\ \ge\ \frac\varkappa2\Big[\frac{1-o(1)}n\int|\nabla\Phi|^2d\sigma-(1+o(1))\int\beta^2d\sigma\Big]\ \ge\ \frac\varkappa2(1-o(1))\,I .$$

*Upper bound.* By Lemma 8 $c_2-c_1=-\ell_m(N)$, $N=M_K-A_K$. We show $-\ell_m(N)\le\frac\varkappa2(\Theta_m+o(1))I$.
* $m=1$: $-\ell_1(N)=\int_0^1Ns^{-2}ds\le\frac\varkappa2(1+o(1))\int_0^1\beta^2s^{-2}ds$ by the Corollary. By [A, Lemma 6] for the partial sums of the expansion of $\Phi_{\rm odd}$, and Fatou's lemma, $\int_0^1\beta^2s^{-2}ds\le\Theta_1\int V_{\Phi_{\rm odd}}d\sigma$.
* $m=2$: near $s=0$, $N$ is of class $C^2$ (Lemma 8), $\beta$ is of class $C^1$, $N(0)=\beta(0)=0$, and $N\le\frac\varkappa2(1+o(1))\beta^2$ for almost every, hence for every $s$. So $-\ell_2(N)=N''(0)\le\varkappa(1+o(1))\beta'(0)^2=\frac\varkappa2(1+o(1))\cdot2\beta'(0)^2$, and $2\beta'(0)^2\le\Theta_2\int V_{\Phi_{\rm odd}}d\sigma$ by [A, Lemma 6] (both sides are continuous on $H^1_{\rm inv}$).
* $m=4,8$: Lemma 10, [A, Lemma 6] and $|\beta^{(i)}(0)|^2\le CI$ for $1\le i\le m-1$ ([A, Section 7]). ($\ell_m(\beta^2)$ is a polynomial in $\beta^{(i)}(0)$, $i\le m-1$, so it is continuous on $H^1_{\rm inv}$.)

*Conclusion.* $(1-o(1))I\le(\Theta_m+o(1))I$ and $\Theta_m<1$. If $\varepsilon$ is small, then $I=0$, so $\nabla\Phi=0$ and $\rho_K$ is constant. $\square$

*Proof of Corollary 6.* As Corollary 4 of [A], with Theorem 5 instead of Theorem 3. $\square$

## 6. Remarks

1. For $m=1$ the proof gives a little more, without any assumption on $M_K$: for every invariant convex body $K\subset\mathbb R^5$ near the ball in the Hausdorff metric with $P_K$ constant, $\int(P_K-M_K)d\sigma>\int_0^1(M_K-A_K)s^{-2}ds$ unless $K$ is a ball.
2. *Can the closeness be dropped?* We think so, but have no proof. If $P_K\equiv\kappa_n$, then $S_K=(1+w)\mathcal H^n$ with $w$ odd and $|w|\le1$, and the lowest odd harmonic has degree $3$. This suggests that all invariant bodies of constant brightness are rather close to the ball; we have not proved explicit bounds. For the step function $w=-\operatorname{sgn}F$ and $m=1$ we find $0.92\le\rho_K\le1.18$ [numerical]. For $m=2$ and $w=\lambda F$, $0<\lambda\le0.97$, the ratio of $-\ell_2(M_K-A_K)$ and $\int(P_K-M_K)d\sigma$, which would have to be $1$ for a solution, stays between $0.392$ and $0.400$ [numerical]. A proof would need the estimates of Sections 2 and 3 with explicit constants, for all $|w|\le1$.

## 7. Numerical checks (not used)

`code_A2/check_rough.py`: $m=2$, bodies $h_K=1+c_k\cos3k\theta$, $k=3,7,15,16$, for which the radius of curvature $r_0$ oscillates between $0.1$ and $1.9$, while $|h_K-1|$ is at most $0.011,\,0.002,\,0.0004,\,0.0004$. The formulas behind (2.2) hold in 7 digits for $\int\rho^nd\sigma$ and in 3 digits for $\int|\nabla\Phi|^2d\sigma$ (there the derivative of $\rho$ is taken from a spline), and $-A_{tt}(u,t)/\varkappa$ is between $0.979$ and $1.002$ for 12 pairs $(u,t)$, although $1/r_0$ is between $0.5$ and $10$.
`code_A2/far_from_ball.py`: the numbers of Remark 2 for $m=2$; `code_A2/extreme.py`: the number for $m=1$.

## 8. Steps an auditor should attack hardest

1. Lemma 9: (3.2), (3.3), the integration by parts and the use of $1+\zeta'\ge0$; the order of the choices ($\kappa$ first, then $\varepsilon,t_0$); uniformity in $u$, also for focal $u$.
2. Lemma 7: the change of variables for a non-smooth $\partial K$.
3. Lemma 8: that Theorem 2 of [A] extends to bodies without smoothness if $P_K$ is constant.
4. Lemma 10: the order of the Sobolev embedding ($m=4$: $\tau+\frac{13}2-1>5$), and that $C^{m-2}$ is sufficient for $e$.
5. Section 5: that all errors are relative to $I$.

## 9. Proposed text for the sheet N110 (it replaces the first two sentences of the text in [A, Section 12])

```latex
Let $\Gamma\subset O(d)$, $d\ge3$, be a closed group with an orbit of codimension at most one in $S^{d-1}$. There is $\varepsilon>0$ such that no $\Gamma$-invariant convex body $K$ with $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$ is a
counterexample; if $d\notin\{5,8,14,26\}$, closeness to the ball is not needed. No smoothness is assumed.
```

Bibliography: [Nat86] F. Natterer, *The Mathematics of Computerized Tomography*, Wiley/Teubner, 1986. Others as in [A].
