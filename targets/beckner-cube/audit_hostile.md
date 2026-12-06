# Hostile audit (with literature duty) — beckner-cube (P117-Q1), constructor A

Auditor role: hostile auditor + literature. Date: 2026-12-06. Object: `constructor_A.md` (all sections; Theorem 1, Lemma 2,
Lemma 3, §4, Corollary 4, Proposition 5, Remarks 6 and 7.3) and `code_A/` (read, not relied on). Independent code was written
from scratch in /tmp (mpmath, 20–80 digits, ≤ 2 cores); it is not saved in the repo. Sources read in full text: P117
(`data/pdf/P117.txt`), P120 (`data/src/P120/`), [6] (arXiv source and journal text), the 3/2 paper (arXiv:1608.04021, source),
and the papers listed in §8.

## 0. Bottom line

No mathematical error was found. The chain Lemma 3 → §4 → Lemma 2 → Theorem 1 → Corollary 4 is correct as written; the points
in §9 are cosmetic. **P117-Q1 is answered affirmatively for every $p\in(1,2)$**, in the strong reading of NOTE.md (same function
$M_p$ as in Gauss space, $f\ge0$). For $p\in(3/2,2)$ there is in addition an independent second proof through the published
duality theorem (Remark 7.3; the missing details are supplied in §5.3 below). Novelty: as far as we can tell, both the cube
inequality for $p\ne3/2$ and Lemma 2 for $b\ne0$ are new. The authors of the 3/2 paper state explicitly that the Brownian approach
gives only the case $b=0$ and that $b\neq0$ "creates difficulty" (§8).

| Claim | Verdict | Novelty |
|---|---|---|
| Lemma 2: (i) matrix condition + (ii) $M_y\le0$ + (iii) $\tau\mapsto M(x,\sqrt\tau)$ convex $\Rightarrow$ (8), all $N$ | VALID | NEW AS FAR AS WE CAN TELL (the case $b=0$ is KNOWN: Barthe–Maurey 2000; P120 Lemma `barko`) |
| Lemma 3 (H1)–(H8) | VALID | KNOWN in substance: (H6) is [6] Lemma 2 (classical argument); (H4), (H5) are Elbert–Muldoon-type zero facts; (H8) follows in one line |
| §4: $M_p$ satisfies (i), (ii), (iii) | VALID | (i) KNOWN ([6]); (ii) elementary; (iii) NEW AS FAR AS WE CAN TELL (not stated in [6]) |
| Theorem 1(a): $M_p$ satisfies P117 (8), $p\in(1,2)$ | VALID | NEW AS FAR AS WE CAN TELL for $p\ne3/2$ ($p=3/2$ KNOWN: P117 Thm 1.2; Ivanisvili–Volberg) |
| Theorem 1(b): $\mathbb E M_p(f,\lvert\nabla f\rvert)\le(\mathbb Ef)^p$ on $\{-1,1\}^n$, $f\ge0$ | VALID | NEW AS FAR AS WE CAN TELL for $p\in(1,2)\setminus\{3/2\}$ |
| Corollary 4 and (6.1) | VALID | (6.1) KNOWN ([6] Prop. 1); weakest form not claimed new (agree) |
| Proposition 5 ($U_k$ violates (11) at fourth order, $p<3/2$) | VALID | NEW AS FAR AS WE CAN TELL (explanatory) |
| Remark 7.3 ($p\in[3/2,2)$ via duality with $U_k$) | VALID WITH FIXES (sketch; "$H_{k+1}(0)<0$" fails at $k=2$, harmlessly; completed for $k\in(1,2)$ in §5.3) | second, independent proof for $p\in(3/2,2)$ |
| Remark 6 ($p\in(2,9/4)$: cube analogue false at $n=1$) | VALID | NEW AS FAR AS WE CAN TELL (elementary) |

## 1. Lemma 2: complete re-derivation

