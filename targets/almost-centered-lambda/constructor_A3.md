Curated by Paata Ivanisvili

# N029, question (a) for fixed $\lambda$: the gain of $M_\lambda$ is bounded from below independently of the dimension, for every symmetric convex body, every $\lambda\in(0,1]$ and every $p>1$

Problem: N029 (Ivanisvili--Jaye--Nazarov 2017, §1.1). Role: constructor A, eighteenth pass, 22 December 2026. Third file of this target; it does not use the first two.

**Status: PROVED (constructor's claim; not yet audited).** Let $\varepsilon^*_K(n,p,\lambda)$ be the best constant in $\|M_\lambda f\|_p\ge(1+\varepsilon)\|f\|_p$, $f\ge0$. For all $\lambda\in(0,1]$ and $1<p<\infty$
$$\inf_{n\ge1}\ \inf_{K\subset\mathbb R^n}\varepsilon^*_K(n,p,\lambda)>0 .$$
So for fixed $\lambda$ and $p$ there is no decay as $n\to\infty$, for cubes and for all other symmetric convex bodies. On the sheet this was open for $\lambda<1$ and large $p$, for all bodies except balls and cross-polytopes (item (viii)). As $M_\lambda\le M_1$, the gain is also bounded from above, by $(\frac p{p-1})^{1/p}-1$ (target `uncentered-balls-sharp`, Theorem 3(c)). Hence question (a) is answered for every $\lambda\in(0,1]$, every $p$ and every $K$: the order in $n$ is $1$.

## 1. Claims (self-contained)

$K\subset\mathbb R^n$ is a centrally symmetric convex body, $\|\cdot\|_K$ its norm, $A_rf(x)=|rK|^{-1}\int_{x+rK}f$, and for $0\le\lambda\le1$ $M_\lambda f(x)=\sup\{A_rf(a):r>0,\ \|x-a\|_K\le\lambda r\}$, $f\ge0$. $C_p,c_p$ denote positive constants that depend only on $p$ (not on $n,K,\lambda,f$); they may change from line to line.

> **Theorem 1.** For $1<p<\infty$, all $n$, all $K\subset\mathbb R^n$, $\lambda\in(0,1]$, $0\le f\in L^p(\mathbb R^n)$: $\ \|M_\lambda f\|_p^p\ge(1+c_p\lambda^{2\max(p,4)})\|f\|_p^p$.

> **Theorem 2.** For $4\le p<\infty$, all $n$, $K$, $\lambda\in(0,1]$, $0\le f\in L^p(\mathbb R^n)$: $\ \|M_\lambda f-f\|_p\ge c_p\lambda^2\|f\|_p$.

The power $\lambda^2$ in Theorem 2 cannot be improved: for balls, $n\ge3$ and $p>\frac n{n-2}$ there is $f\ne0$ with $M_\lambda f\le(1+C\lambda^2)f$ (first file, §5).

## 2. Claim ledger, idea

| # | Claim | Tag |
|---|---|---|
| C1 | Tools (T1)--(T6), constants independent of $n$ | (T1), (T4) quoted; the others [proved], §3 |
| C2 | Proposition A: small gain $\Rightarrow$ small Besov quantity $\mathfrak D_p(f)$ | [proved], §4 |
| C3 | Proposition B: small $\mathfrak D_p(f)$ $\Rightarrow$ gain of the centred operator | [proved], §5 |
| C4 | Theorems 1 and 2 | [proved], §6 |
| C5 | the main inequality of §4 tested for cubes up to dimension 200 | [numerical], §7 |

**The idea.** Normalize $K$ so that its covariance matrix is the identity; then $K$ contains the Euclidean unit ball. Let $u(x,\tau)=e^{\tau\Delta/2}f(x)$ and
$$\mathfrak D_p(f)=\int_0^\infty\int_{\mathbb R^n}\bigl(\sqrt\tau\,|\nabla u(x,\tau)|\bigr)^pdx\,\frac{d\tau}\tau .$$
*Step A.* If $g=M_\lambda f-f$, then $M_\lambda u(\cdot,\tau)\le u(\cdot,\tau)+e^{\tau\Delta/2}g$ for every $\tau$. Average $u(\cdot,\tau)$ over $x+z+sK$ with $s=\epsilon\sqrt\tau$, and shift the centre by $z=\lambda s\frac{\nabla u}{|\nabla u|}$. The shift is allowed, because it has Euclidean length $\lambda s$; it raises the average by $\lambda\epsilon\sqrt\tau|\nabla u|$. The averaging itself costs only $O(\epsilon^2)$, in the mean and *independently of $n$*, because it is symmetric and the covariance of $K$ is the identity. With $\epsilon\approx\lambda$, the weight $(\sqrt\tau|\nabla u|)^{p-1}$ and all scales $\tau$ together, this gives $\lambda^2\mathfrak D_p(f)\le C_p\|g\|_p\|f\|_p^{p-1}$. *Step B.* $\mathfrak D_p(f)$ is a Besov norm ($\dot B^0_{p,p}$), while $\|f\|_p$ is a square function norm. If $\mathfrak D_p(f)\ll\|f\|_p^p$, then $f$ changes little on each single scale, and the martingale $u(X_t,T-t)$ along a Brownian path, from coarse to fine scales, stays close to $\sup_rA_rf(X_T)$. For a continuous martingale Doob's inequality can be reversed: its maximum has an $L^p$ norm $\ge(\frac p{p-1})^{1/p}\|f\|_p$. So already the centred operator has a gain. One of the two alternatives always produces a gain.

## 3. Normalization and tools

**Normalization.** If $T$ is linear and invertible, $M^{TK}_\lambda(f\circ T^{-1})=(M_\lambda^Kf)\circ T^{-1}$. So we may assume $E\,w_iw_j=\delta_{ij}$, where $w$ is uniformly distributed on $K$ (law $\mu$). Then for every unit vector $\theta$ $\max_{K}\langle\cdot,\theta\rangle\ge(E\langle w,\theta\rangle^2)^{1/2}=1$. Hence $K$ contains the closed Euclidean unit ball, and
$$\|z\|_K\le|z|\qquad(z\in\mathbb R^n).\tag{3.1}$$
$|\cdot|$ is the Euclidean norm of vectors and the Hilbert--Schmidt norm of matrices, $\|\cdot\|_p$ the norm of $L^p(\mathbb R^n)$, also for vector or matrix valued functions. $P_\tau=e^{\tau\Delta/2}$, $P_\tau\varphi(x)=E\varphi(x+\sqrt\tau\zeta)$, $\zeta$ a standard Gaussian vector. $\varphi^\sharp=\sup_{\tau>0}P_\tau|\varphi|$, $\mathcal G\varphi=\bigl(\int_0^\infty|\nabla P_\tau\varphi|^2d\tau\bigr)^{1/2}$.

**(T1)** $\|\varphi^\sharp\|_q\le C_q\|\varphi\|_q$, $1<q\le\infty$ (Stein's maximal theorem for symmetric diffusion semigroups).

**(T2)** For a function $F$ with values in a Euclidean space, $\sqrt\tau\,|\nabla P_\tau F|\le(P_\tau|F|^2)^{1/2}$. So $\|\sqrt\tau\nabla P_\tau F\|_p\le\|F\|_p$ for $p\ge2$. *Proof.* $\sqrt\tau\nabla P_\tau F(x)=E[F(x+\sqrt\tau\zeta)\otimes\zeta]$. For a matrix $B$ with $|B|\le1$, $E\langle F,B\zeta\rangle\le(E|F|^2)^{1/2}(E|B\zeta|^2)^{1/2}$ and $E|B\zeta|^2=|B|^2\le1$.

**(T3)** For $\varphi\ge0$, $t>0$, $h\in\mathbb R^n$: $P_t\varphi(x+h)\le e^{|h|^2/2t}(P_t\varphi^2(x))^{1/2}$. *Proof.* The Gaussian density satisfies $\gamma_t(y-h)=\gamma_t(y)e^{\langle y,h\rangle/t-|h|^2/2t}$; use the Cauchy--Schwarz inequality and $Ee^{2\langle\sqrt t\zeta,h\rangle/t}=e^{2|h|^2/t}$.

**(T4)** For a linear map $B$ from $\mathbb R^n$ to a Euclidean space, $(E|Bw|^p)^{1/p}\le\kappa_p|B|$, $p\ge2$ (Borell's lemma for log-concave measures, and $E|Bw|^2=|B|^2$). Consequently, for smooth $F$ with $\nabla F\in L^p$ and $s>0$
$$\Bigl(\int\!\!\int|F(x+sw)-F(x)|^pdx\,d\mu(w)\Bigr)^{1/p}\le\kappa_p\,s\,\|\nabla F\|_p ,\tag{3.2}$$
because $F(x+sw)-F(x)=\int_0^s\nabla F(x+tw)w\,dt$ and Lebesgue measure is invariant under $x\mapsto x+tw$.

**(T5)** $\|\mathcal G\varphi\|_q\le C_q\|\varphi\|_q$ for $1<q\le2$ and for $4\le q<\infty$. *Proof.* (This is known for all $1<q<\infty$; here is a short proof.) *Let $1<q\le2$*; we may assume $0\le\varphi\in C_c^\infty$, $\varphi\not\equiv0$ (split $\varphi=\varphi_+-\varphi_-$, approximate). For $u=P_\tau\varphi>0$ we have $(\frac12\Delta-\partial_\tau)u^q=\frac{q(q-1)}2u^{q-2}|\nabla u|^2$. Let $I(x)$ be the integral of this over $\tau\in(0,\infty)$; integration in $x$ gives $\int I\le\int\varphi^q$. Now $(\mathcal G\varphi)^2\le\frac2{q(q-1)}(\varphi^\sharp)^{2-q}I$, so by Hölder's inequality and (T1) $\int(\mathcal G\varphi)^q\le C_q(\int(\varphi^\sharp)^q)^{(2-q)/2}(\int I)^{q/2}\le C_q\|\varphi\|_q^q$.
*Let $q\ge4$, $\varphi\in C_c^\infty$.* Then $\mathcal G\varphi\in L^q$ (with a bound that may depend on $n$, by the classical theory). Let $0\le\psi\in C_c^\infty$ with $\|\psi\|_{q/(q-2)}\le1$, $u=P_\tau\varphi$, $\Psi=P_\tau\psi$. By Jensen's inequality $|\nabla u(x,2\tau)|^2\le P_\tau|\nabla u(\cdot,\tau)|^2(x)$, so $\int(\mathcal G\varphi)^2\psi\le2\int_0^\infty\int|\nabla u|^2\Psi\,dx\,d\tau$. Since $(\partial_\tau-\frac12\Delta)u^2=-|\nabla u|^2$, $\frac d{d\tau}\int u^2\Psi=\int u^2\Delta\Psi-\int|\nabla u|^2\Psi$, and therefore
$$\int_0^\infty\!\!\int|\nabla u|^2\Psi\,dx\,d\tau\le\int\varphi^2\psi-2\int_0^\infty\!\!\int u\,\nabla u\cdot\nabla\Psi\,dx\,d\tau\le\|\varphi\|_q^2+2\int\varphi^\sharp\,\mathcal G\varphi\,\mathcal G\psi\,dx .$$
The exponents $q,q,\frac q{q-2}$ are conjugate and $\frac q{q-2}\in(1,2]$. So $\|\mathcal G\varphi\|_q^2\le C_q\|\varphi\|_q^2+C_q\|\varphi\|_q\|\mathcal G\varphi\|_q$, which gives the claim. The general case follows by Fatou's lemma.

**(T6)** For $p\ge2$, $\sigma>0$ and vector fields $F$: $\|\sqrt\sigma\,\nabla\!\cdot P_{\sigma/2}F\|_{2p}\le C_p\|F\|_{2p}$. *Proof.* By duality we need $\|\sqrt\sigma\,\nabla P_{\sigma}\varphi\|_q\le C_q\|\varphi\|_q$ for $q=(2p)'\in(1,2)$ (and then replace $\sigma$ by $\frac\sigma2$). For $s\le\sigma$, $|\nabla P_\sigma\varphi|\le P_{\sigma-s}|\nabla P_s\varphi|$, so $\|\nabla P_\sigma\varphi\|_q\le\|\nabla P_s\varphi\|_q$. Hence $\sigma\|\nabla P_\sigma\varphi\|_q^2\le\int_0^\sigma\bigl\||\nabla P_s\varphi|^2\bigr\|_{q/2}ds\le\Bigl\|\int_0^\sigma|\nabla P_s\varphi|^2ds\Bigr\|_{q/2}\le\|\mathcal G\varphi\|_q^2\le C_q\|\varphi\|_q^2$, by the reverse Minkowski inequality for the exponent $\frac q2\le1$ and (T5).

## 4. Step A: a small gain makes $\mathfrak D_p(f)$ small

Let $4\le p<\infty$, $0\le f\in L^p$, $u(x,\tau)=P_\tau f(x)$, $b(x,\tau)=\sqrt\tau\,\nabla u(x,\tau)$, $\beta(\tau)=\|b(\cdot,\tau)\|_p$. So $\mathfrak D_p(f)=\int_0^\infty\beta(\tau)^p\frac{d\tau}\tau$. By (T2) $|b|\le(P_\tau f^2)^{1/2}$; so $b^\sharp:=\sup_\tau|b(\cdot,\tau)|\le((f^2)^\sharp)^{1/2}$ and $\|b^\sharp\|_p\le C_p\|f\|_p$ by (T1) for the exponent $\frac p2>1$. As $\int_0^\infty|b|^2\frac{d\tau}\tau=(\mathcal Gf)^2$, Hölder's inequality and (T5) give
$$\mathfrak D_p(f)\le\int(b^\sharp)^{p-2}(\mathcal Gf)^2dx\le C_p\|f\|_p^p<\infty .\tag{4.1}$$
Also, by (T2) and $D^2u(\cdot,\tau)=\nabla P_{\tau/2}\nabla u(\cdot,\tfrac\tau2)$,
$$\tau\,\|D^2u(\cdot,\tau)\|_p\le\tau\bigl(\tfrac\tau2\bigr)^{-1/2}\|\nabla u(\cdot,\tfrac\tau2)\|_p=2\beta(\tfrac\tau2).\tag{4.2}$$

**Proposition A.** For $4\le p<\infty$, $\lambda\in(0,1]$, $0\le f\in L^p$ and $g=M_\lambda f-f$: $\ \mathfrak D_p(f)\le C_p\lambda^{-2}\|g\|_p\|f\|_p^{p-1}$.

*Proof.* $M_\lambda f\in L^p$, since $M_1$ is bounded on $L^p(\mathbb R^n)$; $g\ge0$ a.e. (Lebesgue's theorem). Put $v(x,\tau)=P_\tau g(x)$. If $s>0$ and $\|z\|_K\le\lambda s$, then $A_sf(y+z)\le M_\lambda f(y)$ for all $y$. Taking the average over $y=x+\sqrt\tau\zeta$ we get
$$A_su(\cdot,\tau)(x+z)\le P_\tau(M_\lambda f)(x)=u(x,\tau)+v(x,\tau)\qquad(x\in\mathbb R^n,\ \tau,s>0,\ \|z\|_K\le\lambda s).\tag{4.3}$$
Let $0<\epsilon\le1$, $s=\epsilon\sqrt\tau$, $\theta=b/|b|$ where $b\ne0$, $\theta=0$ otherwise, and $z(x,\tau)=\lambda s\,\theta(x,\tau)$. By (3.1) $\|z\|_K\le|z|\le\lambda s$. Multiply (4.3) by the weight $\omega=|b|^{p-1}$ and integrate:
$$\int_0^\infty\bigl(J_1(\tau)+J_2(\tau)\bigr)\frac{d\tau}\tau\le\int_0^\infty\!\!\int\omega v\,dx\frac{d\tau}\tau,\qquad J_1=\int\omega\,(A_su-u)\,dx,\quad J_2=\int\omega(x)\bigl(A_su(x+z)-A_su(x)\bigr)dx .\tag{4.4}$$

*The right side.* $\int_0^\infty\omega v\frac{d\tau}\tau\le g^\sharp(b^\sharp)^{p-3}(\mathcal Gf)^2$, so by Hölder's inequality with exponents $p,\frac p{p-3},\frac p2$, (T1) and (T5), it is at most $C_p\|g\|_p\|f\|_p^{p-1}$.

*$J_1$: the cost of averaging.* The law of $w$ is symmetric. So, with $\omega'=\omega(x+sw,\tau)$ and similar notation,
$$J_1=\int\!\!\int\omega\,(u'-u)\,dx\,d\mu(w)=-\frac12\int\!\!\int(\omega'-\omega)(u'-u)\,dx\,d\mu(w).$$
As $|\omega'-\omega|\le(p-1)(|b|^{p-2}+|b'|^{p-2})|b'-b|$, Hölder's inequality (exponents $\frac p{p-2},p,p$), (3.2) and (4.2) give
$$|J_1|\le(p-1)\,\beta(\tau)^{p-2}\,\kappa_ps\sqrt\tau\|D^2u\|_p\,\kappa_ps\|\nabla u\|_p\le C_p\epsilon^2\beta(\tau)^{p-1}\beta(\tfrac\tau2).$$

*$J_2$: the gain of the shift.* $A_su(x+z)-A_su(x)=E_w[u(x+sw+z)-u(x+sw)]$. With $y=x+sw$, $|z|\le\lambda s$, and $R(y,\tau)=\sup_{|h|\le\lambda s}|D^2u(y+h,\tau)|$,
$$u(y+z)-u(y)\ge\langle\nabla u(y),z\rangle-\tfrac12|z|^2R(y)\ge\lambda s|\nabla u(x)|-\lambda s|\nabla u(x+sw)-\nabla u(x)|-\tfrac12\lambda^2s^2R(x+sw).$$
Multiply by $\omega(x)$ and integrate. The first term gives $\lambda\epsilon\int|b|^pdx=\lambda\epsilon\,\beta(\tau)^p$, since $s|\nabla u|=\epsilon|b|$. The second term is at most $\lambda s\,\beta^{p-1}\kappa_ps\|D^2u\|_p\le C_p\lambda\epsilon^2\beta(\tau)^{p-1}\beta(\frac\tau2)$ by Hölder's inequality, (3.2) and (4.2). For the third one note that $D^2u(\cdot,\tau)=P_{\tau/2}D^2u(\cdot,\frac\tau2)$ and $\lambda^2s^2\le\tau$, so (T3) with $t=\frac\tau2$ gives $R(y,\tau)\le e\,(P_{\tau/2}|D^2u(\cdot,\frac\tau2)|^2(y))^{1/2}$ and $\|R(\cdot,\tau)\|_p\le e\|D^2u(\cdot,\frac\tau2)\|_p\le4e\,\tau^{-1}\beta(\frac\tau4)$, by (4.2) for $\frac\tau2$. Since $A_s$ is a contraction on $L^p$, the third term is at most $\frac12\lambda^2s^2\beta^{p-1}\|R\|_p\le C\lambda^2\epsilon^2\beta(\tau)^{p-1}\beta(\frac\tau4)$. Altogether
$$J_1+J_2\ge\lambda\epsilon\,\beta(\tau)^p-C_p\epsilon^2\beta(\tau)^{p-1}\bigl(\beta(\tfrac\tau2)+\beta(\tfrac\tau4)\bigr).$$

*Conclusion.* By Hölder's inequality for the measure $\frac{d\tau}\tau$, which is invariant under dilations, $\int\beta(\tau)^{p-1}\beta(\frac\tau2)\frac{d\tau}\tau\le\mathfrak D_p(f)$, and the same holds with $\frac\tau4$. So (4.4) gives $(\lambda\epsilon-C_p\epsilon^2)\mathfrak D_p(f)\le C_p\|g\|_p\|f\|_p^{p-1}$. With $C_p\ge1$ from the left side, take $\epsilon=\frac\lambda{2C_p}$. ∎

## 5. Step B: if $\mathfrak D_p(f)$ is small, the centred operator has a gain

**Proposition B.** For $4\le p<\infty$ and $0\le f\in L^p$: $\ \bigl(\frac p{p-1}\bigr)^{1/p}\|f\|_p\le\|M_0f\|_p+C_p\,\mathfrak D_p(f)^{1/p}$, where $M_0f=\sup_{r>0}A_rf$ is the centred operator.

*Proof.* **(i) Reverse Doob inequality.** Fix $T>0$. Let $y$ have Lebesgue measure on $\mathbb R^n$ as its (infinite) law, let $B$ be an independent Brownian motion, $X_t=y+B_t$, $0\le t\le T$, and
$$M_t=u(X_t,T-t)\quad(0\le t<T),\qquad M_T=f(X_T),\qquad M^*=\sup_{0\le t<T}M_t .$$
For a.e. fixed $y$, $M_t=E[f(X_T)|\mathcal F_t]$ is a continuous martingale on $[0,T)$, $M_t\to M_T$ a.s., and $M_0=u(y,T)$. For $\rho>M_0$ stop at the first time with $M_t=\rho$: $\rho P(M^*\ge\rho)=E[M_T;M^*\ge\rho]$ (for a.e. $\rho$). Multiply by $p\rho^{p-2}$ and integrate over $\rho>M_0$:
$$E(M^*)^p=M_0^p+\tfrac p{p-1}E\bigl[M_T\bigl((M^*)^{p-1}-M_0^{p-1}\bigr)\bigr]\ge\tfrac p{p-1}E[M_T^p]-\tfrac1{p-1}M_0^p,$$
because $M^*\ge M_T$ and $EM_T=M_0$. Integrate over $y$. $X_T$ has Lebesgue measure as its law; so, with $\|\cdot\|_{L^p}$ for the measure $dy\otimes P$,
$$\|M^*\|_{L^p}^p\ge\tfrac p{p-1}\|f\|_p^p-\tfrac1{p-1}\|P_Tf\|_p^p .\tag{5.1}$$

**(ii) Comparison with $M_0f(X_T)$.** Let $\tau_j=2^{-j}T$, $t_j=T-\tau_j$, $j\ge0$. For $t_j\le t\le t_{j+1}$
$$M_t\le A_{\sqrt{\tau_j}}f(X_T)+a_j+b_j+c_j,$$
$$a_j=\sup_{t_j\le t\le t_{j+1}}|M_t-M_{t_j}|,\quad b_j=|u(X_{t_j},\tau_j)-u(X_T,\tau_j)|,\quad c_j=\bigl|(P_{\tau_j}-A_{\sqrt{\tau_j}})f(X_T)\bigr| .$$
Hence $\|M^*\|_{L^p}\le\|M_0f\|_p+\bigl(\sum_j\|a_j\|^p_{L^p}\bigr)^{1/p}+\bigl(\sum_j\|b_j\|^p_{L^p}\bigr)^{1/p}+\bigl(\sum_j\|c_j\|^p_{L^p}\bigr)^{1/p}$.

*$a_j$.* By Doob's inequality $\|a_j\|_{L^p}\le p'\|M_{t_{j+1}}-M_{t_j}\|_{L^p}$. Given $X_{t_j}=x$, $M_{t_{j+1}}-M_{t_j}=\Phi(\zeta)-E\Phi(\zeta)$ with $\Phi(\zeta)=u(x+\sqrt{\tau_{j+1}}\zeta,\tau_{j+1})$. The Gaussian Poincaré inequality in $L^p$ (Maurey, Pisier: $E|\Phi(\zeta)-E\Phi(\zeta)|^p\le(\frac\pi2)^pE|\zeta_1|^p\,E|\nabla\Phi(\zeta)|^p$) and integration over $x$ give $\|a_j\|_{L^p}\le C_p\beta(\tau_{j+1})$.
*$b_j$.* $X_T=X_{t_j}+\sqrt{\tau_j}\zeta$ with $\zeta$ independent of $X_{t_j}$. As in (3.2), $\|b_j\|_{L^p}\le(E|\zeta_1|^p)^{1/p}\sqrt{\tau_j}\|\nabla u(\cdot,\tau_j)\|_p=C_p\beta(\tau_j)$.
As $\|\nabla u(\cdot,\tau)\|_p$ is non-increasing in $\tau$, $\sum_{j\in\mathbb Z}\beta(2^{-j}T)^p\le C_p\mathfrak D_p(f)$. This settles $a_j$ and $b_j$.

*$c_j$.* Let $r=\sqrt{\tau_j}$, $\mathcal T_r=P_{r^2}-A_r$. In $L^p$, $f=-\int_0^\infty\partial_\sigma P_\sigma f\,d\sigma=-\frac12\int_0^\infty\nabla\!\cdot P_{\sigma/2}\nabla u(\cdot,\tfrac\sigma2)\,d\sigma$. So with the operators $\mathcal S_\sigma=\mathcal T_r\circ\sqrt\sigma\,\nabla\!\cdot P_{\sigma/2}$ (from vector fields to functions)
$$\|\mathcal T_rf\|_p\le\frac12\int_0^\infty\|\mathcal S_\sigma\|_{L^p\to L^p}\,\bigl\|\sqrt\sigma\,\nabla u(\cdot,\tfrac\sigma2)\bigr\|_p\frac{d\sigma}\sigma .\tag{5.2}$$
*Claim:* $\|\mathcal S_\sigma\|_{L^p\to L^p}\le C_p\min(\varrho,\varrho^{-1})^{\alpha}$ with $\varrho=\sqrt\sigma/r$, $\alpha=\frac1{p-1}$. On $L^2$, $\mathcal S_\sigma$ is a Fourier multiplier with norm at most $\sup_\xi|m(r\xi)|\sqrt\sigma|\xi|e^{-\sigma|\xi|^2/4}$, where $m(\xi)=e^{-|\xi|^2/2}-\hat\mu(\xi)$, $\hat\mu(\xi)=E\cos\langle w,\xi\rangle$. We have $|m(\xi)|\le|\xi|^2$, since $E\langle w,\xi\rangle^2=|\xi|^2$. The law of $\langle w,\xi/|\xi|\rangle$ has an even log-concave density with variance $1$; it is unimodal and bounded by an absolute constant, so $|\hat\mu(\xi)|\le C/|\xi|$ and $|m(\xi)|\le C\min(|\xi|^2,|\xi|^{-1})$. With $q=r|\xi|$ the norm is at most $C\sup_{q>0}\min(q^2,q^{-1})\,\varrho q\,e^{-\varrho^2q^2/4}\le C\min(\varrho,\varrho^{-2})$. On $L^{2p}$ the norm is at most $2C_p$ by (T6), because $\|\mathcal T_r\|\le2$. The Riesz--Thorin theorem, $\frac1p=\frac{1-\vartheta}2+\frac\vartheta{2p}$ with $1-\vartheta=\frac1{p-1}$, proves the claim.
By (5.2) and Minkowski's inequality in $\ell^p$, applied with $\sigma=\varrho^2\tau_j$,
$$\Bigl(\sum_{j}\|c_j\|_{L^p}^p\Bigr)^{1/p}=\Bigl(\sum_j\|\mathcal T_{\sqrt{\tau_j}}f\|_p^p\Bigr)^{1/p}\le C_p\int_0^\infty\min(\varrho,\varrho^{-1})^\alpha\Bigl(\sum_{j\in\mathbb Z}\beta(\tfrac12\varrho^22^{-j}T)^p\Bigr)^{1/p}\frac{d\varrho}\varrho\le C_p\,\mathfrak D_p(f)^{1/p}.$$
So $\|M^*\|_{L^p}\le\|M_0f\|_p+C_p\mathfrak D_p(f)^{1/p}$ for every $T$. Let $T\to\infty$ in (5.1): $\|P_Tf\|_p\to0$. ∎

## 6. Proof of Theorems 1 and 2

*Theorem 2.* Let $p\ge4$, $\|f\|_p=1$, $g=M_\lambda f-f$ and $\eta=\lambda^{-2}\|g\|_p$. $M_0f\le M_\lambda f$, so Propositions A and B give
$$\bigl(\tfrac p{p-1}\bigr)^{1/p}\le\|M_\lambda f\|_p+C_p\mathfrak D_p(f)^{1/p}\le1+\|g\|_p+C_p\eta^{1/p}\le1+\eta+C_p\eta^{1/p}.$$
The left side is larger than $1$. So $\eta\ge c_p>0$. ∎

*Theorem 1.* If $p\ge4$, then $\|M_\lambda f\|_p^p=\|f+g\|_p^p\ge\|f\|_p^p+\|g\|_p^p\ge(1+c_p\lambda^{2p})\|f\|_p^p$. If $1<p<4$ and $0\le f\in L^p$, put $h=f^{p/4}\in L^4$. By Jensen's inequality $M_\lambda h\le(M_\lambda f)^{p/4}$, so $\int(M_\lambda f)^p\ge\int(M_\lambda h)^4\ge(1+c\lambda^8)\int h^4=(1+c\lambda^8)\int f^p$. ∎

## 7. Sanity checks

1. *Where $\lambda>0$ is used.* Only in the first term of $J_2$. For $\lambda=0$ Proposition A must fail: for balls, $n\ge3$, $p>\frac n{n-2}$ there are $f\ne0$ with $M_0f=f$, so $g=0$ and $\mathfrak D_p(f)>0$. Proposition B is true for $\lambda=0$ and does not contradict this, because $\mathfrak D_p(f)$ is not small there.
2. *Indicators.* For $n=1$, $f=\mathbf 1_{[0,1]}$ we have $M_\lambda f=\frac{1+\lambda}{2(1+d)}$ at distance $d$ from $[0,1]$, so $\|M_\lambda f\|_p^p-\|f\|_p^p=\frac2{p-1}(\frac{1+\lambda}2)^p$. Hence for fixed $\lambda<1$ the constant in Theorem 1 must decay exponentially in $p$. For $f=\mathbf 1_{[0,1]^n}$ and $K$ a cube the relevant scale is $\sqrt\tau\approx\frac1n$: at this scale a typical point of the cube has a bounded number of coordinates near the boundary, $|b|\approx1$ with positive probability, and $\mathfrak D_p(f)\approx_p\|f\|_p^p$ for all $n$.
3. *Slowly varying functions.* For $f=|x|^{-a}$ on $1<|x|<R$, $ap$ close to $n$, $p\gg n$, the quantity $\mathfrak D_p(f)$ is much smaller than $\|f\|_p^p$; the gain is of the order $\frac1{p}$ and comes from Step B.
4. *Numerics* (`code_A/drift_vs_diffusion.py`): $f=\mathbf 1_{[0,1]^n}$, $K=[-\sqrt3,\sqrt3]^n$. The quotient of $\int(J_1+J_2)\frac{d\tau}\tau$ and $\lambda\epsilon\,\mathfrak D_p(f)$, computed by Monte Carlo sampling in $x$, was between $0.95$ and $1.03$ for $p=4$, $\lambda=1$, $\epsilon=0.05$ and $0.15$, $n=1,5,30,200$: no loss with the dimension, as (4.4) and the estimates of $J_1,J_2$ say. Evidence only.

## 8. Match with the sheet

Question (a): "What is the true order of $\varepsilon^*(n,p,\lambda)$ as $n\to\infty$ [...]: exponential decay, polynomial decay, or a positive lower bound independent of $n$?" *Answer:* a positive lower bound independent of $n$ and of $K$, for every $\lambda\in(0,1]$ and $1<p<\infty$; together with the upper bound of `uncentered-balls-sharp` the order in $n$ is $1$. This removes from "Still open" the item "dimension-free bounds for fixed $\lambda<1$ and large $p$ for cubes and other bodies whose cone measure has flat caps". It contains, with other constants, items (vii) and (viii). The missing lemma of the eighth pass, the single-band inequality $(P_n)$, is not proved here and is not needed.

*Not claimed:* sharp constants; a dimension-free bound of the order $\lambda^2$ for $\|M_\lambda f\|_p^p-\|f\|_p^p$ as $\lambda\to0$ (Theorem 1 has $\lambda^{2p}$; for fixed $n$ the first file has $c(n,p)\lambda^2$).

## 9. Literature and novelty

*Known tools:* Stein's maximal theorem and Littlewood--Paley theory for semigroups; Borell's lemma; the Fourier estimate $|\hat\mu(\xi)|\le C\min(1,|\xi|^{-1})$ for isotropic bodies goes back to Bourgain (1986) and is elementary in the normalization used here; the reversed Doob inequality for continuous martingales is classical. Comparing averages over convex bodies with a semigroup is the standard method for *upper* dimension-free bounds (Stein, Bourgain, Carbery).
*Searched on 22 December 2026:* web search for dimension-free lower bounds of maximal operators; the earlier searches for this problem (works that cite the source; "almost centered"). Nothing found on lower bounds with constants independent of the dimension for $\lambda<1$.
*Verdict:* Theorems 1 and 2 are NEW AS FAR AS WE CAN TELL; so is the method (Propositions A and B). It uses neither covering arguments nor level sets.

## 10. The steps an auditor should attack hardest

1. §4, $J_1$: the symmetrization and the use of (3.2) for $u$ and for $b$; this is where a dependence on $n$ could hide.
2. §4, third term of $J_2$: (T3) is used with a shift of Euclidean length $\le\sqrt\tau$, and $A_s$ only as a contraction on $L^p$; no maximal theorem for $K$ is used.
3. §4: the shift $z$ has $|z|\le\lambda s$, hence $\|z\|_K\le\lambda s$, by (3.1); it depends on $x$ and $\tau$, but (4.3) holds for every fixed $z$ and is applied pointwise.
4. §5(ii): (5.2) and the norms of $\mathcal S_\sigma$ on $L^2$ and on $L^{2p}$; (T6) needs an exponent $2p<\infty$.
5. §6: $\eta\ge c_p$ follows because both terms on the right tend to $0$ with $\eta$.

## 11. Proposed sheet text (LaTeX)

```latex
\item[(xi)] \emph{Question (a) for every $\lambda\in(0,1]$ and every body} (eighteenth pass). For every $1<p<\infty$ there is $c_p>0$ such that for all $n\ge1$, all
symmetric convex bodies $K\subset\R^n$, all $\lambda\in(0,1]$ and $0\le f\in L^p(\R^n)$, $\|M_\lambda f\|_p^p\ge(1+c_p\lambda^{2\max(p,4)})\|f\|_p^p$; for $p\ge4$ also
$\|M_\lambda f-f\|_p\ge c_p\lambda^2\|f\|_p$. So for fixed $\lambda$ and $p$ the gain lies between two positive constants that depend neither on $n$ nor on $K$. Proof: let the
covariance matrix of $K$ be the identity (then $K$ contains the Euclidean unit ball), $u(x,\tau)=e^{\tau\Delta/2}f(x)$, $g=M_\lambda f-f$ and
$\mathfrak D=\int_0^\infty\int(\sqrt\tau|\nabla u|)^p\,dx\,\frac{d\tau}\tau$. (A) Since $M_\lambda u(\cdot,\tau)\le u(\cdot,\tau)+e^{\tau\Delta/2}g$, one may average $u(\cdot,\tau)$ over a body
of size $\epsilon\sqrt\tau$ whose centre is shifted by $\lambda\epsilon\sqrt\tau$ in the direction of $\nabla u$; the shift gains $\lambda\epsilon\sqrt\tau|\nabla u|$ and the
averaging costs $O(\epsilon^2)$ in the mean, independently of $n$. With the weight $(\sqrt\tau|\nabla u|)^{p-1}$ this gives $\mathfrak D\le C_p\lambda^{-2}\|g\|_p\|f\|_p^{p-1}$ for
$p\ge4$. (B) $(\frac p{p-1})^{1/p}\|f\|_p\le\|M_0f\|_p+C_p\mathfrak D^{1/p}$: along a Brownian path $u(X_t,T-t)$ is a continuous martingale, its maximum has $L^p$ norm at least
$(\frac p{p-1})^{1/p}\|f\|_p$, and it differs from the averages of $f$ over bodies centred at the end point by at most $C_p\mathfrak D^{1/p}$. If $\|g\|_p\le c\lambda^2\|f\|_p$ with a small $c$,
(A) and (B) contradict each other. For $p<4$ apply the result for $p=4$ to $f^{p/4}$.
```
In "Still open" *delete* "dimension-free bounds for fixed $\lambda<1$ and large $p$ for cubes and other bodies whose cone measure has flat caps (for balls and cross-polytopes see (viii))".

## Errata after the audit (22 December 2026, 05:02 PT; the text above is unchanged, md5 7cc8df6bdaf0d8855328c33da5640236)

No mathematical correction. Additions and credits:

1. *Range.* Propositions A and B and Theorem 2 hold for $p\ge3$, and Theorem 1 with $\lambda^{2\max(p,3)}$. The condition $p\ge3$ is needed only on the right side of (4.4), and (T5) holds for all $q\ge2$: by the Burkholder--Davis--Gundy inequality for the martingale $u_{T-s}(X_s)$ and Jensen's inequality (`blind_reconstruction_A3.md`, (T6)). The sheet has this form.
2. *(T6) is elementary:* $\sqrt\sigma\,|\nabla P_\sigma\varphi|\le C_q(P_\sigma|\varphi|^q)^{1/q}$ for $1<q\le2$, by Hölder's inequality for the Gaussian measure (same file, (T2)).
3. *Credits.* The alternative "a gain at one scale, or averages that change little from scale to scale" is in the source for fixed $n$ (Lemma 1 and Theorem 2 there). Stein's maximal theorem: *Topics in harmonic analysis related to the Littlewood–Paley theory* (1970), Chapter III.
4. *§11:* the item on the sheet is (xiv); (xi) was taken. *§7.4:* the program in `code_A/` uses $\epsilon=0.1$.
