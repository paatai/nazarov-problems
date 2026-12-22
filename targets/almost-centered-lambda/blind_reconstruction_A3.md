Curated by Paata Ivanisvili

# Blind reconstruction A3 (level 1): a gain for the almost centred maximal operators that does not depend on the dimension

Statements: `blind_statements_A3.md` (md5 1e7e5d3dc6c18f9e87b5fd43e2959bc5). Started 22 December 2026, 04:30 PT. First version (both proofs complete): 04:44 PT. Final version: 04:56 PT.
Read: only the statements file and the rules. No other file of the folder was opened and the folder was not listed. No hints file was opened.
Disclosed: (1) the status list of the repository that was on the screen at the beginning of the session contained two file names of this folder, `constructor_A3.md` and `code_A/drift_vs_diffusion.py`; the second name can be read as a hint to the idea of Proposition A. (2) Section 3 of the statements file names the tools (heat semigroup, Borell's lemma for linear maps, marginals), which is a hint as well. (3) The literature was searched only after both theorems had been written down (04:44 PT), from 04:52 PT on, on arXiv only.

## Verdicts

| claim | verdict | where |
|---|---|---|
| Theorem 1 ($1<p<\infty$, gain $c_p\lambda^{2\max(p,4)}$) | **VALID**; the proof gives $\lambda^{2\max(p,3)}$ | Section 5 |
| Theorem 2 ($p\ge4$, $\|M_\lambda f-f\|_p\ge c_p\lambda^2\|f\|_p$) | **VALID**; the proof works for $p\ge3$ | Sections 3–5 |
| Addition: with constants independent of $n$, the power $\lambda^2$ in Theorem 2 is best possible for every $p>1$ | proved | Section 6 |

No correction of the statements is necessary.

**Route.** Put $K$ in isotropic position, $h=M_\lambda f-f\ge0$, $u_t=e^{t\Delta/2}f$, and measure the oscillation of $f$ by $\mathcal B^p=\int_0^\infty\|\sqrt t\,\nabla u_t\|_p^p\,\frac{dt}t$.
(A) *First order gain.* Moving the centre by $\lambda r$ in the direction of $\nabla u_t$ gains $\lambda r|\nabla u_t|$, averaging over $rK$ costs only $O(r^2)$ after integration against a suitable weight. With $r=\delta\lambda\sqrt t$ this gives $\lambda^2\mathcal B^p\le C_p\|h\|_p\|f\|_p^{p-1}$ for $p\ge3$.
(B) *If the oscillation is small, there is a gain already for $\lambda=0$.* The martingale $u_{T-s}(X_s)$, $X$ Brownian motion, is continuous, so its maximal function exceeds its last value by at least $\frac1p\|f\|_p$ in $L^p$; and up to $C_p\mathcal B$ this excess is at most $\|h\|_p$. So $\|f\|_p\le C_p(\|h\|_p+\mathcal B)$ for $p>2$.
(A) and (B) give Theorem 2. Theorem 1 follows from it by $(a+b)^p\ge a^p+b^p$ and Jensen's inequality.

## 1. Notation, reductions, the basic inequality

$|\cdot|$ is the Euclidean norm of $\mathbb R^n$, $\mathbb C^n$ and of finite dimensional Euclidean spaces $E$. For $F:\mathbb R^n\to E$ let $|DF(x)|=(\sum_j|\partial_jF(x)|^2)^{1/2}$ (Hilbert–Schmidt norm), $\|F\|_p=\|\,|F|\,\|_{L^p}$, $\tau_vF(x)=F(x+v)$. $g$ is a standard Gaussian vector in $\mathbb R^n$, $\gamma_p=(\mathbb E|g_1|^p)^{1/p}$, and $P_tF(x)=\mathbb EF(x+\sqrt t\,g)=e^{t\Delta/2}F(x)$. $w$ is uniformly distributed on $K$, and $A_rF(x)=\mathbb EF(x+rw)$ is the average over $x+rK$. $C_p,c_p>0$ depend only on $p$ and may change from line to line. $p'=p/(p-1)$.

**1.1. Isotropic position.** For an invertible linear map $T$ the substitution $a=Ta'$ gives $(M^K_\lambda f)\circ T=M^{T^{-1}K}_\lambda(f\circ T)$, and $\|F\circ T\|_p=|\det T|^{-1/p}\|F\|_p$. So both theorems are invariant under linear maps, and we may assume $\mathbb E\langle w,\xi\rangle^2=|\xi|^2$ for all $\xi$. Then $\max_{v\in K}\langle v,\xi\rangle\ge|\xi|$, hence
$$B:=\{|v|\le1\}\subset K. \tag{1.1}$$

**1.2. Basic inequality.** For $\lambda>0$ the function $M_\lambda f$ is lower semicontinuous: if the average over $a+rK$ is $>s$ and $\|x-a\|_K\le\lambda r$, the same average with a slightly larger $r'$ is still $>s$, and $\|x'-a\|_K\le\lambda r'$ for $x'$ near $x$. By Lebesgue's theorem $M_\lambda f\ge f$ a.e. Let $h=M_\lambda f-f\ge0$. We may assume $0<\|f\|_p<\infty$ and $\|h\|_p<\infty$. By definition $A_rf(x+y)\le M_\lambda f(x)$ for all $x$, all $r>0$ and all $y\in\lambda rK$. In particular
$$A_rf\le f+h\quad\text{a.e., for all }r>0 \tag{1.2}$$
(one null set for all $r$). Applying $P_t$, which commutes with translations and with $A_r$, we get with $u_t=P_tf$
$$A_ru_t(x+y)\le u_t(x)+P_th(x)\qquad\text{for all }x\in\mathbb R^n,\ t,r>0,\ y\in\lambda rK . \tag{1.3}$$
Everything in (1.3) is continuous in $x$, and $y$ may depend on $x$.

## 2. Tools (all constants independent of $n$ and $K$)

**(T1)** For $F:\mathbb R^n\to E$: $\sqrt t\,|DP_tF|\le(P_t|F|^2)^{1/2}$ pointwise. Hence $\sqrt t\,\|DP_tF\|_p\le\|F\|_p$ for $2\le p\le\infty$.
*Proof.* $\sqrt t\,DP_tF(x)=\mathbb E\,F(x+\sqrt tg)\otimes g$. Its scalar product with a Hilbert–Schmidt operator $S$ is $\mathbb E\langle F(x+\sqrt tg),Sg\rangle\le(P_t|F|^2(x))^{1/2}(\mathbb E|Sg|^2)^{1/2}$, and $\mathbb E|Sg|^2=|S|^2$. ∎

**(T2)** For $F:\mathbb R^n\to\mathbb C^n$ and $2\le p<\infty$: $\sqrt t\,\|\operatorname{div}P_tF\|_p\le\gamma_p\|F\|_p$.
*Proof.* Let $\varphi\in L^{p'}$. For a unit vector $c\in\mathbb C^n$, $|\mathbb E\varphi(x+\sqrt tg)\langle g,c\rangle|\le(P_t|\varphi|^{p'}(x))^{1/p'}(\mathbb E|\langle g,c\rangle|^p)^{1/p}$, and the last factor is at most $\gamma_p$ (Minkowski's inequality in $L^{p/2}$ for real and imaginary part). So $\|\sqrt t\,\nabla P_t\varphi\|_{p'}\le\gamma_p\|\varphi\|_{p'}$; dualize. ∎

