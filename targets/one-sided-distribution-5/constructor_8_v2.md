Curated by Paata Ivanisvili

*(Version 2, 30 December 2026: `constructor_8.md`, md5 0d981eacf76c380d59cbb4bceb9663c9, with the corrections F2, F3, F6, F7 (a), (d) of the hostile audit (`audit_hostile_811.md`). The audited version is kept unchanged.)*

# N130: no critical dense chains with separated clusters of boundedly many pieces

Problem: N130, folder `targets/one-sided-distribution-5/`. Third constructor, 30 December 2026, eighth text. It continues `constructor_7.md` = [C7]; the notation and Sections 2-4 of [C7] are used without change. [C6] = `constructor_6.md` (only Lemma 1), [C3] = `constructor_3.md` (only Steps 1-4 at the end of Section 7).

**Status: Theorems X and Y PROVED (Sections 2-6). State of the checks: `AUDIT.md`, Section 11.**
New compared with [C7]: nothing is assumed about the distribution of the mass inside of a dyadic block; only the mass of the block counts, as in the definition of a critical dense chain.

## 1. Claims

f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0). "f has the level m with (E,Sigma)" as in [C7]: ||f|| <= 1, ||f 1_{R_- \ E}|| <= e^{-m}, ||f^ 1_{R_- \ Sigma}|| <= e^{-m}.

**Hypothesis SB(M, r_0, sigma, lambda, n, c) (separated clusters, light blocks).** sigma >= 1, e^{-M/2} <= lambda <= 1, n >= 1, c > 0, r_0 >= (M/lambda)^4, and
1. f has the level M with (E,Sigma); E, Sigma in (-X,0), log_2(X/r_0) <= e^{M/400};
2. if x, y in E and |x| >= r_0, then |x-y| <= sigma M/|x| or |x-y| >= lambda;
3. for x in E, |x| >= r_0, the cluster Q(x) = {y in E : |y-x| < lambda} is a union of at most n intervals (up to a null set);
4. |E cap [-2D,-D]| <= c lambda/n for all D >= r_0/2;
5. 2., 3., 4. hold for Sigma.

(Difference sets Q-Q are used up to null sets, as in `constructor_7_v2.md`, SC.)

> **Theorem X.** For every sigma >= 1 there are c = c(sigma) > 0, C = C(sigma), M_0 = M_0(sigma) such that the following holds. Let M >= M_0 and let SB(M,r_0,sigma,lambda,n,c) hold. There are R <= C r_0 and a function a of the class C^{N-1}, N = ceil(20M), (a = 1 on (-infinity,-1.51R], a = 0 on [-1.49R,infinity), 0 <= a <= 1) such that F = (1-a(D))[(1-a)f] satisfies ||F|| <= 1, ||f-F|| <= 2||f 1_{(-inf,-R)}|| + ||f^ 1_{(-inf,-R)}||, and F has the level M/120 with (E cap (-2R,0), Sigma cap (-2R,0)).

> **Theorem Y (critical dense chains).** Let sigma >= 1, f in L^2(R), and suppose that for a sequence M -> infinity f has the level M with sets E, Sigma in (-X,0), log_2 X <= e^{M/400}, such that for some lambda >= M^{-1/20} and r_0 = exp(M^{1/2})
> - |x-y| <= sigma M/|x| or |x-y| >= lambda for x, y in E, |x| >= r_0; every cluster Q(x), |x| >= r_0, is a union of at most M^{1/20} intervals; the same for Sigma;
> - |E cap [-2^{i+1},-2^i]| <= M^{1/20}/i and |Sigma cap [-2^{i+1},-2^i]| <= M^{1/20}/i for all i with 2^i >= r_0/4;
> - (1+|E cap (-C r_0,0)|)(1+|Sigma cap (-C r_0,0)|) <= M^{1/4}, C = 2C(sigma) with the constant of Theorem X.
>
> Then f = 0.

