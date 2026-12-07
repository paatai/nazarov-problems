STATUS (2026-12-07 21:22 UTC, v1.3): locked note; claim ledger (§6) updated by constructor A (`constructor_A.md`, pass complete; ready for audit).
No claim is [proved] (nothing audited yet). Literature verdict on entry: PARTIALLY SOLVED (upper bound improved by Choi on R^2; no lower bound known).

# Target sqg-gradient-growth — true growth of the KNV gradient bound for critical SQG (P039-Q2, problem N165)

Tags: [proved] (pointer to a written proof; only after hostile audit + blind reconstruction, recorded in `AUDIT.md`),
[claimed] (complete written proof exists, audit pending), [conditional on X], [numerical] (evidence only), [failed], [to prove], [open].

## 1. Source (verbatim)
A. Kiselev, F. Nazarov, A. Volberg (KNV), *Global well-posedness for the critical 2D dissipative quasi-geostrophic equation*,
Invent. Math. 167 (2007), no. 3, 445–453; arXiv:math/0604185 (v1). TeX `data/src/P039/main.tex`; text `data/pdf/P039.txt`.

Equation, §1, p. 1 (TeX l. 74–84): $\theta_t=u\cdot\nabla\theta-(-\Delta)^\alpha\theta$, $u=(u_1,u_2)=(-R_2\theta,R_1\theta)$, "$R_1$ and $R_2$ are the
usual Riesz transforms in $\mathbb R^2$"; the critical case is $\alpha=\frac12$; data are $C^\infty$ periodic.

§1, Theorem and the remark after it, p. 2 (TeX l. 120–137):
> **Theorem.** The quasi-geostrophic equation with periodic smooth initial data $\theta_0(x)$ has a unique global smooth solution.
> Moreover, the following estimate holds:
> $$\|\nabla\theta\|_\infty\le C\|\nabla\theta_0\|_\infty\exp\exp\{C\|\theta_0\|_\infty\}\,. \qquad (1.2)$$
> At this moment we do not know how sharp the upper bound (1.2) is. On the other hand, any a-priori bound for $\|\nabla\theta\|_\infty$
> is sufficient for the proof of well-posedness.

Problem sheet: `problems/N165-sharpness-of-the-knv-double-exponential-gradient/problem.tex`; catalogue `catalog/papers/P039.md`
(block P039-Q2); openness `catalog/openness/F_operators_pde.md` (block "### P039-Q2").

## 2. Precise statement (interpretation fixed here)
**Equation.** $\Lambda=(-\Delta)^{1/2}$ (Fourier symbol $|k|$), $R_j=\partial_j\Lambda^{-1}$ (symbol $ik_j/|k|$; on $\mathbb R^2$,
$R_jf(x)=-\frac1{2\pi}\,\mathrm{p.v.}\!\int\frac{x_j-y_j}{|x-y|^3}f(y)\,dy$, since $\Lambda^{-1}$ has kernel $\frac1{2\pi|x|}$; the "usual" Riesz transform
is $-R_j$), $u=\nabla^\perp\Lambda^{-1}\theta=(-R_2\theta,R_1\theta)$, $\nabla^\perp=(-\partial_2,\partial_1)$, and
$$\textbf{(SQG}_1\textbf{)}\qquad \theta_t+u\cdot\nabla\theta+\Lambda\theta=0 .$$
On $\mathbb R^2$, $\Lambda f(x)=\frac1{2\pi}\mathrm{p.v.}\!\int\frac{f(x)-f(y)}{|x-y|^3}dy$ (the same formula holds for bounded smooth periodic $f$).
KNV's sign convention ($\theta_t=u\cdot\nabla\theta-\Lambda\theta$) is equivalent: $\theta\mapsto-\theta$ maps one to the other (both $u$ and
$\nabla\theta$ change sign), and so is the convention $\nabla^\perp=(\partial_2,-\partial_1)$ (reflection $x_2\mapsto-x_2$ composed with $\theta\mapsto-\theta$).
None of these changes $\|\theta\|_\infty$ or $\|\nabla\theta\|_\infty$, so $G$ below does not depend on the convention.

**Data classes.** (T) $\theta_0\in C^\infty(\mathbb T^2)$, $\mathbb T^2=(\mathbb R/2\pi\mathbb Z)^2$ (KNV; the period is irrelevant by scaling);
(R) $\theta_0$ in the Schwartz class $\mathcal S(\mathbb R^2)$ (Choi). In both classes the solution is global and smooth (KNV; Caffarelli–Vasseur;
Choi Main Thm 2 for (R)), and $\|\theta(t)\|_\infty\le\|\theta_0\|_\infty$, $\max\theta(t)\downarrow$, $\min\theta(t)\uparrow$ (maximum principle).

