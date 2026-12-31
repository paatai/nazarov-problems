Curated by Paata Ivanisvili

# Blind reconstruction: order 15 (n045_P15.md, md5 6791c58fb0ff01ab78f7525231a95fcc)

Started 30 December 2026, 15:14 PT; last change 20:22 PT. Files read: the statements file; from targets/riesz-null-forms-integer only blind_statements_A.md, constructor_A.md ([A]) and constructor_A4.md ([A4]). No other file about the problem was opened; no level 2 information was asked for.

| Statement | Verdict | Level | Where |
|---|---|---|---|
| Theorem 1: $(s,d)$ is positive if $1<s\le15$ or $d-s\le15$ | **PROVED** (computer-assisted, own kernel) | 1 | Sections 1–4 |
| Corollary 2 (i), (ii) | **PROVED** (from Theorem 1 by [A, Theorem 2]) | 1 | Section 3 |
| Proposition 4: one kernel of order 15 that is positive in every dimension $d\ge16$ | **PROVED**: exact rational conditions and rigorous ball arithmetic | 1 | Section 4 |

**Idea.** (1) Integer exponents, as in [A], fail at order 15. I use monomials $P^{-a}Q^{-b}R^{-c}$ with *complex* exponents, real parts in $\frac12\mathbb Z$ and imaginary parts $0,\pm1$; the formula for the multipliers and the bounds (A2) stay the same (Sections 1, 2). (2) One such kernel $B=VL$ with 308 terms is positive in all dimensions (Section 4). (3) The duality of [A4] and the change of dimension of [A] give from this one kernel all pairs of Theorem 1, for real $s$, without a separate argument for $14<s<15$ (Section 3).

Programs, certificate and output: folder `n045_P15_blind_code/` (`certificate.json` md5 cf83580b9f7bc6d09cc3e6ea2f21fda4).

## 1. The class of kernels (complex exponents)

Notation of [A], [A4]: $P,Q,R$ squared distances, $C=P+Q-R$, $\mathcal T$ the set of triples of distinct points, $M,\mu$ largest and smallest distance, $V=P\partial_P-Q\partial_Q+(P-Q)\partial_R$, $\Box=\partial_P\partial_Q+\partial_Q\partial_R+\partial_R\partial_P$. Here $s=15$, $H=8$. For $n\ge0$ and $\eta\in\mathbb R$ put $z=z_n(\eta)=\frac{15+n}2+i\eta$; $\tau=2\eta$.

**Class $\mathcal C$.** $L=\operatorname{Re}\mathcal L$, $\mathcal L=\sum_j\lambda_j\,(P^{-a_j}Q^{-b_j}-P^{-b_j}Q^{-a_j})R^{-c_j}$, a finite sum, $\lambda_j,a_j,b_j,c_j\in\mathbb C$, $a_j+b_j+c_j=15$, with
- (E1) $\operatorname{Re}c_j\le7$; every $e\in\{a_j,b_j\}$ satisfies $\operatorname{Re}e\le7$, or $\operatorname{Re}e=\frac{15}2$, or $e=8$;
- (E2) for every number $e$ with $\operatorname{Re}e=\frac{15}2$ or $e=8$: $\ \sum_{b_j=e}\lambda_j-\sum_{a_j=e}\lambda_j=0$;
- (E3) $V\mathcal L(P,Q,R)+V\mathcal L(P,R,Q)+V\mathcal L(Q,R,P)=28\,p_{15}(P,Q,R)$.

(The forms of [A] are the case of integer exponents. New are real parts in $\frac12\mathbb Z$ and imaginary parts; with integer exponents alone linear programming finds nothing at order 15.) The kernel is $B=VL$; it is real, symmetric in $P,Q$, homogeneous of degree $-15$.

**Lemma 1.** *Let $L\in\mathcal C$, $B_k=\Box^kVL$, $s_k=15+2k$, $k\ge0$. Then $B_k$ is a kernel of order $s_k$ with (A1), (A2), and its first derivatives are $O(M^{-s_k-1}\mu^{-s_k-1})$ on $\mathcal T$.*

