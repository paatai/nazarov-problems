STATUS (2026-12-07 21:22 UTC, v1.0, pass complete): sections 0–8 written (G→∞ on T^2; small-data rigidity; explicit threshold 32/3 on T^2 and R^2;
R^2 conditional; explicit conditional rate via L^2 vanishing viscosity, Type-I bridge, Lemma Q; numerics; claim list). Self-check of §3 constants and of
Theorem 3' done; all §7 runs complete. Nothing audited: every result is [claimed] or weaker.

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
- **Theorem 3 [claimed; elementary].** For $\theta_0=\frac M2(f(x_1)-f(x_2))$, $f(x)=\sin x+\frac14\cos2x$ (so $\|\theta_0\|_\infty=M$),
  $\frac{d^+}{dt}\log\|\nabla\theta(t)\|_\infty|_{t=0}=\frac M8-\frac43$ exactly. Hence $G_{\mathbb T}(M)>1$ for $M>\frac{32}3$; the same on $\mathbb R^2$ (Theorem 3$'$,
  cut-off datum). So the threshold $M_c=\inf\{G>1\}$ lies in $[m_0,\frac{32}3]$; numerically (better separable profiles) $M_c\le4.4$.
- **On $\mathbb R^2$** (§5): Proposition 2.1 holds verbatim; $G_{\mathbb R}\to\infty$ is [conditional on] an $\mathbb R^2$ inviscid example with
  $\sup_t\|\nabla\Theta(t)\|_\infty/\|\nabla\Theta_0\|_\infty=\infty$ (or arbitrarily large), e.g. the $W^{1,\infty}$ endpoint of Jeong–Kim, which is only sketched there.
- **Rates** (§6) [open]. Proposition 6.1 [claimed] makes the transfer explicit with only Lipschitz-level inviscid input: if an inviscid solution grows
  by $2K$ at time $S_K$, then $G_{\mathbb T}(M)\ge K$ for $M\ge\frac{27\kappa_0}4S_KP_Ke^{L_K}H_K^2/(Ka_K)^3$, where $L_K=\int_0^{S_K}\|\nabla\Theta\|_\infty$ is the Lipschitz history and
  $H_K$ the final Hessian (Lemmas 2.3–2.4: an $L^2$ vanishing-viscosity estimate plus a test-function argument). The smallest missing lemma is
  **Lemma Q**: an inviscid growth example with explicit $S_K,L_K,H_K$. Corollary 6.3 [claimed]: a two-sided Type-I blow-up of inviscid SQG would give
  $G_{\mathbb T}(M)\gtrsim M^a$; so $G=M^{o(1)}$ would rule such blow-up out.
- **Mechanism A proper** (§6, Lemma 6.2) [failed as stated]: at an odd-odd hyperbolic point, $\partial_1\theta/u_2$ changes along the separatrix only through
  $\exp(-\int\partial_su_2/u_2)$ (exactly transported for a passive scalar on a frozen saddle), so separatrix compression amplifies the Lipschitz norm only
  by a bounded factor; large ratios need an extra small scale, which leaves the quasilinear regime.
- **Numerics** (§7) [numerical]: the $t=0^+$ formula of Theorem 3 is confirmed to 5 digits; the inequalities of Theorem 2 hold with margin on random data;
  growth ratios $\mathcal R(M)$ for the Theorem 3 datum and for the Constantin–Majda–Tabak saddle datum increase with $M$ ($\mathcal R_{\max}=1.43$, resp. $2.74$,
  at $M=64$); inviscid ratios $\ge3.6$, resp. $\ge31$ by $s=11$ with super-exponential growth; for the saddle datum $\mathcal R_{\max}\approx M/24$ on
  $32\le M\le96$ (fitted exponent $1.01$), as the front-saturation heuristic predicts (table in §7).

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
$G(M_K)\ge K$ depends on the unknown time $S_K$, on $\max_{[0,S_K]}\|\Theta\|_{H^4}$ (Lemma 2.2), or, with Lemmas 2.3–2.4, only on $S_K$, $\int_0^{S_K}\|\nabla\Theta\|_\infty$
and $\|\nabla^2\Theta(S_K)\|_\infty$ (Proposition 6.1), none of which is known for the Drivas–Elgindi–Jeong solution. (3) The datum is
$\theta_0=M\Theta_0/\|\Theta_0\|_\infty$ with $M$ huge and the growth happens at $t=S/c=O(S\|\Theta_0\|_\infty/M)$: a short time compared with the
dissipative time scale of the large scales, as in the saddle heuristic.

**A more elementary and sharper transfer (no commutator estimates).**

**Lemma 2.3 (vanishing viscosity in $L^2$) [claimed].** Let $\Theta$ be a smooth inviscid solution on $[0,S]$ ($\mathbb T^2$, or $\mathbb R^2$ with $\Theta\in C([0,S];H^r)$ for all $r$)
and $\Theta^\varepsilon$ the solution of $\Theta_s+U\cdot\nabla\Theta+\varepsilon\Lambda\Theta=0$ with the same datum. Put $L=\int_0^S\|\nabla\Theta(\sigma)\|_\infty d\sigma$ and
$P=\max_{[0,S]}\|\nabla\Theta\|_{L^2}$ (on $\mathbb T^2$, $P\le2\pi\max_{[0,S]}\|\nabla\Theta\|_\infty$). Then $\|\Theta^\varepsilon(S)-\Theta(S)\|_{L^2}\le\varepsilon\int_0^S\|\nabla\Theta(\sigma)\|_{L^2}e^{\int_\sigma^S\|\nabla\Theta\|_\infty}d\sigma\le\varepsilon SPe^{L}$.

*Proof.* With $w=\Theta^\varepsilon-\Theta$ (mean $0$ on $\mathbb T^2$), $W=\nabla^\perp\Lambda^{-1}w$: $\partial_sw+U^\varepsilon\cdot\nabla w+W\cdot\nabla\Theta+\varepsilon\Lambda w=-\varepsilon\Lambda\Theta$ (as in Lemma 2.2).
Pair with $w$: the transport term vanishes ($\mathrm{div}\,U^\varepsilon=0$), $\langle\Lambda w,w\rangle\ge0$, $|\langle W\cdot\nabla\Theta,w\rangle|\le\|\nabla\Theta\|_\infty\|W\|_{L^2}\|w\|_{L^2}=\|\nabla\Theta\|_\infty\|w\|_{L^2}^2$
($|\hat W(k)|=|\hat w(k)|$), $|\langle\Lambda\Theta,w\rangle|\le\|\nabla\Theta\|_{L^2}\|w\|_{L^2}$. So $\frac{d}{ds}(\|w\|^2+\delta^2)^{1/2}\le\|\nabla\Theta\|_\infty(\|w\|^2+\delta^2)^{1/2}+\varepsilon\|\nabla\Theta\|_{L^2}$; Gronwall, then $\delta\to0$. $\square$