Hypotheses: $M\in C([0,\infty)^2)\cap C^2((0,\infty)^2)$, $|M|\le C_0(1+x^m+y^m)$, and (i)–(iii). Every step below was redone by
hand, independently of `code_A/ito_drift_check.py`.

**1.1 Reductions.** Both sides of (2.1) are continuous on $\{x\ge|a|,\ y\ge0\}$ because $M$ is continuous up to the boundary and
all arguments stay in $[0,\infty)^2$. So it suffices to take $a\ne0$, $y>0$ (the case $a=0$ is the limit; it also follows directly
from $M_{yy}\le0$ and $M_y\le0$). The symmetry $(a,b)\to(-a,-b)$ allows $a>0$. Correct.

**1.2 Process and Itô.** $X=x+B$, $u=y+\beta B$ with $\beta=b/a$, and $Y=f(u,t)=\sqrt{u^2+t}$. Here $f_u=u/f$, $f_t=1/(2f)$,
$f_{uu}=t/f^3$, so $dY=\frac{\beta u}YdB+\big(\frac1{2Y}+\frac{\beta^2t}{2Y^3}\big)dt$. The drift of $M(X,Y)$ is
$$\tfrac12M_{xx}+\tfrac{\beta u}YM_{xy}+\tfrac{\beta^2u^2}{2Y^2}M_{yy}+\tfrac{M_y}{2Y}+\tfrac{\beta^2t}{2Y^3}M_y
=\tfrac12\langle A\xi,\xi\rangle+\tfrac{\beta^2t}{2Y^3}M_y,\qquad\xi=(1,\beta u/Y).$$
Re-derived; it is identical to the constructor's display. This is exactly where $b\ne0$ enters. The shift $\beta B_t$ inside $Y$
produces the extra Itô term $\beta^2tM_y/(2Y^3)$, which is $\le0$ by (ii). With $\beta=0$ the computation is the Barthe–Maurey
one. $f$ is smooth off $\{u=t=0\}$, and $Y_t\ge\sqrt t$, $Y_0=y>0$, so this set is never visited.

**1.3 Localisation.** Stop at $\rho=\tau_\varepsilon\wedge\sigma_n$. The pair stays in a compact
$K\subset(0,\infty)^2$, where $M\in C^2$ with bounded derivatives. The $dB$-integrand $M_x+M_y\beta u/Y$ is bounded because
$|\beta u/Y|\le|\beta|$. So the stopped stochastic integral is a true martingale. Correct.

**1.4 Removing the localisation.** For $t\le\tau$: $X_t\in[x-a,x+a]$, $|u_t|\le y+|\beta|a$, $Y_t^2\le(y+|\beta|a)^2+\tau$. Hence
$\sup_{t\le\tau}|G_t|\le C(1+\tau^{m/2})$, and $\tau$ has exponential moments ($\mathbb Ee^{\lambda\tau}<\infty$ for
$\lambda<\pi^2/(8a^2)$). Dominated convergence applies, first in $n\to\infty$ and then in $\varepsilon\downarrow0$. The second limit
uses continuity of $M$ at the boundary point $X_\tau=x-a$, which may be $0$. Correct.

**1.5 Exit law and Jensen.** The reflection $B\mapsto-B$ fixes $\tau$ and flips $B_\tau$, so $\tau$ is independent of the fair
sign $\mathrm{sign}(B_\tau)$, and $\mathbb E\tau=a^2$ by Wald. Then $\phi_\pm(\tau')=M(x\pm a,\sqrt{(y\pm b)^2+\tau'})$ is a
translate of the convex function in (iii) at the point $x\pm a\ge0$, and Jensen gives (2.1). This uses (iii) **at $x=0$** when
$x=a$; for $M_p$ it holds because $-\kappa\tau^{p/2}$ is convex. Correct.

**1.6 General $N$.** $y'=\frac{\|y+b\|+\|y-b\|}2\ge\|y\|$ (triangle inequality) and $b'=\frac{\|y+b\|-\|y-b\|}2$. Then
$y'\pm b'=\|y\pm b\|$, and monotonicity in $y$ (from (ii) and continuity) closes the argument. Correct.

