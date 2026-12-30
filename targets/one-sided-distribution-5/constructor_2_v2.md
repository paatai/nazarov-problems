Curated by Paata Ivanisvili

*(Version 2, 30 December 2026: `constructor_2.md`, md5 1e15eafb71a66c4c16447499c7d6494c, with the corrections of the hostile audit (audit_hostile_2.md, K1-K7). The audited version is kept unchanged. State of the checks: `AUDIT.md`.)*

# N130: critical chains without clusters do not exist (no condition of the type delta M/|x| on the length of a piece)

Problem: N130, folder `targets/one-sided-distribution-5/`. Third constructor, 30 December 2026. This text can be read without `constructor.md` in the same folder (Theorem A there: far pieces that are short and separated; only the proof of Theorem I refers to it); it uses the same idea, but the condition on the length of the pieces is removed. It uses Sections 5, 6, 7 of `targets/one-sided-distribution-4B/constructor_B.md` (Theorems B, C; audited: valid), called [4B] below.

**Status: Proposition F, Theorems D, E, Corollary G PROVED (Sections 2-8), Theorems H, I PROVED (Section 9); not audited.** Not claimed: questions (a), (b), (c) for sets with clusters (Section 10).

## 1. Claims

f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0), ||.|| = norm of L^2(R). Fix 0 < eps <= 1/4. delta > 0 is an absolute constant, C_1 = C_1(eps), M_0 = M_0(eps).

**Far hypothesis FH(M, lambda, R_*).** f in L^2(R), E, Sigma in R_- measurable, 0 < lambda <= 1, D_0 := C_1 M^{1+eps}/lambda <= R_*, and
1. ||f|| <= 1, int_{R_- \ E}|f|^2 <= e^{-2M}, int_{R_- \ Sigma}|f^|^2 <= e^{-2M};
2. in (-infinity,-R_*/4) the set E coincides with a union of intervals J_n in R_- (the *pieces*), and any two pieces have a distance >= lambda;
3. for every r >= R_*/4 the pieces J_n that meet [-2r,-r] and are longer than delta M/r have the total length <= delta M/D_0;
4. 2. and 3. hold for Sigma, with intervals J'_n.

