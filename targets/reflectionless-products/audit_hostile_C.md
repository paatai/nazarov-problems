# Hostile audit C — reflectionless-products (P111-Q2 / N060), constructor C

Curated by Paata Ivanisvili.

Role: hostile auditor (ROLES.md), third pass. Audited version: `constructor_C.md` version 2 (2026-12-09, 624 lines), with
`code_C/` (`spheres`, `mellin`, `poisson`, `poisson_tail`, `selfsim` and their `.out` files). Reference texts: the final paper
`paper/reflectionless-products/main.tex` version 2 (field and (H1) l. 103–108, Theorem `thm:K` l. 245, Theorem `thm:L` l. 251,
Lemma `lem:local` l. 323, Remark `rem:L` l. 1037, Problem `prob:nonproduct` l. 1112, Problem `prob:growth` l. 1116,
Conjecture `conj:growth` l. 1122); the JNRT memoir (§3.5, definition of reflectionless; list of examples before §6);
`NOTE.md` (forbidden routes F1–F6); `AUDIT.md`. Scratch code: `code_hostile_C/`. Every script has a saved `.out`, and all
of them are independent of the constructor's code: no hypergeometric closed forms, and cancellation-free integrands.

Status: COMPLETE (2026-12-09). Overall: **no fatal issue and no serious issue.** Six minor items (m1–m6). Of these, m1 and m3
are statement fixes, m2 and m5 are presentation fixes, m4 is an optional strengthening, and m6 is attribution. Every claim
tagged [proved] holds as stated, or after the specified minor fix. The [conditional] and [numerical] labels are correct.

---------------------------------------------------------------------------------------------------------------

## 0. Verdicts

| item | claims | verdict |
|---|---|---|
| 1 | Lemmas 1.1–1.3: PV sphere field, $\varphi(1)$, signs, $\varphi'(0)=-\beta\omega/d$, $D(\rho)>0$ | **VALID** |
| 2 | Lemmas 2.1, 2.2, Proposition 2.3 (pointwise criterion $\Leftrightarrow$ JNRT definition) | **VALID** |
| 3 | Theorem C1, Corollary C2 (unique $\kappa^*\in(\kappa_H,1+\beta)$; not a rigid image of a product) | **VALID** (m4: optional strengthening) |
| 4 | Lemmas 4.1–4.4, Theorem C3 ($\kappa^*$ continuous, $>1$, $\to1$, $\to1+\beta$) | **VALID WITH FIXES** (m1) |
| 5 | Lemmas 5.1–5.3, Theorem C5 ($D>0$ on $(\beta,1+\frac\beta2]$) | **VALID** (m2: notation) |
| 6 | Theorem C6 (self-similar half-line measures: $\kappa\ge1+\frac\beta2$, equality only for $c\,t_+^{\beta/2}dt$) | **VALID WITH FIXES** (m3: wording of the summary) |
| 7 | Remark 6.2 and 7.3 [conditional]; all [numerical] items | **VALID**: the labels are correct (m5: two code outputs need annotation) |
| 8 | Novelty | **provisionally novel**: no prior concentric-sphere or other non-product example found (m6: attribution) |

---------------------------------------------------------------------------------------------------------------

## 1. Findings by severity

### Fatal

None.

### Serious

None.

### Minor

**m1 (Lemma 4.1(b): the stated bound is weaker than what Lemma 4.3 and Theorem C3(iii) use).** Lemma 4.1(b) states
$|\varphi|+|\varphi'|+|\varphi''|\le Cu^{-s}$ on $[2,\infty)$. Lemma 4.3 needs $h,h',h''$, with $h(t)=e^{t(\kappa-\beta)}\varphi(e^{-t})$, to decay
exponentially as $t\to-\infty$. There $u=e^{-t}\to\infty$, and $h''$ contains $e^{t(\kappa-\beta)}u^2\varphi''(u)$. With only $|\varphi''|\le Cu^{-s}$ this
is $O(e^{|t|(3-d-\kappa)})$, which does not decay when $\kappa\le3-d$. That includes $d=2$, $\kappa=1$, the case used in Theorem C3(ii).
Similarly $h'$ needs $u|\varphi'|$ when $\kappa\le2-d$. The proof of Lemma 4.1(b) actually gives the stronger bound: $|D^mK(z)|\le C_m|z|^{-s-m}$
and $|ue_1-y|\ge u/2$ give $|\varphi^{(m)}(u)|\le C u^{-s-m}$. **Fix:** state (b) as "$|\varphi^{(m)}(u)|\le Cu^{-s-m}$ for $m=0,1,2$ and $u\ge2$".
Then $|h^{(m)}(t)|\le Ce^{-|t|(\kappa+d-1)}$ as $t\to-\infty$, which matches the constant $c=\min(1+\beta-\kappa,\kappa+d-1)$ claimed in
Lemma 4.3. The side $t\to+\infty$ is fine as stated.

