Curated by Paata Ivanisvili

# Bodies with the symmetry of Cartan's cubic: no solution of the second-order equation, and uniqueness near the ball

Problem id: N110 (is a convex body with $M_K\equiv c_1$, $P_K\equiv c_2$ a ball?). Constructor A, 22 December 2026, 11:27–12:03 PT. Task: `/tmp/coord/N110_cartan.md` (the class of bodies and the first numerics are due to the coordinator).

**Status: PARTIAL for N110 (the question stays open); both questions of the task are answered near the ball.** Bodies in $\mathbb R^{3m+2}$, $m=1,2,4,8$, that are invariant under $SO(3)$, $SU(3)$, $Sp(3)$, $F_4$ on traceless Hermitian $3\times3$ matrices are the only bodies with a symmetry group of cohomogeneity one that are not excluded by the mirror argument or by central symmetry.
(1) In all four cases the second-order equation $V_\varphi=$ const has no odd invariant solution $\varphi\ne0$ of class $C^{1,1}$ (Theorem 1). (2) The focal sets do give a substitute for the mirror argument: an exact linear relation between $P_K$ and the central sections, for all invariant convex bodies (Theorem 2). With it, every invariant body near the ball (in a $C^k$ norm) with $P_K$ and $M_K$ constant is a ball (Theorem 3). So no compact group of cohomogeneity at most one gives a counterexample near the ball (Corollary 4).
Not claimed: anything about invariant bodies far from the ball in $\mathbb R^5,\mathbb R^8,\mathbb R^{14},\mathbb R^{26}$; Lemma V; N110.

## 1. Claims

**Notation.** $M_K(u)=\max_t\mathrm{vol}_{d-1}(K\cap(u^\perp+tu))$, $P_K(u)=\mathrm{vol}_{d-1}(K|u^\perp)$, $A_K(u)=\mathrm{vol}_{d-1}(K\cap u^\perp)$. $n=d-1$; $C_u=S^n\cap u^\perp$; $\mathcal R_u[\cdot]$ is the *mean value* over $C_u$; $\sigma$ is the normalized surface measure of $S^n$. For a Lipschitz function $\varphi$ on $S^n$
$$m_\varphi(u)=\mathcal R_u[\partial_u\varphi],\qquad V_\varphi(u)=\mathcal R_u\big[(\partial_u\varphi-m_\varphi(u))^2\big]=\mathcal R_u[(\partial_u\varphi)^2]-m_\varphi(u)^2 .$$
(On the sheet $V_\varphi$ is this function times the measure of $C_u$.) $V_\varphi=$ const is the second-order form of the two conditions at the ball.

Let $m\in\{1,2,4,8\}$, $d=3m+2$, and let $E\cong\mathbb R^d$ be the space of traceless Hermitian $3\times3$ matrices over $\mathbb R,\mathbb C,\mathbb H,\mathbb O$ with $|x|^2=\operatorname{tr}x^2$. Let $G$ be $SO(3),SU(3),Sp(3),F_4$ with its natural action. *Invariant* means $G$-invariant. $F(x)=\sqrt6\operatorname{tr}x^3$ is Cartan's cubic; $|F|\le1$ on $S^n$, and the orbits of $G$ on $S^n$ are the level sets of $F$. We write $s=F(u)$; an invariant function on $S^n$ is a function of $s\in[-1,1]$.
Let $\ell_m$ be the linear functional on even polynomials in $s$ with
$$\ell_m(s^{2k})=\frac{(-\frac m2)_k}{(\frac12)_k},\quad\text{that is,}\quad\ell_1(w)=w(0)-\int_0^1\frac{w(s)-w(0)}{s^2}ds,\qquad\ell_2(w)=w(0)-w''(0),\qquad\ell_4(w)=w(0)-2w''(0)+\tfrac19w^{(4)}(0),\tag{1.1}$$
and in general, for even $m$, a combination of $w(0),w''(0),\dots,w^{(m)}(0)$. ($(a)_k=a(a+1)\cdots(a+k-1)$.) By these formulas $\ell_m$ is also defined for sufficiently smooth invariant even functions.

> **Theorem 1 (second order).** Let $\varphi\in C^{1,1}(S^n)$ be odd and invariant, and let $V_\varphi$ be constant. Then $\varphi=0$.

> **Theorem 2 (exact relation, instead of the mirror argument).** Let $K$ be an invariant convex body with $C^2$ boundary of positive curvature. Then $\ell_m(P_K-A_K)=0$. In particular, if $P_K\equiv c_2$ and $M_K\equiv c_1$, then
> $$c_2-c_1=-\ell_m(M_K-A_K);\qquad m=1:\ c_2-c_1=\int_0^1\frac{M_K-A_K}{s^2}\,ds,\qquad m=2:\ c_2-c_1=\frac{d^2}{ds^2}\Big|_{s=0}(M_K-A_K).$$

> **Theorem 3 (uniqueness near the ball in this class).** Let $k=2$ if $m=1$ and $k=m+4$ if $m\in\{2,4,8\}$. There is $\delta>0$ such that every invariant convex body $K$ with $\|h_K-1\|_{C^k(S^n)}<\delta$ for which $P_K$ and $M_K$ are constant is a ball.

> **Corollary 4 (cohomogeneity one).** Let $d\ge3$, and let $\Gamma\subset O(d)$ be a closed group with an orbit of codimension at most one in $S^{d-1}$. Let $K$ be a $\Gamma$-invariant convex body with $P_K$ and $M_K$ constant. If $d\notin\{5,8,14,26\}$, then $K$ is a ball. If $d\in\{5,8,14,26\}$, then $K$ is a ball provided that $\|h_K-1\|_{C^{12}}<\delta$, where $\delta>0$ does not depend on $\Gamma$ and $K$.

**Ledger.** Theorems 1–3, Corollary 4 [proved]. In Lemma 6 the numbers for $m=4,8$ are finite sums of rational numbers with an explicit tail bound, computed in exact arithmetic (`code_A/constants.py`); for $m=1,2$ the estimate is done by hand. Facts (C1)–(C3), (3.1), the algebra property of $H^s$, the theorems of Cartan and Münzner, Aleksandrov's theorem [literature]. Numerical checks (Section 9) [numerical, not used].

