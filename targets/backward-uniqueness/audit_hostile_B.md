# Hostile audit B of `constructor_B.md` (P134-Q3 transport construction and side results)

## Verdicts

| # | Claim in `constructor_B.md` | Verdict |
|---|---|---|
| 1 | **Theorem 1**: $A=M_s$ on $L^2(0,1)$, bump moving in $u=\log s$, $\delta=\gamma/16$, $\mu=\delta^2$, $t'=256/(e\gamma^2)$; Lemmas 3.2–3.5; global Lipschitz bound for all pairs including $t\ge t'$; Kirszbraun | **VALID** |
| 2 | **Theorem 4.3**: compact $A=\mathrm{diag}(e^{-nh_0})$, sampled wave packet | **VALID** |
| 3 | **Corollary 4.1**: transfer to any $A'$ with a piece unitarily equivalent to $M_s$ near $0^+$; kinetic $A=\xi_1/\langle\xi\rangle$ | **VALID** (wording clarification F6) |
| 4 | **Proposition 4.2**: $A\le0$ implies backward uniqueness | **VALID** |
| 5 | **P5.2** ($A\ge0$, linear $\mathcal G$) and **Lemma 5.3′ + P5.3** ($A\ge0$, $C^2$ gradient $\mathcal G$) | **VALID WITH FIXES**: the proofs are correct as stated inside the propositions; the summary lines in §0 and §7 drop hypotheses (F2), and two remarks need a qualifier (F3, F4) |
| 6 | **P5.1** (no $\mathcal G$ differentiable at $0$ realizes the T1 curve) and **P5.5** (the missing lemma ML fails for $C^\beta$ couplings, $\beta<1$) | **VALID** (both). Separate fix F5: the §5.5 table extends P5.1 to the T4.3 curve without proof |

I found no fatal error. Every inequality, limit and constant in the six claims was checked by hand, and the load-bearing formulas were
also checked symbolically or numerically with independent code. The six fixes (§8) concern one numerical value, summary/ledger
wording, and one table entry; none of them touches a proof.

* Audited version: `targets/backward-uniqueness/constructor_B.md`, 534 lines, sha256 prefix `05bfcc4d21aade53` (as in commit
  `2de18a4`, 2026-12-06 07:02 UTC; the working tree is identical). Source: `data/src/P134/main.tex`.
* Independent code (evidence only): `scratch_audit_B/a1_symbolic.py` … `a8_misc.py`, with outputs `*.out` next to them. The
  constructor's scripts in `scratch_B/` were read but not reused.

---

## 1. What the source requires (checked in the TeX)

* Equation (1.1) (`maineq`, l. 432–434), $\mathbb H$ separable Hilbert, $A$ constant bounded self-adjoint (l. 435). Weak $L^2_{loc}$
  solution: $x\in L^2_{loc}$, $Ax\in H^1_{loc}$, (1.1) in $L^2_{loc}$ (l. 442–443).
* Q3 (l. 1790–1796): "backward uniqueness of small $L^\infty(0,+\infty)$ solutions can fail for the same class of Lipschitz $\mathcal G$ with
  small Lipschitz norm": no smoothness. Backward uniqueness means agreement on $t\ge t'$ forces agreement on $t>0$ (l. 1785–1786).
* Numbering: one counter per section, shared by theorem, lemma, remark, … (l. 181–193). So the main theorem is Theorem 1.3, `gammarmk` is
  Remark 1.2, `armk` is Remark 1.4, `2.1lem` is Lemma 2.3, and `est` is equation (1.3). The constructor's citations are correct.
* NZ Theorem 1.3 holds for **every** $L^\infty$ weak solution, not only small ones: step 1 (l. 663–664) rescales to $\|x\|_{L^\infty}\le1$,
  and $\mathcal G_M(y)=\mathcal G(My)/M$ keeps $\sup\|D\mathcal G\|$ and finiteness of all higher derivatives. This matters for claim 5.
* Kinetic operator (l. 1730–1745): $A=\xi_1/\langle\xi\rangle$ is displayed for the intermediate form $Aw_z=Q(w,w)$. Form (1.1) is reached
  only "after some straightforward further reductions" [PZ1, Z1] (relevant for F6).

---

## 2. Claim 1 — Theorem 1: VALID

