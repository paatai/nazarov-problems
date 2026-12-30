Curated by Paata Ivanisvili

# N110, files A12, A13, A16: blind reconstruction

Started: 2026-12-30 08:33 PST. Blind: only the statements file `blind_inputs/n110_A16_blind_statements.md` was read; for Part 3 in addition the STATEMENTS of Theorems 19, 20, 21 (constructor_A5.md) and of Theorem 39 (constructor_A9.md).

## Verdict table

| statement | verdict | level | where |
|---|---|---|---|
| Theorem 49 (a) | PROVED | 1 | Section 1 |
| Theorem 49 (b) | PROVED | 1 | Section 1 |
| Corollary 50 | PROVED (from Theorems 19, 20, 21, 39, Dadok, Cartan) | 1 | Section 2 |
| Theorem 58 | PROVED (exact computer algebra: signs of integer coefficients) | 1 | Section 3 |
| Corollary 62 | PROVED (from Theorem 58, Corollary 50, Dadok, classification) | 1 | Section 4 |

**Disclosure.** To find the four permitted statements I ran a line search for the theorem numbers; its output showed the first 200 characters of a few other lines of constructor_A5.md / constructor_A9.md (fragments of proofs for $3\times3$ matrices: the second order expansion of $M_K$ at a symmetric direction, and one line "$c_2-c_1\le\frac{13.6}{14}(P_K-A_K)(q)$"). Nothing about $4\times4$ matrices, Theorem 49, 58 or Corollary 62 was seen.

---

# Section 1. Theorem 49 (Part 2)

**Step 0 (reduction to a curve in a Hilbert space).** Let $u_\alpha=\cos\alpha\,v'+\sin\alpha\,v$, and use the coordinates $x=r(\cos\beta v'+\sin\beta v)+w$. Up to the null set $\{r=0\}$, $C_{u_\alpha}$ is the union of the two halves $\beta=\alpha\pm\frac\pi2$; each is an isometric copy of $D_+$ (an open half of the unit sphere of $\mathbb R\oplus P^\perp$, with its $(d-2)$-dimensional measure). The map $\theta\mapsto-\theta$ exchanges the halves, and $\partial_u\varphi$ is even because $\varphi$ is odd. On $\beta=\alpha+\frac\pi2$ we have $u_\alpha=-e_\beta$, $e_\beta=-\sin\beta v'+\cos\beta v$, and $\partial_\beta x=re_\beta$, so $\partial_{u}\varphi=-f_\beta$ with
$$f_\beta(r,w)=\tfrac1r\,\partial_\beta\varphi(r,\beta,w),\qquad |f_\beta|\le\|\nabla\varphi\|_\infty .$$
Hence, with $H=\{h\in L^2(D_+;\mathbb R):\int h=0\}$ and $Q$ the orthogonal projection of $L^2(D_+)$ onto $H$,
$$V_\varphi(u_\alpha)=2\int_{D_+}f_\beta^2-\frac{(2\int_{D_+}f_\beta)^2}{2|D_+|}=2\,\|Qf_\beta\|^2,\qquad\beta=\alpha+\tfrac\pi2.\tag{1.1}$$
Since $\pi kg_k=\int_0^{2\pi}\partial_\beta\varphi\cos k\beta\,d\beta$, we have $a_k:=\sup_{D_+}|g_k/r|\le\frac2k\|\nabla\varphi\|_\infty<\infty$ for all $k$.