*Remarks on the hypotheses.* (1) The audited version had |E| and |Sigma| in the third condition of Theorem Y. The proof uses only E_0, Sigma_0 in (-2R,0). This matters: if the blocks have the mass M^{1/20}/i for all i <= e^{M/400}, then |E| is of the order M^{21/20}. (2) *The condition on X.* It says that the norms of f and f^ on (-infinity,-X) are at most e^{-M}, where X is at most doubly exponential in M; heavier tails are not covered by the proofs below. The condition can be dropped: `audit_hostile_811.md`, Section 8.2 (hostile auditor; read by the integrator).

*Meaning.* A critical dense chain is a function $f\ne0$ with |E cap [-2^{i+1},-2^i]|, |Sigma cap [-2^{i+1},-2^i]| <= K/i. By [4B] such a chain is what would make the bound (1+A)(1+B) >= c log^2 M sharp. Theorem Y excludes it on every base, with arbitrary critical lags at all scales, if the clusters are separated and have boundedly many pieces (K and the number of the pieces may even be small powers of M).
What is not covered: lags between sigma M/|x| and lambda; clusters with too many pieces; blocks of mass >= c(sigma) lambda/n at infinitely many scales.

*The idea.* A window t is bad if the set of its lags is too large for Lemma 1 of [C6]. By 4. the bad windows fill at most half of every interval of the length eta_1 D in the block of D. The argument of [C7] is carried out on the good windows t and s only; the densities of the telescoping can be put on the good sets. The bad windows are reached at the end by analyticity.

## 2. Constants, good and bad windows

[C7] is applied with $R_*=8r_0$ in the place of $R$ there; $D_i=2^iR_*$ ($i\ge0$), $X_i=[-2D_i,-D_i]$, $T_i=[-4D_i,-\frac12D_i]$. So Lemmas 2-6 and Proposition 7 of [C7] hold for $t,s\le-\frac{R_*}4$ with constants chosen now; in these statements only 2. (and not the measure of the lag sets) is used. Constants that depend only on $\sigma$, in this order:
$$A''=e^{120},\qquad C_9=2^{a+1}\text{ with the least integer }a\text{ such that}\ C_9\ge10^4\sigma A'',\qquad\eta_1=\frac1{10^6\sigma C_9},\qquad C_{10}=4e(C_9+2);$$
$c_2\in(0,10^{-3})$ with $C_{10}^{\,c_2}\le e^{0.01}$, $\kappa=\lceil c_2M\rceil$; $A'$ with $(\frac{C_9}{A'})^{c_2}\le e^{-1.2}$; $\delta'=\frac{10^{-3}}{2\pi A'}$, $S_1=\delta'M$; $k,n_M=\lceil2M\rceil,\Lambda,R_1$, $C_3=\frac{14\Lambda\sigma}{\delta'}$ as in [C7]; $c_1=\frac1{1200(C_3+C_9)}$; $c(\sigma)=\frac{c_1\eta_1}{4\cdot10^5}$.
As in [C7], $C_M$ denotes numbers $\le CM^C$ with $C=C(\sigma)$. $N,b=\frac{64N}\lambda\le\frac{1350M}\lambda$, the bumps $\varphi,\Phi_v,q_t$, the class $\mathcal N$, $K(t,s)$, $A_t(s)$, $\mathcal L_t$, $\mu_t$ and $B_s(t)$, $\mathcal L'_s$, $\mu'_s$ are those of [C7]. We recall for $t\le-\frac{R_*}4$, $s\le-\frac{R_*}4$:
$$\int_{t\le-R_*/4}\int_{\mathbb R}|K-A_t|dsdt\le C_Me^{-M},\quad\int_{t\le-R_*/4}\mu_tdt\le C_M,\quad\mathcal L_t\subset\Bigl[-\frac{1.05\sigma M}{|t|},\frac{1.05\sigma M}{|t|}\Bigr],\tag{2.1}$$
and the same for $B_s$. By Lemma 5 of [C7] $|A_t(\zeta)|\le\frac{2.1\sigma M}{|t|}\mu_t\,e^{6.6\sigma M|\operatorname{Im}\zeta|/|t|}$ for $\zeta\in\mathbb C$. (2.2)

