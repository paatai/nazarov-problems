Curated by Paata Ivanisvili

**STATUS: PROVED (claimed; audit pending).** Constructor A, seventeenth pass, target S1, problem N095. Started Monday 21 December 2026, 15:43 PT; first full version 16:04 PT; this version, with the remarks of two internal readings, 16:17 PT.

# The upper tail at the speed of the volume for Gaussian fields of finite smoothness

> ## Claims
> **Class.** Let $m\ge2$, $s>\frac{3m}2$ real (**for $m=2$: every $s>3$**). $F$ is a real centred stationary Gaussian field on $\mathbb R^m$ with a spectral density $\rho$, i.e. $\mathbb EF(x)F(y)=\int e^{i(x-y)\cdot\xi}\rho(\xi)d\xi$, and for some constants
> $A\ge1$, $0<c_0\le C_0$:
> $$\rho(\xi)\le C_0(1+|\xi|)^{-2s}\ \text{ for a.e. }\xi\in\mathbb R^m,\qquad\rho(\xi)\ge c_0|\xi|^{-2s}\ \text{ for a.e. }|\xi|\ge A.\tag{S}$$
> Nothing is assumed about lower bounds for $|\xi|<A$, about the range of dependence, or about decay of correlations. $F$ has a version with $C^2$ paths. For an open set $U$, $N(F-\ell;U)$ is the number of connected components of $\{F=\ell\}$ contained in $U$; $N_S(R;F-\ell)=N(F-\ell;RS)$.
>
> **Theorem 1 (upper tail).** For every $\ell\in\mathbb R$ the limit $\nu(\ell)=\lim_{t\to\infty}t^{-m}\mathbb EN(F-\ell;(0,t)^m)<\infty$ exists, and for every bounded open convex $S\subset\mathbb R^m$ with $0\in S$ and every $\varepsilon>0$ there are $C,c,R_0>0$ with
> $$\mathbb P\{N_S(R;F-\ell)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^m}\qquad(R\ge R_0).$$
> **Theorem 2 (joint exponential tails, no separation).** There are $C,c>0$, depending on the law of $F$ but not on $\ell$, such that for every finite set $\mathcal C\subset\mathbb Z^m$ and all integers $\kappa_a\ge1$: $\ \mathbb P^*\{N^*(a+[0,1)^m)\ge\kappa_a\ \forall a\in\mathcal C\}\le\prod_{a\in\mathcal C}Ce^{-c\kappa_a}$. Here $N^*(A)$ is the number of *peaks* in $A$
> (each bounded component $\Gamma$ of $\{F=\ell\}$ has one peak, a point where $|F-\ell|$ is maximal on the closure of the component of $\{F\ne\ell\}$ adjacent to $\Gamma$ from inside), $\mathbb P^*$ is outer probability, and almost surely $N(F-\ell;U)\le N^*(U)$ for all bounded open convex $U$.
> **Theorem 3 (the speed is exact).** For every $\ell$, $S$, $\varepsilon>0$ as in Theorem 1 there are $C,R_0$ with $\mathbb P\{N_S(R;F-\ell)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}\ge\frac14e^{-CR^m}$ for $R\ge R_0$.
> **Corollary 4 (two-sided).** $\mathbb P\{|N_S(R;F-\ell)-\nu(\ell)\operatorname{vol}(RS)|>\varepsilon\operatorname{vol}(RS)\}\le Ce^{-cR^m}$ for $R\ge R_0$ (with the lower tail of sheet item (16)).
>
> **Finite-range fields.** Theorems 1–3 and Corollary 4 hold for $F=q*W$, $W$ white noise, whenever $q\in L^1\cap L^2$ is real and $C^{-1}|\xi|^{-s}\le|\hat q(\xi)|\le C|\xi|^{-s}$ for $|\xi|\ge A$, $s>3m/2$; in particular for compactly supported $q$ of this kind. For every $s>3m/2$ such a $q$ exists: $q=\chi G_s$, where $G_s$ is the
> Bessel kernel ($\hat G_s=(1+|\xi|^2)^{-s/2}$) and $\chi\in C_c^\infty(\mathbb R^m)$, $\chi=1$ near $0$. The planar Matérn fields ($\rho=c(1+|\xi|^2)^{-s}$, smoothness parameter $s-1>2$) are also in the class.

**Not claimed.** (i) $m\ge3$ and $\frac m2+2<s\le\frac{3m}2$ (fields that are $C^2$ but not covered). (ii) $s\le3$ in the plane (the field is then not $C^2$). (iii) Spectral densities whose upper and lower bounds at infinity have different powers, or $\hat q$ with zeros at arbitrarily large $|\xi|$ (for example $q=(1-|x|^2)_+^\alpha$). (iv) $C^\infty$ kernels that are not analytic. (v) Explicit constants.

**Summary of the method.** Call a dyadic cube *crowded* if it contains at least $N_0$ peaks. Minimal crowded cubes $Q$ (side $r$) contain a peak with $|F-\ell|\lesssim(r/M)^\gamma$, $\gamma=s-\frac m2$, $N_0\asymp M^m$ (Taylor-type approximation by polynomials of a fixed degree and Bézout). One such peak is chosen in each of a well-spread family of minimal cubes. The field
contains independent random affine functions of size $\delta^\gamma$ on balls of radius $\delta$, for all balls of a multi-scale family at once (the bumps are almost orthogonal in the Cameron–Martin space). Conditionally on everything else, the expected number of critical points with value in an interval of length $h\delta^\gamma$ in such a ball is $\le Ch$, *uniformly over the
smooth part of the field*: this is the key Lemma 5.1, a Bézout argument that absorbs the Hessian. So a peak whose scale of separation is $\delta$ and whose cube has side $r$ costs $C(r/(M\delta))^\gamma$. A stopping-time tree with $n$ cubes costs $e^{-cn}$, because the gain $(r/(M\delta))^\gamma$ beats the number $(M\delta/r)^m$ of positions exactly when $\gamma>m$. The passage from
Theorem 2 to Theorem 1 is the isoperimetric argument of [BF] §11.

**References inside the repository.** [BF] = `targets/natural-upper-tail-bf/constructor_A.md` (verified; sheet item (26)). Only its elementary statements (Lemmas 2.1, 3.1, 11.1, 11.3), which do not use the special field, are quoted; they are restated here.

## 1. Heuristics (work order, question 1) [heuristic]; nothing here is used in the proofs

*One scale.* In a ball of radius $r$ the field is a polynomial of degree $\le D$ plus a rough part of size $r^\gamma$. A polynomial produces at most $C_D$ peaks, so more than $C_D$ peaks force heights $\lesssim r^\gamma$. The density of $F$ at the peak, given the field at distance $\ge r$, is $\asymp r^{-\gamma}$, so *at one scale the cost is a constant factor*: the regime is scale invariant, hence critical. All
small scales contribute equally: a chain of $J$ nested crowded cubes costs $2^{-\gamma J}$, a tree with $n$ cubes costs $C^{-n}$ at best.
*Upper and lower bound.* So $e^{-c\kappa}$ is the best possible form of the one-box tail. It is attained: $\sup_{[0,1]^m}|F|\le\kappa^{-\gamma/m}$ has probability $e^{-C\kappa}$ (small-ball exponent $m/\gamma$), and a Cameron–Martin shift by $\kappa$ bumps of width $\kappa^{-1/m}$ and height $\asymp\kappa^{-\gamma/m}$ costs another $e^{-C\kappa}$ and creates $\kappa$ components.
*The gain for the union bound* comes from the number of peaks per cube: with $N_0\asymp M^m$ peaks in a cube of side $r$ there are $C_D+1$ of them in a subcube of side $r/M$, which forces heights $(r/M)^\gamma$. The factor $M^{-\gamma}$ is as small as we like and beats the constants; it must also pay for the $M^m$ positions, which is the condition $\gamma>m$ (for $m=2$: $s>3$, the condition for $C^2$ paths).
*Valleys.* If $F$ is nearly a square $y^2$ near a line, $D^2F$ is not of size $r^{\gamma-2}$, and the factor $|\det D^2F|$ in the Kac–Rice formula is too large pointwise. Its integral is not: $\int|\det D^2P|\mathbf 1\{|\nabla P|\le1\}dx\le C_D$ for all polynomials $P$ of degree $\le D$.

## 2. Setting

**2.1 Notation.** $\gamma:=s-\frac m2>m\ge2$; $D:=\lceil s\rceil$, so $D+1>s>\gamma$. $\langle\xi\rangle=(1+|\xi|^2)^{1/2}$; $\|h\|_{H^t}^2=\int\langle\xi\rangle^{2t}|\hat h(\xi)|^2d\xi$ for $h(x)=\int e^{ix\cdot\xi}\hat h(\xi)d\xi$; for integers $t\ge0$ this is comparable to $\sum_{|\alpha|\le t}\|\partial^\alpha h\|_{L^2}^2$; $H^t$ is the space of *real* functions with finite norm. $B(c,\varrho)$, $B^\circ(c,\varrho)$: closed, open balls. $\mathcal P_D$: real polynomials on
$\mathbb R^m$ of degree $\le D$. $C,c>0$ depend on $m$ and the field (through $s,A,c_0,C_0$); in §§3–8 they do not depend on $\ell$. *They never depend on the parameter $M$ of §7*, which is fixed at the end of §8.
$H$ is the Cameron–Martin space of $F$: $h$ real, $\|h\|_H^2=\int|\hat h|^2/\rho<\infty$ ($\hat h=0$ a.e. on $\{\rho=0\}$). By (S)
$$\|h\|_{H^s}\le C\|h\|_H\ (h\in H);\qquad h\in H^s,\ \hat h=0\text{ a.e. on }\{|\xi|<A\}\ \Rightarrow\ h\in H,\ \|h\|_H\le C\|h\|_{H^s}.\tag{2.1}$$
**2.2 Local roughness.** For a ball $B=B(c,\varrho)$, $\varrho\le1$, and $g\in C^2(B)$:
$$K_B(g):=\varrho^{-\gamma}\min_{P\in\mathcal P_D}\Big(\sup_B|g-P|+\varrho\sup_B|\nabla(g-P)|+\varrho^2\sup_B\|D^2(g-P)\|\Big).$$
This is a seminorm on $C^2(B)$ vanishing on $\mathcal P_D$ (the minimum is attained: $\sup_B|P|$ is a norm on the finite-dimensional space $\mathcal P_D$). If $\tilde g(y)=\varrho^{-\gamma}g(c+\varrho y)$, then $K_B(g)=K_{B(0,1)}(\tilde g)$. Since constants are in $\mathcal P_D$, $K_B(F-\ell)=K_B(F)$.