**(T3)** If $|z|\le\sqrt t$, then $|P_{t/2}F(x+z)|\le e\,(P_{t/2}|F|^2(x))^{1/2}$.
*Proof.* With $\zeta=z\sqrt{2/t}$, $|\zeta|^2\le2$, the Cameron–Martin formula gives $P_{t/2}F(x+z)=\mathbb EF(x+\sqrt{t/2}\,g)e^{\langle g,\zeta\rangle-|\zeta|^2/2}$; use the Cauchy–Schwarz inequality and $\mathbb Ee^{2\langle g,\zeta\rangle-|\zeta|^2}=e^{|\zeta|^2}\le e^2$. ∎

**(T4)** (Borell) For $p\ge2$ and a linear map $S:\mathbb R^n\to E$: $(\mathbb E|Sw|^p)^{1/p}\le\kappa_p(\mathbb E|Sw|^2)^{1/2}=\kappa_p|S|$, $\kappa_p$ depending only on $p$. For $g$ in place of $w$ the same holds with $\gamma_p$ (Minkowski). *Consequence:* if $F$ is smooth and $F,DF\in L^p$, then
$$\bigl(\mathbb E\|\tau_{rw}F-F\|_p^p\bigr)^{1/p}\le\kappa_p\,r\,\|DF\|_p,\qquad\bigl(\mathbb E\|\tau_{rg}F-F\|_p^p\bigr)^{1/p}\le\gamma_p\,r\,\|DF\|_p . \tag{2.1}$$
*Proof.* $\tau_{rw}F-F=\int_0^1(DF)(\cdot+srw)[rw]\,ds$, so $\|\tau_{rw}F-F\|_p\le r\|DF(\cdot)w\|_p$, and $\mathbb E\|DF(\cdot)w\|_p^p=\int\mathbb E|DF(x)w|^pdx\le\kappa_p^p\|DF\|_p^p$. ∎

