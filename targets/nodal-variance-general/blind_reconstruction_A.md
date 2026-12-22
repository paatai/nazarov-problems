Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): variance of the number of nodal components of Gaussian ensembles

Started 2026-12-22, 04:03 PT. Input: `blind_statements_A.md` (md5 b1dde57b9ccfb38f8c81db445f549156) and nothing else of the target folder. WORK IN PROGRESS.

## Verdict table, version 2 (Group I)

| claim | verdict | where |
|---|---|---|
| Theorem 1 (v2), $\operatorname{Var}N\le CB_LL^m$ | VALID, proved | §V1 |
| Theorem 2 (v2) | VALID, proved from Theorem 3 | §V2 |
| Theorem 3 (v2), no saddle at level 0 joins two unbounded components | in progress | §V3 |
| Corollaries 4, 5, 6 | in progress | §V4 |

## Verdict table, version 1 (saved 04:35 PT, not continued)

| claim | verdict | where |
|---|---|---|
| Theorem 1 | VALID, proved | §§0, 1 |
| Theorem 2 | VALID, proved (positivity of the Schwartz case from the permitted black box) | §2 |
| the other claims | not examined in version 1 | |

## 0. Conventions and tools

$C,c>0$ depend only on $X,A,a$ (and $m$), $L\ge L_0$. All geometry is in the scale $1/L$: $d_L$, $V_L$; on balls of radius $\le1$ in the coordinates $E_p$ the metric $L^2g$ is $C^k$-close to the Euclidean one. $\mathcal H_L$ is the Cameron–Martin (reproducing kernel) space of $f_L$, a space of sections with kernel $K_L$. For a section $g\in C^2$ write $U_p(g)=(g,\nabla g)(p)\in\mathbb R^{m+1}$ in the frame at $p$ and the scale $1/L$; $\delta(U_p(g))$ stands for the density at $0$.

**(T1) Paths.** $(\mathrm S1)_3$ implies that $f_L$ has paths in $C^{2,\alpha}$, $\alpha<1$ (Kolmogorov), and $\mathbb E|\nabla F(w)-\nabla F(v)-D^2F(v)(w-v)|^2\le C|w-v|^4$.

**(T2) Consequence of $(\mathrm S2)$.** For unit $e$: $\operatorname{Cov}(D^2F_{L,p}(0)e\,|\,U_L(p))\ge a^2I_m$, because $\operatorname{Var}(\langle D^2F\,e,w\rangle|U)\ge a^2$ for every unit $w$. By continuity the same holds with $a^2/2$ at all points of $B(0,r_0)$, $r_0=r_0(A,a,m)$.

