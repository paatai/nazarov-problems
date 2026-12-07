# Hostile audit B (with literature check) — rough-burgers, `constructor_A.md` §§5–7

STATUS: FINAL (2026-12-07). No fatal error found. Lemma 5.1 VALID; Theorem 4 VALID; Corollary 5.2 VALID WITH FIXES (statement of (b));
Remark 5.3(a) VALID WITH FIXES (wording); Lemma 6.1 VALID; Theorem 5 VALID WITH FIXES (one missing line: $v(0)=u_0$); Proposition 7.1
VALID WITH FIXES (the same line; the parenthetical "(and in $\mathcal W^\infty$)"). Literature: Theorem 4 new as far as we can tell; Theorem 5
partly known (classical method, a close nonlocal analogue exists) and new as an explicit statement as far as we can tell; Lemma M open as far
as we can tell; the Alibaud–Andreianov introduction sentence is not supported by the works it cites.

- Role: hostile auditor B with literature check (`targets/ROLES.md`, "Hostile auditor" and "Literature"). Written for inclusion in `AUDIT.md`
  by the coordinator. This file and `code_auditB/` are the only repository files written.
- Version audited: `targets/rough-burgers/constructor_A.md`, modified 2026-12-07 14:08, 49103 bytes (unchanged at the end of the audit).
  Scope: Lemma 5.1, Theorem 4, Corollary 5.2, Remark 5.3, Lemma 6.1, Theorem 5, Remark 6.2, Lemma M, Proposition 7.1, Remark 7.2, and the
  paragraph "Literature status of Lemma M". Also read, because §§5–7 depend on them: §1 (Definition D, facts (S1)–(S5)), Lemma 3.1 with its
  supplement for $1<p<2$, `NOTE.md` §§1–2.
- Scratch (third-party sources, query logs): `/tmp/rb_hostB/`, outside the repository. Code: `targets/rough-burgers/code_auditB/` (two
  scripts, 4 KB, single-threaded, double precision).

## 0. Verdicts

| item | verdict | fixes (§3) |
|---|---|---|
| Lemma 5.1 | VALID | — |
| Theorem 4 | VALID | — |
| Corollary 5.2 | VALID WITH FIXES | F1 |
| Remark 5.3(a) | VALID WITH FIXES | F2 |
| Lemma 6.1 | VALID | — |
| Theorem 5 | VALID WITH FIXES | F3 |
| Proposition 7.1 | VALID WITH FIXES | F3, F4 |

Minor items outside the verdict list: F5 (Remark 5.3(c)), F6 (Lemma M, "equivalently: entropy solutions"), F7 (Remark 6.2(c)). Remarks
6.2(a) and 7.2 are labeled sketches and are not claimed; no error was found in them at the level of a sketch.

## 1. Cited statements: they exist and apply as used

Companion paper `paper/burgers-continuity/main.tex` (amsart; numbers checked against the source):
- Lemma 2.2 = `lem:kernel` (TeX l. 165): for $f\in C^2(\mathbb T)$ and a maximum point $x_0$, $\Lambda f(x_0)\ge0$. Used in Lemma 6.1(i),(ii)
  for $\varphi(\cdot,s)$ and $\psi(\cdot,s)$, which are $C^\infty$. Applies.
- Lemma 2.6 = `lem:smooth` (l. 213): enters only through (S3). Applies.
- Lemma 3.5 = `lem:oleinik` (l. 292): contains the Danskin-type argument (the spatial maximum is Lipschitz in time and its derivative is the
  time derivative at a maximum point, for a.e. time). Lemma 6.1 uses only this argument, for a smooth function on a compact set, where it does
  not depend on the equation. Applies.
- Prop. 4.2 = `prop:S` (l. 319): (a) $S(\cdot)u_0\in C([0,\infty);L^1)$, $S(0)u_0=u_0$, comparison and $L^1$-contraction, $S(t)\psi=U_\psi(t)$
  for $\psi\in H^1$ (so constants are fixed points) — this is (S1); (b) semigroup (used in Prop. 7.1); (c) $L^2$ bound = (S2); (d) identification
  with the solution of KNS Thm 5.3 = (S4); (e) Galilean identity (used in the supplement to Lemma 3.1); (f) $S(t)u_0\in H^1$ for $t>0$ when
  $u_0\in L^p$, $p>1$ = (S3). All as cited.
- Lemma 4.4 = `lem:rough` (l. 355): (ii) for $u_0\in L^1$, $t>0$ and every $h>0$, $u(x+h,t)-u(x,t)\le h/t$ for a.e. $x$. This is (O) with
  $\kappa_\varepsilon=1/\varepsilon$. As cited.
- Remark 4.3 = `rem:uniqueness` (l. 351): K3, as cited; it also states that uniqueness among weak solutions is open.
- (S5): the proof in constructor §1 (KNS Lemma 5.1 `lpnorms`, TeX l. 1804–1809, for smooth solutions, then a.e. convergence and Fatou) is correct.
- KNS Thm 2.8 (`unique`, TeX l. 624–632) is conditional uniqueness (K2). KNS (96), $\|u(t)\|_\infty\le Ct^{-1/p}$, is used only in the supplement
  to Lemma 3.1 and in Remark 5.3(c).

Alibaud–Andreianov (arXiv:0907.3695v3, TeX source; `\numberwithin{...}{section}` with a separate counter per environment): Definition 2.2 =
weak solutions ($u\in L^\infty$); Theorem 2.1 = existence and uniqueness of entropy solutions for $u_0\in L^\infty(\mathbb R)$ [Alibaud 2007];
Proposition 3.1 = Oleinik inequality $\partial_xu(t)\le1/t$ in $\mathcal D'(\mathbb R)$ for the entropy solution, $u_0\in L^\infty(\mathbb R)$;
Remark 3.1 = "we think that the Oleĭnik inequality gives a necessary and sufficient condition for a weak solution to be an entropy solution
(as for pure scalar conservation laws ...)". The constructor's arXiv numbers (Def. 2.2, Prop. 3.1, Remark 3.1) are correct. The journal
numbers (Def. 2.4, Remark 3.2) were not checked against the journal version.

