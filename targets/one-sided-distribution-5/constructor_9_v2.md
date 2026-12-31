Curated by Paata Ivanisvili

*(Version 2, 30 December 2026: `constructor_9.md`, md5 1dde7934a7d022f48330bf1bbcb3d8a0, with the corrections F1, F6 of the hostile audit (`audit_hostile_811.md`). The audited version is kept unchanged.)*

# N130: near a lattice the product |E||Sigma| is at least M/log^6 M, for arbitrary clusters

Problem: N130, folder `targets/one-sided-distribution-5/`. Third constructor, 30 December 2026, ninth text. It continues `constructor_6.md` = [C6]; Sections 2-6 of [C6] (notation, Lemmas 1-3, Propositions 4 and 5) are used without change. [C3] = `constructor_3.md` (audited: valid): Proposition 8 there under the hypothesis NL, Steps 1-4 at the end of its Section 7, and the proof of Theorem K.

**Status: Theorem Z and Corollary Z1 PROVED (Sections 2-5). State of the checks: `AUDIT.md`, Section 11.**
New compared with [C6]: a dyadic block may have the mass c(sigma)M (there: a small constant), distributed in any way.

## 1. Claims

f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0), ||.|| = norm of L^2(R). "f has the level M with (E,Sigma)": ||f|| <= 1, ||f 1_{R_- \ E}|| <= e^{-M}, ||f^ 1_{R_- \ Sigma}|| <= e^{-M}; E, Sigma in R_- measurable.

> **Theorem Z.** For every sigma >= 1 there are c = c(sigma) > 0, C = C(sigma), M_0 = M_0(sigma) such that the following holds. Let M >= M_0, r_0 >= M^3, let f have the level M with (E,Sigma), E, Sigma in (-X,0), log_2 X <= e^{M/200}, and suppose that
> 1. |x| dist(x,Z) <= sigma M for all x in E and all x in Sigma with |x| >= r_0;
> 2. |E cap [-2D,-D]| <= cM and |Sigma cap [-2D,-D]| <= cM for all D >= r_0.
>
> Then there are R <= C r_0 and a smooth function a (a = 1 on (-infinity,-1.51R], a = 0 on [-1.49R,infinity), 0 <= a <= 1) such that F = (1-a(D))[(1-a)f] satisfies ||F|| <= 1, ||f-F|| <= 2||f 1_{(-inf,-R)}|| + ||f^ 1_{(-inf,-R)}||, and F has the level M/17 with (E cap (-2R,0), Sigma cap (-2R,0)).

> **Corollary Z1 (question (a) near a lattice, up to logarithms).** Let sigma >= 1, f in L^2(R), f not 0, ||f|| <= 1. There is M_f such that for all M >= M_f and all E, Sigma in (-X,0), log_2 X <= e^{M/200}, for which f has the level M and |x| dist(x,Z) <= sigma M for all x in E and all x in Sigma with |x| >= M^3, we have
>   (1+|E|)(1+|Sigma|) >= M/log^6 M.

*Meaning.* For sets near a lattice (hulls sigma M/|x|) the wanted bound of N130 holds up to logarithms. The structure of the clusters inside of the hulls, the arithmetic of the pieces, the critical lags and the distribution of the mass over the cells and over the blocks are arbitrary. By dilations, translations and modulations (Z,Z) may be replaced by (alpha(Z+beta), alpha^{-1}(Z+gamma)).
*Sharpness of 2.* For f = (x^2 - (2 pi)^{-2} d^2/dx^2)^{-s} (sum of delta_n), s > 1/2, 1. holds with sigma = 1, every block has a mass of the order M, and the content decreases at all scales. So in 2. cM cannot be replaced by CM. [Illustration, not used.]

*The condition on X.* It says that the norms of f and f^ on (-infinity,-X) are at most e^{-M}, where X is at most doubly exponential in M; heavier tails are not covered by the proofs below. The condition can be dropped: `audit_hostile_811.md`, Section 8.3 (see also `addendum_9.md`, Section 2) (hostile auditor; read by the integrator).