**(T5)** $|\eta|\,|\mathbb Ee^{i\langle\eta,w\rangle}|\le C_0$ for all $\eta\in\mathbb R^n$, $C_0$ absolute.
*Proof.* Let $\eta=|\eta|\theta$. The density $\varphi$ of $\langle w,\theta\rangle$ is even and log-concave with variance $1$. So it does not increase on $[0,\infty)$, and $|2\int_0^\infty\varphi(s)\cos(|\eta|s)ds|\le2\varphi(0)/|\eta|$ (second mean value theorem). Let $m=\varphi(0)$ and $s_0=\sup\{s:\varphi(s)\ge m/e\}$. By log-concavity $\varphi\ge m/e$ on $[0,s_0)$ and $\varphi(s)\le me^{-s/s_0}$ for $s>s_0$. Hence $1=\int\varphi\ge2s_0m/e$ and $1=\int s^2\varphi\le2ms_0^3\bigl(\frac13+\int_1^\infty v^2e^{-v}dv\bigr)=2ms_0^3(\frac13+\frac5e)\le Cm^{-2}$. So $m\le\sqrt C$, and $C_0=2\sqrt C$. ∎

**(T6)** Let $D^*=\sup_{t>0}\sqrt t|\nabla P_tf|$ and $G=(\int_0^\infty|\nabla P_tf|^2dt)^{1/2}$. Then $\|D^*\|_p\le C_p\|f\|_p$ for $2<p<\infty$ and $\|G\|_p\le C_p\|f\|_p$ for $2\le p<\infty$.
*Proof.* By (T1) $D^*\le(\sup_tP_tf^2)^{1/2}$; use Stein's maximal theorem in $L^{p/2}$. For $G$ let $X_s=x+b_s$, $b$ a Brownian motion, and $T>0$. By Itô's formula $m_s=u_{T-s}(X_s)$ is a martingale with $dm_s=\langle\nabla u_{T-s}(X_s),db_s\rangle$, $m_T=f(X_T)$. By the Burkholder–Davis–Gundy inequality, integrated over $x\in\mathbb R^n$, $\int\mathbb E(\int_0^T|\nabla u_{T-s}(X_s)|^2ds)^{p/2}dx\le C_p\|f\|_p^p$. With respect to $dx\otimes\mathbb P$ the point $X_T$ has the Lebesgue measure as its law and is independent of the Brownian motion $\beta_t=X_{T-t}-X_T$. By Jensen's inequality for the mean over $\beta$ we get $\|(\int_0^TP_t|\nabla u_t|^2dt)^{1/2}\|_p\le C_p\|f\|_p$. Finally $|\nabla u_{2t}|^2=|P_t\nabla u_t|^2\le P_t|\nabla u_t|^2$, so $G^2=2\int_0^\infty|\nabla u_{2t}|^2dt\le2\int_0^\infty P_t|\nabla u_t|^2dt$. ∎

**The quantity $\mathcal B$.** For $p>2$ put
$$a(t)=\sqrt t\,\|\nabla u_t\|_p,\qquad\mathcal B=\Bigl(\int_0^\infty a(t)^p\,\frac{dt}t\Bigr)^{1/p}.$$
- (2.2) $\mathcal B^p\le\int(D^*)^{p-2}G^2dx\le C_p\|f\|_p^p<\infty$.
- (2.3) $\|tD^2u_t\|_p\le2a(t/2)$ and $\|tD^2u_{t/2}\|_p\le4a(t/4)$: apply (T1) to $D^2u_t=DP_{t/2}(\nabla u_{t/2})$ and to $D^2u_{t/2}=DP_{t/4}(\nabla u_{t/4})$.
- (2.4) $\|\nabla u_t\|_p$ does not increase in $t$. So $a(4^k)\le2a(t)$ for $4^{k-1}\le t\le4^k$, and $\sum_{k\in\mathbb Z}a(4^k)^p\le2^p\mathcal B^p$.

## 3. Proposition A (first order gain)

**Proposition A.** Let $3\le p<\infty$ and $0<\lambda\le1$. Then $\lambda^2\,\mathcal B^p\le C_p\,\|h\|_p\,\|f\|_p^{p-1}$.