There is no condition of the type delta M/|x| on the length of a single piece: pieces of length <= delta M/r are free, and longer ones are only counted in 3.; by 3. each far piece has length <= 4 delta M/D_0 = c(eps) lambda M^{-eps}. In particular 3. holds if |E cap [-2r,-r]| <= (delta/3) M/D_0 = c(eps) lambda M^{-eps} for all r >= R_*/8. Nothing is assumed about E and Sigma in (-R_*/4,0), and nothing about the arithmetic of the pieces.
In Theorems H and I it is enough that E cap (-inf,-R/4) is *covered* by the J_n (and Sigma by the J'_n): Lemma 2 and Step 2 use only that f is small outside of the union, and Step 5 uses E itself. So there a cluster whose hull is shorter than delta M/r is harmless. In F, D, E, G the pieces are the sets themselves, and the measure of the hulls counts.

For T, S <= 0 and m > 0 let, as in [4B], S(T,S;m) be the statement
  ||P_{<S}(f 1_{(-inf,T)})|| <= e^{-m} and ||1_{(-inf,T)} P_{<S} f|| <= e^{-m} (P_{<S}: projection onto the frequencies < S).

> **Proposition F (the far quadrant is clean, without loss).** Let M >= M_0, let FH(M,lambda,R_*) hold, and let E, Sigma be contained in (-X,0) with log_2 X <= e^{M/10}. If T, S <= -7R_*, T is not in the interior of a piece J_n, and S is not in the interior of a piece J'_n, then S(T,S; M/10) holds.

> **Theorem D.** There is an absolute constant C_D (it does not depend on eps) such that the following holds. Let M >= M_0, let FH(M,lambda,R_*) hold, let E, Sigma be contained in (-X,0), log_2 X <= e^{M/10}, a = |E| < infinity, b = |Sigma| < infinity, a_1 = |E cap (-9R_*,0)|, b_1 = |Sigma cap (-9R_*,0)|, and let
>   M' := M exp(-C_D(1 + (a b_1)^{1/2} + (a_1 b)^{1/2})) >= C_D (1+ab).
> Let 2000(a+b) <= A_0 <= R_*. Then there are T, S in [-A_0-200(a+b), -A_0] such that S(T,S;M') holds.

Theorem C of [4B] has the same conclusion for all sets with (ab)^{1/2} in place of (a b_1)^{1/2} + (a_1 b)^{1/2}. So under the far hypothesis the far part of E and the far part of Sigma do not cost anything *together*.

> **Theorem E.** Let f in L^2(R), f not 0. There are an absolute constant c_E > 0 (it does not depend on eps) and M_f, which depends on f and eps, such that for all M >= M_f and all E, Sigma, lambda, R_*, X with FH(M,lambda,R_*), E, Sigma in (-X,0), log_2 X <= e^{M/10}, a = |E| < infinity, b = |Sigma| < infinity (a_1, b_1 as in Theorem D)
>   (1+a)(1+b_1) + (1+a_1)(1+b) >= c_E log^2 M.

> **Corollary G (critical chains).** For every K >= 1 there is eps(K) > 0 with the following property. Let f in L^2(R), and suppose that for a sequence M -> infinity there are E, Sigma in (-X,0), log_2 X <= M^K, with int_{R_- \ E}|f|^2 + int_{R_- \ Sigma}|f^|^2 <= e^{-2M} and
>   |E cap [-2^{i+1},-2^i]| <= K/i, |Sigma cap [-2^{i+1},-2^i]| <= K/i (i >= 1), |E cap (-2,0)|, |Sigma cap (-2,0)| <= K,
> such that E cap (-inf,-1) and Sigma cap (-inf,-1) are unions of intervals with mutual distances >= M^{-eps(K)}. Then f = 0.

> **Theorems H and I (Section 9).** If FH holds with R_* = D_0 =: R (no condition on X, |E|, |Sigma|), then all pieces beyond 2R can be deleted, and the level drops from M to M/20 once. Hence f = 0, if this holds for a sequence M -> infinity with R <= M^kappa and (1+|E cap (-2R,0)|)(1+|Sigma cap (-2R,0)|) <= M/log^5 M.

*Meaning.* The simplest scenario in which the bound (1+A(M))(1+B(M)) >= c log^2 M of [4B] would be sharp is a critical chain [heuristic; a mass of the order log M can also sit on few dyadic intervals]: at the level e^{-M} the set E has the measure about K/i in the i-th dyadic interval, so that |E| is about K log M, and the same for Sigma. By Corollary G this is impossible, *whatever the lengths, the number and the positions of the pieces are*, unless the pieces form clusters:
gaps smaller than M^{-eps}. (A cluster whose hull is short may be regarded as one piece.)

## 2. Conventions

$e(t)=e^{2\pi it}$; $\check g(t)=\int g(\xi)e(t\xi)d\xi$; $P_y(t)=\frac1\pi\frac y{y^2+t^2}$ and $P_yg=P_y*g$. $C,c>0$ depend only on $\varepsilon$. Let $\gamma=1-\frac\varepsilon2$, so $(1+\varepsilon)\gamma\ge1$.

*Notation.* In Sections 2-6 and 9 $b=\frac{D_0}{64}$ and $a_p$, $a=a_{3R/2}$ are functions; in Sections 1, 7, 8 $a=|E|$, $b=|\Sigma|$. $K$ is the number of scales in Section 5 and the constant of Corollary G in Sections 1 and 8.

**Smooth functions.** A function $g\in C_c^\infty(\mathbb R)$ with $|g^{(j)}|\le K^{j+1}(j!)^{1/\gamma}$ ($j\ge0$) satisfies $|\hat g(u)|+|\hat g'(u)|\le Ce^{-c|u|^\gamma}$, $u\in\mathbb R$. Fix such functions $q,\varkappa$, even and with values in $[0,\infty)$: $\operatorname{supp}q\subset[-\frac12,\frac12]$, $\int q^2=1$; $\varkappa=1$ on $[-\frac12,\frac12]$, $\operatorname{supp}\varkappa\subset(-1,1)$, $\varkappa\le1$.

**Parameters.** $A=100e^{800}$, $\delta=10^{-4}A^{-1}$, $k=\lfloor M/120\rfloor$, $\Lambda=17^k$; so $\Lambda^2\le e^{M/20}$ and $(\frac5{A-4})^k\le e^{-2M}$. $D_0=C_1M^{1+\varepsilon}/\lambda$, $b=\frac{D_0}{64}$, $D_i=2^iD_0$, $w_i=4\delta M/D_i$. $C_1$ is large enough (depending on $\varepsilon$), $M\ge M_0$. Then
$$(b\lambda)^\gamma\ge C_1^{1/2}M,\qquad w_0\le\tfrac\lambda8,\qquad w_0\le\tfrac b{100}.\tag{2.1}$$
In Sections 3-6 we assume $FH(M,\lambda,R_*)$. Let $f_n=f\mathbf 1_{J_n}$. *Every piece that meets $(-\infty,-\frac{R_*}4)$ has $|J_n|\le w_0$:* it meets $[-2r,-r]$ for some $r\ge\frac{R_*}4$, and either $|J_n|\le\frac{\delta M}r\le\frac{4\delta M}{D_0}$, or it is counted in 3. and $|J_n|\le\frac{\delta M}{D_0}$.

**Symmetry.** $f^\sharp=\overline{\hat f}$, $(f^\sharp)^\wedge=\overline f$; $FH$ is invariant under $(f,E,\Sigma)\mapsto(f^\sharp,\Sigma,E)$.

**Kernels.** $\varphi_b(x)=\frac1bq(\frac xb)^2$ and $\Phi_v(x)=\frac1bq(\frac xb)e(\frac{vx}b)$ for $|v|\le\frac{b\lambda}8$. Let $\mathcal N$ be the set of these functions. They vanish outside of $[-\frac b2,\frac b2]$ and their $L^1$ norms are $\le C$.

**Lemma 1 (locality).** *Let $\Phi\in\mathcal N$ and $\sigma=\sigma_1*\Phi$, $|\sigma_1|\le1$. Then $\sigma=\sigma'+\sigma''$ with $|\sigma'|\le C$, $|\sigma''|\le e^{-2M}$, and the operator $\sigma'(D)$ has a kernel that vanishes for $|x-y|\ge\lambda$: $\langle\sigma'(D)g,h\rangle=0$ if the supports of $g,h$ have a distance $\ge\lambda$. If $\sigma_1$ has compact support, the kernel of $\sigma'(D)$ is
$\varkappa(\frac{x-y}\lambda)\check\sigma(x-y)$.*

*Proof.* Let $\Theta$ be the function with $\check\Theta(t)=\check\Phi(t)(1-\varkappa(\frac t\lambda))$, $\sigma''=\sigma_1*\Theta$. On the support of $\check\Theta$ we have $|t|\ge\frac\lambda2$; for $\Phi=\Phi_v$, $\check\Phi_v(t)=\hat q(-bt-v)$ with $|bt+v|\ge\frac34b|t|$. So $|\check\Theta(t)|\le Ce^{-c(b|t|)^\gamma}$, $|\check\Theta'(t)|\le C(b+\frac1\lambda)e^{-c(b|t|)^\gamma}$, and
$\|\Theta\|_1\le(\frac\pi\lambda)^{1/2}\bigl(\int(1+\lambda^2\xi^2)|\Theta|^2d\xi\bigr)^{1/2}\le(\frac\pi\lambda)^{1/2}\bigl(\int|\check\Theta|^2+\lambda^2|\check\Theta'|^2dt\bigr)^{1/2}\le C(1+b\lambda)e^{-c(b\lambda)^\gamma}\le e^{-2M}$ by (2.1). $\sigma'=\sigma_1*(\Phi-\Theta)$, and $\Phi-\Theta$ has the inverse transform $\check\Phi\,\varkappa(\cdot/\lambda)$. ∎

**The form.** For bounded $\rho,\sigma$ let
$$\mathfrak B(\rho,\sigma)=\int\sigma(\xi)\overline{\hat f(\xi)}(\rho f)^\wedge(\xi)d\xi=\int\rho f\;\overline{\bar\sigma(D)f}\,dx,\qquad|\mathfrak B(\rho,\sigma)|\le\sup|\rho|\sup|\sigma|\,\|f\mathbf 1_{\{\rho\ne0\}}\|\,\|\hat f\mathbf 1_{\{\sigma\ne0\}}\|.\tag{2.2}$$
We have $\mathfrak B_f(\rho,\sigma)=\mathfrak B_{f^\sharp}(\sigma,\rho)$. For bounded $\rho$ that vanish on $(-\frac{R_*}4,\infty)$ let
$$m_\rho(\zeta)=\sum_n(\rho f_n)^\wedge(\zeta)\,\overline{\hat f_n(\bar\zeta)},\qquad\zeta\in\mathbb C .$$

**Lemma 2 (the form is computed by the pieces).** *Let $|\rho|\le1$, $\rho=0$ on $(-\frac{R_*}2,\infty)$, and $\sigma=\sigma_1*\Phi$, $\Phi\in\mathcal N$, $|\sigma_1|\le1$. Then $\bigl|\mathfrak B(\rho,\sigma)-\int_{\mathbb R}\sigma\,m_\rho\,d\xi\bigr|\le Ce^{-M}$.*

*Proof.* $\int|m_\rho|\le\sum\|\rho f_n\|\|f_n\|\le1$, and $\int\sigma m_\rho=\sum_n\int\rho f_n\overline{\bar\sigma(D)f_n}$. Use Lemma 1 for $\bar\sigma$; the parts with $\sigma''$ contribute at most $2e^{-2M}$. In $\int\rho f\,\overline{\bar\sigma'(D)f}$ only values $f(y)$ with $|y-x|<\lambda\le\frac{R_*}4$, $x\le-\frac{R_*}2$ occur, so $f$ may be replaced by
$\sum f_n+\nu$ with $\|\nu\|\le e^{-M}$ (2. of $FH$). The terms with $\nu$ are at most $Ce^{-M}$, and $\int\rho f_n\overline{\bar\sigma'(D)f_{n'}}=0$ for $n\ne n'$, because the distance of $J_n$ and $J_{n'}$ is $\ge\lambda$. ∎

## 3. Growth in the complex domain

**Lemma 3.** *Let $|\rho|\le1$, $\rho=0$ on $(-\frac{R_*}4,\infty)$, $w>0$, and $\rho=0$ on all pieces that are longer than $w$. There is $\mu\ge0$ on $\mathbb R$ with $\int\mu\le1$ such that for all $y>0$, $\xi_0\in\mathbb R$*
$$|m_\rho(\zeta)|\le3e^{5\pi wy}P_{2y}\mu(\xi_0)\qquad\text{if }|\zeta-\xi_0|\le\tfrac y2 .$$

*Proof.* Let $\mu=\frac12\sum(|(\rho f_n)^\wedge|^2+|\hat f_n|^2)$, the sum over all $n$ with $\rho f_n\ne0$. Let $c$ be the centre of $J_n$, $g=\rho f_n$ or $g=f_n$, and $h(x)=g(x+c)$; so $h$ lives on $[-\frac w2,\frac w2]$, and $\hat g(\zeta)=e(-c\zeta)\hat h(\zeta)$. In the product $(\rho f_n)^\wedge(\zeta)\overline{\hat f_n(\bar\zeta)}$ the factors
$e(-c\zeta)$ and $\overline{e(-c\bar\zeta)}=e(c\zeta)$ cancel. Let $\zeta=\xi+i\eta$, $|\eta|\le\frac y2$. The function $\hat h(z)e(-\frac{wz}2)$ is in $H^2$ of the lower half-plane, so $|\hat h(t-iy)|^2\le e^{2\pi wy}P_y|\hat h|^2(t)$. The function $\hat h(z)e(\frac{wz}2)$ is in $H^2$ of the half-plane
$\operatorname{Im}z>-y$, so $|\hat h(\xi+i\eta)|^2\le e^{2\pi w(\eta+y)}P_{\eta+y}\bigl(|\hat h(\cdot-iy)|^2\bigr)(\xi)\le e^{2\pi w(\eta+2y)}P_{\eta+2y}|\hat h|^2(\xi)$. Here $\eta+2y\in[\frac32y,\frac52y]$, $P_{\eta+2y}\le\frac43P_{2y}$, and $P_{2y}(\xi-t)\le2P_{2y}(\xi_0-t)$ for $|\xi-\xi_0|\le\frac y2$. The same holds at $\bar\zeta$.
Multiply the square roots, use $2uv\le u^2+v^2$, and sum over $n$. ∎

## 4. Moving densities outwards

Let $I_c=[-(c+1)D_0,-cD_0)$, $c=0,1,2,\dots$, $x_c=-(c+1)D_0$, and $O_{c,i}=[x_c-4D_i,\,x_c-D_i]$, $i\ge0$. For $|x_c|\ge R_*$ let
$$\mathcal G_{c,i}=\{x\in O_{c,i}:\ \operatorname{dist}(x,J_n)\ge b\ \text{ for all }n\text{ with }|J_n|>w_i\}.$$

**Lemma 4.** *$|\mathcal G_{c,i}|\ge2D_i$.*

*Proof.* Let $\mathcal L$ be the set of all $n$ with $|J_n|>w_i$ and $\operatorname{dist}(J_n,O_{c,i})<b$, and $r=|x_c|+D_i-b$. Then $r\ge\max(\frac{R_*}4,D_i)$, and the $b$-neighbourhood of $O_{c,i}$ is contained in $[-4r,-r]$, since $|x_c|+4D_i+b\le4r$. So each $J_n$, $n\in\mathcal L$, meets $[-2r,-r]$ or $[-4r,-2r]$, and
$|J_n|>\frac{4\delta M}{D_i}\ge\frac{4\delta M}r$: it is counted in 3. of $FH$ for $r$ or for $2r$. Hence $\sum_{\mathcal L}|J_n|\le\frac{2\delta M}{D_0}$ and $\#\mathcal L\le\frac{2\delta M}{D_0w_i}=\frac{D_i}{2D_0}$. The points of $O_{c,i}$ that do not belong to $\mathcal G_{c,i}$ have the measure at most
$\sum_{\mathcal L}(|J_n|+2b)\le\frac{2\delta M}{D_0}+\frac{D_i}{2D_0}\cdot\frac{D_0}{32}\le\frac{D_i}{32}$. ∎

So long pieces are simply avoided. This is the only place where 3. is used.

**The densities $\beta^i$.** Let $\mathcal G=\mathcal G_{c,i}$ and let $g:(0,|\mathcal G|)\to\mathcal G$ be the increasing map with $|\mathcal G\cap(-\infty,g(t))|=t$. For $\omega\in(0,1)$ let $x_j^\omega=g\bigl((j-1+\omega)\frac{|\mathcal G|}k\bigr)$, $1\le j\le k$, and let $\ell_j^\omega$ be the Lagrange polynomials (degree $k-1$) of these nodes. We have
$|x^\omega_j-x^\omega_{j'}|\ge|j-j'|\frac{|\mathcal G|}k\ge|j-j'|\frac{2D_i}k$, and for $x\in I_c$, $|x-x_j^\omega|\le5D_i$; so
$$|\ell_j^\omega(x)|\le\frac{(5D_i)^{k-1}}{\prod_{j'\ne j}|j-j'|\,(2D_i/k)^{k-1}}\le\Bigl(\frac{5k}2\Bigr)^{k-1}\frac{2^{k-1}}{(k-1)!}\le e(5e)^{k-1},\qquad x\in I_c .\tag{4.1}$$
For measurable $\beta$, $|\beta|\le1$, $\beta=0$ on $(-R_*,\infty)$, let $\beta_c=\beta\mathbf 1_{I_c}$ and let $\beta_c^i$ be the function with
$$\int\beta_c^iH\,dx=\int_{I_c}\beta(x)\int_0^1\sum_{j=1}^k\ell_j^\omega(x)H(x_j^\omega)\,d\omega\,dx\quad(H\text{ bounded}),\qquad\beta^i=\sum_c\beta_c^i .$$

**Lemma 5.** (a) *$|\beta^i|\le\Lambda$; $\beta^i=0$ on $(-R_*-D_i,\infty)$; and $\beta^i=0$ at all points whose distance from a piece longer than $w_i$ is $<b$.* (b) *Let $D\ge D_i$ and let $H$ be analytic with $|H|\le G_c$ in the disc $|z-x_c|\le AD$. Then $\bigl|\int(\beta_c-\beta_c^i)H\,dx\bigr|\le2D_0e^{-2M}G_c$.*

*Proof.* (a) For fixed $j$ the point $x_j^\omega$, $\omega\in(0,1)$, has the density $\frac k{|\mathcal G|}\le\frac k{2D_i}$ on the $j$-th part of $\mathcal G$. So by (4.1) $|\beta_c^i|\le D_0\,e(5e)^{k-1}\frac k{2D_i}$. A point $x$ lies in $O_{c,i}$ for at most $\frac{3D_i}{D_0}+1\le\frac{4D_i}{D_0}$ indices $c$. So
$|\beta^i|\le2ek(5e)^{k-1}\le17^k$ for large $k$. The rest is clear from the definition of $\mathcal G_{c,i}$. (b) For $x\in I_c$ let $\Omega(z)=\prod_j(z-x_j^\omega)$. Then $H(x)-\sum_j\ell_j^\omega(x)H(x_j^\omega)=\frac{\Omega(x)}{2\pi i}\oint_{|z-x_c|=AD}\frac{H(z)dz}{\Omega(z)(z-x)}$, and $|\Omega(x)|\le(5D_i)^k$, $|\Omega(z)|\ge((A-4)D)^k$. So the
modulus is at most $2(\frac5{A-4})^kG_c\le2e^{-2M}G_c$. Integrate over $\omega$ and over $x\in I_c$. ∎

In the same way we define $\tau^i$ for functions $\tau$ of $\xi$, with the pieces $J'_n$ of $\Sigma$.

## 5. Telescoping

**Lemma 6 (one step).** *Let $\Phi,\Phi'\in\mathcal N$, $|\tau|\le1$, $\tau=0$ on $(-R_*,\infty)$. Let $D\ge D_0$, $w\ge0$, $wD\le8\delta M$, and let $\rho_1$ be a function with $|\rho_1|\le\Lambda$, $\rho_1=0$ on $(-R_*,\infty)$, such that $\rho_1*\Phi$ vanishes on all pieces $J_n$ that are longer than $w$. Let $\tau',\tau''\in\{\tau\}\cup\{\tau^i:D_i\le D\}$. Then*
$$\bigl|\mathfrak B(\rho_1*\Phi,\tau'*\Phi')-\mathfrak B(\rho_1*\Phi,\tau''*\Phi')\bigr|\le e^{-0.9M}.$$

*Proof.* Let $\rho=\rho_1*\Phi$; $|\rho|\le C\Lambda$, $\rho=0$ on $(-\frac{R_*}2,\infty)$. By Lemma 2, $\mathfrak B(\rho,\tau'*\Phi')=\int(\tau'*\Phi')m_\rho+O(\Lambda^2e^{-M})=\int\tau'H\,d\xi+O(\Lambda^2e^{-M})$ with the entire function $H(\zeta)=\int\Phi'(-t)\,m_\rho(\zeta-t)dt$ (integral over $|t|\le\frac b2$), and the same with $\tau''$. By Lemma 3 with
$y=2AD+2b\le2.1AD$ there is $\mu\ge0$, $\int\mu\le1$, with $|H(\zeta)|\le C\Lambda e^{5\pi\cdot2.1\,AwD}P_{2y}\mu(\xi_c)\le C\Lambda e^{M/30}P_{2y}\mu(\xi_c)=:G_c$ for $|\zeta-\xi_c|\le AD$, $\xi_c:=x_c$; here $5\pi\cdot2.1\cdot8A\delta M\le0.03M$. By Lemma 5(b) for $\tau$
$$\Bigl|\int(\tau'-\tau'')H\,d\xi\Bigr|\le\sum_c4D_0e^{-2M}G_c\le C\Lambda e^{M/30-2M}\int\sum_cD_0P_{2y}(\xi_c-t)\,\mu(t)\,dt\le C\Lambda e^{-1.9M},$$
since $D_0\le y$ gives $\sum_cD_0P_{2y}(\xi_c-t)\le C$. As $\Lambda^2\le e^{M/20}$, the claim follows. ∎

**Proposition 7.** *Let $\Phi,\Phi'\in\mathcal N$, and let $|\beta|,|\tau|\le1$, $\beta=\tau=0$ on $(-R_*,\infty)$.*
(a) *If $E,\Sigma\subset(-X,0)$ and $\log_2X\le e^{M/10}$, then $|\mathfrak B(\beta*\Phi,\tau*\Phi')|\le e^{-M/2}$.*
(b) *If $\tau=0$ outside of $[-R_*-4D_0,-R_*]$, or if $\beta=0$ outside of $[-R_*-4D_0,-R_*]$, then $|\mathfrak B(\beta*\Phi,\tau*\Phi')|\le e^{-M/6}$ (without the condition on $X$).*

*Proof.* Let $\mathfrak K(\rho_1,\sigma_1)=\mathfrak B(\rho_1*\Phi,\sigma_1*\Phi')$. We compare the terms of the sequence
$$\mathfrak K(\beta,\tau),\ \mathfrak K(\beta,\tau^0),\ \mathfrak K(\beta^0,\tau^0),\ \mathfrak K(\beta^0,\tau^1),\ \mathfrak K(\beta^1,\tau^1),\ \dots,\ \mathfrak K(\beta^{K-1},\tau^K),\ \mathfrak K(\beta^K,\tau^K).$$
*Any two neighbours differ by at most $e^{-0.9M}$.* First pair: Lemma 6 with $\rho_1=\beta$, $D=D_0$, $w=w_0$ (no piece is longer than $w_0$). Second pair: the same with the roles of $x$ and $\xi$ exchanged (that is, for $f^\sharp$), with $\tau^0$ fixed. The pair $\mathfrak K(\beta^i,\tau^i),\mathfrak K(\beta^i,\tau^{i+1})$: by Lemma 5(a) and
$\operatorname{supp}\Phi\subset[-\frac b2,\frac b2]$ the function $\beta^i*\Phi$ vanishes on all pieces longer than $w_i$; Lemma 6 applies with $D=D_{i+1}$, $w=w_i$, $w_iD_{i+1}=8\delta M$. The pair $\mathfrak K(\beta^i,\tau^{i+1}),\mathfrak K(\beta^{i+1},\tau^{i+1})$: exchange the roles; $\tau^{i+1}*\Phi'$ vanishes on all pieces $J'_n$ longer than $w_{i+1}$, and
$D=D_{i+1}$, $w=w_{i+1}$, $w_{i+1}D_{i+1}=4\delta M$. So
$$|\mathfrak K(\beta,\tau)|\le(2K+2)e^{-0.9M}+|\mathfrak K(\beta^K,\tau^K)| .\tag{5.1}$$
(a) Let $K\le e^{M/10}+1$ be such that $D_K\ge X$. Then $\beta^K*\Phi$ lives on $(-\infty,-X)$, where $\int|f|^2\le e^{-2M}$; by (2.2) $|\mathfrak K(\beta^K,\tau^K)|\le C\Lambda^2e^{-M}$. (b) By symmetry let $\tau$ have the short support. Then $\tau^K$ is a sum over cells with $-R_*-5D_0\le\xi_c\le-R_*$, so $\tau^K*\Phi'$ lives on
$Z_K=-R_*+[-10D_K,-\frac12D_K]$. A point belongs to $Z_K$ for at most $5$ values of $K$. So for $K_0=\lceil e^{M/2}\rceil$ there is $K\in\{1,\dots,K_0\}$ with $\int_{Z_K}|\hat f|^2\le\frac5{K_0}\le5e^{-M/2}$, and $|\mathfrak K(\beta^K,\tau^K)|\le C\Lambda^2e^{-M/4}\le Ce^{-M/5}$. Insert this in (5.1): $(2K_0+2)e^{-0.9M}\le e^{-M/3}$. ∎

*Remark.* The bound (5.1) contains the number $K$ of the scales only as a factor of $e^{-0.9M}$: the constant $\Lambda$ does not accumulate, because $\beta^i$ and $\beta^{i+1}$ are both compared with the *same* function $\beta$.

## 6. The far quadrant is clean: proof of Proposition F

Let $q_t(x)=b^{-1/2}q(\frac{x-t}b)$, so $\int q_t(x)^2dt=1$. For $p\ge R_*$ let $\beta=\mathbf 1_{(-\infty,-p]}$ and
$$a_p(x)=\int_{-\infty}^{-p}q_t(x)^2dt,\qquad G_p(\xi)=\int_{-\infty}^{-p}\sum_n|(q_tf_n)^\wedge(\xi)|^2dt\ge0,\qquad\int_{\mathbb R}G_p\,d\xi\le1 .$$
$0\le a_p\le1$, $a_p=1$ on $(-\infty,-p-\frac b2]$, $a_p=0$ on $[-p+\frac b2,\infty)$.

**Lemma 8.** *Define $\Phi_v$ by the formula of Section 2 for all $v\in\mathbb R$. Then $G_p(\xi)=\int_{\mathbb R}\hat q(v)\,m_{\beta*\Phi_v}(\xi+\frac vb)\,dv$.*

*Proof.* In $\sum_n\iint q_t(x)q_t(y)f_n(x)\overline{f_n(y)}e(\xi(y-x))dxdy$ insert $q_t(y)=b^{-1/2}\int\hat q(v)e(\frac{v(y-t)}b)dv$ and note $q_t(x)\,b^{-1/2}e(\frac{v(y-t)}b)=\Phi_v(x-t)e(\frac{v(y-x)}b)$. Then integrate over $t\le-p$. ∎

**Lemma 9.** *If $E,\Sigma\subset(-X,0)$ and $\log_2X\le e^{M/10}$, then $\int_{-\infty}^{-R_*-2D_0}G_p\,d\xi\le e^{-M/3}$ for all $p\ge R_*$.*

*Proof.* Let $V=\frac{b\lambda}8$ and $H_v=\varphi_b*m_{\beta*\Phi_v}$. Let $|v|\le V$, so $\Phi_v\in\mathcal N$. For every $\tau$ with $|\tau|\le1$, $\tau=0$ on $(-R_*,\infty)$, Lemma 2 and Proposition 7(a) give $|\int\tau H_v|=|\int(\tau*\varphi_b)m_{\beta*\Phi_v}|\le e^{-M/2}+Ce^{-M}$. Hence
$\int_{-\infty}^{-R_*}|H_v|\le2e^{-M/2}$. For $|v|>V$ we use only $\int|H_v|\le\int|m_{\beta*\Phi_v}|\le C$ and $\int_{|v|>V}|\hat q|\le Ce^{-cV^\gamma}\le e^{-2M}$. By Lemma 8 $(\varphi_b*G_p)(\xi)=\int\hat q(v)H_v(\xi+\frac vb)dv$, and $|\frac vb|\le\frac\lambda8\le D_0$ for $|v|\le V$. So
$\int_{-\infty}^{-R_*-D_0}\varphi_b*G_p\le C\,e^{-M/2}+Ce^{-2M}$. As $G_p\ge0$ and $\varphi_b$ is a probability density on $[-\frac b2,\frac b2]$, the integral of $G_p$ over $(-\infty,-R_*-2D_0)$ is not larger. ∎

**Lemma 10.** *Let $Y\subset Y'$ be intervals (bounded or not), $\operatorname{dist}(Y,\mathbb R\setminus Y')\ge2D_0$, $u_n=a_pf_n$, and let $\mathcal I$ be any set of indices. Then*
$$\int_Y\Bigl|\sum_{n\in\mathcal I}\hat u_n\Bigr|^2d\xi\le C\int_{Y'}G_p\,d\xi+Ce^{-2M}.$$

*Proof.* Let $Y''$ be the $D_0$-neighbourhood of $Y$. (i) *Cross terms.* Let $k_\lambda(\xi)=\lambda c_\varkappa|\hat\varkappa_1(\lambda\xi)|^2$, where $\varkappa_1(x)=\varkappa(2x)$ and $c_\varkappa$ is such that $\int k_\lambda=1$. Then $\check k_\lambda$ vanishes outside of $(-\lambda,\lambda)$, and $\int_{|t|\ge D_0/2}k_\lambda\le Ce^{-c(\lambda D_0)^\gamma}\le\frac14e^{-2M}$. Let $\phi=2\cdot\mathbf 1_{\widetilde Y}*k_\lambda$, $\widetilde Y$ the
$\frac{D_0}2$-neighbourhood of $Y$: $\phi\ge1$ on $Y$, $\phi\le2$, $\phi\le e^{-2M}$ outside of $Y''$. For $n\ne n'$, $\int\phi\,\hat u_n\overline{\hat u_{n'}}d\xi=0$, because the operator $\phi(D)$ has a kernel that vanishes for $|x-y|\ge\lambda$. So the left side is at most $\int\phi|\sum_{\mathcal I}\hat u_n|^2=\sum_{\mathcal I}\int\phi|\hat u_n|^2\le2\int_{Y''}\sum_n|\hat u_n|^2+e^{-2M}$.
(ii) *From $q_tf_n$ to $u_n$.* $\hat u_n=\int_{-\infty}^{-p}\hat q_t*(q_tf_n)^\wedge dt$, and for fixed $n$ only $t$ in an interval of length $b+|J_n|\le2b$ contribute. $|\hat q_t(\eta)|=b^{1/2}|\hat q(b\eta)|$ has the integral $b^{-1/2}\|\hat q\|_1$. By the Cauchy-Schwarz inequality
$|\hat u_n|^2\le2b\int_{-\infty}^{-p}b^{-1/2}\|\hat q\|_1\,\bigl(|\hat q_t|*|(q_tf_n)^\wedge|^2\bigr)dt$. Integrate over $Y''$ and sum over $n$: the mass of $|\hat q_t|$ outside of $[-D_0,D_0]$ is at most $b^{-1/2}e^{-2M}$, so $\int_{Y''}\sum_n|\hat u_n|^2\le C\int_{Y'}G_p+Ce^{-2M}\int G_p$. ∎

*Proof of Proposition F.* Let $T\le-7R_*$ and $T\notin\operatorname{int}J_n$ for all $n$. Let $p=R_*+D_0$ and $\mathcal I=\{n:J_n\subset(-\infty,T]\}$. Up to a function of norm $\le e^{-M}$ we have $f\mathbf 1_{(-\infty,T)}=\sum_{n\in\mathcal I}f_n=\sum_{n\in\mathcal I}a_pf_n$, since $a_p=1$ on $(-\infty,-p-\frac b2]\ni T$. Lemma 10 with $Y=(-\infty,-7R_*)$,
$Y'=(-\infty,-R_*-2D_0)$ and Lemma 9 give $\|P_{<S}(f\mathbf 1_{(-\infty,T)})\|\le Ce^{-M/6}+Ce^{-M}\le e^{-M/10}$ for every $S\le-7R_*$. Apply this to $f^\sharp$ and to $S\notin\operatorname{int}J'_n$: $\|P_{<T}(f^\sharp\mathbf 1_{(-\infty,S)})\|\le e^{-M/10}$ for all $T\le-7R_*$, and by (2.1) of [4B] this norm is
$\|\mathbf 1_{(-\infty,T)}P_{<S}f\|$. ∎

## 7. Proof of Theorem D

From [4B] we use (with the constants $c_0=2^{-16}$, $m_0$ there): the sets $\mathcal U(E)$, $\mathcal U(\Sigma)$ (points near which the set has density $>\frac1{100}$ at some scale; a point of the interior of a piece belongs to them); Lemma 6 (transfer); Proposition 7 (chunk step: if $T'<T$, $S'<S$, $T\notin\mathcal U(E)$, $S\notin\mathcal U(\Sigma)$,
$|E\cap(T',T)||\Sigma\cap(S',S)|\le c_0$, $m_0\le m\le M$, then $\mathcal S(T',S;m)$ and $\mathcal S(T,S';m)$ imply $\mathcal S(T,S;\frac m3)$); Proposition 8 (dense step: the same for a component of $\mathcal U(E)$ or of $\mathcal U(\Sigma)$ of length $\le\frac1{10}$ of its distance from $0$, if $m\ge6\cdot10^6ab$); Lemma 9 (cut points).
All of them hold for arbitrary measurable $E,\Sigma$.

Let $b_1'=\max(b_1,\frac1{1+a})$, $a_1'=\max(a_1,\frac1{1+b})$; so $(ab_1')^{1/2}\le1+(ab_1)^{1/2}$, and the same with $a_1'b$. We may assume $a,b>0$. The condition $M'\ge C_D(1+ab)$ guarantees that all levels $m$ below satisfy $m\ge m_0+6\cdot10^6ab$.

*Cut points.* Lemma 9 for $E$ with the starting point $-8R_*$ gives $T_*\in[-8R_*-200a,-8R_*]\subset[-9R_*,-8R_*]$, $T_*\notin\mathcal U(E)$; with the starting point $-A_0$ it gives $T_0\in[-A_0-200a,-A_0]$. In the same way we get $S_*$ and $S_0$ for $\Sigma$. These four points do not depend on the mesh of the partition. For every mesh $\alpha>0$ the lemma gives points
$T_*=T_0^\flat>T_1^\flat>\dots>T_N^\flat=-\infty$ with $N\le\frac{2a}\alpha+1$. The same construction between $T_0$ and $T_*$, stopped at $T_*$ (possible because $T_*\notin\mathcal U(E)$), gives points $T_0>\dots>T_{N_1}=T_*$ with $N_1\le\frac{2a_1}\alpha+2$. Each step is of type (A) ($E$ has measure $\le\alpha$ in it) or of type (B) (it is a component of $\mathcal U(E)$, and Proposition 8 applies). In the same way for $\Sigma$.

*Step 1 (far columns, inner rows).* Let $\alpha=(c_0a/b_1')^{1/2}$ and $\beta=(c_0b_1'/a)^{1/2}$, $\alpha\beta=c_0$. Let $T_i^\flat$, $0\le i\le N$, be the points between $T_*$ and $-\infty$ for the mesh $\alpha$, and $S_j$, $0\le j\le N'$, $S_{N'}=S_*$, those between $S_0$ and $S_*$ for the mesh $\beta$; $N+N'\le2^{10}(ab_1')^{1/2}+3$. We claim
$$\mathcal S\bigl(T_i^\flat,S_j;\ 3^{-(N-i)-(N'-j)}\tfrac M{10}\bigr),\qquad0\le i\le N,\ 0\le j\le N'.$$
For $i=N$ there is nothing to prove. For $j=N'$, $i<N$ this is Proposition F: $T_i^\flat,S_*\le-8R_*$, and these points are not in $\mathcal U(E)$, $\mathcal U(\Sigma)$. For $i<N$, $j<N'$ use induction on $(N-i)+(N'-j)$, exactly as in Section 6 of [4B]: Proposition 7 if both steps are of type (A), Proposition 8 otherwise. For $i=j=0$ we get $\mathcal S(T_*,S_0;M_1)$ with
$M_1=\frac M{10}3^{-N-N'}\ge M\exp(-C(1+(ab_1)^{1/2}))$. In the same way (inner columns, far rows) $\mathcal S(T_0,S_*;M_2)$ with $M_2\ge M\exp(-C(1+(a_1b)^{1/2}))$.

*Step 2 (the boundary of the inner square).* Let $S_*\le S\le S_0$, $S\notin\mathcal U(\Sigma)$. Then $\|P_{<S}(f\mathbf 1_{(-\infty,T_*)})\|\le\|P_{<S_0}(f\mathbf 1_{(-\infty,T_*)})\|\le e^{-M_1}$, and Lemma 6(a) of [4B] gives $\mathcal S(T_*,S;\frac{M_1}2)$. In the same way $\mathcal S(T,S_*;\frac{M_2}2)$ for all $T\in[T_*,T_0]\setminus\mathcal U(E)$.

*Step 3 (the inner square).* Let $\alpha=(c_0a_1'/b_1')^{1/2}$, $\beta=(c_0b_1'/a_1')^{1/2}$, and take the corresponding points $T_0>\dots>T_{N_1}=T_*$ and $S_0>\dots>S_{N_1'}=S_*$; $N_1+N_1'\le2^{10}(a_1'b_1')^{1/2}+4$. By Step 2 the statements $\mathcal S(T_{N_1},S_j;m)$ and $\mathcal S(T_i,S_{N_1'};m)$ hold for all $i,j$ with $m=\frac12\min(M_1,M_2)$. The same induction gives
$\mathcal S(T_0,S_0;\ \frac12\min(M_1,M_2)\,3^{-N_1-N_1'})$. Since $a_1b_1\le ab_1$, the level is at least $M\exp(-C_D(1+(ab_1)^{1/2}+(a_1b)^{1/2}))=M'$. ∎

## 8. Proofs of Theorem E and of Corollary G

*Theorem E.* We have $\|f\|\le1$ by 1. of $FH$. Suppose that $f\ne0$ and that for a sequence $M\to\infty$ there are $E,\Sigma,\lambda,R_*,X$ as in Theorem D with $(1+a)(1+b_1)+(1+a_1)(1+b)\le c_E\log^2M$. Then $a,b\le c_E\log^2M$ and $(ab_1)^{1/2}+(a_1b)^{1/2}\le2c_E^{1/2}\log M$. If $c_E$ is small, then for large $M$ we have
$C_D(1+(ab_1)^{1/2}+(a_1b)^{1/2})\le\frac12\log M$, so $M'\ge M^{1/2}\ge C_D(1+ab)$. Let $A_0=2000(a+b)+\log M$; $A_0\le D_0\le R_*$ for large $M$. Theorem D gives $T,S$ with $\mathcal S(T,S;M^{1/2})$ and $\log M\le|T|,|S|\le C\log^2M$. This is all that is used in the proof of Theorem B in [4B], Section 7 (with the decomposition
$f=g+h$ at the end of Section 6 there, which only needs $\mathcal S(T,S;M')$). The conclusion there is $f=0$, a contradiction. ∎

*Corollary G.* Suppose $f\ne0$; we may assume $\|f\|\le1$ (multiplication by a number in $(0,1)$ makes the integrals smaller). Let $0<\varepsilon\le\frac14$, $\lambda=M^{-\varepsilon}$, so $D_0=C_1M^{1+2\varepsilon}$, and $R_*=2^{M^{3\varepsilon}}$. For large $M$: $D_0\le R_*$; condition 2. of $FH$ holds, if the gaps are $\ge M^{-\varepsilon}$; for $r\ge\frac{R_*}8$ the interval
$[-2r,-r]$ is covered by two dyadic intervals with $i\ge M^{3\varepsilon}-4$, so $|E\cap[-2r,-r]|\le3KM^{-3\varepsilon}\le\frac\delta3\frac M{D_0}$, and 3. holds; $\log_2X\le M^K\le e^{M/10}$. Moreover $a,b\le K+K\sum_{i\le M^K+1}\frac1i\le4K^2\log M$ and $a_1,b_1\le K+K\sum_{i\le M^{3\varepsilon}+4}\frac1i\le K(3+4\varepsilon\log M)$. So the left side of the inequality in
Theorem E is at most $CK^3(\varepsilon\log^2M+\log M)$. If $\varepsilon=\varepsilon(K)$ is so small that $CK^3\varepsilon<\frac12c_E$, this contradicts Theorem E for large $M$. ∎

## 9. The case $R_*=D_0$: removal of all far pieces

> **Theorem H.** Let $M\ge M_0$ and let $FH(M,\lambda,R)$ hold with $R:=R_*=D_0=C_1M^{1+\varepsilon}/\lambda$. Let $a=a_{3R/2}$ (Section 6) and $F=(1-a(D))[(1-a)f]$. Then $\|F\|\le1$, $\|f-F\|\le2\|f\mathbf 1_{(-\infty,-R)}\|+\|\hat f\mathbf 1_{(-\infty,-R)}\|$, and
> $$\|F\mathbf 1_{\mathbb R_-\setminus E_0}\|\le e^{-M/20},\quad\|\hat F\mathbf 1_{\mathbb R_-\setminus\Sigma_0}\|\le e^{-M/20},\qquad E_0=E\cap(-2R,0),\ \Sigma_0=\Sigma\cap(-2R,0).$$

> **Theorem I.** Let $f\in L^2(\mathbb R)$, $\|f\|\le1$, $\varkappa_0\ge1$, and suppose that for a sequence $M\to\infty$ the hypothesis $FH(M,\lambda,R)$ holds with $R=C_1M^{1+\varepsilon}/\lambda\le M^{\varkappa_0}$ and $(1+|E\cap(-2R,0)|)(1+|\Sigma\cap(-2R,0)|)\le M/\log^5M$. Then $f=0$.

No condition on $X$, $|E|$, $|\Sigma|$ is needed here. In Theorem I the bound is $M/\log^5M$, that is question (a) up to logarithms, for sets without clusters whose far parts have the measure $\le c\lambda M^{-\varepsilon}$ in every dyadic interval.

*Proof of Theorem H.* *Step 1.* For $R\le p\le\frac32R$: $\int_{-8R}^{8R}G_p\le Ce^{-M/8}$. With $V$, $H_v$ as in the proof of Lemma 9, Lemma 2 and Proposition 7(b) (for all $\tau$ with $|\tau|\le1$, supported in $[-5R,-R]$) give $\int_{-5R}^{-R}|H_v|\le3e^{-M/6}$ for $|v|\le V$. By Lemma 3 ($w=w_0$, $\xi_0=0$, $y=2AR+2b$) $|H_v(\zeta)|\le\frac CRe^{M/30}$
for $|\zeta|\le AR$. Divide $[-5R,-R]$ into $2k$ equal parts; in every second part there is a point $\zeta_j$ with $|H_v(\zeta_j)|\le\frac k{2R}\int|H_v|$, and $|\zeta_j-\zeta_{j'}|\ge|j-j'|\frac{2R}k$. For $|\zeta|\le10R$ the Lagrange polynomials of these $k$ nodes are at most $e(15e)^{k-1}$ (as in (4.1)), and the error of the interpolation is at most
$2(\frac{15}{A-5})^k\frac CRe^{M/30}$ (as in Lemma 5(b)). So $|H_v(\zeta)|\le\frac{42^k}R\,3e^{-M/6}+\frac1Re^{-M}\le\frac1Re^{-M/8}$ for $|\zeta|\le10R$. As in Lemma 9, $\int_{-9R}^{9R}\varphi_b*G_p\le Ce^{-M/8}+Ce^{-2M}$, and $G_p\ge0$.

*Step 2.* Let $\eta=e^{-M/17}$. Lemma 10 with $Y=[-3R,3R]$, $Y'=[-8R,8R]$ gives $\|(a_pf)^\wedge\mathbf 1_{[-3R,3R]}\|\le\eta$, since $a_pf=\sum u_n$ up to $e^{-M}$. By symmetry $\|(a_p(D)f)\mathbf 1_{[-3R,3R]}\|\le\eta$. This holds for all $p\in[R,\frac32R]$.

*Step 3 (locality).* $a_p=\mathbf 1_{(-\infty,-p]}*\varphi_b$. By Lemma 1 the operator $a_p(D)$ has, up to an operator of norm $\le e^{-2M}$, a kernel that vanishes for $|x-y|\ge\lambda$; and the multiplication by $a_p(x)$ moves frequencies by at most $\lambda$, up to an operator of norm $\le e^{-2M}$. The same is true for $\omega=\mathbf 1_{[-5R/2,-R]}*\varphi_b$. Let $\tilde a=a_{5R/4}$ and
$\chi_*=(1-a)\omega$, which vanishes outside of $[-3R,-\frac R2]$. The frequencies in the support of $a(\xi)$ are $\le-\frac32R+\frac b2$, those in the support of $1-\tilde a(\xi)$ are $\ge-\frac54R-\frac b2$, and $\frac R4-b>2\lambda$. Hence
$$\|a(D)(\chi_*f)\|\le\|\chi_*\,\tilde a(D)f\|+\|a(D)\chi_*(1-\tilde a(D))f\|\le\eta+Ce^{-2M}.$$

*Step 4.* $\|a(D)[(1-a)f]\mathbf 1_{\mathbb R_-}\|\le4\eta$. Let $z=(1-a)(1-\omega)f$. Since $\omega=1$ on $[-\frac52R+\frac b2,-R-\frac b2]$ and $1-a=0$ on $(-\infty,-\frac32R-\frac b2]$, $z=0$ on $(-\infty,-R-\frac b2)$. We have $(1-a)f=\chi_*f+z$, so by Step 3 it is enough to estimate $a(D)z$ on $\mathbb R_-$. On $(-\infty,-\frac54R)$ it is at most $e^{-2M}$ by locality.
On $(-\frac54R,0)$ write $a(D)z=a(D)f-a(D)(af)-a(D)(\chi_*f)$: the first term is at most $\eta$ by Step 2, the second one at most $e^{-2M}$ by locality ($af=0$ on $(-\frac32R+\frac b2,\infty)$), the third one at most $\eta+Ce^{-2M}$.

*Step 5.* On $\mathbb R_-$, $F=(1-a)f-a(D)[(1-a)f]$, and $(1-a)f=0$ on $(-\infty,-2R]$; so $\|F\mathbf 1_{\mathbb R_-\setminus E_0}\|\le e^{-M}+4\eta$. $\hat F=(1-a(\xi))(\hat f-(af)^\wedge)$ vanishes on $(-\infty,-2R]$, and on $(-2R,0)$ we use Step 2. The estimate of $f-F=af+a(D)f-a(D)(af)$ is clear. ∎

*Proof of Theorem I.* As the proof of Theorem B in `constructor.md`, Section 8, with Theorem H in place of Theorem A and $M'=\frac M{20}$ (it uses Theorem 1 of `one-sided-distribution-3`, condition (T1), with $J=C\varkappa_0\log M$). ∎

*Remark.* Theorem A of `constructor.md` is contained in Theorem H: if all far pieces are short, then 3. of $FH$ is empty, and a larger $R$ can be reached by replacing $\lambda$ by the smaller number $C_1M^{1+\varepsilon}/R$.

## 10. What is decided and what is not

* **The model problem.** A critical chain is a pair of sets whose $i$-th dyadic parts have the measures about $K/i$ at the level $e^{-M}$, with an amplification of the hidden content by a constant factor at every stage. Corollary G: such chains do not exist if the gaps between the pieces are at least $M^{-\varepsilon(K)}$. The lengths of the pieces and their positions play no role.
  So the factor $\exp(C(ab)^{1/2})$ of [4B] is not sharp for sets that satisfy $FH$: in this class only $(ab_1)^{1/2}+(a_1b)^{1/2}$ counts, where $a_1,b_1$ are the measures of the inner parts.
* **Why the length of a piece is irrelevant.** The micro-local energy density $\mathfrak B(\rho,\sigma)$ with bumps $\rho,\sigma$ of width $b$ around $(-r,-s)$ is a slowly varying function of $(r,s)$. It is computed by the pieces of $E$ near $-r$ as an entire function of $s$, whose growth depends only on the longest of these pieces, and by the pieces of $\Sigma$ near $-s$ as an entire function of $r$. If there is a long piece near $-r$, one
  simply does not use the column $r$ for the interpolation. The bad columns have a small proportion at every scale, seen from every base point.
* **What the gaps are needed for.** The bump $\sigma$ must be so wide ($b\lambda\ge M^{1+\varepsilon}$) that different pieces of $E$ do not interact; and it must be so narrow that most bumps do not meet long pieces of $\Sigma$. Both is possible if the measure of the long pieces in a dyadic interval is $\le c\lambda M^{-\varepsilon}$.
* **Not decided [open].** All sets that violate $FH$: for every admissible $\lambda$ (it is the same for all scales) there is at least one $r\ge\frac{R_*}4$ at which 2. or 3. fails, for $E$ or for $\Sigma$. Either there are *clusters*, that is, small pieces with gaps $<\lambda$ whose hulls are long, or there are *heavy intervals* $[-2r,-r]$, in which pieces longer than $\delta M/r$ have the total length $>\delta M/D_0$. (A cluster with a short hull is harmless: use its hull as a piece.) For sets of this kind only the bound $\log^2M$ of [4B] is known.
  A lower bound $M^\theta$ for all sets, and questions (a)-(c), remain open. Also for sets that satisfy $FH$ a bound better than Theorem E needs an additional idea, if many dyadic intervals carry the measure $\ge\lambda M^{-\varepsilon}$; if they are few ($J$ of them), Theorem 1 of `one-sided-distribution-3` is available, but I have not combined the two results in general.

## 11. Claim ledger, points for an auditor

| claim | tag |
|---|---|
| Lemmas 1-6, 8-10, Propositions 7, F | [proved], Sections 2-6; tools: Fourier transform, Poisson integrals in $H^2$, Lagrange interpolation |
| Theorem D | [proved] from Proposition F and Lemmas 6, 9, Propositions 7, 8 of [4B] |
| Theorem E, Corollary G | [proved] from Theorem D and the end of the proof of Theorem B in [4B] |
| Theorem H | [proved], Section 9 (does not use [4B]) |
| Theorem I | [proved] from Theorem H and Theorem 1 of `one-sided-distribution-3` (audited: valid; uses N134) |
| Section 10 | discussion; "open" and "not combined" are statements about my knowledge |

No numerical test and no literature search was made. Theorems D, E and Corollary G use the corona theorem through [4B]; Theorem H does not.

Steps to attack hardest:
1. Lemma 2: cross terms between two pieces are killed by the *width of the bump in the other variable*, for all $s$ (also small ones), and noise at distance $\ge\lambda$ enters only through $\sigma''$.
2. Lemma 4: counting of long pieces from an arbitrary base cell; condition 3. of $FH$ is used for $r$ and $2r$ only.
3. Lemma 5(b) and Lemma 6: $\beta^i$ and $\beta^{i+1}$ have the same moments as $\beta$ up to the order $k-1$ in *each cell*; the sum over infinitely many cells (Poisson kernels).
4. Proposition 7: the order of the replacements; after each of them the function that is kept fixed must avoid the pieces that are long for the scale $D_{i+1}$.
5. Lemma 8 and Lemma 9: the modulated kernels $\Phi_v$, $|v|\le b\lambda/8$, are still in $\mathcal N$; positivity of $G_p$.
6. Theorem D, Step 1: Proposition F is used for all cut points $T_i^\flat$ at the same row $S_*$; a different mesh in each of the three regions.
7. Consistency: for the regularized Dirac comb (Section 10, item 6 of `constructor.md`) condition 3. fails for $r$ near the end of the comb, because there all pieces have the length about $M/r$.