*Bad windows.* $\mathcal B_E=\{t\le-\frac{R_*}4:|\mathcal L_t|>\frac{c_1M}{|t|}\}$, and $\mathcal B_\Sigma$ in the same way with $\mathcal L'_s$. The other $t$ (or $s$) are called good.

**Lemma 1 (bad windows are rare).** *Let $i\ge0$ and let $I$ be $[-4D_i,-2D_i]$, or $X_i$, or one of the $\lceil\frac1{\eta_1}\rceil$ equal intervals into which $X_i$ is divided. Then $|\mathcal B_E\cap I|\le\frac12|I|$ and $|\mathcal B_\Sigma\cap I|\le\frac12|I|$.*

*Proof.* If $Q$ is a union of at most $n$ intervals, then $|Q-Q|\le2n|Q|$. The clusters that meet $[t-\frac b2,t+\frac b2]$ lie in $[t-b,t+b]$; so $|\mathcal L_t|\le2n|E\cap[t-b,t+b]|$. Hence
$$|\mathcal B_E\cap I|\le\int_I\frac{|t|\,|\mathcal L_t|}{c_1M}dt\le\frac{4D_i}{c_1M}\cdot2n\cdot2b\cdot|E\cap[-8D_i,-\tfrac12D_i]|\le\frac{16nbD_i}{c_1M}\cdot\frac{4c\lambda}n\le\frac{10^5c}{c_1}D_i=\frac{\eta_1}4D_i\le\frac{|I|}2 .\qquad∎$$

**Lemma 2 (densities on good sets).** *Let $p\ge1$ be an integer, $\mathcal G\subset\mathbb R$ bounded, $|\mathcal G|>0$, $s\in\mathbb R$, $\varrho\ge\sup_{x\in\mathcal G}|s-x|$. There is a function $\tau_s$ on $\mathcal G$ with $|\tau_s|\le\frac p{|\mathcal G|}(\frac{2e\varrho}{|\mathcal G|})^p$, $\int|\tau_s|\le(\frac{2e\varrho}{|\mathcal G|})^p$ and $P(s)=\int_{\mathcal G}\tau_sP$ for all polynomials $P$ of degree $<p$. It can be chosen measurable in $s$.*

*Proof.* Let $\Gamma(x)=|\mathcal G\cap(-\infty,x]|$. For $0<\omega<1$ let $x_j(\omega)$ be the least $x$ with $\Gamma(x)=(j-1+\omega)\frac{|\mathcal G|}p$, $1\le j\le p$. For almost all $\omega$ these points belong to $\mathcal G$ (after a change on a null set), and $|x_i-x_j|\ge|i-j|\frac{|\mathcal G|}p$. So the Lagrange polynomials satisfy
$\sum_j|\ell_j^\omega(s)|\le\sum_j\frac{\varrho^{p-1}(p/|\mathcal G|)^{p-1}}{(j-1)!(p-j)!}=\frac{(2\varrho p/|\mathcal G|)^{p-1}}{(p-1)!}\le(\frac{2e\varrho}{|\mathcal G|})^p$, because $2\varrho\ge|\mathcal G|$. Now $P(s)=\int_0^1\sum_j\ell_j^\omega(s)P(x_j(\omega))d\omega$, and $d\omega=\frac p{|\mathcal G|}dx$ on $\mathcal G$. ∎

