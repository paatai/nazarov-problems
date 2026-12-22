Curated by Paata Ivanisvili

# Blind reconstruction B (level 1): group [II] of `blind_statements_A_v2.md` (problem N094)

Started 04:35 PT, Tuesday 22 December 2026. Early version, saved while working. Statements file read: md5 5ad03d4f753cd9ed40591afa9edc55d2.

## 0. Verdicts (preliminary)

| Claim | Verdict |
|---|---|
| Theorem 6 (a), (b), (c) | route found, proof to be written |
| Theorem 7 (a), (b) | route found, proof to be written |
| Theorem 8, Lemma (patterns) | route found, details open |
| Corollaries 9, 10, 11 | open |
| Theorem 12 (b), (c) | open |

## 1. Reading

Read for this task: `/tmp/work/RULES_BLIND2.md` and the statements file. No other file of the folder was opened. The git status shown at the start of this session listed names of files of this folder (among them constructor, sketch, audit and reconstruction files); nothing in them was opened.

## 2. Tools: crossings, smoothing, and the upper bound

$C,c>0$ are constants which may change; they depend only on $X$ (or $m$) and on the constants in the hypotheses. $\theta=\sqrt{1-s^2}$. For a field $g$ near $x$ (frames, scale $1/L$) $U_x(g)=(g,\nabla g)(x)$, $H_x(g)=D^2g(x)$. $(\mathrm S1)_k$ gives paths in $C^{k-1,\gamma}$, $\gamma<1$, with $\mathbb E\|F_{L,p}\|^j_{C^{k-1,\gamma}(\bar B_1)}\le C_j$ for all $j$ (Kolmogorov, Fernique), and derivatives of order $\le k$ bounded in $L^2(\mathbb P)$.

**2.1 Semigroup.** Let $f$ be a centred Gaussian field with reproducing kernel space $\mathcal H$, $f'$ an independent copy, $P_sN(f)=\mathbb E'N(sf+\theta f')$, $0\le s\le1$. If $\mathbb EN^2<\infty$ and $N=\sum N_k$ is the chaos expansion, then $P_sN=\sum s^kN_k$, $\mathbb E\|DP_sN\|_{\mathcal H}^2=\sum ks^{2k}\mathbb EN_k^2$, so

(2.1) $\operatorname{Var}N=\int_0^1\frac2s\,\mathbb E\|DP_sN\|_{\mathcal H}^2ds$, $\quad\|DP_sN\|=\sup_{\|h\|\le1}|D_hP_sN|$, $\ D_hP_sN(f)=\frac d{d\epsilon}\big|_0\mathbb E'N(sf+\theta f'+\epsilon sh)$.

**2.2 Crossings.** Let $g_\tau=g+\tau h$, $\tau\in[0,\epsilon]$, $g,h\in C^2$, on a closed manifold. A *crossing* is a zero $(x,\tau)$ of $\Psi(x,\tau)=U_x(g_\tau)$. The Jacobian of $\Psi$ there is $\pm h(x)\det H_x(g_\tau)$. If it is $\ne0$ at all crossings, there are finitely many of them; between them $Z(g_\tau)$ moves by an isotopy. At a crossing $(x,\tau)$ the zero set changes in a small ball $B$ as $\{q=-\epsilon'\}\to\{q=\epsilon'\}$ for a non-degenerate quadratic form $q$. Each of the two local sets has at most two connected pieces: (1,0) or (0,1) for index $0,m$; one side 2 and one side 1 for index $1,m-1$, $m\ge3$; (2,2) for $m=2$, index 1; (1,1) otherwise. Therefore

(2.2) $N$ changes by at most 1 at each crossing: $|N(g_\epsilon)-N(g_0)|\le\#\{\text{crossings}\}$.

(For (2,1): two pieces are replaced by one piece containing their boundary, the change is $0$ or $-1$; for (2,2), $m=2$, four end points are joined in the other way, the change is $0$ or $\pm1$.) The same holds with a constant $C(m)$ for the number of components of $\{g=\ell\}$ or $\{g\ge\ell\}$ contained in the interior of a cube $\Lambda$, if one counts as crossings the zeros of $(g_\tau-\ell,\nabla_Sg_\tau)$ on every open face $S$ of $\Lambda$, $0\le\dim S\le m$: when no such zero occurs, the pair $(\Lambda,\{g_\tau=\ell\})$ moves by an isotopy which preserves the faces, and at a non-degenerate zero the local sets have at most $C(m)$ pieces.

