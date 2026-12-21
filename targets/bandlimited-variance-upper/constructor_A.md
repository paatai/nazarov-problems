Curated by Paata Ivanisvili

# Constructor A — target `bandlimited-variance-upper` (problem N094; twelfth pass, rank 2)

**STATUS: PROVED** — all of Theorem V: (V1), (V2), (V3) with both examples, and the same bounds for nodal domains. No fallback was
needed. The constants are not effective.

**Summary.** Let $(M,g)$ be closed and connected, $m\ge2$, $V\in C^\infty$ real, $0\le\alpha<1$ (either convention for negative eigenvalues when
$\alpha=0$), and let $f_T$ be the band-limited Gaussian ensemble of $-\Delta_g+V$. Then for $T\ge T_0$:

- **(V1)** $\operatorname{Var}N(f_T)\le CT^m(1+T^m\iint|\tilde K_T|)$ (Theorem 5.1);
- **(V2)** $\iint|\tilde K_T|\le CT^{-m/2}$, by Cauchy–Schwarz and the zeroth-order local Weyl law $K_T(x,x)\asymp T^m$; hence
  $\operatorname{Var}N(f_T)\le CT^{3m/2}$ and $\operatorname{Var}\Omega(f_T)\le CT^{3m/2}$ (Theorem 5.2, Corollary 5.3);
- **(V3)** if $\iint|\tilde K_T|\le C'T^{-(m+1)/2}$, then both variances are $\le CT^{(3m-1)/2}$ (Corollary 6.1).

