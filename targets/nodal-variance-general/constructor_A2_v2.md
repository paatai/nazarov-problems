Curated by Paata Ivanisvili

# The variance of the number of nodal components on closed manifolds II: tame ensembles, spectral windows, lower bounds (N094)

Constructor A, second file. Problem N094 (Nazarov–Sodin 2016, §1.5.2). Written 22 December 2026, from 03:50 PT; version 2 from 04:35 PT. The first file is `constructor_A_v2.md` (= [I]).

**STATUS: PROVED** (audit and blind reconstruction pending).
- *Theorem 6 (tame ensembles in general).* $\operatorname{Var}N(f_L)=o(L^{2m})$ under a mild additional smoothness or non-degeneracy condition, and nothing better is true: for every $\varepsilon(L)\to0$ there is a $C^\infty$ tame ensemble with $\operatorname{Var}N(f_L)\ge\varepsilon(L)L^{2m}$ for all large $L$. With the $C^{2,2}$ control in the definition of Nazarov and Sodin the variance can be infinite if $m\ge4$.
- *Theorem 7 (consequences of Theorem 1).* Upper bounds under a power decay of the correlations, and $CT^{2m}/D_T$ for random combinations of $D_T$ Laplace eigenfunctions of frequency $\le AT$.
- *Theorem 8 (lower bound).* $\operatorname{Var}N(f_L)\ge c\,\big(\iint K_L^2\,dV\,dV\big)^{-1}$ for normalised ensembles ($\mathbb Ef_L^2=1$) whose local limits have a positive density of nodal components, under a non-degeneracy of the 1-jets at two points at distance $\ge r/L$. So $cD_T\le\operatorname{Var}N\le CT^{2m}/D_T$ for many ensembles with $D_T$ independent coefficients.
- *Corollaries 9–11.* For windows $[T-w,T]$ of the spectrum on every closed manifold, monochromatic windows included: $c\,wT^{m-1}\le\operatorname{Var}N\le C\,T^{m+1}/w$. The same bounds with $w=1$ for random spherical harmonics of degree $T$ on $\mathbb S^m$ in every dimension $m\ge2$; the upper bound $CT^{m+2}$ for arithmetic random waves on $\mathbb T^m$, $m\ge5$.
- *Theorem 12 (Euclidean version of Theorem 1, all levels).* $\operatorname{Var}N(R)\le CB(R)R^m$ for stationary fields on $\mathbb R^m$; so $\operatorname{Var}N(R)\le CR^m$ if the spectral density is bounded (with some decay), and $\le CR^{m+1}$ for monochromatic waves with a bounded density on the sphere. The second bound has the right order at the nodal level for the non-isotropic plane waves of item (13) of the sheet N225.

**Not claimed:** the true order for long-range ensembles; windows shorter than a constant that depends on the manifold (except on spheres).

---

## 0. Claims

*Setting and notation* are those of [I]: $X$ is a closed Riemannian manifold of dimension $m\ge2$, $f_L$ a centred Gaussian function on $X$ (or section of a real line bundle with metric), $N(f_L)$ the number of components of $Z(f_L)$; $E_p(v)=\exp_p(I_pv/L)$, $F_{L,p}(v)=\langle f_L(E_pv),e_p(E_pv)\rangle$ the local fields, $d_L=Ld$, $dV_L=L^mdV$, $U_L(p)=(F_{L,p}(0),\nabla F_{L,p}(0))$, $J_L(p,q)=\mathbb EU_L(p)U_L(q)^T$, $K_L(p,q)=\mathbb EF_{L,p}(0)F_{L,q}(0)$;

- $(\mathrm S1)_k$: the derivatives of order $\le k$ in each variable of the covariances of all local fields are bounded by $A^2$ on $|v|,|w|\le1$;
- $(\mathrm S2)$: $\operatorname{Cov}U_L(p)\ge a^2I$, and $\operatorname{Var}(\partial_v\partial_wF_{L,p}(0)|U_L(p))\ge a^2$ for unit vectors $v,w$; $(\mathrm S2)_1$ is the first half of this;
- $(\mathrm S4)$: for almost every $p$ the covariances of $F_{L,p}$ converge pointwise to $k_p(v-w)$, the covariance of a stationary field $F_p$.

*Tame ensembles* [NS16, Definitions 2–6]: $f_L$ are functions on $X$ with $\mathbb Ef_L^2=1$; the kernels are bounded in $C^{2,2}$ in the scale $1/L$, uniformly; the covariance matrices of $L^{-1}\nabla f_L(x)$ are bounded below; for almost every $x$ the scaled kernels have a translation invariant limit, whose spectral measure has no atoms. By [NS16, Theorem 3], $L^{-m}N(f_L)\to n_\infty(X)$ in $L^1$.

> **Theorem 6.** (a) Let $(f_L)$ be a tame ensemble on $X$ that satisfies $(\mathrm S1)_{2m+3}$. Then $\mathbb E|N(f_L)|^{2+\eta}\le CL^{(2+\eta)m}$ for some $\eta=\eta(m)>0$, and $\operatorname{Var}N(f_L)=o(L^{2m})$. The last statement is also true for a tame ensemble that satisfies $(\mathrm S1)_k$ with $k=\lfloor m/2\rfloor+2$ and $(\mathrm S2)$; then $\operatorname{Var}N(f_L)\le CB_LL^m$, and the Bessel constant [I] satisfies $B_L=o(L^m)$.
> (b) Let $m\ge2$ and let $\varepsilon:[1,\infty)\to(0,\infty)$ be a function with $\varepsilon(L)\to0$ as $L\to\infty$. There is a tame ensemble $(f_L)_{L\in\mathbb N}$ on $\mathbb T^m$, with kernels that are bounded in $C^{k,k}$ for every $k$ in the scale $1/L$, with $n_\infty(\mathbb T^m)>0$ and $\operatorname{Var}N(f_L)\ge\varepsilon(L)L^{2m}$ for all sufficiently large $L$.
> (c) Let $m\ge4$. On every closed connected $X$ of dimension $m$ there is a tame ensemble with $\operatorname{Var}N(f_L)=\infty$ for all $L$.

> **Theorem 7.** (a) Assume $(\mathrm S1)_3$, $(\mathrm S2)$ and $|K_L(p,q)|\le A(1+Ld(p,q))^{-\beta}$ for all $p,q,L$ with some $\beta>0$. Then $\operatorname{Var}N(f_L)\le CL^{2m-\beta}$ for $\beta<m$, $\le CL^m\log(2L)$ for $\beta=m$ and $\le CL^m$ for $\beta>m$ ($L\ge L_0$).
> (b) Let $(\varphi_j)$ be a real orthonormal basis of $L^2(X)$ of eigenfunctions, $-\Delta\varphi_j=\lambda_j^2\varphi_j$, $W_T$ a finite set of indices with $\lambda_j\le AT$, $D_T=\#W_T$, $f_T=\sum_{j\in W_T}\xi_j\varphi_j$ with i.i.d. standard normal $\xi_j$. If $D_T^{-1/2}f_T$ satisfies $(\mathrm S1)_3$, $(\mathrm S2)$ with $L=T$, then $\operatorname{Var}N(f_T)\le CT^{2m}/D_T$ for $T\ge T_0$.

*For Theorem 8* let $G_{L,p}=F_{L,p}-\mathbb E[F_{L,p}(\cdot)U_L(p)^T]\operatorname{Cov}(U_L(p))^{-1}U_L(p)$ (the local field conditioned to have a singular zero at $p$), and $\kappa_L^0=\iint_{X\times X}K_L(p,q)^2dV(p)dV(q)$.
A *pattern* is a function $\mathsf u\in C^3(\bar B_{R_0})$, $R_0\ge1$, that is $R_0$-regular and good in the sense of [I, Lemma 5.1, Definition 5.2], with $j_0=\mathsf j_{R_0}(\mathsf u)\ne0$: $0$ is a non-degenerate critical point with the value $0$, there is no other singular zero in $\bar B_{R_0}$ and on $\partial B_{R_0}$, and the numbers of the components of $\{\mathsf u+\varepsilon=0\}$ and of $\{\mathsf u-\varepsilon=0\}$, $\varepsilon>0$ small, that pass near $0$ and stay inside $B_{R_0}$ are different, while at most one component that passes near $0$ reaches $\partial B_{R_0}$.

> **Theorem 8.** (a) Let $\mathsf u$ be a pattern. There are $\epsilon_1,r_1>0$ that depend only on $X,A,a,\mathsf u$ with the following property. Let $(f_L)$ be normalised, i.e. $K_L(p,p)=1$ for all $p$, satisfy $(\mathrm S1)_4$, $(\mathrm S2)_1$, $\kappa_L^0\to0$, and suppose that for $L\ge L_1$ there are Borel sets $X_L\subset X$ with $V(X_L)\ge c_M$ such that for $p\in X_L$, with suitable $I_p,e_p$,
> (M1) $\mathbb P(\|G_{L,p}-\mathsf u\|_{C^3(\bar B_{R_0})}<\epsilon_1)\ge c_M$;
> (M2) $\operatorname{Cov}(U_L(p),U_L(q))\ge c_MI$ for all $q\in X$ with $d_L(p,q)\ge r_1$.
> Then $\operatorname{Var}N(f_L)\ge c/\kappa_L^0$ for $L\ge L_0$, with $c>0$ depending on $X,A,a,\mathsf u,c_M$.
> (b) Let $(f_L)$ be normalised and satisfy $(\mathrm S1)_4$, $(\mathrm S2)_1$, $(\mathrm S4)$ and $\kappa_L^0\to0$. Suppose that for $p$ in a set of positive measure: $\nu(F_p)>0$ (the density of the nodal components of $F_p$, [NS16, Theorem 1]), $(F_p(0),\nabla F_p(0),F_p(x),\nabla F_p(x))$ is non-degenerate for every $x\ne0$, and $\liminf_{L\to\infty}\inf_{q:d_L(p,q)\ge r}\lambda_{\min}(\operatorname{Cov}(U_L(p),U_L(q)))>0$ for every $r>0$. Then $\operatorname{Var}N(f_L)\ge c/\kappa_L^0$ for large $L$, with some $c>0$.
> Both statements hold also for the numbers of nodal domains and for $N_\pi(f_L)$, the number of components of $\pi^{-1}(Z(f_L))$ for a finite covering $\pi:\tilde X\to X$.
> (c) Under $(\mathrm S1)_4$, $(\mathrm S2)$, $(\mathrm S3)$, $(\mathrm S4)$, $(\mathrm S5)$ of [I] $\operatorname{Var}N(f_L)\ge cL^m$ for large $L$. In particular $\sigma^2>0$ in Theorem 2 of [I].

> **Corollary 9 (spectral windows on closed manifolds).** Let $(X,g)$ be a closed connected Riemannian manifold of dimension $m\ge2$ and $f_T=\sum_{T-w_T\le\lambda_j\le T}\xi_j\varphi_j$ with $w_*\le w_T\le\frac12T$, where $w_*$ is a constant that depends on $(X,g)$. Then for $T\ge T_0$
> $$c\,w_TT^{m-1}\le\operatorname{Var}N(f_T)\le C\,T^{m+1}/w_T.$$
> For the monochromatic windows $[T-w_*,T]$: $c\,T^{m-1}\le\operatorname{Var}N(f_T)\le C\,T^{m+1}$.

> **Corollary 10 (random spherical harmonics in all dimensions).** Let $f_n$ be a random spherical harmonic of degree $n$ on $\mathbb S^m$, $m\ge2$ (independent standard Gaussian coefficients in an orthonormal basis). Then $c\,n^{m-1}\le\operatorname{Var}N(f_n)\le C\,n^{m+1}$ for $n\ge n_0$.

> **Corollary 11 (arithmetic random waves).** Let $m\ge5$, $f_n(x)=\sum_{k\in\mathbb Z^m,|k|^2=n}c_ke^{ik\cdot x}$ on $\mathbb T^m=\mathbb R^m/2\pi\mathbb Z^m$ with standard complex Gaussian $c_k$, independent up to $c_{-k}=\bar c_k$, and $T=\sqrt n$. Then $\operatorname{Var}N(f_n)\le C\,T^{m+2}$ for $n\ge n_0$.

