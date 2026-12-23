Curated by Paata Ivanisvili

# N180, optional part: which small $h\in\mathbb H_+$ are initial values of bounded solutions? (constructor A)

Problem: N180. This file is separate from `constructor_A.md` (the main report, Theorems 1–3) and does not change it. It needs its own audit.
Times (Pacific): started Mon Dec 21 19:55 PST 2026; complete version Mon Dec 21 20:07 PST 2026.

**STATUS: PROVED** (self-checked only). For (1.1) with a bounded bilinear $B$ the question has a complete answer in terms of $A$. If $0$ is *not* an accumulation point of $\sigma(A)$ from both sides (for instance $A\ge0$), then every small $h\in\mathbb H_+$ is the trace $x_+(0)$ of exactly one small bounded solution: there is a full stable manifold.
If $0$ *is* an accumulation point of $\sigma(A)$ from both sides, as for the steady Boltzmann equation, this fails for a suitable bounded bilinear $B$: there are arbitrarily small $h\in\mathbb H_+$ for which no bounded solution exists, not even on a short time interval. So the "full stable manifold" asked for by Pogan and Zumbrun does not exist for general bounded
$B$, and the restriction of the data in Theorems 1–3 of the main report cannot simply be dropped. A sufficient condition weaker than $\kappa\in\operatorname{Ran}A_+^{s-1/2}$ is $\sum_j|E((2^{-j-1},2^{-j}])\kappa|<\infty$.

## 1. Setting and claims

$\mathbb H$ separable real Hilbert space, $A\ne0$ bounded self-adjoint, $\alpha=\|A\|$, $E$ its spectral measure, $\mathbb H_\pm$, $\mathbb H_0$ the spectral subspaces of $(0,\infty)$, $(-\infty,0)$, $\{0\}$, $v=v_++v_0+v_-$, $A_\pm$ the restrictions of $A$. Equation

(1.1) $\quad(Ax)'=-x+\mathcal G(x).$

References [NZ], [PZ1], [PZ3] are those of the main report, Section 14.5.

A *bounded solution on $(0,T)$*, $0<T\le\infty$, is $x\in L^\infty((0,T);\mathbb H)$ with $Ax\in H^1_{loc}((0,T);\mathbb H)$ and (1.1) a.e. Then $(Ax)'$ is bounded, so $Ax$ is Lipschitz and has a limit $(Ax)(0)$. Since $\langle x_\pm(t),A_\pm v\rangle=\langle (Ax)_\pm(t),v\rangle$ converges as $t\to0$ for every $v\in\mathbb H_\pm$, $\operatorname{Ran}A_\pm$ is dense in
$\mathbb H_\pm$ and $x$ is bounded, **the weak limits $x_\pm(0)=\text{w-}\lim_{t\to0}x_\pm(t)$ exist** (for the continuous representatives of $\langle x_\pm,A_\pm v\rangle$). This is the trace used below.

> **Theorem A (one-sided accumulation).** Suppose $\sigma(A)\cap(-\varepsilon,0)=\varnothing$ for some $\varepsilon>0$ (for instance $A\ge0$). Let $\mathcal G$ be of class $C^2$ near $0$, $\mathcal G(0)=0$, $D\mathcal G(0)=0$ (for instance $\mathcal G(x)=B(x,x)$). There are $\rho,r_1,C,c>0$ such that for every $h\in\mathbb H_+$ with $|h|<\rho$ there is exactly one solution
> $x$ on $(0,\infty)$ with $\|x\|_\infty<r_1$ and $x_+(0)=h$. It is in $C([0,\infty);\mathbb H)$, $|x(t)|\le C|h|e^{-ct}$, and $h\mapsto x\in L^\infty(0,\infty)$ is Lipschitz. In particular the set of the initial values $x(0)$ of all small bounded solutions is, near $0$, the graph of a Lipschitz function over a neighbourhood of $0$ in $\mathbb H_+$ (a full stable manifold).
>
> **Theorem B (two-sided accumulation).** Suppose $\sigma(A)\cap(0,\varepsilon)\ne\varnothing$ and $\sigma(A)\cap(-\varepsilon,0)\ne\varnothing$ for every $\varepsilon>0$. Then there are a bounded symmetric bilinear map $B:\mathbb H\times\mathbb H\to\mathbb H$ and a vector $h_1\in\mathbb H_+$ such that for no $\delta\ne0$ and no $T\in(0,\infty]$ the equation $(Ax)'=-x+B(x,x)$ has a bounded solution on
> $(0,T)$ with $x_+(0)=\delta h_1$.
>
> **Corollary (characterization).** For a bounded self-adjoint operator $A$ the following are equivalent. (1) For every bounded bilinear $B$ there is $\rho>0$ such that every $h\in\mathbb H_+$ with $|h|<\rho$ is the trace $x_+(0)$ of a bounded solution of $(Ax)'=-x+B(x,x)$ on $(0,\infty)$. (2) For some $\varepsilon>0$, $\sigma(A)\cap(0,\varepsilon)=\varnothing$ or
> $\sigma(A)\cap(-\varepsilon,0)=\varnothing$.
>
> **Theorem C (arbitrary $A$, a limiting space).** Let $\mathcal G(x)=B(x,x)$, $B$ bounded bilinear, $A$ arbitrary. For $\kappa\in\mathbb H_+$ let $|\kappa|_{\ell^1}=\sum_{j\ge0}|E((\alpha2^{-j-1},\alpha2^{-j}])\kappa|$. There are $\rho,C,c>0$ such that for every $\kappa$ with $|\kappa|_{\ell^1}<\rho$ there is a solution $x\in C([0,\infty);\mathbb H)$ of (1.1) on
> $(0,\infty)$ with $|x(t)|\le C|\kappa|_{\ell^1}e^{-ct}$ and $x-e^{-tA_+^{-1}}\kappa=(T\mathcal EB(x,x))|_{(0,\infty)}$ ($T=(A\frac d{dt}+I)^{-1}$ on $\mathbb R$, $\mathcal E$ the even reflection). For $\kappa\notin\operatorname{Ran}A_+^{1/2}$ it is not in $H^1(0,\infty)$.

