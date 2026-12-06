# Constructor C — round 3 (energy chain)

Author: Paata Ivanisvili. Status: proofs written, awaiting audit. Every claim carries one tag: [proved] (full proof below),
[conditional on X], [numerical], or [failed].

Chain: $u_0'=f-u_0u_1$, $u_j'=u_{j-1}^2-u_ju_{j+1}$ ($j\ge1$), $f:[0,\infty)\to[0,1]$ measurable, data $u_j(0)\in[0,1]$.
Convention: $u_{-1}:=\sqrt f$. Solutions are the unique global bounded nonnegative ones (A0, verified). On each $[0,T]$
they are bounded by some $R_T$, and each $u_j$ is Lipschitz there. Identities hold for a.e. $t$. B2 (verified) is used only
for comparison.

## 0. Summary

| # | Statement | Tag |
|---|---|---|
| C1 | **Weighted relative-entropy identity.** Exact, for any $f$, any level $c>0$ and any non-increasing summable weights. All production terms are $\ge0$ when consecutive weights have ratio in $[\frac12,1]$ | [proved] §2 |
| C2 | **Time-uniform bound at each site, any $f\in[0,1]$:** $u_k(t)\le1+1.2\sqrt{k+5}$ for all $t\ge0$. Also $u_0(t)\le3/\sqrt2$ and $u_k\le\frac1{\sqrt2}+2^{(k+1)/2}$. Hence $u_k(t)\le100$ for all $t$ when $k\le6800$. Localized form (C2′): at distance $k$ to the right of a site that stayed $\le Q$, the bound is $Q(1+1.2\sqrt{k+5})$ | [proved] §3 |
| C3 | **Constant forcing $f\equiv c^2>0$.** $\sum_k2^{-k}(u_k-c)^2\le(\text{initial value})\,e^{-ct}$, so $\lvert u_j(t)-c\rvert\le\sqrt2\,m\,2^{j/2}e^{-ct/2}$ with $m=\sup_k\lvert u_k(0)-c\rvert$. Consequences: bound $c+\sqrt2m$ in the cone $j\le ct/\ln2$; exponential convergence to $c$ in every slower cone; $\max_{j\le K}\lvert u_j-c\rvert\le m\sqrt{K+2}$; for data in $c+\ell^2$, $\sup_{j,t}\lvert u_j-c\rvert\le\lVert u(0)-c\rVert_2$ | [proved] §4 |
| C4 | **Two solutions with the same forcing:** $\frac{d}{dt}\sum_j2^{-j}(u_j-v_j)^2=-\sum_j2^{-j}(u_{j+1}+v_{j+1})(u_j-v_j)^2\le0$. Also: a general weighted symmetric identity; an unweighted contraction under a no-drop condition; $\sum_j2^{-j}(u_j')^2$ is non-increasing for constant $f$ | [proved] §5 |
| C5 | **Dam regress.** If a site reaches $V>2$ while its left input stays $\le W$, a right neighbour reached $V^3/(16W^2)$ earlier. At a new global record $U$, the RMS input over the rise interval is $\ge U/4$ | [proved] §6 |
| C6 | No orthant comparison principle in any coordinates $w_j=\phi_j(u_j)$ | [proved] §7 |
| C7 | Why C1–C3 do not close the problem. They are anchored at the boundary, so B's rigidity obstruction does not apply, but anchored $\ell^2$ functionals give at best $\sqrt{k+1}$ at site $k$. The sup over interior anchors fails; the $j$-induction has gain $\ge4$ | [proved] (computations) §7 |
| N | All identities checked along trajectories (finite-difference errors $10^{-4}$–$10^{-6}$). Max principle for non-decreasing data with $\sqrt f\le u_0(0)$ and constant $f$: excess exactly 0 in 300 runs. Neither monotonicity is preserved | [numerical] §8 |
| ML | Smallest missing lemma: still ML-Ψ (B). C2/C3 now locate where a large value could sit; see §10 | — |

## 1. Notation and elementary identities

Fix a level $c>0$. Write $a_k:=u_k-c$ ($a_{-1}=\sqrt f-c$). Define the energy flux $\Pi_k=u_k^2u_{k+1}$, the mass flux
$\mu_k=\frac12u_k^2+u_ku_{k+1}$, and the relative-entropy flux
$$\Phi_k:=2\Pi_k-2c\mu_k=2u_k^2u_{k+1}-cu_k^2-2cu_ku_{k+1}\qquad(k\ge-1,\ u_{-1}=\sqrt f).$$
For $k\ge0$ [proved, direct expansion]:

- (1.1) $\frac{d}{dt}u_k^2=2\Pi_{k-1}-2\Pi_k$.
- (1.2) $u_k'=\mu_{k-1}-\mu_k+\frac12(u_{k-1}-u_k)^2$. The right side is $\frac12u_{k-1}^2+u_{k-1}u_k-\frac12u_k^2-u_ku_{k+1}+\frac12u_{k-1}^2-u_{k-1}u_k+\frac12u_k^2$.
- (1.3) $\frac{d}{dt}(u_k-c)^2=\Phi_{k-1}-\Phi_k-c(u_{k-1}-u_k)^2$. This is $2u_ku_k'-2cu_k'$ rewritten with (1.1) and (1.2).
- (1.4) $\tilde\Phi_k:=\Phi_k+c^3=a_k\,(ca_k+2ca_{k+1}+2a_ka_{k+1})$. With $x=a_k$, $y=a_{k+1}$:
  $2(c+x)^2(c+y)-c(c+x)^2-2c(c+x)(c+y)=-c^3+cx^2+2cxy+2x^2y$.
- (1.5) $\Phi_{-1}+c^3-c(\sqrt f-u_0)^2=2a_0(f-c^2)-ca_0^2$. Here $\Phi_{-1}=2fu_0-cf-2c\sqrt f\,u_0$; subtracting
  $c(f-2\sqrt fu_0+u_0^2)$ and adding $c^3$ gives $2fu_0-2cf-cu_0^2+c^3$, then put $u_0=c+a_0$.

## 2. C1 — weighted relative-entropy identity [proved]

**Theorem C1.** Let $c>0$ and $\chi_0\ge\chi_1\ge\dots>0$ with $\sum_k\chi_k<\infty$, and set $\theta_k:=\chi_{k+1}/\chi_k\in(0,1]$.
For every bounded nonnegative solution, $W_\chi(t):=\sum_{k\ge0}\chi_k(u_k(t)-c)^2$ is absolutely continuous and, for a.e. $t$,
$$\boxed{\ \frac{dW_\chi}{dt}=\chi_0\big[2a_0(f-c^2)-ca_0^2\big]-\sum_{k\ge0}\chi_k\,q_{\theta_k}(u_k,u_{k+1})\ }$$
$$q_\theta(x,y):=c(2\theta-1)(x-y)^2+c(1-\theta)(y-c)^2+2(1-\theta)\,y\,(x-c)^2 .$$
If $\theta_k\in[\frac12,1]$ for all $k$, then every $q_{\theta_k}(u_k,u_{k+1})\ge0$: all three terms are $\ge0$ because $u_{k+1}\ge0$.

*Proof.* On $[0,T]$ we have $0\le u_k\le R$ and $|u_k'|\le2R^2+1$. So $\sum_k\chi_k\frac{d}{dt}a_k^2$ converges uniformly, and $W_\chi$ is
absolutely continuous with the termwise derivative (dominated convergence and Fubini). By (1.3),
$\dot W_\chi=\sum_{k\ge0}\chi_k(\Phi_{k-1}-\Phi_k)-c\sum_{k\ge0}\chi_k(u_{k-1}-u_k)^2$.

Summation by parts is legitimate because the series converge absolutely and $\chi_k\Phi_k\to0$. It gives
$\sum_{k\ge0}\chi_k(\Phi_{k-1}-\Phi_k)=\chi_0\Phi_{-1}-\sum_{k\ge0}(\chi_k-\chi_{k+1})\Phi_k$. Since $\sum_{k\ge0}(\chi_k-\chi_{k+1})=\chi_0$,
substituting $\Phi_k=\tilde\Phi_k-c^3$ turns this into $\chi_0(\Phi_{-1}+c^3)-\sum_k(\chi_k-\chi_{k+1})\tilde\Phi_k$.

Split the dissipation as $c\chi_0(\sqrt f-u_0)^2+c\sum_{k\ge0}\chi_{k+1}(a_k-a_{k+1})^2$. Then (1.5) gives
$\dot W_\chi=\chi_0[2a_0(f-c^2)-ca_0^2]-\sum_k\chi_k\big[(1-\theta_k)\tilde\Phi_k+c\theta_k(a_k-a_{k+1})^2\big]$.

With $x=a_k$, $y=a_{k+1}$, the bracket is $cx^2+2c(1-2\theta)xy+c\theta y^2+2(1-\theta)x^2y$. Expanding shows this equals
$c(2\theta-1)(x-y)^2+c(1-\theta)y^2+2(1-\theta)(c+y)x^2$, which is $q_\theta(u_k,u_{k+1})$ because $c+y=u_{k+1}$. ∎

*Special case $\theta_k\equiv\frac12$, i.e. $\chi_k=2^{-k}$.* Here $q_{1/2}(x,y)=\frac c2(y-c)^2+y(x-c)^2$, and collecting terms gives
$$\frac{d}{dt}\sum_{k\ge0}2^{-k}a_k^2=2a_0(f-c^2)-\sum_{k\ge0}2^{-k}(c+u_{k+1})\,a_k^2 .\tag{2.1}$$

*Remark (when $\theta<\frac12$).* Only the first term of $q_\theta$ can be negative. For example, $q_\theta(x,0)<0$ iff
$x^2>c^2\frac{1-\theta}{1-2\theta}$. This is a front tip: $u_{k+1}\approx0$ next to a large $u_k$ (see C7).

## 3. C2 — time-uniform bound at every site [proved]

**Theorem C2.** Let $f$ be measurable with values in $[0,1]$, and let the data lie in $[0,1]$. For all $t\ge0$:

- (a) $u_k(t)\le\frac1{\sqrt2}+2^{(k+1)/2}$ for every $k\ge0$; in particular $u_0(t)\le\frac{3}{\sqrt2}=2.1213$.
- (b) $u_k(t)\le\frac1{\sqrt2}+\sqrt{\tfrac e2}\,\frac{k+1}{\sqrt{k-1}}$ for $k\ge3$.
- (c) $u_k(t)\le1+1.2\sqrt{k+5}$ for every $k\ge0$. Hence $u_k(t)\le100$ for all $t\ge0$ whenever $k\le6800$.
- (d) General form. Take $c\in(0,1]$ and $\theta\in[\frac12,1)$, and put $\kappa=c(1-\theta)/\theta$, $m=\sup_k|u_k(0)-c|$,
  $F=\operatorname{ess\,sup}|f-c^2|$, $W_\theta=\sum_k\theta^ka_k^2$. Then
  $$\sup_{t\ge0}W_\theta(t)\le\max\{W_\theta(0),W^*\},\qquad W_\theta(0)\le\tfrac{m^2}{1-\theta},$$
  $$W^*=\tfrac{4F^2}{c^2}\ \text{if }\theta\le\tfrac23,\qquad W^*=\tfrac{F^2}{\kappa(c-\kappa)}\ \text{if }\theta>\tfrac23,$$
  and $|u_k(t)-c|\le\theta^{-k/2}\big(\sup_tW_\theta\big)^{1/2}$.

*Proof of (d).* Apply C1 with $\chi_k=\theta^k$ and use $q_\theta\ge c(1-\theta)(u_{k+1}-c)^2$:
$$\dot W\le2|a_0|F-ca_0^2-c(1-\theta)\sum_{k\ge0}\theta^ka_{k+1}^2=-\kappa W+2|a_0|F-(c-\kappa)a_0^2\qquad(0<\kappa\le c).$$
Put $\alpha=|a_0|\in[0,\sqrt W]$. The right side is concave in $\alpha$ (linear if $\kappa=c$), with unconstrained maximiser
$\alpha^*=F/(c-\kappa)$. If $\alpha^*\ge\sqrt W$, the maximum is $-cW+2F\sqrt W$, which is $<0$ iff $\sqrt W>2F/c$. Otherwise the
maximum is $-\kappa W+F^2/(c-\kappa)$, which is $<0$ iff $W>F^2/(\kappa(c-\kappa))$.

- If $\theta\le\frac23$, then $\kappa\ge c-\kappa$, and $\alpha^*<\sqrt W$ forces $W>F^2/(c-\kappa)^2\ge F^2/(\kappa(c-\kappa))$.
- If $\theta>\frac23$, then $W^*=F^2/(\kappa(c-\kappa))\ge4F^2/c^2$ by AM–GM.

In both cases $W>W^*$ implies $\dot W<0$ a.e. Since $W$ is absolutely continuous, $W(t)\le\max\{W(0),W^*\}$. Finally
$\theta^ka_k^2\le W$. ∎

*Proof of (a)–(c).*

- (a) Take $c=2^{-1/2}$ and $\theta=\frac12$. Then $m\le c$, $F\le\frac12$, $W(0)\le2m^2\le1$ and $W^*\le2$, so $|u_k-c|\le2^{k/2}\sqrt2$.
- (b) Take $c=2^{-1/2}$ and $\theta=\frac k{k+1}\ge\frac34$. Then $W(0)\le\frac1{2(1-\theta)}\le W^*=\frac{\theta^2}{2(1-\theta)(2\theta-1)}$, and
  $\theta^{-k}W^*\le\frac{e\,(k+1)^2}{2(k-1)}$, using $(1+\frac1k)^k<e$ and $\theta^2<1$.
- (c) Use (a) for $k\le2$: the values $2.12, 2.71, 3.54$ are below $1+1.2\sqrt{k+5}$. Use (b) for $k\ge3$, together with
  $(k+1)^2\le(k+5)(k-1)$ for $k\ge3$ and $\sqrt{e/2}=1.1658<1.2$. ∎

[numerical] Optimising (d) over a grid of $(c,\theta)$ gives:

| $k$ | 1 | 2 | 5 | 10 | 100 | 1000 |
|---|---|---|---|---|---|---|
| bound on $u_k(t)$ | 2.42 | 2.72 | 3.51 | 4.52 | 12.45 | 37.74 |

This also gives $u_k\le100$ for $k\le7190$. Each grid value is a rigorous bound; only the search is numerical (`c05`).

**Corollary C2′ (localized form; wake lemma) [proved].** Let $p\ge1$, $Q\ge1$, $T>0$, data in $[0,1]$, and suppose
$u_{p-1}(s)\le Q$ for $s\in[0,T]$. Then $u_{p+k}(t)\le Q\,(1+1.2\sqrt{k+5})$ for $0\le t\le T$ and $k\ge0$.

Consequently, if $u_j(t)>1+1.2\sqrt{k+5}$, then $j\ge k+1$ and every site $i\in[j-k-1,j-1]$ had $\max_{s\le t}u_i(s)>1$. In
words, a large value needs a long wake of sites that were excited earlier.

*Proof.* The sites $(u_{p+i})_{i\ge0}$ solve the chain with forcing $u_{p-1}^2\in[0,Q^2]$ and data in $[0,1]$. Set
$v_i(\tau)=Q^{-1}u_{p+i}(\tau/Q)$. This solves the chain with $v_{-1}(\tau)=Q^{-1}u_{p-1}(\tau/Q)\in[0,1]$ and data in $[0,1]$, so
(c) applies. For the consequence, apply this with $Q=1$ at every anchor $p\in[j-k,j]$; the boundary $p=0$ is always quiet. ∎

Together with B2: $u_k(t)\le\min\{1+1.2\sqrt{k+5},\ \frac34+\sqrt{\frac9{16}+c_*t}\}$. The ledger's earlier bounds all grow in
$t$; C2 is the first bound that is uniform in time (site by site).

## 4. C3 — constant forcing $f\equiv c^2$, $c\in(0,1]$ [proved]

Let $m:=\sup_k|u_k(0)-c|$; for data in $[0,1]$, $m\le\max(c,1-c)$.

**(a) Exponential decay.** With $f=c^2$, (2.1) gives $\frac{d}{dt}\sum_k2^{-k}a_k^2=-\sum_k2^{-k}(c+u_{k+1})a_k^2\le-c\sum_k2^{-k}a_k^2$. So
$W_{1/2}(t)\le W_{1/2}(0)e^{-ct}\le2m^2e^{-ct}$, and
$$|u_j(t)-c|\le\sqrt2\,m\,2^{j/2}e^{-ct/2}\qquad(j\ge0,\ t\ge0).$$
More generally, for $\theta\in[\frac12,1)$: $W_\theta(t)\le W_\theta(0)e^{-\kappa t}$ (the proof of C2(d) with $F=0$).

**(b) Cone.** If $j\le ct/\ln2$, then $|u_j(t)-c|\le\sqrt2m$. For every $v<c/\ln2$:
$$\sup_{j\le vt}|u_j(t)-c|\le\sqrt2\,m\,e^{-(c-v\ln2)t/2}.$$
Every solution therefore converges to the equilibrium exponentially fast, uniformly on every cone slower than
$c/\ln2\approx1.4427c$. With constant forcing, a failure of the uniform bound could only occur at sites $j>ct/\ln2$. Among the
geometric weights, the cone speed $\frac{c(1-\theta)}{\theta\ln(1/\theta)}$ is largest at $\theta=\frac12$.

**(c) Flat-then-halving weight.** Fix $K$ and set $\chi_k=1$ for $k\le K$, $\chi_k=2^{-(k-K)}$ for $k>K$. All ratios are $1$ or
$\frac12$, so C1 gives $\dot W_\chi=-ca_0^2-\sum_k\chi_kq_{\theta_k}\le0$. Hence
$\max_{j\le K}|u_j(t)-c|^2\le W_\chi(0)\le(K+2)m^2$ for all $t$. For $f\equiv1$ this means $u_j(t)\le1+\sqrt{K+2}$ for $j\le K$,
so $u_j(t)\le100$ for all $t$ when $j\le9799$.

**(d) Data in $c+\ell^2$.** Suppose $V(0):=\sum_k(u_k(0)-c)^2<\infty$ and set $D=\sum_k(u_k-u_{k+1})^2$. Then for all $t$:

- $V(t)\le V(0)$ and $\sup_{k}|u_k(t)-c|\le\sqrt{V(0)}$;
- $c\int_0^\infty\big[(u_0-c)^2+D\big]\,dt\le V(0)$;
- $u_j(t)\to c$ for every $j$;
- for non-constant $f$: $V(t)\le V(0)+\frac1c\int_0^t(f-c^2)^2ds$.

*Proof.* Use the weight $\chi^{(K)}$ from (c). Since $W_{\chi^{(K)}}(0)\le V(0)$ and $W_{\chi^{(K)}}(t)\ge\sum_{k\le K}a_k(t)^2$, we get
$\sum_{k\le K}a_k(t)^2\le V(0)$ for every $K$; let $K\to\infty$. For $k<K$, $q_1=c(a_k-a_{k+1})^2$, so integrating C1 gives
$c\int_0^t[a_0^2+\sum_{k<K}(a_k-a_{k+1})^2]\le V(0)$; monotone convergence gives the dissipation bound. The function
$g=a_0^2+\sum_{k<j}(a_k-a_{k+1})^2$ is Lipschitz and integrable on $[0,\infty)$, so $g\to0$, hence $a_j\to0$. With
general $f$, $\chi_0[2a_0(f-c^2)-ca_0^2]\le(f-c^2)^2/c$. ∎

For $c=1$ these are statements about the numerically worst forcing $f\equiv1$. For instance, for data equal to $1$ beyond site $L$,
$\sup u\le1+\sqrt L$ for all time.

<!-- PART2 -->
