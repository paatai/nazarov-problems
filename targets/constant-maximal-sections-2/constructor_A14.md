Curated by Paata Ivanisvili

# N110: a local relation for all adjoint representations; the ball is locally unique among the $SU(4)$-invariant bodies in $\mathbb R^{15}$

Problem id: N110. Constructor A, fourteenth file, Wednesday 30 December 2026, 3:20 AM PT. Self-contained except for (1.3) of `constructor_A5.md` ([A5]) and standard facts.

**Status: PARTIAL for N110.** Corollary 50 of `constructor_A13.md` leaves open the polar groups all of whose factors have Weyl groups of type $A_r$ ($r\ge3$), $D_{2j+1}$ or $E_6$. Here the first case of rank three is treated: $SU(4)$ acting on the traceless Hermitian $4\times4$ matrices, $d=15$ (type $A_3$, multiplicity $2$), near the ball and without any smoothness.
The main tool is a relation for $P_K-A_K$ that is *local* at the root directions; it is true for the adjoint representation of every compact simple group.

## 0. Claims

$P_K(u)$ is the volume of the projection of $K\subset\mathbb R^d$ to $u^\perp$, $A(u,t)=\operatorname{vol}_{d-1}(K\cap\{\langle x,u\rangle=t\})$, $A_K(u)=A(u,0)$, $M_K(u)=\max_tA(u,t)$, $C_u=S^{d-1}\cap u^\perp$, $V_\varphi(u)=\int_{C_u}(\partial_u\varphi)^2-\frac1{|C_u|}(\int_{C_u}\partial_u\varphi)^2$, $\partial_u\varphi=\langle\nabla\varphi,u\rangle$.

> **Proposition 51.** Let $G$ be a compact connected simple Lie group with Lie algebra $\mathfrak g$ and an $\operatorname{Ad}$-invariant scalar product, $\mathfrak t$ a maximal abelian subalgebra, $W$ the Weyl group, $\pi(u)=\prod_{\alpha>0}\alpha(u)$, and $f^{(u)}(x)=\int_G|\langle x,gu\rangle|\,dg$ ($gu=\operatorname{Ad}(g)u$). There is $c>0$ with
> $$\pi(\partial_u)\big[\pi(u)f^{(u)}(x)\big]=c\sum_{w\in W}|\langle x,wu\rangle|\qquad(x,u\in\mathfrak t).$$
> If $q\in\mathfrak t$ is proportional to a root, then the right side is, at $u=q$, a function $\mathsf F(x)$ that is linear on every closed Weyl chamber.

> **Theorem 52.** Let $G=SU(4)$ act by conjugation on the space $E\cong\mathbb R^{15}$ of traceless Hermitian $4\times4$ matrices, $\langle x,y\rangle=\operatorname{tr}xy$.
> (a) An odd $G$-invariant Lipschitz function $\varphi$ on $S^{14}$ for which $V_\varphi$ is constant almost everywhere is $0$.
> (b) There is $\varepsilon>0$ such that every $G$-invariant convex body $K\subset E$ with $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$, $B$ the unit ball, and with $P_K$ and $M_K$ constant, is a ball.

(In (a) there are no invariant linear functions $\ne0$. Compare Theorem 33 of `constructor_A7.md`: without the symmetry there are many Lipschitz solutions.)