The condition of Theorem C holds if $\int(\log(e+\frac1a))^{2b}d\langle E(a)\kappa,\kappa\rangle<\infty$ for some $b>\frac12$ (Cauchy–Schwarz), in particular if $\kappa\in\operatorname{Ran}A_+^{s-1/2}$, $s>\frac12$.

**Claim ledger.** Theorem A [proved, Section 3; for $A\ge0$ it is classical in substance]. Theorem B [proved, Section 4]. Corollary [proved, Section 5; uses Theorem 3 of the main report for the case that $A_+$ has closed range]. Theorem C [proved, Section 6; uses Lemmas 1, 3, 4 of the main report]. Numerical check of the divergence in Theorem B [numerical, Section 4].

## 2. Uniqueness

**Lemma 1.** Let $\mathcal G$ be $\gamma$-Lipschitz on $\{|u|<r_1\}$, $\gamma<1$. If $x,y$ are solutions on $(0,\infty)$ with $\|x\|_\infty,\|y\|_\infty<r_1$ and $x_+(0)=y_+(0)$, then $x=y$.

*Proof.* $d=x-y$ satisfies $(Ad)'=-d+k$, $|k|\le\gamma|d|$. Let $\varphi=\langle Ad,d\rangle$. As in Lemma 4(i) of the main report (energy identity of [NZ, Lemma 2.3]), $\varphi$ is absolutely continuous, $\varphi'\le-2(1-\gamma)|d|^2\le-\frac{2(1-\gamma)}\alpha|\varphi|$, and $\varphi\ge0$, because otherwise $\varphi(t)\to-\infty$. As $t\to0$ (along a set of full measure), $Ad(t)\to(Ad)(0)$ in norm and
$d_\pm(t)\to d_\pm(0)$ weakly, so $\varphi(t)\to\langle A_+d_+(0),d_+(0)\rangle+\langle A_-d_-(0),d_-(0)\rangle=\langle A_-d_-(0),d_-(0)\rangle\le0$. Since $\varphi$ is nonincreasing and $\ge0$, $\varphi=0$, hence $d=0$. $\square$

## 3. Proof of Theorem A

This is the method of weighted Hölder spaces of the theory of parabolic equations, for the forward part $A_+$; the backward part $A_-$ has an integrable kernel and does no harm.

**3.1 Kernels.** For $t>0$ let $K_+(t)=A_+^{-1}e^{-tA_+^{-1}}$ on $\mathbb H_+$, $K_-(t)=|A_-|^{-1}e^{-t|A_-|^{-1}}$ on $\mathbb H_-$, and $\omega=\frac1{4\alpha}$. From $\sup_{z>0}z^me^{-z/2}<\infty$, $z=t/a$, and $a\le\alpha$,
$$\|K_+(t)\|\le\tfrac Cte^{-2\omega t},\quad\|K_+'(t)\|\le\tfrac C{t^2}e^{-2\omega t},\quad\int_{t_1}^{t_2}K_+(\sigma)d\sigma=e^{-t_1A_+^{-1}}-e^{-t_2A_+^{-1}},\quad\|K_-(t)\|\le\varepsilon^{-1}e^{-4\omega t}.\tag{3.1}$$

