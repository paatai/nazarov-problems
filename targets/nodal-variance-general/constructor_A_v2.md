Curated by Paata Ivanisvili

# The variance of the number of nodal components on closed manifolds: order, asymptotic formula and central limit theorem for ensembles with a bounded spectral density (N094)

Constructor A. Problem N094 (Nazarov–Sodin 2016, §1.5.2). Started 22 December 2026, 02:45 PT; this version from 04:15 PT.

**STATUS: PROVED** (audit and blind reconstruction pending).
- *Theorem 1.* $\operatorname{Var}N(f_L)\le C\,B_L\,L^m$ for every Gaussian ensemble on a closed manifold that is uniformly smooth and uniformly non-degenerate at one point. $B_L$ is the Bessel constant of the reproducing kernel space; it is bounded if and only if, roughly, the spectral density of $f_L$ is bounded. No decay of correlations and no condition on pairs of distant points is needed.
- *Theorem 2.* If $B_L$ is bounded, the correlations are uniformly square integrable and local limits exist whose spectral measures have a density that is bounded below on some open set, then $\operatorname{Var}N(f_L)\sim\sigma^2L^m$ with $\sigma^2>0$, and $N(f_L)$ satisfies the central limit theorem.
- *Theorem 3.* For every stationary Gaussian field on $\mathbb R^m$ whose spectral measure has a density bounded below on some open set, a saddle at the level $0$ almost surely does not join two different unbounded nodal components. (This gives the locality that Theorem 2 needs.)
- *Corollaries.* Asymptotic formula and central limit theorem for: Kostlan's ensemble and random real algebraic hypersurfaces; the band-limited ensembles $\sum_{\alpha^2T^2\le\mu_j\le T^2}\xi_j\varphi_j$, $0\le\alpha<1$, of a Schrödinger operator on every closed manifold (sharp cut-off), and all multipliers of bounded variation; random trigonometric polynomials with frequencies in $L\cdot\Lambda$ for every symmetric Jordan measurable set $\Lambda$ (cube, ball). In particular the variance has the order $T^m$, respectively $L^m$.

**Not claimed:** rates of convergence; effective constants; levels other than $0$; the order of the variance if $B_L$ is unbounded (monochromatic waves, spherical harmonics). General bounds for tame ensembles, spectral windows and lower bounds are in `constructor_A2.md`.

---

## 0. Claims

**Setting.** $X$ is a closed $C^\infty$ Riemannian manifold of dimension $m\ge2$ (not necessarily connected), $d$ its distance ($d=\infty$ between different components), $V$ its volume measure, $\varrho_0=\frac12\operatorname{inj}(X)$. $L$ runs through an unbounded subset of $[1,\infty)$. For each $L$, $\ell_L\to X$ is a real line bundle with a metric and $f_L$ is a centred Gaussian random section of $\ell_L$ (for the trivial bundle: a random function). $N(f_L)$ is the number of connected components of the zero set $Z(f_L)$.

*Local fields.* For $p\in X$ choose a linear isometry $I_p:\mathbb R^m\to T_pX$ and a unit section $e_p$ of $\ell_L$ over the ball $B(p,\varrho_0)$, both Borel measurable in $p$, and put
$$E_p(v)=\exp_p(I_pv/L),\qquad F_{L,p}(v)=\langle f_L(E_pv),e_p(E_pv)\rangle\qquad(|v|<\varrho_0L).$$
Another choice changes $F_{L,p}$ to $\pm F_{L,p}\circ O$, $O\in O(m)$. Put $d_L=Ld$, $dV_L=L^mdV$, $U_L(p)=(F_{L,p}(0),\nabla F_{L,p}(0))\in\mathbb R^{m+1}$, $J_L(p,q)=\mathbb E\,U_L(p)U_L(q)^T$, $K_L(p,q)=\mathbb EF_{L,p}(0)F_{L,q}(0)$.

*The Bessel constant.* $\mathcal H_L$ is the reproducing kernel space of $f_L$: the sections $h(q)=\mathbb E[\zeta f_L(q)]$, $\zeta$ in the closed linear span of the values of $f_L$ in $L^2(\mathbb P)$, with the norm $\|h\|=(\mathbb E\zeta^2)^{1/2}$. A set $\mathcal P\subset X$ is *separated* if $d_L(p,q)\ge1$ for different $p,q\in\mathcal P$. $B_L$ is the smallest number with
$$\sum_{p\in\mathcal P}\ \sup_{d_L(p,q)\le1}|h(q)|^2\le B_L\|h\|^2\qquad\text{for all }h\in\mathcal H_L\text{ and all separated sets }\mathcal P .$$

