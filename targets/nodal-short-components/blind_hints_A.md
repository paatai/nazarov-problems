Curated by Paata Ivanisvili

# Level 2: statements of intermediate results, without proofs. Target nodal-short-components, constructor_A.md

Read `blind_statements_A.md` first. Use this file only after an attempt without it.

*Notation.* For a solution $u$ of $\Delta u=-u$ on $\mathbb R^2$ and a point $p$, the modes $a_k$ of $u$ at $p$ are defined by $u(p+re^{i\theta})=\sum_{k\in\mathbb Z}a_kJ_k(r)e^{ik\theta}$, $a_{-k}=(-1)^k\overline{a_k}$. For the random plane wave $a_0$ is standard Gaussian and $a_k$, $k\ge1$, are independent complex Gaussian with $\mathbb E|a_k|^2=1$. $w_k=\cos(\varphi+\frac{k\pi}2)$, $\varphi$ uniform.

**H1 (reduction).** (b) and (c) hold for $N_\eta$ as soon as $b_\eta\ne0$; the proof of the diameter version carries over, with a continuous cut-off of the length in place of a sharp cut-off of the diameter.

**H2 (short components).** For small $\eta$ a component $\gamma$ of $\{u=0\}$ of length at most $2\pi j+\eta$ encloses a nodal domain $D$ of area at least $\pi j^2$, and $D$ lies between two concentric discs of radii $j\pm C\sqrt\eta$.

**H3 (critical points).** For small $\eta$
$$\nu_\eta(T)=\mathbb E_\varphi e^{-T^2w_1^2}\,\mathbb E\Big[\tfrac1{4\pi}\big(A_0^2-|A_2|^2\big)\chi_\eta(|\gamma_0|)\Big],$$
where $A_k=a_k+Tw_k$ ($k=0$, $k\ge2$), and $\gamma_0$ is the component of length less than $2\pi j+\eta$ that encloses $0$, if there is one, of the zero set of the solution with the modes $A_k$ at $0$ and $A_{\pm1}=0$. (If there is none, $\chi_\eta(|\gamma_0|)=0$.)

**H4 (fourth order).** With $\mathfrak D=\frac1{4\pi}(a_0^2-|a_2|^2)\chi_\eta(|\gamma_0|)$ (at $T=0$), $X_m=w_0a_0+\sum_{2\le k\le m}2w_k\operatorname{Re}a_k$ and $Y_m=\frac12w_0^2+\sum_{1\le k\le m}w_k^2$: $\nu_\eta(0)=\mathbb E\mathfrak D$ and $b_\eta=\frac19\lim_{m\to\infty}\mathbb E_\varphi\mathbb E[\mathfrak D\,(X_m^4-12X_m^2Y_m+12Y_m^2)]$.

**H5 (length as a quadratic form).** Under the event $\gamma_0$ exists, up to events of negligible probability, $|\gamma_0|=2\pi j+\sum_{k\ge2}\mu_k|a_k/a_0|^2+O(\eta^{1.3})$ with
$$\mu_k=\frac{2\pi}j\Big(k^2+1+2j\frac{J_k'(j)}{J_k(j)}\Big)\Big(\frac{J_k(j)}{J_1(j)}\Big)^2>0 .$$

**H6 (exact identity).** Under the law of $(a_0,(a_k)_{2\le k\le m})$ with density proportional to $(a_0^2-|a_2|^2)\mathbf 1\{\sum_{2\le k\le m}\mu_k|a_k|^2\le ta_0^2\}$ with respect to the Gaussian law, with $R_k=|a_k|^2$, $D_e=\sum_{k\text{ even}}(1-R_k)$ and $D_o=\sum_{k\ge3\text{ odd}}(1-R_k)$ (both over $2\le k\le m$),
$$\tfrac13\,\mathbb E_\varphi\big\langle X_m^4-12X_m^2Y_m+12Y_m^2\big\rangle=\Big\langle-a_0^2D_e+D_e^2+D_o^2+D_o+\sum_{2\le k\le m}\big(\tfrac12-\tfrac34R_k^2\big)+\tfrac12\Big\rangle .$$

**H7 (sign).** If $K$ is the largest $k$ with $\mu_k\ge k^{12}\eta$, the expression in H6 with $t\in[\frac\eta2,\eta]$ and $m=K^3$ is at most $-\frac12K^2+CK$, and $K\sim\frac{\log(1/\eta)}{2\log\log(1/\eta)}$ as $\eta\downarrow0$.
