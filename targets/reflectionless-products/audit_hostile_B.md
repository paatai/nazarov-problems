# Hostile audit B — reflectionless-products (P111-Q2 / N060), constructor B

Curated by Paata Ivanisvili.

Role: hostile auditor (ROLES.md). Audited version: `constructor_B.md` version 2 (second pass, 2026-12-09, 463 lines),
with `code_B/` (`check_regular_halfline`, `mellin_sign`, `mellin_sign_dense`, `selfsimilar`, `selfsimilar_cells`, and their
`.out` files). Reference texts: the final paper `paper/reflectionless-products/main.tex` (definitions l. 69–111, Theorem
`thm:A` l. 115, Theorem `thm:F` l. 188, Proposition `prop:G` l. 192, Proposition `prop:H` l. 205, Lemma `lem:field` l. 357,
Lemma `lem:pointwise` l. 389, Corollary `cor:discrete` l. 407, Problems l. 702–739, Lemma `lem:gap` l. 720, Lemma
`lem:freefield` l. 744) and JNRT, `data/src/P111/main.tex`. Scratch code: `code_hostile_B/`; every script has a saved `.out`.

Status: COMPLETE (2026-12-09). Overall: **no fatal issue and no serious mathematical issue.** There is one serious
attribution issue (S1) and nine minor fixes (m1–m9). Every claim tagged [proved] holds as stated, or after a minor fix.

---------------------------------------------------------------------------------------------------------------

## 0. Verdicts

| id | claim | verdict |
|---|---|---|
| B1 | $t_+^{\beta/2}dt$ is $k$-reflectionless; $(x_d)_+^{(s-d+1)/2}dm_d$ is reflectionless for $R^s$; `prob:halfline`: NO | **VALID** (credit the classical identity: S1; typo m3) |
| B1u | among $t_+^\gamma$, $-1<\gamma<\beta$, only $\gamma=\beta/2$ | **VALID WITH FIXES** (m2: both [sketch] cases close in a few lines) |
| L1.1 | closed form of $N(\gamma)$; only zero in $(\beta-1,\beta)$ is $\beta/2$ | **VALID** |
| L2.1 | screening identity $c_\beta\int_0^\infty k(t-\tau)\tau^{\beta/2}(1+\tau)^{-1}d\tau=-(1+t)^{-\beta}$ | **VALID** |
| B2 | $\delta_{-1}+c_\beta t_+^{\beta/2}(\frac1{1+t}+\frac{2-\beta}{2\beta})dt$ is reflectionless; `prob:mixed`: YES | **VALID** |
| B3 | half-line support and $\int^\infty\tau^{-\beta}d\nu<\infty$ $\Rightarrow$ single atom | **VALID WITH FIXES** (m1: overclaim in the summary only) |
| L4.1 | scaling of field differences | **VALID** |
| P4.2 | $\nu_{\lambda,\kappa}$ ($\beta/2<\kappa<1+\beta$) is reflectionless iff $\delta_0=0$ | **VALID** |
| B4 | for every $\lambda>1$ some $\kappa\in[\beta,1+\beta)$ gives a reflectionless $\nu_{\lambda,\kappa}$ | **VALID** |
| P4.4 / P4.4' | $\nu_{\lambda,\beta/2}$ is not reflectionless [proved]; equal field at all atoms [numerical] | **VALID** (numerics reproduced; boundary defect $\propto g(0)$ confirmed) |
| L5.0 | renormalized virial identity | **VALID WITH FIXES** (m5) |
| P5.1 | Mellin obstruction for $\kappa\in(\beta,1+\beta/2)$ | correctly tagged [sketch]; its numerical inputs are confirmed; not a proof (m7) |
| B7 | $W_\nu=c$ Lebesgue-a.e. $\Rightarrow\nu=c'm_1$; `prob:full` under (H1) and $m_1\ll\nu$ | **VALID** |
| R7b | [conditional] half-line, $m_1|_{(0,\infty)}\ll\nu$ $\Rightarrow\nu=c\,t_+^{\beta/2}dt$ | **VALID WITH FIXES** as a conditional statement (m6) |
| N1 | identities of §§1–2 to high precision | **VALID** (reproduced independently by direct pairings) |
| N4 | $\kappa^*(\lambda)$ table, uniqueness, location, monotonicity | **VALID WITH FIXES** (m8: two crude cross-checks to relabel) |

Not re-checked (outside the requested list): N4'' (two atoms per period) and the full `mellin_sign_dense` scan (only
spot checks of $h$). Conjecture B6 is a conjecture.

---------------------------------------------------------------------------------------------------------------

## 1. Findings by severity

