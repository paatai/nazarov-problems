Curated by Paata Ivanisvili

# $F_4$-invariant convex bodies in $\mathbb R^{26}$: constant $P_K$ and $M_K$ force a ball, without any closeness assumption

Problem id: N110. Fifth report of Constructor A in this folder, 22 December 2026, 12:55–13:13 PT. It continues `constructor_A.md` ([A]), `constructor_A2.md` ([A2]), `constructor_A3.md` ([A3]) and `constructor_A4.md` ([A4]), which are not changed.

**Status: PARTIAL for N110 (the question stays open). For $F_4$-invariant bodies in $\mathbb R^{26}$ the question is settled completely.** Together with [A3] and [A4], the only symmetry class with orbits of codimension at most one in the sphere that is left is $SO(3)$ in $\mathbb R^5$, and there only bodies that are not close to the ball ([A2]).
Not claimed: $\mathbb R^5$ far from the ball; N110; Lemma V.

## 1. Claims

$\mathbb R^{26}$ is the space of elements of trace $0$ in the Albert algebra $H_3(\mathbb O)$ of Hermitian $3\times3$ matrices over the octonions, $\langle x,y\rangle=\operatorname{tr}(x\circ y)$, and $G=F_4$ is the automorphism group of the algebra. So $m=8$, $n=25$ in the notation of [A].

> **Theorem 26.** Let $K\subset\mathbb R^{26}$ be a $G$-invariant convex body for which $P_K$ and $M_K$ are constant on $S^{25}$. Then $K$ is a ball. No smoothness is assumed.

> **Corollary 27.** Let $d\ge3$, and let $K\subset\mathbb R^d$ be a convex body with $P_K$ and $M_K$ constant whose symmetry group has an orbit of codimension at most one in $S^{d-1}$. Then $K$ is a ball, except possibly if $d=5$ and $K$ is not close to a ball.

> **Proposition 28.** The section formula (1.1) of [A4] is also true for $m=8$.

**Ledger.** Theorem 26, Corollary 27, Proposition 28 [proved], given Theorem 2 of [A] (in the form of Lemma 8 of [A2]) and Lemma 15 of [A3]. *Exact computer algebra is a part of the proof*: twenty integrals of rational functions, polynomial identities and a finite list of inequalities between rational numbers, all in `code_A5/r26.py` (rational arithmetic, no floating point in the decisions, running time 15 seconds). Numerical checks (Section 8) [numerical, not used].

**The idea** is the same as for $\mathbb R^{14}$ in [A4]. With $q=\frac1{\sqrt2}\operatorname{diag}(1,0,-1)$ we have $c_2-c_1=(P_K-A_K)(q)$, because the largest section orthogonal to $q$ is central. The linear relation of [A] expresses $c_2-c_1$ by the derivatives of $M_K-A_K$ at $q$ up to the order $8$, and these are explicit in terms of the boundary curve. The term with the highest power of $t$ has again a favourable sign by convexity. There is one new point: the position of the largest section has to be expanded to the second order. This gives correction terms; they are small, and crude bounds are sufficient. (Numerically the quotient that has to be less than $1$ is at most $0.366$; the proof gives $0.94$.)

## 2. The section formula for $m=8$

*Facts on $H_3(\mathbb O)$* [FK94, SV00]. (i) Every $x\in\mathbb R^{26}$ is $g\cdot\operatorname{diag}(\lambda_1,\lambda_2,\lambda_3)$, $g\in G$, $\lambda_1\ge\lambda_2\ge\lambda_3$. The polynomial map $x^\#=x^2-\operatorname{tr}(x)x+\frac12(\operatorname{tr}(x)^2-\operatorname{tr}(x^2))1$ is $G$-equivariant, $\operatorname{diag}(u)^\#=\operatorname{diag}(u_2u_3,u_1u_3,u_1u_2)$, and $(x^\#)_{22}=x_{11}x_{33}-|x_{13}|^2$. (ii) Let $e_2=\operatorname{diag}(0,1,0)$. Its stabilizer $G_2\cong Spin(9)$ acts on the space $E$ of the elements of trace $0$ with $x_{12}=x_{23}=0$: it fixes $x_{22}$ and acts on the traceless part of the block $\begin{pmatrix}x_{11}&x_{13}\\\overline{x_{13}}&x_{33}\end{pmatrix}$ as $SO(9)$ on $\mathbb R^9$. (iii) The orthogonal complement of the Lie algebra of $G_2$ in that of $G$ is $\mathfrak k_{12}\oplus\mathfrak k_{23}$, $\dim\mathfrak k_{ij}=8$, and for a diagonal $x$ the map $X\mapsto X\cdot x$ is $(\lambda_i-\lambda_j)$ times a fixed similarity from $\mathfrak k_{ij}$ onto the space of the off-diagonal entries $x_{ij}$ (restricted roots of $E_{6(-26)}/F_4$, type $A_2$, multiplicity $8$). (iv) There is a $G$-invariant measure $\mu$ on the cone of the elements $\rho\,(g\cdot e_2)$, $\rho>0$, $g\in G$, with $\int e^{-\langle y,x\rangle}d\mu(x)=\det(y)^{-4}$ for all positive definite $y$ (the Riesz measure with the parameter $\frac m2=4$).

