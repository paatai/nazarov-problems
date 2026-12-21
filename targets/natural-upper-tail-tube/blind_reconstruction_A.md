Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `natural-upper-tail-tube`, claims P1–P8

Role: blind reconstructor, level 1 (hypotheses and claimed conclusions only). Read: `blind_statements_A.md`, `targets/ROLES.md`, the N095 sheet, and the four
verified reports allowed by the brief. No other file of this target, and no other target, was opened. Started 14:19 PT, 2026-12-21; all claims written up by 14:46 PT, self-audit and tidying until 14:55 PT.

## Verdict table (kept current)

| claim | verdict | where | remark |
|---|---|---|---|
| P1 | **VALID** (own proof) | §2, Theorem 1 | exponent $2(m+1)$ exactly as claimed, $\alpha=\pi/(4b)$ |
| P2 | **VALID** (own proof), all $1\le d\le m$ | §§3–4, Theorem 2 | $\mathbb P$ = outer probability |
| P3 | **VALID** (own proof) | §5 | needs only cells of full dimension |
| P4, $m=2$ | **VALID** (own proof; assembly with the verified tools) | §6 | speed $R^2=R^m$ |
| P4, $m\ge3$ | **VALID** (same proof) | §6 | speed $R^2$ |
| P5 | **VALID** (own proof) | §7 | outer probability; ν(ℓ) is the constant of all components |
| P6(a), (b) | **VALID** (own proof; (a) uses sheet item (11)) | §8 | (b) by a bounded Cameron–Martin shift; holds already if $\hat q\ne0$ a.e. (Remark 8.1) |
| P7 | **VALID** (own proof) | §9 | the joint density exponent becomes $(\deg Q+2)(m+1)$ |
| P8 | **VALID as far as a limited search can tell**, with corrected sheet references | §10 | known before: sheet items (9), (12), level 0 only |

## 1. Conventions and quoted facts

**Notation.** $\hat g(\xi)=\int g(x)e^{-i\xi\cdot x}dx$ (another normalisation only changes $b$). $F(x)=W(q(x-\cdot))$. $\partial^{(0)}F=F$, $\partial^{(a)}F=\partial_aF$ for
$1\le a\le m$. $B(z,r)$ is an open ball. $\Lambda(x,t)=x+[-\frac t2,\frac t2]^m$, $\Lambda^\circ$ its interior. $Z(u)$ is the zero set. log is natural. For events whose
measurability is not checked $\mathbb P$ is outer probability; every such event is bounded by inclusion in a countable union of measurable events.
In (L) we may and do assume $b>0$. Since $q\in L^1$ is not 0, $\hat q$ is continuous; (L) forces $\hat q\ne0$ a.e.

**Sources.** [RM] = `targets/rm-upper-tail/constructor_A.md` (version 2), [AU] = `targets/analytic-upper-tail/constructor_A.md` (version 2), [KL] =
`targets/kostlan-lower-tail/constructor_A.md`, [CB] = `targets/nodal-concentration-bf/constructor_B.md` (version 2). (H) is literally the hypothesis (H) of [RM] §1.2 (class
$\mathcal A_m(\tau,A,\beta)$, $\beta>m$), so every statement of [RM] §2 applies.

- **(Q1)** [RM] Lemmas 2.1, 2.3, 2.4. $|\partial^\gamma q(x+iy)|\le A_\gamma(1+|x|)^{-\beta}$ on $T_{\tau/2}$. There is a random function Ψ, a.s. holomorphic on $T_{\tau/2}$, with $\Psi|_{\mathbb R^m}=F$ (so $F\in C^\infty$);
  its law is invariant under real translations; for $X(z,\varphi)=\operatorname{Re}(e^{i\varphi}\Psi(z))$: $\sup_\varphi X(z,\varphi)=|\Psi(z)|$ and $|\operatorname{Cov}(X(z,\varphi),X(w,\psi))|\le K_0(1+|\operatorname{Re}z-\operatorname{Re}w|)^{-\beta}$.
  $(F(x),\nabla F(x))$ is nondegenerate; all its principal covariance submatrices have $\lambda_{\min}\ge\lambda_0>0$.
