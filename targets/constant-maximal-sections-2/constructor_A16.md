Curated by Paata Ivanisvili

# N110: $SU(4)$-invariant bodies, without closeness to the ball

Problem id: N110. Constructor A, sixteenth file, Wednesday 30 December 2026, 8:30 AM PT. It continues `constructor_A14.md` ([A14]) and `constructor_A15.md` ([A15]) and uses (1.3) of `constructor_A5.md` ([A5]).

**Status: PARTIAL for N110.** For the group $SU(4)$ (type $A_3$, multiplicity $2$) the result of [A14], [A15] near the ball is replaced by a theorem for all bodies. It is the first group of rank three with $-1\notin W$ for which this is known.

## 0. Claims

Notation as in [A14]: $E\cong\mathbb R^{15}$ is the space of traceless Hermitian $4\times4$ matrices, $\langle x,y\rangle=\operatorname{tr}xy$, $G=SU(4)$ acts by conjugation, $\mathbb R^d=E\oplus F$ is an orthogonal sum, $k=\dim F\ge0$, and $G$ acts trivially on $F$. $P_K$, $A_K(u,t)$, $M_K$ are the volume of the projection to $u^\perp$, of the section with $\{\langle x,u\rangle=t\}$, and of the largest section orthogonal to $u$.

> **Theorem 58.** Let $K\subset\mathbb R^d$ be a $G$-invariant convex body for which $P_K$ and $M_K$ are constant. Then $K$ is a ball.

> **Corollary 62.** In Corollary 50 of `constructor_A13.md` the type $A_3$ with multiplicity $2$ can be removed from the list of exceptions: a convex body $K\subset\mathbb R^d$ with constant $P_K$ and $M_K$ that is invariant under a non-trivial compact connected group acting polarly on a subspace $E$ and trivially on $E^\perp$ is a ball, except possibly if every irreducible factor is of type $A_3$ with multiplicity $1$ or $4$, $A_r$ ($r\ge4$), $D_{2j+1}$ ($j\ge2$), or $E_6$.

**Ledger.** Theorem 58 [proved; *computer-assisted*: exact rational arithmetic only: `code_A/su4_global_check.py` (one identity between rational functions), `code_A/su4_global_cert.py` with the certificate `su4_global_cert.json` (two polynomial inequalities on an orthant), and `code_A/su4_relation.py` of [A14]]. The interval computations of [A14] are not used. From the literature: a convex body with $M_K\equiv P_K\equiv$ const is a ball.

**The idea.** The relation of Proposition 51 determines $g=c_2-c_1$ by the Taylor coefficients of $P_K-A_K$ at the root direction $q$ up to the order $4$. If one replaces the central hyperplanes by hyperplanes through a suitable point $p$ (which depends on $K$), they agree with the largest sections up to the third order, so the areas agree up to the order $6$, and the relation becomes an *exact* identity $J=0$, where $J$ is an integral over $\partial K$ that depends on $p$ only through one number $\tau$. A null Lagrangian (integration by parts of a part of the integrand) makes the integrand of $J$ pointwise positive for $\tau\ne0$.

## 1. Notation in the Weyl chamber

