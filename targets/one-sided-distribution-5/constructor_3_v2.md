Curated by Paata Ivanisvili

*(Version 2, 30 December 2026: `constructor_3.md`, md5 d1f1f3e2239573e518b71c457d764ccc, with the corrections P1-P5 of the hostile audit (`audit_hostile_3.md`). The audited version is kept unchanged. State of the checks: `AUDIT.md`.)*

# N130: only critical lags matter (clusters at all other distances are harmless)

Problem: N130, folder `targets/one-sided-distribution-5/`. Third constructor, 30 December 2026, third text. It can be read without the first two texts `constructor.md`, `constructor_2.md` (only the short proof of Theorem K refers to Section 8 of the first one). The method is that of `constructor_2.md`; new are bumps whose width grows with the scale (Section 4) and the choice of the base points in a dyadic *block* (Sections 5, 6). Together they remove the hypothesis "no clusters".

**Status: Theorems J, K, L and Corollary M PROVED (Sections 2-8); not audited.** Theorem J uses no tool of the project. Theorem K uses Theorem 1 of `one-sided-distribution-3` (audited: valid; depends on N134). Theorem L and Corollary M use Theorem C of `targets/one-sided-distribution-4B/constructor_B.md` (audited: valid), called [4B].
Not claimed: questions (a), (b), (c) for sets with critical lags at arbitrarily large scales (Section 9). Section 10 lists corrections of wording to `constructor_2.md`.

## 1. Claims

f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0), ||.|| = norm of L^2(R), |S| = Lebesgue measure. delta := 10^{-6} e^{-800} (an absolute constant; its value is of no importance).

**Hypothesis NL(M,R) (no critical lags beyond R).** f in L^2(R), E, Sigma in R_- measurable, R >= M^2, and
1. ||f|| <= 1, int_{R_- \ E}|f|^2 <= e^{-2M}, int_{R_- \ Sigma}|f^|^2 <= e^{-2M};
2. if x, y in E and x <= -R/2, then |x-y| < delta M/|x| or |x-y| > M^3/|x|;
3. the same for Sigma;
4. E, Sigma in (-X,0) for some X with log_2(X/R) <= e^{M/50}.

A *critical lag* at the scale r is a distance between delta M/r and M^3/r. So 2. says: seen from a point -r, r >= R/2, the set E has no other point at a critical distance. (E and Sigma may be changed on null sets.) Everything else is allowed. E may have clusters of any kind, with gaps far below every power of 1/M; the clusters may contain infinitely many pieces; the arithmetic of the pieces is arbitrary; and
nothing is assumed about |E| and |Sigma|, which may be much larger than M. Nothing is assumed about E and Sigma in (-R/2,0). An interval J in E at the distance r from 0 that is longer than delta M/r contains critical lags; so all pieces of the far part are short.

> **Theorem J (all far parts can be deleted).** There is an absolute constant M_0 such that the following holds. Let M >= M_0, let NL(M,R) hold, let a be the smooth function (2.3) (a = 1 on (-infinity,-1.51R], a = 0 on [-1.49R,infinity), 0 <= a <= 1), and F = (1-a(D))[(1-a)f]. Then ||F|| <= 1,
>   ||f-F|| <= 2||f 1_{(-inf,-R)}|| + ||f^ 1_{(-inf,-R)}||,
> and with E_0 = E cap (-2R,0), Sigma_0 = Sigma cap (-2R,0)
>   ||F 1_{R_- \ E_0}|| <= e^{-M/6}, ||F^ 1_{R_- \ Sigma_0}|| <= e^{-M/6}.

> **Theorem K.** Let f in L^2(R), kappa >= 2, and suppose that for a sequence M -> infinity there are E, Sigma, R with NL(M,R), M^2 <= R <= M^kappa and (1+|E_0|)(1+|Sigma_0|) <= M/log^5 M. Then f = 0.

> **Theorem L.** There is an absolute constant c_L > 0 such that the following holds. Let f in L^2(R), and suppose that for a sequence M -> infinity there are E, Sigma, R with NL(M,R) and (1+|E_0|)(1+|Sigma_0|) <= c_L log^2 M. Then f = 0. (There is no upper bound for R.)

> **Corollary M (critical chains).** For every K >= 1 there is c(K) > 0 with the following property. Let f in L^2(R), f not 0, and suppose that for a sequence M -> infinity there are E, Sigma in (-X,0), log_2 X <= M^K, with 1. and
>   |E cap [-2^{i+1},-2^i]| <= K/i, |Sigma cap [-2^{i+1},-2^i]| <= K/i (i >= 1), |E cap (-2,0)|, |Sigma cap (-2,0)| <= K.
> Then for every sufficiently large M of the sequence one of the two sets has a critical lag at a scale r >= exp(M^{c(K)}).

*Improvement of the audit (A2 there; checked by the integrator).* With Theorem 1 of `one-sided-distribution-3` for J = 4 + 2M^t dyadic intervals in place of Theorem L one gets a critical lag at a scale r >= exp(M^t) for every t < 1/2, with no dependence on K. (For t < 1/2 both checks of that theorem are complete. With its full strength, which has the hostile audit only, every t < 1 is allowed.)

*Meaning.* Theorem K is question (a) up to logarithms for all sets without critical lags beyond a power of M that satisfy the mild condition 4. (Condition 4 is superfluous: `audit_hostile_3.md`, A1, and Theorem J+ in `blind_reconstruction_3.md`, two different proofs.) In `constructor_2.md` (Theorem I there) gaps below a fixed lambda >= M^{1+eps-kappa} had to be absent. Now only the gaps in the window [delta M/r, M^3/r], which moves with the scale r, are forbidden.
So a function with |E||Sigma| much smaller than M must have critical lags at arbitrarily large scales. In a critical chain of [4B] they must occur at scales r with log log r >= t log M, for every t < 1/2 (see the improvement above).

## 2. Conventions

$e(t)=e^{2\pi it}$; $\check g(t)=\int g(\xi)e(t\xi)d\xi$; $P_y(t)=\frac1\pi\frac y{y^2+t^2}$, $P_yg=P_y*g$. $C,c>0$ denote absolute constants, which may change from line to line; $M\ge M_0$ is large.

**Smooth functions.** A function $g\in C_c^\infty(\mathbb R)$ with $|g^{(j)}|\le K^{j+1}(j!)^{4/3}$ ($j\ge0$) satisfies $|\hat g(u)|+|\hat g'(u)|\le Ce^{-c|u|^{3/4}}$. Fix such functions $q,\varkappa$, even and with values in $[0,\infty)$: $\operatorname{supp}q\subset[-\frac12,\frac12]$, $\int q^2=1$; $\varkappa=1$ on $[-\frac12,\frac12]$, $\operatorname{supp}\varkappa\subset(-1,1)$, $\varkappa\le1$.

