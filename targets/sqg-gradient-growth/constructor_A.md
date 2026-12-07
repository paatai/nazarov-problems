STATUS (2026-12-07 19:15 UTC, v0.1): sections 1–3 drafted (vanishing-viscosity transfer, G→∞ on T^2, small-data rigidity);
sections 4–7 (explicit threshold, R^2, rates, numerics) in progress. Nothing audited.

# Constructor A — target sqg-gradient-growth (P039-Q2, problem N165)

Mechanism A: the hyperbolic-saddle / strain picture, made rigorous in the only regimes where the error control closes:
(a) at $t=0^+$ (first-order expansion at the maximum of $|\nabla\theta_0|$), (b) in the large-$M$ limit, where the rescaling
$\theta=M\Theta(x,Mt)$ turns critical SQG into SQG with viscosity $1/M$, so that gradient growth of *inviscid* solutions transfers by a
vanishing-viscosity argument, and (c) for small $M$, where the nonlinear maximum principle shows that nothing grows.
Notation as in `NOTE.md` §2. Tags: **[claimed]** = complete proof written here, audit pending; [conditional on X]; [numerical]; [failed]; [open].

## 0. Summary
- **Theorem 1 [claimed; new as far as we can tell].** On $\mathbb T^2$, $G_{\mathbb T}(M)\to\infty$ as $M\to\infty$. More precisely, for every
  $\Theta_0\in C^\infty(\mathbb T^2)$ whose inviscid SQG solution is smooth on $[0,S]$,
  $\lim_{M\to\infty}G_{\mathbb T}(M)\ \ge\ \|\nabla\Theta(S)\|_\infty/\|\nabla\Theta_0\|_\infty$ (Proposition 2.1), and the data of Drivas–Elgindi–Jeong
  (Invent. Math. 2024, Thm 3.10) make the right side unbounded. The rate is ineffective.
- **Theorem 2 [claimed; probably known in substance].** If $\frac12\mathrm{osc}\,\theta_0\le m_0:=\bigl(\tfrac{c_D}{8\alpha_1\sqrt{\alpha_2}}\bigr)^{2/3}\approx0.0608$
  ($c_D=\frac{3(\ln2)^2}{14}$, $\alpha_1=\sqrt{2/3}$, $\alpha_2=\frac{5\ln2}{\pi}$), then $t\mapsto\|\nabla\theta(t)\|_\infty$ is non-increasing ($\mathbb T^2$ and $\mathbb R^2$).
  Hence $G_{\mathbb T}(M)=G_{\mathbb R}(M)=1$ for $0<M\le m_0$.
- **Theorem 3 [claimed; elementary].** For the explicit datum $\theta_0=\lambda(f(x_1)-f(x_2))$, $f(x)=\sin x+c\cos2x$, the Lipschitz norm
  increases for small $t>0$ as soon as $\|\theta_0\|_\infty>M_1(c)$ (explicit algebraic function, §4). Hence $G_{\mathbb T}(M)>1$ for $M>M_1^*$
  (value in §4). So the threshold $M_c=\inf\{G>1\}$ lies in $[m_0,M_1^*]$.
- **On $\mathbb R^2$** (§5): Proposition 2.1 holds verbatim; $G_{\mathbb R}\to\infty$ is [conditional on] an $\mathbb R^2$ inviscid example with
  $\sup_t\|\nabla\Theta(t)\|_\infty/\|\nabla\Theta_0\|_\infty=\infty$ (or arbitrarily large), e.g. the $W^{1,\infty}$ endpoint of Jeong–Kim, which is only sketched there.
- **Rates** (§6) [open]: the smallest missing lemma is a *quantitative* inviscid Lipschitz-growth lemma with Sobolev control (Lemma Q);
  Lemma Q with growth $K$ at time $S_K$ and $H^{4}$-bound $A_K$ gives $G(M)\ge K/2$ once $M\ge C A_KS_Ke^{C(A_K+1)S_K}$.
- **Numerics** (§7) [numerical]: growth ratio of saddle data as a function of $M$.

