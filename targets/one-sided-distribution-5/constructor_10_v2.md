Curated by Paata Ivanisvili

*(Version 2, 30 December 2026: `constructor_10.md`, md5 703e280f8a353c0d989994b896f7264c, with the corrections F4, F5, F6 of the hostile audit (`audit_hostile_811.md`). The audited version is kept unchanged.)*

# N130: arbitrary clusters near a cut-and-project set (quasicrystal bases)

Problem: N130, folder `targets/one-sided-distribution-5/`. Third constructor, 30 December 2026, tenth text. It is a variant of `constructor_6.md` = [C6]; the sections of [C6] that do not change are used by reference. [C3] = `constructor_3.md` (audited: valid): Theorem J.

**Status: Theorem Q and Corollary Q1 PROVED (Sections 2-4). State of the checks: `AUDIT.md`, Section 11. This Theorem Q is not the Theorem Q of the fifth text and of the sheet; in `AUDIT.md` it is called Q10.**
Not claimed: cells that E fills to a fixed proportion of the hull (in `constructor_9.md` they are allowed for lattices), arbitrary bases.

## 1. Claims

f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0). "f has the level M with (E,Sigma)" as in [C6].

*Cut-and-project sets.* Let r >= 1, let Gamma be a lattice in R x R^r and Gamma* = {g' : <g,g'> in Z for all g in Gamma} the dual lattice. We write g = (x_g, z_g). We assume that g -> x_g is injective on Gamma and on Gamma*. Let W_1, W_2 in R^r be compact convex sets with interior points, and
  Lambda_1 = {x_g : g in Gamma, z_g in W_1}, Lambda_2 = {x_g : g in Gamma*, z_g in W_2}.
These sets are uniformly discrete: different points of Lambda_i have a distance >= lambda_0 for some lambda_0 in (0,1] (otherwise there were infinitely many points of the lattice in a bounded set). For r = 0 one would have the pair of dual lattices of [C6].

> **Theorem Q.** For every sigma >= 1 there is c = c(sigma) > 0 with the following property. Let Gamma, W_1, W_2 be as above. For every sufficiently large M (depending on sigma, Gamma, W_1, W_2) there is a number r_*(M) = r_*(M; sigma, Gamma, W_1, W_2) >= M^4 such that the following holds. Let r_0 >= r_*(M), let f have the level M with (E,Sigma), E, Sigma in (-X,0), log_2 X <= e^{M/200}, and suppose that
> 1. dist(x, Lambda_1) <= sigma M/|x| for x in E, and dist(x, Lambda_2) <= sigma M/|x| for x in Sigma, if |x| >= r_0;
> 2. |E cap [l - lambda_0/4, l + lambda_0/4]| <= cM/|l| for l in Lambda_1, and |Sigma cap [l - lambda_0/4, l + lambda_0/4]| <= cM/|l| for l in Lambda_2, if l <= -r_0.
>
> Then there are R <= C(sigma) r_0 and F with the level M/20 with (E cap (-2R,0), Sigma cap (-2R,0)) and ||F - f|| <= C(||f 1_{(-inf,-r_0)}|| + ||f^ 1_{(-inf,-r_0)}||).

> **Corollary Q1.** Let f in L^2(R), and suppose that for a sequence M -> infinity 1. and 2. hold with r_0 = r_*(M) <= exp(M^{1/2}) and (1+|E|)(1+|Sigma|) <= M^{1/4}. Then f = 0.

*Meaning.* Near a cut-and-project set the clusters may be arbitrary, as in [C6]: any number of pieces, all critical lags at all scales. (In `constructor_7.md`, `constructor_8.md` the base is arbitrary, but the clusters must have few pieces.) Condition 2. holds for critical dense chains whose mass is distributed regularly over the cells: there |E cap cell| is about K/(|l| log|l|).
Sets of this kind (Bohr sets of bounded rank) are what structure theorems of Freiman type give for almost extremal pairs in the uncertainty principle; but there the windows have a size of the order M^{1/2}, which is not covered here [heuristic]. The windows W_1, W_2 are fixed while M -> infinity. For r >= 1 this excludes every far content, even without condition 2.: Theorem T1 in `audit_hostile_811.md`, Section 3.3 (hostile auditor; read by the integrator).
r_*(M) comes only from the equidistribution of Gamma (see (3.1)). If the entries of a basis of Gamma are algebraic, it is a power of M; in general it can be larger.