- **(Q2)** [RM] Lemma 2.5(P). If $X\subset\mathbb R^m$ has pairwise distances $\ge D\ge1$, $x\in X$, $b'\ge0$: $\sum_{y\in X\setminus x}(1+(|x-y|-b')_+)^{-\beta}\le(4b'+1)^m+2^\beta S_{\beta,m}(1)$. From its proof: at most $5^m2^{jm}$ points of $X$ have
  $2^jD\le|x-y|<2^{j+1}D$.
- **(Q3)** Borell–TIS (Adler–Taylor, *Random Fields and Geometry*, Thm 2.1.1, as in [RM] §1.4): an a.s. bounded centred Gaussian family (countable, or separable) with variances $\le\sigma^2$ and supremum $X$ has $\mathbb EX<\infty$ and $\mathbb P\{X-\mathbb EX>u\}\le e^{-u^2/2\sigma^2}$, $u>0$.
- **(Q4)** [RM] Lemmas 2.6, 2.7, 2.9: truncation $F=F_r+G_r$ (§6).
- **(Q5)** [KL] 9.1 (stability), **(Q6)** [KL] 9.2 (counting facts), **(Q7)** [KL] 9.4 (Hoeffding over colour classes), **(Q8)** [KL] 9.5 (few bad cells), **(Q9)** [AU] Lemma H$_\gamma$ (sums of truncated tails). Stated in §6 where used.
- **(Q10)** Milnor, *On the Betti numbers of real varieties*, Proc. AMS 15 (1964), Lemma 1: if $f_1,\dots,f_d$ are real polynomials on $\mathbb R^d$ whose gradients are linearly independent at every common real zero, then the number of common real zeros
  is at most $\prod\deg f_i$ (a consequence of Bézout's theorem).
- **(Q11)** Jensen ([RM] (Jen)): φ holomorphic near $\{|\zeta|\le\rho\}$, $\varphi(0)\ne0$: at most $\log_2(\max_{|\zeta|\le\rho}|\varphi|/|\varphi(0)|)$ zeros in $\{|\zeta|\le\rho/2\}$.

## 2. P1: the joint density at all finite point sets

To serve P7 as well, the theorem is proved under the weaker condition
$$\textstyle(\mathrm L_Q)\qquad I:=\int e^{-b|\xi|}|Q(\xi)|^2|\hat q(\xi)|^{-2}d\xi<\infty,\qquad Q\not\equiv0\text{ a complex polynomial of degree }s\ge0,\ b>0.$$
(L) is the case $Q=1$, $s=0$.

**Theorem 1 [proved].** Assume (H) and $(\mathrm L_Q)$. Put $\alpha=\pi/(4b)$ and $\beta_P=(s+2)(m+1)$. There is $C_P<\infty$ such that for all $n\ge1$, all distinct $x_1,\dots,x_n\in\mathbb R^m$ and all nonempty
$A_1,\dots,A_n\subset\{0,1,\dots,m\}$, the Gaussian vector $(\partial^{(a)}F(x_j))_{j\le n,a\in A_j}$ is nondegenerate and its density is everywhere at most
$$C_P^n\prod_{i<j}\tanh(\alpha|x_i-x_j|)^{-\beta_P}.$$
For $Q=1$ this is P1 (exponent $2(m+1)$), including the version with only some derivatives kept.

*Proof.* *Step 1 (reduction to interpolation).* Put $k_{j,a}=(\partial^{(a)}q)(x_j-\cdot)\in L^2(\mathbb R^m)$; then $\partial^{(a)}F(x_j)=W(k_{j,a})$, and for $\varphi\in L^2$ real, $\langle\varphi,k_{j,a}\rangle=\partial^{(a)}(q*\varphi)(x_j)$
($q*\varphi\in C^1$ with $\partial_a(q*\varphi)=(\partial_aq)*\varphi$, by (Q1)). Let Γ be the covariance (Gram) matrix of the vector, $\mathcal E_{j-1}=\operatorname{span}\{k_{i,a}:i<j,a\in A_i\}$, and $\Sigma_j$ the Gram matrix of the projections $k^\perp_{j,a}$, $a\in A_j$, of $k_{j,a}$
on $\mathcal E_{j-1}^\perp$. Gram–Schmidt gives $\det\Gamma=\prod_j\det\Sigma_j$. Suppose that for a fixed $j$ there are real $\varphi_b\in L^2$, $b\in A_j$, with
$$\partial^{(a)}(q*\varphi_b)(x_i)=0\ (i<j,\ 0\le a\le m),\qquad \det J=1,\quad J=\big(\partial^{(a)}(q*\varphi_b)(x_j)\big)_{a,b\in A_j}.\tag{2.1}$$
Then $\varphi_b\perp\mathcal E_{j-1}$, so $J_{ab}=\langle\varphi_b,k^\perp_{j,a}\rangle$, and the Gram inequality $|\det(\langle\varphi_b,k_a^\perp\rangle)|^2\le\det\mathrm{Gram}(\varphi)\det\mathrm{Gram}(k^\perp)$ (Cauchy–Schwarz in the exterior power) with Hadamard's inequality gives
$$1\le\det\Sigma_j\prod_{b\in A_j}\|\varphi_b\|_2^2,\qquad\text{i.e.}\quad(\det\Sigma_j)^{-1/2}\le\prod_{b\in A_j}\|\varphi_b\|_2.\tag{2.2}$$
*Step 2 (one zero of high order at each earlier point, bounded by 1 in the tube).* Fix $j$; translate so that $x_j=0$, and let $y_i=x_i-x_j\ne0$, $v_i=y_i/|y_i|$ for $i<j$. For $z\in T_b$ put $B_i(z)=\tanh(\alpha(z-y_i)\cdot v_i)$. Since
$|\operatorname{Im}(\alpha(z-y_i)\cdot v_i)|<\alpha b=\pi/4$ and $|\tanh(s+it)|^2=(\sinh^2s+\sin^2t)/(\sinh^2s+\cos^2t)<1$ for $|t|<\pi/4$, $B_i$ is holomorphic on $T_b$ with $|B_i|<1$. It is real on $\mathbb R^m$, $B_i(y_i)=0$, $|B_i(0)|=\tanh(\alpha|y_i|)$. Put
$$P(z)=\prod_{i<j}\Big(\frac{B_i(z)}{B_i(0)}\Big)^{s+2},\qquad\Pi_j:=\prod_{i<j}\tanh(\alpha|x_i-x_j|)^{-(s+2)}\ge1 .$$
$P$ is holomorphic on $T_b$, $|P|\le\Pi_j$ there, $P(0)=1$, and all derivatives of $P$ of order $\le s+1$ vanish at each $y_i$. The number of factors does not enter the bound.
*Step 3 (the test functions).* Let $D=-i\partial$ and let $Q_s$ be the homogeneous part of degree $s$ of $Q$, $Q_s\not\equiv0$. The bilinear pairing $(p,\psi)\mapsto p(\partial)\psi$ on complex homogeneous polynomials of a given degree is nondegenerate
($\partial^\gamma x^{\gamma'}=\gamma!\,1_{\gamma=\gamma'}$). $Q_s(D)$ is a nonzero operator of degree $s$, and $\partial_1Q_s(D),\dots,\partial_mQ_s(D)$ are linearly independent of degree $s+1$ (if $\sum_ac_a\xi_aQ_s\equiv0$ then $c=0$). So there are homogeneous polynomials $\psi_0$ of degree $s$ and $\psi_1,\dots,\psi_m$ of degree $s+1$, depending only on $Q$, with
$Q_s(D)\psi_0=1$ and $\partial_aQ_s(D)\psi_b=\delta_{ab}$ ($1\le a,b\le m$). (For $Q=1$: $\psi_0=1$, $\psi_b=z_b$.) Put
$$g_b(z)=e^{-z\cdot z}P(z)\psi_b(z),\qquad h_b=Q(D)g_b\qquad(0\le b\le m).$$
A derivative of order $<\deg\psi_b$ of $g_b$ vanishes at 0, and $\partial^\gamma g_b(0)=\partial^\gamma\psi_b$ if $|\gamma|=\deg\psi_b$ (as $P(0)=1$). Hence $h_0(0)=1$; for $b\ge1$: $h_b(0)=0$ and $\partial_ah_b(0)=\delta_{ab}$. At $y_i$, $g_b$ vanishes with all derivatives of order $\le s+1$, so $h_b$ and $\nabla h_b$ vanish there.
*Step 4 (norms).* For $|y|\le b/2$: $\int|g_b(x+iy)|dx\le\Pi_je^{b^2/4}\int e^{-|x|^2}|\psi_b(x+iy)|dx\le C\Pi_j$. Shifting the contour to $\operatorname{Im}z=-\frac b2\xi/|\xi|$ (allowed by the Gaussian decay, uniform for $|y|\le b/2$) gives
$|\hat g_b(\xi)|\le C\Pi_je^{-b|\xi|/2}$. Let $\hat\varphi_b=Q\hat g_b/\hat q$. By $(\mathrm L_Q)$, $\|\varphi_b\|_2^2=(2\pi)^{-m}\int|Q|^2|\hat g_b|^2|\hat q|^{-2}\le C\,I\,\Pi_j^2$. As $q\in L^1$, $q*\varphi_b\in L^2$ has Fourier transform $\hat q\hat\varphi_b=Q\hat g_b=\hat h_b$; both sides are continuous, so $q*\varphi_b=h_b$ everywhere. Replacing
$\varphi_b$ by its real part replaces $h_b$ by $\operatorname{Re}h_b$ and does not increase the norm. So (2.1) holds for every $A_j$: the matrix $J$ has $J_{00}=1$, $J_{0b}=0$ ($b\ge1$), $J_{ab}=\delta_{ab}$ ($a,b\ge1$), so $\det J=1$ also for its principal submatrix with index set $A_j$. (The entries $J_{a0}$ may be as large as $C\Pi_j$, but they do not enter $\det J$; this is why the exponent does not double.)
*Step 5.* By (2.2), $(\det\Sigma_j)^{-1/2}\le(C'\Pi_j)^{m+1}$ with $C'\ge1$ independent of $j$, $n$ and the points. In particular Γ is nondegenerate, and the density is at most
$(2\pi)^{-\frac12\sum|A_j|}(\det\Gamma)^{-1/2}\le C'^{\,n(m+1)}\prod_{i<j}\tanh(\alpha|x_i-x_j|)^{-(s+2)(m+1)}$. $\square$

## 3. Deterministic lemmas

**Lemma 3.1 [proved].** Let $B=B(z,\rho)\subset\mathbb R^d$, $P$ a real polynomial of degree $\le k-1$, $k\ge1$, $t>0$. Then $\{x\in B:|P(x)|>t\}$ has at most $(2k-1)^d$ connected components.
*Proof.* Let $V_1,\dots,V_n$ be distinct components of this open set $\mathcal W$, and $f(x)=(P(x)^2-t^2)(\rho^2-|x-z|^2)$, of degree $\le2k$. $f>0$ on $\mathcal W$; a boundary point of $V_i$ is not in $\mathcal W$, so there $|x-z|=\rho$ or $|P|=t$, and $f=0$. Pick $p_i\in V_i$, $f_0=\min_if(p_i)>0$. For $a\in\mathbb R^d$
with $2|a|\rho<f_0$, $f_a(x)=f(x)+a\cdot(x-z)$ is $\le|a|\rho$ on $\partial V_i$ and $>|a|\rho$ at $p_i$, so it has a maximum over $\bar V_i$ at some $z_i\in V_i$, and $\nabla f(z_i)=-a$. By Sard's theorem choose such an $a$ with $-a$ a regular value of $\nabla f$. The $z_i$ are distinct common zeros of the
$d$ polynomials $\partial_lf+a_l$ of degree $\le2k-1$, whose gradients are independent at every common real zero. By (Q10), $n\le(2k-1)^d$. $\square$

**Constants and one cell.** $\rho_0:=\min(1,\tau/4)$, $h_0:=\rho_0/(16m)$, $r_l:=\frac{\rho_0}4e^{-2^l}$ ($l=0,1,2,\dots$). Let σ be a $d$-cell of side $\le h_0$, $c_\sigma$ its centre, $I_\sigma$ its set of $d$ directions, $\mathbb A_\sigma\cong\mathbb R^d$ its affine hull, $u=u_\sigma=(F-\ell)|_{\mathbb A_\sigma}$. Then
$\operatorname{diam}\sigma\le\sqrt mh_0\le\rho_0/(16\sqrt m)<r_0$. Put
$$K_\sigma=\{z\in\mathbb C^m:\operatorname{dist}(\operatorname{Re}z,\sigma)\le\rho_0,\ |\operatorname{Im}z|\le\rho_0\}\subset T_{\tau/2},\qquad M_\sigma=1+|\ell|+\max_{K_\sigma}|\Psi|.$$
**Lemma 3.2 [proved].** (a) $\|D^2u(x)\|_{op}\le8M_\sigma/\rho_0^2$ for $x\in\mathbb A_\sigma$ with $\operatorname{dist}(x,\sigma)\le\rho_0/2$.
(b) Let $\mathcal O$ be a set of components Ω of $\{u\ne0\}$, each with a chosen point $z_\Omega\in\Omega\cap\sigma$. For $z\in\sigma$, $0<r\le\rho_0/2$ and $k\ge1$: $\#\{\Omega\in\mathcal O:|z_\Omega-z|<r,\ |u(z_\Omega)|>4M_\sigma(r/\rho_0)^k\}\le(2k-1)^d$.
(c) If $z_1,z_2\in\sigma$, $\nabla u(z_1)=0$, $u(z_1)\ne0$ and $z_2$ is not in the component of $\{u\ne0\}$ containing $z_1$, then $|u(z_1)|\le4M_\sigma|z_1-z_2|^2/\rho_0^2$.
*Proof.* (a) For a unit $v\in\mathbb R^{I_\sigma}$, $\phi(\zeta)=\Psi(x+\zeta v)-\ell$ is holomorphic near $\{|\zeta|\le\rho_0/2\}$ and bounded by $M_\sigma$ there (the points lie in $K_\sigma$), so $|D_v^2u(x)|=|\phi''(0)|\le2M_\sigma(\rho_0/2)^{-2}$. (b) Let $P$ be the Taylor polynomial of $u$ at $z$ of degree $\le k-1$. For
$x=z+tv$, $0\le t<r$, $|v|=1$, the function $\phi(\zeta)=\Psi(z+\zeta v)-\ell$ is bounded by $M_\sigma$ on $|\zeta|\le\rho_0$, and Cauchy's estimates give $|u(x)-P(x)|\le M_\sigma\sum_{n\ge k}(r/\rho_0)^n\le t_*:=2M_\sigma(r/\rho_0)^k$. If $|u(z_\Omega)|>2t_*$, then $|P(z_\Omega)|>t_*$. Let $V_\Omega$ be the component of
$\{x\in B(z,r):|P|>t_*\}$ containing $z_\Omega$. On $V_\Omega$, $|u|\ge|P|-t_*>0$, so $V_\Omega\subset\Omega$. Distinct Ω are disjoint, so the $V_\Omega$ are distinct, and Lemma 3.1 applies. (Ω itself may leave $B(z,r)$ and σ; this does not matter.) (c) The segment $[z_1,z_2]\subset\sigma$ leaves the component of $z_1$,
so it contains a point $p$ with $u(p)=0$; Taylor at $z_1$ and (a): $|u(z_1)|\le\frac12\cdot8M_\sigma\rho_0^{-2}|p-z_1|^2$. $\square$

**Lemma 3.3 (selection) [proved].** Let $d\ge2$, let $z_1,\dots,z_N\in\mathbb R^d$ ($N\ge2$) be distinct with mutual distances $<r_0$, and let $v_1,\dots,v_N\ge0$ satisfy
- (S1) $\#\{j:|z_j-z_i|<r_l,\ v_j<2^lk\}\le(2k)^d$ for all $i$, all $l\ge0$, all integers $k\ge1$;
- (S2) if $|z_i-z_j|<r_l$ for some $j\ne i$, then $v_i\ge2^l$.

For $S\subset[N]$ let $E(S)=\sum_{\{i,j\}\subset S}\log\frac{\rho_0}{4|z_i-z_j|}$ (every term is $>1$). Then for every $C_1\ge1$ there is a nonempty $S$ with
$$\sum_{i\in S}v_i\ \ge\ C_1E(S)+c_3N^{1/d}|S|+c_4N^{2/d},\qquad c_3=\tfrac1{336},\quad c_4=\frac1{224\cdot84^2\,C_1}.$$
*Proof.* Let $c_1=1/84$ and $n_l(i)=\#\{j:|z_j-z_i|<r_l\}\ge1$; $n_0(i)=N$.
*Step 1: for all $i$ outside a set of at most $N/2$ indices, $v_i\ge c_12^{2l/3}n_l(i)^{1/d}$ for every $l\ge0$ with $n_l(i)\ge2$.* If $c_12^{-l/3}n_l(i)^{1/d}<1$ and $n_l(i)\ge2$, this holds by (S2): $v_i\ge2^l>c_12^{2l/3}n_l(i)^{1/d}$. So the exceptional set is contained in $\bigcup_l\mathrm{Bad}_l$,
$\mathrm{Bad}_l=\{i:c_12^{-l/3}n_l(i)^{1/d}\ge1,\ v_i<c_12^{2l/3}n_l(i)^{1/d}\}$. Fix $l$ and let $Y$ be a maximal subset of $\{z_i\}$ with mutual distances $\ge r_l/2$. Each $z_i$ is at distance $<r_l/2$ from some $y\in Y$, and then $n_l(i)\le n'(y):=\#\{j:|z_j-y|<\frac32r_l\}$. If moreover $i\in\mathrm{Bad}_l$, then
$v_i<2^lX$ with $X=c_12^{-l/3}n'(y)^{1/d}\ge1$; with $k=\lceil X\rceil\le2X$, (S1) at the centre $y$ shows that at most $(2k)^d\le(4X)^d=(4c_1)^d2^{-dl/3}n'(y)$ indices of $\mathrm{Bad}_l$ are at distance $<r_l/2$ from $y$. A point $z_j$ lies within $\frac32r_l$ of at most $7^d$ points of $Y$ (disjoint balls of radius $r_l/4$
inside a ball of radius $\frac74r_l$), so $\sum_{y\in Y}n'(y)\le7^dN$ and $|\mathrm{Bad}_l|\le(28c_1)^d2^{-dl/3}N=3^{-d}2^{-dl/3}N$. The sum over $l$ is at most $\frac19(1-2^{-2/3})^{-1}N<N/2$. Let $Z'$ be the complement of $\bigcup_l\mathrm{Bad}_l$, $|Z'|\ge N/2$.
*Step 2 (energy of a good point).* For $i\in Z'$ put $V_i=v_i/(c_1N^{1/d})$; $V_i\ge1$ by Step 1 with $l=0$. Let $e_i=\sum_{j\ne i}\log\frac{\rho_0}{4|z_i-z_j|}$. If $l$ is the largest index with $|z_i-z_j|<r_l$, then $|z_i-z_j|\ge r_{l+1}$ and the $j$-th term is $\le2^{l+1}$. Hence
$e_i\le\sum_{l\ge0}2^{l+1}(n_l(i)-1)$. By Step 1, $n_l(i)-1\le N\min(1,V_i^d2^{-2dl/3})=N\min(1,(A_i2^{-l})^{2d/3})\le N\min(1,(A_i2^{-l})^{4/3})$, where $A_i=V_i^{3/2}\ge1$ and $d\ge2$ was used. So
$$e_i\le2N\Big(\sum_{2^l\le A_i}2^l+A_i^{4/3}\sum_{2^l>A_i}2^{-l/3}\Big)\le2N\Big(2A_i+\frac{A_i}{1-2^{-1/3}}\Big)\le14\,N\,V_i^{3/2}.$$
*Step 3 (random selection).* Let $\gamma=c_1/(56C_1)$, and let $S\subset Z'$ contain each $i\in Z'$ independently with probability $p_i=\gamma N^{1/d-1}V_i^{-1/2}\in(0,1]$. With $\Theta=\sum_{i\in Z'}V_i^{1/2}\ge N/2$:
$\mathbb E\sum_Sv_i=\gamma c_1N^{2/d-1}\Theta$; $\mathbb E|S|\le\gamma N^{1/d-1}\Theta$; and, assigning each pair to its member with the larger $p$,
$\mathbb EE(S)\le\sum_{i\in Z'}p_i^2e_i\le14\gamma^2N^{2/d-1}\Theta$. Hence $\mathbb E[\sum_Sv_i-C_1E(S)-c_3N^{1/d}|S|]\ge\gamma N^{2/d-1}\Theta(c_1-14C_1\gamma-c_3)=\gamma N^{2/d-1}\Theta\cdot\frac{c_1}2\ge\frac{\gamma c_1}4N^{2/d}=c_4N^{2/d}$. Some $S$ does at least as well as the mean, and it is nonempty since the value is positive. $\square$

*Why the weights.* A uniform random subset with the plain statement "$v_i\ge c\,2^ln_l(i)^{1/d}$ for most $i$ and all $l$" is not available: the exceptional proportion is the same at every scale $r_l$, and the number of scales is unbounded. The factor $2^{-l/3}$ makes the exceptional sets summable; it costs $V^{3/2}$ instead of $V$ in the energy,
which the weight $V^{-1/2}$ in $p_i$ repairs. For $d=2$ this is the borderline case and the loss would otherwise be logarithmic.

## 4. P2: joint tails in separated cells

**Theorem 2 [proved] (= P2, also under $(\mathrm L_Q)$).** Assume (H) and $(\mathrm L_Q)$. For every ℓ there are $D_1,C<\infty$, $c>0$ with
$\mathbb P\{N^*(\sigma)\ge\kappa_\sigma\ \forall\sigma\in\mathcal T\}\le\prod_{\sigma\in\mathcal T}Ce^{-c\kappa_\sigma^{p_d}}$ for all $1\le d\le m$, finite families 𝒯 of $d$-cells with centres at mutual distances $\ge D_1$, integers $\kappa_\sigma\ge1$; $p_1=1$, $p_d=2/d$ for $d\ge2$. (The cells may have different sides $\le h_0$ and different directions.)

*Choice of $D_1$.* Let α, $\beta_P,C_P$ be as in Theorem 1. By (Q2) we can fix $D_1\ge4$ with $\alpha D_1\ge1$ such that for every set $X$ with mutual distances $\ge D_1$ and $x\in X$
$$3\beta_P\sum_{x'\in X\setminus x}e^{-\alpha|x-x'|}\le1.\tag{4.1}$$
We use $-\log\tanh t=\log\frac{1+e^{-2t}}{1-e^{-2t}}\le3e^{-2t}$ for $t\ge\frac12$.

**Lemma 4.1 (suprema) [proved].** There are $t_*<\infty$, $c_*>0$ such that for every finite family $\mathcal A$ of cells with centres at mutual distances $\ge1$ and all $t_\sigma\ge t_*$: $\mathbb P\{M_\sigma>t_\sigma\ \forall\sigma\in\mathcal A\}\le\prod_{\mathcal A}e^{-c_*t_\sigma^2}$.
*Proof.* $K_\sigma\subset c_\sigma+K^*$, $K^*=\{|\operatorname{Re}z|\le2,|\operatorname{Im}z|\le\rho_0\}$, so $\mathbb E\max_{K_\sigma}|\Psi|\le m_*:=\mathbb E\max_{K^*}|\Psi|<\infty$ ((Q1), (Q3)). Let $t'_\sigma=t_\sigma-1-|\ell|$, $T=(\sum t'^2_\sigma)^{1/2}$, $w_\sigma=t'_\sigma/T$. $\Upsilon=\sum_\sigma w_\sigma\max_{K_\sigma}|\Psi|$ is the supremum of the variables $\sum_\sigma w_\sigma X(z_\sigma,\varphi_\sigma)$
over $z_\sigma$ in countable dense subsets of $K_\sigma$ and rational $\varphi_\sigma$. By (Q1), the Schur test and (Q2) ($D=1$, $b'=4$) their variances are $\le\sigma_*^2:=K_0(1+17^m+2^\beta S_{\beta,m}(1))$. For $t_*=\max(2+2|\ell|,4m_*)$: $t'_\sigma\ge t_\sigma/2\ge2m_*$, so $\mathbb E\Upsilon\le m_*\sum t'_\sigma/T\le T/2$, while $\Upsilon>T$ on
the event. (Q3) gives the bound $e^{-T^2/(8\sigma_*^2)}\le\prod e^{-t_\sigma^2/(32\sigma_*^2)}$. $\square$

**4.2. The case $d=1$.** Let $t_\sigma=2^{\kappa_\sigma/2}$. Suppose $N^*(\sigma)\ge\kappa_\sigma$ and $M_\sigma\le t_\sigma$. The zeros of $u_\sigma$ in σ are zeros of $\phi(\zeta)=\Psi(c_\sigma+\zeta v)-\ell$ with $|\zeta|\le h_0/2\le\rho_0/2$, and $|\phi|\le M_\sigma$ on $|\zeta|\le\rho_0$; by (Q11), $|F(c_\sigma)-\ell|\le M_\sigma2^{-\kappa_\sigma}\le2^{-\kappa_\sigma/2}$ (trivially if $F(c_\sigma)=\ell$).
By Theorem 1 with $A_j=\{0\}$ and (4.1), the density of $(F(c_\sigma))_{\sigma\in B}$ is $\le C_P^{|B|}e^{|B|}$ for every $B\subset\mathcal T$, so $\mathbb P(\bigcap_B\{N^*\ge\kappa_\sigma,M_\sigma\le t_\sigma\})\le\prod_B2eC_P2^{-\kappa_\sigma/2}$. Combine with Lemma 4.1 as in Step 4 below. This gives $p_1=1$.

**4.3. The case $d\ge2$.** *Step 0 (parameters).* Let $\lambda(y)=\max(1,\log\frac{\rho_0}{8|y|})$, $C_6=1+\log\frac8{\rho_0}+\log\coth\alpha$, $C_7=\beta_PC_6+1$, $C_1=2C_7$; $c_3,c_4$ from Lemma 3.3; $c_5=\frac{c_3}{4(d+1)}$; $C_K=16m/\rho_0^2$. For $\kappa_\sigma\ge\kappa_0$ ($\kappa_0\ge2$ chosen below) put
$t_\sigma=\exp(c_5\kappa_\sigma^{1/d})$ and $\mathcal G_\sigma=\{M_\sigma\le t_\sigma\}$.

*Step 1 (what the event forces).* Suppose $\mathcal G_\sigma$ and $N^*(\sigma)\ge\kappa_\sigma=:N$. Choose $N$ components $\Omega_i$ of $\{u_\sigma\ne0\}$ and critical points $z_i\in\Omega_i\cap\sigma$; put $v_i=\log(M_\sigma/|u(z_i)|)\ge0$. The $z_i$ are distinct with mutual distances $<r_0$. (S1) holds: if $v_j<2^lk$, then
$|u(z_j)|>M_\sigma e^{-2^lk}\ge4M_\sigma(r_l/\rho_0)^k$, and Lemma 3.2(b) with $r=r_l$ applies. (S2) holds by Lemma 3.2(c): if $|z_i-z_j|<r_l$ then $|u(z_i)|\le4M_\sigma r_l^2/\rho_0^2=\frac14M_\sigma e^{-2^{l+1}}$. So Lemma 3.3 gives a nonempty $S_\sigma$, $n_\sigma=|S_\sigma|$, with
$\sum_{S_\sigma}v_i\ge C_1E(S_\sigma)+c_3\kappa_\sigma^{1/d}n_\sigma+c_4\kappa_\sigma^{2/d}$.

*Step 2 (discretisation).* For $i\in S_\sigma$ let $a_i\in\mathbb Z$ with $2^{-a_i-1}<|u(z_i)|\le2^{-a_i}$, so $2^{-a_i}<2t_\sigma$; let $\delta_i=2^{-a_i}/(C_Kt_\sigma)<2/C_K\le\frac1{8m}$ and let $y_i$ be a point of $c_\sigma+\delta_i\mathbb Z^{I_\sigma}$ nearest to $z_i$. Then $|y_i-z_i|\le\frac{\sqrt d}2\delta_i\le\rho_0^2/(16\sqrt m)\le\rho_0/16$, and Lemma 3.2(a)
with Taylor's formula at the critical point $z_i$ gives
$|u(y_i)|\le2^{-a_i}+\frac{4t_\sigma}{\rho_0^2}\frac{d\delta_i^2}4\le2\cdot2^{-a_i}$ and $|\nabla u(y_i)|\le\frac{8t_\sigma}{\rho_0^2}\frac{\sqrt d\delta_i}2\le2^{-a_i}$. *Separation is not lost:* for $i\ne j$ in $S_\sigma$, Lemma 3.2(c) gives $2^{-a_i}<2|u(z_i)|\le8t_\sigma|z_i-z_j|^2/\rho_0^2$, so $\delta_i\le|z_i-z_j|^2/(2m)$ and
$|y_i-z_i|\le\frac14|z_i-z_j|$; hence $\frac12|z_i-z_j|\le|y_i-y_j|\le1$. With $\hat E_\sigma=\sum_{i<j}\lambda(y_i-y_j)$ we get $E(S_\sigma)\ge\hat E_\sigma$, and since $v_i\le\log t_\sigma+(a_i+1)\log2$,
$$2C_7\hat E_\sigma\le\sum_{i}(a_i+1)\log2+n_\sigma\log t_\sigma-c_3\kappa_\sigma^{1/d}n_\sigma-c_4\kappa_\sigma^{2/d}.\tag{4.2}$$
So $\bigcap_{\sigma\in B}(\mathcal G_\sigma\cap\{N^*(\sigma)\ge\kappa_\sigma\})$ is contained in the countable union, over all $(n_\sigma)_{\sigma\in B}$, integers $a_{\sigma,i}>-\log_2(2t_\sigma)$ and distinct grid points $y_{\sigma,i}$, $i\le n_\sigma$, within $\rho_0/16$ of σ, subject to (4.2) for each $\sigma\in B$, of the events
$$\mathcal E=\{|F(y_{\sigma,i})-\ell|\le2^{1-a_{\sigma,i}},\ |\partial_eF(y_{\sigma,i})|\le2^{-a_{\sigma,i}}\ (e\in I_\sigma)\ \ \forall\sigma\in B,\ i\le n_\sigma\}.$$

*Step 3 (probability).* Apply Theorem 1 to all points $y_{\sigma,i}$, keeping $F$ and $\partial_eF$, $e\in I_\sigma$. For two points in one cell, $|y|\le1$ and concavity give $\tanh(\alpha|y|)\ge|y|\tanh\alpha$, so $-\log\tanh(\alpha|y|)\le C_6\lambda(y)$. For points $y,y'$ of different cells σ, σ′, $|y-y'|\ge|c_\sigma-c_{\sigma'}|-\frac12\ge\frac12|c_\sigma-c_{\sigma'}|$, so
$-\log\tanh(\alpha|y-y'|)\le3e^{-\alpha|c_\sigma-c_{\sigma'}|}$, and by $n_\sigma n_{\sigma'}\le\frac12(n_\sigma^2+n_{\sigma'}^2)$ and (4.1)
$$\beta_P\sum_{\{\sigma,\sigma'\}}n_\sigma n_{\sigma'}3e^{-\alpha|c_\sigma-c_{\sigma'}|}\le\tfrac12\sum_\sigma n_\sigma^2\le\sum_\sigma(\hat E_\sigma+n_\sigma)\qquad(\text{as }\lambda\ge1\text{ gives }\tbinom{n_\sigma}2\le\hat E_\sigma).$$
Hence $\mathbb P(\mathcal E)\le\prod_{\sigma\in B}\Big[e^{C_7\hat E_\sigma}\prod_{i\le n_\sigma}eC_P2^{d+2}2^{-(d+1)a_{\sigma,i}}\Big]$. By (4.2), $e^{C_7\hat E_\sigma}\le\prod_i\big(2^{(a_{\sigma,i}+1)/2}t_\sigma^{1/2}e^{-\frac{c_3}2\kappa_\sigma^{1/d}}\big)e^{-\frac{c_4}2\kappa_\sigma^{2/d}}$. The number of grid points for given $a$ is
$\le(2/\delta)^d=(2C_Kt_\sigma2^a)^d$ (the ρ₀/16-neighbourhood of σ lies in a cube of side $\le1$, and $\delta\le1$). Everything factorises over σ and $i$, and the sum over $a>-\log_2(2t_\sigma)$ of $2^{-(d+1)a+da+a/2}=2^{-a/2}$ is $\le5t_\sigma^{1/2}$. So
$$\mathbb P\Big(\bigcap_{\sigma\in B}\mathcal G_\sigma\cap\{N^*(\sigma)\ge\kappa_\sigma\}\Big)\le\prod_{\sigma\in B}e^{-\frac{c_4}2\kappa_\sigma^{2/d}}\sum_{n\ge1}\Big(C_9t_\sigma^{d+1}e^{-\frac{c_3}2\kappa_\sigma^{1/d}}\Big)^n .$$
By the choice of $c_5$ the bracket is $C_9e^{-\frac{c_3}4\kappa_\sigma^{1/d}}\le\frac12$ for $\kappa_\sigma\ge\kappa_0$, and the bound is $\prod_Be^{-\frac{c_4}2\kappa_\sigma^{2/d}}$.

*Step 4 (conclusion).* Enlarge $\kappa_0$ so that $t_\sigma\ge t_*$ for $\kappa_\sigma\ge\kappa_0$. Drop the cells with $\kappa_\sigma<\kappa_0$ (this costs a factor $e^{c\kappa_0^{2/d}}$ per cell). For the others, split 𝒯 into the cells where $\mathcal G_\sigma$ fails and those where it holds and use $\mathbb P(X\cap Y)\le\mathbb P(X)^{1/2}\mathbb P(Y)^{1/2}$:
$$\mathbb P\{N^*(\sigma)\ge\kappa_\sigma\ \forall\sigma\}\le\sum_{\mathcal T=A\sqcup B}\prod_Ae^{-\frac{c_*}2t_\sigma^2}\prod_Be^{-\frac{c_4}4\kappa_\sigma^{2/d}}=\prod_\sigma\Big(e^{-\frac{c_*}2t_\sigma^2}+e^{-\frac{c_4}4\kappa_\sigma^{2/d}}\Big)\le\prod_\sigma Ce^{-c\kappa_\sigma^{2/d}},$$
since $t_\sigma^2=e^{2c_5\kappa_\sigma^{1/d}}\ge2c_5^2\kappa_\sigma^{2/d}$. For $d=1$ the same computation with $t_\sigma^2=2^{\kappa_\sigma}$ and §4.2 gives $\prod Ce^{-c\kappa_\sigma}$. $\square$

*Where the exponent comes from.* About $N^{1/d}$ of the $N$ critical points are kept, each costs $e^{-cN^{1/d}}$ (Taylor degree $\asymp N^{1/d}$), and the singular factor of the joint density is only $e^{C(\text{number of points})^2}$: total $e^{-cN^{2/d}}$.

## 5. P3: joint one-box tails

**Lemma 5.1 [proved].** Let $d\ge2$, $Q\subset\mathbb R^d$ compact and convex, $u\in C^2(\mathbb R^d)$ with $\nabla u\ne0$ on $Z(u)$. There is an injective map from the components Γ of $Z(u)$ contained in $Q$ to the components of $\{u\ne0\}$ that contain a critical point of $u$ lying in $Q$.
*Proof.* Γ is a compact connected $C^2$ hypersurface, open in $Z(u)$. By Jordan–Brouwer $\mathbb R^d\setminus\Gamma$ has exactly two components, $D_\Gamma$ (bounded) and $U_\Gamma$ (unbounded), and Γ is the boundary of both. $D_\Gamma\subset\operatorname{conv}\Gamma\subset Q$ (a point outside $\operatorname{conv}\Gamma$ lies in a half-space missing Γ). A thin one-sided collar of Γ inside $D_\Gamma$ is
connected and contains no zero of $u$; let $\Omega_\Gamma$ be the component of $\{u\ne0\}$ containing it. $\Omega_\Gamma$ is connected and misses Γ, so $\Omega_\Gamma\subset D_\Gamma$, $\Gamma\subset\bar\Omega_\Gamma\subset D_\Gamma\cup\Gamma\subset Q$; $u=0$ on $\partial\Omega_\Gamma$, so $|u|$ attains its maximum over $\bar\Omega_\Gamma$ at a critical point $x_\Gamma\in\Omega_\Gamma\subset Q$. *Injectivity:* if $\Omega_\Gamma=\Omega_{\Gamma'}$, $\Gamma\ne\Gamma'$, then
$\Gamma'\subset\bar\Omega_\Gamma\setminus\Gamma\subset D_\Gamma$ and likewise $\Gamma\subset D_{\Gamma'}$. But $\mathbb R^d\setminus D_\Gamma=U_\Gamma\cup\Gamma$ is connected, unbounded and misses Γ′, so it lies in $U_{\Gamma'}$; thus $\Gamma\subset U_{\Gamma'}$, a contradiction. $\square$

**Regularity at level ℓ.** Let $\Omega_*$ be the event that $F(x)\ne\ell$ for all $x\in\mathbb Q^m$ and that 0 is a regular value of the restriction of $F-\ell$ to every affine coordinate plane of dimension $\ge1$ through a rational point. Then $\mathbb P(\Omega_*)=1$ ([RM] Lemma 2.8 for $\ell=0$). *Proof for all ℓ:* there are countably many planes. For one of dimension $k$ and a closed
unit cube $U$ in it, let $g$ be the restriction of $F-\ell$ and $K_U=\sup(|\nabla g|+\|D^2g\|)$ over the 1-neighbourhood of $U$. Divide $U$ into $n^k$ cubes of side $1/n$ with centres $t_a$. If $(g,\nabla g)(t)=0$ in the $a$-th cube and $K_U\le K$, then $|g(t_a)|,|\nabla g(t_a)|\le K\sqrt k/n$, which has probability $\le C(K/n)^{k+1}$ since the density of $(g,\nabla g)(t_a)$ is
bounded (by (Q1); the level only translates it). So the probability of a singular zero in $U$ is $\le\mathbb P\{K_U>K\}+Cn^k(K/n)^{k+1}$; let $n\to\infty$, then $K\to\infty$. $\square$

**Proof of P3 [proved].** Let $n_L=\lceil L/h_0\rceil^m$ and divide $Q_c=c+[-\frac L2,\frac L2]^m$ into $n_L$ closed cubes $\sigma_{c,i}$ of side $\le h_0$. On $\Omega_*$, Lemma 5.1 gives $N(F-\ell;Q_c)\le\sum_iN^*(\sigma_{c,i})$, because a component of $\{F\ne\ell\}$ with a critical point in $Q_c$ has one in some $\sigma_{c,i}$. So
$N(F-\ell;Q_c)\ge k_c$ forces $N^*(\sigma_{c,i})\ge\lceil k_c/n_L\rceil$ for some $i=i(c)$. If the $c\in\mathcal C$ are at mutual distances $\ge D:=D_1+\sqrt mL$, the centres of $\sigma_{c,i(c)}$ are $D_1$-separated. Theorem 2 with $d=m\ge2$ and a union bound over the $n_L^{|\mathcal C|}$ maps $c\mapsto i(c)$ give
$\mathbb P\{N(F-\ell;Q_c)\ge k_c\ \forall c\}\le\prod_cn_LC\exp(-cn_L^{-2/m}k_c^{2/m})$. $\square$

## 6. P4: the upper tail at speed $R^2$

The assembly is the one of [RM] §5 (level 0, speed $R$), at level ℓ, with P2 and P3 as new inputs. It is written out in full.

**Quoted tools (hypotheses checked).**
- **(Q4)** Let χ be a radial $C_c^\infty$ cut-off, $0\le\chi\le1$, $\chi=1$ on $B(0,1)$, $\operatorname{supp}\chi\subset B(0,2)$, $\chi_r=\chi(\cdot/r)$, $F_r=(q\chi_r)*W$, $G_r=(q(1-\chi_r))*W$, $r\ge1$. Under (H): $F=F_r+G_r$; both are stationary with $C^2$ paths; the restrictions of $F_r$ to finitely many closed sets at mutual
  distances $>4r$ are independent; $\mathbb E\sup_QH^2\to0$ as $r\to\infty$ for every cube $Q$ and $H\in\mathcal H_r:=\{G_r,\partial_1G_r,\dots,\partial_mG_r\}$; and $\max_j\sum_k\sup_{x\in E_j,y\in E_k}|\operatorname{Cov}(H(x),H(y))|\le\sigma_W^2<\infty$ for $E_j=\Lambda(sj,s+4)$, $s\ge1$, with $\sigma_W$ independent of $r$ and of the index set ([RM] 2.6, 2.7, 2.9).
- **(Q5)** ([KL] 9.1) Let $w\in C^2(\mathbb R^m)$, $g\in C(\mathbb R^m)$, $\mu,\lambda>0$, Γ a compact component of $Z(w)$, $W_\Gamma=\{\operatorname{dist}(\cdot,\Gamma)<\mu/\lambda\}$. If $|w|>\mu$ or $|\nabla w|>\lambda$ at every point of $W_\Gamma$, and $\sup_{W_\Gamma}|g|<\mu$, then $Z(w+g)$ has a component $C_\Gamma\subset W_\Gamma$, and $\Gamma\mapsto C_\Gamma$ is injective on the set of such Γ. (Re-derived: along the flow of
  $\nabla w/|\nabla w|^2$ from Γ, $w$ equals the time $t$ and the speed is $<1/\lambda$, so for $|t|<\mu$ the flow stays in $W_\Gamma$ and identifies $\Gamma\times(-\mu,\mu)$ with the component $A_\Gamma$ of $\{|w|<\mu\}$ containing Γ, and $A_\Gamma\cap Z(w)=\Gamma$. $w+g$ takes both signs on the connected set $A_\Gamma$, and its zeros in $A_\Gamma$ form a compact subset of $A_\Gamma$, which is open and closed in $Z(w+g)$. The $A_\Gamma$ are pairwise
  disjoint.)
- **(Q6)** ([KL] 9.2) For bounded open $U$ and a $C^2$ random field Φ with $|\Phi|+|\nabla\Phi|>0$ on $\bar U$ a.s., $N(\Phi;U)$ is an a.s. finite random variable; so is $N(\Phi;U)1[\mathrm{Crit}_\mu(\Phi;E)=\varnothing]$, $E\supset\bar U$ compact, without the a.s. condition. Here $\mathrm{Crit}_\mu(w;A)=\{x\in A:|w(x)|\le\mu,|\nabla w(x)|\le\mu\}$.
- **(Q7)** ([KL] 9.4 applied to $M-X_j$) If $X_j\in[0,M]$, $j\in J=\bigsqcup_{a\le P}J_a$, are independent within each $J_a$, then $\mathbb P\{\sum_J(X_j-\mathbb EX_j)\ge t|J|\}\le e^{-2t^2|J|/(PM^2)}$, $t>0$ (Hölder over the $P$ classes and Hoeffding's lemma).
- **(Q8)** ([KL] 9.5) If $H$ is centred Gaussian and continuous, $E_j$ compact, $m_H^2=\max_j\mathbb E\sup_{E_j}H^2$, $\sigma_H^2=\max_j\sum_k\sup_{E_j\times E_k}|K_H|$, $\theta\in(0,1]$ and $\mu\sqrt\theta\ge2m_H$, then $\mathbb P\{\#\{j\in J:\sup_{E_j}|H|\ge\mu\}\ge\theta|J|\}\le e^{-\mu^2\theta|J|/(8\sigma_H^2)}$. (Re-derived: $\Phi=(\sum_J\sup_{E_j}H^2)^{1/2}$ is a Gaussian supremum with
  variances $\le\sigma_H^2$ by Schur, $\mathbb E\Phi\le m_H|J|^{1/2}$, and $\Phi\ge\mu(\theta|J|)^{1/2}\ge2m_H|J|^{1/2}$ on the event; use (Q3).)
- **(Q9)** ([AU] Lemma H$_\gamma$, proved there for every $\gamma\in(0,1]$) Let $S_j$, $j\in J=\bigsqcup_{a\le P}J_a$ (finite), be $\mathbb Z_{\ge0}$-valued with $\mathbb P\{S_j\ge k_j\,\forall j\in B\}\le\prod_BC'e^{-c'k_j^\gamma}$ for every $a$, $B\subset J_a$ and integers $k_j\ge1$. For $\eta'>0$ there is $M_0(C',c',\gamma,\eta',P)$ such that for integers $M\ge M_0$
  and $|J|\ge P/\eta'$: $\mathbb P\{\sum_J(S_j-M)_+\ge\eta'|J|\}\le P\exp(-\frac{c'}8(\eta'|J|/P)^\gamma)$. (Re-derived: put $x=\eta'|J|/P\ge1$, $Y_j=(S_j-M)_+$, $\theta=\frac{c'}4x^{\gamma-1}$; expand $\prod_{J_a}e^{\theta\min(Y_j,x)}$ with
  $e^{\theta\min(y,x)}=1+\sum_{k\ge1}w_k1_{y\ge k}$, where $w_k\le\theta e^{\theta k}$, $\theta k\le c'2^{-1-\gamma}k^\gamma$ for $k\le x+1\le2x$ and $w_k=0$ for $k>x+1$; since $(M+k)^\gamma\ge2^{\gamma-1}(M^\gamma+k^\gamma)$, the expectation is $\le e^{\theta A_M|J|}$ with $A_M\to0$ as $M\to\infty$; if $A_M\le\frac{\eta'}{2P}$, Chebyshev gives $e^{-\theta x/2}$ per class.)

**Faces.** Let $h=1/N_h\le h_0$, $N_h\in\mathbb N$, and let $\mathcal K_h$ be the cubical complex with vertices $h\mathbb Z^m$; its $d$-faces are $d$-cells of side $h$. For a $d$-face τ let $N^\circ(\tau)$ be the number of components of $Z(u_\tau)$ contained in $\operatorname{relint}\tau$ ($d\ge2$), resp. of zeros of $u_\tau$ in $\operatorname{relint}\tau$
($d=1$), $u_\tau=(F-\ell)|_{\mathbb A_\tau}$. On $\Omega_*$ these are finite random variables ((Q6)), and
$$N^\circ(\tau)\le N^*(\tau)\tag{6.0}$$
by Lemma 5.1 with $Q=\tau$ (trivially if $d=1$). By [RM] Lemma 3.2, with $C_m=(m-1)!(m-1)2^{m-2}$, on $\Omega_*$:
- (6.1) for a finite set ℬ of $(m-1)$-faces, at most $C_m\sum_{\tau\in\mathcal G(\mathcal B)}N^\circ(\tau)$ components of $Z(F-\ell)$ meet $\bigcup\mathcal B$, where $\mathcal G(\mathcal B)$ is the set of faces of dimension $1,\dots,m-1$ contained in a member of ℬ;
- (6.2) if $Q$ is a union of closed $m$-cubes of $\mathcal K_h$ and $\delta>h\sqrt m$, then $N^{\ge\delta}(F-\ell;\operatorname{int}Q)\le C_m\sum_{\tau\subset Q,1\le\dim\tau\le m-1}N^\circ(\tau)$.

*Proof of (6.1), (6.2) (that of [RM], written for $u=F-\ell$).* Let Φ be a face of dimension $k\ge1$ and Λ a component of the compact set $Z(u)\cap\Phi$. If Λ meets a facet Φ′ of Φ, it contains a component of $Z(u)\cap\Phi'$; distinct Λ are disjoint, so there are at most $\sum_{\Phi'}\#\{\text{components of }Z(u)\cap\Phi'\}$ such Λ (none if $k=1$: $u\ne0$ at vertices).
If Λ meets no facet, then $\Lambda\subset\operatorname{relint}\Phi$ and Λ is a component of $Z(u_\Phi)$: the component Λ′ of $Z(u_\Phi)$ containing Λ is a connected manifold, hence path connected; if $\Lambda'\not\subset\Phi$, the part of a path from Λ to a point outside Φ up to its first point on the relative boundary of Φ lies in $Z(u)\cap\Phi$ and meets Λ, so it lies in Λ, a contradiction; so $\Lambda'\subset\Phi$ and
$\Lambda'=\Lambda$. Hence $\#\{\text{components of }Z(u)\cap\Phi\}\le N^\circ(\Phi)+\sum_{\Phi'}\#\{\text{components of }Z(u)\cap\Phi'\}$, and by induction it is $\le\sum_{\tau\subset\Phi,\dim\tau\ge1}(k-\dim\tau)!\,N^\circ(\tau)$ (chains of facets). A component of $Z(u)$ meeting $\bigcup\mathcal B$ contains a component of $Z(u)\cap\Phi$ for some $\Phi\in\mathcal B$, injectively, and an $l$-face lies in
$(m-l)2^{m-1-l}$ faces of dimension $m-1$: this is (6.1). For (6.2): the complement of the $(m-1)$-skeleton is a disjoint union of open cubes of diameter $h\sqrt m<\delta$, so a component of diameter $\ge\delta$ in $\operatorname{int}Q$ meets the skeleton at a point of an $m$-cube $\subset Q$, hence a facet of that cube; apply (6.1) to the $(m-1)$-faces contained in $Q$. $\square$

