# Blind reconstruction — $\operatorname{Var} N(f_n)\le C n^{7/2}$

- **Role:** blind reconstructor. **Level: 1** (only the original hypotheses and the claimed conclusion were given).
- **Phase 1 (sections 0–7)** was written *before* opening any other file in `targets/nodal-variance/`.
  Sources consulted in Phase 1: `targets/ROLES.md`; Nazarov–Sodin 2020 (`data/src/P127`, introduction and set-up);
  Nazarov–Sodin 2009 (`data/src/P040`, Theorem 1.1, the remark after it, end of §4, §5 on Hilb's theorem);
  classical facts on Legendre polynomials (Szegő, *Orthogonal Polynomials*). Scratch numerics were run in `/tmp` only
  (not part of the proof).
- **Phase 2 (section 8)** was written after reading `constructor_A.md`.

---

## 0. Statement, known bound, outcome of Phase 1

**Setting.** $\mathcal H_n$ = real spherical harmonics of degree $n$ on $\mathbb S^2\subset\mathbb R^3$, $m:=\dim\mathcal H_n=2n+1$,
$(Y_j)$ an orthonormal basis of $\mathcal H_n$ in $L^2(\mathbb S^2,d\sigma)$, and
$f_n=\sqrt{4\pi/(2n+1)}\sum_j\xi_jY_j$, with $\xi_j$ i.i.d. $N(0,1)$. By the addition theorem,
$K(x,y):=\mathbb E f_n(x)f_n(y)=P_n(\langle x,y\rangle)$, so $\mathbb E f_n(x)^2=1$. Here $N(f)$ is the number of connected components
of $\mathbb S^2\setminus Z(f)$.

**Known bound (verified).** NS 2020 (P127, Introduction) state $n^\sigma\lesssim\operatorname{Var}N(f_n)\lesssim n^{4-\sigma}$. They add that
"the upper bound with $\sigma=2/15$ follows from the exponential concentration (see [NS1, Remark 1.2])". NS 2009 (P040,
Thm 1.1 and the remark after it) gives $\mathbb P(|N/n^2-a|>\varepsilon)\le C(\varepsilon)e^{-c(\varepsilon)n}$, and the end of §4 shows that
the proof gives $c(\varepsilon)\simeq\varepsilon^{15}$. Since $N/n^2$ is bounded, this yields $\operatorname{Var}(N/n^2)\lesssim n^{-2/15}$, possibly
up to a logarithmic factor that depends on $C(\varepsilon)$. Either way the exponent is $4-2/15\approx3.867$.

**Theorem (claim).** There is an absolute constant $C$ such that $\operatorname{Var}N(f_n)\le Cn^{7/2}$ for every $n\ge1$.

**Outcome of Phase 1: the claim is TRUE. I reconstructed a complete proof, given below.** The proof has five steps:
1. An *exact* Gaussian-interpolation identity for the bounded BV function $N$ on the finite-dimensional space
   $\mathcal H_n\cong\mathbb R^m$. Its derivative is a measure carried by the discriminant hypersurface. Combined with a
   deterministic Kac–Rice conversion, and with the pivotal jump bounded trivially by $|J|\le2$, it gives
   $$\operatorname{Var}N\le\int_0^1\!\!\iint_{\mathbb S^2\times\mathbb S^2}|K(x,y)|\,\rho_t(x,y)\,d\sigma(x)\,d\sigma(y)\,dt .$$
   Here $\rho_t$ is the two-point Kac–Rice density for "$x$ is a critical point of $f$ at level 0, and $y$ is a critical point of
   $f_t=tf+\sqrt{1-t^2}\,g$ at level 0".
2. A one-dimensional reduction along great circles, using spectral measures on $[-1,1]$.
3. Two-point non-degeneracy. After rescaling by $n$, $\det\operatorname{Cov}\ge c\,d^{10}$ near the diagonal and $\ge c$ elsewhere.
   The antipodal set is handled by symmetry.
4. $\rho_t$ (rescaled) is $O(1)$ on far pairs. Near the diagonal and near the antipodal set it is
   $O((s^6+d^{10})^{-1/2})$ with $s=\sqrt{1-t^2}$, which is integrable in $(t,y)$.
5. Assembly with Bernstein's inequality $|P_n(\cos\theta)|\le(2/(\pi n\sin\theta))^{1/2}$:
   $\operatorname{Var}N\lesssim n^2+n^2\int_{\mathbb S^2(n)}|K|\lesssim n^2\cdot n^{3/2}=n^{7/2}$.

No decay of pivotal two-point correlations is needed or used. The exponent $7/2=2+3/2$ is exactly "area $\times\int|K|$".
This is the natural limit of the method with absolute values.

---

## 1. Notation and reductions

* **Rescaled sphere.** $\mathbb S^2(n)$ is the sphere of radius $n$, $d_n$ its geodesic distance and $\sigma_n=n^2\sigma$ its area measure.
  For $x,y\in\mathbb S^2$ with angle $\theta$, set $d=n\theta\in[0,\pi n]$.
* **Courant.** Every $f\in\mathcal H_n\setminus\{0\}$ satisfies $-\Delta f=n(n+1)f$, and $n(n+1)=\lambda_{n^2+1}$ is the *first* index
  of this eigenvalue (multiplicities $1,3,\dots,2n-1$ precede it). Courant's nodal domain theorem (valid for every eigenfunction)
  gives $1\le N(f)\le n^2+1$. Hence $N$ is bounded and $\operatorname{Var}N\le n^4/4$, so **it suffices to treat $n\ge n_0$** for
  some absolute $n_0$.
* **Coordinates.** Identify $\mathcal H_n\cong\mathbb R^m$ via $\xi\mapsto f_\xi=\sum\xi_j\varphi_j$, with
  $\varphi_j=\sqrt{4\pi/(2n+1)}\,Y_j$, and let $\gamma$ be the standard Gaussian measure.
  - **Evaluation vectors.** $e_x:=(\varphi_j(x))_j$, so that $f_\xi(x)=\langle\xi,e_x\rangle$, $\langle e_x,e_y\rangle=K(x,y)$ and
    $|e_x|=1$. Derivatives are $\partial_vf_\xi(x)=\langle\xi,\partial_ve_x\rangle$.
  - **Gradient variance.** Since $K(x,x)\equiv1$, $\langle e_x,\partial_ve_x\rangle=0$. By rotation invariance,
    $\mathrm{Gram}(\partial_1e_x,\partial_2e_x)=\lambda I$ with $\lambda=P_n'(1)=n(n+1)/2$ (orthonormal frames).
  - **One-point map.** Put $A_x\xi:=(f_\xi(x),\nabla f_\xi(x))\in\mathbb R^3$. Then $A_xA_x^T=\operatorname{diag}(1,\lambda,\lambda)$.
* **Interpolation.** Let $\eta$ be an independent copy of $\xi$, $t\in[0,1)$, $s:=\sqrt{1-t^2}$, and $\xi_t:=t\xi+s\eta$.
  Write $f:=f_\xi$ and $f_t:=f_{\xi_t}$, so that $\operatorname{Cov}(f(x),f_t(y))=tK(x,y)$.
* **Two-point density.** $V_t(x,y):=(f(x),\nabla f(x),f_t(y),\nabla f_t(y))\in\mathbb R^6$ and
  $$\rho_t(x,y):=p_{V_t(x,y)}(0)\;\mathbb E\big[|\det\nabla^2f(x)|\,|\det\nabla^2f_t(y)|\;\big|\;V_t(x,y)=0\big]$$
  (covariant Hessians, orthonormal frames). This is well defined for $t<1$ because $V_t$ is non-degenerate (§5).
* **Antipodal symmetry.** $f(-x)=(-1)^nf(x)$ for every $f\in\mathcal H_n$.

---

## 2. Step 1: the interpolation (pivotal) formula for $N$

**Proposition 1.** For $n\ge n_0$:
$\displaystyle \operatorname{Var}N(f_n)\le\int_0^1\!\!\int_{\mathbb S^2}\!\int_{\mathbb S^2}|K(x,y)|\,\rho_t(x,y)\,d\sigma(x)\,d\sigma(y)\,dt.$

(BMM's covariance formula for topological events cannot be quoted verbatim. Its object is an indicator rather than a count, and
its two-point non-degeneracy hypothesis fails for spherical harmonics at antipodal pairs. So the formula is derived directly here
in finite dimension.)

### 2.1 The discriminant

Define $\Delta:=\{\xi:\exists x,\ f_\xi(x)=0,\ \nabla f_\xi(x)=0\}$. It is a closed cone, being the projection of a closed set along the
compact factor $\mathbb S^2$. Let $\Delta_1\subset\Delta$ be the set of $\xi$ for which these points $x$ form **exactly one antipodal pair**
$\{x_0,-x_0\}$ and $\det\nabla^2f_\xi(x_0)\ne0$.

**Lemma 1.1 (structure; $n\ge n_0$).**
(a) $N$ is locally constant on $\mathbb R^m\setminus\Delta$.
(b) $\Delta_1$ is relatively open in $\Delta$. Every $a\in\Delta_1$ has a ball neighbourhood $U_a$ with
$\Delta\cap U_a=\{\Phi=0\}$, where $\Phi\in C^\infty(U_a)$, $\nabla\Phi(\xi)=e_{x(\xi)}$ and $|\nabla\Phi|=1$; here $x(\xi)$ is the unique
critical point of $f_\xi$ near $x_0$. $N$ is constant on each of $U_a\cap\{\Phi>0\}$ and $U_a\cap\{\Phi<0\}$, and the jump
$J(a):=N|_{\Phi>0}-N|_{\Phi<0}$ satisfies $|J(a)|\le2$.
(c) $\mathcal H^{m-1}(\Delta\setminus\Delta_1)=0$.
(d) $\mathcal H^{m-1}(\Delta_1\cap B_R)<\infty$ for every $R$.

*Proof.*
(a) Suppose $0$ is a regular value of $f_\xi$. By compactness it stays a regular value along the segment $[\xi,\xi']$ for all $\xi'$
near $\xi$, and the zero sets along the segment are isotopic (implicit function theorem / Thom isotopy). Isotopic zero sets have
the same number of complementary components.

(b) *Hypersurface.* At $x_0$ the critical point is non-degenerate, so the implicit function theorem gives a smooth $x(\xi)$ near
$x_0$, and $-x(\xi)$ near $-x_0$. Away from small neighbourhoods of $\pm x_0$ we have $|f_a|+|\nabla f_a|\ge c>0$, so for $\xi$ near
$a$ there are no other critical points at level 0. Let $\Phi(\xi):=f_\xi(x(\xi))$. Then
$\partial_{\xi_j}\Phi=\varphi_j(x(\xi))+\langle\nabla f_\xi(x(\xi)),\partial_jx\rangle=\varphi_j(x(\xi))$. The critical value at
$-x(\xi)$ is $(-1)^n\Phi(\xi)$, so both antipodal saddles cross level 0 together on $\{\Phi=0\}$.

*Saddles.* At a nodal critical point the Hessian is traceless, because $\operatorname{tr}\nabla^2f=\Delta f=-n(n+1)f=0$. A
non-degenerate traceless Hessian is a saddle.

*Local picture.* By the parametric Morse lemma, $f_\xi=\pm\Phi(\xi)+u^2-v^2$ near $\pm x_0$, in coordinates depending smoothly on
$\xi$. So for $\xi\in U_a\setminus\Delta$, up to isotopy, $Z(f_\xi)$ is a fixed curve system outside two small disks around
$\pm x_0$. Inside each disk it consists of two disjoint arcs with the same four endpoints, and their pairing flips across
$\{\Phi=0\}$.

*Surgery lemma.* Let $\Gamma\subset\mathbb S^2$ be a finite union of disjoint simple closed curves meeting a closed disk $B$ in two
disjoint arcs, and replace these arcs by two other disjoint arcs in $B$ with the same endpoints. The components meeting $B$
number 1 or 2 before and after, and all other components are unchanged. Hence $\#\Gamma$ changes by at most 1, and so does the
number of complementary components, which equals $\#\Gamma+1$ on $\mathbb S^2$. With two disks, $|J|\le2$.

*Constancy on each side.* For a small ball $U_a$, each of the sets $\{\Phi\gtrless0\}\cap U_a$ is connected, so (a) makes $N$
constant on it.

(c) We show $\Delta\setminus\Delta_1\subset E_a\cup E_b$, where:
- $E_a=\{\xi:\exists x,\ f_\xi(x)=0,\ \nabla f_\xi(x)=0,\ \det\nabla^2f_\xi(x)=0\}$;
- $E_b=\{\xi:\exists x,y,\ y\notin\{x,-x\},\ \text{both are critical points at level }0\}$.

(The zero vector lies in $E_a$.)

*$E_a$.* At a zero of $f$ the Hessian is traceless, so $\det\nabla^2f=-(\alpha^2+\beta^2)$ with
$\alpha=\tfrac12(f_{11}-f_{22})$ and $\beta=f_{12}$. Thus $\det=0$ iff $\nabla^2f(x)=0$, and $E_a$ is the projection of
$\{(\xi,x):\ f,\partial_1f,\partial_2f,f_{11}-f_{22},f_{12}\text{ vanish at }x\}$. These 5 linear functionals are independent for
$n\ge n_0$ (Lemma 3.3). So this set is a smooth rank-$(m-5)$ vector bundle over $\mathbb S^2$, of dimension $m-3$, and its smooth
image has $\mathcal H^{m-1}$-measure zero.

*$E_b$.* $E_b$ is the image of the incidence set over $\{(x,y):y\neq\pm x\}$ cut out by 6 linear conditions. These are independent
iff the $t=1$ two-point covariance is non-degenerate, i.e. iff $D(d)=\det\operatorname{Cov}\tilde V(x,y)>0$ (notation of §4). This
holds for all $y\ne\pm x$ when $n\ge n_0$ (§4).
So the incidence set has dimension $(m-6)+4=m-2$, and $\mathcal H^{m-1}(E_b)=0$.

(d) Apply (2.3) below with $g=\mathbf 1_{B_R}$:
$\mathcal H^{m-1}(\Delta_1\cap B_R)\le\tfrac12\int_{\mathbb S^2}\int_{L_x\cap B_R}\lambda^{-1}|\det\nabla^2f_a(x)|\,d\mathcal H^{m-3}(a)\,d\sigma(x)<\infty$.
$\square$

In particular $\Delta$ is Lebesgue-null, being $\mathcal H^{m-1}$-$\sigma$-finite.

**Lemma 1.2 (BV).** $N\in BV_{loc}(\mathbb R^m)$, and $DN=J(a)\,e_{x(a)}\,\mathcal H^{m-1}\llcorner\Delta_1$, where $J$ is taken with
respect to the normal $e_{x(a)}$; the product $J(a)e_{x(a)}$ does not depend on the choice $x(a)\in\{\pm x_0\}$. Moreover
$|DN|(B_R)=R^{m-1}|DN|(B_1)<\infty$.

*Proof.* On the open set $U:=\mathbb R^m\setminus(\Delta\setminus\Delta_1)$, $N$ is locally constant off the smooth, relatively
closed hypersurface $\Delta_1$, with constant values on the two sides. The divergence theorem gives
$DN\llcorner U=J\nu\,\mathcal H^{m-1}\llcorner\Delta_1$ with $\nu=\nabla\Phi=e_{x(a)}$.

*Removability.* Let $E:=\Delta\setminus\Delta_1$, which is closed with $\mathcal H^{m-1}(E)=0$. Take $\varphi\in C^1_c(\mathbb R^m;\mathbb R^m)$
and $\varepsilon>0$, and cover $E\cap\operatorname{spt}\varphi$ by finitely many balls $B(x_i,r_i)$ that meet $E$, with $r_i<\varepsilon$ and
$\sum r_i^{m-1}<\varepsilon$. Let $\chi_\varepsilon:=\min_i\min(1,(|z-x_i|/r_i-1)_+)$. Then $\chi_\varepsilon$ is Lipschitz, vanishes near $E$,
equals 1 off $\bigcup B(x_i,2r_i)$, and satisfies $|\nabla\chi_\varepsilon|\le\sum_ir_i^{-1}\mathbf 1_{B(x_i,2r_i)}$. Since $\chi_\varepsilon\varphi$
is supported in $U$,
$$\int N\operatorname{div}(\chi_\varepsilon\varphi)=-\int\chi_\varepsilon\varphi\cdot dDN .$$
The error term satisfies $|\int N\varphi\cdot\nabla\chi_\varepsilon|\le\|N\|_\infty\|\varphi\|_\infty\sum_ir_i^{-1}\omega_m(2r_i)^m\le C\varepsilon$.
Moreover $\chi_\varepsilon\to1$ pointwise on $\mathbb R^m\setminus E$ and in $L^1_{loc}$. Letting $\varepsilon\to0$ gives
$\int N\operatorname{div}\varphi=-\int_{\mathbb R^m\setminus E}\varphi\cdot dDN$.

*Homogeneity.* $\Delta$, $\Delta_1$ and $N$ are invariant under $\xi\mapsto c\xi$ for $c>0$. $\square$

### 2.2 Gaussian interpolation identity

Let $p_t(a,b)$ be the density of $(\xi,\xi_t)$ on $\mathbb R^m\times\mathbb R^m$ for $0<t<1$, and $\Psi(t):=\mathbb E[N(\xi)N(\xi_t)]$.

**Lemma 1.3.** $\Psi\in C^1(0,1)$, with
$$\Psi'(t)=\Phi(t):=\sum_i\iint p_t(a,b)\,dD_iN(a)\,dD_iN(b),$$
and $\Psi(0^+)=(\mathbb EN)^2$, $\Psi(1^-)=\mathbb EN^2$. Hence $\operatorname{Var}N\le\int_0^1|\Phi(t)|\,dt$.

*Proof.*
1. **Heat-type equation.** $\partial_tp_t=\sum_i\partial_{a_i}\partial_{b_i}p_t$. On the Fourier side,
   $\hat p_t(\alpha,\beta)=e^{-(|\alpha|^2+2t\alpha\cdot\beta+|\beta|^2)/2}$, so both sides become $-\alpha\cdot\beta\,\hat p_t$.
2. **Differentiation.** Differentiate under the integral sign: $N$ is bounded and $\partial_tp_t$ has a Gaussian majorant, locally
   uniformly in $t\in(0,1)$.
3. **Integration by parts.** Integrate by parts first in $a$, then in $b$. This is legitimate because $N$ is bounded, $|DN|$ has
   polynomial growth (Lemma 1.2) and $p_t,\nabla p_t$ are Schwartz (cutoff argument); Fubini applies.
   Continuity of $\Phi$ follows by dominated convergence.
4. **Endpoints.** As $t\uparrow1$, $\xi_t\to\xi$ a.s.; as $t\downarrow0$, $\xi_t\to\eta$ a.s. Since $N$ is continuous off the null set
   $\Delta$, dominated convergence gives the limits.
5. **Conclusion.** $\operatorname{Var}N=\lim\int_{t_1}^{t_2}\Phi$. $\square$

### 2.3 Deterministic Kac–Rice: from $\Delta_1$ to points of $\mathbb S^2$

*Incidence manifold.* $M:=\{(\xi,x)\in\mathbb R^m\times\mathbb S^2:A_x\xi=0\}$ is a smooth $(m-1)$-manifold, since $A_x$ has rank 3.
Let $\pi(\xi,x)=\xi$ and $q(\xi,x)=x$.

*Tangent space.* At $(\xi,x)\in M$ with $H:=\nabla^2f_\xi(x)$ invertible,
$T_{(\xi,x)}M=\{(u,Lu):u\in e_x^\perp\}$, where $L=-H^{-1}A'_x$ and $A'_xu:=\nabla f_u(x)$. (At a critical point the derivative of
$\nabla f$ in any frame is the Hessian.)

*Jacobians.* Hence $J\pi=\det(I+L^TL)^{-1/2}$ and $Jq=\det(LL^T)^{1/2}\det(I+L^TL)^{-1/2}$, by the push-through identity
$L(I+L^TL)^{-1}L^T=LL^T(I+LL^T)^{-1}$. Since $A'_xA'^T_x=\lambda I$ on $e_x^\perp$ (because $\partial_ie_x\perp e_x$),
$$J\pi=Jq\cdot|\det H|/\lambda .$$

*Area and coarea formulas.* For $a\in\Delta_1$, $\pi^{-1}(a)=\{(a,\pm x_0)\}$. Apply the area formula for $\pi$ on $\pi^{-1}(\Delta_1)$
and the coarea formula for $q$, whose fibres are $q^{-1}(x)=L_x\times\{x\}$ with $L_x:=\ker A_x$. For Borel $g\ge0$,
$$\int_{\Delta_1}\sum_{x\in\pi^{-1}(a)}g(a,x)\,d\mathcal H^{m-1}(a)=\int_{\mathbb S^2}\int_{L_x}\mathbf 1_{\Delta_1}(a)\,g(a,x)\,\frac{|\det\nabla^2f_a(x)|}{\lambda}\,d\mathcal H^{m-3}(a)\,d\sigma(x).\tag{2.3}$$

*Linear coarea.* Let $B(a,b)=(A_xa,A_yb)$, so $\sqrt{\det BB^T}=\lambda^2$. For continuous $h$ of polynomial growth,
$$\int_{L_x\times L_y}h\,p_t\,d\mathcal H^{2m-6}=\lambda^2\,p_{V_t(x,y)}(0)\,\mathbb E[h(\xi,\xi_t)\mid V_t(x,y)=0].$$
Both sides are continuous in the level $w$ of $B$, and they agree for a.e. $w$ by coarea plus disintegration.

*Proof of Proposition 1.* Use $|J|\le2$ and $|\langle e_{x(a)},e_{y(b)}\rangle|=|K(x(a),y(b))|$. The sum over
$\pi^{-1}(a)\times\pi^{-1}(b)$ has 4 equal terms, so
$$|\Phi(t)|\le\iint_{\Delta_1^2}4|K|\,p_t=\iint_{\Delta_1^2}\sum_{x,y}|K(x,y)|\,p_t .$$
By (2.3) twice and the linear coarea formula (dropping $\mathbf 1_{\Delta_1}\le1$), this is at most
$\iint|K(x,y)|\lambda^{-2}\lambda^2\rho_t(x,y)\,d\sigma\,d\sigma$. Lemma 1.3 completes the proof. $\square$

---

## 3. Step 2: one-dimensional structure along great circles

Fix $x\in\mathbb S^2$ and a unit vector $T_0\in T_x\mathbb S^2$. Let $\gamma(\tau)=\cos\tau\,x+\sin\tau\,T_0$ and $W:=x\times T_0$. Then $W$
is a unit vector orthogonal to the plane of $\gamma$, tangent to the sphere and parallel along $\gamma$. Define
$$G(u):=f(\gamma(u/n)),\qquad H(u):=n^{-1}\partial_Wf(\gamma(u/n)).$$
Then $G'(u)=n^{-1}\partial_{\gamma'}f$, $G''=n^{-2}\nabla^2f(\gamma',\gamma')$ and $H'(u)=n^{-2}\nabla^2f(\gamma',W)$ (because $W$ is parallel).