**Lemma 3 (filling small gaps).** *Let $I$ be an interval, $\mathcal G\subset I$, $|\mathcal G|\ge\frac12|I|$, $H$ analytic with $|H|\le W$ in the disc of radius $100|I|$ around the centre of $I$, $\epsilon=\int_{\mathcal G}|H|$. Then $\int_I|H|\le C(W|I|)^{0.47}\epsilon^{0.53}$.*

*Proof.* If $\epsilon\ge W|I|$ this is trivial. Otherwise let $p\ge1$ be the least integer with $200^{-p}\le\frac\epsilon{W|I|}$, and let $P$ be the Taylor polynomial of $H$ of degree $<p$ at the centre of $I$; $|H-P|\le2\cdot200^{-p}W$ on $I$. By Lemma 2 ($\varrho\le|I|$, $|\mathcal G|\ge\frac12|I|$) $|P(s)|\le\frac{2p}{|I|}(4e)^p\int_{\mathcal G}|P|$ for $s\in I$. So $\int_I|H|\le Cp(4e)^p(\epsilon+200^{-p}W|I|)\le Cp(4e)^p\epsilon$, and $(4e)^{p-1}\le(\frac{W|I|}\epsilon)^{0.451}$, $p\le C(\frac{W|I|}\epsilon)^{0.01}$. ∎

## 3. Good windows have no long lags, and the telescoping on good windows

**Proposition 4.** *$\sum_{i\ge0}\int_{T_i\setminus\mathcal B_E}\int_{-\infty}^{C_9D_i}|X_{D_i}A_t(s)|\,dsdt\le e^{-0.3M}$. The same for $\Sigma$, $B_s$ and $\mathcal B_\Sigma$.*

*Proof.* This is the proof of Proposition 8 in [C7] with $Z=C_9D$ in place of $10D$: for good $t\in T_i$ the measure of the spectrum is $\mu\le\frac{2c_1M}{D_i}$, so $20(C_3+C_9)D_i\mu\le\frac M{30}$ and $(C_3+C_9)D_i\mu\le M$. Proposition 7 of [C7], which is used there, holds for all $t\in T_i$. ∎

