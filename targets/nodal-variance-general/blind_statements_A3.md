Curated by Paata Ivanisvili

# Statements for a blind reconstruction: the supplement `constructor_A3.md` (target `nodal-variance-general`; sheet N225, Question 2)

22 December 2026. Hypotheses, claims, and the facts that may be used. No proof, no hint. The file is self-contained and replaces Group III of `blind_statements_A_v2.md`. A blind reader does not open other files of this folder.

## 1. Setting

$F$ is a centred stationary Gaussian field on $\mathbb R^m$, $m\ge2$, with $C^3$ paths, $K(x)=\mathbb EF(0)F(x)=\int e^{ix\cdot\xi}d\mu(\xi)$ its covariance, $\mu$ its spectral measure (finite and symmetric). $\mathcal H$ is the reproducing kernel space of $F$: the functions $h(q)=\mathbb E[\zeta F(q)]$, $\zeta$ in the closed linear span of the values of $F$ in $L^2(\mathbb P)$, with $\|h\|=(\mathbb E\zeta^2)^{1/2}$.

- **(B)** There is $B_F<\infty$ with $\sum_{p\in\mathcal P}\sup_{|q-p|\le1}|h(q)|^2\le B_F\|h\|^2$ for all $h\in\mathcal H$ and all sets $\mathcal P\subset\mathbb R^m$ with mutual distances $\ge1$.
- **(O)** There are $\varepsilon_0>0$ and a non-empty open set $O\subset\mathbb R^m$ with $\mu\ge\varepsilon_0\mathbf 1_O\,d\xi$.

*The counts.* $\Lambda_R=[-\frac R2,\frac R2]^m$, $\ell\in\mathbb R$ is a level, $\star\in\{\mathrm{LS},\mathrm{ES}\}$. $N_R=N_R(F)$ is the number of the connected components of $\{F=\ell\}$ ($\star=\mathrm{LS}$), respectively of $\{F\ge\ell\}$ ($\star=\mathrm{ES}$), that are contained in the interior of $\Lambda_R$. $V_R=\operatorname{Var}\int_{\Lambda_R}F\,dx$.

*Good functions.* A singular zero is a common zero of a function and of its gradient. $B_\varrho$ is the open ball of radius $\varrho$ about $0$. Let $g\in C^3(\bar B_\varrho)$, $g(0)=0$, $\nabla g(0)=0$. $g$ is *$\varrho$-regular* if $D^2g(0)$ is invertible, $g$ has no other singular zero in $\bar B_\varrho$, and $g|_{\partial B_\varrho}$ has no singular zero. For small $r>0$, a function $p\in C^2(\bar B_\varrho)$ with $p(0)>0$ and then small $\varepsilon>0$ let $a_\varrho^\pm$ (respectively $b_\varrho^\pm$) be the number of the components of $\{g\pm\varepsilon p=0\}\cap\bar B_\varrho$ that meet $\bar B_r$ and do not meet (respectively do meet) $\partial B_\varrho$; these numbers do not depend on small $r,\varepsilon$ and on $p$. $\mathsf{Good}_\varrho$ is the set of the $\varrho$-regular $g$ with $b_\varrho^+(g)\le1$ and $b_\varrho^-(g)\le1$, and $\mathsf j_\varrho(g)=a_\varrho^+(g)-a_\varrho^-(g)$ for $g\in\mathsf{Good}_\varrho$.

*Conditioned fields.* Under (O) the vector $U=(F(0),\nabla F(0))$ is non-degenerate. For $\ell\in\mathbb R$ let
$$G^\ell(y)=F(y)-\ell-\mathbb E[F(y)U^T](\operatorname{Cov}U)^{-1}\big(U-(\ell,0)^T\big),$$
the field $F-\ell$ under the condition $F(0)=\ell$, $\nabla F(0)=0$.

## 2. Claims

**Claim 1.** (a) (B) holds if $\mu$ has a density $\rho$ with $\sum_{z\in\mathbb Z^m}\sup_{z+[0,1]^m}\rho<\infty$. It also holds if $\sup_{|y-x|\le1}|K(y)|$ is an integrable function of $x$. (b) If (B) holds, then $\mu$ has a bounded density, $\int_{\mathbb R^m}\sup_{|y-x|\le1}|K(y)|^2dx<\infty$, and $\partial^\alpha K(x)\to0$ as $|x|\to\infty$ for $|\alpha|\le6$.

**Claim 2 (every level).** If (O) holds, then for every $\ell\in\mathbb R$ $\mathbb P(G^\ell\in\mathsf{Good}_\varrho)\to1$ as $\varrho\to\infty$.

