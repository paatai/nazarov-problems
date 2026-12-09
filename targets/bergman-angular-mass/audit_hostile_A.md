# Hostile audit of constructor A — bergman-angular-mass (N062, Marshall–Smith angular mass inequality without univalence)

Curated by Paata Ivanisvili

Object audited: `constructor_A.md` (first pass, 2026-12-09), its code `code_A/`, and ledger rows A1–A6, B1–B3, C1–C5 of `NOTE.md`.
Problem statement: `problems/N062-marshall-smith-angular-mass-inequality-without-u/problem.tex`.
Scratch code and outputs are in `code_hostile_A/`. Everything ran with at most 2 threads at `nice -n 10`, and nothing was written to `code_A/`:
- `interval_constants.py` / `.out`: ball arithmetic (Arb, 256 bits) for $g(\alpha)$, $\alpha^*$, $\Phi_\alpha$, the A4 constant, every
  threshold, and the A1 table. The Arb ${}_2F_1$ is cross-checked against an independent series with a rigorous tail bound.
- `lemma_checks.py` / `.out`: mpmath quadrature of Lemma 1.3 for $\alpha\in\{0.69,1.14,3\}$ and $|w|\in\{0,.5,.84,.95\}$. Also a check of
  Lemma 1.2 and of the A4 identity $P_\alpha(2u)=f+f(0)$ on a test function with $\operatorname{Im}f(0)=0$, $f(0)\ne0$.
- `lp_cap_check.py` / `.out`: the three-arc measure in closed form; an independent $1440\times1440$ LP for $M(\varepsilon)$; and
  certified feasible measures, using the exact minimum over all $\beta$.
- `spot_numerics.py` / `.out`: re-evaluation of eight stored optimisers (B2, B3, C4, C5) on two independent grids. It also reports the
  balance $|\int f|/\|f\|_1$ and the per-function A1 slack over 24 rotations.
- `c00_spot.py` / `.out`: the A5 lower bounds.
- `os88_direct.py` / `.out`: the explicit bound contained in OS88 §2, compared with A1.
- `lit_search.py` / `.out`: arXiv API and OpenAlex queries. Paper copies used for reading are kept in `/tmp` only.

## Verdicts at a glance

| Item | Claim(s) | Verdict |
|---|---|---|
| 1 | Theorem A1, both ranges; LP remark; table §1.3 | **VALID WITH FIXES** (m1: two table entries rounded up; m2: optimiser description) |
| 2 | Lemmas 1.2, 1.3, Theorem A2; $g(1.14)<5.0543$, $g(1)=16/\pi$ | **VALID** (m4: cite Liu 2015 for Lemma 1.3) |
| 3 | Theorem A4, $C_0\le5.6114$ | **VALID** |
| 4 | A2′ ($83.697^\circ$, table, $\delta(\pi/2)\ge0.0989$); A3 (duality, "at most $84.39^\circ$") | A2′ **VALID** (with m1). A3 **VALID WITH FIXES** as a conditional statement (m3); $84.39^\circ$ is correct |
| 5 | A6 (linear-moment cap) | **VALID**. The rigorous part is proved; the LP part is labelled numerical, and its two thresholds hold (certified feasible measures) (m7) |
| 6 | B1, C1, C2, C3 | **VALID** |
| 7 | Numerics B2, B3, C4, C5 (and A5) | **VALID as evidence**: labelled [numerical], and every stored optimiser reproduces (m5: outward rounding; m6: A5 table) |
| 8 | Novelty | A1 is **KNOWN in substance**: OS88 §2 contains a direct proof with an explicit bound (S1). The constants of A2/A4, the number $83.70^\circ$, and A6, B1, C2 are NEW AS FAR AS WE CAN TELL, all incremental or elementary |

## Issues, ranked

**Fatal.** None found.