*Proof.* Fix $t>0$ and write $u=u_t$, $F=\sqrt t\,\nabla u$, $W=|F|^{p-1}$; so $\|F\|_p=a(t)$ and $\|W\|_{p'}=a(t)^{p-1}$. Let $\epsilon\in(0,1]$ and $r=\epsilon\sqrt t$. Let $y(x)=\lambda r\,\nabla u(x)/|\nabla u(x)|$ if $\nabla u(x)\ne0$ and $y(x)=0$ otherwise. By (1.1) $y(x)\in\lambda rK$. We multiply (1.3) by $W$ and integrate:
$$\int W\,P_th\,dx\ \ge\ \int W(x)\bigl[A_ru(x+y(x))-u(x)\bigr]dx=I_1+I_2+I_3,$$
$$I_1=\int W(A_ru-u),\quad I_2=\int W\langle y,\nabla A_ru\rangle,\quad I_3=\int W(x)\bigl[A_ru(x+y(x))-A_ru(x)-\langle y(x),\nabla A_ru(x)\rangle\bigr]dx .$$

*The loss $I_1$.* $w$ and $-w$ have the same law. By the substitution $x\to x+rw$
$$I_1=-\tfrac12\,\mathbb E\int(\tau_{rw}W-W)(\tau_{rw}u-u)\,dx .$$
By (2.1) $(\mathbb E\|\tau_{rw}u-u\|_p^p)^{1/p}\le\kappa_pr\|\nabla u\|_p=\kappa_p\epsilon a(t)$. Since $\bigl||\alpha|^{p-1}-|\beta|^{p-1}\bigr|\le(p-1)(|\alpha|^{p-2}+|\beta|^{p-2})|\alpha-\beta|$, Hölder's inequality gives $\|\tau_{rw}W-W\|_{p'}\le2(p-1)a(t)^{p-2}\|\tau_{rw}F-F\|_p$, and by (2.1), (2.3) $(\mathbb E\|\tau_{rw}F-F\|_p^p)^{1/p}\le\kappa_pr\sqrt t\,\|D^2u\|_p\le2\kappa_p\epsilon\,a(t/2)$. Hence
$$|I_1|\le2(p-1)\kappa_p^2\,\epsilon^2\,a(t)^{p-1}a(t/2).$$

*The gain $I_2$.* $W\langle y,\nabla A_ru\rangle=\lambda\epsilon\,|F|^{p-2}\langle F,A_rF\rangle$, and $\|A_rF-F\|_p\le(\mathbb E\|\tau_{rw}F-F\|_p^p)^{1/p}\le2\kappa_p\epsilon a(t/2)$. So
$$I_2\ge\lambda\epsilon\bigl[a(t)^p-2\kappa_p\epsilon\,a(t)^{p-1}a(t/2)\bigr].$$

*The remainder $I_3$.* As $|y|\le\lambda r\le\sqrt t$, the bracket is at most $\frac{\lambda^2r^2}2\sup_{|z|\le\sqrt t}|D^2A_ru(x+z)|$ in absolute value. Now $D^2A_ru=P_{t/2}(A_rD^2u_{t/2})$. By (T3) the supremum is at most $e\,(P_{t/2}|A_rD^2u_{t/2}|^2(x))^{1/2}$, whose $L^p$ norm is at most $e\|D^2u_{t/2}\|_p\le\frac{4e}t\,a(t/4)$. So $|I_3|\le2e\lambda^2\epsilon^2a(t)^{p-1}a(t/4)$.

*Integration over $t$.* We integrate over $(0,\infty)$ with respect to $dt/t$. By Hölder's inequality and the invariance of $dt/t$ under dilations $\int a(t)^{p-1}a(t/2)\frac{dt}t\le\mathcal B^p$, and the same with $t/4$. With $L_p=2(p-1)\kappa_p^2+2\kappa_p+2e$ we get
$$\int_0^\infty\!\!\int W_t\,P_th\,dx\,\frac{dt}t\ \ge\ (\lambda\epsilon-L_p\epsilon^2)\,\mathcal B^p=\frac{\lambda^2}{4L_p}\,\mathcal B^p\qquad\text{for }\epsilon=\frac\lambda{2L_p}. \tag{3.1}$$
($\mathcal B<\infty$ by (2.2).)

*Upper bound.* Let $h^*=\sup_{t>0}P_th$; $\|h^*\|_p\le C_p\|h\|_p$ by Stein's theorem. As $p\ge3$,
$$\int_0^\infty W_t\frac{dt}t=\int_0^\infty\bigl(\sqrt t|\nabla u_t|\bigr)^{p-3}|\nabla u_t|^2dt\le(D^*)^{p-3}G^2 .$$
So the left side of (3.1) is at most $\int h^*(D^*)^{p-3}G^2dx\le\|h^*\|_p\|D^*\|_p^{p-3}\|G\|_p^2\le C_p\|h\|_p\|f\|_p^{p-1}$ by (T6). ∎