**m2 (notation clash).** Lemma 5.1 defines $c_\beta=2\cos\frac{\pi\beta}2\Gamma(1-\beta)$, while the paper's Theorem `thm:J` (l. 232) uses
$c_\beta=\sin(\pi\beta/2)/\pi$. Rename the constant if this material is merged into the paper (e.g. $h_\beta$).

**m3 (summary of Theorem C6, l. 42–44, overstates the class).** "This covers atoms, Cantor-type and absolutely continuous
cells" should carry the (H1) qualifier that the theorem itself carries for $\kappa\ge\beta$. By Remark 6.1(e), (H1) holds iff
one cell has finite off-diagonal $\beta$-energy. **Fix:** "This covers cells with finitely many atoms, cells with bounded
density, and cells of finite $\beta$-energy (e.g. Ahlfors-regular Cantor cells of dimension $>\beta$)." Not covered when
$\kappa\ge\beta$, because (H1) fails:
- Cantor cells of dimension $\le\beta$;
- densities with singularities $\asymp|t-t_0|^{-\gamma}$, $\gamma\in[1-\frac\beta2,1)$.

**m4 (optional strengthening: Remark 7.4 can be closed).** For $\kappa\in(\kappa_D,\kappa_H]$ the measure $\mu_{\lambda,\kappa}$ is **not**
reflectionless. The domination of Proposition 2.3 is needed only for the direction "$\Psi_\lambda(\kappa)=0\Rightarrow$ reflectionless",
that is, for test functions whose support contains the accumulation point $0$. To detect $\Psi_\lambda(\kappa)\ne0$, one test
function supported on one sphere suffices.

Proof sketch. Take $f(x)=x_1a(|x|)$ with $a\in\operatorname{Lip}_c((\lambda^{-1/2},\lambda^{1/2}))$ and $a(1)\ne0$; then $f\in\operatorname{Lip}_0$, and $\int f\,d\mu=0$ by
oddness. Apply (0.1), i.e. Lemma `lem:local`(a), which allows any bounded open $U$, with the annulus $U=\{\lambda^{-3/4}<|x|<\lambda^{3/4}\}$.
Then $\mu|_U=\sigma_1$, and the three parts contribute as follows.
- *Near part:* it is the single-sphere computation of Proposition 2.3 and gives $-\int fF_1\,d\sigma$.
- *Inner part:* it is absolutely convergent, since $\mu(B(0,\lambda^{-3/4}))<\infty$ for $\kappa>1-d$ and $|x-y|\ge\lambda^{-1/2}-\lambda^{-3/4}$. Fubini
  gives $-\int f\sum_{j<0}w_jF_{r_j}\,d\sigma$.
- *Outer part:* it is the far part of Proposition 2.3 verbatim.

Hence $e_1\cdot\langle R(f\mu),1\rangle_\mu=-a(1)\Psi_\lambda(\kappa)\,\omega/d\neq0$, because $\Psi_\lambda>0$ on $(-(d-1),\kappa_H]$ (Theorem C1(iii)). Together with
Theorem C1(iv) this gives: *for $\kappa_D<\kappa<1+\beta$ (exactly the range where $\mu_{\lambda,\kappa}$ is diffuse with restricted growth),
$\mu_{\lambda,\kappa}$ is reflectionless iff $\kappa=\kappa^*(\lambda)$.* The same localization is used in the paper's proof of Theorem
`thm:I`(iii) (l. 866). Remark 7.4's warning, citing `prop:G` and `rem:L`(a), concerns only the converse direction.

**m5 (code outputs; none is used in a proof).**
- (a) In `mellin.out` check (1), the constructor's Mellin quadrature for $(d,s)=(3,2.9)$ differs from (4.1) by a $\kappa$-independent
  $-2.72\cdot10^{-3}$; for instance it gives $M(1)\approx-0.00272$ instead of $0$. For $(2,1.2)$ near $\kappa=1+\beta$ the difference is $0.1$
  at $\kappa=1.133$. This is a quadrature artifact at the singularity $|u-1|^{-\beta}$: my own direct quadrature shows the same real,
  $\kappa$-independent offset, smaller ($-3.79\cdot10^{-4}$ for $(3,2.9)$), and differences in $\kappa$ agree with (4.1) to $10^{-10}$ (§2, item 4).
  So the sentence in §8 "$M$ (4.1) agrees with the Mellin quadrature" needs a precision qualifier. The closed form is right.
