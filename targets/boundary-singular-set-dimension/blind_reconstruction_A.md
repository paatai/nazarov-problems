Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): dimension of the boundary singular set in $C^1$ domains

Tuesday, December 22, 2026 (Pacific time). Opened in the project: the rules for blind reconstructions and `blind_statements_A.md`, nothing else. The proofs in Sections 1–8 were on file at 01:44 PT, before any literature search (which began at 02:21 PT). Two helper readers who saw only the statements and Sections 1–8 audited them line by line (Section 12).

## 0. Result

| Claim | Verdict | Proof |
|---|---|---|
| Proposition 4 | **VALID** | Sections 3–5 |
| Theorem 2 | **VALID** | Section 6 |
| Theorem 1 (main claim) | **VALID** | Section 7 |
| Corollary 3 | **VALID** (the inclusion $\mathcal B(h)\subset\mathcal S(h)$ holds for every Lipschitz $f$) | Section 8 |

No correction of the claims is needed. One side remark of the statements file should be corrected: the examples of Kenig and Zhao do not show that $\mathcal S(h)$ can have infinite $(d-2)$-dimensional measure in $C^1$ domains (Section 11). Literature: no published proof of Theorem 1, Theorem 2 or Proposition 4 was found.

**Route.** (1) Log-convexity in star-shaped domains gives $N(w,r)\le(1+C\tau)N(w,2r)$, and zeros of $h$ at all scales force $N\ge\lambda_0$. (2) Proposition 4 for large $N$: let $n=N/(2\log 2)$. All points $w\in E$ see the same growth $|u(x)|\lesssim|x-w|^n$. If $q'$ is surrounded by points of $E'$, then on spheres of radius $\sim1/c$ about $q$ the function is exponentially smaller than $|x-q|^n$ near all horizontal directions. There we cut it off. Up to exponentially small errors we obtain a harmonic function $v=\sum_kP_k$ in a full ball which vanishes in the lower half. The numbers $b_k=\|P_k\|^2_{L^2(S)}$ satisfy $\int_Sv(t\theta)v(-t\theta)=\sum(-1)^kb_kt^{2k}$ and $\int_Sv(t\theta)^2=\sum b_kt^{2k}$. So these are the values at $t^2$ and $-t^2$ of one analytic function. It is small on the positive axis, hence, by the two constants theorem, also on the negative axis. This contradicts the growth at $q$. (3) Proposition 4 for bounded $N$: compactness. (4) A set with the property of Proposition 4 lies within $c$ of the boundary of its convex hull, so $Cc^{-(d-2)}$ balls of radius $2c$ cover it. (5) Counting: at each scale either few balls are needed or the index drops by the factor $1-\eta$. The index cannot fall below $\lambda_0$ and grows at most by $1+C\tau$ per scale, so drops are rare.

## 1. Conventions and standard facts

$C_d$ is a constant that depends only on $d$ and may change from line to line. $S=S^{d-1}$; $e_d$ is the last basis vector; $y=(y',y_d)$; $\theta=(\theta',\theta_d)$ for $\theta\in S$.

