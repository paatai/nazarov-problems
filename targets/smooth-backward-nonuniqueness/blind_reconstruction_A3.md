Curated by Paata Ivanisvili

# Blind reconstruction A3 (level 1): third part of smooth backward non-uniqueness

Read: `blind_statements_A3.md`, `blind_statements_A.md`, `blind_statements_A2.md`, `blind_reconstruction_A.md`, `targets/ROLES.md`, the common rules. No other file of the project was opened. All times PT.

| Item | Verdict | Where |
|---|---|---|
| (a) Theorem 14, with $u(t,x)\ne0$ for all $x$ and $t<t_*$ | **VALID**, own complete proof for every class that is not quasi-analytic | Section 1 |
| (b) Corollary 15 | **VALID** | Section 2 |
| (c) Addition 16 | **VALID** | Section 4 |
| (d) Addition 17 | **VALID** | Section 5 |
| (e) Examples 18 | **VALID**; the last operator in (e1) needs Theorem 6(b), Theorem 6(a) does not cover it | Section 6 |

No statement needs a correction. Items (b), (c), (d) are derived from (a) alone; Theorems 1–3 and 5 are not used. Item (e) uses Theorems 6 and 7 as given.

## 0. Idea of (a)
Let $y(x)=\kappa\cos x+ix$. Then $y'=i/b$, so for every solution of $v_\tau=v_{yy}$, holomorphic in $y$, both $v(t_*-t,y(x))$ and $v(t_*-t,i\pi-y(x))$ solve $w_t=(b\partial_x)^2w$. We take
$$v(\tau,y)=\int e^{\zeta^2\tau+\zeta y-\Omega(\zeta)}d\zeta\quad\text{over a vertical line in }\operatorname{Re}\zeta>0,\qquad \Omega'(\zeta)=2\zeta\sum_{l\ge1}\frac{\nu_l}{l+\zeta},\quad \nu_l=\frac{lM_{l-1}}{M_l}.$$
This is an exact solution that dies at $\tau=0$ faster than every power. The saddle point is a large, almost real frequency $N$ with $\tau\approx\sum\nu_l/(l+N)$; the series converges exactly when the class is not quasi-analytic. Since $|e^{Ny(x)}|=e^{\kappa N\cos x}$, the first solution dominates where $\cos x>0$ and the second one where $\cos x<0$; they are equal at $\cos x=0$. We glue them near the two points $\cos x=0$. The cut-off errors are $e^{-cN}$ relative to the dominant solution, and this is the size allowed by $M$.

## 1. Claim (a)

$C,c>0$ denote constants that may change; what they depend on is said. $\log$, $\arg$ are principal in $\operatorname{Re}>0$.

### 1.1 The weight sequence
Let $\nu_l=lM_{l-1}/M_l$, $l\ge1$. That $M_l/l!$ is log-convex means that $\nu_l$ is non-increasing. Since $M_0=1$, $M_l=l!\prod_{j\le l}\nu_j^{-1}$, and $\sum\nu_l/l=\sum M_{l-1}/M_l<\infty$. *We may assume*
$$\nu_l\ge(\log(l+2))^{-2}\qquad(l\ge1).\tag{1.1}$$
Otherwise replace $\nu_l$ by $\max(\nu_l,(\log(l+2))^{-2})$. This is again non-increasing with $\sum\nu_l/l<\infty$, and the new weight sequence is $\le M$, so bounds for it imply those for $M$. Log-convexity and $M_0=1$ give
$$\tbinom mj M_jM_{m-j}\le M_m.\tag{1.2}$$
Let $\bar\nu_n=\frac1n\sum_{l\le n}\nu_l$.

**Lemma 1.1.** For every $c>0$ there is $C$ with $m!\,\bar\nu_n^{-m}e^{-cn}\le C^mM_m$ for all integers $n\ge1$, $m\ge0$.
*Proof.* If $m\ge n$: $\bar\nu_n^n\ge\prod_{l\le n}\nu_l$ (AM–GM) and $\bar\nu_n\ge\nu_n\ge\nu_l$ for $l>n$, so $\bar\nu_n^m\ge\prod_{l\le m}\nu_l=m!/M_m$. If $1\le m<n$: $n\bar\nu_n\ge m\bar\nu_m$, so $\bar\nu_n^m\ge(\frac mn)^m\bar\nu_m^m\ge(\frac mn)^m\frac{m!}{M_m}$, and $(\frac nm)^me^{-cn}\le(ce)^{-m}$. ∎

### 1.2 The phase
For $\zeta\in\mathbb C\setminus(-\infty,0]$ and $N>0$ let
$$T(\zeta)=\sum_l\frac{\nu_l}{l+\zeta},\qquad \Omega(\zeta)=2\sum_l\nu_l\bigl[\zeta-l\log(1+\tfrac\zeta l)\bigr],\qquad G(N)=-NT'(N)=N\sum_l\frac{\nu_l}{(l+N)^2}.$$
The series converge locally uniformly because $\sum\nu_l/l<\infty$, and $\Omega'(\zeta)=2\sum\nu_l\frac{\zeta}{l+\zeta}=2\zeta T(\zeta)$. $T$ maps $(0,\infty)$ decreasingly onto $(0,\sum\nu_l/l)$. For $a>0$, $\eta\in\mathbb R$
$$-\operatorname{Re}[\Omega(a+i\eta)-\Omega(a)]=\sum_l\nu_l\,l\log\Bigl(1+\frac{\eta^2}{(l+a)^2}\Bigr)\le\eta^2\sum_l\frac{\nu_l\,l}{(l+a)^2}.\tag{1.3}$$
As $l+N\le2N$ for $l\le N$, and by (1.1), for $N\ge1$
$$G(N)\ge\frac1{4N}\sum_{l\le N}\nu_l\ge\tfrac18\bar\nu_{\lfloor N\rfloor}\ge\frac1{8\log^2(N+2)};\qquad\text{so } NG(N)\to\infty,\ N^2G(N)\to\infty.\tag{1.4}$$
Finally $N^2T(N)-\Omega(N)=\int_0^N\zeta^2T'(\zeta)d\zeta=-\int_0^N\zeta G(\zeta)d\zeta$, so by (1.4)
$$N^2T(N)-\Omega(N)\le-\frac{N^2}{32\log^2(N+2)}\qquad(N\ge2).\tag{1.5}$$