*Proof.* (A1): for $k=0$ this is (E3). $\Box$ commutes with permutations and $\Box p_s=(\frac{s+1}2)^2p_{s+2}$ [A4, Lemma 6(i)].
*Bounds.* Let $M=1$ (homogeneity). For $\mu\ge\frac14$ use compactness.
*Case $\mu=|y-z|<\frac14$.* Then $P,Q\in[\frac9{16},1]$, $(P-Q)^2\le4R$. Let $\mathcal T_w$ be the set of finite sums of terms $(P-Q)^iR^{\beta}g(P,Q,R)$, $i\ge0$ an integer, $\beta\in\mathbb C$, $g$ smooth on a neighbourhood of $[\frac9{16},1]^2\times[0,\frac1{16}]$, $\operatorname{Re}\beta+\frac i2\ge w$. They are $O(R^w)$. $P^{-a}Q^{-b}-P^{-b}Q^{-a}=(P-Q)g(P,Q)$ with smooth $g$, so $\mathcal L$ is a sum of terms $(P-Q)R^{-c}g$, and
$$V[(P-Q)R^{-c}g]=(P+Q)R^{-c}g-c(P-Q)^2R^{-c-1}g+(P-Q)R^{-c}Vg\in\mathcal T_{-7}.$$
$\Box=\partial_P\partial_Q+\partial_R(\partial_P+\partial_Q)$ maps $\mathcal T_w$ into $\mathcal T_{w-1}$ ($\partial_P+\partial_Q$ does not act on $P-Q$), and so do $\partial_P,\partial_Q,\partial_R$. So $B_k=O(R^{-7-k})=O(\mu^{1-s_k})$, and the first derivatives are $O(R^{-8-k})=O(\mu^{-s_k-1})$.
*Case $\mu=|x-y|<\frac14$.* Then $Q,R\in[\frac9{16},1]$, $(Q-R)^2\le4P$. Let $\mathcal T'_w$ be the set of finite sums of $(Q-R)^iP^\beta g(P,Q,R)$, $g$ smooth near $[0,\frac1{16}]\times[\frac9{16},1]^2$, $\operatorname{Re}\beta+\frac i2\ge w$. Collect the powers of $P$: $\mathcal L=\sum_eP^{-e}g_e(Q,R)$, $g_e=\sum_{a_j=e}\lambda_jQ^{-b_j}R^{-c_j}-\sum_{b_j=e}\lambda_jQ^{-a_j}R^{-c_j}$, homogeneous of degree $e-15$. If $\operatorname{Re}e\le7$, $P^{-e}g_e\in\mathcal T'_{-7}$. If $\operatorname{Re}e=\frac{15}2$, (E2) says $g_e(Q,Q)=0$, so $g_e=(Q-R)\tilde g$ and $P^{-e}g_e\in\mathcal T'_{-7}$. If $e=8$, $g_8=(Q-R)\tilde g$ with $\tilde g(Q,R)=\kappa Q^{-8}+(Q-R)\hat g$, and $Q-R=C-P$; so
$$P^{-8}g_8=\kappa\,C(PQ)^{-8}-\kappa P^{-7}Q^{-8}+P^{-8}(Q-R)^2\hat g .$$
Hence $\mathcal L=\kappa C(PQ)^{-8}+T'$, $T'\in\mathcal T'_{-7}$. $V$ annihilates $C$ and $PQ$, and $V=P\partial_P-Q(\partial_Q+\partial_R)+P\partial_R$ maps $\mathcal T'_w$ into itself. So $V\mathcal L\in\mathcal T'_{-7}$. $\Box=\partial_Q\partial_R+\partial_P(\partial_Q+\partial_R)$ and the first derivatives map $\mathcal T'_w$ into $\mathcal T'_{w-1}$. Conclude as before with $P=\mu^2$. The case $\mu=|x-z|$ follows by the symmetry $P\leftrightarrow Q$. ∎

## 2. The multipliers

As in [A, 2.2, 2.3]: $\beta(t,C)=B(e^t,e^{-t},2\cosh t-C)=\sum_nC^n\beta_n(t)$ for $|C|<2$, $m_n(\tau)=\int\beta_n(t)e^{-i\tau t}dt$.

