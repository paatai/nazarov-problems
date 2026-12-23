Curated by Paata Ivanisvili

# N115, constructor A: origin-symmetric convex bodies in $\mathbb R^3$ are not determined by the perimeters of their central sections

Slug: central-section-perimeters-2. Pass of 22 December 2026. Status: **complete answer to N115 (Gardner, Problem 7.6, uniqueness form): NO.**

---

## 0. Claims

> **Theorem 1.** (a) There are an origin-symmetric convex body $K_1\subset\mathbb R^3$ with $C^\infty$ boundary of positive Gauss curvature and a
> rotation $U$ with $K_2:=UK_1\neq K_1$ such that $\mathrm{per}(K_1\cap u^\perp)=\mathrm{per}(K_2\cap u^\perp)$ for every $u\in S^2$.
>
> (b) There are origin-symmetric convex bodies $K_1,K_2\subset\mathbb R^3$ with $C^\infty$ boundaries of positive Gauss curvature such that $K_1$ is a body of
> revolution, $K_2$ is not a body of revolution, and $\mathrm{per}(K_1\cap u^\perp)=\mathrm{per}(K_2\cap u^\perp)$ for every $u\in S^2$.
>
> In (a) and in (b) there are uncountably many such pairs, and $K_1,K_2$ can be taken arbitrarily close to each other in $C^m$, for every $m$.

This answers negatively Problem 4 of [ANRY23, §7] (= [Gar06, Problem 7.6], in the form with two bodies), and Question 1 of [RYZ13] for $n=3$, $k=2$, $i=1$.

**Ledger.**

| Item | Tag |
|---|---|
| Lemmas 1.1, 2.1–2.3 (perimeter map, weighted Funk transforms, tame estimates) | [proved] |
| Proposition 3.1 (a change of sign of a finite determinant gives pairs) | [proved], uses the Nash–Moser theorem in the form of [Ham82] |
| Lemma 4.1 (mode-$j$ equation of a body of revolution), Lemma 4.2 (mode 0) | [proved] |
| Lemma 5.1 (the mode-4 equation from the equator) | [proved] |
| Lemmas 6.1–6.4 (kernel $\kappa$, a priori decay, infinite cylinder, the solution $A_*$) | [proved] |
| Lemma 8.1 (spherical ends: two exact orthogonality relations) | [proved] |
| Lemmas 9.1, 9.2, Proposition 9.3 (the bordered determinant changes sign for long bodies) | [proved] |
| Theorem 1 | [proved] |
| §12: numerical example (aspect ratio 3), the determinant for $c=6,12$ | [numerical], not used in the proofs |

**Idea in six lines.** The linearization of the perimeter map at a body of revolution is an elliptic operator of the type of the Funk transform; it splits into
the modes $\cos j\chi$, and each block has index 0. If the determinant of one block changes sign along a path of bodies of revolution, the nonlinear equation
has nontrivial small solutions somewhere on the path (Lyapunov–Schmidt, Nash–Moser, degree). The sign changes in the mode $\cos4\chi$ for long bodies: a cylinder of
length $2c$ with spherical ends whose side is bent by $c^{-2}$ times a concave function with second derivative $-\psi$. On the infinite cylinder the mode-4 equation has a
2-dimensional space of decaying solutions $a(v)$; the two regularity conditions at the pole become, as $c\to\infty$, $\int a=0$ and $\int\psi a=0$. The solution $A_*$ with
$\int A_*=0$ changes sign, so $\int\psi A_*$ can have either sign for $\psi\ge0$.

**Conventions.** $C$ denotes constants that may change; dependence is stated. $\mathbb N_0=\{0,1,\dots\}$. $L(s)=1+\log^+s$. For functions on $(0,\infty)$, $(f*g)(\sigma)=\int_0^\sigma f(\sigma-t)g(t)\,dt$.
$T_j$ is the Chebyshev polynomial, $T_j(\cos x)=\cos jx$; $\mathsf T_\omega$ (sans serif) is the operator (1.3).

---

## 1. Gauge functions and the perimeter map

Let $\mathcal G$ be the set of even functions $\Gamma\in C^\infty(\mathbb R^3\setminus\{0\})$, positive, positively homogeneous of degree 1, with $D^2\Gamma(\theta)[\eta,\eta]>0$ for $|\theta|=1$, $0\ne\eta\perp\theta$.
Then $K_\Gamma=\{\Gamma\le1\}$ is an origin-symmetric convex body with $C^\infty$ boundary of positive Gauss curvature, and every such body arises in this way ($\Gamma$ is its gauge function).
$\mathcal G$ is convex, and if $\Gamma\in\mathcal G$ and $g$ is an even smooth function on $S^2$, small in $C^2$, then $\Gamma+g\in\mathcal G$. Here and below a function on $S^2$ is identified with its homogeneous extension of degree 1.

