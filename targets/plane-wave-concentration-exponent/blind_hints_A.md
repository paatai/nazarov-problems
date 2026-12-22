Curated by Paata Ivanisvili

# Level 2: statements of intermediate results, without proofs. Target plane-wave-concentration-exponent, constructor_A.md

Read `blind_statements_A.md` first. Use this file only after an attempt without it.

*Notation.* $P$ is the law of $F$, $H(Q|P)$ the relative entropy. $\mathcal H$ is the Cameron–Martin space of $F$ (reproducing kernel $J_0(|x-y|)$). For $x\in\mathbb R^2$ the modes $a_k(x)$ are defined by $u(x+re^{i\theta})=\sum_{k\in\mathbb Z}a_k(x)J_k(r)e^{ik\theta}$; $\Pi_x:\mathcal H\to\mathbb R^d$, $d=2K+1$, is the map to the real coordinates of $(a_k(x))_{|k|\le K}$, normalized by $\Pi_x\Pi_x^*=I_d$. $\operatorname{avg}_x$ is the average over $x\in D(R)$.

**H1 (reduction).** There are absolute $C,\eta_0$ such that for $\eta\le\eta_0$, $R\ge R_1(\eta)$ and all $Q\ll P$ with a bounded density and $H(Q|P)\le\eta R$: $|\mathbb E_QN(R)-\mathbb E_PN(R)|\le C\eta\log^{5/2}(1/\eta)R^2$.

**H2 (averaging).** $\operatorname{avg}_x|a_k(x)|^2\le\frac CR\|u\|_{\mathcal H}^2$ for all $u\in\mathcal H$ and $k\in\mathbb Z$; hence $\operatorname{avg}_x\Pi_x^*\Pi_x\le\frac{Cd}RI$, and $\operatorname{avg}_x\mathbb E_Q|a_k(x)|^2\le C$ if $H(Q|P)\le R$.

**H3 (second-order entropy inequality).** Let $F_*:\mathbb R^d\to\mathbb R$ be bounded by $M$, even, and invariant under $a_k\mapsto e^{ik\alpha}a_k$; let $\bar F=F_**\gamma^{(s_0)}$ (smoothing with a Gaussian of covariance $s_0I$, $s_0\le\frac12$), $\varpi=\int\bar F(z)(|z|^2-d)d\gamma_d(z)$, $\ell_0=\log\frac2{s_0}$ and $\tau_3=\operatorname{avg}_x\operatorname{avg}_y\|\Pi_x\Pi_y^*\|^3$. If $H(Q|P)\le\eta R$, then
$$\big|\mathbb E_Q\operatorname{avg}_x\bar F(\Pi_xF)-\mathbb E_P\operatorname{avg}_x\bar F(\Pi_xF)\big|\le C\Big(\sqrt\eta|\varpi|+\frac{\sqrt\eta K^3M}R+M\sqrt{\eta R\tau_3\ell_0}+Md\,\eta\sqrt{\ell_0}\Big),$$
and $R\tau_3\le CK^3R^{-1/2}$ for $K^2\le R$.

**H4 (counting).** With $L_1\sim\frac1\eta$, $\mathbb E_Q\big|N(R)-\sum_{L\le L_1}\int_{D(R)}\psi_x^L(F)dx\big|\le C\eta R^2$, where $\psi_x^L$ is a bounded local functional of $F$ near $x$ that counts the components of diameter about $L$.

**H5 (Theorem 2).** Let $W\sim\varepsilon R$, $A\sim\log\frac1\varepsilon$, $\vartheta_0=\frac W{AR}$. There is a Gaussian field $B$, independent of $F$, with realizations in a finite-dimensional subspace of $\mathcal H$, such that the law $P'$ of $F+B$ satisfies $H(P'|P)\le CW$, and as $R\to\infty$ (with $\varepsilon$ fixed): (i) $\mathbb E\|B\|^2_{C^2(B(x,r))}\to0$ uniformly for $|x_2|\ge(1+\frac4A)W$, $|x|\le R$; (ii) for $|x_2|\le(1-\frac4A)W$, $|x|\le R$, the second moments at $x$ of $B$ and of its derivatives up to order $2$ are, up to $o(1)$, those of a large multiple of the part of the random plane wave with directions within $\vartheta_0$ of $\pm e_1$.
