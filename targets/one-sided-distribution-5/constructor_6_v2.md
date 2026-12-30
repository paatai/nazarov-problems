Curated by Paata Ivanisvili

*(Version 2, 30 December 2026: `constructor_6.md`, md5 47acd51d8ba1cc2622c330e89f8eefa2, with the corrections F1, F5, F6 (a), (c), (d) of the hostile audit (`audit_hostile_67.md`). The audited version is kept unchanged.)*

# N130: critical dense chains on a lattice base do not exist (arbitrary clusters, all critical lags allowed)

Problem: N130, folder `targets/one-sided-distribution-5/`. Third constructor, 30 December 2026, sixth text. [C3] = `constructor_3.md` (audited: valid). Used from there: Theorem J, and the proof of Theorem K (which uses Theorem 1 of `one-sided-distribution-3`, hence N134). Everything else is proved here; the tools are Plancherel, the log-integral in a half-plane, Lagrange interpolation, Parseval on the circle.

**Status: Theorems S, T and Corollary U PROVED (Sections 2-9). State of the checks: `AUDIT.md`, Section 10.**
Not claimed: chains with many *full* cells (see 3. below) at some scales, sets that are not near a lattice, a power of M for all sets.

## 1. Claims

f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0), ||.|| = norm of L^2(R). A function F with ||F|| <= 1 *has the level m with (E,Sigma)* (E, Sigma in R_- measurable) if ||F 1_{R_- \ E}|| <= e^{-m} and ||F^ 1_{R_- \ Sigma}|| <= e^{-m}.
The *cell* of the integer nu >= 1 is C_nu = [-nu-1/2, -nu+1/2].

**Hypothesis LB(M, r_0, sigma, c) (lattice base, few full cells).** sigma >= 1, c in (0,1), r_0 >= M^3 and
1. f has the level M with (E,Sigma); E, Sigma in (-X,0), log_2 X <= e^{M/200};
2. |x| dist(x,Z) <= sigma M for all x in E and all x in Sigma with |x| >= r_0;
3. for every D = 2^i >= r_0 at most c D/M integers nu in [D/2,4D] satisfy |E cap C_nu| > c M/D, and the same for Sigma.

By 2. the part of E in a cell C_nu lies in an interval of length about 2 sigma M/nu. Inside of this interval E is arbitrary: any number of pieces, *all* critical lags (distances between delta M/|x| and sigma M/|x|) may occur, at all scales. A cell is called full if |E cap C_nu| > cM/D, that is, if a fixed proportion of this interval is occupied.
Condition 3. holds in particular if
  |E cap [-2D,-D]| <= c^2/8 and |Sigma cap [-2D,-D]| <= c^2/8 for all D >= r_0/4   (1.1)
(count the full cells), and also if no cell is full; in the second case |E cap [-2D,-D]| may be of the order cM.

> **Theorem S (all far parts can be deleted).** For every sigma >= 1 there are c = c(sigma) > 0, C = C(sigma), M_0 = M_0(sigma) such that the following holds. Let M >= M_0 and let LB(M,r_0,sigma,c) hold. Then there are a number R <= C r_0, sets E_0, Sigma_0 in (-2R,0) with |E_0| <= |E cap (-2R,0)| + 1, |Sigma_0| <= |Sigma cap (-2R,0)| + 1, and a function F which has the level M/20 with (E_0,Sigma_0) and satisfies
>   ||9F - f|| <= C ( ||f 1_{(-inf,-r_0)}|| + ||f^ 1_{(-inf,-r_0)}|| ).

> **Theorem T.** Let sigma >= 1, kappa >= 3, f in L^2(R), and suppose that for a sequence M -> infinity there are E, Sigma, r_0 with LB(M,r_0,sigma,c(sigma)), r_0 <= M^kappa and
>   (1+|E cap (-C r_0,0)|)(1+|Sigma cap (-C r_0,0)|) <= M/log^6 M, C = 2C(sigma).
> Then f = 0.

> **Corollary U (critical dense chains).** Let K, sigma >= 1 and f in L^2(R), ||f|| <= 1. Suppose that for a sequence M -> infinity f has the level M with sets E, Sigma in (-X,0), log_2 X <= e^{M/200}, such that
>   |x| dist(x,Z) <= sigma M for x in E or x in Sigma, |x| >= M^3,
>   |E cap [-2^{i+1},-2^i]| <= K/i, |Sigma cap [-2^{i+1},-2^i]| <= K/i (i >= 1), |E cap (-2,0)|, |Sigma cap (-2,0)| <= K.
> Then f = 0.

*Meaning.* The lower bound (1+A)(1+B) >= c log^2 M of [4B] would be sharp if there were critical dense chains: mass K/i in every dyadic block, a constant loss at every scale, for M scales. Corollary U says that they do not exist near a lattice, whatever the structure of the clusters is. In `constructor_2.md`, `constructor_3.md` critical lags had to be absent (at least at most scales); here they are allowed everywhere.
*Sharpness.* For f = (x^2 - (2 pi)^{-2} d^2/dx^2)^{-s} (sum of delta_n), s > 1/2, the content near (-n,-m) is (n^2+m^2)^{-s}, and near -n the function decays like e^{-2 pi n|x+n|}. So 1., 2. hold with sigma = 1, and *every* cell C_n contains about M/(pi n) of E, as long as n^{-2s} is much larger than e^{-M}. So condition 3. cannot be dropped, and a cell must be called full when it contains a small multiple of M/D, not less. [This paragraph is an illustration, not used.]

*Invariance.* By dilations, translations and modulations the pair (Z,Z) can be replaced by (alpha(Z+beta), alpha^{-1}(Z+gamma)). (A translation or a modulation moves the half-lines by a bounded amount; the interval between 0 and the new end point has to be added to E or to Sigma.)