**3.2 The space.** Let $\beta=\frac12$ and let $Y$ be the Banach space of continuous $f:(0,\infty)\to\mathbb H$ with
$$\|f\|_Y=\sup_{t>0}e^{\omega t}|f(t)|+\sup_{0<s<t\le2s}e^{\omega s}\Big(\frac s{t-s}\Big)^\beta|f(t)-f(s)|<\infty .$$
(a) *$U h\in Y$ for every $h\in\mathbb H_+$, $\|Uh\|_Y\le C|h|$*, where $Uh(t)=e^{-tA_+^{-1}}h$: $|Uh(t)|\le e^{-4\omega t}|h|$, and for $s<t\le2s$, $|Uh(t)-Uh(s)|\le\int_s^t\|K_+\||h|\le C\frac{t-s}se^{-2\omega s}|h|$, and $\frac{t-s}s\le(\frac{t-s}s)^\beta$.
(b) *Superposition.* Let $\|D^2\mathcal G\|\le M$ on $\{|u|<r\}$. For $f,g\in Y$ with values in this ball, $\|\mathcal G(f)-\mathcal G(g)\|_Y\le2M(\|f\|_Y+\|g\|_Y)\|f-g\|_Y$. Indeed $\mathcal G(f)-\mathcal G(g)=\Phi d$, $d=f-g$, $\Phi=\int_0^1D\mathcal G(g+\theta d)d\theta$, $\|\Phi(t)\|\le M\max(|f(t)|,|g(t)|)$, $\|\Phi(t)-\Phi(s)\|\le M(|f(t)-f(s)|+|g(t)-g(s)|)$.

**3.3 The solution operator.** For $f\in Y$ let $\mathcal Tf=(\mathcal Tf)_++f_0+(\mathcal Tf)_-$ with
$$(\mathcal Tf)_+(t)=\int_0^{t/2}K_+(t-\tau)f_+(\tau)d\tau+\int_{t/2}^tK_+(t-\tau)(f_+(\tau)-f_+(t))d\tau+(I-e^{-\frac t2A_+^{-1}})f_+(t),\qquad(\mathcal Tf)_-(t)=\int_0^\infty K_-(\sigma)f_-(t+\sigma)d\sigma .$$

**Lemma 2.** $\mathcal T$ is a bounded operator on $Y$. For $f\in Y$, $x=Uh+\mathcal Tf$ is a bounded solution of $(Ax)'=-x+f$ on $(0,\infty)$, and $x_+(0)=h$.

*Proof.* *Equation and trace.* For the spectral projections $P_n=E(\{0\}\cup\{|a|\ge\frac1n\})$ all integrals are ordinary and $P_n(\mathcal Tf)_+(t)=\int_0^tA_+^{-1}e^{-(t-\tau)A_+^{-1}}P_nf_+(\tau)d\tau$ (use the third formula in (3.1)). So $P_nx$ solves $(AP_nx)'=-P_nx+P_nf$ classically, and $P_n(\mathcal Tf)_+(t)\to0$ as $t\to0$. Let $n\to\infty$; with the bounds below, $(\mathcal Tf)_+(t)\to0$
weakly.
*Supremum bound.* $e^{-2\omega(t-\tau)}e^{-\omega\tau}\le e^{-\omega t}$. The first integral is at most $C\int_0^{t/2}\frac{d\tau}{t-\tau}e^{-\omega t}\|f\|_Y$, the second at most $C\int_{t/2}^t(t-\tau)^{-1}(\frac{t-\tau}\tau)^\beta d\tau\,e^{-\omega t}\|f\|_Y\le C'e^{-\omega t}\|f\|_Y$, the third at most $|f(t)|$.
*Hölder bound for $g=(\mathcal Tf)_+$.* Let $s<t\le2s$, $d=t-s$. If $d\ge\frac s4$, use the supremum bound. Let $d<\frac s4$; write $e(\sigma)=e^{-\sigma A_+^{-1}}$ and $f$ for $f_+$. Splitting the integrals at $s-d$ and using (3.1),
$$g(t)=\int_0^{s-d}K_+(t-\tau)f(\tau)d\tau+\int_{s-d}^tK_+(t-\tau)(f(\tau)-f(t))d\tau+(I-e(2d))f(t),$$
$$g(s)=\int_0^{s-d}K_+(s-\tau)f(\tau)d\tau+\int_{s-d}^sK_+(s-\tau)(f(\tau)-f(s))d\tau+(I-e(d))f(s).$$
The second terms are at most $C\int_{s-d}^t(t-\tau)^{\beta-1}s^{-\beta}d\tau\,e^{-\omega s}\|f\|_Y\le C(\frac ds)^\beta e^{-\omega s}\|f\|_Y$, and the same for $g(s)$. In the difference of the first terms write $f(\tau)=(f(\tau)-f(s))+f(s)$ for $\tau\in(\frac s2,s-d)$. Since $\|K_+(t-\tau)-K_+(s-\tau)\|\le Cd(s-\tau)^{-2}e^{-2\omega(s-\tau)}$,
$$\Big|\int_0^{s/2}[K_+(t-\tau)-K_+(s-\tau)]f(\tau)d\tau\Big|\le C\tfrac ds e^{-\omega s}\|f\|_Y,\qquad\Big|\int_{s/2}^{s-d}[\cdots](f(\tau)-f(s))d\tau\Big|\le Cd\int_d^\infty\sigma^{\beta-2}d\sigma\,s^{-\beta}e^{-\omega s}\|f\|_Y\le C(\tfrac ds)^\beta e^{-\omega s}\|f\|_Y .$$
The remaining terms are
$$[e(2d)-e(\tfrac s2+d)-e(d)+e(\tfrac s2)]f(s)+(I-e(2d))f(t)-(I-e(d))f(s)=(I-e(2d))(f(t)-f(s))+[e(\tfrac s2)-e(\tfrac s2+d)]f(s),$$
and $\|e(\frac s2)-e(\frac s2+d)\|\le\int_{s/2}^{s/2+d}\|K_+\|\le C\frac ds$. Together $|g(t)-g(s)|\le C(\frac ds)^\beta e^{-\omega s}\|f\|_Y$.
*The part $(\mathcal Tf)_-$.* $\int_0^\infty\|K_-(\sigma)\|d\sigma\le\alpha/\varepsilon$, and for $s<t\le2s$: $t+\sigma\le2(s+\sigma)$, $\frac{t-s}{s+\sigma}\le\frac{t-s}s$. So $\|(\mathcal Tf)_-\|_Y\le\frac\alpha\varepsilon\|f\|_Y$. $\square$