*The idea.* In [C6] the part of f with long lags is removed from the cells that are not full. A full cell nu was treated by sampling from the other cells with bounded constants; this needs that full cells are very rare. Now f in a full cell is replaced by a combination of the short parts of good cells in [nu, nu+eta_1 D], with constants e^{small M}. By 2. at most a small proportion of the cells is full. The new function f' = f-g has a norm e^{small M}, but g has practically no negative frequencies.
Therefore the bounds of [C3] for the far parts of f' hold for f too, and in the end f itself is cut off.

## 2. Full cells

Constants: $\delta',S_1,k,n,\Lambda,C_3,R_1,c_*(\sigma)$ are those of [C6], Section 2. Moreover
$$\epsilon_1=10^{-4},\quad p=\lceil\epsilon_1M\rceil,\quad T_0=4+\epsilon_1^{-1},\quad\eta_1(\sigma)=\frac{\epsilon_1e^{-T_0}}{5200\pi\sigma^2},\quad c(\sigma)=\frac{c_*(2\sigma)\,\eta_1(2\sigma)}{100}.$$
$C_M$ denotes numbers $\le CM^C$, $C=C(\sigma)$. As in [C6], $D$ is a power of 2, $\mathcal J_D=\mathbb Z\cap[\frac D2,4D]$, $C_\nu$ is the cell of $\nu$, $\mathcal Q_D=\{\nu\in\mathcal J_D:|E\cap C_\nu|\le\frac{c_*M}D\}$, $\mathcal H_D=\mathcal J_D\setminus\mathcal Q_D$ (full cells). Proposition 5 of [C6] holds under 1. alone:
$$\sum_{D\ge4r_0}\ \sum_{\nu\in\mathcal Q_D}\|X_Da_E(\nu,\cdot)\|^2_{L^2(-1,\infty)}\le e^{-1.5M}.\tag{2.1}$$

**Proposition 1.** *Let $f$ have the level $M\ge M_0(\sigma)$ with $(E,\Sigma)$, $E\subset(-X,0)$, $\log_2X\le e^{M/100}$, let 1. hold, let $D_0\ge2600\sigma r_0$ be a power of 2, and suppose that $\#\mathcal H_D\le\frac18\eta_1(\sigma)D$ for all $D\ge D_0$. For $D\ge D_0$ and $\nu\in\mathcal H_D\cap[D,2D)$ there are functions $L_\nu$ of the form $L_\nu(y)=\int l_\nu(u)e(uy)du$, $l_\nu=0$ outside of $[-\frac{S_1}D,\frac{S_1}D]$, with*
$$\text{(a)}\ \ \sum_{D\ge D_0}\sum_\nu\|L_\nu\|^2\le e^{5p},\qquad\text{(b)}\ \ \sum_{D\ge D_0}\sum_\nu\|a_E(\nu,\cdot)-L_\nu\|^2_{L^2(-1,\infty)}\le e^{-1.2M}.$$

*Proof.* Let $\nu\in\mathcal H_D$, $D\le\nu<2D$, $I_\nu=[\nu,\nu+\eta_1D]\subset[D,3D]$, and let $z_1<z_2<\dots<z_g$ be the elements of $\mathcal Q_D\cap I_\nu$; so $g\ge\eta_1D-1-\frac18\eta_1D\ge\frac34\eta_1D$. Let $q=\lfloor\frac gp\rfloor\ge\frac{2\eta_1D}{3p}$ and $x_j^t=z_{(j-1)q+t}$, $1\le j\le p$, $1\le t\le q$. As the $z_i$ are integers, $|x_i^t-x_j^t|\ge|i-j|q$. For the Lagrange polynomials $\ell_j^t$ of $x_1^t,\dots,x_p^t$ we get
$$\sum_j|\ell_j^t(\nu)|\le\sum_j\frac{(\eta_1D/q)^{p-1}}{(j-1)!(p-j)!}\le\frac{(3p)^{p-1}}{(p-1)!}\le(3e)^p\le8.2^p .$$
Let $L_\nu=\frac1q\sum_t\sum_j\ell_j^t(\nu)\,(a_E-X_Da_E)(x_j^t,\cdot)$. It has only lags $|u|\le\frac{S_1}D$. For functions $z_x\in L^2$, $x\in\mathcal Q_D$, the Cauchy-Schwarz inequality gives
$$\sum_\nu\Bigl\|\frac1q\sum_t\sum_j\ell_j^t(\nu)z_{x_j^t}\Bigr\|^2\le\sum_\nu\frac{8.2^{2p}}q\sum_{x\in\mathcal Q_D\cap I_\nu}\|z_x\|^2\le8.2^{2p}\,\frac{\eta_1D+1}q\sum_{x\in\mathcal Q_D}\|z_x\|^2\le2p\,8.2^{2p}\sum_{x\in\mathcal Q_D}\|z_x\|^2,\tag{2.2}$$
because $x\in I_\nu$ for at most $\eta_1D+1$ integers $\nu$. As $8.2^{2p}\le e^{4.21p}$ and every integer lies in at most four of the $\mathcal J_D$, (a) follows from (2.2) of [C6].