**Proof of P4 [proved].** Let $\nu=\nu(\ell)$, $u=F-\ell$, $u_r=F_r-\ell$, $\eta=\varepsilon/8$. $D_1,C,c$ are from Theorem 2 and $P_{\mathcal G}=\lceil2D_1/h\rceil^m$, $M_g=\max_{1\le d\le m-1}M_0(C,c,p_d,1,P_{\mathcal G})$. Choose in this order:
1. $s\in2\mathbb N$ with $C_m(M_g+1)\,2m3^{m-1}(s/h)^{m-1}\le\eta s^m$ and $\mathbb EN(u;\Lambda^\circ(0,s+4))\le(\nu+\eta)s^m$;
2. $D,C',c'$ from P3 with $L=s$, $P_1=\lceil D/s\rceil^m$, and an integer $M\ge\max(\eta s^m,M_0(C',c',\frac2m,\eta s^m,P_1))$; $\bar\delta=\eta s^m/(3M)\in(0,1)$;
3. $\mu>0$ with $\mathbb P\{\mathrm{Crit}_{4\mu}(u;\Lambda(0,s+4))\ne\varnothing\}\le\bar\delta/2$ (possible: a.s. there is no $x$ with $F(x)=\ell$, $\nabla F(x)=0$; use compactness and monotone limits);
4. $r\ge1$ with $\mathbb P\{\sup_{\Lambda(0,s+4)}(|G_r|+|\nabla G_r|)\ge\mu\}\le\bar\delta/2$, $M\,\mathbb P\{\sup_{\Lambda(0,s+4)}|G_r|\ge\mu\}\le\eta s^m$ and $\frac\mu{m+1}(\frac{\bar\delta}{m+1})^{1/2}\ge2(\mathbb E\sup_{\Lambda(0,s+4)}H^2)^{1/2}$ for $H\in\mathcal H_r$; $p=\lfloor(s+4+4r)/s\rfloor+1$.