**Lemma 2.4 ($L^2$-closeness gives a Lipschitz lower bound) [claimed].** Let $h\in C^2$, $\tilde h\in C^1$ on $\mathbb T^2$ (or on $\mathbb R^2$, with $h-\tilde h\in L^2$),
$\|h-\tilde h\|_{L^2}\le\delta$, $F=\|\nabla h\|_\infty$, $H=\|\nabla^2h\|_\infty>0$. Then $\|\nabla\tilde h\|_\infty\ge F-rH-\kappa_0\delta r^{-2}$ for every $0<r\le\pi$, with $\kappa_0=\sqrt{6/\pi}$.
With $r=(2\kappa_0\delta/H)^{1/3}$ (if $\le\pi$): $\|\nabla\tilde h\|_\infty\ge F-(\tfrac{27}4\kappa_0\delta H^2)^{1/3}$.

*Proof.* Let $x^*$ be a maximum point of $|\nabla h|$, $e=\nabla h(x^*)/F$, $\chi_0(x)=\frac3\pi(1-|x|^2)_+^2$ ($\int\chi_0=1$, $\|\partial_1\chi_0\|_{L^2}^2=\frac12\|\nabla\chi_0\|_{L^2}^2=\frac6\pi$), $\chi=r^{-2}\chi_0((\cdot-x^*)/r)$.
Then $\|\nabla\tilde h\|_\infty\ge|\int\partial_e\tilde h\,\chi|=|\int\tilde h\,\partial_e\chi|\ge|\int\partial_eh\,\chi|-\delta\|\partial_e\chi\|_{L^2}\ge(F-rH)-\kappa_0\delta r^{-2}$. $\square$

*Second proof of Proposition 2.1.* Apply Lemma 2.4 with $h=\Theta(S)$, $\tilde h=\Theta^{1/c}(S)$ and $\delta=c^{-1}SPe^L$ (Lemma 2.3): $\|\nabla\Theta^{1/c}(S)\|_\infty\ge\|\nabla\Theta(S)\|_\infty-O(c^{-1/3})$.
This route needs only $L$, $P$ and the *final* Hessian $\|\nabla^2\Theta(S)\|_\infty$, not Sobolev norms on $[0,S]$; it is the one used for rates in §6.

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

## 4. Theorem 3: an explicit threshold for growth

**Lemma 4.1 (first-order criterion) [claimed].** Let $\varphi$ be non-constant, $\varphi\in C^\infty(\mathbb T^2)$ or $\varphi\in\mathcal S(\mathbb R^2)$, let $x_0$ be a point where
$|\nabla\varphi|$ attains its maximum $F_\varphi>0$, $e=\nabla\varphi(x_0)/F_\varphi$, $u[\varphi]=\nabla^\perp\Lambda^{-1}\varphi$, and
$$Q:=-\,e\cdot\partial_e u[\varphi](x_0),\qquad B:=\frac{\nabla\varphi\cdot\Lambda\nabla\varphi\,(x_0)}{F_\varphi^2}.$$
For $\lambda>0$ let $\theta$ solve (SQG$_1$) with $\theta_0=\lambda\varphi$. Then $\frac{d}{dt}\log|\nabla\theta(x_0,t)|\big|_{t=0}=\lambda Q-B$. Hence, if $Q>0$ and
$\lambda>B/Q$, then $\|\nabla\theta(t)\|_\infty\ge|\nabla\theta(x_0,t)|>\|\nabla\theta_0\|_\infty$ for all $t\in(0,t_*)$, some $t_*>0$.

*Proof.* $\nabla\theta$ is $C^1$ in $t$ with values in $C(\mathbb T^2)$ (resp. $C_0(\mathbb R^2)$) by (F1) and Sobolev embedding. The identity of Step 0 in §3
holds at any point where $\nabla|g|^2=0$; at $t=0$, $x_0$ is a maximum of $|g_0|^2=\lambda^2|\nabla\varphi|^2$, $u(\cdot,0)=\lambda u[\varphi]$, $g_0=\lambda\nabla\varphi$, so
$\partial_t\frac12|g|^2(x_0,0)=-\lambda^3F_\varphi^2\,e\cdot\partial_eu[\varphi](x_0)-\lambda^2\nabla\varphi\cdot\Lambda\nabla\varphi(x_0)=\lambda^2F_\varphi^2(\lambda Q-B)$; divide by $|g_0(x_0)|^2=\lambda^2F_\varphi^2$. $\square$

*Remarks.* (1) $\nabla\varphi\cdot\Lambda\nabla\varphi(x_0)=\frac12\Lambda|\nabla\varphi|^2(x_0)+\frac12D[\nabla\varphi](x_0)>0$ (§3, Step 0), so $B>0$ and the criterion needs a
compressive strain $Q>0$ along $\nabla\varphi$ at the maximum point; the stretching term is cubic and the dissipation quadratic in $\lambda$, which is the
quantitative form of "large data can grow". (2) By Danskin's theorem (F6 plus the trivial converse) the right derivative of $\log\|\nabla\theta(t)\|_\infty$ at
$t=0$ equals $\max(\lambda Q-B)$ over all maximum points $x_0$. (3) $Q$ and $B$ depend on $x_0$; the maximum point is not determined by local data.
(4) At $x_0$ the first-order condition $\nabla^2\varphi(x_0)\nabla\varphi(x_0)=0$ gives $\partial_e^2\varphi(x_0)=\partial_e\partial_{e^\perp}\varphi(x_0)=0$; $Q$ is a nonlocal quantity, not
determined by the jet of $\varphi$ at $x_0$. Separable data make the maximum point and $Q$ explicit.