**Ledger.** Proposition 51 [proved, from Harish-Chandra's formula]. Theorem 52 [proved; *computer-assisted*: exact algebra for the coefficients of one relation and for closed forms, `code_A/su4_relation.py`; interval arithmetic for one convexity inequality and two integrals over a triangle, `code_A/su4_cert.py`, running time below one minute]. From the literature: a convex body with $M_K\equiv P_K\equiv$ const is a ball; mapping properties of the Funk transform.

**The idea.** For $SU(3)$ (`maximal-sections-cartan`, `constructor_A3.md`) the function that is linear on the chambers is the cosine transform of a distribution supported on the orbit of $q$, $-q\in Gq$, where the largest section is central. For higher rank this is true for exactly one function, $\sum_{\alpha>0}|\alpha(x)|=2\langle x,\rho\rangle$, and Proposition 51 gives the distribution. The relation expresses $g=c_2-c_1$ by the Taylor coefficients of $M_K-A_K$ at $q$ up to the order $4$. Near the ball these are products of two linear functionals of the body, and the Cauchy–Schwarz inequality gives $g\le\Theta g$ with $\Theta<1$.

## 1. Proof of Proposition 51

Harish-Chandra's formula: $\int_Ge^{\langle x,gu\rangle}dg=c\sum_w\det(w)\,\frac{e^{\langle x,wu\rangle}}{\pi(x)\pi(u)}$ for complex regular $x,u$. Let $k$ be the number of positive roots. By superposition of exponentials (and because $\sum_w\det(w)\langle x,wu\rangle^j=0$ for $j<k$) for every function $\psi$ on $\mathbb R$ of at most polynomial growth and every $\Psi$ with $\Psi^{(k)}=\psi$
$$\int_G\psi(\langle x,gu\rangle)dg=\frac c{\pi(x)\pi(u)}\sum_w\det(w)\,\Psi(\langle x,wu\rangle).\tag{1.1}$$
For $\psi(y)=|y|$ we take $\Psi(y)=\frac{|y|\,y^k}{(k+1)!}$, a function of class $C^k$. $\pi(\partial_u)$ is a homogeneous operator of order $k$, so $\pi(\partial_u)\Psi(\langle x,wu\rangle)=\pi(w^{-1}x)\,|\langle x,wu\rangle|=\det(w)\pi(x)|\langle x,wu\rangle|$. This gives the formula for regular $x$, and by continuity for all $x$. If $q$ is proportional to a root $\alpha$, every $wq$ is proportional to a root, and $\langle x,wq\rangle$ does not change its sign in a chamber. $\square$

**The relation for functions.** Let $S$ be the unit sphere of $\mathfrak g$, $d=\dim\mathfrak g$, $\sigma$ the normalized measure of $S$, $\hat c_j$ the eigenvalues of the cosine transform $w\mapsto\int_S|\langle\cdot,u\rangle|w(u)d\sigma(u)$. For an invariant function $w$ on $S$ let $\tilde w(u)=|u|w(u/|u|)$ on $\mathfrak t$, and $\ell(w)=\pi(\partial_u)[\pi\tilde w](q)$, whenever this makes sense. If $w$ is a spherical harmonic of even degree $j$, then $\hat c_j\tilde w(u)=\int_Sf^{(u)}(x)w(x)d\sigma(x)$, so
$$\hat c_j\,\ell(w)=\int_S\mathsf F\,w\,d\sigma .\tag{1.2}$$
For $0<\varrho<1$ let $\chi_\varrho=\sum_{j\text{ even}}\varrho^j\hat c_j^{-1}\mathsf F_j$, $\mathsf F_j$ the harmonic components of $\mathsf F|_S$, an even smooth invariant function with the cosine transform $\mathsf F_\varrho$ = Poisson integral of $\mathsf F$. By (1.2), if $P_\varrho w$ is the Poisson integral of the even invariant function $w$,
$$\int_S\chi_\varrho w\,d\sigma=\ell(P_\varrho w).\tag{1.3}$$

**Lemma 53.** *(a) For every invariant convex body $K$: $\int_S\chi_\varrho(P_K-A_K)d\sigma\to0$ for $\varrho\to1$. (b) For every invariant Lipschitz function $\varphi$ on $S$ and $D_\varphi(u)=\frac12\int_{C_u}(\partial_u\varphi)^2$: $\int_S\chi_\varrho D_\varphi d\sigma\to0$.*

*Proof.* $\mathsf F$ is a multiple of $\sum_{\alpha>0}|\alpha(x)|$ on $\mathfrak t$. As a function on $\mathfrak g$ it is convex, even, homogeneous of degree $1$, and smooth outside the set $\mathcal S$ of singular elements, a union of finitely many submanifolds of codimension $\ge3$, with $|\nabla^2\mathsf F|\le C/\operatorname{dist}(x,\mathcal S)$ on $S$; the same bounds hold for $\mathsf F_\varrho$, uniformly in $\varrho$, and $\mathsf F_\varrho\to\mathsf F$ with two derivatives outside $\mathcal S$.
(a) By [A5, (1.3)] (with $E=\mathbb R^d$) the integral is $\frac12\int_{\partial K}[\tilde{\mathsf F}_\varrho(N)-\langle\nabla\tilde{\mathsf F}_\varrho(x),N\rangle]d\mathcal H^{d-1}$. At a regular boundary point $x\in\mathfrak t$ the normal $N$ commutes with $x$ and is in the same closed chamber (because $\langle x,N\rangle=\max_g\langle gx,N\rangle$); so $\mathsf F(N)-\langle\nabla\mathsf F(x),N\rangle=0$. The integrand is bounded, and we use dominated convergence.
(b) By Fubini's theorem the integral is a constant times $\int_S\big(\nabla^2\mathsf F_\varrho+\mathsf F_\varrho\,\mathsf g\big)(\nabla\varphi,\nabla\varphi)d\sigma$. At a regular point $x\in\mathfrak t$ $\nabla\varphi(x)\in\mathfrak t$, and $\nabla^2\mathsf F+\mathsf F\mathsf g$ vanishes on $\mathfrak t\cap x^\perp$, because $\mathsf F$ is linear on the chamber. The integrand is at most $C/\operatorname{dist}(x,\mathcal S)$, which is integrable. $\square$

## 2. $SU(4)$: the relation and the kernels

$\mathfrak t$ = real diagonal matrices of trace $0$, $\langle x,y\rangle=\sum x_iy_i$, $\pi(x)=\prod_{i<j}(x_i-x_j)$, $k=6$, $c=12$ in (1.1). $q=\frac1{\sqrt2}(1,0,0,-1)$. The gaps of a point $x$ of the closed chamber $\mathfrak t^+$ are $a=x_1-x_2$, $b=x_2-x_3$, $c=x_3-x_4\ge0$ (no confusion with the constants $c$ will arise). Near the ray of $q$ we write $u=\varrho\,(1,0,0,-1)+s\,(1,-1,-1,1)+y\,(0,1,-1,0)$ and
$$S=\frac s{|u|},\qquad Y=\frac y{|u|},\qquad|u|^2=2\varrho^2+4s^2+2y^2 .$$

**A slice.** The orbit $Gq$ has dimension $10$ in $S^{14}$. The points $u$ as above with $y(0,1,-1,0)$ replaced by an arbitrary traceless Hermitian matrix $\mathsf Y$ in the middle $2\times2$ block, and $|u|=1$, form a $4$-dimensional slice through $q$; $\sqrt2|y|$ is the norm of $\mathsf Y\in\mathbb R^3$. So an invariant function in $H^t(S^{14})$, $t>6$, is near $q$ a function of class $C^4$ of $(s,\mathsf Y)\in\mathbb R^4$, rotation invariant in $\mathsf Y$.
The matrix with $(\varrho,s,y)$ replaced by $(\varrho,-s,y)$ is conjugate to $-u$. So for even invariant functions $w$ we have a Taylor expansion $w=w_{00}+w_{20}S^2+w_{02}Y^2+w_{40}S^4+w_{22}S^2Y^2+w_{04}Y^4+o(|S|^4+|Y|^4)$, and an odd invariant function has an expansion $w_{10}S+w_{30}S^3+w_{12}SY^2+o(4)$; in particular it vanishes at $q$.

**The coefficients.** $\pi(u)=4\varrho y[(\varrho+2s)^2-y^2][(\varrho-2s)^2-y^2]$, $\pi(\partial_u)=\frac1{16}\partial_\varrho\partial_y[(\partial_\varrho+\partial_s)^2-\partial_y^2][(\partial_\varrho-\partial_s)^2-\partial_y^2]$, and a computation with polynomials (`su4_relation.py`) gives, for smooth even invariant $w$, $\ell(w)=c'\ell_0(w)$, $c'>0$,
$$\ell_0(w)=\tfrac{1425}2w_{00}-51w_{20}-57w_{02}+3w_{40}-3w_{22}+15w_{04}.\tag{2.1}$$
(Check in exact rational arithmetic: for the functions $u\mapsto f^{(u)}(N)-\langle\nabla f^{(u)}(x),N\rangle$ with random rational $x,N$ in one chamber $\ell_0=0$, as it must be by Proposition 51.) $\ell_0$ is continuous on the even invariant functions in $H^t(S^{14})$, $t>6$, and $P_\varrho w\to w$ in $H^t$. So (1.3) and Lemma 53 give: *if $w=P_K-A_K$ or $w=D_\varphi$ is in $H^t(S^{14})$ for some $t>6$, then*
$$\ell_0(w)=0 .\tag{2.2}$$

**The kernels.** From (1.1), in terms of the gaps, with $s_0=a+b+c$ (exact algebra; $f=f^{(q)}$):
$$60\sqrt2\,f=\frac1{s_0}\Big(15a^2+25ab+20ac+20b^2+25bc+15c^2-\frac{2b^4}{(a+b)(b+c)}\Big).\tag{2.3}$$
Let $G^{(u)}(x)=\int_G\operatorname{sgn}\langle x,gu\rangle dg$, homogeneous of degree $0$ in $u$ and in $x$, $G^{(q)}=0$. For regular $x$ it is, for $u$ near $q$, real-analytic, with the expansion $G^{(u)}=G_1S+G_3S^3+G_2SY^2+\dots$, and
$$\frac{G_1}{\sqrt2}=-\frac{(a-c)(ab+ac+bc)}{(a+b)(b+c)s_0},\qquad\frac{G_B}{\sqrt2}=-\frac{3(a-c)(15ab-ac+32b^2+15bc)}{(a+b)(b+c)s_0},\quad G_B:=51G_1-6G_3+6G_2 .\tag{2.4}$$

**Lemma 54** (`su4_cert.py`, interval arithmetic). *(a) For $x\in\mathfrak t^+$, $|x|=1$, $\nu\in\mathfrak t$, $\nu\perp x$, in the interior of the chamber: $\nabla^2f(x)(\nu,\nu)\ge0.15\,|\nu|^2$. (b) $\int_{S}|\nabla G_1|^2d\sigma\le2.9$, $\int_S|\nabla G_B|^2d\sigma\le15000$.*

*Proof.* The program covers the triangle $a+b+c=1$ by boxes. (a) $\nabla^2f$ and the form $|x|^2|\nu|^2-\langle x,\nu\rangle^2$ annihilate $x$; so it is enough to test a $2\times2$ matrix, for two of the three gap directions. With $u'=\frac b{a+b}$, $v'=\frac b{b+c}\in[0,1]$ the second derivatives of (2.3) are polynomials in $a,b,c,u',v'$; there are no singularities at the corners. The boxes that are not verified are subdivided; after three subdivisions all are verified. (The true minimum seems to be $\frac16$, attained at $q$.)
(b) By Weyl's formula $\int_SF\,d\sigma=\int F\pi^2|x|^{-13}/\int\pi^2|x|^{-15}$ over the triangle, for invariant $F$ of degree $-2$; $|\nabla h|^2=2(h_a^2+h_b^2+h_c^2-h_ah_b-h_bh_c)$ for a function $h$ of the gaps, and $\pi=abc(a+b)(b+c)s_0$ cancels the poles. (The values are about $2.68$ and $1.40\cdot10^4$.) $\square$

## 3. Proof of Theorem 52 (a)

Let $\varphi$ be as in (a), $D=D_\varphi$, $m(u)=\int_{C_u}\partial_u\varphi$, $|C|=|C_u|=|S^{13}|$; so $V_\varphi=2D-\frac{m^2}{|C|}$. $D$ is the Funk transform type integral $\int_{C_u}T(u,u)$ of the bounded tensor $T=\frac12\nabla\varphi\otimes\nabla\varphi$, so $D\in H^{13/2}(S^{14})$. The map $\varphi\mapsto m$ is of order $1-\frac{13}2$, so $m\in H^{13/2}$, and so is $m^2$. By (2.2) $\ell_0(D)=0$. $m$ is odd and invariant; let $m=m_1S+m_3S^3+m_2SY^2+o(4)$. As $D=\frac12V_\varphi+\frac{m^2}{2|C|}$ with $V_\varphi=2g$ constant, $D_{00}=g$ and
$$\tfrac{1425}2\,g=\frac1{2|C|}\big(51m_1^2-6m_1m_3+6m_1m_2\big)=\frac1{2|C|}\,m_1m_B,\qquad m_B:=51m_1-6m_3+6m_2 .\tag{3.1}$$

*$m_1$ and $m_B$.* We claim
$$m_1=\tfrac{|S^{14}|}2\int_S\langle\nabla G_1,\nabla\varphi\rangle d\sigma,\qquad m_B=\tfrac{|S^{14}|}2\int_S\langle\nabla G_B,\nabla\varphi\rangle d\sigma .\tag{3.2}$$
By Fubini's theorem and invariance $m(u)=\frac{|S^{14}|}2\int_S\langle\nabla_xG^{(u)},\nabla\varphi\rangle d\sigma$ for $|u|=1$, because $\nabla_xG^{(u)}(x)=2\int_G\delta(\langle x,gu\rangle)\,gu\,dg$. If $\varphi$ vanishes near the set $\mathcal S$ of singular elements, only $x$ with gaps bounded from below contribute; there $G^{(u)}$ is analytic in $u$ near $q$, uniformly, and (3.2) follows by comparison of coefficients. Such functions are dense in the invariant part of $H^1(S^{14})$, because $\mathcal S$ has codimension $3$; and both sides of (3.2) are continuous on $H^1$, the left sides because $\varphi\mapsto m$ maps $H^1$ to $H^{13/2}$, the right sides by Lemma 54 (b).

*Conclusion.* At a regular point $\nabla\varphi\in\mathfrak t$. As in the proof of Lemma 53 (b), with $\nabla^2f+f\mathsf g$ on $x^\perp$ (the tangential part of the Hessian of the homogeneous function $f$),
$$g=D(q)=\frac{|S^{14}|}4\int_S\nabla^2f(\nabla\varphi,\nabla\varphi)\,d\sigma\ \ge\ \frac{0.15}4|S^{14}|\int_S|\nabla\varphi|^2d\sigma .\tag{3.3}$$
By (3.1), (3.2), the Cauchy–Schwarz inequality and Lemma 54
$$\tfrac{1425}2\,g\le\frac{|S^{14}|^2}{8|C|}\sqrt{2.9\cdot15000}\int_S|\nabla\varphi|^2d\sigma\le\frac{|S^{14}|}{|S^{13}|}\cdot\frac{208.6}{2\cdot0.15}\,g .$$
$\frac{|S^{14}|}{|S^{13}|}=\frac{\sqrt\pi\,\Gamma(7)}{\Gamma(15/2)}<0.683$, so $712.5\,g\le475\,g$. Hence $g=0$, $\nabla\varphi=0$ almost everywhere by (3.3), and $\varphi=0$. $\square$

(With the exact integrals and $(\nabla^2f)^{-1}$ in place of $\frac1{0.15}$ the quotient is $0.4387$ [numerical]; for $SU(3)$ it is $\frac49$.)

## 4. Proof of Theorem 52 (b)

Let $K_i$ be $G$-invariant convex bodies with $P_{K_i},M_{K_i}$ constant, $c_2-c_1=g_i$, converging to $B$ in the Hausdorff metric. We show that $g_i=0$ for large $i$; then $P_{K_i}\equiv M_{K_i}$, and $K_i$ is a ball. We drop the index $i$; $o(1)$ refers to $i\to\infty$. Let $\rho$ be the radial function of $K$. $\rho\to1$ uniformly, and by convexity $\sup|\nabla\rho|\to0$.

*Regularity.* $A_K$ is a constant times the Funk transform of $\rho^{14}$, a Lipschitz function; so $A_K\in H^{15/2}(S^{14})$, and by (2.2)
$$0=\ell_0(P_K-A_K)=\ell_0(g+N),\quad\text{that is,}\quad\tfrac{1425}2\,g=51N_{20}+57N_{02}-3N_{40}+3N_{22}-15N_{04},\tag{4.1}$$
where $N=M_K-A_K=P_K-A_K-g$ and $N_{00}=N(q)=0$ (as $-q\in Gq$, the function $A(q,\cdot)$ is even, and by the Brunn–Minkowski theorem its maximum is at $0$).
$A(u,t)$ is the Radon transform of $1_K$. The functions $1_K$ are bounded in $H^{\alpha}(\mathbb R^{15})$ for every $\alpha<\frac12$ and converge to $1_B$ in $L^2$, hence in $H^\alpha$. So $A(u,t)$ converges to the function of the ball, $A^B(t)=\kappa_{14}(1-t^2)^7$, in $H^{\alpha+7}$ near $(Gq,0)$, and with the slice of Section 2 (now of dimension $5$, with $t$) in $C^4$ near $(q,0)$, because $\alpha+7-\frac52>4$ for $\alpha$ near $\frac12$.

*The Taylor polynomial of $N$.* Let $\theta(u)=A_t(u,0)$. As $A(-u,t)=A(u,-t)$, $\theta$ is odd and invariant, $\theta=\theta_1S+\theta_3S^3+\theta_2SY^2+o(3)$. Near $q$ $A_{tt}<0$, so for $u$ near $q$ and $K$ near $B$ the maximum of $A(u,\cdot)$ is at the only zero $t(u)=O(|\theta(u)|)$ of $A_t(u,\cdot)$ near $0$. In the expansion of $A(u,t)-A(u,0)$ up to the order $4$ in $(S,\mathsf Y,t)$ the coefficients are $o(1)$, except those of $t^2$ and $t^4$, which converge to $-\frac{|C|}2$ and to $21\kappa_{14}$ ($|C|=|S^{13}|=14\kappa_{14}$).
So $t(u)=\frac{\theta_1}{|C|}(1+o(1))S+O(3)$, and with $\lambda:=|A_{tt}(q,0)|=|C|(1+o(1))$
$$N_{20}=\frac{\theta_1^2}{2\lambda},\quad N_{02}=N_{04}=0,\quad N_{40}=\frac{\theta_1\theta_3}\lambda+o(1)\theta_1^2,\quad N_{22}=\frac{\theta_1\theta_2}\lambda+o(1)\theta_1^2 ,\tag{4.2}$$
because all other contributions to $N_{40},N_{22}$ contain $t(u)$ at least twice, and a coefficient that is $o(1)$, or $t(u)^4=O(\theta_1^4)S^4+\dots$, $\theta_1\to0$. With (4.1): $\frac{1425}2\,g=\frac1{2\lambda}\theta_1\theta_B+o(1)\theta_1^2$, $\theta_B=51\theta_1-6\theta_3+6\theta_2$.

*$\theta$ as a linear functional.* In polar coordinates $\theta(u)=-\int_K\delta'(\langle x,u\rangle)dx=-\int_{S^{14}}\delta'(\langle\theta',u\rangle)h(\theta')d\theta'=\int_{C_u}\partial_uh$ with the Lipschitz function $h=\frac{\rho^{13}}{13}$. So $\theta$ is the function $m$ of Section 3 for $\varphi=h$ (only the odd part of $h$ matters), and (3.2) gives $\theta_1,\theta_B$ with $\nabla h=\rho^{12}\nabla\rho$. Hence
$$\theta_1\theta_B\le(1+o(1))\frac{|S^{14}|^2}4\sqrt{2.9\cdot15000}\int_S|\nabla\rho|^2d\sigma,\qquad\theta_1^2\le C\int_S|\nabla\rho|^2d\sigma .$$

*Lower bound of $g$.* $g=(P_K-A_K)(q)=\frac12\int_{\partial K}[f(\mathsf N)-\langle\nabla f(x),\mathsf N\rangle]d\mathcal H^{14}$, $\mathsf N$ the outer normal (this is [A5, (1.3)] for the orbit measure of $q$). At the point $x=\rho\theta'$, $\theta'\in\mathfrak t^+$ regular, $\mathsf N\in\mathfrak t^+$ and $\mathsf N=\frac{\rho\theta'-\nabla\rho}{(\rho^2+|\nabla\rho|^2)^{1/2}}$, $d\mathcal H^{14}=\rho^{13}(\rho^2+|\nabla\rho|^2)^{1/2}d\theta'$. The segment from $\rho\theta'$ to $\rho\theta'-\nabla\rho$ is in the closed chamber; by homogeneity, Taylor's formula and Lemma 54 (a) along this segment (whose points $z$ satisfy $|z|\to1$, $\langle z,\nabla\rho\rangle=o(|\nabla\rho|)$)
$$f(\rho\theta'-\nabla\rho)-\langle\nabla f(\theta'),\rho\theta'-\nabla\rho\rangle\ge\tfrac12(0.15-o(1))|\nabla\rho|^2 .$$
So $g\ge\frac{0.15-o(1)}4|S^{14}|\int_S|\nabla\rho|^2d\sigma$.

Together, as in Section 3: $712.5\,g\le(475+o(1))\,g$. So $g=0$ for large $i$. $\square$

## 5. Remarks

1. *Other groups.* For $SU(n)$ the relation of Proposition 51 involves the Taylor coefficients of $M_K-A_K$ at $q$ up to the order $2n-4$. For $n\ge5$ we have not computed the constants. For the adjoint representations of type $D_{2j+1}$, $E_6$ the function $m$ vanishes at $q$ at least to the third order.
2. *Bodies far from the ball.* For $SU(4)$ everything can be written as an integral over $\partial K$ of explicit rational functions of the gaps (`log_A.md`, item 58), but the inequality between the integrands is false near the corners of the chamber, so a further idea is needed.
3. Theorem 52 (b) holds also for bodies in $\mathbb R^d=E\oplus F$, $E\cong\mathbb R^{15}$, that are $SU(4)$-invariant and close to a ball of $\mathbb R^d$; we have not written the details (small slices).

## 6. Steps that an auditor should attack

(1) (1.1) for $\psi=|\cdot|$ and the use of $\Psi\in C^k$. (2) Lemma 53: the bound for $\nabla^2\mathsf F_\varrho$; that $\mathsf F$ has no singular part of its second derivatives on $\mathcal S$. (3) The slice, the parity in $s$, and the coefficients (2.1). (4) (3.2): density of the functions that vanish near $\mathcal S$ and continuity in $H^1$. (5) `su4_cert.py`. (6) Section 4: convergence of $A(u,t)$ in $C^4$; (4.2); the formula for $\theta$.

## 7. Proposed sentence for the sheet

> The first polar group of rank three with $-1\notin W$: for $SU(4)$ acting on the traceless Hermitian $4\times4$ matrices ($d=15$) the ball is locally unique, in the Hausdorff metric and without smoothness, among the invariant convex bodies with constant $P_K$ and $M_K$, and an invariant odd Lipschitz function with constant $V_\varphi$ is $0$ (computer-assisted). The tool is a relation for $P_K-A_K$ at the root directions, valid for the adjoint representation of every compact simple group: $\pi(\partial_u)[\pi(u)|u|(P_K-A_K)(u/|u|)]=0$ if $u$ is a root direction.
