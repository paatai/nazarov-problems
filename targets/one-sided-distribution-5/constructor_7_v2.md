Curated by Paata Ivanisvili

*(Version 2, 30 December 2026: `constructor_7.md`, md5 191cdd3b493e04c51ac1acd5838c8cb6, with the corrections F2, F3, F4, F5, F6 (b), (d) of the hostile audit (`audit_hostile_67.md`). The audited version is kept unchanged.)*

# N130: separated clusters with critical lags at all scales, on an arbitrary base

Problem: N130, folder `targets/one-sided-distribution-5/`. Third constructor, 30 December 2026, seventh text. [C3] = `constructor_3.md` (audited: valid), [C6] = `constructor_6.md`. Used from there: Lemma 1 of [C6] (a short lemma, proof there), Steps 1-4 at the end of Section 7 of [C3] (one page, elementary). For Theorem W also Theorem 1 of `one-sided-distribution-3` (audited: valid; it uses N134). Everything else is proved here.

**Status: Theorems V and W PROVED (Sections 2-9). State of the checks: `AUDIT.md`, Section 10.**
Not claimed: sets with lags at all distances between M/|x| and 1, irregular distribution of the mass in a block, a power of M for all sets.

## 1. Claims

f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0), ||.|| = norm of L^2(R). A function F with ||F|| <= 1 *has the level m with (E,Sigma)* (E, Sigma in R_- measurable) if ||F 1_{R_- \ E}|| <= e^{-m} and ||F^ 1_{R_- \ Sigma}|| <= e^{-m}. Q-Q = {x-y : x, y in Q}.

**Hypothesis SC(M, R, sigma, lambda, c) (separated clusters with small difference sets).** sigma >= 1, 0 < lambda <= 1, c > 0, R >= (M/lambda)^4, lambda >= e^{-M/2}, and
1. f has the level M with (E,Sigma); E, Sigma in (-X,0), log_2(X/R) <= e^{M/400};
2. if x, y in E and |x| >= R/8, then |x-y| <= sigma M/|x| or |x-y| >= lambda;
3. for x in E, |x| >= R/8, let Q(x) = {y in E : |y-x| < lambda} (the *cluster* of x); then |Q(x)-Q(x)| <= c lambda^2/|x|;
4. 2. and 3. hold for Sigma.

(Measurability: Q-Q may be replaced by the smaller set {u : |Q cap (Q+u)| > 0}. It is open, because u -> |Q cap (Q+u)| is continuous, and it is symmetric. Only this set is used: in (3.2) alpha_t(u) = 0 if |Q cap (Q-u)| = 0 for all clusters Q of the window. So E and Sigma may be changed on null sets.)

So seen from -r, E consists of clusters of a diameter <= sigma M/r with gaps >= lambda. In a cluster *all* critical lags (distances from delta M/r to sigma M/r) may occur, at all scales r. The positions of the clusters are arbitrary: no lattice, no other structure.
If a cluster is a union of n intervals of total length l, then |Q-Q| <= 2nl. So 3. holds if 2nl <= c lambda^2/|x|.

> **Theorem V (all far parts can be deleted).** For every sigma >= 1 there are c = c(sigma) > 0, M_0 = M_0(sigma) such that the following holds. Let M >= M_0 and let SC(M,R,sigma,lambda,c) hold. There is a function a of the class C^{N-1}, N = ceil(20M), (a = 1 on (-infinity,-1.51R], a = 0 on [-1.49R,infinity), 0 <= a <= 1) such that F = (1-a(D))[(1-a)f] satisfies ||F|| <= 1, ||f-F|| <= 2||f 1_{(-inf,-R)}|| + ||f^ 1_{(-inf,-R)}||, and F has the level M/40 with (E cap (-2R,0), Sigma cap (-2R,0)).

> **Theorem W (a power of M).** Let sigma >= 1, f in L^2(R), and suppose that for a sequence M -> infinity f has the level M with sets E, Sigma in (-X,0), log_2 X <= e^{M/400}, such that for some lambda >= M^{-1/20} and r_0 = exp(M^{1/2}):
> - |x-y| <= sigma M/|x| or |x-y| >= lambda for x, y in E, |x| >= r_0, and the same for Sigma;
> - every cluster Q(x), x in E (or x in Sigma), |x| >= r_0, is a union of at most M^{1/20} intervals of total length at most M^{1/20}/(|x| log|x|);
> - (1+|E cap (-16 r_0,0)|)(1+|Sigma cap (-16 r_0,0)|) <= M^{1/4}.
>
> Then f = 0.

*Two remarks on the hypotheses.* (1) The audited version had |E| and |Sigma| in the third condition. The proof uses only the sets E_0, Sigma_0 in (-2R,0) = (-16 r_0,0). This matters: if the mass is K/i in all blocks i <= e^{M/400}, then |E| is about KM/400. (2) The condition on X says that the norms of f and f^ on (-infinity,-X) are at most e^{-M} <= (log_2 X)^{-400}. It can be dropped in both theorems: `audit_hostile_67.md`, Section 7.2 (hostile auditor; read by the integrator).

*Meaning.* In a critical dense chain the block [-2^{i+1},-2^i] has the mass K/i, that is K/(|x| log|x|) per unit length. Theorem W says: if the mass is distributed regularly among separated clusters of not too many pieces, then f = 0, even for K up to a power of M; critical lags are allowed at all scales, and the base is arbitrary. In [C6] the base was a lattice, but the mass in a block could be distributed irregularly and the clusters could have any number of pieces.
In [C3] the clusters could have any gaps down to M^3/|x|, but critical lags were forbidden.

