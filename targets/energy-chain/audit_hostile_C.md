# Hostile audit C — energy-chain (W001-Q7): constructor C, round 3

Role: hostile auditor (`ROLES.md`). Audited version: `constructor_C.md`, md5 `058fe46abb46f401665bd0c962433909` (11:40 UTC; unchanged at
the end of the audit, 11:57 UTC), with code in `code_C/`. I read every step line by line and re-derived it by hand. The algebra was
re-derived independently with sympy (exact). The constants were checked with mpmath and brute force, and the inequalities were tested
along trajectories with my own integrator. That integrator shares no code with `coreC.py` and supports both truncation closures.
The constructor's six scripts were also re-run, from a copy in `/tmp`. Numerics are evidence, not proof. Scripts are in
`/tmp/energy_chain_audit_C/` (§9). I did not read `blind_reconstruction_C.md`.

## Verdicts

| Claim | Statement audited | Verdict |
|---|---|---|
| **C1** | Weighted relative-entropy identity for every $c>0$ and non-increasing summable weights. Each $q_{\theta_k}\ge0$ when $\theta_k\in[\frac12,1]$ | **VALID** |
| **C2** | Any measurable $f\in[0,1]$, data in $[0,1]$. (a) $u_k\le2^{-1/2}+2^{(k+1)/2}$, so $u_0\le3/\sqrt2$. (b) the bound for $k\ge3$. (c) $u_k(t)\le1+1.2\sqrt{k+5}$ for all $t\ge0$. (d) the general $(c,\theta)$ form. Also the localized form C2′ | **VALID** |
| **C3** | $f\equiv c^2$. (a) $W_{1/2}(t)\le W_{1/2}(0)e^{-ct}$, so $\lvert u_j-c\rvert\le\sqrt2m2^{j/2}e^{-ct/2}$. (b) cones. (c) flat-then-halving weight. (d) data in $c+\ell^2$ | **VALID WITH FIXES**: one wording fix (F1). The theorem as written in §4 is correct. |
| **C4** | (a) symmetric two-solution identity. (b) for the same forcing, $\sum2^{-j}(u_j-v_j)^2$ is non-increasing. (c) conditional unweighted contraction. (d) $\sum2^{-k}(u_k')^2$ is non-increasing for constant $f$ | **VALID** |
| **C5** | Dam-regress lemma, and "records are input-driven" ($A\ge U^2/16$) | **VALID** |
| **C6** | No orthant comparison principle in any coordinates $w_j=\phi_j(u_j)$ | **VALID**. A simpler proof is available (edit E4). |
| C7 | Why anchored functionals stop at $\sqrt k$ | Not theorems. The computations are correct, but they are route analyses (edit E5). |
| ML-T | $\sup_{j,s}\int_s^{s+1}u_j^2\le C\Rightarrow u\le\max(2,C+\sqrt C)$ | **VALID** |

**No fatal error found.** These are the places where a fatal error could have hidden, with what I found at each:

1. **Signs of the dissipation terms in every configuration.** We have $q_\theta(x,y)=c(2\theta-1)(x-y)^2+c(1-\theta)(y-c)^2+2(1-\theta)y(x-c)^2$.
   - For $\theta\in[\frac12,1]$, each of the three terms is $\ge0$ for all $x\ge0$, $y\ge0$. The only property of the state used is $u_{k+1}\ge0$ (positivity, A0). No "typical configuration" assumption enters, and the endpoints $\theta=\frac12$ and $\theta=1$ are included.
   - For $\theta<\frac12$ the first term is negative, and the failure really occurs: at $\theta=0.25$, $q<0$ at front tips (§1.5).
2. **Infinite sums when $u$ is only in $\ell^\infty$.** The weights are summable and $u$ is bounded on compacts. So the termwise derivative and the summation by parts are justified exactly as written.
   - There is also an independent proof: the partial-sum identity holds exactly for every $N$, with a remainder $O(\chi_N)$ (§1.3).
   - Measurable $f$ enters only through the $k=0$ term, for a.e. $t$.
3. **C2 from C1.** I re-derived the case analysis and found that $W^*$ is the *exact* threshold of the quadratic bound. The choice of $c$ and $\theta$ is legitimate, and the constants $1.2$, $5$, $6800$, $7190$ all check out with margin.
4. **C3.** The rate is exactly what (2.1) gives, and the cone deduction is exact. The only problem is one sentence in §10, which claims convergence at every site $j<ct/\ln2$. That is not proved (F1).
5. **C4.** The symmetrization is exact. The contraction needs only $u_{k+1}+v_{k+1}\ge0$.
6. **Truncation.** With the closure $u_{N+1}:=u_N$, the truncated chain satisfies the C1 and C4 inequalities **exactly**, with one extra nonpositive term. So truncated numerics test the claims exactly.
   - With the closure $u_{N+1}:=0$, C1 picks up a term that can be positive, and C3 fails badly (§7).

## 1. C1 — line by line

### 1.1 Elementary identities
I checked (1.1)–(1.5) and the expansion of $q_\theta$ with sympy (`s1_sympy.py`): residual $0$ for each.
- (1.2): $\mu_{k-1}-\mu_k+\frac12(u_{k-1}-u_k)^2=u_{k-1}^2-u_ku_{k+1}$. For $k=0$ it holds with $u_{-1}=\sqrt f$, i.e. it reproduces $u_0'=f-u_0u_1$.
- (1.3) = $2(u_k-c)u_k'$, rewritten with (1.1) and (1.2). ✓
- (1.4): $\Phi_k+c^3=a_k(ca_k+2ca_{k+1}+2a_ka_{k+1})$. ✓
- (1.5): $\Phi_{-1}+c^3-c(\sqrt f-u_0)^2=2a_0(f-c^2)-ca_0^2$. ✓ The final form contains only $f$, so $\sqrt f$ is notation only.

### 1.2 The proof as written
- **Termwise derivative.** On $[0,T]$ we have $0\le u_k\le R$. Since both terms of $u_k'$ are nonnegative, $|u_k'|\le\max(1,R^2)$. Hence $\sum_k\chi_k\sup_t|(a_k^2)'|<\infty$.
  - $W_\chi$ is therefore Lipschitz, and $W_\chi(t)-W_\chi(s)=\int_s^t\sum_k\chi_k(a_k^2)'$ by Fubini.
  - The derivative is taken at every $t$ where $u_0'=f-u_0u_1$, which holds a.e.; $u_k\in C^1$ for $k\ge1$. ✓
- **Summation by parts.** $|\Phi_k|\le2R^3+3cR^2$, so every series converges absolutely and $\chi_k\Phi_k\to0$. Also $\sum_k(\chi_k-\chi_{k+1})=\chi_0$, because $\chi_k\to0$. ✓
- **Dissipation split and collection.** $(\chi_k-\chi_{k+1})=\chi_k(1-\theta_k)$ and $\chi_{k+1}=\chi_k\theta_k$. The bracket equals $cx^2+2c(1-2\theta)xy+c\theta y^2+2(1-\theta)x^2y=q_\theta$. ✓

### 1.3 Independent check: exact partial-sum identity (`s1_sympy.py`)
For a chain $0..N$ ($N=6$) with symbolic weights $\chi_0,\dots,\chi_N$ and a **free** right neighbour $u_{N+1}$:
$$\frac{d}{dt}\sum_{k\le N}\chi_ka_k^2=\chi_0\big[2a_0(f-c^2)-ca_0^2\big]-\sum_{k<N}\chi_kq_{\theta_k}(u_k,u_{k+1})-\chi_N\tilde\Phi_N(u_N,u_{N+1})$$
has residual $0$.
- Since $|\tilde\Phi_N|\le(R+c)^2(5c+2R)$, the remainder is $O(\chi_N)$ uniformly on $[0,T]$. This gives C1 again, without summation by parts on infinite series.
- The same computation gives (2.1). Its partial-sum remainder is $-2^{-N}(u_N-c)(u_{N+1}-c)(u_N+c)$.
- C1 is also correct for weights with ratios below $\frac12$: the identity still holds, and only the sign of $q$ is lost (Remark ✓).

### 1.4 Trajectory checks
I ran 288 runs:
- levels $c\in\{0.3,2^{-1/2},1,1.3\}$;
- weights: geometric with $\theta\in\{0.5,0.55,0.75,0.95\}$, flat-then-halving, and random ratios in $[\frac12,1]$;
- data: zero, killer record, random, alternating;
- forcing: constant, bang-bang, and greedy feedback.

The maximum relative error between finite differences and the formula, closure term included, is $1.05\cdot10^{-4}$. This is discretization error: at fixed data, refining the snapshot spacing $h$ through $0.01, 0.005, 0.0025, 0.001$ gives errors $5.3\cdot10^{-5}$, $1.3\cdot10^{-5}$, $3.3\cdot10^{-6}$, $5.3\cdot10^{-7}$, i.e. order $h^2$.

### 1.5 Power check: outside the hypotheses the tests do fail
Take $f\equiv1$, zero data, and the weight $\theta^k$. The quantity $\max_tW_\theta e^{\kappa t}/W_\theta(0)$ is:

| $\theta$ | 0.5 | 0.45 | 0.35 | 0.25 |
|---|---|---|---|---|
| $\max_tW_\theta e^{\kappa t}/W_\theta(0)$ | 1 | 1.13 | 3.70 | $2.1\cdot10^4$ |

At $\theta=0.25$, $\min q=-0.067$. This occurs at front tips, as predicted: $q_\theta(x,0)<0$ iff $x^2>c^2\frac{1-\theta}{1-2\theta}=1.5c^2$, and the overshoot is $1.4$.

## 2. C2 — line by line

### 2.1 Part (d)
- **The differential inequality.** Use $\chi_0=1$, $q_\theta\ge c(1-\theta)a_{k+1}^2$ and $\sum_k\theta^ka_{k+1}^2=(W-a_0^2)/\theta$. These give $\dot W\le-\kappa W+2|a_0|F-(c-\kappa)a_0^2$, where $\kappa=c(1-\theta)/\theta\in(0,c]$. ✓
- **Maximizing over $\alpha=|a_0|\in[0,\sqrt W]$.** Both cases are correct.
  - For $\theta\le\frac23$: $\kappa\ge c-\kappa$, so $\alpha^*<\sqrt W$ forces $W>F^2/(c-\kappa)^2\ge F^2/(\kappa(c-\kappa))$.
  - For $\theta>\frac23$: $W^*\ge4F^2/c^2$ by AM–GM.
  - The degenerate cases $F=0$ and $\theta=\frac12$ (where the bound is linear in $\alpha$) are covered.
- **Numerical check.** I drew 400,000 random $(c,\theta,F)$ with $W>W^*$. The maximum of the right side is $-3\cdot10^{-17}<0$.
  - Bisection on 2,000 random sets shows that $W^*$ *is* the exact threshold (ratio $1.0000$), so nothing is lost in this step.
- **From the inequality to the bound.** Absolute continuity plus a first-exit argument give $W(t)\le\max\{W(0),W^*\}$. ✓ Then $\theta^ka_k^2\le W$. ✓

### 2.2 Parts (a)–(c)
- **(a)** Take $c=2^{-1/2}$ and $\theta=\frac12$.
  - Data in $[0,1]$ give $m\le\max(c,1-c)=c$. Also $F\le\frac12$, $W(0)\le2m^2\le1$ and $W^*=4F^2/c^2\le2$.
  - Hence $|u_k-c|\le2^{(k+1)/2}$. The values $2.1213$, $2.7071$, $3.5355$ are below $3.6833$, $3.9394$, $4.1749$. ✓
- **(b)** Take $\theta=\frac k{k+1}\ge\frac34>\frac23$.
  - sympy gives $W^*=\frac{k^2}{2(k-1)}=\frac{\theta^2}{2(1-\theta)(2\theta-1)}$. ✓
  - $W(0)\le\frac{k+1}2\le W^*$, because $(k+1)(k-1)\le k^2$. ✓
  - $\theta^{-k}=(1+\frac1k)^k<e$. ✓ The step $\theta^2<1$ is wasteful but correct.
- **(c)** $(k+5)(k-1)-(k+1)^2=2k-6\ge0$ iff $k\ge3$. ✓ Also $\sqrt{e/2}=1.16582<1.2$ and $2^{-1/2}<1$.
  - Brute force over $k\in[3,2\cdot10^6]$: the e-approximated bound stays below $1+1.2\sqrt{k+5}$, with the smallest margin $0.390$ at $k=3$.
  - The largest $k$ with $1+1.2\sqrt{k+5}\le100$ is $6801$. The claim says $6800$. ✓

### 2.3 The table of optimized bounds [numerical]
I reproduced it by re-running C's `c05` on a copy: $2.424$, $2.718$, $3.505$, $4.521$, $12.446$, $37.738$, and $k\le7190$.

A finer optimization (c on a 381-point grid, and $\theta$ including $1-\theta$ down to $10^{-7}$) gives $2.4156$, $2.7086$, $3.4927$, $4.5052$, $12.4022$, $37.6038$, and $k\le7244$. All of these are below C's values, so C's grid values are valid, slightly conservative, upper bounds. The optimum is at $c\approx2^{-1/2}$, which minimizes $F=\max(c^2,1-c^2)$.

### 2.4 C2′
- **Rescaling.** $v_i(\tau)=Q^{-1}u_{p+i}(\tau/Q)$ gives $dv_i/d\tau=Q^{-2}u_{p+i}'=v_{i-1}^2-v_iv_{i+1}$. ✓
  - The new forcing is $v_{-1}^2\in[0,1]$ on $[0,QT]$.
  - The data lie in $[0,1/Q]\subset[0,1]$; this is exactly where $Q\ge1$ is used.
- **Finite time window.** Only the forcing on $[0,QT]$ matters: extend it by $0$ and use uniqueness (A0).
- **The "wake" consequence.** ✓ The anchor $p=0$ is just (c) itself, which gives $j\ge k+1$.
- **Wording.** The summary table says "at distance $k$". The proof gives the bound $Q(1+1.2\sqrt{k+5})$ at distance $k+1$. The table's statement is weaker and still true (E2).

### 2.5 Numerics
- **Adversarial forcing.** I used greedy feedback $f=\mathbf 1_{u_0>c}$, which maximizes the source $2a_0(f-c^2)$, its reverse, and random bang-bang forcing, over 6 data families (including the killer record), $c\in\{0.4,2^{-1/2},0.9,1\}$ and $\theta\in\{0.5,\dots,0.9\}$.
  - $\sup_tW/\max\{W(0),W^*\}\le0.988$.
  - The site-wise ratio $\le0.50$.
- **Largest small-site values.** A search over 1,500 runs found $\max u_0,u_1,u_2=1.3397$, $1.3815$, $1.4011$, against the bounds $2.12$, $2.42$, $2.71$.
- **C2′.** Ratio $\le0.35$.

## 3. C3 — line by line
- **(a)** With $f=c^2$, (2.1) gives $\dot W_{1/2}=-\sum2^{-k}(c+u_{k+1})a_k^2\le-cW_{1/2}$. Then $W(0)\le2m^2$. ✓
  - The rate $c$ is a **lower** bound on the decay rate. The observed mean rate over $[0,25]$ is $\ge1.20c$ in every run (zero data, $c=1$: $1.33c$, close to the ahead-of-front value $2\ln2\cdot c$); near equilibrium the coefficient is $c+u_{k+1}\approx2c$. "Decays like $e^{-ct}$" should read "at least like" (E7).
- **(b)** The statement in §4 is exact.
  - For $j\le ct/\ln2$: $|u_j-c|\le\sqrt2m$, i.e. bounded, with no decay.
  - For $j\le vt$ with $v<c/\ln2$: decay at rate $(c-v\ln2)/2$.
  - Cone-speed optimality: with $s=1/\theta$, the speed is $c(s-1)/\ln s$. Since $\ln s\ge1-1/s$, this is increasing in $s$, i.e. decreasing in $\theta$. So the maximum over $[\frac12,1)$ is $c/\ln2$, at $\theta=\frac12$. ✓
- **(c)** The ratios are $1$ or $\frac12$, and $\chi_0=1$. $W_\chi(0)\le(K+2)m^2$, and $9799$ is correct. ✓
- **(d)** All four bullets are correct.
  - $V(t)\le V(0)$ follows by letting $K\to\infty$ in $\sum_{k\le K}a_k^2\le W_{\chi^{(K)}}$.
  - The dissipation integral follows by monotone convergence.
  - $g$ is uniformly Lipschitz on $[0,\infty)$ because $V(t)\le V(0)$ bounds $u$. Then $a_j^2\le(j+1)g$ by Cauchy–Schwarz, so $a_j\to0$.
  - For non-constant $f$: $2a_0F-ca_0^2\le F^2/c$.
- **Numerics.**
  - $\max_tW_\theta e^{\kappa t}/W_\theta(0)=1.000000$ over 54 runs.
  - The flat-then-halving functional never increases.
  - For data $c+$ finite perturbation, $V$ is non-increasing and $\sup|u-c|\le\sqrt{V(0)}$, for $c=1$, $0.6$, $0.2$.
- **F1 (required).** In §10 ("What is now proved"), the sentence "With constant forcing, solutions relax exponentially for $j<ct/\ln2$" is **not proved** near the edge $j\approx ct/\ln2$, where only $|u_j-c|\le\sqrt2m$ holds. The same applies to any paraphrase such as "exponential convergence to $c$ at sites $j<ct/\ln2$".
  - Replace it by: "uniformly exponential convergence on every cone $j\le vt$ with $v<c/\ln2$; $|u_j(t)-c|\le\sqrt2m$ for $j\le ct/\ln2$."
  - [numerical] In fact much more seems true. For zero data and $f\equiv1$, $|u_j-1|=1.5\cdot10^{-11}$ at $j=1.6t$, $t=120$, so the wake behind the speed-2 front relaxes fast. That is evidence only.

## 4. C4 — line by line
- **(a)** $u_k'-v_k'=2\sigma_{k-1}e_{k-1}-u_{k+1}e_k-v_ke_{k+1}$. The $u\leftrightarrow v$ average is exact, because the antisymmetric part $\sum\chi_k(e_k^2e_{k+1}-e_{k+1}e_k^2)$ vanishes termwise. ✓
  - sympy partial-sum check: residual equals the remainder $-\chi_Ne_N(u_Nu_{N+1}-v_Nv_{N+1})=O(\chi_N)$.
- **(b)** With $\theta\equiv\frac12$, the cross term vanishes. ✓ Monotonicity needs only $u_{k+1}+v_{k+1}\ge0$. The file states this for *any* common forcing $f$, which is more than "$f\equiv c^2$". That is still valid.
  - For different forcings, state the integrated form $\|e(t)\|\le\|e(0)\|+\int_0^t|f-g|$, via $\sqrt{\|e\|^2+\epsilon}$ (E6).
- **(c)** I recomputed the coefficients:
  - $e_0^2$: $\frac{\sigma_0}2-\sigma_1$;
  - $e_k^2$ for $1\le k<K$: $\frac{\sigma_k+\sigma_{k-1}}2-\sigma_{k+1}$;
  - $e_K^2$: $\frac{\sigma_{K-1}}2-\sigma_{K+1}$, which is $\le0$ by the hypothesis.

  This is a correct implication. Its hypothesis is dynamic, so the statement is conditional. Random test of the quadratic form (20,000 draws): maximum $-2.9\cdot10^{-3}$. $Q_u=Q_v$ holds termwise. ✓
- **(d)** Take $v=u(\cdot+h)$, the same constant forcing, and let $h\to0$ by dominated convergence. ✓ The direct sympy check leaves only the remainder $-2^{1-N}u_Nw_Nw_{N+1}$.
- **Numerics.** 60 runs with common forcing (constant, bang-bang, random): the largest one-step increment of $E$ is $-2.4\cdot10^{-19}$, and finite differences match the formula to $3.9\cdot10^{-5}$. The functional of (d) never increases.

## 5. C5 — line by line
- **Steps 1–4.** $\tau\ge V/(2W^2)$. Then $\int u_mu_{m+1}\le W^2\tau-V/2$, which gives $\int u_{m+1}<2W^2\tau/V$. Next $X+\frac{2W^2\tau}VY\ge\frac{V^2\tau}4$, and finally $X>V^2\tau/8\ge V^3/(16W^2)$. ✓
- **The last-crossing time $s_0$.** It exists because $u_m(0)\le1<V/2$ and the crossing set is closed.
- **Records.** $\tau\ge U/(2A)$ and $U+2A\tau\ge U^2\tau/4$ give $2A\ge U^2/4-U/\tau\ge U^2/4-2A$, so $A\ge U^2/16$. ✓
- **Numerics.** I took $f\equiv W^2$ with $W\in\{1.5,2,3,5\}$. This deliberately leaves $f\le1$ so that $V>2$ can occur; the proof uses only $u_{m-1}\le W$ and $u_m(0)\le1$.
  - 24,766 triples (site, time, $V$): 0 violations, smallest slack factor $5.5$.
  - 7,728 records: $\min A/(U^2/16)=11.9$.

## 6. C6, C7, ML-T
- **C6.** The proof is correct. A cleaner version exists (E4).
  - An orthant order in $w=\phi(u)$, with each $\phi_j$ strictly monotone, is an orthant order in $u$ with some signs flipped. So $C^1$ is not needed, and neither is the Jacobian form, which needs $\phi_j'(u_j)\ne0$.
  - Direct argument: perturb data coordinate $j\ge1$ upward, at a state with $u_{j-1}(0)>0$.
    - Then $e_{j+1}'(0)=(u_j+\tilde u_j)(u_j-\tilde u_j)>0$, which forces $\epsilon_{j+1}=\epsilon_j$.
    - And $e_{j-1}'(0)=-u_{j-1}(u_j-\tilde u_j)<0$, which forces $\epsilon_{j-1}=-\epsilon_j$.
    - Applying both at $j$ and at $j+1$ gives a contradiction.
- **C7.** Each computation is correct:
  - the Bessel kernel $e^{-at}2^{m/2}J_m(2\sqrt2at)$ of the bi-infinite linearization;
  - the ratio $4\theta/\sqrt{1-\theta}\ge2\sqrt2$;
  - $\theta\ge0.343$, giving speed $\le1.79c$.

  But (b)–(e) are statements about particular proof schemes, not theorems. For example, (b)'s "limit of the method" applies only to deductions of the form $|u_k-c|^2\le\sup_tW_\chi/\chi_k$ with $\sup_tW_\chi$ bounded by its initial value or by $W^*$. Tag them as heuristic or [failed] (E5).
- **ML-T.** For $t\ge1$, pick $s\in[t-1,t]$ with $u_j(s)\le\sqrt C$; then $u_j(t)\le\sqrt C+C$. For $j=0$ the input is $\le1$, so $u_0\le\sqrt C+1\le\max(2,C+\sqrt C)$. For $t<1$, the bound is $1+C\le\max(2,C+\sqrt C)$. ✓

## 7. Truncation effects (closure $u_{N+1}:=u_N$ versus $u_{N+1}:=0$)
Exact sympy closure terms:

| Identity | $u_{N+1}:=u_N$ | $u_{N+1}:=0$ |
|---|---|---|
| C1, $\frac{d}{dt}\sum_{k\le N}\chi_ka_k^2$ | $-\chi_N(c+2u_N)(u_N-c)^2\le0$ | $+c\chi_N(u_N^2-c^2)$, which **can be $>0$** |
| C4, $\frac12\frac{d}{dt}\sum\chi_ke_k^2$ | $-\chi_N(u_N+v_N)e_N^2\le0$ | $0$ |

So with the copy closure, which is the one `coreC.py` uses, every inequality of C1–C4 holds exactly on the truncated chain with sums over **all** sites. Stopping the sums 60–80 sites before the end is unnecessary, but harmless.

With the zero closure, take $f\equiv1$ and zero data:
- $N=30$: $\max_tW_{1/2}e^t/W(0)=8\cdot10^{18}$, and $u_{N-1}(60)=9.44$, a fake growth (as the killer warned).
- $N=60$: the same ratio is $4.8\cdot10^9$, and $u_{N-1}(60)=7.71$.
- The copy closure gives ratio $1$ and $\sup u=1.418$.

## 8. Fixes and edits
**F1 (C3, required, wording).** In §10, replace "solutions relax exponentially for $j<ct/\ln2$" by "uniformly exponential convergence on every cone $j\le vt$, $v<c/\ln2$; $|u_j-c|\le\sqrt2m$ for $j\le ct/\ln2$". The ledger entry must carry the same cone qualifier. The current wording of C-T3 ("cones slower than $c/\ln2$") is correct.

Non-blocking edits (none affects validity):
- **E1.** In the C1 proof, optionally add the exact partial-sum identity of §1.3. It makes the passage $N\to\infty$ immediate (remainder $\le\chi_N(R+c)^2(5c+2R)$), and it records the closure terms of §7.
- **E2.** In the C2′ summary row, write "distance $k+1$", or keep "distance $k$" and note that it is weaker than what is proved.
- **E3.** In C3(d) and C4(c), data in $c+\ell^2$ may exceed $1$. Cite A's Cor. 1.1 (scaling) for global existence and for boundedness on compacts.
- **E4.** In C6, use the direct one-coordinate argument of §6. Drop $C^1$ and the Jacobian form, which requires $\phi_j'\ne0$.
- **E5.** In C7, retag (b)–(e) as heuristic or [failed] route analyses, not [proved].
- **E6.** In C4(b) with different forcings, state the integrated form $\|e(t)\|\le\|e(0)\|+\int_0^t|f-g|$.
- **E7.** In C3(a), "decays like $e^{-ct}$" should read "decays at least like $e^{-ct}$".

## 9. Reproduction (`/tmp/energy_chain_audit_C/`, outside the repository by instruction)
| Script | What it does |
|---|---|
| `s1_sympy.py` | (1.1)–(1.5), $q_\theta$, C1 and (2.1) as partial-sum identities with a free $u_{N+1}$ and both closures, C4(a)(b)(d), the $\theta=1$ identity |
| `s2_constants.py` | C2(d) case analysis (random tests and exact threshold), constants of (a)–(c), $6801$/$9799$, re-optimized table and $7244$, C3(b) cone speed |
| `core.py` | independent numba RK4 with closure copy or zero, open-loop or feedback forcing |
| `t1_C1_C2_C3.py` | C1 finite differences (288 runs), C2(d) under adversarial forcing, C3(a)(c) |
| `t2_C4_trunc.py` | C4(b), C4(d), C3(d), truncation effects, cone versus strip behind the front |
| `t3_C5_C4c_C2loc.py` | C5 and records, C4(c) quadratic form, C2′, small-site adversarial search |
| `t4_power.py` | order-$h^2$ finite-difference convergence; failure for $\theta<\frac12$ |
| `code_C_copy/` | C's c01–c06 re-run unchanged. Outputs match §8 of `constructor_C.md`: front $1.40068$, excess $0$, $5.46\cdot10^{-2}$, $-9.59\cdot10^{-2}$, sympy residuals $0$, the c04/c05 tables, $7190$, $9799$ |
