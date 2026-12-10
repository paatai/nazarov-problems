# Hostile audit E (fifth pass): bodies of revolution in $\mathbb R^4$ without smoothness

Curated by Paata Ivanisvili

STATUS (2026-12-10; hostile audit, fifth pass). Audited: `constructor_E.md` (434 lines, md5
`7ed52da2daa438332d65ff269c6c62e6`, checked) and `code_E/`. Problem N112 (the fifth Busemann–Petty problem) remains OPEN:
nothing here concerns odd $n$ or bodies that are not of revolution.

Read: `targets/ROLES.md`, `NOTE.md`, `AUDIT.md`, `constructor_B.md` (Prop. 1.2), `constructor_D.md` (§5),
`blind_reconstruction_D.md` (R6, R6$^+$ and the one-sided sketch), `audit_hostile_D.md` (in particular F1),
`blind_statements_E.md`, `constructor_E.md` (all of it), `code_E/check_E.py` with its output, and the paper
`paper/busemann-petty-5/main.tex` (`lem:R4`, `lem:normals`, (S1)–(S4), `thm:crossings`, `lem:samearc`, `lem:sameangle`,
`prop:accum`, `prop:n4`, `thm:ends`, §`sec:open`). Code of this audit: `code_hostile_E/` (two scripts, each with its output
in a `.txt` file; one thread, a few seconds each).

## 0. Verdicts

| Claim | Verdict | Fixes |
|---|---|---|
| Lemma L (same-angle comparison) | VALID | — |
| Lemma G1 (one-sided derivatives of $\rho$) | VALID | — |
| Lemma G2 and its Consequence | VALID | F3 (cosmetic) |
| (Mon), the translation of (V3) into the $e$-convention | VALID | — |
| Lemmas 3.1, 3.2 | VALID | — |
| Lemma 3.3 | VALID | F1 (bookkeeping; concerns its use in E1) |
| **Theorem E2** (the two ends, no regularity) | **VALID** | — |
| Remark 2 after E2 (the pole is not a corner) | VALID; its last sentence needs F2 | F2 (that sentence is used nowhere) |
| **Theorem E1** (no interior accumulation, only $h\in C^1$) | **VALID WITH FIXES** | F1 |
| **Theorem E3** (every (BP5) body of revolution in $\mathbb R^4$ is $E_{R,Z}$) | **VALID**, given (V1)–(V6), all verified in earlier passes | — |
| Corollary E4 (every even $n\ge4$) | VALID | — |
| Corollary E5 (Lemma F, Lemma N$_4$, subsumed results) | VALID | — |
| Numerics A–D (`code_E/`) | accurate as labelled; confirmed by independent code (§3) | — |
| §9 (novelty) | needs F4 | F4 |

**Overall: VALID WITH FIXES.** I found no fatal, serious or moderate error. The four fixes (§4) are presentation only: none
changes a statement, the dependence of a constant, or the structure of a proof. Novelty (§5): Theorem E3 and Corollary E4
are NEW AS FAR AS WE CAN TELL; Lemmas G1, G2 are KNOWN (classical convex analysis); Lemma L is elementary; E1 and E2 are new
as stated, with standard methods.

## 1. The geometric lemmas (§2 of the constructor)

### 1.1 Lemma L
$\rho(\gamma)\le h(\gamma)$ because $\rho(\gamma)e(\gamma)\in M$. By (V4), $x_\gamma=|x_\gamma|e(\sigma(\gamma))$ with $x_\gamma=he+h'e'$ and
$e'(\gamma)=e(\gamma+\frac\pi2)$, so the polar angle of $x_\gamma$ is $\gamma+\arctan(h'/h)$ (as $h>0$), and $x_\gamma=q(\sigma(\gamma))$. Then
$\rho(\sigma(\gamma))=|x_\gamma|\ge h(\gamma)$, and $|\arctan v|\le|v|$. Two lines, correct. The hypothesis is only that $\Lambda_\gamma$ is a
Lipschitz constant on the closed arc between $\gamma$ and $\sigma(\gamma)$; every later use supplies exactly that. Tested: 6000
random polygon directions with the exact arc Lipschitz constant, no violation, largest ratio $0.9997$ (§3, test (d)).