**(a).** Let $ka_k^{1/k}\to0$. Then $\sum ka_k<\infty$, so $f_\beta=\sum_k\frac{kg_k}r\cos k\beta$ (uniformly; a continuous function with summable Fourier coefficients is the sum of its Fourier series). Put $h_k=Q(kg_k/r)\in H$ (real functions), $\|h_k\|\le|D_+|^{1/2}ka_k$, so $k\|h_k\|^{1/k}\to0$. The power series
$$\mathcal H(z)=\sum_{k\ge1}h_kz^k$$
is an entire function with values in $H\otimes\mathbb C$, $\mathcal H(0)=0$. For $\varepsilon>0$ there is $k_\varepsilon$ with $\|h_k\|\le(\varepsilon/k)^k\le\varepsilon^k/k!$ for $k\ge k_\varepsilon$; so $\|\mathcal H(z)\|\le C_\varepsilon e^{\varepsilon|z|}$ for every $\varepsilon>0$: $\mathcal H$ has exponential type $0$. Let $B$ be the complex bilinear extension of the scalar product of $H$. By (1.1), if $V_\varphi=2c_0$ on $S(P)$, then for $z=e^{i\beta}$
$$B\big(\mathcal H(z)+\mathcal H(1/z),\,\mathcal H(z)+\mathcal H(1/z)\big)=4\|Qf_\beta\|^2=4c_0 .\tag{1.2}$$
The left side is analytic in $\mathbb C\setminus\{0\}$, so (1.2) holds for all $z\ne0$. For **real** $z=x\ne0$ the vectors $\mathcal H(x),\mathcal H(1/x)$ are real, so (1.2) says $\|\mathcal H(x)+\mathcal H(1/x)\|=2\sqrt{c_0}$. For $|x|\ge1$ this gives $\|\mathcal H(x)\|\le2\sqrt{c_0}+\max_{|y|\le1}\|\mathcal H(y)\|$: $\mathcal H$ is bounded on $\mathbb R$. For $h\in H$ the scalar entire function $B(\mathcal H(z),h)$ is of exponential type $0$ and bounded on $\mathbb R$; by the theorem of Phragmén and Lindelöf (R. P. Boas, *Entire Functions*, Theorem 6.2.4: type $\tau$ and $|f|\le M$ on $\mathbb R$ imply $|f(x+iy)|\le Me^{\tau|y|}$) it is bounded in $\mathbb C$, hence constant, hence $0$ (value at $z=0$). So $\mathcal H\equiv0$ and all $h_k=0$, i.e. $kg_k/r=c_k$ is constant on $D_+$ ($g_k$ is continuous on $D_+$).