**3.4 The fixed point.** By 3.2 and Lemma 2, for small $R$ the map $x\mapsto Uh+\mathcal T\mathcal G(x)$ is a contraction (constant $\frac12$) of the ball $\{\|x\|_Y\le R\}$ into itself if $C|h|\le\frac R2$. The fixed point $x$ is a bounded solution with $x_+(0)=h$, $\|x\|_Y\le2C|h|$, and it depends on $h$ in a Lipschitz way. This gives existence and $|x(t)|\le C|h|e^{-\omega t}$. *Uniqueness* among all
solutions with $\|x\|_\infty<r_1$: Lemma 1, with $r_1$ so small that $\mathcal G$ is $\frac12$-Lipschitz on $\{|u|<r_1\}$; choose $\rho$ such that $2C\rho<r_1$. If $y$ is any solution with $\|y\|_\infty<\min(r_1,\rho)$, then $|y_+(0)|<\rho$, so $y$ is the solution constructed for $h=y_+(0)$.

**3.5 Continuity at $t=0$.** Let $Y_0$ be the closed subspace of all $f\in Y$ that have a norm limit $f(0)$ at $0$ and for which $[f]_{(0,\eta)}:=\sup_{0<s<t\le2s\le2\eta}(\frac s{t-s})^\beta|f(t)-f(s)|\to0$ as $\eta\to0$. $Uh\in Y_0$: for $h\in\operatorname{Ran}A_+$ this is clear from $|Uh(t)-Uh(s)|\le(t-s)|A_+^{-1}h|$, and $\operatorname{Ran}A_+$ is dense in $\mathbb H_+$; use
3.2(a). $\mathcal G$ maps $Y_0$ to $Y_0$ by the estimates in 3.2(b). $\mathcal T$ maps $Y_0$ to $Y_0$: $(\mathcal Tf)_-$ is Lipschitz, because $K_-$ and $K_-'$ are bounded and integrable; and $(\mathcal Tf)_+=\mathcal T_+(f_+-f_+(0))+f_+(0)-Uf_+(0)$ near $0$, where the values of $\mathcal T_+(f_+-f_+(0))$ on $(0,2\eta)$ depend only on $f_+-f_+(0)$ on $(0,2\eta)$, and by the proof of Lemma 2 its supremum and its
seminorm on $(0,\eta)$ are at most $C(\sup_{(0,2\eta)}|f-f(0)|+[f]_{(0,2\eta)})\to0$. So the iteration of 3.4 stays in $Y_0$, and $x\in C([0,\infty);\mathbb H)$. $\square$

**Remark.** If $A\ge0$ is injective, $y=Ax$ solves $y'=-(I-\mathcal G)(A^{-1}y)$, a fully nonlinear parabolic equation, and Theorem A (also with $\|D\mathcal G(0)\|<1$) is contained in the classical theory (G. Da Prato, A. Lunardi, Arch. Rational Mech. Anal. 101 (1988), 115–141; A. Lunardi, *Analytic semigroups and optimal regularity in parabolic problems*, 1995, Section 9.1.1). The proof
above is the standard one, written for a multiplication operator.

## 4. Proof of Theorem B

