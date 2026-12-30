Curated by Paata Ivanisvili

*(Version 2, 30 December 2026: `constructor_5.md`, md5 e8ada2cc9aaaa56e780ccc677b1c30d1, with the corrections S1, S2 of the hostile audit (`audit_hostile_5.md`). The audited version is kept unchanged. The conditions on X in Theorems P, Q and Corollary R are superfluous: Section 4, D1, of that audit.)*

# N130: a power of M critical scales are necessary (deletion of far parts with an additive loss)

Problem: N130, folder `targets/one-sided-distribution-5/`. Third constructor, 30 December 2026, fifth text. It sharpens `constructor_3.md` (called [C3]) and `constructor_4.md`: there every deletion of a far part costs a constant *factor* of the level M, here it costs only an additive term O(k), k << M. Proofs that are the same as in [C3] are quoted from there; everything else is written out.

**Status: Theorems P, Q and Corollary R PROVED (Sections 2-8). State of the checks: `AUDIT.md`.** Theorem P uses only [C3], Lemma 1, formula (6.1) and the last steps of the proof of Theorem J there (all of them elementary). Theorem Q and Corollary R use Section 6 and Theorem 1 of `targets/one-sided-distribution-3/constructor_A.md`, called [3A] (audited: valid; depends on N134).
Not claimed: questions (a), (b), (c) in general.

## 1. Claims

f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0), ||.|| = norm of L^2(R). A function F with ||F|| <= 1 *has the level m with (E,Sigma)* (E, Sigma in R_- measurable) if ||F 1_{R_- \ E}|| <= e^{-m} and ||F^ 1_{R_- \ Sigma}|| <= e^{-m}.
A >= 1 is a large absolute constant, fixed in Section 2; delta_1 := 10^{-6}/A.

> **Theorem P (deletion with an additive loss).** There is an absolute constant M_0 such that the following holds. Let M >= M_0, M^{-1} log^4 M <= omega <= delta_1 M, k = ceil((A omega M)^{1/2}), h = ceil(M/(9k))+2, r_0 >= M^3, R = 4^h r_0. Let f have the level M with (E,Sigma), let E, Sigma in (-X,0), log_2(X/r_0) <= e^{k/2}, and suppose that
>   there are no x, y in E and no x, y in Sigma with |x| >= r_0/4 and omega/|x| <= |x-y| <= M^3/|x|.   (1.1)
> Let a be the smooth function (7.1) (a = 1 on (-infinity,-1.51R], a = 0 on [-1.49R,infinity), 0 <= a <= 1). Then F = (1-a(D))[(1-a)f] satisfies ||F|| <= 1, ||f-F|| <= 2||f 1_{(-inf,-R)}|| + ||f^ 1_{(-inf,-R)}||, and F has the level M-35k with (E cap (-2R,0), Sigma cap (-2R,0)).

**Critical scales.** Let c_Q > 0 be a small absolute constant. For M >= 1 and an integer N >= 0 an integer i with 2^i >= M^3 is called *N-critical* (for E, Sigma, M) if there are x, y in E, or x, y in Sigma, with
  2^i <= |x| < 2^{i+1} and c_Q M/((N+1)^2 |x|) <= |x-y| <= M^3/|x|.

> **Theorem Q.** Let f in L^2(R), ||f|| <= 1, and suppose that for a sequence M -> infinity there are an integer N >= 0 and E, Sigma in (-X,0), log_2 X <= e^{M^{1/2}}, such that f has the level M with (E,Sigma), all N-critical scales are contained in a union of N non-empty disjoint intervals of integers with J elements altogether (J := 0 if N = 0), and
>   (N+1)^2 (J+(N+1)^2) (1+|E|)(1+|Sigma|) <= M/log^5 M.   (1.2)
> Then f = 0.

> **Corollary R.** Let 0 < theta < 1 and let f in L^2(R), f not 0, ||f|| <= 1. There is M_f such that for all M >= M_f and all E, Sigma in (-X,0), log_2 X <= e^{M^{1/2}}, for which f has the level M with (E,Sigma) and (1+|E|)(1+|Sigma|) <= M^{1-theta}, there are at least M^{theta/4}/log^2 M integers i with 2^i >= M^3 such that E or Sigma contains x, y with
>   2^i <= |x| < 2^{i+1}, c_Q M^{1-theta/2}/|x| <= |x-y| <= M^3/|x|.

*Meaning.* `constructor_4.md` has c log M such scales. So a counterexample to question (c) (with the mild tail condition) must create new pairs of points at the critical distance at a power of M different dyadic scales. In Theorem Q N groups of critical scales are allowed for every N up to a power of M.

## 2. Conventions and parameters

$C,c>0$ are absolute constants that do **not** depend on $A$; $C_A$ may depend on $A$. (Letters with two meanings: $\omega$ is the parameter of Theorem P and, in the proof at the end of Section 7, a cut-off; $\omega'$ is an integration variable; $H$ is a function in Sections 4-6, an integer in Section 8 and a height in [3A].) $e(t)=e^{2\pi it}$. $q,\varkappa$ are the smooth functions of [C3], Section 2 (Gevrey class of order $\frac43$, so $|\hat q(u)|+|\hat q'(u)|\le Ce^{-c|u|^{3/4}}$; $\operatorname{supp}q\subset[-\frac12,\frac12]$, $q\ge0$ even, $\int q^2=1$).

$C_5=113$, $A=e^{C_5+60}$, $M\ge M_0$, $M^{-1}\log^4M\le\omega\le\delta_1M$, $k=\lceil(A\omega M)^{1/2}\rceil$, $\Lambda=30^k$. So $\log^2M\le k\le\frac M{900}$, and $C,C_A\le e^{k/10}$ for all constants below, if $M_0$ is large. For $i=0,1,2,\dots$
$$D_i=2^ir_0,\quad b_i=\frac{D_i}M,\quad g_i=\frac{M^3}{16D_i},\quad w_i=\frac{4\omega}{D_i},\quad Y_i=[-9D_i,-\tfrac12D_i],\quad Y_i^+=[-10D_i,-\tfrac14D_i],\quad Z_i=[-8.9D_i,-0.55D_i].$$
As $D_i\ge r_0\ge M^3$: $b_jg_i\ge\frac{M^2}{32}$ for $j\ge i-1$, $4w_i<g_i\le\frac1{16}$, $w_i\le b_i$, $b_iD_i\ge M^5$.

$\varphi_i(x)=\frac1{b_i}q(\frac x{b_i})^2$, $\Phi_{i,v}(x)=\frac1{b_i}q(\frac x{b_i})e(\frac{vx}{b_i})$ for $|v|\le V:=2^{-10}M^2$; $\mathcal N_i$ is the set of these functions.