Tiles: $Q_j=\Lambda(sj,s)$ (a union of $m$-cubes of $\mathcal K_h$), $Q_j^{+2}=\Lambda(sj,s+4)$, $J^+=\{j\in\mathbb Z^m:Q_j\cap RS\ne\varnothing\}$. The $Q_j$, $j\in J^+$, cover $RS$ and lie in its $\sqrt ms$-neighbourhood, so
$\operatorname{vol}(RS)\le s^m|J^+|\le\operatorname{vol}(RS)+O(R^{m-1})$ (Steiner). Let ℬ be the set of $(m-1)$-faces contained in $\bigcup_{J^+}\partial Q_j$, $\mathcal G=\mathcal G(\mathcal B)$, $\mathcal G_d$ its $d$-faces, and
- $\mathrm{Good}_j=\{\mathrm{Crit}_{2\mu}(u;Q_j^{+2})=\varnothing\}\cap\{\sup_{Q_j^{+2}}(|G_r|+|\nabla G_r|)<\mu\}$, $\mathrm{Bad}_j$ its complement;
- $\tilde Y_j=1[\mathrm{Crit}_\mu(u_r;Q_j^{+2})=\varnothing]\,N(u_r;\Lambda^\circ(sj,s+2))$, $\tilde X_j=\min(\tilde Y_j,M)$; $S_j=N(u;\operatorname{int}Q_j)$.

