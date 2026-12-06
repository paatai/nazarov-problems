# Constructor A — nodal-concentration (P040-Q1 = P067-Q15): reducing the power 15

Author role: constructor A (first pass, 2026-12-06). Mechanism: re-derive the Nazarov–Sodin (NS) proof while tracking every
power of ε, and remove two of the three losses: (i) stability on disks of radius $R/n$ is replaced by a *local* stability lemma
around each nodal component; (ii) the $\delta^{-1/2}$ Hessian loss in the exceptional-set estimate is replaced by Lipschitz–Gaussian
concentration of a local-amplitude functional (cost: a logarithm). The third loss (multiplicity: one bad cell is charged with all
components near it) is isolated as the smallest missing lemma.

Tags: **[proved — audit pending]** = complete proof written below, not yet audited; [conditional on X]; [numerical]; [heuristic];
[open].

## 0. Results of this pass (summary)
- **Theorem A [proved — audit pending].** There are absolute constants $c_0>0$ and $C_\ast$ such that for every $n\ge1$ and every
  $\varepsilon\in(0,1)$,
  $$\mathbb P\Big\{\Big|\frac{N(f)}{n^2}-a_n\Big|>\varepsilon\Big\}\le C_\ast\exp\Big(-c_0\,\frac{\varepsilon^{9}}{\log^{2}(e/\varepsilon)}\,n\Big),$$
  $a_n$ a median of $N(f)/n^2$. Consequently NS Theorem 1.1 holds with $c(\varepsilon)=c_0'\varepsilon^9/\log^2(e/\varepsilon)$: the power $15$
  is reduced to $9+o(1)$. (Around the median the bound is uniform in $n$ with an absolute prefactor; $C(\varepsilon)$ is needed only to
  pass from $a_n$ to $a=\lim a_n$.)
- Ingredients, each **[proved — audit pending]**: Lemma 2 (local stability), Lemma 3 (counting: $\theta n^2$ bad cells destroy
  $\le C\theta^{1/3}n^2$ components), Lemma 4 (bad cells of a perturbation), Proposition 5 (exceptional set with exponent
  $\delta^3/\log^2(e/\delta)$), Lemma 6 (main stability lemma).
- **Theorem B [conditional on ML(q,κ)]** (§6): a multiplicity lemma "θn² cells meet $\le C\theta^{\kappa}n^2$ components outside
  probability $Ce^{-c\theta^q n}$" gives $c(\varepsilon)\gtrsim\varepsilon^{\max(3,q)/\kappa}/\log^2$. With $\kappa=1$ (up to logs), $q\le3$: power $3+o(1)$.
- [heuristic] The one-sided route used here and by NS cannot go below power $3$ (§7).
- [numerical] evidence for ML (§8) — see that section for what was run.

## 1. Where NS lose powers of ε (audit of NS 2009, §4; TeX `data/src/P040/main.tex` lines 500–790)
NS Lemma 4.1: for $f\notin E$ and $\|g\|\le\rho$, $N(f+g)\ge N(f)-\varepsilon n^2$; Lévy then gives $c(\varepsilon)\simeq\min(\rho^2,\tau^2)$,
where $\mathbb P(E)\le e^{-c\tau^2 n}$. Their constraints (TeX lines 750–758) and the reason for each:

| constraint | origin |
|---|---|
| $R\gg\varepsilon^{-1}$ | components of diameter $>R/n$ are discarded; their number is $\le Cn^2/R$ (length $\le Cn$) |
| $\delta R^2\ll\varepsilon$ | $\le\delta n^2$ unstable disks of radius $3R/n$, each charged with $\le CR^2$ components (Faber–Krahn) |
| $\alpha\ll R\beta$ | Claim 4.4 is applied on the whole disk $3\mathcal D_j$, needs $\mu/\nu=\alpha/(\beta n)<R/n$ |
| $\rho^2\ll\varepsilon\alpha^2R^{-2}$ | $\#\{j:\max_{3\mathcal D_j}|g|\ge\alpha\}\le C\rho^2n^2/\alpha^2$, each charged with $CR^2$ components |
| $(\alpha+\beta\gamma+\delta^{-1/2}(\gamma^2+\tau))(\beta+\delta^{-1/2}(\gamma+\tau))^2\ll\delta\gamma^2$ | exceptional set via Lévy; the Hessian is bounded by $\delta^{-1/2}n^2$ on most of the $\delta n^2$ unstable disks ($\sum_jM_j^2\le C n^6\|f\|^2$), and the perturbation $h$ by $\delta^{-1/2}\tau$ |