**Lemma 1 (locality).** *Let $\Phi\in\mathcal N_j$, $g\ge\frac{M^2}{128b_j}$, $\sigma=\sigma_1*\Phi$, $|\sigma_1|\le1$. Then $\sigma=\sigma'+\sigma''$, $|\sigma'|\le C$, $|\sigma''|\le e^{-3M}$, and the operator $\sigma'(D)$ has a kernel that vanishes for $|x-y|\ge g$.* (Proof: [C3], Lemma 1, with $V=2^{-10}M^2$; $b_jg\ge\frac{M^2}{128}$ gives $Ce^{-c(b_jg)^{3/4}}(1+b_jg)\le e^{-3M}$.)

In particular one can take $g=\frac1{128}$ for all $j\ge0$, since $\frac{M^2}{128b_j}=\frac{M^3}{128D_j}\le\frac1{128}$. By the exchange of $x$ and $\xi$: *the multiplication by a function $\rho=\rho_1*\Phi$ moves frequencies by less than $\frac1{128}$, up to an operator of the norm $e^{-3M}$.*

**The content.** For $r\ge\frac{r_0}4$ let $\mathcal S(r)$ be the set of all functions $\rho=\rho_1*\Phi$ with $|\rho_1|\le1$, $\Phi\in\bigcup_{j\ge0}\mathcal N_j$ and $\operatorname{supp}\rho\subset(-\infty,-r]$, and let
$$c(r)=e^{-M}+\sup\bigl\{\|\sigma(D)(\rho f)\|,\ \|\rho\,\sigma(D)f\|\ :\ \rho,\sigma\in\mathcal S(r)\bigr\}.$$
So $e^{-M}\le c(r)\le C$, and $c$ is nonincreasing. Let $f^\sharp=\overline{\hat f}$. Since $(f^\sharp)^\wedge=\overline f$, we have $\|\sigma(D)(\rho f^\sharp)\|=\|\bar\sigma\,\bar\rho(D)f\|$; so $c(r)$ and all hypotheses are invariant under $(f,E,\Sigma)\mapsto(f^\sharp,\Sigma,E)$.

**The form.** $\mathfrak B(\rho,\sigma)=\int\rho f\,\overline{\bar\sigma(D)f}\,dx=\int\sigma\overline{\hat f}(\rho f)^\wedge d\xi$; $\mathfrak B_f(\rho,\sigma)=\mathfrak B_{f^\sharp}(\sigma,\rho)$.

**Clusters.** Let $x\in E\cap Y_i^+$, $y\in E$. As $\frac{D_i}4\le|x|\le10D_i$, (1.1) gives $|x-y|<w_i$ or $|x-y|>g_i$. Since $2w_i<g_i$, $|x-x'|<w_i$ is an equivalence relation on $E\cap Y_i^+$. Its classes $Q_1,Q_2,\dots$ are the *clusters of the scale $i$*; there are finitely many, they have diameters $\le w_i$ and mutual distances $\ge g_i$. Let $f_m=f\mathbf 1_{Q_m}$. If $x\in Q_m\cap Y_i$, $y\in E$ and $|x-y|\le g_i$, then $y\in Q_m$.
Let $\tilde\rho_i=\mathbf 1_{[-9.5D_i,-0.4D_i]}*\varphi_i$. Then $\tilde\rho_i\in\mathcal S(\frac{D_i}4)$, $\operatorname{supp}\tilde\rho_i\subset Y_i^+$, and $\tilde\rho_i=1$ on all clusters that meet $Y_i$. For $\rho$ with $\operatorname{supp}\rho\subset Y_i$ let
$$m_\rho(\zeta)=\sum_m(\rho f_m)^\wedge(\zeta)\,\overline{\hat f_m(\bar\zeta)},\qquad\zeta\in\mathbb C .$$

## 3. The noise is relative to the content

**Lemma 2.** *Let $i\ge0$, $\frac{r_0}4\le r\le\frac{D_i}4$. Let $\rho=\rho_1*\Phi$ with $|\rho_1|\le1$, $\Phi\in\bigcup_j\mathcal N_j$, $\operatorname{supp}\rho\subset Y_i$, and $\sigma=\sigma_1*\Phi'$ with $|\sigma_1|\le1$, $\Phi'\in\mathcal N_j$, $j\ge\max(i-1,0)$, $\operatorname{supp}\sigma\subset(-\infty,-r]$. Then*
$$\Bigl|\mathfrak B(\rho,\sigma)-\int_{\mathbb R}\sigma\,m_\rho\,d\xi\Bigr|\le C\,e^{-M}c(r).$$

*Proof.* Let $\bar\sigma=s'+s''$ be the decomposition of Lemma 1 for $g=g_i$ (possible, since $b_jg_i\ge\frac{M^2}{32}$), $S=s'(D)$. Replacing $\bar\sigma(D)$ by $S$ costs $\le Ce^{-3M}$. In $\int\rho f\,\overline{Sf}$ only $f(x),f(y)$ with $x\in\operatorname{supp}\rho$, $|x-y|<g_i$ occur, so $x,y<0$. Let $\nu=f\mathbf 1_{\mathbb R_-\setminus E}$, $\|\nu\|\le e^{-M}$.

*First factor.* $|\int\rho\nu\,\overline{Sf}|\le C\|\nu\|\,\|\mathbf 1_{\operatorname{supp}\rho}Sf\|\le Ce^{-M}\bigl(\|\tilde\rho_i\bar\sigma(D)f\|+e^{-3M}\bigr)\le Ce^{-M}c(r)$, because $\tilde\rho_i=1$ on $Y_i$ and $\tilde\rho_i,\bar\sigma\in\mathcal S(r)$.

*Second factor.* $|\int\rho f\mathbf 1_E\,\overline{S\nu}|\le\|\nu\|\,\|S^*(\rho f\mathbf 1_E)\|$, and $S^*$ is $\sigma(D)$ up to $e^{-3M}$. So this is at most $e^{-M}\bigl(\|\sigma(D)(\rho f)\|+C\|\rho\nu\|+Ce^{-3M}\bigr)\le Ce^{-M}c(r)$, since $c(r)\ge e^{-M}$.

Hence $\mathfrak B(\rho,\sigma)=\int\rho f\mathbf 1_E\overline{S(f\mathbf 1_E)}+O(e^{-M}c(r))=\sum_m\int\rho f_m\overline{Sf_m}+O(e^{-M}c(r))$, because for $x\in Q_m\cap\operatorname{supp}\rho$ all $y\in E$ with $|x-y|<g_i$ belong to $Q_m$ (Section 2), and all points of $Q_m$ satisfy $|x-y|<w_i<g_i$. Going back from $S$ to $\bar\sigma(D)$ costs
$Ce^{-3M}\sum\|f_m\|^2\le Ce^{-3M}$, and $\int\rho f_m\overline{\bar\sigma(D)f_m}=\int\sigma(\rho f_m)^\wedge\overline{\hat f_m}d\xi$. ∎

**Lemma 3 (the clusters have a small energy on a slit).** *Let $i,r$ be as in Lemma 2, and let $\chi=\rho$ be as in Lemma 2 or $\chi=\tilde\rho_i$. Then $\sum_m\int_{-\infty}^{-0.6D_i}|(\chi f_m)^\wedge|^2d\xi\le C\,c(r)^2$.*

