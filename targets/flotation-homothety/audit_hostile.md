# Hostile audit — flotation-homothety (P144-Q1 / N123), constructor A, Theorem 9 and Corollary 10

Auditor role: hostile referee (`targets/ROLES.md`). Version audited: `constructor_A.md` as of 2026-12-08 (first pass), with `NOTE.md` §§1–7.
Scratch code: `code_hostile/` (written from scratch; no code shared with `code_A/`). Source definitions re-checked against
`data/pdf/P144.txt` pp. 93–94 ($K^D=\bigcap_\theta W^-(\theta,t(\theta))$, cap $W^+\cap K$ of area $D|K|$; $K_\delta=K^D$ for $\delta=D|K|$).
Started 2026-12-08 15:20 UTC. Status: FINAL (first pass complete, 2026-12-08 15:50 UTC).

## 0. Verdict summary

| Item | Verdict |
|---|---|
| Lemma 1 | VALID WITH FIXES (F1) |
| Proposition 2 | VALID |
| Lemma 3 | VALID |
| Lemma 4 | VALID |
| Lemma 5 | VALID |
| Lemma 6 | VALID (formal tool; not used in Theorem 9) |
| Lemma 7 | VALID |
| Lemma 8 | VALID (not needed for Theorem 9, see R1) |
| Theorem 9 | VALID |
| Corollary 10 | VALID WITH FIXES (F2, F3) |

Fixes (all minor, fully specified in §1):
- **F1** (Lemma 1(b), Step 2, justification only). Replace "$\partial_tA_{K_j}\le-c<0$ near the relevant levels (all $K_j\supset rB$)" by: $\ell(\theta,\cdot)$ is
  even and concave, so $\ell(\theta,t)\ge A(\theta,t)/(2R)\ge\delta/(4R)$ at all levels with $A\ge\delta/2$, uniformly in $j$; hence
  $\|t_{K_j}-t_K\|_\infty\le4R\,\|A_{K_j}-A_K\|_\infty/\delta\to0$.
- **F2** (Corollary 10(a), the sentence "Equivalently, every $C^2$ neighbourhood … contains no symmetric solution …", which is false as written
  because large neighbourhoods contain ellipses). Replace by: there exist $\eta,\varepsilon>0$ such that no origin-symmetric solution with
  $D>\frac12-\varepsilon$ satisfies $\|h_{AK}-h_{K_0}\|_{C^2}<\eta$ for any $A\in GL(2)$.
- **F3** (`NOTE.md` A6; `constructor_A.md` §0 and §9). Change "the continuation route fails" to "the continuation route fails in the $C^2$
  topology (mod $GL(2)$)". Branches that converge only in a weaker topology are not excluded.

Optional strengthenings (auditor):
- **R1.** Theorem 9 follows from the trivial inequality $F\ge F\circ\psi$ together with $\psi\circ\psi=\mathrm{id}+\pi$. Lemma 8's upper bound and the
  derivative estimate in Lemma 4 are not needed.
- **R2.** The hypothesis "$K_0$ of class $C^2_+$" is automatic: $K_0$ is Radon and $h_0\in C^2$, which forces $r_0>0$.

The remaining issue is an imprecise sentence in constructor §7 about the room left by Theorem 9. The $\ell_p/\ell_q$ Radon curves have neither
corners nor segments; a suggested rewording is in §1.

**Overall verdict: VALID WITH FIXES.** Theorem 9 is correct as stated, and so is Corollary 10 after the F2 rewording. No gap was found. The
key identities were confirmed by independent numerics (`code_hostile/`):
- Lemma 1(b) on non-smooth symmetric polygons, with a non-symmetric control that fails as it should;
- the expansion of Lemma 4;
- Lemmas 5 and 7 on an exact non-elliptic $C^2_+$ Radon body ($c^4k(x)k(x^*)=1$ to $10^{-10}$);
- the quadratic defect of Lemma 8.

**Novelty verdict.** Theorem 9, Corollary 10 and the single-body corollary: **NEW AS FAR AS WE CAN TELL** (searches in §2). Supporting facts:
- Proposition 2 is KNOWN: Zawalski 2025, §3.3 and the remark after his Thm 4.19; Busemann–Petty Problem 5; Radon 1916.
- Lemma 1(b) is KNOWN: Meyer–Reisner 1991.
- Lemma 5 is classical.
- The product identity of Lemma 7 is not stated anywhere we looked, but it is a one-line consequence of Balestro–Martini–Teixeira 2018,
  Thms 5.4–5.5. Cite it; do not claim it.

Residual risk: Marcondes–Stancu 2026 was read in abstract only.

## 1. Line-by-line audit

### Lemma 1 (reformulation; planar Meyer–Reisner identity; midpoint characterization)
- (a) Correct: $A(\theta,0)=|K|/2>\delta$ by $x\mapsto-x$; strict decrease of $A(\theta,\cdot)$ (Cavalieri) on the open range; $\pi$-periodicity of $t$
  from $\{x\in K:\langle x,e(\theta+\pi)\rangle\ge t\}=-\{z\in K:\langle z,e(\theta)\rangle\ge t\}$.
