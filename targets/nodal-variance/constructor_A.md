# nodal-variance — Constructor A

Problem P127-Q1 (Nazarov–Sodin, *Fluctuations in the number of nodal domains*, J. Math. Phys. 2020): order of growth of
$\operatorname{Var}N(f_n)$, where $N(f_n)$ is the number of nodal domains (equivalently, of nodal components) of the random spherical
harmonic of degree $n$.

Author: Paata Ivanisvili. Status of everything below: first construction. **Nothing here has been audited or blindly reconstructed
yet.** Tags follow `targets/ROLES.md`.

---

## 0. Summary

**Theorem A (upper bound).** There is an absolute constant $C$ such that
$$\operatorname{Var}N(f_n)\le C\,n^{7/2}\qquad(n\ge1),\qquad\text{and}\qquad \limsup_{n\to\infty}n^{-7/2}\operatorname{Var}N(f_n)\le\frac{1}{\pi\sqrt2}\approx0.2251 .$$
[proved — full proof below; audit pending]

Previously known: $\operatorname{Var}N(f_n)\lesssim n^{4-2/15}$ (from the $\varepsilon^{15}$ concentration of Nazarov–Sodin 2009, quoted in
NS 2020 §1), and the trivial $n^4$ (Courant). The exponent improves from $4-2/15\approx3.867$ to $3.5$.

**What exactly is new (to our knowledge; literature check of 2026-12-06 recorded in `NOTE.md` §3).**
1. The bound $O(n^{7/2})$ on $\mathbb S^2$. It is the spherical counterpart of the planar random-plane-wave (RPW) bound $O(R^{7/2})$ of
   Beliaev–McAuley–Muirhead (BMM, Ann. IHP 2025, arXiv:2303.07823), with $R\asymp n$, since the area of $\mathbb S^2(\nu)$ is $\asymp n^2$. The proof is not a
   transcription of theirs. We use neither the topological-event covariance formula nor stationarity. Because $\mathcal H_n\cong\mathbb R^{2n+1}$
   is finite-dimensional, $N$ is a BV function on $\mathbb R^{2n+1}$ whose jump set is the discriminant. The variance is then the
   time integral of an exact heat-flow ("pivotal") identity (Theorem B), which is bounded by a two-point Kac–Rice integral.
2. An explicit bound $\operatorname{Var}N(f_n)\le V(n)$ (Theorem A(iii)), valid for every $n\ge3$ satisfying an explicit
   non-degeneracy condition (ND$_n$). (ND$_n$) is proved for $n\ge n_0$, with $n_0$ non-explicit (compactness). It is checked numerically for all
   tested $3\le n\le800$.
3. Explicit uniform-in-$n$ non-degeneracy estimates for the two-point vector $\big((f,\nabla f)(p),(f,\nabla f)(q)\big)$:
   - $\det\operatorname{Cov}\ge5.6\cdot10^{-8}\rho^{10}$ for $\rho\le0.044$ and all $n\ge3$ (Cor. 6.5);
   - a far-range bound $\ge\frac14(1-14.49/\rho)$ for $40\le\rho\le\pi\nu/2$ (Lemma 6.6).
4. Minor: the odd and second Wiener chaos components of $N$ vanish (Prop. C). This is elementary and likely folklore.

**Limits.** The bound $V(n)$ is itself $\ge c\,n^{7/2}$ (Remark 9.2), so $7/2$ is the limit of any argument that discards the signs of
the pivotal correlations; the same limit applies to BMM in the plane. The conjectured order is $n^2$ (Bogomolny–Schmit). Our Monte Carlo gives
$\operatorname{Var}N/n^2\approx0.12$–$0.13$ for $20\le n\le160$ [numerical]. **No improvement of the lower bound is claimed** (§10: open; a
smallest missing lemma is stated).

The claims ledger is in §12.

---

## 1. Setting, notation, standing facts

- $n\ge1$, $D:=2n+1$, $\nu:=\sqrt{n(n+1)}$. We work on the sphere $\mathbb S^2(\nu)\subset\mathbb R^3$ of radius $\nu$ (area $4\pi\nu^2$), with
  geodesic distance $d$ and area measure $dA$. For $p,q\in\mathbb S^2(\nu)$ put $\rho:=d(p,q)\in[0,\pi\nu]$ and $\theta:=\rho/\nu$.
- $\mathcal H_n$: degree-$n$ spherical harmonics on $\mathbb S^2(\nu)$, i.e. functions $x\mapsto h(x/\nu)$. Let $Y=(Y_1,\dots,Y_D)$ be a basis with
  $$\textstyle\sum_iY_i(x)Y_i(y)=K(x,y):=P_n\big(\cos(d(x,y)/\nu)\big).$$
  Such a basis exists: take $\sqrt{4\pi/D}$ times an $L^2(\mathbb S^2)$-orthonormal basis, by the addition theorem.
- For $\xi\in\mathbb R^D$ put $f_\xi:=\langle\xi,Y\rangle$. The map $\xi\mapsto f_\xi$ is a linear isomorphism $\mathbb R^D\to\mathcal H_n$. The random
  spherical harmonic is $f_n=f_X$ with $X\sim N(0,I_D)$; constant multiples do not change nodal sets.
- For $\xi\notin\Delta$ (defined below), $Z(f_\xi):=\{f_\xi=0\}$ is a smooth closed curve, and $N(\xi)$ denotes its number of connected components.
  The number of nodal domains is $N(\xi)+1$ (a disjoint union of $c$ smooth circles in $\mathbb S^2$ has complement with $c+1$
  components), so both counts have the same variance.
- Frames: $(e_1,e_2)$ is an orthonormal frame of $T_p\mathbb S^2(\nu)$, and $H_\xi(p)$ is the Riemannian Hessian of $f_\xi$ at $p$ as a
  $2\times2$ symmetric matrix in that frame.
- $U_\xi(p):=(f_\xi(p),e_1f_\xi(p),e_2f_\xi(p))=M(p)\xi$, where $M(p)$ is the $3\times D$ matrix with rows $Y(p),\ e_1Y(p),\ e_2Y(p)$.
- $C_0(\xi):=\{p:\ U_\xi(p)=0\}$ (critical points on the zero level); $L_p:=\ker M(p)$.
- Discriminant $\Delta:=\{\xi:\ C_0(\xi)\neq\emptyset\}$. $\Delta_{reg}:=\{\xi\in\Delta:\ C_0(\xi)=\{p,-p\}$ for some $p$, and $H_\xi(p)$
  is non-degenerate$\}$; $\Delta_{sing}:=\Delta\setminus\Delta_{reg}$.
- $X,\tilde X$ are independent $N(0,I_D)$. For $t\in[0,1]$, $X^t:=tX+\bar t\tilde X$ with $\bar t:=\sqrt{1-t^2}$; $\gamma_t$ is the density of
  $(X,X^t)$ on $\mathbb R^D\times\mathbb R^D$ ($0\le t<1$); and $\Phi(t):=\mathbb E[N(X)N(X^t)]$.
- $A:=\operatorname{Cov}U_X(p)$, $B(p,q):=\operatorname{Cov}(U_X(p),U_X(q))=M(p)M(q)^T$, $S(p,q):=A-B^TA^{-1}B$, $s_n(\rho):=\det S(p,q)$.

**F1 (one-point covariance).** $k(\rho):=P_n(\cos(\rho/\nu))$ satisfies $k(0)=1$, $k'(0)=0$, $k''(0)=-P_n'(1)/\nu^2=-\frac12$. Hence
$A=M(p)M(p)^T=\operatorname{diag}(1,\frac12,\frac12)$: the rows $Y(p),e_1Y(p),e_2Y(p)$ are orthogonal with norms $1,2^{-1/2},2^{-1/2}$.
Moreover $\det A=\frac14$. Put $\lambda_1:=\frac12$ (the gradient variance).
*Proof.* $\operatorname{Var}e_if(p)=-k''(0)$ and $\operatorname{Cov}(f,e_if)(p)=k'(0)=0$. $\operatorname{Cov}(e_1f,e_2f)(p)=0$ by the reflection
fixing $p$ and $e_1$. $\square$ [proved — elementary]

**F2 (Hessian).** $\Delta_{\mathbb S^2(\nu)}f=-f$ on $\mathcal H_n$ (eigenvalue $n(n+1)/\nu^2=1$). Write
$H_f(p)=-\frac{f(p)}2I+\begin{pmatrix}a&b\\b&-a\end{pmatrix}$, so $(a,b)$ is the traceless part. For $f=f_X$, $(a,b)$ is
independent of $(f(p),\nabla f(p))$ and has covariance $\sigma_n^2I_2$, where $\sigma_n^2=\frac18-\frac1{4\nu^2}$.
*Proof.* Bochner's formula on $\mathbb S^2(\nu)$ (Gauss curvature $\nu^{-2}$), integrated, gives for $g\in\mathcal H_n$
$$\textstyle\int|\operatorname{Hess}g|^2=(1-\nu^{-2})\int|\nabla g|^2=(1-\nu^{-2})\int g^2 .$$
Apply this to $g=f_X$ and take expectations. By rotation invariance (F5), $\mathbb E|H|_F^2=1-\nu^{-2}$, since $\mathbb Ef(p)^2=1$. Also
$|H|_F^2=\frac{f^2}2+2(a^2+b^2)$, so $\mathbb E(a^2+b^2)=\frac14-\frac1{2\nu^2}$.

Rotation by $\varphi$ about the axis through $p$ preserves the law and acts on frames as follows: $\nabla f(p)\mapsto r_\varphi\nabla f(p)$,
$(a,b)\mapsto r_{2\varphi}(a,b)$, and $f(p)$ is fixed. In complex notation, $\operatorname{Cov}$ between $a+ib$ and $f(p)$, $w$, $\bar w$
(with $w=\partial_1f+i\partial_2f$) is multiplied by $e^{2i\varphi}$, $e^{i\varphi}$, $e^{3i\varphi}$ respectively, so all of these
covariances vanish. Likewise $\operatorname{Cov}(a,b)$ commutes with all $r_{2\varphi}$, so it is scalar. For a Gaussian vector,
uncorrelated implies independent. $\square$ [proved — full proof below; audit pending]