*Proof.* Let $\sigma=\mathbf 1_{(-\infty,-0.55D_i]}*\varphi_i$; it belongs to $\mathcal S(r)$, $0\le\sigma\le1$, and $\sigma=1$ on $(-\infty,-0.6D_i]$. By Lemma 1 with $g=\frac{g_i}2$ ($b_i\frac{g_i}2=\frac{M^2}{32}$) the operator $\sigma(D)^2$ has, up to an operator of the norm $Ce^{-3M}$, a kernel that vanishes for $|x-y|\ge g_i$. The functions $u_m=\chi f_m$ live on different clusters. So
$\sum_m\|\sigma(D)u_m\|^2\le\|\sigma(D)\sum_mu_m\|^2+Ce^{-3M}$. As $\operatorname{supp}\chi\subset Y_i^+$, $\sum_mu_m=\chi f\mathbf 1_E=\chi f-\chi\nu$. So $\|\sigma(D)\sum u_m\|\le c(r)+Ce^{-M}\le Cc(r)$. ∎

## 4. The growth is relative to the content

**Lemma 4 (harmonic measure in a slit disc).** *Let $s>0$, $T\ge10$, $\rho_0\ge20Ts$, $\theta=2.3(\frac{Ts}{\rho_0})^{1/2}$. Let $p$ be entire, $|p(\zeta)|^2\le W$ for $|\zeta|\le\rho_0$, and $e^2=\int_{-\infty}^{-s}|p|^2d\xi$. Then for $|\zeta|\le Ts$*
$$|p(\zeta)|^2\le K+K^{1-\theta}W^\theta,\qquad K=C\,T^{3/2}\,\frac{e^2}s .$$

*Proof.* For $t\in[s,2s]$ let $\Omega_t=\{|z|<\rho_0\}\setminus(-\rho_0,-t]$, and let $\omega^t_z$ be its harmonic measure. (i) *The circle.* Let $|z|\le(T+\frac18)s$. The disc $|z'+t|<\frac{\rho_0}2$ is contained in $|z'|<\rho_0$. So the harmonic measure of the circle $|z'|=\rho_0$ at $z$ is at most that of $\{|z'+t|=\frac{\rho_0}2\}$ in the disc $|z'+t|<\frac{\rho_0}2$ without the slit.
With the map $z'\mapsto(\frac{2(z'+t)}{\rho_0})^{1/2}$ onto a half-disc this is at most $\frac4\pi\arctan\bigl(\frac{2|z+t|}{\rho_0}\bigr)^{1/2}\le\frac4\pi\bigl(\frac{3Ts}{\rho_0}\bigr)^{1/2}\le\theta$, because $|z+t|\le(T+2.2)s\le1.5Ts$. (In the half-disc $\{|z|<1,\operatorname{Im}z>0\}$ the harmonic measure of the half-circle is
$\frac2\pi\arg\frac{1+z}{1-z}=\frac2\pi\arctan\frac{2\operatorname{Im}z}{1-|z|^2}\le\frac4\pi\arctan|z|$.)
(ii) *The slit.* On the slit $\omega^t_z$ is at most the harmonic measure of $\mathbb C\setminus(-\infty,-t]$. With $(z+t)^{1/2}=\alpha+iv$, $\alpha>0$, its density at $\xi=-t-\eta^2$, $\eta>0$, is $\frac1{2\pi\eta}\sum_\pm\frac{\alpha}{\alpha^2+(v\mp\eta)^2}$. Let $\mathcal D$ be the disc of radius $\frac s8$ around $\zeta$, $|\zeta|\le Ts$.
In the variable $\alpha+iv$ we have $dA(z)=4(\alpha^2+v^2)d\alpha\,dv$ and $\alpha^2+v^2\le(T+2.2)s$; so the integral of the density over $\mathcal D$ is at most $\frac1{2\pi\eta}\cdot2\cdot\pi\cdot4((T+2.2)s)^{3/2}\le\frac{C(Ts)^{3/2}}{|\xi+t|^{1/2}}$. The average over $z\in\mathcal D$ and over $t\in[s,2s]$ is at most $\frac C{s^2}(Ts)^{3/2}\cdot\frac1s\int_{[s,2s],t<|\xi|}\frac{dt}{(|\xi|-t)^{1/2}}\le\frac{CT^{3/2}}s$.
(iii) For $z\in\mathcal D$ outside of the slit let $\theta'\le\theta$ be the harmonic measure of the circle and $I=\int_{\rm slit}|p|^2d\omega^t_z$. Since $\log|p|^2$ is subharmonic, Jensen's inequality gives $|p(z)|^2\le(\frac I{1-\theta'})^{1-\theta'}W^{\theta'}\le3I+(3I)^{1-\theta}W^\theta$ (note $\theta\le0.52$; if $W\le3I$ use the first term, otherwise the monotonicity in $\theta'$).
$|p|^2$ is subharmonic, so $|p(\zeta)|^2$ is at most the average of $|p(z)|^2$ over $z\in\mathcal D$, and also over $t$. As $x\mapsto x^{1-\theta}$ is concave, the claim follows from (ii). ∎

**Lemma 5 (growth).** *Let $i,r,\rho$ be as in Lemma 2. Then $|m_\rho(\zeta)|\le\frac{C_A}{D_i}\,e^{C_5k}\,c(r)^2$ for $|\zeta|\le3AD_i$.*

*Proof.* Let $\chi=\rho$ or $\chi=\tilde\rho_i$, $u_m=\chi f_m$, $c_m$ the centre of an interval of length $w_i$ that contains $Q_m$, and $p_m(\zeta)=\hat u_m(\zeta)e(c_m\zeta)$. We apply Lemma 4 with $s=0.6D_i$, $T=5A$, so $Ts=3AD_i$, and $\rho_0=\frac{MD_i}\omega$; the condition $\rho_0\ge20Ts$ is $\omega\le\frac M{60A}$. We have
$|p_m(\zeta)|^2\le w_i\|u_m\|^2e^{2\pi w_i|\operatorname{Im}\zeta|}$, and $w_i\rho_0=4M$; so we can take $W_m=w_i\|u_m\|^2e^{8\pi M}\le\frac{M}{s}\|u_m\|^2e^{8\pi M}$. Let $e_m^2=\int_{-\infty}^{-s}|p_m|^2$; by Lemma 3 $\sum e_m^2\le Cc(r)^2$. By Hölder's inequality and $\sum\|u_m\|^2\le C$
$$\sum_m|p_m(\zeta)|^2\le\frac{C_A}s\Bigl(\sum e_m^2+\bigl(\sum e_m^2\bigr)^{1-\theta}\bigl(CMe^{8\pi M}\bigr)^\theta\Bigr)\le\frac{C_A}{D_i}\,c(r)^2\,e^{(2+8\pi+1)\theta M},$$
since $c(r)^{-2\theta}\le e^{2\theta M}$. Here $\theta=2.3(\frac{3A\omega}M)^{1/2}\le4(\frac{A\omega}M)^{1/2}$, so $\theta M\le4k$ and $(3+8\pi)\cdot4<113=C_5$. For the clusters that meet $Y_i$ we have $f_m=\tilde\rho_if_m$. In the product $(\rho f_m)^\wedge(\zeta)\overline{\hat f_m(\bar\zeta)}$ the factors $e(-c_m\zeta)$ and $\overline{e(-c_m\bar\zeta)}$ cancel, so
by the Cauchy-Schwarz inequality $|m_\rho(\zeta)|$ is at most the geometric mean of the two sums (for $\chi=\rho$ at $\zeta$, for $\chi=\tilde\rho_i$ at $\bar\zeta$). ∎

## 5. Telescoping

Let $n\ge0$, $\Phi_*\in\mathcal N_n$, $|\beta|\le1$, $\beta=0$ outside of $Z_n$. For $i\ge n$, $\omega'\in(0,1)$ let $x_j=-8D_i+(j-1+\omega')\frac{2D_i}k\in[-8D_i,-6D_i]$, $1\le j\le k$. As in [C3], Section 4, let $\mathcal T_iP=\varphi_i*P$ on polynomials of degree $<k$ (invertible, $|\mathcal T_i^{-1}P(x)|\le3\max_{|z-x|\le D_i}|P(z)|$, because $b_ik\le\frac{D_i}{120}$),
$\mathcal SH(t)=\int\Phi_*(y)H(t+y)dy$, $\ell_j$ the Lagrange polynomials of the $x_j$, $c_j=\int\beta\,\mathcal S\mathcal T_i^{-1}\ell_j\,dt$, and let $\beta^i$ be the function with $\int\beta^iH=\int_0^1\sum_jc_jH(x_j)\,d\omega'$.