**The quantity.** For $\theta_0$ non-constant let $\mathcal R(\theta_0)=\sup_{t\ge0}\|\nabla\theta(t)\|_\infty/\|\nabla\theta_0\|_\infty$ and
$$G_{\mathbb T}(M)=\sup\{\mathcal R(\theta_0):\ \theta_0\in C^\infty(\mathbb T^2)\ \text{non-constant},\ \|\theta_0\|_\infty\le M\},\qquad G_{\mathbb R}(M)\ \text{the same over }\mathcal S(\mathbb R^2).$$
Elementary facts: $1\le G\le\infty$; $G$ is non-decreasing; $G_{\mathbb T}(M)<\infty$ (KNV), $G_{\mathbb R}(M)<\infty$ (Choi).
- *Scaling.* $\theta(x,t)\mapsto\theta(\lambda x,\lambda t)$ preserves (SQG$_1$), $\|\theta\|_\infty$ and $\mathcal R$ (gradients are multiplied by $\lambda$).
- *Constants.* On $\mathbb T^2$, $\theta+c$ solves (SQG$_1$) whenever $\theta$ does ($R_j$ and $\Lambda$ kill constants), so $\mathcal R(\theta_0)$ depends
  only on $\theta_0-\mathrm{mean}$, and $G_{\mathbb T}(M)$ is also the sup over data with $\frac12\mathrm{osc}\,\theta_0\le M$.
- *Large $M$ = vanishing viscosity.* If $\theta$ solves (SQG$_1$) and $c>0$, then $\Theta(x,s)=c^{-1}\theta(x,s/c)$ solves
  $\Theta_s+U\cdot\nabla\Theta+\varepsilon\Lambda\Theta=0$, $U=\nabla^\perp\Lambda^{-1}\Theta$, $\varepsilon=1/c$; with $c=M=\|\theta_0\|_\infty$:
  unit-amplitude data, viscosity $1/M$, time measured in eddy-turnover units $s=Mt$.

