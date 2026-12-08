# Constructor A — N082 = P034-Q2 (bi-Lipschitz factorization $F=\varphi\,(U\circ h)$)

Precise statement attacked: (Q2-int) and its variants (Q2-NPS), (Q2-$C^1$) of `NOTE.md` §2.
Mechanism of this attack: (i) describe **all** admissible factorizations (the Beltrami coefficient of every admissible $h$ is
$\kappa\,\overline{u_z}/u_z$, only the amplitude $\kappa$ is free); (ii) solve exactly the model coefficients with constant amplitude
(one critical point of any order; oscillating zero-free $u_z$); (iii) a closed first-order (linearized) theory for constant amplitude
and arbitrary polynomial $u_z$; (iv) an exact configuration (zeros on a ring with one gap) where the first-order term is
$1-H_N\sim-\log N$, turned into a nonlinear statement by holomorphic dependence on the amplitude and a blow-up.

**Outcome.** Negative partial result: **the map constructed by NPS is not uniformly bi-Lipschitz** (Corollary 5.1: for
$q\equiv\lambda\ne0$ small and any positive solution $\varphi$, $\sup_F\operatorname{Lip}^{\pm}(h_{\rm NPS}|_{\frac12\mathbb D})=\infty$), so (Q2-NPS) is false.
(Q2-int) itself stays open: every admissible $h$ has the same phase, and the obstruction can be removed at any single point by
changing the amplitude (§7). Proved (unaudited): Theorem 1 (structure), Proposition 2.2 (rigidity at critical points), Theorem 3 and
Proposition 3.4 (exact models, bi-Lipschitz constant $\frac{1+|b|}{1-|b|}$, uniform in the order resp. frequency), Theorem 4 and
Corollary 4.2 (residue formula for the first-order term $B(\overline G/G)$, exact for every disc containing the zeros),
Proposition 4.3 (two-level values; ring with a gap: $1-H_N$), Theorem 5 and Corollary 5.1 (modulo the cited facts F6–F8).
Numerical: the ring with a gap is the optimizer of $|B(\overline G/G)(z_0)|$ for $n\le24$ zeros.

Tags: [proved] = full proof below (not yet audited); [sketch]; [heuristic]; [numerical]; [failed]; [to prove].

## 0. Conventions and cited facts
$\partial_z=\frac12(\partial_x-i\partial_y)$, $\partial_{\bar z}=\frac12(\partial_x+i\partial_y)$, $dA$ = area measure. For a real $C^1$ function $f$,
$f_{\bar z}=\overline{f_z}$ and $\nabla f\equiv f_x+if_y=2f_{\bar z}$. For a vector field $V=V_1+iV_2$ (complex notation),
$\partial_zV=\frac12(\operatorname{div}V+i\operatorname{curl}V)$, $\operatorname{curl}V=\partial_xV_2-\partial_yV_1$.
For a map $h$: $\mu_h=h_{\bar z}/h_z$, $|Dh|=|h_z|+|h_{\bar z}|$ (operator norm), $\ell(Dh)=|h_z|-|h_{\bar z}|$ (minimal stretch).
$k$-qc means $K$-quasiconformal with $\|\mu_h\|_\infty\le k<1$, $K=\frac{1+k}{1-k}$. Cited facts:
- (F1) Measurable Riemann mapping theorem: for measurable $\mu$ on $\mathbb D$, $\|\mu\|_\infty\le k<1$, there is a qc homeomorphism
  $h:\mathbb D\to\mathbb D$ with $\mu_h=\mu$ a.e., unique up to post-composition with a Möbius automorphism of $\mathbb D$
  (Ahlfors, *Lectures on quasiconformal mappings*, Ch. V; Astala–Iwaniec–Martin [AIM], *Elliptic PDE and quasiconformal mappings
  in the plane*, 2009, Thm 5.3.2).
- (F2) Stoilow factorization: if $\Omega$ is simply connected and $f\in W^{1,2}_{loc}(\Omega)$ solves $f_{\bar z}=\mu f_z$ a.e. with
  $\|\mu\|_\infty\le k<1$, then $f=W\circ h$ with $h:\Omega\to\mathbb D$ a qc homeomorphism, $\mu_h=\mu$ a.e., $W$ holomorphic ([AIM] Thm 5.5.1).
- (F3) Chain rule: $h$ qc, $W$ holomorphic ⇒ $W\circ h\in W^{1,2}_{loc}$, $(W\circ h)_z=W'(h)h_z$, $(W\circ h)_{\bar z}=W'(h)h_{\bar z}$ a.e.;
  for orientation-preserving qc $h$, $J_h=|h_z|^2-|h_{\bar z}|^2>0$ a.e. ([AIM] §3.3, §5.5; Lehto–Virtanen Ch. IV).
- (F4) Cauchy transform $T_{\mathbb D}f(z)=-\frac1\pi\iint_{\mathbb D}\frac{f(\zeta)}{\zeta-z}\,dA(\zeta)$: for $f\in L^\infty(\mathbb D)$,
  $T_{\mathbb D}f\in W^{1,p}(\mathbb D)$ for all $p<\infty$ (hence Hölder), $\partial_{\bar z}T_{\mathbb D}f=f$ in $\mathcal D'(\mathbb D)$, and
  $|T_{\mathbb D}f|\le2\|f\|_\infty$ (since $\iint_{E}|\zeta-z|^{-1}dA\le2\pi$ for $|E|=\pi$) (Vekua, *Generalized analytic functions*, Ch. I).
- (F5) Weyl's lemma: $G\in W^{1,1}_{loc}$, $G_{\bar z}=0$ a.e. ⇒ $G$ holomorphic.
- (F6) Convergence: if $h_j$ are $k$-qc, $h_j\to h$ locally uniformly with $h$ a homeomorphism and $\mu_{h_j}\to\mu$ a.e., then
  $\mu_h=\mu$ a.e. (Lehto–Virtanen, Thm V.5.3 / Bers; [AIM] Cor. 5.5.7). (Used in the blow-up of Corollary 5.1.)

## 1. All admissible factorizations  [proved]
Setting. $q\in C^\infty(\overline{\mathbb D})$ real; $\varphi>0$ a solution of $\Delta\varphi+q\varphi=0$ in $\mathbb D$; $F\not\equiv0$ a
solution; all are $C^\infty$ in $\mathbb D$ (elliptic regularity). $u:=F/\varphi$, $\psi:=\log\varphi$. If $u$ is constant then
$h=\mathrm{id}$, $U\equiv u$ is an admissible factorization; **assume $u$ nonconstant**. An admissible factorization is
$(\varphi,U,h)$ with $h$ a homeomorphism of $\mathbb D$ onto $h(\mathbb D)$, $U$ harmonic on $h(\mathbb D)$, $F=\varphi\,(U\circ h)$.
If $h$ reverses orientation, $(\varphi,U\circ\mathrm{conj},\bar h)$ is admissible with $\bar h$ orientation preserving and the same
bi-Lipschitz constants; so **orientation-preserving $h$ are considered**.