**Separable data.** On $\mathbb T^2$ let $\varphi(x)=f(x_1)-f(x_2)$, $f\in C^\infty(\mathbb T)$ with mean $0$. On functions of $x_1$ alone $\Lambda$ acts as $|\partial|$ (Fourier
modes $(k,0)$), so with $\mathcal F:=|\partial|^{-1}f$: $\Lambda^{-1}\varphi=\mathcal F(x_1)-\mathcal F(x_2)$, $u[\varphi]=(\mathcal F'(x_2),\mathcal F'(x_1))$,
$\partial_1u_1=\partial_2u_2=0$, $\partial_2u_1=\mathcal F''(x_2)$, $\partial_1u_2=\mathcal F''(x_1)$, and $\mathcal F''=-|\partial|f$. Also $|\nabla\varphi|^2=f'(x_1)^2+f'(x_2)^2$: its maximum points
are the pairs $(a,b)$ with $|f'(a)|=|f'(b)|=\max|f'|=:F_1$. At $(a,b)$, $e=(\sigma_a,-\sigma_b)/\sqrt2$ with $\sigma=\mathrm{sign}f'$, and
$$e\cdot\partial_eu[\varphi]=e_1e_2(\partial_2u_1+\partial_1u_2)=\tfrac{\sigma_a\sigma_b}2\bigl(|\partial|f(a)+|\partial|f(b)\bigr),\qquad
\nabla\varphi\cdot\Lambda\nabla\varphi=f'(a)\,|\partial|f'(a)+f'(b)\,|\partial|f'(b).$$
On the "diagonal" maximum points ($a=b=\xi$) this gives $Q=-|\partial|f(\xi)$ and $B=|\partial|f'(\xi)/f'(\xi)$; moreover $\frac12\mathrm{osc}\,\varphi=\mathrm{osc}\,f$. So the
first-order threshold of the family $\lambda\varphi$ is $M_1(f)=\mathrm{osc}f\cdot\frac{|\partial|f'(\xi)}{f'(\xi)\,(-|\partial|f(\xi))}$, valid when $|\partial|f(\xi)<0$.

**Theorem 3 [claimed].** Let $f(x)=\sin x+\frac14\cos2x$, $\varphi(x)=f(x_1)-f(x_2)$ on $\mathbb T^2$, and for $M>0$ let $\theta$ solve (SQG$_1$) with
$\theta_0=\frac M2\varphi$. Then $\|\theta_0\|_\infty=M$ and
$$\frac{d^+}{dt}\log\|\nabla\theta(t)\|_\infty\Big|_{t=0}=\frac M8-\frac43 .$$
Hence for every $M>\frac{32}3$ the Lipschitz norm strictly increases on some $(0,t_*)$, and $G_{\mathbb T}(M)>1$ for all $M>\frac{32}3$. Together with Theorem 2,
the threshold $M_c:=\inf\{M:G_{\mathbb T}(M)>1\}$ satisfies $0.0608<m_0\le M_c\le\frac{32}3$.

*Proof.* (a) *Values of $f$.* With $s=\sin x$: $f=\frac14+s-\frac{s^2}2$, increasing in $s\in[-1,1]$, so $\min f=-\frac54$ ($s=-1$), $\max f=\frac34$ ($s=1$), $\mathrm{osc}f=2$;
$\varphi$ has mean $0$, is antisymmetric under $x_1\leftrightarrow x_2$, and $\max\varphi=-\min\varphi=2$, so $\|\theta_0\|_\infty=M$.
(b) *Maximum of $|f'|$.* $f'(x)=\cos x-\frac12\sin2x=\cos x\,(1-\sin x)$, so $f'^2=(1-s^2)(1-s)^2=(1+s)(1-s)^3=:h(s)$, $h'(s)=-(1-s)^2(2+4s)$: $h$ increases on $[-1,-\frac12]$ and
decreases on $[-\frac12,1]$. Hence $F_1^2=\max f'^2=h(-\frac12)=\frac{27}{16}$, $F_1=\frac{3\sqrt3}4$, attained exactly at $\sin x=-\frac12$, i.e. $x\in\{\xi,\xi''\}=\{-\frac\pi6,\frac{7\pi}6\}$,
with $f'(\xi)=\frac{3\sqrt3}4$, $f'(\xi'')=-\frac{3\sqrt3}4$. The maximum points of $|\nabla\varphi|$ are the four points $(a,b)\in\{\xi,\xi''\}^2$ (mod $2\pi$), $F_\varphi^2=\frac{27}8$.
(c) *Fourier side.* $|\partial|f=\sin x+\frac12\cos2x$ and $|\partial|f'=\cos x-\sin2x$. At $\xi$: $|\partial|f=-\frac12+\frac14=-\frac14$, $|\partial|f'=\frac{\sqrt3}2+\frac{\sqrt3}2=\sqrt3$. At $\xi''$:
$|\partial|f=-\frac12+\frac14=-\frac14$, $|\partial|f'=-\frac{\sqrt3}2-\frac{\sqrt3}2=-\sqrt3$. So $f'|\partial|f'=\frac94$ at both points.
(d) By the separable formulas, at the diagonal points $(\xi,\xi),(\xi'',\xi'')$: $e\cdot\partial_eu[\varphi]=-\frac14$, i.e. $Q=\frac14$; at the mixed points $Q=-\frac14$. At all four,
$B=\frac{9/2}{27/8}=\frac43$. With $\lambda=\frac M2$, Lemma 4.1 gives the rate $\frac M8-\frac43$ at the diagonal points and $-\frac M8-\frac43$ at the mixed points; Remark (2)
gives the right derivative $\max=\frac M8-\frac43$. The rest follows from Lemma 4.1. $\square$

*Numerical check [numerical].* `code_A/check_rate.py` (pseudo-spectral, $N=384$ so that $(\frac{11\pi}6,\frac{11\pi}6)$ is a grid point, 40 IF-RK4 steps, two-time
extrapolation) gives $d^+_t\log\|\nabla\theta\|_\infty(0)=-0.33333,-0.08333,0.00000,+0.04167,+0.16667,+0.66666,+2.66665$ for
$M=8,10,\frac{32}3,11,12,16,32$; the formula gives $-0.33333,-0.08333,0,+0.04167,+0.16667,+0.66667,+2.66667$.

*Better separable profiles [numerical].* For $f=\sin x+c\cos2x$ the threshold is the algebraic function
$M_1(c)=\mathrm{osc}f\cdot\frac{2(1-8cs_*)}{(1-4cs_*)(-s_*)}$, $s_*=\frac{1-\sqrt{1+128c^2}}{16c}$ ($\sin\xi=s_*$; $\mathrm{osc}f=2$ for $c\le\frac14$), with
$M_1(\frac14)=\frac{32}3$ and minimum $\approx10.582$ at $c\approx0.29$. Optimising $M_1(f)$ over trigonometric polynomials of degree $K$ (`code_A/threshold_M1.py`,
Nelder–Mead from random starts, grid $2^{12}$ plus Newton refinement for the maximum of $|f'|$) gives $M_1\approx10.58,\ 6.19,\ 5.25,\ 4.35$ for $K=2,3,4,6$.
So numerically $M_c\le4.4$. Certification would need a validated global maximum of $|f'|$ for the optimised $f$ (finite interval-arithmetic
computation, not done).