Checked line by line.

1. **Parameters.** $\lambda_0/\mu=e^{-1}\cdot256/\gamma^2$. The support $s\in[\lambda e^{-\delta},\lambda e^{\delta}]\subset(0,e^{-15/16})$ stays inside $(0,1)$.
2. **Equation in the original variables.** With $E(t)=(1-t/t')^{1/\mu}$: $E'=-E/\lambda$ (as $\mu t'=\lambda_0$) and $\partial_tw=\delta/\lambda$, so
   $s\,\partial_tx+x=g$ pointwise. Verified symbolically for a generic profile $\psi$: residual $0$ (`a1`).
3. **Log coordinates.** $U$ is unitary and $UAU^{-1}=e^u$. Also $\tau'=1/\lambda$ and $\ell(\tau)=-1-\mu\tau$. In (3.1), $\Gamma=\delta\tilde\Gamma(\cdot/\delta)$
   uses $\mu/\delta=\delta$. Formula (3.2) checked symbolically (`a1`) and at 2000 random points to $7\cdot10^{-39}$ (`a1b`).
4. **Regularity.** Lemma 3.1 holds: the dominating function is $2|\xi||\hat f|$. $X'(\tau)=b_0e^{-\tau}T_\ell(-\Psi+\mu\Psi')$ follows from
   $\frac{d}{dc}T_cf=-T_cf'$ and $\ell'=-\mu$. Then $U(Ax')+Ux=b_0e^{-\tau}T_\ell\Gamma$. At $t'$: $\|x\|/(t'-t)\propto(1-t/t')^{1/\mu-1}\to0$
   (since $1/\mu\ge256$) and $\|x'\|\propto e^{-(1-\mu)\tau}\to0$. Hence $x\in C^1([0,\infty);\mathbb H)$ with $x'(t')=0$, $g=Ax'+x$ is continuous, and the
   equation holds at every $t$. $\|x(0)\|=\varepsilon\|\psi\|=\frac{\sqrt3}2\varepsilon$, with $\|\psi\|^2=3/4$ exact (`a1`).
5. **Lemma 3.2.** Both sides equal $(1+a^2)\|f\|^2-2a\langle f,Tf\rangle$ (`a1`). This needs a real inner product, which is the stated convention.
6. **Lemma 3.3 (exact reduction).** $\ell(\tau_2)=\ell(\tau_1)-\mu h$ gives $X(\tau_1)-X(\tau_2)=b_0e^{-\tau_1}T_{\ell_1}(\Psi-aT_{-\mu h}\Psi)$ with $a=e^{-h}\in(0,1)$.
   $\|\Psi-T_{-c}\Psi\|=\|T_c\Psi-\Psi\|$, so (P2) is used with $c=\mu h\ge0$. Both bracket coefficients, $(1-a)^2$ and $a$, are $\ge0$. $\tau_2=\infty$ is (P1),
   and pairs with both $t_i\ge t'$ are trivial. Translations to the left keep all supports in $(-\infty,0)$, while (P2) is a pure $L^2(\mathbb R)$
   statement, so no support issue arises. The lower bound gives injectivity on $[0,t']$.
   *Independent test* (`a2`): the ratio $\|g(t_1)-g(t_2)\|/\|x(t_1)-x(t_2)\|$ was computed by quadrature **in the original variable $s$** for 240
   random pairs. These include 40 pairs with $t_2\ge t'$, $\tau_1$ up to $4\cdot10^4$ and lags $h\in[10^{-4},10^{3.5}]$. The results agree with the
   one-parameter formula of Lemma 3.3 to relative error $\le1.1\cdot10^{-11}$, so the ratio depends only on $h$, as claimed.
7. **Lemma 3.4.** Overlap $[c-1,1]$, the five integrals, $R(c)$ and $R'(c)$: verified symbolically (`a1`). Ranges (i)–(iv) checked by hand:
   Jordan's inequality $\sin\pi y\ge2y$ on $[0,\frac12]$; $\frac12(1-\frac1\pi)=0.3408$; $R\le\frac38$ on $[1,2]$. Also
   $\min\rho/\min(c^2,1)=1.25$ at $c=1$ (`a8`).
8. **Lemma 3.5.** The exact norms $\|w\psi\|^2=\frac14-\frac{15}{8\pi^2}$, $\|w\psi'\|^2=\frac{\pi^2}{12}-\frac18$, $\|\psi'\|^2=\frac{\pi^2}4$, $\|\psi''\|^2=\frac{\pi^4}4$ are
   confirmed (`a1`). The Leibniz bounds evaluate to $1.9329<1.94$ and $7.1685<7.17$: tight but correct. The true suprema over $\delta\in(0,\frac1{16}]$
   are $1.812$ and $5.703$ (`a2`).
9. **§3.5.** $S_\delta$ is unitary and $T_cS_\delta=S_\delta T_{c/\delta}$. $\|\tilde\Gamma-T_b\tilde\Gamma\|\le M\min(|b|,1)$. Then $\delta M\le0.448\gamma<\gamma/\sqrt3$ and
   $\delta\|\tilde\Gamma\|\le0.121\gamma<\gamma\|\psi\|$. Direct numerics (`a2`) for $\gamma\in\{1,\frac12,\frac14,0.1,0.01\}$: the (P1) ratio is $0.131\gamma$ and the
   supremum over $c$ of the (P2) ratio is $0.227\gamma$.
10. **§3.6.** Well-definedness on the image follows from (c). Kirszbraun–Valentine applies to $S\subset\mathbb H\to\mathbb H$ with the same constant.
    $\mathcal G(0)=g(t')=0$. The metric projection onto the closed ball is 1-Lipschitz and fixes $S$ (since $\sup\|x\|=0.866\varepsilon$), so the
    bounded variant holds.
11. **Fit to the question.** The conclusion matches NOTE §2 exactly: any $\gamma$, any $\varepsilon$, $x(t)\ne0$ at every $t<t'$, $x=0$ on $[t',\infty)$,
    $\mathcal G(0)=0$. It is consistent with NZ's forward uniqueness ($x(0)\ne0$) and with the energy identity.

**Exact Lipschitz constant (evidence).** A fine scan of the exact one-parameter formula (`a3`) gives $0.132435=2.119\delta$ at $\gamma=1$ and
$0.032692=2.092\delta$ at $\gamma=\frac14$, attained as $h\to0$. The constructor's §6 value "0.137" for $\gamma=1$ is an artifact of `check_profile.py`,
which rounds the lag $c=\delta h$ to the grid and so over-weights the (P2) term. This is cosmetic (fix F1); the rigorous bound is $\gamma$.

---

## 3. Claim 2 — Theorem 4.3: VALID

* **Equation.** $e^{-nh_0}x_n'+x_n=g_n$ follows from $e^{u_n}\lambda^{-1}=e^{u_n-\ell}$.
* **Regularity.** On $[0,t_1]$ with $t_1<t'$ only finitely many $n$ are active, and at most $2\delta/h_0+1$ at any one time. $\|x\|$ and $\|x'\|\to0$ as in §3.2.
* **Sampling lemma.** The cells tile $\mathbb R$; $|h_0\varphi(u_n)-\int_{C_n}\varphi|\le h_0\int_{C_n}|\varphi'|$; $\|\varphi'\|_1\le2\|F\|\|F'\|$. The terms with $n\le0$
  vanish because all supports lie in $u\le-1+\delta<-h_0$ ($h_0\le\frac12$, $\delta\le\frac1{16}$). On 300 random test functions the worst ratio to the
  bound is $0.317$ (`a4`).
* **Lemma 4.4.** Layer-cake monotonicity of $\rho_\phi$; the two disjoint intervals $[a+c,b]$ and $[-b+c,-a]$; $K=(b-a)^3m^2/4$. For $\psi_4$:
  $|\psi_4'|=\pi\cos^2(\pi w/2)\sin\pi w\ge\pi/4$ on $[\frac16,\frac12]$ (`a1`), so $K_4=\pi^2/1728$. The true value is $\approx1.047$.
* **Constants.** $\psi_4\in C^3$: derivatives 1–3 vanish at $\pm1$ and the 4th jumps (`a1`), so $\tilde\Gamma\in H^2$. The $\tilde\Gamma''$ formula was checked
  by finite differences. $B_0=2.036$, $B_1=9.048$, $B_2=44.40$ are upper bounds for the true suprema over $\delta$ ($1.913$, $7.646$, $38.20$).
  $M_0=9.048$, $M_1=6.979$, $M_2=44.40$ match the stated approximate values (`a4`).
* **Profile bounds and conclusion.** Lemma 3.2 for $f\in\{\Psi,\Psi',\Gamma,\Gamma'\}$ with the dilation identities; $[\cdot]>0$ for $h\in(0,\infty]$. The
  three derivative/size ratios follow, and the choice of $h_0$ gives $\|SF_X\|^2\ge\frac12\|F_X\|^2$, $\|SF_Y\|^2\le\frac{\gamma^2}2\|F_X\|^2$ and
  $\|x(t)\|^2\le\frac54b_0^2\delta\|\psi_4\|^2=\varepsilon^2$.
* **Numerics at the rigorous parameters** (`a4`). For $\gamma=1$: $\delta=4.176\cdot10^{-3}$, $h_0=1.131\cdot10^{-5}$, 739 modes per bump ($\gamma=\frac14$ also
  checked). Over grid phases × 301 lags, including $t_2\ge t'$, the sampled Lipschitz ratio is $0.0108\gamma$. The minimum of $\|SF_X\|/\|F_X\|$ is
  $0.994$, and $\sup\|x\|^2/\varepsilon^2=0.80$. At $h_0=\delta$ the ratio is $0.0283\gamma$. At $h_0=2\delta$ injectivity is lost ($\|SF_X\|=0$ for
  some phase), as the constructor reports.

---

## 4. Claim 3 — Corollary 4.1: VALID

* **Abstract transfer.** $(A'Vx)'=A'Vx'=VM_sx'=V(g-x)$. $V$ is isometric, so (c), injectivity and smallness transfer, and Kirszbraun applies in
  $\mathbb H'$. Rescaling to $L^2(0,\eta)$ ($\lambda_0=\eta e^{-1}$, supports in $u\le\log\eta-1+\delta$) changes nothing else.
* **Properties of the kinetic $A$.** $a=\xi_1/\langle\xi\rangle$ is real with $|a|<1$, so multiplication by $a$ is bounded and self-adjoint on
  $L^2(\mathbb R^3,m\,d\xi)$ for every measurable $m>0$. It is injective because $\{a=0\}=\{\xi_1=0\}$ is null. It is not boundedly invertible
  because $a\to0$ as $\xi_1\to0$, so $0$ is in the essential range. It is indefinite because $a$ takes both signs.
* **The isometry $V$.** $\partial_{\xi_1}a=(1+\xi_2^2+\xi_3^2)/\langle\xi\rangle^3>0$, and $\xi_1\mapsto a$ is a bijection of $(0,\infty)$ onto $(0,1)$. In
  $\langle V\varphi,V\chi\rangle$ the weight cancels identically ($m^{-1/2}m^{-1/2}m=1$). The change of variables was verified to $8.6\cdot10^{-16}$ on a
  $7\times7$ grid of $(\xi_2,\xi_3)$ (`a5`). $aV\varphi=V(s\varphi)$ holds pointwise.
* **Sufficient condition.** Mutual absolute continuity with Lebesgue measure on $(0,\eta)$ is correct. An atom at $0$ would be harmless (restrict
  to $(0,\eta)$).
* **Scope (F6).** The corollary is correct for the multiplication operator $\xi_1/\langle\xi\rangle$ of NZ §4. NZ reach form (1.1) for Boltzmann
  only after further reductions. Whether the operator obtained after those reductions still has a spectral piece unitarily equivalent to $M_s$
  near $0^+$ was not checked. The constructor's ledger wording ("kinetic multiplication operator", "does not concern $B(x,x)$") is accurate; the
  phrase "the kinetic operator itself" in §4.1 should say the same.

---

## 5. Claim 4 — Proposition 4.2: VALID

* **Proof.** NZ Lemma 2.3 needs only $e\in L^2_{loc}$, $Ae\in H^1_{loc}$ and $A$ bounded self-adjoint, which hold for $e=x_1-x_2$. $Q=\langle Ae,e\rangle$ has an
  absolutely continuous representative (NZ prove the identity for a.e. $t',t$), and it vanishes on $[t',\infty)$ because $e=0$ a.e. there.
  $Q'\le-2(1-\gamma)\|e\|^2$ gives $Q(t)\ge Q(t')=0$, while $A\le0$ gives $Q\le0$. So $Q\equiv0$ on $(0,t']$, and then $e=0$ a.e.
* **Class (answer to the task's question).**
  * Operator: $A\le0$ bounded self-adjoint; injectivity is **not** needed.
  * Nonlinearity: any $\mathcal G$ with $\|\mathcal G(x)-\mathcal G(y)\|\le\gamma\|x-y\|$, $\gamma<1$. Neither $\mathcal G(0)=0$ nor smoothness is used, and
    $\gamma<1$ is the only smallness of the constant needed.
  * Solutions: **all** weak $L^2_{loc}$ solutions, with no $L^\infty$ bound and no smallness.
  * $\gamma<1$ is used in the last step; with $\gamma=1$ one only gets $Q\equiv0$.

  The result is elementary: it is NZ step 1 run backward.

---

## 6. Claim 5 — P5.2, Lemma 5.3′, P5.3: VALID WITH FIXES (F2–F4, wording only)

**P5.2** (proved modulo cited theorems). Checked:

* **The space $V$.** $V=\mathrm{Ran}A^{1/2}$ with $\|y\|_V=\|A^{-1/2}y\|$ is a Hilbert space, continuously and densely embedded ($\mathrm{Ran}A$ is dense
  because $\ker A=0$).
* **The form $k$.** $|k|\le(1+\gamma)$, $\mathrm{Re}\,k\ge1-\gamma$ and $|\mathrm{Im}\,k|\le\frac{\gamma}{1-\gamma}\mathrm{Re}\,k$ (all relative to $\|\cdot\|_V^2$).
  Closedness: $\mathrm{Re}\,k+\|\cdot\|^2\simeq\|\cdot\|_V^2$ and $V$ is complete.
* **Cited theorems.** Kato VI.2.1 (first representation theorem) and IX.1.24 (an m-sectorial operator with semi-angle $\theta<\pi/2$ generates
  a holomorphic semigroup in $|\arg\zeta|<\pi/2-\theta$) are used with their exact hypotheses.
* **The solution is variational.** $y=A^{1/2}x\in L^2_{loc}(V)$ because $\|y\|_V=\|x\|$. Also
  $\frac d{dt}\langle y,A^{1/2}w\rangle=\langle(Ax)',w\rangle=-k(y,A^{1/2}w)$, so $y'=-\mathcal Ky\in L^2_{loc}(V')$.
* **Uniqueness and conclusion.** Lions–Magenes gives $W(a,b)\subset C([a,b];\mathbb H)$ and the energy equality for $y-e^{-(\cdot-a)K}y(a)$. The
  semigroup orbit lies in $L^2(V)$ by the energy estimate, so $y$ equals the orbit. The identity theorem on the connected sector and strong
  continuity at $0$ then give $y(a)=0$.

Class: all weak $L^2_{loc}$ solutions. $L$ need not be self-adjoint. No $L^\infty$ bound, smallness or extra regularity is used.

**Lemma 5.3′.** Checked line by line:

* $E'=-2D$.
* $D'=\langle Q'e,e\rangle+2\langle Qe,e'\rangle$ uses $Q=Q^*$; this is where symmetry enters. Then $Qe=-Ae'$.
* Cauchy–Schwarz: $D^2=\langle A^{1/2}e',A^{1/2}e\rangle^2\le\langle Ae',e'\rangle E$. This needs $A\ge0$ and $e'\in\mathbb H$.
* $N'\le-\langle P'e,e\rangle/E\le\|P'\|N/(1-\gamma)$, followed by Gronwall and a continuity argument, giving $E(t')>0$.

This is an instance of the classical Agmon–Nirenberg / Lions–Malgrange criterion for $y=A^{1/2}e$: $y'=-B(t)y$ with
$B=A^{-1/2}(I-P)A^{-1/2}$ self-adjoint and $|\langle B'y,y\rangle|\le\frac{\|P'\|}{1-\gamma}\langle By,y\rangle$, $\|P'\|\in L^1$. The constructor correctly does not
claim novelty.

*Finite-dimensional stiff test* (`a6`; $n=40$, spectrum from $1$ to $6\cdot10^{-6}$, symmetric $P(t)$, $\|P\|\le\frac12$): $E'=-2D$ and the $D'$ formula
hold to finite-difference accuracy ($\le2.3\cdot10^{-4}$ relative), and the bound $N\le N_*$ holds (maximum ratio $1.0000$, attained at $t_0$). A
random non-symmetric run did not violate the bound either. That is uninformative; P5.5 is the real evidence that symmetry or time regularity
is needed.

**P5.3.** Checked: $P=\int_0^1D\mathcal G(x_2+\theta e)d\theta$ is self-adjoint, $\|P\|\le\gamma$, and $\mathcal G(x_1)-\mathcal G(x_2)=Pe$. $P\in C^1([t_0,t'])$ because
$D^2\mathcal G$ is continuous, hence bounded on the compact set $\{x_2(t)+\theta e(t)\}$, and $x_i\in C^1$. Then Lemma 5.3′ is applied on $[t_0,t']$ for
each $t_0$.

**Class of solutions; use of smallness and regularity (the task's question).**

* **Smallness** of solutions is never used, anywhere in §4–§5.
* **Regularity is essential** in Lemma 5.3′ and P5.3. The argument differentiates $D=\langle(I-P)e,e\rangle$, which needs $e\in C^1$ (so that
  $\langle Ae',e'\rangle<\infty$) and $P\in C^1$ with $\int\|P'\|<\infty$. Neither is available a priori for weak $L^2_{loc}$ solutions.
* **When the paper's class is covered.** For $\mathcal G$ satisfying NZ (1.2) ($C^\infty$, $\sup\|D\mathcal G\|\le\frac14$, bounded higher derivatives) with
  symmetric $D\mathcal G$, NZ Theorem 1.3 gives $C^\infty$ regularity for every $L^\infty$ weak $L^2_{loc}$ solution, of any size. So P5.3 does cover the
  paper's class there, exactly as stated inside P5.3.
* **When it is not.** For a $C^2$ gradient $\mathcal G$ without NZ (1.2), only $C^1$ solutions are covered. NZ Remark 1.4 asserts $C^{r-1}$ smoothing
  for $\mathcal G\in C^r$ but gives no proof.
* **The constant.** Using $\sup\|D\mathcal G\|\le\gamma<1$ instead of $\frac14$ inside NZ Theorem 1.3 relies on NZ Remark 1.2 ("essentially no change"),
  which NZ do not prove. With $\gamma\le\frac14$ everything is rigorous.

---

## 7. Claim 6 — P5.1 and P5.5: VALID

**P5.1.** Checked:

* **Reduction to profiles.** Continuity at $0$ gives $\mathcal G(0)=0$. Differentiability gives $\|T_\ell\Gamma-\tilde LT_\ell\Psi\|\to0$ as $\ell\to-\infty$,
  because $\ell(\tau(t))$ covers $(-\infty,-1]$ continuously. $\|\tilde L\|\le\|L\|$, and complexification preserves norms
  ($\|L_{\mathbb C}(x+iy)\|^2=\|Lx\|^2+\|Ly\|^2$).
* **Averaging.** The Bochner identity $\varphi*f=\int\varphi(c)T_cf\,dc$ and the bound by $\eta(\ell+N)$ for $\ell\le-1-N$ hold. The Fejér kernel
  $F_N(\eta)=\frac{2}{\pi N}\frac{\sin^2(N\eta/2)}{\eta^2}$ has mass $1$ and concentrates at $0$. Since $|\hat\Gamma|^2$ and $|\hat\Psi|^2$ are bounded and
  continuous, $|\hat\Gamma(\xi)|\le\|L\|\,|\hat\Psi(\xi)|$ for all $\xi$.
* **Fourier formulas.** The formula for $\hat\psi$ is exact to $10^{-120}$, including at complex points (`a1`). Using $\widehat{e^vf}(\xi)=\hat f(\xi+i)$ and
  $\widehat{f'}=i\zeta\hat f$: $\hat\Gamma(\xi)=\hat\Psi(\xi)-(1+\mu-i\mu\xi)\hat\Psi(\xi+i)$, which matches quadrature to $10^{-33}$ (`a7`).
* **The contradiction.** At $\xi_*=2\pi/\delta$: $\hat\Psi(\xi_*)=0$, while $\hat\Psi(\xi_*+i)\propto\sin(2\pi+i\delta)=i\sinh\delta\ne0$ and $1+\mu-i\mu\xi_*\ne0$.
  Numerically $|\hat\Gamma(k\pi/\delta)|=2.2\cdot10^{-4},\,6.0\cdot10^{-5},\,1.5\cdot10^{-5}$ for $\delta=\frac1{16}$, $k=2,3,5$, while $|\hat\Psi(k\pi/\delta)|\sim10^{-33}$.
* **Scope.** P5.1 transfers to the C4.1 curve: $\mathcal G:=V^*\mathcal G'V$ is differentiable at $0$ and realizes $x$, since $V^*V=I$. As written it does
  **not** cover the sampled curve of T4.3 (F5).

**P5.5.** Checked:

* **Exponents and time change.** $\kappa(1-\beta)=\nu\beta$. The formulas for $\alpha$, $t(\ell)$, $t'=e^{-1}/(\nu\delta_0^2)$ and
  $t'-t(\ell)=\frac{e^{-2\kappa}}{\nu\delta_0^2}e^{\nu\ell}$ are correct (`a7`; sympy returns a Piecewise only for the excluded case $\kappa=\frac12$).
* **Equation.** With $\partial_\ell w=-(1+\kappa\delta w)/\delta$ and $d\ell/dt=-\mu e^{-\ell}$, the identity $U(Ae')+X=\alpha\delta\tilde\Gamma_\delta(w)$ holds for a
  generic $\psi$ (symbolic, `a7`). $P(t)e(t)=g(t)$.
* **Size.** $\|P\|=\delta\|\tilde\Gamma_\delta\|/\|\psi\|\le3.6715\delta<\gamma/4$, using the exact ratio $\|\psi_4'\|/\|\psi_4\|=2\pi/\sqrt7$ (`a1`).
* **Regularity at $t'$.** $\alpha$ decays double-exponentially in $|\ell|$, so $e\in C^1([0,\infty))$.
* **Lipschitz in $\ell$ and Hölder in $t$.** $\frac d{d\ell}T_\ell S_{\delta(\ell)}f=-\delta^{-1}T_\ell S_\delta[f'+\kappa\delta(\frac f2+wf')]$, so $\|dP/d\ell\|\le C_P$ uniformly.
  The three Hölder sub-cases are correct.
* **Numerics** (`a7`; operator norms computed independently, in an orthonormal basis of $\mathrm{span}\{\hat x_1,\hat x_2,k_1,k_2\}$):
  * $\|P\|/\delta=2.586$;
  * $\sup\|P(\ell)-P(\ell')\|/|\ell-\ell'|=10.33$, uniformly for $\ell\in[-120,-1.5]$;
  * the $C^\beta$ quotient is scale-invariant: $0.125$ for $\beta=\frac12$ and $0.1055$ for $\beta=0.8$, at every $\ell$ from $-2$ to $-100$;
  * with exponent $\beta+0.1$ the quotient grows without bound (to $87$ and $25$ at $\ell=-100$).

So ML fails for $P\in C^1([a,b))\cap C^\beta([a,b])$, $\beta<1$, as claimed. The word "sharp" presupposes that ML is true; ML remains [open].

---

## 8. Fixes (all minor, fully specified)

* **F1** (cosmetic; §0 "Numerics" line and the first bullet of §6). Replace "0.137" ($\gamma=1$) by "0.1324". Replace "$\approx2.09\delta$" by
  "$2.09\delta$–$2.12\delta$ ($2.119\delta$ at $\gamma=1$, $2.092\delta$ at $\gamma=\frac14$), attained as $h\to0$".
* **F2** (§0 table rows P5.2 and P5.3; §7 ledger item "Q2 partial").
  * P5.2: "$A\ge0$ bounded self-adjoint **injective**, $\mathcal G=L$ linear with $\|L\|<1$; all weak $L^2_{loc}$ solutions".
  * P5.3: "$A\ge0$ **injective**, $\mathcal G\in C^2$ with $D\mathcal G(z)$ self-adjoint and $\sup\|D\mathcal G\|<1$: backward uniqueness **among $C^1$ solutions**; for
    $\mathcal G$ satisfying NZ (1.2) this covers every $L^\infty$ weak $L^2_{loc}$ solution (NZ Thm 1.3)".
  * The current §7 phrase "$C^2$ gradient $\mathcal G$ with $A\ge0$ gives BU" drops both the injectivity and the solution class.
* **F3** (§5.3, Remark (i)). Replace "$\|P\|\le\gamma$" by "$\|P\|\le\gamma_1$ for some $\gamma_1<1$". Lemma 5.3′ needs a constant $<1$, while Theorem 1
  allows $\gamma=1$. The Householder choice has $\|P\|=\|g\|/\|x\|\approx0.13\gamma$, so it qualifies.
* **F4** (§5.4, "Question for the coordinator"). Replace "it is true for self-adjoint $P$" by "it is true for self-adjoint $P\in C^1([a,b))$ with
  $\int\|P'\|<\infty$ (Lemma 5.3′); self-adjoint BV couplings with jumps are not covered by the written proof".
* **F5** (§5.5 table, row "$\mathcal G\in C^\infty$ with bounded derivatives").
  * "No: not even differentiable at $0$ (P5.1)" is proved for T1, and for C4.1 via $\mathcal G:=V^*\mathcal G'V$, but **not for T4.3**. P5.1's Fourier
    argument uses continuous translations, whereas the sampled curve has only the index shift.
  * Either restrict the row to T1/C4.1, or add a discrete-time Fourier version of P5.1: for some grid phase, a zero of the sampled transform of
    $\Psi$ at which that of $\Gamma$ is nonzero.
  * What the file currently supports for T4.3 is weaker: by P5.3, no $C^2$ gradient $\mathcal G$ realizes the curve.
* **F6** (§4.1, last sentences of the kinetic example). Replace "with the kinetic operator itself" by "with the multiplication operator
  $A=\xi_1/\langle\xi\rangle$ of NZ §4 (form $Aw_z=Q(w,w)$)". Add that the operator in (1.1) after the reductions of [PZ1, Z1] was not checked.

---

## 9. Numerics index (evidence only; outputs in `scratch_audit_B/*.out`)

| Script | What it checks | Result |
|---|---|---|
| `a1_symbolic.py` | Equation $s\partial_tx+x=g$ (generic $\psi$); Lemma 3.2; $R(c)$, $R'(c)$; exact norms for $\psi$ and $\psi_4$; derivatives of $\psi_4$ at $\pm1$; $\hat\psi$ | all exact |
| `a1b_ucoords.py` | (3.2) and $\ell(\tau)=-1-\mu\tau$ at 2000 random points, 40 digits | error $7\cdot10^{-39}$ |
| `a2_T1_numeric.py` | Lemma 3.5 constants; (P1)/(P2) ratios; 240 direct pairs in the original variables vs Lemma 3.3 | (P1) $0.131\gamma$; (P2) $0.227\gamma$; agreement to $10^{-11}$; max ratio $0.1324\gamma$ |
| `a3_T1_supscan.py` | Exact supremum over $h$ of the Lipschitz ratio | $0.132435$ ($\gamma=1$), $0.032692$ ($\gamma=\frac14$), as $h\to0$ |
| `a4_T43.py` | $K_4$, $B_j$, $M_j$; rigorous $\delta,h_0$; sampling lemma; sampled ratio and injectivity margin | ratio $0.0108\gamma$; margin $0.994$; $\sup\|x\|^2/\varepsilon^2=0.8$ |
| `a5_C41_kinetic.py` | Kinetic change of variables; properties of $a$ | error $8.6\cdot10^{-16}$ |
| `a6_logconvex.py` | Lemma 5.3′ chain on stiff finite-dimensional systems | holds; $N/N_*\le1$ |
| `a7_P51_P55.py` | $\hat\Gamma$ formula and its nonvanishing at $k\pi/\delta$; P5.5 formulas (symbolic); $\|P\|/\delta$; Lipschitz in $\ell$; Hölder quotients across scales | all as claimed |
| `a8_misc.py` | $\min\rho/\min(c^2,1)$; the "$\delta\approx0.105$" remark | $1.25$ at $c=1$; $\mathrm{Lip}=0.2277\le\frac14$ at $\delta=0.105$ |