*For Theorem 12* let $F$ be a stationary Gaussian field on $\mathbb R^m$, $m\ge2$, that satisfies [BMM25, Assumption 1]: $C^3$ paths; the covariance $K$ and its derivatives of order $\le2$ tend to $0$ at infinity; the support of the spectral measure contains an open set or a sphere about $0$. Let $\Lambda_R=[-\frac R2,\frac R2]^m$ and let $N(R)$ be the number of the components of $\{F=\ell\}$ (or of $\{F\ge\ell\}$) that meet $\Lambda_R$ but not $\partial\Lambda_R$. $B(R)$ is the smallest number with $\sum_{p\in\mathcal P}\sup_{q\in\Lambda_R,|q-p|\le1}|h(q)|^2\le B(R)\|h\|^2$ for all $h$ in the reproducing kernel space $\mathcal H$ of $F$ and all $\mathcal P\subset\Lambda_R$ with mutual distances $\ge1$.

> **Theorem 12.** (a) For every level $\ell$ there is $C$ with $\operatorname{Var}N(R)\le C\,B(R)\,R^m$ for $R\ge1$.
> (b) If the spectral measure has a density $\rho$ with $\sum_{z\in\mathbb Z^m}\sup_{z+[0,1]^m}\rho<\infty$, then $\operatorname{Var}N(R)\le CR^m$.
> (c) If the spectral measure is $a(\omega)d\omega$ on the unit sphere with a bounded function $a$ such that Assumption 1 holds, then $\operatorname{Var}N(R)\le CR^{m+1}$.

### Claim ledger

| # | Claim | Where | Tag |
|---|---|---|---|
| 1 | Lemma 2.1 (local count and distance to singular functions), Lemma 2.3 ($B_L=o(L^m)$), Theorem 6(a) | §2 | [proved], with [NS16, Theorem 3], respectively Theorem 1 of [I] |
| 2 | Theorem 6(b) | §3 | [proved] |
| 3 | Theorem 6(c) | §4 | [proved] |
| 4 | Theorem 7 | §5 | [proved] from Theorem 1 of [I] |
| 5 | Lemma 6.1 (stability of patterns), Lemma 6.2 (existence of patterns) | §6 | [proved] |
| 6 | Theorem 8 | §7 | [proved]; uses Lemmas 6.1, 6.2 of [NL5] and Lemma 3.2 of [NL7] (verified files, statements on Hilbert spaces) |
| 7 | Corollary 9 | §8 | [proved] from Hörmander's theorem |
| 8 | Corollaries 10, 11 | §9 | [proved] |
| 9 | Theorem 12 | §10 | [proved] from the covariance formula of [BMM25, Theorem 2 and Proposition 2] |

Verified files used: [I] is under review together with this file; [NL5] = `targets/nodal-variance-lower/constructor_A5.md`, [NL7] = `targets/nodal-variance-lower/constructor_A7.md`, [BU] = `targets/bandlimited-variance-upper/constructor_A.md`.

---

## 1. Conventions

As in [I, Section 1]: $C,c>0$ depend on $X,A,a$ and on the indicated quantities; $L\ge L_0$; the isotopy principle; Bulinskaya's lemma; the Kac–Rice formula with marks. $B_r$ is a ball about $0$ in $\mathbb R^m$. A singular zero is a common zero of a function and its gradient. $V_L(\{q:d_L(p,q)\le\varrho\})\le C\varrho^m$.

---

## 2. Tame ensembles: proof of Theorem 6(a)

**Lemma 2.1.** Let $k\ge2$, $f$ a $C^k$ section on $X$ without singular zeros, $L\ge L_0$, and for $p\in X$ let $F_p$ be its local field at $p$ in the scale $1/L$. Let $M_p=\|F_p\|_{C^k(\bar B_3)}$ and $\beta_p=\min_{\bar B_3}\max(|F_p|,|\nabla F_p|)>0$. The number of the components of $Z(f)$ that meet $E_p(\bar B_1)$ is at most $C(k)(1+M_p/\beta_p)^{m/(k-1)}$.

*Proof.* Write $g=F_p$, $M=M_p$, $\beta=\beta_p$. Cover $\bar B_1$ by at most $C\eta^{-m}$ cubes $Q$ of side $\eta\le\frac1{10m}$. Let $P$ be the Taylor polynomial of $g$ of degree $k-1$ at the centre of $Q$, and let $\lambda Q$ be the concentric cube of side $\lambda\eta$. On $3Q$ we have $|g-P|\le C_1M\eta^k$, $|\nabla(g-P)|\le C_1M\eta^{k-1}$. Choose $\eta=\min(\frac1{10m},(c_1\beta/M)^{1/(k-1)})$ with $c_1C_1\le\frac1{200}$, so that $|g-P|\le\frac{\eta\beta}{200}$ and $|\nabla(g-P)|\le\frac\beta{200}$ on $3Q$. Let $g_\theta=(1-\theta)g+\theta P$. If $y\in3Q$ and $g_\theta(y)=0$, then $|g(y)|<\beta$, so $|\nabla g(y)|\ge\beta$ and $|\nabla g_\theta(y)|\ge\frac\beta2$. Hence the flow of the vector field $-\partial_\theta g_\theta\,\nabla g_\theta/|\nabla g_\theta|^2$ on $\{(\theta,y):g_\theta(y)=0\}$ moves the points of $Z(g)\cap2Q$ to points of $Z(P)$, with a displacement of at most $\frac\eta{100}$, and the inverse flow moves $Z(P)\cap2Q$ to $Z(g)\cap3Q$ in the same way. Let $x_1,\dots,x_n\in Z(g)\cap Q$ belong to different components of $Z(f)$, and let $y_i\in Z(P)$ be their images. If $y_i$ and $y_l$ were in the same component of $Z(P)\cap2Q$, the inverse flow would give a connected subset of $Z(g)\cap3Q$ that contains $x_i$ and $x_l$. So $n$ is at most the number of the components of $\{y\in2Q:P(y)=0\}$, which is at most $C(k,m)$ (Milnor, Thom). The sum over the cubes is $C\eta^{-m}$. $\square$

**Lemma 2.2.** Let $(f_L)$ satisfy $(\mathrm S1)_{k+1}$, $k\ge2$, and $(\mathrm S2)_1$. Then $\mathbb E N(f_L)^q\le C(q,k)L^{mq}$ for $1\le q<\frac{k-1}m$.

*Proof.* Let $\{p_i\}$ be a maximal set of points with mutual $d_L$-distances $\ge1$; there are at most $CL^m$ of them, and the sets $E_{p_i}(\bar B_1)$ cover $X$. Every component of $Z(f_L)$ meets one of them. So by Lemma 2.1 and Minkowski's inequality it is enough that $\mathbb E(M_p/\beta_p)^\tau\le C(\tau)$ for $\tau<1$. By $(\mathrm S1)_{k+1}$, Kolmogorov's criterion and Fernique's theorem $\mathbb P(M_p>t)\le Ce^{-ct^2}$. Let $0<b<1$ and $\epsilon>0$. If $\beta_p\le b$ and $M_p\le b^{-\epsilon}$, there is a point $y$ of the grid of mesh $cb^{1+\epsilon}$ in $\bar B_3$ with $|F_{L,p}(y)|,|\nabla F_{L,p}(y)|\le2b$. For each $y$ this has a probability of at most $Cb^{m+1}$ by $(\mathrm S2)_1$. So $\mathbb P(\beta_p\le b)\le Cb^{-(1+\epsilon)m}b^{m+1}+Ce^{-cb^{-2\epsilon}}\le C_\epsilon b^{1-\epsilon m}$. Hölder's inequality gives the claim. $\square$

**Proof of Theorem 6(a).** Let $k=2m+2$. Then $\frac{k-1}m>2$, and Lemma 2.2 bounds $L^{-m}N(f_L)$ in $L^{2+\eta}$. By [NS16, Theorem 3] with $\varphi\equiv1$, $L^{-m}N(f_L)\to n_\infty(X)$ in $L^1$, hence in $L^2$. (A normalised ensemble with the lower bound for the covariance matrices of $L^{-1}\nabla f_L$ satisfies $(\mathrm S2)_1$, because $f_L(x)$ and $\nabla f_L(x)$ are independent.) The second statement is Theorem 1 of [I] together with Lemma 2.3; note that $\lfloor m/2\rfloor+2\ge3$. $\square$

**Lemma 2.3.** Let $(f_L)$ be a tame ensemble that satisfies $(\mathrm S1)_{k_0+1}$ with $k_0=\lfloor m/2\rfloor+1$. Then $B_L=o(L^m)$.

*Proof.* Let $\mathcal U_L(p)$ be the vector of all derivatives of order $\le k_0$ of $F_{L,p}$ at $0$, $\mathcal J_L(p,q)=\mathbb E\,\mathcal U_L(p)\mathcal U_L(q)^T$ and $\kappa_L=\iint_{X\times X}|\mathcal J_L|^2dVdV$.

*Step 1: $B_L\le CL^m\kappa_L^{1/2}$.* Let $h=\mathbb E[\zeta f_L]\in\mathcal H_L$, $\|h\|=(\mathbb E\zeta^2)^{1/2}$, and let $\mathcal Uh(q)=\mathbb E[\zeta\,\mathcal U_L(q)]$ be the vector of its scaled derivatives of order $\le k_0$. As $k_0>\frac m2$, Sobolev's inequality gives $\sup_{d_L(p,q)\le1}|h(q)|^2\le C\int_{d_L(p,q)\le2}|\mathcal Uh|^2dV_L$. Sum over a separated set: $\sum_p\sup|h|^2\le C\int_X|\mathcal Uh|^2dV_L$. The square of the norm of the operator $\zeta\mapsto\mathcal Uh$ from the Gaussian space to $L^2(X,dV_L)$ is the norm of the integral operator with the kernel $\mathcal J_L$ on $L^2(X,dV_L)$. It is at most the Hilbert–Schmidt norm $(\iint|\mathcal J_L|^2dV_LdV_L)^{1/2}=L^m\kappa_L^{1/2}$.

*Step 2: $\kappa_L\to0$.* Let $R\ge1$ and let $X=\bigsqcup_aQ_a$ be a partition into sets of $d_L$-diameter $\le R$ with $V_L(Q_a)\ge cR^m$. The operator with the kernel $\mathcal J_L$ is positive; for its blocks $\mathcal J_{ab}$ we have $\|\mathcal J_{ab}\|_{HS}^2\le\|\mathcal J_{aa}\|_{HS}\|\mathcal J_{bb}\|_{HS}$. (If $\mathcal J_{ab}=S_a^*S_b$, then $\|S_a^*S_b\|_{HS}^2=\operatorname{tr}(S_aS_a^*S_bS_b^*)$.) So $\kappa_L=L^{-2m}\sum_{a,b}\|\mathcal J_{ab}\|_{HS}^2\le\big(L^{-m}\sum_a\|\mathcal J_{aa}\|_{HS}\big)^2$. By the Cauchy–Schwarz inequality, with $n_a=V_L(Q_a)$,
$$L^{-m}\sum_a\|\mathcal J_{aa}\|_{HS}\le\Big(L^{-m}\sum_an_a\Big)^{1/2}\Big(L^{-m}\sum_an_a^{-1}\iint_{Q_a\times Q_a}|\mathcal J_L|^2dV_LdV_L\Big)^{1/2}\le C\Big(\int_XR^{-m}\int_{d_L(p,q)\le R}|\mathcal J_L(p,q)|^2dV_L(q)\,dV(p)\Big)^{1/2}.$$
As $L\to\infty$ with $R$ fixed, the right side tends to $C\big(\int_XR^{-m}\int_{|u|\le R}|\mathcal J_p(u)|^2du\,dV(p)\big)^{1/2}$, where the entries of $\mathcal J_p(u)$ are $\pm\partial^\alpha k_p(u)$, $|\alpha|\le2k_0$ (the $C^{k_0+1,k_0+1}$ bound and the theorem of Arzelà and Ascoli give the convergence of the derivatives of order $\le k_0$ in each variable). By Wiener's theorem for the finite measures $\xi^\alpha\rho_p$, $|\alpha|\le2k_0$, which have no atoms, the inner mean tends to $0$ as $R\to\infty$; use dominated convergence. $\square$

---

## 3. No better bound: proof of Theorem 6(b)

Let $\chi\in C_c^\infty(\mathbb R)$ be even, $\chi(0)\ne0$, and let $g_L$ be the normalised Gaussian trigonometric polynomial on $\mathbb T^m=\mathbb R^m/2\pi\mathbb Z^m$ with the covariance $K_L^g(x)=Z_L^{-1}\sum_{k\in\mathbb Z^m}\chi(|k|/L)^2\cos(k\cdot x)$, $K_L^g(0)=1$. As $L\to\infty$, $K_L^g(u/L)\to k_G(u)$ with all derivatives, uniformly on compact sets, where $k_G$ is the covariance of the stationary field $G$ with the normalised spectral density proportional to $\chi(|\xi|)^2$ (Riemann sums). For $s\in(0,\frac12]$ let $\xi,\eta\sim\mathcal N(0,1)$ be independent, independent of $g_L$, and
$$f_{L,s}(x)=\sqrt{1-s}\,g_L(x)+\sqrt s\,\big(\xi\cos(Lx_1)+\eta\sin(Lx_1)\big).$$

