# Constructor G (seventh pass) — chemotaxis-bound (N178): two-sided bounds for the half-time $\tau_C$

Curated by Paata Ivanisvili

Status: version 2, final for this pass (2026-12-10, one pass of about 2.5 hours, written incrementally, self-checked once); unaudited. Owner directive respected: constants are
not optimized (explicit numbers appear only where they make a step checkable). Labels `lem:…`, `thm:…`, `eq:…` refer to
`paper/chemotaxis-bound/main.tex` (read-only; cited by label only, since the file was being revised to version 6 during this pass); "KNRY" is arXiv:2004.06441v1 (TeX in `data/src/P126/main.tex`, numbering of v1).
Tags: **[proved]** = complete proof here, from results cited within their exact hypotheses; **[conditional on X]**; **[numerical]** =
evidence only; **[heuristic]** = not a proof; **[failed]**.

---

## 0. Summary

Setting (S) (§1): system (1.4) in $\mathbb R^2$, radial data, $\rho_2(\cdot,0)=\theta\eta$ with $\eta\in C_c^\infty$ radial,
$\chi_{B_1}\le\eta\le1$, $\operatorname{supp}\eta\subset B_2$, $\omega:=\|\eta\|_1/\pi\in[1,4]$; $\rho_1(\cdot,0)\ge0$ radial in $L^1\cap H^2$, mass
$M_0$, $\rho_1(\cdot,0)=0$ on $B_{L/2}$, $L\ge8$; $\gamma=\theta\chi$; $D(t):=\|\rho_2(0)\|_1-\|\rho_2(t)\|_1$, $\tau_C=\inf\{t:D(t)\ge\pi\theta/2\}$.

1. **Theorem A (general lower bound, all parameter values).** [proved]
   $$\tau_C>\frac{L^2}{16(\omega+4)\Lambda_A},\qquad \Lambda_A:=\max\Big\{1,\ \gamma,\ 8\min\big\{\log^+(\epsilon M_0L^2),\ \log^+(2M_0/\theta)\big\}\Big\}.$$
   This adds to Theorem D(ii) of the paper (where $\Lambda=\max\{\gamma,8\log^+(\epsilon M_0L^2)\}$) the **arrival constraint**: the reacted mass is
   at most the mass of $\rho_1$ that has come near $\operatorname{supp}\rho_2$, which is $\le2M_0e^{-\Lambda/8}$ (one more line in the
   Lyapunov argument). Consequently $\tau_C>L^2/(16(\omega+4)\gamma)$ as soon as $\epsilon M_0L^2<4\pi(\omega+4)\gamma e^{\gamma/8}$ **or**
   $M_0/\theta<\frac\pi4e^{\gamma/8}$ (the second alternative is new; it holds for every $\epsilon$ and $L$).