## 1. Standard facts used (with hypotheses)
- **(F1) Global smooth solutions.** For $\theta_0\in C^\infty(\mathbb T^2)$ (KNV Theorem) or $\theta_0\in\mathcal S(\mathbb R^2)$ (Choi, Main Thm 2) the critical
  equation has a unique global solution, $C^\infty$ on $\mathbb T^2\times[0,\infty)$ (resp. $\theta\in C([0,T];H^r(\mathbb R^2))\cap C^1([0,T];H^{r-1})$ for all $r,T$).
  By the rescaling of `NOTE.md` §2, the same holds for $\Theta_s+U\cdot\nabla\Theta+\varepsilon\Lambda\Theta=0$, every $\varepsilon>0$.
- **(F2) Maximum principle** (Córdoba–Córdoba, CMP 249 (2004)): $\max\theta(t)$ is non-increasing and $\min\theta(t)$ non-decreasing, for every
  $\varepsilon\ge0$. Hence $\|\theta(t)\|_\infty\le\|\theta_0\|_\infty$ and $\mathrm{osc}\,\theta(t)\le\mathrm{osc}\,\theta_0$.
- **(F3) Real-space formulas** (standard). For $f$ bounded and $C^2$ on $\mathbb R^2$ (in particular smooth periodic),
  $\Lambda f(x)=\frac1{2\pi}\mathrm{p.v.}\!\int_{\mathbb R^2}\frac{f(x)-f(x-y)}{|y|^3}dy$. For $f\in\mathcal S(\mathbb R^2)$, or $f$ smooth periodic with mean $0$,
  $R_jf(x)=-\frac1{2\pi}\lim_{L\to\infty}\mathrm{p.v.}\!\int_{|y|<L}\frac{y_j}{|y|^3}f(x-y)\,dy$ ($R_j=\partial_j\Lambda^{-1}$). (Check on $e^{ik\cdot x}$, then on trigonometric
  polynomials; for general smooth periodic $f$ the inequalities derived from these formulas in §3 pass to the limit along Fejér means, see §3.)
- **(F4) Kato–Ponce** (CPAM 41 (1988); the proof works on $\mathbb T^d$): for $s>0$, $J^s=(1-\Delta)^{s/2}$,
  $\|J^s(fg)-fJ^sg\|_{L^2}\le C_s(\|\nabla f\|_\infty\|J^{s-1}g\|_{L^2}+\|J^sf\|_{L^2}\|g\|_\infty)$ and $\|J^s(fg)\|_{L^2}\le C_s(\|f\|_\infty\|J^sg\|_{L^2}+\|J^sf\|_{L^2}\|g\|_\infty)$.
  Also $\|R_jf\|_{H^s}\le\|f\|_{H^s}$ (multiplier of modulus $\le1$) and $\|f\|_\infty+\|\nabla f\|_\infty\le C_s\|f\|_{H^s}$ for $s>2$ (dimension 2).
- **(F5) Inviscid SQG** ($\varepsilon=0$). For $\Theta_0\in C^\infty(\mathbb T^2)$ there is a maximal time $T^*\in(0,\infty]$ and a unique solution
  $\Theta\in C([0,T^*);H^r)$ for every $r$ (local well-posedness in $H^r$, $r>2$; the lifespan does not depend on $r$ by the criterion below).
  Blow-up criterion (Constantin–Majda–Tabak, Nonlinearity 7 (1994), Beale–Kato–Majda type): if $T^*<\infty$ then $\int_0^{T^*}\|\nabla\Theta\|_\infty\,dt=\infty$.