**1.7 Hidden assumptions.** None found. The lemma uses: continuity of $M$ up to $x=0$ and $y=0$; (iii) on the closed half-line,
including $x=0$; polynomial growth; and nothing about $N$ or the sign of $b$. Necessity of the hypotheses:
- (i) is necessary (Taylor expansion of (8); P120 display `matrica`).
- (ii) is necessary as soon as $N\ge2$: take $a=0$ and $b\perp y$.
- (iii) is not implied by the case $a=0$ of (8): concave decreasing $\tau\mapsto M(x,\sqrt\tau)$ also passes it. (iii) is the
  genuinely extra hypothesis, and Remark 6 shows it cannot simply be dropped.

**1.8 Independent consistency check: $p=3/2$ on $J=\mathbb R$.** Remark 2(b) ("any interval $J$") applies to
$M=\mathrm{Re}(x+iy)^{3/2}$ on $\mathbb R\times[0,\infty)$. With $w=x+iy=re^{i\theta}$:
- $\operatorname{tr}A=M_y/y\le0$ and $\det A=-\frac9{16r}+\frac9{16r}=0$, so (i) holds;
- (ii): $M_y=-\frac32\mathrm{Im}\sqrt w\le0$;
- (iii): $\frac{d}{d\tau}M(x,\sqrt\tau)=-\frac34\big(2(r+x)\big)^{-1/2}$ is nondecreasing for every $x\in\mathbb R$.

So Lemma 2 reproves the full Ivanisvili–Volberg 3/2 theorem, $\mathbb E\,\mathrm{Re}(f+i|\nabla f|)^{3/2}\le\mathrm{Re}(\mathbb Ef)^{3/2}$
for real-valued $f$, by hand. Its published proof is computer-assisted. Numerically: 0 violations of (8) in 20000 random tests
($N=3$, $x-a<0$ allowed), and (iii) holds at 2000 random points including $x<0$.

**Verdict: VALID.** It is a clean, general criterion and the main new idea of the submission.

## 2. Lemma 3 and the verification of (i)–(iii) for $M_p$ (§4)