*Deterministic inequality.* On $\Omega_*$:
$$N(u;RS)\le\sum_{J^+}\tilde X_j+M\,\#\{j\in J^+:\mathrm{Bad}_j\}+\sum_{J^+}(S_j-M)_++C_m\sum_{\tau\in\mathcal G}N^\circ(\tau).\tag{6.3}$$
A component $\Gamma\subset RS$ lies in some $\operatorname{int}Q_j$, $j\in J^+$, or meets $\bigcup\mathcal B$; the latter are counted by (6.1). On $\mathrm{Good}_j$ apply (Q5) with $w=u$, $g=-G_r$ and both thresholds $2\mu$ (tube radius 1, tubes inside $\Lambda^\circ(sj,s+2)$): the components of $Z(u)$ in $\operatorname{int}Q_j$ are mapped injectively to components of
$Z(u_r)$ in $\Lambda^\circ(sj,s+2)$; and $\mathrm{Crit}_\mu(u_r;Q_j^{+2})=\varnothing$ there, because at each point $|u|>2\mu$ or $|\nabla u|>2\mu$ while $|G_r|,|\nabla G_r|<\mu$. So $S_j\le\tilde Y_j$ on $\mathrm{Good}_j$, hence $S_j\le\tilde X_j+(S_j-M)_+$ (if $\tilde Y_j\le M$ then $S_j\le\tilde X_j$; otherwise $\tilde X_j=M$). On $\mathrm{Bad}_j$, $S_j\le M+(S_j-M)_+$.

*Means.* If $\mathrm{Crit}_\mu(u_r;Q_j^{+2})=\varnothing$ and $\sup_{Q_j^{+2}}|G_r|<\mu$, (Q5) with $w=u_r$, $g=G_r$, thresholds μ (tube radius 1) gives $\tilde Y_j\le N(u;\Lambda^\circ(sj,s+4))$. So $\mathbb E\tilde X_j\le\mathbb EN(u;\Lambda^\circ(0,s+4))+M\mathbb P\{\sup_{\Lambda(0,s+4)}|G_r|\ge\mu\}\le(\nu+2\eta)s^m$.

*Exceptional events* ($R$ large, so that the size conditions on $|J^+|\asymp R^m$ hold).
- **(E1$_d$)**, $1\le d\le m-1$: $\sum_{\mathcal G_d}(N^\circ(\tau)-M_g)_+\ge|\mathcal G_d|$. The centres of the faces are distinct points of $\frac h2\mathbb Z^m$; splitting them by residues modulo $\lceil2D_1/h\rceil$ gives $P_{\mathcal G}$ classes with mutual distances $\ge D_1$. By (6.0), Theorem 2 and (Q9) ($\gamma=p_d\le1$, $\eta'=1$) the probability is $\le P_{\mathcal G}\exp(-\frac c8(|\mathcal G_d|/P_{\mathcal G})^{p_d})$, and
  $|\mathcal G_d|\ge2^{-m}|J^+|$ (every $\partial Q_j$ contains a $d$-face, and a face lies in at most $2^m$ tiles). Outside these events, as $|\mathcal G|\le2m3^{m-1}(s/h)^{m-1}|J^+|$, choice 1 gives $C_m\sum_{\mathcal G}N^\circ(\tau)\le C_m(M_g+1)|\mathcal G|\le\eta s^m|J^+|$.
- **(E2)** $\sum_{J^+}\tilde X_j\ge(\nu+3\eta)s^m|J^+|$. $\tilde X_j\in[0,M]$ depends only on $F_r|_{Q_j^{+2}}$, and for $j\ne k$ congruent mod $p$ the distance of $Q_j^{+2}$ and $Q_k^{+2}$ is $\ge ps-(s+4)>4r$. (Q7): probability $\le\exp(-2\eta^2s^{2m}|J^+|/(p^mM^2))$.
- **(E3)** $\sum_{J^+}(S_j-M)_+\ge\eta s^m|J^+|$. By P3 with $L=s$, the $S_j\le N(u;Q_j)$ with $j$ in one class mod $\lceil D/s\rceil$ have joint tails $\prod C'e^{-c'k_j^{2/m}}$. (Q9) with $\gamma=2/m\le1$, $\eta'=\eta s^m$: probability $\le P_1\exp(-\frac{c'}8(\eta s^m|J^+|/P_1)^{2/m})\le P_1e^{-c''R^2}$.
- **(E4)** $\sum_{J^+}b_j\ge2\bar\delta|J^+|$, $b_j=1[\mathrm{Crit}_{3\mu}(u_r;Q_j^{+2})\ne\varnothing]$. $\mathbb Eb_j\le\bar\delta$ by 3 and 4; (Q7): $\le\exp(-2\bar\delta^2|J^+|/p^m)$.
- **(E5)** $\#\{j\in J^+:\sup_{Q_j^{+2}}(|G_r|+|\nabla G_r|)\ge\mu\}\ge\bar\delta|J^+|$. Then for some $H\in\mathcal H_r$ at least $\frac{\bar\delta}{m+1}|J^+|$ indices have $\sup_{Q_j^{+2}}|H|\ge\frac\mu{m+1}$; (Q8) with 4: $\le(m+1)\exp(-\mu^2\bar\delta|J^+|/(8(m+1)^3\sigma_W^2))$.

If $\mathrm{Bad}_j$ holds and $\sup_{Q_j^{+2}}(|G_r|+|\nabla G_r|)<\mu$, a point of $\mathrm{Crit}_{2\mu}(u)$ lies in $\mathrm{Crit}_{3\mu}(u_r)$. So outside (E4), (E5), $M\#\mathrm{Bad}\le3M\bar\delta|J^+|=\eta s^m|J^+|$. Outside all events (6.3) gives
$N(u;RS)\le(\nu+3\eta+\eta+\eta+\eta)s^m|J^+|=(\nu+6\eta)s^m|J^+|\le(\nu+7\eta)\operatorname{vol}(RS)<(\nu+\varepsilon)\operatorname{vol}(RS)$ for $R\ge R_*$. The exceptional probabilities are $\le Ce^{-cR^m}$ for (E2), (E4), (E5), $\le Ce^{-cR^{mp_d}}$ with $mp_d\ge2$ for (E1$_d$) ($mp_1=m$, $mp_d=2m/d$),
and $\le Ce^{-cR^2}$ for (E3). $\square$

For $m=2$ all exponents are $R^2=R^m$: this is the natural speed. For $m\ge3$ only (E3), the full-dimensional cells, limits the speed to $R^2$.

## 7. P5: large components