### Fatal

None.

### Serious

**S1 (attribution: §1, summary l. 15–16 and 38–45, ledger row B1).** The identity behind B1 is classical.
$N(\beta/2)=0$ says that $W_\nu$ is constant on $(0,\infty)$ for $\nu=t_+^{\beta/2}dt$. Since
$W_\nu'=\frac{\beta}{C_{1,\beta/2}}(-\Delta)^{\beta/2}\nu$ in $\mathcal D'$ (constructor §6; paper l. 766), this is exactly the classical fact
that $x_+^{\sigma}$ is $\sigma$-harmonic on $(0,\infty)$, with $\sigma=\beta/2$. Its half-space form, "$(x_d)_+^\sigma$ is
$\sigma$-harmonic in $\{x_d>0\}$", is B1 stated in fractional-Laplacian language. Sources (the second and third read
directly; the first through the second's citation of it for an elementary proof of (2.15)):
- C. Bucur, E. Valdinoci, *Nonlocal Diffusion and Applications*, Lecture Notes of the Unione Matematica Italiana 20 (2016), §2.4.
- N. Abatangelo, E. Valdinoci, *Getting acquainted with the fractional Laplacian*, arXiv:1710.11567.
  - (2.15) states that $(x_n)_+^s$ is $s$-harmonic in the half-space.
  - The sentence after (2.19) reads: "(2.15) can be obtained from (2.19) by a blow-up at a point on the zero level set".
    This is B's "second proof", a blow-up of Lemma `lem:freefield`, which is the Getoor/Dyda formula.
  - The same notes remark that $x_+^{s-1}$ is $s$-harmonic on $(0,\infty)$; this is the field identity of `prop:G`(i).
- R. Teymurazyan, *The fractional Laplacian: a primer*, arXiv:2310.19118, Theorem 2.1: $(-\Delta)^sx_+^s=0$ for $x>0$.

constructor_B mentions the Martin kernels only in passing (l. 127–128) and credits the classical literature only for
Lemma 2.1 (l. 188–190). As written, a reader would take the identity of B1 to be new.

*Fix:* after Theorem B1, add something like: "The identity $N(\beta/2)=0$ is equivalent to the classical
$\frac\beta2$-harmonicity of $x_+^{\beta/2}$ on $(0,\infty)$ [Bucur–Valdinoci §2.4; Abatangelo–Valdinoci (2.15)], and the second
proof is the blow-up remark of Abatangelo–Valdinoci. What is new is that, via Lemma `lem:pointwise` and Theorem `thm:A`, it
yields a reflectionless measure for $R^s$, answering `prob:halfline`." Also say that Lemma 1.1 is the half-line Mellin symbol,
whose two zeros are the Martin kernels. This is not a mathematical error, and B1 stands as stated.

### Minor

**m1 (summary l. 56–57).** "This contains Theorem `thm:F` (finite $\nu$)" is an overclaim. B3 needs
$\operatorname{supp}\nu\subset[0,\infty)$ (or $(-\infty,0]$), whereas Theorem F covers every finite $\nu$.
*Fix:* "contains the case of Theorem `thm:F` in which $\operatorname{supp}\nu$ is bounded below or above".

**m2 (B1u, l. 113–117; ledger l. 445).** Both cases tagged [sketch] close quickly.
- (a) $\gamma=\beta-1$.
  - Field differences are continuous in $\gamma$ near $\beta-1$, by dominated convergence with a majorant uniform in $\gamma$:
    $\tau^{\gamma}$ near $0$, integrable singularities at $t$ and $1$, and $O(\tau^{\gamma-1-\beta})$ at infinity.
  - From both sides, $N(\gamma)=\frac1{\gamma-\beta+1}+O(1)$. Hence $W(t)-W(1)=\lim N(\gamma)(t^{1-\beta+\gamma}-1)=\log t$, i.e. $A=1$.
  - Numerically, $W(e)-W(1)=1.00000004,\ 1.0,\ 0.9999981$ for $\beta=0.3,0.5,0.8$ (`fine_scan_and_logcase.out`).
  - (H1) holds ($2\gamma+2-\beta=\beta>0$), so Lemma `lem:pointwise` excludes this $\gamma$.