**Parameters.** $A=100e^{800}$, $\delta=10^{-4}A^{-1}$, $k=\lfloor M/120\rfloor$, $\Lambda=17^k$; $R\ge M^2$; for $i=0,1,2,\dots$
$$D_i=2^iR,\qquad b_i=\frac{D_i}M,\qquad g_i=\frac{M^3}{8D_i},\qquad w_i=\frac{2\delta M}{D_i},\qquad X_i=[-2.1D_i,-0.9D_i],\qquad Y_i=[-5D_i,-\tfrac12D_i].$$
$b_i$ is the width of the bumps, $g_i$ the smallest gap between two clusters and $w_i$ the size of a cluster at the scale $D_i$. For $M\ge M_0$
$$\Lambda^2\le e^{M/20},\quad\Bigl(\frac{102}A\Bigr)^k\le e^{-3M},\quad b_ig_i=\frac{M^2}8,\quad b_ig_{i+1}=\frac{M^2}{16},\quad4w_i<g_i\le\frac{D_i}{100},\quad w_i\le b_i,\quad b_iD_i\ge M^3 .\tag{2.1}$$

**Kernels.** $\varphi_i(x)=\frac1{b_i}q(\frac x{b_i})^2$ and $\Phi_{i,v}(x)=\frac1{b_i}q(\frac x{b_i})e(\frac{vx}{b_i})$ for $|v|\le V:=\frac{M^2}{128}$. Let $\mathcal N_i$ be the set of these functions. They vanish outside of $[-\frac{b_i}2,\frac{b_i}2]$, and their $L^1$ norms are $\le C$.

**Lemma 1 (locality).** *Let $\Phi\in\mathcal N_j$, $g\ge\frac{M^2}{16b_j}$ and $\sigma=\sigma_1*\Phi$, $|\sigma_1|\le1$. Then $\sigma=\sigma'+\sigma''$ with $|\sigma'|\le C$, $|\sigma''|\le e^{-2M}$, and the operator $\sigma'(D)$ has a kernel that vanishes for $|x-y|\ge g$: $\langle\sigma'(D)u,h\rangle=0$ if the supports of $u,h$ have a distance $\ge g$.*