$\mathfrak t$, $\mathfrak t^+$, $\pi$ and the gaps $a,b,c$ of $x\in\mathfrak t^+$ are as in [A14, Section 2]; $\alpha,\beta,\gamma\ge0$ are the gaps of $N\in\mathfrak t^+$. For a function $\varphi$ of the gaps $d_N\varphi=\alpha\varphi_a+\beta\varphi_b+\gamma\varphi_c=\langle\nabla\varphi(x),N\rangle$. Let
$$D=(a+b)(b+c)(a+b+c),\quad\pi=abc\,D,\quad P=(15a^2+25ab+20ac+20b^2+25bc+15c^2)(a+b)(b+c)-2b^4,\quad\mathsf F=\frac PD .$$
By [A14, (2.3)] $\mathsf F=60\sqrt2\,f$, $f(x)=\int_G|\langle x,gq\rangle|dg$; it is convex, homogeneous of degree $1$, and continuous on $\mathfrak t^+$. Further $4\langle x,N\rangle=3a\alpha+4b\beta+3c\gamma+2(a\beta+b\alpha)+(a\gamma+c\alpha)+2(b\gamma+c\beta)$, and the Laplacian of $\mathfrak t$ is $\Delta_{\mathfrak t}=2(\partial_a^2+\partial_b^2+\partial_c^2)-2\partial_a\partial_b-2\partial_b\partial_c$.
As the multiplicities are $2$ and $\pi$ is harmonic, for an invariant function $\varphi$ on $E$, smooth at the regular points,
$$\Delta_E\varphi=\pi^{-1}\Delta_{\mathfrak t}(\pi\varphi),\qquad\int_E\varphi\,dx=\omega\int_{\mathfrak t^+}\varphi\,\pi^2dx' .\tag{1.1}$$
For $\tau\in\mathbb R$ let
$$\Psi_\tau=\frac1D\Big(24\tau(a-c)(2ab+ac+2b^2+2bc)+12\tau^2(a^2+c^2+3ac+6b(a+b+c))+12\tau^3(a-c)+3\tau^4\Big).$$
All functions $\varphi$ below have the property that $\pi\varphi$ is a polynomial; then $(\Delta_E\varphi)^2\pi^2=(\Delta_{\mathfrak t}(\pi\varphi))^2$ is a polynomial, so $\Delta_E\varphi\in L^2_{\rm loc}(E)$.

Points near $q$ on the slice are $u=\varrho(1,0,0,-1)+s(1,-1,-1,1)+y(0,1,-1,0)$, $|u|=1$, with $y(0,1,-1,0)$ replaced by a traceless Hermitian block $\mathsf Y\in\mathbb R^3$; $\xi=(s,\mathsf Y)\in\mathbb R^4$. $\ell_0$ is the functional [A14, (2.1)] of the Taylor coefficients up to the order $4$ in $\xi$; $\ell_0(1)=\frac{1425}2$.

## 2. The identity

For $y\in F$ let $K_y=\{x\in E:(x,y)\in K\}$ (for $F=0$: $K_0=K$, and $\int_Fdy$ is omitted). For almost all $y$ it is empty or a $G$-invariant convex body with $0$ in its interior. $\mathsf N$ denotes the outer unit normal.

**Lemma 59.** *Let $K$ be as in Theorem 58, $P_K\equiv c_2$, $M_K\equiv c_1$, $g=c_2-c_1$. There is $\tau\in\mathbb R$ with*
$$\frac{95}{16}\,\mathcal A=\int_F\int_{K_y}\Delta_E\Psi_\tau\,dx\,dy,\qquad\mathcal A:=\int_F\int_{\partial K_y}\big[\mathsf F(\mathsf N)-d_{\mathsf N}\mathsf F(x)\big]d\mathcal H^{14}dy=120\sqrt2\,g .\tag{2.1}$$
*(At almost every boundary point we conjugate $x$ into $\mathfrak t^+$; then $\mathsf N\in\mathfrak t^+$, see [A14, proof of Lemma 53].)*

*Proof.* *Step 1.* For a bounded $G$-invariant function $h$ on $E$ with support in a ball $B_R$ let $A_h(u,t)=\int_{\langle x,u\rangle=t}h$. The Radon transform in $\mathbb R^{15}$ is continuous from $L^2(B_R)$ to $H^7(S^{14}\times\mathbb R)$; near $(q,0)$ the invariant function $A_h$ depends only on $(\xi,t)\in\mathbb R^5$, and $7-\frac52>4$. So $A_h$ is of class $C^4$ in $(\xi,t)$ near $0$, with a norm $\le C_R\|h\|_{L^2}$. For $u\in S(E)$ we have $A_K(u,t)=A_{h_K}(u,t)$ with $h_K(x)=\operatorname{vol}_k\{y:(x,y)\in K\}$.