**Lemma 6.** (a) *$\beta^i=0$ outside of $[-8D_i,-6D_i]$, $|\beta^i|\le\Lambda$.* (b) *Let $D\ge D_i$ and let $H$ be analytic with $|H|\le G$ for $|z+D_n|\le AD$. Then $|\int(\beta*\Phi_*)H-\int(\beta^i*\varphi_i)H|\le C\Lambda(\frac{10}A)^kD_nG$.*

*Proof.* The proof is that of [C3], Lemma 4, with other numbers. (a) For $t\in Z_n$ and $|z-t|\le D_i+\frac{b_n}2$ we have $|t-x_{j'}|\le8D_i$, $|z-x_{j'}|\le9.01D_i$ and $|\ell_j(z)|\le\frac{(9.01D_i)^{k-1}}{(j-1)!(k-j)!(2D_i/k)^{k-1}}\le\frac{(9.01k)^{k-1}}{(k-1)!}\le(9.01e)^k\le24.5^k$; so $|c_j|\le CD_n24.5^k$, $|\beta^i|\le CD_n24.5^k\frac k{2D_i}\le30^k$, and also $\sum_j|c_j|\le\Lambda D_n$.
(b) Polynomials of degree $<k$ give no error. For the Taylor remainder at $-D_n$, which is at most $2(\frac{10}A)^kG$ for $|z+D_n|\le10D$, one uses $\int|\beta*\Phi_*|\le CD_n$ and $\sum|c_j|\le\Lambda D_n$. ∎