**Standing assumption $(\mathbf G_{\tau,L})$.** $D\subset\mathbb R^d$ is a domain, $p\in\partial D$, and in an orthonormal frame centred at $p$ we have $D\cap B(p,L)=\{y\in B(p,L):y_d>g(y')\}$, $g(0)=0$, $\operatorname{Lip}g\le\tau$, $0<\tau\le\frac1{100}$. Further $u\in C(\overline D)$, $u\not\equiv0$, is harmonic in $D$ and $u=0$ on $\partial D\cap B(p,L)$. Write $H=H_u$, $N(\cdot,\cdot)=N_u$. Let $\tilde u=u$ in $D$ and $\tilde u=0$ in $B(p,L)\setminus D$.

**(F1)** $\tilde u$ is continuous, and $|\tilde u|$, $\tilde u^2$ are subharmonic in $B(p,L)$. So $H(x,r)=\int_{B(x,r)}\tilde u^2$ for $B(x,r)\subset B(p,L)$. If this ball meets $D$, then $H(x,r)>0$ ($u$ is real analytic and $D$ is connected).

**(F2)** If $z\in\partial D$, $B(z,r)\subset B(p,L)$, then $\sup_{B(z,r/4)}|\tilde u|\le(1-c_d)\sup_{B(z,r)}|\tilde u|$ with $c_d>0$. *Proof.* For $x\in B(z,r/4)$ use the mean value inequality for $|\tilde u|$ on $B(x,\frac{3r}4)\subset B(z,r)$. This ball contains $\{y\in B(z,\frac r2):y_d-z_d<-|y'-z'|\}$, where $\tilde u=0$; this set has measure $\ge c_dr^d$. $\square$ With interior gradient estimates: if $|\tilde u|\le M$ in $B(p,L)$, then $\tilde u$ is Hölder continuous on compact subsets, with constants depending only on $d$, $M$, $L$ and the compact set.

**(F3)** (Kukavica–Nyström, as in the statements file.) If $\partial D'\cap B$ is $C^3$ and $D'\cap B(x,\rho)$ is star-shaped with respect to $x$, then the function $t\mapsto\log H_{u'}(x,e^t)$ is convex on $(-\infty,\log\rho)$. (The inequality of the theorem for all $r_1<r_2<r_3<\rho$ is the three-point form of convexity.) *Direct proof, for convenience.* Let $x=0$, $\nu$ the outer normal of $D'$, $I(r)=\int_{\partial B_r\cap D'}u'^2$ and $E(r)=\int_{B_r\cap D'}|\nabla u'|^2=\int_{\partial B_r\cap D'}u'u'_r$. Since $u'=0$ on $\partial D'\cap B$, we have $I'=\frac{d-1}rI+2E$, and the Rellich identity gives for almost all $r$
$$E'=\frac{d-2}rE+2\int_{\partial B_r\cap D'}u_r'^2+\frac1r\int_{\partial D'\cap B_r}(y\cdot\nu)|\partial_\nu u'|^2,\qquad y\cdot\nu\ge0 .$$
By the Cauchy–Schwarz inequality $rE/I$ is nondecreasing. This is half of the derivative of $\log(r^{1-d}I)$ with respect to $\log r$, so $t\mapsto\log I(e^t)$ is convex. Finally $H(e^t)=\int_{-\infty}^0I(e^{t+a})e^{t+a}da$ is an integral of log-convex functions of $t$, hence log-convex.

**(F4)** (Positive harmonic functions in Lipschitz domains.) Let $D$ be as in $(\mathbf G_{\tau,L})$ but with $\operatorname{Lip}g\le\Lambda$ arbitrary. There are $C=C(d,\Lambda)$ and $M=M(d)\ge4$ with the following properties. *Boundary Harnack principle:* if $\Lambda\le1$, $B(p,Mr)\subset B(p,L)$, $v_1,v_2\ge0$ are harmonic in $D\cap B(p,Mr)$, continuous up to $\partial D\cap B(p,Mr)$ and vanish there, $A=p+re_d$, $v_1(A)>0$, then $v_2(x)\,v_1(A)\le C\,v_1(x)\,v_2(A)$ for $x\in D\cap B(p,r)$. *Carleson estimate:* if $B(p,Cr)\subset B(p,L)$, $v>0$ is harmonic in $D\cap B(p,Cr)$ and vanishes continuously on $\partial D\cap B(p,Cr)$, then $\sup_{D\cap B(p,2r)}v\le C\,v(p+re_d)$.

## 2. Three lemmas

**Lemma 1.** Assume $(\mathbf G_{\tau,L})$. Let $w\in\partial D\cap B(p,L)$, $\rho>0$, $s\ge2\tau\rho$, $x=w+se_d$ and $\overline B(x,\rho)\subset B(p,L)$. Then $t\mapsto\log H(x,e^t)$ is convex on $(-\infty,\log\rho)$.

*Proof.* *(i) Star-shaped.* Let $\operatorname{Lip}\gamma\le\tau$, $x_d-\gamma(x')\ge2\tau\rho'$ with $\rho'>0$. Then $\{y\in B(x,\rho'):y_d>\gamma(y')\}$ is star-shaped with respect to $x$. Indeed, let $y$ be in this set, $z=(1-t)x+ty$, $0<t\le1$. (Only $|y'-x'|<\rho'$ is used.) Then $\gamma(z')\le\gamma(x')+\tau t|y'-x'|$ and $\gamma(z')\le\gamma(y')+\tau(1-t)|y'-x'|$. With the weights $1-t$, $t$ we get
$$\gamma(z')\le(1-t)\gamma(x')+t\gamma(y')+2\tau t(1-t)|y'-x'|\le(1-t)\gamma(x')+t\gamma(y')+(1-t)(x_d-\gamma(x'))<(1-t)x_d+ty_d=z_d .$$
*(ii) Smooth approximation.* Take $p=0$ and $L'<L$ with $\overline B(x,\rho)\subset B(0,L')$. Let $g_j=g*\varphi_{1/j}+2\tau/j$ with a mollifier $\varphi_{1/j}$ supported in $\{|y'|\le1/j\}$. For large $j$, on $|y'|\le L'$: $g_j\in C^\infty$, $\operatorname{Lip}g_j\le\tau$, $g+\frac\tau j\le g_j\le g+\frac{3\tau}j$. Put $D_j=\{y\in B(0,L'):y_d>g_j(y')\}\subset D$. $D_j$ is connected: by the computation in (i) with $\rho'=L'$, and since the ball is convex, it is star-shaped with respect to its point $(0,g_j(0)+2\tau L')$. All its boundary points satisfy an exterior cone condition. Let $\epsilon_j=\sup\{|u(y)|:y\in\overline D\cap\overline B(0,L'),\,y_d\le g_j(y')\}$. Then $\epsilon_j\to0$, because $u$ is uniformly continuous on compact sets and vanishes on $\partial D\cap B(0,L)$. The function $\psi_j=\operatorname{sgn}(u)(|u|-\epsilon_j)_+$ is continuous on $\overline{D_j}$, vanishes on $\partial D_j\cap B(0,L')$, and $|\psi_j-u|\le\epsilon_j$. Let $u_j\in C(\overline{D_j})$ be harmonic in $D_j$ with $u_j=\psi_j$ on $\partial D_j$. By the maximum principle $|u_j-u|\le\epsilon_j$ in $D_j$. In particular $u_j\not\equiv0$ for large $j$.
*(iii)* $\partial D_j\cap B(0,L')$ is smooth and $u_j=0$ there. Further $x_d-g_j(x')\ge s-\frac{3\tau}j\ge2\tau(\rho-\frac2j)$, so by (i) $D_j\cap B(x,\rho-\frac2j)$ is star-shaped with respect to $x$. Let $r_1<r_2<r_3<\rho$. For large $j$, (F3) applies to $D_j$, $u_j$ and the ball centred at $(0,g_j(0))\in\partial D_j$ with radius $L'-|g_j(0)|$. Since $u_j\to u$ uniformly and $|D\cap B(0,L')\setminus D_j|\to0$, we have $H_{u_j}(x,r_i)\to H_u(x,r_i)>0$. So the inequality holds for $u$. $\square$

**Lemma 2 (almost monotone index).** There is an absolute constant $C_0$ such that under $(\mathbf G_{\tau,L})$, for $w\in\partial D$ and $B(w,5r)\subset B(p,L)$: $\ N(w,r)\le(1+C_0\tau)N(w,2r)$.

*Proof.* Let $s=8\tau r$, $x=w+se_d$, $\rho=4r$. Then $B(x,r-s)\subset B(w,r)$, $B(w,2r)\subset B(x,2r+s)$, $B(x,4r-s)\subset B(w,4r)$. By Lemma 1
$$N(w,r)\le\log\frac{H(x,2r+s)}{H(x,r-s)}\le Q\log\frac{H(x,4r-s)}{H(x,2r+s)}\le Q\,N(w,2r),\qquad Q=\frac{\log\frac{2r+s}{r-s}}{\log\frac{4r-s}{2r+s}}=\frac{\log2+\log\frac{1+4\tau}{1-8\tau}}{\log2-\log\frac{1+4\tau}{1-2\tau}}\le\frac{\log2+13\tau}{\log2-7\tau}\le1+C_0\tau.\ \square$$

**Lemma 3 (zeros force a large index).** There are $K=K(d)\ge M$ and $\tau_1=\tau_1(d)\in(0,\frac1{100}]$ such that under $(\mathbf G_{\tau,L})$ with $\tau\le\tau_1$: if $w\in\partial D$, $B(w,4\rho)\subset B(p,L)$ and $N(w,\rho)<\lambda_0=(d+3)\log2$, then $u$ has no zero in $D\cap B(w,\rho/K)$.

*Proof.* $K$ is chosen below. We may replace $p$ by $w$ and $L$ by $4\rho$. If the claim fails, then after translation, scaling and rotation there are domains $D_j$ with $\tau_j\to0$, $w_j=p_j=0$, $\rho=1$, $L=4$, functions $u_j$ with $H_{u_j}(0,2)=1$, $H_{u_j}(0,1)>2^{-(d+3)}$, and zeros $z_j\in D_j\cap B(0,\frac1K)$. By (F1), (F2) the $\tilde u_j$ are bounded and equicontinuous on compact subsets of $B(0,2)$. A subsequence converges locally uniformly in $B(0,2)$ to $\tilde u$, which is harmonic in $\{y_d>0\}$ and $0$ in $\{y_d\le0\}$. Extend $\tilde u|_{y_d>0}$ to an odd harmonic function $\sum_{k\ge1}P_k$ ($P_k$ homogeneous of degree $k$) and let $a_k=\int_{B_1\cap\{y_d>0\}}P_k^2$. Then $\sum_ka_k\ge2^{-(d+3)}$ and $\sum_ka_k2^{2k+d}\le1$, so $\sum_ka_k(2^{2k}-8)\le0$. Since $2^{2k}-8\ge\frac12 2^{2k}$ for $k\ge2$, we get $\sum_{k\ge2}a_k2^{2k}\le8a_1$, hence $a_1>0$. So $P_1=\alpha y_d$ and we may assume $\alpha>0$. The function $W=\sum_{k\ge2}P_k$ satisfies $\int_{B_2}W^2\le C_d\alpha^2$, $W(0)=0$, $\nabla W(0)=0$ and $W=0$ on $\{y_d=0\}$. So $|\nabla W(y)|\le C_d\alpha|y|$ and $|W(y)|\le C_d\alpha|y|\,|y_d|$ in $B(0,1)$. Choose $K\ge M$ with $C_dM/K\le\frac12$ ($M$ from (F4)). Then $\tilde u\ge\frac\alpha2y_d$ in $B(0,\frac MK)\cap\{y_d>0\}$. The convergence is uniform on $\overline B(0,1)$, so $\tilde u_j\ge\frac\alpha2\max(y_d,0)-\epsilon_j$ in $B(0,\frac MK)$ with $\epsilon_j\to0$.
Let $G_j=D_j\cap B(0,\frac MK)$ and let $v_j^\pm\ge0$ be harmonic in $G_j$ with boundary values $u_j^\pm$. Then $u_j=v_j^+-v_j^-$, $v_j^-\le\epsilon_j$, and at $A=\frac1Ke_d$ we have $v_j^+(A)\ge u_j(A)\ge\frac\alpha{2K}-\epsilon_j$. By (F4), for $x\in D_j\cap B(0,\frac1K)$: $v_j^-(x)\le C\frac{\epsilon_j}{\alpha/(2K)-\epsilon_j}v_j^+(x)<v_j^+(x)$ for large $j$ ($v_j^+>0$ in $G_j$). So $u_j>0$ in $D_j\cap B(0,\frac1K)$, which contradicts $u_j(z_j)=0$. $\square$

## 3. Proposition 4 for large $N$

**Proposition 5.** Let $c\in(0,1]$. There are $R_a=2^{J_a}\ge16$, $\eta_a\in(0,\frac14)$, $\tau_a>0$, $N_a\ge\lambda_0$, depending only on $d$ and $c$, such that the conclusion of Proposition 4 holds with $(R,\eta,\tau_0)=(R_a,\eta_a,\tau_a)$ for all $N\ge N_a$.

**Constants.** $r_0=\frac{32}c$, $\kappa=\frac{c^2}{2048}$, $\sigma=\frac\kappa8$, $\rho_1=4r_0$, $\rho_2=\rho_1e^\sigma<8r_0$. Let $\mathcal A'=\{z\in\mathbb C:e^{-\sigma}<|z|<e^\sigma\}\setminus(0,\infty)$ and let $\omega\in(0,1)$ be the harmonic measure of the slit $[e^{-\sigma},e^\sigma]$ in $\mathcal A'$ at the point $-1$. It depends only on $c$. Put $\epsilon_*=\frac{\omega\kappa}{40}$. Choose in this order: $R=R_a$, a power of $2$ with $R\ge16r_0$ and $\frac{10}R\le\frac{\epsilon_*}2$; then $\eta=\eta_a<\frac14$ and $\tau=\tau_a$ with $\tau\le\frac c{100}$, $s:=4\tau R\le\frac14$ and $2(\eta+3s)\log R\le\frac{\epsilon_*}2$. "$n$ large" means $n\ge n_a$ with some $n_a=n_a(d,c)\ge d+3$, and $N_a:=2n_a\log2\ge\lambda_0$.

Let $D,p,u,E,N$ be as in Proposition 4 with these constants, $n=\frac N{2\log2}$ large. For $w\in\partial D\cap B(p,1)$ put $x_w=w+se_d$, with the same $s$ for all $w$.

**Step 1 (constant growth).** By Lemma 1 with $\rho=2R$ ($s=2\tau\rho$), $\phi_w(t)=\log H(x_w,e^t)$ is convex on $(-\infty,\log2R)$. Let $w\in E$. From $B(w,2)\subset B(x_w,2+s)$, $B(x_w,1-s)\subset B(w,1)$, $B(w,R)\subset B(x_w,R+s)$, $B(x_w,2R-s)\subset B(w,2R)$ we get
$$(1-\eta)N\le\phi_w(\log(2+s))-\phi_w(\log(1-s)),\qquad\phi_w(\log(2R-s))-\phi_w(\log(R+s))\le(1+\eta)N .$$
Difference quotients of a convex function are monotone, $2+s\le3$, $\log\frac{2+s}{1-s}\le\log2+2s$ and $\log\frac{2R-s}{R+s}\ge\log2-\frac s8$. So, with $\eta_1=\eta+3s$,
$$2n(1-\eta_1)\log\tfrac{r'}r\le\log\frac{H(x_w,r')}{H(x_w,r)}\le2n(1+\eta_1)\log\tfrac{r'}r\qquad(w\in E,\ 3\le r<r'\le R).\tag{3.1}$$

**Step 2 (one normalization).** Let $q,w\in E$. Since $|x_w-x_q|=|w-q|<2$, (3.1) gives $H(x_w,R)\ge H(x_q,R-2)\ge H(x_q,R)(1-\frac2R)^{4n}\ge H(x_q,R)e^{-10n/R}$. The roles of $w,q$ can be exchanged. Multiply $u$ by a constant so that $H(x_q,R)=R^{2n}$ for one $q\in E$, which is fixed from now on. With (3.1)
$$\big|\log H(x_w,r)-2n\log r\big|\le\epsilon_1n\quad(w\in E,\ 3\le r\le R),\qquad\epsilon_1:=\tfrac{10}R+2\eta_1\log R\in[\tfrac{10}R,\epsilon_*].\tag{3.2}$$

**Step 3 (pointwise bounds).** Let $w\in E$, $3\le|x-x_w|\le R-1$. By (F1) and (3.2), with the ball $B(x,\frac1R)$,
$$\tilde u(x)^2\le C_dR^dH\big(x_w,|x-x_w|+\tfrac1R\big)\le C_dR^de^{\epsilon_1n+2n/R}|x-x_w|^{2n}.$$
So for $n$ large
$$|\tilde u(x)|\le|x-x_w|^n\,e^{2\epsilon_1n}\quad(w\in E,\ 3\le|x-x_w|\le R-1),\qquad\sup_{B(x_q,r)}|\tilde u|\le r^ne^{2\epsilon_1n}\quad(3\le r\le R-1).\tag{3.3}$$
The second bound follows from the first one for $w=q$, because $|\tilde u|$ is subharmonic.

**Step 4 (a surrounded point).** Suppose that the conclusion fails at $q$: for every unit vector $\xi\in\mathbb R^{d-1}$ there is $w\in E$ with $\xi\cdot(w'-q')>c$. (The point $q\in E$ in Step 2 is arbitrary, so we may take this one.) Put $U(y)=\tilde u(x_q+y)$ for $|y|<R$, and $y=r\theta$. In these coordinates $D$ is $\{y_d>\hat g(y')\}$ with $\hat g(y')=g(q'+y')-g(q')-s$, so $|\hat g(y')|\le\frac{|y'|}{100}+\frac14$. *Claim:*
$$|U(y)|\le r^n\,e^{(2\epsilon_1-\kappa)n}\qquad\text{if }r_0\le r=|y|\le8r_0,\ |y'|\ge\tfrac r4.\tag{3.4}$$
Choose $w\in E$ with $\frac{y'}{|y'|}\cdot(w'-q')>c$. Since $x_w-x_q=w-q$, $|w-q|<2$ and $|w_d-q_d|\le2\tau$,
$$|x_q+y-x_w|^2=r^2-2y\cdot(w-q)+|w-q|^2\le r^2-\tfrac{cr}2+4\tau r+4\le r^2-\tfrac{cr}4,$$
because $4\tau r\le\frac{cr}{25}$ and $4\le\frac{cr}8$. So $|x_q+y-x_w|\le re^{-c/(8r)}\le re^{-\kappa}$, and (3.4) follows from (3.3).

**Step 5 (cut-off).** Let $\chi(y)=\chi_1(|y|)\chi_2(y/|y|)$ with smooth $0\le\chi_1,\chi_2\le1$; $\chi_1=0$ on $[0,r_0]$, $\chi_1=1$ on $[2r_0,\infty)$; $\chi_2=1$ on $\{\theta_d>0,|\theta'|\le\frac12\}$, $\chi_2=0$ on $\{\theta_d\le0\}\cup\{|\theta'|\ge\frac34\}$. The derivatives of order $j\le2$ of $\chi$ are $\le C_dr_0^{-j}$ in $B(0,8r_0)$. If $\chi(y)\ne0$ and $r=|y|<8r_0$, then $r\ge r_0\ge32$, $y_d\ge0.66r$, and $B(y,\frac r8)\subset D$ (there $z_d>0.5r$, $|\hat g(z')|\le0.02r$). So $v:=\chi U$ is smooth in $B(0,8r_0)$. Let $F=\Delta v=2\nabla\chi\cdot\nabla U+U\Delta\chi$. *Claim:* for $n$ large
$$|F|\le\tfrac{C_d}{\epsilon_1}\,\rho_1^n\,e^{-\frac34\kappa n}\quad\text{in }B(0,\rho_2).\tag{3.5}$$
*(a)* $r_0\le|y|\le2r_0$: by (3.3) $|U|\le(\frac94r_0)^ne^{2\epsilon_1n}$ in $B(y,\frac r8)$, so $|F|\le C_d(\frac9{16})^n\rho_1^ne^{2\epsilon_1n}$. *(b)* $2r_0\le|y|<\rho_2$: here $F(y)\ne0$ only if $\frac12\le|\theta'|\le\frac34$ and $\theta_d>0$. For $z\in B(y,\epsilon_1r)$ we have $|z'|\ge\frac r2-\frac r8\ge\frac{|z|}4$ and $r_0\le|z|\le8r_0$. So by (3.4) $|U(z)|\le(1+\epsilon_1)^nr^ne^{(2\epsilon_1-\kappa)n}\le r^ne^{(3\epsilon_1-\kappa)n}$, and $|\nabla U(y)|\le\frac{C_d}{\epsilon_1r}r^ne^{(3\epsilon_1-\kappa)n}$. Since $r^n\le\rho_1^ne^{\sigma n}$ and $3\epsilon_1+\sigma\le\frac{3\kappa}{40}+\frac\kappa8\le\frac\kappa4$, (3.5) follows.
Let $v_2$ solve $\Delta v_2=F$ in $B(0,\rho_2)$, $v_2=0$ on the boundary. By comparison with $\frac{\sup|F|}{2d}(\rho_2^2-|y|^2)$, for $n$ large
$$|v_2|\le\rho_2^2\sup|F|\le\rho_1^n\,e^{-\kappa n/2}\quad\text{in }B(0,\rho_2).\tag{3.6}$$
The function $v_1:=v-v_2$ is harmonic in $B(0,\rho_2)$.

**Step 6 (one analytic function).** Let $v_1=\sum_{k\ge0}P_k$ with homogeneous harmonic polynomials $P_k$ of degree $k$, $b_k=\int_SP_k^2$, and
$$\Gamma(z)=\sum_{k\ge0}b_k(-z)^k .$$
The series converges for $|z|<\rho_2^2$. Spherical harmonics of different degrees are orthogonal and $P_k(-\theta)=(-1)^kP_k(\theta)$, so for $0<t<\rho_2$
$$\Gamma(t^2)=\int_Sv_1(t\theta)\,v_1(-t\theta)\,d\theta,\qquad\Gamma(-t^2)=\int_Sv_1(t\theta)^2\,d\theta,\qquad|\Gamma(z)|\le\Gamma(-|z|).\tag{3.7}$$
Let $\rho_1e^{-\sigma}\le t<\rho_2$. By (3.3), (3.6) $|v_1(t\theta)|\le t^ne^{2\epsilon_1n}+t^ne^{(\sigma-\kappa/2)n}\le2t^ne^{2\epsilon_1n}$. If $\theta_d\le0$, then $v(t\theta)=0$ and $|v_1(t\theta)|\le t^ne^{(\sigma-\kappa/2)n}\le t^ne^{-\kappa n/4}$. One of $\theta,-\theta$ has a non-positive last coordinate. So
$$|\Gamma(t^2)|\le C_dt^{2n}e^{(2\epsilon_1-\kappa/4)n},\qquad|\Gamma(z)|\le C_d|z|^ne^{4\epsilon_1n}\quad(|z|=t^2).$$
If $\Gamma\equiv0$, then (3.8) below is trivial. Otherwise $\Psi(z)=\log|\Gamma(z)|-n\log|z|$ is subharmonic in the annulus $e^{-\sigma}<|z|/\rho_1^2<e^\sigma$. In it $\Psi\le4\epsilon_1n+C_d$, and on its positive real axis $\Psi\le(2\epsilon_1-\frac\kappa4)n+C_d$. By the two constants theorem in $\rho_1^2\mathcal A'$, at the point $-\rho_1^2$,
$$\int_Sv_1(\rho_1\theta)^2d\theta=\Gamma(-\rho_1^2)\le C_d\,\rho_1^{2n}\,e^{(4\epsilon_1-\omega\kappa/4)n}.\tag{3.8}$$

**Step 7 (contradiction).** $\Gamma(-t^2)$ increases with $t$, so $\int_{B(0,\rho_1)}v_1^2\le C_d\rho_1^d\,\Gamma(-\rho_1^2)$. In $B(0,\rho_1)$ we have $|U-v|=(1-\chi)|U|\le\rho_1^ne^{(2\epsilon_1-\kappa)n}$. Indeed, for $|y|\le2r_0$ this follows from (3.3) ($|U|\le2^{-n}\rho_1^ne^{2\epsilon_1n}$). For $2r_0\le|y|\le\rho_1$ with $\chi(y)\ne1$ and $y\in D$ either $|\theta'|>\frac12$, or $\theta_d\le0$ and then $|\theta_d|\le0.02$ since $y_d>\hat g(y')$; in both cases (3.4) applies. Outside $D$, $U=0$. With (3.6) $|U-v_1|\le2\rho_1^ne^{-\kappa n/2}$. So by (3.2) and (3.8)
$$\rho_1^{2n}e^{-\epsilon_1n}\le H(x_q,\rho_1)=\int_{B(0,\rho_1)}U^2\le2\int_{B(0,\rho_1)}v_1^2+2\int_{B(0,\rho_1)}|U-v_1|^2\le C_d\,\rho_1^{d+2n}\big(e^{(4\epsilon_1-\omega\kappa/4)n}+e^{-\kappa n}\big).$$
Since $5\epsilon_1\le\frac{\omega\kappa}8$, this gives $1\le C_d\rho_1^d\,e^{-\omega\kappa n/8}$, which is false for $n\ge n_a(d,c)$. $\square$

## 4. Proposition 4 for bounded $N$

**Proposition 6.** Let $c\in(0,1]$ and $N_a<\infty$. There is $j_0=j_0(d,c,N_a)$ such that for $j\ge j_0$ the conclusion of Proposition 4 holds with $(R,\eta,\tau_0)=(2^j,\frac1j,4^{-j})$ for all $N\in[\lambda_0,N_a]$.

*Proof.* Otherwise, for infinitely many $j$ there are $D_j,p_j=0,u_j,N_j\in[\lambda_0,N_a],E_j$ and $q_j\in E_j$ such that for every unit vector $\xi$ some $w\in E_j$ satisfies $\xi\cdot(w'-q_j')>c$. Rotate so that all frames agree. Step 1 of Section 3 did not use that $N$ is large. It used only $R\ge16$, $\tau\le\frac1{100}$ and $s=4\tau R\le\frac14$, which holds for $j\ge4$. So, with $n_j=\frac{N_j}{2\log2}$, $s_j=4\cdot4^{-j}2^j\to0$, $\eta_{1,j}=\frac1j+3s_j\to0$, (3.1) holds for $w\in E_j$ and $3\le r<r'\le2^j$. Normalize $H_{u_j}(x_{q_j},3)=1$. By (3.1), (F1), (F2) the $\tilde u_j$ are bounded and equicontinuous on compact sets. For a subsequence $n_j\to n$, $q_j\to q\in\{y_d=0\}$ and $\tilde u_j\to\tilde u$ locally uniformly in $\mathbb R^d$. The function $\tilde u$ is harmonic in $\{y_d>0\}$ and $0$ in $\{y_d\le0\}$. By (3.1), $H_{\tilde u}(q,r)=(r/3)^{2n}$ for all $r\ge3$.
Extend $\tilde u|_{y_d>0}$ to an odd entire harmonic function $u$, $u(q+y)=\sum_{k\ge1}P_k(y)$. Then $\sum_ka_kr^{2k+d}=(r/3)^{2n}$ for all $r\ge3$ with $a_k=\int_{B_1\cap\{y_d>0\}}P_k^2\ge0$. If $a_k>0$, then $2k+d\le2n$ (let $r\to\infty$). So the sum is finite, and since different powers of $r$ are linearly independent on $[3,\infty)$, exactly one $a_k$ is not zero, say $k=m$, and $2m+d=2n$. So $u(q+y)=P_m(y)$. Since $2n\log2\ge\lambda_0$, we get $2m\ge3$, so $m\ge2$.
Let $V=\{b\in\mathbb R^{d-1}\times\{0\}:P_m(y+b)=P_m(y)\text{ for all }y\}$. This is a linear subspace (it is closed under addition, and if $b\in V$, then the polynomial $t\mapsto P_m(y+tb)-P_m(y)$ vanishes at all integers). $V\ne\mathbb R^{d-1}\times\{0\}$: otherwise $P_m$ depends only on $y_d$, is harmonic, and has degree $\le1$. So there is a unit vector $\xi\in\mathbb R^{d-1}$ orthogonal to $V$. Choose $w_j\in E_j$ with $\xi\cdot(w_j'-q_j')>c$ and a further subsequence with $w_j\to w$. As above, (3.1) for $w_j$ gives $H_{\tilde u}(w,r)=C\,r^{2n}$ for $r\ge3$, so $u(w+y)=Q_m(y)$ is homogeneous of degree $m$. But $u(w+y)=P_m(y+w-q)$ has the leading part $P_m(y)$. So $P_m(y+w-q)=P_m(y)$ for all $y$, that is, $w-q\in V$ and $\xi\cdot(w'-q')=0$. This contradicts $\xi\cdot(w'-q')\ge c$. $\square$

## 5. End of the proof of Proposition 4

Given $c$, take $R_a=2^{J_a},\eta_a,\tau_a,N_a$ from Proposition 5 and then $j_0$ from Proposition 6. Let $j$ be the least integer $\ge\max(j_0,J_a,5)$ and
$$R=2^j,\qquad\eta=\min\Big(\frac1j,\frac{\eta_a}2\Big)<\frac14,\qquad\tau_0=\min\Big(4^{-j},\tau_a,\frac{\eta_a}{8C_0j}\Big).$$
They depend only on $d$ and $c$. If $N\le N_a$, use Proposition 6 (smaller $\eta$, $\tau_0$ make the hypotheses stronger). Let $N>N_a$. For $w\in E$, Lemma 2 used $j-J_a$ times gives
$$N(w,R_a)\le(1+C_0\tau_0)^jN(w,R)\le e^{\eta_a/8}\big(1+\tfrac{\eta_a}2\big)N\le(1+\eta_a)N .$$
So the hypotheses of Proposition 4 hold with $(R_a,\eta_a,\tau_a)$, and Proposition 5 applies. $\square$

## 6. Theorem 2

Let $A_d\ge1$ be such that for $0<c\le1$ the sphere $\{|x|=2\}\subset\mathbb R^{d-1}$ is covered by $A_dc^{-(d-2)}$ balls of radius $c$, and the unit ball of $\mathbb R^{d-1}$ by $A_dc^{-(d-1)}$ balls of radius $2c$.

**Lemma 7.** Let $0<c\le1$, $A\subset\{|x|<1\}\subset\mathbb R^{d-1}$, and for every $a\in A$ let there be a unit vector $\xi$ with $\xi\cdot(b-a)\le c$ for all $b\in A$. Then $A$ is covered by $A_dc^{-(d-2)}$ balls of radius $2c$.

*Proof.* Let $\mathcal K$ be the closed convex hull of $A$; $\mathcal K\subset\{|x|\le1\}$. For $a\in A$ and the corresponding $\xi$ the half-space $\{\xi\cdot(b-a)\le c\}$ contains $\mathcal K$. So the ray $a+t\xi$, $t\ge0$, leaves $\mathcal K$ at some $t\le c$, and $\operatorname{dist}(a,\partial\mathcal K)\le c$. The nearest point projection $\Pi$ onto $\mathcal K$ is 1-Lipschitz and maps $\{|x|=2\}$ onto $\partial\mathcal K$: if $b\in\partial\mathcal K$ and $\nu$ is an outer unit normal of a supporting hyperplane at $b$, then $\Pi(b+t\nu)=b$ for $t\ge0$, and $|b+t\nu|=2$ for some $t$. So $\partial\mathcal K$ is covered by $A_dc^{-(d-2)}$ balls of radius $c$, and $A$ by the balls of radius $2c$ with the same centres. $\square$

**Parameters.** We may assume $0<\varepsilon\le1$ (put $\tau_*(d,\varepsilon)=\tau_*(d,1)$ for $\varepsilon>1$). Choose an integer $m=m(d,\varepsilon)\ge4$ with
$$\frac{\log_2(2A_d)+3(d-1)}m\le\frac\varepsilon2 .\tag{6.1}$$
Put $\beta=2^{-m}$, $c=\beta/8$, take $R=2^J,\eta,\tau_0$ from Proposition 4 for this $c$, and let $b=\lceil J/m\rceil$, so $\beta^bR\le1$. Choose $\tau_*=\tau_*(d,\varepsilon)\le\min(\tau_0,\tau_1)$ ($\tau_1$ from Lemma 3) with
$$\vartheta:=\frac{C_0\tau_*mb}\eta\le\frac\varepsilon2 .\tag{6.2}$$

Let $\operatorname{Lip}f\le\tau_*$ and $h$ as in the setting, $\mathcal S=\mathcal S(h)\ne\emptyset$. Let $\varrho_0=2^{-10}/R$ and $\varrho_k=\varrho_0\beta^k$. For $w\in\partial\Omega\cap B_{1/4}$ the assumption $(\mathbf G_{\tau_*,1/2})$ holds with $p=w$ in the translated frame. So:
- (a) for $w\in\mathcal S$ and $0<\varrho\le R\varrho_0$: $N_h(w,\varrho)\ge\lambda_0$ (Lemma 3, since $h$ has zeros in $\Omega\cap B(w,r)$ for all $r>0$);
- (b) $N_h(w,r)\le(1+C_0\tau_*)N_h(w,2r)$ for $w\in\mathcal S$, $0<r\le R\varrho_0$ (Lemma 2);
- (c) $M_0:=\sup_{w\in\mathcal S}N_h(w,R\varrho_0)<\infty$, because $H_h(w,2R\varrho_0)\le\int_{B_{1/2}\cap\Omega}h^2<\infty$, and $w\mapsto H_h(w,R\varrho_0)$ is continuous and positive on the compact set $\partial\Omega\cap\overline{B_{1/4}}$. By (a) $M_0\ge\lambda_0$.

**One step.** Let $k\ge0$ and let $T\subset\mathcal S$ be nonempty with $T\subset B(a_T,\varrho_k)$ for some $a_T\in T$. Put $N^*(T)=\sup_{w\in T}N_h(w,R\varrho_k)$. By (a) and (c), and (b) used $mk$ times, $\lambda_0\le N^*(T)<\infty$. Let
$$T^I=\{w\in T:N_h(w,\varrho_k)\ge(1-\eta)N^*(T)\},\qquad T^{II}=T\setminus T^I .$$
Apply Proposition 4 to $D=\varrho_k^{-1}(\Omega-a_T)$, $u(y)=h(a_T+\varrho_ky)$, $p=0$, $N=N^*(T)$ and $E=\varrho_k^{-1}(T^I-a_T)$; the index is invariant under scaling. By Lemma 7 the projection $E'$ is covered by $A_dc^{-(d-2)}$ balls of radius $2c$. Two points of $\partial D$ whose projections lie in one such ball have distance $<4c\sqrt{1+\tau_*^2}<\beta$. So $T^I$ is a union of at most $A_dc^{-(d-2)}$ sets $T_1$ with $T_1\subset B(a,\varrho_{k+1})$ for every $a\in T_1$. Call them children of type I. In the same way $T^{II}$ is a union of at most $A_dc^{-(d-1)}$ such sets, the children of type II.

**Chains.** Cover $\mathcal S$ by finitely many sets $T_0=\mathcal S\cap B(a,\varrho_0)$, $a\in\mathcal S$; let $M_1$ be their number. Consider chains $T_0\supset T_1\supset\dots\supset T_k$ of nonempty sets, $T_{i+1}$ a child of $T_i$. The last sets of all these chains cover $\mathcal S$, and each lies in a ball of radius $\varrho_k$. Let $N_i=N^*(T_i)$. By (b), for every $i$, $N_{i+1}\le(1+C_0\tau_*)^mN_i$. If the step $i\to i+1$ has type II and $i+b\le k$, then for $w\in T_{i+b}\subset T_i^{II}$, since $R\varrho_{i+b}=2^{-(mb-J)}\varrho_i$,
$$N_h(w,R\varrho_{i+b})\le(1+C_0\tau_*)^{mb-J}N_h(w,\varrho_i)\le(1+C_0\tau_*)^{mb}(1-\eta)N_i,\quad\text{so}\quad N_{i+b}\le(1+C_0\tau_*)^{mb}(1-\eta)N_i .$$
Let $j$ be the number of steps of type II in the chain. Choose among them greedily steps $i_1<i_2<\dots$ with gaps $\ge b$, and drop the last one. At least $\frac jb-1$ steps remain, and $i_\nu+b\le k$ for them. So
$$\lambda_0\le N_k\le(1+C_0\tau_*)^{mk}(1-\eta)^{j/b-1}M_0,\qquad j\le j_k:=b+\frac b\eta\log\frac{M_0}{\lambda_0}+\vartheta k .\tag{6.3}$$
(For $j<b$ the second inequality is trivial, since $M_0\ge\lambda_0$. For $j\ge b$ take logarithms and use $-\log(1-\eta)\ge\eta$, $\log(1+x)\le x$.)

**Count.** There are at most $2^k$ sequences of types. A sequence with $j$ steps of type II belongs to at most $M_1(A_dc^{-(d-2)})^{k-j}(A_dc^{-(d-1)})^j=M_1A_d^kc^{-(d-2)k-j}$ chains. So $\mathcal N(\mathcal S,\varrho_k)\le M_1(2A_d)^kc^{-(d-2)k-j_k}$. Since $\log_2\frac1c=m+3$ and $\log_2\frac1{\varrho_k}=mk+\log_2\frac1{\varrho_0}$, (6.1) and (6.2) give
$$\limsup_{k\to\infty}\frac{\log\mathcal N(\mathcal S,\varrho_k)}{\log(1/\varrho_k)}\le\frac{\log_2(2A_d)+(d-2+\vartheta)(m+3)}m\le d-2+\vartheta+\frac{\log_2(2A_d)+3(d-1)}m\le d-2+\varepsilon .$$
For $\varrho_{k+1}\le r\le\varrho_k$ we have $\mathcal N(\mathcal S,r)\le\mathcal N(\mathcal S,\varrho_{k+1})$ and $\log\frac1r\ge\log\frac1{\varrho_k}$. So $\overline{\dim}_M\mathcal S\le d-2+\varepsilon$. $\square$

## 7. Theorem 1

Let $\varepsilon>0$ and $\tau_*=\tau_*(d,\varepsilon)$ from Theorem 2. Let $x_0\in\partial\Omega\cap\overline{B_{1/4}}$ and let $\nu=(1+|\nabla f(x_0')|^2)^{-1/2}(-\nabla f(x_0'),1)$. For points $x,y\in\partial\Omega\cap B_1$ with $|x'-x_0'|,|y'-x_0'|<\delta\le\frac14$ the mean value theorem gives
$$|\nu\cdot(x-y)|\le|f(x')-f(y')-\nabla f(x_0')\cdot(x'-y')|\le\omega_f(\delta)|x'-y'|\le\omega_f(\delta)|x-y|,$$
where $\omega_f$ is the modulus of continuity of $\nabla f$. The function $\Phi(y)=y_d-f(y')$ has the derivative $(1+|\nabla f(x_0')|^2)^{-1/2}(1+\nabla f(y')\cdot\nabla f(x_0'))>0$ in the direction $\nu$ if $|y'-x_0'|<\delta$ and $\delta$ is small. Since $\Phi(x_0)=0$, $\Phi$ is negative at $x_0-\frac\delta2\nu$ and positive at $x_0+\frac\delta2\nu$, and by continuity the same holds on all parallel segments at distance $<r$ if $r$ is small. So each of these segments contains exactly one zero of $\Phi$. Hence for some $r>0$, in an orthonormal frame centred at $x_0$ with last vector $\nu$, $\Omega\cap B(x_0,r)=\{z\in B(x_0,r):z_d>\bar f(z')\}$ with $\bar f(0)=0$ and $\operatorname{Lip}\bar f\le\omega_f(\delta)(1-\omega_f(\delta)^2)^{-1/2}\le\tau_*$. Theorem 2 for $y\mapsto h(x_0+ry)$ in this frame gives $\overline{\dim}_M(\mathcal S(h)\cap B(x_0,\frac r4))\le d-2+\varepsilon$. Finitely many of the balls $B(x_0,\frac r4)$ cover the compact set $\partial\Omega\cap\overline{B_{1/4}}$, and the upper Minkowski dimension of a finite union is the maximum. So $\overline{\dim}_M\mathcal S(h)\le d-2+\varepsilon$ for every $\varepsilon>0$. $\square$

## 8. Corollary 3

Let $p\in\partial\Omega\cap B_{1/4}\setminus\mathcal S(h)$. Then $h$ has no zero in $\Omega\cap B(p,r_1)$ for some $r_1>0$. For small $r_2>0$ the connected set $\{|y'-p'|<r_2,\,f(y')<y_d<f(y')+r_2\}$ lies in $\Omega\cap B(p,r_1)$. So $h$ has a constant sign there, say $h>0$. Let $\Lambda=\operatorname{Lip}f$ and $C=C(d,\Lambda)$. For all small $r$ (so small that $h>0$ in $\Omega\cap B(p,Cr)$) the Carleson estimate (F4) gives $h\le Ch(p+re_d)$ in $\Omega\cap B(p,2r)$, so $H_h(p,2r)\le Cr^dh(p+re_d)^2$. By Harnack's inequality $h\ge C^{-1}h(p+re_d)$ in a ball $B(p+\frac r2e_d,C^{-1}r)\subset\Omega\cap B(p,r)$, so $H_h(p,r)\ge C^{-1}r^dh(p+re_d)^2$. Hence $N_h(p,r)\le C$ for all small $r$, and $p\notin\mathcal B(h)$. So $\mathcal B(h)\subset\mathcal S(h)$, and Theorem 1 gives $\overline{\dim}_M\mathcal B(h)\le d-2$. $\square$

## 9. Special cases and attempts to refute

1. *Sharp and not trivial.* Half-space, $h=2x_1x_d$: $\mathcal S(h)=\{x_1=x_d=0\}\cap B_{1/4}$ has dimension exactly $d-2$. For $h=x_d$, or any positive $h$, $\mathcal S(h)=\emptyset$.
2. *Flat boundary.* In the half-space $\mathcal S(h)$ is contained in the zero set of the real analytic function $\partial_dh(y',0)$. It is not identically zero (otherwise $h\equiv0$ by uniqueness for the Cauchy problem), so the dimension is at most $d-2$.
3. *$d=2$.* A conformal map onto a half-disc turns $h$ into $\operatorname{Im}F$ with $F$ analytic, real on the axis. Zeros accumulate only at zeros of $F'$. So $\mathcal S(h)$ is finite, in agreement with the claim.
4. *Large index at all boundary points of one scale.* $u=\sin(\Lambda y_1)\sinh(\Lambda y_d)$ has $N(w,r)\approx2\Lambda r$ at every boundary point $w$ if $\Lambda r$ is large. So "$N(w,1)\ge(1-\eta)N$" alone can hold on the whole ball, and the upper bound $N(w,R)\le(1+\eta)N$ in Proposition 4 is essential; it fails here. In Section 6 this upper bound is automatic, because $N^*(T)$ is the supremum at the scale $R\varrho_k$.
5. *Constant large index on a $(d-2)$-plane.* $u=\operatorname{Im}(y_1+iy_d)^n$ has $N(w,r)=(2n+d)\log2$ for all $w$ with $w_1=w_d=0$ and all $r$. So the sets $E$ of Proposition 4 can have dimension $d-2$ for arbitrarily large $N$. This agrees with the claim ($\xi=e_1$).
6. *A surrounded point with constant large index.* This would refute Proposition 4. The proof excludes it with a margin proportional to $N$, and the numerical test in Section 10 shows such a margin.
7. *Constants.* In Propositions 5 and 6 the constants depend only on $d,c$. The possible circle ($N_a$ depends on $R_a$, and Proposition 6 needs $R$ large depending on $N_a$) is broken in Section 5: a larger $R$ with smaller $\eta,\tau_0$ implies the hypotheses for $R_a$.

**Remarks.** *(One side or two sides.)* For bounded $N$ the proof gives more: $|\xi\cdot(w'-q')|\le c$ for all $w\in E$. For large $N$ I prove only the one-sided bound, which is what Lemma 7 needs.
*(Quantitative form.)* The count in Section 6 gives, for $\operatorname{Lip}f\le\tau_*(d,\varepsilon)$ and $0<r\le\varrho_0(d,\varepsilon)$,
$$\mathcal N(\mathcal S(h),r)\le C\,M_0^{\,C}\,r^{-(d-2+\varepsilon)},\qquad C=C(d,\varepsilon),\quad M_0=\sup_{w\in\mathcal S(h)}N_h(w,R\varrho_0).$$
Indeed $M_1\le C$, $c^{-j_{k+1}}\le CM_0^{\,C}c^{-\vartheta(k+1)}$, and by (6.1), (6.2) $\log_2(2A_d)+(m+3)(d-2+\vartheta)\le m(d-2+\varepsilon)$.

## 10. Numerical test of Proposition 4 (not part of the proof)

Program: `code_blind_A/surrounded_point_test.py` (120 digits, exact translation formula for solid harmonics), output in `code_blind_A/surrounded_point_test_output.txt`. Half-space, $d=3$, $q=0$. If all points of $E$ had the constant index $\approx2n\log2$ on the scales from $1$ to $R$, then the mean of $H_u(w,1)$ over $w\in E$, divided by $H_u(0,R)$, would be about $R^{-2n}$. For harmonic $u$ of degree $\le n$, odd in $x_3$, I computed the minimum $Q_n$ of this quotient (a generalized eigenvalue problem) and $\delta_n=\frac1{2n}\log(R^{2n+3}Q_n)\ge0$.

| $E$ | $R$ | $\delta_n$ |
|---|---|---|
| $\{0,\pm e_1\}$ (on a line) | 4 | $0.0000$ for $n=3,5,7,9,11$ |
| $0$ and the vertices of a regular triangle of radius 1 | 4 | $0.317,\ 0.331,\ 0.328,\ 0.330,\ 0.318$ for $n=3,5,7,9,11$ |
| $0$ and the circle of radius 1 | 4 | $0.357,\ 0.382,\ 0.393,\ 0.401,\ 0.404,\ 0.407$ for $n=6,10,14,20,26,32$ |
| the same | 16 | $0.362,\ 0.391,\ 0.405,\ 0.418,\ 0.425,\ 0.431$ |
| $0$ and the circle of radius $\frac12$ | 4 | $0.154,\ 0.184,\ 0.199,\ 0.213,\ 0.220,\ 0.225$ |
| the same | 16 | $0.154,\ 0.185,\ 0.201,\ 0.216,\ 0.224,\ 0.230$ |

For points on a line the constant index is possible. For a surrounded point the loss is a factor $e^{2n\delta_n}$ and in these tests $\delta_n$ stays bounded below, in agreement with Proposition 4.

## 11. Sources and literature

**Imported theorems, checked in the sources.**
- (F3): I. Kukavica, K. Nyström, *Unique continuation on the boundary for Dini domains*, Proc. Amer. Math. Soc. 126 (1998), 441–446. The original text was not accessible. I compared the statement with A. Logunov, E. Malinnikova, N. Nadirashvili, F. Nazarov, *The sharp upper bound for the area of the nodal sets of Dirichlet Laplace eigenfunctions*, Geom. Funct. Anal. 31 (2021), 1219–1244, arXiv:2104.09012. There it is Lemma 3 in the arXiv version (not Lemma 2), with exactly the hypotheses used here. Lemma 2 above (almost monotone index) is also known: it is Lemma 4 there, with the same proof.
- (F4): D. De Silva, O. Savin, *A short proof of boundary Harnack principle*, J. Differential Equations 269 (2020), 2419–2429, arXiv:1909.00062. Theorem 1.1: for a Lipschitz graph $\{x_d=g(x')\}$, $g(0)=0$, positive solutions in $\{|x'|<1,\,0<x_d-g(x')<1\}$ that vanish continuously on the graph and are equal to $1$ at $\frac12e_d$ have a quotient between $C^{-1}$ and $C$ in $\{|x'|<\frac12,\,0<x_d-g(x')<\frac12\}$, $C=C(d,\operatorname{Lip}g)$. Step 2 of the proof is the Carleson estimate. The forms in (F4) follow by scaling and Harnack chains; this is why (F4) contains the constant $M$.

**The question.** J. M. Gallegos, Calc. Var. Partial Differential Equations 62 (2023), Paper 113, arXiv:2201.12307. Theorem 1.1: $\overline{\dim}_M\le d-1-\epsilon_1$ on compact subsets of the boundary part, for small Lipschitz constant and elliptic equations with Lipschitz coefficients; finite sets for $d=2$. "Further questions": "Is it true that $\dim_{\overline{\mathcal M}}\mathcal S'_\Sigma(u)\cap K$ is at most $d-2$ for any compact $K\subset\Sigma$ ($\epsilon_1\equiv1$)? What about the (slightly) easier case where $\Omega$ is a $C^1$ domain?" Theorem 1 answers the second question for harmonic functions. Theorem 2 gives $d-2+\varepsilon$ for the first one, with a Lipschitz constant that depends on $\varepsilon$.

**Verdict on the literature (22 December 2026, 02:21–02:26 PT).** I found no published proof of Theorem 1, Theorem 2 or Proposition 4. Checked: arXiv listings (authors, titles, abstracts), the papers that cite Gallegos's paper, and three web searches. The question is repeated as open in Gallegos's thesis (repository date 2025). The survey of C. Kenig and Z. Zhao, *Interior and boundary unique continuation*, La Matematica 5 (2026), article 34, treats $C^1$-Dini domains and the non-Dini examples. For all $C^1$ domains it quotes only the theorem of X. Tolsa that the set where the normal derivative vanishes has $(d-1)$-dimensional measure zero. No search showed text from a copy of this project.

**Correction of a side remark.** The statements file says that finiteness of the $(d-2)$-dimensional measure is "false in general, Kenig–Zhao". Their paper (Adv. Nonlinear Stud. 23 (2023), 20220058, arXiv:2212.01541, Theorem 1.2 and the remarks after it) constructs $C^1$ domains in which the density of harmonic measure vanishes on a set of infinite $(d-2)$-dimensional measure. This is the singular set $\{\nabla u=0\}$ of a *positive* harmonic function $u$. For positive $u$ the set $\mathcal S(u)$ of the present definition (zeros inside $\Omega$ at every scale) is empty. So these examples say nothing about the measure of $\mathcal S(h)$. Whether $\mathcal S(h)$ has locally finite $(d-2)$-dimensional measure in all $C^1$ domains, $d\ge3$, is not settled by them (for $d=2$ it is finite). For $C^{1,\mathrm{Dini}}$ domains the two sets agree (Gallegos, Proposition 1.9), and the quoted positive result of Kenig and Zhao applies.

## 12. Audit

Two helper readers, independent of each other, re-derived the text line by line without other sources: Sections 1–5 and Sections 2, 5–8. Result: no error and no gap. Their remarks were one-line repairs, all included above: in Lemma 1 the hypothesis $w\in B(p,L)$; in Section 4 the hypothesis $j\ge4$ and the reason why only one $a_k$ is not zero; in Section 6 the case $j<b$ and the bound for $H_h(w,2R\varrho_0)$; in Section 7 the existence of $\bar f$ on the whole disc; in Section 8 the range of $r$. The direct proof in (F3) and Sections 9–11 were added after the audit; the proofs in Sections 2–8 do not depend on them, since (F3) is quoted from the literature. (The first reader derived (F3) independently in the same way.) Their own numerical attempts to refute Lemmas 1–3, Lemma 7, the chain estimate (6.3) and Proposition 4 found no violation.