For $t\in T_i$ let $A_t^{(i)}=A_t-X_{D_i}A_t$. As in [C7], (5.1), (5.2), by the choice of $A'$ and $\delta'$ its Taylor polynomial $T_t$ at 0 of degree $<\kappa$ satisfies
$$|A_t^{(i)}(s)-T_t(s)|\le2\Bigl(\frac{C_9}{A'}\Bigr)^\kappa\frac{C_M}{D_i}\mu_te^{0.001M}\le\frac{e^{-1.1M}}{D_i}\mu_t\qquad(|s|\le C_9D_i),\tag{3.1}$$
and the same holds for $B_s^{(i)}$.

**Proposition 5.** *Let $\Phi,\Phi'\in\mathcal N$, $n'\ge0$, $|\beta|,|\tau|\le1$, $\beta=0$ outside of $X_{n'}\setminus\mathcal B_E$, $\tau=0$ outside of $X_{n'}\setminus\mathcal B_\Sigma$. Then $|\iint\beta(t)\tau(s)K(t,s)dtds|\le e^{-0.2M}$.*

*Proof.* This is the proof of Proposition 9 in [C7] with other densities: for $i\ge n'$ let $\mathcal G_i=[-4D_i,-2D_i]\setminus\mathcal B_E$, $|\mathcal G_i|\ge D_i$ by Lemma 1, and $\beta^i(x)=\int\beta(t)\tau_t(x)dt$, where $\tau_t$ is the density of Lemma 2 on $\mathcal G_i$ with $p=\kappa$, $\varrho=4D_i$. So $\beta^i$ and $\beta$ have the same moments of order $<\kappa$, $|\beta^i|\le\kappa22^\kappa$, $\int|\beta^i|\le22^\kappa D_{n'}$. In the same way $\tau^i$ on $[-4D_i,-2D_i]\setminus\mathcal B_\Sigma$.
In every step in $s$ the first density lives on good $t\in T_i$; so Proposition 4 allows to replace $K(t,s)$ by $A_t^{(i)}(s)$ for all $s\in[-8D_i,0]$, whether $s$ is good or not. In every step in $t$ the second density lives on good $s\in T_i$. The estimates are the same, with $\Lambda_2=\kappa22^\kappa\le e^{0.025M}$ and (3.1) in place of (5.2). ∎

**Proposition 6.** *For $\Phi,\Phi'\in\mathcal N$, $n'\ge0$, $D=D_{n'}$*
$$\int_{X_{n'}\setminus\mathcal B_E}\int_{-C_9D}^{C_9D}|A_t(s)|\,dsdt\le e^{-0.16M},\qquad\int_{X_{n'}\setminus\mathcal B_\Sigma}\int_{-C_9D}^{C_9D}|B_s(t)|\,dtds\le e^{-0.16M}.$$

*Proof.* Let $|s|\le C_9D$ and let $\tau_s$ be the density of Lemma 2 on $\mathcal G=X_{n'}\setminus\mathcal B_\Sigma$, $|\mathcal G|\ge\frac D2$, $\varrho=(C_9+2)D$, $p=\kappa$: $|\tau_s|\le\frac{2\kappa}DC_{10}^\kappa$. By (3.1) $|A_t^{(n')}(s)-\int\tau_sA_t^{(n')}|\le(2+2\kappa C_{10}^\kappa)\frac{e^{-1.1M}}D\mu_t$. As in the proof of Proposition 10 in [C7], Propositions 5 and 4 and (2.1) give
$\int_{X_{n'}\setminus\mathcal B_E}|A_t^{(n')}(s)|dt\le\frac{C_M}DC_{10}^\kappa(e^{-0.2M}+e^{-0.3M}+e^{-1.1M})\le\frac{e^{-0.18M}}D$. Integrate over $s$ and add $X_DA_t$ (Proposition 4). The second bound is the first one for $f^\sharp$. ∎

## 4. All windows: first far rows, then the middle rows

Recall $C_9=2^{a+1}$; so $D_{m-a}=\frac2{C_9}D_m$.

**Proposition 7 (all rows $s$ that are far compared with $t$).** *Let $m\ge0$ and $l=m+a$. Then $\int_{X_l}\int_{-2D_m}^{2D_m}|B_s(t)|\,dtds\le e^{-0.14M}$.*

*Proof.* $X_l\subset[-2D_l,0]=[-C_9D_m,0]$. So by Proposition 6 (first bound, $n'=m$) and (2.1) $\int_{X_l}\int_{X_m\setminus\mathcal B_E}|B_s(t)|dtds\le2e^{-0.16M}$. Let $s\in X_l$. By (2.2) for $B_s$, for $|\zeta|\le A''D_m$
$$|B_s(\zeta)|\le\frac{2.1\sigma M}{D_l}\mu'_s\exp\Bigl(\frac{6.6\sigma MA''D_m}{D_l}\Bigr)\le\frac{C_M}{D_m}\mu'_se^{0.01M},$$
because $\frac{D_m}{D_l}=\frac2{C_9}\le\frac1{5000\sigma A''}$. Let $p=\lceil0.002M\rceil$. The Taylor polynomial of $B_s$ at 0 of degree $<p$ has on $|t|\le2D_m$ an error at most $2(\frac2{A''})^p\frac{C_M}{D_m}\mu_s'e^{0.01M}\le\frac{e^{-0.22M}}{D_m}\mu'_s$.
Lemma 2 for $\mathcal G=X_m\setminus\mathcal B_E$, $|\mathcal G|\ge\frac12D_m$, $\varrho=4D_m$ and this $p$ gives densities at most $\frac{2p}{D_m}(16e)^p\le\frac{2p}{D_m}e^{0.008M+4}$. Hence for $|t|\le2D_m$
$$|B_s(t)|\le\frac{C_M}{D_m}e^{0.008M}\Bigl(\int_{X_m\setminus\mathcal B_E}|B_s(t')|dt'+e^{-0.22M}\mu'_s\Bigr).$$
Integrate over $|t|\le2D_m$ and $s\in X_l$, and use $\int\mu'_sds\le C_M$. ∎

**Proposition 8 (all windows $t$, rows $s\le-D_{m-a}$).** *For $m\ge a$ we have $\int_{X_m}\int_{-\infty}^{-D_{m-a}}|A_t(s)|\,dsdt\le e^{-0.07M}$.*

*Proof.* $(-\infty,-D_{m-a}]$ is the union of the $X_l$, $l\ge m-a$.
(i) $l\ge m+a$. By Proposition 7 for $l-a\ge m$, $\int_{X_l}\int_{X_m}|B_s(t)|dtds\le e^{-0.14M}$. If $D_l\ge X+b$, then $B_s=0$ for $s\in X_l$. So at most $\log_2^+\frac X{R_*}+2\le e^{M/390}$ of these $l$ count. By (2.1) for $A_t$ and $B_s$ the sum over all $l\ge m+a$ of $\int_{X_m}\int_{X_l}|A_t(s)|dsdt$ is at most $e^{M/390}e^{-0.14M}+C_Me^{-M}\le e^{-0.13M}$.
(ii) $m-a\le l<m+a$, good $s$. As $2D_m\le C_9D_l$, $X_m\subset[-C_9D_l,0]$, and Proposition 6 (second bound, $n'=l$) and (2.1) give $\int_{X_m}\int_{X_l\setminus\mathcal B_\Sigma}|A_t(s)|dsdt\le2e^{-0.16M}$.
(iii) $m-a\le l<m+a$, all $s$. Fix $t\in X_m$ and divide $X_l$ into $\lceil\frac1{\eta_1}\rceil$ equal intervals $I$. By Lemma 1 $|I\setminus\mathcal B_\Sigma|\ge\frac12|I|$. In the disc of radius $100|I|$ around the centre of $I$ we have $|\operatorname{Im}\zeta|\le100\eta_1D_l\le25\eta_1C_9D_m$; so by (2.2) $|A_t|\le W_t:=\frac{2.1\sigma M}{D_m}\mu_te^{0.001M}$ there, since $6.6\sigma\cdot25\eta_1C_9\le10^{-3}$. We use Lemma 3 for $H=A_t$, sum over $I$ and integrate over $t$. By Hölder's inequality, $\sum_IW_t|I|=W_tD_l\le C_Me^{0.001M}\mu_t$ and (ii)
$$\int_{X_m}\int_{X_l}|A_t(s)|dsdt\le C\,(C_Me^{0.001M})^{0.47}(2e^{-0.16M})^{0.53}\le e^{-0.08M}.$$
There are $2a$ values of $l$. ∎

**Proposition 9 (all windows, all negative rows).** *For $m\ge a$ we have $\int_{X_m}\int_{-\infty}^{D_{m-a}}|A_t(s)|\,dsdt\le e^{-0.029M}$.*

*Proof.* Let $t\in X_m$ and $F(y)=A_t(-y)$. Its spectrum has the measure $\mu\le\frac{2.1\sigma M}{D_m}$ by (2.1), for good and for bad $t$. We use Lemma 1 of [C6] in the form given in [C7], proof of Proposition 8, with $Y=Z=D_{m-a}=\frac2{C_9}D_m$; so $20(Y+Z)\mu\le\frac{168\sigma M}{C_9}\le0.001M$. As there, with $g_1=\mu_t$ and $g_2=\int_{-\infty}^{-D_{m-a}}|A_t(s)|ds$,
$$\int_{-D_{m-a}}^{D_{m-a}}|A_t(s)|ds\le(2Y)^{1/2}\,3e^{0.001M}(\mu^{1/2}g_1)^{1/10}(\mu g_1g_2)^{9/20}\le C_Me^{0.001M}g_1^{11/20}g_2^{9/20}.$$
Integrate over $t$, use Hölder's inequality and Proposition 8: at most $C_Me^{0.001M}e^{-0.0315M}$. Add Proposition 8. ∎

*Why $Y=\frac2{C_9}D_m$ is needed.* For bad windows only the trivial bound for the lag set is known. So Lemma 1 of [C6] can be used only from rows $|s|\ge c|t|$ with a small $c$ on, and these rows have to be reached from good windows by (i)-(iii).

## 5. End of the proof of Theorem X

Let $R=D_a=2^{a+3}r_0$, and let $a_p=\mathbf 1_{(-\infty,-p]}*\varphi$, $p\in[R,\frac32R]$, and $\mathfrak G(t,\xi)=\sum_Q|(q_tf_Q)^\wedge(\xi)|^2$ be as in [C7], Sections 7 and 8.

**Proposition 10.** *$\|(a_pf)^\wedge\mathbf 1_{[-3R,0]}\|\le e^{-0.01M}$ and $\|(a_p(D)f)\mathbf 1_{[-3R,0]}\|\le e^{-0.01M}$.*

*Proof.* Let $m\ge a$, $D=D_m$, $d=D_{m-a}\ge R_*$. Proposition 9 holds for all pairs $(\Phi_v,\varphi)$, $|v|\le N$. So as in the proof of Proposition 11 of [C7] (there the rows $|s|\le9D$, here $-9D\le s\le\frac34d$; note $\frac{|v|}b\le1$, $b\le\frac d8$)
$$\int_{X_m}\int_{-8D}^{d/2}\mathfrak G(t,\xi)\,d\xi dt\le e^{-0.028M}.$$
Now we repeat the proof of Proposition 12 of [C7] with the interval $[-7D,0]$ in place of $[-7D,7D]$. (i) Let $k_*\ge0$, $\int k_*=1$, $\hat k_*(x)=0$ for $|x|\ge\lambda$, $\int_{|\xi|\ge d/8}k_*\le Ce^{-c(\lambda d)^{3/4}}\le e^{-2M}$ (possible, since $\lambda d\ge M^4$), and $\phi_*=2\cdot\mathbf 1_{[-7.4D,\,d/4]}*k_*$. Then $\phi_*\ge1$ on $[-7D,0]$, $\phi_*\le2$, and $\phi_*\le2e^{-2M}$ outside of $[-7.7D,\frac38d]$.
(ii) The part $|\eta|\ge\frac d8$ of the integral of $|\hat q_t(\eta)|$ is $\le b^{-1/2}e^{-10M}$, because $\frac{bd}8\ge N$. So only $\mathfrak G$ at the rows $[-7.9D,\frac12d]$ is needed, and $\|(\chi_mf\mathbf 1_E)^\wedge\|_{L^2(-7D,0)}\le(C_Me^{-0.028M}+C_Me^{-2M})^{1/2}\le e^{-0.0135M}$ for $\chi_m=\int_{[-2D,-D)\cap(-\infty,-p]}q_t^2dt$.
The intervals $[-2D_m,-D_m)$, $m\ge a$, cover $(-\infty,-R]$, and at most $e^{M/390}$ of the $\chi_mf\mathbf 1_E$ are not 0. So the sum over $m$ is at most $e^{-0.0109M}$; add $\|a_pf\mathbf 1_{\mathbb R_-\setminus E}\|\le e^{-M}$. The second bound is the first one for $f^\sharp$. ∎

*Proof of Theorem X.* Let $a=a_{3R/2}$ (the function; not the integer above). As in [C7], Section 8, Steps 1-4 of the proof of Theorem J in [C3], Section 7, apply. There Proposition 8 of [C3] is used only on the negative half-line: in Step 2 on the support of $\chi_*$, which lies in $[-3R,-\frac R2]$; in Step 3 on $(-\frac54R,0)$; in Step 4 on $(-2R,0)$. So Proposition 10 suffices, and with $\eta=e^{-0.01M}$ one gets the level $e^{-M}+5\eta\le e^{-M/120}$, $\|F\|\le1$ and the bound for $\|f-F\|$. ∎

## 6. Proof of Theorem Y

We may assume $\lambda\le1$: if $\lambda>1$, then for $|x|\ge r_0$ and large $M$ no point $y$ of the set satisfies $\frac{\sigma M}{|x|}<|x-y|<\lambda$, so the hypotheses and the clusters do not change if $\lambda$ is replaced by 1.
Let $M$ be large and in the sequence, $n=M^{1/20}$ (a real number $\ge1$ is enough in SB). For $D\ge\frac{r_0}2$ the interval $[-2D,-D]$ lies in two dyadic blocks with $2^i\ge\frac{r_0}4$, so $|E\cap[-2D,-D]|\le\frac{2M^{1/20}}{\log_2D-1}\le2M^{-2/5}\le c(\sigma)M^{-1/10}\le\frac{c(\sigma)\lambda}n$. So SB$(M,r_0,\sigma,\lambda,n,c(\sigma))$ holds.
Theorem X gives $F_M$ with the level $\frac M{120}$ and sets in $(-2R,0)$, $R\le C\exp(M^{1/2})$, and $F_M\to f$ in $L^2$. From here on the proof is that of Theorem W in [C7], Section 9, with $M'=\frac M{120}$ (there $J=6+2M^{1/2}$, which is large enough also here). It gives $f=0$. ∎

## 7. Remarks

1. If $K$, $\sigma$, $\lambda$ and the number of the pieces are fixed, the conditions are needed only for $|x|\ge M^5$, say: a block with the mass $\frac Ki$ is light in the sense of 4. as soon as $i\ge\frac{Kn}{c(\sigma)\lambda}$. (Then $J=O(\log M)$ in the last step.)
2. *What remains for critical dense chains.* (a) Lags between $\sigma M/|x|$ and $\lambda$, that is, clusters of all sizes. (b) Clusters with very many pieces (then $|Q-Q|$ is not controlled by $|Q|$). Near a lattice (b) is no problem, by [C6].
3. *What remains beyond chains.* Heavy blocks, $|E\cap[-2D,-D]|\ge c\lambda/n$. There are at most $\frac{n|E|}{c\lambda}$ of them, but they may be spread over all scales. Each use of Theorem X costs a constant factor of $M$; so with the method of `constructor_4.md` about $c\log M$ groups of heavy blocks could be allowed [not worked out].

## 8. Claim ledger, points for an auditor

| Claim | Status |
|---|---|
| Lemmas 1-3, Propositions 4-10 | [proved] in Sections 2-5, on the basis of Sections 2-4 and of the proofs of Propositions 8-12 of [C7] |
| Theorem X | [proved] from Proposition 10 and Steps 1-4 in [C3], Section 7 |
| Theorem Y | [proved] from Theorem X and Theorem 1 of `one-sided-distribution-3` (hence N134) |
| Section 7 | [heuristic] where marked; not used |

Points to check first: (i) Proposition 5: all densities of the telescoping live on good sets, and in a step in $s$ the replacement of $K$ by $A_t^{(i)}$ is needed for all $s$, but only for good $t$. (ii) Proposition 8: which of the three cases reaches which $(t,s)$; the choice $D_l=2^aD_m$, $C_9=2^{a+1}$. (iii) The order of the constants in Section 2 ($c_2$ after $C_9$, $A'$ after $c_2$, $\delta'$ after $A'$, $c_1$ after $C_3$, $c$ last). (iv) Section 5: only negative rows and columns are used at the end.

*Novelty.* No literature search was made for this text, so I claim no novelty.
