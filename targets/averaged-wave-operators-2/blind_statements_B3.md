Curated by Paata Ivanisvili

# N013, supplement: statement for a blind reconstruction (self-contained)

**Notation.** $\mathbb T$ is the unit circle. For a finite Borel measure $\mu$ on $\mathbb T$ let $U$ be the multiplication by $z$ on $L^2(\mu)$. For a bounded operator $X$ on $L^2(\mu)$ and $N\ge1$ let
$$W_N^-(X)=\frac1N\sum_{n=1}^NU^nXU^{-n},\qquad W_N^+(X)=\frac1N\sum_{n=1}^NU^{-n}XU^n .$$
Weak convergence of operators is convergence in the weak operator topology.

**Known (may be quoted).** (Bessonov) If $\mu$ is singular with respect to Lebesgue measure and $\operatorname{rank}(XU-UX)\le2$, then $W_N^-(X)-W_N^+(X)\to0$ weakly. (Renewal theorem) If $\xi_1,\xi_2,\dots$ are independent, identically distributed, positive, with finite mean and a non-arithmetic distribution, $S_q=\xi_1+\dots+\xi_q$, and $\Phi$ is directly Riemann integrable on $\mathbb R$, then $\sum_{q\ge0}\mathbb E\Phi(y-S_q)\to\frac1{\mathbb E\xi_1}\int\Phi$ as $y\to\infty$.

**Statement B₃.** There is a singular probability measure $\mu$ on $\mathbb T$ without atoms such that for every integer $r\ge3$ there is a bounded operator $X$ on $L^2(\mu)$ with $\operatorname{rank}(XU-UX)=r$, $W_N^-(X)\to I$ weakly and $W_N^+(X)\to0$ weakly as $N\to\infty$.

**Statement S (a tool).** Let $\Omega=\{0,1\}^{\mathbb N}$ with the uniform product probability $P$, let $\ell(\omega,\omega')$ be the first place where $\omega\ne\omega'$ differ, $\mathbb E_m$ the conditional expectation with respect to the first $m$ digits ($\mathbb E_0$ the mean) and $(F)_m=\mathbb E_mF-\mathbb E_{m-1}F$, $m\ge1$. Let $0<\delta\le\frac12$, $A\ge1$, and let $\mathcal K$ be a real symmetric function on $\{\omega\ne\omega'\}$ with $|\mathcal K(\omega,\omega')|\le A2^\ell$ and $|\mathcal K(\omega,\omega')-\mathcal K(\bar\omega,\omega')|\le A2^\ell\delta^{m-\ell}$ whenever $\ell=\ell(\omega,\omega')\le m$ and $\bar\omega$ has the same first $m$ digits as $\omega$. Let $X_n$ be the integral operator with the kernel $\mathcal K\mathbf 1_{\{\ell(\omega,\omega')\le n\}}$ and $s_n=X_n\mathbf 1$. If for all $n\ge1$ $\mathbb E_0s_n=0$, $(s_n)_m=0$ for $1\le m<n$, and $|(s_n)_n|\le A$, then $\|X_n\|\le CA$ with an absolute constant $C$, and $X_n$ converges weakly.