*Step 2.* Let $f^{(u)}_t(x)=\int_G|\langle x,gu\rangle-t|\,dg$, $|u|=1$. As $\Delta_E|\langle x,u\rangle-t|=2\delta(\langle x,u\rangle-t)$, $A_h(u,t)=\frac12\int_Eh\,\Delta_Ef^{(u)}_t\,dx$ for invariant $h$. Let the support of $h$ be a compact set of regular elements. There $\langle x,wq\rangle\ne0$ for all $w\in W$, and by [A14, (1.1)] $f_t^{(u)}(x)$ is analytic in $(\xi,t)$ near $0$, uniformly for $x\in\operatorname{supp}h$. So the Taylor coefficients can be taken under the integral. They give
$$\partial_t^2A_h(q,0)=-12\sqrt2\int_E\frac hD\,dx,\qquad\ell_0\big(A_h(u,0)-A_h(u,\tau s)\big)=\frac1{\sqrt2}\int_Eh\,\Delta_E\Psi_\tau\,dx .\tag{2.2}$$
For the first: the coefficient of $t^2$ in $f_t^{(q)}$ is $\frac{m_0}{\sqrt2D}$, $m_0=2b^2+3(ab+bc+ca)$, and $\Delta_E\frac{m_0}D=-\frac{24}D$, because $\Delta_{\mathfrak t}(abc\,m_0)=-24abc$. For the second: $\ell_0\big(u\mapsto f_0^{(u)}(x)-f^{(u)}_{\tau s}(x)\big)=\sqrt2\,\Psi_\tau(x)$, an identity between rational functions of $a,b,c,\tau$ (`code_A/su4_global_check.py`: $\pi$ times each side is a homogeneous polynomial of degree $7$ in $(a,b,c,\tau)$, of degree $\le4$ in $\tau$, so with $c=1$ it is sufficient to compare the values on a grid of $8\times8\times5$ points, which is done in rational arithmetic; the same program checks $m_0$).
Both sides of (2.2) are continuous in $h$ with respect to the norm of $L^2(B_R)$ (Step 1; $\frac1D,\Delta_E\Psi_\tau\in L^2(B_R)$), and the functions $h$ with compact support in the regular set are dense in the invariant functions. So (2.2) holds for all $h$ as in Step 1, in particular for $h_K$.

*Step 3.* As $-q\in Gq$, $A_K(q,\cdot)$ is even, by the Brunn–Minkowski theorem it is non-increasing in $|t|$, and by (2.2) $\partial_t^2A_K(q,0)<0$. So $0$ is its only maximum point (a power of $A_K(q,\cdot)$ is concave). Hence for $u\in S(E)$ near $q$ all maximum points of $A_K(u,\cdot)$ are near $0$, and there $\partial_tA_K(u,t)=0$ has exactly one solution $t(u)$, a function of class $C^3$ of $\xi$. It is odd and invariant. The point with coordinates $(\varrho,-s,y)$ is conjugate to $-u$; so $t$ is odd in $s$ and rotation invariant in $\mathsf Y$, and $t(u)=\tau s+O(|\xi|^3)$ with some $\tau\in\mathbb R$.
As $A_K(u,t(u))=c_1$ and $\partial_tA_K(u,t(u))=0$, $A_K(u,\tau s)=c_1+O(|t(u)-\tau s|^2)=c_1+O(|\xi|^6)$, and
$$\ell_0\big(P_K(u)-A_K(u,\tau s)\big)=\ell_0(g)=\tfrac{1425}2\,g .\tag{2.3}$$

