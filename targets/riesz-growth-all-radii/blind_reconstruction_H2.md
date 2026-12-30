Curated by Paata Ivanisvili

# N055, statements H2: blind reconstruction

Start time (America/Los_Angeles): Wed Dec 30 02:17:06 AM PST 2026. End time: Wed Dec 30 03:04:33 AM PST 2026

Files read: the statement file (md5 bec62bdc0622010a393d20ffe92fcaf2); blind_inputs/n055_G_blind_statements.md (only for the exact form of (L1)-(L3)); allowed: my own report n055_G_blind_reconstruction.md, constructor_A.md (Sections 1, 3-7), paper/reflectionless-all-dimensions/main.tex (Sections 1-3). The paper on the cubic identity was not needed. No other file on N055 was opened.

## Status table

| Statement | Verdict | Level | Range obtained | Where |
|---|---|---|---|---|
| S1 | PROVED | 1 | 3 < s < 4, d > s+1, every g < (2s-1)/3 + beta(s+1)/(3(3-2beta)), beta = beta(d,s) > 0 from S3 | Section 3 (with 1, 2) |
| S2 | PROVED | 1 | s = 4, d >= 6, every eps < 4beta'/(3-beta'), beta' = beta'(d) > 0 | Sections 4, 5 (with 1, 2) |
| S3 | PROVED | 1 | 3 < s < 5, d > s+1 | Sections 1, 2 |

*Plan.* Section 1: main estimate and local energy bound in every dimension. Section 2: small gain. Section 3: growth for 3 < s < 4. Section 4: Liouville theorem on R^k for s = k. Section 5: growth for s = 4. Section 6: remarks, points to attack, numerical checks.

# 1. A main estimate that holds in every dimension

**1.0. Conventions.** $K=K_s$. $\mu\ne0$ is nice and reflectionless in $\mathbb R^d$, normalized to be 1-nice; $\theta(x,r)=r^{-s}\mu(B(x,r))$, and
$$G(x_0,R)=\int_R^\infty\theta(x_0,r)\frac Rr\frac{dr}r=\frac R{s+1}\int\max(|y-x_0|,R)^{-s-1}d\mu(y).$$
"Text" is constructor_A.md, "Report G" is my report n055_G_blind_reconstruction.md. (F1)–(F3), (4.4), (4.5), $S_\delta$, $V_\delta$ are as in the text (the equations of Section 4 below are numbered (IV.1)–(IV.9)). We use (C.1) of Report G: $G(x_0,4R)\le4G(x_0,R)$, $\mu(B(x_0,\Lambda R))\le(s+1)\Lambda^{s+1}R^sG(x_0,R)$ for $\Lambda\ge1$, and $\int_R^\infty\theta(x,r)\frac Rr\frac{dr}r\le CG(x_0,R)$ for $|x-x_0|\le2R$. Statement S3 is $\theta(p,r)\le C(R/r)^{1-\beta}G(p,R)$, because $\sum_j2^{-j}\theta(p,2^jR)$ and $G(p,R)$ are comparable.

*The idea.* Theorem 4 of the text has positive multipliers in every dimension if its first exponent is at most $3$. We use it for the pair of exponents $(s-\kappa,s)$ instead of $(s,s+\kappa)$. For $3<s<5$ let
$$\kappa\in[s-3,2),\qquad\sigma=s-\frac\kappa2\notin\mathbb Z .$$
(Such $\kappa$ exist; for $s\in(3,4)$ one can take $\kappa=s-3$, $\sigma=\frac{s+3}2\in(3,\frac72)$; for $s=4$, $\kappa=1$, $\sigma=\frac72$.) For $x_0\in\mathbb R^d$, $R>0$ let $\nu=\chi(\frac{\cdot-x_0}R)\mu$, $\Phi(r)=\int\theta_\nu(x,r)^2d\nu(x)$ and
$$\mathsf h(x_0,R)=\int\int_0^\infty\theta_\nu(x,r)^2\,r^{\kappa}\frac{dr}r\,d\nu(x)=\int_0^\infty\Phi(r)r^\kappa\frac{dr}r .$$
As $\theta_\nu\le\min(1,\nu(\mathbb R^d)r^{-s})$ and $0<\kappa<2s$, this is finite *a priori*; $\mathsf h(x_0,R)\le C\nu(\mathbb R^d)R^\kappa$.

**Proposition 1.1.** *Let $3<s<5$, $s<d-1$, $\kappa$ as above, $0<\delta\le1$. There is $C=C(d,s,\kappa,\delta)$ such that for all $x_0$, $R$ with $\mu(B(x_0,R))>0$*
$$\mathsf h(x_0,R)\le C\,q^\delta R^{s+\kappa}G(x_0,R)^3,\qquad q=\frac{R^sG(x_0,R)}{\mu(B(x_0,R))}\ge\frac1{s+1}.$$

Proof. *Step 1 (coercivity).* Theorem 4 with $s_1=s-\kappa\in(1,3]$ in place of $s$ (so $s_1+\kappa=s<d$, $0<\kappa<2$) gives for $\rho\ge0$ bounded with compact support $\mathcal J(\rho):=\int R^{s-\kappa}\rho\cdot R^s\rho\,d\rho=\int Q_xd\rho(x)$ with $\beta_l>0$ in every dimension, since $s_1\le3$. (3.8) reads: if $\int\phi(t)t^{\sigma-1}dt=0$, $\psi(u)=\phi(|u|)Y(\frac u{|u|})$, $V_r^\psi\rho(x)=r^{-s}\int\psi(\frac{y-x}r)d\rho(y)$, then $\iint_0^\infty|V^\psi_r\rho|^2r^\kappa\frac{dr}rd\rho\le C(\psi)\mathcal J(\rho)$. The proofs of Lemma 5.3 and Proposition 5.4 of the text for one fixed exponent $\kappa$ use (NI) only for $\sigma=s_1+\frac\kappa2\notin\mathbb Z$, and the bound $\theta_\nu\le1$ only for the finiteness of the left side. So, with $\nu_\varepsilon=\nu*\varphi_\varepsilon$ and $\varpi(t)=\min(t,t^{-1})^{\mathsf a}$, $\mathsf a=\frac{2-\kappa}2\in(0,1)$,

(1.1) $\int_\varepsilon^\infty\Phi(r)r^\kappa\frac{dr}r\le C\Big\{\mathcal J(\nu_\varepsilon)+\int_0^\infty\Phi(r)r^\kappa\varpi(\tfrac r\varepsilon)\frac{dr}r\Big\}.$
*Step 2 (from $\nu_\varepsilon$ to $\nu$).* Let $F_\varepsilon=R^{s-\kappa}\nu_\varepsilon*\varphi_\varepsilon$ and $J^0_\varepsilon=\frac12\iint K(x-z)\cdot(F_\varepsilon(x)-F_\varepsilon(z))d\nu d\nu$. Then

(1.2) $|\mathcal J(\nu_\varepsilon)-J^0_\varepsilon|\le C\int_0^\infty\Phi(r)r^\kappa\varpi(\frac r\varepsilon)\frac{dr}r.$

As in 4.2 of the text, with $\Psi=R^{s-\kappa}\nu_\varepsilon$, the difference is $\frac12\iint d\nu(a)d\nu(b)\int\varphi_\varepsilon(v)[K_s^\varepsilon(a-b+v)-K(a-b)]\cdot[\Psi(a+v)-\Psi(b-v)]dv$. Write $\theta_r=\theta_\nu(a,r)$, $\varrho=|a-b|$. (i) $\varrho\ge4\varepsilon$: the first factor is at most $C\varepsilon\varrho^{-s-1}$, and $|\Psi(a+v)-\Psi(b-v)|\le C\int_\varepsilon^{10\varrho}(\theta_\nu(a,r)+\theta_\nu(b,r))r^\kappa\frac{dr}r+C\int_\varrho^\infty\theta_r\frac\varrho rr^\kappa\frac{dr}r$. So this region gives at most $C\int d\nu(a)\int_\varepsilon^\infty\int_\varepsilon^\infty\frac\varepsilon tr^\kappa\min(1,\frac tr)\theta_t\theta_r\frac{dr}r\frac{dt}t$. After division by $t^{\kappa/2}(\frac\varepsilon t)^{\mathsf a/2}r^{\kappa/2}(\frac\varepsilon r)^{\mathsf a/2}$ the kernel is $(\frac\varepsilon t)^{1-\mathsf a}$ times $(\frac rt)^{(\mathsf a+\kappa)/2}$ for $r\le t$ and $(\frac tr)^{1-(\mathsf a+\kappa)/2}$ for $r\ge t$; since $0<\mathsf a+\kappa<2$ and $\mathsf a<1$, Schur's test gives $C\int_\varepsilon^\infty\Phi r^\kappa(\frac\varepsilon r)^{\mathsf a}\frac{dr}r$. (ii) $\varrho<4\varepsilon$, part with $K_s^\varepsilon$: at most $C\theta_{4\varepsilon}\int_\varepsilon^\infty\theta_rr^\kappa\frac\varepsilon r\frac{dr}r\le C\theta_{4\varepsilon}\varepsilon^{\kappa/2}(\int_\varepsilon^\infty\theta_r^2r^\kappa(\frac\varepsilon r)^{\mathsf a}\frac{dr}r)^{1/2}$, because $\int_\varepsilon^\infty r^\kappa(\frac\varepsilon r)^{2-\mathsf a}\frac{dr}r=C\varepsilon^\kappa$. (iii) $\varrho<4\varepsilon$, part with $K$: at most $C[\int_0^{8\varepsilon}\theta_rr\frac{dr}r][\int_\varepsilon^\infty\theta_rr^{\kappa-1}\frac{dr}r]$ ($s>1$); by Cauchy–Schwarz the first factor is at most $C\varepsilon^{1-\kappa/2}(\int_0^{8\varepsilon}\theta_r^2r^\kappa(\frac r\varepsilon)^{\mathsf a}\frac{dr}r)^{1/2}$ (as $2-\kappa-\mathsf a=\mathsf a>0$), the second at most $C\varepsilon^{\kappa/2-1}(\int_\varepsilon^\infty\theta_r^2r^\kappa(\frac\varepsilon r)^{\mathsf a}\frac{dr}r)^{1/2}$. This proves (1.2).

Since $\mathsf h(x_0,R)=\int_0^\infty\Phi r^\kappa\frac{dr}r<\infty$ and $\varpi\le1$, $\varpi(\frac r\varepsilon)\to0$, the right side of (1.2) and the last term of (1.1) tend to $0$ for $\varepsilon\to0$. So

(1.3) $\mathsf h(x_0,R)\le C\limsup_{\varepsilon\to0}|J^0_\varepsilon|$.

*Step 3 (one step).* Let $x_0=0$, $m_R=\mu(B(0,R))$, $\mathsf h(R)=\mathsf h(0,R)$, $G=G(0,R)$, $D=m_{4R}/m_R$. *For $0<\eta\le1$*

(1.4) $\mathsf h(R)\le C\eta^{2-\kappa}D^2\mathsf h(4R)+C_\eta D^2m_{2R}R^\kappa G^2$, *$C$ independent of $\eta$.*

