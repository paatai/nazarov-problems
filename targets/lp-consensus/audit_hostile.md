# Hostile audit — target lp-consensus, `constructor_A.md` (Theorems A and B)

Role: hostile auditor (first audit of constructor A). Author: Paata Ivanisvili. Date: 2026-12-06.
Version audited: `constructor_A.md` as of 2026-12-06 06:59 (39 097 bytes, §§0–5) with `code_A/` (`sims.py`, `check_constants.py`,
`check_L2.py`). Source checked: `data/src/P142/main.tex`, lines 200–262 (model, $\tau_p$, energy), 286–306 (Thm 1.1), 646 (continuous
time), 710–732 (monotonicity), 2634–2640 (Question 6.1). My own code and logs: `scratch_audit/` (listed in §6).

## Verdicts

| Claim | Verdict |
|---|---|
| **Theorem A** (L1; star $K_{1,n}$, $f_0=\mathbb 1_\ell$, $n\ge1000$; versions (i) $\epsilon=\frac14$, $p_2=1+c\ln n$, $c\ge1/\ln3$ and (ii) $p_2=3$, $\epsilon=\frac1{2\sqrt n}$; $\mathbb E\tau_2\le1.0002N$, $\mathbb E\tau_{p_2}\ge0.1N\ln n$) | **VALID** |
| **Theorem B** (L2; broom, $(p_1,p_2,\epsilon)=(2,3,\frac14)$, $n\ge4\cdot10^{10}$; $\mathbb E\tau_2(\frac14)\le N(\ln n+3)$, $\mathbb E\tau_3(\frac14)\ge0.0038N\sqrt n$) | **VALID WITH FIXES**: one minor fix, F1 (§4). The sentence in §3.5 asserting that the constants are "decreasing in $n$" is false as written, because of ceiling and floor jumps; explicit monotone majorants, given in F1, repair it. No constant changes. |

**No fatal error found.** I re-derived every probability estimate, every $p$-mean value, and every comparison or monotonicity step
in both proofs. I recomputed all explicit constants in 40-digit arithmetic. I tested the mechanisms with an independent simulator,
validated step for step against a general-graph simulator. Consequences of both theorems:
* **Question 6.1 has a negative answer** (Theorem A).
* **For the fixed triple $(2,3,\frac14)$, no constant exists** (Theorem B), with ratio $\ge0.0038\sqrt n/(\ln n+3)$.

Per `ROLES.md` neither claim is **[proved]** until a blind reconstruction also returns VALID. Suggested ledger tag meanwhile:
*[hostile audit: A VALID, B VALID WITH FIXES (F1); reconstruction pending]*.

---

## 1. Model check against the source (all items match)

* **Update rule** (eq. `eq:pdef`, lines 213–221). At each step $t\ge1$ a vertex $v_t$ is chosen uniformly from **all of $V$**, and
  $f_t(v_t)=\arg\min_y\sum_{w\sim v_t}|f_{t-1}(w)-y|^p$; every other vertex keeps its value. The minimizer is unique because $|x|^p$ is
  strictly convex (line 221), so there are **no ties**. Choices are independent across steps. The source states this only implicitly
  ("choosing uniformly a vertex $v_t\in V$ at each step"), but its continuous-time translation (line 646) requires it. Constructor §1
  matches.
* **Local rules that both proofs rely on.** A degree-1 vertex copies its neighbour. A degree-2 vertex takes the midpoint of its two
  neighbours, **for every $p$** (Lemma 2.1(d); the source notes the same for cycles, line 1526). So the broom's handle evolves by the
  same rule for $p=2$ and $p=3$; only the hub, and the star's centre, depend on $p$. The hub's update is the $p$-mean of all its $n+1$
  neighbours (the bristles and $z_1$), weighted by multiplicity. The constructor uses exactly this.