For $u\in S^2$ let $C_u=S^2\cap u^\perp$, parametrized by arc length, $\theta(t)$, $0\le t\le2\pi$. The boundary of $K_\Gamma\cap u^\perp$ is $t\mapsto\theta(t)/\Gamma(\theta(t))$, so
$$\mathrm{per}_\Gamma(u):=\mathrm{per}(K_\Gamma\cap u^\perp)=\int_0^{2\pi}\frac{\sqrt{\Gamma^2+\Gamma_t^2}}{\Gamma^2}\,dt,\qquad \Gamma=\Gamma(\theta(t)),\ \Gamma_t=\tfrac{d}{dt}\Gamma(\theta(t)).\tag{1.1}$$
Let $\mathsf S=\{(\theta,\eta)\in S^2\times S^2:\theta\perp\eta\}$ be the unit tangent bundle (diffeomorphic to $SO(3)$), and for an even positive $\Gamma$, smooth and homogeneous of degree 1, let
$$\omega_\Gamma(\theta,\eta)=\frac{D^2\Gamma(\theta)[\eta,\eta]}{\big(\Gamma(\theta)^2+(d\Gamma(\theta)\eta)^2\big)^{3/2}},\tag{1.2}$$
$$\mathsf T_\omega g(u)=\int_{C_u}\omega(\theta(t),\theta'(t))\,g(\theta(t))\,dt .\tag{1.3}$$

**Lemma 1.1.** (i) $\frac d{ds}\mathrm{per}_{\Gamma+sg}\big|_{s=0}=-\mathsf T_{\omega_\Gamma}g$; hence, if $\Gamma+sg>0$ for $0\le s\le1$, $\mathrm{per}_{\Gamma+g}-\mathrm{per}_\Gamma=-\int_0^1\mathsf T_{\omega_{\Gamma+sg}}g\,ds$.
(ii) On the section curve of $K_\Gamma$ let $\kappa$ be the curvature, $ds$ the length element, and $\delta n$ the outward normal velocity of the section curves of $K_{\Gamma+sg}$ at $s=0$. Then $\omega_\Gamma g\,dt=-\kappa\,\delta n\,ds$ pointwise.

*Proof.* Put $E(y,p)=(y^2+p^2)^{1/2}y^{-2}$. Then $E_y=-(y^2+2p^2)y^{-3}(y^2+p^2)^{-1/2}$, $E_p=p\,y^{-2}(y^2+p^2)^{-1/2}$, and a direct computation gives
$E_y-\frac d{dt}E_p=-(\Gamma+\Gamma_{tt})(\Gamma^2+\Gamma_t^2)^{-3/2}$ at $y=\Gamma,p=\Gamma_t$. Since $\theta''=-\theta$ and $\Gamma$ is homogeneous of degree 1, $\Gamma_{tt}=D^2\Gamma(\theta)[\theta',\theta']-\Gamma$. This gives (i).
(ii) With $r=1/\Gamma$: $\delta r=-g\Gamma^{-2}$, $\delta n\,ds=r\,\delta r\,dt$, and $\kappa=(r^2+2r_t^2-rr_{tt})(r^2+r_t^2)^{-3/2}$ with $r^2+2r_t^2-rr_{tt}=r^3(\Gamma+\Gamma_{tt})$, $r^2+r_t^2=\Gamma^{-4}(\Gamma^2+\Gamma_t^2)$. Multiply. $\square$

## 2. Weighted Funk transforms

$H^s$ is the Sobolev space of even functions on $S^2$, with norm $\|\cdot\|_s$; $\mathcal W$ is the space of $\omega\in C^\infty(\mathsf S)$ with $\omega(\pm\theta,\pm\eta)=\omega(\theta,\eta)$ (all four choices of signs). For even $\Gamma$, $\omega_\Gamma\in\mathcal W$.
$R=\mathsf T_1$ is the Funk transform: $RY=2\pi P_l(0)Y$ for spherical harmonics $Y$ of degree $l$. For even $l$, $|P_l(0)|\asymp(1+l)^{-1/2}$, so $R:H^s\to H^{s+1/2}$ is an isomorphism for every $s$; $R=0$ on odd functions.

**Lemma 2.1.** There is an integer $m_0$ with $\|\mathsf T_\omega g\|_{1/2}\le C\|\omega\|_{C^{m_0}(\mathsf S)}\|g\|_0$.

*Proof.* The map $(\theta,\eta)\mapsto(u,\theta)$, $u=\theta\times\eta$, identifies $\mathsf S$ with the compact submanifold $I=\{u\perp\theta\}$ of $S^2\times S^2$. Extend $\omega$ from $I$ to $\tilde\omega\in C^{m_0}(S^2\times S^2)$ by a bounded linear operator (constant along the fibres of a tubular neighbourhood,
times a cut-off), and expand $\tilde\omega=\sum c_{\alpha\beta}Y_\alpha(u)Y_\beta(\theta)$ in spherical harmonics; $|c_{\alpha\beta}|\le C\|\omega\|_{C^{m_0}}(1+l_\alpha+l_\beta)^{-m_0}$. Then $\mathsf T_\omega g=\sum c_{\alpha\beta}Y_\alpha R(Y_\beta g)$. Now $R:L^2\to H^{1/2}$ is bounded, multiplication by $Y_\alpha$ on $H^{1/2}$ has
norm $\le C\|Y_\alpha\|_{C^1}\le C(1+l_\alpha)^{2}$, and $\|Y_\beta\|_\infty\le C(1+l_\beta)^{1/2}$. The series converges if $m_0$ is large. $\square$

**Lemma 2.2.** Let $\omega\in\mathcal W$, $\omega>0$. (i) $\mathsf T_\omega:H^0\to H^{1/2}$ is a Fredholm operator of index 0, and if $g\in H^0$, $\mathsf T_\omega g\in C^\infty$, then $g\in C^\infty$. (ii) If $\mathcal K\subset\mathcal W$ is a compact set (in $C^\infty$) of positive weights, then there are $C$ and a
$C^{m_0}$-neighbourhood $\mathcal U$ of $\mathcal K$ in $\mathcal W$ with $\|g\|_0\le C(\|\mathsf T_\omega g\|_{1/2}+\|g\|_{-1})$ for $\omega\in\mathcal U$, $g\in H^0$.

*Proof.* Let $\Lambda$ be the operator with eigenvalue $l$ on harmonics of degree $l$. On even functions $R=e^{i\pi\Lambda/2}q(\Lambda)$ with $q(l)=2\sqrt\pi\,\Gamma(\frac{l+1}2)/\Gamma(\frac l2+1)>0$, an elliptic symbol of order $-1/2$. Extend $\omega$ as in Lemma 2.1, evenly in $u$ and in $\theta$. Then
$$A_\omega:=R^{-1}\mathsf T_\omega=\sum c_{\alpha\beta}\;q(\Lambda)^{-1}\big(e^{-i\pi\Lambda/2}Y_\alpha e^{i\pi\Lambda/2}\big)q(\Lambda)\,Y_\beta ,$$
with rapidly decreasing $c_{\alpha\beta}$ and even $Y_\alpha,Y_\beta$. By Egorov's theorem $e^{-i\pi\Lambda/2}Y_\alpha e^{i\pi\Lambda/2}$ is a pseudodifferential operator of order 0 with principal symbol $Y_\alpha$ at the end point of the geodesic of length $\pi/2$ which starts at $\theta$ in the direction $\pm\xi/|\xi|$, that is $Y_\alpha(\xi/|\xi|)$. Hence $A_\omega$ is a
pseudodifferential operator of order 0 with principal symbol $\tilde\omega(\xi/|\xi|,\theta)=\omega(\theta,\eta)$, $\eta\perp\xi$, which is positive (compare [Qui80], [GS77]). So $A_\omega$ is elliptic, which gives the Fredholm property and the regularity; the index is constant along $(1-s)+s\omega$, $0\le s\le1$, so it is $0$. The estimate in (ii) holds for a fixed $\omega$; by
Lemma 2.1 it holds with $2C$ in a $C^{m_0}$-neighbourhood, and $\mathcal K$ is compact. $\square$

**Lemma 2.3.** Let $X_1,X_2,X_3$ be the vector fields on $S^2$ and on $\mathsf S$ that generate the rotations about the coordinate axes. Then $X_i\mathsf T_\omega g=\mathsf T_\omega X_ig+\mathsf T_{X_i\omega}g$.

*Proof.* $(\mathsf T_\omega g)(Au)=\int_{C_u}\omega(A\theta,A\theta')g(A\theta)\,dt$ for $A\in SO(3)$. Differentiate in $A$. $\square$

**Symmetries.** Fix the axis $e_3$ and cylindrical coordinates $(\rho,\chi,z)$; $R_\beta$ is the rotation by $\beta$ about $e_3$ and $\Sigma$ is the reflection $\chi\mapsto-\chi$. $\mathcal G_{\rm rev}$ is the set of $\Gamma\in\mathcal G$ invariant under all $R_\beta$. For $j\in2\mathbb N_0$ let
$$\mathcal M_j=\{g\in L^2(S^2):\ g=h(z)\cos j\chi,\ h\ \text{even}\}$$
(for even $j$ these functions are even). For $n\in2\mathbb N$ let
$$X_n^-=\overline{\textstyle\bigoplus_{m\ge0}}\ \mathcal M_{(2m+1)n}=\{g\in H^0: g\circ\Sigma=g,\ g\circ R_{\pi/n}=-g\},\qquad X_n^+=\overline{\textstyle\bigoplus_{m\ge0}}\ \mathcal M_{mn}=\{g\in H^0:g\circ\Sigma=g,\ g\circ R_{2\pi/n}=g\}.$$
If $\omega\in\mathcal W$ is invariant under $\Sigma$ and all $R_\beta$, then $\mathsf T_\omega$ maps $\mathcal M_j$ to $\mathcal M_j\cap H^{1/2}$. If $\omega$ is positive, each block $\mathsf T_\omega|\mathcal M_j$ is Fredholm of index 0: along $(1-s)+s\omega$ the index is constant, and $R|\mathcal M_j$ is invertible. Since $\ker\mathsf T_\omega$ is finite-dimensional, all but finitely many blocks are invertible.

## 3. Bifurcation from a change of sign

Let $X=X_n^-$ or $X_n^+$, and for $\Gamma\in\mathcal G_{\rm rev}$ and small smooth $g\in X$ let
$$F_\Gamma(g)=\tfrac12\big(\mathrm{per}_{\Gamma+g}-\mathrm{per}_{\Gamma-g}\big)\ \ (X=X_n^-),\qquad F_\Gamma(g)=\mathrm{per}_{\Gamma+g}-\mathrm{per}_\Gamma\ \ (X=X_n^+).$$
$F_\Gamma(g)\in X$: in the first case $(\Gamma\pm g)\circ R_{\pi/n}=\Gamma\mp g$, so $F_\Gamma(g)\circ R_{\pi/n}=-F_\Gamma(g)$; the other invariances are clear.

Let $\Gamma_\tau=\Gamma^0+\tau Q\in\mathcal G_{\rm rev}$ for $\tau$ in an open interval $I$, $\tau_1\in I$, and let $d=\dim\ker(\mathsf T_{\omega_{\Gamma_{\tau_1}}}|X)\ge1$. A *bordering* at $\tau_1$ consists of $f_1,\dots,f_d\in X\cap C^\infty$ and functionals $\ell_k(g)=\int_{S^2}g\psi_k$, $\psi_k\in X\cap C^\infty$, such that
$$B_\tau(g,\mu)=\Big(\mathsf T_{\omega_{\Gamma_\tau}}g+\sum_k\mu_kf_k,\ (\ell_k(g))_k\Big),\qquad B_\tau:X\times\mathbb R^d\to(X\cap H^{1/2})\times\mathbb R^d,\tag{3.1}$$
is bijective for $\tau=\tau_1$. Borderings exist (take $f_k$ spanning a complement of the range; smooth functions are dense), and one may take a union of borderings of the singular blocks $\mathcal M_j\subset X$. By Lemma 2.1, $B_\tau$ is bijective for $\tau$ near $\tau_1$. Define the matrix $S(\tau)$ by: $S(\tau)\varepsilon=\mu$
if $B_\tau(g,\mu)=(0,\varepsilon)$. The weight $\omega_{\Gamma_\tau}$ is a real-analytic function of $\tau$ with values in $C^{m_0}(\mathsf S)$, so $S$ is real-analytic. $\det S(\tau)=0$ if and only if $\mathsf T_{\omega_{\Gamma_\tau}}|X$ is not injective.

**Proposition 3.1.** Suppose that every neighbourhood of $\tau_1$ contains $\tau_-,\tau_+$ with $\det S(\tau_-)\det S(\tau_+)<0$. Then for every neighbourhood $I'$ of $\tau_1$ there is $r_0>0$ such that for every $r\in(0,r_0)$ there are $\tau\in I'$ and $g_r\in X\cap C^\infty$ with
$$F_{\Gamma_\tau}(g_r)=0,\qquad |(\ell_k(g_r))_k|=r,$$
and $g_r\to0$ in $C^\infty$ as $r\to0$.

*Proof.* *Step 1 (tame maps).* $\mathcal X=X\cap C^\infty$, graded by the norms $\|\cdot\|_k$, $k\in\mathbb N_0$, is a tame Fréchet space, since it is a closed direct summand of $C^\infty(S^2)$ (average over a finite group) [Ham82, II.1.3]. Let $\mathcal U\subset\mathbb R\times\mathcal X\times\mathbb R^d$ be a small neighbourhood of $(\tau_1,0,0)$, defined by a condition $\|g\|_{k_0}<\epsilon$ with a large $k_0$, and
$$\Phi:\mathcal U\to\mathbb R\times\mathcal X\times\mathbb R^d,\qquad\Phi(\tau,g,\mu)=\Big(\tau,\ -F_{\Gamma_\tau}(g)+\sum_k\mu_kf_k,\ (\ell_k(g))_k\Big).$$
By (1.1), $\mathrm{per}_{\Gamma_\tau+g}$ is obtained from $g$ by a linear map $g\mapsto(g,g_t)$ to functions on $\mathsf S$, composition with a smooth function, and integration over the fibres of $\mathsf S\to S^2$, $(\theta,\eta)\mapsto\theta\times\eta$. These are smooth tame maps [Ham82, II.2], so $\Phi$ is smooth tame. By Lemma 1.1,
$$D\Phi(\tau,g,\mu)(\hat\tau,\hat g,\hat\mu)=\Big(\hat\tau,\ \mathsf T_\omega\hat g+\sum\hat\mu_kf_k-\hat\tau\,\partial_\tau F_{\Gamma_\tau}(g),\ (\ell_k(\hat g))\Big),\tag{3.2}$$
with $\omega=\frac12(\omega_{\Gamma_\tau+g}+\omega_{\Gamma_\tau-g})$ if $X=X_n^-$ and $\omega=\omega_{\Gamma_\tau+g}$ if $X=X_n^+$. In both cases $\omega\in\mathcal W$ has the symmetries that make $\mathsf T_\omega$ map $X$ to $X$.

*Step 2 (tame inverses).* Let $\omega_1=\omega_{\Gamma_{\tau_1}}$ and $B_\omega(g,\mu)=(\mathsf T_\omega g+\sum\mu_kf_k,(\ell_k(g)))$. $B_{\omega_1}$ is invertible, and by Lemma 2.1 there is $\epsilon_1>0$ such that $B_\omega$ is invertible for $\|\omega-\omega_1\|_{C^{m_0}}<\epsilon_1$ ($\omega\in\mathcal W$ with the symmetries), with
$$\|g\|_0+|\mu|\le C(\|f\|_{1/2}+|\varepsilon|),\qquad(f,\varepsilon)=B_\omega(g,\mu).\tag{3.3}$$
If $f$ is smooth, so is $g$ (Lemma 2.2). *Claim:* for $k\in\mathbb N$ and smooth $f$,
$$\|g\|_k+|\mu|\le C_k\big(\|f\|_{k+1/2}+|\varepsilon|+\|\omega\|_{C^{m_0+k}}(\|f\|_{1/2}+|\varepsilon|)\big).\tag{3.4}$$
Let $X^J=X_{i_1}\cdots X_{i_k}$. By Lemma 2.3, $\mathsf T_\omega X^Jg=X^Jf-\sum_i\mu_iX^Jf_i-\sum\mathsf T_{X^{J'}\omega}X^{J''}g$, where the last sum is over the splittings of $J$ into $J',J''$ with $|J''|<k$. By Lemma 2.2(ii) (applied to the even function $X^Jg$; decrease $\epsilon_1$) and Lemma 2.1,
$$\|g\|_k\le C\Big(\|f\|_{k+1/2}+|\mu|+\|g\|_{k-1}+\sum_{i<k}\|\omega\|_{C^{m_0+k-i}}\|g\|_i\Big).$$
By interpolation, $\|\omega\|_{C^{m_0+k-i}}\|g\|_i\le C(\|\omega\|_{C^{m_0+k}}\|g\|_0)^{1-i/k}(\|\omega\|_{C^{m_0}}\|g\|_k)^{i/k}\le\delta\|g\|_k+C_\delta\|\omega\|_{C^{m_0+k}}\|g\|_0$ and $\|g\|_{k-1}\le\delta\|g\|_k+C_\delta\|g\|_0$. With small $\delta$ and (3.3) we get (3.4). For $\omega$ as in (3.2), $\|\omega\|_{C^{m_0+k}}\le C_k(1+\|g\|_{m_0+k+4})$.
So the family of inverses of $D\Phi$ on $\mathcal U$ satisfies tame estimates; it is continuous (use $B_{\omega}^{-1}-B_{\omega'}^{-1}=B_\omega^{-1}(B_{\omega'}-B_\omega)B_{\omega'}^{-1}$ and (3.4)), hence smooth tame [Ham82, II.3.1.1]. By the Nash–Moser theorem [Ham82, III.1.1.1] $\Phi$ is a bijection from a neighbourhood of $(\tau_1,0,0)$ onto a neighbourhood of
$(\tau_1,0,0)$, with a smooth tame inverse.

*Step 3 (reduced equation).* Hence there are $\epsilon_2>0$ and smooth maps $(\tau,\varepsilon)\mapsto \mathbf g(\tau,\varepsilon)\in\mathcal X$, $\mathbf m(\tau,\varepsilon)\in\mathbb R^d$ for $|\tau-\tau_1|<\epsilon_2$, $|\varepsilon|<\epsilon_2$ with
$$F_{\Gamma_\tau}(\mathbf g)=\sum_k\mathbf m_kf_k,\qquad(\ell_k(\mathbf g))_k=\varepsilon,\qquad\mathbf g(\tau,0)=0,\ \mathbf m(\tau,0)=0 .$$
Differentiating at $\varepsilon=0$ we get $D_\varepsilon\mathbf m(\tau,0)=S(\tau)$. If $\mathbf m(\tau,\varepsilon)=0$ then $g=\mathbf g(\tau,\varepsilon)$ satisfies $F_{\Gamma_\tau}(g)=0$ and $|(\ell_k(g))|=|\varepsilon|$.

*Step 4 (degree).* Choose $\tau_\pm\in I'$, $|\tau_\pm-\tau_1|<\epsilon_2$, with $\det S(\tau_-)\det S(\tau_+)<0$, and $r_0<\epsilon_2$ so small that $\varepsilon=0$ is the only zero of $\mathbf m(\tau_\pm,\cdot)$ in $|\varepsilon|\le r_0$. Let $0<r<r_0$. If $\mathbf m(\tau,\varepsilon)\ne0$ for all $\tau$ between $\tau_-$ and $\tau_+$ and all $|\varepsilon|=r$, then the Brouwer degree of
$\mathbf m(\tau,\cdot)$ on $\{|\varepsilon|<r\}$ with respect to $0$ does not depend on $\tau$; but it is $\mathrm{sign}\det S(\tau_\pm)$ at $\tau_\pm$, a contradiction. So there is a zero with $|\varepsilon|=r$, and $g_r=\mathbf g(\tau,\varepsilon)$ is as required; $g_r\to0$ since $\mathbf g(\tau,0)=0$ and $\mathbf g$ is continuous. $\square$

## 4. Bodies of revolution: the equation in the mode $j$

Let $\Gamma\in\mathcal G_{\rm rev}$. Then $\Gamma=\rho\,G(z/\rho)$ for $\rho>0$, with an even $G\in C^\infty(\mathbb R)$. Put $N=G-vG'$. At the point $\rho=1$, $z=v$, in the orthonormal frame $(e_\rho,e_\chi,e_z)$, $D^2\Gamma$ has the entry $N(v)$ in the direction $e_\chi$ and the block $G''(v)(-v,1)\otimes(-v,1)$ in the $(\rho,z)$ plane;
so $N>0$, $G''>0$. A continuous $g\in\mathcal M_j$ is written (homogeneous extension) as
$$g=\rho\,a(z/\rho)\cos j\chi ,\qquad a \text{ even},\ |a(v)|\le C(1+|v|).$$
If $g$ is smooth, then $a$ is smooth on $\mathbb R$. Put, for an even function $G\in C^{1,1}_{\rm loc}$ with $G,N>0$,
$$k_G(r;v)=\frac{N(v)+r\,G''(v)}{\big[G(v)^2+r\,(N(v)^2+G'(v)^2)\big]^{3/2}},\qquad \mathcal T_{G,j}a(P)=\int_0^Pk_G(P^2-v^2;v)\,a(v)\,T_j\!\Big(\frac vP\Big)\frac{dv}{\sqrt{P^2-v^2}},\quad P>0.\tag{4.1}$$
For $P>0$, $\beta\in\mathbb R$ let $u_{P,\beta}$ be a unit normal of the plane $z=P(x\cos\beta+y\sin\beta)$.

**Lemma 4.1.** $\mathsf T_{\omega_\Gamma}g(u_{P,\beta})=4(1+P^2)\cos(j\beta)\,\mathcal T_{G,j}a(P)$.

*Proof.* Replacing $\chi$ by $\chi+\beta$ and dropping the part of $\cos j(\chi+\beta)$ that is odd in $\chi$, we may take $\beta=0$. Parametrize the directions in the plane by $w(\chi)=(\cos\chi,\sin\chi,P\cos\chi)$, let $l^2=1+P^2$, and let $\Phi$ be the restriction of $\Gamma$ to the plane, with the orthonormal coordinates
$X=l x$, $y$. Since $|\det(w,w')|=l$, $dt=l|w|^{-2}d\chi$ and $D^2\Phi(w)[w',w']=l^2|w|^{-3}D^2\Gamma(\theta)[\theta',\theta']$. As $\Gamma(\theta)^2+(d\Gamma(\theta)\theta')^2=|\nabla\Phi|^2$ and $g(\theta)=g(w)/|w|$,
$$\omega_\Gamma g\,dt=l^{-1}D^2\Phi(w)[w',w']\,|\nabla\Phi(w)|^{-3}g(w)\,d\chi .$$
Put $v=P\cos\chi$, $r=P^2-v^2=P^2\sin^2\chi$. From $\Gamma(w(\chi))=G(P\cos\chi)$ and $w''=-w$: $D^2\Phi(w)[w',w']=G+\frac{d^2}{d\chi^2}G(P\cos\chi)=N+rG''$. Next, $\partial_y\Phi=N\sin\chi$ and $l\,\partial_X\Phi=G\cos\chi+P\sin^2\chi\,G'=N\cos\chi+PG'$, so
$l^2|\nabla\Phi|^2=(N\cos\chi+PG')^2+(1+P^2)N^2\sin^2\chi=N^2+2vNG'+P^2G'^2+rN^2=G^2+r(N^2+G'^2)$. Hence $\omega_\Gamma g\,dt=l^2k_G(r;v)a(v)\cos j\chi\,d\chi$. The four quarter circles give the same integral ($j$ is even), and $d\chi=dv/\sqrt{P^2-v^2}$ up to sign. $\square$

**The variable $t=v^2$.** For $j$ fixed put $b(t)=a(\sqrt t)/(2\sqrt t)$, $\sigma=P^2$, $r=\sigma-t$. Then
$$\mathcal T_{G,j}a(\sqrt\sigma)=\int_0^\sigma b(t)\,k_G(\sigma-t;\sqrt t)\,T_j(\sqrt{t/\sigma})\,(\sigma-t)^{-1/2}dt,\qquad T_4(\sqrt{t/\sigma})=1-\frac{8rt}{\sigma^2}=\frac{t^2-6tr+r^2}{\sigma^2}.\tag{4.2}$$
From now on $\mathcal T_G=\mathcal T_{G,4}$.

**Lemma 4.2 (mode 0).** Let $\Gamma_s\in\mathcal G_{\rm rev}$ depend continuously on $s\in[0,1]$ and let $g\in\mathcal M_0\cap C^\infty$, $\int_0^1\mathsf T_{\omega_{\Gamma_s}}g\,ds=0$. Then $g=0$. So $\mathsf T_{\omega_\Gamma}|\mathcal M_0$ is injective for $\Gamma\in\mathcal G_{\rm rev}$, and if $\Gamma,\Gamma'\in\mathcal G_{\rm rev}$ have $\mathrm{per}_\Gamma=\mathrm{per}_{\Gamma'}$, then $\Gamma=\Gamma'$.

*Proof.* Let $\bar k=\int_0^1k_{G_s}ds>0$. Then $\int_0^\sigma b(t)\bar k(\sigma-t;\sqrt t)(\sigma-t)^{-1/2}dt=0$ for all $\sigma>0$, $|b|\le Ct^{-1/2}$ for small $t$. Apply the operator $h\mapsto\frac d{d\sigma}\int_0^\sigma(\sigma-y)^{-1/2}h(y)dy$: $\pi\bar k(0;\sqrt\sigma)b(\sigma)+\int_0^\sigma b(t)m(\sigma-t,t)dt=0$ with $m$ bounded on compact sets. By Gronwall's inequality $b=0$.
The last statement is Lemma 1.1(i) with $\Gamma_s=\Gamma+s(\Gamma'-\Gamma)$. $\square$

## 5. The mode-4 equation from the equator

For $V>0$, $v_2\in(0,V]$, $C_*\ge1$ let $\mathfrak G(V,v_2,C_*)$ be the set of even $G\in C^{1,1}([-V,V])$ with $G\ge C_*^{-1}$, $N\ge C_*^{-1}$ on $[0,V]$, $\|G\|_{C^{1,1}}\le C_*$, and $G(v)=\mathfrak g(v^2)$ for $|v|\le v_2$ with $\|\mathfrak g\|_{C^4[0,v_2^2]}\le C_*$. We say $G_n\to G$ in $\mathfrak G(V,v_2,C_*)$ if
$G_n\to G$ in $C^1[0,V]$, $G_n''\to G''$ in $L^1(0,V)$, $\mathfrak g_n\to\mathfrak g$ in $C^4[0,v_2^2]$. A function $a\in C([0,V))$ *has data* $\alpha=(\alpha_0,\alpha_1)\in\mathbb R^2$ if $a(v)=\alpha_0+\alpha_1v^2+O(v^4)$ as $v\to0$; a smooth even function has data $(a(0),\frac12a''(0))$.

**Lemma 5.1.** Let $G\in\mathfrak G(V,v_2,C_*)$. (i) For every $\alpha\in\mathbb R^2$ there is exactly one $a\in C([0,V))$ with data $\alpha$ and $\mathcal T_Ga=0$ on $(0,V)$. It is linear in $\alpha$, and $|a|\le C|\alpha|$ with $C=C(V,v_2,C_*)$. (ii) If $G_n\to G$ in $\mathfrak G(V,v_2,C_*)$, $\alpha_n\to\alpha$, then the solutions $a_n$ converge to $a$ uniformly on $[0,V)$.

*Proof.* Put $M(r,t)=(t^2-6tr+r^2)k_G(r;\sqrt t)$. By (4.2) the equation is $\int_0^\sigma b(t)M(\sigma-t,t)(\sigma-t)^{-1/2}dt=0$, $0<\sigma<V^2$. Apply the injective operator $\frac1\pi\frac d{d\sigma}\int_0^\sigma(\sigma-s)^{-1/2}(\cdot)(s)\,ds$. By Fubini's theorem the equation is equivalent to $J_M[b]=0$, where
$$J_M[b](\sigma)=M(0,\sigma)b(\sigma)+\int_0^\sigma b(t)\,\widetilde M(\sigma-t,t)\,dt,\qquad\widetilde M(\varrho,t)=\frac1\pi\int_0^1\partial_rM(\varrho x,t)\frac{x\,dx}{\sqrt{x(1-x)}}.\tag{5.1}$$
Here $M(0,\sigma)=\sigma^2N(\sqrt\sigma)G(\sqrt\sigma)^{-3}$, and $\widetilde M$ is bounded on $\{\varrho,t\ge0,\varrho+t\le V^2\}$ by $C(V,C_*)$, and linear in $G''(\sqrt t)$.

*Near $\sigma=0$.* For $t\le v_2^2$, $k_G(r;\sqrt t)=K(r,t)$ with $K\in C^2$, $K(0,0)=k_0:=N(0)G(0)^{-3}>0$ (note $G'^2=4t\mathfrak g'^2$, $G''=2\mathfrak g'+4t\mathfrak g''$, $vG'=2t\mathfrak g'$). Write $K=k_0+k_1t+k_2r+K_2$ with $|K_2|\le C(t+r)^2$, $|\partial_rK_2|\le C(t+r)$. For $K\equiv k_0$,
$$J_M[b]=k_0E[b],\qquad E[b](\sigma)=\sigma^2b-3\int_0^\sigma tb\,dt+\tfrac34\int_0^\sigma(\sigma-t)b\,dt .$$
We have $E[t^{-1/2}]=\sigma^{3/2}(1-2+1)=0$ and $E[t^{1/2}]=\sigma^{5/2}(1-\frac65+\frac15)=0$. For $M=(t^2-6tr+r^2)r$, $\widetilde M=\frac12t^2-\frac92t\varrho+\frac{15}{16}\varrho^2$ and $J_M[t^{-1/2}]=\sigma^{5/2}(\frac15-\frac65+1)=0$; for $M=(t^2-6tr+r^2)t$, $J_M[t^{-1/2}]=E[t^{1/2}]=0$. The remaining parts of $J_M[(\alpha_0+\alpha_1t)/(2\sqrt t)]$ come from
$\alpha_1t^{1/2}(k_1t+k_2r)$ and $(\alpha_0+\alpha_1t)t^{-1/2}K_2$, and are bounded by $C|\alpha|\sigma^{7/2}$. Hence
$$\big|J_M[(\alpha_0+\alpha_1t)/(2\sqrt t)](\sigma)\big|\le C|\alpha|\sigma^{7/2}.\tag{5.2}$$
Let $b=(\alpha_0+\alpha_1t)/(2\sqrt t)+\tilde b$, $\|\tilde b\|:=\sup_{0<t\le\sigma_1}t^{-3/2}|\tilde b(t)|<\infty$. If $|h|\le H\sigma^{7/2}$, the equation $E[\tilde b]=h$ has exactly one solution with $\|\tilde b\|<\infty$: with $\mathcal B(t)=\int_0^t(t-s)\tilde b(s)ds$ it reads $t^2\mathcal B''-3t\mathcal B'+\frac{15}4\mathcal B=h$, whose homogeneous solutions are $t^{3/2},t^{5/2}$, so
$\mathcal B(t)=t^{5/2}\int_0^ts^{-7/2}h\,ds-t^{3/2}\int_0^ts^{-5/2}h\,ds$ and $|\tilde b|=|\mathcal B''|\le CHt^{3/2}$. Moreover, since $|K-k_0|\le C(t+r)$ and $|\partial_rK|\le C$, $|J_M[\tilde b]-k_0E[\tilde b]|\le C\big(\sigma^3|\tilde b(\sigma)|+\sigma^2\int_0^\sigma|\tilde b|dt\big)\le C\sigma^{9/2}\|\tilde b\|$. Therefore $J_M[b]=0$ on $(0,\sigma_1)$ is a fixed point equation for $\tilde b$ which is a contraction in $\|\cdot\|$
if $\sigma_1=\sigma_1(v_2,C_*)$ is small, and $\|\tilde b\|\le C|\alpha|$.

*For $\sigma\ge\sigma_1$* the equation $J_M[b]=0$ is a Volterra equation of the second kind with bounded kernel and $M(0,\sigma)\ge c>0$. This gives existence, uniqueness and the bound. (ii) follows from the same estimates: near 0 the coefficients converge, so the fixed points converge in $\|\cdot\|$; for $\sigma\ge\sigma_1$, $M_n(0,\cdot)\to M(0,\cdot)$ uniformly and
$\sup_\sigma\int_0^\sigma|\widetilde M_n-\widetilde M|(\sigma-t,t)dt\le C(\|G_n-G\|_{C^1}+\int_0^V|G_n''-G''|2v\,dv)\to0$. $\square$

## 6. The kernel $\kappa$, decay, and the infinite cylinder

### 6.1. The resolvent
Let $\kappa(r)=r^{-1/2}(1+r)^{-3/2}$ and let $\hat h(\lambda)=\int_0^\infty e^{-\lambda t}h(t)dt$. We have $\hat\kappa(0)=2$, $\hat\kappa(\lambda)\sim\sqrt{\pi/\lambda}$ as $\lambda\to\infty$.

**Lemma 6.1.** There is a completely monotone function $\kappa^\sharp$ on $(0,\infty)$ with $\kappa*\kappa^\sharp=1$ and $\lim_{t\to\infty}\kappa^\sharp(t)=\frac12$. With $\kappa_1=\kappa^\sharp-\frac12\ge0$,
$$\kappa_1(t)\le Ct^{-1/2}\ (0<t\le4),\qquad\kappa_1(t)\le C\,L(t)/t\ (t\ge1),\qquad|\kappa_1'(t)|\le\tfrac2t\kappa_1(\tfrac t2).\tag{6.1}$$

*Proof.* $\kappa$ is a product of completely monotone functions, so it is completely monotone and $\hat\kappa$ is a Stieltjes function. Then $1/\hat\kappa$ is a complete Bernstein function and $1/(\lambda\hat\kappa(\lambda))$ is a Stieltjes function [SSV12, Thms 6.2 and 7.3]; it tends to $0$ as $\lambda\to\infty$, so it is the Laplace transform of a completely monotone function
$\kappa^\sharp$, and $\kappa*\kappa^\sharp=1$ (see also [GLS90, Ch. 5]). $\lim_{t\to\infty}\kappa^\sharp=\lim_{\lambda\to0}1/\hat\kappa(\lambda)=\frac12$. For a nonincreasing $h\ge0$, $h(t)\le\frac et\hat h(\frac1t)$. So $\kappa^\sharp(t)\le e/\hat\kappa(1/t)\le Ct^{-1/2}$ for $t\le4$. Next, $\hat\kappa_1(\lambda)=\frac{2-\hat\kappa(\lambda)}{2\lambda\hat\kappa(\lambda)}$ and
$0\le2-\hat\kappa(\lambda)\le\int_0^\infty\min(1,\lambda r)\kappa(r)dr\le C\lambda L(1/\lambda)$ for $\lambda\le1$, so $\kappa_1(t)\le\frac et\hat\kappa_1(\frac1t)\le CL(t)/t$ for $t\ge1$. $\kappa_1$ is convex and nonincreasing, so $\frac t2|\kappa_1'(t)|\le\kappa_1(t/2)-\kappa_1(t)$. $\square$

For $\tau_0\ge0$ and a function $h$ on $(\tau_0,\sigma_*)$ put $\mathcal A_{\tau_0}h(\sigma)=\frac d{d\sigma}\int_{\tau_0}^\sigma\kappa^\sharp(\sigma-s)h(s)ds$. If $h(\sigma)=\int_{\tau_0}^\sigma\kappa(\sigma-t)\beta(t)dt$, then $\mathcal A_{\tau_0}h=\beta$. If $h$ is absolutely continuous on $[\tau_0,\sigma_*)$, then
$$\mathcal A_{\tau_0}h(\sigma)=\tfrac12h(\sigma)+\kappa_1(\sigma-\tau_0)h(\tau_0)+\int_{\tau_0}^\sigma\kappa_1(\sigma-s)h'(s)ds .$$
Let $\varrho=\sigma-\tau_0\ge4$ and $\sigma'=\frac12(\sigma+\tau_0)$. Since $\kappa_1(\varrho)h(\tau_0)=\kappa_1(\varrho)h(\sigma')-\int_{\tau_0}^{\sigma'}\kappa_1(\varrho)h'ds$ and, by (6.1), $|\kappa_1(\sigma-s)-\kappa_1(\varrho)|\le C(s-\tau_0)\varrho^{-2}L(\varrho)$ for $\tau_0\le s\le\sigma'$,
$$|\mathcal A_{\tau_0}h(\sigma)|\le\tfrac12|h(\sigma)|+\kappa_1(\varrho)|h(\sigma')|+C\frac{L(\varrho)}{\varrho^2}\int_{\tau_0}^{\sigma'}(s-\tau_0)|h'(s)|ds+\int_{\sigma'}^\sigma\kappa_1(\sigma-s)|h'(s)|ds.\tag{6.2}$$

**Lemma 6.2.** Let $\varphi\in C^1[0,\infty)$, $|\varphi(r)|\le\epsilon(1+r)^{-3/2}$, $|\varphi'(r)|\le\epsilon(1+r)^{-5/2}$. Then $\kappa^\sharp*(r^{-1/2}\varphi)=\varphi(0)+\int_0^{(\cdot)}e(s)ds$ with $|e(\varrho)|\le C\epsilon(1+\varrho)^{-2}L(\varrho)$.

*Proof.* $r^{-1/2}\varphi=\varphi(0)\kappa+\tilde h$, $\tilde h=r^{-1/2}(\varphi-\varphi(0)(1+r)^{-3/2})$; $\tilde h(0)=0$, $|\tilde h|\le C\epsilon\min(r^{1/2},r^{-2})$, $|\tilde h'|\le C\epsilon r^{-1/2}(1+r)^{-5/2}$. So $\kappa^\sharp*(r^{-1/2}\varphi)=\varphi(0)+\kappa^\sharp*\tilde h$ and $e=\mathcal A_0\tilde h$. For $\varrho\le4$, $|e|\le\frac12|\tilde h|+\int_0^\varrho\kappa_1(\varrho-r)|\tilde h'(r)|dr\le C\epsilon$ by (6.1). For $\varrho\ge4$ use (6.2) with $\tau_0=0$:
the four terms are $\le C\epsilon\varrho^{-2}$, $C\epsilon L\varrho^{-3}$, $C\epsilon L\varrho^{-2}$, $C\epsilon\varrho^{-3}\int_0^\varrho\kappa_1\le C\epsilon\varrho^{-3}L(\varrho)^2$. $\square$

### 6.2. A priori decay
Let $0<\sigma_*\le\infty$, $Z\ge1$, $\epsilon\ge0$, $C_0\ge1$, and let $G$ be such that $k(r;v)=k_G(r;v)$ satisfies

(H1) $|k(r;\sqrt t)|\le C_0(1+r)^{-3/2}$, $|\partial_rk(r;\sqrt t)|\le C_0(1+r)^{-5/2}$ for $0\le t<\sigma_*$, $0\le r<\sigma_*$;

(H2) for $Z^2\le t<\sigma_*$, $\varphi_t(r)=k(r;\sqrt t)-(1+r)^{-3/2}$ is continuous in $t$ and satisfies $|\varphi_t|\le\epsilon(1+r)^{-3/2}$, $|\varphi_t'|\le\epsilon(1+r)^{-5/2}$ for all $r\ge0$.

**Lemma 6.3.** There are $t_0\ge2Z^2$, $\epsilon_0>0$, $C$, depending only on $Z$ and $C_0$, such that if $\epsilon\le\epsilon_0$ and $a\in C([0,\sqrt{\sigma_*}))$ satisfies $\mathcal T_Ga=0$ on $(0,\sqrt{\sigma_*})$, then
$$|a(v)|\le C(1+v)^{-2}\sup_{[0,\sqrt{t_0}]}|a|\qquad(0\le v<\sqrt{\sigma_*}).$$
For $G\equiv1$, $\sigma_*=\infty$ one has in addition $|a(v)|\le C(1+v)^{-3}L(v)^2\sup_{[0,\sqrt{t_0}]}|a|$.

*Proof.* Let $t_0=2\tau_0$, $\tau_0\ge\max(Z^2,4)$ to be chosen. If $\sigma_*\le t_0$ there is nothing to prove; let $\sigma_*>t_0$ and $\sup_{[0,\sqrt{t_0}]}|a|=1$. So $|b(t)|\le\frac12t^{-1/2}$ for $t\le t_0$. For $t_0<\sigma_1<\sigma_*$ let $M=\sup_{t_0\le t\le\sigma_1}t^{3/2}|b(t)|<\infty$ and $M'=M+t_0$; then $|b(t)|\le M't^{-3/2}$ on $[\tau_0,\sigma_1]$. $C$ below depends only on $Z,C_0$.
By (4.2), for $\tau_0<\sigma<\sigma_1$,
$$\int_{\tau_0}^\sigma b(t)k(r;\sqrt t)r^{-1/2}dt=h_1+h_2+h_3,\qquad r=\sigma-t,\tag{6.3}$$
$$h_1=-\int_0^{\tau_0}b\,k\,r^{-1/2}dt,\qquad h_2=\frac8{\sigma^2}\int_0^{\tau_0}tb\,k\,r^{1/2}dt,\qquad h_3=\frac8{\sigma^2}\int_{\tau_0}^\sigma tb\,k\,r^{1/2}dt .$$
By (H2) and Lemma 6.2 (for each $t$), application of $\mathcal A_{\tau_0}$ to (6.3) gives
$$b(\sigma)(1+\varphi_\sigma(0))+\int_{\tau_0}^\sigma b(t)e_t(\sigma-t)dt=\mathcal A_{\tau_0}(h_1+h_2+h_3)(\sigma),\qquad|e_t(\varrho)|\le C\epsilon(1+\varrho)^{-2}L(\varrho).\tag{6.4}$$
*Bounds for $h_1,h_2$.* By (H1), $|(kr^{-1/2})'|\le Cr^{-3/2}(1+r)^{-3/2}$ and $|(kr^{1/2})'|\le Cr^{-1/2}(1+r)^{-3/2}$. If $\sigma\ge\frac32\tau_0$, then $r\ge\sigma/3$ for $t\le\tau_0$, hence, for $i=1,2$,
$$|h_i(\sigma)|\le C\tau_0^{1/2}\sigma^{-2},\qquad|h_i'(\sigma)|\le C\tau_0^{1/2}\sigma^{-3}\qquad(\sigma\ge\tfrac32\tau_0).$$
Also $\int_{\tau_0}^{2\tau_0}|h_1'|d\sigma\le\int_0^{\tau_0}|b(t)|\int_{\tau_0-t}^\infty|(kr^{-1/2})'|dr\,dt\le C\int_0^{\tau_0}t^{-1/2}(\tau_0-t)^{-1/2}(1+\tau_0-t)^{-3/2}dt\le C\tau_0^{-1/2}$, and similarly $\int_{\tau_0}^{2\tau_0}|h_2'|d\sigma\le C\tau_0^{-1/2}$. Let $\sigma\ge t_0=2\tau_0$; then $\varrho=\sigma-\tau_0\ge\sigma/2$, $\sigma'\ge\frac32\tau_0$, and (6.2) gives
$$|\mathcal A_{\tau_0}h_i(\sigma)|\le C\tau_0^{1/2}\sigma^{-2}L(\sigma)^2\qquad(i=1,2),\tag{6.5}$$
because $\int_{\tau_0}^{\sigma'}(s-\tau_0)|h_i'|ds\le\tau_0\cdot C\tau_0^{-1/2}+C\tau_0^{1/2}\int_{2\tau_0}^\infty s^{-2}ds\le C\tau_0^{1/2}$ and $\int_0^\varrho\kappa_1\le CL(\varrho)^2$.

*Bounds for $h_3$.* $h_3(\tau_0)=0$, $|h_3|\le CM'\sigma^{-2}\int_{\tau_0}^\sigma t^{-1/2}(1+\sigma-t)^{-1}dt\le CM'\sigma^{-5/2}L(\sigma)$, and, since $kr^{1/2}\to0$ as $r\to0$, $|h_3'|\le\frac2\sigma|h_3|+CM'\sigma^{-2}\int_{\tau_0}^\sigma t^{-1/2}r^{-1/2}(1+r)^{-3/2}dt\le CM'\sigma^{-5/2}$. By (6.2), for $\sigma\ge t_0$,
$$|\mathcal A_{\tau_0}h_3(\sigma)|\le CM'\big(\sigma^{-5/2}L(\sigma)^2+\sigma^{-2}L(\sigma)\tau_0^{-1/2}\big).\tag{6.6}$$
*The left side.* $|\varphi_\sigma(0)|\le\epsilon$ and $\int_{\tau_0}^\sigma|b||e_t|dt\le C\epsilon M'\int_{\tau_0}^\sigma t^{-3/2}(1+\sigma-t)^{-2}L\,dt\le C\epsilon M'\sigma^{-3/2}$.

Multiply (6.4) by $\sigma^{3/2}$, $t_0\le\sigma\le\sigma_1$: $M\le CL(t_0)^2+C(M+t_0)\big(t_0^{-1}L(t_0)^2+\epsilon\big)$. Choose $t_0$ large and then $\epsilon_0$ small (depending on $Z,C_0$): $M\le C$. Since $\sigma_1<\sigma_*$ is arbitrary, $|a(v)|=2v|b(v^2)|\le Cv^{-2}$ for $v\ge\sqrt{t_0}$. If $G\equiv1$, then $\varphi_t=0$ and (6.4)–(6.6) with the known bound $M'\le C$ give
$|b(\sigma)|\le C\sigma^{-2}L(\sigma)^2$. $\square$

### 6.3. The infinite cylinder
For $G\equiv1$ (the gauge function of the cylinder $\rho\le1$) $k_1(r;v)=(1+r)^{-3/2}$, so (H1), (H2) hold with $\epsilon=0$, $\sigma_*=\infty$. Let $\mathcal S$ be the set of $a\in C([0,\infty))$ which have data and satisfy $\mathcal T_1a=0$ on $(0,\infty)$. By Lemma 5.1 (for all $V$), $\mathcal S$ is 2-dimensional; $A_\alpha$ denotes the element with data $\alpha$. By Lemma 6.3
$|a(v)|\le C(1+v)^{-3}L(v)^2$ for $a\in\mathcal S$. Let $\mathsf m(a)=\int_0^\infty a(v)dv$.

**Lemma 6.4.** (i) $\mathsf m\not\equiv0$ on $\mathcal S$. So $\{a\in\mathcal S:\mathsf m(a)=0\}=\mathbb RA_*$ with $A_*\ne0$. (ii) $A_*$ takes positive and negative values on $(0,\infty)$, and it is not an affine function on $(0,\infty)$.

*Proof.* (i) For $a\in\mathcal S$ let $b=a(\sqrt t)/(2\sqrt t)$; $b\in L^1(0,\infty)$, $b=O(t^{-2}L^2)$ at infinity, $\hat b(0)=\int_0^\infty b\,dt=\mathsf m(a)$. By (4.2) $\mathcal T_1a=0$ means
$$\kappa*(t^2b)-6(r\kappa)*(tb)+(r^2\kappa)*b=0\quad\text{on }(0,\infty),\qquad\text{so}\qquad\hat\kappa\,\hat b''-6\hat\kappa'\hat b'+\hat\kappa''\hat b=0\quad(\lambda>0).\tag{6.7}$$
Let $b_0,b_1$ correspond to a basis of $\mathcal S$. $\hat b_0,\hat b_1$ are linearly independent solutions of (6.7), so $W=\hat b_0\hat b_1'-\hat b_1\hat b_0'\ne0$, and $W'=6(\hat\kappa'/\hat\kappa)W$, that is $W=C_W\hat\kappa^6$, $C_W\ne0$. As $\lambda\to0+$, $W\to64C_W\ne0$. If $\mathsf m\equiv0$ on $\mathcal S$, then $\hat b_i(0)=0$,
$|\hat b_i(\lambda)|\le\int_0^\infty\min(1,\lambda t)|b_i|dt\le C\lambda L(1/\lambda)^3$, $|\hat b_i'(\lambda)|\le\int_0^\infty te^{-\lambda t}|b_i|dt\le CL(1/\lambda)^3$, so $W\to0$, a contradiction. Hence $\mathsf m\neq0$ and its kernel on the 2-dimensional space $\mathcal S$ is a line.
(ii) $A_*$ is continuous, integrable, not identically $0$, and $\int_0^\infty A_*=0$. An affine integrable function on $(0,\infty)$ is $0$. $\square$

(Numerically, with $A_*=\mathsf m(A_{(0,1)})A_{(1,0)}-\mathsf m(A_{(1,0)})A_{(0,1)}$: $A_*(0)=0.3523$, one sign change at $v\approx0.82$, negative afterwards. This is not used.)

## 7. The bodies

### 7.1. Choice of the profiles
By Lemma 6.4 there are $Z\ge1$ and even functions $\psi_*,\xi\in C^\infty(\mathbb R)$ such that

- $\psi_*>0$ on $(-Z,Z)$, $\psi_*=0$ outside $(-Z,Z)$, $\int_0^\infty\psi_*A_*dv=0$;
- $\operatorname{supp}\xi\cap[0,\infty)$ is a compact subset of $(0,Z)$, $\int_0^\infty\xi\,dv=\int_0^\infty v\xi\,dv=0$, $\int_0^\infty\xi A_*dv=1$.

Indeed, take $Z$ so large that $A_*$ takes both signs on $(0,Z)$ and is not affine there. Start from any even smooth function that is positive exactly on $(-Z,Z)$ and add an even nonnegative bump, supported in $(-Z,Z)$ where $A_*$ has the right sign, to get $\int_0^\infty\psi_*A_*=0$. The function $\xi$ exists
because the functionals $\int\xi$, $\int v\xi$, $\int\xi A_*$ on $C_c^\infty(0,Z)$ are linearly independent. Let $\tau_*>0$ be such that
$$\psi_\tau:=\psi_*+\tau\xi>0\ \text{ on }(-Z,Z)\quad(|\tau|\le\tau_*).$$
The numbers $p_0=\int_0^\infty\psi_\tau dv$ and $p_1=\int_0^\infty v\psi_\tau dv$ do not depend on $\tau$. For $a\in\mathcal S$ put $\mathsf L_\tau(a)=\int_0^\infty\psi_\tau a\,dv$; so
$$\mathsf L_\tau(A_*)=\tau .\tag{7.1}$$

### 7.2. The exact profile $G_{c,\tau}$
Let $c$ be large, $\nu=1-p_1c^{-2}$, $\vartheta=p_0c^{-2}$. For $0\le v\le v_c$ ($v_c$ is defined below) let
$$G_{c,\tau}(v)=1+c^{-2}\int_0^v(v-s)\psi_\tau(s)ds,\qquad\text{so that }G_{c,\tau}(v)=\nu+\vartheta v\text{ for }Z\le v\le v_c .$$
So for $Z\le v\le v_c$ the surface $\rho G_{c,\tau}(z/\rho)=1$ is the cone $\nu\rho+\vartheta z=1$. Let $\Sigma_c$ be the sphere with centre $ce_3$ and radius $R_c=(1-\vartheta c)(\nu^2+\vartheta^2)^{-1/2}$; it is tangent to this cone along the circle $\rho=\rho_c$, $z=z_c$,
$$\rho_c=R_c\nu(\nu^2+\vartheta^2)^{-1/2},\quad z_c=c+R_c\vartheta(\nu^2+\vartheta^2)^{-1/2},\quad v_c:=z_c/\rho_c .$$
For $v>v_c$ let $\rho G_{c,\tau}(z/\rho)=1$ be the part $z>z_c$ of $\Sigma_c$ (along the meridian of this part $z/\rho$ increases strictly from $v_c$ to $\infty$ towards the pole); extend $G_{c,\tau}$ evenly. The surface is a long rotationally symmetric convex surface with spherical ends; it does not depend on $\tau$ for $v\ge Z$. As $c\to\infty$, $R_c=1+O(c^{-1})$, $v_c=c(1+O(c^{-1}))$.
$G_{c,\tau}\in C^{1,1}_{\rm loc}$; $G''_{c,\tau}=c^{-2}\psi_\tau$ on $[0,v_c)$. On the spherical part $\nabla\Gamma=\mathbf n/(\mathbf n\cdot x)$, where the outward normal $\mathbf n$ satisfies $\mathbf n\cdot x=c\,\mathbf n_z+R_c>0$ and has a positive $\rho$-component (off the axis), and $D^2\Gamma$ is positive on the tangent planes. So $N>0$ everywhere, $G''_{c,\tau}>0$ on $[0,Z)\cup(v_c,\infty)$ and $G''_{c,\tau}=0$ on $[Z,v_c)$.

**Lemma 7.1.** There are $c_0,C_0$ such that for $c\ge c_0$, $|\tau|\le\tau_*$: $\frac c2\le v_c\le2c$, and $G_{c,\tau}$ satisfies (H1), (H2) with $\sigma_*=v_c^2$ and $\epsilon=C_0/c$. For every $V$, $G_{c,\tau}\to1$ as $c\to\infty$ in $\mathfrak G(V,1,2)$ ($V\ge1$), uniformly in $\tau$.

*Proof.* The last claim is clear. On $[0,v_c]$: $1\le G\le C$, $0\le G'\le Cc^{-2}$, $1-p_1c^{-2}\le N\le1$, so the denominator of $k_G$ is at least $\big(\tfrac12(1+r)\big)^{3/2}$. For $v<Z$, $0\le N+rG''\le1+Cc^{-2}v_c^2\le C$, and $|\partial_rk|\le Cc^{-2}(1+r)^{-3/2}+C(1+r)^{-5/2}\le C(1+r)^{-5/2}$, because $r\le v_c^2\le4c^2$. For
$Z\le v\le v_c$, $k=\nu[(\nu+\vartheta v)^2+r(\nu^2+\vartheta^2)]^{-3/2}=\nu(\nu^2+\vartheta^2)^{-3/2}(w^2+r)^{-3/2}$ with $w=(\nu+\vartheta v)(\nu^2+\vartheta^2)^{-1/2}=1+O(c^{-1})$ and $\nu(\nu^2+\vartheta^2)^{-3/2}=1+O(c^{-2})$; this gives (H2) and (H1). $\square$

### 7.3. Smoothing
Fix $c\ge c_0$. For small $\delta>0$ there are even bounded functions $e_\delta$, not depending on $\tau$, supported in a set $\{z_1\le|v|\le v_c+\delta\}$ with a fixed $z_1\in(0,Z)$, such that
$$\int_0^\infty e_\delta dv=\int_0^\infty v\,e_\delta dv=0,\qquad\sup_\delta\|e_\delta\|_\infty<\infty,\qquad\|e_\delta\|_{L^1}\to0\ (\delta\to0),$$
and $G_{c,\tau}''+e_\delta$ is a positive $C^\infty$ function on $\mathbb R$ for $|\tau|\le\tau_*$. Indeed, let $[z_1',z_2']\subset(0,Z)$ contain $\operatorname{supp}\xi\cap[0,\infty)$. First change $G''_{c,\tau}$ only on $(z_2',v_c+\delta)$ (where it does not depend on $\tau$), by at most $\delta$ in $L^1$, so that it becomes smooth and positive (add a small positive function,
and smooth the jump at $v_c$ inside $(v_c-\delta,v_c+\delta)$); then restore the two moments by adding $c_1\phi_1+c_2\phi_2$ with fixed bumps $\phi_1,\phi_2\in C_c^\infty(0,Z)$ with different centres, $c_1,c_2=O(\delta)$; $\psi_\tau$ is bounded below on their supports. Put
$$G_{c,\tau,\delta}(v)=G_{c,\tau}(v)+\int_0^v(v-s)e_\delta(s)ds,\qquad\Gamma_{c,\tau,\delta}=\rho\,G_{c,\tau,\delta}(z/\rho).$$
Then $G_{c,\tau,\delta}=G_{c,\tau}$ for $v\le z_1$ and, by the moment conditions, for $v\ge v_c+\delta$. For small $\delta$, $N_{c,\tau,\delta}=N_{c,\tau}-\int_0^vse_\delta ds>0$ on $[0,v_c+1]$, hence everywhere. So **$\Gamma_{c,\tau,\delta}\in\mathcal G_{\rm rev}$ for $|\tau|\le\tau_*$, $0<\delta\le\delta_0(c)$** (near the axis it is the gauge function of the sphere $\Sigma_c$), and
it is affine in $\tau$: $\Gamma_{c,\tau,\delta}=\Gamma_{c,0,\delta}+\tau c^{-2}\rho\,q_\xi(z/\rho)$ with $q_\xi(v)=\int_0^v(v-s)\xi(s)ds$, which vanishes near $v=0$ and for $|v|\ge Z$. For fixed $c$ and $V=v_c+1$, $G_{c,\tau,\delta}\to G_{c,\tau}$ in $\mathfrak G(V,z_1,C(c))$ as $\delta\to0$, uniformly in $\tau$.

## 8. The spherical ends

Let $c'=c/R_c$, $B=\sqrt{c'^2-1}$ ($c$ large, so $c'>1$); then $v_c\ge c/R_c=c'>B$, $B=c(1+O(c^{-1}))$; $B$ depends only on $c$, not on $\tau$. For $P\ge v_c$ put $x=B/P\in(0,1)$, and
$$w_i(x)=x^{2i}\sqrt{1-x^2}\,\frac{B^2}{x^2+B^2},\qquad i=0,1 .$$

**Lemma 8.1.** Let $v_\sharp\ge v_c$, let $a\in C([v_\sharp,\infty))$, $|a(v)|\le C(1+v)$, and
$$\mathcal T^\sharp a(P)=(1+P^2)\int_{v_\sharp}^Pk_{G_{c,\tau}}(P^2-v^2;v)\,a(v)\,T_4\Big(\frac vP\Big)\frac{dv}{\sqrt{P^2-v^2}}\qquad(P>v_\sharp).$$
Then $\displaystyle\int_0^{B/v_\sharp}w_i(x)\,\mathcal T^\sharp a(B/x)\,dx=0$ for $i=0,1$.

*Proof.* Let $g=\rho a(z/\rho)\cos4\chi$ on $\{z/\rho>v_\sharp\}$. By the proof of Lemma 4.1 and Lemma 1.1(ii), $2\mathcal T^\sharp a(P)=\int\omega_\Gamma g\,dt=-\int\kappa\,\delta n\,ds$ over the arc $\{z/\rho>v_\sharp\}$ of the section of $\Sigma_c$ by the plane $z=Px$ (the arc consists of two quarter pieces, $0<\chi<\frac\pi2$ and $-\frac\pi2<\chi<0$).
Use the coordinates $X$, $(x,y,z)=ce_3+R_cX$. $\Sigma_c$ becomes the unit sphere $S$, the plane becomes $X_3+c'=PX_1$, at the distance $c'(1+P^2)^{-1/2}$ from the centre, so it cuts $S$ in a circle of radius $Y$,
$$Y^2=1-\frac{c'^2}{1+P^2}=\frac{B^2(1-x^2)}{x^2+B^2}.$$
The section of $\Sigma_c$ has radius $R_cY$, so $\kappa=(R_cY)^{-1}$; if $\eta(v)\cos4\chi$ is the normal velocity of the surface ($\eta$ is continuous and bounded), then $\delta n=Y^{-1}\eta\cos4\chi$, because $Y$ is the cosine of the angle between the normal of the sphere and the plane; $ds=R_c\,ds_S$. So $\int\kappa\,\delta n\,ds=Y^{-2}\int\eta\cos4\chi\,ds_S$.
With $\gamma=1/c'$ let
$$\mathsf B(X)=\frac{\big(\sqrt{1-\gamma^2}\,X_1,\ \sqrt{1-\gamma^2}\,X_2,\ X_3+\gamma\big)}{1+\gamma X_3}.$$
$\mathsf B$ maps $S$ onto $S$ and fixes $e_3$, it is conformal with the factor $\sqrt{1-\gamma^2}/(1+\gamma X_3)$, and it commutes with the rotations about $e_3$. On the plane, $1+\gamma X_3=\gamma PX_1$, so the first coordinate of $\mathsf B(X)$ is $\sqrt{1-\gamma^2}/(\gamma P)=B/P=x$: the circle is mapped to the circle $S\cap\{X_1=x\}$. A point of $\Sigma_c$ with $z/\rho=v$ and $\chi=0$ lies in the plane with $P=v$,
hence the latitude $z/\rho=v$ is mapped to a latitude at distance $B/v<1$ from the axis; since $e_3$ is fixed, the part $v>v_\sharp$ is mapped onto the part of the upper half of $S$ over the disc of radius $B/v_\sharp<1$. On the circle $\{X_1=x\}$ the length element is $\sqrt{1-x^2}(1-x^2-y^2)^{-1/2}dy$ ($y=X_2$). Therefore
$$\int\kappa\,\delta n\,ds=\frac{\sqrt{1-x^2}}{Y^2\sqrt{1-\gamma^2}}\int_{x^2+y^2<(B/v_\sharp)^2}\tilde\eta\big(\sqrt{x^2+y^2}\big)\cos4\chi\,dy ,$$
where $\tilde\eta=\eta\,(1+\gamma X_3)(1-x^2-y^2)^{-1/2}$ is a bounded continuous function of $\sqrt{x^2+y^2}$ and $\chi$ is the polar angle of $(x,y)$. Since $w_i(x)Y^{-2}\sqrt{1-x^2}=x^{2i}$, the integral in the lemma is a constant multiple of
$$\int\!\!\int_{x>0,\ x^2+y^2<(B/v_\sharp)^2}x^{2i}\,\tilde\eta\cos4\chi\,dy\,dx=\frac12\int_0^{B/v_\sharp}\tilde\eta(\varrho)\varrho^{2i+1}d\varrho\int_0^{2\pi}\cos^{2i}\chi\cos4\chi\,d\chi=0\qquad(i=0,1).\ \square$$

## 9. The sign changes for long bodies

### 9.1. The bordered operator
Let $I_k=\int_0^1x^k\sqrt{1-x^2}\,dx$ ($I_0=\frac\pi4$, $I_2=\frac\pi{16}$, $I_4=\frac\pi{32}$). Fix $\phi\in C^\infty([0,1))$ with compact support, constant near $0$, with
$$\int_0^1\phi\sqrt{1-x^2}\,dx=I_0,\qquad\int_0^1\phi\,x^2\sqrt{1-x^2}\,dx=I_2,\tag{9.1}$$
and $\chi_0\in C_c^\infty(0,\infty)$ with $\int_0^\infty A_*\chi_0dv=1$. For large $c$ define $f_c\in\mathcal M_4\cap C^\infty$ and the functional $\ell$ on $\mathcal M_4$ by
$$f_c(u_{P,\beta})=-4\,\phi(B/P)\cos4\beta,\qquad\ell(g)=\int_0^\infty a(v)\chi_0(v)dv\ \text{ for }g=\rho a(z/\rho)\cos4\chi .$$
($1/P=|u_3|(1-u_3^2)^{-1/2}$ at $u=u_{P,\beta}$, and $\phi$ is constant near $0$, so $f_c$ is smooth; it vanishes near $\pm e_3$. It depends only on $c$, not on $\tau$ and $\delta$. $\ell(g)=\int_{S^2}g\psi$ with a smooth $\psi\in\mathcal M_4$.) For $\Gamma\in\mathcal G_{\rm rev}$ let
$$\mathfrak B_\Gamma(g,\mu)=\big(\mathsf T_{\omega_\Gamma}g+\mu f_c,\ \ell(g)\big),\qquad\mathfrak B_\Gamma:\mathcal M_4\times\mathbb R\to(\mathcal M_4\cap H^{1/2})\times\mathbb R .$$
It is a Fredholm operator of index 0 (Section 2).

### 9.2. Three linear equations
Let $c$ be large, $0<\delta\le\delta_0(c)$, $\Gamma=\Gamma_{c,\tau,\delta}$, $v_\delta=v_c+\delta$, and let $(g,\mu)\in\mathcal M_4\times\mathbb R$ satisfy $\mathsf T_{\omega_\Gamma}g+\mu f_c=0$. Then $g$ is smooth (Lemma 2.2), $g=\rho a(z/\rho)\cos4\chi$, and $a$ has data $\alpha$. By Lemma 4.1
$$(1+P^2)\,\mathcal T_{G_{c,\tau,\delta}}a(P)=\mu\,\phi(B/P)\qquad(P>0).$$
$\phi(B/P)=0$ for $P\le v_c+1$ if $c$ is large, since $B/(v_c+1)\to1$. So on $[0,v_c+1)$, $a$ is the solution $a^\delta=a^\delta_{c,\tau,\alpha}$ of $\mathcal T_{G_{c,\tau,\delta}}a=0$ with data $\alpha$ given by Lemma 5.1. For $P>v_\delta$ split the integral at $v=v_\delta$; for $v>v_\delta$, $G_{c,\tau,\delta}=G_{c,\tau}$. Multiply by $w_i(x)$, integrate over $0<x<B/v_\delta$ and use Lemma 8.1 with $v_\sharp=v_\delta$:
$$D_i\,\alpha:=\int_0^{B/v_\delta}w_i(x)\Lambda(B/x)dx=\mu\int_0^1w_i\phi\,dx,\qquad\Lambda(P)=(1+P^2)\int_0^{v_\delta}k_{G_{c,\tau,\delta}}(P^2-v^2;v)a^\delta(v)T_4\Big(\frac vP\Big)\frac{dv}{\sqrt{P^2-v^2}},\quad i=0,1.\tag{9.2}$$
Define the linear map $\mathfrak M_{c,\tau,\delta}:\mathbb R^2\times\mathbb R\to\mathbb R^3$,
$$\mathfrak M_{c,\tau,\delta}(\alpha,\hat\mu)=\Big(c^2D_0\alpha-\hat\mu\!\int_0^1\!w_0\phi\,dx,\ \ c^2D_1\alpha-\hat\mu\!\int_0^1\!w_1\phi\,dx,\ \ \int_0^\infty a^\delta\chi_0dv\Big).$$
We have shown: **if $\mathsf T_{\omega_\Gamma}g+\mu f_c=0$, then $\mathfrak M_{c,\tau,\delta}(\alpha,c^2\mu)=(0,0,\ell(g))$.** Let $\mathfrak M_{c,\tau,0}$ be defined by the same formulas with $\delta=0$: $G_{c,\tau}$, $v_c$ and the solution $a^0$ for $G_{c,\tau}$. Let
$$\mathfrak M_\tau(\alpha,\hat\mu)=\Big(I_0\mathsf L_\tau(A_\alpha)+I_2\mathsf m(A_\alpha)-\hat\mu I_0,\ \ I_2\mathsf L_\tau(A_\alpha)+I_4\mathsf m(A_\alpha)-\hat\mu I_2,\ \ \int_0^\infty A_\alpha\chi_0dv\Big).$$

**Lemma 9.1.** For fixed large $c$, $\mathfrak M_{c,\tau,\delta}\to\mathfrak M_{c,\tau,0}$ as $\delta\to0$, uniformly in $|\tau|\le\tau_*$.

*Proof.* By Lemma 5.1(ii) with $V=v_c+1$, $a^\delta\to a^0$ uniformly on $[0,v_c+1)$, uniformly in $\tau$ and $|\alpha|\le1$ (argue with sequences $\delta_m\to0$, $\tau_m\to\tau$, $\alpha_m\to\alpha$). $G''$ is bounded on $[0,v_c+1]$ by a constant $C_c$, so $k_G(r;v)\le C_c(1+r)^{-1/2}$. With $P=B/x$, $dx=BP^{-2}dP$, the integrand of $D_i\alpha$ is bounded by
$C_c(1+P^2-v^2)^{-1/2}(P^2-v^2)^{-1/2}$ on $\{0<v<v_\delta<P\}$. The substitution $(v,P)=(v_\delta/v_c)(v',P')$ gives the fixed domain $\{0<v'<v_c<P'\}$ and an integrable majorant of the same form. The integrands converge almost everywhere along subsequences ($e_\delta\to0$ in $L^1$), so $D_i\to D_i|_{\delta=0}$ by dominated convergence. $\square$

**Lemma 9.2.** $\mathfrak M_{c,\tau,0}\to\mathfrak M_\tau$ as $c\to\infty$, uniformly in $|\tau|\le\tau_*$.

*Proof.* Let $|\alpha|\le1$. By Lemma 7.1, Lemma 6.3 and Lemma 5.1(i) (on $[0,\sqrt{t_0}+1]$) there is $C$, independent of $c,\tau,\alpha$, with
$$|a^0(v)|\le C(1+v)^{-2}\qquad(0\le v\le v_c),\tag{9.3}$$
and by Lemma 5.1(ii) $a^0\to A_\alpha$ uniformly on every $[0,V]$, uniformly in $\tau,\alpha$. This gives the convergence of the third component. By (9.1) and $w_i\to x^{2i}\sqrt{1-x^2}$ (uniformly), $\int_0^1w_i\phi\,dx\to I_{2i}$. It remains to show
$$c^2D_i\alpha\to I_{2i}\,\mathsf L_\tau(A_\alpha)+I_{2i+2}\,\mathsf m(A_\alpha).\tag{9.4}$$
Fix $V\ge Z$. *The part $v\le V$.* Let $P\ge v_c\ge c/2$, $r=P^2-v^2$. On $[0,V]$, $G,N=1+O_V(c^{-2})$, $G'=O(c^{-2})$, $G''=c^{-2}\psi_\tau$, so $N+rG''=(1+c^{-2}P^2\psi_\tau)(1+O_V(c^{-2}))$, $G^2+r(N^2+G'^2)=P^2(1+O_V(c^{-2}))$, $T_4(v/P)=1+O_V(c^{-2})$, and
$$(1+P^2)\,k_G(r;v)\,T_4\Big(\frac vP\Big)(P^2-v^2)^{-1/2}=\big(P^{-2}+c^{-2}\psi_\tau(v)\big)(1+O_V(c^{-2})).$$
As $P^{-2}=x^2B^{-2}=x^2c^{-2}(1+O(c^{-1}))$ and $B/v_c\to1$, the contribution of $v\le V$ to $c^2D_i\alpha$ tends to
$$\int_0^1x^{2i}\sqrt{1-x^2}\int_0^V(x^2+\psi_\tau(v))A_\alpha(v)dv\,dx=I_{2i}\int_0^V\psi_\tau A_\alpha dv+I_{2i+2}\int_0^VA_\alpha dv .$$
*The part $V<v<v_c$.* Here $G''=0$ and $k_G\le C(1+r)^{-3/2}$ for all $r\ge0$. By (9.3) the contribution is at most
$$Cc^2\int_{v_c}^\infty\frac{B(1+P^2)}{P^2}\int_V^{v_c}v^{-2}(1+r)^{-3/2}r^{-1/2}dv\,dP\le Cc^3\iint_{V<v<v_c<P}v^{-2}(1+r)^{-3/2}r^{-1/2}dv\,dP .$$
Where $v\le v_c/2$ or $P\ge2v_c$ we have $r\ge\frac34P^2$, and this part is $\le Cc^3V^{-1}\int_{v_c}^\infty P^{-4}dP\le C/V$. Where $v_c/2<v<v_c<P<2v_c$, $v^{-2}\le Cc^{-2}$ and $r\ge v_c(P-v)$; with $p=v_c(P-v_c)$, $q=v_c(v_c-v)$ this part is at most
$Cc^3\,c^{-2}v_c^{-2}\iint_{0<p,q<v_c^2}(1+p+q)^{-3/2}(p+q)^{-1/2}dp\,dq\le Cc^{-1}\int_0^{2v_c^2}(1+m)^{-3/2}m^{1/2}dm\le Cc^{-1}L(c)$.
So the upper limit, as $c\to\infty$, of the difference of the two sides of (9.4) is at most $C/V+C\int_V^\infty|A_\alpha|dv$, uniformly in $\tau,\alpha$. Let $V\to\infty$. $\square$

**Proposition 9.3.** There are $c$ and $\delta$ such that, with $\Gamma_\tau=\Gamma_{c,\tau,\delta}$, the operator $\mathfrak B_{\Gamma_\tau}$ is bijective for all $|\tau|\le\tau_*$, and the number $\mu(\tau)$ defined by $\mathfrak B_{\Gamma_\tau}(g,\mu(\tau))=(0,1)$ satisfies $\mu(-\tau_*)<0<\mu(\tau_*)$.

*Proof.* The matrix $\begin{pmatrix}I_0&I_2\\I_2&I_4\end{pmatrix}$ is invertible (its determinant is $\pi^2/256$). Suppose $\mathfrak M_\tau(\alpha,\hat\mu)=(0,0,\varepsilon)$. The first two equations give $\mathsf L_\tau(A_\alpha)=\hat\mu$, $\mathsf m(A_\alpha)=0$. By Lemma 6.4 $A_\alpha=\eta A_*$, the third equation gives $\eta=\varepsilon$, and by (7.1) $\hat\mu=\varepsilon\tau$. Hence $\mathfrak M_\tau$ is invertible and the last
component of $\mathfrak M_\tau^{-1}(0,0,1)$ is $\tau$. $\mathfrak M_\tau$ is continuous in $\tau$. By Lemmas 9.2 and 9.1 we can fix $c$ and then $\delta$ such that for all $|\tau|\le\tau_*$ the map $\mathfrak M_{c,\tau,\delta}$ is invertible and the last component $\hat\mu(\tau)$ of $\mathfrak M_{c,\tau,\delta}^{-1}(0,0,1)$ satisfies $|\hat\mu(\tau)-\tau|<\tau_*/2$.
If $\mathfrak B_{\Gamma_\tau}(g,\mu)=0$, then $\mathfrak M_{c,\tau,\delta}(\alpha,c^2\mu)=0$ by Section 9.2, so $\alpha=0$, $\mu=0$, $\mathcal T_{G_{c,\tau,\delta}}a=0$ on $(0,\infty)$, and $a=0$ by Lemma 5.1. So $\mathfrak B_{\Gamma_\tau}$ is injective, and being of index 0 it is bijective. If $\mathfrak B_{\Gamma_\tau}(g,\mu(\tau))=(0,1)$, then $c^2\mu(\tau)=\hat\mu(\tau)$, which has the sign of $\pm\tau_*$ at $\tau=\pm\tau_*$. $\square$

## 10. Proof of Theorem 1

Fix $c,\delta$ as in Proposition 9.3 and let $\Gamma^1_\tau=\Gamma_{c,\tau,\delta}$, $|\tau|\le\tau_*$. For $s\in[0,1]$ let $\Gamma_{s,\tau}=(1-s)|x|+s\Gamma^1_\tau\in\mathcal G_{\rm rev}$; write $\mathsf T_{s,\tau}$ for $\mathsf T_{\omega_{\Gamma_{s,\tau}}}$. At $s=0$, $\omega=1$ and $\mathsf T_{0,\tau}=R$ is invertible on every $\mathcal M_j$. The weights $\omega_{\Gamma_{s,\tau}}$ form a compact set in $\mathcal W$ and depend
real-analytically (as elements of $C^{m_0}(\mathsf S)$) on $s$ for fixed $\tau$ and on $\tau$ for fixed $s$.

*Step 1. There is $j_0$ such that $\mathsf T_{s,\tau}|\mathcal M_j$ is invertible for all $j\ge j_0$, $s\in[0,1]$, $|\tau|\le\tau_*$.* If $g\in\mathcal M_j$, $\mathsf T_{s,\tau}g=0$, then $\|g\|_0\le C\|g\|_{-1}\le C'j^{-1}\|g\|_0$ by Lemma 2.2(ii), as $g$ contains only harmonics of degree $\ge j$.

*Step 2. Choice of $s_0$.* For each $j\in4\mathbb N$, $8\le j<j_0$, the family $s\mapsto\mathsf T_{s,0}|\mathcal M_j$ is an analytic family of Fredholm operators of index 0, invertible at $s=0$, hence invertible for all but finitely many $s\in[0,1]$. The operator $\mathfrak B$ of Section 9 for $\Gamma_{s,\tau}$ depends continuously on $(s,\tau)$ and is bijective for $s=1$. So we can choose $s_0<1$ close to 1 such that

(α) $\mathsf T_{s_0,0}|\mathcal M_j$ is invertible for every $j\in4\mathbb N$, $j\ge8$;

(β) $\mathfrak B_{\Gamma_{s_0,\tau}}$ is bijective for all $|\tau|\le\tau_*$, and $\mu_0(\tau)$, defined by $\mathfrak B_{\Gamma_{s_0,\tau}}(g,\mu_0(\tau))=(0,1)$, satisfies $\mu_0(-\tau_*)<0<\mu_0(\tau_*)$.

*Step 3. The singular set.* From now on $\Gamma_\tau=\Gamma_{s_0,\tau}$; it is affine in $\tau$. For $j\in4\mathbb N$, $8\le j<j_0$, the family $\tau\mapsto\mathsf T_{s_0,\tau}|\mathcal M_j$ is analytic and invertible at $\tau=0$, so it is singular for finitely many $\tau$ only. For $j=4$ it is singular exactly where $\mu_0(\tau)=0$; $\mu_0$ is real-analytic and changes sign, so this set is finite as well.
Replace $\tau_*$ by a slightly smaller number such that at $\pm\tau_*$ no block with $j\in4\mathbb N$ is singular and (β) still holds. Let $\tau_1,\dots,\tau_q\in(-\tau_*,\tau_*)$ be the points at which some block $\mathcal M_j$, $j\in4\mathbb N$, is singular.

*Step 4. Parities.* For each $i$ and each $j\in4\mathbb N$ for which $\mathcal M_j$ is singular at $\tau_i$ fix a bordering of this block at $\tau_i$ (Section 3), for $j=4$ the bordering $(f_c,\ell)$, which is allowed by (β) (the kernel is then one-dimensional). Let $S_{i,j}(\tau)$ be the corresponding matrix; $\det S_{i,j}$ is real-analytic near $\tau_i$, vanishes at $\tau_i$, and is not identically $0$. Let $\pi_{i,j}\in\{0,1\}$ be the order of its zero modulo 2;
$\pi_{i,j}=0$ if the block is not singular at $\tau_i$. For $j=4$, $S_{i,4}=\mu_0$ for all $i$, and $\mu_0(-\tau_*)\mu_0(\tau_*)<0$, so
$$\sum_i\pi_{i,4}\equiv1\pmod2.$$

*Step 5. Part (a).* Let $n$ be the largest element of $\{j=4(2m+1),\,m\ge0:\ \sum_i\pi_{i,j}\text{ is odd}\}$; this set contains 4 and is contained in $[4,j_0)$. The numbers $3n,5n,\dots$ are also of the form $4(2m+1)$ and larger than $n$. So $\sum_i\sum_{m\ge0}\pi_{i,(2m+1)n}$ is odd and there is an $i$ with $\sum_m\pi_{i,(2m+1)n}$ odd. For $X=X_n^-$ and the bordering at $\tau_i$ which is the union of
the chosen borderings of the singular blocks $\mathcal M_{(2m+1)n}$, the matrix $S(\tau)$ is block diagonal and $\det S=\prod_m\det S_{i,(2m+1)n}$ has a zero of odd order at $\tau_i$: it changes sign. By Proposition 3.1 there are, for all small $r>0$, $\tau\in(-\tau_*,\tau_*)$ and $g\in X_n^-\cap C^\infty$, $g\ne0$, with
$$\mathrm{per}_{\Gamma_\tau+g}=\mathrm{per}_{\Gamma_\tau-g},$$
and $g\to0$ in $C^\infty$ as $r\to0$; so $\Gamma_\tau\pm g\in\mathcal G$ for small $r$. Let $K_1=K_{\Gamma_\tau+g}$, $K_2=K_{\Gamma_\tau-g}$. Since $(\Gamma_\tau+g)\circ R_{\pi/n}=\Gamma_\tau-g$, $K_2=R_{\pi/n}^{-1}K_1$, and $K_1\ne K_2$ because $g\ne0$. This proves (a). The pair determines $\Gamma_\tau$ (the part of $\Gamma_\tau+g$ in $\mathcal M_0$) and $g$, and
$|(\ell_k(g))|=r$; so different $r$ give different pairs.

*Step 6. Part (b).* Let $n$ be the largest $j\in4\mathbb N$ with $\sum_i\pi_{i,j}$ odd. In $X=X_n^+$ the blocks are $\mathcal M_0$, which is never singular (Lemma 4.2), $\mathcal M_n$, and $\mathcal M_{mn}$, $m\ge2$, with $\sum_i\pi_{i,mn}$ even. As in Step 5 there is $i$ such that $\det S$ changes sign at $\tau_i$, and Proposition 3.1 gives $\tau$ and small $g\in X_n^+\cap C^\infty$, $g\ne0$, with $\mathrm{per}_{\Gamma_\tau+g}=\mathrm{per}_{\Gamma_\tau}$.
Let $K_1=K_{\Gamma_\tau}$, a body of revolution, and $K_2=K_{\Gamma_\tau+g}\ne K_1$. Suppose that $K_2$ is a body of revolution about a line $\mathbb Re'$. $K_2$ is invariant under $R_{2\pi/n}$, $n\ge4$. If $e'\ne\pm e_3$, then $R_{2\pi/n}e'\ne\pm e'$ spans a second axis of revolution; the rotations about two different axes generate $SO(3)$, so $K_2$ is a ball. If $e'=\pm e_3$ or $K_2$ is a ball, then $K_1,K_2$ are both
bodies of revolution about $\mathbb Re_3$ with equal perimeters, and $K_1=K_2$ by Lemma 4.2, a contradiction. The pair determines $\Gamma_\tau$ and $g$, and $|(\ell_k(g))|=r$, so different $r$ give different pairs; $g\to0$ in $C^\infty$ as $r\to0$, so $K_1$ and $K_2$ can be taken arbitrarily close in every $C^m$ (in (a) as well). $\square$

## 11. Bearing on the question

1. **N115 is settled: the answer is no**, for convex bodies with $C^\infty$ boundary and positive curvature, so also for star bodies and for any class of origin-symmetric bodies in $\mathbb R^3$ that contains these. By (b) the bodies need not even be congruent. This is Question 1 of [RYZ13] for $n=3$, $k=2$, $i=1$. The cases $n\ge4$ of that question are not treated here.
2. *N114 (one of the bodies is a ball) is not affected.* The linearization at the ball is the Funk transform, which is injective on even functions. The $C^2$-local uniqueness near the ball (Theorem A of `targets/central-section-perimeters`) is consistent with Theorem 1: the bodies of Section 7 are long.
3. *Positive results that remain.* Origin-symmetric polytopes are determined by the perimeters [Yas10]; two bodies of revolution about the same axis are determined (Lemma 4.2 for smooth positively curved bodies). Theorem 1(b) shows that a body of revolution is not determined among all convex bodies.
4. *Areas.* The areas of the central sections of $K_1$ and $K_2$ are different, since they determine an origin-symmetric body.
5. *Where the change of sign comes from.* Lemma 9.2 says that for long bodies with $G=1+c^{-2}q$ near the equator the determinant of the mode-4 block is, up to a nonzero constant and the factor $c^{-4}$, $\int_0^\infty q''A_*dv$. As $\int A_*=0$, both signs occur among convex profiles.

## 12. Numerics (not used in the proofs)

`code_A/identities.py`: formula of Lemma 4.1 against finite differences of perimeters (agreement $10^{-8}$), the orthogonality relations of Lemma 8.1 (moments $10^{-8}$ against $10^{-3}$ for the integral of the absolute value; the next moment $i=2$ is $10^{-4}$), the identities before (5.2).
`code_A/cylA.py`: the solutions $A_{(1,0)}$, $A_{(0,1)}$ on the infinite cylinder, $\mathsf m=0.8762$ and $0.3523$, and $A_*$.
`code_A/wronskian_check.py`: $\int_0^\infty v^2A_*dv=-0.814$ against the value $-8/\pi^2=-0.8106$ that follows from (6.7).
`code_A/capsule_det.py`: the determinant $c^4\det(D_iA_k)$ for exact spherical ends, $\psi=(1-w)e^{-v^2}+wv^2e^{-v^2}$; it vanishes at $w=0.609$ for $c=6$, at $w=0.859$ for $c=12$; the limit predicted by Lemma 9.2 is $0.919$.
`code_A/capsule_eig.py`: an independent check of Sections 8 and 9. For the same bodies with $c=6$ the lowest eigenvalue of the full mode-4 block, computed by a Galerkin method on the sphere without any condition at the pole, changes sign at $w=0.607$, $0.610$, $0.608$ for spherical harmonics of degree up to $60$, $100$, $140$ (the determinant of the pole conditions vanishes at $w=0.6087$).
`code_A/pair_aspect3.py`: an explicit example far from the asymptotic regime. For
$$K_1=\Big\{\sqrt{\rho^2+a^2}+\sqrt{z^2/9+a^2}\le a+\sqrt{1+a^2}\Big\}$$
the lowest eigenvalue of the mode-4 block (normalized by the Funk transform) changes sign at $a_0=0.15542059$. At $a=0.15557837$ a Newton iteration gives $K_2$ with radial function $\rho_{K_1}(1+h)$, $\max|h|=3.2\cdot10^{-3}$, with the modes $4,8,12,16,20$ of sizes $3\cdot10^{-3}$, $9\cdot10^{-5}$, $6\cdot10^{-6}$, $6\cdot10^{-7}$, $7\cdot10^{-8}$.
The perimeters of the central sections of $K_1$ and $K_2$ (about 8.5 to 12.5) agree up to $4\cdot10^{-9}$ in random directions with an independent quadrature, while the first-order perturbation alone gives differences up to $3\cdot10^{-4}$. The curvature of all sections of $K_2$ stays positive.

## 13. Literature

Verdict: **Theorem 1 is NEW AS FAR AS WE CAN TELL.** The question is listed as open in [Gar06, Problem 7.6], [RYZ13, Question 1], [RY13, §1], [ANRY23, §7, Problem 4], and in Gardner's update of 14 September 2026 [Gar26] ("The problem as stated, in all its versions, is still open"). A web search on 22 December 2026 found no later claim.
Known positive cases: $C^1$ bodies of revolution with constant perimeters (Howard, Nazarov, Ryabogin, Zvavitch, unpublished, quoted in [RYZ13]); the infinitesimal version at the ball (Rusu, thesis 2008); polytopes [Yas10]. Known counterexamples: without the assumption of symmetry [RY13].
Known tools used here: weighted Funk transforms as elliptic operators [GS77], [Qui80]; the Nash–Moser theorem [Ham82]; completely monotone Volterra kernels [GLS90], [SSV12]; moment conditions of the Radon transform. The idea to look for a change of sign of a determinant along a family of bodies of revolution, and the asymptotic analysis on long bodies, are new as far as we can tell.

- [ANRY23] M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, Analysis and geometry near the unit ball: proofs, counterexamples, and open questions, in: Harmonic Analysis and Convexity, De Gruyter, 2023, 445–468.
- [Gar06] R. J. Gardner, Geometric Tomography, 2nd ed., Cambridge Univ. Press, 2006. [Gar26] Corrections and Update, Version 3.0, 14 September 2026.
- [GLS90] G. Gripenberg, S.-O. Londen, O. Staffans, Volterra Integral and Functional Equations, Cambridge Univ. Press, 1990.
- [GS77] V. Guillemin, S. Sternberg, Geometric Asymptotics, Amer. Math. Soc., 1977.
- [Ham82] R. S. Hamilton, The inverse function theorem of Nash and Moser, Bull. Amer. Math. Soc. (N.S.) 7 (1982), 65–222.
- [Qui80] E. T. Quinto, The dependence of the generalized Radon transform on defining measures, Trans. Amer. Math. Soc. 257 (1980), 331–346.
- [RY13] D. Ryabogin, V. Yaskin, On counterexamples in questions of unique determination of convex bodies, Proc. Amer. Math. Soc. 141 (2013), 2869–2874.
- [RYZ13] D. Ryabogin, V. Yaskin, A. Zvavitch, Harmonic analysis and uniqueness questions in convex geometry, in: Recent Advances in Harmonic Analysis and Applications, Springer, 2013, 327–337.
- [SSV12] R. L. Schilling, R. Song, Z. Vondraček, Bernstein Functions, 2nd ed., De Gruyter, 2012.
- [Yas10] V. Yaskin, On perimeters of sections of convex polytopes, J. Math. Anal. Appl. 371 (2010), 447–453.

## 14. Steps to attack

1. Lemma 6.3 (uniform decay on the long side): the application of $\mathcal A_{\tau_0}$ to (6.3), the bounds (6.5), (6.6), and that the constants do not depend on $c$ (here $c^{-2}r\le C$ on the long side is used).
2. Lemma 8.1: the map $\mathsf B$, the factor $Y^{-2}$, and the correspondence $v\mapsto B/v$.
3. Lemma 9.2: the region near $P=v_c$, $v=v_c$; the interchange $c\to\infty$, $V\to\infty$.
4. Proposition 9.3: only *necessary* conditions at the pole are used, together with the index 0; check that this is enough for bijectivity.
5. Section 10, Steps 4–6: the parity argument for the higher modes (nothing is known about their signs), in particular the choice of the largest $n$.
6. Proposition 3.1: tame estimates (3.4) and the use of the Nash–Moser theorem on $X\cap C^\infty$.
7. Lemma 5.1 near $\sigma=0$: the cancellations before (5.2) and the inverse of $E$.

## 15. Proposed text for the sheet (LaTeX)

```latex
\textbf{Problem} (Gardner \cite[Problem 7.6]{Gar06}; \cite[\S7, Problem 4]{ANRY23}). Let $K_1,K_2\subset\mathbb R^3$ be origin-symmetric
convex bodies such that $K_1\cap u^\perp$ and $K_2\cap u^\perp$ have equal perimeters for every $u\in S^2$. Does it follow that $K_1=K_2$?

\textbf{Answer: no.}

\begin{theorem}
(a) There are an origin-symmetric convex body $K_1\subset\mathbb R^3$ with $C^\infty$ boundary of positive curvature and a rotation $U$ with
$K_2:=UK_1\ne K_1$ such that $K_1\cap u^\perp$ and $K_2\cap u^\perp$ have equal perimeters for every $u\in S^2$.
(b) There are such bodies $K_1,K_2$ for which $K_1$ is a body of revolution and $K_2$ is not.
\end{theorem}

\textbf{Idea.} Let $\Gamma$ be the gauge function of a body of revolution. The derivative of the perimeter map at $\Gamma$ is, up to sign, the
weighted Funk transform $T_\Gamma g(u)=\int_{S^2\cap u^\perp}\omega_\Gamma\,g$ with
$\omega_\Gamma(\theta,\eta)=D^2\Gamma(\theta)[\eta,\eta]\,(\Gamma^2+(d\Gamma\,\eta)^2)^{-3/2}$, an elliptic operator of index $0$ which splits into
the modes $\cos j\chi$. If the determinant of one block changes sign along a path of bodies of revolution, then
$\mathrm{per}_{\Gamma+g}=\mathrm{per}_{\Gamma-g}$ has small solutions $g\ne0$ near some body of the path (Lyapunov--Schmidt reduction, the
Nash--Moser theorem, Brouwer degree). To get a change of sign, take cylinders of length $2c$ with spherical ends whose side is
$\rho(1+c^{-2}q(z/\rho))=1$, $q''=\psi\ge0$ with compact support. In the mode $j=4$ the equation on the infinite cylinder,
\[
\int_0^P\frac{a(v)\,T_4(v/P)}{(1+P^2-v^2)^{3/2}}\,\frac{dv}{\sqrt{P^2-v^2}}=0\qquad(P>0),
\]
has a two-dimensional space of solutions, all of them integrable. A solution extends to a smooth perturbation of the long body only if two moment
conditions hold at the spherical ends; in the limit $c\to\infty$ they become $\int_0^\infty a=0$ and $\int_0^\infty\psi a=0$. The solution $A_*$
with $\int A_*=0$ takes both signs, so $\int\psi A_*$ can be made positive or negative with $\psi\ge0$, and the determinant changes sign.

\textbf{Remaining.} The case in which one of the bodies is a ball (constant perimeters) is open.
```

---

## Errata after the audit (22 December 2026)

Source: `audit_hostile_A.md`, Section 4. None of these points changes a statement; the text above is not rewritten.

1. Lemma 2.2: the series for $A_\omega$ converges in the pseudodifferential operators of order 0, because $Y\mapsto e^{-i\pi\Lambda/2}Ye^{i\pi\Lambda/2}$ is continuous from $C^\infty$ to $\Psi^0$; every seminorm of the term with $Y_\alpha$ is $O((1+l_\alpha)^N)$, and $c_{\alpha\beta}$ decreases rapidly.
2. Proposition 3.1, Step 2, continuity of the family of inverses: use also $\|(\mathsf T_\omega-\mathsf T_{\omega'})g\|_{k+1/2}\le C_k\sum_{i\le k}\|\omega-\omega'\|_{C^{m_0+k-i}}\|g\|_i$ (Lemmas 2.1 and 2.3).
3. Section 10, Steps 2 and 3 ("finitely many"): the weight (1.2) is holomorphic in $s$ (in $\tau$) in a connected complex neighbourhood of the closed interval, so the analytic Fredholm theorem applies there.
4. Section 10, Step 6: an axis of revolution of $K_2$ contains the centroid, that is the origin.
5. Lemma 6.3, first line of the proof: if $\sigma_*\le t_0$, take the supremum over $[0,\sqrt{t_0}]\cap[0,\sqrt{\sigma_*})$.
6. Section 9: "$c$ large" includes $\vartheta c<1$, $v_c>Z$, $\operatorname{supp}\chi_0\subset[0,v_c+1)$, $\operatorname{supp}\phi\subset[0,B/(v_c+1))$.
7. Section 7.3: "by at most $\delta$ in $L^1$" should read "by $O_c(\delta)$ in $L^1$".
8. Remark: (a) of Theorem 1 follows from (b): $\mathrm{per}(K_2\cap u^\perp)$ is invariant under the rotations $R_\beta$ about the axis of $K_1$, and $R_\beta K_2\ne K_2$ for some $\beta$. So Step 5 of Section 10 and the spaces $X_n^-$ are not needed.
9. Section 11.2: better "Theorem 1 gives no information on N114".
10. Section 12: $\mathsf m(A_{(1,0)})=0.8767$ and $\int_0^\infty v^2A_*dv=-0.8106$ (not $0.8762$, $-0.814$).
11. Section 13: the theorem of Howard, Nazarov, Ryabogin and Zvavitch is unpublished; it is reported for the class of $C^1$ star bodies of revolution (survey of 2013, Gardner's update) and for the case in which one body is a ball (Yaskin 2010). A related method (weighted circle transform, tame right inverse) for another question is in Z. He, "What maximal section perimeters fail to determine", 7 December 2026, doi:10.5281/zenodo.24913750, unrefereed.
12. Section 15, "Remaining": add $\mathbb R^n$, $n\ge4$ (intrinsic volumes $V_i$ of $k$-dimensional central sections, $i<k$), and convex bodies that are close to the ball only in the Hausdorff metric.