**Proposition 3.1.** For every $s\in(0,\frac12]$ there are $c(s)>0$, $L(s)$ with $\operatorname{Var}N(f_{L,s})\ge c(s)L^{2m}$ for $L\ge L(s)$.

*Proof.* Let $T=(\xi^2+\eta^2)^{1/2}$. Given $\xi,\eta$ the field is $\sqrt{1-s}\,g_L+\sqrt s\,T\cos(Lx_1-\phi)$. As $g_L$ is stationary, translation in $x_1$ shows that the conditional mean of $N(f_{L,s})$ depends only on $T$; call it $e_L(T)$. It is enough to find $c_1>0$ and $t_1,t_2>0$ (depending on $s$) such that for large $L$: (i) $e_L(T)\ge c_1L^m$ for $T\le t_1$; (ii) $e_L(T)\le\frac12c_1L^m$ for $T\in[t_2,2t_2]$. For then $\operatorname{Var}N(f_{L,s})\ge\operatorname{Var}e_L(T)\ge\mathbb P(T\le t_1)\mathbb P(t_2\le T\le2t_2)(\tfrac12c_1L^m)^2$.

(i) The support of the spectral measure of $G$ has interior points; so its Cameron–Martin space is dense in $C(\bar B_1)$, and $p_0=\mathbb P(G<-2\text{ at }0,\ G>2\text{ on }\partial B_1)>0$. Take $t_1$ with $\sqrt s\,t_1\le\sqrt{1-s}$. For large $L$ and every $x\in\mathbb T^m$ the event $\{g_L(x)<-1,\ g_L>1\text{ on the sphere of radius }1/L\text{ about }x\}$ has a probability of at least $p_0/2$, and on this event $f_{L,s}$ has a nodal component inside the ball if $T\le t_1$. Take $cL^m$ disjoint balls.

(ii) Let $\varrho_1\ge1$ and divide $\mathbb T^m$ into cubes of side between $\varrho_1/L$ and $2\varrho_1/L$. *Components that meet the boundary of a cube $Q$.* Their number is at most the number of the components of $\{f_{L,s}\ne0\}\cap\partial Q$ plus $1$ (if $m\ge3$, use that $\partial Q$ is a sphere of dimension $m-1\ge2$, so that $b_0(Z)\le b_0(\partial Q\setminus Z)-1$ for the regular set $Z=Z(f)\cap\partial Q$; if $m=2$ count the zeros on the closed curve $\partial Q$). Each component of $\{f_{L,s}\ne0\}\cap\partial Q$ contains a vertex of $Q$ or a critical point of the restriction of $f_{L,s}$ to an open face of dimension $\ge1$. For a face of dimension $l$ with the directions $J\subset\{1,\dots,m\}$, the mean number of these critical points is, by the Kac–Rice formula in the variable $u=Lx$, at most $C_s\varrho_1^l$ if $1\notin J$, because then the plane wave is constant on the face; if $1\in J$, only the entry $\partial_1^2$ of the Hessian and the mean of $\partial_1$ involve $T$, and we get at most
$$C_s\int(1+T|\cos\theta|)\,e^{-c_sT^2\sin^2\theta}\,du,\qquad\theta=u_1-\phi,$$
which is at most $C_s\varrho_1^l$ uniformly in $T\ge0$. So the mean number of the components that meet the boundary of some cube is at most $C_s(L/\varrho_1)^m\varrho_1^{m-1}=C_sL^m/\varrho_1$, uniformly in $T$. *Components inside a cube.* On such a component $\mathcal C$ the coordinate $x_2$ has a maximum. At this point $f=0$ and $\partial_jf=0$ for all $j\ne2$. These are $m$ equations. The density at $0$ of the Gaussian vector $(f,L^{-1}\partial_jf)_{j\ne2}$ at a point is at most $C_s\exp(-c_sT^2(\cos^2\theta+\sin^2\theta))=C_se^{-c_sT^2}$, because the mean values of $f$ and $L^{-1}\partial_1f$ are $\sqrt sT\cos\theta$ and $-\sqrt sT\sin\theta$. By the Kac–Rice formula the mean number of these points is at most $C_s(1+T)^me^{-c_sT^2}L^m$. Choose first $\varrho_1$ and then $t_2$ large. $\square$

**Proof of Theorem 6(b).** For $k\ge2$ choose $L_2<L_3<\dots$ with $L_k\ge L(\frac1k)$ and $\varepsilon(L)\le c(\frac1k)$ for $L\ge L_k$, and put $f_L=f_{L,1/k}$ for $L_k\le L<L_{k+1}$. Then $\operatorname{Var}N(f_L)\ge\varepsilon(L)L^{2m}$ for $L\ge L_2$. The covariance of $f_L$ is $(1-s_L)K_L^g(x)+s_L\cos(Lx_1)$ with $s_L\to0$. So $f_L$ is normalised, the kernels are bounded in $C^{k,k}$ in the scale $1/L$ for every $k$, the covariance matrices of $L^{-1}\nabla f_L$ are bounded below, and at every point the scaled kernels converge to $k_G$, whose spectral measure has a density. So $(f_L)$ is tame, and $n_\infty(\mathbb T^m)=(2\pi)^m\nu(G)>0$ by (i) with $T=0$. $\square$

*Remark.* Here $B_L\asymp1+s_LL^m$, and all hypotheses of Theorem 1 of [I] hold. So without a rate for $B_L/L^m$ there is no rate for $L^{-2m}\operatorname{Var}N(f_L)$.

---

## 4. Infinite variance: proof of Theorem 6(c)

Let $m\ge4$, $x_0\in X$, $\sigma_j=2^{-j}\sigma_0$, and let $B_j=B(x_j,r_j)$, $j\ge1$, be disjoint balls in $B_{1/2}\subset\mathbb R^m$ with $x_j\to0$, $r_j\le\frac18$. Let $\psi\in C_c^\infty(B_1)$, $0\le\psi\le1$, $\psi=1$ on $B_{1/2}$, let $\delta_j\in(0,r_j^2)$ be small numbers, fixed below, and
$$h(v)=\sum_j\zeta_j\,\sigma_j\delta_j^2\,\psi\big(\tfrac{v-x_j}{r_j}\big)\prod_{i=1}^m\cos\tfrac{v_i-x_{j,i}}{\delta_j},\qquad\ell(v)=a_0+a\cdot v,$$
with independent standard normal variables $\zeta_j$, $a_0$, $a_1,\dots,a_m$. The derivatives of order $\le2$ of the $j$-th term are bounded by $C\sigma_j|\zeta_j|$; since the terms have disjoint supports and $\sigma_j\to0$, the covariance of $h$ belongs to $C^{2,2}$, with norm at most $C\sigma_0^2$. Let $g_L$ be a fixed normalised tame $C^\infty$ ensemble on $X$, independent of the variables above, for instance the ensemble of [I, Corollary 5], normalised. Let $\chi_1,\chi_2\in C^\infty(\mathbb R^m)$ with $\chi_1^2+\chi_2^2=1$, $\chi_1=1$ on $B_1$, $\operatorname{supp}\chi_1\subset B_2$, and in the coordinates $v$ with $x=E_{x_0}(v)$
$$\tilde f_L=\chi_1(v)\frac{\ell(v)+h(v)}{(\operatorname{Var}(\ell(v)+h(v)))^{1/2}}+\chi_2(v)\,g_L$$
($\tilde f_L=g_L$ outside $E_{x_0}(B_2)$).

*$\tilde f_L$ is a tame ensemble.* It is normalised. Its kernel is bounded in $C^{2,2}$ in the scale $1/L$. If $f=\chi_1f_1+\chi_2f_2$ with independent normalised fields and $\chi_1^2+\chi_2^2=1$, then $\operatorname{Var}\partial_ef=\chi_1^2\operatorname{Var}\partial_ef_1+\chi_2^2\operatorname{Var}\partial_ef_2+(\partial_e\chi_1)^2+(\partial_e\chi_2)^2$. For $h=0$ the covariance matrix of $\nabla(\ell/(1+|v|^2)^{1/2})$ is the matrix of the first fundamental form of the immersion $v\mapsto(1,v)(1+|v|^2)^{-1/2}$ into the unit sphere, so it is bounded below on $B_2$; the same is true with $h$ if $\sigma_0$ is small. For every $x\ne x_0$ the scaled kernels at $x$ are those of $g_L$ for large $L$, up to the change of $g_L$ near $x_0$, which has the distance $\ge cL$ in the scaled coordinates; so they have the same translation invariant limits as those of $g_L$, without atoms.

*The second moment.* The zero set in $E_{x_0}(B_1)$ is that of $\ell+h$. Fix $j$ and write $\sigma,\delta,r,\zeta$ for $\sigma_j,\delta_j,r_j,\zeta_j$. Let $A_j$ be the event that $1\le\zeta\le2$, $\frac{c_1}2\sigma\delta\le|a|\le c_1\sigma\delta$ and $|\ell(x_j)|\le\frac18|a|r$. Its probability is at least $c(\sigma\delta)^m\cdot\sigma\delta r$. For $k\in\mathbb Z^m$ with $k_1+\dots+k_m$ even let $Q_k$ be the cube with centre $v_k=x_j+\pi\delta k$ and side $\pi\delta$. If $Q_k\subset B(x_j,r/2)$, then $h=\zeta\sigma\delta^2\prod_i\cos$ is $0$ on $\partial Q_k$ and $\zeta\sigma\delta^2$ at $v_k$. If moreover $-\frac12\sigma\delta^2\le\ell(v_k)\le-\frac14\sigma\delta^2$, then $\ell+h>0$ at $v_k$, and $\ell+h=\ell\le-\frac14\sigma\delta^2+C|a|\delta<0$ on $\partial Q_k$ if $c_1$ is small; so there is a component of the zero set inside $Q_k$. On $A_j$ the slab $\{-\frac12\sigma\delta^2\le\ell\le-\frac14\sigma\delta^2\}$ has the thickness $\frac{\sigma\delta^2}{4|a|}\ge\frac\delta{4c_1}$, which is a large multiple of $\delta$ if $c_1$ is small, and it meets $B(x_j,\frac r4)$; so it contains at least $c(r/\delta)^{m-1}$ of the points $v_k$. Hence
$$\mathbb EN(\tilde f_L)^2\ge\mathbb P(A_j)\,c\,(r/\delta)^{2(m-1)}\ge c\,\sigma_j^{m+1}r_j^{2m-1}\delta_j^{3-m}.$$
As $m\ge4$, we can choose $\delta_j$ so small that the right side is at least $j$. So $\mathbb EN(\tilde f_L)^2=\infty$, for every $L$, while $\mathbb EN(\tilde f_L)<\infty$ (critical points and the Kac–Rice formula). $\square$

*Remark.* The same example shows that under the $C^{2,2}$ control the moments of order $q>\frac{m+1}{m-1}$ need not be finite, in accordance with the remark after [NS16, Theorem 2]. Under $(\mathrm S1)_3$ and the non-degeneracy condition $(\mathrm S2)$ for the second derivatives Theorem 1 of [I] gives $\operatorname{Var}N(f_L)\le CB_LL^m\le C'L^{2m}$ (for the last step note that $|h|^2\le A^2\|h\|^2$ for $h\in\mathcal H_L$ and that a separated set has at most $CL^m$ elements). Without $(\mathrm S2)$ we do not know which smoothness between $C^{2,2}$ and $C^{2m+3,2m+3}$ is needed.

---

## 5. Proof of Theorem 7

(a) Let $K_L^*(p,q)=\sup\{|K_L(p',q')|:d_L(p,p')\le2,\ d_L(q,q')\le2\}\le C(1+d_L(p,q))^{-\beta}$. By the proof of [I, Lemma 4.3(c)] (Schur's test for the matrix $(K_L(q_p,q_{p'}))$)
$$B_L\le C\sup_p\int_XK_L^*(p,q)\,dV_L(q)\le C\int_0^{CL}(1+\varrho)^{-\beta}\varrho^{m-1}d\varrho .$$
This is at most $CL^{m-\beta}$, $C\log(2L)$, $C$ in the three cases. Use Theorem 1 of [I].

(b) By [I, Lemma 12.1] with $V_0=0$ and $\mathsf d=D_T$ (orthogonality of the $\varphi_j$ and elliptic regularity) the Bessel constant of $D_T^{-1/2}f_T$ is at most $CT^m/D_T$. Use Theorem 1 of [I]. $\square$

---

## 6. Patterns