**4.1 Choice of $B$ and $h_1$.** Choose numbers in $\sigma(A)$
$$a_0>a_1>|b_1|>a_2>|b_2|>\cdots>0,\qquad a_k>0,\ b_n<0,$$
such that each is at most $\frac1{16}$ of the preceding one. The open intervals $I_k=(\frac{a_k}2,2a_k)$, $k\ge0$, and $J_n=(2b_n,\frac{b_n}2)$, $n\ge1$, are pairwise disjoint and have nonzero spectral projections. Choose unit vectors $e_k\in E(I_k)\mathbb H$, $f_n\in E(J_n)\mathbb H$. Let $M_{nk}=\frac1{n-k}$ for $n\ne k$, $M_{nn}=0$ ($n,k\ge1$); by Hilbert's inequality this matrix has norm $\le\pi$ on
$\ell^2$. Let
$$B(x,y)=\frac12\sum_{n\ge1}\sum_{k\ge1}M_{nk}\big(\langle x,e_0\rangle\langle y,e_k\rangle+\langle y,e_0\rangle\langle x,e_k\rangle\big)f_n .$$
$B$ is symmetric, bilinear, $|B(x,y)|\le\pi|x||y|$, with values in $\mathbb H_-$. Let $\eta_k=\frac1{\sqrt k\log(k+1)}$; this is a decreasing sequence in $\ell^2$. Let $h_1=e_0+\sum_{k\ge1}\eta_ke_k\in\mathbb H_+$.

**4.2 The solution is explicit.** Let $\delta\ne0$, $0<T\le\infty$ and suppose that $x$ is a bounded solution on $(0,T)$ with $x_+(0)=\delta h_1$. Since $B$ has no component in $\mathbb H_+$, $(A_+x_+)'=-x_+$, so $x_+(t)=\delta e^{-tA_+^{-1}}h_1$ (on $P_n\mathbb H_+$ this is a linear ODE with bounded coefficients). Put
$$E_k(t)=\int e^{-t/a}d\mu_{e_k}(a),\qquad w_n(t)=\int|b|^{-1}e^{-t/|b|}d\mu_{f_n}(b),\qquad\mu_v=\langle E(\cdot)v,v\rangle .$$
The spectral subspaces of the intervals are invariant and mutually orthogonal, so $\langle x(t),e_0\rangle=\delta E_0(t)$, $\langle x(t),e_k\rangle=\delta\eta_kE_k(t)$. Let $0<T_1<T$, $T_1<\infty$. Solving the linear equation for $x_-$ backwards from $T_1$ (on each $P_n\mathbb H_-$ and in the limit), for a.e. $T_1$ and $0<t<T_1$
$$\langle x_-(t),f_n\rangle=\langle e^{-(T_1-t)|A_-|^{-1}}x_-(T_1),f_n\rangle+\int_t^{T_1}w_n(\tau-t)g_n(\tau)d\tau,\qquad g_n(\tau)=\delta^2E_0(\tau)\sum_{k\ge1}M_{nk}\eta_kE_k(\tau).$$
Let $t\to0$. The first term is at most $e^{-T_1/(2|b_n|)}\|x\|_\infty$ in absolute value. $|g_n|\le C\delta^2$, and $\int_{T_1}^\infty w_n\le e^{-T_1/(2|b_n|)}$. Hence
$$\lim_{t\to0}\langle x_-(t),f_n\rangle=\delta^2c_n+r_n,\qquad c_n=\sum_{k\ge1}M_{nk}\eta_km_{nk},\quad m_{nk}=\int_0^\infty w_nE_0E_k\,d\tau,\quad\sum_n|r_n|^2<\infty .$$

**4.3 $(c_n)\notin\ell^2$.** Note $\int_0^\infty w_n=1$, $0<m_{nk}\le1$. Let $k<n$. Then $a_0,a_k\ge16|b_n|$, $E_0E_k\ge e^{-2\tau/a_0-2\tau/a_k}\ge e^{-4\tau/a_k}$, and
$$m_{nk}\ge\int\frac{d\mu_{f_n}(b)}{1+4|b|/a_k}\ge\frac1{1+8|b_n|/a_k}\ge\frac23 .$$
Let $k>n$. Then $a_k\le16^{-(2(k-n)-1)}|b_n|$, $E_k\le e^{-\tau/(2a_k)}$, and
$$m_{nk}\le\int\frac{d\mu_{f_n}(b)}{1+|b|/(2a_k)}\le\frac{4a_k}{|b_n|}\le4^{-(k-n)} .$$
Since $\eta$ is decreasing and positive,
$$c_n\ge\frac23\sum_{k<n}\frac{\eta_k}{n-k}-\sum_{k>n}\frac{\eta_k4^{-(k-n)}}{k-n}\ge\eta_n\Big(\frac23\sum_{j=1}^{n-1}\frac1j-1\Big)\ge\eta_n\Big(\frac23\log n-1\Big),$$
so $c_n\ge\frac{\log n}{3\sqrt n\log(n+1)}\ge\frac1{6\sqrt n}$ for $n\ge e^3$, and $\sum c_n^2=\infty$.

