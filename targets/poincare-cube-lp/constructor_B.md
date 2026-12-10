# Constructor B (second pass) — poincare-cube-lp (N205): Problem prob:gauss (Gaussian version)

Version 2 (2026-12-10; written incrementally). Tags: [proved] / [conditional on X] / [numerical] / [failed]. All [proved] claims
are unaudited.
Code: `code_B/`. Numerics are evidence only and are never used in a proof.

## 0. Statement, notation, summary

**Target** (Problem prob:gauss, `paper/poincare-cube-lp/main.tex` lines 513–515). There is $p_0<2$ such that for all $n\ge1$,
all $\varphi\in W^{1,p}(\gamma_n)$ and all $p\in[p_0,2)$,
$$\int|\varphi|^p\,d\gamma_n-\Big|\int\varphi\,d\gamma_n\Big|^p\le\int|\nabla\varphi|^p\,d\gamma_n .\tag{G}$$

**Notation.** $\delta=2-p$; $\phi(x)=(2\pi)^{-1/2}e^{-x^2/2}$, $\Phi(x)=\int_{-\infty}^x\phi$, $\bar\Phi=1-\Phi$; $\phi_n$ the density of
$\gamma_n$; $I=\phi\circ\Phi^{-1}$ on $(0,1)$ (Gaussian isoperimetric profile), $I(0)=I(1)=0$; $Z\sim\gamma_1$, $\mathbb E$ = expectation
under $\gamma_1$ (or $\gamma_n$). $W^{1,p}(\gamma_n)=\{u\in W^{1,1}_{\rm loc}(\mathbb R^n):u,|\nabla u|\in L^p(\gamma_n)\}$ with norm
$\|u\|_{L^p(\gamma_n)}+\|\nabla u\|_{L^p(\gamma_n)}$. For $u\in L^p(\gamma_n)$: $\mathrm{Ent}_p(u)=\int|u|^pd\gamma_n-|\int u\,d\gamma_n|^p$
($\ge0$ by Jensen), and $\Phi_p(u)=\int|\nabla u|^pd\gamma_n-\mathrm{Ent}_p(u)$. (G) says $\Phi_p\ge0$. $\Phi_p(\lambda u)=|\lambda|^p\Phi_p(u)$.

**Summary of results** (details and proofs below).
- **Theorem 1 [proved, §1].** (Ehrhard rearrangement.) For $1<p<\infty$ and $u\in W^{1,p}(\gamma_n)$ the nondecreasing Gaussian
  rearrangement $u^\sharp:\mathbb R\to\mathbb R$ satisfies $u^\sharp\in W^{1,p}(\gamma_1)$, $u^\sharp_\#\gamma_1=u_\#\gamma_n$ (so
  $\mathrm{Ent}_p(u^\sharp)=\mathrm{Ent}_p(u)$), and $\int|(u^\sharp)'|^pd\gamma_1\le\int|\nabla u|^pd\gamma_n$. Hence the best constant
  in (G) is the same in every dimension and equals the one-dimensional constant over nondecreasing functions.
- **Theorem 2 [proved, §2–§3].** There is $\delta_0>0$ such that for $p\in[2-\delta_0,2)$ and every $\psi\in W^{1,p}(\gamma_1)$:
  $\mathrm{Ent}_p(\psi)\le(1-0.00285\,\delta)\,\mathbb E|\psi'|^p$, so $\kappa^G_p>1$. Proof: perturbation around the affine functions
  with the gradient term kept exact; explicit lemmas for the main term, the linear term, large perturbations and the case
  $\mathbb E\psi'=0$; and a compactness (blow-up) lemma for the quadratic remainder, which is where gradient spikes are handled.
- **Theorem 2E [proved, §4]: explicit $p_0=2-10^{-6}$.** For $p\in[1.999999,2)$, $\Phi_p(\psi)\ge0$ for all $\psi\in W^{1,p}(\gamma_1)$.
  The blow-up lemma is replaced by an explicit estimate (Lemma 4.1) that splits the gradient at the height $e^{6000}$.
- **Corollaries 3 and 3E [proved].** With Theorem 1: (G) holds for all $n$, all $\varphi\in W^{1,p}(\gamma_n)$ and $p\in[2-10^{-6},2)$
  (and, with the gain $1-0.00285\delta$, for $p\in[2-\delta_0,2)$). This answers Problem prob:gauss **positively**.
- Explicit pieces [proved]: the case $\int\psi'd\gamma=0$ holds for all $p\ge1.769$ (Lemma 2.4); large perturbations
  (Lemma 2.5); main term $\Phi_p(a+Z)\ge0.0228\,\delta$ for all $a$ (Lemma 2.6); linear term (Lemma 2.7).
- [failed] A half-line decoupling (choose $m=\psi(0)$ and split at $0$) is false (§5.1). The crude bound $D_m(m+y)\le K_p|y|^p$ loses
  at first order ($K_p\approx1+0.53\delta$ versus $1+0.36\delta$; §5.2).
- Remaining: $p_0=2-10^{-6}$ is far from the numerical threshold $p_*\approx1.1156$ (§7); the cube problem needs a mixed
  cube–Gaussian Pólya–Szegő inequality and more (§8).

## 1. Step 1: reduction to $n=1$ and nondecreasing functions [proved]

### 1.1 The rearrangement
For a Borel $u:\mathbb R^n\to\mathbb R$ let $\mu_u(t)=\gamma_n(u>t)$ (nonincreasing, right-continuous, limits $1$ at $-\infty$ and $0$ at
$+\infty$) and define
$$u^\sharp(s)=\inf\{t\in\mathbb R:\ \mu_u(t)\le 1-\Phi(s)\}\qquad(s\in\mathbb R).$$
Since $0<1-\Phi(s)<1$, $u^\sharp(s)$ is finite; $u^\sharp$ is nondecreasing. By right-continuity of $\mu_u$, the set
$\{t:\mu_u(t)\le c\}$ is a closed half-line $[t_c,\infty)$, so $u^\sharp(s)>t\iff\mu_u(t)>1-\Phi(s)$, i.e.
$$\{u^\sharp>t\}=\{s:\ \Phi(s)>1-\mu_u(t)\},\qquad \gamma_1(u^\sharp>t)=\mu_u(t)\quad(t\in\mathbb R).\tag{1.1}$$
Equivalently $u^\sharp=F_u^{-1}\circ\Phi$ with $F_u(t)=\gamma_n(u\le t)$ and $F_u^{-1}(\theta)=\inf\{t:F_u(t)\ge\theta\}$ the quantile
function of the law $\nu_u=u_\#\gamma_n$.

**Lemma 1.1 (equimeasurability) [proved].** $u^\sharp_\#\gamma_1=u_\#\gamma_n$. Hence $\int F(u^\sharp)d\gamma_1=\int F(u)d\gamma_n$ for
every Borel $F\ge0$, and for $u\in L^p(\gamma_n)$: $\int|u^\sharp|^p=\int|u|^p$, $\int u^\sharp=\int u$, $\mathrm{Ent}_p(u^\sharp)=\mathrm{Ent}_p(u)$.
*Proof.* (1.1): the two laws have the same distribution function. $\square$

This is why the left side of (G) is rearrangement-invariant: it is a functional of the law of $\varphi$ only. No sign condition is
needed: every superlevel set $\{u>t\}$, $t\in\mathbb R$, is replaced by a half-line of the same Gaussian measure, so sign-changing
functions are rearranged directly (unlike Schwarz symmetrization, which rearranges $|u|$).

### 1.2 Cited tools (exact statements)
- **(GI) Gaussian isoperimetry, enlargement form** (Borell, Invent. Math. 30 (1975) 207–216; Sudakov–Tsirel'son, Zap. Nauchn. Sem.
  LOMI 41 (1974) 14–24; see Ledoux, *Isoperimetry and Gaussian analysis*, LNM 1648 (1996)). For every Borel $A\subseteq\mathbb R^n$ with
  $\gamma_n(A)>0$ and every $r>0$, with $A_r=\{x:\mathrm{dist}(x,A)\le r\}$: $\ \gamma_n(A_r)\ge\Phi\big(\Phi^{-1}(\gamma_n(A))+r\big)$.
- **(CA) Coarea formula** (Federer, *Geometric Measure Theory* (1969) 3.2.12; Evans–Gariepy, *Measure theory and fine properties of
  functions*, Thm. 3.11). For Lipschitz $u:\mathbb R^n\to\mathbb R$ and Borel $f\ge0$:
  $\int_{\mathbb R^n}f|\nabla u|\,dx=\int_{\mathbb R}\int_{u^{-1}(t)}f\,d\mathcal H^{n-1}\,dt$. For $n=1$ this is the area formula
  $\int f|v'|\,ds=\int\sum_{s\in v^{-1}(t)}f(s)\,dt$ (Evans–Gariepy Thm. 3.9), and it gives $|v(N)|\le\int_N|v'|$ for Borel $N$.
- **(S) Sard's theorem** for $u\in C^\infty(\mathbb R^n,\mathbb R)$: the set of critical values has Lebesgue measure $0$.
- **(T) Tubular neighbourhood theorem** for a compact $C^\infty$ hypersurface $\Sigma=\partial E$, $E$ open: for small $r$ the map
  $(y,\tau)\mapsto y+\tau\nu(y)$ ($\nu$ the outer unit normal) is a diffeomorphism of $\Sigma\times(0,r]$ onto
  $\{x\notin\bar E:\mathrm{dist}(x,\Sigma)\le r\}$ with Jacobian $1+O(\tau)$ uniformly on $\Sigma$.
- **(W) Optimality of the quantile coupling** (e.g. Villani, *Topics in Optimal Transportation* (2003), Thm. 2.18 and Rem. 2.19):
  for probability measures $\nu,\nu'$ on $\mathbb R$ with finite $p$-th moments ($p\ge1$),
  $\int_0^1|F_\nu^{-1}(\theta)-F_{\nu'}^{-1}(\theta)|^pd\theta=\min_{\pi\in\Pi(\nu,\nu')}\int|x-y|^pd\pi$.

