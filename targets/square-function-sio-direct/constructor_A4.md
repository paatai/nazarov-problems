Curated by Paata Ivanisvili

# Fourier duality s ↔ d−s for positive pairs: every pair with d−s ≤ 13 is positive (target `square-function-sio-direct`, constructor A, part 4)

Adds pairs $(s,d)$ to the range of `constructor_A3.md` ([A3]). It concerns the positive pairs of `targets/riesz-null-forms-integer/constructor_A.md` ([N]; verified) and so also the problems N037, N041, N045, N046, N050, N056 that depend on them. Notation of [N]: kernels $B(P,Q,R)$, conditions (A1), (A2), (A3)$_d$, $\mathcal T$ the set of triples of squared distances of three distinct points, $K_s(u)=u|u|^{-s-1}$, $p_s$ the vertex sum of $K_s(x-y)\cdot K_s(x-z)$. Times: Section 6.

**Status.** PROVED here (not yet audited), from verified results of [N].

## 1. Statements

> **Theorem 1 (duality).** Let $1<\kappa<d-1$ and $s=d-\kappa$ (so $1<s<d-1$). Let $B$ be a kernel of order $\kappa$ with (A1), (A2), (A3)$_d$ which is a finite linear combination of monomials $P^aQ^bR^c$ ($a,b,c$ real). Then $(s,d)$ is positive. A kernel of order $s$ is given by the Fourier transform
> $$D(|u|^2,|v|^2,|u-v|^2)=\iint_{\mathbb R^d\times\mathbb R^d}B(|\xi|^2,|\eta|^2,|\xi-\eta|^2)\,e^{i(u\cdot\xi-v\cdot\eta)}d\xi d\eta ,$$
> and its multipliers are $\displaystyle b^D_l(\tau)=\pi^d2^{2s}\,\Big|\frac{\Gamma(\frac{l+s+i\tau}2)}{\Gamma(\frac{l+\kappa+i\tau}2)}\Big|^2\,b^B_l(\tau)$.

> **Corollary 2.** $(s,d)$ is positive for all real $s>1$ and all integers $d$ with $0<d-s\le13$. With [N], Theorem 1(a): $(s,d)$ is positive whenever $\min(s,d-s)\le13$.

> **Corollary 3.** The duals $(d_1-s_1,d_1)$ of the 14 pairs of Table 2 of [N] are positive: $(41,56)$, $(39,56)$, $(37,56)$, $(32,53)$, $(30,53)$, $(28,53)$, $(26,53)$, $(24,53)$, $(22,53)$, $(20,53)$, $(18,53)$, $(16,53)$, $(14,57)$, $(8,57)$. Hence $(s,d)$ is positive for all real $s\in(1,d)$ if $d\le51$, and for all integers $s\in(1,d)$ if $d\le53$.

**Consequences.** (a) *N058:* Theorem I and Corollary J of [A3] hold whenever $\min(s,d-s)\le13$ or $d\le51$. So for these pairs, and for $s=1$, (iii)⇒(i) and (ii)⇒(i) have proofs without energies, planes and compactness; for $0<s<1$ see [A] (there the density of the Wolff energy stands between the two forms, erratum F1). Open are only pairs with $s>13$, $d-s>13$, $d\ge52$.
(b) By [N], Theorem 2, *everything that is proved there for positive pairs holds in every codimension $d-s\le13$*, for all $s$: for integers $n$ with $d-n\le13$, $R^n$ bounded on $L^2(\mathcal H^n|_E)$, $0<\mathcal H^n(E)<\infty$, implies that $E$ is $n$-rectifiable (N050), and similarly N046, N037; for non-integer $s\ge d-13$ N041, N045, N056. Before, codimension $\le3$ was known for all $s$, and larger codimensions for $s\le13$ or in bounded ranges of $s$ (`riesz-null-forms-integer/constructor_A3.md`: $d-s\le12$ for $s\le100$, $d-s\le10$ for $s\le200$, $d-s\le8$ for $s\le400$; these strips are contained in Corollary 2, and the question asked there, whether the width of the strip has a positive limit as $s\to\infty$, is answered: it is at least 13).