*Hypotheses* ($A,a>0$ are constants).
- $(\mathrm S1)_k$ $|\partial_v^\alpha\partial_w^\beta\,\mathbb EF_{L,p}(v)F_{L,p}(w)|\le A^2$ for all $L$, $p$, $|v|,|w|\le1$, $|\alpha|,|\beta|\le k$ (these derivatives exist and are continuous).
- $(\mathrm S2)$ $\operatorname{Cov}U_L(p)\ge a^2I$, and $\operatorname{Var}\big(\partial_v\partial_wF_{L,p}(0)\,\big|\,U_L(p)\big)\ge a^2$ for all $L$, $p$ and all unit vectors $v,w\in\mathbb R^m$.
- $(\mathrm S3)$ (i) $\sup_LB_L<\infty$. (ii) $\lim_{b\to\infty}\limsup_{L\to\infty}\eta_L(b)=0$, where $\eta_L(b)=\sup_{p}\sup_{\mathcal P}\sum_{q\in\mathcal P,\,d_L(p,q)\ge b}\ \sup_{d_L(q,q')\le1}|K_L(p,q')|^2$ ($\mathcal P$ separated).
- $(\mathrm S4)$ For almost every $p\in X$ there is a function $k_p$ on $\mathbb R^m$ such that, for suitable measurable $I_p,e_p$ (which may depend on $L$), $\mathbb EF_{L,p}(v)F_{L,p}(w)\to k_p(v-w)$ for all $v,w\in\mathbb R^m$ as $L\to\infty$. $F_p$ denotes the stationary Gaussian field on $\mathbb R^m$ with covariance $k_p$, and $\rho_p$ its spectral measure.
- $(\mathrm S5)$ For almost every $p$ there are $\varepsilon_p>0$ and a non-empty open set $O_p\subset\mathbb R^m$ with $\rho_p\ge\varepsilon_p\mathbf 1_{O_p}d\xi$.

*Remark (integrable correlations).* Let $K_L^*(p,q)=\sup\{|K_L(p',q')|:d_L(p,p')\le2,\ d_L(q,q')\le2\}$. If $(\mathrm S1)_4$ and $(\mathrm S4)$ hold and $\lim_{b\to\infty}\limsup_{L\to\infty}\sup_p\int_{d_L(p,q)\ge b}K_L^*(p,q)dV_L(q)=0$, then $(\mathrm S3)$ and $(\mathrm S5)$ hold (Lemma 4.3(c)). So Theorem 2 covers all short-range ensembles.

> **Theorem 1.** Assume $(\mathrm S1)_3$ and $(\mathrm S2)$. There are $C$ and $L_0$, depending only on $X,A,a$, such that for $L\ge L_0$: $\mathbb EN(f_L)^2<\infty$ and $\operatorname{Var}N(f_L)\le C\,B_L\,L^m$.

> **Theorem 2.** Assume $(\mathrm S1)_4$, $(\mathrm S2)$, $(\mathrm S3)$, $(\mathrm S4)$, $(\mathrm S5)$. Then there is $\sigma^2\in(0,\infty)$ with
> $$\lim_{L\to\infty}L^{-m}\operatorname{Var}N(f_L)=\sigma^2,\qquad\frac{N(f_L)-\mathbb EN(f_L)}{L^{m/2}}\Longrightarrow\mathcal N(0,\sigma^2).$$
> $\sigma^2=\int_X\sigma^2(F_p)\,dV(p)$, where $\sigma^2(F)$ depends only on the law of $F$ (Section 9.3). If $k_p$ is integrable, $\sigma^2(F_p)$ is the constant of McAuley's theorem, the limiting variance per unit volume of the number of the components of $Z(F_p)$ in large cubes (precise hypotheses in Lemma 9.3).
> The same holds for the number of nodal domains. If $\pi:\tilde X\to X$ is a covering with $n_0<\infty$ sheets and $N_\pi(f_L)$ is the number of components of $\pi^{-1}(Z(f_L))$, then the same holds for $N_\pi(f_L)$ with $n_0^2\sigma^2$ in place of $\sigma^2$, and $\operatorname{Var}(n_0N(f_L)-N_\pi(f_L))=o(L^m)$.

*Property (LU).* Let $F$ be a stationary Gaussian field on $\mathbb R^m$ with $C^3$ paths such that $U=(F(0),\nabla F(0))$ is non-degenerate, and let $G=F-\mathbb E[F(\cdot)U^T](\operatorname{Cov}U)^{-1}U$ be "$F$ conditioned to have a singular zero at $0$" (a singular zero is a common zero of the function and its gradient). (LU) means: almost surely, for each sign, no two different unbounded components of $Z(G\pm\varepsilon p)$ pass near $0$, for $p$ with compact support, $p(0)>0$, and small $\varepsilon>0$. (Precise form: Definition 5.2, Lemma 5.3(c).)

> **Theorem 3.** Let $F$ be a stationary Gaussian field on $\mathbb R^m$, $m\ge2$, with $C^3$ paths, whose spectral measure $\rho$ satisfies $\rho\ge\varepsilon\mathbf 1_Od\xi$ for some $\varepsilon>0$ and some non-empty open set $O$. Then $F$ has the property (LU).

> **Corollary 4.** (a) Let $f_n$ be Kostlan's ensemble of degree $n$ on $\mathbb S^m$, $m\ge2$. Then $n^{-m/4}(N(f_n)-\mathbb EN(f_n))\Rightarrow\mathcal N(0,2|\mathbb S^m|\sigma_{BF}^2(m))$. The number $N_n$ of the components of $Z(f_n)$ in $\mathbb{RP}^m$ satisfies $n^{-m/4}(N_n-\mathbb EN_n)\Rightarrow\mathcal N(0,\frac12|\mathbb S^m|\sigma_{BF}^2(m))$, along all $n$.
> (b) Let $\mathcal X$ be a real projective manifold of complex dimension $m\ge2$ with real locus $\mathbb R\mathcal X\ne\emptyset$, $(\mathcal L,h)$ a real Hermitian line bundle with positive curvature, $s_d$ the standard Gaussian vector of $\mathbb RH^0(\mathcal X,\mathcal L^d)$ and $N_d$ the number of components of $Z(s_d)\cap\mathbb R\mathcal X$. Then $d^{-m/4}(N_d-\mathbb EN_d)\Rightarrow\mathcal N(0,\operatorname{vol}(\mathbb R\mathcal X)\sigma_{BF}^2(m))$ (volume for the curvature metric).
> Here $\sigma_{BF}^2(m)>0$ is the constant of the Bargmann–Fock field. The same holds for the numbers of nodal domains.

> **Corollary 5 (spectral multipliers, sharp cut-offs included).** Let $(X,g)$ be a closed connected Riemannian manifold of dimension $m\ge2$, $V_0\in C^\infty(X)$ real, $P=-\Delta_g+V_0$, $P\varphi_j=\mu_j\varphi_j$ a real orthonormal eigenbasis, $c\ge1$ a constant with $V_0+c\ge1$, $\tau_j=(\mu_j+c)^{1/2}$, and $\xi_j$ i.i.d. standard normal variables. Let $\chi_T:[0,\infty)\to\mathbb R$, $T\ge1$, vanish outside $[0,A]$, with $\sup|\chi_T|\le A$ and total variation $\le A$, and let $\chi_T\to\chi$ almost everywhere as $T\to\infty$, where $\chi$ does not vanish almost everywhere. Let $f_T=\sum_j\chi_T(\tau_j/T)\,\xi_j\varphi_j$. Then there is $\sigma_\chi^2>0$, depending only on $m$ and $\chi$, with
> $$\operatorname{Var}N(f_T)\sim\sigma_\chi^2\operatorname{vol}(X)\,T^m,\qquad T^{-m/2}(N(f_T)-\mathbb EN(f_T))\Rightarrow\mathcal N(0,\sigma_\chi^2\operatorname{vol}(X)).$$
> In particular this holds for the band-limited ensembles $f_T=\sum_{\alpha^2T^2\le\mu_j\le T^2}\xi_j\varphi_j$, $0\le\alpha<1$ (with or without the negative eigenvalues if $\alpha=0$). The same is true for the number of nodal domains.

> **Corollary 6 (random trigonometric polynomials).** Let $m\ge2$ and let $\chi:\mathbb R^m\to\mathbb R$ be even, bounded, with compact support, continuous almost everywhere, not zero almost everywhere. Let $f_L(x)=\sum_{k\in\mathbb Z^m}\chi(k/L)(\xi_k\cos k\cdot x+\eta_k\sin k\cdot x)$ on $\mathbb T^m=\mathbb R^m/2\pi\mathbb Z^m$, with i.i.d. standard normal $\xi_k,\eta_k$. Then $\operatorname{Var}N(f_L)\sim\sigma^2L^m$ with $\sigma^2>0$, and $L^{-m/2}(N(f_L)-\mathbb EN(f_L))\Rightarrow\mathcal N(0,\sigma^2)$. In particular this holds for the frequencies in the cube $|k|_\infty\le L$ and in the ball $|k|\le L$. The same is true for the number of nodal domains.

### Claim ledger

| # | Claim | Where | Tag |
|---|---|---|---|
| 1 | Lemma 2.1: reduction to finite-dimensional ensembles with full two-point rank | §2 | [proved] |
| 2 | Structure of $N$ on the coefficient space, variance identity | §3 | [proved], from the verified file [BU] |
| 3 | Theorem 1 | §4 | [proved] |
| 4 | Lemmas 5.1–5.4: local jump, good event, localisation, coverings | §5 | [proved] |
| 5 | Lemma 6.1: convergence of the conditioned local fields | §6 | [proved] |
| 6 | Lemmas 7.1–7.3: the smoothed count and its gradient | §7 | [proved] |
| 7 | Lemmas 8.1–8.4: operators, approximation by functions of finitely many values, odd functions | §8 | [proved] |
| 8 | Theorem 2 | §9, §10 | [proved]; $\sigma^2>0$ by Theorem 8 of `constructor_A2.md` (for the ensembles of Corollaries 4, 5 with $\chi_T=\mathbf 1_{[\alpha,1]}$ and 6 with cubes and balls also by verified items of the sheet) |
| 9 | Theorem 3 | §11 | [proved] |
| 10 | Corollaries 4–6 | §12 | [proved] from the kernel estimates of the verified files [AV], [BV], [BL] |

---

## 1. Conventions

$C,c$ are positive constants depending on $X$, $A$, $a$ (and on the quantities in brackets or subscripts), not on $L$, on points or on frames. $L_0$ is a large constant of this kind; always $L\ge L_0$, in particular $\varrho_0L\ge10$. In the chart $E_p$ the metric $L^2g$ differs from the Euclidean one by at most $C|v|^2L^{-2}$, with all derivatives small as well; so for $L\ge L_0$ and $|v|\le4$ the scaled jets at $E_p(v)$ computed in the chart $E_p$ or in the chart at the point $E_p(v)$ itself differ by a linear map that is close to an orthogonal one. We use this without comment. $B_r$ is the open ball of radius $r$ about $0$ in $\mathbb R^m$.

*Bulinskaya's lemma* [AT, Lemma 11.2.10]: a $C^1$ random field with values in $\mathbb R^{n+1}$ on a compact set of dimension $n$ whose one-point densities are bounded near $0$ has almost surely no zero.

*Kac–Rice bound.* If $Y$ is a Gaussian field on a compact set $T\subset\mathbb R^n$ with values in $\mathbb R^n$, $C^1$ paths and non-degenerate $Y(t)$, then $\mathbb E\#\{t:Y(t)=0\text{ non-degenerate}\}\le\int_T\mathbb E[|\det Y'(t)|\,|\,Y(t)=0]\,p_{Y(t)}(0)\,dt$, with equality and almost surely only non-degenerate zeros if the paths are $C^2$ [AW, Theorems 6.2, 6.4, Proposition 6.5]. The formula with marks (the number of zeros replaced by a sum of values $\ge0$ of a Borel functional of the field and the zero) holds in the same way.

*Isotopy principle.* If $g_\theta$, $\theta\in[0,1]$, is a $C^1$ path of $C^2$ functions on a neighbourhood of a compact manifold with boundary $D$, and for no $\theta$ the functions $g_\theta|_D$ and $g_\theta|_{\partial D}$ have a singular zero, then the sets $Z(g_\theta)\cap D$ are the images of $Z(g_0)\cap D$ under an isotopy of $D$ that preserves $\partial D$ (Ehresmann's theorem with boundary, proof in [KV, Lemma 3.5′.E]). $D$ may be cut along finitely many disjoint hypersurfaces on which $g_\theta$ has no singular zero either; the isotopy then preserves them. The isotopies carry the sets $\{g_\theta>0\}$ along.

Verified files used: [BU] = `targets/bandlimited-variance-upper/constructor_A.md`; [BV] = `targets/bandlimited-variance/constructor_A.md`; [BL] = `targets/bandlimited-variance-lebesgue/constructor_A.md`; [KV] = `targets/kostlan-variance/constructor_A.md`; [KVL] = `targets/kostlan-variance-limit/constructor_A.md`; [AV] = `targets/algebraic-variance/constructor_A.md`.

---

## 2. Reduction to finite-dimensional ensembles

A *nice* section is $f=\sum_{i\le D}\xi_iY_i$ with i.i.d. standard normal $\xi_i$ and $C^\infty$ sections $Y_i$ such that

**(FR)** for all $p\ne q$ in $X$ the Gaussian vector $(U_L(p),U_L(q))$ is non-degenerate.

**Lemma 2.1.** Let $k\ge3$ and let $f_L$ satisfy $(\mathrm S1)_k$ and $(\mathrm S2)$; fix $L$. There are nice sections $f^{(n)}$, $n\ge1$, on one probability space with $f_L$, such that for $n\ge n_0$ they satisfy $(\mathrm S1)_k$ and $(\mathrm S2)$ with $2A$ and $a/2$, their Bessel constants are at most $3B_L+1$, their covariances converge uniformly on $X\times X$ to that of $f_L$, with the derivatives of order $\le k$ in each variable, and almost surely $N(f^{(n)})=N(f_L)$ for all large $n$.

*Proof.* Let $(h_i)$ be an orthonormal basis of $\mathcal H_L$. As the kernel is $C^{k,k}$, $h_i\in C^k$ and $\sum_i|\partial^\alpha h_i|^2=\mathbb E|\partial^\alpha f_L|^2$ for $|\alpha|\le k$ in local charts; the partial sums are continuous and increase to a continuous function, so by Dini's theorem the convergence is uniform on $X$. By Kolmogorov's criterion $f_L$ is a random element of $C^{k-1}(X)$, so $f_L=\sum\xi_ih_i$ with convergence in $C^{k-1}(X)$ almost surely (Itô–Nisio). Let $\mathcal S$ be a finite-dimensional space of $C^\infty$ sections with basis $P_1,\dots,P_{b}$ such that for $p\ne q$ the 1-jets at $p$ and $q$ of the elements of $\mathcal S$ are arbitrary. (Embed $X$ in some $\mathbb R^M$ and take finitely many smooth sections $s_1,\dots,s_r$ without common zero. The polynomials $P$ of degree $\le3$ on $\mathbb R^M$ have arbitrary 1-jets at two distinct points. Let $\mathcal S$ be the span of all $Ps_i$. For $p\ne q$ a combination $s$ of the $s_i$ does not vanish at $p$ and $q$, and the 1-jets of $Ps$ are arbitrary.) Choose $C^\infty$ sections $h_i^{(n)}$ with $\|h_i^{(n)}-h_i\|_{C^k}\le2^{-n-i}$ and put
$$f^{(n)}=\sum_{i\le n}\xi_ih_i^{(n)}+\tfrac1n\sum_{j\le b}\xi_j'P_j .$$
The covariance of $(U(p),U(q))$ for $f^{(n)}$ is at least that of the second sum, so (FR) holds. By the uniform convergence of $\sum_i|\partial^\alpha h_i|^2$ and the Cauchy–Schwarz inequality the kernels converge uniformly with all derivatives of order $\le k$ in each variable; this gives $(\mathrm S1)_k$, $(\mathrm S2)$. *Bessel constants:* an element of the reproducing kernel space of $f^{(n)}$ of norm $\le1$ is $\sum_{i\le n}c_ih_i+\sum_{i\le n}c_i(h_i^{(n)}-h_i)+\frac1n\sum_jc_j'P_j$ with $|c|^2+|c'|^2\le1$. The first sum has norm $\le1$ in $\mathcal H_L$; the other two terms tend to $0$ uniformly on $X$ as $n\to\infty$, uniformly in $c,c'$, and a separated set has a bounded number of elements for fixed $L$. Finally $f^{(n)}\to f_L$ almost surely in $C^1(X)$, and by Bulinskaya's lemma $f_L$ has almost surely no singular zero. So for large $n$ the segment from $f_L$ to $f^{(n)}$ contains no section with a singular zero, and $N(f^{(n)})=N(f_L)$. $\square$

**Lemma 2.2.** Let $Z_n\ge0$ be random variables, $Z_n\to Z$ almost surely, $Z<\infty$, and $\operatorname{Var}\min(Z_n,K)\le v$ for all $n$ and $K$. Then $\sup_n\mathbb EZ_n^2<\infty$, $\sup_n\operatorname{Var}Z_n\le v$, $\mathbb EZ_n\to\mathbb EZ$ and $\operatorname{Var}Z\le\liminf_n\operatorname{Var}Z_n$.

*Proof.* Choose $t$ with $\mathbb P(Z\le t)>\frac12$; then $\mathbb P(Z_n\le t+1)>\frac12$ for $n\ge n_0$. By Chebyshev's inequality for $\min(Z_n,K)$, $\mathbb E\min(Z_n,K)\le t+1+(2v)^{1/2}$ for all $K\ge t+1$ and $n\ge n_0$. So $\mathbb EZ_n^2\le v+(t+1+(2v)^{1/2})^2$. (For the finitely many other $n$ argue in the same way with $Z_n$ in place of $Z$.) The rest is uniform integrability and Fatou's lemma. $\square$

---

## 3. The count as a function on the coefficient space

Let $f=\sum_{i\le D}\xi_iY_i$ be nice and $f_\xi=\sum\xi_iY_i$ for $\xi\in\mathbb R^D$. For $p\in X$ let $\mathcal M(p)\xi=U_\xi(p)$ be the scaled 1-jet of $f_\xi$ at $p$, $A(p)=\mathcal M(p)\mathcal M(p)^T=\operatorname{Cov}U_L(p)$, $L_p=\ker\mathcal M(p)$ (dimension $D-m-1$), $H_\xi(p)$ the scaled Hessian at $p$, and $Y(p)\in\mathbb R^D$ the vector with $\langle\xi,Y(p)\rangle=\langle f_\xi(p),e_p(p)\rangle$; so $\langle Y(p),Y(q)\rangle=K_L(p,q)$. The space $\mathcal H_L$ consists of the $f_\xi$, and $\|f_\xi\|\le|\xi|$. $\mathsf X\sim\mathcal N(0,I_D)$ denotes the coefficient vector. Let $C_0(\xi)$ be the set of the singular zeros of $f_\xi$, $\Delta=\{\xi:C_0(\xi)\ne\emptyset\}$ and $\Delta_{reg}$ the set of $\xi\in\Delta$ with exactly one singular zero $p(\xi)$, $\det H_\xi(p(\xi))\ne0$. $\mathcal H^{D-1}$ is the Hausdorff measure.

Let $\pi:\tilde X\to X$ be a covering with $n_0$ sheets, $N_1(\xi)$ the number of components of $Z(f_\xi)$ and $N_\pi(\xi)$ the number of components of $\pi^{-1}(Z(f_\xi))$. In Sections 3, 4 and 7–10 $N$ denotes one of the three functions $N_1$, $N_\pi$, $n_0N_1-N_\pi$, and $n_N=1,\ n_0,\ 0$ respectively. Constants may depend on $n_0$.

**Proposition 3.1.** (a) $\Delta$ is closed and a Lebesgue null set, $N$ is finite and locally constant on $\mathbb R^D\setminus\Delta$. (b) $\Delta_{reg}$ is a $C^\infty$ hypersurface, relatively open in $\Delta$, with unit normal $\mathbf v(\xi)=Y(p(\xi))/|Y(p(\xi))|$; $\mathcal H^{D-1}(\Delta\setminus\Delta_{reg})=0$ and $\mathcal H^{D-1}(\Delta\cap B_r)\le C_fr^{D-1}$. (c) Near $\xi_0\in\Delta_{reg}$ the function $N$ takes one value $N_+$ on the side to which $\mathbf v$ points and one value $N_-$ on the other side, and $|N_+-N_-|\le2n_0$. (d) For every Borel function $g\ge0$
$$\int\sum_{p\in C_0(\xi)}g(p,\xi)\,d\mathcal H^{D-1}(\xi)=\int_X\int_{L_p}g(p,\xi)\,|\det H_\xi(p)|\Big(\frac{K_L(p,p)}{\det A(p)}\Big)^{1/2}d\mathcal H^{D-m-1}(\xi)\,dV_L(p).\tag{3.1}$$

*Proof.* These are Lemmas 3.1, 3.2, 3.4, 3.5 and Corollary 3.3 of [BU]. Their proofs use only that $X$ is compact, the $Y_i$ are smooth, $\mathcal M(p)$ has rank $m+1$ for all $p$, and (FR); they are local on $X$, so that sections of $\ell_L$ are treated in local unit frames, whose change of sign changes neither $\Delta$ nor (3.1), and changes $Y(p)$ to $-Y(p)$. In (c), for a covering, $f_\xi\circ\pi$ passes $n_0$ singular zeros at once, one in each of the $n_0$ disjoint copies of a small ball around $p(\xi_0)$; switching one Morse ball changes the number of components by at most $1$ ([BU, Lemma 3.5, Step 4]), and the $n_0$ balls are switched one after the other. $\square$

For $p\in X$ and $\xi\in L_p$ let
$$j_p(\xi)=\lim_{\varepsilon\downarrow0}\big[N(\xi+\varepsilon Y(p))-N(\xi-\varepsilon Y(p))\big]\ \text{ if }\xi\in\Delta_{reg},\qquad j_p(\xi)=0\ \text{ otherwise}.$$
If $\xi\in\Delta_{reg}\cap L_p$, then $C_0(\xi)=\{p\}$, and $j_p(\xi)=N_+-N_-$, $|j_p|\le2n_0$. The vector $j_p(\xi)Y(p)$ does not depend on the choice of $e_p$. Since $N(-\xi)=N(\xi)$, $j_p(-\xi)=-j_p(\xi)$. By (3.1) with $g=\mathbf 1_{\Delta\setminus\Delta_{reg}}$: *for almost every $p\in X$ and almost every $\xi\in L_p$, $\det H_\xi(p)=0$ or $\xi\in\Delta_{reg}$.* (3.2)

For $0\le t\le1$ let $\mathsf X^t=t\mathsf X+(1-t^2)^{1/2}\mathsf X'$ with an independent copy $\mathsf X'$ of $\mathsf X$; for $t<1$ let $\gamma_t$ be the density of $(\mathsf X,\mathsf X^t)$. For $K\in\mathbb N$ let $\tau_K(x)=\max(-K,\min(x,K))$, $N_K=\tau_K(N)$, $\Phi_K(t)=\mathbb E[N_K(\mathsf X)N_K(\mathsf X^t)]$.

**Proposition 3.2.** $\Phi_K$ is continuous on $[0,1]$ and non-decreasing, $\operatorname{Var}N_K(\mathsf X)=\Phi_K(1)-\Phi_K(0)=\int_0^1\Phi_K'(t)\,dt$, and for $0<t<1$
$$\Phi_K'(t)=\iint_{\Delta_{reg}\times\Delta_{reg}}J_K(\xi)J_K(\eta)\langle\mathbf v(\xi),\mathbf v(\eta)\rangle\gamma_t(\xi,\eta)\,d\mathcal H^{D-1}(\xi)\,d\mathcal H^{D-1}(\eta),\qquad J_K=\tau_K(N_+)-\tau_K(N_-).$$

*Proof.* [BU, Lemma 3.6 and Theorem 3.7]; there $|J_K|\le1$, here $|J_K|\le2n_0$, which changes nothing: the proofs use only that $N_K$ is bounded, locally constant off $\Delta$, with bounded jumps across $\Delta_{reg}$, and Proposition 3.1(a), (b). ($\mathbb EN^2<\infty$ is used in [BU] only for the limit $K\to\infty$, which is not claimed here.) $\square$

---

## 4. Proof of Theorem 1

Let $f=f_L$ be nice with $(\mathrm S1)_3$ and $(\mathrm S2)$. For $p\ne q$ and $0<t<1$ let
$$\mathsf p_t(p,q)=\frac{\mathbb E\big[|\det H_{\mathsf X}(p)|\,|\det H_{\mathsf X^t}(q)|\ \big|\ U_{\mathsf X}(p)=0,U_{\mathsf X^t}(q)=0\big]}{(2\pi)^{m+1}(\det\Sigma_t(p,q))^{1/2}},\qquad\Sigma_t(p,q)=\begin{pmatrix}A(p)&tJ_L(p,q)\\tJ_L(p,q)^T&A(q)\end{pmatrix}.$$
Let $g_{1-t}$ be the density of $\mathcal N(0,(1-t)I_D)$ and let $\mathsf Z\sim\mathcal N(0,I_D)$. For a Borel set $Q\subset X$ let
$$\mathsf m_Q(\mathsf Z)=\int_{\{\xi\in\Delta_{reg}:\,p(\xi)\in Q\}}|Y(p(\xi))|^{-1}g_{1-t}(\xi-t^{1/2}\mathsf Z)\,d\mathcal H^{D-1}(\xi).$$

**Lemma 4.1.** For $0<t<1$: $\Phi_K'(t)=\mathbb E|\mathcal V(\mathsf Z)|^2$ with $\mathcal V(\mathsf Z)=\int_{\Delta_{reg}}J_K(\xi)\mathbf v(\xi)g_{1-t}(\xi-t^{1/2}\mathsf Z)\,d\mathcal H^{D-1}(\xi)\in\mathbb R^D$, and $\mathbb E\,\mathsf m_Q(\mathsf Z)^2\le\iint_{Q\times Q}\mathsf p_t\,dV_LdV_L$.

*Proof.* If $\mathsf Z,\mathsf X_1,\mathsf X_2$ are independent standard normal vectors, $(t^{1/2}\mathsf Z+(1-t)^{1/2}\mathsf X_1,\,t^{1/2}\mathsf Z+(1-t)^{1/2}\mathsf X_2)$ has the density $\gamma_t$. So $\gamma_t(\xi,\eta)=\mathbb E[g_{1-t}(\xi-t^{1/2}\mathsf Z)g_{1-t}(\eta-t^{1/2}\mathsf Z)]$. This gives the first claim by Proposition 3.2 (all integrals converge absolutely by Proposition 3.1(b)), and
$$\mathbb E\,\mathsf m_Q^2=\iint_{p(\xi),p(\eta)\in Q}|Y(p(\xi))|^{-1}|Y(p(\eta))|^{-1}\gamma_t(\xi,\eta)\,d\mathcal H^{D-1}d\mathcal H^{D-1}.$$
Apply (3.1) in $\xi$ and in $\eta$; since $|Y(p)|=K_L(p,p)^{1/2}$, the factor in (3.1) becomes $|\det H_\xi(p)|(\det A(p))^{-1/2}$, and by Gaussian disintegration on $L_p\times L_q$ ([BU, proof of Proposition 3.8]) the result is $\iint_{Q\times Q}\mathsf p_t$. $\square$

**Lemma 4.2.** There are $C$ and $\delta_0\in(0,1)$ such that for $L\ge L_0$ and $0<t<1$: if $0<d_L(p,q)\le\delta_0$, then $\mathsf p_t(p,q)\le C(1-t^2)^{-1/2}\big(1-t^2+ct^2d_L(p,q)^2\big)^{-m/2}$; and if $Q$ has $d_L$-diameter $\le\delta_0$, then $\mathbb E\,\mathsf m_Q(\mathsf Z)^2\le\omega(t):=C(1-t)^{-1/2}\log\frac e{1-t}$.

*Proof.* The conditional expectation in $\mathsf p_t$ is at most $C$, since conditioning does not increase the variances of the entries of the Hessians ([BU, Lemma 4.3]). Let $\rho_1\ge\dots\ge\rho_{m+1}$ be the singular values of $A(p)^{-1/2}J_L(p,q)A(q)^{-1/2}$ (the canonical correlations). Then $\det\Sigma_t=\det A(p)\det A(q)\prod_i(1-t^2\rho_i^2)$ ([BU, Lemma 4.1]). By [BU, Proposition 4.5] $1-\rho_2^2\ge c\,d_L(p,q)^2$ for $d_L(p,q)\le\delta_0$; so $\prod_i(1-t^2\rho_i^2)\ge(1-t^2)(1-t^2+ct^2d_L^2)^m$. The proof there: write $q=E_p(w)$; for $v\in\mathbb R^m$, $v\cdot\nabla F_{L,p}(w)=v\cdot\nabla F_{L,p}(0)+\partial_w\partial_vF_{L,p}(0)+R$, where $\|R\|_{L^2}\le C|w|^2|v|$ by $(\mathrm S1)_3$, and the conditional variance of the second term given $U_L(p)$ is at least $a^2|w|^2|v|^2$ by $(\mathrm S2)$; so the conditional variance of $v\cdot\nabla F_{L,p}(w)$ given $U_L(p)$ is at least $\frac14a^2|w|^2|v|^2$ if $|w|\le\delta_0$, and $1-\rho_2^2$ is at least the minimum of the quotient of the conditional and the unconditional variance over the $m$-dimensional space of these functionals (Courant–Fischer). For the second claim use Lemma 4.1: with $\varepsilon=1-t^2$
$$\mathbb E\,\mathsf m_Q^2\le C\varepsilon^{-1/2}\int_0^{\delta_0}(\varepsilon+ct^2\varrho^2)^{-m/2}\varrho^{m-1}d\varrho .$$
For $t\le\frac12$ this is bounded. For $t\ge\frac12$ split the integral at $\varrho=\varepsilon^{1/2}$: it is at most $C+C\log^+(1/\varepsilon)$. $\square$

**Proof of Theorem 1.** Let $X=\bigsqcup_aQ_a$ be a partition into Borel sets with $d_L$-diameter $\le\delta_0$ and $V_L(Q_a)\ge c$ (Voronoi cells of a maximal $\frac{\delta_0}4$-separated set); there are at most $CL^m$ of them. Choose $c_a\in Q_a$. For each $a$ there are at most $C$ indices $a'$ with $d_L(c_a,c_{a'})<1$; so the points $c_a$ can be distributed into $C$ separated sets, and
$$\sum_a\sup_{Q_a}|h|^2\le CB_L\|h\|^2\qquad(h\in\mathcal H_L).\tag{4.1}$$
Let $f_L$ be nice. For $h\in\mathbb R^D$, $|h|\le1$, we have $\langle h,\mathbf v(\xi)\rangle=\pm f_h(p(\xi))/|Y(p(\xi))|$, where $f_h\in\mathcal H_L$ and $\|f_h\|\le1$. So by (4.1)
$$|\langle h,\mathcal V(\mathsf Z)\rangle|\le2n_0\sum_a\sup_{Q_a}|f_h|\ \mathsf m_{Q_a}(\mathsf Z)\le C\,B_L^{1/2}\Big(\sum_a\mathsf m_{Q_a}(\mathsf Z)^2\Big)^{1/2}.$$
Take the supremum over $h$ and use Lemmas 4.1 and 4.2: for all $K$ and $0<t<1$
$$0\le\Phi_K'(t)=\mathbb E|\mathcal V(\mathsf Z)|^2\le C\,B_L\sum_a\mathbb E\,\mathsf m_{Q_a}(\mathsf Z)^2\le C\,B_L\,L^m\,\omega(t).\tag{4.2}$$
Since $\int_0^1\omega<\infty$, $\operatorname{Var}N_K(\mathsf X)\le v:=CB_LL^m$ for every $K$. In general, by Lemma 2.1 this holds for $N_K(f^{(n)})$ with constants independent of $n$ and $K$ ($B_L\ge a^2$, take $h=K_L(p,\cdot)$), and $N(f^{(n)})\to N(f_L)$. Lemma 2.2 gives the theorem. $\square$