By (4.4), $J^0_\varepsilon=\lim_{\delta'\to0}\frac12\iint K^{\varepsilon\varepsilon}(x-z)\cdot[V_{\delta'}(x)-V_{\delta'}(z)]d\nu d\nu$ with $|K^{\varepsilon\varepsilon}(u)|\le C|u|^{\kappa-s}$, and (4.5) holds as it stands. As in Step 1 of the proof of Proposition C1 of Report G, (4.5), (C.1), (F2), (F3) give for all $\varepsilon$
$$|J^0_\varepsilon|\le\frac CR\int d\nu(x)\int_0^{16R}\theta_\nu(x,r)r^{1+\kappa}[N_1(x,r)+\hat S+G]\frac{dr}r,\quad N_1(x,r)=\int_{r/4}^R\theta(x,t)\frac{dt}t+\frac1r\int_0^{6r}\theta(x,t)dt,$$
$$\hat S\le\frac C{m_R}\int_{B(0,3R)}\frac1R\int_0^{2R}\theta(x,t)dt\,d\mu(x)+CG .$$
Let $0<\eta_2\le1$. In $\hat S$ split at $t=\eta_2R$: for $t\ge\eta_2R$, $\theta(x,t)\le(\eta_2R)^{-s}m_{5R}\le C\eta_2^{-s}G$; for $t<\eta_2R$ use Cauchy–Schwarz and $\theta(x,t)=\theta_{\nu'}(x,t)$, $\nu'=\chi_{4R}\mu$:
$$\int_{B(0,3R)}\frac1R\int_0^{\eta_2R}\theta\,dt\,d\mu\le\frac1R\Big(\mathsf h(4R)\,m_{3R}\int_0^{\eta_2R}t^{2-\kappa}\frac{dt}t\Big)^{1/2}\le C\big(m_{3R}\eta_2^{2-\kappa}R^{-\kappa}\mathsf h(4R)\big)^{1/2}.$$
By Cauchy–Schwarz $|J^0_\varepsilon|\le C(\mathsf h(R)\mathfrak B)^{1/2}$ with
$$\mathfrak B=R^{-2}\int d\nu\int_0^{16R}r^{2+\kappa}N_1^2\frac{dr}r+m_{2R}R^\kappa(\hat S+G)^2 .$$
First term: by Hardy's inequality the part of $N_1$ with $\int_{r/4}^R$ contributes at most $CR^{-2}\int d\nu\int_0^R\theta^2t^{2+\kappa}\frac{dt}t$. The other part contributes at most $CR^{\kappa-2}\int d\nu(\int_0^{96R}\theta(x,t)dt)^2$. In both the range $t\ge\eta R$ gives at most $C_\eta m_{2R}R^\kappa G^2$, as $\theta(x,t)\le(\eta R)^{-s}m_{98R}\le C\eta^{-s}G$ there. For $t\le\eta R$ the first is at most $C\eta^2\mathsf h(4R)$ and the second, by $(\int_0^{\eta R}\theta dt)^2\le\int_0^{\eta R}\theta^2t^\kappa\frac{dt}t\cdot C(\eta R)^{2-\kappa}$, at most $C\eta^{2-\kappa}\mathsf h(4R)$. In the second term take $\eta_2=\eta$ and use $m_{2R}m_{3R},m_{3R}^2\le D^2m_R^2$. So $\mathfrak B\le C\eta^{2-\kappa}D^2\mathsf h(4R)+C_\eta D^2m_{2R}R^\kappa G^2$, and (1.3) gives $\mathsf h(R)\le C\mathfrak B$, that is (1.4).

*Step 4 (iteration).* This is Step 2 of the proof of Proposition C1 of Report G: put $R_j=4^jR$; for indices with $m_{R_{j+1}}>\Lambda m_{R_j}$ use only $\mathsf h(R_j)\le\mathsf h(R_{j+1})$, for the others (1.4) with $D\le\Lambda$ and $C\eta^{2-\kappa}\Lambda^2\le4^{-L_0}$, $L_0=2(s+6)$. The number of the first is at most $\delta_1(j+\log_4^+q)+C$ up to $j$, if $\Lambda=\Lambda(\delta_1)$ is large. As $m_{2R_j}R_j^\kappa G(0,R_j)^2\le CR_j^{s+\kappa}G(0,R_j)^3\le C4^{j(s+\kappa+3)}R^{s+\kappa}G^3$ and $\mathsf h(R_J)\le CR_J^{s+\kappa}$, the sum converges and gives the claim. $\square$

**Corollary 1.2 (local energy).** *Let $3<s<5$, $s<d-1$. For all $p\in\mathbb R^d$, $R>0$*
$$\iint_{B(p,R)^2}|x-y|^{1-s}d\mu(x)d\mu(y)\le C\int_{B(p,R)}\int_0^{4R}\theta(x,r)\,dr\,d\mu(x)\le C(d,s)\,R^{s+1}G(p,R)^2 .$$

Proof. We may assume $m=\mu(B(p,R))>0$. The first inequality is Fubini's theorem. For $r\ge R$, $\theta(x,r)\le R^{-s}\mu(B(p,5R))\le CG(p,R)$, and this part gives at most $CmRG(p,R)$. For $r<R$, by Cauchy–Schwarz and Proposition 1.1 (with $\delta=1$) it is at most $(\mathsf h(p,2R)\,m\int_0^Rr^{2-\kappa}\frac{dr}r)^{1/2}\le C(q'R^{s+\kappa}G^3\,mR^{2-\kappa})^{1/2}$ with $q'\le CR^sG/m$, that is at most $C(R^{2s+2}G^4)^{1/2}$. And $m\le CR^sG$. $\square$

# 2. Statement S3 (small gain), for $3<s<5$

**Lemma 2.1 (one centre, critical exponent).** *Let $1<s\le5$, $s<d$, $\lambda=\frac{s-1}2$, $p\in\mathbb R^d$, $\rho>0$, $N(x)=(|x-p|^2+\rho^2)^{1/2}$, $X(x)=N(x)^{1-s}(x-p)$. For every finite positive measure $\nu$ with compact support and $\iint|x-y|^{1-s}d\nu d\nu<\infty$*
$$\iint K(x-y)\cdot(X(x)-X(y))d\nu(x)d\nu(y)\ge c(s)\sum_{j\in\mathbb Z}\tilde b_j^2,\qquad\tilde b_j=\int_{2^j\le N<2^{j+2}}N^{1-s}d\nu .$$

Proof. As in Corollary 3.6 (label cor:regular) of the paper, adding one dimension reduces this to $\rho=0$, $p=0\notin\operatorname{supp}\nu$. We use Section 3.1–3.3 of the paper with its $\kappa=s-1$, that is $h=\lambda$, $\gamma=\lambda-h=0$: the left side is $\iint k\,dm\,dm$, $m$ the image of $|x|^{1-s}\nu$ in logarithmic polar coordinates, and $k=\lim_{\rho\uparrow1}\sum_n\rho^nt^nk_n(w)$, $k_n=\cosh(\lambda w)\phi_n+\frac1\lambda\sinh(\lambda w)\phi_n'$. For $n=0$, $\phi_0=(2\cosh w)^{-\lambda}$ and
$$k_0(w)=2(2\cosh w)^{-\lambda-1}\cosh((\lambda-1)w)>0 .$$
Let $n\ge1$. $k_n$ is smooth and $O(e^{-n|w|})$ with its derivatives, and the computation of the paper (valid because $\lambda<\lambda+n$) gives $\hat k_n=r_n\hat\phi_n$, $\hat\phi_n>0$, with (eq:rn) for $\gamma=0$, $a=\frac n2>0$, $y=\frac\tau2$: $r_n(\tau)=\frac1\lambda\operatorname{Re}\big[-i\tau\,\Gamma(a+\lambda+iy)\Gamma(a-iy)\big]/|\Gamma(a+\frac\lambda2+iy)|^2$. For $\tau>0$ the number in brackets has the argument $-\frac\pi2+\arg\frac{\Gamma(a+\lambda+iy)}{\Gamma(a+iy)}$; the second term increases with $\lambda\in(0,2]$ from $0$ to $\arctan\frac ya+\arctan\frac y{a+1}<\pi$. So $r_n(\tau)>0$ for $\tau\ne0$, $r_n(0)=0$, and $\hat k_n\ge0$. By Lemma 3.1 (lem:posdef) of the paper, $k-k_0$ is positive in the sense defined there. Hence the left side is at least $\iint k_0(u-u')dm\,dm$, and since $m\ge0$, $k_0>0$ and $k_0\ge c$ for $|w|\le\log4$, this is at least $c\sum_j\tilde b_j^2$. $\square$

**Proposition 2.2.** *Let $3<s<5$, $s<d-1$, $K_0\ge1$. There is $C=C(d,s,K_0)$ such that for all $p$, $R$ with $R^sG(p,R)\le K_0\,\mu(B(p,R))$*
$$\int_0^Rb(r)^2\frac{dr}r\le C\,(R\,G(p,R))^2,\qquad b(r)=r\,\theta(p,r)=r^{1-s}\mu(B(p,r)).$$

Proof. $G=G(p,R)$, $m_R=\mu(B(p,R))$; $C$ may depend on $K_0$. *(1)* For $|x-p|\le2R$ let $F(x)=S_R(x)-\int_{|y-p|<4R}K_R(x-y)d\mu(y)$. By (F2) $S_R$ and $K_R$ may be replaced by $S_{\delta'}$, $K_{\delta'}$, $\delta'<R$. So, as (C.5) of Report G, for Lipschitz $Y$ with support in $B(p,2R)$

(2.1) $\frac12\iint_{B(p,4R)^2}K(x-y)\cdot(Y(x)-Y(y))d\mu d\mu+\int F\cdot Y\,d\mu=0.$

By the estimate of $\hat S$ in Section 1 and Corollary 1.2 (radius $3R$), $\sup_{B(p,2R)}|S_R|\le C\frac{R^sG^2}{m_R}+CG\le CG$, and $R^{-s}\mu(B(p,4R))\le CG$. Hence $|F|\le CG$ on $B(p,2R)$.
*(2)* Let $0<\rho\le\frac R8$, $N,X$ as in Lemma 2.1, $\psi$ a cut-off, $\psi=1$ on $B(p,\frac R2)$, $\psi=0$ off $B(p,R)$, $|\nabla\psi|\le\frac2R$, and $Y=\psi^2X$. Since
$$Y(x)-Y(y)=\psi(x)\psi(y)(X(x)-X(y))+(\psi(x)-\psi(y))(\psi(x)X(x)+\psi(y)X(y)),$$
(2.1) and Lemma 2.1 for $\nu=\psi\mu$ give, with $\mathfrak F=\sum_j\tilde b_j^2$, $\tilde b_j=\int_{2^j\le N<2^{j+2}}N^{1-s}\psi\,d\mu$,
$$c\,\mathfrak F\le\iint_{B(p,4R)^2}\frac{|\psi(x)-\psi(y)|}{|x-y|^s}\psi(x)|X(x)|d\mu d\mu+\int|F||Y|d\mu=:\mathcal T+\mathcal T' .$$
We have $|X|\le N^{2-s}$ and $\int\psi N^{2-s}d\mu\le\sum_{2^j\le2R}2^{j+2}\tilde b_j\le CR\,\mathfrak F^{1/2}$. So $\mathcal T'\le CGR\,\mathfrak F^{1/2}$. In $\mathcal T$, if $|x-p|\ge\frac R4$, then $|X(x)|\le CR^{2-s}$, and with $|\psi(x)-\psi(y)|\le\min(1,\frac2R|x-y|)$ and Corollary 1.2 this part is at most
$$CR^{2-s}\Big[\frac1R\iint_{B(p,4R)^2}|x-y|^{1-s}d\mu d\mu+R^{-s}\mu(B(p,4R))^2\Big]\le CR^{2-s}\cdot R^sG^2=C(RG)^2 .$$
If $|x-p|<\frac R4$, the integrand vanishes unless $|y-p|\ge\frac R2$, so $|x-y|\ge\frac R4$ and this part is at most $CR^{-s}\mu(B(p,4R))\int_{B(p,R/4)}N^{2-s}d\mu\le CG\,R\,\mathfrak F^{1/2}$. Altogether $c\,\mathfrak F\le C(RG)^2+CRG\,\mathfrak F^{1/2}$, hence $\mathfrak F\le C(RG)^2$, uniformly in $\rho$.

*(3)* Let $\rho\to0$ (Fatou): $\sum_{2^{j+2}\le R/2}\mu_j^2\le C(RG)^2$ with $\mu_j=\int_{2^j<|x-p|<2^{j+2}}|x-p|^{1-s}d\mu$. As $\mu(\{p\})=0$, $b(r)\le\sum_{i\ge0}C2^{-i(s-1)}\mu_{j(r)-i}$ for $r\le\frac R{16}$, so $\int_0^{R/16}b^2\frac{dr}r\le C(RG)^2$; and $b(r)\le C\,RG$ for $\frac R{16}\le r\le R$. $\square$

**Theorem S3 (proved, for $3<s<5$, $s<d-1$).** *There are $\beta=\beta(d,s)>0$, $C=C(d,s)$ such that for every nice reflectionless $\mu$ in $\mathbb R^d$, all $p\in\mathbb R^d$ and $0<r\le R$*
$$\theta(p,r)\le C\Big(\frac Rr\Big)^{1-\beta}G(p,R)\le C'\Big(\frac Rr\Big)^{1-\beta}\sum_{j\ge0}2^{-j}\theta(p,2^jR).$$

Proof. $p$ is fixed; write $\theta(t)$, $G(t)$, $g(t)=tG(t)$, $\mathsf F(t)=\int_0^tb(u)^2\frac{du}u$. $G$ is locally absolutely continuous and $tG'=G-\theta$.

*(a) $\mathsf F(t)\le C_0g(t)^2$ for all $t>0$.* If $G(t)\le2\theta(t)$, this is Proposition 2.2 with $K_0=2$. Otherwise let $t_1=\sup\{u<t:G(u)\le2\theta(u)\}$ ($t_1=0$ if there is no such $u$). On $(t_1,t)$, $uG'\ge\frac12G$, so $G(u)\le(\frac ut)^{1/2}G(t)$ and $b(u)\le g(u)\le(\frac ut)^{3/2}g(t)$; this gives $\int_{t_1}^tb^2\frac{du}u\le g(t)^2$. If $t_1>0$, choose $u\in(\frac{t_1}2,t_1]$ with $G(u)\le2\theta(u)$; then $\mathsf F(u)\le Cg(u)^2$, $g(u)\le Cg(t_1)\le Cg(t)$ and $b\le Cg(t_1)$ on $(u,t_1]$.
Together $\mathsf F(t)\le C_0g(t)^2$, $C_0=C_0(d,s)$.

*(b) The gain.* Fix $R$ and let $g_R=g(R)$. For $t\le R$, $g(t)=t^2\int_t^Rb(u)u^{-2}\frac{du}u+(\frac tR)^2g_R$, and by Cauchy–Schwarz $(t^2\int_t^Rbu^{-2}\frac{du}u)^2\le t^3\int_t^Rb^2u^{-3}\frac{du}u$. So with $\mathsf H(t)=\int_t^Rb(u)^2u^{-3}\frac{du}u+R^{-3}g_R^2$, (a) gives $\mathsf F(t)\le2C_0t^3\mathsf H(t)$ for $t\le R$. Let $Z(t)=\mathsf F(t)+t^3\mathsf H(t)$. Then
$$Z'(t)=\frac{b^2}t+3t^2\mathsf H-t^3\frac{b^2}{t^4}=3t^2\mathsf H(t)\ge\frac{2\beta}tZ(t),\qquad2\beta=\frac3{1+2C_0},$$
so $Z(t)\le(\frac tR)^{2\beta}Z(R)=(\frac tR)^{2\beta}(\mathsf F(R)+g_R^2)\le(1+C_0)(\frac tR)^{2\beta}g_R^2$. Since $b(u)\ge2^{1-s}b(r)$ for $r\le u\le2r$, $b(r)^2\le C\mathsf F(2r)\le C(\frac rR)^{2\beta}g_R^2$ for $r\le\frac R2$, that is $r\theta(r)\le C(\frac rR)^\beta R\,G(R)$. For $\frac R2\le r\le R$ the claim is clear. $\square$

*Remarks.* (i) No bound for the density enters, only finiteness; $C$ and $\beta$ do not depend on the constant in "nice". (ii) $\beta$ depends on $d$ only through the constants of Proposition 1.1; it can be computed from them, except that Proposition 5.4 of the text uses compactness.

# 3. Statement S1

Let $3<s<4$, $s<d-1$, $k=4$. We follow Part C of Report G and replace what is not available for large $d$. $T$, $M=\mu(B(0,T))$, $a=\int_{|y|\ge T/8}|y|^{-s-1}d\mu$, $t=(M/a)^{1/(s+1)}$, $F$, $\mathsf A$, $E_2$ are as there; $0\in\operatorname{supp}\mu$, $t\le c_2T$.

**3.1. Bounds near $0$.** ($3<s<5$.) (C.3) of Report G holds (it uses only mass bounds): $\theta(x,r)\le at(\frac tr)^s$ for $|x|\le\frac T{32}$, $t\le r\le\frac T{16}$, and $G(x,R)\le\int_R^t\theta(x,r)\frac Rr\frac{dr}r+CaR$ for $R\le t$. In particular $G(x,t)\le Cat$, and by Theorem S3

(3.1) $\theta(x,r)\le C\,at\,(\frac tr)^{1-\beta}$ for $|x|\le\frac T{32}$, $0<r\le t$; hence $\int_{|y|<T/8}|x-y|^{1-s}d\mu(y)\le C\,at^2$.

This replaces Lemma C2 and (C.4) of Report G. (C.5) there (the localized identity) does not depend on the square function.

**Lemma 3.1 (instead of Lemma C3).** *Let $3<s<5$. $|F(x)|\le C_7at$ for all $x\in\operatorname{supp}\mu$, $|x|\le\frac T{32}$, with $C_7=C_7(d,s)$.*

Proof. For $\mu$-almost every $x$ there are arbitrarily large $i$ with $\mu(B(x,2^{1-i}t))\le2^{d+1}\mu(B(x,2^{-i}t))$ (otherwise $\mu(B(x,r))\le C_xr^{d+1}$ for small $r$, which holds only on a $\mu$-null set). As $F$ is continuous, it is enough to consider such $x$. Let $i\ge0$ be the first such index and $r=2^{-i}t$. For $r\le r'\le t$ then $\mu(B(x,r'))\le C(\frac{r'}t)^{d+1}\mu(B(x,2t))$, so $\theta(x,r')\le C\frac{r'}tat$ and
$$G(x,r)\le C\,at,\qquad\int_r^{T/8}\theta(x,r')\frac{dr'}{r'}\le C\,at .$$
Let $Q=|F(x)|$, $e=F(x)/Q$, $m=\mu(B(x,r))$, $\phi=1$ on $B(x,r)$, $\phi=0$ off $B(x,2r)$, $|\nabla\phi|\le\frac1r$, and use (C.5) of Report G for $X=\phi e$. As $|F-F(x)|\le Car\le Cat$ on $B(x,2r)$, $\int F\cdot X\,d\mu\ge(Q-Cat)m$. The other term is at most
$$\int_{B(x,2r)}\Big[\frac Cr\int_0^{2r}\theta(x',r')dr'+C\int_r^{T/8}\theta(x,3r')\frac{dr'}{r'}+Cat\Big]d\mu(x')\le C\,at\,\mu(B(x,2r))\le C\,at\,m,$$
because by Theorem S3 at $x'$, $\frac1r\int_0^{2r}\theta(x',r')dr'\le CG(x',2r)\le CG(x,r)$. So $Q\le Cat$. $\square$

**3.2. Thinness.** Proposition C4 of Report G was derived from (C.5), Lemma C3, (C.4), the eigenvalue bound $c_s=\frac{k-s}{k+1}>0$ for $k=\lceil s\rceil$, and mass bounds. By (3.1) and Lemma 3.1 its proof applies word for word for non-integer $s\in(3,5)$:

(3.2) if $t\le c_2T$, then $\operatorname{dist}(x,E_L)\le C(t^2+|x|^2)/T$ for $x\in\operatorname{supp}\mu$, $|x|\le\frac12c_1T$, with a $k$-dimensional linear subspace $E_L$.

**3.3. Measures on $\mathbb R^k$: from one exponent to all exponents.** Let $k\ge2$, $k-1<s<k$, $\kappa_c=2(k-s)$. We say that $\nu$ on $\mathbb R^k$ satisfies (L2)$_e$ with $a'$, $e\in\mathbb R$, if for some $C$ and all $\rho\ge1$
$$\iint_0^\infty\big(r^{-s}\nu(B(x,r)\cap B(0,\rho))\big)^2r^{-e}\frac{dr}r\mathbf 1_{B(0,\rho)}(x)d\nu(x)\le C\rho^{s-e-3a'} .$$

**Proposition 3.2.** *Let $\nu\ge0$ on $\mathbb R^k$ satisfy (L1) of Claim 2 with $A<1$, $a'>0$, (L3), and (L2)$_{-\kappa_1}$ with the same $a'$, for some $\kappa_1\in(0,2)$ with $s-\frac{\kappa_1}2>k-1$, $s-\kappa_1>1$. Then (L2)$_{e}$ holds with $a'$ for every $e<\kappa_c$ (the constant depends on $e$). Hence $\nu=0$ by Claim 2.*

Proof. *Scaling.* For $\rho\ge1$ let $\nu^{(\rho)}(B)=\rho^{-s+a'}\nu(\rho B)$. All $\nu^{(\rho)}$ satisfy (L1), (L3), (L2)$_{-\kappa_1}$ with the constants of $\nu$, and (L2)$_e$ for $\nu$ follows from a bound for the left side with $\rho=1$ that is uniform for this class. So let $\nu_\infty$ be in the class, $\chi$ a cut-off, $\chi=1$ on $B(0,1)$, $\chi=0$ off $B(0,2)$, $\nu=\chi\nu_\infty$, $\Phi(r)=\int\theta_\nu(x,r)^2d\nu(x)$, $H_e(\varepsilon)=\int_\varepsilon^\infty\Phi r^{-e}\frac{dr}r$. Constants are uniform for the class. We know $H_{-\kappa_1}(0+)\le C$.

*Coercivity.* We regard $\nu$ as a measure on $\mathbb R^{k+1}\supset\mathbb R^k$; (L3) remains true for Lipschitz fields on $\mathbb R^{k+1}$, since $K(x-y)$ is parallel to $\mathbb R^k$ for $x,y\in\mathbb R^k$. In dimension $k+1$ condition (P) of the text holds for all exponents that we use, because $s>k-1>(k+1)-3$. For $e>0$ we use the pair $(s,s+e)$ (note $s+e<s+\kappa_c=2k-s<k+1$), for $e<0$ the pair $(s-|e|,s)$ as in Section 1 (we assume $s-\kappa_1>1$; this is true below). Fix $\gamma>0$ and let $e\in[-\kappa_1,\kappa_c-\gamma]\setminus\{0\}$. The exponent $\sigma=s+\frac e2$ stays in the compact subinterval $[s-\frac{\kappa_1}2,k-\frac\gamma2]$ of $(k-1,k)$, so (NI) holds uniformly.
So Theorem 4, (3.8), Proposition 5.4 and 4.1(a) of the text for $e>0$, and (1.1), (1.2) above for $e<0$, give with constants $C_0$, $\mathsf a_1>0$ that are uniform for these $e$ (these estimates hold for every finite measure for which the right sides are finite; "1-nice" is not needed)

(3.3) $\displaystyle H_e(\varepsilon)\le C_0\Big\{|J^0_{e,\varepsilon}|+\int_0^\infty\Phi(r)r^{-e}\varpi_1(\tfrac r\varepsilon)\frac{dr}r\Big\}$, $\varpi_1(t)=\min(t,t^{-1})^{\mathsf a_1}$, $J^0_{e,\varepsilon}=\langle\nu V,\mathcal K_\varepsilon*\nu\rangle$,

with odd kernels $|\mathcal K_\varepsilon(u)|\le C(\varepsilon+|u|)^{-s-e}$. [For $e>0$ the text has $\varepsilon^{-e}\omega_e(\frac r\varepsilon)=r^{-e}(\frac r\varepsilon)^e\omega_e(\frac r\varepsilon)$ and $t^e\omega_e(t)\le\min(t,t^{-2\lambda})$.]

*External term.* Exactly as in B6 of Report G, (L3) for $\chi^2X$ gives $\langle\nu V,X\rangle=\int X\cdot E\,d\nu$ and, with $\theta(x,r)=r^{-s}\nu_\infty(B(x,r)\cap B(0,10))$ and $n_1$ as there,
$$|J^0_{e,\varepsilon}|\le C\int\int_0^8\theta(x,r)r^{1-e}(1+n_1(x,r))\frac{dr}r\,d\nu(x).$$
Suppose that for some $e_1\in[-\kappa_1,\kappa_c)$ we know (I)$_{e_1}$: $\int\mathfrak Y\,d\nu\le C$, $\mathfrak Y(x)=\int_0^{100}\theta(x,r)^2r^{-e_1}\frac{dr}r$, uniformly for the class. By Cauchy–Schwarz, $(\int_0^{6r}\theta dt)^2\le Cr^{2+e_1}\mathfrak Y$ and $(\int_{r/2}^{10}\theta\frac{dt}t)^2\le C(1+r^{e_1}+\log^2\frac{16}r)\mathfrak Y$. So
$$|J^0_{e,\varepsilon}|\le C\Big(\int\mathfrak Yd\nu\Big)^{1/2}\Big(\int\int_0^8(1+n_1)^2r^{2-2e+e_1}\frac{dr}rd\nu\Big)^{1/2}\le C\quad\text{if }e<1+\tfrac{e_1}2\text{ and }e<1+e_1 .$$

*Induction.* (I)$_{-\kappa_1}$ holds by assumption (use the scale $\rho=10$). Let (I)$_{e_1}$ hold and $e_1<e\le\min(e_1+\gamma_0,\kappa_c-\gamma)$, $e\ne0$, where $\gamma_0\le\min(\frac12,\frac{2-\kappa_c}2)$; then $e<1+e_1$ and $e<1+\frac{e_1}2$ (as $e_1<\kappa_c\le2-2\gamma_0$). The gap argument of Lemma 6.2, Step 1, of the text (or of Lemma B6 of Report G) with the weight $\varepsilon^{e-e_1}$ shows: if $\gamma_0$ is small, depending only on $C_0$ and $\mathsf a_1$, then $H_e(0+)<\infty$; for $\int_0^\infty\varepsilon^{\gamma'}\varpi_1(\frac r\varepsilon)\frac{d\varepsilon}\varepsilon\le Cr^{\gamma'}$, $\gamma'=e-e_1\le\frac{\mathsf a_1}2$, and $\int_0^1\Phi r^{\gamma'-e}\frac{dr}r<\infty$. Then the last term of (3.3) tends to $0$ for $\varepsilon\to0$, and $H_e(0+)\le C$ uniformly for the class. By scaling (cut-off radius $10$ or $20$ instead of $1$) this is (I)$_e$. After finitely many steps we reach $\kappa_c-\gamma$, and $\gamma>0$ is arbitrary. This proves (L2)$_e$ for all $e<\kappa_c$. Take $e=\kappa_0^*$; Claim 2 gives $\nu=0$. $\square$

**3.4. The density between $w=t^2/T$ and $t$.**

**Proposition 3.3.** *Let $3<s<4$, $s<d-1$. For all $\varepsilon_0,\delta'\in(0,1)$ there is $T_0(\mu,\varepsilon_0,\delta')$ such that for $T\ge T_0$ with $t\le T^{1-\varepsilon_0}$: $\theta(0,r)\le T^{\delta'}at$ for $wT^{\delta'}\le r\le t$.*

Proof. We repeat the proof of Proposition C5 of Report G. If the claim fails for $T_j\to\infty$, let $a'=\frac{\delta'}4$ and let $r_j\in[r,t_j]$ be a point where $\theta(0,r')r'^{a'}$ is at least half of its supremum over $[r,t_j]$, $\theta_j=\theta(0,r_j)$. As there, $\theta_j\ge T_j^{\delta'/2}a_jt_j$; by (3.1) $t_j/r_j\ge T_j^c$; and $\theta(0,r')\le2\theta_j(r_j/r')^{a'}$ on $[r_j,t_j]$, $G(0,\rho r_j)\le C\theta_j\rho^{-a'}$ for $1\le\rho\le t_j/r_j$. Let $\lambda_j(B)=\mu(r_jB)/(\theta_jr_j^s)$.

*(L1).* For $|p|\le\rho$, $r'\le\rho$, Theorem S3 at $r_jp$ and $G(r_jp,\rho r_j)\le CG(0,\rho r_j)$ give $\lambda_j(B(p,r'))\le C(\rho/r')^{1-\beta}\rho^{-a'}r'^s$. So $A=1-\beta<1$.

*(L2)$_{-\kappa_1}$.* Take $\kappa=\kappa_1=s-3\in(0,1)$ in Section 1; $\sigma=\frac{s+3}2\in(3,4)$, so $s-\frac{\kappa_1}2>k-1=3$, and $s-\kappa_1=3>1$. Proposition 1.1 at $(0,\rho r_j)$, where $q\le C\rho^s$ because $\mu(B(0,\rho r_j))\ge\theta_jr_j^s$, with $\delta=\frac{a'}{2s}$ gives for the energy of $\lambda_j$ with the weight $r^{\kappa_1}$ in $B(0,\rho)$ the bound $C\rho^{\delta s}\rho^{s+\kappa_1-3a'}\le C\rho^{s+\kappa_1-3a''}$, $a''=\frac{a'}2$, uniformly in $j$, $1\le\rho\le t_j/r_j$.

*Limit.* As in Report G a subsequence converges weakly to a measure $\nu\ne0$; by (3.2) $\operatorname{supp}\nu$ lies in a $4$-dimensional linear subspace, identified with $\mathbb R^4$ (the rescaled width is at most $CT_j^{-\delta'}$); (L1) and (L2)$_{-\kappa_1}$ with $a''$ pass to the limit; and (L3) follows from (C.5) and Lemma 3.1, since $\theta_j^{-1}a_jt_j\to0$ and since (L1) with $A<1$ gives the uniform integrability near the diagonal. By Proposition 3.2 $\nu=0$, a contradiction. $\square$

**3.5. Theorem S1 (proved).** *Let $3<s<4$, $s<d-1$, and let $\beta=\beta(d,s)>0$ be the number of Theorem S3. For every nice reflectionless $\mu\ne0$ in $\mathbb R^d$ and every*
$$g<g_*(d,s):=\frac{2s-1-\beta(s-1)}{3-2\beta}=\frac{2s-1}3+\frac{\beta(s+1)}{3(3-2\beta)}$$
*we have $R^{-g}\mu(B(0,R))\to\infty$. In particular this holds for all $g\le\frac{2s-1}3$, which is more than S1.*

Proof. By a translation $0\in\operatorname{supp}\mu$. Theorem S3 with $p=0$, $r=1$ gives

(3.4) $G(0,R)\ge c_\mu R^{-(1-\beta)}$ for all $R\ge1$, $c_\mu>0$.

Suppose that $\mu(B(0,T))\le T^g$ for a sequence $T=T_j\to\infty$ with some $g<g_*$ (as in Report G it is enough to exclude this), $M=\mu(B(0,T))$. Note that $a>0$: $\mu$ has no compact support by (3.4), since otherwise $G(0,R)\le CR^{-s}$; and $a\le C/T$, $t\ge(cMT)^{1/(s+1)}\to\infty$. Fix small $\varepsilon_0>0$ and $0<\delta'<\varepsilon_0$.

*Case A: $t>T^{1-\varepsilon_0}$.* Then $a=Mt^{-s-1}\le T^{(s+1)\varepsilon_0}MT^{-s-1}$ and $G(0,\frac T8)\le C(MT^{-s}+aT)\le CT^{(s+1)\varepsilon_0}MT^{-s}$; with (3.4), $M\ge cT^{s-1+\beta-(s+1)\varepsilon_0}$. Since $s-1+\beta>g_*$ (see below), this is impossible for small $\varepsilon_0$ and large $T$.

*Case B: $t\le T^{1-\varepsilon_0}$.* Let $R=\max(1,wT^{\delta'})\le t$. By Proposition 3.3 and (C.3), $G(0,R)\le\int_R^tT^{\delta'}at\frac Rr\frac{dr}r+CaR\le CT^{\delta'}at$. If $R=1$, (3.4) gives $at\ge cT^{-\delta'}$, and $a\le C/T$ gives $t\ge cT^{1-\delta'}$, which is false for large $T$. So $R=wT^{\delta'}$ and (3.4) gives $at\,w^{1-\beta}\ge cT^{-2\delta'}$. Insert $w=t^2/T$ and $t=(M/a)^{1/(s+1)}$:
$$cT^{-2\delta'}\le a\,t^{3-2\beta}T^{-(1-\beta)}=a^{\frac{s-2+2\beta}{s+1}}M^{\frac{3-2\beta}{s+1}}T^{-(1-\beta)}\le CM^{\frac{3-2\beta}{s+1}}T^{-(1-\beta)-\frac{s-2+2\beta}{s+1}} .$$
As $(1-\beta)(s+1)+s-2+2\beta=2s-1-\beta(s-1)$, we get $M\ge cT^{g_*-C\delta'}$, a contradiction for small $\delta'$ and large $T$.

*The inequality used in Case A.* $(s-1+\beta)(3-2\beta)-(2s-1-\beta(s-1))=(s-2)+\beta(4-s)-2\beta^2>0$ for $3<s\le4$ and $\beta\le\frac12$; we may always decrease $\beta$ in Theorem S3. $\square$

# 4. A Liouville theorem for $s=k$

**Theorem 4.1.** *Let $k\ge3$ be an integer, $s=k$, $K=K_k$, and let $\nu_\infty\ge0$ on $\mathbb R^k$ satisfy (L1) with $A<1$, $a'>0$, (L3), and (L2)$_{-\kappa_1}$ (as defined in 3.3) with the same $a'$ for some $\kappa_1\in(0,2)$, $\kappa_1<k-1$. Then $\nu_\infty=0$.* (We need $k=4$, $\kappa_1=1$.)

*Uniformity.* As in Proposition 3.2 we consider the class of all measures that satisfy (L1), (L3), (L2)$_{-\kappa_1}$ with given constants; $\nu_\infty^{(\rho)}(B)=\rho^{-k+a'}\nu_\infty(\rho B)$, $\rho\ge1$, stays in the class. $C$ denotes constants that are uniform for the class. $\chi$ is a cut-off, $\chi=1$ on $B(0,1)$, $\chi=0$ off $B(0,2)$, $\nu=\chi\nu_\infty$, $\omega=\omega_\nu$ (B0 of Report G).

*(L2)$_e$ for all $e<0$.* The proof of Proposition 3.2 applies with $s=k$, $\kappa_c=0$ and $e\in[-\kappa_1,-\gamma]$, $\gamma>0$: in $\mathbb R^{k+1}$ only pairs $(k-|e|,k)$ occur, $k-|e|\ge k-\kappa_1>1$, (P) holds as $k>(k+1)-3$, and $\sigma=k-\frac{|e|}2$ stays in a compact part of $(k-1,k)$. By (B.7) of Report G (now $\omega(r)^3\le C\int\theta(y,2r)^2d\nu(y)$)

(IV.1) $\int_0^1\omega(r)^3r^\gamma\frac{dr}r\le C_\gamma$ for every $\gamma>0$.

We have to cross $\kappa=0$ and to reach $\kappa=1$. We follow Part B of Report G with $\alpha=k+1-s=1$, $\kappa_c=0$, $\tau=\frac\kappa2$. $V=K*\nu$ is now a vector of Riesz transforms (principal value).

**4.1. Coercivity.** For $f\in C_c^\infty(\mathbb R^k)$, $0<\kappa<1$ let $w=(1-k-\kappa)^{-1}|\cdot|^{1-k-\kappa}*f$, $\Psi=c(k,k,\kappa)^{-1}\nabla w$ and $\mathcal J_\kappa(f)=\int f\,(K*f)\cdot\Psi\,dx$, with the constant $c(k,s,\kappa)$ of Theorem 4 (by (3.1) of the text $c(k,k,\kappa)$ is $\Gamma(\frac{1-\kappa}2)$ times a function bounded above and below). For $\kappa\to1$, $\Psi\to-c'\nabla f$, $c'>0$; this defines $\Psi$ and $\mathcal J_1$ for $\kappa=1$.

**Lemma 4.2.** *$\mathcal J_\kappa(f)\ge c_4\int_0^\infty\omega_f(r)^3r^{-\kappa}\frac{dr}r$ for $0\le f\in C_c^\infty(\mathbb R^k)$, $0<\kappa\le1$, with $c_4>0$ independent of $\kappa$.*

Proof. *Identity.* Let $0<\kappa<1$. For $s<k$ close to $k$ we have $\kappa_c(s)<\kappa<k+1-s$, and Lemma B1 of Report G says
$$c(k,s,\kappa)^{-1}J_\kappa(f)=\int f(x)\sum_{lm}\int_{\mathbb R}\big(\xi\operatorname{Im}k_l(\xi)+\tau k_0(-i\tau)\big)|M^x_{lm}(\xi)|^2d\xi\,dx,\qquad\tau=s+\tfrac\kappa2-k .$$
Let $s\uparrow k$. Both sides converge: $R^sf=\nabla(\frac{|\cdot|^{1-s}}{1-s}*f)$ and $w$ depend continuously on $s$, and $M^x_{lm}(\xi)$ decreases rapidly in $l$ and $\xi$, uniformly for $\tau$ in compact parts of $(0,1)$ (apply $\Delta_S$ and $\rho\partial_\rho$). So the identity holds for $s=k$, $\tau=\frac\kappa2$, $k_0(-i\tau)=\frac{\Gamma(\frac k2+\tau)\Gamma(-\frac12)}{\Gamma(-\tau)\Gamma(\frac{k+1}2)}$.

*$0<\kappa\le\frac12$.* The proofs of Lemmas B2, B3 and Proposition B4 of Report G apply: now $M=\frac{k+1}2\ge2$, $N=\frac{1-\kappa}2\in[\frac14,\frac12)$, $-\frac12<a_0<a_0+N=-\frac\tau2<0$ (the closed range $a_0\ge-\frac12$ is allowed in 3.3 of the text, and $|u|<u+M$ for $u\ge-\frac12$), $k_0(-i\tau)\ge c\tau$. The only change: $a_l\ge\frac{\kappa_c}4>0$ for $l\ge1$ becomes $a_l\ge\frac\kappa4>0$. The lower bounds for $\theta_l$ and $\pi-\theta_l$ hold uniformly for $a_l>0$, and so does $|\Gamma(u+i\eta)|/|\Gamma(u+N+i\eta)|\ge c(1+u+\eta)^{-1}$, $u>0$, since $1/\Gamma$ is entire and $N\ge\frac14$.

*$\frac12\le\kappa\le1$.* As $\xi\operatorname{Im}k_l(\xi)\ge0$ and $\tau k_0(-i\tau)\ge c>0$ (it tends to $\frac12$ for $\kappa\to1$), (B.2) of Report G gives $\mathcal J_\kappa(f)\ge c\iint|f(x)-f(y)|^3|x-y|^{-k-\kappa}dxdy$, by continuity also for $\kappa=1$; and $\omega_f(r)^3\le Cr^{-k}\iint_{|x-y|<r}|f(x)-f(y)|^3dxdy$. $\square$

**4.2. Commutators.** Let $\nu$ be a finite measure with compact support, $\nu(B(x,r))\le C_\nu r^{k-A}$, $A<1$. $\langle\nu V,X\rangle$, $f_\varepsilon=\nu*\Phi_\varepsilon$, $V_\varepsilon=\nu*(K*\Phi_\varepsilon)$, $(\nu V)_\varepsilon$, $r_\varepsilon=f_\varepsilon V_\varepsilon-(\nu V)_\varepsilon$, $\mathsf w_{b,a}$ are as in B5 of Report G, and $\Psi_\varepsilon$ is the field $\Psi$ of 4.1 for $f=f_\varepsilon$; $\bar\omega(r)=\omega(r)+\int_0^r\frac\delta r\omega(\delta)\frac{d\delta}\delta$.

**Lemma 4.3.** *With constants that depend only on $k$ (not on $\kappa\in(0,1]$):*

(IV.2) $\|r_\varepsilon\|_{3/2}^{3/2}\le C\int_0^\infty\omega(r)^3\mathsf w_{\frac12,2}(\tfrac r\varepsilon)\frac{dr}r$, $\quad\|\nabla V_\varepsilon\|_3^3\le C\varepsilon^{-3}\int_0^\infty\omega(r)^3\mathsf w_{\frac12,2}(\tfrac r\varepsilon)\frac{dr}r$,

(IV.3) $\big|\int r_\varepsilon\cdot\Psi_\varepsilon dx\big|\le C\varepsilon^{-\kappa}\int_0^\infty\omega(r)^3\,\mathsf w_{\frac12,\kappa+\frac1{10}}(\tfrac r\varepsilon)\frac{dr}r .$

*(It is essential that the decay exponent in (IV.3) exceeds $\kappa$ by a fixed amount for $\kappa\to0$. Hölder's inequality as in (B.6) would give only the decay $\kappa$. The gain comes from the antisymmetry of $K$.)*

Proof. *(1) Pieces.* As in Report G let $f_\delta=\int_0^\infty g_\rho\frac{d\rho}\rho$, $g_\rho=\rho\operatorname{div}h_\rho$, $h_\rho=f_\delta*\Theta_\rho$, and $V_\delta=\int_0^\infty G_\rho\frac{d\rho}\rho$, $G_\rho=K*g_\rho$. $K*$ is a Calderón–Zygmund operator, so by (B.1) $g_\rho,\rho\nabla g_\rho,h_\rho$, their images under $K*$, all have $L^3$ norm at most $C\bar\omega(\rho)$. Also $\nabla V_\varepsilon=K*\nabla f_\varepsilon$, so $\|\nabla V_\varepsilon\|_3\le C\varepsilon^{-1}\omega(\varepsilon)$.

*(2) The symmetric form.* For $a,b\in C^\infty\cap L^3$ let $\mathsf B(a,b)=a\,(K*b)+b\,(K*a)$; then $\int\mathsf B(a,b)\cdot Y=\iint a(y)b(z)K(y-z)\cdot(Y(y)-Y(z))dydz$. *Claim: let $0<\rho\le r$, $a=\rho\operatorname{div}h$, $\|Y\|_3+r\|\nabla Y\|_3\le1$. Then*

(IV.4) $\big|\int\mathsf B(a,b)\cdot Y\big|\le C(\tfrac\rho r)^{4/5}(\|a\|_3+\|h\|_3)\|b\|_3 .$

Let $K'=\chi_0(\frac\cdot\rho)K$, $K''=K-K'$, $\chi_0$ a cut-off at radius $1$. The part with $K'$ is at most $\int_{|u|<2\rho}C|u|^{1-k}\int_0^1\!\int|a(y)b(y-u)\nabla Y(y-tu)|dy\,dt\,du\le C\rho\|a\|_3\|b\|_3\|\nabla Y\|_3$. In the part with $K''$ integrate by parts in $y$: it is $-\rho\iint h_i(y)b(z)[\partial_iK''(y-z)\cdot(Y(y)-Y(z))+K''(y-z)\cdot\partial_iY(y)]dydz$. As $|\partial_iK''(u)|\le C|u|^{-k-1}\mathbf 1_{|u|>\rho}$, the first term is at most $C\rho\|h\|_3\|b\|_3(\|\nabla Y\|_3\int_{\rho<|u|<r}|u|^{-k}du+\|Y\|_3\int_{|u|>r}|u|^{-k-1}du)\le C\frac\rho r(1+\log\frac r\rho)\|h\|_3\|b\|_3$, and the second is $-\rho\int h_i\,\partial_iY\cdot(K''*b)$, at most $C\frac\rho r\|h\|_3\|b\|_3$, because the truncated kernels are uniformly Calderón–Zygmund.

*(3) Pairs.* With $\mathsf c(a,b)=a_\varepsilon b_\varepsilon-(ab)_\varepsilon$ we have $\mathsf c(g_\rho,G_\sigma)+\mathsf c(g_\sigma,G_\rho)=\mathsf B((g_\rho)_\varepsilon,(g_\sigma)_\varepsilon)-\mathsf B(g_\rho,g_\sigma)_\varepsilon=:\mathsf C_{\rho\sigma}$. Let $\rho\le\sigma$; $\|\cdot\|$ stands for a bound divided by $\bar\omega(\rho)\bar\omega(\sigma)$.
- (i) If $\sigma\le r$, $r\ge\varepsilon$ and $\|Y\|_3+r\|\nabla Y\|_3\le1$, then by (IV.4) (mollification does not increase the norms, $\int\mathsf B_\varepsilon\cdot Y=\int\mathsf B\cdot Y_\varepsilon$) $|\int\mathsf C_{\rho\sigma}\cdot Y|\le C(\frac\rho r)^{4/5}$.
- (ii) $\|\mathsf C_{\rho\sigma}\|_{3/2}\le C\frac\varepsilon\rho\frac\varepsilon\sigma$ for $\rho\ge\varepsilon$, and $\le C\frac\rho\sigma$ for $\rho<\varepsilon\le\sigma$, as in Report G; for $\sigma<\varepsilon$, $\|\mathsf C_{\rho\sigma}\|_{3/2}\le C(\frac\rho\varepsilon)^{4/5}$: for $\mathsf B(g_\rho,g_\sigma)_\varepsilon$ by duality from (IV.4) with $r=\varepsilon$ (if $\|Y\|_3\le1$, then $\|Y_\varepsilon\|_3+\varepsilon\|\nabla Y_\varepsilon\|_3\le C$), and $\|(g_\rho)_\varepsilon\|_3\|(G_\sigma)_\varepsilon\|_3\le C\frac\rho\varepsilon\frac\sigma\varepsilon$.

By (ii), $\|\mathsf C_{\rho\sigma}\|_{3/2}\le C\mathsf w_{\frac25,1}(\frac\rho\varepsilon)\mathsf w_{\frac25,1}(\frac\sigma\varepsilon)$ in all cases. If $r\ge\varepsilon$ and $Y$ is as in (i), then

(IV.5) $|\int\mathsf C_{\rho\sigma}\cdot Y|\le C\,(\tfrac\varepsilon r)^{1/5}\,\mathsf w_{\frac25,\frac12}(\tfrac\rho\varepsilon)\,\mathsf w_{\frac25,\frac12}(\tfrac\sigma\varepsilon)\,\bar\omega(\rho)\bar\omega(\sigma)$:

for $\sigma<\varepsilon$ this is (i); for $\sigma>r$ it is (ii) with $\frac\varepsilon\sigma\le(\frac\varepsilon\sigma)^{4/5}(\frac\varepsilon r)^{1/5}$; for $\varepsilon\le\sigma\le r$ take the bound (ii) to the power $\frac34$ and the bound (i) to the power $\frac14$: $(\frac\rho\sigma)^{3/4}(\frac\rho r)^{1/5}$ if $\rho<\varepsilon$, and $(\frac\varepsilon\rho)^{3/4}(\frac\varepsilon\sigma)^{3/4}(\frac\rho r)^{1/5}=(\frac\varepsilon\rho)^{11/20}(\frac\varepsilon\sigma)^{3/4}(\frac\varepsilon r)^{1/5}$ if $\rho\ge\varepsilon$.

*(4) Summation.* $r_{\varepsilon,\delta}=\frac12\iint\mathsf C_{\rho\sigma}\frac{d\rho}\rho\frac{d\sigma}\sigma$ (absolutely convergent for fixed $\delta$) and $r_{\varepsilon,\delta}\to r_\varepsilon$ boundedly for $\delta\to0$, as in Report G. So $\|r_\varepsilon\|_{3/2}\le C(\int\bar\omega\,\mathsf w_{\frac25,1}(\frac r\varepsilon)\frac{dr}r)^2$. The kernel of $\Psi_\varepsilon$ is $c(k,k,\kappa)^{-1}\nabla G_\varepsilon$, $G_\varepsilon=\varepsilon^{1-k-\kappa}G(\frac\cdot\varepsilon)$, $|\partial^\gamma G(x)|\le\frac C{1-\kappa}(1+|x|)^{1-k-\kappa-|\gamma|}$, and $c(k,k,\kappa)^{-1}\le C(1-\kappa)$. Cutting it dyadically as in the proof of (B.5), $\Psi_\varepsilon=\sum_{j\ge0}r_j^{-\kappa}\,\nu*\psi^j_{r_j}$, $r_j=2^j\varepsilon$, $\int\psi^j=0$, with $\psi^j$ bounded in $C^2_c(B(0,2))$ uniformly in $j,\kappa$ (for $\kappa=1$ one term, $-c'\nabla f_\varepsilon$). By (B.1) $Y=\nu*\psi^j_{r_j}$ satisfies $\|Y\|_3+r_j\|\nabla Y\|_3\le C\bar\omega(r_j)$. So by (IV.5), as $\bar\omega(r)\le C\bar\omega(r')$ for $r'\le r\le2r'$,
$$\Big|\int r_\varepsilon\cdot\Psi_\varepsilon\Big|\le C\sum_jr_j^{-\kappa}\Big(\frac\varepsilon{r_j}\Big)^{\frac15}\bar\omega(r_j)\Big(\int\bar\omega\,\mathsf w_{\frac25,\frac12}\Big)^2\le C\varepsilon^{-\kappa}\int\bar\omega\,\mathsf w_{\frac12,\kappa+\frac15}(\tfrac r\varepsilon)\frac{dr}r\Big(\int\bar\omega\,\mathsf w_{\frac25,\frac12}(\tfrac r\varepsilon)\frac{dr}r\Big)^2 .$$
By Fubini $\bar\omega$ may be replaced by $\omega$ (all exponents are $<1$ at $0$). Finally, for $\kappa\le1$, Hölder's inequality with the factor $\mathsf w_{\frac16,\frac13(\kappa+\frac1{10})}$ in $L^3$ and the rest, which decays with exponents $\ge\frac1{10}$ on both sides, in $L^{3/2}(\frac{dr}r)$ bounds the cube of each of the three integrals by $C\int\omega^3\mathsf w_{\frac12,\kappa+\frac1{10}}(\frac r\varepsilon)\frac{dr}r$. This is (IV.3); (IV.2) follows in the same way from the bound for $\|r_\varepsilon\|_{3/2}$, and from $\omega(\varepsilon)^3\le C\int_{\varepsilon/2}^\varepsilon\bar\omega^3\frac{dr}r$. $\square$

**4.3. From $\kappa<0$ to $\kappa=1$.** Let $\nu=\chi\nu_\infty$, $J^0_\varepsilon=\int(\nu V)_\varepsilon\cdot\Psi_\varepsilon dx=\langle\nu V,\Psi_\varepsilon*\Phi_\varepsilon\rangle$. Since $\mathcal J_\kappa(f_\varepsilon)=\int r_\varepsilon\cdot\Psi_\varepsilon+J^0_\varepsilon$, Lemma 4.2 for $f_\varepsilon$, (IV.3) and $\omega(r)\le\omega_{f_\varepsilon}(r)+C\int_0^\varepsilon\frac\delta r\bar\omega(\delta)\frac{d\delta}\delta$ for $r\ge\varepsilon$ (as before (B.9)) give for $0<\varepsilon\le1$, $0<\kappa\le1$

(IV.6) $\displaystyle\int_\varepsilon^\infty\omega^3r^{-\kappa}\frac{dr}r\le C_0\Big\{\varepsilon^{-\kappa}\int_0^\infty\omega(r)^3\mathsf w_{\frac12,\kappa+\frac1{10}}(\tfrac r\varepsilon)\frac{dr}r+|J^0_\varepsilon|\Big\}$, *$C_0=C_0(k)$ independent of $\kappa$.*

**Lemma 4.4 (gap).** *There is $\gamma_0=\gamma_0(k)\in(0,\frac14]$: let $0<\kappa\le1$, $C_0|J_\varepsilon^0|\le B$ for $0<\varepsilon\le1$, and $\int_0^1\omega^3r^{\gamma-\kappa}\frac{dr}r<\infty$ for some $\gamma\in(0,\gamma_0]$. Then $\int_0^\infty\omega^3r^{-\kappa}\frac{dr}r\le2B$.*

Proof. Let $h(\varepsilon)$ be the left side of (IV.6), and suppose $h(\varepsilon_2)>2B$ for some $\varepsilon_2\le1$. Then $h(\varepsilon)\le2C_0\varepsilon^{-\kappa}\int\omega^3\mathsf w(\frac r\varepsilon)\frac{dr}r$ for $\varepsilon\le\varepsilon_2$, $\mathsf w=\mathsf w_{\frac12,\kappa+\frac1{10}}$. Integrate against $\varepsilon^{\gamma-1}d\varepsilon$ over $(0,\varepsilon_2)$. The left side is $\gamma^{-1}Z$, $Z=\int_0^\infty\omega^3r^{-\kappa}\min(r,\varepsilon_2)^\gamma\frac{dr}r\in(0,\infty)$. For $r\le\varepsilon_2$, $\int_0^\infty\varepsilon^{\gamma-\kappa}\mathsf w(\frac r\varepsilon)\frac{d\varepsilon}\varepsilon=r^{\gamma-\kappa}\int_0^\infty t^{\kappa-\gamma}\mathsf w(t)\frac{dt}t\le14\,r^{\gamma-\kappa}$, as $\gamma\le\frac14$; for $r\ge\varepsilon_2$, $\int_0^{\varepsilon_2}\varepsilon^{\gamma-\kappa}(\frac\varepsilon r)^{\kappa+\frac1{10}}\frac{d\varepsilon}\varepsilon\le10\,r^{-\kappa}\varepsilon_2^\gamma$. So $\gamma^{-1}Z\le28C_0Z$, which is false for $\gamma\le\gamma_0:=\min(\frac14,\frac1{56C_0})$. $\square$

*External term, $\kappa<1$.* $\Psi_\varepsilon*\Phi_\varepsilon=\mathcal K_\varepsilon*\nu$ with an odd kernel, $|\mathcal K_\varepsilon(u)|\le C(\varepsilon+|u|)^{-k-\kappa}$. As in the proof of Proposition 3.2 ("External term"), (L2)$_{e_1}$ with $e_1=-\frac{1-\kappa}2$ gives $|J^0_\varepsilon|\le C_\kappa$, because $\kappa<1+e_1$ and $\kappa<1+\frac{e_1}2$.

*Climbing.* Take $\kappa=\frac{\gamma_0}2$, $\gamma=\gamma_0$ in Lemma 4.4; the hypothesis is (IV.1) with the exponent $\frac{\gamma_0}2$. Then raise $\kappa$ in steps of length $\le\gamma_0$. We obtain

(IV.7) $\int_0^\infty\omega^3r^{-\kappa}\frac{dr}r\le C_\kappa$ for every $\kappa<1$, uniformly for the class.

*Consequence.* $\|\nu*\Phi_\varepsilon\|_3\le\|\nu*\Phi_1\|_3+\int_0^1\|\delta\partial_\delta(\nu*\Phi_\delta)\|_3\frac{d\delta}\delta\le C+C\int_0^1\bar\omega\frac{d\delta}\delta\le C$ by (IV.7) with $\kappa=\frac12$. So $\nu_\infty$ has a density $f_\infty\in L^3_{loc}$, and by scaling

(IV.8) $\|f_\infty\|_{L^3(B(0,\rho))}\le C\rho^{\frac k3-a'}$ for $\rho\ge1$.

*External term, $\kappa=1$.* Now $\Psi_\varepsilon*\Phi_\varepsilon=-c'\,\nu*\nabla\Phi^{(2)}_\varepsilon$, $\Phi^{(2)}=\Phi*\Phi$, and with $f=\chi f_\infty$, $E(x)=\int K(x-y)(\chi(y)-\chi(x))f_\infty(y)dy$
$$J^0_\varepsilon=\int(\Psi_\varepsilon*\Phi_\varepsilon)\cdot E\,d\nu=-\frac{c'}2\iint\nabla\Phi^{(2)}_\varepsilon(x-z)\cdot(E(x)-E(z))f(x)f(z)\,dxdz .$$
*$\|\nabla E\|_{L^3(B(0,4))}\le C$:* the part of $f_\infty$ off $B(0,8)$ contributes $-\nabla\big(\chi(x)\int_{|y|>8}K(x-y)f_\infty dy\big)$, bounded by (L1). For $g=f_\infty\mathbf 1_{B(0,8)}$ the kernel of $\nabla E$ is $\nabla K(x-y)(\chi(y)-\chi(x))-K(x-y)\otimes\nabla\chi(x)$, which up to $O(|x-y|^{1-k})$ is a combination of $\partial_l\chi(x)\,u_l\partial_iK_j(u)$ and $\partial_i\chi(x)K_j(u)$, $u=x-y$. These kernels are homogeneous of degree $-k$, smooth off $0$, with spherical mean $0$ ($u_l\partial_iK_j=\partial_i(u_lK_j)-\delta_{il}K_j$, and a derivative of a function homogeneous of degree $1-k$ has spherical mean $0$). So $\nabla E$ is a singular integral of $g$ plus a bounded multiple of $g$ plus a convergent integral, and its $L^3$ norm is at most $C\|g\|_3$.
With $E(x)-E(x-u)=\int_0^1u\cdot\nabla E(x-tu)dt$ and Hölder's inequality, $|J^0_\varepsilon|\le C\|\nabla E\|_{L^3(B(0,4))}\|f\|_3^2\le C$ for $0<\varepsilon\le1$.

So Lemma 4.4 with $\kappa=1$, $\gamma=\gamma_0$ (its hypothesis is (IV.7) for $\kappa=1-\gamma_0$) gives

(IV.9) $\displaystyle\int_0^\infty\omega_\nu(r)^3r^{-1}\frac{dr}r\le C,\qquad\nu=\chi\nu_\infty.$

By scaling the same holds, with constants depending on $R$, for $\chi$ replaced by $\chi(\frac\cdot R)$.

**4.4. The maximum principle; end of the proof of Theorem 4.1.** Let $V=K*\nu_\infty$ (principal value; $V\in L^3_{loc}$ by (IV.8) and (L1)), $v=V\cdot e$. We follow B7 of Report G with $\alpha=1$, $L=(-\Delta)^{1/2}$.

*(B.10):* $\frac1{|B(0,\rho)|}\int_{B(0,\rho)}|V|dx\le C\rho^{-a'}$ for $\rho\ge1$. The part of $\nu_\infty$ off $B(0,2\rho)$ gives at most $C\int_{|y|>2\rho}|y|^{-k}d\nu_\infty\le C\rho^{-a'}$; by Hölder's inequality and the Calderón–Zygmund theorem the other part gives at most $C\rho^{-k/3}\|f_\infty\|_{L^3(B(0,2\rho))}\le C\rho^{-a'}$, by (IV.8).

*(B.11):* for every $R\ge4$ there are $\varepsilon_j\to0$ with $\|r_{\varepsilon_j}\|_{L^{3/2}(B(0,R/2))}(1+\|\nabla V_{\varepsilon_j}\|_{L^3(B(0,R/2))})\to0$, where now $f_\varepsilon=\nu_\infty*\Phi_\varepsilon$, $V_\varepsilon=V*\Phi_\varepsilon$, $r_\varepsilon=f_\varepsilon V_\varepsilon$ (by (L3)). Let $\nu=\chi(\frac\cdot R)\nu_\infty$ and $\mathsf A(\varepsilon)=\int_0^\infty\omega_\nu(r)^3\mathsf w_{\frac12,2}(\frac r\varepsilon)\frac{dr}r$. As in Report G, (IV.2) and $\|\nu*\Phi_\varepsilon\|_3\le C_R$ give
$$\|r_\varepsilon\|_{L^{3/2}(B(0,R/2))}\le C_R(\mathsf A(\varepsilon)^{2/3}+\varepsilon),\qquad\|\nabla V_\varepsilon\|_{L^3(B(0,R/2))}\le C_R(\varepsilon^{-1}\mathsf A(\varepsilon)^{1/3}+1).$$
By (IV.9) and Fubini $\int_0^1\varepsilon^{-1}\mathsf A(\varepsilon)\frac{d\varepsilon}\varepsilon\le C\int_0^\infty\omega_\nu^3r^{-1}\frac{dr}r<\infty$, because $\int_0^\infty t\,\mathsf w_{\frac12,2}(t)\frac{dt}t<\infty$. So there are $\varepsilon_j\to0$ with $\varepsilon_j^{-1}\mathsf A(\varepsilon_j)\to0$, and the product is at most $C_R(\varepsilon_j^{-1}\mathsf A+\mathsf A^{2/3}+\mathsf A^{1/3}+\varepsilon_j)\to0$.

*Conclusion.* $K=\nabla\frac{|\cdot|^{1-k}}{1-k}$ and $L(|\cdot|^{1-k}*g)=c'g$, $c'>0$, so $LV_\varepsilon=-c_1\nabla f_\varepsilon$, $c_1>0$. The rest of B7 ("The inequality for $H(v)$") holds word for word for $\alpha=1$: (B.12) $\int H(v)L\zeta\,dx\le0$ for $0\le\zeta\in C_c^\infty$, then for $\zeta=\int_0^T(p_t*\Phi_1)(x-\cdot)dt$ with the Poisson kernel $p_t\le Ct^{-k}(1+\frac{|x|}t)^{-k-1}$; (B.10) gives $H(v)=0$, hence $V=0$, $f_\varepsilon$ is constant, and by (L1) $\nu_\infty=0$. $\square$

*Remark.* Theorem 4.1 and Proposition 3.2 together: for $k\ge2$, $k-1<s\le k$, a measure on $\mathbb R^k$ with (L1), (L3) and one estimate (L2)$_{-\kappa_1}$ as above is $0$.

# 5. Statement S2

Let $s=4$, $d\ge6$. For $s=4$, $k=4$ the constant $c_s=\frac{k-s}{k+1}$ in the thinness estimate is $0$. With $k=5$ we get thinness around a $5$-plane $E_5$. *Idea:* either the fifth eigenvalue of the far-field matrix is relatively large, and then the measure is thin around a $4$-plane, with a larger width; or it is small, and then the far field is almost constant along $E_5$, and the balance between $M$ and the far field moves from $t$ to a larger scale $t_2$. In both cases S3 has to be used with the *effective* size of the far field on $\operatorname{supp}\mu$.

**5.1. The far field on the support.** $0\in\operatorname{supp}\mu$; $T$, $M$, $a$, $t=(M/a)^{1/5}$, $F(x)=F(0)+\mathsf Ax+E_2(x)$, $\mathsf A=a(I-5\mathsf P)$, $p_1\ge p_2\ge\dots$ (eigenvalues of $\mathsf P$, $\sum p_i=1$) as in Report G, C2–C4; $c_1,c_2$ are the constants of Proposition C4 for $k=5$, and we assume $t\le c_2T$ in 5.1–5.4. Put
$$c_0=1-5p_5 .$$
As $5p_5\le p_1+\dots+p_5\le1$, $c_0\in[0,1]$; $p_1\le1-4p_5=\frac{1+4c_0}5$, so $|1-5p_i|\le4c_0$ for $i\le5$; and $p_i\le\frac16$, $1-5p_i\ge\frac16$ for $i\ge6$. Let $E_5$ be spanned by the eigenvectors with $i\le5$, $E_+=E_5^\perp$. (3.1) and Lemma 3.1 hold for $s=4$, so Proposition C4 of Report G applies with $k=5$, $c_s=\frac16$:

(5.1) $|x_+-b_0|\le C\,\frac{t^2+|x|^2}T$ for $x\in\operatorname{supp}\mu$, $|x|\le\frac12c_1T$.

*Effective quantities.* Let $a_2(r)=a\,(c_0+\frac rT)$ and let $t_2$ be the solution of $M=a_2(t_2)t_2^5$. Since $M=at^5\le a_2(T)T^5$ and $a_2\le2a$ on $(0,T)$, it exists, $t_2\ge\frac12t$; and $M\ge\frac aTt_2^6$ gives $t_2\le(t^5T)^{1/6}\le c_2^{5/6}T$. Let
$$g_2=a_2(t_2)t_2=\frac M{t_2^4},\qquad\mathsf g_p(R)=a\,c_0\max(R,t_2)+\frac aT\max(R,|p|,t_2)^2 .$$
So $\mathsf g_0(R)=g_2$ for $R\le t_2$, $\mathsf g_p(R)\ge g_2$, $\mathsf g_p$ is constant on $(0,t_2]$, $\mathsf g_p(t_2)\le g_2+\frac aT|p|^2$, and $\mathsf g_p(4R)\le16\,\mathsf g_p(R)$. With a small constant $c_4=c_4(d)$:

(5.2) $|F(x)-F(z)|\le C\,\mathsf g_p(R)$ for $x,z\in\operatorname{supp}\mu\cap B(p,4R)$, $|p|,R\le c_4T$.

[$\mathsf A$ preserves $E_5$ and $E_+$. The $E_5$-part of $\mathsf A(x-z)$ is at most $4c_0a\cdot8R$; the $E_+$-part is, by (5.1), at most $a\cdot C\frac{t^2+(|p|+4R)^2}T$, and $t\le2t_2$; and $|E_2(x)-E_2(z)|\le C\frac aTR(|p|+R)$.]

*Densities.* For $|p|\le c_4T$ and $0<R\le c_4T$ let
$$\mathsf G(p,R)=\int_R^{T/16}\theta(p,r)\frac Rr\frac{dr}r+\mathsf g_p(R).$$
This replaces $G(p,R)$, which contains the term $aR$ of the full far field. We have

(5.3) $\theta(p,r)\le Mr^{-4}=g_2(\frac{t_2}r)^4$ for $r\le\frac T{16}$; so $\mathsf G(p,R)\le C\mathsf g_p(R)$ for $t_2\le R\le c_4T$, and in particular $\mathsf G(p,t_2)\le C(g_2+\frac aT|p|^2)$;

(5.4) $\mathsf G(p,4R)\le16\,\mathsf G(p,R)$; $\ \mu(B(p,\Lambda R))\le C_\Lambda R^4\mathsf G(p,R)$ if $\Lambda R\le\frac T{32}$; $\ \mathsf G(x,R)\le C\mathsf G(p,R)$ for $|x-p|\le3R$ (for $r\ge\frac T{64}$ use $\theta(x,r)\le CMT^{-4}\le Cg_2$).

**5.2. The estimates of Sections 1 and 2 with $\mathsf G$ in place of $G$.** $\kappa=1$, so $\sigma=\frac72$; $\mathsf h(p,R)$ is as in Section 1. Constants depend only on $d$ (and $\delta$). $c_5\ll c_4$ is a small constant depending on $d$, and we decrease $c_2$ so that $t_2\le c_5T$.

**Proposition 5.1.** *Let $0<\delta\le1$, $|p|\le c_5T$, $0<R\le c_5T$, $\mu(B(p,R))>0$. Then $\mathsf h(p,R)\le C\,q^\delta R^5\,\mathsf G(p,R)^3$, $q=\dfrac{R^4\mathsf G(p,R)}{\mu(B(p,R))}$.*

Proof. Steps 1 and 2 of the proof of Proposition 1.1 do not change: $\mathsf h(p,R)\le C\limsup_\varepsilon|J^0_\varepsilon|$ (1.3). *One step:* let $m_R=\mu(B(p,R))$, $D=m_{4R}/m_R$, $R\le c_4T$ (with $c_4$ small). We show for $0<\eta\le1$

(5.5) $\mathsf h(p,R)\le C\eta D^2\,\mathsf h(p,4R)+C_\eta D^2m_{2R}R\,\mathsf G(p,R)^2$.

In the formula for $V_{\delta'}(x)-V_{\delta'}(z)$ at the beginning of the proof of (4.5) of the text ($x,z\in\operatorname{supp}\mu\cap B(p,2R)$, $\varrho=|x-z|$, $\chi_R=\chi(\frac{\cdot-p}R)$) separate the integral over $|y|\ge\frac T8$. There $\chi_R(y)=0$, so this part is exactly $-\chi_R(x)(F(x)-F(z))$, at most $C\mathsf g_p(R)$ by (5.2). The rest is estimated as in the text, with $\mu_{in}=\mu\mathbf 1_{B(0,T/8)}$ in place of $\mu$:
$$|V_{\delta'}(x)-V_{\delta'}(z)|\le C\frac\varrho R\Big[\int_\varrho^R(\theta(x,r)+\theta(z,r))\frac{dr}r+\frac1\varrho\int_0^{6\varrho}(\theta(x,r)+\theta(z,r))dr+\hat S+\mathsf G(p,R)\Big]+C\mathsf g_p(R),$$
$\hat S=\sup|S_R|$ over $\operatorname{supp}\mu\cap B(p,3R)$. For $x,z$ in this set $S_R(x)-S_R(z)=F(x)-F(z)+\int[K_R(x-y)-K_R(z-y)]d\mu_{in}(y)$, at most $C\mathsf G(p,R)$ by (5.2), (5.4). The mean value of $S_R$ is estimated as in Section 1, so again $\hat S\le\frac C{m_R}\int_{B(p,3R)}\frac1R\int_0^{2R}\theta\,dr\,d\mu+C\mathsf G(p,R)$.
So the only new term in $J^0_\varepsilon$ is, as $|K^{\varepsilon\varepsilon}(u)|\le C|u|^{\kappa-s}$,
$$C\mathsf g_p(R)\int d\nu(x)\int_0^{16R}\theta_\nu(x,r)r^\kappa\frac{dr}r\le C\mathsf g_p(R)\Big(\mathsf h(p,R)\,m_{2R}\int_0^{16R}r^\kappa\frac{dr}r\Big)^{1/2}\le C\big(\mathsf h(p,R)\,m_{2R}R^\kappa\mathsf G(p,R)^2\big)^{1/2}$$
(here $\kappa>0$ is used). It has the same form as the other terms, and the rest of Step 3 of Section 1 gives (5.5) (there $2-\kappa=1$).

*Iteration.* Let $R_j=4^jR$, $J$ the largest index with $R_J\le c_4T$. For $j<J$ use (5.5) or, at indices with $m_{R_{j+1}}>\Lambda m_{R_j}$, monotonicity, as in Step 4 of Section 1; by (5.4) $\mathsf G(p,R_j)\le16^j\mathsf G(p,R)$ and $m_{R_j}\le C4^{6j}q\,m_R$, so with $L_0$ large enough (an absolute constant) the sum converges as before. For the last term use Proposition 1.1 at $(p,R_J)$: $G(p,R_J)\le C(MT^{-4}+aT)\le C\mathsf g_p(R_J)\le C16^J\mathsf G(p,R)$, because $\mathsf g_p(R_J)\ge\frac aTR_J^2\ge c\,aT$ and $MT^{-4}\le g_2$; so $\mathsf h(p,R_J)\le C\,4^{CJ}q^\delta R^5\mathsf G(p,R)^3$ with an absolute constant $C$ in the exponent, which is compensated by $4^{-\frac34L_0J}$. $\square$

**Corollary 5.2.** *$\displaystyle\iint_{B(p,R)^2}|x-y|^{-3}d\mu d\mu\le C\int_{B(p,R)}\int_0^{4R}\theta(x,r)dr\,d\mu(x)\le C\,R^5\,\mathsf G(p,R)^2$ for $|p|,R\le c_5T$.* The proof is that of Corollary 1.2. $\square$

**Proposition 5.3 (effective small gain).** *There are $\beta'=\beta'(d)\in(0,\frac14]$ and $C=C(d)$ such that $\theta(p,r)\le C\big(\frac Rr\big)^{1-\beta'}\mathsf G(p,R)$ for all $|p|\le c_5T$, $0<r\le R\le t_2$.*

Proof. *(1)* If $R\le t_2$ and $R^4\mathsf G(p,R)\le2\mu(B(p,R))$, then $\int_0^Rb(r)^2\frac{dr}r\le C(R\,\mathsf G(p,R))^2$, $b(r)=r\theta(p,r)$. This is Proposition 2.2, with the same proof: the identity (2.1) is used only on $\operatorname{supp}\mu$, there $|S_R|\le C\mathsf G(p,R)$ by the bound for $\hat S$ and Corollary 5.2, and otherwise only Corollary 1.2 and mass bounds are used.

*(2)* Fix $p$; for $0<u\le t_2$ write $\mathsf G(u)=P(u)+\gamma_p$, $\gamma_p=\mathsf g_p(t_2)$, $P(u)=\int_u^{T/16}\theta\frac ur\frac{dr}r$, $g(u)=u\mathsf G(u)$, $\mathsf F(u)=\int_0^ub^2\frac{dr}r$. *$\mathsf F(u)\le C_0g(u)^2$ for $0<u\le t_2$:* where $\mathsf G>2\theta$, we have $u\mathsf G'=P-\theta\ge-\frac12\mathsf G$, so $g(u')\le(\frac{u'}u)^{1/2}g(u)$ for $u'<u$ as long as $\mathsf G>2\theta$ on $(u',u)$, and $b\le\frac12g$ there. With this change part (a) of the proof of Theorem S3 applies.

*(3)* Let $R\le t_2$, $g_R=g(R)$. For $u\le R$, $g(u)=u^2\int_u^Rb(r)r^{-2}\frac{dr}r+(\frac uR)^2RP(R)+u\gamma_p\le u^2\int_u^Rbr^{-2}\frac{dr}r+\frac uRg_R$. (The far field does not decrease linearly any more; this costs only the size of $\beta'$.) By Cauchy–Schwarz $g(u)^2\le2u^{3/2}\mathsf H(u)$, $\mathsf H(u)=\int_u^Rb^2r^{-3/2}\frac{dr}r+R^{-3/2}g_R^2$. So $Z=\mathsf F+u^{3/2}\mathsf H$ satisfies $Z'=\frac32u^{1/2}\mathsf H\ge\frac{2\beta'}uZ$ with $2\beta'=\frac{3/2}{1+2C_0}$, and we conclude as in the proof of Theorem S3. $\square$

**5.3. Consequences.** For $|p|\le c_5T$ put $\gamma_p=g_2+\frac aT|p|^2$ (comparable to $\mathsf g_p(t_2)$).

(5.6) $\theta(p,r)\le C(\frac{t_2}r)^{1-\beta'}\gamma_p$ for $0<r\le t_2$; hence $\int_{|y|<T/8}|p-y|^{-3}d\mu(y)\le C\,t_2\,\gamma_p$. [Proposition 5.3 with $R=t_2$ and (5.3).]

(5.7) $|F(x)|\le C_7\,\gamma_x$ for $x\in\operatorname{supp}\mu$, $|x|\le\frac12c_5T$. [Proof of Lemma 3.1 with $t_2$ in place of $t$: for almost every $x$ take the first $i\ge0$ with $\mu(B(x,2^{1-i}t_2))\le2^{d+1}\mu(B(x,2^{-i}t_2))$, $r=2^{-i}t_2$. Then $\theta(x,r')\le C\frac{r'}{t_2}g_2$ for $r\le r'\le t_2$, so $\mathsf G(x,r)\le C\gamma_x$ and $\int_r^{T/8}\theta(x,3r')\frac{dr'}{r'}\le C\gamma_x$. On $\operatorname{supp}\mu\cap B(x,2r)$, $|F-F(x)|\le C\gamma_x$ by (5.2), and by (5.6), Proposition 5.3 at $x'\in B(x,2r)$, $\frac1r\int_0^{2r}\theta(x',r')dr'\le C\gamma_x$. The identity (C.5) of Report G for $X=\phi\frac{F(x)}{|F(x)|}$ gives the claim.]

(5.8) $\mathsf G(0,R)\ge c_\mu R^{-(1-\beta')}$ for $1\le R\le t_2$, $c_\mu>0$. [Proposition 5.3 with $p=0$, $r=1$.]

**5.4. Two regimes.** Fix $\varepsilon_1\in(0,1)$.

*Regime I: $c_0>T^{\varepsilon_1}\frac{t_2}T$; regime II: $c_0\le T^{\varepsilon_1}\frac{t_2}T$.*

**Proposition 5.4 (thinness in regime I).** *There are $c_6=c_6(d)>0$, $C$ and $T_0(\varepsilon_1,d)$ such that in regime I, for $T\ge T_0$, there is a $4$-dimensional subspace $E_4$ with $\operatorname{dist}(x,E_4)\le C\dfrac{t_2^2+|x|^2}{c_0T}$ for $x\in\operatorname{supp}\mu$, $|x|\le c_6c_0T$. In particular $\operatorname{supp}\mu\cap B(0,t_2)$ lies in the $Cw$-neighbourhood of $E_4$, $w=\frac{t_2^2}{c_0T}\le T^{-\varepsilon_1}t_2$.*

Proof. We repeat the proof of Proposition C4 of Report G with $k=4$, $E_4$ spanned by the eigenvectors with $i\le4$, and with
$$a'=ac_0,\qquad T'=c_0T,\qquad t'=t_2$$
in place of $a,T,t$. In regime I, $\frac{t'}{T'}<T^{-\varepsilon_1}$ is as small as we like. What is needed:
- on $E_4^\perp$ the eigenvalues of $\mathsf A$ are at least $\frac{a'}6$ ($=a'$ for $i=5$, $\ge\frac a6$ for $i\ge6$); only this lower bound is used;
- $|E_2(x)|\le C\frac aT|x|^2=C\frac{a'}{T'}|x|^2$; and, as $g_2\le2a't'$, (5.7) gives $|F(x)|\le Ca'(t'+\frac{|x|^2}{T'})$ on $\operatorname{supp}\mu$, (5.6) gives $\int_{|y|<T/8}|x-y|^{-3}d\mu(y)\le Ct'a'(t'+\frac{|x|^2}{T'})$, and $MT'^{-4}=g_2(\frac{t'}{T'})^4\le2a'\frac{t'^2}{T'}$.

Compared with Report G the bounds for $F$ and for the potential contain an additional term with $\frac{|x|^2}{T'}$. *(1), (2):* $|p(x)|\le C_8(t'+\frac{|x|^2}{T'})$, $|b_0'|\le C_8t'$ as before, and this was the input for the barrier $g=|p|-b-\beta_*|x_4|^2$, $\beta_*=\frac{C_\beta}{T'}$, $b=C_b\frac{t'^2}{T'}$ on $\frac12c_1T'\le|x|\le c_1T'$. *(3):* the additional term in the self-interaction is at most $C\beta_*t'a'\frac{|x|^2}{T'}\le C\,C_\beta\frac{t'}{T'}\cdot\frac{a'}{T'}|x|^2$. *(4):* the additional term in $2\beta_*x_4\cdot F(x)$ is at most $C\beta_*a'|x_4|\frac{|x|^2}{T'}\le Cc_1\beta_*a'|x_4||x|$ for $|x|\le c_1T'$. Since $|x|^2\le3(|x_4|^2+|p|^2+|b_0'|^2)$ and $|p|\le c_1T'$ on $\Omega$, both are at most $\frac{a'}{100}(\beta_*|x_4|^2+|p|)+C(C_\beta)a'\frac{t'^2}{T'}$, if $c_1$ is small depending on $C_\beta$ and $\frac{t'}{T'}$ is small. So with the main term $\frac{a'}6|p|\ge\frac{a'}{12}|p|+\frac{a'}{12}(b+\beta_*|x_4|^2)$ on $\Omega$ the conclusion (5) is reached as before for large $C_b$: $|p(x)|\le b+\beta_*|x_4|^2$ and $|b_0'|\le b$. $\square$

**Proposition 5.5 (density in regime I).** *For all $\varepsilon_1,\delta'\in(0,1)$ there is $T_0(\mu,\varepsilon_1,\delta')$ such that for $T\ge T_0$ in regime I: $\theta(0,r)\le T^{\delta'}g_2$ for $wT^{\delta'}\le r\le t_2$.*

Proof. As Proposition 3.3, with $g_2,t_2$ in place of $at,t$. If the claim fails for $T_j\to\infty$, choose $a'=\frac{\delta'}4$, $r_j\in[r,t_{2,j}]$, $\theta_j=\theta(0,r_j)$ as there. Since $\frac{t_2}r\le\frac{c_0T}{t_2T^{\delta'}}\le T$, $\theta_j\ge T_j^{\delta'/2}g_{2,j}$; by (5.6) $\frac{t_{2,j}}{r_j}\ge T_j^c$; $\theta(0,r')\le2\theta_j(\frac{r_j}{r'})^{a'}$ on $[r_j,t_{2,j}]$; and $g_{2,j}\le T_j^{-\delta'/4}\theta_j\rho^{-a'}$ for $\rho\le\frac{t_{2,j}}{r_j}\le T_j$, so $\mathsf G(0,\rho r_j)\le C\theta_j\rho^{-a'}$ for $1\le\rho\le\frac{t_{2,j}}{r_j}$. Let $\lambda_j(B)=\frac{\mu(r_jB)}{\theta_jr_j^4}$.
*(L1)* with $A=1-\beta'$: Proposition 5.3 at $r_jp$ with $R=\rho r_j$. *(L2)$_{-1}$* with $\frac{a'}2$: Proposition 5.1 at $(0,\rho r_j)$, $q\le C\rho^4$, $\delta=\frac{a'}8$. *Support:* by Proposition 5.4 the limit measure $\nu\ne0$ lives on a $4$-dimensional subspace, since $\frac w{r_j}\le T_j^{-\delta'}$. *(L3):* (C.5) of Report G and $|F|\le Cg_2$ on $\operatorname{supp}\mu\cap B(0,t_2)$, $\theta_j^{-1}g_{2,j}\to0$, as in Proposition C5. So $\nu$ on $\mathbb R^4$ satisfies the hypotheses of Theorem 4.1 with $k=s=4$, $\kappa_1=1$, and $\nu=0$, a contradiction. $\square$

**5.5. Theorem S2 (proved).** *Let $s=4$, $d\ge6$, and let $\beta'=\beta'(d)\in(0,\frac14]$ be the number of Proposition 5.3 (we may assume $\beta'\le\beta(d,4)$). For every nice reflectionless $\mu\ne0$ in $\mathbb R^d$ and every*
$$g<g_2^*(d):=\frac{2(3+\beta')}{3-\beta'}=2+\frac{4\beta'}{3-\beta'}$$
*we have $R^{-g}\mu(B(0,R))\to\infty$. So S2 holds with every $\varepsilon<\frac{4\beta'}{3-\beta'}$.*

Proof. As in 3.5 let $0\in\operatorname{supp}\mu$ and suppose that $M=\mu(B(0,T))\le T^g$ for a sequence $T\to\infty$, with some $g<g_2^*$. $a>0$, $a\le\frac CT$, $t\ge(cMT)^{1/5}\to\infty$. $c>0$ and $C$ do not depend on $T$ (they may depend on $\mu,\varepsilon_1,\delta'$); $C$ in exponents is absolute.

*Case A: $t>c_2T$ for infinitely many $T$.* Then $a=Mt^{-5}\le CMT^{-5}$, $G(0,\frac T8)\le C(MT^{-4}+aT)\le CMT^{-4}$, and Theorem S3 with $p=0$, $r=1$, $R=\frac T8$ gives $M\ge cT^{3+\beta}$. As $g_2^*<3$, this is impossible.

*Case B: regime II, $c_0\le T^{\varepsilon_1}\frac{t_2}T$.* Then $g_2=a(c_0+\frac{t_2}T)t_2\le CT^{\varepsilon_1-2}t_2^2$. By (5.8) with $R=t_2$ and (5.3), $g_2\ge ct_2^{-(1-\beta')}$. So $t_2^{3-\beta'}\ge cT^{2-\varepsilon_1}$ and
$$M=g_2t_2^4\ge c\,t_2^{3+\beta'}\ge c\,T^{(2-\varepsilon_1)\frac{3+\beta'}{3-\beta'}} .$$

*Case C: regime I, $c_0>T^{\varepsilon_1}\frac{t_2}T$.* Let $0<\delta'<\varepsilon_1$, $R=\max(1,wT^{\delta'})\le t_2$. By Proposition 5.5, $\mathsf G(0,R)\le\int_R^{t_2}T^{\delta'}g_2\frac Rr\frac{dr}r+Cg_2\le CT^{\delta'}g_2$. Also $g_2\le2ac_0t_2\le C\frac{c_0t_2}T$. If $R=1$, (5.8) gives $cT^{-\delta'}\le g_2\le C\frac{t_2}T\le CT^{-\varepsilon_1}$, which is false for large $T$. So $R=wT^{\delta'}$, and (5.8) gives
$$g_2\,w^{1-\beta'}\ge cT^{-2\delta'},\qquad w=\frac{t_2^2}{c_0T}.$$
Let $\vartheta=\frac{t_2}{c_0T}<T^{-\varepsilon_1}$, so $w=\vartheta t_2$. First, $cT^{-2\delta'}\le C\frac{c_0t_2}Tw^{1-\beta'}=C\frac{t_2^2}{\vartheta T^2}(\vartheta t_2)^{1-\beta'}$, that is $t_2^{3-\beta'}\ge c\,\vartheta^{\beta'}T^{2-2\delta'}$. Second,
$$M=g_2t_2^4\ge cT^{-2\delta'}(\vartheta t_2)^{-(1-\beta')}t_2^4=cT^{-2\delta'}\vartheta^{-(1-\beta')}t_2^{3+\beta'}\ge cT^{-C\delta'}\,\vartheta^{-(1-\beta')+\beta'\frac{3+\beta'}{3-\beta'}}\,T^{2\frac{3+\beta'}{3-\beta'}} .$$
The exponent of $\vartheta<1$ is $\frac{-3+7\beta'}{3-\beta'}<0$, since $\beta'\le\frac14$. So $M\ge cT^{g_2^*-C\delta'}$.

For small $\varepsilon_1$ and $\delta'$ all cases contradict $M\le T^g$, $g<g_2^*$. $\square$

*Remarks.* (i) For $c_0\sim1$ Case C gives the exponent $\frac{7-3\beta'}{3-2\beta'}$, which is $g_*(d,4)$ of Section 3; the worst case is $c_0\approx\frac{t_2}T$, where the two regimes meet and $w\approx t_2$. (ii) For $\beta'=0$ all this gives only the exponent $2=\frac s2$. So for $s=4$ the small gain S3 is indispensable, and it must be used with the effective far field: with $G$ instead of $\mathsf G$ the case $c_0\to0$ would lose a power of $T$.

# 6. Remarks

1. *Main ideas.* (a) The cubic identity of Theorem 4 has positive multipliers in every dimension when its smaller exponent is $\le3$; so for $3<s<5$ it is used for the pair $(s-\kappa,s)$ with $s-\kappa\le3$, i.e. with the test field $R^{s-\kappa}\mu$. The coercive quantity $\iint\theta^2r^{+\kappa}\frac{dr}rd\mu$ is finite a priori, so no induction on scales is needed (Proposition 1.1), and the local energy bound (Corollary 1.2) follows. (b) The one-centre form with the critical exponent $\kappa=s-1$ controls $\int(r\theta(p,r))^2\frac{dr}r$ (Lemma 2.1, Proposition 2.2), and an ODE argument turns this into the gain $\beta$ (Theorem S3). (c) S3 replaces the bounds that needed regularity of order $>0$; the regularity needed for the Liouville theorem is recovered only for the blow-up limits, which live on $\mathbb R^4$, where (P) holds (Proposition 3.2, Theorem 4.1). (d) For $s=4$: the effective size of the far field on the support, two regimes, and the Liouville theorem for the critical case $s=k$.

2. *Ranges.* S3: $3<s<5$, $s<d-1$. S1: $3<s<4$, $s<d-1$, all $g<\frac{2s-1}3+\frac{\beta(s+1)}{3(3-2\beta)}$, so the exponent $\frac{2s-1}3$ itself is included. S2: all $\varepsilon<\frac{4\beta'}{3-\beta'}$. $\beta(d,s)$ and $\beta'(d)$ are positive but not computed (compactness in Lemma 5.3 of the text).

3. *Open here (not asked).* Growth for $4<s<5$ with large $d$: Sections 1, 2, 3.1, 3.2 hold with $k=5$, but in Proposition 3.2 one would have to pass from the order $-\kappa_1\le-(s-3)$ to $0$ through $\sigma=4=k-1$, where hyperplanes of $\mathbb R^5$ are in the kernel of the square functions; we have not done this. For $s=4$ we do not know whether $2+\varepsilon$ can be replaced by $\frac73$; the obstruction is a far field with $p_1=\dots=p_5=\frac15$.

4. *Points on which the validity depends most.* (i) Step 1 of Proposition 1.1: Proposition 5.4 of the text is used for the pair $(s-\kappa,\kappa)$ with one fixed $\kappa$; $\theta_\nu\le1$ enters there only through $W<\infty$. (ii) Lemma 2.1: positivity of $\hat k_n$ up to $\lambda=2$ and the extra positive term $k_0$. (iii) Theorem S3 (a): the region where $G>2\theta$. (iv) Lemma 4.2 for $\kappa\to0$ and (IV.3): the decay exponent exceeds $\kappa$ by $\frac1{10}$, uniformly; without this the order $0$ cannot be crossed. (v) The external term at $\kappa=1$ (after (IV.8)). (vi) (5.2) and the new term in (5.5), which has no factor $\frac\varrho R$; $\kappa>0$ is essential. (vii) In Proposition 5.4 only lower bounds of the eigenvalues on $E_4^\perp$ are used.

5. *Used from the texts.* constructor_A.md: Theorem 4 with 3.1–3.5, Section 5, 4.1–4.3 with (4.4), (4.5). Paper on all dimensions: Section 3 (Lemma 3.1, formula for $r_n$, reduction to $\rho=0$). Report G: Part B (Lemmas B1–B6, B7), (C.1), (C.3), (C.5), Propositions C1 (proof), C4, C5 (proofs). Standard facts: Calderón–Zygmund operators and truncations, Hardy's inequality, Schur's test, Sobolev's inequality, bounds for the Poisson kernel. When (1.1), (3.3) are applied to measures that are not nice, one may first replace $\nu$ by $\nu*\varphi_\delta$ and let $\delta\to0$ for fixed $\varepsilon$.

6. *Numerical checks (no part of the proofs), folder code_n055_H2_blind.* chk_onecentre.py: $\hat k_n\ge0$, $n\ge1$, and $k_0>0$ in Lemma 2.1 for $1<s\le5$. chk_sk.py: Lemma 4.2 for $k=s=2,3$ and $\kappa=0.05,\dots,0.99$, sums of Gaussian functions: $\mathcal J_\kappa(f)\ge\pi\tau k_0(-i\tau)\iint\frac{(f(x)-f(y))^2(f(x)+f(y))}{|x-y|^{k+\kappa}}$ in all cases, the quotient tends to $1$ for $\kappa\to1$ ($1.008$ at $\kappa=0.99$) and grows like $\frac1\kappa$ for $\kappa\to0$, as the identity predicts.

7. *Not checked.* Literature and novelty; explicit values of $\beta,\beta'$; the texts named in 5 were used as given (their proofs were re-read only where they are modified here).