**Proof of P5 [proved].** Fix $\delta\in(0,1]$ and take $h=1/N_h\le h_0$ with $h\sqrt m<\delta$. Put $p_*=\min_{1\le d\le m-1}p_d=\min(1,\frac2{m-1})$ (so $p_*=1$ for $m=2,3$), $S_j^{(\delta)}=C_m\sum_{\tau\subset Q_j,1\le\dim\tau\le m-1}N^\circ(\tau)$, a random variable. By (6.2), $N^{\ge\delta}(u;\operatorname{int}Q_j)\le S_j^{(\delta)}$.
*Joint tails.* Let $n_s$ be the number of faces of dimension $1,\dots,m-1$ in $Q_0$. If $S_j^{(\delta)}\ge\kappa_j$, some such face $\tau_j\subset Q_j$ has $N^\circ(\tau_j)\ge\kappa'_j:=\lceil\kappa_j/(C_mn_s)\rceil$. Let $B$ lie in one class modulo $p'=\lceil1+D_1/s\rceil$; then the centres of $\tau_j\subset Q_j$, $j\in B$, are at mutual distances $\ge s(p'-1)\ge D_1$.
Split $B$ according to $\dim\tau_j$ and use $\mathbb P(\bigcap_{d}X_d)\le\prod_{d=1}^{m-1}\mathbb P(X_d)^{1/(m-1)}$, (6.0) and Theorem 2; summing over the $\le n_s^{|B|}$ choices,
$$\mathbb P\{S_j^{(\delta)}\ge\kappa_j\ \forall j\in B\}\le\prod_{j\in B}n_sC\exp\Big(-\frac c{m-1}(C_mn_s)^{-p_*}\kappa_j^{p_*}\Big).$$
*Assembly.* Repeat §6 with this $h$, with choice 2 replaced by: $M\ge\max(\eta s^m,M_0)$, $M_0$ from (Q9) for these tails with $\gamma=p_*$, $\eta'=\eta s^m$, $P=p'^m$. On $\Omega_*$, (6.3) holds with $N^{\ge\delta}(u;RS)$ on the left and $S_j^{(\delta)}$ in place of $S_j$: components meeting $\bigcup\mathcal B$ are counted by (6.1); on $\mathrm{Good}_j$,
$N^{\ge\delta}(u;\operatorname{int}Q_j)\le\min(\tilde Y_j,S_j^{(\delta)})\le\tilde X_j+(S^{(\delta)}_j-M)_+$; on $\mathrm{Bad}_j$ it is $\le M+(S_j^{(\delta)}-M)_+$. (E1$_d$), (E2), (E4), (E5) are unchanged, and (E3) becomes $\le P\exp(-c(\eta s^m|J^+|/P)^{p_*})$. The slowest exponent is $R^{mp_*}$, and
$mp_*=\min(m,\frac{2m}{m-1})$. So the outer probability of the event in P5 is $\le Ce^{-cR^{\min(m,2m/(m-1))}}$. $\square$

As in [RM] Theorem L, ν(ℓ) is the constant of all components: this is an upper bound at the level of all components, not concentration of $N^{\ge\delta}$ about its own mean.

## 8. P6: two-sided bound and optimality

**(a) [proved].** Upper deviation: P4. Lower deviation: sheet item (11), $\mathbb P\{N_S(R;F-\ell)<(\nu(\ell)-\varepsilon)\operatorname{vol}(RS)\}\le2e^{-c\operatorname{vol}(RS)}$ for $R\ge R_0$. Its hypotheses are (W1$_m$) $q\in C^3$, $\partial^\gamma q\in L^2$ for $|\gamma|\le3$, (W2$_m$) $|q|\le A(1+|x|)^{-\beta}$ with $\beta>m$, (W3) $q\not\equiv0$; they follow from (H) by (Q1), and the
constant ν(ℓ) there is the same limit. As $m\ge2$, the sum is $\le Ce^{-cR^2}$. $\square$

**(b) [proved].** Assume (H) and that $\hat q$ has no zeros. Fix ℓ, ε, and choose $\Lambda_0\ge1$ with $\frac14(\Lambda_0/2\pi)^m>\nu(\ell)+\varepsilon$.
*A bounded control.* As $q$ is real and in $L^1$, $q*\operatorname{Re}(e^{i\Lambda_0x_j}/\hat q(\Lambda_0e_j))=\cos(\Lambda_0x_j)$ and $q*(1/\hat q(0))=1$. So $\phi(x)=\sum_{j\le m}\operatorname{Re}\frac{e^{i\Lambda_0x_j}}{\hat q(\Lambda_0e_j)}-\frac{m-1/4}{\hat q(0)}$ is bounded and $q*\phi=g$, $g(x)=\sum_j\cos(\Lambda_0x_j)-m+\frac14$.
*Cells.* For $k\in\mathbb Z^m$ let $x_k=\frac{2\pi}{\Lambda_0}k$ and $C_k=x_k+[-\frac\pi{3\Lambda_0},\frac\pi{3\Lambda_0}]^m$ (disjoint). $g(x_k)=\frac14$, and on $\partial C_k$ one of the cosines is $\frac12$, so $g\le-\frac14$. For large $R$ at least $n_R\ge\frac12(\Lambda_0/2\pi)^m\operatorname{vol}(RS)$ of the $C_k$ lie in $RS$.
*Shift.* Let $A_0>8(|\ell|+1)$ be so large that $\mathbb P\{\sup_{C_0}|F|>A_0/8\}\le\frac14$, let $R_1=2(1+\operatorname{diam}S)R$ and $\varphi=A_0\phi1_{B(0,R_1)}$. Then $\|\varphi\|_2^2\le C_{A_0}R^m$, and for $x\in RS$, $|q*\varphi(x)-A_0g(x)|\le A_0\|\phi\|_\infty\int_{|y|>R}|q|dy\le1$ for large $R$. If $C_k\subset RS$ and $\sup_{C_k}|F|\le A_0/8$, then
$F+q*\varphi-\ell$ is $\ge\frac{A_0}4-\frac{A_0}8-1-|\ell|>0$ at $x_k$ and $<0$ on $\partial C_k$; its zero set meets $\operatorname{int}C_k$ and misses $\partial C_k$, so it has a component in $\operatorname{int}C_k$. By stationarity and Markov's inequality, with probability $\ge\frac12$ at least $n_R/2$ of these cells satisfy $\sup_{C_k}|F|\le A_0/8$. Hence, with
$\mathcal N=\{N_S(R;\cdot-\ell)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}$, $\mathbb P\{F+q*\varphi\in\mathcal N\}\ge\frac12$.
*Cameron–Martin.* $\mathbb P\{F\in\mathcal N\}=\mathbb E[1\{F+q*\varphi\in\mathcal N\}e^{-W(\varphi)-\|\varphi\|_2^2/2}]\ge e^{-2\|\varphi\|_2-\|\varphi\|_2^2/2}\big(\tfrac12-\mathbb P\{|W(\varphi)|>2\|\varphi\|_2\}\big)\ge\tfrac14e^{-2\|\varphi\|_2-\|\varphi\|_2^2/2}\ge e^{-C_1R^m}$ for large $R$. $\square$

For $m=2$, under (H) and $|\hat q(\xi)|^2\ge c_0e^{-a|\xi|}$, (L) holds with any $b>a$ and $\hat q$ has no zeros, so $e^{-CR^2}\le\mathbb P\{N_S(R;F-\ell)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^2}$: the order $R^2$ is exact. (Also for the two-sided event in (a).)

**Remark 8.1 (the hypothesis in (b) can be weakened) [proved].** (b) holds under (H) if only $\hat q\ne0$ a.e., which is automatic under (L) and under $(\mathrm L_Q)$. So for $m=2$ the order $R^2$ is exact under (H) and (L) alone.
*Proof.* Let $\theta_1\in(0,1)$ depend only on $m$ with $(m-\frac14)(1-\cos\theta_1)\le\frac18$, and let $\Lambda_0$ be large. Choose $\omega_1,\dots,\omega_m$ close to $\Lambda_0e_1,\dots,\Lambda_0e_m$ (relative error small depending on $m$) and $\omega_0\ne0$ with $|\omega_0|\le c(m)\theta_1\Lambda_0$, $c(m)$ small, such that $\hat q(\omega_i)\ne0$ for all $i$. As above there is a
bounded φ with $q*\phi=g:=\sum_{j\ge1}\cos(\omega_j\cdot x)-(m-\frac14)\cos(\omega_0\cdot x)$. Let $x_k$ solve $\omega_j\cdot x_k=2\pi k_j$ ($1\le j\le m$), $C_k=\{|\omega_j\cdot x-2\pi k_j|\le\frac\pi3\ \forall j\ge1\}$ (disjoint translates of $C_0$, diameter $O(1/\Lambda_0)$). If $\omega_0\cdot x_k$ is within $\theta_1/2$ of $2\pi\mathbb Z$, then
$\cos(\omega_0\cdot x)\ge\cos\theta_1$ on $C_k$, so $g(x_k)\ge\frac14$ and $g\le m-\frac12-(m-\frac14)\cos\theta_1\le-\frac18$ on $\partial C_k$. The set of $x\in RS$ with $\omega_0\cdot x$ within $\theta_1/4$ of $2\pi\mathbb Z$ has volume $\ge\frac{\theta_1}{8\pi}\operatorname{vol}(RS)$ for large $R$; each such $x$ lies in a period cell $\{|\omega_j\cdot(x-x_k)|\le\pi\}$ of volume
$\le2(2\pi/\Lambda_0)^m$ and diameter $O(1/\Lambda_0)$ with $\omega_0\cdot x_k$ within $\theta_1/2$ of $2\pi\mathbb Z$. So at least $n_R\ge\frac{\theta_1}{32\pi}(\Lambda_0/2\pi)^m\operatorname{vol}(RS)$ good cells lie in $RS$. Since $\theta_1$ does not depend on $\Lambda_0$, $\Lambda_0$ can be chosen with $n_R/2>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)$; the shift argument is unchanged
($A_0>11(1+|\ell|)$ and $\mathbb P\{\sup_{C_0}|F|>A_0/32\}\le\frac14$). $\square$

## 9. P7: algebraic zeros of $\hat q$

**Proof of P7 [proved].** (L) was used only through Theorem 1, and Theorem 1 and Theorem 2 are proved under $(\mathrm L_Q)$; the only change is the exponent $\beta_P=(s+2)(m+1)$, $s=\deg Q$, in the joint density, which enters §4 only through constants. §§5–7 use Theorem 2, (H) and the quoted facts, and §8(a) uses P4 and sheet item (11), which needs (H) only. So P2–P5 and P6(a) hold under
(H) and $(\mathrm L_Q)$. Now let $R\not\equiv0$ be a real polynomial and $F_1=R(\partial)F=(R(\partial)q)*W$ with $q$ satisfying (H) and $(\mathrm L_Q)$ (for instance (L)). $q_1=R(\partial)q$ is real, satisfies (H) on $T_{\tau/2}$ with the same β by (Q1), and $\hat q_1(\xi)=R(i\xi)\hat q(\xi)\not\equiv0$. With $Q_1(\xi)=R(i\xi)Q(\xi)$,
$|Q_1|^2|\hat q_1|^{-2}=|Q|^2|\hat q|^{-2}$ a.e., so $(\mathrm L_{Q_1})$ holds for $q_1$. $\square$

(P1 in its exact form is not claimed under $(\mathrm L_Q)$; the version proved has the exponent $(s+2)(m+1)$.)

## 10. P8: literature

**What the sheet contains for this class (correction of the reference in P8).** The brief says "speed $R$ only (sheet items (12)–(16), as far as they cover this class)". In the sheet I read, the upper tail for kernels satisfying (H) is in item **(9)** ($m=2$: speed $R$; $N^{\ge\delta}$ at speed $R^2$) and item **(12)** (all $m\ge2$: speed $R$; $N^{\ge\delta}$ at speed
$R^{m/(m-1)}$), both at level $\ell=0$ only. Items (13), (15), (16) are lower tails (torus, real algebraic, Cameron–Martin), (14) is the upper tail on the torus; none covers this class. (5)–(7) are for the Bargmann–Fock field, which (L) excludes. No upper tail at a level $\ell\ne0$ is on the sheet. The sheet's list of open questions contains "the upper tail at
speed $R^2$ for every planar field that is not an eigenfunction field" and "the question for which fields $q*W$ the upper tail holds at speed $R^2$"; P4 answers it for the class (H)+(L).