**The idea in a few lines.** For an invariant $\varphi$ the gradient is normal to the orbits. The function $f_1(x)=(\lambda_{\max}(x)-\lambda_{\min}(x))/\sqrt2$ is linear along the normals (it is linear on a Weyl chamber). If we test the tensor $\nabla\varphi\otimes\nabla\varphi$ with the Hessian of $f_1$, we get $0$. After an inverse cosine transform this is a linear relation $\ell_m(\mathcal R[(\partial_u\varphi)^2])=0$. If $V_\varphi=v$, it says $v=-\ell_m(m_\varphi^2)$.
But $m_\varphi$ is a very smooth and small function: in spherical harmonics $-\ell_m(m_\varphi^2)\le\Theta_m\int V_\varphi$ with $\Theta_m<1$. So $v\le\Theta_mv$ and $v=0$. For convex bodies the same test function and the divergence theorem in a chamber give the exact relation of Theorem 2.

## 2. The class of Cartan

We use the following classical facts [Car39].

* **(C1)** Every $x\in E$ is conjugate to a diagonal matrix. The unit circle of the plane $D$ of real diagonal traceless matrices consists of $u_\theta=\sqrt{\frac23}\operatorname{diag}(\cos\theta,\cos(\theta-\frac{2\pi}3),\cos(\theta+\frac{2\pi}3))$, and $F(u_\theta)=\cos3\theta$. Every orbit in $S^n$ contains exactly one $u_\theta$ with $0\le\theta\le\frac\pi3$. So invariant functions are functions of $\theta\in[0,\frac\pi3]$, or of $s=\cos3\theta$; $x\mapsto-x$ is $\theta\mapsto\frac\pi3-\theta$, $s\mapsto-s$.
* **(C2)** On $S^n$: $|\nabla F|^2=9(1-F^2)$, $\Delta F=-3(n+2)F$. So $|\nabla\theta|=1$ where $|F|<1$. Let $\nu=\nabla\theta$. The integral curves of $\nu$ are great circles; $\nu(u_\theta)=\frac{d}{d\theta}u_\theta\in D$. For invariant $f$: $\nabla f=f'\nu$ and $\nabla^2f(\nu,\nu)=f''$ (derivatives in $\theta$),
$$\Delta f=f''+3m\cot(3\theta)f'=9\big[(1-s^2)f_{ss}-(m+1)sf_s\big].$$
The image of $\sigma$ under $\theta$ has the density $Z^{-1}\sin^m3\theta$, $Z=\int_0^{\pi/3}\sin^m3\theta\,d\theta$.
* **(C3)** The focal sets $\{F=\pm1\}$ are smooth submanifolds of codimension $m+1\ge2$; $\theta$ and $\frac\pi3-\theta$ are the distances from them. For invariant $f$ the eigenvalues of $\nabla^2f$ orthogonal to $\nu$ are $f'\cot(\theta-\frac{k\pi}3)$, $k=0,1,2$, each $m$ times.

**Harmonics.** By (C2) and Gegenbauer's equation, $H_j=C_j^{(m/2)}(F)$ satisfies $\Delta H_j=-3j(3j+n-1)H_j$. So $H_j$ is a spherical harmonic of degree $3j$, and $\hat H_j=H_j/\|H_j\|_{L^2(\sigma)}$, $j\ge0$, is an orthonormal basis of the invariant functions in $L^2(\sigma)$. $H_j$ is odd if and only if $j$ is odd. $\langle\cdot,\cdot\rangle$ is the scalar product of $L^2(\sigma)$.

