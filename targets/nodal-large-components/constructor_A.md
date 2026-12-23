Curated by Paata Ivanisvili

# N091. A power saving for the mean number of large nodal components

Problem: N091 (Nazarov–Sodin, ICM 2010, Question 6.2). Target `nodal-large-components`. Constructor A.
Started 22:47 PT, 21 December 2026. First complete version: see `MAIN_READY.txt`.

**Status: PROVED (partial answer to the question).** For the Gaussian random spherical harmonic $f_n$ the mean number of nodal components of diameter at least $R/n$ is
at most $Cn^2R^{-1-c}$ for all $1\le R\le\pi n$, with absolute constants $C<\infty$, $c>0$. So $M_\alpha(n)\le Cn^{1+\alpha-c(1-\alpha)}$ for all $0<\alpha<1$, a power better than the trivial bound
$Cn^{1+\alpha}$ (total length). The planar version holds for every isotropic Gaussian field whose spectral measure lives in an annulus $\{a\le|\omega|\le b\}$, $a>0$, in particular for the random plane wave,
at every level, and controls all disjoint long nodal arcs, not only components. No positive association, no Russo–Seymour–Welsh estimate and no decay hypothesis on the covariance is used.
**Not claimed:** the true order (conjecturally $n^{2\alpha+o(1)}$), any lower bound, a value for $c$ (it is tiny), or the absence of unbounded nodal lines.

---

## 1. Claims

**Notation.** $\mathcal B(w,r)$ is the closed disc. For a function $G$ of class $C^2$ on an open set and a regular value $u$ of $G$, $\{G=u\}$ is a one-dimensional submanifold. An *arc* is a subset $\sigma$
of it that is homeomorphic to $[0,1]$; its *span* is the distance of its endpoints. Two arcs are *non-overlapping* if every common point is an endpoint of both.

**Setting on the sphere.** $f_n$ is the centred Gaussian field on $\mathbb S^2$ with $\mathbb E f_n(x)f_n(y)=P_n(\cos d(x,y))$ ($d$ the geodesic distance). For $u\in\mathbb R$ and $R>0$ let $N_R(f_n;u)$ be the number of components of
$\{f_n=u\}$ of diameter $\ge R/n$.

> **Theorem 1.** There are absolute constants $c>0$, $C<\infty$ such that for all $n\ge1$, $1\le R\le\pi n$, $u\in\mathbb R$
> $$\bigl(\mathbb E N_R(f_n;u)^2\bigr)^{1/2}\le C\,n^2R^{-1-c}.$$
> Hence the mean number of nodal components of $f_n$ with diameter $\ge n^{-\alpha}$, and a fortiori $M_\alpha(n)$, is at most $Cn^{1+\alpha-c(1-\alpha)}$, $0<\alpha<1$.

**Setting in the plane.** $0<a\le b<\infty$; $\rho$ is a rotation-invariant Borel probability measure on $\{\omega\in\mathbb R^2:a\le|\omega|\le b\}$; $F$ is the real centred stationary Gaussian field on $\mathbb R^2$ with
$\mathbb E F(x)F(y)=\int e^{i\langle x-y,\omega\rangle}d\rho(\omega)$. (Random plane wave: $\rho$ uniform on the unit circle.) $u\in\mathbb R$, $Z=\{F=u\}$. For $r>0$, $w\in\mathbb R^2$ let
$M_r(w)$ be the maximal number of pairwise non-overlapping arcs of $Z$ of span $r$ such that each of them has an endpoint $x\in\mathcal B(w,r)$ and is contained in $\mathcal B(x,r)$.

> **Theorem 2.** There are $c>0$, $C<\infty$ depending only on $a,b$ such that $\mathbb E M_R(0)^2\le CR^{2-2c}$ for all $R\ge1$, $u\in\mathbb R$.

(Trivial bound: $CR^2$. For the random plane wave a bundle of $\varepsilon R$ parallel arcs of span $R$ has positive, exponentially small probability, so the statement cannot hold in $L^\infty$.)