**Search (14:42–14:46 PT; limited).** arXiv API, 14 abstract queries (nodal components/domains with upper tail, concentration, exponential concentration, large deviation; component count with Gaussian field; critical points with tail, exponential moments; overcrowding; excursion sets with upper tail; joint density of analytic Gaussian functions), and six general web searches
(upper tail of nodal counts at speed $R^2$; joint density of values and gradients at $n$ points uniformly in $n$; exponential moments of critical-point counts; determinants of covariance matrices of processes analytic in a strip and tanh/Blaschke products; large deviations for the number of components of level sets; Milnor's lemma). Findings:
- Exponential upper tails for component counts in print concern eigenfunction fields only (Nazarov–Sodin 2009; Rozenshein, arXiv:1604.00638; Lakshmi Priya, arXiv:2012.10302, Theorem 1.6, speed $R$ for bounded spectral density on the circle). Beliaev–McAuley–Muirhead (arXiv:2303.07823, introduction) state that for general levels and fields only weaker concentration bounds are known.
  McAuley's superpolynomial bound (as quoted on the sheet: [McA26, Corollary 2.5 of v2]) is not exponential.
- *P1.* Finiteness of moments of the number of critical points (Gass–Stecconi, arXiv:2305.17586; Ancona–Letendre, arXiv:2307.10659) uses nondegeneracy of $n$-point vectors without control in $n$; Ancona–Gass–Letendre–Stecconi (arXiv:2501.10226) treat cumulants of fixed order. I found no bound of the form $C^n\prod_{i<j}$ for values and gradients at arbitrary finite sets in $\mathbb R^m$. In one variable
  interpolation by products of tanh (Blaschke products of the strip) is classical, and Basu–Dembo–Feldheim–Zeitouni (arXiv:1709.06760) use analyticity in a strip for zeros; the ingredients of P1 are classical, the statement seems new.
- *P2, P3.* Overcrowding bounds (Lakshmi Priya, arXiv:2012.10857, IMRN 2023) are single-box bounds for zeros and nodal volume, not for component counts and not joint. Low-degree approximation of nodal counts: Diatta–Lerario, Ancona (rarefaction for Kostlan polynomials).
- *P4, P5.* Nothing at speed $R^2$ (resp. $R^{\min(m,2m/(m-1))}$) for a non-eigenfunction field.

**Verdict on P8:** correct as far as this limited search can tell, with the corrected sheet references above (items (9) and (12), level 0 only).

## 11. Attempts to refute, and sanity checks

- **P1, two points (heuristic, confirmed numerically for $m=2$).** As $r=|x-y|\to0$ the density of $(F,\nabla F)(x),(F,\nabla F)(y)$ grows like $r^{-(m+3)}$: in the direction of $x-y$ the four functionals form a double–double Hermite node ($r^4$), and each of the $m-1$ transversal derivatives gives $r$. The claim allows $r^{-2(m+1)}$, and $m+3\le2(m+1)$ with equality only for $m=1$. No contradiction; for $m\ge2$ the exponent is not sharp.
- **P1, uniformity in $n$ [numerical].** `code_blind_A/check_density.py` (output `check_density_output.txt`): $m=2$, $q=\operatorname{sech}x_1\operatorname{sech}x_2$, covariance $\frac{2x_1}{\sinh x_1}\cdot\frac{2x_2}{\sinh x_2}$, $b=4.6>\pi\sqrt2$, $\alpha=\pi/(4b)$, exact covariance matrices in 700-digit arithmetic, up to 16 points (48×48): pairs at distance $1$ to $10^{-8}$, points on a
  line (spacing $0.1$ and $10^{-3}$), square grids, random and hierarchical sets. $\frac1n[-\frac12\log\det\Gamma-6\sum_{i<j}\log\coth(\alpha|x_i-x_j|)]$ is negative in every case, so the claimed bound holds with $C=1$ there. For two points the measured singularity is $r^{-5}=r^{-(m+3)}$.
- **Theorem 1 with $\deg Q=1$ [numerical].** `code_blind_A/check_density_LQ.py` (output `check_density_LQ_output.txt`): $F_1=\partial_1(q*W)$ for the same $q$, $Q=i\xi_1$, exponent $(1+2)(m+1)=9$; pairs in both axis directions, lines, a grid, random points ($n\le12$): the normalised logarithm is again negative in every case.
- **Lemma 3.3 [numerical].** `code_blind_A/check_selection.py` (output `check_selection_output.txt`): random ultrametric point sets with $N\le16384$, up to 14 levels, $d=2,3,5$, the smallest values $v_i$ compatible with (S1), (S2), every pair charged with the largest admissible energy. The ratio $e_i/(NV_i^{3/2})$ is at most $4.1$ (proved bound 14), and the mean of the functional in Step 3 is at least
  $30\,c_4N^{2/d}$ (proved bound $c_4N^{2/d}$).
- **P2, hierarchical critical points ($d=2$).** The dangerous configuration for the borderline exponent $2/d=1$ is a binary tree of clusters of radii $e^{-2^l}$ with $N2^{-l}$ points each: there the pair energy of a uniform subset exceeds the budget by $\log N$. It is not a counterexample: Lemma 3.2(b) at scale $r_l$ forces $|u|\le e^{-c2^{l/2}N^{1/2}}$ at half of the points of each cluster, and Lemma 3.3 uses this gain.
- **P2, the configuration of [CB] Prop. 3.1** ($u_K=(x_1-\frac12)^2-e^{-2K}(\sin Kx_2-\frac12)$, $K$ ovals with bounded growth ratio): $N\asymp K$ critical points on a line with $|u|\asymp e^{-2K}$. Keeping $n$ of them costs $e^{-cKn+Cn^2}$, i.e. at least $e^{-cK^2}$; consistent with P2. It shows that P2 cannot be deterministic, and the proof uses the joint density exactly here.
- **P2, lower bounds (heuristic).** Making $F$ of size $e^{-c\Lambda}$ on a cell in all degrees $\le\Lambda$ and adding an oscillation of frequency Λ gives $\asymp\Lambda^d$ domains at a heuristic cost $e^{-C\Lambda^{d+1}}=e^{-C\kappa^{(d+1)/d}}$. This is below $e^{-c\kappa^{2/d}}$, so there is no conflict, and P2, P3 (and P4 for $m\ge3$) are probably not sharp.
- **P4 against P6(b).** $e^{-cR^2}\ge e^{-CR^m}$ for $m\ge2$: consistent, with equality of orders for $m=2$. For $m=3$, P5 has the order $R^3$.
- **Uniformity traps checked:** constants independent of the number of cells (Lemma 4.1 by one Borell–TIS supremum; cross terms by (4.1)); of the number of points (bounded tanh factors); separation of critical points after rounding (Lemma 3.2(c): values are at most quadratic in the distance to another domain); components of $\{u\ne0\}$ leaving the cell or the approximation ball (Lemma 3.2(b) counts pieces inside the ball);
  level $\ell\ne0$ (only sup bounds of densities are used); $\mathbb E\tilde X_j$ (no growth in $M$ by choice 4); order of the choices $h,M_g,s,M,\bar\delta,\mu,r$ (no circularity: $M_g$ depends on $h$, $D_1$ only).

## 12. Route, corrections, what is and is not proved

**Route.** (1) *P1:* $\det\Gamma^{-1/2}$ is a product of norms of dual functions; for the $j$-th point take $e^{-z\cdot z}\prod_{i<j}(\tanh\alpha((z-x_i)\cdot v_i)/\tanh\alpha|x_j-x_i|)^2$ times $1,z_1,\dots,z_m$: bounded in a tube of half-width $b$ uniformly in the number of points, hence of finite Cameron–Martin norm by (L). (2) *P2:* $N$ domains with a critical point in a small cell; at every scale $r_l=\frac{\rho_0}4e^{-2^l}$ Bézout
allows at most $(2k)^d$ of them in a ball of radius $r_l$ with $|u|>Me^{-2^lk}$; a weighted random choice of $\asymp N^{1/d}$ critical points has $\sum\log\frac1{|u|}$ larger than any given multiple of its logarithmic energy, by $cN^{2/d}$; rounding to grids and P1 give the probability. (3) *P3:* one extremum per component, full-dimensional cells only. (4) *P4, P5:* finite-range truncation, stability,
Hoeffding, few bad tiles; the untruncated tails and the tile boundaries are controlled by P2, P3 through (Q9). (5) *P6(b):* bounded Cameron–Martin shift $q*\phi$ with many nodal cells.

**Corrections and comments on the statements.**
1. P8: replace "sheet items (12)–(16)" by "sheet items (9) and (12), at level $\ell=0$" (§10).
2. P2 and P5 concern events whose measurability is not obvious ($N^*(\sigma)$, $N^{\ge\delta}$): read ℙ as outer probability. P3, P4, P6 concern measurable counts.
3. P6(b): "q̂ has no zeros" can be replaced by "$\hat q\ne0$ a.e.", hence by (L) or $(\mathrm L_Q)$ (Remark 8.1).
4. P7: P1 itself holds under $(\mathrm L_Q)$ with the exponent $(\deg Q+2)(m+1)$ in place of $2(m+1)$; the exponent $2(m+1)$ is not claimed there.
5. P5: ν(ℓ) is the constant of all components, so P5 is not concentration of $N^{\ge\delta}$ around its own mean.

**Where the speed is lost for $m\ge3$ (comment, not a claim).** P1 interpolates by products of functions of one variable, which costs $e^{Cn^2}$ for $n$ points in a cell; for $n$ well-spread points in a $d$-cell the true cost should be of order $e^{Cn^{1+1/d}}$ (interpolation by degree $\asymp n^{1/d}$). A density bound of that quality for a suitable selection of critical points
would allow $n\asymp N$ in Lemma 3.3 and exponents $p_d\ge1$, hence speed $R^m$ in P4 and P5. I did not try to prove this.

**Dependence on the quoted reports.** Own proofs: P1, P2, P3, P6(b), Remark 8.1, Lemmas 3.1–3.3, 4.1, 5.1. Quoted and re-derived in a few lines above: the stability lemma (Q5), (Q7)–(Q9), the face recursion (6.1)–(6.2), regularity at level ℓ. Quoted only, hypotheses checked: the field inputs (Q1), (Q2), the truncation facts (Q4), measurability (Q6),
Borell–TIS (Q3), Milnor's Lemma 1 (Q10), Jensen (Q11), and sheet item (11) for P6(a). No step is missing.

## Addendum (statements S2, S3 added during the audit; proved here from the statements only)

Written 14:53–14:56 PT, 2026-12-21. `audit_hostile_A.md` was not opened. The text above this section is unchanged (md5 `2f9b3f715d3169f76a33f7e5f1c1d1e0` before this addition).

| statement | verdict | range |
|---|---|---|
| S2 (lower bound $e^{-CR^m}$ for the upper tail of $N^{\ge\delta}$) | **VALID** (own proof) | every $m\ge2$, every ℓ; in fact every $\delta>0$ |
| S3 (joint exponential moments of $T_i$, $m=2$) | **VALID** (own proof) | $m=2$, (H) with (L) or $(\mathrm L_Q)$, every ℓ |

**Remark 8.1 in one line:** its lower bound $\mathbb P\{N_S(R;F-\ell)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}\ge e^{-CR^m}$ is proved for **every $m\ge2$**; only its consequence "the order $R^2$ is exact" is restricted to $m=2$. (S2 implies it again, since $N\ge N^{\ge\delta}$.)

### A.1. S2: long components

The cells of §8(b) produce components of diameter $O(1/\Lambda_0)$, which is too small. The change is to keep one frequency low, so that the cells are long in one direction and thin in the others; their density is still unbounded because $m\ge2$.

**Lemma A.1 [proved].** Let $u\in C^2(\mathbb R^m)$, $m\ge2$, with $\nabla u\ne0$ on $Z(u)$, let $\mathcal C\subset\mathbb R^m$ be compact, $u<0$ on $\partial\mathcal C$, and let $I\subset\operatorname{int}\mathcal C$ be a segment with $u>0$ on $I$. Then $Z(u)$ has a component $\Gamma\subset\operatorname{int}\mathcal C$ with $\operatorname{diam}\Gamma\ge|I|$.
*Proof.* Let $V$ be the component of $\{u>0\}$ containing $I$. It is connected, meets $\operatorname{int}\mathcal C$ and misses $\partial\mathcal C$, so $V\subset\operatorname{int}\mathcal C$ is bounded. $u=0$ on $\partial V$, so $\partial V\subset Z(u)\cap\operatorname{int}\mathcal C$ (as $\bar V\subset\mathcal C$ and $u<0$ on $\partial\mathcal C$).
Every $p\in Z(u)$ has arbitrarily small neighbourhoods $O_p$ such that $O_p\setminus Z(u)$ consists of two connected sides, $\{u>0\}\cap O_p$ and $\{u<0\}\cap O_p$. So for a component Γ of $Z(u)$ the set of $p\in\Gamma$ whose positive side lies in $V$ is open and closed in Γ, and it contains $\Gamma\cap\partial V$; hence a component of $Z(u)$ that meets $\partial V$ is contained in $\partial V$.
The components of $Z(u)$ are open in $Z(u)$, so $\partial V=\Gamma_1\sqcup\dots\sqcup\Gamma_n$ with finitely many compact connected $C^2$ hypersurfaces. By Jordan–Brouwer $\mathbb R^m\setminus\Gamma_i=D_i\sqcup U_i$, $D_i$ bounded, $U_i$ unbounded, both connected with boundary $\Gamma_i$. $V$ is connected and misses $\Gamma_i$, so $V\subset D_i$ or $V\subset U_i$.
*Claim:* $V\subset D_i$ for some $i$. Otherwise let $\mathcal A=V\cup\bigcup_i(\Gamma_i\cup D_i)$. It is closed ($\bar V=V\cup\bigcup\Gamma_i$, $\bar D_i=D_i\cup\Gamma_i$). It is open: for $p\in\Gamma_i$ the positive side of $O_p$ lies in $V\subset U_i$; since $p\in\partial D_i$, $D_i$ meets $O_p$, hence it meets the negative side, which is connected and misses $\Gamma_i$, so the negative side lies in $D_i$, and $O_p\subset\mathcal A$.
So $\mathcal A$ is nonempty, bounded, open and closed in $\mathbb R^m$, which is impossible. Thus $I\subset V\subset D_i\subset\operatorname{conv}\Gamma_i$ for some $i$, and $\operatorname{diam}\Gamma_i=\operatorname{diam}\operatorname{conv}\Gamma_i\ge|I|$. $\square$

**Proof of S2 [proved].** Assume (H) and $\hat q\ne0$ a.e. Fix ℓ, $\delta>0$, $\varepsilon>0$.
*Step 1 (frequencies).* Let $t_0=\arccos\frac78\in(0,\frac\pi3)$ and let $\theta_1\in(0,1)$, depending only on $m$, satisfy $(m-\frac14)(1-\cos\theta_1)\le\frac18$. Since $\hat q\ne0$ a.e. (and $\hat q$ is continuous) we can choose, in this order,
- $\omega_1\ne0$ with $|\omega_1|\le2t_0/\delta$ and $\hat q(\omega_1)\ne0$;
- $\omega_2,\dots,\omega_m$ with $\hat q(\omega_j)\ne0$, $\omega_1,\dots,\omega_m$ linearly independent, and $\mathfrak d:=(2\pi)^{-m}|\det(\omega_1,\dots,\omega_m)|$ so large that $\frac{\theta_1}{32\pi}\mathfrak d>\nu(\ell)+\varepsilon$ (take $\omega_j$ near $\Lambda_0v_j$, $v_2,\dots,v_m$ an orthonormal basis of $\omega_1^\perp$, $\Lambda_0$ large: $\mathfrak d\approx(2\pi)^{-m}|\omega_1|\Lambda_0^{m-1}$; this uses $m\ge2$);
- $\omega_0\ne0$ with $\hat q(\omega_0)\ne0$ and $|\omega_0|\operatorname{diam}P_0\le\frac{\theta_1}4$, where $P_0=\{x:|\omega_j\cdot x|\le\pi,\ 1\le j\le m\}$, $\operatorname{vol}P_0=1/\mathfrak d$.

As $q\in L^1$ is real, $q*\operatorname{Re}(e^{i\omega\cdot x}/\hat q(\omega))=\cos(\omega\cdot x)$ if $\hat q(\omega)\ne0$. So $\phi(x)=\sum_{j=1}^m\operatorname{Re}\frac{e^{i\omega_j\cdot x}}{\hat q(\omega_j)}-(m-\frac14)\operatorname{Re}\frac{e^{i\omega_0\cdot x}}{\hat q(\omega_0)}$ is bounded and
$$q*\phi=g,\qquad g(x)=\sum_{j=1}^m\cos(\omega_j\cdot x)-(m-\tfrac14)\cos(\omega_0\cdot x).$$
*Step 2 (cells and segments).* For $k\in\mathbb Z^m$ let $x_k$ be the solution of $\omega_j\cdot x_k=2\pi k_j$ ($1\le j\le m$), $C_k=\{x:|\omega_j\cdot(x-x_k)|\le\frac\pi3\ \forall j\}\subset x_k+P_0$; the $C_k$ are disjoint translates of one parallelepiped. Let $w$ be the vector with $\omega_1\cdot w=1$ and $\omega_j\cdot w=0$ for $j\ge2$, and $I_k=\{x_k+tw:|t|\le t_0\}$. Then
$I_k\subset\operatorname{int}C_k$ and $|I_k|=2t_0|w|\ge2t_0/|\omega_1|\ge\delta$. Call $k$ *good* if $\operatorname{dist}(\omega_0\cdot x_k,2\pi\mathbb Z)\le\frac{\theta_1}2$. For good $k$ and $x\in C_k$: $\operatorname{dist}(\omega_0\cdot x,2\pi\mathbb Z)\le\frac{\theta_1}2+\frac{\theta_1}4<\theta_1$, so $\cos\theta_1\le\cos(\omega_0\cdot x)\le1$. Hence
$$g\ge\tfrac78+(m-1)-(m-\tfrac14)=\tfrac18\ \text{ on }I_k,\qquad g\le\tfrac12+(m-1)-(m-\tfrac14)\cos\theta_1\le-\tfrac14+\tfrac18=-\tfrac18\ \text{ on }\partial C_k,$$
because on $I_k$ the cosines are $\cos t\ge\frac78,1,\dots,1$, and on $\partial C_k$ one of them equals $\frac12$.
*Step 3 (number of cells).* Let $\mathcal K_R$ be the set of good $k$ with $C_k\subset RS$ and $n_R=|\mathcal K_R|$. The set $E_R=\{x\in RS:\operatorname{dist}(\omega_0\cdot x,2\pi\mathbb Z)\le\frac{\theta_1}4\}$ has $\operatorname{vol}E_R/\operatorname{vol}(RS)\to\frac{\theta_1}{4\pi}$, so $\operatorname{vol}E_R\ge\frac{\theta_1}{8\pi}\operatorname{vol}(RS)$ for large $R$. If $x\in E_R\cap(x_k+P_0)$, then $k$ is good.
So at least $\mathfrak d\operatorname{vol}E_R$ good $k$ have $(x_k+P_0)\cap RS\ne\varnothing$, and all but $O(R^{m-1})$ of these have $x_k+P_0\subset RS$. Hence $n_R\ge\frac{\theta_1}{16\pi}\mathfrak d\operatorname{vol}(RS)$ and $\frac{n_R}2>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)$ for large $R$.
*Step 4 (the event).* Let $\mathcal A_R$ be the set of continuous $f$ such that at least $n_R/2$ indices $k\in\mathcal K_R$ satisfy $f>\ell$ on $I_k$ and $f<\ell$ on $\partial C_k$; $\{F\in\mathcal A_R\}$ is measurable. On $\Omega_*\cap\{F\in\mathcal A_R\}$ (§5: 0 is a regular value of $F-\ell$), Lemma A.1 with $\mathcal C=C_k$, $I=I_k$ gives for each such $k$ a component of $\{F=\ell\}$ in
$\operatorname{int}C_k\subset RS$ of diameter $\ge\delta$; the $C_k$ are disjoint, so $N^{\ge\delta}(F-\ell;RS)\ge\frac{n_R}2>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)$. So it suffices to bound $\mathbb P\{F\in\mathcal A_R\}$ from below (and the bound holds for inner probability).
*Step 5 (shift).* Let $A_0>11(1+|\ell|)$ be so large that $\mathbb P\{\sup_{C_0}|F|>A_0/32\}\le\frac14$, $R_1=2(1+\operatorname{diam}S)R$, $\varphi=A_0\phi1_{B(0,R_1)}$. Then $\|\varphi\|_2^2\le C_1R^m$ and, for $x\in RS$ and large $R$, $|q*\varphi(x)-A_0g(x)|\le A_0\|\phi\|_\infty\int_{|y|>R}|q|dy\le1$. If $k\in\mathcal K_R$ and $\sup_{C_k}|F|\le A_0/32$, then
$F+q*\varphi-\ell\ge\frac{A_0}8-\frac{A_0}{32}-1-|\ell|>0$ on $I_k$ and $\le-\frac{A_0}8+\frac{A_0}{32}+1+|\ell|<0$ on $\partial C_k$. By stationarity the expected number of $k\in\mathcal K_R$ with $\sup_{C_k}|F|>A_0/32$ is $\le n_R/4$, so by Markov's inequality $\mathbb P\{F+q*\varphi\in\mathcal A_R\}\ge\frac12$. As in §8(b), the Cameron–Martin formula gives
$\mathbb P\{F\in\mathcal A_R\}\ge e^{-2\|\varphi\|_2-\|\varphi\|_2^2/2}(\frac12-\frac14)\ge e^{-CR^m}$ for $R\ge R_*$. $\square$

