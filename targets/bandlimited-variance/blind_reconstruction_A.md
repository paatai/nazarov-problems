Curated by Paata Ivanisvili

# Blind reconstruction A — target `bandlimited-variance` (problem N094)

Role: BLIND RECONSTRUCTOR, **level 1** (statements only), brief `targets/bandlimited-variance/blind_statements_A.md`.

**Reading record.** Opened: the brief; `targets/ROLES.md`; `problems/N094-*/problem.tex`; `problems/N095-*/problem.tex`;
`targets/trig-variance-lower/AUDIT.md`, `targets/trig-variance-lower/blind_statements_A.md`, and §§0–4 of
`targets/trig-variance-lower/constructor_A.md` (statement and proof of Theorem C, the one-bump theorem). Literature: arXiv
2305.17586 (Gass–Stecconi), 2006.07730 (NS20), 1510.08500 (Sarnak–Wigman), 1411.0658, 1602.00730, 1610.09438 (Canzani–Hanin),
downloaded to `/tmp` only, plus web searches (§7). No other file of `targets/bandlimited-variance/`, no other target folder
(in particular not `targets/kostlan-variance-lower/`, which Theorem C's proof cites, and not `targets/bandlimited-lower-tail/`),
no `*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and no git history was opened. Since the constructor report is forbidden,
no comparison with it is made.

## Verdicts

| Claim | Verdict | Main route |
|---|---|---|
| V1 | **VALID** | Theorem C of `trig-variance-lower` (one-bump theorem) on the rescaled manifold $(M,s^2T^2g)$. Every *lower* bound ((H1), (H3), (H4)) is proved for an auxiliary field with a *smooth* spectral cutoff inside the band and transferred to $f_T$ by the monotonicity $\operatorname{Cov}f_T\ge\operatorname{Cov}g_T$ (Lemma 2.5). The smooth-cutoff kernel decays faster than any power of $T\,d(x,y)$ at *every* distance, antipodal-type points included, by finite propagation speed (Lemma 2.3); its local scaling limit comes from the small-time heat kernel expansion plus Weierstrass approximation (Lemma 2.4). Upper bounds (H2) come from heat kernel bounds (Lemma 2.2). The bumps of (H5) are smooth spectral projections of delta functions. $\mathbb E N^2<\infty$ by Gass–Stecconi, Theorem 1.6 with $p=2$. No sharp local Weyl law (Hörmander, Canzani–Hanin) is needed. |
| V2 | **VALID** | Mayer–Vietoris with $\mathbb F_2$ coefficients for $M=U\cup(M\setminus Z)$, $U$ a tubular neighbourhood of $Z$: $N-\Omega+1=\dim\operatorname{im}(H_1(M)\to H_0(U\setminus Z))\in[0,b_1]$. |
| V3 | **VALID** | Bulinskaya (regular value) and V1 + V2: $\Omega=N+1-D$ with $0\le D\le b_1$, so $\sqrt{\operatorname{Var}\Omega}\ge\sqrt{\operatorname{Var}N}-b_1/2$. |
| V4 | **VALID** | Addition theorem and $\sum_{l=0}^n(-1)^l(2l+1)=(-1)^n(n+1)$. |
| V5 | **VALID as stated (general closed manifolds), with one caveat** | No lower bound for $\operatorname{Var}N$ on a general closed manifold was found in any search. Caveat: NS20's theorem (isotropic "regular" ensembles on $\mathbb S^2$) *does* apply to the band-limited ensembles on the round $\mathbb S^2$ with $V$ constant. Its decay hypothesis holds with $\gamma=1$ by Szegő's Jacobi bounds (§7.2), and it gives $\operatorname{Var}N\ge T^{\sigma}$ for some unquantified $\sigma>0$ ($m=2$). NS20 does not state this application. So "no positive power was known for any band-limited ensemble" would be an overclaim; "none for general $(M,g,V)$, and none of order $T^m$ anywhere" is correct. |

No claim is contradicted. The only qualification is the V5 caveat above.

---

## 0. Setting, normalization, notation

$(M,g)$ is closed, connected, of dimension $m\ge2$; $P=-\Delta_g+V$, $P\varphi_j=\mu_j\varphi_j$, $(\varphi_j)$ real orthonormal in $L^2(M,dV)$.
Fix $C_0:=1+\max(0,-\min_MV)$, $W:=V+C_0\ge1$, $P':=P+C_0=-\Delta_g+W$, $\mu_j':=\mu_j+C_0\ge1$ (indeed
$\langle P'u,u\rangle=\int|\nabla u|^2+Wu^2\ge\|u\|^2$). For a bounded Borel $F$ on $[1,\infty)$, $F(\sqrt{P'})$ is the operator
$\sum_jF(\sqrt{\mu'_j})\langle\cdot,\varphi_j\rangle\varphi_j$, with kernel $F(\sqrt{P'})(x,y)=\sum_jF(\sqrt{\mu_j'})\varphi_j(x)\varphi_j(y)$ whenever the
series converges in $C^\infty(M\times M)$ (always for compactly supported $F$: finite sum; and for $F=e^{-t(\cdot)^2}$, $t>0$).

*Band and fields.* $\Lambda_T=\{j:\alpha^2T^2\le\mu_j\le T^2\}$, $f_T=\sum_{j\in\Lambda_T}\xi_j\varphi_j$, $K_T(x,y)=\mathbb E f_T(x)f_T(y)=\sum_{j\in\Lambda_T}\varphi_j(x)\varphi_j(y)$.
Fix $\alpha<a<b<1$ and $\chi\in C_c^\infty((a,b))$ with $0\le\chi\le1$, $\chi\not\equiv0$; put $\psi:=\chi^2$. Let $T_1\ge1$ be such that
$(a^2-\alpha^2)T_1^2\ge C_0$. For $T\ge T_1$: if $\chi(\sqrt{\mu'_j}/T)\ne0$ then $aT<\sqrt{\mu'_j}<bT$, so $\mu_j>a^2T^2-C_0\ge\alpha^2T^2$ and
$\mu_j<\mu'_j<b^2T^2<T^2$, i.e. $j\in\Lambda_T$. The **auxiliary field** is $g_T:=\sum_j\chi(\sqrt{\mu'_j}/T)\,\xi_j\varphi_j$ (an auxiliary object; it is
never coupled to $f_T$), with covariance
$$\kappa_T(x,y):=\mathbb E g_T(x)g_T(y)=\psi(\sqrt{P'}/T)(x,y)=\sum_j\psi(\sqrt{\mu'_j}/T)\varphi_j(x)\varphi_j(y).$$
For $F\in C_c([0,\infty))$ put $k_F(w):=(2\pi)^{-m}\int_{\mathbb R^m}F(|\xi|)e^{iw\cdot\xi}d\xi$ (the covariance of the stationary field with spectral density
$(2\pi)^{-m}F(|\xi|)$).

*Charts.* Identify $T_pM\cong\mathbb R^m$ by orthonormal frames (all bounds below are invariant under the choice of frame). Fix
$r_0\in(0,\frac12\operatorname{inj}(M,g))$ such that $\frac12|\eta|\le|d\exp_p(a)\eta|_g\le2|\eta|$ for all $p$, $|a|\le2r_0$ (possible by compactness, as
$d\exp_p(0)=I$). For a function $h$ on $M$ write $h^{(p)}(a):=h(\exp_pa)$, $|a|<2r_0$ (*normal-coordinate derivatives* are the Euclidean
derivatives $\partial_a^\alpha h^{(p)}$). A scale $s\ge1$ depending only on $(m,\chi)$ is fixed in §3.1. The **rescaled manifold** is
$M_T:=(M,g_T)$, $g_T:=s^2T^2g$, with distance $d_T=sT\,d_g$ and volume $dV_T=(sT)^mdV_g$; its charts are $\tilde E_p(v):=\exp_p(v/(sT))$,
$|v|<sTr_0$, and $E_p:=\tilde E_p|_{B(0,4)}$ for $T\ge T_2:=4/(sr_0)$. Then $|d\tilde E_p(v)\eta|_{g_T}=sT|d\exp_p(v/sT)(\eta/sT)|_g\in[\frac12|\eta|,2|\eta|]$,
and $\partial^\alpha_v(h\circ\tilde E_p)(v)=(sT)^{-|\alpha|}(\partial^\alpha_ah^{(p)})(v/sT)$.

*Normalized field.* $F_T:=T^{-m/2}f_T$ on $M_T$; $N(F_T)=N(f_T)$. Writing $F_T=\sum_{j\in\Lambda_T}\xi_jY_j$, $Y_j:=T^{-m/2}\varphi_j$ (linearly independent), the
reproducing-kernel space of $F_T$ is $H_T=\operatorname{span}\{\varphi_j:j\in\Lambda_T\}$ with $\langle h_1,h_2\rangle_{H}=T^m\langle h_1,h_2\rangle_{L^2(M,dV_g)}$ (for
$h=\sum b_j\varphi_j=\sum(T^{m/2}b_j)Y_j$, $\|h\|_H=T^{m/2}|b|$).

*Variances of linear functionals.* For a linear functional $\ell$ on $C^\infty(M)$ (a finite combination of derivatives at points),
$\operatorname{Var}\ell(f_T)=\sum_{j\in\Lambda_T}\ell(\varphi_j)^2$ and $\operatorname{Var}\ell(g_T)=\sum_j\chi(\sqrt{\mu_j'}/T)^2\ell(\varphi_j)^2$.

---

## 1. Imported results (exact statements; hypotheses checked where used)

### 1.1 Theorem C (the one-bump theorem), from `targets/trig-variance-lower/constructor_A.md` §2

This is the **only** statement taken from `targets/trig-variance-lower/`. *Status:* the hostile audit of that target rated Theorem C
VALID WITH FIXES (F1, a corrected justification in the chart bookkeeping of its Lemma 3.8, applied in version 2 and confirmed by
the auditor); the coordinator verified Theorem A (the torus application) and lists Theorem C in the proof in brief of N094 item (4).
That target's blind reconstruction proved Theorem A by another route, so Theorem C itself has had a hostile audit but no blind
reconstruction. I use it as a black box and do not re-prove it (its proof cites `targets/kostlan-variance-lower/`, which I may not
read).

*Setting* (verbatim in substance). For $L$ in an unbounded set $\mathcal L\subset[1,\infty)$, $(M_L,g_L)$ is a closed Riemannian
$m$-manifold, $m\ge2$, with distance $d_L$ and volume $dV$; $f_L=\langle X,Y\rangle=\sum_{a=1}^DX_aY_a$ with $X\sim N(0,I_D)$ and
$Y_1,\dots,Y_D\in C^\infty(M_L)$ linearly independent; $H=\{\langle a,Y\rangle\}$ with $\|\langle a,Y\rangle\|_H=|a|$; $N(h)$ = number of components of
$Z(h)$ when $0$ is a regular value. *Charts:* for every $p\in M_L$ a smooth embedding $E_p:B(0,4)\to M_L$, $E_p(0)=p$,
$\frac12|\eta|\le|dE_p(v)\eta|_{g_L}\le2|\eta|$; $h^p:=h\circ E_p$, $J^h_p(v)=(h^p(v),\nabla h^p(v))$,
$\|h\|_{[x]}:=\sup\{|\partial^\alpha h^q(v)|:q\in M_L,|v|\le1,E_q(v)=x,|\alpha|\le2\}$; $F_p:=f_L^p$, $J_p:=J^{f_L}_p$. All constants are independent
of $L\in\mathcal L$ and of the points.
- **(H0)** the charts exist, and $\mathbb E N(f_L)^2<\infty$ for each $L$.
- **(H1)** $\operatorname{Cov}J_p(v)\ge\lambda_1I_{m+1}$ for $|v|\le2$.
- **(H2)** $|\partial^\alpha_v\partial^\beta_w\mathbb E[F_p(v)F_p(w)]|\le\Lambda_1$ for $|\alpha|,|\beta|\le m+4$, $v,w\in\bar B(0,3)$.
- **(H3)** $\operatorname{Var}(\langle A,\nabla^2F_p(v)\rangle\mid J_p(v))\ge\lambda_3|A|^2$ for all $A\in\operatorname{Sym}_m$ (Frobenius norm), $|v|\le2$.
- **(H4)** for every $r\in(0,1]$ there are $c(r)>0$, $L(r)$ with $\det\operatorname{Cov}(J_p(v),J_q(w))\ge c(r)$ whenever $L\ge L(r)$, $|v|,|w|\le2$,
  $d_L(E_p(v),E_q(w))\ge r$.
- **(H5)** there are $\rho_0\ge1$, $C_\Phi,C_G,C_s<\infty$, $\varepsilon(\rho)\to0$ ($\rho\to\infty$) and $c_J(\rho)>0$ such that for every $\rho\ge\rho_0$ and
  $L\ge L_5(\rho)$ there are $p_1,\dots,p_J\in M_L$ with $d_L(p_i,p_j)\ge\rho$ ($i\ne j$), $J\ge c_J(\rho)\operatorname{vol}(M_L)$, and $\varphi_1,\dots,\varphi_J\in H$
  with $\Phi_j:=\varphi_j^{p_j}$: (i) $\Phi_j\ge\frac12$ on $\bar B(0,2)$ and $\|\Phi_j\|_{C^3(\bar B(0,3))}\le C_\Phi$; (ii) $\|G\|_{op}\le C_G$ for
  $G=(\langle\varphi_i,\varphi_j\rangle_H)$; (iii) $\sum_j\|\varphi_j\|_{[x]}\le C_s$ for every $x$, and $\int_{M_L}|\varphi_j|dV\le C_s$ for every $j$; (iv)
  $\sum_{j\ne i}\|\varphi_j^{p_i}\|_{C^3(\bar B(0,3))}\le\varepsilon(\rho)$ for every $i$.

**Theorem C.** Under (H0)–(H5) there are $c_*>0$, $\rho_*\ge\rho_0$, $L_*$ (depending only on $m$ and the constants and functions in
(H0)–(H5)) with $\operatorname{Var}N(f_L)\ge c_*J\ge c_*c_J(\rho_*)\operatorname{vol}(M_L)$ for all $L\in\mathcal L$, $L\ge L_*$.

### 1.2 Small-time heat kernel expansion [BGV, Theorem 2.30]

*Statement used.* Let $M$ be a compact manifold without boundary with a Riemannian metric, $E\to M$ a vector bundle and $H$ a
*generalized Laplacian* on $E$ (a second-order differential operator with principal symbol $|\xi|^2_g$). Then $H$ has a smooth heat
kernel $p_t(x,y)$, and with $q_t(x,y)=(4\pi t)^{-m/2}e^{-d(x,y)^2/4t}$, a cutoff $\vartheta(d(x,y)^2)$ ($\vartheta=1$ near $0$, supported below
$\operatorname{inj}(M)^2$), smooth sections $\Phi_i$ defined near the diagonal with $\Phi_0(x,x)=\mathrm{Id}$, and the smooth function $j(x,y)$ (Jacobian
of $\exp_x$ at $\exp_x^{-1}y$, $j(x,x)=1$), the kernels $k^N_t:=\vartheta(d^2)\,q_t\sum_{i=0}^Nt^i\Phi_i\,j^{-1/2}$ satisfy, for every $l$ and every
$N>m/2+l/2$, $\|p_t-k^N_t\|_{C^l(M\times M)}=O(t^{N-m/2-l/2})$ as $t\to0$.

*Hypotheses here:* $M$ compact, no boundary; $E$ the trivial line bundle; $H=P'=-\Delta_g+W$ has principal symbol $|\xi|_g^2$.
Since $P'$ is self-adjoint with eigenpairs $(\mu'_j,\varphi_j)$, $p_t(x,y)=\sum_je^{-t\mu'_j}\varphi_j(x)\varphi_j(y)$, with convergence in $C^\infty(M\times M)$ for $t>0$.
(The placement of the factor $j^{-1/2}$ and the exact form of the $\Phi_i$, $i\ge1$, are irrelevant below: only $\Phi_0(x,x)=1$,
$j(x,x)=1$, smoothness near the diagonal, and the $C^l$ remainder bound are used. Any Minakshisundaram–Pleijel parametrix with
$C^l$ remainder bounds gives the same.)

### 1.3 Finite propagation speed (proved here)

**Lemma 1.3.** For $\phi\in C^\infty(M)$ let $u(t)=\cos(t\sqrt{P'})\phi=\sum_j\cos(t\sqrt{\mu'_j})\langle\phi,\varphi_j\rangle\varphi_j$. Then $u(t,x)=0$ whenever
$d(x,\operatorname{supp}\phi)>|t|$. Hence for $\phi,\chi_1\in C^\infty(M)$ with $d(\operatorname{supp}\phi,\operatorname{supp}\chi_1)>\tau$,
$\langle\cos(t\sqrt{P'})\phi,\chi_1\rangle=0$ for $|t|\le\tau$.

*Proof.* Since $\langle\phi,\varphi_j\rangle$ decays faster than any power of $\mu'_j$ and $\|\varphi_j\|_{C^k}$ grows polynomially (Lemma 2.2 below,
or Sobolev embedding), $u$ is $C^\infty$ in $(t,x)$ and solves $u_{tt}+P'u=0$, $u(0)=\phi$, $u_t(0)=0$; $u(-t)=u(t)$. Let $K=\operatorname{supp}\phi$,
$\rho(x)=d(x,K)$ (1-Lipschitz, $|\nabla\rho|\le1$ a.e.), $\Theta(r)=e^{-1/r}$ for $r>0$, $\Theta(r)=0$ for $r\le0$ (smooth, nondecreasing, $>0$ on
$(0,\infty)$), $e:=u_t^2+|\nabla u|^2+Wu^2\ge0$ and $E(t):=\frac12\int_M\Theta(\rho-t)\,e\,dV$ for $t\ge0$. Using $u_{tt}=\Delta u-Wu$ one gets
$\partial_te=2\operatorname{div}(u_t\nabla u)$; integrating by parts against the Lipschitz function $\Theta(\rho-t)$ on the closed manifold,
$$E'(t)=\int_M\Theta'(\rho-t)\Big[-\tfrac12e-u_t\langle\nabla\rho,\nabla u\rangle\Big]dV\le\int_M\Theta'(\rho-t)\Big[-\tfrac12(u_t^2+|\nabla u|^2)+|u_t||\nabla u|\Big]dV\le0,$$
since $\Theta'\ge0$ and $W\ge0$. As $e(\cdot,0)$ is supported in $K$, where $\Theta(\rho)=\Theta(0)=0$, $E(0)=0$; hence $E\equiv0$ on $[0,\infty)$, so $e=0$, and
(as $W\ge1$) $u=0$, wherever $\rho(x)>t$. The case $t<0$ follows from $u(-t)=u(t)$. $\square$

### 1.4 Finiteness of moments [Gass–Stecconi, arXiv:2305.17586, Theorem 1.6]

*Statement (verbatim in substance).* Let $p,d$ be positive integers, $M$ a smooth manifold of dimension $d$ and $f$ a Gaussian random
field from $M$ to $\mathbb R$ with a.s. $C^{p+1}$ sample paths. Assume that for every $x\in M$ there is a chart $\phi$ around $x$ such that the
Gaussian vector $(\partial^\alpha_\phi f(x))_{|\alpha|\le p}$ is non-degenerate. Then for every compact $K\subset M$, $\mathbb E[\#Z(\nabla f,K)^p]<\infty$
($Z(\nabla f,K)$ = critical points in $K$). Hypotheses checked in §3.2 with $p=2$.

### 1.5 A Bulinskaya-type lemma (proved here)

**Lemma 1.5.** Let $U\subset\mathbb R^d$ be open, $Q\subset U$ compact, $Z:U\to\mathbb R^{d'}$, $d'>d$, a random field with $C^1$ paths such that each
$Z(t)$, $t\in Q$, has a density bounded by $p_*$ on $B(0,1)$, uniformly in $t\in Q$. Then a.s. $Z$ has no zero in $Q$.
*Proof.* Choose $\varepsilon_0>0$ with $Q':=\{t:\operatorname{dist}(t,Q)\le\sqrt d\varepsilon_0\}\subset U$. For $\varepsilon\le\varepsilon_0$ the cubes $Q_i$ of the grid
$\varepsilon\mathbb Z^d$ meeting $Q$ number $\le C_Q\varepsilon^{-d}$, lie in $Q'$, and we pick $t_i\in Q\cap Q_i$. Fix $A>0$. On $\{\sup_{Q'}\|DZ\|\le A\}$, a zero of $Z$
in $Q_i$ forces $|Z(t_i)|\le A\sqrt d\varepsilon$ (mean value inequality on the convex $Q_i$), an event of probability $\le p_*|B(0,1)|(A\sqrt d\varepsilon)^{d'}$ once
$A\sqrt d\varepsilon\le1$. Summing over $i$, $P(Z\text{ has a zero in }Q)\le P(\sup_{Q'}\|DZ\|>A)+C_Qp_*|B(0,1)|(A\sqrt d)^{d'}\varepsilon^{d'-d}$. Let $\varepsilon\to0$ (as
$d'>d$), then $A\to\infty$ (paths are $C^1$, so the supremum is a.s. finite). $\square$

### 1.6 Elementary facts used without comment
(a) *Weierstrass:* polynomials are dense in $C([0,1])$. (b) If $\Sigma\ge\Sigma'\ge0$ (PSD order) then $\lambda_k(\Sigma)\ge\lambda_k(\Sigma')$ for all $k$ (Courant–Fischer),
so $\det\Sigma\ge\det\Sigma'$; and for a block covariance of $(J,Z)$ with $\Sigma'_{JJ}>0$, the Schur complement
$\mathfrak S(\Sigma)(A)=\min_c(e_A-c)^{\!\top}\Sigma(e_A-c)$ (the conditional variance of $\langle A,Z\rangle$ given $J$) is monotone:
$\mathfrak S(\Sigma)\ge\mathfrak S(\Sigma')$. (c) Schur test: a symmetric matrix has $\|G\|_{op}\le\max_i\sum_k|G_{ik}|$.

---

## 2. Analytic lemmas

**Lemma 2.1 (heat kernel).** Let $p_t$ be the heat kernel of $P'$.
(a) For all multi-indices $\alpha,\beta$ there is $C$ with $|\partial^\alpha_a\partial^\beta_b\,p_t(\exp_pa,\exp_qb)|\le Ct^{-m/2-(|\alpha|+|\beta|)/2}$ for all $p,q\in M$,
$|a|,|b|\le r_0$, $0<t\le1$.
(b) For fixed $\tau>0$, $R>0$, $l\ge0$: $\sup_{p\in M}\big\|T^{-m}p_{\tau/T^2}(\tilde E_p(u),\tilde E_p(v))-(4\pi\tau)^{-m/2}e^{-|u-v|^2/(4\tau s^2)}\big\|_{C^l(\bar B_R\times\bar B_R)}\to0$
as $T\to\infty$.

*Proof.* Fix $N>m/2+l/2$. The normal charts $(a,b)\mapsto(\exp_pa,\exp_qb)$, $|a|,|b|\le r_0$, have all derivatives bounded uniformly in $(p,q)$
(compactness), so the $C^l(M\times M)$ remainder bound of §1.2 gives $O(t^{N-m/2-l/2})$ for $\partial^\alpha_a\partial^\beta_b(p_t-k^N_t)$, $|\alpha|+|\beta|\le l$,
uniformly; for $t\in[t_0,1]$, $p_t$ is bounded in $C^l$. For the main term, $D(x,y):=d(x,y)^2$ is smooth on $\operatorname{supp}\vartheta(d^2)$, and its
first derivatives (in any of the charts) are $O(d)$ (e.g. $\nabla_xD=-2\exp_x^{-1}y$), its higher derivatives $O(1)$. A derivative of order $|\gamma|$ of
$e^{-D/4t}$ is a sum of terms with $i$ factors $O(d/t)$ and $j$ factors $O(1/t)$, $i+2j\le|\gamma|$, times $e^{-D/4t}$; since
$(d^2/t)^{i/2}e^{-d^2/4t}\le C_i$, each term is $O(t^{-(i+2j)/2})=O(t^{-|\gamma|/2})$ for $t\le1$. Hence $|\partial^\alpha_a\partial^\beta_bk^N_t|\le Ct^{-m/2-(|\alpha|+|\beta|)/2}$,
proving (a).
(b) Put $t=\tau/T^2$ and $D_p(a,b):=D(\exp_pa,\exp_pb)$. Since $D_p(a,a)=0$, $\nabla_bD_p(a,b)|_{b=a}=0$ and
$\nabla_b^2D_p(a,b)|_{b=a}=2(g_{ij}(\exp_pa))$ in normal coordinates, Taylor's formula with integral remainder gives
$D_p(a,b)=(b-a)^{\!\top}G_p(a,b)(b-a)$ with $G_p(a,b)=\int_0^1(1-\theta)\nabla_b^2D_p(a,a+\theta(b-a))\,d\theta$ smooth, uniformly in $p$, and $G_p(0,0)=I$.
So $T^2D_p(u/sT,v/sT)=s^{-2}(u-v)^{\!\top}G_p(u/sT,v/sT)(u-v)\to s^{-2}|u-v|^2$ in $C^l(\bar B_R\times\bar B_R)$, uniformly in $p$. Also
$\vartheta=1$, $\Phi_0\to1$, $j\to1$ and $t^i\Phi_i=O(T^{-2i})$ in $C^l$ in the variables $(u,v)$ (each $u$-derivative carries a factor $(sT)^{-1}$). Thus
$T^{-m}k^N_{\tau/T^2}(\tilde E_pu,\tilde E_pv)\to(4\pi\tau)^{-m/2}e^{-|u-v|^2/(4\tau s^2)}$ in $C^l$, uniformly in $p$. The remainder contributes, after the
rescaling $\partial_u=(sT)^{-1}\partial_a$, at most $T^{-m}T^{-l'}O((\tau/T^2)^{N-m/2-l'/2})=O(T^{-2N})$ to the $C^{l'}$ norm, $l'\le l$. $\square$

**Lemma 2.2 (spectral sums; upper bounds).** For every multi-index $\alpha$ there is $C_\alpha$ such that for all $p\in M$, $|a|\le r_0$:
(a) $\sum_je^{-t\mu'_j}|\partial^\alpha_a\varphi_j^{(p)}(a)|^2\le C_\alpha t^{-m/2-|\alpha|}$ for $0<t\le1$;
(b) $\sum_{j:\sqrt{\mu'_j}\le\lambda}|\partial^\alpha_a\varphi_j^{(p)}(a)|^2\le eC_\alpha\lambda^{m+2|\alpha|}$ for $\lambda\ge1$;
(c) for $k>(m+2|\alpha|)/2$, $\sum_j(1+\sqrt{\mu_j'}/T)^{-2k}|\partial^\alpha_a\varphi_j^{(p)}(a)|^2\le C_{\alpha,k}T^{m+2|\alpha|}$ for $T\ge1$;
(d) $|\partial^\alpha_a\partial^\beta_bK_T(\exp_pa,\exp_qb)|\le C_{\alpha,\beta}T^{m+|\alpha|+|\beta|}$ for $T\ge1$, all $p,q$, $|a|,|b|\le r_0$.

*Proof.* (a) Termwise differentiation of the $C^\infty$-convergent series: the left side is $\partial^\alpha_a\partial^\alpha_bp_t(\exp_pa,\exp_pb)|_{b=a}$; apply
Lemma 2.1(a). (b) Take $t=\lambda^{-2}$ in (a): $e^{-\mu'_j/\lambda^2}\ge e^{-1}$ when $\sqrt{\mu'_j}\le\lambda$. (c) With $S(\lambda)$ the sum in (b), the left side is at most
$S(T)+\sum_{n\ge0}(1+2^n)^{-2k}S(2^{n+1}T)\le eC_\alpha T^{m+2|\alpha|}\big(1+\sum_n2^{-2kn}2^{(n+1)(m+2|\alpha|)}\big)$. (d) For $j\in\Lambda_T$,
$\mu'_j\le T^2+C_0\le(1+C_0)T^2$; apply (b) with $\lambda=(1+C_0)^{1/2}T$ and Cauchy–Schwarz. $\square$

**Lemma 2.3 (off-diagonal decay of smooth cutoffs).** Let $F\in C_c^\infty((0,\infty))$. For all $N\ge0$ and multi-indices $\alpha,\beta$ there is $C$ such
that for all $T\ge1$, $p,q\in M$, $|a|,|b|\le r_0$, with $x=\exp_pa$, $y=\exp_qb$,
$$\big|\partial^\alpha_a\partial^\beta_b\,F(\sqrt{P'}/T)(x,y)\big|\le C\,T^{m+|\alpha|+|\beta|}\big(1+T\,d(x,y)\big)^{-N}.$$
*Proof.* Let $F_e(\lambda):=F(|\lambda|)\in C_c^\infty(\mathbb R)$ (even), so $\widehat{F_e}$ is an even Schwartz function and
$F(\lambda/T)=\frac1{2\pi}\int_{\mathbb R}T\widehat{F_e}(T\sigma)\cos(\sigma\lambda)\,d\sigma$ for $\lambda\ge0$. *Case $Td(x,y)\le1$:* by Cauchy–Schwarz,
$|\partial^\alpha_a\partial^\beta_bF(\sqrt{P'}/T)(x,y)|\le\|F\|_\infty\prod_{\gamma\in\{\alpha,\beta\}}(\sum_{\sqrt{\mu'_j}\le cT}|\partial^\gamma\varphi_j|^2)^{1/2}\le CT^{m+|\alpha|+|\beta|}$ by Lemma 2.2(b) with $\lambda=\max(1,cT)$
($c=\max\operatorname{supp}F$), and $(1+Td)^{-N}\ge2^{-N}$ here.
*Case $d:=d(x,y)\ge1/T$:* fix $\eta\in C_c^\infty(\mathbb R)$ even, $\eta=1$ on $[-\frac14,\frac14]$, $\operatorname{supp}\eta\subset[-\frac12,\frac12]$, and split
$F(\sqrt{P'}/T)=A+B$ with $A:=\frac1{2\pi}\int T\widehat{F_e}(T\sigma)\eta(\sigma/d)\cos(\sigma\sqrt{P'})\,d\sigma$ (a strongly convergent Bochner integral of
bounded operators) and $B=b(\sqrt{P'})$, $b(\lambda):=\frac1{2\pi}\int\widehat{F_e}(\sigma)(1-\eta(\sigma/(Td)))\cos(\sigma\lambda/T)\,d\sigma$. By Lemma 1.3,
$\langle A\phi,\chi_1\rangle=0$ whenever $d(\operatorname{supp}\phi,\operatorname{supp}\chi_1)>d/2$, so the distribution kernel of $A$ vanishes on the open set
$\{(x',y'):d(x',y')>d/2\}\ni(x,y)$. The factor $1-\eta(\sigma/Td)$ vanishes for $|\sigma|\le Td/4$ and its $\sigma$-derivatives are bounded (as $Td\ge1$).
Integrating by parts $2k$ times via $(\lambda/T)^{2k}\cos(\sigma\lambda/T)=(-\partial_\sigma^2)^k\cos(\sigma\lambda/T)$ gives, for every $N',k$,
$|b(\lambda)|\le C_{N',k}(Td)^{-N'}(1+\lambda/T)^{-2k}$ for $\lambda\ge0$. Hence $B$ has a $C^\infty$ kernel $\sum_jb(\sqrt{\mu'_j})\varphi_j(x')\varphi_j(y')$, which
equals $F(\sqrt{P'}/T)(x',y')$ near $(x,y)$ (both kernels are smooth there and define the same distribution). By Cauchy–Schwarz and
Lemma 2.2(c) with $2k>m+2\max(|\alpha|,|\beta|)$,
$|\partial^\alpha_a\partial^\beta_bF(\sqrt{P'}/T)(x,y)|\le C_{N',k}(Td)^{-N'}\prod_{\gamma\in\{\alpha,\beta\}}\big(\sum_j(1+\sqrt{\mu'_j}/T)^{-2k}|\partial^\gamma\varphi_j|^2\big)^{1/2}\le C(Td)^{-N'}T^{m+|\alpha|+|\beta|}.$
$\square$

*Remark.* Lemma 2.3 holds at **every** distance, in particular at antipodal-type points of Zoll manifolds, where the *sharp* kernel
$K_T$ is of size $T^{m-1}$ (V4). The refocusing of the wave group at times $\sigma\ge d$ is weighted by $T\widehat{F_e}(T\sigma)=O((T\sigma)^{-\infty})$;
the proof never needs to know where the wave group refocuses.

**Lemma 2.4 (local scaling limit of smooth cutoffs).** Let $F\in C_c([0,\infty))$. For every $R>0$ and $l\ge0$,
$$\sup_{p\in M}\Big\|T^{-m}F(\sqrt{P'}/T)(\tilde E_p(u),\tilde E_p(v))-k_F\big((u-v)/s\big)\Big\|_{C^l(\bar B_R\times\bar B_R)}\longrightarrow0\qquad(T\to\infty).$$
*Proof.* *Approximation.* Put $z=e^{-\lambda^2/2}\in(0,1]$ and $\Phi(z):=F(\sqrt{2\log(1/z)})/z$ for $z\in(0,1]$, $\Phi(0):=0$. As $F$ has compact support,
$\Phi$ vanishes near $0$ and is continuous on $[0,1]$. Given $\varepsilon>0$, Weierstrass gives a polynomial $r(z)=\sum_{k=0}^nr_kz^k$ with
$\sup_{[0,1]}|\Phi-r|\le\varepsilon$. Then $F_\varepsilon(\lambda):=\sum_kr_ke^{-(k+1)\lambda^2/2}$ satisfies $|F(\lambda)-F_\varepsilon(\lambda)|=z|\Phi(z)-r(z)|\le\varepsilon e^{-\lambda^2/2}$ for all
$\lambda\ge0$. *Main part.* $F_\varepsilon(\sqrt{P'}/T)(x,y)=\sum_kr_k\,p_{\tau_k/T^2}(x,y)$, $\tau_k=(k+1)/2$, so by Lemma 2.1(b) its rescaled kernel converges in
$C^l$, uniformly in $p$, to $\sum_kr_k(4\pi\tau_k)^{-m/2}e^{-|u-v|^2/(4\tau_ks^2)}=(2\pi)^{-m}\int F_\varepsilon(|\xi|)e^{i(u-v)\cdot\xi/s}d\xi=k_{F_\varepsilon}((u-v)/s)$.
*Error.* With $\delta F:=F-F_\varepsilon$, by Cauchy–Schwarz and Lemma 2.2(a) at $t=1/(2T^2)$,
$|T^{-m}\partial^\alpha_u\partial^\beta_v\,\delta F(\sqrt{P'}/T)(\tilde E_pu,\tilde E_pv)|\le T^{-m}(sT)^{-|\alpha|-|\beta|}\varepsilon\prod_{\gamma}\big(\sum_je^{-\mu'_j/2T^2}|\partial^\gamma\varphi_j^{(p)}|^2\big)^{1/2}\le C\varepsilon$, and
$|\partial^\alpha\partial^\beta k_{\delta F}((u-v)/s)|\le(2\pi)^{-m}\int\varepsilon e^{-|\xi|^2/2}|\xi|^{|\alpha|+|\beta|}d\xi\le C\varepsilon$. So the $\limsup$ of the left side is $\le C\varepsilon$
for every $\varepsilon$. $\square$

**Lemma 2.5 (comparison).** For $T\ge T_1$ and any finite family of linear functionals $\ell_1,\dots,\ell_n$ (finite combinations of derivatives at
points), $\big(\operatorname{Cov}(\ell_i(f_T),\ell_k(f_T))\big)_{ik}\ge\big(\operatorname{Cov}(\ell_i(g_T),\ell_k(g_T))\big)_{ik}$ in the PSD order. Hence the smallest eigenvalue,
the determinant and every Schur complement (conditional variance) for $f_T$ dominate those for $g_T$ (§1.6(b)).
*Proof.* For $c\in\mathbb R^n$ and $\ell=\sum c_i\ell_i$: $\operatorname{Var}\ell(f_T)=\sum_{j\in\Lambda_T}\ell(\varphi_j)^2\ge\sum_j\chi(\sqrt{\mu'_j}/T)^2\ell(\varphi_j)^2=\operatorname{Var}\ell(g_T)$, because
$0\le\chi\le1$ and $\chi(\sqrt{\mu'_j}/T)=0$ for $j\notin\Lambda_T$ when $T\ge T_1$. $\square$

**Lemma 2.6 (the limit field).** Let $G$ be the centred stationary Gaussian field on $\mathbb R^m$ with covariance $k(w):=k_\psi(w/s)=\int e^{iw\cdot\eta}d\mu(\eta)$,
$d\mu(\eta)=(s/2\pi)^m\psi(s|\eta|)d\eta$; the density of $\mu$ is positive on a non-empty open annulus $\mathcal O$.
(a) For every $n$, the jet $(\partial^\gamma G(0))_{|\gamma|\le n}$ is non-degenerate. In particular $\operatorname{Cov}(G(0),\nabla G(0))>0$, and
$\lambda_3^\infty:=\min_{|A|=1}\operatorname{Var}(\langle A,\nabla^2G(0)\rangle\mid G(0),\nabla G(0))>0$.
(b) For $w\ne0$, $\Gamma(w):=\operatorname{Cov}(G(0),\nabla G(0),G(w),\nabla G(w))$ is positive definite, and $\inf_{r_1\le|w|\le r_2}\det\Gamma(w)>0$ for $0<r_1<r_2<\infty$.
*Proof.* $\operatorname{Var}\sum_\gamma c_\gamma\partial^\gamma G(0)=\int|\sum_\gamma c_\gamma(i\eta)^\gamma|^2d\mu$, and a non-zero polynomial cannot vanish on the open set $\mathcal O$; this gives
(a) (the minimum defining $\lambda^\infty_3$ is a minimum over the unit sphere of $\operatorname{Sym}_m$ of a continuous positive function, the Schur complement of a
positive definite matrix). (b) If $\operatorname{Var}(aG(0)+b\cdot\nabla G(0)+cG(w)+d\cdot\nabla G(w))=0$ with $(a,b,c,d)$ real (this variance is $\int|\Psi|^2d\mu$), then
$\Psi(\eta):=a+ib\cdot\eta+e^{iw\cdot\eta}(c+id\cdot\eta)$ vanishes on $\mathcal O$, hence on $\mathbb R^m$ (real-analytic). If $B(\eta):=c+id\cdot\eta\not\equiv0$, pick
$\eta_1$ with $B(\eta_1)\ne0$ and put $\omega=w/|w|$; on the line $\eta=\eta_1+t\omega$, $e^{iw\cdot\eta_1}e^{i|w|t}=-(a+ib\cdot\eta)/B(\eta)$ for all but at most one $t$.
The right side is a rational function of $t$ and has a limit in $\mathbb C\cup\{\infty\}$ as $t\to+\infty$, while $e^{i|w|t}$ has none: contradiction. So
$c=d=0$, and then $a+ib\cdot\eta\equiv0$ gives $a=b=0$. Continuity of $\Gamma$ and compactness of the annulus give the infimum. $\square$

**Lemma 2.7 (volume and packing).** There are $0<c_{vol}\le C_{vol}$ such that for $T\ge1$, $x\in M$: $\operatorname{vol}_T(B_T(x,R))\le C_{vol}R^m$ for all $R>0$,
and $\operatorname{vol}_T(B_T(x,R))\ge c_{vol}R^m$ for $R\le r_0sT$. Hence, if $\{p_k\}$ is $\rho$-separated in $M_T$ with $1\le\rho\le2r_0sT$, then for every $x\in M$
and $R>0$, $\#\{k:d_T(x,p_k)<R\}\le C_{vol}(R+\rho/2)^m/(c_{vol}(\rho/2)^m)\le C_{vol}c_{vol}^{-1}(1+2R)^m$.
*Proof.* $\operatorname{vol}_T(B_T(x,R))=(sT)^m\operatorname{vol}_g(B_g(x,R/sT))$; $B_g(x,r)=\exp_x(B(0,r))$ for $r\le2r_0$ with Jacobian in $[2^{-m},2^m]$, and
$\operatorname{vol}_g(B_g(x,r))\le\operatorname{vol}_g(M)\le(\operatorname{vol}_g(M)/r_0^m)r^m$ for $r>r_0$. For the count: the balls $B_T(p_k,\rho/2)$ with $d_T(x,p_k)<R$ are disjoint and lie in
$B_T(x,R+\rho/2)$. $\square$

---

## 3. Proof of V1

We apply Theorem C with $\mathcal L=[T_*,\infty)$, $L=T$, $M_L=M_T=(M,s^2T^2g)$, $f_L=F_T=T^{-m/2}f_T=\sum_{j\in\Lambda_T}\xi_jY_j$, $Y_j=T^{-m/2}\varphi_j$, the charts $E_p$ of §0,
and $T_*$ large (each step below may enlarge it; all thresholds depend only on $(M,g,V,\alpha)$, the fixed choice of $\chi$, and $s$).
$\Lambda_T\ne\emptyset$ for large $T$, because $T^{-m}\kappa_T(p,p)\to k_\psi(0)>0$ by Lemma 2.4 and $\kappa_T$ is built from $\varphi_j$, $j\in\Lambda_T$.
Write $G_T:=T^{-m/2}g_T$; its covariance in the charts is $T^{-m}\kappa_T(\tilde E_p u,\tilde E_qu')$.

### 3.1 Choice of $s$ and the bump profile
Put $\beta:=1/k_\psi(0)$ (note $k_\psi(0)=(2\pi)^{-m}\int\psi(|\xi|)d\xi>0$). As $\beta k_\psi$ is continuous with $\beta k_\psi(0)=1$, fix $s\ge1$ such that
$|\beta k_\psi(w)-1|\le\frac14$ for $|w|\le3/s$. For $p\in M$ let $\varphi_{[p]}:=\beta T^{-m}\kappa_T(p,\cdot)=\beta T^{-m}\sum_j\psi(\sqrt{\mu'_j}/T)\varphi_j(p)\varphi_j\in H_T$ ($T\ge T_1$).
By Lemma 2.4 ($F=\psi$, $u=0$, $l=3$, $R=3$), $\Phi_{[p]}(v):=\varphi_{[p]}(E_pv)=\beta T^{-m}\kappa_T(\tilde E_p0,\tilde E_pv)\to\beta k_\psi(v/s)$ in $C^3(\bar B(0,3))$, uniformly in $p$.
Hence for $T\ge T_*$: $\Phi_{[p]}\ge1-\frac14-\frac18\ge\frac12$ on $\bar B(0,2)$ and $\|\Phi_{[p]}\|_{C^3(\bar B(0,3))}\le\|\beta k_\psi(\cdot/s)\|_{C^3}+1=:C_\Phi$.

### 3.2 (H0): charts, regular value, and $\mathbb E N^2<\infty$
*Charts:* §0 ($E_p$ is the restriction of the diffeomorphism $\exp_p$, rescaled, to $B(0,4)$; $T\ge T_2$).

*Regular value a.s.* Fix $p\in M$ and put $Z_p(a):=(f_T(\exp_pa),\nabla_af_T(\exp_pa))\in\mathbb R^{m+1}$ for $|a|<2r_0$ ($C^\infty$ paths). For $|a|\le r_0$, the vector $Z_p(a)$ is an
invertible linear image of $J_x(0)=(F_T(x),\nabla(F_T\circ E_x)(0))$, $x=\exp_pa$ (chain rule through the transition map $\tilde E_x^{-1}\circ\exp_p$, a local
diffeomorphism), and $\operatorname{Cov}J_x(0)\ge\lambda_1I$ by (H1) below; so $\Sigma_p(a)=\operatorname{Cov}Z_p(a)$ is continuous and non-degenerate on $\bar B(0,r_0)$,
$\inf_{|a|\le r_0}\det\Sigma_p(a)>0$, and the densities of $Z_p(a)$ are bounded uniformly. Lemma 1.5 ($d=m$, $d'=m+1$) shows that a.s. $Z_p$ has no zero in
$\bar B(0,r_0)$. Covering $M$ by finitely many $\exp_p(B(0,r_0))$: **a.s. $0$ is a regular value of $f_T$** for $T\ge T_*$ (this is the first half of V3).

*$\mathbb E N^2<\infty$.* (i) *Gass–Stecconi, hypotheses with $p=2$:* $f_T$ is a finite sum of smooth functions, so its paths are $C^3$. For every $x\in M$ the
2-jet $(\partial^\gamma_af_T^{(x)}(0))_{|\gamma|\le2}$ in the normal chart at $x$ is non-degenerate: by Lemma 2.5 its covariance dominates that of the 2-jet of $g_T$,
which after the diagonal rescaling $\partial_a^\gamma=(sT)^{|\gamma|}\partial^\gamma_u$ and multiplication by $T^{-m}$ is the 2-jet covariance of $G_T\circ\tilde E_x$ at $0$; by
Lemma 2.4 ($l=4$) this converges, uniformly in $x$, to the 2-jet covariance of $G$ at $0$, which is positive definite (Lemma 2.6(a), $n=2$). Hence for
$T\ge T_*$ all hypotheses hold and $\mathbb E[\#\operatorname{Crit}(f_T)^2]<\infty$ ($K=M$).
(ii) *Comparison $N\le\#\mathrm{Crit}+b_1$.* On the full-measure event where $0$ is a regular value: if $Z(f_T)=\emptyset$, $N=0$. Otherwise every nodal domain
$D$ has $\partial D\ne\emptyset$ (if $\partial D=\emptyset$ then $D$ is open and closed, so $D=M$ by connectedness, contradicting $Z\ne\emptyset$), $\partial D\subset Z$, and
$|f_T|>0$ on $D$; so $|f_T|$ attains its maximum over the compact $\bar D$ at an interior point, a critical point of $f_T$. Disjoint domains give distinct
critical points, so $\Omega(f_T)\le\#\mathrm{Crit}(f_T)$, and by V2 (§4, independent of this section) $N(f_T)\le\Omega(f_T)-1+b_1\le\#\mathrm{Crit}(f_T)+b_1$.
Therefore $\mathbb EN(f_T)^2\le2\mathbb E\#\mathrm{Crit}(f_T)^2+2b_1^2<\infty$.

### 3.3 (H1)
By Lemma 2.5, $\operatorname{Cov}J_p(v)\ge\operatorname{Cov}J^{G}_p(v)$, $J^G_p(v):=(G_T(E_pv),\nabla(G_T\circ E_p)(v))$, whose entries are derivatives of order $\le1$ in each variable of
$T^{-m}\kappa_T(\tilde E_pu,\tilde E_pu')$ at $u=u'=v$. By Lemma 2.4 ($R=3$, $l=2$) they converge, uniformly in $p$ and $|v|\le2$, to those of
$\Sigma^\infty_1:=\operatorname{Cov}(G(0),\nabla G(0))$ (the limit kernel $k(u-u')$ is stationary), and $\Sigma^\infty_1>0$ by Lemma 2.6(a). So (H1) holds with
$\lambda_1:=\frac12\lambda_{\min}(\Sigma_1^\infty)$ for $T\ge T_*$; the same argument gives $\operatorname{Cov}J^G_p(v)\ge\lambda_1I$, used in §3.6.

### 3.4 (H2)
$\mathbb E F_p(v)F_p(w)=T^{-m}K_T(\tilde E_pv,\tilde E_pw)$ and $\partial_v=(sT)^{-1}\partial_a$, so by Lemma 2.2(d) (with $q=p$, $|v|/sT,|w|/sT\le r_0$),
$|\partial^\alpha_v\partial^\beta_w\mathbb EF_p(v)F_p(w)|\le T^{-m}(sT)^{-|\alpha|-|\beta|}C_{\alpha,\beta}T^{m+|\alpha|+|\beta|}\le C_{\alpha,\beta}$. Take $\Lambda_1:=\max_{|\alpha|,|\beta|\le m+4}C_{\alpha,\beta}$.

### 3.5 (H3)
The conditional variance $\operatorname{Var}(\langle A,\nabla^2F_p(v)\rangle\mid J_p(v))$ is the Schur complement of the $J$-block in the covariance of
$(J_p(v),\nabla^2F_p(v))$, evaluated at $A$; by Lemma 2.5 and §1.6(b) it dominates the same quantity for $G_T$. For $G_T$ the full $2$-jet covariance converges,
uniformly in $p$ and $|v|\le2$ (Lemma 2.4, $l=4$), to the $2$-jet covariance of $G$ at $0$, positive definite by Lemma 2.6(a). The Schur complement is continuous
on the set of matrices with invertible $J$-block, so the quadratic forms $A\mapsto\operatorname{Var}(\langle A,\nabla^2G_T\circ E_p(v)\rangle\mid J^G_p(v))$ converge uniformly on
$\{|A|=1\}$ to $A\mapsto\operatorname{Var}(\langle A,\nabla^2G(0)\rangle\mid G(0),\nabla G(0))\ge\lambda^\infty_3$. So (H3) holds with $\lambda_3:=\frac12\lambda^\infty_3$ for $T\ge T_*$.

### 3.6 (H4): two-point non-degeneracy at all distances $\ge r$ (antipodal points included)
Let $r\in(0,1]$, $|v|,|w|\le2$, $x=E_p(v)$, $y=E_q(w)$, $\delta:=d_T(x,y)\ge r$. By Lemma 2.5, $\det\operatorname{Cov}(J_p(v),J_q(w))\ge\det\operatorname{Cov}(J^G_p(v),J^G_q(w))$.

*Recentring.* Let $\tilde J_x:=(G_T(x),\nabla(G_T\circ\tilde E_x)(0))$. By the chain rule $J^G_p(v)=\operatorname{diag}(1,M^{\!\top})\tilde J_x$ with $M=d(\tilde E_x^{-1}\circ E_p)(v)$;
since $d\tilde E_x(0)$ is an isometry onto $(T_xM,g_T)$ and $|dE_p(v)\eta|_{g_T}\in[\frac12|\eta|,2|\eta|]$, $|\det M|\ge2^{-m}$. Likewise for $y$. Hence
$\det\operatorname{Cov}(J^G_p(v),J^G_q(w))\ge2^{-4m}\det\Gamma_T(x,y)$, $\Gamma_T(x,y):=\operatorname{Cov}(\tilde J_x,\tilde J_y)$, and it suffices to bound $\det\Gamma_T(x,y)$ below for
$\delta\ge r$.

*Far range.* Write $\Gamma_T=\begin{pmatrix}A_x&B\\B^{\!\top}&A_y\end{pmatrix}$. By §3.3, $A_x,A_y\ge\lambda_1I$. The entries of $B$ are derivatives of order $\le1$ in each
variable of $T^{-m}\kappa_T(\exp_xa,\exp_yb)$ at $a=b=0$, times $(sT)^{-|\alpha|-|\beta|}$; by Lemma 2.3 ($F=\psi$, $N=1$) they are $\le C(1+Td_g(x,y))^{-1}=C(1+\delta/s)^{-1}\le Cs/\delta$,
for **all** $x,y\in M$, whatever the geometry of the pair. Thus $\|B\|_{op}\le C_1/\delta$ and $\lambda_{\min}(\Gamma_T)\ge\lambda_1-C_1/\delta\ge\lambda_1/2$ for
$\delta\ge R_0:=\max(1,2C_1/\lambda_1)$, so $\det\Gamma_T\ge(\lambda_1/2)^{2m+2}$ there. This covers antipodal points of the round sphere, and conjugate or
self-focal points of any metric: the smoothed kernel $\kappa_T$ is $O(T^{m}(Td)^{-\infty})$ there, although the sharp $K_T$ need not be small (V4: on $\mathbb S^2$,
$|K_T(x,-x)|\asymp T=T^{m-1}$).

*Middle range $r\le\delta\le R_0$* (for $T$ with $R_0<r_0sT$). Write $y=\tilde E_x(w_0)$ with $|w_0|=\delta$ (normal coordinates). By the chain rule
$\tilde J_y=\operatorname{diag}(1,N_0^{\!\top})\big(G_T\circ\tilde E_x(w_0),\nabla(G_T\circ\tilde E_x)(w_0)\big)$, $N_0=d(\tilde E_x^{-1}\circ\tilde E_y)(0)$, $|\det N_0|\ge2^{-m}$. So
$\det\Gamma_T(x,y)\ge2^{-2m}\det\operatorname{Cov}\big(J^{G_T\circ\tilde E_x}(0),J^{G_T\circ\tilde E_x}(w_0)\big)$, and the latter matrix consists of derivatives of order $\le1$ in each
variable of $T^{-m}\kappa_T(\tilde E_xu,\tilde E_xu')$ at points of $\{0,w_0\}^2\subset\bar B_{R_0}^2$. By Lemma 2.4 ($R=R_0$, $l=2$) it converges, uniformly in $x$ and
$|w_0|\le R_0$, to $\Gamma(w_0)$ of Lemma 2.6(b), and $\gamma(r):=\inf_{r\le|w_0|\le R_0}\det\Gamma(w_0)>0$. So for $T\ge T(r)$, $\det\Gamma_T(x,y)\ge2^{-2m}\gamma(r)/2$.

Together: (H4) holds with $c(r):=2^{-4m}\min\{(\lambda_1/2)^{2m+2},2^{-2m-1}\gamma(r)\}$ and $L(r):=\max(T_*,T(r))$.

### 3.7 (H5): bumps
Let $\rho_0:=6$, $\rho\ge\rho_0$, $T\ge T_*$ with $\rho\le2r_0sT$, and let $\{p_1,\dots,p_J\}$ be a maximal $\rho$-separated subset of $M_T$. Put $\varphi_k:=\varphi_{[p_k]}$ (§3.1).
- *Count.* By maximality the balls $B_T(p_k,\rho)$ cover $M_T$, so $\operatorname{vol}(M_T)\le JC_{vol}\rho^m$: $J\ge c_J(\rho)\operatorname{vol}(M_T)$, $c_J(\rho):=(C_{vol}\rho^m)^{-1}$.
- *(i)* is §3.1.
- *(ii) Gram matrix.* $\langle\varphi_i,\varphi_k\rangle_H=T^m\beta^2T^{-2m}\int_M\kappa_T(p_i,z)\kappa_T(p_k,z)dV_g(z)=\beta^2T^{-m}(\psi^2)(\sqrt{P'}/T)(p_i,p_k)$, and
  $\psi^2\in C_c^\infty((0,\infty))$. Lemma 2.3 ($N=m+1$) gives $|G_{ik}|\le C(1+d_T(p_i,p_k)/s)^{-m-1}$. By Lemma 2.7 at most $C(1+2^{n+1})^m$ indices $k$ have
  $d_T(p_i,p_k)<2^{n+1}$, and only $k=i$ has $d_T<1$; so $\sum_k|G_{ik}|\le C\big(1+\sum_{n\ge0}2^{(n+2)m}(1+2^n/s)^{-m-1}\big)=:C_G<\infty$, and §1.6(c) gives $\|G\|_{op}\le C_G$.
- *(iii)* For $q\in M$, $|v|\le1$, $E_q(v)=x$, $|\alpha|\le2$: $\partial^\alpha_v\varphi_k^q(v)=\beta T^{-m}(sT)^{-|\alpha|}\partial^\alpha_b\kappa_T(p_k,\exp_qb)|_{b=v/sT}$, so by Lemma 2.3
  ($N=m+1$), $\|\varphi_k\|_{[x]}\le C(1+d_T(p_k,x)/s)^{-m-1}$, and summing over $k$ with Lemma 2.7 (counting around $x$) gives $\sum_k\|\varphi_k\|_{[x]}\le C_s$.
  Also $\int_{M_T}|\varphi_k|dV_T=(sT)^m\beta T^{-m}\int_M|\kappa_T(p_k,z)|dV_g\le Cs^m\,T^m\int_M(1+Td_g(p_k,z))^{-m-1}dV_g(z)\le C_s$, by splitting $M$ into the shells
  $2^{n-1}\le Td_g<2^n$ and using $\operatorname{vol}_g(B_g(p,r))\le Cr^m$.
- *(iv)* For $i\ne k$, $|v|\le3$: $d_T(p_i,E_{p_i}v)=|v|\le3\le\frac12d_T(p_i,p_k)$, so $d_T(p_k,E_{p_i}v)\ge\frac12d_T(p_i,p_k)$. Lemma 2.3 ($N=m+2$, derivatives of order
  $\le3$) gives $\|\varphi_k^{p_i}\|_{C^3(\bar B(0,3))}\le C(1+d_T(p_i,p_k)/2s)^{-m-2}$, and with Lemma 2.7,
  $\sum_{k\ne i}\|\varphi_k^{p_i}\|_{C^3}\le C\sum_{n:2^{n+1}\ge\rho}2^{(n+2)m}(2^n/2s)^{-m-2}\le C(s)\rho^{-2}=:\varepsilon(\rho)\to0$.

All constants are uniform in the points and in $T$. Hence $L_5(\rho):=\max(T_*,\rho/(2r_0s))$ works.

### 3.8 Conclusion
(H0)–(H5) hold, so Theorem C gives, for $T\ge L_*$,
$$\operatorname{Var}N(f_T)=\operatorname{Var}N(F_T)\ge c_*c_J(\rho_*)\operatorname{vol}(M_T)=c_*c_J(\rho_*)s^m\operatorname{vol}_g(M)\,T^m.$$
The constants depend only on $(M,g,V,\alpha)$: $\chi$ (hence $s$) is fixed once $\alpha$ is, e.g. $a=\alpha+\frac{1-\alpha}3$, $b=\alpha+\frac{2(1-\alpha)}3$ and a fixed bump
rescaled to $(a,b)$. **V1 is VALID.**

*What was not used.* No sharp local Weyl law, no Canzani–Hanin scaling limit of the sharp kernel $K_T$, and no information about $K_T$ off the diagonal:
the sharp ensemble enters only through Lemma 2.5 (monotonicity, for lower bounds) and Lemma 2.2(d) (a crude upper bound, for (H2)). In particular nothing
depends on the dynamics of the geodesic flow, and the argument covers Zoll manifolds such as the round sphere.

---

## 4. Proof of V2

**Claim.** Let $(M,g)$ be closed and connected, $f\in C^\infty(M)$ with $0$ a regular value, $Z=f^{-1}(0)$, $N$ = number of components of $Z$, $\Omega$ = number of
components of $M\setminus Z$, $b_1=\dim_{\mathbb F_2}H_1(M;\mathbb F_2)<\infty$. Then $\Omega-1\le N\le\Omega-1+b_1$.

*Proof.* If $Z=\emptyset$: $N=0$, $\Omega=1$. Let $Z\ne\emptyset$; $Z$ is a compact embedded hypersurface, so $N<\infty$. On the open set $\{\nabla f\ne0\}\supset Z$ let
$X:=\nabla f/|\nabla f|^2$ with local flow $\Phi_t$; $Xf=1$, so $f(\Phi_t(z))=t$. For small $\varepsilon>0$, $\Psi:Z\times(-\varepsilon,\varepsilon)\to M$, $\Psi(z,t)=\Phi_t(z)$, is a
diffeomorphism onto an open neighbourhood $U$ of $Z$ ($\Psi$ is injective since $t=f(\Psi(z,t))$ and $\Phi_t$ is injective; it is a local diffeomorphism at
$t=0$ since $X$ is transversal to $TZ$; injective local diffeomorphisms are diffeomorphisms onto open images; $\varepsilon$ small by compactness of $Z$). Hence
$U$ has $N$ components, $U\setminus Z=\Psi(Z\times((-\varepsilon,0)\cup(0,\varepsilon)))$ has $2N$ components, $U\cap(M\setminus Z)=U\setminus Z$ and $U\cup(M\setminus Z)=M$. Each
component $D$ of $M\setminus Z$ has $\emptyset\ne\partial D\subset Z$ (as in §3.2), so $D$ meets $U\setminus Z$ and contains one of its components; thus $\Omega\le2N<\infty$.
The Mayer–Vietoris sequence of the open cover $\{U,M\setminus Z\}$ with $\mathbb F_2$ coefficients ends with
$$H_1(M)\xrightarrow{\ \partial\ }H_0(U\setminus Z)\xrightarrow{\ i\ }H_0(U)\oplus H_0(M\setminus Z)\xrightarrow{\ j\ }H_0(M)\to0,$$
with dimensions $b_1$, $2N$, $N+\Omega$, $1$ ($M$ connected). Exactness: $\dim\operatorname{im}i=N+\Omega-1$, so $\dim\operatorname{im}\partial=\dim\ker i=2N-(N+\Omega-1)=N-\Omega+1$, and
$0\le\dim\operatorname{im}\partial\le b_1$. $\square$ **V2 is VALID.** (Examples: on $\mathbb S^m$, $b_1=0$ and $N=\Omega-1$ always; on the flat $\mathbb T^2$, $f=\cos x_1$
has $N=\Omega=2$, so $N-\Omega+1=1$.)

---

## 5. Proof of V3

*Regular value.* Proved in §3.2: for $T\ge T_*$, a.s. $0$ is a regular value of $f_T$ (Lemma 1.5 applied to $(f_T,\nabla f_T)$ in finitely many normal charts,
using (H1)).

*Variance.* On that full-measure event put $D:=N(f_T)+1-\Omega(f_T)$; by V2, $0\le D\le b_1$, so $\operatorname{Var}D\le b_1^2/4$. Also $\Omega\le N+1$, so $\mathbb E\Omega^2<\infty$
by §3.2. By the triangle inequality in $L^2$, $\sqrt{\operatorname{Var}\Omega}=\|(N-\mathbb EN)-(D-\mathbb ED)\|_2\ge\sqrt{\operatorname{Var}N}-b_1/2$. With V1, for $T\ge T_0':=\max(T_0,(b_1^2/c)^{1/m})$,
$\sqrt{cT^m}\ge b_1$, hence $\sqrt{\operatorname{Var}\Omega}\ge\frac12\sqrt{cT^m}$, i.e. $\operatorname{Var}\Omega(f_T)\ge\frac c4T^m=:c'T^m$. $\square$ **V3 is VALID.**

---

## 6. Proof of V4

Round $\mathbb S^2$, $V$ constant, so the eigenspaces are the spaces $\mathcal H_l$ of spherical harmonics of degree $l$ ($\dim\mathcal H_l=2l+1$), and the band is
$\bigoplus_{l_0\le l\le l_1}\mathcal H_l$. By the addition theorem, $\sum_{Y\in\text{ONB}(\mathcal H_l)}Y(x)Y(y)=\frac{2l+1}{4\pi}P_l(\langle x,y\rangle)$, so
$K(x,y)=\frac1{4\pi}\sum_{l=l_0}^{l_1}(2l+1)P_l(\langle x,y\rangle)$, with $P_l(1)=1$, $P_l(-1)=(-1)^l$. Hence
$4\pi K(x,x)=\sum_{l_0}^{l_1}(2l+1)=(l_1+1)^2-l_0^2=(l_1+1-l_0)(l_1+1+l_0)$. With $S(n):=\sum_{l=0}^n(-1)^l(2l+1)$, $S(-1):=0$: $S(n)=(-1)^n(n+1)$ (induction:
$S(n-1)+(-1)^n(2n+1)=(-1)^{n-1}n+(-1)^n(2n+1)=(-1)^n(n+1)$). So
$$4\pi K(x,-x)=S(l_1)-S(l_0-1)=(-1)^{l_1}(l_1+1)+(-1)^{l_0}l_0=\begin{cases}(-1)^{l_1}(l_1+1+l_0),&l_0\equiv l_1\ (2),\\(-1)^{l_1}(l_1+1-l_0),&l_0\not\equiv l_1\ (2),\end{cases}$$
and dividing, $K(x,-x)/K(x,x)=(-1)^{l_1}/(l_1+1-l_0)$, resp. $(-1)^{l_1}/(l_1+1+l_0)$. For the band $\alpha^2T^2\le l(l+1)+V\le T^2$ with $\alpha<1$:
$l_1=T+O(1)$, $l_0=\alpha T+O(1)$, so $|K(x,-x)|\ge(l_1+1-l_0)/4\pi\ge\frac{1-\alpha}{8\pi}T$ and $|K(x,-x)|\le(l_1+1+l_0)/4\pi\le\frac T\pi$ for $T$ large: the antipodal
kernel is of exact order $T=T^{m-1}$, not $o(T)$. (In normalized form the correlation is $\asymp\pm1/T$.) $\square$ **V4 is VALID.** Exact-arithmetic check in §8.

*Relevance.* The normalized antipodal correlation $\asymp1/T$ means the sharp kernel's off-diagonal decay is not uniform: at distance $\pi$ it is
$T^{m-1}$, whereas a kernel decaying like $(1+Td)^{-N}$ would be $O(T^{m-N})$. For general $(M,g)$ nothing like Lemma 2.3 holds for $K_T$, which is why
§3 never uses off-diagonal information about $K_T$: by Lemma 2.5 all two-point *lower* bounds are inherited from the smoothed ensemble.

---

## 7. V5 — literature check

**Verdict: VALID as stated, with the caveat in §7.2.** No published lower bound $\operatorname{Var}N\ge cT^m$ was found for these ensembles on any closed
manifold. No published bound $\ge T^\sigma$ was found on a general $(M,g,V)$, in any dimension. The one positive-power bound that applies to some band-limited ensemble is
NS20 on the round $\mathbb S^2$ with $V$ constant. It is implicit (not stated in NS20) and is checked in §7.2.

### 7.1 What each work gives (primary texts read in `/tmp`)
- **NS20** (Nazarov–Sodin, *Fluctuations in the number of nodal domains*, J. Math. Phys. 61 (2020) 123302; arXiv:2006.07730). Setting: $f_L$ Gaussian on
  $\mathbb S^2(L)$ (radius $L$), $\mathbb Ef_L^2=1$, distribution **invariant under the isometries of the sphere**, $K_L(x,y)=k_L(d_L(x,y))$. *Regular* means
  (1) $K_L\in C^{3+\nu,3+\nu}$ with bounds uniform in $L$, and (2) $|k_L(d)|\lesssim(1+d)^{-\gamma}$ for $0\le d\le\pi L$, for some $\gamma>0$. **Theorem:** for a regular
  ensemble there is $\sigma>0$ with $\operatorname{Var}N(f_L)\ge L^\sigma$ for $L\ge L_0$. The authors note that single-degree spherical harmonics are *not* regular
  (antipodal symmetry, so (2) holds only for $d\le(\pi-\varepsilon)L$) and treat them in their §14 via $\mathbb{RP}^2$. Only $\mathbb S^2$ and only isometry-invariant
  ensembles are covered; $\sigma$ is not quantified. Nothing for $m\ge3$ and nothing for non-isotropic manifolds.
- **Sarnak–Wigman** (arXiv:1510.08500, *Topologies of nodal sets of random band limited functions*): law of large numbers for the counts of components
  by topological type and nesting, for band-limited ensembles on general closed manifolds. The word "variance" appears only for the Gaussian
  coefficients; no fluctuation lower bound.
- **Canzani–Hanin** arXiv:1411.0658 (scaling limit of the spectral projector and remainder in the pointwise Weyl law) and arXiv:1602.00730 ($C^\infty$
  scaling asymptotics of the spectral projector): kernel asymptotics only. arXiv:1610.09438 (*Local universality for zeros and critical points of
  monochromatic random waves*), Theorem 1: under isotropic scaling and short-range correlations, $\operatorname{Var}(\lambda^{-1}Z_\lambda(\psi))=O(\lambda^{-(n-1)/2})$ and
  $\operatorname{Var}(\lambda^{-n}\mathrm{Crit}_\lambda(\psi))=O(\lambda^{-(n-1)/2})$. These are **upper** bounds for nodal volume and critical points, not component counts.
- **Wigman's survey** (arXiv:2206.10020, J. Appl. Comput. Topol. 2023): treats component counts as nonlocal and focuses on local quantities. It states
  that no nontrivial lower bound for the nodal volume variance on general manifolds was known, and gives no lower bound for component counts.
- **Stecconi–Todino** (arXiv:2607.09946, 2026, *Statistics on Yau's conjecture: variance asymptotics*): $\operatorname{Var}$ of the normalized **nodal volume** is
  $\Theta(\ell^{-n})$ for every non-monochromatic window on any compact manifold. Volume, not components; it does not touch V5.
- **Others found and checked by abstract or text:**
  - Lakshmi Priya (arXiv:2012.10302): exponential concentration, i.e. upper bounds on fluctuations of component counts, for MRW, ARW and RSH.
  - Rozenshein / Nazarov–Sodin (arXiv:1507.02017, NS16): laws of large numbers.
  - Beliaev–McAuley–Muirhead (arXiv:1908.10708, PMP 2022): lower bounds for fluctuations of component counts of planar stationary fields and of the
    random plane wave. These are in growing planar domains, and for the random plane wave only at non-zero levels; not band-limited ensembles on
    closed manifolds.
  - Stecconi–Todino arXiv:2505.22350 and arXiv:2501.07356: chaos expansions and spectral criteria for nodal volume and critical points.
  - arXiv:2302.01156, arXiv:2406.09659, arXiv:1910.14622, arXiv:1801.06999, arXiv:1707.00766: nodal length, excursion sets, and expectations.

  None gives a lower bound for $\operatorname{Var}N$.
- *Search-engine summaries were unreliable.* Two automatically generated summaries asserted that NS20 holds "for band-limited random functions on a
  compact manifold" or "on a compact Riemannian surface", and one attributed NS20 to other authors. The primary text (quoted above) is restricted to
  isometry-invariant ensembles on $\mathbb S^2$.

### 7.2 Caveat: NS20 does apply to band-limited ensembles on the round $\mathbb S^2$ (my check)
Let $V\equiv v_0$ be constant on the round $\mathbb S^2$; the band is $l_0\le l\le l_1$ with $l_1=T+O(1)$, $l_0=\alpha T+O(1)$, $\alpha<1$. Put $f_L(x):=f_T(x/T)/\sqrt{K(0)}$ on
$\mathbb S^2(L)$, $L=T$ (so $N$ is unchanged). Its covariance is isometry-invariant with
$k_L(d)=\kappa(d/L)/\kappa(0)$, where $\kappa(\theta)=\frac1{4\pi}\sum_{l_0}^{l_1}(2l+1)P_l(\cos\theta)$.
- *(1)* $\partial_d^j=L^{-j}\partial_\theta^j$, and the derivatives of order $\le j$ of the kernel are $O(T^{2+j})$ (Lemma 2.2(d), or Markov's inequality for Legendre
  sums). With $\kappa(0)\asymp T^2$, all derivatives of $k_L$ are bounded uniformly in $L$, so $C^{3+\nu,3+\nu}$ holds uniformly.
- *(2)* By Szegő (4.5.3), $\sum_{k=0}^n(2k+1)P_k=(n+1)P_n^{(1,0)}$, so $4\pi\kappa(\theta)=(l_1+1)P^{(1,0)}_{l_1}(\cos\theta)-l_0P^{(1,0)}_{l_0-1}(\cos\theta)$. Szegő Theorem 7.32.2 gives:
  - for $\theta\le\pi/2$: $|P_n^{(1,0)}(\cos\theta)|\le C\min(n+1,\ n^{-1/2}\theta^{-3/2})$;
  - for $\theta\ge\pi/2$, via $P_n^{(1,0)}(-x)=(-1)^nP_n^{(0,1)}(x)$: $|P_n^{(1,0)}(\cos\theta)|\le C$.

  Hence $|k_L(d)|\le C\min(1,(T\theta)^{-3/2})$ for $\theta\le\pi/2$ and $\le C/T$ for $\theta\ge\pi/2$, i.e. $|k_L(d)|\lesssim(1+d)^{-1}$ on $[0,\pi L]$. So (2) holds with
  $\gamma=1$. At $\theta=\pi$ this matches V4: $|k_L(\pi L)|\asymp1/T$, which is small, unlike single-degree harmonics where $|k|=1$ there.

So NS20's Theorem yields $\operatorname{Var}N(f_T)\ge T^\sigma$ for these ensembles ($m=2$, $\alpha<1$). The decay formula is checked numerically in §8. Consequently:
- "no positive power was known for any band-limited ensemble" would be **false**: the round $\mathbb S^2$ with constant $V$ is a counterexample, implicitly;
- V5 as worded ("on a general closed manifold (any $V$), for any $m\ge2$") is **correct**, and the order $T^m$ is new in every case including $\mathbb S^2$.

### 7.3 Searches done
- Web searches (this run), on these topics:
  1. variance of the number of nodal domains or components for band-limited random functions on manifolds;
  2. recent work on fluctuations of nodal counts;
  3. Sarnak–Wigman band-limited topologies and follow-ups;
  4. "lower bound variance number of nodal components random band-limited functions compact Riemannian manifold positive power";
  5. "fluctuations number of nodal domains random waves manifold variance lower bound 2024 2025 2026 arXiv Beliaev McAuley Muirhead";
  6. "number of nodal domains variance of order lower bound Gaussian random field closed manifold Schrödinger operator eigenfunctions band";
  7. "Nazarov Sodin fluctuations nodal domains higher dimension generalization variance number of nodal components lower bound sphere S^m torus".
- arXiv API, abstract searches sorted by date:
  - `nodal AND variance AND components` (7 hits);
  - `nodal AND variance AND domains` (8 hits);
  - `"zero set" AND variance AND "connected components"` (2 hits: NS20 and arXiv:1801.06999);
  - `nodal AND fluctuations AND (components OR domains)` (32 hits, mostly physics).

  The only component-count variance lower bound found is NS20.
- Downloaded and grepped in `/tmp`: arXiv 2006.07730, 1510.08500, 1411.0658, 1602.00730, 1610.09438, 2305.17586. Fetched as text: 2206.10020,
  2607.09946, 2012.10302, 1908.10708, 2505.22350.
- Not done: the citing-works query on OpenAlex was refused (daily budget for unauthenticated requests exhausted), so works citing NS20 were found only
  through the web and arXiv searches above. A paper that cites NS20 and extends it to general manifolds could therefore have been missed; none surfaced.

---

## 8. Numerics (evidence only; round $\mathbb S^2$, $V=0$)

Script: `targets/bandlimited-variance/code_blind_A/check_sphere.py` (numpy/scipy, about 2 s, run with `nice -n 10`, 2 threads). Parameters: $\alpha=0.3$,
smooth cutoff $\chi$ = normalized $C_c^\infty$ bump on $(a,b)=(0.5333,0.7667)$, $\psi=\chi^2$, $P'=-\Delta+1$ (so $\mu'_l=l(l+1)+1$). Output (abridged):

(a) **V4.**
- The exact rational check of $K(x,-x)/K(x,x)$ over all bands $0\le l_0\le l_1<80$ gives 0 mismatches.
- Independent check with an explicit orthonormal basis of spherical harmonics at a random $x$:

  | $(l_0,l_1)$ | $4\pi K(x,x)$ | predicted | ratio | predicted |
  |---|---|---|---|---|
  | $(3,9)$ | 91.000000 | 91 | $-0.142857$ | $-1/7$ |
  | $(4,9)$ | 84.000000 | 84 | $-0.071429$ | $-1/14$ |
  | $(0,12)$ | 169.000000 | 169 | $+0.076923$ | $+1/13$ |
  | $(5,5)$ | 11.000000 | 11 | $-1$ | $-1$ |

(b) **Szegő (4.5.3) and the decay used in §7.2.**
- $\sum_{k\le n}(2k+1)P_k=(n+1)P_n^{(1,0)}$ holds to relative error $3\cdot10^{-16}$ for $n<60$.
- For the sharp normalized band kernel, $\sup_\theta|k(\theta)|(1+T\theta)$ is 4.52, 2.42, 2.42, 2.42 for $T=50,100,200,400$.
- $\sup_{\theta\ge\pi/2}T|k(\theta)|$ equals $T|k(\pi)|$, namely 1.429, 0.769, 0.769, 0.769. These are $1/(1-\alpha)$ or $1/(1+\alpha)$ according to the parity of
  $l_1-l_0$, exactly as V4 predicts.

(c) **Antipodal normalized kernel, sharp vs smooth:**

| $T$ | sharp $k(\pi)/k(0)$ | $T\times$ sharp | smooth $\kappa(\pi)/\kappa(0)$ |
|---|---|---|---|
| 50 | $-2.86\cdot10^{-2}$ | $-1.43$ | $+1.1\cdot10^{-3}$ |
| 100 | $-7.69\cdot10^{-3}$ | $-0.77$ | $-6.3\cdot10^{-5}$ |
| 200 | $-3.85\cdot10^{-3}$ | $-0.77$ | $-4.4\cdot10^{-7}$ |
| 400 | $-1.92\cdot10^{-3}$ | $-0.77$ | $+2.1\cdot10^{-9}$ |
| 800 | $-9.62\cdot10^{-4}$ | $-0.77$ | $-1.7\cdot10^{-12}$ |

The sharp kernel is $\asymp1/T$ at $\theta=\pi$ (V4). The smooth-cutoff kernel decays faster than any power (Lemma 2.3); with a Gevrey bump one expects
$e^{-c\sqrt T}$.

(d) **Two-point covariance of $(F,\nabla F)$** ($6\times6$, rescaled units, $s=1$):
- At antipodal points ($\theta=\pi$, $T=160$): $\lambda_{\min}$ is $1.95\cdot10^{-2}$ for the sharp ensemble and $2.53\cdot10^{-3}$ for the smoothed one. The
  off-diagonal block has norm $3.5\cdot10^{-4}$ (sharp, $\propto1/T$) and $2.4\cdot10^{-8}$ (smoothed).
- At $\theta=\pi-1/T$ and $\theta=\pi/2$ the picture is the same.
- At $\theta=3/T$ (middle range, rescaled distance 3): $\lambda_{\min}$ is $1.07\cdot10^{-3}$ (sharp) and $3.0\cdot10^{-5}$ (smoothed), stable in $T$.
- In all 12 cases $\lambda_{\min}(\operatorname{Cov}_{\rm sharp}-\operatorname{Cov}_{\rm smooth})>0$, consistent with Lemma 2.5 (which is an exact identity; this only checks the
  implementation).

(e) **Lemma 2.4 on $\mathbb S^2$.** $T^{-2}\kappa_T$ at rescaled distance $w\in\{0,1,3,10\}$ converges to $k_\psi(w)=(2\pi)^{-1}\int\psi(r)J_0(wr)r\,dr$. The maximal
error is $6.1\cdot10^{-6}$, $1.5\cdot10^{-6}$, $3.8\cdot10^{-7}$, $9.4\cdot10^{-8}$, $2.4\cdot10^{-8}$ for $T=50,\dots,800$, i.e. $O(T^{-2})$.

No numerics of $\operatorname{Var}N$ were attempted: V1 is a statement about constants that Theorem C does not quantify.

---

## 9. Answers to the brief's specific questions, and weak points

*Spectral asymptotics used.*
- Normalization: $F_T=T^{-m/2}f_T$ on $(M,s^2T^2g)$.
- Upper bounds: Lemma 2.2, from the heat kernel bound of Lemma 2.1(a). Uniform in the base point and in derivatives of every order (BGV's $C^l(M\times M)$
  remainder plus compactness of the family of normal charts).
- Local limit: only for the **smoothed** kernel (Lemma 2.4), uniform in $p$ and in $C^l$ on rescaled balls of any fixed radius. It is derived from the
  heat kernel limit (Lemma 2.1(b)) by Weierstrass approximation in $e^{-\lambda^2/2}$.
- No sharp-window local Weyl law is used.

*Two-point non-degeneracy at all distances $\gg1/T$.* See §3.6.
- Monotonicity (Lemma 2.5) reduces everything to the smoothed ensemble.
- For the smoothed ensemble: Lemma 2.4 plus Lemma 2.6(b) at rescaled distances in $[r,R_0]$; the decay of Lemma 2.3 at rescaled distances $\ge R_0$,
  uniformly in the pair, so antipodal and conjugate points are included.

*Statements taken from `targets/trig-variance-lower/`.* Only Theorem C (§1.1). Its hypotheses are checked as follows:

| Hypothesis | Where checked |
|---|---|
| (H0) | §3.2 |
| (H1) | §3.3 |
| (H2) | §3.4 |
| (H3) | §3.5 |
| (H4) | §3.6 |
| (H5)(i)–(iv) | §§3.1, 3.7 |

*Finiteness of $\mathbb EN^2$.* §3.2: Gass–Stecconi Theorem 1.6 with $p=2$ (hypotheses checked through Lemma 2.5 and Lemma 2.6(a)), plus
$N\le\#\mathrm{Crit}+b_1$ (V2 and one critical point per nodal domain).

*Weak points (none affects a verdict, except that V1 and the variance part of V3 rest on Theorem C):*
1. **Theorem C is a black box.**
   - Status: hostile audit VALID WITH FIXES, fix confirmed; no blind reconstruction of Theorem C itself.
   - Its proof uses lemmas of `targets/kostlan-variance-lower/`, which I was not allowed to read.
   - If Theorem C failed, V1 and the second half of V3 would revert to NOT RECONSTRUCTED. The missing step would be exactly the conclusion of
     Theorem C from (H0)–(H5).
   - Every hypothesis of Theorem C is proved here in full.
2. **BGV Theorem 2.30** is quoted from the standard statement; the book was not re-read in this run. Only the generic features listed in §1.2 are used,
   and any Minakshisundaram–Pleijel parametrix with $C^l$ remainder estimates supplies them.
3. **Measurability of $N$, $\Omega$** (as functions of the coefficient vector on the full-measure set where $0$ is a regular value) is taken as standard.
4. **The choice of the window $(a,b)$** strictly inside $(\alpha,1)$ uses $\alpha<1$; at $\alpha=1$ (shrinking windows) the method would need a
   $T$-dependent cutoff and is not claimed.
5. **Non-effective constants**, as allowed by the brief; $\sigma$, $c_*$, $\rho_*$ are not quantified.

## Progress log (PT)
- Mon Dec 21 08:53 PT — started; read brief and `targets/ROLES.md`; skeleton written.
- Mon Dec 21 09:08 PT — read N094/N095 sheets and Theorem C (§§0–4 of `trig-variance-lower/constructor_A.md`); route fixed;
  literature downloaded to /tmp; verdict table written.
- Mon Dec 21 09:11 PT — §§0–2 written (setting, imported results, analytic lemmas 2.1–2.6).
- Mon Dec 21 09:16 PT — §3 (V1: verification of (H0)–(H5)) and Lemma 2.7 written.
- Mon Dec 21 09:19 PT — §§4–6 (V2, V3, V4) and §7 (V5, with extra web and arXiv searches; OpenAlex refused) written.
- Mon Dec 21 09:21 PT — `code_blind_A/check_sphere.py` written and run (about 2 s, `nice -n 10`, 2 threads); §8 and §9 written.
- Mon Dec 21 09:24 PT — self-review pass: Theorem C hypotheses re-compared with `trig-variance-lower/constructor_A.md` §2.2 (match);
  Gass–Stecconi Theorem 1.6 re-read in `/tmp` (match); small fixes in the proofs of Lemmas 2.1(a) and 2.3. Final verdicts:
  V1 VALID, V2 VALID, V3 VALID, V4 VALID, V5 VALID with the round-$\mathbb S^2$ caveat.