### 1.3 The exact solution
For $\operatorname{Re}\tau>0$, $y\in\mathbb C$, $a>0$ let $\Phi(\zeta)=\zeta^2\tau+\zeta y-\Omega(\zeta)$ and
$$v(\tau,y)=\int_{\mathbb R}e^{\Phi(a+i\eta)}d\eta .$$
For every $\delta'>0$ the middle sum in (1.3) is at most $\delta'\eta^2+C_{\delta'}$, uniformly for $a$ in compact subsets of $(0,\infty)$ (the tail $\sum_{l>l_0}$ is $\le\eta^2\sum_{l>l_0}\nu_l/l$, finitely many terms are $O(1+\log(1+\eta^2))$). And $\operatorname{Re}(\tau(a+i\eta)^2)=\operatorname{Re}\tau\,(a^2-\eta^2)-2a\eta\operatorname{Im}\tau$. So the integral converges like a Gaussian integral, locally uniformly. By Cauchy's theorem $v$ does not depend on $a$; it is holomorphic on $\{\operatorname{Re}\tau>0\}\times\mathbb C$, one may differentiate under the integral, and
$$v_\tau=v_{yy}.$$
Let $y(x)=\kappa\cos x+ix$. Then $y'(x)=i(1+i\kappa\sin x)=i/b(x)$. So $b\partial_x$ acts on $x\mapsto v(\tau,y(x))$ as $i\partial_y$, and on $x\mapsto v(\tau,i\pi-y(x))$ as $-i\partial_y$. Hence for $w(t,x)=v(t_*-t,y(x))$ and for $w(t,x)=v(t_*-t,i\pi-y(x))$
$$(b\partial_x)^2w=-v_{yy}=-v_\tau=w_t .\tag{1.6}$$

### 1.4 The saddle point
**Lemma 1.2.** For every $\delta\in(0,\frac18]$ there is $N_0=N_0(\delta,\nu)$ such that for all real $N\ge N_0$, all $\tau\in\mathbb C$ with $|\tau-T(N)|\le\frac\delta{16}G(N)$ and all $|y|\le6$:
$$v(\tau,y)\ne0,\qquad\Bigl|\frac{v_y}{v}(\tau,y)-N\Bigr|\le\delta N .$$
(Note $G(N)\le T(N)$, so these discs lie in $\operatorname{Re}\tau>0$.)

*Proof.* Write $G=G(N)$. By (1.4) take $N_0$ with $NG\ge64/\delta$ and $N\sqrt G\ge\max(50,7/\delta)$ for $N\ge N_0$.

*Saddle.* In the disc $|\zeta-N|\le\frac N{16}$ we have $\frac{15}{16}(l+N)\le|l+\zeta|\le\frac{17}{16}(l+N)$, so $|T''(\zeta)|\le2(\frac{16}{15})^3\sum\frac{\nu_l}{(l+N)^3}\le\frac{5G}{2N^2}$. On the circle $|\zeta-N|=\frac{\delta N}2$ we have $|T'(N)(\zeta-N)|=\frac{\delta G}2$, while
$$|T(\zeta)-T(N)-T'(N)(\zeta-N)|\le\tfrac{5G}{4N^2}\tfrac{\delta^2N^2}4\le\tfrac{\delta G}{24},\quad\Bigl|\frac y{2\zeta}\Bigr|\le\frac4N\le\tfrac{\delta G}{16},\quad|T(N)-\tau|\le\tfrac{\delta G}{16}.$$
By Rouché's theorem $T(\zeta)-\frac y{2\zeta}-\tau$ has a zero $\zeta_*$ with $|\zeta_*-N|\le\frac{\delta N}2$. Thus $2\zeta_*\tau+y=2\zeta_*T(\zeta_*)=\Omega'(\zeta_*)$, i.e. $\Phi'(\zeta_*)=0$.

*The vertical line through $\zeta_*$.* Let $a=\operatorname{Re}\zeta_*\ge\frac{15}{16}N$, $\zeta=\zeta_*+i\eta$, $w_l=\frac{i\eta}{l+\zeta_*}$. Because $\Phi'(\zeta_*)=0$,
$$\Phi(\zeta_*+i\eta)-\Phi(\zeta_*)=-\tau\eta^2+2\sum_l\nu_l\,l\,[\log(1+w_l)-w_l].\tag{1.7}$$
From $|1+w|^2=1+2\operatorname{Re}w+|w|^2\le e^{2\operatorname{Re}w+|w|^2}$ we get $\log|1+w|-\operatorname{Re}w\le\frac12|w|^2$. So the real part of (1.7) is at most $-g\eta^2$ with $g=\operatorname{Re}\tau-\sum\frac{\nu_l\,l}{|l+\zeta_*|^2}$. Since $\tau=T(\zeta_*)-\frac y{2\zeta_*}$ and $\operatorname{Re}T(\zeta_*)=\sum\frac{\nu_l(l+a)}{|l+\zeta_*|^2}$,
$$g=a\sum_l\frac{\nu_l}{|l+\zeta_*|^2}-\operatorname{Re}\frac y{2\zeta_*}\ge\tfrac{15}{16}\bigl(\tfrac{16}{17}\bigr)^2G-\tfrac\delta{16}G\ge\tfrac12G .$$
Therefore
$$\operatorname{Re}[\Phi(\zeta_*+i\eta)-\Phi(\zeta_*)]\le-\tfrac12G\eta^2\qquad(\eta\in\mathbb R).\tag{1.8}$$
Let $\tilde G=\tau-\sum\frac{\nu_l\,l}{(l+\zeta_*)^2}=\zeta_*\sum\frac{\nu_l}{(l+\zeta_*)^2}-\frac y{2\zeta_*}$, so $|\tilde G|\le2G$. By (1.7), $\Phi(\zeta_*+i\eta)-\Phi(\zeta_*)=-\tilde G\eta^2+R(\eta)$ with $R=2\sum\nu_ll[\log(1+w_l)-w_l+\frac12w_l^2]=O(\eta^3)$; so (1.8) gives $\operatorname{Re}\tilde G\ge\frac12G$. For $|\eta|\le\frac N4$ we have $|w_l|\le\frac4{15}$, hence $|\log(1+w_l)-w_l+\frac12w_l^2|\le|w_l|^3$ and $|R(\eta)|\le2(\frac{16}{15})^3|\eta|^3\sum\frac{\nu_l\,l}{(l+N)^3}\le\frac{3G}N|\eta|^3$.

*The integral.* Let $J=\int_{\mathbb R}e^{\Phi(\zeta_*+i\eta)-\Phi(\zeta_*)}d\eta$ and $J_0=\int_{\mathbb R}e^{-\tilde G\eta^2}d\eta=\sqrt{\pi/\tilde G}$, $|J_0|\ge\sqrt{\pi/(2G)}$. As $|e^{A+R}-e^A|\le|R|\max(|e^A|,|e^{A+R}|)$,
$$|J-J_0|\le\int_{|\eta|\le N/4}\frac{3G}N|\eta|^3e^{-G\eta^2/2}d\eta+2\int_{|\eta|>N/4}e^{-G\eta^2/2}d\eta\le\frac{12}{NG}+\frac{16}{NG}=\frac{28}{NG}.$$
Since $\frac{28}{NG}\le\frac{23}{N\sqrt G}|J_0|\le\frac12|J_0|$, we have $|J|\ge\frac12|J_0|>0$, and $v(\tau,y)=e^{\Phi(\zeta_*)}J\ne0$. Moreover $v_y/v=\zeta_*+iJ^{-1}\int\eta e^{\Phi(\zeta_*+i\eta)-\Phi(\zeta_*)}d\eta$, where the last integral is at most $\int|\eta|e^{-G\eta^2/2}d\eta=\frac2G$. So $|v_y/v-\zeta_*|\le\frac2G\cdot2\sqrt{\frac{2G}\pi}\le\frac{3.5}{\sqrt G}\le\frac{\delta N}2$. ∎

**Lemma 1.3 (flatness).** For all $j,m\ge0$, $\sup_{|y|\le6}|\partial_\tau^m\partial_y^jv(\tau,y)|\to0$ as $\tau\downarrow0$ along the reals.
*Proof.* $\partial_\tau^m=\partial_y^{2m}$, so let $m=0$. Let $\tau=T(N)$ and take $a=N$. By (1.3), $\operatorname{Re}\Phi(N+i\eta)\le N^2T(N)-\Omega(N)+6N+6|\eta|-\eta^2\bigl(T(N)-\sum\frac{\nu_l\,l}{(l+N)^2}\bigr)$, and the last bracket is $G(N)$. So $|\partial_y^jv|\le e^{N^2T(N)-\Omega(N)+6N}\int(N+|\eta|)^je^{6|\eta|-G(N)\eta^2}d\eta$. By (1.4) the integral is at most $C_jN^je^{C\log^2(N+2)}$, and (1.5) gives the claim. ∎

### 1.5 Gluing
Let $\delta=\kappa/8$ and let $N_0$ be as in Lemma 1.2, enlarged so that $e^{-\kappa N_0/4}\le\frac12$. For $N\ge N_0$ let $D_N=\{|\tau-T(N)|<\frac\delta{16}G(N)\}$. Let $\chi\in C_c^\infty(\mathbb R)$, $0\le\chi\le1$, $\chi=1$ for $|x|\le\frac\pi2+\frac14$, $\chi=0$ for $|x|\ge\frac\pi2+\frac12$. For $\tau\in\bigcup D_N$ let
$$U=w_2+w_3,\quad w_2(\tau,x)=\chi(x)\,v(\tau,y(x))\ (|x|\le\pi),\quad w_3(\tau,x)=\chi(x-\pi)\,v(\tau,i\pi-y(x))\ (|x-\pi|\le\pi),$$
both extended $2\pi$-periodically. On the supports the second argument of $v$ has modulus $<4$; note $i\pi-y(\pi+x')=\overline{y(x')}$. Let $J_\pm=\{x=\pm\frac\pi2+\xi:|\xi|\le\frac12\}$. *Outside $J_+\cup J_-$ exactly one of the two terms is present, and its cut-off is $1$.* On $J_\pm$ (for $J_-$ use $x+2\pi$ in $w_3$)
$$y(x)=c+s,\qquad\text{argument of $v$ in }w_3=c-s,\qquad c=\pm\tfrac{i\pi}2,\quad s=\mp\kappa\sin\xi+i\xi .$$
Let $E=v(\tau,c+s)/v(\tau,c-s)=e^\Theta$ with $\Theta=\int_{-1}^1s\,\frac{v_y}v(\tau,c+\vartheta s)d\vartheta$. For $\tau\in D_N$, Lemma 1.2 gives $\Theta=2sN(1+e)$, $|e|\le\frac\kappa8$. As $|s|\le\sqrt2|\xi|$ and $|\operatorname{Re}s|=\kappa|\sin\xi|\ge0.95\,\kappa|\xi|$, we get $|\operatorname{Re}\Theta-2N\operatorname{Re}s|\le0.36\,\kappa N|\xi|$, hence
$$\operatorname{Re}\Theta\ \text{has the sign of}\ \mp\xi,\qquad|\operatorname{Re}\Theta|\ge\kappa N|\xi|\qquad(\tau\in D_N,\ |\xi|\le\tfrac12).\tag{1.9}$$
So on $J_\pm$ the term $w_2$ dominates for $\mp\xi>0$ and $w_3$ for $\pm\xi>0$. For $|\xi|\le\frac14$ both cut-offs are $1$. For $\frac14\le|\xi|\le\frac12$ the cut-off of the dominating term is $1$; the other one, call it $\varrho(x)$, goes from $1$ to $0$.

