Curated by Paata Ivanisvili

# The variance of the number of nodal components on closed manifolds I: a general upper bound, and the limit theorems for short-range ensembles (N094)

Constructor A. Problem N094 (Nazarov–Sodin 2016, §1.5.2). Started 22 December 2026, 02:45 PT.

**STATUS: PROVED** (audit and blind reconstruction pending).
- *Theorem 1.* An upper bound for $\operatorname{Var}N(f_L)$ by the $L^1$ and $L^2$ size of the correlations, for every Gaussian ensemble on a closed manifold with uniform smoothness, a uniform non-degeneracy at one point and one condition on the Hessian. No condition on pairs of distant points, no local limits.
- *Theorem 2.* For all ensembles with integrable correlations and local limits: an asymptotic formula $\operatorname{Var}N(f_L)\sim\sigma^2L^m$ and a central limit theorem, if the local limits satisfy a uniqueness property (LU) of the unbounded nodal component at a singular zero.
- *Theorem 3.* (LU) holds if the integral of the limit covariance is positive (from Severo's theorem), and also, without this condition, for every moving average of white noise with a Schwartz kernel.
- *Corollaries 4 and 5.* Central limit theorems for Kostlan's ensemble on $\mathbb S^m$ and on $\mathbb{RP}^m$ and for random real algebraic hypersurfaces of real projective manifolds (open on the sheet N094); asymptotic formula with a positive constant and central limit theorem for all smooth spectral multipliers of a Schrödinger operator on every closed manifold.

**Not claimed:** rates of convergence; effective constants; sharp spectral cut-offs (their correlations are not integrable); levels other than $0$. General bounds for tame ensembles, spectral windows and lower bounds are in `constructor_A2.md`.

---

## 0. Claims

**Setting.** $X$ is a closed $C^\infty$ Riemannian manifold of dimension $m\ge2$ (not necessarily connected), $d$ its distance ($d=\infty$ between different components), $V$ its volume measure, $\varrho_0=\frac12\operatorname{inj}(X)$. $L$ runs through an unbounded subset of $[1,\infty)$. For each $L$, $\ell_L\to X$ is a real line bundle with a metric and $f_L$ is a centred Gaussian random section of $\ell_L$ (for the trivial bundle: a random function). $N(f_L)$ is the number of connected components of the zero set $Z(f_L)$.
*Local fields.* For $p\in X$ choose a linear isometry $I_p:\mathbb R^m\to T_pX$ and a unit section $e_p$ of $\ell_L$ over the ball $B(p,\varrho_0)$, and put
$$E_p(v)=\exp_p(I_pv/L),\qquad F_{L,p}(v)=\langle f_L(E_pv),e_p(E_pv)\rangle\qquad(|v|<\varrho_0L).$$
Another choice changes $F_{L,p}$ to $\pm F_{L,p}\circ O$, $O\in O(m)$; nothing below depends on the choice. Put $d_L=Ld$, $dV_L=L^mdV$, $U_L(p)=(F_{L,p}(0),\nabla F_{L,p}(0))\in\mathbb R^{m+1}$, $J_L(p,q)=\mathbb E\,U_L(p)U_L(q)^T$ (the covariance of the scaled 1-jets), $K_L(p,q)=\mathbb EF_{L,p}(0)F_{L,q}(0)$; $|J_L(p,q)|$ is the Hilbert–Schmidt norm.

*Hypotheses* ($A,a>0$ are constants).
- $(\mathrm S1)_k$ $|\partial_v^\alpha\partial_w^\beta\,\mathbb EF_{L,p}(v)F_{L,p}(w)|\le A^2$ for all $L$, $p$, $|v|,|w|\le1$, $|\alpha|,|\beta|\le k$ (these derivatives exist and are continuous).
- $(\mathrm S2)$ $\operatorname{Cov}U_L(p)\ge a^2I$, and $\operatorname{Var}\big(\partial_v\partial_wF_{L,p}(0)\,\big|\,U_L(p)\big)\ge a^2$ for all $L$, $p$ and all unit vectors $v,w\in\mathbb R^m$.
- $(\mathrm S3)$ $\lim_{b\to\infty}\limsup_{L\to\infty}\sup_{p\in X}\int_{\{q:\,d_L(p,q)\ge b\}}|J_L(p,q)|\,dV_L(q)=0$.
- $(\mathrm S4)$ For almost every $p\in X$ there is a function $k_p$ on $\mathbb R^m$ such that, for suitable $I_p,e_p$ (which may depend on $L$), $\mathbb EF_{L,p}(v)F_{L,p}(w)\to k_p(v-w)$ for all $v,w\in\mathbb R^m$ as $L\to\infty$. $F_p$ denotes the stationary Gaussian field on $\mathbb R^m$ with covariance $k_p$.

> **Theorem 1.** Assume $(\mathrm S1)_3$ and $(\mathrm S2)$. There are $C$ and $L_0$, depending only on $X,A,a$, such that for $L\ge L_0$: $\mathbb EN(f_L)^2<\infty$ and
> $$\operatorname{Var}N(f_L)\le C\iint_{X\times X}\big(|K_L|+|J_L|^2\big)dV_L\,dV_L\le C'L^{2m}\kappa_L^{1/2},\qquad\kappa_L=\iint_{X\times X}|J_L(p,q)|^2dV(p)\,dV(q).$$

*Property (LU).* Let $F$ be a stationary Gaussian field on $\mathbb R^m$ with $C^3$ paths such that $U=(F(0),\nabla F(0))$ is non-degenerate, and let $G=F-\mathbb E[F(\cdot)U^T](\operatorname{Cov}U)^{-1}U$ be "$F$ conditioned to have a singular zero at $0$". (LU) means: almost surely, for each choice of the sign, $Z(G\pm\kappa\rho)$ has, for all sufficiently small bumps $\rho$ at $0$ and then all sufficiently small $\kappa>0$, at most one unbounded component that meets the support of the bump. (Precise form: Definition 5.2.)

> **Theorem 2.** Assume $(\mathrm S1)_4$, $(\mathrm S2)$, $(\mathrm S3)$, $(\mathrm S4)$, and that $F_p$ has the property (LU) for almost every $p$. Then
> $$\lim_{L\to\infty}L^{-m}\operatorname{Var}N(f_L)=\sigma^2:=\int_X\sigma^2(F_p)\,dV(p)\in(0,\infty),\qquad\frac{N(f_L)-\mathbb EN(f_L)}{L^{m/2}}\Longrightarrow\mathcal N(0,\sigma^2).$$
> Here $\sigma^2(F)$ depends only on the law of $F$; it is the limit of $R^{-m}\operatorname{Var}$ of the number of the components of $Z(F)$ contained in a cube of side $R$, if $F$ satisfies the hypotheses of McAuley's theorem (Section 8.3).
> The same holds for the number of nodal domains. If $\pi:\tilde X\to X$ is a covering with $n_0<\infty$ sheets and $N_\pi(f_L)$ is the number of components of $\pi^{-1}(Z(f_L))$, then $L^{-m}\operatorname{Var}N_\pi(f_L)\to n_0^2\sigma^2$, $(N_\pi(f_L)-\mathbb EN_\pi(f_L))/L^{m/2}\Rightarrow\mathcal N(0,n_0^2\sigma^2)$ and $\operatorname{Var}(n_0N(f_L)-N_\pi(f_L))=o(L^m)$.

> **Theorem 3.** Let $F$ be a stationary Gaussian field on $\mathbb R^m$, $m\ge2$, with covariance $k$. It has the property (LU) in each of the following cases.
> (a) $k\in C^8$; $k,\nabla k,\nabla^2k\in L^1(\mathbb R^m)$; $U$ is non-degenerate; $\int_{\mathbb R^m}k>0$.
> (b) $F=q*W$, where $W$ is white noise and $q\not\equiv0$ is a real Schwartz function.

> **Corollary 4.** (a) Let $f_n$ be Kostlan's ensemble of degree $n$ on $\mathbb S^m$, $m\ge2$. Then $n^{-m/4}(N(f_n)-\mathbb EN(f_n))\Rightarrow\mathcal N(0,2|\mathbb S^m|\sigma_{BF}^2(m))$. The number $N_n$ of the components of $Z(f_n)$ in $\mathbb{RP}^m$ satisfies $n^{-m/4}(N_n-\mathbb EN_n)\Rightarrow\mathcal N(0,\frac12|\mathbb S^m|\sigma_{BF}^2(m))$, along all $n$.
> (b) Let $\mathcal X$ be a real projective manifold of complex dimension $m\ge2$ with real locus $\mathbb R\mathcal X\ne\emptyset$, $(\mathcal L,h)$ a real Hermitian line bundle with positive curvature, $s_d$ the standard Gaussian vector of $\mathbb RH^0(\mathcal X,\mathcal L^d)$ and $N_d$ the number of components of $Z(s_d)\cap\mathbb R\mathcal X$. Then $d^{-m/4}(N_d-\mathbb EN_d)\Rightarrow\mathcal N(0,\operatorname{vol}(\mathbb R\mathcal X)\sigma_{BF}^2(m))$ (volume for the curvature metric).
> Here $\sigma_{BF}^2(m)>0$ is the constant of the Bargmann–Fock field. The same holds for the numbers of nodal domains.

> **Corollary 5.** Let $(X,g)$ be a closed connected Riemannian manifold of dimension $m\ge2$, $V_0\in C^\infty(X)$ real, $c$ a constant with $V_0+c\ge1$, $(-\Delta_g+V_0+c)\varphi_j=\tau_j^2\varphi_j$ a real orthonormal eigenbasis, $\tau_j\ge1$. Let $\chi\in C_c^\infty(\mathbb R)$ be even, $\chi\not\equiv0$, and $f_T=\sum_j\chi(\tau_j/T)\,\xi_j\varphi_j$ with i.i.d. standard normal $\xi_j$. Then
> $$\operatorname{Var}N(f_T)\sim\sigma_\chi^2\operatorname{vol}(X)\,T^m,\qquad T^{-m/2}(N(f_T)-\mathbb EN(f_T))\Rightarrow\mathcal N(0,\sigma_\chi^2\operatorname{vol}(X)),\qquad\sigma_\chi^2>0,$$
> where $\sigma_\chi^2=\sigma^2(F_\chi)$ and $F_\chi$ is the isotropic Gaussian field on $\mathbb R^m$ with the spectral density $\chi(|\xi|)^2$. The same holds for the number of nodal domains.

### Claim ledger

| # | Claim | Where | Tag |
|---|---|---|---|
| 1 | Lemma 2.1: reduction to finite-dimensional ensembles with full two-point rank | §2 | [proved] |
| 2 | Structure of $N$ on the coefficient space, variance identity | §3 | [proved], from the verified file [BU] |
| 3 | Theorem 1 | §4 | [proved] |
| 4 | Lemmas 5.1–5.4: local jump, good event, localisation, coverings | §5 | [proved] |
| 5 | Lemmas 6.1, 6.2: convergence of the conditioned local fields | §6 | [proved] |
| 6 | Lemmas 7.1–7.3: the smoothed count and its gradient | §7 | [proved] |
| 7 | Theorem 2 | §8, §9 | [proved]; the positivity of $\sigma^2$ uses the verified Theorem H of `nodal-variance-lower` |
| 8 | Theorem 3(a) | §10.1 | [proved] from [Sev] |
| 9 | Theorem 3(b) | §10.2–10.5 | [proved] |
| 10 | Corollaries 4, 5 | §11 | [proved] from the kernel estimates of the verified files [AV], [BV] |

---

## 1. Conventions

$C,c$ are positive constants depending on $X$, $A$, $a$ (and on the quantities in brackets or subscripts), not on $L$, on points or on frames. $L_0$ is a large constant of this kind; always $L\ge L_0$, in particular $\varrho_0L\ge10$. In the chart $E_p$ the metric $L^2g$ differs from the Euclidean one by at most $C|v|^2L^{-2}$, with all derivatives small as well; so for $L\ge L_0$ and $|v|\le4$ the scaled jets at $E_p(v)$ computed in the chart $E_p$ or in the chart at the point $E_p(v)$ itself differ by a linear map that is close to an orthogonal one. We use this without comment. $B_r$ is the open ball of radius $r$ about $0$ in $\mathbb R^m$. A *singular zero* of a function (section) $f$ is a point with $f=0$, $\nabla f=0$.

*Bulinskaya's lemma* [AT, Lemma 11.2.10]: a $C^1$ random field with values in $\mathbb R^{n+1}$ on a compact set of dimension $n$ whose one-point densities are bounded near $0$ has almost surely no zero.

*Kac–Rice bound.* If $Y$ is a Gaussian field on a compact set $T\subset\mathbb R^n$ with values in $\mathbb R^n$, $C^1$ paths and non-degenerate $Y(t)$, then $\mathbb E\#\{t:Y(t)=0\text{ non-degenerate}\}\le\int_T\mathbb E[|\det Y'(t)|\,|\,Y(t)=0]\,p_{Y(t)}(0)\,dt$, with equality and almost surely only non-degenerate zeros if the paths are $C^2$ [AW, Theorems 6.2, 6.4, Proposition 6.5]. The formula with marks (the number of zeros replaced by a sum of values $\geq 0$ of a Borel functional of the field and the zero) holds in the same way.

*A path and its events.* If $g_\theta$, $\theta\in[0,1]$, is a $C^1$ path of $C^2$ functions on an open set and $g_\theta$ has no singular zero for any $\theta$ on a compact submanifold with boundary $D$, and $g_\theta|_{\partial D}$ none either, then the sets $Z(g_\theta)\cap D$ are the images of $Z(g_0)\cap D$ under an isotopy of $D$ that preserves $\partial D$ (Ehresmann's theorem with boundary, proof in [KV, Lemma 3.5′.E]). We call this *the isotopy principle*; $D$ may be cut along finitely many disjoint hypersurfaces on which $0$ is also a regular value of $g_\theta$, and then the isotopy preserves them.

Verified files used: [BU] = `targets/bandlimited-variance-upper/constructor_A.md`; [BV] = `targets/bandlimited-variance/constructor_A.md`; [KV] = `targets/kostlan-variance/constructor_A.md`; [KVL] = `targets/kostlan-variance-limit/constructor_A.md`; [AV] = `targets/algebraic-variance/constructor_A.md`; [AVL] = `targets/algebraic-variance-limit/constructor_A.md`; [NL] = `targets/nodal-variance-lower/constructor_A6.md`.

---

## 2. Reduction to finite-dimensional ensembles

A *nice* section is $f=\sum_{i\le D}\xi_iY_i$ with i.i.d. standard normal $\xi_i$ and $C^\infty$ sections $Y_i$ such that

**(FR)** for all $p\ne q$ in $X$ the Gaussian vector $(U_L(p),U_L(q))$ is non-degenerate.

**Lemma 2.1.** Let $k\ge3$ and let $f_L$ satisfy $(\mathrm S1)_k$ and $(\mathrm S2)$; fix $L$. There are nice sections $f^{(n)}$, $n\ge1$, on one probability space with $f_L$, such that for $n\ge n_0$ they satisfy $(\mathrm S1)_k$ and $(\mathrm S2)$ with $2A$ and $a/2$, $\sup_{p,q}|J^{(n)}(p,q)-J_L(p,q)|\to0$, the covariances of the local fields converge uniformly, and almost surely $N(f^{(n)})=N(f_L)$ for all large $n$.

*Proof.* Let $(h_i)$ be an orthonormal basis of the reproducing kernel space of $f_L$. As the kernel is $C^{k,k}$, $h_i\in C^k$ and $\sum_i|\partial^\alpha h_i|^2=\mathbb E|\partial^\alpha f_L|^2$ for $|\alpha|\le k$ in local charts; the partial sums are continuous and increase to a continuous function, so by Dini's theorem the convergence is uniform on $X$. By Kolmogorov's criterion $f_L$ is a random element of $C^{k-1}(X)$, so $f_L=\sum\xi_ih_i$ with convergence in $C^{k-1}(X)$ almost surely (Itô–Nisio). Let $\mathcal P$ be a finite-dimensional space of $C^\infty$ sections with basis $P_1,\dots,P_b$ such that for $p\ne q$ the 1-jets at $p$ and $q$ of the elements of $\mathcal P$ are arbitrary. (Embed $X$ in some $\mathbb R^M$ and take finitely many smooth sections $s_1,\dots,s_r$ without common zero. The polynomials $P$ of degree $\le3$ on $\mathbb R^M$ have arbitrary 1-jets at two distinct points. Let $\mathcal P$ be the span of all $Ps_i$. For $p\ne q$ a combination $s$ of the $s_i$ does not vanish at $p$ and $q$, and the 1-jets of $Ps$ are arbitrary.) Choose $C^\infty$ sections $h_i^{(n)}$ with $\|h_i^{(n)}-h_i\|_{C^k}\le2^{-n-i}$ and put
$$f^{(n)}=\sum_{i\le n}\xi_ih_i^{(n)}+\tfrac1n\sum_{j\le b}\xi_j'P_j .$$
The covariance of $(U(p),U(q))$ for $f^{(n)}$ is at least that of the second sum, so (FR) holds. By the uniform convergence of $\sum_i|\partial^\alpha h_i|^2$ and the Cauchy–Schwarz inequality the kernels converge uniformly with all derivatives of order $\le k$ in each variable; this gives the statements about $(\mathrm S1)_k$, $(\mathrm S2)$, $J^{(n)}$. Finally $f^{(n)}\to f_L$ almost surely in $C^1(X)$, and by Bulinskaya's lemma $f_L$ has almost surely no singular zero. So for large $n$ the segment from $f_L$ to $f^{(n)}$ contains no section with a singular zero, and $N(f^{(n)})=N(f_L)$. $\square$

**Lemma 2.2.** Let $Z_n\ge0$ be random variables, $Z_n\to Z$ almost surely, $Z<\infty$. (a) If $\sup_n\operatorname{Var}\min(Z_n,K)\le v$ for all $K$, then $\mathbb EZ_n^2$ and $\mathbb EZ^2$ are bounded, $\mathbb EZ_n\to\mathbb EZ$ and $\operatorname{Var}Z\le\liminf\operatorname{Var}Z_n$, $\sup_n\operatorname{Var}Z_n\le v$.

*Proof.* Choose $t$ with $\mathbb P(Z\le t)>\frac12$; then $\mathbb P(Z_n\le t+1)>\frac12$ for $n\ge n_0$. By Chebyshev's inequality for $\min(Z_n,K)$, $\mathbb E\min(Z_n,K)\le t+1+(2v)^{1/2}$ for all $K\ge t+1$ and $n\ge n_0$. So $\mathbb EZ_n^2\le v+(t+1+(2v)^{1/2})^2$. (For the finitely many other $n$ argue in the same way with $Z_n$ in place of $Z$.) The rest is uniform integrability and Fatou's lemma. $\square$

---

## 3. The count as a function on the coefficient space

Let $f=\sum_{i\le D}\xi_iY_i$ be nice and $f_\xi=\sum\xi_iY_i$ for $\xi\in\mathbb R^D$. For $p\in X$ let $\mathcal M(p)\xi=U_\xi(p)$ be the scaled 1-jet of $f_\xi$ at $p$, $A(p)=\mathcal M(p)\mathcal M(p)^T=\operatorname{Cov}U_L(p)$, $L_p=\ker\mathcal M(p)$ (dimension $D-m-1$), $H_\xi(p)$ the scaled Hessian at $p$, and $Y(p)\in\mathbb R^D$ the vector with $\langle\xi,Y(p)\rangle=\langle f_\xi(p),e_p(p)\rangle$; so $\langle Y(p),Y(q)\rangle=K_L(p,q)$. $X_\bullet\sim\mathcal N(0,I_D)$ denotes the coefficient vector (written $\mathsf X$ below). Let $C_0(\xi)$ be the set of the singular zeros of $f_\xi$, $\Delta=\{\xi:C_0(\xi)\ne\emptyset\}$ and $\Delta_{reg}$ the set of $\xi\in\Delta$ with exactly one singular zero $p(\xi)$, $\det H_\xi(p(\xi))\ne0$. $\mathcal H^{D-1}$ is the Hausdorff measure. Let $\pi:\tilde X\to X$ be a covering with $n_0$ sheets, $N_1(\xi)$ the number of components of $Z(f_\xi)$ and $N_\pi(\xi)$ the number of components of $\pi^{-1}(Z(f_\xi))$. In Sections 3, 4 and 7–9 $N$ denotes one of the three functions $N_1$, $N_\pi$, $n_0N_1-N_\pi$, and $n_N=1,\ n_0,\ 0$ respectively. Constants may depend on $n_0$.

**Proposition 3.1.** (a) $\Delta$ is closed and a Lebesgue null set, $N$ is finite and locally constant on $\mathbb R^D\setminus\Delta$. (b) $\Delta_{reg}$ is a $C^\infty$ hypersurface, relatively open in $\Delta$, with unit normal $\mathbf v(\xi)=Y(p(\xi))/|Y(p(\xi))|$; $\mathcal H^{D-1}(\Delta\setminus\Delta_{reg})=0$ and $\mathcal H^{D-1}(\Delta\cap B_r)\le C_fr^{D-1}$. (c) Near $\xi_0\in\Delta_{reg}$ the function $N$ takes one value $N_+$ on the side to which $\mathbf v$ points and one value $N_-$ on the other side, and $|N_+-N_-|\le2n_0$. (d) For every Borel function $g\ge0$
$$\int\sum_{p\in C_0(\xi)}g(p,\xi)\,d\mathcal H^{D-1}(\xi)=\int_X\int_{L_p}g(p,\xi)\,|\det H_\xi(p)|\Big(\frac{K_L(p,p)}{\det A(p)}\Big)^{1/2}d\mathcal H^{D-m-1}(\xi)\,dV_L(p).\tag{3.1}$$

*Proof.* These are Lemmas 3.1, 3.2, 3.4, 3.5 and Corollary 3.3 of [BU]. Their proofs use only that $X$ is compact, the $Y_i$ are smooth, $\mathcal M(p)$ has rank $m+1$ for all $p$, and (FR); they are local on $X$, so that sections of $\ell_L$ are treated in local unit frames, whose change of sign changes neither $\Delta$ nor (3.1), and changes $Y(p)$ to $-Y(p)$. In (c), for a covering, $f_\xi\circ\pi$ passes $n_0$ singular zeros at once, one in each of the $n_0$ disjoint copies of a small ball around $p(\xi_0)$; switching one Morse ball changes the number of components by at most $1$ ([BU, Lemma 3.5, Step 4]), and the $n_0$ balls are switched one after the other. $\square$

For $p\in X$ and $\xi\in L_p$ let
$$j_p(\xi)=\lim_{\varepsilon\downarrow0}\big[N(\xi+\varepsilon Y(p))-N(\xi-\varepsilon Y(p))\big]\ \text{ if }\xi\in\Delta_{reg},\qquad j_p(\xi)=0\ \text{ otherwise}.$$
If $\xi\in\Delta_{reg}\cap L_p$, then $C_0(\xi)=\{p\}$, and $j_p(\xi)=N_+-N_-$, $|j_p|\le2n_0$. The vector $j_p(\xi)Y(p)$ does not depend on the choice of $e_p$. By (3.1) with $g=\mathbf 1_{\Delta\setminus\Delta_{reg}}$: *for almost every $p\in X$ and almost every $\xi\in L_p$, $\det H_\xi(p)=0$ or $\xi\in\Delta_{reg}$.* (3.2)

For $0\le t\le1$ let $\mathsf X^t=t\mathsf X+(1-t^2)^{1/2}\mathsf X'$ with an independent copy $\mathsf X'$ of $\mathsf X$; for $t<1$ let $\gamma_t$ be the density of $(\mathsf X,\mathsf X^t)$. For $K\in\mathbb N$ let $\tau_K(x)=\max(-K,\min(x,K))$, $N_K=\tau_K(N)$, $\Phi_K(t)=\mathbb E[N_K(\mathsf X)N_K(\mathsf X^t)]$.

**Proposition 3.2.** $\Phi_K$ is continuous on $[0,1]$ and non-decreasing, $\operatorname{Var}N_K(\mathsf X)=\Phi_K(1)-\Phi_K(0)=\int_0^1\Phi_K'(t)\,dt$, and for $0<t<1$
$$\Phi_K'(t)=\iint_{\Delta_{reg}\times\Delta_{reg}}J_K(\xi)J_K(\eta)\langle\mathbf v(\xi),\mathbf v(\eta)\rangle\gamma_t(\xi,\eta)\,d\mathcal H^{D-1}(\xi)\,d\mathcal H^{D-1}(\eta),\qquad J_K=\tau_K(N_+)-\tau_K(N_-).$$

*Proof.* [BU, Lemma 3.6 and Theorem 3.7]; there $|J_K|\le1$, here $|J_K|\le2n_0$, which changes nothing: the proofs use only that $N_K$ is bounded, locally constant off $\Delta$, with bounded jumps across $\Delta_{reg}$, and Proposition 3.1(a), (b). ($\mathbb EN^2<\infty$ is used in [BU] only for the limit $K\to\infty$, which is not claimed here.) $\square$

---

## 4. Proof of Theorem 1

Let $f=f_L$ be nice with $(\mathrm S1)_3$ and $(\mathrm S2)$. For Borel sets $Q,Q'\subset X$ let
$$B_t(Q,Q')=\iint_{p(\xi)\in Q,\ p(\eta)\in Q'}J_K(\xi)J_K(\eta)\langle\mathbf v(\xi),\mathbf v(\eta)\rangle\gamma_t(\xi,\eta)\,d\mathcal H^{D-1}d\mathcal H^{D-1}.$$

**Lemma 4.1.** $|B_t(Q,Q')|\le\frac12\big(B_t(Q,Q)+B_t(Q',Q')\big)$ for $0<t<1$; in particular $B_t(Q,Q)\ge0$.

*Proof.* Let $g_{1-t}$ be the density of $\mathcal N(0,(1-t)I_D)$ and $Z\sim\mathcal N(0,I_D)$. If $Z,\mathsf X_1,\mathsf X_2$ are independent standard normal vectors, then $(t^{1/2}Z+(1-t)^{1/2}\mathsf X_1,\,t^{1/2}Z+(1-t)^{1/2}\mathsf X_2)$ has the density $\gamma_t$. So $\gamma_t(\xi,\eta)=\mathbb E_Z[g_{1-t}(\xi-t^{1/2}Z)g_{1-t}(\eta-t^{1/2}Z)]$, and $B_t(Q,Q')=\mathbb E_Z\langle\mathcal V_Q(Z),\mathcal V_{Q'}(Z)\rangle$ with $\mathcal V_Q(Z)=\int_{p(\xi)\in Q}J_K(\xi)\mathbf v(\xi)g_{1-t}(\xi-t^{1/2}Z)d\mathcal H^{D-1}(\xi)\in\mathbb R^D$. (All integrals converge absolutely by Proposition 3.1(b).) $\square$

For $p\ne q$ and $0<t<1$ let
$$\mathsf p_t(p,q)=\frac{\mathbb E\big[|\det H_{\mathsf X}(p)|\,|\det H_{\mathsf X^t}(q)|\ \big|\ U_{\mathsf X}(p)=0,U_{\mathsf X^t}(q)=0\big]}{(2\pi)^{m+1}(\det\Sigma_t(p,q))^{1/2}},\qquad\Sigma_t(p,q)=\begin{pmatrix}A(p)&tJ_L(p,q)\\tJ_L(p,q)^T&A(q)\end{pmatrix}.$$
By (3.1), applied in $\xi$ and in $\eta$, and Gaussian disintegration ([BU, Proposition 3.8]; the factors $K_L(p,p)^{1/2}K_L(q,q)^{1/2}$ from (3.1) turn the normalised kernel $\langle\mathbf v,\mathbf v\rangle$ into $K_L(p,q)$)
$$|B_t(Q,Q')|\le C\iint_{Q\times Q'}|K_L(p,q)|\,\mathsf p_t(p,q)\,dV_L(p)\,dV_L(q).\tag{4.1}$$

**Lemma 4.2.** There are $C$ and $\delta_0\in(0,1)$ such that for $L\ge L_0$, $0<t<1$, $p\ne q$:
(a) if $|J_L(p,q)|\le\frac12a^2$, then $\mathsf p_t(p,q)\le C$;
(b) if $d_L(p,q)\le\delta_0$, then $\mathsf p_t(p,q)\le C(1-t^2)^{-1/2}\big(1-t^2+ct^2d_L(p,q)^2\big)^{-m/2}$;
(c) if $Q$ has $d_L$-diameter $\le\delta_0$, then $B_t(Q,Q)\le\omega(t):=C(1-t)^{-1/2}\log\frac e{1-t}$.

*Proof.* The conditional expectation in $\mathsf p_t$ is at most $C$, since conditioning does not increase the variances of the entries of the Hessians ([BU, Lemma 4.3]). Let $\rho_1\ge\dots\ge\rho_{m+1}$ be the singular values of $A(p)^{-1/2}J_L(p,q)A(q)^{-1/2}$ (the canonical correlations). Then $\det\Sigma_t=\det A(p)\det A(q)\prod_i(1-t^2\rho_i^2)$ ([BU, Lemma 4.1]). (a) Here $\rho_i\le a^{-2}|J_L(p,q)|\le\frac12$. (b) By [BU, Proposition 4.5] $1-\rho_2^2\ge c\,d_L(p,q)^2$ for $d_L(p,q)\le\delta_0$; so $\prod_i(1-t^2\rho_i^2)\ge(1-t^2)(1-t^2+ct^2d_L^2)^m$. The proof there: write $q=E_p(w)$; for $v\in\mathbb R^m$, $v\cdot\nabla F_{L,p}(w)=v\cdot\nabla F_{L,p}(0)+\partial_w\partial_vF_{L,p}(0)+R$, where $\|R\|_{L^2}\le C|w|^2|v|$ by $(\mathrm S1)_3$, and the conditional variance of the second term given $U_L(p)$ is at least $a^2|w|^2|v|^2$ by $(\mathrm S2)$; so the conditional variance of $v\cdot\nabla F_{L,p}(w)$ given $U_L(p)$ is at least $\frac14a^2|w|^2|v|^2$ if $|w|\le\delta_0$, and $1-\rho_2^2$ is at least the minimum of the quotient of the conditional and the unconditional variance over the $m$-dimensional space of these functionals (Courant–Fischer). (c) By (4.1), (b) and $|K_L|\le C$, with $\varepsilon=1-t^2$,
$$B_t(Q,Q)\le C\varepsilon^{-1/2}\int_0^{\delta_0}(\varepsilon+ct^2\varrho^2)^{-m/2}\varrho^{m-1}d\varrho .$$
For $t\le\frac12$ this is bounded. For $t\ge\frac12$ split the integral at $\varrho=\varepsilon^{1/2}$: it is at most $C+C\log^+(1/\varepsilon)$. $\square$

**Proof of Theorem 1.** *Nice sections.* Let $X=\bigsqcup_aQ_a$ be a partition into Borel sets with $d_L$-diameter $\le\delta_0$ and $V_L(Q_a)\ge c$ (Voronoi cells of a maximal $\frac{\delta_0}4$-separated set). By $(\mathrm S1)_3$ the function $|J_L|$ is Lipschitz with a constant $C$ in each variable with respect to $d_L$ at small distances. So we may assume, decreasing $\delta_0$: if $|J_L|>\frac12a^2$ at one point of $Q_a\times Q_b$, then $|J_L|\ge\frac14a^2$ on $Q_a\times Q_b$. Call such a pair $(a,b)$ *bad* and the other pairs *good*. The pairs $(a,a)$ are bad since $|J_L(p,p)|\ge a^2$. The number of the bad pairs is at most $C\iint|J_L|^2dV_LdV_L$. By Lemma 4.1 and Lemma 4.2(c) each bad pair contributes at most $\omega(t)$ to $\Phi_K'(t)=\sum_{a,b}B_t(Q_a,Q_b)$, and by (4.1) and Lemma 4.2(a) the good pairs contribute at most $C\iint|K_L|dV_LdV_L$. So for all $K$ and $0<t<1$
$$0\le\Phi_K'(t)\le C\iint|K_L|\,dV_L\,dV_L+C\,\omega(t)\iint|J_L|^2\,dV_L\,dV_L.\tag{4.2}$$
Since $\int_0^1\omega<\infty$, $\operatorname{Var}N_K(\mathsf X)\le v:=C\iint(|K_L|+|J_L|^2)$ for every $K$. *General sections.* By Lemma 2.1 the bound holds for $N_K(f^{(n)})$ with constants independent of $n$ and $K$, and $N(f^{(n)})\to N(f_L)$. Lemma 2.2 gives $\mathbb EN(f_L)^2<\infty$ and the first inequality of the theorem; here $\iint(|K^{(n)}|+|J^{(n)}|^2)\to\iint(|K_L|+|J_L|^2)$. *Second inequality.* $|K_L|\le|J_L|\le C$; so by the Cauchy–Schwarz inequality $L^{-2m}\iint(|K_L|+|J_L|^2)dV_LdV_L\le V(X)\kappa_L^{1/2}+C\kappa_L\le C'\kappa_L^{1/2}$. $\square$

*Remark 4.3.* The same proof gives Theorem 1 for $N_\pi$. The bound (4.2) holds for all three counts of Section 3; for $n_0N_1-N_\pi$ the second moment is finite because it is finite for $N_1$ and $N_\pi$. The number of nodal domains differs from $N$ by a bounded amount (Section 8.4), so Theorem 1 holds for it too ($\kappa_L\ge cL^{-m}$, since $|J_L|\ge\frac12a^2$ near the diagonal).

**Lemma 4.4 (consequences of $(\mathrm S3)$).** Assume $(\mathrm S1)_3$, $(\mathrm S2)$, $(\mathrm S3)$. (a) $\sup_{L\ge L_0}\sup_p\int_X|J_L(p,q)|dV_L(q)<\infty$. (b) $\lim_{b\to\infty}\limsup_{L\to\infty}\sup\{|J_L(p,q)|:d_L(p,q)\ge b\}=0$. (c) For nice $f_L$ and $0<s<1$: $\Phi_K(1)-\Phi_K(s)\le L^m\delta(s)$ with $\delta(s)=C\int_s^1(1+\omega(t))dt\to0$ as $s\to1$, $C$ independent of $L,K,s$.

*Proof.* (a) is clear since $|J_L|\le C$. (b) If $|J_L(p,q)|=\varepsilon$ and $d_L(p,q)\ge b+1$, then $|J_L(p,\cdot)|\ge\varepsilon/2$ on the $d_L$-ball of radius $c\varepsilon$ about $q$, so $c'\varepsilon^{m+1}\le\int_{d_L(p,q')\ge b}|J_L(p,q')|dV_L(q')$. (c) follows from (4.2), as $\iint(|K_L|+|J_L|^2)dV_LdV_L\le CL^m$ by (a). $\square$

---

## 5. The local jump

**Lemma 5.1.** Let $R>0$ and let $g\in C^3(\bar B_R)$ satisfy $g(0)=0$, $\nabla g(0)=0$. Call $g$ *$R$-regular* if $D^2g(0)$ is invertible, $g$ has no singular zero in $\bar B_R\setminus\{0\}$, and $g|_{\partial B_R}$ has no singular zero. For an $R$-regular $g$ there is $r_g>0$ with the following property. Let $0<r\le r_g$ and let $p\in C^2(\bar B_R)$ with $p(0)>0$. For all sufficiently small $\varepsilon>0$ (depending on $g,r,p$) $g\pm\varepsilon p$ has no singular zero in $\bar B_R$, on $\partial B_R$ and on $\partial B_r$, and the numbers
$$a_R^\pm(g)=\#\{\text{components of }Z(g\pm\varepsilon p)\cap\bar B_R\text{ that meet }\bar B_r\text{ and do not meet }\partial B_R\},$$
$$b_R^\pm(g)=\#\{\text{components of }Z(g\pm\varepsilon p)\cap\bar B_R\text{ that meet both }\bar B_r\text{ and }\partial B_R\}$$
do not depend on $r,p,\varepsilon$. We have $a_R^\pm+b_R^\pm\le2$. The set of the $R$-regular functions is open in $\{g\in C^3(\bar B_R):g(0)=0,\nabla g(0)=0\}$ with respect to the $C^2$ norm, and $a_R^\pm,b_R^\pm$ are locally constant on it.

*Proof.* Let $\lambda$ be the smallest singular value of $D^2g(0)$ and choose $r_g<R$ with $\|D^2g(x)-D^2g(0)\|\le c_0\lambda$ for $|x|\le r_g$, where $c_0=c_0(m)$ is small. *Spheres.* If $0<|x|\le r_g$, $g(x)=0$ and the tangential part of $\nabla g(x)$ vanishes, then $\nabla g(x)=\mu x$ and $\mu|x|^2=x\cdot\nabla g(x)=x\cdot\nabla g(x)-2g(x)=O(c_0\lambda|x|^2)$ by Taylor's formula; so $|\nabla g(x)|\le Cc_0\lambda|x|$, but $|\nabla g(x)|\ge(1-c_0)\lambda|x|$, a contradiction for small $c_0$. So $Z(g)\setminus\{0\}$ is transversal to all spheres $\partial B_{r'}$, $r'\le r_g$. *No singular zero.* On $\bar B_{r_g}$ the gradient of $g\pm\varepsilon p$ is injective for small $\varepsilon$, its zero $x_\varepsilon$ (if any) has $|x_\varepsilon|\le C\varepsilon$, and $(g\pm\varepsilon p)(x_\varepsilon)=\pm\varepsilon p(0)+O(\varepsilon^2)\ne0$. On $\bar B_R\setminus B_{r_g}$ and on the spheres use compactness. *Independence.* Two choices $(p_0,\varepsilon_0)$, $(p_1,\varepsilon_1)$ with the same $r$ are joined by the path $\varepsilon_\theta p_\theta$, $p_\theta=(1-\theta)p_0+\theta p_1$, after both $\varepsilon_i$ have been decreased (which is itself such a path); $p_\theta(0)>0$, and for small $\varepsilon$ all statements hold uniformly in $\theta$. By the isotopy principle on $\bar B_R$, cut along $\partial B_r$, the numbers agree. For $r'<r\le r_g$: by transversality every component of $Z(g)\cap(\bar B_r\setminus B_{r'})$ meets $\partial B_{r'}$ (flow towards $0$ along $Z(g)$), and by the isotopy principle the same holds for $g\pm\varepsilon p$ with small $\varepsilon$; so a component meets $\bar B_r$ if and only if it meets $\bar B_{r'}$. *At most two.* By the Morse lemma $Z(g\pm\varepsilon p)\cap\bar B_r$ has at most two components for small $r$ and suitable $p$. *Stability.* If $g_n\to g$ in $C^2(\bar B_R)$ in the given space, then for large $n$ the same $r_g$ works for $g_n$ (with $2c_0$ in place of $c_0$), $g_n$ is $R$-regular, one $\varepsilon$ serves for all large $n$, and $Z(g_n\pm\varepsilon p)$ is isotopic to $Z(g\pm\varepsilon p)$ by the isotopy principle. $\square$

**Definition 5.2.** $\mathsf{Good}_R$ is the set of the $R$-regular $g$ with $b_R^+(g)\le1$ and $b_R^-(g)\le1$. $\mathsf j_R(g)=a_R^+(g)-a_R^-(g)$ if $g\in\mathsf{Good}_R$, and $\mathsf j_R(g)=0$ otherwise. A stationary Gaussian field $F$ with non-degenerate $U=(F(0),\nabla F(0))$ and $C^3$ paths has the property **(LU)** if $\mathbb P(G\in\mathsf{Good}_R)\to1$ as $R\to\infty$, where $G=F-\mathbb E[F(\cdot)U^T](\operatorname{Cov}U)^{-1}U$.

By Lemma 5.1, $\mathsf{Good}_R$ is open and $\mathsf j_R$ is locally constant on the set of the $R$-regular functions, both in the $C^2$ topology; $|\mathsf j_R|\le2$.

**Lemma 5.3 (dependence on $R$).** Let $R<R'$ and let $g$ be $R$- and $R'$-regular. (a) If $b_{R'}^\pm(g)\ge2$, then $b_R^\pm(g)\ge2$. (b) If $g\in\mathsf{Good}_R$, then $g\in\mathsf{Good}_{R'}$ and $\mathsf j_{R'}(g)=\mathsf j_R(g)$. (c) Let $F$ be as in Definition 5.2 and suppose that $G$ is almost surely $R$-regular for each fixed $R$. Then (LU) holds if and only if almost surely, for each sign, no two different unbounded components of $Z(G\pm\varepsilon p)$ meet $\bar B_r$ ($r\le r_G$, $p$ compactly supported with $p(0)>0$, $\varepsilon$ small).

*Proof.* Let $Z_\pm=Z(g\pm\varepsilon p)$. (*) *A component $C$ of $Z_\pm\cap\bar B_{R}$ that meets $\bar B_r$ meets $\partial B_R$ if and only if it contains a component of $Z_\pm\cap(\bar B_R\setminus B_r)$ that meets both boundary spheres:* take a path in $C$ from $\bar B_r$ to $\partial B_R$ after its last visit to $\bar B_r$. Call these components *arms* (from $r$ to $R$). By the isotopy principle on $\bar B_R\setminus B_r$, there is a natural bijection between the arms of $Z_+$ and of $Z_-$, compatible with the connections in $\bar B_{R'}\setminus B_r$.
(a) Two different components of $Z_\pm\cap\bar B_{R'}$ that meet $\bar B_r$ and $\partial B_{R'}$ contain, by (*), arms from $r$ to $R'$, hence arms from $r$ to $R$; these lie in different components of $Z_\pm\cap\bar B_R$. (b) The first claim is (a). The components counted by $a_R^\pm$ are also counted by $a_{R'}^\pm$. Let $b_R^+=1$. Then there are arms from $r$ to $R$, so $b_R^-=1$. The component $C_\pm$ counted by $b_R^\pm$ contains all arms from $r$ to $R$. Let $C'_\pm\supset C_\pm$ be the component of $Z_\pm\cap\bar B_{R'}$. By (*) it meets $\partial B_{R'}$ if and only if there is an arm from $r$ to $R'$, and this does not depend on the sign. So $a_{R'}^\pm=a_R^\pm+\mathbf 1\{\text{no arm from }r\text{ to }R'\}$. (c) Let $R_k\uparrow\infty$ be fixed. By (a) the events $\{b_{R_k}^\pm(G)\ge2\}$ decrease. If two different unbounded components meet $\bar B_r$, then all these events occur. Conversely, suppose that they all occur for one sign. $Z_\pm\cap\bar B_r$ has at most two components $P_1,P_2$ (for small $r$); so for every $k$ they lie in different components of $Z_\pm\cap\bar B_{R_k}$, and both of these meet $\partial B_{R_k}$. So $P_1,P_2$ lie in different components of $Z_\pm$, and both are unbounded. $\square$

**Lemma 5.4 (localisation).** Let $f$ be nice, $\xi\in\Delta_{reg}$, $p=p(\xi)$, $R<\varrho_0L$, and let $g(v)=\langle f_\xi(E_pv),e_p(E_pv)\rangle$ on $\bar B_R$. If $g\in\mathsf{Good}_R$, then $j_p(\xi)=n_N\,\mathsf j_R(g)$; that is, the jumps of $N_1$, $N_\pi$, $n_0N_1-N_\pi$ are $\mathsf j_R(g)$, $n_0\mathsf j_R(g)$ and $0$.

*Proof.* It is enough to consider $N_1$ and $N_\pi$. $f_{\xi\pm\varepsilon Y(p)}=f_\xi\pm\varepsilon\,\mathbb E[f(\cdot)\langle f(p),e_p(p)\rangle]$; in the chart this is $g\pm\varepsilon p_0$ with $p_0(0)=K_L(p,p)>0$. Let $r\le r_g$ and $\varepsilon$ be small, $Z_\pm=Z(f_{\xi\pm\varepsilon Y(p)})$, $B=E_p(\bar B_r)$, $B'=E_p(\bar B_R)$. *The count $N_1$.* Outside $B$ the section $f_\xi$ has no singular zero; so by the isotopy principle on $X\setminus E_p(B_r)$, cut along $\partial B'$, there is a homeomorphism $Z_-\setminus E_p(B_r)\to Z_+\setminus E_p(B_r)$ that preserves $\partial B$ and $\partial B'$. So $Z_+$ and $Z_-$ have the same number of components that do not meet $B$, and $j_p(\xi)=c^+-c^-$, where $c^\pm$ is the number of the components of $Z_\pm$ that meet $B$. A component of $Z_\pm\cap B'$ that does not meet $\partial B'$ is a component of $Z_\pm$. So $c^\pm=a_R^\pm(g)+\mathbf 1\{b_R^\pm(g)\ge1\}$, because $b_R^\pm\le1$. By (*) in the proof of Lemma 5.3, $b_R^\pm\ge1$ if and only if there is an arm from $r$ to $R$, which does not depend on the sign. So $j_p(\xi)=a_R^+-a_R^-$.
*The count $N_\pi$.* The sets $B$, $B'$ lift to $n_0$ disjoint copies $B_i\subset B_i'$. Again $j_p(\xi)=\tilde c^+-\tilde c^-$ with the numbers $\tilde c^\pm$ of the components of $\pi^{-1}(Z_\pm)$ that meet $\bigcup B_i$. The components of $\pi^{-1}(Z_\pm)\cap B_i'$ that meet $B_i$ and not $\partial B_i'$ give $n_0a_R^\pm(g)$ components. If there is no arm, these are all. If there are arms, then for each $i$ and each sign exactly one component $\ell_i^\pm$ of $\pi^{-1}(Z_\pm)\cap B_i'$ meets $B_i$ and $\partial B_i'$, and it contains all arms in $B_i'$. The remaining components of $\pi^{-1}(Z_\pm)$ that meet $\bigcup B_i$ correspond to the classes of $\{1,\dots,n_0\}$ under the equivalence relation "$\ell_i^\pm$ and $\ell_{i'}^\pm$ are connected in $\pi^{-1}(Z_\pm)$". This relation is generated by the pairs $(i,i')$ for which an arm in $B_i'$ and an arm in $B_{i'}'$ are connected in $\pi^{-1}(Z_\pm)$ outside $\bigcup B_i$: a path that enters some $B_k$ does this through $\ell_k^\pm$, as the other components in $B_k'$ that meet $B_k$ are isolated. By the isotopy principle this does not depend on the sign. So $\tilde c^+-\tilde c^-=n_0(a_R^+-a_R^-)$. $\square$

---

## 6. The conditioned local fields

Let $(f_L)$ satisfy $(\mathrm S1)_4$, $(\mathrm S2)$, $(\mathrm S3)$, $(\mathrm S4)$. For $p\in X$ let $c_{L,p}(v)=\operatorname{Cov}(U_L(p))^{-1}\mathbb E[U_L(p)F_{L,p}(v)]\in\mathbb R^{m+1}$ and $G_{L,p}=F_{L,p}-c_{L,p}\cdot U_L(p)$. This field is independent of $U_L(p)$ and has a singular zero at $0$. In the same way define $c_p$, $G_p$ and $A_p=\operatorname{Cov}U_{F_p}(0)$ from the limit field $F_p$, $U_F(u)=(F(u),\nabla F(u))$.

**Lemma 6.1.** Let $p$ be a point as in $(\mathrm S4)$.
(a) For every $R$, $F_{L,p}\to F_p$ in law in $C^3(\bar B_R)$, and $G_{L,p}\to G_p$ in law in $C^3(\bar B_R)$.
(b) $k_p,\nabla k_p,\nabla^2k_p\in L^1(\mathbb R^m)$. The spectral measure of $F_p$ has a continuous density that is not identically $0$. Finitely many derivatives of $F_p$ at finitely many distinct points are linearly independent.
(c) For every fixed $R>0$ $G_p$ is almost surely $R$-regular.
(d) $\liminf_{L\to\infty}\mathbb P(G_{L,p}\in\mathsf{Good}_R)\ge\mathbb P(G_p\in\mathsf{Good}_R)$.
(e) Let $u\in\mathbb R^m$ and $q=E_p(u)$. With suitable $I_q,e_q$ the pair $(F_{L,p},F_{L,q})$ converges in law in $C^3(\bar B_R)^2$ to $(F_p,F_p(u+\cdot))$, $c_{L,q}\to c_p$ in $C^3(\bar B_R)$ and $\operatorname{Cov}U_L(q)\to A_p$.

*Proof.* (a) By $(\mathrm S1)_4$ (in the charts around the points of $\bar B_R$) the kernels of $F_{L,p}$ are bounded in $C^{4,4}(\bar B_R^2)$; so by the theorem of Arzelà and Ascoli they converge in $C^{3,3}$. The third derivatives $\partial^\alpha F_{L,p}$ satisfy $\mathbb E|\partial^\alpha F_{L,p}(v)-\partial^\alpha F_{L,p}(w)|^2\le C|v-w|^2$; by Kolmogorov's criterion the laws are tight in $C^3$. As $\operatorname{Cov}U_L(p)\ge a^2I$, also $c_{L,p}\to c_p$ in $C^3$. (b) $J_L(p,E_pu)\to\mathbb E[U_{F_p}(0)U_{F_p}(u)^T]$ for each $u$, and the entries of the limit are, up to signs, $k_p,\nabla k_p,\nabla^2k_p$ at $u$. By Fatou's lemma and Lemma 4.4(a) they are integrable. So the spectral density is continuous; it is not $0$ since $k_p(0)>0$. A linear relation would give a finite sum $\sum_jP_j(\xi)e^{ix_j\cdot\xi}$ with polynomials $P_j$ that vanishes on a non-empty open set of $\xi$, hence everywhere, hence $P_j=0$. (c) $D^2G_p(0)$ is a non-degenerate Gaussian vector in the space of symmetric matrices by (b); so it is almost surely invertible. For $x\ne0$ the vector $(G_p(x),\nabla G_p(x))$ is non-degenerate by (b), and its covariance is continuous in $x$. By Bulinskaya's lemma on compact subsets of $\bar B_R\setminus\{0\}$ and on $\partial B_R$ (for $G_p$ and its tangential gradient) $G_p$ is $R$-regular. (d) follows from (a), (c), the openness of $\mathsf{Good}_R$ and the portmanteau theorem. (e) $E_q^{-1}\circ E_p(u+\cdot)\to\mathrm{id}$ in $C^4$ on compact sets if $I_q$ is the parallel transport of $I_p$ along the geodesic, since the metrics $L^2E_p^*g$ converge to the Euclidean metric with all derivatives; take $e_q=e_p$. $\square$

---

## 7. The smoothed count

Let $f_L$ be nice with $(\mathrm S1)_4$, $(\mathrm S2)$, $(\mathrm S3)$, and let $N$ be one of the counts of Section 3. By Theorem 1 and Remark 4.3 $\mathbb EN(\mathsf X)^2<\infty$. Fix $0<s<1$, $s'=(1-s^2)^{1/2}$. $C_s$ denotes constants that may also depend on $s$ and $n_0$, not on $L$. Let
$$S(\mathsf X)=\mathbb E\big[N(s\mathsf X+s'\mathsf X')\,\big|\,\mathsf X\big].$$
For $p\in X$ let $\mathsf X^{\perp p}$ be the orthogonal projection of $\mathsf X$ to $L_p$; the local field of $f_{\mathsf X^{\perp p}}$ at $p$ is $G_{L,p}$, computed from $f_{\mathsf X}$. Let $\mathsf W_p=s\mathsf X^{\perp p}+s'\mathsf X'^{\perp p}$ and
$$\Theta(p;\mathsf X)=\psi_p(\mathsf X)\,\mathbb E\big[j_p(\mathsf W_p)\,|\det H_{\mathsf W_p}(p)|\ \big|\ \mathsf X\big],\qquad\psi_p(\mathsf X)=\frac{\exp\big(-\frac{s^2}{2s'^2}\langle A(p)^{-1}U_{\mathsf X}(p),U_{\mathsf X}(p)\rangle\big)}{(2\pi s'^2)^{(m+1)/2}(\det A(p))^{1/2}}.$$
($\psi_p(\mathsf X)$ is the conditional density of $U_{s\mathsf X+s'\mathsf X'}(p)$ at $0$ given $\mathsf X$.) $\Theta(p;\mathsf X)Y(p)$ does not depend on the choice of $e_p$.

**Lemma 7.1.** (a) $\mathbb ES=\mathbb EN$ and $\mathbb E|N-S|^2\le L^m\delta(s)$, with $\delta(s)\to0$ as $s\to1$, uniformly in $L\ge L_0$.
(b) $\sup_p\mathbb E|\Theta(p;\mathsf X)|^q\le C_{s,q}$ for all $q<\infty$.
(c) $S$ belongs to the Gaussian Sobolev space $\mathbb D^{1,2}$, and its derivative is $DS(\mathsf X)=s\int_X\Theta(p;\mathsf X)\,Y(p)\,dV_L(p)\in\mathbb R^D$.

*Proof.* (a) Let $\Phi(t)=\mathbb E[N(\mathsf X)N(\mathsf X^t)]=\lim_K\Phi_K(t)$. Then $\mathbb E[NS]=\Phi(s)$, and $\mathbb ES^2=\Phi(s^2)$, because two conditionally independent copies of $s\mathsf X+s'\mathsf X'$ given $\mathsf X$ have the correlation $s^2$. As $\Phi$ is non-decreasing, $\mathbb E|N-S|^2=\Phi(1)-2\Phi(s)+\Phi(s^2)\le\Phi(1)-\Phi(s)$, and Lemma 4.4(c) applies. (b) $\psi_p\le C_s$, $|j_p|\le2n_0$, and the entries of $H_{\mathsf W_p}(p)$ are Gaussian with variances at most $C$. (c) First replace $N$ by $N_K$. Let $g$ be the density of $\mathcal N(0,s'^2I_D)$. Then $S_K(x)=\int N_K(z)g(z-sx)dz$ is smooth and
$$\nabla S_K(x)=-s\int N_K(z)\nabla g(z-sx)\,dz=s\int_{\Delta_{reg}}J_K(z)\mathbf v(z)g(z-sx)\,d\mathcal H^{D-1}(z),$$
because $N_K$ is a bounded function of locally bounded variation with $DN_K=J_K\mathbf v\mathcal H^{D-1}|_{\Delta_{reg}}$ ([BU, Lemma 3.6]) and $\mathcal H^{D-1}(\Delta\cap B_r)$ grows at most like $r^{D-1}$. By (3.1), with $j_{p,K}$ in place of $j_p$ for $N_K$ in place of $N$, this equals
$$s\int_XY(p)\,(\det A(p))^{-1/2}\int_{L_p}j_{p,K}(z)|\det H_z(p)|\,g(z-sx)\,d\mathcal H^{D-m-1}(z)\,dV_L(p).$$
For a Gaussian vector $\mathsf W$ with density $g(\cdot-sx)$ and the linear map $\mathcal M(p)$, $\int_{L_p}\varphi(z)g(z-sx)d\mathcal H^{D-m-1}(z)=(\det A(p))^{1/2}\,p_{\mathcal M(p)\mathsf W}(0)\,\mathbb E[\varphi(\mathsf W)\,|\,\mathcal M(p)\mathsf W=0]$. With $\mathsf W=sx+s'\mathsf X'$ the density is $\psi_p(x)$, and under the condition $\mathsf W$ is distributed as its projection to $L_p$, i.e. as $sx^{\perp p}+s'\mathsf X'^{\perp p}$. This proves (c) for $N_K$. As $K\to\infty$, $N_K\to N$ and $S_K\to S$ in $L^2$, $j_{p,K}\to j_p$ pointwise with $|j_{p,K}|\le2n_0$, so $\nabla S_K$ converges in $L^2(\Omega;\mathbb R^D)$ to the right side of (c) by dominated convergence and (b). The derivative is a closed operator. $\square$

For $R<\varrho_0L$ let $\Theta^R(p;\mathsf X)$ be defined as $\Theta(p;\mathsf X)$, with $n_N\,\mathsf j_R(g)$ in place of $j_p(\mathsf W_p)$, where $g=sG_{L,p}(\mathsf X)+s'G_{L,p}(\mathsf X')$ is the local field of $f_{\mathsf W_p}$ at $p$. It depends only on the restriction of $f_{\mathsf X}$ to $E_p(\bar B_R)$.

**Lemma 7.2.** For every $L$ and almost every $p$: $\mathbb E|\Theta(p;\mathsf X)-\Theta^R(p;\mathsf X)|^4\le C_s\,\mathbb P(G_{L,p}\notin\mathsf{Good}_R)^{1/2}$.

*Proof.* $\mathsf W_p$ is a standard Gaussian vector in $L_p$. By (3.2) and Lemma 5.4, for almost every $p$, almost surely on $\{g\in\mathsf{Good}_R\}$ $j_p(\mathsf W_p)|\det H|=n_N\,\mathsf j_R(g)|\det H|$. So $|\Theta-\Theta^R|\le C_s\mathbb E[\mathbf 1\{g\notin\mathsf{Good}_R\}|\det H_{\mathsf W_p}(p)|\,|\,\mathsf X]$; use Jensen's and the Cauchy–Schwarz inequality. $g$ has the law of $G_{L,p}$. $\square$

For a stationary field $F$ as in Lemma 6.1(b), an independent copy $F'$ and $u\in\mathbb R^m$ let $G_u=F(u+\cdot)-c_F\cdot U_F(u)$, $G_u'$ the same for $F'$, and
$$\Theta_F^R(u)=\psi_F(u)\,\mathbb E\big[n_N\,\mathsf j_R(sG_u+s'G_u')\,|\det D^2(sG_u+s'G_u')(0)|\ \big|\ F\big],$$
$\psi_F(u)$ being given by the formula for $\psi_p$ with $U_F(u)$ and $\operatorname{Cov}U_F(0)$.

**Lemma 7.3.** Let $p$ be as in $(\mathrm S4)$ and let the fields $F_{L,p}$ and $F_p$ be coupled such that $F_{L,p}\to F_p$ in $C^3(\bar B_b)$ for every $b$, almost surely. Then for every $u\in\mathbb R^m$, $R>0$ and $q<\infty$: $\Theta^R(E_pu;\mathsf X)\to\Theta_{F_p}^R(u)$ in $L^q$, where the left side is regarded as a functional of $F_{L,p}$.

*Proof.* Couple the independent copies in the same way. By Lemma 6.1(e) $sG_{L,E_pu}+s'G_{L,E_pu}'\to sG_u+s'G_u'$ in $C^3(\bar B_R)$ almost surely. The limit has the law of $G_p$ and is almost surely $R$-regular, so $\mathsf j_R$ converges by Lemma 5.1. The products with the determinants are bounded in every $L^q$, so the conditional expectations converge in $L^q$. The factors $\psi$ are bounded and converge. $\square$

(Such a coupling exists by Skorokhod's theorem in the Polish space $C^3(\mathbb R^m)$; the field $F_{L,p}$, defined on $B_{\varrho_0L}$, is extended in some way outside $B_{\varrho_0L/2}$.)

---

## 8. Proof of Theorem 2: the variance

### 8.1 Reduction
It is enough to prove Theorem 2 for nice $f_L$. In general, for each $L$ apply Lemma 2.1 and choose $f'_L=f^{(n)}$ with $n=n(L)$ so large that $\mathbb P(N(f'_L)\ne N(f_L))\le1/L$, $|\mathbb EN(f'_L)-\mathbb EN(f_L)|\le1$, $\operatorname{Var}N(f_L)\le\operatorname{Var}N(f'_L)+1$ (Lemma 2.2 and (4.2)), $\sup|J'_L-J_L|\le L^{-m-1}$, and the covariances of the local fields differ by at most $1/L$. The hypotheses of the theorem hold for $(f'_L)$ with the same limit fields. If the theorem holds for $f'_L$, then the central limit theorem holds for $f_L$; so $\liminf L^{-m}\operatorname{Var}N(f_L)\ge\sigma^2$ by Fatou's lemma, and $\limsup\le\sigma^2$ by the choice of $n(L)$. The same argument applies to $N_\pi$ and to $n_0N-N_\pi$.

### 8.2 The limit
Let $f_L$ be nice and $N$ one of the counts of Section 3. Fix $s<1$. For $S\in\mathbb D^{1,2}$, $\operatorname{Var}S=\int_0^1\mathbb E\langle DS(\mathsf X),DS(\mathsf X^r)\rangle dr$ (chaos expansion). By Lemma 7.1(c)
$$L^{-m}\operatorname{Var}S=s^2\int_XdV(p)\int_0^1dr\int_XK_L(p,q)\,\mathbb E\big[\Theta(p;\mathsf X)\Theta(q;\mathsf X^r)\big]dV_L(q).$$
It suffices to consider sequences $L\to\infty$. Fix $p$ as in $(\mathrm S4)$, with the property (LU) for $F_p$, and such that Lemma 7.2 holds at $p$ for all $L$ of the sequence and at almost all $q$; this is true for almost every $p$. Let $b>0$. By $(\mathrm S3)$ and Lemma 7.1(b) the part of the inner integral with $d_L(p,q)\ge b$ is at most $C_s\epsilon(b)$ for large $L$, where $\epsilon(b)\to0$ as $b\to\infty$. In the rest put $q=E_p(u)$, $|u|\le b$; then $dV_L(q)=(1+o(1))du$, and $K_L(p,E_pu)\to k_p(u)$ uniformly. By Lemma 7.2 and Lemma 6.1(d) (applied at $p$, and at the points $E_p(u)$ by means of Lemma 6.1(e)) the replacement of $\Theta$ by $\Theta^R$ changes the expectation by at most $C_s\beta_p(R)^{1/8}+o(1)$, $\beta_p(R)=\mathbb P(G_p\notin\mathsf{Good}_R)$, for almost every $u$. By Lemma 7.3, applied to $F_{L,p}$ and an independent copy, $\mathbb E[\Theta^R(p;\mathsf X)\Theta^R(E_pu;\mathsf X^r)]\to\mathbb E[\Theta_{F_p}^R(0)\Theta_{F_p^r}^R(u)]$, where $F^r=rF+(1-r^2)^{1/2}F''$ with an independent copy $F''$. Fix a sequence $R_k\to\infty$. By (LU), Lemma 5.3(b) and Lemma 6.1(c), almost surely $\mathsf j_{R_k}(G_p)$ is constant for large $k$; let $\mathsf j_\infty$ be the limit and $\Theta_F$ the functional formed with $\mathsf j_\infty$ in place of $\mathsf j_R$; then $\Theta_{F_p}^{R_k}(u)\to\Theta_{F_p}(u)$ in $L^2$. We let $L\to\infty$, then $R=R_k\to\infty$, then $b\to\infty$, and use dominated convergence in $p$ (the inner integrals are bounded by $C_s$):
$$\lim_{L\to\infty}L^{-m}\operatorname{Var}S=\int_X\sigma_s^2(F_p)\,dV(p)=:\sigma_s^2,\qquad\sigma_s^2(F)=s^2\int_{\mathbb R^m}k(u)\int_0^1\mathbb E\big[\Theta_F(0)\Theta_{F^r}(u)\big]dr\,du.\tag{8.1}$$
By Lemma 7.1(a), $\big|(L^{-m}\operatorname{Var}N)^{1/2}-(L^{-m}\operatorname{Var}S)^{1/2}\big|\le\delta(s)^{1/2}$. So the upper and the lower limit of $(L^{-m}\operatorname{Var}N)^{1/2}$ differ by at most $2\delta(s)^{1/2}$, for every $s<1$. Hence the limit exists, and it is $\lim_{s\to1}\sigma_s=:\sigma$.

By Lemma 5.4 the functional $\Theta_F$ is proportional to $n_N$. So the limits for $N_1$, $N_\pi$ and $n_0N_1-N_\pi$ are $\sigma^2$, $n_0^2\sigma^2$ and $0$, where from now on $\sigma_s^2(F)$, $\sigma^2$ refer to $N_1$.

### 8.3 The constant
For $0<t<1$ let $F^t=tF+(1-t^2)^{1/2}F'$ and
$$\varpi_t(F;u)=p_{(U_F(0),U_{F^t}(u))}(0)\;\mathbb E\Big[\mathsf j_\infty(F)\,\mathsf j_\infty(F^t(u+\cdot))\,|\det D^2F(0)|\,|\det D^2F^t(u)|\ \Big|\ U_F(0)=0,\,U_{F^t}(u)=0\Big]$$
(conditioning by Gaussian regression).

**Lemma 8.1.** Let $F=F_p$ for one of the points $p$ considered above.
(a) $\sigma_s^2(F)=\int_{\mathbb R^m}k(u)\int_0^{s^2}\varpi_t(F;u)\,dt\,du$, and $\int_{\mathbb R^m}k(u)\varpi_t(F;u)du\ge0$ for every $t\in(0,1)$. So $\sigma_s^2(F)$ is non-negative and non-decreasing in $s$. With $\sigma^2(F):=\lim_{s\uparrow1}\sigma_s^2(F)$ we have $\sigma^2=\int_X\sigma^2(F_p)\,dV(p)$.
(b) $\sigma^2(F)=\int_{\mathbb R^m}k(u)\int_0^1\varpi_t(F;u)\,dt\,du$, and the integral converges absolutely.
(c) Suppose that, after normalisation to $k(0)=1$, $F$ satisfies the hypotheses of [McA26, Theorem 2.3(1)]: $C^4$ paths, $\partial^\alpha k(x)\to0$ as $|x|\to\infty$ for $|\alpha|\le2$, a spectral measure whose support contains an open set, and $\int\sup_{|y-x|\le1}|k(y)|dx<\infty$. Then $\sigma^2(F)=\lim_{R\to\infty}R^{-m}\operatorname{Var}N_\square(R)$, where $N_\square(R)$ is the number of the components of $Z(F)$ contained in an open cube of side $R$, and $\sigma^2(F)>0$.

*Proof.* (a) If $\Theta_F(0)$ and $\Theta_{F^r}(u)$ are computed with independent copies $F_1'$, $F_2'$, then $(sF+s'F_1',\,sF^r+s'F_2')$ has the law of $(F,F^t)$ with $t=s^2r$, and $\Theta_F(0)\Theta_{F^r}(u)$ is the product of the conditional density of $(U(0),U(u))$ of this pair at $0$ and of the conditional expectation, given $(F,F^r)$. So $\mathbb E[\Theta_F(0)\Theta_{F^r}(u)]=\varpi_{s^2r}(F;u)$, which gives the formula. For the sign write $F=r^{1/2}Z+(1-r)^{1/2}F_3$, $F^r=r^{1/2}Z+(1-r)^{1/2}F_4$ in law, with independent copies $Z,F_3,F_4$ of $F$, and $T(u)=\mathbb E[\Theta_F(u)|Z]$. Then $\mathbb E[\Theta_F(0)\Theta_{F^r}(u)]=\mathbb E[T(0)T(u)]$ with a stationary field $T$, and
$$\int k(u)\,\mathbb E[T(0)T(u)]\,du=\lim_{R\to\infty}\frac1{|B_R|}\iint_{B_R\times B_R}k(u-v)\,\mathbb E[T(u)T(v)]\,du\,dv\ge0,$$
because $k$ is positive definite and integrable and $T(u)$ is bounded in $L^2$. The formula for $\sigma^2$ follows by monotone convergence. (b) $|\varpi_t(F;u)|\le4\mathsf p_t$ with the two-point density $\mathsf p_t$ of $(F,F^t)$ at $(0,u)$, as in Section 4. For $|u|\le\delta_0$ Lemma 4.2(b) applies (to the limit field, by continuity), and the integral over $t$ is at most $C|u|^{1-m}$ ([BU, Lemma 4.2]). For $|u|\ge\delta_0$ the largest canonical correlation of $U_F(0)$ and $U_F(u)$ is less than $1$ by Lemma 6.1(b), continuous in $u$, and tends to $0$ at infinity by the Riemann–Lebesgue lemma; so it is at most $1-c_F$, and $\mathsf p_t\le C_F$. As $k$ is bounded and integrable, the claim follows. (c) By [McA26, Theorem 2.3(1)] $R^{-m}\operatorname{Var}N_\square(R)\to\int k(x)\int_0^1\mu_{x,0}^t(d_x\Phi_\infty d_0^t\Phi_\infty)dt\,dx$, where $\mu_{x,y}^t(H)$ is the integral of $H$ against the two-point density as in $\varpi_t$, and $d_0\Phi_\infty(g)$ is, for large cubes $\Lambda$ around $0$, the difference of the numbers of the components of $Z(g+\varepsilon p)$ and of $Z(g-\varepsilon p)$ contained in $\Lambda$ (small bumps $p$ at $0$, small $\varepsilon$; [McA26, Section 3 and Lemma 4.4]). If $g\in\mathsf{Good}_R$ and $\bar B_R\subset\Lambda$, this difference is $\mathsf j_R(g)$: the components counted by $a_R^\pm$ are contained in $\Lambda$; if there is an arm from $r$ to $R$, then there is exactly one more component that meets $\bar B_r$, it contains all arms, and whether it is contained in $\Lambda$ does not depend on the sign (isotopy principle on $\bar\Lambda\setminus B_r$); the other components correspond to each other. So $d_0\Phi_\infty=\mathsf j_\infty$ almost surely under the conditioned law. With the symmetry $(F,F^t)\overset d=(F^t,F)$ this is (b). Positivity: [NL, Theorem H and Corollary H1] (verified), since $k\in L^1$. $\square$

*Positivity in general.* If $F_p$ satisfies the hypotheses of Lemma 8.1(c) for $p$ in a set of positive measure, then $\sigma^2>0$. This covers all ensembles of Section 11. In general $\sigma^2>0$ follows from Theorem 8 in `constructor_A2.md`: under $(\mathrm S1)_4$, $(\mathrm S2)$, $(\mathrm S3)$, $(\mathrm S4)$ one has $\operatorname{Var}N(f_L)\ge cL^m$ for large $L$.

### 8.4 Nodal domains
Let $\Omega(f)$ be the number of the components of $X\setminus Z(f)$, for a section $f$ without singular zeros. With $\mathbb Z/2$ coefficients the exact sequence of the pair $(X,Z(f))$ gives $\Omega(f)=b_0(X)+N(f)-\operatorname{rank}\big(H_{m-1}(Z(f))\to H_{m-1}(X)\big)$ ([AV, Corollary D and its proof]). So $|\Omega(f)-N(f)|\le b_0(X)+\dim H_{m-1}(X;\mathbb Z/2)$, and the limit of the variance and the central limit theorem pass from $N$ to $\Omega$.