### 1.2 Lemma G1
Checked line by line. The gauge is $h_{M^\circ}$ by the bipolar theorem. Schneider's Theorem 1.7.2 gives
$h_{M^\circ}'(x;v)=\max_{y\in F(M^\circ,x)}\langle y,v\rangle$. The face $F(M^\circ,e(\psi))$ is $\{e(\beta)/(\rho(\psi)\cos(\beta-\psi)):\beta\in B(\psi)\}$:
both inclusions are as written. Then $\langle e(\beta),e'(\psi)\rangle=\sin(\beta-\psi)$, and $|e(\psi+t)-e(\psi)-te'(\psi)|\le t^2/2$ together with
the gauge's Lipschitz constant $1/r_0$ makes the $O(t^2)$ error harmless. The left derivative is
$-h'_{M^\circ}(e(\psi);-e'(\psi))$, which gives the minimum. Sign check: at a vertex with $\psi\in B(\psi)$ the formula gives
$\rho'(\psi+)\le0\le\rho'(\psi-)$, a local maximum of $\rho$, as it should be.

G1(b): $\rho$ is Lipschitz on $\mathbb R$, hence absolutely continuous, and the supremum is finite, since by (a)
$\rho\max_\beta|\tan(\beta-\psi)|=\max(|\rho'(\psi+)|,|\rho'(\psi-)|)\le\Lambda$. It is applied on an open interval and passes to the
closure by continuity. The point that matters later is that **G1(b) on an open interval $I$ never looks at $B(\psi_0)$ for
an endpoint $\psi_0$ of $I$**, so a large normal cone at an endpoint is harmless. Tested: 902 polygon vertex directions,
one-sided difference quotients with steps $10^{-7}$ and $10^{-9}$, largest error $1.8\cdot10^{-6}$ relative to
$1+|\rho'(\psi+)|+|\rho'(\psi-)|$ (§3, test (a)).

### 1.3 (Mon) in the $e$-convention
`lem:normals` (main.tex, the displayed claim in the proof) is stated for $u(\theta)=(\cos\theta,\sin\theta)$ with
$0<\phi'-\phi<\pi$ and gives $\theta\le\theta'$. Under $e(\gamma)=u(\frac\pi2-\gamma)$ both angles reverse orientation. With
$x=q(\psi_1)$, $y=q(\psi_0)$ and $\phi_i=\frac\pi2-\psi_i$, the condition $\psi_0<\psi_1<\psi_0+\pi$ becomes $0<\phi_0-\phi_1<\pi$, and the
conclusion $\theta_1\le\theta_0$ becomes $\beta_0\le\beta_1$. Correct. Tested on 94,704 ordered pairs (generic points and vertices) of
random polygons: no violation (§3, test (b)).

### 1.4 Lemma G2 and the Consequence
Closedness is correct, including that a limit normal angle $\beta^*$ satisfies $|\beta^*-\psi_0|<\frac\pi2$, by
$\rho(\psi_0)\cos(\beta^*-\psi_0)=h_M(e(\beta^*))>0$. (a) is compactness plus closedness. (b) uses (Mon) with the right
orientation: for $\psi\in(\psi_0,\psi_0+r]$, $\beta\ge\beta_0$, and a limit $\beta^*\ge\beta_0+c$ would lie in $B(\psi_0)$ above its maximum.
The mirror statement, $\beta\le\beta_0$ for $\psi\in[\psi_0-r,\psi_0)$, follows from (Mon) with the two points exchanged. In the
Consequence, $|\beta-\psi|\le\beta^{(\cdot)}(r)+r$ when $\beta_0=\psi_0$, and G1(b) on the open interval gives the bound. VALID; F3
only rewords the parenthetical about $\tan$.

## 2. The equation and the three theorems

