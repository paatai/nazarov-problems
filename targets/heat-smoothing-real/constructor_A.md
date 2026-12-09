# Constructor A — heat smoothing conjecture, real case (target `heat-smoothing-real`)

Mechanisms: (a) large time via hypercontractivity; (b) special classes (top tails $d$ close to $n$, juntas, narrow
spectrum, symmetric functions); (c) numerics for small $n$ and for symmetric functions at larger $n$.

**Summary.** [proved] Theorem 0.3: (W) $\Rightarrow$ (C2) with explicit constants (sectoriality), so (W) and (C2) are one conjecture.
[proved] Corollary 3.10: for $d\ge\theta n$, (W) $\Leftrightarrow$ (C1) $\Leftrightarrow$ the dimension-dependent Bernstein inequality
$\|\Delta g\|_p\le(1-c)n\|g\|_p$ on $\mathcal P^n_{(1-\theta)n}$ (reflection $f=w_{[n]}g$ plus Clarkson). [proved] Theorems 3.2–3.4: (C2) with
the sharp rate $c=1$ and $C=K_p^{n-d}$; (C1) with $c=\frac12$ for $n-d\le(n/20)^{1/\alpha_p}$; any Banach space for $n-d\le\sqrt{n/2}$, which is
the limit of that method (Remark 3.4′). [proved, KNOWN] Prop. 2.1: large time $e^{-d(t-t_p)}$, and $t_p$ is a barrier for the
$L^p\to L^2$ route. [numerical] No counterexample for $n\le12$; for symmetric functions the worst case is $d\asymp n$, with
$W_6/d\downarrow0.367$ at $n=1600$ (extrapolated limit $\approx0.345$); (C1) with HMO's degree-one rate fails at high level.
[failed] HMO's Stroock–Varopoulos method at large $d$ (§5.6). Smallest missing lemma: (L1) in §6.
Tags: [proved] / [conditional on X] / [numerical] / [failed]. Novelty: KNOWN (citation) / NEW AS FAR AS WE CAN TELL (§7).
Notation as in `NOTE.md` §2. In particular $t_p=\frac12|\log(p-1)|$, $K_p=e^{t_p}$, $\beta_p=1/(2-\alpha_p)$,
$\mathcal T_d^n$ = tail space, $\mathcal P_k^n$ = degree $\le k$, $\Phi_p(d,t)=\sup_{n\ge d}\sup_{0\ne f\in\mathcal T^n_d}
\|e^{-t\Delta}f\|_p/\|f\|_p$.

## 0. Standing facts (all classical) and two reformulations

- (F1) For every Banach space $X$, $p\in[1,\infty]$ and $x\in[-1,1]$, the operator $T_x w_S=x^{|S|}w_S$ is a contraction of
  $L^p(\{-1,1\}^n;X)$: for $x\in[0,1]$, $T_xf(\varepsilon)=\mathbb E f(\varepsilon\eta)$ with $\eta_i$ i.i.d., $\mathbb E\eta_i=x$;
  and $T_{-x}f(\varepsilon)=T_xf(-\varepsilon)$. $e^{-t\Delta}=T_{e^{-t}}$.
- (F2) (Bonami, Beckner) For $1<p\le q<\infty$ and $0\le\rho\le\sqrt{(p-1)/(q-1)}$: $\|T_\rho f\|_q\le\|f\|_p$ (real or complex $f$).
- (F3) Consequence of (F2) and orthogonality: for $g\in\mathcal P^n_k$, $\|g\|_q\le(q-1)^{k/2}\|g\|_2$ ($q\ge2$) and
  $\|g\|_2\le(p-1)^{-k/2}\|g\|_p$ ($p\le2$). [Proof of the second: $(p-1)^{k/2}\|g\|_2\le\|T_{\sqrt{p-1}}g\|_2\le\|g\|_p$.]
- (F4) $\mathcal T^n_d$ and $\mathcal P^n_k$ are invariant under $e^{-t\Delta}$, $\Delta$ and $T_x$.

**Lemma 0.1 (Gronwall form of (C1)) [proved].** Fix $p\in(1,\infty)$, $c\ge0$, $n\ge d$. Then
$\|e^{-t\Delta}f\|_p\le e^{-cdt}\|f\|_p$ for all real $f\in\mathcal T^n_d$ and $t\ge0$ iff
$\mathbb E[(\Delta f)|f|^{p-2}f]\ge cd\,\|f\|_p^p$ for all real $f\in\mathcal T^n_d$.

*Proof.* $\phi(t)=\|e^{-t\Delta}f\|_p^p$ is $C^1$ (finite dimension, $u\mapsto|u|^p$ is $C^1$ for $p>1$) with
$\phi'(t)=-p\,\mathbb E[(\Delta f_t)|f_t|^{p-2}f_t]$, $f_t=e^{-t\Delta}f\in\mathcal T_d^n$ (F4). If the Poincaré-type inequality holds, then
$\phi'\le-pcd\,\phi$ and $\phi(t)\le e^{-pcdt}\phi(0)$. Conversely $\phi(t)\le e^{-pcdt}\phi(0)$ with equality at $t=0$ gives
$\phi'(0)\le-pcd\,\phi(0)$. $\square$

**Lemma 0.2 (half-life form of (C2)) [proved].** $\Phi_p(d,\cdot)$ is nonincreasing and submultiplicative. (C2) holds iff
there is $\kappa=\kappa(p)<\infty$ with $\Phi_p(d,\kappa/d)\le\frac12$ for all $d\ge1$; then $\Phi_p(d,t)\le2e^{-(\log2/\kappa)dt}$,
and conversely (C2) with constants $(c,C)$ gives $\kappa=\log(2C)/c$.

*Proof.* Submultiplicativity: $e^{-(s+t)\Delta}=e^{-s\Delta}e^{-t\Delta}$ and (F4); $\Phi\le1$ by (F1), hence monotone. If
$\Phi_p(d,\kappa/d)\le\frac12$, write $t=k\kappa/d+r$, $k=\lfloor td/\kappa\rfloor$, $0\le r<\kappa/d$: $\Phi_p(d,t)\le2^{-k}\le2\cdot2^{-td/\kappa}$.
The converse is immediate. $\square$