*Proof.* Let $b=b_j$, let $\Theta$ be the function with $\check\Theta(t)=\check\Phi(t)(1-\varkappa(\frac tg))$, and $\sigma''=\sigma_1*\Theta$. On the support of $\check\Theta$ we have $|t|\ge\frac g2$, so $b|t|\ge\frac{M^2}{32}\ge4V$. For $\Phi=\Phi_{j,v}$, $\check\Phi(t)=\hat q(-bt-v)$ with $|bt+v|\ge\frac34b|t|$; for $\Phi=\varphi_j$ the same with $\widehat{q^2}$ and $v=0$.
So $|\check\Theta(t)|\le Ce^{-c(b|t|)^{3/4}}$, $|\check\Theta'(t)|\le C(b+\frac1g)e^{-c(b|t|)^{3/4}}$, and by the Cauchy-Schwarz inequality and Plancherel's theorem $\|\Theta\|_1\le(\frac\pi g)^{1/2}\bigl(\int(1+g^2\xi^2)|\Theta|^2d\xi\bigr)^{1/2}\le(\frac\pi g)^{1/2}\bigl(\int|\check\Theta|^2+g^2|\check\Theta'|^2dt\bigr)^{1/2}\le C(1+bg)e^{-c(bg)^{3/4}}\le e^{-2M}$,
since $bg\ge\frac{M^2}{16}$. $\sigma'=\sigma_1*(\Phi-\Theta)$, and the inverse transform of $\Phi-\Theta$ is $\check\Phi\,\varkappa(\cdot/g)$. ∎

**The form.** For bounded $\rho,\sigma$ let
$$\mathfrak B(\rho,\sigma)=\int\sigma\,\overline{\hat f}\,(\rho f)^\wedge d\xi=\int\rho f\;\overline{\bar\sigma(D)f}\,dx,\qquad|\mathfrak B(\rho,\sigma)|\le\sup|\rho|\sup|\sigma|\,\|f\mathbf 1_{\{\rho\ne0\}}\|\,\|\hat f\mathbf 1_{\{\sigma\ne0\}}\|.\tag{2.2}$$
*Symmetry.* Let $f^\sharp=\overline{\hat f}$; then $(f^\sharp)^\wedge=\overline f$, $\mathfrak B_f(\rho,\sigma)=\mathfrak B_{f^\sharp}(\sigma,\rho)$, and $NL(M,R)$ is invariant under $(f,E,\Sigma)\mapsto(f^\sharp,\Sigma,E)$.

**Cut-offs.** For $p\in[R,\frac32R]$ let $a_p=\mathbf 1_{(-\infty,-p]}*\varphi_0$, and
$$a=a_{3R/2}.\tag{2.3}$$
So $0\le a_p\le1$, $a_p=1$ on $(-\infty,-p-\frac{b_0}2]$, $a_p=0$ on $[-p+\frac{b_0}2,\infty)$, where $b_0=\frac RM$. With $q_t^{(i)}(x)=b_i^{-1/2}q(\frac{x-t}{b_i})$ we have $\int q_t^{(i)}(x)^2dt=1$ and $a_p(x)=\int_{-\infty}^{-p}q^{(0)}_t(x)^2dt$.

## 3. Clusters, and the form computed by the clusters

Let $i\ge0$. If $x\in E\cap Y_i$ and $y\in E$, then $\frac{D_i}2\le|x|\le5D_i$, so $\frac{\delta M}{|x|}\le w_i$ and $\frac{M^3}{|x|}\ge\frac{M^3}{5D_i}>g_i$. By 2. of $NL$
$$|x-y|<w_i\quad\text{or}\quad|x-y|>g_i\qquad(x\in E\cap Y_i,\ y\in E).\tag{3.1}$$
Since $2w_i<g_i$, the relation $|x-x'|<w_i$ is an equivalence relation on $E\cap Y_i$. Let $Q_1,Q_2,\dots$ be its classes (*clusters of the scale $i$*), $\widehat Q_m=\{y\in E:\operatorname{dist}(y,Q_m)<w_i\}$, $f_m=f\mathbf 1_{Q_m}$ and $f_m^\sharp=f\mathbf 1_{\widehat Q_m}$ (not to be confused with $f^\sharp=\overline{\hat f}$). By (3.1):

* (3.a) if $x\in Q_m$, $y\in E$ and $|x-y|\le g_i$, then $y\in\widehat Q_m$; and $\widehat Q_m\cap Y_i=Q_m$;
* (3.b) $\widehat Q_m$ lies in an interval of length $3w_i$;
* (3.c) for $m\ne m'$, $Q_m$ and $Q_{m'}$ have a distance $\ge g_i$, and $\widehat Q_m\cap\widehat Q_{m'}=\emptyset$ (a common point $y$ would give $x\in Q_m$, $x'\in Q_{m'}$ with $|x-x'|<2w_i<g_i$, hence $|x-x'|<w_i$).

So there are only finitely many clusters of the scale $i$. A cluster may be any measurable set of diameter $\le w_i$. For bounded $\rho$ with $\operatorname{supp}\rho\subset Y_i$ let
$$m_\rho(\zeta)=\sum_m(\rho f_m)^\wedge(\zeta)\,\overline{(f_m^\sharp)^\wedge(\bar\zeta)},\qquad\zeta\in\mathbb C .$$

**Lemma 2.** *Let $|\rho|\le1$, $\operatorname{supp}\rho\subset Y_i$, $\sigma=\sigma_1*\Phi$ with $|\sigma_1|\le1$ and $\Phi\in\mathcal N_j$, $j\ge i-1$, $j\ge0$. Then $\bigl|\mathfrak B(\rho,\sigma)-\int_{\mathbb R}\sigma\,m_\rho\,d\xi\bigr|\le Ce^{-M}$.*

*Proof.* By (2.1) $b_jg_i\ge\frac{M^2}{16}$, so Lemma 1 applies to $\bar\sigma$ with $g=g_i$ (note $\overline{\Phi_{j,v}}=\Phi_{j,-v}$). Replacing $\bar\sigma$ by $\bar\sigma'$ in $\mathfrak B(\rho,\sigma)$ costs at most $e^{-2M}$. In $\int\rho f\,\overline{\bar\sigma'(D)f}\,dx$ only values $f(x)$, $f(y)$ with $x\in\operatorname{supp}\rho$, $|x-y|<g_i$ occur; so
$x,y<0$, because $g_i<\frac{D_i}2$. Here $f$ may be replaced by $f\mathbf 1_E$ in both places; this costs at most $Ce^{-M}$ by 1. of $NL$. Now $\rho f\mathbf 1_E=\sum_m\rho f_m$, and by (3.a) $\int\rho f_m\overline{\bar\sigma'(D)(f\mathbf 1_E)}=\int\rho f_m\overline{\bar\sigma'(D)f_m^\sharp}$. Finally we go back from $\bar\sigma'$ to $\bar\sigma$; the error is at most
$e^{-2M}\sum_m\|f_m\|\|f_m^\sharp\|\le e^{-2M}$, and $\int\rho f_m\overline{\bar\sigma(D)f_m^\sharp}=\int\sigma(\rho f_m)^\wedge\overline{(f_m^\sharp)^\wedge}d\xi$. ∎

**Lemma 3 (growth).** *Let $|\rho|\le1$, $\operatorname{supp}\rho\subset Y_i$. There is $\mu\ge0$ on $\mathbb R$ with $\int\mu\le1$ such that for all $y>0$, $\xi_0\in\mathbb R$: $|m_\rho(\zeta)|\le3e^{15\pi w_iy}P_{2y}\mu(\xi_0)$ if $|\zeta-\xi_0|\le\frac y2$. In particular $|m_\rho(\zeta)|\le\frac1y\,e^{15\pi w_iy}$ there.*

*Proof.* Let $w=3w_i$ and $\mu=\frac12\sum_m(|(\rho f_m)^\wedge|^2+|(f_m^\sharp)^\wedge|^2)$. Let $c$ be the centre of an interval of length $w$ that contains $\widehat Q_m$, $u=\rho f_m$ or $u=f_m^\sharp$, and $h(x)=u(x+c)$; so $h$ lives on $[-\frac w2,\frac w2]$ and $\hat u(\zeta)=e(-c\zeta)\hat h(\zeta)$. In the product
$(\rho f_m)^\wedge(\zeta)\overline{(f_m^\sharp)^\wedge(\bar\zeta)}$ the factors $e(-c\zeta)$ and $\overline{e(-c\bar\zeta)}=e(c\zeta)$ cancel. Let $\zeta=\xi+i\eta$, $|\eta|\le\frac y2$. The function $\hat h(z)e(-\frac{wz}2)$ is in $H^2$ of the lower half-plane, so $|\hat h(t-iy)|^2\le e^{2\pi wy}P_y|\hat h|^2(t)$. The function $\hat h(z)e(\frac{wz}2)$ is in $H^2$ of
$\{\operatorname{Im}z>-y\}$, so $|\hat h(\xi+i\eta)|^2\le e^{2\pi w(\eta+y)}P_{\eta+y}(|\hat h(\cdot-iy)|^2)(\xi)\le e^{2\pi w(\eta+2y)}P_{\eta+2y}|\hat h|^2(\xi)$. Here $\eta+2y\in[\frac32y,\frac52y]$, $P_{\eta+2y}\le\frac43P_{2y}$ and $P_{2y}(\xi-t)\le2P_{2y}(\xi_0-t)$. The same holds at $\bar\zeta$. Multiply the square roots, use
$2uv\le u^2+v^2$ and sum over $m$. The last claim follows from $P_{2y}\le\frac1{2\pi y}$. ∎

## 4. Densities at the distance $D_i$ with bumps of the width $b_i$

Let $\mathcal P_k$ be the space of the polynomials of degree $<k$, and $\mathcal T_iP=\varphi_i*P$. Let $h(z)=\int q(x)^2e^{zx}dx$; it is even and entire, $h(0)=1$, and $|h(z)-1|\le\cosh\frac{|z|}2-1\le\frac12$ for $|z|\le\frac32$. So $\frac1{h(z)}=\sum_{l\ge0}\nu_lz^l$ with $|\nu_l|\le2(\frac23)^l$. On $\mathcal P_k$ we have $\mathcal T_i=h(b_i\frac d{dx})$; hence $\mathcal T_i$ is invertible,
$\mathcal T_i^{-1}P=\sum_{l<k}\nu_lb_i^lP^{(l)}$, and by Cauchy's estimates and $l!\le k^l$, $b_ik\le\frac{D_i}{120}$,
$$|\mathcal T_i^{-1}P(x)|\le2\sum_{l<k}\Bigl(\frac{2b_ik}{3D_i}\Bigr)^l\max_{|z-x|\le D_i}|P(z)|\le3\max_{|z-x|\le D_i}|P(z)| .\tag{4.1}$$

Fix a *base block* $X_n$, $n\ge0$, a kernel $\Phi_*\in\mathcal N_n$ and a measurable function $\beta$, $|\beta|\le1$, $\beta=0$ outside of $X_n$. For $H$ analytic near the relevant points put $\mathcal SH(t)=\int\Phi_*(y)H(t+y)dy$; so $\int(\beta*\Phi_*)H\,dx=\int\beta\,\mathcal SH\,dt$.
For $i\ge n$ and $\omega\in(0,1)$ let $x_j^\omega=-4D_i+(j-1+\omega)\frac{2D_i}k\in[-4D_i,-2D_i]$, $1\le j\le k$, let $\ell_j^\omega\in\mathcal P_k$ be the Lagrange polynomials of these nodes, $c_j^\omega=\int_{X_n}\beta\,\mathcal S\mathcal T_i^{-1}\ell_j^\omega\,dt$, and let $\beta^i$ be the function with
$$\int\beta^iH\,dx=\int_0^1\sum_{j=1}^kc_j^\omega\,H(x_j^\omega)\,d\omega\qquad(H\text{ bounded}).$$

**Lemma 4.** (a) *$\beta^i=0$ outside of $[-4D_i,-2D_i]$, $|\beta^i|\le\Lambda$ and $\sum_j|c_j^\omega|\le\Lambda D_n$.* (b) *Let $D\ge D_i$ and let $H$ be analytic with $|H|\le G$ in the disc $|z+D_n|\le AD$. Then $\bigl|\int(\beta*\Phi_*)H\,dx-\int(\beta^i*\varphi_i)H\,dx\bigr|\le D_ne^{-2M}G$.*

*Proof.* (a) Let $t\in X_n$ and $|z-t|\le D_i+\frac{b_n}2$. As $|t-x_{j'}^\omega|\le4D_i$, we have $|z-x_{j'}^\omega|\le5.01D_i$, so
$$|\ell_j^\omega(z)|\le\frac{(5.01D_i)^{k-1}}{(j-1)!(k-j)!\,(2D_i/k)^{k-1}}\le\frac{(5.01k)^{k-1}}{(k-1)!}\le(5.01e)^k .$$
By (4.1) $|\mathcal S\mathcal T_i^{-1}\ell_j^\omega|\le C(5.01e)^k$ on $X_n$, and $|c_j^\omega|\le CD_n(5.01e)^k$. For fixed $j$ the point $x_j^\omega$ has the density $\frac k{2D_i}$ on its interval, and these intervals are disjoint. So $|\beta^i|\le CD_n(5.01e)^k\frac k{2D_i}$. As $5.01e<13.7$ and $D_n\le D_i$, (a) holds for large $M$.
(b) Let $P\in\mathcal P_k$ be the Taylor polynomial of $H$ at $-D_n$ and $r=H-P$; for $|z+D_n|\le6D$ we have $|r(z)|\le2(\frac6A)^kG$. Since $\varphi_i$ is even, $\int(\beta^i*\varphi_i)H=\int\beta^i\,(\varphi_i*H)$. For $H=P$: $\varphi_i*P=\mathcal T_iP\in\mathcal P_k$ is reproduced by the interpolation, so
$\int\beta^i\mathcal T_iP=\int_0^1\int\beta\,\mathcal S\mathcal T_i^{-1}\bigl[\sum_j(\mathcal T_iP)(x_j^\omega)\ell_j^\omega\bigr]dt\,d\omega=\int\beta\,\mathcal SP\,dt=\int(\beta*\Phi_*)P$: no error. The points where $r$ is needed have a distance $\le6D$ from $-D_n$. So the contribution of $r$ is at most $CD_n\cdot2(\frac6A)^kG+\Lambda D_n\cdot2(\frac6A)^kG$.
By (a) and $17\cdot6=102$ this is $\le CD_n(\frac{102}A)^kG\le D_ne^{-2M}G$, since $\ln\frac A{102}\ge799$. ∎

For functions $\tau$ of $\xi$ with support in $X_n$ and $\Phi_*'\in\mathcal N_n$ we define $\tau^i$ in the same way.

*Remark.* All $\beta^i*\varphi_i$, $i\ge n$, have the same moments of order $<k$ as $\beta*\Phi_*$, although the widths $b_i$ of the bumps are different. This is the reason for the factor $\mathcal T_i^{-1}$. The constant $\Lambda$ does not depend on $i$.

## 5. Telescoping: the diagonal blocks are clean

**Proposition 5.** *Let $n\ge0$, $\Phi_*,\Phi_*'\in\mathcal N_n$, and let $|\beta|,|\tau|\le1$, $\beta=\tau=0$ outside of $X_n$. Then $|\mathfrak B(\beta*\Phi_*,\tau*\Phi_*')|\le e^{-0.8M}$.*