> **Corollary 3.** With the same $c$ and $C=C(a,b)$, for all $u\in\mathbb R$:
> (a) for $T\ge R\ge1$ the mean number of components of $Z$ that meet $\mathcal B(0,T)$ and have diameter $\ge R$ (unbounded ones included) is $\le CT^2R^{-1-c}$;
> (b) for $A\ge R\ge1$, $\mathbb P\{\text{some arc of } Z \text{ of span } R \text{ and length}\le A \text{ has an endpoint in }\mathcal B(0,1)\}\le CAR^{-1-c}$;
> (c) for every $c'<c$, almost surely, for every unbounded component $\Gamma$ of $Z$ and every $x\in\Gamma$ there is $R_0$ such that for $R\ge R_0$ every arc of $\Gamma$ from $x$ to its first point at distance $R$ from $x$ has
> length $\ge R^{1+c'}$.

(a) is the first quantitative information on Question 3 of Sodin's lecture notes: the mean number of components of diameter comparable to $R^\alpha$ in $\mathcal B(0,R)$ is $\le CR^{2-\alpha-c\alpha}$.

> **Proposition 4 (dichotomy; what a lower bound needs).** Let $n\ge1$, $0<r<r'<\pi/2$, and let $\pi_+(r,r')$ be the probability that some component of $\{f_n>0\}\cap\{y:r\le d(x,y)\le r'\}$ meets both boundary circles (it does not depend on $x\in\mathbb S^2$).
> Then the mean number of nodal components of $f_n$ with diameter in $[r,2r']$ is at least $c_0r'^{-2}(1-2\pi_+(r,r'))$, $c_0>0$ absolute.

So for every pair of scales either there are at least $\frac{c_0}2r'^{-2}$ components of intermediate diameter on average, or a fixed positive proportion of all discs of radius $r$ is joined to distance $r'$ by a nodal domain. In particular the conjectured lower bound $M\ge n^{2\alpha-o(1)}$ (for the number of
components with diameter in $[n^{-\alpha-\varepsilon},n^{-\alpha+\varepsilon}]$) would follow from the weak one-arm estimate $\pi_+(n^{-\alpha-\varepsilon},n^{-\alpha+\varepsilon})\le\frac14$ for large $n$, which is not known.

## 2. Claim ledger

| Claim | Status |
|---|---|
| Theorem 2 (plane, all levels) | [proved], Sections 3–8 |
| Corollary 3 | [proved], Section 9 |
| Theorem 1 (sphere) | [proved], Section 10 |
| Proposition 4 (dichotomy) | [proved], Section 11; elementary |
| lower bound $n^{2\alpha-o(1)}$ for components of diameter $n^{-\alpha+o(1)}$ | [conditional on $\pi_+(n^{-\alpha-\varepsilon},n^{-\alpha+\varepsilon})\le1/4$] |
| any unconditional lower bound for $M_\alpha(n)$ | not claimed |
| $c$ explicit | not claimed ($c=\log2/(2\log\Gamma)$ with a huge $\Gamma$) |

**Conventions for constants.** $C,C_0,C_1,\dots$ depend only on $a,b$ (they are absolute for the random plane wave). Dependence on the auxiliary parameters $\kappa,\xi,\gamma,k,A$ is always shown by a subscript. All bounds are uniform in $u$.
Measurability: with closed discs in the definitions, $M_r(w)$ and the counts $Y_j$ below are upper semicontinuous functions of $F$ in the $C^2$ topology on the open set of functions for which $u$ is regular on the disc in question (limits of arcs of span
$\ge$ const are arcs), hence Borel. All other counts are only bounded pointwise by measurable ones.

## 3. The field

Let $H=L^2(\rho;\mathbb C)$, $H_{\mathbb R}=\{h\in H:h(-\omega)=\overline{h(\omega)}\}$ (a real Hilbert space), $W$ the isonormal Gaussian process over $H_{\mathbb R}$, $e_x(\omega)=e^{i\langle x,\omega\rangle}$. Then $F(x)=W(e_x)$ is a version of the field. It extends to an entire
function on $\mathbb C^2$, and $\mathbb E|F(z)|^2\le e^{2b|\operatorname{Im}z|}$. $F(x)$ and $\nabla F(x)$ are independent, $F(x)\sim N(0,1)$, $\nabla F(x)\sim N(0,s^2I)$, $s^2=\frac12\int|\omega|^2d\rho\in[a^2/2,b^2/2]$. By Bulinskaya's lemma $u$ is almost surely a regular value, so $Z$ is a closed
smooth one-dimensional submanifold; its components are closed curves or properly embedded lines.

*Truncation.* In polar coordinates $\omega=se^{i\varphi}$ write $h(s,\varphi)=\sum_mh_m(s)e^{im\varphi}$ and $\Pi_Nh=\sum_{|m|\le N}h_m(s)e^{im\varphi}$. $\Pi_N$ is an orthogonal projection of $H$ which maps $H_{\mathbb R}$ into itself (the condition is $\overline{h_m}=(-1)^mh_{-m}$). For $w\in\mathbb R^2$ let
$W_w(h)=W(e_wh)$; this is again an isonormal process, $F(w+x)=W_w(e_x)$, and we put
$$F^{w}(w+x):=W_w(\Pi_Ne_x),\qquad N=N_\ell:=\lceil C_N\ell\rceil ,$$
where $C_N\ge20(b+1)$ depends only on $a,b$ and is fixed in Lemma 3.1(i). So $F^w$ is the field seen from $w$ with only the angular modes $|m|\le N$; $F^w(w+\cdot)$ has the law of $F^0$.

**Lemma 3.1.** Let $\ell\ge1$. (i) $\mathbb E\|F-F^0\|^2_{C^1(\mathcal B(0,4\ell))}\le C\ell^2e^{-34\ell}$, and for $|x|\le5\ell$ the covariance matrix of $(F^0,\nabla F^0)(x)$ is at least half of that of $(F,\nabla F)(x)$. (ii) For $G\in\{F,F^0\}$, all $p\ge1$ and $u$: $\mathbb E\,\mathcal H^1(\{G=u\}\cap\mathcal B(0,4\ell))^p\le C_p\ell^{2p}$. (iii) For $0<\delta<1$:
$\mathbb P\{\min_{\mathcal B(0,4\ell)}(|F-u|+|\nabla F|)\le\delta\}\le C\ell^2\delta^{1/2}$.

*Proof.* (i) $e_x(se^{i\varphi})=\sum_mi^mJ_m(s|x|)e^{im(\varphi-\varphi_x)}$ and $|J_m(t)|\le(et/2|m|)^{|m|}$. For $|x|\le5\ell$, $s\le b$ and $|m|\ge N-4\ge16(b+1)\ell$ we get $|J_m(s|x|)|\le(5e/32)^{|m|}\le0.425^{|m|}$. $\partial^\alpha(F-F^0)(x)=W((1-\Pi_N)(i\omega)^\alpha e_x)$, and multiplication by
$\omega^\alpha$ shifts the angular index by at most $|\alpha|$. So $\mathbb E|\partial^\alpha(F-F^0)(x)|^2\le C\sum_{|m|>N-4}0.425^{2|m|}\le Ce^{-1.7N}\le Ce^{-34\ell}$ for $|\alpha|\le4$, $|x|\le5\ell$. Sobolev's embedding $W^{4,2}\subset C^1$ on unit discs gives the first statement; the second one holds if $C_N=C_N(a,b)$ is large enough, since then $Ce^{-1.7N}$ is small compared with $\min(1,a^2)$.

(ii) Let $D$ be a unit disc with centre $x_0\in\mathcal B(0,4\ell)$. By Crofton's formula $\mathcal H^1(\{G=u\}\cap D)=\frac12\int n_L\,dL$, where $n_L$ is the number of points of $\{G=u\}$ on $L\cap D$ and only lines at distance $\le1$ from $x_0$ (a set of measure $2\pi$) contribute. Let $x_L$ be the point of $L$ closest to $x_0$ and
$g(z)=G(x_L+ze_L)$, an entire function of $z\in\mathbb C$. By Jensen's formula in the disc $|z|\le e$ (the number $e=2.718\dots$), $n_L\le\log\bigl((S+|u|)/|G(x_L)-u|\bigr)$, where $S$ is the supremum of $|G|$ on the complex ball of radius $5$ about $x_0$. Since $\mathbb E|G(z)|^2\le e^{2b|\operatorname{Im}z|}$ (the projection $\Pi_N$ does not increase norms), $S$ has moments of all orders bounded by $C_p$ (mean value
property of $G$, Gaussian moments) and Gaussian tails; $G(x_L)$ is Gaussian with variance in $[1/2,1]$. So $\|n_L\|_p\le C_p$, uniformly in $u$: for $|u|\ge1$ use $\log\frac{S+|u|}{|G-u|}\le\log2(1+S)$ on $\{|G|\le|u|/2\}$, and on the complement, of probability $\le2e^{-u^2/8}$, the bounded density of $G(x_L)$. By Minkowski's inequality
$\|\mathcal H^1(\{G=u\}\cap D)\|_p\le C_p$; cover $\mathcal B(0,4\ell)$ by $C\ell^2$ unit discs.

(iii) Let $K=1+\|F\|_{C^2(\mathcal B(0,4\ell+1))}$. If $K\le\delta^{-1/8}$ and $|F(x)-u|+|\nabla F(x)|\le\delta$, then at the nearest point $x'$ of a $\delta$-net $|F(x')-u|+|\nabla F(x')|\le4\delta^{7/8}$; for fixed $x'$ this has probability $\le C\delta^{21/8}$ because $(F,\nabla F)(x')$ has a bounded density. Sum over the $C\ell^2\delta^{-2}$ points of the net and add
$\mathbb P\{K>\delta^{-1/8}\}\le C\ell^2e^{-c\delta^{-1/4}}$. $\square$

## 4. The decorrelation lemma

Let $\mathcal G_N=\sigma(W(h):h\in\Pi_NH_{\mathbb R})$. For $X\in L^2(\mathcal G_N)$, $X=\Psi(W)$, put $X(y)=\Psi(W_y)$, $y\in\mathbb R^2$ (the observable $X$ seen from $y$).

**Lemma 4.1 (spectral localization).** There is a finite positive measure $\mu_X$ on $\mathbb R^2$ with total mass $\operatorname{Var}X$ such that $\operatorname{Cov}(X(y),X(y'))=\int e^{i\langle y-y',\zeta\rangle}d\mu_X(\zeta)$, and for every disc $B$ of radius $r<a$
$$\mu_X(B)\le\frac ra\Bigl(N+\frac12\Bigr)\operatorname{Var}X .$$

*Proof.* Expand in Wiener chaoses over $\Pi_NH_{\mathbb R}$: $X=\mathbb EX+\sum_{q\ge1}I_q(\varphi_q)$ with symmetric $\varphi_q\in(\Pi_NH_{\mathbb R})^{\otimes q}$. Replacing $W$ by $W_y$ multiplies $\varphi_q(\omega_1,\dots,\omega_q)$ by $e^{i\langle y,\omega_1+\dots+\omega_q\rangle}$. So the first statement holds with
$\mu_X=\sum_qq!\,(\omega_1+\dots+\omega_q)_*\bigl(|\varphi_q|^2\rho^{\otimes q}\bigr)$. Fix $\omega_2,\dots,\omega_q$ and $s_1=|\omega_1|\ge a$. As a function of the angle $\varphi$ of $\omega_1$, $p(\varphi)=\varphi_q(s_1e^{i\varphi},\omega_2,\dots)$ is a trigonometric polynomial of degree $\le N$, so $\sup|p|^2\le(2N+1)\frac1{2\pi}\int|p|^2$. The set of $\varphi$ with $\omega_1+\dots+\omega_q\in B$ is the set
where the circle of radius $s_1$ meets a disc of radius $r<s_1$; it is an arc with chord $\le2r$, shorter than a half circle, so its angular length is at most $\pi r/s_1\le\pi r/a$. Hence $\frac1{2\pi}\int_{\{\dots\in B\}}|p|^2d\varphi\le\frac{r}{2a}(2N+1)\frac1{2\pi}\int|p|^2d\varphi$. Integrate over the other variables and sum over $q$. $\square$

**Lemma 4.2 (averages over rectangles).** Let $e\in\mathbb R^2$ be a unit vector, $\alpha\ge\beta>1/a$, $\chi(y)=\exp(-\langle y,e\rangle^2/2\alpha^2-\langle y,e^\perp\rangle^2/2\beta^2)$. Then
$$\mathbb E\Bigl(\int\chi(y)X(y)dy\Bigr)^2\le(2\pi\alpha\beta)^2\Bigl[(\mathbb EX)^2+C\frac{N+1}{a\beta}\operatorname{Var}X\Bigr].$$

*Proof.* The variance of the integral is $\int|\hat\chi|^2d\mu_X$ with $\hat\chi(\zeta)=2\pi\alpha\beta\exp(-\alpha^2\zeta_1^2/2-\beta^2\zeta_2^2/2)$ in the coordinates $\zeta_1=\langle\zeta,e\rangle$, $\zeta_2=\langle\zeta,e^\perp\rangle$. Cut the plane into the rectangles $[\frac{k_1}\alpha,\frac{k_1+1}\alpha)\times[\frac{k_2}\beta,\frac{k_2+1}\beta)$, $k\in\mathbb Z^2$. Each lies in a disc of radius $1/\beta<a$,
so its $\mu_X$-measure is $\le\frac{N+1}{a\beta}\operatorname{Var}X$, and on it $|\hat\chi|^2\le(2\pi\alpha\beta)^2e^{-m(k_1)^2-m(k_2)^2}$ with $m(k)=\min(|k|,|k+1|)$. Sum over $k$. $\square$

*Meaning.* An observable that lives at scale $\ell$ ($N\asymp\ell$) has, after averaging over a region of width $\beta\gg\ell$, relative variance $O(\ell/\beta)$, with a constant that does not depend on $\ell$. For the plane wave the pointwise decay of correlations between two discs of radius $\ell$ at distance $\beta$ is much worse (they share rays), but the
shared rays depend on the direction of the shift.

## 5. Deterministic facts on arcs

Let $Z=\{G=u\}$ be as in the notation of Section 1. For an arc $\sigma$ with endpoints $x,y$ and points $z,z'\in\sigma$ let $\sigma[z,z']$ be the sub-arc between them. Sub-arcs of non-overlapping arcs are non-overlapping. For $r>0$ let $S_r(\sigma)$ be the maximal number of pairwise non-overlapping sub-arcs of $\sigma$ of span $r$ (finite, since $\sigma$ has finite length).

(5.1) If $\sigma_1,\dots,\sigma_m\subset\sigma$ are pairwise non-overlapping, then $S_r(\sigma)\ge\sum S_r(\sigma_i)$.

(5.2) If $\sigma$ has span $\ge r$, then $\sigma$ contains, for each of its endpoints $x$, an arc of span $r$ with endpoint $x$ contained in $\mathcal B(x,r)$ (stop at the first point at distance $r$ from $x$).

(5.3) If $\sigma$ has span $\ge tr$, $t\geq 0$, then $S_r(\sigma)\ge\lfloor t\rfloor$. (Walk from $x_0=x$; let $x_{i+1}$ be the first point after $x_i$ at distance $r$ from $x_i$. As $|x_i-x|\le ir$ and so $|x_i-y|\ge(t-i)r\ge r$ for $i\le t-1$, at least $\lfloor t\rfloor$ steps are possible.)

(5.4) $S_r(\sigma)\ge\gamma S_{\gamma r}(\sigma)$ for integers $\gamma\ge1$.

(5.5) A family of pairwise non-overlapping arcs of span $\ge r$, each with an endpoint in $\mathcal B(w,r)$, has at most $M_r(w)$ members. (By 5.2.)

(5.6) For real $t\ge1$: $M_{tr}(w)\le\frac2t\sum_vM_r(v)$, the sum over $v\in w+r\mathbb Z^2$, $|v-w|\le(2t+1)r$. (Each arc counted in $M_{tr}(w)$ lies in $\mathcal B(w,2tr)$ and contains $\lfloor t\rfloor\ge t/2$ non-overlapping arcs of span $r$; use 5.5.)

For the field $F$ put $b_r:=\mathbb E M_r(0)^2$. By stationarity, the Cauchy–Schwarz inequality and (5.6)
$$b_{tr}\le C_0t^2b_r\qquad(t\ge1,\ r>0),\qquad C_0\ \text{absolute}.\tag{5.7}$$
Since $rM_r(0)\le\mathcal H^1(Z\cap\mathcal B(0,2r))$, Lemma 3.1(ii) gives $\sup_{1/2\le r\le1}b_r\le C$, and $\|M_r(0)\|_{L^4}\le Cr$ for $r\ge1$.

**Straight arcs.** Let $0<\kappa\le\frac1{10}$. An arc $\sigma$ with endpoints $x,y$ is *$\kappa$-straight* if $|x-z|+|z-y|\le(1+\kappa^2)|x-y|$ for all $z\in\sigma$. Then $\sigma$ lies within $0.75\,\kappa|x-y|$ of the segment $[x,y]$ (ellipse with semi-minor axis $\frac12|x-y|\sqrt{2\kappa^2+\kappa^4}$; a point whose projection falls outside the segment is within
$\kappa^2|x-y|$ of an endpoint). The constant $0.75$ is also good for all $\kappa\le1/3$, since $\frac12\sqrt{2+\kappa^2}\le0.73$ and $\kappa^2\le0.75\kappa$. Let $\operatorname{dir}\sigma\in\mathbb R/\pi\mathbb Z$ be the direction of the line $xy$, and let $|\cdot|$ also denote the distance in $\mathbb R/\pi\mathbb Z$.

**Lemma 5.1 (disjoint straight arcs that meet are parallel).** There is an absolute $C_2$ with the following property. Let $\sigma,\sigma'$ be non-overlapping $\kappa$-straight arcs of the same span $D$, with endpoints $x,y$ and $x',y'$, and let $z$ be a point at distance $\le\kappa D$ from the middle third of $[x,y]$ and from the middle third of $[x',y']$. Then $|\operatorname{dir}\sigma-\operatorname{dir}\sigma'|\le C_2\kappa$.

*Proof.* Let $\beta\in[0,\pi/2]$ be the angle of the lines, $\varsigma=\sin\beta$; suppose $\varsigma\ge100\kappa$ (so $\kappa\le1/100$). Use coordinates $(s,t)$ with $x=(0,0)$, $y=(D,0)$. Let $c=(s_c,0)$, $s_c\in[D/3,2D/3]$, and $c'$ in the middle third of $[x',y']$ with $|z-c|,|z-c'|\le\kappa D$; so $|c-c'|\le2\kappa D$. Along the line $x'y'$ the coordinate $t$ changes at the rate $\varsigma$, and
$x',y'$ are at distance $\ge D/3$ from $c'$ on different sides. So $t(x')$ and $t(y')$ have opposite signs and modulus $\ge\varsigma D/3-2\kappa D>\kappa D$. Hence $\sigma'$ contains an arc $\sigma_0'$ which joins the lines $t=-\kappa D$ and $t=\kappa D$ inside the strip $|t|\le\kappa D$. Let $q\in\sigma_0'$ and let $q'$ be its projection to the line $x'y'$; $|q-q'|\le\kappa D$, so $|t(q')|\le2\kappa D$, and
$|q'-c'|\varsigma=|t(q')-t(c')|\le4\kappa D$, i.e. $|q'-c'|\le D/25$. So $|q-c|\le\kappa D+D/25+2\kappa D<D/12$. Thus $\sigma_0'$ joins the bottom and the top of the rectangle $Q=[s_c-\frac D{12},s_c+\frac D{12}]\times[-\kappa D,\kappa D]$ inside $Q$. Since $\sigma$ lies in $|t|<\kappa D$ and goes from $s=0$ to $s=D$, it contains an arc which joins the left and the right side of $Q$ inside $Q$. Two such curves
intersect, at a point $q$ with $s(q)\in[D/4,3D/4]$, which is not an endpoint of $\sigma$. This contradicts the hypothesis. So $\sin\beta<100\kappa$ and $\beta\le50\pi\kappa$. $\square$

**Lemma 5.2 (few directions through a point).** Let $\ell>0$, $0<\kappa'\le1/3$, and let $\mathcal J$ be a family of $\kappa'$-straight arcs of $Z$ with spans in $[\ell/2,2\ell]$. Let $\nu<\infty$ be the maximal number of pairwise non-overlapping members of $\mathcal J$. Let $\kappa\ge\kappa'/3$, $\Lambda\ge1$, let $\Theta\subset\mathbb R/\pi\mathbb Z$ have mutual distances $\ge\kappa$, and for $\theta\in\Theta$ let $\nu_\theta$ be the maximal number of
pairwise non-overlapping members $\sigma$ of $\mathcal J$ with $|\operatorname{dir}\sigma-\theta|\le\Lambda\kappa$. Then $\sum_{\theta\in\Theta}\nu_\theta\le C_\Lambda\nu$.

*Proof.* Let $\sigma_1,\dots,\sigma_\nu\in\mathcal J$ be pairwise non-overlapping. The members of $\mathcal J$ contained in a fixed $\sigma_i$ pairwise overlap, because otherwise two of them could replace $\sigma_i$ and give a larger family. By Helly's theorem for compact intervals they have a common point $p_i$ (if there are none, take any point of $\sigma_i$). Let $P$ consist of the points $p_i$ and of the endpoints of the $\sigma_i$; $|P|\le3\nu$.
Every $\sigma\in\mathcal J$ contains a point of $P$: by maximality it overlaps some $\sigma_i$; if it contains no endpoint of $\sigma_i$, then, being connected, it is contained in the interior of $\sigma_i$, and so contains $p_i$.

Fix $p\in P$. From $p$ one can travel along $Z$ in two directions; let $p^{\pm}$ be the first points at distance $\ell/4$ from $p$ (if they exist). Let $\sigma\in\mathcal J$ contain $p$, with endpoints $x,y$. Since $|x-p|+|p-y|\ge\ell/2$, one endpoint is at distance $\ge\ell/4$ from $p$, so $\sigma$ contains $p^+$ or $p^-$. Both $p$ and this point are within $0.75\kappa'\cdot2\ell$ of the line $xy$, so the angle between this line
and the direction of $p^\pm-p$ has sine $\le12\kappa'$, i.e. is at most $19\kappa'\le57\kappa$. So $\operatorname{dir}\sigma$ is within $57\kappa$ of one of two directions that depend only on $p$. Hence at most $2(2(\Lambda+57)+1)$ elements $\theta\in\Theta$ have a member of $\mathcal J$ through $p$ in their class. In a non-overlapping family at most two arcs contain $p$. So
$\sum_\theta\nu_\theta\le2\cdot2(2\Lambda+115)\cdot|P|$. $\square$

**Efficient arcs.** Fix $\xi\in(0,\frac1{12100}]$, $\kappa:=11\sqrt\xi\le\frac1{10}$, and an integer $\gamma\ge2/\xi$. Let $D=\gamma\ell$. An arc $\sigma$ of span $D$ is *efficient* (at scale $D$) if $S_{\ell/\gamma}(\sigma)\le(1+5\xi)\gamma^2$. (By 5.3 always $S_{\ell/\gamma}(\sigma)\ge\gamma^2$.)

**Lemma 5.3.** Let $\sigma$ be an efficient arc of span $D=\gamma\ell$ with endpoints $x,y$. Then (i) $\sigma$ is $\kappa$-straight; (ii) $\sigma$ contains at least $\gamma/2$ pairwise non-overlapping $\kappa$-straight arcs of span $\ell$ whose directions differ from $\operatorname{dir}\sigma$ by at most $\kappa$.

*Proof.* Put $\ell^-=\ell/\gamma$. (i) For $z\in\sigma$, (5.1) and (5.3) give $\lfloor|x-z|/\ell^-\rfloor+\lfloor|z-y|/\ell^-\rfloor\le(1+5\xi)\gamma^2$, so $|x-z|+|z-y|\le((1+5\xi)\gamma^2+2)\ell^-\le(1+6\xi)D\le(1+\kappa^2)D$.

(ii) Walk along $\sigma$ from $x_0=x$ with steps of span $\ell$ as in (5.3) until, after $n$ steps, the rest $\sigma[x_n,y]$ stays at distance $<\ell$ from $x_n$. Then $|x_n-y|<\ell$, so $D<(n+1)\ell$ and $n\ge\gamma$. The arcs $\sigma_i=\sigma[x_i,x_{i+1}]$ are non-overlapping, of span $\ell$, and $n\le S_\ell(\sigma)\le S_{\ell^-}(\sigma)/\gamma\le(1+5\xi)\gamma$ by (5.4).
By (5.1), $\sum_iS_{\ell^-}(\sigma_i)\le(1+5\xi)\gamma^2$, and each term is $\ge\gamma$. So the number of $i$ with $S_{\ell^-}(\sigma_i)>(1+50\xi)\gamma$ is at most $5\xi\gamma^2/(50\xi\gamma)=\gamma/10$. For the other $i$, as in (i), $|x_i-z|+|z-x_{i+1}|\le((1+50\xi)\gamma+2)\ell^-\le(1+51\xi)\ell\le(1+\kappa^2)\ell$ for $z\in\sigma_i$, so $\sigma_i$ is $\kappa$-straight.
Let $e=(y-x)/D$ and let $\alpha_i\in[0,\pi]$ be the angle between $x_{i+1}-x_i$ and $e$. Then $\sum_{i<n}\cos\alpha_i=\langle x_n-x,e\rangle/\ell\ge\gamma-1$, so $\sum_{i<n}(1-\cos\alpha_i)\le n-\gamma+1\le5\xi\gamma+1\le6\xi\gamma$. So at most $\gamma/4$ indices have $1-\cos\alpha_i>24\xi$; for the others $2\alpha_i^2/\pi^2\le24\xi$, $\alpha_i\le11\sqrt\xi=\kappa$. At least $\gamma-\gamma/10-\gamma/4\ge\gamma/2$
indices are good for both. $\square$

**Lemma 5.4 (dichotomy).** Let $L>0$, $A\ge2$, and let $k$ be an integer with $k\ge4+4\log A/\log(1+\xi)$. Put $\ell_j=\gamma^jL$, $\Gamma=\gamma^k$. Let $\sigma$ be an arc of span $\Gamma L=\ell_k$ with $S_L(\sigma)<A\Gamma$. Then there are at least $k/2$ indices $j\in\{1,\dots,k-1\}$ such that $\sigma$ contains at least $\frac12\gamma^{k-j-1}$ pairwise non-overlapping efficient arcs of span $\ell_{j+1}$ (efficient at
scale $D=\ell_{j+1}$, i.e. with $\ell=\ell_j$, $\ell/\gamma=\ell_{j-1}$).

*Proof.* Let $s_j=S_{\ell_j}(\sigma)$. By (5.4) $a_j:=s_j/(\gamma s_{j+1})\ge1$ for $0\le j<k$, and $s_k\ge1$; so $\prod_{j<k}a_j=s_0/(\gamma^ks_k)<A$. Hence fewer than $\log A/\log(1+\xi)$ indices have $a_j>1+\xi$, and at least $k-1-2\log A/\log(1+\xi)\ge k/2$ indices $j\in\{1,\dots,k-1\}$ satisfy $a_{j-1},a_j\le1+\xi$. Let $j$ be such an index, so $s_{j-1}\le(1+\xi)^2\gamma^2s_{j+1}$. Take $m=s_{j+1}\ge\gamma^{k-j-1}$
non-overlapping arcs $\sigma_i\subset\sigma$ of span $\ell_{j+1}$. Then $\sum_iS_{\ell_{j-1}}(\sigma_i)\le(1+\xi)^2\gamma^2m$ and each term is $\ge\gamma^2$. The number of $i$ with $S_{\ell_{j-1}}(\sigma_i)>(1+5\xi)\gamma^2$ is therefore at most $\frac{2\xi+\xi^2}{5\xi}m\le m/2$. The other $\sigma_i$ are efficient. $\square$

## 6. Local observables and their stability

Fix $\kappa,\xi,\gamma$ as in Section 5 and $\ell\ge1$. Put $\lambda:=C_2+2$. For $w\in\mathbb R^2$, $\theta\in\mathbb R/\pi\mathbb Z$, $j\in\{0,1,2\}$ and a $C^2$ function $G$ on a neighbourhood of $\mathcal B(w,4\ell)$ for which $u$ is regular, let $\mathcal A_j(G;w,\theta)$ be the set of arcs $\sigma\subset\{G=u\}$ with endpoints $x,y$ (in some order) such that
$$|x-w|\le2\ell+j\kappa^2,\quad\bigl||x-y|-\ell\bigr|\le j\kappa^2,\quad |x-z|+|z-y|\le(1+(1+3j)\kappa^2)|x-y|\ \ \forall z\in\sigma,\quad|\operatorname{dir}\sigma-\theta|\le(\lambda+j)\kappa,$$
and let $Y_j(G;w,\theta)$ be the maximal number of pairwise non-overlapping members. All these arcs lie in $\mathcal B(w,3.2\ell)$. $\mathcal A_0$ contains all $\kappa$-straight arcs of span $\ell$ with an endpoint in $\mathcal B(w,2\ell)$ and direction within $\lambda\kappa$ of $\theta$. Clearly $Y_j(G;w,\theta)\le2\ell^{-1}\mathcal H^1(\{G=u\}\cap\mathcal B(w,4\ell))$.

**Lemma 6.1 (stability).** Let $0<\eta\le\kappa^2/100$ and let $G_1,G_2$ be $C^2$ near $\mathcal B(w,4\ell)$ with $\|G_1-G_2\|_{C^1(\mathcal B(w,4\ell))}\le\eta^2$ and $|G_1-u|+|\nabla G_1|\ge4\eta$ on $\mathcal B(w,4\ell)$. Then $Y_j(G_1;w,\theta)\le Y_{j+1}(G_2;w,\theta)$ and $Y_j(G_2;w,\theta)\le Y_{j+1}(G_1;w,\theta)$ for $j=0,1$. More precisely there is an injective continuous map $h$ from
$\{G_1=u\}\cap\mathcal B(w,3.5\ell)$ into $\{G_2=u\}$ with $|h(x)-x|\le\eta/3$, and vice versa.

*Proof.* Let $G_s=G_1+s(G_2-G_1)$. On $\{G_s=u\}\cap\mathcal B(w,4\ell)$ we have $|G_1-u|\le\eta^2$, so $|\nabla G_s|\ge4\eta-2\eta^2\ge3\eta$. The flow of $-(G_2-G_1)\nabla G_s/|\nabla G_s|^2$ preserves the relation $G_s(x(s))=u$ and has speed $\le\eta/3$, so for $0\le s\le1$ it stays in $\mathcal B(w,4\ell)$; $h$ is its time-one map. The other direction is the same with $s$ reversed. $h$ maps arcs to arcs and
non-overlapping arcs to non-overlapping arcs. Let $\sigma\in\mathcal A_j(G_1;w,\theta)$ with endpoints $x,y$, $|x-y|\ge0.9$. The first two conditions for $h(\sigma)$ and $j+1$ are clear since $2\eta/3\le\kappa^2$. For $z\in\sigma$: $|h(x)-h(z)|+|h(z)-h(y)|\le(1+(1+3j)\kappa^2)(|h(x)-h(y)|+\frac23\eta)+\frac43\eta\le(1+(1+3j)\kappa^2)|h(x)-h(y)|+2.1\eta$, and $2.1\eta\le3\kappa^2|h(x)-h(y)|$. The direction changes by at
most $\eta\le\kappa$. $\square$

**Lemma 6.2 (decoupling for straight arcs).** Let $D=\gamma\ell$ and assume $\kappa D\ge\max(\ell,1/a)$. For $\theta\in\mathbb R/\pi\mathbb Z$ let $e_\theta$ be a unit vector of direction $\theta$ and $T_\theta=\{w:|\langle w,e_\theta\rangle|\le3D,\ |\langle w,e_\theta^\perp\rangle|\le(\lambda+3)\kappa D\}$. Then for every $z\in\mathbb R^2$
$$\mathbb E\Bigl(\ell^{-2}\int_{z+T_\theta}Y_0(F;w,\theta)dw\Bigr)^2\le C(\kappa\gamma^2)^2\Bigl[(\mathbb EY_2(F;0,\theta))^2+\frac1{\kappa\gamma}\mathbb EY_2(F;0,\theta)^2\Bigr]+C_{\kappa,\gamma}\,\ell^3e^{-\ell/4}.$$

*Proof.* By stationarity $z=0$. Let $X:=Y_1(F^0;0,\theta)$ and $\eta=\frac{\kappa^2}{100}e^{-\ell}$. ($u$ is a.s. a regular value of $F^0$ near $\mathcal B(0,4\ell)$ by Bulinskaya's lemma, because $(F^0,\nabla F^0)(x)$ is non-degenerate there, Lemma 3.1(i).) $X$ is $\mathcal G_N$-measurable, in all $L^p$ by Lemma 3.1(ii), and
$X(w)=Y_1(F^w;w,\theta)$. Let $\Omega_w$ be the event that Lemma 6.1 applies at $w$ to $G_1=F$, $G_2=F^w$ with this $\eta$. By Lemma 3.1(i),(iii) $\mathbb P(\Omega_w^c)\le\eta^{-4}C\ell^2e^{-34\ell}+C\ell^2(4\eta)^{1/2}\le C_\kappa\ell^2e^{-\ell/2}$. So
$$Y_0(F;w,\theta)\le X(w)+Y_0(F;w,\theta)\mathbf 1_{\Omega_w^c},\qquad X(w)\le Y_2(F;w,\theta)+X(w)\mathbf 1_{\Omega_w^c},$$
and $\mathbb E[Y^2\mathbf 1_{\Omega_w^c}]\le\|Y\|_{L^4}^2\mathbb P(\Omega_w^c)^{1/2}\le C_\kappa\ell^3e^{-\ell/4}$ for $Y=Y_0(F;w,\theta)$ and $Y=X(w)$. Apply Lemma 4.2 to $X\ge0$ with $e=e_\theta$, $\alpha=(\lambda+3)D$, $\beta=(\lambda+3)\kappa D>1/a$; on $T_\theta$ the weight is $\ge e^{-1}$. This gives
$\mathbb E(\int_{T_\theta}X(w)dw)^2\le C(\kappa D^2)^2[(\mathbb EX)^2+C\frac{N+1}{a\kappa D}\mathbb EX^2]$, and $\frac{N+1}{\kappa D}\le\frac C{\kappa\gamma}$. Insert the bounds of $\mathbb EX$, $\mathbb EX^2$ by $Y_2(F;0,\theta)$. $\square$

## 7. Bundles of efficient arcs

**Proposition 7.1.** Let $\kappa,\xi,\gamma$ be as in Section 5, $\gamma\ge\kappa^{-2}\max(1,1/a)$, $\ell\ge1$, $D=\gamma\ell$. There is a measurable $\widetilde M_D\ge0$ such that every family of pairwise non-overlapping efficient arcs of $Z$ of span $D$, each with an endpoint in $\mathcal B(0,D)$, has at most $\widetilde M_D$ members, and
$$\mathbb E\widetilde M_D^2\le C_4\,\kappa\,\gamma^2\,b_{\ell/2}+C_{\kappa,\gamma}\ell^3e^{-\ell/4}.$$

(The trivial bound, (5.7), is $C\gamma^2b_\ell$. The gain is the factor $\kappa$.)

*Proof.* Let $\mathcal E$ be such a family. *Step 1.* For $\sigma\in\mathcal E$ the middle third of its chord is a segment of length $D/3$ in $\mathcal B(0,2D)$. Points on it with mutual distance $2\kappa D$ (at least $\frac1{6\kappa}$ of them) have different nearest points in $\kappa D\mathbb Z^2$, at distance $\le\kappa D$. Let $\mathcal E_z$ be the set of $\sigma\in\mathcal E$ whose middle third comes within $\kappa D$ of $z$. So
$$|\mathcal E|\le6\kappa\sum_{z\in\kappa D\mathbb Z^2,\ |z|\le3D}|\mathcal E_z|.\tag{7.1}$$

*Step 2.* Let $\Theta$ be a maximal subset of $\mathbb R/\pi\mathbb Z$ with mutual distances $\ge\kappa$; so $\frac\pi{2\kappa}\le|\Theta|\le\frac\pi\kappa$. By Lemma 5.3(i) and Lemma 5.1 the directions of the arcs in $\mathcal E_z$ differ by at most $C_2\kappa$, so there is $\theta\in\Theta$ within $(C_2+1)\kappa$ of all of them. By Lemma 5.3(ii) each $\sigma\in\mathcal E_z$ contains at least $\gamma/2$ non-overlapping $\kappa$-straight arcs of span $\ell$ with direction within
$(C_2+2)\kappa=\lambda\kappa$ of $\theta$. Let $\mathcal S$ be the set of all these arcs, $\sigma\in\mathcal E_z$; they are pairwise non-overlapping and $|\mathcal S|\ge\frac\gamma2|\mathcal E_z|$. If $x$ is an endpoint of an arc in $\mathcal S$, then $\mathcal B(x,2\ell)\subset z+T_\theta$: along $e_\theta$ the distance from $z$ is at most $\kappa D+1.1D+2\ell\le3D$, and across it at most $\kappa D$ (from $z$ to a point of the chord) plus $D(C_2+1)\kappa$ (slope of
the chord) plus $\kappa D$ (Lemma 5.3(i)) plus $2\ell=2D/\gamma\le2\kappa^2D\le\kappa D$. For every $w$ at most $Y_0(F;w,\theta)$ arcs of $\mathcal S$ have an endpoint in $\mathcal B(w,2\ell)$. So $4\pi\ell^2|\mathcal S|\le\int_{z+T_\theta}Y_0(F;w,\theta)dw$, and
$$|\mathcal E_z|\le\frac2\gamma\cdot\frac1{4\pi\ell^2}\max_{\theta\in\Theta}\int_{z+T_\theta}Y_0(F;w,\theta)dw=:\mathcal M_z.\tag{7.2}$$
Put $\widetilde M_D=6\kappa\sum_z\mathcal M_z$. There are at most $C\kappa^{-2}$ terms, so by Cauchy–Schwarz and stationarity $\mathbb E\widetilde M_D^2\le C\kappa^{-2}\mathbb E\mathcal M_0^2$, and by Lemma 6.2
$$\mathbb E\mathcal M_0^2\le\frac C{\gamma^2}\sum_{\theta\in\Theta}(\kappa\gamma^2)^2\Bigl[(\mathbb EY_2(F;0,\theta))^2+\frac1{\kappa\gamma}\mathbb EY_2(F;0,\theta)^2\Bigr]+C_{\kappa,\gamma}\ell^3e^{-\ell/4}.$$

*Step 3 (isotropy).* The law of $F$ is invariant under rotations about $0$, so $\bar m:=\mathbb EY_2(F;0,\theta)$ does not depend on $\theta$. The arcs in $\bigcup_\theta\mathcal A_2(F;0,\theta)$ are $\sqrt7\kappa$-straight, $\sqrt7\kappa\le1/3$, with spans in $[\ell-2\kappa^2,\ell+2\kappa^2]\subset[\ell/2,2\ell]$ and with an endpoint in $\mathcal B(0,2\ell+1)$. By (5.5) a non-overlapping family of such arcs has at most
$M^*:=\sum_{v\in\frac\ell2\mathbb Z^2,|v|\le4\ell}M_{\ell/2}(v)$ members. Lemma 5.2 (with $\kappa'=\sqrt7\kappa\leq 3\kappa$, $\Lambda=\lambda+2$) gives $\sum_{\theta\in\Theta}Y_2(F;0,\theta)\le CM^*$. Taking expectations, $|\Theta|\bar m\le C\mathbb EM^*$, so
$$\sum_{\theta\in\Theta}\bar m^2=|\Theta|\bar m^2\le\frac{C(\mathbb EM^*)^2}{|\Theta|}\le C\kappa\,\mathbb E(M^*)^2,\qquad\sum_{\theta\in\Theta}\mathbb EY_2(F;0,\theta)^2\le\mathbb E\Bigl(\sum_\theta Y_2(F;0,\theta)\Bigr)^2\le C\,\mathbb E(M^*)^2,$$
and $\mathbb E(M^*)^2\le Cb_{\ell/2}$. Altogether $\mathbb E\widetilde M_D^2\le C\kappa^{-2}\gamma^{-2}\kappa^2\gamma^4\bigl[\kappa+\frac1{\kappa\gamma}\bigr]b_{\ell/2}+C_{\kappa,\gamma}\ell^3e^{-\ell/4}$, and $\frac1{\kappa\gamma}\le\kappa$. $\square$

## 8. Proof of Theorem 2

Let $L\ge1$, $\ell_j=\gamma^jL$, $\Gamma=\gamma^k$ with $k$ as in Lemma 5.4, $A\ge2$. Take $M_{\Gamma L}(0)$ non-overlapping arcs as in the definition; they lie in $\mathcal B(0,2\Gamma L)$. Let $m_1$ be the number of those with $S_L(\sigma)\ge A\Gamma$ and $m_2$ the number of the others.

*First kind.* By (5.5) $A\Gamma m_1\le\sum_vM_L(v)$, $v\in L\mathbb Z^2$, $|v|\le(2\Gamma+1)L$; there are at most $C\Gamma^2$ such $v$. So $m_1\le m_1^*:=(A\Gamma)^{-1}\sum_vM_L(v)$ and $\|m_1^*\|_{L^2}^2\le CA^{-2}\Gamma^2b_L$.

*Second kind.* For $\sigma$ of the second kind let $J(\sigma)$ be the set of at least $k/2$ indices of Lemma 5.4. For fixed $j$ the efficient arcs of span $\ell_{j+1}$ contained in the different $\sigma$ with $j\in J(\sigma)$ are pairwise non-overlapping and have endpoints in $\mathcal B(0,2\Gamma L)$. Let $\widetilde M_{\ell_{j+1}}(v)$ be the variable of Proposition 7.1 for the disc $\mathcal B(v,\ell_{j+1})$. Then
$$\frac k2m_2\le\sum_{j=1}^{k-1}\#\{\sigma:j\in J(\sigma)\}\le\sum_{j=1}^{k-1}2\gamma^{-(k-j-1)}\sum_{v}\widetilde M_{\ell_{j+1}}(v),$$
$v\in\ell_{j+1}\mathbb Z^2$, $|v|\le2\Gamma L+\ell_{j+1}$, at most $C\gamma^{2(k-j-1)}$ points. So $m_2\le m_2^*$ with a measurable $m_2^*$, and by Minkowski's inequality, Proposition 7.1 (with $\ell=\ell_j\ge\gamma L$) and (5.7) (with $t=\gamma^j/2\ge1$)
$$\|m_2^*\|_{L^2}^2\le C\max_{1\le j<k}\gamma^{2(k-j-1)}\bigl(\kappa\gamma^2b_{\ell_j/2}+C_{\kappa,\gamma}\ell_j^3e^{-\ell_j/4}\bigr)\le C\kappa\max_j\gamma^{2(k-j)}\gamma^{2j}b_L+C_{\kappa,\gamma,k}L^3e^{-L/4}.$$
Hence, with a constant $C_5=C_5(a,b)$,
$$b_{\Gamma L}\le\Bigl(\frac{C_5}{A^2}+C_5\kappa\Bigr)\Gamma^2b_L+C_{\kappa,\gamma,k}L^3e^{-L/4}\qquad(L\ge1).\tag{8.1}$$
Now choose the parameters in this order, each depending only on $a,b$: $A$ with $C_5A^{-2}\le\frac14$; $\kappa\le\frac1{10}$ with $C_5\kappa\le\frac14$, $\xi=(\kappa/11)^2$; $\gamma\ge\max(2/\xi,\kappa^{-2},\kappa^{-2}/a)$; $k$ as in Lemma 5.4. (Then $\kappa D=\kappa\gamma\ell\ge\kappa^{-1}\ell\max(1,1/a)$, so the hypothesis of Lemma 6.2 holds.) So
$$b_{\Gamma L}\le\tfrac12\Gamma^2b_L+C'L^3e^{-L/4}\qquad(L\ge1),$$
with $C'=C'(a,b)$. Dividing by $(\Gamma^2/2)^{i+1}$ for $L=\Gamma^i$ and summing, $b_{\Gamma^i}\le C(\Gamma^2/2)^i=C\Gamma^{i(2-2c)}$ with $2c=\log2/\log\Gamma$, since $b_1\le C$. For $\Gamma^i\le R<\Gamma^{i+1}$ use (5.7). $\square$

*Where the hypotheses enter.* Planarity: Lemma 5.1 (disjoint curves). Isotropy: Step 3. The structure of the field: Lemma 4.1 only. The value of the level $u$ and the symmetry $F\sim-F$ play no role.

## 9. Proof of Corollary 3

(a) A component that meets $\mathcal B(0,T)$ and has diameter $\ge R$ contains an arc of span $\ge R/2$ with an endpoint in $\mathcal B(0,T)$. By (5.5) the number of these components is at most $\sum_vM_{R/2}(v)$, $v\in\frac R2\mathbb Z^2$, $|v|\le T+R$; there are at most $C(T/R)^2$ points and $\mathbb EM_{R/2}\le CR^{1-c}$.

(b) We may assume $R\ge4$. For $v\in\mathbb Z^2$ let $I_v$ be the indicator of the event that some arc $\sigma_v$ of span $R$ and length $\le A$ has an endpoint $x_v\in\mathcal B(v,1)$; by (5.2) we may take $\sigma_v\subset\mathcal B(x_v,R)$. Among the $\sigma_v$ with $|v|\le R-1$, $I_v=1$, choose a maximal pairwise non-overlapping family $\mathcal S$; $|\mathcal S|\le M_R(0)$. Every $\sigma_v$ meets a member $\sigma$ of $\mathcal S$, so $x_v$ lies on the part of $Z$ within
arc length $A$ of $\sigma$, which is a curve of length $\le3A$ (or a closed curve of smaller length) and meets at most $CA$ of the discs $\mathcal B(v,1)$. So $\sum_{|v|\le R-1}I_v\le CAM_R(0)$. Take expectations.

(c) Let $c'<c''<c$. By (b), stationarity and the Borel–Cantelli lemma, almost surely for every $v\in\mathbb Z^2$ and all $i\ge i_0(v)$ no arc of span $2^i$ and length $\le2^{i(1+c'')}$ has an endpoint in $\mathcal B(v,1)$. Let $x\in\Gamma$, $|x-v|\le1$, $2^i\le R<2^{i+1}$, $i\ge i_0(v)$. The arc from $x$ to the first point at distance $R$ contains the arc to the first point at distance $2^i$, so its length is $\ge2^{i(1+c'')}\ge(R/2)^{1+c''}\ge R^{1+c'}$ for large $R$. $\square$

## 10. Proof of Theorem 1

Let $F$ be the random plane wave ($a=b=1$) and $c$ the exponent of Theorem 2; we may assume $c\le1$. Fix $p\in\mathbb S^2$, identify $T_p\mathbb S^2$ with $\mathbb R^2$ and put $E(x)=\exp_p(x/n)$, $g_n=f_n\circ E$. The covariance of $g_n$ is $K_n(x,y)=P_n(\cos d(E(x),E(y)))$; let $K(x,y)=J_0(|x-y|)$.

**Lemma 10.1.** For $1\le\rho_1\le n^{1/3}$, $n\ge n_0$, the fields $g_n$ and $F$ can be realized on one probability space so that $\mathbb E\|g_n-F\|^2_{C^2(\mathcal B(0,\rho_1))}\le C\rho_1^{5}n^{-1/2}$.

*Proof.* (1) *Closeness of the kernels.* Let $|x|,|y|\le\rho_1+2$ and $\vartheta=d(E(x),E(y))\le3(\rho_1+2)/n$. In normal coordinates the metric is $I+O(|v|^2)$, so $|n\vartheta-|x-y||\le C\rho_1^3/n^2$. By Laplace's integral $P_n(\cos\vartheta)=\frac1\pi\int_0^\pi(\cos\vartheta+i\sin\vartheta\cos\psi)^nd\psi$, and $\log(\cos\vartheta+i\sin\vartheta\cos\psi)=i\vartheta\cos\psi+O(\vartheta^2)$; as $n\vartheta^2\le C$,
$|P_n(\cos\vartheta)-J_0(n\vartheta)|\le Cn\vartheta^2\le C\rho_1^2/n$. With $|J_0'|\le1$: $|K_n-K|\le\varepsilon:=C\rho_1^2/n$.

(2) *Derivatives.* $\mathbb E|\nabla^jf_n|^2$ is constant on $\mathbb S^2$ and at most $C_jn^{2j}$ (elliptic regularity for $-\Delta f_n=n(n+1)f_n$), so $\mathbb E|\partial^\alpha g_n(x)|^2\le C_\alpha$, and all derivatives of $K_n$ and $K$ of order $\le40$ are bounded by $C$. By interpolation between orders $0$ and $40$ the derivatives of $K_n-K$ of order $\le20$ are $\le C\varepsilon^{1/2}$ on $\mathcal B(0,\rho_1+1)^2$.

(3) *Coupling.* Let $B$ be the open disc of radius $\rho_1+1$, $\mathcal H=W^{4,2}(B)$, and $Q_n,Q$ the covariance operators of $g_n|_B$, $F|_B$ in $\mathcal H$. If $\mathcal W$ is a standard cylindrical Gaussian on $\mathcal H$, then $Q_n^{1/2}\mathcal W$ and $Q^{1/2}\mathcal W$ have the laws of $g_n|_B$ and $F|_B$, and $\mathbb E\|Q_n^{1/2}\mathcal W-Q^{1/2}\mathcal W\|^2_{\mathcal H}=\|Q_n^{1/2}-Q^{1/2}\|_{HS}^2\le\|Q_n-Q\|_1$ (Powers–Størmer
inequality). The operator $Q_n-Q$, $h\mapsto\langle(K_n-K)(x,\cdot),h\rangle_{\mathcal H}$, factors through $W^{6,2}(B)$: as an operator $\mathcal H\to W^{6,2}(B)$ its Hilbert–Schmidt norm is the norm of $K_n-K$ in $W^{6,2}_xW^{4,2}_y$, at most $C\rho_1^2\varepsilon^{1/2}$, and the embedding $W^{6,2}(B)\to W^{4,2}(B)$ is Hilbert–Schmidt with norm $\le C\rho_1$ (extend to a torus of side $8(\rho_1+1)$ and use Fourier series).
So $\|Q_n-Q\|_1\le C\rho_1^3\varepsilon^{1/2}\le C\rho_1^4n^{-1/2}$. Finally $W^{4,2}(B)\subset C^2(\bar B)$ with a constant independent of $\rho_1\ge1$. $\square$

**Lemma 10.2.** For all $p\ge1$: $\sup_{n,u,q}\mathbb E\bigl[(n\mathcal H^1(\{f_n=u\}\cap\mathcal B(q,1/n)))^p\bigr]<\infty$.

*Proof.* As Lemma 3.1(ii). Crofton's formula on $\mathbb S^2$: $\mathcal H^1(\gamma)=\frac14\int_{\mathbb S^2}\#(\gamma\cap e^\perp)d\sigma(e)$; only great circles at distance $\le1/n$ from $q$ contribute, a set of measure $\le4\pi/n$. On such a circle, parametrized by arc length $t$ from its point $q'$ closest to $q$, $h(z)=f_n(\cdot)$ at $t=z/n$ is a trigonometric polynomial $\sum_{|k|\le n}A_ke^{ikz/n}$ with uncorrelated $A_k$ and $\sum\mathbb E|A_k|^2=P_n(1)=1$, so
$\mathbb E|h(z)|^2\le e^{2|\operatorname{Im}z|}$, and $h(0)=f_n(q')\sim N(0,1)$. Jensen's formula bounds the number of zeros of $h-u$ in $|z|\le1$ as before. $\square$

*Proof of Theorem 1.* For $q\in\mathbb S^2$ and $1\le R_1\le n^{\delta_0}$, $\delta_0:=1/400$, let $M^{(n)}_{R_1}(q)$ be the maximal number of pairwise non-overlapping arcs of $\{f_n=u\}$ with endpoints $x,y$ such that $d(x,y)=R_1/n$, $d(x,q)\le R_1/n$ and which are contained in the geodesic disc $\mathcal B(x,R_1/n)$. We claim
$$\mathbb E M^{(n)}_{R_1}(q)^2\le CR_1^{2-2c}\qquad(1\le R_1\le n^{\delta_0}).\tag{10.1}$$
For $n\le n_0$ or $R_1\le4$ this follows from Lemma 10.2, since $M_{R_1}^{(n)}(q)\le nR_1^{-1}\mathcal H^1(\{f_n=u\}\cap\mathcal B(q,2R_1/n))$. Let $n>n_0$, $R_1>4$, $q=p$, and use the coupling of Lemma 10.1 with $\rho_1=4R_1$. Let $\eta=n^{-1/20}$ and $\Omega=\{\|g_n-F\|_{C^1(\mathcal B(0,4R_1))}\le\eta^2,\ |F-u|+|\nabla F|\ge4\eta\text{ on }\mathcal B(0,4R_1)\}$. By Lemma 10.1 and Lemma 3.1(iii),
$\mathbb P(\Omega^c)\le C\eta^{-4}R_1^5n^{-1/2}+CR_1^2\eta^{1/2}\le CR_1^5n^{-1/40}$. On $\Omega$ the flow of Lemma 6.1 maps arcs of $\{g_n=u\}$ in $\mathcal B(0,3.5R_1)$ to arcs of $Z=\{F=u\}$, moving points by at most $\eta$. The arcs counted in $M_{R_1}^{(n)}(p)$, read in the chart $E$, lie in $\mathcal B(0,2R_1+1)$ and have Euclidean span $\ge R_1-1$; their images are non-overlapping arcs of $Z$ of span $\ge R_1/2$ with an endpoint in
$\mathcal B(0,R_1+1)$. So on $\Omega$, $M_{R_1}^{(n)}(p)\le\sum_vM_{R_1/2}(v)$ over $C$ points $v$, and Theorem 2 bounds the second moment by $CR_1^{2-2c}$. On $\Omega^c$ use $\|M_{R_1}^{(n)}(p)\|_{L^4}\le CR_1$ (Lemma 10.2 and Minkowski): $\mathbb E[M_{R_1}^{(n)}(p)^2\mathbf 1_{\Omega^c}]\le CR_1^2\mathbb P(\Omega^c)^{1/2}\le CR_1^{9/2}n^{-1/80}\le C$. This proves (10.1).

Let $1\le R\le\pi n$, $R_1=\min(R,n^{\delta_0})$, and let $\mathcal P\subset\mathbb S^2$ be a maximal set with mutual distances $\ge R_1/n$; $|\mathcal P|\le C(n/R_1)^2$. A component of diameter $\ge R/n$ contains an arc whose endpoints have distance $\ge R/n$, so by the walk of (5.3) (which uses only the triangle inequality) at least $\lfloor R/R_1\rfloor\ge R/2R_1$ non-overlapping arcs of the kind counted by $M^{(n)}_{R_1}$. Hence
$$N_R(f_n;u)\le\frac{2R_1}R\sum_{q\in\mathcal P}M^{(n)}_{R_1}(q),\qquad\|N_R(f_n;u)\|_{L^2}\le C\frac{R_1}R\Bigl(\frac n{R_1}\Bigr)^2R_1^{1-c}=C\frac{n^2}RR_1^{-c}.$$
If $R\le n^{\delta_0}$, then $R_1^{-c}=R^{-c}$; otherwise $R_1^{-c}=n^{-c\delta_0}\le CR^{-c\delta_0}$. So Theorem 1 holds with the exponent $c\delta_0$. $\square$

**Remark 10.3 (nodal domains).** Every component of $\{f_n=0\}$ borders two nodal domains, and for $R/n<1$ at most one nodal domain of diameter $\ge R/n$ has only boundary components of diameter $<R/n$: each of these curves bounds a set $K_i$ of diameter $<R/n$, the domain is the complement of the union of the $K_i$, and every other nodal domain lies in some $K_i$. So the number of nodal domains of diameter $\ge R/n$ is at most $2N_R(f_n;0)+1$
for $R<n$, and Theorem 1 holds for nodal domains as well, up to the term $+1$ (for $R\ge n$ use $R/4$).

**Remark 10.4 (what is really used).** Theorem 2 holds, with the same proof, for every isotropic field for which Lemma 4.1 holds with $\mu_X(B)\le C(r\ell)^{c_0}\operatorname{Var}X$ for some $c_0>0$, for observables local at scale $\ell$. For isotropic fields this only excludes a concentration of the spectral measure near $0$. For fields without isotropy the statement can fail in spirit: a narrow spectral measure near $\pm e_1$ gives long almost straight nodal
lines at moderate scales.

## 11. Proof of Proposition 4; what this gives for the question, and what stays open

*Proof of Proposition 4.* Almost surely the nodal set is a disjoint union of smooth closed curves, transversal to the two boundary circles of the closed annulus $\mathcal A=\{y:r\le d(x,y)\le r'\}$. If $\{f_n>0\}\cap\mathcal A$ has no component that meets both circles, then $\{f_n\leq 0\}\cap\mathcal A$ contains a closed curve that separates them
(planar duality), and by regularity of the nodal set also $\{f_n<0\}\cap\mathcal A$ does. The same holds with the signs exchanged. So if there is no crossing of either sign, then $\mathcal A$ contains two disjoint Jordan curves that separate its boundary circles, one in $\{f_n>0\}$ and one in $\{f_n<0\}$. A component of the nodal set lies between them and separates them; it lies
in $\mathcal A$, surrounds the inner disc and has diameter in $[r,2r']$. As $f_n$ and $-f_n$ have the same law, this happens with probability at least $1-2\pi_+(r,r')$. Apply this to $\ge c_0r'^{-2}$ centres $x$ with disjoint discs of radius $r'$. $\square$


Question 6.2 asks for an estimate of the mean number of components of diameter comparable to $n^{-\alpha}$. The only known estimate was the trivial $O(n^{1+\alpha})$. Theorem 1 replaces the exponent $1+\alpha$ by $1+\alpha-c(1-\alpha)$ for every $\alpha\in(0,1)$. In other words, the trivial bound is never sharp: a positive proportion of the nodal length, or even a proportion $R^{-c}$, cannot sit in components whose length is comparable to their diameter $R/n$.
Open: the true exponent (conjecturally $2\alpha$); every nontrivial lower bound for $M_\alpha(n)$; an explicit $c$.
By Proposition 4 the lower bound of the conjectured order is reduced to a one-arm estimate over a range of scales $n^{2\varepsilon}$, i.e. to a quantitative form of the absence of percolation (N093).
Smallest missing step towards a better exponent in the upper bound: control of curves that are slightly tortuous at every scale; for them only the length gain $(1+\xi)$ per scale is used.
For lower bounds one needs, at least with probability $R^{-C}$, a closed nodal curve of diameter about $R$ in a disc of radius $CR$; the obstruction is that a Cameron–Martin perturbation of the plane wave which acts in a unit disc has a tail $|x|^{-1/2}$ and changes the connections far away.

## 12. Literature

Read: Nazarov–Sodin 2010 (arXiv:1003.4237), Sections 5–6; Sodin's lecture notes 2016, Section 1.5, Question 3 ("This is the only thing we know about statistics of the components with large diameter": zero density); Muirhead–Rivera–Vanneuville 2023 (arXiv:2010.11770), introduction and Section 1.5; Vernotte 2024 (arXiv:2410.01453), introduction and Theorem 1.13; Aizenman–Burchard 1999 only through Vernotte's account of it.
Searched (21 December 2026): arXiv (abstracts: nodal AND percolation 32 hits, percolation AND FKG 23, percolation AND "positive association" 13, "random plane wave" 21, nodal AND "Gaussian field" AND components 11, "nodal lines" AND length AND random 8), three web searches on large nodal components, on long nodal lines and on the plane wave. Nothing on an upper bound better than the length bound for the plane wave or for spherical harmonics.

- Theorem 1, Theorem 2, Corollary 3 for the random plane wave and for spherical harmonics: **NEW AS FAR AS WE CAN TELL.**
- *Closest known result.* For $F=q*W$ with a rapidly decaying, $D_4$-symmetric kernel, also without positivity, Vernotte (Theorem 1.13) proves that with probability close to $1$ every nodal line of diameter $\ge\lambda$ in a box of side $\lambda$ has length $\ge C_1\lambda^{s_1}$, $s_1>1$. For such fields this is stronger than Theorem 2. It uses quasi-independence of far regions (decay $|x|^{-\beta}$, $\beta>\beta_0>4$) and the crossing probability $\le1/2$ of squares, and does not apply to the plane wave
  (covariance $\asymp|x|^{-1/2}$) or to spherical harmonics.
- *Credit.* The idea that a random curve system without straight runs has dimension $>1$ is due to Aizenman and Burchard (Duke Math. J. 99 (1999)). New here: the use of isotropy and planarity instead of crossing probabilities, the second-moment recursion for the number of disjoint arcs, and the decorrelation Lemma 4.1–4.2, which needs no decay of the covariance and is uniform in the scale. A related averaged remark (the trivial bound is off by $\log n$ for most $\alpha$) is lead L5 of `catalog/recheck/sweep2_C2.md`.

## 13. Steps an auditor should attack hardest

1. Lemma 4.1: is a local observable really well approximated by a $\mathcal G_N$-measurable one with $N\asymp\ell$ (Lemma 6.2, use of $Y_1(F^w;w,\theta)$), and is the arc estimate uniform in $q$ and in the frozen variables?
2. Proposition 7.1, Step 3: the powers of $\kappa$ and $\gamma$. The gain $\kappa$ comes from $|\Theta|\bar m^2$; it must beat the loss $\kappa^{-2}$ in the number of centres $z$, which is compensated by the factor $6\kappa$ of (7.1) and by the width $\kappa D$ of $T_\theta$.
3. Lemma 5.2: the piercing argument (Helly) and the claim that arcs through a given point have at most two directions.
4. Section 8: constants $C_5$ must not depend on $k,\gamma,\kappa$; note that (5.7) is always used in one step, never iterated.
5. Lemma 5.4 with (5.4): exact integrality, no rounding losses over $k$ scales.
6. Section 10: constants uniform in $u$ and $n$; only scales up to $n^{1/400}$ are compared with the plane; larger components are cut into pieces.

## 14. Proposed text for the sheet

```latex
\begin{quote}
\textbf{Partial result: a power saving over the trivial bound.}

\begin{itemize}
\item[(1)] There are absolute constants $c>0$, $C<\infty$ such that for all $n\ge1$, $1\le R\le\pi n$ and every level $u\in\R$ the number $N_R$ of
components of $\{f_n=u\}$ of diameter at least $R/n$ satisfies $(\E N_R^2)^{1/2}\le Cn^2R^{-1-c}$. In particular
\[
M_\alpha(n)\le C\,n^{1+\alpha-c(1-\alpha)}\qquad(0<\alpha<1).
\]
\item[(2)] Let $F$ be the random plane wave (or any isotropic planar Gaussian field with spectral measure in an annulus $\{a\le|\omega|\le b\}$, $a>0$) and $Z=\{F=u\}$. The maximal number of
pairwise non-overlapping arcs of $Z$ whose endpoints have distance $R$ and which start in the disc of radius $R$ about $0$ has second moment at most $CR^{2-2c}$. So the mean
number of components of diameter $\ge R$ that meet the disc of radius $T\ge R$ is at most $CT^2R^{-1-c}$. If $Z$ has an unbounded component, then almost surely each of its arcs
from a given point to distance $R$ has length at least $R^{1+c'}$ for all large $R$ and every $c'<c$.
\end{itemize}
The constant $c$ is not explicit. No positive association and no crossing estimates are used. The true order (conjecturally $n^{2\alpha+o(1)}$) and every nontrivial lower bound remain open.
\end{quote}

\noindent\emph{Proof in brief.} Let $b_\ell$ be the second moment of the number of disjoint nodal arcs of span $\ell$ in a disc of radius $\ell$; trivially $b_{t\ell}\le Ct^2b_\ell$.
\begin{itemize}
\item \emph{Dichotomy} (after Aizenman--Burchard). An arc of span $\Gamma\ell$ either contains at least $A\Gamma$ disjoint arcs of span $\ell$, which gains a factor $A^2$ in the recursion, or it is almost straight, with almost straight pieces,
at half of the intermediate scales.
\item \emph{Planarity.} Disjoint almost straight arcs that pass through the same small disc are parallel up to a small angle $\kappa$. So in a box of side $\gamma\ell$ they force most of the smaller arcs that they contain to have one direction $\theta$.
\item \emph{Isotropy and decorrelation.} The number of almost straight arcs of span $\ell$ with direction $\theta\pm\kappa$ has mean only $O(\kappa)$ times the total. Its average over a region of width $\beta\gg\ell$ has relative variance $O(\ell/\beta)$, uniformly in $\ell$: a function of
the field in a disc of radius $\ell$ has chaos kernels that are trigonometric polynomials of degree $O(\ell)$ in each variable on the circle, so by Nikolskii's inequality little of their mass lies on the resonant set $|\omega_1+\dots+\omega_q|\le1/\beta$. So straight bundles gain a factor $\kappa$.
\item \emph{Conclusion.} $b_{\Gamma\ell}\le\frac12\Gamma^2b_\ell$ up to exponentially small terms, for a fixed large $\Gamma$. The sphere is compared with the plane up to the scale $n^{1/400}$; larger components are cut into pieces.
\end{itemize}

\noindent\emph{Novelty and credit.} We found no bound better than the length bound for the random plane wave or for spherical harmonics. For fields $q*W$ with rapidly decaying $D_4$-symmetric kernel, also
without positive correlation, Vernotte \cite[Theorem~1.13]{Ver24} proves more: with high probability all long nodal lines have superlinear length. His proof uses quasi-independence and does not apply to the plane wave. The dichotomy is
Aizenman and Burchard's \cite{AB99}; the use of isotropy, planarity and the spectral decorrelation lemma is new as far as we can tell.
```

Bibliography entries to add: `AB99`: M. Aizenman, A. Burchard, *Hölder regularity and dimension bounds for random curves*, Duke Math. J. **99** (1999), no. 3, 419–453, DOI 10.1215/S0012-7094-99-09914-3; arXiv:math/9801027. `PS70` (only for a paper): R. T. Powers, E. Størmer,
*Free states of the canonical anticommutation relations*, Comm. Math. Phys. **16** (1970), 1–33, Lemma 4.1.

## Errata after the audit (22 December 2026, PT)

The text above is unchanged (its md5 was efbfffb5bbfb4a27d8b4d9835ca02b25). The items are the fixes F1-F6 of `audit_hostile_A.md`, Section 5. They concern novelty, credit and wording; no statement and no proof changes. Section 14 is superseded by the sheet N091.

1. (F1, novelty; Sections 1, 12, 14) "Theorem 1, Theorem 2, Corollary 3 ... NEW AS FAR AS WE CAN TELL" is right only for the level $u=0$ and for the uniformity in $u$. For a *fixed* level $u\ne0$ a power gain with an explicit exponent was known in substance: S. Muirhead, *A sprinkled decoupling inequality for Gaussian processes and applications*, Electron. J. Probab. 28 (2023), 1-25, arXiv:2302.06309, Example 3.9, shows for the random plane wave that $0$ is joined to distance $R$ in $\{F\ge|u|\}$ with probability at most $C_{u,\delta}R^{-1/2}(\log R)^{2+\delta}$. Hence the density of components of $\{F=u\}$ of diameter $\ge R$ is at most $C_{u,\varepsilon}R^{-3/2+\varepsilon}$ (derivation in the audit, Section 3), and by Section 10 there is a power gain on the sphere, too. See also S. Muirhead, I. Wigman, Probab. Theory Related Fields 194 (2025), 2099-2172, Theorem 1.6 (macroscopic components of spherical harmonics, $u\ne0$). The constants there are not uniform as $u\to0$. The sentence "Nothing on an upper bound better than the length bound for the plane wave or for spherical harmonics" in Section 12 holds for $u=0$ only.
2. (F2, Section 1, after Corollary 3) "(a) is the first quantitative information on Question 3 of Sodin's lecture notes" should read "(a) improves the length bound in Question 3 for these fields". The question is asked for general translation-invariant fields; for positively correlated fields with fast decay V. Beffara and D. Gayet (Publ. Math. IHES 126 (2017), Theorem 1.3: one-arm probability at most $(s/t)^\eta$) give a power gain at $u=0$.
3. (F3, Sections 12, 14) Vernotte's Theorem 1.13 is not "stronger than Theorem 2" and does not "prove more". It says that for every $\delta$ there is $C_1(\delta)$ such that with probability at least $1-\delta$ all curves of diameter $\ge\lambda$ in the box have length $>C_1\lambda^{s_1}$. This gives no rate for the mean number of components; Theorem 2 in turn does not give his statement.
4. (F4, Section 12) Lemmas 4.1, 4.2: for one fixed observable of the plane wave the relative order $1/\beta$ of the variance of averages is known (L. Gass, G. Peccati, M. Stecconi, arXiv:2606.07842, Theorem 2.4.1; D. Beliaev, A. Hegde, arXiv:2606.15630, Theorem 2.1). New as far as we can tell is the linear dependence on the scale $\ell$ of the observable.
5. (F5, Remark 10.4) Not proved. That the spectral measure lives in an annulus is used not only for Lemma 4.1 but also for the truncation (Lemma 3.1 (i)) and for the length moments (Lemma 3.1 (ii)).
6. (F6, Section 14) In "Planarity": the parallel arcs lie in a strip of size $D\times O(\kappa D)$, $D=\gamma\ell$, not in "a box of side $\gamma\ell$", and it is at least $\gamma/2$ disjoint pieces of span $\ell$ of each arc, not "most of the smaller arcs", that have the direction $\theta$. In "Isotropy and decorrelation": "relative variance $O(\ell/\beta)$" should read "variance at most $C(\ell/\beta)$ times the variance of the observable".