* **Consensus time** (lines 251–256): $\tau_p(\epsilon)=\min\{t\ge0:\mathrm{osc}(f_t)\le\epsilon\}$, measured in single-vertex
  updates. The non-strict "$\le\epsilon$" is respected everywhere:
  * the star lower bound uses $\mathrm{osc}\ge v_1>\epsilon$ (strict);
  * the broom lower bound uses $\mathrm{osc}>\frac14+\eta-\eta$;
  * the upper bounds use $\mathrm{osc}\le\epsilon$.
* **Profiles and graphs.** The source's standing class is $f_0:V\to[0,1]$ (lines 201, 292). Both examples are $\{0,1\}$-valued.
  The star and the broom are finite, simple and connected.
* **Question 6.1** (lines 2636–2640). The constant $C$ must be absolute: uniform over $n$, $G$, $f_0$, $\epsilon$ and $p_1<p_2$. The
  comparison is made for each initial profile separately. So letting $p_2$ or $\epsilon$ depend on $n$ (Theorem A) is admissible;
  Theorem B even fixes all three parameters. The direction is also right: the counterexamples make $\mathbb E\tau_{p_2}$ much larger
  than $\mathbb E\tau_{p_1}$ for $p_1<p_2$.
* **Time units.** Ratios are the same in discrete and continuous time. The constructor's Wald argument is correct: the number of steps
  is independent of the exponential inter-ring times.

## 2. Theorem A — line-by-line

| Item | Status | What I checked |
|---|---|---|
| Lemma 2.1 (a)–(g) | correct | Re-derived each part. The closed forms (e) and (f) match a numerical $p$-mean to $3\cdot10^{-16}$ on 2000 random instances ($p\in(1.05,11.05)$). Nit: the second formula in (e) uses an affine map with slope $1-c$, so it needs $c<1$; $c=1$ is trivial. |
| Lemma 2.2, 2.3, Prop. 2.4 | correct | Energy on the star: a leaf update removes the term $\lvert f(u)-f(o)\rvert^p$, and a centre update minimizes over the centre value. Hence $\mathbb E[\mathcal E_t\mid\mathcal F_{t-1}]\le q\mathcal E_{t-1}$ and $\mathrm{osc}\le2\mathcal E^{1/p}$. The summation is right: $\ln(1/q)\ge1/N$, $t_0\le N\ln B+1$, and the tail is $\le N$. |
| Lemma 2.5 | correct | Restricted to choices of $o$ or $\ell$, the steps are fair coin flips, so $P(A)=\frac12$ and $P(K\ge j)=2^{-j}$. The induction $v_1\le c_j\le1-(1-v_1)^j$ also has **0 violations in 1200 simulated star runs** ($n\in\{50,1000\}$, $p\in\{2,3,7.29\}$). The caveat that the centre can fall below $v_1$ after $\sigma_\ell$ is correct, and that range is never used. |
| Prop. 2.6 ($p=2$ upper bound) | correct | At $\sigma_\ell$ all values lie in $[0,1-(1-\frac1n)^K]\subseteq[0,K/n]$. The restart at $\sigma_\ell$ is justified by the strong Markov property, with $\mathcal E_2(f_{\sigma_\ell})\le1$. Also $\mathbb E\sigma_\ell=N$ and $P(K>\epsilon n)=2^{-\lfloor\epsilon n\rfloor-1}\le2^{-\epsilon n}$. |
| Lemma 2.7 (two frozen groups) | correct | Every leaf in $J$ last copied the centre at some time $r-1\in[\sigma_o,\sigma_\ell)$, so its value is $\ge v_1$. $\ell$ copies $f_{\sigma_\ell-1}(o)\ge v_1$, because $\sigma_\ell-1\ge\sigma_o$ on $A$. Leaves in $Z$ hold 0. Both groups stay frozen until refreshed. |
| Lemma 2.8 | correct | $\mathbb E[X(X-1)]=s(s-1)(1-\frac2N)^j\le s^2q^{2j}$, so $\mathrm{Var}X\le\mathbb EX$, and Chebyshev gives $P(X=0)\le1/\mathbb EX$. |
| Lemma 2.9 | correct | Union bound inside $\sum_jP(\min>j)$; $\ln(1/q)\le1/n$; the geometric sum is $\le n(me^{1/n}-1)$; terms with $j\le J_0$ are nonnegative; $e^{1/n}\le1+\frac1n+\frac1{n^2}$. |
| Lemma 2.10 | correct | $A\in\mathcal F_{\sigma_o}$ and $(w_j)$ is independent of $\mathcal F_{\sigma_o}$, so the factor $\frac12$ is exact. $\lvert Z\rvert=Y_{\Lambda-1}$. The event $G$ uses only that $Y_j$ is monotone in $j$ plus a union bound, so no independence between $\Lambda$ and $Y$ is needed. Chebyshev constants re-derived: $n-h=\mathbb EY_{k_1}+\frac{n-1}2(1-q^{k_1})$. |
| Prop. 2.11 | correct | All numeric steps re-derived. In mpmath at $n=1000$: $\Pi=0.50017$, exact bound $/(N\ln n)=0.10519$, simplified bound $0.10466\ge0.1$. The "margin increases" step is valid: the derivative of $0.1489n\ln n-0.99456n-0.1\ln n$ is positive for $\ln n>5.7$. The $\liminf\ge\frac12$ argument (let $\alpha\downarrow0$, $\beta\uparrow\infty$) is fine. |
| §2.6 (i) | correct | $p_2=1+c\ln n>2$. $(n-1)^{1/(c\ln n)}<e^{1/c}\le3$, so $v_1>\frac14$. This holds even at the borderline $c=1/\ln3$, where the margin is $v_1-\frac14=3.0\cdot10^{-5}$ at $n=10^3$ and $1.8\cdot10^{-7}$ at $n=10^5$; it is strict for every $n$ because $n-1<n$. |
| §2.6 (ii) | correct | $\frac1{1+\sqrt{n-1}}>\frac1{2\sqrt n}$ for all $n\ge1$. The correction term is $1.857\cdot10^{-4}N$ at $n=1000$ (mpmath) and decreases in $n$. |
| Remarks 2.12–2.15 | correct | They are not needed for Theorem A. |