*Why it is true.* The triple integral $\iiint B(x;y,z)\,d\nu^3$ is, in terms of $\hat\nu$, an integral over triples of frequencies with sum $0$, that is, over triangles with sides $|\xi|,|\eta|,|\xi-\eta|$. The three vertices correspond to the three frequencies; so null forms go to null forms. The Fourier transform of $K_\kappa$ is a multiple of $K_{d-\kappa}$, positive definite kernels go to positive definite kernels, and spherical harmonics keep their degree. The kernel of `targets/riesz-square-function/` is self-dual in this sense: $k_l^{(s)}(\tau)/k_l^{(d-s)}(\tau)=|\Gamma(\frac{l+s+i\tau}2)|^2/|\Gamma(\frac{l+d-s+i\tau}2)|^2$, which explains why the condition for good pairs is symmetric in $s$ and $d-s$.

## 2. Proof of Theorem 1

Put $\mathbf B(\xi,\eta)=B(|\xi|^2,|\eta|^2,|\xi-\eta|^2)$ for $\xi,\eta,\xi-\eta\ne0$, homogeneous of degree $-2\kappa$ in $(\xi,\eta)$. Let $M$, $m$ be the largest and the smallest of $|\xi|,|\eta|,|\xi-\eta|$ (later of $|u|,|v|,|u-v|$). (A2) says $|\mathbf B|\le CM^{-\kappa-1}m^{1-\kappa}$.

**Step 1: derivatives.** *For all multi-indices $\alpha,\beta$: $|\partial_\xi^\alpha\partial_\eta^\beta\mathbf B|\le C_{\alpha\beta}|\xi|^{1-\kappa-|\alpha|}|\eta|^{-\kappa-1-|\beta|}$ if $|\xi|\le\frac12|\eta|$; the same with $\xi,\eta$ exchanged if $|\eta|\le\frac12|\xi|$; and with $\zeta=\xi-\eta$, $|\partial_\zeta^\alpha\partial_\eta^\beta\mathbf B(\eta+\zeta,\eta)|\le C_{\alpha\beta}|\zeta|^{1-\kappa-|\alpha|}|\eta|^{-\kappa-1-|\beta|}$ if $|\zeta|\le\frac12|\eta|$.*
Proof of the first statement; the others are the same, since only the names of $P,Q,R$ change. Let $B=\sum_i\beta_iP^{a_i}Q^{b_i}R^{c_i}$. For $|\xi|<|\eta|$, $R^{c}=|\eta|^{2c}\big(1-\frac{2\xi\cdot\eta}{|\eta|^2}+\frac{|\xi|^2}{|\eta|^2}\big)^{c}=|\eta|^{2c}\sum_{n\ge0}h^{(c)}_n(\xi,\eta)$, where $h_n^{(c)}$ is a homogeneous polynomial of degree $n$ in $\xi$, homogeneous of degree $-n$ and smooth in $\eta\ne0$; for $|\xi|\le\frac12|\eta|$ the series and all its derivatives converge absolutely and uniformly on compact sets of $\eta\neq 0$. So
$\mathbf B=\sum_i\sum_n\beta_i|\xi|^{2a_i}|\eta|^{2b_i+2c_i}h_n^{(c_i)}(\xi,\eta)$. Fix $\eta$ and the direction of $\xi$ and let $|\xi|\to0$: the sum of all terms with the same exponent $e=2a_i+n$ is $|\xi|^e$ times a function of $\eta$ and the direction, and there are finitely many exponents below any bound. By (A2) $\mathbf B=O(|\xi|^{1-\kappa})$, so the sums that belong to exponents $e<1-\kappa$ vanish identically. Remove these terms: $\mathbf B=\sum_i\beta_i|\xi|^{2a_i}|\eta|^{2b_i+2c_i}H_i$, $H_i=\sum_{n\ge n_i}h_n^{(c_i)}$, $n_i\ge0$, $2a_i+n_i\ge1-\kappa$. For $|\eta|=1$, $|\xi|\le\frac12$: $|\partial_\xi^\alpha\partial_\eta^\beta H_i|\le C|\xi|^{\max(n_i-|\alpha|,0)}$, and so $|\partial_\xi^\alpha\partial^\beta_\eta\mathbf B|\le C|\xi|^{1-\kappa-|\alpha|}$. The general case follows by homogeneity. $\square$

