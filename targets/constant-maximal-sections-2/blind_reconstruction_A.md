Curated by Paata Ivanisvili

# Blind reconstruction: convex bodies near the ball with constant maximal sections and projections (d >= 3)

Level: 1 (only the statements file was read). Started 2026-12-29 19:12 PST; skeleton saved 2026-12-29 19:23 PST.

Finished 2026-12-29 20:27 PST. Final version.

## Status table

| claim | status |
|---|---|
| Theorem 1 | PROVED (Sections 1–6), level 1; real-valuedness not used |
| Theorem 3 | PROVED (Sections 7–13), level 1, no extra hypothesis |
| Theorem 2 | PROVED (Section 14), level 1, no extra hypothesis |
| Corollary 4 | PROVED (Section 14), level 1, with an explicit formula for eta |

## Plan

1. Theorem 1: continue the identity "V = const" to complex rotations. For u = R_tau a with Im tau = t close to rho the cycle C_u is seen, up to relative errors O(e^{-rho}), as a segment in ONE complex variable w = e^{-rho} e^{-i tau}; the functional becomes the one-variable quadratic functional T(f^2) - (T f)^2, T f(w) = int f(xw) dmu(x). Coercivity of this model functional in a weighted sup norm (compactness, two regimes) + comparison gives phi = linear for rho >= rho_d.
2. Theorem 3: exact formula P_K(u) - A_K(u,s) = (1/2) int_{C_u} (s - d_u f)^2 (1 + small) dsigma, continued to complex u; weighted norm and a two-case compactness argument (interior limit: hypothesis of the theorem; boundary limit: injectivity of a transform on a Siegel domain).
3. Theorem 2 = 1 + 3; Corollary 4 = 1 + 3 + three lines theorem.

---

## 1. Notation and elementary facts

$S=S^{d-1}$, $m=d-2\ge1$, $\alpha=m/2$, $z\cdot w=\sum z_jw_j$ (bilinear), $|z|$ the Hermitian norm, $Q=\{z\in\mathbb C^d: z\cdot z=1\}$. For $z\in Q$ let $t(z)\ge0$ be given by $\sinh t(z)=|\operatorname{Im}z|$. Then $\cosh t(z)=|\operatorname{Re}z|$, $|z|^2=\cosh 2t(z)$ and $Q_\rho=\{t<\rho\}$. The function $t$ is invariant under $SO(d)$ and $z\mapsto-z$. For $z\in Q$ put $T_z=\{v\in\mathbb C^d:v\cdot z=0\}$ and $\exp_z(v)=\cos(\sqrt{v\cdot v})\,z+\frac{\sin\sqrt{v\cdot v}}{\sqrt{v\cdot v}}\,v\in Q$ (entire in $v$); for $g$ holomorphic near $z$, $dg_z(v)=\frac{d}{d\xi}g(\exp_z(\xi v))|_{\xi=0}$.