Their choice $R\simeq\varepsilon^{-1}$, $\delta\simeq\varepsilon^3$, $\beta\simeq\varepsilon\alpha$, $\rho^2\simeq\varepsilon^3\alpha^2$ leads to $[m^{1/2}+\gamma^2][m+\gamma^2]\ll\varepsilon^{15/2}\gamma^2$, so
$m=\min(\rho^2,\tau^2)\simeq\varepsilon^{15}$. Decomposition of the 15 (my bookkeeping):
- $\delta\simeq\varepsilon^3$: multiplicity ($\delta R^2\ll\varepsilon$ with $R\simeq1/\varepsilon$). **[bottleneck L3]**
- $\alpha\lesssim\delta^2\simeq\varepsilon^6$: in the last constraint the product $\alpha\cdot(\delta^{-1/2}\gamma)^2\ll\delta\gamma^2$ forces $\alpha\ll\delta^2$. This is the
  $\delta^{-1/2}$ Hessian loss. **[removed below, at the cost of $\log(1/\delta)$]**
- $\rho^2\simeq\varepsilon^3\alpha^2$: multiplicity again (bad cells of $g$ are charged with $R^2$ components). Total: $\varepsilon^3(\varepsilon^6)^2=\varepsilon^{15}$.
After removing the Hessian loss: $\alpha\simeq\delta/\log(1/\delta)\simeq\varepsilon^3/\log$, so $\rho^2\simeq\varepsilon^3\alpha^2\simeq\varepsilon^9/\log^2$, and the exceptional set costs
$\tau^2\simeq\delta^3/\log^2\simeq\varepsilon^9/\log^2$. Hence $9+o(1)$.

## 2. Notation and cited tools
$\mathcal H_n$, $\sigma$ ($\sigma(\mathbb S^2)=1$), $\|\cdot\|=\|\cdot\|_{L^2(\sigma)}$, $f=\sum_k\xi_kY_k$ with $\xi_k$ i.i.d. $N(0,\frac1{2n+1})$, as in NS. $d$ = spherical
distance, $D(x,r)$ = open spherical disk, $\bar D(x,r)$ its closure; $\sigma(D(x,r))=\sin^2(r/2)$, so
$$ (r/\pi)^2\le\sigma(D(x,r))\le r^2/4\qquad(0\le r\le\pi). \tag{2.1}$$
$\nabla$ = spherical gradient, $\nabla\nabla$ = covariant Hessian. For $u\in\mathcal H_n$ and $x\in\mathbb S^2$ put (local amplitudes)
$$H_u(x)=\Big(n^2\!\int_{D(x,1/n)}u^2\,d\sigma\Big)^{1/2},\qquad H^{(2)}_u(x)=\Big(n^2\!\int_{D(x,2/n)}u^2\,d\sigma\Big)^{1/2}.$$
A point $x$ is **α-critical** for $u$ if $|u(x)|\le\alpha$ and $|\nabla u(x)|\le\alpha n$.

Cited facts (NS 2009, §2; numbering of the arXiv TeX):
- (MV) [NS Claim 2.2] $|u(x)|^2\lesssim n^2\!\int_{D(x,1/n)}u^2$, $|\nabla u(x)|^2\lesssim n^4\!\int_{D(x,1/n)}u^2$, $|\nabla\nabla u(x)|^2\lesssim n^6\!\int_{D(x,1/n)}u^2$, for
  $u\in\mathcal H_n$, $n\ge1$. Equivalently, with an absolute $C_0\ge1$:
  $$|u(x)|\le C_0H_u(x),\quad|\nabla u(x)|\le C_0nH_u(x),\quad|\nabla\nabla u(x)|\le C_0n^2H_u(x).\tag{2.2}$$
- (Len) [NS Claim 2.3] $\operatorname{length}Z(u)\le C_1n$ for $u\in\mathcal H_n\setminus\{0\}$.
- (FK) [NS Claim 2.4, Faber–Krahn] every component $\Omega$ of $\mathbb S^2\setminus Z(u)$ has $\sigma(\Omega)\ge c_{FK}n^{-2}$.
- (Lévy) [NS Claim 2.9, Sudakov–Tsirelson/Borell] if $F\subset\mathcal H_n$ is measurable and $\mathbb P(F_{+\rho})<\frac34$ then $\mathbb P(F)\le2e^{-c_L\rho^2n}$;
  here $F_{+\rho}=\{u:\operatorname{dist}_{L^2}(u,F)\le\rho\}$.