$H$ is the reproducing kernel space of the covariance $K_F$ of $F$, and $H\subset H^s\subset C^2$ ($s>\frac m2+2$). It is also the Cameron–Martin space of the law of $F$ on $C^2(\mathbb R^m)$ (and its restrictions to a closed ball $B$ form the one on $C^2(B)$): every continuous linear functional $\omega$ on these spaces is a pointwise limit of finite linear combinations of point evaluations (approximate derivatives by difference quotients and measures by
discrete ones), so $\omega(F)$ lies in the $L^2$-closure of the span of the values of $F$, and $\operatorname{Var}\omega(F)=\sup\{\omega(h)^2:h\in H,\|h\|_H\le1\}$.

**2.3 Textbook theorems used.** *Sard* for $C^1$ maps between open sets of $\mathbb R^k$; *area formula* (Federer, *Geometric Measure Theory*, 3.2.3): for $\Phi\in C^1(U;\mathbb R^k)$, $U\subset\mathbb R^k$ open, $E\subset U$ Borel and Borel $\psi\ge0$: $\int_E\psi(\Phi(x))|\det D\Phi(x)|dx=\int\psi(v)\#(E\cap\Phi^{-1}(v))dv$. *Milnor* (Proc. AMS 15 (1964), Lemma 1): $k$ real polynomials
$f_1,\dots,f_k$ on $\mathbb R^k$ whose gradients are linearly independent at all common zeros have at most $\prod\deg f_i$ common zeros.
*Borell–TIS* and *Gaussian isoperimetry* as in [BF] §1.5 (Adler–Taylor, *Random Fields and Geometry*, Thm 2.1.1; Bogachev, *Gaussian Measures*, Thm 4.3.3). *Alexander duality* (Hatcher, *Algebraic Topology*, Thm 3.44; integer coefficients). (Milnor's lemma was looked up; the locations in Federer and Hatcher are quoted from memory.)

## 3. Lemmas on the field

A family of balls has *overlap $\le N_1$ at each scale* if for every integer $q\ge0$ each point lies in at most $N_1$ of its balls with radius in $(2^{-q-1},2^{-q}]$. (Balls of different scales may be nested.)

**Lemma 3.1.** For every finite family $\mathfrak B$ of balls of radius $\le1$ with overlap $\le N_1$ at each scale and all $h\in H^s$: $\ \sum_{B\in\mathfrak B}K_B(h)^2\le CN_1\|h\|_{H^s}^2$.
*Proof.* Let $h=\sum_{j\ge0}h_j$, $\hat h_j=\hat h\mathbf 1_{A_j}$, $A_0=\{|\xi|\le1\}$, $A_j=\{2^{j-1}<|\xi|\le2^j\}$. Let $\Phi$ be a Schwartz function with $\hat\Phi$-multiplier equal to $1$ on $|\xi|\le1$, $\Phi_j=2^{jm}\Phi(2^j\cdot)$; then $h_j=h_j*\Phi_j$, and by Cauchy–Schwarz, for all $\alpha$,
$$|\partial^\alpha h_j(x)|^2\le C_\alpha2^{2j|\alpha|+jm}\int|h_j(y)|^2(1+2^j|x-y|)^{-m-1}dy.\tag{3.1}$$
Let $B\in\mathfrak B$ have radius $r\in(2^{-q-1},2^{-q}]$, $w_{B,j}(y)=(1+2^jd(y,B))^{-m-1}$, $I_{B,j}=2^{2js}\int|h_j|^2w_{B,j}$. If $j>q$, take $P=0$: $K_B(h_j)\le Cr^{-\gamma}(r2^j)^2(2^{jm}\int|h_j|^2w_{B,j})^{1/2}\le C2^{-(j-q)(\gamma-2)}I_{B,j}^{1/2}$. If $j\le q$, take for $P$ the Taylor polynomial of degree $D$ at the centre:
$K_B(h_j)\le Cr^{D+1-\gamma}\sup_B|\nabla^{D+1}h_j|\le C2^{-(q-j)(D+1-\gamma)}I_{B,j}^{1/2}$. (Both times $\gamma+\frac m2=s$.) Let $\mathfrak B_q$ be the balls of scale $q$. For $j>q$, $\sum_{B\in\mathfrak B_q}w_{B,j}\le\sum_{B\in\mathfrak B_q}w_{B,q}\le CN_1$; for $j\le q$, $\sum_{B\in\mathfrak B_q}w_{B,j}\le CN_12^{(q-j)m}$. As $2(D+1-\gamma)-m=2(D+1-s)$, with $\beta_1=\min(\gamma-2,D+1-s)>0$
$$\sum_{B\in\mathfrak B_q}K_B(h_j)^2\le CN_12^{-2\beta_1|j-q|}\,2^{2js}\|h_j\|_{L^2}^2 .$$
By (3.1), $\|\partial^\alpha h_j\|_\infty\le C2^{-j(\gamma-|\alpha|)}2^{js}\|h_j\|_{L^2}$, so $\sum h_j$ converges to $h$ in $C^2$ and $K_B(h)\le\sum_jK_B(h_j)$. By Cauchy–Schwarz $K_B(h)^2\le(\sum_j2^{-\beta_1|j-q|})\sum_j2^{\beta_1|j-q|}K_B(h_j)^2$. Sum over $B\in\mathfrak B_q$ and over $q$; $\sum_j2^{2js}\|h_j\|_{L^2}^2\le C\|h\|_{H^s}^2$. $\square$

**Lemma 3.2.** $F$ has $C^2$ paths, and $m_K:=\sup\{\mathbb EK_{B(c,r)}(F):c\in\mathbb R^m,0<r\le1\}<\infty$.
*Proof.* By stationarity $c=0$. Write $F=F_{\rm l}+F_{\rm h}$, independent, with spectral densities $\rho\mathbf 1_{|\xi|\le1/r}$, $\rho\mathbf 1_{|\xi|>1/r}$. *High part:* $X(y)=r^{-\gamma}F_{\rm h}(ry)$ satisfies, for $|\alpha|\le2$ (substitute $\eta=r\xi$, $2\gamma+m=2s$),
$\mathbb E|\partial^\alpha X(y)-\partial^\alpha X(y')|^2\le C\int_{|\eta|>1}|\eta|^{2|\alpha|-2s}\min(4,|\eta|^2|y-y'|^2)d\eta\le C|y-y'|^{2\vartheta_0}$ for a $\vartheta_0>0$, as $2s-4-m=2(\gamma-2)>0$; similarly the variances are bounded. So (Kolmogorov) $X$ has a $C^2$ version with $\mathbb E\|X\|_{C^2(B(0,1))}\le C$, and $K_{B(0,r)}(F_{\rm h})\le C\|X\|_{C^2(B(0,1))}$.
*Low part:* with the Taylor polynomial of degree $D$ at $0$, $K_{B(0,r)}(F_{\rm l})\le C\max_{|\alpha|=D+1}\sup_{B(0,1)}|X_\alpha|$, $X_\alpha(y)=r^{D+1-\gamma}(\partial^\alpha F_{\rm l})(ry)$. For every $\beta$, $\mathbb E|\partial^\beta X_\alpha|^2\le Cr^{2(D+1-\gamma)+2|\beta|}\int_{|\xi|\le1/r}|\xi|^{2(D+1+|\beta|)}\langle\xi\rangle^{-2s}d\xi\le C_\beta$, because
$2(D+1)-2s+m=2(D+1-\gamma)>0$. By the Sobolev inequality on $B(0,1)$, $\mathbb E\sup_{B(0,1)}|X_\alpha|\le C$. ($F_{\rm l}$ is a.s. smooth, so $F\in C^2$.) $\square$

**Lemma 3.3 (joint tails of the roughness).** There is $c_1>0$, depending on the field and on $N_1$, such that for every finite family $\mathfrak B$ as in Lemma 3.1 and numbers $t_B\ge2m_K$: $\ \mathbb P\{K_B(F)>t_B\ \forall B\in\mathfrak B\}\le\exp(-c_1\sum_Bt_B^2)$.
*Proof.* Let $T^2=\sum t_B^2$, $\beta_B=t_B/T$, $\Upsilon=\sum\beta_BK_B(F)$. By Hahn–Banach and separability of $C^2(B)$, $K_B(g)=\sup_n\omega_{B,n}(g)$ for countably many continuous linear functionals with $|\omega_{B,n}(g)|\le K_B(g)$ (note $K_B(-g)=K_B(g)$). So $\Upsilon$ is the supremum of a countable centred Gaussian family; the variance of a member is
$\sup_{\|h\|_H\le1}(\sum\beta_B\omega_{B,n_B}(h))^2\le\sup_{\|h\|_H\le1}\sum K_B(h)^2\le CN_1$ by Lemma 3.1 and (2.1). $\mathbb E\Upsilon\le m_K\sum\beta_B\le\sum t_B^2/(2T)=\frac T2$, while $\Upsilon>T$ on the event. Borell–TIS. $\square$

**Base scale.** Let $r_*=2^{-j_*}\le1/(16\sqrt m)$ (fixed in Lemma 3.4; it depends on the field), $Q_a=r_*(a+[0,1)^m)$, $z_a$ its centre ($a\in\mathbb Z^m$). A set $\mathcal C\subset\mathbb Z^m$ is *sparse* if $d(Q_a,Q_{a'})\ge1$ for distinct $a,a'\in\mathcal C$. For sparse $\mathcal C$ let $\mathcal D=\mathcal D(\mathcal C)=\bigcup_{a\in\mathcal C}B^\circ(z_a,2\sqrt mr_*)$.

**Lemma 3.4 (repairing low frequencies).** If $r_*$ is small enough, depending on $m,A$, then for every sparse $\mathcal C$ there is a linear map $\mathcal E:H^s\to H$ with $\mathcal E\varphi=\varphi$ on $\mathcal D$ and $\|\mathcal E\varphi\|_H\le C\|\varphi\|_{H^s}$.
*Proof.* Let $\Theta$ be a real even Schwartz function whose multiplier $\hat\Theta$ is $1$ for $|\xi|\le A$ and $0$ for $|\xi|\ge2A$ ($\widehat{\Theta*u}=\hat\Theta\hat u$). Let $\upsilon_0\in C_c^\infty(B(0,2))$, $\upsilon_0=1$ on $B(0,1)$, $0\le\upsilon_0\le1$, and $\upsilon(x)=\sum_{a\in\mathcal C}\upsilon_0((x-z_a)/(2\sqrt mr_*))$; the supports are in the disjoint balls $B(z_a,4\sqrt mr_*)\subset B(z_a,\frac14)$, and $\upsilon=1$ on
$\mathcal D$. Put $Su=\upsilon\cdot(\Theta*u)$. For all $\alpha$, $\sup_{B(z_a,1/4)}|\partial^\alpha(\Theta*u)|^2\le C_{\alpha,A}\int|u(y)|^2(1+|y-z_a|)^{-m-1}dy$, and the $z_a$ are $1$-separated; so $\|Su\|_{L^2}^2\le C_Ar_*^m\|u\|_{L^2}^2\le\frac14\|u\|_{L^2}^2$ for $r_*$ small, and $\|Su\|_{H^s}\le\|Su\|_{H^{\lceil s\rceil}}\le C(r_*,A)\|u\|_{L^2}$. Hence $\mathcal E\varphi:=\sum_{n\ge0}(S^n\varphi-\Theta*S^n\varphi)$ converges in
$H^s$, $\|\mathcal E\varphi\|_{H^s}\le C\|\varphi\|_{H^s}$, and its spectrum lies in $\{|\xi|\ge A\}$: by (2.1) $\|\mathcal E\varphi\|_H\le C\|\varphi\|_{H^s}$. On $\mathcal D$, $\Theta*S^n\varphi=S^{n+1}\varphi$, so the sum telescopes to $\varphi$. $\square$

**Lemma 3.5 (innovations).** Fix $\chi\in C_c^\infty(B^\circ(0,2))$, $0\le\chi\le1$, $\chi=1$ on $B(0,1)$. There is $\sigma\in(0,1]$ depending only on the field such that the following holds for every sparse $\mathcal C$. Let $B_i=B(c_i,\varrho_i)$, $1\le i\le L$, with $\varrho_i\in\{\frac14r_*2^{-j}:j\ge0\}$, $B(c_i,2\varrho_i)\subset\mathcal D$ and
$$|c_i-c_l|\ge3\varrho_i\quad\text{whenever }i\ne l,\ \varrho_i=\varrho_l.\tag{3.2}$$
Then there are a centred Gaussian field $F_0$ with $C^2$ paths and independent standard normal variables $\zeta_{i,q}$ ($i\le L$, $0\le q\le m$), independent of $F_0$, such that on $\mathcal D$, in law as random elements of $C^2(\mathcal D)$,
$$F=F_0+\sum_{i=1}^LG_i,\qquad G_i(x)=\sigma\varrho_i^\gamma\,\chi\Big(\frac{x-c_i}{\varrho_i}\Big)\Big(\zeta_{i,0}+\sum_{q=1}^m\zeta_{i,q}\frac{(x-c_i)_q}{\varrho_i}\Big).\tag{3.3}$$
*Proof.* Let $\varphi_{i,0}=\varrho_i^\gamma\chi((\cdot-c_i)/\varrho_i)$, $\varphi_{i,q}=\varphi_{i,0}\cdot(\cdot-c_i)_q/\varrho_i$. For $\mathsf c=(\mathsf c_{i,q})$ let $\Psi_j=\sum\mathsf c_{i,q}\varphi_{i,q}$ over the $i$ with $\varrho_i=\varrho^{(j)}:=\frac14r_*2^{-j}$, and $|\mathsf c^{(j)}|$ the $\ell^2$ norm of these coefficients. By (3.2) each point is in at most $C_m$ of the balls $B(c_i,2\varrho_i)$ of one scale; so
$\|\partial^\alpha\Psi_j\|_{L^2}^2\le C_\alpha(\varrho^{(j)})^{2\gamma-2|\alpha|+m}|\mathsf c^{(j)}|^2$, hence $\|\Psi_j\|_{H^t}\le C(\varrho^{(j)})^{s-t}|\mathsf c^{(j)}|$ for integers $0\le t\le\lceil s\rceil+1$, and by Hölder's inequality ($t\mapsto\log\|\Psi\|_{H^t}$ is convex) for all real $t\in[0,s+1]$. So
$$\Big\|\sum_j\Psi_j\Big\|_{H^s}^2\le2\sum_{j\le l}\|\Psi_j\|_{H^{s+1}}\|\Psi_l\|_{H^{s-1}}\le C\sum_{j\le l}2^{-(l-j)}|\mathsf c^{(j)}||\mathsf c^{(l)}|\le C|\mathsf c|^2 .$$
With Lemma 3.4, $\|\sum\mathsf c_{i,q}\mathcal E\varphi_{i,q}\|_H\le\sigma^{-1}|\mathsf c|$ for a suitable $\sigma>0$. By duality $\sigma^2\sum_{i,q}\langle v,\mathcal E\varphi_{i,q}\rangle_H^2\le\|v\|_H^2$ for $v\in H$; taking $v=\sum_kw_kK_F(x_k,\cdot)$ ($K_F$ the covariance) we see that $K_F(x,y)-\sigma^2\sum_{i,q}\mathcal E\varphi_{i,q}(x)\mathcal E\varphi_{i,q}(y)$ is positive
semidefinite. Let $F_0$ be a Gaussian field with this covariance and $\zeta_{i,q}$ independent of it. $F_0+\sigma\sum\zeta_{i,q}\mathcal E\varphi_{i,q}$ has the covariance of $F$, hence a $C^2$ version, so $F_0$ has a $C^2$ version, still independent of the $\zeta$'s. On $\mathcal D$, $\mathcal E\varphi_{i,q}=\varphi_{i,q}$. $\square$

**Lemma 3.6 (regularity).** Almost surely: (R1) $\nabla F\ne0$ on $\{F=\ell\}$; (R2) every critical point of $F$ is nondegenerate; (R3) $F\ne\ell$ on $\mathbb Q^m$; and for every coordinate plane $\Pi=\{x:x_i=v_i\ (i\notin I)\}$, $v\in\mathbb Q^m$, $|I|\ge1$, the restriction $F|_\Pi$ satisfies $\nabla(F|_\Pi)\ne0$ on $\{F|_\Pi=\ell\}$.
*Proof.* Let $B$ be a ball of radius $\varrho=r_*/4$. By Lemma 3.5 with $L=1$ (and stationarity), in law, $F=F_0+\sigma\varrho^\gamma(\zeta_0+\sum\zeta_q(x-c)_q/\varrho)$ on $B$ (the exceptional events are Borel in $C^2(B)$, so equality in law suffices). Fix $F_0\in C^2$. By Sard's theorem for the $C^1$ map $-\nabla F_0$ on $B^\circ$, for a.e. $(\zeta_1,\dots,\zeta_m)$ all critical points in $B^\circ$ are nondegenerate, hence isolated and at most countable; so for a.e. $\zeta_0$ the number $\ell$ is none of
the critical values. Cover $\mathbb R^m$ by countably many balls. The same argument in $\Pi\cap B$, with the variables $\zeta_0,\zeta_q$ ($q\in I$), gives the last claim. $\operatorname{Var}F(0)>0$ gives (R3). $\square$

## 4. Peaks and Bézout

**Lemma 4.1 (peaks; [BF] Lemma 2.1 for $C^2$ functions).** Let $u\in C^2(\mathbb R^m)$, $\nabla u\ne0$ on $Z(u)=\{u=0\}$, and let $\Gamma$ be a bounded component of $Z(u)$. Then $\mathbb R^m\setminus\Gamma$ has exactly two components, a bounded one $D_\Gamma$ and an unbounded one $E_\Gamma$, both with boundary $\Gamma$, and $D_\Gamma\subset\operatorname{conv}\Gamma$. There is exactly one component $\Omega_\Gamma\subset D_\Gamma$ of $\mathbb R^m\setminus Z(u)$
whose closure meets $\Gamma$; $\Gamma\subset\overline{\Omega_\Gamma}\subset D_\Gamma\cup\Gamma$; $\Gamma\mapsto\Omega_\Gamma$ is injective; every maximum point $x$ of $|u|$ on $\overline{\Omega_\Gamma}$ lies in $\Omega_\Gamma$, so $\nabla u(x)=0\ne u(x)$. If $\Gamma'\ne\Gamma$ is a bounded component with $\Gamma'\subset D_\Gamma$, then $\Gamma\subset E_{\Gamma'}$ and $\Omega_\Gamma\subset E_{\Gamma'}$.
*Proof.* $\Gamma$ is a compact connected $C^2$ hypersurface, and $(p,t)\mapsto p+t\nabla u(p)/|\nabla u(p)|$ is a $C^1$ diffeomorphism of $\Gamma\times(-\epsilon,\epsilon)$ onto a neighbourhood $\mathsf A$ of $\Gamma$ with $\mathsf A\cap Z(u)=\Gamma$; $\mathsf A\setminus\Gamma=\mathsf A^+\cup\mathsf A^-$ with $\mathsf A^\pm$ connected. $\Gamma$ is oriented by $\nabla u$, so $H^{m-1}(\Gamma;\mathbb Z)=\mathbb Z$, and by Alexander duality the complement of $\Gamma$ in the
sphere $\mathbb R^m\cup\{\infty\}$ has exactly two components; as $m\ge2$, removing the point $\infty$ does not disconnect the component containing it, so $\mathbb R^m\setminus\Gamma$ has two components, exactly one of them unbounded. Every component of $\mathbb R^m\setminus\Gamma$ has a boundary point, which lies on $\Gamma$, so it meets $\mathsf A\setminus\Gamma$ and contains $\mathsf A^+$ or $\mathsf A^-$; as there are two of them, one contains $\mathsf A^+$, the other $\mathsf A^-$, and $\Gamma$ is the boundary of both. From here on the proof of [BF] Lemma 2.1 applies word for word. $\square$

Let $\Omega_*$ be the almost sure event of Lemma 3.6, $f:=F-\ell$. On $\Omega_*$ let the *peak* $x_\Gamma$ of a bounded component $\Gamma$ of $\{F=\ell\}$ be the lexicographically smallest maximum point of $|f|$ on $\overline{\Omega_\Gamma}$, $Y$ the set of all peaks, $N^*(E)=\#(Y\cap E)$. On $\Omega_*$: **(P1)** $\Gamma\mapsto x_\Gamma$ is injective, peaks are critical points of $F$, and *different peaks lie in
different components of $\{f\ne0\}$*; **(P2)** if $\Gamma\subset E$, $E$ bounded and convex, then $x_\Gamma\in E$, so $N(f;E)\le N^*(E)$; **(P3)** $Y$ is finite in bounded sets (nondegenerate critical points are isolated).

**Lemma 4.2 (tall peaks).** On $\Omega_*$ let $B^\circ$ be an open ball, $P\in\mathcal P_D$, $|f-P|\le\tau$ on $B^\circ$. At most $2(D+1)^m$ peaks $y\in B^\circ$ satisfy $|f(y)|>2\tau$.
*Proof.* Let $y$ be such a peak, $\varsigma=\operatorname{sgn}f(y)$; then $\varsigma P(y)>\tau$. Let $V_y$ be the component of $\{x\in B^\circ:\varsigma P(x)>\tau\}$ containing $y$. On it $\varsigma f>0$, so $V_y$ lies in the component of $\{f\ne0\}$ containing $y$; by (P1) the $V_y$ are disjoint. For each sign, $\{\varsigma P-\tau>0\}\cap B^\circ$ has at most $(D+1)^m$ components ([BF] Lemma 3.1: for a
polynomial $p$ of degree $\le D$, $\{p>0\}\cap B^\circ(c,\rho)$ has at most $(D+1)^m$ components; proof: critical points of $p(x)(\rho^2-|x-c|^2)+v\cdot x$, and Milnor's lemma). $\square$

## 5. The key lemma: a count that is uniform over polynomials

**Lemma 5.1.** Let $B=B(c,\varrho)$, $0<\varrho\le1$, $g$ of class $C^2$ in a neighbourhood of $B$, $\ell\in\mathbb R$, $h>0$, $t=(t_0,\dots,t_m)\in(0,\infty)^{m+1}$, and let $U_0,\dots,U_m$ be independent and uniformly distributed on $[-1,1]$. Put $G(x)=\varrho^\gamma\big(t_0U_0+\sum_{q=1}^mt_qU_q(x-c)_q/\varrho\big)$. Then, with $C_1=C_1(m,D)$,
$$\mathbb E\,\#\{x\in B:\nabla(g+G)(x)=0,\ |g(x)+G(x)-\ell|\le h\varrho^\gamma\}\le C_1h\,(1+K_B(g))^m\,\varpi(t),\qquad\varpi(t)=(1+|t|)^m\prod_{q=0}^mt_q^{-1}.$$
*Proof.* Scaling ($\tilde g(y)=\varrho^{-\gamma}g(c+\varrho y)$, $\ell\to\varrho^{-\gamma}\ell$) reduces to $c=0$, $\varrho=1$. Let $K=K_B(g)$, $g=P+\mathsf R$, $P\in\mathcal P_D$, $|\mathsf R|,|\nabla\mathsf R|,\|D^2\mathsf R\|\le K$ on $B$. Let $b=(t_1U_1,\dots,t_mU_m)$. (The count is a Borel function of the $U_q$: it is the increasing limit, over dyadic partitions of $B$, of sums of indicators of $\sigma$-compact sets.) The critical points of $g+G$ are the solutions of $\nabla g(x)=-b$ and do not depend on $U_0$; for a.e. $b$ there are finitely many, because $\int\#(B\cap(-\nabla g)^{-1}(v))dv=\int_B|\det D^2g|<\infty$; for each of them the condition on the value confines $t_0U_0$ to an
interval of length $2h$, which has probability $\le h/t_0$. The density of $b$ at $v$ is $\prod_{q\ge1}(2t_q)^{-1}\mathbf 1\{|v_q|\le t_q\}$. So by the area formula the expectation is at most
$$\frac h{t_0}\prod_{q=1}^m\frac1{2t_q}\int_B|\det D^2g(x)|\,\mathbf 1\{|\partial_qg(x)|\le t_q,\ 1\le q\le m\}\,dx .$$
On the domain of integration $|\partial_qP|\le t_q+K=:T_q$. By the Laplace expansion of $\det(D^2P+D^2\mathsf R)$,
$$|\det D^2g|\le C_m\sum_{|I|=|J|}K^{m-|I|}\,\big|\det(\partial_i\partial_jP)_{i\in I,j\in J}\big|\qquad(I,J\subset\{1,\dots,m\}).$$
Fix $I,J$ with $|I|=|J|=k\ge1$ and the coordinates $x_{I^c}\in[-1,1]^{I^c}$. The minor is the Jacobian of the polynomial map $x_I\mapsto(\partial_jP)_{j\in J}$ of $\mathbb R^k$; by Sard and Milnor's lemma almost every value $v\in\mathbb R^k$ is taken at most $(D-1)^k$ times. By the area formula
$$\int_{\mathbb R^I}|\det(\partial_i\partial_jP)_{I,J}|\,\mathbf 1\{|\partial_jP|\le T_j\ \forall j\in J\}\,dx_I\le(D-1)^k\prod_{j\in J}2T_j .$$
The term with $k=0$ contributes at most $CK^m$. Integrate over $x_{I^c}$ and sum: $\int_B\dots\le C\sum_JK^{m-|J|}\prod_{j\in J}(t_j+K)\le C(1+K)^m(1+|t|)^m$. $\square$

*The point of the lemma:* the bound does not depend on the size of $P$, i.e. of the jet of the field at the scale $\varrho$, although $D^2g$ may be huge.

## 6. One family of balls

**Proposition 6.1.** There is $C_2$ (depending on the field) such that for every sparse $\mathcal C$, every family $B_i=B(c_i,\varrho_i)$ ($i\le L$) as in Lemma 3.5 with $\varrho_1\ge\varrho_2\ge\dots\ge\varrho_L$, and all $h_i>0$, $k_i\ge1$ the following holds. Let $E_1$ be the event that there are points $x_i\in B_i$ ($i\le L$) with
$$\nabla F(x_i)=0,\quad|F(x_i)-\ell|\le h_i\varrho_i^\gamma,\quad K_{B_i}(F)\le k_i\quad(1\le i\le L),\qquad x_l\notin B^\circ(c_i,2\varrho_i)\quad(l<i).$$
Then $\mathbb P(E_1)\le\prod_{i=1}^LC_2(1+k_i)^mh_i$.
*Proof.* $E_1$ is defined by closed conditions on $F|_{\mathcal D}\in C^2(\mathcal D)$ and on points $x_i$ of the compact sets $B_i$, so it is a closed event and we may use the representation (3.3). A standard normal variable has the law of $\tau U$ with $U$ uniform on $[-1,1]$ and $\tau>0$ independent of $U$ with density $2\tau^2\phi(\tau)$, $\phi$ the normal density (the density of $\tau U$ at $v$ is $\int_{|v|}^\infty\frac1{2\tau}2\tau^2\phi(\tau)d\tau=\phi(v)$). Write
$\zeta_{i,q}=\tau_{i,q}U_{i,q}$, all variables independent, $t_i=(\sigma\tau_{i,q})_{0\le q\le m}$, $U_i=(U_{i,q})_q$. *Fix $F_0$ and all $t_i$*; only the $U_i$ are random. Put $F_{(l)}=F_0+\sum_{i\le l}G_i$.
*(1) Roughness.* On $B_l$ the function $G_l$ is affine ($\chi=1$ there), so $K_{B_l}(F_{(l)})=K_{B_l}(F_{(l-1)})$. For $i>l$, $\varrho_i\le\varrho_l$ and $|\partial^\alpha G_i|\le C|t_i|\varrho_i^{\gamma-|\alpha|}$; so, by the bounded overlap at each scale and $\gamma>2$,
$$K_{B_l}\Big(\sum_{i>l}G_i\Big)\le\kappa_l:=C\sum_{p\ge0}2^{-p(\gamma-2)}\max\{|t_i|:i\in\mathcal I(l,p)\},\quad\mathcal I(l,p)=\{i>l:\varrho_i=2^{-p}\varrho_l,\ B(c_i,2\varrho_i)\cap B_l\ne\varnothing\}.$$
$\kappa_l$ depends only on the fixed $t$'s. So on $E_1$: $K_{B_l}(F_{(l-1)})\le k_l+\kappa_l$ for all $l$.
*(2) Integration from small to large balls.* On $E_1$, $x_l\notin B^\circ(c_i,2\varrho_i)$ for $i>l$, so $G_i=0$ near $x_l$ for $i>l$ and $F=F_{(l)}$ near $x_l$. Hence $\mathbf 1_{E_1}\le\prod_l\mathcal N_l\mathbf 1\{K_{B_l}(F_{(l-1)})\le k_l+\kappa_l\}$, $\mathcal N_l=\#\{x\in B_l:\nabla F_{(l)}(x)=0,|F_{(l)}(x)-\ell|\le h_l\varrho_l^\gamma\}$. The $l$-th factor is a Borel function of $U_1,\dots,U_l$ (with $0\cdot\infty=0$; it is a.s. finite). Integrate over $U_L$ first,
with $U_1,\dots,U_{L-1}$ fixed: Lemma 5.1 with $g=F_{(L-1)}$ bounds the expectation of the last factor by $C_1h_L(1+k_L+\kappa_L)^m\varpi(t_L)$. Then integrate over $U_{L-1}$, and so on:
$$\mathbb P(E_1\mid F_0,(t_i))\le\prod_{l=1}^LC_1h_l(1+k_l+\kappa_l)^m\varpi(t_l)\le\prod_{l=1}^LC_1h_l(1+k_l)^m\cdot\prod_{l=1}^L(1+\kappa_l)^m\varpi(t_l).$$
*(3) Expectation over the $t_i$.* By Cauchy–Schwarz it remains to bound $\mathbb E\prod_l\varpi(t_l)^2$ and $\mathbb E\prod_l(1+\kappa_l)^{2m}$ by $C^L$. The $t_l$ are i.i.d., and $\mathbb E\varpi(t_l)^2<\infty$ because $1+|t_l|\le\prod_q(1+\tau_{l,q})$ (as $\sigma\le1$) and $\int_0^\infty\tau^{-2}(1+\tau)^{2m}2\tau^2\phi(\tau)d\tau<\infty$. Next, $(1+x)^{2m}\le C_\epsilon e^{\epsilon x^2}$ and
$$\sum_l\kappa_l^2\le C\sum_l\sum_p2^{-p(\gamma-2)}\sum_{i\in\mathcal I(l,p)}|t_i|^2=C\sum_i|t_i|^2\sum_p2^{-p(\gamma-2)}\#\{l:i\in\mathcal I(l,p)\}\le C_3\sum_i|t_i|^2,$$
since for given $i,p$ the centres of the balls $B_l$ with $i\in\mathcal I(l,p)$ are $3\varrho_l$-separated and within $3\varrho_l$ of $c_i$. For $\epsilon$ small, $\mathbb Ee^{\epsilon C_3|t_i|^2}<\infty$. $\square$

## 7. The tree of crowded cubes and the selection of peaks

*Dyadic cubes* are the half-open cubes $2^{-j}r_*(b+[0,1)^m)$, $b\in\mathbb Z^m$, $j\ge0$. Let $M\ge4\sqrt m$ be a power of 2 and $N_0=5(D+1)^mM^m$. Let $\mathcal C$ be finite and sparse. On $\Omega_*$ let $\mathcal T$ be the (finite) set of dyadic cubes $Q$, contained in some $Q_a$, $a\in\mathcal C$, with $\#(Y\cap Q)\ge N_0$ (*crowded* cubes). Every dyadic ancestor in $Q_a$ of a crowded cube is crowded. If $Q_a$ is crowded and $y$ is a peak
in it, let $Q$ be the smallest crowded cube containing $y$; the child of $Q$ that contains $y$ is not crowded, so it contains fewer than $N_0$ peaks. Hence
$$\sum_{a\in\mathcal C}N^*(Q_a)\le N_0|\mathcal C|+2^mN_0|\mathcal T|.\tag{7.1}$$
For $\delta\in\{2^{-j}r_*\}$ let $\Gamma(\delta)=\frac\delta{8\sqrt m}\mathbb Z^m$; every point is within $\delta/16$ of $\Gamma(\delta)$. $c(Q)$ denotes the centre of $Q$.

**Lemma 7.1 (selection).** On $\Omega_*$, if $\mathcal T\ne\varnothing$, there are $L\ge1$, peaks $x_1,\dots,x_L$ in $\bigcup_{\mathcal C}Q_a$, dyadic numbers $r_i\le\delta_i$ in $\{2^{-j}r_*:j\ge0\}$, dyadic cubes $Q_i'\ni x_i$ of side $r_i/M$, points $c_i\in\Gamma(\delta_i)$, and a map $p$ from the set of $i$ that are not *roots* to $\{1,\dots,L\}$, $p(i)<i$, such that with $u_i=\log_2(\delta_i/r_i)$ and $B_i'=B(c(Q_i'),\sqrt mr_i/M)$:
- (a) $|F(x_i)-\ell|\le2K_{B_i'}(F)(\sqrt mr_i/M)^\gamma$;
- (b) $|x_i-x_l|\ge\max(r_i,r_l)$ for $i\ne l$;
- (c) $\delta_1\ge\delta_2\ge\dots$, $|x_i-x_l|\ge\delta_i$ for $l<i$, and $|x_i-c_i|\le\delta_i/16$;
- (d) $\delta_i=r_*$ if $i$ is a root; otherwise $\delta_i\le|x_i-x_{p(i)}|<2\delta_i$ and $r_{p(i)}\le\delta_i\le\delta_{p(i)}$;
- (e) $|\mathcal T|\le9^m\sum_{i=1}^L(1+u_i)$.

*Proof.* All choices below (ties in orders, $Q'$, $x_Q$, $x_1$, $x_{i+1}$, $c_i$, $p(i)$) are made by a fixed deterministic rule, for example lexicographically. *Low peaks.* Let $\mathcal L$ be the set of minimal crowded cubes (pairwise disjoint). $Q\in\mathcal L$ of side $r_Q$ is the union of $M^m$ dyadic cubes of side $r_Q/M$; one of them, $Q'$, contains at least $5(D+1)^m$ peaks. $Q'\subset B^\circ(c(Q'),\sqrt mr_Q/M)$; by definition of $K$ there is $P\in\mathcal P_D$ with $|f-P|\le\tau:=K_{B(c(Q'),\sqrt mr_Q/M)}(F)(\sqrt mr_Q/M)^\gamma$ on this ball; by Lemma 4.2 some peak $x_Q\in Q'$ has
$|f(x_Q)|\le2\tau$.
*Thinning.* Go through $\mathcal L$ in an order of nondecreasing side and select $Q$ if $|x_Q-x_{\tilde Q}|\ge r_Q$ for all previously selected $\tilde Q$. Let $\mathcal L'$ be the set of selected cubes: (b) holds for them. Let $\mathcal T'$ be the set of dyadic cubes of side $\le r_*$ that contain a cube of $\mathcal L'$. *Claim: every $R\in\mathcal T$ equals or touches a cube of $\mathcal T'$ of the same side; so $|\mathcal T|\le3^m|\mathcal T'|$.* $R$ contains some $Q\in\mathcal L$.
If $Q\in\mathcal L'$, $R\in\mathcal T'$. If not, there is $\tilde Q\in\mathcal L'$ with $r_{\tilde Q}\le r_Q$ and $|x_Q-x_{\tilde Q}|<r_Q$; the dyadic cube of side $r_Q$ containing $x_{\tilde Q}$ contains $\tilde Q$, and equals or touches $Q$; the same is then true for the dyadic ancestors of the two cubes with the side of $R$.
*Order.* Let $x_1$ be any of the points $x_Q$, $Q\in\mathcal L'$, $d_1=\infty$, and choose recursively $x_{i+1}$ among the remaining points so that $d_{i+1}:=d(x_{i+1},\{x_1,\dots,x_i\})$ is maximal. Then $d_1\ge d_2\ge\dots$. Let $r_i$, $Q'_i$ be the $r_Q$, $Q'$ belonging to $x_i$, and $\delta_i$ the largest element of $\{2^{-j}r_*:j\ge0\}$ with $\delta_i\le d_i$. By (b), $d_i\ge r_i$, so $\delta_i\ge r_i$. Choose
$c_i\in\Gamma(\delta_i)$ with $|c_i-x_i|\le\delta_i/16$. This gives (a), (b), (c). $i$ is a root if $d_i\ge r_*$; otherwise $\delta_i\le d_i<2\delta_i$; let $p(i)<i$ be an index with $|x_i-x_{p(i)}|=d_i$. By (b) $r_{p(i)}\le d_i$, hence $r_{p(i)}\le\delta_i$; and $\delta_i\le\delta_{p(i)}$ by monotonicity. This is (d).
*(e).* Let $R\in\mathcal T'$ have side $\rho$. *Claim: there is $i$ with $r_i\le\rho\le\delta_i$ and $d(x_i,R)<\rho$.* $R$ contains a selected cube, with point $x_{i_0}$, so $r_{i_0}\le\rho$. Let $k\ge1$ be the number of indices with $d_i\ge\rho$ (an initial segment); $\delta_i\ge\rho$ for $i\le k$. If $i_0\le k$, take $i=i_0$. If $i_0>k$, then by maximality in the choice of $x_{k+1}$ every point, in particular $x_{i_0}$, is at distance $\le d_{k+1}<\rho$
from some $x_i$, $i\le k$, and by (b) $r_i\le|x_i-x_{i_0}|<\rho$. This proves the claim. For given $i$ and $\rho$ at most $3^m$ dyadic cubes $R$ of side $\rho$ have $d(x_i,R)<\rho$, and the number of dyadic $\rho\in[r_i,\delta_i]$ is $1+u_i$. So $|\mathcal T'|\le3^m\sum_i(1+u_i)$. $\square$

## 8. The union bound; proof of Theorem 2

**Data.** Fix a finite sparse $\mathcal C$. *Data* $\mathfrak d$ consist of a finite rooted forest and, for every node $i$, of a dyadic number $\delta_i$, $c_i\in\Gamma(\delta_i)$, $u_i\in\mathbb N_0$, a dyadic cube $Q'_i$ of side $2^{-u_i}\delta_i/M$ meeting $B(c_i,\delta_i/16)$, and $k_i\in\{1,2,4,\dots\}$, with these rules ($r_i:=2^{-u_i}\delta_i$, $\varrho_i:=\delta_i/4$):
roots have $\delta_i=r_*$ and $d(c_i,Q_a)\le r_*/16$ for some $a\in\mathcal C$; a child $i$ of $p$ has $\delta_i\in\{2^vr_p:0\le v\le u_p\}$ and $|c_i-c(Q_p')|\le4\delta_i$; different nodes have different pairs $(\delta_i,c_i)$. (The forest carries no order.) $\mathfrak d$ is *admissible* if the balls $B(c_i,\varrho_i)$ satisfy the hypotheses of Lemma 3.5 and the cubes $Q'_i$ of equal side are pairwise different.

On $\Omega_*\cap\{\mathcal T\ne\varnothing\}$ the selection of Lemma 7.1, with $k_i$ the smallest element of $\{1,2,4,\dots\}$ that is $\ge\max(K_{B_i}(F),K_{B_i'}(F))$, $B_i=B(c_i,\varrho_i)$, defines admissible data: $|c_i-c(Q'_p)|\le\frac{\delta_i}{16}+2\delta_i+\frac{\sqrt mr_p}{2M}\le4\delta_i$ for $p=p(i)$; if $\delta_i=\delta_l$, $i\ne l$, then $|x_i-x_l|\ge\delta_i$ by (c), so $|c_i-c_l|\ge\frac78\delta_i\ge3\varrho_i$; $B(c_i,2\varrho_i)$ lies in the ball of
radius $\frac{\sqrt m}2r_*+\frac{r_*}{16}+\frac{r_*}2<2\sqrt mr_*$ about $z_a$ if $x_i\in Q_a$; and $Q'_i\ne Q'_l$ if $r_i=r_l$, because $|x_i-x_l|\ge r_i>\operatorname{diam}Q_i'$. Let $E(\mathfrak d)$ be the event that the selection has the data $\mathfrak d$.

**Lemma 8.1.** With $\varepsilon_1:=\frac{\gamma-m}{2\gamma}\in(0,\frac12)$ and $\beta:=\frac{\gamma-m}2>0$ there are $C_4,c_4>0$, *independent of $M$*, such that for all admissible $\mathfrak d$: $\ \mathbb P^*(E(\mathfrak d))\le\prod_iw(u_i,k_i)$, $\ w(u,k)=C_4(1+k)^{m+1}e^{-c_4k^2}(2^{-u}/M)^{m+\beta}$.
*Proof.* Order the nodes so that $\varrho_1\ge\varrho_2\ge\dots$. *First bound.* On $E(\mathfrak d)$ the peaks satisfy the conditions of $E_1$ in Proposition 6.1 with $h_i=2k_i(\sqrt mr_i/M)^\gamma\varrho_i^{-\gamma}=2k_i(4\sqrt m2^{-u_i}/M)^\gamma$, by (a) and the choice of $k_i$; the exclusion holds because $|x_l-c_i|\ge\delta_i-\frac{\delta_i}{16}>\frac{\delta_i}2=2\varrho_i$ whenever $\delta_l\ge\delta_i$, $l\ne i$ (by (c), $|x_l-x_i|\ge\min(\delta_i,\delta_l)$ for all
$l\ne i$). So $\mathbb P^*(E(\mathfrak d))\le\prod C(1+k_i)^{m+1}(2^{-u_i}/M)^\gamma$. *Second bound.* If $k_i\ge2$, one of $K_{B_i}(F),K_{B_i'}(F)$ exceeds $k_i/2$. For each of the at most $2^{\#}$ choices (one ball for every node with $k_i\ge4m_K$, $k_i\geq2$), the chosen balls have radii $\le1$ and overlap $\le C_m$ at each scale (for the $B'_i$: at one scale the cubes $Q'_i$ are different dyadic cubes of the same side). Lemma 3.3
(for the indexed family; a ball may occur twice) gives $\mathbb P^*(E(\mathfrak d))\le\prod_iCe^{-ck_i^2}$. *Combination.* $\min(x,y)\le x^{1-\varepsilon_1}y^{\varepsilon_1}$ and $\gamma(1-\varepsilon_1)=\frac{\gamma+m}2=m+\beta$. $\square$

**Proposition 8.2.** $M$ can be fixed, depending on the field, such that with $\theta:=\frac{\beta\log2}4$, for every finite sparse $\mathcal C$ and $T>0$: $\ \mathbb P^*\{|\mathcal T|\ge T\}\le\exp(-9^{-m}\theta T+\theta|\mathcal C|)$.
*Proof.* By Lemma 7.1(e) and the union bound, $\mathbb P^*\{|\mathcal T|\ge T\}\le e^{-9^{-m}\theta T}\sum_{\mathfrak d}\prod_iw(u_i,k_i)e^{\theta(1+u_i)}$, the sum being over all data (dropping admissibility). *One node:* given $(\delta_i,c_i)$ and $u$ there are at most $C(2^uM)^m$ cubes $Q'_i$, so $\sum_{Q_i',k_i}w(u,k_i)\le C_5M^{-\beta}2^{-\beta u}$, $C_5$ independent of $M$. *Trees:* let $C_6=C_6(m)$ be such that for every $\delta$ at most $C_6$ points of $\Gamma(\delta)$ lie in
a ball of radius $4\delta$, and at most $C_6$ points of $\Gamma(r_*)$ within $r_*/16$ of a cube $Q_a$. Let $W_n$ be the supremum over $(\delta,c)$ of the sum of $\prod w\,e^{\theta(1+u)}$ over all data trees with at most $n$ generations whose root has the given $(\delta,c)$ ($W_0=0$). A node with parameter $u$ may have a child at each of $u+1$ scales $\delta'$ and at each of at most $C_6$ points; for each such pair $(\delta',c')$ there is no child or one, with its subtree. Hence
$$W_{n+1}\le\sum_{u\ge0}C_5M^{-\beta}2^{-\beta u}e^{\theta(1+u)}(1+W_n)^{C_6(u+1)} .$$
If $W_n\le\theta/C_6$, then $(1+W_n)^{C_6(u+1)}\le e^{\theta(u+1)}$ and $W_{n+1}\le C_5M^{-\beta}e^{2\theta}\sum_u2^{-\beta u/2}\le\theta/C_6$, *provided $M$ is large enough; we fix such an $M$*. So $W_n\le\theta/C_6$ for all $n$, and the sum over all data is at most $(1+\theta/C_6)^{C_6|\mathcal C|}\le e^{\theta|\mathcal C|}$. $\square$

**Proof of Theorem 2.** *Sparse sets of small cubes.* Let $\mathcal C$ be finite and sparse, $\kappa_a\ge1$. If $N^*(Q_a)\ge\kappa_a$ for all $a\in\mathcal C$, (7.1) gives $|\mathcal T|\ge T:=(\sum\kappa_a-N_0|\mathcal C|)/(2^mN_0)$. By Proposition 8.2 (trivially if $T\le0$) $\mathbb P^*\{N^*(Q_a)\ge\kappa_a\ \forall a\in\mathcal C\}\le C^{|\mathcal C|}e^{-c\sum\kappa_a}$, $c=9^{-m}\theta/(2^mN_0)$.
*All finite sets of small cubes.* With $p_*=\lceil1/r_*\rceil+1$, each residue class mod $p_*$ is sparse. The probability of an intersection of $P=p_*^m$ events is at most the geometric mean of the probabilities; so the same bound holds with $C^{1/P},c/P$. (Classes with no element contribute the factor 1.)
*Unit cells.* $a+[0,1)^m$ is the union of $r_*^{-m}$ cubes $Q_b$; if it contains $\kappa_a$ peaks, one of them contains at least $\lceil r_*^m\kappa_a\rceil$. Union bound over the choices of these cubes. $\square$

## 9. From Theorem 2 to Theorem 1

This is the argument of [BF] §11 (Gaussian isoperimetry); we give it in full, except for the proofs of two elementary lemmas. $f=F-\ell$.

**9.1 Core estimate.** *For every $\eta>0$ there are $M_1\in\mathbb N$, $c>0$ such that for every finite nonempty $\mathcal C\subset\mathbb Z^m$, with $\mathsf N_a=N^*(a+[0,1)^m)$: $\ \mathbb P^*\{\sum_{a\in\mathcal C}\mathsf N_a\mathbf 1\{\mathsf N_a\ge M_1\}\ge\eta|\mathcal C|\}\le e^{-c\eta|\mathcal C|}$.*
*Proof.* Let $C,c_5$ be the constants of Theorem 2, $\vartheta=c_5/2$. As $e^{\vartheta x\mathbf 1\{x\ge M_1\}}\le1+\sum_{\kappa\ge M_1}\mathbf 1\{x=\kappa\}e^{\vartheta\kappa}$ for $x\in\mathbb N_0$, expanding the product and Theorem 2 give $\mathbb E^*\exp(\vartheta\sum_a\mathsf N_a\mathbf 1\{\mathsf N_a\ge M_1\})\le\big(1+\sum_{\kappa\ge M_1}Ce^{-c_5\kappa/2}\big)^{|\mathcal C|}\le e^{\vartheta\eta|\mathcal C|/2}$ for $M_1$ large. Chebyshev. $\square$

**9.2 Cameron–Martin bound.** $\sum_{u\in\mathbb Z^m}\sup_{u+[0,1]^m}(|h|+|\nabla h|)^2\le C_7\|h\|_H^2$ for $h\in H$: there is an integer $n_0\in(\frac m2+1,s]$; by the Sobolev embedding $H^{n_0}\subset C^1$ on unit cubes the left side is $\le C\sum_{|\alpha|\le n_0}\|\partial^\alpha h\|_{L^2}^2\le C\|h\|_{H^s}^2$; use (2.1).

**9.3 The constant $\nu(\ell)$.** $\mathsf g(t)=\mathbb EN(f;(0,t)^m)\le(t+1)^m\sup_a\mathbb E^*\mathsf N_a<\infty$ by (P2) and Theorem 2 (one cell), and $\mathsf g(t)\ge\lfloor t/t_0\rfloor^m\mathsf g(t_0)$ for $t\ge t_0$ (disjoint translates of $(0,t_0)^m$ in $(0,t)^m$, stationarity). Hence $\lim_{t\to\infty}t^{-m}\mathsf g(t)=\sup_{t>0}t^{-m}\mathsf g(t)=:\nu(\ell)<\infty$. (By Nazarov–Sodin this is
their constant when $\ell=0$; not needed.)

**9.4 Tiles.** Let $\mathsf l\in\mathbb N$, $\mathsf l\ge6$, $Q_{(j)}=\mathsf lj+[0,\mathsf l)^m$ ($j\in\mathbb Z^m$), $\bar Q_{(j)}$, $Q^\circ_{(j)}$ its closure and interior, $Q^1_{(j)}=\{d(\cdot,\bar Q_{(j)})<1\}$. For a face $\sigma$ of $\bar Q_{(j)}$ with $1\le\dim\sigma\le m-1$: $\sigma^\circ$ = relative interior, $\sigma^1=\{x\in\operatorname{aff}\sigma:d(x,\sigma)<1\}$, $u|_\sigma$ = restriction to $\operatorname{aff}\sigma$. For $u\in C^2(\mathbb R^m)$ let
$a_j(u)=N(u;Q^\circ_{(j)})$, $a^1_j(u)=N(u;Q^1_{(j)})$, $b_j(u)=1+\sum_\sigma N(u|_\sigma;\sigma^\circ)$, $b_j^1(u)=1+\sum_\sigma N(u|_\sigma;\sigma^1)$.

*Quoted lemmas (elementary, deterministic; [BF] §11).*
- **[BF] Lemma 11.1 (stability).** $K\subset\mathbb R^k$ compact, $K_1=\{d(\cdot,K)\le1\}$, $u,v\in C^2(\mathbb R^k)$, $\mu>0$, $|u-v|<\mu$, $|\nabla u-\nabla v|<\mu$ and $\max(|v|,|\nabla v|)\ge3\mu$ on $K_1$. Then the components of $Z(u)$ contained in $K$ can be mapped injectively to components of $Z(v)$ contained in $\{d(\cdot,K)<1\}$. Consequently $u\mapsto N(u;U)$ ($U$ bounded open) is lower semicontinuous, hence
Borel, on $\{u\in C^2:|u|+|\nabla u|>0\}$.
- **[BF] Lemma 11.3 (decomposition).** If $u=f(\omega)$ has the properties of Lemma 3.6 and Lemma 4.1 (and $u\ne0$ on $\mathbb Z^m$), then for every bounded open convex $S'$, with $J=\{j:\bar Q_{(j)}\cap S'\ne\varnothing\}$, and every $\mathsf M\ge1$
$$N(u;S')\le\sum_{j\in J}\min(a_j(u),\mathsf M)+\sum_{j\in J}\min(b_j(u),\mathsf M)+\sum_{j\in J}(N^*(Q_{(j)})-\mathsf M)_+.\tag{9.1}$$
(Assign $\Gamma\subset S'$ to the tile containing $x_\Gamma$. If $\Gamma\not\subset Q^\circ_{(j)}$, either $\Gamma$ meets $\partial Q_{(j)}$, and then it contains a component of $Z(u|_\sigma)$ inside $\sigma^\circ$ for a face $\sigma$ of minimal dimension met by $\Gamma$; or $\Gamma$ surrounds $\bar Q_{(j)}$, and by the last statement of Lemma 4.1 at most one component surrounding the tile has its peak in it.)

*Means.* $\mathbb Ea_0^1(f)\le\mathsf g(\mathsf l+2)\le\nu(\ell)(\mathsf l+2)^m$ by 9.3. And $\mathbb Eb^1_0(f)\le C_8\mathsf l^{m-1}$: for $\dim\sigma=1$, let $I\subset\operatorname{aff}\sigma$ be a segment in a ball $B$ of radius $\varrho=r_*/4$; by Lemma 3.5 with one ball, on $B$, in law, $F=g+\sigma_*\varrho^\gamma\zeta_0$ with $\zeta_0$ independent of the $C^2$ field $g$ ($\sigma_*$ is the constant $\sigma$ of that lemma), and by the area formula in dimension one
$\mathbb E[\#\{x\in I:F(x)=\ell\}\mid g]\le(2\pi)^{-1/2}(\sigma_*\varrho^\gamma)^{-1}\int_I|\partial_Ig|dx$, where $\partial_Ig=\partial_IF$ has finite mean. For $2\le k=\dim\sigma\le m-1$ the field $F|_\sigma$ on $\mathbb R^k$ has the spectral density $\rho_k(\xi')=\int_{\mathbb R^{m-k}}\rho(\xi',\xi'')d\xi''$, which satisfies (S) in dimension $k$ with $s_k=s-\frac{m-k}2$ and the same $A$; and $s_k>\frac{3k}2$ because $s>\frac{3m}2$, $k\le m$.
So Theorem 2 in dimension $k$ bounds the mean number of peaks of $F|_\sigma-\ell$ in each unit cell, and $\sigma^1$ is convex and covered by $(\mathsf l+4)^k$ unit cells.

*Mixing.* $\operatorname{Cov}(F(0),F(x))\to0$ as $|x|\to\infty$ (Riemann–Lebesgue, $\rho\in L^1$). Hence for bounded Borel $\Psi$ on $C^2(\mathbb R^m)$, $\operatorname{Cov}(\Psi(F),\Psi(F(\cdot+x)))\to0$: approximate $\Psi(F)$ in $L^2$ by bounded continuous functions of finitely many values of $F$. So $\operatorname{Var}(|J|^{-1}\sum_{j\in J}\Psi(F(\cdot+\mathsf lj)))\to0$ as $|J|\to\infty$.

**9.5 Proof of Theorem 1.** $\nu(\ell)$ exists by 9.3. Let $\varepsilon>0$, $\eta=\varepsilon/10$. Call $u$ *$\mu$-good at $j$* if $\max(|u|,|\nabla u|)\ge3\mu$ on $\overline{Q^1_{(j)}}$ and $\max(|u|_\sigma|,|\nabla(u|_\sigma)|)\ge3\mu$ on $\overline{\sigma^1}$ for all faces $\sigma$ of $\bar Q_{(j)}$, $1\le\dim\sigma\le m-1$. Choose in this order:
1. $\mathsf l\ge6$ with $\mathbb Ea^1_0(f)\le(\nu(\ell)+\eta)\mathsf l^m$ and $\mathbb Eb^1_0(f)\le\frac\eta{16}\mathsf l^m$;
2. $\mathsf M=\mathsf l^mM_1$ with $M_1=M_1(\eta)$ from 9.1, and $\bar\delta=\eta\mathsf l^m/(4\mathsf M)$;
3. $\mu>0$ with $\mathbb P\{f\text{ not }\mu\text{-good at }0\}\le\bar\delta/8$ (possible: as $\mu\downarrow0$ these events decrease, by compactness, to an event excluded by Lemma 3.6);
4. $R_0$ large.

Let $S'=RS$, $J$ as in (9.1). As $S$ is convex and contains a ball about $0$, $\operatorname{vol}(RS)\le\mathsf l^m|J|\le(1+o(1))\operatorname{vol}(RS)$, $R\to\infty$.
*Typical event.* Let $\mathcal A\subset C^2(\mathbb R^m)$ be the Borel set of all $u$ with $|u|+|\nabla u|>0$, the same for the restrictions to the planes $\operatorname{aff}\sigma$, and
$$\#\{j\in J:u\text{ not }\mu\text{-good at }j\}\le\bar\delta|J|,\quad\sum_J\min(a_j^1(u),\mathsf M)\le(\nu(\ell)+2\eta)\mathsf l^m|J|,\quad\sum_Jb_j^1(u)\le\eta\mathsf l^m|J| .$$
By stationarity and Markov the first condition fails for $f$ with probability $\le\frac18$ and the third with probability $\le\frac1{16}$; the second fails with probability $o(1)$ by 9.4 (mixing) and Chebyshev. So $\mathbb P\{f\in\mathcal A\}\ge\frac12$ for $R\ge R_0$.
*Isoperimetry.* Let $\varkappa^2=\bar\delta\mu^2|J|/(2^mC_7)$. The law of $F$ on the separable Fréchet space $C^2(\mathbb R^m)$ is a centred Gaussian measure with Cameron–Martin space $H$ (§2.2); the isoperimetric inequality for the set $\ell+\mathcal A$ shows that outside an event of outer probability $\le e^{-\varkappa^2/2}$, $f=v+h$ with $v\in\mathcal A$, $h\in H$, $\|h\|_H\le\varkappa$. Fix such a realisation (with (9.1) for $u=f$).
Let $J_1=\{j\in J:\sup_{\overline{Q^1_{(j)}}}(|h|+|\nabla h|)\ge\mu\}$. A unit cell $w+[0,1]^m$, $w\in\mathbb Z^m$, meets $\overline{Q^1_{(j)}}$ for at most $2^m$ indices $j$; so 9.2 gives $\mu^2|J_1|\le2^mC_7\varkappa^2$, i.e. $|J_1|\le\bar\delta|J|$. If $j\in J\setminus J_1$ and $v$ is $\mu$-good at $j$, the stability lemma for $(f,v)$, with $K=\bar Q_{(j)}$ and, for the restrictions, $K=\sigma$, gives
$a_j(f)\le a_j^1(v)$, $b_j(f)\le b_j^1(v)$. At most $2\bar\delta|J|$ indices are left out. So the first two sums in (9.1) are together at most $(\nu(\ell)+2\eta)\mathsf l^m|J|+\eta\mathsf l^m|J|+4\bar\delta\mathsf M|J|=(\nu(\ell)+4\eta)\mathsf l^m|J|$.
*Tails.* $(N^*(Q_{(j)})-\mathsf M)_+\le\sum(\mathsf N_a-M_1)_+$ over the $\mathsf l^m$ unit cells of $Q_{(j)}$; by 9.1 for the $\mathsf l^m|J|$ unit cells of the tiles $j\in J$, the third sum in (9.1) is $\le\eta\mathsf l^m|J|$ outside an event of outer probability $\le e^{-c\eta\mathsf l^m|J|}$.
*Conclusion.* Outside events of total outer probability $\le e^{-\varkappa^2/2}+e^{-c\eta\mathsf l^m|J|}\le Ce^{-c'R^m}$: $N_S(R;f)\le(\nu(\ell)+5\eta)\mathsf l^m|J|\le(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)$ for $R\ge R_0$. $\square$

## 10. Theorem 3, Corollary 4, finite range

**Proof of Theorem 3.** Let $\kappa_0\ge2A+2$ with $(\kappa_0/2\pi)^m\ge2(\nu(\ell)+\varepsilon)$, $p_n=\frac{2\pi}{\kappa_0}n$, $P_n=p_n+[-\frac\pi{2\kappa_0},\frac\pi{2\kappa_0}]^m$ ($n\in\mathbb Z^m$; disjoint cubes). Let $\mathsf v=\psi-1$, $\psi\ge0$ smooth, $\frac{2\pi}{\kappa_0}\mathbb Z^m$-periodic, supported in $\bigcup_nB(p_n,\frac\pi{4\kappa_0})$, with mean $1$ over a period and maximum at the $p_n$; so $\psi(p_n)\ge2$. Then
$\mathsf v(p_n)\ge1$, $\mathsf v=-1$ on $\partial P_n$, and $\mathsf v=\sum_{n\ne0}\mathsf v_ne^{i\kappa_0n\cdot x}$ with rapidly decreasing coefficients. Let $\Theta_1$ be a real Schwartz function with integral 1 whose multiplier is supported in $\{|\xi|\le1\}$, $\eta_R=\mathbf 1_{RS+B(0,d)}*\Theta_1$, $h_R=\mathsf a\,\eta_R\mathsf v$. The spectrum of $h_R$ lies in $\bigcup_{n\ne0}\{|\xi-\kappa_0n|\le1\}\subset\{|\xi|\ge A\}$, so by (2.1)
$\|h_R\|_H^2\le C\|h_R\|_{H^s}^2\le C'\|\eta_R\|_{H^{\lceil s\rceil}}^2\le C''R^m$ for $R\ge1$ ($\mathsf v$ is bounded with all derivatives). For $d$ large, $|h_R-\mathsf a\mathsf v|\le\mathsf a/8$ on $RS$. Choose $\mathsf a$ with $\mathbb P\{\sup_{P_0}|F-\ell|\ge\mathsf a/2\}\le\frac18$. If $P_n\subset RS$ and $\sup_{P_n}|F-\ell|<\mathsf a/2$, then $F-\ell+h_R$ is positive at $p_n$ and negative on
$\partial P_n$, so it has a zero in $\operatorname{int}P_n$, whose component does not meet $\partial P_n$ and lies in $\operatorname{int}P_n$. The number $T_R$ of $n$ with $P_n\subset RS$ is $\sim(\kappa_0/2\pi)^m\operatorname{vol}(RS)$. By Markov, with probability $\ge\frac12$ at most $T_R/4$ of these $n$ violate the condition, and then $N_S(R;F-\ell+h_R)\ge\frac34T_R>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)$ for $R\ge R_0$. With
$\mathcal E=\{u:|u-\ell|+|\nabla u|>0,\ N_S(R;u-\ell)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}$, a Borel set ($F+h_R$ satisfies the first condition a.s., because its law is equivalent to that of $F$), the Cameron–Martin formula and Cauchy–Schwarz give $\frac12\le\mathbb P\{F+h_R\in\mathcal E\}\le\mathbb P\{F\in\mathcal E\}^{1/2}e^{\|h_R\|_H^2/2}$, so $\mathbb P\{F\in\mathcal E\}\ge\frac14e^{-\|h_R\|_H^2}\ge\frac14e^{-C''R^m}$. $\square$

**Proof of Corollary 4.** Upper tail: Theorem 1. Lower tail: sheet item (16) with $\kappa=\nu(\ell)-\varepsilon$. Its hypotheses: $\int|\xi|^{2+2\alpha}\rho\,d\xi<\infty$ for some $\alpha\in(\frac m{m+1},1)$, because $2s-m>2m\ge4>2+2\alpha$; the spectral measure is absolutely continuous, so it is not supported on a hyperplane; the Cameron–Martin condition is 9.2; and $\nu(\ell)$ is there the supremum over $t$, which is our $\nu(\ell)$ by 9.3. $\square$

**Finite range.** If $F=q*W$, $q\in L^1\cap L^2$ real, then $\rho=c_m|\hat q|^2$; $\hat q$ is bounded, so (S) is the two-sided bound for $|\hat q|$ at $|\xi|\ge A$. *Example for every $s>\frac{3m}2$:* the Bessel kernel $G_s$ is integrable, smooth outside $0$ and exponentially decreasing with all derivatives at infinity; for $\chi\in C_c^\infty$, $\chi=1$ near $0$, $(1-\chi)G_s$ is a Schwartz function, so for $q=\chi G_s$:
$\hat q(\xi)=(1+|\xi|^2)^{-s/2}+O(|\xi|^{-N})$ for every $N$. If $\operatorname{supp}\chi\subset B(0,a)$, $F|_{E}$ and $F|_{E'}$ are independent when $d(E,E')>2a$. The zeros that $\hat q$ may have at $|\xi|<A$ are harmless: this is what Lemma 3.4 is for.

## 11. Bearing on the sheet; what stays open

- N095 (a) for planar fields: the speed $R^2$ holds, in both directions and at every level, for all fields with (S), $s>3$. This is the first class containing finite-range fields and fields that are not smooth. The necessary condition of sheet item (3) (exponential one-box tail) is Theorem 2.
- For $m\ge3$ this is, in the records of the sheet, the first class of stationary fields that are not eigenfunction fields with the upper tail of the full count at the speed $R^m$ of the volume. The analytic fields of items (25), (26) have it only at speed $R^2$; roughness helps here, because independent innovations exist at every scale.
- **Open:** (1) $\frac m2+2<s\le\frac{3m}2$ for $m\ge3$. The only place where $s>\frac{3m}2$ is needed (beyond $C^2$) is the union over the positions of the cubes $Q_i'$ in Proposition 8.2. The exact missing statement: *the bound of Proposition 6.1 summed over the positions of the small balls inside $B_p$, with one factor $C$ instead of $(\delta_p/\delta_i)^m$.* For a deterministic smooth part it holds, because
Lemma 5.1 bounds the total count in $B_p$; the dependence of the representation (3.3) on the positions is the obstacle. (2) Spectral densities with different powers in the two bounds, $\hat q$ with zeros at infinity, and $C^\infty$ non-analytic kernels. (3) $s\le3$ in the plane.

## 12. Weak points: where an auditor should attack

1. **Lemma 5.1**: uniformity in $P$ (Laplace expansion, Bézout for the minors, the indicator $|\partial_jP|\le T_j$), and the factor $\varpi(t)$.
2. **Proposition 6.1**: the order of integration, the claim that $\kappa_l$ depends only on the $t$'s, $K_{B_l}(F_{(l)})=K_{B_l}(F_{(l-1)})$, and that $F_{(l)}=F$ near $x_l$.
3. **Lemma 7.1(e) and the thinning**: long chains, adjacent cubes of very different sizes; **Proposition 8.2**: independence of $C_5$ from $M$, the recursion for $W_n$, no hidden factor for the order of the nodes.
4. **Lemmas 3.4, 3.5**: the repair of low frequencies uniformly in the sparse set $\mathcal C$; almost orthogonality for nested bumps.
5. **Lemma 3.1** for nested balls of many scales (the coarse part uses $D+1>s$, the fine part $\gamma>2$).

*Internal checks.* Two separate line-by-line readings commissioned by the constructor (§§2–6; §§7–10) found no fatal error and no gap; their remarks, all minor, are incorporated (among them: a deterministic rule for ties in the selection, the wording before (7.1), the identification of the Cameron–Martin space on $C^2$). They do not replace the hostile audit and the blind reconstruction of
`targets/ROLES.md`. The proof of sheet item (16) was not rechecked.

## 13. Literature

*Searches (21 December 2026).* Two web searches for this target ("exponential upper tail, number of nodal/excursion set components, finite smoothness, Matérn, critical points, exponential moments" and "critical points in a box, exponential moments, strong local nondeterminism, spectral density with polynomial decay"), read in excerpts; and the literature records of sheet items (5)–(12), (25), (26)
([BF] §15, `targets/rm-upper-tail/constructor_A.md` §8). No full literature check has been made.
- One search summary asserted that McAuley, *Three central limit theorems for the unbounded excursion component of a Gaussian field* (arXiv:2403.03033; Ann. Appl. Probab. 2026), proves exponential concentration for component counts of Matérn fields. A keyword reading of its full text shows that this is wrong: its Theorems 1.3–1.5 are a law of large numbers, a central limit theorem and the positivity of the limiting variance for the volume,
surface area and Euler characteristic of the unbounded component; Matérn fields occur as examples; the word "exponential" occurs only for connection probabilities and decay of correlations.
- Known for finite smoothness: finiteness of moments of the number of critical points (Gass–Stecconi, arXiv:2305.17586: order $p$ under nondegeneracy of the $p$-jet, so only finitely many orders for a field of finite smoothness), third moments (Beliaev–McAuley–Muirhead, arXiv:2205.09085), expected numbers for smooth Matérn fields (arXiv:2307.01978), super-polynomial concentration for component counts
under fast decay of correlations (McAuley, arXiv:2601.04002). None gives an exponential or stretched-exponential upper tail for kernels of finite smoothness.
- *Credit.* Local nondeterminism of fields with spectral density $\asymp|\xi|^{-2s}$ is classical (Berman, Pitt, Xiao); Lemma 3.5 is a constructive form of it. Isoperimetry for nodal counts: Nazarov–Sodin 2009, Rozenshein, Priya. Low-degree approximation plus Bézout: see [BF] §15. New, as far as we can tell: Lemma 5.1 in this use, the tree argument of §§7–8, and Theorems 1 and 2.

**Verdict:** NEW AS FAR AS WE CAN TELL (Theorems 1, 2; Theorem 3 is a standard shift argument).

## 14. Claim ledger

| # | claim | tag | where |
|---|---|---|---|
| 1 | Roughness seminorm: square-summability over multi-scale families, joint Gaussian tails | [proved] | Lemmas 3.1–3.3 |
| 2 | Independent affine innovations at all scales, with (S) only for $\lvert\xi\rvert\ge A$ | [proved] | Lemmas 3.4, 3.5 |
| 3 | Uniform count of low critical points | [proved] | Lemma 5.1 |
| 4 | Joint bound for one family of balls | [proved] | Prop. 6.1 |
| 5 | Selection of peaks; size of the tree of crowded cubes | [proved] | Lemma 7.1 |
| 6 | **Theorem 2**: joint exponential tails, $s>3m/2$ ($m=2$: $s>3$) | [proved] | §8 |
| 7 | **Theorem 1**: upper tail at speed $R^m$ | [proved] | §9; [BF] Lemmas 11.1, 11.3 |
| 8 | **Theorem 3**: the speed is exact | [proved] | §10 |
| 9 | **Corollary 4**: two-sided | [proved], given sheet item (16) | §10 |
| 10 | Finite-range examples for every $s>3m/2$ | [proved] | §10 |
| 11 | One-box lower bound $e^{-C\kappa}$ | [heuristic] | §1 |
| 12 | $m\ge3$, $\frac m2+2<s\le\frac{3m}2$ | open | §11 |

"[proved]" = complete proof in this file (with the quoted lemmas of [BF]), not yet audited. No numerics were used.

## 15. Proposed text for the N095 sheet

```latex
\item[(NN)] \emph{Fields of finite smoothness, finite range included: the upper tail at the speed of the volume.} Let $m\ge2$ and let $F$ be a centred
stationary Gaussian field on $\R^m$ with a spectral density $p$ such that, for some $s>\frac{3m}2$ ($s>3$ if $m=2$), $A\ge1$ and $0<c_0\le C_0$,
\[
p(\xi)\le C_0(1+|\xi|)^{-2s}\ \ (\xi\in\R^m),\qquad p(\xi)\ge c_0|\xi|^{-2s}\ \ (|\xi|\ge A).
\]
Examples are the planar Mat\'ern fields $p=c(1+|\xi|^2)^{-s}$, $s>3$, and all $F=q*W$ with $|\hat q(\xi)|\asymp|\xi|^{-s}$ for large $|\xi|$, among them, for
every such $s$, fields of finite range ($q=\chi G_s$ with the Bessel kernel $G_s$ and a cut-off $\chi$). Let $\ell\in\R$ and
$\nu(\ell)=\lim_{t\to\infty}t^{-m}\E N(F-\ell;(0,t)^m)$ (the limit exists and is finite). For every bounded open convex $S\ni0$ and every $\varepsilon>0$ there are
$c,C,R_0>0$ with
\[
\tfrac14e^{-CR^m}\le\P\{N_S(R;F-\ell)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^m}\qquad(R\ge R_0),
\]
and with (16) $\P\{|N_S(R;F-\ell)-\nu(\ell)\operatorname{vol}(RS)|>\varepsilon\operatorname{vol}(RS)\}\le Ce^{-cR^m}$. The main step is a joint exponential tail for the
numbers $N^*_a$ of peaks in the unit cells $a+[0,1)^m$: $\P\{N^*_a\ge\kappa_a\ \forall a\in\mathcal C\}\le\prod_{a\in\mathcal C}Ce^{-c\kappa_a}$ for every finite
$\mathcal C\subset\Z^m$, uniformly in $\ell$ (outer probability).
```

*Proof in brief:*

```latex
(NN): call a dyadic cube crowded if it contains at least $N_0$ peaks. A minimal crowded cube of side $r$ contains a peak with $|F-\ell|\le CK(r/M)^\gamma$,
$\gamma=s-\frac m2$, $N_0\asymp M^m$, where $K$ is a local roughness constant with Gaussian tails (approximation by polynomials of degree $\lceil s\rceil$ and B\'ezout's
theorem). One such peak is chosen in each cube of a well-spread subfamily, in the order of a farthest-point search; $\delta_i$ is the distance of the $i$-th peak to the
earlier ones and $r_i$ the side of its cube. By the lower bound for $p$ the field contains independent random affine functions of size $\delta_i^\gamma$ on balls of radius
$\delta_i/4$ about the chosen points, for all $i$ at once. Conditionally on the rest, the mean number of critical points with value in an interval of length $h\delta_i^\gamma$
in such a ball is at most $Ch$, uniformly over the rest of the field: up to a rough part it is a polynomial $P$ of bounded degree, and by B\'ezout's theorem
$\int|\det D^2P|\mathbf 1\{|\nabla P|\le1\}$ is bounded independently of $P$. So the $i$-th peak costs $C(r_i/(M\delta_i))^\gamma$; there are $C(M\delta_i/r_i)^m$ positions, and
$\gamma>m$. The number of crowded cubes is at most $C\sum_i(1+\log_2(\delta_i/r_i))$, and a union bound over trees gives the joint exponential tails. The passage to $N_S$
is the isoperimetric argument of (26).
```

*Changes to "Still open":* (a) in the plane, replace "among them all finite-range fields (for these see (3)) and kernels of finite smoothness" by "among them $C^\infty$ kernels that are not analytic; fields of finite smoothness whose spectral density is not comparable to one power $|\xi|^{-2s}$ at infinity, for instance $q=(1-|x|^2)_+^\alpha$, whose Fourier transform has zeros at
arbitrarily large $|\xi|$; and fields that are not $C^2$ ($s\le3$)". (b) In the next clause (any exponential or stretched-exponential speed for kernels outside every Gevrey class) replace "or kernels of finite smoothness" by "or kernels of finite smoothness not covered by (NN)". (c) In dimensions $m\ge3$ add "(the speed $R^m$ is known for the fields of (NN); for spectral densities $\asymp|\xi|^{-2s}$ with
$\frac m2+2<s\le\frac{3m}2$ it is open)". *Progress label:* "claimed, audit pending".