- **(F6) Danskin-type lemma** (elementary). Let $K$ be compact, $F\in C(K\times[0,T])$ with $\partial_tF\in C(K\times[0,T])$, $N(t)=\max_KF(\cdot,t)$.
  Then $D^+N(t):=\limsup_{h\downarrow0}\frac{N(t+h)-N(t)}h\le\max\{\partial_tF(x,t):F(x,t)=N(t)\}$; and a continuous $N$ with $D^+N\le0$ on $[0,T)$ is non-increasing.
  (Proof: take $h_n\downarrow0$ realising the limsup and $x_n\in\arg\max F(\cdot,t+h_n)$; then $N(t+h_n)-N(t)\le F(x_n,t+h_n)-F(x_n,t)=h_n\partial_tF(x_n,\tau_n)$;
  a subsequence $x_n\to\bar x\in\arg\max F(\cdot,t)$.) We also use the trivial converse direction: $N(t)\ge F(x_0,t)$ for any fixed $x_0$.
- **(F7) Drivas–Elgindi–Jeong** (Invent. Math. (2024), arXiv:2305.09582, Thm 3.10 with $\alpha=\frac12$; checked in the arXiv text). There exists
  $\Theta_0\in C^\infty(\mathbb T^2)$ (odd in $x_2$, $L^2$-close to $\sin x_2$, with two level sets in $[-\pi,\pi]\times[0,\pi]$ of different values enclosing areas
  close to $2\pi^2$; existence of such smooth data is part of their proof) such that the inviscid solution either becomes singular in finite time or
  satisfies $\|\nabla\Theta(t)\|_{L^1}\ge ct$ for some $c>0$ and all large $t$.

## 2. Theorem 1: $G_{\mathbb T}(M)\to\infty$

**Proposition 2.1 (vanishing-viscosity transfer) [claimed].** Let $\Theta_0\in C^\infty(\mathbb T^2)$ be non-constant, let $\Theta$ be its inviscid
solution, smooth on $[0,S]$ ($S<T^*$). Then
$$\lim_{M\to\infty}G_{\mathbb T}(M)\ \ge\ \frac{\|\nabla\Theta(S)\|_\infty}{\|\nabla\Theta_0\|_\infty}.$$
The same holds on $\mathbb R^2$ for $\Theta_0\in\mathcal S(\mathbb R^2)$ with $\Theta\in C([0,S];H^{r}(\mathbb R^2))$ for all $r$.

**Lemma 2.2 (vanishing viscosity in $H^s$) [claimed].** Fix an integer $s\ge3$. Let $\Theta\in C([0,S];H^{s+1})$ solve inviscid SQG,
$A:=1+\max_{[0,S]}\|\Theta\|_{H^{s+1}}$, and let $\Theta^\varepsilon$ be the smooth solution of $\Theta_s+U\cdot\nabla\Theta+\varepsilon\Lambda\Theta=0$ with
$\Theta^\varepsilon(0)=\Theta(0)$. There is $C_s$ (depending only on $s$) such that, if $\varepsilon ASe^{C_sAS}\le\frac12$, then
$$\max_{0\le\sigma\le S}\|\Theta^\varepsilon(\sigma)-\Theta(\sigma)\|_{H^s}\le\varepsilon ASe^{C_sAS}.$$