*Remarks.* (1) The bound (4.2) holds for all three counts of Section 3; for $n_0N_1-N_\pi$ the second moment is finite because it is finite for $N_1$ and $N_\pi$. The number of nodal domains differs from $N_1$ by a bounded amount (Section 9.4). (2) The proof works at every level $\ell$ (consider $f_L-\ell$). For the random plane wave in $\mathbb R^2$, restricted to a disc of radius $R$, the corresponding constant is $B\asymp R$, and $BR^2=R^3$ is the exact order of the variance at the levels $\ell$ with $\ell\nu'(\ell)\ne0$ (sheet N225). So in this generality the bound cannot be improved.

**Lemma 4.3.** (a) Let $f_L$ be nice. For $\varphi\in L^2(X,dV_L;\ell_L)$, $\big|\int_X\varphi Y\,dV_L\big|^2=\iint K_L(p,q)\varphi(p)\varphi(q)dV_LdV_L\le CB_L\|\varphi\|_{L^2(dV_L)}^2$ (in frames; the integrands do not depend on them).
(b) Under $(\mathrm S1)_3$, $(\mathrm S3)$: $\lim_{b\to\infty}\limsup_{L\to\infty}\sup\{|J_L(p,q)|:d_L(p,q)\ge b\}=0$; $\eta_L(0)\le A^2B_L$; and $\int_{d_L(p,q)\ge b}|K_L(p,q)|^2dV_L(q)\le C\eta_L(b-1)$ for $b\ge1$.
(c) The condition on integrable correlations in the remark after the hypotheses implies $(\mathrm S3)$ and $(\mathrm S5)$.
(d) Under $(\mathrm S1)_3$, $(\mathrm S2)$, $(\mathrm S3)$(i), for nice $f_L$, $0<s<1$ and all $K$: $\Phi_K(1)-\Phi_K(s)\le L^m\delta(s)$ with $\delta(s)=C\int_s^1\omega(t)dt\to0$ as $s\to1$, $C$ independent of $L,K,s$.