**Theorem A: VALID.** The construction is elementary but legitimate. It answers Question 6.1 as literally stated: the separation is
only $\Theta(\ln n)$, and $p_2\to\infty$ or $\epsilon\to0$ is needed (Remark 2.12, also checked).

## 3. Theorem B — line-by-line

**B.1–B.7 (common lemmas): all correct.**
* **B.3.** The order $\pi$ in which bristles are first chosen after $s_1$ is uniform and independent of $\mathcal F_{s_1}$: the
  post-$s_1$ sequence is i.i.d., and its law is invariant under relabelling the bristles. The set $U_1$ is $\mathcal F_{s_1}$-measurable.
* **B.4.** Conditionally on $\mathcal F_{s_1}$, the last $K$ entries of $\pi$ form a uniform $K$-subset, so the count of $U_1$-elements
  among them is hypergeometric. Hoeffding (1963), §6, Theorem 4, does carry the with-replacement bounds over to sampling without
  replacement. Each one-sided tail is $\le e^{-2\gamma^2K}$; summing over $K\ge K^*$ gives the stated bound.
* **B.5.** The constants recompute: $\mathbb Ee^{G_1/2}=1/(2-\sqrt e)=2.84674$ and $g(2)=0.78419$. This actually gives
  $2.8467(K^*)^{0.785}$; the stated $2.85(K^*)^{0.97}$ is weaker.
* **B.6.** Re-derived:
  * the energy drop at $v$ is $d_v(f(v)-A_vf)^2=(\mathsf Lf)(v)^2/d_v$;
  * the normalized-Laplacian step gives $g^\top\mathcal N^2g\ge\lambda_1g^\top\mathcal Ng$;
  * for degree-centred $f$, $\sum d_vf^2=\frac1{2\mathrm{vol}}\sum_{u,v}d_ud_v(f(u)-f(v))^2$, so
    $\lambda_1\ge2/(\mathrm{vol}\cdot\mathrm{Diam})$;
  * $\mathrm{osc}\le\sqrt{\mathrm{Diam}\,\mathcal E}$.

  $C_{\rm cr}$ matches the broom's $\mathrm{vol}=2(n+L)$, $\mathrm{Diam}=L+1$ and $\lvert E\rvert=n+L$.