It remains to use that $\varphi$ is differentiable at $r=0$. As $d\ge3$, there is a unit vector $w_0\in P^\perp$. For $0<r<1$: $\varphi(r(\cos\beta v'+\sin\beta v)+\sqrt{1-r^2}\,w_0)=r\sum_k\frac{c_k}k\sin k\beta$. Division by $r$ and $r\to0$: $\sum_k\frac{c_k}k\sin k\beta=\langle\nabla\varphi(w_0),\cos\beta v'+\sin\beta v\rangle$ for all $\beta$, so $c_k=0$ for $k\ge2$. Hence $\varphi=c_1r\sin\beta=c_1\langle x,v\rangle$ for $r>0$ and by continuity everywhere. $\square$

**(b).** Let $a>0$ be a zero of the Bessel function $J_0$ (e.g. $a=2.4048\ldots$). Fix a unit vector $w_0\in P^\perp$, $0\ne\chi_1,\chi_2\in C_c^\infty((0,1))$ with $\int_{D_+}\chi_2(r)=0$, and put $e_1=\langle w,w_0\rangle\chi_1(r)$, $e_2=\chi_2(r)$, normalised so that $\|e_1\|=\|e_2\|=:N>0$ in $L^2(D_+)$. Then $e_1$ is odd and $e_2$ even in $w$, $\int e_1=\int e_2=0$, $e_1\perp e_2$. Let
$$\Phi_1(\beta)=\int_0^\beta\cos(a\cos s)\,ds,\quad\Phi_2(\beta)=\int_0^\beta\sin(a\cos s)\,ds,\quad\varphi=r\,\big(e_1(r,w)\Phi_1(\beta)+e_2(r,w)\Phi_2(\beta)\big).$$
Since $\int_0^\pi\cos(a\cos s)ds=\pi J_0(a)=0$ and $\int_0^\pi\sin(a\cos s)ds=0$, $\Phi_1$ has period $\pi$ and $\Phi_2(\beta+\pi)=-\Phi_2(\beta)$; both are odd and smooth. $e_1,e_2$ vanish near $r=0$ and near $r=1$, so $\varphi\in C^\infty(S^{d-1})$. $\mathsf S_v$ is $\beta\mapsto-\beta$, and $x\mapsto-x$ is $(r,\beta,w)\mapsto(r,\beta+\pi,-w)$; so (0.1) holds. By (1.1), $V_\varphi(u_\alpha)=2\|\cos(a\cos\beta)e_1+\sin(a\cos\beta)e_2\|^2=2N^2>0$ for all $\alpha$. By the Jacobi–Anger expansion $\cos(a\cos\beta)=J_0(a)+2\sum_{n\ge1}(-1)^nJ_{2n}(a)\cos2n\beta$, $\sin(a\cos\beta)=2\sum_{n\ge0}(-1)^nJ_{2n+1}(a)\cos(2n+1)\beta$; so $|g_k/r|\le\frac{2C}k|J_k(a)|\le\frac{2C}{k}\frac{(a/2)^k}{k!}$, $C=\max_j\|e_j\|_\infty$, and with $k!\ge(k/e)^k$: $k(\sup|g_k/r|)^{1/k}\le\frac{ea}2(2C)^{1/k}$ is bounded. $\square$

Theorem 49: (a) and (b) **PROVED**, level 1, no extra hypothesis. (Oddness is used only in (1.1).)

---

# Section 2. Corollary 50 (Part 3)

*Proof.* By Dadok's theorem $K$, a union of $G$-orbits (times points of $E^\perp$), is after an isometry of $E$ invariant under $G_1\times\dots\times G_k$, and $k\ge1$ since $G$ is not trivial. Suppose that some $W_i$ is not in the list. The irreducible Weyl groups are $A_r$ $(r\ge1)$, $B_r=C_r$ $(r\ge2)$, $D_r$ $(r\ge4)$, $E_6,E_7,E_8,F_4,G_2$, and $-1\in W$ for all of them except $A_r$ $(r\ge2)$, $D_{2j+1}$, $E_6$ (Bourbaki, *Lie* VI, Planches). So either $-1\in W_i$ or $W_i=A_2$. $K$ is invariant under $G_i$, which acts trivially on $E_i^\perp$; $\dim E_i\ge2$, because a connected group acts trivially on a line.

*Case $-1\in W_i$.* Let $\mathfrak t_i\subset E_i$ be a section. Every orbit meets $\mathfrak t_i$, and it meets it in an orbit of $W_i$; so $-x\in G_ix$ for $x\in\mathfrak t_i$ and hence for all $x\in E_i$. Theorem 20 (with $E_i$, $G_i$) says that $K$ is a ball.

*Case $W_i=A_2$.* The section has dimension $2$, so the principal orbits of $G_i$ in the sphere $S(E_i)$ are hypersurfaces of $S(E_i)$; they are isoparametric, and the number $g$ of principal curvatures is the number of reflection lines of $W_i$, $g=3$. By Cartan's theorem $\dim E_i\in\{5,8,14,26\}$ and, up to an isometry of $E_i$, the hypersurfaces are the regular level sets in $S(E_i)$ of $x\mapsto\det x$ on the space of traceless Hermitian $3\times3$ matrices over $\mathbb R,\mathbb C,\mathbb H,\mathbb O$. The same level sets are the orbits of $SO(3)$, $SU(3)$, $Sp(3)$, $F_4$. (All orbits, also the two singular ones in $S(E_i)$, are the level sets of $\det$ on spheres.) Therefore $K$ is, after an isometry of $E_i$, invariant under one of these groups, and Theorem 19 (b), 21, 39 (b) say that $K$ is a ball. $\square$

Corollary 50: **PROVED** (given the theorems named in the statement), level 1, no extra hypothesis.

---

# Section 3. Theorem 58 (Part 1)

Notation: $G=SU(4)$, $\sigma$ = surface measure of $S(E)=S^{14}$, $\kappa_{14}$ = volume of the unit ball of $\mathbb R^{14}$, $B$ = unit ball of $E$; $P_K\equiv c_2$, $M_K\equiv c_1$. A section is mapped injectively by the projection, so $c_1\le c_2$. **Plan:** we construct an invariant even function $g$ on $E$, homogeneous of degree $1$ and concave on a Weyl chamber (not on $E$), for which $\frac{c_2}{\kappa_{14}}\int_{S(E)}g\,d\sigma\le\frac{c_1}{\kappa_{14}}\int_{S(E)}g\,d\sigma$ and $\int g\,d\sigma>0$.

**3.0 Coordinates and facts used.** $\mathfrak t\subset E$: real diagonal matrices $\operatorname{diag}(x_1,\dots,x_4)$, $\sum x_i=0$, with the orthonormal coordinates $(X,Y,Z)$,
$$x_1=\tfrac{X+Y+Z}2,\quad x_2=\tfrac{X-Y-Z}2,\quad x_3=\tfrac{-X+Y-Z}2,\quad x_4=\tfrac{-X-Y+Z}2 .$$
$W=S_4$ acts on $(X,Y,Z)$ by the permutations combined with an even number of sign changes; $\epsilon(w)=\det w$ is the sign of the permutation of $X,Y,Z$. Furthermore
$$\pi(x)=\prod_{i<j}(x_i-x_j)=(X^2-Y^2)(X^2-Z^2)(Y^2-Z^2),\qquad \{x_1>x_2>x_3>x_4\}=\{X>Y>|Z|\}=:\mathfrak c ,$$
$\pi$ is harmonic and $\pi(wx)=\epsilon(w)\pi(x)$. An element of $E$ is *regular* if its eigenvalues are distinct ($\pi\ne0$); the singular elements of $S(E)$ are a $\sigma$-null set. $\mathfrak t$ meets every orbit, orbits meet $\mathfrak t$ in $W$-orbits. If $u=(X,Y,0)\in\mathfrak t$, then $-u=(-X,-Y,0)\in Wu$; such $u$ are called *symmetric*.

(F1) Weyl's integration formula: $\int_Ef\,dx=c_E\int_{\mathfrak t}f\pi^2dx$ for $G$-invariant $f$. In polar coordinates: $\int_{S(E)}f\,d\sigma=c_E\int_{S(\mathfrak t)}f\pi^2d\mathcal H^2$. Let $L\subset E$ be a $G$-invariant convex body with interior points; $0$ is an interior point (if $x_0+v\in L$ for $|v|<\varepsilon$, then $v=\int_Gg(x_0+g^{-1}v)\,dg\in L$, because $\int_Ggx_0\,dg=0$). At a regular $x\in\partial L\cap\mathfrak t$ with a unique outer unit normal $\nu_x$ we have $\nu_x\perp T_x(Gx)=\mathfrak t^\perp$, so $\nu_x\in\mathfrak t$. With $x=\rho(\theta)\theta$, $dS=\rho^{14}\langle\nu_x,\theta\rangle^{-1}d\sigma(\theta)$ on $\partial L$ and $d\mathcal H^2=\rho^2\langle\nu_x,\theta\rangle^{-1}d\mathcal H^2(\theta)$ on $\partial(L\cap\mathfrak t)$, and $\deg\pi^2=12$; hence for invariant $\Phi$
$$\int_{\partial L}\Phi\,dS=c_E\int_{\partial L\cap\mathfrak t}\Phi\,\pi^2\,d\mathcal H^2.\tag{3.1}$$
(F2) Harish-Chandra (Amer. J. Math. 79 (1957), 87–120), Itzykson–Zuber (J. Math. Phys. 21 (1980), 411–421): $\int_Ge^{s\langle gx,u\rangle}dg=12\,\frac{\sum_w\epsilon(w)e^{s\langle wx,u\rangle}}{s^6\pi(x)\pi(u)}$ for regular $x,u\in\mathfrak t$, $s\ne0$. Consequently, for $\phi\in C(\mathbb R)$ and any $\Phi$ with $\Phi^{(6)}=\phi$,
$$\int_G\phi(\langle gx,u\rangle)\,dg=\frac{12}{\pi(x)\pi(u)}\sum_{w\in W}\epsilon(w)\,\Phi(\langle wx,u\rangle).\tag{3.2}$$
(Exponentials span a dense subspace of $C([-R,R])$, and both sides are continuous there with $\Phi(t)=\int_0^t\frac{(t-s)^5}{5!}\phi(s)ds$; another choice of $\Phi$ changes it by a polynomial of degree $\le5$, and an antisymmetric polynomial in $x$ of degree $\le5$ is $0$.)
(F3) The cosine transform is injective on even measures (Aleksandrov 1937; R. Schneider, *Convex Bodies: The Brunn-Minkowski Theory*, Section 3.5, uniqueness of the generating measure of a zonoid). (F4) A convex body with $P_K\equiv M_K\equiv$ const is a ball (allowed).

**3.1 Fibres; use of $P_K\equiv c_2$.** For $y\in F$ let $K_y=\{x\in E:(x,y)\in K\}$, $F_K$ the interior of the projection of $K$ to $F$, $f(x)=\operatorname{vol}\{y\in F:(x,y)\in K\}$. (If $F=0$: $f=1_K$, and $\int_{F_K}dy$ is to be omitted.) For $y\in F_K$, $K_y$ is a $G$-invariant convex body in $E$ with interior points. For $u\in S(E)$ by Fubini
$$P_K(u)=\int_{F_K}P_{K_y}(u)\,dy,\qquad A_K(u,t)=\int_{F_K}A_{K_y}(u,t)\,dy=\int_{\{x\in E:\langle x,u\rangle=t\}}f .$$
Let $\bar S=\int_{F_K}S_{K_y}dy$ be the integrated surface area measure on $S(E)$ (finite, as $K$ is bounded). By Cauchy's formula $\frac12\int|\langle\nu,u\rangle|d\bar S(\nu)=c_2=\frac{c_2}{\kappa_{14}}\cdot\frac12\int|\langle\nu,u\rangle|d\sigma(\nu)$ for all $u\in S(E)$. By (F3) the even part of $\bar S$ is $\frac{c_2}{\kappa_{14}}\sigma$. Hence $\bar S\le\frac{2c_2}{\kappa_{14}}\sigma$, and for every even $g\in L^1(\sigma)$
$$\int_{F_K}\int_{\partial K_y}g(\nu_x)\,dS(x)\,dy=\int g\,d\bar S=\frac{c_2}{\kappa_{14}}\int_{S(E)}g\,d\sigma .\tag{3.3}$$
Also: for almost every $y$, $\nu_x$ is regular for almost every $x\in\partial K_y$.

**3.2 Use of $M_K\equiv c_1$: only symmetric directions.** Let $u=u_\theta=(-\sin\theta,\cos\theta,0)\in S(\mathfrak t)$. There is $g\in G$ with $gu=-u$, and $gK=K$, so $A_K(u,\cdot)$ is even; $A_K(u,\cdot)^{1/(d-1)}$ is concave on its support (Brunn), so $M_K(u)=A_K(u,0)$. Thus $A_K(u_\theta,0)=c_1$ for all $\theta$. Write $x=(r\cos\vartheta,r\sin\vartheta,Z)$ for points of $\mathfrak t$.

**Lemma A.** For every $h\in L^1(\mathbb R/2\pi\mathbb Z)$: $\displaystyle\int_{\mathfrak t}f\,\pi\,r^5h(\vartheta)\,dx=\frac{c_1}{\kappa_{14}}\int_{B\cap\mathfrak t}\pi\,r^5h(\vartheta)\,dx.$

*Proof.* Let $u\in S(\mathfrak t)$, $\pi(u)\ne0$, and let $\phi_\eta\ge0$ be continuous, even, supported in $[-\eta,\eta]$, $\int\phi_\eta=1$. By (F1) and (3.2) with $\Phi_\eta=\phi_\eta*\frac{|t|^5}{2\cdot5!}$, and because $f\pi$ is $W$-antisymmetric,
$$\int_Ef(x)\phi_\eta(\langle x,u\rangle)dx=c_E\int_{\mathfrak t}f\pi^2\!\int_G\phi_\eta(\langle gx,u\rangle)dg\,dx=\frac{12\cdot24\,c_E}{\pi(u)}\int_{\mathfrak t}f\,\pi\,\Phi_\eta(\langle x,u\rangle)dx .$$
For $\eta\to0$ the left side tends to $\int_{u^\perp}f=A_K(u,0)$ ($A_K(u,\cdot)$ is continuous at $0$), and $\Phi_\eta\to\frac{|t|^5}{240}$ locally uniformly:
$$\pi(u)A_K(u,0)=\tfrac65c_E\int_{\mathfrak t}f\,\pi\,|\langle x,u\rangle|^5dx,\tag{3.4}$$
by continuity for all $u\in S(\mathfrak t)$. The same holds for $B$ with $1_B$, $\kappa_{14}$ instead of $f$, $A_K(u,0)$. Let $q=f-\frac{c_1}{\kappa_{14}}1_B$ and $Q(\vartheta)=\int_0^\infty\!\int_{\mathbb R}q\,\pi\,dZ\,r^6dr$, a bounded function with $\int_{\mathfrak t}q\pi r^5h(\vartheta)dx=\int_0^{2\pi}Qh\,d\vartheta$. Since $\langle x,u_\theta\rangle=r\sin(\vartheta-\theta)$, (3.4) gives $\int_0^{2\pi}Q(\vartheta)|\sin(\vartheta-\theta)|^5d\vartheta=0$ for all $\theta$. $Q$ has period $\pi$ ($(X,Y,Z)\mapsto(-X,-Y,Z)$ is in $W$ and preserves $\pi$ and $q$), so only even frequencies occur in $Q$, and all even Fourier coefficients of $|\sin|^5$ are different from $0$: $(\partial^2+1)(\partial^2+9)(\partial^2+25)|\sin\vartheta|^5=2\cdot5!\,(\delta_0+\delta_\pi)$, whose coefficients of even frequency do not vanish. So $Q=0$ a.e. $\square$

**3.3 The function $g$.** For $(X,Y)\in\mathbb R^2$ let
$$\Upsilon(X,Y)=|X^2-Y^2|\,\big(|X|^3-|Y|^3\big)\min(X^2,Y^2),\qquad \Upsilon^\sharp=\Upsilon(X,Y)+\Upsilon(Y,Z)+\Upsilon(Z,X),\qquad g=\frac{\Upsilon^\sharp}{\pi}\ \text{ on }\{\pi\ne0\}\subset\mathfrak t .$$
$\Upsilon$ is even in each variable, antisymmetric, homogeneous of degree $7$; so $\Upsilon^\sharp(wx)=\epsilon(w)\Upsilon^\sharp(x)$, and $g$ is $W$-invariant, even in $Z$, $g(-x)=g(x)$, homogeneous of degree $1$. We extend $g$ to the regular elements of $E$ by $G$-invariance; $\nabla g(x)\in\mathfrak t$ for regular $x\in\mathfrak t$ is the gradient in $\mathfrak t$. For $X>Y\ge0$, $\Upsilon=(X^2-Y^2)(X^3-Y^3)Y^2$ is a polynomial that vanishes to second order at $X=Y$ and to second order at $Y=0$ with first odd term $|Y|^5$; so $\Upsilon\in C^{1,1}_{loc}(\mathbb R^2)$, and in polar coordinates $\Delta\Upsilon=r^5h(\vartheta)$ with $h\in L^\infty$. Hence
$$V:=\pi^2\nabla g=\pi\nabla\Upsilon^\sharp-\Upsilon^\sharp\nabla\pi$$
is locally Lipschitz on $\mathfrak t=\mathbb R^3$, and, as $\Delta\pi=0$, $\operatorname{div}V=\pi\Delta\Upsilon^\sharp$ a.e. Moreover $\pi^2g=\pi\Upsilon^\sharp$ is bounded on $S(\mathfrak t)$, so $g\in L^1(\sigma)$ by (F1).

**Lemma C.** $g$ is concave on the chamber $\mathfrak c=\{X>Y>|Z|\}$.

*Proof.* On $\mathfrak c_+=\{X>Y>Z\ge0\}$ one finds
$$g=X-\frac{Y^2Z^2}{(X+Y)(X^2-Z^2)}-\frac{Y^4+Y^3Z+Y^2Z^2+YZ^3+Z^4}{(X^2-Z^2)(Y+Z)} .\tag{3.5}$$
$g\in C^1(\mathfrak c)$ and $g$ is even in $Z$; a $C^1$ function that is concave on both halves $\pm Z\ge0$ of the convex set $\mathfrak c$ is concave on $\mathfrak c$. So consider $\mathfrak c_+$. By homogeneity it suffices that $g$ is concave in $(Y,Z)$ for fixed $X$. Put $X=a+b+c$, $Y=b+c$, $Z=c$ with $a,b>0$, $c\ge0$. Exact computation (`n110_A16_blind_code/concave_certificate.py`) gives
$$-g_{YY}=\frac{N_1(a,b,c)}{(X+Y)^3(X^2-Z^2)(Y+Z)^3},\quad -g_{ZZ}=\frac{N_2(a,b,c)}{(X+Y)(X^2-Z^2)^3(Y+Z)^3},\quad g_{YY}g_{ZZ}-g_{YZ}^2=\frac{N_3(a,b,c)}{(X+Y)^4(X^2-Z^2)^4(Y+Z)^4},$$
where $N_1,N_2,N_3$ are homogeneous polynomials of degree $7,9,14$ with $26,45,99$ monomials, **all of whose coefficients are positive integers**, and each contains a monomial without $c$. (They are printed in `certificate_polynomials.txt`; e.g. $N_1=6a^3b^4+42a^3b^3c+\dots+2216bc^6+416c^7$.) So the Hessian in $(Y,Z)$ is negative definite on $\mathfrak c_+$. $\square$

**Lemma M.** $\displaystyle\int_{S(E)}g\,d\sigma=\frac{c_EI_{10}}{28}J>0$, where $I_{10}=\int_{-\pi/2}^{\pi/2}\cos^{10}\zeta\,d\zeta$ and $J=\frac{64}{63}-\frac{26\sqrt2}{105}=0.6656\ldots$

*Proof.* By (F1), and since cyclic permutations of $(X,Y,Z)$ preserve $\pi$, $\int g\,d\sigma=c_E\int_{S(\mathfrak t)}\pi\Upsilon^\sharp d\mathcal H^2=3c_E\int_{S(\mathfrak t)}\pi\Upsilon\,d\mathcal H^2$. Let $r=\cos\zeta$, $Z=\sin\zeta$, $d\mathcal H^2=\cos\zeta\,d\zeta d\vartheta$, $\Upsilon=r^7\tau(\vartheta)$. Then $\pi=r^2\cos2\vartheta\,(\frac{r^4}4\sin^22\vartheta-r^2Z^2+Z^4)$. With $I_{12}=\frac{11}{12}I_{10}$, $I_{14}=\frac{143}{168}I_{10}$,
$$\int\cos^{10}\zeta\Big(\tfrac{\cos^4\zeta}4\sin^22\vartheta+1-3\cos^2\zeta+2\cos^4\zeta\Big)d\zeta=\tfrac14I_{14}\sin^22\vartheta+I_{10}-3I_{12}+2I_{14}=\tfrac{I_{10}}{672}\big(143\sin^22\vartheta-32\big).$$
$\tau\cos2\vartheta$ is invariant under $\vartheta\mapsto-\vartheta$ and $\vartheta\mapsto\frac\pi2-\vartheta$, so $\int_{S(\mathfrak t)}\pi\Upsilon\,d\mathcal H^2=\frac{8I_{10}}{672}J$ with
$$J=\int_0^{\pi/4}\cos^22\vartheta\,\sin^2\vartheta\,(\cos^3\vartheta-\sin^3\vartheta)(143\sin^22\vartheta-32)\,d\vartheta=\tfrac{64}{63}-\tfrac{26\sqrt2}{105}$$
(elementary: a polynomial in $\cos\vartheta,\sin\vartheta$ of odd degree; exact evaluation in `concave_certificate.py`). $\square$

**3.4 End of the proof.** Let $y\in F_K$, $L=K_y$, and let $x\in\partial L\cap\mathfrak t$ be regular with a unique normal $\nu_x\in\mathfrak t$. $L$ and $g$ are $W$-invariant, so let $x\in\mathfrak c$. For $i<j$ the matrix $s_{ij}x=x-(x_i-x_j)(e_i-e_j)$ (entries $i,j$ exchanged) is in $L$, so $0\le\langle\nu_x,x-s_{ij}x\rangle=(x_i-x_j)(\nu_i-\nu_j)$: $\nu_x\in\overline{\mathfrak c}$. If $\nu_x$ is regular, then $\nu_x\in\mathfrak c$, and by Lemma C and Euler's relation $\langle x,\nabla g(x)\rangle=g(x)$
$$g(\nu_x)\le g(x)+\langle\nu_x-x,\nabla g(x)\rangle=\langle\nu_x,\nabla g(x)\rangle .\tag{3.6}$$
By 3.1 this holds for almost every $y$ and almost every $x\in\partial K_y$. The left side is integrable by (3.3) (applied to $|g|$ too), the right side because $V=\pi^2\nabla g$ is locally bounded. By (3.3), (3.6), (3.1), the divergence theorem for the Lipschitz field $V$ on the convex body $K_y\cap\mathfrak t\subset\mathbb R^3$, the invariance of $\pi$ and $K_y\cap\mathfrak t$ under cyclic permutations, and Lemma A (with $\Delta\Upsilon=r^5h(\vartheta)$):
$$\frac{c_2}{\kappa_{14}}\int_{S(E)}g\,d\sigma=\int_{F_K}\!\int_{\partial K_y}g(\nu_x)\,dS\,dy\ \le\ c_E\int_{F_K}\!\int_{\partial K_y\cap\mathfrak t}\langle\nu_x,V\rangle\,d\mathcal H^2dy=c_E\int_{F_K}\!\int_{K_y\cap\mathfrak t}\pi\,\Delta\Upsilon^\sharp\,dx\,dy$$
$$=3c_E\int_{\mathfrak t}f\,\pi\,\Delta\Upsilon\,dx=\frac{c_1}{\kappa_{14}}\,3c_E\int_{B\cap\mathfrak t}\pi\,\Delta\Upsilon\,dx=\frac{c_1}{\kappa_{14}}\,c_E\int_{S(\mathfrak t)}\langle x,V\rangle\,d\mathcal H^2=\frac{c_1}{\kappa_{14}}\,c_E\int_{S(\mathfrak t)}\pi^2g\,d\mathcal H^2=\frac{c_1}{\kappa_{14}}\int_{S(E)}g\,d\sigma .$$
By Lemma M, $c_2\le c_1$. With $c_1\le c_2$: $c_1=c_2$, so $P_K\equiv M_K$ is constant on $S^{d-1}$, and $K$ is a ball by (F4). $\square$

Theorem 58: **PROVED**, level 1, no extra hypothesis; computer algebra is used only for the signs of the integer coefficients in Lemma C (and, for convenience, the elementary integral $J$).

**3.5 Remarks.** (1) *Stronger local version.* Only two facts were used before (F4): $P_K=c_2$ on $S(E)$, and $M_K(u)=c_1$ for $u\in S(E)$ with $-u\in Gu$. They imply $c_1=c_2$ and equality in (3.6) a.e.; the Hessian of $g$ transversal to the radial direction is negative definite on $\mathfrak c$, so $\nu_x=x/|x|$ a.e., the radial function of $K_y$ is constant, and $K$ is invariant under $O(E)$.
(2) *Where $g$ comes from.* If $g(x)=\int|\langle x,v\rangle|d\lambda(v)$ for a signed measure $\lambda$ on $S(E)$, then $\int(P_L(v)-A_L(v,0))d\lambda(v)=\frac12\int_{\partial L}(g(\nu_x)-\langle\nu_x,\nabla g(x)\rangle)dS$. For invariant $L$ the pair $(x,\nu_x)$ lies in one Weyl chamber, so concavity on the chamber suffices; $g$ need not be (and is not) concave across the walls, and only therefore its mean can be positive. By (3.2), $\lambda$ is supported on the orbits of the symmetric directions if and only if $\pi g$ is the antisymmetrisation of a function of $(X,Y)$ alone; for given boundary values $g_0(X,Y)=g(X,Y,0)$ this is the function $\Upsilon=(X^2-Y^2)X^2Y^2g_0$. Here $g_0=(X^3-Y^3)/X^2$ $(X\ge Y\ge0)$; the choice $g_0=X-\gamma Y^3/X^2$ passes the same coefficient test for $\gamma=\frac14,\frac12,1,2,3,4$.

---

# Section 4. Corollary 62

*Proof.* Decompose the action by Dadok's theorem as in Section 2: $K$ is, after an isometry of $E$, invariant under $G_1\times\dots\times G_k$, $k\ge1$, $G_i\subset O(E_i)$ irreducible polar, trivial on $E_i^\perp$. If some $W_i$ is not in the longer list ($A_r$, $r\ge3$; $D_{2j+1}$, $j\ge2$; $E_6$), $K$ is a ball by the statement that may be used (Corollary 50). Otherwise suppose that some factor, say $G_1$, has $W_1$ of type $A_3$ and that its multiplicity is not $1$ or $4$. (All reflections of $A_3$ are conjugate, so there is one multiplicity $m=\dim G_1x-\dim G_1x'$, $x$ regular, $x'$ generic on a reflection hyperplane.) By Dadok (Trans. Amer. Math. Soc. 288 (1985), 125–137) the orbits of $G_1$ are, up to an isometry of $E_1$, those of the isotropy representation of an irreducible symmetric space of non-compact type, whose restricted root system has the Weyl group $W_1$ and the root multiplicities $m$. The irreducible symmetric spaces of non-compact type with restricted root system $A_3$ are (Helgason, *Differential Geometry, Lie Groups, and Symmetric Spaces*, Ch. X, Table VI, and the complex simple groups) $SL(4,\mathbb R)/SO(4)$, $SL(4,\mathbb C)/SU(4)$, $SU^*(8)/Sp(4)$, with $m=1,2,4$ (in other notation $SO_0(3,3)$, $SO(6,\mathbb C)$ for the first two). So $m=2$, and up to an isometry (the invariant scalar product of an irreducible representation is unique up to a factor) the orbits of $G_1$ are the orbits of $SU(4)$ acting by conjugation on the traceless Hermitian $4\times4$ matrices, $\dim E_1=15$. Hence $K$ is $SU(4)$-invariant in the sense of Theorem 58, with $E_1$ and $F=E_1^\perp$, and $K$ is a ball. $\square$

Corollary 62: **PROVED** (given the statements that may be used, Dadok's theorem and Cartan's classification), level 1, no extra hypothesis.

---

# Section 5. Checks; what was not checked

- `n110_A16_blind_code/concave_certificate.py` (exact arithmetic, sympy, about 10 s): formula (3.5), $\Delta\pi=0$, Euler's relation, the three numerators $N_1,N_2,N_3$ and the signs of all 170 coefficients, $J$; a second, independent check of the three identities by hand-made jets with rational numbers at 200 random points. Printed polynomials: `certificate_polynomials.txt`.
- `n110_A16_blind_code/sanity_check.py` (floating point, NOT part of the proof): (3.4) by Monte Carlo in $E=\mathbb R^{15}$ for a function without the symmetry $x\mapsto-x$ and four directions (ratios $30.556$ to $30.570$, standard error $0.008$; exact ratio for $f=1$: $30.5578$); $\int\langle\nu,\nabla g\rangle dS$ against $3c_E\int\pi\Delta\Upsilon$ for a non-symmetric star body ($0.018943$ and $0.018944$); the mean of $g$; (3.6) for $8\cdot10^6$ random pairs of the chamber (never violated).
- Theorem 49 (b): direct evaluation of $V_\varphi$ from its definition for the example in $d=3$ and seven directions: $2.0000$ (deviations below $10^{-5}$), as predicted by $2N^2$, $N=1$.
- Used as quoted, not re-proved: (F1)-(F4), the theorems of Dadok and Cartan, Helgason's table, Theorems 19, 20, 21, 39.
- Order of the constants: there is nothing to choose; $g$ is one explicit function, and $c_1,c_2$ are given.

Finished: 2026-12-30 09:20 PST