**(T3) Second moments.** *$\mathbb EN(f_L)^2<\infty$; more generally $\mathbb E N(v+\lambda f_L)^2<\infty$ for $\lambda>0$ and a.e. $v=\mu g$, $g$ an independent copy.* Cover $X$ by finitely many balls $B$ of radius $r_0$. In a ball every component of $\{F=0\}\cap\bar B$ separates $\bar B$, so their number is at most the number of components of $\bar B\setminus\{F=0\}$, and each of these contains a critical point of $F$ in $B$ or of $F|_{\partial B}$. So $N\le\sum_B(\#\mathrm{crit}(F;B)+\#\mathrm{crit}(F|_{\partial B}))$. By Kac–Rice $\mathbb E[n(n-1)]$ for $n=\#\mathrm{crit}(F;B)$ is $\iint\mathbb E[|\det D^2F(v)\det D^2F(w)|\,|\,\nabla F(v)=\nabla F(w)=0]\,\varrho(0,0)$. With $\varrho=|v-w|$, $e=(w-v)/\varrho$: by (T1), (T2) the density is $\le C\varrho^{-m}$, and $|D^2F(v)e|,|D^2F(w)e|\le\varrho R$ under the condition, $R$ with bounded moments, so the expectation is $\le C\varrho^2$. $\int\varrho^{2-m}dw<\infty$. The same for $\partial B$ (dimension $m-1$; the Hessian of $F|_{\partial B}$ is the tangential part of $D^2F$ plus $O(1)\nabla F$, so (T2) applies). For $v+\lambda f$ use Fubini: $\mu g+\lambda f$ has the law of $\sqrt{\mu^2+\lambda^2}f$.

**(T4) One crossing.** *Let $g_\eta=g_0+\eta h$, $0\le\eta\le1$, be $C^2$ sections such that all zeros $(p,\eta)$ of $(p,\eta)\mapsto U_p(g_\eta)$ are non-degenerate and none has $\eta\in\{0,1\}$. Then $|N(g_1)-N(g_0)|\le\#\{(p,\eta)\}$.* Between the finitely many critical times $N(g_\eta)$ is constant (isotopy). At a zero the Jacobian is $\pm h(p)\det D^2g_\eta(p)\ne0$, so $p$ is a Morse critical point and $h(p)\neq0$. Passing the critical time replaces in small balls about the singular zeros $p_1,\dots,p_k$ one level set piece $P_i^-$ by another $P_i^+$. Change the balls one after another. If the index of $p_i$ is $0$ or $m$, one piece is empty, the other is a sphere, and the number of components changes by $1$. Otherwise $P_i^\pm$ are non-empty with at most two components each ($\{Q=\pm\epsilon\}$ for a quadratic form of index $1\le k\le m-1$); if $c$ is the number of components after joining everything inside the ball, both numbers of components are in $\{c,c+1\}$. So each ball changes the number by at most $1$. $\square$

**(T5) Crossing bound.** Let $g$ be a fixed $C^2$ section, $0<t<1$, $\lambda=\sqrt{1-t}$, and
$$\bar\varrho_g(p)=\mathbb E\big[|\det D^2(\sqrt t\,g+\lambda f)(p)|\,\delta(U_p(\sqrt t\,g+\lambda f))\big],\qquad N_t(g)=\mathbb EN(\sqrt t\,g+\lambda f).$$
If $\mathbb EN(\sqrt tg+\lambda f)^2<\infty$, then $N_t$ is differentiable at $g$ in every direction $h\in\mathcal H_L$ and
$$|D_hN_t(g)|\le\sqrt t\int_X|h(p)|\bar\varrho_g(p)\,dV_L(p).\tag{0.1}$$
*Proof.* Differentiability and linearity in $h$: Cameron–Martin formula and $N(\sqrt tg+\lambda f)\in L^2$. For $h\in\mathcal H_L\subset C^2$ the field $(p,\eta)\mapsto U_p(\sqrt tg+\lambda f+\eta\sqrt th)$ is $C^1$ with bounded densities ($\lambda^2\operatorname{Cov}U\ge\lambda^2a^2$), so by Bulinskaya's lemma its zeros are a.s. non-degenerate and (T4) applies; by the Kac–Rice formula the expected number of zeros with $\eta\in[0,\eta_1]$ is $\int_0^{\eta_1}\int\sqrt t|h(p)|\mathbb E[|\det D^2g_\eta(p)|\delta(U_p(g_\eta))]dV_L(p)d\eta$, and the integrand is continuous in $\eta$. Divide by $\eta_1\to0$. $\square$

**(T6) Semigroup identity.** *With $f,g$ independent copies,*
$$\operatorname{Var}N(f_L)\le\int_0^1\iint|K_L(p,q)|\,\bar w_t(p,q)\,dV_L(p)dV_L(q)\,dt,\qquad\bar w_t(p,q)=\mathbb E_g[\bar\varrho_g(p)\bar\varrho_g(q)].\tag{0.2}$$
*Proof.* $N=\sum_q\Pi_qN$ (chaos expansion), $N_t=\sum_qt^{q/2}\Pi_qN$, $\mathbb E\|DN_t\|_{\mathcal H}^2=\sum_qqt^q\|\Pi_qN\|^2$; so $\operatorname{Var}N=\int_0^1t^{-1}\mathbb E\|DN_t(g)\|^2_{\mathcal H}dt$. By (0.1) the functional $h\mapsto D_hN_t(g)$ on $\mathcal H_L$ extends to $L^1(\bar\varrho_gdV_L)$ with norm $\le\sqrt t$ (Hahn–Banach), so it is $h\mapsto\sqrt t\int h\,w\bar\varrho_gdV_L$ with $|w|\le1$, and its squared norm in $\mathcal H_L$ is $t\iint K_Lww\bar\varrho_g\bar\varrho_g\le t\iint|K_L|\bar\varrho_g(p)\bar\varrho_g(q)$. $\square$

$\bar w_t(p,q)=\mathbb E[|\det D^2f_1(p)||\det D^2f_2(q)|\delta(U_p(f_1))\delta(U_q(f_2))]$ for $f_i=\sqrt tg+\sqrt{1-t}h_i$ ($g,h_1,h_2$ independent copies): two copies of $f_L$ with cross-covariance $tK_L$.

## 1. Theorem 1 — VALID

**1.1 Weakly correlated pairs.** If $|J_L(p,q)|\le a^2/2$, then $\operatorname{Cov}(U_p(f_1),U_q(f_2))\ge\frac{a^2}2I$ for all $t\in[0,1]$, so the density at $0$ is $\le C$; conditional variances of second derivatives are at most the unconditional ones. So $\bar w_t(p,q)\le C$.

**1.2 One cell.** *Let $B$ be a ball of $d_L$-radius $r\le r_1(A,a,m)$. Then $W_{BB}(t):=\iint_{B\times B}\bar w_t\le C(1-t)^{-1/2}$.*
*Proof.* For $t\le\frac12$ the covariance of $(U_p(f_1),U_q(f_2))$ is $\ge(1-t)a^2$, and $\bar w_t\le C$. Let $t\ge\frac12$, $\tau=\sqrt{1-t^2}$; write $f_2=tf_1+\tau h$, $h$ an independent copy. In coordinates let $x=w-v$, $\varrho=|x|\le2r$, $e=x/\varrho$.
*Density.* Given $U_v(f_1)=0$, for unit $e'$ $\operatorname{Var}\langle\nabla f_1(w),e'\rangle\ge c\varrho^2$ by (T1), (T2) and $r$ small; adding $\tau\nabla h(w)$: the density of $\nabla f_2(w)$ is $\le C(\varrho+\tau)^{-m}$. Given in addition $\nabla f_2(w)$, the conditional variance of $f_2(w)$ is at least the one given all of $f_1$ and $\nabla h(w)$, which is $\tau^2\operatorname{Var}(h(w)|\nabla h(w))\ge\tau^2a^2$. So the density of $(U_v(f_1),U_w(f_2))$ at $0$ is $\le C\tau^{-1}(\varrho+\tau)^{-m}$.
*Determinants.* Under the conditions $\nabla f_1(v)=0$, $\nabla f_1(w)=-\frac\tau t\nabla h(w)$, $\nabla f_2(w)=0$, $\nabla f_2(v)=\tau\nabla h(v)$. By Taylor's formula $|D^2f_1(v)e|,|D^2f_2(w)e|\le C\frac\tau\varrho R+\varrho R$ with $R$ having bounded conditional moments. As $|\det M|\le|Me|\|M\|^{m-1}$, the conditional expectation of the product of the determinants is $\le C\min(1,\frac\tau\varrho+\varrho)^2$.
Hence $W_{BB}\le\frac C\tau\int_{|x|\le2r}\frac{\min(1,\tau/\varrho+\varrho)^2}{(\varrho+\tau)^m}dx\le\frac C\tau\Big(1+\int_\tau^{2r}\big(\frac{\tau^2}{\varrho^2}+\varrho^2+2\tau\big)\frac{d\varrho}\varrho\Big)\le\frac C\tau$. $\square$

**1.3 Two cells.** For cells $B,B'$: $W_{BB'}(t)=\mathbb E_g\big[\int_B\bar\varrho_g\int_{B'}\bar\varrho_g\big]\le(W_{BB}W_{B'B'})^{1/2}\le C(1-t)^{-1/2}$.

**1.4 End.** Partition $X$ into cells $B_i$ of $d_L$-diameter $\le r$ and $V_L(B_i)\ge cr^m$. By $(\mathrm S1)_2$, $|J_L|$ (which does not depend on the frames) is Lipschitz in $d_L$. So for $r$ small, if $|J_L|>a^2/2$ somewhere in $B_i\times B_j$ ("strong pair"), then $|J_L|\ge a^2/4$ on $B_i\times B_j$; hence the number of strong pairs is $\le C\iint|J_L|^2dV_LdV_L$. By (0.2), $|K_L|\le A^2$, 1.1 and 1.3
$$\operatorname{Var}N(f_L)\le C\iint|K_L|dV_LdV_L+A^2\sum_{(i,j)\text{ strong}}\int_0^1\frac{C\,dt}{\sqrt{1-t}}\le C\iint(|K_L|+|J_L|^2)dV_LdV_L .$$
$|K_L|\le|J_L|\le C$ and Cauchy–Schwarz give $\iint(|K_L|+|J_L|^2)dVdV\le C'(\iint|J_L|^2dVdV)^{1/2}$. $\blacksquare$

## 2. Theorem 2 — VALID

**2.1 The jump is local on $\mathsf{Good}_R$.** Let $g_\eta$ be as in (T4), $p$ one of its singular zeros at a critical time, and let the local field $\hat g_p$ of $g$ at $p$ be in $\mathsf{Good}_R$, $R<\varrho_0L/2$. *Then switching the small ball $B_r$ about $p$ from the level set piece of $g-\epsilon$ to that of $g+\epsilon$ changes the number of components of the zero set by exactly $\mathsf j_R(\hat g_p)$, whatever the zero set is outside $B_R$.* Let $Z_\pm$ be the two hypersurfaces; they coincide outside $B_r$. Components not meeting $\bar B_r$ are the same. As $b^\pm_R\le1$, the number of components of $Z_\pm$ meeting $\bar B_r$ is $a^\pm_R+b^\pm_R$. If $b_R^-=1$, a component of $Z_-\cap\bar B_R$ joins $\bar B_r$ to $\partial B_R$; the part of it outside $B_r$ contains a connected piece joining $\partial B_r$ to $\partial B_R$, which also belongs to $Z_+$; so $b_R^+=1$. By symmetry $b_R^+=b_R^-$ and the change is $a_R^+-a_R^-$. $\square$
For a covering $\pi$ with $n_0$ sheets the ball $B_R(p)$ lifts to $n_0$ disjoint copies, so the change of the number of components of $\pi^{-1}(Z)$ is $n_0\,\mathsf j_R(\hat g_p)$. Without the assumption $\mathsf{Good}_R$ the changes are at most $1$ and $n_0$.

$\mathsf{Good}_R$ is open in $\{g\in C^3(\bar B_R):U_0(g)=0\}$ and $\mathsf j_R$ is locally constant on it (isotopy). Let $\chi_\kappa(g)=\min(1,\operatorname{dist}_{C^3}(g,\mathsf{Good}_R^c)/\kappa)$. Then $\mathsf m=\mathsf j_R\chi_\kappa$ is continuous, $|\mathsf m|\le1$, and $\chi_\kappa\uparrow\mathbf 1_{\mathsf{Good}_R}$ as $\kappa\downarrow0$. For consistency: if $g\in\mathsf{Good}_R\cap\mathsf{Good}_{R'}$, then $\mathsf j_R(g)=\mathsf j_{R'}(g)$ (apply 2.1 with $B_{R'}$ as the space).

**2.2 Derivative with local marks.** Let $M=N$, $n_M=1$, or $M=N_\pi$, $n_M=n_0$. For $0<t<1$, $\lambda=\sqrt{1-t}$, put
$$\omega_g^t(p)=\mathbb E\big[\mathsf m(\hat G_p)\,|\det D^2G(p)|\,\delta(U_p(G))\big],\quad\bar\varrho_g^{\,t,bad}(p)=\mathbb E\big[(1-\chi_\kappa(\hat G_p))|\det D^2G(p)|\,\delta(U_p(G))\big],\quad G=\sqrt tg+\lambda f,$$
$\hat G_p$ the local field at $p$. Then for $h\in\mathcal H_L$
$$D_hM_t(g)=\sqrt t\int h(p)\big(n_M\omega_g^t(p)+\theta(p)\big)dV_L(p),\qquad|\theta|\le2n_M\bar\varrho_g^{\,t,bad}.\tag{2.1}$$
*Proof.* As for (T5), (T6): along $G+\eta\sqrt th$ the increment of $M$ is $\sum_e(\operatorname{sign}h(p_e)\,n_M\mathsf m(\hat G_{p_e})+O(2n_M(1-\chi_\kappa)))$ over the crossings $e$ (switch the balls one after another). Use the Kac–Rice formula with the continuous marks $\mathsf m$, $\chi_\kappa$; the expectations are continuous in $\eta$, because $h$ is a Cameron–Martin shift (also of $f$ conditioned on $U_p$). The remainder is a functional bounded by $2n_M\sqrt t\int|h|\bar\varrho^{bad}_g$; represent it by Hahn–Banach. $\square$
Consequently, by polarisation of the semigroup identity, for $M,M'$ as above
$$\operatorname{Cov}(M,M')=\int_0^1\mathbb E_g\iint K_L(p,q)(n_M\omega_g^t+\theta)(p)(n_{M'}\omega_g^t+\theta')(q)\,dV_LdV_L\,dt.\tag{2.2}$$

**2.3 Errors.** Let $\beta_L(p)=\mathbb E[1-\chi_\kappa(\hat G_{L,p})]$, $\hat G_{L,p}$ the local field $F_{L,p}$ conditioned on $U_L(p)=0$. By $(\mathrm S1)_4$ and $(\mathrm S4)$, $F_{L,p}\to F_p$ in law in $C^3$ on compact sets for a.e. $p$, so $\beta_L(p)\to\beta(p)=\mathbb E[1-\chi_\kappa(G_p)]$, and $\beta(p)\to0$ if first $\kappa\to0$ and then $R\to\infty$, by (LU). *Claim: with*
$$\mathcal E_L=L^{-m}\int_0^1\Big[\iint_{d_L\ge b}|K_L|\bar w_t+\iint_{d_L<b}|K_L|\,\mathbb E_g[\bar\varrho_g(p)\bar\varrho^{\,bad}_g(q)]\Big]dV_LdV_Ldt,\qquad\lim_{b\to\infty}\limsup_{R\to\infty}\limsup_{\kappa\to0}\limsup_{L\to\infty}\mathcal E_L=0 .$$
*Far pairs:* by 1.1, 1.3 and the counting in 1.4 they contribute $\le CL^{-m}\iint_{d_L\ge b-1}(|K_L|+|J_L|^2)$, which is small by $(\mathrm S3)$. *Near pairs:* by Cauchy–Schwarz in $g$, cell by cell, they contribute at most $C_bL^{-m}\int_0^1\sum_iW_{ii}(t)^{1/2}W^{bad}_{ii}(t)^{1/2}dt$ (use $\sum_{i\sim j}x_iy_j\le C_b(\sum x_i^2)^{1/2}(\sum y_j^2)^{1/2}$), $W_{ii}^{bad}=\mathbb E_g(\int_{B_i}\bar\varrho_g^{bad})^2\le W_{ii}\le C(1-t)^{-1/2}$. For fixed $t<1$: $\bar\varrho_g(p)\le C_t(1+|D^2g(p)|^m)$ and $\mathbb E_g\bar\varrho^{bad}_g(p)\le C\,\mathbb E[(1-\chi_\kappa(\hat G_{L,p}))|\det D^2\hat G_{L,p}(0)|]\le C\beta_L(p)^{1/2}$, so $L^{-m}\sum_iW_{ii}^{bad}(t)\le C_t\int_X\beta_L(p)^{1/4}dV(p)$, whose iterated limit is $0$. Dominated convergence in $t$ with the majorant $C(1-t)^{-1/2}$. $\square$

**2.4 Limit of the variance.** For $t<1$ the main term $L^{-m}\iint_{d_L<b}K_L\mathbb E_g[\omega^t_g(p)\omega_g^t(q)]dV_LdV_L$ converges, as $L\to\infty$, to $\int_XdV(p)\int_{|x|<b}k_p(x)\Omega_t(F_p;x)dx$, $\Omega_t(F;x)=\mathbb E_g[\omega_g^t(0)\omega_g^t(x)]$ with $g$ and $f$ copies of $F$: it is $\mathbb E[\mathsf m|\det|\delta\cdot\mathsf m|\det|\delta]$ for two copies with correlation $t$, the density of $(U_p(f_1),U_q(f_2))$ at $0$ is bounded and converges, the conditional fields converge in law in $C^3_{loc}$, the marks are continuous and all moments are bounded. The integrals over $t$ converge by the majorant of 1.2, 1.3. With (2.2) and 2.3 the numbers $L^{-m}\operatorname{Var}N(f_L)$ form a Cauchy family, so they converge, and the limit is $\int_X\sigma^2(F_p)dV(p)$,
$$\sigma^2(F)=\lim_{b\to\infty}\lim_{R\to\infty}\lim_{\kappa\to0}\int_0^1\int_{|x|<b}k(x)\,\Omega_t(F;x)\,dx\,dt\in[0,\infty).\tag{2.3}$$
[The limits exist for each $F=F_p$ by the same error estimate for the stationary field: by Fatou and $(\mathrm S3)$, $\int|J_{F}|dx<\infty$.] For $M'=N_\pi$ the main terms are multiplied by $n_Mn_{M'}$: $L^{-m}\operatorname{Var}N_\pi\to n_0^2\sigma^2$, and for $n_0N-N_\pi$ the main terms cancel: $\operatorname{Var}(n_0N-N_\pi)=o(L^m)$.

**2.5 Central limit theorem.** Fix $t_0<1$. Since $\sum_q(1-t_0^{q/2})^2\|\Pi_qN\|^2\le\sum_q(1-t_0^q)\|\Pi_qN\|^2=\int_{t_0}^1\frac d{dt}\mathbb E[N\,T_tN]dt\le CL^m\sqrt{1-t_0}$ (Section 1 with $(\mathrm S3)$),
$$\mathbb E|N-N_{t_0}|^2\le CL^m\sqrt{1-t_0}.\tag{2.4}$$
Let $Y_L=L^{-m/2}(N_{t_0}(g)-\mathbb EN)$. With the Ornstein–Uhlenbeck generator $\mathcal L$, $-D\mathcal L^{-1}N_{t_0}=\frac12\int_0^{t_0}u^{-1}DN_u\,du$, so by (2.1)
$$S_L:=\langle DY_L,-D\mathcal L^{-1}Y_L\rangle_{\mathcal H}=\frac{\sqrt{t_0}}2L^{-m}\int_0^{t_0}\frac{du}{\sqrt u}\iint K_L(p,q)(\omega_g^{t_0}+\theta)(p)(\omega_g^u+\theta')(q)\,dV_LdV_L ,$$
and $\mathbb E[Y_L\phi(Y_L)]=\mathbb E[\phi'(Y_L)S_L]$ for $\phi\in C^1_b$. *Claim: $S_L\to\sigma_{t_0}^2:=\lim\operatorname{Var}Y_L$ in $L^1$.* As in 2.3 (all densities are bounded by $C_{t_0}$ here), $S_L$ differs in $L^1$ by a quantity with iterated limit $0$ from
$$\mathcal M_L=\int_XZ_p\,dV(p),\qquad Z_p=\frac{\sqrt{t_0}}2\int_0^{t_0}\frac{du}{\sqrt u}\int_{d_L(p,q)<b}K_L(p,q)\omega^{t_0}_g(p)\omega_g^u(q)dV_L(q).$$
$Z_p$ is a function of the local field $g_{L,p}$ on $B_{R+b}$, continuous in $C^3$ (continuity of the marks) and bounded by a polynomial in $\|g_{L,p}\|_{C^3}$. By $(\mathrm S3)$ and the Lipschitz bound, $\iint_{X\times X}\sup_{B_{R+b}\times B_{R+b}}|J_L|^{2m+1}dVdV\to0$; so along a subsequence, for a.e. $(p,p')$, the cross-covariances of $g_{L,p}$ and $g_{L,p'}$ tend to $0$ (derivatives by interpolation with $(\mathrm S1)_4$), hence $(g_{L,p},g_{L,p'})\to F_p\otimes F_{p'}$ in law in $C^3$. So $\operatorname{Cov}(Z_p,Z_{p'})\to0$ for a.e. $(p,p')$ and $\operatorname{Var}\mathcal M_L\to0$ by dominated convergence. $\square$
Any weak limit $Y$ of $Y_L$ satisfies $\mathbb E[Y\phi(Y)]=\sigma_{t_0}^2\mathbb E\phi'(Y)$, so $Y_L\Rightarrow\mathcal N(0,\sigma^2_{t_0})$. By (2.4) and $\sigma_{t_0}^2\to\sigma^2$ ($t_0\to1$) the central limit theorem for $N$ follows; for $N_\pi$ from $\operatorname{Var}(n_0N-N_\pi)=o(L^m)$.

**2.6 Nodal domains.** *Deterministic: if $\mathcal D$ is the number of components of $X\setminus Z$, then $b_0(X)+N-\beta\le\mathcal D\le b_0(X)+N$, $\beta=\dim H_{m-1}(X;\mathbb Z_2)$.* Remove the components $Z_1,\dots,Z_N$ one after another; each step increases the number of components of the complement by $1$ or $0$. Let $I$ be the set of steps with $0$. A path joining the two sides of $Z_i$ in the complement of $Z_1,\dots,Z_{i-1}$ also avoids the $Z_{i'}$, $i'\in I$, $i'<i$; so $\bigcup_{i\in I}Z_i$ does not separate any component of $X$. Hence no non-empty subset of $\{Z_i\}_{i\in I}$ is a boundary mod 2, the classes $[Z_i]$, $i\in I$, are linearly independent, and $|I|\le\beta$. $\square$ So all statements carry over from $N$ to $\mathcal D$.

**2.7 Schwartz covariance.** Let $F=F_p$ have (LU), a Schwartz covariance and the non-degeneracy inherited from $(\mathrm S2)$; let $N_Q$ be the number of components of $Z(F)$ contained in a cube $Q$ of side $R_1$. $N_Q$ changes only when the field passes a singular zero in the interior of $Q$ or a singular zero of its restriction to an open face of $\partial Q$ of some dimension $d\le m-1$ (a component becomes tangent to $\partial Q$), each time by at most $1$. So (T5), (T6) hold with $\bar\varrho_gdV$ replaced by the sum of the corresponding measures on the open strata; restrictions to faces satisfy the assumptions of 1.1–1.3 in dimension $d$, and by Cauchy–Schwarz all terms in which a boundary stratum occurs are $O(R_1^{m-1})$ and $O((R_1^{m}R_1^{m-1})^{1/2})$. In the interior the argument of 2.2–2.4 gives $R_1^{-m}\operatorname{Var}N_Q\to\sigma^2(F)$. By the known theorem this limit is positive. $\blacksquare$

# Version 2 of the statements, Group I

Input: `blind_statements_A_v2.md` (md5 5ad03d4f753cd9ed40591afa9edc55d2), read at 04:35 PT. Sections 0–2 above are used; (T1)–(T6), 1.2, 1.3, 2.1, 2.2, 2.6 do not use the integrability assumptions of version 1.

## V1. Theorem 1 (v2) — VALID

By the semigroup identity in (T6), $\operatorname{Var}N=\int_0^1t^{-1}\mathbb E\|DN_t(g)\|_{\mathcal H}^2dt$. Let $B_i$ be the cells of 1.4 (diameter $\le r<1$, $\le CL^m$ of them); they split into $C$ families with separated centres. By (0.1), for $\|h\|_{\mathcal H}\le1$,
$$|D_hN_t(g)|\le\sqrt t\sum_i\sup_{B_i}|h|\,\bar\varrho_g(B_i)\le\sqrt t\,\Big(\sum_i\sup_{B_i}|h|^2\Big)^{1/2}\Big(\sum_i\bar\varrho_g(B_i)^2\Big)^{1/2}\le\sqrt{CtB_L}\Big(\sum_i\bar\varrho_g(B_i)^2\Big)^{1/2},\tag{V.1}$$
$\bar\varrho_g(B_i)=\int_{B_i}\bar\varrho_gdV_L$. Since $\mathbb E_g\bar\varrho_g(B_i)^2=W_{B_iB_i}(t)\le C(1-t)^{-1/2}$ by 1.2,
$$\operatorname{Var}N(f_L)\le CB_L\sum_i\int_0^1\frac{dt}{\sqrt{1-t}}\le C\,B_L\,L^m .\qquad\blacksquare$$
More generally, for every random signed density $\theta_g$ (measurable in $g$),
$$\mathbb E_g\Big\|\int K_L(p,\cdot)\theta_g(p)dV_L(p)\Big\|_{\mathcal H}^2\le CB_L\sum_i\mathbb E_g\Big(\int_{B_i}|\theta_g|dV_L\Big)^2.\tag{V.2}$$

## V2. Theorem 2 (v2) — VALID, given Theorem 3 (which supplies $\mathbb P(G_p\in\mathsf{Good}_R)\to1$ for a.e. $p$ by $(\mathrm S5)$); positivity belongs to Group II

Notation of 2.1–2.3; $M=N$ or $N_\pi$. Now $K_L$ is only square summable, so far pairs need decorrelation of the marks. Two observations give it.

**(A) Oddness.** $\mathsf j_R(-g)=-\mathsf j_R(g)$ and $\mathsf{Good}_R=-\mathsf{Good}_R$, so $\mathsf m$ is odd and $\mathbb E_g\omega_g^t(p)=0$.

**(B) Mollified marks.** In 2.2 replace $g$ by $g^{(\epsilon)}$: in the coordinates $E_p$ let $g^{(\epsilon)}=g*\psi_\epsilon$ near $p$ and $\omega^{t,\epsilon}_g(p)=\omega^t_{g^{(\epsilon)}}(p)$ (the averaging over the independent noise $\lambda f$ is not changed). We also replace $|\det D^2G|$ in $\omega$ by $\min(|\det D^2G|,\kappa^{-1})$. $\omega_g^t(p)$ is a function of $g|_{B_{R+1}(p)}\in C^3$; it is Lipschitz on bounded sets, with a constant $C_{t,\kappa,R}(1+\|g\|_{C^3(B_{R+1}(p))})^C$: $\mathsf m$ is Lipschitz in $C^3$ (constant $\kappa^{-1}$), and shifting $g$ by $h$ changes the value of $\lambda f$ at which $U_p$ is conditioned by $\sqrt tU_p(h)$ and the conditional mean by a smooth function of size $C|U_p(h)|$. Hence for $h\in\mathcal H_L$
$$|D_h\omega_g^{t,\epsilon}(p)|\le\Gamma_p(g)\sup_{B_{R+2}(p)}|h|,\qquad\Gamma_p(g)=C_{t,\kappa,R,\epsilon}\big(1+\sup_{B_{R+2}(p)}|g|\big)^C,\tag{V.3}$$
because $\|h^{(\epsilon)}\|_{C^3}\le C_\epsilon\sup|h|$. All moments of $\Gamma_p$ are bounded.

**V2.1 The error is small.** (2.1) holds with $\omega^{t,\epsilon}$ in place of $\omega^t$ and a remainder $\theta$ with
$$\limsup_{(R,\kappa,\epsilon)}\limsup_{L\to\infty}L^{-m}\sum_i\mathbb E_g\Big(\int_{B_i}|\theta_g^t|dV_L\Big)^2=0\quad(t<1),\qquad\sum_i\mathbb E_g\Big(\int_{B_i}|\theta^t_g|\Big)^2\le\frac{CL^m}{\sqrt{1-t}},$$
where the limit is taken first in $\epsilon\to0$, then $\kappa\to0$, then $R\to\infty$. [For $\bar\varrho^{bad}$ see 2.3 (only $(\mathrm S4)$, Theorem 3 and dominated convergence are used there). For $\omega^t_g-\omega^t_{g^{(\epsilon)}}$: the local fields $g_{L,p}$ converge in law in $C^3$ for a.e. $p$, $\omega$ depends continuously on $g$ and, with it, on the covariance of the noise, so $\limsup_L\mathbb E|\omega_g^t(p)-\omega^t_{g^{(\epsilon)}}(p)|^2$ is the same quantity for $F_p$, which tends to $0$ with $\epsilon$.] By (V.2) and $\sup_LB_L<\infty$, replacing $n_M\omega^{t,\epsilon}+\theta$ by $n_M\omega^{t,\epsilon}$ in $\Xi_t:=\int K_L(p,\cdot)(\dots)(p)dV_L(p)$ changes $L^{-m/2}(\mathbb E_g\|\Xi_t\|^2_{\mathcal H})^{1/2}$ by a quantity with iterated limit $0$, uniformly dominated by $C(1-t)^{-1/4}$.

**V2.2 Almost orthogonality of the marks.** *For real $c_i$, points $p_i\in B_i$ and $Y=\sum_ic_i\omega_g^{t,\epsilon}(p_i)$: $\mathbb EY^2\le C_*\sum c_i^2$, $C_*=C_{t,\kappa,R,\epsilon}\sup_LB_L$; and $\mathbb EY^4\le C_*^2(\sum c_i^2)^2$.* By (A) $\mathbb EY=0$. By the Gaussian Poincaré inequality ($\|Y\|_{L^4}\le C\|\,\|DY\|_{\mathcal H}\|_{L^4}$), (V.3), Cauchy–Schwarz and the definition of $B_L$ (balls of radius $R+2$ are covered by $C_R$ unit balls), $\|DY\|_{\mathcal H}^2\le C_RB_L\sum_ic_i^2\Gamma_{p_i}(g)^2$. $\square$ So the matrices $(\mathbb E_g\omega_g^{t,\epsilon}(p_i)\omega_g^{t,\epsilon}(q_j))_{ij}$, $p_i\in B_i$, $q_j\in B_j$, have operator norm $\le C_*$ and squared Hilbert–Schmidt norm $\le C_*^2CL^m$.

**V2.3 Far pairs.** Parametrise the cells by a common domain. By Cauchy–Schwarz over the pairs of cells, for fixed parameters $v,w$,
$$\sum_{d_L(p_i,q_j)\ge b}|K_L(p_i,q_j)||\mathbb E_g\omega(p_i)\omega(q_j)|\le\Big(CL^m\sup_p\sum_{j:d_L(p,q_j)\ge b}|K_L(p,q_j)|^2\Big)^{1/2}(C_*^2CL^m)^{1/2}=L^m\,o_{b\to\infty}(1)$$
by $(\mathrm S3)$(ii), for fixed $t,\kappa,R,\epsilon$ and $L\ge L_0(b)$.

**V2.4 Limit of the variance.** The near part $L^{-m}\iint_{d_L<b}K_L\mathbb E_g[\omega\omega]$ converges for fixed $t<1$ as in 2.4 to $\int_XdV(p)\int_{|x|<b}k_p(x)\Omega_t^{R,\kappa,\epsilon}(F_p;x)dx$. With V2.1, V2.3 and the majorant $C(1-t)^{-1/2}$ the numbers $L^{-m}\operatorname{Var}N$ converge, and
$$\sigma^2=\int_X\sigma^2(F_p)dV(p),\qquad\sigma^2(F)=\int_0^1dt\lim_{R}\lim_\kappa\lim_\epsilon\lim_{b}\int_{|x|<b}k(x)\Omega^{R,\kappa,\epsilon}_t(F;x)dx\in[0,\infty).$$
[For one stationary field the limits exist by the same estimates: by Fatou's lemma $(\mathrm S3)$ gives $\sum_{z\in\mathbb Z^m}\sup_{z+[0,1]^m}|k_p|^2<\infty$ and the Bessel bound for $F_p$ on finite sets, for a.e. $p$.] As in 2.4: $L^{-m}\operatorname{Var}N_\pi\to n_0^2\sigma^2$ and $\operatorname{Var}(n_0N-N_\pi)=o(L^m)$, because the marks of $n_0N-N_\pi$ vanish and only the remainder $\theta$ is left in (2.1).

**V2.5 Central limit theorem.** As in 2.5 with $\sum_q(1-t_0^q)\|\Pi_qN\|^2\le CB_LL^m\sqrt{1-t_0}$ from V1. By V2.1 and Cauchy–Schwarz in $\mathcal H_L$, $S_L$ differs in $L^1$ by a quantity with iterated limit $0$ from $\mathcal M_L=\frac{\sqrt{t_0}}2\int_0^{t_0}\frac{du}{\sqrt u}Q_L^u$, $Q_L^u=L^{-m}\iint K_L(p,q)\omega_g^{t_0,\epsilon}(p)\omega_g^{u,\epsilon}(q)dV_LdV_L$. $\mathbb E\mathcal M_L$ converges by V2.3, V2.4. *$\operatorname{Var}Q^u_L\to0$:* for $\|h\|_{\mathcal H}\le1$, $|D_hQ_L^u|\le L^{-m}\int\Gamma_p\sup_{B_{R+2}(p)}|h|\,|Z_p|dV_L(p)+(\text{the symmetric term})$ with $Z_p=\int K_L(p,q)\omega_g^{u,\epsilon}(q)dV_L(q)$; so by the definition of $B_L$, $\|DQ_L^u\|_{\mathcal H}^2\le C_RB_LL^{-2m}\int(\Gamma_p^2Z_p^2+\dots)dV_L(p)$. By V2.2 (fourth moments) and $\sup_p\sum_j|K_L(p,q_j)|^2\le CB_L$ (apply the definition of $B_L$ to $h=K_L(p,\cdot)$, $\|h\|^2=K_L(p,p)\le A^2$), $\mathbb E\,\Gamma_p^2Z_p^2\le C$. Hence $\operatorname{Var}Q_L^u\le\mathbb E\|DQ_L^u\|^2\le CL^{-m}\to0$. So $S_L\to\sigma^2_{t_0}$ in $L^1$, and Stein's equation and (2.4) finish the proof as in 2.5. Nodal domains: 2.6. $\blacksquare$

