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