*Proof.* Let $w=\Theta^\varepsilon-\Theta$, $W=\nabla^\perp\Lambda^{-1}w$, $U^\varepsilon=U+W$. Subtracting the equations,
$$\partial_\sigma w+U^\varepsilon\cdot\nabla w+W\cdot\nabla\Theta+\varepsilon\Lambda w=-\varepsilon\Lambda\Theta .$$
Both solutions are $C^\infty$ in $x$ and $C^1$ in time with values in every $H^r$ on $[0,S]$ (F1, F5), so $y(\sigma)^2:=\|J^sw\|_{L^2}^2$ is $C^1$ and
$$\tfrac12\tfrac{d}{d\sigma}y^2=-\langle J^s(U^\varepsilon\cdot\nabla w),J^sw\rangle-\langle J^s(W\cdot\nabla\Theta),J^sw\rangle-\varepsilon\|\Lambda^{1/2}J^sw\|^2-\varepsilon\langle J^s\Lambda\Theta,J^sw\rangle .$$
(i) Since $\mathrm{div}\,U^\varepsilon=0$, $\langle U^\varepsilon\cdot\nabla J^sw,J^sw\rangle=0$, so the first term equals $-\sum_j\langle J^s(U^\varepsilon_j\partial_jw)-U^\varepsilon_jJ^s\partial_jw,J^sw\rangle$,
bounded by (F4) by $C_s(\|\nabla U^\varepsilon\|_\infty\|w\|_{H^s}+\|U^\varepsilon\|_{H^s}\|\nabla w\|_\infty)y\le C_s(\|\Theta\|_{H^s}+y)y^2$, using
$\|\nabla U^\varepsilon\|_\infty\le C\|U^\varepsilon\|_{H^s}\le C(\|\Theta\|_{H^s}+y)$ and $\|\nabla w\|_\infty\le Cy$.
(ii) $\|J^s(W\cdot\nabla\Theta)\|_{L^2}\le C_s(\|W\|_\infty\|\Theta\|_{H^{s+1}}+\|W\|_{H^s}\|\nabla\Theta\|_\infty)\le C_sA\,y$.
(iii) The dissipative term is $\le0$; the last term is $\le\varepsilon\|\Theta\|_{H^{s+1}}y\le\varepsilon Ay$.
Hence $\frac12\frac{d}{d\sigma}y^2\le C_s(A+y)y^2+\varepsilon Ay$. For $\delta>0$ put $y_\delta=(y^2+\delta^2)^{1/2}$: $\frac{d}{d\sigma}y_\delta\le C_s(A+y)y_\delta+\varepsilon A$.
Let $\sigma^*=\sup\{\sigma\le S:\ y\le1\text{ on }[0,\sigma]\}$ ($>0$ since $y(0)=0$). On $[0,\sigma^*]$, $\frac{d}{d\sigma}y_\delta\le 2C_sAy_\delta+\varepsilon A$ (as $A\ge1\ge y$),
so $y_\delta(\sigma)\le(\delta+\varepsilon A\sigma)e^{2C_sA\sigma}$; let $\delta\to0$: $y(\sigma)\le\varepsilon ASe^{2C_sAS}\le\frac12$ (renaming $2C_s\to C_s$). By continuity $\sigma^*=S$. $\square$

*Proof of Proposition 2.1.* For $c>0$ let $\theta^{(c)}(x,t)=c\,\Theta^{1/c}(x,ct)$; it solves (SQG$_1$) with datum $c\Theta_0$ (rescaling of `NOTE.md` §2), so
$$G_{\mathbb T}(c\|\Theta_0\|_\infty)\ \ge\ \frac{\|\nabla\theta^{(c)}(S/c)\|_\infty}{\|\nabla\theta^{(c)}(0)\|_\infty}=\frac{\|\nabla\Theta^{1/c}(S)\|_\infty}{\|\nabla\Theta_0\|_\infty}
\ \ge\ \frac{\|\nabla\Theta(S)\|_\infty-C_3\|\Theta^{1/c}(S)-\Theta(S)\|_{H^3}}{\|\nabla\Theta_0\|_\infty}.$$
By Lemma 2.2 ($s=3$; $\Theta\in C([0,S];H^4)$ by F5) the last norm is $\le c^{-1}ASe^{C_3AS}\to0$. $G$ is non-decreasing, so
$\lim_{M\to\infty}G(M)=\lim_{c\to\infty}G(c\|\Theta_0\|_\infty)\ge\|\nabla\Theta(S)\|_\infty/\|\nabla\Theta_0\|_\infty$. On $\mathbb R^2$ the same computation works with
$H^s(\mathbb R^2)$ (F4 holds on $\mathbb R^2$; the solutions are in $C([0,S];H^r)$ by F1/F5). $\square$

**Theorem 1 [claimed].** $\lim_{M\to\infty}G_{\mathbb T}(M)=\infty$.