## 2. Line-by-line audit

### Lemma 5.1 — VALID
1. Extension to $\psi\in H^1(0,T)$ vanishing on $[T-\delta,T)$: even reflection and mollification with radius $<\delta/2$ give $\psi_n\in
   C^\infty([0,T))$ supported in $[0,T-\delta/2]$, hence admissible; $\psi_n'\to\psi'$ in $L^2(0,T)$ and $\psi_n\to\psi$ uniformly. The three terms
   converge because $g\in L^2$, $\beta g\in L^1$ (Cauchy–Schwarz) and $h\in L^1$. Correct.
2. $\psi=e^B\chi$: $|e^B|=e^{\operatorname{Re}B}$ is bounded on $[0,T]$ and $(e^B)'=\beta e^B\in L^2$, so $\psi\in H^1$ and $\psi$ vanishes near
   $T$; $\psi'-\beta\psi=e^B\chi'$. Correct.
3. Fubini: $\int_0^T(\int_0^tK)\chi'=-\int_0^TK\chi$ (uses $\chi(T)=0$). Du Bois-Reymond gives $R\equiv r$; $\chi(0)=1$ gives $r=0$. Correct.
4. The conclusion holds for a.e. $t$; Theorem 4 uses it for countably many $k$, so there is a common null set.
5. The variant "with initial term" used in the quantitative part of Theorem 4 (apply the lemma to $g-e^{-(B-B(t_1))}g_0$) is correct: for
   $\psi\in H^1$ vanishing near $T$, $\int_{t_1}^T(e^{-(B-B(t_1))}\psi)'=-\psi(t_1)$, which cancels the datum term.

### Theorem 4 — VALID
1. Difference identity: subtracting the two identities (D) cancels the datum terms; $\frac12(u^2-v^2)=aw$. Correct.
2. $c\in L^2(0,T)$: $|c(t)|\le|a(x,t)|+\theta$ for a.e. $x$; integrating over $\mathbb T$ (measure 1) gives $|c(t)|\le\|a(\cdot,t)\|_{L^2}+\theta$,
   which is in $L^2(0,T)$ because $T<\infty$. Measurability of $c$ is a hypothesis. Correct.
3. Test functions: $\cos(2\pi kx)\psi(t)$ and $\sin(2\pi kx)\psi(t)$ with real $\psi\in C_c^\infty([0,T))$ are admissible, and linearity gives
   $e^{-2\pi ikx}\psi(t)$ with complex $\psi$. Correct.
4. Fourier identity: $\iint w\varphi_t=\int\hat w\psi'$; $\iint aw\varphi_x=-2\pi ik\int\widehat{aw}\,\psi$ with $\widehat{aw}=c\hat w+\hat f$ because
   $c$ depends on $t$ only; $\iint w\Lambda\varphi=2\pi|k|\int\hat w\psi$. The signs agree with the displayed identity. Equivalently,
   $\hat w_t+\beta\hat w=-2\pi ik\hat f$ in $\mathcal D'$, with zero datum.
5. Hypotheses of Lemma 5.1: $g=\hat w(k,\cdot)\in L^2(0,T)$ since $|\hat w(k,t)|\le\|w(t)\|_{L^2}$; $\beta\in L^2$ by 2; $h=-2\pi ik\hat f(k,\cdot)\in
   L^2\subset L^1$ since $|\hat f(k,t)|\le\theta\|w(t)\|_{L^2}$. Correct.
6. Duhamel formula: $B(t)-B(s)=2\pi|k|(t-s)+2\pi ik\int_s^tc$, and $|e^{-2\pi ik\int_s^tc}|=1$ because $c$ is real. For $k=0$, $\beta=0$ and $h=0$,
   so $\hat w(0,t)=0$. Correct.
7. Young on $(0,T)$: $\|\rho_k*F\|_{L^2(0,T)}\le\|\rho_k\|_{L^1(0,T)}\|F\|_{L^2(0,T)}$ with $\|\rho_k\|_{L^1(0,T)}=1-e^{-2\pi|k|T}\le1$. Correct.
8. Parseval for a.e. $t$ (where $w(t)\in L^2(\mathbb T)$) and Tonelli: $\|w\|^2=\sum_k\|\hat w(k,\cdot)\|^2\le\sum_{k\ne0}\|\hat f(k,\cdot)\|^2\le
   \|f\|^2\le\theta^2\|w\|^2$, and $\|w\|<\infty$. Correct.
9. Quantitative version: the free part $e^{-2\pi|k|(t-t_1)-2\pi ik\int_{t_1}^tc}\,\hat w(k,t_1)$ has $L^2(t_1,T)$ norm $\le(T-t_1)^{1/2}|\hat w(k,t_1)|$;
   Minkowski in $\ell^2_kL^2_t$ gives $\|w\|\le(T-t_1)^{1/2}\|w(t_1)\|_2+\theta\|w\|$. The conserved mean ($k=0$) is included. Correct.

Attacks tried, none successful:
- Could the phase spoil the bound? No: Young uses only the modulus of the kernel.
- Is boundedness of $u,v$ needed? No: $L^2(\mathbb T\times(0,T))$ suffices, so the statement's generality is justified.
- Is $u_0\in L^2$ needed? No: the datum terms cancel.
- Is $\theta<1$ used elsewhere? Only in the final absorption.
- Is $T<\infty$ essential? It is used only for $c\in L^2$; uniqueness on every finite interval gives uniqueness for $T=\infty$.
- Special case: the non-unique pair of Theorem 2 (stationary $V$ versus $S(\cdot)V$) has $u+v$ unbounded ($V\notin L^\infty$), so it is
  consistent with Theorem 4.