**4.4 Conclusion.** The vectors $f_n$ are orthonormal. By Fatou's lemma and Bessel's inequality
$$\sum_n|\delta^2c_n+r_n|^2\le\liminf_{t\to0}\sum_n|\langle x_-(t),f_n\rangle|^2\le\|x\|_\infty^2<\infty ,$$
while the left side is infinite because $(r_n)\in\ell^2$, $(c_n)\notin\ell^2$ and $\delta\ne0$. So there is no such $x$. $\square$

**4.5 Remarks.** (a) *Numerics.* For $A=\operatorname{diag}(1;2^{-k};-2^{-n})$ (same $B$, $\eta$), $\sum_{n\le N}c_n^2=4.8,\ 11.7,\ 16.6,\ 20.3$ for $N=10,10^2,10^3,10^4$, i.e. it grows like $\log N$, while $\sum\eta_k^2\to3.3$ [numerical]. (b) *Mechanism.* Along the slow mode $e_0$ the equation is $(Ax)'=-x+\delta E_0(t)\,\mathsf Mx$ with a bounded operator $\mathsf M$; the map from $x_+(0)$ to $x_-(0)$ is,
to first order, a triangular truncation of the matrix of $\mathsf M$ with respect to the scales of $A$, and triangular truncation is unbounded on the bounded operators on $\ell^2$. (c) *How many data fail.* For fixed $\delta\ne0$ the set of all $\eta\in\ell^2$ for which $\delta(e_0+\sum\eta_ke_k)$ is the trace of a bounded solution on $(0,\infty)$ is a linear subspace, dense, and the image of a Banach space
under a bounded linear map, so it is of first category, because it is not all of $\ell^2$. (d) *No $C^1$ manifold.* For this $B$ the set of initial values of small bounded solutions is not a $C^1$ manifold tangent to $\mathbb H_+$ at $0$: such a manifold would be a graph over a neighbourhood of $0$ in $\mathbb H_+$. (e) [PZ3, Section 3.2] shows for a bounded $B$ of the same type (a functional times an operator) that
the space $\mathbb H_*$ of the "reverse norm" is not closed under $B$. Theorem B shows that for some bounded $B$ no function space can give a full stable manifold. (f) Here $B(x,x)_+=0$, so $x_+(0)=(x-B(x,x))_+(0)$, and the statement is the same for the trace
$\kappa=(x-\mathcal G(x))_+(0)$ of the main report. (g) What happens for these data: the formulas of 4.2 with $T_1=\infty$ and without the first term define a function $x$ on $(0,\infty)$ that solves the equation and is in $L^2(0,\infty)$ and in $L^\infty(t_0,\infty)$ for every $t_0>0$, with $x_+(0)=\delta h_1$, but $|x_-(t)|\to\infty$ as $t\to0$. (In $L^2$: $T$ is a contraction on
$L^2$. Bounded for $t\ge t_0$: $x_-(t)=g(t)+\int_0^\infty K(\sigma)(g(t+\sigma)-g(t))d\sigma$, $g=B(x,x)$, $K(\sigma)=|A_-|^{-1}e^{-\sigma|A_-|^{-1}}$, $\|K(\sigma)\|\le\frac C\sigma e^{-\sigma/(2\alpha)}$, and $|g(t+\sigma)-g(t)|\le C\sigma/t$ because $|x_+'(t)|\le C/t$. The limit is Fatou's lemma as in 4.4.) So the obstruction is only at $t=0$.

## 5. Proof of the Corollary

(1)⇒(2) is Theorem B. (2)⇒(1): If $\sigma(A)\cap(-\varepsilon,0)=\varnothing$, use Theorem A. If $\sigma(A)\cap(0,\varepsilon)=\varnothing$, then $\operatorname{Ran}A_+^{s-1/2}=\mathbb H_+$ with equivalent norms. By Theorem 3 of the main report ($D\mathcal G(0)=0$, any $s\in(\frac12,1)$) the small $H^s$ solutions are $x=\Psi(\kappa)$, $\kappa\in\mathbb H_+$ small, $\Psi$ of class $C^1$, $\Psi(0)=0$, and
$x_+(0)=\kappa+B(x(0),x(0))_+$, which is a $C^1$ function of $\kappa$ with derivative $I$ at $\kappa=0$. By the inverse function theorem $x_+(0)$ takes all values in a neighbourhood of $0$ in $\mathbb H_+$. $\square$

## 6. Proof of Theorem C