**Lemma 2.** *Let $L\in\mathcal C$, $B=VL$.* (a) *For $0<\theta<1$ there is $C_\theta$ with $|\beta(t,C)|\le C_\theta e^{-|t|}$ for real $t$ and complex $|C|\le2\theta$.* (b) *For all integers $n\ge0$ and real $\eta$, outside a finite set of values $\eta$,*
$$n!\,m_n(2\eta)=\operatorname{Re}\sum_j\frac{i\eta\,\lambda_j}{\Gamma(c_j)}\Big[\Gamma(\bar z-a_j)\Gamma(z-b_j)-\Gamma(\bar z-b_j)\Gamma(z-a_j)\Big],\qquad z=\tfrac{15+n}2+i\eta,\tag{2.1}$$
*($1/\Gamma(c)=0$ for $c=0,-1$); $m_n$ is real, even and real-analytic, so the singularities of the right side are removable.* (c) *For every integer $d>15$: if $m_n(\tau)\ge0$ for all $n$, then $\hat b_l(\tau)=\sum_{k\ge0}A_{l,l+2k}m_{l+2k}(\tau)$ in dimension $d$, $A_{l,l+2k}=\frac{2\pi^{d/2}(l+2k)!}{k!\,\Gamma(l+k+d/2)}$.*

*Proof.* (a) $\beta$ is even in $t$. For $|t|\le1$ use $\operatorname{Re}R\ge2-2\theta$. Let $t\ge1$, $u=e^{-t}$, $\rho=1-Cu+u^2$; $|\rho-1|\le\frac2e+e^{-2}<0.88$. At $P=\frac1u,Q=u,R=\frac\rho u$ collect the powers of $Q$:
$$\ell=\mathcal L(P,Q,R)=\sum_eu^{15-2e}h_e(u,C),\qquad h_e=\sum_{b_j=e}\lambda_j\rho^{-c_j}-\sum_{a_j=e}\lambda_j\rho^{-c_j},$$
because $u^{a-b+c}=u^{15-2b}$. $h_e$ is analytic for $|u|\le\frac1e$, $|C|\le2$. If $\operatorname{Re}e\le7$, the term and its $t$-derivative ($=-u\partial_u$) are $O(u)$. If $\operatorname{Re}e=\frac{15}2$ or $e=8$, (E2) gives $h_e(0,C)=0$. So for $\operatorname{Re}e=\frac{15}2$ the term is $O(u)$ again; for $e=8$ it is $u^{-1}h_8=\partial_uh_8(0,C)+O(u)$, and $\partial_t$ removes the constant. Hence $\beta=\operatorname{Re}\partial_t\ell=O(u)$ for real $C$, and the complex extension of $\beta$ is $\frac12(\partial_t\ell(t,C)+\overline{\partial_t\ell(t,\bar C)})=O(u)$.
(b) First replace $L$ by $\mathcal L$ (complex kernel, even in $t$); since $\beta_n$ is even, the multipliers of the real part are the real parts. As $R^{-c}=(2\cosh t-C)^{-c}=\sum_n\frac{(c)_n}{n!}C^n(2\cosh t)^{-c-n}$, $\beta_n=\partial_t\ell_n$ with $\ell_n=\sum_j\lambda_j\frac{(c_j)_n}{n!}(e^{(b_j-a_j)t}-e^{(a_j-b_j)t})(2\cosh t)^{-c_j-n}$. For $\operatorname{Re}\nu>|\operatorname{Re}\alpha|$,
$$\int e^{\alpha t}(2\cosh t)^{-\nu}e^{-i\tau t}dt=\Phi(\alpha,\nu):=\tfrac12\Gamma\big(\tfrac{\nu+\alpha-i\tau}2\big)\Gamma\big(\tfrac{\nu-\alpha+i\tau}2\big)/\Gamma(\nu).$$
$\beta_n$ is a finite sum $\sum_ia_ie^{\alpha_it}(2\cosh t)^{-\nu_i}$ and $|\beta_n|\le Ce^{-|t|}$ by (a). $\int\beta_n(2\cosh t)^{-\zeta}e^{-i\tau t}dt$ is analytic in $\zeta$ near $[0,\infty)$ and equals $\sum a_i\Phi(\alpha_i,\nu_i+\zeta)$ for large $\zeta$. The arguments of the Gamma functions in the numerators are $\frac\zeta2$ + an integer + one of $\bar z-a_j,z-b_j,\bar z-b_j,z-a_j$; they are not real for $\zeta\in[0,\infty)$ unless $\eta=\pm\operatorname{Im}e$ for an exponent $e$. So for all other $\eta$ the formula holds at $\zeta=0$. With $\alpha\Phi(\alpha,\nu)-\nu\Phi(\alpha+1,\nu+1)+\nu\Phi(\alpha-1,\nu+1)=i\tau\Phi(\alpha,\nu)$ [A, proof of Lemma 2.3] and $(c)_n/\Gamma(c+n)=1/\Gamma(c)$ one gets (2.1), since $\frac{c+n+b-a}2=\frac{15+n}2-a$. By (a) $m_n$ is analytic for $|\operatorname{Im}\tau|<1$.
(c) is [A, Lemma 2.4 (i)]; its proof uses only (a) and (A2). ∎

