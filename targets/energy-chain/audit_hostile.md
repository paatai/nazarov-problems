# Hostile audit — energy-chain (W001-Q7): A0 (constructor A, Theorem 1), B1 and B2 (constructor B)

Role: hostile auditor (`ROLES.md`). Audited versions: `constructor_A.md` (md5 `261994e3…`, 2026-12-06 08:33 UTC),
`constructor_B.md` (md5 `66f7edc4…`, 10:03 UTC), `NOTE.md` ledger as of 08:34. Every analytic step below was re-derived by hand.
The algebra was checked with sympy, the constant with exact root isolation plus interval arithmetic, and the inequalities along
trajectories numerically. Numerics are evidence, not proof. Audit scripts live outside the repository (task instruction), see §6.

## Verdicts

| Claim | Statement audited | Verdict |
|---|---|---|
| **A0** | A, Thm 1: unique global $\ell^\infty$ solution, $u_j\ge0$, $\sup_ju_j(t)\le\Lambda(t)\le6.62(1+t)$, $\le1/(1-t)$ for $t<1$, $\Lambda(t)/t\to6.12767$ | **VALID WITH FIXES**: one wording fix (F-A1, §5). The proof has no gap. |
| **B1** | $\sqrt{1+\mathcal S(t)}\le\sqrt{1+\mathcal S(0)}+t$ for nonnegative data with $\mathcal S(0)<\infty$; data in $[0,1]$ $\Rightarrow$ $\sup_ju_j(t)\le1+t$ | **VALID** |
| **B2** | $D^+\Psi\le c_*=1.1218706108\ldots$ for every measurable $f\in[0,1]$ and bounded nonnegative data with $\Psi(0)<\infty$; hence $\Psi(t)\le\Psi(0)+c_*t$; data in $[0,1]$ $\Rightarrow$ $M(t)\le\frac34+\sqrt{\frac9{16}+c_*t}$ and $\mathcal S(t)\le2c_*t+M(t)$ | **VALID**. $c_*$ is certified. Non-blocking edits E1–E6 (§5). |

**No fatal error found.** Here is what I checked for fatality, with the outcome of each:

- The flux identity and the $\Psi$ production identity: exact (sympy residual $0$).
- The supremum over windows: handled correctly. Near-maximal windows are chosen at the **later** time $t+h$, so no attainment and no Danskin-type compactness is needed.
- The $i=0$ window: the forcing enters only through $f\le1$, and through $\max_{f\in[0,1]}f(2A-1)=(2A-1)_+$.
- Infinite windows and infinite energy: never needed. Only finite windows enter, and every window value is $\le0$ for data in $[0,1]$.
- The maximality conditions (i)–(iii): correct, including the right-tail induction.
- $c_*$: exact and certified.
- The pointwise deductions: correct.

The one numerical claim that is wrong is the near-sharpness lower bound in B's N1 and §3.7. It should be about $1.106$, not $1.0526$ (§3.6). This does not affect B2.

## 1. A0 (constructor A, Theorem 1) — line by line