**F3 (antipodal symmetry).** $f(-x)=(-1)^nf(x)$ on $\mathcal H_n$. Hence $Y(-x)=(-1)^nY(x)$, $C_0(\xi)=-C_0(\xi)$, $|K(\pm p,\pm q)|=|K(p,q)|$,
and in frames transported by the antipodal map, $H_\xi(-p)=(-1)^nH_\xi(p)$. [proved — elementary]

**F4 (Courant).** The eigenvalue $n(n+1)$ first occurs at position $n^2+1$, so $f\in\mathcal H_n$ has at most $n^2+1$ nodal domains
(Courant's nodal domain theorem, Courant–Hilbert vol. I, VI §6). Hence $N\le n^2$ off $\Delta$ and $\operatorname{Var}N\le n^4$. [proved — classical]

**F5 (rotation invariance).** For $R\in O(3)$ there is $\varrho(R)\in O(D)$ with $f_\xi\circ R^{-1}=f_{\varrho(R)\xi}$: the maps $Y\circ R^{-1}$
and $Y$ have the same Gram kernel $K$. Hence $N(\varrho\xi)=N(\xi)$, $\varrho\Delta=\Delta$, the law of $X$ is $\varrho$-invariant, and all two-point
quantities depend only on $d(p,q)$. $R\mapsto\varrho(R)$ is the standard real representation of $SO(3)$ on $\mathcal H_n$, which is
irreducible and absolutely irreducible: its complexification is the irreducible representation of dimension $2n+1$. [proved — classical]

**F6 (homogeneity).** For $\lambda\ne0$, $Z(f_{\lambda\xi})=Z(f_\xi)$. Hence $N(\lambda\xi)=N(\xi)$ and $\lambda\Delta=\Delta$. [proved — trivial]

---

## 2. Statements

**Condition (ND$_n$).** $s_n(\rho)>0$ for every $\rho\in(0,\pi\nu)$. Equivalently, for $q\neq\pm p$ the six vectors
$Y(p),e_iY(p),Y(q),e_iY(q)$ are linearly independent. Indeed, their Gram matrix is $\Sigma_1=\begin{pmatrix}A&B\\B^T&A\end{pmatrix}$, and
$\det\Sigma_1=\det A\cdot s_n$. This needs $D\ge6$, i.e. $n\ge3$.

**Theorem A.**
- (i) $\operatorname{Var}N(f_n)\le Cn^{7/2}$ for all $n\ge1$, with $C$ absolute.
- (ii) $\limsup_{n\to\infty}n^{-7/2}\operatorname{Var}N(f_n)\le1/(\pi\sqrt2)$.
- (iii) For every $n\ge3$ for which (ND$_n$) holds,
  $$\operatorname{Var}N(f_n)\ \le\ V(n):=\frac{2^{5/3}}{8\pi}\,\nu^4\int_0^\pi|P_n(\cos\theta)|\,s_n(\nu\theta)^{-1/6}\sin\theta\,d\theta\ <\infty .$$

(ND$_n$) holds for all $n\ge n_0$ (Prop. 6.9). [proved — full proof below; audit pending]

[numerical] (ND$_n$) holds for all tested $3\le n\le800$. $V(n)/n^{7/2}$ decreases from $2.49$ ($n=3$) to $0.194$ ($n=1280$), and $V(n)<n^4$
for every tested $n\ge4$ ($n=4,\dots,10$ and $20,40,\dots,1280$; §11). At $n=3$, $V(3)\approx116>81=3^4$.

**Theorem B (pivotal identity).** Let $n\ge3$ satisfy (ND$_n$). Then:
- $H^{D-1}(\Delta_{sing})=0$.
- $N\in BV_{loc}(\mathbb R^D)$ with $DN=J\,\mathbf v\,H^{D-1}\llcorner\Delta_{reg}$. Here $\mathbf v(\xi):=Y(p(\xi))$ for a choice
  $p(\xi)\in C_0(\xi)$ is a unit normal to $\Delta_{reg}$ at $\xi$, and $J(\xi)\in\mathbb Z$, $|J|\le2$, is the jump of $N$ across $\Delta_{reg}$ in
  direction $\mathbf v(\xi)$. The product $J\mathbf v$ does not depend on the choice of $p(\xi)$.
- $\Phi\in C([0,1])\cap C^1((0,1))$, and for $0<t<1$
  $$\Phi'(t)=\iint_{\Delta_{reg}\times\Delta_{reg}}J(\xi)J(\eta)\,K\big(p(\xi),p(\eta)\big)\,\gamma_t(\xi,\eta)\,dH^{D-1}(\xi)\,dH^{D-1}(\eta),$$
  and $\operatorname{Var}N(f_n)=\int_0^1\Phi'(t)\,dt$.

[proved — full proof below; audit pending]

**Proposition C.** For every $n\ge1$, $\Pi_kN=0$ for all odd $k$ and for $k=2$, where $\Pi_k$ is the projection onto the $k$-th Wiener
chaos of $L^2(\mathbb R^D,\gamma_D)$. Hence $\operatorname{Var}N=\sum_{k\ge4\ \mathrm{even}}\|\Pi_kN\|^2$ and
$\Phi(t)=(\mathbb EN)^2+\sum_{k\ge4\ \mathrm{even}}t^k\|\Pi_kN\|^2$. [proved — full proof below; audit pending]

---

## 3. The discriminant and the structure of $N$

**Lemma 3.1 (regular part).**
- (a) $\Delta$ is closed, $\lambda\Delta=\Delta$ for $\lambda\neq0$, and $\Delta$ is Lebesgue-null for every $n\ge1$.
- (b) Let $\xi_0\in\Delta_{reg}$ with $C_0(\xi_0)=\{\pm p_0\}$. There are an open set $\mathcal U\ni\xi_0$ and a smooth map
  $p:\mathcal U\to\mathbb S^2(\nu)$ with $p(\xi_0)=p_0$ such that:
  - $p(\xi)$ is a non-degenerate critical point of $f_\xi$;
  - $c(\xi):=f_\xi(p(\xi))$ satisfies $\nabla c(\xi)=Y(p(\xi))$, a unit vector;
  - $\Delta\cap\mathcal U=\{c=0\}\cap\mathcal U\subset\Delta_{reg}$.

  Consequently $\Delta_{reg}$ is relatively open in $\Delta$ and is a smooth hypersurface with unit normal $\mathbf v(\xi)=Y(p(\xi))$, and
  $\Delta_{sing}$ is closed. Shrinking $\mathcal U$, one may assume $\mathcal U=\Psi((-\varepsilon,\varepsilon)\times W)$, where $W\subset\mathbb R^{D-1}$ is a ball
  and $\Psi$ is a diffeomorphism with $c(\Psi(\kappa,w))=\kappa$; then $\mathcal U_\pm:=\{\pm c>0\}\cap\mathcal U$ are connected.

*Proof.* (a) $W:=\{(p,\xi):M(p)\xi=0\}$ is closed in $\mathbb S^2(\nu)\times\mathbb R^D$, and projection along the compact factor is closed, so
$\Delta=\pi_2(W)$ is closed. $M(p)$ has rank 3 for every $p$ (F1), so $W$ is a smooth vector bundle of rank $D-3$ over $\mathbb S^2(\nu)$, a
$(D-1)$-manifold. Its smooth image $\Delta$ is therefore Lebesgue-null. Homogeneity is F6.

(b) In a chart near $p_0$, $G(p,\xi):=\nabla f_\xi(p)$ has $\partial_pG(p_0,\xi_0)=H_{\xi_0}(p_0)$, which is invertible. By the implicit function
theorem there are neighbourhoods $\mathcal V\ni p_0$, $\mathcal U\ni\xi_0$ and a smooth $p:\mathcal U\to\mathcal V$ such that $p(\xi)$ is the unique
critical point of $f_\xi$ in $\mathcal V$, and it is non-degenerate. The chain rule gives
$\partial_\xi c=Y(p(\xi))+Dp^T\nabla f_\xi(p(\xi))=Y(p(\xi))$, with $|Y|=1$ by F1. By F3, $-p(\xi)$ is the unique critical point in $-\mathcal V$,
with value $\pm c(\xi)$. The function $|f_{\xi_0}|+|\nabla f_{\xi_0}|$ is positive on the compact set $\mathbb S^2(\nu)\setminus(\mathcal V\cup-\mathcal V)$.
By joint continuity, after shrinking $\mathcal U$, no $f_\xi$ with $\xi\in\mathcal U$ has a level-0 critical point outside $\mathcal V\cup-\mathcal V$.
Hence $C_0(\xi)=\{\pm p(\xi)\}$ if $c(\xi)=0$ and $C_0(\xi)=\emptyset$ otherwise. The straightening $\Psi$ exists because $\nabla c\ne0$. $\square$
[proved — full proof below; audit pending]

**Lemma 3.2 (area formula for $\Delta$).** For every Borel $g:\mathbb S^2(\nu)\times\mathbb R^D\to[0,\infty]$,
$$\int_{\mathbb R^D}\sum_{p\in C_0(\xi)}g(p,\xi)\,dH^{D-1}(\xi)=\frac1{\lambda_1}\int_{\mathbb S^2(\nu)}\int_{L_p}g(p,\xi)\,|\det H_\xi(p)|\,dH^{D-3}(\xi)\,dA(p),\qquad\lambda_1^{-1}=2 .\tag{★}$$

*Proof.* Fix a chart domain $U\subset\mathbb S^2(\nu)$ carrying a smooth orthonormal frame $(e_1,e_2)$ and a smooth orthonormal frame
$(b_1,\dots,b_{D-3})$ of $L_p$. The latter is obtained by Gram–Schmidt from $\Pi_pb_j^0$, where $\Pi_p=I-M(p)^TA^{-1}M(p)$ is smooth.

Let $F:U\times\mathbb R^{D-3}\to\mathbb R^D$, $F(p,z)=\sum_jz_jb_j(p)$. Then $F^{-1}(\xi)\cong C_0(\xi)\cap U$. The area formula (Federer 3.2.3 and
3.2.46; locally Lipschitz maps from a $(D-1)$-dimensional Riemannian manifold into $\mathbb R^D$; Borel integrands $\ge0$) gives
$$\int h\,J_F=\int_{\mathbb R^D}\sum_{F^{-1}(\xi)}h\,dH^{D-1}.$$

Jacobian. At $(p,z)$ put $\xi=F(p,z)\in L_p$, and for $v\in T_p$ put $w_v:=\partial_vF=\sum z_j\partial_vb_j(p)$. Differentiate the identities
$\langle b_j(p'),Y(p')\rangle=0$ and $\langle b_j(p'),e_iY(p')\rangle=0$ in $p'$:
- $\langle w_v,Y(p)\rangle=-\partial_vf_\xi(p)=0$;
- $\langle w_v,e_iY(p)\rangle=-\partial_v(e_if_\xi)(p)=-H_\xi(p)(v,e_i)$, since the connection term multiplies $\nabla f_\xi(p)=0$.

In the orthonormal bases $(\sqrt2e_1Y,\sqrt2e_2Y,Y,b_1,\dots,b_{D-3})$ of $\mathbb R^D$ and $(e_1,e_2,\partial_{z_1},\dots)$ of the domain,
$$DF=\begin{pmatrix}-\sqrt2H_\xi(p)&0\\0&0\\ *&I_{D-3}\end{pmatrix}.$$
A Schur complement gives $\det(DF^TDF)=\det(2H^2)$, so $J_F=2|\det H_\xi(p)|=|\det H_\xi(p)|/\lambda_1$. Apply the area formula with
$h(p,z)=g(p,F(p,z))$; note that $F(p,\cdot)$ is an isometry onto $L_p$. Finally sum over a countable Borel partition of the sphere into such
$U$. $\square$ [proved — full proof below; audit pending]

**Corollary 3.3.**
- (a) $H^{D-1}(\Delta\cap B_R)=R^{D-1}H^{D-1}(\Delta\cap B_1)<\infty$.
- (b) $\Delta_{deg}:=\{\xi:$ some $p\in C_0(\xi)$ has $\det H_\xi(p)=0\}$ is $H^{D-1}$-null.

*Proof.* (a) Take $g=\mathbf 1_{B_R}(\xi)$. On $\Delta$, $\#C_0\ge1$, and $|\det H_\xi(p)|\le C_n|\xi|^2$, so the right side of (★) is at most
$2\cdot4\pi\nu^2\cdot C_nR^2\cdot\omega_{D-3}R^{D-3}<\infty$. The scaling identity is homogeneity. (b) Take $g=\mathbf 1\{\det H_\xi(p)=0\}$; the
right side of (★) vanishes. $\Delta_{deg}$ is a projection of a $\sigma$-compact set, hence measurable. $\square$ [proved — full proof below; audit pending]

**Lemma 3.4 (singular part is null).** If $n\ge3$ and (ND$_n$) holds, then $H^{D-1}(\Delta_{sing})=0$.

*Proof.* Let $\xi\in\Delta\setminus\Delta_{deg}$ be such that $C_0(\xi)\subset\{p,-p\}$ for some $p$. By F3, $C_0(\xi)=\{p,-p\}$, so $\xi\in\Delta_{reg}$.
Hence $\Delta_{sing}\subset\Delta_{deg}\cup\pi_3(W_2)$, where
$$W_2:=\{(p,q,\xi):(p,q)\in\Omega,\ M(p)\xi=0=M(q)\xi\},\qquad\Omega:=\{q\neq\pm p\}.$$
By (ND$_n$), the $6\times D$ matrix $\binom{M(p)}{M(q)}$ has rank 6 on $\Omega$. So $W_2$ is a smooth vector bundle of rank $D-6$ over the
4-manifold $\Omega$, a $(D-2)$-manifold, and its smooth image $\pi_3(W_2)$ is $H^{D-1}$-null. Combine with Cor. 3.3(b). $\square$
[proved — full proof below; audit pending]

**Lemma 3.5 (constancy and jump).**
- (a) $N$ is locally constant on $\mathbb R^D\setminus\Delta$.
- (b) Let $\xi_0\in\Delta_{reg}$, and let $\mathcal U,c,\mathcal U_\pm$ be as in Lemma 3.1. Then $N\equiv N_\pm$ on $\mathcal U_\pm$, and
  $J(\xi_0):=N_+-N_-$ satisfies $|J(\xi_0)|\le2$. Here $+$ is the side into which $\mathbf v=\nabla c$ points. Changing $p(\xi)$ to
  $-p(\xi)$ multiplies both $\mathbf v$ and $J$ by $(-1)^n$, so $J\mathbf v$ is well defined.

*Proof.* (a) Let $B$ be a ball in $\mathbb R^D\setminus\Delta$. Then $\mathcal Z_B:=\{(x,\xi)\in\mathbb S^2(\nu)\times B: f_\xi(x)=0\}$ is a smooth
manifold, since $\partial_\xi f_\xi(x)=Y(x)\neq0$. The projection $\mathcal Z_B\to B$ is proper, and it is a submersion because
$\nabla_xf_\xi(x)\ne0$ on $\mathcal Z_B$. By Ehresmann's fibration theorem it is a trivial fibration over the contractible $B$, so all fibres
$Z(f_\xi)$, $\xi\in B$, are diffeomorphic.

(b) Constancy on the connected open sets $\mathcal U_\pm\subset\mathbb R^D\setminus\Delta$ follows from (a). For the jump, let $\mathbf v_0=Y(p_0)$,
$k_0:=f_{\mathbf v_0}=K(p_0,\cdot)$ and $f_\kappa:=f_{\xi_0+\kappa\mathbf v_0}=f_{\xi_0}+\kappa k_0$. Since $c(\xi_0+\kappa\mathbf v_0)=\kappa+o(\kappa)$, we have
$N_\pm=N(f_{\pm\kappa})$ for small $\kappa>0$.

*Step 1 (local model).* $k_0(\pm p_0)=(\pm1)^n\ne0$, so $|k_0|\ge\frac12$ on small balls around $\pm p_0$. There $Z(f_\kappa)=\{g=-\kappa\}$ with
$g:=f_{\xi_0}/k_0$. At $\pm p_0$, $g$ vanishes to first order and $\operatorname{Hess}g=\operatorname{Hess}f_{\xi_0}/k_0$. This Hessian is
traceless (F2 with $f=0$) and non-degenerate, hence indefinite. By the Morse lemma (Milnor, *Morse Theory*, Lemma 2.2) there are local
coordinates with $g=x_1^2-x_2^2$.

Let $E_\pm=\{x_1^2+x_2^2\le\delta^2\}$ in these coordinates, disjoint. For $0<|\kappa|<\delta^2/2$, $Z(f_\kappa)\cap E_\pm$ consists of two disjoint
arcs. They meet $\partial E_\pm$ transversally (where $x_1x_2\neq0$) at the four points
$\big(\pm\sqrt{(\delta^2-\kappa)/2},\pm\sqrt{(\delta^2+\kappa)/2}\big)$, which depend continuously on $\kappa$. For $\kappa>0$ the arcs join
the two points with $x_2>0$ and the two with $x_2<0$; for $\kappa<0$ they join the two points with $x_1>0$ and the two with $x_1<0$.

*Step 2 (outside).* $M':=\mathbb S^2(\nu)\setminus\operatorname{int}(E_+\cup E_-)$ is a compact surface with boundary. There is $\kappa_0>0$ such
that for $|\kappa|<\kappa_0$, $\nabla f_\kappa\ne0$ on $Z(f_\kappa)\cap M'$. Otherwise a limit point would lie in
$C_0(\xi_0)\cap M'=\emptyset$. By Step 1, $Z(f_\kappa)\pitchfork\partial M'$. So
$\mathcal Z:=\{(x,\kappa)\in M'\times(-\kappa_0,\kappa_0):f_\kappa(x)=0\}$ is a smooth surface with boundary, and the projection to $\kappa$ is a
proper submersion whose restriction to $\partial\mathcal Z$ is also a submersion. By Ehresmann's theorem for manifolds with boundary
(hypotheses: proper submersion, restriction to the boundary a submersion), it is a trivial fibration. The trivialization carries the
endpoint set at $\kappa=0$ continuously to the endpoint set at $\kappa$. Since the 8 endpoints move continuously and stay distinct, each
endpoint is carried to its continuation. Hence (1) the pairing $P_{out}$ of the 8 endpoints by arcs of $Z(f_\kappa)\cap M'$ is independent of
$\kappa$, and (2) the number $c_{out}$ of closed components contained in $\operatorname{int}M'$ is independent of $\kappa$.

*Step 3 (count).* For $0<|\kappa|<\min(\kappa_0,\delta^2/2)$, $N(f_\kappa)=c_{out}+\operatorname{cyc}(G_\kappa)$, where $G_\kappa$ is the
2-regular multigraph on the 8 endpoints with edge set $P_{out}\cup P_{in}(\kappa)$ (inner arcs). $P_{in}(\kappa)$ depends only on
$\operatorname{sign}\kappa$, separately in $E_+$ and $E_-$.

Claim: replacing the two edges on four vertices $u_1,\dots,u_4$ by another perfect matching of $\{u_1,\dots,u_4\}$ changes $\operatorname{cyc}$
by at most 1. Indeed, deleting the two edges leaves the untouched cycles plus exactly two paths with endpoint set $\{u_1,\dots,u_4\}$; any
perfect matching closes these two paths into one or two cycles.

Applying the claim at $E_+$ and then at $E_-$ gives $|N_+-N_-|=|\operatorname{cyc}(G_\kappa)-\operatorname{cyc}(G_{-\kappa})|\le2$. The sign
rule follows from $Y(-p)=(-1)^nY(p)$. $\square$ [proved — full proof below; audit pending]

**Lemma 3.6 (BV structure).** If $n\ge3$ and (ND$_n$) holds, then $N\in BV_{loc}(\mathbb R^D)\cap L^\infty$, $DN=J\mathbf v\,H^{D-1}\llcorner\Delta_{reg}$, and
$|DN|(B_R)\le2H^{D-1}(\Delta\cap B_R)\le C_nR^{D-1}$.

*Proof.* *Step 1 (away from $\Delta_{sing}$).* Let $\psi\in C_c^1(\mathbb R^D\setminus\Delta_{sing};\mathbb R^D)$. Cover $\operatorname{supp}\psi$ by finitely
many balls in $\mathbb R^D\setminus\Delta$ (where $N$ is constant) and boxes $\mathcal U$ as in Lemma 3.1, and use a subordinate partition of unity.
For $\psi$ supported in a box, the Gauss–Green theorem on the $C^1$ domains $\mathcal U_\pm$ (outer normals $\mp\mathbf v$ along
$\Delta\cap\mathcal U$) gives
$$\int N\operatorname{div}\psi=N_+\!\int_{\mathcal U_+}\!\operatorname{div}\psi+N_-\!\int_{\mathcal U_-}\!\operatorname{div}\psi=-\int_{\Delta\cap\mathcal U}J\langle\psi,\mathbf v\rangle\,dH^{D-1}.$$
Summing over the cover, $\int N\operatorname{div}\psi=-\int_{\Delta_{reg}}J\langle\psi,\mathbf v\rangle dH^{D-1}$.

*Step 2 (removing $\Delta_{sing}$).* Let $\psi\in C_c^1(B_R;\mathbb R^D)$ and $K_s:=\Delta_{sing}\cap\bar B_R$, which is compact and $H^{D-1}$-null by
Lemma 3.4. Given $\delta\in(0,1)$, cover $K_s$ by finitely many balls $B(x_i,r_i)$ meeting $K_s$, with $r_i<\delta$ and $\sum r_i^{D-1}<\delta$.
Take cut-offs $\chi_i\in C_c^\infty(B(x_i,2r_i))$ with $\chi_i=1$ on $B(x_i,r_i)$ and $|\nabla\chi_i|\le2/r_i$, and put
$\varphi_\delta:=1-\prod_i(1-\chi_i)$. Then:
- $0\le\varphi_\delta\le1$;
- $\varphi_\delta=1$ near $K_s$;
- $\operatorname{supp}\varphi_\delta\subset\{\operatorname{dist}(\cdot,K_s)<3\delta\}$;
- $\int|\nabla\varphi_\delta|\le\sum_i(2/r_i)\omega_D(2r_i)^D\le C_D\delta$.

Apply Step 1 to $(1-\varphi_\delta)\psi$:
$$\int N(1-\varphi_\delta)\operatorname{div}\psi-\int N\langle\nabla\varphi_\delta,\psi\rangle=-\int_{\Delta_{reg}}J(1-\varphi_\delta)\langle\psi,\mathbf v\rangle\,dH^{D-1}.$$
Let $\delta\to0$. The second term is bounded by $n^2\|\psi\|_\infty C_D\delta$. Moreover $\varphi_\delta\to0$ pointwise off $K_s$, $K_s$ is Lebesgue-null,
$K_s\cap\Delta_{reg}=\emptyset$, $|J|\le2$ and $H^{D-1}(\Delta\cap B_R)<\infty$. Dominated convergence on both sides gives
$\int N\operatorname{div}\psi=-\int_{\Delta_{reg}}J\langle\psi,\mathbf v\rangle\,dH^{D-1}$ for all $\psi\in C^1_c$. The mass bound follows from
$|J|\le2$ and Cor. 3.3. $\square$ [proved — full proof below; audit pending]

---

## 4. Proof of Theorem B

The first two items of Theorem B are Lemmas 3.4–3.6.

*Continuity of $\Phi$ on $[0,1]$.* As $t\to t_0$, $(X,X^t)\to(X,X^{t_0})$ surely. $X^{t_0}\sim N(0,I_D)$ avoids the Lebesgue-null closed set $\Delta$
a.s. (Lemma 3.1(a)), and $N$ is locally constant off $\Delta$. Since $|N|\le n^2$, dominated convergence gives continuity. In particular
$\Phi(0)=(\mathbb EN)^2$ and $\Phi(1)=\mathbb EN^2$.

*Heat identity.* $\gamma_t(x,y)=\prod_{i=1}^Dg_t(x_i,y_i)$ with $g_t(a,b)=(2\pi\bar t)^{-1}\exp\!\big(-\frac{a^2-2tab+b^2}{2\bar t^2}\big)$. A direct
computation, checked symbolically in `code_A/check_identities.py`(a), gives $\partial_tg_t=\partial_a\partial_bg_t$. Hence
$$\partial_t\gamma_t=\sum_{i=1}^D\partial_{x_i}\partial_{y_i}\gamma_t .$$
The exponent satisfies $\frac{|x|^2-2t\langle x,y\rangle+|y|^2}{2\bar t^2}\ge\frac{|x|^2+|y|^2}{2(1+t)}\ge\frac{|x|^2+|y|^2}4$. So on
$t\in[t_1,t_2]\subset(0,1)$, all derivatives of $\gamma_t$ used below are bounded by $C(1+|x|+|y|)^4e^{-(|x|^2+|y|^2)/4}$. Differentiation
under the integral is therefore justified: $\Phi\in C^1((0,1))$ and
$\Phi'(t)=\sum_i\iint N(x)N(y)\,\partial_{x_i}\partial_{y_i}\gamma_t\,dx\,dy$.

*Integration by parts.* Fix $y$ and $h(x):=\partial_{y_i}\gamma_t(x,y)$. Let $\chi_R=\chi(\cdot/R)$, where $\chi\in C_c^\infty$ equals 1 on $B_1$. By
Lemma 3.6, $\int N\partial_{x_i}(\chi_Rh)=-\int\chi_Rh\,dD_iN$. Let $R\to\infty$, using $|N|\le n^2$, Gaussian decay of $h,\nabla h$ and
$|DN|(B_R)\le C_nR^{D-1}$. This gives $\int N\partial_{x_i}h\,dx=-\int_{\Delta_{reg}}J\mathbf v_i\,h\,dH^{D-1}$.

The function $(\xi,y)\mapsto|\partial_{y_i}\gamma_t(\xi,y)|$ is integrable for $H^{D-1}\llcorner\Delta\otimes dy$, by the same growth and decay
bounds. By Fubini and the same integration by parts in $y$,
$$\Phi'(t)=\iint_{\Delta_{reg}^2}J(\xi)J(\eta)\langle\mathbf v(\xi),\mathbf v(\eta)\rangle\gamma_t(\xi,\eta)\,dH^{D-1}dH^{D-1}.$$
Finally $\langle\mathbf v(\xi),\mathbf v(\eta)\rangle=\langle Y(p(\xi)),Y(p(\eta))\rangle=K(p(\xi),p(\eta))$.

*Variance.* By Mehler's formula, $\Phi(t)=\sum_kt^k\|\Pi_kN\|^2$ (Ornstein–Uhlenbeck semigroup; e.g. Janson, *Gaussian Hilbert Spaces*,
Ch. 4), so $\Phi'\ge0$ on $(0,1)$. By monotone convergence and continuity,
$\int_0^1\Phi'=\lim(\Phi(b)-\Phi(a))=\Phi(1)-\Phi(0)=\operatorname{Var}N$. $\square$ [proved — full proof below; audit pending]

---

## 5. The explicit bound: proof of Theorem A(iii)

**Lemma 5.1 (Gaussian disintegration on a kernel).** Let $W\sim N(0,\Gamma)$ on $\mathbb R^m$ with $\Gamma>0$ and density $\gamma_W$. Let
$T:\mathbb R^m\to\mathbb R^k$ be linear and onto, and $\varphi\ge0$ Borel. Then
$$\int_{\ker T}\varphi\,\gamma_W\,dH^{m-k}=\sqrt{\det TT^*}\;p_{TW}(0)\;\mathbb E[\varphi(W)\mid TW=0],$$
where $p_{TW}$ is the density of $TW$ and the conditional expectation is the Gaussian-regression version.

*Proof.* The coarea formula for the linear map $T$ (Jacobian $\sqrt{\det TT^*}$), applied to $\varphi\gamma_W\mathbf 1\{Tw\in\mathcal B\}$, gives
$$\sqrt{\det TT^*}\,\mathbb E[\varphi(W)\mathbf 1_{\mathcal B}(TW)]=\int_{\mathcal B}\int_{T^{-1}(y)}\varphi\gamma_W\,dH^{m-k}\,dy$$
for every Borel set $\mathcal B$. Comparing with $\int_{\mathcal B}p_{TW}(y)\mathbb E[\varphi(W)|TW=y]\,dy$ yields the identity for a.e. $y$. Both
sides are continuous in $y$ for bounded continuous $\varphi$, so it holds at $y=0$; a monotone-class argument extends it to Borel
$\varphi\ge0$. $\square$ [proved — full proof below; audit pending]

**Proposition 5.2 (two-point formula).** Let $n\ge3$ satisfy (ND$_n$) and $0<t<1$. Then
$$\iint_{\Delta_{reg}^2}|K(p(\xi),p(\eta))|\,\gamma_t(\xi,\eta)\,dH^{D-1}dH^{D-1}=\frac14\iint_{(\mathbb S^2(\nu))^2}|K(p,q)|\,p_t(p,q)\,dA(p)\,dA(q),$$
where
$$p_t(p,q):=(2\pi)^{-3}(\det\Sigma_t)^{-1/2}\,\mathbb E\big[|\det H_X(p)|\,|\det H_{X^t}(q)|\ \big|\ U_X(p)=0,\ U_{X^t}(q)=0\big]$$
and $\Sigma_t:=\operatorname{Cov}(U_X(p),U_{X^t}(q))=\begin{pmatrix}A&tB\\tB^T&A\end{pmatrix}$.

*Proof.* On $\Delta_{reg}$, $C_0(\xi)=\{\pm p(\xi)\}$, and $|K|$ is invariant under $p\mapsto-p$ (F3). So the double sum over $C_0(\xi)\times C_0(\eta)$
of $|K|$ equals $4|K(p(\xi),p(\eta))|$. $\Delta_{sing}$ is null (Lemma 3.4). Hence the left side equals
$\frac14\iint\sum_{C_0(\xi)}\sum_{C_0(\eta)}|K|\gamma_t$.

Apply (★) in $\xi$ and then in $\eta$, using Tonelli; this gives a factor $\lambda_1^{-2}=4$. Then apply Lemma 5.1 with $W=(X,X^t)$ and
$T=M(p)\oplus M(q)$. Here $\ker T=L_p\times L_q$, $TT^*=A\oplus A$ so $\sqrt{\det TT^*}=\det A=\frac14$, $TW=(U_X(p),U_{X^t}(q))$, and
$p_{TW}(0)=(2\pi)^{-3}(\det\Sigma_t)^{-1/2}$. The total constant is $\frac14\cdot4\cdot\frac14=\frac14$. $\square$
[proved — full proof below; audit pending]

**Lemma 5.3 (Hessian factor).** For all $p,q$ and $t\in(0,1)$, the conditional expectation in $p_t$ is $\le8\sigma_n^4\le\frac18$.

*Proof.* On $\{U_X(p)=0\}$, F2 gives $H_X(p)=\begin{pmatrix}a&b\\b&-a\end{pmatrix}$ and $|\det H_X(p)|=a^2+b^2$; the same holds for $X^t$ at
$q$, with $(a',b')$. Conditioning on the 6-vector $(U_X(p),U_{X^t}(q))=0$ leaves $(a,b,a',b')$ centered Gaussian, and the conditional
covariance of $(a,b)$ is dominated by the unconditional $\sigma_n^2I$; likewise for $(a',b')$, since $X^t\sim N(0,I_D)$. For a centered
Gaussian $Z\in\mathbb R^2$ with covariance $C\le\sigma^2I$,
$$\mathbb E|Z|^4=(\operatorname{tr}C)^2+2\operatorname{tr}C^2\le8\sigma^4 .$$
Cauchy–Schwarz gives $\mathbb E[(a^2+b^2)(a'^2+b'^2)|\cdot]\le8\sigma_n^4\le8/64$. $\square$ [proved — full proof below; audit pending]

**Lemma 5.4 (time integral).** For $q\ne\pm p$, with $s=s_n(d(p,q))$,
$$\int_0^1(\det\Sigma_t)^{-1/2}dt\le(\det A)^{-5/6}s^{-1/6}=2^{5/3}s^{-1/6}.$$

*Proof.* By the Schur complement, $\det\Sigma_t=\det A\cdot\det\big((1-t^2)A+t^2S\big)$. Minkowski's determinant inequality
($\det(P+Q)^{1/3}\ge\det P^{1/3}+\det Q^{1/3}$ for $3\times3$ positive semidefinite $P,Q$) gives
$\det((1-t^2)A+t^2S)\ge((1-t^2)\alpha+t^2\beta)^3$, with $\alpha=(\det A)^{1/3}$ and $\beta=s^{1/3}$. Since
$\frac{d}{dt}\frac{t}{\alpha\sqrt{\alpha+(\beta-\alpha)t^2}}=(\alpha+(\beta-\alpha)t^2)^{-3/2}$,
$$\int_0^1((1-t^2)\alpha+t^2\beta)^{-3/2}dt=\frac1{\alpha\sqrt\beta}$$
exactly (also checked symbolically, `check_identities.py`(b)). Hence the integral is at most $(\det A)^{-1/2}\alpha^{-1}\beta^{-1/2}$. $\square$
[proved — full proof below; audit pending]

**Proof of Theorem A(iii).** By Theorem B, $|J|\le2$, Prop. 5.2, Lemma 5.3 and Lemma 5.4,
$$\operatorname{Var}N=\int_0^1\Phi'\le4\int_0^1\!\!\iint_{\Delta_{reg}^2}|K|\gamma_t=\int_0^1\!\!\iint|K|p_t\le\frac{1}{8(2\pi)^3}\iint|K(p,q)|\int_0^1(\det\Sigma_t)^{-1/2}dt\,dA\,dA\le\frac{2^{5/3}}{64\pi^3}\iint|K|\,s_n^{-1/6}.$$
Use $\iint F(d(p,q))\,dA\,dA=8\pi^2\nu^4\int_0^\pi F(\nu\theta)\sin\theta\,d\theta$; this gives $V(n)$.

Finiteness of $V(n)$:
- near $\rho=0$, $s_n\ge c_1\rho^{10}$ (Cor. 6.5, every $n\ge3$), so $\rho^{-5/3}\sin(\rho/\nu)$ is integrable;
- near $\rho=\pi\nu$, the same holds by the symmetry $s_n(\pi\nu-\rho)=s_n(\rho)$;
- in between, $s_n$ is continuous and positive by (ND$_n$). $\square$

[proved — full proof below; audit pending]

---

## 6. Non-degeneracy of the two-point covariance

**Lemma 6.1 (structure).** Let $0<\rho<\pi\nu$. Take $e_1=\dot\gamma$ along the unit-speed geodesic $\gamma$ from $p$ to $q$, and $e_2$ the common unit
normal of the great circle.
- (a) $B=\begin{pmatrix}k&k'&0\\-k'&-k''&0\\0&0&\tilde q\end{pmatrix}$ with $k=k(\rho)$ and $\tilde q=P_n'(\cos\theta)/\nu^2=-k'(\rho)/(\nu\sin\theta)$.
- (b) $s_n(\rho)=\det G_4(\rho)\,(1-g(\theta)^2)$, where $G_4(\rho):=\operatorname{Cov}(f(p),e_1f(p),f(q),e_1f(q))$ and
  $g(\theta):=2\tilde q=P_n'(\cos\theta)/P_n'(1)$.
- (c) $s_n(\pi\nu-\rho)=s_n(\rho)$ and $0\le s_n\le\det A=\frac14$.

*Proof.* (a) $\operatorname{Cov}(f(\gamma(a)),f(\gamma(b)))=k(b-a)$ gives the $2\times2$ block. The reflection in the plane of $\gamma$ preserves the law, fixes $\gamma$
and $e_1$, and reverses $e_2$; so the mixed $e_2$-entries vanish. On the unit sphere, with $m=e_2$,
$\partial_\varepsilon\partial_\delta P_n(\langle\hat p\cos\varepsilon+m\sin\varepsilon,\hat q\cos\delta+m\sin\delta\rangle)|_0=P_n'(\cos\theta)$. Rescaling the
derivatives by $\nu^{-1}$ gives $\tilde q$, and $k'(\rho)=-\nu^{-1}\sin\theta\,P_n'(\cos\theta)$.

(b) Reordering, the covariance of the 6-vector is $G_4\oplus G_2$ with $G_2=\begin{pmatrix}\frac12&\tilde q\\\tilde q&\frac12\end{pmatrix}$. So
$\det A\cdot s=\det G_4\det G_2$, and $\det G_2/\det A=1-4\tilde q^2$. Also $P_n'(1)=\nu^2/2$.

(c) The antipodal map is an isometry with $f\circ(-\mathrm{id})=(-1)^nf$, and $d(p,-q)=\pi\nu-\rho$. Finally $S\le A$, and $\det$ is monotone on
positive semidefinite matrices. $\square$ [proved — full proof below; audit pending]

**Lemma 6.2 (odd block).** For $n\ge3$ and $0<\rho\le\sqrt6$: $1-g(\rho/\nu)^2\ge\rho^2/21$.

*Proof.* We use three facts from Szegő:
- $P_n'=C^{3/2}_{n-1}$ and $\frac d{dx}C^\lambda_m=2\lambda C^{\lambda+1}_{m-1}$ ((4.7.14));
- $C^\lambda_m(1)=\binom{m+2\lambda-1}{m}$ (§4.7);
- $|C^\lambda_m(x)|\le C^\lambda_m(1)$ on $[-1,1]$ for $\lambda>0$ ((7.33.1)).

With $h(\theta):=C^{5/2}_{n-2}(\cos\theta)/C^{5/2}_{n-2}(1)$,
$$g'(\theta)=-\frac{\nu^2-2}4\sin\theta\,h(\theta),\qquad |h'(\theta)|\le\frac{\nu^2-6}6\sin\theta .$$
The ratios $(n-1)(n+2)/4$ and $(n-2)(n+3)/6$ were also checked symbolically.

Hence $h\ge1-\frac{\nu^2}6\cdot\frac{\theta^2}2=1-\frac{\rho^2}{12}\ge\frac12$, and therefore
$$1-g(\theta)\ge\frac{\nu^2-2}8(1-\cos\theta)\ge\frac{\nu^2-2}8\cdot\frac{\theta^2}2\cdot\frac{23}{24}\ge\frac{115}{2304}\rho^2 .$$
This uses $1-\cos\theta\ge\frac{\theta^2}2(1-\frac{\theta^2}{12})$, $\theta^2\le6/\nu^2\le\frac12$ and $(\nu^2-2)/\nu^2\ge\frac56$ for $\nu^2\ge12$. Also
$g\ge1-\frac{\nu^2}4\cdot\frac{\theta^2}2=1-\frac{\rho^2}8\ge\frac14$ (using $h\le1$). So
$1-g^2=(1-g)(1+g)\ge\frac{115}{2304}\cdot\frac54\rho^2\ge\rho^2/21$. $\square$ [proved — full proof below; audit pending]

**Lemma 6.3 (spectral data of the great-circle process).**
- (a) $X(r):=f(\gamma(r))$ is stationary with $k(r)=\sum_{j=0}^nw_j\cos(\lambda_jr)$, where $w_j=a_ja_{n-j}>0$, $\sum w_j=1$,
  $\lambda_j=(n-2j)/\nu\in(-1,1)$ and $a_j=\binom{2j}j4^{-j}$. Proof: the coefficient of $z^n$ in
  $(1-ze^{i\theta})^{-1/2}(1-ze^{-i\theta})^{-1/2}$.
- (b) The moments $m_{2i}:=\sum_jw_j\lambda_j^{2i}=(-1)^ik^{(2i)}(0)$ are $m_0=1$, $m_2=\frac12$, $m_4=\frac{3\lambda-2}{8\lambda}$,
  $m_6=\frac{5\lambda^2-10\lambda+8}{16\lambda^2}$ (with $\lambda:=\nu^2$), and $m_{2i}\le m_2$ for $i\ge1$.
- (c) $D_4(n):=\det\operatorname{Cov}(X,X',X'',X''')(0)=(m_0m_4-m_2^2)(m_2m_6-m_4^2)=\frac{(\lambda-2)^2(\lambda-6)}{512\lambda^3}$. It is
  increasing in $n$ (its logarithmic derivative is $\frac2{\lambda-2}+\frac1{\lambda-6}-\frac3\lambda>0$), and
  $D_4(3)=\frac{600}{884736}\approx6.7817\cdot10^{-4}$.

*Proof of (b).* Write $P_n(\cos\theta)=\sum\alpha_i\theta^{2i}$ and insert it into $P''+\cot\theta P'+\lambda P=0$, with
$\cot\theta=\theta^{-1}-\theta/3-\theta^3/45-\dots$. Comparing coefficients of $\theta^0,\theta^2,\theta^4$ gives
$\alpha_1=-\frac\lambda4$, $\alpha_2=\frac{\lambda(3\lambda-2)}{192}$ and $\alpha_3=-\frac{\lambda(5\lambda^2-10\lambda+8)}{11520}$. Then
$m_{2i}=(-1)^i(2i)!\alpha_i\lambda^{-i}$. The $4\times4$ covariance has checkerboard structure. All of this was re-checked symbolically
(`check_identities.py`(c)). $\square$ [proved — full proof below; audit pending]

**Lemma 6.4 (even block near the diagonal).** For $n\ge3$ and $0<\rho\le\rho_1:=0.044$: $\det G_4(\rho)\ge\rho^8D_4(n)/576\ge\rho^8D_4(3)/576$.

*Proof.* Let $\psi(\rho):=(X[0],X[0,0],X[0,0,\rho],X[0,0,\rho,\rho])$ (divided differences). The map
$(X(0),X'(0),X(\rho),X'(\rho))\mapsto\psi$ is block-triangular with determinant $\rho^{-4}$. Hence
$\det G_4=\rho^8V(\rho)^2$ with $V(\rho):=\sqrt{\det\operatorname{Cov}\psi(\rho)}$, the volume spanned by $\psi_0,\dots,\psi_3$ in $L^2$. As
$\rho\to0$, $\psi\to(X,X',X''/2,X'''/6)(0)$, so $V(0)=\sqrt{D_4}/12$.

By the Hermite–Genocchi formula, $\psi_j=\int_{\Sigma_j}X^{(j)}(\langle\tau,x\rangle)\,d\tau$, where the simplex $\Sigma_j$ has mass $1/j!$. Hence
$\psi_0,\psi_1$ do not depend on $\rho$, and, using $\|X^{(j)}(a)-X^{(j)}(0)\|\le|a|\sqrt{m_{2j+2}}\le|a|/\sqrt2$,
$$\|\psi_2(\rho)-\psi_2(0)\|\le\rho\sqrt{m_6}\int_{\Sigma_2}\tau_2\le\frac{\rho}{6\sqrt2},\qquad\|\psi_3(\rho)-\psi_3(0)\|\le\rho\sqrt{m_8}\int_{\Sigma_3}(\tau_2+\tau_3)\le\frac{\rho}{12\sqrt2}.$$
Volume is the norm of a wedge product, so replacing one vector changes it by at most the norm of the change times the product of the other
norms (Hadamard). The relevant norms are $\|\psi_0\|=1$, $\|\psi_1\|=2^{-1/2}$, $\|\psi_3(0)\|\le\frac1{6\sqrt2}$, $\|\psi_2(\rho)\|\le\frac1{2\sqrt2}$.
Replacing $\psi_2$ and then $\psi_3$ gives
$$|V(\rho)-V(0)|\le\frac{\rho}{72\sqrt2}+\frac{\rho}{48\sqrt2}\le0.0246\rho .$$
For $\rho\le0.044$, $0.0246\rho\le0.0010824\le\sqrt{D_4(3)}/24=0.0010851$. So $V(\rho)\ge\sqrt{D_4(n)}/24$. $\square$
[proved — full proof below; audit pending]

**Corollary 6.5.** For $n\ge3$ and $0<\rho\le\rho_1$,
$$s_n(\rho)\ge c_1\rho^{10},\qquad c_1:=\frac{D_4(3)}{576\cdot21}=\frac{D_4(3)}{12096}\approx5.607\cdot10^{-8},$$
and symmetrically $s_n(\rho)\ge c_1(\pi\nu-\rho)^{10}$ for $\pi\nu-\rho\le\rho_1$. This follows from Lemmas 6.1(b), 6.2 and 6.4.
[proved — full proof below; audit pending]

**Lemma 6.6 (far range).** For $n\ge4$ and $40\le\rho\le\pi\nu/2$:
$$\beta:=k^2+4k'^2+4k''^2+4\tilde q^2\le14.49/\rho,\qquad\text{hence}\qquad s_n(\rho)\ge\tfrac14(1-14.49/\rho).$$

*Proof.* Let $u(\theta)=\sqrt{\sin\theta}\,P_n(\cos\theta)$. Then $u''+Qu=0$ with $Q=(n+\frac12)^2+\frac1{4\sin^2\theta}$ (Szegő (4.24.2)). The
energy $E=u^2+u'^2/Q$ has $E'=-u'^2Q'/Q^2\ge0$ on $(0,\pi/2]$, so $E(\theta)\le E(\pi/2)$. Using $P_{2m}(0)^2=a_m^2$,
$P_{2m+1}'(0)^2=(2m+1)^2a_m^2$, $Q(\pi/2)=n^2+n+\frac12$ and Wallis' bound $a_m\le(\pi m)^{-1/2}$ ($m\ge1$), we get $E(\pi/2)\le\frac2{\pi(n-1)}$.

With $\sin\theta\ge2\theta/\pi$ and $a:=\nu/((n-1)\rho)\le1.49071/\rho$ (since $\nu/(n-1)$ decreases and equals $1.49071$ at $n=4$):
- $k^2\le E/\sin\theta\le a$;
- from $\frac{dP}{d\theta}=u'(\sin\theta)^{-1/2}-\frac12u\cos\theta(\sin\theta)^{-3/2}$ and $\sqrt Q\le n+\frac12+\frac1{2\sin\theta}$:
  $|k'|\le\sqrt a\,\big[\frac{n+1/2}\nu+\frac{\pi}{2\rho}\big]\le1.0455\sqrt a$;
- from the Legendre equation $\frac{d^2P}{d\theta^2}=-\cot\theta\frac{dP}{d\theta}-\nu^2P$: $|k''|\le|k|+|k'|\frac{\pi}{2\rho}\le1.04106\sqrt a$;
- $|\tilde q|\le|k'|\frac{\pi}{2\rho}\le0.041057\sqrt a$.

Therefore $\beta\le9.7143\,a\le14.49/\rho$.

$\beta=\|\tilde B\|_F^2$ for $\tilde B=A^{-1/2}BA^{-1/2}$, and $s=\det A\cdot\det(I-\tilde B^T\tilde B)$. The eigenvalues $\mu_i\in[0,1]$ of
$\tilde B^T\tilde B$ satisfy $\sum\mu_i=\beta$, and $\prod(1-\mu_i)\ge1-\sum\mu_i$ (Weierstrass product inequality). $\square$
[proved — full proof below; audit pending]

**Lemma 6.7 (the planar limit is non-degenerate).** Let $s_\infty(\rho)$ be the same determinant for the RPW (covariance $J_0(|x-y|)$, with
$k\to J_0$ and $\tilde q\to-J_0'(\rho)/\rho$). Then $s_\infty(\rho)>0$ for all $\rho>0$.

*Proof.* Suppose a real linear combination $L$ of $F(0),\nabla F(0),F(x),\nabla F(x)$ with $x=(\rho,0)$ has zero variance. The spectral
measure is uniform on the unit circle, so the symbol
$$G(\varphi)=c_0+i(c_1\cos\varphi+c_2\sin\varphi)+e^{i\rho\cos\varphi}\big(c_0'+i(c_1'\cos\varphi+c_2'\sin\varphi)\big)$$
vanishes on $\mathbb R$. Since $G$ is entire, it vanishes on $\mathbb C$. At $\varphi=\frac\pi2+iy$,
$$G=c_0+c_1\sinh y+ic_2\cosh y+e^{\rho\sinh y}(c_0'+c_1'\sinh y+ic_2'\cosh y).$$
If $c'\neq0$, the second bracket is bounded below in modulus for large $y$, and $e^{\rho\sinh y}$ dominates $O(e^y)$, a contradiction.
So $c'=0$, and then $c=0$ because $1,\cos,\sin$ are linearly independent. $\square$ [proved — full proof below; audit pending]

**Lemma 6.8 (middle range).** For $0<a<b<\infty$, $s_n\to s_\infty$ uniformly on $[a,b]$.

*Proof.* By Mehler–Heine (Szegő Thm 8.1.1; $\alpha=\beta=0$), $P_n(\cos(z/n))\to J_0(z)$ uniformly on compact subsets of $\mathbb C$. Since
$n/\nu\to1$, also $P_n(\cos(z/\nu))\to J_0(z)$ locally uniformly. By Weierstrass' theorem the derivatives converge as well, and
$\nu\sin(\rho/\nu)\to\rho$ uniformly on $[a,b]$. Finally, $s_n$ is the same polynomial in $(k,k',k'',\tilde q)$ as $s_\infty$. $\square$
[proved — full proof below; audit pending]

**Proposition 6.9 (uniform non-degeneracy).** For every $R\ge40$ there are $n_1(R)\ge4$ and $c(R)>0$ such that for all $n\ge n_1(R)$:
- $s_n\ge c_1\rho^{10}$ on $(0,\rho_1]$;
- $s_n\ge c(R)$ on $[\rho_1,R]$;
- $s_n\ge\frac14(1-14.49/\rho)$ on $[R,\pi\nu/2]$;
- $s_n(\pi\nu-\rho)=s_n(\rho)$.

In particular (ND$_n$) holds for $n\ge n_0:=n_1(40)$. Here $c(R):=\frac12\min_{[\rho_1,R]}s_\infty>0$ by Lemma 6.7 and continuity, and
$n_1(R)$ comes from Lemma 6.8. This is non-explicit. [proved — full proof below; audit pending]

---

## 7. Proof of Theorem A(i), (ii)

By the symmetry $\theta\mapsto\pi-\theta$, $V(n)=\frac{2^{5/3}}{4\pi}\nu^4\int_0^{\pi/2}|P_n(\cos\theta)|s_n^{-1/6}\sin\theta\,d\theta$. For
$n\ge n_1(R)$, split at $\rho=\nu\theta\in\{\rho_1,R\}$:
- $\rho\le\rho_1$: the contribution to $\nu^4\int\cdots$ is at most $\nu^2c_1^{-1/6}\int_0^{\rho_1}\rho^{-2/3}d\rho=3c_1^{-1/6}\rho_1^{1/3}\nu^2\le17.2\,\nu^2$.
- $\rho_1\le\rho\le R$: at most $c(R)^{-1/6}\frac{R^2}2\nu^2$.
- $R\le\rho\le\pi\nu/2$: at most $4^{1/6}(1-\frac{14.49}R)^{-1/6}\nu^4\int_0^1|P_n|\le4^{1/6}(1-\frac{14.49}R)^{-1/6}\frac{\nu^4}{\sqrt{2n+1}}$, by Cauchy–Schwarz
  and $\int_0^1P_n^2=\frac1{2n+1}$.

Since $\nu^4/\sqrt{2n+1}\le(n+\frac12)^{7/2}/\sqrt2$ and $\frac{2^{5/3}}{4\pi}\cdot\frac{4^{1/6}}{\sqrt2}=\frac1{\pi\sqrt2}$,
$$\operatorname{Var}N\le V(n)\le C_R\,(n+\tfrac12)^2+\Big(1-\frac{14.49}R\Big)^{-1/6}\frac{(n+\frac12)^{7/2}}{\pi\sqrt2}\qquad(n\ge n_1(R)).$$
Letting $n\to\infty$ and then $R\to\infty$ gives (ii). For (i), take $R=40$; the factor is $1.0778$, so $V(n)\le C_{40}(n+\frac12)^2+0.2426(n+\frac12)^{7/2}$
for $n\ge n_0$. For $n<n_0$ use $\operatorname{Var}N\le n^4\le n_0^{1/2}n^{7/2}$ (F4). $\square$ [proved — full proof below; audit pending]

*Remark 7.1.* Using the Laplace–Heine asymptotics with a uniform remainder (Szegő Thm 8.21.13) in place of Cauchy–Schwarz, the constant in (ii) can be
lowered to $\frac1{2\pi}\lim\sqrt n\int_{-1}^1|P_n|=\frac1{2\pi}(\frac2\pi)^{3/2}\int_0^\pi\sqrt{\sin\theta}\,d\theta\approx0.1937$. This value is the limit of
$V(n)/n^{7/2}$, seen numerically in §11. [sketch — not needed]

---

## 8. Proof of Proposition C

$N\in L^\infty$, since $\Delta$ is Lebesgue-null (Lemma 3.1(a)) and Courant applies. $N(-\xi)=N(\xi)$ (F6), and Hermite polynomials satisfy
$H_\alpha(-x)=(-1)^{|\alpha|}H_\alpha(x)$, so $\Pi_kN=0$ for odd $k$.

Second chaos. $\Pi_2N=\frac12\sum_{i,j}m_{ij}(\xi_i\xi_j-\delta_{ij})$ with $m:=\mathbb E[N(X)(XX^T-I)]$. For $Q=\varrho(R)$, the substitution
$X\to QX$ together with $N\circ Q=N$ (F5) gives $m=QmQ^T$. So $m$ commutes with the absolutely irreducible representation $\varrho$, and
$m=cI$ by Schur's lemma. Finally $\operatorname{tr}m=\mathbb E[N(X)(|X|^2-D)]=0$, because $N(X)$ depends only on $X/|X|$ (F6), which is
independent of $|X|$, and $\mathbb E|X|^2=D$. The formula for $\Phi$ is Mehler's. $\square$ [proved — full proof below; audit pending]

---

## 9. Remarks

**9.1 Relation to the literature.** BMM (Ann. IHP 2025, arXiv:2303.07823, Thm "t:vub") prove $\operatorname{Var}\le cR^d\int_{\Lambda_{2R}}\max_{|\alpha|\le2}|\partial^\alpha K|$ for
stationary planar fields, giving $R^{7/2}$ for the RPW. Their argument goes through the covariance formula for topological events of
Beliaev–Muirhead–Rivera (Ann. Probab. 2020). Here:
- the finite-dimensionality of $\mathcal H_n$ lets us replace that formula by the elementary BV/heat-flow identity of Theorem B;
- the antipodal degeneracy of the sphere, where the ensemble is not "regular" in the sense of NS 2020, is handled by the pairing
  $C_0(\xi)=\{\pm p\}$ and the symmetry $s_n(\pi\nu-\rho)=s_n(\rho)$;
- the uniform non-degeneracy (Section 6) is the main analytic input specific to the sphere.

Heat-flow (Gaussian interpolation) formulas for $\operatorname{Var}$ are classical. The novelty claimed is only the resulting spherical bound and the
explicit constants and lemmas listed in §0.

**9.2 The exponent $7/2$ is the limit of the method.** Since $s_n\le\frac14$, $s_n^{-1/6}\ge2^{1/3}$, so
$$V(n)\ge\frac1{2\pi}\nu^4\int_{-1}^1|P_n(x)|\,dx\ge c\,n^{7/2},$$
because $\int_{-1}^1|P_n|\asymp n^{-1/2}$. Any argument that bounds $|J(\xi)J(\eta)K|$ termwise is capped at $n^{7/2}$. Further progress needs cancellation in
the sign-changing kernel $J(\xi)J(\eta)K(p(\xi),p(\eta))$, i.e. decorrelation of pivotal events. That is a percolation-type input at
level 0, which is not available. Note that $\Phi'\ge0$ (Mehler) although the integrand changes sign.

**9.3 Kostlan curves (side remark).** [sketch — not proved here] The same scheme should give $\operatorname{Var}N=O(n)$ for the number of components
of the zero set on $\mathbb S^2$ of the degree-$n$ Kostlan (real Fubini–Study) polynomial. This is the conjectured order (area of $\mathbb S^2(\sqrt n)$).
The points to check:
- (K1) level-0 critical points may be extrema; the local change is then the birth or death of two antipodal ovals, so $|J|\le2$ still;
- (K2) the Hessian factor is uniformly bounded;
- (K3) near-diagonal non-degeneracy: the spectral measure of the great-circle process is the law of $(n-2\,\mathrm{Bin}(n,\frac12))/\sqrt n$. It is
  not supported in $[-1,1]$, but its moments of order $\le8$ are uniformly bounded, so the divided-difference argument applies with those
  moments. The odd block is $1-\cos^{2n-2}(\rho/\sqrt n)$;
- (K4) far range: $|\cos\theta|^n\le e^{-\rho^2/2}$ on $[0,\pi/2]$;
- (K5) middle range: the Bargmann–Fock limit is non-degenerate.

Then $\operatorname{Var}N\lesssim n\int_{\mathbb S^2(\sqrt n)}|\cos^n(d/\sqrt n)|\,s^{-1/6}\,dA=O(n)$. We did not find this bound in the literature (one search on
2026-12-06; not exhaustive).

---

## 10. Lower bound: status [open]

No improvement of the NS 2020 lower bound $\operatorname{Var}N\ge n^{\sigma}$ ($\sigma>0$ unquantified) is claimed. What the present framework gives:

1. $\operatorname{Var}N=\sum_{k\ge4\ \mathrm{even}}\|\Pi_kN\|^2$ (Prop. C), so the lowest possible contribution is the fourth chaos. Computing
   $\Pi_4N$ needs $\mathbb E[N(X)\,\mathrm{He}_4\text{-type}(X)]$, which is inaccessible.
2. For every $t$, $\operatorname{Var}N\ge\Phi(1)-\Phi(t)=\frac12\mathbb E(N(X)-N(X^t))^2=\int_t^1\Phi'$. As $\tau\to1$ at fixed $n$, $\gamma_\tau$
   concentrates on the diagonal. The diagonal part of Theorem B gives $\Phi'(\tau)\sim(4\pi(1-\tau))^{-1/2}\int_{\Delta_{reg}}J^2\gamma\,dH^{D-1}$,
   and $\int_\Delta\gamma\,dH^{D-1}\asymp n^2$ by (★) (heuristic for the $n$-dependence).

**Smallest missing lemma (L\*).** There are $a,c>0$ such that $\Phi(1)-\Phi(1-n^{-a})\ge c\,n^{2-a/2}$. This would give
$\operatorname{Var}N\ge cn^{2-a/2}$; any $a<4$ improves on an unquantified $\sigma$, and the claim is consistent with $\operatorname{Var}\asymp n^2$.

(L\*) requires showing that the off-diagonal, sign-changing part of the pivotal measure at time separation $1-\tau\asymp n^{-a}$ does not
cancel the diagonal part, i.e. a quantitative "pivotal saddles do not cancel" estimate. NS 2020 obtain such an effect only for a sparse family
($L^{c\varepsilon}$) of well-separated near-degenerate saddles (their Lemma 17). [open]

---

## 11. Numerical evidence [numerical — evidence only, not used in any proof]

Scripts and logs are in `code_A/`:
- `check_identities.py` (symbolic checks of the heat identity, the $t$-integral, the Taylor coefficients, moments and $D_4$, and the Gegenbauer
  ratios; all differences are exactly 0);
- `nondeg.py`, `nondeg_mp.py` (mpmath, 80 digits, for $\rho\le3$);
- `mc_variance.py`.

*Two-point structure.* $B$ agrees with an independent finite-difference formula. $D_4$ agrees with the spectral-measure formula, and
$\max|\lambda_j|=n/\nu<1$.

*Lemma constants (true values against the rigorous bounds).*

| Lemma | Quantity | True value | Rigorous bound |
|---|---|---|---|
| 6.2 | $\min(1-g^2)/(\rho^2/21)$ | $2.72$ | $\ge1$ |
| 6.5 | $\min s_n/(c_1\rho^{10})$ on $(0,\rho_1]$ | $17.5$ | $\ge1$ |
| 6.6 | $\max\rho\beta$ | $5.0$ (at $\theta=\pi/2$) | $14.49$ |

*RPW.* $\min s_\infty$ is $2.665\cdot10^{-6}$ on $[1,5]$, $0.136$ on $[5,20]$, $0.213$ on $[20,60]$ and $0.237$ on $[60,200]$.

*(ND$_n$), high precision.*
- $\min_{[0.0441,3]}s_n/\min(\rho,1)^{10}$ is $8.11\cdot10^{-7}$ ($n=3$), $2.38\cdot10^{-6}$ ($n=10$), and $\approx2.645\cdot10^{-6}$ for large $n$.
- $\min_{[3,\pi\nu/2]}s_n$ is $0.0102$ ($n=3$), $0.0212$ ($n=10$), and $\to0.0227$.
- Tested: $n=3,\dots,30$ and $40,60,100,200,400,800$. So (ND$_n$) holds at all tested $n$.

*Explicit bound $V(n)$ (Theorem A(iii)).*

| $n$ | 3 | 5 | 10 | 20 | 40 | 80 | 160 | 320 | 640 | 1280 |
|---|---|---|---|---|---|---|---|---|---|---|
| $V(n)/n^{7/2}$ | 2.487 | 1.071 | 0.483 | 0.299 | 0.234 | 0.210 | 0.200 | 0.197 | 0.195 | 0.194 |

Also (`v_small.py`): $V(n)/n^4=0.748,\,0.343,\,0.264,\,0.213,\,0.178$ for $n=4,6,7,8,9$.

*Monte Carlo for $\operatorname{Var}N$ (nodal domains).* Grid $12n\times24n$; $\pm$ is the normal-approximation standard error
$\widehat{\operatorname{Var}}\sqrt{2/(M-1)}$, where $M$ is the number of samples.

| $n$ | samples | mean $\#$domains$/n^2$ | $\operatorname{Var}N$ | $\operatorname{Var}N/n^2$ |
|---|---|---|---|---|
| 10 | 4000 | 0.101 | $11.5\pm0.26$ | 0.115 |
| 20 | 4000 | 0.072 | $47.8\pm1.1$ | 0.120 |
| 30 | 3000 | 0.066 | $105.5\pm2.7$ | 0.117 |
| 40 | 2000 | 0.063 | $196.2\pm6.2$ | 0.123 |
| 60 | 1200 | 0.061 | $463.6\pm18.9$ | 0.129 |
| 80 | 800 | 0.061 | $836\pm42$ | 0.131 |
| 120 | 600 | 0.060 | $1764\pm102$ | 0.123 |
| 160 | 400 | 0.060 | $3166\pm224$ | 0.124 |

Resolution checks: $n=40$ at grid $20n\times40n$ gives $198.5\pm8.9$; $n=10$ at grids $12n$ and $20n$ gives $9.43$ and $9.68$ (200 samples). The
data are consistent with $\operatorname{Var}N\asymp n^2$ (Bogomolny–Schmit) and far below $n^{7/2}$. $\mathbb EN/n^2\to\approx0.060$, in line with
earlier numerics in the literature.

---

## 12. Claims ledger

| ID | Claim | Tag |
|---|---|---|
| C1 | Theorem A(i): $\operatorname{Var}N(f_n)\le Cn^{7/2}$, $C$ absolute | [proved — full proof below; audit pending] |
| C2 | Theorem A(ii): $\limsup n^{-7/2}\operatorname{Var}N\le1/(\pi\sqrt2)$ | [proved — full proof below; audit pending] |
| C3 | Theorem A(iii): $\operatorname{Var}N\le V(n)$ whenever $n\ge3$ and (ND$_n$) | [proved — full proof below; audit pending] |
| C4 | Theorem B (BV structure, $\lvert J\rvert\le2$, pivotal identity) under (ND$_n$) | [proved — full proof below; audit pending] |
| C5 | (★) area formula; Prop. 5.2 two-point formula | [proved — full proof below; audit pending] |
| C6 | Lemmas 5.3, 5.4 (Hessian factor $\le\frac18$; $t$-integral $\le2^{5/3}s^{-1/6}$) | [proved — full proof below; audit pending] |
| C7 | Cor. 6.5: $s_n\ge5.6\cdot10^{-8}\rho^{10}$ for $\rho\le0.044$, all $n\ge3$ | [proved — full proof below; audit pending] |
| C8 | Lemma 6.6: $s_n\ge\frac14(1-14.49/\rho)$ on $[40,\pi\nu/2]$, $n\ge4$ | [proved — full proof below; audit pending] |
| C9 | Prop. 6.9: (ND$_n$) and uniform bounds for $n\ge n_0$ ($n_0$ non-explicit) | [proved — full proof below; audit pending] |
| C10 | (ND$_n$) for $3\le n\le800$ (tested values); $V(n)/n^{7/2}\to0.194$ | [numerical] |
| C11 | Prop. C: $\Pi_{odd}N=\Pi_2N=0$ | [proved — full proof below; audit pending] |
| C12 | Remark 7.1: constant $0.1937$ in (ii) | [sketch — not needed] |
| C13 | Kostlan: $\operatorname{Var}N=O(n)$ | [sketch — not proved] |
| C14 | Improved lower bound; lemma (L\*) | [open] |
| C15 | $\operatorname{Var}N/n^2\approx0.12$–$0.13$ for $20\le n\le160$ | [numerical] |

Main points for the auditor:
- (a) the Ehresmann-with-boundary step and the endpoint continuation in Lemma 3.5;
- (b) the removability argument (Lemma 3.6, Step 2) and the integration by parts in §4;
- (c) the conditioning constants in Prop. 5.2 ($\lambda_1^{-2}\cdot\det A=1$);
- (d) the numerical constants in Lemmas 6.2, 6.4 and 6.6;
- (e) the use of Mehler–Heine for derivatives (Lemma 6.8).

---

## References

- [NS09] F. Nazarov, M. Sodin, On the number of nodal domains of random spherical harmonics, Amer. J. Math. 131 (2009).
- [NS20] F. Nazarov, M. Sodin, Fluctuations in the number of nodal domains, J. Math. Phys. 61 (2020); arXiv:2006.07730.
- [BMM25] D. Beliaev, M. McAuley, S. Muirhead, A covariance formula for the number of excursion set components of Gaussian fields and
  applications, Ann. Inst. H. Poincaré Probab. Statist. (2025); arXiv:2303.07823.
- [BMR20] D. Beliaev, S. Muirhead, A. Rivera, A covariance formula for topological events of smooth Gaussian fields, Ann. Probab. 48 (2020);
  arXiv:1811.08169.
- [BMM24] D. Beliaev, M. McAuley, S. Muirhead, A central limit theorem for the number of excursion set components of Gaussian fields, Ann.
  Probab. (2024); arXiv:2205.09085.
- [BS] E. Bogomolny, C. Schmit, Percolation model for nodal domains of chaotic wave functions, Phys. Rev. Lett. 88 (2002).
- [Sz] G. Szegő, Orthogonal Polynomials, 4th ed., AMS Colloq. Publ. 23 (1975): (4.7.14), §4.7, (4.24.2), (7.33.1), Thm 8.1.1, Thm 8.21.13.
- [Fe] H. Federer, Geometric Measure Theory (1969), 3.2.3, 3.2.46; [EG] L. C. Evans, R. Gariepy, Measure Theory and Fine Properties of
  Functions (area and coarea formulas, Gauss–Green).
- [Mi] J. Milnor, Morse Theory (1963), Lemma 2.2. Ehresmann's fibration theorem (proper submersions; boundary version as stated in
  Lemma 3.5).
- [CH] R. Courant, D. Hilbert, Methods of Mathematical Physics I, VI §6 (nodal domain theorem).
- [Ja] S. Janson, Gaussian Hilbert Spaces (1997) (Wiener chaos, Mehler formula).
- Minkowski's determinant inequality; Hermite–Genocchi formula (e.g. C. de Boor, Divided differences, Surveys Approx. Theory 1 (2005)).


## Post-audit fixes (coordinator, 2026-12-06 02:40 PT; from audit_hostile.md, verdict VALID WITH FIXES)
- Correct the statement attributed to Beliaev–McAuley–Muirhead (see audit_hostile.md for the exact theorem); the topological-event
  covariance formula (2020) is due to Beliaev–Muirhead–Rivera.
- Prop. C (vanishing of the odd and second Wiener-chaos components of N) is already known (arXiv:2512.17076): cite it as known.
- The constant C is non-effective (the threshold n_0 for (ND_n) comes from compactness).
- Replace "not a transcription" by a neutral description: the argument adapts the BMM planar method to the sphere.