*Proof of Proposition 28.* An $x\in\mathbb R^{26}$ with three different eigenvalues can be written as $x=g\cdot y$, $y\in E$, where $\lambda:=y_{22}$ is the middle eigenvalue; $g$ is unique up to $G_2$. Let $Y$ be the block of $y-\lambda$, $\operatorname{tr}Y=-3\lambda$, $p=-\det Y>0$, and $Y_0\in\mathbb R^9$ the traceless part of $Y$. By (iii), and (ii) for the equivariance, $dx=\text{const}\cdot|\det Y|^8\,d\lambda\,dY_0\,dg$. This is (2.1) of [A4].
For $u=\operatorname{diag}(u_1,u_2,u_3)$ of trace $0$ let $u'=g^{-1}\cdot u$ and let $B$ be the $13$-block of $u'$, with the eigenvalues $\alpha\ge\beta$. Then $\langle x,u\rangle=\langle y,u'\rangle=\lambda\operatorname{tr}u'+\operatorname{tr}(Y\circ B)=\operatorname{tr}(Y\circ B)$, and the computation of $|Y_\perp|^2$ in [A4] holds with $Y_\perp\in\mathbb R^8$.
*The law of $(\alpha,\beta)$.* Let $a_i=\langle g\cdot e_2,e_i\rangle$ be the diagonal entries of $g\cdot e_2$. By (i) $\alpha\beta=\det B=(u'^\#)_{22}=\langle g\cdot e_2,u^\#\rangle=a_1u_2u_3+a_2u_1u_3+a_3u_1u_2$ and $\alpha+\beta=-u'_{22}=-\sum a_iu_i$. As $\sum a_i=1$ and $\sum u_i=0$, $(\mu-\alpha)(\mu-\beta)=\sum_ia_i\prod_{k\ne i}(\mu-u_k)$. By (iv) with $y=\operatorname{diag}(y_1,y_2,y_3)$ and $\det(y)^{-4}=\prod y_i^{-4}$, the diagonal entries $\rho a_1,\rho a_2,\rho a_3$ have, for the probability measure $e^{-\operatorname{tr}x}d\mu(x)$, independent laws Gamma$(4)$; $g$ is independent of $\rho=\sum\rho a_i$. So $(a_1,a_2,a_3)$ has the density const$\cdot(a_1a_2a_3)^3$ on the simplex. So everything that was used in [A4] for $m=1,2,4$ is true for $m=8$. $\square$

## 3. The sections near $q$

Notation of [A3], [A4]: $z(\eta)=\xi(\eta)^2-3\eta^2$ on $[\eta_-,\eta_+]$, $u_\varepsilon=\cos\varepsilon\,q+\sin\varepsilon\,q'$, $a(\varepsilon,t)=\mathrm{vol}_{25}(K\cap(u_\varepsilon^\perp+tu_\varepsilon))$. Integrals without limits are over $[\eta_-,\eta_+]$. Let $s=\sin\varepsilon$.

**Lemma 29.** Let $U=\frac{2^{-7/2}C}{21194342400}$, $C$ the constant of (1.1) in [A4]. Then for $|t|\le c|\varepsilon|$, uniformly as $\varepsilon\to0$ (for every $c$),
$$a(\varepsilon,t)-a(\varepsilon,0)=\frac U{\cos^7\varepsilon}\int\sum_{k=1}^6A_k\,t^k\,d\eta+18480\,U\int z^8\big[(t+2\eta\varepsilon)^8-(2\eta\varepsilon)^8\big]d\eta+o(\varepsilon^8),\tag{3.1}$$
$$\begin{aligned}A_1&=-\eta s\big[2(784s^4-752s^2+193)z^{11}+\tfrac{264}5(784s^4-352s^2+33)z^{10}\eta^2+704(784s^4-32s^2+3)z^9\eta^4\big],\\
A_2&=-(1120s^4-1316s^2+421)z^{11}-\tfrac{198}5(1120s^4-532s^2+57)z^{10}\eta^2-352(2240s^4-84s^2+9)z^9\eta^4,\\
A_3&=-\eta s\big[4224(5s^2-2)z^{10}+\tfrac{14080}3(130s^2-3)z^9\eta^2\big],\qquad A_5=-68992\,\eta s\,z^9,\\
A_4&=-\tfrac{924}5(28s^2-13)z^{10}-4928(56s^2-1)z^9\eta^2,\qquad\qquad\ \ A_6=-\tfrac{24640}3z^9,\end{aligned}\tag{3.2}$$
$$A_K(q)=a(0,0)=\frac U{16}\int z^9\big(539z^3+5024z^2\eta^2+15840z\eta^4+16896\eta^6\big)d\eta .\tag{3.3}$$

*Proof.* In (1.1) of [A4] the exponent is $\frac m2-1=3$. Write $(p-k)_+^3=(p-k)^3+(k-p)_+^3$, $k=\frac{T^2+2\ell T(x-y)-4\ell^2xy}{(x+y)^2}$.
*The part $(p-k)^3$.* For $j\le3$, $i+l\le j$ the integrals $\int_0^a\int_0^bW^3\frac{(x-y)^i(xy)^l}{(x+y)^{2j}}dxdy$ are $(ab)^7$ times a polynomial in $a,b$ (computed in `r26.py`, part 1; for example $\frac{(ab)^7}{560}$ for $j=3$, $i=l=0$). With $a,b=\frac{\cos\varepsilon\mp\sqrt3\sin\varepsilon}{\sqrt2}$, $a+b=\sqrt2\cos\varepsilon$, $T=t+2\eta s$, $\ell=\sqrt{\frac32}\eta$ this part is $\cos^{-7}\varepsilon$ times a polynomial, and the result is (3.2), (3.3) (`r26.py`, part 2).
*The part $(k-p)_+^3$.* As in Lemma 22 of [A4] it is supported on $x+y\le r_p=\frac{|T|}{\sqrt p}+\frac{2|\ell T|}p$, and is at most $C\int_0^{r_p}r^7\big(\frac{T^2+2|\ell T|r}{r^2}\big)^3dr\le CT^8(p^{-1}+p^{-5})$, which is integrable with the weight $p^8$. After scaling $x,y$ with $|\varepsilon|$, dominated convergence gives the limit as in [A4], with
$$g(p,\ell,\theta)=\int_0^\infty\!\!\int_0^\infty(xy)^3\Big(\frac{(\theta+2\ell x)(\theta-2\ell y)}{(x+y)^2}-p\Big)_+^3dxdy=\frac{\theta^8}{1120\,p}\quad\text{for all }\ell.\tag{3.4}$$
Since $(ab)^{6-7}=2$ at $\varepsilon=0$ and $\int_0^{z/2}p^7dp=\frac{z^8}{2048}$, this is the second term of (3.1).
*Proof of (3.4), for all even $m\ge4$ and the exponent $e=\frac m2-1$ instead of $3$.* Let $\theta=1$, $x+y=r$, $x-y=r\zeta$, $R^2=p+\ell^2$. Then $xy=\frac{r^2(1-\zeta^2)}4$, $(1+2\ell x)(1-2\ell y)=(1+\ell\zeta r)^2-\ell^2r^2$, and with $\rho=\frac1r+\ell\zeta$
$$g=2^{1-m}\!\int_{-1}^1\!(1-\zeta^2)^e\!\int_0^\infty\! r\big[(1+\ell\zeta r)^2-R^2r^2\big]_+^edr\,d\zeta=2^{1-m}\!\int_R^\infty\!(\rho^2-R^2)^e\!\int_{-1}^1\frac{(1-\zeta^2)^e}{(\rho-\ell\zeta)^{m+1}}d\zeta\,d\rho .$$
The substitution $\zeta=\frac{\rho\zeta'+\ell}{\rho+\ell\zeta'}$ gives $\int_{-1}^1(1-\zeta^2)^e(\rho-\ell\zeta)^{-m}d\zeta=B(\rho^2-\ell^2)^{-m/2}$, $B=\int_{-1}^1(1-\zeta^2)^ed\zeta$. Differentiation in $\rho$ gives $\int_{-1}^1(1-\zeta^2)^e(\rho-\ell\zeta)^{-m-1}d\zeta=B\rho(\rho^2-\ell^2)^{-\frac m2-1}$. With $h=\rho^2-R^2$, $g=2^{-m}B\int_0^\infty h^{\frac m2-1}(h+p)^{-\frac m2-1}dh=\frac{2^{1-m}B}{mp}$. For $m=8$, $B=\frac{32}{35}$ and $g=\frac1{1120p}$; for $m=4$, $B=\frac43$ and $g=\frac1{24p}$ as in [A4]. $\square$

*A test of (3.1).* For the unit ball the right side has to be $\text{const}\cdot\big((1-t^2)^{25/2}-1\big)$ up to the order $8$, for all $\varepsilon$. This is true (`r26.py`, part 3).

**The functions $\psi_k$.** Put $t=\tau\sin\varepsilon$, $\sigma=\sin^2\varepsilon$. Locally uniformly in $\tau$, $a(\varepsilon,\tau\sin\varepsilon)-a(\varepsilon,0)=U\sum_{k=1}^4\psi_k(\tau)\sigma^k+o(\sigma^4)$, where $\psi_1=-\mathcal S\tau^2-\mathcal J\tau$,
$$\mathcal S=\int\big(421z^{11}+\tfrac{11286}5z^{10}\eta^2+3168z^9\eta^4\big)d\eta,\qquad\mathcal J=\int\eta\big(386z^{11}+\tfrac{8712}5z^{10}\eta^2+2112z^9\eta^4\big)d\eta,\tag{3.5}$$
$$\begin{aligned}\psi_2=\int\Big[&\tfrac92z^{11}(34\eta\tau-35\tau^2)+\tfrac{33}5z^{10}(1892\eta^3\tau+1995\eta^2\tau^2+1280\eta\tau^3+364\tau^4)\\&+176z^9(86\eta^5\tau+105\eta^4\tau^2+80\eta^3\tau^3+28\eta^2\tau^4)\Big]d\eta,\\
\psi_3=\int\Big[&\tfrac{105}8z^{11}(50\eta\tau+13\tau^2)+\tfrac{33}4z^{10}(1204\eta^3\tau+1407\eta^2\tau^2+1024\eta\tau^3+392\tau^4)\\&-\tfrac{44}3z^9(33390\eta^5\tau+48405\eta^4\tau^2+38240\eta^3\tau^3+17640\eta^2\tau^4+4704\eta\tau^5+560\tau^6)\Big]d\eta,\end{aligned}\tag{3.6}$$
and $\psi_4$ is a similar polynomial (`r26.out`). This follows from (3.1), (3.2) and $(1-\sigma)^{-7/2}=1+\frac72\sigma+\dots$

## 4. Projection minus central section at $q$

Let $\Lambda=\xi\xi'+\eta=\frac{z'}2+4\eta$ and $r=\frac{\eta^2}z$ along the arc, and
$$\mathcal E=\int\frac{\xi^6z^8\Lambda^2}{1+r}\,d\eta .$$