If $g$ is a Gaussian field (possibly not centred) with $C^{2,\gamma}$ paths, and $U_x(g)$ has a covariance bounded below, then a.s. $\det\Psi'\ne0$ at all crossings with $h(x)\neq0$ and there are none with $h(x)=0$ (Bulinskaya's lemma, e.g. Adler–Taylor, *Random Fields and Geometry*, Lemmas 11.2.10–11.2.12, applied to the $C^{1,\gamma}$ field $\Psi$ on $X\times[0,\epsilon]$ and to $x\mapsto U_x(g_\tau)$ on $\{h=0\}$ by approximation), and by the Kac–Rice formula

(2.3) $\mathbb E\#\{\text{crossings}\}=\int_0^\epsilon\int|h(x)|\,\mathbb E\bigl[|\det H_x(g_\tau)|\,\big|\,U_x(g_\tau)=0\bigr]\,p_{U_x(g_\tau)}(0)\,dx\,d\tau .$

(If $h$ vanishes on a set of positive measure, replace $h$ by $h+\epsilon'h_1$ and let $\epsilon'\to0$; only "$\le$" is needed.)

**2.3 The bound for $DP_sN$.** Apply this with $g=sf+\theta f'$ for fixed $f$ and $sh$ in place of $h$. For $0<s<1$, $\theta f'$ makes $U_x$ non-degenerate. Divide by $\epsilon\to0$ (the integrand in (2.3) is continuous in $\tau$):
$$|D_hP_sN(f)|\le Cs\int|h(x)|\,\mathfrak g_s(x;f)\,dV_L(x),\qquad\mathfrak g_s(x;f)=\mathbb E'\bigl[|\det H_x(g)|\big|U_x(g)=0\bigr]p_{U_x(g)|f}(0),\tag{2.4}$$
and for a cube the sum of the analogous integrals over the faces.

**Lemma 2.1.** Assume $(\mathrm S1)_3$, $(\mathrm S2)$. There is $r_0>0$ such that for every ball $Q$ of radius $r_0$ (in the metric $d_L$) and $0<s<1$: $\mathbb E\bigl(\int_Q\mathfrak g_s\,dV_L\bigr)^2\le C\theta^{-1}(1+\log\frac1\theta)$. The same holds for faces of dimension $j$, $0\le j\le m$, of a cube in $\mathbb R^m$.

