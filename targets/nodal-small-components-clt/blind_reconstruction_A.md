Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): the number of nodal components of diameter at most $\rho/n$

Started 2026-12-22, 01:06 PT. First version saved 01:28 PT, completed 02:19 PT (§10.3 and §11 added; in §§1–9 only clarifications). Input: `blind_statements_A.md` (md5 2314b349f85306564b16e86b2afad2c7) and nothing else of the target folder.

## Verdict table

| claim | verdict | where |
|---|---|---|
| (a) the limit $b_\rho$ exists and is finite | VALID, proved; moreover $\nu_\rho(T)=\nu_\rho(0)+\frac38b_\rho T^4+O(T^6\log^3\frac1{|T|})$ | §5 |
| (b) $N_\rho=\mathbb EN_\rho+b_\rho h_n+R_n$, $\mathbb ER_n^2\le Cn^2$ | VALID, proved | §§6–8 |
| (c) $\lvert\operatorname{Var}N_\rho-576b_\rho^2n^2\log n\rvert\le Cn^2$ | VALID, proved | §8 |
| (d) CLT with rate $C/\sqrt{\log n}$ and correlation $\to\pm1$ if $b_\rho\ne0$ | VALID, proved | §9 |

No correction is needed. The hypothesis $\rho>2j$ is not used; for $\rho<2j$ the statement is trivially true with $b_\rho=0$ ($N_\rho(f_n)=0$ for large $n$ by Faber–Krahn and the isodiametric inequality).

**Route.** $N_\rho$ is an integral over $\mathbb S^2$ of a bounded local functional. (1) A quantitative stability estimate for the nodal set shows that the local functional is, up to an error $O(e^{-AK})$ in $L^2$ for every $A$, a function of the $2K+1$ lowest angular modes around the point. (2) Scale invariance kills the second chaos. (3) Chaoses of order $\ge6$ have covariances $O((n\sin\beta)^{-5/2})$ at distance $\beta$, which is integrable at scale $1/n$, so they contribute $O(n^2)$. (4) In the fourth chaos the covariance at distance $\beta$ is governed, up to integrable or oscillating terms, by one number, the value of the fourth derivative of the local functional on the plane waves $e^{iy_1},e^{iy_1},e^{-iy_1},e^{-iy_1}$; this number is $24b_\rho$, and for $H_4(f(x))$ it is $24$.

## 0. Conventions

$\rho>0$ is fixed. $C,c>0$ denote constants that depend only on $\rho$ and may change; $C_A$ depends also on $A$. $\lambda=n+\frac12$. $H_4(t)=t^4-6t^2+3$. $\|\cdot\|$ is the norm of $L^2(\mathbb P)$ for random variables.

**Small $n$.** $N_\rho(f_n)$ is at most the number of nodal domains, hence bounded by a number depending on $n$ (Courant), and $\mathbb Eh_n^2<\infty$. So for $2\le n<n_0(\rho)$ (b) and (c) hold after increasing $C$. From now on $n\ge n_0(\rho)$.

**Gaussian space.** $V_n$ = real spherical harmonics of degree $n$ with $\langle f,h\rangle=\frac{2n+1}{4\pi}\int fh\,d\sigma$ (Hermitian on $V_n\otimes\mathbb C$). $k_x=P_n(\langle x,\cdot\rangle)$ is the reproducing kernel, $f_n$ is the standard Gaussian vector of $V_n$. For $\Phi\in L^2$ let $\Pi_q\Phi$ be the projection to the $q$-th Wiener chaos and
$$A_q^\Phi(h_1,\dots,h_q)=\mathbb E\big[\Phi(f):\!\langle f,h_1\rangle\cdots\langle f,h_q\rangle\!:\big],$$
a symmetric $q$-form (extended complex-multilinearly). With $\langle A,B\rangle=\sum A(E_{i_1},\dots,E_{i_q})B(E_{i_1},\dots,E_{i_q})$ over a real orthonormal basis, $\mathbb E[\Pi_q\Phi\,\Pi_q\Psi]=\frac1{q!}\langle A_q^\Phi,A_q^\Psi\rangle$.

## 1. Local modes

Fix $x\in\mathbb S^2$ and an oriented orthonormal frame of $T_x\mathbb S^2$; $(\theta,\varphi)$ are polar coordinates at $x$; $u=|u|e^{i\varphi}\in\mathbb R^2$ are the scaled normal coordinates, $u\mapsto\exp_x(u/n)$. For $0\le m\le n$ put
$$p_m(\theta)=p_{n,m}(\theta)=\Big(\frac{(n+m)!}{(n-m)!}\Big)^{1/2}\frac{\sin^m\theta}{2^mm!}\sum_{j=0}^{n-m}\frac{(m-n)_j(n+m+1)_j}{(m+1)_j\,j!}\sin^{2j}\tfrac\theta2 ,\qquad p_{-m}=p_m,\quad e_m^x=p_m(\theta)e^{im\varphi}.$$
These are the normalised associated Legendre functions: $\{e^x_m\}_{|m|\le n}$ is an orthonormal basis of $V_n\otimes\mathbb C$, $\overline{e_m^x}=e_{-m}^x$, $e_0^x=k_x$, $e_m^x(x)=\mathbf 1[m=0]$. Since $\sum_m|e_m^x(y)|^2=k_y(y)=1$, $|p_m|\le1$. Write $L_m^x(h)=\langle h,e_m^x\rangle$ and $c_m=L^x_m(f_n)$: $f_n=\sum c_me^x_m$, $c_{-m}=\overline{c_m}$, $\mathbb E|c_m|^2=1$, and $c_0,c_1,\dots,c_n$ are independent.

Let $j_m(u)=J_{|m|}(|u|)e^{im\varphi}$, $m\in\mathbb Z$. The random plane wave is $g=\sum_{m\in\mathbb Z}c_mj_m$ (the covariance is $\sum j_m(u)\overline{j_m(v)}=J_0(|u-v|)$). We use **the same $c_m$ for $f_n$ (around $x$) and $g$**.

**Lemma 1.** For $\theta\in(0,\pi)$: $|P_n(\cos\theta)|\le\min(1,C(n\sin\theta)^{-1/2})$, and if $n\sin\theta\ge\frac12$,
$$\Big|P_n(\cos\theta)-\Big(\frac2{\pi\lambda\sin\theta}\Big)^{1/2}\cos\big(\lambda\theta-\tfrac\pi4\big)\Big|\le C(n\sin\theta)^{-3/2}.$$
*Proof* (classical; short proof for completeness). $v=(\sin\theta)^{1/2}P_n(\cos\theta)$ solves $v''+\lambda^2v=-v/(4\sin^2\theta)$. Let $v_0$ be the solution of $v_0''+\lambda^2v_0=0$ with the data of $v$ at $\pi/2$. From $P_n(0)=(-1)^{n/2}2^{-n}\binom n{n/2}$ ($n$ even), $P_n'(0)=nP_{n-1}(0)$ ($n$ odd), the other values being $0$, and $2^{-n}\binom n{n/2}=(\frac2{\pi n})^{1/2}(1+O(\frac1n))$ we get $v_0=(\frac2{\pi\lambda})^{1/2}\cos(\lambda\theta-\frac\pi4)+O(n^{-3/2})$. Duhamel's formula gives for $\theta\le\pi/2$ and $M(\theta)=\sup_{[\theta,\pi/2]}|v|$: $|v-v_0|\le\frac{\cot\theta}{4\lambda}M(\theta)$. If $\lambda\tan\theta\ge\frac12$, then $M\le Cn^{-1/2}+\frac12M$, so $M\le Cn^{-1/2}$ and $|v-v_0|\le Cn^{-3/2}/\sin\theta$. Divide by $(\sin\theta)^{1/2}$. For $\theta>\pi/2$ use $P_n(-t)=(-1)^nP_n(t)$; the main term has the same parity. ∎