**Serious.** One, about novelty and attribution only. It does not affect any mathematical verdict.
- **S1 (A1 is the Ortel–Smith argument; it does not originate here).**
  - *What OS88 does.* Ortel and Smith, Proc. AMS 104 (1988), §2, pp. 500–501, prove Lemma 1. On p. 500 they assume without loss
    of generality that $f_n(0)=0$, and they set $\Omega_n=\{-f_n\in S(\pi-\theta_1)\}$. In the second alternative,
    $\liminf\int_{\Omega_n}|f_n|=0$, they write (p. 501, "since $f_n(0)=0$")
    $\int|\operatorname{Re}f_n|=2\int_{\operatorname{Re}f_n<0}|\operatorname{Re}f_n|\le2C(\mathbf B)|\tan(\theta_1-\frac\pi2)|\int|\operatorname{Re}f_n|+2\int_{\Omega_n}|\operatorname{Re}f_n|$.
    From this they conclude $\|f_n\|_1\to0$, a contradiction.
  - *Why this is A1.* That alternative never uses locally uniform convergence. It is a direct linear-moment proof with no
    quasiconformal input, and its only inputs are the balance and $\|f\|_1\le C\|\operatorname{Re}f\|_1$ applied to functions with
    $f(0)=0$. These are exactly A1's two inputs. After a rotation it gives
    $\delta(\varepsilon)\ge\frac{1-2C\cot\varepsilon}{2C}>0$ for $\varepsilon>\frac\pi2-\arctan\frac1{2C}$, with $C=C_{00}$ allowed.
  - *What remains new.* With $C(\mathbf B)<7$ this is an explicit range, $\varepsilon>85.914^\circ$, from 1988 and without the MS99
    duality. With A2's $5.0543$ it gives $84.350^\circ$ (`os88_direct.out`). A1 is the LP-sharp version of the same argument: the
    $\arcsin\frac1{2C-1}$ constant of Huang in place of $\arctan\frac1{2C}$. That gains $0.65^\circ$ at $C=5.0543$ (from $84.35^\circ$
    to $83.70^\circ$), and roughly doubles the bound near the threshold ($0.0223$ vs $0.0114$ at $85^\circ$). The bounds coincide at
    $90^\circ$, both $1/(2C)$.
  - *Claims to change.* "Direct proof with no quasiconformal input" and "replacement of $C_0$ by $C_{00}$", both claimed NEW in
    `constructor_A.md` (line 27, §5 row A1 at line 583) and in `NOTE.md` (line 3, ledger A1, and the novelty lines 180–182), are
    already in OS88's proof.
  - **Fix (fully specified).**
    - Replace the novelty cell of row A1 (line 27) and §5 row A1 (line 583) by: "KNOWN in substance: OS88 §2 (second alternative of
      the proof of Lemma 1) is a direct proof of $\delta(\varepsilon)\ge\frac{1-2C\cot\varepsilon}{2C}$ from the balance and $C(\mathbf B)$
      applied to $f(0)=0$; Hu93 has A1's threshold. NEW AS FAR AS WE CAN TELL: the LP-sharp primal bound A1 and its explicit form
      (minor)."
    - In §5 row A2′ (line 585), add: "OS88's own argument with $C<7$ gives $85.91^\circ$ directly; with A2 it gives $84.35^\circ$."
    - In `NOTE.md` line 3 and lines 180–182, replace "a direct proof" by "an LP-sharp form of the Ortel–Smith linear-moment argument".

**Minor.** Each is fully specified.
- **m1 (A1 table, `constructor_A.md` line 144).**
  - Two entries are rounded *up* past the certified bound. At $84^\circ$ the table prints $0.0053$ but the bound is
    $[0.0052907901\pm3\cdot10^{-13}]$, or $0.0052926$ with $g(\alpha^*)$. At $86^\circ$ it prints $0.0388$ but the bound is
    $[0.0387746845\pm3\cdot10^{-13}]$.
  - Print $0.00529$ and $0.0387$. The other seven entries are certified to be at most the bound (`interval_constants.out`).
