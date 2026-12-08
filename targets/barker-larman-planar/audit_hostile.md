# Hostile audit of constructor A — planar Barker–Larman problem (N116 = P137-Q5)

Auditor: hostile auditor (first pass), 2026-12-08. Status: final for this pass.

## 0. Version audited
- File: `targets/barker-larman-planar/constructor_A.md`, commit `f8c0757` ("barker-larman-planar (N116): note and constructor A ..."),
  md5 `36d60ad3911f1fd401ecaacb9572b392` — verified at the start of the audit, both for the working tree and for `git show f8c0757:...`.
- Context read: `targets/ROLES.md`, `targets/barker-larman-planar/NOTE.md`, all of `code_A/` (scripts, logs, stored coefficient files).
- Not audited (by instruction): `constructor_A_phase2.md`.
- Scratch code of this audit: `code_hostile/` (outputs as `.txt`).

## 1. Summary of verdicts
**Overall: no fatal error.** All results are VALID or VALID WITH FIXES (minor, specified in §5.2). The numerical near-counterexample is confirmed independently at 40 digits and
extends further than claimed. The planar problem remains open, because L*/L*$_0$ are unproved, as the file says.

| result | verdict | fixes | novelty (§4) |
|---|---|---|---|
| Prop 1 (chart, $\sigma_K$, chord map) | VALID | F1 (cosmetic) | known in substance |
| Thm A (first variation; kernel; multiplier $1+e^{2im\beta}$) | VALID | F2 (citation), F3 (hypothesis wording) | (i) routine; (ii)–(iii) new as far as we can tell |
| Prop 2 (Z ≠ ∅, invariance, alternation, equal rotation numbers, $N$ even ≥ 4) | VALID | F4 (attribution) | parity known (BL Lemma 2); (5) new, elementary |
| Thm C (a)–(d), ellipse remark | VALID | — | (b), (c) new as far as we can tell; (d) known in substance |
| Prop 3 (Lagrange-series identities) | VALID | — | new as far as we can tell |
| Prop 4 (reduction $Q(v,w)=P(v+w)-P(v-w)$) | VALID | — | new as far as we can tell |
| Prop 5 (formal solution to all orders; crossings on $\lvert x\rvert=\sqrt2$) | VALID WITH FIXES | F5 ($g$ is $R$-odd), F6 (quantify "small") | new as far as we can tell |
| Prop 6 (fixed-$w$ linearisation, infinite-codimensional range) | VALID | F7 (typo) | new as far as we can tell |
| §6–§8 numerics and heuristics | CONFIRMED | F8 (reporting: normalisation of $\delta$, family-dependence of the fixed-$w$ law, unreported files, line 14 bound) | near-counterexamples new as far as we can tell |

Independent numerics (§3):
- Every §7 row is reproduced at 40 digits.
- New convex candidates: $(K,R_{\pi/2}K)$ with defect $8\cdot10^{-16}$ to $3.6\cdot10^{-14}$ at differences 0.60–0.78, and $(K,-K)$ with defect $\le7\cdot10^{-15}$ at differences 0.16–0.24.
- $B\subset\operatorname{int}K$ and convexity are certified for all of them.
- In the same symmetric class the free defect lies $10^{8}$–$10^{11.5}$ below the fixed-$w$ plateau.
- The fixed-$w$ stall $e^{-\pi^2/(4\delta)}$ is confirmed in the constructor's test family. In the doubly symmetric class the law is $\approx23e^{-\pi^2/(2\delta_r)}$.

## 2. Line-by-line audit

Notation as in the audited file. "Checked" means every displayed identity and inequality was rederived by hand.

### 2.1 Proposition 1 (coordinates, Poncelet map, chord map) — VALID (cosmetic fix F1)
- Two-tangent fact: with $s=\tan\alpha$, $u(\theta)+s\,v(\theta)=\sec\alpha\,(\cos(\theta-\alpha),\sin(\theta-\alpha))$. So $|x|^2=1+s^2$, the polar angle is
  $\theta-\arctan s$, and $|x|>1$ has exactly the two representations stated. Checked.
- (a) The function $g(s)=\|x(\theta,s)\|_K$ is convex, $g(0)<1$ and $g\to\infty$, so $\{g\le1\}=[-\tilde r,r]$ and $g<1$ on the open interval.
  The right slope at $r$ is at least $(1-g(0))/r$. The bound $r\ge\sqrt{(1+\varepsilon)^2-1}$ holds because the compact $B$ lies in the open set $\operatorname{int}K$.
  Continuity follows from uniqueness of the positive root. Injectivity and surjectivity of $P_K$ follow from the two-tangent fact, and the degree from the
  lift $\theta-\arctan r(\theta)$. Checked.
- (b) Both $Q_K(\theta)=x(\theta+2\arctan\tilde r,\tilde r)=P_K(\hat\sigma\theta)$ and $\hat\sigma^{-1}=\mathrm{id}-2\arctan r$ hold, and $\ell=\tau(\hat\sigma-\mathrm{id})+\tau(\mathrm{id}-\hat\sigma^{-1})$.
  $\rho>0$ because $\hat\sigma-\mathrm{id}\ge c>0$ by compactness. $\rho\ne\frac12$ because $\hat\sigma^2\theta-\theta<2\pi$ strictly, so there is no orbit with $\hat\sigma^2\theta=\theta+2\pi$. Checked.
- (c) $P_K'=(r'-1)v+ru$ and $\langle P_K',u\rangle=r>0$. If $\langle P_K',u(\psi)\rangle=0$, the tangent line of $\partial K$ at $P_K(\theta)$ would be $L_\psi$, but $L_\psi$ meets
  $\operatorname{int}K$ and a tangent line of a $C^1$ convex curve supports $K$. Correct.
  **F1 (cosmetic):** "$\partial K$ is a $C^k$ curve" should read "a regular $C^k$ curve (a $C^k$ embedded submanifold)". The gauge is then $C^k$ off $0$,
  because rays from $0\in\operatorname{int}K$ are transversal to $\partial K$; this is used but not said.
- (d) $T_\ell=S\circ F$, and both factors preserve $d\theta\,dr$ fibrewise. The inverse formula and $T(\theta,r_K)=(\sigma\theta,r_K(\sigma\theta))$ are correct. The plane description
  ($x(\theta,s)\mapsto x(\theta,-(\ell-s))$) is valid for $0<s<\ell$, which is the only range used later.