**Theorem 3$'$ ($\mathbb R^2$) [claimed].** $G_{\mathbb R}(M)>1$ for every $M>\frac{32}3$.

*Proof.* Let $\varphi,\xi$ be as in Theorem 3 and $x_0=(\xi,\xi)$. Fix $\zeta\in C^\infty(\mathbb R^2)$, $0\le\zeta\le1$, $\zeta=0$ on $B_1$, $\zeta=1$ off $B_2$, put
$\zeta_R=\zeta(\cdot/R)$, $\eta=1-\zeta_R$, $\varphi_R=\eta\varphi\in C_c^\infty\subset\mathcal S$; $\|\varphi_R\|_\infty\le2$.
*(a) The maximum of $|\nabla\varphi_R|$ is $F_\varphi$, attained at $x_0$, for $R\ge R_0$.* On $\{\eta=1\}\supset B_R$, $\varphi_R=\varphi$ and $\nabla\eta=0$; there $|\nabla\varphi_R|=|\nabla\varphi|\le F_\varphi$, with
equality at $x_0\in B_R$. Elsewhere $\eta<1$. Glaeser's inequality for the nonnegative $C^2$ function $\zeta$ gives $|\nabla\eta|^2\le\frac{2Z}{R^2}(1-\eta)$, $Z=\|\nabla^2\zeta\|_\infty$.
Write $|\nabla\varphi_R|^2=\eta^2|\nabla\varphi|^2+2\eta\varphi\nabla\varphi\cdot\nabla\eta+\varphi^2|\nabla\eta|^2$. The maximum points $z$ of $|\nabla\varphi|^2$ are nondegenerate
($h''(-\frac12)\ne0$, $\cos\xi\ne0$), so there are $r_0,c_0,c_1,C_1>0$ with $|\nabla\varphi(x)|^2\le F_\varphi^2-c_1|x-z|^2$ and $|\varphi(x)|\le C_1|x-z|$ for $|x-z|\le r_0$ (note $\varphi(z)=0$,
since $f(\xi)=f(\xi'')$ by $f(\pi-x)=f(x)$), and $|\nabla\varphi|^2\le F_\varphi^2-c_0$ at distance $\ge r_0$ from all such $z$. If $\eta\le\frac12$: $|\nabla\varphi_R|^2\le\frac14F_\varphi^2+O(R^{-1})<F_\varphi^2$.
If $\frac12<\eta<1$ and $x$ is far from the maximum points: $|\nabla\varphi_R|^2\le F_\varphi^2-\frac{c_0}4+O(R^{-1})<F_\varphi^2$. If $\frac12<\eta<1$ and $r=|x-z|\le r_0$:
$|\nabla\varphi_R|^2\le F_\varphi^2-(1-\eta)F_\varphi^2-\frac{c_1}4r^2+C_2\frac{\sqrt{1-\eta}}Rr+C_3\frac{1-\eta}{R^2}r^2\le F_\varphi^2-(1-\eta)\bigl(F_\varphi^2-\frac{C_4}{R^2}\bigr)<F_\varphi^2$
(maximise over $r$), for $R\ge R_0$.
*(b) $Q_R\to\frac14$, $B_R\to\frac43$.* $\nabla\varphi_R(x_0)=\nabla\varphi(x_0)$, so $e$ is unchanged. With $\delta_R=\varphi_R-\varphi$, which vanishes on $B_R$ and is bounded by $2$ with
$|\nabla\delta_R|\le F_\varphi+2\|\nabla\zeta\|_\infty$, and $R'=R-|x_0|$: by (F3) applied separately to $\partial_k\varphi_R$ (Schwartz) and $\partial_k\varphi$ (periodic, mean $0$),
$\partial_ku[\varphi_R](x_0)-\partial_ku[\varphi](x_0)=\lim_{L}\frac{-1}{2\pi}\int_{R'<|y|<L}\frac{y^{\perp}}{|y|^3}\,\partial_k\delta_R(x_0-y)\,dy$, $y^\perp=(-y_2,y_1)$
(since $\partial_ku=(-R_2\partial_k\theta,R_1\partial_k\theta)$; the integrand vanishes for $|y|<R'$ because $x_0-y\in B_R$);
integrating by parts in $y_k$ (the boundary term on $|y|=L$ is $O(L^{-1})$, on $|y|=R'$ it vanishes) bounds it by $2\int_{|y|>R'}|\nabla(y/|y|^3)|dy=O(R^{-1})$. Likewise
$|\Lambda\partial_k\varphi_R(x_0)-\Lambda\partial_k\varphi(x_0)|=\frac1{2\pi}\bigl|\int_{|y|>R'}\partial_k\delta_R(x_0-y)|y|^{-3}dy\bigr|=O(R^{-1})$. So $Q_R=\frac14+O(R^{-1})$, $B_R=\frac43+O(R^{-1})$.
*(c)* Given $M>\frac{32}3$ choose $R\ge R_0$ with $2B_R/Q_R<M$ and $\lambda=\frac M2$. Lemma 4.1 on $\mathbb R^2$ gives growth for small $t>0$, and $\|\lambda\varphi_R\|_\infty\le M$. $\square$

*Remark (this is the saddle mechanism at $t=0^+$).* Near the diagonal maximum point, $\nabla u[\varphi]=\mathcal F''(\xi)\begin{pmatrix}0&1\\1&0\end{pmatrix}+O(|x-x_0|)$, a pure strain with
extending axis $(1,1)$ and compressing axis $(1,-1)\parallel\nabla\varphi(x_0)$: the maximum of $|\nabla\theta_0|$ sits at a hyperbolic point of the strain field,
on the compressing axis. Theorem 3 is the only fully rigorous "saddle" statement of this pass; the long-time version is §6.

## 5. The whole plane

**Proposition 5.1 [claimed].** Theorem 2, Theorem 3$'$ and Proposition 2.1 hold on $\mathbb R^2$ (proved above). Hence
$\lim_{M\to\infty}G_{\mathbb R}(M)=\infty$ **[conditional on (E$_{\mathbb R}$)]**: *for every $K$ there is $\Theta_0\in\mathcal S(\mathbb R^2)$ whose inviscid solution lies in
$C([0,S];H^r(\mathbb R^2))$ for all $r$ and satisfies $\|\nabla\Theta(S)\|_\infty\ge K\|\nabla\Theta_0\|_\infty$.*

Routes to (E$_{\mathbb R}$), all [open]:
- (i) *The $W^{1,\infty}$ endpoint of Jeong–Kim* (Anal. PDE 17 (2024), Remark 1.1: the $W^{1,\infty}$ case "only sketched", $\mathbb R^2$ "possible"). Norm inflation
  $\|\Theta_0\|_{W^{1,\infty}}\le\epsilon$, $\|\nabla\Theta(t)\|_\infty\ge\epsilon^{-1}$ at some $t\le\epsilon$, for $C_c^\infty$ data with the solution smooth up to $t$, gives (E$_{\mathbb R}$)
  with $K=\epsilon^{-2}$. This is the cheapest route; it needs the endpoint written out.
- (ii) *Localization lemma L*: for $\Theta_0\in C^\infty(\mathbb T^2)$ and $S<T^*$, the inviscid solutions $\Theta^R$ on $\mathbb R^2$ with data $\Theta_0(1-\zeta_R)$ exist on $[0,S]$
  for $R\ge R_1$ and $\nabla\Theta^R\to\nabla\Theta$ uniformly on $B_1\times[0,S]$. L plus the Drivas–Elgindi–Jeong datum gives (E$_{\mathbb R}$). Obstacles: the
  standard $H^r$ theory gives lifespans that shrink as $R\to\infty$ ($\|\Theta_0(1-\zeta_R)\|_{H^r}\sim R$), so a uniformly-local $H^r$ theory is needed; the SQG
  kernel decays like $|y|^{-2}$, so $O(1)$ errors on the edge annulus (width $\sim S\|U\|_\infty$, radius $R$) induce velocity errors at the origin that are small only after
  using cancellations (oscillation of $\Theta$, integration by parts as in Theorem 3$'$(b)), and these errors feed back through the nonlinearity.
- (iii) A twisting/shearing theorem for a localized steady state on $\mathbb R^2$ (radial vortex with differential rotation). A sheared angular wave
  $\epsilon\cos(n(\phi-\Omega(r)t))a(r)$ has $L^\infty$-gradient $\approx\epsilon n|\Omega'|t$, but a large *ratio* needs $\epsilon n\gtrsim$ background gradient, where the
  wave's own strain ($\approx\epsilon n\log n$) is no longer small: the obstruction F2 of `NOTE.md`.

## 6. Rates: what the method gives, the heuristic picture, and the missing lemma

**Proposition 6.1 (conditional rate) [claimed].** Suppose that for each $K\ge2$ there are $\Theta_{0,K}\in C^\infty(\mathbb T^2)$ with $\|\Theta_{0,K}\|_\infty\le1$,
$a_K:=\|\nabla\Theta_{0,K}\|_\infty$, and inviscid solutions smooth on $[0,S_K]$ with $\|\nabla\Theta_K(S_K)\|_\infty\ge2Ka_K$. Put $L_K=\int_0^{S_K}\|\nabla\Theta_K\|_\infty$,
$P_K=\max_{[0,S_K]}\|\nabla\Theta_K\|_{L^2}$, $H_K=\|\nabla^2\Theta_K(S_K)\|_\infty$. Then
$$G_{\mathbb T}(M)\ge K\qquad\text{for all }M\ge M_K:=\frac{27\kappa_0}{4}\,\frac{S_KP_K\,e^{L_K}\,H_K^2}{(Ka_K)^3},\qquad\kappa_0=\sqrt{6/\pi}.$$

*Proof.* Let $c\ge M_K$, $\varepsilon=1/c$, $\delta=\varepsilon S_KP_Ke^{L_K}$ (Lemma 2.3), so $\frac{27}4\kappa_0\delta H_K^2\le(Ka_K)^3$. The radius $r=(2\kappa_0\delta/H_K)^{1/3}\le\frac23Ka_K/H_K\le\frac{2\pi}3$
(each $\partial_j\Theta_K(S_K)$ has mean $0$, hence a zero, at distance $\le\pi\sqrt2$ from any point, so $2Ka_K\le\|\nabla\Theta_K(S_K)\|_\infty\le2\pi H_K$). Lemma 2.4 gives $\|\nabla\Theta^{1/c}(S_K)\|_\infty\ge2Ka_K-Ka_K$. The critical
solution $\theta^{(c)}=c\,\Theta^{1/c}(\cdot,c\,\cdot)$ has datum $c\Theta_{0,K}$ ($\|\cdot\|_\infty\le c$) and ratio $\ge K$ at $t=S_K/c$. Since $G$ is non-decreasing, $G(M)\ge K$ for $M\ge M_K$. $\square$

*What this says about rates.* The loss is $e^{L_K}$, where $L_K$ is the *Lipschitz history* of the inviscid example; $H_K$, $P_K$, $S_K$ enter polynomially.
- If $L_K=O(\log K)$ and $H_K,S_K,P_K,a_K^{-1}$ are $K^{O(1)}$, then $M_K=K^{O(1)}$ and $G_{\mathbb T}(M)\gtrsim M^{a}$. This happens for "Riccati-fast" inviscid growth,
  see Corollary 6.3.
- If the inviscid gradient grows like $\exp(e^{cs})$ (what the Constantin–Majda–Tabak saddle numerics suggest; not re-checked), then $L_K\approx K/\log K$ and the
  route gives only $G\gtrsim\log M\cdot\log\log M$.
- For comparison, Lemma 2.2 (Sobolev route) loses $e^{CA_KS_K}$ with $A_K\ge cK$ (Sobolev embedding), i.e. at best polylogarithmic rates.

**Corollary 6.3 (a bridge to inviscid blow-up) [claimed].** Suppose some smooth inviscid solution on $\mathbb T^2$ with $\|\Theta_0\|_\infty\le1$, $a=\|\nabla\Theta_0\|_\infty$, blows up
at $T^*<\infty$ with a two-sided Type-I rate and polynomial Hessian control:
$c_*(T^*-s)^{-1}\le\|\nabla\Theta(s)\|_\infty\le C_*(T^*-s)^{-1}$ and $\|\nabla^2\Theta(s)\|_\infty\le C_*(T^*-s)^{-q}$ near $T^*$. Then $G_{\mathbb T}(M)\ge c\,M^{1/(C_*+2q-2)}$ for large $M$ ($c>0$
depending on the solution). Contrapositive: if $G_{\mathbb T}(M)=M^{o(1)}$, inviscid SQG on $\mathbb T^2$ has no such blow-up.

*Proof.* For large $K$ let $S_K$ be the first time with $\|\nabla\Theta(S_K)\|_\infty=2Ka$. Then $\tau=T^*-S_K\ge c_*/(2Ka)$, so $L_K\le C_0+C_*\log(T^*/\tau)\le C_0'+C_*\log K$;
$H_K\le C_*(2Ka/c_*)^q$; $P_K\le2\pi\cdot2Ka$; $S_K\le T^*$. Proposition 6.1 gives $M_K\le C(Ka)^{C_*+2q-2}$. (The exponent is positive, since otherwise $G(M)\ge K$ for every $K$
at a fixed $M$, contradicting $G(M)<\infty$.) $\square$

**Heuristic picture (not claims).** Units: $\|\Theta\|_\infty=1$, viscosity $\varepsilon=1/M$, time $s=Mt$; a structure of width $\ell$ under strain $O(1)$ feels the
dissipation (rate $\varepsilon/\ell$) only once $\ell\lesssim1/M$.
- *Frontogenesis at a saddle* (Constantin–Majda–Tabak geometry): if the inviscid front width collapses fast (numerically roughly double-exponentially in $s$), it
  saturates at $\ell\sim1/M$ after $s\sim\log\log M$ turnover times: $\|\nabla\Theta\|_\infty\sim M$, i.e. $G\gtrsim M$ (§7: $\mathcal R_{\max}\approx M/24$ for
  $32\le M\le96$).
- *Twisting/shearing* (Drivas–Elgindi–Jeong, Kiselev–Nazarov, Guo–Luo geometry): $\|\nabla\Theta\|_\infty\sim s$ with filament width $\sim1/s$; dissipation wins at $1/s\sim s/M$:
  $G\gtrsim M^{1/2}$.
- *Separatrix compression at an odd-odd hyperbolic point* (the mechanism suggested for constructor A): see Lemma 6.2 below; a perturbation of width $\delta$
  near the stagnation point is amplified by $\approx(\|u\|_\infty/\Omega)\delta^{-1}$ while being compressed to width $\approx\delta^2$; dissipation caps $\delta\gtrsim M^{-1/2}$: $G\gtrsim M^{1/2}$.
- *Upper side:* at a single front with jump $\le2M$ and strain $O(M\log M)$ the width cannot go below $\approx1/(M\log M)$, suggesting ratios $\lesssim M^{1+o(1)}$ for
  unit-scale data. Nested multi-scale fronts are exactly what the KNV/Choi moduli of continuity guard against, and nothing here excludes such a cascade.
  Heuristic expectation: $G(M)$ is polynomial in $M$ (between $M^{1/2}$ and $M^{1+o(1)}$), so the double exponential (1.2) is far from sharp. [open]

**Lemma 6.2 (Lagrangian identity on a separatrix) [claimed; elementary].** Let $\theta$ be a smooth inviscid solution on $\mathbb T^2=[-\pi,\pi)^2$, odd in $x_1$ and in $x_2$.
Then $\{x_1=0\}$ is invariant, $\theta(0,x_2,s)=0$ and $u_1(0,x_2,s)=0$. Along $X(s)$ with $\dot X=u_2(0,X,s)$, $X(0)\in(0,\pi)$, as long as $u_2(0,X(s),s)\ne0$:
$$\frac{d}{ds}\partial_1\theta(0,X,s)=\partial_2u_2(0,X,s)\,\partial_1\theta(0,X,s),\qquad
\frac{\partial_1\theta}{u_2}(0,X(s),s)=\frac{\partial_1\theta_0}{u_2(\cdot,0)}(0,X(0))\cdot\exp\Bigl(-\!\int_0^s\frac{\partial_\sigma u_2}{u_2}(0,X(\sigma),\sigma)\,d\sigma\Bigr).$$
For a *passive* scalar $\vartheta$, odd in $x_1$ and in $x_2$, advected by a *steady* odd-odd field $u$ with $u_2(0,y)\ne0$ for $0<|y|<\pi$ (the frozen-background
picture of a perturbation riding on a saddle), the exponential factor is $1$: $\partial_1\vartheta/u_2$ is transported along the axis and
$\sup_y|\partial_1\vartheta(0,y,s)|\le\|u_2\|_\infty\sup_{0<|y|<\pi}|\partial_1\vartheta_0(0,y)/u_2(0,y)|$ for all $s$ (the stagnation points $y\in\{0,\pi\}$ by continuity, since
$\partial_1\vartheta(0,\cdot,s)$ is odd in $x_2$).
(For SQG itself a steady $u$ means a steady $\theta$, so the exponential factor carries all the dynamics.) With dissipation $\varepsilon\Lambda$ the first identity
acquires the term $-\varepsilon\Lambda\partial_1\theta(0,X,s)$.

*Proof.* Oddness in $x_1$ is preserved by uniqueness ($-\theta(-x_1,x_2,s)$ is again a solution: $u_1$ is odd and $u_2$ even in $x_1$ when $\theta$ is odd in $x_1$), so
$\theta(0,\cdot)=0$, $\partial_2\theta(0,\cdot)=0$, $u_1(0,\cdot)=0$. Differentiate the equation in $x_1$ and evaluate on the axis:
$\partial_s\partial_1\theta+u_2\partial_2\partial_1\theta+\partial_1u_1\partial_1\theta+\partial_1u_2\partial_2\theta=0$, with $\partial_2\theta=0$ and $\partial_1u_1=-\partial_2u_2$. Also
$\frac d{ds}\log u_2(0,X(s),s)=\partial_2u_2+\partial_su_2/u_2$; subtract. The passive case is the same computation with $\partial_su_2=0$. $\square$

*Consequence for Mechanism A [failed as stated].* For an odd-odd datum both $\partial_1\theta_0(0,y)$ and $u_2(0,y,0)$ vanish at the stagnation point, the latter
linearly when $\Omega=\partial_2u_2(0,0)\ne0$, so the prefactor is bounded and the separatrix compression amplifies the Lipschitz norm on the separatrix by at most
$\|u\|_\infty\sup|\partial_1\theta_0/u_2|\cdot\exp(-\int\partial_\sigma u_2/u_2)$: in the frozen-background picture a bounded factor
$\approx\|u\|_\infty\|\nabla^2\theta_0\|_\infty/(\Omega\|\nabla\theta_0\|_\infty)$ ($\Omega=\partial_2u_2(0,0)$). This is the elementary reason why, for smooth odd-odd data, a hyperbolic point by
itself compresses $\nabla\theta$ only by a bounded factor; the unbounded growth results at hyperbolic points that we know of concern higher norms (He–Kiselev: $C^2$
for SQG) or less regular data (Zlatoš: $C^{1,\alpha}$ vorticity for Euler), where the analogue of the prefactor is unbounded (recalled, not re-checked in this pass).
Large ratios need either a sustained decay of $u_2$ at the moving particle
($-\int\partial_\sigma u_2/u_2\to\infty$; no mechanism for this is visible) or data with an extra small scale $\delta$ at the stagnation point, i.e. a perturbation
whose gradient eventually dominates the background gradient; its self-induced strain (about its gradient times a logarithm) is then comparable to the
background strain and the quasilinear control is lost (F2). The short-time version of the saddle mechanism is Theorem 3.

**The smallest missing lemma.**
> **Lemma Q (quantitative inviscid Lipschitz growth with Lipschitz-history control) [open].** For every $K\ge2$ there is a datum
> $\Theta_{0,K}\in C^\infty(\mathbb T^2)$, $\|\Theta_{0,K}\|_\infty\le1$, $a_K=\|\nabla\Theta_{0,K}\|_\infty$, whose inviscid SQG solution is smooth on $[0,S_K]$, with
> $\|\nabla\Theta_K(S_K)\|_\infty\ge2Ka_K$ and with *explicit* bounds on $L_K=\int_0^{S_K}\|\nabla\Theta_K\|_\infty$, $S_K$ and $H_K=\|\nabla^2\Theta_K(S_K)\|_\infty$ (and $a_K\ge a>0$).

By Proposition 6.1, Lemma Q gives the explicit rate: $G_{\mathbb T}(M)\ge K$ as soon as $M\ge\frac{27\kappa_0}4S_KP_Ke^{L_K}H_K^2/(Ka_K)^3$; with $L_K\le\beta\log K$ and
$H_K\le K^{q}$ this is a power of $M$; with $L_K\le K^\beta$ it is $(\log M)^{1/\beta}$. What is missing in the literature: Drivas–Elgindi–Jeong's growth comes from
an argument by contradiction (no time $S_K$, no control of $\int\|\nabla\Theta\|_\infty$ or of $\nabla^2\Theta$); Kiselev–Nazarov's pump and He–Kiselev give $H^s$ and $C^2$
growth, not $\|\nabla\theta\|_\infty$; Jeong–Kim's quantitative $H^2$ inflation (their Prop. 5.1) has a $W^{1,\infty}$ analogue only sketched. That mechanism acts on
short time intervals with $L_K=O(1)$ (favourable for Proposition 6.1), but its data superpose $N$ separated scales and inflate only by $\approx\log N$, so $H_K$ is at
least exponential in $N\approx e^{cK}$ and Proposition 6.1 would give only $G_{\mathbb T}(M)\gtrsim\log\log M$ (heuristic count, not checked against their constants);
on $\mathbb R^2$ the same input would give (E$_{\mathbb R}$).
A quantitative version of the twisting argument would need, besides the explicit time after which $\|\nabla\Theta\|_{L^1}\ge cs$, an upper bound on the
Lipschitz history, which is the harder half (nothing prevents fast transient growth elsewhere — which would itself be good for $G$, but must be quantified).
Heuristic rates beyond what Lemma Q can give need a genuinely viscous construction at the dissipative scale: for front-like data ($H_K\approx K^2$,
$P_K\approx K^{1/2}$) Proposition 6.1 has $M_K\gtrsim K^{3/2}$ even when $L_K=O(1)$, so it cannot reach the heuristic $G\approx M$ of saturated fronts.

## 7. Numerics [numerical; evidence only]

Code in `code_A/` (numpy only, single thread): `sqg_sim.py` (pseudo-spectral critical SQG on $[0,2\pi)^2$, $2/3$ dealiasing, integrating-factor RK4 that
treats $\Lambda$ exactly, CFL $0.4$; records $\mathcal R(t)=\|\nabla\theta(t)\|_\infty/\|\nabla\theta_0\|_\infty$ on the grid and the spectral tail
$\max_{0.8N/3<|k|}|\hat\theta_k|/\max_k|\hat\theta_k|$ as resolution diagnostic), `scan.py` (runs, results in `results_*.txt`), `check_rate.py`, `check_thm2.py`,
`threshold_M1.py`. Data are normalised to $\|\theta_0\|_\infty=M$; time is reported in turnover units $s=Mt$; "$M=10^6$" is an inviscid proxy.

*Checks of the theorems.* (i) Theorem 3: the $t=0^+$ rate $\frac M8-\frac43$ is reproduced to 5 digits for $M\in\{8,10,\frac{32}3,11,12,16,32\}$ (§4).
(ii) Theorem 2: on 60 random trigonometric polynomials (degree $\le8$, random spectral slopes), at 400 points each, $\min D[f]\,m/(c_DF^3)=6.98\ge1$ and
$\max|e\cdot\partial_eu|/(\text{strain bound})=0.44\le1$: both pointwise inequalities of §3 hold with room (the constants are conservative).

*Growth ratios.* $\mathcal R_{\max}=\max_{s\le s_{\max}}\mathcal R$.

| datum | $M$ | $N$ | $s_{\max}$ | $\mathcal R_{\max}$ | $s$ at max |
|---|---|---|---|---|---|
| Thm 3 ($\frac M2(f(x_1)-f(x_2))$) | 8 | 256 | 20 | 1.00000 | 0 |
| | 11 | 256 | 20 | 1.00021 | 0.07 |
| | 12 | 256 | 20 | 1.00213 | 0.29 |
| | 16 | 256 / 512 | 20 | 1.02302 / 1.02297 | 1.20 |
| | 24 | 512 | 20 | 1.0896 | 3.20 |
| | 32 | 512 | 20 | 1.1719 | 4.96 |
| | 48 | 768 | 20 | 1.3211 | 6.43 |
| | 64 | 1024 / 768 | 16 | 1.4345 / 1.4345 (tail $10^{-11}$) | 7.10 |
| | $10^6$ | 1024 | 16 | 3.626 (still increasing; tail $1.6\cdot10^{-5}$) | 16 |
| CMT ($\frac M{\sqrt2}(\sin x_1\sin x_2+\cos x_2)$) | 16 | 256 | 20 | 1.0000 (monotone decay) | 0 |
| | 32 | 512 | 30 | 1.3483 | 8.81 |
| | 48 | 768 | 26 | 1.9328 | 9.93 |
| | 64 | 1024 / 768 | 24 | 2.7387 / 2.7386 (tail $1.2\cdot10^{-6}$; first local max 2.60 at $s\approx10.8$) | 18.5 |
| | 96 | 1536 | 14 | 4.0908 (tail $2.7\cdot10^{-8}$) | 11.25 |
| | $10^6$ | 1024 | 12 | 42.3 (still increasing; tail $1.9\cdot10^{-4}$, under-resolved for $s\gtrsim10.5$) | 12 |
| | $10^6$ | 1536 | 11 | 31.26 (still increasing; tail $3.9\cdot10^{-5}$) | 11 |

*Reading.* (a) Consistent with Theorem 3: no growth at $M=8<\frac{32}3$, tiny growth just above the threshold. (b) Consistent with Proposition 2.1: for each
datum $\mathcal R_{\max}(M)$ increases with $M$ towards the inviscid ratio of that datum (for the Theorem 3 datum the inviscid ratio is $\ge3.6$ by $s=16$; its
initial inviscid rate $\log(1.053)/0.44\approx0.12$ matches the limit $\frac18$ of $\frac1M(\frac M8-\frac43)$). (c) The saddle (CMT) datum needs $M\gtrsim20$ before anything
grows (dissipation of the large scales wins for smaller $M$), then grows quickly with $M$: $\mathcal R_{\max}-1\approx0.35,0.93,1.74,3.09$ at $M=32,48,64,96$. In fact $\mathcal R_{\max}/M=0.042,0.040,0.043,0.043$
(fitted exponent $1.01$ on $[32,96]$; with the first local maximum $2.60$ at $M=64$ instead of the later one, $0.041$), and the time of the first maximum
increases slowly ($s\approx8.8,9.9,10.8,11.25$). This linear law $\mathcal R_{\max}\approx M/24$ is what the front-saturation heuristic of §6 predicts (front
width $\approx1/M$); a factor 3 in $M$ says nothing about asymptotics.
(d) Inviscid CMT proxy: $\mathcal R=1.34,\,2.84,\,7.26,\,19.8$ at $s=4.1,\,7.1,\,9.0,\,10.4$; $d\log\mathcal R/ds$ rises from $0.17$ to $0.78$ on $[4,10.4]$ and $\log\log\mathcal R$
grows at slope $\approx0.3$ on $[7,10.4]$, i.e. faster than exponential and compatible with the double-exponential frontogenesis reported in the literature;
after $s\approx10.5$ the growth slows at $N=1024$ while the spectral tail rises. The $N=1536$ rerun agrees within $5\%$ up to $s=10.4$ ($12.2$ vs $12.9$ at $s=9.83$,
$19.1$ vs $19.8$ at $s=10.38$) and keeps $d\log\mathcal R/ds\approx0.75$–$0.8$ up to $s=11$ ($29.5$ vs $28.4$ at $s=10.92$), so the slowdown is a resolution effect.
For Proposition 6.1 this is the unfavourable case $L_K\approx K/\log K$.
(e) No rate for $G$ can be proved from such data: $G$ is a supremum over all data, a fixed datum with bounded inviscid supremum (possibly the Theorem 3
datum) saturates, and the range of $M$ is short. The numbers show order-one to order-$M/24$ growth factors at moderate amplitudes, consistent with a
polynomial $G$ and far below anything like $\exp\exp(CM)$.

## 8. Claim list and audit targets

| # | statement | tag | depends on | audit focus |
|---|---|---|---|---|
| T1 | $\lim_{M\to\infty}G_{\mathbb T}(M)=\infty$ | [claimed] | Prop 2.1; (F7) DEJ Thm 3.10 (checked in the arXiv text: hypotheses, alternative "singular in finite time or $\|\nabla\omega(t)\|_{L^1}\ge ct$"); (F5) CMT criterion | existence of $C^\infty$ data in DEJ's class; that "singular" means $T^*<\infty$ in the $H^s$ sense; literature: is this combination already noted? |
| P2.1 | $\lim_MG(M)\ge\|\nabla\Theta(S)\|_\infty/\|\nabla\Theta_0\|_\infty$ ($\mathbb T^2$, $\mathbb R^2$) | [claimed] | Lemma 2.2 (Kato–Ponce) or Lemmas 2.3–2.4 (elementary) | rescaling $\theta^{(c)}=c\Theta^{1/c}(\cdot,c\,\cdot)$; Lemma 2.3 Gronwall |
| T2 | $G_{\mathbb T}=G_{\mathbb R}=1$ on $(0,m_0]$, $m_0\approx0.06085$ | [claimed] | (F2), (F3), (F6) | constants in Steps 1–2; Fejér-mean justification; probably folklore |
| T3, T3$'$ | $G_{\mathbb T}(M),G_{\mathbb R}(M)>1$ for $M>\frac{32}3$; exact rate $\frac M8-\frac43$ | [claimed] | Lemma 4.1 (Step 0 identity), separable formulas | arithmetic (also checked numerically); the cut-off argument (a) |
| P6.1 | explicit conditional threshold $M_K$ | [claimed] | Lemmas 2.3–2.4 | constants |
| C6.3 | two-sided Type-I inviscid blow-up $\Rightarrow G_{\mathbb T}\gtrsim M^{1/(C_*+2q-2)}$ | [claimed] | P6.1 | exponent count |
| L6.2 | separatrix identity; Mechanism A as stated fails | [claimed] / [failed] | — | — |
| E$_{\mathbb R}$ | $G_{\mathbb R}\to\infty$ | [conditional on (E$_{\mathbb R}$)] | §5 | — |
| Q | rate | [open]: Lemma Q | §6 | — |
| N | numerics of §4 and §7 | [numerical] | `code_A/` | rerun `check_rate.py`, `check_thm2.py`, `scan.py` |

Blind-reconstruction targets (short, checkable): the rate $\frac M8-\frac43$ of Theorem 3; positivity of $m_0$ in Theorem 2 (any value); Proposition 2.1 via
Lemmas 2.3–2.4.

What is new (as far as this pass can tell; literature role to confirm): T1 (first lower bound beyond $G\ge1$, qualitative), T3/T3$'$ (explicit threshold
for growth), P6.1/C6.3 (explicit conditional rates and the link to inviscid blow-up). T2 is very likely known in substance. The KNV question
(sharpness of $\exp\exp$) remains open; the heuristic expectation of this pass is a polynomial $G$.