**Lemma 2.** For $0\le m\le n^{1/5}$ there is $r_m=r_m(n)\in[0,8m^2+4]$ with $|p_{n,m}(r_m/n)|\ge\frac c{1+m}$; $r_0=0$.
*Proof.* Let $m\ge1$. $v=(\sin\theta)^{1/2}p_m$ solves $v''+\lambda^2v=\frac{m^2-1/4}{\sin^2\theta}v$. Let $v_0=\alpha\cos(\lambda\theta-\psi)$, $\alpha\ge0$, be the solution of $v_0''+\lambda^2v_0=0$ with the data of $v$ at $\pi/2$. By Duhamel, for $\theta\le\pi/2$: $|v-v_0|(\theta)\le\frac{m^2\cot\theta}\lambda\sup_{[\theta,\pi/2]}|v|$. If $\lambda\tan\theta\ge2m^2$ this gives $\sup_{[\theta,\pi/2]}|v|\le2\alpha$. Let $\lambda\tan\theta_*=2m^2$. As $|v(\pi-\theta)|=|v(\theta)|$ and $|p_m|\le1$,
$$\frac1\lambda=\int_0^\pi p_m^2\sin\theta\,d\theta=\int_0^\pi v^2\le4\pi\alpha^2+2\int_0^{\theta_*}\sin\theta\,d\theta\le4\pi\alpha^2+\frac{4m^4}{\lambda^2},$$
so $\alpha^2\ge\frac1{8\pi\lambda}$ when $8m^4\le\lambda$. For $\lambda\theta\in[8m^2,8m^2+\pi]$ we have $|v-v_0|\le\frac{m^2}{8m^2}2\alpha=\frac\alpha4$, and somewhere on this interval $|v_0|=\alpha$. There $|p_m|\ge\frac34\alpha\theta^{-1/2}\ge c(1+m)^{-1}$, and $n\theta\le8m^2+4$. ∎

**Lemma 3.** Let $e_m^n(u)=e_m^x(\exp_x(u/n))$. For $1\le R\le\sqrt n$, $|m|\le n$, $|u|\le R$,
$$|e_m^n(u)|+|j_m(u)|\le\frac{(CR)^{|m|}e^{CR}}{|m|!},\qquad|e_m^n(u)-j_m(u)|\le\frac1n\,\frac{(CR)^{|m|}e^{CR}}{|m|!}\qquad(C\text{ absolute}),$$
also for complex $u\in\mathbb C^2$. Hence for fixed $R$, all partial derivatives of order $\le3$ on the real ball $|u|\le R$ satisfy the same bounds with $C_R^{|m|+1}/|m|!$ and $\frac1nC_R^{|m|+1}/|m|!$.
*Proof.* Let $m\ge0$, $\zeta=u_1+iu_2$, $z=u_1^2+u_2^2$, $S(t)=\sum_k(-t)^k/(2k+1)!$. As $\sin\theta\,e^{i\varphi}=\frac\zeta nS(\frac z{n^2})$ and $(m-n)_j(n+m+1)_j=(-1)^j\prod_{i<j}(n(n+1)-(m+i)(m+i+1))$,
$$e_m^n(u)=\alpha_m\,S\big(\tfrac z{n^2}\big)^m\,\frac{\zeta^m}{2^mm!}\sum_{j=0}^{n-m}\frac{(-1)^j}{j!\,(m+1)_j}\Big(\frac z4\Big)^j\varsigma^j\prod_{i<j}(1-y_i),\quad j_m(u)=\frac{\zeta^m}{2^mm!}\sum_{j\ge0}\frac{(-1)^j}{j!\,(m+1)_j}\Big(\frac z4\Big)^j,$$
with $\alpha_m^2=\prod_{i=1}^m\frac{(n+i)(n-i+1)}{n^2}$, $\varsigma=(1+\frac1n)S(\frac z{4n^2})^2$, $y_i=\frac{(m+i)(m+i+1)}{n(n+1)}\in[0,1]$ for $i<j\le n-m$. For $|u|\le R\le\sqrt n$ the factors $\alpha_m,S^m,\varsigma^j,\prod(1-y_i)$ are bounded by an absolute constant and differ from $1$ by at most $\frac Cn(1+m+j+R)^2$. [E.g. $|\alpha_m-1|\le e^{1/2}\sum_{i\le m}\frac{n+i^2}{n^2}\le\frac{4m^2}n$; $1-\prod(1-y_i)\le\sum y_i\le\frac{j(m+j)^2}{n^2}\le\frac{(m+j)^2}n$.] The terms $j>n-m$ of the second series are bounded by themselves times $\frac{m+j}n$. Since $j!(m+1)_j\ge(j!)^2$ and $\sum_jR^{2j}/(j!)^2\le e^{2R}$, the bounds follow. Derivatives: Cauchy's estimates in a complex neighbourhood. ∎

**Lemma 4 (two-point kernel).** Let $\beta=d(x,y)$, $n\sin\beta\ge1$. Take the frame at $x$ with first axis tangent to the geodesic from $x$ to $y$, and the frame at $y$ with first axis tangent to its continuation. For $|u|,|v|\le n$ let $z=\exp_x(u/n)$, $w=\exp_y(v/n)$, $s=1+|u|+|v|$, $A_\beta=(\frac2{\pi\lambda\sin\beta})^{1/2}\le1$. Then
$$|P_n(\langle z,w\rangle)|\le\frac{Cs}{(n\sin\beta)^{1/2}},\qquad\Big|P_n(\langle z,w\rangle)-A_\beta\cos\big(\lambda\beta-\tfrac\pi4-u_1+v_1\big)\Big|\le\frac{Cs^2}{(n\sin\beta)^{3/2}} .$$
*Proof.* If $|u|+|v|\ge\frac14n\sin\beta$, both right sides are $\ge c$ and the left sides are $\le2$. Otherwise let $D(t)=d(\exp_x(tu/n),\exp_y(tv/n))$, $0\le t\le1$. Then $\sin D(t)\ge\frac34\sin\beta$, $D'(0)=\frac{v_1-u_1}n$, and by the second variation formula on the sphere ($D''=\frac{(a^2+b^2)\cos D-2ab}{\sin D}$, $a,b$ the components of the two velocities normal to the geodesic) $|D''|\le\frac{(|u|+|v|)^2}{n^2\sin D}$. So $\lambda D(1)=\lambda\beta+v_1-u_1+O(\frac{s^2}{n\sin\beta})$ and $A_{D(1)}=A_\beta(1+O(\frac s{n\sin\beta}))$. Apply Lemma 1 at $\theta=D(1)$. ∎