(b) Let $Y_4=\frac D{1300\sigma}\ge2r_0$ and $y\ge Y_4$. By Lemma 2 of [C6] $a(x,y)=\int h_y(v)e(-xv)dv+\rho(x,y)$, $h_y=0$ for $|v|>V_y=\frac{2\sigma M}y$. Let $P(x)=\sum_{j<p}\frac{(-2\pi i(x-\nu))^j}{j!}\int v^je(-\nu v)h_y(v)dv$, a polynomial of degree $<p$. For $|x-\nu|\le\eta_1D$ we have $2\pi|x-\nu|V_y\le2\pi\eta_1D\cdot\frac{2600\sigma^2M}D=\epsilon_1e^{-T_0}M\le pe^{-T_0}$, so
$$\Bigl|\int h_ye(-xv)dv-P(x)\Bigr|\le\|h_y\|_{L^1}\sum_{j\ge p}\frac{(pe^{-T_0})^j}{j!}\le2e^{-(T_0-1)p}\|h_y\|_{L^1},\qquad\|h_y\|_{L^1}^2\le\frac{4\sigma M}{Y_4}\|h_y\|^2 .$$
Interpolation at the $p$ points $x_j^t$ is exact for $P$. Hence $a(\nu,y)-\frac1q\sum_t\sum_j\ell_j^t(\nu)a(x_j^t,y)=\rho(\nu,y)-\frac1q\sum_t\sum_j\ell_j^t(\nu)\rho(x_j^t,y)+\theta(\nu,y)$ with
$|\theta(\nu,y)|\le(1+8.2^p)\,2e^{-(T_0-1)p}\|h_y\|_{L^1}$. There are at most $D$ integers $\nu$, and $D\cdot\frac{4\sigma M}{Y_4}=5200\sigma^2M$. So for each $D$
$$\sum_\nu\int_{Y_4}^\infty|\theta(\nu,y)|^2dy\le C_M\,8.2^{2p}e^{-2(T_0-1)p}\int_{2r_0}^\infty\|h_y\|^2dy\le C_Me^{-2M},$$
since $(T_0-1)p\ge M+3p$ and $8.2^p\le e^{2.11p}$. Only $D$ with $\mathcal H_D\ne\emptyset$ occur, at most $\log_2X+3\le e^{M/90}$. Moreover
$$a_E(\nu,\cdot)-L_\nu=\Bigl[a(\nu,\cdot)-\frac1q\sum_t\sum_j\ell_j^t(\nu)a(x_j^t,\cdot)\Bigr]-a_n(\nu,\cdot)+\frac1q\sum_t\sum_j\ell_j^t(\nu)\bigl[a_n(x_j^t,\cdot)+X_Da_E(x_j^t,\cdot)\bigr].$$
We take the norms in $L^2(Y_4,\infty)$ and sum the squares over $\nu$ and $D$. By Lemma 2 and (2.2) of [C6], (2.1) and (2.2) the result is at most $C_M8.2^{2p}(e^{-2M}+e^{-1.5M})+C_Me^{M/90-2M}\le e^{-1.5M+5p}$. By (a) $\sum\|a_E(\nu,\cdot)-L_\nu\|^2\le e^{6p}$.
The spectrum of $a_E(\nu,\cdot)-L_\nu$ lies in $G_\nu\cup[-\frac{S_1}D,\frac{S_1}D]$, a set of the measure $\mu\le\frac{2.2\sigma M}D$ by (2.3) of [C6]. So in Lemma 1 of [C6] with $Y=Y_4$ we have $20(Y_4+1)\mu\le\frac M{20}$, and as in the proof of Proposition 5 there the sum in (b) is at most $9e^{M/10}(e^{6p})^{1/10}(e^{-1.5M+5p})^{9/10}\le e^{-1.2M}$. ∎