**Proposition 7.** *Let $n\ge0$, $\frac{r_0}4\le r\le\frac{D_n}4$, $\Phi_*,\Phi_*'\in\mathcal N_n$, $|\beta|,|\tau|\le1$, $\beta=\tau=0$ outside of $Z_n$. Then*
$$|\mathfrak B(\beta*\Phi_*,\tau*\Phi_*')|\le e^{9k-M}c(r)+e^{-40k}c(r)^2 .$$

*Proof.* As in [C3], Proposition 5, we pass from $\mathfrak B(\beta*\Phi_*,\tau*\Phi'_*)$ to $\mathfrak B(\beta*\Phi_*,\tau^n*\varphi_n)$, $\mathfrak B(\beta^n*\varphi_n,\tau^n*\varphi_n)$, $\mathfrak B(\beta^n*\varphi_n,\tau^{n+1}*\varphi_{n+1})$, $\mathfrak B(\beta^{n+1}*\varphi_{n+1},\tau^{n+1}*\varphi_{n+1})$, and so on.

*A step in $\xi$.* $\rho$ is $\beta*\Phi_*$ ($i:=n$) or $\beta^i*\varphi_i$; it is bounded by $C\Lambda$, and $\operatorname{supp}\rho\subset Y_i$. $\sigma$ passes from $\tau^i*\varphi_i$ to $\tau^{i+1}*\varphi_{i+1}$ (or from $\tau*\Phi'_*$ to $\tau^n*\varphi_n$). All these $\sigma$ live on $(-\infty,-0.5D_n]\subset(-\infty,-r]$. By Lemma 2 both forms are $\int\sigma m_\rho+O(\Lambda^2e^{-M}c(r))$. Let $D=D_{i+1}=2D_i$.
The disc $|\zeta+D_n|\le AD$ is contained in $|\zeta|\le3AD_i$; so by Lemma 5 $|m_\rho|\le G:=\Lambda\frac{C_A}{D_i}e^{C_5k}c(r)^2$ there. By Lemma 6(b), used for $\tau$ twice, the two integrals differ by at most $C\Lambda(\frac{10}A)^kD_nG\le C_A\bigl(\frac{9000\,e^{C_5}}A\bigr)^kc(r)^2\le C_Ae^{-50.8k}c(r)^2$, since $A=e^{C_5+60}$ and $\ln9000<9.2$.
*A step in $x$* is a step in $\xi$ for $f^\sharp$ (clusters of $\Sigma$ of the scale $i$, kernels in $\mathcal N_{i-1}\cup\mathcal N_i$, $D=D_i$).
*The end.* If $5.9D_i\ge X$, then $\rho=\beta^i*\varphi_i$ lives on $(-\infty,-X]$, where $f=\nu$; as in Lemma 2 (first factor) $|\mathfrak B(\rho,\sigma)|\le C\Lambda^2e^{-M}c(r)$. The number of steps is at most $2\log_2\frac X{r_0}+6\le e^k$. Since $\Lambda^2=900^k\le e^{6.81k}$ and $C,C_A\le e^{k/10}$ for large $M$, the sum of all errors is at most $e^{9k-M}c(r)+e^{-40k}c(r)^2$. ∎

## 6. The content is tiny after O(M/k) quadruplings of r

For $n\ge0$ let $q_t(x)=b_n^{-1/2}q(\frac{x-t}{b_n})$, let $f_m$ belong to the clusters of the scale $n$, and
$$G_n(\xi)=\int_{Z_n}\sum_m|(q_tf_m)^\wedge(\xi)|^2dt,\qquad\mathcal E(r)=e^{20k-M}c(r)+e^{-25k}c(r)^2 .$$

**Proposition 8.** *If $\frac{r_0}4\le r\le\frac{D_n}4$, then $\int_{-9D_n}^{9D_n}G_n\,d\xi\le\mathcal E(r)$.*

*Proof.* Let $\beta=\mathbf 1_{Z_n}$ and $H_v=\varphi_n*m_{\beta*\Phi_{n,v}}$. As in [C3], (6.1), $(\varphi_n*G_n)(\xi)=\int\hat q(v)H_v(\xi+\frac v{b_n})dv$; the proof there uses only that $t\in Z_n$, $q_t(x)q_t(y)\ne0$ imply $x,y\in Y_n$. Let $|v|\le V$. By Lemma 2 and Proposition 7, applied with all $\tau$, $|\tau|\le1$, supported in $Z_n$,
$\int_{Z_n}|H_v|\le e^{9k-M}c(r)+e^{-40k}c(r)^2+Ce^{-M}c(r)\le2(e^{9k-M}c(r)+e^{-40k}c(r)^2)$. By Lemma 5 $|H_v(\zeta)|\le\frac{C_A}{D_n}e^{C_5k}c(r)^2$ for $|\zeta|\le2AD_n$.
*Interpolation.* Divide $Z_n$ (length $8.35D_n$) into $2k$ equal parts and choose in every second one a point $\zeta_j$ with $|H_v(\zeta_j)|\le\frac k{4D_n}\int_{Z_n}|H_v|$; so $|\zeta_j-\zeta_{j'}|\ge|j-j'|\frac{4.17D_n}k$. For $|\zeta|\le11D_n$ we have $|\zeta-\zeta_j|\le19.9D_n$, and the Lagrange polynomials are at most $\frac{(4.78k)^{k-1}}{(j-1)!(k-j)!}\le(9.56e)^k\le e^{3.3k}$.
With the Taylor polynomial at $0$ the error of the interpolation is at most $Cke^{3.3k}(\frac{11}{2A})^k\frac{C_A}{D_n}e^{C_5k}c(r)^2\le\frac1{D_n}e^{-50k}c(r)^2$. Hence $|H_v(\zeta)|\le\frac1{D_n}\bigl(e^{14k-M}c(r)+e^{-35k}c(r)^2\bigr)$ for $|\zeta|\le11D_n$.
*Conclusion.* Let $|\xi|\le10D_n$. For $|v|\le V$, $|\frac v{b_n}|\le\frac{M^3}{1024D_n}\le D_n$. For $|v|>V$, $|H_v|\le\sup\varphi_n\int|m_{\beta*\Phi_{n,v}}|\le\frac{CM}{D_n}$ and $\int_{|v|>V}|\hat q|\le e^{-3M}$; this part is at most $\frac1{D_n}e^{-2.9M}\le\frac1{D_n}e^{-M}c(r)$.
So $\varphi_n*G_n\le\frac C{D_n}(e^{14k-M}c(r)+e^{-35k}c(r)^2)$ on $[-10D_n,10D_n]$, and $\int_{-9D_n}^{9D_n}G_n\le\int_{-10D_n}^{10D_n}\varphi_n*G_n$, because $G_n\ge0$. ∎

**Lemma 9 (sums of clusters).** *Let $\frac{r_0}4\le r\le\frac{D_n}4$, $T\subset Z_n$ measurable, $\chi=\int_Tq_t^2dt$, and let $\mathcal I$ be a set of clusters $Q_m\subset[-8.8D_n,-0.6D_n]$. Then $\bigl\|(\sum_{\mathcal I}\chi f_m)^\wedge\bigr\|_{L^2(-8D_n,8D_n)}\le C\,\mathcal E(r)^{1/2}$.*

*Proof.* The proof of [C3], Lemma 7, with $g_nD_n=\frac{M^3}{16}$, $b_nD_n\ge M^5$ and the intervals $[-8D_n,8D_n]\subset[-8.7D_n,8.7D_n]\subset[-9D_n,9D_n]$; the errors are $\le Ce^{-3M}\le C\mathcal E(r)$, since $c(r)\ge e^{-M}$. ∎

**Proposition 10.** *Let $n_0\ge0$ and $r=\frac{D_{n_0}}4$. Then $c(4r)^2\le e^{23k-M}c(r)+e^{-20k}c(r)^2$.*

*Proof.* Let $\rho,\sigma\in\mathcal S(4r)$, $4r=D_{n_0}$. By the symmetry it is enough to estimate $\|\sigma(D)(\rho f)\|\le C\|(\rho f)^\wedge\mathbf 1_{\mathbb R_-}\|$. Let $\nu=f\mathbf 1_{\mathbb R_-\setminus E}$, $L_X=\log_2\frac X{r_0}+2\le2e^{k/2}$.

*Columns.* For $n\ge n_0$ let $I_n=[-2D_n,-D_n)$, and let $U_n$ be the union of the clusters $Q$ of the scale $n$ with $\inf Q\in I_n$. As in [C3], Proposition 8, the $U_n$ are disjoint and cover $E\cap(-\infty,-D_{n_0})$ (the clusters of the scales $n$, $n+1$ of a point near $-2D_n$ coincide), and $U_n=\emptyset$ if $D_n\ge X$. So $\rho f=\rho\nu+\sum_n\rho f\mathbf 1_{U_n}$ with at most $L_X$ terms.
We have $U_n\subset[-2D_n,-D_n+w_n]$, and $\int_{Z_n}q_t^2dt=1$ on $U_n$.

*Low rows.* By Lemma 9 $\|(f\mathbf 1_{U_n})^\wedge\|_{L^2(-8D_n,8D_n)}\le C\mathcal E(r)^{1/2}$, because $r\le\frac{D_n}4$. The multiplication by $\rho$ moves frequencies by less than $1$, up to $e^{-3M}$. So $\|(\rho f\mathbf 1_{U_n})^\wedge\|_{L^2(-7D_n,7D_n)}\le C\mathcal E(r)^{1/2}+Ce^{-3M}$.

*High rows.* Let $\mathcal H_n$ be the convex hull of $U_n$. Then $E\cap\mathcal H_n=U_n$, and the other points of $E$ have a distance $\ge g_n$ from $U_n$. So there is a function $\vartheta_n=\mathbf 1_{\mathcal H_n'}*\kappa_n$, $\mathcal H'_n$ the $\frac{g_n}2$-neighbourhood of $\mathcal H_n$, $\kappa_n(x)=\frac4{g_n}q(\frac{4x}{g_n})^2$, with $\vartheta_n=1$ on $U_n$, $\vartheta_n=0$ on $E\setminus U_n$, $\operatorname{supp}\vartheta_n\subset[-2.1D_n,-0.9D_n]$; and
$f\mathbf 1_{U_n}=\vartheta_n(f-\nu)$. As in Lemma 1, the multiplication by $\vartheta_n$ moves frequencies by less than $\frac{M^{3/2}}{g_n}=16M^{-3/2}D_n\le\frac{D_n}{10}$, up to an operator of the norm $Ce^{-cM^{9/8}}\le e^{-3M}$. Let $\tau_n=\mathbf 1_{(-\infty,-6.4D_n]}*\varphi_n$, so $\tau_n=1$ on $(-\infty,-6.5D_n]$ and $\tau_n=0$ on $[-6.3D_n,\infty)$. Then
$$\|(\rho f\mathbf 1_{U_n})^\wedge\mathbf 1_{(-\infty,-7D_n)}\|\le\|(\rho\vartheta_n\tau_n(D)f)^\wedge\|+C\|\nu\|+Ce^{-3M}\le C\|\mathbf 1_{[-2.1D_n,0]}\tau_n(D)f\|+Ce^{-M}.$$
Now we use the clusters of $\Sigma$. Let $U'_{n'}$ be the sets for $\Sigma$ that correspond to $U_n$. On $\operatorname{supp}\tau_n$ we have $\hat f=\hat f\mathbf 1_{\mathbb R_-\setminus\Sigma}+\sum_{n'\ge n+2}\hat f\mathbf 1_{U'_{n'}}$, since $I_{n+2}\cup I_{n+3}\cup\dots\supset(-\infty,-4D_n)$. Let $h_{n'}(x)=(\hat f\mathbf 1_{U'_{n'}})^\vee(x)$. Lemma 9 for $f^\sharp$ gives
$\|h_{n'}\mathbf 1_{[-8D_{n'},8D_{n'}]}\|\le C\mathcal E(r)^{1/2}$. The operator $\tau_n(D)$ has, up to $e^{-3M}$, a kernel supported in $|x-y|\le1$. So $\|\mathbf 1_{[-2.1D_n,0]}\tau_n(D)f\|\le Ce^{-M}+CL_X\mathcal E(r)^{1/2}$.

*Sum.* $\|(\rho f)^\wedge\mathbf 1_{\mathbb R_-}\|\le Ce^{-M}+L_X(CL_X\mathcal E(r)^{1/2}+Ce^{-M})$. Hence $c(4r)\le Ce^{k}(\mathcal E(r)^{1/2}+e^{-M})$, where $L_X^2\le4e^k$. As $e^{-2M}\le e^{-M}c(r)$, we get $c(4r)^2\le Ce^{2k}(\mathcal E(r)+e^{-M}c(r))\le e^{23k-M}c(r)+e^{-20k}c(r)^2$. ∎

**Corollary 11.** *Let $r_1=4^h\frac{r_0}4$, $h=\lceil\frac M{9k}\rceil+2$. Then $c(r_1)\le e^{43k-M}$ and $\mathcal E(r_1)\le2e^{63k-2M}$.*

*Proof.* Let $c_j=c(4^j\frac{r_0}4)$; Proposition 10 applies to $r=4^j\frac{r_0}4=\frac{D_{2j}}4$. If $c_j\ge e^{43k-M}$, then $e^{23k-M}c_j\le e^{-20k}c_j^2$, so $c_{j+1}^2\le2e^{-20k}c_j^2$ and $c_{j+1}\le e^{-9k}c_j$. If $c_j<e^{43k-M}$, then $c_{j+1}\le c_j<e^{43k-M}$. As $c_0\le C\le e^{k}$, after at most $\frac{M+k}{9k}+1\le h$ steps the second case has occurred. The bound for $\mathcal E(r_1)$ follows. ∎

## 7. Proof of Theorem P

Let $R=4^hr_0=D_{2h}=4r_1$, $n_1=2h$, $b=b_{n_1}=\frac RM$, and for $p\in[R,\frac32R]$
$$a_p=\mathbf 1_{(-\infty,-p]}*\varphi_{n_1},\qquad a=a_{3R/2}.\tag{7.1}$$

**Proposition 12.** *$\|(a_pf)^\wedge\mathbf 1_{[-3R,3R]}\|\le\eta$ and $\|(a_p(D)f)\mathbf 1_{[-3R,3R]}\|\le\eta$ with $\eta=e^{33k-M}$, for $p\in[R,\frac32R]$.*

*Proof.* It is enough to prove the first bound. As in the proof of Proposition 10, $a_pf=a_p\nu+\sum_{n\ge n_1}a_pf\mathbf 1_{U_n}$, where for $n=n_1$ we take $I_{n_1}=[-2R,-R+\frac b2]$. For $n>n_1$, $a_p=1=\int_{Z_n}q_t^2dt$ on $U_n$; for $n=n_1$, $a_p=\int_Tq_t^2dt$ on $U_{n_1}$ with $T=Z_{n_1}\cap(-\infty,-p]$. All these $U_n$ lie in $[-2.05D_n,-0.95D_n]$, and $r_1=\frac R4\le\frac{D_n}4$.
So Lemma 9 gives the bound $C\mathcal E(r_1)^{1/2}\le Ce^{31.5k-M}$ for each of the at most $2e^{k/2}$ terms on $[-8D_n,8D_n]\supset[-3R,3R]$, and $\|a_p\nu\|\le e^{-M}$. ∎

*Proof of Theorem P.* We repeat Steps 1-4 of the proof of Theorem J in [C3], Section 7, with $\eta$ from Proposition 12. They use only Proposition 12, $\|\nu\|\le e^{-M}$ (and the same for $\hat f$), and the locality: the operators $a_p(D)$ and the multiplications by $a_p$ and by $\omega=\mathbf 1_{[-5R/2,-R]}*\varphi_{n_1}$ have the range $\frac1{128}$, up to errors $e^{-3M}\le\eta$ (Lemma 1), while the distances that occur there are at least $\frac R4-b$.
The result is $\|F\|\le1$, the bound for $\|f-F\|$, and that $F$ is bounded by $e^{-M}+5\eta\le e^{35k-M}$ on $\mathbb R_-\setminus(E\cap(-2R,0))$, and $\hat F$ on $\mathbb R_-\setminus(\Sigma\cap(-2R,0))$. ∎

## 8. Groups of critical scales: proofs of Theorem Q and of Corollary R

**Step T (removal of the outermost columns with an additive loss).** *There are absolute constants $c_3\in(0,1)$, $C_3$, $M_2$ such that the following holds. Let $m\ge M_2$, let $F$ have the level $m$ with $(E',\Sigma')$, $|E'|\le a$, $|\Sigma'|\le b$, $1\le a,b\le m$, $Y\ge m^3$, and let $J'\ge1$ be an integer with $E',\Sigma'\subset(-2^{J'-1}Y,0)$. Let $\kappa_m=1+\log\lceil8m\rceil$ and*
$$L=\kappa_mJ'+(\kappa_m^2J'ab\,m^2)^{1/3}.$$
*If $L\le c_3m$, then $F'=\beta(D)[\beta F]$ with $\beta=1-\theta_Y$ ($\beta=1$ on $[-\frac Y2,\infty)$, $\beta=0$ on $(-\infty,-Y]$) has the level $m-C_3L$ with $(E'\cap(-Y,0),\Sigma'\cap(-Y,0))$, and $\|F'\|\le1$.*

*Proof.* *Claim:* $\|(\theta_YF)^\wedge\|_{L^2(\mathbb R_-)}\le e^{-m+C_3L/3}$. We go through Section 6 of [3A] (case (T1), $M=m$, $f=F$, $E=E'$, $\Sigma=\Sigma'$) with three changes.

* The columns are $[-2X_i,-\frac12X_i]$ with $X_i=2^iY$ instead of $2^iX_*$. $X_*=2.4\cdot10^7\kappa_ma$ enters only through the condition $X_i\ge X_*$ of Proposition 7 there, and $Y\ge m^3$ is larger. The number of the columns that $E'$ meets is at most $J'$ (the column $i$ meets $(-2^{J'-1}Y,0)$ only if $i<J'$); this replaces (6.a), that is, one can take $J=J'$.
* The number $\varepsilon_1$ in $B=\kappa_m^2b/\varepsilon_1$ is not a constant but $\varepsilon_1=(\kappa_m^2J'ab/m)^{1/3}\le c_3$. As $E'$ is bounded, the far part in Lemma 9 there satisfies $\|F_{\rm far}\|\le e^{-m}$, and one can begin with $\tau_0=4e^{-m}$. The estimate in the proof of Lemma 10(b) there reads
$$\log\frac{\tau_r}{\tau_0}\le C\Bigl(J'\kappa_m+\frac1\gamma\sum_ku_k+\sum_k(a_k'Bm)^{1/2}\Bigr)\le C\Bigl(J'\kappa_m+\varepsilon_1m+\bigl(\tfrac{\kappa_m^2J'ab}{\varepsilon_1m}\bigr)^{1/2}m\Bigr)\le CL,$$
  since $\sum u_k\le6J'+\frac{3mb}{\gamma B}$, $\frac1\gamma\le C\kappa_m$, and both last terms are equal to $(\kappa_m^2J'abm^2)^{1/3}$ up to constants. If $c_3$ is small, then $CL$ is so small a multiple of $m$ that all conditions of Lemma 10, Propositions 5, 6, 11 there hold ($u_k\le\frac m5$, $\beta_k\le\frac1{2C_A}$, $4\pi X_{(k)}H_{k-1}\le\log\frac{\tau_{k-1}}{\tau_0}\le\frac m{10}$).
* In Proposition 7 there ("no frequencies near 0") the exponent of the loss is $6\pi S_Xy+\frac{ma}{\pi y}$, $S_X=400\kappa_mm/X$, for every $y>0$. With $y=(\frac{aX}{2400\pi^2\kappa_m})^{1/2}$ it is $2(2400\,\kappa_mm^2\frac aX)^{1/2}\le98\,\kappa_m^{1/2}\le CL$, because $X\ge Y\ge m^3\ge m^2a$.

So Proposition 12 there gives $\|\hat Q\|_{L^2(-\infty,S_X)}\le80\kappa_me^{4\pi XH}(5e^{CL}\tau_r+e^{-8m})\le e^{-m+CL}$ for each of the at most $J'$ columns $Q=P_{(k)}$ and for the far part, and the columns that $E'$ does not meet have together a norm $\le e^{-m}$. The sum is the claim.
The rest is as in `constructor_4_v2.md`, Step T, (ii), (iii). In both applications of the claim we take the cut-off $\theta$ of [3A], Lemma 2, with $N_0=\lceil8m\rceil$ and $\kappa_m=1+\log N_0$; so $\beta$ is the same function in $x$ and in $\xi$. For the second application the level is $m'=m-\frac{C_3L}3-\log2$; the proof in [3A] needs only $8m'\le N_0\le9m'$, and this holds if $C_3c_3\le\frac14$ and $m$ is large. The claim is used there with $b$ in place of $a$, with the same $J'$, and with $L$ computed with $m$; its hypothesis $L\le c_3m'$ holds after replacing $c_3$ by $\frac{c_3}2$, and $Y\ge m^3\ge m'^2\max(a,b)$. So: $G=F-\theta_YF$ has the level $m-\frac{C_3L}3-\log2$ with $(E'\cap(-Y,0),\Sigma')$; the claim for $G^\sharp$ gives $\|(\theta_Y(D)G)\mathbf 1_{\mathbb R_-}\|\le e^{-m+2C_3L/3+C}$; and $F'=G-\theta_Y(D)G$, $\hat F'=\beta\hat G$. ∎

*Proof of Theorem Q.* We may assume that $M$ is large and belongs to the sequence. Let $a=1+|E|$, $b=1+|\Sigma|$,
$$k_*=\frac M{2000(N+1)},\qquad c_Q:=\frac1{4\cdot10^6A},\qquad\omega=\frac{k_*^2}{AM}=\frac{c_QM}{(N+1)^2},\qquad H=1000(N+1).$$
By (1.2) $(N+1)^4\le M$, so $k_*\ge\frac1{2000}M^{3/4}$. In every application of Theorem P below the level $m$ is in $[\frac M2,M]$; there we use this $\omega$ and $k_m=\lceil(A\omega m)^{1/2}\rceil$. So $\frac7{10}k_*\le k_m\le k_*+1$, and the exponent $h$ of Theorem P is at most $\frac m{9(A\omega m)^{1/2}}+3\le\frac M{9k_*}+3\le223(N+1)+3$; hence $2h\le H-100$.
The hypotheses on $\omega$ and $X$ hold: $\omega\le2.5\cdot10^{-7}\frac MA\le\delta_1m$, $\omega\ge m^{-1}\log^4m$, $\log_2X\le e^{M^{1/2}}\le e^{k_m/2}$. The condition (1.1) with $m$ in place of $M$ holds for points $x$ whose scale is not $N$-critical, because $[\omega,m^3]\subset[\frac{c_QM}{(N+1)^2},M^3]$.

*The intervals.* Let $n_0=\lceil3\log_2M\rceil$. We join two of the $N$ intervals if there are fewer than $H$ integers between them, and cut off what lies below $n_0$. We get intervals $[p_1,q_1],\dots,[p_{N'},q_{N'}]$, ordered from above, $N'\le N$, $q_{l+1}\le p_l-H$, $p_{N'}\ge n_0$, that contain all $N$-critical scales and have together at most $J+NH$ elements.