### 2.2 Theorem A (first variation and its kernel) — VALID (fixes F2, F3: citation and hypothesis wording)
- (i) Differentiating $\tilde r_t=r_t\circ\sigma_t$ and $\sigma_t=\mathrm{id}+2\arctan\tilde r_t$ gives $\dot{\tilde r}(1-2r'\circ\sigma/(1+\tilde r^2))=h\circ\sigma$. The $\theta$-derivative gives
  $\sigma'(1-2r'\circ\sigma/(1+\tilde r^2))=1$, hence $\dot{\tilde r}=(h\circ\sigma)\sigma'$. Checked.
  **F3:** the hypothesis "$r_t\in C^1$ in $(t,\theta)$" suffices, because $P_{K_t}'\ne0$ makes $\partial K_t$ a regular $C^1$ curve, so Prop 1(c) gives
  $\partial_\theta\sigma_t^{-1}>0$; joint $C^1$-ness of $\sigma_t$ then follows from the implicit function theorem. One sentence should say so.
- (ii) $(h\circ\sigma)\sigma'\,d\theta$ is the measure $A\mapsto\mu(\sigma A)=(\sigma^{-1})_*\mu(A)$, so $L_\sigma h=0\iff\sigma_*\mu=-\mu$ (correct). The Jordan-decomposition step is correct.
  - Irrational case: unique ergodicity of a circle *homeomorphism* with irrational rotation number. No Denjoy theorem, no $C^2$ and no bounded variation are needed, and the
    proof correctly uses none. The argument that $\nu$ is $\sigma$-invariant is correct.
  - Rational case: (1) invariant measures are carried by periodic points; (2) all periodic points have the same exact period $N$; (3) $\operatorname{Per}(\sigma^2)=\operatorname{Per}(\sigma)$.
    All three are standard and correctly applied. For $N$ odd: $\sigma^N_*\mu=-\mu=\mu$. For $N$ even, "⇒" uses continuity of $h$ (an open arc lies in the support); "⇐" uses the
    disjoint arcs $\sigma^jJ$ and the telescoping identity $\sigma_*\mu=-\mu+h_0d\theta-\sigma^N_*(h_0d\theta)$. Rechecked: the sign is right for $N$ even, and the density is continuous since $\sigma\in C^1$.
  - **F2:** the theorem number "Katok–Hasselblatt Thm 11.2.9" could not be verified here. The statements are standard, so cite them by content.
- (iii) $1+e^{2im\beta}=0\iff 2mp/q$ is an odd integer. For $q$ odd this is impossible. For $q=2q'$, $p$ is odd and $m=q'k$ with $k$ odd, i.e. $m\equiv q/2\pmod q$. Checked.

### 2.3 Proposition 2 (two bodies with equal tangent chords) — VALID (attribution fix F4)
1. $Z\ne\emptyset$: if the boundaries are disjoint, $\rho_1<\rho_2$ say, so $K_1\subset\operatorname{int}K_2$ and every tangent chord of $K_1$ is a compact
   subsegment of the open chord of $K_2$, hence strictly shorter. Correct. Invariance: from $\tilde r_1=\tilde r_2$ on $Z$, $\hat\sigma_1=\hat\sigma_2$ on $Z$ and $\sigma_1(Z)\subset Z$.
   For $\sigma_1^{-1}(Z)\subset Z$ I rederived $\tilde r_1(\sigma_1^{-1}\theta)=r_1(\theta)=r_2(\theta)=\tilde r_2(\sigma_2^{-1}\theta)$, and $\sigma_1^{-1}=\sigma_2^{-1}$ on $Z$. Correct.
2. $Q_{K_1}(\theta)$ lies in the relative interior of the chord of $K_2$. That relative interior lies in $\operatorname{int}K_2$, because the line meets $\operatorname{int}K_2$ at $u(\theta)$
   (checked by the convex-combination argument). Then $r_1(\sigma_1\theta)<r_2(\sigma_1\theta)$. Correct.
3. Correct: the common orbit in $Z$ has identical lifts.
4. Checked step by step. In particular:
   - $D=(\operatorname{int}K_1\setminus K_2)\cup(\operatorname{int}K_2\setminus K_1)$ in the clockwise chart, because $x(\theta,s)\in\operatorname{int}K_i\iff s<r_i(\theta)$.
   - $T(D)=D$.
   - $T(D_I)=D_{\sigma_1I}$, via the graph $\Gamma_1$ and closures.
   - Finite $d\theta\,dr$-measure of $D$ forces $\sigma_1^kI=I$.
   - The endpoints of $I$ are periodic of exact period $N$, which gives $k=N$.
   - Parity: the sign is constant on the connected arc $I$ and alternates along orbits, so $N$ is even.
   - $N\ne2$ because $\rho<\frac12$.
   - "At least $N$ components of $U$" gives at least $N$ components of $Z$, and $P_{K_1}|_Z$ is a homeomorphism onto $\partial K_1\cap\partial K_2$.

   No gap. **F4 (attribution):** NOTE quotes BL Lemma 2 as the parity statement $N(K)=N(M)$ even. Item 4 *contains* BL Lemma 2 and adds the lens count, rather than
   "being" it. BL's text was not reachable from this environment, so whether the lens count is explicit in BL could not be checked. Write "reproves and slightly extends BL Lemma 2".
5. $r_1\circ\sigma_1-r_2\circ\sigma_2=-w$, the mean value theorem twice, and $\sigma_1-\sigma_2=-2w/(1+\xi^2)$ give $w\circ\sigma_1=-(1-c\,r_2'(\eta))w$. Correct ($c<2$ in fact, since $\xi>0$).

### 2.4 Theorem C — VALID
- (a) $|2\arctan\tilde r-2\beta|\le2\eta$, iterate. Correct; the normalisation $\rho=\lim(\hat\sigma^n\theta-\theta)/(2\pi n)$ matches.
- (b) The denominators are $N$ even and $q$ odd, so $p'/N\ne p/q$ and $1/(qN)\le|p'/N-p/q|\le\eta/\pi$. With Prop 2(4) this gives $\ge N\ge\pi/(q\eta)$ components. Correct, and the
  quantifiers are right: only $K_1$ needs to be close to the disc.
- (c) A nonzero trigonometric polynomial of degree $\le d$ has $\le2d$ zeros, so there are $\le2d$ components, against $\ge\pi/(q\eta)>2d$. Correct, including $d=0$ (then $Z=\emptyset$, contradicting Prop 2(1)).
- (d) Correct. Ellipse remark: two distinct conics meet in at most 4 points, $N\ge4$, so $N=4$. Poncelet's porism (circle inside ellipse) applies to a closed 4-gon. Correct.
  I also checked NOTE §5's centred-ellipse formula $\ell_E=2ab\sqrt{h^2-1}/h^2$ by the affine map. Equality $f(t)=f(t')$ with $t\ne t'$ forces $tt'=t+t'$, which cannot hold
  for all $\theta$ unless $a=b$. Correct.