- **m2 (A1 remark, lines 72–74).**
  - "attained by the three-atom measure … when $C_{00}$ takes its extreme value" is imprecise. For $\cos\varepsilon<\frac1{2C-1}$ the
    LP minimum $m_1$ is attained by a four-atom measure: mass $m_1$ at $0$, $\frac12(1-m_1-\frac1{2C})$ at each of $\pm\varepsilon$,
    and $\frac1{2C}$ at $\pi$. It is balanced and has $\int|\cos\phi|\,d\nu=1/C$ exactly. The three-atom measure is the special case
    $m_1=0$, at the threshold $\cos\varepsilon=\frac1{2C-1}$.
  - Replace the sentence by that description, and add: "sharp for the LP only, not for $\delta$".
- **m3 (A3 proof, §1.5 step (2), line 198).** Choose $n_j>n_{j-1}$; otherwise $\mu_{f_{n_j}}(\Sigma_\varepsilon)<2^{-n_j}$ need not tend to 0.
  This is possible because by (1), $\int_{|z|\le s}|f_n|\to0$ as $n\to\infty$. Insert "with $n_j>n_{j-1}$".
- **m4 (Lemma 1.3, §1.2).**
  - The exact supremum $\sup_w\int|K_\alpha(\cdot,w)|\,dA=\frac{(\alpha+1)\Gamma(\alpha)}{\Gamma(1+\alpha/2)^2}$ is C. Liu, J. Funct. Anal.
    268 (2015), Thm 1.3(ii), with $n=1$, $t=0$, $c=\alpha$. The ${}_2F_1$ formula itself is classical (Forelli–Rudin).
  - Add this citation in §1.2 and in the §5 row A2/A4.
- **m5 (numerical bounds rounded inward).**
  - *90°.* The stored 90° optimiser (`sector_min_eps90.json`, $n=24$) has ratio $0.38429$ on both of my grids, and $0.38432$ on the
    constructor's own check grid (`analyse_opt_hi.out` line 55). Yet the text prints $\delta_{24}(90^\circ)\le0.3842$
    (`constructor_A.md` lines 303 and 359, `NOTE.md` line 171) and $\delta(90^\circ)\le0.384$ (line 147). Print $0.3843$ and $0.385$.
  - *Half-plane.* $\delta_{H,21}(45^\circ)\le0.1788$ (lines 41 and 540, `NOTE.md` line 177) is below my values $0.17887$ / $0.17888$.
    Print $0.1789$.
- **m6 (A5 table, lines 228–235).**
  - The low-degree entries are not degree-$n$ maxima. A quick Nelder–Mead search finds $1.790202$ at degree 3, for
    $i(z-(0.6627-0.0004i)z^3)$, essentially $i(z-0.6627z^3)$, against the printed $1.7807$. At degree 4 it finds $1.844231$ for the **non-odd**
    $i\,(z-0.5355z^2-0.5810z^3+0.5284z^4)$, against $1.7902$ (`c00_spot.out`). So "the maximisers are essentially odd" is an artifact of
    the search.
  - Relabel the table "best found", drop the oddness sentence, and store the degree-16 maximiser with phases in `code_A/`. Only the
    moduli $|c_k|$ are saved now, so $2.1354$ cannot be re-evaluated from saved data.
  - The lower bound $C_{00}\ge2.135$ is unaffected, since it can only increase. Nothing proved depends on it.
- **m7 (`code_A/linear_cap.out` line 19).** "C = 1.5708: … eps_lin ~ 1.000 deg" is a bisection artifact: for $\varepsilon\le30^\circ$,
  $M(\varepsilon)=2/\pi=1/C$ is an exact tie. The text correctly says $30^\circ$. Delete the line, or print "$\le30^\circ$ (tie)".

## Item 1 — Theorem A1 (line by line)
- **Step 1.** $\int_0^{2\pi}f(\rho e^{it})dt=2\pi f(0)=0$ gives $\int_{|z|<R}f=0$, and dominated convergence gives $\int_{\mathbb D}f=0$.
  So $\int u^+=\int u^-=\frac12\|u\|_1$. Correct.