- (b) Step 1 ($C^1$ strictly convex). Checked every formula: (1.1) $\partial_tu_\pm=-c_\pm$, $\partial_\theta u_\pm=u_\pm c_\pm-t$ (tangency of
  $dt\,e+du\,e'$ resp. $te'-ue+u_\theta e'$); (1.2) $\partial_tA=-\ell$, $\partial_\theta A=\frac12(u_+^2-u_-^2)$ (rotation of the line about $te$);
  (1.3) $t'=\frac{u_++u_-}2$ (IFT, $\partial_tA=-\ell<0$); $t\in C^2$ because $u_\pm\in C^1$; (1.4) $t+t''=\frac\ell4(c_+-c_-)$ — recomputed, correct.
  Sign claim $c_+\ge c_-$: in the frame $e=(0,1)$, $e'=(-1,0)$ the right endpoint is $P_-=(f(t),t)$, $n_-\propto(1,-f'(t))$, so $c_-=f'(t)$; the
  left endpoint is $P_+=(-f(-t),t)$, $n_+\propto(-1,f'(-t))$, so $c_+=f'(-t)$; $f$ concave and $t>0$ give $c_+\ge c_-$. This is exactly where
  symmetry ($h(\theta+\pi)=h(\theta)$, left arc $=-f(-Y)$) and $t>0$ enter. Correct. The support-function step
  $g(\varphi)=\int_{\theta_0}^\varphi\sin(\varphi-s)(t+t'')(s)\,ds\ge0$ for $|\varphi-\theta_0|\le\pi$ is correct on both sides of $\theta_0$.
  Step 2 (general symmetric $K$): the approximants $((K+j^{-1}B)^\circ+j^{-1}B)^\circ$ are symmetric, $C^1$ and strictly convex (polarity swaps
  $C^1$ and strict convexity; adding a disc gives $C^1$ and keeps strict convexity). **Fix F1 (minor, justification only):** the stated reason
  for the uniform slope bound "$\partial_tA_{K_j}\le-c<0$ near the relevant levels (all $K_j\supset rB$)" does not work as written, because the
  levels $t_K(\theta,\delta)$ may exceed $r$. Correct reason: for symmetric bodies $\ell(\theta,\cdot)$ is even and concave (Brunn), hence
  non-increasing on $[0,h(\theta)]$, so $\ell(\theta,t)\ge A(\theta,t)/(h(\theta)-t)\ge A(\theta,t)/(2R)$; at levels with $A\ge\delta/2$ this gives
  $\ell\ge\delta/(4R)$ uniformly in $j$, whence $\|t_{K_j}-t_K\|_\infty\le 4R\,\|A_{K_j}-A_K\|_\infty/\delta\to0$. The rest (uniform limit of support
  functions is a support function; the body with support function $t_K$ equals $\bigcap_\varphi W^-(\varphi,t_K(\varphi))=K_\delta$) is correct.
  So (b) holds for **all** origin-symmetric convex bodies (including non-smooth ones) and $0<\delta<|K|/2$.
- (c) Correct (both directions; $\lambda<1$ from (a); Cavalieri form and the $v$-substitution).
- (d) Correct: $\frac{d}{d\theta}A(\theta,\lambda h)=\ell\,(\frac{u_++u_-}2-\lambda h')$ and $h'=\langle x(\theta),e'\rangle$.
- Numerics [`code_hostile/test_lemma1_polygon.py`, `.out`]: for the square, the regular hexagon and a skew symmetric hexagon (non-smooth), at
  $D=0.05,0.2,0.4,0.49$, every chord midpoint $m(\theta_j)$ lies in $K_\delta$ and an LP over 1440 half-planes gives $t-h_{K_\delta}\le3\cdot10^{-16}$.
  Control: for a triangle (non-symmetric) the identity fails ($t-h_{K_\delta}$ up to $3\cdot10^{-4}$, $7\cdot10^{-3}$, $5\cdot10^{-2}$ at
  $D=0.05,0.2,0.4$; $K_\delta=\emptyset$ at $0.49$), so the test is sensitive. Also [`test_lemma4_trig.out`]: the Cavalieri form of $\Phi_\lambda$
  agrees with $(|K|/2-A)/(2\lambda)$, $A$ computed independently by Green's formula, to $3\cdot10^{-13}$.
- **Verdict Lemma 1: VALID WITH FIXES (F1).**

### Proposition 2
- (a) Correct. Brunn: $\ell(\theta,\cdot)$ concave on $[-h,h]\supset[-r,r]$ with values in $[0,2R]$, hence $\frac{2R}{r/2}=\frac{4R}r$-Lipschitz on
  $[-\frac r2,\frac r2]$; $\lambda v\le\lambda R\le\frac r2$; $|\Phi_\lambda-\Phi_0|\le\frac12\int_0^h\frac{4R}r\lambda v\,dv=\frac{R\lambda h^2}r\le\frac{R^3\lambda}r$.
  (Also $\Phi_\lambda\le\Phi_0$, since $\ell$ is maximal at $0$.)
- (b) Correct. $D,\lambda$, symmetry are $GL(2)$-invariant ($(AK)^D=A(K^D)$). Lower bound $(\frac12-D_n)|K_n|\ge\sqrt3\min(\lambda_n,\frac12)$ uses
  $\ell_n(\theta,u)\ge2\sqrt{1-u^2}\ge\sqrt3$ for $u\le\frac12$ and $h_n\ge1$; upper bound $\le4\lambda_n$; $\pi\le|K_n|\le2\pi$. Blaschke selection,
  uniform convergence of $h,\rho$, and $\Phi_0(K_n)=c_n+O(\lambda_n)$ give $\Phi_0(K_0)\equiv c_0=\lim c_n$ (along the subsequence). Correct.
- Side remark "$\frac12-D=\frac{2\lambda c}{|K|}(1+O(\lambda^2))$ near a $C^2$ Radon body": exact identity is $\frac12-D=2\lambda c_\lambda/|K|$
  with $c_\lambda$ the constant value of $\Phi_\lambda(K)$; the stated form holds with $c:=$ mean of $\Phi_0(K)$ for any $C^2_+$ solution with
  bounded geometry (Lemma 4). "Near a Radon body" is irrelevant. Not used anywhere. Cosmetic.
- **Verdict Proposition 2: VALID.**

### Lemma 3 (chord endpoints)
- $G(\phi,\theta,u)=h(\phi)\cos(\phi-\theta)-h'(\phi)\sin(\phi-\theta)-u$ and $\partial_\phi G=-r(\phi)\sin(\phi-\theta)$: correct.
  $\partial_u\phi=-1/(r\sin(\phi-\theta))$, $\partial_\theta\phi=w/(r\sin(\phi-\theta))$, $\partial_uw=-\cot(\phi-\theta)$,
  $\partial_\theta w=w\cot(\phi-\theta)-u$, hence $w\in C^2$; $\partial_u^2w=-1/(r(\phi)\sin^3(\phi-\theta))$,
  $\partial_\theta\partial_uw=(\partial_\theta\phi-1)/\sin^2(\phi-\theta)$; at $u=0$: $-\kappa_y/a^3$ with $a=\sin(\psi-\theta)=h(\psi)/|y|\ge r_{\rm in}/R$.
  All recomputed, correct. Disc check correct. $\ell=w(\theta,u)+w(\theta,-u)$ by $K=-K$: correct.
- Global identification of the root (the IFT is local): on the arc of normal angles $(\theta,\theta+\pi)$ the map $\phi\mapsto\langle x(\phi),e(\theta)\rangle$
  is strictly decreasing (derivative $-r\sin(\phi-\theta)<0$), so the endpoint with larger $e'$-coordinate is the unique root there, and
  $\langle x(\phi),e(\psi')\rangle$-type bounds give $\sin(\phi-\theta)\ge(r_{\rm in}-|u|)/R$; one may take $u_0=r_{\rm in}/2$ (no dependence on
  $r_{\min},r_{\max}$ needed). Not an error; the proof says "with these uniform bounds".
- **Verdict Lemma 3: VALID.**

### Lemma 4 (uniform second-order expansion)
- $\partial_u\ell(\theta,0)=0$; Taylor with integral remainder and the modulus $\omega$ give
  $|\ell(\theta,u)-\ell(\theta,0)-\partial_u^2w(\theta,0)u^2|\le u^2\omega(|u|)$; integrating, $E_\lambda=\frac{\lambda^2h^3}6\partial_u^2w(\theta,0)+O(\lambda^2R^3\omega(R\lambda))$.
  $\Psi_2=-h^3\kappa_y/(6a^3)$: correct.
- Derivative: Leibniz rule correct; first term $O(\lambda^2)$; $\partial_u\partial_\theta\ell=\partial_\theta\partial_uw(\theta,u)-\partial_\theta\partial_uw(\theta,-u)$
  (Schwarz, $w\in C^2$) is bounded by $2\omega(|u|)$, so $|\partial_\theta\ell(\theta,u)-\partial_\theta\ell(\theta,0)|\le2|u|\omega(|u|)$ and the second
  term is $\le\frac12\lambda R^2\omega(R\lambda)$. Correct.
- "Common modulus for $C^2$-relatively compact families with $C^2_+$ limits": correct — $h\mapsto(\partial_u^2w,\partial_\theta\partial_uw)$ is continuous
  from a $C^2$-neighbourhood of a $C^2_+$ body to $C^0(\mathbb R/2\pi\times[-u_0,u_0])$ (explicit formulas; roots $\phi$ depend continuously on
  $(h,h')$ uniformly because $|\partial_\phi G|\ge r_{\min}r_{\rm in}/(2R)$), and a compact subset of $C^0$ of a compact set is equicontinuous. A uniform
  $u_0$ (e.g. $r_{\rm in}/2$) should be fixed first; implicit.
- Numerics [`test_lemma4_trig.out`]: non-elliptic, non-Radon trigonometric body (modes 0,2,4,6,8): $(E_\lambda-\lambda^2\Psi_2)/\lambda^4$ stabilises
  ($-0.0720$, $-0.0340$, $-0.0671$, $-0.0215$ at four angles, $\lambda=0.2\to0.0125$). On an exact non-elliptic Radon body [`test_radon.out`]:
  $E_\lambda/\lambda^2\to\Psi_2$ with error $O(\lambda^2)$ at five angles.
- **Verdict Lemma 4: VALID.**

### Lemma 5 (conjugacy on Radon bodies)
- (i) $\det(x,y)=h|y|$; $\det(y,p)=|y|\langle e(\theta+\pi),p\rangle$, max $|y|h(\theta)$ attained only at $-x(\theta)$ (strict convexity). Correct.
- (ii) polar angle of $x(\phi)$ has derivative $hr/(h^2+h'^2)>0$ (recomputed); $|y'|^2=\rho'^2+\rho^2\ge r_{\rm in}^2$; $\det(x',y)=0$ since $x'=re'\parallel y$.
  Correct. Numerically $F'=\det(x,y')$ to $10^{-10}$ [`test_lemma4_trig.out`].
- (iii) $F'=0\Rightarrow x\parallel y'$; the sign choice $\psi=\arg x+\frac\pi2$ (from $h(\psi)>0$, $|\arg x-\theta|<\frac\pi2$) is correct;
  $y(\psi(\theta))=-x(\theta)$, $\psi\circ\psi=\mathrm{id}+\pi$; no fixed points mod $\pi$ since $a>0$; $h_{\rm pt}(x)=c/|x^*|$, $h_{\rm pt}(x^*)=c/|x|$. Correct.
  Numerically $\psi\circ\psi-\mathrm{id}-\pi$ and $\langle e(\psi),x\rangle$ vanish to $2\cdot10^{-15}$ on the Radon body of `test_radon.py`.
- **Verdict Lemma 5: VALID.**

### Lemma 6 (linearization; used only formally, §6)
- Radial function as a min over $|\vartheta-\varphi|<\pi/2$ of $h_s(\vartheta)/\cos(\vartheta-\varphi)$, unique interior minimizer, Danskin: correct.
  $d\Phi_0=c(g+g\circ\psi)$, kernel $\psi$-odd, range $\psi$-even (on $\pi$-periodic $g$): correct. Not used in Theorem 9.
- **Verdict Lemma 6: VALID** (as a formal/heuristic tool; nothing rests on it).

### Lemma 7 (centro-affine relation)
- Parametrization $\det(X,X')\equiv1$: $dt/ds=\det(\gamma,\gamma')=h_{\rm pt}$ ($C^1$ in $s$), so $X\in C^2$; period $T=2|K|$; $X(t+T/2)=-X(t)$. Correct.
  $\det(X,X'')=0\Rightarrow X''=-\tilde kX$, $\tilde k=\det(X',X'')=\kappa|X'|^3=\kappa/h_{\rm pt}^3=k$. Correct.
- $X(\sigma(t))=cX'(t)$: the conjugate is in direction $X'(t)$ (ccw tangent) at distance $|y(\theta)|=c/h(\theta)=c|X'(t)|$ — correct; $\sigma$ is
  $C^1$ increasing (polar angle of $X$ has derivative $1/|X|^2$; angle of $X'$ has derivative $k/|X'|^2>0$). Differentiation:
  $\sigma'X'(\sigma)=-ckX$; $\det(X(\sigma),\cdot)$ gives $\sigma'=c^2k$, hence $X'(\sigma)=-X/c$, $X\circ\sigma\circ\sigma=-X$,
  $\sigma\circ\sigma=\mathrm{id}+T/2+mT$, and $c^4k(\sigma(t))k(t)=1$. All correct.
- Independent analytic cross-check (auditor): on a Radon body written as quarter arc $x(\theta)$, $\theta\in[0,\frac\pi2]$, plus its rotated polar
  $P(\theta)=\frac c{h(\theta)}e(\theta+\frac\pi2)$, one has normal angle $\nu=\arg x+\frac\pi2$, $\nu'=hr/|x|^2$, $|P'|=c|x|/h^2$, so
  $\kappa(P)=\frac{h^3r}{c|x|^3}$, $h_{\rm pt}(P)=c/|x|$, $k(P)=h^3r/c^4$, while $k(x)=1/(rh^3)$: product $c^{-4}$. Also $\Psi_2=-h^3r/(6c)$ and
  $\Psi_2\circ\psi=-c^3/(6rh^3)$ on that quarter, so the obstruction vanishes iff $rh^3\equiv c^2$. Agrees with Lemma 7.
- $\Psi_2$ on Radon bodies: $a=\det(x,y)/(|x||y|)=c/(|x||y|)$ (tangent at $y$ parallel to $x$), $h^3/a^3=|x|^3$, $|x|=c/h_{\rm pt}(y)$;
  $\Psi_2\circ\psi=-\frac{c^3}6k(x)$ via $y(\psi(\theta))=-x(\theta)$. Correct.
- Numerics [`test_radon.py`, `.out`]: exact non-elliptic $C^2_+$ Radon body (quarter arc $h=1+0.05\sin^4 2\theta\,(1+0.7\cos2\theta)$, rotated polarity,
  symmetry; $k$ ranges over $[0.157,10.49]$): $\Phi_0\equiv1$ to $2\cdot10^{-16}$; $k(x)k(x^*)c^4=1$ to $10^{-10}$ (finite-difference curvature);
  $x^*=cX'$ to $7\cdot10^{-16}$; both $\Psi_2$ forms to $10^{-16}$, $\Psi_2\circ\psi=-\frac{c^3}6k(x)$ to $4\cdot10^{-11}$; obstruction
  $\Psi_2-\Psi_2\circ\psi=\frac{c^3}6(k(x)-k(x^*))$ to $4\cdot10^{-11}$, with $\max|\cdot|=1.11$.
- **Verdict Lemma 7: VALID.**

### Lemma 8 (quadratic defect)
- Lower bound: $F(\psi(\theta))=\det(y(\theta),\hat y)\le\max_K\det(y(\theta),\cdot)=F(\theta)$ by Lemma 5(i). Correct.
- Upper bound: $F-\det(y,\hat y)=|y|[h(\theta+\pi)-\langle e(\theta+\pi),\hat y\rangle]$; $\frac{d}{d\phi}\langle e(\theta+\pi),x(\phi)\rangle=r(\phi)\sin(\phi-\theta)$
  $=r\sin(\theta+\pi-\phi)$ (recomputed); integral $\le r_{\max}(1-\cos)\le\frac{r_{\max}}2(\hat\phi-\theta-\pi)^2$ (closest lift, $|\cdot|\le\pi$);
  $|\varepsilon|\le2\beta_0<\pi$ (position–normal angle $\le\beta_0=\arccos(r_{\rm in}/R)$ at both $x(\theta)$ and $y(\theta)$); $\sin x/x$ decreasing on
  $(0,\pi)$ gives $c_0$; $|F'|=|x||y'||\sin\varepsilon|\ge c_0r_{\rm in}^2|\varepsilon|$; normal angle as a function of polar angle has derivative
  $|x|^2/(hr)\le L_1$, so $|\hat\phi-\theta-\pi|\le L_1|\varepsilon|$. Constant $C_*=\frac{Rr_{\max}L_1^2}{2c_0^2r_{\rm in}^4}$ correct.
- Numerics [`test_lemma8.py`, `.out`]: $D=F-F\circ\psi\ge0$ everywhere; $\max D/F'^2\in[1.15,2.0]$ for 4 random trigonometric bodies (their
  $C_*$: 13–82); along $h=1+\eta v\to$ disc, $\max D/F'^2\to0.53$; along radial perturbations of size $\eta\to0$ of a non-elliptic Radon body,
  $\max D/F'^2\to0.81$ while $\max|F'|\sim8\eta$. So the quadratic (not linear) dependence on $F'$ is real, including near non-elliptic Radon bodies.
- **Verdict Lemma 8: VALID.**

### Theorem 9 ((Q+w): $C^2$ limits of symmetric solutions with $D_n\to\frac12$ are ellipses)
- Setup. Replacing $K_n$ by $A_nK_n$ is legitimate ($D,\lambda$, symmetry invariant). $h_n\to h_0$ in $C^2$ with $r_0\ge r_{0,\min}>0$ gives, for large $n$,
  $C^2_+$ bodies with common $r_{\rm in},R,r_{\min},r_{\max}$; $K_0=-K_0$ because $h_n(\theta+\pi)=h_n(\theta)$. The common modulus $\omega$: the roots
  $\phi_n(\theta,u)$ converge uniformly ($|\phi_n-\phi_0|\le C\|x_n-x_0\|_\infty$ since $|\partial_\phi G_0|$ is bounded below), $r_n\circ\phi_n\to r_0\circ\phi_0$
  uniformly ($r_0$ uniformly continuous), so $\partial_u^2w_n$, $\partial_\theta\partial_uw_n$ converge uniformly on a compact set, hence are
  equicontinuous. Correct.
- Step 1. Lemma 1(c) gives $\Phi_{\lambda_n}(K_n)\equiv c_n$; Prop. 2(b) with $r_{\rm in}B\subset K_n\subset RB$ (same proof: $(\frac12-D_n)|K_n|\ge
  \int_0^{\min(\lambda_nr_{\rm in},r_{\rm in}/2)}\ell_n$) gives $\lambda_n\to0$; Prop. 2(a) and uniform convergence of $\Phi_0(K_n)$ give $c_n\to c_0$,
  $\Phi_0(K_0)\equiv c_0\ge r_{\rm in}^2>0$. Correct.
- Step 2. $F_n=c_n-E_n$, $E_n=\lambda_n^2\Psi_2(K_n)+o(\lambda_n^2)$, $F_n'=-E_n'=O(\lambda_n^2)+O(\lambda_n\omega(R\lambda_n))=o(\lambda_n)$, all uniform. Correct.
- Step 3. $0\le F_n-F_n\circ\psi_n\le C_*\|F_n'\|_\infty^2=o(\lambda_n^2)$ (Lemma 8, uniform constants) and $F_n-F_n\circ\psi_n=E_n\circ\psi_n-E_n$
  ($c_n$ constant). Dividing by $\lambda_n^2$: $\|\Psi_2(K_n)\circ\psi_n-\Psi_2(K_n)\|_\infty\to0$. Correct.
  **Robustness remark R1 (auditor; strengthens the proof).** The upper bound of Lemma 8 and the derivative estimate of Lemma 4 are *not needed*.
  The trivial half $F_n\ge F_n\circ\psi_n$ (Lemma 5(i)) already gives $\Psi_2(K_n)\circ\psi_n-\Psi_2(K_n)\ge-o(1)$, hence, after Step 4,
  $f\circ\psi_0\ge f$ for $f=\Psi_2(K_0)$. Since $K_0$ is Radon, $\psi_0\circ\psi_0=\mathrm{id}+\pi$ and $f$ is $\pi$-periodic, so
  $f=f\circ\psi_0\circ\psi_0\ge f\circ\psi_0\ge f$, i.e. $f\circ\psi_0=f$. (In Lemma 7 terms: $k(x)\le k(x^*)$ for all $x$, applied at $x^*$, gives
  equality.) So Theorem 9 depends only on Lemma 1(c), Prop. 2, the first expansion of Lemma 4, Lemma 5(i),(iii) and Lemma 7. This removes the
  only place where a quantitative constant ($C_*$) enters; Lemma 8 remains a correct (and numerically non-sharp) statement of independent use
  (e.g. for Lemma L*).
- Step 4. $\psi_n\to\psi_0$ uniformly: $p_n$ is the inverse of $\alpha_n(\phi)=\phi+\arctan(h_n'/h_n)$, $\alpha_n\to\alpha_0$ uniformly and
  $\alpha_0'\ge c>0$ give $\|p_n-p_0\|_\infty\le\|\alpha_n-\alpha_0\|_\infty/c$. $\Psi_2(K_n)\to\Psi_2(K_0)$ uniformly ($h_n$, $r_n\circ\psi_n$, $a_n$).
  Splitting $\Psi_2(K_n)\circ\psi_n-\Psi_2(K_0)\circ\psi_0$ into two terms and using uniform continuity: $\Psi_2(K_0)\circ\psi_0=\Psi_2(K_0)$. Correct.
- Step 5. Lemma 7 at $K_0$: $-\frac{c_0^3}6k(y(\theta))=-\frac{c_0^3}6k(x(\theta))$, so $k(x)=k(x^*)$; with $k(x)k(x^*)=c_0^{-4}$ and $k>0$: $k\equiv c_0^{-2}$. Correct.
- Step 6. $X''=-c_0^{-2}X$ with $X\in C^2$; uniqueness for the linear ODE; $X(t)=\cos(\omega t)X(0)+\omega^{-1}\sin(\omega t)X'(0)$,
  $\det(X(0),X'(0))=1$: an ellipse centred at $0$. Correct.
- **Remark R2 (auditor; optional strengthening).** The hypothesis "$K_0$ of class $C^2_+$" is automatic once $h_{A_nK_n}\to h_0$ in $C^2$: $K_0$ is
  Radon (Prop. 2(b) needs only Hausdorff convergence), and for a Radon body with $h_0\in C^2$ one has $y(\theta)=\frac{c}{h_0(\theta)}e'(\theta)\in C^2$,
  $|y'|\ge c/R$, $\psi=\arg x+\frac\pi2\in C^1$ with $\psi'=h_0r_0/|x|^2$ (Lemma 5(iii) needs only $y\in C^1$), and $y'=r_0(\psi)\psi'\,e'(\psi)$, hence
  $r_0(\theta)\,r_0(\psi(\theta))=|y'(\theta)||x(\theta)|^2/h_0(\theta)\ge c\,r_{\rm in}^2/R^2>0$. So $r_0>0$ everywhere. (Checked by hand only; not
  needed for the theorem as stated.)
- Quantifiers / hidden assumptions checked: $D_n<\frac12$ is part of the hypothesis ($K^D=\emptyset$ for $D>\frac12$); the homothety centre is $0$
  automatically for symmetric $K$ ($K^D$ is symmetric); no uniformity in $n$ is used beyond what $C^2$ convergence provides; $\lambda_nR\le u_0$
  holds for large $n$; no interchange of limits other than the uniform ones above.
- What the theorem does **not** say (scope, not errors): it does not show that the $K_n$ themselves are ellipses (that is (Q+loc)/Lemma L*); it says
  nothing about sequences that are only Hausdorff- or $C^1$-convergent, or $C^2$-bounded but not $C^2$-precompact.
- **Verdict Theorem 9: VALID** (as stated; with R1 the proof is shorter and independent of Lemma 8's constant).

### Corollary 10
- (a) Correct as a restatement of Theorem 9 (with $\lambda_n\to0\Leftrightarrow D_n\to\frac12$ by Prop. 2(b) for bodies between fixed discs).
  **Fix F2 (minor, wording):** "Equivalently, *every* $C^2$ neighbourhood of the $GL(2)$-orbit of $K_0$ contains no symmetric solution with $D$ close
  enough to $\frac12$" is false as written (a large neighbourhood contains ellipses, which solve $K^D=\lambda K$ for every $D$). Correct statement:
  *there exist $\eta>0$ and $\varepsilon>0$ such that no origin-symmetric solution with $D>\frac12-\varepsilon$ satisfies $\|h_{AK}-h_{K_0}\|_{C^2}<\eta$
  for some $A\in GL(2)$* (proof: otherwise take $\eta=\varepsilon=1/m$ and contradict Theorem 9). ("Neighbourhood of the orbit" should be read
  after normalization, i.e. as above, since the orbit is non-compact.)
- **Fix F3 (minor, scope wording, `NOTE.md` A6 and constructor §0/§9):** "the continuation route to (Q−) from smooth non-elliptic Radon bodies
  [failed]" should read "… fails in the $C^2$ topology (any branch $K_\lambda\to K_0$ in $C^2$ mod $GL(2)$)". Branches converging only in a weaker
  topology (curvature oscillating at scales $\ll\lambda$, or $C^2$-bounded but not $C^2$-precompact) are not excluded by Theorem 9. A branch produced
  by an implicit-function/Lyapunov–Schmidt continuation would converge in $C^2$, so the natural route is indeed excluded.
- (b) Correct: contradiction argument with a fixed normalization (John position, unique up to $O(2)$; the normalized family is still relatively
  compact), Arzelà–Ascoli for the $C^{2,\alpha}$ example, and Theorem 9 applied with $A_n$ the normalizing maps.
- **Verdict Corollary 10: VALID WITH FIXES (F2, F3).**

### Other statements in `constructor_A.md` (not rated items; recorded for the ledger)
- §7 "(i) solutions without $C^2$ compactness. Their limits are non-smooth Radon bodies (corners at $x$ ↔ flat pieces at $x^*$, e.g. the
  affine-regular hexagon or $\ell_p/\ell_q$ Radon curves) … This is the only remaining room": imprecise. The $\ell_p/\ell_q$ Radon curves have
  neither corners nor segments (they are $C^1$ and strictly convex, with curvature $0$ at one point and $\infty$ at its conjugate); limits may
  also be $C^{1,1}$ strictly convex Radon bodies, or $C^2$-limits of non-elliptic solutions converging to ellipses (if Lemma L* fails). Suggested
  wording: "solutions whose normalized support functions are not precompact in $C^2$, or that converge in $C^2$ to an ellipse without being
  ellipses".
- §6 (formal Lyapunov–Schmidt picture): spot-checked the multiplier $(k^2-4)/3$ on $k\equiv2\ (4)$: from R2-type formulas on a near-disc quarter arc,
  $\mathcal G=-\frac1{6c}[h^3r-c^4/(rh^3)]\approx\frac{k^2-4}3\varepsilon\cos k\theta$ for $h=1+\varepsilon\cos k\theta$. Consistent. Formal only.
- §8 numerics: not re-run (my own numerics above cover Lemmas 1, 4, 5, 7, 8 independently).

## 2. Literature / novelty check

### Searches done (2026-12-08; third-party downloads kept in `/tmp`, none in the repository)
1. Citation index, `filter=cites:<Wid>` on the source paper (DOI 10.33044/revuma.5089; 4 citing works): Zawalski 2025
   (arXiv:2507.11850, full text read); Fish–Ryabogin–Sun–Yaskin 2026 (arXiv:2610.10229, "FRSY", full text read); Marcondes–Stancu 2026,
   "On certain infinitesimal homothetic conditions in affine geometry" (full text not accessible, abstract only); Ayala Figueroa et al. 2026,
   triangular width (title only; out of scope).
2. Same filter on Zawalski 2025 (4 citing works: two on illumination bodies, a Scottish Book history, Marcondes–Stancu): nothing relevant.
3. Same filter on Schütt–Werner 1994, "Homothetic floating bodies" (40 citing works), and Werner–Ye 2011, "On the homothety conjecture"
   (22 citing works): all titles scanned. Abstracts or text checked where relevant: Florentin–Schütt–Werner–Zhang 2022, "Convex floating bodies of
   equilibrium" (text); Liu–Werner–Ye–Zhang 2025, survey "Archimedes' principle of flotation and floating bodies" (publisher page only, no text);
   Soltan 2025, survey "Classes of homothetic convex sets" (abstract: projections, sections, homothety classes); Martinez-Maure–Rochera 2026
   (Zindler curves, Ulam's problem). None treats homothety with $D\to\frac12$ beyond what is listed below.
4. arXiv API: "Radon curve" AND curvature; "Radon curves" AND affine; homothety AND flotation; "floating body" AND homothetic;
   "Busemann-Petty" AND Radon; "intersection body" AND "floating body"; title "Ulam floating bodies" (Huang–Slomka–Werner, arXiv:1803.08224:
   a different construction, related to $p$-affine surface area and Ulam's problem; not relevant).
5. Normed-plane literature on Radon curves and curvature: Martini–Swanepoel, "Antinorms and Radon curves" (Aequationes Math. 2006);
   Martini–Swanepoel–Weiss, Minkowski-geometry survey, Parts I–II; Balestro–Martini–Teixeira, "A new construction of Radon curves and related
   topics" (arXiv:1602.06567), the survey of curvature concepts in normed planes, and "A new geometric viewpoint on Sturm–Liouville eigenvalue
   problems" (arXiv:1809.02975, "BMT"); web searches on Radon curves and curvature, planar Busemann–Petty Problem 5, and the homothety
   conjecture near $D=\frac12$.
6. Borůvka's dispersion theory of $y''=q(t)y$ (§17), for the conjugacy/dispersion structure.

### Findings, claim by claim
- **Lemma 1(b)** ($h_{K_\delta}=t$ for symmetric $K$; chord midpoints lie on $\partial K_\delta$): **KNOWN.** Meyer–Reisner 1991 (Geom. Dedicata 37),
  quoted in Florentin–Schütt–Werner–Zhang 2022 as "for a symmetric convex body $K$, $K_{[\delta]}=K_\delta$"; Dupin's midpoint property is classical.
  The planar proof with $t+t''=\frac\ell4(c_+-c_-)$ is a self-contained re-derivation, not a new result. Lemma 1(a),(c),(d): routine
  reformulations (compare the functional in ANRSY §2 and Zawalski §3.3).
- **Proposition 2:** **KNOWN in substance.** Zawalski 2025, §3.3: for symmetric $K\subset\mathbb R^n$ and $\delta=\frac12|K|-\varepsilon$,
  $\varepsilon^{-1}F_\delta(K)\to I^*K$ in Hausdorff distance (via $|K\cap\xi^\perp|\,h_{F_\delta(K)}(\xi)=\varepsilon+o(\varepsilon)$). In the remark
  after his Thm 4.19: in the plane, $K$ is homothetic to $I^*K$ iff $\partial K$ is a Radon curve (Busemann–Petty 1956, Problem 5; Radon 1916),
  so "the answer to the limiting case … is negative". Only the explicit $O(\lambda)$ bound in (a) and the bookkeeping for sequences of
  solutions in (b) go beyond this, and both are routine.
- **Lemma 5** (conjugacy involution, $\psi\circ\psi=\mathrm{id}+\pi$): **KNOWN (classical).** Birkhoff orthogonality is symmetric exactly on Radon
  curves (Radon 1916; Day 1947; Martini–Swanepoel 2006). In parametric form: BMT Thm 5.5 ($m(t)+m(t+m(t))=\frac l2$) and Zawalski's remark
  ($\gamma'(t)\parallel\gamma(s)$).
- **Lemma 7** ($c^4k(x)k(x^*)=1$): **ingredients KNOWN; the identity itself NEW AS FAR AS WE CAN TELL as an explicit statement (elementary).**
  Zawalski Prop. 3.23: $\gamma'/(2\det(\gamma,\gamma'))$ parametrizes $\partial I^*K$; his remark differentiates the conjugacy relation once.
  BMT Thms 5.4–5.5: on Radon planes the Hill equation $u''+fu=0$ attached to the norm has $u'(t)=u(t+m(t))$ for every solution and
  $m(t)+m(t+m(t))=\frac l2$. Here $f$ is the centro-affine curvature in the $\det(X,X')=1$ parametrization, which by their Thm 6.2 is the
  inverse Minkowski curvature. The product identity follows in one line: with $\sigma=t+m$, differentiating $u'=u\circ\sigma$ gives
  $\sigma'=f$, and $(\sigma\circ\sigma)'=1$ gives $f(\sigma(t))f(t)=1$. It is not stated in any source checked: BMT 2016/2018,
  Martini–Swanepoel 2006, the Minkowski-geometry surveys, the curvature-concepts survey, or Borůvka §17. A write-up should present it as a
  short corollary of BMT Thms 5.4–5.5 and Zawalski Prop. 3.23, not as a main result.
- **Lemmas 3, 4, 6, 8:** technical (implicit-function calculus and Taylor expansion of chord functions; Lemma 8 is elementary). NEW AS FAR AS WE
  CAN TELL in this form, but not results in their own right. Theorem 9 needs neither Lemma 8 nor the derivative estimate in Lemma 4 (R1).
- **Theorem 9** ($C^2$ rigidity at $D\to\frac12$): **NEW AS FAR AS WE CAN TELL.** Closest results:
  - ANRSY Thm 1.1: symmetric, $\gamma$-close to the disc, $D$ in a compact subset of $(0,\frac12)$. The asymmetric counterexamples of their
    Thm 1.2 have $D\to\frac12$.
  - FRSY Thm 5.2 (plane): homothety for **every** $\delta$ in an open interval. FRSY Thm 5.1 ($n\ge3$, symmetric, $C^\infty$): every
    $\delta\in(\delta_0,\frac12|K|)$. Neither has a statement for a sequence.
  - Zawalski 2025: identifies the limit problem and its non-elliptic Radon solutions, and proves the buoyancy analogue (his Thm 4.17); he has
    no result about actual homotheties with $D_n\to\frac12$.
  - Schütt–Werner 1994, Stancu 2006, Werner–Ye 2011: the $\delta\to0$ end.
  - Marcondes–Stancu 2026: abstract only. It says homothety between a smooth body of positive Gauss curvature and "certain small parameter
    deformation" of it implies an ellipsoid, which most plausibly means the small-$\delta$ end. Residual risk: the full text should be checked
    before any public claim.

  The mechanism (the second-order obstruction $\Psi_2-\Psi_2\circ\psi=\frac{c^3}6(k(x)-k(x^*))$ on the conjugacy involution) appears in none
  of these sources.
- **Corollary 10** (with F2, F3): **NEW AS FAR AS WE CAN TELL** (same searches). It sharpens Zawalski's negative answer for the limit problem:
  non-elliptic Radon bodies solve the limit equation, but they are not $C^2$ limits (mod $GL(2)$) of genuine symmetric solutions.
- **Single-body special case** (Theorem 9 with a constant sequence): an origin-symmetric $C^2_+$ body $K$ with $K^{D_n}=\lambda_nK$ for some
  sequence $D_n\to\frac12$ is an ellipse. **NEW AS FAR AS WE CAN TELL.** It is incomparable with FRSY Thm 5.2: it needs only a sequence
  accumulating at $\frac12$ instead of an open interval of densities, but it assumes symmetry and $C^2_+$, which FRSY do not.