### 2.5 Proposition 3 (exact identities near a disc) — VALID
- $\kappa=2\cos^2\beta$ and $a_2=-2\sin\beta\cos^3\beta$ (at $\pi/4$: $1$ and $-\frac12$). Checked.
- (a) $\Phi'=\tilde u(1+A'(\tilde u)\tilde u')-U-\tilde uA'(\tilde u)\tilde u'=\tilde u-U$. Checked. $\Phi_K$ is $2\pi$-periodic.
- (b) $\zeta=\hat\sigma-2\beta$ solves $\zeta=\theta+A(U(\zeta))$ and $\tilde u=U(\zeta)$. Lagrange's theorem with the circle $|z-\theta|=\tau/4$ inside the strip is correctly invoked.
  Convergence of the series $P(U)$ itself, which is not of Lagrange–Bürmann form, follows from Cauchy estimates: the $n$-th term is $\lesssim(2/\tau)^{n-1}\varepsilon(C\varepsilon)^n/n$.
  The third-order display is correct: $B_1=\frac\kappa2x^2+\frac{a_2}3x^3+\dots$ and $B_2=\frac{\kappa^2}3x^3+\dots$.
- (c) Term-by-term differentiation and the Lagrange–Bürmann form with $F'=h$. Correct.
- Implicitly used later and true: every small analytic $u$ is $r_K-\rho_0$ for a convex $K\in\mathcal K$, since the curve $x(\theta,\rho_0+u)$ is a $C^2$-small perturbation of a circle.