**Lemma 3.** *Let $L\in\mathcal C$ and suppose that for some $\varepsilon_0>0$*
$$n!\,m_n(2\eta)\ \ge\ \varepsilon_0\,\eta^2\,|\Gamma(z)|^2\,|z|^{-9}\quad(n=0,1,2,\dots,\ \eta\in\mathbb R,\ z=\tfrac{15+n}2+i\eta),\qquad m_1(0)>0.\tag{2.2}$$
*Then $B=VL$ satisfies (A3)$_d$ for every integer $d>15$. So $(15,d)$ is positive with the kernel $B$ for all $d\ge16$.*

*Proof.* Fix $d,l$. By Lemma 2(c), $\hat b_l(\tau)\ge A_{l,l+2k}m_{l+2k}(\tau)$ for each $k$. Let $y=\frac{15+l}2+k$. Since $\sum_{j\ge0}(y+j)^{-2}\le\frac1{y-1}$,
$$|\Gamma(y+i\eta)|^2=\Gamma(y)^2\prod_{j\ge0}\Big(1+\frac{\eta^2}{(y+j)^2}\Big)^{-1}\ge\Gamma(y)^2e^{-\eta^2/(y-1)}.$$
Take $k=\lceil\eta^2\rceil$: then $y-1\ge\eta^2$, and $\hat b_l(\tau)\ge2\pi^{d/2}\varepsilon_0e^{-1}\eta^2\,\Gamma(y)^2\,[k!\,\Gamma(l+k+\frac d2)]^{-1}|y+i\eta|^{-9}\ge c_l\tau^2(1+|\tau|)^{-N_l}$ by Stirling's formula. For $l=1$ use in addition $\hat b_1\ge A_{1,1}m_1$, $m_1$ continuous and $m_1(0)>0$. Continuity, boundedness and evenness of $\hat b_l$: [A, 2.2]. ∎

## 3. From one kernel of order 15 to Theorem 1

**Proposition 4 (certificate).** *There is $L\in\mathcal C$ that satisfies (2.2).* (Section 4.)

**Proof of Theorem 1 from Proposition 4.** Let $B=VL$.
*Step 1: $(N-15,N)$ is positive for every integer $N\ge31$.* By Lemma 3, $(15,N)$ is positive with the kernel $B$. [A4, Theorem 8(b)], applied with $s=15$, $s'=N-15>15$, $j=s'-s$ (an integer), gives the kernel $B'=\Box^{j/2}B$ ($j$ even) or $\pi^{-1}I_1\Box^{(j+1)/2}B$ ($j$ odd) for $(N-15,N)$. That theorem is stated for forms with integer exponents; its proof uses of $B$ only that all $\Box^kB$ are kernels of order $s+2k$ with (A1), (A2) and with the bounds for the first derivatives in [A4, Lemma 6(ii)]. For our $B$ this is Lemma 1. (With it [A4, Lemma 6(iii)], $I_2\Box^{k+1}B=\pi^2\Box^kB$, [A4, Lemma 7] and [A4, Theorem 8(a)] apply without change.)
*Step 2: every pair with $s>1$ real and $s<d\le s+15$ is positive.* Choose an integer $N\ge31$ with $N\ge s+16$ and $N>d$. $(s_1,d_1)=(N-15,N)$ is positive. $j:=s_1-s\ge1$; $d_1-d=N-d\ge N-15-s=j$; $s_1-j=s>1$ and $s<d$. By [A, Theorem 3(ii)] $(s,d)$ is positive.
*Step 3: every pair with $1<s\le15$, $d>s$, is positive.* First let $d\ge2s+1$ and put $S=d-s$. Then $S>1$ and $d-S=s\le15$, so $(S,d)$ is positive by Step 2, with some kernel. As $S-s=d-2s\ge1$ and $s>1$, [A4, Theorem 8(a)] (valid for every kernel with (A1), (A2), from the larger to the smaller order) shows that $(d-S,d)=(s,d)$ is positive. If $d<2s+1$, take an integer $d'\ge2s+1$: $(s,d')$ is positive, and $s<d<d'$, so $(s,d)$ is positive by [A, Theorem 3(i)]. ∎