*The condition on X.* It says that the norms of f and f^ on (-infinity,-X) are at most e^{-M}, where X is at most doubly exponential in M; heavier tails are not covered by the proofs below. The condition can be dropped: `audit_hostile_811.md`, Section 8.3 and Theorem T1 in Section 3.3 (hostile auditor; read by the integrator).

*The new point.* Let g in Gamma, g' in Gamma*. As x_g x_{g'} = <g,g'> - z_g . z_{g'}, we have for xi = x_{g'} + v
  e(x_g xi) = e(-z_g . z_{g'}) e(x_g v), e(t) = e^{2 pi i t}.   (1.1)
So along a progression g + j beta in Gamma the exponent is linear in j with the small slope x_beta v - z_beta . z_{g'}, if z_beta is small. Hence the local Fourier transforms at the points g + j beta are, for far rows, polynomials of low degree in j, and the coefficients of the extrapolation from j in (k,2k] to j = 0 do not depend on anything. This replaces "e(nu mu) = 1".

## 2. The local transforms

Constants $\delta',S_1,k,n$ and $\varkappa_M,\chi_D,X_D$ as in [C6], Section 2; $\Lambda'=120\,\sigma e^{97}$, $R_1$ the least power of 2 with $R_1\ge\frac{3\sigma}{\delta'}$, $C_3=\frac{26\Lambda'\sigma}{\delta'}$, $c_*(\sigma)=\frac1{440C_3}$. $C$ depends on $\sigma,\Gamma,W_1,W_2$; $C_M\le CM^C$. $\varrho_2=\max_{W_2}|z|$.
Let $w$ be the window of [C6] and $w_0(u)=w(\frac u{\lambda_0})$, so $w_0=1$ on $|u|\le\frac{\lambda_0}8$ and $w_0=0$ for $|u|\ge\frac{\lambda_0}4$. For $g\in\Gamma$, $z_g\in W_1$, $x_g\le-2r_0$ let
$$a(g,y)=\int w_0(u)f(x_g+u)e(uy)du,\qquad a_E(g,y)=\int w_0(u)(\mathbf 1_Ef)(x_g+u)e(uy)du,\qquad a_n=a-a_E .$$
The intervals $[x_g-\frac{\lambda_0}4,x_g+\frac{\lambda_0}4]$ are disjoint, so $\sum_g\|a(g,\cdot)\|^2\le1$, $\sum_g\|a_n(g,\cdot)\|^2\le e^{-2M}$. By 1. $a_E(g,\cdot)$ has its spectrum in $G_g=\{u:|u|\le\frac{1.05\sigma M}{|x_g|},x_g+u\in E\}$ (if $r_0\ge CM$).

**Lemma 1.** *For $y\ge2r_0$ there is a function $H_y$ on $\Sigma\cap[-y-\frac{2M^2}{\lambda_0},-y+\frac{2M^2}{\lambda_0}]$ with*
$$a(g,y)=\int H_y(\xi)e(x_g\xi)d\xi+\rho(g,y),\quad\int_{2r_0}^\infty\|H_y\|^2dy\le C,\quad\|H_y\|_{L^1}^2\le\frac{C_M}y\|H_y\|^2,\quad\sum_g\int_{2r_0}^\infty|\rho(g,y)|^2dy\le Ce^{-2M}.$$

*Proof.* $a(g,y)=\int\hat f(\xi)\hat w_0(-y-\xi)e(x_g\xi)d\xi$. Let $\eta\in C_c^\infty$, $\eta=1$ on $[-1,1]$, $\eta=0$ outside of $[-2,2]$, and $\hat w_0=\hat w_1+\hat w_2$, $\hat w_1(\xi)=\eta(\frac{\lambda_0\xi}{M^2})\hat w_0(\xi)$. Then $|w_1(u)|\le C(1+|u|)^{-2}$ and $|w_2(u)|\le e^{-2M}(1+|u|)^{-2}$ for large $M$. The part of $a(g,y)$ with $\hat w_2$ is $\int w_2(u)f(x_g+u)e(uy)du$; by Plancherel's theorem and because the $x_g$ are $\lambda_0$-separated, $\sum_g\int|\cdot|^2dy\le Ce^{-4M}$.
In the part with $\hat w_1$ only $|\xi+y|\le\frac{2M^2}{\lambda_0}<y$ occur, so $\xi<0$. The contribution of $\hat f\mathbf 1_{\mathbb R_-\setminus\Sigma}$ is $\int w_1(u)h(x_g+u)e(uy)du$ with $\hat h=\hat f\mathbf 1_{\mathbb R_-\setminus\Sigma}$, and again $\sum_g\int|\cdot|^2dy\le C\|h\|^2\le Ce^{-2M}$. The rest is $\int H_ye(x_g\xi)d\xi$ with $H_y(\xi)=(\hat f\mathbf 1_\Sigma)(\xi)\hat w_1(-y-\xi)$. Its $L^2$-norm is clear.
By 1. $H_y$ lives on at most $C_M$ intervals of the length $\frac{4\sigma M}y$ around points of $\Lambda_2$; this gives the bound for $\|H_y\|_{L^1}$. ∎

**Lemma 2.** *Let $c_j=\prod_{i\ne j}\frac{-i}{j-i}$, $k<i,j\le2k$. So $P(0)=\sum_jc_jP(j)$ for polynomials of degree $<k$, and $\sum_j|c_j|\le11^k$. Let $q>0$, $\beta\in\Gamma$ with $|x_\beta|\le2q$, $|z_\beta|\varrho_2\le e^{-97}$, and $y\ge\Lambda'kq$, $y\ge2r_0$. Then for all $g$ for which $g+j\beta$, $j\in\{0\}\cup(k,2k]$, are admitted in Lemma 1,*
$$\Bigl|a(g,y)-\sum_jc_ja(g+j\beta,y)\Bigr|\le|\rho(g,y)|+\sum_j|c_j||\rho(g+j\beta,y)|+4\cdot11^ke^{-3M}\|H_y\|_{L^1}.$$

*Proof.* $\sum_j|c_j|\le\sum_j\frac{(2k)^{k-1}}{(j-k-1)!(2k-j)!}=\frac{(4k)^{k-1}}{(k-1)!}\le11^k$. Let $\xi\in\Sigma$ be in the support of $H_y$, $\xi=x_{g'}+v$ with $g'\in\Gamma^*$, $z_{g'}\in W_2$, $|v|\le\frac{2\sigma M}y$. By (1.1) $e(x_{g+j\beta}\xi)=e(-z_g\cdot z_{g'}+x_gv)\,e(j\omega)$ with $\omega=x_\beta v-z_\beta\cdot z_{g'}$, $|\omega|\le\frac{4q\sigma M}{\Lambda'kq}+e^{-97}\le\frac{120\sigma}{\Lambda'}+e^{-97}=2e^{-97}$.
For $0\le j\le2k$ the function $e(j\omega)$ differs from its Taylor polynomial in $j$ of degree $<k$ by at most $\sum_{i\ge k}\frac{(4\pi k|\omega|)^i}{i!}\le2(4\pi e|\omega|)^k\le2e^{-92k}\le2e^{-3M}$; at $j=0$ there is no error. ∎

## 3. The long lags vanish at far rows

For $D\ge4r_0$ (a power of 2) let $\mathcal J_D=\{g\in\Gamma:z_g\in W_1,-4D\le x_g\le-\frac D2\}$, $X'=R_1D$, $q=\frac{X'}k$, and for $g\in\mathcal J_D$
$$\mathcal P_g=\bigl\{\beta\in\Gamma:-2q\le x_\beta\le-q,\ z_g+2kz_\beta\in W_1\bigr\}.$$
If $\beta\in\mathcal P_g$, then $z_g+jz_\beta\in W_1$ for $0\le j\le2k$, because $W_1$ is convex; $|z_\beta|\le\frac{\operatorname{diam}W_1}{2k}$, so $|z_\beta|\varrho_2\le e^{-97}$ for large $M$; and for $k<j\le2k$ the points $g+j\beta$ are admitted, with $X'\le|x_{g+j\beta}|\le4X'+4D\le5X'$.
$\mathcal P_g$ is the set of the points of $\Gamma$ in $[-2q,-q]\times\frac{W_1-z_g}{2k}$. Since $x$ is injective on $\Gamma^*$, the flow in the direction $(1,0)$ on the torus $\mathbb R^{1+r}/\Gamma$ is uniquely ergodic; so for fixed $k$ the number of these points is $\frac{q|W_1|}{(2k)^r\operatorname{covol}\Gamma}(1+o(1))$ for $q\to\infty$, uniformly in $z_g$. The same holds for $\frac{W_1-W_1}{2k}$ in place of $\frac{W_1-z_g}{2k}$. So there is $q_*(k)$ such that for $q\ge q_*(k)$
$$\#\{\beta\in\Gamma:-2q\le x_\beta\le-q,\ 2kz_\beta\in W_1-W_1\}\le C\,\#\mathcal P_g\qquad\text{for all }g\in\mathcal J_D .\tag{3.1}$$
This holds if $r_0\ge r_*(M)$; here $r_*(M)$ is defined.

**Proposition 3.** *$\sum_{D\ge4r_0}\sum_{g\in\mathcal J_D}\|X_Da(g,\cdot)\|^2_{L^2(C_3D,\infty)}\le e^{-1.8M}$.*

*Proof.* Let $b_g=a(g,\cdot)-\frac1{\#\mathcal P_g}\sum_{\beta\in\mathcal P_g}\sum_jc_ja(g+j\beta,\cdot)$. For functions $\zeta_h\in L^2$, $h\in\Gamma$, the Cauchy-Schwarz inequality gives
$$\sum_{g\in\mathcal J_D}\Bigl\|\frac1{\#\mathcal P_g}\sum_\beta\sum_jc_j\zeta_{g+j\beta}\Bigr\|^2\le11^{2k}\sum_{g\in\mathcal J_D}\frac1{\#\mathcal P_g}\sum_{\beta\in\mathcal P_g}\sum_j\|\zeta_{g+j\beta}\|^2\le Ck\,11^{2k}\sum_h\|\zeta_h\|^2,\tag{3.2}$$
the last sum over the $h$ with $z_h\in W_1$, $X'\le|x_h|\le5X'$: for given $h$ and $j$ every pair $(g,\beta)$ with $g+j\beta=h$ is determined by $\beta$, and $2kz_\beta\in W_1-W_1$; use (3.1). For $y\ge Y_2=2\Lambda'X'\ge\Lambda'kq$ Lemma 2 applies. By (3.2) with $\zeta_h=\rho(h,\cdot)$ and Lemma 1
$$\sum_{g\in\mathcal J_D}\|b_g\|^2_{L^2(Y_2,\infty)}\le C\sum_{g\in\mathcal J_D}\|\rho(g,\cdot)\|^2+Ck11^{2k}\sum_{X'\le|x_h|\le5X'}\|\rho(h,\cdot)\|^2+C_M11^{2k}e^{-6M}\int_{Y_2}^\infty\frac{\#\mathcal J_D}y\|H_y\|^2dy ,$$
all norms of $\rho$ over $(2r_0,\infty)$. As $\#\mathcal J_D\le CD$ and $\sum_{D:2\Lambda'R_1D\le y}\frac Dy\le1$, the sum over $D$ is at most $C_M11^{2k}e^{-2M}$. From here on the proof is that of Proposition 4 in [C6]: $\sum_D\sum_g\|b_g\|^2\le C_M11^{2k}$; $X_Da_E(h,\cdot)=0$ for $|x_h|\ge X'$, because its lags are $\le\frac{1.05\sigma M}{R_1D}<\frac{S_1}{2D}$;
so $X_Da(g,\cdot)=X_Db_g+\frac1{\#\mathcal P_g}\sum_\beta\sum_jc_jX_Da_n(g+j\beta,\cdot)$; use (2.1) of [C6] with $Y=Y_2$ and $Y_2+\frac{2nD}{S_1}\le(\frac{12\Lambda'\sigma}{\delta'}+\frac5{\delta'})D\le C_3D$, and (3.2) with $\zeta_h=X_Da_n(h,\cdot)$. ∎

## 4. End of the proofs

*Proof of Theorem Q.* Let $c(\sigma)=\frac14c_*(2\sigma)$, and let $D_0$ be the least power of 2 with $D_0\ge8r_0$. By 2. for $g\in\mathcal J_D$, $D\ge D_0$, the spectrum of $X_Da_E(g,\cdot)$ has a measure at most $\frac{cM}{|x_g|}\le\frac{2cM}D\le\frac{c_*(\sigma)M}D$. So the proof of Proposition 5 in [C6] gives $\sum_{D\ge D_0}\sum_{g\in\mathcal J_D}\|X_Da_E(g,\cdot)\|^2_{L^2(-1,\infty)}\le e^{-1.5M}$. There are no full cells.
As in Proposition 8 of [C6] let $f'=f$ on $(-D_0+\frac12,\infty)$, and for $g$ with $z_g\in W_1$, $-2D<x_g\le-D$, $D\ge D_0$, let $f'(x_g+u)=\varkappa_M(\frac{uD}{S_1})(\mathbf 1_Ef)(x_g+u)$ for $|u|\le\frac{\lambda_0}4$, and $f'=0$ on the rest of $(-\infty,-D_0+\frac12)$. The boundary point: let $x_1$ be the largest point of $\Lambda_1$ in $(-\infty,-D_0]$, and $P=x_1+\frac{\lambda_0}2$. No cell contains $P$, and the cells on the left of $P$ are those of the points $x_g\le-D_0$. In the definition of $f'$ the point $-D_0+\frac12$ is replaced by $P$. ($\Lambda_1$ is relatively dense, so $P$ lies in $[-2D_0,-D_0+1]$ for large $D_0$.) The set $E'$ is the corresponding part of $E$. $f-f'$ is the sum of a function of the norm $\le e^{-M}$ and of functions $g_h$ on disjoint intervals with mutual distances $\ge\frac{\lambda_0}2$, whose transforms $\beta_h$, as in [C6], satisfy $\sum\|\beta_h\|^2_{L^2(-1,\infty)}\le e^{-1.5M}$.
The kernel of $\vartheta^2(D_x)$ is at most $\frac C{\lambda_0}e^{-c|t|^{3/4}}$ for $|t|\ge\frac{\lambda_0}2$, and at most $C_M$ of the intervals meet an interval of length $M^2$; so $\|(\hat f-\hat f')\mathbf 1_{\mathbb R_-}\|\le e^{-0.59M}$ as in [C6]. Moreover $\|f'\|\le1$.
The same is done for $f'^\sharp$ and $\Sigma$, with $M_1=0.58M$, $2\sigma$ and the scheme $(\Gamma^*,W_2;\Gamma,W_1)$. (Enlarge $r_*(M)$, so that everything holds for this scheme and $M_1$ too. The cells of $\Sigma$ satisfy $|\Sigma\cap\text{cell}|\le\frac{2cM}D\le\frac{c_*(2\sigma)M_1}D$.) As in Section 9 of [C6] we get $f_2$ with the level $m=\frac M3$ with $(E',\Sigma')$, $E'\subset E$, $\Sigma'\subset\Sigma$, and hypothesis $NL(m,R)$ of [C3] for $R=4D_0$: in a cell the distances are $\le\frac{2S_1}D<\frac{\delta m}{|x|}$; points of different cells have a distance $\ge\frac{\lambda_0}2>\frac{m^3}{|x|}$, since $r_0\ge M^4$ and $M$ is large.
Theorem J of [C3] gives $F$ with the level $\frac m6\ge\frac M{20}$, and the estimate for $\|F-f\|$ follows as in [C6]; the factor 9 there comes from the full cells and does not occur here. ∎

*Proof of Corollary Q1.* Theorem Q gives $F_M$ with the level $\frac M{20}$ and sets in $(-2R,0)$, $R\le C\exp(M^{1/2})$, and $F_M\to f$ in $L^2$. Now use the proof of Theorem W in `constructor_7.md`, Section 9, with $M'=\frac M{20}$. ∎

## 5. Remarks and claim ledger

1. *Full cells.* In `constructor_9.md` cells of a lattice with $|E\cap\text{cell}|>\frac{c_*M}D$ are reached from good cells nearby. Here one would need a Remez inequality for polynomials of degree $\epsilon M$ in $1+r$ variables on the discrete set of the good points $(x_g,z_g)$, with a constant $e^{C\epsilon M}$ [not done].
2. *Unions.* Finite unions of translates of $\Lambda_1$ and $\Lambda_2$ by fixed vectors lead to factors $e(\text{const}\cdot x_g)$ in (1.1), so to exponential sums in $j$ in place of polynomials [not done].

| Claim | Status |
|---|---|
| Lemmas 1, 2, Proposition 3 | [proved], Sections 2, 3 |
| Theorem Q | [proved] from Proposition 3, the proofs of Propositions 5 and 8 in [C6] and Theorem J of [C3] |
| Corollary Q1 | [proved] from Theorem Q and Theorem 1 of `one-sided-distribution-3` (hence N134) |
| Section 5, and the remark on structure theorems in Section 1 | [heuristic], not used |

Points to check first: (i) (1.1) and Lemma 2: the coefficients $c_j$ depend neither on $y$ nor on $\beta$. (ii) $\mathcal P_g$ for $z_g$ near the boundary of $W_1$; (3.1). (iii) (3.2).

*Novelty.* No literature search was made for this text, so I claim no novelty.