- (Ind) [NS Claim 2.10] $f(x)$ and $\nabla f(x)$ are independent; $f(x)\sim N(0,1)$; $\nabla f(x)\sim N(0,\frac{n(n+1)}2I_2)$ in an orthonormal frame
  (the variance: $\sum_k|\nabla Y_k|^2=n(n+1)\sum_kY_k^2=n(n+1)(2n+1)$, from $\Delta\sum Y_k^2=0$).
- (GC) [Gaussian concentration, Sudakov–Tsirelson / Borell / Tsirelson–Ibragimov–Sudakov] if $X\sim N(0,s^2I_d)$ and $\Phi:\mathbb R^d\to\mathbb R$ is
  $L$-Lipschitz then $\mathbb P\{\Phi(X)\ge\mathbb E\Phi(X)+t\}\le\exp(-t^2/(2s^2L^2))$. Since $\xi\mapsto f$ is an isometry
  $(\mathbb R^{2n+1},|\cdot|)\to(\mathcal H_n,\|\cdot\|)$ and $s^2=\frac1{2n+1}$: if $\Phi:\mathcal H_n\to\mathbb R$ is 1-Lipschitz for $\|\cdot\|$ then
  $\mathbb P\{\Phi(f)\ge\mathbb E\Phi(f)+t\}\le e^{-(2n+1)t^2/2}$.
- (Reg) [NS §1] a.s. $0$ is a regular value of $f$; $E_{\rm sing}:=\{u:\exists x,\ u(x)=0=|\nabla u(x)|\}$ is a null set. For $u\notin E_{\rm sing}$,
  $Z(u)$ is a finite disjoint union of smooth closed curves.

Elementary consequences of the definitions:
- (A1) If $y\in\bar D(x,1/n)$ then $D(y,1/n)\subset D(x,2/n)$, so $H_u(y)\le H^{(2)}_u(x)$.
- (A2) $|H_u(x)-H_v(x)|\le H_{u-v}(x)$, same for $H^{(2)}$ (Minkowski in $L^2(D)$).
- (A3) $\|H^{(2)}_u\|^2=n^2\sigma(D(\cdot,2/n))\|u\|^2\le\|u\|^2$ (Fubini and (2.1)).
- (A4) If $x_1,\dots,x_m$ are pairwise $\ge4/n$ apart, $\sum_jH^{(2)}_u(x_j)^2\le n^2\|u\|^2$.

**Net.** Fix a maximal $\frac1n$-separated set $\{z_i\}_{i\in I}\subset\mathbb S^2$; the closed disks $D_i=\bar D(z_i,1/n)$ cover $\mathbb S^2$. The disks
$D(z_i,\frac1{2n})$ are disjoint, so by (2.1), for every $x$: $\#\{i:d(x,z_i)<r/n\}\le\sigma(D(x,(r+\frac12)/n))/\sigma(D(\cdot,\frac1{2n}))\le(\pi(r+\frac12))^2$.
Put $M_0=\lfloor(2.5\pi)^2\rfloor=61$ (for $r=2$) and $M_1=\lfloor(9.5\pi)^2\rfloor=890$ (for $r=9$). By (A3)-type Fubini,
$$\sum_{i\in I}H^{(2)}_u(z_i)^2\le M_0n^2\|u\|^2.\tag{2.3}$$

## 3. Local stability (replaces NS Claim 4.4 on disks)
**Lemma 2 (local stability) [proved — audit pending].** Let $F\in C^\infty(\mathbb S^2)$, $G\in C(\mathbb S^2)$, $\mu,\nu>0$. Let $\mathcal S$ be the set of
components $\Gamma$ of $Z(F)$ such that, with $W_\Gamma=\{x:d(x,\Gamma)<\mu/\nu\}$,
  (a) every $x\in W_\Gamma$ satisfies $|F(x)|>\mu$ or $|\nabla F(x)|>\nu$, and (b) $\sup_{W_\Gamma}|G|<\mu$.
Then $Z(F+G)$ has at least $\#\mathcal S$ connected components.

*Proof.* Fix $\Gamma\in\mathcal S$. On $\Gamma\subset W_\Gamma$ we have $F=0$, so (a) gives $|\nabla F|>\nu$ on $\Gamma$; $\Gamma$ is a compact smooth closed
curve. Let $V=W_\Gamma\cap\{|F|<\mu\}$ (open); by (a), $|\nabla F|>\nu$ on $V$, so $X=\nabla F/|\nabla F|^2$ is a smooth vector field on $V$
with $|X|<1/\nu$ and $XF\equiv1$.