- (b) In `mellin.out` check (3), the "Poisson" column holds truncated partial sums without a tail, off by up to 55%
  ($29.06$ vs $13.41$ for $(3,2.9)$, $\lambda=1.5$). `poisson.out` (A) also shows truncation gaps for $\beta\ge0.8$ ($4.48016701$ vs
  $4.48011188$; $29.0634$ vs $28.9614$). For spheres with $\beta\ge0.8$, the 12-digit agreement claimed in §8 rests on `poisson_tail.out`,
  and there only at $\lambda=2$. **Fix:** label (3) as truncated, or drop it, and qualify the sentence in §8.
  My independent direct values of $\Psi_\lambda(1)$ agree with the constructor's "direct" column: $1.844197848$, $3.041433094$,
  $5.278166383$, $6.932106307$, $29.06335975$.

**m6 (attribution; optional).**
- The identity behind Lemma 1.3 is Kelvin inversion: $|\rho e_1-y|=\rho\,|\rho^{-1}e_1-y|$ for $|y|=1$. This is classical in Riesz potential
  theory (the Kelvin transformation of Riesz potentials, e.g. in Landkof's monograph). The positivity of the numerator
  $(1+r)(1-y_1)$, and its use, appear to be new.
- The product form of $H$ is the paper's own Beta difference (proof of `prop:G`, l. 686) rewritten by reflection. Its zeros at
  $z=\frac\beta2$ and $z=1+\frac\beta2$ are the classical $\sigma$-harmonicity of $x_+^{\sigma-1}$ and $x_+^\sigma$, $\sigma=\frac\beta2$, which the paper already
  credits (l. 274).

One sentence each would suffice. Neither affects the novelty claims of §10.

---------------------------------------------------------------------------------------------------------------

## 2. Item-by-item checks

### Item 1 — Lemmas 1.1–1.3: VALID

- **PV.** On $|x|=|y|=\rho$: $(x-y)\cdot\hat x=|x-y|^2/(2\rho)$. So the truncations are non-negative multiples of $\hat x$ and non-decreasing as
  $\varepsilon\downarrow0$, and the PV exists by monotone convergence.
- **Closed form.** With $t=1-2v$: $2\varphi(1)=\omega'2^{-\beta}B(\frac{1-\beta}2,\frac{d-1}2)$, finite since $d-s=1-\beta>0$. Re-derived.
- **Signs.** $\Delta|z|^{1-s}=(1-s)(d-1-s)|z|^{-1-s}=(s-1)(s+1-d)|z|^{-1-s}>0$. So $r^{d-1}g'(r)$ is increasing, and it vanishes at $0$. Hence
  $g'>0$ and $\varphi=-g'/(s-1)<0$ on $(0,1)$.
  - *Independent check of $\varphi>0$ outside* (the constructor uses Lemma 1.3): on $(1,\infty)$, $r^{d-1}g'$ is again increasing, and it
    tends to $0^-$ (as $g'\sim(1-s)\omega r^{-s}$ and $d-1-s<0$). So $g'<0$ there.
- **Linear term.** $\int DK(-y)\,d\sigma=\int(I-(s+1)yy^{\mathsf T})d\sigma=-\frac{\beta\omega}dI$.
- **Inversion.** $|\rho e_1-y|^2=\rho^2|re_1-y|^2$, and the summed numerator is $(1+r)(1-y_1)\ge0$, vanishing only at $y=e_1$. So $D>0$.
  Also $D(1+)=2\varphi(1)$ and $D(\infty)=\omega$, by dominated convergence with $|re_1-y|^2\ge r|e_1-y|^2$.
- **Lemma 4.1(c)** (used later) re-derived: $\varphi(u)+\varphi(1/u)=2\varphi(1)+O(|u-1|^{1-\beta})$.
- **Numerics** (`sphere_direct.out`). These use direct angular quadrature in cancellation-free variables ($S=\sin\frac\theta2$, resp.
  $v=1-t$) and a power substitution at the singular endpoint. For seven pairs $(d,s)$, among them $s=2.9$, $d=4$ and $d=5$:
  - $\varphi(1)$ equals the closed form to 15 digits;
  - the signs hold on grids;
  - $\varphi(h)/h=-\beta\omega/d$ to 10 digits;
  - $D(\rho)/\omega>0$ on $\rho\in[1.0001,1000]$, with the right limits;
  - $[\varphi(u)+\varphi(1/u)-2\varphi(1)]/\delta^{1-\beta}$ converges, consistent with Lemma 4.1(c).

### Item 2 — Lemmas 2.1, 2.2, Proposition 2.3: VALID

- **Definition.** The paper's §1.2 is JNRT §3.5. A measure is *reflectionless* if it is diffuse, has restricted growth
  $\int_{|x|\ge1}|x|^{-s-1}d\mu<\infty$, and satisfies $\langle R(f\mu),1\rangle_\mu=0$ for all $f\in\operatorname{Lip}_0$ with $\int f\,d\mu=0$. The pairing is the antisymmetrized
  double integral, extended by $\psi\equiv1$ near $\operatorname{supp}f$. Constructor §0 matches this, and (0.1) is the paper's Lemma `lem:local`(a)
  verbatim. Principal values enter only through the self-term of a sphere, where the truncations converge monotonically.
- **Lemma 2.1.**
  - Local finiteness iff $\kappa>1-d$.
  - Restricted growth iff $\kappa<1+\beta$: the sum is $\sum_j\lambda^{j(\kappa+d-2-s)}$.
  - Diffuse iff $\kappa>\kappa_D$: the self-term is $r_j^{2d-1-s}E_0$, and the cross terms are comparable.
  - No translation invariance: the radii of $S_0+v$ fill an interval.
- **Lemma 2.2.** The two tails are dominated by $\lambda^{j(\kappa-\beta-1)}$ and $\lambda^{j(\kappa+d-1)}$. The series converges absolutely for $\kappa\in(-(d-1),1+\beta)$,
  which contains $(\kappa_H,1+\beta)$.
- **Proposition 2.3.**
  - *Far part:* the mean-zero subtraction together with $\int K(-x)\,d\sigma_r(x)=0$; no renormalization of $F$ is needed.
  - *Near part:* the domination $G=C(\lambda^{i(\kappa-\beta)}+1+|i|)$ on $S_i$, uniform in $\varepsilon$, is $\mu$-integrable near $0$ iff
    $2\kappa+d-1-\beta>0$, i.e. $\kappa>\kappa_H$.
  - *Converse:* the locally finite vector measure $(F-c)\mu$ annihilates $\operatorname{Lip}_0$, hence $C_c$, so $F=c$ $\mu$-a.e. On $S_0$ this forces
    $\Psi(1)=0$.

  The criterion is equivalent to the paper's definition for these measures: all mean-zero $f\in\operatorname{Lip}_0$, vector-valued pairing.
- **F-routes.** F1 is respected: the full pairing is controlled, not just the pointwise field. F5 is respected: no K2–K4.

### Item 3 — Theorem C1 and Corollary C2: VALID

- **(i) Monotonicity and limit.** $a_j=\lambda^{j(\kappa-\beta)}\varphi(\lambda^{-j})$ and $b_j=\lambda^{-j(\kappa-\beta)}\varphi(\lambda^j)$ are strictly decreasing in $\kappa$, since
  $\varphi(\lambda^{-j})<0<\varphi(\lambda^j)$, with Weierstrass bounds. The limit $-\infty$ at $1+\beta$ follows from $|\varphi(u)|\ge c_1u$ on $(0,\lambda^{-1}]$.
- **(ii) Sign at $\kappa_H$.** At $\kappa_H$ we have $\kappa-\beta=-s/2$, and $a_j+b_j=\lambda^{-js/2}D(\lambda^j)>0$.
- **(iii)–(v).** These follow; $\kappa^*\in(\kappa_H,1+\beta)$, where Proposition 2.3 applies.
- **Problem `prob:nonproduct`** (l. 1112: "…is the image of a product measure $m_{d-1}\otimes\nu$ under a rigid motion. Is this always the
  case?") is answered as posed: $\mu_{\lambda,\kappa^*}$ is invariant under no translation.
- **No conflict with the non-existence results:**
  - JN (arXiv:1309.6661) Prop. 1.3 and JN II Prop. 3.3 (nice measures): $\mu(B(x,r))\asymp r^{d-1}\gg r^s$ at points of a sphere, so the measure is
    not nice, and $R^s$ is not $L^2(\mu)$-bounded.
  - JN II §10 (finite energy implies zero): the global energy is infinite, $\sum_{j\to+\infty}\lambda^{j(2\kappa+2d-1-s)}=\infty$.
- **Numerics** (`sphere_direct.out`, independent direct summation). The number of terms $J$ is chosen so that $\lambda^J\approx10^6$, with exact
  asymptotic tails. For six cases $(d,s,\lambda)$, including $\lambda=1.1$, $\lambda=10$ and $s=2.9$:
  - $\kappa^*$ agrees with the constructor's table to $\le8\cdot10^{-15}$;
  - $\Psi_\lambda(\kappa_H)>0$ and $\Psi_\lambda(1)>0$;
  - $\Psi_\lambda$ is decreasing on an 11-point grid.

### Item 4 — Lemmas 4.1–4.4 and Theorem C3: VALID WITH FIXES (m1)

- **Lemma 4.2.**
  - *Hypotheses of the composition formula:* $\alpha_1=2-\beta>0$, $\alpha_2=d-1+\kappa>0$, and $\alpha_1+\alpha_2<d\iff\kappa<\beta-1$. The interval
    $(1-d,\beta-1)$ is non-empty since $\beta>2-d$.
  - *Exchange of $\nabla$ and the integral:* legitimate, since $|K(x-y)||y|^{\kappa-1}$ is locally uniformly integrable.
  - *Closed form:* the Gamma bookkeeping, including the powers of $2$ and $(\kappa+1-\beta)\Gamma(\frac{\beta-1-\kappa}2)=-2\Gamma(\frac{\beta+1-\kappa}2)$, re-derived.
  - *Analytic continuation and real-line signs:* checked, including $M'<0$ and $M(1)=0$ from $1/\Gamma(0)$.
  - *Independent check* (`mellin_direct.out`). The Mellin integral of my own direct-quadrature $\varphi$ was compared with (4.1) at
    $\kappa\in\{0.3+1.5i,\,1-2i,\,1.2+0.7i,\,1\}$.
    - For $(d,s)=(2,1.5)$ and $(3,2.5)$ they agree to $\le1.2\cdot10^{-12}$, or $8\cdot10^{-8}$ at $\kappa=1.2+0.7i$, where the integrand has a
      $u^{-0.7}$ singularity at $0$.
    - For $(2,1.8)$ and $(3,2.9)$ the quadrature has a real, $\kappa$-independent offset, $-1.0\cdot10^{-6}$ resp. $-3.79\cdot10^{-4}$, and the
      differences $M(\kappa_1)-M(\kappa_2)$ agree with (4.1) to $10^{-10}$. A $\kappa$-independent offset is the quadrature error at the $|u-1|^{-\beta}$
      singularity, where the weight $u^{\beta-\kappa-1}$ is $\approx1$.
    - $M(1)=0$ holds independently. By the polar-coordinate identity in the proof of Lemma 4.2, the shell-ordered field of Lebesgue
      measure is $|x|^{1-\beta}M(1)\hat x$, and it vanishes. Indeed, it is the limit as $R\to\infty$ of $\int_{B(0,R)}K(x-y)\,dy$, which is
      $\int_{B(0,R)\triangle B(x,R)}$ by oddness, hence $O(|x|R^{d-1-s})$.
    - So (4.1) is confirmed.
- **Lemma 4.3.**
  - $h\in L^1$, and $\hat h(\xi)=M(\kappa-i\xi)$.
  - Dini's test at $0$: the $j\ne0$ terms contribute $O(t^2)$, and the $j=0$ term $O(|t|^{1-\beta})$ by Lemma 4.1(c).
  - The decay at $-\infty$ needs m1.
- **Lemma 4.4.** The argument re-derived as $\frac\pi2-\int_B^1\theta'+\int_A^{A+1-B}\theta'$, with $\theta'(x)=\sum_k\eta/((x+k)^2+\eta^2)$ decreasing and
  $A=\frac d2\ge1>B=\frac\beta2$. Both inequalities hold.
  - Phase grid: $\arg M(1-i\xi)$ from (4.1) on 5733 points ($d=2,\dots,10$; $\beta\in\{0.01,0.1,0.3,0.5,0.7,0.9,0.99\}$; 91 values of
    $\xi\in[10^{-4},10^5]$). It lies in $[0.0644,\,1.570791]\subset(0,\frac\pi2)$, with no violation.
- **Theorem C3.**
  - (i) Joint continuity plus strict monotonicity.
  - (ii) Lemma 4.3 at $\kappa=1$ with $M(1)=0$, and positive terms.
  - (iii) The Riemann-sum bound $|\varepsilon\Psi_{e^\varepsilon}(\kappa)-M(\kappa)|\le C\varepsilon^{1-\beta}$ re-derived (it uses $\int_\varepsilon|h'|\le C\varepsilon^{-\beta}$), then $M(1+\delta)\le-c\delta$.
  - (iv) $\Psi_\lambda(\kappa)\to\varphi(1)>0$ for fixed $\kappa<1+\beta$.
  - (v) The image is an interval with infimum $1$ and supremum $1+\beta$, neither attained, so the growth exponents fill $(d,d+\beta)$.

### Item 5 — Lemmas 5.1–5.3 and Theorem C5: VALID (m2)

- **Lemma 5.1.**
  - The product form recomputed with the reflection formulas, and checked numerically to $3\cdot10^{-21}$ against the Beta form.
  - Simple pole at $\beta$, with residue $C'_\beta>0$.
  - $H>0$ on $(\beta,1+\frac\beta2)$ and $H(1+\frac\beta2)=0$.
  - Stirling gives $|H|\lesssim|{\rm Im}\,z|^{\beta-1}$.
- **Lemma 5.2.** $\hat G(\xi)=(\lambda^{z-\beta}-1)H(z)$. In the periodization, the singular terms come from $j=0$ and $j=1$ and combine to $a(t)k(1-e^t)$.
  Since $k(1-e^t)+k(1-e^{-t})=O(t^{1-\beta})$, the symmetric difference is $O(|t|^{1-\beta})$ and Dini applies. The convention $k(0)=0$ gives the
  right value $P(0)$.
- **Lemma 5.3.**
  - *Right edge:* $\arg=\frac\pi2-\arctan\frac{2\xi}\beta+\arctan\frac\xi{1-\beta/2}\in(0,\frac\pi2)$.
  - *Left edge:* $\Phi=\int mw$ with $N\le0$. Both orderings of $\beta$ and $1-\frac\beta2$ were checked, and $N$ returns to $0$ at every integer.
  - *Interior:* minimum principle on truncated rectangles, with the boundary pole at $\beta$ handled by the arc estimate, then the strong
    minimum principle.
- **Theorem C5.** Every term of Lemma 5.2 is $\ge0$, so $D>0$, including at $\kappa=1+\frac\beta2$. This needs the criterion "for $\frac\beta2<\kappa<1+\beta$,
  $\nu_{\lambda,\kappa}$ is $k$-reflectionless iff $D(\kappa)=0$". The criterion is correct: the induction of Theorem L(ii) gives one direction;
  `lem:geometric`(a) (which gives (H1)) and `lem:pointwise` give the other. For $\kappa\le\beta$, Theorem L(iii) applies.

  This settles the question left open in Remark `rem:L`(b) ("we do not know whether $\nu_{\lambda,\kappa}$ can be $k$-reflectionless for some
  $\kappa\in(\beta,1+\frac\beta2]$"): no.
- **Numerics** (`halfline_direct.out`, independent cancellation-free direct series for $D$, $\beta\in\{0.3,0.5,0.8,0.95\}$):
  - $\operatorname{Re}H>0$ at all points of a $61\times111$ strip grid, $\xi\in[10^{-6},10^5]$.
  - $\min D>0$ on 80-point grids of $(\beta,1+\frac\beta2]$ for $\lambda\in\{1.01,1.1,2,10,10^3,10^6\}$.
  - Direct series vs Lemma 5.2: $10^{-10}$ for $\lambda\le2$, and $\sim10^{-7}$ at $\lambda=10$, $\beta=0.95$, where the $n$-tail decays only like
    $n^{\beta-2}$.
  - The zero of $D$ for $\beta=0.5$, $\lambda=2$ is at $1.27094647737$ (residual $5\cdot10^{-11}$), matching Remark `rem:L`(b).
  - For $\lambda=1.01$ the zero lies within $10^{-4}$ of $1+\frac\beta2$, consistent with Remark 5.4(a).

### Item 6 — Theorem C6: VALID WITH FIXES (m3)

- **Class.** $0<\kappa<1+\beta$ is forced: $\kappa\le0$ contradicts local finiteness, and $\kappa\ge1+\beta$ contradicts restricted growth.
  $\nu(\{0\})=0$ by self-similarity.
- **Case $\kappa<\beta$.** Theorem `thm:K` (l. 245, no (H1)) applies, since $\int_{[1,\infty)}\tau^{-\beta}d\nu=\sum_m\lambda^{m(\kappa-\beta)}\int_{[1,\lambda)}\tau^{-\beta}d\nu<\infty$.
- **Scaling.** With the paper's renormalized field (l. 103), $W(\lambda t)=\lambda^{\kappa-\beta}(W(t)+b)$ with $b=\int_{(1/\lambda,1]}r^{-\beta}d\nu>0$. Then
  $\lambda^{-1}Z$ is $\nu$-full, so $E=0$ $\nu$-a.e. For $\kappa=\beta$ this gives $c=c+b$, a contradiction.
- **Role of (H1).** It is used twice: in `lem:pointwise` (reflectionless implies $W=c$ $\nu$-a.e.), and in the energy bound
  $\iint|x-y|_{\mathbb T}^{-\beta}d\rho\,d\rho<\infty$ (from (H1) on $(0,\lambda^2)$). The energy bound makes $L_{\rm per}(x-y)$ $\rho\times\rho$-integrable and justifies Fubini.
  F6 is respected: on the diagonal the value $L_{\rm per}(0)=D(\kappa)$ is the one given by $k(0)=0$, the same convention as for $W$ at atoms, and the
  off-diagonal part is controlled by the energy.
- **Absolute convergence.** $L_{\rm sym}$ is continuous: at $0$, the symmetric limit of $L_{\rm per}$ is $L_{\rm per}(0)$ (proof of Lemma 5.2). Its Fourier
  coefficients are $a_n={\rm Re}\,c_n\ge0$, by Lemmas 5.1 and 5.3. Lemma 5.2 gives monotone symmetric partial sums converging to $D(\kappa)$, so
  $\sum a_n=D(\kappa)<\infty$. Hence the Fourier series converges uniformly to $L_{\rm sym}$, and $Q=\sum a_n|\hat\rho_n|^2$.
- **Equality case.** $Q=0$ forces $H(\kappa)=0$, so $\kappa=1+\frac\beta2$, and $\hat\rho_n=0$ for $n\ne0$ (as ${\rm Re}\,H>0$ off the two excluded points).
  So $\rho$ is Haar measure and $\nu=c\,t_+^{\beta/2}dt$.
- **Consequences.** This proves Conjecture `conj:growth` for $\lambda$-self-similar measures (under (H1) when $\kappa\ge\beta$), and makes the
  "formal Mellin series computation" of l. 1126 rigorous.
- **New numerical check** (`selfsim_direct.out`). The constructor tested only cells with one or two atoms; this check uses a **non-atomic** cell
  $\nu=t^{\kappa-1}(1+a\cos(2\pi\log t/\varepsilon))dt$. $E(t)$ was computed by direct quadrature (cancellation-free kernel difference, analytic
  tails), and compared with the Fourier prediction
  $$E(e^x)=e^{(\kappa-\beta)x}(\lambda^{\kappa-\beta}-1)\big[H(\kappa)+a\,{\rm Re}\big(H(\kappa+\tfrac{2\pi i}\varepsilon)e^{2\pi ix/\varepsilon}\big)\big]$$
  at 12 points, with $\kappa\in\{0.9,1.25,1.4\}$, $\lambda\in\{2,3\}$ and $a\in\{0.6,0,-0.5\}$. They agree to $\le7\cdot10^{-16}$, and $a=0$, $\kappa=1+\frac\beta2$ gives
  $E\equiv0$ (Theorem `thm:I`). This confirms the $n=\pm1$ coefficients and the sign convention $\kappa+2\pi in/\varepsilon$.

### Item 7 — conditional and numerical labels: VALID

- **Remark 6.2 (radial self-similar analogue).** Tagged [conditional]. It names both missing ingredients: a radial pointwise criterion,
  and strip positivity of ${\rm Re}\,M$. Nothing downstream uses it.
- **Remark 7.3 (cylinders $m_k\otimes\mu'$).** Tagged [conditional on a $k$-variable Theorem `thm:A`], "not written out". The label is correct.
  The proposed domination ($s-1>k$) is plausible but unchecked.
- **[numerical] items:**
  - monotonicity of $\kappa^*$ in $\lambda$;
  - uniqueness of the zero of $D$ in $(1+\frac\beta2,1+\beta)$;
  - Remark 4.5(b);
  - the grid checks of Remark 6.1(d) and §8.

  None of them is used in a proof. The Stirling claim of Remark 4.5(b) is consistent: $|M(1-i\xi)|\asymp\xi^{\beta-1}$ and
  $\arg\approx\frac\pi2-c/\xi$ give ${\rm Re}\,M\asymp\xi^{\beta-2}$.
- **Remark 7.4.** "We claim nothing about these measures" is accurate as written; m4 closes it.

---------------------------------------------------------------------------------------------------------------

## 3. Consistency with the paper, JNRT and NOTE.md

- **JNRT's examples.** The memoir lists $m_d$, $\mathcal H^{d-1}|_L$ and $\sum_j\mathcal H^{d-1}|_{L+jv}$, then says "a full description … remains an
  interesting open problem". Constructor C's measures are in the JNRT class (diffuse, restricted growth) and lie outside every
  hypothesis of the known non-existence results: niceness, $L^2(\mu)$-boundedness, finite energy, $s$-dimensional density.
- **Remark 7.2's growth-exponent list.** It is consistent with Theorem `thm:A` and with restricted growth ($a\le d+\beta$).
- **No conflict with the paper's ledger** (`AUDIT.md`). The paper's Theorems I, J, K, L and Proposition M are used exactly as stated.
- **Forbidden routes.** F1, F3, F4, F5 and F6 are respected. F2 does not apply.

---------------------------------------------------------------------------------------------------------------

## 4. Novelty

**Searched** (web search, arXiv API, OpenAlex; nothing downloaded into the repository):
- **Jaye–Nazarov and JNRT:**
  - Jaye–Nazarov, arXiv:1309.6661;
  - Part I (J. Anal. Math. 2018, arXiv:1409.8556);
  - Part II (J. Eur. Math. Soc., doi:10.4171/jems/844);
  - the JNRT memoir (Mem. AMS 1293, arXiv:1602.02821).
- **Other non-existence results:**
  - Prat–Tolsa, $0<s<1$ (Ann. Acad. Sci. Fenn. Math. 40, 2015);
  - Eiderman–Nazarov–Volberg (arXiv:1109.2260);
  - Reguera–Tolsa (Trans. AMS 2016);
  - Mattila–Verdera (J. Eur. Math. Soc. 2009).
- **Recent reflectionless preprints:**
  - Tolsa et al., arXiv:2512.14534 (rectifiability criteria; reflectionless measures for integer $n$);
  - arXiv:2609.32179 (September 2026; rigidity of reflectionless measures for *integer* $n$-dimensional Riesz transforms on Lipschitz
    graphs; no overlap).
- **Fractional Liouville theorems:** Fall, "Entire $s$-harmonic functions are affine" (Proc. AMS 2016); Fall–Weth (Potential Anal.
  2016); Ros-Oton–Serra (J. Differential Equations 2016).
- **Citing works via OpenAlex:**
  - all works citing the JNRT memoir (14), JN II (15), JN I (11) and Prat–Tolsa (1), screened by title;
  - arXiv full-text searches for "reflectionless measure(s)", which return only these papers plus spectral-theory papers, a different
    notion.
- **Potential theory and aggregation:**
  - Riesz equilibrium on spheres with external fields (Potential Anal. 2024; arXiv:2108.00534);
  - aggregation-equation steady states, including spherical shells for attractive–repulsive potentials (arXiv:1109.5258; Calc. Var.
    PDE 2022).

**Findings.**
1. **No concentric-sphere reflectionless measure, and no reflectionless measure for $s\in(d-1,d)$ that is not a rigid image of a product,
   appears in any of these sources.** The JN, JNRT, Prat–Tolsa and 2512.14534 texts contain no sphere, radial or rotation-invariant
   examples. The only radial measures found are in arXiv:1701.04500 (maximum principle), a different question.
2. **Cross-community remark.** For rotation-invariant $\mu$ the constant field must be $0$. So rotation-invariant reflectionless measures
   are exactly the infinite-mass steady states $\nabla W*\mu=0$ on $\operatorname{supp}\mu$ of the aggregation equation with the purely repulsive
   potential $W=|x|^{1-s}/(s-1)$.
   - The aggregation literature has spherical-shell steady states only for attractive–repulsive potentials, with finite mass.
     Purely repulsive finite configurations cannot be steady.
   - I found no infinite concentric-shell steady states.

   Adding one sentence on this would situate the result.
3. **The ingredients are classical and credited:** sphere averages, Riesz composition, Dini's test, Stirling, the digamma series, and
   (m6) Kelvin inversion. What appears new is the combination:
   - the strict inversion defect $D>0$ at the integrability threshold;
   - exact self-similarity with Poisson summation to locate reflectionless exponents (C3, C5);
   - the Parseval positivity argument of C6.

**Verdict:** provisionally novel. A search cannot exclude unpublished or obscure prior work, but nothing found anticipates
Theorems C1, C3, C5 or C6.

---------------------------------------------------------------------------------------------------------------

## 5. Scratch code (`code_hostile_C/`, mpmath/numpy, run single-threaded at `nice -n 10`)

| script | output | checks |
|---|---|---|
| `sphere_direct.py` | `sphere_direct.out` | Item 1: $\varphi$ by cancellation-free angular quadrature; $\varphi(1)$ vs closed form; signs; $\varphi'(0)$; $D>0$; Lemma 4.1(c). Item 3: $\Psi_\lambda$ by direct summation; $\kappa^*$ vs the constructor's table |
| `mellin_direct.py` | `mellin_direct.out` | Item 4: (4.1) vs direct Mellin quadrature at complex $\kappa$; phase grid for Lemma 4.4 |
| `halfline_direct.py` | `halfline_direct.out` | Item 5: Beta vs product form of $H$; ${\rm Re}\,H>0$ on the strip; $D>0$ on $(\beta,1+\frac\beta2]$; Lemma 5.2 vs direct series; zero of $D$ |
| `selfsim_direct.py` | `selfsim_direct.out` | Item 6: the Fourier identity for $E$ with a non-atomic modulated cell; sign of $Q$ |

The first runs of `sphere_direct.py` and `selfsim_direct.py` had bugs of my own: cancellation in $2-2\cos\theta$, an inaccurate
endpoint quadrature for $s=2.9$, too many terms at $\lambda=10$, and a sign error in an analytic tail. They were fixed before the
saved outputs. The saved outputs are the final ones.