*Consequence.* A bound of the conjectured type only for $t\ge K\log d/d$, i.e. $\Phi_p(d,K\log d/d)\le Cd^{-cK}$, would give
(W) with $d/\log d$ (via $f=\int_0^\infty e^{-s\Delta}\Delta f\,ds$: $\|f\|_p\le(K\log d/d+C'/d)\|\Delta f\|_p$). The best known (W) exponent
is $d^{2-\alpha_p}$ (and $d^{1/2}$ for large $p$), so the window $1/d\ll t\ll1$ is the whole difficulty.

**Theorem 0.3 (the weak form implies the semigroup form: (W) $\Leftrightarrow$ (C2)) [proved].** Let $1<p<\infty$,
$\theta_p=\pi\min\{\frac1p,\frac1{p'}\}$, $\kappa_p=\frac12\sin\frac{\theta_p}2$, $C_p=\max\{e,\ \frac12+\frac1{\pi\sin(\theta_p/2)}\}$. Let $V\subset L^p(\{-1,1\}^n)$
be a $\Delta$-invariant subspace (e.g. $\mathcal T^n_d$, or its symmetric part) with $\|\Delta f\|_p\ge a\|f\|_p$ for all $f\in V$, $a>0$. Then
$$\|e^{-t\Delta}f\|_p\le C_p\,e^{-\kappa_p a t}\|f\|_p\qquad(f\in V,\ t\ge0).$$
In particular (W) with constant $c'$ implies (C2) with $c=\kappa_pc'$, $C=C_p$ (e.g. $p=6$: $c=0.129c'$, $C=e$); with (C2)$\Rightarrow$(W) by
integration, **(W) and (C2) are the same conjecture.** The same holds for $L^p(X)$, $X$ $K$-convex, with constants depending on
the sector and bound of Pisier's analyticity theorem.

*Proof.* (i) Sector. $e^{-z\Delta}$ is a contraction of $L^p$ for $|\arg z|\le\theta_p$ (Stein's complex interpolation between $L^2$, where
it is a contraction for $\mathrm{Re}\,z\ge0$, and $L^1,L^\infty$, where it is one for $z\ge0$; this is the classical sector
$\frac\pi2(1-|1-\frac2p|)$ for symmetric Markov semigroups). (ii) Resolvent outside the sector. Let $\theta=\theta_p$, $\phi=\frac\pi2-\frac\theta2$.
For $z=re^{\pm i\phi}$, rotating the Laplace integral to the ray $\arg s=\pm\theta$ gives
$(z-\Delta)^{-1}=-\int_0^{\infty e^{\pm i\theta}}e^{zs}e^{-s\Delta}ds$ with $\mathrm{Re}(zs)=-|z||s|\sin\frac\theta2$, so $\|(z-\Delta)^{-1}\|\le\frac1{|z|\sin(\theta/2)}$
(on the finite-dimensional space the rotation is justified because every eigenvalue $m\ge0$ of $\Delta$ has
$\mathrm{Re}(e^{\pm i\theta}(m-z))>0$). (iii) Resolvent near $0$ on $V$. By hypothesis $\|\Delta|_V^{-1}\|\le\frac1a$, so for $|z|\le\frac a2$ the Neumann
series gives $\|(z-\Delta|_V)^{-1}\|\le\frac2a$; on $V$, $(z-\Delta)^{-1}$ restricts from (ii). (iv) Contour. Let $\Gamma$ be the positively
oriented boundary of $\{|\arg z|<\phi,\ |z|>\frac a2\}$ (two rays $re^{\pm i\phi}$, $r\ge\frac a2$, and the arc $|z|=\frac a2$, $|\arg z|\le\phi$); it
encloses $\sigma(\Delta|_V)\subset[a,n]$, and $e^{-t\Delta}|_V=\frac1{2\pi i}\int_\Gamma e^{-tz}(z-\Delta|_V)^{-1}dz$ (the arc at infinity vanishes). With
$x=\frac{at}2\cos\phi=\frac{at}{2}\sin\frac\theta2$: the arc contributes $\le\frac1{2\pi}\cdot a\phi\cdot\frac2a e^{-x}\le\frac12e^{-x}$, the rays
$\le\frac{2}{2\pi}\int_{a/2}^\infty\frac{e^{-tr\cos\phi}}{r\sin(\theta/2)}dr=\frac{E_1(x)}{\pi\sin(\theta/2)}\le\frac{e^{-x}}{\pi\sin(\theta/2)}$ for $x\ge1$. For $x<1$ use
$\|e^{-t\Delta}\|\le1<e^{1-x}$. $\square$

*Remarks.* (1) The theorem is soft and does not improve known exponents: fed with $a=c\,d^{2-\alpha_p}$ it gives
$e^{-c'd^{2-\alpha_p}t}$, weaker than EI/IN's $e^{-d\tau_p(t)}$. Its content is at the level of the conjecture: the time variable
can be dropped, and only the constant-one form (C1) is a priori stronger than (W). (2) The low-degree analogue
(reverse heat bound with constants $\Rightarrow$ Bernstein–Markov, via analyticity) is DDFKOSW's remark "Con21", attributed there to
a discussion with Eskenazis; we did not find the tail-space direction stated.

## 1. Known results, verified in the sources (exact forms)

1. Meyer, as written by Mendel–Naor (arXiv:1207.4705, Lemma 5.? "P.-A. Meyer", proof via (F2) + Hölder between $L^2$ and $L^q$),
   $p\ge2$, all $t$: $\|e^{-t\Delta}f\|_p\le\exp\!\big(-\frac{2(p-1)dt(e^{2t}-1)}{p(e^{2t}(p-1)-1)}\big)\|f\|_p$; hence
   $e^{-c_pd\min\{t,t^2\}}$ and $\|\Delta f\|_p\gtrsim c_p\sqrt d\|f\|_p$. Mendel–Naor (Remark after the lemma) ask: (1) the case
   $p\in(1,2)$; (2) $\|\Delta f\|_p\gtrsim_pd\|f\|_p$; (3) $\|e^{-t\Delta}f\|_p\le e^{-c_pdt}\|f\|_p$ (constant $1$).
2. Eskenazis–Ivanisvili, PTRF 178 (2020), arXiv:1902.02406, Theorem "smoothingR" (scalar, complex-valued $f$): with
   $\theta_p=2\arcsin\frac{2\sqrt{p-1}}p=\pi(2-\alpha_p)$ and $\beta_p=\pi/\theta_p$,
   $\|e^{-t\Delta}f\|_p\le\Big(\frac{(1+e^{-t})^{\beta_p}-(1-e^{-t})^{\beta_p}}{(1+e^{-t})^{\beta_p}+(1-e^{-t})^{\beta_p}}\Big)^d\|f\|_p$,
   originally for $p\notin(3/2,2)\cup(2,3)$, extended to all $p>1$ by Ivanisvili–Nazarov (IMRN 2022, Cor. 1.1). Equivalently
   $\|e^{-t\Delta}f\|_p\le e^{-d\tau_p(t)}\|f\|_p$ with $\tanh(\tau_p(t)/2)=\tanh(t/2)^{\beta_p}$, so $\tau_p(t)\sim2^{1-\beta_p}t^{\beta_p}$
   ($t\to0$) and $\tau_p(t)=t-\log\beta_p+o(1)$ ($t\to\infty$). **Constant 1.**
3. Ivanisvili–Nazarov Cor. 1.3 (from EI): $\|\Delta g\|_p\le10k^{\alpha_p}\|g\|_p$ for $g\in\mathcal P_k^n$, all $p>1$, all $n$.
4. EI Theorem "reverseheatgeneral" and "laplaciangeneral" (any Banach space $X$, $p\in[1,\infty]$, $g\in\mathcal P^n_k$):
   $\|e^{t\Delta}g\|_{L^p(X)}\le T_k(e^t)\|g\|_{L^p(X)}$ ($T_k$ Chebyshev) and $\|\Delta g\|_{L^p(X)}\le k^2\|g\|_{L^p(X)}$.
5. EI Theorem "reversebernsteinKconvex" (narrow spectrum, K-convex $X$, $p\in(1,\infty)$): spectrum in $[d,d+m]$ implies
   $\|\Delta f\|_{L^p(X)}\ge c(p,X)\frac dm\|f\|_{L^p(X)}$. This is the "narrow spectrum" case cited by IN — the weak form only.
6. Heilman–Mossel–Oleszkiewicz, TAMS 2017, Thm 1.1 ($d=1$, constant 1): $\|e^{-t\Delta}f\|_p\le
   \exp(-\frac{2(p-1)t}{p^2-2p+2})\|f\|_p$ for real mean-zero $f$; Thm 1.3: for $f:\{-1,1\}^n\to\{-1,0,1\}$ in $\mathcal T_k$,
   $\|e^{-t\Delta}f\|_p\le e^{-2tk\min\{\frac{p-1}p,\frac1p\}}\|f\|_p$.
7. DDFKOSW, Studia Math. 280 (2025), Prop. 1.8: $\|e^{-t\Delta}f\|_p\le e^{-c(p,\varepsilon)td}\|f\|_2^{1-\theta}\|f\|_{p_\varepsilon}^{\theta}$,
   $\frac1p=\frac\theta{p_\varepsilon}+\frac{1-\theta}2$; for $p\ge2$: $\le e^{-ctd}\|f\|_{p+\varepsilon}$. Their main theorem gives the linear
   Bernstein–Markov inequality only in the same mixed-norm form, or for $\{-1,0,1\}$-valued $f$; the linear Bernstein–Markov
   conjecture $\|\Delta g\|_p\le C_pk\|g\|_p$ (EI Conjecture, their Conj. 1) is open for general scalar $g$.
8. Mendel–Naor Thm 5.1 (K-convex $X$): $\le C e^{-A k\min\{t,t^{B}\}}$; Volberg (JMAA 2024): $\|\Delta f\|_{L^p(X)}\ge c\,d^{\alpha}\|f\|$ with
   Pisier's angle $\alpha\in(0,1]$ (for $X=\mathbb R$ this is $d^{2-\alpha_p}$); H. Zhang (PAMS 2023): sharp holomorphic /
   free-group analogues, "the scalar case still remains open".
9. Gaussian, dimension 1: Eskenazis–Ivanisvili, Israel J. Math. 253 (2023), arXiv:2011.01359, Cor. "sol1":
   $d\|h\|_{L^p(\gamma_1)}\le T_p\|Lh\|_{L^p(\gamma_1)}$ for $h\perp\{1,x,\dots,x^{d-1}\}$, all $p\in(1,\infty)$ — the weak form
   in the CLT limit of symmetric cube functions. (The semigroup form in $\gamma_1$ is not stated there.)

## 2. Mechanism (a): large time

**Proposition 2.1 [proved; KNOWN].** For $p\in(1,\infty)$, $n\ge d$, $f\in\mathcal T_d^n$ (real or complex), $t\ge t_p$:
$\|e^{-t\Delta}f\|_p\le e^{-d(t-t_p)}\|f\|_p$.

*Proof.* $p\ge2$: by (F2) with $(p,q)\to(2,p)$, $\rho=e^{-t_p}=(p-1)^{-1/2}$:
$\|e^{-t\Delta}f\|_p=\|T_{e^{-t_p}}e^{-(t-t_p)\Delta}f\|_p\le\|e^{-(t-t_p)\Delta}f\|_2\le e^{-d(t-t_p)}\|f\|_2\le e^{-d(t-t_p)}\|f\|_p$.
$p<2$: $T_{e^{-t_p}}f\in\mathcal T_d^n$ and (F2) with $(p,q)\to(p,2)$, $\rho=\sqrt{p-1}$:
$\|e^{-t\Delta}f\|_p\le\|e^{-(t-t_p)\Delta}T_{e^{-t_p}}f\|_2\le e^{-d(t-t_p)}\|T_{e^{-t_p}}f\|_2\le e^{-d(t-t_p)}\|f\|_p$. $\square$

**Corollary 2.2 [proved; KNOWN in substance].** (i) For $\delta>0$ and $t\ge(1+\delta)t_p$: $\|e^{-t\Delta}f\|_p\le e^{-\frac\delta{1+\delta}dt}\|f\|_p$.
(ii) For all $t\ge0$: $\|e^{-t\Delta}f\|_p\le e^{-d(t-t_p)_+}\|f\|_p\le K_p^{d/2}e^{-dt/2}\|f\|_p$ (so (C2) with $c=\frac12$ but $C=K_p^{d/2}$).

**Proposition 2.3 (what is already known in the $(t,d)$ plane) [proved from EI/IN].** Item 2 of §1 gives, for every
$\tau_0>0$ and all $t\ge\tau_0$: $\|e^{-t\Delta}f\|_p\le e^{-c(\tau_0)dt}\|f\|_p$ with $c(\tau_0)=\inf_{t\ge\tau_0}\tau_p(t)/t>0$,
$c(\tau_0)\asymp\tau_0^{\beta_p-1}$ as $\tau_0\to0$. Moreover EI's large-time loss is smaller than the hypercontractive one:
$\beta_p\le K_p$ for all $p$, i.e. $\log\beta_p\le t_p$.

*Proof of $\beta_p\le K_p$.* Both sides are invariant under $p\mapsto p'$ (note $\frac{2\sqrt{p-1}}p$ is), so let $p\ge2$, $u=\sqrt{p-1}\ge1$.
Then $\sin(\theta_p/2)=\frac{2u}{1+u^2}=\sin(2\arctan(1/u))$ with $2\arctan(1/u)\in(0,\pi/2]$, so $\theta_p=4\arctan(1/u)$ and
$\beta_p=\frac{\pi}{4\arctan(1/u)}\le u$ iff $\arctan v\ge\frac\pi4v$ for $v=1/u\in(0,1]$, true by concavity of $\arctan$ on $[0,1]$. $\square$
*Positivity of $c(\tau_0)$:* $\tau_p$ is continuous, positive on $(0,\infty)$ and $\tau_p(t)/t\to1$ as $t\to\infty$.

**Answer to the question in (a).** Hypercontractivity gives the sharp rate $e^{-d(t-t_p)}$ exactly for $t\ge t_p$, and the
linear exponent with a fixed $c$ for $t\ge(1+\delta)t_p$; EI/IN already give linear exponents on every half-line $t\ge\tau_0$
(with $c(\tau_0)\to0$) and a better large-time constant. Nothing in the regime $t\in[1/d,\tau_0]$ follows, and **the
$L^p\to L^2$ smoothing route cannot go below $t_p$** [proved]: for $p<2$ and $\rho>\sqrt{p-1}$,
$\sup_{0\ne f\in\mathcal T^n_d,\,n}\|T_\rho f\|_2/\|f\|_p=\infty$ (take $f=w_{[d]}\otimes h$ with $h$ on further coordinates:
the ratio is $\rho^d\|T_\rho h\|_2/\|h\|_p$, unbounded by sharpness of (F2) under tensorisation); dually for $p>2$, $L^2\to L^p$.
So the "$t\gtrsim\log d/d$" regime is out of reach of (a) (and by Lemma 0.2 it would already give (W) up to $\log d$).

## 3. Mechanism (b): special classes

### 3.1 Top tails: the reflection $f\mapsto w_{[n]}f$

**Lemma 3.1 (top tail / low degree duality) [proved].** Let $0\le k\le n$ and $f\in\mathcal T^n_{n-k}$; put $g=w_{[n]}f$. Then
$g\in\mathcal P^n_k$, $|g|=|f|$ pointwise (so all $L^p$ norms agree), and for $t\ge0$
$$w_{[n]}\,e^{-t\Delta}f=e^{-nt}\,e^{t\Delta}g,\qquad w_{[n]}\,\Delta f=(n-\Delta)g .$$
Every $g\in\mathcal P_k^n$ arises this way.

*Proof.* $w_{[n]}w_S=w_{[n]\setminus S}$ and $w_{[n]}^2=1$. If $f=\sum_{|S|\ge n-k}a_Sw_S$ then $g=\sum_{|T|\le k}a_{[n]\setminus T}w_T$, and
$w_{[n]}e^{-t\Delta}f=\sum_{|T|\le k}e^{-t(n-|T|)}a_{[n]\setminus T}w_T=e^{-nt}e^{t\Delta}g$; similarly for $\Delta$. $\square$

**Theorem 3.2 (sharp rate, constant exponential in $n-d$) [proved].** For $p\in(1,\infty)$, $n\ge d$, $f\in\mathcal T_d^n$, $t\ge0$:
$$\|e^{-t\Delta}f\|_p\le K_p^{\,n-d}\,e^{-dt}\|f\|_p,\qquad\text{hence}\qquad \|e^{-t\Delta}f\|_p\le\min\{1,K_p^{\min(d,n-d)}e^{-dt}\}\|f\|_p .$$
*Proof.* $k=n-d$, $g=w_{[n]}f\in\mathcal P_k^n$. By Lemma 3.1, $\|e^{-t\Delta}f\|_p=e^{-nt}\|e^{t\Delta}g\|_p$. If $p\ge2$, by (F3) and
orthogonality, $\|e^{t\Delta}g\|_p\le(p-1)^{k/2}\|e^{t\Delta}g\|_2\le(p-1)^{k/2}e^{kt}\|g\|_2\le(p-1)^{k/2}e^{kt}\|g\|_p$. If $p\le2$,
$\|e^{t\Delta}g\|_p\le\|e^{t\Delta}g\|_2\le e^{kt}\|g\|_2\le(p-1)^{-k/2}e^{kt}\|g\|_p$. Thus $\|e^{-t\Delta}f\|_p\le K_p^ke^{-(n-k)t}\|f\|_p$.
The second display combines this with Corollary 2.2(ii) and contractivity. $\square$

So (C2) holds with the **sharp rate $c=1$** and $C=K_p^{\,n-d}$; in particular uniformly on $\{n-d\le k_0\}$ ($C=K_p^{k_0}$).

**Theorem 3.3 (constant 1 near the top, via Bernstein–Markov) [proved, using IN Cor. 1.3].** Let
$B_p(k)=\sup\{\|\Delta g\|_p/\|g\|_p:\ N\ge1,\ 0\ne g\in\mathcal P^N_k\}$ ($\le10k^{\alpha_p}$ by IN Cor. 1.3). For $f\in\mathcal T_d^n$ real,
$k=n-d$, $\lambda:=n-B_p(k)$:
 (i) $\|e^{-t\Delta}f\|_p\le e^{-\lambda t}\|f\|_p$ for all $t\ge0$; (ii) $\|\Delta f\|_p\ge\lambda\|f\|_p$;
 (iii) $\mathbb E[(\Delta f)|f|^{p-2}f]\ge\lambda\|f\|_p^p$.
In particular, if $n-d\le(n/20)^{1/\alpha_p}$ then $\lambda\ge n/2\ge d/2$, i.e. **(C1) holds with $c=\frac12$** on this class.

*Proof.* Let $\Delta_k$ be $\Delta$ restricted to the finite-dimensional normed space $(\mathcal P_k^n,\|\cdot\|_p)$; its operator norm is
$\le B_p(k)$, so $\|e^{t\Delta_k}\|\le\sum_{j\ge0}\frac{t^j\|\Delta_k\|^j}{j!}=e^{tB_p(k)}$. By Lemma 3.1,
$\|e^{-t\Delta}f\|_p=e^{-nt}\|e^{t\Delta}g\|_p\le e^{-(n-B_p(k))t}\|g\|_p$: (i). (ii): $\|\Delta f\|_p=\|ng-\Delta g\|_p\ge n\|g\|_p-\|\Delta g\|_p$.
(iii): if $\lambda\le0$ the claim is trivial ($\mathbb E[(\Delta f)|f|^{p-2}f]=-\frac1p\phi'(0)\ge0$ by contractivity); if $\lambda>0$, (i)
for the single function $f$ and the derivative at $t=0$ as in Lemma 0.1. Finally $10k^{\alpha_p}\le n/2$ iff $k\le(n/20)^{1/\alpha_p}$. $\square$

**Theorem 3.4 (any Banach space, $p\in[1,\infty]$) [proved, using EI Thms "reverseheatgeneral", "laplaciangeneral"].**
For a Banach space $X$, $p\in[1,\infty]$, $f:\{-1,1\}^n\to X$ in the tail space of level $d$, $k=n-d$, $t\ge0$:
$$\|e^{-t\Delta}f\|_{L^p(X)}\le e^{-nt}T_k(e^t)\|f\|_{L^p(X)}\le2^{\,n-d}e^{-dt}\|f\|_{L^p(X)},\qquad
\|e^{-t\Delta}f\|_{L^p(X)}\le e^{-(n-k^2)t}\|f\|_{L^p(X)},$$
and $\|\Delta f\|_{L^p(X)}\ge(n-k^2)\|f\|_{L^p(X)}$. So for every Banach space: (C2) with $c=1$, $C=2^{n-d}$, and the
constant-one form with $c=\frac12$ whenever $n-d\le\sqrt{n/2}$.

*Proof.* Lemma 3.1 holds verbatim for $X$-valued $f$ (it is linear algebra on coefficients, and $\|w_{[n]}u\|_{X}=\|u\|_X$ pointwise).
EI give $\|e^{t\Delta}g\|\le T_k(e^t)\|g\|$ and $\|\Delta g\|\le k^2\|g\|$ for $g$ of degree $\le k$ (proof: Hahn–Banach measures on $[-1,1]$
representing $P\mapsto P(e^t)$, resp. $P\mapsto P'(1)$, on polynomials of degree $\le k$, of total variation $T_k(e^t)$, resp. $T_k'(1)=k^2$,
plus (F1)). $T_k(x)\le(x+\sqrt{x^2-1})^k\le(2x)^k$ for $x\ge1$. The second bound follows from $\|\Delta_k\|\le k^2$ as in Theorem 3.3. $\square$

**Remark 3.4′ (the range $n-d\lesssim\sqrt n$ is optimal for the Bernstein route in $L^\infty$) [proved].** Let
$g(y)=T_k\big(\frac1n\sum_iy_i\big)$ with $k$ the integer nearest to $\pi/\arccos(1-\frac2n)=\frac\pi2\sqrt n\,(1+o(1))$. Then $g\in\mathcal P_k^n$
(expand and use $y_i^2=1$), $\|g\|_\infty\le1=g(\mathbf 1)$, and $T_k(1-\frac2n)=\cos(\pi+\delta)$ with $|\delta|\le\frac12\arccos(1-\frac2n)$, so
$\Delta g(\mathbf 1)=\frac n2\big(1-T_k(1-\frac2n)\big)\ge n-\frac14-o(1)$. Hence $\sup_{g\in\mathcal P^n_k}\|\Delta g\|_\infty/\|g\|_\infty\ge n-\frac14-o(1)$
for $k\ge\frac\pi2\sqrt n(1+o(1))$, while EI give $\le k^2$: the Bernstein constant in $L^\infty$ is $\asymp\min\{k^2,n\}$, and any argument
valid in every Banach space that passes through a Bernstein bound (as Theorems 3.3–3.4 do) stops at $n-d\asymp\sqrt n$.
In $L^p$, $1<p<\infty$, the symmetric Bernstein constants of §5.4 are $\approx2k\ll n$ at $k=0.32n$, so no such obstruction is visible there.

**Theorem 3.5 (narrow spectrum, semigroup form, any Banach space) [proved].** Let $X$ be a Banach space, $p\in[1,\infty]$, and let
$f:\{-1,1\}^n\to X$ have Walsh spectrum in $\{d\le|S|\le d+m\}$. Then for all $t\ge0$:
$$\|e^{-t\Delta}f\|_{L^p(X)}\le T_m(3)\,e^{-dt/2}\|f\|_{L^p(X)},\qquad T_m(3)=\cosh(m\,\mathrm{arccosh}\,3)\le(3+2\sqrt2)^m .$$
Consequently $\|\Delta f\|_{L^p(X)}\ge\frac{d}{2T_m(3)}\|f\|_{L^p(X)}$.

*Proof.* Fix $t>0$ and let $\Lambda(P)=P(e^{-t})$ on $E=\mathrm{span}\{x^d,\dots,x^{d+m}\}\subset C[-1,1]$. For $P=x^dQ\in E$ with
$\|P\|_{C[-1,1]}\le1$ ($\deg Q\le m$): on $[a,1]$, $a=e^{-t/2}$, $|Q(x)|\le x^{-d}\le e^{dt/2}$. By the extremal property of Chebyshev
polynomials outside an interval, for $y=e^{-t}<a$: $|Q(y)|\le T_m\big(\frac{1+a-2y}{1-a}\big)e^{dt/2}$, and with $y=a^2$,
$\frac{1+a-2a^2}{1-a}=1+2a\le3$. Hence $|\Lambda(P)|\le e^{-dt}T_m(3)e^{dt/2}$. By Hahn–Banach and Riesz there is a signed measure
$\nu_t$ on $[-1,1]$ with $\|\nu_t\|\le T_m(3)e^{-dt/2}$ and $\int x^j\,d\nu_t=e^{-tj}$ for $d\le j\le d+m$. Then
$e^{-t\Delta}f=\int_{[-1,1]}T_xf\,d\nu_t(x)$ (compare Walsh coefficients), and (F1) gives the bound. For (W): $\Delta f$ has the same
spectral band, so $\|f\|=\|\int_0^\infty e^{-s\Delta}\Delta f\,ds\|\le\int_0^\infty T_m(3)e^{-ds/2}ds\,\|\Delta f\|$. $\square$

*Remarks.* (1) For $m=O(1)$ Theorem 3.5 removes the K-convexity hypothesis of EI's narrow-spectrum theorem (item 5 of §1) and
upgrades it to the semigroup form, at the price of a constant exponential in $m$ (EI have $d/m$). (2) For $m=n-d$ Theorem 3.4 is
better ($2^{n-d}$ and rate $d$).

**Corollary 3.6 (juntas) [proved].** If $f\in\mathcal T_d^n$ depends only on the coordinates in $J$, $|J|=m$, then Theorems 3.2–3.4 hold
with $n$ replaced by $m$ (the operators $\Delta$, $e^{-t\Delta}$ commute with the embedding $L^p(\{-1,1\}^J)\to L^p(\{-1,1\}^n)$). In particular
(C1) with $c=\frac12$ holds for real $d$-tail juntas on $m\le d+(m/20)^{1/\alpha_p}$ coordinates, and (C2) with $c=1$, $C=K_p^{m-d}$, for all juntas.

**Corollary 3.7 [conditional on the linear Bernstein–Markov conjecture of EI: $B_p(k)\le C_pk$].** Then (C1) holds with
$c=\frac12$ for all real $f\in\mathcal T^n_d$ with $d\ge(1-\frac1{2C_p})n$. *Proof:* Theorem 3.3 with $B_p(n-d)\le C_p(n-d)\le n/2$. $\square$
Unconditionally the class $d\ge(1-\varepsilon)n$ needs only the **dimension-dependent Bernstein inequality**
$\|\Delta g\|_p\le(1-c)n\|g\|_p$ for $g\in\mathcal P^n_{\varepsilon n}$ (for (C1)), or $\|ng-\Delta g\|_p\ge c\,n\|g\|_p$ (for (W)) — see §6.
The next two results show that these two requirements are equivalent, and more.

**Lemma 3.8 (Clarkson splitting) [proved].** Let $1<p<\infty$ and $r=\max\{p,p'\}$. For every $g:\{-1,1\}^n\to\mathbb R$ (or $\mathbb C$),
$$\|\Delta g\|_p^{\,r}+\|(n-\Delta)g\|_p^{\,r}\le n^r\|g\|_p^{\,r}.$$
*Proof.* Let $E_i=\frac12(I+\sigma_i)$ (average over $x_i$; $\sigma_ig(x)=g(\sigma_ix)$) and $A=\frac1n\sum_i\sigma_i$, a contraction of $L^p$. Then
$D_i=I-E_i$, $\Delta=\frac n2(I-A)$ and $n-\Delta=\sum_iE_i=\frac n2(I+A)$. Put $u=g$, $v=Ag$, so $\frac{u-v}2=\frac1n\Delta g$, $\frac{u+v}2=\frac1n(n-\Delta)g$.
Clarkson's inequalities: for $p\ge2$, $\|\frac{u+v}2\|_p^p+\|\frac{u-v}2\|_p^p\le\frac12(\|u\|_p^p+\|v\|_p^p)$; for $1<p\le2$,
$\|\frac{u+v}2\|_p^{p'}+\|\frac{u-v}2\|_p^{p'}\le(\frac12\|u\|_p^p+\frac12\|v\|_p^p)^{p'-1}$. Since $\|v\|_p\le\|u\|_p=\|g\|_p$, the right side is $\le\|g\|_p^r$. $\square$

(At $p=2$ this is $|S|^2+(n-|S|)^2\le n^2$.)

**Theorem 3.9 (the weak form implies the constant-one form, with a loss of $(d/n)^{r-1}$) [proved].** Let $1<p<\infty$,
$r=\max\{p,p'\}$, $1\le d\le n$, $a>0$. If $\|\Delta f\|_p\ge a\|f\|_p$ for all real $f\in\mathcal T^n_d$, then for all real $f\in\mathcal T^n_d$, $t\ge0$,
$$\|e^{-t\Delta}f\|_p\le e^{-\lambda t}\|f\|_p,\qquad \lambda=n-(n^r-a^r)^{1/r}\ge\frac{a^r}{r\,n^{r-1}} .$$
Moreover (all $p\in[1,\infty]$, any Banach space): $\|\Delta f\|_p\ge a\|f\|_p$ on $\mathcal T^n_d$ $\iff$ $\|\sum_{i}E_ig\|_p\ge a\|g\|_p$ on $\mathcal P^n_{n-d}$.

*Proof.* The equivalence is Lemma 3.1: $f=w_{[n]}g$ and $\|\Delta f\|_p=\|(n-\Delta)g\|_p=\|\sum_iE_ig\|_p$. Given the hypothesis, every
$g\in\mathcal P^n_{n-d}$ has $\|(n-\Delta)g\|_p\ge a\|g\|_p$, so Lemma 3.8 gives $\|\Delta g\|_p\le(n^r-a^r)^{1/r}\|g\|_p=:B\|g\|_p$ on $\mathcal P^n_{n-d}$.
As in the proof of Theorem 3.3(i) ($e^{t\Delta}$ preserves $\mathcal P^n_{n-d}$), $\|e^{t\Delta}g\|_p\le e^{Bt}\|g\|_p$, and Lemma 3.1 gives
$\|e^{-t\Delta}f\|_p=e^{-nt}\|e^{t\Delta}g\|_p\le e^{-(n-B)t}\|f\|_p$. Finally $(1-x)^{1/r}\le1-\frac xr$ on $[0,1]$. $\square$

**Corollary 3.10 (the proportional regime is one problem) [proved].** Fix $p\in(1,\infty)$ and $\theta\in(0,1]$, and consider the class
$\mathcal C_\theta=\{f\in\mathcal T^n_d:\ n\ge1,\ d\ge\theta n\}$. On $\mathcal C_\theta$:
(W) with constant $c'$ $\Rightarrow$ (C1) with constant $\frac{c'^r\theta^{r-1}}r$ $\Rightarrow$ (C2) $\Rightarrow$ (W). All three are equivalent to the
**dimension-dependent Bernstein inequality** $\|\Delta g\|_p\le(1-c)\,n\|g\|_p$ for $g\in\mathcal P^n_k$, $k\le(1-\theta)n$, and to the
lower bound $\|\frac1n\sum_iE_ig\|_p\ge c\|g\|_p$ on the same spaces (constants depending on each other, $p$ and $\theta$). The same
holds inside the symmetric functions and inside juntas (all operators used preserve these classes).
*Proof.* (W) on $\mathcal T^n_d$ gives $a=c'd\ge c'\theta n$ in Theorem 3.9, so $\lambda\ge\frac{(c'\theta n)^r}{rn^{r-1}}\ge\frac{c'^r\theta^{r-1}}r d$. (C1)$\Rightarrow$(C2)
$\Rightarrow$(W) is general (§0). Bernstein with constant $(1-c)n$ on $\mathcal P^n_{n-d}$ gives (C1) with rate $cn\ge cd$ (Theorem 3.3(i)), and
(W) gives Bernstein by Lemma 3.8 as in the proof of Theorem 3.9. The last equivalence is the "Moreover" of Theorem 3.9. $\square$

*Remarks.* (1) So the regime that the numerics single out as the worst ($d\asymp n$, §5), and where the $p=1$ counterexample of
Ivanisvili–Vershynin–Xie lives, is a single problem: no low-degree function ($\deg\le(1-\theta)n$) can be an approximate
$L^p$-eigenfunction of the flip average $A$ with eigenvalue $-1$. (2) The argument uses uniform convexity of $L^p$ and fails
at $p=1$, as it must: there (W) fails for $d=c_1n$, $c_1<\frac12$. (3) Lemma 3.8 also shows that (L1) of §6 is equivalent to (W) on
top tails, i.e. (L1) is not stronger than what has to be proved there. (4) For $d=o(n)$ the loss $(d/n)^{r-1}$ makes Theorem 3.9
useless; there (W) $\Rightarrow$ (C1) remains open. (5) Vector-valued version [proved, same proof]: if $L^p(X)$ is uniformly convex
with modulus $\delta$ (e.g. $X$ uniformly convex, $1<p<\infty$), then (W) on $\mathcal T^n_d(X)$ with constant $a$ gives
$\|e^{-t\Delta}f\|_{L^p(X)}\le e^{-n\delta(2a/n)t}\|f\|_{L^p(X)}$ (apply the modulus to $u/\|g\|$ and $-v/\|g\|$, using $\|v\|\le\|u\|$); on $\mathcal C_\theta$ this is
(C1) with constant $\delta(2c'\theta)$. (Without uniform convexity, Theorem 0.3 still gives (W) $\Rightarrow$ (C2) for every $K$-convex $X$.)
(6) Mendel–Naor (Remark 7.5 of their 2014 paper, as quoted by Ivanisvili–Vershynin–Xie) note that the reverse Bernstein
inequality $\|f\|_p\le\frac{C_p}n\|\Delta f\|_p$ on tails of level $\ge n/10$ would simplify their construction of vector-valued expanders.
By Theorem 0.3 it is equivalent to the semigroup form with a constant ($K$-convex $X$), and by (5) and Corollary 3.10, for
uniformly convex $L^p(X)$, to the constant-one form on $\mathcal C_{1/10}$ and to the dimension-dependent Bernstein inequality on
$\mathcal P^n_{0.9n}(X)$.

### 3.2 Symmetric (permutation-invariant) tail functions

A symmetric $f$ is $F(j)$, $j=\#\{i:x_i=-1\}$; $\mathcal T_d^{n,\mathrm{sym}}=\mathrm{span}\{K_m: m\ge d\}$ with Krawtchouk
$K_m(j)=\sum_{|S|=m}w_S=\sum_i(-1)^i\binom ji\binom{n-j}{m-i}$, i.e. $F\perp\{1,j,\dots,j^{d-1}\}$ in $L^2(\mathrm{Bin}(n,\frac12))$;
$\Delta$ is the Ehrenfest generator $\Delta F(j)=\frac j2(F(j)-F(j-1))+\frac{n-j}2(F(j)-F(j+1))$.
- Everything in §3.1 applies (the reflection preserves symmetry: $w_{[n]}=(-1)^j$).
- In the CLT limit ($n\to\infty$, $d$ fixed, $F(j)=h((n-2j)/\sqrt n)$) the weak form becomes the 1D Gaussian statement proved by
  EI (Israel J. Math. 2023). No finite-$n$ uniform statement follows from that limit.
- **Missing lemma (symmetric class, top tails)** [to prove]: discrete Freud inequality for Krawtchouk/binomial weight,
  $\|\Delta g\|_{L^p(\mathrm{Bin})}\le C_pk\|g\|_{L^p(\mathrm{Bin})}$ for symmetric $g$ of degree $\le k$, uniformly in $n$. By Theorem 3.3
  (with the symmetric Bernstein constant) it would give (C1) for symmetric $f$ with $d\ge(1-\frac1{2C_p})n$. The weaker,
  dimension-dependent version (L2) of §6 already suffices, and by Corollary 3.10 (inside symmetric functions) it is equivalent
  to (W) for symmetric top tails. Numerical evidence: §5.

## 4. What the special-class results mean in the $(t,d,n)$ picture

Combining Corollary 2.2, Theorem 3.2 and EI: for real $f\in\mathcal T^n_d$,
$\|e^{-t\Delta}f\|_p\le\min\{1,\ e^{-d\tau_p(t)},\ K_p^{\min(d,n-d)}e^{-dt}\}\|f\|_p$. Hence the conjectured bound holds with $c=\frac12$, $C=1$
whenever $t\ge2t_p\min(1,\frac{n-d}d)$; for $n-d\le\delta d$ the bad window shrinks to $t\lesssim\delta t_p$; and for $n-d\le(n/20)^{1/\alpha_p}$
it disappears (Theorem 3.3). The open region is $\{1/d\ll t\ll\min(1,\frac{n-d}{d})\}$ with $n-d\gg n^{1/\alpha_p}$. By Theorem 0.3 the time
variable can be forgotten altogether for (C2), which is equivalent to (W); by Corollary 3.10, for $d\ge\theta n$ even (C1) is
equivalent to (W).

## 5. Mechanism (c): numerics [numerical]

All numbers are local optima of nonconvex problems (L-BFGS-B from several deterministic and random starts), hence
**upper bounds** for the true infima $W_p(n,d)=\inf\|\Delta f\|_p/\|f\|_p$, $P_p(n,d)=\inf\mathbb E[(\Delta f)|f|^{p-2}f]/\|f\|_p^p$ and lower
bounds for $H_p(n,d)=\sup\|e^{-\Delta/d}f\|_p/\|f\|_p$. Code and raw output: `code_A/` (see `code_A/README.md`).

**5.1 General real functions, $3\le n\le12$** (`scan_general.py`, fast Walsh–Hadamard transform, $2^n$ unknowns; 6 random
starts per cell for $n\le8$, 3 for $n\ge9$, plus ones and projected Hamming-ball indicators). Minimum over $n\in[\max(d+1,3),12]$
of $W_p(n,d)/d$:

| $d$ | $p=1.25$ | $1.5$ | $3$ | $4$ | $6$ |
|---|---|---|---|---|---|
| 1 | .8938 | .9700 | .9700 | .9293 | .8638 |
| 2 | .8548 | .9560 | .9485 | .8796 | .7801 |
| 3 | .8386 | .9477 | .9376 | .8529 | .7383 |
| 4 | .8409 | .9514 | .9295 | .8379 | .7142 |
| 5 | .8604 | .9507 | .9286 | .8438 | .7229 |
| 6 | .8915 | .9609 | .9302 | .8345 | .7234 |
| 7 | .9272 | .9725 | .9557 | .8839 | .7636 |
| 8 | .9576 | .9873 | .9744 | .9329 | .8512 |
| 9 | .9870 | .9919 | .9873 | .9670 | .9228 |
| 10 | .9815 | .9951 | .9957 | .9886 | .9720 |

$d=n$ gives exactly $1$ ($\mathcal T^n_n=\mathrm{span}\{w_{[n]}\}$); $d=n-1$ also gives exactly $1$ (all $n\le12$, all $p$), which is
Theorem 3.3 with $B_p(1)=1$ — so Theorem 3.3 is sharp there. $\min P_p/d$ over $n\le12$: $0.712, 0.918, 0.906, 0.779, 0.585$
($p=1.25,1.5,3,4,6$); $\max H_p\le0.536$. For fixed $d$ the ratios decrease slowly in $n$ and saturate (e.g. $d=2$, $p=6$:
$.918,.826,.826,.798,.798,.795,.791,.787,.780$ for $n=4,\dots,12$). At $n=12$ the symmetric optimum (`sym_u.py 12`) equals the
general one in about half of the 55 cells and exceeds it by $1$–$6\%$ in the others (largest gap $d=6$, $p=1.25$: $.892$ vs $.942$),
so symmetric functions are good but not exact proxies. **No counterexample to (W)** for $n\le12$ (local search; the small-$n$
values are far above the large-$n$ symmetric values of 5.3, so $n\le12$ says little about the asymptotic constant).

**5.2 Symmetric tail functions, $n\le1600$** (`sym_u.py`, `verify_sym.py`). Unknowns $v_j=w_j^{1/p}F(j)$, $w_j=\binom nj2^{-n}$, so $\|F\|_p=\|v\|_{\ell^p}$,
$\Delta$ and $e^{-t\Delta}$ become explicit matrices (tridiagonal, resp. the exact Ehrenfest kernel). The tail condition is
$v\perp\mathrm{span}\{w^{1-1/p}j^i:i<d\}$.

**Precision [failed, then fixed].** (i) Krawtchouk-coefficient coordinates are hopeless for $p>2$, $n\ge100$ (stalled optimiser and
catastrophic rounding at $j=0$ of order $10^{-16}\cdot2^{n(1/2-1/p)p}$). (ii) A float64 QR of the constraint matrix $w^{1-1/p}k_m$ ($m<d$)
gives a *wrong* tail space for $n\ge200$, $p=6$: its condition number is up to $2^{n|1/2-1/p|}$, and the optimiser exploits
the error — e.g. the "optimum" $0.315$ at $n=400$, $d=128$, $p=6$ is $10^{15}$ away from the tail space. Fix: the orthonormal
basis of the constraint space is computed by Lanczos on $\mathrm{diag}(j)$ in mpmath ($0.31n+40$ digits) and rounded.
(iii) Verification (`verify_sym.py`): the optimiser is projected onto the exact tail space in high precision ($\ell^2(v)$-orthogonally;
the $L^2(w)$ projection is exponentially unbounded on $L^p$ and must not be used to measure leakage), the Krawtchouk moments are
checked exactly ($\max_{m<d}|\langle F,K_m\rangle_w|/\langle|F|,|K_m|\rangle_w\le10^{-70}$), and the ratio is recomputed.

**Certified upper bounds for $W_p(n,d)/d$, symmetric tail functions** (float and high-precision values agree to $\ge12$ digits,
leak $\le10^{-16}$):

| $n$ | $d$ | $p$ | $W/d$ | where the $L^p$ mass sits ($j$) | sign changes |
|---|---|---|---|---|---|
| 100 | 32 | 6 | 0.46898 | $5$–$12$ and $n-12$–$n-5$ | 32 |
| 200 | 64 | 6 | 0.42594 | $14$–$17$ and mirror | 64 |
| 200 | 100 | 6 | 0.43588 | $3$–$12$ and mirror | 100 |
| 400 | 128 | 6 | 0.39773 | $33$–$37$ and mirror | 132 |
| 200 | 48 | 6 | 0.43156 | $21$–$25$ and mirror | 48 |
| 400 | 96 | 6 | 0.40003 | $49$–$60$ and mirror | 104 |
| 800 | 256 | 6 | 0.37914 | $73$–$93$ and mirror | 260 |
| 1600 | 512 | 6 | 0.36722 | $154$–$162$ and mirror | 516 |
| 100 | 24 | 1.25 | 0.65334 | bulk $26$–$74$ | 24 |
| 200 | 32 | 1.25 | 0.59058 | bulk $63$–$137$ | 32 |
| 400 | 64 | 1.25 | 0.54422 | bulk $142$–$258$ | 64 |
| 800 | 128 | 1.25 | 0.50934 | bulk $308$–$492$ | 129 |
| 1600 | 256 | 1.25 | 0.48462 | bulk $663$–$937$ | 262 |

(The $n=1600$ rows come from `verify_sym.py` alone, i.e. one re-optimisation from the standard starts, 536-digit basis; their
moments are below $10^{-300}$ and print as $0.0$ in `verify_cells.jsonl`.)

Each row gives an upper bound for the best constant in (W) (already within symmetric functions): an explicit vector whose
Krawtchouk moments of order $<d$ vanish to relative precision $10^{-70}$–$10^{-288}$ (the exact tail function obtained by removing
them differs by $\le10^{-288}\cdot2^{O(n)}\le10^{-40}$ in $L^p$), with the ratio evaluated at $0.31n+40$ digits. Hence **for $p=6$ no
constant $c'>0.3673$ works in (W)**, and for $p=1.25$ none above $0.4847$ [numerical: high-precision floating point (mpmath),
not interval arithmetic; an interval recheck of the vectors that `verify_sym.py` regenerates (fixed seed) would make it a proof].

**5.3 Full symmetric tables (accurate basis).** $W_p(n,d)/d$ (upper bounds):

| $n$ | $d$ | $p=1.25$ | $1.5$ | $3$ | $4$ | $6$ |
|---|---|---|---|---|---|---|
| 100 | 1 | .8907 | .9697 | .9697 | .9277 | .8588 |
| 100 | 4 | .7702 | .9250 | .9073 | .7972 | .6559 |
| 100 | 16 | .6533 | .8591 | .8175 | .6663 | .5028 |
| 100 | 24 | .6533 | .8485 | .7989 | .6439 | .4778 |
| 100 | 32 | .6803 | .8525 | .7893 | .6340 | .4690 |
| 100 | 50 | .7714 | .8924 | .7973 | .6429 | .4765 |
| 100 | 75 | .9146 | .9611 | .9352 | .8661 | .6682 |
| 200 | 1 | .8938 | .9694 | .9694 | .9272 | .8579 |
| 200 | 16 | .6271 | .8479 | .8120 | .6582 | .4933 |
| 200 | 32 | .5906 | .8164 | .7745 | .6146 | .4476 |
| 200 | 48 | .5998 | .8112 | .7591 | .5993 | .4316 |
| 200 | 64 | .6367 | .8191 | .7541 | .5935 | .4259 |
| 200 | 100 | .7400 | .8683 | .7636 | .6050 | .4359 |
| 200 | 150 | .8960 | .9474 | .9186 | .8351 | .5707 |
| 400 | 16 | .6170 | .8425 | – | .6548 | .4892 |
| 400 | 64 | .5442 | .7802 | – | .5778 | .4097 |
| 400 | 96 | .5640 | .7816 | – | .5679 | .4000 |
| 400 | 128 | .6033 | .7903 | – | .5656 | .3977 |
| 400 | 200 | .7141 | .8509 | – | .5780 | .4090 |
| 800 | 16 | .6166 | – | – | – | .4873 |
| 800 | 128 | .5093 | – | – | – | .3843 |
| 800 | 256 | .5784 | – | – | – | .3791 |
| 800 | 400 | .6959 | – | – | – | .3914 |

Tail Poincaré quotient $P_p/d$ (for (C1)), minimum over the computed $d$: $n=100$: $.527,.824,.776,.605,.415$; $n=200$: $.481,.783,
.744,.571,.391$; $n=400$: $.442,.747,–,.550,.373$; $n=800$: $.429,–,–,–,.361$ ($p=1.25,1.5,3,4,6$). Heat ratio at $t=1/d$ (lower
bound for $\Phi_p(d,1/d)$), maximum over $d$: $n=100$: $.553,.434,.460,.545,.656$; $n=200$: $.584,.451,.475,.564,.675$; $n=400$:
$.609,.465,–,.576,.688$; $n=800$: $.628,–,–,–,.696$. (For $p<2$ the Poincaré gradient $|v|^{p-2}$ is singular at zeros; non-finite
steps are rejected, so the $P$ values for $p=1.25$ are valid upper bounds but may be less sharp.)

**5.4 Symmetric Bernstein constants** (`sym_bernstein.py`; $B^{\rm sym}_p(n,k)/k$, lower bounds for the sup):

| $k$ | $n$ | $p=1.25$ | $1.5$ | $4$ | $6$ |
|---|---|---|---|---|---|
| 8 | 100 / 400 | 1.188 / 1.189 | 1.074 / 1.079 | 1.265 / 1.259 | 1.451 / 1.420 |
| 16 | 100 / 400 | 1.248 / 1.272 | 1.112 / 1.122 | 1.355 / 1.331 | 1.667 / 1.514 |
| $0.16n$ | 100, 200, 400 | 1.248, 1.321, 1.379 | 1.112, 1.155, 1.193 | 1.355, 1.420, 1.470 | 1.667, 1.791, 1.898 |
| $0.32n$ | 100, 200, 400 | 1.276, 1.325, 1.357 | 1.133, 1.164, 1.189 | 1.600, 1.738, 1.771 | 2.086, 2.176, 2.228 |

These are maxima found by local search (lower bounds for $B^{\rm sym}$). They suggest, for symmetric $g$ of degree $k\le0.32n$
($n\le400$, $p=6$), $\|\Delta g\|_p\le0.72\,n\|g\|_p$, i.e. lemma (L2) with $\varepsilon\approx0.3$, $c\approx0.28$ — evidence only; at
fixed $k/n$ the computed constant grows slowly in $n$ with shrinking increments.

**Observations [numerical].** (1) For fixed $d$ the symmetric ratio is essentially independent of $n$ (e.g. $p=6$, $d=16$:
$.503,.493,.489,.487$ for $n=100,200,400,800$), consistent with the 1D Gaussian limit (EI 2023). (2) The worst $d$ is proportional
to $n$ ($d/n\approx0.15$–$0.35$), and at fixed $d/n$ the ratio still decreases with $n$ ($n=100,200,400,800,1600$):
$p=6$, $d/n=0.32$: $.469,.426,.398,.379,.367$; $p=6$, $d/n=0.16$: $.503,.448,.410,.384$; $p=1.25$, $d/n=0.16$:
$.653,.591,.544,.509,.485$. The decrements shrink geometrically (ratios $0.655,0.659,0.641$; $0.687,0.670$; $0.739,0.752,0.709$),
i.e. the data fit $a+bn^{-\gamma}$; a pure power law $n^{-\gamma}$ would have constant successive ratios $s_{2n}/s_n$, but these increase
($0.908,0.934,0.953,0.969$ for the first sequence, $0.904,0.922,0.936,0.952$ for the third). Two out-of-sample checks: the
$n=800$ value $0.379$ was predicted from $n\le400$ by the geometric model ($0.379$; power law $0.371$), and the $n=1600$ values
$0.3672$ and $0.4846$ were predicted from $n\le800$ (mean of the last two decrement ratios) as $0.3669$ and $0.4833$. Extrapolated limits: **$\approx0.345$ for $p=6$
($d=0.32n$), $\approx0.33$ for $p=6$ ($d=0.16n$), $\approx0.42$ for $p=1.25$ ($d=0.16n$)**. So the evidence favours a positive
limit for symmetric functions, but slow decay to $0$ cannot be excluded by numerics alone. (3) For $p>2$ the extremal mass sits near the edge, at Hamming weight
$\approx0.08n$; for $p<2$ it spreads over the bulk with width $\gg\sqrt n$; in both cases the extremiser has $\approx d$ sign changes.
(4) Near the top ($d\ge0.75n$) the ratio goes back up, as Theorem 3.3 predicts. (5) $P_6/d$ drops below HMO's degree-one rate
$\frac{2(p-1)}{p^2-2p+2}=\frac{10}{26}=0.3846$ (a lower bound for the $d=1$ constant; HMO do not claim it is sharp, and numerically
the $d=1$ value is $\approx0.58$ for $p=6$). Certified with `verify_sym.py` (mode P): $P_6/d=0.37310$ at $(n,d)=(400,96)$ and
$0.36140$ at $(800,128)$ (moments $\le10^{-164}$, $10^{-288}$). Consequence: **(C1) with HMO's rate, $\|e^{-t\Delta}f\|_6\le
e^{-\frac{10}{26}dt}\|f\|_6$ for all levels $d$, is false** (it fails at $t\to0^+$ for this $f$) [numerical, same high-precision
certificate; NEW AS FAR AS WE CAN TELL, small]. The (C1) constant per unit level drops from $\ge0.385$ at $d=1$ to
$\le0.362$ at $d\asymp n$.

**5.5 A heuristic for the regime $d=\theta n$ [heuristic, not a claim].** Near Hamming weight $\xi n$ the binomial weight is locally
geometric with ratio $r=\frac{1-\xi}\xi$ and $\Delta$ acts on $F(j)=e^{\kappa j}$ by $n\lambda_\xi(\kappa)$,
$\lambda_\xi(\kappa)=\frac12[\xi(1-e^{-\kappa})+(1-\xi)(1-e^{\kappa})]$. $L^p$-flat profiles have $\mathrm{Re}\,\kappa=-\frac1p\log r$; the
Krawtchouk polynomials $K_m$, $m\ge\theta n$, are locally combinations of $e^{\kappa j}$ with $\mathrm{Re}\,\kappa=-\frac12\log r$ and
$|\mathrm{Im}\,\kappa|\ge\omega_0(\xi,\theta)$ (band edge $\lambda_\xi=\theta$). Deforming the frequency contour onto the $L^p$ line keeps
the endpoints, so a localised $L^p$-normalised tail function is, up to boundary terms, a high-frequency packet on the $L^p$
line, where $|\lambda_\xi|$ is bounded below ($\lambda_\xi$ vanishes only at $e^\kappa\in\{1,r^{-1}\}$). Controlling the boundary terms
needs the $\ell^p(\mathbb Z)$-boundedness of a frequency (Riesz-type) projection, true for $1<p<\infty$ and false for $p=1$. This
predicts a positive $n\to\infty$ limit of the symmetric constant at fixed $\theta$ for $1<p<\infty$, degenerating as $p\to1$ —
consistent with 5.3 and with the $p=1$ failure of Ivanisvili–Vershynin–Xie. Turning this into a proof would need uniform
(turning-point) asymptotics of Krawtchouk polynomials in $L^p$ — not attempted.

**5.6 The Stroock–Varopoulos route for (C1) [failed, numerical].** For real $f$, the pointwise inequality
$(a-b)(\phi_p(a)-\phi_p(b))\ge\frac{4(p-1)}{p^2}(\phi_{p/2}(a)-\phi_{p/2}(b))^2$ ($\phi_q(x)=|x|^{q-1}x$) gives
$\mathbb E[(\Delta f)\phi_p(f)]\ge\frac{4(p-1)}{p^2}\mathbb E[h\Delta h]\ge\frac{4(p-1)}{p^2}\,d\,\|P_{\ge d}h\|_2^2$ with $h=\phi_{p/2}(f)$, $\|h\|_2^2=\|f\|_p^p$ [proved,
standard]. So (C1) would follow from (NL): $\gamma(f):=\|P_{\ge d}h\|_2^2/\|h\|_2^2\ge\gamma_0>0$ on $\mathcal T_d$; for $d=1$ this is HMO's Corollary
(their method). `nl_test.py` minimises $\gamma$ over symmetric tail functions ($L^2$ projection with the accurate $p=2$ basis; $p=2$
returns $\gamma\equiv1$ as it must). Minimum of $\gamma$ ($n=200$; the $n=100$ values agree to 2 digits, so this is a fixed-$d$ effect):

| $d$ | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|
| $p=6$ | 0.70 | 0.48 | 0.13 | $2.9\cdot10^{-3}$ | $1.0\cdot10^{-6}$ | $5.6\cdot10^{-7}$ |
| $p=3$ | 0.93 | 0.83 | 0.58 | 0.17 | $4.2\cdot10^{-3}$ | $1.6\cdot10^{-6}$ |
| $p=1.5$ | 0.91 | 0.79 | 0.50 | 0.11 | $1.9\cdot10^{-3}$ | $2.1\cdot10^{-6}$ |

while the true Poincaré quotient stays $\approx0.39d$–$0.80d$ (even at the Poincaré minimiser $\gamma$ is $0.006$ for $d=32$, $p=6$).
Check at $n=100$, $d=32$, $p=6$: the minimiser, projected onto the exact tail space (moments $\le10^{-120}$), has $\gamma=6.7708\cdot10^{-6}$ by
three independent computations (float, 120-digit Lanczos basis, exact Krawtchouk sums); its mass sits at Hamming weight
$5$–$11$ with 37 sign changes. Mechanism: near the edge the binomial weight is tiny, and polynomials of degree $<d$ can match
$h$ there while staying small on the heavy bulk; $f$ itself avoids this only through its sign pattern, which cubing destroys. So
(NL) fails badly already at fixed moderate $d$ (the computed minima fall to $\sim10^{-6}$, about the resolution of the optimiser, by
$d=32$–$64$), and the nonlinear map $f\mapsto\phi_{p/2}(f)$
pushes most of the $L^2$ mass of a tail function below level $d$: HMO's $d=1$ method cannot reach large levels.

## 6. Smallest missing lemmas

- **(L1) top tails, $d\ge(1-\varepsilon)n$** [open]: there are $\varepsilon(p),c(p)>0$ with $\|\Delta g\|_p\le(1-c)n\|g\|_p$ for all
  $g\in\mathcal P^n_{\lfloor\varepsilon n\rfloor}$ (a dimension-dependent Bernstein inequality, much weaker than linear Bernstein–Markov).
  By Lemma 3.1 / Theorem 3.3 it gives (C1) with constant $c$ on $\{d\ge(1-\varepsilon)n\}$; the version $\|ng-\Delta g\|_p\ge cn\|g\|_p$
  gives (W) there. IN's $10k^{\alpha_p}$ reaches only $k\le(n/20)^{1/\alpha_p}$, and any bound $B_p(k)\le Ck^{\gamma}$ with $\gamma>1$
  reaches only $k=o(n)$, so (L1) needs a Bernstein bound that is linear at the single scale $k\asymp n$. By Corollary 3.10, (L1) is
  *equivalent* to (W) (and to (C1)) on $\{d\ge(1-\varepsilon)n\}$, and its analogue on $\mathcal P^n_{(1-\theta)n}$ is equivalent to the
  conjecture on $\{d\ge\theta n\}$.
- **(L2) symmetric top tails** [open]: the same for symmetric $g$ (a discrete Freud inequality for the binomial weight).
- **(L3) the core window** [open]: $\Phi_p(d,\kappa/d)\le\frac12$ for real tail functions, i.e. the half-life statement of
  Lemma 0.2. Numerically the computed lower bounds for $\Phi_p(d,1/d)$ (the $H$ column) stay $\le0.7$ in all cells.

## 7. Novelty searches (9 December 2026)

**Searches.** (1) OpenAlex `filter=cites:` lists, all read by title, relevant ones by abstract: Mendel–Naor 2014 (W2132455346,
114 citing works, keyword-filtered), Eskenazis–Ivanisvili PTRF 2020 (W2912226723, 24), Ivanisvili–Nazarov (W2965016153, 14),
Heilman–Mossel–Oleszkiewicz (W1607227133, 10), Eskenazis–Ivanisvili Gaussian tail spaces (W3096770387, 5), "Tail spaces
estimates on Hamming cube and Bernstein–Markov inequality" (W4384469768, 2), DDFKOSW Studia 2025 (W4407006705, 1).
(2) arXiv API abstract searches: "heat smoothing"; "tail space" AND cube; "tail spaces" AND Hamming; "reverse Bernstein" AND
cube; "Bernstein-Markov" AND Hamming; "Freud" AND Hamming. (3) Web search "heat smoothing conjecture Hamming cube tail space
2026". (4) Full-text greps of the sources of 1207.4705, 1902.02406, 1406.7855, 2208.00472, 2401.07699, 2410.19949 (kept in /tmp)
for the reflection $w_{[n]}$, "close to $n$", "$n-d$". (5) "Heilman–Mossel–Neeman": no paper of these three authors on tail
spaces or heat smoothing exists (their joint and separate works concern noise stability); the relevant paper is
Heilman–Mossel–Oleszkiewicz (TAMS 2017), used throughout.

**Findings.** (a) The conjecture is open as of December 2026 (DDFKOSW 2025; Ivanisvili–Vershynin–Xie 2024: "for any
$p\in(1,\infty)$ the reverse Bernstein inequality in the tail space $L^p_{\ge d}$ remains a major open problem"; AIM problem list
"Analysis on the hypercube with applications to quantum computing", Problems 2.1–2.4, which states (C1) and (W) and their
Gaussian analogues). (b) Ivanisvili–Vershynin–Xie, Cor. "heat11": (W) fails at $p=1$ for $d=c_1n$, every $c_1<\frac12$.
(c) DDFKOSW, Remarks 1–2 (attributed to Eskenazis–Ivanisvili): Bernstein–Markov on $\mathcal P_k$ is equivalent to the reverse
heat bound $\|e^{t\Delta}g\|\le e^{Ckt}\|g\|$ with constant 1 — this is the step "$\|e^{t\Delta_k}\|\le e^{tB_p(k)}$" inside Theorem 3.3.
(d) 2025–2026 citing works (fractional and randomized Riesz transforms on the cube, level inequalities via complex
hypercontractivity, metric $X_p$ inequalities, holomorphic calculus on $L^p(\ell^q)$, approximation from Walsh tail spaces)
do not address scalar tail-space heat smoothing for $p\in(1,\infty)$, top tails, or symmetric tail functions.
(e) No source uses the reflection $f\mapsto w_{[n]}f$ to treat tail spaces of level close to $n$.

**Verdicts.** Lemma 0.1, Prop. 2.1 and the $t_p$-barrier for $L^p\to L^2$: KNOWN (standard / folklore). Lemma 0.2: elementary,
not found stated. Prop. 2.3: a direct consequence of KNOWN results (EI, IN); the comparison $\beta_p\le K_p$ not found stated.
Theorem 0.3, Lemma 3.1 + Theorems 3.2, 3.3, 3.4, Remark 3.4′, Theorem 3.5, Corollaries 3.6–3.7, Lemma 3.8, Theorem 3.9,
Corollary 3.10: **NEW AS FAR AS WE CAN TELL**, with the caveat that the ingredients are known (sectorial contour argument;
reflection: standard Boolean-analysis identity; Bernstein $\Rightarrow$ reverse heat: EI/DDFKOSW; Chebyshev–Hahn–Banach measures:
EI; Clarkson's inequalities) and the proofs are short. Theorem 0.3 in particular is soft and may be known to experts; the
sources state only (C2)$\Rightarrow$(W) ("would follow just by integrating", Volberg 2022) and the low-degree analogue (DDFKOSW). The numerics of §5 (certified symmetric upper
bounds at $n\le1600$, the location $d\asymp n$ of the worst case, the symmetric Bernstein constants): not found in the literature.