*Step 1 (flow box).* For $p\in\Gamma$ let $s\mapsto\varphi_p(s)$ be the maximal integral curve of $X$ in $V$ with $\varphi_p(0)=p$, defined on
$(s_-,s_+)\ni0$. Then $F(\varphi_p(s))=s$, and the length of $\varphi_p([0,s])$ is $<|s|/\nu$. Suppose $s_+<\mu$. The curve has finite length on
$[0,s_+)$, hence $\varphi_p(s)\to q$ as $s\uparrow s_+$, with $F(q)=s_+\in(-\mu,\mu)$ and $d(q,\Gamma)\le s_+/\nu<\mu/\nu$, i.e. $q\in V$; then the
solution extends past $s_+$, contradicting maximality. So $s_+\ge\mu$, and likewise $s_-\le-\mu$. Define $\Psi:\Gamma\times(-\mu,\mu)\to V$,
$\Psi(p,s)=\varphi_p(s)$; it is smooth. It is injective: $\Psi(p,s)=\Psi(p',s')$ forces $s=s'$ (apply $F$) and then $p=p'$ (flow back by
time $s$; uniqueness of integral curves in $V$). Its differential is invertible: $\partial_s\Psi=X\ne0$ is transversal to the level
curve $\{F=s\}$, and $d\Phi_s$ (the flow map, a local diffeomorphism) maps $T_p\Gamma$ onto the tangent line of $\{F=s\}$. Hence $A_\Gamma:=\Psi(\Gamma\times(-\mu,\mu))$
is open, connected, contains $\Gamma$, $A_\Gamma\subset W_\Gamma\cap\{|F|<\mu\}$, and $A_\Gamma\cap Z(F)=\Psi(\Gamma\times\{0\})=\Gamma$.

*Step 2 ($A_\Gamma$ is a component of $\{|F|<\mu\}$).* Let $\Psi(p_k,s_k)\to x$ with $|F(x)|<\mu$. Then $s_k=F(\Psi(p_k,s_k))\to F(x)=:s\in(-\mu,\mu)$ and,
along a subsequence, $p_k\to p\in\Gamma$; by continuity $x=\Psi(p,s)\in A_\Gamma$. So $A_\Gamma$ is relatively closed in $\{|F|<\mu\}$; being
open and connected, it is a connected component of $\{|F|<\mu\}$. Consequently, for $\Gamma\ne\Gamma'$ in $\mathcal S$, $A_\Gamma\cap A_{\Gamma'}=\varnothing$
(two components that meet coincide, and then $\Gamma=A_\Gamma\cap Z(F)=\Gamma'$).

*Step 3 (a zero component of $F+G$ inside $A_\Gamma$).* Let $\mu'=\sup_{W_\Gamma}|G|<\mu$. For $p\in\Gamma$, $s\mapsto(F+G)(\Psi(p,s))=s+G(\Psi(p,s))$ is
$>0$ on $(\mu',\mu)$ and $<0$ on $(-\mu,-\mu')$; hence $Z(F+G)\cap A_\Gamma\neq\varnothing$ and $Z(F+G)\cap A_\Gamma\subset K_\Gamma:=\Psi(\Gamma\times[-\mu',\mu'])$, a compact
subset of $A_\Gamma$. Let $C$ be a connected component of $Z(F+G)$ meeting $A_\Gamma$. Then $C\cap A_\Gamma=C\cap K_\Gamma$ is both open in $C$ ($A_\Gamma$ open)
and closed in $C$ ($K_\Gamma$ compact), and non-empty; so $C\subset A_\Gamma$.

Choosing for every $\Gamma\in\mathcal S$ one component $C_\Gamma\subset A_\Gamma$ of $Z(F+G)$, disjointness of the $A_\Gamma$ makes $\Gamma\mapsto C_\Gamma$ injective. $\square$

*Remarks.* (i) No smallness of $\operatorname{diam}\Gamma$ and no disk structure are needed (contrast with NS Claim 4.4, which needs
$\operatorname{dist}(\Gamma,\partial\mathfrak D)>\mu/\nu$ inside a fixed disk and therefore discards large components and requires $\alpha/\beta<R$).
(ii) We use it with $F=f$, $G=g$, $\mu=\alpha$, $\nu=\alpha n$, so $W_\Gamma$ is the $1/n$-neighbourhood of $\Gamma$.

<!-- CONTINUE -->