For an orthonormal pair $(a,b)$ of real vectors let $E=\{a,b\}^\perp\cong\mathbb R^{m}$, $\gamma(\tau)=\cos\tau\,a+\sin\tau\,b$ ($\tau\in\mathbb C$), and let $R_\tau$ be the complex linear map with $R_\tau a=\gamma(\tau)$, $R_\tau b=\gamma(\tau+\frac\pi2)=\gamma'(\tau)$, $R_\tau=\mathrm{id}$ on $E$. It preserves the bilinear form, $R_{\tau+\tau'}=R_\tau R_{\tau'}$. (The letters $p,q,\beta,A,B,c$ are local: each is defined in the section where it is used. $q=d+1$ is an exponent in Sections 4–6; in Section 8, $q$ is a complex variable.)

**(F1)** $|t(z)-t(z')|\le|z-z'|$ for $z,z'\in Q$. Indeed $|\sinh t(z)-\sinh t(z')|\le|\operatorname{Im}z-\operatorname{Im}z'|$ and $\sinh'\ge1$.

**(F2)** (a) $t(\gamma(\tau))=|\operatorname{Im}\tau|$. (b) Every $z\in Q$ equals $\gamma(i\,t(z))$ for a suitable orthonormal pair. (c) $t(R_\tau z)\le|\operatorname{Im}\tau|+t(z)$. (d) For $x\in C_a$, $x_1=x\cdot b$: $\sinh t(R_\tau x)=|x_1|\,\sinh|\operatorname{Im}\tau|$.

*Proof.* (a) $\gamma(\sigma+i\eta)=\cosh\eta\,\gamma(\sigma)+i\sinh\eta\,\gamma'(\sigma)$ and $\gamma(\sigma),\gamma'(\sigma)$ are orthonormal. (b) $z=x+iy\in Q$ means $|x|^2-|y|^2=1$, $x\cdot y=0$; so $x=\cosh t\,a$, $y=\sinh t\,b$. (d) $R_\tau x=x_1\gamma(\tau+\frac\pi2)+x_E$ with $x_E\in E$ real; use (a). (c) A real rotation does not change $t$, so let $\tau=i\eta$. $R_{i\eta}=e^{i\eta J}$ with the real antisymmetric $J$, $Ja=b$, $Jb=-a$, $J|_E=0$; $iJ$ is Hermitian, hence for $z=x+iy$ (here $\langle\cdot,\cdot\rangle$ is the Hermitian product)
$$|R_{i\eta}z|^2=\langle e^{2i\eta J}z,z\rangle=|z_E|^2+\cosh2\eta\,|z_{ab}|^2+\sinh2\eta\,\langle iJz,z\rangle ,\qquad \langle iJz,z\rangle=-2\,x\cdot Jy .$$
As $|2x\cdot Jy|\le2|x||y|=\sinh2t(z)$ we get $\cosh2t(R_{i\eta}z)\le\cosh2\eta\cosh2t(z)+\sinh2|\eta|\sinh2t(z)=\cosh(2|\eta|+2t(z))$. $\square$

**(F3)** (uniqueness) If $g$ is holomorphic on $Q_\rho$ and $g=0$ on $S$, then $g=0$: by (F2)(b) it is enough to look at $\tau\mapsto g(\gamma(\tau))$, which is holomorphic in $|\operatorname{Im}\tau|<\rho$ and vanishes for real $\tau$. So an odd $\varphi$ on $S$ stays odd on $Q_\rho$, and then $d\varphi_{-z}(v)=d\varphi_z(v)$.

**(F4)** (continuation of $V$) Let $\varphi$ be holomorphic on $Q_\rho$, $(a,b)$ an orthonormal pair, $A_\tau(x)=d\varphi_{R_\tau x}(R_\tau a)$ for $x\in C_a$, $|\operatorname{Im}\tau|<\rho$ (note $R_\tau a\cdot R_\tau x=a\cdot x=0$, $t(R_\tau x)\le|\operatorname{Im}\tau|$). Then
$$\mathcal V_\varphi(\tau)=\int_{C_a}A_\tau^2\,d\sigma-\frac1{|C|}\Big(\int_{C_a}A_\tau\,d\sigma\Big)^2$$
is holomorphic in $|\operatorname{Im}\tau|<\rho$ and equals $V_\varphi(R_\tau a)$ for real $\tau$ (rotation of the variable). Hence: **if $V_\varphi\equiv c$ on $S$, then $\mathcal V_\varphi(\tau)=c$ for all $|\operatorname{Im}\tau|<\rho$ and all pairs $(a,b)$.** (All squares are squares of complex numbers, not of moduli.)

## 2. Lemma 1 (decay of spherical harmonic components inside $Q_\rho$)

$\mathcal H_n$: harmonic homogeneous polynomials of degree $n$ on $\mathbb R^d$ (extended to $\mathbb C^d$), $N_n=\dim\mathcal H_n\le C(1+n)^{d-2}$. For $g$ on $Q_\rho$ let $\|g\|_t=\max_{t(z)=t}|g(z)|$.

**Lemma 1.** There is $C=C(d)$ such that for every $\rho>0$, every holomorphic $\varphi$ on $Q_\rho$ and $0\le t<t'<\rho$, the component $\varphi_n\in\mathcal H_n$ of $\varphi|_S$ satisfies
$$\|\varphi_n\|_t\le C(1+n)^{C}e^{-n(t'-t)}\,\|\varphi\|_{t'} ,\qquad\text{and}\qquad \varphi=\sum_n\varphi_n\ \text{ locally uniformly on }Q_\rho .$$
If moreover $\varphi_0=\varphi_1=\varphi_2=0$ (e.g. $\varphi$ odd with $\varphi_1=0$) and $t\le t'-\frac12$, then $\|\varphi\|_t\le C\,e^{-3(t'-t)}\|\varphi\|_{t'}$.

*Proof.* (i) $SO(d)$, $d\ge3$, acts on the spaces $\mathcal H_n$ by irreducible, pairwise inequivalent representations (classical). With the character $\chi_n$ and Haar probability $dk$, the projection formula $\varphi_n(z)=N_n\int_{SO(d)}\overline{\chi_n(k)}\,\varphi(k^{-1}z)\,dk$ holds for $z\in S$; both sides are holomorphic on $Q_\rho$, so by (F3) it holds on $Q_\rho$. As $|\chi_n|\le N_n$ and $t(k^{-1}z)=t(z)$, we get $\|\varphi_n\|_{t'}\le N_n^2\|\varphi\|_{t'}$.

(ii) Let $(Y_j)$ be a real orthonormal basis of $\mathcal H_n$ in $L^2(S,\bar\sigma)$, $\bar\sigma$ the normalized measure, and $P_n=C_n^{(\alpha)}/C_n^{(\alpha)}(1)$ the normalized Gegenbauer polynomial. The addition theorem $\sum_jY_j(z)\overline{Y_j(w)}=N_nP_n(z\cdot\bar w)$ holds for $z,w\in S$, hence by (F3), used in $z$ and in $\bar w$, for $z,w\in Q$. So $\sum_j|Y_j(z)|^2=N_nP_n(\cosh2t(z))$. By the Cauchy–Schwarz inequality $\|\varphi_n\|_t^2\le N_nP_n(\cosh2t)\,\|\varphi_n\|^2_{L^2(\bar\sigma)}$. On the other hand the Hermitian form $Y\mapsto\int_{SO(d)}|Y(kz)|^2dk$ on $\mathcal H_n$ is invariant, hence by Schur's lemma equal to $c\,\|Y\|^2_{L^2(\bar\sigma)}$, and taking the trace gives $c=P_n(\cosh2t(z))$. So $P_n(\cosh2t')\|\varphi_n\|^2_{L^2(\bar\sigma)}\le\|\varphi_n\|_{t'}^2$. Together
$$\|\varphi_n\|_t^2\le N_n\,\frac{P_n(\cosh2t)}{P_n(\cosh2t')}\,\|\varphi_n\|_{t'}^2 .$$

(iii) From $\sum_nC^{(\alpha)}_n(\cos\theta)r^n=(1-re^{i\theta})^{-\alpha}(1-re^{-i\theta})^{-\alpha}$ we see $P_n(\cosh s)=\sum_{j=0}^np_{nj}e^{(n-2j)s}$ with $p_{nj}>0$, $\sum_jp_{nj}=1$, $p_{n0}=\frac{(\alpha)_n}{(2\alpha)_n}\ge c(1+n)^{-\alpha}$. Hence $c(1+n)^{-\alpha}e^{ns}\le P_n(\cosh s)\le e^{ns}$ for $s\ge0$. Inserting this and (i) gives the first estimate.

(iv) For $t_1<\rho$ use the estimate with $t'=(t_1+\rho)/2$: $\sum\varphi_n$ converges uniformly on $\{t\le t_1\}$; the sum is holomorphic and equals $\varphi$ on $S$, so it is $\varphi$ by (F3). Finally, if only $n\ge3$ occur and $t'-t\ge\frac12$, then
$$\|\varphi\|_t\le\sum_{n\ge3}C(1+n)^Ce^{-n(t'-t)}\|\varphi\|_{t'}\le e^{-3(t'-t)}\|\varphi\|_{t'}\sum_{n\ge3}C(1+n)^Ce^{-(n-3)/2}.\qquad\square$$

## 3. Lemma 2 (a chart of $Q$ and an exact formula on $C_u$)

Fix an orthonormal pair $(a,b)$, $E=\{a,b\}^\perp$, $E_{\mathbb C}=E\otimes\mathbb C$. For $\tau\in\mathbb C$, $\Lambda\in E_{\mathbb C}$ put
$$Z(\tau,\Lambda)=\tfrac{e^{-i\tau}}2(a+ib)+\Lambda+(1-\Lambda\cdot\Lambda)\tfrac{e^{i\tau}}2(a-ib).$$

**Lemma 2.** (i) $Z(\tau,\Lambda)\in Q$, $Z(\tau,0)=\gamma(\tau)$ and, with $\eta=\operatorname{Im}\tau$,
$$\cosh 2t(Z(\tau,\Lambda))=|Z|^2=\tfrac12e^{2\eta}+|\Lambda|^2+\tfrac12|1-\Lambda\cdot\Lambda|^2e^{-2\eta}.$$
(ii) Let $x=x_1b+\lambda e\in C_a$ with $0<x_1\le1$, $\lambda=\sqrt{1-x_1^2}$, $e\in E$ a real unit vector, let $\tau\in\mathbb C$ and $\tau'=\tau+\frac\pi2+i\ln x_1$. Then $R_\tau x=Z(\tau',\lambda e)$, and for $\varphi$ holomorphic near this point
$$d\varphi_{R_\tau x}(R_\tau a)=-\frac1{x_1}\,\partial_{\tau'}\big[\varphi(Z(\tau',\lambda e))\big]\qquad(\lambda e\text{ fixed in the differentiation}).$$
(iii) If $\eta\ge1$, $\delta>0$, $\varrho=\min(1,\delta)$ and $|\Lambda|\le\frac14e^{\eta}\sqrt{\varrho}$, then $t(Z(\tau,\Lambda))\le\eta+\frac12\varrho$.

*Proof.* (i) $(a\pm ib)\cdot(a\pm ib)=0$, $(a+ib)\cdot(a-ib)=2$, so $Z\cdot Z=2\cdot\frac14\cdot2\,(1-\Lambda\cdot\Lambda)+\Lambda\cdot\Lambda=1$. The three summands are orthogonal for the Hermitian product and $|a\pm ib|^2=2$; this gives $|Z|^2$.

(ii) $R_\tau x=x_1\gamma(\tau+\frac\pi2)+\lambda e=\frac{x_1e^{-i(\tau+\pi/2)}}2(a+ib)+\lambda e+\frac{x_1e^{i(\tau+\pi/2)}}2(a-ib)$. Since $e^{-i\tau'}=x_1e^{-i(\tau+\pi/2)}$ and $(1-\lambda^2)e^{i\tau'}=x_1^2\cdot x_1^{-1}e^{i(\tau+\pi/2)}$, this is $Z(\tau',\lambda e)$. Moreover
$$\partial_{\tau'}Z(\tau',\lambda e)=-i\,\tfrac{e^{-i\tau'}}2(a+ib)+i(1-\lambda^2)\tfrac{e^{i\tau'}}2(a-ib)=x_1\gamma'(\tau+\tfrac\pi2)=x_1\gamma(\tau+\pi)=-x_1R_\tau a ,$$
which is the claim by the chain rule.

(iii) Let $r=|\Lambda|$, so $r^2\le\frac1{16}e^{2\eta}\varrho$. By (i) and $|1-\Lambda\cdot\Lambda|\le1+r^2$,
$$\cosh2t(Z)-\cosh2\eta\le r^2+(r^2+\tfrac12r^4)e^{-2\eta}\le r^2\big(1+e^{-2}+\tfrac1{32}\big)\le 0.08\,\varrho\,e^{2\eta},$$
because $r^2e^{-2\eta}\le\frac1{16}$. On the other hand $\cosh(2\eta+\varrho)-\cosh2\eta\ge\varrho\sinh2\eta\ge\varrho\,e^{2\eta}\frac{1-e^{-4}}2\ge0.49\,\varrho\,e^{2\eta}$. So $2t(Z)\le2\eta+\varrho$. $\square$

*Meaning.* For $u=R_\tau a$ with $\operatorname{Im}\tau$ large the whole cycle $C_u$ is described by $\tau'$ (one complex variable) and by the bounded tangential variable $\lambda e$, while by (iii) the natural length in the $\Lambda$-direction is of size $e^{\eta}\sqrt{\varrho}$. This is the source of the small factor $e^{-\rho}$ below.

## 4. Lemmas 3 and 4 (the one-variable model functional is coercive)

**Lemma 3.** Let $\beta\in\{\frac12,1,\frac32,\dots\}$, let $J$ be continuous on $(-1,\infty)$ with $J(s)=O(s^{-p})$ as $s\to\infty$, $p>\beta+\frac12$. If $\int_0^\infty J(s+v)v^{\beta-1}dv=0$ for every $s>-1$, then $J=0$.

*Proof.* If $\beta\notin\mathbb N$, Fubini and the Beta integral give $0=\int_0^\infty v_1^{-1/2}\int_0^\infty J(s+v_1+v)v^{\beta-1}dv\,dv_1=B(\beta,\frac12)\int_0^\infty J(s+v)v^{\beta-1/2}dv$ (absolutely convergent as $p>\beta+\frac12$), so $\beta$ may be replaced by $\beta+\frac12\in\mathbb N$. If $\beta\in\mathbb N$, differentiate $\int_s^\infty J(v)(v-s)^{\beta-1}dv=0$ exactly $\beta$ times: $(-1)^\beta(\beta-1)!\,J(s)=0$. $\square$

Let $d\mu(x)=c_\mu(1-x^2)^{\alpha-1}dx$ on $(-1,1)$ be the distribution of $x\cdot b$, $x\in C_a\cong S^{m}$, under $\sigma/|C|$. For even holomorphic $f$ on the unit disc $\mathbb D$ let $Tf(w)=\int f(xw)\,d\mu(x)$ and $\mathcal Q[f]=T(f^2)-(Tf)^2$. **Fix $q=d+1$**; note $q>\alpha+1$. Let $\|f\|_*=\sup_{\mathbb D}(1-|w|)^q|f(w)|$.

**Lemma 4.** There is $c_0=c_0(d)>0$ such that $\sup_{w\in\mathbb D}(1-|w|)^{2q-\alpha}|\mathcal Q[f](w)|\ge c_0\|f\|_*^2$ for all even holomorphic $f$ on $\mathbb D$ with $f(0)=0$, $\|f\|_*<\infty$.

*Proof.* Otherwise there are $f_n$ with $\|f_n\|_*=1$ and $\epsilon_n=\sup(1-|w|)^{2q-\alpha}|\mathcal Q[f_n]|\to0$. Take $w_n$ with $(1-|w_n|)^q|f_n(w_n)|\ge\frac12$; $\mathcal Q$ commutes with rotations of $w$, so let $w_n=r_n\in[0,1)$, and pass to $r_n\to r\in[0,1]$.

*Case $r<1$.* By Montel $f_n\to f$ locally uniformly, $f$ is even, $f(0)=0$, $f(r)\ne0$, and $\mathcal Q[f]=\lim\mathcal Q[f_n]=0$ ($\mathcal Q[f_n](w)$ uses only the segment $[-w,w]$). Let $f=f_kw^k+\dots$, $f_k\neq0$, $k\ge2$. The coefficient of $w^{2k}$ in $\mathcal Q[f]$ is $f_k^2\big(\int x^{2k}d\mu-(\int x^kd\mu)^2\big)\ne0$ (strict Cauchy–Schwarz). Contradiction.

*Case $r=1$.* Let $\delta_n=1-r_n\to0$, $F_n(s)=\delta_n^qf_n(r_ne^{-\delta_ns})$ for $\operatorname{Re}s>-1$. As $r_n\le e^{-\delta_n}$ and $1-e^{-x}\ge\frac12\min(1,x)$ for $x\geq0$, we have $1-|r_ne^{-\delta_ns}|\ge\frac12\min(1,\delta_n(1+\operatorname{Re}s))$, so
$$|F_n(s)|\le2^q\max\big((1+\operatorname{Re}s)^{-1},\delta_n\big)^q. \tag{4.1}$$
By Montel $F_n\to F$ locally uniformly, $|F(s)|\le2^q(1+\operatorname{Re}s)^{-q}$, $|F(0)|\ge\frac12$. Fix a real $s>-1$, $w=r_ne^{-\delta_ns}$. With $x=e^{-\delta_nv}$ and evenness
$$\delta_n^{2q-\alpha}T(f_n^2)(w)=2c_\mu\!\int_0^\infty\! F_n(s+v)^2k_n(v)dv,\qquad k_n(v)=\Big(\tfrac{1-e^{-2\delta_nv}}{\delta_n}\Big)^{\alpha-1}e^{-\delta_nv}\to(2v)^{\alpha-1}.$$
For $v\le1/\delta_n$: $k_n(v)\le Cv^{\alpha-1}$ and, by (4.1), $|F_n(s+v)|\le C_s(1+s+v)^{-q}$. For $v\ge1/\delta_n$: $k_n(v)\le C\delta_n^{1-\alpha}e^{-\delta_nv}$ and $|F_n(s+v)|\le2^q\delta_n^q$, so this part of the integral is $\le C\delta_n^{2q-\alpha}\to0$. As $2q>\alpha$, dominated convergence gives the limit $2^\alpha c_\mu\int_0^\infty F(s+v)^2v^{\alpha-1}dv$. In the same way $\delta_n^{q-\alpha}Tf_n(w)=2c_\mu\int_0^\infty F_nk_n$ stays bounded because $q>\alpha$; hence $\delta_n^{2q-\alpha}(Tf_n(w))^2=O(\delta_n^\alpha)\to0$. Finally $\delta_n^{2q-\alpha}|\mathcal Q[f_n](w)|\le\epsilon_n\big(\delta_n/(1-|w|)\big)^{2q-\alpha}\to0$. So $\int_0^\infty F(s+v)^2v^{\alpha-1}dv=0$ for all $s>-1$; by Lemma 3 ($J=F^2$, $\beta=\alpha$, $p=2q$) $F=0$, against $|F(0)|\ge\frac12$. $\square$

*Remark (an explicit constant in the boundary regime; not needed for the proof).* Let $d$ be even, so $\alpha\in\mathbb N$, let $F$ be holomorphic in $\operatorname{Re}s>-1$ with $\sup(1+\operatorname{Re}s)^q|F|=1$, and $h(s)=\int_0^\infty F(s+v)^2v^{\alpha-1}dv$. Then $F^2=(-1)^\alpha h^{(\alpha)}/(\alpha-1)!$, and Cauchy's estimate on the disc of radius $x(1+\operatorname{Re}s)$, $x=\frac\alpha{2q}$, gives $\sup(1+\operatorname{Re}s)^{2q-\alpha}|h|\ge\frac1\alpha x^\alpha(1-x)^{2q-\alpha}>0$. So high frequencies cannot make the quotient in Lemma 4 small; for $d=4$ this gives the lower bound $0.0387$ for the limit of the quotient. For odd $d$ the same works with $\alpha+\frac12$ derivatives followed by a fractional integration of order $\frac12$.

## 5. Lemma 5 (comparison of $C_u$ with the one-variable model)

**Set-up.** $\kappa=d$, $q=\kappa+1$, $\rho\ge5$; $\varphi$ odd, holomorphic on $Q_{\rho_1}$ for some $\rho_1>\rho$, $\varphi_1=0$; $M=\sup\{(\rho-t(z))^{\kappa}|\varphi(z)|:\ \rho-1\le t(z)<\rho\}<\infty$. $C$ depends only on $d$. With $\delta=\rho-t(z)$:
$$|\varphi(z)|\le CM\min(1,\delta)^{-\kappa}e^{-3\delta}\qquad(z\in Q_\rho). \tag{5.1}$$
For $\delta\le1$ this is the definition of $M$; for $\delta\ge1$ use Lemma 1 with $t'=\rho-\frac12$, $\|\varphi\|_{t'}\le2^\kappa M$. Fix a pair $(a,b)$, $g(\tau)=\varphi(\gamma(\tau))$. As $g(\tau+\pi)=-g(\tau)$, $g=\sum_{k\text{ odd}}\hat g_ke^{ik\tau}$ and $|\hat g_k|\le e^{k\eta}\max_{\operatorname{Im}\tau=\eta}|g|$ for every $|\eta|<\rho$. Let $G(w)=\sum_{k\ge3\text{ odd}}(-ik)\hat g_{-k}e^{k\rho}w^k$, $|w|<1$ (odd, holomorphic, $O(w^3)$). For $0\le\eta=\operatorname{Im}\tau<\rho$
$$\big|g'(\tau)-G(e^{-\rho-i\tau})\big|=\Big|\sum_{k\ge-1}ik\hat g_ke^{ik\tau}\Big|\le CMe^{-3\rho+\eta}, \tag{5.2}$$
since (5.1) gives $|\hat g_{\pm1}|\le CMe^{-3\rho}$ (take $\eta=0$) and $|\hat g_k|\le CMe^{-k(\rho-1)}$, $k\ge3$ (take $\eta=1-\rho$). Next
$$|G(w)|\le CM|w|^3\min(1,\ln\tfrac1{|w|})^{-q}\qquad(0<|w|<1). \tag{5.3}$$
For $e^{-\rho}\le|w|<1$: Cauchy's estimate and (5.1) give $|g'(\tau)|\le CM\min(1,\delta)^{-q}e^{-3\delta}$, $\delta=\rho-\eta=\ln\frac1{|w|}$, and $e^{-3\rho+\eta}=e^{-2\rho-\delta}\le e^{-3\delta}$. For $|w|<e^{-\rho}$ use the maximum principle for $G/w^3$.

**Lemma 5.** Let $\rho-1\le t=\operatorname{Im}\tau<\rho$, $\delta_0=\rho-t$, $w=e^{-\rho-i\tau}$. For $x\in C_a$, $x_1=x\cdot b\ne0$, let $A(x)=d\varphi_{R_\tau x}(R_\tau a)$, $B(x)=-\frac1{|x_1|}G(-i|x_1|w)$, $s=\ln\frac1{|x_1|}$, $\varrho=\min(1,\delta_0+s)$. Then
$$|A|+|B|\le CM\varrho^{-q},\qquad |A-B|\le CMe^{-\rho}\varrho^{-q}.$$

*Proof.* $A(-x)=A(x)$ by (F3), so let $x_1>0$. By (5.3), $|B|\le CMx_1^2\varrho^{-q}$. It remains to estimate $A-B$.

*Case 1: $x_1\ge e^{2-t}$.* Let $\tau'=\tau+\frac\pi2+i\ln x_1$, $\eta=\operatorname{Im}\tau'=t-s\in[2,\rho)$, $\delta=\rho-\eta=\delta_0+s$; then $B=-\frac1{x_1}G(e^{-\rho-i\tau'})$. For $|\tau''-\tau'|\le\varrho/8$ let $H(\tau'')=\varphi(Z(\tau'',\lambda e))-\varphi(Z(\tau'',0))$, $\eta''=\operatorname{Im}\tau''\ge\frac{15}8$, $\delta''=\rho-\eta''\ge\frac78\delta$, $\varrho''=\min(1,\delta'')\ge\frac78\varrho$, $r=\frac14e^{\eta''}\sqrt{\varrho''}$. Since $\lambda^2=1-e^{-2s}\le2\min(1,s)\le2\varrho$, we have $\lambda^2/r^2\le37e^{-2\eta''}<1$. By Lemma 2(iii), $t(Z(\tau'',\lambda'e))\le\eta''+\frac12\varrho''$ for complex $|\lambda'|\le r$, so there $|\varphi(Z(\tau'',\lambda'e))|\le CM\varrho^{-\kappa}e^{-3\delta}$ by (5.1). The Schwarz lemma in $\lambda'$ gives $|H(\tau'')|\le CM\varrho^{-\kappa}e^{-3\delta}\lambda/r\le CM\varrho^{-\kappa}e^{-3\delta-\eta}$, and Cauchy's estimate $|H'(\tau')|\le CM\varrho^{-q}e^{-3\delta-\eta}$. By Lemma 2(ii) $A=-\frac1{x_1}(g'(\tau')+H'(\tau'))$, so by (5.2)
$$|A-B|\le CMe^{s}\big(\varrho^{-q}e^{-3\delta-\eta}+e^{-3\rho+\eta}\big)\le CMe^{-\rho}\varrho^{-q},$$
because $s-3\delta-\eta=s-2\delta-\rho\le-\rho$ and $s-3\rho+\eta=s-2\rho-\delta\le-2\rho$.

*Case 2: $0<x_1<e^{2-t}$.* Then $s>t-2\ge2$, $\varrho=1$, and $|B|\le CMx_1^2\le CMe^{-2\rho}$. By (F2)(d) $\sinh t(z)=x_1\sinh t\le e^2/2$ for $z=R_\tau x$, so $z\in Q_{2.1}$, $|z|<6$. For $v\in T_z$, $|\xi v|\le\frac14$ we have $|\exp_z(\xi v)-z|\le(\cosh\frac14-1)|z|+\sinh\frac14<0.9$, so $\exp_z(\xi v)\in Q_3$ by (F1), and Cauchy's estimate with (5.1) gives $|d\varphi_z(v)|\le4|v|\sup_{Q_3}|\varphi|\le CM|v|e^{-3\rho}$. For $v=R_\tau a$, $|v|=\sqrt{\cosh2t}\le e^{\rho}$, so $|A|\le CMe^{-2\rho}$. $\square$

## 6. Proof of Theorem 1 (real-valuedness of $\varphi$ is not needed)

**(6.1)** For $p>\alpha$ and $0<\delta_0\le1$: $\int_{C_a}\min\big(1,\delta_0+\ln\tfrac1{|x_1|}\big)^{-p}d\sigma(x)\le C_p\,\delta_0^{\alpha-p}$. Indeed $\ln\frac1{|x_1|}\ge v:=1-|x_1|$, the density of $|x_1|$ is $\le Cv^{\alpha-1}$ on $(0,1)$, and $\int_0^1\big(1+(\delta_0+v)^{-p}\big)v^{\alpha-1}dv\le\frac1\alpha+\delta_0^{\alpha-p}B(\alpha,p-\alpha)$.

**Proof.** Let $\varphi$ be odd, holomorphic on $Q_{\rho_d}$ ($\rho_d\geq6$ is chosen at the end), $V_\varphi\equiv c$ on $S$. If $\ell(\theta)=\langle b_0,\theta\rangle$, then $\partial_u\ell=\langle b_0,u\rangle$ is constant on $C_u$, so $V_{\varphi-\ell}=V_\varphi$; subtracting the degree-one component we may assume $\varphi_1=0$ and have to show $\varphi=0$. Suppose $\varphi\ne0$. Take any $\rho\in(\rho_d-1,\rho_d)$; then the set-up of Section 5 applies. $M>0$, since otherwise $g=\varphi\circ\gamma$ would vanish for $\rho-1<\operatorname{Im}\tau<\rho$, hence identically, for every pair $(a,b)$.

*Step 1.* Fix a pair $(a,b)$, let $G$ be as in Section 5 and $f(w)=G(w)/w$: even, holomorphic on $\mathbb D$, $f(0)=0$, and $\|f\|_*<\infty$ by (5.3) (note $1-|w|\le\min(1,\ln\frac1{|w|})$). In Lemma 5, $B(x)=iw\,f(-ix_1w)$, hence
$$W(w):=\int_{C_a}B^2d\sigma-\frac1{|C|}\Big(\int_{C_a}B\,d\sigma\Big)^2=-|C|\,w^2\,\mathcal Q[f](-iw).$$
$W$ is holomorphic in $\mathbb D$ and $W(0)=0$. By (F4) the same expression with $A$ instead of $B$ equals $c$ for $\rho-1\le\operatorname{Im}\tau<\rho$. So for $e^{-1}\le|w|<1$, $\delta_0=\ln\frac1{|w|}$, Lemma 5 gives
$$|W(w)-c|\le\int|A-B|(|A|+|B|)d\sigma+\frac1{|C|}\int|A-B|d\sigma\int(|A|+|B|)d\sigma\le CM^2e^{-\rho}\int_{C_a}\varrho^{-2q}d\sigma\le CM^2e^{-\rho}\delta_0^{\alpha-2q}$$
(Cauchy–Schwarz for the product, then (6.1) with $p=2q$).

*Step 2.* The mean of $W$ over $|w|=e^{-1}$ is $W(0)=0$; so $|c|\le CM^2e^{-\rho}$ and $|W(w)|\le CM^2e^{-\rho}(\ln\frac1{|w|})^{\alpha-2q}$ for $e^{-1}\le|w|<1$. Dividing by $w^2$, using the maximum principle for $W/w^2$ on $|w|\le e^{-1}$ and $1-|w|\le\ln\frac1{|w|}$, we get $\sup_{\mathbb D}(1-|w|)^{2q-\alpha}|\mathcal Q[f](w)|\le CM^2e^{-\rho}$. By Lemma 4
$$\|f\|_*\le CMe^{-\rho/2},\qquad\text{so}\qquad|G(w)|\le CMe^{-\rho/2}(1-|w|)^{-q}.$$

*Step 3.* For $\rho-1\le\eta=\operatorname{Im}\tau<\rho$ and $|w|=e^{\eta-\rho}$ we have $1-|w|\ge\frac12(\rho-\eta)$; with (5.2), whose right side is $\le CMe^{-2\rho}$, $|g'(\tau)|\le CMe^{-\rho/2}(\rho-\eta)^{-\kappa-1}$. On the line $\eta=\rho-1$, $2|g(\tau)|=|g(\tau+\pi)-g(\tau)|\le\pi CMe^{-\rho/2}$. Integrating $g'$ vertically from this line, $|g(\tau)|\le C_*Me^{-\rho/2}(\rho-\eta)^{-\kappa}$ for $\rho-1\le\eta<\rho$, where $C_*=C_*(d)$ does not depend on $(a,b)$ and $\rho$.

*Step 4.* By (F2)(b) every $z$ with $\rho-1\le t(z)<\rho$ is $\gamma(it(z))$ for some pair, so $M\le C_*e^{-\rho/2}M$. As $0<M<\infty$, $\rho\le2\ln C_*$. With $\rho_d:=1+\max(5,2\ln C_*)$ and $\rho\in(\rho_d-1,\rho_d)$ this is a contradiction. Hence $\varphi=0$. $\blacksquare$

*Order of constants:* $d\to\kappa=d,\ q=d+1\to c_0(d)$ of Lemma 4 $\to$ $C(d)$ of Lemmas 1, 5 $\to C_*(d)\to\rho_d$. The constant $c_0(d)$ comes from a compactness argument, so $\rho_d$ is not explicit. **Theorem 1: PROVED** (also for complex-valued $\varphi$, and for every $\rho\ge\rho_d$ in place of $\rho_d$).

> **Remark on the statements file (19:37 PST).** The coordinator pointed to extended statements `n110_blind_statements_A2.md`. That file is byte-identical to `n110_blind_statements.md` (md5 00320b99eb31a296b19c3f20637de985): both are for all $d\ge3$ and for a non-empty open set of directions. All proofs here are written for all $d\ge3$ at once. For $d=3$: $m=1$, $\alpha=\frac12$, $E=\mathbb Re_3$, $e=\pm e_3$, $C_a$ is a unit circle with arc length, $d\mu=\frac{dx}{\pi\sqrt{1-x^2}}$; no step needs a change.

## 7. Lemma 6 (derivatives at fixed $\rho$; the curvature operator)

For $g$ holomorphic near $z\in Q$ let $\nabla^2g_z$ be the symmetric bilinear form on $T_z$ with $\nabla^2g_z(v,v)=\frac{d^2}{d\xi^2}g(\exp_z(\xi v))|_{\xi=0}$. Choose $v_1,\dots,v_{d-1}\in T_z$ with $v_i\cdot v_j=\delta_{ij}$ ("orthonormal basis") and put $\mathcal H_g(z)=\big(\nabla^2g_z(v_i,v_j)+g(z)\delta_{ij}\big)$. The elementary symmetric functions $e_j(\mathcal H_g(z))$ (sums of the principal $j\times j$ minors) do not depend on the basis (two bases differ by a complex orthogonal matrix) and are holomorphic in $z$. On $S$, $\nabla^2$ is the covariant Hessian. Put
$$Lg=e_1(\mathcal H_g)=\Delta g+(d-1)g,\qquad\mathcal N(g)=\sum_{j=2}^{d-1}e_j(\mathcal H_g),\qquad \det(I+\mathcal H_g)=1+Lg+\mathcal N(g).$$

**Lemma 6.** For $\rho>0$ there is $C_\rho$ (depending on $d,\rho$) such that: if $z\in Q$, $t(z)\le\rho$, $0<\delta\le1$ and $g$ is holomorphic with $|g|\le G$ on $\{t<t(z)+\delta\}$, then
(i) $|dg_z(v)|\le C_\rho G/\delta$ for $v\in T_z$, $|v|\le2e^\rho$; (ii) in a suitable orthonormal basis of $T_z$, which depends only on $z$ (not on $g,G,\delta$), all entries of $\mathcal H_g(z)$ are at most $C_\rho G/\delta^2$ in absolute value. Consequently, if $|\mathcal H_g(z)|\le1$ entrywise, $|\mathcal N(g)(z)|\le C_\rho\,\max|\text{entries}|\cdot G/\delta^{2}$.

*Proof.* For $|v|\le2e^\rho$, $|\xi|\le1$ we have $|\exp_z(\xi v)-z|\le C'_\rho|\xi|$, so by (F1) $g(\exp_z(\xi v))$ is holomorphic and bounded by $G$ for $|\xi|<\delta/C'_\rho$ ($C'_\rho\ge1$). Cauchy's estimates give (i) and $|\nabla^2g_z(v,v)|\le C_\rho G/\delta^2$. For (ii) write $z=\gamma(it(z))$ for a pair $(a,b)$, take $v_1=\gamma'(it(z))$, $|v_1|\le e^\rho$, and $v_2,\dots,v_{d-1}$ a real orthonormal basis of $E$, and polarize with $v=v_i\pm v_j$, $|v|\leq 2e^\rho$. The last claim holds since every term of $\mathcal N(g)$ is a product of at least two entries. $\square$

**The Laplacian in the chart of Lemma 2.** In the coordinates $(\tau,\Lambda)$ the metric $dZ\cdot dZ$ is $(1-\Lambda\cdot\Lambda)d\tau^2+2i\,d\tau\,(\Lambda\cdot d\Lambda)+d\Lambda\cdot d\Lambda$; its determinant is $1$ and its inverse has the entries $g^{\tau\tau}=1$, $g^{\tau j}=-i\Lambda_j$, $g^{jk}=\delta_{jk}-\Lambda_j\Lambda_k$. Hence
$$\Delta g=\partial_\tau^2g-i\,m\,\partial_\tau g-2i\sum_j\Lambda_j\partial_{\Lambda_j}\partial_\tau g+\sum_{j,k}\partial_{\Lambda_j}\big((\delta_{jk}-\Lambda_j\Lambda_k)\partial_{\Lambda_k}g\big). \tag{7.1}$$
(The formula $\Delta g=\sum\partial_\mu(g^{\mu\nu}\partial_\nu g)$, $\det=1$, for the trace of the Hessian is an algebraic identity in the metric coefficients and their derivatives, so it holds for a holomorphic metric in holomorphic coordinates. Check: for $g=(z\cdot(a-ib))^n=e^{-in\tau}$ it gives $-n(n+d-2)g$; also checked numerically for a random function, $d=5$.)

## 8. Lemma 7 (sections versus projections, also for complex-valued $f$)

Fix $a\in S$, $0<r\le1$, and $f$ holomorphic on $Q_r$ with $|f|\le\varepsilon$. For $\omega\in C_a$, $q\in\mathbb C$, $|q|\le r/4$ let
$$p(\omega,q)=\sqrt{1+q^2}\,\Big(1+f\Big(\frac{\omega+qa}{\sqrt{1+q^2}}\Big)\Big),\qquad \beta(\omega)=\partial_qp(\omega,0)=df_\omega(a)=\partial_af(\omega).$$
If $f$ is real on $S$ and $1+f=h_K$, then $p(\omega,q)=h_K(\omega+qa)$ for real $q$ (1-homogeneous extension). For $h\in C^2(C_a)$ let $D(h)=\det(\nabla^2_{C_a}h+hI)$, a $(d-2)\times(d-2)$ determinant ($D(h)=h''+h$ for $d=3$). $c,C>0$ depend only on $d$.

**Lemma 7(i).** There are $c,C$ such that for $\varepsilon\le cr^2$ and $|s|\le cr$ the equation $\partial_qp(\omega,q)=s$ has exactly one solution $q=q(\omega,s)$ in $|q|<r/8$. With $h_s(\omega)=p(\omega,q(\omega,s))-s\,q(\omega,s)$, the function
$$\mathcal E_f(s)=\int_{C_a}\big(p(\omega,0)-h_s(\omega)\big)\int_0^1D\big((1-\vartheta)h_s+\vartheta p(\cdot,0)\big)(\omega)\,d\vartheta\,d\sigma(\omega)$$
is holomorphic in $|s|<cr$, and
$$\mathcal E_f(s)=\tfrac12\int_{C_a}(s-\beta(\omega))^2(1+n(\omega,s))\,d\sigma,\qquad |n(\omega,s)|\le C(|s|^2+\varepsilon r^{-2}), \tag{8.1}$$
$n$ holomorphic in $s$. If $f$ is real on $S$, $1+f=h_K$ and $s$ is real, then $\mathcal E_f(s)=P_K(a)-A_K(a,s)$, $A_K(a,s)=\operatorname{vol}_{d-1}(K\cap\{\langle x,a\rangle=s\})$.

*Proof.* Let $\tilde p=p-\sqrt{1+q^2}$. For a unit vector $v\perp a,\omega$ let $\omega(\beta_1)=\cos\beta_1\omega+\sin\beta_1v$. With $q=\tan\beta_2$ the point $(\omega(\beta_1)+qa)/\sqrt{1+q^2}$ arises from $\omega$ by two complex rotations with angles $\beta_2$ (plane $\omega,a$) and $\beta_1$ (plane $\omega,v$), so $t\le|\operatorname{Im}\beta_1|+|\operatorname{Im}\beta_2|<r$ for $|\beta_1|,|q|\le r/4$ by (F2)(c). Hence, by Cauchy, all derivatives of $\tilde p$ in $(\omega,q)$ of order $j\le2$ are $\le C\varepsilon r^{-j}$ for $|q|\le r/8$.

*Solution $q$.* $\partial_qp=\frac q{\sqrt{1+q^2}}+\partial_q\tilde p$, and on $|q|=r/8$ the first term has modulus $\ge0.99\,r/8>|s|+|\partial_q\tilde p|$ if $c$ is small; Rouché. The zero is simple, so $q(\omega,s)$ is holomorphic in $s$, smooth in $\omega$, and $|q(\omega,s)|\le C(|s|+\varepsilon r^{-1})$.

*Difference $p(\omega,0)-h_s$.* $p'':=\partial_q^2p=1+O(|q|^2+\varepsilon r^{-2})$. With $q=q(\omega,s)$: $s-\beta(\omega)=q\int_0^1p''(\omega,\xi q)d\xi$, and $\Phi(q)=p(\omega,0)-p(\omega,q)+q\,\partial_qp(\omega,q)$ has $\Phi(0)=0$, $\Phi'=qp''$, so $p(\omega,0)-h_s(\omega)=q^2\int_0^1\xi p''(\omega,\xi q)d\xi$. Thus $p(\omega,0)-h_s(\omega)=\frac12(s-\beta(\omega))^2(1+n_1)$, $1+n_1=2\int_0^1\xi p''(\omega,\xi q)d\xi\,\big(\int_0^1p''(\omega,\xi q)d\xi\big)^{-2}$, $|n_1|\le C(|s|^2+\varepsilon r^{-2})$.

*Determinant.* $|h_s-1|\le C(|q|^2+\varepsilon+|s||q|)$. As $\partial_qp=s$ at $q(\omega,s)$, $\nabla_\omega h_s=(\nabla_\omega\tilde p)(\omega,q(\omega,s))$ and $\nabla^2_\omega h_s=\nabla^2_\omega\tilde p-(p'')^{-1}\nabla_\omega\partial_q\tilde p\otimes\nabla_\omega\partial_q\tilde p=O(\varepsilon r^{-2})$. Also $p(\cdot,0)=1+f$ on $C_a$ with $|f|+|\nabla^2f|\le C\varepsilon r^{-2}$. So $D(\dots)=1+O(|s|^2+\varepsilon r^{-2})$, which gives (8.1).

*Geometric meaning.* Let $s$ be real, $K_s=\{y\in a^\perp:y+sa\in K\}$. For $y\in K_s$ and real $q$: $\langle y,\omega\rangle=\langle y+sa,\omega+qa\rangle-sq\le p(\omega,q)-sq$. For $q=q(\omega,s)$ (real by uniqueness) the point $x^*=\nabla h_K(\omega+qa)\in K$ has $\langle x^*,a\rangle=\partial_qp(\omega,q)=s$, and $\langle x^*-sa,\omega\rangle=p(\omega,q)-sq$. So $h_s$ is the support function of $K_s$ in $a^\perp$, while $p(\cdot,0)$ is that of the projection of $K$. With $\operatorname{Vol}(h)=\frac1{d-1}\int_{C_a}hD(h)d\sigma$ one has $\frac{d}{d\vartheta}\operatorname{Vol}(h_\vartheta)=\int\dot h_\vartheta D(h_\vartheta)d\sigma$ (Minkowski; symmetry of mixed volumes, valid for all $C^2$ functions), so $P_K(a)-A_K(a,s)=\mathcal E_f(s)$. $\square$

**Lemma 7(ii),(iii).** There are $c,c_3,C>0$ (depending on $d$ only) such that for $\varepsilon\le cr^2$:
(ii) $\partial_s\mathcal E_f$ has exactly one zero $s^*$ in $|s|<c_3r$, it is simple in the sense of Rouché (multiplicity one), and with $V_f(a):=\int_{C_a}\beta^2d\sigma-\frac1{|C|}\big(\int_{C_a}\beta\,d\sigma\big)^2$ (complex squares)
$$\Big|\mathcal E_f(s^*)-\tfrac12V_f(a)\Big|\le C\varepsilon r^{-2}\int_{C_a}|\partial_af|^2d\sigma . \tag{8.2}$$
(iii) If $f$ is real on $S$ and $1+f=h_K$, then $P_K(a)-M_K(a)=\mathcal E_f(s^*)$.

*Proof.* (ii) If $\varepsilon=0$ everything is trivial. Let $\bar\beta=\frac1{|C|}\int\beta\,d\sigma$, $I_j=\int_{C_a}|\beta|^jd\sigma$, and $|\beta|\le C_2\varepsilon r^{-1}$ (Cauchy). Let $R$ satisfy $4C_2\varepsilon r^{-1}\le R$, $2R\le c\,r$ with $c$ from (i). By (8.1), $|n|\le\nu_R:=C(4R^2+\varepsilon r^{-2})$ for $|s|\le2R$, so $|\partial_sn|\le\nu_R/R$ for $|s|\le R$; also $|s-\beta|\le2R$ there. Differentiating (8.1),
$$\Big|\partial_s\mathcal E_f(s)-|C|(s-\bar\beta)\Big|=\Big|\int(s-\beta)n\,d\sigma+\tfrac12\int(s-\beta)^2\partial_sn\,d\sigma\Big|\le2\nu_R\int_{C_a}|s-\beta|\,d\sigma\qquad(|s|\le R). \tag{8.3}$$
On $|s|=R$ we have $|C||s-\bar\beta|\ge\frac34|C|R$, and the right side of (8.3) is $\le4\nu_R|C|R$. So if $\nu_R<\frac18$, by Rouché $\partial_s\mathcal E_f$ has exactly one zero in $|s|<R$. This applies to $R=c_3r$ ($c_3$ small, then $c$ small) and also to $R_0=4C_2\varepsilon r^{-1}$. Hence the unique zero $s^*$ in $|s|<c_3r$ lies in $|s|<R_0$, where (8.3) holds with $\nu:=\nu_{R_0}\le C'\varepsilon r^{-2}$. At $s=s^*$ (8.3) gives $|C||s^*-\bar\beta|\le2\nu(|C||s^*|+I_1)$, thus $|s^*|\le2I_1/|C|$ and $|s^*-\bar\beta|\le C\nu I_1$. Finally
$$\mathcal E_f(s^*)=\tfrac12\int(s^*-\beta)^2d\sigma+\tfrac12\int(s^*-\beta)^2n\,d\sigma=\tfrac12V_f(a)+\tfrac{|C|}2(s^*-\bar\beta)^2+O\Big(\nu\int|s^*-\beta|^2d\sigma\Big),$$
and both error terms are $\le C\nu I_2$ because $I_1^2\le|C|I_2$, $\nu\le1$.

(iii) For real $f$, $\overline{\mathcal E_f(\bar s)}=\mathcal E_f(s)$, so $s^*$ is real by uniqueness. By (i), $A_K(a,s)=P_K(a)-\mathcal E_f(s)$ for real $|s|<cr$, so $\partial_sA_K(a,s^*)=0$. As $h_K\ge1-\varepsilon\ge\frac12$, $K$ contains the ball of radius $\frac12$ about $0$ and $A_K(a,\cdot)>0$ near $s^*$. By the Brunn–Minkowski theorem $A_K(a,\cdot)^{1/(d-1)}$ is concave on the interval where it is positive; a zero of its derivative is a global maximum. So $M_K(a)=A_K(a,s^*)$. $\square$

*Numerical check (d = 3, not part of the proof).* For random $f$ with odd and even part of sizes $\varepsilon=3\cdot10^{-2},\dots,10^{-3}$, the area difference $P_K(u)-A_K(u,s)$ computed directly from boundary points agrees with $\frac12\int(s-\partial_uf)^2$ up to a relative error proportional to $\varepsilon$ (ratio $0.944\to0.998$ and $1.024\to1.0008$).

## 9. Lemma 8 (from an open set of directions to all complex directions)

**Lemma 8.** Let $\rho>0$, $0<r\le\min(1,\rho/2)$, let $K$ be a convex body with $h_K=1+f$ on $S$, $f$ holomorphic on $Q_\rho$, $|f|\le\varepsilon\le cr^2$ ($c$ from Lemma 7), and let $M_K$, $P_K$ be constant on a non-empty open set $U\subset S$. Then there are constants $c_K,c_K'\in\mathbb R$ such that

(i) $P_K-M_K=c_K$ on $S$, and for every orthonormal pair $(a,b)$ and every $|\operatorname{Im}\tau|<\rho-r$, with $A_\tau(x)=df_{R_\tau x}(R_\tau a)$ and $\mathcal V_f(\tau)$ as in (F4),
$$\big|c_K-\tfrac12\mathcal V_f(\tau)\big|\le C\varepsilon r^{-2}\int_{C_a}|A_\tau|^2\,d\sigma ;$$
(ii) $\;Lf(z)+Lf(-z)+\mathcal N(f)(z)+\mathcal N(f)(-z)=2c_K'\;$ for all $z\in Q_\rho$.

*Proof.* (i) Fix a pair $(a,b)$ and let $f^\tau=f\circ R_\tau$. For $|\operatorname{Im}\tau|<\rho-r$ it is holomorphic on $Q_r$ and $|f^\tau|\le\varepsilon$ there, by (F2)(c). So Lemma 7 applies to $f^\tau$ at the point $a$; note $\partial_af^\tau(x)=A_\tau(x)$ and $V_{f^\tau}(a)=\mathcal V_f(\tau)$. Put $\mathcal V(\tau)=\mathcal E_{f^\tau}(s^*(\tau))$, $s^*(\tau)=s^*(f^\tau)$. The function $(s,\tau)\mapsto\mathcal E_{f^\tau}(s)$ is holomorphic: $p$ is holomorphic in $(q,\tau)$ and smooth in $\omega$, and $q(\omega,s,\tau)$ is a simple zero, so it depends holomorphically on $(s,\tau)$; by the formulas for $h_s$, $\nabla_\omega h_s$, $\nabla^2_\omega h_s$ in the proof of Lemma 7(i) these are holomorphic in $(s,\tau)$ too, with bounds uniform in $\omega$. The zero $s^*(\tau)$ of $\partial_s\mathcal E_{f^\tau}$ is simple and unique in $|s|<c_3r$, so it is holomorphic in $\tau$, and so is $\mathcal V$.

For real $\tau$, $1+f^\tau=h_K\circ R_\tau=h_{K'}$ with $K'=R_\tau^{-1}K$, and Lemma 7(iii) gives $\mathcal V(\tau)=P_{K'}(a)-M_{K'}(a)=P_K(R_\tau a)-M_K(R_\tau a)$.

Let $c_K$ be the constant value of $P_K-M_K$ on $U$, $u_0\in U$, $u_1\in S$. Choose the pair with $a=u_0$ such that $u_1=\gamma(\tau_1)$, $\tau_1\in\mathbb R$. Then $\mathcal V(\tau)=c_K$ for real $\tau$ near $0$, hence in the whole strip, and at $\tau_1$ we get $P_K(u_1)-M_K(u_1)=c_K$. So $P_K-M_K=c_K$ on $S$. Now take any pair $(a,b)$: $\mathcal V=c_K$ on $\mathbb R$, hence in the strip, and (8.2) for $f^\tau$ is the claim.

(ii) $P_K(R_\tau a)=\frac1{d-1}\int_{C_a}h^\tau D(h^\tau)d\sigma$ with $h^\tau=1+f^\tau|_{C_a}$ is, for real $\tau$, the restriction of a holomorphic function of $\tau$, $|\operatorname{Im}\tau|<\rho$. As before (great circle through $u_0\in U$ and $u_1$) $P_K$ is constant on $S$. Since $h_K\in C^2$, the surface area measure of $K$ has the density $\det(\nabla^2h_K+h_KI)=1+Lf+\mathcal N(f)$ on $S$, and Cauchy's formula reads
$$P_K(u)=\tfrac12\int_S|\langle u,\nu\rangle|\,\big(1+Lf+\mathcal N(f)\big)(\nu)\,d\nu .$$
The cosine transform is injective on even continuous functions and maps constants to constants, so the even part of $Lf+\mathcal N(f)$ is a constant $c'_K$ on $S$; by (F3) the identity (ii) holds on $Q_\rho$. $\square$

*Quoted classical facts:* first variation of the volume, density of the surface area measure for $C^2$ support functions, Cauchy's projection formula, the Brunn–Minkowski theorem, injectivity of the cosine transform on even functions; see e.g. R. Schneider, *Convex Bodies: The Brunn–Minkowski Theory*, 2nd ed. (2014), Chapters 2, 3, 5, 7, and H. Groemer, *Geometric Applications of Fourier Series and Spherical Harmonics* (1996), Chapter 3.

## 10. Proof of Theorem 3: normalization and Case I

Let $\rho>0$ satisfy the hypothesis of Theorem 3, and suppose the conclusion fails. Then there are convex bodies $K_n$, not balls, with $h_{K_n}=1+f_n$, $f_n$ holomorphic on $Q_\rho$, $\sup_{Q_\rho}|f_n|\to0$, and $M_{K_n},P_{K_n}$ constant on non-empty open sets $U_n$.

**Normalization.** Let $f_{n,0}$ and $f_{n,1}=\langle b_n,\cdot\rangle$ be the components of $f_n$ of degree $0$ and $1$. The body $(1+f_{n,0})^{-1}(K_n-b_n)$ has the support function $1+(f_n-f_{n,0}-f_{n,1})/(1+f_{n,0})$ on $S$, constant $M$ and $P$ on $U_n$, and is not a ball. As $|f_{n,0}|+|b_n|\le C\sup_S|f_n|$ and $|z|\le e^\rho$ on $Q_\rho$, the new functions still tend to $0$ uniformly on $Q_\rho$. So we may assume in addition:
$$f_n\ \text{has no components of degree }0\text{ and }1,\qquad 0<\varepsilon_n:=\sup_{Q_\rho}|f_n|\to0 .$$
Let $r_n=\varepsilon_n^{1/4}$, $\rho_n=\rho-r_n$; for large $n$, $r_n\le\min(1,\rho/2)$ and $\varepsilon_n\le cr_n^2$, and $\varepsilon_nr_n^{-2}=\varepsilon_n^{1/2}\to0$. So Lemma 8 holds for $K_n$ with $r=r_n$; let $c_n,c_n'$ be its constants. With $\kappa=d$ put
$$M_n=\max_{\overline{Q_{\rho_n}}}(\rho_n-t(z))^\kappa|f_n(z)|\in(0,\rho^\kappa\varepsilon_n],\quad\text{attained at }z_n,\quad t_n=t(z_n),\ \delta_n=\rho_n-t_n>0,\quad \varphi_n=f_n/M_n .$$
Then
$$|\varphi_n(z)|\le(\rho_n-t(z))^{-\kappa}\ \ (z\in Q_{\rho_n}),\qquad|\varphi_n(z_n)|=\delta_n^{-\kappa}. \tag{10.1}$$
All assumptions are invariant under rotations of $K_n$, so by (F2)(b) we may assume $z_n=\gamma(it_n)$ for one fixed orthonormal pair $(a,b)$. Pass to a subsequence with $t_n\to t_*\in[0,\rho]$.

**The constants are small.**
$$|c_n|\le C_\rho M_n^2,\qquad|c_n'|\le C_\rho\varepsilon_nM_n\qquad(n\text{ large}). \tag{10.2}$$
Indeed, by (10.1) $|f_n|\le C_\rho M_n$ on $Q_{\rho/4}$ (if $\rho_n\ge\rho/2$), so by Lemma 6 first derivatives of $f_n$ and entries of $\mathcal H_{f_n}$ on $S$ are $\le C_\rho M_n$, and also $\le C_\rho\varepsilon_n$; hence $|\mathcal N(f_n)|\le C_\rho\varepsilon_nM_n$ on $S$. Integrating Lemma 8(ii) over $S$ and using $\int_S\Delta f_n=0=\int_Sf_n$ we get $c_n'|S|=\int_S\mathcal N(f_n)$. Lemma 8(i) with $\tau=0$ gives the bound for $c_n$.

**Case I: $t_*<\rho$.** By (10.1) and Montel's theorem a subsequence of $\varphi_n$ converges locally uniformly on $Q_\rho$, with all derivatives, to a holomorphic $\varphi$. It is real on $S$, has no components of degree $0$ and $1$, and $|\varphi(\gamma(it_*))|=(\rho-t_*)^{-\kappa}\neq0$.

*$\varphi$ is odd.* Divide Lemma 8(ii) by $M_n$. Since $\mathcal N(f_n)/M_n\to0$ on $S$ and $c'_n/M_n\to0$, the even part $\varphi_e$ satisfies $(\Delta+d-1)\varphi_e=0$ on $S$. The kernel of $\Delta+d-1$ is $\mathcal H_1$, which consists of odd functions. So $\varphi_e=0$.

*$V_\varphi$ is constant.* Divide Lemma 8(i), for real $\tau$, by $M_n^2$: for every $u\in S$
$$\Big|\frac{c_n}{M_n^2}-\frac12V_{\varphi_n}(u)\Big|\le C\varepsilon_nr_n^{-2}\int_{C_u}|\partial_u\varphi_n|^2d\sigma\longrightarrow0,\qquad V_{\varphi_n}(u)\to V_\varphi(u).$$
So $V_\varphi(u)=2\lim c_n/M_n^2$ for all $u\in S$. By the hypothesis of the theorem $\varphi$ is linear; as $\varphi_1=0$, $\varphi=0$. This contradicts $\varphi(\gamma(it_*))\ne0$. So Case I is impossible.

## 11. Proof of Theorem 3, Case II ($t_*=\rho$): blow-up at the boundary

Now $\delta_n\to0$, $t_n\to\rho$. Identify $E_{\mathbb C}=\mathbb C^m$ and put
$$\Phi_n(s,y)=Z(it_n-i\delta_ns,\sqrt{\delta_n}\,y),\quad \Psi(s,y)=1+\operatorname{Re}s-\frac{|y|^2-e^{-2\rho}\operatorname{Re}(y\cdot y)}{2\sinh2\rho},\quad\Omega=\{\Psi>0\}\subset\mathbb C\times\mathbb C^m .$$
$\Omega$ is convex, $\Phi_n(0,0)=z_n$. **Claim:** locally uniformly on $\mathbb C\times\mathbb C^m$
$$\rho_n-t(\Phi_n(s,y))=\delta_n(\Psi(s,y)+o(1)). \tag{11.1}$$
Here $\eta=\operatorname{Im}(it_n-i\delta_ns)=\rho_n-\delta_n(1+\operatorname{Re}s)$, so by Lemma 2(i) $\cosh2t(\Phi_n)=\cosh2\eta+\delta_n(|y|^2-e^{-2\eta}\operatorname{Re}y\cdot y)+O(\delta_n^2)=\cosh2\rho_n-2\sinh(2\rho)\,\delta_n(\Psi+o(1))$, and (11.1) follows.

**Limits.** Let $F_n=\delta_n^\kappa\,\varphi_n\circ\Phi_n$ and $F_n^-=\delta_n^\kappa\,\varphi_n\circ(-\Phi_n)$. By (10.1), (11.1) they are defined on any compact subset of $\Omega$ for large $n$ and bounded by $(\Psi+o(1))^{-\kappa}$. By Montel, for a subsequence, $F_n\to F$, $F_n^-\to F^-$ locally uniformly on $\Omega$ with all derivatives, $F,F^-$ are holomorphic and
$$|F|,|F^-|\le\Psi^{-\kappa},\qquad|F(0,0)|=1 . \tag{11.2}$$

**$F^-=-F$.** Multiply Lemma 8(ii) for $z=\Phi_n(s,y)$ by $\delta_n^{\kappa+2}/M_n$. In the chart $\partial_\tau=\frac i{\delta_n}\partial_s$, $\partial_\Lambda=\delta_n^{-1/2}\partial_y$, so (7.1) gives $\frac{\delta_n^{\kappa+2}}{M_n}(\Delta f_n)(\Phi_n)=-\partial_s^2F_n+O(\delta_n)$, and the same for $-\Phi_n$, $F_n^-$, because $\Delta$ commutes with $z\mapsto-z$. The term $(d-1)f_n$ contributes $O(\delta_n^2)$. By Lemma 6 (with $\delta=r_n$, $G=\varepsilon_n$) all entries of $\mathcal H_{f_n}$ on $Q_{\rho_n}$ are $\le C_\rho\varepsilon_nr_n^{-2}\to0$, and (with $\delta=\frac12(\rho_n-t)$, $t=t(\Phi_n)$, $G\le CM_n\delta_n^{-\kappa}$ by (10.1)) they are $\le CM_n\delta_n^{-\kappa-2}$ at $\pm\Phi_n(s,y)$, locally uniformly in $\Omega$; so $\frac{\delta_n^{\kappa+2}}{M_n}|\mathcal N(f_n)(\pm\Phi_n)|\le C\varepsilon_nr_n^{-2}\to0$. By (10.2) $\frac{\delta_n^{\kappa+2}}{M_n}|c_n'|\to0$. In the limit $\partial_s^2(F+F^-)=0$ in $\Omega$. For fixed $y$ the function $F+F^-$ is affine in $s$ on a half-plane $\operatorname{Re}s>s_y$ and tends to $0$ for $\operatorname{Re}s\to\infty$ by (11.2). So $F^-=-F$.

**Small rotations.** For $0\neq p\in E$ (real) let $k_n\in SO(d)$ be the rotation $k_na=\cos\phi\,a+\sin\phi\,e_p$, $k_ne_p=\cos\phi\,e_p-\sin\phi\,a$, $e_p=p/|p|$, $\phi=\sqrt{\delta_n}|p|$, $k_n=\mathrm{id}$ on $\{a,p\}^\perp$ ($k_n=\mathrm{id}$ for $p=0$). **Claim:** on every compact subset of $\mathbb C\times\mathbb C^m$ one has, for large $n$, $k_n\Phi_n=\Phi_n\circ g_n$ with holomorphic maps $g_n$ and $g_n\to g_p$ uniformly there,
$$g_p(s,y)=\big(s+e^{-\rho}(y\cdot p+\tfrac12|p|^2\cosh\rho),\;y+p\cosh\rho\big),\qquad\Psi\circ g_p=\Psi. \tag{11.3}$$
A point $z\in Q$ with $z\cdot(a-ib)\ne0$ is $Z(\tau,\Lambda)$ with $e^{-i\tau}=z\cdot(a-ib)$ and $\Lambda$ its $E_{\mathbb C}$-component. For $z=\Phi_n(s,y)$: $z\cdot(a-ib)=e^{t_n-\delta_ns}$, $z\cdot a=\cosh\rho+o(1)$. Since $k_n^{-1}(a-ib)=a-ib-(1-\cos\phi)a-\sin\phi\,e_p$,
$$k_nz\cdot(a-ib)=e^{t_n-\delta_ns}-\delta_n\big(\tfrac12|p|^2\cosh\rho+y\cdot p+o(1)\big),$$
which for large $n$ is $e^{t_n-\delta_ns'}$ with $s'=s+e^{-\rho}(y\cdot p+\frac12|p|^2\cosh\rho)+o(1)$ (principal logarithm of the quotient, which is $1+O(\delta_n)$). The $E_{\mathbb C}$-component changes only in the direction $e_p$: $k_nz\cdot e_p=z\cdot(\cos\phi\,e_p+\sin\phi\,a)=\sqrt{\delta_n}\,(y\cdot e_p+|p|\cosh\rho+o(1))$. $\Psi\circ g_p=\Psi$ follows from (11.1) and $t(k_nz)=t(z)$. (Checked numerically, $d=5$, $\rho=0.7$: the errors are $O(\delta_n)$.)

## 12. Case II continued: the limit of the identity for $P_K-M_K$

Fix a real $p\in E$ and $s_0\in\mathbb C$ with $\operatorname{Re}s_0>-1$; constants $C,c>0$ may now depend on $d,\rho,s_0$. Let $k_n$ be as in Section 11 and let $\tau_n$ be given by $\tau_n+\frac\pi2=it_n-i\delta_ns_0$; then $\operatorname{Im}\tau_n=\rho_n-\delta_n(1+\operatorname{Re}s_0)\in(0,\rho-r_n)$ for large $n$. Apply Lemma 8(i) to $K_n$ with the pair $(k_na,k_nb)$, at $\tau=\tau_n$, and substitute $x\to k_nx$: with
$$A_n(x)=d(f_n\circ k_n)_{R_{\tau_n}x}(R_{\tau_n}a),\ x\in C_a:\qquad \Big|2c_n-\int_{C_a}A_n^2d\sigma+\frac1{|C|}\Big(\int_{C_a}A_nd\sigma\Big)^2\Big|\le C\varepsilon_nr_n^{-2}\int_{C_a}|A_n|^2d\sigma. \tag{12.1}$$

**Bound for $A_n$.** With $x_1=x\cdot b$,
$$|A_n(x)|\le CM_n\big(\delta_n(1+\operatorname{Re}s_0)+c(1-|x_1|)\big)^{-\kappa-1}. \tag{12.2}$$
Indeed, let $z=R_{\tau_n}x$. By (F2)(d) $\sinh\operatorname{Im}\tau_n-\sinh t(z)=(1-|x_1|)\sinh\operatorname{Im}\tau_n$, and $\sinh'\le\cosh\rho$ on $[0,\rho]$, so $\operatorname{Im}\tau_n-t(z)\ge c(1-|x_1|)$ and $\vartheta:=\rho_n-t(z)\ge\delta_n(1+\operatorname{Re}s_0)+c(1-|x_1|)$. Lemma 6(i) with $\delta=\frac12\min(1,\vartheta)$, (10.1) and $|R_{\tau_n}a|\le e^\rho$ give $|A_n(x)|\le CM_n\vartheta^{-\kappa-1}$.

**The remainders vanish.** Let $X_n=\delta_n^{2\kappa+2-\alpha}/M_n^2$. The density of $|x_1|$ is $\le C(1-|x_1|)^{\alpha-1}$, so (12.2) yields $\int|A_n|^2d\sigma\le CM_n^2\delta_n^{\alpha-2\kappa-2}$ and $\int|A_n|d\sigma\le CM_n\delta_n^{\alpha-\kappa-1}$ (as $\kappa+1>\alpha$). Hence $X_n\varepsilon_nr_n^{-2}\int|A_n|^2\le C\varepsilon_nr_n^{-2}\to0$, $X_n(\int|A_n|)^2\le C\delta_n^{\alpha}\to0$, and $X_n|c_n|\le C\delta_n^{2\kappa+2-\alpha}\to0$ by (10.2). So (12.1) gives
$$X_n\int_{C_a}A_n^2\,d\sigma\to0. \tag{12.3}$$

**The limit of the left side.** For $x_1>0$ write $x=x_1b+\sqrt{\delta_n}\,y$, $y\in E\cong\mathbb R^m$ real, $|y|<\delta_n^{-1/2}$, $x_1=\sqrt{1-\delta_n|y|^2}$, $d\sigma=x_1^{-1}\delta_n^{\alpha}dy$. By Lemma 2(ii), $R_{\tau_n}x=Z(\tau',\sqrt{\delta_n}y)$ with $\tau'=\tau_n+\frac\pi2+i\ln x_1=it_n-i\delta_ns_n(y)$, that is
$$R_{\tau_n}x=\Phi_n(s_n(y),y),\qquad s_n(y)=s_0-\tfrac1{2\delta_n}\ln(1-\delta_n|y|^2)\to s_0+\tfrac12|y|^2 .$$
Put $\tilde F_n:=\delta_n^\kappa\,\varphi_n\circ k_n\circ\Phi_n$. It is holomorphic wherever $t(\Phi_n)<\rho_n$, in particular near all points $(s_n(y),y)$, $|y|<\delta_n^{-1/2}$, because $t(R_{\tau_n}x)\le\operatorname{Im}\tau_n<\rho_n$. (We do not write $\tilde F_n=F_n\circ g_n$ on this whole range: the point $k_nR_{\tau_n}x$ may leave the chart when $x_1$ is of order $\sqrt{\delta_n}$. On a compact subset of $\Omega$ and for large $n$ we do have $\tilde F_n=F_n\circ g_n$ by (11.3), hence $\tilde F_n\to F\circ g_p$ locally uniformly on $\Omega$ with all derivatives.) Lemma 2(ii) for the function $f_n\circ k_n$, with $f_n\circ k_n\circ\Phi_n=M_n\delta_n^{-\kappa}\tilde F_n$ and $\partial_{\tau'}=\frac i{\delta_n}\partial_s$, gives $A_n(x)=-\frac{i\,M_n}{x_1\,\delta_n^{\kappa+1}}\,\partial_s\tilde F_n(s_n(y),y)$ and
$$X_n\int_{x_1>0}A_n^2d\sigma=-\int_{|y|<\delta_n^{-1/2}}x_1^{-3}\big[\partial_s\tilde F_n(s_n(y),y)\big]^2dy. \tag{12.4}$$
For real $y$ the point $(s_0+\frac12|y|^2,y)$ lies in $\Omega$, because $\Psi=1+\operatorname{Re}s_0+\frac12|y|^2\big(1-\frac2{e^{2\rho}+1}\big)$; so the integrand converges pointwise to $[\partial_s(F\circ g_p)(s_0+\frac12|y|^2,y)]^2$. The part $|x_1|\le\frac12$ of $\int A_n^2$ is $\le CM_n^2$ by (12.2), and $X_nM_n^2\to0$. For $x_1>\frac12$ we have $1-x_1\ge\frac12\delta_n|y|^2$, so by (12.2) (a bound for $A_n$ itself, where $g_n$ plays no role) the integrand in (12.4) is $\le C(1+\operatorname{Re}s_0+c|y|^2)^{-2\kappa-2}$, integrable on $\mathbb R^m$. By dominated convergence $X_n\int_{x_1>0}A_n^2d\sigma\to-\int_{\mathbb R^m}[\partial_s(F\circ g_p)]^2(s_0+\frac12|y|^2,y)dy$.

For $x_1<0$ put $x=-x'$ and $f_n^-(z)=f_n(-z)$. From $d(f_n)_{-z}(v)=-d(f_n^-)_z(v)$ we get $A_n(x)^2=\big(d(f_n^-\circ k_n)_{R_{\tau_n}x'}(R_{\tau_n}a)\big)^2$, and the same computation with $\delta_n^\kappa\varphi_n\circ(-k_n\Phi_n)$, which converges to $F^-\circ g_p$, gives the limit with $F^-=-F$ in place of $F$: the same number. Since $g_p$ shifts $s$ by an amount independent of $s$, $\partial_s(F\circ g_p)=(\partial_sF)\circ g_p$. With $H:=(\partial_sF)^2$, (12.3) becomes
$$\int_{\mathbb R^m}H\big(g_p(s_0+\tfrac12|y|^2,\,y)\big)\,dy=0\qquad\text{for all }p\in\mathbb R^m,\ \operatorname{Re}s_0>-1. \tag{12.5}$$

## 13. Case II finished: (12.5) forces $\partial_sF(s,0)=0$

Put $\varsigma_0=1-\tanh\rho=\frac2{e^{2\rho}+1}\in(0,1)$. For real $y$: $\Psi(s,y)=1+\operatorname{Re}s-\frac{\varsigma_0}2|y|^2$, since $\frac{1-e^{-2\rho}}{\sinh2\rho}=\frac2{e^{2\rho}+1}$. Cauchy's estimate in $s$ and (11.2) give $|\partial_sF|\le C\Psi^{-\kappa-1}$, so
$$|H|\le C\,\Psi^{-2\kappa-2}\quad\text{on }\Omega. \tag{13.1}$$

**Step 1 (translation).** In (12.5) substitute $y\to y-p\cosh\rho$ and put $P=p\sinh\rho\in\mathbb R^m$. As $\cosh\rho-e^{-\rho}=\sinh\rho$, the first argument becomes
$$s_0+\tfrac12|y|^2-y\cdot p\,(\cosh\rho-e^{-\rho})+\tfrac12|p|^2\cosh\rho\,(\cosh\rho-e^{-\rho})=s_0+\tfrac12|y|^2-y\cdot P+\tfrac12\coth\rho\,|P|^2,$$
and the second one is $y$. Let $\Gamma>\coth\rho$; replacing $s_0$ by $s_0+\frac12(\Gamma-\coth\rho)|P|^2$ and completing the square we get, with $\varsigma=1-\frac1\Gamma$,
$$\int_{\mathbb R^m}H\Big(s_0+\tfrac\Gamma2\big|P-\tfrac y\Gamma\big|^2+\tfrac\varsigma2|y|^2,\;y\Big)dy=0\qquad\text{for all }P\in\mathbb R^m,\ \operatorname{Re}s_0>-1. \tag{13.2}$$
$\Gamma$ runs through $(\coth\rho,\infty)$, i.e. $\varsigma$ runs through $(\varsigma_0,1)$.

**Step 2 (integration over $P$).** At the points in (13.2) $\Psi=1+\operatorname{Re}s_0+\frac\Gamma2|P-\frac y\Gamma|^2+\frac{\varsigma-\varsigma_0}2|y|^2$. By (13.1) and $4\kappa+4>2m$ the double integral over $(y,P)\in\mathbb R^{2m}$ converges absolutely. By Fubini, with $P'=P-y/\Gamma$,
$$\int_{\mathbb R^m}J_\varsigma\big(s_0+\tfrac\Gamma2|P'|^2\big)dP'=0,\qquad J_\varsigma(s):=\int_{\mathbb R^m}H\big(s+\tfrac\varsigma2|y|^2,y\big)dy .$$
In polar coordinates: $\int_0^\infty J_\varsigma(s_0+v)v^{\alpha-1}dv=0$ for all real $s_0>-1$ ($\alpha=m/2$). Since $|J_\varsigma(s)|\le C_\varsigma(1+s)^{-2\kappa-2+m/2}$ and $2\kappa+2-\frac m2>\frac m2+\frac12$, Lemma 3 gives $J_\varsigma(s)=0$ for all real $s>-1$ and all $\varsigma\in(\varsigma_0,1)$.

**Step 3 (continuation in $\varsigma$).** Fix a real $s>-1$. For $\operatorname{Re}\varsigma>\varsigma_0$ and real $y$, $\Psi(s+\frac\varsigma2|y|^2,y)=1+s+\frac{\operatorname{Re}\varsigma-\varsigma_0}2|y|^2$; so by (13.1) $\varsigma\mapsto J_\varsigma(s)$ is holomorphic in $\{\operatorname{Re}\varsigma>\varsigma_0\}$ and therefore vanishes for all $\varsigma>\varsigma_0$. For $\varsigma\ge1$ substitute $y=v/\sqrt\varsigma$:
$$\int_{\mathbb R^m}H\big(s+\tfrac12|v|^2,\,v/\sqrt\varsigma\big)dv=0,\qquad \Psi\big(s+\tfrac12|v|^2,v/\sqrt\varsigma\big)\ge1+s+\tfrac{1-\varsigma_0}2|v|^2 .$$
Let $\varsigma\to\infty$ (dominated convergence): $\int_{\mathbb R^m}H(s+\frac12|v|^2,0)dv=0$, i.e. $\int_0^\infty H(s+v,0)v^{\alpha-1}dv=0$ for all real $s>-1$. By Lemma 3, $H(s,0)=0$.

**Step 4.** So $\partial_sF(s,0)=0$ for $\operatorname{Re}s>-1$, $F(\cdot,0)$ is constant, and by (11.2) it tends to $0$ as $s\to\infty$. Hence $F(0,0)=0$, which contradicts $|F(0,0)|=1$. Case II is impossible as well, and Theorem 3 follows. $\blacksquare$

*Order of constants:* $\rho$ (given) $\to\kappa=d\to$ sequence $K_n$, $\varepsilon_n\to r_n=\varepsilon_n^{1/4}\to\rho_n\to M_n,z_n,\delta_n$. The hypothesis of Theorem 3 is used only in Case I. The number $\varepsilon$ is not explicit (compactness). No hypothesis was added. **Theorem 3: PROVED.**

## 14. Theorem 2 and Corollary 4

**Theorem 2.** Let $\rho_d$ be the number of Theorem 1. By Theorem 1 the hypothesis of Theorem 3 holds for $\rho=\rho_d$. Let $\varepsilon_d$ be the number $\varepsilon$ which Theorem 3 gives for $\rho=\rho_d$. Then the statement of Theorem 2 is the conclusion of Theorem 3. **PROVED.** $\blacksquare$

**Corollary 4.** Take $\rho_d,\varepsilon_d$ from Theorem 2; let $\rho>\rho_d$ and $A<\infty$. Let $\eta\in(0,1]$ be so small that
$$\eta^{\,1-\rho_d/\rho}\,(A+1)^{\rho_d/\rho}\le\varepsilon_d. \tag{14.1}$$
Let $K$ be as in the corollary and $f=h_K-1$. The Hausdorff distance of two convex bodies is the maximum over $S$ of the difference of their support functions, so $|f|\le\eta$ on $S$; and $|f|\le A+1$ on $Q_\rho$. Let $z\in Q_{\rho_d}$, $z=\gamma(it)$ for a pair $(a,b)$, $0\le t<\rho_d$. The function $g(\tau)=f(\gamma(\tau))$ is holomorphic in $|\operatorname{Im}\tau|<\rho$, bounded by $A+1$, and bounded by $\eta$ on $\mathbb R$. By Hadamard's three lines theorem in $0\le\operatorname{Im}\tau\le\rho'$, $\rho'\uparrow\rho$,
$$|f(z)|=|g(it)|\le\eta^{1-t/\rho}(A+1)^{t/\rho}\le\eta^{1-\rho_d/\rho}(A+1)^{\rho_d/\rho}\le\varepsilon_d ,$$
where the second inequality holds since $\eta\le1\le A+1$. So $f$ is holomorphic on $Q_{\rho_d}$ with $|f|\le\varepsilon_d$ there, $M_K$ and $P_K$ are constant on $S$, and Theorem 2 says that $K$ is a Euclidean ball. **PROVED**, with the explicit dependence (14.1) of $\eta$ on $\rho,A,\rho_d,\varepsilon_d$. (It is enough that $M_K,P_K$ are constant on a non-empty open set.) $\blacksquare$

## 15. Verdicts, deciding points, checks

| claim | verdict | level | extra hypothesis |
|---|---|---|---|
| Theorem 1 (all $d\ge3$) | **PROVED** | 1 | none; holds even for complex-valued odd $\varphi$ |
| Theorem 2 (all $d\ge3$, open set of directions) | **PROVED** | 1 | none |
| Theorem 3 (all $d\ge3$, open set of directions) | **PROVED** | 1 | none |
| Corollary 4 (all $d\ge3$) | **PROVED** | 1 | none; $\eta$ explicit in terms of $\varepsilon_d$, see (14.1) |

$\rho_d$ (Theorem 1) and $\varepsilon$ (Theorem 3) come from compactness arguments and are not explicit.

**The points that decide the validity.**
1. *Lemma 5 is uniform in the frequency.* On $C_u$ the tangential variable $\lambda e$ has length $\lambda\le\min(1,\sqrt{2s})$, while the domain of holomorphy allows length $\frac14e^{\eta}\min(1,\sqrt{\delta})$ with $\delta\ge s$. So the relative error is $O(e^{-\eta})$ no matter how close to the boundary one is; the factor $x_1^2$ coming from "only degrees $n\ge3$" compensates $e^{-\eta}=e^{-t}/x_1$ for small $x_1$.
2. *The exponents in Lemma 4 match exactly* ($q$ for $f$, $2q-\alpha$ for $\mathcal Q[f]$): near the boundary $\mathcal Q[f]$ is, to leading order, the fractional integral of order $\alpha=\frac{d-2}2$ of $f^2$, and no power of $1-|w|$ is lost. This is why the high frequencies cannot spoil the inequality $M\le C_*e^{-\rho/2}M$.
3. *Theorem 3 for a fixed (possibly small) $\rho$.* There the tangential variable does not disappear in the boundary limit. The identities (12.5) for all real $p$ (small rotations) replace the one-variable argument; Section 13 shows that they are enough. The cubic and higher terms of $P_K-M_K$ are harmless because they enter as a factor $1+n$ with $n=O(\varepsilon_nr_n^{-2})\to0$ inside the same quadratic integral (Lemma 7), and the weight is taken on $Q_{\rho_n}$, $\rho_n=\rho-\varepsilon_n^{1/4}$.

**Where the hypotheses are used.** Oddness of $\varphi$ in Theorem 1: $A(-x)=A(x)$ on $C_a$ (the two ends of the cycle do not cancel) and absence of the degrees $0,2$. In Theorem 3 oddness of the limit is not assumed, it is derived from the constancy of $P_K$ (Case I: $\varphi_e=0$; Case II: $F^-=-F$).

**Numerical checks** (folder `n110_blind_code`, not part of the proofs): `check1.py` the chart $Z$, the formula of Lemma 2(ii), (F2)(c); `check2.py` $P_K-A_K$ against $\frac12\int(s-\partial_uf)^2$, $d=3$; `check3.py` the limit (11.3), $\Psi\circ g_p=\Psi$, (11.1), and (7.1), $d=5$; `check4.py` the limit formula of Section 12 for $f=(z\cdot a)^N$ with $p\ne0$, complex $s_0$, $d=3,4,5,8$, $\rho=0.2,0.7,2$: exact/predicted $=1+O(1/N)$; `check5.py` Lemma 5 for random sums of null-vector powers, $d=3,5$, $\rho=5,\dots,11$: $\varrho^qe^{\rho}|A-B|/M$ stays bounded uniformly in $\rho$ and in the degrees (3 to 41); the sample maximum was about $18$, no value of the constant is claimed; `check6.py` Lemma 4: minimization of the quotient over even polynomials of degree $\le8,16,40$ gives $0.153,0.153,0.153$ ($d=3$), $0.121,0.113,0.103$ ($d=4$), $0.071,0.058,0.044$ ($d=5$). The slow decrease for $d=4,5$ does not go to $0$: in the boundary regime there is an explicit positive bound (remark after Lemma 4), and for $d=4$ the minimum levels off (`check7.py`: $0.111,0.103,0.104$ for degree $\le20,40,80$).

**Second reading.** After the first version was complete, the text was read once more by a fresh reader who had only the statements file and this report. No error in a statement or in the logic was found; one formal gap was found and repaired: in Section 12 the relation $\tilde F_n=F_n\circ g_n$ had been written on the whole range $|y|<\delta_n^{-1/2}$, although $g_n$ exists only on compact sets (see the remark before (12.4)). The other changes were clarifications (basis in Lemma 6(ii), holomorphy in $(s,\tau)$ in Lemma 8, notation in Section 13).

**Not re-proved, only quoted:** irreducibility and inequivalence of the $SO(d)$-modules $\mathcal H_n$, the addition theorem, the generating function of the Gegenbauer polynomials; the classical facts on convex bodies listed at the end of Section 9; Montel, Rouché, Schwarz, Hadamard three lines.