**Claim 3 (Theorem 13).** Assume (B) and (O). For every $\ell\in\mathbb R$ and $\star\in\{\mathrm{LS},\mathrm{ES}\}$ there are $c\in\mathbb R$ and $\sigma_o^2\ge0$, which depend only on the law of $F$, $\ell$ and $\star$, such that as $R\to\infty$:
- (a) $\operatorname{Var}N_R=c^2V_R+\sigma_o^2R^m+o(R^m)$, $V_R\le CR^m$ for $R\ge1$, and $\liminf_{R\to\infty}R^{-m}\operatorname{Var}N_R>0$;
- (b) $(N_R-\mathbb EN_R)/(\operatorname{Var}N_R)^{1/2}$ converges in law to $\mathcal N(0,1)$;
- (c) $c=0$ if $\star=\mathrm{LS}$ and $\ell=0$. If $c=0$, then $R^{-m}\operatorname{Var}N_R\to\sigma_o^2\in(0,\infty)$. If the density $\rho$ of $\mu$, after a change on a null set, has a limit $\rho(0)$ at $\xi=0$, then $R^{-m}\operatorname{Var}N_R\to\sigma_o^2+(2\pi)^m\rho(0)c^2\in(0,\infty)$;
- (d) if $\star=\mathrm{LS}$ and $\ell=0$, then $\lim_{R\to\infty}R^{-m}\operatorname{Var}N_R$ is the number $\sigma^2(F)$ defined in Section 4.

**Claim 4 (Corollary 14).** Let $(f_L)$ be an ensemble on a closed manifold $X$ as in Section 4. Then for almost every $p\in X$ the limit field $F_p$ satisfies (B) and (O), and $\sigma^2(F_p)=\lim_{R\to\infty}R^{-m}\operatorname{Var}N_R(F_p)$ for $\star=\mathrm{LS}$, $\ell=0$.

## 3. Facts that may be used

Textbook facts on Gaussian fields may be used: Kac–Rice formulas (also with marks), Bulinskaya's lemma, the Cameron–Martin theorem, Wiener chaos and the Ornstein–Uhlenbeck semigroup, Stein's method on the Gaussian space, ergodic theorems. Besides these exactly the following four.

**Fact 1** (Theorem 3 of [I] = `constructor_A_v2.md`; under check). Let $F$ be a stationary Gaussian field on $\mathbb R^m$, $m\ge2$, with $C^3$ paths, whose spectral measure satisfies $\mu\ge\varepsilon\mathbf 1_Od\xi$ for some $\varepsilon>0$ and some non-empty open set $O$. Let $U=(F(0),\nabla F(0))$ and $G=F-\mathbb E[F(\cdot)U^T](\operatorname{Cov}U)^{-1}U$. Then $\mathbb P(G\in\mathsf{Good}_\varrho)\to1$ as $\varrho\to\infty$.

*Note.* This is Claim 2 for the level $\ell=0$. For $\ell\ne0$ Claim 2 is a claim of the supplement and not a fact. The supplement obtains it from the proof of Theorem 3 of [I], not from its statement. A reader who does not reconstruct Claim 2 for $\ell\ne0$ can take it as a hypothesis in Claim 3; the report should then say so.

**Fact 2** (Theorem 12 of [II] = `constructor_A2_v2.md`; under check). Let $F$ be a stationary Gaussian field on $\mathbb R^m$, $m\ge2$, that satisfies the assumptions of Fact 3. For $R\ge1$ let $B(R)$ be the smallest number with
$$\sum_{p\in\mathcal P}\ \sup_{q\in\Lambda_R,\,|q-p|\le1}|h(q)|^2\le B(R)\|h\|^2\qquad\text{for all }h\in\mathcal H\text{ and all }\mathcal P\subset\Lambda_R\text{ with mutual distances}\ge1 .$$
(a) For every level $\ell$ and both counts there is $C$ with $\operatorname{Var}N_R\le C\,B(R)\,R^m$ for $R\ge1$. More precisely, in the notation of Fact 3 (iv), for almost every $t\in(0,1)$
$$0\le\Psi(t)\le C\,B(R)\sum_a\iint_{Q_a\times Q_a}I_t(x,y)\,dv(x)dv(y),$$
where $(Q_a)$ is a partition of $\Lambda_R$ into cubes with diameter $\le\frac12$ and side $\ge c>0$.
(b) If the spectral measure has a density $\rho$ with $\sum_{z\in\mathbb Z^m}\sup_{z+[0,1]^m}\rho<\infty$, then $\operatorname{Var}N_R\le CR^m$ for $R\ge1$.
(c) If the spectral measure is $a(\omega)d\omega$ on the unit sphere with a bounded function $a$ such that the assumptions of Fact 3 hold, then $\operatorname{Var}N_R\le CR^{m+1}$ for $R\ge1$.