**Remark.** No separate argument is needed for $14<s<15$, and the known case 14 is not used: Theorem 1 follows from Proposition 4, [A, Theorem 3], [A4, Theorem 8] and the lemmas quoted.

**Corollary 2.** The consequences are [A, Theorem 2], which holds for every positive pair. (i) If $s$ is not an integer and $14<s<15$ or $14<d-s<15$, the pair is positive by Theorem 1, and [A, Theorem 2(i),(ii)] are the statements N041 and N045. (ii) For $n=15$ (every $d\ge16$) and for $n=d-15$ ($d\ge17$) the pair $(n,d)$ is positive, and [A, Theorem 2(iii)] is N050. ∎

## 4. The certificate (proof of Proposition 4)

**4.1 The certificate.** `certificate.json` contains 308 terms $(a_j,b_j,c_j,\lambda_j)$: $a_j,b_j,c_j\in\frac12\mathbb Z+i\{0,1,-1\}$ and $\lambda_j\in\mathbb Q(i)$, given as fractions. `vlib.py` (function `algebra`) checks (E1), (E2), (E3) in exact rational arithmetic: $V$ applied to $\lambda(P^{-a}Q^{-b}-P^{-b}Q^{-a})R^{-c}$ gives the symmetric monomials with exponents $(a,b,c)$, $(a-1,b,c+1)$, $(a,b-1,c+1)$ and coefficients $\lambda(b-a)$, $-\lambda c$, $\lambda c$; (E3) says that the coefficients belonging to one unordered triple of exponents add up to $14$ for $\{7,8,0\}$, to $-7$ for $\{8,8,-1\}$, and to $0$ for all other triples.

**4.2 What has to be shown.** Put $X_b(z)=z^4\Gamma(z-b)/\Gamma(z)$ and $K_j=i\lambda_j/\Gamma(c_j)$. By (2.1), with $\bar z$ the conjugate of $z=\frac{15+n}2+i\eta$,
$$n!\,m_n(2\eta)\,\frac{|z|^8}{|\Gamma(z)|^2}=\eta\,G(z)=:E_n(\eta),\qquad G(z)=\operatorname{Re}\sum_jK_j\big[X_{a_j}(\bar z)X_{b_j}(z)-X_{b_j}(\bar z)X_{a_j}(z)\big].\tag{4.1}$$
So (2.2) is equivalent to: $G(z)\ge\varepsilon_0\sin(\arg z)$ for $\eta>0$, and $E_1(0)>0$. $E_n$ is even and real-analytic for $|\operatorname{Im}\eta|<\frac12$, and $E_n(0)=0$ for $n\ne1$: for $n\ge2$ all terms of $G$ are regular at $\eta=0$ and cancel; for $n=0$ the terms with the exponent $\frac{15}2$ have a pole at $\eta=0$ and contribute to $E_0(0)$ the number $2\operatorname{Re}\sum\pm\lambda_j\cdot$const, which is $0$ by (E2); all other terms cancel at $\eta=0$. We prove (2.2) with $\varepsilon_0=4\cdot10^{-7}$ in three regions.

**4.3 Region (i): $|z|\le30$, that is $n=0,\dots,44$** (`v1.py`). For each $n$ the interval $0\le\eta\le(900-(\frac{15+n}2)^2)^{1/2}$ is covered by intervals of half-length $\delta=0.06$. On each of them $E_n$ is expanded in its Taylor polynomial of degree $29$ at the centre; the coefficients are computed in ball arithmetic (360 bits) from power series of $\Gamma$. The remainder is at most $S(\delta/\rho)^{30}/(1-\delta/\rho)$, $S$ a bound for $\sum_j|K_j||\eta|(\dots)$ on the circle $|h|=\rho=0.4$, obtained from 16 balls that cover the circle; there all poles are at distance $\ge\frac12$ from the real axis, except those with $\eta=0$ or $\eta=\pm1$ described next.
Poles: for $n=1$, $b=8$ and for $n=0$, $b=\frac{15}2$ the factor $\eta$ in $E_n$ is multiplied into $\Gamma(z-b)=\Gamma(i\eta)$ exactly. For $n=0$ and the exponents $\frac{15}2\pm i$ single terms have poles at $\eta=\pm1$, but $E_0$ is analytic there; so one only needs circles that stay away from $\pm1$ ($\rho=0.2$ and degree $63$ if the distance of the centre to $1$ is between $0.27$ and $0.53$).
The inequality $E_n(\eta)\ge\varepsilon_0\eta^2/|z|$ is then verified for the polynomial minus the remainder by bisection in ball arithmetic; near $\eta=0$, $n\ne1$, for $E_n/\eta^2$, using that the coefficients of $\eta^0,\eta^1$ vanish exactly.