*Step 4.* $\ell_0(P_K-A_K(\cdot,0))=0$ on $S(E)$. For $F=0$ this is [A14, (2.2)]. Here is a short proof for all $F$. By Proposition 51 of [A14] $\ell_0\big(u\mapsto f_0^{(u)}(x)\big)=24\sqrt2\,\mathsf F_0(x)$, $\mathsf F_0=3a+4b+3c$, a function that is linear on $\mathfrak t^+$ (this is also checked in `su4_global_check.py`). $\pi\mathsf F_0$ is a polynomial divisible by $abc$, so as in Step 2 (and by the divergence theorem, see the proof of Lemma 60) for $h=h_K$
$$\ell_0(A_K(\cdot,0))=\tfrac12\int_Eh_K\,24\sqrt2\,\Delta_E\mathsf F_0\,dx=12\sqrt2\int_F\int_{\partial K_y}d_{\mathsf N}\mathsf F_0\,d\mathcal H^{14}dy=12\sqrt2\int_{S^{14}}\mathsf F_0\,d\mu,$$
where $\mu=\int_FS_{K_y}dy$, $S_{K_y}$ the surface area measure of $K_y$; the last equation holds because $x$ and $\mathsf N$ are in the same chamber. On the other hand $c_2=P_K(u)=\frac12\int_{S^{14}}|\langle\nu,u\rangle|d\mu(\nu)$ for all $u\in S(E)$; so the even part of $\mu$ is a constant multiple of the surface measure (injectivity of the cosine transform). $\mathsf F_0$, extended by invariance, is even. So $\int\mathsf F_0d\mu$ depends only on $c_2$, and it is proportional to $c_2$. For the unit ball of $E$ in place of $K$ both sides $\ell_0(A(\cdot,0))$ and $\ell_0(P)$ are $\frac{1425}2\kappa_{14}$. So $\ell_0(A_K(\cdot,0))=\frac{1425}2c_2=\ell_0(P_K)$.
With (2.3) and (2.2): $\frac{1425}2g=\frac1{\sqrt2}\int_Eh_K\Delta_E\Psi_\tau dx=\frac1{\sqrt2}\int_F\int_{K_y}\Delta_E\Psi_\tau$. Finally $g=(P_K-A_K)(q)=\int_F(P_{K_y}-A_{K_y})(q)dy=\frac12\int_F\int_{\partial K_y}[f(\mathsf N)-\langle\nabla f(x),\mathsf N\rangle]=\frac{\mathcal A}{120\sqrt2}$ by [A5, (1.3)], and $\frac{1425}{240}=\frac{95}{16}$. $\square$

*Remark on the identity.* By [A14, (1.1)] $f_t^{(u)}(x)=\frac{12}{7!\,\pi(x)\pi(u)}\sum_w\det(w)\,\operatorname{sgn}\langle x,wq\rangle\,(\langle x,wu\rangle-t)^7$ for $(u,t)$ near $(q,0)$ and $x$ regular; the sum is divisible by $\pi(u)$. So $\pi(x)$ times a Taylor coefficient is a polynomial in $x$, and the degrees follow from the homogeneity. Another derivation: `log_A.md`, item 59, gives $\ell_0(f_0-f_{\tau s})$ as a multiple of $L_0-L_{\tau/2}$, $L_\kappa(x)=\sum_{i<j}(x_i-x_j)\prod_{k\ne i,j}(1-\frac\kappa{x_i-x_k})(1-\frac\kappa{x_j-x_k})$, and $24(L_0-L_{\tau/2})=\Psi_\tau$ is checked symbolically.

## 3. Integration by parts

Let $m_2=24m_0+2(a^2+c^2)$ and
$$\Psi_1=24\Big(\frac a{a+b}-\frac c{b+c}+\frac{a-c}{a+b+c}\Big),\quad\Phi_2=\frac{10a^2+10c^2-36ac+24b^2}D,\quad\Psi_3=\frac{12(a-c)}D,\quad\Psi_4=\frac3D .$$
Then $\Psi_\tau=\tau\Psi_1+\tau^2\big(\Phi_2+\frac{m_2}D\big)+\tau^3\Psi_3+\tau^4\Psi_4$. As $\Delta_{\mathfrak t}(abc\,m_2)=-528abc-12ac(a+c)-4(a^3+c^3)$,
$$H:=-\frac1{12}\Delta_E\frac{m_2}D=\frac1D\Big(44+\frac{a+c}b+\frac{a^3+c^3}{3abc}\Big).$$

**Lemma 60.** *For every $G$-invariant convex body $L\subset E$ with interior points and every $\tau$*
$$\frac{95}{16}\int_{\partial L}\big[\mathsf F(\mathsf N)-d_{\mathsf N}\mathsf F(x)\big]-\int_L\Delta_E\Psi_\tau=\int_{\partial L}I_\tau(x,\mathsf N)\,d\mathcal H^{14},$$
$$I_\tau(x,N)=\tfrac{95}{16}\big[\mathsf F(N)-d_N\mathsf F(x)\big]-d_N\big(\tau\Psi_1+\tau^2\Phi_2+\tau^3\Psi_3+\tau^4\Psi_4\big)(x)+\tau^2H(x)\langle x,N\rangle .$$