- **Step 2.** $\|u\|_1\ge1/C_{00}$ when $\|f\|_1=1$ and $f(0)=0$; this is the definition, and $C_{00}<\infty$ by A2. Correct.
- **Step 3, case (i).**
  - Pointwise bounds: $u^+\le|f|$ on $E_1$; $0\le u=|f|\cos\phi\le c|f|$ on $E_2$; $u<0$ on $E_3$. The sets $\{f=0\}$ and
    $\{|\phi|=\varepsilon\}$ are handled correctly ($E_2$ is the closed side).
  - So $\frac1{2C}\le m_1+cm_2$ and $\frac1{2C}\le m_3$. Eliminating $m_2\le1-m_1-\frac1{2C}$ uses $c\ge0$, and gives
    $(1-c)m_1\ge\frac{1+c}{2C}-c$. This is the claim, positive iff $c<\frac1{2C-1}$. At $\varepsilon=\pi/2$ it equals $\frac1{2C}$,
    consistent with (ii).
- **Step 3′, case (ii).**
  - $\{|\phi|<\pi/2\}\subset\Sigma_\varepsilon$ gives $m\ge\frac1{2C}$.
  - On $\{|\phi|\ge\varepsilon\}$, $u\le c|f|$ with $c\le0$, so $\int u^-\ge|c|(1-m)$. Since $\int u^-=\int u^+\le m$, this gives
    $m\ge\frac{|c|}{1+|c|}$. Correct.
- **Independent consistency test.** For each of the eight stored optimisers and 24 rotations $e^{i\beta}f$, I evaluated the A1
  inequality with that function's own ratio $R=\|f\|_1/\|\operatorname{Re}f\|_1$ in place of $C_{00}$. The minimum slack is $+0.10$
  (`spot_numerics.out`).
- **Table and remark.** See m1 for the table and m2 for the remark. The claim "using all rotations improves the threshold by less than
  $0.05^\circ$" is confirmed in the needed direction (item 5).

## Item 2 — Lemmas 1.2, 1.3 and Theorem A2
- **Lemma 1.2.**
  - For fixed $z$ the kernel series converges uniformly in $w$, and the orthogonality relations are correct.
  - $(\alpha+1)c_nB(n+1,\alpha+1)=(\alpha+1)\frac{\Gamma(n+2+\alpha)}{\Gamma(2+\alpha)n!}\cdot\frac{n!\Gamma(\alpha+1)}{\Gamma(n+2+\alpha)}=1$.
    Domination by $|a_nz^n|$ lets $R\to1$.
  - $P_\alpha\bar f=\overline{f(0)}$. Correct for $\alpha\ge0$.
  - Quadrature agrees with $P_\alpha(2u)=f+f(0)$ to 10 digits (`lemma_checks.out`).
- **Lemma 1.3.**
  - $\sum\frac{(a)_n^2}{(n!)^2(n+1)}x^n={}_2F_1(a,a;2;x)$ since $(2)_n=(n+1)!$.
  - Euler's transformation with $c-a-b=-\alpha$ is correct.
  - The coefficients $((1-\frac\alpha2)_n)^2/((2)_nn!)$ are $\ge0$ even for $\alpha>2$, because they are squares.
  - Gauss's summation applies since $\alpha>0$.
  - Quadrature agrees with the closed form to $10^{-20}$ relative accuracy (`lemma_checks.out`).
- **Theorem A2.** $P_\alpha(2u)=f+\overline{f(0)}=f$; Tonelli then gives $\|f\|_1\le2\sup_w\int|K_\alpha(\cdot,w)|\cdot\|u\|_1=g(\alpha)\|u\|_1$. Correct.
- **Constants, certified.**
  - $g(1.14)=[5.05422741311\pm2.1\cdot10^{-12}]<5.0543$.
  - $g(1)=4/\Gamma(3/2)^2=16/\pi$ exactly, and $g(2)=6$.
  - $\alpha^*=[1.14078006059074\pm2.2\cdot10^{-15}]$ and $g(\alpha^*)=[5.05422633173228\pm3.7\cdot10^{-16}]$.

