Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): variance of the number of nodal components of Gaussian ensembles

Started 2026-12-22, 04:03 PT. Input: `blind_statements_A.md` (md5 b1dde57b9ccfb38f8c81db445f549156) and nothing else of the target folder. WORK IN PROGRESS.

## Verdict table (state 04:45 PT)

| claim | verdict | where |
|---|---|---|
| Theorem 1 | VALID, proved | §§0, 1 |
| Theorem 2 | in progress | §2 |
| Theorem 3 | not yet examined | |
| Corollaries 4, 5 | not yet examined | |
| Theorems 6, 7, 8, Lemma, Corollaries 9-11 | not yet examined | |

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