*Proof.* By (1.1) and its analogue for $\partial L$ all integrals are $\omega$ times integrals over $L\cap\mathfrak t^+\subset\mathbb R^3$ or $\partial L\cap\mathfrak t^+$ with the weight $\pi^2$. $L\cap\mathfrak t^+$ is a convex body in $\mathbb R^3$, its boundary consists of $\partial L\cap\mathfrak t^+$ and of parts of the walls. For $\varphi=\Psi_1,\Phi_2,\Psi_3,\Psi_4$ $\pi\varphi$ is a polynomial divisible by $abc$. So $X=\pi\nabla(\pi\varphi)-\pi\varphi\nabla\pi=\pi^2\nabla\varphi$ is a polynomial vector field that vanishes on the walls, and $\operatorname{div}X=\pi\Delta_{\mathfrak t}(\pi\varphi)=\pi^2\Delta_E\varphi$, because $\Delta_{\mathfrak t}\pi=0$. The divergence theorem gives $\int_L\Delta_E\varphi=\int_{\partial L}d_{\mathsf N}\varphi$.
$h=12\pi^2H=-\pi\Delta_{\mathfrak t}(abc\,m_2)$ is a homogeneous polynomial of degree $9$ on $\mathfrak t\cong\mathbb R^3$; so $\operatorname{div}\big(\frac h{12}x\big)=h$, and $\langle x,n\rangle=0$ on the walls. So $-\int_L\Delta_E\frac{m_2}D=\int_{\partial L}H\langle x,\mathsf N\rangle$. $\square$

## 4. The pointwise inequality

**Lemma 61.** *For $x$ in the interior of $\mathfrak t^+$, $N\in\mathfrak t^+\setminus\{0\}$ and $\tau\in\mathbb R$: $\ I_\tau(x,N)\ge\tau^2\,\frac{\langle x,N\rangle}{D(x)}$.*