## Item 3 — Theorem A4
- If $f(0)=a\in\mathbb R$, then $P_\alpha(2u)=f+\bar a=f+a$.
- $\|f\|_1\le\|f+a\|_1+\pi|a|$. The mean value over $|w|<s$ gives $\pi|a|\le s^{-2}\int_{|w|<s}|u|$.
- The weight $\Phi_\alpha(|w|)+s^{-2}\mathbf 1_{|w|<s}$ is at most $\max\{g(\alpha),\Phi_\alpha(s)+s^{-2}\}$ by monotonicity. Correct.
- The condition $\operatorname{Im}f(0)=0$ is the one in the definition of $C(\mathbf B)$ in OS88 (p. 498), MS99 (p. 95) and Huang. The
  proof handles $a\ne0$, rather than silently using $f(0)=0$.
- **Certified.**
  - $\Phi_{0.69}(0.84)+0.84^{-2}=[5.61132898042\pm5\cdot10^{-12}]$ and $g(0.69)=[5.58677119637\pm3\cdot10^{-12}]$, both $<5.6114$.
  - Arb's ${}_2F_1(0.655,0.655;2;0.7056)$ equals the independent series value $1.2408566332320745803$.
- **Remark.** The crude bound $C_0\le g(\alpha)+1$ (the case $s\to1$, using $\pi|u(0)|\le\|u\|_1$), e.g. $16/\pi+1$, would give only
  $84.87^\circ$ via Hu93, so the $s$-refinement matters.

## Item 4 — A2′, A3 and the comparison
All thresholds below are certified (`interval_constants.out`).
- **A2′.**
  - $\varepsilon_A=\arccos\frac1{2\cdot5.0543-1}=83.6969999^\circ$, or $83.6968976^\circ$ with $g(\alpha^*)$. The opening is
    $167.394^\circ$.
  - $\delta(\pi/2)\ge\frac1{2\cdot5.0543}=0.0989257\ge0.0989$.
  - A2′ is fully rigorous: it uses only A1 and A2.
- **Comparison.**

  | route | threshold |
  |---|---|
  | Hu93 + $C_0<7$ | $85.5883^\circ$ |
  | OS88 + $C_0<7$ | $85.9144^\circ$ |
  | Hu93 + A4 | $84.3863^\circ$ ("at most $84.39^\circ$": **correct**) |
  | OS88 + A4 | $84.9081^\circ$ |
  | OS88 argument + A2 | $84.3504^\circ$ |
  | A1 + A2 | $83.6970^\circ$ |

- **Is A1 really better than A3?**
  - Yes. It is unconditional and gives an explicit $\delta$.
  - But its whole numerical advantage over A3 is $C_{00}\le5.0543$ versus $C_0\le5.6114$ in the same formula. OS88's proof applies
    $C(\mathbf B)$ only to functions with $f_n(0)=0$ (p. 500), so OS88's Theorem 1 holds with $C_{00}$. The same is likely for Hu93,
    whose proof was not seen. In that case A3 with $C_{00}$ would also give $83.697^\circ$.
  - "A1 supersedes A3" is right. "$83.70^\circ$ vs $84.39^\circ$" should be described as a difference of constants, not of methods.
- **Proof of A3.** I checked it step by step.
  - (1): the normal family bound $|f|\le\|f\|_1/(\pi(1-|z|)^2)$, then Fatou on the open sector, then the open mapping theorem at $0$.
  - (2): the annuli are disjoint and $\int_{\mathbb D\setminus A_j}|f_{n_j}|<2^{-j}$; see m3.
  - (3): $\kappa\in\frac12\overline{\Sigma_{\pi-\varepsilon}}\cup\{0\}$. We have $A_j\setminus B_j\subset\{f_{n_j}\in\Sigma_\varepsilon\}$,
    and $\int\kappa g_j\ge\frac12(1-2^{-j}-2^{-n_j})-2^{-j-1}\to\frac12$. So the Hamilton–Krushkal–Reich–Strebel condition (2) holds.
  - (4): take $\theta\in(\max(\pi-\varepsilon,\pi/2),\theta_H)$, so $|\kappa|=\frac12$ a.e., which contradicts $\kappa=0$ on $|z|<\frac12$.
  - Huang 1994 (RIMS Kôkyûroku 882), Thm 3, has the quoted statement; the case $k'=0$ is the one used.
  - I read OS88 Theorem 1 (p. 498, range $\arctan\frac1{2C(\mathbf B)}$) and its proof. So the OS88 variant of A3 ($84.91^\circ$) is
    **unconditional**. The constructor's remark that OS88 was not seen can be updated.