**4.4 Bounds for $X_b$ at large $|z|$.** *Lemma 5.* (a) *If $|z|\ge13$, $|\arg z|\le2.45$, $\operatorname{Re}b_0\in\{0,\frac12\}$, $\operatorname{Im}b_0\in\{0,\pm1\}$, then $|\Gamma(z-b_0)z^{b_0}/\Gamma(z)|\le2$.* (b) *If $|z|\ge10^6$, $|\arg z|\le2.1$, $|b|\le8.1$, then $|\Gamma(z-b)z^b/\Gamma(z)-1|\le120/|z|$.*
*Proof.* Stirling's formula: $\log\Gamma(z)=(z-\frac12)\log z-z+\frac12\log2\pi+J(z)$, $|J(z)|\le\frac{\sec^2(\frac12\arg z)}{12|z|}$ for $|\arg z|<\pi$ (Whittaker–Watson, Ch. XII; NIST Handbook, 5.11(ii)). With $x=b/z$ and $\log(1-x)=-x-\frac{x^2}2-\varrho$, $|\varrho|\le\frac{|x|^3}{3(1-|x|)}$,
$$\log\frac{\Gamma(z-b)z^b}{\Gamma(z)}=(b+\tfrac12)x-(z-b-\tfrac12)\big(\tfrac{x^2}2+\varrho\big)+J(z-b)-J(z).$$
(a) $|b_0|\le1.12$, $|x|\le0.087$: the four parts are at most $0.123$, $0.054$ (with $\varrho$: $0.004$ more), $0.079$ ($|z-b_0|\ge11.8$, $|\arg(z-b_0)|\le2.54$) and $0.056$; the sum is $<0.33<\log2$. (b) The sum is at most $(8.6\cdot8.1+33.5+0.8)/|z|\le104/|z|$. ∎
For the other exponents $\Gamma(z-b-1)=\Gamma(z-b)/(z-b-1)$ gives $|X_b(z)|\le2\,|z|^{4-\operatorname{Re}b}e^{2.45|\operatorname{Im}b|}\prod_{i}(1-|b_i|/|z|)^{-1}$, the product over the exponents $b_i=b_0+1,\dots,b$ (function `supX`; for $\operatorname{Re}b<0$ factors $1+|b_i|/|z|$).