**2.1 Lemma 3.** Checked line by line:
- (H1): Gaussian integration by parts gives $H_{\nu+1}=xH_\nu-\nu H_{\nu-1}$.
- (H2): asymptotics.
- (H3): integral formula for $\nu<0$.
- (H4): existence of a positive zero for $k>1$ via $w=e^{-x^2/2}(xH_k'-H_k)$, with $w'=-(k-1)xe^{-x^2/2}H_k$ (re-derived).
- (H5): zero ordering via the ODE at the largest zero of $H_{\nu-1}$.
- (H6): $T_\nu'-xT_\nu=-H_\nu H_{\nu-1}$ (re-derived).
- (H7): $t'=-kT_k/H_k^2$.
- (H8): $(\log\psi)'=(k-1)T_{k-1}/(H_kH_{k-1})$.

All correct, and each uses only (H1), (H2) and $R_k>0$.

The "rigorous" Turán check requested by the coordinator is the analytic proof (H6). It holds for every $k>1$ and every
$z>R_k$, and is also a special case of [6] Lemma 2 ($T_\nu>0$ on $[L_\nu,\infty)$ for every real $\nu$, applied with $\nu=k-1$,
since $L_{k-1}\le R_{k-1}<R_k$). Numerics, as evidence only, at 40 digits: 29 values $k\in\{1.000001,1.0001,1.01,\dots,1.999,2,2.001,\dots,2.999,3,\dots,1000\}$
(integers and near-integers included), 1720 points $z=R_k+\delta$ with $\delta$ from $10^{-14}$ to $80$ (plus $\sqrt k\cdot\{1,2,4,8\}$
for $k>50$). On every point $H_k,H_{k-1},H_{k-2}$ ($H_{k-3}$ if $k>2$), $T_k$, $T_{k-1}$ and $(\log\psi)'$ are $>0$, and
$\max\psi=0.99999999992<1$. The integral identity $e^{-x^2/2}T_{k-1}(x)=\int_x^\infty e^{-s^2/2}H_{k-1}H_{k-2}$ matches to 20 digits.

**2.2 §4.1–4.2.**
- Jacobian re-derived: $\det D\Phi=C^2k^2s^{2k-1}[kH_{k-1}^2-(k-1)H_kH_{k-2}]=C^2k^2s^{2k-1}[(k-1)T_{k-1}+H_{k-1}^2]$.
- $Px-sy+U=(C-c)s^{k+1}H_{k+1}=ck\,s^{k+1}H_{k+1}$, and $ck=C^p$.
- $\partial_xM_p=P$, $\partial_yM_p=-s$.

All correct.

**2.3 §4.3.**
- $\nabla^2M_p=\mathrm{diag}(1,-1)J^{-1}$ and $M_y/y=1/U_{PP}$ (heat equation).
- $A=\frac{1}{U_{PP}\det J}(U_{Ps},U_{PP})^{\!\top}(U_{Ps},U_{PP})\le0$, re-derived including all signs.
- $\det J=\det D\Phi/s$.

At 50 digits, finite differences taken directly on $M_p$ (no dual formulas) give $\lambda_{\max}(A)/|\lambda_{\min}(A)|\le3\cdot10^{-13}$
(rank one), $M_y<0$, and $\partial_\tau^2M_p(x,\sqrt\tau)>0$. The dual formulas agree to about $10^{-25}$ for
$p\in\{1.02,1.1,1.25,1.4,1.5,1.6,1.8,1.97\}$.

**2.4 §4.4.** $s/y=\frac{(x/C)^{(1-k)/k}}{Ck}\psi(z)$ (re-derived). The direction is right: $y\uparrow$ gives $z\downarrow$, hence
$\psi\downarrow$, hence $g'=-s/(2y)\uparrow$, so $g$ is convex. The case $x=0$ is correct.

**2.5 §4.5.**
- $F_k'(t)=-pH_k^{-1/k}$, so $F_k'(0)=0$.
- $F_k(t)=-\kappa t^p(1+o(1))$, using $H_{k+1}(R_k)=-H_k'(R_k)$.
- Continuity at $\{x=0\}$ and the growth bound hold.

All correct. Numerically, $F_2(t)=\mathrm{Re}(1+it)^{3/2}$ to $10^{-21}$–$10^{-31}$, $R_5=\sqrt{5+\sqrt{10}}$, and
$M_p(x,y)\to-\kappa y^p$ as $x\downarrow0$. The constructor's values are reproduced: $R_k(1.6)=0.7092374168$, $\kappa(1.6)=0.78527$, $\kappa(1.25)=0.45727$,
and $1/\kappa(3/2)=\sqrt2$.

**Verdict on §4 and Lemma 3: VALID.**

## 3. Theorem 1 and the passage (8) ⇒ cube inequality

(a) is Lemma 2 applied to $M_p$, with the hypotheses verified in §4. (b) is P117 Theorem 1.4 with $J=[0,\infty)$; I re-checked
the induction:
- with $g=\frac{f_++f_-}2$ and $h=\frac{f_+-f_-}2$: $\partial_nf(x',\pm1)=\pm h$ and $\partial_jf(x',\pm1)=\partial_jg\pm\partial_jh$;
- $x\pm a=f(x',\pm1)\ge0$;
- (8) gives $\mathbb E_{x_n}M_p(f,|\nabla f|)\le M_p(g,|\nabla g|)$, and induction finishes.

Functions with zeros are covered, since $M_p$ is continuous on $[0,\infty)^2$ and $M_p(0,y)=-\kappa y^p$. The case $n=1$ uses
zero vectors. The gradient normalisation $\partial_jf=(f-f\circ S_j)/2$ is the one in P117 and P120. The CLT remark (Theorem 1(b)
implies [6] Thm 1) is standard; it is not claimed, so it was not audited. **Verdict: VALID.**

## 4. Corollary 4 and (6.1)

$F_k'+p(p-1)t=\frac{k+1}k\frac{H_{k-1}}{H_k}(1-\psi)>0$ (re-derived), so $F_k\ge1-\frac{p(p-1)}2t^2$; this is [6] Prop. 1.
Corollary 4 is Theorem 1(b) rearranged, and at zeros of $f$ the summand is $\kappa|\nabla f|^p$. **VALID.** The constructor
correctly does not claim novelty for the weakest form.

## 5. Proposition 5 and Remark 7.3

**5.1 Expansion 7.1.** $W_\theta=-\frac12W_{PP}$, so $W_{PP\theta}=-\frac12W_{PPPP}$ and $W_{\theta\theta}=\frac14W_{PPPP}$. The $a^4$
coefficient of $S(a)$ is $2(\frac1{24}-\frac14+\frac18)W_{PPPP}=-\frac16W_{PPPP}$. Re-derived; correct.

**5.2 Obstruction 7.2.** $\partial_P^4U_k=-c(k+1)k(k-1)(k-2)s^{k-3}H_{k-3}(P/s)<0$ for $k>2$. My code reproduces the constructor's
$D/a^4$ values at $s=1$, $z=3$, $a=0.02$:
- $p=1.4$: $-0.0751183$ against the prediction $-0.0751188$;
- $p=1.3$: $-1.05121$;
- $p=1.6$: $+0.0056826$ against $+0.0056828$.

In random tests (400 points per $p$, all scales) $U_k$ violates (11) at 247/400 ($p=1.2$), 399/400 ($p=1.3$), 400/400 ($p=1.4$)
and 400/400 ($p=1.49$) points. **VALID as stated** (for the exact dual $U_k$; no claim about other $U$).

**5.3 Remark 7.3, completed.** Take $k\in(1,2)$ and $I=[0,\infty)$. The hypotheses of the duality theorem (P117 Thm 2.3; P120
§3.1, stated there for a general convex $I$) hold:
1. (11): $W(P,\theta)=U_k(P,\sqrt\theta)$ solves $W_\theta+\frac12W_{PP}=0$ exactly, and
   $W_{\theta\theta}=\frac14\partial_P^4U_k=-\frac c4(k+1)k(k-1)(k-2)s^{k-3}H_{k-3}\ge0$ for **all** $P$, since $H_{k-3}>0$ on
   $\mathbb R$ when $k-3<0$. The $b=0$ Barthe–Maurey argument (P120 `barko`; P120's own remark after its duality theorem) then
   gives (11). No vector $b$ occurs in (11).
2. Concavity in $P$ on $[0,\infty)$: $U_{PP}=-c(k+1)ks^{k-1}H_{k-1}<0$, since $R_{k-1}<0$ for $k-1\in(0,1)$.
3. Convexity in $s$: $U_{ss}=-W_{PP}+\theta W_{PPPP}>0$ for $P\ge0$. At $q=0$, $\partial_sU\to0$, so $q\mapsto U(P,|q|)$ is
   convex on $\mathbb R$.
4. Coercivity (10): $U_k(P,0)=-cP^{k+1}$, and $U_k(0,s)=-cH_{k+1}(0)s^{k+1}$ with
   $H_{k+1}(0)=\cos\frac{(k+1)\pi}2\,\mathbb E|Y|^{k+1}<0$.
5. Saddle point: interior, at the $\Phi$-parametrisation. On the boundary $x=0$ I computed the transform explicitly:
   $\min_{s}\big(-sy+ckH_{k-1}(R_k)s^{k+1}\big)=-\kappa y^p$, which equals $M_p(0,y)$.

Numerically, (11) for $U_k$ held in all 2800 random tests ($p\in\{1.51,1.55,1.6,1.7,1.8,1.9,1.97\}$, 400 each, including the
boundary cases $P=|a|$ and $s=0$). So for $p\in(3/2,2)$, Theorem 1(a) also follows from published machinery once $U_k$ is written
down. P120 (2017) contains every ingredient but applies them only at $p=3/2$. At $k=2$ exactly, (10) with $(p_0,q_0)=(0,0)$
fails ($H_3(0)=0$, so $U_2(0,s)\equiv0$). Any $p_0>0$ works in the minimax theorem, and P117 instead uses the explicit formula
(16). So the constructor's "coercivity ($H_{k+1}(0)<0$)" is wrong only at this endpoint, where the result is known anyway. For
$p<3/2$ Lemma 2 is the only proof (§5.2).

## 6. Remark 6 ($p\in(2,9/4)$, outside the target)

The $a^4$ coefficient $\frac{p(p-1)(2-p)(8p-18)}{24}$ was re-derived from $F_k=1-\frac{p(p-1)}2t^2+\frac{p(p-1)^2(2-p)}8t^4+O(t^6)$;
the $t^4$ coefficient was confirmed numerically, including at $p=2.1$ and $p=2.4$. Direct evaluation at 40 digits, with
$f=(1+a,1-a)$, comparing $Q/a^4$ at $a=0.002$ with the prediction:

| $p$ | $Q/a^4$ at $a=0.002$ | predicted |
|---|---|---|
| 2.05 | 0.00717494 | 0.007175 |
| 2.1 | 0.0115499 | 0.01155 |
| 2.2 | 0.0087998 | 0.0088 |
| 2.24 | 0.00222188 | 0.00222208 |
| 2.3 | −0.01495017 | −0.01495 (sign flip past 9/4, as predicted) |

The failure of (iii) for $k<1$ follows from the same $(\log\psi)'$ formula, with $T_{k-1}>0$ on $\mathbb R$ by [6] Lemma 2.
**VALID.**

## 7. Independent numerics (evidence only)

All values come from my own implementation: $H_\nu=e^{x^2/4}D_\nu$ via mpmath; $R_k$ by scan, bisection and Newton; $z(t)$ by
safeguarded Newton.

| Test | Content | Digits | Result |
|---|---|---|---|
| random (8) | 16 values $p\in[1.01,1.995]$, 160 tests each: $N\in\{1,3\}$, $y\in[10^{-3},10^3]$, the boundary $a=x$ (so $x-a=0$), $y=0$, small steps | 30 | 0 negatives in 2560; minimum small-step ratio $D/(a^2+b^2)^2=0.0084$ |
| null direction of $A$ | $D(\varepsilon v)/\varepsilon^4$ along $v\propto(H_{k-1}(z),(k-1)H_{k-2}(z))$, where the quadratic term vanishes; 14 values $p\in[1.01,1.99]$ × 31 values $y\in[10^{-3},10^3]$ | 50 | all $>0$; $\varepsilon=10^{-3}$ and $5\cdot10^{-4}$ agree within 1% everywhere |
| cube, random | $Q(f)=\mathbb EM_p(f,\lvert\nabla f\rvert)-(\mathbb Ef)^p$, $f\ge0$ with about 15% zeros, $n=2,3,4,5$ (52 functions per $p$), 7 values $p\in[1.02,1.97]$ | 20 | max $Q/(\mathbb Ef)^p\le-9.7\cdot10^{-5}$ for every $p$ |
| cube, adversarial | Nelder–Mead on $Q/\mathrm{Var}^2$ near affine $f$ ($n=2,3$), and on $Q/(\mathbb Ef)^p$ over the box $[0,3]^{2^n}$ | 20, rechecked at 40/60 | no violation; maxima are $0$ (constant $f$) or negative (e.g. $p=1.97$: $-9.33\cdot10^{-17}$, identical at 40 and 60 digits) |
| Remark 6, (11) for $U_k$, Poincaré, $3/2$ on $\mathbb R$ | see §6, §5, §9, §1.8 | 30–40 | as stated there |

Caveat (my own bug, fixed): in a first pass my $z(t)$ solver lost accuracy when $y/x\gtrsim10^{dps/2}$, i.e. when
$z-R_k\sim10^{-16}$ was below working resolution. This produced spurious "violations" at 20 digits that vanished at 40, and tiny
positives ($\le1.3\cdot10^{-13}$) in the box search. After adding an automatic precision boost for large $y/x$, everything was
rerun; no violation remains. An earlier Nelder–Mead search on $D/(a^2+b^2)^2$ was a weak test, because its minimisers drift to
$|b|\to\infty$; it is superseded by the null-direction test. The constructor's scipy caveat (orders within about $10^{-6}$ of an
integer) does not affect mpmath.

## 8. Literature and novelty

**What is known.**
- Cube, $p=3/2$: Ivanisvili–Volberg, *Poincaré inequality 3/2 on the Hamming cube*, Rev. Mat. Iberoam. 2019 (arXiv:1608.04021),
  with a computer-assisted two-point lemma; and P117 Thm 1.2, via the dual cubic.
- Gauss, all $p$: [6] (Anal. PDE 10 (2017)).
- Gauss, a stochastic proof for $4/3\le p<2$: Hariya, arXiv:2604.12462. Gaussian only.
- Continuous curvature settings: arXiv:2403.00969 (*Curvature and other local inequalities in Markov semigroups*). No cube
  statement.

**Direct statements that the problem was open, and why.**
- The 3/2 paper, at the start of the proof of its main two-point lemma: "Brownian motion approach developed in [Barthe–Maurey] can be
  used to obtain (lemmain) but only for a particular case $b=0$. The general case $b\neq0$ is essential for our purposes and it
  creates difficulty …" Lemma 2 resolves exactly this, through the correlated shift $\beta B_t$.
- [6], journal version, after Corollary 3: the Gaussian bound $\int f^p-(\int f)^p\le H_k'(R_k)^{1-p}\int|\nabla f|^p$ was extended
  to the cube "but for a particular power $p=3/2$".
- P117 §4 (the question itself).
- P120 (Discrete Analysis 2018) treats only $3/2$ (§3.4). A commented-out passage in its source compares $H_k'(R_k)^{p-1}$ with its
  constant $s_{p'}^p$ for nonnegative $f$ in Gauss space only.
- Ivanisvili–Russell, *Exponential integrability for log-concave measures* (arXiv:2004.09704): "the infinitesimal condition …
  does not necessarily imply its global two-point inequality".
- A 2016 public Q&A post by Paata Ivanisvili (question no. 245041) gives the $b=0$ argument only and has no answer.

**Searches done (2017–2026).**
- Forward citations, titles and abstracts screened: P117 (10 citing works), P120 (7), [6] (6), the 3/2 paper (7), Barthe–Maurey
  2000 (85).
- OpenAlex full-text searches: `"Hamming cube" "Beckner" "Hermite function"` (3 hits, none relevant);
  `"two-point inequality" "Hamming cube" "stopping time"` (2 hits: Ivanisvili–Russell; arXiv:2502.16045, not relevant);
  `Poincaré inequality 3/2 Hamming cube` (the 3/2 paper; arXiv:1811.05584 on the $L^1$ Poincaré constant; Durcik–Ivanisvili–Roos,
  Adv. Math. 2026 (arXiv:2407.12674) and part II (arXiv:2602.20462) on isoperimetry; Eskenazis–Ivanisvili 2020). Sources of
  arXiv:1811.05584, 2407.12674 and 2602.20462 were grepped: none contains a stochastic $b\ne0$ argument or a cube Beckner
  statement, and the two isoperimetry papers verify their two-point inequalities by computer.
- arXiv API `abs:Beckner AND abs:cube` (10 hits, newest arXiv:2507.01359, on Hausdorff–Young; none relevant).
- Web searches "improved Beckner inequality Hamming cube Hermite functions two-point inequality" (returns only [6], P120,
  Beckner 1989) and "Turán inequality Hermite functions real order".

Also read and found not relevant to the cube question: Barthe–Ivanisvili arXiv:1712.04590 (Gaussian Bobkov); Ivanisvili–Volberg
arXiv:1511.06895 (stochastic proof in Gauss space with a product form, no $b$-shift).

**Turán inequality.** $T_\nu>0$ on $[L_\nu,\infty)$ for real $\nu$ is [6] Lemma 2 (after Madhava Rao–Thiruvenkatachar 1949). The
same answer appears in the update to a 2016 public Q&A reference request (question no. 242938). For $\nu<0$ on all of $\mathbb R$ see
arXiv:1905.10274 and arXiv:1110.4699. A new approach for classical orthogonal polynomials and Hermite functions is
arXiv:2611.19637. So (H6) is KNOWN; (iii) for $M_p$, i.e. the monotonicity of $\psi$, is a new but immediate consequence.

**Novelty ratings.**
- Theorem 1 (cube, $p\in(1,2)\setminus\{3/2\}$): NEW AS FAR AS WE CAN TELL.
- Lemma 2 with $b\ne0$: NEW AS FAR AS WE CAN TELL.
- Lemma 2 with $b=0$: KNOWN.
- The $3/2$ case: KNOWN. Lemma 2 gives a new, computer-free proof of it (§1.8).
- Proposition 5 and Remark 6: NEW AS FAR AS WE CAN TELL (minor).
- For $p\in(3/2,2)$, the result was within reach of the 2017 duality machinery (§5.3) but was not published.

## 9. Fixes and suggested additions

Required fixes affecting validity: **none**.

Minor:
1. `constructor_A.md` §10(a) says "P120 §3.2 even remarks that one may use $U:=M$". P120's remark is about the converse passage,
   from cube to square function ((opa22) ⇒ (opa02)), not a route to (8). Rephrase.
2. §2, Remarks (a): add that (ii) is necessary for (8) when $N\ge2$, and that (iii) is needed at $x=0$ whenever $x=a$.
3. §7.3 can be upgraded from "sketch" for $k\in(1,2)$ using §5.3 above. Its "$H_{k+1}(0)<0$" is false at $k=2$
   ($H_3(0)=0$); there take $p_0>0$ in (10), or cite P117 (16).
4. NOTE.md §5: "$H_{k-1}<0$ on $[0,R_{k-1})$" is accurate for $k\in(2,3]$. For larger $k$, say "just left of $R_{k-1}$".

Suggested additions, verified here:
- **(S1) Cube Poincaré-type inequality for $f\ge0$, all $p\in(1,2)$.** $\varphi(t)=F_k(t)+\kappa t^p$ has
  $\varphi'=pH_k^{-1/k}\big[(H_{k-1}(z)/H_{k-1}(R_k))^{1/k}-1\big]>0$, because $H_{k-1}$ increases on $(R_k,\infty)$. So
  $M_p(x,y)\ge x^p-\kappa y^p$, and Theorem 1(b) gives
  $$H_k'(R_k)^{p-1}\big(\mathbb Ef^p-(\mathbb Ef)^p\big)\le\mathbb E|\nabla f|^p,\qquad f:\{-1,1\}^n\to[0,\infty).$$
  This is the cube version of [6] Corollary 3, which its authors had only for $p=3/2$ (constant $1/\sqrt2$). Numerically
  $\varphi$ is increasing, and $H_k'(R_k)^{p-1}/s_{p'}^p$ ranges from $18.87$ ($p=1.05$) through $1.83$ ($p=1.5$, where
  $H_2'(1)^{1/2}=\sqrt2$) to $1.024$ ($p=1.97$). P120's constant is for real-valued $f$, so the comparison is only indicative.
- **(S2)** Record §1.8: Lemma 2 on $J=\mathbb R$ reproves the full $3/2$ theorem without computer assistance.