## Item 5 — A6
- **Rigorous part.**
  - The three-arc measure has density $1/\pi$ on $[\frac\pi6,\frac\pi2]\cup[\frac{5\pi}6,\frac{7\pi}6]\cup[\frac{3\pi}2,\frac{11\pi}6]$.
    Modulo $\pi$ the arcs tile an interval of length $\pi$, so $\int|\cos(\phi+\beta)|d\nu=2/\pi$ for every $\beta$.
  - Its mass is 1, it is balanced, and it vanishes on $\Sigma_{\pi/6}$. In closed form, the maximum deviation over $10^5$ values of
    $\beta$ is $10^{-15}$.
  - With $C_{00}\ge\pi/2$, (L1)+(L2) admit a measure with no mass in $\Sigma_\varepsilon$ for $\varepsilon\le30^\circ$. Correct.
  - $M(\varepsilon)\le\frac{2c}{1+c}$ from $\beta=0$ is correct.
- **LP part**, labelled [numerical].
  - My independent LP ($1440\times1440$, HiGHS) reproduces the §1.4 table to $10^{-6}$:
    $0.636620$, $0.634916$, $0.620368$, $0.577350$, $0.478970$, $0.397198$, $0.291416$.
  - For the direction actually claimed, "nothing below", one needs a lower bound on $M$. Between consecutive breakpoints,
    $g(\beta)=\sum\nu_k|\cos(\phi_k+\beta)|$ is a positive sinusoid, hence concave, so its exact minimum over all $\beta$ is attained
    at a breakpoint.
  - The LP's discrete measures then give $\min_\beta g=0.468901\ge1/2.135=0.468384$ at $70.7^\circ$, and
    $0.197952\ge1/5.0543=0.197851$ at $83.65^\circ$. The balance residual is at most $2\cdot10^{-13}$ (`lp_cap_check.out`).
  - So both numerical statements hold, and so does "rotations gain less than $0.05^\circ$" ($83.697-83.65<0.05$). With exact
    rational atoms they could be promoted to [proved].

## Item 6 — B1, C1, C2, C3
- **B1(a).**
  - Fubini makes $I(x)=\int F(x+iy)\,dy$ defined for a.e. $x$ and integrable.
  - Apply Cauchy's theorem on rectangles. The function $R\mapsto\int_{x_1}^{x_2}(|F(x+iR)|+|F(x-iR)|)dx$ is integrable, so both
    horizontal sides tend to 0 along a common sequence $R_k\to\infty$.
  - So $I$ is constant and integrable, hence $0$. Correct.
- **B1(b).**
  - $F_t(0)=0$, and $(1-z)/t$ ranges over $D(1/t,1/t)\subset H$.
  - $|F(R)|\le\frac4{\pi R^2}\int_{|\zeta|>R/2}|F|$ because $D(R,R/2)\subset H\cap\{|\zeta|>R/2\}$; hence $c_t=o(t^2)$. The Jacobian is
    $t^2$.
  - The mass converges: the error terms are $|c_t|\cdot\pi t^{-2}\to0$, a dominated term vanishing off $\{F\in\partial\Sigma\}\cup\{F=0\}$,
    and the tail outside $D(1/t,1/t)$ by monotone convergence. Correct.