### Corollary 5.2 — VALID WITH FIXES (F1)
- (a): For bounded measurable $F$ and $K\ge\|F\|_\infty$, $t\mapsto\|F(\cdot,t)+K\|_{L^j(\mathbb T)}$ is measurable (Tonelli), and on a
  probability space $\|g\|_{L^j}\to\|g\|_{L^\infty}$, so $m$ and $M$ are measurable. $M-m\le\operatorname{osc}u+\operatorname{osc}v$ for a.e. $t$,
  and $c=(m+M)/4$ gives $|u+v-2c|\le(M-m)/2\le2\theta$. Correct.
- (b): The maximum principle follows by comparison with constants ((S1), $S(t)M_0=M_0$). $S(\cdot)u_0$ is a distributional solution by Lemma
  3.1, since $u_0\in L^\infty\subset L^2$. Applying (a) with $4\theta=\delta_0+\delta<4$ is correct.
- Defect: for $\delta<\delta_0$ the class in (b) is empty, because $S(\cdot)u_0$ itself fails the constraint near $t=0$. Indeed $S(t)u_0\to u_0$
  in $L^1$; along any sequence $t_n\to0$ a subsequence converges a.e., and $\operatorname{ess\,sup}$ ($\operatorname{ess\,inf}$) is lower (upper)
  semicontinuous under a.e. convergence, so $\liminf_{t\to0}\operatorname{ess\,osc}S(t)u_0\ge\delta_0$. So "is the only distributional solution
  ... for any fixed $\delta<4-\delta_0$" is literally false for $\delta<\delta_0$. The uniqueness content (every such $v$ equals $S(\cdot)u_0$)
  is right. The "in particular" clause ($\delta=\delta_0$) is right.
- (c): remark level. For integer $B$, $u(Bx,Bt)$ is again 1-periodic, and boosts change only $c(t)$. No error.

### Remark 5.3 — (a) VALID WITH FIXES (F2); (b) correct; (c) F5
- (a): The value 1 is right. The mode-$k$ operator $F\mapsto\int_0^t2\pi ik\,e^{-2\pi|k|(t-s)}F(s)\,ds$ on $L^2(0,T)$ has norm at most
  $\|\rho_k\|_{L^1(0,T)}=1-e^{-2\pi|k|T}<1$. Its norm is at least the ratio for $F\equiv1$, which is
  $\big(1-2(1-e^{-L})/L+(1-e^{-2L})/(2L)\big)^{1/2}$ with $L=2\pi|k|T$, and this tends to 1 as $|k|\to\infty$. So the operator norm on
  $L^2(\mathbb T\times(0,T))$ is exactly 1 and is attained by no mode (numerics in §4).
- The parenthesis in (a), "supremum over $k$ of $\|\rho_k\|_{L^1}$, approached as $|k|\to\infty$", conflates two quantities:
  $\|\rho_k\|_{L^1(0,\infty)}=1$ for every $k\ne0$, so there is nothing to approach. What tends to 1 is the truncated quantity
  ($\|\rho_k\|_{L^1(0,T)}$, or the $L^2(0,T)$ operator norm). The conclusion "θ<1 cannot be relaxed by this argument" stands.
- (b): For $\lambda<1$ the mode-$k$ kernel $2\pi ik\,e^{-(2\pi|k|)^\lambda\tau}$ has $L^1$ norm $(2\pi|k|)^{1-\lambda}\to\infty$. Correct.
- (c): "is of order $t^{-1/p}$" overstates: only the upper bound $\lesssim t^{-1/p}$ (KNS (96)) is available. The point needed is that
  $\operatorname{osc}S(t)u_0\to\infty$ as $t\to0$ when $u_0\notin L^\infty$, which follows from the lower semicontinuity above.

### Lemma 6.1 — VALID (standard)
- Existence, uniqueness, smoothness: the Galerkin energy estimate is right. $P_N$ commutes with $\partial_x$ and is self-adjoint, so
  $\langle\partial^mP_N(b\varphi_x),\partial^m\varphi\rangle=\langle\partial^m(b\varphi_x),\partial^m\varphi\rangle$ for $\varphi=P_N\varphi$. The top-order term is
  $-\frac12\int b_x(\partial^m_x\varphi)^2$, and the lower-order commutator terms are bounded by $\|b\|_{C^m}$. $\int\partial^m\varphi\,\Lambda\partial^m\varphi\ge0$.
  The constants depend on smooth norms of $b$; this is harmless because (i) and (ii) do not. Smoothness in time follows from the equation,
  since $b$ is smooth in $t$. Uniqueness follows from the $L^2$ estimate.
- (i): At a maximum point $x_s$, $\varphi_x=0$ and $\Lambda\varphi(x_s,s)\ge0$ (Lemma 2.2), so $\varphi_s\le0$. $M(s)=\max_x\varphi(\cdot,s)$ is
  Lipschitz because $\varphi_s$ is bounded, and $M'(s)=\varphi_s(x_s,s)$ at every point of differentiability and for every maximizer. So
  $M'\le0$ a.e. and $M$ is non-increasing; the minimum is handled the same way. Correct.