### 2.1 Lemmas 3.1–3.3
All constants were re-derived. Lemma 3.1 uses $\eta(1)=0$, $1-\cos y\le y^2/2$, $s\ge1/\sqrt2$, (1.1), and $\cos\gamma=\sin y$ in
(3.1). Lemma 3.2 uses $s=\sin\gamma\ge2\gamma/\pi$; the factor $1/\gamma$ in $\chi'$ is real and is paid for in E2 (§2.2).
Lemma 3.3: $\eta(\sin c)=0$ turns (E) into an integral from $\sin c$; the substitution is monotone, with $|dz|\le dy'$; the
reflection identity maps normals $c+\epsilon[0,y]$ to directions $c'-\epsilon[0,y]$. (E$'$) is legitimate because
$s\eta(s)=\int_0^sf$ with $f$ continuous, so $s\eta\in C^1[0,1]$ and $\eta\in C^1(0,1]$. The constant $C_3$ depends on
$s_0=\sin(c-x_0)$, and E1 applies the lemma with $c=a$ and with $c=b$, so $C_3$ must be the larger of the two (F1).

### 2.2 Theorem E2: factor tracking (task point 1, first bullet)
Notation: $m=m(\gamma)$ is the sup of $|\varphi|$ on $[0,\gamma]$ (polar directions), $\mu(\gamma)$ the sup on $[\frac\pi2-\gamma,\frac\pi2]$
(equatorial directions), and $\tau(y)=y+\ell_e(y+\delta_e(y))$.

| Step | quantity | bound | where the factor comes from |
|---|---|---|---|
| 1 (Lemma 3.1) | $\chi(\frac\pi2-y)$ | $C_1y^2m(y)$ | $1-\cos y\le y^2/2$; uses only $\eta(1)=0$ |
| 1 (Lemma 3.1) | $\chi'(\frac\pi2-y)$ | $C_1y\,m(y)$ | $\cos\gamma=\sin y$ in (3.1) |
| 2 (Lemma L, equator) | $\varphi(\frac\pi2-y)$ | $C_1y^2m+\frac{\ell_e(y+\delta_e(y))}{h_{\min}}C_1y\,m\le C_1'y\,m\,\tau(y)$ | $y$ from Step 1, times $y$ or $\ell_e$ |
| 3 | $\mu(\gamma)$ | $C_1'\gamma\,m(\gamma)\tau(\gamma)$ | monotonicity of $m$, $\tau$; $\varphi(\frac\pi2)=0$ |
| 3 (Lemma 3.2) | $\chi(\gamma)$, $\chi'(\gamma)$ | $C_2C_1'\gamma m\tau$, $C_2C_1'm\tau$ | the $1/\gamma$ of Lemma 3.2 eats the $\gamma$ |
| 4 (Lemma L, pole) | $\varphi(\gamma)$ | $C_2C_1'(\gamma+\Lambda/h_{\min})m\tau\le C_*m\tau$ | none needed ($\Lambda$ bounded, $\gamma\le\frac\pi4<1$) |