Let $\|\cdot\|$ be the norm of $L^2(\mathbb R;\mathbb H)$, $\Delta_hF=F(\cdot+h)-F$, and let $Z$ be the space of $F\in L^2(\mathbb R;\mathbb H)$ with $|F|_Z=\|F\|+\int_0^\infty\|\Delta_hF\|h^{-3/2}dh<\infty$ (the Besov space $B^{1/2}_{2,1}$, the limiting case $s\to\frac12$ of $H^s$).

(Z1) *$|F|_\infty\le C|F|_Z$, $F\in C_0(\mathbb R)$.* For $|\omega|\in[2^j,2^{j+1}]$ and $h\in[2^{-j-1},2^{-j}]$, $|e^{ih\omega}-1|\ge2\sin\frac14$, so $\int_{2^j\le|\omega|\le2^{j+1}}|\hat F|\le C2^{j/2}\|\Delta_hF\|$. Average over $h\in[2^{-j-1},2^{-j}]$ and sum over $j\in\mathbb Z$: $\int|\hat F|\le C\int_0^\infty\|\Delta_hF\|h^{-3/2}dh$.
(Z2) *$|B(F,G)|_Z\le C|F|_Z|G|_Z$,* by $\|\Delta_hB(F,G)\|\le b(|F|_\infty\|\Delta_hG\|+|G|_\infty\|\Delta_hF\|)$ and (Z1).
(Z3) *$|TF|_Z\le|F|_Z$,* because $T$ is a contraction on $L^2(\mathbb R;\mathbb H)$ that commutes with translations.
(Z4) *The operator $QF=\mathcal E(F|_{(0,\infty)})$ is bounded on $Z$.* It is bounded on $L^2(\mathbb R;\mathbb H)$ and on $H^1(\mathbb R;\mathbb H)$, and $Z=(L^2,H^1)_{1/2,1}$ with equivalent norms (real interpolation).
(Z5) *$c|\kappa|_{\ell^1}\le|\mathcal EU\kappa|_Z\le C|\kappa|_{\ell^1}$ for $\kappa\in\mathbb H_+$.* For a scalar $a\in(0,\alpha]$, $\|\Delta_he^{-|\cdot|/a}\|^2\le\min(h^2/a,4a)$. Let $\kappa_j=E((\alpha2^{-j-1},\alpha2^{-j}])\kappa$. By orthogonality $\|\Delta_h\mathcal EU\kappa_j\|\le C\min(ha_j^{-1/2},a_j^{1/2})|\kappa_j|$, $a_j=\alpha2^{-j}$, and $\int_0^\infty h^{-3/2}\min(ha_j^{-1/2},a_j^{1/2})dh=4$. Sum over $j$;
$\|\mathcal EU\kappa\|\le\alpha^{1/2}|\kappa|$. Conversely $\|\Delta_h\mathcal EU\kappa\|\ge\|\Delta_h\mathcal EU\kappa_j\|\ge ca_j^{1/2}|\kappa_j|$ for $h\in[a_j,2a_j]$; integrate over these $h$ and sum over $j$.

Let $Z_+$ be the space of functions $f$ on $(0,\infty)$ with $|f|_{Z_+}:=|\mathcal Ef|_Z<\infty$. By (Z2)–(Z4), $f\mapsto(T\mathcal Ef)|_{(0,\infty)}$ is bounded on $Z_+$, and $\mathcal EB(f,g)=B(\mathcal Ef,\mathcal Eg)$, so $x\mapsto U\kappa+(T\mathcal EB(x,x))|_{(0,\infty)}$ is a contraction of a small ball of $Z_+$ for small $|\kappa|_{\ell^1}$. The fixed point $x$ is a solution (main report, Lemmas 1, 3(a)), it is
in $C([0,\infty);\mathbb H)$ with $\|x\|_\infty\le C|\kappa|_{\ell^1}$ by (Z1), and it decays exponentially by Lemma 4(iv) of the main report. If $x\in H^1(0,\infty)$, then $B(x,x)$, $T\mathcal EB(x,x)|_{(0,\infty)}$ and $U\kappa$ are in $H^1(0,\infty)$, so $\kappa\in\operatorname{Ran}A_+^{1/2}$ (main report, Lemma 3(b)). $\square$

## 7. Bearing on the sources, literature, open points

*What is answered.* [PZ3] (A. Pogan, K. Zumbrun, J. Math. Anal. Appl. 475 (2019), 190–202, arXiv:1701.04443), Introduction: "It was cited as an interesting open problem in [PZ1] whether there exists a 'full' stable manifold, tangent to the entire linear stable subspace." They construct it if the space $\mathbb H_*$ with the norm $(\int(\sup_t|u_\lambda(t)|)^2d\mu_\lambda)^{1/2}$ is closed under $B$, and show that this can fail. The Corollary
says that for $A$ as in the Boltzmann equation boundedness of $B$ alone is not enough, whatever space one uses, and that for all other $A$ it is enough. It says nothing about the Boltzmann collision operator itself. (For hard spheres, half-space solutions for all small data in weighted $L^\infty$ of the velocity are known: Ukai–Yang–Yu 2003, Golse 2008, Bernhoff–Golse 2021, up to finitely many conditions.) The question of
[NZ, Section 5] is answered by Theorem 1 of the main report; Theorems A and C give more solutions of the same kind.