**4.5 Region (ii): $z=e^{t+i\theta}$, $3.40\le t\le100$, $0\le\theta\le\frac\pi2$, $\operatorname{Re}z\ge8$ if $t<10$** (`v2.py`). Here $n$ is treated as a *real* variable, $\operatorname{Re}z=\frac{15+n}2$; this contains all $n\ge1$ with $|z|\ge30$. $\zeta\mapsto X_b(e^\zeta)$ is analytic, so with $\zeta=\zeta_0+h_1+ih_2$, $G$ is a power series in $\sigma=h_1+ih_2$ and $\sigma'=h_1-ih_2$, $G=\operatorname{Re}\sum C_{jk}\sigma^j\sigma'^k$. The rectangle is covered by cells $|h_1|\le0.04$, $|h_2|\le\frac\pi{78}$; the last row ends exactly at $\theta=\frac\pi2$ (there $G$ is small and has the slope $-865$). For each cell the coefficients $C_{jk}$, $j,k\le23$, are computed in ball arithmetic (360 bits); the tails are bounded with the supremum of $|X_b|$ on $|\zeta-\zeta_0|\le0.8$ (Lemma 5: there $|z|\ge13$ and $|\arg z|\le2.45$), the terms with $j+k>16$ by absolute values ($|\sigma|,|\sigma'|\le0.081$; this also covers complex $h_2$, which is needed in the first row).
The resulting real polynomial $p(h_1,h_2)$ of degree $16$ is bounded from below on sub-cells: $p\ge$ (exact minimum over the sub-cell of its quadratic Taylor polynomial at the centre) $-$ (cubic terms, absolute values) $-$ (bound of the fourth derivatives over the cell). This part uses double precision; an error allowance of $10^{-11}\sum|\text{coefficient}||h|^{\cdot}$ is subtracted, which is about $100$ times the worst rounding error of these sums. Sub-cells where the bound is not positive are divided again (they overlap by a relative $10^{-8}$).
In the cells at $\theta=0$ $G$ is odd in $\theta$ (exchange $z$ and $\bar z$ in (4.1)), so $G/h_2$ is treated instead. Result: $G\ge6\cdot10^{-7}\sin\theta$.
*The case $n=0$, $|z|\ge30$* is treated separately in one variable (near the line $\operatorname{Re}z=\frac{15}2$ $G$ is small and changes quickly, so it is better not to interpolate between $n=0$ and $n=1$): $z=\frac{15}2+ie^{\sigma}$, $29\le e^\sigma\le e^{10.1}$, with the same method (`region0`).

**4.6 Region (iii): $t\ge100$.** *Lemma 6.* *Let $G_\infty(t,\theta)=\operatorname{Re}\sum_{\operatorname{Re}c_j=7}K_je^{it\operatorname{Im}c_j}\big[e^{i\theta(a_j-b_j)}-e^{-i\theta(a_j-b_j)}\big]$. It has the period $2\pi$ in $t$, and for $|z|=e^t\ge10^7$, $0\le\theta\le\frac\pi2$: $|G-G_\infty|\le\omega(e^t)\sin\theta$,*
$$\omega(r)=4.25\sum_j|K_j|e^{\frac12|\operatorname{Re}(a_j-b_j)|+\frac\pi2|\operatorname{Im}(a_j-b_j)|}\cdot\begin{cases}r^{\operatorname{Re}c_j-7},&\operatorname{Re}c_j\le\frac{13}2,\\400/r,&\operatorname{Re}c_j=7.\end{cases}$$
*Proof.* Write $X_b(z)=z^{4-b}(1+\delta_b(z))$. As $z\bar z=r^2$ and $a_j+b_j+c_j=15$, the $j$-th term of $G$ is $f_j(\theta)=K_jr^{c_j-7}\big[e^{i\theta w}(1+\delta_a(\bar z))(1+\delta_b(z))-e^{-i\theta w}(1+\delta_b(\bar z))(1+\delta_a(z))\big]$, $w=a_j-b_j$. It is an odd analytic function of complex $\theta$, $|\theta|\le\frac12$ ($z=re^{i\theta}$, $\bar z=re^{-i\theta}$), where by Lemma 5(b) $|\delta|\le198/r$. Let $S_j$ be the supremum of $|f_j|$ over this disc and over $[\frac12,\frac\pi2]$; $S_j\le2.02|K_j|r^{\operatorname{Re}c_j-7}e^{\frac12|\operatorname{Re}w|+\frac\pi2|\operatorname{Im}w|}$. By Schwarz' lemma $|f_j(\theta)|\le2\theta S_j\le2.09S_j\sin\theta$ on $[0,\frac12]$, and $|f_j|\le S_j\le2.09S_j\sin\theta$ on $[\frac12,\frac\pi2]$. For $\operatorname{Re}c_j=7$ apply this to the difference of $f_j$ and its term in $G_\infty$; $|(1+\delta)(1+\delta')-1|\le400/r$. ∎
The program gives $\omega(e^{100-2\pi})<7.5\cdot10^{-9}$. For $t\ge100$ choose $t'\in[100-2\pi,100]$ with $t'\equiv t$ modulo $2\pi$. By 4.5 $G(t',\theta)\ge6\cdot10^{-7}\sin\theta$ for all $\theta\in[0,\frac\pi2]$, so $G(t,\theta)\ge(6\cdot10^{-7}-2\omega)\sin\theta\ge4\cdot10^{-7}\sin\theta$.

**4.7 Result of the programs.** `python3 verify_all.py certificate.json 1` (one core; library: ball arithmetic of FLINT/Arb, `python-flint` 0.9; `numpy`). Output (names in the comments of the programs: Lemma R = Lemma 5(a)):

```
terms 308; exact check of (E1),(E2),(E3): OK (152 unordered triples of exponents, side conditions at exponents ['8', '15/2+1i', '15/2', '15/2-1i'])
region (i): E_n(eta) >= 4.0e-07 eta^2/|z| for n=0..44, |z|<=30, and E_1(0)>0: VERIFIED (493s)
n=0, 29<=eta<=exp(10.1): G >= 6.0e-07: VERIFIED, smallest certified G-e0 2.36e-06, 169 intervals (10s)
region (ii): G >= 6.0e-07 sin(theta) for 3.40<=log|z|<=100.0, y>=8 (all theta<=pi/2 for log|z|>=10): VERIFIED; smallest certified G-e0 = 3.62e-06, cells 24139 (567s)
region (iii): omega(exp(t1-2pi/k0)) = 7.48e-09, need 2 omega <= E0/2 = 2.0e-07 : VERIFIED
```

By 4.2–4.6, (2.2) holds with $\varepsilon_0=4\cdot10^{-7}$. **Proposition 4, and with it Theorem 1 and Corollary 2, are proved.** ∎

## 5. Remarks and checks (not part of the proof)

1. *How the certificate was found.* The forms with exponents in a finite set and vertex sum $0$ are a finite-dimensional space over $\mathbb Q(i)$; positivity on a finite set of points $(n,\eta)$ is a linear programme. The solution was rounded to rational numbers and the remaining coefficients were computed exactly from (E2), (E3). Points where the exact form was not positive were added and the programme was solved again, until the rigorous programs accepted it. Exponents: real parts in $\frac12\mathbb Z$, imaginary parts $0,\pm1$; 361 real parameters.
2. *Why complex exponents.* In the normalization $n!\,m_n\ge\epsilon\cdot2\eta^2|\Gamma(z-8)\Gamma(z)|/(|z-8|\,6!)$ the best $\epsilon$ found at order 15 was (numerical): integer exponents and powers of $D=C^2-4PQ$ as in [A]: about $-0.03$; real exponents in $\frac14\mathbb Z$ and one power of $D$: not distinguishable from $0$; the class used here: $+0.0005$. (Order 13, real exponents in $\frac12\mathbb Z$: $+0.018$.) Real exponents give nearly dependent functions; an imaginary shift gives new ones with the same bounds (A2).
3. *Rejected candidates.* Several earlier solutions were positive at all nodes of the programme and negative between them. All were found by the verification or by a finer grid. One error of my own was found by comparing the polynomials with direct evaluation: the library cuts every power series at 10 terms unless told otherwise. The programs now set this limit and assert the length of every series; all results above were computed after this correction.
4. *Independent test of the kernel* (`check_kernel.py`, floating point with 90 digits; the left sides use only the definition of $B=VL$): the vertex sum is $28p_{15}$ at random triangles (relative error below $10^{-77}$); $|B|M^{16}\mu^{14}$ stays bounded for $\mu=10^{-1},\dots,10^{-4}$ in both degenerations; $m_0(1)=1.5533123928736$, $m_0(4)=0.00033095014623226$, $m_1(2)=0.21556029623269$, $m_2(1)=0.0039039287218566$ by numerical integration of $B$, the same 14 digits as (2.1).
5. *What an auditor should check first.* (a) Lemma 1, second case: the leading term at $e=8$ is annihilated by $V$; (E2) is needed for complex exponents with real part $\frac{15}2$ too. (b) Section 3, Step 1: that the proof of [A4, Theorem 8(b)] uses only Lemma 1. (c) 4.5: the double precision part and the first row. (d) An own evaluation of $G$ from `certificate.json` and (4.1); `check_random.py` does this at 20000 random points ($n$ up to $10^{12}$): all values are positive, the smallest value of $n!\,m_n|z|^9/(\eta^2|\Gamma(z)|^2)$ is $9.9\cdot10^{-6}$, proved is $\ge4\cdot10^{-7}$.
6. *Not claimed.* Nothing for $\min(s,d-s)>15$ beyond [A], [A4]. The margin at order 15 is small in this class; short tests at order 16 with real exponents gave no positive margin (numerical, no statement).
