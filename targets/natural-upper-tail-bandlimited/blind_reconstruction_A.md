Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — natural upper tails for band-limited ensembles, N095

**Independence note.** I read `targets/ROLES.md`, the brief `blind_statements_A.md`, `targets/trig-upper-tail/constructor_A.md` (all), the outline and Part I (§§1–2) of `targets/bandlimited-upper-tail/constructor_A.md`,
items (13), (14), (19), (24), (25) of the N095 problem sheet (item (25) only up to its display with the exponents $k_i^{2/m}$), and the lines of `targets/kostlan-lower-tail/constructor_A.md` that mention its statements 9.1 and 9.2 (a keyword search). I did **not** open `constructor_A.md`, `code_A/`, `AUDIT.md`, `audit_hostile_A.md` or `code_audit_A/`
of this target (I saw only the listing of file names of the folder), nor `NATURAL_SPEED_BRIEF.md`, the other `natural-upper-tail-*` folders, `STATE.md`, `PROGRESS.md`, planning notes, or the git history. The proofs below are my own; the only outside inputs are listed in §0.

## Verdict table

| Claim | Verdict | Where, and what is proved |
|---|---|---|
| **P5** torus, (i) all $m\ge2$, (ii) $m=2$ | **VALID** | Theorems 3.4, 3.5 (arbitrary disjoint unit cells) |
| **P5** for (R) and (S) | **VALID** | §8 ((i), (ii)), §9.5 ((i), (ii)) |
| **P1** | **VALID**, every $m\ge2$, uniformly over (E$_T$) | Theorem 7.1 |
| **P2** | **VALID** | Theorem 7.2 (uses NS16 Theorem 3 for the mean) |
| **P3** | **VALID** | Theorem 9.1 (uses sheet (19) for the mean in the band case) |
| **P4** | **VALID** | Theorem 8.2 (uses NS16 Theorem 1 for the mean) |
| **P6** | **VALID** for cube, ball, annulus on $\mathbb T^2$ and bands $0\le\alpha<1$ on $\mathbb S^2$; the wording must exclude the other ensembles of (19) | §10 (lower tails quoted from (13), (19)) |
| **P7** | **VALID as far as a short search shows**, with the restriction on "known at speed $T$" stated in §11 | §11 |

**Route in brief.** (1) *Stopping cubes:* cells with too many peaks are grouped into maximal dyadic cubes $Q$ with $n(Q)\asymp M_1|Q|$, which reduces everything to well separated cubes of all sizes $\ell$, on which $F$ is approximated by polynomials of degree $d\asymp B\ell$ with error $e^{-cB\log B\,\ell}$. (2) *Selection:* most peaks of $Q$ then have values
$\le e^{-H}$, $H\gtrsim B\log B\,\ell$; a random choice with a Besicovitch covering argument gives $k\asymp\ell$ of them whose mutual logarithmic interaction is $\le\eta H$ each. (3) *Density:* Kergin interpolation at each cluster times a window in the band, corrected by a Neumann series over clusters, bounds the joint density of $(F,\nabla F)$ at all selected points. (4) Positions are paid by $\nabla F=0$,
the values give $e^{-ckH}=e^{-cB\log B\,\ell^2}$ per cube, and $\sum\ell_b^2\ge(\sum\ell_b^m)^{2/m}\gtrsim V^{2/m}$; the entropy of the positions of the cubes is absorbed by $B\log B$. (5) *Upper tail:* Gaussian concentration compares $F$ with a typical $F_0$; components in good tiles persist; those in the few bad tiles and at the walls are counted by peaks and controlled by P5.

## 0. Conventions and imported results

$|x|_\infty$ sup norm (on tori: distance to the nearest lattice translate), $|x|$ Euclidean norm. $\mathcal P(y,r)=\{z\in\mathbb C^m:|z_l-y_l|\le r\ \forall l\}$. "To first order at $x$" means: equality of values and of gradients at $x$. $C,c$ denote constants that depend only on
$m,\Lambda_0,g_\pm,\delta_0$ unless said otherwise. WLOG $\delta_0\le1$, $\Lambda_0\ge1$.