*Proof.* (a) $|\int\varphi Y|=\sup_{|h|\le1}\int\varphi f_h\,dV_L\le\sup_h\sum_a\sup_{Q_a}|f_h|\int_{Q_a}|\varphi|dV_L$; use (4.1) and $V_L(Q_a)\le C$. (b) By (ii) for sets $\mathcal P$ with one element, $\sup\{|K_L(p,q)|:d_L(p,q)\ge b\}$ is small for large $b$ and $L$; by $(\mathrm S1)_3$ and the interpolation inequalities for derivatives the same is true for $J_L$. For $\eta_L(0)$ take $h=K_L(p,\cdot)$, $\|h\|^2=K_L(p,p)\le A^2$. The last claim follows with a maximal separated set $\mathcal P$. (c) Let $h\in\mathcal H_L$, $\|h\|\le1$, $\mathcal P$ separated and $q_p$, $p\in\mathcal P$, points with $d_L(p,q_p)\le1$. Then $\sum_p|h(q_p)|^2=\sup_{|c|=1}(\sum_pc_ph(q_p))^2$ is at most the norm of the matrix $(K_L(q_p,q_{p'}))_{p,p'\in\mathcal P}$, hence at most $\sup_p\sum_{p'}|K_L(q_p,q_{p'})|\le C\sup_p\int_XK_L^*(p,q)dV_L(q)$. This gives (i), and (ii) is similar since $K_L^*$ is bounded. By Fatou's lemma $k_p\in L^1(\mathbb R^m)$; so $\rho_p$ has a continuous density, which is not $0$ identically because $k_p(0)>0$. (d) is (4.2). $\square$

---

## 5. The local jump

**Lemma 5.1.** Let $R>0$ and let $g\in C^3(\bar B_R)$ satisfy $g(0)=0$, $\nabla g(0)=0$. Call $g$ *$R$-regular* if $D^2g(0)$ is invertible, $g$ has no singular zero in $\bar B_R\setminus\{0\}$, and $g|_{\partial B_R}$ has no singular zero. For an $R$-regular $g$ there is $r_g>0$ with the following property. Let $0<r\le r_g$ and let $p\in C^2(\bar B_R)$ with $p(0)>0$. For all sufficiently small $\varepsilon>0$ (depending on $g,r,p$) $g\pm\varepsilon p$ has no singular zero in $\bar B_R$, on $\partial B_R$ and on $\partial B_r$, and the numbers
$$a_R^\pm(g)=\#\{\text{components of }Z(g\pm\varepsilon p)\cap\bar B_R\text{ that meet }\bar B_r\text{ and do not meet }\partial B_R\},$$
$$b_R^\pm(g)=\#\{\text{components of }Z(g\pm\varepsilon p)\cap\bar B_R\text{ that meet both }\bar B_r\text{ and }\partial B_R\}$$
do not depend on $r,p,\varepsilon$. We have $a_R^\pm+b_R^\pm\le2$. The set of the $R$-regular functions is open in $\{g\in C^3(\bar B_R):g(0)=0,\nabla g(0)=0\}$ with respect to the $C^2$ norm, and $a_R^\pm,b_R^\pm$ are locally constant on it.

*Proof.* Let $\lambda$ be the smallest singular value of $D^2g(0)$ and choose $r_g<R$ with $\|D^2g(x)-D^2g(0)\|\le c_0\lambda$ for $|x|\le r_g$, where $c_0=c_0(m)$ is small. *Spheres.* If $0<|x|\le r_g$, $g(x)=0$ and the tangential part of $\nabla g(x)$ vanishes, then $\nabla g(x)=\mu x$ and $\mu|x|^2=x\cdot\nabla g(x)=x\cdot\nabla g(x)-2g(x)=O(c_0\lambda|x|^2)$ by Taylor's formula; so $|\nabla g(x)|\le Cc_0\lambda|x|$, but $|\nabla g(x)|\ge(1-c_0)\lambda|x|$, a contradiction for small $c_0$. So $Z(g)\setminus\{0\}$ is transversal to all spheres $\partial B_{r'}$, $r'\le r_g$. *No singular zero.* On $\bar B_{r_g}$ the gradient of $g\pm\varepsilon p$ is injective for small $\varepsilon$, its zero $x_\varepsilon$ (if any) has $|x_\varepsilon|\le C\varepsilon$, and $(g\pm\varepsilon p)(x_\varepsilon)=\pm\varepsilon p(0)+O(\varepsilon^2)\ne0$. On $\bar B_R\setminus B_{r_g}$ and on the spheres use compactness. *Independence.* Two choices $(p_0,\varepsilon_0)$, $(p_1,\varepsilon_1)$ with the same $r$ are joined by the path $\varepsilon_\theta p_\theta$, $p_\theta=(1-\theta)p_0+\theta p_1$, after both $\varepsilon_i$ have been decreased (which is itself such a path); $p_\theta(0)>0$, and for small $\varepsilon$ all statements hold uniformly in $\theta$. By the isotopy principle on $\bar B_R$, cut along $\partial B_r$, the numbers agree. For $r'<r\le r_g$: by transversality every component of $Z(g)\cap(\bar B_r\setminus B_{r'})$ meets $\partial B_{r'}$ (flow towards $0$ along $Z(g)$), and by the isotopy principle the same holds for $g\pm\varepsilon p$ with small $\varepsilon$; so a component meets $\bar B_r$ if and only if it meets $\bar B_{r'}$. *At most two.* By the Morse lemma $Z(g\pm\varepsilon p)\cap\bar B_r$ has at most two components for small $r$ and $p\equiv1$. *Stability.* If $g_n\to g$ in $C^2(\bar B_R)$ in the given space, then for large $n$ the same $r_g$ works for $g_n$ (with $2c_0$ in place of $c_0$), $g_n$ is $R$-regular, one $\varepsilon$ serves for all large $n$, and $Z(g_n\pm\varepsilon p)$ is isotopic to $Z(g\pm\varepsilon p)$ by the isotopy principle. $\square$

**Definition 5.2.** $\mathsf{Good}_R$ is the set of the $R$-regular $g$ with $b_R^+(g)\le1$ and $b_R^-(g)\le1$. $\mathsf j_R(g)=a_R^+(g)-a_R^-(g)$ if $g\in\mathsf{Good}_R$, and $\mathsf j_R(g)=0$ otherwise. A stationary Gaussian field $F$ with non-degenerate $U=(F(0),\nabla F(0))$ and $C^3$ paths has the property **(LU)** if $\mathbb P(G\in\mathsf{Good}_R)\to1$ as $R\to\infty$, where $G=F-\mathbb E[F(\cdot)U^T](\operatorname{Cov}U)^{-1}U$.

By Lemma 5.1, $\mathsf{Good}_R$ is open and $\mathsf j_R$ is locally constant on the set of the $R$-regular functions, both in the $C^2$ topology; $|\mathsf j_R|\le2$. Since $a_R^\pm(-g)=a_R^\mp(g)$ and $b_R^\pm(-g)=b_R^\mp(g)$, $\mathsf j_R(-g)=-\mathsf j_R(g)$.

**Lemma 5.3 (dependence on $R$).** Let $R<R'$ and let $g$ be $R$- and $R'$-regular. (a) If $b_{R'}^\pm(g)\ge2$, then $b_R^\pm(g)\ge2$. (b) If $g\in\mathsf{Good}_R$, then $g\in\mathsf{Good}_{R'}$ and $\mathsf j_{R'}(g)=\mathsf j_R(g)$. (c) Let $F$ be as in Definition 5.2 and suppose that $G$ is almost surely $R$-regular for each fixed $R$. Then (LU) holds if and only if almost surely, for each sign, no two different unbounded components of $Z(G\pm\varepsilon p)$ meet $\bar B_r$ ($r\le r_G$, $p$ compactly supported with $p(0)>0$, $\varepsilon$ small).

*Proof.* Let $Z_\pm=Z(g\pm\varepsilon p)$. (*) *A component $C$ of $Z_\pm\cap\bar B_{R}$ that meets $\bar B_r$ meets $\partial B_R$ if and only if it contains a component of $Z_\pm\cap(\bar B_R\setminus B_r)$ that meets both boundary spheres:* take a path in $C$ from $\bar B_r$ to $\partial B_R$ after its last visit to $\bar B_r$. Call these components *arms* (from $r$ to $R$). By the isotopy principle on $\bar B_R\setminus B_r$, there is a natural bijection between the arms of $Z_+$ and of $Z_-$, compatible with the connections in $\bar B_{R'}\setminus B_r$.
(a) Two different components of $Z_\pm\cap\bar B_{R'}$ that meet $\bar B_r$ and $\partial B_{R'}$ contain, by (*), arms from $r$ to $R'$, hence arms from $r$ to $R$; these lie in different components of $Z_\pm\cap\bar B_R$. (b) The first claim is (a). The components counted by $a_R^\pm$ are also counted by $a_{R'}^\pm$. If $b_R^+=0$, there is no arm from $r$ to $R$, so $b_R^-=0$, and all components near $0$ are counted by $a_R^\pm$. Let $b_R^+=1$. Then there are arms from $r$ to $R$, so $b_R^-=1$. The component $C_\pm$ counted by $b_R^\pm$ contains all arms from $r$ to $R$. Let $C'_\pm\supset C_\pm$ be the component of $Z_\pm\cap\bar B_{R'}$. By (*) it meets $\partial B_{R'}$ if and only if there is an arm from $r$ to $R'$, and this does not depend on the sign. So $a_{R'}^\pm=a_R^\pm+\mathbf 1\{\text{no arm from }r\text{ to }R'\}$. (c) Let $R_k\uparrow\infty$ be fixed. By (a) the events $\{b_{R_k}^\pm(G)\ge2\}$ decrease. If two different unbounded components meet $\bar B_r$, then all these events occur. Conversely, suppose that they all occur for one sign. $Z_\pm\cap\bar B_r$ has at most two components $P_1,P_2$; so for every $k$ they lie in different components of $Z_\pm\cap\bar B_{R_k}$, and both of these meet $\partial B_{R_k}$. So $P_1,P_2$ lie in different components of $Z_\pm$, and both are unbounded. $\square$

**Lemma 5.4 (localisation).** Let $f$ be nice, $\xi\in\Delta_{reg}$, $p=p(\xi)$, $R<\varrho_0L$, and let $g(v)=\langle f_\xi(E_pv),e_p(E_pv)\rangle$ on $\bar B_R$. If $g\in\mathsf{Good}_R$, then $j_p(\xi)=n_N\,\mathsf j_R(g)$; that is, the jumps of $N_1$, $N_\pi$, $n_0N_1-N_\pi$ are $\mathsf j_R(g)$, $n_0\mathsf j_R(g)$ and $0$.

*Proof.* It is enough to consider $N_1$ and $N_\pi$. $f_{\xi\pm\varepsilon Y(p)}=f_\xi\pm\varepsilon\,\mathbb E[f(\cdot)\langle f(p),e_p(p)\rangle]$; in the chart this is $g\pm\varepsilon p_0$ with $p_0(0)=K_L(p,p)>0$. Let $r\le r_g$ and $\varepsilon$ be small, $Z_\pm=Z(f_{\xi\pm\varepsilon Y(p)})$, $B=E_p(\bar B_r)$, $B'=E_p(\bar B_R)$. *The count $N_1$.* Outside $B$ the section $f_\xi$ has no singular zero; so by the isotopy principle on $X\setminus E_p(B_r)$, cut along $\partial B'$, there is a homeomorphism $Z_-\setminus E_p(B_r)\to Z_+\setminus E_p(B_r)$ that preserves $\partial B$ and $\partial B'$. So $Z_+$ and $Z_-$ have the same number of components that do not meet $B$, and $j_p(\xi)=c^+-c^-$, where $c^\pm$ is the number of the components of $Z_\pm$ that meet $B$. A component of $Z_\pm\cap B'$ that does not meet $\partial B'$ is a component of $Z_\pm$. So $c^\pm=a_R^\pm(g)+\mathbf 1\{b_R^\pm(g)\ge1\}$, because $b_R^\pm\le1$. By (*) in the proof of Lemma 5.3, $b_R^\pm\ge1$ if and only if there is an arm from $r$ to $R$, which does not depend on the sign. So $j_p(\xi)=a_R^+-a_R^-$.
*The count $N_\pi$.* The sets $B$, $B'$ lift to $n_0$ disjoint copies $B_i\subset B_i'$. Again $j_p(\xi)=\tilde c^+-\tilde c^-$ with the numbers $\tilde c^\pm$ of the components of $\pi^{-1}(Z_\pm)$ that meet $\bigcup B_i$. The components of $\pi^{-1}(Z_\pm)\cap B_i'$ that meet $B_i$ and not $\partial B_i'$ give $n_0a_R^\pm(g)$ components. If there is no arm, these are all. If there are arms, then for each $i$ and each sign exactly one component $\ell_i^\pm$ of $\pi^{-1}(Z_\pm)\cap B_i'$ meets $B_i$ and $\partial B_i'$, and it contains all arms in $B_i'$. The remaining components of $\pi^{-1}(Z_\pm)$ that meet $\bigcup B_i$ correspond to the classes of $\{1,\dots,n_0\}$ under the equivalence relation "$\ell_i^\pm$ and $\ell_{i'}^\pm$ are connected in $\pi^{-1}(Z_\pm)$". This relation is generated by the pairs $(i,i')$ for which an arm in $B_i'$ and an arm in $B_{i'}'$ are connected in $\pi^{-1}(Z_\pm)$ outside $\bigcup B_i$: a path that enters some $B_k$ does this through $\ell_k^\pm$, as the other components in $B_k'$ that meet $B_k$ are isolated. By the isotopy principle this does not depend on the sign. So $\tilde c^+-\tilde c^-=n_0(a_R^+-a_R^-)$. $\square$

---

## 6. The conditioned local fields

Let $(f_L)$ satisfy $(\mathrm S1)_4$, $(\mathrm S2)$, $(\mathrm S4)$, $(\mathrm S5)$. For $p\in X$ let $c_{L,p}(v)=\operatorname{Cov}(U_L(p))^{-1}\mathbb E[U_L(p)F_{L,p}(v)]\in\mathbb R^{m+1}$ and $G_{L,p}=F_{L,p}-c_{L,p}\cdot U_L(p)$. This field is independent of $U_L(p)$ and has a singular zero at $0$. In the same way define $c_p$, $G_p$ and $A_p=\operatorname{Cov}U_{F_p}(0)$ from the limit field $F_p$, $U_F(u)=(F(u),\nabla F(u))$.

**Lemma 6.1.** Let $p$ be a point as in $(\mathrm S4)$ and $(\mathrm S5)$.
(a) For every $R$, $F_{L,p}\to F_p$ in law in $C^3(\bar B_R)$, and $G_{L,p}\to G_p$ in law in $C^3(\bar B_R)$.
(b) Finitely many derivatives of $F_p$ of order $\le3$ at finitely many distinct points are linearly independent.
(c) For every fixed $R>0$ $G_p$ is almost surely $R$-regular.
(d) $\liminf_{L\to\infty}\mathbb P(G_{L,p}\in\mathsf{Good}_R)\ge\mathbb P(G_p\in\mathsf{Good}_R)$, and the right side tends to $1$ as $R\to\infty$.
(e) Let $u\in\mathbb R^m$ and $q=E_p(u)$. With suitable $I_q,e_q$ the pair $(F_{L,p},F_{L,q})$ converges in law in $C^3(\bar B_R)^2$ to $(F_p,F_p(u+\cdot))$, $c_{L,q}\to c_p$ in $C^3(\bar B_R)$ and $\operatorname{Cov}U_L(q)\to A_p$.

*Proof.* (a) By $(\mathrm S1)_4$ (in the charts around the points of $\bar B_R$) the kernels of $F_{L,p}$ are bounded in $C^{4,4}(\bar B_R^2)$; so by the theorem of Arzelà and Ascoli they converge in $C^{3,3}$. The third derivatives $\partial^\alpha F_{L,p}$ satisfy $\mathbb E|\partial^\alpha F_{L,p}(v)-\partial^\alpha F_{L,p}(w)|^2\le C|v-w|^2$; by Kolmogorov's criterion the laws are tight in $C^3$. As $\operatorname{Cov}U_L(p)\ge a^2I$, also $c_{L,p}\to c_p$ in $C^3$. (b) A linear relation would give a finite sum $\sum_jP_j(\xi)e^{ix_j\cdot\xi}$ with polynomials $P_j$ that vanishes for almost all $\xi\in O_p$, hence everywhere, hence $P_j=0$. (c) $D^2G_p(0)$ is a non-degenerate Gaussian vector in the space of symmetric matrices by (b); so it is almost surely invertible. For $x\ne0$ the vector $(G_p(x),\nabla G_p(x))$ is non-degenerate by (b), and its covariance is continuous in $x$. By Bulinskaya's lemma on compact subsets of $\bar B_R\setminus\{0\}$ and on $\partial B_R$ (for $G_p$ and its tangential gradient) $G_p$ is $R$-regular. (d) follows from (a), (c), the openness of $\mathsf{Good}_R$ and the portmanteau theorem; the last claim is (LU), Theorem 3. (e) $E_q^{-1}\circ E_p(u+\cdot)\to\mathrm{id}$ in $C^4$ on compact sets if $I_q$ is the parallel transport of $I_p$ along the geodesic, since the metrics $L^2E_p^*g$ converge to the Euclidean metric with all derivatives; take $e_q=e_p$. $\square$

---

## 7. The smoothed count

Let $f_L$ be nice with $(\mathrm S1)_4$, $(\mathrm S2)$, $(\mathrm S3)$(i), and let $N$ be one of the counts of Section 3. By Theorem 1 $\mathbb EN(\mathsf X)^2<\infty$. Fix $0<s<1$, $s'=(1-s^2)^{1/2}$. $C_s$ denotes constants that may also depend on $s$, $n_0$ and $\sup_LB_L$, not on $L$. Let
$$S(\mathsf X)=\mathbb E\big[N(s\mathsf X+s'\mathsf X')\,\big|\,\mathsf X\big].$$
For $p\in X$ let $\mathsf X^{\perp p}$ be the orthogonal projection of $\mathsf X$ to $L_p$; the local field of $f_{\mathsf X^{\perp p}}$ at $p$ is $G_{L,p}$, computed from $f_{\mathsf X}$. Let $\mathsf W_p=s\mathsf X^{\perp p}+s'\mathsf X'^{\perp p}$ and
$$\Theta(p;\mathsf X)=\psi_p(\mathsf X)\,\mathbb E\big[j_p(\mathsf W_p)\,|\det H_{\mathsf W_p}(p)|\ \big|\ \mathsf X\big],\qquad\psi_p(\mathsf X)=\frac{\exp\big(-\frac{s^2}{2s'^2}\langle A(p)^{-1}U_{\mathsf X}(p),U_{\mathsf X}(p)\rangle\big)}{(2\pi s'^2)^{(m+1)/2}(\det A(p))^{1/2}}.$$
($\psi_p(\mathsf X)$ is the conditional density of $U_{s\mathsf X+s'\mathsf X'}(p)$ at $0$ given $\mathsf X$.) $\Theta(p;\mathsf X)Y(p)$ does not depend on the choice of $e_p$, and $\Theta(p;-\mathsf X)=-\Theta(p;\mathsf X)$.

**Lemma 7.1.** (a) $\mathbb ES=\mathbb EN$ and $\mathbb E|N-S|^2\le L^m\delta(s)$, with $\delta(s)\to0$ as $s\to1$, uniformly in $L\ge L_0$.
(b) $\sup_p\mathbb E|\Theta(p;\mathsf X)|^q\le C_{s,q}$ for all $q<\infty$.
(c) $S$ belongs to the Gaussian Sobolev space $\mathbb D^{1,2}$, and its derivative is $DS(\mathsf X)=s\int_X\Theta(p;\mathsf X)\,Y(p)\,dV_L(p)\in\mathbb R^D$.

*Proof.* (a) Let $\Phi(t)=\mathbb E[N(\mathsf X)N(\mathsf X^t)]=\lim_K\Phi_K(t)$. Then $\mathbb E[NS]=\Phi(s)$, and $\mathbb ES^2=\Phi(s^2)$, because two conditionally independent copies of $s\mathsf X+s'\mathsf X'$ given $\mathsf X$ have the correlation $s^2$. As $\Phi$ is non-decreasing, $\mathbb E|N-S|^2=\Phi(1)-2\Phi(s)+\Phi(s^2)\le\Phi(1)-\Phi(s)$, and Lemma 4.3(d) applies. (b) $\psi_p\le C_s$, $|j_p|\le2n_0$, and the entries of $H_{\mathsf W_p}(p)$ are Gaussian with variances at most $C$. (c) First replace $N$ by $N_K$. Let $g$ be the density of $\mathcal N(0,s'^2I_D)$. Then $S_K(x)=\int N_K(z)g(z-sx)dz$ is smooth and
$$\nabla S_K(x)=-s\int N_K(z)\nabla g(z-sx)\,dz=s\int_{\Delta_{reg}}J_K(z)\mathbf v(z)g(z-sx)\,d\mathcal H^{D-1}(z),$$
because $N_K$ is a bounded function of locally bounded variation with $DN_K=J_K\mathbf v\mathcal H^{D-1}|_{\Delta_{reg}}$ ([BU, Lemma 3.6]) and $\mathcal H^{D-1}(\Delta\cap B_r)$ grows at most like $r^{D-1}$. By (3.1), with $j_{p,K}$ in place of $j_p$ for $N_K$ in place of $N$, this equals
$$s\int_XY(p)\,(\det A(p))^{-1/2}\int_{L_p}j_{p,K}(z)|\det H_z(p)|\,g(z-sx)\,d\mathcal H^{D-m-1}(z)\,dV_L(p).$$
For a Gaussian vector $\mathsf W$ with density $g(\cdot-sx)$ and the linear map $\mathcal M(p)$, $\int_{L_p}\varphi(z)g(z-sx)d\mathcal H^{D-m-1}(z)=(\det A(p))^{1/2}\,p_{\mathcal M(p)\mathsf W}(0)\,\mathbb E[\varphi(\mathsf W)\,|\,\mathcal M(p)\mathsf W=0]$. With $\mathsf W=sx+s'\mathsf X'$ the density is $\psi_p(x)$, and under the condition $\mathsf W$ is distributed as its projection to $L_p$, i.e. as $sx^{\perp p}+s'\mathsf X'^{\perp p}$. This proves (c) for $N_K$. As $K\to\infty$, $N_K\to N$ and $S_K\to S$ in $L^2$, $j_{p,K}\to j_p$ pointwise with $|j_{p,K}|\le2n_0$, so $\nabla S_K$ converges in $L^2(\Omega;\mathbb R^D)$ to the right side of (c) by dominated convergence and (b). The derivative is a closed operator. $\square$

For $R<\varrho_0L$ let $\Theta^R(p;\mathsf X)$ be defined as $\Theta(p;\mathsf X)$, with $n_N\,\mathsf j_R(g)$ in place of $j_p(\mathsf W_p)$, where $g=sG_{L,p}(\mathsf X)+s'G_{L,p}(\mathsf X')$ is the local field of $f_{\mathsf W_p}$ at $p$. It depends only on the restriction of $f_{\mathsf X}$ to $E_p(\bar B_R)$.

**Lemma 7.2.** For every $L$ and almost every $p$: $\mathbb E|\Theta(p;\mathsf X)-\Theta^R(p;\mathsf X)|^4\le C_s\,\mathbb P(G_{L,p}\notin\mathsf{Good}_R)^{1/2}$.

*Proof.* $\mathsf W_p$ is a standard Gaussian vector in $L_p$. By (3.2) and Lemma 5.4, for almost every $p$, almost surely on $\{g\in\mathsf{Good}_R\}$ $j_p(\mathsf W_p)|\det H|=n_N\,\mathsf j_R(g)|\det H|$. So $|\Theta-\Theta^R|\le C_s\mathbb E[\mathbf 1\{g\notin\mathsf{Good}_R\}|\det H_{\mathsf W_p}(p)|\,|\,\mathsf X]$; use Jensen's and the Cauchy–Schwarz inequality. $g$ has the law of $G_{L,p}$. $\square$

For a stationary field $F$ with the property of Lemma 6.1(b), an independent copy $F'$ and $u\in\mathbb R^m$ let $G_u=F(u+\cdot)-c_F\cdot U_F(u)$, $G_u'$ the same for $F'$, and
$$\Theta_F^R(u)=\psi_F(u)\,\mathbb E\big[n_N\,\mathsf j_R(sG_u+s'G_u')\,|\det D^2(sG_u+s'G_u')(0)|\ \big|\ F\big],$$
$\psi_F(u)$ being given by the formula for $\psi_p$ with $U_F(u)$ and $\operatorname{Cov}U_F(0)$.

**Lemma 7.3.** Let $p$ be as in Lemma 6.1 and let the fields $F_{L,p}$ and $F_p$ be coupled such that $F_{L,p}\to F_p$ in $C^3(\bar B_b)$ for every $b$, almost surely. Then for every $u\in\mathbb R^m$, $R>0$ and $q<\infty$: $\Theta^R(E_pu;\mathsf X)\to\Theta_{F_p}^R(u)$ in $L^q$, where the left side is regarded as a functional of $F_{L,p}$ (with the frame at $E_pu$ from Lemma 6.1(e)).

*Proof.* Couple the independent copies in the same way. By Lemma 6.1(e) $sG_{L,E_pu}+s'G_{L,E_pu}'\to sG_u+s'G_u'$ in $C^3(\bar B_R)$ almost surely. The limit has the law of $G_p$ and is almost surely $R$-regular, so $\mathsf j_R$ converges by Lemma 5.1. The products with the determinants are bounded in every $L^q$, so the conditional expectations converge in $L^q$. The factors $\psi$ are bounded and converge. $\square$

(Such a coupling exists by Skorokhod's theorem in the Polish space $C^3(\mathbb R^m)$; the field $F_{L,p}$, defined on $B_{\varrho_0L}$, is extended in some way outside $B_{\varrho_0L/2}$.)

Fix a sequence $R_k\to\infty$. By Lemma 6.1(c), (d) and Lemma 5.3(b), almost surely $\mathsf j_{R_k}(G_p)$ is constant for large $k$; let $\mathsf j_\infty$ be the limit and $\Theta_F$ the functional formed with $\mathsf j_\infty$ in place of $\mathsf j_R$; then $\Theta_{F_p}^{R_k}(u)\to\Theta_{F_p}(u)$ in $L^2$. By Lemmas 7.2, 6.1(d) and 7.3, for almost every $p$ and almost every $u$ (along sequences $L\to\infty$, in the coupling of Lemma 7.3)
$$\Theta(E_pu;\mathsf X)\to\Theta_{F_p}(u)\quad\text{in }L^2 .\tag{7.1}$$

---

## 8. Four lemmas

In this section and in Sections 9, 10 $f_L$ is nice and satisfies the hypotheses of Theorem 2. (The reduction of the general case is in Section 9.1.) $\|\cdot\|$ is the norm of $L^2(X\times\Omega,dV_L\otimes\mathbb P)$; so $\|\Theta\|^2\le C_sL^m$. $\mathcal K$ denotes the operator $(\mathcal K\varphi)(p)=\int_XK_L(p,q)\varphi(q)dV_L(q)$ on $L^2(X,dV_L)$ (with values in $\ell_L$).

*Truncation of the kernel.* Let $\iota:X\to\mathbb R^M$ be a smooth isometric embedding of the Riemannian manifold $X$ (Nash), and let $\chi\in C_c^\infty(\mathbb R^M)$ be radial, $0\le\chi\le1$, $\chi=1$ on the unit ball and $0$ outside the ball of radius $2$. For $b\ge1$ let $\Psi_b(p,q)=\chi(L(\iota(p)-\iota(q))/b)$, $K_L^{\le b}=\Psi_bK_L$, $K_L^{>b}=(1-\Psi_b)K_L$. As $c\,d_L(p,q)\le L|\iota(p)-\iota(q)|\le d_L(p,q)$ (for $p,q$ in the same component; in different components $L|\iota(p)-\iota(q)|\ge cL$), $K_L^{\le b}(p,q)=0$ if $d_L(p,q)\ge C_1b$ and $K_L^{>b}(p,q)=0$ if $d_L(p,q)\le b$. $\mathcal K^{\le b}$, $\mathcal K^{>b}$ are the corresponding operators.

**Lemma 8.1.** The norms of $\mathcal K$, $\mathcal K^{\le b}$, $\mathcal K^{>b}$ on $L^2(X,dV_L)$ are at most $CB_L$, with $C$ independent of $b$ and $L$.

*Proof.* $\mathcal K$ is positive, so its norm is bounded by Lemma 4.3(a). Write $\chi(x)=\int_{\mathbb R^M}\check\chi(\zeta)e^{i\zeta\cdot x}d\zeta$ with $\check\chi\in L^1$. Then $\mathcal K^{\le b}=\int\check\chi(\zeta)M_\zeta\mathcal KM_\zeta^*d\zeta$, where $M_\zeta$ is the multiplication by $e^{iL\zeta\cdot\iota(p)/b}$, a unitary operator. So $\|\mathcal K^{\le b}\|\le\|\check\chi\|_{L^1}\|\mathcal K\|$. $\square$

**Lemma 8.2.** Let $\varepsilon>0$. There are $n\in\mathbb N$, points $v_1,\dots,v_n\in\mathbb R^m$, odd functions $h_1,\dots,h_n\in C^\infty(\mathbb R^n)$ with bounded derivatives of every order, and disjoint Borel sets $X_1,\dots,X_n\subset X$ such that for
$$\tilde\Theta(p;\mathsf X)=h_i\big(F_{L,p}(v_1),\dots,F_{L,p}(v_n)\big)\ (p\in X_i),\qquad\tilde\Theta(p;\mathsf X)=0\ \Big(p\notin\bigcup X_i\Big)$$
we have $\limsup_{L\to\infty}L^{-m}\|\Theta-\tilde\Theta\|^2\le\varepsilon$.

*Proof.* By (7.1) with $u=0$ for almost every $p$ $\Theta(p;\mathsf X)\to\Theta_{F_p}(0)$ in $L^2$ in a coupling with $F_{L,p}\to F_p$. $\Theta_{F_p}(0)$ is a square integrable functional of $F_p$, odd under $F_p\mapsto-F_p$. The variables $h(F_p(v_1),\dots,F_p(v_l))$ with $l\in\mathbb N$, $v_i\in\mathbb Q^m$, $h\in C_c^\infty(\mathbb R^l)$ are dense in the space of these functionals, and a countable set $\{(v^{(i)},h^{(i)})\}_{i\in\mathbb N}$ of such data suffices for all $p$. Replace the $h^{(i)}$ by their odd parts; this does not increase the distance to an odd functional. So for almost every $p$ there is a smallest $i=i(p)$ with $\limsup_L\mathbb E|\Theta(p;\mathsf X)-h^{(i)}(F_{L,p}(v^{(i)}))|^2\le\varepsilon/(2+2V(X))$. Let $X_i=\{p:i(p)=i\}$ for $i\le n'$, with $n'$ so large that $C_sV(\{i(p)>n'\})\le\varepsilon/2$, where $C_s$ bounds $\mathbb E|\Theta(p;\mathsf X)|^2$. By Fatou's lemma for the upper limit (the integrands are bounded) $\limsup_L\int_X\mathbb E|\Theta-\tilde\Theta|^2dV\le\varepsilon$. Finally take one common finite set of points for all $i\le n'$. $\square$

**Lemma 8.3 (odd functions of Gaussian vectors).** Let $G_1,\dots,G_4$ be jointly Gaussian centred vectors in $\mathbb R^n$ whose covariances are bounded by $C_0$, let $A_i:\mathbb R^n\to\mathbb R$ be odd functions with derivatives of order $\le4$ bounded by $C_0$, and let $\rho_{ij}$ be the largest modulus of an entry of $\operatorname{Cov}(G_i,G_j)$. Then with $C=C(n,C_0)$
$$|\mathbb E A_1(G_1)A_2(G_2)|\le C\rho_{12},\qquad\Big|\mathbb E\prod_{i\le4}A_i(G_i)\Big|\le C\sum_{\mathcal E}\prod_{\{i,j\}\in\mathcal E}\rho_{ij},$$
where $\mathcal E$ runs through the three perfect matchings and the four stars of $\{1,2,3,4\}$ (a star consists of the three pairs that contain a given element).

*Proof.* Let $G_i'$ be independent copies of $G_i$, independent of each other and of everything else, and for $\theta\in[0,1]^4$ let $G_i^\theta=\theta_iG_i+(1-\theta_i^2)^{1/2}G_i'$ and $\Phi(\theta)=\mathbb E\prod A_i(G_i^\theta)$. $\operatorname{Cov}(G_i^\theta)$ does not depend on $\theta$, and $\operatorname{Cov}(G_i^\theta,G_j^\theta)=\theta_i\theta_j\operatorname{Cov}(G_i,G_j)$. If $\theta_i=0$ for some $i$, then $\Phi(\theta)=0$, because $A_i(G_i')$ is independent of the other factors and has mean $0$. So $\Phi(1,1,1,1)=\int_{[0,1]^4}\partial_1\partial_2\partial_3\partial_4\Phi\,d\theta$. By the heat equation for Gaussian densities $\partial_i$, applied to the expectation of a smooth function, is $\sum_{j\ne i}\theta_j\sum_{\alpha,\beta}\operatorname{Cov}(G_i,G_j)_{\alpha\beta}\,\mathbb E[\partial_\alpha^{(i)}\partial_\beta^{(j)}\cdots]$. So $\partial_1\partial_2\partial_3\partial_4\Phi$ is a sum of terms, each of which is a product of entries of cross-covariances for a set of pairs $\{i,j\}$, a polynomial in $\theta$ and an expectation of derivatives of the $A_i$ of order $\le4$. Every index $i$ belongs to one of the pairs, because $\partial_i$ either creates such a pair or acts on a factor $\theta_i$, which was created together with such a pair. A set of pairs that covers $\{1,2,3,4\}$ contains a perfect matching or a star. As $\rho_{ij}\le C_0$, the claim follows. The case of two functions is the same with $[0,1]^2$. $\square$

**Lemma 8.4.** For given points $v_1,\dots,v_n$ let $\rho_L(p,q)=\max_{i,j\le n}|K_L(E_pv_i,E_qv_j)|$ and $b_0=1+\max|v_i|$. There is $C=C(n,b_0)$ such that for $L\ge L(b_0)$, all $p\in X$ and $b\ge0$: $\int_{d_L(p,q)\ge b}\rho_L(p,q)^2dV_L(q)\le C\,\eta_L\big((b-4b_0)_+\big)$. In particular $\sup_p\int_X\rho_L(p,q)^2dV_L(q)\le C\eta_L(0)\le C'$.

*Proof.* Let $\mathcal P$ be a maximal separated set and $p_i=E_p(v_i)$. If $q\in X$, then $|K_L(p_i,E_qv_j)|\le\sup_{d_L(q',q'')\le1}|K_L(p_i,q'')|$ for some $q'\in\mathcal P$ with $d_L(q,q')\le b_0+1$; each $q'\in\mathcal P$ is used for a set of $q$ of measure at most $Cb_0^m$, and $d_L(p_i,q')\ge b-3b_0-1$. Sum over $q'$ and $i$. $\square$

---

## 9. Proof of Theorem 2: the variance

### 9.1 Reduction
It is enough to prove Theorem 2 for nice $f_L$. In general, for each $L$ apply Lemma 2.1 and choose $f'_L=f^{(n)}$ with $n=n(L)$ so large that $\mathbb P(N(f'_L)\ne N(f_L))\le1/L$, $|\mathbb EN(f'_L)-\mathbb EN(f_L)|\le1$, $\operatorname{Var}N(f_L)\le\operatorname{Var}N(f'_L)+1$ (Lemma 2.2 and (4.2)), and the covariances differ by at most $L^{-m-1}$, uniformly on $X\times X$ and with the derivatives of order $\le4$. The hypotheses of the theorem hold for $(f'_L)$ with the same limit fields; for $(\mathrm S3)$(ii) note that a separated set has at most $CL^m$ elements. If the theorem holds for $f'_L$, then the central limit theorem holds for $f_L$; so $\liminf L^{-m}\operatorname{Var}N(f_L)\ge\sigma^2$ by Fatou's lemma, and $\limsup\le\sigma^2$ by the choice of $n(L)$. The same argument applies to $N_\pi$ and to $n_0N_1-N_\pi$.

### 9.2 The limit
Let $f_L$ be nice and $N$ one of the counts of Section 3. Fix $s<1$. For $S\in\mathbb D^{1,2}$, $\operatorname{Var}S=\int_0^1\mathbb E\langle DS(\mathsf X),DS(\mathsf X^r)\rangle dr$ (chaos expansion). So by Lemma 7.1(c), with $\Theta^{(r)}(p)=\Theta(p;\mathsf X^r)$ and $\langle\cdot,\cdot\rangle$ the scalar product of $L^2(X\times\Omega,dV_L\otimes\mathbb P)$,
$$\operatorname{Var}S=s^2\int_0^1\langle\Theta,\mathcal K\Theta^{(r)}\rangle dr=s^2\int_0^1\langle\Theta,\mathcal K^{\le b}\Theta^{(r)}\rangle dr+s^2\int_0^1\langle\Theta,\mathcal K^{>b}\Theta^{(r)}\rangle dr .$$

*The far part.* Let $\varepsilon>0$ and let $\tilde\Theta$ be as in Lemma 8.2. By Lemma 8.1 for large $L$ $|\langle\Theta,\mathcal K^{>b}\Theta^{(r)}\rangle-\langle\tilde\Theta,\mathcal K^{>b}\tilde\Theta^{(r)}\rangle|\le C_s\varepsilon^{1/2}L^m$, for all $b\ge1$, $r\in[0,1]$. By Lemma 8.3 $|\mathbb E\tilde\Theta(p;\mathsf X)\tilde\Theta(q;\mathsf X^r)|\le C_\varepsilon\rho_L(p,q)$, so by the Cauchy–Schwarz inequality, Lemma 4.3(b) and Lemma 8.4
$$|\langle\tilde\Theta,\mathcal K^{>b}\tilde\Theta^{(r)}\rangle|\le C_\varepsilon\iint_{d_L(p,q)\ge b}|K_L(p,q)|\rho_L(p,q)dV_LdV_L\le C_\varepsilon L^m\,\eta_L\big((b-C_\varepsilon)_+\big).$$
Hence
$$\limsup_{b\to\infty}\limsup_{L\to\infty}L^{-m}\sup_{r}|\langle\Theta,\mathcal K^{>b}\Theta^{(r)}\rangle|=0,\tag{9.1}$$
because the left side is at most $C_s\varepsilon^{1/2}$ for every $\varepsilon$.

*The near part.* Fix $b$. We have $L^{-m}\langle\Theta,\mathcal K^{\le b}\Theta^{(r)}\rangle=\int_XdV(p)\int_XK_L^{\le b}(p,q)\mathbb E[\Theta(p;\mathsf X)\Theta(q;\mathsf X^r)]dV_L(q)$. The inner integral is over $d_L(p,q)\le C_1b$ and is bounded by $C_{s,b}$. For almost every $p$, with $q=E_p(u)$, $dV_L(q)=(1+o(1))du$, $K_L(p,E_pu)\to k_p(u)$ uniformly on compact sets, $\Psi_b(p,E_pu)\to\chi(|u|/b)$ (we write $\chi(|x|)$ for the radial function $\chi(x)$), and by (7.1), applied to $F_{L,p}$ and an independent copy, $\mathbb E[\Theta(p;\mathsf X)\Theta(E_pu;\mathsf X^r)]\to\mathbb E[\Theta_{F_p}(0)\Theta_{F_p^r}(u)]$ for almost every $u$, where $F^r=rF+(1-r^2)^{1/2}F''$ with an independent copy $F''$ of $F$. By dominated convergence
$$\lim_{L\to\infty}s^2L^{-m}\int_0^1\langle\Theta,\mathcal K^{\le b}\Theta^{(r)}\rangle dr=\int_X\sigma_{s,b}^2(F_p)\,dV(p),\qquad\sigma_{s,b}^2(F)=s^2\int_{\mathbb R^m}k(u)\chi(|u|/b)\int_0^1\mathbb E\big[\Theta_F(0)\Theta_{F^r}(u)\big]dr\,du.\tag{9.2}$$
By (9.1) and (9.2) the limits
$$\sigma_s^2:=\lim_{L\to\infty}L^{-m}\operatorname{Var}S=\lim_{b\to\infty}\int_X\sigma^2_{s,b}(F_p)\,dV(p)\tag{9.3}$$
exist and are equal. By Lemma 7.1(a), $\big|(L^{-m}\operatorname{Var}N)^{1/2}-(L^{-m}\operatorname{Var}S)^{1/2}\big|\le\delta(s)^{1/2}$. So the upper and the lower limit of $(L^{-m}\operatorname{Var}N)^{1/2}$ differ by at most $2\delta(s)^{1/2}$, for every $s<1$. Hence the limit exists, and it is $\lim_{s\to1}\sigma_s=:\sigma$.

By Lemma 5.4 the functional $\Theta_F$ is proportional to $n_N$. So the limits for $N_1$, $N_\pi$ and $n_0N_1-N_\pi$ are $\sigma^2$, $n_0^2\sigma^2$ and $0$, where from now on $\sigma_s^2(F)$, $\sigma^2$ refer to $N_1$.

### 9.3 The constant
For $0<t<1$ let $F^t=tF+(1-t^2)^{1/2}F'$ and
$$\varpi_t(F;u)=p_{(U_F(0),U_{F^t}(u))}(0)\;\mathbb E\Big[\mathsf j_\infty(F)\,\mathsf j_\infty(F^t(u+\cdot))\,|\det D^2F(0)|\,|\det D^2F^t(u)|\ \Big|\ U_F(0)=0,\,U_{F^t}(u)=0\Big]$$
(conditioning by Gaussian regression).

**Lemma 9.2.** For almost every $p$, with $F=F_p$, $k=k_p$: (a) $\sigma_{s,b}^2(F)=\int_0^{s^2}\int_{\mathbb R^m}k(u)\chi(|u|/b)\varpi_t(F;u)\,du\,dt$, $|\sigma_{s,b}^2(F)|\le C_s$, and $\sigma_s^2(F):=\lim_{b\to\infty}\sigma_{s,b}^2(F)$ exists. (b) $\sigma_s^2(F)\ge0$ is non-decreasing in $s$. (c) With $\sigma^2(F):=\lim_{s\uparrow1}\sigma_s^2(F)$: $\sigma^2=\int_X\sigma^2(F_p)\,dV(p)$.

*Proof.* If $\Theta_F(0)$ and $\Theta_{F^r}(u)$ are computed with independent copies $F_1'$, $F_2'$, then $(sF+s'F_1',\,sF^r+s'F_2')$ has the law of $(F,F^t)$ with $t=s^2r$, and $\Theta_F(0)\Theta_{F^r}(u)$ is the product of the conditional density of $(U(0),U(u))$ of this pair at $0$ and of the conditional expectation, given $(F,F^r)$. So $\mathbb E[\Theta_F(0)\Theta_{F^r}(u)]=\varpi_{s^2r}(F;u)$, which gives the formula in (a). Next, $(\mathrm S3)$ passes to the limit: by Lemma 8.1 and Fatou's lemma the convolution operators on $L^2(\mathbb R^m)$ with the kernels $k(u)$, $k(u)\chi(|u|/b)$ and $k(u)(1-\chi(|u|/b))$ have norms $\le C$, and $\eta(b)=\sum_{z\in\mathbb Z^m,|z|\ge b}\sup_{z+[0,1]^m}|k|^2\to0$ as $b\to\infty$. For a kernel $\kappa$ with one of these norms let
$$a_R[\kappa]=\frac1{|B_R|}\mathbb E\iint_{B_R\times B_R}\kappa(u-v)\Theta_F(u)\Theta_{F^r}(v)\,du\,dv,\qquad|a_R[\kappa]|\le C\,\mathbb E\Theta_F(0)^2\le C_s .$$
If $\kappa$ has compact support, $a_R[\kappa]\to\int\kappa(u)\mathbb E[\Theta_F(0)\Theta_{F^r}(u)]du$ as $R\to\infty$ by stationarity. This gives the bound in (a). For $\varepsilon>0$ choose $\tilde\Theta_F(u)=h(F(u+v_1),\dots,F(u+v_n))$ with an odd function $h$ with bounded derivatives and $\mathbb E|\Theta_F(0)-\tilde\Theta_F(0)|^2\le\varepsilon$. As in Section 9.2, for $\kappa_b=k(1-\chi(|\cdot|/b))$ and also for $\kappa_b-\kappa_{b'}$, $b'>b$, uniformly in $R$ and $r$,
$$|a_R[\kappa]|\le C_s\varepsilon^{1/2}+C_\varepsilon\,\eta\big((b-C_\varepsilon)_+\big).\tag{9.4}$$
With $\kappa_b-\kappa_{b'}$ and $R\to\infty$ this shows that $\sigma_{s,b}^2(F)$ is a Cauchy family. (b) For $0<t<s^2$ let $r=t/s^2$ and $H_b(t)=\int k(u)\chi(|u|/b)\varpi_t(F;u)du=\lim_Ra_R[k\chi(|\cdot|/b)]$. Write $F=r^{1/2}F_3+(1-r)^{1/2}F_4$, $F^r=r^{1/2}F_3+(1-r)^{1/2}F_5$ in law, with independent copies $F_3,F_4,F_5$ of $F$, and $T(u)=\mathbb E[\Theta_F(u)|F_3]$. Then $a_R[k]=|B_R|^{-1}\mathbb E\iint_{B_R^2}k(u-v)T(u)T(v)dudv\ge0$, since $k$ is positive definite. By (9.4) $H_b(t)\ge-C_s\varepsilon^{1/2}-C_\varepsilon\eta((b-C_\varepsilon)_+)$ for all $t\in(0,s^2)$. So for $s_1<s$ $\sigma_s^2(F)-\sigma_{s_1}^2(F)=\lim_b\int_{s_1^2}^{s^2}H_b(t)dt\ge0$, and in the same way $\sigma_s^2(F)\ge0$. (c) By (9.3), (a) and dominated convergence $\sigma_s^2=\int_X\sigma_s^2(F_p)dV(p)$; let $s\uparrow1$ and use monotone convergence. $\square$

**Lemma 9.3 (integrable covariance).** Let $F=F_p$, and suppose that, after normalisation to $k(0)=1$, $F$ satisfies the hypotheses of [McA26, Theorem 2.3(1)]: $C^4$ paths, $\partial^\alpha k(x)\to0$ as $|x|\to\infty$ for $|\alpha|\le2$, a spectral measure whose support contains an open set, and $\int\sup_{|y-x|\le1}|k(y)|dx<\infty$. Then $\sigma^2(F)=\int_{\mathbb R^m}k(u)\int_0^1\varpi_t(F;u)\,dt\,du$, an absolutely convergent integral, and $\sigma^2(F)=\lim_{R\to\infty}R^{-m}\operatorname{Var}N_\square(R)$, where $N_\square(R)$ is the number of the components of $Z(F)$ contained in an open cube of side $R$.

*Proof.* $|\varpi_t(F;u)|\le4\mathsf p_t$ with the two-point density $\mathsf p_t$ of $(F,F^t)$ at $(0,u)$, as in Section 4. For $|u|\le\delta_0$ Lemma 4.2 applies (to the limit field, by continuity), and the integral over $t$ is at most $C|u|^{1-m}$ ([BU, Lemma 4.2]). For $|u|\ge\delta_0$ the largest canonical correlation of $U_F(0)$ and $U_F(u)$ is less than $1$ by Lemma 6.1(b), continuous in $u$, and tends to $0$ at infinity; so it is at most $1-c_F$, and $\mathsf p_t\le C_F$. As $k$ is bounded and integrable, the integral converges absolutely, and the formula follows from Lemma 9.2. By [McA26, Theorem 2.3(1)] $R^{-m}\operatorname{Var}N_\square(R)\to\int k(x)\int_0^1\mu_{x,0}^t(d_x\Phi_\infty d_0^t\Phi_\infty)dt\,dx$, where $\mu_{x,y}^t(H)$ is the integral of $H$ against the two-point density as in $\varpi_t$, and $d_0\Phi_\infty(g)$ is, for large cubes $\Lambda$ around $0$, the difference of the numbers of the components of $Z(g+\varepsilon p)$ and of $Z(g-\varepsilon p)$ contained in $\Lambda$ (small bumps $p$ at $0$, small $\varepsilon$; [McA26, Section 3 and Lemma 4.4]). If $g\in\mathsf{Good}_R$ and $\bar B_R\subset\Lambda$, this difference is $\mathsf j_R(g)$: the components counted by $a_R^\pm$ are contained in $\Lambda$; if there is an arm from $r$ to $R$, then there is exactly one more component that meets $\bar B_r$, it contains all arms, and whether it is contained in $\Lambda$ does not depend on the sign (isotopy principle on $\bar\Lambda\setminus B_r$); the other components correspond to each other. So $d_0\Phi_\infty=\mathsf j_\infty$ almost surely under the conditioned law, and with the symmetry $(F,F^t)\overset d=(F^t,F)$ the claim follows. $\square$

*Positivity of $\sigma^2$.* By Theorem 8(c) of `constructor_A2.md` $\operatorname{Var}N(f_L)\ge cL^m$ for large $L$ under $(\mathrm S1)_4$, $(\mathrm S2)$, $(\mathrm S3)$, $(\mathrm S4)$, $(\mathrm S5)$. (For the Bargmann–Fock field $\sigma^2>0$ is [BMM24, Theorem 1.3]; for sharp bands and for the cube and the ball the lower bound is contained in items (7) and (4) of the sheet N094.)

### 9.4 Nodal domains
Let $\Omega(f)$ be the number of the components of $X\setminus Z(f)$, for a section $f$ without singular zeros. With $\mathbb Z/2$ coefficients the exact sequence of the pair $(X,Z(f))$ gives $\Omega(f)=b_0(X)+N(f)-\operatorname{rank}\big(H_{m-1}(Z(f))\to H_{m-1}(X)\big)$ ([AV, Corollary D and its proof]). So $|\Omega(f)-N(f)|\le b_0(X)+\dim H_{m-1}(X;\mathbb Z/2)$, and the limit of the variance and the central limit theorem pass from $N$ to $\Omega$.

---

## 10. Proof of Theorem 2: the central limit theorem

Let $f_L$ be nice, $N$ one of the counts of Section 3, $s<1$ fixed.

**Proposition 10.1.** $L^{-m/2}(S-\mathbb ES)\Rightarrow\mathcal N(0,\sigma_s^2)$ as $L\to\infty$ (for $N=N_1$; with the factors $n_0^2$, $0$ in the other cases).

*Proof.* For a function $\phi$ on $\mathbb R^D$ let $P_r\phi(\mathsf X)=\mathbb E[\phi(r\mathsf X+(1-r^2)^{1/2}\mathsf X'')|\mathsf X]$. For $S\in\mathbb D^{1,2}$ and $\phi\in C^1(\mathbb R)$ with bounded derivative
$$\mathbb E[(S-\mathbb ES)\phi(S)]=\int_0^1\mathbb E\langle D(\phi(S))(\mathsf X),DS(\mathsf X^r)\rangle dr=\mathbb E[\phi'(S)\,\Gamma],\qquad\Gamma=\int_0^1\langle DS,P_rDS\rangle dr\tag{10.1}$$
([NP, Theorem 2.9.1]). By Lemma 7.1(c) $\Gamma=s^2\int_X\Theta\,(\mathcal K\bar\Theta)\,dV_L$ with $\bar\Theta(q;\cdot)=\int_0^1P_r\Theta(q;\cdot)dr$, and $\mathbb E\Gamma=\operatorname{Var}S$. Let $\Gamma=\Gamma^{\le b}+\Gamma^{>b}$ according to $\mathcal K=\mathcal K^{\le b}+\mathcal K^{>b}$.

*Claim: $\mathbb E|\Gamma-\mathbb E\Gamma|=o(L^m)$ as $L\to\infty$.*

*Step 1 (the far part).* Let $\varepsilon>0$, let $\tilde\Theta$ be as in Lemma 8.2, $\bar{\tilde\Theta}=\int_0^1P_r\tilde\Theta dr$ and $\tilde\Gamma^{>b}=s^2\int_X\tilde\Theta\,(\mathcal K^{>b}\bar{\tilde\Theta})dV_L$. As $r\mathsf X+(1-r^2)^{1/2}\mathsf X''$ has the law of $\mathsf X$, $\|\bar\Theta-\bar{\tilde\Theta}\|\le\|\Theta-\tilde\Theta\|$. So by Lemma 8.1, for large $L$ and all $b$, $\mathbb E|\Gamma^{>b}-\tilde\Gamma^{>b}|\le C_s\varepsilon^{1/2}L^m$. For $q\in X_i$ $\bar{\tilde\Theta}(q;\mathsf X)$ is an odd function of $(F_{L,q}(v_1),\dots,F_{L,q}(v_n))$ with derivatives bounded uniformly in $q$, $L$. By Lemma 8.3
$$\mathbb E|\tilde\Gamma^{>b}|^2\le C_\varepsilon\iiiint|K_L^{>b}(p,q)||K_L^{>b}(p',q')|\sum_{\mathcal E}\prod_{\{x,y\}\in\mathcal E}\rho_L(x,y)\ dV_L(p)dV_L(q)dV_L(p')dV_L(q'),$$
$\mathcal E$ running through the matchings and stars of $\{p,q,p',q'\}$. Let $\eta=\eta_L((b-C_\varepsilon)_+)$; by Lemmas 4.3(b) and 8.4 $\int_{d_L(p,q)\ge b}(K_L^2+\rho_L^2)dV_L(q)\le C_\varepsilon\eta$ and $\int\rho_L(p,q)^2dV_L(q)\le C_\varepsilon$ for all $p$. *Matching $\{pq\},\{p'q'\}$:* the integral is $(\iint|K_L^{>b}|\rho_L)^2\le(C_\varepsilon\eta L^m)^2$. *Matching $\{pp'\},\{qq'\}$* (and similarly $\{pq'\},\{qp'\}$): by the Cauchy–Schwarz inequality it is at most
$$\Big(\iiiint K_L^{>b}(p,q)^2K_L^{>b}(p',q')^2\Big)^{1/2}\Big(\iiiint\rho_L(p,p')^2\rho_L(q,q')^2\Big)^{1/2}\le C_\varepsilon\,\eta L^m\cdot L^m .$$
*Star with centre $p$* (the other stars are similar): $\int dV_L(p)\big[\int|K_L^{>b}(p,q)|\rho_L(p,q)dV_L(q)\big]\big[\iint|K_L^{>b}(p',q')|\rho_L(p,p')\rho_L(p,q')dV_LdV_L\big]$; the first bracket is at most $C_\varepsilon\eta$, the second one at most $(\iint(K_L^{>b})^2)^{1/2}\int\rho_L(p,\cdot)^2dV_L\le C_\varepsilon(\eta L^m)^{1/2}$. So $\mathbb E|\tilde\Gamma^{>b}|^2\le C_\varepsilon(\eta^2+\eta+\eta^{3/2}L^{-m/2})L^{2m}$, and
$$\limsup_{b\to\infty}\limsup_{L\to\infty}L^{-m}\mathbb E|\Gamma^{>b}|\le C_s\varepsilon^{1/2}\quad\text{for every }\varepsilon>0,\ \text{ so the left side is }0.\tag{10.2}$$

*Step 2 (the near part).* Fix $b$. *Then $\operatorname{Var}\Gamma^{\le b}=o(L^{2m})$.* We have $\Gamma^{\le b}=\int_XQ_L(p;\mathsf X)dV_L(p)$ with $Q_L(p;\mathsf X)=s^2\Theta(p;\mathsf X)\int_XK_L^{\le b}(p,q)\bar\Theta(q;\mathsf X)dV_L(q)$. As $K_L^{\le b}(p,q)=0$ for $d_L(p,q)\ge C_1b$, Lemma 7.1(b) and Minkowski's inequality give $\|Q_L(p;\cdot)\|_{L^2}\le C_{s,b}$. So
$$L^{-2m}\operatorname{Var}\Gamma^{\le b}=\iint_{X\times X}\operatorname{Cov}\big(Q_L(p;\mathsf X),Q_L(p';\mathsf X)\big)\,dV(p)\,dV(p')$$
has a bounded integrand, and it suffices that the covariance tends to $0$ for almost every $(p,p')$ (along sequences $L\to\infty$). In the coupling of Lemma 7.3, for almost every $p$, by (7.1), the $L^4$ bounds, and dominated convergence, $Q_L(p;\mathsf X)$ converges in $L^2$ to the functional $\mathsf Q=s^2\Theta_{F_p}(0)\int k_p(u)\chi(|u|/b)\bar\Theta_{F_p}(u)du$ of $F_p$. ((7.1) also holds in $L^4$: Lemma 7.2 is stated in $L^4$. For $\bar\Theta$ apply it to $rF_{L,p}+(1-r^2)^{1/2}F''_{L,p}$.) For $\epsilon>0$ there are points $v_i$ and a bounded continuous function $h$ with $\|\mathsf Q-h(F_p(v_1),\dots,F_p(v_l))\|_{L^2}\le\epsilon$; so $\limsup_L\|Q_L(p;\mathsf X)-h(F_{L,p}(v_1),\dots,F_{L,p}(v_l))\|_{L^2}\le\epsilon$. For two such points $p\ne p'$, with $h$ and $h'$, the covariance is $\operatorname{Cov}(h,h')+O(C_{s,b}\epsilon)$ for large $L$. The Gaussian vector formed by the $F_{L,p}(v_i)$ and the $F_{L,p'}(v_j')$ converges in law, and its cross-covariances are $\pm K_L(E_pv_i,E_{p'}v_j')\to0$ by Lemma 4.3(b), since $d_L(E_pv_i,E_{p'}v_j')\to\infty$. So $\operatorname{Cov}(h,h')\to0$. This proves Step 2.

*Proof of the claim.* $\mathbb E|\Gamma-\mathbb E\Gamma|\le2\mathbb E|\Gamma^{>b}|+(\operatorname{Var}\Gamma^{\le b})^{1/2}$. Let $L\to\infty$ and then $b\to\infty$.

*Conclusion.* Let $\bar S=L^{-m/2}(S-\mathbb ES)$. By (10.1), for $\phi\in C_c^\infty(\mathbb R)$
$$\big|\mathbb E[\bar S\phi(\bar S)]-L^{-m}\operatorname{Var}S\;\mathbb E\phi'(\bar S)\big|\le\|\phi'\|_\infty L^{-m}\mathbb E|\Gamma-\mathbb E\Gamma|\to0 .$$
$\bar S$ is bounded in $L^2$. If $\bar S\Rightarrow Z$ along a subsequence, then by (9.3) $\mathbb E[Z\phi(Z)]=\sigma_s^2\mathbb E[\phi'(Z)]$ for all $\phi\in C_c^\infty(\mathbb R)$. By approximation this holds for $\phi(x)=e^{i\lambda x}$ ($\mathbb EZ^2<\infty$), so the characteristic function $\varphi_Z$ satisfies $\varphi_Z'(\lambda)=-\sigma_s^2\lambda\varphi_Z(\lambda)$ and $Z\sim\mathcal N(0,\sigma_s^2)$. $\square$

**End of the proof of Theorem 2.** By Lemma 7.1(a), $\mathbb E\big|L^{-m/2}(N-\mathbb EN)-L^{-m/2}(S-\mathbb ES)\big|^2\le\delta(s)$ for all $L\ge L_0$, and $\delta(s)\to0$, $\sigma_s\to\sigma$ as $s\to1$. By Proposition 10.1 and the standard approximation theorem [Bil, Theorem 3.2], $L^{-m/2}(N-\mathbb EN)\Rightarrow\mathcal N(0,\sigma^2)$. $\square$