*Novelty.* Theorem A: for $A\ge0$ classical in substance (fully nonlinear parabolic equations); with a backward part of closed range we did not find it stated, but it is routine. Theorem B and the Corollary: not found in the literature (searches as in the main report, Section 14; no paper citing [PZ3] is recorded in the databases). The unboundedness of triangular truncation is classical. Theorem C: endpoint version of the
main report; new as far as we can tell, routine after it.

*Open.* (1) The exact set of traces for two-sided $A$. In the example of 4.1 with $A=\operatorname{diag}(1;2^{-k};-2^{-n})$ Theorem C needs $\sum|\kappa_k|<\infty$, while Theorem B shows that $\sum|\kappa_k|^2<\infty$ is not enough. For maps of the form $B(x,x)=\ell(x)\mathsf Mx$ a Rademacher–Menshov argument suggests that $\sum(\log k)^2|\kappa_k|^2<\infty$ is the right order [heuristic, not proved].
(2) Theorem A with $0<\|D\mathcal G(0)\|<1$ when $A_-\ne0$ has closed range [not treated].

*Proposed addition to the sheet* (after an audit; LaTeX, macros of the sheet):

```latex
\textbf{Full stable manifold.} Let $\cG(x)=B(x,x)$, $B$ bounded bilinear. For a bounded solution $x$ the weak limit $x_+(0)$ of the $\bH_+$ component
exists. (a) If $\sigma(A)\cap(-\varepsilon,0)=\varnothing$ or $\sigma(A)\cap(0,\varepsilon)=\varnothing$ for some $\varepsilon>0$, then every small $h\in\bH_+$ is the
trace $x_+(0)$ of a bounded solution on $(0,\infty)$ (for $A\ge0$ this is the classical theory of fully nonlinear parabolic equations). (b) If
$\sigma(A)$ accumulates at $0$ from both sides, as for the steady Boltzmann equation, there is a bounded bilinear $B$ such that for arbitrarily small
$h\in\bH_+$ no bounded solution with $x_+(0)=h$ exists, not even on a short interval $(0,T)$. So the ``full'' stable manifold asked for in
\cite{PZ1,PZ3} does not exist for general bounded $B$. \emph{Example:} $A=\operatorname{diag}(1;2^{-k};-2^{-n})_{k,n\ge1}$ with coordinates
$(x_0;p_k;q_n)$, $B(x,x)=x_0\sum_{n}\bigl(\sum_{k\ne n}\frac{p_k}{n-k}\bigr)f_n$ ($f_n$ the $n$-th vector of the negative part),
$h=\delta\bigl(1;\frac1{\sqrt k\log(k+1)}\bigr)$: then $x_0$, $p_k$ are explicit exponentials, and boundedness forces
$q_n(0)=\delta^2\sum_{k\ne n}\frac{1}{(n-k)\sqrt k\log(k+1)}\,\frac{2^n}{2^n+2^k+1}\ge\frac{c\,\delta^2}{\sqrt n}$ for large $n$, which is not in $\ell^2$.
```

*Where to attack.* 4.2 (the limit $t\to0$ for bounded solutions on a finite interval, the remainder $r_n$); 4.3 (the two bounds for $m_{nk}$); Lemma 2 (Hölder bound); Lemma 1 (the limit of $\varphi$ at $0$ under weak convergence of $d$).

## Errata after the audit (21 December 2026)

Required by `audit_hostile_A.md`, Section 9. Theorems A, B, C, the Corollary and their proofs are unchanged (each VALID).

1. (G1) *Section 7, example for the sheet.* $A=\operatorname{diag}(1;2^{-k};-2^{-n})$ is not covered by 4.1–4.3, where consecutive moduli must have ratio at most $\frac1{16}$. The example is correct. Missing line: here $m_{nk}=2^n/(2^n+2^k+1)$, which is $\ge\frac12$ for $k<n$ and $\le2^{-(k-n)}$ for $k>n$; since $\eta$ is decreasing and
   $\sum_{j\ge1}2^{-j}/j=\log2$, $c_n\ge\eta_n(\frac12\sum_{j<n}\frac1j-\log2)\ge\frac1{8\sqrt n}$ for $n\ge16$.
2. (G2) *Section 7, sheet text (b).* Read: "there are a bounded bilinear $B$ and arbitrarily small $h\in\mathbb H_+$ such that no bounded solution with $x_+(0)=h$ exists". This $B$ is not the collision operator; nothing is claimed for the Boltzmann equation itself.