- **B1(c).**
  - There are no zeros (open mapping). $G=(-F)^\gamma$ is analytic, since $|\arg(-F)|\le\pi-\varepsilon<\pi$, and $\operatorname{Re}G>0$.
  - Herglotz on $H$: $u=\sigma x+\frac1\pi\int\frac{x\,d\rho(t)}{x^2+(y-t)^2}$. If $\rho\ne0$, choose $T$ with $\rho([-T,T])>0$ to get
    $u\ge c\frac{x}{|\zeta|^2+T^2}$. If $\rho=0$, then $\sigma>0$ and $\sigma x\ge\sigma T^2\frac{x}{|\zeta|^2+T^2}$.
  - $\int_H\big(\frac{x}{|\zeta|^2+T^2}\big)^p=\infty$ for $p=2(\pi-\varepsilon)/\pi<2$. Correct.
- **C1.**
  - Compactness of the finite-dimensional unit sphere, lower semicontinuity of the mass (Fatou on the open sector), and positivity at a
    minimiser (open mapping at $0$) are all correct.
  - $\delta_n\downarrow\delta$ follows from approximation by dilates and Taylor polynomials, an a.e.-convergent subsequence, the null
    set $\{\arg f=\pm\varepsilon\}$, and Pratt's lemma with $|g_k|\to|f|$ in $L^1$. Correct.
- **C2.**
  - $|\operatorname{Re}f|\le|f|$ on $\pm\Sigma_\varepsilon$ and $\le c|f|$ elsewhere, so $m+c(1-m)\ge1/C_{00}$. No balance is used,
    and the argument holds for $C_0$ with $\operatorname{Im}f(0)=0$ as well.
  - Real coefficients: $f(\bar z)=\overline{f(z)}$ preserves $|f|\,dA$ and maps $f^{-1}(i\Sigma_\varepsilon)$ onto $f^{-1}(-i\Sigma_\varepsilon)$,
    and $-if(0)=0$. "Half" then holds by subadditivity even where the two sectors overlap.
  - The threshold is $\arccos(1/5.0543)=78.5887^\circ$, certified. Correct.
- **C3.** Use a normal family, then $\|f\|_{L^1(r\mathbb D)}\ge1/M$ on the compact disk (so $f\not\equiv0$), then Fatou, then the open
  mapping theorem. Correct; it is non-explicit, as stated.
- **A5** (not on the checklist). $N'(0)=0$ and $D'(0)=-\frac15\cdot\frac43$, so $N/D=\frac\pi2(1+\frac t5+o(t))$ and $C_{00}>\pi/2$
  is rigorous. $i(z-z^3/3)$ gives $1.703122$, reproduced in `c00_spot.out`.

## Item 7 — Numerics (B2, B3, C4, C5), spot-checked
All of these are tagged [numerical] in `constructor_A.md` and `NOTE.md`. The STATUS line and §2.5 state that they do not decide
the Question. Independent re-evaluation of the stored coefficient files (`spot_numerics.out`) used two grids: Gauss–Legendre
$900\times$ shifted trapezoid $7200$, and equal-area rings $1500\times6000$ with an irrational angular offset.

| file | claim | grid 1 | grid 2 | balance $\lvert\int f\rvert/\lVert f\rVert$ | min A1 slack |
|---|---|---|---|---|---|
| `sector_min_eps30_hi.json` ($n=96$) | $\le0.0343$ | 0.03427 | 0.03427 | $<10^{-16}$ | +0.111 |
| `sector_min_eps45_hi2.json` ($n=128$) | $\le0.0774$ | 0.07730 | 0.07730 | $<10^{-16}$ | +0.110 |
| `sector_min_eps90.json` ($n=24$) | $\le0.3842$ | **0.38429** | **0.38429** | $<10^{-16}$ | +0.104 |
| `sector_min_eps60.json` ($n=32$) | $\le0.1690$ | 0.16900 | 0.16899 | $<10^{-16}$ | +0.117 |
| `real_min_eps45.json` ($n=32$, C5) | $\le0.0921$ | 0.09185 | 0.09185 | $<10^{-16}$ | +0.114 |
| `locuni_eps30.json` (C4, $\deg h=6$) | $0.0452$ | 0.04518 | 0.04518 | $<10^{-16}$ | +0.117 |
| `locuni_eps45_deg4.json` (C4) | $.1018$ | 0.10180 | 0.10180 | $<10^{-16}$ | +0.118 |
| `halfplane_eps45.json` (B3, $n=21$) | $\le0.1788$ | **0.17887** | **0.17888** | — | — |