## 4. Proposition B (small oscillation)

**Proposition B.** Let $2<p<\infty$, $0\le f\in L^p$, $0\le h\in L^p$, and let (1.2) hold. Then $\|f\|_p\le C_p(\|h\|_p+\mathcal B)$.

*Proof.* Let $T=4^{k_0}$, $k_0\in\mathbb N$. On $\mathbb R^n\times C([0,T];\mathbb R^n)$ with the measure $\mathbb M=dx\otimes\mathbb P$, $b$ a Brownian motion under $\mathbb P$, put $X_s=x+b_s$ and $m_s=u_{T-s}(X_s)$ for $s<T$, $m_T=f(X_T)$. For every fixed $x$ this is the martingale $\mathbb E[f(x+b_T)|\mathcal F_s]$; it is continuous on $[0,T)$, and $m_s\to m_T$ a.s. as $s\to T$ by the martingale convergence theorem. Let $m^*=\max_{s\le T}m_s$.

*Step 1: $\|m^*-m_T\|_{L^p(\mathbb M)}\ge\frac1p\bigl(\|f\|_p-\|P_Tf\|_p^p\,\|f\|_p^{1-p}\bigr)$.* Fix $x$; $m_0=P_Tf(x)$ is a number. For $\alpha>m_0$ stop the martingale when it reaches $\alpha$. By continuity $\mathbb E[m_T;m^*\ge\alpha]=\alpha\,\mathbb P(m^*\ge\alpha)$. Multiply by $(p-1)\alpha^{p-2}$ and integrate over $\alpha\in(m_0,\infty)$:
$$\mathbb E\bigl[m_T\bigl((m^*)^{p-1}-m_0^{p-1}\bigr)\bigr]=\tfrac{p-1}p\,\mathbb E\bigl[(m^*)^p-m_0^p\bigr].$$
Everything is finite by Doob's inequality. As $\mathbb Em_T=m_0$, this says $\mathbb E[(m^*)^{p-1}(m^*-m_T)]=\frac1p\mathbb E(m^*)^p-\frac1pm_0^p$. Integrate over $x$ and use Hölder's inequality on the left side: $\|m^*-m_T\|\ge\frac1p\|m^*\|-\frac1p\|P_Tf\|_p^p\|m^*\|^{1-p}$. Finally $\|m^*\|\ge\|m_T\|=\|f\|_p$.

*Step 2: time reversal.* Under $\mathbb M$ the point $X_T$ has the Lebesgue measure as its law and is independent of $\beta_t=X_{T-t}-X_T$, $0\le t\le T$, which is again a Brownian motion. So, with $x$ now standing for $X_T$,
$$m^*-m_T=\sup_{0<t\le T}\bigl(u_t(x+\beta_t)-f(x)\bigr)_+ .$$
Let $t_k=4^k$ and $t_{k-1}<t\le t_k$, $k\le k_0$. By (1.2) with $r=2^k$
$$u_t(x+\beta_t)-f(x)\le h(x)+U_k+V_k+Z_k,$$
$$U_k=\sup_{t_{k-1}<t\le t_k}|u_t(x+\beta_t)-u_{t_k}(x+\beta_{t_k})|,\quad V_k=|u_{t_k}(x+\beta_{t_k})-u_{t_k}(x)|,\quad Z_k=|P_{4^k}f(x)-A_{2^k}f(x)| .$$
Since $\sup_k|\cdot|\le(\sum_k|\cdot|^p)^{1/p}$,
$$\|m^*-m_T\|_{L^p(\mathbb M)}\le\|h\|_p+\Bigl(\sum_k\|U_k\|_p^p\Bigr)^{1/p}+\Bigl(\sum_k\|V_k\|_p^p\Bigr)^{1/p}+\Bigl(\sum_k\|Z_k\|_p^p\Bigr)^{1/p}. \tag{4.1}$$