* **B.7.** The comparison with the frozen-hub process is a monotone coupling. That process is linear, so
  $\mathbb E\tilde f_t=Q^t\tilde f_0$ because the update matrices are i.i.d. The distance from $z_L$ is a reflected simple random walk,
  which has the law of $\lvert S\rvert$. Then $P(\max_{i\le m}\lvert S_i\rvert\ge L)\le4P(S_m\ge L)\le4e^{-L^2/(2m)}$ by the reflection
  principle and Hoeffding.

**B.8 (upper bound for $\tau_2$): correct.** The question "are the leaves at 1 refreshed quickly enough to move the hub?" turns out
to be irrelevant. The proof never needs the hub to move down. It shows the hub never rises above
$B=b+j_2K_2^*/(n+1)\le0.2410$ on $[s_1,T_1]$. At $T_1$ every bristle is a copy with value in $[0,B]$, the handle lies in $[0,B]$ by
B.2, and so $\mathrm{osc}(f_{T_1})\le B\le\frac14$.
* I re-derived $y_j\le\frac{K_1+(n+1-K)Y^*_{j-1}}{n+1}$; this bound is also checked pathwise, with 0 violations.
* Two regimes: on $\mathcal R^+$, $y_j\le\max(b,Y^*_{j-1})$ while $K\ge K_2^*$; afterwards each hub update adds at most $K_2^*/(n+1)$.
  The phases come in this order because $K(\cdot)$ is non-increasing.
* $\mathbb ET_1=N(1+H_n)\le N(\ln n+2)$; $E_2\in\mathcal F_{T_1}$; the restart cost after $T_1$ is at most $C_{\rm cr}$.