Every term on every right-hand side carries $\tau$; there is no $O(1)$ term without a small factor. The single dangerous
quantity, the $1/\gamma$ in Lemma 3.2 (from $\eta'=(f-\eta)/s$ with $s\approx\gamma$), is cancelled exactly by the factor $\sin y$
of Lemma 3.1, which survives Step 2 in both terms ($y^2=y\cdot y$ and $y\cdot\ell_e$). The constants $C_1,C_2,C_1',C_*$ depend
only on $\rho_{\max},h_{\min},h_{\max},\Lambda$. The absorption $m(\varepsilon)\le C_*\tau(\varepsilon)m(\varepsilon)$ is on one fixed window with
$m(\varepsilon)\le\rho_{\max}+1<\infty$, so it is not circular. $\varphi(0)=\varphi(\frac\pi2)=0$ holds because the faces $F(M,e_4)$ and
$F(M,e_1)$ are symmetric and so contain $(0,1)$ and $(1,0)$, and $\rho\le h$. The deductions in the Conclusion ($\mu=0$,
then $\chi=0$ near both ends) follow from Step 3 and Lemmas 3.2 and 3.1.

*Linearized consistency.* Near the ball, $h-\rho$ is quadratic in $\chi'$ when $\rho$ is smooth, so at the linear level both
Legendre steps are exact and the loop gains $\gamma^2$, as in R6$^+$. E2's factor $\tau$ replaces this only where $h-\rho$ is
first order in $\chi'$, that is, when $\rho$ is not $C^{1,1}$. One vanishing factor in one Legendre step is indeed enough,
because the other three links of the loop are uniformly bounded after the $\gamma$, $1/\gamma$ cancellation.

**$\ell_e(r)\to0$ (task point 1, second bullet).** The non-ridge statement of `lem:R4` is about $K\subset\mathbb R^4$, and E2
needs $B(\frac\pi2)=\{\frac\pi2\}$ for the meridian. These agree:
(i) $N_K(Re_1)\subset\operatorname{span}(e_1,e_4)$, because $R(\cos\theta,\sin\theta,0,0)\in K$ for all $\theta$ forces $v_2=0$ to first order in
$\theta$, and likewise $v_3=0$;
(ii) conversely, an outer normal $u$ of $M$ at $(1,0)$ has $u_1>0$ (as $0\in\operatorname{int}M$), and rotating any $z\in K$ into $M$ shows
$\langle u,z-Re_1\rangle\le0$.
So $N_M=N_K$ at that point. The proof in `lem:R4` (a ridge gives $h(\beta)=\sin\beta$ near $\frac\pi2$, so $H(s)=s$ near $1$, so
$G$ is constant and $g=0$ there) is correct with $HG=s$ after normalization. Then G2(a) at $\psi_0=\beta_0=\frac\pi2$ and G1(b) give
$\ell_e(r)\le\rho_{\max}\tan(\beta^{(2)}(r)+r)\to0$. No regularity enters.

**$\delta_e\to0$ (third bullet).** $h\in C^1(0,\pi)$ from (V2) and $h'(\frac\pi2)=0$ from the evenness of $h$ about $\frac\pi2$. This
is a separate requirement, not a consequence of non-ridge: a facet $\{1\}\times[-t,t]$ has a unique normal at $(1,0)$, so
$\ell_e\to0$, but $h'(\frac\pi2\pm)=\pm t$, so the comparison arc of Step 2 would not shrink (§3, example (iv)). (V2) excludes
the facet. Step 2's arc lies in $[\frac\pi2-y-\delta_e(y),\frac\pi2-y+\delta_e(y)]$, inside the window of $\ell_e(y+\delta_e(y))$.
Confirmed numerically for meridians that are not $C^{1,1}$ (§3).

**Remark 2 after E2 (the pole is not a corner).** The proof is correct. A cone $B(0)\supset[-\alpha_0,\alpha_0]$ gives
$h=\cos\alpha$, then $\eta=(1-s^2)^{-1/2}-1$, then by (E) $f=(1-s^2)^{-3/2}-1$, so $\rho=1/\sin\psi$ near $\frac\pi2$: an
equatorial facet, which contradicts $h\in C^1$ at $\frac\pi2$. The two ends are dual: a corner at the pole forces a facet at
the equator, and a facet at the pole forces a ridge at the equator. The last sentence of the remark ("Step 4 could use the
local constant at the pole instead") also needs $\delta_p(\gamma)=\sup_{0<\gamma'\le\gamma}|h'|/h\to0$, which is not stated. It holds
(F2), and the sentence is used nowhere.

### 2.3 Theorem E1: side bookkeeping (task point 1, fourth to seventh bullets)
**Step 1 (one-sided transfer).** (S3) in main.tex (line 781) is stated for every monotone bijection, so the decreasing
map $t\mapsto\arccos\sqrt t$ is covered. In the mean value step, the points $\xi_i\in(w_{i-1},w_i)$ increase and $\Phi'(\xi_i)$ has the
sign of $\Phi(w_i)$, which alternates. So the sign changes of $\Phi'$ accumulate at $t_a$ from the right, and those of $\varphi$
accumulate at $b$ from the left. (V5) holds on every open interval, in particular on $U=(b-r,b)$. The endpoint correction
F1 of hostile audit D (only $0\in\mathcal A\Rightarrow\frac\pi2\in\mathcal A$ is proved at the endpoints) is irrelevant here: E1 is
interior, and E3 handles both ends by E2, for every solution, without any reflection argument.

**Steps 2–5, side by side.** Each row is a fact used at $a$ and at $b$:

| object | at $a$ | at $b=\frac\pi2-a$ |
|---|---|---|
| side of accumulation | right: $(a,a+r)$ | left: $(b-r,b)$ |
| Step 3: normal cone | $\max B(a)=a$ | $\min B(b)=b$ |
| Step 4: Lipschitz window | $[a,a+r]$ (G2(b), max) | $[b-r,b]$ (G2(b), min) |
| Step 5: comparison arc | $\sigma(\gamma)\ge a$, arc $\subset[a,a+x+\delta]$ | $\sigma(\gamma)\le b$, arc $\subset[b-x-\delta,b]$ |
| Lemma 3.3: normals from directions | $\chi$ on $a+[0,y]$ from $\varphi$ on $b-[0,y]$ | $\chi$ on $b-[0,y]$ from $\varphi$ on $a+[0,y]$ |

All rows use the same side at each point. Had any row used the other side, the loop would read the side where a corner is
allowed, and it would break. None does.
- Step 3: the tangency point is $e(a)$ itself ($\rho(a)=|x_a|=1$), so a cone beyond $a$ gives $h=\cos(\gamma-a)<1$ on
  $(a,a_2]$, and there are no sign changes there.
- Step 5: (Mon) is applied with $\psi_0=\sigma(\gamma)<\psi_1=a$, where $a<\sigma(\gamma)+\pi$ because $\sigma(\gamma)>\gamma-\frac\pi2>a-\frac\pi2$, and
  with $\gamma\in B(\sigma(\gamma))$ by (V4). At $b$ it is applied with $\psi_0=b<\psi_1=\sigma(\gamma)<b+\pi$. Both orientations are right.
  Tested: 60,000 placements $\beta_a<g<\beta_a+\frac\pi2$ on random polygons, $\sigma(g)\ge a$ every time (§3, test (c)).

**Step 6 (Gronwall).** The pairing is as in the table. The absorption $C_3\ell_x/h_{\min}\le\frac14$ gives
$|v_1|+|v_2|\le\frac53W$, and then $W\le\frac53C_3\int_0^yW$. Only the continuity of $W=|\chi(a+\cdot)|+|\chi(b-\cdot)|$ and of
$v_1,v_2$ is used; no derivative of $\rho$ and no second derivative of $h$ appear. The order of choices is $x_0$, then $C_3$
(F1), then $x$; it is not circular. $a=\frac\pi4$ is included, and Step 3 then gives $B(\frac\pi4)=\{\frac\pi4\}$.

**Consistency with the obstruction in the paper.** §`sec:open` notes, citing Zamfirescu, that Lemma N$_4$ cannot follow
from convexity alone. E1 uses the equation through Lemma 3.3 (causal pairing of $a$ and $b$), so there is no conflict.

### 2.4 Theorems E3, E4, E5
E3: (V1) normalizes. E2 gives $0,\frac\pi2\notin\Sigma$, E1 gives $\Sigma\cap(0,\frac\pi2)=\emptyset$, (S4) gives
$S^-_{(0,\pi/2)}(h-1)<\infty$, and (V6) (Theorem C1 with $k=1$, no smoothness) gives $K=B^4$. All hypotheses of (V2), (V5),
(V6) are met by every normalized solution; no extra hypothesis is smuggled in.
E4: D4 (even $n\ge6$, verified in the fourth pass) together with E3.
E5: Lemma F asks for $K=E_{R,Z}$ under extra smoothness and contact hypotheses, and Lemma N$_4$ for non-accumulation of
the sign changes of $\rho-1$. Both follow from E3. Theorem C(c)–(e), G(b) ($n=4$), H(b) and `prop:n4` conclude ellipsoid,
or less, under extra hypotheses, so they are special cases. VALID.

## 3. Numerics of this audit [numerical; evidence only]

`code_hostile_E/polygons_G1_mon_L.py`, output `polygons_G1_mon_L.txt`. This is an independent implementation (vertex
representation and ray–edge intersection, not the half-plane code of `code_E/`), on 150 random convex polygons with
$0$ in the interior (convex hulls of 5 to 15 random points, seed 777):
- (a) G1(a) at 902 vertex directions: largest scaled error $1.83\cdot10^{-6}$ (steps $10^{-7}$, $10^{-9}$).
- (b) (Mon): 94,704 pairs with $\psi_0<\psi_1<\psi_0+\pi$ ($\psi_1-\psi_0>10^{-12}$), no violation.
- (c) E1 Step 5 mechanism ($\beta_a\in B(a)$, $\beta_a<g<\beta_a+\frac\pi2\Rightarrow\sigma(g)\ge a$): 60,000 tests, no violation.
- (d) Local Lemma L with the exact arc Lipschitz constant: 6000 tests, no violation, largest ratio $0.9997$.

`code_hostile_E/ell_e_examples.py`, output `ell_e_examples.txt`. Meridians that are not $C^{1,1}$ at $(1,0)$:

| example | $\ell_e(10^{-2})$ | $\ell_e(10^{-4})$ | $\ell_e(10^{-8})$ | behaviour |
|---|---|---|---|---|
| superellipse $p=1.1$ | 0.614 | 0.398 | 0.158 | log-slope $0.10=p-1$ |
| superellipse $p=1.3$ | 0.240 | 0.063 | 0.0040 | log-slope $0.30$ |
| superellipse $p=1.6$ | 0.053 | 0.0039 | $1.6\cdot10^{-5}$ | log-slope $0.59$ |
| $x=1-\lvert y\rvert/\log(1/\lvert y\rvert)$ | 0.253 | 0.120 | 0.057 | $\ell_e\log(1/r)\approx1.05$–$1.16$ |
| polygon with corners at $e(\frac\pi2\pm2^{-k})$ | $3.9\cdot10^{-3}$ | $3.1\cdot10^{-5}$ | $3.7\cdot10^{-9}$ | not $C^1$ near $(1,0)$, still $\to0$ |
| facet $\{1\}\times[-t,t]$ | $10^{-2}$ | $10^{-4}$ | $10^{-8}$ | but $\delta_e(0+)=t$ (excluded by (V2)) |
| rhombus (ridge) | 1 | 1 | 1 | the case excluded by `lem:R4` |

$\tau(\varepsilon)$ at $\varepsilon=10^{-1},\dots,10^{-4}$: $0.75,0.65,0.54,0.43$ ($p=1.1$); $0.26,0.085,0.023,0.0059$ ($p=1.6$);
$0.66,0.31,0.19,0.13$ (logarithmic modulus): slow, but tending to $0$. The equatorial Legendre step of E2, Step 2,
$0\le h-\rho\le\ell_e(y+\delta_e(y))|h'|/h$ at $\gamma=\frac\pi2-y$, holds in every case: largest ratios $0.93$, $0.74$, $0.54$
($p=1.1,1.3,1.6$) and $0.83$ (logarithmic modulus), with no violation. The polar step (Step 4) is Lemma L with the global
constant, covered by test (d). The test bodies are not (BP5) solutions (none other than ellipsoids is known); these checks
test only the geometric links of the loops.

## 4. Required fixes (all minor, fully specified)

- **F1 (Lemma 3.3 and E1, Step 6).** Replace "on $\sin(c-x_0)$" by: "on $s_0=\min(\sin(a-x_0),\sin(b-x_0))$; in E1 the same
  constant $C_3$ is used for $c=a$ and $c=b$". Equivalently, define $C_3$ as the larger of the two constants.
- **F2 (Remark 2 after E2, last sentence).** Either delete "Hence Step 4 could use the local constant at the pole instead",
  or add: "To keep the comparison arc near $0$ one also needs $h'(0+)=0$. By G1(a) and $B(\frac\pi2)=\{\frac\pi2\}$, $\rho'(\frac\pi2)=0$,
  so $f(s)=\rho(\frac\pi2-\arcsin s)^3-1=o(s)$ as $s\downarrow0$. By (E), $\eta(s)=o(s)$, and by (E$'$), $\eta'(s)=(f(s)-\eta(s))/s=o(1)$.
  Hence, by (3.1), $h'(\gamma)\to0$ as $\gamma\downarrow0$." Nothing else depends on this sentence.
- **F3 (§2, Consequence, parenthetical).** Replace "(Whenever the argument of $\tan$ is $<\frac\pi2$; …)" by "for all $r$ so small
  that $\beta^{(2)}(r)+r<\frac\pi2$, resp. $\beta^{(\pm)}(r)+r<\frac\pi2$, which holds for small $r$ by G2; G1(b) is applied on the open
  interval and passes to the closed one by continuity."
- **F4 (§9).** Replace "No new literature search was done in this pass" by a pointer to §5 of this audit. Optionally add (V4),
  through Lemma L, to the dependency list of E2 in the ledger.

## 5. Novelty (task point 3)

Searches made in this audit (2026-12-10):
- arXiv API: `all:"fifth Busemann-Petty"` returned 0 entries. `abs:"Busemann-Petty problem" AND abs:fifth` returned 1, the
  local solution near the ball (arXiv:2101.08384, ANRY21). `abs:"Busemann-Petty"` returned 65 entries, of which only ANRY21
  treats the fifth problem. `all:"intersection body operator" AND all:fixed` returned 4 entries: arXiv:1003.4056 (local
  iterations); arXiv:2408.08171 (fixed points of the intersection body operator, a global result for the different equation
  $\rho_{IK}=c\,\rho_K$, with no support function); arXiv:2510.26381 (lower-order operators); arXiv:2607.09412 (stability near
  the ball).
- Citation index: the 9 works citing ANRY21 (OpenAlex work W3124333419). None proves a global result for the fifth
  problem. This agrees with the searches recorded in §5 of `audit_hostile_D.md`.
- Targeted look-ups: arXiv:2605.00299 (constant non-central sections), arXiv:2608.29505 (simultaneous Busemann–Petty and
  Shephard comparisons), arXiv:1303.3813 (intersection bodies that are not polar zonoids, dimensions 4 and 6). All are
  different problems.
- General web searches found only local results near the ball for the fifth problem and its dual. One search engine's
  automatic summary claimed that the fifth problem "forces ellipsoids in dimensions 3 and 4". That conflates it with the
  first (classical) Busemann–Petty problem; it is a false lead, and nothing here relies on it.

Verdicts:
- **Theorem E3 and Corollary E4: NEW AS FAR AS WE CAN TELL.** The paper's §`sec:open` lists $n=4$ without smoothness as open,
  and no source found treats bodies of revolution globally for this equation.
- **Lemmas G1, G2: KNOWN.** They are classical: Schneider §1.7, closedness and upper semicontinuity of normal cones, and
  monotonicity of the normal map of a planar convex curve.
- **Lemma L:** elementary. It is new as stated as far as we can tell, but too simple to count as a contribution.
- **Theorems E1, E2: NEW AS FAR AS WE CAN TELL** as statements about (BP5). Their methods are standard in spirit:
  unique-continuation estimates of Gronwall type, plus convex analysis.

## 6. Most dangerous step

**E1, Steps 3–5: which side.** The tangency point $e(a)$ may be a corner on the non-accumulating side, so every ingredient at
$a$ (normal cone, Lipschitz window, comparison arc, causal pairing) must use the accumulating side, and every ingredient at
$b$ the mirrored side. A single sign slip in translating (Mon) to the $e$-convention would make the loop read the cornered
side and destroy it. I checked each row of the table in §2.3 by hand and tested the two mechanisms numerically (tests (b)
and (c)); everything is consistent. Second most dangerous: **E2, Step 2**, the only place where a vanishing factor enters.
It requires the comparison arc at $\frac\pi2-y$ to stay within $y+\delta_e(y)$ of $\frac\pi2$, which is sound given $h\in C^1$ at
$\frac\pi2$ and non-ridge, both from (V2).