*Step 3: $U_k$ and $V_k$.* $V_k$: by (2.1) for $g$, $\|V_k\|_p\le\gamma_p\sqrt{t_k}\|\nabla u_{t_k}\|_p=\gamma_pa(t_k)$. $U_k$: this is the supremum of $|m_s-m_{T-t_k}|$ over $T-t_k\le s<T-t_{k-1}$. By Doob's inequality $\|U_k\|_p\le p'\|m_{T-t_{k-1}}-m_{T-t_k}\|_p$. With $v=u_{t_{k-1}}$ and $\sigma=t_k-t_{k-1}=3t_{k-1}$ the increment has the law of $v(z+\sqrt\sigma g)-P_\sigma v(z)$, $z$ distributed as Lebesgue measure and independent of $g$. Its norm is at most $2(\mathbb E\|\tau_{\sqrt\sigma g}v-v\|_p^p)^{1/p}\le2\gamma_p\sqrt\sigma\|\nabla v\|_p=2\sqrt3\,\gamma_pa(t_{k-1})$. By (2.4) both sums in (4.1) are at most $C_p\mathcal B$.

*Step 4: $Z_k$.* Let $\rho=2^k$. In $L^p$ we have $P_{\rho^2}f-f=\frac12\int_0^{\rho^2}\Delta P_sf\,ds$. Apply $A_\rho$ and put $s=2\sigma$; since $\Delta P_{2\sigma}f=\operatorname{div}P_\sigma(\nabla u_\sigma)$,
$$P_{\rho^2}f-A_\rho f=(1-A_\rho)P_{\rho^2}f+\int_0^{\rho^2/2}T_{\rho,\sigma}\bigl(\sqrt\sigma\,\nabla u_\sigma\bigr)\frac{d\sigma}\sigma,\qquad T_{\rho,\sigma}=\sqrt\sigma\,A_\rho\operatorname{div}P_\sigma . \tag{4.2}$$
The first term: $\|(1-A_\rho)P_{\rho^2}f\|_p\le(\mathbb E\|\tau_{\rho w}u_{\rho^2}-u_{\rho^2}\|_p^p)^{1/p}\le\kappa_p\,a(\rho^2)$.
The operator $T_{\rho,\sigma}$ maps functions with values in $\mathbb C^n$ to scalar functions. By (T2) its norm on $L^{2p}$ is at most $\gamma_{2p}$. On $L^2$ it is the multiplier $i\sqrt\sigma\,\langle\cdot,\xi\rangle\,\mathbb Ee^{i\rho\langle\xi,w\rangle}e^{-\sigma|\xi|^2/2}$, so by (T5) its norm is at most $C_0\sqrt\sigma/\rho$. By the Riesz–Thorin theorem (for $L^q(\mathbb R^n;\mathbb C^n)$) its norm on $L^p$ is at most $C_p(\sqrt\sigma/\rho)^\theta$ with $\theta=\frac1{p-1}$, since $\frac1p=\frac{1-\theta}{2p}+\frac\theta2$. Hence
$$\|Z_k\|_p\le\kappa_p\,a(4^k)+C_p\int_0^{4^k}\Bigl(\frac\sigma{4^k}\Bigr)^{\theta/2}a(\sigma)\frac{d\sigma}\sigma .$$
By Hölder's inequality the $p$-th power of the integral is at most $C_p\int_0^{4^k}(\sigma4^{-k})^{\theta/2}a(\sigma)^p\frac{d\sigma}\sigma$, and $\sum_{k:4^k\ge\sigma}(\sigma4^{-k})^{\theta/2}\le C_p$. So $\sum_k\|Z_k\|_p^p\le C_p\mathcal B^p$.

*Conclusion.* By Step 1 and (4.1) $\frac1p(\|f\|_p-\|P_Tf\|_p^p\|f\|_p^{1-p})\le\|h\|_p+C_p\mathcal B$ with $C_p$ independent of $T$. Let $T\to\infty$; $\|P_Tf\|_p\to0$ for $f\in L^p$, $1<p<\infty$. ∎

## 5. Proofs of the theorems

**Theorem 2** (for $3\le p<\infty$). Let $C_p$ be the constant of Proposition B. If $C_p\mathcal B\le\frac12\|f\|_p$, then $\|h\|_p\ge\frac1{2C_p}\|f\|_p\ge\frac{\lambda^2}{2C_p}\|f\|_p$. Otherwise $\mathcal B>\frac1{2C_p}\|f\|_p$, and Proposition A gives $\lambda^2(2C_p)^{-p}\|f\|_p^p\le C_p'\|h\|_p\|f\|_p^{p-1}$. In both cases $\|M_\lambda f-f\|_p\ge c_p\lambda^2\|f\|_p$. ∎