**Step 2: the kernel $D$ and (A2) for the order $s$.** By (A2), $\kappa-1<d$ and $2\kappa<2d$, $\mathbf B$ is locally integrable on $\mathbb R^{2d}$ and bounded at infinity in the mean; it is a tempered distribution. Let $\mathbf D(u,v)=\iint\mathbf B(\xi,\eta)e^{i(u\cdot\xi-v\cdot\eta)}d\xi d\eta$ in the sense of distributions. *$\mathbf D$ is a locally integrable function, continuous for $u,v,u-v\ne0$, and $|\mathbf D|\le CM^{-s-1}m^{1-s}$.*
Proof. Let $\theta_1,\theta_2,\theta_3$ be smooth on $\mathbb R^{2d}\setminus0$, homogeneous of degree $0$, $\theta_1=1$ for $|\xi|\le\frac1{16}|\eta|$ and $=0$ for $|\xi|\ge\frac18|\eta|$, $\theta_2$ the same with $\xi,\eta$ exchanged, $\theta_3=1$ for $|\xi-\eta|\le\frac1{16}|\eta|$ and $=0$ for $|\xi-\eta|\ge\frac18|\eta|$; $\theta_0=1-\theta_1-\theta_2-\theta_3$.
*$\theta_1\mathbf B$:* with a dyadic partition of unity in $|\xi|$ and $|\eta|$, $\theta_1\mathbf B=\sum_{j<k}\mathbf B_{jk}$, where $\mathbf B_{jk}$ is supported in $\{|\xi|\sim2^j,|\eta|\sim2^k\}$ and $|\partial_\xi^\alpha\partial_\eta^\beta\mathbf B_{jk}|\le C2^{j(1-\kappa-|\alpha|)}2^{k(-\kappa-1-|\beta|)}$ by Step 1. Integrating by parts, for every $N$, with $d-\kappa=s$,
$$|\widehat{\mathbf B_{jk}}(u,v)|\le C_N\,2^{j(s+1)}2^{k(s-1)}(1+2^j|u|)^{-N}(1+2^k|v|)^{-N}.$$
Since $s>1$, the sum over all $j,k$ is $\le C|u|^{-s-1}|v|^{1-s}$, and since $\sum_{j<k}2^{j(s+1)}\le C2^{k(s+1)}$ it is also $\le C\sum_k2^{2sk}(1+2^k|v|)^{-N}\le C|v|^{-2s}$. If $|v|\le|u|$, then $M\le2|u|$, $m\le|v|$, and the first bound is $\le CM^{-s-1}m^{1-s}$; if $|v|>|u|$, then $M\le2|v|$, $m\le|v|$, and the second one is $\le CM^{-s-1}m^{1-s}$. The sum converges locally uniformly for $u,v\ne0$, and by these bounds in $L^1_{loc}(\mathbb R^{2d})$ (as $s<d$).
*$\theta_2\mathbf B$:* by symmetry. *$\theta_3\mathbf B$:* with $\xi=\eta+\zeta$ the exponent is $u\cdot\zeta+(u-v)\cdot\eta$; the same argument with $(\zeta,\eta;u,u-v)$ in place of $(\xi,\eta;u,v)$. *$\theta_0\mathbf B$* is smooth on $\mathbb R^{2d}\setminus0$ and homogeneous of degree $-2\kappa$; so its Fourier transform is smooth on $\mathbb R^{2d}\setminus0$ and homogeneous of degree $-2d+2\kappa=-2s$, hence $\le CM^{-2s}\le CM^{-s-1}m^{1-s}$, and locally integrable. $\square$
$\mathbf D$ is homogeneous of degree $-2s$. Since $\mathbf B$ is invariant under $O(d)$ and symmetric, $\mathbf D(gu,gv)=\mathbf D(u,v)$ for $g\in O(d)$, and $\mathbf D(v,u)=\mathbf D(-u,-v)=\mathbf D(u,v)=\overline{\mathbf D(u,v)}$. So $\mathbf D(u,v)=D(|u|^2,|v|^2,|u-v|^2)$ with a real continuous function $D(P,Q,R)=D(Q,P,R)$ on $\mathcal T$, homogeneous of degree $-s$: a kernel of order $s$ with (A2).