*Check [numerical].* `code_blind_A/check_addendum.py` (output `check_addendum_output.txt`): for random admissible frequencies, $m=2,3,4$, $\delta=1,0.3$, the inequalities $g\ge\frac18$ on $I_k$, $g\le-\frac18$ on $\partial C_k$, $|I_k|\ge\delta$ and the density of good cells in Steps 2 and 3 hold in every case.

*Consequence.* With P5: under (H) and (L) (or $(\mathrm L_Q)$), $e^{-CR^m}\le\mathbb P\{N^{\ge\delta}(F-\ell;RS)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^{\min(m,2m/(m-1))}}$, so the order is exactly $R^3$ for $m=3$, and exactly $R^2$ for $m=2$. For $m\ge4$ the two exponents differ. S2 itself does not use (L).

### A.2. S3: joint exponential moments of $T_i$

**Proof of S3 [proved].** Let $m=2$, (H) and (L) or $(\mathrm L_Q)$. We use Theorem 2 for $d=1,2$, where $p_1=p_2=1$; let $D_1,C\ge1,c$ be its constants. Work on $\Omega_*$ (§5); there $F\ne\ell$ at the corners of the $U_i$ and all $T_i$ are finite random variables.
*Step 1 (cells).* Let $n_1=\lceil1/h_0\rceil$. Divide each $U_i$ into $n_1^2$ closed squares and $\partial U_i$ into $4n_1$ closed segments, all of side $1/n_1\le h_0$: together $n_2=n_1^2+4n_1$ cells, of dimension 2 and 1. By Lemma 5.1 (with $Q=U_i$), the number of components of $\{F=\ell\}$ contained in $\operatorname{int}U_i$ is at most the number of components of $\{F\ne\ell\}$ with a
critical point in $U_i$, hence at most the sum of $N^*(\sigma)$ over the $n_1^2$ squares; the number of zeros on $\partial U_i$ is at most the sum of $N^*(e)$ over the $4n_1$ segments. So $T_i\le\sum_{\sigma}N^*(\sigma)$ over the $n_2$ cells of $U_i$.
*Step 2 (joint tails).* Let $p=\lceil D_1+2\rceil$ and let $B\subset\mathbb Z^2$ be finite and contained in one residue class mod $p$. For integers $k_i\ge1$, if $T_i\ge k_i$ for all $i\in B$, then for each $i$ some cell $\sigma_i\subset U_i$ has $N^*(\sigma_i)\ge\lceil k_i/n_2\rceil$. For $i\ne i'$ in $B$ the centres of $\sigma_i,\sigma_{i'}$ are at distance $\ge|i-i'|-\sqrt2\ge D_1$.
Split $B$ according to $\dim\sigma_i\in\{1,2\}$, use $\mathbb P(X\cap Y)\le\mathbb P(X)^{1/2}\mathbb P(Y)^{1/2}$ and Theorem 2 for each dimension, and sum over the $n_2^{|B|}$ choices:
$$\mathbb P\{T_i\ge k_i\ \forall i\in B\}\le\prod_{i\in B}C'e^{-c'k_i},\qquad C'=n_2C^{1/2},\quad c'=\frac c{2n_2}.$$
*Step 3 (exponential moments in one class).* Let $\theta'=c'/2$ and $w_k=e^{\theta'k}-e^{\theta'(k-1)}\le\theta'e^{\theta'k}$, so $e^{\theta'T}=1+\sum_{k\ge1}w_k1_{T\ge k}$ for $T\in\mathbb Z_{\ge0}$. Expanding the product (all terms are $\ge0$),
$$\mathbb E\prod_{i\in B}e^{\theta'T_i}=\sum_{B'\subset B}\ \sum_{(k_i)_{i\in B'}}\prod_{i\in B'}w_{k_i}\,\mathbb P\{T_i\ge k_i\ \forall i\in B'\}\le\Big(1+\sum_{k\ge1}\theta'C'e^{-c'k/2}\Big)^{|B|}=:C_U^{|B|}.$$
*Step 4 (all classes).* For finite $I\subset\mathbb Z^2$ let $I_a$ be its intersections with the $P=p^2$ residue classes, and $\theta_0=\theta'/P$. Hölder's inequality gives $\mathbb Ee^{\theta_0\sum_IT_i}\le\prod_a\big(\mathbb Ee^{\theta'\sum_{I_a}T_i}\big)^{1/P}\le C_U^{|I|/P}\le C_U^{|I|}$. $\square$

*Comments.* (1) S3 is the statement called Lemma U in sheet item (4), for the class (H)+(L) or $(\mathrm L_Q)$ and at every level. The Bargmann–Fock field, for which the sheet asks it, is not covered, since (L) fails for it with every polynomial $Q$. (2) The proof uses $m=2$ only through $p_2=1$. For $m\ge3$ Theorem 2 gives $p_m=2/m<1$, so this argument does not give
exponential moments for boxes; it does give them for the zeros on edges and for the component counts on 2-dimensional faces.