## 3. Removal of the long lags

**Proposition 2.** *Under the hypotheses of Proposition 1 we have $f=f'+g$, where*
(a) *$g=0$ on $(-D_0+\frac12,\infty)$, $\|g\|\le e^{3p}$, $\|\hat g\,\mathbf 1_{(-\infty,1/2)}\|\le e^{-0.59M}$;*
(b) *$\|f'\|\le e^{3p}$, and $f'=0$ on $(-\infty,-D_0+\frac12)$ outside of the intervals $[-\nu-\frac{S_1}D,-\nu+\frac{S_1}D]$, $D\le\nu<2D$, $D\ge D_0$, $\nu\le X+1$.*

*Proof.* As in [C6], Proposition 8, let $f'=f$ on $(-D_0+\frac12,\infty)$, and for $D\le\nu<2D$, $|u|\le\frac12$ let $f'(-\nu+u)=\varkappa_M(\frac{uD}{S_1})(\mathbf 1_Ef)(-\nu+u)$ if $\nu\in\mathcal Q_D$ and $f'(-\nu+u)=l_\nu(u)$ if $\nu\in\mathcal H_D$. This gives (b) and the first two claims in (a). $g$ is the sum of $f\mathbf 1_{\mathbb R_-\setminus E}$ on the cells with $\nu\ge D_0$ and of functions $g_\nu$ on $[-\nu-\frac14,-\nu+\frac14]$ with $\hat g_\nu(-y)=e(-\nu y)\beta_\nu(y)$,
$\beta_\nu=X_Da_E(\nu,\cdot)$ or $\beta_\nu=a_E(\nu,\cdot)-L_\nu$. By (2.1) and Proposition 1(b) $\sum\|\beta_\nu\|^2_{L^2(-1,\infty)}\le2e^{-1.2M}$. The sum over $\nu$ is estimated as in [C6], Proposition 8, now with a smooth $\vartheta$, $\vartheta=1$ on $(-\infty,\frac12]$, $\vartheta=0$ on $[1,\infty)$, and with $\sum\|g_\nu\|^2\le e^{7p}$. ∎

## 4. Proof of Theorem Z

Let $D_0$ be the least power of 2 with $D_0\ge5200\sigma r_0$.

*Step 1.* The cells $C_\nu$, $\nu\in\mathcal J_D$, $D\ge D_0$, lie in $[-8D,-\frac D4]$, so by 2. $\#\mathcal H_D\cdot\frac{c_*(\sigma)M}D\le5c(\sigma)M$ and $\#\mathcal H_D\le\frac{5c(\sigma)}{c_*(\sigma)}D\le\frac18\eta_1(\sigma)D$ ($c_*$, $\eta_1$ are nonincreasing in $\sigma$). Proposition 2 gives $f=f'+g$. Let $f_1=e^{-3p}f'$ and $M_1=0.58M$. Then $\|f_1\|\le1$, and $f_1$ has the level $M_1$ with $(E',\Sigma)$, where $E'$ is $E\cap(-D_0+\frac12,0)$ together with the intervals in (b).