**Lemma 30.** $(P_K-A_K)(q)\ge14\,U\mathcal E$.

*Proof.* With the constant $C_W$ of Weyl's formula, on $D^+$
$$f_*(x)=\int_G|\langle x,g\cdot q\rangle|dg=\frac U{C_W}\,\xi\,\varphi\Big(\frac\eta\xi\Big),\qquad\varphi(v)=\frac{34171+16836v^2-3558v^4+1044v^6-189v^8}{528}.\tag{4.1}$$
The proof is the one of Lemma 24 of [A4]: (3.3) gives $C_W\pi^8\cdot\frac12\Delta f_*=U\partial_\xi\big[\frac{z^9}{16}(539z^3+\dots)\big]$, the right side of (4.1) has the same Laplacian ($\partial_\xi^2+\partial_\eta^2+\frac8\pi(\pi_\xi\partial_\xi+\pi_\eta\partial_\eta)$; `r26.py`, part 5), and the difference is continuous, homogeneous of degree $1$ and harmonic outside a set of codimension $9$, so it is linear and invariant, so it is $0$.
As in [A4, Lemma 25], with $v=\frac\eta\xi$, $w=-\xi'$, $|v|,|w|\le\frac1{\sqrt3}$,
$$(P_K-A_K)(q)=\frac U2\int\xi^6z^8\Lambda^2B\,d\eta,\qquad B=\frac{\varphi(w)-\varphi(v)-\varphi'(v)(w-v)}{(w-v)^2}=\int_0^12(1-\vartheta)\,\tfrac12\varphi''\big(v+\vartheta(w-v)\big)d\vartheta .$$
$\frac12\varphi''(v)=\frac1{44}(1403-1779v^2+1305v^4-441v^6)\ge\frac1{44}(1403-1779v^2)$ for $v^2\le\frac13$. As $\int_0^12(1-\vartheta)(v+\vartheta(w-v))^2d\vartheta=\frac16(w^2+2wv+3v^2)\le\frac16\big(\frac13+\frac{2|v|}{\sqrt3}+3v^2\big)$, $B\ge\frac{1403}{44}-\frac{1779}{264}\big(\frac13+\frac{2|v|}{\sqrt3}+3v^2\big)$. As $\xi^2=z(1+3r)$, $v^2=\frac r{1+3r}$ and $\frac1{1+r}=\frac{1-3v^2}{1-2v^2}$; after multiplication with $1-2v^2>0$ the lower bound for $B$ minus $28\,\frac{1-3v^2}{1-2v^2}$ becomes a polynomial of degree $4$ in $|v|$ that is positive at $0$ and has no zero on $[0,\frac1{\sqrt3}]$ (`r26.py`, part 7). So $B\ge\frac{28}{1+r}$. $\square$

**Linear functionals of $\Lambda$.** Let $d\mu=z^{11}d\eta$ and for a polynomial $p(r)$ let $\|p\|^2=\int\frac{p(r)^2(1+r)}{(1+3r)^3}d\mu$. By the Cauchy–Schwarz inequality and $\xi^6=z^3(1+3r)^3$
$$\Big|\int\Lambda\,z^{11}p(r)\,d\eta\Big|\le\|p\|\,\mathcal E^{1/2}.\tag{4.2}$$
As $z=0$ at $\eta_\pm$, integration by parts gives for odd moments
$$\int z^k\eta^{i+1}d\eta=\frac14\int z^k\eta^i\Lambda\,d\eta+\frac i{8(k+1)}\int z^{k+1}\eta^{i-1}d\eta .\tag{4.3}$$
Applying this several times, $\mathcal J=\int\Lambda z^{11}p_1(r)d\eta$ with $p_1=107+462r+528r^2$.

## 5. $M_K-A_K$ up to the order $8$ and the linear relation

Let $P_K\equiv c_2$, $M_K\equiv c_1$, $N=M_K-A_K$. As in [A4, Lemma 23]: $0$ is the only maximum point of $a(0,\cdot)$, so $M_K(q)=A_K(q)$ and
$$c_2-c_1=(P_K-A_K)(q).\tag{5.1}$$
For small $\varepsilon,t$ (3.1) gives $a(\varepsilon,t)-a(\varepsilon,0)\le-\frac U2\mathcal St^2+C'(|\varepsilon t|+\varepsilon^8)$, so the maximum points satisfy $t(\varepsilon)=O(\varepsilon)$, and $N(u_\varepsilon)=\max_\tau U\sum_k\psi_k(\tau)\sigma^k+o(\sigma^4)$. Let
$$\tau_0=-\frac{\mathcal J}{2\mathcal S},\qquad\tau_1=\frac{\psi_2'(\tau_0)}{2\mathcal S}.$$
$\tau_0$ is the maximum point of $\psi_1$, and $\psi_1(\tau_0+\sigma\delta)=\psi_1(\tau_0)-\mathcal S\sigma^2\delta^2$. Inserting $\tau=\tau_0+\sigma\delta$ and maximizing over $\delta$ ($\delta=\tau_1+O(\sigma)$) we get $N(u_\varepsilon)=U\sum_{k=1}^4N_k\sigma^k+o(\sigma^4)$ with
$$N_1=\psi_1(\tau_0),\quad N_2=\psi_2(\tau_0),\quad N_3=\psi_3(\tau_0)+\mathcal S\tau_1^2,\quad N_4=\psi_4(\tau_0)+\psi_3'(\tau_0)\tau_1+\tfrac12\psi_2''(\tau_0)\tau_1^2.$$
By Lemma 8 of [A2] $N$ is an even function of $F$ of class $C^8$ near $F=0$, and $c_2-c_1=-\ell_8(N)$, where $\ell_8(F^{2k})=\frac{(-4)_k}{(1/2)_k}=1,-8,16,-\frac{64}5,\frac{128}{35}$ for $k=0,\dots,4$, and $\ell_8$ depends only on the Taylor polynomial of degree $8$. As $F(u_\varepsilon)=-\sin3\varepsilon$, $F^2=\sigma(3-4\sigma)^2$. So $-\ell_8(\sigma^k)=L_k$ with
$$L_1=\tfrac{1118104}{2066715},\quad L_2=-\tfrac{27952}{229635},\quad L_3=\tfrac{3008}{229635},\quad L_4=-\tfrac{128}{229635},$$
$$\frac{c_2-c_1}U=\sum_{k=1}^4L_kN_k=H(\tau_0)+L_3\mathcal S\tau_1^2+L_4\big(\psi_3'(\tau_0)\tau_1+\tfrac12\psi_2''(\tau_0)\tau_1^2\big),\qquad H=\sum_{k=1}^4L_k\psi_k .\tag{5.2}$$
All coefficients of $H$ have the same sign:
$$\begin{aligned}H(\tau)=&-\tfrac{32768}{2066715}\int z^{11}(13831\eta\tau+13028\tau^2)-\tfrac{720896}{1148175}\int z^{10}(3694\eta^3\tau+4236\eta^2\tau^2+1455\eta\tau^3+399\tau^4)\\&-\tfrac{360448}{688905}\int z^9(16064\eta^5\tau+22608\eta^4\tau^2+15160\eta^3\tau^3+6636\eta^2\tau^4+1470\eta\tau^5+175\tau^6)\\&-\tfrac{22528}{2187}\int z^8\big[(\tau+2\eta)^8-(2\eta)^8\big].\end{aligned}\tag{5.3}$$
*(An independent test of the relation: let $\varphi_{(k)}$ be the function that belongs to the coefficient of $\sigma^k$ of $A_K(u_\varepsilon)$ in the same way as $\varphi$ belongs to $A_K(q)$. Then $\varphi-\sum_kL_k\varphi_{(k)}$ is constant; `r26.py`, part 5. This is Theorem 2 of [A] for $m=8$, found in a different way.)*

**The main term.** Let $\kappa=\frac{32768\cdot13028}{2066715\cdot421}=0.4906\dots$ We have $(\tau+2\eta)^8-(2\eta)^8\ge1024\eta^7\tau$ by convexity, and for all real $\tau,\eta$
$$\tfrac{720896}{1148175}(4236\eta^2+1455\eta\tau+399\tau^2)\ge\kappa\,\tfrac{11286}5\eta^2,\qquad\tfrac{360448}{688905}(22608\eta^4+15160\eta^3\tau+6636\eta^2\tau^2+1470\eta\tau^3+175\tau^4)\ge3168\,\kappa\,\eta^4$$
(polynomials in $\tau/\eta$ without real zeros after subtraction; part 6). The coefficient of $\tau^2\int z^{11}$ in $-H$ is exactly $421\kappa$. So $H(\tau_0)\le-\tau_0\mathcal L-\kappa\mathcal S\tau_0^2$, where $-\tau\mathcal L$ is the part of $H$ that is linear in $\tau$. As $-\tau_0=\frac{\mathcal J}{2\mathcal S}$, $\mathcal S\tau_0^2=\frac{\mathcal J^2}{4\mathcal S}$, and by (4.3),
$$H(\tau_0)\le\frac{\mathcal J}{2\mathcal S}\Big(\mathcal L-\frac\kappa2\mathcal J\Big)=\frac1{2\mathcal S}\int\Lambda z^{11}p_1d\eta\int\Lambda z^{11}p_2d\eta,\quad p_2=44.38..+582.54..r+2191.46..r^2+2637.02..r^3 .\tag{5.4}$$

## 6. Inequalities between moments

Let $M_j=\int r^jd\mu=\int z^{11-j}\eta^{2j}d\eta$ and $z_m=\max z$. So $\mathcal S=421M_0+2257.2M_1+3168M_2$.

**Lemma 31.** (a) $\int z^k\eta^{2i+2}\le\frac27\big(\frac{2i+1}{k+1}+\frac16\big)\int z^{k+1}\eta^{2i}$. So $M_1\le\frac{17}{231}M_0$, $M_2\le\frac2{15}M_1$, $M_3\le\frac{13}{63}M_2$, $M_4\le\frac{25}{84}M_3$, $\int z^9\eta^2\le\frac8{105}\int z^{10}$.
(b) $z_m\int z^{10}\le\frac{23}{21}M_0$, $z_m\int z^9\le\frac{21}{19}\int z^{10}$. (c) $\tau_0^2\le\frac{z_m}{40}$.

*Proof.* (a) $|\xi'|\le\frac1{\sqrt3}$ gives $\eta\xi\xi'\le\frac{|\eta|\xi}{\sqrt3}\le\frac z{12}+\frac54\eta^2$, because $\big(\frac z{12}+\frac54\eta^2\big)^2-\frac{\eta^2(z+3\eta^2)}3=\big(\frac z{12}-\frac34\eta^2\big)^2$. Hence $-z'\eta=6\eta^2-2\eta\xi\xi'\ge\frac72\eta^2-\frac z6$, and $(2i+1)\int z^{k+1}\eta^{2i}=-(k+1)\int z^kz'\eta^{2i+1}\ge(k+1)\int z^k\eta^{2i}(\frac72\eta^2-\frac z6)$.
(b) $z=(\xi-\sqrt3\eta)(\xi+\sqrt3\eta)$ is a product of two nonnegative concave functions, so $\sqrt z$ is concave. So $\omega(h)=|\{\sqrt z>h\}|$ is concave and nonincreasing on $[0,\sqrt{z_m})$, $-d\omega=\gamma(h)dh$ with a nondecreasing $\gamma\ge0$, and $\int z^kd\eta=\int_0^{\sqrt{z_m}}h^{2k}\gamma(h)dh+z_m^k\,\omega(\sqrt{z_m}-)$. The function $(2k+3)h^{2k+2}-(2k+1)z_mh^{2k}$ has the integral $0$ over $[0,\sqrt{z_m}]$ and changes its sign once, from $-$ to $+$. So $(2k+3)\int z^{k+1}-(2k+1)z_m\int z^k\ge2z_m^{k+1}\omega(\sqrt{z_m}-)\ge0$.
(c) By (3.5) $|\mathcal J|\le\int|\eta|\rho$, $\mathcal S=\int\rho$, $\rho=421z^{11}+\frac{11286}5z^{10}\eta^2+3168z^9\eta^4$. So $4\tau_0^2\le\int\eta^2\rho/\int\rho$ and $\int\eta^2\rho\le z_m(421M_1+2257.2M_2+3168M_3)\le\frac{z_m}{10}\mathcal S$ by (a). $\square$

**The list of inequalities** (all follow from Lemma 31 by comparison of coefficients; exact arithmetic in `r26.py`, parts 8 and 9):
$$\|p_1\|^2\le27.2\,\mathcal S,\qquad0.4\|p_1\|^2+0.625\|p_2\|^2\le16\,\mathcal S,\qquad\|p_3\|^2\le185\,\mathcal S,\qquad\|p_4\|^2\le5900\,\mathcal S,\tag{6.1}$$
$$|\psi_2'(\tau_0)|\le\|p_3\|\mathcal E^{1/2}+6\,\mathcal S|\tau_0|,\qquad|\psi_2''(\tau_0)|\le10\,\mathcal S,\qquad|\psi_3'(\tau_0)|\le\|p_4\|\mathcal E^{1/2}+44\,\mathcal S|\tau_0| .\tag{6.2}$$
Here $\int\Lambda z^{11}p_3d\eta$ and $\int\Lambda z^{11}p_4d\eta$ are the parts of $\psi_2'$ and $\psi_3'$ that do not contain $\tau$, by (4.3) $p_3=\frac{227}2+3311r+3784r^2$, $p_4=\frac{651}8-\frac{14553}4r-122430r^2$.

*How (6.1) is checked.* If $h_0,\dots,h_4\ge0$ and all coefficients of $(1+3r)^3\sum h_jr^j-p^2(1+r)$ are $\ge0$, then $\|p\|^2\le\sum h_jM_j$, and this is compared with a multiple of $\mathcal S$ by Lemma 31(a). For $p_1$: $27.2(421+2257.2r+3168r^2)$. For $0.4p_1^2+0.625p_2^2$ (with the coefficients of $p_2$ rounded up; they are positive): $5813+25390r+150810r^2+217500r^3+257600r^4$. For $p_3$: $12883+1299500r+530400r^2$. For $p_4$: $6622+1.7645\cdot10^9r^3$.
*How (6.2) is checked.* By (3.6), $\psi_2'(\tau)-\psi_2'(0)=\tau\mathcal G_2$ with
$$\mathcal G_2=-315M_0+26334M_1+36960M_2+\tau\Big(25344\!\int\!z^{10}\eta+42240\!\int\!z^9\eta^3\Big)+\tau^2\Big(\tfrac{48048}5\!\int\!z^{10}+19712\!\int\!z^9\eta^2\Big),$$
and $\psi_3'$ is similar. At $\tau=\tau_0$ the terms with $\tau$ are estimated by the Cauchy–Schwarz inequality and Lemma 31, for example $|\tau_0|\int z^{10}|\eta|\le\big(\tau_0^2\int z^{10}\int z^{10}\eta^2\big)^{1/2}\le\big(\frac{23}{840}\cdot\frac{17}{231}\big)^{1/2}M_0$. The sums are $|\mathcal G_2+315M_0-26334M_1-36960M_2|\le1634M_0$, for $\psi_2''$: $3571M_0$, for $\psi_3'$: $11735M_0$.

## 7. Proof of Theorem 26

By (5.4), (4.2) and (6.1), $H(\tau_0)\le\frac{\|p_1\|\|p_2\|}{2\mathcal S}\mathcal E\le\frac{0.4\|p_1\|^2+0.625\|p_2\|^2}{2\mathcal S}\mathcal E\le8\,\mathcal E$. Next, $|\tau_0|=\frac{|\mathcal J|}{2\mathcal S}\le\frac12\sqrt{27.2}\,(\mathcal E/\mathcal S)^{1/2}\le2.61\,(\mathcal E/\mathcal S)^{1/2}$, and by (6.2) $|\tau_1|\le\big(\frac12\sqrt{185}+3\cdot2.61\big)(\mathcal E/\mathcal S)^{1/2}\le14.7\,(\mathcal E/\mathcal S)^{1/2}$. So in (5.2)
$$L_3\mathcal S\tau_1^2\le0.01310\cdot14.7^2\,\mathcal E\le2.84\,\mathcal E,\qquad|L_4|\,\big|\psi_3'\tau_1+\tfrac12\psi_2''\tau_1^2\big|\le0.000558\,\big[(77+44\cdot2.61)\cdot14.7+5\cdot14.7^2\big]\mathcal E\le2.2\,\mathcal E .$$
Together with (5.1), (5.2) and Lemma 30
$$c_2-c_1\le(8+2.84+2.2)\,U\mathcal E\le13.04\,U\mathcal E\le\tfrac{13.04}{14}\,(P_K-A_K)(q)=\tfrac{13.04}{14}\,(c_2-c_1).$$
As $c_2\ge c_1$, we get $c_2=c_1$, $(P_K-A_K)(q)=0$, and $\mathcal E=0$ by Lemma 30. So $\Lambda=\xi\xi'+\eta=0$ almost everywhere, $\xi^2+\eta^2$ is constant along the arc, and $K$ is a ball. $\square$

*Corollary 27* follows from [A2, Corollary 6], [A3, Corollary 13], [A4, Theorem 19] and Theorem 26, because in $\mathbb R^{26}$ the isoparametric families with three principal curvatures are the orbits of $F_4$ up to an isometry [Car39]. $\square$

**Remark (what is different for $m=1$).** For $m=1$ the exponent in the section formula is $-\frac12$, the sections near $q$ are not determined by finitely many moments, and the relation of [A] is $c_2-c_1=\int_0^1(M_K-A_K)F^{-2}dF$: it contains all directions, not only a neighbourhood of $q$. So this method needs an upper bound for $M_K-A_K$ in all directions.

## 8. Numerical checks (not used)

`code_A5/check_r26.py`: for two bodies $h_K=1+AF-B(2F^2-1)$ the formulas for $A_K(q)$, $(P_K-A_K)(q)$, $a_{tt}(0,0)$, $a_{t\varepsilon}(0,0)$ and the series $U\sum N_k\sigma^k$ for $\varepsilon=0.1,0.15,0.2$ against independent quadrature over $25$-dimensional hyperplanes: agreement in $6$ to $7$ digits, and the partial sums of the series improve with every order. `code_A5/supremum8.py`: Lemma 30, the bounds for $\tau_0,\tau_1$ and Lemma 31 for nine bodies, most of them far from the ball; the largest value of $\sum L_kN_k\,U/(P_K-A_K)(q)$ over all invariant convex bodies is $0.366$.

## 9. Steps an auditor should attack hardest

1. Proposition 28: facts (iii), (iv), and $\alpha\beta=\langle g\cdot e_2,u^\#\rangle$.
2. Lemma 29: the polynomial part comes from computer algebra. Independent tests are the unit ball (all orders up to $8$), the linear relation at the end of (5.3), and the quadrature.
3. (3.4), and dominated convergence for $(k-p)_+^3$.
4. The expansion of the maximum: $N_3$, $N_4$.
5. (5.3), (5.4): signs, and the three lower bounds for the higher terms.
6. Lemma 31(b), (c), and the use of $M_1\ge\frac{15}2M_2$ in the bounds for $\|p_4\|$ and $\psi_3'$ (`r26.py`, part 9).
7. That Lemma 8 of [A2] gives eight derivatives of $N$ at $F=0$ for $m=8$ ($13>8+\frac12$).

## 10. Proposed text for the sheet N110 (replaces Section 9 of [A4])

```latex
The same is true for the $Sp(3)$-invariant convex bodies in $\R^{14}$ (traceless Hermitian $3\times3$ matrices over the quaternions) and for the $F_4$-invariant convex bodies in $\R^{26}$ (over the octonions): if $P_K$ and $M_K$ are constant, then $K$ is a ball, without any
assumption on smoothness or closeness to a ball. The proof for $\R^{26}$ uses exact computer algebra. So among the symmetry groups with an orbit of codimension at most one in the sphere only $SO(3)$ in $\R^5$ is left, and there only bodies that are not close to a ball.
```

Bibliography: [FK94] J. Faraut, A. Korányi, *Analysis on Symmetric Cones*, Oxford 1994 (Riesz measures: Chapter VII). [SV00] T. A. Springer, F. D. Veldkamp, *Octonions, Jordan Algebras and Exceptional Groups*, Springer 2000. [Car39] and others as in `constructor_A.md`.