### 1.3 Lipschitz functions
**Lemma 1.2 [proved].** If $u$ is $L$-Lipschitz on $\mathbb R^n$, then $u^\sharp$ is $L$-Lipschitz on $\mathbb R$.
*Proof.* Let $t\in\mathbb R$ with $\mu_u(t)>0$ and $r>0$. If $\mathrm{dist}(x,\{u>t\})\le r$, pick $y_j$ with $u(y_j)>t$ and
$|x-y_j|\to\mathrm{dist}(x,\{u>t\})$; then $u(x)\ge u(y_j)-L|x-y_j|$, so $u(x)\ge t-Lr$. By (GI),
$\gamma_n(u\ge t-Lr)\ge\Phi(\Phi^{-1}(\mu_u(t))+r)$. Now fix $s$ and $t<u^\sharp(s)$. Then $\mu_u(t)>1-\Phi(s)$, i.e.
$\Phi^{-1}(\mu_u(t))>-s$, so $\gamma_n(u\ge t-Lr)>\Phi(r-s)=1-\Phi(s-r)$. Since $\gamma_n(u\ge t-Lr)=\lim_{\eta\downarrow0}\mu_u(t-Lr-\eta)$
and $\mu_u$ is monotone, $\mu_u(t-Lr-\eta)>1-\Phi(s-r)$ for all small $\eta>0$, i.e. $u^\sharp(s-r)>t-Lr-\eta$. Hence
$u^\sharp(s-r)\ge u^\sharp(s)-Lr$; with monotonicity, $|u^\sharp(s)-u^\sharp(s')|\le L|s-s'|$. $\square$

### 1.4 Pólya–Szegő for smooth compactly supported functions
**Lemma 1.3 [proved].** Let $u\in C_c^\infty(\mathbb R^n)$ and $1\le p<\infty$. Then
$\int_{\mathbb R}|(u^\sharp)'|^pd\gamma_1\le\int_{\mathbb R^n}|\nabla u|^pd\gamma_n$.

*Proof.* Write $\mu=\mu_u$, $v=u^\sharp$ ($L$-Lipschitz by Lemma 1.2), $U=\{\nabla u\ne0\}$ (open). Let $J=\{t:0<\mu(t)<1\}$, an interval.

*(a) Level sets of $u$.* Let $\mathcal T$ be the set of $t\in J\setminus\{0\}$ that are regular values of $u$ and at which $\mu$ is
differentiable; $J\setminus\mathcal T$ is null by (S) and Lebesgue's theorem on monotone functions. For $t\in\mathcal T$,
$\Sigma_t=u^{-1}(t)$ is a compact $C^\infty$ hypersurface ($t\ne0$ and $u$ has compact support), $\Sigma_t\subseteq U$,
$E_t=\{u>t\}$ is open with $\partial E_t=\Sigma_t$ (at $x\in\Sigma_t$, $\nabla u(x)\ne0$), and $\Sigma_t\ne\emptyset$ (as
$0<\gamma_n(E_t)<1$ and $\mathbb R^n$ is connected), so $\mathcal H^{n-1}(\Sigma_t)>0$. Put
$P(t)=\int_{\Sigma_t}\phi_n\,d\mathcal H^{n-1}$ and $m(t)=\int_{\Sigma_t}\phi_n|\nabla u|^{-1}d\mathcal H^{n-1}\in(0,\infty)$.

*(b) $-\mu'\ge m$ a.e.* For $a<b$, (CA) with $f=\phi_n|\nabla u|^{-1}\mathbf 1_{U\cap\{a<u\le b\}}$ gives
$\mu(a)-\mu(b)\ge\gamma_n(U\cap\{a<u\le b\})=\int_a^b\int_{u^{-1}(t)\cap U}\phi_n|\nabla u|^{-1}d\mathcal H^{n-1}dt$. So
$t\mapsto-\mu(t)-\int_{t_0}^t(\cdots)$ is nondecreasing and $-\mu'(t)\ge m(t)$ for a.e. $t\in\mathcal T$.

*(c) Isoperimetry on level sets: $P(t)\ge I(\mu(t))$ for $t\in\mathcal T$.* By (T) and continuity of $\phi_n$,
$\gamma_n((E_t)_r)-\gamma_n(E_t)=\gamma_n(\{x\notin\bar E_t:\mathrm{dist}(x,\Sigma_t)\le r\})=rP(t)+o(r)$ (note $\gamma_n(\Sigma_t)=0$ and
$\mathrm{dist}(x,E_t)=\mathrm{dist}(x,\Sigma_t)$ for $x\notin\bar E_t$). By (GI), $\gamma_n((E_t)_r)\ge\Phi(\Phi^{-1}(\mu(t))+r)
=\mu(t)+rI(\mu(t))+o(r)$. Divide by $r\downarrow0$.

*(d) Hölder on level sets.* For $p>1$ and $t\in\mathcal T$, Hölder with exponents $p'$ and $p$ for the measure $\phi_n\mathcal H^{n-1}$
on $\Sigma_t$ applied to $1=|\nabla u|^{-1/p'}\cdot|\nabla u|^{1/p'}$ gives $P(t)\le m(t)^{1/p'}(\int_{\Sigma_t}|\nabla u|^{p-1}\phi_n)^{1/p}$, so
with (b), (c): for a.e. $t\in J$,
$$\int_{\Sigma_t}|\nabla u|^{p-1}\phi_n\,d\mathcal H^{n-1}\ \ge\ \frac{P(t)^p}{m(t)^{p-1}}\ \ge\ \frac{I(\mu(t))^p}{(-\mu'(t))^{p-1}}\tag{1.2}$$
(for $p=1$ (1.2) is (c)). By (CA) with $f=|\nabla u|^{p-1}\phi_n\mathbf 1_U$,
$$\int|\nabla u|^pd\gamma_n\ \ge\ \int_U|\nabla u|^p\phi_n\,dx=\int_{\mathbb R}\int_{u^{-1}(t)\cap U}|\nabla u|^{p-1}\phi_n\,d\mathcal H^{n-1}dt
\ \ge\ \int_J\frac{I(\mu(t))^p}{(-\mu'(t))^{p-1}}\,dt .\tag{1.3}$$

*(e) The same integral for $v$.* Let $D$ be the set where $v$ is differentiable (full measure). By (CA) for $n=1$ with
$f=|v'|^{p-1}\phi\mathbf 1_D$: $\int|v'|^pd\gamma_1=\int_{\mathbb R}\sum_{s\in v^{-1}(t)}f(s)\,dt$. Discard the null set of $t$ consisting
of the countably many plateau values, $v(\mathbb R\setminus D)$, and $v(\{s\in D:v'(s)=0\})$ (null by $|v(N)|\le\int_N|v'|$). For the
remaining $t$ in the range of $v$, $v^{-1}(t)=\{s_t\}$ with $s_t\in D$, $v'(s_t)>0$, and $\{v>t\}=(s_t,\infty)$, so
$\mu(t)=1-\Phi(s_t)$ by (1.1) and $I(\mu(t))=\phi(s_t)$. Moreover $\mu$ is differentiable at $t$ with $\mu'(t)=-\phi(s_t)/v'(s_t)$: with
$\sigma(\tau)=\sup\{s:v(s)\le\tau\}$ one has $\mu(\tau)=1-\Phi(\sigma(\tau))$, $v(\sigma(\tau))=\tau$, $\sigma(\tau)\to s_t$ as $\tau\to t$
(monotonicity and $v^{-1}(t)=\{s_t\}$), and $(\sigma(\tau)-s_t)/(\tau-t)=(\sigma(\tau)-s_t)/(v(\sigma(\tau))-v(s_t))\to1/v'(s_t)$. Hence
$f(s_t)=v'(s_t)^{p-1}\phi(s_t)=I(\mu(t))^p/(-\mu'(t))^{p-1}$, and since the range of $v$ is $J$ up to endpoints,
$\int|v'|^pd\gamma_1=\int_J I(\mu)^p(-\mu')^{1-p}dt$. With (1.3) this proves the lemma. $\square$

### 1.5 Density and the general case
**Lemma 1.4 (nonexpansivity) [proved].** For $u,w\in L^p(\gamma_n)$, $p\ge1$: $\|u^\sharp-w^\sharp\|_{L^p(\gamma_1)}\le\|u-w\|_{L^p(\gamma_n)}$.
*Proof.* $u^\sharp=F_u^{-1}\circ\Phi$ and $\Phi_\#\gamma_1$ is uniform on $(0,1)$, so
$\|u^\sharp-w^\sharp\|_p^p=\int_0^1|F_u^{-1}-F_w^{-1}|^pd\theta$, which by (W) is $\le\int|x-y|^pd\pi$ for the coupling
$\pi=(u,w)_\#\gamma_n$ of $\nu_u,\nu_w$, i.e. $\le\|u-w\|_p^p$. $\square$

**Lemma 1.5 (density) [proved, standard].** $C_c^\infty(\mathbb R^n)$ is dense in $W^{1,p}(\gamma_n)$, $1\le p<\infty$.
*Proof.* Let $\chi\in C_c^\infty$, $0\le\chi\le1$, $\chi=1$ on $B_1$, $\mathrm{supp}\chi\subseteq B_2$, $|\nabla\chi|\le2$, $\chi_R=\chi(\cdot/R)$.
Then $u\chi_R\to u$ in $L^p(\gamma_n)$ and $\nabla(u\chi_R)-\nabla u=(\chi_R-1)\nabla u+u\nabla\chi_R\to0$ in $L^p(\gamma_n)$ (dominated
convergence; $\|u\nabla\chi_R\|_p\le\frac2R\|u\|_p$). For fixed $R$, $u\chi_R\in W^{1,p}(dx)$ has support in $B_{2R}$, where $\phi_n$ is
bounded above and below; standard mollification converges in $W^{1,p}(B_{2R+1},dx)$, hence in $W^{1,p}(\gamma_n)$. $\square$

**Theorem 1 [proved].** Let $1<p<\infty$ and $u\in W^{1,p}(\gamma_n)$. Then $u^\sharp$ is nondecreasing, $u^\sharp\in W^{1,p}(\gamma_1)$,
$u^\sharp_\#\gamma_1=u_\#\gamma_n$ and $\int|(u^\sharp)'|^pd\gamma_1\le\int|\nabla u|^pd\gamma_n$. Consequently
$\inf\{\int|\nabla u|^pd\gamma_n/\mathrm{Ent}_p(u)\}$ over non-constant $u\in W^{1,p}(\gamma_n)$ equals the same infimum over
non-constant nondecreasing $\psi\in W^{1,p}(\gamma_1)$, for every $n$; in particular $\kappa^G_p$ of `main.tex` line 98 does not depend
on $n$, and (G) for all $n$ follows from (G) for $n=1$.

*Proof.* Take $u_k\in C_c^\infty$ with $u_k\to u$ in $W^{1,p}(\gamma_n)$ (Lemma 1.5). By Lemma 1.4, $u_k^\sharp\to u^\sharp$ in
$L^p(\gamma_1)$; by Lemmas 1.2 and 1.3, $u_k^\sharp$ is Lipschitz and $\|(u_k^\sharp)'\|_{L^p(\gamma_1)}\le\|\nabla u_k\|_{L^p(\gamma_n)}$, which
is bounded. Since $L^p(\gamma_1)$ is reflexive, a subsequence has $(u_k^\sharp)'\rightharpoonup w$ weakly in $L^p(\gamma_1)$. For
$\eta\in C_c^\infty(\mathbb R)$, $\eta/\phi$ and $\eta'/\phi$ lie in $L^{p'}(\gamma_1)$, so
$\int u^\sharp\eta'\,dx=\lim\int u_k^\sharp\eta'\,dx=-\lim\int(u_k^\sharp)'\eta\,dx=-\int w\eta\,dx$: $(u^\sharp)'=w$ in
$\mathcal D'$, $u^\sharp\in W^{1,1}_{\rm loc}$, and $\|w\|_{L^p(\gamma_1)}\le\liminf\|(u_k^\sharp)'\|\le\|\nabla u\|_{L^p(\gamma_n)}$.
Equimeasurability is Lemma 1.1. For the consequence: $\mathrm{Ent}_p(u)=\mathrm{Ent}_p(u^\sharp)$, $u^\sharp$ is non-constant iff $u$ is, and
the gradient side does not increase; conversely a function of $x_1$ alone has the same ratio in every dimension. $\square$

Remarks. (1) Hypotheses used: (GI) for the open sets $\{u>t\}$ of a continuous $u$; (CA) for Lipschitz maps; (S) for $C^\infty$ maps;
(T) for compact smooth hypersurfaces; (W) on $\mathbb R$. The power $s^p$ enters only through Hölder's inequality in (d) (for a
general convex Young function one would use Jensen instead; not needed here). (2) Ehrhard's papers (Math. Scand. 53 (1983);
Ann. Sci. ÉNS 17 (1984)) contain Gaussian Pólya–Szegő principles. We did not rely on them because we could not check their exact
hypotheses here. The proof above is self-contained given (GI), (CA), (S), (T), (W).

## 2. Step 2, part I: explicit one-dimensional lemmas [proved]

From now on $n=1$. By Lemma 1.5 ($n=1$) and the continuity of $\Phi_p$ on $W^{1,p}(\gamma_1)$ (each of $\int|\psi'|^p$, $\int|\psi|^p$,
$\int\psi$ is continuous), it suffices to prove $\Phi_p(\psi)\ge0$ for $\psi\in C_c^\infty(\mathbb R)$. Monotonicity of $\psi$ is not
used in Step 2. For such $\psi$ put
$$a=\mathbb E\psi,\qquad b=\mathbb E\psi'=\mathbb E[Z\psi],\qquad g=\psi-a-bZ,\qquad\text{so}\quad \mathbb Eg=\mathbb Eg'=\mathbb E[Zg]=0 .$$
Notation: $Q_p(v)=|1+v|^p-1-pv\ge0$, and for $m\in\mathbb R$, $D_m(y)=|y|^p-|m|^p-p|m|^{p-2}m(y-m)\ge0$ ($D_0(y)=|y|^p$). Since
$\mathbb E\psi=a$: $\ \mathrm{Ent}_p(\psi)=\mathbb E D_a(\psi)$ (exact).

### 2.1 Three elementary inequalities ($1<q\le2$, $t\in\mathbb R$)
**(E1) [proved]** $|1+t|^q\le1+qt+2^{2-q}|t|^q$. Hence $D_m(m+y)\le2^{2-q}|y|^q$ for all $m,y$.
*Proof.* Let $f(t)$ = RHS − LHS. For $t\ge0$: $f(0)=0$ and $f'(t)=q(1+2^{2-q}t^{q-1}-(1+t)^{q-1})\ge0$ by subadditivity of $s^{q-1}$.
For $t=-s<0$ let $k(s)=f(-s)$. On $(0,1)$: $k(0)=0$, $k'(0^+)=0$, $k''(s)=q(q-1)[(s/2)^{q-2}-(1-s)^{q-2}]$ is $\ge0$ on $(0,2/3]$ and
$\le0$ on $[2/3,1)$; so $k\ge0$ on $(0,2/3]$ (convex, tangent $0$ at $0$) and $k\ge\min(k(2/3),k(1))\ge0$ on $[2/3,1]$, as
$k(1)=1-q+2^{2-q}\ge2-q$. On $[1,\infty)$: $k(s)=1-qs+2^{2-q}s^q-(s-1)^q$, $k''=q(q-1)[(s/2)^{q-2}-(s-1)^{q-2}]$ is $\le0$ on $[1,2]$ and
$\ge0$ on $[2,\infty)$, $k'(2)=0$, $k(2)=4-2q\ge0$; so $k\ge k(2)\ge0$ on $[2,\infty)$ and $k\ge\min(k(1),k(2))\ge0$ on $[1,2]$. For
$m\ne0$, $D_m(m+y)=|m|^q[|1+y/m|^q-1-qy/m]\le2^{2-q}|y|^q$; for $m=0$ it is trivial. $\square$

**(E2) [proved]** $|1+t|^q\le1+qt+t^2$. Hence $D_w(w+y)\le|w|^{q-2}y^2$ for $w\ne0$.
*Proof.* With $s=1+t$ the claim is $s^2-|s|^q+(2-q)(1-s)\ge0$. If $s\le-1$: both parts are $\ge0$. If $s>1$:
$s^2-s^q=s^q(s^{2-q}-1)\ge(2-q)s^q\log s\ge(2-q)s\log s\ge(2-q)(s-1)$. If $|s|<1$ and $s\le\frac12$: $(2-q)(1-s)\ge\frac{2-q}2$, while
$\max_{0\le r\le1}(r^q-r^2)=r_*^2\frac{2-q}{q}$ with $r_*=(q/2)^{1/(2-q)}\le e^{-1/2}$, so it is $\le\frac{2-q}{e}$. If $\frac12<s<1$:
$s^q-s^2=s^2(s^{q-2}-1)\le s^2(2-q)s^{q-3}(1-s)\le(2-q)(1-s)$ (mean value theorem). The consequence follows by scaling as in (E1). $\square$

**(E3) [proved]** $Q_q(v)\ge\frac{q(q-1)}2\,v^2(1+|v|)^{q-2}$. Hence, with $c_q:=q(q-1)2^{q-3}$:
$Q_q(v)\ge c_q\min(v^2,|v|^q)$.
*Proof.* $Q_q(v)=q(q-1)\int_0^1(1-\tau)|1+\tau v|^{q-2}v^2d\tau$ and $|1+\tau v|\le1+|v|$, $q-2\le0$. For $|v|\le1$ use
$(1+|v|)^{q-2}\ge2^{q-2}$; for $|v|>1$ use $(1+|v|)^{q-2}\ge(2|v|)^{q-2}$. $\square$

[numerical] `code_B/check_lemmas2.py`: no violation of (E1)–(E3) on a grid of $q\in(1,2]$, $|t|\le10^4$ (relative slack
$\ge-3\cdot10^{-10}$ in double precision, $\ge-10^{-27}$ at 50 digits, i.e. round-off). The constant $2^{2-q}$ in (E1) is not sharp:
$\sup_t(|1+t|^q-1-qt)/|t|^q=1.0538$ ($q=1.9$; attained at $t\approx-4.85$) versus $2^{0.1}=1.0718$.

### 2.2 Tail and Poincaré-type bounds
**Lemma T (Gaussian Hardy inequality) [proved].** Let $q\ge1$, $R>0$, $F$ locally absolutely continuous on $[R,\infty)$, $F(R)=0$. Then
$\int_R^\infty|F|^q\phi\le(q/R)^q\int_R^\infty|F'|^q\phi$. Moreover, for $R\ge\sqrt2$ and $q\in(1,2]$, every locally AC $u$ satisfies
$$|u(R)-u(0)|^q\le(2(q-1))^{q-1}R^{1-q}\phi(R)^{-1}\int_0^R|u'|^q\phi,\qquad\text{hence}\qquad
|u(R)-u(0)|^q\,\bar\Phi(R)\le2R^{-q}\int_0^R|u'|^q\phi$$
(using $\bar\Phi(R)\le\phi(R)/R$ and $(2(q-1))^{q-1}\le2$). The same holds with base point $1$ instead of $0$ (the integral over $[1,R]$
is bounded by the one over $[0,R]$), and symmetrically on the negative half-line.
*Proof.* Assume the right side finite. For $M>R$, since $\phi'=-x\phi$ and $F(R)=0$:
$\int_R^M|F|^q\phi\le\frac1R\int_R^M|F|^qx\phi=\frac1R\big[-|F|^q\phi\big]_R^M+\frac qR\int_R^M|F|^{q-1}\mathrm{sgn}(F)F'\phi
\le\frac qR\big(\int_R^M|F|^q\phi\big)^{1-1/q}\big(\int_R^M|F'|^q\phi\big)^{1/q}$ (for $q=1$ read the last factor directly). Divide and
let $M\to\infty$. For the second claim, Hölder gives $|u(R)-u(0)|^q\le\int_0^R|u'|^q\phi\cdot(\int_0^R\phi^{-1/(q-1)})^{q-1}$, and
$\int_0^R\phi^{-r}=\sqrt{2\pi}^{\,r}\int_0^Re^{rx^2/2}dx\le\sqrt{2\pi}^{\,r}\frac{2}{rR}e^{rR^2/2}$ for $rR^2\ge2$ (since
$\frac{d}{dx}\frac{e^{rx^2/2}}{rx}=e^{rx^2/2}(1-\frac1{rx^2})\ge\frac12e^{rx^2/2}$ for $rx^2\ge2$, and the part $x\le\sqrt{2/r}$ is
handled by the same bound because the integrand is increasing). With $r=\frac1{q-1}\ge1$ this is
$\le(2\pi)^{r/2}\frac{2(q-1)}Re^{rR^2/2}$, and raising to the power $q-1$ gives $\phi(R)^{-1}(2(q-1)/R)^{q-1}$. $\square$

**Mills ratio fact [proved].** $\bar\Phi(r)\le\sqrt{\pi/2}\,\phi(r)$ for $r\ge0$: $\frac{d}{dr}\frac{\bar\Phi}{\phi}=-1+\frac{r\bar\Phi(r)}{\phi(r)}<0$
because $r\bar\Phi(r)<\int_r^\infty x\phi=\phi(r)$; and $\bar\Phi(0)/\phi(0)=\sqrt{\pi/2}$. Consequently, for locally AC $u$ with
$u'\in L^1(\gamma)$, by Tonelli: $\mathbb E|u-u(0)|\le\int_{\mathbb R}|u'(y)|\bar\Phi(|y|)dy\le\sqrt{\pi/2}\,\mathbb E|u'|$. (2.1)

**Lemma P ($L^q$ Poincaré on $\{1,x\}^\perp$) [proved].** For $1\le q\le2$ and locally AC $g$ with $g'\in L^q(\gamma)$, $\mathbb Eg=0$,
$\mathbb Eg'=0$:
$$\mathbb E|g|^q\le C^\perp_q\,\mathbb E|g'|^q,\qquad C^\perp_q=(4\sqrt{\pi/2})^{2-q}\,2^{1-q}=\tfrac12\,(8\sqrt{\pi/2})^{2-q}=\tfrac12(10.027)^{2-q}.$$
*Proof.* For complex $v\in L^1(\gamma)$ let $H_v(x)=\int_0^x(v-\mathbb Ev)$ and $Sv=H_v-\mathbb EH_v$ (well defined by (2.1)). Then:
(i) $\|Sv\|_1\le2\mathbb E|H_v|\le2\sqrt{\pi/2}\,\|v-\mathbb Ev\|_1\le4\sqrt{\pi/2}\,\|v\|_1$ by (2.1).
(ii) For real $v\in L^2(\gamma)$, $G=Sv$ is locally AC with $G'=v-\mathbb Ev\in L^2$, $G\in L^2(\gamma)$ (Lemma T on the tails),
$\mathbb EG=0$ and $\mathbb E[ZG]=\mathbb EG'=0$ (Gaussian integration by parts in $W^{1,2}(\gamma)$). In the Hermite expansion
$G=\sum_kc_kh_k$ one has $c_0=c_1=0$ and $\mathbb EG'^2=\sum_kkc_k^2$, so $\|G\|_2^2\le\frac12\|G'\|_2^2\le\frac12\|v\|_2^2$; the same
bound holds for complex $v$ (real and imaginary parts separately).
(iii) Riesz–Thorin (e.g. Grafakos, *Classical Fourier Analysis*, Thm. 1.3.4) on the probability space $(\mathbb R,\gamma)$, applied on
simple functions and extended by density (as $S$ is $L^1$-bounded), with $\frac1q=\frac{1-\vartheta}1+\frac\vartheta2$:
$\|S\|_{q\to q}\le(4\sqrt{\pi/2})^{\frac{2-q}q}\,2^{-\frac{q-1}q}$.
(iv) For $g$ as in the lemma, $g=g(0)+H_{g'}$ (as $\mathbb Eg'=0$), so $g=Sg'$ since $\mathbb Eg=0$. $\square$

### 2.3 The case $\mathbb E\psi'=0$, explicit
**Lemma 2.4 [proved].** If $\psi\in W^{1,p}(\gamma_1)$, $1<p\le2$, and $\mathbb E\psi'=0$, then
$\mathrm{Ent}_p(\psi)\le2^{2-p}C^\perp_p\,\mathbb E|\psi'|^p=\frac12(16\sqrt{\pi/2})^{2-p}\,\mathbb E|\psi'|^p=\frac12(20.053)^{\delta}\,\mathbb E|\psi'|^p$.
In particular $\Phi_p(\psi)\ge0$ whenever $\delta\le\log2/\log(16\sqrt{\pi/2})=0.2312$, i.e. for all $p\in[1.769,2]$.
*Proof.* $\mathrm{Ent}_p(\psi)=\mathbb ED_a(\psi)\le2^{2-p}\mathbb E|\psi-a|^p$ by (E1), and Lemma P applies to $g=\psi-a$. $\square$

### 2.4 Large perturbations, explicit
In the remaining case $b\ne0$, by homogeneity and evenness of $\Phi_p$ we may assume $b=1$, i.e.
$$\psi=a+Z+g,\qquad \mathbb Eg=\mathbb Eg'=0,\qquad \varepsilon:=\mathbb E|\psi'|^p-1=\mathbb E Q_p(g')\ \ge0 .\tag{2.2}$$

**Lemma 2.5 [proved].** In the setting (2.2) with $1<p\le2$:
$\mathrm{Ent}_p(\psi)\le2^{2-p}\big(\|Z\|_p+(C_p^\perp)^{1/p}(1+(1+\varepsilon)^{1/p})\big)^p$. If $\delta\le0.1$ and $\varepsilon\ge110$ then
$\mathrm{Ent}_p(\psi)<1+\varepsilon=\mathbb E|\psi'|^p$; if $\delta\le0.1$ and $\varepsilon\ge399$ then $\mathrm{Ent}_p(\psi)\le0.85\,\mathbb E|\psi'|^p$.
*Proof.* $\mathrm{Ent}_p(\psi)=\mathbb ED_a(a+Z+g)\le2^{2-p}\|Z+g\|_p^p$ by (E1); $\|g\|_p\le(C^\perp_p)^{1/p}\|g'\|_p$ by Lemma P;
$\|g'\|_p=\|\psi'-1\|_p\le(1+\varepsilon)^{1/p}+1$. For $\delta\le0.1$: $\|Z\|_p\le1$, $C^\perp_p\le\frac12 10.027^{0.1}=0.6297$,
$\kappa:=(C^\perp_p)^{1/p}\le0.6297^{1/2}=0.7935$, $2^{\delta/p}\le2^{0.1/1.9}=1.0372$. With $x=(1+\varepsilon)^{1/p}\ge(1+\varepsilon)^{1/2}$:
$\mathrm{Ent}_p^{1/p}\le1.0372(1.7935+0.7935x)$, which is $<x$ once $x>1.8602/0.1770=10.51$, e.g. if $1+\varepsilon\ge111$; and it is
$\le0.916x$ once $x\ge20$, giving $\mathrm{Ent}_p\le0.916^{1.9}x^p\le0.85(1+\varepsilon)$ if $1+\varepsilon\ge400$. $\square$

Also, from (E3) (with $c_p=p(p-1)2^{p-3}$, $c_p\ge0.797$ for $p\ge1.9$), splitting at $|g'|=1$:
$$\mathbb E|g'|^p\le(\varepsilon/c_p)^{p/2}+\varepsilon/c_p,\qquad\text{so}\qquad \|g'\|_p\le C_1\sqrt\varepsilon\ \text{ if }\varepsilon\le E,\quad
C_1=C_1(E):=c_p^{-1/2}+c_p^{-1/p}E^{1/p-1/2}. \tag{2.3}$$

### 2.5 The main term, explicit
**Lemma 2.6 [proved].** For $a\in\mathbb R$ let $A_p(a):=\Phi_p(a+Z)=1+|a|^p-\mathbb E|a+Z|^p$. For $p\in[1.9,2)$ and all $a$:
$A_p(a)\ge c_A\,\delta$ with $c_A=0.0228$. (True value: $\min_aA_p(a)=A_p(0)=1-\mathbb E|Z|^p\approx0.36\,\delta$ [numerical].)
*Proof.* Put $\beta=p/2\in(0,1)$, $S=(a+Z)^2$, $\bar s=\mathbb ES=1+a^2$. Then $A_p(a)=B_1+B_2$ with $B_1=1+|a|^p-\bar s^\beta$ and
$B_2=\bar s^\beta-\mathbb ES^\beta$. *Bound on $B_2$:* for $f(s)=s^\beta$,
$f(\bar s)+f'(\bar s)(s-\bar s)-f(s)=\beta(1-\beta)\int_{[s,\bar s]}|r-s|r^{\beta-2}dr\ge\frac{\beta(1-\beta)}2(s-\bar s)^2\max(s,\bar s)^{\beta-2}\ge0$.
Taking expectations and keeping only $\{|Z|\le1\}$, where $S\le(1+|a|)^2\le2\bar s$:
$B_2\ge\frac{\beta(1-\beta)}2(2\bar s)^{\beta-2}\mathbb E[(S-\bar s)^2;|Z|\le1]$. Since $S-\bar s=(Z^2-1)+2aZ$ and the cross term is odd,
$\mathbb E[(S-\bar s)^2;|Z|\le1]=\kappa_0+4a^2\kappa_2$ with $\kappa_2=\mathbb E[Z^2;|Z|\le1]=2\Phi(1)-1-2\phi(1)=0.198748$ and
$\kappa_0=\mathbb E[(1-Z^2)^2;|Z|\le1]=2\kappa_2=0.397496$; so it is $\ge\kappa_0\bar s$. As $\beta(1-\beta)=p\delta/4$:
$B_2\ge\frac{p\,\delta\,\kappa_0}{2^{4+\delta/2}}(1+a^2)^{-\delta/2}$. *Bound on $B_1$:* $B_1\ge0$, and for $a\ne0$,
$(1+a^2)^\beta-|a|^{2\beta}\le\beta|a|^{2\beta-2}$, so $B_1\ge1-\frac p2|a|^{-\delta}$.
If $(1+a^2)^{\delta/2}\le2$: $A_p\ge B_2\ge\frac{p\kappa_0}{2^{5+\delta/2}}\delta\ge\frac{1.9\cdot0.397496}{2^{5.05}}\delta\ge0.0228\,\delta$. Otherwise
$1+a^2>4^{1/\delta}\ge4^{10}$, so $a^2\ge(1+a^2)/2$ and $|a|^\delta\ge((1+a^2)/2)^{\delta/2}>2^{1-\delta/2}$. Hence
$\frac p2|a|^{-\delta}<\frac p4\,2^{\delta/2}\le\frac12\,2^{0.05}<0.518$ and $A_p\ge B_1>0.48>0.0228\,\delta$. $\square$

[numerical] `code_B/check_lemmas.py`: $\min_aA_p(a)/\delta=0.3630,\,0.3557,\,0.3468$ for $p=1.99,1.95,1.9$, attained at $a=0$.

### 2.6 The linear term, explicit
**Lemma 2.7 [proved].** Let $0<\delta\le\frac12$, $a\in\mathbb R$, $w=a+Z$, $F(y)=|y|^{-\delta}y$ ($=|y|^{p-2}y$). For every
$g\in L^p(\gamma)$ with $\mathbb Eg=\mathbb E[Zg]=0$:
$$|\mathbb E[F(w)\,g]|\le13\,\delta\,\|1+Z^2\|_{p'}\,\|g\|_p\le45.1\,\delta\,\|g\|_p .$$
*Proof.* For any $\alpha,\beta$, $\mathbb E[F(w)g]=\mathbb E[\theta g]$ with $\theta(z)=F(a+z)-\alpha-\beta z$. Claim: with
$(\alpha,\beta)=(a,1)$ if $|a|\le2$ and $(\alpha,\beta)=(F(a),F'(a))$ if $|a|>2$, $|\theta(z)|\le13\delta(1+z^2)$. Then Hölder and
$\|1+Z^2\|_{p'}\le\|1+Z^2\|_3\le1+15^{1/3}=3.467$ ($p'\le3$ for $p\ge\frac32$) give the result.
*Case $|a|\le2$:* $\theta=F(y)-y$, $y=a+z$. For $|y|\ge1$: $|y|-|y|^{1-\delta}=|y|(1-|y|^{-\delta})\le\delta|y|\log|y|\le\delta y^2$. For
$0<|y|<1$: $|y|^{1-\delta}-|y|\le\delta|y|^{1-\delta}\log\frac1{|y|}\le\frac{\delta}{e(1-\delta)}<\delta$ (using $e^x-1\le xe^x$). So
$|\theta|\le\delta(1+y^2)\le\delta(9+2z^2)\le9\delta(1+z^2)$.
*Case $|a|>2$:* $\theta(z)=(1-\delta)\int_0^z(|a+r|^{-\delta}-|a|^{-\delta})dr$. If $|z|\le|a|/2$: for $|r|\le|z|$, by the mean value
theorem $||a+r|^{-\delta}-|a|^{-\delta}|\le\delta(|a|/2)^{-1-\delta}|r|\le\delta|r|$, so $|\theta|\le\delta z^2/2$. If $|z|>|a|/2$ (so $|z|>1$): the
segment between $a$ and $a+z$ lies in $[-3|z|,3|z|]$; for $|y|\ge1$ on it, $||y|^{-\delta}-|a|^{-\delta}|\le\delta|\log|y|-\log|a||\le\delta\log(3|z|)$;
for $|y|<1$, $|y|^{-\delta}-|a|^{-\delta}\le\delta(\log\frac1{|y|}+\log|a|)|y|^{-\delta}$, whose integral over $(-1,1)$ is
$\le\delta(\frac2{(1-\delta)^2}+\frac{2\log(2|z|)}{1-\delta})\le\delta(8+4\log(2|z|))$. Hence
$|\theta|\le\delta(|z|\log(3|z|)+8+4\log(2|z|))\le\delta(z^2+4.1|z|+8)\le\delta(2z^2+12.21)\le13\delta(1+z^2)$. $\square$

[numerical] `code_B/check_lemmas.py`: $\max_{a,z}|\theta|/(\delta(1+z^2))\le1.84$ for $\delta\in\{0.5,0.2,0.1,0.01,0.001\}$ (claimed $\le13$).

### 2.7 The expansion identity
In the setting (2.2), with $w=a+Z$, the pointwise identity $|w+g|^p=|w|^p+pF(w)g+D_w(w+g)$ and $|\mathbb E\psi|=|a|$ give
$$\Phi_p(\psi)=A_p(a)+\varepsilon-p\,\mathbb E[F(w)g]-\mathbb ED_w(w+g).\tag{2.4}$$
All terms are finite for $\psi\in C_c^\infty$. The three explicit lemmas control $A_p$ from below ($\ge c_A\delta$), the linear term
($p|\mathbb E[F(w)g]|\le2\cdot45.1\,\delta\,(C^\perp_p)^{1/p}\|g'\|_p\le C_2\delta\sqrt\varepsilon$ by Lemma 2.7, Lemma P and (2.3)), and
$\varepsilon$ from above (Lemma 2.5). What remains is the quadratic remainder $\mathbb ED_w(w+g)$, which must be shown to be at most
$(1-c)\varepsilon$ in the regime $\delta\to0$, $\varepsilon\lesssim1$. This is §3.

## 3. Step 2, part II: the quadratic remainder by blow-up, and the 1D theorem

**Why there is no uniform pointwise argument.** At $p=2$, $D_w(w+g)=g^2$, $Q_2(v)=v^2$, and the claim
$\mathbb E g^2\le\frac12\mathbb Eg'^2$ is the Hermite gap on $\{1,x\}^\perp$. For $p<2$ the two sides have different growth:
$Q_p(v)\approx|v|^p$ for $|v|\gg1$ (a gradient spike of height $\lambda$ on an interval of length $\ell$ costs $\approx\ell\lambda^p$), while
$D_w(w+g)\le\min(|w|^{-\delta}g^2,2^\delta|g|^p)$ and $g$ integrates the spike. So no inequality of the form
$\mathbb ED_w(w+g)\le\theta\,\mathbb EQ_p(g')$ with $\theta<1$ follows from the $p=2$ case by a pointwise comparison; the region
$\{|g'|\gg1\}$ has to be shown to be negligible. In the limit $\delta\to0$ this is a compactness statement, proved next.

**Lemma 3.1 (blow-up) [proved].** Let $\delta_k\downarrow0$ with $\delta_k\le0.1$, $p_k=2-\delta_k$, $E\ge1$, $a_k\in\mathbb R$,
$w_k=a_k+Z$, and let $g_k$ be locally absolutely continuous with $g_k,g_k'\in L^{p_k}(\gamma)$, $\mathbb Eg_k=\mathbb Eg_k'=0$ and
$0<\varepsilon_k:=\mathbb EQ_{p_k}(g_k')\le E$. Then
$$\limsup_{k\to\infty}\ \varepsilon_k^{-1}\,\mathbb E D_{w_k}(w_k+g_k)\ \le\ \tfrac12 .$$

*Proof.* It suffices to show that every subsequence has a further subsequence along which the $\limsup$ is $\le\frac12$. Put
$h_k=g_k/\sqrt{\varepsilon_k}$, $q_k(v)=\varepsilon_k^{-1}Q_{p_k}(\sqrt{\varepsilon_k}\,v)$, so $\mathbb Eq_k(h_k')=1$, and write
$c_k=c_{p_k}\ge0.797$ (see (E3)).

*Step 1 (two-scale bounds).* By (E3), $q_k(v)\ge c_kv^2$ if $\sqrt{\varepsilon_k}|v|\le1$ and $q_k(v)\ge c_k\varepsilon_k^{-\delta_k/2}|v|^{p_k}$ if
$\sqrt{\varepsilon_k}|v|>1$. With $v_{1k}=h_k'\mathbf 1\{\sqrt{\varepsilon_k}|h_k'|\le1\}$ and $v_{2k}=h_k'-v_{1k}$:
$$\mathbb Ev_{1k}^2\le c_k^{-1},\qquad \varepsilon_k^{-\delta_k/2}\,\mathbb E|v_{2k}|^{p_k}\le c_k^{-1}.\tag{3.1}$$
Since $\varepsilon_k\le E$, $\mathbb E|h_k'|^{p_k}\le c_k^{-p_k/2}+c_k^{-1}E^{\delta_k/2}$, so $\sup_k\|h_k'\|_{L^{3/2}(\gamma)}<\infty$.

*Step 2 (compactness).* By (2.1) and $\mathbb Eh_k=0$, $|h_k(0)|\le\sqrt{\pi/2}\,\mathbb E|h_k'|$ is bounded. On $[-R,R]$,
$|h_k(x)-h_k(y)|\le|x-y|^{1/3}\phi(R)^{-2/3}\|h_k'\|_{L^{3/2}(\gamma)}$. By Arzelà–Ascoli, a diagonal argument and reflexivity of
$L^{3/2}(\gamma)$, along a subsequence $h_k\to h$ locally uniformly and $h_k'\rightharpoonup\eta$ weakly in $L^{3/2}(\gamma)$. Testing
against $\zeta\in C_c^\infty$ (with $\zeta/\phi\in L^3(\gamma)$) gives $h$ locally AC with $h'=\eta$.

*Step 3 (the limit).* (a) $\mathbb Eh'=\lim\mathbb Eh_k'=0$. (b) By Lemma T ($q=\frac32$, both claims) the tails
$\int_{|x|>R}|h_k|^{3/2}\phi$ tend to $0$ as $R\to\infty$ uniformly in $k$, so $\mathbb Eh=\lim\mathbb Eh_k=0$. (c) $\mathbb Eh'^2\le1$.
Let $\Psi_M(v)=v^2$ for $|v|\le M$ and $2M|v|-M^2$ otherwise (convex, $\Psi_M\le\min(v^2,2M|v|)$, $2M$-Lipschitz, $\Psi_M\uparrow v^2$). Fix
$M\ge1$, $\eta\in(0,1)$. By (E3), $\frac{2}{p_k(p_k-1)}q_k(v)\ge v^2(1+\sqrt{\varepsilon_k}|v|)^{-\delta_k}$. If
$(1+\sqrt{\varepsilon_k}|v|)^{\delta_k}\le1+\eta$, then $\Psi_M(v)\le v^2\le(1+\eta)v^2(1+\sqrt{\varepsilon_k}|v|)^{-\delta_k}$. Otherwise
$\sqrt{\varepsilon_k}|v|>\Lambda_k:=(1+\eta)^{1/\delta_k}-1\to\infty$; for $k$ large ($\Lambda_k\ge1$) then
$v^2(1+\sqrt{\varepsilon_k}|v|)^{-\delta_k}\ge|v|^{2-\delta_k}(2\sqrt E)^{-\delta_k}\ge2M|v|\ge\Psi_M(v)$, because
$|v|\ge\Lambda_k/\sqrt E\to\infty$. Hence for $k\ge k_0(M,\eta)$: $\Psi_M\le(1+\eta)\frac{2}{p_k(p_k-1)}q_k$ on $\mathbb R$. The functional
$v\mapsto\mathbb E\Psi_M(v)$ is convex and continuous on $L^1(\gamma)$, hence weakly lower semicontinuous, and $h_k'\rightharpoonup h'$ weakly
in $L^1(\gamma)$. So $\mathbb E\Psi_M(h')\le\liminf_k\mathbb E\Psi_M(h_k')\le(1+\eta)\lim_k\frac{2}{p_k(p_k-1)}=1+\eta$. Let $\eta\to0$,
$M\to\infty$. (d) Hence $h\in W^{1,2}(\gamma)$ (Lemma T with $q=2$ for the tails), $\mathbb Eh=0$, $\mathbb E[Zh]=\mathbb Eh'=0$, so the
Hermite gap gives $\mathbb Eh^2\le\frac12\mathbb Eh'^2\le\frac12$.

*Step 4 ($\limsup\mathbb E d_k\le\mathbb Eh^2$, where $d_k:=\varepsilon_k^{-1}D_{w_k}(w_k+\sqrt{\varepsilon_k}h_k)$).* By (E2) and (E1),
$$d_k\le\min\big(W_kh_k^2,\ K_k|h_k|^{p_k}\big),\qquad W_k=|w_k|^{-\delta_k},\quad K_k=2^{\delta_k}\varepsilon_k^{-\delta_k/2}.\tag{3.2}$$
We use $W_k\le1+(|w_k|^{-\delta_k}-1)_+$ and, uniformly in $a\in\mathbb R$ and in intervals $I$,
$\int_I(|a+x|^{-\delta}-1)_+dx\le\int_{-1}^1(|y|^{-\delta}-1)dy=\frac{2\delta}{1-\delta}$. (3.3)

*Local part.* For $R\ge1$: $\int_{-R}^Rd_k\phi\le\int_{-R}^Rh_k^2\phi+\sup_{[-R,R]}h_k^2\cdot\frac{2\delta_k}{1-\delta_k}\to\int_{-R}^Rh^2\phi$
(uniform convergence on $[-R,R]$).

*Tail part ($x>R\ge2$; $x<-R$ is symmetric).* For $x\ge1$ write $h_k(x)=A+B$ with $A=h_k(1)+H_{1k}(x)$, $B=H_{2k}(x)$,
$H_{ik}(x)=\int_1^xv_{ik}$. For reals $A,B$ and $W,K>0$: $\min(W(A+B)^2,K|A+B|^p)\le4WA^2+2^pK|B|^p$ (if $|B|\le|A|$ use the first
entry, otherwise the second). With $2^{p_k+\delta_k}=4$:
$$d_k\le8W_k\,G_k+4\varepsilon_k^{-\delta_k/2}|H_{2k}|^{p_k},\qquad G_k=h_k(1)^2+H_{1k}^2 .$$
(i) By Lemma T on $[R,\infty)$ (for $H_{2k}-H_{2k}(R)$), its second claim from base point $1$, and (3.1):
$\varepsilon_k^{-\delta_k/2}\int_R^\infty|H_{2k}|^{p_k}\phi\le2\varepsilon_k^{-\delta_k/2}\big[(2/R)^{3/2}+2R^{-3/2}\big]\int_1^\infty|v_{2k}|^{p_k}\phi
\le10R^{-3/2}c_k^{-1}$ (using $2^{p-1}\le2$, $(p/R)^{p}\le(2/R)^{3/2}$ and $R^{-p}\le R^{-3/2}$ for $R\ge2$).
(ii) In the same way $\int_R^\infty H_{1k}^2\phi\le2[(2/R)^2+2R^{-2}]\mathbb Ev_{1k}^2\le12R^{-2}c_k^{-1}$, and pointwise for $x\ge\sqrt2$,
$H_{1k}(x)^2\phi(x)\le\mathbb Ev_{1k}^2\,\phi(x)\int_0^x\phi^{-1}\le\frac{2}{x}c_k^{-1}$ (proof of Lemma T with $q=2$). With (3.3):
$\int_R^\infty W_kG_k\phi\le\int_R^\infty G_k\phi+\sup_{x\ge R}(G_k\phi)(x)\cdot\frac{2\delta_k}{1-\delta_k}
\le h_k(1)^2\bar\Phi(R)+\frac{12}{R^2c_k}+3\Big(h_k(1)^2\phi(R)+\frac{2}{Rc_k}\Big)$.
Since $h_k(1)$ is bounded, $\lim_{R\to\infty}\sup_k\int_{|x|>R}d_k\phi=0$.

Combining, $\limsup_k\mathbb Ed_k\le\mathbb Eh^2\le\frac12$ along the subsequence. As $\mathbb Ed_k=\varepsilon_k^{-1}\mathbb ED_{w_k}(w_k+g_k)$, the
lemma follows. $\square$

Where the gradient spikes went: they are the part $v_{2k}$ (where $\sqrt{\varepsilon_k}|h_k'|>1$). Their contribution to the right side
is controlled by $\varepsilon_k^{-\delta_k/2}\mathbb E|v_{2k}|^{p_k}\le c_k^{-1}$, and to the left side only through the cap
$K_k|h_k|^{p_k}$ in (3.2), which is the same scale. The tails are then small by the Gaussian Hardy inequality, and locally a spike
of bounded $L^{p}$-mass becomes, after the blow-up, a jump of the limit $h$, which is excluded by $\mathbb Eh'^2\le1$ (Step 3(c)). This
step is purely qualitative; it is the reason $\delta_0$ is not explicit.

**Theorem 2 [proved].** There is $\delta_0\in(0,0.1]$ such that for all $p\in[2-\delta_0,2)$ and all $\psi\in W^{1,p}(\gamma_1)$:
$\ \mathrm{Ent}_p(\psi)\le\big(1-\frac{c_A}8\,\delta\big)\,\mathbb E|\psi'|^p$, $c_A=0.0228$. In particular $\Phi_p(\psi)\ge0$, and
$(\kappa_p^G)^p\ge(1-0.00285\,\delta)^{-1}>1$ in the normalization of `main.tex` (eq:gauss, line 99).

*Proof.* By density (Lemma 1.5 with $n=1$) and continuity, it suffices to treat $\psi\in C_c^\infty(\mathbb R)$, $\psi$ non-constant.
Suppose the claim fails: there are $\delta_k\downarrow0$ ($\delta_k\le0.1$) and non-constant $\psi_k\in C_c^\infty$ with
$\mathrm{Ent}_{p_k}(\psi_k)>(1-\frac{c_A}8\delta_k)\mathbb E|\psi_k'|^{p_k}$. By Lemma 2.4, $\mathbb E\psi_k'\neq0$ for large $k$ (there the
factor is $\frac12(20.05)^{\delta}<1-\frac{c_A}8\delta$). Normalize as in (2.2): $\psi_k=a_k+Z+g_k$, $\varepsilon_k=\mathbb EQ_{p_k}(g_k')$.
By Lemma 2.5, $\varepsilon_k<399$. If $\varepsilon_k=0$ then $g_k'=0$ a.e. (strict convexity), so $g_k=0$ and
$\Phi_{p_k}(\psi_k)=A_{p_k}(a_k)\ge c_A\delta_k>\frac{c_A}8\delta_k\mathbb E|\psi_k'|^{p_k}$, a contradiction; so $0<\varepsilon_k<399$. By
(2.4), Lemma 2.6, Lemma 2.7 with Lemma P and (2.3) (with $E=399$), and Lemma 3.1 (with $E=399$), for $k$ large:
$$\tfrac{c_A}8\delta_k(1+\varepsilon_k)>\Phi_{p_k}(\psi_k)\ge c_A\delta_k+\varepsilon_k-C_2\delta_k\sqrt{\varepsilon_k}-\tfrac34\varepsilon_k ,$$
with $C_2$ independent of $k$. Since $\frac{c_A}{8}\delta_k\le\frac18$, this gives
$0>\frac78c_A\delta_k+\frac18\varepsilon_k-C_2\delta_k\sqrt{\varepsilon_k}\ge\frac78c_A\delta_k-2C_2^2\delta_k^2$, false for large $k$. $\square$

**Corollary 3 (answer to prob:gauss) [proved].** With $\delta_0$ from Theorem 2 and $p_0=2-\delta_0$: for all $n\ge1$,
$\varphi\in W^{1,p}(\gamma_n)$ and $p\in[p_0,2)$,
$\int|\varphi|^pd\gamma_n-|\int\varphi\,d\gamma_n|^p\le(1-\frac{c_A}8\delta)\int|\nabla\varphi|^pd\gamma_n$.
*Proof.* $\mathrm{Ent}_p(\varphi)=\mathrm{Ent}_p(\varphi^\sharp)\le(1-\frac{c_A}8\delta)\int|(\varphi^\sharp)'|^pd\gamma_1\le(1-\frac{c_A}8\delta)\int|\nabla\varphi|^pd\gamma_n$ by
Theorem 1 and Theorem 2. $\square$

Lemma 3.1 is proved by contradiction, so this route alone gives no value of $p_0$. §4 replaces Lemma 3.1 by an explicit estimate
(same mechanism, with the gradient split at a fixed huge height instead of at $1/\sqrt{\varepsilon}$) and obtains $p_0=2-10^{-6}$.

## 4. An explicit $p_0$: quantitative version of the blow-up [proved]

**Lemma 4.1 (quantitative quadratic remainder) [proved].** Let $0<\delta\le10^{-6}$, $p=2-\delta$, $a\in\mathbb R$, $w=a+Z$, and let $g$
be locally AC with $g,g'\in L^p(\gamma)$, $\mathbb Eg=\mathbb Eg'=0$ and $\varepsilon=\mathbb EQ_p(g')\le E:=399$. Then
$$\mathbb ED_w(w+g)\le0.79\,\varepsilon .$$
*Proof.* Parameters: $\Lambda=e^{6000}$, $R=100$, $\eta=\frac14$. Split $g'=v_1+v_2$, $v_1=g'\mathbf 1\{|g'|\le\Lambda\}$, and let
$\varepsilon_1=\mathbb E[Q_p(g');|g'|\le\Lambda]$, $\varepsilon_2=\varepsilon-\varepsilon_1$. With $S$ the operator of Lemma P, $g=Sg'=A+B$ with
$A=Sv_1$, $B=Sv_2$ (Lemma P(iv) and linearity).

*Energy bounds.* By (E3), $Q_p(v)\ge\frac{p(p-1)}2(1+\Lambda)^{-\delta}v^2$ for $|v|\le\Lambda$, and $Q_p(v)\ge c_p|v|^p$ for $|v|>1$, with
$c_p=p(p-1)2^{p-3}\ge0.99999$. Since $(1+\Lambda)^\delta\le2^\delta e^{6000\delta}\le1.00602$ and $\frac2{p(p-1)}\le1.000002$:
$$\mathbb Ev_1^2\le1.0061\,\varepsilon_1,\qquad\mathbb E|v_2|^p\le1.00001\,\varepsilon_2,\qquad\mathbb E|v_2|\le\Lambda^{1-p}\mathbb E|v_2|^p\le
e^{-5999.99}\cdot1.00001\,\varepsilon_2 .$$
*The part $A$.* $A'=v_1-\mathbb Ev_1$, $\mathbb EA=\mathbb EA'=0$, so $\mathbb EA^2\le\frac12\mathbb Ev_1^2$ (Lemma P(ii)). Pointwise,
$|A(0)|\le\sqrt{\pi/2}\|A'\|_2$ by (2.1), and $(A(x)-A(0))^2\phi(x)\le\|A'\|_2^2\,\phi(x)\int_0^{|x|}\phi^{-1}\le\sqrt2\|A'\|_2^2$ (for $|x|\ge\sqrt2$
by the proof of Lemma T with $r=1$; for $|x|<\sqrt2$ because $\phi^{-1}$ increases). Hence $\sup_x A(x)^2\phi(x)\le(\pi\phi(0)+2\sqrt2)\mathbb Ev_1^2
\le4.1\,\mathbb Ev_1^2$, and with $W=|w|^{-\delta}$ and (3.3):
$\mathbb E[WA^2]\le\mathbb EA^2+4.1\,\mathbb Ev_1^2\cdot\frac{2\delta}{1-\delta}\le0.50001\,\mathbb Ev_1^2$.
*The part $B$ on $[-R,R]$.* $B=H-\mathbb EH$ with $H(x)=\int_0^x(v_2-\mathbb Ev_2)$. For $|x|\le R$,
$|H(x)|\le\phi(R)^{-1}\mathbb E|v_2|+R\,\mathbb E|v_2|$, and $|\mathbb EH|\le\sqrt{\pi/2}\,\mathbb E|v_2-\mathbb Ev_2|\le2.51\,\mathbb E|v_2|$ by (2.1). So
$\sup_{[-R,R]}|B|\le\tau:=(\sqrt{2\pi}e^{5000}+102.51)\,\mathbb E|v_2|\le e^{-999}\varepsilon_2$.
*The part $B$ on $|x|>R$.* For $x>R$, $B(x)-B(R)=\int_R^x(v_2-\mathbb Ev_2)$; Lemma T on both half-lines and
$\|v_2-\mathbb Ev_2\|_p\le2\|v_2\|_p$ give $\int_{|x|>R}|B|^p\phi\le2^{p-1}\big[2\tau^p\bar\Phi(R)+(2p/R)^p\,\mathbb E|v_2|^p\big]$, and
$(2p/R)^p\le0.04^{2-\delta}\le0.0016001$.
*Assembly.* By (E1), (E2), $D_w(w+g)\le\min(W(A+B)^2,\,2^\delta|A+B|^p)$. On $[-R,R]$ use
$W(A+B)^2\le(1+\eta)WA^2+(1+\eta^{-1})W\tau^2$; on $|x|>R$ use $\min(W(A+B)^2,K|A+B|^p)\le(1+\eta)^2WA^2+K(1+\eta^{-1})^p|B|^p$ (if
$|B|\le\eta|A|$ take the first entry, otherwise the second). With $\int W\phi\le1+\frac{2\delta}{1-\delta}\phi(0)$, $2^\delta\cdot5^p\cdot2^{p-1}\le50.0001$
and $\varepsilon_2\le399$:
$$\mathbb ED_w(w+g)\le1.5625\cdot0.50001\cdot1.0061\,\varepsilon_1+5.0001\,\tau^2+50.0001\big(2\tau^p+0.0016001\cdot1.00001\,\varepsilon_2\big)
\le0.787\,\varepsilon_1+0.0801\,\varepsilon_2+10^{-800}\varepsilon_2\le0.79\,\varepsilon .\ \square$$

The mechanism is that of Lemma 3.1: below height $\Lambda$ the $p$-energy is quadratic up to the factor $(1+\Lambda)^\delta\approx1$, so the
$p=2$ Hermite gap applies to $A$; above $\Lambda$ the spikes have Gaussian $L^1$-mass $\le\Lambda^{-(1-\delta)}\varepsilon_2$, which beats the
weight $\phi(R)^{-1}$ on $[-R,R]$, while outside $[-R,R]$ the Hardy inequality gives the factor $(2p/R)^p\le0.0016$. The
price is $\delta\le10^{-6}$ (needed for $(1+\Lambda)^\delta\approx1$ and, below, for the linear term).

**Theorem 2E (explicit 1D theorem) [proved].** For $p\in[2-10^{-6},2)$ and all $\psi\in W^{1,p}(\gamma_1)$: $\Phi_p(\psi)\ge0$.
*Proof.* By density take $\psi\in C_c^\infty$ non-constant. If $\mathbb E\psi'=0$, Lemma 2.4 applies. Otherwise normalize as in (2.2).
If $\varepsilon\ge110$, Lemma 2.5 applies. If $\varepsilon<110$: by (2.4), Lemma 2.6 ($c_A=0.0228$), Lemma 2.7 with Lemma P and (2.3), and
Lemma 4.1,
$$\Phi_p(\psi)\ge c_A\delta+\varepsilon-C_2\delta\sqrt\varepsilon-0.79\,\varepsilon\ge c_A\delta-\frac{C_2^2\delta^2}{0.84},$$
where $C_2=p\cdot45.1\cdot(C^\perp_p)^{1/p}\cdot C_1(399)$. For $\delta\le10^{-6}$: $(C^\perp_p)^{1/p}\le0.5^{1/2}\cdot1.00001\le0.70712$,
$C_1(399)=c_p^{-1/2}(1+(399/c_p)^{1/p-1/2})\le2.0001$, so $C_2\le127.6$ and $C_2^2/0.84\le19400$. Then
$\Phi_p(\psi)\ge\delta(0.0228-19400\,\delta)\ge0.0034\,\delta>0$. $\square$

**Corollary 3E [proved].** (G) holds for all $n\ge1$, all $\varphi\in W^{1,p}(\gamma_n)$ and all $p\in[p_0,2)$ with $p_0=2-10^{-6}$.
(Theorem 1 + Theorem 2E, exactly as in Corollary 3.)

Remarks. (1) The bottleneck for $p_0$ is the crude constants: Lemma 2.7 ($13$ proved, $1.84$ observed numerically) and Lemma 2.6
($c_A=0.0228$ proved, $0.36$ true). With the observed constants the same argument would give $\delta\approx10^{-3}$–$10^{-4}$ (not
checked in detail), still far from the numerical threshold. (2) Lemma 3.1 is superseded by Lemma 4.1 but kept: it isolates the
mechanism, and its proof gives the sharp asymptotic factor $\frac12$ instead of $0.79$.

## 5. Failed routes [failed]

**5.1 Half-line decoupling.** For nondecreasing $\psi$ one may take $m=\psi(0)$ in $\mathrm{Ent}_p(\psi)\le\mathbb ED_m(\psi)$ and split at
$0$. One would then need, for all $m\in\mathbb R$ and $u$ with $u(0)=0$, the half-line inequality
(HL) $\int_0^\infty D_m(m+u)\phi\le\int_0^\infty|u'|^p\phi$. **(HL) is false** [numerical, decisive]: for $u(x)=x$ the ratio
LHS/RHS is $1.000855$ ($p=1.99$, $m=-0.25$), $1.009958$ ($p=1.9$, $m=-0.25$), $1.042431$ ($p=1.7$, $m=-0.2$), $1.097415$ ($p=1.5$,
$m=-0.15$) (`code_B/explore_HL2.py`, output `explore_HL2_output.txt`; one-dimensional quadrature, no optimization needed). The two
half-lines must be coupled through the choice of $m$ and through $\mathbb E\psi$; this is why Step 2 works with the exact mean $a$.

**5.2 Pointwise Bregman bound.** Bounding $D_m(m+y)\le K_p|y|^p$ with the sharp $K_p=\sup_t(|1+t|^p-1-pt)/|t|^p$ and then using a
Poincaré inequality cannot work near $p=2$. Numerically $K_p\approx1+0.53\delta$ (attained at $t\approx-4.6$) while the half-line
Dirichlet constant is $\lambda_p\approx1+0.36\delta$ and the full one-dimensional ratio is $\approx1+0.36\delta$, so the loss is first order
(`code_B/explore_HL.py`, output `explore_HL_output.txt`: $K_p=1.005255,1.026556,1.053837,1.110772,1.171298$ and
$\lambda_p=1.003633,1.017858,1.034872,1.065842,1.091712$ for $p=1.99,1.95,1.9,1.8,1.7$). This is why Step 2 keeps the gradient term
exact (as $\mathbb EQ_p(g')$) and uses the bound $D\le\min(|w|^{-\delta}g^2,2^\delta|g|^p)$ only for the remainder.

## 6. Numerical evidence (not used in proofs) [numerical]

- One-dimensional Gaussian minima of $\mathbb E|\psi'|^p/\mathrm{Ent}_p(\psi)$ (constructor A, §6; piecewise linear, 600 cells on
  $[-7,7]$): $1.03487$ ($p=1.9$), $1.003633$ ($p=1.99$); near $p=2$ the minimum is $1+0.365\delta$, the value of linear $\psi$. This is
  consistent with Theorem 2 and indicates that the true threshold is $p_*\approx1.1156$ (crossing of $1$, `main.tex` line 522), far
  below $2-10^{-6}$. By Theorem 1, $p_*$ is also the threshold in every dimension.
- `code_B/check_lemmas.py`, `check_lemmas2.py`: no violation of (E1)–(E3); Lemma 2.6 bound vs true $\min_aA_p(a)$ ($0.045\delta$ vs
  $0.35\delta$ at $p=1.9$); Lemma 2.7 constant $13$ vs observed $\le1.84$.
- The half-line Dirichlet constants $\lambda_p$ of §5.2 coincide with constructor A's full-line minima ($1.034872$ vs $1.03487$ at
  $p=1.9$, $1.003633$ at $p=1.99$). This is consistent with odd nondecreasing minimizers, for which the full-line ratio equals the
  half-line Dirichlet ratio. They are slightly below the linear value $1/\mathbb E|Z|^p$ ($1.035926$ at $p=1.9$, $1.003643$ at $p=1.99$),
  so the minimizer is close to linear near $p=2$ but not linear, in line with the expansion of §2–§4.

## 7. What remains

The main task is closed by Corollary 3E [proved]: (G) holds for all $n$ and all $p\in[2-10^{-6},2)$. What remains:

1. **Improving $p_0$** (no missing lemma, only constants). The smallest precise improvement would be a sharp version of Lemma 2.7,
   e.g. $|\mathbb E[F(w)g]|\le C\delta\|g\|_p$ with $C\approx2$ (observed $\max|\theta|/(\delta(1+z^2))\le1.84$), and Lemma 2.6 with the true
   constant $\approx0.36$. The constraint is $\delta<4(1-\theta)c_A/C_2^2$, with $\theta$ from Lemma 4.1.
2. **The threshold $p_*\approx1.1156$.** Getting close to it needs a different, non-perturbative argument (e.g. an ODE analysis of the
   monotone Euler–Lagrange equation $(|\psi'|^{p-2}\psi'\phi)'+\lambda(|\psi|^{p-2}\psi-|a|^{p-2}a)\phi=0$ allowed by Theorem 1). Not attempted.

## 8. Stretch: consequences for the cube (prob:main, (Q2))

[proved] By the central limit theorem, $\kappa_p\le\kappa_p^G$ (`main.tex` line 97). Corollary 3 gives $(\kappa_p^G)^p\ge(1-0.00285\delta)^{-1}>1$ for
$p\in[2-\delta_0,2)$. So near $p=2$ the Gaussian limit is not an obstruction to $\kappa_p=1$, which removes one of the two obstacles listed
at `main.tex` line 511 in its pure form. Concretely, test functions $f_n(x)=\varphi(n^{-1/2}(x_1+\dots+x_n))$ (and the analogous
functions of several normalized block sums), whose ratios converge by the CLT to the Gaussian ratio of $\varphi$ (the argument quoted
at `main.tex` line 97), cannot give a ratio below $1$ for $p\in[2-\delta_0,2)$ and $n$ large. The quantitative form
$\mathrm{Ent}_p\le(1-0.00285\delta)\mathbb E|\nabla\varphi|^p$ is a strict gain that a perturbation argument for mixed limits could use.

[not done] The remaining limit objects mix finitely many cube coordinates with a Gaussian part: functions on $\Omega_k\times\mathbb R^m$ with
$|\nabla f|^2=\sum_{i\le k}|D_if|^2+|\nabla_yf|^2$. The smallest missing lemma for transferring Step 1 to them is a **mixed Pólya–Szegő
inequality**: if $f^{\sharp_y}(x,\cdot)$ denotes the Ehrhard rearrangement in $y$ for each fixed $x\in\Omega_k$, is
$\mathbb E(\sum_i|D_if^{\sharp_y}|^2+|\partial_sf^{\sharp_y}|^2)^{p/2}\le\mathbb E(\sum_i|D_if|^2+|\nabla_yf|^2)^{p/2}$? Lemma 1.4 gives
$\|f^{\sharp_y}(x,\cdot)-f^{\sharp_y}(x',\cdot)\|_{L^p}\le\|f(x,\cdot)-f(x',\cdot)\|_{L^p}$ for each pair, and Lemma 1.3 handles the $y$-gradient,
but the two are combined inside $(\cdot)^{p/2}$, so this does not follow from Theorem 1. Even with it, prob:main also needs the cube part
($k\to\infty$ with no Gaussian part), which is the content of Theorem B made uniform in $n$; this is not addressed here.

## 9. Claim ledger

| Claim | Tag |
|---|---|
| Lemma 1.1 equimeasurability; left side of (G) rearrangement-invariant, signed $u$ allowed | [proved] |
| Lemma 1.2 Lipschitz preserved (from Gaussian isoperimetry, enlargement form) | [proved] |
| Lemma 1.3 Gaussian Pólya–Szegő for $C_c^\infty$, $1\le p<\infty$ (Sard, coarea, isoperimetry, Hölder, 1D area formula) | [proved] |
| Lemma 1.4 $L^p$ nonexpansivity of $u\mapsto u^\sharp$ (quantile coupling) | [proved] |
| Lemma 1.5 density of $C_c^\infty$ in $W^{1,p}(\gamma_n)$ | [proved] |
| Theorem 1 reduction to $n=1$, nondecreasing, $W^{1,p}$, $1<p<\infty$ | [proved] |
| (E1), (E2), (E3) | [proved]; grids [numerical] |
| Lemma T (Gaussian Hardy), Lemma P ($C^\perp_q=\frac12(10.027)^{2-q}$) | [proved] |
| Lemma 2.4: case $\mathbb E\psi'=0$ for $p\ge1.769$ | [proved] |
| Lemma 2.5 large perturbations ($\varepsilon\ge110$; margin $0.85$ for $\varepsilon\ge399$), $\delta\le0.1$ | [proved] |
| Lemma 2.6 $\Phi_p(a+Z)\ge0.0228\,\delta$, $p\ge1.9$ | [proved] |
| Lemma 2.7 linear term $\le45.1\,\delta\|g\|_p$ | [proved] |
| Lemma 3.1 blow-up, asymptotic factor $\frac12$ | [proved] |
| Theorem 2 / Corollary 3: (G) with gain $(1-0.00285\delta)$, all $n$, $p\in[2-\delta_0,2)$, $\delta_0$ non-explicit | [proved] |
| Lemma 4.1 quantitative remainder $\le0.79\varepsilon$, $\delta\le10^{-6}$ | [proved] |
| **Theorem 2E / Corollary 3E: (G) for all $n$, all $\varphi\in W^{1,p}(\gamma_n)$, $p\in[2-10^{-6},2)$** | **[proved]** (unaudited) |
| Half-line decoupling (HL) | [failed] (numerical counterexample) |
| Pointwise Bregman bound with $K_p$ | [failed] (first-order loss) |
| True threshold $p_*\approx1.1156$ in every dimension | [numerical] (1D data + Theorem 1) |
| Mixed cube–Gaussian Pólya–Szegő | open, not attempted |