**Extraction functionals.** For $1\le|m|\le n^{1/5}$ and a bounded function $h$ on $\mathbb S^2$ (or on a disc) put
$$\tilde L_m^x(h)=\frac1{2\pi\,p_{|m|}(r_{|m|}/n)}\int_0^{2\pi}h\big(\exp_x(\tfrac1nr_{|m|}e^{i\varphi})\big)e^{-im\varphi}d\varphi,\qquad\tilde L^x_0(h)=h(x).$$
On $V_n\otimes\mathbb C$ we have $\tilde L^x_m=L^x_m$, and $|\tilde L_m^x(h)|\le C(1+|m|)\sup_{|u|=r_{|m|}}|h|$. Applied to plane waves (in the coordinates $u$),
$$\omega_m^\pm:=\tilde L_m^x(e^{\pm iu_1})=\frac{(\pm i)^{|m|}J_{|m|}(r_{|m|})}{p_{|m|}(r_{|m|}/n)}\ (m\ne0),\quad\omega_0^\pm=1,\qquad|\omega_m^\pm|\le C(1+|m|).\tag{1.1}$$
Let $\kappa_{mm'}(x,y)=\sum_iL^x_m(E_i)L^y_{m'}(E_i)$ ($E_i$ a real orthonormal basis of $V_n$). As $\sum_iE_i(z)E_i(w)=P_n(\langle z,w\rangle)$,
$$\kappa_{mm'}(x,y)=(\tilde L_m^x)_{(z)}(\tilde L_{m'}^y)_{(w)}P_n(\langle z,w\rangle)\qquad(|m|,|m'|\le n^{1/5}).\tag{1.2}$$
By Lemma 4, for $n\sin\beta\ge1$ and with $P=(1+|m|+|m'|)^6$,
$$|\kappa_{mm'}|\le\frac{CP}{(n\sin\beta)^{1/2}},\qquad\Big|\kappa_{mm'}-\tfrac12A_\beta\sum_{\varepsilon=\pm}e^{i\varepsilon(\lambda\beta-\pi/4)}\omega_m^{-\varepsilon}\omega_{m'}^{\varepsilon}\Big|\le\frac{CP}{(n\sin\beta)^{3/2}} .\tag{1.3}$$

## 2. The local functional

$R:=\rho+4$, $B_r=\{|u|<r\}\subset\mathbb R^2$. For $n_0\le n\le\infty$ let $\mathsf g_n=dr^2+n^2\sin^2(r/n)d\varphi^2$ on $B_{R+1}$ ($\mathsf g_\infty$ Euclidean), $d_n$, $\mathrm{area}_n$, $\mathrm{diam}_n$ the corresponding quantities; $\mathsf g_n-\mathsf g_\infty=O(n^{-2})$ with derivatives. $\mathcal H_n$ is the set of real solutions of $\Delta_{\mathsf g_n}U+(1+\frac1n)U=0$ in a neighbourhood of $\bar B_R$ ($\frac1\infty=0$). For $f\in V_n$, $\hat f^x(u)=f(\exp_x(u/n))$ belongs to $\mathcal H_n$.

$U\in\mathcal H_n$ is *regular* if $\nabla U\ne0$ on $\{U=0\}\cap\bar B_R$. For regular $U$ put
$$\mathcal F_n(U)=\sum_\gamma\frac1{\mathrm{area}_n(\mathrm{int}\,\gamma)},$$
the sum over the connected components $\gamma$ of $\{U=0\}\cap B_R$ that are closed curves with $0\in\mathrm{int}\,\gamma$ and $\mathrm{diam}_n\gamma\le\rho$. For non-regular $U$ put $\mathcal F_n(U)=0$.

(2.1) *Such $\gamma$ lie in $\bar B_\rho$.* For $p\in\gamma$ let $p'$ be the first point of $\gamma$ on the ray from $0$ opposite to $p$ (it exists because $0\in\mathrm{int}\,\gamma$). The segment through $0$ is a minimal geodesic, so $|p|\le|p|+|p'|=d_n(p,p')\le\rho$.

(2.2) *$0\le\mathcal F_n(U)\le C$ for all $U\in\mathcal H_n$.* Let $\Omega_\gamma\subset\mathrm{int}\,\gamma$ be the component of $\{U\ne0\}$ adjacent to $\gamma$ from inside. $U|_{\Omega_\gamma}\in H^1_0(\Omega_\gamma)$, so $\Omega_\gamma$ has a Dirichlet eigenvalue $1+\frac1n\le2$ for $\mathsf g_n$, which is comparable with the Euclidean metric; by the Faber–Krahn inequality $\mathrm{area}_n(\Omega_\gamma)\ge c$. The sets $\Omega_\gamma$ are pairwise disjoint [if $\Omega_\gamma=\Omega_{\gamma'}$, then each of $\gamma,\gamma'$ lies inside the other] and contained in $\bar B_\rho$. So there are at most $C$ of them, and each term is at most $1/c$.

(2.3) *For almost every $f\in V_n$:* $N_\rho(f)=\int_{\mathbb S^2}F_x\,d\sigma(x)$ with $F_x=F_x(f)=n^2\mathcal F_n(\hat f^x)$. Indeed a component $\gamma$ of $\{f=0\}$ of diameter $\le\rho/n$ contributes to $F_x$ the amount $\mathbf 1[x\in\mathrm{int}\,\gamma]/\sigma(\mathrm{int}\,\gamma)$. By (2.2), $0\le F_x\le Cn^2$.

(2.4) $\mathcal F_n$ does not depend on the frame, $\mathcal F_n(tU)=\mathcal F_n(U)$ for $t\neq0$, and $F_{Qx}(f\circ Q^{-1})=F_x(f)$ for $Q\in SO(3)$.

(2.5) $\nu_\rho(T)=\mathbb E\mathcal F_\infty(g+Th_\varphi)$, $h_\varphi(y)=\cos(y_1+\varphi)$, with $\varphi$ uniform. By stationarity $\mathbb E\int_{[0,L]^2}\mathcal F_\infty(U(\cdot+y))dy=L^2\,\mathbb E\mathcal F_\infty(U)$, and the integral differs from the number of components of diameter $\le\rho$ in $[0,L]^2$ by at most the number of those that meet the $\rho$-neighbourhood of the boundary, which is $\le CL$ by the area bound in (2.2).

## 3. Stability

For $p\ne q$ in $B_R$ let $\tau_n(p,q)$ be the unit vector at $p$ orthogonal to the $\mathsf g_n$-geodesic from $p$ to $q$.

**Lemma 5 (deterministic).** Let $n,n'\in[n_0,\infty]$, $U\in\mathcal H_n$, $V\in\mathcal H_{n'}$, $0<\varepsilon\le\varepsilon_0(\rho)$, and either $n=n'$ or $\min(n,n')\ge\varepsilon^{-4}$. Assume
(S0) $\|U\|_{C^2(\bar B_R)}\le M:=\varepsilon^{-1/8}$, $\|U-V\|_{C^1(\bar B_R)}\le\varepsilon^4$;
(S1) at every point of $\bar B_R$: $|U|>\varepsilon$ or $|\nabla U|>\varepsilon$;
(S2) $|U(0)|>\varepsilon$;
(S3) there are no $p,q\in\bar B_{R-1}$ with $|d_n(p,q)-\rho|\le\varepsilon$, $U(p)=U(q)=0$, $\partial_{\tau_n(p,q)}U(p)=0$, $\partial_{\tau_n(q,p)}U(q)=0$.
Then $|\mathcal F_n(U)-\mathcal F_{n'}(V)|\le C\varepsilon^{1/2}$.

*Proof.* Let $U_t=(1-t)U+tV$. If $U_t(u)=0$, then $|U(u)|\le\varepsilon^4<\varepsilon$, so $|\nabla U_t(u)|\ge\varepsilon-\varepsilon^4\ge\varepsilon/2$. In particular $U,V$ are regular. The field $X_t=-(V-U)\nabla U_t/|\nabla U_t|^2$ is $C^1$ near $\{U_t=0\}$, its flow preserves $\{(t,u):U_t(u)=0\}$, and $|X_t|\le2\varepsilon^3=:\eta$ there. So the flow carries each closed component $\gamma\subset B_{R-1/2}$ of $\{U=0\}$ by an isotopy $\gamma^t$ with displacement $\le\eta$ to a closed component $\gamma^1$ of $\{V=0\}$, and the backward flow is the inverse.
*Diameter.* If $\gamma\subset B_{R-1}$ is a closed component of $\{U=0\}$ and $d_n(p,q)=\mathrm{diam}_n\gamma$, $p,q\in\gamma$, then by the first variation formula $\gamma$ is orthogonal to the geodesic $pq$ at $p$ and at $q$. So $\partial_\tau U$ vanishes at $p$ and $q$, and by (S3) $|\mathrm{diam}_n\gamma-\rho|>\varepsilon$. Since $|\mathrm{diam}_{n'}\gamma^1-\mathrm{diam}_n\gamma|\le C(\eta+\varepsilon^8)<\varepsilon$, we have $\mathrm{diam}_n\gamma\le\rho\iff\mathrm{diam}_{n'}\gamma^1\le\rho$.
*Position.* $|U_t(0)|>\varepsilon-\varepsilon^4>0$, so no $\gamma^t$ passes through $0$: $0\in\mathrm{int}\,\gamma\iff0\in\mathrm{int}\,\gamma^1$.
By (2.1) the curves that count for $U$ and for $V$ lie in $\bar B_\rho$; so they correspond to each other bijectively.
*Area.* $\mathrm{int}\,\gamma\,\triangle\,\mathrm{int}\,\gamma^1$ lies in the $\eta$-neighbourhood $\mathcal N$ of $\gamma$, where $|U|\le CM\eta\le\varepsilon$ and hence $|\nabla U|>\varepsilon$. Divide the plane into squares $Q$ of side $s=c\varepsilon/M$. If $Q$ meets $\mathcal N$, then one partial derivative $\partial_iU$ has constant sign and absolute value $\ge\varepsilon/3$ on $Q$, so $|\mathcal N\cap Q|\le s\cdot\frac{CM\eta}\varepsilon$. There are $\le Cs^{-2}$ squares: $|\mathcal N|\le\frac{CM\eta}{s\varepsilon}\le CM^2\eta\varepsilon^{-2}\le C\varepsilon^{3/4}$. Also $|\mathrm{area}_n-\mathrm{area}_{n'}|\le C\varepsilon^8$ on $B_R$ if $n\neq n'$.
Since the areas are $\ge c$ and the number of curves is $\le C$, the claim follows. ∎

**Lemma 6 (probability).** Let $U=\hat f_n^x$ ($n_0\le n<\infty$) or $U=g+Th_\varphi$ with fixed $|T|\le1$, $\varphi$ ($n=\infty$). For $0<\varepsilon\le1$, the probability that at least one of the four conditions $\|U\|_{C^2(\bar B_R)}\le\varepsilon^{-1/8}$, (S1), (S2), (S3) fails is at most $C\varepsilon^{1/2}$.

*Proof.* By Lemma 3, $\|\hat f^x_n\|_{C^2(\bar B_R)},\|g\|_{C^2(\bar B_R)}\le\Xi:=\sum_m|c_m|\frac{C^{|m|+1}}{|m|!}$, which has all moments; so $\mathbb P(\|U\|_{C^2}>\varepsilon^{-1/8})\le C\varepsilon^{1/2}$ (fourth moment). Below assume $\|U\|_{C^2}\le M=\varepsilon^{-1/8}$.
*Covariances.* Under the coupling, $\mathbb E|\partial^\alpha(\hat f_n^x-g)(u)|^2\le Cn^{-2}$ for $|\alpha|\le1$, $|u|\le R$, by Lemma 3. The vector $(g(y),\nabla g(y))$ has covariance $\mathrm{diag}(1,\frac12,\frac12)$. For $t=|p-q|>0$ and $\tau\perp p-q$ the vector $W=(g(p),g(q),\partial_\tau g(p),\partial_\tau g(q))$ is non-degenerate: by the spectral representation
$$\operatorname{Var}\big(a_1g(p)+a_2g(q)+a_3\partial_\tau g(p)+a_4\partial_\tau g(q)\big)=\frac1{2\pi}\int_0^{2\pi}\big|a_1+a_2e^{it\cos\phi}+i\sin\phi\,(a_3+a_4e^{it\cos\phi})\big|^2d\phi,$$
and if this is $0$, replacing $\phi$ by $-\phi$ gives $a_1+a_2e^{it\cos\phi}\equiv0\equiv a_3+a_4e^{it\cos\phi}$, so $a=0$. By compactness and for $n\ge n_0$ the smallest eigenvalues of all these covariance matrices, for $\hat f_n^x$ and for $g$, with $y\in\bar B_R$ and $\frac\rho2\le d_n(p,q)\le2\rho$, are $\ge c$. So the densities of these vectors are $\le C$, also after adding a deterministic function.
*(S1).* Take an $\varepsilon$-net of $\bar B_R$ with $\le C\varepsilon^{-2}$ points. If (S1) fails, then at some net point $|U|\le3\varepsilon$ and $|\nabla U|\le CM\varepsilon$. The probability is $\le C\varepsilon^{-2}\cdot\varepsilon(M\varepsilon)^2=C\varepsilon^{3/4}$.
*(S2).* $\mathbb P(|U(0)|\le\varepsilon)\le\varepsilon$.
*(S3).* $\{(p,q)\in\bar B_{R-1}^2:|d_n(p,q)-\rho|\le\varepsilon\}$ is covered by $C\varepsilon^{-3}$ balls of radius $\varepsilon$ with centres in it. If (S3) fails, then at one of the centres $(p',q')$ all four numbers $U(p'),U(q'),\partial_{\tau_n(p',q')}U(p'),\partial_{\tau_n(q',p')}U(q')$ are $\le CM\varepsilon$ in absolute value ($\tau_n$ is Lipschitz for $d_n\ge\rho/2$). The probability is $\le C\varepsilon^{-3}(M\varepsilon)^4=C\varepsilon^{1/2}$. ∎

**Lemma 7.** Let $U$ be as in Lemma 6, $V$ a random element of $\mathcal H_{n'}$ on the same probability space, $0<\varepsilon\le1$, $n=n'$ or $\min(n,n')\ge\varepsilon^{-4}$, and $\mathbb P(\|U-V\|_{C^1(\bar B_R)}>\varepsilon^4)\le C\varepsilon^{1/2}$. Then $\mathbb E|\mathcal F_n(U)-\mathcal F_{n'}(V)|^2\le C\varepsilon^{1/2}$. (Lemmas 5, 6 and (2.2).) ∎

## 4. Truncation in the angular modes

For $K\ge0$ let $P_K^xf=\sum_{|m|\le K}c_me_m^x$, and in the plane $P_K(\sum c_mj_m)=\sum_{|m|\le K}c_mj_m$.

**Lemma 8.** For every $A$ there is $C_A$ such that for all $K\ge0$, $n_0\le n<\infty$, $|T|\le1$ and $\varphi$:
$$\|\mathcal F_n(\hat f_n^x)-\mathcal F_n(\widehat{P_K^xf_n}^x)\|\le C_Ae^{-AK},\qquad\|\mathcal F_\infty(g+Th_\varphi)-\mathcal F_\infty(P_K(g+Th_\varphi))\|\le C_Ae^{-AK},$$
$$\|\mathcal F_n(\hat f^x_n)-\mathcal F_\infty(g)\|\le Cn^{-1/32}\quad\text{(same }c_m).$$
*Proof.* $h_\varphi=\sum_mh_mj_m$ with $|h_m|\le1$ (see §5). By Lemma 3 the $C^1(\bar B_R)$ distance in the first two cases is $\le\sum_{|m|>K}(|c_m|+1)\frac{C^{|m|+1}}{|m|!}$, with mean $\le\delta_K$, where $\delta_K$ decays faster than every exponential. If $\delta_K<1$, apply Lemma 7 with $\varepsilon=\delta_K^{1/8}$ (Markov: probability $\le\delta_K^{1/2}\le\varepsilon^{1/2}$); the square of the norm is $\le C\delta_K^{1/16}$. In the third case the distance is $\le\frac1n\Xi'$ with $\mathbb E\Xi'\le C$; take $\varepsilon=n^{-1/8}$. ∎

For $n_0\le n\le\infty$, $U_n=\hat f_n^x$, $U_\infty=g$, $\mathbf m=(m_1,\dots,m_q)$, let
$$a_{\mathbf m}(n)=\mathbb E\big[\mathcal F_n(U_n):\!\overline{c_{m_1}}\cdots\overline{c_{m_q}}\!:\big].$$
For real $h$, $\langle f,h\rangle=\sum_m\overline{c_m}L_m^x(h)$; so $A_q^{F_x}(h_1,\dots,h_q)=n^2\sum_{\mathbf m}a_{\mathbf m}(n)\prod_jL^x_{m_j}(h_j)$.

**Lemma 9.** (i) $|a_{\mathbf m}(n)|\le C_{A,q}e^{-A\max|m_j|}$. (ii) $|a_{\mathbf m}(n)-a_{\mathbf m}(\infty)|\le C_qn^{-1/32}$. (iii) $a_{\mathbf m}(n)=0$ unless $\sum m_j=0$. (iv) $a_{\mathbf m}(n)=0$ for odd $q$. (v) $\sum_ma_{(m,-m)}(\infty)=0$.
*Proof.* $\mathbb E|{:}c_{m_1}\cdots c_{m_q}{:}|^2\le q!$. (i) For $\mathbf m=0$ use (2.2). Otherwise let $K=\max|m_j|-1\ge0$. $\mathcal F_n(P_KU_n)$ is a function of $(c_m)_{|m|\le K}$, and the Wick product contains a factor independent of these variables; so it is orthogonal to $\mathcal F_n(P_KU_n)$. Use Lemma 8. (ii) Lemma 8. (iii) A rotation about $x$ (about $0$ in the plane) multiplies $c_m$ by $e^{im\alpha}$ and preserves the law and $\mathcal F_n$. (iv) $\mathcal F_n(-U)=\mathcal F_n(U)$. (v) $\mathcal F_\infty(P_Kg)$ is a function of the standard Gaussian vector $(c_m)_{|m|\le K}\in\mathbb R^{2K+1}$, homogeneous of degree $0$; so it is independent of its norm, and $\mathbb E[\mathcal F_\infty(P_Kg)\sum_{|m|\le K}(|c_m|^2-1)]=0$. As ${:}\overline{c_m}\,\overline{c_{-m}}{:}=|c_m|^2-1$, Lemma 8 gives $|\sum_{|m|\le K}a_{(m,-m)}(\infty)|\le(2K+1)C_Ae^{-AK}\to0$. ∎

## 5. Proof of (a)

Let $\mathsf w(y)=e^{iy_1}=\sum_{m\in\mathbb Z}i^{|m|}j_m(y)$ (Jacobi–Anger), $\overline{\mathsf w}=\sum_m(-i)^{|m|}j_m$, $h_\varphi=\frac12(e^{i\varphi}\mathsf w+e^{-i\varphi}\overline{\mathsf w})=\sum h_mj_m$, $|h_m|\le1$. For $h^k=\sum_mh^k_mj_m$ with bounded coefficients put $\mathcal A_q(h^1,\dots,h^q)=\sum_{\mathbf m}a_{\mathbf m}(\infty)\prod_kh^k_{m_k}$ (absolutely convergent by Lemma 9(i)).

**Claim.** For $0<|T|\le\frac12$, uniformly in $\varphi$: $\mathbb E\mathcal F_\infty(g+Th_\varphi)=\sum_{q=0}^5\frac{T^q}{q!}\mathcal A_q(h_\varphi,\dots,h_\varphi)+O(T^6\log^3\frac1{|T|})$.
*Proof.* Let $K=\lceil\log\frac1{|T|}\rceil$. By Lemma 8 with $A=7$ we may replace $g+Th_\varphi$ by $P_Kg+TP_Kh_\varphi$ with error $O(T^6)$. The Cameron–Martin formula in $\mathbb R^{2K+1}$ gives
$$\mathbb E\mathcal F_\infty(P_Kg+TP_Kh_\varphi)=\mathbb E\big[\mathcal F_\infty(P_Kg)\,e^{T\ell-T^2s^2/2}\big]=\sum_{q\ge0}\frac{T^q}{q!}\mathbb E[\mathcal F_\infty(P_Kg):\!\ell^q\!:],\quad\ell=\sum_{|m|\le K}\overline{c_m}h_m,\ s^2=\sum_{|m|\le K}|h_m|^2\le2K+1.$$
As $\|{:}\ell^q{:}\|^2=q!s^{2q}$ and $T^2s^2\le C$, the terms $q\ge6$ contribute $O((|T|s)^6)=O(T^6\log^3\frac1{|T|})$. For $q\le5$, by Lemmas 8 and 9(i) with $A=7$, $\mathbb E[\mathcal F_\infty(P_Kg):\!\ell^q\!:]=\mathcal A_q(h_\varphi,\dots,h_\varphi)+O((2K+1)^5e^{-7K})$. ∎

Average over $\varphi$. Odd $q$ give $0$ (Lemma 9(iv)). For $q=2$, by Lemma 9(iii),(v) the average is $\frac12\mathcal A_2(\mathsf w,\overline{\mathsf w})=\frac12\sum_ma_{(m,-m)}(\infty)\,i^{|m|}(-i)^{|m|}=\frac12\sum_ma_{(m,-m)}(\infty)=0$. For $q=4$ it is $\frac1{16}\binom42\mathcal A_4(\mathsf w,\mathsf w,\overline{\mathsf w},\overline{\mathsf w})$. With (2.5):
$$\nu_\rho(T)=\nu_\rho(0)+\frac{T^4}{64}\mathcal A_4(\mathsf w,\mathsf w,\overline{\mathsf w},\overline{\mathsf w})+O\big(T^6\log^3\tfrac1{|T|}\big).$$
This proves (a), and
$$b_\rho=\tfrac1{24}\,\mathcal A_4(\mathsf w,\mathsf w,\overline{\mathsf w},\overline{\mathsf w})=\tfrac1{24}\sum_{\mathbf m}a_{\mathbf m}(\infty)\,i^{|m_1|+|m_2|}(-i)^{|m_3|+|m_4|}.\qquad∎\tag{5.1}$$

## 6. The chaoses of order $\ne4$

$N=N_\rho(f_n)=\int F_xd\sigma(x)$, so $\Pi_qN=\int\Pi_qF_x\,d\sigma(x)$.

**6.1.** $\Pi_qN=0$ for odd $q$, because $N(-f)=N(f)$. $\Pi_2N=0$: $A_2^N$ is an $SO(3)$-invariant symmetric bilinear form on $V_n$, and $V_n\otimes\mathbb C$ is irreducible, so $A^N_2=t\langle\cdot,\cdot\rangle$ with $(2n+1)t=\mathbb E[N(\|f_n\|^2-(2n+1))]$. $N(f)$ depends only on $f/\|f\|$, which is independent of $\|f\|$. So $t=0$.

**6.2 Lemma 10.** Let $H_1,H_2\subset V_n$ be subspaces, $\Phi_i\in L^2$ a function of the orthogonal projection of $f_n$ to $H_i$, and $r=\sup\{|\langle h_1,h_2\rangle|:h_i\in H_i,\|h_i\|=1\}$. Then $|\mathbb E[\Pi_q\Phi_1\Pi_q\Phi_2]|\le r^q\|\Pi_q\Phi_1\|\|\Pi_q\Phi_2\|$.
*Proof.* $A_q^{\Phi_i}\in H_i^{\otimes q}$, and the $q$-th tensor power of the orthogonal projection $H_2\to H_1$ has norm $r^q$. ∎

**6.3 Proposition.** $\mathbb E\big(\sum_{q\ge6}\Pi_qN\big)^2\le Cn^2$.
*Proof.* Let $G_x=\sum_{q\ge6}\Pi_qF_x$ and, for $K\ge0$, $F_x^K=F_x(P^x_Kf_n)$, $G_x^K=\sum_{q\ge6}\Pi_qF^K_x$. All these variables have norm $\le Cn^2$, and $\|G_x-G_x^K\|\le\|F_x-F_x^K\|\le Cn^2e^{-3K}$ (Lemma 8). Let $\beta=d(x,y)$ and $n\sin\beta\ge1$. Choose $K=\lceil\log(2+n\sin\beta)\rceil\le n^{1/5}$. $F_x^K$ depends only on the projection of $f_n$ to the real span of $\{e^x_m\}_{|m|\le K}$. Since $|\kappa_{mm'}(x,y)|=|\langle e^y_{-m'},e^x_m\rangle|$, by (1.3) the number $r$ of Lemma 10 for $x,y$ is at most $(2K+1)\max_{|m|,|m'|\le K}|\kappa_{mm'}|\le C(1+K)^7(n\sin\beta)^{-1/2}$, and $r\le1$. So
$$|\mathbb EG_xG_y|\le\sum_{q\ge6}r^q\|\Pi_qF_x^K\|\|\Pi_qF_y^K\|+Cn^4e^{-3K}\le Cn^4\big(r^6+(n\sin\beta)^{-3}\big)\le Cn^4(n\sin\beta)^{-5/2}.$$
For $n\sin\beta<1$ use $|\mathbb EG_xG_y|\le Cn^4$. Hence $\iint\mathbb EG_xG_y\,d\sigma d\sigma\le Cn^4\int_0^\pi\min(1,(n\sin\beta)^{-5/2})\sin\beta\,d\beta\le Cn^2$. ∎

## 7. The fourth chaos

$A_4^{H_4(f(x))}=24\,(L_0^x)^{\otimes4}$, because $h(x)=L_0^x(h)$. So
$$A_4^{N-b_\rho h_n}=n^2\int B^x\,d\sigma(x),\qquad B^x=\sum_{\mathbf m}b_{\mathbf m}L^x_{m_1}\otimes\cdots\otimes L^x_{m_4},\qquad b_{\mathbf m}=a_{\mathbf m}(n)-24b_\rho\big(1+\tfrac1n\big)\mathbf 1[\mathbf m=0].$$

**Lemma 11.** Let $(b_{\mathbf m}),(b'_{\mathbf m})$, $\mathbf m\in\{-n,\dots,n\}^4$, be symmetric in the four indices, zero unless $\sum m_j=0$, and $\le C_Ae^{-A\max|m_j|}$ in absolute value for every $A$. Let $B^x,B'^x$ be the corresponding forms (they do not depend on the frames) and
$$q_n(b)=\sum_{|m_j|\le n^{1/5}}b_{\mathbf m}\,\omega^+_{m_1}\omega^+_{m_2}\omega^-_{m_3}\omega^-_{m_4}.$$
Then $\big|\iint\langle B^x,B'^y\rangle d\sigma(x)d\sigma(y)\big|\le\frac C{n^2}\big(1+|q_n(b)q_n(b')|\log n\big)$.

*Proof.* $|\langle B^x,B'^y\rangle|\le(\sum|b_{\mathbf m}|^2)^{1/2}(\sum|b'_{\mathbf m}|^2)^{1/2}\le C$; the pairs with $n\sin\beta<1$ (near the diagonal and near the antipodal pairs) contribute $O(n^{-2})$. Let $n\sin\beta\ge1$. Terms with $\max|m_j|>n^{1/5}$ can be dropped (error $O(n^{-10})$). For the rest, with the frames of Lemma 4,
$$\langle B^x,B'^y\rangle=\sum_{\mathbf m,\mathbf m'}b_{\mathbf m}b'_{\mathbf m'}\prod_{j=1}^4\kappa_{m_jm'_j}(x,y).$$
Insert (1.3). The product of the four main terms differs from the product of the $\kappa$'s by $O(P(\mathbf m,\mathbf m')(n\sin\beta)^{-3})$ with a polynomial $P$. Since $\sum|b_{\mathbf m}||b'_{\mathbf m'}|P<\infty$ uniformly in $n$,
$$\langle B^x,B'^y\rangle=\frac{A_\beta^4}{16}\sum_{\varepsilon\in\{\pm\}^4}e^{i(\varepsilon_1+\dots+\varepsilon_4)(\lambda\beta-\pi/4)}\mathcal B(-\varepsilon)\mathcal B'(\varepsilon)+O((n\sin\beta)^{-3}),\qquad\mathcal B(\varepsilon)=\sum_{\mathbf m}b_{\mathbf m}\prod_j\omega_{m_j}^{\varepsilon_j},$$
and $|\mathcal B|,|\mathcal B'|\le C$. Integrate over $y$: $d\sigma(y)=\sin\beta\,d\beta\,d\varphi$, $A_\beta^4\sin\beta=\frac4{\pi^2\lambda^2\sin\beta}$. The error gives $\int_{n\sin\beta\ge1}(n\sin\beta)^{-3}\sin\beta\,d\beta\le Cn^{-2}$. If $k=\sum\varepsilon_j\ne0$, one integration by parts gives $|\int_{n\sin\beta\ge1}\frac{e^{ik\lambda\beta}}{\sin\beta}d\beta|\le\frac C\lambda\big(n+\int_{n\sin\beta\ge1}\frac{|\cos\beta|}{\sin^2\beta}d\beta\big)\le C$; so these terms are $O(n^{-2})$. If $\sum\varepsilon_j=0$, then by symmetry $\mathcal B(\pm\varepsilon)=q_n(b)$, $\mathcal B'(\varepsilon)=q_n(b')$, and $\int_{n\sin\beta\ge1}\frac{d\beta}{\sin\beta}\le C\log n$. ∎

**Lemma 12.** For $b_{\mathbf m}$ as above, $|q_n(b)|\le C(\log n)^{-2}$.
*Proof.* Let $M=\lfloor(\log n)^{1/4}\rfloor$. For $|m|\le M$, $r_{|m|}\le8M^2+4\le12(\log n)^{1/2}+4$, and Lemma 3 gives $|p_{|m|}(r_{|m|}/n)-J_{|m|}(r_{|m|})|\le\frac1n\exp\big(C(\log n)^{1/2}\big)\le n^{-1/2}$. With Lemma 2, $|\omega_m^\pm-(\pm i)^{|m|}|\le C(1+M)n^{-1/2}$. So by Lemma 9(ii)
$$\sum_{|m_j|\le M}a_{\mathbf m}(n)\omega^+_{m_1}\omega^+_{m_2}\omega^-_{m_3}\omega^-_{m_4}=\sum_{|m_j|\le M}a_{\mathbf m}(\infty)i^{|m_1|+|m_2|}(-i)^{|m_3|+|m_4|}+O(n^{-1/40}).$$
By Lemma 9(i) and (1.1) the terms with $\max|m_j|>M$ contribute at most $C_Ae^{-AM/2}\le C(\log n)^{-2}$ to both sides. By (5.1) the full sum on the right is $24b_\rho$, and $\omega_0^\pm=1$. ∎

**7.1 Proposition.** $\|\Pi_4N-b_\rho h_n\|^2\le Cn^2$ and $|\mathbb E[(\Pi_4N-b_\rho h_n)h_n]|\le Cn^2$.
*Proof.* The first number is $\frac{n^4}{24}\iint\langle B^x,B^y\rangle\le Cn^2(1+(\log n)^{-4}\log n)$. The second is $\frac{n^4}{24}\iint\langle B^x,B'^y\rangle$ with $b'_{\mathbf m}=24(1+\frac1n)\mathbf 1[\mathbf m=0]$, $q_n(b')=24(1+\frac1n)$, so it is $\le Cn^2(1+(\log n)^{-2}\log n)$. ∎

## 8. Proof of (b) and (c)

(b): by 6.1, $R_n=N-\mathbb EN-b_\rho h_n=(\Pi_4N-b_\rho h_n)+\sum_{q\ge6}\Pi_qN$, and $\mathbb ER_n^2\le Cn^2$ by 7.1 and 6.3. ∎

**Variance of $h_n$.** $\mathbb E[H_4(f(x))H_4(f(y))]=24P_n(\langle x,y\rangle)^4$, so $\mathbb Eh_n^2=24n^2(n+1)^2\cdot4\pi\cdot2\pi\int_0^\pi P_n(\cos\beta)^4\sin\beta\,d\beta$. By Lemma 1 and $\cos^4=\frac38+\frac12\cos2(\cdot)+\frac18\cos4(\cdot)$, with the same treatment of the oscillating terms as in Lemma 11,
$$\int_0^\pi P_n^4\sin\beta\,d\beta=\frac4{\pi^2\lambda^2}\cdot\frac38\int_{n\sin\beta\ge1}\frac{d\beta}{\sin\beta}+O(n^{-2})=\frac{3\log n}{\pi^2n^2}+O(n^{-2}),\qquad\mathbb Eh_n^2=576\,n^2\log n+O(n^2).\tag{8.1}$$

(c): $\operatorname{Var}N=b_\rho^2\mathbb Eh_n^2+2b_\rho\mathbb E[h_nR_n]+\mathbb ER_n^2$. Since $h_n$ is in the fourth chaos, $\mathbb E[h_nR_n]=\mathbb E[h_n(\Pi_4N-b_\rho h_n)]=O(n^2)$ by 7.1. (Cauchy–Schwarz would give only $O(n^2\sqrt{\log n})$; the second half of 7.1 is needed.) ∎

## 9. Proof of (d)

**9.1 CLT for $h_n$.** *The Wasserstein distance of $h_n/\|h_n\|$ to $N(0,1)$ is $\le C/\log n$.*
For $F$ in the $q$-th chaos with $\mathbb EF^2=1$, integration by parts gives $\mathbb E[F\phi(F)]=\frac1q\mathbb E[\phi'(F)|\nabla F|^2]$, and Stein's method gives distance $\le\sqrt{2/\pi}\;\mathbb E|1-\frac1q|\nabla F|^2|\le\sqrt{2/\pi}\,\operatorname{Var}(\frac1q|\nabla F|^2)^{1/2}$. Here
$$\Theta:=\tfrac14|\nabla h_n|^2=4n^2(n+1)^2\iint P_n(\langle x,y\rangle)H_3(f(x))H_3(f(y))\,d\sigma d\sigma,\quad H_3(f(x))H_3(f(y))=\sum_{r=0}^3r!\tbinom3r^2P_n(\langle x,y\rangle)^r{:}f(x)^{3-r}f(y)^{3-r}{:}.$$
The term $r=3$ is constant. For $s=3-r\ge1$, $\mathbb E[{:}f(x)^sf(y)^s{:}{:}f(x')^sf(y')^s{:}]=\sum_{i=0}^sC_{s,i}(P_{xx'}P_{yy'})^i(P_{xy'}P_{yx'})^{s-i}$. With $|P_n(\cos\beta)|\le Cn^{-1/2}a$, $a=(\sin\beta)^{-1/2}$ (Lemma 1), and $X=a_{xy}a_{x'y'}$, $Y=a_{xx'}a_{yy'}$, $Z=a_{xy'}a_{yx'}$,
$$\operatorname{Var}\Theta\le Cn^8\cdot n^{-4}\max_{(\alpha,i,k)}\int_{(\mathbb S^2)^4}X^\alpha Y^iZ^k,\qquad\alpha+i+k=4,\ 1\le\alpha\le3,\ i,k\geq 0.$$
Here also $i,k\le3$. The exponents lie in the convex hull of the permutations of $(3,1,0)$, so by the weighted arithmetic–geometric inequality and symmetry it is enough that $\int X^3Y<\infty$. As $Y\le\frac12(a_{xx'}^2+a_{yy'}^2)$ and $\sup_x\int(\sin d(x,y))^{-3/2}d\sigma(y)<\infty$, this holds. So $\operatorname{Var}\Theta\le Cn^4$, and the distance is $\le C(n^4)^{1/2}/\mathbb Eh_n^2\le C/\log n$. ∎

**9.2.** Let $b_\rho\ne0$, $\sigma_n^2=\operatorname{Var}N$. By (b), (c), (8.1), $\sigma_n=|b_\rho|\|h_n\|(1+O(\frac1{\log n}))$ and $\|R_n\|/\sigma_n\le C/\sqrt{\log n}$. The Wasserstein distance of the laws of $\frac{N-\mathbb EN}{\sigma_n}$ and $\operatorname{sign}(b_\rho)\frac{h_n}{\|h_n\|}$ is at most the $L^1$ distance of these variables, which is $\le\big|\frac{|b_\rho|\|h_n\|}{\sigma_n}-1\big|+\frac{\|R_n\|}{\sigma_n}\le\frac C{\sqrt{\log n}}$. With 9.1 (the normal law is symmetric) the rate follows. The correlation coefficient of $N$ and $h_n$ is $\frac{b_\rho\|h_n\|^2+\mathbb E[R_nh_n]}{\sigma_n\|h_n\|}=\operatorname{sign}(b_\rho)+O(\frac1{\log n})$. ∎

## 10. Tests

**10.1 A functional with a known answer.** The same scheme applied to the nodal length $\mathcal L(f_n)$ (density $\sim n$ instead of $n^2$) predicts the leading term $b\,n\int H_4(f_n)$ with $b=\frac83\lim T^{-4}(\ell(T)-\ell(0))$, $\ell(T)$ the mean nodal length per unit area of $g+T\cos(y_1+\varphi)$. By Kac–Rice $\ell(T)=\frac1{2\sqrt2}\,\mathrm{avg}_\varphi\,e^{-\frac12T^2\cos^2\varphi}\,{}_1F_1(-\tfrac12;1;-T^2\sin^2\varphi)=\frac1{2\sqrt2}\big(1-\frac{T^4}{128}+O(T^6)\big)$: the $T^2$ term cancels and $b=-\frac1{96\sqrt2}$. This is the coefficient $-\frac14\sqrt{\frac12}\frac1{4!}$ known for the nodal length, and $576b^2=\frac1{32}$ is the known constant in $\operatorname{Var}\mathcal L\sim\frac1{32}\log n$. So the factors $\frac83$ and $576$ are right.

**10.2 Exact computations** (`code_blind_A/legendre_checks.py`, `.out`). $(\mathbb Eh_n^2-576n^2\log n)/n^2$ decreases from $2524$ ($n=2$) to $1533$ ($n=2560$). For the model functional with local density $n^2|\nabla f|^4/(n(n+1))^2$, where $\nu(T)=2+2T^2+\frac38T^4$ and the formula predicts $b=1$ for the fourth chaos, the variance of (fourth chaos $-h_n$) divided by $n^2$ is $360,348,343,342$ for $n=10,40,160,640$, while the two variances grow like $576\log n$. Lemma 2: $(1+m)\max_{r\le8m^2+4}|p_{n,m}(r/n)|$ is between $1$ and $3.4$ for $m\le10$, $n=4000$. Lemma 3: $n\sup_{r\le12}|p_{n,m}(r/n)-J_m(r)|\le1.4$ for $n=50,200,800$.

**10.3 Simulation of $\nu_\rho(T)$ in the plane and of $(N_\rho(f_n),h_n)$ on the sphere.** Two independent programs (`planar_nu.cpp`, `sphere_reg.cpp`; outputs `planar_nu.out`, `sphere_20.out`, `sphere_40.out`, `sphere_80.out`; comparison `fit_b.py`, `fit_b.out`), grid step $0.25$ in the scaled variable, linear interpolation of the nodal line. Plane: $20500$ windows of area $10^4$, the same $g$ for all $T\in\{0,0.4,0.55,0.7,0.85,1\}$, fit of $\nu_\rho(T)/\nu_\rho(0)-1$ by $T^4,T^6,T^8$. Sphere: $47800$, $16000$, $3600$ samples for $n=20,40,80$. Errors are one standard deviation (the fit ignores the correlation between different $T$).

| $\rho$ | $\nu_\rho(0)$ | coefficient of a free $T^2$ term | $576\,b_\rho$ (plane) | slope of $\mathbb E[(N-\mathbb EN)h_n]/n^2$ in $\log n$ (sphere) | $\mathbb E[(N-\mathbb EN)h_n]/n^2-576b_\rho\log n$, $n=20,40,80$ | $\operatorname{Var}N/n^2-576b_\rho^2\log n$, $n=20,40,80$ |
|---|---|---|---|---|---|---|
| 5.5 | 8.12e-4 | −0.01 ± 0.05 | −0.79 ± 0.08 | −0.44 ± 0.12 | 0.36, 0.61, 0.79 | 0.037, 0.029, 0.025 |
| 6 | 2.05e-3 | 0.00 ± 0.03 | −1.79 ± 0.14 | −1.49 ± 0.24 | 1.85, 2.07, 2.21 | 0.067, 0.060, 0.057 |
| 7 | 3.04e-3 | 0.02 ± 0.02 | −2.35 ± 0.17 | −2.39 ± 0.28 | 2.85, 2.82, 2.81 | 0.081, 0.079, 0.079 |
| 8 | 3.18e-3 | 0.02 ± 0.02 | −2.47 ± 0.17 | −2.52 ± 0.28 | 3.19, 3.16, 3.12 | 0.079, 0.078, 0.079 |
| 12 | 3.43e-3 | 0.01 ± 0.02 | −2.57 ± 0.18 | −2.52 ± 0.29 | 3.53, 3.59, 3.57 | 0.080, 0.077, 0.076 |

By (b), (c) and (8.1) the last two columns must stay bounded and the slope must tend to $576b_\rho$. For $\rho\ge7$ the agreement is within the errors. For $\rho=5.5$, close to $2j=4.81$, the slope is off by $2.4$ standard deviations; there the effects of finite $n$ are large (at $n=20$ the mean of $N_\rho/(4\pi n^2)$ is $1.58$ times its limit). The simulation suggests $b_\rho<0$ for these $\rho$ (about $-4.3\cdot10^{-3}$ for $\rho=8$). This is numerical evidence only and not part of the claim.

## 11. Sources and literature (searched after the proofs were saved at 01:28 PT)

**Imported facts.** Everything used above is proved here or standard: Wiener chaos in a finite-dimensional Gaussian space, the Cameron–Martin formula, the Faber–Krahn inequality in the plane, irreducibility of $V_n\otimes\mathbb C$, the Jacobi–Anger and Neumann expansions, Stein's lemma with $\|\phi'\|_\infty\le\sqrt{2/\pi}$ for $1$-Lipschitz test functions. The last bound and $d_W(F,N(0,1))\le\sqrt{2/\pi}\,\mathbb E|1-\langle DF,-DL^{-1}F\rangle|$, with $\langle DF,-DL^{-1}F\rangle=\frac1q\|DF\|^2$ in the $q$-th chaos, were checked in I. Nourdin, *Lectures on Gaussian approximations with Malliavin calculus* (arXiv:1203.4147, Theorem 10.11 and its proof) and I. Nourdin, G. Peccati (arXiv:0712.2940, Theorem 3.1 and Proposition 3.2).

**Closest results.**
* D. Marinucci, M. Rossi, I. Wigman, Ann. Inst. H. Poincaré Probab. Stat. 56 (2020), 374–390 (arXiv:1705.05747): the same statement for the nodal length. Their (1.4)–(1.6), Theorem 1.2 and Corollary 1.3 give the coefficient $-\frac14\sqrt{\frac{\ell(\ell+1)}2}\frac1{4!}$ of $\int H_4(f_\ell)$, $\mathbb E(\int H_4(f_\ell))^2=576\frac{\log\ell}{\ell^2}+O(\ell^{-2})$, variance $\frac1{32}\log\ell+O(1)$ and the Wasserstein rate $O((\log\ell)^{-1/2})$. This agrees with (8.1), with 10.1 and with the form of (b)–(d).
* L. Gass, arXiv:2501.07356: cancellation of the second chaos and dominance of the fourth chaos for nodal volumes and critical points of Euclidean random waves (Theorem 1.10), for functionals of the field and finitely many derivatives at a point. The local functional here depends on the field in a disc, so his theorems do not contain the claim, but the mechanism is the same.
* F. Nazarov, M. Sodin, J. Math. Phys. 61 (2020), 123302: $n^\sigma\lesssim\operatorname{Var}N(f_n)\lesssim n^{4-\sigma}$ for the number $N(f_n)$ of all nodal components. D. Beliaev, M. McAuley, S. Muirhead (arXiv:1908.10708, Theorem 2.15) give a lower bound for the number of components in the random plane wave at levels $\ne0$; the level $0$ is excluded because of the cancellation of the second chaos.

I did not find the claimed theorem, or any result on components of bounded diameter $\rho/n$, in six searches; this is not a proof of novelty. No search result came from a copy of this repository.