### 2.6 Proposition 4 (reduction for $q=4$) — VALID
- $u_{K'}=u\circ R^{-1}=u\circ R$ because $u$ is $\pi$-periodic. $\ell_K-\ell_{K'}=\Phi_K'-\Phi_{K'}'$ because $u\circ R^2=u$.
- $\Phi_K-\Phi_{K'}=P(v-w)-P(v+w)+c$.
- The constant vanishes: $\Phi_{K'}=\Phi_K\circ R$ makes the left side $R$-odd, and $P(v-w)-P(v+w)$ is $R$-odd. Checked.
- $K\neq K'\iff w\ne0$. Correct. The $(K,-K)$ multiplier $(1+e^{im\pi/3})(1-e^{im\pi})$ is correctly computed (a remark only).

### 2.7 Proposition 5 (formal solution to all orders) — VALID WITH FIXES (F5, F6, both minor)
- (a) The order-$\delta^3$ terms are $2\kappa v_2w_1+\frac{2a_2}3w_1^3+\frac{\kappa^2}3(w_1^3)'$, and $\frac{\kappa^2}{3}(w_1^3)'=2\kappa w_1\cdot\frac\kappa2w_1w_1'$. Checked. $n\ge3$ contributes $O(\delta^5)$. Correct.
- (b) Correct.
- (c) Divisibility by $w^2$ (Leibniz: at most $n-1$ derivatives on $j\ge n+1$ factors) is correct. So is the isolation of the $(1,2)$ term $2\kappa g$, and so is the claim that every other term keeps
  a factor $w^{(i)}$ (the only $j=2$ term is $(1,2)$). Order by order, $2\kappa g_m=-[N]_m$. The values of $g_1$ (from the $(1,3)$ and $(2,3)$ terms) are correct.
  **F5:** (c) never states that $g$ is $R$-odd, which is needed for $v=wg$ to be $R$-even as Prop 4 requires. It follows by homogeneity ($g_m$ has degree $m$ in $w_1$, and $m$ is odd)
  or by uniqueness, since $G(g,w)\circ R=-G(-g\circ R,w)$. Add one line.
- (c$'$) Independent check (`code_hostile/check_v4.py`, `check_v4.txt`): generic $R$-odd $w_1=\sin2\theta+0.3\cos6\theta+0.1\sin10\theta$, not the
  constructor's $\sin2\theta$. With $v=0$, $\delta^2v_2$, and $\delta^2v_2+\delta^4v_4$ (the printed $v_4$), the $R$-odd part of $\ell$ scales as $\delta^3,\delta^5,\delta^7$
  (halving ratios $8.0$, $31.8$, $126.7$). This confirms (a) and the printed $v_4$.
  Rerun of `formal_jets.py` to order 7: see §3.5.
- (d) The formula $P(U)=\int_\theta^{\zeta_U}U-C(U(\zeta_U))+c(U)$ is right: I differentiated it and recovered $\tilde u-U$. The constant cancels, since
  $c(U\circ R)=c(U)$ follows from $P(U\circ R)=P(U)\circ R$ and $F_{U\circ R}=F_U\circ R$. This forces $\int_{\theta_0}^{x_0}w=0$.
  **F6:** "small" should be quantified. With $|w''|\le C|w'(x_0)|$ on the interval, $\int_{\theta_0}^{x_0}w=-\frac12w'(x_0)(x_0-\theta_0)^2(1+O(C|x_0-\theta_0|))$, so one needs
  $|A(v(x_0))|<3/C$. The second statement (four crossings ⇒ $r_K=1$ on $Z$) uses only Prop 2 and is correct.
  Numerically, every candidate body has its 4 crossing points at radius $\sqrt2$ to 10 digits (§3).

### 2.8 Proposition 6 (the linearisation in $v$) — VALID (cosmetic F7)
- (a) Correct.
- (b) $\psi(x)=x\iff A((v-w)(x))=A((v+w)(x))\iff w(x)=0$. $\psi'(x_0)$ is rederived. Hyperbolicity holds iff $w'(x_0)\ne0$, and simple zeros alternate in the sign of $w'$. For
  $R\psi R^{-1}=\psi^{-1}$ I rederived $R\zeta_\pm R^{-1}=\zeta_\mp$ from $\zeta_{u\circ R}=R^{-1}\zeta_uR$. Correct.
- (c) Telescoping and geometric convergence at hyperbolic endpoints are correct, and so is the partition-of-unity construction. The conclusion "range of infinite codimension" is right.
  **F7:** "$f$ supported in $J$" should be "$\tilde f$ supported in $J$".
- Scope: Prop 6 is a statement about $\partial_vQ$ only. It does **not** prove that the fixed-$w$ nonlinear problem has no solution; the file says so ("[heuristic]") and NOTE §5 phrases it correctly.

### 2.9 §6 "Growth", §7–§8 (numerics and heuristics) — evidence correctly tagged; reporting fixes F8
- The orbit-time heuristic $t=\frac1{4\delta}\ln\tan\theta$ is correct for $\dot\theta=2\delta\sin2\theta$. The strip $|\operatorname{Im}t|<\pi/(8\delta)$ corresponds to $\operatorname{Re}\tan\theta>0$, which gives
  $e^{-j\pi^2/(4\delta)}$ for the $j$-th orbit mode. Correct as a heuristic.
- The formal expansion of $\partial_wQ\,k$ in §8 is rederived and correct: $\kappa^2w^2k'+[\frac{4a_2}3w^2+\frac{\kappa^2}2(w^2)']k+O(\delta^4)$.
- **F8 (reporting, not mathematics):**
  - (a) Two stored candidates are not in the table. $\delta=0.30$ has defect $5.6\cdot10^{-7}$, a failed continuation: my solver gets $8\cdot10^{-16}$ there. $\delta=0.35$ has $5.0\cdot10^{-11}$ (truncation-limited).
  - (b) The §7 table's $\delta$ is the $\rho$-coefficient $c_2$; the fixed-$w$ test's $\delta$ is the coefficient of $\sin2\theta$ in $r_K$. They are related by $\delta_r\approx\sqrt2\,\delta_\rho$. So
    "$6.7\cdot10^{-15}$ at $\delta=0.2$, about $10^9$ times below the fixed-$w$ obstruction" and "the second [mode] is about $e^{-\pi^2/(2\delta)}\approx2\cdot10^{-11}$ there" compare different
    families at different amplitudes. The correct same-class comparison (§3.3) is *more* favourable: ratios $10^8$ at $\delta_\rho=0.2$ and $10^{11}$–$10^{11.5}$ at $\delta_\rho=0.3$–$0.4$.
  - (c) "Does not decrease with $K$": in the constructor's logs and in my runs the plateau decreases by 10–20% per step in $K$ or $M$. "Approximately constant" is accurate.
    Whether it is a true positive lower bound cannot be decided numerically (see the compactness remark in §5.3).
  - (d) Fixed-$w$ exponent: in the constructor's family ($w=\delta\sin2\theta$ in $r$, $v$ with cosine and sine modes) the plateau fits $e^{-2.41/\delta}$ against the predicted
    $e^{-\pi^2/(4\delta)}=e^{-2.467/\delta}$. Confirmed. In the class symmetric in both axes, which is the class of all §7 candidates, the fixed-$w$ plateau is $\approx23\,e^{-\pi^2/(2\delta_r)}$:
    the first orbit-Fourier mode is absent and the leading obstruction is the second (§3.3). "The obstruction is $\approx3e^{-\pi^2/(4\delta)}$" therefore depends on the family and should be stated for the
    family used.

## 3. Independent numerical verification

All runs used at most 2 cores at `nice -n 10`. Scripts and outputs are in `code_hostile/`.

### 3.1 Method (`hp_verify.py`; independent of `code_A/` except for reading the stored coefficients)
- Bodies: $\rho_K(\varphi)=\sum_m c_m\cos m\varphi$. Each stored float64 coefficient is converted *exactly* to a 40-digit mpmath number. The partner is $gK$ with
  $g=R_{\pi/2}$ ($s=4$) or $g=-\mathrm{id}$ ($s=2$).
- Chord: $L_\theta$ meets $\partial K$ where $\rho(\varphi)\cos(\varphi-\theta)=1$. There is one root in $(\theta-\frac\pi2,\theta)$ and one in $(\theta,\theta+\frac\pi2)$; each is bracketed by a sign scan that
  must show exactly one sign change, then refined by Brent's method and by Newton's method at 40 digits. Then $\ell_K(\theta)=\tan(\varphi_2-\theta)-\tan(\varphi_1-\theta)$. This is a different
  formula and a different root finder from `code_A`, which works in the $(\theta,r)$ chart.
- Defect: $D=\max|\ell_K(\theta)-\ell_K(\theta+2\pi/s)|$, which is $\max|\ell_K-\ell_{gK}|$ after relabelling $\theta$. It is taken over a 2048-point grid plus 128–256 random $\theta$. In every case the
  random maximum agrees with the grid maximum to 2–3 digits, so the grid does not miss peaks. The Fourier spectrum of $D$ shows whether the residual is truncation-type (high modes) or not.
- Convexity: $k=\rho^2+2\rho'^2-\rho\rho''$ (the curvature numerator) is evaluated on 65536 points. The certified bound is the grid minimum minus $\mathrm{Lip}(k)\,h/2$, with $\mathrm{Lip}(k)$
  bounded by coefficient sums. $B\subset\operatorname{int}K$ is certified the same way, via $\min\rho>1$.
- Size of the difference: $\max|\rho_K-\rho_{gK}|$, and the Hausdorff distance via support functions; the two agree to 4 digits in all cases. Crossing points of $\partial K$ and
  $\partial gK$ are counted by sign changes of $\rho_K-\rho_{gK}$, and their radii are printed.

### 3.2 Stored candidates of `code_A` at 40 digits (`hp_verify_q4.txt`, `hp_verify_q6.txt`)
| file `coeffs_p1_…` | $\delta=c_{q/2}$ | $M$ | defect, §7 table | defect, this audit | $\max\lvert\rho_K-\rho_{gK}\rvert$ | $\min\rho$ (certified) | $\min k$ (certified) | crossings |
|---|---|---|---|---|---|---|---|---|
| `q4_s4_M24_R3_d0.02` | 0.02 | 24 | $1.6\cdot10^{-14}$ | $1.45\cdot10^{-14}$ | 0.040 | $>1.39445$ | $>1.836$ | 4, radius $\sqrt2$ |
| `q4_s4_M24_R3_d0.04` | 0.04 | 24 | $9.3\cdot10^{-15}$ | $8.6\cdot10^{-15}$ | 0.080 | $>1.37532$ | $>1.690$ | 4, radius $\sqrt2$ |
| `q4_s4_M24_R3_d0.08` | 0.08 | 24 | $3.1\cdot10^{-15}$ | $5.8\cdot10^{-16}$ | 0.159 | $>1.33834$ | $>1.420$ | 4, radius $\sqrt2$ |
| `q4_s4_M32_R3_d0.2` | 0.20 | 32 | $6.7\cdot10^{-15}$ | $5.7\cdot10^{-15}$ | 0.400 | $>1.23723$ | $>0.7406$ | 4, radius $\sqrt2$ |
| `q4_s4_M32_R3_d0.25` | 0.25 | 32 | $2.2\cdot10^{-13}$ | $2.16\cdot10^{-13}$ | 0.499 | $>1.20010$ | $>0.5236$ | 4, radius $\sqrt2$ |
| `q4_s4_M32_R3_d0.3` (not in table) | 0.30 | 32 | — | $5.6\cdot10^{-7}$ | 0.588 | $>1.16932$ | $>0.5158$ | 4, radius $\sqrt2$ |
| `q4_s4_M32_R3_d0.35` (not in table) | 0.35 | 32 | — | $5.0\cdot10^{-11}$ | 0.689 | $>1.13630$ | $>0.3046$ | 4, radius $\sqrt2$ |
| `q6_s2_M30_R3_d0.02` | 0.02 | 30 | $4.2\cdot10^{-14}$ | $3.8\cdot10^{-14}$ | 0.040 | $>1.13527$ | $>1.0967$ | 6 |
| `q6_s2_M30_R3_d0.04` | 0.04 | 30 | $3.0\cdot10^{-12}$ | $3.0\cdot10^{-12}$ | 0.080 | $>1.11700$ | $>0.8940$ | 6 |

The intermediate continuation files `q4_s4_M32_R3_d0.08/0.12/0.16` give $1.1\cdot10^{-14}$, $9.2\cdot10^{-16}$ and $2.7\cdot10^{-15}$.

- **Every row of the §7 table is reproduced.** My 40-digit defects equal or slightly undercut the table values; the table's check runs in double precision, which accounts for the
  $10^{-15}$-level differences. Convexity and $B\subset\operatorname{int}K$ hold with certified margins. The two bodies differ by 0.04–0.50 in sup-norm of radial functions and in Hausdorff distance.
- For $q=4$ all four crossing points lie on $|x|=\sqrt2$ to 10 digits, as Prop 5(d) predicts, and $\min\ell=2.0000000000$: the chord through two crossing points has $r=\tilde r=1$.
  For $q=6$ the six crossing radii are close to, but not equal to, $2/\sqrt3$. No analogue of Prop 5(d) is claimed there, and none is expected: a centrally symmetric Poncelet hexagon about $B$ need not be regular.
- Minor (part of F8): bullet 4 of the summary (line 14) says "$\le2\cdot10^{-13}$", but the table says $2.2\cdot10^{-13}$, and I find $2.16\cdot10^{-13}$. Write "$\le2.2\cdot10^{-13}$".
- The $q=6$, $\delta=0.04$ residual sits in low modes ($m=11,3,5,1$), which is not the usual truncation signature. §3.4 shows that it is nevertheless a truncation effect of $M=30$.

### 3.3 Free $w$ versus fixed $w$ in the same symmetric class (`gn_solver.py`, `scan_free.txt`, `scan_fixed.txt`, `scan_fixed_large.txt`)
I wrote an independent Gauss–Newton solver in the class of all §7 $q=4$ candidates: $\rho=\sum_{m\ \mathrm{even}}c_m\cos m\varphi$ (symmetric in both axes), with $c_2=\delta_\rho$ fixed.
- The equations are the Fourier modes $m\equiv2\pmod4$, $m\le3M$, of $\ell_K$; $\ell_K-\ell_K\circ R$ vanishes iff these vanish.
- The Jacobian is analytic, $\partial\varphi/\partial c_m=-\cos(m\varphi)\cos(\varphi-\theta)/F_\varphi$. Steps are weighted minimum-norm least squares with backtracking.
- FREE: all $c_m$ with $m\ne2$ are unknown. FIXEDW: $c_{4k+2}=0$ for $k\ge1$, so $w$ is exactly $\delta_\rho\cos2\varphi$ in $\rho$, and only the $c_{4k}$ are unknown.

| $\delta_\rho$ | FIXEDW $M=32$ | FIXEDW $M=48$ | FIXEDW $M=64$ | $23\,e^{-\pi^2/(2\sqrt2\,\delta_\rho)}$ | FREE $M=64$ (40-digit value where available) |
|---|---|---|---|---|---|
| 0.10 | $2.4\cdot10^{-13}$ | $3.0\cdot10^{-14}$ | $2.1\cdot10^{-14}$ | $1.6\cdot10^{-14}$ | — |
| 0.12 | $1.3\cdot10^{-11}$ | $6.7\cdot10^{-12}$ | $5.8\cdot10^{-12}$ | $5.4\cdot10^{-12}$ | — |
| 0.15 | $2.8\cdot10^{-9}$ | $2.1\cdot10^{-9}$ | $1.7\cdot10^{-9}$ | $1.8\cdot10^{-9}$ | — |
| 0.20 | $7.5\cdot10^{-7}$ | $6.1\cdot10^{-7}$ | $5.6\cdot10^{-7}$ | $6.1\cdot10^{-7}$ | $5.7\cdot10^{-15}$ (stored body, §3.2) |
| 0.25 | $2.3\cdot10^{-5}$ | $2.0\cdot10^{-5}$ | $2.0\cdot10^{-5}$ | $2.0\cdot10^{-5}$ | $3.6\cdot10^{-15}$ |
| 0.30 | | $2.4\cdot10^{-4}$ | $2.4\cdot10^{-4}$ | $2.0\cdot10^{-4}$ | $8.0\cdot10^{-16}$ |
| 0.35 | | $1.5\cdot10^{-3}$ | $1.4\cdot10^{-3}$ (non-convex) | $1.1\cdot10^{-3}$ | $5.8\cdot10^{-15}$ |
| 0.40 | | $5.7\cdot10^{-3}$ (non-convex) | $5.5\cdot10^{-3}$ (non-convex) | $3.7\cdot10^{-3}$ | $3.6\cdot10^{-14}$ |

- **Fixed $w$:** from $\delta_\rho=0.12$ on, the residual is a plateau in $M$ (it decreases by 10–20% per step, as in the constructor's logs). It is fitted within 30% by
  $23\,e^{-\pi^2/(2\delta_r)}$ with $\delta_r=\sqrt2\,\delta_\rho$ (the $r$-amplitude of $w$). In this doubly symmetric class the first orbit mode $e^{-\pi^2/(4\delta_r)}$ is absent, and the leading
  obstruction is the second one, consistent with the §6 heuristic applied to this class. At $\delta_\rho\le0.10$ the plateau is below $10^{-13}$ and cannot be separated from truncation.
- **Free $w$:** the residual decreases geometrically with $M$. At $\delta_\rho=0.4$ it goes from $3.2\cdot10^{-9}$ at $M=32$ (high-mode, truncation-type) to $3.5\cdot10^{-14}$ at $M=64$.
  At equal $\delta_\rho$, the free defect lies $10^{8}$ ($\delta_\rho=0.2$) to $10^{11}$–$10^{11.5}$ ($\delta_\rho=0.3$–$0.4$) times below the fixed-$w$ plateau. That is a larger gap than the constructor's
  "2.5 to 9 orders of magnitude"; the constructor's own free runs (`fixedw_free1.log`) all stop at the 40-iteration cap with top coefficients up to $2.5\cdot10^{-7}$, so they are truncation-limited.
  (The non-convex fixed-$w$ solutions at $\delta_\rho\ge0.35$ only serve as a control; the free bodies at the same $\delta_\rho$ are convex.)
- **Constructor's family** ($w=\delta\sin2\theta$ in $r$, `fixed_w_test.py`): my rerun at $K=12$ reproduces the log digit for digit ($6.523\cdot10^{-11}$, $1.881\cdot10^{-7}$,
  $1.211\cdot10^{-5}$, $1.313\cdot10^{-4}$ at $\delta=0.1,0.15,0.2,0.25$; `rerun_fixed_w_test.txt`). The plateau fits $e^{-2.41/\delta}$ against the predicted $e^{-\pi^2/(4\delta)}=e^{-2.467/\delta}$.
  So the stall at $e^{-\pi^2/(4\delta)}$ is **confirmed for the family in which it is claimed**. The point of F8(d) is only that it is family-dependent.
- Two failed solves are not obstructions. FREE at $M=48$ for $\delta_\rho\ge0.35$ (its = 60, residual $\sim10^{-6}$) succeeds at $M=64$ from a different start. The stored $\delta=0.30$ file
  ($5.6\cdot10^{-7}$) is a failed continuation; the same $\delta$ gives $4.4\cdot10^{-15}$ at $M=48$ and $8.0\cdot10^{-16}$ at $M=64$.

### 3.4 New candidates of this audit, verified at 40 digits (`hp_verify_own_M64.txt`, `hp_verify_own_q6_M60.txt`; coefficients `coeffs_hostile_*.npy`, 616–648 bytes each)
| body | $\delta$ | defect (40 digits) | $\max\lvert\rho_K-\rho_{gK}\rvert$ = Hausdorff | $\min\rho$ (certified) | $\min k$ (certified) | crossings |
|---|---|---|---|---|---|---|
| $(K,R_{\pi/2}K)$, FREE $M=64$ | 0.30 | $8.0\cdot10^{-16}$ | 0.598 | $>1.16559$ | $>0.3391$ | 4, radius $\sqrt2$ |
| $(K,R_{\pi/2}K)$, FREE $M=64$ | 0.35 | $5.8\cdot10^{-15}$ | 0.694 | $>1.13408$ | $>0.1920$ | 4, radius $\sqrt2$ |
| $(K,R_{\pi/2}K)$, FREE $M=64$ | 0.40 | $3.6\cdot10^{-14}$ | 0.782 | $>1.10730$ | $>0.1295$ | 4, radius $\sqrt2$ |
| $(K,-K)$, $M=60$ | 0.08 | $6.8\cdot10^{-15}$ | 0.160 | $>1.08416$ | $>0.5836$ | 6 |
| $(K,-K)$, $M=60$ | 0.12 | $5.1\cdot10^{-15}$ | 0.237 | $>1.05754$ | $>0.3843$ | 6 |

- $q=6$: with all cosine modes free except $c_3=\delta$ (equations: odd modes of $\ell$), the solve at $M=30$, $\delta=0.04$ stalls at $4\cdot10^{-12}$ in low modes after 60 iterations, the same
  level as the constructor's $3.0\cdot10^{-12}$. At $M=60$ it converges in 2 iterations to $4.4\cdot10^{-15}$. Continuation at $M=60$ gives double-precision defects $\le7\cdot10^{-14}$ for
  $\delta=0.06,0.08,0.10,0.12$ (`scan_q6_M60.txt`). So the constructor's $q=6$ claim holds and extends; its $\delta=0.04$ value was truncation-limited.
- The $q=4$ free family loses convexity near $\delta_\rho\approx0.42$–$0.45$: the solver fails at $0.45$ with $k<0$. The $q=6$ family is limited by $\min\rho\to1$, i.e. by $B\subset\operatorname{int}K$.

### 3.5 Formal series reruns
- `formal_jets.py` to order 7 (`rerun_formal_jets_order7.txt`): the remainder mod $W_0$ is 0 at orders $\delta^3,\delta^5,\delta^7$; $v_2=W_0(W_0-3W_1)/6$ and $v_4$ agree with the file; and
  $\sup|v_2|,\sup|v_4|,\sup|v_6|=0.590,\ 0.722,\ 3.71$, as in §6 "Growth". Orders 9 and 11 were not rerun (time).
- `check_v4.py`: independent check of $v_2$, $v_4$ for a generic $R$-odd $w_1$ (see §2.7).

### 3.6 What the numerics show and do not show
- **Shown, beyond reasonable doubt:**
  - Convex pairs $(K,R_{\pi/2}K)$ around $\sqrt2B$ have chord defect $\le4\cdot10^{-14}$ at 40-digit evaluation with differences up to 0.78. Pairs $(K,-K)$ around $\frac2{\sqrt3}B$ have defect $\le7\cdot10^{-15}$ with differences up to 0.24.
  - In each case $B\subset\operatorname{int}K$ and convexity hold with certified margins.
  - The defects shrink geometrically with the truncation order and lie 8–11.5 orders of magnitude below the fixed-$w$ obstruction of the same class.
  - The near-counterexample claim is **confirmed, and stronger than stated**.
- **Not shown:** existence of an exact counterexample. At $M=64$, any obstruction to the free problem is below $4\cdot10^{-14}$ at $\delta_\rho=0.4$. That excludes an obstruction of the
  fixed-$w$ size, but not a smaller one, for instance one of the type $e^{-c/\delta}$ with a larger constant $c$. The numerics cannot distinguish $\inf D=0$ attained from $\inf D=0$ not attained,
  nor from a tiny positive infimum.
- No fixed-$w$ control was run for $q=6$, by the constructor or by me. The analogy is imperfect: there the even modes alone already outnumber the resonant equations.

## 4. Novelty

### 4.1 Searches performed (2026-12-08)
- **OpenAlex, works citing [BL]** (W1976732864, DOI 10.1016/S0012-365X(01)00111-X): 25 works. I read titles for all 25, and abstracts or full text for those touching chords or sections near
  a ball:
  - FRSY arXiv:2610.10229.
  - Haddad–Ryabogin arXiv:2605.00299.
  - Matthews, Canad. Math. Bull. 2026 (hedgehogs, polygons).
  - Morales-Amaya, J. Geom. 2026 (centrally symmetric sections) and arXiv:2407.12310 (translated sections, $n\ge3$).
  - Aguilar-Arteaga–Jerónimo-Castro, Amer. Math. Monthly 2025 (parallel sections tangent to an inner sphere are translates ⟹ ball; in space).
  - Aguilar-Arteaga–Ayala-Figueroa–Jerónimo-Castro–Morales-Amaya, arXiv:2308.02956 / Beitr. Algebra Geom. 2026.
  - Jerónimo-Castro–Jimenez-Lopez–Morales-Amaya, DCG 2023 / arXiv:2108.12753.
  - Ryabogin, DCG 2022 / arXiv:2010.09864.
  - Yaskin–Zhang, arXiv:1509.08174 / Israel J. Math. 2017.
  - Makai–Martini, arXiv:1602.00959.
  - Gorkavyy–Kalinin, Results Math. 2015 (convex polygons in the hyperbolic plane).
- **OpenAlex, works citing ANRY** (W4383878099, DOI 10.1515/9783110775389-011): 2 works, both on other problems (body of flotation; a conjecture of Bezdek).
- **arXiv API** (sorted by date):
  - `all:"Barker-Larman"` gives 2 hits (Haddad arXiv:2609.10257; Morales-Amaya arXiv:2307.07624).
  - `abs:"non-central sections"` gives 3 hits, none planar-pair.
  - `abs:chord AND abs:tangent AND abs:convex AND abs:uniqueness` gives 0 hits.
  - `abs:Poncelet AND abs:chord AND abs:convex` gives 0 hits.
- **Web search:** "Barker-Larman problem plane chords tangent to unit disc counterexample 2026" and "convex body equal chord lengths on lines tangent to a disc rotated copy numerical
  approximate counterexample Poncelet". These found nothing beyond the items above, plus the unrefereed November 2026 three-dimensional preprint already listed in NOTE §3
  (S. Chen, identifier 2611.00442v1).
- **Not reachable:** the full text of [BL] (publisher site timed out), so BL Lemma 2's exact content is taken from NOTE §3. The full text of the 2026 J. Geom. and Beitr. Algebra Geom. papers was
  not read (no abstract in OpenAlex), but their arXiv versions are single-body characterisations.

### 4.2 Verdict per result
| result | novelty | closest prior work |
|---|---|---|
| Prop 1 (tangent-line chart, $\sigma_K$, chord map $T_\ell$ area-preserving) | **KNOWN in substance** | The Poncelet correspondence and the area-preservation argument are the tools of BL Lemmas 1–2 (the latter credited by BL to C. A. Rogers); the explicit formulae are a convenient write-up |
| Thm A(i) (first variation $h+(h\circ\sigma)\sigma'$) | routine | — |
| Thm A(ii)–(iii) (kernel trivial for irrational or odd-denominator $\rho$; even $N$ iff $\sigma^N=\mathrm{id}$ on an arc; multiplier $1+e^{2im\beta}$) | **NEW AS FAR AS WE CAN TELL** as a statement for the planar BL problem | The rational/irrational dichotomy is classical in neighbouring linear problems: Green's isoptic theorem, and Jerónimo-Castro et al. 2023, Thm 1 (irrational $\alpha/\pi$ ⟹ disc, rational ⟹ non-disc examples). Haddad–Ryabogin 2026 ($\mathbb R^4$, arithmetic conditions) is analogous in higher dimension |
| Prop 2(1)–(4) | **KNOWN** for the parity ($N$ even: BL Lemma 2). Equal rotation numbers and $\ge N$ lens components are **implicit in BL's proof as far as we can tell** (unverifiable here) | BL Lemma 2 |
| Prop 2(5) (sign alternation of $w$ along orbits) | NEW AS FAR AS WE CAN TELL; elementary | — |
| Thm C(a) | elementary | — |
| Thm C(b)–(c) (lens count $\ge\pi/(q\eta)$ near odd-$q$ discs; local uniqueness for trigonometric polynomials) | **NEW AS FAR AS WE CAN TELL** | Compare FRSY 2610.10229 and BL Thm 2 (uniqueness from families of radii), which are different hypotheses |
| Thm C(d), ellipse remark | **KNOWN in substance**: immediate from BL Lemma 2 plus Bezout and Poncelet | — |
| Props 3–4 (Lagrange-series identities; reduction to $P(v+w)=P(v-w)$) | **NEW AS FAR AS WE CAN TELL** | Haddad 2609.10257 uses formal expansions for a single body in $\mathbb R^4$ |
| Prop 5 (formal solution to all orders for $(K,R_{\pi/2}K)$; crossing points on $|x|=\sqrt2$) | **NEW AS FAR AS WE CAN TELL** | Haddad 2609.10257 (single body versus ball, $\mathbb R^4$, all orders, convergence left open) is the closest analogue |
| Prop 6 (fixed-$w$ linearisation has range of infinite codimension) | **NEW AS FAR AS WE CAN TELL** | — |
| Numerical near-counterexamples: planar pairs $(K,R_{\pi/2}K)$ near $\sqrt2B$ and $(K,-K)$ near $\frac2{\sqrt3}B$ with defect $\le10^{-13}$ and differences 0.04–0.5 (0.78 and 0.24 in §3.4) | **NEW AS FAR AS WE CAN TELL** | Haddad 2609.10257: $\mathbb R^4$, single body versus ball, sections oscillating by $<3\cdot10^{-7}$ with out/inradius gap $0.176$. The 3D preprint: an exact single-body counterexample in $\mathbb R^3$; neither is planar or about pairs |

Two side remarks on novelty:
- The $(K,-K)$ candidates are also near-counterexamples to the *planar* converse of the statement in arXiv:2308.02956: "equal parallel chords tangent to $L$ force central symmetry".
  That paper proves its theorem for $n\ge3$ only, and notes that in the plane every centrally symmetric pair has the property. I found no statement of the planar converse in the literature, so this is a
  remark, not a claim of priority.
- No planar numerical study of the BL problem was found.

## 5. Overall verdict and recommendation

### 5.1 Verdict
**No fatal error found.** Every proved statement of `constructor_A.md` (version f8c0757) is VALID or VALID WITH FIXES, and all fixes are minor and fully specified below. The
numerical near-counterexample is **confirmed** at 40 digits and **extends** further than claimed. The planar Barker–Larman problem remains **open**: L*/L*$_0$ are correctly
labelled [to prove], and nothing in the file claims more.

### 5.2 Fixes (all minor; none affects a conclusion)
- **F1** (Prop 1(c)): "$C^k$ curve" should read "regular $C^k$ curve". State that the gauge is then $C^k$ off $0$.
- **F2** (Thm A(ii)): cite unique ergodicity and the structure of invariant measures for rational rotation number by content. The number "Katok–Hasselblatt Thm 11.2.9" is unverified.
- **F3** (Thm A(i)): add one sentence saying that joint $C^1$ regularity of $r_t$ suffices, via Prop 1(c) and the implicit function theorem.
- **F4** (Prop 2 / NOTE A3): attribution should read "reproves and slightly extends BL Lemma 2", not "is BL Lemma 2". Whether the lens count is in BL could not be checked.
- **F5** (Prop 5(c)): add "$g$ is $R$-odd", which follows by homogeneity or uniqueness, so that $v=wg$ is $R$-even.
- **F6** (Prop 5(d)): quantify "small" as $|A(v(x_0))|<3/C$, or $|x_0-\theta_0|<c/C$.
- **F7** (Prop 6(c)): "$f$ supported in $J$" should be "$\tilde f$ supported in $J$".
- **F8** (§7–§9 reporting):
  - (a) Mention the stored $\delta=0.30$ (failed, $5.6\cdot10^{-7}$) and $\delta=0.35$ ($5.0\cdot10^{-11}$) files, or delete them.
  - (b) Use one normalisation of $\delta$, since $\delta_r\approx\sqrt2\,\delta_\rho$.
  - (c) Change "does not decrease with $K$" to "decreases by only 10–20% per step".
  - (d) State the fixed-$w$ law per family. It is $e^{-\pi^2/(4\delta_r)}$ in the test family, and $\approx23e^{-\pi^2/(2\delta_r)}$ in the doubly symmetric class of the §7 candidates.
    With it, change "2.5 to 9 orders of magnitude" to the same-class figures, $10^8$–$10^{11.5}$.
  - (e) Line 14: change "$\le2\cdot10^{-13}$" to "$\le2.2\cdot10^{-13}$".
  - (f) §8: the line "machine-precision solutions for $\delta$ up to 0.2–0.25" undersells the evidence: up to $\delta_\rho=0.4$ for $q=4$ and $0.12$ for $q=6$ (§3.4).

Not rechecked by me (time): the "truncation law $\delta^{M+1}$", the Poncelet-structure numbers ($\max|\sigma^4-\mathrm{id}|$), and the formal-jet algebra at orders 9 and 11.
My data are consistent with the first (geometric decrease in $M$), but I did not test it as stated.

### 5.3 Compactness remark (a reformulation the constructor should add)
For $c,c'>0$ and $C<\infty$, let $\mathcal K_{c,c',C}$ be the set of centrally symmetric convex $K$ with $(1+c)B\subset K\subset CB$ and $\|\rho_K-\rho_{R_{\pi/2}K}\|_\infty\ge c'$. Put
$D(K)=\|\ell_K-\ell_{R_{\pi/2}K}\|_\infty$.
- $\mathcal K_{c,c',C}$ is compact in the Hausdorff metric by Blaschke selection.
- The two-sided bounds survive limits, and so does $\|\rho_K-\rho_{R_{\pi/2}K}\|_\infty\ge c'$, because radial functions converge uniformly for bodies containing a fixed ball.
- $D$ is continuous on the set: every $L_\theta$ passes through $u(\theta)$, whose distance to $\partial K$ is at least $c$, so the chord endpoints depend continuously on $K$, uniformly in $\theta$.
- Hence: **a counterexample of the form $(K,R_{\pi/2}K)$ exists iff $\min_{\mathcal K_{c,c',C}}D=0$ for some $c,c',C$.**

Consequences:
1. L* (analytic, small $\delta$) is sufficient but not necessary. Any sequence of bodies with $D\to0$ and uniform margins suffices, for example a convergent scheme at one fixed moderate $\delta$.
2. The §3 bodies give $\min D\le8\cdot10^{-16}$ on $\mathcal K_{0.16,\,0.59,\,2}$ (my $\delta_\rho=0.3$ body), at 40-digit evaluation on grid and random points.
   - Turning this into a rigorous enclosure needs an interval-arithmetic sup-bound in $\theta$; the coefficients are exact binary rationals.
   - That would prove a rigorous **negative stability** statement independent of L*: no estimate $\|\rho_K-\rho_L\|_\infty\le F(\|\ell_K-\ell_L\|_\infty)$ with $F(10^{-13})<0.5$ holds on convex bodies containing $1.1B$.
   - Any proof of uniqueness would therefore have to be extremely non-quantitative.
3. The same holds for $(K,-K)$ near $\frac2{\sqrt3}B$.

### 5.4 Recommendation
- Record constructor A as **audited (hostile pass): no fatal error**. Prop 1, Thm A, Prop 2, Thm C, Props 3, 4 and 6 are VALID; Prop 5 is VALID WITH FIXES (F5, F6). Apply F1–F8 in a revision; none needs new mathematics.
- Upgrade NOTE ledger entries A1–A7 from "proved, unaudited" to "proved, hostile audit passed (first pass)", pending the second audit required by ROLES.md.
- Upgrade A8 (numerics) to "confirmed independently at 40 digits; extended to $\delta_\rho=0.4$ (difference 0.78) and to $q=6$, $\delta=0.12$".
- Keep A9 (L*, L*$_0$) as [to prove]. The problem is **not** solved by this file.
- Suggested next steps, in order of cost:
  1. A validated-numerics version of §3, which gives the rigorous negative-stability statement of §5.3.
  2. A square formulation, with $w$ gauged by a minimum-norm or orthogonality condition, and an interval Newton–Kantorovich proof at one moderate $\delta_\rho\in[0.2,0.3]$. There the fixed-$w$ obstruction is $10^{-7}$–$10^{-4}$, far above the free residual. The conditioning of the Jacobian there was not measured in this audit and is the main risk. By §5.3 this would settle the problem with a **yes** without L*.
  3. L*$_0$ by a Melnikov computation, as in the constructor's route 1.