2. **Theorem B (upper bound, diffusion-dominated regime included).** [proved, using the cited results (K1)–(K5): KNRY Prop. 4.3 and mass
   equation, the Krylov–Safonov Harnack inequality, the paper's representation lemma and the Göing-Jaeschke–Yor law; hypotheses checked in §1.3]
   Let $c>0$, $\chi\gamma/\epsilon\ge c$, and $\operatorname{supp}\rho_1(\cdot,0)\subset\{L/2\le|x|\le L\}$. There are an absolute $\gamma_0$ and $C_0(c)$ such
   that, if $\gamma\ge\gamma_0$ and $a:=\log\big(M_0/(C_0(\gamma/\epsilon+\theta))\big)\ge0$, then
   $$\tau_C\le\min\Big\{\frac{4L^2}{\gamma},\frac{L^2}{4a}\Big\}+2 .$$
   New ingredients: a lower bound for early arrival from the Gamma law ($\mathbb P(\tau_1\le s)\ge e^{-|y|^2/(4s)}$, Lemma B1), an elementary
   **trapping lemma** for the flat-top flow (Lemma B2: from the unit circle the flow puts mass $\ge c_3$ in $B_{1/2}$ at **every** time $\ge\frac12$),
   which replaces KNRY's $L^1$-convergence theorem (the source of the $\log\gamma$ delay), and KNRY's pass-through argument run with the mass
   $m\asymp\gamma/\epsilon$ that is actually needed instead of $M_0/4$ (Proposition P).
3. **Corollary C (answer to the sheet's question, under the hypotheses of Theorem 1.1).** [proved] With (1.6) for $B\ge B_1(c)$ and the
   support assumptions:
   (a) $\tau_C\le 4L^2/\max\{\gamma,\log(\epsilon M_0)\}+2$ **always**; in the diffusion-dominated regime $\log(\epsilon M_0)\gg\gamma$ this is
   $\tau_C\lesssim L^2/\log(\epsilon M_0)$ (the sheet's target 2), and in all cases it removes the additive $\log\gamma$ of (1.7);
   (b) $\tau_C\ge L^2\big/\big(1024\max\{\gamma,\ \log(\epsilon M_0)+\min\{2\log L,\log^+(2/(\epsilon\theta))\}\}\big)$;
   (c) hence **$\tau_C\asymp L^2/\max\{\gamma,\log(\epsilon M_0)\}$ up to the additive constant $2$** whenever $\min\{L^2,2/(\epsilon\theta)\}\le(\epsilon M_0)^K$
   (constants depending on $K$ only) — the two-sided formula of the sheet holds there, with no $\log\gamma$ correction.
4. **Corollary D (target 3).** [proved] Under (1.6) (with $B\ge B_1(c)$) and the support assumptions, $\tau_C\le4L^2/\gamma+2$: **the additive
   $\log\gamma$ in (1.7) is never needed** for such data. With Theorem A: $\frac{L^2}{128\gamma}<\tau_C\le\frac{6L^2}{\gamma}$ whenever $L^2\ge\gamma$ and
   [$\epsilon M_0L^2<20\pi\gamma e^{\gamma/8}$ or $M_0/\theta<\frac\pi4e^{\gamma/8}$] — this enlarges the regime of the paper's Corollary E
   (which needs $L^2\ge\gamma\log\gamma$ and the first alternative).
5. **Which logarithm is right.** The proved bounds have $\log\min\{\epsilon M_0L^2,M_0/\theta\}$ (lower) and
   $\log\min\{\epsilon M_0,M_0/\theta\}-O(\log\gamma)$ (upper; under (1.6) the minimum is $\epsilon M_0$ up to a power of $\gamma$). They match up to constants unless
   both $L^2$ and $1/(\epsilon\theta)$ are super-polynomially large compared with $\epsilon M_0$ ("gap regime"). There, the arrived mass is provably trapped
   (Proposition T0 [proved]); granting Lemma T it keeps reacting for a time $\asymp L^2/a^2$, the **lower** bound is the truth (Theorem T
   [conditional on Lemma T]), and $\tau_C\ll L^2/\gamma$ in an explicit sub-regime of (1.6) (§5.4): the source's belief and the sheet's formula would
   then **fail** there. For $\chi=0$, KNRY's $\tau_D$ bound has $\log(\epsilon M_0)$ with no $L^2$ (density in $B_1$ at most $M_0/(4\pi t)$); the $L^2$ in the
   logarithm is a trapping effect and appears only with chemotaxis.
6. **Smallest missing lemma (gap regime):** Lemma T (trapped reaction, §5.2): for $t\le\tau_C$, mass of $\rho_1$ that stays in $B_{1/2}$
   reacts at rate $\ge\kappa\,\epsilon\theta\gamma^{-C}$ per unit mass, i.e. no "over-concentration" penalty beyond a power of $\gamma$
   (KNRY's Discussion flags exactly this adjustment as "not straightforward to control").

---

## 1. Setting, standing facts, cited results

### 1.1 Notation and data
System (1.4) of KNRY in $\mathbb R^2$:
$\partial_t\rho_1-\Delta\rho_1+\chi\nabla\cdot(\rho_1\nabla(-\Delta)^{-1}\rho_2)=-\epsilon\rho_1\rho_2$, $\partial_t\rho_2=-\epsilon\rho_1\rho_2$, with
$(-\Delta)^{-1}$ convolution with $-(2\pi)^{-1}\log|x|$. Put $\Phi(\cdot,t):=\chi(-\Delta)^{-1}\rho_2(\cdot,t)$ (so the drift of $\rho_1$ is $\nabla\Phi$).

Data (S): as in §0. We write $M(r,t):=\int_{B_r}\rho_1(x,t)\,dx$, $D(t):=\|\rho_2(\cdot,0)\|_1-\|\rho_2(\cdot,t)\|_1$ (consumed mass) and
$\tau_C:=\inf\{t\ge0:D(t)\ge\pi\theta/2\}$ (`eq:tauC`). "$\log^+s:=\max\{\log s,0\}$".

The flat-top potential $H=\chi(-\Delta)^{-1}g$, $g=\theta(\chi_{B_1}-\chi_{B_{r_1}})$, $r_1=2^{-1/2}$ ((4.11)); $X^y$ the diffusion
$dX=\nabla H(X)dt+\sqrt2dW$, $X_0=y$; $P_t$ its transition operator = solution operator of (5.1) (`lem:rep`); $\tau_a:=\inf\{t:|X_t|\le a\}$.

### 1.2 Standing facts on the system (from the paper, §`sec:halftime`, which takes them from KNRY §3)
(S1) $\rho_1,\rho_2\ge0$, $\rho_i\in C([0,\infty);L^1\cap H^2)$, (1.4) holds in $\mathcal D'(\mathbb R^2\times(0,\infty))$ (KNRY Thm 3.3).
(S2) $\|\rho_1(t)\|_1\le M_0$ and $0\le\rho_2(\cdot,t)\le\rho_2(\cdot,0)$; in fact $\rho_2(x,t)=\rho_2(x,0)\exp(-\epsilon\int_0^t\rho_1(x,s)ds)$.
(S3) $\sup_t\|\nabla\Phi(t)\|_\infty<\infty$. (S4) Uniqueness, hence radial symmetry of the solution.
(S5) $D(t)=\epsilon\int_0^t\!\int\rho_1\rho_2\,dx\,ds$; $D$ is continuous and nondecreasing (integrate the second equation; $\rho_2\in C([0,\infty);L^1)$).
(S6) Radial drift (KNRY (4.2), (eq:div_thm)): $x\cdot\nabla\Phi(x,t)=-\frac\chi{2\pi}\int_{B_{|x|}}\rho_2(y,t)dy\in[-\frac{\gamma\omega}2,0]$; for
$r=|x|\le2$, $|\partial_r\Phi|\le\gamma r/2$ and $|\partial_r^2\Phi|\le\frac32\gamma$ (because $0\le\rho_2\le\theta\eta\le\theta$:
$\partial_r\Phi=-\frac\chi r\int_0^r\rho_2(s,t)s\,ds$, $\partial_r^2\Phi=-\chi\rho_2+\frac\chi{r^2}\int_0^r\rho_2s\,ds$).

### 1.3 Cited results and their hypotheses
- **(K1) Mass comparison** [KNRY, Prop. 4.3 (`compmassprop521`), proof via Prop. 4.2 and $\rho_1\le\tilde\rho$]. For radial data with
  $\rho_2(\cdot,0)=\theta\eta$, $\eta$ smooth radial, $\eta\ge\chi_{B_1}$, and $\rho:=P_t\rho_1(\cdot,0)$:
  $M(r,t)\ge\int_{B_r}\rho(x,t)dx-\frac12\|\rho_2(\cdot,0)\|_1$ for all $t\le\tau_C$, $r\ge0$.
  *Hypothesis check.* KNRY argue with $\eta\approx\chi_{B_1}$; what the proof needs is that $g$ is less concentrated than $\rho_2(t)$ for
  $t\le\tau_C$. For any $\eta$ with $\chi_{B_1}\le\eta\le1$ and $D(t)\le\pi\theta/2$: $\int_{B_r}\rho_2(t)\ge\theta\int_{B_r}\eta-D(t)$ (since
  $\theta\eta-\rho_2(t)\ge0$), which is $\ge\theta\pi r^2-\pi\theta/2$ for $r\le1$ and $\ge\pi\theta/2$ for $r\ge1$; and $\int_{B_r}g=\theta\pi(r^2-\frac12)^+$
  ($r\le1$), $=\pi\theta/2$ ($r\ge1$). So the hypothesis holds. KNRY's $\rho$ (a regular nonnegative solution of (5.1) in $C([0,\infty);L^1)$)
  equals $P_t\rho_1(\cdot,0)$ by `lem:rep`(b). Below $\frac12\|\rho_2(0)\|_1=\pi\theta\omega/2\le2\pi\theta$.
- **(K2) Radial mass equation** [KNRY §4, label `eq:M`, restated in §8 as `eq:Mt`, `eq:Yt`]: $\partial_tM-\partial_r^2M+\frac1r\partial_rM+\partial_rM\,\partial_r\Phi+\epsilon\int_{B_r}\rho_1\rho_2=0$,
  and $u:=\partial_rM=2\pi r\rho_1$ solves $u_t-u_{rr}+(\frac1r+\partial_r\Phi)u_r+(-\frac1{r^2}+\partial_r^2\Phi+\epsilon\rho_2)u=0$
  (I re-derived the second from the first). Regularity as used by KNRY in Lemma 8.2.
- **(K3) Parabolic Harnack inequality** (Krylov–Safonov; e.g. Lieberman, *Second order parabolic differential equations*, Thm 6.27 or
  Cor. 7.42, the references given in KNRY Lemma 8.2), in the following standard form (after rescaling and a covering): for $\Lambda_0\ge1$ there is
  $C_H(\Lambda_0)$ such that every nonnegative strong solution of $w_\tau=w_{yy}-\beta w_y-\zeta w$ in $(y_0-4,y_0+4)\times(\tau_0-1,\tau_0+3]$ with
  measurable $|\beta|,|\zeta|\le\Lambda_0$ satisfies $\sup_{(y_0-1,y_0+1)\times(\tau_0,\tau_0+1)}w\le C_H\inf_{(y_0-1,y_0+1)\times(\tau_0+2,\tau_0+3)}w$.
  Note the **time gap** between the two cylinders and the **margin** below the first; KNRY's Lemma 8.2 is stated with adjacent cylinders
  and is applied at $t_0=0$ in their chain; Proposition P below uses only the gap form and $t_0\ge\gamma^{-2}$.
- **(K4) Representation** `lem:rep`(a),(b),(e),(f) [verified in earlier passes]: strong Markov property; $P_t\rho_0(x)dx=\int\rho_0(y)\mathbb P(X^y_t\in dx)dy$;
  uniqueness of nonnegative distributional solutions of (5.1) in $C([0,\infty);L^1)$; rotation invariance; $dR=b(R)dt+\sqrt2d\beta$ with
  $b=H'+1/r$ for $R=|X|$.
- **(K5) Squared Bessel identification** (proof of `lem:W`) and **Gamma law** [Göing-Jaeschke–Yor, Bernoulli 9 (2003)]: for $|y|>1$,
  $Y:=|X^y|^2/2$ coincides up to $\tau_1$ with a squared Bessel process $\hat Y$ of dimension $2-\gamma/4$ started at $|y|^2/2$, and
  $\tau_1=T_{1/2}(\hat Y)\le T_0(\hat Y)\overset d=\frac{|y|^2/2}{2G_\mu}$, $G_\mu\sim\mathrm{Gamma}(\mu,1)$, $\mu=\gamma/8$ (dimension $\delta<2$).
  *Self-contained check of the identification* (`lem:W` is marked one-pass in the paper): by (K4)(f) and $2rH'(r)=-\gamma/2$ for $r\ge1$,
  $dY=(2-\gamma/4)dt+2\sqrt Y\,d\beta$ on $[0,\tau_1]$; the equation $d\hat Y=\delta\,dt+2\sqrt{|\hat Y|}\,d\beta$, $\hat Y_0=|y|^2/2$, has a pathwise unique
  strong solution (Yamada–Watanabe: $\frac12$-Hölder diffusion coefficient, constant drift), and it solves the same equation as $Y$ up to $\tau_1$,
  so $\hat Y=Y$ on $[0,\tau_1]$ and $\tau_1=T_{1/2}(\hat Y)$. The law of $T_0$ for $\mathrm{BESQ}^\delta$, $\delta<2$, is the cited GJY result.
- **(K6) Lyapunov lemma** `lem:lyap` [paper, checked by the two paper audits of v1; reproved in §2 below in the form needed].

---

## 2. Theorem A: the general lower bound

**Lemma A1.** Assume (S) (only $\rho_1(\cdot,0)=0$ on $B_{L/2}$, $L\ge8$, $\operatorname{supp}\eta\subset B_2$ are used), $\gamma>0$, $\epsilon>0$. Let $\Lambda\ge1$,
$\lambda:=\Lambda/L^2$, $\kappa:=\omega\gamma+4\Lambda$, $t_\Lambda:=L^2/(16\kappa)$. Then for $0\le t\le t_\Lambda$:
$$\text{(i) }\int_{B_2}\rho_1(x,t)dx\le2M_0e^{-\Lambda/8},\qquad\text{(ii) }D(t)\le2M_0e^{-\Lambda/8}\min\{1,\ \epsilon\theta t\}.$$
**[proved]** ((i) and the branch $\epsilon\theta t$ of (ii) are `lem:lyap`; the branch $1$ is new.)

*Proof.* Let $\phi(x,s):=\exp(-\lambda(|x|^2+\kappa s))$. *Weak form* (`eq:weak`, justified in the paper by $\psi_n=\phi\,\zeta(\cdot/n)$,
$n\to\infty$, using (S1)–(S3) and boundedness of $\phi,\nabla\phi,\partial_s\phi,\Delta\phi$ on $\mathbb R^2\times[0,t]$): for $\psi=K\phi$, $K>0$ a constant,
$$\int\rho_1(t)\psi(t)-\int\rho_1(0)\psi(0)=\int_0^t\!\!\int\rho_1\big(\partial_s\psi+\Delta\psi+\nabla\Phi\cdot\nabla\psi-\epsilon\rho_2\psi\big).\tag{2.1}$$
*Lyapunov inequality.* $\partial_s\phi=-\lambda\kappa\phi$, $\Delta\phi=(4\lambda^2|x|^2-4\lambda)\phi$, and by (S6)
$\nabla\Phi\cdot\nabla\phi=-2\lambda(x\cdot\nabla\Phi)\phi\le\lambda\gamma\omega\phi$. Hence
$\partial_s\phi+\Delta\phi+\nabla\Phi\cdot\nabla\phi\le4\lambda(\lambda|x|^2-\Lambda)\phi=:\mathcal E\phi$. For $|x|\le L$, $\mathcal E\le0$. For $|x|>L$:
$\mathcal E\phi\le4\lambda^2|x|^2e^{-\lambda|x|^2}\le4\lambda\Lambda e^{-\Lambda}=4\Lambda^2L^{-2}e^{-\Lambda}$ ($ue^{-u}$ decreases on $u\ge1$, $\lambda|x|^2>\Lambda\ge1$).
*Values.* $\phi(x,0)\le e^{-\Lambda/4}$ on $\{|x|\ge L/2\}\supset\operatorname{supp}\rho_1(0)$; for $|x|<2$, $s\le t_\Lambda$:
$\lambda(|x|^2+\kappa s)\le\lambda(4+L^2/16)\le\lambda L^2/8=\Lambda/8$ (as $L\ge8$), so $\phi\ge e^{-\Lambda/8}$ on $B_2\times[0,t_\Lambda]$.

(i) and the branch $\epsilon\theta t$ of (ii): take $K=1$ in (2.1), drop $-\epsilon\rho_2\psi\le0$ and use $\|\rho_1(s)\|_1\le M_0$:
$\int\rho_1(t)\phi(t)\le M_0e^{-\Lambda/4}+4\Lambda^2L^{-2}e^{-\Lambda}M_0t$; with $\phi\ge e^{-\Lambda/8}$ on $B_2$,
$\int_{B_2}\rho_1(t)\le M_0e^{-\Lambda/8}(1+4\Lambda^2L^{-2}t_\Lambda e^{-3\Lambda/4})\le2M_0e^{-\Lambda/8}$, since $4\Lambda^2L^{-2}t_\Lambda=\Lambda^2/(4\kappa)\le\Lambda/16$ and
$\Lambda e^{-3\Lambda/4}\le4/(3e)$. Then by (S5) and $0\le\rho_2(s)\le\theta\eta\le\theta\chi_{B_2}$:
$D(t)\le\epsilon\theta\int_0^t\int_{B_2}\rho_1\le2\epsilon\theta M_0te^{-\Lambda/8}$.

Branch $1$ of (ii): take $K=e^{\Lambda/8}$, $w:=e^{\Lambda/8}\phi$. Then $w\ge1$ on $B_2\times[0,t_\Lambda]\supset\operatorname{supp}\rho_2(s)\times\{s\}$, so
$\epsilon\rho_1\rho_2w\ge\epsilon\rho_1\rho_2$ pointwise for $s\le t\le t_\Lambda$. From (2.1), $\rho_1w\ge0$ and the Lyapunov inequality,
$$D(t)=\epsilon\!\int_0^t\!\!\int\rho_1\rho_2\le\epsilon\!\int_0^t\!\!\int\rho_1\rho_2w\le\int\rho_1(0)w(0)+e^{\Lambda/8}4\Lambda^2L^{-2}e^{-\Lambda}M_0t
\le M_0e^{-\Lambda/8}\big(1+4\Lambda^2L^{-2}t_\Lambda e^{-3\Lambda/4}\big)\le2M_0e^{-\Lambda/8}.\qquad\square$$

*Meaning of the new branch.* $w$ is a supersolution of the backward equation which is $\ge1$ on the support of $\rho_2$; (2.1) then bounds the
total reacted mass by $\int\rho_1(0)w(0)$, i.e. by the mass of $\rho_1$ that can come near $\operatorname{supp}\rho_2$ — the reaction consumes $\rho_1$
as much as $\rho_2$ ("arrival constraint").

**Theorem A.** Under (S), for all $\gamma>0$, $\epsilon>0$:
$$\tau_C>\frac{L^2}{16(\omega+4)\Lambda_A},\qquad\Lambda_A:=\max\Big\{1,\gamma,8\min\big\{\log^+(\epsilon M_0L^2),\log^+(2M_0/\theta)\big\}\Big\}.$$
Moreover, if $\gamma\ge1$ and [$\epsilon M_0L^2<4\pi(\omega+4)\gamma e^{\gamma/8}$ or $M_0/\theta<\frac\pi4e^{\gamma/8}$], then $\tau_C>L^2/(16(\omega+4)\gamma)$. **[proved]**

*Proof.* By (S5), if $D<\pi\theta/2$ on $[0,t_\Lambda]$ then, $D$ being continuous, $D<\pi\theta/2$ on a neighbourhood of $[0,t_\Lambda]$, so
$\tau_C>t_\Lambda$. By Lemma A1(ii) this holds if $2M_0e^{-\Lambda/8}\min\{1,\epsilon\theta t_\Lambda\}<\pi\theta/2$, i.e. if
$$\text{(A)}\ \ \epsilon M_0L^2<4\pi(\omega\gamma+4\Lambda)e^{\Lambda/8}\qquad\text{or}\qquad\text{(B)}\ \ 4M_0/(\pi\theta)<e^{\Lambda/8}$$
(using $2\epsilon\theta M_0t_\Lambda e^{-\Lambda/8}=\epsilon\theta M_0L^2e^{-\Lambda/8}/(8\kappa)$). Take $\Lambda=\Lambda_A\ge1$. If the minimum in $\Lambda_A$ is
$\log^+(\epsilon M_0L^2)$, then $e^{\Lambda_A/8}\ge\max\{1,\epsilon M_0L^2\}$ and $4\pi(\omega\gamma+4\Lambda_A)\ge16\pi>1$, so (A) holds. Otherwise
$e^{\Lambda_A/8}\ge2M_0/\theta>4M_0/(\pi\theta)$, so (B) holds. Finally $\omega\gamma+4\Lambda_A\le(\omega+4)\Lambda_A$ as $\gamma\le\Lambda_A$, so
$t_{\Lambda_A}\ge L^2/(16(\omega+4)\Lambda_A)$. For the second statement take $\Lambda=\gamma\ge1$: (A) is the first alternative, (B) the second.
$\square$

**Remarks A.** (a) *Non-radial data.* By `rem:nonradial`, without symmetry $x\cdot\nabla\Phi\ge-2R_\eta^2\gamma$, and the proof is unchanged
with $\omega$ replaced by $4R_\eta^2$ in $\kappa$; the new branch needs nothing else. **[proved]**
(b) *Comparison hypotheses and the Bessel dimension.* The proof uses no comparison principle, only the drift bound (S6). For the route via
comparison (first pass): for $|x|\ge R_\eta$ and $t<\tau_C$, $x\cdot\nabla\Phi=-\frac{\gamma}{2}\omega_t$ with $\omega_t:=\|\rho_2(t)\|_1/(\pi\theta)\in(\omega-\frac12,\omega]$,
so $|X|^2/2$ has drift $2-\gamma\omega_t/2$ there: a squared Bessel process of time-dependent dimension in $[2-\gamma\omega/2,\,2-\gamma(\omega-\frac12)/2]$,
dominated from below (pathwise, same driving noise) by the one of dimension $2-\gamma\omega/2$, i.e. $\mu=\gamma\omega/4\in[\gamma/4,\gamma]$ — of order
$\gamma$ as expected; for the flat-top potential $H$ (enclosed mass $\pi\theta/2$) one gets $\mu=\gamma/8$ (K5).
(c) *Relation to Theorem D.* Theorem A is Theorem D(ii) with $\log^+(\epsilon M_0L^2)$ replaced by $\min\{\log^+(\epsilon M_0L^2),\log^+(2M_0/\theta)\}$.
The improvement matters when $\epsilon\theta L^2\gg1$ (the reaction inside $B_2$ is fast compared with the arrival window), e.g.
$\theta\epsilon\ge1$: then $\Lambda_A\le\max\{1,\gamma,8\log^+(2M_0/\theta)\}$ independently of $L$.

---

## 3. Theorem B: the upper bound

Throughout §3, in addition to (S): $\operatorname{supp}\rho_1(\cdot,0)\subset\{L/2\le|x|\le L\}$ (so (1.5) holds with $\int_{B_1}\rho_1(\cdot,0)=0$) and
$\chi\gamma/\epsilon\ge c>0$.

### 3.1 Early arrival (Gamma law)

**Lemma B1.** Let $\gamma\ge8$ (so $\mu=\gamma/8\ge1$), $|y|>1$, $s>0$. Then
$$\mathbb P(\tau_1^y\le s)\ge e^{-|y|^2/(4s)},\qquad\text{and}\qquad\mathbb P(\tau_1^y\le s)\ge\tfrac18\ \text{ if }s\ge4|y|^2/\gamma .$$
**[proved]**

*Proof.* By (K5), $\{T_0(\hat Y)\le s\}\subset\{\tau_1\le s\}$ and $\mathbb P(T_0(\hat Y)\le s)=\mathbb P(G_\mu\ge A)$, $A:=|y|^2/(4s)$.
(i) For $\mu\ge1$, $G_\mu\overset d=G_1+G'$ with $G'\sim\mathrm{Gamma}(\mu-1,1)$ independent of $G_1$ ($G':=0$ if $\mu=1$); so
$\mathbb P(G_\mu\ge A)\ge\mathbb P(G_1\ge A)=e^{-A}$. (ii) If $s\ge4|y|^2/\gamma$ then $A\le\gamma/16=\mu/2$, and Paley–Zygmund
($\mathbb P(G>\frac12\mathbb EG)\ge\frac14(\mathbb EG)^2/\mathbb EG^2$) with $\mathbb EG_\mu=\mu$, $\mathbb EG_\mu^2=\mu^2+\mu\le2\mu^2$ gives
$\mathbb P(G_\mu\ge A)\ge\mathbb P(G_\mu>\mu/2)\ge\frac18$. $\square$

(Numerically $\mathbb P(G_\mu\ge\mu)\in[0.367,0.5)$ for $\mu\ge1$ and $\min_{A}\mathbb P(G_\mu\ge A)e^{A}\approx1$ on a grid; `code_G/out_check_G.txt`.
**[numerical]**, not used.)

### 3.2 Trapping for the flat-top flow

**Lemma B2.** There is an absolute constant $c_3>0$ such that for $\gamma\ge1000$, $|z|=1$ and **every** $u\ge\frac12$:
$\varphi(u):=\mathbb P(|X^z_u|<\frac12)\ge c_3$. ($\varphi$ does not depend on $z$ with $|z|=1$, by (K4)(e).) **[proved]**

*Proof.* Fix $\varrho:=0.68$, $\varrho':=0.65$ (so $\frac12<\varrho'<\varrho<r_1=0.7071\ldots$) and $D:=B_{r_1}$.

*Step 1 (a density floor at time $\frac12$).* Let $T_\varrho:=\inf\{t:|X^z_t|\le\varrho\}$. By (K4)(f), $R=|X^z|$ solves $dR=b(R)dt+\sqrt2d\beta$
with $b=H'+\frac1r\le\frac1r$ ($H'\le0$ by `eq:Hprime`). Let $\bar R$ solve $d\bar R=\bar R^{-1}dt+\sqrt2d\beta$, $\bar R_0=1$, with the same
$\beta$, up to $\bar S:=\inf\{t:\bar R_t\le\varrho/2\}$. On $[\varrho/2,\infty)$ both drifts are Lipschitz and $b\le1/r$; the comparison theorem
for one-dimensional SDEs with the same (constant) diffusion coefficient (Revuz–Yor, *Continuous martingales and Brownian motion*, Thm IX.3.7;
applied to Lipschitz extensions of the two drifts below $\varrho/2$, whose solutions agree with $R,\bar R$ up to $S\wedge\bar S$,
$S:=\inf\{t:R_t\le\varrho/2\}$) gives $R_t\le\bar R_t$ for $t\le S\wedge\bar S$, hence $T_\varrho\le T_\varrho(\bar R)$. Up to $\bar S$, $\bar R$ has the
law of $|e_1+\sqrt2W'_t|$ for a planar Brownian motion $W'$ (Itô's formula and weak uniqueness for a Lipschitz SDE). Therefore
$$\mathbb P(T_\varrho\le\tfrac14)\ge\mathbb P(|e_1+\sqrt2W'_{1/4}|<\varrho)=\int_{B_\varrho}\frac{e^{-|x-e_1|^2}}{\pi}\,dx\ge\varrho^2e^{-(1+\varrho)^2}=:p_0\ \ (\ge0.027)$$
($\sqrt2W'_{1/4}$ has covariance $\frac12I$).
For $|w|<r_1$, as long as $w+\sqrt2W$ stays in $D$ it solves (`eq:SDE`) (because $\nabla H=0$ on $\bar D$), so by pathwise uniqueness
$X^w=w+\sqrt2W$ up to the exit time from $D$, and $\mathbb P(X^w_v\in A)\ge\int_Ap^D_v(w,x)\,dx$, where $p^D$ is the Dirichlet heat kernel of
$\Delta$ in $D$. As $p^D$ is continuous and positive on $(0,\infty)\times D\times D$,
$c_D:=\min\{p^D_v(w,x):v\in[\frac14,\frac12],\ |w|=\varrho,\ |x|\le\varrho'\}>0$ is an absolute constant. By the strong Markov property at
$T_\varrho$ (where $|X_{T_\varrho}|=\varrho$), for Borel $A\subset B_{\varrho'}$,
$$\mathbb P(X^z_{1/2}\in A)\ge\mathbb E\Big[\mathbf 1_{\{T_\varrho\le1/4\}}\ \mathbb P(X^w_{1/2-T_\varrho}\in A)\big|_{w=X_{T_\varrho}}\Big]\ge p_0c_D|A|=:c_4|A| .$$
*Step 2 (invariance).* $e^H\in L^1$ ($\gamma>8$), $e^H\in C^{1,1}$ and $\nabla e^H=e^H\nabla H$, so $\nabla\cdot(\nabla e^H-e^H\nabla H)=0$: the
function $e^H$, constant in time, is a nonnegative distributional solution of (5.1) in $C([0,\infty);L^1)$. By (K4)(b) it equals $P_te^H$, i.e.
$\int e^{H(x)}\mathbb P(X^x_v\in A)\,dx=\int_Ae^H$ for all $v\ge0$ and Borel $A$.

*Step 3.* Let $u\ge\frac12$, $v:=u-\frac12$. By the Markov property at time $\frac12$, Step 1, $H\le H(0)$ and Step 2,
$$\varphi(u)\ge c_4\!\int_{B_{\varrho'}}\!\mathbb P(|X^x_v|<\tfrac12)\,dx\ge c_4e^{-H(0)}\Big[\int e^{H(x)}\mathbb P(|X^x_v|<\tfrac12)\,dx-\int_{B_{\varrho'}^c}e^H\Big]
=c_4\Big[\frac\pi4-e^{-H(0)}\!\!\int_{B_{\varrho'}^c}\!e^H\Big],$$
using $e^{H}=e^{H(0)}$ on $B_{1/2}$. Here $e^{-H(0)}\int_{B^c_{\varrho'}}e^H=\pi(r_1^2-\varrho'^2)+E_\gamma=0.0775\pi+E_\gamma$, where
$E_\gamma:=e^{-H(0)}\int_{|x|\ge r_1}e^H$. From (4.11), $H(r)-H(0)=\frac\gamma4h(r)$ on $[r_1,1]$ with $h(r)=\log(\sqrt2r)+\frac12-r^2$, and
$h(r_1)=h'(r_1)=0$, $h''=-r^{-2}-2\le-3$, so $h(r)\le-\frac32(r-r_1)^2$; and $H(x)-H(0)=-\frac\gamma4\log|x|-\frac\gamma8\log\frac e2$ for $|x|\ge1$. Hence
$$E_\gamma\le2\pi\int_0^\infty e^{-3\gamma w^2/8}dw+\Big(\frac2e\Big)^{\gamma/8}\frac{8\pi}{\gamma-8}=\pi\sqrt{\frac{8\pi}{3\gamma}}+\frac{8\pi(2/e)^{\gamma/8}}{\gamma-8}\le0.0916\,\pi\qquad(\gamma\ge1000).$$
Thus $\varphi(u)\ge c_4(0.25-0.0775-0.0916)\pi\ge0.08\pi c_4=:c_3$. $\square$

*Remarks B2.* (a) The point is that $\varphi$ is bounded below **uniformly in $u\ge\frac12$** — mass that has reached the unit circle stays in
the well. KNRY get this from the $L^1$-convergence theorem (`thm:l1`, their Theorem 6.4) after a time $t_1\asymp\log\gamma$, which is the only
source of the additive $\log\gamma$ in (1.7); Lemma B2 needs no convergence, because a fixed fraction of the invariant mass lies in $B_{1/2}$ and
the time-$\frac12$ law dominates a multiple of the invariant measure on $B_{\varrho'}$. (b) $1-\pi r_1^2/\int e^{H-H(0)}=0.105$ at $\gamma=1000$
against the bound $0.183$ implied above (`code_G/out_check_G.txt`) **[numerical]**.

### 3.3 Pass-through with a general mass (KNRY Prop. 8.1 / Lemma 8.2, re-run)

**Proposition P.** Assume (S), $\chi\gamma/\epsilon\ge c>0$ and $\gamma\ge16$. Let $C_H:=C_H(2+\frac1c)$ be the constant of (K3). If
$\gamma^{-2}\le t'<T$ and $m:=M(\frac12,T)-M(1,t')>0$, then
$$\int_{t'}^{T+1}\rho_1(r,t)\,dt\ge\frac{m}{4\pi C_H\gamma}\qquad\text{for all }r\in(\tfrac12,1).$$
Consequently, if $M(\frac12,T)-M(1,t')\ge m_*:=4\pi(\log3)\,C_H\,\gamma/\epsilon$, then $\tau_C\le T+1$. **[proved, using (K2), (K3)]**

*Proof.* Let $u:=\partial_rM=2\pi r\rho_1\ge0$.

*Local flux bound (as in KNRY).* Let $I=(a,a+2/\gamma)\subset(\frac12,1)$. For $s\in I$, integrating (K2) over $r\in(a,s)$ and using
$\frac1ru\ge0$, $\epsilon\int_{B_r}\rho_1\rho_2\ge0$, $u(a,t)\ge0$ and $-\partial_r\Phi\le\gamma r/2\le\gamma/2$ (S6):
$\int_a^s\partial_tM\,dr\le u(s,t)+\frac\gamma2\int_Iu\,dr$. Integrate over $t\in(t',T)$. Since $M$ is nondecreasing in $r$,
$M(r,T)-M(r,t')\ge M(\frac12,T)-M(1,t')=m$ for $r\in I$, so $(s-a)m\le\int_{t'}^Tu(s,t)dt+\frac\gamma2\int_{t'}^T\!\int_Iu$. Integrating over $s\in I$:
$\frac{|I|^2}2m\le(1+\frac{\gamma|I|}2)\int_{t'}^T\!\int_Iu=2\int_{t'}^T\!\int_Iu$, i.e.
$$\int_{t'}^T\!\!\int_Iu\,dr\,dt\ge\frac m{\gamma^2}\qquad\text{for every interval }I\subset(\tfrac12,1)\text{ of length }2/\gamma.\tag{3.1}$$
*Harnack chain in time, on the same interval.* Put $y=\gamma r$, $\tau=\gamma^2t$; $w(y,\tau):=u(r,t)$ solves $w_\tau=w_{yy}-\beta w_y-\zeta w$ with
$\beta=\gamma^{-1}(\frac1r+\partial_r\Phi)$, $\zeta=\gamma^{-2}(-\frac1{r^2}+\partial_r^2\Phi+\epsilon\rho_2)$ ((K2)). For $r\in(\frac14,\frac54)$, by (S6) and
$\epsilon\theta=\epsilon\gamma/\chi\le\gamma^2/c$: $|\beta|\le(4+\gamma)/\gamma\le2$ and $|\zeta|\le\gamma^{-2}(16+\frac32\gamma)+\frac1c\le1+\frac1c$. Given
$r\in(\frac12,1)$ let $a:=\min\{\max\{r-\frac1\gamma,\frac12\},1-\frac2\gamma\}$, $I:=(a,a+\frac2\gamma)$; then $r\in I\subset(\frac12,1)$, and with
$r_0:=a+\frac1\gamma$ the cylinder $(r_0\pm\frac4\gamma)\times(t_0-\gamma^{-2},t_0+3\gamma^{-2}]$ of (K3) (in original variables) lies in
$(\frac14,\frac54)\times(0,\infty)$ whenever $t_0\ge\gamma^{-2}$ ($\gamma\ge16$). Let $t_j:=t'+j\gamma^{-2}$ and $K_j:=(t_j,t_j+\gamma^{-2})$. (K3) at
$t_0=t_j\ge\gamma^{-2}$ gives $u(r,t)\ge C_H^{-1}\sup_{I\times K_j}u\ge C_H^{-1}\frac{\gamma^3}{2}\int_{K_j}\!\int_Iu$ for $t\in K_{j+2}$, so
$\int_{K_{j+2}}u(r,t)\,dt\ge\frac\gamma{2C_H}\int_{K_j}\!\int_Iu$. Sum over $0\le j<n:=\lceil(T-t')\gamma^2\rceil$: the $K_{j+2}$ are disjoint subsets of
$(t',T+3\gamma^{-2})\subset(t',T+1)$ and $\bigcup_{j<n}K_j\supset(t',T)$ up to a null set, so by (3.1)
$$\int_{t'}^{T+1}u(r,t)\,dt\ge\frac\gamma{2C_H}\int_{t'}^T\!\!\int_Iu\ge\frac m{2C_H\gamma}.$$
As $u=2\pi r\rho_1\le2\pi\rho_1$ for $r<1$, the first claim follows. *Consequence.* By (S2), for $\frac12<|x|<1$ (where $\eta=1$),
$\rho_2(x,T+1)=\theta\exp(-\epsilon\int_0^{T+1}\rho_1(x,t)dt)\le\theta e^{-\epsilon m/(4\pi C_H\gamma)}\le\theta/3$ if $m\ge m_*$. Since $\theta\eta-\rho_2(T+1)\ge0$
everywhere, $D(T+1)\ge\int_{1/2<|x|<1}(\theta-\theta/3)\,dx=\pi\theta/2$, so $\tau_C\le T+1$. $\square$

*Remarks P.* (a) KNRY use $m=M_0/4$ and $t'=0$; with $m=M_0/4$ the conclusion needs $\epsilon M_0/\gamma\gtrsim1$, which is the first condition
in (1.6). The point here is that only $m_*\asymp\gamma/\epsilon$ — not a fixed fraction of $M_0$ — has to arrive. (b) KNRY's Lemma 8.2 compares
adjacent cylinders and their chain starts at $t_0=0$, although the lemma assumes $t_0\ge\gamma^{-2}$; the version above uses the standard
form with a time gap, starts at $t'\ge\gamma^{-2}$, and the slab $[0,\gamma^{-2}]$ is accounted for by the term $M(1,t')$ (bounded below in
§3.4 by Lemma A1(i)). This is a presentational repair; it does not affect KNRY's result.

### 3.4 Proof of Theorem B

**Theorem B.** Assume (S), $\operatorname{supp}\rho_1(\cdot,0)\subset\{L/2\le|x|\le L\}$ and $\chi\gamma/\epsilon\ge c>0$. There are an absolute
$\gamma_0$ and $C_0=C_0(c)$ such that, if $\gamma\ge\gamma_0$ and
$$a:=\log\frac{M_0}{C_0(\gamma/\epsilon+\theta)}\ge0,\qquad\text{then}\qquad\tau_C\le\min\Big\{\frac{4L^2}{\gamma},\ \frac{L^2}{4a}\Big\}+2=\frac{L^2}{\max\{\gamma/4,\,4a\}}+2 .$$
**[proved, using (K1)–(K5)]**

*Proof.* Let $\kappa_0:=c_3/8$, $m_*$ as in Proposition P, $C_0:=\max\{8\pi(\log3)C_H,4\pi\}/\kappa_0$, and
$a':=\log\big(\kappa_0M_0/(2m_*+4\pi\theta)\big)\ge a$ (since $2m_*+4\pi\theta\le\kappa_0C_0(\gamma/\epsilon+\theta)$). Let $\gamma_0\ge1000$ be so large that
$2e^{-\gamma^2/16}\le\kappa_0/2$ and $\gamma^2/32\ge\log(4/\kappa_0)$ for $\gamma\ge\gamma_0$ (absolute, as $c_3$ is). Put $t':=\gamma^{-2}$.

*Early slab.* Lemma A1(i) with $\Lambda:=L^2\gamma^2/64-\omega\gamma/4$ (then $\kappa=\omega\gamma+4\Lambda=L^2\gamma^2/16$, $t_\Lambda=\gamma^{-2}$, and
$\Lambda\ge L^2\gamma^2/128\ge1$ because $L^2\gamma\ge128\ge32\omega$) gives $M(1,t')\le2M_0e^{-L^2\gamma^2/1024}$.

*Arrival and trapping.* Let $s>0$, $T:=s+\frac12$, and suppose $\tau_C>T$ (otherwise there is nothing to prove). By (K1) at time $T$,
$M(\frac12,T)\ge\int_{B_{1/2}}P_T\rho_1(\cdot,0)-2\pi\theta$. By (K4)(b), the strong Markov property at $\tau_1$ (where $|X_{\tau_1}|=1$, as
$|y|\ge L/2>1$), Lemma B2 and $T-\tau_1\ge\frac12$ on $\{\tau_1\le s\}$:
$$\int_{B_{1/2}}P_T\rho_1(\cdot,0)=\int\rho_1(y,0)\,\mathbb P(|X^y_T|<\tfrac12)\,dy\ge\int\rho_1(y,0)\,\mathbb E\big[\mathbf 1_{\{\tau_1^y\le s\}}\varphi(T-\tau_1^y)\big]dy\ge c_3\!\int\rho_1(y,0)\,\mathbb P(\tau_1^y\le s)\,dy.$$
By Proposition P, $\tau_C\le T+1=s+\frac32$ as soon as
$$c_3\!\int\rho_1(y,0)\,\mathbb P(\tau^y_1\le s)\,dy-2\pi\theta-2M_0e^{-L^2\gamma^2/1024}\ \ge\ m_* .\tag{3.2}$$
*Choice 1:* $s=4L^2/\gamma$. By Lemma B1 ($|y|\le L$), the integral is $\ge M_0/8$, so the left side of (3.2) is
$\ge\kappa_0M_0-2\pi\theta-2M_0e^{-L^2\gamma^2/1024}$. Since $a'\ge0$ gives $\kappa_0M_0/2\ge m_*+2\pi\theta$, and $2e^{-L^2\gamma^2/1024}\le2e^{-\gamma^2/16}\le\kappa_0/2$,
(3.2) holds: $\tau_C\le4L^2/\gamma+\frac32$.
*Choice 2 (if $a'>0$):* $a_0:=\min\{a',\ L^2\gamma^2/1024-\log(4/\kappa_0)\}>0$ and $s=L^2/(4a_0)$. By Lemma B1, $\mathbb P(\tau_1^y\le s)\ge e^{-a_0}$ for
$|y|\le L$, so the left side of (3.2) is $\ge\kappa_0M_0e^{-a_0}-2\pi\theta-2M_0e^{-L^2\gamma^2/1024}$, and
$\frac{\kappa_0}2M_0e^{-a_0}\ge\frac{\kappa_0}2M_0e^{-a'}=m_*+2\pi\theta$, $\frac{\kappa_0}2M_0e^{-a_0}\ge2M_0e^{-L^2\gamma^2/1024}$: (3.2) holds, and $\tau_C\le L^2/(4a_0)+\frac32$.
Since $L^2\gamma^2/2048\ge\gamma^2/32\ge\log(4/\kappa_0)$, $L^2/(4a_0)\le\max\{L^2/(4a'),512\gamma^{-2}\}$. Altogether
$\tau_C\le\min\{4L^2/\gamma,\ L^2/(4a')\}+\frac32+512\gamma^{-2}\le\min\{4L^2/\gamma,L^2/(4a)\}+2$. $\square$

*Remarks B.* (a) Dependence on (K1)–(K3): (K1) is KNRY Prop. 4.3 (hypothesis re-checked in §1.3); (K2) is their mass equation; (K3) is the
Krylov–Safonov Harnack inequality, which KNRY also use. Lemmas B1, B2 and Proposition P's bookkeeping are new here; no result of KNRY §6
(convergence to $e^H$) and none of the paper's one-pass lemmas is used ((K5) is the identification in the proof of `lem:W` plus [GJY]).
(b) The additive constant $2$ comes from the trapping time $\frac12$ in Lemma B2 and the one unit of time in Proposition P; it is not optimized
(owner directive).

---

## 4. Consequences for the sheet's question

**Corollary C.** Assume the hypotheses of KNRY Theorem 1.1 — radial data as in (S), $\chi\gamma/\epsilon\ge c$, (1.6) with $B\ge B_1(c)$ — and in
addition $\operatorname{supp}\eta\subset B_2$, $\operatorname{supp}\rho_1(\cdot,0)\subset\{L/2\le|x|\le L\}$, $\|\rho_1(\cdot,0)\|_1=M_0$, $L\ge8$. Let $Q:=\max\{\gamma,\log(\epsilon M_0)\}$. Then
(a) $\tau_C\le4L^2/Q+2$;
(b) $\tau_C>L^2\big/\big(1024\max\{\gamma,\ \log(\epsilon M_0)+\min\{2\log L,\ \log^+(2/(\epsilon\theta))\}\}\big)$;
(c) if $K\ge0$ and $\min\{L^2,\,2/(\epsilon\theta)\}\le(\epsilon M_0)^K$, then $\dfrac{L^2}{1024(1+K)Q}<\tau_C\le\dfrac{4L^2}{Q}+2$.
**[proved]** ((a) from Theorem B, which uses the cited results (K1)–(K5); the lower bounds in (b), (c) from Theorem A.)

*Proof.* (a) (1.6) gives $M_0\ge\frac B2(\gamma/\epsilon+\theta)$, so $a\ge0$ in Theorem B if $B\ge2C_0(c)$, and $\gamma\ge B\ge\gamma_0$. Since
$\theta=\gamma/\chi\le\gamma^2/(c\epsilon)$, $\gamma/\epsilon+\theta\le(1+\frac1c)\gamma^2/\epsilon$ and $a\ge\log(\epsilon M_0)-2\log\gamma-C_1(c)$,
$C_1:=\log(C_0(1+\frac1c))$. If $\log(\epsilon M_0)\le\gamma$, then $\max\{\gamma/4,4a\}\ge\gamma/4=Q/4$. If $\log(\epsilon M_0)>\gamma$ and $B$ (hence $\gamma$) is
so large that $4\log\gamma+2C_1\le\gamma$, then $4a\ge4\log(\epsilon M_0)-2\gamma\ge2\log(\epsilon M_0)\ge Q/4$. So Theorem B gives (a).
(b) By (1.6), $\epsilon M_0\ge B\gamma\ge1$, so $\log^+(\epsilon M_0L^2)=\log(\epsilon M_0)+2\log L$ and $\log^+(2M_0/\theta)\le\log(\epsilon M_0)+\log^+(2/(\epsilon\theta))$;
hence $\Lambda_A\le8\max\{\gamma,\log(\epsilon M_0)+\min\{2\log L,\log^+(2/(\epsilon\theta))\}\}$ ($\gamma\ge1$), and $16(\omega+4)\le128$. (c) The hypothesis
gives $\min\{2\log L,\log^+(2/(\epsilon\theta))\}\le K\log(\epsilon M_0)$, so (b) gives the lower bound; the upper bound is (a). $\square$

**Corollary D (target 3: the additive $\log\gamma$).** Under the hypotheses of Corollary C, $\tau_C\le4L^2/\gamma+2$. If moreover $L^2\ge\gamma$ and
[$\epsilon M_0L^2<20\pi\gamma e^{\gamma/8}$ or $M_0/\theta<\frac\pi4e^{\gamma/8}$], then $\frac{L^2}{128\gamma}<\tau_C\le\frac{6L^2}{\gamma}$. **[proved]**

*Proof.* The first bound is (a) (or Theorem B directly). For the second, Theorem A's second statement applies ($\gamma\ge1$, $4\pi(\omega+4)\ge20\pi$,
$16(\omega+4)\le128$), and $4L^2/\gamma+2\le6L^2/\gamma$ for $L^2\ge\gamma$. $\square$

So the additive $\log\gamma$ of (1.7) is an artifact of the convergence step: for data supported in $\{L/2\le|x|\le L\}$ (and $\operatorname{supp}\eta\subset B_2$)
it is never needed, and $\tau_C\asymp L^2/\gamma$ holds already for $L^2\ge\gamma$ (Corollary E of the paper needs $L^2\ge\gamma\log\gamma$ and only the first
alternative). For $L^2\le\gamma$ the bounds give $\tau_C=O(1)$; the true order there (presumably $\ll1$) is not pursued.

---

## 5. The gap regime: which logarithm is right

The proved bounds are, with $Q_{\rm up}:=\max\{\gamma,\log(\epsilon M_0)\}$ and $Q_{\rm low}:=\max\{\gamma,\log\min\{\epsilon M_0L^2,2M_0/\theta\}\}$ (under (1.6)):
$L^2/(1024Q_{\rm low})<\tau_C\le4L^2/Q_{\rm up}+2$. They match unless $L^2$ and $1/(\epsilon\theta)$ are both super-polynomial in $\epsilon M_0$ and
$\log\min\{\epsilon M_0L^2,M_0/\theta\}\gg\max\{\gamma,\log(\epsilon M_0)\}$ ("gap regime"). In that regime $\epsilon\theta\ll\gamma^{-1}$: a particle of
$\rho_1$ that has reached $B_1$ reacts with small probability per unit time, so the pass-through mechanism (one crossing of the annulus, Proposition P)
is inefficient, and what matters is how long the arrived mass keeps reacting.

### 5.1 What is proved there: the arrived mass is trapped

**Proposition T0.** Under the hypotheses of Theorem B with $\gamma\ge1000$: for all $t\in(\frac12,\tau_C]$,
$M(\frac12,t)\ge c_3M_0\exp\big(-L^2/(4(t-\frac12))\big)-2\pi\theta$. **[proved]** (The arrival-and-trapping step of §3.4 with $s=t-\frac12$, $T=t$.)

So by time $t$ a mass $\approx M_0e^{-L^2/(4t)}$ sits in $B_{1/2}$ and stays there. Its time integral over $[0,t]$ is
$\approx M_0e^{-a}\,t/a$ with $a=L^2/(4t)$, i.e. a factor $\asymp L^2/a^2$ **larger** than for pure diffusion, where the density in $B_1$ at time $t$ is at
most $M_0/(4\pi t)$ (the reason why KNRY's $\tau_D$ bound has $\log(\epsilon M_0)$ and no $L^2$, KNRY §2.2).

### 5.2 The missing lemma and the conditional two-sided formula

**Lemma T (trapped reaction) — missing.** There are $\kappa,C>0$ depending only on $c$ such that, under the hypotheses of Theorem B, for all
$t\ge1$ with $t+1\le\tau_C$:
$$\int_t^{t+1}\!\!\int\rho_1\rho_2\,dx\,ds\ \ge\ \kappa\,\theta\,\gamma^{-C}\,M(\tfrac12,t).$$
(No over-concentration: mass of $\rho_1$ in $B_{1/2}$ keeps contact with $\rho_2$ at density $\ge\theta\gamma^{-C}$ on average.)

**Theorem T.** **[conditional on Lemma T]** Under the hypotheses of Theorem B, let $\ell:=1+\log^+(\epsilon M_0L^2)$ and
$$a_T:=\tfrac34\min\Big\{\log\frac{c_3M_0}{4\pi\theta},\ \log\frac{\epsilon M_0L^2}{C_2\gamma^C\ell^2}\Big\},\qquad C_2:=\frac{32\pi}{\kappa c_3}.$$
If $a_T\ge1$ and $L^2\ge32a_T^2$, then $\tau_C\le L^2/(4a_T)+\frac32$. Hence, with Theorem A, in the gap regime
$\tau_C\asymp L^2\big/\max\{\gamma,\log\min\{\epsilon M_0L^2,M_0/\theta\}\}$ up to the lower-order terms $C\log\gamma+2\log\ell$ inside the logarithm.

*Proof (given Lemma T).* Let $a:=a_T$, $s:=L^2/(4a)+\frac12$, $w:=L^2/(16a^2)\ge2$, and suppose $\tau_C>s+1$. For $t\in[s-w,s]$,
$t-\frac12\ge\frac{L^2}{4a}(1-\frac1{4a})\ge\frac34\cdot\frac{L^2}{4a}$, so Proposition T0 gives $M(\frac12,t)\ge c_3M_0e^{-4a/3}-2\pi\theta\ge\frac{c_3}2M_0e^{-4a/3}$
(first term in $a_T$). Apply Lemma T on the $\lfloor w\rfloor\ge w/2$ disjoint unit intervals $[s-w+k,s-w+k+1]\subset[s-w,s+1]$ (note $s-w\ge1$):
$D(s+1)\ge\epsilon\kappa\theta\gamma^{-C}\frac{c_3}2M_0e^{-4a/3}\frac{L^2}{32a^2}$. The second term in $a_T$ gives $e^{-4a/3}\ge C_2\gamma^C\ell^2/(\epsilon M_0L^2)$, and
$a\le\ell$, so $D(s+1)\ge\frac{\kappa c_3C_2}{64}\theta\frac{\ell^2}{a^2}\ge\frac\pi2\theta$: contradiction with $s+1<\tau_C$. $\square$

### 5.3 Evidence for Lemma T **[heuristic]**
In the gap regime $\epsilon\theta\ll\gamma^{-1}$, so $\rho_1$ in the well relaxes (time $O(1)$) much faster than $\rho_2$ is eaten (time $\gtrsim1/(\epsilon\theta)$),
and $\rho_1\approx M(\frac12,t)\,\pi_{\Phi(t)}$ with the Gibbs measure $\pi_\Phi\propto e^{\Phi}$ of the current potential. Lemma T then reduces to the static
statement $\int\rho_2\,d\pi_\Phi\ge\theta\gamma^{-C}$ for radial $0\le\rho_2\le\theta\eta$ with $\int(\theta\eta-\rho_2)\le\pi\theta/2$, $\Phi=\chi(-\Delta)^{-1}\rho_2$. Test cases:
intact $\rho_2=\theta\eta$: $\pi_\Phi$ sits in $B_{C\gamma^{-1/2}}$ where $\rho_2=\theta$, ratio $\approx1$; eaten core $\rho_2=\theta\chi_{\{r_c<r\}}$ ($r_c\le r_1$): $\Phi$ is flat on
$B_{r_c}$ and $\approx\Phi(r_c)-\gamma(r-r_c)^2$ outside, ratio $\approx\sqrt{\pi/\gamma}/r_c\ge\gamma^{-1/2}$; partially eaten core $\rho_2=\theta\delta$ on $B_{r_c}$: ratio
$\approx\max\{\delta,\gamma^{-1/2}e^{-\gamma\delta r_c^2/4}\}\gtrsim\gamma^{-1}\log\gamma$. So the expected penalty is polynomial, $C\approx1$. KNRY's Discussion (§9)
describes exactly this "excessive concentration" of $\rho_1$ near the origin after transport ("As $\rho_2$ gets depleted near the origin the potential and
so the configuration of $\rho_1$ will adjust, but this process is not straightforward to control"); the heuristic says the adjustment costs a power of
$\gamma$, not more. The rigorous gap is a quantitative relaxation estimate for the Fokker–Planck flow in the slowly varying potential $\Phi(t)$
plus the static lower bound above; I did not prove either. **[failed to prove in this pass]**

### 5.4 Where the source's belief would fail **[conditional on Lemma T]**
Take $c=1$, $B\ge B_1(1)$ fixed, $\gamma=\chi=B$, $\theta=1$, $\epsilon=e^{-N}$, $M_0=B^2e^N$, $L=e^{N/2}$, $N\to\infty$. Then (1.6) holds
($M_0\epsilon/\gamma=B$, $\gamma=B$, $M_0/\theta=B^2e^N$) and $\chi\gamma/\epsilon=B^2e^N\ge1$. Proved: $\frac{L^2}{1024(N+2\log B+1)}<\tau_C\le\frac{4L^2}B+2$.
Given Lemma T: $a_T=\frac34N-O(\log N)-O_B(1)$, so $\tau_C\le(\frac13+o(1))L^2/N$. Then $\tau_C\gamma/L^2\to0$: (1.7) is **not** sharp up to
$\log\gamma$ there (its right side is $\asymp L^2/B$), and $\tau_C\not\approx L^2/\max\{\gamma,\log(\epsilon M_0)\}=L^2/B$. Since KNRY's $\tau_D\gtrsim L^2/\log(\epsilon M_0)=L^2/(2\log B)$,
chemotaxis would also give a large gain although $\gamma=B$ is **not** $\gg\log(\epsilon M_0)=2\log B$ — the gain comes from trapping (any $\gamma\ge\gamma_0$),
not from the speed of transport.

---

## 6. Relation to the sheet's question

The sheet asks whether $\tau_C\approx L^2/\max\{\gamma,\log(\epsilon M_0)\}$ up to lower-order terms, i.e. whether chemotaxis helps substantially only when
$\gamma\gg\log(M_0\epsilon)$.

- **Yes, wherever $L^2$ or $1/(\epsilon\theta)$ is at most polynomial in $\epsilon M_0$** (Corollary C(c), [proved]): $\tau_C\asymp_KL^2/\max\{\gamma,\log(\epsilon M_0)\}$ up to an
  additive constant, with no $\log\gamma$ correction. This covers the regimes the source has in mind (e.g. $1\ll\gamma\ll\epsilon M_0\ll e^\gamma$ with $L^2\le(\epsilon M_0)^K$)
  and, via the second alternative in Theorem A, all data with $\epsilon\theta\gtrsim(\epsilon M_0)^{-K}$, e.g. $\epsilon\theta\ge1$ whatever $L$. In the diffusion-dominated part
  ($\log(\epsilon M_0)\gg\gamma$) the upper bound $\tau_C\le4L^2/\log(\epsilon M_0)+2$ is new (KNRY's (1.7) gives only $L^2/\gamma+\log\gamma$), and it matches KNRY's lower bound
  $\tau_D\gtrsim L^2/\log(\epsilon M_0)$ for pure diffusion: there chemotaxis gains at most a constant factor over that bound. With the lower bound, when
  $\gamma\lesssim\log(\epsilon M_0)$ chemotaxis cannot beat $L^2/\log(\epsilon M_0)$ by more than a constant (in the polynomial regime); when $\gamma\gg\log(\epsilon M_0)$ it gives
  $\tau_C\asymp L^2/\gamma$, a gain by the factor $\gamma/\log(\epsilon M_0)$ over the $\tau_D$ lower bound.
- **Which logarithm.** For the lower bound the right quantity in general is $\log\min\{\epsilon M_0L^2,M_0/\theta\}$ (Theorem A; the $M_0/\theta$ branch is the
  arrival constraint); for the upper bound it is $\log(\epsilon M_0/\mathrm{poly}(\gamma))$ (Theorem B). For $\chi=0$ the right one is $\log(\epsilon M_0)$ (KNRY's $\tau_D$
  argument). With chemotaxis, $L^2$ enters through trapping (§5.1).
- **Gap regime** ($L^2$ and $1/(\epsilon\theta)$ super-polynomial in $\epsilon M_0$): open. Conditional on Lemma T, the lower bound is the truth and the sheet's
  formula fails there, as does the belief that (1.7) is sharp up to $\log\gamma$ (§5.4).
- **The additive $\log\gamma$** (target 3) is not needed (Corollary D, [proved]).

---

## 7. Numerics, ledger, what remains

**Numerics** (`code_G/check_G.py`, output `code_G/out_check_G.txt`; one core, nice 10, < 1 s). [numerical, evidence only]
$\min P(G_\mu\ge A)e^{A}\approx1.0$ over a grid of $\mu\in[1,10^5]$, $A>0$ (consistent with the proof of Lemma B1(i)); $P(G_\mu\ge\mu)=0.368,0.406,0.458,0.499$ at
$\mu=1,2,10,10^4$; $1-\pi r_1^2/\!\int e^{H-H(0)}=0.291,0.160,0.105,0.035$ at $\gamma=100,400,1000,10^4$, below the bounds used in Lemma B2
($0.58,0.29,0.18,0.06$).

**Claim ledger.**

| Claim | Tag |
|---|---|
| Lemma A1 (Lyapunov bound incl. the arrival branch $D\le2M_0e^{-\Lambda/8}$) | [proved] |
| Theorem A (lower bound with $\Lambda_A$; second alternative $M_0/\theta<\frac\pi4e^{\gamma/8}$) | [proved] |
| Remark A(a) non-radial version; A(b) drift/$\mu$ check | [proved] |
| Lemma B1 (Gamma-law arrival bounds) | [proved] (uses (K5)) |
| Lemma B2 (trapping, uniform in $u\ge\frac12$, $\gamma\ge1000$) | [proved] |
| Proposition P (pass-through with mass $m$, start $t'\ge\gamma^{-2}$) | [proved] (uses (K2), (K3)) |
| Theorem B ($\tau_C\le L^2/\max\{\gamma/4,4a\}+2$) | [proved] (uses (K1)–(K5)) |
| Corollary C (a), (b), (c) | [proved] |
| Corollary D (no additive $\log\gamma$; $\tau_C\asymp L^2/\gamma$ for $L^2\ge\gamma$ in the enlarged regime) | [proved] |
| Proposition T0 (trapped mass in the gap regime) | [proved] |
| Lemma T (trapped reaction) | missing; [heuristic] evidence §5.3; [failed] to prove |
| Theorem T, §5.4 (gap-regime formula; failure of the belief there) | [conditional on Lemma T] |
| Numerics of §7 | [numerical] |

**What remains.** (1) Lemma T (or any version with a sub-exponential penalty in $\log(1/(\epsilon\theta))$), which would settle the gap regime.
(2) An upper bound $\tau_D\lesssim L^2/\log(\epsilon M_0)$ for $\chi=0$ (not attempted), to turn the comparisons with $\tau_D$ in §6 into statements about the gain
$\tau_D/\tau_C$ rather than about KNRY's lower bound. (3) The order of $\tau_C$ when $L^2\le\gamma$ (our bounds give $O(1)$). (4) An audit of §3 (Lemma B2 and
Proposition P carry the new upper bounds) and of the hypothesis check for (K1) in §1.3.