**Step 3: (A1).** For the triangle $x=0$, $y=u$, $z=v$ the values of $D$ at the three vertices are $\mathbf D(u,v)$, $\mathbf D(-u,v-u)$, $\mathbf D(-v,u-v)$. In $\mathbf D(-u,v-u)$ the exponent is $u\cdot(\eta-\xi)-v\cdot\eta$; substituting $\xi'=\eta-\xi$, $\eta'=\eta$ we see that $\mathbf D(-u,v-u)$ is the Fourier transform, in the same sense, of $\mathbf B(\eta'-\xi',\eta')=B(\hat R,\hat Q,\hat P)$, where $\hat P=|\xi'|^2$, $\hat Q=|\eta'|^2$, $\hat R=|\xi'-\eta'|^2$. In $\mathbf D(-v,u-v)$ the exponent is $-u\cdot\eta-v\cdot(\xi-\eta)$; with $\xi'=-\eta$, $\eta'=\xi-\eta$ it is the Fourier transform of $\mathbf B(\eta'-\xi',-\xi')=B(\hat R,\hat P,\hat Q)$. (The substitutions have determinant $\pm1$.) So
*the vertex sum of $D$ is the Fourier transform of the vertex sum of $B$*, and this holds for every kernel of order $\kappa$ for which the integrals make sense, in particular for $T_\kappa(\hat P,\hat Q,\hat R)=K_\kappa(\xi)\cdot K_\kappa(\eta)$ (locally integrable, since $\kappa<d$), whose vertex sum is $p_\kappa$. Now
$$\int K_\kappa(\xi)e^{iu\cdot\xi}d\xi=i\,a\,K_s(u),\qquad a=\pi^{d/2}2^s\,\frac{\Gamma(\frac{s+1}2)}{\Gamma(\frac{\kappa+1}2)}>0 ,$$
(formula (2.1) below for $l=1$, $\tau=0$), so the Fourier transform of $T_\kappa$ is $(iaK_s(u))\cdot(-iaK_s(v))=a^2K_s(u)\cdot K_s(v)$, with vertex sum $a^2p_s$. By (A1) for $B$, the vertex sum of $D$ is $c_Ba^2p_s$, first as distributions, then on $\mathcal T$ by continuity. This is (A1), with $c_D=c_Ba^2>0$.

