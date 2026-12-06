# Constructor A — nodal-concentration (P040-Q1 = P067-Q15): reducing the power 15

Author role: constructor A (first pass, 2026-12-06). Mechanism: re-derive the Nazarov–Sodin (NS) proof while tracking every
power of ε, and remove all three losses. (i) Stability on disks of radius $R/n$ is replaced by a *local* stability lemma around each
nodal component. (ii) The $\delta^{-1/2}$ Hessian loss in the exceptional-set estimate is replaced by Lipschitz–Gaussian concentration
of a local-amplitude functional, at the cost of a logarithm. (iii) The multiplicity loss (one bad cell is charged with all
components near it) is removed by a local Bezout bound (Jensen's formula for the analytic continuation along small circles) plus a
small-ball estimate fed to Lévy's inequality. The result is the exponent $3+\gamma$ for every $\gamma>0$, which is the limit of
this one-sided architecture.

Tags: **[proved — audit pending]** = complete proof written below, not yet audited; [conditional on X]; [numerical]; [heuristic];
[open].

## 0. Results of this pass (summary)
- **Theorem C (main) [proved — audit pending]** (§7). For every $m\ge3$ there are $c_m>0$, $C'_m$ such that for all $n\ge1$, $\varepsilon\in(0,1)$,
  $$\mathbb P\Big\{\Big|\frac{N(f)}{n^2}-a_n\Big|>\varepsilon\Big\}\le C'_m\exp\Big(-c_m\frac{\varepsilon^{3+6/m}}{\log^5(e/\varepsilon)}\,n\Big).$$
  Hence NS Theorem 1.1 holds with $c(\varepsilon)=c_\gamma\varepsilon^{3+\gamma}$ for every $\gamma>0$: **the power 15 is reduced to $3+\gamma$.**
  New ingredients: Lemma 7 (local Bezout bound $K_0(z)\le C+C\log(\sup_{\bar D(z,36/n)}|u|/\sup_{\rm annulus}|u|)$), Lemma 8 (small ball on the
  annulus, via Mehler–Heine and strict positive definiteness of $J_0(|x-y|)$), Lemmas 9–10 (Lévy and Gaussian concentration),
  Proposition 11 (multiplicity lemma: outside probability $3e^{-c_m\theta^{3+6/m}n}$, every set of $\theta n^2$ cells meets
  $\le C_m\theta\log(e/\theta)n^2$ components).
- **Corollary 13 [proved — audit pending, given Theorem C].** $\operatorname{Var}N(f_n)\le C_\gamma n^{10/3+\gamma}$, which improves the project's $n^{7/2}$.
- **Theorem A [proved — audit pending]** (§6, a self-contained intermediate step that uses only Lemmas 2–6). There are absolute constants $c_0>0$ and $C_\ast$ such that for every $n\ge1$ and every
  $\varepsilon\in(0,1)$,
  $$\mathbb P\Big\{\Big|\frac{N(f)}{n^2}-a_n\Big|>\varepsilon\Big\}\le C_\ast\exp\Big(-c_0\,\frac{\varepsilon^{9}}{\log^{2}(e/\varepsilon)}\,n\Big),$$
  $a_n$ a median of $N(f)/n^2$. Consequently NS Theorem 1.1 holds with $c(\varepsilon)=c_0'\varepsilon^9/\log^2(e/\varepsilon)$: the power $15$
  is reduced to $9+o(1)$. (Around the median the bound is uniform in $n$ with an absolute prefactor; $C(\varepsilon)$ is needed only to
  pass from $a_n$ to $a=\lim a_n$.)
- Ingredients, each **[proved — audit pending]**: Lemma 2 (local stability), Lemma 3 (counting: $\theta n^2$ bad cells destroy
  $\le C\theta^{1/3}n^2$ components), Lemma 4 (bad cells of a perturbation), Proposition 5 (exceptional set with exponent
  $\delta^3/\log^2(e/\delta)$), Lemma 6 (main stability lemma).
- [heuristic] The one-sided route used here and by NS cannot go below power $3$ (§8). Remaining gap to the conjectured truth
  ($c(\varepsilon)\simeq\varepsilon^{1/2}$?) is untouched.
- [numerical] (§9) Typical local multiplicity is bounded: in $1.6\cdot10^6$ sampled disks $D(z,2/n)$ ($n\le120$), no disk met more than 3
  components; the worst $\theta n^2$ cells meet $\approx2.5$–$3\,\theta n^2$ components.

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
$\tau^2\simeq\delta^3/\log^2\simeq\varepsilon^9/\log^2$. Hence $9+o(1)$ (Theorem A). After also removing the multiplicity loss (§7), the bad fraction
may be $\theta\simeq\varepsilon/\log$, so $\rho^2\simeq\theta\alpha^2\simeq\varepsilon^3/\log^5$, $\tau^2\simeq\varepsilon^3/\log^5$, and the multiplicity event costs
$\theta^{3+6/m}$. Hence $3+6/m+o(1)$ (Theorem C).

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

## 4. Counting destroyed components; bad cells of the perturbation
**Lemma 3 (counting) [proved — audit pending].** There is an absolute $C_7$ such that for every $n\ge1$, every $u\in\mathcal H_n\setminus(E_{\rm sing}\cup\{0\})$
and every finite $P\subset\mathbb S^2$ with $m\ge1$ points,
$$\#\{\Gamma\text{ component of }Z(u):\ d(\Gamma,P)<2/n\}\le C_7\,m^{1/3}n^{4/3}.$$
In particular, $\theta n^2$ points destroy at most $C_7\theta^{1/3}n^2$ components.

*Proof.* (i) *Components inside a disk.* Let $D=D(z,r)$ with $r\le\pi/2$. Then $\#\{\Gamma:\Gamma\subset D\}\le\#\{\Omega\text{ nodal domain}:\Omega\subset D\}\le\sigma(D)n^2/c_{FK}$.
Indeed, let $\Gamma\subset D$ be a component (a smooth Jordan curve). $\mathbb S^2\setminus\bar D$ is a non-empty connected set disjoint from $\Gamma$; let
$\operatorname{ins}(\Gamma)$ be the component of $\mathbb S^2\setminus\Gamma$ not containing it, so $\operatorname{ins}(\Gamma)\subset D$. As $\nabla u\ne0$ on $\Gamma$, a one-sided collar of $\Gamma$ in
$\operatorname{ins}(\Gamma)$ lies in a single nodal domain $\Omega(\Gamma)$; $\Omega(\Gamma)$ is connected, disjoint from $\Gamma$ and meets $\operatorname{ins}(\Gamma)$, hence $\Omega(\Gamma)\subset\operatorname{ins}(\Gamma)\subset D$,
and $\Gamma\subset\overline{\Omega(\Gamma)}$. If $\Omega(\Gamma_1)=\Omega(\Gamma_2)=\Omega$ with $\Gamma_1\ne\Gamma_2$, then $\Gamma_2\subset\bar\Omega\subset\overline{\operatorname{ins}(\Gamma_1)}$ and $\Gamma_2\cap\Gamma_1=\varnothing$, so
$\Gamma_2\subset\operatorname{ins}(\Gamma_1)$. The set $\Gamma_1\cup\operatorname{ext}(\Gamma_1)$, $\operatorname{ext}(\Gamma_1)=\mathbb S^2\setminus\overline{\operatorname{ins}(\Gamma_1)}$, is the closure of the open disk $\operatorname{ext}(\Gamma_1)$ (Schoenflies),
hence connected; it is disjoint from $\Gamma_2$ and contains $\mathbb S^2\setminus\bar D$, so it lies in $\mathbb S^2\setminus\overline{\operatorname{ins}(\Gamma_2)}$. Thus $\Gamma_1\cap\overline{\operatorname{ins}(\Gamma_2)}=\varnothing$,
contradicting $\Gamma_1\subset\bar\Omega\subset\overline{\operatorname{ins}(\Gamma_2)}$. So $\Gamma\mapsto\Omega(\Gamma)$ is injective into the disjoint nodal domains contained in $D$, each of
$\sigma$-area $\ge c_{FK}n^{-2}$ by (FK).

(ii) *Large components.* A closed curve of diameter $d$ has length $\ge2d$. By (Len), $\#\{\Gamma:\operatorname{diam}\Gamma\ge L/n\}\le C_1n^2/(2L)$.

(iii) *Small components near $P$.* If $\operatorname{diam}\Gamma<L/n$ and $d(\Gamma,z)<2/n$ then $\Gamma\subset D(z,(L+2)/n)$. If $(L+2)/n\le\pi/2$, (i) and (2.1) give at
most $(L+2)^2/(4c_{FK})$ such $\Gamma$ per $z\in P$.

(iv) If $m\ge n^2$: the count is $\le N(u)\le n^2/c_{FK}\le c_{FK}^{-1}m^{1/3}n^{4/3}$ by (FK). If $m<n^2$, put $L=(n^2/m)^{1/3}\in(1,n^{2/3}]$. For $n\ge3$,
$(L+2)/n\le(n^{2/3}+2)/n\le\pi/2$, and (ii)+(iii) give $\le m(L+2)^2/(4c_{FK})+C_1n^2/(2L)\le(\frac9{4c_{FK}}+\frac{C_1}2)m^{1/3}n^{4/3}$ (use $(L+2)^2\le9L^2$,
$mL^2=n^2/L=m^{1/3}n^{4/3}$). For $n\le2$, Courant's bound $N(u)\le(n+1)^2\le9$ suffices. So $C_7=\max(9,c_{FK}^{-1},\frac9{4c_{FK}}+\frac{C_1}2)$. $\square$

**Lemma 4 (bad cells of a perturbation) [proved — audit pending].** For $g\in\mathcal H_n$ and $\alpha>0$:
$\#\{i\in I:\max_{D_i}|g|\ge\alpha\}\le M_0C_0^2\,n^2\|g\|^2/\alpha^2.$

*Proof.* If $|g(y)|\ge\alpha$ with $y\in D_i$, then $\alpha\le C_0H_g(y)\le C_0H^{(2)}_g(z_i)$ by (2.2) and (A1); sum $H^{(2)}_g(z_i)^2\ge\alpha^2/C_0^2$ over such $i$ and use (2.3). $\square$

## 5. The exceptional set (removing the $\delta^{-1/2}$ Hessian loss)
For $\alpha>0$, $\delta\in(0,\frac12]$ let
$$E_{\rm nd}(\alpha,\delta)=\{u\in\mathcal H_n:\ \#\{i\in I:\ D_i\text{ contains an }\alpha\text{-critical point of }u\}\ge\delta n^2\}$$
(a closed set: each condition "$D_i$ contains an α-critical point" is closed by compactness of $D_i$).

Constants (all absolute except through $\delta$): $c_2=1/M_1$; $\delta'=c_2\delta/4$; $K_2=4+4\sqrt{\log(e/\delta')}$; $K=C_0K_2$; $c_3=c_2/(2\pi^2)$;
$$\lambda=\Big(\frac{c_3\delta}{18K}\Big)^{1/2},\quad\gamma=\frac\lambda K,\quad\alpha_\ast(\delta)=\eta=\frac{c_3\delta}{108K^2},\quad\eta_0=\frac\eta{C_0},\quad\tau=\frac{\eta_0\sqrt{c_2\delta}}2=\frac{c_3\sqrt{c_2}\,\delta^{3/2}}{216\,C_0K^2}.$$
Since $\log(e/\delta')\le C\log(e/\delta)$, we have $K^2\le C\log(e/\delta)$, hence $\alpha_\ast(\delta)\ge c\,\delta/\log(e/\delta)$ and $\tau^2\ge c\,\delta^3/\log^2(e/\delta)$.

**Proposition 5 [proved — audit pending].** For all $n\ge1$, $\delta\in(0,\frac12]$ and $0<\alpha\le\alpha_\ast(\delta)$:
$$\mathbb P\big(E_{\rm nd}(\alpha,\delta)\big)\le2e^{-c_L\tau^2n}+e^{-c_2\delta n/(4\pi^2)}\le3\exp\Big(-c_5\frac{\delta^3}{\log^2(e/\delta)}\,n\Big).$$

*Step 1 (local amplitude is rarely large on many cells).* Let $E_A$ be the set of $u$ for which there are $k\ge\delta'n^2$ points
$y_1,\dots,y_k$, pairwise $\ge2/n$ apart, with $H_u(y_j)\ge K_2$. Claim: $\mathbb P(E_A)\le e^{-(2n+1)\delta'K_2^2/(32\pi^2)}\le e^{-c_2\delta n/(4\pi^2)}$.
Let $\Psi(u)=\|(H^{(2)}_u-K_2/2)_+\|_{L^2(\sigma)}$. By $|a_+-b_+|\le|a-b|$, (A2) and (A3), $|\Psi(u)-\Psi(v)|\le\|H^{(2)}_{u-v}\|\le\|u-v\|$. If $u\in E_A$, then for
$x\in D(y_j,1/n)$ we have $D(x,2/n)\supset D(y_j,1/n)$, so $H^{(2)}_u(x)\ge K_2$; the disks $D(y_j,1/n)$ are disjoint, hence by (2.1)
$\Psi(u)^2\ge\delta'n^2\cdot\frac{K_2^2}4\cdot\frac1{\pi^2n^2}$, i.e. $\Psi(u)\ge\sqrt{\delta'}K_2/(2\pi)$. Next, by Fubini and rotation invariance,
$\mathbb E\Psi(f)^2=\mathbb E(H-K_2/2)_+^2$ with $H=H^{(2)}_f(x_0)$. Write $H=\|T\zeta\|$, $\zeta\sim N(0,I_{2n+1})$, $T\zeta=(2n+1)^{-1/2}\sum_k\zeta_kY_k|_{D(x_0,2/n)}$ in
$L^2(D(x_0,2/n),n^2\sigma)$; then $\|T\|_{op}\le\|T\|_{HS}=(\mathbb EH^2)^{1/2}=(n^2\sigma(D(x_0,2/n)))^{1/2}\le1$, so $H$ is a 1-Lipschitz function of $\zeta$ with
$\mathbb EH\le1$, and (GC) gives $\mathbb P(H\ge1+t)\le e^{-t^2/2}$. For $s\ge1$, using $(s-1+u)^2\ge(s-1)^2+u^2$,
$\mathbb E(H-s)_+^2=\int_0^\infty2u\,\mathbb P(H>s+u)\,du\le2e^{-(s-1)^2/2}$. With $s=K_2/2$ and $(K_2/2-1)^2/4=(1+2\sqrt{\log(e/\delta')})^2/4\ge\frac14+\log(e/\delta')$:
$\mathbb E\Psi\le\sqrt2e^{-(K_2/2-1)^2/4}\le\sqrt2e^{-5/4}\delta'\le0.41\,\delta'\le\sqrt{\delta'}/\pi\le\sqrt{\delta'}K_2/(4\pi)$ (as $\delta'\le\frac18$). Therefore on $E_A$,
$\Psi(f)\ge\mathbb E\Psi(f)+\sqrt{\delta'}K_2/(4\pi)$, and (GC) for the 1-Lipschitz $\Psi$ gives the claim ($K_2^2\ge16$).

*Step 2 (separated α-critical points).* Let $u\in F:=E_{\rm nd}(\alpha,\delta)\setminus E_A$. Greedily select bad cells whose centres are pairwise $\ge9/n$
apart (each selection discards $\le M_1$ cells): we get $m\ge c_2\delta n^2$ α-critical points $x_1,\dots,x_m$, pairwise $\ge7/n$ apart.
Let $J_1=\{j:\max_{\bar D(x_j,1/n)}H_u\ge K_2\}$. The maximisers $y_j$ ($j\in J_1$) are pairwise $\ge5/n$ apart, so $u\notin E_A$ forces $|J_1|<\delta'n^2=c_2\delta n^2/4$.
For $j\notin J_1$, (2.2) gives $|\nabla\nabla u|\le C_0K_2n^2=Kn^2$ on $\bar D(x_j,1/n)$.

*Step 3 (perturbation).* Let $h\in\mathcal H_n$, $\|h\|\le\tau$, and $J_2=\{j:H^{(2)}_h(x_j)\ge\eta_0\}$. By (A4), $|J_2|\le n^2\tau^2/\eta_0^2=c_2\delta n^2/4$. For
$j\notin J_2$ and $y\in\bar D(x_j,1/n)$, (2.2) and (A1) give $|h(y)|<C_0\eta_0=\eta$ and $|\nabla h(y)|<\eta n$. Let $J_3=\{1,\dots,m\}\setminus(J_1\cup J_2)$; $|J_3|\ge c_2\delta n^2/2$.

*Step 4 (Taylor).* For $j\in J_3$ and $y\in\bar D(x_j,\gamma/n)$ ($\gamma\le1$), along the unit-speed minimising geodesic $c$ from $x_j$ to $y$ (inside
$\bar D(x_j,1/n)$): $\frac{d^2}{dt^2}u(c(t))=\nabla\nabla u(c',c')$ and $|\frac d{dt}(P_t^{-1}\nabla u(c(t)))|\le|\nabla\nabla u|$ ($P_t$ = parallel transport). Hence
$|u(y)|\le\alpha+\alpha\gamma+K\gamma^2/2$ and $|\nabla u(y)|\le(\alpha+K\gamma)n$, and so
$$|(u+h)(y)|\le A:=\alpha(1+\gamma)+\tfrac K2\gamma^2+\eta,\qquad|\nabla(u+h)(y)|\le Bn,\quad B:=\alpha+K\gamma+\eta.$$
The disks $D(x_j,\gamma/n)$, $j\in J_3$, are disjoint, so by (2.1) $\sigma\{|u+h|\le A,\ |\nabla(u+h)|\le Bn\}\ge\frac{c_2\delta n^2}2\cdot\frac{\gamma^2}{\pi^2n^2}=c_3\delta\gamma^2$.

*Step 5 (Lévy).* Let $U=\{v\in\mathcal H_n:\sigma\{|v|\le A,|\nabla v|\le Bn\}\ge c_3\delta\gamma^2\}$. Steps 2–4 show $F_{+\tau}\subset U$. By Markov, Fubini, rotation
invariance and (Ind): $\mathbb P(U)\le\frac{\mathbb P(|f(x_0)|\le A)\,\mathbb P(|\nabla f(x_0)|\le Bn)}{c_3\delta\gamma^2}\le\frac{A\cdot B^2}{c_3\delta\gamma^2}$, using $\mathbb P(|N(0,1)|\le A)\le A$ and
$\mathbb P(|\nabla f(x_0)|\le Bn)=1-e^{-B^2n^2/(n(n+1))}\le B^2$. With the constants above: $\alpha+\eta\le2\alpha_\ast\le\lambda$ (since $c_3\delta\le1\le K$), so
$B\le2\lambda$; $\gamma\le1$; $A\le3\alpha_\ast+\lambda^2/(2K)=\frac{c_3\delta}{36K^2}+\frac{c_3\delta}{36K^2}=\frac{c_3\delta}{18K^2}$. Hence $AB^2\le\frac{c_3\delta}{18K^2}\cdot4\lambda^2=\frac29c_3\delta\gamma^2$ and
$\mathbb P(F_{+\tau})\le\mathbb P(U)\le\frac29<\frac34$. By (Lévy), $\mathbb P(F)\le2e^{-c_L\tau^2n}$, and $\mathbb P(E_{\rm nd})\le\mathbb P(F)+\mathbb P(E_A)$. $\square$

*What changed w.r.t. NS.* NS bound $|\nabla\nabla f|$ on most of the $\delta n^2$ disks by $\delta^{-1/2}n^2$ (deterministic $L^2$ counting), which
forces $\alpha\ll\delta^2$. Step 1 replaces this by $K\simeq\sqrt{\log(1/\delta)}$, paying only the cheap event $E_A$ (exponent $\simeq\delta$, far
larger than $\delta^3$). The remaining loss, $\eta=C\tau/\sqrt\delta$ for an adversarial $h$, is what makes the exponent $\delta^3$; it is
intrinsic to the Lévy step (NOTE §5).

## 6. Main stability lemma and Theorem A
Fix $\varepsilon\in(0,1)$ and set
$$\theta=(\varepsilon/C_7)^3,\qquad\delta=\theta/2,\qquad\alpha=\alpha_\ast(\delta),\qquad\rho=\alpha\Big(\frac{\theta}{2M_0C_0^2}\Big)^{1/2},\qquad E=E_{\rm nd}(\alpha,\delta)\cup E_{\rm sing}.$$
**Lemma 6 [proved — audit pending].** If $f\in\mathcal H_n\setminus E$ and $g\in\mathcal H_n$ with $\|g\|\le\rho$, then $N(f+g)\ge N(f)-\varepsilon n^2$.

*Proof.* Let $B_f=\{i:D_i\text{ contains an }\alpha\text{-critical point of }f\}$, $B_g=\{i:\max_{D_i}|g|\ge\alpha\}$, $B=B_f\cup B_g$. Since $f\notin E_{\rm nd}$,
$|B_f|<\delta n^2=\theta n^2/2$; by Lemma 4, $|B_g|\le M_0C_0^2n^2\rho^2/\alpha^2=\theta n^2/2$. Let $\Gamma$ be a component of $Z(f)$ with $d(\Gamma,z_i)\ge2/n$ for all
$i\in B$. If $d(x,\Gamma)<1/n$, pick $i$ with $x\in D_i$; then $d(z_i,\Gamma)<2/n$, so $i\notin B$; hence $|f(x)|>\alpha$ or $|\nabla f(x)|>\alpha n$, and
$|g(x)|\le\max_{D_i}|g|<\alpha$. The neighbourhood $W_\Gamma=\{d(\cdot,\Gamma)<1/n\}$ is covered by finitely many such $D_i$, so $\sup_{W_\Gamma}|g|<\alpha$. Lemma 2 with
$F=f$, $G=g$, $\mu=\alpha$, $\nu=\alpha n$ ($\mu/\nu=1/n$) shows that these components yield distinct components of $Z(f+g)$. All other components
satisfy $d(\Gamma,\{z_i\}_{i\in B})<2/n$; by Lemma 3 (with $m=|B|<\theta n^2$; nothing to prove if $B=\varnothing$) there are at most
$C_7\theta^{1/3}n^2=\varepsilon n^2$ of them. $\square$

**Theorem A [proved — audit pending].** There are absolute constants $c_0>0$, $C_\ast$ such that for all $n\ge1$ and $\varepsilon\in(0,1)$,
$$\mathbb P\Big\{\Big|\frac{N(f)}{n^2}-a_n\Big|>\varepsilon\Big\}\le C_\ast\exp\Big(-c_0\frac{\varepsilon^9}{\log^2(e/\varepsilon)}n\Big).$$
Consequently, NS Theorem 1.1 holds with $c(\varepsilon)=c_0'\varepsilon^9/\log^2(e/\varepsilon)$.

*Proof.* (NS §4.1, with Lemma 6 in place of NS Lemma 4.1.) Let $F_+=\{N>(a_n+\varepsilon)n^2\}$, $F_-=\{N<(a_n-\varepsilon)n^2\}$.
If $\operatorname{dist}(u,F_+\setminus E)\le\rho/2$, there is $f\in F_+\setminus E$ with $\|u-f\|\le\rho$, and Lemma 6 gives $N(u)\ge N(f)-\varepsilon n^2>a_nn^2$; so
$\mathbb P((F_+\setminus E)_{+\rho/2})\le\mathbb P(N>a_nn^2)\le\frac12$ and, by (Lévy), $\mathbb P(F_+\setminus E)\le2e^{-c_L\rho^2n/4}$. If $\operatorname{dist}(u,F_-)\le\rho/2$, there is $f\in F_-$
with $\|u-f\|\le\rho$; if moreover $u\notin E$, Lemma 6 applied to $u$ and $f-u$ gives $N(f)\ge N(u)-\varepsilon n^2$, i.e. $N(u)<a_nn^2$. So
$\mathbb P((F_-)_{+\rho/2})\le\frac12+\mathbb P(E)$. If $\mathbb P(E)<\frac14$ we get $\mathbb P(F_-)\le2e^{-c_L\rho^2n/4}$, and $\mathbb P(F_+)+\mathbb P(F_-)\le4e^{-c_L\rho^2n/4}+\mathbb P(E)$; if
$\mathbb P(E)\ge\frac14$ then trivially $\mathbb P(F_+)+\mathbb P(F_-)\le1\le4\mathbb P(E)$. In all cases
$$\mathbb P\{|N/n^2-a_n|>\varepsilon\}\le4e^{-c_L\rho^2n/4}+4\,\mathbb P(E_{\rm nd}(\alpha,\delta)).$$
Now $\delta=\varepsilon^3/(2C_7^3)$, so $\log(e/\delta)\le C\log(e/\varepsilon)$; by §5, $\alpha=\alpha_\ast(\delta)\ge c\varepsilon^3/\log(e/\varepsilon)$, hence $\rho^2\ge c\varepsilon^9/\log^2(e/\varepsilon)$; and
by Proposition 5, $\mathbb P(E_{\rm nd})\le3\exp(-c\varepsilon^9n/\log^2(e/\varepsilon))$. This proves the display with $C_\ast=16$.
For Theorem 1.1: NS §5 prove $a_n\to a$ (their argument is independent of §4's parameters). For $n\ge n_0(\varepsilon)$, $|a_n-a|\le\varepsilon/2$ and
$\mathbb P\{|N/n^2-a|>\varepsilon\}\le\mathbb P\{|N/n^2-a_n|>\varepsilon/2\}$; for $n<n_0(\varepsilon)$ enlarge $C(\varepsilon)$. $\square$

*Parameter table (orders, constants and logs suppressed except where they matter).*

| quantity | NS 2009 | here |
|---|---|---|
| stability neighbourhood | disks $3\mathcal D_j$, radius $3R/n$, $R\simeq\varepsilon^{-1}$ | $1/n$-neighbourhood of each component (Lemma 2) |
| bad fraction allowed | $\delta\simeq\varepsilon^3$ | $\theta\simeq\varepsilon^3$ (Lemma 3) |
| near-critical level α | $\simeq\varepsilon^6$ ($\alpha\ll\delta^2$) | $\simeq\varepsilon^3/\log(e/\varepsilon)$ |
| perturbation radius $\rho^2$ | $\simeq\varepsilon^3\alpha^2\simeq\varepsilon^{15}$ | $\simeq\varepsilon^3\alpha^2\simeq\varepsilon^9/\log^2$ |
| exceptional exponent $\tau^2$ | $\simeq\varepsilon^{15}$ | $\simeq\delta^3/\log^2\simeq\varepsilon^9/\log^2$ |
| $c(\varepsilon)$ | $\varepsilon^{15}$ | $\varepsilon^9/\log^2(e/\varepsilon)$ |

*Side remark (variance).* Theorem A alone gives $\operatorname{Var}N(f_n)\lesssim n^{4-2/9}(\log n)^{2/3}$, which does **not** improve the project's
$n^{7/2}$; Theorem C below does (Corollary 13).

## 7. Removing the multiplicity loss: logarithmic local multiplicity
In Theorem A the bad fraction must be $\theta\simeq\varepsilon^3$ only because Lemma 3 allows $\simeq\theta^{1/3}n^2$ components near $\theta n^2$ cells.
Here we prove that, outside an event of probability $e^{-c\theta^{3+o(1)}n}$, *every* set of $\theta n^2$ cells meets only $O(\theta\log(e/\theta)n^2)$
components. Notation: $H^{(r)}_u(x)=(n^2\int_{D(x,r/n)}u^2d\sigma)^{1/2}$; for $z\in\mathbb S^2$,
$$K_0(u;z)=\#\{\Gamma\text{ component of }Z(u):d(\Gamma,z)<2/n\},\qquad s_A(u;z)=\max\{|u(x)|:2/n\le d(x,z)\le3/n\}.$$
The net has $\#I\le4\pi^2n^2$ points (disjoint disks $D(z_i,\frac1{2n})$ of area $\ge(2\pi n)^{-2}$), and, as in §2, every $x$ lies in at most
$M_4:=\lfloor(4.5\pi)^2\rfloor=199$ disks $D(z_i,4/n)$ and in at most $22$ disks $D(z_i,1/n)$.

**Lemma J (zeros on a circle) [proved — standard].** Let $s=\frac1{100}$, $\mathcal A=\{e^{-2s}<|w|<e^{2s}\}$. There is an absolute $C_J$ such that if $G$
is holomorphic on $\mathcal A$, $|G|\le M$ on $\mathcal A$ and $m:=\max_{|w|=1}|G|>0$, then $G$ has at most $C_J\log(M/m)$ zeros on $\{|w|=1\}$.

*Proof.* Let $R=1-e^{-2s}$; for $|w_j|=1$, $D(w_j,R)\subset\mathcal A$ (moduli in $(e^{-2s},2-e^{-2s})$ and $2-e^{-2s}<e^{2s}$). Let $\mu_j=\max_{\bar D(w_j,R/4)}|G|$,
attained at $w^\ast$. Since $D(w^\ast,3R/4)\subset D(w_j,R)$, Jensen's formula gives $\#\{\text{zeros in }D(w^\ast,3R/8)\}\le\log(M/\mu_j)/\log2$, and
$D(w_j,R/8)\subset D(w^\ast,3R/8)$. Lower bound for $\mu_j$: let $|w_0|=1$, $|G(w_0)|=m$. If $w_0\in\bar D(w_j,R/4)$ then $\mu_j\ge m$. Otherwise apply the
two-constants theorem to the subharmonic $\log|G|$ on $\Omega_j=\mathcal A\setminus\bar D(w_j,R/4)$ ($\le\log M$ near $\partial\mathcal A$, $\le\log\mu_j$ on
$\partial D(w_j,R/4)$): $\log m\le\omega\log\mu_j+(1-\omega)\log M$, where $\omega=\omega(w_0,\partial D(w_j,R/4),\Omega_j)$. By rotation invariance and
compactness of $\{|w|=1\}\setminus D(w_j,R/4)$ (on which the harmonic measure is continuous and positive), $\omega\ge\omega_0(s)>0$. Hence
$\log(M/\mu_j)\le\omega_0^{-1}\log(M/m)$. Cover the unit circle by $k=\lceil16\pi/R\rceil+1$ disks $D(w_j,R/8)$, $w_j=e^{2\pi ij/k}$: the number of zeros
is $\le k\log(M/m)/(\omega_0\log2)$. $\square$

**Lemma 7 (local Bezout bound) [proved — audit pending].** There are absolute $n_0,C_{10},C_{11}$ such that for $n\ge n_0$, $u\in\mathcal H_n\setminus E_{\rm sing}$,
$z\in\mathbb S^2$ and $r\in[2/n,3/n]$ with $m_r:=\max_{\partial D(z,r)}|u|>0$:
$$K_0(u;z)\le C_{10}+C_{11}\log\Big(\sup_{\bar D(z,36/n)}|u|\,\big/\,m_r\Big).$$
In particular, choosing $r$ with $m_r=s_A(u;z)$: $K_0(u;z)\le C_{10}+C_{11}\log(\sup_{\bar D(z,36/n)}|u|/s_A(u;z))$.

*Proof.* (i) *Components inside the disk.* By Lemma 3(i) and (2.1), at most $\sigma(D(z,r))n^2/c_{FK}\le\frac94c_{FK}^{-1}$ components lie in $D(z,r)$.
(ii) *Components crossing the circle.* Every other component meeting $D(z,2/n)\subset D(z,r)$ is connected and not contained in $D(z,r)$, so it
meets $\partial D(z,r)$; distinct components are disjoint, so their number is at most $Z_r:=\#(Z(u)\cap\partial D(z,r))$.
(iii) *Analytic continuation along the circle.* Let $P$ be the homogeneous harmonic polynomial of degree $n$ on $\mathbb R^3$ with $P|_{\mathbb S^2}=u$. With an
orthonormal frame $(z,e_1,e_2)$ put $\gamma(\varphi)=\cos r\,z+\sin r(\cos\varphi\,e_1+\sin\varphi\,e_2)$, entire and $2\pi$-periodic in $\varphi\in\mathbb C$, and
$G(e^{i\varphi})=P(\gamma(\varphi))$; $G$ is holomorphic on $\mathbb C\setminus\{0\}$, its zeros on $|w|=1$ correspond bijectively to $Z(u)\cap\partial D(z,r)$,
and $\max_{|w|=1}|G|=m_r$. For $\varphi=\varphi_1+i\varphi_2$, $|\varphi_2|<2s$: $\gamma(\varphi)=x+iy$ with
$|y|=\sin r\,|\sinh\varphi_2|<0.061/n$ and $|x-\gamma(\varphi_1)|=\sin r(\cosh\varphi_2-1)<0.001/n$. The Cauchy estimates for harmonic functions
in $\mathbb R^3$ [Evans, *PDE*, §2.2, Thm 7] give $|\partial_e^kP(x)|\le(48k/\rho)^k\sup_{B(x,\rho)}|P|$ for unit $e$ and $k\ge1$. By the exact Taylor expansion
$P(x+iy)=\sum_{k\le n}\frac{i^k}{k!}\partial_y^kP(x)$ and $k^k/k!\le e^k$, $|P(x+iy)|\le\sum_k(48e|y|/\rho)^k\sup_{B(x,\rho)}|P|\le2\sup_{B(x,\rho)}|P|$ for
$\rho=16/n$ (as $48e\cdot0.061<8$). A point of $B(x,16/n)$ is $t\omega$ with $\omega\in\mathbb S^2$, $|t-1|\le17/n$, $d(\omega,\gamma(\varphi_1))\le33/n$
($n\ge n_0$), so $|P(t\omega)|=t^n|u(\omega)|\le e^{17}|u(\omega)|$ and $d(\omega,z)\le36/n$. Thus $\sup_{\mathcal A}|G|\le2e^{17}\sup_{\bar D(z,36/n)}|u|$, and Lemma J
gives $Z_r\le C_J\log(2e^{17}\sup_{\bar D(z,36/n)}|u|/m_r)$. Adding (i) and (ii): $C_{10}=\frac94c_{FK}^{-1}+C_J(17+\log2)$, $C_{11}=C_J$. $\square$

*Remark.* Deterministically $K_0$ can be $\simeq n$ (perturbed sectoral harmonics have $\simeq n$ nodal arcs through a disk of radius $2/n$); Lemma 7
says this forces $|u|$ to be exponentially small on the annulus relative to $D(z,36/n)$, which is rare and robust (Lemmas 8–9).

**Lemma 8 (small ball on the annulus) [proved — audit pending].** For every $m\ge1$ there are $n_m$, $C_m$ such that for $n\ge n_m$, $z\in\mathbb S^2$,
$\eta>0$: $\mathbb P\{s_A(f;z)\le\eta\}\le C_m\eta^m$.

*Proof.* Let $x_j\in\partial D(z,\frac5{2n})$ be the points at angles $2\pi j/m$ ($j=1,\dots,m$) and $\tilde x_j=\frac52e^{2\pi ij/m}\in\mathbb R^2$. With our
normalisation $\mathbb Ef(x)f(y)=P_n(\cos d(x,y))$, and $nd(x_j,x_k)\to|\tilde x_j-\tilde x_k|$ (spherical law of cosines). By Mehler–Heine
($P_n(\cos(t/n))\to J_0(t)$ uniformly on compacts), $\Sigma_n=(\mathbb Ef(x_j)f(x_k))\to\Sigma_\infty=(J_0(|\tilde x_j-\tilde x_k|))$. $\Sigma_\infty$ is positive
definite: $\sum c_j\bar c_kJ_0(|\tilde x_j-\tilde x_k|)=\frac1{2\pi}\int_0^{2\pi}|F(\psi)|^2d\psi$ with $F(\psi)=\sum_jc_je^{i\langle\tilde x_j,\omega(\psi)\rangle}$,
$\omega(\psi)=(\cos\psi,\sin\psi)$; if $F\equiv0$ on $\mathbb R$ then $F\equiv0$ on $\mathbb C$, and along $\psi=\psi_0+it$, $t\to+\infty$,
$|e^{i\langle\tilde x_j,\omega(\psi)\rangle}|=e^{\sinh t\,\langle\tilde x_j,(\sin\psi_0,-\cos\psi_0)\rangle}$; for $\psi_0$ making these projections distinct, the top term dominates,
so its coefficient vanishes, and induction gives $c=0$. Hence $\det\Sigma_n\ge d_m:=\frac12\det\Sigma_\infty$ for $n\ge n_m$, and
$\mathbb P\{s_A\le\eta\}\le\mathbb P\{\max_j|f(x_j)|\le\eta\}\le(2\eta)^m(2\pi)^{-m/2}d_m^{-1/2}$. $\square$

**Lemma 9 (few cells with a small annular maximum) [proved — audit pending].** Let $m\ge1$, $n\ge n_m$, $\theta'\in(0,1]$,
$\eta=\frac12(\theta'/(16\pi^2C_m))^{1/m}$, $\tau^2=\theta'\eta^2/(2M_4C_0^2)$, and
$E_{\rm small}(\theta')=\{u:\#\{i:s_A(u;z_i)\le\eta\}\ge\theta'n^2\}$. Then $\mathbb P(E_{\rm small}(\theta'))\le2e^{-c_L\tau^2n}$.

*Proof.* Let $U=\{v:\#\{i:s_A(v;z_i)\le2\eta\}\ge\theta'n^2/2\}$. By Lemma 8 and Markov, $\mathbb P(U)\le\frac{4\pi^2n^2C_m(2\eta)^m}{\theta'n^2/2}=\frac12$. Let
$u\in E_{\rm small}$, $\|h\|\le\tau$. For $y\in\bar D(z_i,3/n)$, (2.2) gives $|h(y)|\le C_0H_h(y)\le C_0H^{(4)}_h(z_i)$, and
$\sum_iH^{(4)}_h(z_i)^2\le M_4n^2\|h\|^2$; so $\#\{i:\max_{\bar D(z_i,3/n)}|h|\ge\eta\}\le M_4C_0^2n^2\tau^2/\eta^2=\theta'n^2/2$. On the remaining
$\ge\theta'n^2/2$ indices with $s_A(u;z_i)\le\eta$ we get $s_A(u+h;z_i)\le2\eta$. So $(E_{\rm small})_{+\tau}\subset U$, and (Lévy) applies. $\square$

**Lemma 10 (few cells with a large local maximum) [proved — audit pending].** Let $R=38$, $\theta'\in(0,1]$, $K_3(\theta')=R(1+2\sqrt{\log(45/\theta')})$,
$B_{\rm big}(u)=\{i:\sup_{\bar D(z_i,36/n)}|u|\ge C_0K_3(\theta')\}$, $E_{\rm big}(\theta')=\{u:\#B_{\rm big}(u)\ge\theta'n^2\}$. Then
$\mathbb P(E_{\rm big}(\theta'))\le e^{-\theta'n/(100\pi^2)}$.

*Proof* (as Step 1 of Proposition 5). Write $K=K_3(\theta')$. By (2.2), $i\in B_{\rm big}$ implies $H^{(37)}_u(z_i)\ge K$, hence $H^{(R)}_u\ge K$ on $D(z_i,1/n)$.
Let $\Psi(u)=\|(H^{(R)}_u-K/2)_+\|$; it is $\frac R2$-Lipschitz (Fubini: $\|H^{(R)}_v\|\le\frac R2\|v\|$). On $E_{\rm big}$, since each point lies in at most
22 disks $D(z_i,1/n)$, $\Psi^2\ge\frac{K^2}4\cdot\frac{\theta'n^2}{22}\cdot\frac1{\pi^2n^2}$, so $\Psi\ge K\sqrt{\theta'}/(10\pi)$. As in Step 1, $H=H^{(R)}_f(x_0)$ is an
$\frac R2$-Lipschitz function of a standard Gaussian vector with $\mathbb EH\le\frac R2$, so $\mathbb E(H-K/2)_+^2\le\frac{R^2}2e^{-(K-R)^2/(2R^2)}$ and
$\mathbb E\Psi\le\frac R{\sqrt2}e^{-(K-R)^2/(4R^2)}\le\frac R{\sqrt2}\cdot\frac{\sqrt{\theta'}}{45}\le\frac{K\sqrt{\theta'}}{20\pi}$. (GC) for $2\Psi/R$ gives
$\mathbb P(E_{\rm big})\le\exp(-(2n+1)\theta'K^2/(200\pi^2R^2))\le e^{-\theta'n/(100\pi^2)}$. $\square$

**Proposition 11 (multiplicity lemma ML with $\kappa=1$) [proved — audit pending].** Let $m\ge1$, $n\ge\max(n_0,n_m)$, $\theta\in(0,\frac12]$, and
$E_{\rm ML}(\theta)=E_{\rm small}(\theta^3)\cup E_{\rm big}(\theta^3)\cup E_{\rm sing}$. Then $\mathbb P(E_{\rm ML}(\theta))\le3\exp(-c^{\rm ML}_m\theta^{3+6/m}n)$, and for every
$u\notin E_{\rm ML}(\theta)$ and every $S\subset I$ with $|S|\le\theta n^2$,
$$\#\{\Gamma\text{ component of }Z(u):d(\Gamma,z_i)<2/n\text{ for some }i\in S\}\le C^{\rm ML}_m\,\theta\log(e/\theta)\,n^2 .$$

*Proof.* Let $\theta'=\theta^3$ and $\mathrm{Bad}=\{i:s_A(u;z_i)\le\eta\}\cup B_{\rm big}(u)$, so $|\mathrm{Bad}|<2\theta^3n^2$. For $i\in S\setminus\mathrm{Bad}$, Lemma 7 gives
$K_0(u;z_i)\le C_{10}+C_{11}\log(C_0K_3(\theta^3)/\eta)=:k_0$, and $k_0\le C''_m\log(e/\theta)$ since $\eta=\frac12(\theta^3/(16\pi^2C_m))^{1/m}$ and
$K_3(\theta^3)\le C\sqrt{\log(e/\theta)}$. The components within $2/n$ of $\{z_i:i\in S\cap\mathrm{Bad}\}$ number at most
$C_7(2\theta^3n^2)^{1/3}n^{4/3}\le1.26\,C_7\theta n^2$ (Lemma 3). Total $\le(k_0+1.26C_7)\theta n^2$. Probabilities: Lemma 9 with
$\tau^2=\theta^3\eta^2/(2M_4C_0^2)=c'_m\theta^{3+6/m}$, and Lemma 10. $\square$

**Theorem C [proved — audit pending].** For every $m\ge3$ there are $c_m>0$, $C'_m$ such that for all $n\ge1$ and $\varepsilon\in(0,1)$,
$$\mathbb P\Big\{\Big|\frac{N(f)}{n^2}-a_n\Big|>\varepsilon\Big\}\le C'_m\exp\Big(-c_m\frac{\varepsilon^{3+6/m}}{\log^5(e/\varepsilon)}\,n\Big).$$
Consequently, for every $\gamma>0$, NS Theorem 1.1 holds with $c(\varepsilon)=c_\gamma\varepsilon^{3+\gamma}$.

*Proof.* Take $\theta=\varepsilon/(A\log(e/\varepsilon))$ with $A=A(m)\ge2$ so large that $C^{\rm ML}_m\theta\log(e/\theta)\le\varepsilon$ (possible since
$\log(e/\theta)\le(2+\log A)\log(e/\varepsilon)$). Put $\delta=\theta/2$, $\alpha=\alpha_\ast(\delta)$, $\rho=\alpha(\theta/(2M_0C_0^2))^{1/2}$,
$E=E_{\rm nd}(\alpha,\delta)\cup E_{\rm ML}(\theta)$.
*Stability:* if $f\notin E$ and $\|g\|\le\rho$ then $N(f+g)\ge N(f)-\varepsilon n^2$. Indeed, as in Lemma 6, $|B|<\theta n^2$, every component at distance
$\ge2/n$ from $\{z_i\}_{i\in B}$ yields a distinct component of $Z(f+g)$ (Lemma 2), and by Proposition 11 (with $S=B$) at most
$C^{\rm ML}_m\theta\log(e/\theta)n^2\le\varepsilon n^2$ components are within $2/n$ of $\{z_i\}_{i\in B}$.
*Concentration:* exactly as in the proof of Theorem A, $\mathbb P\{|N/n^2-a_n|>\varepsilon\}\le4e^{-c_L\rho^2n/4}+4\mathbb P(E)$. Here
$\rho^2\ge c\theta^3/\log^2(e/\theta)\ge c_m\varepsilon^3/\log^5(e/\varepsilon)$; $\mathbb P(E_{\rm nd})\le3\exp(-c\delta^3n/\log^2(e/\delta))$ (Proposition 5); and
$\mathbb P(E_{\rm ML})\le3\exp(-c^{\rm ML}_m\theta^{3+6/m}n)$ with $\theta^{3+6/m}\ge A^{-5}\varepsilon^{3+6/m}/\log^5(e/\varepsilon)$ for $m\ge3$. This gives the bound for
$n\ge\max(n_0,n_m)$; for smaller $n$ take $C'_m\ge e^{c_m\max(n_0,n_m)}$. Given $\gamma>0$ choose $m>6/\gamma$; pass from $a_n$ to $a$ as in Theorem A. $\square$

**Corollary 13 (variance) [proved — audit pending, given Theorem C].** For every $\gamma>0$, $\operatorname{Var}N(f_n)\le C_\gamma n^{10/3+\gamma}$.

*Proof.* $N\le n^2/c_{FK}$ by (FK). With $p=3+\gamma/2$, Theorem C gives $\mathbb P\{|N-a_nn^2|>\varepsilon n^2\}\le C'\exp(-c\varepsilon^pn)$. Hence
$\operatorname{Var}N\le\mathbb E(N-a_nn^2)^2=n^4\!\int_0^{1/c_{FK}}\!2\varepsilon\,\mathbb P\{|N/n^2-a_n|>\varepsilon\}d\varepsilon\le n^4\varepsilon_0^2+C'n^4e^{-c\varepsilon_0^pn}/c_{FK}^2$. Take
$\varepsilon_0=(5\log n/(cn))^{1/p}$: $\operatorname{Var}N\lesssim n^{4-2/p}(\log n)^{2/p}\le C_\gamma n^{10/3+\gamma}$. $\square$

This improves the project's $n^{7/2}$ (`paper/nodal-variance/`) to $n^{10/3+\gamma}$, which is still far from the conjectured $\asymp n^2$.

*Remarks.* (1) Letting $m=m(\varepsilon)$ grow in Theorem C would need explicit control of $C_m$ and $n_m$ in Lemma 8 (Gram determinants of $J_0$ at
$m$ points of a circle). This is not pursued; plausibly it gives $c(\varepsilon)=\varepsilon^{3+o(1)}$.
(2) Lemma 7 is where analyticity enters. It is a quantitative "local Bezout" bound: nodal multiplicity near $z$ is controlled by a doubling-type
ratio, so the only obstruction to $O(\log)$ multiplicity is $|f|$ being anomalously small on an annulus, which is a perturbation-robust,
small-ball event and can therefore be fed to Lévy's inequality.

## 8. Limits of the method [heuristic unless tagged]
(a) *Exponent 3 is the limit of the one-sided route.* With $\theta n^2$ bad cells allowed and $\ge$ one component per near-critical cell, one
needs $\theta\lesssim\varepsilon$. The exceptional event "$\ge\theta n^2$ cells contain an α-critical point" with $\alpha\simeq\theta$ is a Lévy-type event whose
natural exponent is $\tau^2\simeq\theta\cdot\alpha^2\simeq\varepsilon^3$ (count $\times$ squared level). The perturbation radius is $\rho^2\simeq\theta\alpha^2\simeq\varepsilon^3$ for the same
reason ($g$ must stay below α on all but $\theta n^2$ cells). So both terms are $\simeq\varepsilon^3$; Theorem C is optimal for this architecture up to $\varepsilon^{o(1)}$.
(b) *Why α cannot exceed θ (up to logs).* A cell contains $O(1)$ critical points and their values have bounded density, so a cell contains an
α-critical point with probability $\simeq\alpha$; hence $E_{\rm nd}(\alpha,\delta)$ is typical unless $\alpha\lesssim\delta\simeq\theta$. Beating 3 needs a *two-sided*
argument, e.g. a martingale/Efron–Stein-type decomposition, or an analysis of the components that the perturbation actually *creates*, not only
those it may destroy.
(c) *True order.* The zonal-cap construction (NOTE §5) suggests $c(\varepsilon)\lesssim\varepsilon^{1/2}$; nothing here addresses that gap.

## 9. Numerical evidence [numerical]
Script `code_A/multiplicity.py` (grid $12n\times24n$, 8/4-connectivity for $\{f>0\}/\{f<0\}$, seam and pole identifications; components =
adjacent positive/negative domain pairs; net = $\lfloor4\pi n^2\rceil$ Fibonacci points; $K_0$ with the geodesic radius $2/n$). Outputs
`code_A/ml_n*_s*_seed*.json` (each < 2 kB). The tree identity "#domains − 1 = #components" held exactly in all 33 samples.

| $n$ | samples | $N/n^2$ (mean) | $\mathbb P(K_0\ge2)$ | $\mathbb P(K_0\ge3)$ | $\max K_0$ | $T(10^{-2})/n^2$ greedy / top-$k$ |
|---|---|---|---|---|---|---|
| 40 | 20 | 0.0647 | 0.241 | 0.0040 | 3 | 0.0263 / 0.0300 |
| 80 | 8 | 0.0591 | 0.225 | 0.0034 | 3 | 0.0245 / 0.0300 |
| 120 | 3 | 0.0625 | 0.230 | 0.0037 | 3 | 0.0250 / 0.0300 |

Here $T(\theta)=\max_{|S|=\lceil\theta n^2\rceil}\#\{\Gamma:d(\Gamma,\{z_i\}_{i\in S})<2/n\}$, bracketed by greedy max-coverage (lower) and the sum of the
$\lceil\theta n^2\rceil$ largest $K_0$ (upper). For $\theta\in[10^{-3},10^{-2}]$: $T(\theta)\le3\lceil\theta n^2\rceil$ in every sample (as $\max K_0=3$), and greedy
attains $\approx2.5\lceil\theta n^2\rceil$ at $\theta=10^{-2}$. Compare Lemma 3's worst case $C_7\theta^{1/3}n^2$ ($\approx0.22\,C_7n^2$ at $\theta=10^{-2}$). Not one
of the $1.6\cdot10^6$ disks $D(z,2/n)$ sampled ($n=20,40,80,120$) met 4 or more components. This is consistent with Proposition 11 (typical
multiplicity $O(1)$; larger multiplicity only on exponentially rare events). Grid artefacts are expected only near nearly degenerate saddles;
none showed up in the tree identity.