*Proof.* Take $\Theta_0$ from (F7). If its inviscid solution becomes singular at $T^*<\infty$, then $\int_0^{T^*}\|\nabla\Theta\|_\infty=\infty$ (F5), so
$\sup_{t<T^*}\|\nabla\Theta(t)\|_\infty=\infty$. Otherwise $T^*=\infty$ and $\|\nabla\Theta(t)\|_\infty\ge|\mathbb T^2|^{-1}\|\nabla\Theta(t)\|_{L^1}\ge ct/(4\pi^2)\to\infty$.
In both cases, for every $K$ there is $S<T^*$ with $\|\nabla\Theta(S)\|_\infty\ge K\|\nabla\Theta_0\|_\infty$; Proposition 2.1 gives $\lim_MG_{\mathbb T}(M)\ge K$. $\square$

*Remarks.* (1) The proof shows more: $\lim_{M\to\infty}G_{\mathbb T}(M)\ge\mathcal G_{\rm inv}:=\sup\{\|\nabla\Theta(S)\|_\infty/\|\nabla\Theta_0\|_\infty\}$ over all smooth inviscid
solutions, and $\mathcal G_{\rm inv}=\infty$ is exactly what (F7) provides. (2) Nothing is claimed about the rate: the threshold $M_K$ with
$G(M_K)\ge K$ depends on the unknown time $S_K$ and on $\max_{[0,S_K]}\|\Theta\|_{H^4}$ for the Drivas–Elgindi–Jeong solution. (3) The datum is
$\theta_0=M\Theta_0/\|\Theta_0\|_\infty$ with $M$ huge and the growth happens at $t=S/c=O(S\|\Theta_0\|_\infty/M)$: a short time compared with the
dissipative time scale of the large scales, as in the saddle heuristic.

## 3. Theorem 2: no growth for small data

**Theorem 2 [claimed].** Let $\theta$ be the smooth solution of (SQG$_1$) on $\mathbb T^2$ or $\mathbb R^2$ (data as in F1) and $m:=\frac12\mathrm{osc}\,\theta_0$.
At any time $t$ and any point $x_0$ where $|\nabla\theta(\cdot,t)|$ attains its maximum $F>0$,
$$\partial_t\tfrac12|\nabla\theta|^2(x_0,t)\ \le\ F^3\Bigl(2\alpha_1\sqrt{\alpha_2\,m}-\frac{c_D}{4m}\Bigr),\qquad c_D=\tfrac{3(\ln2)^2}{14},\ \alpha_1=\sqrt{2/3},\ \alpha_2=\tfrac{5\ln2}{\pi}.$$
Consequently, if $m\le m_0=(c_D/(8\alpha_1\sqrt{\alpha_2}))^{2/3}=0.0608\ldots$, then $\|\nabla\theta(t)\|_\infty$ is non-increasing; $G(M)=1$ for $M\le m_0$.

*Proof.* Fix $t$; write $g=\nabla\theta(\cdot,t)$, $F=|g(x_0)|$, $e=g(x_0)/F$, $f=\partial_e\theta=e\cdot g$ (so $f(x_0)=F$), and $m(t)=\frac12\mathrm{osc}\,\theta(t)\le m$ (F2);
$c_0=\frac12(\max\theta(t)+\min\theta(t))$, so $|\theta(\cdot,t)-c_0|\le m$.

*Step 0 (evolution at the maximum).* Differentiating (SQG$_1$): $\partial_tg_k+u\cdot\nabla g_k+\sum_j\partial_ku_j\,g_j+\Lambda g_k=0$. Multiply by $g_k$, sum, evaluate at
$x_0$ where $\nabla|g|^2=0$:
$$\partial_t\tfrac12|g|^2(x_0)=-F^2\,e\cdot\partial_eu(x_0)-\sum_kg_k\Lambda g_k(x_0).$$
By (F3), $h\Lambda h-\frac12\Lambda(h^2)=\frac12D[h]$ with $D[h](x)=\frac1{2\pi}\int\frac{(h(x)-h(x-y))^2}{|y|^3}dy$ (expand the square). Summing over $k$:
$\sum_kg_k\Lambda g_k=\frac12\Lambda|g|^2+\frac12D[g]$, $D[g](x)=\frac1{2\pi}\int|g(x)-g(x-y)|^2|y|^{-3}dy$, and $\Lambda|g|^2(x_0)\ge0$ because $x_0$ is a maximum
of $|g|^2$. Also $D[g](x_0)\ge D[f](x_0)$ since $|g(x_0)-g(x_0-y)|\ge|e\cdot(g(x_0)-g(x_0-y))|$. Hence
$$\partial_t\tfrac12|g|^2(x_0)\le F^2|e\cdot\partial_eu(x_0)|-\tfrac12D[g](x_0).\qquad(3.1)$$