- **Step 1 (local existence).** This is a Picard iteration in $C([0,\tau];\ell^\infty)$ with $\tau=1/(9R)$.
  - $|F_j|\le\max(1+4R^2,8R^2)\le9R^2$, the Lipschitz constant is $8R$, and the contraction factor is $8/9$. ✓
  - Components are integrated one at a time, so only measurability of $f$ is needed. ✓
  - Uniqueness holds in the class "bounded in $\ell^\infty$ on compact subintervals", by Gronwall. The blow-up alternative is correct (restart at $T^*-1/(18R')$). ✓
- **Step 2 (positivity).** $(e^{\int u_{j+1}}u_j)'=e^{\int u_{j+1}}u_{j-1}^2\ge0$; no sign of $u_{j+1}$ is used. ✓
- **Step 3 (weighted energies).** Identity (1.2) checks with sympy residual $0$ for $j\le5$.
  - (1.3) uses $\Pi_m\le\sqrt Y u_m^2$ (since $u_{m+1}\le\sqrt Y$), $fu_0\le\sqrt Y$ and $\sum_{m<j}\theta^{j-m}u_m^2\le E_j$. ✓
  - $Y$ is continuous because $|E_j'|\le2\|u\|+4\|u\|^3$ uniformly in $j$. ✓
- **Step 4 (comparison).** On $[0,t_1]$, $\sqrt Y\le z$ and $E_j\ge0$ give $(E_j-w)'\le2\kappa z(E_j-w)$.
  - Hence $E_j-w\le(E_j(0)-w(0))e^{2\kappa\int z}\le-(z_0^2-Y(0))$: a negative number times a factor $\ge1$.
  - That contradicts the definition of $t_1$. ✓
- **Step 5 (constants), recomputed with 30 digits.**
  - $\arctan\sqrt{10/9}+\frac13=1.14505945086<\pi/2$, and $3\tan(\cdot)=6.61563425$. ✓
  - Over sampled $t$, the explicit choice $\kappa=(3(1+t))^{-2}$ actually gives $\le6.178(1+t)$, so $6.62$ is safe.
  - $2s=\cos2s$ at $s=0.369542566608$, and $\tan(s+\pi/4)/s=6.1276768105$. ✓
  - The lower bound $\Lambda(t)\ge6.1277\,t$ is a property of the bound, not of $u$; it is correctly presented.
- **Bound $1/(1-t)$.** By positivity, $u_j(t)\le u_j(0)+\int_0^tu_{j-1}^2$ (with $f\le1\le\bar M^2$ at $j=0$). Then $G=1+\int\bar M^2$ satisfies $G'\le G^2$, so $G\le1/(1-t)$. ✓
- **Corollaries.** Cor. 1.1 (scaling $v=\lambda u(\lambda\cdot)$ with forcing $\lambda^2f(\lambda\cdot)\in[0,1]$ for $\lambda\le1$) ✓. Cor. 1.2 ✓.
- **Remark.** Near $t=0$, $\Lambda$ has a $\sqrt t$-type defect: $\Lambda(0.01)=1.166$ and $\Lambda(0.1)=1.728$. This is why the $1/(1-t)$ bound is stated separately. Both are superseded by B1, since $1+t\le\min\{\Lambda(t),1/(1-t)\}$.

## 2. B1 — line by line

- **Identity (1.1).** $\frac{d}{dt}\sum_{k=i}^ju_k^2=2u_{i-1}^2u_i-2u_j^2u_{j+1}$, with $u_{-1}^2=f$: sympy residual $0$ for window lengths 1–7. ✓
- **Derivative of the supremum.** B fixes an $\eta$-near-maximal window at the later time $t+h$, with $\eta=h^2$. It bounds the derivative of that one window on $[t,t+h]$ and uses $\mathcal S(t)\ge S_{i,j}(t)$.
  - This is the correct device for the upper Dini derivative of a supremum over an infinite family.
  - Attainment is not needed and generally fails (e.g. $u_k(0)=1-2^{-k}$ gives $\mathcal S(0)=0$, not attained). No Danskin theorem is used, and none would apply.
- **Left-end control.**
  - For $i\ge1$: $u_{i-1}(t+h)^2-1=S_{i-1,j}-S_{i,j}<\eta$.
  - For $i=0$: $u_{-1}^2=f\le1$. Only this bound is used, so the non-Lipschitz feed $\sqrt{f(s)}$ is harmless.
  - In both cases $u_i(t+h)^2\le1+\mathcal S(t+h)$ by the single-site window.
- **Transfer to $s\in[t,t+h]$.** The uniform Lipschitz bound does this; in fact $|u_k'|\le R^2$, and B's $2R^2$ is also fine.
- **Right end and continuity.** The right flux $-2u_j^2u_{j+1}\le0$ is dropped (positivity). Property (a) gives $\limsup_{h\downarrow0}\mathcal S(t+h)\le\mathcal S(t)$. So $D^+\mathcal S\le2\sqrt{1+\mathcal S}$. ✓
- **Square-root step.** $g_\epsilon=\sqrt{\epsilon+1+\mathcal S}$ satisfies (a) with constant $C_1/(2\sqrt\epsilon)$ and $D^+g_\epsilon\le\sqrt{1+\mathcal S}/\sqrt{\epsilon+1+\mathcal S}<1$. I re-proved Lemma D (including the left-limit step at $\tau$ via (a)). Then let $\epsilon\to0$. $\mathcal S\ge u_0^2-1\ge-1$, so the root is real. ✓
- **Deduction.** $u_k^2-1=S_{k,k}\le\mathcal S$. For data in $[0,1]$, $-1\le\mathcal S(0)\le0$, so $M(t)\le1+t$. ✓
- **Infinite windows and infinite energy.** Only finite windows enter. For data in $[0,1]$, every $S_{i,j}(0)\le0$ whatever the total energy, and (a) keeps $\mathcal S(t)$ finite.
  - The general form needs only $\mathcal S(0)<\infty$, which already forces $\|u(0)\|\le\sqrt{1+\mathcal S(0)}$.
  - Global existence for such data is A's Cor. 1.1; B cites only Thm 1 (edit E1).
- **Sharpness.**
  - [numerical] B1 is first-order sharp at $t=0$. Data $(1,0,0,\dots)$ with $f\equiv1$ gives $1+t-M(t)=0.507\,t^2$ at $t=0.01$. Zero data with $f\equiv1$ gives an initial rate of $\sqrt{1+\mathcal S}$ equal to $1.0000$.
  - B's example $(1,\dots,1,m,0,\dots)$ is a correct instantaneous computation. The sentence "pure-excess arguments cannot beat linear growth" is heuristic (edit E6).
- **Side remark.** B1's proof holds verbatim for the truncated chain with closure $u_{N+1}:=u_N$, because the end flux $2u_N^3\ge0$. So the truncated numerics in §4 test B1 exactly, with all windows included.

## 3. B2 — line by line

### 3.1 Production identity (Lemma 3.2)
Sympy residual $0$ for window lengths 1–7, including $j=i$ and the forced end ($x^2=f$):
$$\tfrac{d}{dt}\Psi_{i,j}=x^2(2A-1)-\tfrac12A^2+z\big(B-2B^2+\tfrac12w\big)-\tfrac12\sum_{k=i}^{j-1}(u_k-u_{k+1})^2.$$
The mass identity (1.2) also has residual $0$. ✓

### 3.2 Maximality conditions (Lemma 3.3)
Window differences, computed symbolically:
- $\Psi_{i-1,j}-\Psi_{i,j}=\phi(x)$
- $\Psi_{i,j-1}-\Psi_{i,j}=-B^2+\frac B2+\frac z2$
- $\Psi_{i,j+1}-\Psi_{i,j}=z^2-\frac z2-\frac w2$
- $\Psi_{i,j+2}-\Psi_{i,j}=z^2-\frac z2+w^2-w-\frac{u_{j+3}}2$

From these, (i) and (iii) are immediate.

For (ii), the recursion is correct: if $Q_m>1$ then $Q_{m+1}-1\ge(2Q_m+1)(Q_m-1)\ge3(Q_m-1)$, so $p_{m+1}\ge Q_m\to\infty$. That contradicts the boundedness of the whole state. Hence $Q_1,Q_2\le1$. ✓

Caveat (edit E4): (ii) genuinely uses the infinite right tail. It does not transfer verbatim to a truncated chain near its end, so numerics must use interior windows. B's code and mine both do.

[numerical] I took 200,000 random states and checked all 501,933 exactly maximal windows, ties included. There were 0 violations of (i)–(iii) or of the end bounds in Lemma 3.4, and the maximal production was $1.00000$.

### 3.3 End bounds (Lemma 3.4) and the constant $c_*$
- **Left end.** $L\le(2A-1)_+-A^2/2\le1$, using $x\le1$ from (i), or $f\le1$ when $i=0$. Equality holds only at $x=1$, $A=2$. ✓
- **Right end, $j>i$.** $R\le-z^2+\tfrac12zw(z)$ with $w(z)=\frac12(1+\sqrt{3+2z-4z^2})$ and $z\in[0,1]$. ✓
- **Exact $c_*$.** Put $g(z)=\frac z4(1+\sqrt{3+2z-4z^2})-z^2$. Then $4\sqrt{3+2z-4z^2}\,g'(z)=\sqrt{3+2z-4z^2}\,(1-8z)+3+3z-8z^2$. Squaring gives
  $$-320z^4+240z^3+195z^2-64z-6=0.$$
  - The real roots are $-0.6343$, $-0.0774$, $0.34060$, $1.1211$.
  - The only root in $[0,1]$ is $z^*=0.340603174236212397$, and it solves the unsquared equation.
  - $g'>0$ on $[0,z^*)$ and $g'<0$ on $(z^*,1]$; also $g(0)=0$ and $g(1)=-\frac12$.
  - Hence **$C_R=g(z^*)=0.121870610837415103582\ldots$ and $c_*=1.121870610837415103582\ldots$**. B's $1.121871$ and its crude bound $0.12275$ are both correct.
  - The extremal point is $w(z^*)=1.396823$, with $B=0.732495$ (where $2B^2-B=z^*$).
- **Interval check.** An independent interval branch-and-bound (mpmath `iv`, leftover boxes counted) gives:
  - $\max_{[0,1]}g\le0.1218707108$;
  - the constrained maximum of $R$ over $\{z\le2B^2-B,\ 0\le w\le w(z)\}$ is $\le0.1218707108$.
- **Single-site windows ($j=i$).** I re-checked B's case split.
  - The root of $2A^2-A-0.7007$ is $0.89254<0.893$.
  - $\max(3A-2.5A^2-0.2993)=0.6007$ and $\max(A-2.5A^2+0.7007)=0.8007$.
  - Interval branch-and-bound gives a maximum $\le1+10^{-6}$; the true maximum is $1$, at $A=2$, $z=0$. ✓

### 3.4 Dini step (B §3.5)
This is the same device as in B1, and it is correct.

- **Uniformity in the window.** The constraints involve only the five end values (four if $j=i$) in $[0,R]^5$. Take the closed $2R^2h$-neighbourhoods of the $\eta$-relaxed sets ($\eta=h^2$). They are compact and nested, and their intersection is the exact set. So $\sup(L+R)$ over them tends to the supremum over the exact set, which is $\le c_*$.
- **Forced end.** For $i=0$, replace $L$ by $\max_{f\in[0,1]}[f(2A-1)]-A^2/2$, which is continuous in $A$. So the merely measurable feed $\sqrt{f(s)}$ causes no problem.
- **Remaining steps.** The dissipation term is $\le0$. Property (a) holds with a polynomial $C_1(R)$. Lemma D gives $\Psi(t)\le\Psi(0)+c_*t$. ✓ (B writes this compactly; edit E2.)

### 3.5 Deduction of the pointwise bounds
- $\Psi\ge\Psi_{k,k}\ge\phi(u_k)-M/2$. Taking the supremum over $k$ gives $\Psi\ge M^2-\frac32M$ when $M\ge\frac12$. With $\Psi(0)\le0$ for data in $[0,1]$, this gives $M\le\frac34+\sqrt{\frac9{16}+c_*t}$. ✓
- $u^2-1\le2\phi(u)$, so $S_{i,j}\le2\Psi_{i,j}+u_{j+1}\le2\Psi+M$. ✓
- The corollaries in 3.6 are correct: the crossover with B1 is at $t=1.08339$; the values at $t=5,10,100$ are $3.234$, $4.182$, $11.368$; the scaling corollary and the plateau-length bound hold.

### 3.6 How sharp is $c_*$? [numerical; this corrects B's N1 and §3.7, not B2]
I maximized the **true** production $L+R-D/2$ of one window, subject to **exact** maximality against every other window of a zero-padded state. The solver was SLSQP with analytic Jacobians and about $N^2/2$ inequality constraints, with slack $\ge-10^{-13}$. Best production found, by window length $n$:

| $n$ | 1–3 | 4 | 6 | 10 | 14 | 20 | 40 | 56 | 80 |
|---|---|---|---|---|---|---|---|---|---|
| production | 1.0000 | 0.9259 | 0.9900 | 1.0413 | 1.0615 | 1.0760 | 1.0915 | 1.0956 | **1.0986** |

- The values are identical with the window at $i=0$ and $x=\sqrt f$ free; the optimum has $f=1$. They fit $1.1058-0.57/n$.
- **Optimal shape.** $x=1$, $A\to2$, a linear ramp down to about $0.99$, then $0.969$, $0.910$, and $B=0.746$, $z=0.366$, $w=1.392$.
- **Why it falls short of $c_*$.** $L\to1$ and $R\to0.1207$. But the right-shrink constraints force $u_{j-1}\gtrsim0.91>B$, and the resulting dissipation of about $0.015$ does not vanish as $n\to\infty$.
- **Verification.** I re-verified the $n=80$ state by brute force over all windows: production $1.098641$, and the window is exactly maximal (ties at $7\cdot10^{-15}$).

**Conclusion.** The supremum of the production at maximal windows is about $1.106$. So $c_*=1.12187$ is a valid bound that is never attained and is about 1.5% too large. B's lower value $1.0526$ is superseded by the verified $1.0986$. Refining $c_*$ cannot change the $\sqrt t$ rate, which is consistent with B's heuristic H1.

## 4. Trajectory tests (closure $u_{N+1}:=u_N$) [numerical]
- **Method.**
  - RK4 with $dt=10^{-3}$ ($5\cdot10^{-4}$ in the final checks). $f$ is piecewise constant, aligned with the steps.
  - The chain is long enough that the front never reaches the end.
  - $\mathcal S$ is taken over **all** windows, which is legitimate for this closure (§2). $\Psi$ is taken over interior windows $j\le N-40$.
  - By time-translation, B1 and B2 applied from every start time say that $G(t)=\sqrt{1+\mathcal S(t)}-t$ and $H(t)=\Psi(t)-c_*t$ are **nonincreasing**. That is far stronger than checking from $t=0$ only.
- **Cases (25, plus 300 perturbations).**
  - Data in $[0,1]$: the killer's record data; `101`; zero data; a block of ones with $f=0$ and with $f=1$; random data with bang-bang $f$ (6 runs); random binary data (4 runs).
  - Data outside $[0,1]$: B1-sharp data $(1,\dots,1,m,0,\dots)$ with $m=1.5,3,6$; the §3.6 extremal state with $f=0$ and $f=1$; random data in $[0,3]$ (4 runs).
  - A forced-boundary variant: the extremal window placed at $i=0$ with $\sqrt f\equiv1$, a source that never drains.
  - 300 perturbations of the extremal state with bang-bang $f$.
- **Results.**
  - The largest one-step increment of $G$ is $+1.4\cdot10^{-14}$, i.e. round-off. The rate of $\sqrt{1+\mathcal S}$ reaches $1.0000$ (zero data, $f\equiv1$).
  - The largest one-step increment of $H$ is $-2.6\cdot10^{-5}$. The largest rate of $\Psi$ is $1.0985$, from the extremal state, including the forced-boundary variant; the perturbed states reach $1.0446$.
  - For data in $[0,1]$: $\Psi\le0.6145$ with rate $\le0.6132$, $\mathcal S\le1.4854$, and $M\le1.4461$. All three agree with B's E2/E5 and the killer.
  - Margins of the pointwise bounds: $1+t-M$, $\Lambda(t)-M$ and $\frac1{1-t}-M$ reach $0$ only at $t=0$. On $t\in(0,6]$ over the data-in-$[0,1]$ cases: $(1+t-M)/t^2\ge0.155$, $(\frac1{1-t}-M)/t^2\ge1.50$ and $\Lambda-M\ge0.046$. The B2 bound minus $M$ is $\ge0.4557$.
  - **No inequality is violated.**

## 5. Fixes
**F-A1 (A0, wording; required only for the word "well-posedness").** A's summary table and the ledger say "global well-posedness", but Thm 1 states only existence and uniqueness. Fix: add the following line, which follows from Step 1's estimate and Gronwall:
$$\|u(t)-v(t)\|\le\Big(\|u(0)-v(0)\|+\int_0^t|f-g|\Big)e^{4R_Tt}\quad(t\le T),$$
for two solutions with data $u(0),v(0)$ and forcings $f,g$, where $R_T\ge\sup_{t\le T}\max(\|u(t)\|,\|v(t)\|)$. It comes from $|F_j(u)-F_j(v)|\le4R_T\|u-v\|$, plus $|f-g|$ at $j=0$. Alternatively, replace "well-posedness" by "existence and uniqueness".

**Non-blocking edits for B (none affects validity).**
- **E1.** In §1, global existence for nonnegative data outside $[0,1]$ (the general forms of B1 and B2) is A's **Cor. 1.1**, not Thm 1; say so. For B1, $\mathcal S(0)<\infty$ already implies boundedness. For B2, boundedness is a hypothesis, and it is correctly stated.
- **E2.** In §3.5, write out the compactness step: the four end cases, the nested closed neighbourhoods with their intersection equal to the exact set, and the maximum over $f$ when $i=0$.
- **E3.** In §0 (N1), §3.7, §7 (E3/E4) and §10, replace the lower bound $1.0526$ by $1.0986$ (verified, $n=80$) and add "the supremum is about $1.106$ [numerical]; $c_*$ is not attained".
- **E4.** In Lemma 3.3(ii), state that it uses the infinite right tail and the boundedness of the whole state.
- **E5.** In `code_B/e2_psi_check.py`, the docstring "c* ~ 1.1464" is stale; it should read $1.12187$.
- **E6.** In the B1 "Sharpness" paragraph, tag the conclusion as heuristic, and record that B1 is first-order sharp at $t=0$.

## 6. Reproduction (scripts in `/tmp/energy_chain_hostile_audit/`, kept outside the repository by instruction)
| Script | What it does |
|---|---|
| `sym_identities.py` | sympy residuals of (1.1), (1.2), Lemma 3.2 (window lengths 1–7), A's (1.2) ($j\le5$), and the window differences of Lemma 3.3 |
| `cstar_rigorous.py` | critical polynomial and exact $C_R$, $c_*$ |
| `cstar_bb2.py` | all real roots, sign of $g'$, interval branch-and-bound for $g$, the single-site bound and the constrained right end |
| `lemma_nlp.py` | random check of Lemma 3.3/3.4 at all exactly maximal windows; short-window NLP |
| `nlp_long.py` | long-window NLP with analytic Jacobians; saves `nlp_long_n.npy` |
| `traj_tests.py` | RK4 with closure $u_{N+1}:=u_N$; monotonicity of $G$ and $H$; margins of the pointwise bounds |
| `final_checks.py` | brute-force maximality of the $n=80$ state, the forced-boundary variant, the 300 perturbations, and B1 sharpness at small $t$ |
| `a0_constants.py` | A's constants ($6.61563425$, $6.1276768$, values of $\Lambda$) |