*Step 2.* We apply Proposition 2 to $f_1^\sharp=\overline{\hat f_1}$, $(\Sigma,E')$, $M_1$ and $2\sigma$. The hypotheses hold: $\log_2X\le e^{M/200}\le e^{M_1/100}$; $\sigma M\le2\sigma M_1$; for $x\in E'\cap C_\nu$, $\nu\ge D_0$, $|x||x+\nu|\le(\nu+1)\frac{2S_1}\nu\le\sigma M$; and for $D\ge D_0$ the number of the $\nu\in\mathcal J_D$ with $|\Sigma\cap C_\nu|>c_*(2\sigma)\frac{M_1}D$ is at most $\frac{5c(\sigma)M}{0.58\,c_*(2\sigma)M}D\le\frac18\eta_1(2\sigma)D$.
With $p_1=\lceil\epsilon_1M_1\rceil$ we get $f_1^\sharp=h+g_1$, $\|h\|\le e^{3p_1}$. Let $G_1=g_1^\sharp=\overline{\hat g_1}$ and $f_2=e^{-3p_1}h^\sharp$. Then $f_1=e^{3p_1}f_2+G_1$, so
$$f=e^{3p+3p_1}f_2+g+G,\qquad G=e^{3p}G_1,\tag{4.1}$$
where $\hat G=0$ on $(-D_0+\frac12,\infty)$, $\|G\|\le e^{7p}$, $\|G\mathbf 1_{(-\infty,1/2)}\|\le e^{3p-0.59M_1}\le e^{-0.34M}$. $f_2$ has the norm $\le1$ and the level $0.58M_1\ge m:=\frac M3$ with $(E',\Sigma')$, $\Sigma'$ defined as $E'$.

*Step 3.* Let $R=4D_0$. The hypothesis $NL(m,R)$ of [C3] holds for $f_2$, $E'$, $\Sigma'$: this is Step 3 in the proof of Theorem S in [C6] (two points of $E'$ in one far cell have a distance $\le\frac{2S_1}D\le\frac{\delta M}{5\nu}<\frac{\delta m}{|x|}$, and if $y$ does not lie in the cell $C_\nu$ of $x$, then $|y+\nu|\ge\frac12$ and $|x+\nu|\le\frac{S_1}D\le\frac14$, so $|x-y|\ge\frac14>\frac{m^3}{|x|}$, because $|x|\ge2D_0\ge10^4M^3$; $R\ge m^2$; $E',\Sigma'\subset(-X-2,0)$ and $\log_2\frac{X+2}R\le e^{M/200}+1\le e^{m/50}$). So by Proposition 8 of [C3], with $a_{p'}=\mathbf 1_{(-\infty,-p']}*\varphi_0$ ($\varphi_0$ the bump of the width $b_0=\frac Rm$ there),
$$\|(a_{p'}f_2)^\wedge\mathbf 1_{[-3R,3R]}\|\le e^{-m/5},\qquad\|(a_{p'}(D)f_2)\mathbf 1_{[-3R,3R]}\|\le e^{-m/5}\qquad(R\le p'\le\tfrac32R).$$

*Step 4 (the same bounds for $f$).* By Lemma 1 of [C3] the multiplication by $a_{p'}$ moves frequencies by less than $g_0=\frac{m^3}{8R}<\frac14$, up to an operator of the norm $Ce^{-2m}$, and $a_{p'}(D)$ moves points by less than $g_0$, up to the same error. So on $(-\infty,0)$
$\|(a_{p'}g)^\wedge\mathbf 1_{\mathbb R_-}\|\le C\|\hat g\mathbf 1_{(-\infty,1/2)}\|+Ce^{-2m}\|g\|\le e^{-M/2}$, and $\|(a_{p'}G)^\wedge\|\le\|G\mathbf 1_{\mathbb R_-}\|\le e^{-0.34M}$, because $a_{p'}=0$ on $(-R+b_0,\infty)$. In the same way $\|a_{p'}(D)g\|\le\|\hat g\mathbf 1_{\mathbb R_-}\|\le e^{-0.59M}$ and $\|(a_{p'}(D)G)\mathbf 1_{\mathbb R_-}\|\le C\|G\mathbf 1_{(-\infty,1/2)}\|+Ce^{-2m}\|G\|\le e^{-M/3}$. With (4.1) and $6p\le0.0007M$
$$\|(a_{p'}f)^\wedge\mathbf 1_{[-3R,0]}\|\le e^{-M/16},\qquad\|(a_{p'}(D)f)\mathbf 1_{[-3R,0]}\|\le e^{-M/16}\qquad(R\le p'\le\tfrac32R).\tag{4.2}$$

*Step 5.* Steps 1-4 of the proof of Theorem J in [C3], Section 7, are now applied to $f$ itself with $(E,\Sigma)$. They use only the locality of the cut-offs, $\|f\mathbf 1_{\mathbb R_-\setminus E}\|,\|\hat f\mathbf 1_{\mathbb R_-\setminus\Sigma}\|\le e^{-M}$ and the bounds of Proposition 8 there on the negative half-line: in Step 2 on the support of $\chi_*$, which lies in $[-3R,-\frac R2]$, in Step 3 on $(-\frac54R,0)$, in Step 4 on $(-2R,0)$. So (4.2) suffices, with $\eta=e^{-M/16}$.
They give $\|F\|\le1$, the bound for $\|f-F\|$, and the level $e^{-M}+5\eta+Ce^{-2m}\le e^{-M/17}$ with $(E\cap(-2R,0),\Sigma\cap(-2R,0))$. Finally $R\le41600\,\sigma r_0$. ∎

## 5. Proof of Corollary Z1

Suppose that for a sequence $M\to\infty$ there are such $E,\Sigma$ with $(1+|E|)(1+|\Sigma|)<\frac M{\log^6M}$. Then $|E|,|\Sigma|\le\frac M{\log^6M}\le c(\sigma)M$ for large $M$, so Theorem Z applies with $r_0=M^3$. It gives $F_M$ with the level $M'=\frac M{17}$ with $E_0,\Sigma_0\subset(-2R,0)$, $R\le CM^3$, $(1+|E_0|)(1+|\Sigma_0|)\le\frac M{\log^6M}\le\frac{M'}{\log^5M'}$, and $F_M\to f$ in $L^2$, because $R\to\infty$.
This is all that the proof of Theorem K in [C3], Section 8 (that is, the proof of Theorem B in `constructor.md`, Section 8, which quotes Theorem 1 of `one-sided-distribution-3`, hence N134) uses. It gives $f=0$, a contradiction. ∎

## 6. Remarks

1. The logarithms come only from the inner part $(-M^{4},0)$ (Theorem 1 of `one-sided-distribution-3`). The far part costs only a constant factor of $M$.
2. The hull $\sigma M/|x|$ is natural: in the example in Section 1 it is $\frac M{2\pi|x|}$. All constants are explicit functions of $\sigma$; since $\eta_1\sim\sigma^{-2}$ and $c_*\sim\sigma^{-2}$, $c(\sigma)\ge c'\sigma^{-4}$ with an absolute $c'>0$. So hulls up to $M^{1+\theta}/|x|$ with a small $\theta>0$ are possible with a loss of a power $M^{C\theta}$ in 2. [not worked out].
3. For arbitrary bases with separated clusters see `constructor_7.md`, `constructor_8.md`. There the mass of a block has to be small, because the lags of about $M$ clusters are seen at the same time; near a lattice every cell can be treated for itself.

## 7. Claim ledger, points for an auditor

| Claim | Status |
|---|---|
| Propositions 1, 2 | [proved] from Sections 2-6 of [C6] |
| Theorem Z | [proved] from Proposition 2 (used twice), Proposition 8 of [C3] and Steps 1-4 in [C3], Section 7 |
| Corollary Z1 | [proved] from Theorem Z and the proof of Theorem K in [C3] (Theorem 1 of `one-sided-distribution-3`, hence N134) |
| Remarks, sharpness | not used; [not worked out] where marked |

Points to check first: (i) Proposition 1: the constants $8.2^p$ against $e^{-(T_0-1)p}$, and the sum over $\nu$ in (2.2). (ii) Step 4: the bounds for $f$ follow from those for $f_2$ although $e^{3p+3p_1}$ is large, because $g$ and $G$ are small where they are needed. (iii) Step 5: Proposition 8 of [C3] is needed on negative rows and columns only. (iv) Step 2: the constants for the second application.

*Novelty.* No literature search was made for this text, so I claim no novelty.