*Proof.* Both sides are continuous in $N$; so let $\alpha,\beta,\gamma>0$. We write $I_\tau-\tau^2\langle x,N\rangle/D=c_0+c_1\tau+c_2\tau^2+c_3\tau^3+c_4\tau^4$. Here $D_N=d_ND>0$, $D(N)=(\alpha+\beta)(\beta+\gamma)(\alpha+\beta+\gamma)$, and
$$c_0=\tfrac{95}{16}\big[\mathsf F(N)-d_N\mathsf F(x)\big]\ge0,\quad c_1=-d_N\Psi_1=-\frac{24\,\mathcal K}{D^2},\quad c_3=-\frac{12\big[(\alpha-\gamma)D-(a-c)D_N\big]}{D^2},\quad c_4=\frac{3D_N}{D^2}>0,$$
($c_0\ge0$ because $\mathsf F$ is convex and homogeneous of degree $1$). With $S=c_2-\frac{c_3^2}{4c_4}$ the quartic is
$$\big(c_0+c_1\tau+S\tau^2\big)+c_4\tau^2\Big(\tau+\frac{c_3}{2c_4}\Big)^2 .$$
So it is $\ge0$ for all $\tau$ if $S\ge0$ and $4c_0S\ge c_1^2$. Let $\mathcal E=P(N)D^2-D(N)\,(d_NP\cdot D-P\,D_N)$ and let $\mathcal Y$ be the polynomial $96\,abc\,D_ND^2\,S$. Then $c_0=\frac{95}{16}\frac{\mathcal E}{D(N)D^2}$ and
$$4c_0S-c_1^2=\frac{\mathcal T}{384\,abc\,D(N)D_ND^4},\qquad\mathcal T=95\,\mathcal E\,\mathcal Y-221184\,abc\,D(N)\,D_N\,\mathcal K^2 .$$
So we need $\mathcal Y\ge0$ and $\mathcal T\ge0$ for $a,b,c,\alpha,\beta,\gamma\ge0$. $\mathcal T$ has the degree $15$ in $(a,b,c)$ and $6$ in $(\alpha,\beta,\gamma)$; it vanishes of the second order for $N\parallel x$.
*The certificate.* The exchange $a\leftrightarrow c$, $\alpha\leftrightarrow\gamma$ does not change $\mathcal Y$ and $\mathcal T$. So one of the following three orders can be assumed:
$$\tfrac\alpha a\le\tfrac\beta b\le\tfrac\gamma c,\qquad\tfrac\beta b\le\tfrac\alpha a\le\tfrac\gamma c,\qquad\tfrac\alpha a\le\tfrac\gamma c\le\tfrac\beta b .$$
In each case let the ratios be $l$, $l+m$, $l+m+n$ with $l,m,n\ge0$. $\mathcal Y$ and $\mathcal T$ become polynomials in $a,b,c,l,m,n$ with integer coefficients. $\mathcal Y$ has about $350$ terms and at most one negative coefficient, $\mathcal T$ about $3500$ terms, of which at most $201$ have negative coefficients. Each term $-|\kappa_\mu|X^\mu$ with a negative coefficient is written as a sum of terms $-\kappa X^\mu$, $\kappa>0$, and each of these is estimated by
$-\kappa X^\mu\ge-\frac\kappa2\big(\lambda X^{\mu'}+\lambda^{-1}X^{\mu''}\big)$, $\mu'+\mu''=2\mu$, $\lambda\in\{\frac14,1,4\}$, where $X^{\mu'},X^{\mu''}$ have positive coefficients. The file `su4_global_cert.json` contains the lists $(\mu,\mu',\mu'',\lambda,\kappa)$; the program `su4_global_cert.py check` expands $\mathcal Y,\mathcal T$ with integers and verifies in rational arithmetic that the sum of the used parts of every positive coefficient does not exceed the coefficient (output `su4_global_cert.out`). $\square$

## 5. Proof of Theorem 58 and of Corollary 62

Let $\tau$ be the number of Lemma 59. By Lemma 60 for $L=K_y$, by (2.1) and by Lemma 61
$$0=\int_F\int_{\partial K_y}I_\tau(x,\mathsf N)\,d\mathcal H^{14}dy\ \ge\ \tau^2\int_F\int_{\partial K_y}\frac{\langle x,\mathsf N\rangle}{D(x)}\,d\mathcal H^{14}dy .$$
$\langle x,\mathsf N\rangle>0$, because $0$ is an interior point of $K_y$. So $\tau=0$. Then $\Psi_\tau=0$, and (2.1) gives $\mathcal A=0$, that is $g=0$ and $M_K\equiv P_K$. So $K$ is a ball. $\square$

*Corollary 62.* As in the proof of Corollary 57 of [A15]: $K$ is invariant under every irreducible factor, and a factor of type $A_3$ with multiplicity $2$ has, up to an isometry, the orbits of $SU(4)$ on $E$. $\square$

## 6. Remarks

1. Theorem 52 (b) of [A14] and Theorem 55 of [A15] are contained in Theorem 58. Theorem 52 (a) (Lipschitz functions with constant $V_\varphi$) is not.
2. The choice of $m_2$ was found by linear programming (`log_A.md`, item 80). The inequality has room: numerically $S-\frac{c_1^2}{4c_0}\ge16\,\frac{\langle x,N\rangle}{D(x)}$.
3. *$SU(n)$, $n\ge5$.* Proposition 51 of [A14] gives a relation of order $2n-4$ at $q$. If one replaces $\tau s$ by the Taylor polynomial of $t(u)$ of degree $n-2$, the same argument gives an identity with finitely many parameters. We have not studied the inequality.

## 7. Steps that an auditor should attack

(1) Lemma 59, Step 1 and the density argument in Step 2. (2) The second identity in (2.2) with its constant $\sqrt2$. (3) Step 3: $\partial_t^2A_K(q,0)<0$ for every body, and $t(u)-\tau s=O(|\xi|^3)$; Step 4. (4) Lemma 60: vanishing on the walls. (5) The algebra from $I_\tau$ to $\mathcal Y,\mathcal T$ (tests: `code_A/su4_global_test.py`) and the certificate.

## 8. Proposed sentence for the sheet (in place of the sentences proposed in `constructor_A14.md` and `constructor_A15.md`)

> For $SU(4)$ acting by conjugation on the traceless Hermitian $4\times4$ matrices $E\cong\mathbb R^{15}$, $E\subset\mathbb R^d$ (trivial action on $E^\perp$), the ball is the only invariant convex body with constant $P_K$ and $M_K$; no smoothness and no closeness to the ball is assumed (computer-assisted, exact arithmetic). This is the first case of rank three with $-1\notin W$. So the list of open polar groups in (ix') starts with $SO(4)$ on the traceless symmetric $4\times4$ matrices.