We use the notions of [I, Section 5]: for an $R$-regular $g$ the numbers $a_R^\pm(g)$, $b_R^\pm(g)$ of the components of $Z(g\pm\varepsilon p)\cap\bar B_R$ that pass near $0$ and do not meet, respectively meet, $\partial B_R$; $\mathsf{Good}_R=\{b_R^\pm\le1\}$; $\mathsf j_R=a_R^+-a_R^-$ on $\mathsf{Good}_R$. These are locally constant in the $C^2$ topology. By [I, Lemma 5.4] $\mathsf j_R$ is the change of the global number of components.

**Lemma 6.1.** Let $\mathsf u$ be a pattern with the radius $R_0$ and $j_0=\mathsf j_{R_0}(\mathsf u)$. There are $\epsilon_0,c_3,c>0$, $C$ and $r_2\in(0,\frac18)$ such that every $v\in C^3(\bar B_{R_0})$ with $\|v-\mathsf u\|_{C^3}\le2\epsilon_0$ has the following properties. (i) $v$ has exactly one critical point $y_v$ with $|y_v|\le R_0-r_2$ and $|v(y_v)|\le c_3$, and $|y_v|\le\frac12r_2$. (ii) On $\bar B_{r_2}$: $|\nabla^2v|\le C$, $|\det\nabla^2v|\ge c$ and $|\nabla v(y)-\nabla v(0)|\ge c|y|$. (iii) If $v(y_v)=0$, then $v(y_v+\cdot)$ is $R$-regular for $R=R_0-r_2$, belongs to $\mathsf{Good}_R$, and $\mathsf j_R(v(y_v+\cdot))=j_0$.

*Proof.* As $D^2\mathsf u(0)$ is invertible, (ii) holds for small $r_2$ and $\epsilon_0$, and $\nabla v$ is injective on $\bar B_{r_2}$ with one zero $y_v$, $|y_v|\le C\epsilon_0$. On $\{\frac12r_2\le|y|\le R_0\}$ $|\mathsf u|+|\nabla\mathsf u|$ is bounded below by a positive number; this gives (i). For small $r_2$ $\mathsf u$ is $R$-regular for all $R\in[R_0-r_2,R_0]$, hence $a_R^\pm(\mathsf u)$, $b_R^\pm(\mathsf u)$ do not depend on $R$ in this interval (isotopy). As $\epsilon_0\to0$, $v(y_v+\cdot)\to\mathsf u$ in $C^2(\bar B_{R_0-r_2})$; so (iii) follows from [I, Lemma 5.1]. $\square$

**Lemma 6.2 (existence).** Let $F$ be a stationary Gaussian field on $\mathbb R^m$, $m\ge2$, with $C^3$ paths and a spectral measure $\rho$ without atoms, such that $(F(0),\nabla F(0),F(x),\nabla F(x))$ is non-degenerate for every $x\ne0$, and $\nu(F)>0$. Let $G$ be $F$ conditioned to have a singular zero at $0$. Then there is $R\ge1$ with $\mathbb P(G\in\mathsf{Good}_R,\ \mathsf j_R(G)\ne0)>0$.

*Proof.* Suppose that $\mathbb P(G\in\mathcal O_R)=0$ for all $R\in\mathbb N$, $\mathcal O_R=\{g\in\mathsf{Good}_R:\mathsf j_R(g)\ne0\}$. Let $N_R(u)$ be the number of the components of $Z(u)$ contained in the open ball $B_R$. Then $\mathbb EN_R(F)\ge\frac34\nu(F)|B_R|$ for large $R$ [NS16, Theorem 1]. Let $\lambda_0\ne0$ be a point of the support of $\rho$, and let $\mathcal H_F$ be the Cameron–Martin space of $F$. The functions $\rho(\beta)^{-1}\int_\beta\cos(\xi\cdot y)d\rho(\xi)$, $\beta=B(\lambda_0,\eta)\cup B(-\lambda_0,\eta)$, belong to $\mathcal H_F$ and tend to $\cos(\lambda_0\cdot y)$ in $C^3$ on compact sets as $\eta\to0$. For $A\ge1$ let $h=h_{A,R}\in\mathcal H_F$ be such a function with $\|h-\cos(\lambda_0\cdot y)\|_{C^3(\bar B_{2R})}\le\epsilon(A,R)$, and $F_t=F+tAh$, $0\le t\le1$.

*(1) $\mathbb EN_R(F_1)\le C(1+A)^me^{-cA^2}|B_R|$ if $\epsilon(A,R)$ is small*, with $C,c$ depending on $F$, $\lambda_0$. Let $e$ be a unit vector orthogonal to $\lambda_0$. On a component contained in $B_R$ the function $e\cdot y$ has a maximum, and there $F_1=0$ and $\partial_wF_1=0$ for all $w\perp e$. The mean values of $F_1$ and $\partial_{\lambda_0}F_1$ at $y$ are, up to an error $\le CA\epsilon$, $A\cos(\lambda_0\cdot y)$ and $-A|\lambda_0|^2\sin(\lambda_0\cdot y)$. So the density at $0$ of this $m$-dimensional vector is at most $Ce^{-cA^2}$, and the claim follows from the Kac–Rice formula.