**Theorem 1.** Let first $p\ge3$. For $\alpha,\beta\ge0$ we have $(\alpha+\beta)^p\ge\alpha^p+\beta^p$. So $\|M_\lambda f\|_p^p\ge\|f\|_p^p+\|M_\lambda f-f\|_p^p\ge(1+c_p^p\lambda^{2p})\|f\|_p^p$. Let now $1<p<3$ (or only $0<p<3$) and $q=f^{p/3}\in L^3$. As $s\mapsto s^{p/3}$ is concave, Jensen's inequality on every body gives $M_\lambda q\le(M_\lambda f)^{p/3}$. Hence $\|M_\lambda f\|_p^p\ge\|M_\lambda q\|_3^3\ge(1+c_3^3\lambda^6)\|q\|_3^3=(1+c_3^3\lambda^6)\|f\|_p^p$. So the gain is $c\lambda^{2\max(p,3)}\ge c\lambda^{2\max(p,4)}$. ∎

## 6. Remarks

1. **Range of $p$ in Theorem 2.** $p\ge3$ is enough; it is used only in the bound $\int_0^\infty W_t\frac{dt}t\le(D^*)^{p-3}G^2$. For $0<p<3$ the same power trick gives $\|M_\lambda f-f\|_p\ge c\,\lambda^{6/p}\|f\|_p$: with $q=f^{p/3}$ we have $M_\lambda q-q\le(M_\lambda f)^{p/3}-f^{p/3}\le(M_\lambda f-f)^{p/3}$.
2. **The power $\lambda^2$ in Theorem 2 is best possible, for every $p>1$,** for constants that do not depend on the dimension. (For $n=1,2$ there is a gain even at $\lambda=0$.) Let $K$ be the Euclidean unit ball of $\mathbb R^n$, $n>\frac{2p}{p-1}$, so that $\frac np<n-2$. For $0<\alpha<n-2$ let $\psi_\alpha(x)=|x|^{-\alpha}$. By homogeneity $M_\lambda\psi_\alpha=(1+\mu_\alpha(\lambda))\psi_\alpha$. *Claim:* $\mu_\alpha(\lambda)\le C\lambda^2$ for $\lambda\le\lambda_0$, with $C,\lambda_0$ uniform for $\alpha$ in compact subsets of $(0,n-2)$. Let $|e|=1$, $|a-e|\le\lambda r$. If $r\le\frac14$, then $\Delta\psi_\alpha=-\alpha(n-2-\alpha)|x|^{-\alpha-2}\le-c_1<0$ on $B(a,r)$, so $\psi_\alpha+\frac{c_1}{2n}|x-a|^2$ is superharmonic there, and the mean of $\psi_\alpha$ over $B(a,r)$ is at most $\psi_\alpha(a)-\frac{c_1r^2}{2(n+2)}\le1+C_2\lambda r-c_2r^2\le1+C\lambda^2$. In particular the means over the balls $B(e,r)$ are at most $1-c_3$ for $r\ge\frac14$, since they do not increase with $r$. If $r\ge\frac14$, then $B(a,r)\subset B(e,(1+\lambda)r)$, and the mean over $B(a,r)$ is at most $(1+\lambda)^n(1-c_3)\le1$ for $\lambda\le\lambda_0$. This proves the claim. For small $\varepsilon>0$ let $f_\varepsilon=\min(\psi_{n/p-\varepsilon},\psi_{n/p+\varepsilon})\in L^p$. Then $M_\lambda f_\varepsilon\le(1+C\lambda^2)f_\varepsilon$ pointwise, so $\|M_\lambda f_\varepsilon-f_\varepsilon\|_p\le C\lambda^2\|f_\varepsilon\|_p$. In Theorem 1 the power of $\lambda$ can therefore not be smaller than $2$.
3. **What is used about $K$:** symmetry, (T4) and (T5), and $B\subset K$ in isotropic position. Only centres $a=x+y$ with $|y|\le\lambda r$ in the *Euclidean* norm of the isotropic position are used. No covering argument and no maximal theorem for the dilates of $K$ occurs; the averages $A_r$ are compared with the heat semigroup at the scales $r=2^k$ only, with a sum in $\ell^p$.
4. Proposition B holds for the centred operator ($\lambda=0$) as well. If $M_0f=f$, which is possible for $n\ge3$, it says $\|f\|_p\le C_p\mathcal B$: a fixed point must oscillate at the scale of its size.
5. *Dependence of the constants.* $c_p$ depends on $\kappa_p$ (Borell), on Stein's constants for the exponents $p$ and $\frac p2$, on the Burkholder–Davis–Gundy and Doob constants for $p$, and on $\gamma_p,\gamma_{2p}$.
6. *Not settled here:* the best power of $\lambda$ in Theorem 1. By the example in 2 it is at least $2$; the proof gives $2\max(p,3)$. The loss comes from the use of $(\alpha+\beta)^p\ge\alpha^p+\beta^p$.