*Proof.* We compare the terms of the sequence
$$\mathfrak B(\beta*\Phi_*,\tau*\Phi_*'),\ \mathfrak B(\beta*\Phi_*,\tau^n*\varphi_n),\ \mathfrak B(\beta^n*\varphi_n,\tau^n*\varphi_n),\ \mathfrak B(\beta^n*\varphi_n,\tau^{n+1}*\varphi_{n+1}),\ \mathfrak B(\beta^{n+1}*\varphi_{n+1},\tau^{n+1}*\varphi_{n+1}),\ \dots$$
*Two neighbours differ by at most $e^{-0.9M}$.*

(i) *A step in $\xi$*: $\rho$ is fixed, $\rho=\beta*\Phi_*$ (then $i:=n$) or $\rho=\beta^i*\varphi_i$, and $\sigma\in\{\tau*\Phi'_*,\tau^n*\varphi_n\}$ or $\sigma\in\{\tau^i*\varphi_i,\tau^{i+1}*\varphi_{i+1}\}$. Here $|\rho|\le C\Lambda$, and $\operatorname{supp}\rho\subset Y_i$ by Lemma 4(a) and the definition of $X_n$. The kernels of $\sigma$
belong to $\mathcal N_i\cup\mathcal N_{i+1}$ and the densities are $\le\Lambda$. By Lemma 2, $\mathfrak B(\rho,\sigma)=\int\sigma m_\rho+O(\Lambda^2e^{-M})$. Let $D=D_{i+1}$. By Lemma 3 with $\xi_0=-D_n$, $y=2AD=4AD_i$, the entire function $H=m_\rho$ satisfies in the disc $|\zeta+D_n|\le AD$
$$|H(\zeta)|\le\frac{C\Lambda}D\exp(15\pi w_i\cdot4AD_i)=\frac{C\Lambda}De^{120\pi A\delta M}\le\frac{C\Lambda}D\,e^{0.04M}=:G,\qquad120\pi A\delta=0.0377\ldots$$
By Lemma 4(b) for $\tau$, both integrals $\int\sigma H$ differ from $\int(\tau*\Phi'_*)H$ by at most $D_ne^{-2M}G\le C\Lambda e^{-1.96M}$. So the difference of the two forms is at most $C\Lambda^2e^{-M}+C\Lambda e^{-1.96M}\le e^{-0.9M}$, because $\Lambda^2\le e^{M/20}$.

(ii) *A step in $x$*: $\sigma=\tau^{i}*\varphi_{i}$ is fixed, and $\rho$ passes from $\beta*\Phi_*$ to $\beta^n*\varphi_n$ (then $i=n$) or from $\beta^{i-1}*\varphi_{i-1}$ to $\beta^i*\varphi_i$, $i\ge n+1$. By the symmetry $\mathfrak B_f(\rho,\sigma)=\mathfrak B_{f^\sharp}(\sigma,\rho)$ this is (i) with the clusters of $\Sigma$ of the scale $i$ and with kernels in
$\mathcal N_{i-1}\cup\mathcal N_i$, which Lemma 2 allows. Now $D=D_i$, $y=2AD_i$, and the exponent is $15\pi w_i\cdot2AD_i=60\pi A\delta M$.

After the step to $\mathfrak B(\beta^i*\varphi_i,\tau^i*\varphi_i)$ with $1.9D_i\ge X$ we stop: $\beta^i*\varphi_i$ lives on $(-\infty,-2D_i+\frac{b_i}2]\subset(-\infty,-X]$, where $\|f\|\le e^{-M}$ by 1. and 4. of $NL$; so by (2.2) this term is at most $C\Lambda^2e^{-M}$. The number of steps is at most $2\log_2\frac XR+5\le2e^{M/50}+5$. The sum of
all differences is at most $(2e^{M/50}+5)e^{-0.9M}+C\Lambda^2e^{-M}\le e^{-0.8M}$. ∎

*Why nothing accumulates:* $\beta^i*\varphi_i$ and $\beta^{i+1}*\varphi_{i+1}$ are both compared with $\beta*\Phi_*$, so the constant $\Lambda$ enters every step in the same way, and the number of the scales is only a factor of $e^{-0.9M}$.

## 6. A cluster of the block $X_n$ has no content at all rows $|\xi|\le8D_n$

Let $n\ge0$, let $f_m$, $f_m^\sharp$ belong to the clusters $Q_m$ of $E\cap Y_n$, $q_t=q_t^{(n)}$ (end of Section 2), and
$$G_n(\xi)=\int_{X_n}\sum_m|(q_tf_m)^\wedge(\xi)|^2dt\ge0 .$$

**Proposition 6.** *$\int_{-8D_n}^{8D_n}G_n\,d\xi\le e^{-0.6M}$.*

*Proof.* *Step 1.* Let $\beta=\mathbf 1_{X_n}$ and define $\Phi_{n,v}$ by its formula for all $v\in\mathbb R$. We claim
$$G_n(\xi)=\int_{\mathbb R}\hat q(v)\,m_{\beta*\Phi_{n,v}}\bigl(\xi+\tfrac v{b_n}\bigr)dv .\tag{6.1}$$
$G_n(\xi)=\int_{X_n}\sum_m\iint q_t(x)q_t(y)f_m(x)\overline{f_m(y)}e(\xi(y-x))dxdy\,dt$. If $t\in X_n$ and $q_t(x)q_t(y)\ne0$, then $x,y\in Y_n$; so $f_m(y)$ may be replaced by $f_m^\sharp(y)$, by (3.a). Insert $q_t(y)=b_n^{-1/2}\int\hat q(v)e(\frac{v(y-t)}{b_n})dv$ and note
$q_t(x)\,b_n^{-1/2}e(\frac{v(y-t)}{b_n})=\Phi_{n,v}(x-t)\,e(\frac{v(y-x)}{b_n})$. Integration over $t\in X_n$ gives (6.1).

*Step 2.* Let $H_v=\varphi_n*m_{\beta*\Phi_{n,v}}$ and $|v|\le V$. For every measurable $\tau$ with $|\tau|\le1$, $\tau=0$ outside of $X_n$, Lemma 2 and Proposition 5 give $|\int\tau H_v|=|\int(\tau*\varphi_n)m_{\beta*\Phi_{n,v}}|\le e^{-0.8M}+Ce^{-M}$. So $\int_{X_n}|H_v|\le2e^{-0.8M}$. By Lemma 3 ($\xi_0=0$, $y=2.1AD_n$)
$|H_v(\zeta)|\le\frac C{D_n}e^{0.04M}$ for $|\zeta|\le AD_n$. Divide $X_n$ (length $1.2D_n$) into $2k$ equal parts. In every second part there is a point $\zeta_j$ with $|H_v(\zeta_j)|\le\frac k{0.6D_n}\int_{X_n}|H_v|$, $1\le j\le k$, and $|\zeta_j-\zeta_{j'}|\ge|j-j'|\frac{0.6D_n}k$. For $|\zeta|\le10D_n$ we have $|\zeta-\zeta_j|\le12.1D_n$; so
the Lagrange polynomials of these nodes are at most $\frac{(20.2k)^{k-1}}{(j-1)!(k-j)!}\le\frac{(40.4k)^{k-1}}{(k-1)!}\le(40.4e)^k\le e^{0.04M}$, and the error of the interpolation (with the Taylor polynomial at $0$, as in Lemma 4(b)) is at most $C\,k(40.4e)^k(\frac{10}{A})^k\frac{e^{0.04M}}{D_n}\le\frac{e^{-M}}{D_n}$. Hence
$$|H_v(\zeta)|\le\frac1{D_n}e^{-0.75M}\qquad(|\zeta|\le10D_n,\ |v|\le V).$$

*Step 3.* By (6.1) $(\varphi_n*G_n)(\xi)=\int\hat q(v)H_v(\xi+\frac v{b_n})dv$. Let $|\xi|\le9D_n$. For $|v|\le V$ we have $|\frac v{b_n}|\le\frac{M^3}{128D_n}\le D_n$. For $|v|>V$ we use $|H_v|\le\sup\varphi_n\int|m_{\beta*\Phi_{n,v}}|\le\frac C{b_n}=\frac{CM}{D_n}$ and $\int_{|v|>V}|\hat q|\le Ce^{-cV^{3/4}}\le e^{-2M}$. So
$(\varphi_n*G_n)(\xi)\le\frac C{D_n}e^{-0.75M}$ on $[-9D_n,9D_n]$. As $G_n\ge0$ and $\varphi_n$ is a probability density on $[-\frac{b_n}2,\frac{b_n}2]$, $\int_{-8D_n}^{8D_n}G_n\le\int_{-9D_n}^{9D_n}\varphi_n*G_n\le Ce^{-0.75M}$. ∎

**Lemma 7 (sums of clusters).** *Let $T\subset X_n$ be measurable, $\chi(x)=\int_Tq_t(x)^2dt$, and let $\mathcal I$ be a set of indices such that $Q_m\subset[-2.05D_n,-0.95D_n]$ for $m\in\mathcal I$. Then $\bigl\|\bigl(\sum_{m\in\mathcal I}\chi f_m\bigr)^\wedge\bigr\|_{L^2(-7D_n,7D_n)}\le e^{-M/4}$.*

*Proof.* Let $u_m=\chi f_m$. (i) *Cross terms.* Let $k_*(\xi)=g_nc_\varkappa|\hat\varkappa_1(g_n\xi)|^2$, $\varkappa_1(x)=\varkappa(2x)$, $\int k_*=1$. Then $\check k_*$ vanishes outside of $(-g_n,g_n)$, and $\int_{|t|\ge0.3D_n}k_*\le Ce^{-c(g_nD_n)^{3/4}}\le\frac14e^{-2M}$, since $g_nD_n=\frac{M^3}8$. Let
$\phi=2\cdot\mathbf 1_{[-7.4D_n,7.4D_n]}*k_*$; so $\phi\ge1$ on $[-7D_n,7D_n]$, $\phi\le2$, and $\phi\le e^{-2M}$ outside of $[-7.7D_n,7.7D_n]$. For $m\ne m'$ we have $\int\phi\,\hat u_m\overline{\hat u_{m'}}=0$ by (3.c). Hence
$$\int_{-7D_n}^{7D_n}\Bigl|\sum_{m\in\mathcal I}\hat u_m\Bigr|^2d\xi\le\sum_{m\in\mathcal I}\int\phi\,|\hat u_m|^2\le2\int_{-7.7D_n}^{7.7D_n}\sum_m|\hat u_m|^2d\xi+e^{-2M}.$$
(ii) *From $q_tf_m$ to $u_m$.* $\hat u_m=\int_T\hat q_t*(q_tf_m)^\wedge dt$, and for fixed $m$ only $t$ in an interval of length $b_n+w_n\le2b_n$ contribute. $|\hat q_t(\eta)|=b_n^{1/2}|\hat q(b_n\eta)|$ has the integral $b_n^{-1/2}\|\hat q\|_1$. So $|\hat u_m|^2\le2b_n\int_Tb_n^{-1/2}\|\hat q\|_1\bigl(|\hat q_t|*|(q_tf_m)^\wedge|^2\bigr)dt$. The mass of $|\hat q_t|$
outside of $[-\frac{D_n}4,\frac{D_n}4]$ is at most $b_n^{-1/2}e^{-2M}$, because $b_nD_n\ge M^3$. Integrate over $[-7.7D_n,7.7D_n]$ and sum over $m$: $\int_{-7.7D_n}^{7.7D_n}\sum_m|\hat u_m|^2\le C\int_{-8D_n}^{8D_n}G_n+Ce^{-2M}\int G_n\le Ce^{-0.6M}$, since $\int G_n\le1$. ∎

## 7. Proof of Theorem J

**Proposition 8 (all far columns together have no low frequencies).** *For $p\in[R,\frac32R]$*
$$\|(a_pf)^\wedge\mathbf 1_{[-3R,3R]}\|\le e^{-M/5},\qquad\|(a_p(D)f)\,\mathbf 1_{[-3R,3R]}\|\le e^{-M/5}.$$

*Proof.* The second bound is the first one for $f^\sharp$. Let $I_0=[-2R,-R+\frac{b_0}2]$ and $I_n=[-2D_n,-D_n)$ for $n\ge1$; these intervals are disjoint and cover $(-\infty,-R+\frac{b_0}2]$. Let $U_n$ be the union of the clusters $Q$ of the scale $n$ with $\inf Q\in I_n$. A point $x\in E$ near $-2D_n=-D_{n+1}$ belongs to
$Y_n\cap Y_{n+1}$, and its clusters of the scales $n$ and $n+1$ coincide, by (3.1) and $w_n=2w_{n+1}<g_{n+1}$. So the sets $U_n$ are disjoint, and they cover $E\cap(-\infty,-R+\frac{b_0}2]$. As $a_p=0$ on $[-R+\frac{b_0}2,\infty)$,
$$a_pf=a_pf\mathbf 1_{\mathbb R_-\setminus E}+\sum_{n\ge0}a_pf\mathbf 1_{U_n}.$$
The first term has the norm $\le e^{-M}$. $U_n$ is contained in $[-2D_n,-D_n+\frac{b_0}2+w_n]\subset[-2.05D_n,-0.95D_n]$, so $x\pm\frac{b_n}2\in X_n$ for $x\in U_n$. If $n\ge1$, then $a_p=1=\int_{X_n}q_t^{(n)}(x)^2dt$ on $U_n$, because $-D_n+w_n\le-2R+w_1<-p-\frac{b_0}2$. If $n=0$, then
$a_p(x)=\int_{X_0\cap(-\infty,-p]}q_t^{(0)}(x)^2dt$ on $U_0$. In both cases Lemma 7 applies to $\sum a_pf_m$, the sum over the clusters in $U_n$, and gives $\|(a_pf\mathbf 1_{U_n})^\wedge\|_{L^2(-7D_n,7D_n)}\le e^{-M/4}$; and $[-3R,3R]\subset[-7D_n,7D_n]$. By 4. of $NL$, $U_n$ is empty if $D_n\ge X$. So there are at most
$e^{M/50}+1$ terms, and the sum is at most $e^{-M}+(e^{M/50}+1)e^{-M/4}\le e^{-M/5}$. ∎

*Remark.* This is where the last condition of $NL$ is used, apart from the end of the telescoping. The rows $|\xi|\le3R$ are low rows for the far blocks. No separate argument for them is needed: a cluster of the block $X_n$ is so short that its energy density is practically a polynomial of degree $<k$ on $|\xi|\le10D_n$ (Proposition 6, Step 2).

*Proof of Theorem J.* Let $\eta=e^{-M/5}$, $a=a_{3R/2}$, $\tilde a=a_{5R/4}$, $\omega=\mathbf 1_{[-5R/2,-R]}*\varphi_0$ and $\chi_*=(1-a)\omega$. Then $\chi_*=0$ outside of $[-3R,-\frac R2]$. $O(e^{-2M})$ denotes functions or operators with a norm $\le Ce^{-2M}$.

*Step 1 (locality).* By Lemma 1 with $j=0$, $g=g_0$ the operators $a(D)$ and $\tilde a(D)$ have, up to $O(e^{-2M})$, kernels that vanish for $|x-y|\ge g_0$. In the same way (exchange $x$ and $\xi$) the multiplications by $a$, $\omega$ move frequencies by less than $g_0$, up to $O(e^{-2M})$. We have $g_0\le\frac R{100}$, $b_0\le\frac R{100}$.

*Step 2.* $\|a(D)(\chi_*f)\|\le\eta+O(e^{-2M})$. Indeed $a(D)(\chi_*f)=a(D)(\chi_*\tilde a(D)f)+a(D)\chi_*(1-\tilde a(D))f$. The first term is at most $\|(\tilde a(D)f)\mathbf 1_{[-3R,3R]}\|\le\eta$ by Proposition 8. The frequencies in the support of $a$ are $\le-\frac32R+\frac{b_0}2$, those in the support of $1-\tilde a$
are $\ge-\frac54R-\frac{b_0}2$, and $\frac R4-b_0>2g_0$; so the second term is $O(e^{-2M})$ by Step 1.

*Step 3.* $\|a(D)[(1-a)f]\,\mathbf 1_{\mathbb R_-}\|\le4\eta$. Let $z=(1-a)(1-\omega)f$; so $(1-a)f=\chi_*f+z$. As $\omega=1$ on $[-\frac52R+\frac{b_0}2,-R-\frac{b_0}2]$ and $1-a=0$ on $(-\infty,-\frac32R-\frac{b_0}2]$, $z=0$ on $(-\infty,-R-\frac{b_0}2)$. By Step 2 it is enough to estimate $a(D)z$ on $\mathbb R_-$. On
$(-\infty,-\frac54R]$ it is $O(e^{-2M})$ by Step 1. On $(-\frac54R,0)$ we write $a(D)z=a(D)f-a(D)(af)-a(D)(\chi_*f)$. The first term is at most $\eta$ by Proposition 8; the second one is $O(e^{-2M})$ by Step 1, because $af=0$ on $[-\frac32R+\frac{b_0}2,\infty)$; the third one is at most $\eta+O(e^{-2M})$.

*Step 4.* On $\mathbb R_-$ we have $F=(1-a)f-a(D)[(1-a)f]$, and $(1-a)f=0$ on $(-\infty,-2R]$. So $\|F\mathbf 1_{\mathbb R_-\setminus E_0}\|\le e^{-M}+4\eta\le e^{-M/6}$. Moreover $\hat F=(1-a(\xi))(\hat f-(af)^\wedge)$ vanishes on $(-\infty,-2R]$, and on $(-2R,0)\setminus\Sigma_0$ we have the bound $e^{-M}+\eta$ by Proposition 8.
Finally $\|F\|\le\|(1-a)f\|\le1$ and $f-F=af+a(D)f-a(D)(af)$, where $af$ lives on $(-\infty,-R)$ and $a(\xi)=0$ for $\xi\ge-R$. ∎

## 8. Proofs of Theorems K, L and of Corollary M

*Proof of Theorem K.* (The hypotheses of the quoted theorem are checked one by one in `audit_hostile_3.md`, 1.5.) We may assume $\|f\|\le1$. Repeat the proof of Theorem B in `constructor.md`, Section 8 (it is short): it uses only a function $F$ with $\|F\|\le1$, exceptional sets $E_0,\Sigma_0\subset(-2R,0)$ at the level $e^{-M'}$, $R\le M^\kappa$, the bound for $(1+|E_0|)(1+|\Sigma_0|)$ and $F\to f$ in $L^2$. By Theorem J this holds
with $M'=\frac M6$, and $\|f-F\|\to0$ because $R\ge M^2\to\infty$. The external tool is Theorem 1 of `one-sided-distribution-3`, condition (T1), with $J=4+2\kappa\log M$. ∎

*Proof of Theorem L.* Suppose that $f\ne0$; we may assume $\|f\|\le1$. For $M$ in the sequence let $F$ be the function of Theorem J, $M_1=\frac M6$, $a=1+|E_0|$, $b=1+|\Sigma_0|$, $s=(ab)^{1/2}\le c_L^{1/2}\log M$. As $R\ge M^2$, $\|F-f\|\to0$ along the sequence. Let $C_1$ be the constant of Theorem C of [4B] and $c_L=(4C_1)^{-2}$.
For large $M$ we have $M_1\ge\exp(C_1(1+s))$ and $M_1\exp(-C_1(1+s))\ge M^{1/2}$. Theorem C of [4B], applied to $F,E_0,\Sigma_0,a,b,M_1$ with $A_0=2000a+\log M$, $B_0=2000b+\log M$, gives $T,S$ with $\log M\le|T|,|S|\le C\log^2M$ and a decomposition $F=g+h$ with $\hat g=0$ a.e. on $(-\infty,S)$, $\|g\|\le2$,
$\|g\mathbf 1_{(-\infty,T)}\|\le2e^{-M^{1/2}}$ and
$$\|h\|\le\|F\mathbf 1_{(-\infty,T)}\|+\|\hat F\mathbf 1_{(-\infty,S)}\|\le2\|F-f\|+\|f\mathbf 1_{(-\infty,T)}\|+\|\hat f\mathbf 1_{(-\infty,S)}\|\longrightarrow0 .$$
So $\|f-g\|\to0$. The rest of the proof of Theorem B in [4B], Section 7 (the shift of the contour by $\frac1{|S|}$ and the paragraph "Conclusion"), uses only these properties of $g$, $T$, $S$. It gives $\int f\kappa\,dx=0$ for all $\kappa$ with $\hat\kappa\in C_c^\infty$; so $f=0$, a contradiction. ∎

*Proof of Corollary M.* We may assume $\|f\|\le1$. Let $c=c(K)>0$ be so small that $K^2(4+2c\log M)^2\le c_L\log^2M$ for all large $M$ (for example $c=c_L^{1/2}/(4K)$). Suppose that for infinitely many $M$ of the sequence there is no critical lag at a scale $r\ge\exp(M^c)$. For these $M$ hypothesis $NL(M,R)$ holds with $R=2\exp(M^c)$:
$R\ge M^2$ and $\log_2X\le M^K\le e^{M/50}$ for large $M$. The interval $(-2R,-1)$ meets at most $2M^c+4$ of the intervals $[-2^{i+1},-2^i]$, so $1+|E_0|\le1+K+K\sum_{1\le i\le2M^c+4}\frac1i\le K(4+2c\log M)$ for large $M$, and the same for $\Sigma_0$. By Theorem L $f=0$, a contradiction. ∎

## 9. What is decided and what is not

* **Which clusters are harmless.** All clusters whose lags avoid the window $[\delta M/r,M^3/r]$ at the scale $r$. A fixed lag $u$ is critical only at the scales $r\in[\delta M/u,M^3/u]$, that is, at $2\log_2M+O(1)$ dyadic scales. If the far part of $E$ consists of sufficiently short pieces at the points of $\mathbb Z+\{\theta_1,\dots,\theta_l\}$, then the lags below $\frac12$ are close to differences $\theta_i-\theta_j$ (mod $1$),
  so critical lags occur only at $O(l^2\log M)$ dyadic scales. So only structures that create *new* small lags again and again, when $r$ grows, can violate $NL$ at arbitrarily large scales.
* **The lower end of the window is sharp up to the constant** [sketch]. Let $f=e^{-\pi\epsilon^2x^2}\sum_n\epsilon^{-1}e^{-\pi(x-n)^2/\epsilon^2}$, a regularized Dirac comb (up to a small error it is its own Fourier transform). At the level $e^{-M}$ the tooth at $n$ has the length $2\epsilon(\frac M\pi-\epsilon^2n^2)^{1/2}\le\frac M{\pi|n|}$, with
  equality for $\epsilon|n|=(\frac M{2\pi})^{1/2}$. So for $\epsilon\le M^{-4}$ all lags are $\le\frac M{\pi|x|}$ or $\ge\frac12$; but the teeth on the left of $-M^4$ carry negative frequencies at all rows, and they cannot be deleted. Hence Theorem J is false if $\delta$ is replaced by $\frac13$.
  The upper end $M^3/r$ is not sharp: with bumps of the width $D_i/M$ and Gevrey functions of the order close to $1$ the same proof works for $M^{2+\varepsilon}/r$ [not carried out].
* **Relation to `constructor_2.md`.** Neither text contains the other. There long pieces ($>\delta M/r$) of small total length are allowed, but no gaps below $\lambda$; here gaps of every size outside of the window are allowed, but no long pieces.
  In both proofs one computes the same energy density twice, by the clusters of $E$ as a function of $\xi$ and by the clusters of $\Sigma$ as a function of $x$.
* **Why base points in the diagonal blocks are enough here.** In `constructor_2.md` the displacement starts with the small number $D_0$ for all base cells, and so a far piece had to have no neighbours at all distances between $\delta M/r$ and $\lambda$. Here the displacement starts with the size $D_n$ of the block, and the low rows are reached by the analyticity of the transform of a short cluster (Proposition 6, Step 2).
* **Not decided [open].** Sets with critical lags at arbitrarily large scales (and, with this text alone, functions that violate condition 4 of NL; by the audit, A1, this second kind does not occur). For them only $(1+A(M))(1+B(M))\ge c\log^2M$ of [4B] is known. A lower bound $M^\theta$ for all sets, and questions (a)-(c), remain open.
* **What a critical chain with critical lags would look like** [heuristic]. The content at the scale $D=2^i$ is about $D^{-N}$, $N$ a constant; $[-2D,-D]$ contains about $D$ relevant pieces of $E$ of the length about $N/(iD)$, and the same for $\Sigma$; relative to the content one needs only the precision $D^{-C}$. In this regime the pair of supports is almost extremal for the uncertainty principle in every box, (number of pieces of $E$)(number of pieces of $\Sigma$) $\le CD^2$.
  In all examples of such local structures that I know (finite unions of cosets of lattices, sums of incommensurable combs, combs over a quasicrystal with a Gaussian window) the content is a vector-valued polynomial of $(x,\xi)$, and then it cannot decrease along many scales. A proof would need a structure theorem for almost extremal pairs that tolerates pieces with small amplitudes. I do not have it.

## 10. Corrections of wording to `constructor_2.md` (after the audit `n130_5b_audit_hostile.md`; no proof is affected)

1. (K1) "There is no condition on the length of a single piece" is wrong as it stands. Condition 3. of FH implies that every piece beyond R_*/4 has a length <= 4 delta M/D_0. Read: no condition of the type delta M/|x| on the length of a single piece.
2. (K2) In Theorems H and I it is enough that E cap (-inf,-R/4) is *covered* by the intervals J_n (the same for Sigma). So clusters with a hull shorter than delta M/r are allowed there.
3. (K3) "can be sharp only if there are critical chains" is a heuristic statement. A total mass of the order log M can also sit on few dyadic blocks. Read: the simplest scenario in which the bound of [4B] would be sharp is a critical chain.
4. (K4) In Section 10 "for sets without clusters" means: for sets that satisfy FH (condition 3. included).
5. (K5) The complement of the case treated there: for every admissible lambda there is at least one r >= R_*/4 at which 2. or 3. of FH fails.
6. (K6) C_D and c_E do not depend on eps; M_f in Theorem E depends on f and on eps. Corollary G uses this.

## 11. Claim ledger, points for an auditor

| claim | tag |
|---|---|
| Lemmas 1-4, 7, Propositions 5, 6, 8, Theorem J | [proved], Sections 2-7; tools: Fourier transform, Poisson integrals in $H^2$, Lagrange interpolation, Cauchy's estimates |
| Theorem K | [proved] from Theorem J and Theorem 1 of `one-sided-distribution-3` (audited: valid; uses N134) |
| Theorem L, Corollary M | [proved] from Theorem J and Theorem C and the end of Section 7 of [4B] (audited: valid; uses the corona theorem) |
| Section 9 | remarks; [sketch] and [heuristic] where marked |

Numerical test: the identity of the moments in Lemma 4(b) (bumps of different widths, modulated base bump, k = 8, i-n = 0, 1, 3) and the arithmetic of the constants. Literature: three web searches on 30 December 2026 (Shubin-Vakilian-Wolff, Joericke, Kovrijkine, Kulikov-Nazarov-Sodin, Malman); nothing on two half-lines with a bound depending on M was found. This is not a proof of novelty.

Steps to attack hardest:
1. (3.1)-(3.c): the clusters are defined from the point of view of the points of $E\cap Y_i$; $\widehat Q_m$ may contain points of $E$ outside of $Y_i$.
2. Lemma 2 with a kernel of the *previous* scale ($j=i-1$): $b_{i-1}g_i=\frac{M^2}{16}$. This is what a step in $x$ needs.
3. Lemma 4: the factor $\mathcal T_i^{-1}$ (bounded because $b_ik\le\frac{D_i}{120}$), and that no error occurs for polynomials of degree $<k$ although base bump and node bump have different widths.
4. Proposition 5: in step (i) $\rho$ has the scale $i$ and the comparison is made in a disc of the radius $AD_{i+1}$ around the centre $-D_n$ of the *base* block.
5. Proposition 6, Step 2: from the rows of the block $X_n$ to all rows $|\zeta|\le10D_n$, also positive ones; Step 3: the shift $v/b_n$ is at most $D_n$ because $D_n\ge R\ge M^2$.
6. Proposition 8: the sum over the blocks; clusters that cross the boundary of two blocks; the smooth cut-off at $-p$ in the block $n=0$.
7. Consistency with the Dirac comb: the teeth violate 2. of $NL$ exactly near the end of the comb (Section 9).