*The process* is that of `constructor_4.md`, Section 4. For $l=1,\dots,N'$:
($P_l$) If the present sets are not contained in $(-2^{q_l+H},0)$, apply Theorem P with $r_0=2^{q_l+3}$; the points with $|x|\ge\frac{r_0}4=2^{q_l+1}$ of the present sets have scales between $q_l+1$ and $p_{l-1}-1$, which are not critical. Here $R=4^hr_0\le2^{q_l+H-97}$, so afterwards the sets lie in $(-2^{q_l+H},0)$.
($T_l$) Apply Step T with $Y=2^{p_l}\ge M^3$ and $J'_l=q_l-p_l+H+1$. Afterwards the sets lie in $(-2^{p_l},0)$.
At the end, if the sets are not contained in $(-2^{n_0+H},0)$, apply Theorem P with $r_0=2^{n_0+2}$; afterwards they are (here $p_{N'}>n_0+H$, or $N'=0$).

*The losses.* There are at most $N+1$ applications of Theorem P; they cost together at most $(N+1)\cdot35(k_*+1)\le\frac M8$. For the steps T we have $\sum_lJ'_l\le(J+NH)+NH=J+2NH\le J+2000(N+1)^2$. With $\kappa=1+\log\lceil8M\rceil$ and Hölder's inequality their total loss is at most
$$C_3\kappa\sum_lJ'_l+C_3(\kappa^2abM^2)^{1/3}N^{2/3}\Bigl(\sum_lJ'_l\Bigr)^{1/3}\le C\kappa\bigl(J+(N+1)^2\bigr)+C\Bigl(\kappa^2M^2\,ab\,(N+1)^2\bigl(J+(N+1)^2\bigr)\Bigr)^{1/3}\le\frac{CM}{\log^4M}+\frac{CM}{\log M}\le\frac M8$$
by (1.2) (for the first term note $a,b\ge1$). In the same way the condition $L\le c_3m$ of Step T holds each time. So the level never drops below $\frac M2$, and at the end we have $F$ with $\|F\|\le1$ and the level $\frac M2$ with $(E_0,\Sigma_0)$, $E_0\subset E$, $\Sigma_0\subset\Sigma$, both contained in $(-2^{n_0+H},0)$.

