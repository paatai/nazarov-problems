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
$T_j$ (upright use only in Sections 4–9) is the Chebyshev polynomial, $T_j(\cos x)=\cos jx$; $\mathsf T_\omega$ is the operator (1.3).

---

## 1. Gauge functions and the perimeter map

Let $\mathcal G$ be the set of even functions $\Gamma\in C^\infty(\mathbb R^3\setminus\{0\})$, positive, positively homogeneous of degree 1, with $D^2\Gamma(\theta)[\eta,\eta]>0$ for $|\theta|=1$, $0\ne\eta\perp\theta$.
Then $K_\Gamma=\{\Gamma\le1\}$ is an origin-symmetric convex body with $C^\infty$ boundary of positive Gauss curvature, and every such body arises in this way ($\Gamma$ is its gauge function).
$\mathcal G$ is convex, and if $\Gamma\in\mathcal G$ and $g$ is an even smooth function on $S^2$, small in $C^2$, then $\Gamma+g\in\mathcal G$. Here and below a function on $S^2$ is identified with its homogeneous extension of degree 1.

For $u\in S^2$ let $C_u=S^2\cap u^\perp$, parametrized by arc length, $\theta(t)$, $0\le t\le2\pi$. The boundary of $K_\Gamma\cap u^\perp$ is $t\mapsto\theta(t)/\Gamma(\theta(t))$, so
$$\mathrm{per}_\Gamma(u):=\mathrm{per}(K_\Gamma\cap u^\perp)=\int_0^{2\pi}\frac{\sqrt{\Gamma^2+\Gamma_t^2}}{\Gamma^2}\,dt,\qquad \Gamma=\Gamma(\theta(t)),\ \Gamma_t=\tfrac{d}{dt}\Gamma(\theta(t)).\tag{1.1}$$
Let $F=\{(\theta,\eta)\in S^2\times S^2:\theta\perp\eta\}$ (diffeomorphic to $SO(3)$), and for an even positive $\Gamma$, smooth and homogeneous of degree 1, let
$$\omega_\Gamma(\theta,\eta)=\frac{D^2\Gamma(\theta)[\eta,\eta]}{\big(\Gamma(\theta)^2+(d\Gamma(\theta)\eta)^2\big)^{3/2}},\tag{1.2}$$
$$\mathsf T_\omega g(u)=\int_{C_u}\omega(\theta(t),\theta'(t))\,g(\theta(t))\,dt .\tag{1.3}$$

**Lemma 1.1.** (i) $\frac d{ds}\mathrm{per}_{\Gamma+sg}\big|_{s=0}=-\mathsf T_{\omega_\Gamma}g$; hence, if $\Gamma+sg>0$ for $0\le s\le1$, $\mathrm{per}_{\Gamma+g}-\mathrm{per}_\Gamma=-\int_0^1\mathsf T_{\omega_{\Gamma+sg}}g\,ds$.
(ii) On the section curve of $K_\Gamma$ let $\kappa$ be the curvature, $ds$ the length element, and $\delta n$ the outward normal velocity of the section curves of $K_{\Gamma+sg}$ at $s=0$. Then $\omega_\Gamma g\,dt=-\kappa\,\delta n\,ds$ pointwise.

*Proof.* Put $E(y,p)=(y^2+p^2)^{1/2}y^{-2}$. Then $E_y=-(y^2+2p^2)y^{-3}(y^2+p^2)^{-1/2}$, $E_p=p\,y^{-2}(y^2+p^2)^{-1/2}$, and a direct computation gives
$E_y-\frac d{dt}E_p=-(\Gamma+\Gamma_{tt})(\Gamma^2+\Gamma_t^2)^{-3/2}$ at $y=\Gamma,p=\Gamma_t$. Since $\theta''=-\theta$ and $\Gamma$ is homogeneous of degree 1, $\Gamma_{tt}=D^2\Gamma(\theta)[\theta',\theta']-\Gamma$. This gives (i).
(ii) With $r=1/\Gamma$: $\delta r=-g\Gamma^{-2}$, $\delta n\,ds=r\,\delta r\,dt$, and $\kappa=(r^2+2r_t^2-rr_{tt})(r^2+r_t^2)^{-3/2}$ with $r^2+2r_t^2-rr_{tt}=r^3(\Gamma+\Gamma_{tt})$, $r^2+r_t^2=\Gamma^{-4}(\Gamma^2+\Gamma_t^2)$. Multiply. $\square$

## 2. Weighted Funk transforms

$H^s$ is the Sobolev space of even functions on $S^2$, with norm $\|\cdot\|_s$; $\mathcal W$ is the space of $\omega\in C^\infty(F)$ with $\omega(\pm\theta,\pm\eta)=\omega(\theta,\eta)$ (all four choices of signs). For even $\Gamma$, $\omega_\Gamma\in\mathcal W$.
$R=\mathsf T_1$ is the Funk transform: $RY=2\pi P_l(0)Y$ for spherical harmonics $Y$ of degree $l$. For even $l$, $|P_l(0)|\asymp(1+l)^{-1/2}$, so $R:H^s\to H^{s+1/2}$ is an isomorphism for every $s$; $R=0$ on odd functions.

**Lemma 2.1.** There is an integer $m_0$ with $\|\mathsf T_\omega g\|_{1/2}\le C\|\omega\|_{C^{m_0}(F)}\|g\|_0$.

*Proof.* The map $(\theta,\eta)\mapsto(u,\theta)$, $u=\theta\times\eta$, identifies $F$ with the compact submanifold $I=\{u\perp\theta\}$ of $S^2\times S^2$. Extend $\omega$ from $I$ to $\tilde\omega\in C^{m_0}(S^2\times S^2)$ by a bounded linear operator (constant along the fibres of a tubular neighbourhood,
times a cut-off), and expand $\tilde\omega=\sum c_{\alpha\beta}Y_\alpha(u)Y_\beta(\theta)$ in spherical harmonics; $|c_{\alpha\beta}|\le C\|\omega\|_{C^{m_0}}(1+l_\alpha+l_\beta)^{-m_0}$. Then $\mathsf T_\omega g=\sum c_{\alpha\beta}Y_\alpha R(Y_\beta g)$. Now $R:L^2\to H^{1/2}$ is bounded, multiplication by $Y_\alpha$ on $H^{1/2}$ has
norm $\le C\|Y_\alpha\|_{C^1}\le C(1+l_\alpha)^{2}$, and $\|Y_\beta\|_\infty\le C(1+l_\beta)^{1/2}$. The series converges if $m_0$ is large. $\square$

**Lemma 2.2.** Let $\omega\in\mathcal W$, $\omega>0$. (i) $\mathsf T_\omega:H^0\to H^{1/2}$ is a Fredholm operator of index 0, and if $g\in H^0$, $\mathsf T_\omega g\in C^\infty$, then $g\in C^\infty$. (ii) If $\mathcal K\subset\mathcal W$ is a compact set of positive weights, then there are $C$ and a
$C^{m_0}$-neighbourhood $\mathcal U$ of $\mathcal K$ in $\mathcal W$ with $\|g\|_0\le C(\|\mathsf T_\omega g\|_{1/2}+\|g\|_{-1})$ for $\omega\in\mathcal U$, $g\in H^0$.

*Proof.* Let $\Lambda$ be the operator with eigenvalue $l$ on harmonics of degree $l$. On even functions $R=e^{i\pi\Lambda/2}q(\Lambda)$ with $q(l)=2\sqrt\pi\,\Gamma(\frac{l+1}2)/\Gamma(\frac l2+1)>0$, an elliptic symbol of order $-1/2$. Extend $\omega$ as in Lemma 2.1, evenly in $u$ and in $\theta$. Then
$$A_\omega:=R^{-1}\mathsf T_\omega=\sum c_{\alpha\beta}\;q(\Lambda)^{-1}\big(e^{-i\pi\Lambda/2}Y_\alpha e^{i\pi\Lambda/2}\big)q(\Lambda)\,Y_\beta ,$$
with rapidly decreasing $c_{\alpha\beta}$ and even $Y_\alpha,Y_\beta$. By Egorov's theorem $e^{-i\pi\Lambda/2}Y_\alpha e^{i\pi\Lambda/2}$ is a pseudodifferential operator of order 0 with principal symbol $Y_\alpha$ at the end point of the geodesic of length $\pi/2$ which starts at $\theta$ in the direction $\pm\xi/|\xi|$, that is $Y_\alpha(\xi/|\xi|)$. Hence $A_\omega$ is a
pseudodifferential operator of order 0 with principal symbol $\tilde\omega(\xi/|\xi|,\theta)=\omega(\theta,\eta)$, $\eta\perp\xi$, which is positive (compare [Qui80], [GS77]). So $A_\omega$ is elliptic, which gives the Fredholm property and the regularity; the index is constant along $(1-s)+s\omega$, $0\le s\le1$, so it is $0$. The estimate in (ii) holds for a fixed $\omega$; by
Lemma 2.1 it holds with $2C$ in a $C^{m_0}$-neighbourhood, and $\mathcal K$ is compact. $\square$

**Lemma 2.3.** Let $X_1,X_2,X_3$ be the vector fields on $S^2$ and on $F$ that generate the rotations about the coordinate axes. Then $X_i\mathsf T_\omega g=\mathsf T_\omega X_ig+\mathsf T_{X_i\omega}g$.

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
if $B_\tau(g,\mu)=(0,\varepsilon)$. The weight $\omega_{\Gamma_\tau}$ is a real-analytic function of $\tau$ with values in $C^{m_0}(F)$, so $S$ is real-analytic. $\det S(\tau)=0$ if and only if $\mathsf T_{\omega_{\Gamma_\tau}}|X$ is not injective.

**Proposition 3.1.** Suppose that every neighbourhood of $\tau_1$ contains $\tau_-,\tau_+$ with $\det S(\tau_-)\det S(\tau_+)<0$. Then for every neighbourhood $I'$ of $\tau_1$ there is $r_0>0$ such that for every $r\in(0,r_0)$ there are $\tau\in I'$ and $g_r\in X\cap C^\infty$ with
$$F_{\Gamma_\tau}(g_r)=0,\qquad |(\ell_k(g_r))_k|=r,$$
and $g_r\to0$ in $C^\infty$ as $r\to0$.

*Proof.* *Step 1 (tame maps).* $\mathcal X=X\cap C^\infty$, graded by the norms $\|\cdot\|_k$, $k\in\mathbb N_0$, is a tame Fréchet space, since it is a closed direct summand of $C^\infty(S^2)$ (average over a finite group) [Ham82, II.1.3]. Let $\mathcal U\subset\mathbb R\times\mathcal X\times\mathbb R^d$ be a small neighbourhood of $(\tau_1,0,0)$, defined by a condition $\|g\|_{k_0}<\epsilon$ with a large $k_0$, and
$$\Phi:\mathcal U\to\mathbb R\times\mathcal X\times\mathbb R^d,\qquad\Phi(\tau,g,\mu)=\Big(\tau,\ -F_{\Gamma_\tau}(g)+\sum_k\mu_kf_k,\ (\ell_k(g))_k\Big).$$
By (1.1), $\mathrm{per}_{\Gamma_\tau+g}$ is obtained from $g$ by a linear map $g\mapsto(g,g_t)$ to functions on $F$, composition with a smooth function, and integration over the fibres of $F\to S^2$, $(\theta,\eta)\mapsto\theta\times\eta$. These are smooth tame maps [Ham82, II.2], so $\Phi$ is smooth tame. By Lemma 1.1,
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

*Proof.* Let $\bar k=\int_0^1k_{G_s}ds>0$. Then $\int_0^\sigma b(t)\bar k(\sigma-t;\sqrt t)(\sigma-t)^{-1/2}dt=0$ for all $\sigma>0$, $|b|\le Ct^{-1/2}$ for small $t$. Apply $\frac d{d\sigma}\int_0^\sigma(\sigma-s)^{-1/2}(\cdot)(s)ds$: $\pi\bar k(0;\sqrt\sigma)b(\sigma)+\int_0^\sigma b(t)m(\sigma-t,t)dt=0$ with $m$ bounded on compact sets. By Gronwall's inequality $b=0$.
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

*Proof.* Let $t_0=2\tau_0$, $\tau_0\ge\max(Z^2,4)$ to be chosen; assume $\sigma_*>t_0$ and $\sup_{[0,\sqrt{t_0}]}|a|=1$. So $|b(t)|\le\frac12t^{-1/2}$ for $t\le t_0$. For $t_0<\sigma_1<\sigma_*$ let $M=\sup_{t_0\le t\le\sigma_1}t^{3/2}|b(t)|<\infty$ and $M'=M+t_0$; then $|b(t)|\le M't^{-3/2}$ on $[\tau_0,\sigma_1]$. $C$ below depends only on $Z,C_0$.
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