*(2) The events of the path.* Consider the zeros $(t,x)\in[0,1]\times\bar B_R$ of $(F_t,\nabla F_t)(x)$ (interior events) and of $F_t|_{\partial B_R}$ and its tangential gradient (boundary events). Almost surely they are non-degenerate, finite in number, and at most one of them occurs at any time (Bulinskaya's lemma and the non-degeneracy of the 1-jets of $F$ at two points). The mean number of the boundary events is at most $C(1+A)^CR^{m-1}$. For an interior event $(t,x)$ the conditional law of $F_t(x+\cdot)$, given $(F_t,\nabla F_t)(x)=0$, is the law of $G+tAh_x$ with $h_x=h(x+\cdot)-c_F\cdot(h,\nabla h)(x)$ (regression). $h_x$ is the image of $h(x+\cdot)\in\mathcal H_F$ under the projection that maps $F$ to $G$; so it belongs to the Cameron–Martin space of $G$, and the law of $G+tAh_x$ is equivalent to that of $G$. By Bulinskaya's lemma $G$ has almost surely no singular zero in $\bar B_{2R}\setminus\{0\}$ and on $\partial B_{2R}$, and $D^2F_t(x)$ is invertible at a non-degenerate event. So by the Kac–Rice formula with marks, almost surely for every interior event the function $F_t(x+\cdot)$ is $2R$-regular and does not belong to $\mathcal O_{2R}$.

*(3) Interior events do not change $N_R$.* Let $(t,x)$ be an interior event, $|x|<R$, and let $Z_+$, $Z_-$ be the zero sets for times slightly after and before $t$ (or in the opposite order). Let $\alpha^\pm$, $\beta^\pm$ be the numbers of the components of $Z_\pm\cap\bar B_R$ that meet a small ball $\bar B(x,r)$ and do not meet, respectively meet, $\partial B_R$. $N_R$ changes by $\alpha^+-\alpha^-$. *Case 1: $\beta^+\le1$ and $\beta^-\le1$.* The argument of [I, Lemma 5.3(b)] for the nested domains $\bar B_R\subset\bar B(x,2R)$ shows that $F_t(x+\cdot)\in\mathsf{Good}_{2R}$ and $\mathsf j_{2R}(F_t(x+\cdot))=\pm(\alpha^+-\alpha^-)$. By (2) this is $0$. *Case 2: $\beta^+=2$ (or $\beta^-=2$).* $Z_+\cap\bar B(x,r)$ has at most two components; so it has two, $P_1$ and $P_2$, they lie in different components $C_1,C_2$ of $Z_+\cap\bar B_R$, both of which meet $\partial B_R$, and $\alpha^+=0$. If $m\ge3$, then by the Morse lemma $Z_-\cap\bar B(x,r)$ is connected; its component in $\bar B_R$ contains all parts of $Z_\pm\cap(\bar B_R\setminus B(x,r))$ that join $\partial B(x,r)$ to $\partial B_R$ (they are the same up to isotopy), so it meets $\partial B_R$, and $\alpha^-=0$. If $m=2$, $C_1$ and $C_2$ are arcs with both ends on $\partial B_R$; so all four ends of $Z_\pm\cap\partial B(x,r)$ are connected with $\partial B_R$ outside $B(x,r)$, and again $\alpha^-=0$. So $N_R$ does not change.

*Conclusion.* A boundary event changes $N_R$ by at most $1$. So $|\mathbb EN_R(F_1)-\mathbb EN_R(F)|\le C(1+A)^CR^{m-1}$. Choose $A$ with $C(1+A)^me^{-cA^2}\le\frac14\nu(F)$ and let $R\to\infty$: this contradicts (1) and $\mathbb EN_R(F)\ge\frac34\nu(F)|B_R|$. $\square$

---

## 7. Proof of Theorem 8

### 7.1 Preparations
Let $f_L$ and $\mathsf u$ be as in (a); let $\pi:\tilde X\to X$ be a covering with $n_0$ sheets, and $N=N_\pi$ ($n_0=1$ gives the number of components of $Z(f_L)$). We may assume $\operatorname{Var}N(f_L)<\infty$.

$C,c$ do not depend on $L$ and on the number $c_1$ below. Let $\epsilon_0,c_3,r_2$ be as in Lemma 6.1, $\epsilon_1\le\frac12\epsilon_0$ and $r_1\le\min(r_2,\frac18)$; they are fixed in Step 3. Let
$$\mathcal Q=L^{-m}\iint K_L^2\,dV_LdV_L=L^m\kappa_L^0,\qquad\delta=\frac{c_1c_0}{\mathcal Q},\quad0<c_1\le1,\qquad\alpha=\sqrt{1-\delta^2},\qquad\tau=(\delta L^m)^{-1/2},$$
where $c_0$ is a constant with $\mathcal Q\ge c_0$ (exists since $K_L\ge\frac12$ near the diagonal). So $\delta\le c_1$, $\delta L^m=c_1c_0/\kappa_L^0\to\infty$ and $\tau\to0$. Let $f_1,f_2$ be independent copies of $f_L$; $\alpha f_1+\delta f_2$ has the law of $f_L$. Local fields of $f_i$ are denoted $F_{i,p}$.

*Marked points.* $p\in X_L$ is marked if $\nabla F_{1,p}(0)=0$, $\frac\delta2\le\alpha|F_{1,p}(0)|\le\delta$ and $\|\varsigma F_{1,p}-\mathsf u\|_{C^3(\bar B_{R_0})}<2\epsilon_1$ for some $\varsigma\in\{\pm1\}$ and some choice of $I_p$; fix one such choice $\varsigma_p$. Let $I$ be the set of the marked points, $k=\#I$. By Lemma 6.1(i) a marked point $p$ is the only critical point of $f_1$ with a value of modulus $\le c_3$ in $E_p(B_{R_0-r_2})$; so $d_L(p,q)\ge\frac12$ for different $p,q\in I$ (if $\delta\le\frac12c_3$). For $p\in I$ let
$$\theta_p=-\alpha F_{1,p}(0)/\delta,\quad\tfrac12\le|\theta_p|\le1,\qquad\beta_p=\varsigma_p\operatorname{sgn}j_0,\qquad d_p=\operatorname{sgn}(\beta_p\theta_p).$$
($F_{1,p}(0)$ refers to the frame $e_p$ of the choice.) Let $\mathcal H$ be the reproducing kernel space of $f_L$, $k_p=K_L(p,\cdot)$ (a unit vector, in the frame $e_p$ at $p$), $\Gamma=(\langle k_p,k_q\rangle)_{p,q\in I}$, $\mathcal E=\sum_{p\ne q\in I}K_L(p,q)^2$, and $G$ the operator [NL5, (6.1)] on $\mathcal H$ for $I$ and $(d_p)$. By [NL5, Lemma 6.2] $\|G\|_{op}\le\sqrt3$, $\|G\|_{HS}^2\le3k$, $\mathbb E|(Gf_2)(x)|^2\le6\sum_{q\in I}K_L(q,x)^2$, and by [NL7, Lemma 3.2] for $E_p(x)=(Gf_2)(x)-d_p\langle f_2,k_p\rangle k_p(x)$
$$b_p(x)^2:=\mathbb E|E_p(x)|^2\le12\sum_{q\in I,q\ne p}K_L(q,x)^2+\omega_p,\qquad\sum_{p\in I}\omega_p\le36\,\mathcal E.\tag{7.1}$$
(These are statements on finitely many unit vectors of a Hilbert space.) Let $g_t=(1+t\tau G)f_2$ and $U_t=\alpha f_1+\delta g_t$, $0\le t\le1$. $\mathbb P_1,\mathbb E_1$ denote conditional probability and expectation given $f_1$.

**Lemma 7.1.** There are $c_4>0$, $\delta_1>0$, independent of $c_1$, such that for $\delta\le\delta_1$ and large $L$: $2c_4\delta L^m\le\mathbb Ek\le C\delta L^m$, $\mathbb Ek^2\le C(\delta L^m)^2$, and $\mathbb E\sum_{p\ne q\in I}w(p,q)\le C\delta^2\iint w\,dV_LdV_L$ for every Borel function $w\ge0$; in particular $\mathbb E\mathcal E\le C\delta^2L^m\mathcal Q$.

*Proof.* Apply the Kac–Rice formula to the critical points of $f_1$. The one-point density of $U_L(p)$ is bounded, and by (M2) so is the density of $(U_L(p),U_L(q))$ for $p\in X_L$, $d_L(p,q)\ge\frac12\ge r_1$; at marked points the Hessian is bounded. The values at marked points are confined to a set of length $C\delta$. This gives the upper bounds ($\mathbb Ek^2\le\mathbb Ek+C\delta^2L^{2m}$ and $\delta L^m\ge1$). *Lower bound:* given $U_L(p)=(s,0)$ with $|s|\le2\delta$ the local field is $G_{L,p}+c_{L,p}\cdot(s,0)$ with $\|c_{L,p}\|_{C^3(\bar B_{R_0})}\le C$; so for small $\delta$ and $p\in X_L$ by (M1) $p$ satisfies the last condition for a marked point with conditional probability at least $c_M$. The density of $U_L(p)$ at $(s,0)$ is at least $c$, and $|\det|\ge c$ for the Hessian. Integrate over $p\in X_L$ and $\frac\delta2\le\alpha|s|\le\delta$. $\square$

**Lemma 7.2 (count along the path).** Given $f_1$, almost surely the set of the *events*, the zeros $\mathsf e=(t,x)\in[0,1]\times X$ of $(U_t,\nabla U_t)(x)$, is finite, all events are non-degenerate and have $0<t<1$. There are numbers $j(\mathsf e)$, $|j(\mathsf e)|\le n_0$, with $N(U_1)-N(U_0)=\sum_{\mathsf e}j(\mathsf e)$. If $\mathsf e=(t,x)$, $x\in E_p(B_{r_1})$, and $\|\varsigma U_t\circ E_p-\mathsf u\|_{C^3(\bar B_{R_0})}\le2\epsilon_0$ in some frame at $p$ and for some $\varsigma=\pm1$, then $j(\mathsf e)=n_0\,j_0\operatorname{sgn}(\varsigma\,\partial_tU_t(x))$.

*Proof.* Given $f_1$, $(t,x)\mapsto(U_t,\nabla U_t)(x)$ is a Gaussian field with $C^2$ paths and non-degenerate values (Step 2 below), so the first claim follows from [AW, Proposition 6.5]. At a time $t_*$ with events at $x_1,\dots,x_n$ let $D_i$ be small disjoint balls around them. For $t$ near $t_*$ the zero sets outside the $D_i$ are isotopic to each other (also after lifting to $\tilde X$), and in $D_i$ they are given by the Morse lemma. Pass from $t_*-\varepsilon$ to $t_*+\varepsilon$ by switching the parts in the balls $D_1,\dots,D_n$ one after the other, and let $j$ be the change of the number of components in the corresponding step; switching one Morse ball changes the number by at most $1$ ([BU, Lemma 3.5, Step 4]), and $D_i$ has $n_0$ lifts. In the situation of the last claim $v=\varsigma U_t\circ E_p$ has the properties of Lemma 6.1, and by (i) there is no other event $(t,x')$ with $x'\in E_p(B_{R_0-r_2})$. So by Lemma 6.1(iii) and the proof of [I, Lemma 5.4], which uses only the structure inside this ball and that the outside does not change, the number of components changes by $n_0j_0$ if $v$ increases at the singular zero, and by $-n_0j_0$ if it decreases. $\square$

### 7.2 The proof
**Step 1 (two laws).** By Lemma 7.1 there is $K_0$, independent of $c_1$, with $\mathbb E[k\mathbf 1_{\mathcal A}]\ge c_4\delta L^m$ for $\mathcal A=\{k\le K_0\delta L^m\}$. On $\mathcal A$ $5\tau^2\|G\|_{HS}^2\le15K_0$, and $\tau\|G\|_{op}\le\frac18$ for large $L$. By the Chapman–Robbins inequality [NL5, Lemma 6.1], given $f_1$, for $\mathsf Q=\mathbb E_1[N(U_1)-N(U_0)]$
$$\mathsf Q^2\le e^{15K_0}\operatorname{Var}(N(U_0)|f_1)\qquad\text{on }\mathcal A.\tag{7.2}$$

**Step 2 (Kac–Rice given $f_1$).** The covariance matrix of the scaled 1-jet of $g_t$ at $x$ differs from $\operatorname{Cov}U_L(x)$ by at most $C\tau$. Let $z(x)\in\mathbb R^{m+1}$ be $-\frac\alpha\delta$ times the scaled 1-jet of $f_1$ at $x$. An event $(t,x)$ means that the 1-jet of $g_t$ at $x$ is $z(x)$. The density at $0$ of the 1-jet of $U_t$ at $x$ given $f_1$ satisfies
$$\mathsf p_{t,x}\le C\delta^{-m-1}e^{-c|z(x)|^2}.\tag{7.3}$$
The Jacobian determinant is $\pm\partial_tU_t\det\nabla^2U_t$ (scaled derivatives), $\partial_tU_t=\delta\tau\,Gf_2$. Given $f_1$ and an event at $(t,x)$, a variable $\langle f_2,h\rangle$, $h\in\mathcal H$, has a variance $\le\|h\|^2$ and a mean of modulus $\le C\|h\||z(x)|$.

**Step 3 (events near a marked point).** Let $\mathsf V_p=E_p(B_{r_1})$ for $p\in I$. *If $\epsilon_1$, $r_1$ and then $\delta$ are small enough, then for large $L$*
$$\mathbb E_1\sum_{\mathsf e:x\in\mathsf V_p}j(\mathsf e)\ge c_5\tau-C\tau\int_{\mathsf V_p}\delta^{-m}e^{-cd_L(x,p)^2/\delta^2}b_p(x)\,dV_L(x),\qquad c_5>0.\tag{7.4}$$
Call an event with $x\in\mathsf V_p$ *good* if $\|\delta g_t\circ E_p\|_{C^3(\bar B_{R_0})}\le\frac12\epsilon_0$. Then $\varsigma_pU_t\circ E_p$ has $C^3$-distance at most $2\epsilon_1+C\delta^2+\frac12\epsilon_0\le2\epsilon_0$ from $\mathsf u$, so $j(\mathsf e)=n_0j_0\operatorname{sgn}(\varsigma_p\partial_tU_t(x))=n_0|j_0|j'(\mathsf e)$ with $j'(\mathsf e)=\beta_p\operatorname{sgn}\partial_tU_t(x)$. Hence $\mathbb E_1\sum j\ge n_0|j_0|\,\mathbb E_1\sum j'-C\,\mathbb E_1\#\{\text{events in }\mathsf V_p\text{ that are not good}\}$.
Let $x=E_p(\delta w)$, $|w|\le r_1/\delta$. By Lemma 6.1(ii) and $\nabla F_{1,p}(0)=0$: $z(x)=(\theta_p+O(\delta|w|^2),O(|w|))$ and $c|w|\le|z(x)|\le C(1+|w|)$.
*The sum of $j'$.* By the Kac–Rice formula with signs
$$\mathbb E_1\sum j'=\int_0^1\!\!\int_{\mathsf V_p}\delta\tau\,\mathbb E_1\big[\beta_p(Gf_2)(x)|\det\nabla^2U_t(x)|\,\big|\,\text{event at }(t,x)\big]\mathsf p_{t,x}\,dV_L(x)\,dt,\quad\beta_p(Gf_2)(x)=\operatorname{sgn}(\theta_p)\langle f_2,k_p\rangle k_p(x)+\beta_pE_p(x).$$
Under the condition $g_t(x)=\theta_p+O(\delta|w|^2)$, and $\langle f_2,k_p\rangle-g_t(x)=\langle f_2,h\rangle$ with $\|h\|\le C(\delta|w|+\tau)$; so $\langle f_2,k_p\rangle=\theta_p+\zeta$, where $\zeta$ has a conditional second moment $\le C(\delta+\tau)^2(1+|w|)^4$. On $\mathsf V_p$ the Hessian of $f_1$ is bounded and its determinant is bounded below in modulus; so the conditional moments of $\det\nabla^2U_t(x)$ are at most $C(1+|w|)^C$, and for $|w|\le1$ and small $\delta$ the conditional mean of its modulus is at least $c$. For small $r_1$, $k_p(x)\ge\frac12$ on $\mathsf V_p$. As $\operatorname{sgn}(\theta_p)\theta_p\ge\frac12$, the first term contributes to the integrand at least $\delta\tau\mathsf p_{t,x}(c\mathbf 1\{|w|\le1\}-C(\delta+\tau)(1+|w|)^C)$. By (7.3) $\delta\,\mathsf p_{t,x}dV_L(x)\le Ce^{-c|w|^2}dw$, and it is $\ge c\,dw$ for $|w|\le1$. So the first term contributes at least $c\tau-C(\delta+\tau)\tau$. The second term contributes at most $C\tau\int_{\mathsf V_p}\delta^{-m}b_p(x)(1+|w|)^Ce^{-c|w|^2}dV_L(x)$, as the conditional second moment of $E_p(x)$ is at most $Cb_p(x)^2(1+|w|)^2$.
*Events that are not good.* Given $f_1$ and the event at $(t,x)$, the field $g_t\circ E_p$ on $\bar B_{R_0}$ is Gaussian; the $C^3$ norm of its mean is at most $C(1+|w|)$, and $\delta C(1+|w|)\le C(\delta+r_1)\le\frac14\epsilon_0$ for small $r_1,\delta$; the centred part has a bounded mean $C^3$ norm and bounded variances of its derivatives of order $\le3$, by $(\mathrm S1)_4$ and $\|G\|_{op}\le\sqrt3$. By the Borell–TIS inequality the conditional probability of $\|\delta g_t\circ E_p\|_{C^3}>\frac12\epsilon_0$ is at most $Ce^{-c/\delta^2}$. With $\mathbb E_1(Gf_2)(x)^2\le3$ and the Cauchy–Schwarz inequality, the mean number of these events is at most $C\tau e^{-c/\delta^2}\le C\tau\delta$. This proves (7.4). Here $\epsilon_1$, $r_1$ are fixed; they depend only on $X,A,a,\mathsf u$.

**Step 4 (sum over the marked points).** The integral in (7.4) is at most $C(\int_{\mathsf V_p}\delta^{-m}e^{-cd_L(x,p)^2/\delta^2}b_p^2dV_L)^{1/2}$. Let $\Sigma=\sum_{p\in I}\mathbb E_1\sum_{x\in\mathsf V_p}j(\mathsf e)$ and $w(p,q)=\int_X\delta^{-m}e^{-cd_L(x,p)^2/\delta^2}K_L(q,x)^2dV_L(x)$, so $\iint w\,dV_LdV_L\le C\iint K_L^2dV_LdV_L=CL^m\mathcal Q$. By (7.1), the Cauchy–Schwarz inequality and Lemma 7.1
$$\Sigma\ge c_5\tau k-C\tau k^{1/2}\Big(\sum_{p\ne q\in I}w(p,q)+\mathcal E\Big)^{1/2},\qquad\mathbb E[\Sigma\mathbf 1_{\mathcal A}]\ge c_4c_5(\delta L^m)^{1/2}-C\tau(\delta L^m)^{1/2}(\delta^2L^m\mathcal Q)^{1/2}=c_4c_5(\delta L^m)^{1/2}-C\delta(L^m\mathcal Q)^{1/2}.$$

**Step 5 (all other events).** Let $X^*=X\setminus\bigcup_{p\in I}\mathsf V_p$, $\mathcal N_1$ the number of the events with $x\in X^*$, and $b(x)^2=6\sum_{q\in I}K_L(q,x)^2$. By Step 2 and the Cauchy–Schwarz inequality
$$\mathbb E_1\mathcal N_1\le C\int_{X^*}\delta\tau\,b\,(1+|z|)(1+|z|+|\nabla^2f_1|)^m\delta^{-m-1}e^{-c|z|^2}dV_L\le C\tau\int_{X^*}\delta^{-m}\,b\,(1+|\nabla^2f_1|)^me^{-c'|z|^2}dV_L,$$
so $\mathbb E\mathcal N_1\le C\tau(\mathcal I_1\mathcal I_2)^{1/2}$ with $\mathcal I_1=\mathbb E\int_X\delta^{-m}(1+|\nabla^2f_1|)^{2m}e^{-c'|z|^2}dV_L$, $\mathcal I_2=\mathbb E\int_{X^*}\delta^{-m}b^2e^{-c'|z|^2}dV_L$. As $z(x)$ is $-\alpha/\delta$ times a vector with a bounded density in $\mathbb R^{m+1}$, $\mathcal I_1\le C\delta^{-m}\delta^{m+1}L^m=C\delta L^m$. For $q\in I$ and $x\in X^*$ we have $d_L(q,x)\ge r_1$; by the Kac–Rice formula for the critical points $q\in X_L$ of $f_1$ with values of modulus $\le2\delta$, with the 1-jet of $f_1$ at $x$ as a mark, and by (M2),
$$\mathcal I_2\le C\delta^{-m}\iint K_L(q,x)^2\int_{|s|\le2\delta}\int_{\mathbb R^{m+1}}e^{-c'\alpha^2|a'|^2/\delta^2}(1+|a'|)^2da'\,ds\,dV_L(q)\,dV_L(x)\le C\delta^{-m}\,\delta\,\delta^{m+1}L^m\mathcal Q=C\delta^2L^m\mathcal Q .$$
So $\mathbb E\mathcal N_1\le C\delta(L^m\mathcal Q)^{1/2}$.

**Step 6 (conclusion of (a)).** By Lemma 7.2 and Steps 4, 5, and since $\delta\mathcal Q^{1/2}=(c_1c_0)^{1/2}\delta^{1/2}$ (the sets $\mathsf V_p$ are disjoint),
$$\mathbb E[\mathsf Q\mathbf 1_{\mathcal A}]\ge c_4c_5(\delta L^m)^{1/2}-C_6\,\delta(L^m\mathcal Q)^{1/2}\ge\big(c_4c_5-C_6(c_1c_0)^{1/2}\big)(\delta L^m)^{1/2}.$$
The constants $c_4,c_5,C_6,K_0$ do not depend on $c_1$. Fix $c_1$ so small that $\delta\le c_1$ satisfies all smallness conditions and the bracket is at least $\frac12c_4c_5$. By (7.2), for $L\ge L_0$, $\operatorname{Var}N(f_L)\ge\mathbb E\operatorname{Var}(N(U_0)|f_1)\ge e^{-15K_0}(\mathbb E[\mathsf Q\mathbf 1_{\mathcal A}])^2\ge c\,\delta L^m=c\,c_1c_0/\kappa_L^0$. The number of nodal domains differs from $N(f_L)$ by a bounded number ([I, Section 9.4]), and $1/\kappa_L^0\to\infty$. $\square$ (a)

### 7.3 Parts (b) and (c)
**(b)** For $R\in\mathbb N$ let $\mathcal O_R\subset C^3(\bar B_R)$ be the set of the patterns with radius $R$. For $\mathsf u\in\mathcal O_R$ let $\epsilon_1(\mathsf u),r_1(\mathsf u)$ be the constants of part (a). The balls $\{g:\|g-\mathsf u\|_{C^3(\bar B_R)}<\frac12\epsilon_1(\mathsf u)\}$, $\mathsf u\in\mathcal O_R$, cover $\mathcal O_R$; as $C^3(\bar B_R)$ is separable, countably many of them, with centres $\mathsf u_{R,1},\mathsf u_{R,2},\dots$, cover $\mathcal O_R$. By Lemma 6.2 for each $p$ in the given set of positive measure there are $R$ and $i$ such that $\mathbb P(\|G_p-\mathsf u_{R,i}\|_{C^3(\bar B_R)}<\frac12\epsilon_1(\mathsf u_{R,i}))>0$. So there are one pair $(R,i)$, a set $X_1$ of positive measure and $c>0$ such that for $p\in X_1$ this probability is at least $2c$, and $\liminf_L\inf_{d_L(p,q)\ge r_1}\lambda_{\min}\ge2c$ with $r_1=r_1(\mathsf u_{R,i})$. For $p\in X_1$ $G_{L,p}\to G_p$ in law in $C^3(\bar B_R)$ ([I, Lemma 6.1(a)], whose proof uses only $(\mathrm S1)_4$, $(\mathrm S2)_1$ and $(\mathrm S4)$). So for each $p\in X_1$ (M1) and (M2) hold with $c_M=c$ for $L\ge L(p)$, and the measure of $X_L=\{p\in X_1:\text{(M1), (M2) hold for }p\text{ and }L\}$ tends to $V(X_1)$. Part (a) applies with $\mathsf u=\mathsf u_{R,i}$. $\square$

**(c)** Dividing $f_L$ by its standard deviation does not change the zero sets. The variance function $K_L(p,p)$ is bounded in $C^4$ in the scale $1/L$ and bounded below, and near almost every point it converges to the constant $k_p(0)$ in the scaled charts; so all hypotheses remain true, with other constants and with $k_p(0)^{-1/2}F_p$ in place of $F_p$. Hence we may assume that $f_L$ is normalised. By $(\mathrm S5)$, for almost every $p$ the support of the spectral measure of $F_p$ has interior points; so $\nu(F_p)>0$ [NS16, Theorem 1 and Appendix C; condition ($\rho$4)], and derivatives of $F_p$ at finitely many points are linearly independent ([I, Lemma 6.1(b)]). Let $r>0$. By [I, Lemma 4.3(b)] there are $b$, $L_0$ with $|J_L(p,q)|\le\frac12a^2$ for $d_L(p,q)\ge b$, $L\ge L_0$; then $\operatorname{Cov}(U_L(p),U_L(q))\ge\frac12a^2$. For $r\le|u|\le b$ $\operatorname{Cov}(U_L(p),U_L(E_pu))$ converges uniformly in $u$ to the covariance of $(U_{F_p}(0),U_{F_p}(u))$ ([I, Lemma 6.1(e)]), which is bounded below on this compact set. By [I, Lemma 4.3(b)] $\kappa_L^0=L^{-2m}\iint K_L^2dV_LdV_L\le CL^{-m}$. So (b) applies and $\operatorname{Var}N(f_L)\ge cL^m$. $\square$

---

## 8. Spectral windows: proof of Corollary 9

Let $-\Delta\varphi_j=\lambda_j^2\varphi_j$ on the closed connected manifold $(X,g)$ and $W(x,y)=\sum_{T-w\le\lambda_j\le T}\varphi_j(x)\varphi_j(y)$, $1\le w\le\frac12T$. $C$ depends on $(X,g)$ only, not on $w$, $T$.

**Input (Hörmander).** There is $\epsilon_X>0$ such that for $\lambda\ge1$ and $d(x,y)<\epsilon_X$
$$\sum_{\lambda_j\le\lambda}\varphi_j(x)\varphi_j(y)=(2\pi)^{-m}\int_{|\xi|<\lambda}e^{i\langle\exp_y^{-1}(x),\xi\rangle}d\xi+\mathcal R(x,y,\lambda),\qquad|\mathcal R(x,y,\lambda)|\le C\lambda^{m-1},\tag{8.1}$$
the integral being over $T_y^*X$ with the measure of the metric at $y$ ([Hö68, Theorem 4.4]; in this form [CH18, (4), (5)]). In particular $\sum_{\lambda\le\lambda_j\le\lambda+1}\varphi_j(x)^2\le C(1+\lambda)^{m-1}$.

For $0\le\theta\le\frac12$ let $k_\theta(z)$ be the normalised Fourier transform of the uniform measure on $\{1-\theta\le|\xi|\le1\}$, for $\theta=0$ on the unit sphere; $k_\theta(0)=1$. Let $\mathsf d=(2\pi)^{-m}|\{\xi:T-w<|\xi|<T\}|$, so $\mathsf d\asymp wT^{m-1}$, and $K(x,y)=W(x,y)/\mathsf d$, the covariance of $\mathsf d^{-1/2}f_T$. Local fields and $J$ refer to $L=T$.

**Lemma 8.1.** (a) For every $k$ the scaled derivatives of $K$ of order $\le k$ in each variable are bounded by $C_k$ on $X\times X$.
(b) For every $b\ge1$, $k$ and $\eta>0$ there are $w_1,T_1$ such that for $w_1\le w\le\frac12T$, $T\ge T_1$ and all $p\in X$: the function $(u,v)\mapsto K(E_pu,E_pv)-k_{w/T}(u-v)$ and its derivatives of order $\le k$ in $u$ and in $v$ are bounded by $\eta$ for $|u|,|v|\le b$.
(c) For every $\eta>0$ there are $b,w_1,T_1$ with $|J(p,q)|\le\eta$ if $Td(p,q)\ge b$, $w_1\le w\le\frac12T$, $T\ge T_1$.

*Proof.* (a) Let $c_j$, $T-w\le\lambda_j\le T$, be numbers with $\sum c_j^2=1$ and $\Phi=\sum c_j\varphi_j$. By (8.1) $W(x,x)\le CwT^{m-1}$, so $|\Phi|\le C\mathsf d^{1/2}$ on $X$. For $i\ge0$ the function $(-T^{-2}\Delta)^i\Phi=\sum(\lambda_j/T)^{2i}c_j\varphi_j$ satisfies the same bound. In the scaled charts $-T^{-2}\Delta$ is uniformly elliptic with bounded smooth coefficients; so by elliptic regularity all scaled derivatives of $\Phi$ of order $\le k$ are at most $C_k\mathsf d^{1/2}$. The supremum over $(c_j)$ of the square of a derivative $\partial^\alpha\Phi(x)$ is $\sum_j|\partial^\alpha\varphi_j(x)|^2$; so the claim follows from the Cauchy–Schwarz inequality.
(b) By (8.1) for $\lambda=T$ and $\lambda=T-w$, and since in normal coordinates $T\langle\exp_y^{-1}(x),\xi\rangle\to\langle u-v,\xi\rangle$ for $x=E_pu$, $y=E_pv$, uniformly: $|K(E_pu,E_pv)-k_{w/T}(u-v)|\le CT^{m-1}/\mathsf d+o(1)\le C/w+o(1)$ as $T\to\infty$. The derivatives of order $\le2k$ of this difference are bounded by (a). By the interpolation inequalities for derivatives (Landau–Kolmogorov) the derivatives of order $\le k$ are at most $C_k(C/w+o(1))^{1/2}$.
(c) By interpolation, as in (b), it is enough to bound $K$. Let $\rho$ be a real even Schwartz function with $\int\rho=1$ whose Fourier transform is supported in $(-\frac12\epsilon_X,\frac12\epsilon_X)$, and let $\chi=\rho*(\mathbf 1_{[T-w,T]}+\mathbf 1_{[-T,-T+w]})$, an even function. By finite propagation speed the kernel of $\chi(\sqrt{-\Delta})$ vanishes for $d(x,y)\ge\epsilon_X/2$. For $\lambda\ge0$ $|\chi(\lambda)-\mathbf 1_{[T-w,T]}(\lambda)|\le C_n\big((1+|\lambda-T|)^{-n}+(1+|\lambda-T+w|)^{-n}\big)$. So by the Cauchy–Schwarz inequality and the bound for unit windows, for $d(x,y)\ge\epsilon_X/2$, $|W(x,y)|\le\sum_j|\chi(\lambda_j)-\mathbf 1(\lambda_j)||\varphi_j(x)\varphi_j(y)|\le CT^{m-1}$, i.e. $|K|\le C/w$. For $b/T\le d(x,y)\le\epsilon_X/2$, (8.1) gives $|K(x,y)|\le|k_{w/T}(z)|+C/w$ with $|z|=Td(x,y)\ge b$, and $|k_\theta(z)|\le C(1+|z|)^{-(m-1)/2}$ uniformly in $\theta\in[0,\frac12]$, as $k_\theta$ is a mean of rescaled $k_0$ and $k_0(z)$ is a multiple of $|z|^{-(m-2)/2}J_{(m-2)/2}(|z|)$. $\square$

Let $F_\theta$ be the isotropic field with covariance $k_\theta$. Its law depends continuously on $\theta\in[0,\frac12]$.

**Lemma 8.2.** For $\theta\in[0,\frac12]$: (a) $U=(F_\theta(0),\nabla F_\theta(0))$ is non-degenerate and $\operatorname{Var}(\partial_v\partial_wF_\theta(0)|U)>0$ for unit vectors $v,w$; (b) $(F_\theta(0),\nabla F_\theta(0),F_\theta(x),\nabla F_\theta(x))$ is non-degenerate for $x\ne0$; (c) $\nu(F_\theta)>0$.

*Proof.* (a) A degeneracy means that $(v\cdot\xi)(w\cdot\xi)=\alpha+\beta\cdot\xi$ (or $0=\alpha+\beta\cdot\xi$) on the spectral support, which contains a sphere of radius $\varrho\in[\frac12,1]$. On a great circle that contains $v$ (and $w$, if $w\ne\pm v$; any circle through $v$ otherwise) $(v\cdot\xi)(w\cdot\xi)=\frac{\varrho^2}2(v\cdot w+\cos(2\zeta-\zeta_0))$, which is not of the form $\alpha'+\beta'\cos(\zeta-\zeta_1)$. (b) A degeneracy means $\alpha+i\beta\cdot\xi+(\alpha'+i\beta'\cdot\xi)e^{ix\cdot\xi}=0$ on such a sphere. On each great circle through the direction of $x$ this forces the coefficients to vanish: with $\xi=\varrho(\cos\zeta\,\hat x+\sin\zeta\,e)$ put $\zeta=\zeta_0+it$, $t\to\pm\infty$; the exponential grows or decays doubly exponentially ([NL5, proof of Lemma 3.1(c)]). (c) [NS16, Theorem 1 and condition ($\rho$4)]: the uniform measure on a sphere in the support has a Fourier transform that is positive at $0$ and negative on some sphere about $0$. $\square$

**Proof of Corollary 9.** *Upper bound.* By Lemma 8.1(a) and (b), Lemma 8.2(a) and compactness of $[0,\frac12]$, $\mathsf d^{-1/2}f_T$ satisfies $(\mathrm S1)_k$ for all $k$, and $(\mathrm S2)$, with constants that do not depend on $w_T\ge w_*$ and $T\ge T_0$, if $w_*$ is large. By [I, Lemma 12.1] its Bessel constant is at most $CT^m/\mathsf d\le CT/w_T$. So Theorem 1 of [I] gives $\operatorname{Var}N(f_T)\le CT^{m+1}/w_T$.
*Lower bound.* By Lemma 8.1(b) the variance $K(x,x)$ is close to $1$ with all its scaled derivatives if $w$ and $T$ are large; so Lemma 8.1 remains true for the normalised field $f_T(x)/W(x,x)^{1/2}$, which has the same zero set. By Lemma 6.2 and Lemma 8.2 for every $\theta_0\in[0,\frac12]$ there is $R$ with $\mathbb P(G_{\theta_0}\in\mathcal O_R)>0$, hence (separability, as in Section 7.3) a pattern $\mathsf u$ with $\mathbb P(\|G_{\theta_0}-\mathsf u\|_{C^3(\bar B_R)}<\frac12\epsilon_1(\mathsf u))>0$. By continuity of the law of $G_\theta$ in $\theta$ and compactness, finitely many patterns $\mathsf u_1,\dots,\mathsf u_n$ and a constant $c>0$ suffice for all $\theta\in[0,\frac12]$: for each $\theta$ there is $i$ with $\mathbb P(\|G_\theta-\mathsf u_i\|<\frac12\epsilon_1(\mathsf u_i))\ge2c$. The law of a centred Gaussian field in $C^3(\bar B_R)$ depends continuously on its covariance in $C^{4,4}$ (on sets bounded in $C^{5,5}$). So by Lemma 8.1(b), if $w\ge w_*$ and $T\ge T_0$, then for all $p\in X$ (M1) holds with $c_M=c$ and one of the patterns $\mathsf u_i$, $i=i(w/T)$. Let $r_1=\min_ir_1(\mathsf u_i)$. By Lemma 8.1(c) there is $b$ such that $\operatorname{Cov}(U(p),U(q))\ge c$ for $Td(p,q)\ge b$; for $r_1\le Td(p,q)\le b$ the same follows from Lemma 8.1(b), Lemma 8.2(b) and compactness, if $w_*$ is large. So (M2) holds. All constants are uniform in $i$, $w$, $T$; so Theorem 8(a), applied with $X_L=X$ to each of the $n$ patterns, gives $\operatorname{Var}N(f_T)\ge c/\kappa_T^0$ for $T\ge T_0$, and $\kappa_T^0=\iint K^2dVdV=D_T/\mathsf d^2\asymp1/\mathsf d$, as $D_T=\int_XW(x,x)dV\asymp\mathsf d$. ($\kappa_T^0\to0$ uniformly.) $\square$

*Remark.* The constant $w_*$ is needed because on a general manifold the local Weyl law with remainder $O(T^{m-1})$ gives no lower bound for windows of small length, and no local limits. If the remainder is $o(T^{m-1})$ uniformly on $X$, near and off the diagonal (for instance on manifolds without conjugate points), every fixed $w>0$ is admitted.

---

## 9. Proof of Corollaries 10 and 11

**Corollary 10.** $f_n(-x)=(-1)^nf_n(x)$; so $f_n$ is a section of a real line bundle over $\mathbb{RP}^m=\mathbb S^m/\pm$, and $N(f_n)=N_\pi$ for the covering $\pi:\mathbb S^m\to\mathbb{RP}^m$. Let $L=n$. The normalised covariance is $K_n(x,y)=\mathcal G_n(\cos\theta)$, $\theta=d(x,y)$, with the Gegenbauer polynomial $\mathcal G_n=C_n^{\lambda}/C_n^{\lambda}(1)$, $\lambda=\frac{m-1}2$. By the Mehler–Heine formula [Sz, Theorem 8.1.1] $\mathcal G_n(\cos(\varrho/n))\to k_0(\varrho)$, locally uniformly, and by [Sz, Theorem 7.32.2] $|\mathcal G_n(\cos\theta)|\le C(1+n\theta)^{-(m-1)/2}$ for $0\le\theta\le\frac\pi2$. As in Lemma 8.1(a) (elliptic regularity for $-\Delta f=n(n+m-1)f$) all scaled derivatives of $K_n$ are bounded; so by interpolation the scaled local kernels converge to $k_0(u-v)$ with all derivatives, and $|J_n(p,q)|\le C(1+nd(p,q))^{-(m-1)/4}$ on $\mathbb{RP}^m$. By rotation invariance everything is uniform in $p$. With Lemma 8.2 for $\theta=0$ the hypotheses of Theorem 1 of [I] (on $\mathbb{RP}^m$, for $N_\pi$; remark (1) at the end of [I, Section 4]) and of Theorem 8(b) hold. The dimension $D_n$ of the space of the spherical harmonics is $\asymp n^{m-1}$. As in [I, Lemma 12.1] the Bessel constant is at most $Cn^m/D_n\le Cn$, and $\kappa_n^0=\operatorname{vol}(\mathbb{RP}^m)^2/D_n$. So $cn^{m-1}\le\operatorname{Var}N(f_n)\le Cn^{m+1}$. $\square$ (For $m=2$ the sheet N096 has the same lower bound and the better upper bound $Cn^{5/2}$.)

**Corollary 11.** Let $L=T=\sqrt n$, $D=r_m(n)$ the number of the $k\in\mathbb Z^m$ with $|k|^2=n$, and $\mu_n$ the uniform measure on the points $k/T$. $D^{-1/2}f_n$ is stationary with the spectral measure $\mu_n$ in the scale $1/T$; so $(\mathrm S1)_k$ holds for all $k$. By the symmetries of $\mathbb Z^m$ $f_n$, $T^{-1}\partial_if_n$ are uncorrelated with the variances $1,\frac1m$ (after normalisation), and $\operatorname{Var}(T^{-2}\partial_v\partial_wf_n|U)=\int\big((v\cdot\omega)(w\cdot\omega)-\tfrac{v\cdot w}m\big)^2d\mu_n(\omega)$. For $m\ge5$ $\mu_n$ converges weakly to the uniform measure on the sphere as $n\to\infty$ [Pom]; so this variance is bounded below for large $n$, uniformly in $v,w$, by Lemma 8.2(a). So $(\mathrm S2)$ holds. By Theorem 7(b) $\operatorname{Var}N(f_n)\le CT^{2m}/D$, and $D\asymp n^{(m-2)/2}=T^{m-2}$ for $m\ge5$. $\square$ (The same proof gives $CT^{2m}/r_m(n)$ for $m=2,3,4$ along all sequences of $n$ for which no weak limit of the measures $\mu_n$ is supported in a set $\{\omega:(v\cdot\omega)(w\cdot\omega)=c\}$ with unit vectors $v,w$; for $m=2$ this excludes the sequences for which $\mu_n$ tends to a measure on four points.)

---

## 10. Euclidean fields: proof of Theorem 12

(a) Let $N=N(R)$, $F^t=tF+(1-t^2)^{1/2}F'$ with an independent copy $F'$, and let $v$ be the sum of the Lebesgue measures on the open faces of $\Lambda_R$ of the dimensions $1,\dots,m$. For $x\in\Lambda_R$ let $\nabla_x$, $\nabla_x^2$ be the gradient and the Hessian along the open face that contains $x$, and let $\sigma_x(F)\in\{-1,0,1\}$ be the change of the count when a function $F$ with $F(x)=\ell$, $\nabla_xF(x)=0$ is increased near $x$ ([BMM25, Lemma 2]; defined for non-degenerate critical points). By [BMM25, Theorem 2 and Definition 1] $\operatorname{Var}N=\int_0^1\Psi(t)dt$ with
$$\Psi(t)=\iint_{\Lambda_R\times\Lambda_R}K(x-y)\,\mathbb E\big[\sigma_x(F)\sigma_y(F^t)|\det\nabla_x^2F(x)||\det\nabla_y^2F^t(y)|\ \big|\ \mathcal A_{x,y}\big]\varphi_t(x,y)\,dv(x)dv(y),$$
where $\mathcal A_{x,y}=\{F(x)=F^t(y)=\ell,\nabla_xF(x)=0,\nabla_yF^t(y)=0\}$ and $\varphi_t(x,y)$ is the density of this condition. (Critical points on the faces of dimension $0$ do not contribute, [BMM25, Remark 7].) Let $I_t(x,y)$ be the same expression without $K$ and with $\sigma\equiv1$. By [BMM25, Proposition 2]
$$\int_0^1\iint_{|x-y|\le1}I_t(x,y)\,dv(x)dv(y)dt\le C\,v(\Lambda_R)\le CR^m .\tag{10.1}$$

Let $G,G_1,G_2$ be independent copies of $F$. The pair $(\sqrt tG+\sqrt{1-t}G_1,\sqrt tG+\sqrt{1-t}G_2)$ has the law of $(F,F^t)$, and its two components are independent given $G$. Let $\theta_t(x;G)$ be the conditional density at $(\ell,0)$ of $(F(x),\nabla_xF(x))$ given $G$, $F=\sqrt tG+\sqrt{1-t}G_1$, times the conditional expectation of $\sigma_x(F)|\det\nabla_x^2F(x)|$ given $G$ and $F(x)=\ell$, $\nabla_xF(x)=0$. Then
$$\Psi(t)=\mathbb E\iint K(x-y)\theta_t(x;G)\theta_t(y;G)\,dv(x)dv(y),\qquad\mathbb E|\theta_t(x;G)\theta_t(y;G)|\le I_t(x,y).$$
As $K(x-y)$ is the scalar product of $K(x-\cdot)$ and $K(y-\cdot)$ in $\mathcal H$, the first double integral is $\|\int\theta_t(x;G)K(x-\cdot)dv(x)\|_{\mathcal H}^2=\sup_{\|h\|\le1}\big(\int\theta_th\,dv\big)^2$. Divide $\Lambda_R$ into cubes $Q_a$ of diameter $\le\frac12$ and side $\ge c$. Their centres can be distributed into $C$ sets with mutual distances $\ge1$; so
$$\Big(\int\theta_th\,dv\Big)^2\le\Big(\sum_a\sup_{Q_a}|h|\int_{Q_a}|\theta_t|dv\Big)^2\le C\,B(R)\sum_a\Big(\int_{Q_a}|\theta_t|\,dv\Big)^2 ,$$
and $\Psi(t)\le CB(R)\sum_a\iint_{Q_a\times Q_a}I_t\,dvdv$. Integrate over $t$ and use (10.1).

(b) Here $h(x)=\int g(\xi)e^{ix\cdot\xi}\rho(\xi)d\xi$ with $\|h\|^2=\int|g|^2\rho$. Let $|q_p-p|\le1$ for $p\in\mathcal P$. By duality
$$\sum_p|h(q_p)|^2=\sup_{\sum|c_p|^2=1}\Big|\int g\sum_pc_pe^{iq_p\cdot\xi}\rho\,d\xi\Big|^2\le\|h\|^2\sup_c\int\Big|\sum_pc_pe^{iq_p\cdot\xi}\Big|^2\rho(\xi)d\xi\le\|h\|^2\sum_{z\in\mathbb Z^m}\sup_{z+[0,1]^m}\rho\ \sup_c\int_{z+[0,1]^m}\Big|\sum_pc_pe^{iq_p\cdot\xi}\Big|^2d\xi .$$
Let $\phi\ge\mathbf 1_{[0,1]^m}$ be a Schwartz function. The last integral is at most $\sum_{p,p'}c_p\bar c_{p'}\int\phi(\xi-z)e^{i(q_p-q_{p'})\cdot\xi}d\xi\le\sup_p\sum_{p'}|\hat\phi(q_p-q_{p'})|\le C$, because every unit ball contains at most $C$ of the points $q_{p'}$ (counted with multiplicity). So $B(R)\le C$.

(c) Here $h(x)=\int g(\omega)e^{ix\cdot\omega}a(\omega)d\omega$ with $\|h\|^2=\int|g|^2a$. Let $\phi\ge\mathbf 1_{B_1}$ be a Schwartz function. For $r\ge1$
$$\int_{|x|\le r}|h|^2dx\le\iint(ga)(\omega)\overline{(ga)(\omega')}\,r^m\hat\phi(r(\omega'-\omega))\,d\omega d\omega'\le\int|ga|^2d\omega\ \sup_\omega\int r^m|\hat\phi(r(\omega'-\omega))|d\omega'\le C\,r\,\|a\|_\infty\|h\|^2 ,$$
and the same holds for the derivatives of $h$. By Sobolev's inequality on unit balls $B(R)\le CR$. $\square$

*Remarks.* (1) For the density $\rho=\mathbf 1_{\{|\xi|\le1\}}$ the covariance is not integrable; (b) gives the volume order at every level. (2) By item (13) of the sheet N225 there are positive smooth functions $a$ on the unit circle for which the number of *nodal* components of the wave with this density has a variance $\ge cR^3$ (stated for discs; the proof, a change of measure on the disc, applies to squares inside the disc). So (c) has the right order in this case, and the bound of Theorem 1 of [I] cannot be improved in general by using only that the level is $0$.

---

## 11. Bearing on the question and on the sheets

1. *What a decent estimate can be.* For the class of ensembles that Nazarov and Sodin consider the bound $o(L^{2m})$ is true under mild additional conditions, and it is optimal (Theorem 6). Under the hypotheses of Theorem 1 of [I] and of Theorem 8
$$\frac c{\kappa_L^0}\le\operatorname{Var}N(f_L)\le C\,B_L\,L^m .$$
Here $1/\kappa_L^0$ is the effective dimension of the ensemble. If $f_T$ is a random combination of $D_T$ eigenfunctions of frequency $\le AT$ (or a similar ensemble with equal weights), this reads $c\,D_T\le\operatorname{Var}N\le C\,T^{2m}/D_T$. For bounded $B_L$ both sides are of the order $L^m$, and Theorem 2 of [I] gives the asymptotic formula.
2. *Items of the sheet N094 under "What remains" that are addressed:* monochromatic windows, where the proofs of items (7) and (9) fail (Corollary 9).
3. *Comparison with N096.* For spherical harmonics on $\mathbb S^2$ the general bounds give $cn\le\operatorname{Var}\le Cn^3$; the sheet N096 has $cn$ and $Cn^{5/2}$, the latter by special methods (rotation group, scales). For $m\ge3$ no bound of this kind was on the sheet.
4. *N225.* Theorem 12(c) gives the exact order $R^3$ for the waves $F_a$ of item (13) in squares, which was open (between $R^3$ and $R^{7/2}$). Together with Theorem B of that sheet, Theorem 12(b) gives the exact order $R^d$ at every level for all fields whose spectral density satisfies the condition in (b), whether or not the covariance is integrable.
5. *Open:* the true order for long-range ensembles at the level $0$, in particular for random spherical harmonics and monochromatic windows (between $T^{m-1}$ and $T^{m+1}$); the exact smoothness that is needed for a finite variance.

## 12. Literature

*Searches* of 22 December 2026 as listed in [I, Section 14].
- **Theorem 6: new as far as we can tell.** The $o(L^{2m})$ for special ensembles with an almost sure bound of $N$ is noted on the sheet. The mechanism of (b) (a plane wave with a random amplitude changes the density of nodal components) is that of [NS16, Theorem 1]: a spectral measure with atoms gives a non-constant limit.
- **Theorem 7, Corollaries 9–11 (upper bounds), Theorem 12: new as far as we can tell.** The covariance formula that is used for Theorem 12 is due to Beliaev, McAuley and Muirhead [BMM25]; they deduce $\operatorname{Var}N(R)\le CR^m\int_{\Lambda_{2R}}\sup_{|y-x|\le1}|K(y)|dx$, which gives the exponent $\frac{3m+1}2$ for monochromatic waves. The bound $CR^3$ for the random plane wave at every level is on the sheet N225 (with a different proof). For arithmetic random waves Rozenshein's concentration theorem gives a smaller saving for $m\ge5$ (sheet N094, "Previous results").
- **Theorem 8: new as far as we can tell.** The method is that of [NL5], [NL6], [NL7] (spherical harmonics, stationary fields, regular ensembles on $\mathbb S^2$); there the credits for the ideas are given: resampling and marked saddles, Nazarov and Sodin [NS20]; comparison of the mean count under two laws, Beliaev, McAuley and Muirhead. New here: general closed manifolds and dimensions, and the existence of patterns for every limit field with a positive density (Lemma 6.2).

## 13. Steps that an auditor should attack

1. Lemma 2.1: no transversality at the boundary of the cubes is needed; the components of $Z(f)$ are global.
2. Section 3, (ii): the bound for the components that meet the boundary of the cubes is uniform in $T$.
3. Section 4: that the kernel is of class $C^{2,2}$ at $x_0$, and that the ensemble is tame in the sense of [NS16].
4. Lemma 6.2: the laws of $G+tAh_x$ and $G$ are equivalent; Case 2 in (3).
5. Theorem 8: the order of the constants ($\epsilon_0,r_2$; $\epsilon_1,r_1$; $\delta$; $c_4,c_5,C_6,K_0$; $c_1$; $L_0$); (M2) is needed only for pairs with one point in $X_L$.
6. Lemma 8.1: the constants do not depend on $w$; interpolation of derivatives.
7. Section 10: the factorisation of $\Psi(t)$ given $G$, and that [BMM25, Theorem 2] contains the formula with signs.

## 14. Proposed text for the sheets

**N094:**

```latex
\begin{itemize}
\item[(15)] \emph{Tame ensembles in general.} For every tame ensemble whose kernels are bounded in $C^{2m+3,2m+3}$ in the scale $1/L$,
$\operatorname{Var}N(f_L)=o(L^{2m})$. Nothing better holds in this generality: for every function $\varepsilon(L)\to0$ there is a tame
ensemble on $\mathbb T^m$ with $C^\infty$ kernels (bounded in every $C^{k,k}$ in the scale $1/L$) and $\operatorname{Var}N(f_L)\ge\varepsilon(L)L^{2m}$ for all
large $L$. With the $C^{2,2}$ bounds of the definition in \cite{NS16} only, the variance can be infinite if $m\ge4$.
\item[(16)] \emph{Lower bound.} Let $f_L$ be normalised, with kernels bounded in $C^{4,4}$, $(f_L,\nabla f_L)$ uniformly non-degenerate at one
point and at two points at any distance $\ge r/L$, and suppose that the local limits exist and have a positive density of nodal components on a set of
positive measure. If $\kappa_L=\iint K_L^2\,dV\,dV\to0$, then $\operatorname{Var}N(f_L)\ge c/\kappa_L$ for large $L$. For ensembles with $D_T$ independent
coefficients of equal size and frequencies at most $AT$ this and (11) give $c\,D_T\le\operatorname{Var}N(f_T)\le C\,T^{2m}/D_T$.
\item[(17)] \emph{Spectral windows, monochromatic windows included.} On every closed Riemannian manifold there is $w_*$ such that for
$f_T=\sum_{T-w_T\le\sqrt{\mu_j}\le T}\xi_j\varphi_j$ (eigenfunctions of $-\Delta_g$), $w_*\le w_T\le T/2$, and $T\ge T_0$:
$c\,w_TT^{m-1}\le\operatorname{Var}N(f_T)\le C\,T^{m+1}/w_T$. For bounded $w_T$ this is $c\,T^{m-1}\le\operatorname{Var}N(f_T)\le C\,T^{m+1}$. The same bounds hold for
random spherical harmonics of degree $T=n$ on $\mathbb S^m$, $m\ge2$. For arithmetic random waves on $\mathbb T^m$, $m\ge5$,
$\operatorname{Var}N\le C\,T^{m+2}$, $T$ the frequency.
\end{itemize}
```

**N225:**

```latex
\item[(17)] \emph{Upper bounds of the right order.} Let $F$ be a stationary Gaussian field on $\R^d$, $d\ge2$, that satisfies the assumptions of
\cite{BMM25} ($C^3$ paths, covariance and derivatives of order at most $2$ tending to $0$, spectral support containing an open set or a sphere about $0$), and
let $N(R)$ be the number of components of $\{F=\ell\}$ or of $\{F\ge\ell\}$ inside a cube of side $R$. (a) If the spectral measure has a density
$\rho$ with $\sum_{z\in\mathbb Z^d}\sup_{z+[0,1]^d}\rho<\infty$, then $\operatorname{Var}N(R)\le CR^d$ at every level. With Theorem~B the order is exactly $R^d$, although the
covariance need not be integrable. (b) If the spectral measure is $a(\omega)\,d\omega$ on the unit sphere with bounded $a$, then
$\operatorname{Var}N(R)\le CR^{d+1}$ at every level (before: $R^{(3d+1)/2}$ \cite[Corollary~2]{BMM25} for the isotropic wave). For the plane waves $F_a$ in (13) this is the
exact order at the nodal level. \emph{Method:} in the covariance formula of \cite{BMM25} the two fields are independent given a third one; so the derivative of
$t\mapsto\E N N^t$ is the mean square norm of a gradient, which is estimated by duality with the reproducing kernel space. New as far as we can tell.
```

## 15. References

As in [I], and
- [Hö68] L. Hörmander, *The spectral function of an elliptic operator*, Acta Math. 121 (1968), 193–218.
- [CH18] Y. Canzani, B. Hanin, *$C^\infty$ scaling asymptotics for the spectral projector of the Laplacian*, J. Geom. Anal. 28 (2018), no. 1, 111–122; arXiv:1602.00730.
- [Sz] G. Szegő, *Orthogonal Polynomials*, 4th ed., Amer. Math. Soc., 1975.
- [Pom] C. Pommerenke, *Über die Gleichverteilung von Gitterpunkten auf m-dimensionalen Ellipsoiden*, Acta Arith. 5 (1959), 115–125.
- [NL6] `targets/nodal-variance-lower/constructor_A6.md`.

---

## Errata after the audit

22 December 2026. No proof is changed (audit: `audit_hostile_B.md`; blind reconstruction: `blind_reconstruction_B.md`, all statements VALID).

1. (F1) Theorem 8(b), Lemma 6.2: the number $\nu(F)$ is quoted from [NS16, Theorem 1], which assumes that the spectral measure has no atoms. The proofs use only $\liminf_{R\to\infty}R^{-m}\mathbb EN_R(F)>0$. Read the hypothesis "$\nu(F_p)>0$" in this sense; then no condition on atoms is needed.
2. (F2) Section 10, Remark (2), Section 11, item 4, and Section 14 (N225): the exact order $R^3$ for the waves $F_a$ is proved in *squares*. The upper bound is Theorem 12(c). For the lower bound: the proof of item (13) of the sheet N225 changes the spectral density by a relative amount $R^{-1/2}$ at a bounded cost for the law of the field in a disc; a square of side $R$ lies in a disc of radius $R$, and $\mathbb EN=\nu(a)R^2+O(R)$ holds in squares too.
3. Theorem 6(a), second statement: $(\mathrm S1)_3$ and $(\mathrm S2)$ suffice for $\operatorname{Var}N(f_L)=o(L^{2m})$ (`blind_reconstruction_B.md`, Section 5.3).
4. Theorem 6(c): "for all $L$" means for all $L$ of the index set, which begins at some $L_0(X)$. Theorem 8(a): $L_0$ depends also on $L_1$ and on the rate of $\kappa_L^0\to0$. Section 7.3(b): replace $X_L$ by a Borel subset of almost the same measure.
5. Section 14: the item number (17) of the sheet N225 is no longer free, and part (a) of the text proposed there is contained in Theorem C of that sheet.
6. References: the paper of C. Pommerenke has the pages 227–257.