- (b) $-1<\gamma<\frac\beta2-1$.
  - Take $g\in\operatorname{Lip}_0$ supported in $(a,b)\subset(0,\infty)$ with $\int g\,d\nu=0$, and $J\Subset(0,\infty)$ in
    \eqref{eq:local1}. Then $\ell_\nu(g)=-\int gW_\nu\,d\nu$.
  - On $J\times J$ the density is bounded, so the double integral splits absolutely.
  - The $J^c$ part converges absolutely: the density is integrable at $0$, and after subtracting $k(\tau)\int g\,d\nu=0$ the
    integrand is $O(\tau^{\gamma-1-\beta})$ at $\infty$.
  - $W=M(\gamma)t^{1-\beta+\gamma}+$const is non-constant on $(a,b)$, so some such $g$ has $\ell_\nu(g)\neq0$.

  With (a) and (b) added, B1u can be tagged [proved].

**m3 (second proof of B1, l. 119–120).** "times $L^{1-\beta/2}$" should read "times $L^{1+\beta/2}$". The image of
$(1-v^2)_+^{\beta/2}dv$ under $v\mapsto L(1+v)$ has density $L^{-1-\beta/2}s^{\beta/2}(2-s/L)^{\beta/2}$. With the factor $L^{1+\beta/2}$,
both the stated $\nu_L$ and the stated field difference $C_\beta L^{-\beta/2}(y-y')$ are correct; with $L^{1-\beta/2}$, neither is.

**m4 (l. 128 and l. 190).** Two cross-references are stale. "see §4" (Martin kernels) should point to §7(b), and "(§4)" for
$W_\nu'=c(-\Delta)^{\beta/2}\nu$ should point to §6.

**m5 (Lemma 5.0, l. 328–329).** "for all $R>1$" needs $H(R)>0$, i.e. $R>\min\operatorname{supp}\nu$; otherwise the right side is
$0/0$ (for example when $\operatorname{supp}\nu\subset[5,\infty)$). *Fix:* "for all $R>\max(1,\min\operatorname{supp}\nu)$".

**m6 (§7(b), l. 416–423; ledger l. 459).**
- (i) Under (H1), $c_1=0$ is immediate. $|t-\tau|^{-\beta}(t\tau)^{\beta/2-1}$ is homogeneous of degree $-2$ on $[0,1]^2$, so
  its integral diverges logarithmically. The "boundary computation [sketch]" and the uncomputed cross term are not needed.
- (ii) $\operatorname{supp}\nu=[0,\infty)$ allows an atom at $0$. The Martin step must be applied to $\nu|_{(0,\infty)}$ and the
  atom excluded separately. This is possible: $c_0\delta_0$ forces $(-\Delta)^{\beta/2}(\nu|_{(0,\infty)})=c_0C_{1,\beta/2}x^{-1-\beta}$ on
  $(0,\infty)$, and the Green potential of $x^{-1-\beta}$ on the half-line diverges at $0$.
- (iii) The ledger row omits the hypothesis (H1), which §7(b) assumes.

**m7 (l. 372–374).** "the exponents that occur are $\kappa=1+\beta/2$ ... and $\kappa^*(\lambda)$" overstates what was shown.
Only the one-atom-per-period family and two-atom cells were analysed. For general periodic $P$ with $\kappa\in(1+\beta/2,1+\beta)$
nothing is classified, $\kappa=\beta$ is open, and $(\beta,1+\beta/2)$ is excluded only modulo the sketch P5.1.
*Fix:* "the exponents known to occur".

**m8 (`code_B` outputs).** Two cross-checks are crude and should be labelled as such or replaced.
- `selfsimilar.out`, "check vs brute force (lam=2, kap=0.9)": off by $2.4\cdot10^{-3}$, $1.8\cdot10^{-4}$, $3.3\cdot10^{-6}$ for
  $\beta=0.3,0.5,0.8$. The brute force truncates the far sum.
- `mellin_sign.out`, "check h vs direct": off by about $2\cdot10^{-4}$ (real part) and $1.6\cdot10^{-3}$ (imaginary part) at
  $\beta=0.3$. The cause is the quadrature.

Neither enters the table or any claim. The correct values are reproduced by `code_hostile_B/delta0_compare.py` (15 digits)
and `code_hostile_B/mellin_complex_check.py` (within $1.4\cdot10^{-14}$ for $\beta=0.3,0.5$).

**m9 (B2 proof, l. 166–167).** "Every point except possibly $-1$ is admissible, and $-1$ is admissible" should read "Every
point is admissible".

---------------------------------------------------------------------------------------------------------------

## 2. Claim-by-claim checks

**Definitions (paper l. 69–111).**
- Kernel and growth: $k(t)=\operatorname{sign}(t)|t|^{-\beta}$ with $k(0)=0$ (atoms do not interact with themselves); restricted
  growth means $\int(1+|t|)^{-1-\beta}d\nu<\infty$.
- $k$-reflectionless means restricted growth plus $\ell_\nu(g)=0$ for every mean-zero $g\in\operatorname{Lip}_0$, with $\ell_\nu$ given
  by \eqref{eq:local1}. (H1) is a hypothesis of Lemma `lem:pointwise`, not part of the definition.
- Field: $W_\nu(t)=\int[k(t-\tau)-k(-\tau)\mathbf 1_{|\tau|>1}]d\nu$ at admissible $t$. Field differences converge absolutely
  (Lemma `lem:field`(b)).
- In one dimension no principal values arise ($\beta<1$).

For every example in constructor_B I re-checked restricted growth, (H1) or its failure, and admissibility of every support
point used. Each argument only uses field *differences*, so the choice of renormalization never matters.

**Lemma 1.1 — VALID.**
- Convergence on $(0,1)$ and on $(1,\infty)$ is as stated.
- Rechecked: the substitution $u=1/v$, the split for $\gamma<\beta-1$, the cancellation of
  $\frac1{\gamma+1-\beta}+\frac1{\beta-\gamma-1}$, and the meromorphic continuation.
- Re-derived: the reflection-formula reduction to $-\frac{2\cos(\pi\beta/2)\Gamma(1-\beta)}{\pi}\Gamma(s)\Gamma(\beta-s)\sin\pi(s-\frac\beta2)$.
  Its only zero for $s\in(\beta,1+\beta)$ is $s=1+\beta/2$.
- The equivalent symbol $h(z)=B(\beta-z,1-\beta)-B(z,1-\beta)=C\Gamma(z)\Gamma(\beta-z)\sin\pi(z-\frac\beta2)$ was checked against a
  cancellation-free direct quadrature at complex $z$ with $0<\operatorname{Re}z<1+\beta$ (`mellin_complex_check.out`).
  - Agreement: $1.4\cdot10^{-14}$ ($\beta=0.3$), $3\cdot10^{-18}$ ($\beta=0.5$), $8\cdot10^{-8}$ ($\beta=0.8$).
  - The $\beta=0.8$ residual is constant in $z$ and comes from the endpoint singularity at $u=1$.

**B1 — VALID.**
- Hypotheses: restricted growth holds ($\gamma=\beta/2<\beta$), and (H1) and admissibility follow from the bounded density
  on bounded sets.
- Field: $W(t)-W(0)=t^{1-\beta/2}N(\beta/2)=0$ for $t>0$, a field difference. So $W$ is constant on $[0,\infty)\supset\operatorname{supp}\nu$,
  and Lemma `lem:pointwise` applies.
- The second proof is correct after m3. It uses monotone convergence $(2-s/L)^{\beta/2}\uparrow2^{\beta/2}$ and the majorant
  $|k(y-s)-k(y'-s)|s^{\beta/2}$.
- Direct test of the definition, without Lemma `lem:pointwise` (`pairing_halfline.out`). For an explicit mean-zero $g$ with
  $g(0)\neq0$, $\ell_\nu(g)$ from \eqref{eq:local1} is:
  - B1 measure: $-1.2\cdot10^{-18}$, $-1.4\cdot10^{-18}$, $-7\cdot10^{-19}$ for $\beta=0.5,0.8,0.3$.
  - Control $\gamma=\beta/2-1$: $\ell=\Theta g(0)$, as `prop:G`(ii) predicts. Matched to relative accuracy $5\cdot10^{-6}$,
    $3\cdot10^{-9}$ and $10^{-3}$ for $\beta=0.5,0.8,0.3$; the last is limited by quadrature at the $t^{-0.85}$ edge.
  - Control $\gamma=\beta/2+0.1$: $\ell=-N(\gamma)\int g\,t^{1-\beta+2\gamma}dt$, matched to 10 digits.
- Passage to $\mathbb R^d$: Theorem `thm:A`(iii) holds for every locally finite $\nu$ with restricted growth. Its proof uses only
  $(\nu\times\nu)(J\times J)<\infty$ for bounded $J$ and restricted growth for the tails, never finiteness. So the passage to
  $\mu=(x_d)_+^{\beta/2}dm_d$ is valid even though this measure grows. $\mu$ is diffuse by Theorem `thm:A`(i).

**B1u — VALID WITH FIXES (m2).** Two cases are correct as written:
- $\gamma\in(\frac\beta2-1,\beta)\setminus\{\beta-1,\frac\beta2\}$: (H1) holds and the coefficient $N(\gamma)$ or $M(\gamma)$ is nonzero.
- $\gamma=\frac\beta2-1$: this is `prop:G`.

**Lemma 2.1 — VALID.**
- Re-derived: the Tonelli bound for $0<x<\beta/2$, $\widetilde L(z)=\widetilde\rho(z+1-\beta)h(z)$, and
  $\widetilde\rho(w)=\pi/\sin\pi(w+\frac\beta2)$.
- $c_\beta\widetilde L(z)=-\Gamma(z)\Gamma(\beta-z)/\Gamma(\beta)$, which is the Mellin transform of $-(1+t)^{-\beta}$.
- Fourier uniqueness on a vertical line is legitimate, since both sides are continuous.
- Independent confirmation: the control with the regular part removed, $\nu_1=\delta_{-1}+c_\beta\rho\,dt$, gives
  $\ell=m_0\,g(-1)$ to 10 digits (`pairing_mixed.out`). That is exactly the prediction from
  "$V_1\equiv0$ on $(0,\infty)$, $V_1(-1)=-m_0$", so Lemma 2.1 holds as an exact identity, not just up to a constant.
- Literature credit (M. Riesz; Blumenthal–Getoor–Ray 1961; Ikeda–Watanabe) is given and correct.

**B2 — VALID.**
- Constants: $m_0=c_\beta B(1+\frac\beta2,\frac\beta2)$ and $D=\frac{2\beta}{2-\beta}B(1+\frac\beta2,\frac\beta2)$, so $c_1D=m_0$.
- (H1): atom–density is finite at distance $\ge1$; density–density is fine because the density is bounded on bounded sets;
  atom self-interaction is excluded by $k(0)=0$.
- Direct pairing (`pairing_mixed.out`): $\ell(g)=5.8\cdot10^{-16}$ ($\beta=0.5$) and $2.5\cdot10^{-15}$ ($\beta=0.8$) at
  working precision 16 digits.
- Controls: multiplying the regular coefficient by $1.1$ or by $0$ gives $\ell=-(f-1)m_0g(-1)$ to 10 digits.
- Consequences: the $\mathbb R^d$ measure is neither absolutely continuous nor singular, so `prob:mixed` has a positive answer.
  Remark (1) (dilations) and Remark (2) (via B3 after translation) are correct.

**B3 — VALID WITH FIXES (m1).** Steps 1–8 were checked line by line.
- Step 1: the $\nu\times\nu$-integrability is right.
- Step 2: the split into $J\times J$, $J^c\times J$, $J\times J^c$, $J^c\times J^c$ is right.
- Step 3: $Q(h)=\gamma\int h$ is right.
- Steps 4–5: the sign of $Q(h_R)$ and the upper bound (3.1) are right.
- Step 7: the doubling selection is right. If $f(2^{j+1})>4f(2^j)$ held eventually, then $f(2^j)\gtrsim4^j$, contradicting
  $f(r)\le Cr^\beta$ with $\beta<2$.
- Step 8: the diagonal argument is right.
- The growth corollaries follow by Stieltjes integration.

**Lemma 4.1, Proposition 4.2 — VALID.**
- Scaling uses $k(\lambda x)=\lambda^{-\beta}k(x)$ and field differences only.
- (H1) holds iff $\kappa>\beta/2$; the double sum was checked.
- Every atom is admissible.
- The $\delta_0$ series is $\sum_iw_i[k(p_0-p_i)-k(p_1-p_i)]$, split into $i\in\{0,1\}$, $i\ge2$ and $i\le-1$.
- My independent implementation agrees with the constructor's `delta0` and with brute-force direct sums ($I_{\max}=M=200,400$)
  to 15 digits (`delta0_compare.out`).
- A trap I fell into: naive evaluation of the $S_3$ terms underflows to $0$ for $\lambda^m>10^{\rm dps}$. Use
  `log1p`/`expm1`, as in `selfsimilar_check.s3_term`.

**B4 — VALID.**
- (a) $\delta_0(\lambda,\cdot)$ is continuous on $(0,1+\beta)$. Uniform bounds hold on compact sets:
  - the $S_2$ terms are at most $\lambda^{-i\kappa}(\lambda^{-1}-\lambda^{-2})^{-\beta}$;
  - by the mean value theorem, the $S_3$ terms are at most $C\lambda^{m(\kappa-1-\beta)}$;
  - nothing degenerates at $\kappa=\beta$, because $\delta_0$ is a field difference.
- (b) $\delta_0\to-\infty$ as $\kappa\uparrow1+\beta$, from the lower bound $S_3\ge\beta(1-\lambda^{-1})\frac{q}{1-q}$ with
  $q=\lambda^{\kappa-1-\beta}$.
- (c) $\delta_0>0$ on $(\beta/2,\beta)$. The absolute convergence of $\iint|k(t-\tau)||h(t)|d\nu d\nu$ was checked:
  - the per-atom bound is $C\lambda^{j(\beta-\kappa)}$;
  - the sum over atoms with $p_j<R$ is $\sum_j\lambda^{-j(2\kappa-\beta)}<\infty$;
  - so $Q(h)=-2\int hV\,d\nu=-2V(p_0)\sum_jw_jh(p_j)\lambda^{j(\beta-\kappa)}$;
  - $Q(h)>0$ (two atoms with different values of $h$), hence $V(p_0)<0$ and $\delta_0=V(p_0)(1-\lambda^{\beta-\kappa})>0$.
- (d) The intermediate value theorem gives a root in $[\beta,1+\beta)$. Since $\kappa>\beta/2$, (H1) holds and Proposition 4.2
  applies at the root.
- Admissibility at the atoms and at $0$: every atom is admissible. $0$ is not an atom, so $\{0\}$ is $\nu$-null; it is
  irrelevant both for "constant $\nu$-a.e." and for the pairing.
- Direct test of the definition at the root (`selfsimilar_check.out`, $\beta=0.5$):
  - The test function $g$ straddles the accumulation point, with $g(0)\ne0$.
  - At $\kappa^*$: $\ell(g)=-1.8\cdot10^{-23}$ ($\lambda=2$) and $-8.9\cdot10^{-24}$ ($\lambda=5$).
  - At $\kappa^*+0.01$: $\ell=0.0253202647$ and $0.007086349324$.
  - At $\kappa=\beta/2+0.1$: $\ell=-4.314169324$ and $-1.105679818$.
  - Off the root, each value equals the pointwise prediction $-\delta_0(1-\lambda^{\beta-\kappa})^{-1}\sum_jw_jg(p_j)\lambda^{(\beta-\kappa)j}$
    to 10 digits.
- Remark (1) is correct: B4 is not covered by Theorem F (the mass is infinite) or by Corollary `cor:discrete` (the support
  is not locally finite).

**Proposition 4.4 — VALID.**
- The proved part follows from B3, with $\kappa=\beta/2<\beta$.
- P4.4' (equal field at all atoms) is reproduced independently: $|\delta_0(\lambda,\beta/2)|\le1.5\cdot10^{-25}$ for
  $\lambda\in\{1.5,2,5,100\}$ and $\beta\in\{0.3,0.5,0.8\}$.
- Direct pairing (`kappa_half_boundary.out`, $\beta=0.5$):
  - For $g(0)\ne0$: $\ell(g)=-7.48338444629$ ($\lambda=2$) and $-2.31272456247$ ($\lambda=4$), stable for $N=150,250,350$ atoms.
  - For $g(0)=0$: $\ell(g)\to10^{-23}$.
- So the defect is a pure boundary term at the accumulation point, exactly as the constructor's sketch says. The consequence
  that Corollary `cor:discrete` genuinely needs a locally finite support is therefore numerically solid; it is tagged
  [numerical] + [proved] correctly.

**Lemma 5.0 — VALID WITH FIXES (m5).**
- The localized identity $Q_J(g)=\gamma_J\int g$ is right.
- The $J$-dependence $2\int g\,d\nu\int_{[2R,2R')}\tau^{-\beta}d\nu$ is right.
- $Q_J(h_R)=2D+2E$ with $D,E\ge0$ is right; $E$'s integrand $[(\tau-t)^{-\beta}-\tau^{-\beta}](R-t)\ge0$.

**Proposition 5.1 — a correctly tagged sketch.**
- The derivation of $W(e^u)=c_0+e^{(\kappa-\beta)u}\Phi(u)$ with $\Phi$ $L$-periodic is correct. So is the equivalence
  "reflectionless $\iff\Phi=0$ $P$-a.e." (it uses $\kappa\neq\beta$).
- (5.1) is formal, as the constructor says in gap (b).
- The signs are right: $h(\kappa)<0$ for $\kappa\in(\beta,1+\beta/2)$, and $h(\kappa+i\theta)$ matches the closed form at
  complex points (see Lemma 1.1).
- The identity $h=-C\pi G(w)G(1-w)/(w-\frac\beta2)$ was re-derived by hand.
- Gap (a) (sign of $\operatorname{Re}h$ for all $\theta$) is genuine.

**Proposition B7 — VALID.**
- Fall's theorem: M. M. Fall, *Entire s-harmonic functions are affine*, Proc. Amer. Math. Soc. 144 (2016), no. 6, 2587–2592,
  arXiv:1407.5934, Theorem 1.1. It states: if $u\in L^1_s(\mathbb R^N)$, i.e. $\int|u|(1+|x|^{N+2s})^{-1}<\infty$, and
  $\int u(-\Delta)^s\varphi=0$ for all $\varphi\in C_c^\infty$, then $u$ is affine, and constant if $s\le\frac12$. B quotes it accurately.
- Hypotheses: with $N=1$ and $s=\beta/2<\frac12$, the mollifications $u_\varepsilon=\nu*\eta_\varepsilon$ satisfy both, using restricted
  growth and $|(-\Delta)^{\beta/2}\psi(x)|\le C(1+|x|)^{-1-\beta}$.
- The field–fractional Laplacian link was re-derived: Fubini is justified, the integration by parts with $\psi(\tau+u)-\psi(\tau)$
  is correct, $k'=-\beta|u|^{-1-\beta}$, and $\Psi=-\frac{\beta}{C_{1,\beta/2}}(-\Delta)^{\beta/2}\psi$.
- Lebesgue-a.e. admissibility follows from Tonelli.
- "Reflectionless + (H1) + $m_1\ll\nu$ $\Rightarrow W=c$ Lebesgue-a.e." is correct.
- This genuinely removes the periodicity from `prop:H`. Its hypothesis $m_1\ll\nu$ is weaker than mutual absolute continuity.

**R7b — VALID WITH FIXES as a conditional (m6).** The conditional step, a Martin representation for nonnegative
$\frac\beta2$-harmonic *measures* on $(0,\infty)$ vanishing on $(-\infty,0)$, is honestly flagged.

**N1, N4 — VALID / VALID WITH FIXES (m8).**
- The $\kappa^*$ table is reproduced to every printed digit for $\beta\in\{0.3,0.5,0.8\}$ and $\lambda\in\{1.5,2,5,100\}$
  (`selfsimilar_check.out`), for example $\kappa^*(2)=1.27094647737$ and $\kappa^*(100)=1.4129638064$ for $\beta=0.5$.
- Uniqueness: a sign scan with step $0.002$ (the constructor used $0.05$) finds exactly one sign change in $(\beta/2,1+\beta)$
  for each of $\beta\in\{0.3,0.5,0.8\}$ and $\lambda\in\{1.05,2,100\}$, bracketing $\kappa^*$ (`fine_scan_and_logcase.out`).
- Large-$\lambda$ asymptotics, my own check: the first term tends to $1$, $S_2\to0$ and $S_3\approx\beta q/(1-q)$. This gives
  $\kappa^*\approx1+\beta-\log(1+\beta)/\log\lambda$, i.e. $1.2430$, $1.4120$, $1.6724$ at $\lambda=100$ for $\beta=0.3,0.5,0.8$
  (table: $1.2438$, $1.4130$, $1.6738$). This supports "increasing towards $1+\beta$".

---------------------------------------------------------------------------------------------------------------

## 3. Consistency with JNRT, Theorem F, Proposition G and the paper

- **JNRT definitions.** Restricted growth at infinity, $\int_{|x|\ge1}|x|^{-s-1}d\mu<\infty$ (TeX l. 420), and reflectionless
  (l. 424) are matched by Theorem `thm:A`(ii)–(iii).
- **No contradiction with JNRT.** Every example of constructor_B is infinite and has infinite energy, and none satisfies the
  upper $s$-growth bound $\mu(B(x,r))\le\Lambda r^s$:
  - the half-space and B2 densities have $\mu(B(x,r))\asymp r^{d+\beta/2}\gg r^s$ for large $r$;
  - hyperplane parts (B2, B4) have $\mu(B(x,r))\asymp r^{d-1}\gg r^s$ for small $r$.

  Hypothesis by hypothesis:
  - *Jaye–Nazarov, arXiv:1309.6661, Prop. 1.3* (no nonzero reflectionless measures for $s\in(d-1,d)$) is for $\Lambda$-good
    measures ($\Lambda$-nice and $L^2$-bounded). The examples are not $\Lambda$-nice.
  - *JN2 Prop. 3.3* (nice measures) and *JN2 Prop. 10.2* (finite energy) do not apply, for the same reasons.
  - *JNRT Prop. `regularprop`* (l. 775; $d$ is the graph distance, l. 241) says
    $D_\mu(Q')\le2^{\varepsilon_0d(Q',Q_0)}D_\mu(\bar Q_0)\Rightarrow\mu=0$. The density growth for large cubes is
    $D_\mu\asymp\ell^{1-\beta/2}$ (half-space) and $\ell^{\kappa^*-\beta}$ (B4), with $\kappa^*-\beta>1-\beta/2$. These violate the
    hypothesis whenever $\varepsilon_0<1-\beta/2$. That is weaker than the constraint $\varepsilon_0<1-\beta$ already forced by the
    reflectionless $m_d$, and single hyperplanes ($D\asymp\ell^{-\beta}$ for small cubes) are already reflectionless. So the
    examples impose no new constraint.
  - *JNRT strange-measure alternative* (l. 1340–1357): property (5), $D_\mu(Q')\le C$ for large cubes, fails for all of B's
    examples, so they are not of that type.
- **Theorem F** (finite $\nu$): all of B's examples are infinite.
- **Proposition G**: B1u agrees with `prop:G`(i)–(ii), which concern $\gamma=\beta/2-1$; B1 is $\gamma=\beta/2$.
- **Corollary `cor:discrete`**: not used for B4, whose support is not locally finite. Proposition 4.2 uses Lemma
  `lem:pointwise` directly, which is legitimate because (H1) holds for $\kappa>\beta/2$.
- **Lemma `lem:gap`**: consistent.
  - B2: $W(-1+)=+\infty$ from the atom's own field, decreasing to $W(0-)=c$.
  - B4 gaps $(p_{j+1},p_j)$: $W(p_{j+1}+)=+\infty$ and $W(p_j-)=-\infty$.
- **Problems.** `prob:halfline`: NO (B1, B4). `prob:mixed`: YES (B2). `prob:full`: answered under (H1) and $m_1\ll\nu$ (B7).
  `prob:gaps`: B2 shows that a gap can have an atom at only one endpoint (§7(a)), which is correct.

## 4. Novelty

- **B1.** The identity is classical (S1): $x_+^{\beta/2}$ is $\frac\beta2$-harmonic on the half-line, and its half-space form is
  $(x_d)_+^{\beta/2}$. Even the second (blow-up) proof is in the literature.
  - The reflectionless interpretation appears to be new: JNRT contain no half-space or one-sided example (grep of the TeX),
    the final paper knows no other examples (l. 216), and constructor_B's §8 search found none.
  - What it adds: the identity, the paper's renormalized pairing, Lemma `lem:pointwise` and Theorem `thm:A` together give a
    reflectionless measure for $R^s$ supported in a half-space, which refutes the natural conjecture in `prob:halfline`.
  - The same remark applies to the paper's own Proposition `prop:G`(i), the $\frac\beta2$-harmonicity of $x_+^{\beta/2-1}$, which
    the paper could cite when it adopts B1.
- **Lemma 2.1.** The classical half-line Poisson kernel, credited correctly.
- **B2.** Atom plus Poisson kernel plus regular part, with an explicit balance. New as far as we can tell.
- **B3.** A virial argument with monotone test functions and doubling selection. New as far as we can tell; it extends
  Theorem F's mechanism to infinite half-line measures with growth below about $R^\beta$.
- **B4.** Purely atomic, self-similar, non-periodic, with infinitely many hyperplanes in $\mathbb R^d$. New as far as we can tell.
- **B7.** A short application of Fall's Liouville theorem that removes the periodicity from `prop:H`. New in this context.

## 5. Scratch code (`code_hostile_B/`, mpmath, run at `nice -n 10`)

| script | what it checks | key output |
|---|---|---|
| `pairing_halfline.py` | $\ell_\nu(g)$ straight from \eqref{eq:local1} for $t_+^\gamma dt$, $\gamma\in\{\beta/2,\beta/2-1,\beta/2+0.1\}$ | B1: $\sim10^{-18}$; Prop G and generic-$\gamma$ controls match predictions |
| `pairing_mixed.py` | $\ell_\nu(g)$ for the B2 measure, plus controls with the regular part scaled by $1.1$ and $0$ | $6\cdot10^{-16}$, $2.5\cdot10^{-15}$; controls to 10 digits |
| `selfsimilar_check.py` | independent $\delta_0$ and $\kappa^*$; direct pairing for $\nu_{\lambda,\kappa}$ | table reproduced; $\ell\approx10^{-23}$ at $\kappa^*$; predictions matched off the root |
| `delta0_compare.py` | constructor's `delta0`, the audit's version and brute-force direct sums | agree to 15 digits |
| `kappa_half_boundary.py` | $\kappa=\beta/2$: pairing with $g(0)\ne0$ and with $g(0)=0$ | defect $\propto g(0)$, stable in $N$ |
| `fine_scan_and_logcase.py` | sign scan of $\delta_0$ with step $0.002$; $\gamma=\beta-1$ log coefficient | one sign change in each case; $A=1$ |
| `mellin_complex_check.py` | closed-form $h(z)$ against quadrature at complex $z$ | agreement between $10^{-14}$ and $10^{-25}$ ($\beta=0.3,0.5$); $8\cdot10^{-8}$ ($\beta=0.8$) |