**Multipliers.** Let $P_k$ be the Legendre polynomial of degree $k$ in dimension $d$, $P_k(1)=1$. For even $\chi$ let $\mathcal R\chi(u)=\mathcal R_u[\chi]$ and $\mathcal C\chi(\theta)=\int|\langle u,\theta\rangle|\chi(u)d\sigma(u)$. For a harmonic $H$ of degree $k$, by rotation invariance: $\mathcal RH=P_k(0)H$ and $\mathcal CH=\hat c_kH$ ($k$ even), $m_H=\lambda_kH$ with $\lambda_k=P_k'(0)$ ($k$ odd). With $\gamma=|S^{n-1}|/|S^n|$, $r_k=k(k+n-1)$:
$$(n-r_k)\,\hat c_k=2\gamma P_k(0),\qquad P_k(0)=(-1)^{\frac k2}\frac{(\frac12)_{k/2}}{(\frac n2)_{k/2}}\ (k\text{ even}),\qquad|\lambda_k|=\frac{r_k}n\cdot\frac{(\frac12)_{(k-1)/2}}{(\frac{n+2}2)_{(k-1)/2}}\ (k\text{ odd}).\tag{2.1}$$
(The first formula is $(\Delta+n)|\langle u,\cdot\rangle|=2\mathcal H^{n-1}|_{C_u}$; the last one is $P_k'=\frac{r_k}nP_{k-1}^{[d+2]}$.) So $|\lambda_k|\le Ck^{1-\frac{3m}2}$, and $\hat c_0>0$. Explicitly
$$m=1:\ |\lambda_k|=\frac{2\,k!!}{(k+1)!!};\qquad m\text{ even}:\ |\lambda_k|=\frac{(n-2)!!}{(k+2)(k+4)\cdots(k+n-3)} .\tag{2.2}$$

**Mean value of $V$.** For $\varphi=\sum_{j\text{ odd}}a_j\hat H_j$: for fixed $\theta$ the mean value of $\langle u,\nabla\varphi(\theta)\rangle^2$ over $u\in C_\theta$ is $|\nabla\varphi(\theta)|^2/n$. Hence, by Fubini,
$$\int V_\varphi\,d\sigma=\frac1n\int|\nabla\varphi|^2d\sigma-\int m_\varphi^2d\sigma=\sum_{j\text{ odd}}c_ja_j^2,\qquad c_j=\frac{9j(j+m)}{3m+1}-\lambda_{3j}^2 .\tag{2.3}$$
$c_1=\frac{9(m+1)}n-\frac9{n^2}>0$, and $c_j$ increases with $j$ ($|\lambda_{3j}|$ decreases). So $c_j\ge c\,j^2$ with $c>0$.

## 3. The test function

As on the sheet (proof of (A4)), $\nabla^2|\langle u,\cdot\rangle|+|\langle u,\cdot\rangle|\,g=2\,u\otimes u\,\mathcal H^{n-1}|_{C_u}$ on $S^n$. By Fubini, for every bounded measurable even field $B$ of symmetric 2-tensors on $S^n$ and every even $\chi\in C^\infty(S^n)$
$$\int\chi(u)\,\mathcal R_u[B(u,u)]\,d\sigma(u)=\frac1{2\gamma}\int\big\langle\nabla^2\mathcal C\chi+\mathcal C\chi\,g,\,B\big\rangle\,d\sigma .\tag{3.1}$$

Let $f_1(\theta)=\cos(\theta-\frac\pi6)$, $0\le\theta\le\frac\pi3$, an even invariant function on $S^n$. ($f_1(x)=(\lambda_{\max}(x)-\lambda_{\min}(x))/\sqrt2$.) On $\{|F|<1\}$, by (C2),
$$f_1''+f_1=0,\qquad(\Delta+n)f_1=\frac{3m\,\sin(2\theta+\frac\pi6)}{\sin3\theta}>0 .\tag{3.2}$$

**Lemma 1.** $f_1\in W^{2,1}(S^n)$, and its second derivatives are the pointwise ones. For $0<r<1$ let $P_rf_1=\sum_ir^{6i}\langle f_1,\hat H_{2i}\rangle\hat H_{2i}$. Then $(P_rf_1)''+P_rf_1\to0$ in $L^1(\sigma)$ as $r\to1$.

*Proof.* $f_1$ is Lipschitz, and by (C3) $|\nabla^2f_1|\le C/\mathrm{dist}(\cdot,\{|F|=1\})$. This is integrable because the codimension is $m+1\ge2$. In the integration by parts over $\{\mathrm{dist}>\epsilon\}$ the boundary terms are $O(\epsilon^m)$. This proves the first statement. $P_rf_1$ is the function $x\mapsto U(rx)$, $U$ the harmonic extension of $f_1$ to the unit ball. $P_r$ commutes with rotations, so with the vector fields $X_{ab}=x_a\partial_b-x_b\partial_a$, and it is an approximate identity in $L^1$. So
$X_{ab}X_{cd}P_rf_1=P_r(X_{ab}X_{cd}f_1)\to X_{ab}X_{cd}f_1$ in $L^1$. At a point $x$ with the normal $\nu$ the second derivative along the great circle $\cos\epsilon\,x+\sin\epsilon\,\nu$ is $\sum q_{ab}q_{cd}X_{ab}X_{cd}f(x)$ with $q_{ab}=x_a\nu_b-x_b\nu_a$ ($a<b$), and $|q_{ab}|\le1$. So $(P_rf_1)''\to f_1''$ in $L^1$, and $f_1''+f_1=0$ almost everywhere. $\square$

**Lemma 2 (closed form).** For all $i\ge0$: $\displaystyle\frac{\langle f_1,H_{2i}\rangle}{\hat c_{6i}}=\frac{\langle f_1,1\rangle}{\hat c_0}\,\ell_m(H_{2i})$. Moreover $|\ell_m(\hat H_{2i})|\le C(1+i)^m$.

*Proof.* Put $\lambda=\frac m2$, so $\frac n2=3\lambda+\frac12$. By Green's formula (Lemma 1) and (3.2), with $x=3\theta$,
$$(n-r_{6i})\langle f_1,H_{2i}\rangle=\langle(\Delta+n)f_1,H_{2i}\rangle=\frac mZ\,K_i,\qquad K_i=\int_0^\pi\cos\big(\tfrac23(x-\tfrac\pi2)\big)\,\sin^{2\lambda-1}x\;C_{2i}^{(\lambda)}(\cos x)\,dx .$$
By (2.1) $\langle f_1,H_{2i}\rangle/\hat c_{6i}=\frac m{2\gamma Z}K_i/P_{6i}(0)$. So we have to show $K_i/P_{6i}(0)=K_0\,\ell_m(C_{2i}^{(\lambda)})$. This follows from
$$\text{(E1)}\ \ \ell_m(C_{2i}^{(\lambda)})=(-1)^i\frac{(\lambda)_i}{i!}\Big[\frac{(\lambda+\frac12)_i}{(\frac12)_i}\Big]^2,\qquad\text{(E2)}\ \ \frac{K_i}{K_0}=\frac{(\lambda)_i(\lambda+\frac12)_i(\frac16)_i(\frac56)_i}{i!\,(\frac12)_i(\lambda+\frac16)_i(\lambda+\frac56)_i},$$
$$\text{(E3)}\ \ P_{6i}(0)=(-1)^i\frac{(\frac12)_{3i}}{(3\lambda+\frac12)_{3i}}=(-1)^i\frac{(\frac16)_i(\frac12)_i(\frac56)_i}{(\lambda+\frac16)_i(\lambda+\frac12)_i(\lambda+\frac56)_i}.$$
(E3) is (2.1) and $(3a)_{3i}=27^i(a)_i(a+\frac13)_i(a+\frac23)_i$. We use Saalschütz's sum: ${}_3F_2(-N,a,b;c,1+a+b-c-N;1)=\frac{(c-a)_N(c-b)_N}{(c)_N(c-a-b)_N}$.
*(E1):* $C_{2i}^{(\lambda)}(s)=(-1)^i\frac{(\lambda)_i}{i!}{}_2F_1(-i,i+\lambda;\frac12;s^2)$, so $\ell_m(C_{2i}^{(\lambda)})=(-1)^i\frac{(\lambda)_i}{i!}{}_3F_2(-i,i+\lambda,-\lambda;\frac12,\frac12;1)$. Apply the formula with $N=i$, $c=\frac12$: the value is $\frac{(\frac12-i-\lambda)_i(\frac12+\lambda)_i}{(\frac12)_i(\frac12-i)_i}$, and $(\frac12-i-\lambda)_i=(-1)^i(\frac12+\lambda)_i$, $(\frac12-i)_i=(-1)^i(\frac12)_i$.
*(E2):* Let $\beta=\frac23$, $p=\lambda+\frac{1+\beta}2$, $p'=\lambda+\frac{1-\beta}2$. We have $C_{2i}^{(\lambda)}(\cos x)=\sum_{k=0}^{2i}\frac{(\lambda)_k(\lambda)_{2i-k}}{k!(2i-k)!}\cos((2i-2k)x)$ and $\int_{-\pi/2}^{\pi/2}\cos^{2\lambda-1}y\,\cos\alpha y\,dy=\frac{c(\lambda)}{\Gamma(\lambda+\frac{1+\alpha}2)\Gamma(\lambda+\frac{1-\alpha}2)}$. With $x=\frac\pi2+y$ and the symmetry $k\mapsto2i-k$,
$$K_i=c(\lambda)\sum_{k=0}^{2i}(-1)^{i-k}\frac{(\lambda)_k(\lambda)_{2i-k}}{k!(2i-k)!}\,\frac1{\Gamma(p+i-k)\,\Gamma(p'-i+k)} .$$
The sum is its first term times ${}_3F_2(-2i,\lambda,1-p-i;\,p'-i,1-\lambda-2i;1)$. As $p+p'=2\lambda+1$, Saalschütz's formula applies with $N=2i$, $c=p'-i$, and gives $\frac{(\frac{1-\beta}2-i)_{2i}\,(2\lambda)_{2i}}{(p'-i)_{2i}\,(\lambda)_{2i}}$. Hence $K_i=c(\lambda)\frac{(2\lambda)_{2i}}{(2i)!}\cdot\frac{(\frac{1+\beta}2)_i(\frac{1-\beta}2)_i}{\Gamma(p+i)\Gamma(p'+i)}$, which is (E2), because $(2\lambda)_{2i}=4^i(\lambda)_i(\lambda+\frac12)_i$ and $(2i)!=4^ii!(\frac12)_i$.
The bound follows from (E1) and $\|C_{2i}^{(\lambda)}\|^2=\frac\lambda{2i+\lambda}\frac{(2\lambda)_{2i}}{(2i)!}$. $\square$

**Proposition 3 (linear relation).** Let $\varphi$ be an invariant Lipschitz function on $S^n$ and $\Psi(u)=\mathcal R_u[(\partial_u\varphi)^2]$. Then $\displaystyle\lim_{r\to1}\sum_ir^{6i}\,\ell_m(\hat H_{2i})\,\langle\Psi,\hat H_{2i}\rangle=0$.

*Proof.* $\Psi$ is even, bounded and invariant, and $\Psi(u)=\mathcal R_u[B(u,u)]$ with $B=\nabla\varphi\otimes\nabla\varphi=\varphi'^2\,\nu\otimes\nu$. The function $\chi_r=\sum_ir^{6i}\frac{\langle f_1,\hat H_{2i}\rangle}{\hat c_{6i}}\hat H_{2i}$ is smooth, and $\mathcal C\chi_r=P_rf_1$. By (3.1) $\int\chi_r\Psi\,d\sigma=\frac1{2\gamma}\int\varphi'^2\,[(P_rf_1)''+P_rf_1]\,d\sigma$, which tends to $0$ by Lemma 1. By Lemma 2 the left side is $\frac{\langle f_1,1\rangle}{\hat c_0}$ times the sum in the statement, and $\langle f_1,1\rangle>0$. $\square$

## 4. The spectral estimate

Let $H^t_{\rm inv}$ be the space of invariant functions in the Sobolev space $H^t(S^n)$; its norm is equivalent to $\big(\sum(1+j)^{2t}\langle w,\hat H_j\rangle^2\big)^{1/2}$. By Lemma 2 the series $\ell_m(w):=\sum_i\ell_m(\hat H_{2i})\langle w,\hat H_{2i}\rangle$ converges absolutely and is continuous on the even functions in $H^t_{\rm inv}$ if $t>m+\frac12$. On polynomials it is the functional (1.1).

**Lemma 4.** For $\varphi\in H^2_{\rm inv}$, odd, we have $m_\varphi\in H^{t}_{\rm inv}$, $m_\varphi^2\in H^t_{\rm inv}$ with $t=\frac{3m}2+1>m+\frac12$, and $\varphi\mapsto\ell_m(m_\varphi^2)$ is continuous on $H^2_{\rm inv}$.

*Proof.* $m_\varphi=\sum a_j\lambda_{3j}\hat H_j$ and $|\lambda_{3j}|\le Cj^{1-3m/2}$. $H^t(S^n)$ is an algebra because $t>\frac n2=\frac{3m+1}2$. $\square$

**Lemma 5.** For odd $j$: $\int_0^1P_j(s)^2s^{-2}ds=1$, $P_j$ the classical Legendre polynomials.
*Proof.* $P_j(s)/s$ is an even polynomial of degree $j-1$. Integration by parts gives $\int_0^1\frac{P_j^2}{s^2}ds=-1+\int_{-1}^1\frac{P_j}sP_j'ds=-1+\big[\frac{P_j}sP_j\big]_{-1}^1-\int_{-1}^1\big(\frac{P_j}s\big)'P_jds=-1+2-0$. $\square$

**Lemma 6.** For every odd $\varphi\in H^2_{\rm inv}$: $\ -\ell_m(m_\varphi^2)\le\Theta_m\int V_\varphi\,d\sigma$ with $\Theta_1=0.71$, $\Theta_2=0.43$, $\Theta_4=0.46$, $\Theta_8=0.43$.

*Proof.* By Lemma 4 we may assume that $\varphi=\sum a_j\hat H_j$ is a finite sum. Put $x_j=\sqrt{c_j}\,a_j$, so $\int V_\varphi=\sum x_j^2$, and $m_\varphi=\sum_jx_jg_j(s)$, $g_j=\lambda_{3j}c_j^{-1/2}\hat H_j$. All $g_j$ are odd polynomials in $s$.

*$m=1$.* Here $\hat H_j=\sqrt{2j+1}\,P_j$. If $w(0)=0$, then $-\ell_1(w)=\int_0^1w\,s^{-2}ds$. By the Cauchy–Schwarz inequality and Lemma 5, $-\ell_1(m_\varphi^2)\le\sum x_j^2\cdot\sum_j\frac{(2j+1)\lambda_{3j}^2}{c_j}$. The term $j=1$ is $\frac37$ ($\lambda_3^2=\frac9{16}$, $c_1=\frac{63}{16}$). For $j\ge3$ we have $\lambda_k^2=4\big(\frac{k!!}{(k+1)!!}\big)^2<\frac4{k+2}$, so $(2j+1)\lambda_{3j}^2<\frac{4(2j+1)}{3j+2}<\frac83$, and $c_j\ge\frac94j(j+1)-\frac4{3j+2}\ge\frac94j^2$. The sum is at most
$\frac37+\frac{32}{27}\sum_{j=3,5,\dots}\frac1{j^2}=\frac37+\frac{32}{27}\big(\frac{\pi^2}8-1\big)<0.71$.

*$m=2$.* Here $\hat H_j=U_j$, $|U_j'(0)|=j+1$ for odd $j$, and $-\ell_2(m_\varphi^2)=2m_\varphi'(0)^2\le\sum x_j^2\cdot2\sum_j\frac{\lambda_{3j}^2(j+1)^2}{c_j}$, $\lambda_{3j}=\frac{\pm15}{9(j+1)^2-1}$, $c_j=\frac97j(j+2)-\lambda_{3j}^2$. The term $j=1$ is $\frac25$. For $j\ge3$ we have $\lambda_{3j}^2(j+1)^2\le\frac{2.82}{(j+1)^2}$ and $c_j\ge1.2(j+1)^2$; so the other terms are at most $\frac{4.7}{(j+1)^4}$ and their sum is at most $\frac{4.7}{16}\big(\frac{\pi^4}{90}-1\big)<0.025$.

*$m=4,8$.* $\ell_m(s^{2k})=0$ for $2k>m$. Let $\mu_i$ be the coefficient of $s^i$ in $m_\varphi$. Then $-\ell_m(m_\varphi^2)=-\sum_{i+i'\le m}\ell_m(s^{i+i'})\mu_i\mu_{i'}$ ($i,i'$ odd) and $|\mu_i|\le N_i\big(\sum x_j^2\big)^{1/2}$, where $N_i^2=\sum_jg_{j,i}^2$, $g_{j,i}$ the coefficient of $s^i$ in $g_j$. The numbers
$$g_{j,i}^2=\frac{\lambda_{3j}^2}{c_j}\Big(\frac{2^i(\lambda)_{(i+j)/2}}{i!\,(\frac{j-i}2)!}\Big)^2\frac{(j+\lambda)\,j!}{\lambda\,(2\lambda)_j}\qquad(\lambda=\tfrac m2,\ j\ge i)$$
are rational and decay like $j^{2i-3m}$. For $m=4$, $j\ge21$ and for $m=8$, $j\ge41$ the numbers $j^3g_{j,i}^2$ decrease in $j$ (a rational inequality; after the shift of the variable all coefficients are positive), so the tail after $J$ is at most $\frac J4g_{J,i}^2$. This gives $N_1\le0.3067$, $N_3\le0.0499$ for $m=4$ and $N_1\le0.2113$, $N_3\le0.0088$, $N_5\le0.0017$, $N_7\le0.0009$ for $m=8$. So
$$\Theta_4\le4N_1^2+\tfrac{16}3N_1N_3<0.46,\qquad\Theta_8\le8N_1^2+32N_1N_3+\tfrac{64}5(N_3^2+2N_1N_5)+\tfrac{256}{35}(N_1N_7+N_3N_5)<0.43 .\qquad\square$$

(The best constants are $0.475$, $0.424$, $0.385$, $0.360$ [numerical]. The term $j=1$, i.e. $\varphi=F$, alone gives $\frac{m+2}{3m+4}$.)

## 5. Proof of Theorem 1

Let $V_\varphi=v$. Then $v\ge0$, and $\Psi(u)=\mathcal R_u[(\partial_u\varphi)^2]=v+m_\varphi(u)^2$. $\varphi\in C^{1,1}\subset H^2$. By Lemma 4 $m_\varphi^2\in H^t_{\rm inv}$, $t>m+\frac12$, so the sum in Proposition 3 converges absolutely for $r=1$, and Proposition 3 gives
$$v=-\ell_m(m_\varphi^2)\le\Theta_m\int V_\varphi\,d\sigma=\Theta_mv .$$
As $\Theta_m<1$, $v=0$. By (2.3) all $a_j=0$, so $\varphi=0$. $\square$

*Remark.* The proof uses only that $\varphi$ is Lipschitz and in $H^2$, and that $V_\varphi=v$ almost everywhere.

## 6. Proof of Theorem 2

Let $K$ be as in Theorem 2. $G$ has no fixed vector $\ne0$, so the centroid of $K$ is $0$ and $0\in\operatorname{int}K$. Let $h(\theta)=h_K(u_\theta)$. The boundary point with the outer normal $u_\theta$ is $x(\theta)=hu_\theta+h'\nu(u_\theta)\in D$ by (C2). Its polar angle in $D$ is $\theta+\arctan\frac{h'}h$; its derivative is $\frac{h(h+h'')}{h^2+h'^2}>0$, and $h'=0$ at $\theta=0,\frac\pi3$. So for $0<\theta<\frac\pi3$ the point $x(\theta)$ and its normal lie in the same open sector $D^+=\{ru_\alpha:r>0,\,0<\alpha<\frac\pi3\}$.

Extend $f_1$ to $\mathbb R^d$ as a function homogeneous of degree $1$. On $D^+$ it is $x\mapsto\langle x,q\rangle$, $q=u_{\pi/6}$, and its gradient in $\mathbb R^d$ is there the constant vector $q$ (it has no components orthogonal to $D$, since $f_1$ is a function of $|x|$ and $\theta$). Therefore, at the boundary point $x$ with the normal $N$, for all $x$ outside a set of measure zero, by invariance,
$$f_1(N)=\langle N,\nabla f_1(x)\rangle .\tag{6.1}$$
$\nabla f_1$ is bounded, and $|\nabla^2f_1|\le C\,|x|^{-1}\mathrm{dist}(x/|x|,\{|F|=1\})^{-1}$ is locally integrable; as in Lemma 1 the divergence theorem holds. Let $S_K$ be the surface area measure, $\rho_K$ the radial function. Since $\Delta_{\mathbb R^d}f_1$ is homogeneous of degree $-1$ and equal to $(\Delta+n)f_1$ on $S^n$,
$$\int_{S^n}f_1\,dS_K=\int_{\partial K}\langle N,\nabla f_1(x)\rangle\,d\mathcal H^n=\int_K\Delta f_1\,dx=\frac1n\int_{S^n}\rho_K^n\,(\Delta+n)f_1\,d\mathcal H^n .\tag{6.2}$$

Let $s_K$ be the density of $S_K$ with respect to $\mathcal H^n$. By Cauchy's formula $P_K=\frac{|S^n|}2\mathcal C[s_K]$, and $A_K=\frac{|S^{n-1}|}n\mathcal R[\rho_K^n]$. By (2.1) and Lemma 2, for $0<r<1$,
$$\sum_ir^{6i}\ell_m(\hat H_{2i})\langle P_K-A_K,\hat H_{2i}\rangle=\frac{\hat c_0|S^n|}{2\langle f_1,1\rangle}\Big[\langle P_rf_1,s_K\rangle-\frac1n\big\langle P_r[(\Delta+n)f_1],\rho_K^n\big\rangle\Big]\longrightarrow0\qquad(r\to1)\tag{6.3}$$
by (6.2), because $f_1$ and $(\Delta+n)f_1$ are in $L^1$ and $s_K,\rho_K^n$ are bounded and continuous. By (2.1) $|P_k(0)|\le Ck^{-(n-1)/2}$ and $|\hat c_k|\le Ck^{-(n+3)/2}$. As $\rho_K^n\in C^2$ and $s_K\in C^0$, both $A_K$ and $P_K$ are in $H^t_{\rm inv}$ with $t=2+\frac{3m}2>m+\frac12$. So the sum converges absolutely for $r=1$ (Section 4), and
$$\ell_m(P_K-A_K)=0 .\tag{6.4}$$
On $H^t_{\rm inv}$, $t>m+\frac12$ ($t>\frac52$ if $m=1$), the functional $\ell_m$ is given by the formulas (1.1): they agree on polynomials, and both sides are continuous, since on $\{|F|<\frac12\}$ the norm of $H^t_{\rm inv}$ is equivalent to the norm of $H^t(-\frac12,\frac12)$ in the variable $s$, which controls $m$ derivatives (for $m=1$: the Hölder norm of $C^{1,\alpha}$; and $H^t(S^4)\subset C^0$).

Finally let $M_K\equiv c_1$. As $\ell_m(1)=1$, (6.4) gives $\ell_m(M_K-A_K)=c_1-c_2$. If $F(u)=0$, then $-u\in Gu$, so $t\mapsto\mathrm{vol}_n(K\cap(u^\perp+tu))$ is even; by the Brunn–Minkowski theorem its maximum is at $t=0$. So $M_K-A_K=0$ at $s=0$. This gives the formulas for $m=1,2$. $\square$

**Comparison with the mirror argument.** For bodies of revolution the chamber is a half-plane, the function that is linear on it is $f=|x_\perp|$ ($x_\perp$ the component orthogonal to the axis $\mathbb Re$), it is, up to a constant factor, the cosine transform of the uniform measure on $S^n\cap e^\perp$, and the same computation gives $\int_{S^n\cap e^\perp}(P_K-A_K)=0$. As $P_K\ge A_K$, this means $P_K=A_K$ for $u\perp e$, which is the mirror argument. For Cartan's class the functional is not positive, and the relation does not force $P_K=M_K$ anywhere. It is only one linear relation, and one needs Lemma 6 in addition.

## 7. Proof of Theorem 3

$C$ denotes constants that depend only on $m$; $O(\delta)$ is bounded by $C\delta$ uniformly in $u$. Let $\|h_K-1\|_{C^k}\le\delta$, $P_K\equiv c_2$, $M_K\equiv c_1$, and $A(u,t)=\mathrm{vol}_n(K\cap(u^\perp+tu))$.

**Sections.** For $\omega\in C_u$, $|y|\le\frac12$ let $X_{u,\omega}(y)=\max\{x>0:x\omega+yu\in K\}$ and $Z_{u,\omega}=\frac1nX_{u,\omega}^n$. Then
$$A(u,t)=\int_{C_u}Z_{u,\omega}(t)\,d\omega,\qquad P_K(u)=\int_{C_u}\max_yZ_{u,\omega}(y)\,d\omega .$$
The second fundamental form of $\partial K$ is the inverse of $\nabla^2h_K+h_Kg=g+O(\delta)$. So $X_{u,\omega}$ is $O(\delta)$-close to $\sqrt{1-y^2}$ in $C^2[-\frac12,\frac12]$; for $|y|\le C\delta$ we have $Z''_{u,\omega}(y)=-1+O(\delta)$. The maximum points of $X_{u,\omega}$ and the maximum point $\tau(u)$ of $A(u,\cdot)$ are $O(\delta)$. Let $\Phi=\frac{\rho_K^{n-1}}{n-1}$ on $S^n$. In the plane of $\omega,u$ the curve $\partial K$ has at $y=0$ the slope $X'_{u,\omega}(0)=\partial_u\rho_K(\omega)/\rho_K(\omega)$. Hence
$$Z'_{u,\omega}(0)=\partial_u\Phi(\omega),\qquad Z'_{u,\omega}(t)=\partial_u\Phi(\omega)-(1+O(\delta))\,t\quad(|t|\le C\delta).$$
$\Phi$ is invariant; write $\Phi=\Phi_{\rm odd}+\Phi_{\rm ev}$, $\beta=m_\Phi=m_{\Phi_{\rm odd}}$ ($\partial_u\Phi_{\rm ev}$ is odd on $C_u$), $\varkappa=|S^{n-1}|$, and
$$I=\int V_\Phi\,d\sigma=\int V_{\Phi_{\rm odd}}d\sigma+\int\mathcal R_u[(\partial_u\Phi_{\rm ev})^2]\,d\sigma(u).$$
By (2.3) $\int\beta^2d\sigma\le CI$. If $m\ge2$, then also $|\beta^{(i)}(0)|^2\le CI$ for $0\le i\le m-1$ (derivatives in $s$), because $|\lambda_{3j}|\,|\hat H_j^{(i)}(0)|\,c_j^{-1/2}\le Cj^{i-\frac{3m}2}$ is square summable.

**(a) Lower bound: $c_2-c_1\ge\frac\varkappa2(1-C\delta)I$.** If $Z''=-1+O(\delta)$ between $t$ and the maximum point, then $\max Z-Z(t)=\frac{1+O(\delta)}2Z'(t)^2$. So with $\tau=\tau(u)$, $w=\partial_u\Phi$:
$$c_2-c_1=P_K(u)-A(u,\tau)=\tfrac\varkappa2(1+O(\delta))\,\mathcal R_u\big[(w-\tau+O(\delta)\tau)^2\big]\ge\tfrac\varkappa2\big[(1-C\delta)\mathcal R_u[(w-\tau)^2]-C\delta\tau^2\big].$$
Here $\mathcal R_u[(w-\tau)^2]=V_\Phi(u)+(\beta-\tau)^2$ and $\tau^2\le2\beta^2+2(\beta-\tau)^2$. So for small $\delta$ the right side is at least $\frac\varkappa2[(1-C\delta)V_\Phi(u)-C\delta\beta(u)^2]$. Integrate over $u$.

**(b) Upper bound: $c_2-c_1\le\frac\varkappa2(\Theta_m+C\delta)I$.** By Theorem 2 $c_2-c_1=-\ell_m(N)$, $N=M_K-A_K=\max_tA(u,t)-A(u,0)$. We have $A_t(u,0)=\varkappa\beta(u)$ and $A_{tt}(u,t)=-\varkappa(1+O(\delta))$ for $|t|\le C\delta$.
*$m=1$.* So $N=\frac\varkappa2(1+O(\delta))\beta^2$, and $c_2-c_1=\int_0^1Ns^{-2}ds\le\frac\varkappa2(1+C\delta)\int_0^1\beta^2s^{-2}ds=\frac\varkappa2(1+C\delta)(-\ell_1(\beta^2))$. By Lemma 6 for $\Phi_{\rm odd}$ this is $\le\frac\varkappa2(1+C\delta)\Theta_1I$.
*$m\ge2$.* Let $u=u(s)$ be the point $u_\theta$ with $\cos3\theta=s$, $|s|\le\frac12$, and $a(s,t)=A(u(s),t)$. As $k=m+4$, $a$ is $O(\delta)$-close to $\kappa_n(1-t^2)^{n/2}$ in $C^{m+3}$, and $\beta$ is $O(\delta)$ in $C^{m+2}$ with $\beta(0)=0$. Write $a(s,t)=a(s,0)+\varkappa\beta(s)t-\frac\varkappa2t^2Q(s,t)$. The maximum point $t(s)$ is a solution of $t\,(Q+\frac t2Q_t)=\beta$, so $t(s)=\beta(s)\eta(s)$ with $\eta=(Q+\frac t2Q_t)^{-1}|_{t=t(s)}$. By the implicit function theorem $t(\cdot)=O(\delta)$ in $C^m$, so $Q(s,t(s))=1+O(\delta)$ and $\eta=1+O(\delta)$ in $C^m$.
Hence $N=\varkappa\beta^2(\eta-\frac12\eta^2Q)=\frac\varkappa2\beta^2(1+e)$ with $\|e\|_{C^m[-1/2,1/2]}\le C\delta$. $\ell_m$ contains derivatives at $0$ of order $\le m$, and $\beta(0)=0$; so $|\ell_m(\beta^2e)|\le C\delta\max_{i\le m-1}|\beta^{(i)}(0)|^2\le C\delta I$. With Lemma 6 for $\Phi_{\rm odd}$, $c_2-c_1=-\frac\varkappa2\ell_m(\beta^2)-\frac\varkappa2\ell_m(\beta^2e)\le\frac\varkappa2(\Theta_m+C\delta)I$.

**Conclusion.** $(1-\Theta_m-C\delta)I\le0$. If $\delta$ is small, then $I=0$, so $\Phi_{\rm odd}=0$ by (2.3) and $\nabla\Phi_{\rm ev}=0$. So $\rho_K$ is constant. $\square$

## 8. Proof of Corollary 4; other groups; what remains

*Proof of Corollary 4.* Let $\Gamma_0$ be the identity component. If it is transitive on $S^{d-1}$, $K$ is a ball. Otherwise its principal orbits are connected hypersurfaces of $S^{d-1}$ with constant principal curvatures. By Münzner [Mün80] they are level sets of a homogeneous polynomial $F$ of degree $g$, where $g\in\{1,2,3,4,6\}$ is the number of different principal curvatures, and every continuous $\Gamma_0$-invariant function on $S^{d-1}$ is a function of $F$. If $g$ is even, then $h_K$ is even, $K=-K$, and $K$ is a ball because $P_K$ is constant (Aleksandrov). If $g=1$, $K$ is a body of revolution, and the mirror argument applies (sheet, Part B, (i)). If $g=3$, then by Cartan [Car39] $F$ is, up to an isometry, the cubic of Section 1, so $d\in\{5,8,14,26\}$ and $h_K$ is a function of $F$, that is, $K$ is invariant under $G$. Apply Theorem 3 ($k\le12$). $\square$

*Higher cohomogeneity.* Let $\Gamma\subset O(d)$ be a compact *connected* group whose action is polar, with section $\mathfrak t$ and Weyl chamber $\mathfrak t^+$, $q\in\mathfrak t$, and $f_q(x)=\langle x^+,q\rangle$, where $x^+$ is the point of $\Gamma x$ in $\overline{\mathfrak t^+}$. The proof of (6.2) works for $f_q$: a boundary point and its normal lie in the same chamber, and the union of the orbits of the points on the walls has codimension $\ge2$ in $\mathbb R^d$. (Finite reflection groups are not included: there the gradient of $f_q$ jumps on the walls.) So $\int f_q\,dS_K=\int_K\Delta f_q\,dx$ for all $\Gamma$-invariant convex bodies: one linear relation between $P_K$ and $A_K$ for each $q$ (only the even part of $f_q$ counts). For the groups of higher cohomogeneity Theorem 3 is thereby reduced to an inequality like Lemma 6. We have not examined it.

*What remains.* (i) Invariant bodies in $\mathbb R^5,\mathbb R^8,\mathbb R^{14},\mathbb R^{26}$ that are not close to the ball: Theorem 2 is one necessary condition, for example $c_2-c_1=\int_0^1(M_K-A_K)s^{-2}ds$ in $\mathbb R^5$; we found no contradiction and no example. The lower bound (a) uses that $\partial K$ has almost constant curvature. (ii) Closeness in the Hausdorff metric instead of $C^k$. (iii) N110 and Lemma V without symmetry: the method needs a function whose Hessian (plus itself) annihilates $\nabla\varphi$, and this comes from the symmetry.

## 9. Numerical checks (not used in the proofs)

* `code_A/check_identity.py`: $\ell_m(\mathcal R[(\partial_u\varphi)^2])=0$ for $\varphi=P(F)$, $P'(t)=1-0.7t^2+2t^4$, by quadrature over $u^\perp$: at most $3\cdot10^{-13}$ for $m=1,2,4,8$.
* `code_A/check_bodies.py`: (E1), (E2) to 25 digits; (6.2) and (6.4), $m=1,2,4$, for the bodies $h_K=1+AF-B(2F^2-1)$. For $(A,B)=(0.05,0.005)$ (radii of curvature between $0.71$ and $1.58$) $|\ell_m(P_K-A_K)|\le5\cdot10^{-11}$, while $P_K-A_K$ is about $0.01$ to $0.06$. For $(0.1,0.02)$ (radii between $0.19$ and $2.5$) (6.2) holds in 9 digits, and (6.4) up to the error of the quadrature, $5\cdot10^{-5}$.
* `code_A/constants.py`: the constants of Lemma 6 in rational arithmetic.
* For $m=2$ the equation $V_\varphi=v$ is an ordinary differential equation. With $p(\tau)=\varphi(u_{\tau+\pi/2})$, $t(\tau)=m_\varphi(u_\tau)$, $c=\cos3\tau$, $s=\sin3\tau$, $0\le\tau\le\frac\pi6$, it is equivalent to
$$t''=8t+(15p-6t')\tfrac cs,\qquad5c^2(p'+t)^2=(18-c^2)v-30c\,p\,(st+ct')-10cs\,tt'+(10c^2-4)t'^2+(20c^2-14)t^2,$$
with $p(0)=t'(0)=0$, $p'(\frac\pi6)=t(\frac\pi6)=0$. The solutions from $\tau=0$ form a one-parameter family. For $v=1$ we find numerically (`code_A/shooting_m2.py`): if $t(0)\notin[-1.374,0.088]$, then $p'$ has a square root singularity at an interior point; for $t(0)$ in this interval $t(\frac\pi6)$ increases with $t(0)$ and vanishes only for $t(0)=-0.3739$, and there $t'(\frac\pi6)^2=1.75$ instead of the value $\frac92$ which regularity requires. This is an independent confirmation of Theorem 1 for $m=2$.

## 10. Literature and novelty

* The class of bodies was proposed by the coordinator. The question itself: [NRZ13], [ANRY]. Isoparametric hypersurfaces with three principal curvatures: [Car39]; degree and possible $g$: [Mün80].
* Two web searches on 22 December 2026 (convex bodies invariant under polar representations or with isoparametric symmetry, sections and projections; Bonnesen's question with the symmetry of the Cartan cubic) gave nothing on this combination. This is a short search, not a systematic one. Convex hulls of orbits of polar representations are studied in arXiv:0909.0379, without sections or projections.
* For $m=2$ formulas of Harish-Chandra type make the section function of an invariant body local; this is behind the differential equation of Section 9. It is not used in the proofs.

Verdict: Theorems 1–3 and Corollary 4 NEW AS FAR AS WE CAN TELL (after a short search).

## 11. Steps an auditor should attack hardest

1. Lemma 2: the two applications of Saalschütz's formula and (E3); sign and value of $\ell_m(s^{2k})$. (Numerical test: `check_identity.py`, which does not use Lemma 2.)
2. Proposition 3: (3.1), the $L^1$ convergence in Lemma 1 near the focal sets for $m=1$ (codimension 2).
3. Lemma 4 and Section 5: that the limit $r\to1$ may be taken for $C^{1,1}$ functions.
4. Lemma 6: $c_j$, $\lambda_{3j}$, and the bounds for $m=4,8$.
5. (6.1): boundary point and normal in the same chamber; divergence theorem for a gradient that is singular on the cone over the focal sets.
6. Section 7, (a): the error terms are relative to $I$; (b) for $m\ge2$: $N=\frac\varkappa2\beta^2(1+e)$ with $e$ small in $C^m$.
7. Corollary 4: use of Münzner's and Cartan's theorems.

## 12. Proposed text for the sheet N110 (section "Our progress", Part B)

```latex
\item[(v)] \emph{Symmetry groups of cohomogeneity one.} Let $\Gamma\subset O(d)$, $d\ge3$, be a closed group with an orbit of codimension at most one in $S^{d-1}$. No $\Gamma$-invariant convex body that is close to the unit ball in $C^{12}$ is a
counterexample; if $d\notin\{5,8,14,26\}$, closeness to the ball is not needed. The only case that is not settled by central symmetry or by (i) is the case of the isometry groups $SO(3)$, $SU(3)$, $Sp(3)$, $F_4$ of the projective planes, acting on the
traceless Hermitian $3\times3$ matrices over $\R$, $\C$, $\mathbb H$, $\mathbb O$ ($d=3m+2$, $m=1,2,4,8$). There is no mirror hyperplane there. In this class the equation $V_\varphi=\mathrm{const}$ has no odd solution $\varphi\ne0$ of class $C^{1,1}$.
\emph{Idea of the proof.} The function $f(x)=\lambda_{\max}(x)-\lambda_{\min}(x)$ is linear on each Weyl chamber, and a boundary point of an invariant convex body and its outer normal lie in the same chamber. So the divergence theorem gives
$\int f\,dS_K=\int_K\Delta f$, where $S_K$ is the surface area measure. This is a linear relation between the projections and the central sections $A_K$ of $K$; for $d=5$ and constant $P_K$, $M_K$ it says
$c_2-c_1=\int_0^1(M_K-A_K)s^{-2}\,ds$, where $s=\sqrt6\operatorname{tr}u^3$. Near the ball an estimate in spherical harmonics shows that the right side is at most $0.71+o(1)$ times the left side; so $c_1=c_2$. Invariant bodies far from the ball in dimensions $5,8,14,26$ are not excluded.
```

Bibliography: [ANRY] M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, *Analysis and geometry near the unit ball: proofs, counterexamples, and open questions* (2023). [Car39] É. Cartan, *Sur des familles remarquables d'hypersurfaces isoparamétriques dans les espaces sphériques*, Math. Z. 45 (1939), 335–367. [Mün80] H. F. Münzner, *Isoparametrische Hyperflächen in Sphären*, Math. Ann. 251 (1980), 57–71; II, Math. Ann. 256 (1981), 215–232. [NRZ13] F. Nazarov, D. Ryabogin, A. Zvavitch, *Non-uniqueness of convex bodies with prescribed volumes of sections and projections*, Mathematika 59 (2013), 213–221.