Imported, with hypotheses:
- **(W)** Warren 1968 (also Milnor 1964): if $P_1,\dots,P_s$ are real polynomials of degree $\le d$ on $\mathbb R^e$ ($d\ge1$, $s\ge e$), then $\mathbb R^e\setminus\bigcup\{P_i=0\}$ has at most $C(e,s)d^e$ components (Warren's bound is $(4\exp(1)ds/e)^e$).
- **(B)** Besicovitch's covering theorem for closed cubes centred at the points of a finite set in $\mathbb R^m$: some subfamily covers the set and has overlap at most $C_B(m)$.
- **(I)** Gaussian concentration (Borell, Sudakov–Tsirelson): if $\gamma$ is a standard Gaussian measure on $\mathbb R^N$ and $\gamma(A)\ge p_0>0$, then $\gamma(\{x:\operatorname{dist}(x,A)>\rho\})\le\exp(-\frac12(\rho-\sqrt{2\log(1/p_0)})^2)$ for $\rho\ge\sqrt{2\log(1/p_0)}$.
- **(PW)** Paley–Wiener–Schwartz: if $\kappa\in\mathcal S(\mathbb R^m)$ has $\hat\kappa\in C_c^\infty$, then $|\kappa(x+is)|\le C_Ne^{C|s|}(1+|x|)^{-N}$.
- For P2 only: Nazarov–Sodin 2016 (arXiv:1507.02017), Theorems 1 and 3.

# Part I. The torus: the core estimate P5

## 1. Setting and elementary facts

Let $\mathbb T_T=\mathbb R^m/2\pi T\mathbb Z^m$, $V=(2\pi T)^m$, $F(y)=f_T(y/T)=\sum_k\sigma_k\zeta_ke^{ik\cdot y/T}$, $\sigma_k^2=T^{-m}g_T(k)$. Counts for $f_T$ on $\mathbb T^m$ and for $F$ on $\mathbb T_T$ coincide. $F$ is a.s. a nonzero real trigonometric polynomial with frequencies $|k|\le\Lambda_0T$; it extends
to an entire function on $\mathbb C^m$.

**(1.1) Cameron–Martin space.** $H=\{h=\sum c_ke^{ik\cdot y/T}:c_{-k}=\bar c_k,\ c_k=0\text{ if }g_T(k)=0\}$, $\|h\|_H^2=T^m\sum|c_k|^2/g_T(k)$. As $\int_{\mathbb T_T}|h|^2=(2\pi T)^m\sum|c_k|^2$:
$\|h\|_{L^2(\mathbb T_T)}^2\le(2\pi)^mg_+\|h\|_H^2$ for all $h\in H$, and $\|h\|_H^2\le(2\pi)^{-m}g_-^{-1}\|h\|^2_{L^2(\mathbb T_T)}$ for every real trigonometric polynomial $h$ whose frequencies $k/T$ lie in $B(\xi_0,\delta_0)\cup B(-\xi_0,\delta_0)$.

**(1.2) The number of nodal domains is $O(V)$, deterministically.** Let $P\subset\mathbb T_T$ be a coordinate subtorus of dimension $e\ge1$. If $F|_P\not\equiv0$, then $F|_P$ has at most $C T^e$ nodal domains (components of $\{y\in P:F(y)\ne0\}$). *Proof.* With $y_l=2T\arctan t_l$,
$F|_P=q(t)\prod_l(1+t_l^2)^{-n}$, $n=\lceil\Lambda_0T\rceil$, $\deg q\le2en$, on $P$ minus the coordinate hyperplanes $y_l=\pi T$ (which are nowhere dense). Each nodal domain is open, so it contains a component of $\{q\ne0\}\subset\mathbb R^e$, and these are at most $C(2en)^e$ by (W). $\square$

**(1.3) Local size.** For $y\in\mathbb T_T$ put $Y(y)=\int_{\mathbb R^m}|F(t)|^2(1+|t-y|_\infty)^{-m-1}dt$ ($F$ lifted to $\mathbb R^m$).
(a) For $R,\ell\ge1$ and $z\in\mathcal P(y,R\ell)$: $|F(z)|\le e^{C_1R\ell}Y(y)^{1/2}$.
(b) There is $\theta>0$ such that for points $y_b$, $b\in A$, with pairwise $|y_b-y_{b'}|_\infty\ge1$ and $t_b\ge0$: $\mathbb P\{Y(y_b)\ge t_b\ \forall b\in A\}\le\prod_{b\in A}e^{C_1-\theta t_b}$; also $\mathbb E\exp(\theta\sum_{b\in A}Y(y_b))\le e^{C_1|A|}$.
*Proof.* (a) Take $\kappa\in\mathcal S$ with $\hat\kappa\in C_c^\infty$, $\hat\kappa=1$ on $B(0,\Lambda_0)$. Then $F(z)=\int F(t)\kappa(z-t)dt$, and by (PW) and Cauchy–Schwarz $|F(x+is)|^2\le Ce^{C|s|}\int|F(t)|^2(1+|x-t|_\infty)^{-m-1}dt$; use $(1+|x-t|)^{-1}\le(1+|x-y|)(1+|t-y|)^{-1}$.
(b) $\Phi=\sum_AY(y_b)=\int_{\mathbb T_T}|F|^2w$ with $w(t)=\sum_{b}\sum_{n\in\mathbb Z^m}(1+|t+2\pi Tn-y_b|)^{-m-1}\le C$ (the lifted points $y_b-2\pi Tn$ are $1$-separated), so $\Phi\le C\int_{\mathbb T_T}|F|^2=C(2\pi)^m\sum_kg_T(k)|\zeta_k|^2$. Hence $\Phi$ is a
nonnegative quadratic form in independent standard real Gaussians with eigenvalues $\beta_i\le\beta=C(2\pi)^mg_+$ and trace $\mathbb E\Phi\le C|A|$ (as $\operatorname{Var}F(t)=T^{-m}\sum g_T\le C$). For $\theta\le1/(4\beta)$, $\mathbb Ee^{\theta\Phi}=\prod(1-2\theta\beta_i)^{-1/2}\le e^{2\theta\mathbb E\Phi}\le e^{C|A|}$; Chebyshev gives the rest. $\square$

## 2. Hermite interpolation at many clusters inside the band

**Lemma 2.1 (Kergin interpolation with doubled nodes).** Let $\ell>0$, $x_1,\dots,x_k\in[-\ell,\ell]^m$ and $g$ holomorphic near $\mathcal P(0,3\ell)$, $|g|\le G$ there. There is a polynomial $\mathcal Kg$ of degree $\le2k-1$, linear in $g$, with $\mathcal Kg=g$ to first order at every $x_i$, and
$|\mathcal Kg(z)|\le G\,(2+2|z|_\infty/\ell)^{2k}$ for $z\in\mathbb C^m$.
*Proof.* Let $(a_0,\dots,a_{2k-1})=(x_1,x_1,x_2,x_2,\dots)$, $\Delta_j$ the standard simplex (volume $1/j!$) and
$\mathcal Kg(z)=\sum_{j=0}^{2k-1}\int_{\Delta_j}D^jg\big(\textstyle\sum_{i\le j}t_ia_i\big)[z-a_0,\dots,z-a_{j-1}]\,dt$. For $g(z)=e^{\lambda\cdot z}$, $\lambda\in\mathbb C^m$, the Hermite–Genocchi formula shows that $\mathcal Kg(z)=p(\lambda\cdot z)$ with $p$ the one-variable Hermite (Newton form) interpolant of $e^u$ at the
nodes $\lambda\cdot a_i$; since each node is doubled, $p=e^u$ and $p'=e^u$ at $u=\lambda\cdot x_i$, so $\mathcal Kg=g$ and $\nabla\mathcal Kg=\lambda p'(\lambda\cdot x_i)=\nabla g$ at $x_i$. Linear combinations of exponentials are dense in the functions holomorphic near $\mathcal P(0,3\ell)$ for uniform convergence with all
derivatives on a neighbourhood of $[-\ell,\ell]^m$ (they are dense among polynomials), so this holds for all $g$. For $\xi\in[-\ell,\ell]^m$ and $|h|_\infty\le1$, $\lambda\mapsto g(\xi+\lambda h)$ is holomorphic for $|\lambda|\le2\ell$, so $|D^jg(\xi)[h,\dots,h]|\le j!G(2\ell)^{-j}$, and by polarization
$|D^jg(\xi)[h_1,\dots,h_j]|\le e^jj!G(2\ell)^{-j}\prod|h_i|_\infty$. So the $j$-th term is $\le G(e(|z|_\infty+\ell)/(2\ell))^j\le Ga^j$ with $a=2(1+|z|_\infty/\ell)\ge2$, and $\sum_{j<2k}a^j\le a^{2k}$. $\square$

**2.2 Windows.** Let $q_0=16m+24$, $\omega_1=\delta_0/(16\sqrt m\,q_0)$, and and let $c_1\in(0,1)$ be small, depending only on $m,\delta_0$ (we need $c_1\le\min(\delta_0/16,\,1/(2q_0),\,\omega_1/4)$, and $c_1$ small enough for the statement on $\Theta_b$). A *cluster* $b$ consists of a point $y_b\in\mathbb T_T$, a size $1\le\ell_b\le c_1T$ and a set $S_b$ of $k_b\ge1$ points with $|z-y_b|_\infty\le\ell_b$ for $z\in S_b$ and
$k_b\le\ell_b$. Put $D_n(t)=\frac1{2n+1}\sum_{|j|\le n}e^{ijt/T}=\frac{\sin((2n+1)t/2T)}{(2n+1)\sin(t/2T)}$, $q_b=\lceil q_0\ell_b\rceil\in[q_0\ell_b,2q_0\ell_b]$, $n_b=\lfloor\omega_1T/\ell_b\rfloor$, and
$$\phi_b(y)=\prod_{l=1}^mD_{n_b}(y_l-y_{b,l})^{q_b},\qquad\Theta_b(y)=\big(T\sin((y_l-y_{b,l})/T)\big)_{l\le m},\qquad\mathcal P_b=\mathcal P(y_b,4\ell_b),\qquad\|w\|_b=\sup_{\mathcal P_b}|w|.$$
- *Spectrum.* $\phi_b\cdot(p\circ\Theta_b)$, $p$ a polynomial of degree $\le2k_b$, is a trigonometric polynomial with frequencies $|k/T|\le\sqrt m\,n_bq_b/T+2k_b/T\le\delta_0/8+2c_1\le\delta_0/4$.
- *(φ1)* On $\mathcal P_b$: $|D_{n_b}-1|\le e^{4n_b\ell_b/T}-1\le e^{4\omega_1}-1\le\frac12$, so $2^{-mq_b}\le|\phi_b|\le2^{mq_b}$. On $\mathbb T_T$: $|\phi_b|\le1$.
- *(φ2)* Let $z=t+is$, $|s|_\infty\le S\le4c_1T$, $r=|t-y_b|_\infty>0$. Since $|\sin(u+iv)|\le e^{|v|}$, $|\sin(u+iv)|\ge|\sin u|$, $2n_b+1\ge\omega_1T/\ell_b$, the coordinate with $|t_l-y_{b,l}|=r$ gives a factor $\le(\pi\ell_b/(\omega_1r))^{q_b}e^{q_b(n_b+\frac12)S/T}$, and the other coordinates give
  $\le e^{q_bn_bS/T}$ each. As $q_b(n_b+\frac12)/T\le2q_0\omega_1+q_0c_1\le1$: $|\phi_b(z)|\le e^{mS}(\pi\ell_b/(\omega_1r))^{q_b}$.
- *$\Theta_b$.* For $c_1$ small, $\Theta_b$ is injective on a neighbourhood of $\mathcal P_b$, its image contains $\mathcal P(0,3\ell_b)$, it maps $S_b$ into $[-\ell_b,\ell_b]^m$, and $|\Theta_b(z)|_\infty\le2(r+S)$ for $z$ as in (φ2).

For $w$ holomorphic near $\mathcal P_b$ define $v_b[w]=\big(\mathcal K_b[(w/\phi_b)\circ\Theta_b^{-1}]\circ\Theta_b\big)\phi_b$, $\mathcal K_b$ being the operator of Lemma 2.1 with $\ell=\ell_b$ and nodes $\Theta_b(S_b)$. By the chain rule $v_b[w]=w$ **to first order on $S_b$**; $v_b[w]$ is a trigonometric polynomial with frequencies in
$B(0,\delta_0/4)$; and by Lemma 2.1, for $z$ as in (φ2), $|v_b[w](z)|\le2^{mq_b}\|w\|_b\,(2+4(r+S)/\ell_b)^{2k_b}|\phi_b(z)|$.

**(2.3) Two bounds.** There are $C_2$ and $K_0$ (depending only on $m,\delta_0$) such that for $K\ge K_0$:
(v1) $\|v_b[w]\|_{L^2(\mathbb T_T)}\le C_2^{\ell_b}\|w\|_b$;
(v2) if $b'$ is another cluster and $d=|y_b-y_{b'}|_\infty\ge K\max(\ell_b,\ell_{b'})$, then $\|v_b[w]\|_{b'}\le\|w\|_b\,e^{4m\ell_{b'}}\,K^{-q_0\ell_b/8}\,d^{-q_0/8}$.
*Proof.* (v1) $S=0$. For $r\le3\pi\ell_b/\omega_1$ use $|\phi_b|\le1$; for larger $r$ use (φ2) and $q_b\ge q_0k_b\ge2k_b+2m+2$; integrate. (v2) On $\mathcal P_{b'}$: $S\le4\ell_{b'}$, $r\ge d-4\ell_{b'}\ge d/2$, $r+S\le2d$. So
$|v_b[w]|\le\|w\|_be^{4m\ell_{b'}}(10d/\ell_b)^{2k_b}(2^{m+1}\pi\ell_b/(\omega_1d))^{q_b}$. As $2k_b\le2\ell_b\le q_b/2$, this is $\le\|w\|_be^{4m\ell_{b'}}(C\ell_b/d)^{q_b/2}\le\|w\|_be^{4m\ell_{b'}}(\ell_b/d)^{q_0\ell_b/4}$ if $d/\ell_b\ge K_0\ge C^2$. Finally $\ell_b\log(d/\ell_b)\ge\frac12\ell_b\log K+\frac12\log d$,
because $\ell\mapsto\ell\log(d/\ell)$ increases on $[1,d/e]$. $\square$

**Lemma 2.4 (simultaneous interpolation).** There are $K\ge8$ and $C_3$, depending only on $m,\delta_0$, such that the following holds. Let $(b)_{b\in I}$ be a finite family of clusters with $|y_b-y_{b'}|_\infty\ge K\max(\ell_b,\ell_{b'})$ for $b\ne b'$. Let $b_0\in I$ and let $g$ be holomorphic near $\mathcal P_{b_0}$. There is a (complex)
trigonometric polynomial $\mathcal V$ with frequencies $k/T\in B(0,\delta_0/4)$ such that $\mathcal V=g$ to first order on $S_{b_0}$, $\mathcal V=0$ to first order on $S_b$ for every $b\in I\setminus\{b_0\}$ with $\ell_b\le\ell_{b_0}$, and $\|\mathcal V\|_{L^2(\mathbb T_T)}\le C_3^{\ell_{b_0}}\|g\|_{b_0}$.
*Proof.* Let $I_0=\{b\in I:\ell_b\le\ell_{b_0}\}$ and $W_b=e^{(4m+1)\ell_b}(1+|y_b-y_{b_0}|_\infty)^{-m-1}$. For $w=(w_b)_{b\in I_0}$, $w_b$ holomorphic near $\mathcal P_b$, let $|||w|||=\max_bW_b^{-1}\|w_b\|_b$ and $(\mathcal Tw)_{b'}=-\sum_{b\in I_0,b\ne b'}v_b[w_b]$ near $\mathcal P_{b'}$. By (v2), $K^{q_0/8}\ge e^{4m+1}$ (large $K$),
$(1+|y_b-y_{b_0}|)^{-m-1}\le(1+|y_{b'}-y_{b_0}|)^{-m-1}(1+d_{bb'})^{m+1}$ and $q_0/8=2m+3$,
$$\|(\mathcal Tw)_{b'}\|_{b'}\le|||w|||\,e^{4m\ell_{b'}}(1+|y_{b'}-y_{b_0}|)^{-m-1}\sum_{b\ne b'}(1+d_{bb'})^{m+1}d_{bb'}^{-2m-3}\le\tfrac12W_{b'}|||w|||,$$
because the $y_b$ are $K$-separated: at most $(3t/K)^m$ of them have $d_{bb'}\le t$ ($t\ge K$), so the sum is $\le CK^{-m-2}$, which is $\le\frac12$ for $K$ large. Take $w^{(0)}_{b_0}=g$, $w^{(0)}_b=0$ otherwise, $w^{(n)}=\mathcal T^nw^{(0)}$ and $\mathcal V=\sum_{n\ge0}\sum_{b\in I_0}v_b[w^{(n)}_b]$. The series converges in the
finite-dimensional space of trigonometric polynomials with the stated frequencies, since $|||w^{(n)}|||\le2^{-n}|||w^{(0)}|||$. To first order on $S_{b'}$, $\sum_bv_b[w_b^{(n)}]=w_{b'}^{(n)}-w_{b'}^{(n+1)}$, so $\mathcal V=w^{(0)}_{b'}$ there. By (v1),
$\|\mathcal V\|_{L^2}\le2|||w^{(0)}|||\sum_{b\in I_0}C_2^{\ell_b}W_b\le2e^{-(4m+1)\ell_{b_0}}\|g\|_{b_0}(C_2e^{4m+1})^{\ell_{b_0}}\sum_b(1+|y_b-y_{b_0}|)^{-m-1}\le C_3^{\ell_{b_0}}\|g\|_{b_0}$. $\square$

*Why this works although the points inside a cluster may be arbitrarily close:* the corrections $v_b$ interpolate holomorphic functions, not arbitrary data, so their size does not see the distances inside $S_b$; and polynomials times one fixed window stay in the band, so the iteration never leaves $B(0,\delta_0/4)$.

**Lemma 2.5 (joint densities).** Let $T\ge T_1$ and let $(b)_{b\in I}$ be as in Lemma 2.4. The vector $\big(F(z),\partial_1F(z),\dots,\partial_mF(z)\big)_{z\in S_b,\,b\in I}$ has a density bounded by
$$\prod_{b\in I}\prod_{z\in S_b}e^{\mathrm{cost}(z)},\qquad\mathrm{cost}(z)=(m+1)\Big[C_4\ell_b+2\sum_{z'\in S_b\setminus\{z\}}\log\frac{C_4\ell_b}{|z-z'|}\Big],$$
and every sub-vector consisting, at each $z$, of $F(z)$ and of some of the derivatives satisfies the same bound. $C_4$ depends only on $m,\Lambda_0,g_\pm,\delta_0$.
*Proof.* Let $L_1,L_2,\dots$ be the coordinate functionals, ordered so that $\ell_b$ is non-decreasing. The density is at most $(2\pi)^{-N/2}(\det\Gamma)^{-1/2}$ and $\det\Gamma=\prod_\alpha\operatorname{dist}(L_\alpha,\operatorname{span}(L_\beta)_{\beta<\alpha})^2$ (distances in $L^2(\mathbb P)$, i.e. in the dual of $H$). If $h\in H$, $L_\beta(h)=0$
for $\beta<\alpha$ and $L_\alpha(h)=1$, then this distance is $\ge1/\|h\|_H$. Let $\alpha$ belong to $z\in S_{b_0}$. Let $g_0(y)=\prod_{z'\in S_{b_0}\setminus\{z\}}\big(\frac{(z-z')\cdot(y-z')}{|z-z'|^2}\big)^2$; put $g_\alpha=g_0$ if $L_\alpha h=h(z)$ and $g_\alpha=(y_l-z_l)g_0$ if $L_\alpha h=\partial_lh(z)$. Then $g_\alpha$ vanishes to first order on
$S_{b_0}\setminus\{z\}$, $L_\alpha g_\alpha=1$, and, with the value functional ordered before the derivatives at each point, $L_\beta g_\alpha=0$ for the $\beta<\alpha$ at $z$. Let $\kappa\in T^{-1}\mathbb Z^m$ with $|\kappa-\xi_0|\le\sqrt m/T\le\delta_0/4$, let $\mathcal V$ be given by Lemma 2.4 for $g=e^{-i\kappa\cdot y}g_\alpha$, and $h=\operatorname{Re}(e^{i\kappa\cdot y}\mathcal V)$. The
frequencies of $h$ lie in $B(\pm\xi_0,\delta_0)$, so $h\in H$ and $\|h\|_H\le C\|\mathcal V\|_{L^2}$ by (1.1). To first order $h=g_\alpha$ on $S_{b_0}$ ($g_\alpha$ is real there) and $h=0$ on the $S_b$ with $\ell_b\le\ell_{b_0}$, $b\ne b_0$; so $h$ is admissible. On $\mathcal P_{b_0}$, $|e^{-i\kappa\cdot y}|\le e^{C\ell_{b_0}}$ and
$|g_\alpha|\le5\ell_{b_0}\prod_{z'}(5m\ell_{b_0}/|z-z'|)^2$. So $\|h\|_H\le e^{C\ell_{b_0}}\prod_{z'}(C\ell_{b_0}/|z-z'|)^2$. Multiply over $\alpha$. For sub-vectors use the same $h$. $\square$

## 3. Peaks: selection, and the core estimate

**3.1 Peaks on parallel planes.** To treat all dimensions at once, fix $e\in\{2,\dots,m\}$ and a finite family $\mathcal A$ of parallel $e$-dimensional coordinate subtori of $\mathbb T_T$ such that every sup-ball of radius $r\ge1$ meets at most $C_{\mathcal A}r^{m-e}$ of them. **The case needed for P5 is $e=m$,
$\mathcal A=\{\mathbb T_T\}$, $C_{\mathcal A}=1$**; $e<m$ is used only for P1 with $m\ge3$. For $P\in\mathcal A$ and each nodal domain of $F|_P$ choose a point where $|F|_P|$ is maximal on the closure (a *peak*). A.s. $F|_P\not\equiv0$ for all $P\in\mathcal A$; then a peak $p$ is an interior point of its domain, $F(p)\ne0$ and
$\nabla_PF(p)=0$. Let $\mathcal X$ be the set of all peaks, $n(E)=\#(\mathcal X\cap E)$. By (1.2), $\#\mathcal X\le C_5T^m$, $C_5=C_5(C_{\mathcal A})$. Constants may now also depend on $C_{\mathcal A}$.

**Lemma 3.1 (few high peaks).** Let $Q\subset\mathbb T_T$ be a closed cube with side $\le2c_1T$ meeting $N$ planes of $\mathcal A$, and let $p$ be a real polynomial of degree $\le d$, $d\ge1$, with $|F-p|\le\tau$ in a neighbourhood of $Q$. Then $\#\{q\in\mathcal X\cap Q:|F(q)|>2\tau\}\le C_6Nd^e$.
*Proof.* Fix $P\in\mathcal A$, a sign $\sigma$, and an open $e$-cube $U\supset Q\cap P$ on which $|F-p|\le\tau$. If $q\in P\cap Q$ is a peak with $\sigma F(q)>2\tau$, then $\sigma p(q)>\tau$; the component of $\{y\in U:\sigma p(y)>\tau\}$ containing $q$ is connected and $\sigma F\ge\sigma p-\tau>0$ on it, so it lies in the nodal domain
of $q$. Different peaks in $P$ belong to different domains, hence to different components. These are components of the complement in $\mathbb R^e$ of the zero sets of $\sigma p-\tau$ and of $2e$ affine functions, so there are at most $Cd^e$ by (W). $\square$

**Lemma 3.2 (selection).** Let $\eta\in(0,1]$. There are $c_2,c_3\in(0,1]$ (depending on $m,\eta$) and $C_7$ such that the following holds for $B\ge16$, $R=\sqrt B$ and $M_1=C_7B^e$. Let $Q$ be a closed cube with centre $y_Q$ and side $\ell\in[1,c_1T]$, and suppose $n(Q)\ge M_1\ell^m$. Let $E_Q=\sup_{\mathcal P(y_Q,4R\ell)}|F|$. Then
there are an integer $1\le k\le\max(1,c_2\ell)$, a number $H\in2^{\mathbb Z}$ and $k$ distinct peaks forming a set $S\subset\mathcal X\cap Q$ with
$$H\ge\tfrac12B\ell\log R,\quad kH\ge c_3B\ell^2\log R,\quad|F(z)|\le4E_Qe^{-H}\ (z\in S),\quad\sum_{z'\in S\setminus\{z\}}\log\frac{R\ell}{|z-z'|_\infty}\le\eta H\ (z\in S).$$
*Proof.* Let $n=n(Q)$, $\mathcal X_Q=\mathcal X\cap Q$, $\varepsilon_0=1/(8C_B)$, $Q(p,r)$ the closed sup-ball, $\nu_p(r)=n(Q\cap Q(p,r))/n$. A cube $Q(p,r)$, $r\le\ell$, meets at most $C_{\mathcal A}\ell^{m-e}$ planes. Put
$$D=\Big(\frac{\varepsilon_0n}{C_6C_{\mathcal A}\ell^{m-e}}\Big)^{1/e},\qquad C_7=2^eC_6C_{\mathcal A}/\varepsilon_0,\quad\text{so that }D\ge2B\ell.$$
For $p\in\mathcal X_Q$ let $r_0(p)=\min\{r:\nu_p(r)^{1/e}D\ge2\}\in(0,\ell]$ (it is positive since $n^{-1/e}D<1$, and $\le\ell$ since $\nu_p(\ell)=1$). For $r_0(p)\le r\le\ell$ let $d(p,r)=\lfloor\nu_p(r)^{1/e}D\rfloor\ge\frac12\nu_p(r)^{1/e}D$, and let $\Psi_p=\max_{r_0(p)\le r\le\ell}d(p,r)\log\frac{R\ell}r$, attained at $r(p)$
(attained because $\nu_p$ is a right-continuous step function). Let $\mathrm{near}(p)=\{q\in\mathcal X_Q:|q-p|_\infty<r_0(p)\}\ni p$; it has at most $2^en/D^e$ elements.

*(a) Properties.* (a1) $\Psi_p\ge\lfloor D\rfloor\log R\ge\frac12D\log R\ge B\ell\log R$. (a2) $\nu_p(r)\le\big(\frac{2\Psi_p}{D\log(R\ell/r)}\big)^e$ for $r_0(p)\le r<R\ell$ (for $r>\ell$, $\nu_p=1$ and (a1) gives it). (a3) If $q\in\mathcal X_Q\cap Q(p,r(p))$ then $\Psi_q\ge\frac12\Psi_p$: with $r'=\min(2r(p),\ell)$,
$Q\cap Q(p,r(p))\subset Q(q,r')$, so $d(q,r')\ge d(p,r(p))$, and $\log\frac{R\ell}{r'}\ge\log\frac{R\ell}{2r(p)}\ge\frac12\log\frac{R\ell}{r(p)}$ because $R\ge4$. (a4) *Taylor.* Let $p\in\mathcal X_Q$, $r\le\ell$, $d\ge1$, and let $t$ be the Taylor polynomial of $F$ at $p$ of degree $<d$. For $|h|_\infty\le1$, $\lambda\mapsto F(p+\lambda h)$ is
holomorphic and bounded by $E_Q$ for $|\lambda|\le2R\ell$, so $|F-t|\le E_Q\sum_{j\ge d}(r'/2R\ell)^j\le2E_Q(r/R\ell)^d$ on $Q(p,r')$, $r'<2r$ close to $r$. With $r=r(p)$, $d=d(p,r(p))$ the error is $\le2E_Qe^{-\Psi_p}$.

*(b) A dominant level.* Let $N_h=\#\{p\in\mathcal X_Q:\Psi_p\ge2^h\}$, $h_0$ the largest integer with $N_{h_0}=n$, $h_*=\min\{h\ge h_0:N_{h+1}\le\frac12N_h\}$, $x=2^{h_*-h_0}$, $H=2^{h_*}$, $\mathcal X_*=\{p\in\mathcal X_Q:H\le\Psi_p<2H\}$. Then $N_{h_*}\ge n/x$, $\#\mathcal X_*\ge\frac12N_{h_*}$, $N_{h_*-1}\le2N_{h_*}$, and by (a1)
$H=x2^{h_0}\ge\frac12xB\ell\log R$.

*(c) Half of $\mathcal X_*$ is small.* Call $p\in\mathcal X_*$ *bad* if $|F(p)|>4E_Qe^{-H}$. If $p$ is bad, every bad $q\in Q(p,r(p))$ has $|F(q)|>2\cdot2E_Qe^{-\Psi_p}$, so by (a4) and Lemma 3.1 the number of such $q$ is $\le C_6C_{\mathcal A}\ell^{m-e}d(p,r(p))^e\le\varepsilon_0n\,\nu_p(r(p))=\varepsilon_0n(Q\cap Q(p,r(p)))$. By (B), choose bad
$p_1,\dots,p_s$ such that the cubes $Q(p_i,r(p_i))$ cover the bad set with overlap $\le C_B$. By (a3) all peaks of $Q$ in these cubes have $\Psi\ge H/2$. So $\#\{\text{bad}\}\le\varepsilon_0C_BN_{h_*-1}\le2\varepsilon_0C_BN_{h_*}\le4\varepsilon_0C_B\#\mathcal X_*=\frac12\#\mathcal X_*$. Let $\mathcal G$ be the set of $p\in\mathcal X_*$ that are not bad:
$|\mathcal G|\ge\frac12\#\mathcal X_*\ge n/(4x)$.

*(d) Random choice.* Let $c_2=\min(\frac18,\frac\eta{64})$ and $k=\max(1,\lfloor c_2\ell x^{-1/e}\rfloor)$. If $k=1$, take any point of $\mathcal G$; then $c_2\ell x^{-1/e}<2$, so $x\ge\max(1,(c_2\ell/2)^e)$, $x\ell\ge(c_2/2)^e\ell^2$, and $kH\ge\frac12(c_2/2)^eB\ell^2\log R$. If $k\ge2$, then
$kH\ge\frac12c_2\ell x^{-1/e}\cdot\frac12xB\ell\log R\ge\frac14c_2B\ell^2\log R$. Let $k\ge2$ and draw $y_1,\dots,y_{2k}$ independently and uniformly from $\mathcal G$.
- The expected number of indices $i$ for which some $i'\ne i$ has $y_{i'}\in\mathrm{near}(y_i)$ or $y_i\in\mathrm{near}(y_{i'})$ is $\le2(2k)^2\frac{2^en}{D^e|\mathcal G|}\le\frac{32\cdot2^ek^2x}{D^e}\le\frac k2$, because $kx\le c_2\ell x^{1-1/e}\le(c_2\ell)^e\le(2\ell)^e/(64\cdot2^e)$ (as $k\ge2$ gives $x^{1/e}\le c_2\ell$) and $D\ge2\ell$.
- For $p\in\mathcal G$, with $s=\log(R\ell/r)$, (a2) and $\#\{q\in\mathcal G:|q-p|_\infty\le r\}\le\min(|\mathcal G|,n\nu_p(r))$, $n\le4x|\mathcal G|$, $A=2\Psi_p/D\le4H/D$:
$$\frac1{|\mathcal G|}\sum_{q\in\mathcal G\setminus\mathrm{near}(p)}\log\frac{R\ell}{|q-p|_\infty}\le\int_{r_0(p)}^{R\ell}\min(1,4x\nu_p(r))\frac{dr}r\le\int_0^\infty\min\Big(1,4x\frac{A^e}{s^e}\Big)ds=(4x)^{1/e}A\frac e{e-1}\le\frac{16x^{1/e}H}D.$$
**This is where $e\ge2$ is used.** So the expected number of $i$ with $\sum_{i'\ne i,\,y_{i'}\notin\mathrm{near}(y_i)}\log\frac{R\ell}{|y_i-y_{i'}|_\infty}>\eta H$ is $\le2k\cdot2k\cdot\frac{16x^{1/e}H}{D\,\eta H}\le\frac{64k\,c_2\ell}{2\eta\ell}\le\frac k2$.

So for some outcome at most $k$ indices are removed; $k$ of the remaining points form $S$ (they are distinct since $p\in\mathrm{near}(p)$; all logarithms are $\ge0$, so passing to a subset keeps the last bound). $\square$

**Proposition 3.3 (joint bound for heavy cubes).** There are $B_0,T_1$ and $c_4>0$ such that for $B\ge B_0$, $T\ge T_1$, $M_1=C_7B^e$ and $g=c_4B\log B$: if $(Q_b)_{b\in I}$ is a finite family of closed cubes with centres $y_b$, sides $\ell_b\in[1,c_1T]$ and $|y_b-y_{b'}|_\infty\ge K\max(\ell_b,\ell_{b'})$ for $b\ne b'$, then
$$\mathbb P^*\{n(Q_b)\ge M_1\ell_b^m\ \ \forall b\in I\}\le\prod_{b\in I}e^{-2g\ell_b^2}.$$
*Proof.* Take $\eta=1/(64(m+1))$ in Lemma 3.2. Let $\mathcal Y_b=\{Y(y_b)>e^{2B\ell_b}\}$. Off $\mathcal Y_b$, (1.3)(a) gives $E_{Q_b}\le e^{4C_1R\ell_b+B\ell_b}\le e^{2B\ell_b}$ for $B$ large. For admissible $(k,H)$ let $\mathcal E_b^{k,H}$ be the event that $Y(y_b)\le e^{2B\ell_b}$ and there is a set $S_b$ as in Lemma 3.2 with these $k,H$.
So $\{n(Q_b)\ge M_1\ell_b^m\}\subset\mathcal Y_b\cup\bigcup_{k,H}\mathcal E^{k,H}_b$.

*Joint bound for $\mathcal E$.* Let $G\subset I$ and $(k_b,H_b)_{b\in G}$ be given. In each plane $P\in\mathcal A$ meeting $Q_b$ (at most $C\ell_b^{m-e}$ of them) take a cubic mesh of step $h_b=e^{-H_b/2}$. Replace every $p\in S_b$ by a mesh point $z\in P$ with $|z-p|_\infty\le h_b$. Since $|D^2F|\le CE_{Q_b}$ on a unit neighbourhood of $Q_b$
(Cauchy) and $\nabla_PF(p)=0$: $|F(z)|\le4E_{Q_b}e^{-H_b}+CE_{Q_b}h_b^2\le Ce^{2B\ell_b}e^{-H_b}$ and $|\nabla_PF(z)|\le Ce^{2B\ell_b}e^{-H_b/2}$. By Lemma 3.2, $|p-p'|_\infty\ge R\ell_be^{-\eta H_b}\ge8h_b$ for $p\ne p'$ in $S_b$, so $|z-z'|\ge\frac12|p-p'|_\infty$. The mesh points lie within $\ell_b$ of $y_b$ and $k_b\le\ell_b$, so Lemma 2.5
applies to them, and if $R\ge2C_4$,
$$\mathrm{cost}(z)\le(m+1)\Big[C_4\ell_b+2\sum_{p'\ne p}\log\frac{2C_4\ell_b}{|p-p'|_\infty}\Big]\le(m+1)(C_4\ell_b+2\eta H_b)\le\tfrac1{16}H_b\qquad(B\text{ large}).$$
There are $\le C\ell_b^m e^{eH_b/2}$ mesh points for each $p$, and the box of values of $(F(z),\nabla_PF(z))$ has volume $\le(Ce^{2B\ell_b})^{e+1}e^{-H_b-eH_b/2}$. The union bound gives
$$\mathbb P^*\Big(\bigcap_{b\in G}\mathcal E_b^{k_b,H_b}\Big)\le\prod_{b\in G}\Big[C\ell_b^me^{2(m+1)B\ell_b}e^{-H_b+H_b/16}\Big]^{k_b}\le\prod_{b\in G}e^{-k_bH_b/2},$$
because $H_b\ge\frac14B\ell_b\log B$ and $B$ is large. **The factor $e^{eH_b/2}$ (positions) is exactly paid by $\nabla_PF=0$; one full factor $e^{-H_b}$ per point remains, from the value.**

*Conclusion.* By (1.3)(b), $\mathbb P(\bigcap_{b\in A}\mathcal Y_b)\le\prod_Ae^{C_1-\theta\exp(2B\ell_b)}$. Sum over all $I=A\sqcup G$ and all $(k_b,H_b)_{b\in G}$, bounding the probability of the intersection by the geometric mean of the two bounds:
$$\mathbb P^*\{\dots\}\le\prod_{b\in I}\Big[e^{\frac12(C_1-\theta\exp(2B\ell_b))}+\sum_{k\ge1}\ \sum_{H\in2^{\mathbb N},\,kH\ge c_3B\ell_b^2\log R}e^{-kH/4}\Big]\le\prod_{b\in I}e^{-2g\ell_b^2},\qquad g=c_4B\log B,$$
since the double sum is $\le Ce^{-c_3B\ell_b^2\log R/8}$ and $B$ is large. $\square$

**3.4 Stopping cubes.** Write $2\pi T=2^{i_0}s_0$, $s_0\in[1,2)$; $\mathcal Q_i$ is the partition of $\mathbb T_T$ into (half-open) dyadic cubes of side $\ell_i=2^is_0$, $0\le i\le i_1$, $i_1$ the largest $i$ with $\ell_i\le c_1T$. Call $Q\in\mathcal Q_i$ *heavy* if $n(Q)\ge M_1\ell_i^m$. For $B\ge B_0$ no cube of $\mathcal Q_{i_1}$ is heavy, because
$n(Q)\le C_5T^m\le C_5(2/c_1)^m\ell_{i_1}^m<M_1\ell_{i_1}^m$. So every heavy cube lies in a maximal heavy cube $Q$, whose parent is not heavy: $n(Q)\le2^mM_1\ell_Q^m$. Let $\mathcal F$ be a set of maximal heavy cubes. Choose $I\subset\mathcal F$ greedily in decreasing order of size, deleting after each choice $Q_b$ the cubes $Q'$ with
$|y_{Q'}-y_b|_\infty<K\ell_b$. The deleted cubes are disjoint, not larger than $Q_b$ and lie in a cube of side $(2K+1)\ell_b$. Hence $I$ satisfies the separation hypothesis of Proposition 3.3 and
$$\sum_{Q\in\mathcal F}n(Q)\le2^mM_1\sum_{\mathcal F}\ell_Q^m\le C_8M_1\sum_{b\in I}\ell_b^m,\qquad C_8=2^m(2K+1)^m.\tag{3.1}$$

> **Theorem 3.4 (P5(i), torus, every $m\ge2$).** For every $\eta>0$ there are $M_0,c,C,T_0$ (depending on $\eta,m,\Lambda_0,g_\pm,\delta_0$ and $C_{\mathcal A}$) such that for $T\ge T_0$ and every family $\mathcal C$ of disjoint sets each of which meets at most $3^m$ cubes of $\mathcal Q_0$ (for example disjoint unit cells, since these have diameter $\le2$): $\mathbb P^*\{\sum_{a\in\mathcal C}(n(a)-M_0)_+\ge\eta V\}\le Ce^{-cV^{2/m}}$. With $e=m$, $\mathcal A=\{\mathbb T_T\}$, $n(a)=\kappa_a$.

*Proof.* Let $M_0=3^m2^mM_1$. If $n(a)>M_0$ there is $Q(a)\in\mathcal Q_0$ with $n(a\cap Q(a))\ge3^{-m}n(a)$, so $n(Q(a))\ge2^mM_1\ge M_1s_0^m$ and $Q(a)$ is heavy. As the cells are disjoint, $\sum_a(n(a)-M_0)_+\le3^m\sum_{Q\in\mathcal Q_0\text{ heavy}}n(Q)\le3^m\sum_{\mathcal F}n(Q)$,
$\mathcal F$ the set of all maximal heavy cubes. On the event, (3.1) gives a separated family $I$ of heavy cubes with $\sum_I\ell_b^m\ge\eta'V$, $\eta'=\eta/(3^mC_8M_1)$. Let $J_i=\#\{b\in I:\ell_b=\ell_i\}$ and $\vartheta_i=J_i\ell_i^m/V\in[0,1]$. Delete from $I$ the cubes of the scales with $\vartheta_i<\eta'2^{-i-2}$; then still
$\sum_iJ_i\ell_i^m\ge\frac12\eta'V$, and all scales present satisfy $\vartheta_i\ge\eta'2^{-i-2}$. Given $J_i$, the cubes of scale $i$ can be chosen in at most $\binom{V/\ell_i^m}{J_i}\le(e/\vartheta_i)^{J_i}\le\exp(J_i(\log(4e/\eta')+i))$ ways. By Proposition 3.3,
$$\mathbb P^*\{\dots\}\le\sum_{(J_i)}\prod_i\exp\big(J_i(\log(4e/\eta')+i)-2gJ_i\ell_i^2\big)\le\sum_{(J_i)}\exp\Big(-g\sum_iJ_i\ell_i^2\Big),$$
the sums over $(J_i)$ with $\sum J_i\ell_i^m\ge\frac12\eta'V$, **provided $g\ge\log(4e/\eta')+1$**. This holds for $B\ge B_1(\eta)$: $g=c_4B\log B$, while $\log(1/\eta')=\log(1/\eta)+m\log B+C$ at most. Fix such a $B$. As $2/m\le1$, $\sum_iJ_i\ell_i^2\ge(\sum_iJ_i\ell_i^m)^{2/m}\ge(\frac12\eta'V)^{2/m}$. So the sum is
$\le e^{-\frac g2(\eta'V/2)^{2/m}}\prod_{i\ge0}\sum_{J\ge0}e^{-gJ4^i/2}\le Ce^{-cV^{2/m}}$. $\square$

> **Theorem 3.5 (P5(ii), torus).** Let $m=2$, $e=2$. There are $c,C,T_0$ such that for $T\ge T_0$, every finite family $\mathcal B$ of disjoint unit cells and all integers $n_a\ge1$: $\mathbb P^*\{\kappa_a\ge n_a\ \forall a\in\mathcal B\}\le\prod_{a\in\mathcal B}Ce^{-cn_a}$. **No separation of the cells is needed.** For general $m$:
> $\mathbb P^*\{\kappa_a\ge n_a\,\forall a\in\mathcal B\}\le C^{|\mathcal B|}\exp\big(-c\,(\sum_{a\in\mathcal B}(n_a-M_0)_+)^{2/m}\big)$.

*Proof.* Fix $B=B_0$. Let $\mathcal B'=\{a\in\mathcal B:n_a>M_0\}$, $X=\sum_{\mathcal B'}n_a$. On the event, for $a\in\mathcal B'$ choose $Q(a)$ as before, among at most $3^m$ cubes meeting $a$, and let $\mathcal F$ be the set of maximal heavy cubes containing some $Q(a)$. Then $X\le\sum_{\mathcal B'}\kappa_a\le3^m\sum_{\mathcal F}n(Q)\le3^mC_8M_1\sum_{b\in I}\ell_b^m$
with $I\subset\mathcal F$ separated. Let $\mathcal D$ be the (deterministic) set of all dyadic cubes that contain one of the at most $3^m|\mathcal B'|$ cubes of $\mathcal Q_0$ meeting a cell of $\mathcal B'$; it has at most $3^m|\mathcal B'|$ members of each scale. With $X'=(X/(3^mC_8M_1))^{2/m}\le\sum_I\ell_b^2$, Proposition 3.3 gives
$$\mathbb P^*\{\dots\}\le\sum_{I\subset\mathcal D,\ \sum_I\ell_b^2\ge X'}\prod_{b\in I}e^{-2g\ell_b^2}\le e^{-gX'}\prod_{Q\in\mathcal D}(1+e^{-g\ell_Q^2})\le e^{-gX'}\exp\Big(3^m|\mathcal B'|\sum_ie^{-g4^i}\Big)\le e^{-gX'+3^m|\mathcal B'|}.$$
For $m=2$, $gX'=c\sum_{\mathcal B'}n_a$, and for $a\in\mathcal B\setminus\mathcal B'$, $1\le e^{cM_0}e^{-cn_a}$. $\square$

So **P5 holds on the torus**, for every $m\ge2$ in part (i), and for all cells in part (ii).

# Part II. The torus: the upper tail (P1, P2)

Standing facts, for $T\ge T_1$. By Lemma 2.5 with one-point clusters of size $\ell_b=1$ or $2$:
**(4.0)** if $z_1,\dots,z_N$ are pairwise at distance $\ge2K$, the vector $(F(z_i),\nabla F(z_i))_{i\le N}$ and all its coordinate sub-vectors containing the values have densities $\le C^{N}$.

## 4. Few near-critical cells

**Lemma 4.1.** For every $\delta'>0$ there is $\mu>0$ such that, for $T\ge T_1$, $\mathbb P\{\#\{Q\in\mathcal Q_0:\exists x\in\bar Q,\ |F(x)|\le2\mu,|\nabla F(x)|\le2\mu\}\ge\delta'V\}\le Ce^{-V}$. Moreover, a.s. $F$ has no zero with $\nabla F=0$, for every fixed coordinate subtorus $P$ of dimension $\ge1$ $F|_P$ has no zero with $\nabla_PF=0$, and
$F$ does not vanish at a given point.
*Proof.* Let $I\subset\mathcal Q_0$ have centres $y_b$ pairwise $\ge3K$ apart. If $Y(y_b)\le t$ ($t\ge1$), then $|\nabla F|,|D^2F|\le Ct^{1/2}$ near $Q_b$; if moreover $Q_b$ contains a near-critical point, then a point $z$ of a mesh of step $\mu$ has $|F(z)|,|\nabla F(z)|\le Ct^{1/2}\mu$. By (4.0), the union bound over the $\le C\mu^{-m}$ mesh points per cube, (1.3)(b)
and the splitting used in Proposition 3.3, all $Q_b$, $b\in I$, are near-critical with probability $\le q^{|I|}$, $q=(Ct^{(m+1)/2}\mu)^{1/2}+e^{(C_1-\theta t)/2}$, which is as small as we like (first $t$ large, then $\mu$ small). Split $\mathcal Q_0$ greedily into $N\le CK^m$ classes with centres $3K$-separated. If at least $\delta'V$ cubes are near-critical, one class
contains $\ge\delta'V/N$ of them; the probability is $\le N2^Vq^{\delta'V/N}\le Ce^{-V}$ for $q$ small. The a.s. statements: the same one-cube estimate for $(F,\nabla_PF)$ on $P$ gives probability $\le Ct^{C}\mu+e^{C_1-\theta t}$ for a point with $|F|,|\nabla_PF|\le\mu$; let $\mu\to0$, then $t\to\infty$. $\square$

## 5. Components meeting the walls of a tiling

Let $s=\ell_{i}=2^is_0$ with $i$ fixed (so $2^i\le s<2^{i+1}$: $s$ depends on $T$ through $s_0\in[1,2)$ only, and all constants below are chosen uniformly for $s\in[2^i,2^{i+1})$), let the tiles be the cubes $Q_j$ of $\mathcal Q_i$, $j\in J$, $|J|=V/s^m$, and let $\mathrm B(F)$ be the number of components of $Z(F)$ that meet $\bigcup_j\partial Q_j$.

**Lemma 5.1.** For every $\eta>0$ there is $s_*(\eta)$ such that for every $s\ge s_*$ (of the above form) there are $c,C,T_0$ with $\mathbb P^*\{\mathrm B(F)\ge\eta V\}\le Ce^{-cT^2}$ for $T\ge T_0$. For $m=2$ the proof uses only (4.0) and (1.3), not Theorem 3.4.
*Proof.* $\bigcup\partial Q_j$ is a union of closed $(m-1)$-faces $\Phi$ of cubes of $\mathcal Q_0$. A component of $Z(F)$ meeting it contains a component of some $Z(F)\cap\Phi$; so $\mathrm B(F)\le\sum_\Phi\#\mathrm{comp}(Z(F)\cap\Phi)$. For a closed face $\Phi$ of dimension $e$ (a.s. $F\neq0$ at all vertices), a component of the compact set $Z(F)\cap\Phi$ either lies in
$\operatorname{relint}\Phi$ or contains a component of $Z(F)\cap\Phi'$ for a facet $\Phi'$ of $\Phi$. By induction on $e$,
$$\mathrm B(F)\le C\sum_{e=1}^{m-1}\sum_{\Phi\in\mathcal W_e}N^\circ(\Phi),\qquad N^\circ(\Phi)=\#\{\text{components of }Z(F|_{P(\Phi)})\text{ contained in }\operatorname{relint}\Phi\},$$
$\mathcal W_e$ the set of the $e$-dimensional faces of cubes of $\mathcal Q_0$ lying in $\bigcup\partial Q_j$, $P(\Phi)$ the coordinate subtorus spanned by $\Phi$; $\#\mathcal W_e\le CV/s$.

*$e=1$.* $N^\circ(\Phi)$ is the number of zeros of $F$ on an open segment with midpoint $c_\Phi$ and half-length $<1$. By Jensen's formula on the disc of radius $\mathrm e=2.718\ldots$ and (1.3)(a), $N^\circ(\Phi)\le C+\frac12\log^+Y(c_\Phi)+\log^+(1/|F(c_\Phi)|)$. Split $\mathcal W_1$ into $N\le CK^m$ classes with midpoints $2K$-separated. By Hölder over the classes and Cauchy–Schwarz,
$\mathbb E\exp(\theta'\sum_{\mathcal W_1}N^\circ)\le C^{\#\mathcal W_1}$ for a small $\theta'>0$: inside a class $\mathbb E\prod(1+Y(c))^{\theta'N}\le C^{\#}\,\mathbb Ee^{\theta\sum Y(c)}\le C^\#$ by (1.3)(b), and $\mathbb E\prod|F(c)|^{-2\theta'N}\mathbf 1_{\{|F(c)|<1\}}$-type products are $\le\prod(1+C\int_{-1}^1|t|^{-2\theta'N}dt)$, by expanding
$|t|^{-a}\le1+|t|^{-a}\mathbf 1_{|t|<1}$ and using (4.0) for sub-vectors of values. So $\mathbb P\{\sum_{\mathcal W_1}N^\circ\ge\eta V\}\le e^{-\theta'\eta V}C^{CV/s}\le e^{-\theta'\eta V/2}$ for $s$ large.

*$2\le e\le m-1$.* A.s. $0$ is a regular value of $F|_{P}$, $P=P(\Phi)$. A component $\Gamma\subset\operatorname{relint}\Phi$ of $Z(F|_P)$ is a compact connected hypersurface of an open $e$-cube; it separates the cube into an inside and an outside, and the nodal domain of $F|_P$ that touches $\Gamma$ from inside is contained in the inside of $\Gamma$ and has $\Gamma$ as its outer
boundary. So $\Gamma\mapsto$ (this domain) is injective, and $N^\circ(\Phi)\le n(\operatorname{relint}\Phi)$, $n$ the number of peaks of the restrictions of $F$ to the planes $P$, for the family $\mathcal A$ of all $e$-dimensional coordinate subtori of a given direction through points of $s_0\mathbb Z^m$. This family satisfies 3.1 with $C_{\mathcal A}=C(m)$. The sets
$\operatorname{relint}\Phi$ are disjoint and each meets at most $2^m$ cubes of $\mathcal Q_0$. By Theorem 3.4 with these $\mathcal A$ (and each of the $\binom me$ directions), with $\eta_1=c\eta$: off an event of probability $\le Ce^{-cT^2}$, $\sum_{\mathcal W_e}N^\circ(\Phi)\le M_0(\eta_1)\#\mathcal W_e+\eta_1V\le CM_0(\eta_1)V/s+\eta_1V\le2\eta_1V$ for $s\ge s_*(\eta)$.
Here $M_0(\eta_1)$ does not depend on $s$. $\square$

## 6. Stability

**Lemma 6.1.** Let $\mu>0$, $F\in C^2(\mathbb T_T)$, $h\in C^1(\mathbb T_T)$. Call a closed cube $Q$ *good* if on its closed $1$-neighbourhood $Q^{+1}$: $\max(|F|/2\mu,|\nabla F|/2\mu)>1$ at every point, and $|h|<\mu$, $|\nabla h|<\mu$. There is an injective map from the set of all components of $Z(F)$ that are contained in some good cube into the set of components of $Z(F-h)$.
*Proof.* Let $\Gamma\subset Q$ be such a component; it is compact and $\nabla F\ne0$ on it. Let $\Phi_t$ be the flow of $\nabla F/|\nabla F|^2$, so $F(\Phi_t(x))=t$ for $x\in\Gamma$. As long as $|t|\le\mu$ and the trajectory stays in $Q^{+1}$, $|\nabla F|>2\mu$, so the speed is $<1/2\mu$ and the length is $\le\frac12$: the trajectory exists for $|t|\le\mu$ and stays in $Q^{+1}$. The map
$(x,t)\mapsto\Phi_t(x)$ is injective on $\Gamma\times[-\mu,\mu]$ and open on $\Gamma\times(-\mu,\mu)$; the tubes of different $\Gamma,\Gamma'$ (also from different good cubes) are disjoint: $\Phi_t(x)=\Phi_{t'}(x')$ gives $t=t'$ (values of $F$), hence $x=x'$ by uniqueness of trajectories. Along trajectories $v=F-h$ satisfies $\frac d{dt}v\ge1-|\nabla h|/|\nabla F|\ge\frac12$,
$v>0$ at $t=\mu$ and $v<0$ at $t=-\mu$. So $Z(v)$ meets the open tube in the graph of a continuous function over $\Gamma$, a compact connected set which is relatively open and closed in $Z(v)$, i.e. a component of $Z(v)$. $\square$

## 7. Theorem P1

> **Theorem 7.1 (P1).** Let $m\ge2$, $\varepsilon\in(0,1]$. There are $c,C>0$ depending only on $\varepsilon,m,\Lambda_0,g_\pm,\delta_0$ with $\mathbb P\{N(f_T)\ge\mathbb EN(f_T)+\varepsilon T^m\}\le Ce^{-cT^2}$ for all $T\ge1$ and all $g_T$ with (E$_T$).

*Proof.* It suffices to treat $T\ge T_0$. ($N(f_T)$ is measurable up to null sets: on the open set, of full measure, of coefficient vectors for which $0$ is a regular value it is locally constant.) Let $\eta=\varepsilon/(4(2\pi)^m)$ and let $\mathcal N=N(F)$. A.s. ($0$ is a regular value) $\mathcal N\le\Omega-1+m$, $\Omega$ the number of nodal domains (the graph with the domains as vertices and the components as edges is connected, and its first Betti number is at most $b_1(\mathbb T^m)=m$); so $\mathcal N\le C_9V$ by (1.2).

*Step 1 (concentration).* Let $A=\{\mathcal N\le\mathbb E\mathcal N+\eta V\}$. By Markov, $\mathbb P(A)\ge\eta/(C_9+\eta)=:p_0$. Let $\rho_1>0$ (chosen below). In the coordinates $\zeta$, $F$ is a linear image of a standard Gaussian vector and $\|\cdot\|_H$ is the Euclidean norm. By (I), off an event of probability $\le e^{-\rho_1^2V/8}$ ($V\ge V_0(\rho_1,p_0)$), $F=F_0+h$ with
$F_0\in A$ and $\|h\|_H\le2\rho_1V^{1/2}$; by (1.1), $\|h\|^2_{L^2(\mathbb T_T)}\le C\rho_1^2V$.

*Step 2 (decomposition).* Fix $i$ with $2^i\ge s_*(\eta)$, $s=2^is_0$ as in §5, and take the tiles $Q_j$, $j\in J$. A component of $Z(F)$ that does not meet $\bigcup\partial Q_j$ lies in one open tile. So $\mathcal N\le\sum_jN(F;Q_j^\circ)+\mathrm B(F)$. With good tiles as in Lemma 6.1 ($\mu$ chosen below), $\sum_{j\text{ good}}N(F;Q^\circ_j)\le N(F-h)=N(F_0)\le\mathbb E\mathcal N+\eta V$.
For the other tiles, $N(F;Q_j^\circ)\le\kappa(Q_j)$, the number of peaks of $F$ in $Q_j$ (inner domains, as in §5), and with $\kappa_Q$, $Q\in\mathcal Q_0$, and $M_0=M_0(\eta)$ from Theorem 3.4,
$$\sum_{j\text{ not good}}\kappa(Q_j)\le M_0s^m\,\#\{j\text{ not good}\}+\sum_{Q\in\mathcal Q_0}(\kappa_Q-M_0)_+.$$
*Step 3 (few tiles are not good).* If $j$ is not good, then $\bar Q$ contains a point where $|F|,|\nabla F|\le2\mu$, or $\sup_Q(|h|^2+|\nabla h|^2)\ge\mu^2$, for one of the cubes $Q\in\mathcal Q_0$ meeting $Q_j^{+1}$; each $Q$ serves at most $3^m$ tiles. Let $\delta'=\eta/(2\cdot3^mM_0s^m)$ and let $\mu$ be given by Lemma 4.1. As in (1.3)(a),
$\sup_Q(|h|^2+|\nabla h|^2)\le C\int|h(t)|^2(1+|t-y_Q|)^{-m-1}dt$, so $\sum_{Q\in\mathcal Q_0}\sup_Q(|h|^2+|\nabla h|^2)\le C\|h\|_{L^2}^2\le C\rho_1^2V$, and at most $C\rho_1^2V/\mu^2$ cubes $Q$ are of the second kind. Choose $\rho_1$ with $C\rho_1^2/\mu^2\le\delta'$. Then, off the event of Lemma 4.1, $M_0s^m\#\{j\text{ not good}\}\le M_0s^m3^m\cdot2\delta'V=\eta V$.

*Step 4.* Off the exceptional events of Step 1, Lemma 4.1 (both with probability $\le Ce^{-cV}$), Lemma 5.1 and Theorem 3.4 (both $\le Ce^{-cT^2}$): $\mathcal N\le(\mathbb E\mathcal N+\eta V)+\eta V+\eta V+\mathrm B(F)<\mathbb E\mathcal N+4\eta V=\mathbb EN(f_T)+\varepsilon T^m$. $\square$

*Remarks.* (1) For $m=2$, $T^2=T^m$. All exceptional events except those from Theorem 3.4 and (for $m\ge3$) from Lemma 5.1 have probability $e^{-cT^m}$. (2) The proof uses no decay of correlations and no regularity of $k\mapsto g_T(k)$; it uses only $g_T\le g_+$ (upper bound (1.1), (1.3)(b)) and $g_T\ge g_-$ on one ball (Lemma 2.5).

> **Theorem 7.2 (P2).** Let $g\ge0$ be even, bounded, compactly supported, a.e. continuous, and $\ge g_->0$ on a ball; $g_T(k)=g(k/T)$. (The indicators of the cube, the ball and the annulus are examples.) Let $\nu$ be the Nazarov–Sodin constant of the stationary field with spectral density proportional to $g$. Then for every $\varepsilon>0$: $\mathbb P\{N(f_T)>(\nu+\varepsilon)\operatorname{vol}(\mathbb T^m)T^m\}\le Ce^{-cT^2}$, $T\ge1$.

*Proof.* (E$_T$) holds for all $T\ge1$ (with $\xi_0$ the centre of the ball). By Theorem 7.1 it is enough that $\limsup_T T^{-m}\mathbb EN(f_T)\le\nu\operatorname{vol}(\mathbb T^m)$. This is Theorem 3 of NS16 (parametric ensembles on a compact manifold, here $\mathbb T^m$ with the charts $u\mapsto x+u$), applied along an arbitrary sequence $T_n\to\infty$ to $f_T$ divided by its constant standard deviation. Hypotheses (*tameness*): the
scaled covariance is $k_T(w)=T^{-m}\sum_kg(k/T)e^{ik\cdot w/T}$; since $g(\cdot)e^{i\xi\cdot w}$ is bounded, compactly supported and a.e. continuous, hence Riemann integrable, $k_T(w)\to\int g(\xi)e^{i\xi\cdot w}d\xi$, uniformly for $w$ in compact subsets of $\mathbb C^m$ (the exponentials are equicontinuous there), hence with all derivatives; the derivatives of $k_T$ of each order are bounded
uniformly in $T$; $T^{-m}\sum g(k/T)\frac kT\frac kT^{\mathsf T}\to\int g\,\xi\xi^{\mathsf T}$ is positive definite because $g\ge g_-$ on a ball; the limiting spectral measure has a density, hence no atoms, compact support, and it is not carried by a hyperplane. So $\mathbb E|N(f_T)/T^m-\nu\operatorname{vol}(\mathbb T^m)|\to0$. For the cube and the ball this check is Lemma NS of `trig-upper-tail/constructor_A.md`, for the annulus Lemma NS$_\alpha$ of
`bandlimited-upper-tail/constructor_A.md`. (Positivity of $\nu$, which needs a further condition in NS16, is not used.) $\square$

# Part III. Euclidean space (P4) and the sphere (P3)

## 8. Euclidean space

Under (R), $F$ has a.s. entire realizations. $H=\{h=\int c(\xi)e^{i\xi\cdot y}d\xi:\ c(-\xi)=\overline{c(\xi)},\ \|h\|_H^2=\int|c|^2/\rho<\infty\}$ and $\int_{\mathbb R^m}|h|^2=(2\pi)^m\int|c|^2$, so (1.1) holds with $L^2(\mathbb R^m)$. Put $W=[0,R)^m$, $V=R^m$. The changes to §§1–3 are:
- *(1.3).* Same statement on $\mathbb R^m$. (b): $\Phi=\int_{\mathbb R^m}|F|^2w$ is the quadratic form of the operator $\sqrt w\,(\mathrm K*\cdot)\sqrt w$, $\mathrm K$ the covariance; norm $\le\|w\|_\infty(2\pi)^mg_+\le C$, trace $=\mathrm K(0)\int w\le C|A|$.
- *§2.* Replace $D_{n_b}(t)$ by $\operatorname{sinc}(\omega_1t/\ell_b)=\sin(\omega_1t/\ell_b)/(\omega_1t/\ell_b)$, $\Theta_b(y)$ by $y-y_b$, and drop all upper bounds on $\ell_b$. (φ1), (φ2) hold with the same proof ($|\operatorname{sinc}(u+iv)|\le e^{|v|}\min(1,1/|u|)$; $|\operatorname{sinc}(z)-1|\le e^{|z|}-1$). $\phi_b\cdot p$, $p$ a polynomial of degree $\le2k_b$, is in $L^2(\mathbb R^m)$ (as $q_b\ge2k_b+2m+2$) and
  its Fourier transform is supported in the support of $\hat\phi_b$, inside $B(0,\delta_0/8)$. In Lemma 2.4 the series converges in $L^2$ and locally uniformly on $\mathbb C^m$. In Lemma 2.5, $\kappa=\xi_0$, and there is no condition on $T$.
- *§3.* $\mathcal A$ is a family of parallel coordinate $e$-planes of $\mathbb R^m$; $\mathcal X$ consists of the peaks of those components of $\{F|_P\ne0\}$ that are contained in $\bar W$ (bounded, so the maximum exists; a.s. there are finitely many, since $0$ is a regular value of $F|_P$). Lemmas 3.1, 3.2 and Proposition 3.3 are local and hold for all $\ell\ge1$.
- *3.4.* $R=2^{i_0}s_0$, dyadic subcubes of $W$ up to $W$ itself. (1.2) is not available, but Proposition 3.3 with the single cube $\bar W$ gives $\mathbb P^*\{n(\bar W)\ge M_1R^m\}\le e^{-2gR^2}$. Off this event $W$ is not heavy and the rest of 3.4 and the proof of Theorem 3.4 are unchanged. Hence **P5(i) holds under (R)**: probability $\le e^{-2gR^2}+Ce^{-cR^2}$.

**Lemma 8.1 (one cube, all counts).** On $\mathbb R^m$ (and on $\mathbb T_T$, $\ell\le c_1T$): there are $M_1,c>0$ such that for every closed cube $Q$ of side $\ell\ge1$ and every $n\ge M_1\ell^m$, $\mathbb P^*\{n(Q)\ge n\}\le e^{-cn^{2/m}}$ ($e=m$). In particular $\mathbb E^*n(Q)\le C\ell^m$.
*Proof.* Define $B$ by $n=C_7B^m\ell^m$, so $B\ge B_0$ and $D\ge2B\ell$. In step (d) of Lemma 3.2 take $k=\max(1,\lfloor c_2B\ell x^{-1/m}\rfloor)$: both estimates in (d) go through (they used $D\ge2\ell$; now $D\ge2B\ell$ and $kx^{1/m}\le c_2B\ell$), and $kH\ge c_3B^2\ell^2\log R$ (if $k=1$: $x\ge(c_2B\ell/2)^m$, $xB\ell\ge(c_2/2)^m(B\ell)^2$). Regard the
selected points as one cluster of size $\ell'=\max(\ell,k)$. Lemma 2.5 (single cluster) gives $\mathrm{cost}(z)\le(m+1)[C_4\ell'+2k\log(C_4\ell'/\ell)+2\eta H]$, and $\ell'\le\ell+c_2B\ell$, $k\log(C_4\ell'/\ell)\le c_2B\ell\log(2C_4B)\le16c_2H$; so $\mathrm{cost}\le H/8$ if $c_2$ is small (depending on $m$ only) and $B\ge B_0$. (On the torus, $\ell'\le c_1T$ may fail when
$B\ell>T$; there $n(Q)\le C_5T^m$ and one lowers $B$ to a constant multiple of $T/\ell$.) The union bound of Proposition 3.3 gives $\mathbb P^*\{n(Q)\ge n\}\le e^{C_1-\theta\exp(2B\ell)}+\sum_{(k,H):\,kH\ge c_3B^2\ell^2\log R}e^{-kH/2}\le e^{-cB^2\ell^2}=e^{-c'n^{2/m}}$. $\square$

*P5(ii) for $m=2$ under (R).* In the proof of Theorem 3.5 add the event that $W$ is heavy: then $n(\bar W)\ge\max(M_1R^2,X/9)$, which has probability $\le e^{-cX}$ by Lemma 8.1. So (ii) holds for all disjoint unit cells in $[0,R]^2$.

> **Theorem 8.2 (P4).** Under (R), for every $\varepsilon>0$: $\mathbb P\{N(F;[0,R]^m)>(\nu+\varepsilon)R^m\}\le Ce^{-cR^2}$, $R\ge1$.

*Proof.* The proof of Theorem 7.1 with these changes. §4 and §5 are local and hold with $V=R^m$ for the cubes meeting $[-2,R+2]^m$; in Lemma 5.1, $\mathrm B$ counts the components of $Z(F)$ contained in $\bar W$ that meet $\bigcup\partial Q_j$ (this includes $\partial W$), and the segments/faces are those in $\bar W$. Put $W'=[-1,R+1]^m$, $\mathcal N'=N(F;W')$ and
$A=\{\mathcal N'\le\mathbb E\mathcal N'+\eta V\}$. By Lemma 8.1, $\mathbb E\mathcal N'\le CV$ (inner domains), so $\mathbb P(A)\ge p_0(\eta)$. Gaussian concentration (I) in its form for Gaussian measures on separable Fréchet spaces (Borell): $F=F_0+h$, $F_0\in A$, $\|h\|_H\le2\rho_1R^{m/2}$, off an event of probability $e^{-\rho_1^2R^m/8}$. By Lemma 6.1 (whose
trajectories have length $\le\frac12$) the components of $Z(F)$ in good tiles of $W$ inject into the components of $Z(F_0)$ contained in $W'$, so their number is $\le\mathbb E\mathcal N'+\eta V$. The remaining steps are unchanged and give $N(F;\bar W)\le\mathbb EN(F;W')+4\eta V$ off an event of probability $\le Ce^{-cR^2}$. Finally NS16 Theorem 1
($N(F;RS)/\operatorname{vol}(RS)\to\nu$ a.s. and in mean, $S$ a bounded open convex set containing $0$; hypotheses: $\int|\xi|^4\rho<\infty$, no atoms, spectral measure not carried by a hyperplane; all clear since $\rho$ is a bounded density with compact support) and stationarity give $\mathbb EN(F;W')\le(\nu+o(1))R^m$. $\square$

## 9. The sphere

Natural units: distances on $\mathbb S^m\subset\mathbb R^{m+1}$ are multiplied by $T$; $d_T=T\,d$, $dv=T^md\sigma$, $V=v(\mathbb S^m)$. I write $n$ for degrees of harmonics. Realizations are restrictions of polynomials of degree $\le T$. $H$: $h=\sum c_{n,k}Y_{n,k}$, $\|h\|_H^2=T^m\sum|c_{n,k}|^2/g_T(n)$, so $\int|h|^2dv\le g_+\|h\|_H^2$, and
$\|h\|_H^2\le g_-^{-1}\int|h|^2dv$ if only degrees in $[\alpha_1T,\alpha_2T]$ occur: this is (1.1).

**9.1 Complex points.** Every $w\in\mathbb C^{m+1}$ with $w\cdot w=1$ is $w=\cosh\tau\,x_0+i\sinh\tau\,x_1$, $x_0\perp x_1$ real unit vectors, i.e. $w=\gamma(i\tau)$, $\gamma(\theta)=\cos\theta\,x_0+\sin\theta\,x_1$. For $y\in\mathbb S^m$, $w\cdot y=\cos(u+iv)$ with $|v|\le|\tau|$: with $x_0\cdot y=\cos\alpha$, $x_1\cdot y=\sin\alpha\cos\beta$, the point
$w\cdot y=\cosh\tau\cos\alpha+i\sinh\tau\sin\alpha\cos\beta$ lies in the closed ellipse with semi-axes $\cosh\tau,|\sinh\tau|$, which is $\cos\{|v|\le|\tau|\}$. Let $D_n(\theta)=\frac1{2n+1}\sum_{|j|\le n}\cos j\theta$; $D_n(d(x,y))$ is a polynomial of degree $n$ in $x\cdot y$.

**9.2 (1.3) on the sphere.** For $p$ of degree $\le T$ and $N=m+1$: $|p(w)|^2\le Ce^{C T|\tau|}\int|p(x)|^2(1+d_T(x,x_0))^{-m-1}dv(x)$. *Proof.* Real points: for polynomials $P$ of degree $\le CT$, $\sup|P|^2\le CT^m\int|P|^2d\sigma$ (addition theorem); apply it to $P=p\,D_{\lceil T\rceil}(d(\cdot,x))^N$, $P(x)=p(x)$, $|D_n(\theta)|\le\min(1,\pi/((2n+1)\theta))$, $\theta \in (0,\pi]$. Complex points:
$q(\theta)=p(\gamma(\theta))D_{\lceil T\rceil}(\theta)^N$ is a trigonometric polynomial of degree $\le CT$ and $D_n(i\tau)\ge1$, so $|p(w)|\le|q(i\tau)|\le e^{CT|\tau|}\sup_{\mathbb R}|q|$; insert the real estimate at $\gamma(\theta)$. So (1.3)(a) holds with $Y(y)=\int|F|^2(1+d_T(x,y))^{-m-1}dv$; (1.3)(b) as before:
$\Phi\le C\int|F|^2dv=C\sum g_T(n)\xi_{n,k}^2$, trace $\le C|A|$, since $\operatorname{Var}F=T^{-m}\sum_ng_T(n)\dim_n/\sigma(\mathbb S^m)\le C$.

**9.3 Charts, cubes, planes.** The cubed sphere: the $2(m+1)$ sets where $\pm x_j=\max_i|x_i|$, with *gnomonic* coordinates $y=(Tx_i/x_j)_{i\ne j}\in[-T,T]^m$. They extend to a real neighbourhood with uniform bi-Lipschitz bounds in natural units, and holomorphically to $|y'-y|\le c_0T$, $y'\in\mathbb C^m$. Coordinate $e$-planes in these coordinates are pieces of great $e$-spheres. The restriction of
$F$ to a great $e$-sphere has $\le CT^e$ nodal domains ((1.2), stereographic coordinates and (W)). Dyadic cubes are taken in the coordinates $y$ of each face, down to side in $[1,2)$. Let $\mathcal P_b$ be the complex polydisc of radius $C_m\ell_b$ about $y_b$ in these coordinates, with $C_m$ so large that its image under the map $\Theta_b$ of 9.4 (a biholomorphic change of coordinates near $y_b$ with bounds depending only on $m$) contains $\mathcal P(0,3C_m'\ell_b)$, where $|\Theta_b|_\infty\le C_m'\ell_b$ on the real sup-ball of radius $\ell_b$ about $y_b$; Lemma 2.1 is then used with $C'_m\ell_b$ in place of $\ell_b$.

**9.4 Interpolation in the band.** Let $n_*$ be the integer nearest to $\frac12(\alpha_1+\alpha_2)T$ and $\delta_1=\frac14(\alpha_2-\alpha_1)$. For a cluster $b$ take an orthonormal frame $e_0=y_b,e_1,\dots,e_m$ of $\mathbb R^{m+1}$ and
$$\mathcal E_b(x)=(x\cdot e_0+i\,x\cdot e_1)^{n_*},\quad\phi_b(x)=D_{n_b}(d(x,y_b))^{q_b},\quad\Theta_b(x)=(T\,x\cdot e_l)_{1\le l\le m},\quad v_b[w]=\big(\mathcal K_b[(w/\phi_b\mathcal E_b)\circ\Theta_b^{-1}]\circ\Theta_b\big)\phi_b\mathcal E_b,$$
with $n_b=\lfloor\omega_1T/\ell_b\rfloor$, $q_b=\lceil q_0\ell_b\rceil$, $\omega_1$ small depending on $m,q_0,\delta_1$, and $\ell_b\le c_1T$.
- *Band.* $\mathcal E_b$ is a harmonic polynomial of degree $n_*$. If $p$ is a polynomial of degree $\le a$, $p\,\mathcal E_b|_{\mathbb S^m}$ has only components of degree in $[n_*-a,n_*+a]$: it is orthogonal to $Y_{n'}$ for $n'<n_*-a$ because $\bar pY_{n'}$ has degree $<n_*$. Here $a\le2k_b+n_bq_b\le\delta_1T$. So $v_b[w]$ is in the band $[\alpha_1T,\alpha_2T]$.
- *Size.* On $\mathcal P_b$: $|\theta|\le C\ell_b/T$ for $\cos\theta=x\cdot y_b$, so $2^{-q_b}\le|\phi_b|\le2^{q_b}$; $|x\cdot e_0+ix\cdot e_1|^{\pm1}\le1+C\ell_b/T$, so $|\mathcal E_b|^{\pm1}\le e^{C\ell_b}$ (**the frame is adapted to $b$**: one and the same $\mathcal E$ for all clusters would be exponentially small away from a great circle; Lemma 2.4 allows different functions, since only the linear space containing all $v_b[w]$ matters). At $w=\cosh\tau x_0+i\sinh\tau x_1$: $|\mathcal E_b(w)|\le e^{|\tau|n_*}$,
  $|\phi_b(w)|\le\big(C\ell_b/(\omega_1d_T(x_0,y_b))\big)^{q_b}e^{q_b(n_b+\frac12)|\tau|}$ if $|\tau|\le c\,d(x_0,y_b)$, by 9.1 and $2|\sin\frac\theta2|^2=|1-\cos\theta|\ge1-\cosh\tau\cos d(x_0,y_b)\ge c\,d(x_0,y_b)^2$; $|\Theta_b(w)|\le C(d_T(x_0,y_b)+T|\tau|)$.
So (2.3) holds with $C_2^{\ell_b}$ and an extra factor $e^{C(\ell_b+\ell_{b'})}$ in (v2). This is absorbed by taking $W_b=e^{C'\ell_b}(1+d_T(y_b,y_{b_0}))^{-m-1}$ with $C'$ large and then $K$ large. Lemma 2.4 holds with $\mathcal V$ in the (complexified) band $[\alpha_1T,\alpha_2T]$; Lemma 2.5 holds with derivatives in the coordinates of 9.3, with $h=\operatorname{Re}\mathcal V$ and
$g_\alpha$ the same polynomials in the coordinates of 9.3 (they are holomorphic near $\mathcal P_{b_0}$; "to first order" does not depend on coordinates).

**9.5 The core estimate.** Lemmas 3.1, 3.2 and Proposition 3.3 are local; they are applied in the coordinates of 9.3 (a cube of a family $I$ lies in one face; different cubes may lie in different faces; separation is measured by $d_T$). The polydisc $\mathcal P(y_Q,4R\ell)$ must lie in the domain of the coordinates: so now $\ell_b\le c_1T/R$, and I take $R=B^{1/m}$ instead of $\sqrt B$. This changes only $\log R$ by a constant factor; the
requirements on $R$ were $R\ge4$, $R\ge2C_4$, $4C_1R\le B$. In 3.4 the largest admissible cubes have side $\ge c_1T/(2R)$ and contain $\le C_5T^m\le CB\,\ell^m<C_7B^e\ell^m=M_1\ell^m$ peaks ($e\ge2$, $B$ large), so they are not heavy. The rest of §3 is unchanged. **So P5 (i) and, for $m=2$, (ii) hold for the ensembles (S)** (for all families of disjoint unit cells; a cell of diameter $\le2$ meets at most $C(m)$ of
the smallest cubes).

> **Theorem 9.1 (P3).** For the ensembles (S), $\mathbb P\{N(f_T)\ge\mathbb EN(f_T)+\varepsilon T^m\}\le Ce^{-cT^2}$, $T\ge1$, with $c,C$ depending on $\varepsilon,m,g_\pm,\alpha_1,\alpha_2$ only. For the band $\alpha T\le(-\Delta)^{1/2}\le T$, $0\le\alpha<1$: $\mathbb P\{N(f_T)>(\nu_\alpha\operatorname{vol}(\mathbb S^m)+\varepsilon)T^m\}\le Ce^{-cT^2}$, and the same for the number of nodal domains.

*Proof.* §§4–7 with these changes. §4: local, unchanged. §5: the tiles are the gnomonic dyadic cubes of side $s$; their walls (including the walls between the $2(m+1)$ faces, $x_i=\pm x_j$) are pieces of great spheres which are coordinate planes in 9.3, so the recursion over faces, Jensen's formula on arcs of great circles (complexified, 9.2) and Theorem 3.4 for the families of great $e$-spheres apply. §6 holds on every
Riemannian manifold (flow of $\nabla F/|\nabla F|^2$ in the metric of natural units). §7: $\mathcal N=\Omega-1$ a.s.; (I) is finite-dimensional. This proves the first claim.
The band corresponds to degrees with $\alpha^2T^2\le n(n+m-1)\le T^2$: these are $\le T$ and include all $n\in[\alpha T,\frac{1+\alpha}2T]$ for $T\ge T_0$, so the ensemble is of type (S) up to a constant factor, with $g_\pm=1$, $\alpha_1=\alpha$, $\alpha_2=\frac{1+\alpha}2$. By sheet item (19), $\mathbb E|N(f_T)/T^m-\nu_\alpha\operatorname{vol}(\mathbb S^m)|\to0$. Finally $\Omega=N+1$. $\square$

# Part IV. P6, P7, and the verdicts

## 10. P6 (two-sided concentration for $m=2$)

Let $m=2$. Sheet item (13): for the cube and the ball on $\mathbb T^2$, $\mathbb P\{N(f_L)<(\nu_B-\varepsilon)(2\pi L)^2\}\le Ce^{-cL^2}$, $L\ge1$. Sheet item (19) with $V=0$, $M=\mathbb T^2$ (annuli, $0<\alpha<1$; the ball for $\alpha=0$) or $M=\mathbb S^2$ ($0\le\alpha<1$): $\mathbb P\{N(f_T)<(\nu_\alpha\operatorname{vol}(M)-\varepsilon)T^2\}\le e^{-cD_T}$, $T\ge T_0$, $D_T\asymp T^2$.
With Theorem 7.2 (cube, ball, annulus) and Theorem 9.1 (sphere):
$$\mathbb P\{|N(f_T)-\nu\operatorname{vol}(M)T^2|>\varepsilon T^2\}\le Ce^{-cT^2}.$$
**Scope.** Item (19) also covers general closed manifolds, potentials $V\ne0$ and windows ($\alpha=1$). For these, P1–P3 give no upper tail, so P6 must be read as: cube, ball and annulus on $\mathbb T^2$, and $\mathbb S^2$ with $V=0$, $\alpha<1$. With that reading P6 follows. I quoted (13) and (19) from the sheet and did not re-prove them.

## 11. P7 (literature)

Searches (web, 2026-12-21, 15:23 PT): "exponential concentration upper tail number of nodal domains Gaussian band-limited functions sphere torus"; "large deviations upper tail number of nodal components smooth Gaussian field natural speed area"; "exponential moments number of critical points Gaussian field ball joint tail bound". Relevant hits:
- Nazarov–Sodin 2009 (arXiv:0706.2409, Theorem 1.1), Rozenshein (arXiv:1604.00638), Priya (arXiv:2012.10302, Theorem 1.6 and Results 1.2–1.5): exponential concentration for *eigenfunction* ensembles (spectrum on a sphere). There every nodal domain has volume $\ge cT^{-m}$ (Faber–Krahn), so there are no small components; these results do not cover (T), (S) with a band of positive width, or (R).
- Nazarov–Sodin 2016, §1.6.3 (as quoted in the permitted report `trig-upper-tail`): exponential concentration for the other ensembles is left open because of small components.
- McAuley (arXiv:2601.04002): polynomial tails, CLT and variance for weakly dependent stationary fields. Beliaev–McAuley–Muirhead (arXiv:2205.09085): third moment of the number of critical points. Gass–Stecconi and Ancona–Letendre (finiteness of all moments, e.g. arXiv:2305.17586): no tail $e^{-cn}$ and no joint bound over cells.
- None of the hits contains a bound of type P5, or an upper tail at speed $T^2$ for a non-eigenfunction ensemble.

*Status of the comparison statement.* The sheet records speed $T$ for the count of all components for the cube and the ball (item (14)), the annulus and the bands on round spheres (item (24)); for components of diameter $\ge\delta/T$ it records $T^{m/(m-1)}$. For the larger class (E$_T$) with arbitrary bounded $g_T$, and for general $\rho$ in (R), I found no earlier upper tail at all in the sheet items
I read; so "known at speed $T$ only" should be restricted to the ensembles of (14) and (24). Item (25) (planar fields analytic in a strip, natural speed) needs $\int e^{-b|\xi|}|\hat q|^{-2}<\infty$, which excludes every band-limited field. **Verdict: new as far as I can tell** (a short search, not an exhaustive one).

## 12. Remarks on the statements

1. P5(ii) holds as stated, for all families of disjoint cells of the partition, without a separation condition.
2. The proof gives a little more than P5(i): for all $m\ge2$, $\mathbb P^*\{\kappa_a\ge n_a\ \forall a\in\mathcal B\}\le C^{|\mathcal B|}\exp(-c(\sum_{\mathcal B}(n_a-M_0)_+)^{2/m})$ (Theorem 3.5), and for one cube $\mathbb P^*\{\kappa_Q\ge n\}\le e^{-cn^{2/m}}$ for $n\ge M_1|Q|$ (Lemma 8.1).
3. "Natural speed" in P1 means: the speed is $T^m$ for $m=2$. No lower bound for the probability of the upper tail is claimed or proved here.
4. For $m\ge3$ the speed $T^2$ is what this method gives; it comes from the number $\asymp\ell$ of usable points per stopping cube of side $\ell$ (each with gain $\asymp\ell$).
5. P6 has to be restricted to the ensembles covered by *both* sides (§10).

## 13. Numerics (evidence only; no claim rests on them)

`code_blind_A/cluster_density.py` (output `out_cluster_density.txt`): planar field with spectral density the indicator of the unit disc, data $(F,\nabla F)$ at two clusters of $k=2,3,4$ points at distance $d$, exact covariance matrices in high precision. The extra log-density caused by the second cluster decreases rapidly with $d$ (for $k=4$: about $20$, $4$, $0.2$, $0.02$ at $d=4,8,16,32$)
and does not grow when the points inside each cluster are contracted by factors $10^{-2}$ and $10^{-5}$, while the log-density of one cluster grows from about $45$ to about $280$. This is the uniformity asserted in Lemma 2.5. `code_blind_A/interaction_integral.py`: the integral in Lemma 3.2(d) for $e=2,3$, its divergence for $e=1$, and the quotient (mean interaction)$\cdot\sqrt n/\Psi_p$ for uniform,
collinear, clustered and nested point sets ($n=600$): the maxima are between $1.2$ and $1.6$, as Lemma 3.2 predicts (bounded).

Report closed 2026-12-21, 15:30 PT.