## 7. Steps that a reader should attack first
1. (T3) and $I_3$: the supremum over a Euclidean ball of radius $\sqrt t$, not over $\sqrt tK$.
2. $I_1$: only first derivatives fall on each factor, so Borell's lemma is needed for linear maps only. (A Taylor expansion of order two would lead to $\mathbb E|\langle D^2u\,w,w\rangle|^p$, which is not bounded by the Hilbert–Schmidt norm.)
3. Step 4 of Proposition B: the interpolation for $T_{\rho,\sigma}$, and that a sum in $\ell^p$ over the scales is enough.
4. Step 1 of Proposition B: continuity of the martingale is essential.

## 8. Numerical checks (evidence only, `code_blind_A3/check_A3.py`, output in `check_A3_output.txt`)
- (T5): the supremum of $|\eta||\mathbb Ee^{i\langle\eta,w\rangle}|$ is at most $0.71$ for isotropic cubes, balls and cross-polytopes (coordinate direction) in dimensions $1$ to $100$.
- Section 6.2: for the ball in $\mathbb R^n$ the quotient $\mu_\alpha(\lambda)/\lambda^2$ converges to $\frac{\alpha(n+2)}{2(n-2-\alpha)}$, the value that the expansion of second order predicts: at $\lambda=0.02$ it is $2.496$, $2.499$, $4.232$ for $(n,\alpha)=(5,\frac54),(8,2),(20,5)$; predicted $2.5$, $2.5$, $4.231$.
- Theorem 2 and Propositions A, B for the interval ($p=3,4$; $\lambda=1,0.3,0.1$) and the square ($p=4$, $\lambda=0.3$), for smooth functions, indicator functions, powers, lacunary sums and products $\prod_j(1+\varepsilon\cos(2^jx+\theta_j))$ with $5$ or $10$ scales: $\|h\|_p/(\lambda^2\|f\|_p)\ge0.31$, $\lambda^2\mathcal B^p/(\|h\|_p\|f\|_p^{p-1})\le0.25$, $\|f\|_p/(\|h\|_p+\mathcal B)\le2.3$.

## 9. Literature (searched 22 December 2026, 04:52–04:55 PT: 12 arXiv queries; arXiv:1602.05895 and 2210.00526 were read in the parts cited, of the others the abstract or the statements)
- *Source of the question.* P. Ivanisvili, B. Jaye, F. Nazarov, *Lower bounds for uncentered maximal functions in any dimension*, arXiv:1602.05895 (IMRN 2017). Their Theorem 1 is $\|M_\lambda f\|_p\ge A(n,p,\lambda)\|f\|_p$ with $A>1$ for $\lambda\in(0,1]$, with the same definition of $M_\lambda$. They write that their $A-1$ "decays exponentially with the dimension $n$", because of the Besicovitch covering lemma, that they "do not know what the true dependence should be", and that the dependence on $\lambda$ is "essentially qualitative". Theorem 1 here answers the first point: no decay in $n$ is necessary.
- *Centred operator:* P. Ivanisvili, S. Zbarsky, arXiv:1807.04399, and F. J. Pérez Lázaro, arXiv:1908.08425 ($n=1$); S. Zbarsky, arXiv:1908.08487 ($n=1,2$, and fixed points for $n\ge3$).
- *Uncentred operator with an explicit constant:* W. Pan, X. Dong, arXiv:2210.00526, Corollary 1.2: $\|M_1f\|_p\ge\bigl(1+\frac1{(p-1)H^*}\bigr)^{1/p}\|f\|_p$ for every norm on $\mathbb R^n$ (also for other measures), where $H^*$ is the strict Hadwiger number of the norm, that is, its Besicovitch constant. For the maximum norm it is at least $2^n$ (the vertices of the cube have pairwise distance $2>1$), so this bound is not independent of the dimension.
- *Upper bounds independent of the dimension* (Stein, Bourgain, Carbery, Müller, and later work; recently V. Ciccone, B. Wróbel, arXiv:2607.06041, on the limits of the norms) do not give lower bounds of this kind.
- *Verdict:* I found neither Theorem 1 nor Theorem 2, and no lower bound with a constant that does not depend on the dimension. The ingredients are standard: Stein's maximal and square function theorems, Borell's lemma, the decay $|\xi|^{-1}$ of the Fourier transform of an isotropic body (Bourgain), and the identity of Step 1 of Proposition B, which is Doob's inequality in its sharp form for continuous martingales.