- For the locally univalent maps, the series tails are $5\cdot10^{-51}$ and $2\cdot10^{-83}$, and $f'=e^h$ has no zeros by construction.
- Everything reproduces, except the two inward roundings in bold (m5). The valence claims of C4 and the extrapolation fits of B2 were
  not re-run. Both are phrased as weak evidence.

## Item 8 — Novelty

**Sources checked.**
- OS88: author's copy, read in full including §2–3.
- MS99: pp. 93–96, including the definition of $C_0$ and the quotation of Huang's theorem on p. 95.
- Huang 1994, RIMS Kôkyûroku 882, Thm 3: the statement.
- Huang–Taniguchi 1995: snippets and metadata only. It records $C(\mathbf B)\ge1$ and repeats $204$ and Axler.
- Shen 2000: uses only OS88 Cor. 2.
- Pérez-González and Ramos Fernández, J. Aust. Math. Soc. 2009: extends MS99 to univalent maps in weighted Bergman–Orlicz classes only.
- Liu, JFA 2015.
- OpenAlex citers of OS88 (9) and MS99 (12), keyword searches, and the arXiv API (`lit_search.out`).
- Not accessed: Axler's survey (Thm 1.21, the source of $C(\mathbf B)<7$).

**Is an explicit bound on $C_0$ or $C_{00}$ already in the literature?**
- Yes for $C_0$: $C(\mathbf B)<204$ (OS88 §3) and $C(\mathbf B)<7$ (Axler, quoted in OS88 p. 498), plus $C(\mathbf B)\ge1$
  (Huang–Taniguchi). No improvement on $7$ was found.
- Nothing separate is stated for $C_{00}$.
- A2's method at $\alpha=2$ gives exactly $C_{00}\le6$ and $C_0\le6+1=7$ (the mean value gives $\pi|u(0)|\le\|u\|_1$). This strongly
  suggests that Axler's $7$ is the $\alpha=2$ case of the same reproducing-formula estimate. That is unverified, since the survey was
  not accessed.
- So A2 and A4 are NEW AS FAR AS WE CAN TELL as constants. They are an optimisation over $\alpha$ (and over $s$ for $C_0$) of a known
  method whose kernel norm is in Liu 2015: incremental.

**Is an explicit range of sectors already in the literature?**
- No range is stated as a number. MS99 state (1.2) with unspecified $\eta>0$.
- But OS88's proof of Lemma 1 contains an explicit, direct bound, giving $\varepsilon>85.91^\circ$ with $C<7$ (S1).
- A2′'s $83.70^\circ$ and its explicit $\delta$ are NEW AS FAR AS WE CAN TELL as numbers. They improve the 1988 implicit range by
  better constants and the LP-sharp form; this is routine.

**Per item.**

| item | assessment |
|---|---|
| A1 | KNOWN in substance (OS88 §2 method; Hu93 threshold). The LP-sharp primal form is new as far as we can tell (minor). |
| A2, A4 | Method KNOWN; Lemma 1.3 is Liu 2015. The constants are new as far as we can tell (incremental). |
| A2′ | New number, as far as we can tell (incremental). |
| A3 | KNOWN in substance (MS99); written out rigorously here. |
| A5 | Trivial or minor. |
| A6 | NEW AS FAR AS WE CAN TELL. It is an elementary limitation result, and useful: it shows the linear method cannot reach small sectors. |
| B1, C2 | NEW AS FAR AS WE CAN TELL (elementary). |
| C1, C3 | Routine compactness. |

No later work improving $C(\mathbf B)$, Huang's range, or the sector problem without univalence was found.