- (ii): $\psi=\varphi_x$ solves $\psi_s=b\psi_x+b_x\psi-\Lambda\psi$. At a maximum point with $\psi>0$, $\psi_s\le b_x\psi\le\kappa\psi$.
  $f=(\max\psi)_+$ is Lipschitz with $f'=0$ a.e. on $\{f=0\}$, so $f'\le\kappa f$ a.e. Then $(e^{-\kappa s}f)'\le0$ a.e., hence
  $f(s)\le e^{\kappa s}f(0)$. The same holds for $(\min\psi)_-$. Correct.
- Point used in Theorem 5: the bounds (i) and (ii) depend only on $\|\varphi_T\|_{W^{1,\infty}}$, $\kappa$ and $T-t$, not on $\|b\|_\infty$ or
  higher norms of $b$. Checked numerically (§4).

### Theorem 5 — VALID WITH FIXES (F3)

**Step 0.**
- The set $\{(x,h):f(x+h)-f(x)>\kappa h\}$ is measurable, and each $h$-section is null, so it is null. The change of variables
  $(x,h)\mapsto(x,x+h)$ gives $f(y)\le f(x)+\kappa$ for a.e. $(x,y)$. Hence $\operatorname{ess\,osc}f\le\kappa$ and
  $\|f\|_\infty\le\|f\|_1+\kappa$.
- $\sup_t\|v(t)\|_1<\infty$ comes from $C([0,T];L^1)$. For $u=S(\cdot)u_0$ the bound comes from Lemma 4.4(ii).
- $u$ is a distributional solution: Lemma 3.1 for $p\ge2$, and its supplement for $1<p<2$. Checked: $\|S(t)u_0\|_2^2\le
  \|S(t)u_0\|_\infty^{2-p}\|S(t)u_0\|_p^p\le Ct^{-(2-p)/p}$, which is integrable since $p>1$.
- Optional simpler route: Step 0 and Lemma 4.4(ii) give $\|S(t)u_0\|_\infty\le\|u_0\|_1+1/t$, hence $\|S(t)u_0\|_2^2\le
  (\|u_0\|_1+1/t)^{2-p}\|u_0\|_p^p$, also integrable for $p>1$, without KNS (96) and (S4).