**B.9 (lower bound for $\tau_3$): correct.** The task's three questions:
* **Is the hub kept above $\frac14+\eta$ long enough? Yes.**
  * **Lock phase** ($K\ge K_3^*$). At the $j$-th hub update the multiset is: $K_1\ge(\rho_0-\gamma_3)K$ ones, at most
    $(1-\rho_0+\gamma_3)K$ original zeros, $n-K$ copies, and one more zero standing in for $z_1$. The copies hold earlier hub values,
    so each is $\ge A_{j-1}$ (the running minimum of hub values). Take $a'=\min(a,A_{j-1})$. Each copy contributes
    $\psi_3(a'-\text{copy})\le0$, and therefore
    $$\textstyle\sum\psi_3(a'-x_i)\le-K\phi(a')+a'^2\le-K_3^*\gamma_3/2+\frac14<0.$$
    Here $\phi(a)/\gamma_3=0.5854\ge\frac12$ (mpmath) and $a=0.2933512$. Hence $A_j\ge a$, including $j=1$ (no copies yet). This is
    the crux of the proof, and it is right: copies cannot pull the hub below its running minimum, and the only downward pulls are the
    original zeros (outweighed by the ones, with margin) and the single vertex $z_1$.
  * **Tail phase** ($1\le K<K_3^*$): at most $j_3$ hub updates, each losing at most a factor
    $\beta=(1+\sqrt{K_3^*/(n-K_3^*)})^{-1}$.
  * **After $T_1$**: each hub update loses at most a factor $(1+n^{-1/2})^{-1}$, by Lemma 2.1(f) with one zero against $n$ values
    $\ge A$.
  * Over $J(T)\le2T/N=2\theta\sqrt n$ hub updates this costs at most $e^{-2\theta}$, which is exactly why $T$ is of order $N\sqrt n$.
    Result: $a\,e^{-0.01995-0.1}=0.2601933>0.26$.
* **Why does the far end $z_L$ stay below $\eta$?** By B.7 with $m=2T/N$:
  $\mathbb Ef_T(z_L)\le N/T+4e^{-\sqrt n/(4\theta)}\approx10^{-4}$ at $n=4\cdot10^{10}$, so $P(f_T(z_L)\ge0.01)\lesssim0.0100$. The handle
  is much longer than needed: by time $T$ each handle vertex has been updated only about $0.05\sqrt n$ times. In every simulated run,
  $f_T(z_L)$ was exactly $0$.
* **Early-hub event $\mathcal A$.** $P(s_1\le\lfloor0.1N\rfloor)\ge1-e^{-0.1+1/N}$. $X'\sim\mathrm{Bin}(\lfloor0.1N\rfloor,k/N)$ has
  variance $\le0.1k$, and Chebyshev gives $P(X'>0.15k)\le40/k$. On $\mathcal A$, $k'\ge0.85k\ge0.187n$.
* **Union bound.**
  * $P((\mathcal R^-)^c)\le0.0049881$.
  * $P(J^{(K_3^*)}>j_3)\le P(J^{(K_3^*)}\ge j_3)\le0.0037311$.
  * $P(J(T)>2T/N)\le N/T$.
  * Together, $P_3=0.0763434$ at $n=4\cdot10^{10}$, and $\mathbb E\tau_3\ge TP_3\ge0.0038172\,N\sqrt n$.

**§3.5 constants.** These were recomputed independently in 40-digit arithmetic (`scratch_audit/constants_audit.py`). At
$n=4\cdot10^{10}$:

| Quantity | Value |
|---|---|
| $B$ | 0.2409800 |
| (C2b) LHS$/N$ | $3.51\cdot10^{-20}$ |
| $a_T$ | 0.2601933 ($>0.26$) |
| $P_3$ | 0.0763434 |
| $TP_3/(N\sqrt n)$ | 0.0038172 |
| ratio $TP_3/(N(\ln n+3))$ | 27.85 |

All agree with `check_L2.py`. The margins are thin: $a_T-0.26=1.9\cdot10^{-4}$ and $P_3-0.0763=4\cdot10^{-5}$. They are confirmed
in high precision, but any change of constants must be re-checked. The only defect is the monotonicity sentence; see F1.

**Theorem B: VALID WITH FIXES (F1).** The broom mechanism works as follows.
* **$p=2$:** the "lock" value is about $0.22<\frac14$, so the oscillation is already $\le\frac14$ at $T_1$, even though the handle is
  far from equilibrium.
* **$p=3$:** the lock value is above $\frac14+\eta$, it decays only through the single neighbour $z_1$, and $z_L$ is still at $0$.

This is sound, and it answers L2 negatively **for the triple $(2,3,\frac14)$**. As a consistency check, it does not contradict the
source's Theorem 1.1(b) (upper bound $C_3n^3\log\frac n\epsilon$), nor the worst-profile comparison of the 2026 preprint cited in
`NOTE.md`, which bounds suprema over profiles, not individual profiles.

## 4. Required fix and optional clarifications

**F1 (required, minor, fully specified).** In §3.5, replace the sentence "$B$, the (C2b) left side over $N$, the loss in (C3a), $40/k$,
$N/T\approx1/(\theta\sqrt n)$ and $e^{-L^2N/(4T)}\le e^{-\sqrt n/(4\theta)}$ are all decreasing in $n$ on this range". As written it is
false: $B(n)=\lceil0.22n\rceil/n+0.02+\lceil8\ln n\rceil\lceil\sqrt n\rceil/(n+1)$ and $N/T=N/\lfloor\theta N\sqrt n\rfloor$ have
ceiling and floor jumps. Replace it with these monotone majorants, valid for all $n\ge4\cdot10^{10}$:

| Quantity | Monotone majorant |
|---|---|
| $B$ | $\le0.24+\frac1n+\frac{(8\ln n+1)(\sqrt n+1)}{n+1}$, decreasing for $n\ge10$ |
| $2T/(N\sqrt n)$ | $\le2\theta$ |
| $N/T$ | $\le1/(\theta\sqrt n-1/N)$ |
| $40/k$ | $\le40/(0.22n)$ |
| $e^{-L^2N/(4T)}$ | $\le e^{-\sqrt n/(4\theta)}$ |
| (C2b) LHS$/N$ | $\le\big[\frac{e^{-0.0008\sqrt n}}{1-e^{-0.0008}}+2.85(\sqrt n+1)^{0.97}n^{-4}\big]\big[(n+\sqrt n+1)(\sqrt n+2)\big(\ln(16(\sqrt n+2)(n+\sqrt n+1))+1\big)+1\big]$ |

Each majorant is monotone in $n$. At $n=4\cdot10^{10}$ they give the following, with every displayed digit unchanged from the reported
values (for $B$, the reported 0.24098 is the exact value; the majorant is $1.5\cdot10^{-6}$ larger):
* $B\le0.2409815$;
* $a_T\ge0.2601933$;
* $P_3\ge0.0763434$;
* (C2b) LHS$/N\le4.99\cdot10^{-20}$.

I evaluated all of them on a geometric grid (ratio $1.05$) from $4\cdot10^{10}$ to $10^{24}$, and every condition held. Beyond that,
each majorant tends monotonically to its limit: $B\to0.24$, $a_T\to ae^{-0.1}=0.26543$, $P_3\to0.086443$, and (C2b) LHS $\to0$.

**Optional clarifications (not needed for correctness).**
1. Lemma 2.1(e), second formula: state $c<1$.
2. B.9(5): write $P(J^{(K_3^*)}>j_3)\le P(J^{(K_3^*)}\ge j_3)$ explicitly.
3. B.8 actually yields $b+(j_2-1)K_2^*/(n+1)$, and B.5 yields the exponent $0.785$. Both are stated more weakly than proved; harmless.
4. Scope.
   * Theorem B settles L2 only for $(2,3,\frac14)$.
   * §3.6 (ratio $\asymp n/\ln n$) is [numerical]/[heuristic], and I did not test it.
   * §3.7 (every fixed triple $1<p_1<p_2$, $\epsilon\in(0,\frac12)$) is a [sketch].

   Neither was audited, and neither may be recorded as proved.

## 5. Independent numerical evidence (my code; evidence only, not proof)

**Validation.** On the star ($n\in\{5,20,60\}$, $p\in\{1.5,2,3,7\}$, $\epsilon\in\{0.25,0.05\}$, 960 runs) and the broom (360 runs),
my specialised simulators reproduce a general-graph simulator **step for step**: same seeds, identical $\tau$. The only mismatches
were 10 star runs with $n=20$, $p=2$, $\epsilon=0.05=v_1$, where $\mathrm{osc}=\epsilon$ exactly and floating-point rounding decides
the comparison. They disappear with $\epsilon=0.05\pm10^{-9}$.

**Theorem A (star; $\pm$ = standard error).** Versions (i) $c=1/\ln3$ (the borderline case) and $c=1$ gave identical times under
common random numbers, so only $c=1/\ln3$ is listed.

| $n$ | runs | $\mathbb E\tau_2/N$ | (i) $\mathbb E\tau_{p_2}/(N\ln n)$ | (ii) $\mathbb E\tau_3/(N\ln n)$ | $\hat P(A)$ | claim |
|---|---|---|---|---|---|---|
| $10^3$ | 4000 | $1.006\pm0.016$ | $0.588$ | $0.634$ | 0.501 | $\le1.0002$ / $\ge0.1$ |
| $10^4$ | 4000 | $1.007\pm0.016$ | $0.567$ | $0.601$ | 0.497 | same |
| $10^5$ | 1000 | $0.947\pm0.032$ | $0.554$ | $0.585$ | 0.501 | same |

**Theorem B (broom; $L=\lceil\sqrt n\rceil$, $k=\lceil0.22n\rceil$, hub starts at 0).**
* For $p=2$: run to consensus, with checkpoints every $N/200$ steps, so $\tau_2$ is overestimated.
* For $p=3$: run to $T=\lfloor0.05N\sqrt n\rfloor$. By the maximum principle, $\tau_3>T$ if and only if $\mathrm{osc}(f_T)>\frac14$.

| $n$ | runs | $\mathbb E\tau_2/N$ (bound $\ln n+3$) | max $\mathrm{osc}(f_{T_1})$, $p=2$ | $\hat P(\tau_3>T)$ | $T\hat P/(N\sqrt n)$ (claim $\ge0.0038$) | $\hat P(\mathcal A)$ | $\hat P(\tau_3>T\mid\mathcal A)$ | min hub on $\mathcal A$ | max $f_T(z_L)$ |
|---|---|---|---|---|---|---|---|---|---|
| 1 000 | 2000 | 5.98 (9.91) | 0.230 | 1.000 | 0.050 | 0.091 | 1 | 0.307 | 0 |
| 4 000 | 2000 | 7.30 (11.29) | 0.221 | 1.000 | 0.050 | 0.099 | 1 | 0.306 | 0 |
| 16 000 | 1000 | 8.76 (12.68) | 0.221 | 0.998 | 0.050 | 0.090 | 1 | 0.313 | 0 |
| 64 000 | 800 | 10.14 (14.07) | 0.224 | $0.61\pm0.02$ | 0.030 | 0.076 | 1 | 0.320 | 0 |
| 256 000 | 400 | 11.51 (15.45) | 0.218 | $0.53\pm0.03$ | 0.026 | 0.092 | 1 | 0.324 | 0 |
| $10^6$ | 200 | 12.74 (16.82) | 0.220 | $0.60\pm0.04$ | 0.030 | 0.115 | 1 | 0.328 | 0 |

How to read the table:
* **$p=2$.** About 90% of runs reach consensus before $T_1$; every run that reaches $T_1$ has $\mathrm{osc}(f_{T_1})\le0.230$. So
  "$\tau_2\le T_1$" holds in every run, and the maximum hub value over all runs was $\le0.233$.
* **$p=3$, small $n$.** For $n\le16000$, $T$ is shorter than even the fast runs, so $\hat P(\tau_3>T)\approx1$ carries no information.
* **$p=3$, larger $n$.** For $n\ge64000$, $\hat P(\tau_3>T)$ levels off near $0.5$–$0.6$, far above the proof's $P_3\approx0.08$; the
  proof only uses the event $\mathcal A$, which has probability about 0.095. On $\mathcal A$, every run had $\tau_3>T$, the hub stayed
  $\ge0.306$, and $z_L$ had not moved at all.

**Pathwise checks** (`pathwise_checks.py`). 20 broom runs for each of the four combinations $n\in\{2000,8000\}$, $p\in\{2,3\}$:
80 runs, with 985 hub updates for each value of $p$. Three per-update inequalities were tested:
* the monotonicity lower bound $y_j\ge M_p(1^{K_1},0^{K-K_1+1},A_{j-1}^{n-K})$ (B.9(2) for $p=3$), at all 1970 updates;
* $y_j\ge A_{j-1}/(1+\sqrt{(K+1)/(n-K)})$ (B.9(3)–(4)), at the 985 updates with $p=3$;
* $y_j\le(K_1+(n+1-K)Y^*_{j-1})/(n+1)$ (B.8), at the 985 updates with $p=2$.

There were **0 violations**.

## 6. Files (`targets/lp-consensus/scratch_audit/`)

| File | Contents |
|---|---|
| `sim_audit.py` | Independent numba simulators: general graph, star, broom |
| `validate_sims.py` | Step-for-step validation of the simulators |
| `exp_star.py`, `star_results.txt` | Theorem A experiments |
| `exp_broom.py`, `broom_results.txt` | Theorem B experiments |
| `pathwise_checks.py`, `pathwise_results.txt` | Lemma 2.1(e,f), Lemma 2.5(c), and the per-update bounds of B.8/B.9 |
| `constants_audit.py`, `constants_results.txt` | 40-digit recomputation of every explicit constant, plus the F1 majorant grid |

Not covered by this audit: the blind reconstruction (a separate role), the novelty/literature check, §3.6 (numerical/heuristic) and
§3.7 (sketch).