*Step 1 (lower bound for the dissipation).* Let $\chi(r)=1$ on $[0,1]$, $2-r$ on $[1,2]$, $0$ on $[2,\infty)$, and $\psi_R(y)=|y|^{-3}(1-\chi(|y|/R))$
(Lipschitz, $0\le\psi_R\le|y|^{-3}$, vanishing for $|y|\le R$). Using $(a-b)^2\ge a^2-2ab$,
$$2\pi D[f](x_0)\ge F^2\!\int\psi_R-2F\!\int f(x_0-y)\psi_R(y)dy .$$
Since $f(x_0-y)=-\partial_{e,y}[\theta(x_0-y)-c_0]$ and $\psi_R=O(|y|^{-3})$, $\nabla\psi_R=O(|y|^{-4})$, an integration by parts (boundary terms on $|y|=L$ are $O(mL^{-2})\to0$)
gives $|\int f(x_0-y)\psi_R|=|\int(\theta(x_0-y)-c_0)\partial_e\psi_R|\le m\|\nabla\psi_R\|_{L^1}$. Exact radial integrals:
$\int\psi_R=2\pi\int_R^\infty(1-\chi(r/R))r^{-2}dr=\frac{2\pi\ln2}R$, and with $\frac{d}{dr}[(\frac rR-1)r^{-3}]=3r^{-4}-2r^{-3}R^{-1}$ (sign change at $r=\frac32R$),
$\|\nabla\psi_R\|_{L^1}=2\pi\bigl(\int_R^{3R/2}-\int_{3R/2}^{2R}\bigr)(3r^{-3}-2r^{-2}R^{-1})dr+2\pi\int_{2R}^\infty3r^{-3}dr=2\pi\bigl(\tfrac16+\tfrac1{24}+\tfrac38\bigr)R^{-2}=\frac{7\pi}{6R^2}$.
So $2\pi D[f](x_0)\ge\frac{2\pi\ln2}RF^2-\frac{7\pi}{3R^2}Fm$; choosing $R=\frac{7m}{3F\ln2}$ (the maximiser),
$$D[g](x_0)\ge D[f](x_0)\ge\frac{3(\ln2)^2}{14}\,\frac{F^3}m=c_D\frac{F^3}{m}.\qquad(3.2)$$