**Questions (Q).** (Q1) Is $G(M)\to\infty$ as $M\to\infty$? (Q2) Quantitative lower bounds: $G(M)\gtrsim\log M$? $\gtrsim M^a$? $\ge e^{cM}$?
$\ge\exp\exp(cM)$ (sharpness of KNV)? (Q3) Upper bounds: $G(M)\le e^{CM}$ (Choi's open remark), polynomial? (Q4) Small $M$: is $G\equiv1$
near $0$, and where is the threshold $M_c=\inf\{M:G(M)>1\}$? (Q5) $\mathbb T^2$ versus $\mathbb R^2$.

## 3. Known results (checked in the source unless marked "not re-checked")
- **K1 (KNV).** Theorem above, on $\mathbb T^2$. Method: preserved modulus of continuity $\omega(\xi)=\xi-\xi^{3/2}$ ($0\le\xi\le\delta$),
  $\omega'(\xi)=\gamma/(\xi(4+\log(\xi/\delta)))$ ($\xi>\delta$), $0<\gamma<\delta$ small (TeX l. 326–341), and the family $\omega_B(\xi)=\omega(B\xi)$;
  $\omega$ grows like $\gamma\log\log\xi$, hence $B\approx\|\nabla\theta_0\|_\infty\exp\exp(C\|\theta_0\|_\infty)$ and (1.2). Lemma (TeX l. 165–171): if $\theta$ has
  modulus $\omega$ then $u$ has modulus $A(\int_0^\xi\omega(\eta)\eta^{-1}d\eta+\xi\int_\xi^\infty\omega(\eta)\eta^{-2}d\eta)$. Only an upper bound; no example.
- **K2 (Choi).** H. Choi, Nonlinearity 36 (2023) 2166–2192, arXiv:2112.06416, *Main Theorem 2* (checked in the arXiv text): critical SQG,
  $\theta_0\in\mathcal S(\mathbb R^2)$: unique global smooth solution and, for any $\gamma>1$,
  $\|\nabla\theta\|_{L^\infty_{t,x}}\le C\|\nabla\theta_0\|_\infty\exp(C\|\theta_0\|_\infty^\gamma)$ ($C=C_\gamma$). In the proof the exponent is $1+\frac1\beta$, and:
  "Since there is no control for constants as $\beta^{-1}\to0$, we do not know how to improve it to $C\exp(C\|\theta_0\|_{L^\infty})$." Tool:
  Constantin–Vicol nonlinear maximum principle + an explicit modulus of continuity. Periodic case not written. So $G_{\mathbb R}(M)\le C_\gamma e^{C_\gamma M^\gamma}$.
- **K3 (global regularity, other proofs; not re-checked).** Caffarelli–Vasseur, Ann. Math. 171 (2010) 1903–1930 (De Giorgi);
  Kiselev–Nazarov, "A variation on a theme of Caffarelli and Vasseur" (J. Math. Sci. 166 (2010)); Constantin–Vicol, GAFA 22 (2012) 1289–1321
  (nonlinear maximum principle: for $f=\partial\theta$, $f\Lambda f-\frac12\Lambda f^2=\frac12D(f)$, $D(f)(x)=\frac1{2\pi}\int\frac{(f(x)-f(y))^2}{|x-y|^3}dy\ge\frac{|f(x)|^3}{c\|\theta\|_\infty}$).
  Small data: Constantin–Córdoba–Wu, Indiana Univ. Math. J. 50 (2001) (global smooth solutions for small $\|\theta_0\|_\infty$).
- **K4 (growth for the critical dissipative equation).** D. Guo, X. Luo, arXiv:2512.08816 (checked), Thm 1.1: on $\mathbb R^2$ or $\mathbb T^2$, for every
  $\varepsilon>0$ there are $\theta_0\in C_c^\infty$ with $\|\theta_0\|_{H^{1-\varepsilon}}\le\varepsilon$ and $T\le\varepsilon$ with $\|\theta(T)\|_{H^1}/\|\theta_0\|_{H^1}\ge\varepsilon^{-1}$
  (Remark 1.3: also $H^s$, $s>1$). Mechanism: radial vortex + high-frequency angular wave sheared by differential rotation. This is an
  $L^2$-gradient ratio; it does **not** bound $G$ (no $L^\infty$-gradient statement; $\|\theta_0\|_\infty$ is large there).
- **K5 (inviscid SQG, $\varepsilon=0$; growth results, checked in the arXiv texts).**
  - Kiselev–Nazarov, energy pump (Abel Symp. 7 (2012) 175–179, arXiv:1106.4591), Thm 1.1: $s\ge11$, any $A$: trigonometric-polynomial data with
    $\|\theta_0\|_{H^s}\le1$ and $\limsup_t\|\theta(t)\|_{H^s}\ge A$ (small perturbation of a stable shear; quasilinear). $H^s$ only.
  - He–Kiselev, Duke Math. J. 170 (2021), arXiv:1903.07485, Thm 1.1: odd-odd periodic data with $\sup_{t\le T}\|\nabla^2\theta\|_\infty\ge e^{\gamma T}$ for all $T$
    (or blow-up); Remark: $C^{1,\gamma}$ growth. Not $\|\nabla\theta\|_\infty$.
  - **Drivas–Elgindi–Jeong**, "Twisting in Hamiltonian flows and perfect fluids", Invent. Math. (2024), arXiv:2305.09582, **Thm 3.10** (with $\alpha=\frac12$
    = SQG): if $\omega_0$ on $\mathbb T^2$ is odd in $y$, sufficiently close in $L^2$ to $\sin y$, and has two distinct level sets in $[-\pi,\pi]\times[0,\pi]$
    with different values and enclosing areas sufficiently close to $2\pi^2$, then the solution either becomes singular in finite time or
    $\|\nabla\omega(t)\|_{L^1}\ge ct$ as $t\to\infty$. (Existence of smooth such data is asserted in their proof.) Combined with the
    Beale–Kato–Majda-type criterion of Constantin–Majda–Tabak (Nonlinearity 7 (1994); not re-checked: a smooth solution continues as long as
    $\int_0^T\|\nabla\theta\|_\infty<\infty$) this gives **inviscid data on $\mathbb T^2$ with $\sup_t\|\nabla\theta(t)\|_\infty=\infty$**. No rate, no control of higher norms.
  - Jeong–Kim, Anal. PDE 17 (2024) 133–170, arXiv:2107.07739: Thm A (strong $H^2$ norm inflation from $C^\infty$ data with $\|\theta_0\|_{H^2\cap W^{1,\infty}}<\epsilon$),
    Thm B (non-existence in $L^\infty_tH^2$); Remark 1.1: same for $W^{1+2/p,p}$, $p>1$, endpoint $p=\infty$ ($W^{1,\infty}$) only sketched, $\mathbb R^2$ possible;
    Remark 4.3: non-existence in $W^{1,\infty}$ "follows directly". Córdoba–Martínez-Zoroa, arXiv:2107.07463: strong ill-posedness in $C^k$, $k\ge2$
    (on $\mathbb R^2$), in $H^s$, $s\in(\frac32,2]$; $W^{1,\infty}$ only in a remark. Elgindi–Masmoudi, ARMA 235 (2020), arXiv:1405.2478, §9.2 (as quoted by Jeong–Kim):
    mild $W^{1,\infty}$ ill-posedness of SQG near some steady states (perturbation jumps by $c>0$; not a large ratio).
  - Córdoba, Ann. Math. 148 (1998): no blow-up by collapse of a simple hyperbolic saddle (inviscid; not re-checked). Numerics of the
    Constantin–Majda–Tabak saddle data show very fast (about double-exponential) but finite inviscid gradient growth (not re-checked).
- **K6 (2D Euler analogues, not re-checked).** Kiselev–Šverák, Ann. Math. 180 (2014): double-exponential growth of $\nabla\omega$ in a disk
  (boundary essential); Zlatoš, Adv. Math. 268 (2015): exponential growth on $\mathbb T^2$; Denisov, DCDS 23 (2009): superlinear growth on $\mathbb T^2$.
- **Lower bounds on $G$:** none in the literature (openness check of 2026-12-06): only $G\ge1$.

## 4. Case split / sub-questions
- **S1 Small $M$ (Q4).** Expected: $G(M)=1$ for $M\le m_0$ (Lipschitz norm non-increasing), via the nonlinear maximum principle (K3):
  at a maximum of $|\nabla\theta|$ the dissipation $\gtrsim|\nabla\theta|^3/\|\theta\|_\infty$ beats the stretching $\lesssim|\nabla\theta|^3\|\theta\|_\infty^{1/2}$. Tractable.
- **S2 Threshold.** $G(M)>1$ for some explicit $M$: an explicit datum whose strain is compressive along $\nabla\theta_0$ at the maximum of
  $|\nabla\theta_0|$, plus a first-order-in-time computation. Tractable; needs a rigorously located maximum.
- **S3 Qualitative growth (Q1).** By the vanishing-viscosity rescaling, $\lim_M G(M)\ge$ the supremal Lipschitz growth ratio of smooth
  *inviscid* solutions; K5 (Drivas–Elgindi–Jeong) makes the latter infinite on $\mathbb T^2$. Tractable on $\mathbb T^2$; on $\mathbb R^2$ needs an
  $\mathbb R^2$ inviscid example (Jeong–Kim $W^{1,\infty}$ remark, or a periodic-to-plane localization lemma).
- **S4 Quantitative lower bounds (Q2).** Heuristics: hyperbolic saddle with strain $\sim M/\ell$ compresses until the layer width is $\sim\ell/M$:
  $G\gtrsim M$; a sheared high-frequency wave (Guo–Luo/Kiselev–Nazarov geometry) gives linear-in-time growth until dissipation wins at
  $s\sim(M/N)^{1/2}$: $G\gtrsim M^{1/2-}$. Rigour requires a pseudo-solution with error control in the *non*-quasilinear regime (perturbation
  gradient $\ge$ background gradient), which is the hard part. Hard.
- **S5 Upper bounds (Q3).** $e^{CM}$ on $\mathbb R^2$ (Choi's open remark), Choi's argument on $\mathbb T^2$, polynomial bounds. Not attacked by A.
- **S6 Sharpness of KNV ($G\ge\exp\exp(cM)$).** Already false on $\mathbb R^2$ (K2); on $\mathbb T^2$ open but very likely false.

## 5. Forbidden / false routes
- F1 Data in one Fourier shell $\{|k|=r\}$, radial data, or functions of one variable: exact solutions $\theta(t)=P_t*\theta_0$ (Poisson semigroup;
  $u\cdot\nabla\theta\equiv0$), so $\|\nabla\theta(t)\|_\infty\le\|\nabla\theta_0\|_\infty$: never any growth.
- F2 Quasilinear (small-amplitude) perturbations of a fixed background: the ratio $\to1$ as the perturbation $\to0$. A large ratio needs the
  perturbation gradient to dominate the background gradient, i.e. leaving the regime controlled by Kiselev–Nazarov-type arguments.
- F3 Growth of $H^s$ ($s>1$), $C^2$, $C^{1,\gamma}$ or $H^1$ norms (K4, K5) does not give growth of $\|\nabla\theta\|_\infty$.
- F4 The KNV/Choi modulus-of-continuity method only yields upper bounds.
- F5 A first-order Taylor expansion at $t=0$ can only give $G>1$, never $G\to\infty$; iterating it needs control of the evolved datum.
- F6 Vanishing viscosity gives rates only with quantitative control of the inviscid solution (Sobolev norms on the growth interval);
  the Drivas–Elgindi–Jeong input is purely qualitative.
- F7 Odd-odd symmetry pins a stagnation point at $0$ but forces $\nabla\theta(0,t)=0$; growth has to be measured off the stagnation point.

## 6. Claim ledger (updated by the constructor at the end of the pass; pointers to `constructor_A.md`)
| id | claim | tag | where |
|---|---|---|---|
| C1 | $G_{\mathbb T}(M)=G_{\mathbb R}(M)=1$ for $M\le m_0=(c_D/(8\alpha_1\sqrt{\alpha_2}))^{2/3}\approx0.0608$ (Lipschitz norm non-increasing) | [claimed] (probably folklore; literature check pending) | constructor_A §3, Thm 2 |
| C2 | $G_{\mathbb T}(M)>1$ and $G_{\mathbb R}(M)>1$ for $M>\frac{32}3$; for $\theta_0=\frac M2(f(x_1)-f(x_2))$, $f=\sin x+\frac14\cos2x$: $\frac{d^+}{dt}\log\|\nabla\theta\|_\infty(0)=\frac M8-\frac43$ | [claimed] | §4, Thm 3, Thm 3$'$ |
| C3 | $\lim_{M\to\infty}G(M)\ge\|\nabla\Theta(S)\|_\infty/\|\nabla\Theta_0\|_\infty$ for every smooth inviscid solution on $[0,S]$ ($\mathbb T^2$ and $\mathbb R^2$) | [claimed] (two proofs) | §2, Prop 2.1, Lemmas 2.2–2.4 |
| C4 | $\lim_{M\to\infty}G_{\mathbb T}(M)=\infty$ (C3 + Drivas–Elgindi–Jeong Thm 3.10 + Constantin–Majda–Tabak criterion) | [claimed] | §2, Thm 1 |
| C5 | $G_{\mathbb R}(M)\to\infty$ | [conditional on (E$_{\mathbb R}$): an $\mathbb R^2$ inviscid Lipschitz-growth example] | §5 |
| C6 | a quantitative rate ($\log M$, $M^a$) | [open]; missing Lemma Q (inviscid growth with explicit Lipschitz history $\int\|\nabla\Theta\|_\infty$ and final Hessian) | §6 |
| C6a | explicit conditional rate: $G_{\mathbb T}(M)\ge K$ for $M\ge\frac{27\kappa_0}4S_KP_Ke^{L_K}H_K^2/(Ka_K)^3$ | [claimed] | §6, Prop 6.1 |
| C6b | two-sided Type-I inviscid blow-up with polynomial Hessian control $\Rightarrow G_{\mathbb T}(M)\gtrsim M^a$ | [claimed] | §6, Cor 6.3 |
| C6c | odd-odd saddle: $\partial_1\theta/u_2$ changes along the separatrix only by $\exp(-\int\partial_su_2/u_2)$ (transported for a passive scalar on a frozen saddle), so bounded Lipschitz amplification; Mechanism A as stated | [claimed] (identity); [failed] (mechanism) | §6, Lemma 6.2 |
| C7 | growth ratios $\mathcal R(M)$ for the C2 datum and the Constantin–Majda–Tabak saddle datum ($\mathcal R_{\max}=1.43$, resp. $2.74$, at $M=64$; for the saddle datum $\mathcal R_{\max}\approx M/24$ on $32\le M\le96$; inviscid proxies $\ge3.6$ by $s=16$, resp. $\ge31$ by $s=11$ with super-exponential growth); check of the C2 rate formula; check of the C1 inequalities | [numerical] | §7, `code_A/` |
| C8 | threshold $M_c\le4.4$ (optimised separable profiles, first-order criterion) | [numerical] | §4 |

## Fixes after the hostile audit and the blind reconstruction (2026-12-07 14:41 PT)
- Theorem 1 rests on Drivas–Elgindi–Jeong arXiv:2305.09582v3 (2 Dec 2026, unrefereed; the published twisting theorems are false as stated; the
  corrected statement near sin x_2: blow-up or ‖∇ω‖_{L¹} ≥ c_0 t; final topological step sketched) — tag Theorem 1 as conditional on it.
- Theorem 2: m_0 = 0.060839 (not 0.06085); credit Constantin–Vicol 2012; the blind proves the larger threshold 0.112. Lemma 2.3 is Wu 1997, Thm 2.3.
- Theorem 3′ (ℝ²): the cut-off must be adapted (blind). Proposition 6.1: factor ‖∇Θ_0‖_∞^{−3}, C = 64/√π; Corollary 6.3 needs a Hessian bound and gives
  G ≳ M^{1/(2+c_2)}.