**Lemma 3.1 (covariances).** $(G,H)$ is jointly stationary, with
$$\operatorname{Cov}(G(u),G(u'))=k_n(u-u'):=P_n(\cos\tfrac{u-u'}n),\qquad \operatorname{Cov}(H(u),H(u'))=k_H(u-u'):=n^{-2}P_n'(\cos\tfrac{u-u'}n),$$
and $G$, $H$ are independent processes.

*Proof.* $\partial^x_v\partial^y_wK=P_n''(\langle x,y\rangle)\langle v,y\rangle\langle x,w\rangle+P_n'(\langle x,y\rangle)\langle v,w\rangle$, and
$\langle W,\cdot\rangle=0$ on the plane of $\gamma$. Stationarity follows from rotations about $W$. $\square$

**Lemma 3.2 (spectral measures and limits).**
(i) $P_n(\cos\theta)=\sum_{k=0}^n\alpha_k\alpha_{n-k}\cos((n-2k)\theta)$ with $\alpha_k=\binom{2k}k4^{-k}>0$ (classical). Hence
$k_n=\hat\mu_n$ for a symmetric probability measure $\mu_n$ on $[-1,1]$.
(ii) $P_n'=\sum_{0\le j<n,\ j\equiv n-1\ (2)}(2j+1)P_j$. Hence $k_H=\hat\nu_n$ with $\nu_n\ge0$ symmetric on $[-1,1]$ and
$\nu_n([-1,1])=k_H(0)=(n+1)/(2n)$. Consequently $|k_n^{(j)}|\le1$ and $|k_H^{(j)}|\le1$ for all $j,n$, and every derivative of $G$
or $H$ has variance $\le1$.
(iii) $\mu_n\to\mu_\infty$ (arcsine law $d\omega/(\pi\sqrt{1-\omega^2})$) and $\nu_n\to\nu_\infty=\pi^{-1}\sqrt{1-\omega^2}\,d\omega$ weakly.
This follows from Mehler–Heine, $P_n(\cos(z/n))\to J_0(z)$ (Szegő Thm 8.1.1; NS 2009 use Hilb's theorem), from
$k_H(\tau)=-k_n'(\tau)/(n\sin(\tau/n))\to J_1(\tau)/\tau$, and from Lévy continuity, using $J_0=\hat\mu_\infty$ and
$J_1(\tau)/\tau=\hat\nu_\infty$. Hence all derivatives of $k_n$ and $k_H$ converge uniformly on compacts.
(iv) The spectral moments converge: $m_{2j}(n)=\int\omega^{2j}d\mu_n\to\binom{2j}j4^{-j}$, i.e. $m_2\to\frac12$, $m_4\to\frac38$,
$m_6\to\frac5{16}$. Also $k_H(0)\to\frac12$ and $-k_H''(0)\to\frac18$.

**Lemma 3.3 (one point).** For $n\ge n_0$, $(f,f_{,1},f_{,2},f_{,11}-f_{,22},f_{,12})(x)$ is non-degenerate. Rescaled Hessian entries
($n^{-2}\nabla^2f$) have variance $\le9$, uniformly in $n$.

*Proof.* In the frame $(\gamma',W)$ the vector spans the same space as $(G,G',G'',H,H')(0)$, because
$n^{-2}f_{WW}=-(1+\frac1n)G-G''$ (Helmholtz). Since $G\perp H$, it suffices that
$\det\operatorname{Cov}(G,G',G'')=m_2(m_4-m_2^2)\to\frac1{16}$ and $\det\operatorname{Cov}(H,H')=k_H(0)(-k_H''(0))\to\frac1{16}$.
For the variances: $\operatorname{Var}G''\le1$, $\operatorname{Var}H'\le1$, and the standard deviation of $n^{-2}f_{WW}$ is at most 3. $\square$

---

## 4. Step 3: two-point non-degeneracy

By rotation invariance, if $d=d_n(x,y)\in(0,\pi n)$ then $\tilde V(x,y):=(f(x),n^{-1}\nabla f(x),f(y),n^{-1}\nabla f(y))$ has, in frames
$(\gamma',W)$, the law of $(G(0),G'(0),H(0),G(d),G'(d),H(d))$. Hence
$$D(d):=\det\operatorname{Cov}\tilde V=D_G(d)\,D_H(d),$$
where $D_G(d)=\det\operatorname{Cov}(G(0),G'(0),G(d),G'(d))$ and $D_H(d)=k_H(0)^2-k_H(d)^2$.

**Lemma 4.1 (near the diagonal).** There exist $r_0\in(0,1]$, $n_0$ and $c_1>0$ such that $D(d)\ge c_1d^{10}$ for $0<d\le r_0$ and
$n\ge n_0$.

*Proof.*
1. **Row operations.** Unimodular row operations give $D_G(d)=d^8\det\operatorname{Cov}(G(0),G'(0),Y_1,Y_2)$ with
   $$Y_1=\frac{G'(d)-G'(0)}d=G''(0)+R_1,\qquad Y_2=\frac{G(d)-G(0)-dG'(0)-\frac d2(G'(d)-G'(0))}{d^3}=-\frac{G'''(0)}{12}+R_2 .$$
2. **Remainders.** Taylor's formula with integral remainder, the kernel bound
   $\int_0^d\sigma^2|\frac\sigma6-\frac d4|\,d\sigma\le\frac{d^4}{12}$, and Lemma 3.2(ii) give $\mathbb ER_1^2\le d^2/4$ and
   $\mathbb ER_2^2\le d^2/144$.
3. **Leading term.** All covariance entries are $O(1)$, so the determinant changes by $O(d)$, uniformly in $n$. The leading term is
   $(m_4-m_2^2)(m_2m_6-m_4^2)/144\to\frac1{73728}$.
4. **The $H$ factor.** Similarly $D_H(d)=d^2[k_H(0)(-k_H''(0))+O(d)]\to d^2(\frac1{16}+O(d))$. $\square$

*Numerical check (scratch, not part of the proof).* For the plane-wave limit, $D_G\cdot73728/d^8$ equals $0.964, 0.994, 0.9996$ at
$d=0.5, 0.2, 0.05$, and $16D_H/d^2\to1$. For $n=20,60,150$, $D/d^{10}$ is close to the predicted leading coefficient.

**Lemma 4.2 (intermediate range).** For every $0<r_0<D_*$ there are $n_0$ and $c_2>0$ such that $D(d)\ge c_2$ on $[r_0,D_*]$ for
$n\ge n_0$.

*Proof.* $D\to D_\infty$ uniformly on $[r_0,D_*]$ by Lemma 3.2(iii), and $D_\infty$ is continuous and positive on $(0,\infty)$. For
the $G$ factor: if $a_0+ia_1\omega+(b_0+ib_1\omega)e^{i\omega d}\equiv0$ on $[-1,1]=\operatorname{spt}\mu_\infty$, continue analytically
to $\omega=-iy$ with $y\to\infty$; this forces $b=0$ and then $a=0$. For the $H$ factor: $|J_1(d)/d|<\frac12$ for $d\ne0$, because
$\nu_\infty$ is absolutely continuous. $\square$

**Lemma 4.3 (far range).** There are $D_*$ and $c_3>0$ such that $D(d)\ge c_3$ on $[D_*,\pi n-D_*]$, for all $n$.

*Proof.*
1. **Decay of $k_n$.** Bernstein's inequality (Szegő Thm 7.3.3) is $|P_n(\cos\theta)|\le(2/(\pi n\sin\theta))^{1/2}$. For
   $u\in[D_*/2,\pi n-D_*/2]$ we have $n\sin(u/n)\ge D_*/\pi$, so $|k_n(u)|\le\varepsilon:=(2/D_*)^{1/2}$.
2. **Decay of derivatives.** By the mean value theorem, $|\phi'(u)|\le2\|\phi\|_I/\ell+\ell\|\phi''\|_I$ on an interval $I$ of
   length $\ell$. With $|k_n^{(j)}|\le1$ this gives $|k_n'|\le2\sqrt{2\varepsilon}$, and then $|k_n''|=O(\varepsilon^{1/4})$, on
   $[D_*,\pi n-D_*]$.
3. **Decay of $k_H$.** $|k_H(u)|=|k_n'(u)|/(n\sin(u/n))\le|k_n'(u)|$.
4. **Conclusion.** Write $\operatorname{Cov}\tilde V=\begin{pmatrix}\tilde\Sigma&C\\C^T&\tilde\Sigma\end{pmatrix}$ with
   $\tilde\Sigma=\operatorname{diag}(1,m_2(n),k_H(0))\ge\frac12I$ (note $m_2(n)=k_H(0)=\frac{n+1}{2n}$) and $\|C\|\to0$ as $D_*\to\infty$.
   Then $\operatorname{Cov}\tilde V\ge\frac14I$ and $D\ge4^{-6}$. $\square$

**Lemma 4.4 (antipodal set).** $G(u+\pi n)=(-1)^nG(u)$ and $H(u+\pi n)=-(-1)^nH(u)$. More generally, the joint law of $V_t(x,y)$
together with the Hessians at $x$ and $y$ is the image of the corresponding law at $(x,-y)$ under a fixed orthogonal map that
preserves $|\det|$ of the Hessians. Hence $D(\pi n-e)=D(e)$ and $\tilde\rho_t(x,y)=\tilde\rho_t(x,-y)$.

**Summary.** For $n\ge n_0$: $D(d)\ge c_1\min(d,\pi n-d)^{10}$ when $\min(d,\pi n-d)\le r_0$, and $D(d)\ge c_4:=\min(c_2,c_3)$ on
$[r_0,\pi n-r_0]$. In particular $D>0$ on $(0,\pi n)$, which is what Lemma 1.1(c) uses. The numerics agree: for $n=20,60,150$ the
minimum of $D$ on $[0.5,\pi n-0.5]$ is attained at the endpoints, and the symmetry holds exactly.

---

## 5. Step 4: bounds on the two-point density

**Rescaling.** $\rho_t=n^4\tilde\rho_t$, where $\tilde\rho_t$ is computed with $\tilde V_t=(f(x),n^{-1}\nabla f(x),f_t(y),n^{-1}\nabla f_t(y))$
and $n^{-2}\nabla^2$. Also $d\sigma\,d\sigma=n^{-4}d\sigma_n\,d\sigma_n$. So Proposition 1 reads
$$\operatorname{Var}N\le\int_0^1\!\!\iint_{\mathbb S^2(n)^2}|K|\,\tilde\rho_t\,d\sigma_n\,d\sigma_n\,dt .$$

**Lemma 5.1 (Hessian factor).** $\mathbb E[|\det\tilde\nabla^2f(x)|\,|\det\tilde\nabla^2f_t(y)|\mid\tilde V_t=0]\le C_0:=12\cdot81$ for all
$x,y$ and $t<1$.

*Proof.* By Gaussian regression, the conditional law is centred and its covariance is at most the unconditional one (Loewner
order). Entry variances are $\le9$, and for a centred symmetric Gaussian matrix
$\mathbb E(ac-b^2)^2\le6\,\mathbb Ea^2\,\mathbb Ec^2+6(\mathbb Eb^2)^2$. Conclude with Cauchy–Schwarz. $\square$

**Lemma 5.2 (density factor).** Write $\det\operatorname{Cov}\tilde V_t=\det\tilde\Sigma\cdot\det(s^2\tilde\Sigma+t^2\tilde S)$, where
$\tilde S=\tilde\Sigma-C^T\tilde\Sigma^{-1}C\ge0$ is the Schur complement and $\det\tilde S=D(d)/\det\tilde\Sigma$. Minkowski's determinant
inequality gives
$$\det(s^2\tilde\Sigma+t^2\tilde S)\ge s^6\det\tilde\Sigma+t^6\det\tilde S,$$
and $\det\tilde\Sigma\in[\frac14,1]$.

- **Far pairs** ($\min(d,\pi n-d)\ge r_0$): $\det\operatorname{Cov}\tilde V_t\ge\frac14(\frac{s^6}4+t^6c_4)\ge c_5$, since $s^6+t^6\ge\frac14$.
- **Near pairs** ($d\le r_0$): $\det\operatorname{Cov}\tilde V_t\ge\frac14(\frac{s^6}4+t^6c_1d^{10})\ge c_6(s^6+d^{10})$. Use $t^6\ge\frac1{64}$
  if $t\ge\frac12$, and $s^6\ge\frac{27}{64}$ if $t<\frac12$.

Hence, with $C_0$ from Lemma 5.1 and $p(0)=(2\pi)^{-3}\det^{-1/2}$:
$\tilde\rho_t\le C_7$ on far pairs, and $\tilde\rho_t\le C_8(s^6+d^{10})^{-1/2}$ near the diagonal. By Lemma 4.4 the same bound
holds near the antipodal set with $d$ replaced by $\pi n-d$.

**Lemma 5.3 (near-diagonal integral).** $\int_0^1\int_{d_n(x,y)<r_0}\tilde\rho_t\,d\sigma_n(y)\,dt\le C_9$, uniformly in $x$ and $n$.

*Proof.* We have $d\sigma_n\le2\pi\,d\,\mathrm d d$. Substituting $d=s^{3/5}u$,
$$\int_0^{r_0}(s^6+d^{10})^{-1/2}\,d\,\mathrm dd\le s^{-9/5}\int_0^\infty u(1+u^{10})^{-1/2}\,du .$$
With $t=\cos\theta$, $\int_0^1s^{-9/5}\,dt=\int_0^{\pi/2}(\sin\theta)^{-4/5}\,d\theta<\infty$. $\square$

(The crude Hessian bound loses the true factor $d^4$, so at $t=1$ the bound $d^{-5}$ is not integrable in $y$. The singularity is
nevertheless integrable in $(t,y)$ jointly, which is all that is needed.)

---

## 6. Step 5: assembly

Split $\mathbb S^2(n)^2$ into near-diagonal pairs, near-antipodal pairs and far pairs. Then
$$\operatorname{Var}N\le2\cdot4\pi n^2C_9+C_7\iint_{\mathbb S^2(n)^2}|K|\,d\sigma_n\,d\sigma_n .$$
For the far term,
$$\int_{\mathbb S^2(n)}|P_n(\langle x,y\rangle)|\,d\sigma_n(y)=2\pi n^2\int_0^\pi|P_n(\cos\theta)|\sin\theta\,d\theta\le2\pi n^2\Big(\frac2{\pi n}\Big)^{1/2}\int_0^\pi\sqrt{\sin\theta}\,d\theta\le C\,n^{3/2},$$
again by Bernstein's inequality. Hence $\operatorname{Var}N\le Cn^2+Cn^2\cdot n^{3/2}\le Cn^{7/2}$ for $n\ge n_0$, and the trivial bound
covers $n<n_0$. $\blacksquare$

---

## 7. Remarks (Phase 1)

* **Where the loss is.** The only loss is replacing the signed pivotal weight $J_xJ_yK(x,y)$ by $|K|$. Beating $7/2$ needs
  cancellation, or decay of *pivotal* two-point correlations at distances $d\gg1$; the proof above uses neither.
* **External inputs and their hypotheses.**
  - Courant's theorem: any eigenfunction of the first index $k$ has at most $k$ nodal domains.
  - Bernstein's Legendre inequality (Szegő Thm 7.3.3, $0<\theta<\pi$).
  - The positive Fourier expansion of $P_n$, and $P_n'=\sum(2j+1)P_j$.
  - Mehler–Heine (Szegő Thm 8.1.1).
  - Area and coarea formulas for smooth maps between Riemannian manifolds (Federer).
  - Minkowski's determinant inequality (positive semidefinite matrices).
  - The parametric Morse lemma, and isotopy for families with 0 as a regular value.
  - Removability of closed $\mathcal H^{m-1}$-null sets for bounded BV functions (proved inline).
* **Points a hostile audit should press.**
  - Lemma 1.1(c) needs two-point non-degeneracy for *all* $y\ne\pm x$ at fixed $n\ge n_0$; this is supplied by §4.
  - The two GMT identities in §2.3.
  - The fact that every Kac–Rice quantity is computed for $t<1$ only, where $V_t$ is non-degenerate even at $y=\pm x$.
* **Possible prior art (unverified recollection; for the literature check).** Variance upper bounds of the form
  $R^2\int_{B_R}|K|$ for component counts of planar Gaussian fields may already appear in work of Beliaev–McAuley–Muirhead
  (covariance formula for topological events and follow-ups). The spherical-harmonic statement $n^{7/2}$ may be stated or
  implicit there. I have not checked this.

---

## 8. Phase 2 — comparison with `constructor_A.md` and verdict

(Written after Phase 1 was complete.) **Version audited:** `constructor_A.md` as of 2026-12-06, Theorem A(i)–(iii) and
Theorem B; Prop. C, Remark 9.3 (Kostlan) and §10 (lower bound) were read but are not part of the audited claim.

### 8.1 Step-by-step correspondence

| Step | My Phase 1 | constructor_A | Agreement |
|---|---|---|---|
| Boundedness | Courant: $N\le n^2+1$ | F4 (same) | same |
| Discriminant structure | Lemma 1.1. $\Delta_1$ is defined via one antipodal pair. $E_a$ is null by a 5-functional dimension count; $E_b$ is null by two-point non-degeneracy | Lemmas 3.1, 3.4, Cor. 3.3. $\Delta_{deg}$ is null via (★) with $g=\mathbf 1\{\det H=0\}$, which is cleaner; $W_2$ is null under (ND$_n$) | same mechanism |
| Jump | Surgery lemma, $\lvert J\rvert\le2$ | Lemma 3.5: Morse model for $g=f/k_0$, Ehresmann with boundary, cycle count | same |
| BV and removability | Lemma 1.2 (cutoff over a cover with $\sum r_i^{m-1}<\varepsilon$) | Lemma 3.6 (same) | same |
| Interpolation identity | $\partial_tp_t=\sum\partial_{a_i}\partial_{b_i}p_t$, IBP twice, limits at $t\to0,1$ | §4: same; also $\Phi'\ge0$ via Mehler | same |
| Kac–Rice conversion | Area formula plus coarea for $q$; $J\pi/Jq=\lvert\det H\rvert/\lambda$; linear coarea gives $\lambda^2$; total factor 1 | (★) via the parametrisation $F(p,z)$, $J_F=\lvert\det H\rvert/\lambda_1$; Lemma 5.1; total factor $\frac14\cdot4\cdot\frac14$ after double counting | identical constants, normalised differently |
| Hessian factor | Crude bound $\le12\cdot81$ from entry variances | $\le\frac18$ via traceless $H$, $\lvert\det H\rvert=a^2+b^2$, $\sigma_n^2\le\frac18$ (F2, Bochner) | both valid |
| $t$-integration | Minkowski $\det(P+Q)\ge\det P+\det Q$, giving $(s^6+d^{10})^{-1/2}$; integrate in $y$ first ($s^{-9/5}$), then in $t$ | Minkowski in cube-root form; exact $\int_0^1((1-t^2)\alpha+t^2\beta)^{-3/2}dt=1/(\alpha\sqrt\beta)$, giving $s_n^{-1/6}$ per pair | both valid; A's is sharper and cleaner |
| Near-diagonal non-degeneracy | $D(d)\ge c\,d^{10}$, $n\ge n_0$ (Taylor and unimodular row operations, moment convergence) | $s_n\ge5.6\cdot10^{-8}\rho^{10}$, $\rho\le0.044$, **all** $n\ge3$ (divided differences, Hermite–Genocchi, Gegenbauer bounds) | same exponent 10 and the same 4+2 split ($D_G\cdot D_H$ vs. $\det G_4\cdot(1-g^2)$) |
| Middle range | Compactness plus RPW non-degeneracy (analytic continuation $\omega=-iy$) | Lemmas 6.7–6.8 (same argument; Mehler–Heine in $\mathbb C$) | same |
| Far range | Bernstein plus mean-value interpolation for $k',k''$; $k_H=-k'/(n\sin)$ | Sonin energy $u^2+u'^2/Q$ with explicit constants; $s\ge\frac14(1-\beta)$ by the Weierstrass product inequality | both valid |
| Antipodal set | $\tilde\rho_t(x,y)=\tilde\rho_t(x,-y)$ | $s_n(\pi\nu-\rho)=s_n(\rho)$, F3 | same |
| Assembly | Bernstein, $\int\lvert P_n\rvert\sin\theta\lesssim n^{-1/2}$ | Cauchy–Schwarz, $\int_0^1\lvert P_n\rvert\le(2n+1)^{-1/2}$ | same order $n^2\cdot n^{3/2}$ |

### 8.2 Independent checks of constructor_A's explicit constants (re-derived by hand)

- **F2.** $\mathbb E(a^2+b^2)=\frac14-\frac1{2\nu^2}$ follows from integrated Bochner on $\mathbb S^2(\nu)$, using $\int|\nabla g|^2=\int g^2$ when
  $\Delta g=-g$. The rotation-weight argument for independence and scalar covariance is correct.
- **Lemma 3.2.** $DF$ in the stated orthonormal bases, the Schur complement, $\det(DF^TDF)=4\det H^2$ and $J_F=2|\det H|$ are all correct.
- **Prop. 5.2.** The constant is $\frac14\cdot\lambda_1^{-2}\cdot\det A=\frac14$, which matches my factor $\lambda^{-2}\cdot\lambda^2=1$ together with the
  $\frac14$ from the 2-to-1 projections.
- **Lemma 5.4.** The antiderivative $t/(\alpha\sqrt{\alpha+(\beta-\alpha)t^2})$ is correct, and $(\det A)^{-5/6}=2^{5/3}$.
- **Lemma 6.2.**
  - Gegenbauer ratios: $3C^{5/2}_{n-2}(1)/C^{3/2}_{n-1}(1)=(\nu^2-2)/4$ and $5C^{7/2}_{n-3}(1)/C^{5/2}_{n-2}(1)=(\nu^2-6)/6$.
  - Chain of inequalities: $h\ge\frac12$, $1-g\ge\frac{115}{2304}\rho^2$, $g\ge\frac14$, and $1-g^2\ge0.0624\rho^2\ge\rho^2/21$.
- **Lemma 6.3.** $\alpha_1,\alpha_2,\alpha_3$ follow from the Legendre ODE with $\cot$ expanded. This gives $m_4=\frac{3\lambda-2}{8\lambda}$,
  $m_6=\frac{5\lambda^2-10\lambda+8}{16\lambda^2}$ and $D_4=\frac{(\lambda-2)^2(\lambda-6)}{512\lambda^3}$, with limit $\frac1{512}$. This agrees with my
  arcsine-moment computation $(1/8)(1/64)$.
- **Lemma 6.4.**
  - The divided-difference map has determinant $\rho^{-4}$.
  - The simplex means are $\int_{\Sigma_2}\tau_2=\frac16$ and $\int_{\Sigma_3}(\tau_2+\tau_3)=\frac1{12}$.
  - The Hadamard perturbation gives $(\frac1{72}+\frac1{48})\rho/\sqrt2\approx0.02455\rho$.
  - The threshold check is $0.0246\cdot0.044\le\sqrt{D_4(3)}/24$, using monotonicity of $D_4$.
- **Lemma 6.6.**
  - Energy bound: $E(\pi/2)\le2/(\pi(n-1))$, by parity cases and Wallis.
  - Pointwise bounds: $|k|^2\le a$, $|k'|\le1.0455\sqrt a$, $|k''|\le1.04106\sqrt a$ and $|\tilde q|\le0.041057\sqrt a$.
  - Totals: $\beta\le9.7143a\le14.49/\rho$, and $\beta=\|A^{-1/2}BA^{-1/2}\|_F^2$.
- **§7.** $3c_1^{-1/6}\rho_1^{1/3}\approx17.1$, $\frac{2^{5/3}}{4\pi}\cdot\frac{4^{1/6}}{\sqrt2}=\frac1{\pi\sqrt2}$, and $(0.63775)^{-1/6}=1.0778$.
  Theorem A(ii) is a valid statement about $\limsup$.

My scratch numerics (§4) are consistent with A's near-diagonal leading coefficient, $D_4(n)\to1/512$, and its far-range lower bound.

### 8.3 Issues found

**No fatal or substantive error.** Minor, non-blocking remarks:
1. **Lemma 5.1, extension to Borel $\varphi$.** Phrase this as "both sides are finite measures on $\ker T$ that agree on $C_b$". The
   monotone-class wording is fine but terse.
2. **Bibliography.** Constructor A attributes the topological-event covariance formula to Beliaev–Muirhead–Rivera (Ann. Probab. 2020),
   which I believe is correct. My Phase 1 remark, and the task prompt, attributed it to Beliaev–McAuley–Muirhead; that was a slip, and it
   does not affect any proof (neither proof uses that formula). The literature agent should confirm the citations of BMM 2025
   (arXiv:2303.07823) for the planar $R^{7/2}$ variance bound. If confirmed, Theorem A is the spherical counterpart of a known planar bound,
   and the novelty is modest (as A itself states in §9.1).
3. **Scope.** Only Theorem A(i) is the claim under audit. Theorem A(ii)–(iii) and Theorem B are also correct by my checks. Prop. C
   (vanishing of the odd and second chaos) is correct: $N$ is even, and Schur's lemma plus the independence of $X/|X|$ from $|X|$ handles
   the second chaos. Remark 9.3 is tagged [sketch] and §10 [open]; they were not audited.

### 8.4 Verdict

**VALID (level 1).** My independent reconstruction from the original hypotheses alone proves $\operatorname{Var}N(f_n)\le Cn^{7/2}$ for all
$n$. It does so by the same mechanism as `constructor_A.md`:
- the exact BV/heat-flow pivotal identity on $\mathcal H_n\cong\mathbb R^{2n+1}$;
- the trivial bound $|J|\le2$;
- the two-point Kac–Rice bound with Minkowski in $t$;
- $\rho^{10}$ near-diagonal non-degeneracy, compactness, and far-range decay, with antipodal symmetry;
- Bernstein or Cauchy–Schwarz for $\int|P_n|$.

Every step and constant of A's proof that I checked holds. The exponent $7/2$ is the limit of this method; the known bound it improves
is $n^{4-2/15}$ (NS 2009/2020, verified).