*The idea.* Let a(nu,y) be the Fourier transform of f near -nu at the frequency -y. (1) For y >= Lambda nu it is a polynomial of low degree in nu, because the rows -y have hulls sigma M/y. (2) So for y >= C nu it is a combination of the functions a(x_j,.) with x_j much larger than nu. These have hulls sigma M/x_j much shorter than M/nu. So the part of a(nu,.) that comes from the points of E at a distance >= delta' M/nu from -nu vanishes for y >= C nu.
(3) But a function of y whose spectrum has a small measure, <= cM/nu, and which is e^{-M} for y >= C nu is e^{-cM} for *all* y >= 0. (4) So these points of E carry no negative frequencies at all, and they can be removed from f. What is left has no critical lags.

*The condition on X.* In 1. of LB and in Corollary U it says that the norms of f and f^ on (-infinity,-X) are at most e^{-M} <= (log_2 X)^{-200}. So as proved below the theorems do not cover functions with heavier tails along the sequence. The condition can be dropped: `audit_hostile_67.md`, Section 7.3 (hostile auditor; read by the integrator).

## 2. Conventions and parameters

$e(t)=e^{2\pi it}$; $C,C'>0$ are constants that depend only on $\sigma$; $M\ge M_0(\sigma)$ is large. $\delta$ is the absolute constant of [C3]. Let $\sigma\ge1$ and
$$\delta'=\tfrac{\delta}{20},\quad S_1=\delta'M,\quad k=\lceil\tfrac M{30}\rceil,\quad n=\lceil2M\rceil,\quad \Lambda=120\pi e^{91}\sigma,\quad C_3=\frac{14\Lambda\sigma}{\delta'},\quad c_*(\sigma)=\min\Bigl\{\frac1{440C_3},\frac1{20800\,\sigma^2}\Bigr\}.$$
$R_1$ is the least power of 2 with $R_1\ge\frac{3\sigma}{\delta'}$, so $R_1\le\frac{6\sigma}{\delta'}$. $D$ always denotes a power of 2.

*Letters with two meanings.* n is the number of factors in the cut-off below, and an index in a_n; q is an integer in Proposition 4 and a function in the proof of Lemma 6.

*The window.* $w\in C_c^\infty(\mathbb R)$, $0\le w\le1$, $w=1$ on $[-\frac18,\frac18]$, $\operatorname{supp}w\subset[-\frac14,\frac14]$, $|\hat w(t)|\le Ce^{-c|t|^{3/4}}$ (a function of the Gevrey class of order $\frac43$, as in [C3], Section 2).

*The cut-off for the lags.* $\varkappa_M=\mathbf 1_{[-\frac34,\frac34]}*\mathbf b*\dots*\mathbf b$ ($n$ factors), $\mathbf b=2n\,\mathbf 1_{[-\frac1{4n},\frac1{4n}]}$. So $0\le\varkappa_M\le1$, $\varkappa_M=1$ on $[-\frac12,\frac12]$, $\varkappa_M=0$ outside of $[-1,1]$, and
$$\hat\varkappa_M(t)=\frac{\sin(3\pi t/2)}{\pi t}\Bigl(\frac{\sin(\pi t/2n)}{\pi t/2n}\Bigr)^n,\qquad \int_{|t|\ge2n}|\hat\varkappa_M|\,dt\le\frac2{\pi n}\,\pi^{-n}\le e^{-2M},\qquad \int|\hat\varkappa_M|\,dt\le C\log M .$$
For $D$ let $\chi_D(u)=1-\varkappa_M(\frac{uD}{S_1})$: $\chi_D=0$ for $|u|\le\frac{S_1}{2D}$ and $\chi_D=1$ for $|u|\ge\frac{S_1}D$. For $F(y)=\int g(u)e(uy)du$, $g\in L^2$, let $X_DF(y)=\int\chi_D(u)g(u)e(uy)du$. So $\|X_DF\|\le\|F\|$, and $F-X_DF=F*\kappa_D$, $\kappa_D(y)=\frac{S_1}D\hat\varkappa_M(-\frac{yS_1}D)$. Hence for all $Y$
$$\|X_DF\|_{L^2(Y+\frac{2nD}{S_1},\infty)}\le C\log M\,\|F\|_{L^2(Y,\infty)}+e^{-2M}\|F\| .\tag{2.1}$$

*Columns.* For integers $\nu\ge1$ and $y\in\mathbb R$ let
$$a(\nu,y)=\int w(u)f(-\nu+u)e(uy)\,du,\qquad a_E(\nu,y)=\int w(u)(\mathbf 1_Ef)(-\nu+u)e(uy)\,du,\qquad a_n=a-a_E .$$
$a(\nu,y)$ is the Fourier transform of $f$ near $-\nu$ at the frequency $-y$. By Plancherel's theorem, for all sets $I$ of integers $\nu\ge1$,
$$\sum_{\nu\in I}\|a(\nu,\cdot)\|^2\le\int_{\bigcup_IC_\nu}|f|^2,\quad\text{the same for }a_E;\qquad\sum_{\nu\ge1}\|a_n(\nu,\cdot)\|^2\le e^{-2M}.\tag{2.2}$$
$a_E(\nu,\cdot)$ has its spectrum in $G_\nu=\{u:|u|\le\frac14,\ -\nu+u\in E\}$. If $\nu\ge2r_0$, then by 2. of LB
$$G_\nu\subset\Bigl[-\frac{1.05\,\sigma M}\nu,\frac{1.05\,\sigma M}\nu\Bigr]\subset[-\tfrac18,\tfrac18],\qquad|E\cap C_\nu|=|G_\nu| .\tag{2.3}$$

## 3. A function with a small spectrum that vanishes far out is small on the whole half-line

**Lemma 1.** *Let $G\subset\mathbb R$, $|G|=\mu<\infty$, $F(y)=\int_Gg(u)e(uy)du$ with $g\in L^2(G)$, $B=\|F\|$, $Y\ge0$, $\epsilon\le B$ with $\|F\|_{L^2(Y,\infty)}\le\epsilon$. Then $\|F\|_{L^2(-1,\infty)}\le3e^{20(Y+1)\mu}B^{1/10}\epsilon^{9/10}$.*

*Proof.* We may assume $\mu>0$. Let $\theta=\frac1{10}$, $\eta=\frac{\mu}{\pi\theta}$, and $W(z)=\int_0^\infty F(Y-s)e(sz)ds$ for $\operatorname{Im}z>0$. $W$ is in $H^2$ of the upper half-plane. On $\mathbb R$ we have $|W(t)|=|g(t)-N(t)|$, where $N(t)=\int_Y^\infty F(y)e(-ty)dy$, $\|N\|\le\epsilon$; so $|W|=|N|$ outside of $G$, and $\|W\|_{L^2(\mathbb R)}\le B$.
Let $P$ be the Poisson kernel for the height $\eta$; $P\le\frac1{\pi\eta}$. Then $\omega(u)=\int_GP(u-t)dt\le\frac\mu{\pi\eta}=\theta$. Since $W\in H^2$, $\log|W(u+i\eta)|^2\le\int P(u-t)\log|W(t)|^2dt$. With $A=\int_GP|W|^2$, $N_1=\int_{\mathbb R\setminus G}P|N|^2$ (functions of $u$) Jensen's inequality on the two sets gives
$$|W(u+i\eta)|^2\le\omega^{-\omega}(1-\omega)^{-(1-\omega)}A^\omega N_1^{1-\omega}\le2\bigl(A^\theta N_1^{1-\theta}+N_1\bigr)$$
(if $A\ge N_1$, then $A^\omega N_1^{1-\omega}\le A^\theta N_1^{1-\theta}$; otherwise it is $\le N_1$). By Hölder's inequality $\int|W(u+i\eta)|^2du\le2(B^{2\theta}\epsilon^{2-2\theta}+\epsilon^2)\le4B^{2\theta}\epsilon^{2-2\theta}$. By Plancherel's theorem the left side is
$\int_0^\infty|F(Y-s)|^2e^{-4\pi\eta s}ds\ge e^{-4\pi\eta(Y+1)}\int_{-1}^Y|F|^2$, and $2\pi\eta=20\mu$. So $\|F\|_{L^2(-1,Y)}\le2e^{20(Y+1)\mu}B^\theta\epsilon^{1-\theta}$. Add the part $(Y,\infty)$. ∎

## 4. For far rows the columns are polynomials in $\nu$

**Lemma 2.** *For $y\ge2r_0$ there is $h_y\in L^2(\mathbb R)$ with $h_y=0$ outside of $[-V_y,V_y]$, $V_y=\frac{2\sigma M}y$, such that*
$$a(\nu,y)=\int h_y(v)e(-\nu v)dv+\rho(\nu,y)\quad(\nu\ge1),\qquad\int_{2r_0}^\infty\|h_y\|^2dy\le C,\qquad\sum_{\nu\ge1}\int_{2r_0}^\infty|\rho(\nu,y)|^2dy\le Ce^{-2M}.$$

*Proof.* Inserting $f(x)=\int\hat f(\xi)e(x\xi)d\xi$ we get $a(\nu,y)=\int\hat f(\xi)\hat w(-y-\xi)e(-\nu\xi)d\xi$. We split this integral. *(i)* $\xi\in\Sigma$, $|\xi+y|\le M^2$. Then $|\xi|\ge y-M^2\ge\frac y2\ge r_0$; so $\xi=-\mu+v$ with an integer $\mu$ and $|v|\le\frac{\sigma M}{|\xi|}\le V_y$, and $e(-\nu\xi)=e(-\nu v)$, because $\nu\mu$ is an integer.
So this part is $\int h_ye(-\nu v)dv$ with $h_y(v)=\sum_\mu(\hat f\mathbf 1_\Sigma)(-\mu+v)\,\hat w(\mu-v-y)$, the sum over the $\mu$ with $|-\mu+v+y|\le M^2$, for $|v|\le V_y$.
By the Cauchy-Schwarz inequality and $\sum_\mu|\hat w(\mu-v-y)|\le C$ we have $\|h_y\|^2\le C\int|\hat f(\xi)|^2|\hat w(-y-\xi)|d\xi$, and the integral over $y$ is $\le C$.
*(ii)* $\xi\in\mathbb R_-\setminus\Sigma$, $|\xi+y|\le M^2$, and *(iii)* $|\xi+y|>M^2$. For $g\in L^1\cap L^2$ Parseval's formula on the circle gives $\sum_{\nu\in\mathbb Z}|\int g(\xi)e(-\nu\xi)d\xi|^2=\int_0^1|\sum_lg(\xi+l)|^2d\xi$. For $g=h\cdot W_y$ with $W_y(\xi)=\hat w(-y-\xi)$, possibly times a characteristic function, this is at most $\int|h|^2|W_y|d\xi\cdot\sup\sum_l|W_y(\xi+l)|$.
In (ii) $h=\hat f\mathbf 1_{\mathbb R_-\setminus\Sigma}$, so after the integration over $y$ we get $\le C\|h\|^2\le Ce^{-2M}$. In (iii) $|W_y|\le Ce^{-c|\xi+y|^{3/4}}$ with $|\xi+y|>M^2$, so we get $\le Ce^{-cM^{3/2}}\le e^{-2M}$. ∎

**Lemma 3.** *For $y\ge2r_0$ there is a polynomial $P_y$ of degree $<k$ such that $r(\nu,y)=a(\nu,y)-P_y(\nu)$ satisfies*
$$\sum_{\nu\ge1}\int_{\max(\Lambda\nu,2r_0)}^\infty|r(\nu,y)|^2dy\le Ce^{-2M}.$$

*Proof.* Let $P_y(t)=\sum_{p<k}\frac{(-2\pi it)^p}{p!}\int v^ph_y(v)dv$. If $1\le\nu\le\frac y\Lambda$, then $2\pi\nu V_y=\frac{4\pi\sigma M\nu}y=\frac M{30e^{91}}\cdot\frac{\Lambda\nu}y\le ke^{-91}\frac{\Lambda\nu}y$. So $|\int h_ye(-\nu v)dv-P_y(\nu)|\le\|h_y\|_{L^1}\sum_{p\ge k}\frac{(ke^{-91})^p}{p!}(\frac{\Lambda\nu}y)^p\le2e^{-90k}\|h_y\|_{L^1}$, since $\frac{k^k}{k!}\le e^k$.
As $\|h_y\|_{L^1}^2\le\frac{4\sigma M}y\|h_y\|^2$ and $90k\ge3M$, the sum of the squares over $\nu\le\frac y\Lambda$ is at most $\frac y\Lambda\cdot4e^{-6M}\frac{4\sigma M}y\|h_y\|^2\le e^{-5M}\|h_y\|^2$. Integrate over $y$ and add $\rho$. ∎

## 5. The long lags vanish at far rows

**Proposition 4.** *For $D\ge4r_0$ let $\mathcal J_D$ be the set of the integers in $[\frac D2,4D]$. Then $\sum_{D\ge4r_0}\sum_{\nu\in\mathcal J_D}\|X_Da(\nu,\cdot)\|^2_{L^2(C_3D,\infty)}\le e^{-1.8M}$.*

*Proof.* Let $X'=R_1D$, $q=\lfloor\frac{X'}k\rfloor$ and $x_j^t=X'+(j-1)q+t$ for $1\le j\le k$, $0\le t<q$. These are different integers in $[X',2X')$. For $\nu\in\mathcal J_D$ let $\ell_j^t(\nu)$ be the values at $\nu$ of the Lagrange polynomials of the nodes $x_1^t,\dots,x_k^t$. As $0<\nu\le4D\le X'$, $|\nu-x_i^t|\le2X'\le2.02\,kq$, so
$$\sum_j|\ell_j^t(\nu)|\le\sum_j\frac{(2.02k)^{k-1}}{(j-1)!(k-j)!}=\frac{(4.04k)^{k-1}}{(k-1)!}\le11^k .\tag{5.1}$$
Let $b_\nu=a(\nu,\cdot)-\frac1q\sum_t\sum_j\ell_j^t(\nu)a(x_j^t,\cdot)$. For $y\ge Y_2=2\Lambda X'$ all the points $\nu,x_j^t$ are $\le\frac y\Lambda$, and Lagrange interpolation is exact for $P_y$. So by Lemma 3 $b_\nu(y)=r(\nu,y)-\frac1q\sum_t\sum_j\ell_j^t(\nu)r(x_j^t,y)$ for $y\ge Y_2$. For functions $z_x\in L^2$, $x\in[X',2X')$, the Cauchy-Schwarz inequality and (5.1) give
$$\sum_{\nu\in\mathcal J_D}\Bigl\|\frac1q\sum_t\sum_j\ell_j^t(\nu)z_{x_j^t}\Bigr\|^2\le4D\cdot\frac{11^{2k}}q\sum_{x\in[X',2X')}\|z_x\|^2\le8k\,11^{2k}\sum_{x\in[X',2X')}\|z_x\|^2 ,\tag{5.2}$$
because $\frac Dq\le\frac{2kD}{X'}\le2k$. We apply (5.2) three times.

(a) With $z_x=r(x,\cdot)\mathbf 1_{[Y_2,\infty)}$: $\sum_D\sum_\nu\|b_\nu\|^2_{L^2(Y_2,\infty)}\le Ck11^{2k}e^{-2M}$. Every integer belongs to at most four of the sets $\mathcal J_D$ and to one of the intervals $[R_1D,2R_1D)$; so the sum over $D$ costs only a constant.
(b) With $z_x=a(x,\cdot)$: $\sum_D\sum_\nu\|b_\nu\|^2\le Ck11^{2k}$.
(c) $X_Da_E(x,\cdot)=0$ for $x\in[X',2X')$: by (2.3) its spectrum lies in $|u|\le\frac{1.05\sigma M}{R_1D}\le\frac{0.35\,\delta'M}D<\frac{S_1}{2D}$, where $\chi_D=0$. So $X_Da(x,\cdot)=X_Da_n(x,\cdot)$, and (5.2) with $z_x=X_Da_n(x,\cdot)$ and (2.2) give the bound $Ck11^{2k}e^{-2M}$.

Since $X_Da(\nu,\cdot)=X_Db_\nu+\frac1q\sum_t\sum_j\ell_j^t(\nu)X_Da(x_j^t,\cdot)$ and, by (2.1), $\|X_Db_\nu\|_{L^2(Y_3,\infty)}\le C\log M\|b_\nu\|_{L^2(Y_2,\infty)}+e^{-2M}\|b_\nu\|$ with $Y_3=Y_2+\frac{2nD}{S_1}\le(\frac{12\Lambda\sigma}{\delta'}+\frac5{\delta'})D\le C_3D$, the sum in the proposition is at most $CM\log^2M\,11^{2k}e^{-2M}$. And $11^{2k}\le e^{4.8k}\le e^{0.161M}$. ∎

*Remark.* The lattice is used through the coefficients $\ell_j^t(\nu)$, which do not depend on $y$ (and in the same way in Section 7). No property of $E$ is used here except that the cells have short hulls; $|E|$ does not occur.

## 6. Cells that are not full

For $D\ge4r_0$ let $\mathcal Q_D=\{\nu\in\mathcal J_D:|E\cap C_\nu|\le\frac{c_*M}D\}$ and $\mathcal H_D=\mathcal J_D\setminus\mathcal Q_D$ (the full cells), $c_*=c_*(\sigma)$.

**Proposition 5.** $\sum_{D\ge4r_0}\sum_{\nu\in\mathcal Q_D}\|X_Da_E(\nu,\cdot)\|^2_{L^2(-1,\infty)}\le e^{-1.5M}$.

*Proof.* Let $F=X_Da_E(\nu,\cdot)$, $\nu\in\mathcal Q_D$. Its spectrum lies in $G_\nu$, $\mu=|G_\nu|\le\frac{c_*M}D$. We use Lemma 1 with $Y=C_3D$: $20(Y+1)\mu\le21C_3c_*M\le\frac M{20}$. Let $B_\nu=\|F\|\le\|a_E(\nu,\cdot)\|$ and $\epsilon_\nu=\|F\|_{L^2(C_3D,\infty)}\le\|X_Da(\nu,\cdot)\|_{L^2(C_3D,\infty)}+\|a_n(\nu,\cdot)\|$.
By (2.2) and Proposition 4 $\sum_{D,\nu}B_\nu^2\le4$ and $\sum_{D,\nu}\epsilon_\nu^2\le2e^{-1.8M}+8e^{-2M}\le3e^{-1.8M}$. By Lemma 1 and Hölder's inequality the sum is at most
$9e^{M/10}\sum B_\nu^{1/5}\epsilon_\nu^{9/5}\le9e^{M/10}\bigl(\sum B_\nu^2\bigr)^{1/10}\bigl(\sum\epsilon_\nu^2\bigr)^{9/10}\le40\,e^{0.1M-1.62M}\le e^{-1.5M}$. ∎

So in the cells that are not full the points of $E$ with $|x+\nu|\ge\frac{S_1}D$ carry practically no negative frequencies.

## 7. Full cells

In a full cell the long lags cannot be cut off, but $f$ can be replaced by a function with short lags which has the same negative frequencies.

**Lemma 6 (sampling).** *Let $0<V<\frac18$, $\nu_0\in\mathbb Z$, $J=\mathbb Z\cap[\nu_0-\frac MV,\nu_0+\frac MV]$, $H\subset\mathbb Z$, $\#(H\cap J)\le\frac1{8V}$. There are numbers $T(\nu)$, $\nu\in J\setminus H$, with $\sum|T(\nu)|^2\le8V$, such that for every $h\in L^2(-V,V)$ the function $p(t)=\int h(v)e(-vt)dv$ satisfies $|p(\nu_0)-\sum_{\nu\in J\setminus H}T(\nu)p(\nu)|\le e^{-2M}(8V)^{1/2}\|h\|$.*

*Proof.* Let $g(t)=\bigl(\frac{\sin(2\pi V(t-\nu_0)/n)}{2\pi V(t-\nu_0)/n}\bigr)^n$. Its spectrum lies in $[-V,V]$, $g(\nu_0)=1$, $|g|\le1$, and $|g(t)|\le(\frac n{2\pi V|t-\nu_0|})^n\le e^{-n}$ for $|t-\nu_0|\ge\frac MV\ge\frac{en}{2\pi V}$. The function $q=pg$ has its spectrum in $[-2V,2V]$ and $4V<1$. By Parseval's formula on the circle
$\sum_{\nu\in\mathbb Z}|p(\nu)|^2=\|h\|^2$, and $|q(\nu)|^2\le4V\sum_{\nu'\in\mathbb Z}|q(\nu')|^2$ for all $\nu$. So $\sum_{H\cap J}|q|^2\le\frac12\sum_{\mathbb Z}|q|^2$, and
$$|p(\nu_0)|^2=|q(\nu_0)|^2\le4V\sum_{\mathbb Z}|q|^2\le8V\Bigl(\sum_{J\setminus H}|q|^2+\sum_{\mathbb Z\setminus J}|q|^2\Bigr)\le8V\Bigl(\sum_{J\setminus H}|p|^2+e^{-4M}\|h\|^2\Bigr).$$
Hence the functional $h\mapsto p(\nu_0)$ is bounded by $(8V)^{1/2}$ on the subspace of all $((p(\nu))_{\nu\in J\setminus H},e^{-2M}h)$ of $\ell^2(J\setminus H)\oplus L^2(-V,V)$. Extend it with the same norm to the whole space (Riesz). ∎

**Proposition 7.** *Let $D\ge2600\,\sigma r_0$ and $\#\mathcal H_D\le\frac{c_*D}M$. For $\nu\in\mathcal H_D$, $D\le\nu<2D$, let $T_\nu$ be the numbers of Lemma 6 for $\nu_0=\nu$, $V=\frac{2600\sigma^2M}D$, $H=\mathcal H_D$, and $L_\nu=\sum_{\nu'}T_\nu(\nu')\,(a_E-X_Da_E)(\nu',\cdot)$. Then:*
(a) *$L_\nu$ has its spectrum in $[-\frac{S_1}D,\frac{S_1}D]$, all $\nu'$ in this sum lie in $\mathcal Q_D$ and $|\nu'-\nu|\le\frac D{2600}$, and $\sum_\nu\|L_\nu\|^2\le\sum_{\nu'\in\mathcal Q_D}\|a_E(\nu',\cdot)\|^2$;*
(b) *if this holds for all $D\ge D_0\ge2600\sigma r_0$, then $\sum_{D\ge D_0}\sum_\nu\|a_E(\nu,\cdot)-L_\nu\|^2_{L^2(-1,\infty)}\le e^{-1.2M}$.*

*Proof.* Let $Y_4=\frac D{1300\sigma}\ge2r_0$; so $V=\frac{2\sigma M}{Y_4}=V_{Y_4}<\frac18$, $\frac MV=\frac D{2600\sigma^2}$, $J\subset\mathcal J_D$, and $\#\mathcal H_D\le\frac{c_*D}M\le\frac D{20800\sigma^2M}=\frac1{8V}$. So Lemma 6 applies. For functions $z_{\nu'}$, $\nu'\in\mathcal J_D$, we have $\sum_\nu\|\sum_{\nu'}T_\nu(\nu')z_{\nu'}\|^2\le\frac1{8V}\cdot8V\sum_{\nu'}\|z_{\nu'}\|^2$. This gives (a).
(b) For $y\ge Y_4$ the function $h_y$ of Lemma 2 lives on $[-V,V]$. By Lemmas 2 and 6
$$a(\nu,y)-\sum_{\nu'}T_\nu(\nu')a(\nu',y)=\rho(\nu,y)-\sum_{\nu'}T_\nu(\nu')\rho(\nu',y)+O\bigl(e^{-2M}(8V)^{1/2}\|h_y\|\bigr),$$
$$a_E(\nu,\cdot)-L_\nu=\Bigl[a(\nu,\cdot)-\sum_{\nu'}T_\nu(\nu')a(\nu',\cdot)\Bigr]-a_n(\nu,\cdot)+\sum_{\nu'}T_\nu(\nu')\bigl[a_n(\nu',\cdot)+X_Da_E(\nu',\cdot)\bigr].$$
We take the norms in $L^2(Y_4,\infty)$ and sum the squares over $\nu$ and $D$. The terms with $\rho$ and $a_n$ give $\le Ce^{-2M}$ (Lemma 2, (2.2)), the terms with $X_Da_E(\nu',\cdot)$, $\nu'\in\mathcal Q_D$, give $\le Ce^{-1.5M}$ (Proposition 5), and the $O$-term gives $\le Ce^{-4M}$ for each $D$ with $\mathcal H_D\ne\emptyset$; there are at most $\log_2X+3\le e^M$ such $D$.
So $\sum\epsilon_\nu^2\le e^{-1.45M}$ for $\epsilon_\nu=\|a_E(\nu,\cdot)-L_\nu\|_{L^2(Y_4,\infty)}$, and $\sum\|a_E(\nu,\cdot)-L_\nu\|^2\le16$ by (a) and (2.2). The spectrum of $a_E(\nu,\cdot)-L_\nu$ lies in $G_\nu\cup[-\frac{S_1}D,\frac{S_1}D]$, a set of the measure $\mu\le\frac{2.1\sigma M}D+\frac{2\delta'M}D\le\frac{2.2\sigma M}D$ by (2.3).
In Lemma 1 with $Y=Y_4$ we have $20(Y_4+1)\mu\le44\sigma M(\frac1{1300\sigma}+\frac1D)\le\frac M{20}$. As in Proposition 5 the sum in (b) is at most $9e^{M/10}\,16^{1/10}\,(e^{-1.45M})^{9/10}\le e^{-1.2M}$. ∎

## 8. Removal of the long lags

**Proposition 8.** *Let $\sigma\ge1$, let $f$ have the level $M\ge M_0(\sigma)$ with $(E,\Sigma)$, $E\subset(-X,0)$, $\log_2X\le e^{M/100}$, $r_0\ge M^3$, let 2. of LB hold, and let $D_0\ge2600\sigma r_0$ be a power of 2 such that $\#\mathcal H_D\le\frac{c_*(\sigma)D}M$ for all $D\ge D_0$. There are a function $f'$ and a set $E'\subset(-X-2,0)$ with*
(a) *$f'=f$ and $E'=E$ on $(-D_0+\frac12,0)$; if $\nu\ge D_0$, $D\le\nu<2D$, then $E'\cap C_\nu\subset[-\nu-\frac{S_1}D,-\nu+\frac{S_1}D]$, and $E'\cap C_\nu\subset E$ except for at most $\frac{c_*D}M$ of these $\nu$;*
(b) *$\|f'\|\le3$, $\|f'-f\|\le3\|f\mathbf 1_{(-\infty,-r_0)}\|$, $\|f'\mathbf 1_{\mathbb R_-\setminus E'}\|\le e^{-M}$, $\|(\hat f-\hat f')\mathbf 1_{\mathbb R_-}\|\le e^{-0.59M}$.*

*Proof.* Let $f'=f$ on $(-D_0+\frac12,\infty)$. For $D\ge D_0$, $D\le\nu<2D$, $|u|\le\frac12$ let
$$f'(-\nu+u)=\varkappa_M(\tfrac{uD}{S_1})(\mathbf 1_Ef)(-\nu+u)\ \ (\nu\in\mathcal Q_D),\qquad f'(-\nu+u)=\sum_{\nu'}T_\nu(\nu')\varkappa_M(\tfrac{uD}{S_1})(\mathbf 1_Ef)(-\nu'+u)\ \ (\nu\in\mathcal H_D).$$
In the second case $L_\nu(y)=\int f'(-\nu+u)e(uy)du$, because $w=1$ on the sets $G_{\nu'}$. Let $E'\cap C_\nu$ be $\{x\in E\cap C_\nu:|x+\nu|\le\frac{S_1}D\}$ in the first case, and the whole interval $[-\nu-\frac{S_1}D,-\nu+\frac{S_1}D]$ in the second case (then $E\cap C_\nu\ne\emptyset$, so $\nu\le X+1$). This gives (a), and $f'=0$ on $(-\infty,-D_0+\frac12)\setminus E'$.
By Proposition 7(a) $\|f'\|^2\le\|f\|^2+\sum\|L_\nu\|^2\le1+4$, and $\|f'-f\|\le\|f\mathbf 1_{(-\infty,-D_0+1)}\|+(\sum\|L_\nu\|^2)^{1/2}\le3\|f\mathbf 1_{(-\infty,-r_0)}\|$, since only cells with $\nu'\ge\frac{D_0}2>r_0+1$ occur in the $L_\nu$, and each of them for at most four $D$.

It remains to estimate $\hat f-\hat f'$. We have $f-f'=g_0+\sum_{\nu\ge D_0}g_\nu$, $\|g_0\|\le e^{-M}$ ($g_0$ is the part of $f$ outside of $E$), where $g_\nu$ lives on $[-\nu-\frac14,-\nu+\frac14]$ and $\hat g_\nu(-y)=e(-\nu y)\beta_\nu(y)$ with $\beta_\nu=X_Da_E(\nu,\cdot)$ or $\beta_\nu=a_E(\nu,\cdot)-L_\nu$.
Let $\epsilon_\nu=\|\beta_\nu\|_{L^2(-1,\infty)}$. By Propositions 5 and 7 $\sum\epsilon_\nu^2\le2e^{-1.2M}$, and $\sum\|g_\nu\|^2\le C$. Let $\vartheta\in C^\infty(\mathbb R)$, $0\le\vartheta\le1$, $\vartheta=1$ on $(-\infty,0]$, $\vartheta=0$ on $[1,\infty)$, $\vartheta'$ of the Gevrey class of order $\frac43$. Then $\|\hat g\mathbf 1_{\mathbb R_-}\|\le\|\vartheta(D_x)g\|$, where $\vartheta(D_x)$ is the Fourier multiplier. The kernel of $\vartheta^2(D_x)$ is at most $Ce^{-c|t|^{3/4}}$ for $|t|\ge\frac12$.
So for $\nu\ne\nu'$ the number $|\langle\vartheta(D_x)g_\nu,\vartheta(D_x)g_{\nu'}\rangle|$ is at most $\epsilon_\nu\epsilon_{\nu'}$ and at most $Ce^{-c|\nu-\nu'|^{3/4}}\|g_\nu\|\|g_{\nu'}\|$. We use the first bound for $|\nu-\nu'|\le M^2$ and the second one otherwise:
$$\Bigl\|\vartheta(D_x)\sum g_\nu\Bigr\|^2\le(2M^2+1)\sum\epsilon_\nu^2+Ce^{-cM^{3/2}}\sum\|g_\nu\|^2\le e^{-1.19M}.\qquad∎$$

## 9. Proofs of Theorems S, T and of Corollary U

*Proof of Theorem S.* Let $c(\sigma)=\frac12c_*(2\sigma)$; $c_*$ is nonincreasing. Let $M_0(\sigma)$ be so large that Proposition 8 can be used with $(\sigma,M)$ and with $(2\sigma,0.58M)$, and Theorem J with $\frac M3$. Let $D_0$ be the least power of 2 with $D_0\ge5200\sigma r_0$.
*Step 1.* Apply Proposition 8 to $f$, $(E,\Sigma)$, $\sigma$, $M$. By 3. of LB the condition on $\mathcal H_D$ holds. Let $f_1=\frac13f'$ and $M_1=0.58M$. Then $\|f_1\|\le1$, and $f_1$ has the level $M_1$ with $(E',\Sigma)$.
*Step 2.* Apply Proposition 8 to $f_1^\sharp=\overline{\hat f_1}$, $(\Sigma,E')$, $2\sigma$, $M_1$ and the same $r_0,D_0$. The hypotheses hold: $(f_1^\sharp)^\wedge=\overline{f_1}$; $\sigma M\le2\sigma M_1$; for $x\in E'\cap C_\nu$, $\nu\ge D_0$, we have $|x|\,|x+\nu|\le(\nu+1)\frac{2S_1}\nu\le\sigma M$; a cell with $|\Sigma\cap C_\nu|>c_*(2\sigma)\frac{M_1}D=1.16\,c(\sigma)\frac MD$ is one of the at most $c(\sigma)\frac DM\le c_*(2\sigma)\frac D{M_1}$ cells in 3. of LB.
We get $(f_1^\sharp)'$ and $\Sigma'$. Let $f_2$ be the function with $f_2^\sharp=\frac13(f_1^\sharp)'$. It has the norm $\le1$ and the level $0.58M_1\ge m:=\frac M3$ with $(E',\Sigma')$. By (b), used twice, $\|9f_2-f\|\le3\|(f_1^\sharp)'-f_1^\sharp\|+\|f'-f\|\le C(\|f\mathbf 1_{(-\infty,-r_0)}\|+\|\hat f\mathbf 1_{(-\infty,-r_0)}\|)$.
*Step 3.* Let $R=4D_0$. The hypothesis $NL(m,R)$ of [C3] holds for $f_2,E',\Sigma'$: let $x,y\in E'$, $x\le-\frac R2=-2D_0$, $x\in C_\nu$, $D\le\nu<2D$. If $y\in C_\nu$, then $|x-y|\le\frac{2S_1}D\le\frac{4\delta'M}\nu=\frac{\delta M}{5\nu}<\frac{\delta m}{|x|}$. If $y\notin C_\nu$, then $|y+\nu|\ge\frac12$ and $|x+\nu|\le\frac{S_1}D\le\frac14$, so $|x-y|\ge\frac14>\frac{m^3}{|x|}$, because $m=\frac M3$ and $|x|\ge2D_0\ge10400\,\sigma r_0\ge10^4M^3$. For $\Sigma'$ the same holds with $0.58\,S_1$ in place of $S_1$.
Moreover $R\ge m^2$ and $\log_2\frac{X+2}R\le e^{M/200}+1\le e^{m/50}$. Theorem J of [C3] gives $F$ with the level $\frac m6\ge\frac M{20}$ with $E_0=E'\cap(-2R,0)$, $\Sigma_0=\Sigma'\cap(-2R,0)$, and $\|F-f_2\|\le2\|f_2\mathbf 1_{(-\infty,-R)}\|+\|\hat f_2\mathbf 1_{(-\infty,-R)}\|$. With Step 2 the estimate for $\|9F-f\|$ follows.
$E_0\setminus E$ is contained in the full cells with $D_0\le\nu\le8D_0+1$; so it has a measure at most $4\cdot\frac{c_*D}M\cdot\frac{2S_1}D=8c_*\delta'\le1$, and the same for $\Sigma_0$. Finally $R\le41600\,\sigma r_0$. ∎

*Proof of Theorem T.* We may assume $\|f\|\le1$. For $M$ in the sequence let $F_M$ be the function of Theorem S. As $r_0\ge M^3\to\infty$, $F_M\to\frac19f$ in $L^2$. $F_M$ has the level $M'=\frac M{20}$ with sets $E_0,\Sigma_0\subset(-2R,0)$, $R\le Cr_0\le M'^{\kappa+1}$, and $(1+|E_0|)(1+|\Sigma_0|)\le4\frac M{\log^6M}\le\frac{M'}{\log^5M'}$ for large $M$.
This is all that the proof of Theorem K in [C3], Section 8 (that is, the proof of Theorem B in `constructor.md`, Section 8) uses. It gives $\frac19f=0$. ∎

*Proof of Corollary U.* Let $r_0=M^3$, $c=c(\sigma)$. For $D=2^i\ge r_0$ the cells $C_\nu$, $\nu\in[\frac D2,4D]$, lie in $[-8D,-\frac D4]$, where $|E|\le5\frac K{i-2}\le c^2$ for large $M$. So at most $\frac{cD}M$ of them satisfy $|E\cap C_\nu|>\frac{cM}D$; the same for $\Sigma$. So LB$(M,r_0,\sigma,c)$ holds.
Moreover $|E\cap(-2C(\sigma)r_0,0)|\le K+K\sum_{1\le i\le4\log_2M}\frac1i\le\log M$ for large $M$, and the same for $\Sigma$. By Theorem T $f=0$. ∎

## 10. Remarks

1. *What was used of the lattice.* Only $e(\nu\mu)=1$ in Lemma 2. It makes the coefficients in the interpolation (Proposition 4) and in the sampling (Lemma 6) independent of the row $y$. For $E,\Sigma$ near $\frac1q\mathbb Z$ one has to work in one residue class of $\nu$ modulo $q^2$; then everything should hold with constants that depend on $q$ [sketch, not worked out].

2. *What remains near a lattice.* By Theorem T a function $f\ne0$ whose sets lie near a lattice (hulls $\sigma M/|x|$), with small sets in $(-M^\kappa,0)$, must have blocks $[-4D,-\frac D2]$, $D\ge M^3$, with more than $\frac{cD}M$ full cells, hence with $|E|\ge c^2$ or $|\Sigma|\ge c^2$ there. It is not shown here how many such blocks are necessary.
[Heuristic: with precision relative to the content (as in `constructor_5.md`) in place of the fixed level $M$ the loss in a range of blocks without full cells should be $O(1)$, and then the number of blocks with full cells would have to be a power of $M$.]

3. *What remains for general sets.* The energy density of [C3] (autocorrelation of $f$ in a block of columns) is again a polynomial of low degree in the column variable for far rows, for every base. So the analogue of Proposition 4 holds for the *autocorrelation*: its lags $\ge\delta'M/|x|$ vanish at far rows.
But Lemma 1 cannot be used: the set of the lags is the union of the difference sets of all clusters in the block, and its measure need not be small. This is the exact place where the proof uses that the base is a lattice.

4. *Comparison.* The previous texts needed that critical lags are absent (`constructor_3.md`), or absent at all but about $(M/ab)^{1/4}$ scales (`constructor_5.md`). Theorem S needs no hypothesis on lags, but a lattice base.

## 11. Claim ledger, points for an auditor

| Claim | Status |
|---|---|
| Lemmas 1, 2, 3, 6, Propositions 4, 5, 7, 8 | [proved], Sections 3-8; elementary tools |
| Theorem S | [proved] from Proposition 8 (used twice) and Theorem J of `constructor_3.md` (audited: valid) |
| Theorem T, Corollary U | [proved] from Theorem S and the proof of Theorem K in `constructor_3.md` (Theorem 1 of `one-sided-distribution-3`, hence N134) |
| Remarks 1-3, the sharpness paragraph in Section 1 | not used; [sketch] or [heuristic] where marked |

Points to check first: (i) Proposition 4: the coefficients $\ell_j^t(\nu)$ do not depend on $y$, and the average over $t$ keeps the sum over the $4D$ columns under control, (5.2). (ii) Lemma 1: the exponent 9/10 and the factor $e^{20(Y+1)\mu}$; the bound holds for $y\ge-1$, not only for $y\ge Y$. (iii) Proposition 7: $Y_4=\frac D{1300\sigma}$ is so small that Lemma 1 can be used although the spectrum has the measure $2.2\sigma M/D$.
(iv) Section 8: the sum over infinitely many cells (almost orthogonality). (v) Section 9, Step 2: the constants for the second application ($M_1=0.58M$, $2\sigma$).

*Novelty.* I made no literature search for this text beyond the three searches of the first texts, so I claim no novelty.