*$F$ is close to $f$.* All cut-offs are of the two types in Lemma 1 of `constructor_4.md`: for Theorem P the function $1-a$ with $(u,v)=(1.49R,1.51R)$, which moves frequencies by less than $\frac1{128}$ up to $e^{-3m}$; for Step T the function $1-\theta_Y$ with $(u,v)=(\frac Y2,Y)$. The condition $v_{s+1}\le\frac{u_s}2$ holds, because consecutive cut-offs are separated by many scales
(($P_l$) after ($T_{l-1}$): $1.51R\le2^{q_l+H-96}\le2^{p_{l-1}-96}$ and $u=2^{p_{l-1}-1}$; ($T_l$) after ($P_l$): $Y=2^{p_l}\le2^{q_l}$ and $u\ge R\ge2^{q_l+3}$; ($T_l$) after ($T_{l-1}$): $2^{p_l}\le2^{p_{l-1}-H}$). So by that lemma $F=\gamma(D)[\gamma f]+O((2N+1)e^{-M/2})$ with the last cut-off $\gamma$, $\gamma=1$ on $[-\frac{M^3}4,\infty)$, and $\|F-f\|\to0$ for $M\to\infty$.

*The inner part.* As in `constructor_4.md` we use Theorem 1 of [3A], (T1), for $F$, with the level $\frac M2$, the numbers $a$ and $b'=|\Sigma_0|+\log M\le b(1+\log M)$ and $J_0=n_0+H+2\le5\log M+1003(N+1)$. By (1.2) $J_0ab'\log^2(2+M)\le C(N+1)ab\log^4M\le\frac{CM}{\log M}$ and $J_0\log(2+M)\le\frac{CM}{\log M}$. So for large $M$ there is $w$ with $w\ge1-e^{-c_1M/2}$ on $\{|x|\le\frac{c_1M}{2b'}\}$ and
$\int_{-b'}^{b'}|(wF)^\wedge|^2\le e^{-c_1M}$. Since $b'\to\infty$ and $\frac M{b'}\to\infty$, $wF\to f$ in $L^2$ and $\int_{-B}^B|\hat f|^2=0$ for all $B$. So $f=0$. ∎

*Proof of Corollary R.* Suppose that the statement is false. Then there are a sequence $M\to\infty$ and sets $E,\Sigma$ as in the corollary for which the number $N$ of the scales described there is less than $M^{\theta/4}/\log^2M$. Then $(N+1)^2\le M^{\theta/2}$, so $\frac{c_QM}{(N+1)^2}\ge c_QM^{1-\theta/2}$, and every $N$-critical scale is one of these $N$ scales. They are covered by $N$ intervals of one element, $J=N$, and for large $M$
$$(N+1)^2(J+(N+1)^2)(1+|E|)(1+|\Sigma|)\le2(N+1)^4M^{1-\theta}\le\frac{CM}{\log^8M}\le\frac M{\log^5M}.$$
By Theorem Q $f=0$, a contradiction. ∎

## 9. Remarks

* **Why the loss becomes additive.** In [C3] the energy density of the content is compared with the noise times the size of f, which is 1; so an energy is known up to e^{-M} and a norm only up to e^{-M/2}. Here one factor of every error term is content again (Lemma 2), and the growth of the transforms of the clusters is measured relative to the content (Lemma 5). The price is that the information enters at the boundary of the region only through the trivial bound c(r) <= C, and it takes O(M/k) steps r -> 4r until the content is as small as the noise allows. These O(M/k) scales are not deleted by Theorem P; in Section 8 they are treated together with the next group of critical scales.
* **Relation to [C3] and to `constructor_4.md`.** For N = 0 Theorem Q is a version of Theorem K of [C3] (with a condition on the total measures, a smaller delta and without the condition R <= M^kappa). Corollary R replaces the lower bound c log M of Corollary O by M^{theta/4}/log^2 M.
* **Open.** Critical lags at more than (M/|E||Sigma|)^{1/4} dyadic scales; in particular the critical chains, where all M^c scales may be critical. So questions (a), (b), (c), and a bound M^theta for all sets, stay open.

## 10. Claim ledger, points for an auditor

| claim | tag |
|---|---|
| Lemmas 1-6, 9, Propositions 7, 8, 10, 12, Corollary 11, Theorem P | [proved], Sections 2-7; from [C3] only Lemma 1, the operators T_i, (6.1), the proof of Lemma 7 and Steps 1-4 of the proof of Theorem J (all with other numbers) |
| Step T | [proved] from Section 6 of [3A], with three changes that are described |
| Theorem Q, Corollary R | [proved] from Theorem P, Step T, Lemma 1 of `constructor_4.md` and Theorem 1 of [3A] |

Steps to attack hardest:
1. Lemma 2: both error terms contain one content factor; the localizations by rho~_i and by the finite range of S.
2. Lemma 4: the averaging over the tip of the slit and over a disc; theta <= 0.52; and Lemma 5: the constant C_5 = 113 does not depend on A. (A is chosen after C_5; k contains A.)
3. Proposition 7: the exponents 9000 e^{C_5}/A = e^{9.2-60}; the same r is used at all scales i >= n.
4. Proposition 10: the high rows; the function theta_n (separation of U_n from the rest of E by gaps >= g_n), and the clusters of Sigma in the blocks n' >= n+2.
5. Corollary 11: the content is c(r) <= C at the start; no information about f in (-r_0/4,0) is used.
6. Step T: Lemma 10 of [3A] with a small epsilon_1, and the choice of y in Proposition 7 there.
7. Section 8: Theorem P is applied with the level m in [M/2,M] and the same omega.