**No zeros.** Let $\tau\in(0,T(N_0)]$. Outside $J_\pm$, $U\ne0$ by Lemma 1.2. For $|\xi|\le\frac14$, $U=v(\tau,c-s)(1+E)$; if $\xi\ne0$ then $|E|\ne1$ by (1.9), and if $\xi=0$ then $E=1$; so $U\ne0$. For $\frac14\le|\xi|\le\frac12$, $U=w(1+\varrho E_1)$ with the dominating solution $w\ne0$ and $E_1=E^{\pm1}$, $|E_1|\le e^{-\kappa N/4}\le\frac12$; so $U\ne0$.

**The potential.** Put $t=t_*-\tau$. By (1.6), $U_t=(b\partial_x)^2U$ wherever the cut-offs are locally constant. In the zones $Z=\{\frac14\le|\xi|\le\frac12\}$, $U=w+\varrho\tilde w$ with two solutions $w,\tilde w$ of (1.6), so $U_t-(b\partial_x)^2U=-2(b\varrho')(b\partial_x\tilde w)-((b\partial_x)^2\varrho)\tilde w$. As $b\partial_x\tilde w=\pm i\,v_y$, we have $U_t=(b\partial_x)^2U+q_0U$ with
$$q_0=-\frac{\bigl[\pm2i\,b\varrho'\,\frac{v_y}v+(b\partial_x)^2\varrho\bigr]E_1}{1+\varrho E_1}\ \text{ in }Z,\qquad q_0=0\ \text{ elsewhere},\tag{1.10}$$
where $\frac{v_y}v$ is taken at the argument of the dominated term. $q_0$ is smooth in $x$, and by Lemma 1.2 and (1.9) it is holomorphic in $\tau\in D_N$. By Lemma 1.2 and Cauchy's estimates $|\partial_y^j(v_y/v)|\le C_jN$ for $|y|\le4$; so $|\partial_x^n\Theta|\le C_nN$, and for all $n$
$$|\partial_x^nq_0(\tau,x)|\le C_nN^{n+1}e^{-\kappa N/4}\le C_n'e^{-\kappa N/8}\qquad(\tau\in D_N,\ N\ge N_0).\tag{1.11}$$
Cauchy's estimates in $D_N$, then (1.4) and Lemma 1.1 with $c=\kappa/8$, give for $\tau=T(N)$, $N\ge N_0$, all $m,n$ and $x$
$$|\partial_\tau^m\partial_x^nq_0|\le C_n'\,m!\Bigl(\frac{16}{\delta G(N)}\Bigr)^me^{-\kappa N/8}\le C_n'\,m!\Bigl(\frac{C}{\bar\nu_{\lfloor N\rfloor}}\Bigr)^me^{-\kappa\lfloor N\rfloor/8}\le C_n'C^mM_m .\tag{1.12}$$
For fixed $m,n$ the first bound is $\le C_{m,n}\log^{2m}(N+2)\,e^{-\kappa N/8}\to0$ as $N\to\infty$, i.e. as $\tau\downarrow0$.

### 1.6 End of the proof
*A cut-off in time.* There is $\theta\in C^\infty(\mathbb R)$, $\theta=0$ on $(-\infty,-\frac12]$, $\theta=1$ on $[0,\infty)$, $|\theta^{(m)}|\le C^{m+1}M_m$: apply Hörmander, *The Analysis of Linear Partial Differential Operators I*, Theorem 1.3.5, to $a_j=cM_j/M_{j+1}=c\nu_{j+1}/(j+1)$, which is non-increasing, with $\sum a_j=\frac12$; it gives $0\le h\in C_c^\infty([0,\frac12])$, $\int h=1$, $|h^{(k)}|\le2^k/(a_0\cdots a_k)=2^kc^{-k-1}M_{k+1}$. Take $\theta(t)=\int_{-\infty}^{t+1/2}h$.

Let $N_1\ge N_0$, $t_*=\frac12T(N_1)$, and
$$q(t,x)=\theta(t/t_*)\,q_0(t_*-t,x)\ (t<t_*,\ \text{and }0\text{ if }t\le-t_*),\quad q=0\ (t\ge t_*);\qquad u(t,x)=U(t_*-t,x)\ (0\le t<t_*),\quad u=0\ (t\ge t_*).$$
For $-t_*<t<t_*$ we have $0<t_*-t<T(N_1)$, so everything is defined. By (1.12) and the remark after it, $q\in C^\infty(\mathbb R\times\mathbb T)$, and $q=0$ for $|t|\ge t_*$. By Leibniz, (1.2) and (1.12), $|\partial_t^m\partial_x^nq|\le C_n^{m+1}M_m$ for all $m,n$ (here $C_n$ may depend on $t_*$). By Lemma 1.3 and $\partial_t=-\partial_\tau$, all derivatives of $U(t_*-t,\cdot)$ tend to $0$ uniformly as $t\uparrow t_*$, so $u\in C^\infty([0,\infty)\times\mathbb T)$. For $0\le t<t_*$ we have $\theta=1$, so $u_t=(b\partial_x)^2u+qu$ and $u(t,x)\ne0$ for all $x$. For $t\ge t_*$ both sides are $0$.
*Smallness.* For $m+n\le m_0$, $|\partial_t^m\partial_x^nq|\le C_{m_0}\sup_{N\ge N_1}t_*^{-m_0}\log^{2m_0}(N+2)\,e^{-\kappa N/8}$ (if $t_*\le1$), and $t_*\ge\frac12G(N_1)\ge\frac1{16}\log^{-2}(N_1+2)$. So the bound tends to $0$ as $N_1\to\infty$; choose $N_1$ so large that it is $\le\varepsilon$. **Claim (a) is proved.** ∎

**Remark 1.4.** $t_*$ can be taken as small as we like (choose $N_1$ large); this is used in Section 5. The hypothesis $\sum M_{l-1}/M_l<\infty$ enters exactly through the convergence of $T$ and the existence of $\theta$.

## 2. Claim (b)
Write $\sigma=\sin x$. Then $b=\frac1{1+i\kappa\sigma}$, $|b|\le1$, $|b-1|=\frac{\kappa|\sigma|}{|1+i\kappa\sigma|}\le\kappa$, $|b^2-1|\le|b-1|(|b|+1)\le2\kappa$, $b'=-i\kappa\cos x\,b^2$, $|bb'|\le\kappa$, and
$$\operatorname{Re}b^2=\frac{1-\kappa^2\sigma^2}{(1+\kappa^2\sigma^2)^2}\ge\frac{1-\kappa^2}{(1+\kappa^2)^2}=:2\alpha_0>0 .$$
*Class.* For $l\ge1$, $\partial_t^la(t;v,\psi)=-\int\partial_t^lq\,v\bar\psi$, so its norm is $\le\sup_x|\partial_t^lq|\le C_0^{l+1}M_l$; the difference quotients converge in norm because $q$ and its $t$-derivatives are uniformly continuous on compact sets. For $l=0$ the norm is bounded and $M_0=1$.
*Coercivity.* $\operatorname{Re}a(t;v,v)\ge2\alpha_0\|v_x\|^2-\kappa\|v_x\|\|v\|-\sup|q|\,\|v\|^2\ge\alpha_0\|v_x\|^2-\lambda_0\|v\|^2$ with $\lambda_0=\frac{\kappa^2}{4\alpha_0}+\sup|q|$. So $\lambda=\lambda_0+\alpha_0$, $\alpha=\alpha_0$ work.
*Equation.* For $v\in H^2(\mathbb T)$, $-\int(b\partial_x)^2v\,\bar\psi=-\int b(bv_x)_x\bar\psi=\int bv_x(b\bar\psi)_x=\int(b^2v_x\bar\psi_x+bb'v_x\bar\psi)$. So $u_t=(b\partial_x)^2u+qu$ gives $(u'(t),\psi)_H+a(t;u(t),\psi)=0$ for all $\psi\in V$ and all $t\in[0,T]$. $u\in C^\infty([0,T]\times\mathbb T)$ gives the regularity, $u(T)=0$, and $u(0)\ne0$.
*Distance to the symmetric form.* With $\langle v,\psi\rangle_V=(v,\psi)_H+(v_x,\psi_x)_H$,
$$|a(t;v,\psi)+(v,\psi)_H-\langle v,\psi\rangle_V|=\Bigl|\int(b^2-1)v_x\bar\psi_x+bb'v_x\bar\psi-qv\bar\psi\Bigr|\le(2\kappa+\kappa+\sup|q|)\|v\|_V\|\psi\|_V .\qquad∎$$

## 3. The operator form of (a)
Let $H_0=L^2(\mathbb T;\mathbb C)$ as a real Hilbert space with $\operatorname{Re}(\cdot,\cdot)_H$; $H_0\cong\ell^2$. Let $A_0=(1-\partial_x^2)^{-1}$: compact, injective, positive, self-adjoint.

**Proposition 3.1.** Let $M$ be as in the claims, $\gamma_1\in(0,1]$, $m_0\in\mathbb N$, $\varepsilon>0$. There are $t_*\in(0,1]$, $P\in C^\infty(\mathbb R;L(H_0))$, constant on $(-\infty,-t_*]$ and on $[t_*,\infty)$, and $e\in C^\infty([0,\infty);H_0)$ with
$$\|P(t)\|\le\gamma_1,\qquad\|P^{(l)}(t)\|\le C^{l+1}M_l\ (l\ge0),\qquad\|P^{(l)}(t)\|\le\varepsilon\ (1\le l\le m_0),$$
$$(A_0e)'=-(I-P(t))e\ \text{ on }[0,\infty),\qquad e(t)\ne0\ (0\le t<t_*),\qquad e(t)=0\ (t\ge t_*).$$
*Proof.* Apply (a) (with $t_*\le1$, Remark 1.4) with $\kappa=\gamma_1/6$ and $\min(\varepsilon,\gamma_1/2)$. Let $w=e^{-t}u$, so $w_t=(b\partial_x)^2w-w+qw$, and define $P(t)$ by
$$((I-P(t))f,g)_H=a(t;A_0^{1/2}f,A_0^{1/2}g)+(A_0^{1/2}f,A_0^{1/2}g)_H\qquad(f,g\in H_0).$$
$A_0^{1/2}$ is an isometry of $H_0$ onto $V$, i.e. $\langle A_0^{1/2}f,A_0^{1/2}g\rangle_V=(f,g)_H$. So the last inequality of Section 2 says $\|P(t)\|\le3\kappa+\sup|q|\le\gamma_1$. For $l\ge1$, $P^{(l)}(t)=A_0^{1/2}\,\partial_t^lq(t,\cdot)\,A_0^{1/2}$ (multiplication by $\partial_t^lq$), and $\|A_0^{1/2}\|\le1$; this gives the other bounds. $P$ is constant where $q=0$. Let $e=A_0^{-1/2}w=(1-\partial_x^2)^{1/2}w$. As $u\in C^\infty([0,\infty)\times\mathbb T)$ vanishes for $t\ge t_*$, $e\in C^\infty([0,\infty);H_0)$ is bounded with all derivatives, and $((A_0e)',g)=(w',A_0^{1/2}g)=-a(t;w,A_0^{1/2}g)-(w,A_0^{1/2}g)=-((I-P(t))e,g)$. ∎

(This is again Theorem 1 and the linear part of Theorem 5, now with the explicit compact operator $A_0$.)

Let $\phi\in C^\infty(\mathbb R)$, $0\le\phi\le1$, $\phi=1$ on $(-\infty,1]$, $\phi=0$ on $[4,\infty)$, $|\phi^{(m)}|\le C^{m+1}M_m$ (Section 1.6), and $\Phi_R(\xi)=\phi(\|\xi\|^2/R^2)\xi$ on $H_0$, $R>0$. Then $\Phi_R(\xi)=\xi$ for $\|\xi\|\le R$, $\Phi_R=0$ for $\|\xi\|\ge2R$, $\|\Phi_R\|\le2R$, $\Phi_R(\xi)=R\,\Phi_1(\xi/R)$, and $K:=\sup\|D\Phi_R\|<\infty$ does not depend on $R$.

**Lemma 3.2.** (i) $\|D^l\Phi_R(\xi)\|\le C_R^{l+1}M_l$ for $l\ge1$. (ii) If $F\in C^\infty(\mathbb R;L(H_0))$ satisfies $\|F^{(l)}\|\le C^{l+1}M_l$ and $I\subset(0,\infty)$ is a compact interval, then $\Pi(\eta)=F(-\log\eta)$ satisfies $\|\Pi^{(l)}(\eta)\|\le C_I^{l+1}M_l$ on $I$. (iii) Such bounds are preserved by products.
*Proof.* Let $\mu_l=M_l/l!$. It is log-convex and $\mu_0=1$; so $\mu_i\mu_j\le\mu_{i+j}$ and $\mu_j\le\mu_n^{j/n}$ for $j\le n$, whence $\mu_j\le C^n\mu_n$ ($C=\max(1,\mu_1^{-1})$, as $\mu_n\ge\mu_1^n$). By polarization $\|D^lF(x)\|\le e^l\,l!\sup_{\|h\|\le1}\|[\lambda^l]F(x+\lambda h)\|$, where $[\lambda^l]$ is the Taylor coefficient at $\lambda=0$. So we need bounds $C^{l+1}\mu_l$ for Taylor coefficients, and (iii) is clear. (i) For $\|\xi\|\le2R$, $\|h\|\le1$: $\|\xi+\lambda h\|^2/R^2=\|\xi\|^2/R^2+\beta\lambda+\beta'\lambda^2$ with $|\beta|,|\beta'|\le C_R$, so $[\lambda^l]\phi(\cdot)$ is a sum of at most $2^{l}$ terms $C_R^l|\phi^{(j)}|/j!\le C^{l+1}\mu_j$, $j\le l$. (ii) For $\eta\in I$ the function $\lambda\mapsto-\log(1+\lambda/\eta)$ is holomorphic and at most $1$ in modulus for $|\lambda|\le r_I$; by Cauchy $[\lambda^l]F(-\log(\eta+\lambda))=\sum_{j\le l}\frac{F^{(j)}(-\log\eta)}{j!}[\lambda^l](-\log(1+\tfrac\lambda\eta))^j$ is at most $\sum_{j\le l}C^{j+1}\mu_jr_I^{-l}$. ∎

## 4. Claim (c)
Let $\gamma\in(0,\frac14]$. Take Proposition 3.1 with $\gamma_1=\gamma/(2K)$ ($K\ge1$), and let $P_-$ be the value of $P$ on $(-\infty,-t_*]$. Let $\theta_1\in C^\infty(\mathbb R)$, $0\le\theta_1\le1$, $\theta_1=1$ on $(-\infty,0]$, $\theta_1=0$ on $[1,\infty)$, $|\theta_1^{(m)}|\le C^{m+1}M_m$. Put
$$\Pi(\eta)=\theta_1(-\log\eta-t_*)\,P(-\log\eta)\ (\eta>0),\qquad\Pi(\eta)=0\ (\eta\le0).$$
$\Pi=0$ for $\eta\le e^{-t_*-1}$ and $\Pi=P_-$ for $\eta\ge e^{t_*}$. So $\Pi\in C^\infty(\mathbb R;L(H_0))$, $\|\Pi\|\le\gamma_1$, and by Lemma 3.2 $\|\Pi^{(l)}\|\le C^{l+1}M_l$. On $H=H_0\oplus\mathbb R\cong\ell^2$ let
$$\mathbf A=A_0\oplus1,\qquad G(\xi,\eta)=(\Pi(\eta)\Phi_R(\xi),0),\qquad R>0\text{ with }2R\sup\|\Pi'\|\le\gamma/2 .$$
$\mathbf A$ is compact, injective, positive, self-adjoint. $\|DG(\xi,\eta)(h,k)\|\le\gamma_1K\|h\|+2R\sup\|\Pi'\||k|\le\frac\gamma2(\|h\|+|k|)\le\gamma\|(h,k)\|$. By Lemma 3.2 $\|D^lG\|\le C^{l+1}M_l$ for $l\ge1$. And $G(\xi,\eta)=0$ whenever $|\eta|\le e^{-t_*-1}$, in particular in the ball of radius $e^{-t_*-1}$ around $0$. Let $r>0$, $r\sup\|e\|\le R$, and
$$x_1(t)=(re(t),e^{-t}),\qquad x_2(t)=(0,e^{-t})\qquad(t\ge0).$$
For $0\le t\le t_*$: $\theta_1(t-t_*)=1$, so $G(x_1(t))=(P(t)re(t),0)$; for $t\ge t_*$, $e(t)=0$ and $G(x_1(t))=0$. With $(A_0e)'=-(I-P)e$ and $(e^{-t})'=-e^{-t}$ both $x_1$ and $x_2$ solve $(\mathbf Ax)'=-x+G(x)$ on $[0,\infty)$. They are bounded and $C^\infty$, agree for $t\ge t_*$, and $x_1(t)-x_2(t)=(re(t),0)\ne0$ for $0\le t<t_*$. ∎

*Why this is not a contradiction near the origin:* the solutions enter the region where $G=0$ only after the time $t_*$, when they already coincide.

## 5. Claim (d)
Let $M_l=(l!)^2$. Let $\psi\in C_c^\infty((e^{-3},e))$ with $0\le\psi\le1$, $\psi=1$ on $[e^{-1},1]$. For $F\in C^\infty(\mathbb R;L(H_0))$ and $\rho>0$ let
$$G_{F,\rho}(\xi,\eta)=\bigl(\psi(\tfrac\eta\rho)F(-\log\tfrac\eta\rho)\Phi_\rho(\xi),0\bigr)=\rho\,G_{F,1}\bigl(\tfrac\xi\rho,\tfrac\eta\rho\bigr)\quad\text{on }H=H_0\oplus\mathbb R\qquad(:=0\text{ for }\eta\le0).$$
Since $-\log h\in[-1,3]$ on $\operatorname{supp}\psi$ and all derivatives of $\Phi_1$ are bounded, there are constants $B_m$ (depending only on $m,\psi,\phi$) with
$$\sup\|D^mG_{F,\rho}\|\le B_m\,\rho^{1-m}\max_{i\le m}\sup_{\mathbb R}\|F^{(i)}\|\qquad(m\ge0,\ 0<\rho\le1).\tag{5.1}$$
Let $\rho_j=e^{-5j}$, $j\ge1$, and choose $\varepsilon_j\in(0,1]$ with $B_m\,\rho_j^{1-m}\varepsilon_j\le2^{-j-2}$ for $0\le m\le j$. Apply Proposition 3.1 with $\gamma_1=\varepsilon=\varepsilon_j$, $m_0=j$; let $P_j$, $e_j$, $t_j\in(0,1]$ be the result. So $\max_{i\le j}\sup\|P_j^{(i)}\|\le\varepsilon_j$. Put
$$\mathbf A=A_0\oplus1,\qquad G=\sum_{j\ge1}G_j,\quad G_j=G_{P_j,\rho_j}.$$
The supports of the $G_j$ lie in the disjoint slabs $\rho_je^{-3}<\eta<\rho_je$, because $\rho_{j+1}e<\rho_je^{-3}$. By (5.1), $\sup\|D^mG_j\|\le2^{-j-2}$ for $j\ge m$, and $\sup\|D^mG_j\|<\infty$ for the finitely many $j<m$. So $\sum_j\sup\|D^mG_j\|<\infty$ for every $m\ge0$. Hence $G\in C^\infty(H;H)$ with all derivatives bounded, $\sup\|DG\|=\sup_j\sup\|DG_j\|\le\frac18$ (use $m=1\le j$), and $D^mG(0)=\sum_jD^mG_j(0)=0$ for all $m\ge0$, because each $G_j$ vanishes near $\eta=0$. So (1.2) holds, and all derivatives of $G$ at $0$ vanish.

*Small solutions.* Fix $j$, let $r_j>0$ with $r_j\sup\|e_j\|\le\rho_j$, and $x_1(t)=(r_je_j(t),\rho_je^{-t})$, $x_2(t)=(0,\rho_je^{-t})$. For $0\le t\le t_j\le1$ we have $\eta/\rho_j=e^{-t}\in[e^{-1},1]$; there $\psi=1$, only $G_j$ is active, and $\Phi_{\rho_j}(r_je_j)=r_je_j$; so $G(x_1(t))=(P_j(t)r_je_j(t),0)$. For $t\ge t_j$, $e_j(t)=0$ and $G(x_1(t))=0$, whatever $G_i$ is active. Always $G(x_2(t))=0$. So $x_1,x_2$ are $C^\infty$ solutions of (1.1) on $[0,\infty)$ for the same $\mathbf A$ and $G$; they agree for $t\ge t_j$, differ for $0\le t<t_j$, and $\sup|x_i|\le2\rho_j$. Given $\varepsilon>0$ take $j$ with $2\rho_j\le\varepsilon$. ∎

(With $M$ any sequence as in the claims one gets in addition that every $G_j$ is of class $C\{M\}$; I do not claim this for the sum $G$.)

## 6. Claim (e)
Theorems 6 and 7 of `blind_statements_A2.md` are used as given.

**(e1).** Let $G$ satisfy (1.2) and take $\gamma=\frac14$, so $L=\frac{32}3$. For $A=\mathrm{diag}(\varrho^{-n})$, $N_k$ counts the $n$ with $|n\log\varrho-k\log2|\le\log L$, so $N_k\le\frac{2\log L}{\log\varrho}+1$. For $A=\mathrm{diag}(e^{-n^p})$, $p\ge1$, $N_k$ counts the $n$ with $|n^p-k\log2|\le\log L$; since $(n+1)^p-n^p\ge1$, $N_k\le2\log L+1$. In both cases $\sum_ke^{-C_\gamma N_k}=\infty$, and Theorem 6(a) gives backward uniqueness.
For $A=\bigoplus_n2^{-n}I_{\mathbb R^n}$ the intervals $(\alpha_n,\beta_n)=(2^{-n-1},2^{-n})$ do not meet $\sigma(A)$, $\alpha_n\to0$, and $\frac{\beta_n-\alpha_n}{\beta_n+\alpha_n}=\frac13>\frac14$. As $\operatorname{Lip}(G)=\sup\|DG\|\le\frac14$, Theorem 6(b) with $\gamma=\frac14$ gives backward uniqueness. (Theorem 6(a) does not help here: $N_k\ge k$, so $\sum e^{-C_\gamma N_k}<\infty$.) ∎

**(e2).** Let $q=q_\gamma>1$ and $d_k=\dim\operatorname{Ran}1_{(q^{-k-1},q^{-k}]}(A)$. For $A=\mathrm{diag}(e^{-n^p})$, $0<p<1$, $d_k$ counts the integers $n$ in $\bigl[(k\log q)^{1/p},((k+1)\log q)^{1/p}\bigr)$, so $d_k\ge\frac{(\log q)^{1/p}}p\,k^{1/p-1}-1$, because $1/p>1$; hence $d_k/\log k\to\infty$. If $\sigma(A)\supset(0,\eta)$, then for $q^{-k}<\eta$ the open interval $(q^{-k-1},q^{-k})$ lies in $\sigma(A)$; a spectral projection of finite rank would leave only finitely many points of $\sigma(A)$ there, so $d_k=\infty$. In both cases Theorem 7 gives $G$ with (1.2), $\sup\|DG\|\le\gamma$, and two bounded solutions that agree for $t\ge t_*$ and differ at every $t\in[0,t_*)$: backward uniqueness fails. ∎

The two parts are consistent for $A=\bigoplus2^{-n}I_{\mathbb R^n}$ only because $q_\gamma<2$ for $\gamma\le\frac14$: then infinitely many windows $(q_\gamma^{-k-1},q_\gamma^{-k}]$ contain no eigenvalue, and Theorem 7 does not apply. (With $q_\gamma\ge2$ Theorem 7 would contradict Theorem 6(b).)

## 7. Checks
**Numerical** (`code_blind_A3/check_parabolic.py`, output `results.txt`; evidence only). $M_l=(l!)^{3/2}$, $\kappa=0.8$, series truncated at $l=60000$ (all identities hold for every finite sequence $\nu$).
* Lemma 1.2: the maximum of $|v_y/v-N|/N$ over 240 random points of the disc and of $|y|\le6$ is $0.37$, $0.107$, $0.053$ for $N=100,300,1000$ ($\delta=0.1$); it decreases like $1/(N\sqrt G)$, as in the proof.
* The glued $u$: winding number $0$ on the circle and no zero on a grid of 4001 points, for $N=12$ and $N=100$. In the transition zones $q=(u_t-(b\partial_x)^2u)/u$ computed by finite differences agrees with formula (1.10) (at $N=12$: $-0.99873-0.05576i$, $0.02612-0.78669i$, $-0.56333+0.75808i$, differences of about $10^{-6}$ or less); in the other zones it is $0$ up to the discretisation error. At $N=100$ formula (1.10) gives $|q|\le2\cdot10^{-18}$ at the tested points, while $|u_t/u|\approx10^4$.

**Special and degenerate cases.**
* $\kappa=0$: the construction breaks down in (1.9), as it must. Then $b=1$, $q$ is a small smooth potential, the operator $\partial_x^2+q$ has self-adjoint principal part, and backward uniqueness is classical (Lions–Malgrange).
* *Zeros and winding number.* If $u(t,\cdot)$ has no zeros for $t<t_*$, its winding number is constant in time, although the local frequency $N(t)$ tends to $\infty$. Here it is $0$: the frequency is $+N$ on one half of the circle and $-N$ on the other half. A single packet $e^{in\varphi(x)}$ with growing $n$ could not do this.
* *Quasi-analytic classes.* If $\sum M_{l-1}/M_l=\infty$, the series for $T$ diverges and there is no cut-off $\theta$; this agrees with the uniqueness theorem quoted in `blind_statements_A2.md`.
* *Elementary example.* For $\Omega(\zeta)=B\zeta$ the integral is $v=\sqrt{\pi/\tau}\,e^{-(y-B)^2/4\tau}$, a heat kernel with complex argument. For $B$ large (depending on $\kappa$) the same gluing works by inspection and gives an explicit $q$ of size $e^{-c/(t_*-t)}$, which is of Gevrey order 2 in $t$. The general $\Omega$ is needed for the smaller classes.

## 8. Literature verdict
Searched on arXiv only, 00:08–00:10 PT on 22 December 2026, after Sections 1–7 were written. No text from a copy of this repository appeared. All 56 abstracts returned for "backward uniqueness" were scanned for counterexamples, complex or non-symmetric principal parts, Gevrey or quasi-analytic classes. The search was short and the arXiv query tool returned few results for compound queries, so it is not exhaustive.
* I found **no source** for a scalar parabolic equation with a time-independent analytic principal part and a $C^\infty$ (or smaller class) potential for which backward uniqueness fails, nor for claims (b)–(d).
* Positive results: Lions–Malgrange (Math. Scand. 8 (1960)) for symmetric principal part; for coefficients of low regularity see for example arXiv:1404.7405 and arXiv:1711.09567, which cite it. The example in (a) shows that symmetry of the principal part cannot be dropped even for one scalar equation on the circle.
* Close relatives are the $C^\infty$ non-uniqueness examples for Cauchy problems by Pliš (1960, 1961) and Alinhac (Ann. of Math. 117 (1983)), listed in `blind_reconstruction_A.md`, Section 11: high-frequency solutions are glued by a flat zero order term. I did not check the originals again. The question itself is Nazarov–Zumbrun, arXiv:2203.14862, Section 5.

## 9. Status
(a)–(d) are proved completely; imported facts are only: Hörmander's Theorem 1.3.5 (cut-offs in $C\{M\}$), Rouché, Cauchy estimates, polarization. (e) is proved from Theorems 6 and 7 of `blind_statements_A2.md`, which I did not reprove. No statement needs a correction. By-products: $t_*$ in (a) can be prescribed as small as one likes; Theorem 1 and the linear part of Theorem 5 follow again from (a), with the explicit compact operator $A_0=(1-\partial_x^2)^{-1}$ on $L^2(\mathbb T;\mathbb C)$.