*The idea.* Let K(t,s) be the energy density of f near the point (t,s) of the phase plane, in windows of the width CM/lambda. For fixed t it is, as a function of s, an almost periodic function whose frequencies are the lags of the clusters near t; there are about M/lambda^2 clusters in the window, so the set of these lags has a measure <= cM/|t|. For |s| >= C|t| it is a polynomial of low degree in t.
So K(t,.) is for these s a combination of functions K(t_j,.) with t_j much farther out, which have only short lags. So the long lags disappear for |s| >= C|t|, and by Lemma 1 of [C6] (a function with a small spectrum that vanishes far out is small on a half-line) for all s <= 0. Hence K(t,.) has practically no critical lags on the negative rows, although E has. The rest is the telescoping of [C3].

## 2. Conventions, bumps

$e(t)=e^{2\pi it}$; $C,c'>0$ depend only on $\sigma$; $C_M$ denotes numbers $\le CM^{C}$ (they do not depend on $\lambda$, $b$, $R$, $X$), which may change from line to line; $M\ge M_0(\sigma)$. Constants:
$$\delta'=e^{-130},\quad S_1=\delta'M,\quad N=\lceil20M\rceil,\quad b=\frac{64N}\lambda,\quad k=\lceil\tfrac M{30}\rceil,\quad\kappa=\lceil\tfrac M{100}\rceil,\quad\Lambda=120\pi e^{91}\sigma,\quad C_3=\frac{14\Lambda\sigma}{\delta'},\quad c(\sigma)=\frac1{2\cdot10^6C_3};$$
$R_1$ is the least power of 2 with $R_1\ge\frac{3\sigma}{\delta'}$; $D_i=2^iR$ ($i\ge0$).

*Letters with two meanings.* $\nu$ is a function in the proof of Lemma 4; $T_i$ are intervals and $T_t$ is a Taylor polynomial; $n$ is the number of factors in $\varkappa_M$ and, from Section 6 on, the index of a block.

*Bumps.* Let $q_0$ be the convolution of $N$ copies of $N\mathbf 1_{[-\frac1{2N},\frac1{2N}]}$ and $q=q_0/\|q_0\|$. So $q\ge0$ is even, $\operatorname{supp}q=[-\frac12,\frac12]$, $\int q^2=1$, $\|q_0\|\ge1$, $q\le N$, and $|\hat q(u)|\le|\frac{\sin(\pi u/N)}{\pi u/N}|^N$. Hence $|\hat q(u)|+|\hat q'(u)|\le CN\bigl(\frac N{\pi|u|}\bigr)^{N-1}$ for $|u|\ge N$, $\int_{|u|\ge N}|\hat q|\le e^{-10M}$, $\|\hat q\|_{L^1}\le C_M$. Let
$$\varphi(x)=\tfrac1bq(\tfrac xb)^2,\qquad\Phi_v(x)=\tfrac1bq(\tfrac xb)e(\tfrac{vx}b)\ (v\in\mathbb R),\qquad q_t(x)=b^{-1/2}q(\tfrac{x-t}b),\qquad\int q_t(x)^2dt=1 .$$
$\mathcal N=\{\varphi\}\cup\{\Phi_v:|v|\le N\}$. All these functions live on $[-\frac b2,\frac b2]$. For $\Phi'\in\mathcal N$ the transform $\hat\Phi'(u)$ is concentrated on $|u|\le\frac{2N}b=\frac\lambda{32}$ (it is $\hat q(bu-v)$, or the convolution of two such functions).

**Lemma 2 (cutting the transform of a bump).** *Let $\Phi'\in\mathcal N$. (a) Let $\eta\in C_c^\infty(\mathbb R)$ be fixed, $\eta=1$ on $[-1,1]$, $\operatorname{supp}\eta\subset[-2,2]$. Then $\Phi'=\sum_{l\ge0}\Phi'_l$ with $\hat\Phi_0'(u)=\eta(\frac ub)\hat\Phi'(u)$, $\hat\Phi'_l(u)=(\eta(\frac u{2^lb})-\eta(\frac u{2^{l-1}b}))\hat\Phi'(u)$, and $\|\Phi_0'\|_{L^1}\le C_M$, $\|\Phi_l'\|_{L^1}\le4^{-l}e^{-9M}$ for $l\ge1$.
(b) The function $\Phi'^\flat$ with $\hat\Phi'^\flat(u)=(1-\eta(\frac{4u}\lambda))\hat\Phi'(u)$ satisfies the same bounds with $\|\Phi_0'^\flat\|_{L^1}\le e^{-9M}$.*

*Proof.* $\|\Psi\|_{L^1}\le(\pi b)^{1/2}\bigl(\|\hat\Psi\|^2+(2\pi b)^{-2}\|\hat\Psi'\|^2\bigr)^{1/2}$ by the Cauchy-Schwarz inequality with the weight $1+(x/b)^2$. For $|u|\ge\frac\lambda4$ we have $b|u|\ge16N$, so $\hat\Phi'(u)$ and $\frac1b\hat\Phi'^{\,\prime}(u)$ are at most $C_M(\frac{2N}{b|u|})^{N-2}$. This gives all bounds, since $b\le e^M$ and $b|u|\ge2^{l-1}b^2$ on the support of $\hat\Phi'_l$, $l\ge1$. For $\Phi_0'$ use $\|\Phi'\|_{L^1}\le C_M$. ∎

## 3. The energy density and its two representations

For $g_1,g_2\in L^2(\mathbb R)$, $\Phi\in\{\varphi\}\cup\{\Phi_v:v\in\mathbb R\}$, $\Phi'\in\mathcal N$ let
$$K[g_1,g_2](t,s)=\int\Phi'(\xi-s)\,(\Phi(\cdot-t)g_1)^\wedge(\xi)\,\overline{\hat g_2(\xi)}\,d\xi=\iint\Phi(x-t)\hat\Phi'(x-y)g_1(x)\overline{g_2(y)}\,e(s(y-x))\,dxdy .\tag{3.1}$$

**Lemma 3.** (a) *$\iint_{\mathbb R^2}|K[g_1,g_2]|\,dtds\le C_M\|g_1\|\|g_2\|$.* (b) *The same expression with $\Phi'^\flat$ in place of $\Phi'$ is at most $e^{-8M}\|g_1\|\|g_2\|$.*

*Proof.* Split $\Phi'=\sum\Phi'_l$. In the term with $\Phi_l'$ only $y\in I_l(t)=[t-2^{l+2}b,t+2^{l+2}b]$ occur, so $g_2$ may be replaced by $g_2\mathbf 1_{I_l(t)}$. By the first formula in (3.1) $\int|\cdot|ds\le\|\Phi'_l\|_{L^1}\|\Phi(\cdot-t)g_1\|\,\|g_2\mathbf 1_{I_l(t)}\|$, and the integral over $t$ is at most
$\|\Phi'_l\|_{L^1}\,\|\Phi\|\,\|g_1\|\,(2^{l+3}b)^{1/2}\|g_2\|$. Since $\|\Phi\|^2\le\frac{C_M}b$, the sum over $l$ converges and gives (a). (b) is the same with Lemma 2(b). ∎

Let $K=K[f,f]$. For $t\le-\frac R4$ let $Q$ run through the clusters of $E$ that meet $[t-\frac b2,t+\frac b2]$, $f_Q=f\mathbf 1_Q$, and
$$A_t(s)=\sum_QK[f_Q,f_Q](t,s)=\int\alpha_t(u)e(su)du,\qquad\alpha_t(u)=\hat\Phi'(-u)\sum_Q\int\Phi(x-t)f_Q(x)\overline{f_Q(x+u)}dx .\tag{3.2}$$
By 2. the clusters are disjoint, with diameters $\le\frac{\sigma M}{|x|}\le\frac\lambda4$ and mutual distances $\ge\lambda$. (If $|x-y|<\lambda$, $|y-z|<\lambda$, then these distances are $\le\frac{\sigma M}{|x|},\frac{\sigma M}{|y|}$, so $|x-z|<\lambda$.) As $b\le10^{-3}R$, at most $\frac b\lambda+2\le\frac{1300M}{\lambda^2}$ clusters occur for one $t$. So $\alpha_t$ lives on a set $\mathcal L_t$ with
$$\mathcal L_t\subset\Bigl[-\frac{1.05\sigma M}{|t|},\frac{1.05\sigma M}{|t|}\Bigr],\qquad|\mathcal L_t|\le\frac{1350\,cM}{|t|} .\tag{3.3}$$

**Lemma 4.** *$\int_{t\le-R/4}\int_{s\in\mathbb R}|K(t,s)-A_t(s)|\,dsdt\le C_Me^{-M}$ and $\int_{t\le-R/4}\mu_tdt\le C_M$, $\mu_t:=\int_{\mathbb R}|A_t(s)|ds$.*

*Proof.* Let $\nu=f\mathbf 1_{\mathbb R_-\setminus E}$, $f_+=f\mathbf 1_{(0,\infty)}$. For $t\le-\frac R4$ only $x<0$ occur in (3.1). So $K=K[f\mathbf 1_E,f\mathbf 1_E]+K[\nu,f]+K[f\mathbf 1_E,\nu]+K[f\mathbf 1_E,f_+]$. The second and the third term are $\le C_Me^{-M}$ in $L^1$ by Lemma 3(a). In the last term $|x-y|\ge\frac R8\ge\lambda$, so $\Phi'$ may be replaced by $\Phi'^\flat$, and Lemma 3(b) applies.
$K[f\mathbf 1_E,f\mathbf 1_E]-A_t$ is the sum over the pairs $x,y$ from different clusters. On them $\hat\Phi'(x-y)=\hat\Phi'^\flat(x-y)$, and $\hat\Phi'^\flat(x-y)=0$ on the pairs from one cluster. So this difference is $K^\flat[f\mathbf 1_E,f\mathbf 1_E]$, at most $e^{-8M}$ in $L^1$. The second claim follows from Lemma 3(a). ∎

*Symmetry.* With $f^\sharp=\overline{\hat f}$ we have $\int\sigma\,\overline{\hat f}\,(\rho f)^\wedge d\xi=\int\rho f\,\overline{(\bar\sigma\hat f)^\vee}dx=\int\rho\,\overline{(f^\sharp)^\wedge}\,(\sigma f^\sharp)^\wedge dx$. So $K_f(t,s)$ with $(\Phi,\Phi')$ is $K_{f^\sharp}(s,t)$ with $(\Phi',\Phi)$. Hence for $\Phi,\Phi'\in\mathcal N$ (from now on always, except at the end of Section 7) and $s\le-\frac R4$ there are functions $B_s(t)=\int\beta_s(v)e(tv)dv$, defined by the clusters of $\Sigma$, with (3.3) and Lemma 4 with the variables exchanged: $\int_{s\le-R/4}\int_{t\in\mathbb R}|K(t,s)-B_s(t)|dtds\le C_Me^{-M}$, $\int_{s\le-R/4}\mu'_sds\le C_M$, $\mu_s'=\int|B_s(t)|dt$.

**Lemma 5.** *Let $\alpha\in L^2$ live on a set of the measure $\mu$, $A(s)=\int\alpha(u)e(su)du\in L^1$. Then $\|A\|_\infty\le\|\alpha\|_{L^1}\le\mu\|A\|_{L^1}$ and $\|A\|\le\mu^{1/2}\|A\|_{L^1}$.*

*Proof.* $\|\alpha\|_{L^1}\le\mu^{1/2}\|\alpha\|=\mu^{1/2}\|A\|\le\mu^{1/2}(\|A\|_\infty\|A\|_{L^1})^{1/2}\le\mu^{1/2}(\|\alpha\|_{L^1}\|A\|_{L^1})^{1/2}$; divide. Then $\|A\|^2\le\|A\|_\infty\|A\|_{L^1}\le\mu\|A\|_{L^1}^2$. ∎

## 4. At far rows there are no long lags

**Lemma 6.** *For $s\le-\frac R4$ there is a polynomial $P_s$ of degree $<k$ such that with $\mathcal O=\{t\le-\frac R4,\ s\le-\Lambda|t|\}$*
$$\iint_{\mathcal O}|A_t(s)-P_s(t)|\,dtds\le C_Me^{-M}.$$

*Proof.* By Lemma 4 for $(t,s)$ and for $(s,t)$ it is enough to compare $B_s(t)=\int\beta_s(v)e(tv)dv$ with $P_s(t)=\sum_{p<k}\frac{(2\pi it)^p}{p!}\int v^p\beta_s(v)dv$. If $|t|\le\frac{|s|}\Lambda$ and $|v|\le\frac{1.05\sigma M}{|s|}$, then $2\pi|tv|\le\frac{2.1\pi\sigma M}\Lambda\le ke^{-91}$. So
$|B_s(t)-P_s(t)|\le\|\beta_s\|_{L^1}\sum_{p\ge k}\frac{(ke^{-91})^p}{p!}\le2e^{-90k}\|\beta_s\|_{L^1}\le2e^{-3M}\frac{2.1\sigma M}{|s|}\mu'_s$ by Lemma 5. Integrate over $|t|\le\frac{|s|}\Lambda$ and over $s$. ∎

*Cut-off for the lags.* Let $n=\lceil2M\rceil$ and let $\varkappa_M$ be the function of [C6], Section 2: even, $0\le\varkappa_M\le1$, $\varkappa_M=1$ on $[-\frac12,\frac12]$, $\varkappa_M=0$ outside of $[-1,1]$, $\int_{|t|\ge2n}|\hat\varkappa_M|\le e^{-2M}$, $\int|\hat\varkappa_M|\le C\log M$. For $D=D_i$ and $A(s)=\int\alpha(u)e(su)du$ let $X_DA(s)=\int(1-\varkappa_M(\frac{uD}{S_1}))\alpha(u)e(su)du$.
So $X_DA$ has only lags $|u|\ge\frac{S_1}{2D}$, and $A-X_DA=A*\kappa_D$ has only lags $|u|\le\frac{S_1}D$; $\kappa_D(s)=\frac{S_1}D\hat\varkappa_M(-\frac{sS_1}D)$. Hence $\|X_DA\|_{L^1}\le C_M\|A\|_{L^1}$ and
$$\|X_DA\|_{L^1(-\infty,-Y-\frac{2nD}{S_1})}\le C_M\|A\|_{L^1(-\infty,-Y)}+e^{-2M}\|A\|_{L^1}.\tag{4.1}$$

**Proposition 7.** *Let $T_i=[-4D_i,-\frac12D_i]$. Then $\sum_{i\ge0}\int_{T_i}\int_{-\infty}^{-C_3D_i}|X_{D_i}A_t(s)|\,dsdt\le e^{-0.9M}$.*

*Proof.* Let $D=D_i$, $X'=R_1D$, $q_*=\frac{X'}k$ and $t_j^\omega=-X'-(j-1+\omega)q_*$, $1\le j\le k$, $0<\omega<1$; so $t_j^\omega\in[-2X',-X']$. Let $\ell_j^\omega$ be the Lagrange polynomials of $t_1^\omega,\dots,t_k^\omega$. For $t\in T_i$ we have $|t-t_j^\omega|\le2X'=2kq_*$, so $\sum_j|\ell_j^\omega(t)|\le\sum_j\frac{(2k)^{k-1}}{(j-1)!(k-j)!}=\frac{(4k)^{k-1}}{(k-1)!}\le11^k$.
For a function $t'\mapsto z_{t'}\in L^1$ on $[-2X',-X']$ this gives
$$\int_{T_i}\Bigl\|\int_0^1\sum_j\ell_j^\omega(t)z_{t_j^\omega}d\omega\Bigr\|_{L^1}dt\le3.5D\,11^k\,\frac1{q_*}\int_{-2X'}^{-X'}\|z_{t'}\|_{L^1}dt'\le4k\,11^k\int_{-2X'}^{-X'}\|z_{t'}\|_{L^1}dt'.\tag{4.2}$$
Let $b_t=A_t-\int_0^1\sum_j\ell_j^\omega(t)A_{t_j^\omega}d\omega$. For $s\le-Y_2$, $Y_2=2\Lambda X'$, the points $(t,s),(t_j^\omega,s)$ lie in $\mathcal O$, and the interpolation is exact for $P_s$. So $b_t(s)=(A_t(s)-P_s(t))-\int_0^1\sum_j\ell_j^\omega(t)(A_{t_j^\omega}(s)-P_s(t_j^\omega))d\omega$. By Lemma 6 and (4.2)
$\sum_i\int_{T_i}\|b_t\|_{L^1(-\infty,-Y_2)}dt\le C_M11^ke^{-M}$, because a point $t$ belongs to at most four of the $T_i$ and to one of the intervals $[-2R_1D_i,-R_1D_i)$. In the same way $\sum_i\int_{T_i}\|b_t\|_{L^1}dt\le C_M11^k$ by Lemma 4.
For $t'\in[-2X',-X']$ all lags of $A_{t'}$ are $\le\frac{1.05\sigma M}{R_1D}\le\frac{0.35\delta'M}D<\frac{S_1}{2D}$ by (3.3); so $X_DA_{t'}=0$ and $X_DA_t=X_Db_t$. Since $Y_2+\frac{2nD}{S_1}\le(\frac{12\Lambda\sigma}{\delta'}+\frac5{\delta'})D\le C_3D$, (4.1) gives the bound $C_M11^k(e^{-M}+e^{-2M})$ for the sum in the proposition, and $11^k\le e^{0.08M+3}$. ∎

## 5. No long lags at all negative rows

**Proposition 8.** *$\sum_{i\ge0}\int_{T_i}\int_{-\infty}^{10D_i}|X_{D_i}A_t(s)|\,dsdt\le e^{-0.3M}$. The same holds for $\Sigma$ and $B_s$.*

*Proof.* Lemma 1 of [C6] holds in the following form, with the same proof: if $F$ has its spectrum in a set of the measure $\mu$, $\|F\|\le B$, $\|F\|_{L^2(Y,\infty)}\le\epsilon\le B$, $Y,Z\ge0$, then $\|F\|_{L^2(-Z,\infty)}\le3e^{20(Y+Z)\mu}B^{1/10}\epsilon^{9/10}$. (Replace the interval $(-1,Y)$ in the last step by $(-Z,Y)$.)
Let $t\in T_i$, $D=D_i$, $F(y)=X_DA_t(-y)$, $\mu=|\mathcal L_t|\le\frac{2700cM}D$ by (3.3), $g_1=\|F\|_{L^1(\mathbb R)}$, $g_2=\|F\|_{L^1(C_3D,\infty)}$. By Lemma 5 $\|F\|\le\mu^{1/2}g_1$ and $\|F\|_{L^2(C_3D,\infty)}\le(\|F\|_\infty g_2)^{1/2}\le(\mu g_1g_2)^{1/2}$. For $Y=C_3D$, $Z=10D$ we have $20(Y+Z)\mu\le\frac M{30}$ by the choice of $c=c(\sigma)$, so
$$\|F\|_{L^1(-10D,C_3D)}\le((C_3+10)D)^{1/2}\,3e^{M/30}(\mu^{1/2}g_1)^{1/10}(\mu g_1g_2)^{9/20}\le e^{M/25}g_1^{11/20}g_2^{9/20},$$
since $(C_3+10)D\mu\le M$. By Hölder's inequality for the integral over $t$ and the sum over $i$, Lemma 4 and Proposition 7, the sum of these terms is at most $e^{M/25}(C_M)^{11/20}(e^{-0.9M})^{9/20}\le\frac12e^{-0.3M}$. Add the part $y>C_3D$ (Proposition 7). For $\Sigma$ use the symmetry. ∎

For $t\in T_i$ let $A_t^{(i)}=A_t-X_{D_i}A_t$. It has only lags $|u|\le\frac{S_1}{D_i}$, so it is entire, and by Lemma 5 for all $\zeta\in\mathbb C$
$$|A_t^{(i)}(\zeta)|\le\frac{2S_1}{D_i}\|A_t^{(i)}\|_{L^1}\,e^{2\pi S_1|\zeta|/D_i}\le\frac{C_M}{D_i}\,\mu_t\,e^{2\pi\delta'M|\zeta|/D_i}.\tag{5.1}$$
Let $A'=e^{120}$. On $|\zeta|\le A'D_i$ the exponential is at most $e^{0.001M}$. By Cauchy's estimates the Taylor polynomial $T_t$ of $A_t^{(i)}$ at 0 of degree $<\kappa$ satisfies
$$|A_t^{(i)}(s)-T_t(s)|\le2\Bigl(\frac{10}{A'}\Bigr)^\kappa\frac{C_M}{D_i}\mu_te^{0.001M}\le\frac{e^{-1.1M}}{D_i}\mu_t\qquad(|s|\le10D_i).\tag{5.2}$$
So on the negative rows $K(t,\cdot)$ behaves as if $E$ had no critical lags. The same for $B_s^{(i)}$, $s\in T_i$.

## 6. Telescoping

Let $X_n=[-2D_n,-D_n]$, $n\ge0$, and $\Lambda_2=\kappa11^\kappa\le e^{0.025M}$.

**Proposition 9.** *Let $\Phi,\Phi'\in\mathcal N$, $n\ge0$, $|\beta|,|\tau|\le1$, $\beta=\tau=0$ outside of $X_n$. Then $|\iint\beta(t)\tau(s)K(t,s)dtds|\le e^{-0.2M}$.*

*Proof.* For $i\ge n$ let $t_j^\omega=-2D_i-(j-1+\omega)\frac{2D_i}\kappa\in[-4D_i,-2D_i]$, $1\le j\le\kappa$, $\ell_j^\omega$ their Lagrange polynomials, $c_j^\omega=\int\beta\ell_j^\omega dt$, and let $\beta^i$ be the function on $[-4D_i,-2D_i]$ with $\int\beta^iH=\int_0^1\sum_jc_j^\omega H(t_j^\omega)d\omega$. For polynomials $H$ of degree $<\kappa$ this is $\int\beta H$.
As $|t-t_j^\omega|\le4D_i$ for $t\in X_n$, $\sum_j|\ell_j^\omega|\le\frac{(4\kappa)^{\kappa-1}}{(\kappa-1)!}\le11^\kappa$ on $X_n$. So $|\beta^i|\le11^\kappa D_n\frac\kappa{2D_i}\le\Lambda_2$ and $\int|\beta^i|\le11^\kappa D_n$. In the same way $\tau^i$. Let $\mathcal I(\beta,\tau)=\iint\beta(t)\tau(s)K(t,s)dtds$. We go along
$$\mathcal I(\beta,\tau),\ \mathcal I(\beta,\tau^n),\ \mathcal I(\beta^n,\tau^n),\ \mathcal I(\beta^n,\tau^{n+1}),\ \mathcal I(\beta^{n+1},\tau^{n+1}),\ \dots$$
*A step in $s$.* The first density $\rho$ is $\beta$ (then $i:=n$) or $\beta^i$; it lives on $T_i$ and $|\rho|\le\Lambda_2$. The second one changes by $\tau_*\in\{\tau-\tau^n,\ \tau^i-\tau^{i+1}\}$; $\tau_*$ lives on $[-8D_i,0]$, $|\tau_*|\le2\Lambda_2$, $\int|\tau_*|\le2\cdot11^\kappa D_n$, and $\int\tau_*P=0$ for polynomials of degree $<\kappa$. By Lemma 4 and Proposition 8
$$\Bigl|\iint\rho\tau_*K-\iint\rho(t)\tau_*(s)A_t^{(i)}(s)\,dsdt\Bigr|\le2\Lambda_2^2\,(C_Me^{-M}+e^{-0.3M}).$$
In the last integral $A_t^{(i)}$ may be replaced by $A_t^{(i)}-T_t$; by (5.2) and $\int\mu_tdt\le C_M$ it is at most $\Lambda_2\cdot2\cdot11^\kappa D_n\frac{e^{-1.1M}}{D_i}C_M\le e^{-M}$. So the step costs at most $e^{-0.24M}$.
*A step in $t$* is the same with the variables exchanged: the second density is $\tau^i$, it lives on $T_i$, the first one changes by $\beta-\beta^n$ ($i=n$) or $\beta^{i-1}-\beta^i$, and one uses $B_s^{(i)}$.
*The end.* If $2D_i\ge X+b$, then no cluster of $E$ meets $[t-\frac b2,t+\frac b2]$ for $t\le-2D_i$; so $A_t=0$ there and $|\mathcal I(\beta^i,\tau^i)|\le\Lambda_2^2C_Me^{-M}$ by Lemma 4. The number of steps is at most $2\log_2^+\frac XR+8\le e^{M/300}$. The sum of all errors is at most $e^{-0.2M}$. ∎

## 7. The far columns have no energy at the rows $|\xi|\le8D_n$

**Proposition 10.** *Let $\Phi,\Phi'\in\mathcal N$, $n\ge0$, $D=D_n$. Then $\int_{X_n}\int_{-10D}^{10D}|A_t(s)|\,dsdt\le e^{-0.1M}$.*

*Proof.* Let $s_j^\omega=-D-(j-1+\omega)\frac D\kappa\in X_n$. For $|s|\le10D$ we have $|s-s_j^\omega|\le12D$, so their Lagrange polynomials satisfy $\sum_j|\ell_j^\omega(s)|\le\frac{(24\kappa)^{\kappa-1}}{(\kappa-1)!}\le66^\kappa$. So for every $s$ with $|s|\le10D$ there is a density $\tau_s$ on $X_n$, $|\tau_s|\le66^\kappa\frac\kappa D$, with $P(s)=\int\tau_sP$ for all polynomials of degree $<\kappa$. By (5.2)
$|A_t^{(n)}(s)-\int\tau_s(s')A_t^{(n)}(s')ds'|\le(1+\kappa66^\kappa)\frac{e^{-1.1M}}D\mu_t$ for $t\in X_n$. For fixed $s$ choose $\beta$, $|\beta|=1$ on $X_n$, with $\int_{X_n}|\int\tau_s(s')A_t^{(n)}(s')ds'|dt=\iint\beta(t)\tau_s(s')A_t^{(n)}(s')ds'dt$. By Proposition 9, Lemma 4 and Proposition 8 this is at most $66^\kappa\frac\kappa D(e^{-0.2M}+C_Me^{-M}+e^{-0.3M})$. As $66^\kappa\le e^{0.042M+5}$,
$$\int_{X_n}|A_t^{(n)}(s)|dt\le\frac{e^{-0.15M}}D\qquad(|s|\le10D).$$
Integrate over $s$ and add $X_DA_t$ (Proposition 8). ∎

For $t\le-\frac R4$ let $\mathfrak G(t,\xi)=\sum_Q|(q_tf_Q)^\wedge(\xi)|^2\ge0$ (clusters of $E$).

**Proposition 11.** *$\int_{X_n}\int_{-8D_n}^{8D_n}\mathfrak G(t,\xi)\,d\xi dt\le e^{-0.09M}$.*

*Proof.* From $q_t(y)=b^{-1/2}\int\hat q(v)e(\frac{v(y-t)}b)dv$ we get $q_t(x)q_t(y)=\int\hat q(v)\Phi_v(x-t)e(\frac{v(y-x)}b)dv$. So
$$\mathfrak G(t,\xi)=\int\hat q(v)\,m_t^v\bigl(\xi+\tfrac vb\bigr)dv,\qquad m_t^v(\xi)=\sum_Q(\Phi_v(\cdot-t)f_Q)^\wedge(\xi)\overline{\hat f_Q(\xi)},$$
and $\int\varphi(\xi-s)\mathfrak G(t,\xi)d\xi=\int\hat q(v)A_t^v(s+\frac vb)dv$, where $A_t^v$ is the function (3.2) for $\Phi=\Phi_v$, $\Phi'=\varphi$. For $|v|\le N$ we have $|\frac vb|\le1$, and Proposition 10 applies to $A_t^v$. For $|v|>N$ we use $\iint|A_t^v|\le C_M$ (Lemma 4 holds for $\Phi_v$ with any real $v$) and $\int_{|v|>N}|\hat q|\le e^{-10M}$. So
$\int_{X_n}\int_{-9D}^{9D}\int\varphi(\xi-s)\mathfrak G(t,\xi)d\xi dsdt\le C_Me^{-0.1M}$. As $\mathfrak G\ge0$ and $\varphi$ is a probability density on $[-\frac b2,\frac b2]$, $b\le D$, the claim follows. ∎

## 8. End of the proof of Theorem V

For $p\in[R,\frac32R]$ let $a_p=\mathbf 1_{(-\infty,-p]}*\varphi$; so $a_p(x)=\int_{-\infty}^{-p}q_t(x)^2dt$.

**Proposition 12.** *$\|(a_pf)^\wedge\mathbf 1_{[-3R,3R]}\|\le e^{-0.03M}$ and $\|(a_p(D)f)\mathbf 1_{[-3R,3R]}\|\le e^{-0.03M}$.*

*Proof.* The second bound is the first one for $f^\sharp$. $a_pf=a_pf\mathbf 1_{\mathbb R_-\setminus E}+\sum_{n\ge0}\chi_nf\mathbf 1_E$ with $\chi_n=\int_{[-2D_n,-D_n)\cap(-\infty,-p]}q_t^2dt$. The first term is at most $e^{-M}$. Only $n$ with $D_n\le X+b$ occur, at most $e^{M/390}$. Fix $n$, $D=D_n$, $u_Q=\chi_nf_Q$.
(i) *Cross terms.* Let $k_*\ge0$, $\int k_*=1$, $\hat k_*(x)=0$ for $|x|\ge\lambda$, $\int_{|\xi|\ge0.3D}k_*\le Ce^{-c(\lambda D)^{3/4}}\le e^{-2M}$ (a multiple of $|\hat\omega(\lambda\xi)|^2$, $\omega$ smooth of the Gevrey class $\frac43$ with a small support; $\lambda D\ge M^4$), and $\phi_*=2\cdot\mathbf 1_{[-7.4D,7.4D]}*k_*$. Then $\phi_*\ge1$ on $[-7D,7D]$, $\phi_*\le2$, and $\phi_*\le2e^{-2M}$ outside of $[-7.7D,7.7D]$.
Different clusters have distances $\ge\lambda$, so $\int\phi_*\hat u_Q\overline{\hat u_{Q'}}=0$ for $Q\ne Q'$, and $\int_{-7D}^{7D}|\sum\hat u_Q|^2\le2\int_{-7.7D}^{7.7D}\sum|\hat u_Q|^2d\xi+2e^{-2M}$.
(ii) $\hat u_Q=\int\hat q_t*(q_tf_Q)^\wedge dt$, where for fixed $Q$ only $t$ in an interval of length $\le2b$ contribute; $|\hat q_t(\eta)|=b^{1/2}|\hat q(b\eta)|$ has the integral $\le C_Mb^{-1/2}$, and the part $|\eta|\ge\frac D4$ of this integral is $\le b^{-1/2}e^{-10M}$. So $|\hat u_Q|^2\le2b\int C_Mb^{-1/2}(|\hat q_t|*|(q_tf_Q)^\wedge|^2)dt$, and
$\int_{-7.7D}^{7.7D}\sum|\hat u_Q|^2\le C_M\int_{X_n}\int_{-8D}^{8D}\mathfrak G+C_Me^{-10M}\le e^{-0.085M}$, because $\iint\mathfrak G\le\sum\|f_Q\|^2\le1$.
So $\|(\chi_nf\mathbf 1_E)^\wedge\|_{L^2(-7D,7D)}\le e^{-0.04M}$, and $[-3R,3R]\subset[-7D_n,7D_n]$. Sum over $n$. ∎

*Proof of Theorem V.* Let $a=a_{3R/2}$. By Lemma 2 $\varphi=\varphi'+\varphi''$, where $\hat\varphi'$ vanishes outside of $[-\frac\lambda2,\frac\lambda2]$, $\|\varphi'\|_{L^1}\le2$, $\|\varphi''\|_{L^1}\le e^{-8M}$. So $a_p(D)$ has, up to an operator of the norm $e^{-8M}$, a kernel that vanishes for $|x-y|\ge\frac\lambda2$, and the multiplication by $a_p$ moves frequencies by at most $\frac\lambda2$, up to $e^{-8M}$; the same for $\mathbf 1_J*\varphi$, $J$ an interval.
Steps 1-4 of the proof of Theorem J in [C3], Section 7, use only this locality (there with $g_0$ in place of $\frac\lambda2$, $b_0$ in place of $b$, both $\le\frac R{100}$), the bounds of Proposition 8 there (here Proposition 12, $\eta=e^{-0.03M}$) and $\|f\mathbf 1_{\mathbb R_-\setminus E}\|,\|\hat f\mathbf 1_{\mathbb R_-\setminus\Sigma}\|\le e^{-M}$. They give $\|F\|\le1$, the bound for $\|f-F\|$, and the level $e^{-M}+5\eta\le e^{-M/40}$ with $(E\cap(-2R,0),\Sigma\cap(-2R,0))$. ∎

## 9. Proof of Theorem W

We may assume $\lambda\le1$. Indeed, let $\lambda>1$. For large $M$ and $|x|\ge r_0$ we have $\frac{\sigma M}{|x|}<1<\lambda$, so by the first hypothesis no point $y$ of the set satisfies $\frac{\sigma M}{|x|}<|x-y|<\lambda$. Hence the first hypothesis and all clusters $Q(x)$ remain the same if $\lambda$ is replaced by 1.
Let $M$ be large and in the sequence, $R=8r_0$, $M'=\frac M{40}$. SC$(M,R,\sigma,\lambda,c(\sigma))$ holds: for $|x|\ge r_0$ we have $\log|x|\ge M^{1/2}$, so $|Q(x)-Q(x)|\le2M^{1/20}\frac{M^{1/20}}{|x|\log|x|}\le\frac{2M^{-2/5}}{|x|}\le\frac{c(\sigma)M^{-1/10}}{|x|}\le\frac{c(\sigma)\lambda^2}{|x|}$, and $R\ge(M/\lambda)^4$.
Theorem V gives $F_M$ with the level $M'$ with $E_0,\Sigma_0\subset(-2R,0)$, and $F_M\to f$ in $L^2$ for $M\to\infty$, because $R\to\infty$. We use Theorem 1 of `one-sided-distribution-3`, condition (T1), as in `constructor.md`, Section 8, where it is quoted: with $a_1=1+|E_0|$, $b_1=|\Sigma_0|+\log M$ and $J=6+2M^{1/2}$ (which is at least 1 plus the number of the $i\ge0$ with $2^ia_1<2R$) the conditions are $J\log(2+M')\le c_0M'$ and
$J\,a_1b_1\log^2(2+M')\le c_0M'$. They hold for large $M$, since $a_1b_1\le(1+\log M)M^{1/4}$. So there are $w_M$ with $0\le w_M\le1$, $w_M\ge1-e^{-c_1M'}$ for $|x|\le\frac{c_1M'}{b_1}$, and $\int_{-b_1}^{b_1}|(w_MF_M)^\wedge|^2\le e^{-2c_1M'}$. Here $b_1\to\infty$ and $\frac{M'}{b_1}\to\infty$. So $w_MF_M\to f$ in $L^2$ and $\hat f=0$ on every bounded interval. Hence $f=0$. ∎

## 10. Remarks

1. *Irregular distribution.* If 3. of SC fails for a few clusters only, one can use the sampling lemma of [C6] (Section 7 there) for $B_s(t)$: at the rows $|s|\ge c|t|$ the function $K(t,\cdot)$ of a window with too large lag set is a combination of those of the good windows nearby. This needs that in every interval of the length about $D/M$ in the block of $D$ the good windows prevail [sketch, not worked out]. Near a lattice [C6] needs less.
2. *What remains.* Lags in the gap $(\sigma M/|x|,\lambda)$. If clusters of all sizes between $M/|x|$ and 1 occur, the window has to be wider than $M/\lambda$, and the lag set of a window becomes too large for Lemma 1 of [C6].
3. *Check of the hypotheses with examples.* For $(x^2-(2\pi)^{-2}\frac{d^2}{dx^2})^{-s}\sum\delta_n$ one has $|Q(x)-Q(x)|\approx\frac M{|x|}$: 3. fails by the factor $M$, and indeed the content decreases at all scales. For regularized combs (constant content, then a sudden end) 3. fails at the last scales.

## 11. Claim ledger, points for an auditor

| Claim | Status |
|---|---|
| Lemmas 2-6, Propositions 7-12 | [proved], Sections 2-8; Proposition 8 uses Lemma 1 of [C6] |
| Theorem V | [proved] from Proposition 12 and Steps 1-4 in [C3], Section 7 |
| Theorem W | [proved] from Theorem V and Theorem 1 of `one-sided-distribution-3` (hence N134) |
| Section 10 | [sketch], [heuristic]; not used |

Points to check first: (i) Lemma 4: the representation by the clusters of $E$ holds for *all* real $s$, with an error $e^{-M}$ in $L^1(dtds)$. (ii) Proposition 8: the use of Lemma 5 makes the estimate independent of $D$ (all norms are $L^1$ in $t$); the bound is needed for $s\le10D$, not only for $s\le0$. (iii) (3.3): the number of the clusters in one window. (iv) Proposition 9: only the negative rows and columns are used.
(v) Proposition 7: the far nodes have only short lags.

*Novelty.* No literature search was made for this text, so I claim no novelty.