*Step 2 (strain bound).* $\partial_eu=\nabla^\perp\Lambda^{-1}f$, so $e\cdot\partial_eu=-e^\perp\cdot(R_1f,R_2f)$ with $e^\perp=(-e_2,e_1)$, and by (F3)
$$e\cdot\partial_eu(x_0)=\frac1{2\pi}\lim_{L\to\infty}\mathrm{p.v.}\!\int_{|y|<L}\kappa(y)f(x_0-y)dy,\qquad\kappa(y)=\frac{e^\perp\cdot y}{|y|^3}.$$
Split with $\chi(|y|/\rho)$. *Near part:* $\kappa\chi$ is odd, so $f(x_0)$ may be subtracted; by Cauchy–Schwarz with $\int|f(x_0)-f(x_0-y)|^2|y|^{-3}dy=2\pi D[f](x_0)$ and
$\int\kappa^2\chi^2|y|^3dy=\int_0^{2\pi}\sin^2\phi\,d\phi\int_0^\infty\chi(r/\rho)^2dr=\pi\cdot\frac{4\rho}3$:
near part $\le\frac1{2\pi}(2\pi D[f]\cdot\frac{4\pi\rho}3)^{1/2}=\alpha_1(\rho D[f](x_0))^{1/2}$, $\alpha_1=\sqrt{2/3}$.
*Far part:* integrate by parts as in Step 1 (boundary terms $O(mL^{-1})\to0$; $\int\partial_e(\kappa(1-\chi))=0$ lets us insert $c_0$):
$|\cdot|\le\frac m{2\pi}\int|\partial_e(\kappa(1-\chi(|y|/\rho)))|dy$. Now $\partial_e\kappa=-3(e^\perp\cdot\hat y)(e\cdot\hat y)|y|^{-3}$, $|\partial_e\kappa|=\frac32|\sin2\phi||y|^{-3}$,
$\int_0^{2\pi}\frac32|\sin2\phi|d\phi=6$; and $|\kappa||\nabla\chi(|y|/\rho)|\le|\sin\phi|\,|y|^{-2}\rho^{-1}\mathbf 1_{\rho\le|y|\le2\rho}$. So
$\int|\partial_e(\kappa(1-\chi))|\le6\int_\rho^\infty(1-\chi(r/\rho))r^{-2}dr+\frac4\rho\int_\rho^{2\rho}\frac{dr}r=\frac{6\ln2+4\ln2}\rho$; far part $\le\frac{5\ln2}{\pi}\frac m\rho=\alpha_2\frac m\rho$.
Thus $|e\cdot\partial_eu(x_0)|\le\alpha_1(\rho D[f](x_0))^{1/2}+\alpha_2m/\rho$ for every $\rho>0$.

*Step 3.* In (3.1), $F^2\alpha_1(\rho D[f])^{1/2}\le\frac14D[f]+\alpha_1^2F^4\rho\le\frac14D[g]+\alpha_1^2F^4\rho$. Hence
$\partial_t\frac12|g|^2(x_0)\le\alpha_1^2F^4\rho+\alpha_2mF^2/\rho-\frac14D[g](x_0)$; take $\rho=(\alpha_2m)^{1/2}/(\alpha_1F)$ and use (3.2):
$\partial_t\frac12|g|^2(x_0)\le2\alpha_1\sqrt{\alpha_2m}\,F^3-\frac{c_D}{4m}F^3$, the claimed inequality. The bracket is $\le0$ iff $m^{3/2}\le c_D/(8\alpha_1\sqrt{\alpha_2})$.

*Monotonicity.* On $\mathbb T^2$ apply (F6) with $F(x,t)=|\nabla\theta(x,t)|^2$ on the compact $\mathbb T^2$: $D^+N\le0$ wherever $N>0$ (and $N\equiv0$ afterwards if it
vanishes), so $N$ is non-increasing. On $\mathbb R^2$, $\{\nabla\theta(t):t\in[0,T]\}$ is compact in $H^{r}$, $r>1$, hence has uniformly small tails in
$C_0(\mathbb R^2)$; while $N(t)\ge N_*>0$ the maxima lie in a fixed ball, and (F6) applies there. $\square$

*Justification of (F3) at the level used.* All inequalities above are inequalities between the left side, computed from Fourier multipliers,
and integrals of $\theta$ that are continuous under $C^3$ convergence. For a trigonometric polynomial (or a Schwartz function) the real-space
formulas hold by direct computation on exponentials. For general smooth periodic $\theta$, replace $\theta$ by its Fejér means $\theta_N$, keep $x_0$
and $e$ fixed and use $\frac12\mathrm{osc}\,\theta_N\le m$ (Fejér kernel is positive), $\partial_e\theta_N(x_0)\to F$; Steps 1–2 give the two pointwise bounds for $\theta_N$, which
pass to the limit $N\to\infty$ (dominated convergence for $D[\cdot](x_0)$; $C^\infty$ convergence for $e\cdot\partial_eu$). Step 0 is a computation with the
equation and needs no kernel.

*Remark.* The constants are crude (radial piecewise-linear cutoffs); only $m_0>0$ matters. Literature: a statement of this type
("Lipschitz norm non-increasing for small $L^\infty$ data") is very likely folklore after Constantin–Córdoba–Wu (2001) and Constantin–Vicol (2012);
to be checked by the literature role.