The hypothesis of (V3) holds on the flat torus (annular cutoffs, constant $V$; Lebesgue constants of lattice balls of real radius,
Yudin) and on the round $S^m$ (constant $V$, every $\alpha<1$; spherical Lebesgue constants via Szegő's formulas). With N094 item (7) this
gives $T^m\lesssim\operatorname{Var}N(f_T)\lesssim T^{3m/2}$ on every closed manifold.

The route is that of the plan (`targets/TWELFTH_PASS_CANDIDATES.md`, Rank 2). Three inputs are new beyond the verified files:
(a) the truncation $N_K=\min(N,K)$, which replaces the almost-sure bound on $N$ needed by the finite-dimensional pivotal identity;
(b) a frame- and chart-free form of the two-point density through canonical correlations; (c) third-order jets for full two-point
rank near the diagonal, uniform in $T$ and the base point.

Literature: the Euclidean counterpart of (V1) is KNOWN (Beliaev–McAuley–Muirhead, arXiv:2303.07823, Theorem 4 there). (V2), and (V3) on
spheres and annular tori, are NEW AS FAR AS WE CAN TELL. Nazarov–Sodin (2016) call a "decent estimate" of this variance open. A bound
$o(T^{2m})$ without rate can be derived on $S^m,\mathbb T^m$ with $V=0$, but it is not stated anywhere (§8).

Layout: §2 cited inputs, §3 variance identity, §4 two-point bounds, §5 (V1),(V2), §6 (V3) and examples, §7 numerics, §8 literature, §9
attack list, §10 proposed sheet text, §11 references, §12 log.

---

## 0. Theorem V (statement being proved)

Let $(M,g)$ be a closed connected Riemannian manifold of dimension $m\ge2$, $V\in C^\infty(M;\mathbb R)$,
$(\varphi_j)$ a real orthonormal eigenbasis of $P=-\Delta_g+V$ with $P\varphi_j=\lambda_j\varphi_j$, and $0\le\alpha<1$. Put
$$\Lambda_T=\{j:\ \alpha^2T^2\le\lambda_j\le T^2\}\quad(\text{for }\alpha=0:\ \Lambda_T=\{j:\lambda_j\le T^2\}),\qquad
f_T=\sum_{j\in\Lambda_T}\xi_j\varphi_j,\quad \xi_j\ \text{i.i.d. }N(0,1),$$
$D_T=\#\Lambda_T$, $N(f_T)$ the number of connected components of $Z(f_T)$, $K_T(x,y)=\sum_{j\in\Lambda_T}\varphi_j(x)\varphi_j(y)$, and
$\tilde K_T(x,y)=K_T(x,y)/(K_T(x,x)K_T(y,y))^{1/2}$. There are $C,T_0$ (depending on $M,g,V,\alpha$) such that for $T\ge T_0$:

- **(V1)** $\operatorname{Var}N(f_T)\le CT^m\big(1+T^m\iint_{M\times M}|\tilde K_T(x,y)|\,dV(x)\,dV(y)\big)$;
- **(V2)** $\iint_{M\times M}|\tilde K_T|\,dV\,dV\le CT^{-m/2}$; hence $\operatorname{Var}N(f_T)\le CT^{3m/2}$, and the same bound holds for the
  number $\Omega(f_T)$ of nodal domains;
- **(V3)** if $\iint|\tilde K_T|\le C'T^{-(m+1)/2}$ for $T\ge T_0$, then $\operatorname{Var}N(f_T)\le C''T^{(3m-1)/2}$, and likewise for $\Omega(f_T)$.
  This hypothesis holds for the flat torus $\mathbb R^m/2\pi\mathbb Z^m$ and for the round sphere $S^m$ (with $V$ constant, any
  $0\le\alpha<1$).

The band convention for $\alpha=0$ (negative eigenvalues included) is the one of the N095 sheet, item (19); the verified
item (7) excludes the finitely many negative eigenvalues. Both conventions are covered (§2.6).

---

## 1. Claim ledger

(Tags: [proved] = full proof in this file, from cited statements whose hypotheses are checked here; [numerical] = numerical
evidence only; [conditional on X]; [failed].)

| # | Claim | Where | Tag |
|---|---|---|---|
| C1 | Discriminant structure of $\xi\mapsto N(f_\xi)$ on $\mathbb R^{D_T}$ for $T\ge T_1$: $\Delta$ closed, Lebesgue-null, $\Delta_{reg}$ a $C^\infty$ hypersurface with unit normal $Y(p)/|Y(p)|$, area formula (★) with Jacobian $|\det H_\xi(p)|\,(K(p,p)/\det A(p))^{1/2}$ (Lemmas 3.1–3.2, Cor. 3.3) | §3.1–3.2 | [proved] |
| C2 | Jump bound $|J|\le1$ across $\Delta_{reg}$ on a general closed manifold (Lemma 3.5; transplant of TV Lemma 6.5 with the manifold checks listed) | §3.3 | [proved] |
| C3 | Two-point full rank: $\operatorname{Cov}\big((f,\nabla f)(p),(f,\nabla f)(q)\big)$ nondegenerate for all $p\ne q$, $T\ge T_0$ (Prop. 4.7(a)); hence $H^{D-1}(\Delta_{sing})=0$ (Lemma 3.4) | §3.2, §4.4–4.5 | [proved] |
| C4 | Variance identity: $\operatorname{Var}N(f_T)\le\iint_{M_T^2}|\tilde K_T(p,q)|\int_0^1p_t(p,q)\,dt\,dV_TdV_T$ (truncation $N_K=\min(N,K)$, pivotal identity of N096 §4, two-point Kac–Rice; Lemma 3.6, Thm. 3.7, Prop. 3.8, (3.2)) | §3.4–3.5 | [proved] |
| C5 | Two-point density bound $\int_0^1p_t(p,q)\,dt\le C\max(1,d_T(p,q)^{1-m})$, uniform in $T\ge T_0$ and $p\ne q$; $\int_{B_T(p,1)}d_T^{1-m}dV_T\le mC_0$ uniformly in $p$ (Cor. 4.8, via $\tilde\sigma_2\ge c\min(d_T,1)^2$, Prop. 4.5, 4.7) | §4 | [proved] |
| C6 | (V1) (Thm. 5.1) | §5 | [proved] |
| C7 | (V2), using only the zeroth-order local Weyl law (LW) for any smooth $V$ and any $0\le\alpha<1$; nodal domains (Thm. 5.2, Cor. 5.3) | §5 | [proved] |
| C8 | (V3) (Cor. 6.1); its hypothesis on the flat torus with annular cutoffs and constant $V$ (Prop. 6.3) and on the round $S^m$ with constant $V$, all $0\le\alpha<1$ (Lemma 6.4, Prop. 6.5) | §6 | [proved] |
| C9 | Literature: Euclidean (V1) KNOWN ([BMM25], Theorem 4 of arXiv v2 = "Theorem 1.10"); (V2), and (V3) on $S^m$ and annular $\mathbb T^m$, NEW AS FAR AS WE CAN TELL; $o(T^{2m})$ without rate derivable on $S^m,\mathbb T^m$ ($V=0$), not stated | §8 | (search result) |
| C10 | Numerical checks: Szegő identity, spherical Lebesgue constants, band-kernel $L^1$ norms on $S^2,S^3$ and $\mathbb T^2$, canonical correlations on $S^2$ | §7 | [numerical] |

---

## 2. Setting and cited inputs (exact statements, hypotheses checked)

Sources (read-only, all audited and recorded on the sheets):

- [BV] `targets/bandlimited-variance/constructor_A.md` (N094 item (7); AUDIT.md: VERIFIED 09:45 PT);
- [TV] `targets/trig-variance/constructor_A.md` (N094 item (3); AUDIT.md: VERIFIED 03:25 PT);
- [KV] `targets/kostlan-variance/constructor_A.md` (N094 item (1); AUDIT.md: VERIFIED 00:20 PT);
- [NV] `targets/nodal-variance/constructor_A.md` (N096, §4: finite-dimensional pivotal identity).

### 2.1 Shift, rescaling, charts ([BV] §1.2–1.3)

Put $c:=1+\max(0,-\min V)$, so $P+c\ge1$, and $\tau_j:=(\lambda_j+c)^{1/2}\ge1$. With $a_T:=(\alpha^2T^2+c)^{1/2}$ and
$b_T:=(T^2+c)^{1/2}$ we have $j\in\Lambda_T\iff a_T\le\tau_j\le b_T$ when $\alpha>0$ (and, for $\alpha=0$ with the convention of §0,
$j\in\Lambda_T\iff\tau_j\le b_T$). Fix $\kappa:=4$, $g_T:=(\kappa T)^2g$, $M_T:=(M,g_T)$, $d_T=\kappa Td$, $dV_T=(\kappa T)^mdV$,
$s_T:=(\kappa T)^m$, and the normalized field $\tilde f_T:=s_T^{-1/2}f_T$ (same zero set). Its covariance is
$K(p,q):=s_T^{-1}K_T(p,q)$; the normalized correlation $\tilde K_T$ is unchanged by the rescaling. Let $r_0\in(0,1]$ be as in [BV] §1.3
($4r_0<\operatorname{inj}(M,g)$, and $\exp_{q,e}$ is a diffeomorphism of $B(0,4r_0)$ onto its image with $\frac12|\eta|\le|d\exp_{q,e}(a)\eta|_g\le2|\eta|$), and
let $e(p)$ be any $g$-orthonormal frame at $p$ (no measurability in $p$ is needed: every quantity integrated below is frame-independent). For
$T\ge4/(\kappa r_0)$,
$$E_p:B(0,4)\to M,\qquad E_p(u)=\exp_p\Big(\sum_iu_ie_i(p)/(\kappa T)\Big),$$
is a diffeomorphism onto the $d_T$-ball $B_T(p,4)$, with $d_T(E_pu,p)=|u|$ and $\frac12|\eta|\le|dE_p(u)\eta|_{g_T}\le2|\eta|$ ([BV] §1.3);
$E_p$ are $g_T$-normal coordinates at $p$ (scaled $g$-normal coordinates). Put $F_p:=\tilde f_T\circ E_p$, $J_p(v):=(F_p(v),\nabla F_p(v))\in\mathbb R^{m+1}$
(Euclidean gradient in the chart) and $K_{T,p}(u,v):=\mathbb E F_p(u)F_p(v)=s_T^{-1}K_T(E_pu,E_pv)$.

### 2.2 Uniform local limit ([BV] Lemma 2.4(d), display (2.2))

**Statement.** Let $0\le a<b\le2$ and intervals $I'_T=[a'_T,b'_T]$ with $a'_T\to a$, $b'_T\to b$, and let $K'_T=\sum_{\tau_j/T\in I'_T}\varphi_j\otimes\varphi_j$.
Then for every $k\ge0$, uniformly over $p\in M$ and all orthonormal frames $e$ at $p$,
$$\big\|s_T^{-1}K'_T(E_pu,E_pv)-k_{[a,b]}(u-v)\big\|_{C^k(\bar B(0,4)^2)}\longrightarrow0\qquad(T\to\infty),$$
$$k_{[a,b]}(z)=(2\pi)^{-m}\!\int_{\mathcal A}e^{i\langle z,\zeta\rangle}d\zeta,\qquad\mathcal A=\{\zeta\in\mathbb R^m:\ a/\kappa\le|\zeta|\le b/\kappa\}.$$
For the band of §0: $I_T=[a_T/T,b_T/T]\to[\alpha,1]$ (or $I'_T=[0,b_T/T]\to[0,1]$ for $\alpha=0$ with negative eigenvalues
included). We write $k:=k_{[\alpha,1]}$, $\mathcal A=\{\alpha/\kappa\le|\zeta|\le1/\kappa\}$, which has nonempty interior. Hypotheses: $(M,g)$ closed,
$V\in C^\infty$ real; no other hypothesis ([BV] proves (d) from the heat-kernel expansion, Stone–Weierstrass, and the window bound
of Lemma 2.4(c)). In particular, at $u=v=0$:
$$\textbf{(LW)}\qquad\sup_{x\in M}\Big|\frac{K_T(x,x)}{T^m}-(2\pi)^{-m}\omega_m(1-\alpha^m)\Big|\longrightarrow0\qquad(T\to\infty),$$
where $\omega_m=|B^m(0,1)|$ (since $s_T^{-1}K_T(x,x)\to k(0)=(2\pi)^{-m}|\mathcal A|=(2\pi)^{-m}\omega_m\kappa^{-m}(1-\alpha^m)$). This zeroth-order
local Weyl law, valid for every smooth $V$ and every window $0\le\alpha<1$, is the only spectral asymptotic used in (V2).
(Hörmander's pointwise Weyl law [Hö68, Theorem 5.1], used on the N095 sheet in item (19), gives the stronger
$K_T(x,x)=(2\pi)^{-m}\omega_m(1-\alpha^m)T^m+O(T^{m-1})$ uniformly; we do not need the remainder.)

### 2.3 The limit field ([BV] Lemma 3.1 and (3.1))

Let $F_\infty$ be the stationary centred Gaussian field on $\mathbb R^m$ with covariance $k$; a.s. smooth. For a finite family of
real coefficients, $\operatorname{Var}\big(\sum_\gamma c_\gamma\partial^\gamma F_\infty(0)\big)=(2\pi)^{-m}\int_{\mathcal A}\big|\sum_\gamma c_\gamma(i\zeta)^\gamma\big|^2d\zeta$ ([BV] (3.1)).
[BV] Lemma 3.1(b): $\gamma_3:=\min_{|A|=1}\operatorname{Var}\big(\langle A,\nabla^2F_\infty(0)\rangle\,\big|\,F_\infty(0),\nabla F_\infty(0)\big)>0$
(minimum over symmetric $A$, Frobenius norm).

### 2.4 Hypotheses (H1)–(H3) ([BV] Prop. 4.1)

**Statement.** There is $T_1$ (depending on $M,g,V,\alpha$) such that for all $T\ge T_1$ and all $p\in M$ (any frame $e(p)$):

- (H1) $\operatorname{Cov}J_p(v)\ge\lambda_1I_{m+1}$ for $|v|\le2$;
- (H2) $|\partial_v^\alpha\partial_w^\beta\,\mathbb E[F_p(v)F_p(w)]|\le\Lambda_1$ for $|\alpha|,|\beta|\le m+4$ and $v,w\in\bar B(0,3)$;
- (H3) $\operatorname{Var}\big(\langle A,\nabla^2F_p(v)\rangle\,\big|\,J_p(v)\big)\ge\lambda_3|A|^2$ for symmetric $A$ and $|v|\le2$;

with $\lambda_1=\frac12\min(\sigma_0,\sigma_1)$, $\Lambda_1=1+\max_{|\gamma|\le2m+8}\sup|\partial^\gamma k|$, $\lambda_3=\frac12\gamma_3$.
([BV] states Prop. 4.1 for the band $I_T$; its proof uses only (2.2) and Lemma 3.1, so it holds verbatim for $I'_T$ of §2.2.)

### 2.5 (H0) and (H4) ([BV] Props. 4.2 and 4.5)

**Prop. 4.2.** For $T\ge T_1$: almost surely $0$ is a regular value of $f_T$, and $\mathbb EN(f_T)^2<\infty$, $\mathbb E\Omega(f_T)^2<\infty$
(the second moments via [GS, Theorem 1.6] and $N,\Omega\le\#\mathrm{Crit}(f_T|_{\cdot})+b_1$-type bounds, see [BV] Prop. 4.2).

**Prop. 4.5 (H4).** For every $r\in(0,1]$ there are $c(r)>0$ and $L(r)$ such that
$$\det\operatorname{Cov}\big(J_p(v),J_q(w)\big)\ge c(r)\qquad\text{whenever }T\ge L(r),\ p,q\in M,\ |v|,|w|\le2,\ d_T(E_pv,E_qw)\ge r .$$
(Proof in [BV]: far range by Prop. 4.3 (decorrelation $|\partial^\alpha_v\partial^\beta_w\mathbb EF_p(v)F_q(w)|\le\eta$ once $d_T\ge R_1(\eta)$, from the
band decomposition $1_{I_T}=w_\delta+h_T$), middle range by Prop. 4.4 (compactness plus (2.2) plus Lemma 3.1(c)).)

### 2.6 The convention for $\alpha=0$

If negative eigenvalues are included for $\alpha=0$, the band in the $\tau$-variable is $I'_T=[0,b_T/T]\to[0,1]$; Lemma 2.4(d) is stated
for such intervals (the case $a'_T\equiv0$ is allowed), and in [BV] Prop. 4.3 the decomposition $1_{I'_T}=w_\delta+h_T$ (with $w_\delta=1$ on
$[0,1-\delta]$) leaves $|h_T|\le1_{[1-\delta,1+\delta]}$ on $[0,\infty)$ for $T$ large, which is what the proof uses. So (2.2), (H0)–(H4)
hold for both conventions ([BV] Remark 7.4(a) records the same observation). Below, "the band" means either.

### 2.7 Other cited facts

- **Packing** ([BV] §4.5): $\operatorname{vol}_gB_g(x,s)\le C_0s^m$ for all $x\in M$, $s>0$; hence $\operatorname{vol}_{g_T}B_T(x,\rho)\le C_0\rho^m$ for all $\rho>0$.
- **Nodal domains** ([BV] Lemma 6.1): if $0$ is a regular value of $f\in C^\infty(M)$ then $\Omega(f)-1\le N(f)\le\Omega(f)-1+b_1(M;\mathbb F_2)$.
- **Window/Weyl count** ([BV] Lemma 2.3): $\#\{j:\tau_j\le T\}\le CT^m$; in particular $D_T\le CT^m$.

---

## 3. The variance identity on a closed manifold

Throughout this section $T\ge T_1$ and $T\ge4/(\kappa r_0)$ are fixed, and $D:=D_T$. The full two-point rank (FR) below is proved in §4
for $T\ge T_0$; §3 uses it only in Lemma 3.4 and in Theorem 3.6.

### 3.1 Coefficient space and discriminant

Put $Y:=s_T^{-1/2}(\varphi_j)_{j\in\Lambda_T}:M\to\mathbb R^D$ (smooth) and $f_\xi:=\langle\xi,Y\rangle$ for $\xi\in\mathbb R^D$, so that $\tilde f_T=f_X$ with
$X\sim N(0,I_D)$, and $\langle Y(p),Y(q)\rangle=K(p,q)$ (§2.1). For $p\in M$ fix a $g_T$-orthonormal basis $\tilde e(p)$ of $T_pM$ and let
$$\mathcal M(p):\mathbb R^D\to\mathbb R^{m+1},\qquad \mathcal M(p)\xi:=U_\xi(p):=\big(f_\xi(p),(\tilde e_i(p)f_\xi)_{i\le m}\big),\qquad A(p):=\mathcal M(p)\mathcal M(p)^T=\operatorname{Cov}U_X(p).$$
With $\tilde e(p):=dE_p(0)(\text{standard basis})$ we have $U_X(p)=J_p(0)$, so **$A(p)\ge\lambda_1I_{m+1}$ by (H1)** (and changing $\tilde e(p)$
conjugates $A(p)$ by an orthogonal matrix). In particular $\mathcal M(p)$ has rank $m+1$ and $|Y(p)|^2=K(p,p)\ge\lambda_1>0$.

$H_\xi(p)$ denotes the $g_T$-Riemannian Hessian of $f_\xi$ at $p$ in the basis $\tilde e(p)$. Define
$$C_0(\xi):=\{p\in M:\ f_\xi(p)=0,\ \nabla f_\xi(p)=0\},\qquad \Delta:=\{\xi:\ C_0(\xi)\ne\emptyset\},$$
$\Delta_{reg}:=\{\xi\in\Delta:\ C_0(\xi)=\{p\}\text{ is one point and }\det H_\xi(p)\ne0\}$, $\Delta_{sing}:=\Delta\setminus\Delta_{reg}$, $L_p:=\ker\mathcal M(p)$
(dimension $D-m-1$), $\mathcal W:=\{(p,\xi)\in M\times\mathbb R^D:\ \mathcal M(p)\xi=0\}$. For $\xi\notin\Delta$, $0$ is a regular value of $f_\xi$, $Z(f_\xi)$ is a
compact smooth hypersurface, and $N(\xi):=N(f_\xi)<\infty$.

**Lemma 3.1 (regular part) [TRANSPLANTED from TV Lemma 6.1; only change: the unit normal is $Y/|Y|$].**
(a) $\Delta$ is closed, $\lambda\Delta=\Delta$ and $N(\lambda\xi)=N(\xi)$ for $\lambda\ne0$, and $\Delta$ is Lebesgue-null.
(b) Let $\xi_0\in\Delta_{reg}$, $C_0(\xi_0)=\{p_0\}$. There are an open $\mathcal U\ni\xi_0$ and a smooth $p:\mathcal U\to M$ with $p(\xi_0)=p_0$ such that $p(\xi)$ is a
nondegenerate critical point of $f_\xi$, $c(\xi):=f_\xi(p(\xi))$ satisfies $\nabla c(\xi)=Y(p(\xi))\neq0$, and $\Delta\cap\mathcal U=\{c=0\}\cap\mathcal U\subset\Delta_{reg}$.
Hence $\Delta_{reg}$ is relatively open in $\Delta$, it is a smooth hypersurface with unit normal $\mathbf v(\xi):=Y(p(\xi))/|Y(p(\xi))|$, and
$\Delta_{sing}$ is closed. Shrinking $\mathcal U$, $\mathcal U_\pm:=\{\pm c>0\}\cap\mathcal U$ are connected.

*Proof.* (a) $\mathcal W$ is closed and $\Delta$ is its projection along the compact factor $M$, hence closed. Since $\mathcal M(p)$ has constant rank $m+1$,
$\mathcal W$ is a smooth vector bundle of rank $D-m-1$ over the $m$-manifold $M$, a $(D-1)$-manifold; its smooth image $\Delta$ is Lebesgue-null.
Homogeneity: $f_{\lambda\xi}=\lambda f_\xi$. (b) In a chart around $p_0$ apply the implicit function theorem to $G(u,\xi):=\nabla_u(f_\xi\circ\phi^{-1})(u)$: at a
critical point the coordinate Hessian is congruent to $H_{\xi_0}(p_0)$ (the connection term multiplies $df_{\xi_0}(p_0)=0$), hence invertible. This gives
neighbourhoods $\mathcal V\ni p_0$, $\mathcal U_1\ni\xi_0$ and a smooth $p:\mathcal U_1\to\mathcal V$ such that $p(\xi)$ is the only critical point of $f_\xi$ in $\mathcal V$,
nondegenerate after shrinking. Chain rule: $\nabla c(\xi)=Y(p(\xi))+(D_\xi p)^*df_\xi(p(\xi))=Y(p(\xi))$, nonzero. If there were $\xi_i\to\xi_0$ and
$q_i\in C_0(\xi_i)\setminus\mathcal V$, a limit point of $(q_i)$ (compactness of $M$) would lie in $C_0(\xi_0)\setminus\mathcal V=\emptyset$. So on a neighbourhood
$\mathcal U\subset\mathcal U_1$, $C_0(\xi)\subset\{p(\xi)\}$ with equality iff $c(\xi)=0$, and then $\xi\in\Delta_{reg}$. Straighten $c$ (as $\nabla c\ne0$) to get
$\mathcal U=\Psi((-\varepsilon,\varepsilon)\times B)$ with $c(\Psi(\kappa,w))=\kappa$, $B$ a ball. $\square$ [proved]

### 3.2 Area formula with the general Jacobian

**Lemma 3.2 (area formula for $\Delta$).** For every Borel $g:M\times\mathbb R^D\to[0,\infty]$,
$$\int_{\mathbb R^D}\sum_{p\in C_0(\xi)}g(p,\xi)\,dH^{D-1}(\xi)=\int_M\int_{L_p}g(p,\xi)\,\mathfrak J(p,\xi)\,dH^{D-m-1}(\xi)\,dV_T(p),\qquad
\mathfrak J(p,\xi):=|\det H_\xi(p)|\Big(\frac{K(p,p)}{\det A(p)}\Big)^{1/2}.\tag{★}$$

*Proof.* Let $U\subset M$ be open with a smooth $g_T$-orthonormal frame field $\tilde e$ on $U$ (so $\mathcal M$ is smooth on $U$), and a smooth
orthonormal frame $(b_1,\dots,b_{D-m-1})$ of $L_p$, $p\in U$ (Gram–Schmidt applied to the projections of fixed vectors onto $L_p$). Let
$Q(p):\mathbb R^{D-m-1}\to L_p$, $Q(p)z=\sum_jz_jb_j(p)$, an isometry onto $L_p$, and $\Psi(p,z):=Q(p)z$ on the $(D-1)$-manifold
$(U,g_T)\times\mathbb R^{D-m-1}$. Then $\Psi(p,z)=\xi$ iff $p\in C_0(\xi)$ and $z=Q(p)^T\xi$, so $\Psi^{-1}(\xi)\cong C_0(\xi)\cap U$. Jacobian at $(p,z)$,
$\xi=\Psi(p,z)$: $D\Psi=[\,\mathsf B\mid Q(p)\,]$ with $\mathsf B=[(\partial_{\tilde e_i}Q)z]_{i\le m}$. With $P^\perp$ the orthogonal projection onto
$L_p^\perp=\operatorname{range}\mathcal M(p)^T$,
$$\det(D\Psi^TD\Psi)=\det\big((P^\perp\mathsf B)^T(P^\perp\mathsf B)\big)\qquad(\text{Schur complement; }Q^TQ=I).$$
Differentiating $\mathcal M(p)Q(p)z\equiv0$ along $\tilde e_i$ gives $\mathcal M(p)(\partial_iQ)z=-(\partial_i\mathcal M)\xi$, and
$(\partial_i\mathcal M)\xi=\big(\tilde e_if_\xi(p),(\tilde e_i\tilde e_jf_\xi(p))_j\big)=(0,H_\xi(p)\epsilon_i)$, because $f_\xi(p)=0$, $df_\xi(p)=0$ and
$\tilde e_i\tilde e_jf_\xi=\operatorname{Hess}f_\xi(\tilde e_i,\tilde e_j)+(\nabla_{\tilde e_i}\tilde e_j)f_\xi$ ($\epsilon_i$ the standard basis of $\mathbb R^m$). The restriction
$\mathcal M(p)|_{L_p^\perp}$ is invertible with inverse $\mathcal M(p)^TA(p)^{-1}$, so
$P^\perp\mathsf B=-\mathcal M^TA^{-1}\binom{0}{H_\xi(p)}$ and
$$(P^\perp\mathsf B)^T(P^\perp\mathsf B)=\binom{0}{H}^{\!T}A^{-1}\mathcal M\mathcal M^TA^{-1}\binom0H=H^T\,(A^{-1})_{\nabla\nabla}\,H,\qquad
\det\big((A^{-1})_{\nabla\nabla}\big)=\frac{A_{00}}{\det A}=\frac{K(p,p)}{\det A(p)},$$
where $(A^{-1})_{\nabla\nabla}$ is the lower right $m\times m$ block of $A^{-1}$ and we used Jacobi's complementary-minor identity. Hence
$J_\Psi=|\det H_\xi(p)|(K(p,p)/\det A(p))^{1/2}=\mathfrak J(p,\xi)$, computed with respect to $dV_T\otimes dz$. As $Q(p)$ is an isometry onto $L_p$, the area formula
([Fed, 3.2.3, 3.2.5], applied in a chart of $U$) with $h(p,z)=g(p,\Psi(p,z))$ gives (★) for $g$ supported in $U\times\mathbb R^D$; sum over a finite Borel
partition of $M$ subordinate to a cover by such $U$. $\square$ [proved]

(For the flat torus, $K\equiv1$ and $A=\operatorname{diag}(1,\kappa_LI)$, so $\mathfrak J=|\det H|\kappa_L^{-m/2}$: TV Lemma 6.2.)

**Corollary 3.3.** (a) $H^{D-1}(\Delta\cap B_R)=R^{D-1}H^{D-1}(\Delta\cap B_1)<\infty$. (b) $\Delta_{deg}:=\{\xi:\exists p\in C_0(\xi),\ \det H_\xi(p)=0\}$ is
$H^{D-1}$-null.

*Proof.* (a) $\mathbf 1_\Delta\le\#C_0$. Take $g=\mathbf 1_{B_R}(\xi)$ in (★): $|\det H_\xi(p)|\le C_T|\xi|^m$ with $C_T:=(m!)\sup_{p,i,j}|\nabla^2Y(p)(\tilde e_i,\tilde e_j)|^m<\infty$
($M$ compact), and $K(p,p)/\det A(p)\le\Lambda_1\lambda_1^{-(m+1)}$, so the right side is at most
$\operatorname{vol}(M_T)C_TR^m(\Lambda_1\lambda_1^{-m-1})^{1/2}\omega_{D-m-1}R^{D-m-1}$. Scaling by (a) of Lemma 3.1. (b) Take $g=\mathbf 1\{\det H_\xi(p)=0\}$; the
right side vanishes. $\square$ [proved]

**(FR) (full two-point rank).** For all $p\ne q$ in $M$, $\operatorname{Cov}\big(U_X(p),U_X(q)\big)=\binom{\mathcal M(p)}{\mathcal M(q)}\binom{\mathcal M(p)}{\mathcal M(q)}^T$ is
nondegenerate, i.e. the $2m+2$ rows of $\binom{\mathcal M(p)}{\mathcal M(q)}$ are linearly independent. (Proved for $T\ge T_0$ in Proposition 4.7(a).)

**Lemma 3.4 (singular part is null) [TRANSPLANTED from TV Lemma 6.4].** If (FR) holds, then $H^{D-1}(\Delta_{sing})=0$.

*Proof.* If $\xi\in\Delta\setminus\Delta_{deg}$ and $\#C_0(\xi)=1$ then $\xi\in\Delta_{reg}$. Hence $\Delta_{sing}\subset\Delta_{deg}\cup\pi_3(\mathcal W_2)$ with
$\mathcal W_2:=\{(p,q,\xi):p\ne q,\ \mathcal M(p)\xi=0=\mathcal M(q)\xi\}$. Under (FR), $\mathcal W_2$ is the kernel bundle of a constant-rank smooth family
of matrices (locally, using local frames) over the $2m$-manifold $\{(p,q)\in M^2:p\ne q\}$: a smooth vector bundle of rank $D-2m-2$, i.e. a
$(D-2)$-manifold. Its image under the smooth map $\pi_3$ has $\sigma$-finite $H^{D-2}$-measure, hence is $H^{D-1}$-null. Combine with Cor. 3.3(b).
$\square$ [proved]

### 3.3 The jump

**Lemma 3.5 (constancy and jump) [TRANSPLANTED from TV Lemma 6.5 = KV Lemma 3.5′ with one Morse ball].**
(a) $N$ is locally constant on $\mathbb R^D\setminus\Delta$.
(b) Let $\xi_0\in\Delta_{reg}$ and $\mathcal U,c,\mathcal U_\pm$ as in Lemma 3.1. Then $N\equiv N_\pm$ on $\mathcal U_\pm$ and $J(\xi_0):=N_+-N_-$ satisfies
$|J(\xi_0)|\le1$, where $+$ is the side into which $\mathbf v=\nabla c/|\nabla c|$ points.

*Proof.* (a) For a ball $B\subset\mathbb R^D\setminus\Delta$, $\{(x,\xi)\in M\times B:f_\xi(x)=0\}$ is a smooth manifold ($\partial_\xi f_\xi(x)=Y(x)\ne0$), and its
projection to $B$ is a proper submersion ($df_\xi(x)\ne0$ there); Ehresmann's theorem makes it a trivial fibration over the contractible $B$.

(b) Constancy on the connected $\mathcal U_\pm\subset\mathbb R^D\setminus\Delta$ follows from (a). Let $\mathbf v_0:=Y(p_0)/|Y(p_0)|$,
$k_0:=f_{\mathbf v_0}=K(\cdot,p_0)/K(p_0,p_0)^{1/2}$ and $f_\kappa:=f_{\xi_0+\kappa\mathbf v_0}=f_{\xi_0}+\kappa k_0$. Since
$c(\xi_0+\kappa\mathbf v_0)=\kappa|Y(p_0)|+o(\kappa)$, $N_\pm=N(f_{\pm\kappa})$ for small $\kappa>0$. The four steps of TV Lemma 6.5 go through verbatim with
the following checks, which are the only places where the manifold enters:
- *Step 1 (local model).* $k_0(p_0)=K(p_0,p_0)^{1/2}>0$, so $k_0\ge\frac12k_0(p_0)$ on a neighbourhood of $p_0$, and there
  $Z(f_\kappa)=\{g=-\kappa\}$ with $g:=f_{\xi_0}/k_0$. As $f_{\xi_0}(p_0)=0$ and $df_{\xi_0}(p_0)=0$, $g$ has a nondegenerate critical point at $p_0$ with
  $g(p_0)=0$ and $\operatorname{Hess}g(p_0)=H_{\xi_0}(p_0)/k_0(p_0)$. The Morse lemma (a local statement on the manifold) gives a chart $\phi$ with
  $g\circ\phi^{-1}=Q:=-|y'|^2+|y''|^2$; take $E:=\phi^{-1}(\bar B_\delta)$ inside that neighbourhood. The model facts (M1)–(M3) of KV Lemma 3.5′,
  Step 1, are statements about $Q$ alone.
- *Step 2 (outside).* $M':=M\setminus\operatorname{int}E$ is a compact manifold with boundary $\partial E$. For $|\kappa|<\kappa_0$, $df_\kappa\ne0$ on
  $Z(f_\kappa)\cap M'$ (else a limit point would lie in $C_0(\xi_0)\cap M'=\emptyset$), and $Z(f_\kappa)\pitchfork\partial E$ by (M1). Ehresmann with boundary
  (KV Lemma 3.5′.E, a general statement: $\pi:\mathcal Z\to(-\kappa_0,\kappa_0)$ proper smooth with $\pi$ and $\pi|_{\partial\mathcal Z}$ submersions), applied to
  $\mathcal Z=\{(x,\kappa)\in M'\times(-\kappa_0,\kappa_0):f_\kappa(x)=0\}$, gives diffeomorphisms of pairs $(W_0,\partial W_0)\to(W_\kappa,\partial W_\kappa)$,
  $W_\kappa:=Z(f_\kappa)\cap M'$, carrying each port to its model continuation.
- *Step 3 (count).* For $0<|\kappa|<\kappa_0$, $Z(f_\kappa)=W_\kappa\cup I_\kappa$, $I_\kappa:=Z(f_\kappa)\cap E$ (the model inner part); the gluing lemma
  (KV Lemma 3.5′.G, a general statement about compact spaces) gives $N(f_\kappa)=b_0(\mathcal G_\kappa)$ with a $\kappa$-independent $W$-side.
- *Step 4 (one ball).* KV Lemma 3.5′, Step 4, cases ($\alpha$)–($\delta$): switching the inner part of one ball changes $b_0$ by at most $1$.
$\square$ [proved]

### 3.4 Truncation, BV structure, and the pivotal identity

The finite-dimensional pivotal identity (N096 §4 = KV §4 = TV Theorem 6.7) is proved for a **bounded** $BV_{loc}$ function; on the torus and the
sphere boundedness came from Milnor/Courant-type bounds (TV F4), which are not available for general $V,g$. We truncate.

For $K\in\mathbb N$ put $N_K(\xi):=\min(N(\xi),K)$ for $\xi\notin\Delta$ (and, say, $0$ on the null set $\Delta$).

**Lemma 3.6 (BV structure of $N_K$).** Assume (FR). Then $N_K\in BV_{loc}(\mathbb R^D)\cap L^\infty$, $|N_K|\le K$, $N_K$ is locally constant off $\Delta$,
$$DN_K=J_K\,\mathbf v\,H^{D-1}\llcorner\Delta_{reg},\qquad J_K(\xi_0):=\min(N_+,K)-\min(N_-,K),\quad |J_K|\le|J|\le1,$$
and $|DN_K|(B_R)\le H^{D-1}(\Delta\cap B_R)\le C_{T}R^{D-1}$.

*Proof.* $t\mapsto\min(t,K)$ is $1$-Lipschitz, so $|J_K|\le|J|\le1$ by Lemma 3.5. The rest is N096 Lemma 3.6 verbatim (quoted in [NV] §3,
Lemma 3.6): Step 1 is Gauss–Green on the connected sides $\mathcal U_\pm$ of the boxes of Lemma 3.1, with $N_K$ constant on each side, for test fields
supported off the closed set $\Delta_{sing}$; Step 2 removes the compact $H^{D-1}$-null set $\Delta_{sing}\cap\bar B_R$ (Lemma 3.4) with cut-offs
$\varphi_\delta$, $\int|\nabla\varphi_\delta|\le C_D\delta$, the error term being bounded by $K\|\psi\|_\infty C_D\delta$ (where N096 Lemma 3.6 used $|N|\le n^2$;
the other two uses of $|N|\le n^2$ in N096, in §4, are replaced by $|N_K|\le K$ in the proof of Theorem 3.7); dominated convergence uses
$|J_K|\le1$ and Cor. 3.3(a). $\square$ [proved]

**Theorem 3.7 (variance identity).** Assume (FR) and $T\ge T_1$. Let $X,X'$ be independent $N(0,I_D)$, $X^t:=tX+\sqrt{1-t^2}X'$, $\gamma_t$ the
density of $(X,X^t)$, and $\Phi_K(t):=\mathbb E[N_K(X)N_K(X^t)]$. Then $\Phi_K\in C([0,1])\cap C^1((0,1))$, $\Phi_K'\ge0$,
$$\Phi_K'(t)=\iint_{\Delta_{reg}^2}J_K(\xi)J_K(\eta)\,\tilde K_T\big(p(\xi),p(\eta)\big)\,\gamma_t(\xi,\eta)\,dH^{D-1}(\xi)\,dH^{D-1}(\eta),\qquad\operatorname{Var}N_K(X)=\int_0^1\Phi_K'(t)\,dt,$$
and consequently
$$\operatorname{Var}N(f_T)\le\int_0^1\iint_{\Delta_{reg}^2}\big|\tilde K_T\big(p(\xi),p(\eta)\big)\big|\,\gamma_t(\xi,\eta)\,dH^{D-1}(\xi)\,dH^{D-1}(\eta)\,dt.\tag{3.1}$$

*Proof.* The first part is N096 §4 (quoted in [NV] §4) applied to the bounded $BV_{loc}$ function $N_K$ of Lemma 3.6, verbatim: continuity of $\Phi_K$
($\Delta$ closed and Lebesgue-null, $N_K$ locally constant off $\Delta$ and bounded by $K$; dominated convergence); the heat identity
$\partial_t\gamma_t=\sum_i\partial_{\xi_i}\partial_{\eta_i}\gamma_t$ with Gaussian bounds on compact $t$-intervals; two integrations by parts with
$DN_K=J_K\mathbf vH^{D-1}\llcorner\Delta_{reg}$, $|N_K|\le K$ and $|DN_K|(B_R)\le C_TR^{D-1}$; Mehler's formula $\Phi_K(t)=\sum_kt^k\|\Pi_kN_K\|^2$ for
$\Phi_K'\ge0$ and $\int_0^1\Phi_K'=\Phi_K(1)-\Phi_K(0)=\operatorname{Var}N_K$. The kernel factor is
$\langle\mathbf v(\xi),\mathbf v(\eta)\rangle=\langle Y(p),Y(q)\rangle/(|Y(p)||Y(q)|)=\tilde K_T(p(\xi),p(\eta))$; for $t<1$ the integrand is absolutely integrable,
since $|J_KJ_K\tilde K_T|\le1$, $\gamma_t(\xi,\eta)\le C_te^{-(|\xi|^2+|\eta|^2)/4}$ and Cor. 3.3(a). As $|J_K|\le1$ and $\Phi_K'\ge0$, $\operatorname{Var}N_K$ is at
most the right side of (3.1). Finally, $X\notin\Delta$ a.s., so $0\le N_K(X)\uparrow N(X)=N(f_T)$ a.s.; by monotone convergence
$\mathbb EN_K\to\mathbb EN$ and $\mathbb EN_K^2\to\mathbb EN^2<\infty$ (Prop. 4.2 of [BV]), so $\operatorname{Var}N_K\to\operatorname{Var}N$. $\square$ [proved]

### 3.5 Two-point Kac–Rice bound

For $p,q\in M$ write $B(p,q):=\operatorname{Cov}(U_X(p),U_X(q))=\mathcal M(p)\mathcal M(q)^T$ and, for $0\le t<1$,
$$\Sigma_t(p,q):=\operatorname{Cov}\big(U_X(p),U_{X^t}(q)\big)=\begin{pmatrix}A(p)&tB(p,q)\\tB(p,q)^T&A(q)\end{pmatrix}$$
(since $\operatorname{Cov}(X,X^t)=tI_D$). It is invertible for $t<1$ (Lemma 4.1(b)). Put, for $p\ne q$ and $0<t<1$,
$$p_t(p,q):=\frac{(K(p,p)K(q,q))^{1/2}}{(2\pi)^{m+1}(\det\Sigma_t(p,q))^{1/2}}\ \mathbb E\Big[|\det H_X(p)|\,|\det H_{X^t}(q)|\ \Big|\ U_X(p)=0,\ U_{X^t}(q)=0\Big].$$

**Proposition 3.8 (two-point bound) [TRANSPLANTED from TV Prop. 7.2 with the Jacobian of (★)].** Assume (FR), $T\ge T_1$, $0<t<1$. Then
$$\iint_{\Delta_{reg}^2}\big|\tilde K_T\big(p(\xi),p(\eta)\big)\big|\,\gamma_t\,dH^{D-1}dH^{D-1}\le\iint_{M\times M}|\tilde K_T(p,q)|\,p_t(p,q)\,dV_T(p)\,dV_T(q).$$

*Proof.* On $\Delta_{reg}$, $C_0(\xi)=\{p(\xi)\}$. For fixed $\eta\in\Delta_{reg}$ and Borel $h\ge0$,
$\int_{\Delta_{reg}}h(p(\xi),\xi)dH^{D-1}(\xi)\le\int_{\mathbb R^D}\sum_{p\in C_0(\xi)}h(p,\xi)\,dH^{D-1}(\xi)$, which equals the right side of (★). Apply this in $\xi$ and then in
$\eta$ (Tonelli; all integrands are $\ge0$ and Borel, $p(\cdot)$ being continuous on the Borel set $\Delta_{reg}$). The diagonal $\{p=q\}$ is
$dV_T\otimes dV_T$-null. For $p\ne q$ apply TV Lemma 7.1 (Gaussian disintegration: *for $W\sim N(0,\Gamma)$ on $\mathbb R^a$ with $\Gamma>0$, $T:\mathbb R^a\to\mathbb R^b$
linear onto and $\varphi\ge0$ Borel, $\int_{\ker T}\varphi\gamma_WdH^{a-b}=\sqrt{\det TT^*}\,p_{TW}(0)\,\mathbb E[\varphi(W)\mid TW=0]$*) with
$W=(X,X^t)$, $\Gamma=\begin{pmatrix}I&tI\\tI&I\end{pmatrix}>0$, $T=\mathcal M(p)\oplus\mathcal M(q)$ (onto, each block having rank $m+1$), $\ker T=L_p\times L_q$,
$\sqrt{\det TT^*}=(\det A(p)\det A(q))^{1/2}$, $TW=(U_X(p),U_{X^t}(q))$ with covariance $\Sigma_t$ and $p_{TW}(0)=(2\pi)^{-(m+1)}(\det\Sigma_t)^{-1/2}$, and
$\varphi=|\det H_\xi(p)||\det H_\eta(q)|$. The factors $(K(p,p)/\det A(p))^{1/2}(K(q,q)/\det A(q))^{1/2}$ from (★) and $(\det A(p)\det A(q))^{1/2}$ combine
to $(K(p,p)K(q,q))^{1/2}$. $\square$ [proved]

Combining (3.1) and Proposition 3.8: **under (FR), for $T\ge T_1$,**
$$\operatorname{Var}N(f_T)\le\iint_{M\times M}|\tilde K_T(p,q)|\Big(\int_0^1p_t(p,q)\,dt\Big)dV_T(p)\,dV_T(q).\tag{3.2}$$

---

## 4. Two-point non-degeneracy and density bounds, uniform in $T$ and the base point

### 4.1 Canonical correlations (intrinsic form of the two-point quantities)

**Lemma 4.1.** Let $U,U'$ be centred Gaussian vectors in $\mathbb R^n$ with $A:=\operatorname{Cov}U>0$, $A':=\operatorname{Cov}U'>0$, $B:=\operatorname{Cov}(U,U')$. Let
$\tilde B:=A^{-1/2}BA'^{-1/2}$ have singular values $1\ge\rho_1\ge\dots\ge\rho_n\ge0$ ($\|\tilde B\|\le1$ because
$\operatorname{Cov}(A^{-1/2}U,A'^{-1/2}U')=\begin{pmatrix}I&\tilde B\\\tilde B^T&I\end{pmatrix}\ge0$), and put $\tilde\sigma_i:=1-\rho_i^2\in[0,1]$, so
$\tilde\sigma_1\le\dots\le\tilde\sigma_n$.
(a) The $\tilde\sigma_i$ do not change if $(U,U')$ is replaced by $(LU,L'U')$ with $L,L'$ invertible.
(b) For $0\le t\le1$: $\det\begin{pmatrix}A&tB\\tB^T&A'\end{pmatrix}=\det A\,\det A'\prod_{i=1}^n(1-t^2+t^2\tilde\sigma_i)$. In particular this matrix is
invertible for $t<1$, and $\det\operatorname{Cov}(U,U')=\det A\det A'\prod_i\tilde\sigma_i$.
(c) The $\tilde\sigma_i$ are the eigenvalues of $A'^{-1/2}SA'^{-1/2}=I-\tilde B^T\tilde B$, where $S:=\operatorname{Cov}(U'\mid U)=A'-B^TA^{-1}B$. Hence, for every
linear subspace $\mathsf V\subset\mathbb R^n$ of dimension $n-1$, $\ \tilde\sigma_2\ge\min_{z\in\mathsf V\setminus0}z^TSz/z^TA'z$.

*Proof.* (a) Let $C:=LA^{1/2}$; polar decomposition $C=(CC^T)^{1/2}O$ with $O$ orthogonal, so $(LAL^T)^{-1/2}L=OA^{-1/2}$; similarly
$L'^T(L'A'L'^T)^{-1/2}=A'^{-1/2}O'^T$. Hence $\tilde B$ becomes $O\tilde BO'^T$: same singular values. (b) Factor
$\begin{pmatrix}A&tB\\tB^T&A'\end{pmatrix}=\operatorname{diag}(A^{1/2},A'^{1/2})\begin{pmatrix}I&t\tilde B\\t\tilde B^T&I\end{pmatrix}\operatorname{diag}(A^{1/2},A'^{1/2})$ and use the
Schur complement: $\det(I-t^2\tilde B^T\tilde B)=\prod_i(1-t^2\rho_i^2)$. (c) $A'^{-1/2}SA'^{-1/2}=I-\tilde B^T\tilde B$ has eigenvalues $1-\rho_i^2$.
Courant–Fischer: $\tilde\sigma_2=\max_{\dim\mathsf W=n-1}\min_{y\in\mathsf W\setminus0}y^T(I-\tilde B^T\tilde B)y/|y|^2$; take $\mathsf W=A'^{1/2}\mathsf V$, $y=A'^{1/2}z$.
$\square$ [proved]

For $p\ne q$ in $M$ define $\tilde\sigma_i(p,q):=\tilde\sigma_i(U_X(p),U_X(q))$, $i=1,\dots,m+1$. By (a) this does not depend on the frames
$\tilde e(p),\tilde e(q)$, and $U_X(q)$ may be replaced by $(F(w),\nabla F(w))$ in any chart $F=\tilde f_T\circ\phi$ with $\phi(w)=q$ (the chain rule
$\nabla_w(\tilde f_T\circ\phi)=d\phi(w)^T\nabla\tilde f_T(q)$ is an invertible linear map). Lemma 4.1(b) gives
$\det\Sigma_t(p,q)=\det A(p)\det A(q)\prod_i(1-t^2+t^2\tilde\sigma_i(p,q))$.

### 4.2 Time integral and Hessian factor

**Lemma 4.2 (time integral) [KV Lemma 5.4′ = TV Lemma 7.4, restated for numbers].** Let $\sigma_1,\dots,\sigma_{m+1}\in[0,1]$, $m\ge2$, with
$\sigma_2:=$ the second smallest, $\sigma_2>0$. Then
$$\int_0^1\prod_{i=1}^{m+1}(1-t^2+t^2\sigma_i)^{-1/2}dt\le C^{(1)}_m\,\sigma_2^{-\frac{m-1}2},\qquad C^{(1)}_m:=\tfrac12\big(\tfrac43\big)^{\frac{m+1}2}+2^m\int_0^\infty(1+u^2)^{-m/2}du .$$

*Proof (as in KV).* The product is at most $(1-t^2)^{-1/2}(1-t^2+t^2\sigma_2)^{-m/2}$. On $[0,\frac12]$ it is $\le(4/3)^{(m+1)/2}$. On $[\frac12,1]$ put $s=1-t$:
$1-t^2\ge s$ and $1-t^2+t^2\sigma_2\ge s+\sigma_2/4$, and $\int_0^{1/2}s^{-1/2}(s+\sigma_2/4)^{-m/2}ds\le2^m\sigma_2^{-(m-1)/2}\int_0^\infty(1+u^2)^{-m/2}du$
(substitute $s=\sigma_2u^2/4$). Finally $\sigma_2\le1$. $\square$ [proved]

**Lemma 4.3 (Hessian factor) [TV Lemma 7.3 with variance bound $\Lambda_1$].** For $T\ge T_1$, $p,q\in M$, $t\in(0,1)$:
$\mathbb E\big[|\det H_X(p)||\det H_{X^t}(q)|\,\big|\,U_X(p)=0,U_{X^t}(q)=0\big]\le c^H_m\Lambda_1^m$, $c^H_m:=(m!)^2(2m-1)!!$.

*Proof.* $E_p$ are $g_T$-normal coordinates at $p$, so (Christoffel symbols vanish at the centre) $H_X(p)=\nabla^2F_p(0)$ in the frame
$\tilde e(p)=dE_p(0)(\text{standard basis})$; by (H2), each entry has variance $\le\Lambda_1$; the same at $q$ for $X^t\sim N(0,I_D)$. Conditioning on a
Gaussian vector does not increase variances. For an $m\times m$ matrix with centred Gaussian entries of variance $\le\Lambda_1$,
$\mathbb E(\det H)^2\le m!\sum_\pi\prod_i(\mathbb EH_{i\pi(i)}^{2m})^{1/m}\le(m!)^2(2m-1)!!\Lambda_1^m$; Cauchy–Schwarz for the product. $\square$ [proved]

**Corollary 4.4.** For $T\ge T_1$, $p\ne q$, $0<t<1$: $p_t(p,q)\le C_7\prod_{i=1}^{m+1}(1-t^2+t^2\tilde\sigma_i(p,q))^{-1/2}$ with
$C_7:=(2\pi)^{-(m+1)}c^H_m\Lambda_1^{m+1}\lambda_1^{-(m+1)}$. If moreover $\tilde\sigma_2(p,q)>0$, then
$\int_0^1p_t(p,q)\,dt\le C_7C^{(1)}_m\tilde\sigma_2(p,q)^{-(m-1)/2}$.

*Proof.* $K(p,p),K(q,q)\le\Lambda_1$ and $\det A(p),\det A(q)\ge\lambda_1^{m+1}$ by (H1)–(H2); Lemma 4.1(b), Lemma 4.3, Lemma 4.2. $\square$ [proved]

### 4.3 Near the diagonal: $\tilde\sigma_2\gtrsim d_T^2$

**Proposition 4.5.** Let $r_1:=\min\{1,(\lambda_3/2)^{1/2}\Lambda_1^{-1/2}m^{-3/2}\}$ and $c_1:=\lambda_3/(8m\Lambda_1)$. For $T\ge T_1$ and $p,q\in M$ with
$0<d_T(p,q)\le r_1$: $\ \tilde\sigma_2(p,q)\ge c_1\,d_T(p,q)^2$.

*Proof.* Write $q=E_p(w)$ with $|w|=d_T(p,q)$ (§2.1) and $F:=F_p$. By §4.1, $\tilde\sigma_i(p,q)=\tilde\sigma_i(J_p(0),J_p(w))$. Let $S:=\operatorname{Cov}(J_p(w)\mid J_p(0))$,
$A':=\operatorname{Cov}J_p(w)$, $\mathsf V:=\{0\}\times\mathbb R^m$ (dimension $m$), and $z=(0,v)$, $v\ne0$. Then
$z^TSz=\|(I-\mathcal P)(v\cdot\nabla F(w))\|_2^2$, where $\mathcal P$ is the orthogonal projection in $L^2(\mathbb P)$ onto the span of the entries of $J_p(0)$.
Taylor's formula along $s\mapsto sw$:
$$v\cdot\nabla F(w)=v\cdot\nabla F(0)+Q+R,\qquad Q:=\langle\operatorname{sym}(w\otimes v),\nabla^2F(0)\rangle,\quad R:=\int_0^1(1-s)\sum_{i,j,l}w_iw_jv_l\,\partial_{ijl}F(sw)\,ds .$$
$(I-\mathcal P)(v\cdot\nabla F(0))=0$. By (H3) at the centre, $\|(I-\mathcal P)Q\|_2^2=\operatorname{Var}(Q\mid J_p(0))\ge\lambda_3|\operatorname{sym}(w\otimes v)|^2\ge\frac{\lambda_3}2|w|^2|v|^2$. By (H2)
($\operatorname{Var}\partial_{ijl}F(u)\le\Lambda_1$ for $|u|\le1$) and Minkowski, $\|R\|_2\le\frac12\Lambda_1^{1/2}(\sum_i|w_i|)^2\sum_l|v_l|\le\frac12\Lambda_1^{1/2}m^{3/2}|w|^2|v|$.
For $|w|\le r_1$ this is at most $\frac12(\lambda_3/2)^{1/2}|w||v|$, so $z^TSz\ge\frac{\lambda_3}8|w|^2|v|^2$. Also
$z^TA'z=\operatorname{Var}(v\cdot\nabla F(w))\le\Lambda_1(\sum_i|v_i|)^2\le m\Lambda_1|v|^2$ by (H2). Lemma 4.1(c) with $\mathsf V$ gives
$\tilde\sigma_2\ge\lambda_3|w|^2/(8m\Lambda_1)$. $\square$ [proved]

### 4.4 Near the diagonal: full rank by third-order jets

**Proposition 4.6.** There are $r_2\in(0,1]$ and $T_2\ge T_1$ such that for $T\ge T_2$, $p\in M$ and $0<|w|\le r_2$:
$\det\operatorname{Cov}\big(J_p(0),J_p(w)\big)>0$. Consequently $\tilde\sigma_1(p,q)>0$ whenever $0<d_T(p,q)\le r_2$.

*Proof.* Write $F=F_p$, $s=|w|$, $\hat w=w/s$, and
$$D_1(w):=s^{-3}\big[2\big(F(w)-F(0)-w\cdot\nabla F(0)\big)-w\cdot\big(\nabla F(w)-\nabla F(0)\big)\big],\qquad D_2(w):=s^{-1}\big(\nabla F(w)-\nabla F(0)\big),$$
$G(w):=(F(0),\nabla F(0),D_1(w),D_2(w))\in\mathbb R^{2m+2}$. The linear map $(J_p(0),J_p(w))\mapsto G(w)$ is invertible (inverse:
$\nabla F(w)=\nabla F(0)+sD_2$, $F(w)=F(0)+w\cdot\nabla F(0)+\frac12(s^3D_1+s\,w\cdot D_2)$), so it suffices to show $\operatorname{Cov}G(w)>0$.

*Taylor.* With $g(\tau):=F(\tau\hat w)$: $2(g(s)-g(0)-sg'(0))-s(g'(s)-g'(0))=\int_0^s(s-2\tau)g''(\tau)d\tau$, and inserting
$g''(\tau)=g''(0)+\tau g'''(0)+\int_0^\tau(\tau-\sigma)g''''(\sigma)d\sigma$, $\int_0^s(s-2\tau)d\tau=0$, $\int_0^s(s-2\tau)\tau\,d\tau=-s^3/6$:
$$D_1(w)=-\tfrac16\partial_{\hat w}^3F(0)+R_1,\quad\|R_1\|_2\le s\sup_{|u|\le s}\|\partial^4_{\hat w}F(u)\|_2;\qquad D_2(w)=\partial_{\hat w}\nabla F(0)+R_2,\quad\|(R_2)_i\|_2\le\tfrac s2\sup_{|u|\le s}\|\partial_{\hat w}^2\partial_iF(u)\|_2 .$$
By (H2) (orders $\le4\le m+4$, points in $\bar B(0,1)$), every component of $\mathcal E(w):=G(w)-G^0(\hat w)$, where
$G^0(\hat w):=\big(F(0),\nabla F(0),-\frac16\partial^3_{\hat w}F(0),\partial_{\hat w}\nabla F(0)\big)$, has $L^2$-norm $\le C_E s$, $C_E:=m^2\Lambda_1^{1/2}$.

*Limit.* The entries of $\operatorname{Cov}G^0(\hat w)$ are fixed linear combinations, with coefficients polynomial in $\hat w$, of
$\partial^\alpha_u\partial^\beta_vK_{T,p}(u,v)|_{u=v=0}$, $|\alpha|,|\beta|\le3$. By (2.2) they converge, uniformly in $p\in M$, frames and $\hat w\in S^{m-1}$, to the same
combinations of $\partial^\alpha_u\partial^\beta_vk(u-v)|_0$, i.e. to $\operatorname{Cov}G^0_\infty(\hat w)$, $G^0_\infty(\hat w):=\big(F_\infty(0),\nabla F_\infty(0),-\frac16\partial^3_{\hat w}F_\infty(0),\partial_{\hat w}\nabla F_\infty(0)\big)$.
*Claim: $\operatorname{Cov}G^0_\infty(\hat w)>0$ for every $\hat w\in S^{m-1}$.* For $(a,b,d,c)\in\mathbb R\times\mathbb R^m\times\mathbb R\times\mathbb R^m$, by §2.3,
$\operatorname{Var}\big(aF_\infty(0)+b\cdot\nabla F_\infty(0)-\frac d6\partial^3_{\hat w}F_\infty(0)+c\cdot\partial_{\hat w}\nabla F_\infty(0)\big)=(2\pi)^{-m}\int_{\mathcal A}|P(\zeta)|^2d\zeta$ with
$$P(\zeta)=\big[a-(\hat w\cdot\zeta)(c\cdot\zeta)\big]+i\big[b\cdot\zeta+\tfrac d6(\hat w\cdot\zeta)^3\big].$$
If the variance vanishes, the polynomial $P$ vanishes on the nonempty open set $\operatorname{int}\mathcal A$, hence identically. Real part: $a=0$ (at
$\zeta=0$) and $(\hat w\cdot\zeta)(c\cdot\zeta)\equiv0$, so $c=0$ ($\mathbb R[\zeta]$ is an integral domain). Imaginary part: its homogeneous parts of degrees 1 and 3
vanish, so $b=0$ and $d=0$. This proves the claim. By continuity in $\hat w$ and compactness of $S^{m-1}$, $\operatorname{Cov}G^0_\infty(\hat w)\ge2c_GI$ for some
$c_G>0$; hence there is $T_2\ge T_1$ with $\operatorname{Cov}G^0(\hat w)\ge c_GI$ for all $T\ge T_2$, $p$, $\hat w$.

*Conclusion.* For a unit vector $a\in\mathbb R^{2m+2}$, $(a^T\operatorname{Cov}G(w)a)^{1/2}=\|a\cdot G(w)\|_2\ge\|a\cdot G^0(\hat w)\|_2-\sum_k|a_k|\|\mathcal E_k(w)\|_2\ge
c_G^{1/2}-(2m+2)^{1/2}C_Es$. With $r_2:=\min\{1,c_G^{1/2}/(2(2m+2)^{1/2}C_E)\}$, $\operatorname{Cov}G(w)\ge\frac{c_G}4I$ for $0<s\le r_2$. The last sentence follows from
Lemma 4.1(b) and §4.1 with $q=E_p(w)$. $\square$ [proved]

### 4.5 All distances

**Proposition 4.7 (two-point non-degeneracy).** Put $r:=\min(r_1,r_2)$, $c_4:=c(r)\Lambda_1^{-2(m+1)}$ ($c(r),L(r)$ from (H4)), $c_5:=\min(c_1,c_4)$ and
$T_0:=\max(T_2,L(r),4/(\kappa r_0))$. For $T\ge T_0$ and all $p\ne q$ in $M$:
(a) (FR) holds, i.e. $\tilde\sigma_1(p,q)>0$; (b) $\tilde\sigma_2(p,q)\ge c_5\min(d_T(p,q),1)^2$.

*Proof.* If $d_T(p,q)\le r$: (a) is Proposition 4.6 and (b) is Proposition 4.5. If $d_T(p,q)\ge r$: (H4) with $v=w=0$ gives
$\det\operatorname{Cov}(J_p(0),J_q(0))\ge c(r)$; by Lemma 4.1(b) (with $t=1$) this equals $\det A(p)\det A(q)\prod_i\tilde\sigma_i(p,q)$, and
$\det A\le\Lambda_1^{m+1}$ (Hadamard and (H2)). So $\prod_i\tilde\sigma_i\ge c_4$, and since every $\tilde\sigma_i\le1$, $\tilde\sigma_2\ge\tilde\sigma_1\ge c_4$. $\square$ [proved]

**Corollary 4.8 (density bounds).** For $T\ge T_0$ and $p\ne q$:
$$\int_0^1p_t(p,q)\,dt\le C_8\max\big(1,d_T(p,q)^{1-m}\big),\qquad C_8:=C_7C^{(1)}_mc_5^{-(m-1)/2};$$
and for every $p\in M$ (near-diagonal integrability, uniform in $T$ and $p$)
$$\int_{B_T(p,1)}d_T(p,q)^{1-m}\,dV_T(q)\le mC_0 .$$

*Proof.* The first bound: Corollary 4.4 and Proposition 4.7(b). The second: by the layer-cake formula and $\operatorname{vol}_{g_T}B_T(p,\rho)\le C_0\rho^m$ (§2.7),
$\int_{B_T(p,1)}d_T^{1-m}dV_T\le\int_0^1C_0\,d\lambda+\int_1^\infty C_0\lambda^{-m/(m-1)}d\lambda=mC_0$. $\square$ [proved]

---

## 5. Proofs of (V1) and (V2); nodal domains

**Theorem 5.1 (V1).** For $T\ge T_0$,
$$\operatorname{Var}N(f_T)\le C_8\Big(mC_0\operatorname{vol}_g(M)\,(\kappa T)^m+(\kappa T)^{2m}\iint_{M\times M}|\tilde K_T(x,y)|\,dV(x)\,dV(y)\Big).$$

*Proof.* By Proposition 4.7(a), (FR) holds, so (3.2) applies. Insert Corollary 4.8. On $\{d_T(p,q)\le1\}$ use $|\tilde K_T|\le1$ and the
near-diagonal integrability: the contribution is at most $C_8mC_0\operatorname{vol}(M_T)=C_8mC_0(\kappa T)^m\operatorname{vol}_g(M)$. On $\{d_T>1\}$ the density factor is
$\le C_8$, and $dV_T\otimes dV_T=(\kappa T)^{2m}dV\otimes dV$. $\square$ [proved]

**Theorem 5.2 (V2).** Let $k_W:=(2\pi)^{-m}\omega_m(1-\alpha^m)$ and let $T_W$ be such that $\frac12k_WT^m\le K_T(x,x)\le2k_WT^m$ for all $x\in M$ and
$T\ge T_W$ (exists by (LW), §2.2). Then for $T\ge T_W$
$$\iint_{M\times M}|\tilde K_T|\,dV\,dV\le\operatorname{vol}_g(M)^{3/2}\,(8/k_W)^{1/2}\,T^{-m/2},$$
and for $T\ge\max(T_0,T_W)$: $\operatorname{Var}N(f_T)\le C\,T^{3m/2}$.

*Proof.* Cauchy–Schwarz: $\iint|\tilde K_T|\le\operatorname{vol}(M)\big(\iint\tilde K_T^2\big)^{1/2}$. By orthonormality,
$\iint K_T(x,y)^2dV(x)dV(y)=\sum_{i,j\in\Lambda_T}(\int\varphi_i\varphi_j)^2=D_T=\int_MK_T(x,x)dV(x)\le2k_WT^m\operatorname{vol}(M)$, and
$\tilde K_T^2\le K_T^2/(\frac12k_WT^m)^2$. So $\iint\tilde K_T^2\le8\operatorname{vol}(M)/(k_WT^m)$. Combine with Theorem 5.1. $\square$ [proved]

*The local Weyl law used, exactly.* Only (LW): $K_T(x,x)=k_WT^m(1+o(1))$ uniformly in $x\in M$, for the band of §0 with any $0\le\alpha<1$ and any real
$V\in C^\infty(M)$ (both conventions for $\alpha=0$). It is [BV] Lemma 2.4(d) at $u=v=0$, proved there from the small-time heat-kernel expansion
[BGV, Thm. 2.30] via Stone–Weierstrass and the window bound [BV] Lemma 2.4(c); no remainder is needed, and in fact only the two-sided bound
$K_T(x,x)\asymp T^m$ enters. (Hörmander [Hö68, Thm. 5.1] gives the remainder $O(T^{m-1})$; not used.)

**Corollary 5.3 (nodal domains).** For $T\ge\max(T_0,T_W)$, with $b:=b_1(M;\mathbb F_2)$:
$\operatorname{Var}\Omega(f_T)\le2\operatorname{Var}N(f_T)+b^2/2$. Hence $\operatorname{Var}\Omega(f_T)\le CT^m(1+T^m\iint|\tilde K_T|)$ and $\operatorname{Var}\Omega(f_T)\le CT^{3m/2}$.

*Proof.* Almost surely $0$ is a regular value ([BV] Prop. 4.2), and then $\Omega=N+1-\mathcal E$ with $0\le\mathcal E\le b$ ([BV] Lemma 6.1). So
$\operatorname{Var}\Omega\le(\sqrt{\operatorname{Var}N}+\sqrt{\operatorname{Var}\mathcal E})^2\le2\operatorname{Var}N+2\cdot b^2/4$. $\square$ [proved]

---

## 6. (V3) and examples

**Corollary 6.1 (V3).** If $\iint_{M\times M}|\tilde K_T|\le C'T^{-(m+1)/2}$ for $T\ge T_0'$, then for $T\ge\max(T_0,T_0')$,
$\operatorname{Var}N(f_T)\le C''T^{(3m-1)/2}$ and $\operatorname{Var}\Omega(f_T)\le C''T^{(3m-1)/2}$.
*Proof.* Theorem 5.1 and Corollary 5.3. $\square$ [proved]

### 6.1 Flat torus, annular cutoffs

**Lemma 6.2 (ball Lebesgue constants, real radii) [TV Lemma 9.2].** For real $R\ge1$, $\mathcal D_R(x):=\sum_{k\in\mathbb Z^m,|k|\le R}e^{ik\cdot x}$ satisfies
$\int_{[-\pi,\pi]^m}|\mathcal D_R|\le C_mR^{(m-1)/2}$.
*Proof.* TV Lemma 9.2 proves $\|\mathcal D_L\|_{L^1([-\pi,\pi]^m)}\le C_mL^{(m-1)/2}$ for $L\ge\sqrt m$ by Yudin's trick (the union $A_L$ of unit cubes
centred at the lattice points of the ball, the boundary layer $|A_L\triangle B_L|\le C_mL^{m-1}$ with Plancherel, and the Bessel bound for
$\widehat{\chi_{B_L}}$); no step uses that $L$ is an integer. For $1\le R<\sqrt m$, $\|\mathcal D_R\|_1\le(2\pi)^m\#\{|k|\le\sqrt m\}$. $\square$ [proved]

**Proposition 6.3 (torus).** Let $M=\mathbb R^m/2\pi\mathbb Z^m$ (flat), $V\equiv v_0$ constant, $0\le\alpha<1$. Then
$\iint|\tilde K_T|\le CT^{-(m+1)/2}$ for $T\ge T_0'$; hence $\operatorname{Var}N(f_T),\operatorname{Var}\Omega(f_T)\le CT^{(3m-1)/2}$.
*Proof.* $K_T(x,y)=(2\pi)^{-m}\mathcal D_{\mathsf A_T}(x-y)$ with $\mathsf A_T=\{k:\alpha^2T^2\le|k|^2+v_0\le T^2\}$ (or $\{|k|^2+v_0\le T^2\}$), $\mathcal D_{\mathsf A}:=\sum_{k\in\mathsf A}e^{ik\cdot x}$
(the band is a union of eigenspaces, so $K_T$ does not depend on the real basis). $\mathsf A_T=\{|k|\le R_1\}\setminus\{|k|<R_0\}$ with $R_1=(T^2-v_0)^{1/2}$,
$R_0=(\alpha^2T^2-v_0)_+^{1/2}$, and $\{|k|<R_0\}$ is either empty, or $\{0\}$, or $\{|k|\le R'\}$ with $1\le R'<R_0$. By Lemma 6.2,
$\|\mathcal D_{\mathsf A_T}\|_{L^1([-\pi,\pi]^m)}\le C(R_1^{(m-1)/2}+R_0^{(m-1)/2}+1)\le CT^{(m-1)/2}$. As $K_T(x,x)=(2\pi)^{-m}\#\mathsf A_T\ge\frac12k_WT^m$ for $T\ge T_W$,
$\iint|\tilde K_T|=(2\pi)^m\|\mathcal D_{\mathsf A_T}\|_1/\#\mathsf A_T\le CT^{-(m+1)/2}$. Then Corollary 6.1. $\square$ [proved]

(For $\alpha=0$, $v_0=0$ and integer $T$ this is the setting of N094 item (3), Theorem 2 there, now with non-explicit $T_0$.)

### 6.2 Round sphere

Let $M=S^m\subset\mathbb R^{m+1}$ (round), $V\equiv v_0$ constant, $\lambda:=(m-1)/2>0$. The eigenvalues are $l(l+m-1)+v_0$ with eigenspaces the
spherical harmonics $\mathcal H_l$, $d_l:=\dim\mathcal H_l$, and (addition theorem) the reproducing kernel of $\mathcal H_l$ is
$Z_l(x,y)=\frac{d_l}{|S^m|}G_l(\langle x,y\rangle)$, $G_l:=C^\lambda_l/C^\lambda_l(1)$. Put $\Pi_n:=\sum_{l=0}^nZ_l$ ($\Pi_{-1}:=0$). The band is
$\{l_0\le l\le l_1\}$ with integers $|l_1-T|\le C$, $|l_0-\alpha T|\le C$, so $K_T=\Pi_{l_1}-\Pi_{l_0-1}$.

**Lemma 6.4 (spherical Lebesgue constants).** $\sup_{x\in S^m}\int_{S^m}|\Pi_n(x,y)|\,dV(y)\le C_m(n+1)^{(m-1)/2}$ for all $n\ge0$.

*Proof.* Two classical facts on Jacobi polynomials $P^{(a,b)}_n$, $a,b>-1$:
- [Sze, (4.5.3)]: $\sum_{\nu=0}^n\frac{(2\nu+a+b+1)\Gamma(\nu+a+b+1)}{\Gamma(\nu+b+1)}P^{(a,b)}_\nu(t)=\frac{\Gamma(n+a+b+2)}{\Gamma(n+b+1)}P^{(a+1,b)}_n(t)$;
- [Sze, Thm. 7.32.2]: for $c>0$ fixed, $P^{(a,b)}_n(\cos\theta)=O(n^{-1/2}\theta^{-a-1/2})$ for $c/n\le\theta\le\pi/2$, and $O(n^a)$ for $0\le\theta\le c/n$ (if $a\ge-\frac12$);
  together with $P^{(a,b)}_n(-t)=(-1)^nP^{(b,a)}_n(t)$ [Sze, (4.1.3)].

With $a=b=\lambda-\frac12$: $C^\lambda_\nu=\frac{\Gamma(\lambda+\frac12)\Gamma(\nu+2\lambda)}{\Gamma(2\lambda)\Gamma(\nu+\lambda+\frac12)}P^{(\lambda-\frac12,\lambda-\frac12)}_\nu$ [Sze, (4.7.1)] and
$d_\nu G_\nu=\frac{\nu+\lambda}{\lambda}C^\lambda_\nu$, so the weights in (4.5.3) are a $\nu$-independent multiple of $d_\nu G_\nu$, and
$$\Pi_n(x,y)=c_{m,n}\,P^{(m/2,\,m/2-1)}_n(\cos\theta),\quad\theta=d(x,y),\qquad c_{m,n}=\frac{\Pi_n(x,x)}{P^{(m/2,m/2-1)}_n(1)}=\frac{|S^m|^{-1}\sum_{l\le n}d_l}{\binom{n+m/2}{n}}\le C_m(n+1)^{m/2}$$
(since $\sum_{l\le n}d_l\le C_m(n+1)^m$ and $\binom{n+m/2}{n}\ge c_m(n+1)^{m/2}$). Then, for $n\ge1$, with $a=m/2$, $b=m/2-1$ (both $\ge0$) and $c=1$,
$$\int_{S^m}|\Pi_n(x,y)|dV(y)=|S^{m-1}|\int_0^\pi|\Pi_n|\sin^{m-1}\theta\,d\theta\le C(n+1)^{m/2}\Big[n^{\frac m2}\!\int_0^{1/n}\!\theta^{m-1}+n^{-\frac12}\!\int_{1/n}^{\pi/2}\!\theta^{\frac{m-3}2}+n^{-\frac12}\!\int_{1/n}^{\pi/2}\!\phi^{\frac{m-1}2}+n^{\frac m2-1}\!\int_0^{1/n}\!\phi^{m-1}\Big]$$
($\phi=\pi-\theta$ in the last two terms, where $P^{(a,b)}_n(\cos\theta)=\pm P^{(b,a)}_n(\cos\phi)=O(n^{-1/2}\phi^{-b-1/2})$, resp. $O(n^b)$). The four terms are
$O(n^{-m/2})$, $O(n^{-1/2})$, $O(n^{-1/2})$, $O(n^{-m/2-1})$ ($\frac{m-3}2>-1$ as $m\ge2$), so the total is $O(n^{(m-1)/2})$. $\square$ [proved, from the cited
classical facts; the identity for $\Pi_n$ is checked numerically in `code_A/sphere_checks.py`]

**Proposition 6.5 (sphere).** On the round $S^m$ with $V$ constant and any $0\le\alpha<1$: $\iint|\tilde K_T|\le CT^{-(m+1)/2}$ for $T\ge T_0'$; hence
$\operatorname{Var}N(f_T),\operatorname{Var}\Omega(f_T)\le CT^{(3m-1)/2}$.
*Proof.* $K_T(x,x)=D_T/|S^m|$ is constant and $\ge\frac12k_WT^m$ for $T\ge T_W$. $\iint|\tilde K_T|=\frac{|S^m|}{D_T}\iint|K_T|\le\frac{|S^m|^2}{D_T}\sup_x\int(|\Pi_{l_1}(x,y)|+|\Pi_{l_0-1}(x,y)|)dV(y)
\le CT^{(m-1)/2}/T^m$ by Lemma 6.4. Then Corollary 6.1. $\square$ [proved]

*Remarks.* (a) On $S^m$ the normalized kernel is not small near antipodal pairs at the scale $T^{-1}$ ($|\tilde K_T|\asymp T^{-1}$ there for $\alpha=0$; [BV]
Remark 7.2 for $S^2$), but those pairs have measure $O(T^{-m})$ and do not affect the $L^1$ norm. (b) On a general manifold the pointwise
Hörmander bound $|K_T(x,y)|\le CT^{m-1}$ for $d(x,y)\ge\varepsilon$ (sharp on $S^m$) only gives $\iint|\tilde K_T|\le CT^{-1}$, which is weaker than
(V2) for $m\ge3$ and equal for $m=2$; this is why (V2) uses the $L^2$ bound. (c) What (V3) needs is an $L^1$ form of "the spectral projector
kernel behaves like the Euclidean one", e.g. $\sup_x\int|K_T(x,y)|dV(y)\le CT^{(m-1)/2}$ (a Lebesgue-constant bound for the band projector).
I have not checked whether such a bound is available for general $(M,g)$, and nothing here uses it.

---

## 7. Numerics [numerical; none of it is used in a proof]

`code_A/sphere_checks.py` (output `code_A/sphere_checks_output.txt`; `nice -n 10`, 2 threads, 24 s):

- (A) The identity $\Pi_n(x,y)=c_{m,n}P^{(m/2,m/2-1)}_n(\cos\theta)$ used in Lemma 6.4: maximal relative error $\le3\cdot10^{-14}$ for $m=2,\dots,5$,
  $n\le30$, on a grid of $41$ values of $\cos\theta$.
- (B) Spherical Lebesgue constants $L_n:=\int_{S^m}|\Pi_n(x,y)|dV(y)$: $L_n/(n+1)^{(m-1)/2}=1.40,1.45,\dots,1.58$ ($m=2$), $0.84,\dots,0.81$ ($m=3$),
  $0.47,\dots,0.40$ ($m=4$) for $n=8,\dots,1024$ (Lemma 6.4).
- (C) Band kernels on $S^m$ ($l\in[\lceil\alpha T\rceil,T]$): $T^{(m+1)/2}\iint|\tilde K_T|$ for $T=8,\dots,512$: $185\to247$ ($m=2,\alpha=0$), $245\to370$
  ($m=2,\alpha=\frac12$), $663\to942$ ($m=3,\alpha=0$), $780\to1144$ ($m=3,\alpha=\frac12$); increments shrink geometrically (Proposition 6.5).
- (D) Two-point canonical correlations on $S^2$ for the same bands, $T=10,\dots,80$: $\min_\theta\tilde\sigma_2/\min((T\theta)^2,1)\in[0.158,0.186]$
  (Propositions 4.5, 4.7); $\min_{T\theta\ge1}\tilde\sigma_1\in[1.2,2.0]\cdot10^{-4}$ and $\tilde\sigma_1/(T\theta)^6\in[1.2,2.0]\cdot10^{-4}$ for
  $0.2\le T\theta<1$ (full rank near the diagonal, with the order $(T\theta)^6$ predicted by the jet count of Proposition 4.6: the map
  $(J(0),J(w))\mapsto G(w)$ has determinant $\asymp s^{-(m+3)}$, so $\prod_i\tilde\sigma_i\asymp s^{2m+6}$, and $\tilde\sigma_2,\dots,\tilde\sigma_{m+1}\asymp s^2$).
- (E) Flat $\mathbb T^2$, $\mathsf A_T=\{\alpha T\le|k|\le T\}$: $T^{-1/2}\|\mathcal D_{\mathsf A_T}\|_{L^1}=76.5,\dots,80.3$ ($\alpha=0$) and $86.0,\dots,92.5$ ($\alpha=\frac12$) for
  $T=16,\dots,256$ (Proposition 6.3).

---

## 8. Literature (deliverable 5) — searches of Dec. 21, 2026

**Verdict.** The Euclidean counterpart of (V1) is KNOWN (Beliaev–McAuley–Muirhead). Upper bounds $o(T^{2m})$ for
$\operatorname{Var}N(f_T)$ of band-limited ensembles ($0\le\alpha<1$) on a general closed manifold, and power-saving bounds on the round
sphere $S^m$, are NEW AS FAR AS WE CAN TELL; this covers (V2), the round-sphere and annular-torus cases of (V3), and the corresponding bounds
for nodal domains. On $S^m$ and $\mathbb T^m$ with $V=0$, a bound $o(T^{2m})$ *without rate* can be derived from the literature (see (iii)), but it is not
stated there.

**(i) What is in print, by setting.**

- *Stationary fields on $\mathbb R^d$, counts in boxes $\Lambda_R$* — [BMM25] (arXiv:2303.07823, v2 source read). Corollary 1 (label `c:vf`;
  "Corollary 1.9" in the task's numbering) gives $\operatorname{Var}N_\star(R)\le\int_0^1\!\iint_{\Lambda_R^2}|K(x-y)|\,dp_t(x,y)\,dt$, with $p_t$ the two-point
  critical-point intensity under interpolation. Theorem 4 (label `t:vub`, "Variance upper bound"; "Theorem 1.10" in the task's numbering;
  the sheet cites it as [BMM25, Theorem 4]) gives $\operatorname{Var}N_\star(R)\le cR^d\int_{\Lambda_{2R}}\widetilde K$, $\widetilde K(x)=\sup_{|y-x|\le1}|K(y)|$. The remark after it
  says that $R^d\int\widetilde K$ may be replaced by $\iint_{\Lambda_R^2}|K(x-y)|\,dx\,dy$ (with the lower-dimensional faces). Corollary 2 gives
  $R^{2d-\beta}L(R)$ for regularly varying $K$ and $R^{(3d+1)/2}$ for the monochromatic wave. All of this is for **one fixed stationary field on
  $\mathbb R^d$** (Assumption 1); it does not apply to $T$-dependent, non-stationary ensembles on a compact manifold. (V1) is its compact-manifold
  counterpart with the normalized kernel, and the route is the same: pivotal intensity $\le$ critical-point intensity, then near-diagonal
  integrability. Applying [BMM25, Theorem 4] to the local limit field of §2.3 (spectral measure uniform on an annulus, $|k(z)|\lesssim|z|^{-(m+1)/2}$)
  gives $R^{(3m-1)/2}$ in $\mathbb R^m$-boxes, the same exponent as in (V3). That case is not stated in [BMM25].
  [BMM25, §1.2.1] also records: $\operatorname{Var}\le cR^{2d}$ is "straightforward" (comparison with critical points); Priya's $R^{4-1/8}$ for the nodal set of
  the random plane wave; and "weaker concentration bounds [rv19, bmr20] ... do not lead to improved bounds on the variance".
- *Compact manifolds, band-limited ensembles.* [NS16] (arXiv:1507.02017, source read), §1.5.2 (in "The final remarks about Theorems 2
  and 3"): "Finding an asymptotic formula (or even a decent estimate) for the variance of the total number of nodal components in such
  regimes remains an open problem." In §1.6 ("Pertinent works"): "We were unable to prove the exponential concentration for other
  ensembles considered here", i.e. other than the spherical harmonics of [NS09]; the obstruction named is small components. [McA26] (arXiv:2601.04002, source read, §"Further
  extensions"): the covariance formula of [BMR20], proved on manifolds, "may offer a route to establishing limit theorems for ensembles of
  Gaussian fields on manifolds with suitable stationary local limits". This is stated as a future direction.
- *Monochromatic ensembles (a different regime, $\alpha=1$).* Random spherical harmonics on $S^2$: $n^\sigma\lesssim\operatorname{Var}N\lesssim n^{4-\sigma}$, the
  upper bound with $\sigma=2/15$ from the exponential concentration of [NS09] ([NS20], introduction; source read). Monochromatic waves on balls,
  arithmetic waves and spherical harmonics on small geodesic balls: exponential concentration in [Pri] (arXiv:2012.10302; abstract and
  introduction read; MRW, ARW, RSH only, no band-limited ensemble), hence $R^{4-1/8}$ for the random plane wave. Arithmetic random waves
  on $\mathbb T^d$: concentration of [Roz] (a derived variance bound is recorded on the sheet).
- *Variance of the nodal volume (a local functional, not the component count).* Canzani–Hanin, recalled in the Wigman survey [Wig24]
  (arXiv:2206.10020, source read: nodal components appear only as a semi-local example; "In this survey we will only focus our attention to
  the local properties"). Stecconi–Todino [ST26] (arXiv:2607.09946, abstract read): exact order $1/N$ of the nodal-volume variance for every
  non-monochromatic window on any compact manifold. Not about $N(f_T)$.
- *Other citing works checked (abstracts or sources):* Gass–Marinucci–Peccati–Pistolato–Stecconi, arXiv:2512.17076 (uniform random waves;
  second-chaos cancellation for 0-homogeneous functionals, including component counts; no variance upper bound for $N$). Muirhead–Wigman,
  arXiv:2406.09659 (volume concentration of the giant excursion component for band-limited ensembles on $S^2$; not the count).
  Beliaev–McAuley–Muirhead arXiv:2205.09085 [BMM24] and McAuley arXiv:2403.03033 (Euclidean CLTs). Maini, arXiv:2507.00704 (Malliavin
  differentiability of the excursion measure). Enciso–Peralta-Salas–Romaniega, arXiv:1910.14622 (expectation). Rivera–Vanneuville,
  arXiv:1711.05009 (quasi-independence). Smutek, arXiv:2402.18219 (phase singularities, a local functional). Alon–Mikulincer–Urschel,
  arXiv:2511.02784 (random matrices).

**(ii) Searches done (all on Dec. 21, 2026; raw files in `/tmp/bvu`, not in the repository).**

- arXiv API, 39 queries sorted by date, up to 100–200 results each. Phrase queries combining "band-limited"/"band limited", "nodal
  components", "number of nodal domains", "excursion set components", "connected components", "number of connected components", "component
  count", "random waves", "Riemannian random waves", "covariance formula", "pivotal", "Betti numbers", "compact manifold", "Nazarov-Sodin",
  "zero set", "random spherical harmonics", "Kostlan", "nodal count", "Lebesgue constant"+"spectral projector" with variance/fluctuations.
  Author queries: McAuley, Muirhead, Stecconi, Wigman, Rivera, Priya, Gass, Smutek.
- Semantic Scholar citation lists: works citing [NS16] (178), [SW] (103), [BMR20] (27), [NS20] (14), [BMM24] (12), [Pri] (7), [BMM25] (3:
  arXiv:2601.04002, 2507.00704, 2403.03033). All titles were screened, and the variance/fluctuation/concentration/component titles were
  opened as above.
- OpenAlex: work records for [BMM25], [BMM24], [NS16], [NS20], [Pri], [ST26], [SW]. The cited-by query for [BMM25] (5 citers listed) failed
  twice because the shared daily budget of the API was exhausted. The Semantic Scholar list above (3 citers) was used instead.
- Parts of sources read: [BMM25] §1.2 (with Corollaries 1–2, Theorems 2–4 and the remark after Theorem 4), [NS16] §§1.5–1.6 (final
  remarks to Theorems 2 and 3; pertinent works), [NS20] introduction, [McA26] introduction and discussion, [Wig24] (searched for components/variance),
  arXiv:2512.17076 introduction, [Pri] abstract and introduction.
- Web search (two queries: variance upper bounds for nodal domains/components of band-limited functions on compact manifolds and
  spheres). Nothing new. One search summary claimed exponential concentration for band-limited ensembles on the sphere in [Pri]; the
  abstract and introduction of [Pri] show it covers only MRW, ARW and RSH, so the claim is false.

**(iii) Derivable but not stated.** On $S^m$ and $\mathbb T^m$ with $V=0$ there is an almost-sure bound $N(f_T)\le C_mT^m$. On $\mathbb T^m$, $f_T$ is a
trigonometric polynomial of degree $\le T$ in each variable, and refined Bézout applies as recorded on the sheet. On $S^m$, $f_T$ is the
restriction of a polynomial of degree $d\le T+C$ in $m+1$ variables. Almost surely the north pole is not a zero, so stereographic projection
maps $Z(f_T)$ onto the compact zero set of a polynomial $\tilde P$ of degree $\le2d$ on $\mathbb R^m$. For almost every direction, the critical points
of a linear coordinate $y_1$ on $Z(\tilde P)$ are nondegenerate, hence simple isolated zeros of $(\tilde P,\partial_2\tilde P,\dots,\partial_m\tilde P)$, and there are at most
$2d(2d-1)^{m-1}$ of them [Ful, Example 8.4.6]. Each component carries at least two of them, so $N(f_T)\le d(2d-1)^{m-1}$. With the
convergence of $N(f_T)/T^m$ to a constant ([NS16, Theorem 3]; [SW, (1.4) and Remark 1.3]), boundedness gives convergence in $L^2$, hence
$\operatorname{Var}N(f_T)=o(T^{2m})$, with no rate. On a general closed manifold no almost-sure bound $N\le CT^m$ is available, and
$\operatorname{Var}N=o(T^{2m})$ would need uniform integrability of $(N/T^m)^2$. We found it neither stated nor derivable from printed results,
and (V2) gives it with a rate. For the flat torus with $\alpha=0$ and $V=0$, (V3) is item (3) of the sheet (our own earlier result). New here
are general $(M,g,V)$ in (V1)–(V2), annuli and constant $V$ on the torus, and the round sphere in (V3).

---

## 9. Steps an auditor should attack hardest

1. **Truncation (Lemma 3.6, Theorem 3.7).** On the torus and the sphere the pivotal identity of N096 §4 was applied to $N$ itself, which there
   is bounded by Bézout/Courant. Here it is applied to $N_K=\min(N,K)$. Check that every step of N096 §4 and N096 Lemma 3.6 uses only:
   $|N_K|\le K$; $N_K$ locally constant off the closed null set $\Delta$; $DN_K=J_K\mathbf vH^{D-1}\llcorner\Delta_{reg}$ with $|J_K|\le1$; and
   $|DN_K|(B_R)\le CR^{D-1}$. Check that $\operatorname{Var}N_K\to\operatorname{Var}N$ needs exactly $\mathbb EN^2<\infty$ ([BV] Prop. 4.2, via [GS, Thm. 1.6]).
   Also check that nothing requires $J_K$ to be the jump of $N$: only $|J_K|\le1$ and $\Phi_K'\ge0$ are used.
2. **The Jacobian in (★) (Lemma 3.2).** The identity $P^\perp\mathsf B=-\mathcal M^TA^{-1}\binom0{H}$ and Jacobi's complementary minor
   $\det(A^{-1})_{\nabla\nabla}=A_{00}/\det A$. The Riemannian Hessian is used in a $g_T$-orthonormal frame; the connection term multiplies
   $df_\xi(p)=0$. The reference measure is $dV_T\otimes dz$. Sanity check: for the torus it reduces to TV Lemma 6.2.
3. **The jump on a manifold (Lemma 3.5).** The claim is that TV Lemma 6.5 (one Morse ball) uses the flat structure nowhere: the Morse chart
   is local; Ehresmann with boundary is applied to the compact manifold $M\setminus\operatorname{int}E$; the gluing lemma is topological. Check
   transversality at $\partial E$, and that $k_0=K(\cdot,p_0)/K(p_0,p_0)^{1/2}$ is positive near $p_0$ (it is, by (H1)).
4. **Full rank near the diagonal (Proposition 4.6).** The divided differences $D_1,D_2$, the Taylor remainders (orders $\le4\le m+4$ at
   points of $\bar B(0,1)$, where (H2) applies), the uniformity in $p$, frame and $\hat w$ through (2.2), and the polynomial argument for
   $\operatorname{Cov}G^0_\infty(\hat w)>0$. Numerics (D) on $S^2$ agree with the predicted order $\prod_i\tilde\sigma_i\asymp s^{2m+6}$.
5. **Far range (Proposition 4.7).** (H4) = [BV] Prop. 4.5 is used at $v=w=0$. Check the quantifiers ($c(r),L(r)$ for the fixed
   $r=\min(r_1,r_2)$) and the step $\det\operatorname{Cov}(J_p(0),J_q(0))=\det A(p)\det A(q)\prod\tilde\sigma_i$ with $\det A\le\Lambda_1^{m+1}$. The charts
   $E_p,E_q$ differ from the frames used for $U_X$; Lemma 4.1(a) covers this.
6. **Frame and chart independence (§4.1, Lemma 4.3).** The $\tilde\sigma_i$ are invariant under invertible linear changes of either vector,
   and $|\det H|$ is invariant under orthogonal changes of frame. At $q$ the Hessian bound uses the chart $E_q$ (normal at $q$), not $E_p$.
7. **The local Weyl law (§2.2, Theorem 5.2).** Only $K_T(x,x)\asymp T^m$ uniformly is used, from [BV] Lemma 2.4(d) at $u=v=0$ (heat kernel,
   Stone–Weierstrass, window bound), for $V\ne0$, $\alpha>0$, and both conventions for $\alpha=0$ (§2.6; [BV] Remark 7.4(a)).
8. **Spherical Lebesgue constants (Lemma 6.4).** The summation formula [Sze, (4.5.3)]; the identification of its weights with
   $d_\nu G_\nu$ through [Sze, (4.7.1)]; $P^{(a,b)}_n(1)=\binom{n+a}n$; and the ranges in [Sze, Thm. 7.32.2], used on $[1/n,\pi/2]$ directly and on
   $[\pi/2,\pi]$ after the reflection [Sze, (4.1.3)]. The identity for $\Pi_n$ is checked numerically (A), the growth (B).
9. **Torus with real radii (Lemma 6.2).** TV Lemma 9.2 is stated for $L\ge\sqrt m$. Check that its proof (Yudin) never uses integrality of
   $L$, and the reduction of $\{|k|<R_0\}$ to a ball of real radius $R'<R_0$ or to $\{0\}$.
10. **Integrability and Tonelli in (3.2).** For $t<1$ the integrands are absolutely integrable (Gaussian decay and Cor. 3.3(a)). The
    exchange of $\int_0^1dt$ with the space integral is Tonelli, since every integrand in (3.2) is nonnegative.

---

## 10. Proposed N094 sheet text (item number left as (N))

**(a) Statement, to be added after item (7) inside the same quote environment** (setting and notation of item (7): $P=-\Delta_g+V$, band
$\alpha^2T^2\le\mu_j\le T^2$, $0\le\alpha<1$):

```latex
\item[(N)] \emph{Band-limited ensembles: upper bounds.} Let $K_T$ be the covariance kernel of $f_T$ and
$\tilde K_T(x,y)=K_T(x,y)/(K_T(x,x)K_T(y,y))^{1/2}$. For every $T\ge T_0$,
$\operatorname{Var}N(f_T)\le C\,T^m\big(1+T^m\iint_{M\times M}|\tilde K_T(x,y)|\,dV(x)\,dV(y)\big)$ and
$\iint_{M\times M}|\tilde K_T|\,dV\,dV\le C\,T^{-m/2}$; hence $\operatorname{Var}N(f_T)\le C\,T^{3m/2}$. On the round $\mathbb S^m$ and on
the flat $\mathbb T^m=\R^m/2\pi\Z^m$, with $V$ constant, $\iint|\tilde K_T|\le C\,T^{-(m+1)/2}$, hence
$\operatorname{Var}N(f_T)\le C\,T^{(3m-1)/2}$. The same bounds hold for $\operatorname{Var}\Omega(f_T)$. The constants $C$, $T_0$
depend on $(M,g,V,\alpha)$ and are not effective.
```

and, in the paragraph after the items, replace "No upper bound of order $T^m$ is known for these ensembles; the normalized kernel decays only like
$(1+T\,d(x,y))^{-(m+1)/2}$ near the diagonal." by

```latex
So $T^m\lesssim\operatorname{Var}N(f_T)\lesssim T^{3m/2}$ on every closed manifold, by (7) and (N), and
$\operatorname{Var}N(f_T)\lesssim T^{(3m-1)/2}$ on round spheres and flat tori. No upper bound of order $T^m$ is known for these
ensembles; the normalized kernel decays only like $(1+T\,d(x,y))^{-(m+1)/2}$ near the diagonal, and its $L^1$ norm on
$M\times M$ is at least of order $T^{-m}$.
```

(The last clause holds because $|\tilde K_T(x,y)|\ge\frac14$ for $d(x,y)\le c/T$ and $T$ large, by the local limit of §2.2 and $k(0)>0$, so
(V1) cannot give better than $T^m$.)

**(b) Proof in brief (new bullet, after the bullet for item (7)):**

```latex
\item \emph{Upper bounds for band-limited ensembles} (item (N)). The variance identity of (3) is transplanted to a closed manifold.
On the regular part of the discriminant there is one singular zero and the jump is at most $1$ (one Morse ball). The singular part is
null because the two-point covariance of $(f_T,\nabla f_T)$ has full rank at every pair of distinct points, for $T\ge T_0$. The area
formula on the discriminant has Jacobian $|\det\operatorname{Hess}f(p)|\,(K(p,p)/\det A(p))^{1/2}$, where
$A(p)=\operatorname{Cov}(f,\nabla f)(p)$. For general $(g,V)$ there is no almost-sure bound on $N$, so the finite-dimensional identity
is applied to $\min(N,k)$, which is bounded with jumps at most $1$, and $k\to\infty$ by monotone convergence, since $\E N^2<\infty$
(as in (7)). The weight at a pair of singular points is $\tilde K_T(p,q)$, the cosine of the angle between the normals of the
discriminant. Two-point bounds, uniform in $T$ and in the base point, are proved in the metric $(4T)^2g$. The time integral of the
two-point critical-point density is at most $C\max(1,d_T^{1-m})$, by a time-integral lemma that uses only the second-smallest
gap $1-\rho_2^2$ in the canonical correlations of $(f,\nabla f)(p)$ and $(f,\nabla f)(q)$; these are frame-free. This gap is at least
$c\min(d_T,1)^2$: near the diagonal by Taylor's formula and the conditional non-degeneracy of the Hessian, at larger distances by the
two-point non-degeneracy of (7). For full rank near the diagonal, third-order divided differences converge, uniformly on $M$, to a jet
of the limit field (spectral measure uniform on an annulus). That jet has positive definite covariance, because a polynomial that
vanishes on an open set is zero. Splitting at $d_T=1$ gives the first bound. The second follows by Cauchy--Schwarz and
$\iint K_T^2=\int K_T(x,x)\,dV(x)$, with $K_T(x,x)\asymp T^m$ uniformly (the local limit used for (7)). On $\mathbb S^m$, Szeg\H{o}'s
summation formula \cite[(4.5.3)]{Sze} gives $\sum_{l\le n}Z_l(x,y)=c_{m,n}P_n^{(m/2,m/2-1)}(\cos d(x,y))$ with $c_{m,n}\lesssim n^{m/2}$,
and \cite[Theorem~7.32.2]{Sze} gives $\int|\sum_{l\le n}Z_l(x,y)|\,dV(y)\lesssim n^{(m-1)/2}$. On $\mathbb T^m$, the Lebesgue constants of
lattice balls of real radius $R$ are $\lesssim R^{(m-1)/2}$, by Yudin's argument as in (3). Nodal domains: as in (7).
```

**(c) Novelty and credit (new bullet, after the bullet for item (7)):**

```latex
\item Item (N): we found no upper bound $o(T^{2m})$ for $\operatorname{Var}N(f_T)$ of band-limited ensembles on a general closed
manifold, and no power saving on spheres, in the literature (searches of Dec.~21, 2026). \cite[\S1.5.2]{NS16} (arXiv numbering) calls a
``decent estimate'' for this variance an open problem, and \cite{McA26} lists manifold ensembles as a future direction. On $\mathbb S^m$ and $\mathbb T^m$ with
$V=0$, the bound $o(T^{2m})$ without rate follows from \cite[Theorem~3]{NS16} (see \cite[(1.4) and Remark~1.3]{SW}) and an almost-sure
bound $N(f_T)\le C_mT^m$ (refined B\'ezout \cite[Example~8.4.6]{Ful}, after stereographic projection on $\mathbb S^m$); this consequence is
not stated there. The first bound of (N) is the compact-manifold counterpart of
\cite[Theorem~4]{BMM25} and of the remark after it, where $R^d\int\widetilde K$ is replaced by $\iint|K(x-y)|$; it is proved along their
route, with the pivotal intensity bounded by the two-point critical-point intensity and near-diagonal integrability. \cite{BMM25}
concerns one fixed stationary field on $\R^d$. Applied to the local limit field (annulus spectral measure), \cite[Theorem~4]{BMM25}
gives $R^{(3m-1)/2}$, the exponent of (N) on spheres; that case is not stated there. New are the identity on a general closed manifold
with a potential (truncation in place of an almost-sure bound), the frame-free two-point bounds uniform in $T$ and in the base point,
full two-point rank near the diagonal, the bound $T^{-m/2}$ for the $L^1$ norm of the normalized kernel from the local Weyl law, and,
on spheres, the Lebesgue-constant bound via Szeg\H{o}'s formulas. For $\alpha=0$, $V=0$ on $\mathbb T^m$, (N) is the ball case of (3).
```

(§1.5.2 of [NS16] is the second subsubsection of "The final remarks about Theorems 2 and 3", the fifth subsection of Section 1 of
the arXiv source; [TV] cites the same place as "NS16 §1.5.2". Its number in the journal version was not checked.)

**(d) "What remains": replace the bullet "For band-limited ensembles on compact manifolds: an upper bound of order $T^m$ for
$\operatorname{Var}N(f_T)$; monochromatic windows ... effective constants in (7)." by**

```latex
\item For band-limited ensembles on compact manifolds: the order of $\operatorname{Var}N(f_T)$, which lies between $T^m$ (7) and
$T^{3m/2}$ (N), with $T^{(3m-1)/2}$ on round spheres and flat tori. An $L^1$ bound $\iint|\tilde K_T|\lesssim T^{-(m+1)/2}$
(a Lebesgue-constant bound for the band projector) on a general manifold would give $T^{(3m-1)/2}$ there; reaching $T^m$ requires
the signs of $\tilde K_T$ and of the jumps, which the proof of (N) discards. Monochromatic windows ($\alpha=1$), where the proofs of (7) and
(N) fail (no smooth multiplier fits in the band, and antipodal-type correlations need not decay). Effective constants in (7) and (N).
```

**(e) Other edits.** In the "Our progress" header sentence, add "and a power-saving upper bound" after "a volume-order lower bound for
band-limited ensembles on every closed manifold". In the audit records, add "item (N): \texttt{targets/bandlimited-variance-upper/AUDIT.md}".

**(f) New bibitem** (the others used, [NS16], [BMM25], [McA26], [Ful], [SW], [GS], [BGV], are already on the sheet):

```latex
\bibitem{Sze} G.~Szeg\H{o}, \emph{Orthogonal Polynomials}, 4th ed., Amer.\ Math.\ Soc.\ Colloq.\ Publ.\ \textbf{23},
Amer.\ Math.\ Soc., Providence, RI, 1975.
```

---

## 11. References (beyond §2)

- [BMM25] D. Beliaev, M. McAuley, S. Muirhead, *A covariance formula for the number of excursion set components of Gaussian fields and
  applications*, Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025), no. 1, 713–745; arXiv:2303.07823 (v2 source read: Corollary 1 = `c:vf`,
  Theorem 4 = `t:vub`, Corollary 2, §1.2.1). Journal data as on the sheet.
- [BMM24] D. Beliaev, M. McAuley, S. Muirhead, Ann. Probab. 52 (2024), 882–922; arXiv:2205.09085.
- [BMR20] D. Beliaev, S. Muirhead, A. Rivera, Ann. Probab. 48 (2020), 2845–2893; arXiv:1811.08169.
- [Fed] H. Federer, *Geometric Measure Theory*, Springer, 1969, 3.2.3 and 3.2.5 (area formula).
- [Ful] W. Fulton, *Intersection Theory*, 2nd ed., Springer, 1998, Example 8.4.6 (refined Bézout).
- [GS] L. Gass, M. Stecconi, Probab. Theory Related Fields 190 (2024), 1167–1197; arXiv:2305.17586, Theorem 1.6.
- [Hö68] L. Hörmander, *The spectral function of an elliptic operator*, Acta Math. 121 (1968), 193–218 (mentioned, not used).
- [McA26] M. McAuley, arXiv:2601.04002 (2026).
- [NS09] F. Nazarov, M. Sodin, Amer. J. Math. 131 (2009), 1337–1357; arXiv:0706.2409.
- [NS16] F. Nazarov, M. Sodin, J. Math. Phys. Anal. Geom. 12 (2016), 205–278; arXiv:1507.02017 (source read: statements of Theorems 1–3,
  §1.5 final remarks to Theorems 2 and 3, §1.6 pertinent works).
- [NS20] F. Nazarov, M. Sodin, J. Math. Phys. 61 (2020), 123302; arXiv:2006.07730.
- [Pri] Lakshmi Priya M.E., *Concentration for nodal component count of Gaussian Laplace eigenfunctions*, arXiv:2012.10302.
- [Roz] Y. Rozenshein, IMRN 2017, no. 22, 6990–7027; arXiv:1604.00638.
- [ST26] M. Stecconi, A. P. Todino, *Statistics on Yau's conjecture: variance asymptotics*, arXiv:2607.09946.
- [SW] P. Sarnak, I. Wigman, Comm. Pure Appl. Math. 72 (2019), 275–342; arXiv:1510.08500.
- [Sze] G. Szegő, *Orthogonal Polynomials*, 4th ed., AMS Colloq. Publ. 23, 1975: (4.1.3), (4.5.3), (4.7.1), Theorem 7.32.2.
- [Wig24] I. Wigman, *On the nodal structures of random fields: a decade of results*, J. Appl. Comput. Topol. 8 (2024), no. 6, 1917–1959;
  arXiv:2206.10020.
- [BGV] N. Berline, E. Getzler, M. Vergne, *Heat Kernels and Dirac Operators*, Springer, 1992, Theorem 2.30 (through [BV]).

---

## 12. Progress log (PT)

- 10:22 start; read plan, sheets N094/N095, [BV], [TV], [KV], [NV] §§3–4, audits.
- 10:31 first save (setting, cited inputs, ledger draft); literature fetch running in /tmp.
- 10:36 checkpoint: §3 saved (discriminant, area formula with general Jacobian, jump, truncation, pivotal identity, two-point bound (3.2)).
- 10:41 checkpoint: §§4–6 saved ((FR) and $\tilde\sigma_2\ge c\min(d_T,1)^2$; (V1); (V2); nodal domains; (V3) with torus and sphere examples).
- 10:53 checkpoint: §7 numerics and §8 literature saved (verdict: Euclidean (V1) KNOWN [BMM25]; (V2), sphere/annulus (V3) NEW AS FAR AS WE
  CAN TELL). Self-review of §§3–6 done (fixes: (FR) cross-reference to Prop. 4.7(a); range $b\le2$ in §2.2). Remaining: §9 attack list, §10
  sheet text, final ledger/STATUS.
- 10:56 §9 attack list, §10 proposed sheet text, §11 references saved; ledger tags and STATUS (PROVED) updated. Final proofreading next.
- 10:58 Final proofreading: Lemma 3.6 parenthetical corrected (N096 used $|N|\le n^2$ in three places; all three are covered by $|N_K|\le K$);
  [NS16] places pinned to §1.5.2 (variance open) and §1.6 (no exponential concentration beyond spherical harmonics); TV Lemma 9.2 re-read for
  real radii; author names of the citing works checked. Complete version.