**Step 1.**
- For large $n$, $\chi_\delta*\eta_n\in C_c^\infty((\varepsilon/2,T))$. The terms converge because $\sup_t\|v(t)\|_1<\infty$ (for the
  $\chi_\delta'$ term) and $v,v^2\in L^1(\mathbb T\times(\varepsilon/2,T))$ (Step 0).
- Traces: $\frac1\delta\int_\varepsilon^{\varepsilon+\delta}\!\int v\varphi\to\int v(\varepsilon)\varphi(\varepsilon)$ and $\frac1\delta\int_{T-2\delta}^{T-\delta}\!\int v\varphi\to\int v(T)\varphi(T)$.
  These use continuity of $v$ into $L^1$ at $\varepsilon$ and at $T$; the endpoint $T$ belongs to the class. The other terms converge by
  dominated convergence.
- In (6.1), $\frac12(v^2-u^2)=aw$. The one-sided bound for $a$ holds with $\kappa=\max(\kappa_\varepsilon,1/\varepsilon)$, since
  $\frac12(\kappa_\varepsilon+1/\varepsilon)h\le\kappa h$. Correct.

**Step 2.**
- The zero extension in time keeps the one-sided bound in $x$: an $x$-translation never crosses the time boundary, because every time slice is
  either $a(\cdot,t)$ or $0$. For fixed $h$ the inequality holds for a.e. $(x,t)$ (Fubini). So $a^\mu$ satisfies it for all $(x,t)$ and every
  $h>0$, and $a^\mu_x\le\kappa$ pointwise.
- $a^\mu\in C^\infty(\mathbb T\times[\varepsilon,T])$, so Lemma 6.1 applies with $b=a^\mu$ and $t_1=\varepsilon$. Part (ii) gives
  $\|\varphi^\mu_x(t)\|_\infty\le e^{\kappa(T-t)}\|\varphi_T'\|_\infty$, uniformly in $\mu$.
- $\varphi^\mu$ is admissible in (6.1): it is smooth on $\mathbb T\times[\varepsilon,T]$ and can be extended smoothly below $\varepsilon$.
- Algebra: $\varphi^\mu_t+a\varphi^\mu_x-\Lambda\varphi^\mu=(a-a^\mu)\varphi^\mu_x$.
- The error term is at most $\|w\|_\infty\|a-a^\mu\|_{L^1(\mathbb T\times(\varepsilon,T))}e^{\kappa T}\|\varphi_T'\|_\infty\to0$, where $a^\mu\to a$ in $L^1$
  because the extension lies in $L^1(\mathbb T\times\mathbb R)$. The first term is at most $\|w(\varepsilon)\|_1\|\varphi_T\|_\infty$ by (i). Correct.

**Step 3.**
- Step 3 uses $\|v(\varepsilon)-u_0\|_1\to0$, that is, $v(0)=u_0$. The hypotheses give only $v\in C([0,T];L^1)$ and (D) with datum $u_0$.
  Definition D does not state $v(0)=u_0$; NOTE K3 has it as a hypothesis, but Theorem 5 does not.
- The identification follows in one line (F3). With F3, Step 3 is correct, and "the same on $[0,T']$" is fine since all hypotheses
  restrict to $[0,T']$.

**Attacks tried, none successful.**
- Does the proof need $\kappa_\varepsilon$ bounded as $\varepsilon\to0$? No: $\varepsilon$ is fixed in Steps 1–2, and only $\|w(\varepsilon)\|_1\to0$ is
  used. Remark 6.2(b) is right.
- Is the one-sided bound on the correct side? The adjoint runs backward, and in $s=T-t$ the growth of $\varphi_x$ is controlled by
  $\sup b_x$. That is the Oleinik side ($u_x\le\kappa$). For (B), entropy shocks jump down, which (O) allows. For (79) the condition flips,
  as stated.
- Special case: the non-unique solutions of Theorem 2 involve the unbounded $V$, while Step 0 shows that solutions in the Oleinik class are
  bounded for $t>0$. Consistent.

### Remark 6.2
- (a), a sketch: the maximum principle holds for $(-\partial_{xx})^{\lambda/2}$, $\lambda\in(0,2]$ (positive Lévy kernel), and the Galerkin
  construction works at any order, so on $\mathbb T$ the duality argument transfers. AA Prop. 3.1 is stated on $\mathbb R$ with
  $u_0\in L^\infty$, as cited.
- (b): correct.
- (c): see F7.

### Lemma M, Proposition 7.1 — VALID WITH FIXES (F3, F4); Remark 7.2
- Lemma M, first "equivalently": correct. One direction is Lemma 4.4(ii). The converse is Theorem 5 shifted to $t_1$, with
  $v(t_1)\in L^\infty\subset L^p$ and F3.
- Lemma M, second "equivalently: bounded distributional solutions ... are entropy solutions": this needs a periodic entropy theory that
  identifies $S(\cdot)u_0$ with the entropy solution for bounded data (the periodic analogue of Alibaud 2007). It is not proved or cited in
  the file (F6). No proof uses it.
- Prop. 7.1 for $\mathcal W^b_p$:
  - Step 1 of Theorem 5 applies, by continuity into $L^p\subset L^1$ and boundedness on $(\varepsilon/2,T)$.
  - Lemma M applies on $[\varepsilon,T]$.
  - The semigroup property (Prop. 4.2(b)) and (S1) apply.
  - $\|v(\varepsilon)-u_0\|_1\to0$ needs F3. Correct with F3.
- Prop. 7.1, "(and in $\mathcal W^\infty$)": not proved as written.
  - $\mathcal W^\infty(T)$ is $L^\infty(\mathbb T\times(0,T))$ with no continuity in time (`NOTE.md` §2), but Lemma M assumes
    $C([t_1,t_2];L^1)$, and the proof uses Step 1, which needs $L^1$-continuity.
  - A priori a bounded distributional solution is only weakly continuous: after modification, $v\in C_w([0,T];L^2)$, because
    $v_t\in L^\infty(0,T;H^{-1})$. Strong $L^1$ continuity is not automatic.
  - Not fatal: it is a parenthetical in a conditional statement about an open lemma (F4).
- Evidence item 1 is correct. Corollary 5.2(a) applies on $(t_1,t_2)$ to $v$ and to $S(\cdot-t_1)v(t_1)$: both are bounded distributional
  solutions with datum $v(t_1)$, using Step 1 with F3 for $v$, and their oscillations sum to less than 4. Items 2–4 are heuristics, correctly
  labeled.
- Remark 7.2, a sketch: KNS Thm 2.8 needs $u_0\in H^s$ with $s>3/2-2\alpha=1/2$ and $v\in C([0,T],L^2)\cap L^{3/(2\delta)}(H^\delta)$,
  $\frac12<\delta\le1$. Applying it from a.e. $t_0$ with $v(t_0)\in H^\delta$ is plausible. The match between KNS's weak-solution notion and
  (D), and the mean-zero reduction, would need checking; this is not claimed.

## 3. Fixes (all minor, fully specified)

**F1 — Corollary 5.2(b).**
- Replace "for any fixed $\delta<4-\delta_0$" by "for any fixed $\delta\in[\delta_0,4-\delta_0)$"; this interval is nonempty since $\delta_0<2$.
- Alternatively, keep $\delta<4-\delta_0$ and say: "every distributional solution $v\in L^\infty$ with datum $u_0$ and
  $\operatorname{ess\,osc}_xv(\cdot,t)\le\delta$ for a.e. $t$ equals $S(\cdot)u_0$; for $\delta<\delta_0$ there is none".
- The proof is unchanged.

**F2 — Remark 5.3(a).** Replace the parenthesis by: "(for each $k\ne0$ the mode-$k$ operator on $L^2(0,T)$ has norm
$\le\|\rho_k\|_{L^1(0,T)}=1-e^{-2\pi|k|T}<1$, and its norm tends to $1$ as $|k|\to\infty$, e.g. test with $f=e^{2\pi ikx}1_{(0,T)}(t)$; so the
norm is $1$ and is not attained)".

**F3 — Theorem 5 before Step 3, and Proposition 7.1.**
- Insert: "$v(0)=u_0$. Take $\varphi(x,t)=\phi(x)\zeta_\delta(t)$ with $\phi\in C^\infty(\mathbb T)$ and $\zeta_\delta(t)=(1-t/\delta)_+$. This is
  admissible by the approximation argument of Step 1, since $v\in L^2(\mathbb T\times(0,\delta))$ for small $\delta$.
- (D) gives $\frac1\delta\int_0^\delta\!\int v\phi=\int u_0\phi+\int_0^\delta\!\int\zeta_\delta(\frac12v^2\phi'-v\Lambda\phi)$.
- As $\delta\to0$ the left side tends to $\int v(0)\phi$ because $v\in C([0,T];L^1)$, and the last integral tends to $0$ because
  $v\in L^2(\mathbb T\times(0,\delta_1))$. Hence $v(0)=u_0$."
- In Proposition 7.1 add "(and $v(0)=u_0$, as in the proof of Theorem 5)".

**F4 — Proposition 7.1.** Either:
- replace "(and in $\mathcal W^\infty$)" by "(and in $\mathcal W^\infty\cap C([0,T];L^1)$)"; the proof then applies verbatim, because Step 1
  needs only boundedness on $(\varepsilon/2,T)$ and $L^1$-continuity; or
- restate Lemma M without the continuity hypothesis ("a bounded distributional solution on $[t_1,t_2)$ with datum $v_1$ equals
  $S(\cdot-t_1)v_1$ a.e."). The $\mathcal W^\infty$ claim then follows with $t_1=0$, and the $\mathcal W^b_p$ argument is unchanged.

**F5 — Remark 5.3(c).** Replace "is of order $t^{-1/p}$" by "is at most of order $t^{-1/p}$ (KNS (96)) and tends to $\infty$ as $t\to0$
(lower semicontinuity of $\operatorname{ess\,osc}$ under $L^1$ convergence)".

**F6 — Lemma M.** Mark "equivalently: bounded distributional solutions of the critical equation are entropy solutions" as heuristic, or add:
"(granted that for bounded periodic data $S(\cdot)u_0$ is the entropy solution, the periodic analogue of Alibaud 2007, not proved here)".

**F7 — Remark 6.2(c).** "So the Oleinik class is contained in $\mathcal W^b_p$" holds only a posteriori: by Theorem 5 its elements equal
$S(\cdot)u_0\in\mathcal W^b_p$, while a priori an element of the Oleinik class is only in $C([0,T];L^1)$. Write "by Theorem 5".

## 4. Numerics (`code_auditB/`, single-threaded, double precision; evidence only)

`duhamel_norm.py` checks Remark 5.3(a). The mode-$k$ operator is rescaled to convolution with $e^{-\tau}$ on $L^2(0,L)$, with
$L=2\pi|k|T$.
- Lower bound: the Galerkin compression onto $n$ piecewise constants gives a lower bound for the operator norm.
- Upper bound: Young's inequality gives $1-e^{-L}$.
- Explicit lower bound: the ratio for the test function $f\equiv1$.

Output, $n=1600$:

| $L=2\pi|k|T$ | Galerkin norm (lower bound) | $1-e^{-L}$ (upper bound) | ratio for $f\equiv1$ |
|---|---|---|---|
| 0.1 | 0.0611600025 | 0.095163 | 0.0556290871 |
| 1 | 0.4421205531 | 0.632121 | 0.4099893178 |
| 10 | 0.9613806376 | 0.999955 | 0.9219593700 |
| 100 | 0.9995162824 | 1.000000 | 0.9924716621 |
| 1000 | 0.9999947572 | 1.000000 | 0.9992497185 |

The norm is below 1 for every mode and tends to 1, so the exact norm is 1 and is not attained. Discretization: at $L=1000$, $n=400$ gives
0.9999904 and $n=1600$ gives 0.9999948.

`adjoint_maxprinciple.py` checks Lemma 6.1, $\varphi_s=b\varphi_x-\Lambda\varphi$.
- Method: pseudo-spectral, $N=512$, 2/3 dealiasing, integrating-factor RK4, $dt=10^{-4}$, $s\in[0,0.3]$.
- Drift: four random smooth time-dependent drifts with 5 modes each; $\kappa=\max b_x$ ranges from 23.0 to 52.7.
- (i): $\sup|\varphi|$ never increased between checkpoints (every 50 steps), and decayed from about 1 to 0.16–0.34.
- (ii): $\max_s\|\varphi_x(s)\|_\infty/(e^{\kappa s}\|\varphi_x(0)\|_\infty)$ was 0.81, 0.84, 0.74, 0.66 for the four drifts, all $\le1$.
- A first run with a drift 3 times larger violated the CFL condition of the explicit scheme and blew up. That is a numerical instability, not
  a counterexample; it was rerun with the smaller drift.

## 5. Literature check

### 5.1 Sources read (full text unless stated)
- **Alibaud–Andreianov**, arXiv:0907.3695v3 (TeX source): introduction (TeX l. 120–124), Def. 2.2, Thm 2.1, Prop. 3.1, Remark 3.1.
- **Kiselev–Nazarov–Shterenberg** (`data/src/P046/main.tex`):
  - Thm 2.8 is conditional uniqueness (l. 624–632).
  - Uniqueness for rough data is stated as open twice: l. 309–310, "The uniqueness for such solutions is not known and remains an
    interesting open problem"; and §5, Remark 2 (l. 2065–2069).
- **Miao–Wu**, arXiv:0805.3465 (TeX source): uniqueness only within $\tilde L^\infty_T\dot B^{1/p}_{p,1}\cap L^1_T\dot B^{1/p+1}_{p,1}$ (proof of
  Prop. 4.1, Step 4). The class of the main theorem is $C(\mathbb R_+;\dot B^{1/p}_{p,1})\cap L^1_{loc}(\mathbb R_+;\dot B^{1/p+1}_{p,1})$.
- **Chan–Czubak**, arXiv:0810.3055 (TeX source): regularity (a smooth solution) for $L^2$ data. No uniqueness theorem; the text was searched
  for "unique".
- **Kiselev's survey**, arXiv:1009.0540 (TeX source):
  - §"Rough initial data", Remark 2: uniqueness of the rough-data solution is "an interesting open question".
  - "Conclusions and some open problems", item 2: "Prove or disprove uniqueness of solutions to Burgers or SQG equation with rough ($L^p$)
    initial data."
- **Dong–Du–Li**, Indiana Univ. Math. J. 58 (2009): abstract only. The full text was not accessible from this environment, and the paper is
  not on arXiv. The abstract claims global well-posedness at $\lambda=1$ for data in a critical Sobolev space ($H^{1/2}$), i.e. in a strong
  class.
- **Iwabuchi**, Ann. IHP Anal. Non Linéaire 32 (2015), "Global solutions for the critical Burgers equation in the Besov spaces and the
  large time behavior": introduction read in an open archive copy. Small-data well-posedness in a critical Besov class. It notes (paraphrase)
  that uniqueness in $L^\infty$ is known for entropy solutions [Alibaud].
- **Abstracts only**:
  - Constantin–Vicol, arXiv:1110.0179: global regularity for critical SQG and Burgers; smooth data.
  - Karch–Miao–Xu, math/0702088: rarefaction asymptotics.
  - Coclite–di Ruvo, arXiv:1403.2349: see §5.3.
- **Not re-read** (cited from AA's text or standard knowledge, and flagged as such):
  - Alibaud 2007 (entropy solutions, $\lambda\in(0,2)$; statement quoted as AA Thm 2.1).
  - Droniou–Gallouët–Vovelle 2003 (weak = unique for $\lambda>1$, as described by AA).
  - Oleinik 1957 and Hoff 1983 (the duality method under one-sided Lipschitz bounds, inviscid).
  - Constantin–Córdoba–Wu 2001 (small-$L^\infty$ data at critical order for SQG, strong solutions).

### 5.2 Queries and results
arXiv API (`export.arxiv.org/api/query`, max 40–50 results). For each query: number of hits, relevant hits, conclusion.

| tag | query | hits | relevant hits / conclusion |
|---|---|---|---|
| fb | all:"fractal Burgers" | 16 | AA, KNS, AIK (entropy asymptotics), Karch–Miao–Xu, steady/periodic states for $\lambda>1$, shock formation: no weak-solution uniqueness at $\lambda=1$ |
| q1 | all:"fractal Burgers" AND all:uniqueness | 8 | same papers (2107.11761 steady states, finite energy; 2107.00772 time-periodic, $1<\alpha<3/2$): none |
| q2 | abs:Oleinik AND abs:fractional | 4 | Ignat–Stan 1703.02908 (Oleinik estimate for asymptotics, subcritical): none |
| q3 | abs:"fractal conservation" AND abs:uniqueness | 1 | discontinuous Galerkin scheme: none |
| q4 | abs:"critical Burgers" | 5 | Miao–Wu; Albritton–Beekie 2010.09065 (long-time behaviour): none |
| q5 | abs:"weak-strong uniqueness" AND (fractional OR nonlocal OR fractal) | 20 | cross-diffusion, Euler-type systems: none for Burgers |
| q6 | abs:"weak solutions" AND abs:Burgers AND (fractional OR fractal) | 8 | Chan–Czubak–Silvestre (eventual regularization, supercritical); steady states: none |
| q7 | abs:"one-sided Lipschitz" AND (nonlocal OR fractional OR fractal OR Lévy) | 8 | Coclite–Colombo–Crippa 2304.01309 (Oleinik estimates, nonlocal flux, not diffusion): none |
| q8, q8b | "Leray-Hopf" / Leray Hopf, with Burgers | 0 | — |
| q9 | "entropy solution" AND critical AND (fractional OR fractal) AND Burgers | 0 | — |
| q10 | au:Kiselev AND ti:"active scalars" | 3 | survey 1009.0540 (read): rough-data uniqueness listed as open |
| q11, q11b | fractional conservation laws + weak/uniqueness/entropy | 0, 6 | AA; Cifani–Jakobsen entropy theory; Endal–Jakobsen–Mæhlen: entropy solutions only |
| q12b | au:Czubak | 37 | 0810.3055 (read); 1006.2819 is Navier–Stokes on hyperbolic space: none |
| q13 | au:Iwabuchi AND abs:Burgers | 1 | 2001.07097 (analyticity, strong solutions): none |
| q14 | au:Jakubowski AND abs:Burgers | 3 | 2207.12365 (singular data, $\alpha\in(1,2)$, $d\ge2$, existence): none |
| q15 | abs:Burgers AND abs:"critical dissipation" | 4 | Chan–Czubak, survey, Iwabuchi: none |
| q16 | ti:singularities AND ti:Burgers | 27 | blow-up and stochastic papers: none |
| q17, q18 | Dong / Constantin–Vicol author searches | 0 | abstract of 1110.0179 fetched by id instead (regularity) |
| q19 | abs:Oleinik AND abs:uniqueness AND (nonlocal OR fractional OR fractal OR Lévy) | 4 | **Coclite–di Ruvo 1403.2349** (§5.3); Ftaka–Nguyen 2605.17422 (singular nonlocal sources, partial uniqueness of entropy solutions) |
| q20 | "weak solutions" AND uniqueness AND "fractional Laplacian" AND "conservation law" | 1 | AA only |
| r1 | abs:Burgers AND abs:Oleinik AND (fractional OR fractal OR nonlocal) | 3 | Coclite–di Ruvo; Ftaka–Nguyen; a nonlocal-flux singular limit: none for fractional diffusion |
| r2 | abs:Burgers AND abs:critical AND abs:uniqueness AND (fractional OR fractal OR dissipation) | 2 | kinetic solutions (nonlocal), analyticity for a nonlocal flux: none |
| r3 | "distributional solutions" AND (nonlocal OR fractional) AND uniqueness AND (convection OR Burgers) | 0 | — |

Three earlier abstract searches made in the same session returned no further relevant work; their query strings were not retained, so they
were replaced by r1–r3. Their hits are subsumed in the table: AIK, Ignat–Stan, Chan–Czubak, Kiselev's survey, Coclite–Colombo–Crippa,
Albritton–Beekie, Jakubowski–Serafin, Iwabuchi, Colombo–Crippa–Marconi, Ftaka–Nguyen.

OpenAlex, `filter=cites:W2018865378` (works citing AA): 45 works, all titles scanned. They concern:
- entropy, kinetic or renormalized solutions of fractional convection–diffusion;
- duality uniqueness of distributional solutions for nonlocal porous-medium equations without convection ("Uniqueness and properties of
  distributional solutions of nonlocal equations of porous medium type", 2016);
- Besov or analytic strong solutions at critical order (Iwabuchi 2014/2015, 2020);
- steady, periodic and travelling waves;
- numerics.

None proves uniqueness of weak or distributional solutions at $\lambda=1$ for bounded or rough data. None proves uniqueness in an Oleinik class
for fractal Burgers.

Web searches (engine-neutral; titles and abstracts only):
- "fractal Burgers Oleinik one-sided Lipschitz uniqueness weak solutions duality";
- "uniqueness of bounded weak solutions critical fractional Burgers";
- "Oleinik inequality characterizes entropy solutions nonlocal / fractional conservation law";
- "critical Burgers small oscillation L^infinity uniqueness".

The hits were AA, Alibaud 2007, Dong–Du–Li (abstract), Iwabuchi 2015, Chan–Czubak, Kiselev's survey, and papers on Oleinik estimates for
large-time asymptotics. Nothing new.

### 5.3 Conclusions per item
- **Lemma 5.1, Lemma 6.1**: known. They are standard tools: the scalar distributional ODE; the nonlocal maximum principle via the
  pointwise inequality at extrema plus Danskin. They are not claimed new.
- **Theorem 4 (and Cor. 5.2, Remark 5.3(a))**: new as far as we can tell. We found no weak-weak uniqueness result for (B) under an
  oscillation bound, and no use of the exact norm-one $L^2$ bound for the critical Duhamel operator.
  - Related but different: small-data well-posedness in strong critical classes (Miao–Wu; Dong–Du–Li; Iwabuchi 2015); small-$L^\infty$ data
    for critical SQG (Constantin–Córdoba–Wu 2001, strong solutions); the $\lambda>1$ Duhamel–Gronwall uniqueness of DGV, for which
    $\lambda=1$ is borderline.
  - The principle (uniqueness of solutions small in a scale-invariant norm via a contraction estimate) is classical in other equations. The
    result is elementary; its point is the Galilean gauge $c(t)$ combined with the exact constant 1.
- **Theorem 5**: partly known. The method is Oleinik's duality (Oleinik 1957; Hoff 1983 in the inviscid case). A close analogue with a
  nonlocal adjoint exists for the Ostrovsky–Hunter equation: Coclite–di Ruvo, arXiv:1403.2349, whose abstract says "we can replace the
  Kruzkov-type entropy inequalities by an Oleinik-type estimate and prove uniqueness via a nonlocal adjoint problem". There the nonlocal
  term is a zeroth-order integral source, not fractional diffusion. For fractal Burgers the statement (uniqueness of distributional solutions
  in the Oleinik class, here at $\lambda=1$ with $L^p$ data) is posed as a belief in AA Remark 3.1, and we did not find it proved. So: new as
  an explicit statement as far as we can tell, by a classical method. A referee would call it a routine adaptation, and §9 of the
  constructor file already says the method is classical.
- **Proposition 7.1**: a direct reduction, nothing to search for.
- **Lemma M**: open as far as we can tell. It is not proved in any cited work. KNS (2008) and Kiselev (2010) list rough-data uniqueness as
  open; the companion paper's Remark 4.3 says uniqueness among weak solutions is open.

### 5.4 The Alibaud–Andreianov introduction sentence
Verified verbatim (TeX l. 122–124): "Such a result has been generalized to the critical case $\lambda=1$ by Kiselev, Nazarov and Shterenberg
[...], Dong, Du and Li [...], Miao and Wu [...] and Chan and Czubak [...] for a large class of initial data (either periodic or $L^2$ or in
critical Besov spaces)." The "result" is uniqueness of weak solutions, $u\in L^\infty$, for $\lambda>1$ (DGV). Checked against the cited
works:
- KNS: only conditional uniqueness (Thm 2.8), and they state that rough-data uniqueness is open.
- Chan–Czubak: no uniqueness theorem.
- Miao–Wu: uniqueness only in their Besov solution class.
- Dong–Du–Li (abstract): well-posedness in a Sobolev class.

None proves uniqueness of arbitrary bounded weak solutions at $\lambda=1$. The sentence is best read as "well-posedness (in strong classes)
has been generalized to $\lambda=1$". Read literally for bounded weak solutions, it would contain Lemma M and is not supported by the cited
works. This confirms the constructor's paragraph and resolves its request "Auditors: please check Dong–Du–Li and Miao–Wu". Miao–Wu was
checked in full and does not prove Lemma M. Dong–Du–Li was checked by abstract only and is very unlikely to: it is a strong-class
well-posedness paper.

## 6. Summary
No fatal error in §§5–7. Lemma 5.1, Theorem 4 and Lemma 6.1 are VALID. Corollary 5.2 and Remark 5.3(a) need wording fixes (F1, F2).
Theorem 5 and Proposition 7.1 are VALID WITH FIXES:
- the one-line derivation of $v(0)=u_0$ from (D) and $L^1$-continuity (F3);
- for Proposition 7.1, the $\mathcal W^\infty$ parenthetical must be restricted to $\mathcal W^\infty\cap C([0,T];L^1)$, or Lemma M restated
  without the continuity hypothesis (F4).

The checkpoints named in the task all pass:
- test functions $e^{-2\pi ikx}\psi$ and $c\in L^2$;
- Young/Parseval with constant 1;
- measurability in Cor. 5.2;
- non-smooth time cut-offs and traces at $\varepsilon$ and $T$;
- $a^\mu_x\le\kappa$ after zero extension and the uniform-in-$\mu$ use of Lemma 6.1(ii);
- convergence of $\iint w(a-a^\mu)\varphi^\mu_x$;
- Step 3 (with F3);
- existence, smoothness and maximum principles in Lemma 6.1.