*Proof.* Let $g^1=sf+\theta f'$, $g^2=sf+\theta f''$ with independent copies $f',f''$. Then $\mathbb E\,\mathfrak g_s(x)\mathfrak g_s(y)=\mathbb E[|\det H_x(g^1)||\det H_y(g^2)|\,|\,U_x(g^1)=0,U_y(g^2)=0]\,p(0,0)$, $p$ the joint density of $(U_x(g^1),U_y(g^2))$. The conditional expectation is $\le C$, since conditioning on zero values of Gaussian variables does not increase variances. Write $p(0,0)=p_{U_x(g^1)}\cdot p_{\nabla g^2(y)|U_x(g^1)}\cdot p_{g^2(y)|U_x(g^1),\nabla g^2(y)}$. The first factor is $\le C$. In the third the conditional variance is at least $\operatorname{Var}(\theta f''(y)|\nabla f''(y))\ge a^2\theta^2$; so it is $\le C\theta^{-1}$. For the second let $r=|x-y|$, $n=(y-x)/r$ and $e$ a unit vector. The conditional variance of $e\cdot\nabla g^2(y)$ is $\ge a^2\theta^2$. Moreover $\nabla g^2(y)=\nabla g^1(x)+rH_x(g^1)n+O_{L^2}(r^2+\theta)$ by $(\mathrm S1)_3$ and $g^2-g^1=\theta(f''-f')$; by $(\mathrm S2)$ the conditional standard deviation is $\ge ar-C(r^2+\theta)\ge ar/2$ if $r\le r_0$, $\theta\le r/C$. So the second factor is $\le C(\theta+r)^{-m}$, and $\int_{r\le2r_0}(\theta+r)^{-m}r^{m-1}dr\le C(1+\log\frac1\theta)$. On a face $S$ replace $\nabla$, $H$ by $\nabla_S$, $H_S$, and $m$ by $\dim S$ (conditioning on more variables only decreases the variance; for $\dim S=0$ the second factor is absent). $\square$

**Proposition 2.2.** Under $(\mathrm S1)_3$, $(\mathrm S2)$: $\mathbb EN(f_L)^2<\infty$, $\operatorname{Var}N(f_L)\le CB_LL^m$ (this is Theorem 1; I give the proof because it is used again for Theorem 12).

*Proof.* Cover $X$ by $n\le CL^m$ balls $Q_i$ of radius $r_0/L$ which can be divided into $C$ families such that centres in one family are separated. By (2.4) and Cauchy–Schwarz
$$|D_hP_sN|\le Cs\Bigl(\sum_i\sup_{Q_i}|h|^2\Bigr)^{1/2}\Bigl(\sum_i\bigl(\textstyle\int_{Q_i}\mathfrak g_s\bigr)^2\Bigr)^{1/2}\le Cs\,B_L^{1/2}\|h\|\Bigl(\sum_i\bigl(\textstyle\int_{Q_i}\mathfrak g_s\bigr)^2\Bigr)^{1/2}.$$
With Lemma 2.1 and (2.1): $\operatorname{Var}N\le CB_LL^m\int_0^1s\,\theta^{-1}(1+\log\frac1\theta)ds=CB_LL^m\int_0^1(1+\log\frac1\theta)d\theta$. This assumed $\mathbb EN^2<\infty$. In general apply it to $N\wedge j$, whose changes are not larger, and let $j\to\infty$; $\mathbb EN<\infty$ by the Kac–Rice formula for critical points. $\square$

## 3. Theorem 7

**(a)** By Theorem 1 (Proposition 2.2) it is enough to bound $B_L$. Let $\mathcal P$ be separated, $h\in\mathcal H_L$, and choose $q_p$ with $d_L(p,q_p)\le1$. Let $\delta_q\in\mathcal H_L$ represent the value at $q$ (in frames; $\langle\delta_q,\delta_{q'}\rangle=K_L(q,q')$). By duality $\sum_p|h(q_p)|^2=\sum_p|\langle h,\delta_{q_p}\rangle|^2\le\|(K_L(q_p,q_{p'}))_{p,p'}\|_{\ell^2\to\ell^2}\|h\|^2$, and by Schur's test the norm is at most
$$\sup_p\sum_{p'\in\mathcal P}|K_L(q_p,q_{p'})|\le A\sup_p\sum_{p'\in\mathcal P}(1+d_L(q_p,q_{p'}))^{-\beta}\le C\Bigl(1+\int_1^{CL}\varrho^{m-1-\beta}d\varrho\Bigr),$$
because $d_L(q_p,q_{p'})\ge d_L(p,p')-2$ and at most $C\varrho^m$ points of $\mathcal P$ lie at distance $\le\varrho$ from $p$, $\varrho\ge1$ (points in other components have $d=\infty$ and do not contribute). So $B_L\le CL^{m-\beta}$, $C\log(2L)$, $C$ for $\beta<m$, $=m$, $>m$, and $\operatorname{Var}N\le CB_LL^m$. $\square$

**(b)** Let $\hat f=D_T^{-1/2}f_T$. $\mathcal H_T=\{h=\sum_{j\in W_T}c_j\varphi_j\}$ with $\|h\|^2=D_T\sum c_j^2$. Put $u(x,t)=\sum c_j\varphi_j(x)\cosh(\lambda_jt)$. Then $(\partial_t^2+\Delta)u=0$ on $X\times\mathbb R$, $u(\cdot,0)=h$. In the metric scaled by $T$ the coefficients of this elliptic equation are uniformly smooth, so $\sup_{d_T(p,q)\le1}|h(q)|^2\le CT^{m+1}\int_{d_T(p,q)\le2}\int_{|t|\le1/T}|u|^2dt\,dV(q)$. Sum over a separated $\mathcal P$ (bounded overlap):
$$\sum_{p\in\mathcal P}\sup_{d_T(p,q)\le1}|h(q)|^2\le CT^{m+1}\int_{|t|\le1/T}\sum_jc_j^2\cosh^2(\lambda_jt)dt\le CT^m\sum c_j^2=\frac{CT^m}{D_T}\|h\|^2 ,$$
since $\lambda_j|t|\le A$. So $B_T\le CT^m/D_T$ and $\operatorname{Var}N(f_T)\le CT^{2m}/D_T$. $\square$

## 4. Theorem 12

$F$ is stationary with $C^3$ paths, so all derivatives of order $\le3$ have finite variance. $(\mathrm S2)$ holds: if $\operatorname{Var}$ of a combination $\alpha F+b\cdot\nabla F+\epsilon_0\partial_v\partial_wF$ at $0$ vanishes, then the polynomial $\alpha+ib\cdot\xi-\epsilon_0(\xi\cdot v)(\xi\cdot w)$ vanishes on the spectral support. On an open set this gives $\alpha=b=\epsilon_0=0$. On a sphere about $0$ the odd part gives $b=0$, and $(\xi\cdot v)(\xi\cdot w)$ is not constant on a sphere for $m\ge2$; so again all coefficients vanish. By compactness in $v,w$ the variances are bounded below.

Let $\Lambda=\Lambda_R$, $N=N(R)$. By 2.2–2.3 and Lemma 2.1 (which hold for level $\ell$: replace $U_x=0$ by $U_x=(\ell,0)$; the conditional second moments of $H$ are then $\le C(1+\ell^2)^m$, because the conditional mean is $\ell$ times a coefficient which is bounded: for $\theta$ small and $x\ne y$ use the regression on $(U_x(g^1),U_y(g^2))$ at the point $((\ell,0),(\ell,0))$, see the remark below) we get, with $\mathcal Q$ the unit cubes meeting $\Lambda$,

(4.1) $\operatorname{Var}N(R)\le CB(R)R^m$, $\quad B(R)=\sup_{\|h\|\le1}\sum_{Q\in\mathcal Q}\sup_Q|h|^2 .$

*Remark (level $\ell\neq0$).* I need $\mathbb E[|\det H_x(g^1)||\det H_y(g^2)|\,|\,\cdot]\,p\le C(\theta+r)^{-m}\theta^{-1}$ at the point $((\ell,0),(\ell,0))$. Let $E$ be the regression of $H_x(g^1)$ on $(U_x(g^1),U_y(g^2))=(V_1,V_2)$. With $V_2=V_1^*+W$, $V_1^*$ the best linear prediction of $V_2$ by $V_1$ and $W$ the residual, the mean of $H$ is a bounded function of $V_1$ plus $\operatorname{Cov}(H,W)\operatorname{Var}(W)^{-1}W$, whose square is $\le C\,W^T\operatorname{Var}(W)^{-1}W$. The density contains the factor $\exp(-\frac12W^T\operatorname{Var}(W)^{-1}W)$, which absorbs all powers of this quantity. So the product is $\le C(\ell)\det(\operatorname{Var}W)^{-1/2}\le C(\ell)(\theta+r)^{-m}\theta^{-1}$. $\square$

$\mathcal H=\{h(x)=\int e^{ix\cdot\xi}g(\xi)d\rho(\xi)\}$, $\|h\|^2=\int|g|^2d\rho$.

**(b)** Let $Q_0=[0,1]^m$, $s_k=\sup_{k+Q_0}\rho$, $S=\sum_{k\in\mathbb Z^m}s_k<\infty$, $h_k(x)=\int_{k+Q_0}e^{ix\cdot\xi}g\rho\,d\xi$. The function $e^{-ik\cdot x}h_k$ has spectrum in $Q_0$, so by the Plancherel–Pólya inequality $\sum_{z\in\mathbb Z^m}\sup_{z+Q_0}|h_k|^2\le C\|h_k\|_{L^2(\mathbb R^m)}^2=C'\int_{k+Q_0}|g|^2\rho^2\le C's_k\int_{k+Q_0}|g|^2\rho$. By Minkowski's and the Cauchy–Schwarz inequality $\bigl(\sum_z\sup_{z+Q_0}|h|^2\bigr)^{1/2}\le C\sum_ks_k^{1/2}\bigl(\int_{k+Q_0}|g|^2\rho\bigr)^{1/2}\le CS^{1/2}\|h\|$. So $B(R)\le CS$ and $\operatorname{Var}N(R)\le CR^m$. $\square$

**(c)** Now $h(x)=\int_{\mathbb S^{m-1}}e^{ix\cdot\omega}g(\omega)a(\omega)d\omega$ satisfies $\Delta h=-h$, so $\sup_Q|h|^2\le C\int_{2Q}|h|^2$ for unit cubes, and
$$\sum_{Q\in\mathcal Q}\sup_Q|h|^2\le C\int_{|x|\le CR}|h|^2dx\le CR\int_{\mathbb S^{m-1}}|g|^2a^2d\omega\le CR\,\|a\|_\infty\|h\|^2$$
by the Agmon–Hörmander inequality $\int_{|x|\le R}|\widehat{\phi\,d\omega}|^2dx\le CR\int|\phi|^2d\omega$ ($R\ge1$; Hörmander, *Linear Partial Differential Operators* I, Theorem 7.1.26). So $B(R)\le CR$, $\operatorname{Var}N(R)\le CR^{m+1}$. $\square$

*Remarks.* The covariance formula of Beliaev, McAuley and Muirhead is not needed in this proof, and the decay of the covariance is not used.