**Step 4: the multipliers.** For $f\in C_c^\infty(\mathbb R^d\setminus0)$ let $f^\natural(\xi)=\int f(u)e^{iu\cdot\xi}du$, a Schwartz function. By definition of $\mathbf D$
$$\iint\mathbf D(u,v)f(u)\overline{f(v)}dudv=\iint\mathbf B(\xi,\eta)f^\natural(\xi)\overline{f^\natural(\eta)}d\xi d\eta .$$
By [N], 2.2, $\mathbf B(\xi,\eta)=(|\xi||\eta|)^{-\kappa}\beta(\log\frac{|\xi|}{|\eta|},2\omega\cdot\omega')$ with $\beta(\cdot,2\omega\cdot\omega')\in L^1(\mathbb R\times S^{d-1})$, and $h(t,\omega)=e^{(d-\kappa)t}f^\natural(e^t\omega)$ is in $L^1\cap L^2(dt\,d\sigma)$ because $0<\kappa<d$. So the computation of [N], 2.2 (Young's inequality, Funk–Hecke, Plancherel) is valid, and the right side is $\sum_{l,m}\int b^B_l(\tau)\big|\int|\xi|^{-\kappa-i\tau}Y_{lm}(\tfrac\xi{|\xi|})f^\natural(\xi)d\xi\big|^2d\tau$. In the same way, by (A2) for $D$, the left side is $\sum_{l,m}\int b^D_l(\tau)|\int|u|^{-s-i\tau}Y_{lm}(\frac u{|u|})f(u)du|^2d\tau$ with continuous bounded even functions $b_l^D$. We use the classical formula (Stein, *Singular integrals*, Chapter III, Theorem 5)
$$\int|\xi|^{-a}Y_{lm}\big(\tfrac\xi{|\xi|}\big)e^{iu\cdot\xi}d\xi=i^l\pi^{d/2}2^{d-a}\frac{\Gamma(\frac{l+d-a}2)}{\Gamma(\frac{l+a}2)}\,|u|^{a-d}\,Y_{lm}\big(\tfrac u{|u|}\big),\qquad0<\operatorname{Re}a<d, \tag{2.1}$$
in the sense of distributions, with $a=\kappa+i\tau$:
$$\int|\xi|^{-\kappa-i\tau}Y_{lm}f^\natural(\xi)d\xi=g_l(\tau)\int|u|^{-s+i\tau}Y_{lm}f(u)du,\qquad|g_l(\tau)|^2=\pi^d2^{2s}\Big|\frac{\Gamma(\frac{l+s-i\tau}2)}{\Gamma(\frac{l+\kappa+i\tau}2)}\Big|^2 .$$
For $f=\phi(|u|)Y_{lm}(\frac u{|u|})$, $\phi\in C_c^\infty(0,\infty)$ real, both sides are integrals of $|\tilde\phi(\tau)|^2$, $\tilde\phi(\tau)=\int\phi(\rho)\rho^{d-1-s-i\tau}d\rho$, against $b^D_l$ and against $b_l^B|g_l|^2$ (even functions; $|g_l|$ grows at most like a power). Letting $\phi$ concentrate at the frequencies $\pm\tau_0$ we get $b_l^D(\tau_0)=|g_l(\tau_0)|^2b^B_l(\tau_0)$ for all $\tau_0$, the formula of Theorem 1.

**Step 5: (A3).** The Gamma functions in $g_l$ have no poles and no zeros for real $\tau$, since $l+s>0$ and $l+\kappa>0$; by Stirling's formula $|g_l(\tau)|^2\ge c_l(1+|\tau|)^{-|s-\kappa|}$. So the lower bounds in (A3) for $b^B_l$ give those for $b^D_l$: $(s,d)$ is positive. $\square$

## 3. Proof of the corollaries

**Corollary 2.** The form of order $13$ of [N], Proposition 4.1, is $B=VL$ with $L$ a finite sum of monomials with integer exponents; so $B$ is a finite sum of monomials. It satisfies (A1), (A2) ([N], Lemma 2.1) and (A3)$_{d'}$ for every integer $d'\ge15$ ([N], Proposition 2.5). By Theorem 1 with $\kappa=13<d'-1$: **$(d'-13,d')$ is positive for every integer $d'\ge15$.**
Let $s>1$ be real and $d$ an integer with $0<d-s\le13$. Take an integer $d'\ge\max(15,s+14)$ and put $s'=d'-13$, $j=s'-s=d'-13-s$. Then $j\ge1$; $j\le d'-d$ because $d-s\le13$; so $d<d'$; and $s'-j=s>1$. By [N], Theorem 3(ii), $(s,d)=(s'-j,d)$ is positive. $\square$

**Corollary 3.** The forms of Table 2 of [N] are finite sums of monomials with real exponents that satisfy (A1), (A2), (A3)$_{d_1}$ ([N], Propositions 2.6 and 5.1), and $s_1<d_1-1$. Theorem 1 gives the 14 dual pairs. By [N], Theorem 3, a positive pair $(s_1,d_1)$ gives all $(s,d)$ with $s=s_1$, $d\le d_1$, and all with real $s\le s_1-1$, $d-s\le d_1-s_1$. That these ranges, for the 28 pairs, together with $\min(s,d-s)\le13$, contain all real $s$ for $d\le51$ and all integers for $d\le53$ is a finite check with integers (`code_A4/coverage.py`; for the 14 original pairs alone it gives $d\le50$ and $d\le52$, as in [N]).
By hand for $d=51$: by $\min(s,51-s)\le13$ only $13<s<38$ is left. $13<s\le14$: $(15,56)$; $14<s\le16$: $(17,56)$; $16<s\le18$: $(19,56)$; $18<s\le19$: $(20,53)$; $19\le s\le20$: $(21,53)$; $20<s\le21$: $(22,53)$; $21\le s\le22$: $(23,53)$; $22<s\le23$: $(24,53)$; $23\le s\le24$: $(25,53)$; $24<s\le25$: $(26,53)$; $25\le s\le26$: $(27,53)$; and so on up to $s=38$ in the same way. $\square$

## 4. Checks

`code_A4/check_duality.py` (floating point; output `check_duality.txt`; no proof depends on it): for $\kappa=5$, $d=7$, $s=2$ the kernel $D$ was computed *from the multipliers of Theorem 1 alone* (sum over $l$, integral over $\tau$), for five triangles and three kernels of order $5$. For the null form $V[(P-Q)(P-R)(Q-R)R(PQR)^{-3}]$ the vertex sum of $D$ is $0$ (up to $10^{-6}$, single values of order $10^{-1}$); for the kernel $VL_0$ and for the positive form of order $5$ of [N] the vertex sum divided by $p_2$ is the same number $2.96977$ for all triangles (relative deviation $10^{-5}$).
By hand: for the kernels of `riesz-square-function` the formula of Theorem 1 with (A1) normalized reproduces their constant $c(s,d)=\pi^{d/2-1}\Gamma(\frac{d+1-s}2)/\Gamma(\frac{s-1}2)$ from $c(d-s,d)$.

## 5. Remarks

1. *What to attack first:* Step 1 (the removal of the terms with exponent $<1-\kappa$); the sum over $j<k$ in Step 2, where $s>1$ is used, and the $L^1_{loc}$ convergence (no measures on $u=0$, $v=0$, $u=v$ appear); the two substitutions in Step 3; the extension of (A3) to the Schwartz function $f^\natural$ in Step 4; the use of [N], Theorem 3(ii), for a kernel $D$ that is not a sum of monomials (its proof uses only (A1), (A2), (A3)).
2. *Limits.* By [N2] (= `riesz-null-forms-integer/constructor_A2.md`), Theorem 6, no pair with $s\ge62$, $d-s\ge36$ or $s\ge32$, $d-s\ge60$ is positive. So Corollary 2 cannot be extended to all pairs. The numerical remarks of [N] (orders above $13$ to $15$ seem to fail in high dimensions) suggest, by duality, that $13$ is close to the true width of the strip.
3. *For the square function a weaker property is enough, but it does not seem to reach further.* [sketch, not used] For (iii)⇒(i) it suffices to have a kernel $N$ with (A2), with vertex sum $c\,p_s$ for some real $c$ of any sign (or $0$), with $b_l$ as in (A3) for $l\ne1$, and with $b_1(\tau)\ge0$ only for $|\tau|\ge T$. Indeed, let $\mathcal Q_c$ be the sum of $\Lambda^2\nu(\mathbb R^d)$, $\int|R^s_\delta\nu|^2d\nu$ and the integrals of the squares of all averages with cancellation, with polynomial weights in $l$. Propositions 3 and 4 of [A3] hold with $\mathcal Q_c$ in place of $\mathcal Q_\delta$ for every pair $1<s<d$, without positivity. So $F(\tau)=\int|Z_\tau|^2d\nu$ ([A3], Section 5) has $|F''|\le C\mathcal Q_c$ on $[-T,T]$. The square function controls $\int_{-T}^T|m|^2F\,d\tau$ with an analytic function $m\not\equiv0$; since $F\ge0$, comparison with the values near, but not at, the finitely many zeros of $m$ gives $F\le C(\varepsilon)(\int S_\nu^2d\nu+\Lambda^2\nu(\mathbb R^d))+C\varepsilon^2\mathcal Q_c$ on $[-T,T]$. The kernel $N$ (mixed with $B^R$ as in Lemma 1 of [A3]) gives $\mathcal Q_c\le C\sup_{[-T,T]}F+C\Lambda^2\nu(\mathbb R^d)$, and one absorbs.
 [numerical; `code_A4/lp_weaker.py`] For $s=15$ and all dimensions at once, linear programming in the class of [N] (vertex sum $c\,p_s$, $c$ free; powers of $D/(PQR)$ up to $K=3$) finds no such kernel, and not even one with $b_l\ge0$ for even $l$ and $b_l>0$ only for odd $l\ge3$, which is the least one needs for odd kernels; for $s=13$ it finds both. So also for N058 the three-point method seems to end near $\min(s,d-s)=13$ in high dimensions.

## 6. Times (PT, 22 December 2026)

05:28–05:33 the duality, found while looking for pairs beyond [N]; 05:36–05:44 numerical check, coverage; 05:44–05:49 this text and a second reading of the proof; 05:48–06:13 linear programming for Remark 3; 06:11–06:15 Remark 3, Section 7.

## 7. Proposed sheet text for N058, all $s$ (LaTeX; replaces Section 9 of [A3])

```latex
\textbf{Answer for most pairs $(s,d)$.} Let $0<s\le13$ and $d>s$, or $d-13\le s<d$, or $d\le51$ and $0<s<d$.
\begin{theorem*}
There are $M$ and $C$ such that for every finite measure $\nu$ with $\nu(B(x,r))\le\Lambda r^s$, every $\delta>0$ and every odd kernel $K$ with
$|\partial^\alpha K(u)|\le|u|^{-s-|\alpha|}$ for $|\alpha|\le M$
\[\int|T_{K,\delta}\nu|^2d\nu\le C\Bigl(\int S_\nu^2\,d\nu+\Lambda^2\nu(\R^d)\Bigr),\qquad
\int|T_{K,\delta}\nu|^2d\nu\le C\Bigl(\int|R^s_\delta\nu|^2d\nu+\Lambda^2\nu(\R^d)\Bigr).\]
\end{theorem*}
So for these pairs (iii) implies (i), and (ii) implies (i), already if only the Riesz transform is bounded. For $s\ge1$ the proofs use neither the energies (iv)
nor planes nor compactness; for $s<1$ the density of the Wolff energy appears as an intermediate quantity.
The statements are known \cite{JNT18}; the proofs are new.
Open, as direct implications: $s>13$, $d-s>13$, $d\ge52$.

\emph{Idea for $s>1$.} (1) The shapes of triangles form the hyperbolic plane. A form at one scale is, up to forms with vanishing sum over the three vertices, quadratic in averages
of $\nu$ with cancellation if and only if it vanishes on the ``fractional $s$-planes'' $\int F\,\mathrm{Area}^{s-3}\,d|x-y|^2d|x-z|^2d|y-z|^2$ and on their derivative in $s$;
this follows from explicit identities in $U(\mathfrak{sl}_2)$. (2) For two scales of an odd kernel one uses antisymmetry in the finer scale and Taylor's formula, and moves both averages
to a common scale; the forms at one scale that remain vanish on fractional $s$-planes. (3) The averages with cancellation are controlled by the Riesz transform,
because $\int|R^s\nu|^2d\nu$ is a sum of non-negative square functions (N041); this is known for $s\le13$ and for $d\le50$, and it is invariant under $s\leftrightarrow d-s$
by the Fourier transform.
```

---

# Errata after the audit (22 December 2026)

From `audit_hostile_A4.md`, Section 4, and `blind_reconstruction_A4.md`. The audited text has md5 dc5ae677a14710a52c5f63b6ac2ae6ca; only this section was added. No proof changes.

1. **(F1) Step 2, first sentence.** Instead of "bounded at infinity in the mean; it is a tempered distribution" read "homogeneous; hence it is a tempered distribution".
2. **(F2) Formula (2.1).** The cited theorem is for real exponents and $l\ge1$. For complex $a$ use analytic continuation, for $l=0$ the formula for Riesz potentials; or prove (2.1) directly for all $l\ge0$ and $0<\operatorname{Re}a<d$: integrate Hecke's identity for $P_l(\xi)e^{-t|\xi|^2}$ against $t^{(l+a)/2-1}dt$ (blind reconstruction, (T1)).
3. **(F3) Theorem 1.** The exponents satisfy $a+b+c=-\kappa$ (terms of other degrees cancel). (A2) is assumed for all triples in $\mathcal T$, degenerate ones included; Step 1 uses this.
4. **(F4) Corollary 3.** The forms of Table 2 of [N] have integer exponents.
5. **(F5) Consequence (b).** [N], Theorem 2 is for $s>1$. Read "for integers $n\ge2$ with $d-n\le13$" ($n=1$ is classical), and "for non-integer $s>1$" in N041, N045, N056.
6. **(F6) Open range.** For $52\le d\le57$ some pairs with $s>13$, $d-s>13$ are settled by Corollary 3, among them all integers $s$ if $d\le53$. So the open pairs satisfy $s>13$, $d-s>13$, $d\ge52$ ($d\ge54$ for integers; first open integers: $d=54$, $20\le s\le34$), but not all these pairs are open.
7. **(F7) Kernels.** For pairs that come from Theorem 1 the kernel in the identity of N041 and in the criterion of N037 is $D$, explicit through its multipliers, and in general not a finite sum of monomials.
8. **(F8, F9) Section 7** is replaced by the text on the sheet N058.
9. **Symmetry.** It is not claimed that the set of pairs in Corollaries 2 and 3 is invariant under $s\leftrightarrow d-s$. For non-integer $s$ the rules of [N], Theorem 3, give for example $(39.5,54)$ but not $(14.5,54)$.
10. **Where the monomials are used.** Only in Step 1. Theorem 1 holds for every kernel with (A1), (A2), (A3)$_d$ and the derivative bounds of Step 1 (auditor and blind reconstruction, Remark 4).