**Lemma 1.1 (equation for $u_z$; similarity principle).** (a) $\operatorname{div}(\varphi^2\nabla u)=0$ and $g:=u_z$ satisfies
$$g_{\bar z}=-\psi_{\bar z}\,g-\psi_z\,\bar g\quad\text{in }\mathbb D .$$
(b) If $\|\nabla\psi\|_{L^\infty(\mathbb D)}<\infty$, then $g=e^{s}G$ with $G$ holomorphic in $\mathbb D$, $G\not\equiv0$, and
$s\in W^{1,p}(\mathbb D)$ ($p<\infty$), $\|s\|_\infty\le2\|\nabla\psi\|_\infty$. In particular the critical set $\mathrm{Crit}(u)=Z(G)$
is discrete. (Without the global bound, apply (b) on every disc $D'\Subset\mathbb D$.)
(c) For the NPS solution $\varphi$ of Lemma 3.3, $\|\nabla\psi\|_{L^\infty(\mathbb D)}\le C\|q\|$ (absolute $C$, $\|q\|\le\varepsilon_0$).

*Proof.* (a) $\Delta F=\Delta(\varphi u)=u\Delta\varphi+2\nabla\varphi\cdot\nabla u+\varphi\Delta u$; with $\Delta\varphi=-q\varphi$, $\Delta F=-q\varphi u$
this gives $\varphi\Delta u+2\nabla\varphi\cdot\nabla u=0$, i.e. $\operatorname{div}(\varphi^2\nabla u)=\varphi(\varphi\Delta u+2\nabla\varphi\cdot\nabla u)=0$,
and $\Delta u=-2\nabla\psi\cdot\nabla u$. Now $\Delta u=4g_{\bar z}$ and, for real $\psi,u$,
$\nabla\psi\cdot\nabla u=2(\psi_zu_{\bar z}+\psi_{\bar z}u_z)=2(\psi_z\bar g+\psi_{\bar z}g)$. Hence $g_{\bar z}=-\psi_{\bar z}g-\psi_z\bar g$.
(b) Put $f:=-\psi_{\bar z}-\psi_z\,\bar g/g$ on $\{g\ne0\}$ and $f:=0$ on $\{g=0\}$; then
$|f|\le|\psi_{\bar z}|+|\psi_z|=|\nabla\psi|$, so $f\in L^\infty$. Let $s:=T_{\mathbb D}f$ (F4): $\|s\|_\infty\le2\|\nabla\psi\|_\infty$,
$s\in W^{1,p}$. $G:=e^{-s}g\in W^{1,p}_{loc}$ and a.e. $G_{\bar z}=e^{-s}(g_{\bar z}-s_{\bar z}g)=e^{-s}(g_{\bar z}-fg)$; on $\{g\neq0\}$ this
is $e^{-s}(-\psi_{\bar z}g-\psi_z\bar g+\psi_{\bar z}g+\psi_z\bar g)=0$, and on $\{g=0\}$, $\nabla g=0$ a.e. (Sobolev functions have zero
gradient a.e. on level sets), so $G_{\bar z}=0$ a.e.; $G$ is holomorphic by (F5). $G\not\equiv0$ since otherwise $u_z\equiv0$.
(c) $\varphi=\psi_0/\|\psi_0\|$ with $\psi_0=\sum_iF_i$, $F_0=1$, $F_{i+1}=\iint_{\mathbb D}\log|\frac{1-z\bar w}{z-w}|\,q F_i\,dA$
(NPS Lemma 3.3). $|\nabla_z\log|\frac{1-z\bar w}{z-w}||\le|z-w|^{-1}+|w||1-z\bar w|^{-1}\le2|z-w|^{-1}$ for $z,w\in\mathbb D$, so
$\|\nabla F_{i+1}\|_\infty\le4\pi\|q\|\|F_i\|_\infty\le4\pi\|q\|(c_0\|q\|)^i$; summing, $\|\nabla\psi_0\|_\infty\le C\|q\|$, and
$\nabla\psi=\nabla\varphi/\varphi$ with $\varphi\ge1-c_1\|q\|$. $\square$

**Theorem 1 (structure).** Let $k\in[0,1)$.
(i) If $(\varphi,U,h)$ is admissible with $h$ an orientation-preserving $k$-qc homeomorphism, then there is a measurable
$c:\mathbb D\to\mathbb C$ such that
 (a) $|1-c|\le k\,|1+c|$ a.e.;
 (b) $c\,\overline{u_z}\in L^2_{loc}(\mathbb D)$ and $\operatorname{Re}\partial_z\big(c\,\overline{u_z}\big)=0$ in $\mathcal D'(\mathbb D)$;
 (c) $\displaystyle\mu_h=\kappa\,\frac{\overline{u_z}}{u_z}$ a.e., where $\displaystyle\kappa:=\frac{1-c}{1+\bar c}$ (so $|\mu_h|=|\kappa|\le k$).
(ii) Conversely, for every measurable $c$ with (a), (b) there is an admissible $(\varphi,U,h)$ with $h:\mathbb D\to\mathbb D$ a
$k$-qc homeomorphism, $h(0)=0$, and $\mu_h$ given by (c); $h$ is unique up to post-composition with a rotation.
(iii) In (i), $c=-i\,\tilde v_{\bar z}/\overline{u_z}$ where $\tilde v=\operatorname{Im}(W\circ h)$ and $W$ is holomorphic with $\operatorname{Re}W=U$;
the NPS map corresponds to $c=\varphi^2$ (then $\tilde v=v$ is the stream function).

*Proof.* (i) $\Omega=h(\mathbb D)$ is simply connected, so $U=\operatorname{Re}W$ with $W$ holomorphic on $\Omega$. By (F3),
$\tilde w:=W\circ h\in W^{1,2}_{loc}(\mathbb D)$ and $\tilde w_{\bar z}=W'(h)h_{\bar z}=\mu_h\,W'(h)h_z=\mu_h\tilde w_z$ a.e.
$\operatorname{Re}\tilde w=U\circ h=u$, so $\tilde v:=\operatorname{Im}\tilde w\in W^{1,2}_{loc}$ is real. On $\mathbb D\setminus\mathrm{Crit}(u)$ (full
measure, Lemma 1.1) define $c:=-i\tilde v_{\bar z}/\overline{u_z}$. Then $\tilde v_{\bar z}=ic\,\overline{u_z}$,
$\tilde v_z=\overline{\tilde v_{\bar z}}=-i\bar c\,u_z$, hence
$$\tilde w_z=u_z+i\tilde v_z=(1+\bar c)\,u_z,\qquad \tilde w_{\bar z}=\overline{u_z}+i\tilde v_{\bar z}=(1-c)\,\overline{u_z}.$$
The Beltrami relation gives $(1-c)\overline{u_z}=\mu_h(1+\bar c)u_z$ a.e.; taking moduli, $|1-c|=|\mu_h||1+c|\le k|1+c|$, which is (a);
(a) forces $1+\bar c\ne0$ (else $2=|1-c|\le0$), so (c) follows. For (b): $c\,\overline{u_z}=-i\tilde v_{\bar z}\in L^2_{loc}$ and
$\partial_z(c\,\overline{u_z})=-i\partial_z\partial_{\bar z}\tilde v=-\frac i4\Delta\tilde v$, $i$ times a real distribution.
(ii) Let $V:=2ic\,\overline{u_z}\in L^2_{loc}$, viewed as the real vector field $(\operatorname{Re}V,\operatorname{Im}V)$. Then
$\operatorname{curl}V=2\operatorname{Im}\partial_zV=2\operatorname{Im}\big(2i\,\partial_z(c\overline{u_z})\big)=4\operatorname{Re}\partial_z(c\overline{u_z})=0$ in $\mathcal D'$.
$\mathbb D$ is simply connected, so (Poincaré lemma for $L^2_{loc}$ fields, e.g. by mollification) $V=\nabla\tilde v=2\tilde v_{\bar z}$ for a
real $\tilde v\in W^{1,2}_{loc}$. With $\tilde w:=u+i\tilde v$ the computation in (i) gives $\tilde w_{\bar z}=\mu\tilde w_z$,
$\mu=\kappa\overline{u_z}/u_z$, $|\mu|\le k$. By (F2), $\tilde w=W\circ h$ with $h:\mathbb D\to\mathbb D$ qc, $\mu_h=\mu$; composing with a Möbius map,
$h(0)=0$. Then $U:=\operatorname{Re}W$ is harmonic and $U\circ h=u$. Uniqueness: (F1). (iii) is the definition used in (i); for
$c=\varphi^2$: $\operatorname{Re}\partial_z(\varphi^2\overline{u_z})=\operatorname{Re}\partial_z(\varphi^2u_{\bar z})=\frac14\operatorname{div}(\varphi^2\nabla u)=0$, and
$\kappa=\frac{1-\varphi^2}{1+\varphi^2}=m$, which is the NPS coefficient. $\square$

**Remark 1.2.** $c\equiv1$ (i.e. $\mu\equiv0$, $h$ conformal) is admissible iff $\operatorname{Re}\partial_z\overline{u_z}=\frac14\Delta u=0$, i.e. iff $u$ is
harmonic. The phase $\overline{u_z}/u_z$ of $\mu_h$ is the same for **all** admissible $h$; only the amplitude $\kappa$ is free,
subject to the linear constraint (b) on $c$. Near a critical point of order $k$ the phase is
$e^{-2ik\arg(z-z_0)}\times(\text{continuous nonvanishing})$ (Lemma 2.1 below).

**Corollary 1.3 (explicit sub-family).** Assume $\|\nabla\psi\|_\infty<\infty$ and write $u_z=e^sG$ (Lemma 1.1). For every holomorphic
$A$ on $\mathbb D$, $c:=\varphi^2+\overline{A}\,e^{-\bar s}$ satisfies (b); it satisfies (a) with $k=\frac{\varepsilon'}{2-\varepsilon'}$ whenever
$\varepsilon':=\|1-\varphi^2\|_\infty+\|A\|_\infty e^{\|s\|_\infty}<1$.
*Proof.* $c\,\overline{u_z}=\varphi^2\overline{u_z}+\overline A e^{-\bar s}e^{\bar s}\overline G=\varphi^2\overline{u_z}+\overline{AG}$, and
$\partial_z\overline{AG}=0$; so (b) reduces to the NPS case. $|1-c|\le\varepsilon'$ and $|1+c|\ge2-\varepsilon'$. $\square$

**Remark 1.4 (the NPS choice is not canonical).** For $q\equiv0$ every constant $\varphi\equiv\varphi_0\in(0,1)$ is a positive solution;
then $m\equiv\frac{1-\varphi_0^2}{1+\varphi_0^2}\ne0$ and the NPS map is the nontrivial "Teichmüller-type" map of §3–§4, while
$A\equiv1-\varphi_0^2$ in Cor. 1.3 gives $c\equiv1$, $h=\mathrm{id}$. So any analysis of (Q2-int) must use the freedom of Theorem 1, and
(Q2-NPS) is a strictly stronger (though natural) statement.

## 2. Rigidity at critical points  [proved]
**Lemma 2.1.** Let $z_0\in\mathrm{Crit}(u)$. Then $d:=\operatorname{ord}_{z_0}(u-u(z_0))$ is finite, $d\ge2$, the lowest-order Taylor term of
$u-u(z_0)$ at $z_0$ is $\operatorname{Re}(a(z-z_0)^d)$ with $a\ne0$, and $d-1=\operatorname{ord}_{z_0}G=:k$ (the *order* of the critical point).
*Proof.* By Lemma 1.1 on a small disc around $z_0$, $|u_z|=e^{\operatorname{Re}s}|G|\ge c|z-z_0|^{k}$ with $k=\operatorname{ord}_{z_0}G<\infty$, so
$u-u(z_0)$ cannot vanish to infinite order; let $P_d$ be its lowest nonzero homogeneous Taylor polynomial ($u\in C^\infty$). In
$\varphi^2\Delta u+\nabla\varphi^2\cdot\nabla u=0$ the terms of homogeneous degree $d-2$ are $\varphi(z_0)^2\Delta P_d$ (the second term is
$O(|z-z_0|^{d-1})$), so $\Delta P_d=0$ and $P_d=\operatorname{Re}(a(z-z_0)^d)$, $a\ne0$. Then $u_z=\frac{ad}2(z-z_0)^{d-1}+O(|z-z_0|^d)$, and
comparing with $u_z=e^{s}G$ ($s$ continuous) gives $d-1=k$. $\square$

**Proposition 2.2 (differentiable admissible maps are conformal at critical points of order $\ge2$).** Let $(\varphi,U,h)$ be
admissible, $h$ orientation preserving, $z_0$ a critical point of $u$ of order $k\ge2$, and suppose $h$ is (real) differentiable
at $z_0$ with invertible differential $\Lambda\zeta=\alpha\zeta+\beta\bar\zeta$. Then $\beta=0$.
*Proof.* Put $\zeta_0=h(z_0)$. $U$ is harmonic and nonconstant near $\zeta_0$, so
$U(\zeta)-U(\zeta_0)=\operatorname{Re}(b(\zeta-\zeta_0)^{j+1})+O(|\zeta-\zeta_0|^{j+2})$ with $b\ne0$, $j\ge0$. Since
$h(z)-\zeta_0=\Lambda(z-z_0)+o(|z-z_0|)$ and $|h(z)-\zeta_0|=O(|z-z_0|)$,
$u(z)-u(z_0)=\operatorname{Re}\big(b(\Lambda(z-z_0))^{j+1}\big)+o(|z-z_0|^{j+1})$. The polynomial $Q(\zeta):=\operatorname{Re}(b(\Lambda\zeta)^{j+1})$ is
homogeneous of degree $j+1$ and not identically zero ($\Lambda$ is onto). Comparing with Lemma 2.1: $j+1=d=k+1$ and
$Q(\zeta)=\operatorname{Re}(a\zeta^{n})$, $n:=k+1\ge3$. Expand $b(\alpha\zeta+\beta\bar\zeta)^n=\sum_{l=0}^n\gamma_l\zeta^{n-l}\bar\zeta^l$,
$\gamma_l=b\binom nl\alpha^{n-l}\beta^l$. A real homogeneous polynomial has a unique representation $\sum_lc_l\zeta^{n-l}\bar\zeta^l$ with
$c_{n-l}=\overline{c_l}$, and $\operatorname{Re}\sum_l\gamma_l\zeta^{n-l}\bar\zeta^l$ has $c_l=\frac12(\gamma_l+\overline{\gamma_{n-l}})$; $\operatorname{Re}(a\zeta^n)$ has
$c_l=0$ for $1\le l\le n-1$. For $l=1$: $\gamma_1=-\overline{\gamma_{n-1}}$, so $|\alpha|^{n-1}|\beta|=|\alpha||\beta|^{n-1}$. Orientation
preservation and invertibility give $|\alpha|>|\beta|$; if $\beta\ne0$ then $|\alpha|^{n-2}=|\beta|^{n-2}$ with $n-2\ge1$, a contradiction. $\square$

(For $k=1$ the same computation gives only one real condition, $\operatorname{Re}(b\alpha\beta)=0$.)

**Corollary 2.3 (the NPS map is not $C^1$ at critical points where $\varphi\ne1$).** If $z_0\in\mathrm{Crit}(u)$ (any order $k\ge1$) and
$\varphi(z_0)\ne1$, then $h_{\rm NPS}$ is not $C^1$ with invertible differential on any neighbourhood of $z_0$.
*Proof.* If it were, $\mu_h=h_{\bar z}/h_z$ would be continuous at $z_0$ (there $|h_z|>|h_{\bar z}|\ge0$). On a punctured neighbourhood
$\mu_h$ and $\mu_{\rm NPS}=m\,e^{-2i\operatorname{Im}s}\,\overline G/G$ are continuous and equal a.e., hence equal. But with $G=(z-z_0)^kG_1$,
$G_1(z_0)\ne0$, $\overline G/G=e^{-2ik\arg(z-z_0)}\,\overline{G_1}/G_1$ has no limit at $z_0$, while $m\to m(z_0)\ne0$ and $s$ is continuous. $\square$

So $C^1$ admissible maps exist only if the amplitude can be made to vanish at every critical point of order $\ge2$
($c\to1$ there); whether this is compatible with uniform bounds is part of (Q2-$C^1$) (see §7, Route B).

## 3. Exact models with constant amplitude  [proved]
**Theorem 3 (one critical point of order $k$; uniform in $k$).** Let $k\ge0$, $n=k+1$, $|b|<1$, and
$$h(z):=z\,\big(1+b(\bar z/z)^n\big)^{1/n}\quad(z\ne0),\qquad h(0)=0,$$
with the principal branch of $(1+w)^{1/n}$, $|w|<1$. Then: (a) $h$ is a homeomorphism of $\mathbb C$, homogeneous of degree 1,
$h^n=z^n+b\bar z^n$; (b) $\mu_h=b\,(\bar z/z)^{k}$ a.e.; (c) $h$ is $L$-bi-Lipschitz on $\mathbb C$ with
$$L=\frac{1+|b|}{1-|b|}\quad\text{independent of }k;$$
(d) every homeomorphic $W^{1,2}_{loc}$ solution of $f_{\bar z}=b(\bar z/z)^kf_z$ on $\mathbb C$ is $f=\alpha h+\beta$ ($\alpha\ne0$), hence $L$-bi-Lipschitz
after scaling; (e) if $|b|<1/3$, the solution $h_{\mathbb D}:\mathbb D\to\mathbb D$, $h_{\mathbb D}(0)=0$, of the same equation on $\mathbb D$ is
$L'(|b|)$-bi-Lipschitz on $\frac12\mathbb D$, $L'$ independent of $k$.

Note $b(\bar z/z)^k=b\,\overline{G}/G$ for $G=z^k$: this is exactly the constant-amplitude coefficient at a single critical point of
order $k$ (Remark 1.2), e.g. the NPS coefficient for $q\equiv0$, $\varphi\equiv\varphi_0$, $u=\operatorname{Re}z^{k+1}$, with $b=m$.

*Proof.* Write $z=re^{i\theta}$, $w(\theta)=be^{-2in\theta}$; then $h(re^{i\theta})=re^{i\theta}(1+w)^{1/n}$ and $h^n=z^n(1+b\bar z^n/z^n)=z^n+b\bar z^n$.
(a) $\arg h=\Theta(\theta):=\theta+\frac1n\operatorname{Arg}(1+w(\theta))$ (single-valued since $|w|<1$), and
$\Theta'(\theta)=1+\frac1n\operatorname{Im}\frac{-2inw}{1+w}=1-2\operatorname{Re}\frac{w}{1+w}=\operatorname{Re}\frac{1-w}{1+w}=\frac{1-|w|^2}{|1+w|^2}>0$, with
$\Theta(\theta+2\pi)=\Theta(\theta)+2\pi$. So $h$ maps each ray $\{\arg z=\theta\}$ linearly onto the ray $\{\arg=\Theta(\theta)\}$ and $\Theta$ is a
circle homeomorphism: $h$ is a homeomorphism of $\mathbb C$, smooth on $\mathbb C\setminus\{0\}$.
(b) On $\mathbb C\setminus\{0\}$, locally $h=\Phi^{1/n}$ with $\Phi=z^n+b\bar z^n$ and a holomorphic branch of $\zeta^{1/n}$ near $\Phi(z)\ne0$; post-composition
with a holomorphic map does not change $\mu$: $\mu_h=\Phi_{\bar z}/\Phi_z=\frac{nb\bar z^{n-1}}{nz^{n-1}}=b(\bar z/z)^k$.
(c) Differentiating $h^n=z^n+b\bar z^n$: $nh^{n-1}h_z=nz^{n-1}$, so $h_z=(z/h)^{n-1}$ and $|h_z|=|1+w|^{-(n-1)/n}$. Hence
$|Dh|=|h_z|(1+|b|)\le(1+|b|)(1-|b|)^{-(n-1)/n}\le\frac{1+|b|}{1-|b|}$ and $\ell(Dh)=|h_z|(1-|b|)\ge(1-|b|)(1+|b|)^{-(n-1)/n}\ge\frac{1-|b|}{1+|b|}$
on $\mathbb C\setminus\{0\}$. For $z_1,z_2\in\mathbb C$ the segment $[z_1,z_2]$ meets $0$ at most once (or lies on a line through $0$); integrating $Dh$
along it (splitting at $0$, $h$ continuous) gives $|h(z_1)-h(z_2)|\le L|z_1-z_2|$. The same argument for $h^{-1}$ (smooth off $0$,
$\|D(h^{-1})\|=1/\ell(Dh)\le L$) gives the lower bound.
(d) $f\circ h^{-1}$ is a $1$-qc homeomorphism of $\mathbb C$, hence a conformal automorphism, i.e. affine.
(e) Let $\Omega=h(\mathbb D)$ and $A:\Omega\to\mathbb D$ the Riemann map with $A(0)=0$; then $h_{\mathbb D}=A\circ h$ up to rotation (F1). Since
$|h(z)|/|z|=|1+w|^{1/n}\in[1-|b|,1+|b|]$: $D(0,1-|b|)\subset\Omega\subset D(0,1+|b|)$ and $h(\frac12\mathbb D)\subset E:=D(0,\frac{1+|b|}2)$, with
$\overline E\subset D(0,1-|b|)$ because $|b|<1/3$. Schwarz's lemma for $A((1-|b|)\,\cdot)$ gives $|A(\zeta)|\le|\zeta|/(1-|b|)\le\rho_b:=\frac{1+|b|}{2(1-|b|)}<1$ on $E$.
Koebe's estimate for $A^{-1}$, $\frac14(1-|\omega|^2)|(A^{-1})'(\omega)|\le\operatorname{dist}(A^{-1}(\omega),\partial\Omega)\le(1-|\omega|^2)|(A^{-1})'(\omega)|$, with
$\operatorname{dist}(\zeta,\partial\Omega)\in[\frac{1-3|b|}2,\,2]$ for $\zeta\in E$, gives $c_b\le|A'|\le C_b$ on $E$ (convex) and on $A(E)\subset D(0,\rho_b)$
(convex) for $A^{-1}$. Composing with (c) on the convex set $\frac12\mathbb D$: $h_{\mathbb D}$ is $L'$-bi-Lipschitz on $\frac12\mathbb D$, $L'=L\max(C_b,c_b^{-1})$. $\square$

**Remark 3.1 (only one angular mode is resonant).** For $j\in\mathbb Z\setminus\{2\}$, $g_j:=\frac{2}{2-j}\,re^{i(j-1)\theta}$ satisfies
$\partial_{\bar z}g_j=e^{ij\theta}$ and $\partial_zg_j=\frac{j}{2-j}e^{i(j-2)\theta}$ (use $\partial_{\bar z}(re^{ip\theta})=\frac{1-p}2e^{i(p+1)\theta}$,
$\partial_z(re^{ip\theta})=\frac{1+p}2e^{i(p-1)\theta}$). So the homogeneous coefficient $e^{ij\theta}$ has a Lipschitz (degree-1) first-order
correction iff $j\ne2$; $j=2$ is the radial stretch ($z|z|^\alpha$, $\mu=\frac\alpha{2+\alpha}\frac z{\bar z}$), not bi-Lipschitz. The phases of admissible
coefficients about a critical point of order $k$ have $j=-2k$, never $2$ (Theorem 3 is the exact nonlinear version).

**Proposition 3.4 (no critical points, oscillating $u_z$; uniform in the frequency).** Let $\lambda\in\mathbb C\setminus\{0\}$, $|b|<1$,
$G=e^{\lambda z}$, so $\overline G/G=e^{-2i\operatorname{Im}(\lambda z)}$. The equation $h_{\bar z}=b\,\overline G/G\,h_z$ has a homeomorphic solution on $\mathbb C$
which is $\frac{1+|b|}{1-|b|}$-bi-Lipschitz, independently of $\lambda$.
*Proof.* Write $\lambda=|\lambda|e^{i\gamma}$. If $h'$ solves $h'_{\bar z}=\mu'h'_z$, then $h(z):=h'(e^{i\gamma}z)$ has $\mu_h(z)=e^{-2i\gamma}\mu'(e^{i\gamma}z)$;
so it suffices to treat $\mu'(z)=b'e^{-2iNy}$ with $N=|\lambda|$, $b'=be^{2i\gamma}$. Try $h(z)=z+\eta(y)$: $h_{\bar z}=\frac i2\eta'(y)$,
$h_z=1-\frac i2\eta'(y)$. With $\zeta:=\frac i2\eta'=\mu'/(1+\mu')$ we get $\mu_h=\zeta/(1-\zeta)=\mu'$. Thus
$\eta(y)=-2i\int_0^y\frac{\mu'(t)}{1+\mu'(t)}dt$ (bounded, $\pi/N$-periodic: the integrand $\sum_{j\ge1}(-1)^{j+1}b'^je^{-2iNjt}$ has mean $0$).
$h_z=1/(1+\mu')$, so $|h_z|\in[\frac1{1+|b|},\frac1{1-|b|}]$, $|Dh|\le\frac{1+|b|}{1-|b|}$, $\ell(Dh)\ge\frac{1-|b|}{1+|b|}$. $h$ is a bijection:
$y\mapsto y+\operatorname{Im}\eta(y)$ has derivative $1+\operatorname{Im}\eta'=\operatorname{Re}\frac{1-\mu'}{1+\mu'}=\frac{1-|\mu'|^2}{|1+\mu'|^2}>0$ and tends to $\pm\infty$, and for
fixed $y$, $x\mapsto x+\operatorname{Re}\eta(y)$ is a translation. $\mathbb C$ is convex, so the derivative bounds give the bi-Lipschitz bound for $h$
and for $h^{-1}$. $\square$ (The disc version on $\frac12\mathbb D$ follows by the Koebe argument of Theorem 3(e).)

These two models are the two "extreme" local behaviours of the admissible phase (a high-order critical point; a zero-free $u_z$
with large $|\nabla\arg u_z|$). Both are uniformly bi-Lipschitz; neither uses smallness of $b$. §4–§5 show that the
uniformity breaks down for *many* critical points arranged so that $u$ imitates a logarithmic singularity.

## 4. First-order theory for constant amplitude  [proved]
Setting: $G$ a polynomial of degree $n\ge1$, $\nu:=\overline G/G$ (unimodular, smooth off $Z(G)$), $P$ a polynomial with $P'=G$.
For a bounded measurable $E$ and $z_0\in\mathbb C$ put
$$B_E\nu(z_0):=-\frac1\pi\lim_{\epsilon\to0}\iint_{E\setminus D(z_0,\epsilon)}\frac{\nu(w)}{(w-z_0)^2}\,dA(w)\qquad(\text{Beurling transform of }\nu\chi_E).$$
Relevance: for $\mu=b\,\nu\chi_E$ the principal solution satisfies $\partial_zH^b=1+b\,B_E\nu+O(b^2)$ (F7 in §5), so $B_E\nu$ is the
first-order term of $\log\partial_zH^b$ in the amplitude.

**Theorem 4 (residue formula; independence of the truncation).** Let $D=D(c,R)$ be any open disc containing $Z(G)\cup\{z_0\}$.
Then $B_D\nu(z_0)$ exists and
$$B_D\nu(z_0)=\sum_{a\in Z(G)\setminus\{z_0\}}\overline{\big(P(a)-P(z_0)\big)}\;\operatorname*{Res}_{w=a}\frac{1}{G(w)(w-z_0)^2}.\tag{4.1}$$
In particular $B_D\nu(z_0)$ is the same for all such discs; call it $B\nu(z_0)$ (it is also $\lim_{R\to\infty}B_{D(z_0,R)}\nu(z_0)$). For a
simple zero, $\operatorname{Res}_{w=a}=1/(G'(a)(a-z_0)^2)$.

*Proof.* Put $\Phi(w):=\overline{(P(w)-P(z_0))}\,/\,\big(G(w)(w-z_0)^2\big)$ on $\mathbb C\setminus(Z(G)\cup\{z_0\})$. Since
$\partial_{\bar w}\overline{P(w)}=\overline{G(w)}$, $\partial_{\bar w}\Phi=\nu(w)(w-z_0)^{-2}$. Let $\Omega_\delta$ be $D$ minus the closed $\delta$-discs about
the points of $Z(G)\cup\{z_0\}$. By Green's formula $\iint_{\Omega_\delta}\partial_{\bar w}\Phi\,dA=\frac1{2i}\oint_{\partial\Omega_\delta}\Phi\,dw$ (outer circle
positively, inner circles negatively oriented).
*Outer circle.* On $|w-c|=R$, $\bar w-\bar c=R^2/(w-c)$, so $\overline{P(w)-P(z_0)}=Q(1/(w-c))$ for a polynomial $Q$ (depending on $R$).
Hence on this circle $\Phi=\Phi_R$, where $\Phi_R(w):=Q(1/(w-c))/(G(w)(w-z_0)^2)$ is meromorphic on $\mathbb C$ with poles only in
$\{c\}\cup Z(G)\cup\{z_0\}\subset D$, and $\Phi_R(w)=O(|w|^{-n-2})$ at $\infty$. So $\oint_{|w-c|=R}\Phi\,dw=\oint_{|w-c|=R'}\Phi_R\,dw$ for
all $R'\ge R$, and letting $R'\to\infty$ shows that it is $0$.
*Circle about $a\in Z(G)\setminus\{z_0\}$, $k_a=\operatorname{ord}_aG$.* On $|w-a|=\delta$: $\overline{P(w)-P(z_0)}=\overline{P(a)-P(z_0)}+O(\delta^{k_a+1})$
and $|G|^{-1}=O(\delta^{-k_a})$, so this boundary piece contributes $-\pi\,\overline{(P(a)-P(z_0))}\operatorname{Res}_{w=a}\frac1{G(w)(w-z_0)^2}+O(\delta^2)$.
*Circle about $z_0$, $N_0=\operatorname{ord}_{z_0}G\ge0$.* With $G=\gamma(w-z_0)^{N_0}(1+O(|w-z_0|))$, $\gamma\ne0$, we have
$P(w)-P(z_0)=\frac{\gamma}{N_0+1}(w-z_0)^{N_0+1}(1+O(|w-z_0|))$, so on $w-z_0=\delta e^{i\theta}$,
$\Phi=\frac{\bar\gamma}{\gamma(N_0+1)}\delta^{-1}e^{-i(2N_0+3)\theta}+O(1)$, and $\oint\Phi\,dw=\frac{i\bar\gamma}{\gamma(N_0+1)}\int_0^{2\pi}e^{-i(2N_0+2)\theta}d\theta+O(\delta)=O(\delta)$.
Since $\nu(w)(w-z_0)^{-2}$ is bounded near each $a\ne z_0$, removing the discs about these $a$ does not change the limit; letting
$\delta\to0$ gives (4.1). $\square$

**Corollary 4.2 (closed form).** Let $L$ be the polynomial of degree $\le n-1$ with $L-\overline{P(a)}$ vanishing to order $k_a$ at every
$a\in Z(G)$ (Hermite interpolation of the conjugated critical values with flat jets). Then on $\mathbb C\setminus Z(G)$,
$$B\nu=\partial_z\Psi,\qquad \partial_{\bar z}\Psi=\nu,\qquad \Psi:=\frac{\overline P-L}{G}.$$
*Proof.* $\partial_{\bar z}\Psi=\overline G/G$ is clear. Fix $z_0\notin Z(G)$. $(L-\overline{P(a)})/G$ is holomorphic at $a$, so
$\operatorname{Res}_a\frac{L(w)}{G(w)(w-z_0)^2}=\overline{P(a)}\operatorname{Res}_a\frac1{G(w)(w-z_0)^2}$. Both $\frac{L}{G(w-z_0)^2}$ and $\frac1{G(w-z_0)^2}$ are
$O(w^{-3})$ at $\infty$, so the residue theorem gives $\sum_a\overline{P(a)}\operatorname{Res}_a\frac1{G(w-z_0)^2}=-(L/G)'(z_0)$ and
$\sum_a\operatorname{Res}_a\frac1{G(w-z_0)^2}=-(1/G)'(z_0)=G'(z_0)/G(z_0)^2$. By (4.1), $B\nu(z_0)=-(L/G)'(z_0)-\overline{P(z_0)}G'(z_0)/G(z_0)^2=\partial_z\Psi(z_0)$. $\square$

So $h=z+b\Psi$ solves $h_{\bar z}=b\nu h_z$ to first order in $b$; $\Psi$ is the linearized constant-amplitude deformation.

**Proposition 4.3 (exact values).**
(a) $G=w^N(w-a)^M$ ($N\ge0$, $M\ge1$, $a\ne0$): $\displaystyle B\nu(0)=-\Big(\frac{\bar a}{a}\Big)^{N+M+1}\frac{M}{(N+1)(N+M+1)}=-\Big(\frac{\bar a}{a}\Big)^{N+M+1}\Big(\frac1{N+1}-\frac1{N+M+1}\Big).$
(b) (*ring with a gap*) $N\ge2$, $\omega=e^{2\pi i/N}$, $G_N(w):=\frac{w^N-1}{w-1}=\sum_{j=0}^{N-1}w^j$, with zeros $\omega^k$, $1\le k\le N-1$, and
$\nu_N:=\overline{G_N}/G_N$:
$$B\nu_N(1)=1-H_N,\qquad B\nu_N(0)=\frac1N-\frac1{N-1},\qquad H_N:=\sum_{j=1}^N\frac1j .$$
Hence $\sup_{G,z_0}|B(\overline G/G)(z_0)|=\infty$; for every degree $n\ge1$ there is $G$ with $|B\nu(z_0)|=H_{n+1}-1\ge\log(n+1)-1$ at a
point $z_0\notin Z(G)$.

*Proof.* (a) $P(w)=\int_0^ww^N(w-a)^Mdw$ gives $P(a)=a^{N+M+1}(-1)^M\frac{N!\,M!}{(N+M+1)!}$, and
$\operatorname{Res}_{w=a}\frac{1}{w^{N+2}(w-a)^M}=\frac1{(M-1)!}\frac{d^{M-1}}{dw^{M-1}}w^{-N-2}\big|_{a}=(-1)^{M-1}\frac{(N+M)!}{(M-1)!\,(N+1)!}a^{-N-M-1}$.
Insert in (4.1) ($z_0=0$ is the only other point of $Z(G)$, and $P(0)=0$).
(b) $P(w)=\sum_{j=1}^Nw^j/j$. For $a=\omega^k$: $a^N=1$, so $G_N'(a)=Na^{N-1}/(a-1)=N/(a(a-1))$ and
$\overline{P(a)-P(1)}=\sum_{j=1}^N(\bar a^j-1)/j$, $\frac1{G_N'(a)(a-1)^2}=\frac{a}{N(a-1)}=\frac1{N(1-\bar a)}$. For $x^N=1\ne x$,
$\sum_{m=0}^{N-1}mx^m=\frac N{x-1}$, i.e. $\frac1{1-\omega^{-k}}=-\frac1N\sum_{m=0}^{N-1}m\,\omega^{-km}$. Therefore, using
$\sum_{k=1}^{N-1}\omega^{-kl}=N\,[N\mid l]-1$,
$$B\nu_N(1)=-\frac1{N^2}\sum_{j=1}^N\sum_{m=0}^{N-1}\frac mj\sum_{k=1}^{N-1}\big(\omega^{-k(j+m)}-\omega^{-km}\big)=-\frac1N\sum_{j=1}^N\sum_{m=0}^{N-1}\frac mj\big([N\mid j+m]-[N\mid m]\big).$$
Terms with $N\mid m$ have $m=0$; $N\mid j+m$ means $m=N-j$ ($1\le j\le N-1$) or $(j,m)=(N,0)$. So
$B\nu_N(1)=-\frac1N\sum_{j=1}^{N-1}\frac{N-j}j=-H_{N-1}+\frac{N-1}N=1-H_N$. At $z_0=0$: $\frac1{G_N'(a)a^2}=\frac{1-\bar a}N$ and
$\overline{P(a)-P(0)}=\sum_j\bar a^j/j$, so $B\nu_N(0)=\frac1N\sum_{j=1}^N\frac1j\sum_{k=1}^{N-1}(\omega^{-kj}-\omega^{-k(j+1)})=\sum_j\frac1j\big([j=N]-[j=N-1]\big)$. $\square$

**Remark 4.4 (mechanism)** [heuristic]. $P=\sum_{j\le N}w^j/j$ is the $N$-th partial sum of $-\log(1-w)$. Inside the unit circle, at
distances $1/N\ll|w-1|\ll1$ from the gap point, $u=\operatorname{Re}P\approx-\log|1-w|$ (a fundamental solution centred at $1$) and
$\nu_N\approx(1-w)/\overline{(1-w)}$: this is the resonant mode $j=2$ of Remark 3.1 (the radial stretch) about $1$, present on a half
disc over $\approx\log N$ dyadic scales. The exact solution for the coefficient $b\,(w-1)/\overline{(w-1)}$ is the radial stretch about $1$,
whose derivative changes by a factor $\approx N^{2b/(1-b)}$ across these scales. By contrast the concentric two-level values (a)
telescope ($\sum_j M_j/((N_j+1)(N_{j+1}+1))\le 1/(N_0+1)$) and one critical point of any order is harmless (Theorem 3).

## 5. The NPS map is not uniformly bi-Lipschitz
Two more cited facts.
- (F7) *Holomorphic dependence.* Let $\nu'$ be measurable with compact support, $|\nu'|\le1$, and $|b|<1$. The principal solution $H^b$
  of $H_{\bar z}=b\nu'H_z$ ($H^b(z)-z=O(1/z)$ at $\infty$) satisfies $\partial_zH^b=1+B\big((I-b\nu'B)^{-1}b\nu'\big)$, a Neumann series that
  converges in $L^p$ for $p>2$ with $|b|\,\|B\|_{L^p}<1$; so $b\mapsto\partial_zH^b-1$ is holomorphic into $L^p$ on $\{|b|<1\}$ and equals
  $bB\nu'+O(b^2)$ (Ahlfors–Bers, *Riemann's mapping theorem for variable metrics*, Ann. of Math. 72 (1960), theorem on analytic dependence on parameters; [AIM] Ch. 5).
  If moreover $\nu'$ is $C^\infty$ on a disc $U$, then for $|b|\le r<1$ the maps $H^b$ are $C^\infty$ on $U$ with $\partial_zH^b\ne0$ and
  $C^2(U')$-norms ($U'\Subset U$) bounded uniformly in $b$ (Schauder theory for the Beltrami equation, [AIM] Ch. 15; normality of
  principal solutions). Hence for $z\in U$ the function $b\mapsto\partial_zH^b(z)$, a locally uniform limit as $\epsilon\to0$ of the
  holomorphic functions $b\mapsto$ (mean of $\partial_zH^b$ over $D(z,\epsilon)$), is holomorphic on $\{|b|<1\}$ with derivative
  $B\nu'(z)$ at $b=0$. [cited; the last deduction is a short sketch]
- (F8) *Distortion.* If $H$ is $K$-qc on $D(0,4)$ and $g$ is conformal on $H(D(0,4))$, then $\big|\log|g'(H(1))|-\log|g'(H(0))|\big|\le C_K$.
  (The hyperbolic distance of $H(0),H(1)$ in $H(D(0,4))$ is bounded by a constant depending only on $K$, since $K$-qc maps are
  uniformly continuous for the quasihyperbolic metrics (Gehring–Osgood, J. Analyse Math. 36 (1979)), and $\log|g'|$ is Lipschitz
  for the hyperbolic metric by Koebe's distortion theorem.) [cited]

**Theorem 5 (constant amplitude: no uniform bi-Lipschitz bound).** Let $0<\beta<1$, $L\ge1$, $K=\frac{1+\beta}{1-\beta}$,
$M:=2\log L+2\log\frac1{1-\beta}+C_K$, and let $N\ge2$ satisfy $H_N-2>\frac{4M}{\pi\beta}$. Then there is $\gamma\in\mathbb R$ such that no
homeomorphic $W^{1,2}_{loc}$ solution of
$$h_{\bar z}=\beta e^{i\gamma}\,\frac{\overline{G_N}}{G_N}\,h_z\quad\text{on }D(0,4)$$
is $L$-bi-Lipschitz on $D(0,2)$. In particular there are no $b_0>0$, $L<\infty$ such that for all polynomials $G$ and all $|b|=b_0$ the
equation $h_{\bar z}=b(\overline G/G)h_z$ has a solution on $\mathbb C$ that is $L$-bi-Lipschitz: the constant-amplitude model lemma
("Lemma T" in `NOTE.md`) is false.

*Proof.* Suppose that for every $\gamma$ there is such a solution $h_\gamma$. Fix $\gamma$, $b=\beta e^{i\gamma}$, $\nu':=\nu_N\chi_{D(0,4)}$, and let
$H^b$ be the principal solution of (F7). On $D(0,4)$, $h_\gamma$ and $H^b$ are homeomorphic solutions of the same equation, so
$g:=h_\gamma\circ(H^b)^{-1}$ is $1$-qc, i.e. conformal on $H^b(D(0,4))$ (F2). The points $0,1$ are not zeros of $G_N$, so $\nu_N$ is smooth
near them and $\partial_zh_\gamma=g'(H^b)\,\partial_zH^b$ there. At $z\in\{0,1\}$ the bi-Lipschitz bound gives
$(1+\beta)|\partial_zh_\gamma|=|Dh_\gamma|\le L$ and $(1-\beta)|\partial_zh_\gamma|=\ell(Dh_\gamma)\ge1/L$, so $|\log|\partial_zh_\gamma(z)||\le\log L+\log\frac1{1-\beta}$.
With (F8), $\big|\log|\partial_zH^b(1)/\partial_zH^b(0)|\big|\le M$.
Let $f(b):=\log\big(\partial_zH^b(1)/\partial_zH^b(0)\big)$, holomorphic on $\{|b|<1\}$ with $f(0)=0$ (F7; the branch is fixed by continuity).
$\operatorname{Re}f$ is harmonic and $|\operatorname{Re}f|\le M$ on $\{|b|=\beta\}$, hence on $\{|b|\le\beta\}$. Since $w\mapsto\tan\frac{\pi w}{4M'}$ maps
$\{|\operatorname{Re}w|<M'\}$ onto $\mathbb D$ with derivative $\frac\pi{4M'}$ at $0$, Schwarz's lemma for $t\mapsto\tan\frac{\pi f(\beta t)}{4M'}$ ($M'>M$) gives
$|f'(0)|\le\frac{4M}{\pi\beta}$. By (F7) and Theorem 4 (the disc $D(0,4)$ contains $Z(G_N)\cup\{0,1\}$) and Proposition 4.3(b),
$f'(0)=B_{D(0,4)}\nu_N(1)-B_{D(0,4)}\nu_N(0)=1-H_N-\frac1N+\frac1{N-1}$, so $|f'(0)|\ge H_N-2>\frac{4M}{\pi\beta}$: a contradiction.
The last sentence of the theorem follows by restricting to $D(0,4)$, since $\{b\overline G/G\}$ is invariant under $G\mapsto e^{i\alpha}G$. $\square$

**Corollary 5.1 ((Q2-NPS) is false).** Let $\lambda\in\mathbb R\setminus\{0\}$ with $|\lambda|$ small (in particular $|\lambda|\le\varepsilon_0$),
$q\equiv\lambda$, and let $\varphi>0$ be *any* positive solution of $\Delta\varphi+\lambda\varphi=0$ in $\mathbb D$ (e.g. the one of NPS Lemma 3.3).
For every $L<\infty$ there is a solution $F$ of $\Delta F+\lambda F=0$ in $\mathbb D$ such that the NPS map $h$ of $F$ (the homeomorphism of
$\mathbb D$ with $\mu_h=m\,\overline{u_z}/u_z$, $u=F/\varphi$, $m=\frac{1-\varphi^2}{1+\varphi^2}$) is not $L$-bi-Lipschitz on $\frac12\mathbb D$. So no bound
$C(\|q\|)$ as in the question holds for the map constructed by NPS.

*Proof.* *Helmholtz polynomials.* For $z^*\in\mathbb C$, $j\ge0$ put $E_j(t):=\sum_{k\ge0}\frac{j!}{k!(j+k)!}(-\lambda t/4)^k$ and
$\mathcal H_j(z):=(z-z^*)^jE_j(|z-z^*|^2)$. With $\zeta=z-z^*$, $t=|\zeta|^2$: $\Delta(\zeta^jE(t))=4\zeta^j\big((j+1)E'+tE''\big)$, and the
recursion $4(k+1)(j+k+1)e_{k+1}=-\lambda e_k$ of the coefficients gives $(\Delta+\lambda)\mathcal H_j=0$ on $\mathbb C$; $\lambda$ is real, so
$\operatorname{Re}(p\,\mathcal H_j)$ is a real solution for $p\in\mathbb C$.
*Choice of point.* $\Delta\varphi=-\lambda\varphi\ne0$, so $\varphi\not\equiv1$ on $\frac12\mathbb D$; fix $z^*$, $|z^*|<\frac12$, with $\varphi(z^*)\ne1$, and put
$\beta:=|m(z^*)|\in(0,1)$. Take $N$ as in Theorem 5 (for this $\beta$, $L$) and suppose, for contradiction, that every NPS map is
$L$-bi-Lipschitz on $\frac12\mathbb D$. Fix $\gamma\in\mathbb R$ and choose $\alpha$ with $\operatorname{sgn}(m(z^*))e^{-2i\alpha}=e^{i\gamma}$.
*Blow-up.* Let $P(\zeta)=e^{i\alpha}\sum_{j=1}^N\zeta^j/j=\sum_jp_j\zeta^j$ and $F_\delta:=\operatorname{Re}\sum_jp_j\delta^{-j}\mathcal H_j$, $u_\delta=F_\delta/\varphi$, $h_\delta$ the NPS map.
Then $F_\delta(z^*+\delta\zeta)=\operatorname{Re}\sum_jp_j\zeta^jE_j(\delta^2|\zeta|^2)\to\operatorname{Re}P(\zeta)$ in $C^1_{loc}(\mathbb C)$, so $U_\delta(\zeta):=u_\delta(z^*+\delta\zeta)\to\operatorname{Re}P/\varphi(z^*)$
and $\partial_\zeta U_\delta\to e^{i\alpha}G_N/(2\varphi(z^*))$ locally uniformly. The maps $H_\delta(\zeta):=\delta^{-1}\big(h_\delta(z^*+\delta\zeta)-h_\delta(z^*)\big)$ are $L$-bi-Lipschitz
on $D(0,(\frac12-|z^*|)/\delta)$, vanish at $0$, and $\mu_{H_\delta}(\zeta)=m(z^*+\delta\zeta)\,\overline{\partial_\zeta U_\delta(\zeta)}/\partial_\zeta U_\delta(\zeta)\to\beta e^{i\gamma}\nu_N(\zeta)$ for every
$\zeta\notin Z(G_N)$, with $\|\mu_{H_\delta}\|_\infty\le\max_{\overline{\mathbb D}}|m|<1$. By Arzelà–Ascoli a sequence $H_{\delta_i}$ converges locally uniformly on $\mathbb C$ to
an $L$-bi-Lipschitz homeomorphism $H$ of $\mathbb C$, and by (F6) $\mu_H=\beta e^{i\gamma}\nu_N$ a.e. Then $H|_{D(0,4)}$ is an $L$-bi-Lipschitz solution
for every $\gamma$, contradicting Theorem 5. $\square$

*Size of the counterexample* [heuristic, from Remark 4.4]: distortion $L$ needs $N\approx L^{c/\beta}$ with $\beta\approx|m(z^*)|\approx c'\|q\|$,
i.e. $F$ of degree $\approx\exp(c''\log L/\|q\|)$ at scale $\delta$.

## 6. Numerical evidence (code in `code_A/`, all runs `nice -n 10`, at most 2 cores)
- `first_order.py`: (4.1) against direct polar quadrature of the principal value, three configurations, agreement to $\approx10^{-5}$.
  `check_ring.py` (`out_ring.txt`): $B\nu_N(1)$ for $N=3,5,9$ by (4.1) and by quadrature: $-0.833333/-0.833335$,
  $-1.283333/-1.283332$, $-1.828968/-1.828963$, equal to $1-H_N$. [numerical]
- `scan_mp.py` (mpmath, 120 digits; double precision fails by cancellation for clustered zeros): random, hierarchical, tree and line
  configurations of up to 160 zeros, sup of $|B\nu|$ on probe grids $\le2.2$ (`out_*.txt`). Random zeros do not find the bad
  configurations. (`growth_random.py` with $n=320$ at 80 digits lost all precision; discarded.) [numerical]
- `adversarial.py`, `adversarial2.py` (`out_adv.txt`, `out_adv2.txt`): maximizing $|B\nu(0)|$ over $n$ simple zeros ($0\notin Z(G)$), BFGS
  with restarts and continuation in $n$, $n=2,\dots,24$. Every optimum found is the regular $(n+1)$-gon through $0$ (the ring with a
  gap, $|a|$ ratios $\sin(\pi k/(n+1))/\sin(\pi/(n+1))$), with value $H_{n+1}-1$ to 4 digits (e.g. $n=23$: $2.7760$). Conjecture: this is
  the maximum over $n$ simple zeros. With $0\in Z(G)$ the optima are smaller ($0.81$ for $n=10$). [numerical]

## 7. Status of (Q2-int) and the remaining gap
By Theorem 1 every admissible factorization is given by an amplitude field $c$ with $\operatorname{Re}\partial_z(c\,\overline{u_z})=0$ and
$|1-c|\le k|1+c|$; equivalently $c=-2i\,\partial_{\bar z}\Phi/\overline{u_z}$ for a real function $\Phi$ (Theorem 1(iii) with $\Phi=\tilde v/2$), and the
NPS map is $\Phi=v/2$, $c=\varphi^2$. Corollary 5.1 kills $c=\varphi^2$. What survives:
- **Blow-ups cannot disprove (Q2-int)** [proved, elementary]. At any point $z^*$, $A:\equiv(1-\varphi(z^*)^2)e^{s(z^*)}$ in Corollary 1.3 gives an
  admissible $c$ with $c(z^*)=1$, $|A|\le C\|q\|$, and $|c(z)-1|\le C_\alpha\|q\|\,|z-z^*|^\alpha$ ($\alpha<1$; $\varphi^2$ is Lipschitz and $s$ is Hölder with
  norms $O(\|q\|)$ by Lemma 1.1). In the blow-up of §5 the corresponding coefficients tend to $0$, the limit map is the identity,
  and Theorem 5 gives no contradiction. A disproof of (Q2-int) must create obstructions at many points or scales at once.
- **Smallest open test case** [to prove]. $q\equiv\lambda$, and $F$ whose $u$ contains rescaled rings with a gap $P_N((z-z_i)/\delta_i)$ at
  points $z_i$ and scales $\delta_i$ (possibly nested). Is there an admissible $c$ (e.g. $c=\varphi^2+\overline Ae^{-\bar s}$, $A$ holomorphic with
  $\overline{A(z_i)}e^{-\overline{s(z_i)}}\approx1-\varphi(z_i)^2$) giving a uniformly bi-Lipschitz $h$? For separated $z_i$ bounded holomorphic interpolation is
  available; clustered $z_i$ make interpolation of the non-holomorphic function $(1-\varphi^2)e^{s}$ costly (cf. interpolating $\bar z$ at $N$
  points of a circle), and the residual amplitude at $z_i$ must be $\lesssim1/\log N_i$ to keep the distortion of Remark 4.4 bounded.
- **Route B** [heuristic]. Choose $\Phi$ so that $c\approx1$ relative to local averages of $\varphi^2$ at every scale, with transitions
  costing $O(\|q\|\times\text{scale})$ (Dini-summable), possibly adding an oscillating correction of amplitude $\|q\|/N$ at wavelength $1/N$
  so that $\mu$ becomes Hölder and $h\in C^{1,\alpha}$. The key difficulty is the constraint $\operatorname{Re}\partial_z(c\overline{u_z})=0$ near the
  (arbitrarily many) critical points, where Proposition 2.2 forces $c(z_0)=1$ at critical points of order $\ge2$ if $h$ is to be $C^1$.
- **Weighted reformulation** [proved, elementary]. In complex notation $-2i\partial_{\bar z}\Phi=\Phi_y-i\Phi_x=:J\nabla\Phi$ (a divergence-free field)
  and $\overline{u_z}=\frac12\nabla u$. Writing $J\nabla\Phi=\frac12\nabla u+E$ gives $c-1=2E/\nabla u$ (complex quotient). Hence admissible amplitudes with
  $|c-1|\le\varepsilon$ correspond exactly to vector fields $E$ with
  $$\operatorname{div}E=-\tfrac12\Delta u=\nabla\psi\cdot\nabla u,\qquad |E|\le\tfrac\varepsilon2|\nabla u|$$
  (conversely $\frac12\nabla u+E$ is then divergence-free, hence equal to $J\nabla\Phi$ on the disc). NPS: $E=\frac12(\varphi^2-1)\nabla u$. This is a weighted
  divergence problem with weight $|\nabla u|=2e^{\operatorname{Re}s}|G|$ vanishing at the critical points; (Q2-int) asks for a solution $E$ whose
  coefficient $\mu=\kappa\,\overline{u_z}/u_z$, $\kappa=\frac{1-c}{1+\bar c}$, generates a uniformly bi-Lipschitz map.

## 8. Claims ledger (all unaudited)
| # | Claim | Tag |
|---|---|---|
| A1 | Lemma 1.1: equation for $u_z$, similarity principle, $\|\nabla\log\varphi\|_\infty\le C\|q\|$ | [proved] |
| A2 | Theorem 1: all admissible $h$ have $\mu_h=\kappa\overline{u_z}/u_z$, $\kappa=\frac{1-c}{1+\bar c}$, $c$ as in (a),(b); converse | [proved] |
| A3 | Corollary 1.3: explicit family $c=\varphi^2+\overline Ae^{-\bar s}$; Remark 1.4 (NPS choice not canonical) | [proved] |
| A4 | Proposition 2.2 / Corollary 2.3: rigidity at critical points; NPS map not $C^1$ where $\varphi\ne1$ | [proved] |
| A5 | Theorem 3, Proposition 3.4: exact models, bi-Lipschitz constant $\frac{1+\lvert b\rvert}{1-\lvert b\rvert}$, uniform in order / frequency | [proved] |
| A6 | Theorem 4, Corollary 4.2: residue formula, exact for every disc containing the zeros; Hermite closed form | [proved] |
| A7 | Proposition 4.3: two-level values (telescoping); ring with a gap $B\nu_N(1)=1-H_N$ | [proved] |
| A8 | Theorem 5: constant-amplitude maps are not uniformly bi-Lipschitz ("Lemma T" false) | [proved, modulo cited F7, F8] |
| A9 | Corollary 5.1: (Q2-NPS) false, already for $q\equiv\lambda\ne0$ and any positive $\varphi$ | [proved, modulo cited F6–F8] |
| A10 | Blow-ups cannot disprove (Q2-int) | [proved, elementary] |
| A11 | Ring with a gap maximizes $\lvert B\nu(z_0)\rvert$ among $n$ simple zeros ($=H_{n+1}-1$), $n\le24$ | [numerical] |
| A12 | Distortion of the NPS map $\approx N^{2\beta/(1-\beta)}$ for the ring with a gap | [heuristic] |
| A13 | (Q2-int) | [to prove] — open |