*Note.* The second display in (a) is the form in which the proof in [II] gives the bound; the supplement uses this form.

**Fact 3** (covariance formula; D. Beliaev, M. McAuley, S. Muirhead, *A covariance formula for the number of excursion set components of Gaussian fields and applications*, Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025), 713–745, arXiv:2303.07823: Lemmas 1 and 2, Definition 1, Theorem 2, Propositions 2 and 3, Remark 7, formula (3); in print). *Assumptions:* $F$ is a stationary Gaussian field on $\mathbb R^m$, $m\ge2$, with $C^3$ paths; $\max_{|\alpha|\le2}|\partial^\alpha K(x)|\to0$ as $|x|\to\infty$; the support of $\mu$ contains a non-empty open set or a sphere about $0$. $\ell\in\mathbb R$ and $\star$ are arbitrary.
*Faces.* $\Lambda_R$ is the disjoint union of its open faces of the dimensions $0,1,\dots,m$. $v$ is the sum of the Lebesgue measures on the open faces of the dimensions $1,\dots,m$. For $x$ in an open face of dimension $\ge1$ let $\nabla_x$, $\nabla_x^2$ be the gradient and the Hessian along this face. For a function $g\in C^1$ near $\Lambda_R$ let $N_R(g)$ be the number of the components of $\{g=\ell\}$, respectively $\{g\ge\ell\}$, that meet $\Lambda_R$ and do not meet $\partial\Lambda_R$.
- (i) If $g$ has no critical point with the value $\ell$ along any open face (vertices count as critical points), then $N_R(g')=N_R(g)$ for all $g'$ in a neighbourhood of $g$ in $C^1$.
- (ii) Let $g\in C^2$, let $x$ belong to an open face of dimension $\ge1$, $g(x)=\ell$, $\nabla_xg(x)=0$, $\det\nabla_x^2g(x)\ne0$, and suppose that the gradient of $g$ at $x$ along every face of higher dimension is not $0$. Then there is $\sigma_x(g)\in\{-1,0,1\}$ such that for every sufficiently small neighbourhood $W$ of $x$, every $h\in C_c^2(W)$ with $h(x)>0$ and all small $\delta>0$: $N_R(g+\delta h)-N_R(g-\delta h)=\sigma_x(g)$. A passage of the value $\ell$ at a vertex does not change $N_R$.
- (iii) $\mathbb EN_R(F)^2\le CR^{2m}$ for $R\ge1$.
- (iv) Let $F'$ be an independent copy of $F$ and $F^t=tF+(1-t^2)^{1/2}F'$. For $0\le t<1$ and $x,y$ in open faces of dimension $\ge1$ let $\mathcal A_{x,y}$ be the condition $F(x)=F^t(y)=\ell$, $\nabla_xF(x)=0$, $\nabla_yF^t(y)=0$, let $\varphi_t(x,y)$ be the density of this condition (the density of $(F(x),F^t(y),\nabla_xF(x),\nabla_yF^t(y))$ at $(\ell,\ell,0,0)$), and
$$I_t(x,y)=\varphi_t(x,y)\,\mathbb E\big[|\det\nabla_x^2F(x)||\det\nabla_y^2F^t(y)|\ \big|\ \mathcal A_{x,y}\big],$$
$$\Psi(t)=\iint_{\Lambda_R\times\Lambda_R}K(x-y)\,\varphi_t(x,y)\,\mathbb E\big[\sigma_x(F)\sigma_y(F^t)|\det\nabla_x^2F(x)||\det\nabla_y^2F^t(y)|\ \big|\ \mathcal A_{x,y}\big]\,dv(x)dv(y).$$
The function $t\mapsto\mathbb E[N_R(F)N_R(F^t)]$ is non-decreasing, convex and absolutely continuous on $[0,1]$, with the derivative $\Psi(t)$ for almost every $t$. In particular $\operatorname{Var}N_R=\int_0^1\Psi(t)\,dt$.
- (v) There is $C$, which depends on $F$ and $\ell$ but not on $R$, such that for all open faces $\Phi_1,\Phi_2$ of dimension $\ge1$: $\sup_{x\in\Phi_1}\int_0^1\int_{y\in\Phi_2,|x-y|\le1}I_t(x,y)\,dv(y)\,dt\le C$, and $I_t(x,y)\le C$ for $t\in[0,1)$, $|x-y|\ge1$.
- (vi) For $x,y$ in the interior of $\Lambda_R$ $I_t(x,y)=\hat I_t(y-x)$ does not depend on $R$, and $\int_0^1\int_{|u|\le1}\hat I_t(u)\,du\,dt<\infty$.

**Fact 4** (Theorem B of the sheet N225; verified, `targets/nodal-variance-lower/AUDIT.md`, part F). Let $d\ge2$, and let $F$ be a stationary centred Gaussian field on $\mathbb R^d$ with $C^3$ paths whose spectral measure is not singular with respect to Lebesgue measure. For $\ell\in\mathbb R$ let $N_{\mathrm{LS}}(R)$ and $N_{\mathrm{ES}}(R)$ be the numbers of the connected components of $\{F=\ell\}$ and of $\{F\ge\ell\}$ that are contained in the open cube $(-R,R)^d$, or in the open ball of radius $R$. Then for every $\ell$, for both counts and for both kinds of domains there are $c>0$ and $R_0<\infty$ with $\operatorname{Var}N_\star(R)\ge cR^d$ for all $R\ge R_0$. No decay of the covariance is assumed. (Second part of Theorem B: if in addition the covariance is integrable, then for the cube $\operatorname{Var}N_\star(R)=\sigma_\star^2(\ell)(2R)^d+o(R^d)$ with $\sigma_\star^2(\ell)>0$.)

## 4. Definitions for Claims 3(d) and 4

*The number $\sigma^2(F)$.* Let $F$ satisfy (B) and (O), $F'$ an independent copy, $F^t=tF+(1-t^2)^{1/2}F'$, $U_H(x)=(H(x),\nabla H(x))$. Fix a sequence $\varrho_k\to\infty$. If $g$ is $\varrho$- and $\varrho'$-regular, $\varrho<\varrho'$ and $g\in\mathsf{Good}_\varrho$, then $g\in\mathsf{Good}_{\varrho'}$ and $\mathsf j_{\varrho'}(g)=\mathsf j_\varrho(g)$; so by Fact 1 $\mathsf j_{\varrho_k}(G)$ is almost surely constant for large $k$. $\mathsf j_\infty$ denotes this eventual value. For $0<t<1$ and $u\in\mathbb R^m$ let
$$\varpi_t(u)=p_{(U_F(0),U_{F^t}(u))}(0)\ \mathbb E\Big[\mathsf j_\infty(F)\,\mathsf j_\infty(F^t(u+\cdot))\,|\det D^2F(0)|\,|\det D^2F^t(u)|\ \Big|\ U_F(0)=0,\ U_{F^t}(u)=0\Big],$$
$p_Y$ being the density of $Y$. Let $\chi\in C_c^\infty(\mathbb R^m)$ be radial, $0\le\chi\le1$, $\chi=1$ on the unit ball. Then
$$\sigma^2(F)=\lim_{s\uparrow1}\ \lim_{b\to\infty}\int_0^{s^2}\int_{\mathbb R^m}K(u)\,\chi(u/b)\,\varpi_t(u)\,du\,dt .$$
(That these limits exist is part of Claim 3(d).)

*The ensembles in Claim 4.* $X$ is a closed Riemannian manifold of dimension $m\ge2$, $d$ its distance, $L$ runs through an unbounded subset of $[1,\infty)$, $f_L$ is a centred Gaussian random function on $X$ (or a section of a real line bundle with a metric). For $p\in X$ let $E_p(v)=\exp_p(I_pv/L)$ with a linear isometry $I_p:\mathbb R^m\to T_pX$, and let $F_{L,p}(v)=f_L(E_pv)$ (for sections: in a unit frame near $p$). Assumed are the following hypotheses of Theorem 2 of [I]:
- the derivatives $\partial_v^\alpha\partial_w^\beta\mathbb EF_{L,p}(v)F_{L,p}(w)$, $|\alpha|,|\beta|\le4$, are bounded for $|v|,|w|\le1$, uniformly in $L$ and $p$;
- $\sup_LB_L<\infty$, where $B_L$ is the smallest number with $\sum_{p\in\mathcal P}\sup_{Ld(p,q)\le1}|h(q)|^2\le B_L\|h\|^2$ for all $h$ in the reproducing kernel space of $f_L$ and all $\mathcal P\subset X$ with $Ld(p,q)\ge1$ for different $p,q\in\mathcal P$;
- for almost every $p\in X$ there is a function $k_p$ on $\mathbb R^m$ such that, for suitable $I_p$ (and frames), which may depend on $L$, $\mathbb EF_{L,p}(v)F_{L,p}(w)\to k_p(v-w)$ for all $v,w\in\mathbb R^m$ as $L\to\infty$; $F_p$ is the stationary Gaussian field with covariance $k_p$;
- for almost every $p$ the spectral measure of $F_p$ satisfies (O).

(Theorem 2 of [I] says that under these and two further hypotheses $L^{-m}\operatorname{Var}N(f_L)\to\int_X\sigma^2(F_p)\,dV(p)$, $N(f_L)$ the number of the nodal components of $f_L$. Claim 4 identifies the constants.)
