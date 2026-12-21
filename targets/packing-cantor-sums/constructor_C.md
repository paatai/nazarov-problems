# Constructor C — packing-cantor-sums (N191), fixed pair / badly approximable ratio

Task: positivity of $P^s(C_a+C_b)$, $s=d_a+d_b<1$, for explicit pairs, in particular when $\alpha=\log a/\log b$ is badly
approximable (e.g. $a=1/8$, $b=a^{\phi}$, so $\alpha=1/\phi$). Notation as in `NOTE.md`, `constructor_A.md` §6 and
`constructor_B.md` (B). Tags: [proved], [conditional on X], [numerical], [failed], [to prove].
Started 2026-12-20 19:41 PT. This file is written incrementally; §0 is updated last.

## 0. Summary (status at the time of the last update; see the end of the file)

- §1 (first hour, done): **B's chain SNR ⟹ LL ⟹ ML ⟹ $P^s>0$ is valid** (Lemma 5.5, Prop. B4, Thm. B3, Lemma 4.1 of B
  rechecked). But **SNR is not a reduction**: for every pair, the SNR sum is at most a constant times the logarithmic
  energy $\int_{a^N/2}^{1/2}E(t)\,dt/t$ (Prop. C1.2, new, [proved]); with B's Prop. B4 this gives, for badly approximable
  $\alpha$, **SNR $\iff$ $\liminf_N\frac1N\int_{a^N}^{1}E(t)\frac{dt}t<\infty$**, i.e. SNR *is* the scale-averaged form of the
  target. Its truth is open. L10 is consistent with SNR and decides only its two-term (main corner) part, which costs $O(1)$
  in the normalised SNR sum (Prop. C1.3, [proved]). The $\log^*n$ factor of L10 is irrelevant for lower limits: the
  corner count has bounded Cesàro means at every $M$ (Prop. C1.4, [proved]). The obstruction is the deep spikes, as B said.

---

## 1. Audit of B's lemma SNR against L10

### 1.1 What was rechecked (verdict: VALID)

I rechecked line by line, with the notation of B:
- Lemma 2.1(a) (Tonelli: $\int_\epsilon^{1/2}\rho^{-s-1}\mathbf 1\{|D|\le\rho\}d\rho\le\frac1s\max(|D|,\epsilon)^{-s}$). OK.
- Theorem B1 (integrate Lemma 1.1 against $dt/t$ on $[a^N/2,\frac12]$; the $(j,k)$ term lives on $t\in[a^N/2,\min(\frac12,a^j/2)]$,
  i.e. $\rho=t/a^j\in[a^{N-j}/2,\frac12]$; $\sum_k(\lambda\lambda_{jk})^{d_b}\Phi(\lambda\lambda_{jk})=\sum_{k\ge0}F(x_0+j\alpha-k)\le\phi(x_0+j\alpha)$). OK.
- Proposition 3.1, upper bound only (the one used later): the main term uses $|1-e^{\ell_bz}|\ge(1-b)|z|$ on $|z|\le\frac12$
  (for $z\le0$ by concavity, chord slope $2(1-\sqrt b)\ge1-b$ since $(1-\sqrt b)^2\ge0$), $\tilde X\ge1-2a$,
  $w\le(1-2b)^{-1}$, $e^{\ell_bz}\le b^{-1/2}$; this gives exactly $C_1$. Tails are geometric. OK.
- Lemma 4.1 (separation $\|(j'-j)\alpha\|\ge c_\alpha/(j'-j)>c_\alpha/N$; the $i$ nearest points lie on an arc of length
  $2\delta_i$, so $2\delta_i\ge(i-1)c_\alpha/N$; $\sum_{l<N}l^{-s}\le N^{1-s}/(1-s)$). OK.
- Theorem B3 ($\epsilon\ge1/N$ gives $\epsilon^{-s}\le N^s\le N$). OK.
- Proposition B4 (split at $\rho=1/N$; the coarse part is $\le\frac1s\Phi_{1/N}$ and is summed by B3 with $N+1$ points; the
  lower bound is Remark 2.2). OK.
- Lemma 5.5: $|\tilde X-X_n(u)|\le a(1-a)\sum_{i\ge n}a^i=a^{n+1}$; $n'=\lceil n\alpha\rceil$ gives $b^{n'}\le b^{n\alpha}=a^n$ and
  $2^{-n'}\le2^{-n\alpha}=a^{nd_b}$; $p_up_v=2^{-n-n'}2^{-\#u-\#v}\le a^{ns}2^{-\#u-\#v}$; for $\rho\in[a^{n+1},a^n]$,
  $g(\lambda,\rho)\le a^{-(n+1)s}\Gamma(\lambda,a^n)\le a^{-s}\sum_{u,v}2^{-\#u-\#v}\mathbf 1\{|X_n-\lambda Y_{n'}|\le(2+\lambda)a^n\}$;
  the range $[a^{N-j}/2,1/N]$ is covered by $n_N\le n\le N-j$ because $a<\frac12$ and $a^{n_N}\ge1/N$. OK.

So **[proved, rechecked]**: if $c_\alpha=\inf_q q\|q\alpha\|>0$, then SNR ⟹ LL ⟹ ML ⟹ $P^s(C_a+C_b)>0$.

### 1.2 SNR is equivalent to the scale-averaged target (new) [proved]

**Proposition C1.2.** Let $0<a,b<\frac12$, $s<1$ (no condition on $\alpha$). Put $\Lambda_0=4/(1-2b)$, $C_w=3+2\Lambda_0$.
For every $N\ge N_0(a,b)$,
$$\sum_{j\le N}\ \sum_{n=n_N}^{N-j}\mathcal R_j(n)\ \le\ \frac{16\,C_w^s\,a^{-s}}{\ell_a}\int_{a^N/2}^{1/2}E(t)\,\frac{dt}{t},$$
where $\mathcal R_j(n)$, $n_N$ are as in B (5.1) and $E(t)=t^{-s}C_\nu(t)$.

*Proof.* Fix $j,k$, $n\ge n_N$ and write $\lambda=\lambda_{jk}$.
(i) *From prefixes to $\Gamma$.* For prefixes $(u,v)$ of lengths $(n,n')$, on the event that $(A_1,B_1)$ start with $(u,v)$ we
have $|\tilde X-X_n(u)|\le a^{n+1}$ and $|\tilde Y-Y_{n'}(v)|\le b^{n'+1}\le a^n$, so
$|X_n(u)-\lambda Y_{n'}(v)|\le(2+\lambda)a^n$ forces $|\tilde X-\lambda\tilde Y|\le(3+2\lambda)a^n$. The prefix events are
disjoint with probabilities $p_up_v=2^{-n-n'}2^{-\#u-\#v}$, hence
$$\sum_{u,v}2^{-\#u-\#v}\mathbf 1\{|X_n(u)-\lambda Y_{n'}(v)|\le(2+\lambda)a^n\}\le2^{n+n'}\,\Gamma\big(\lambda,(3+2\lambda)a^n\big)
\le2a^{-ns}\,\Gamma\big(\lambda,(3+2\lambda)a^n\big),$$
using $2^n=a^{-nd_a}$ and $2^{n'}<2\cdot2^{n\alpha}=2a^{-nd_b}$. If the left side is nonzero, then
$\Gamma(\lambda,(3+2\lambda)a^n)>0$, and by the support statement of A's Lemma 6.1 (for $\lambda>0$),
$(1-2b)\lambda\le1+(3+2\lambda)a^n$; for $N\ge N_0$ we have $a^n\le a^{n_N}\le(1-2b)/4$, hence $\lambda\le\Lambda_0$ and
$3+2\lambda\le C_w$. Since $\Gamma$ is nondecreasing in $\rho$,
$\mathcal R_j(n)\le2a^{-ns}\sum_k\lambda_{jk}^{d_b}\Gamma(\lambda_{jk},C_wa^n)=2C_w^s\sum_k\lambda_{jk}^{d_b}g(\lambda_{jk},C_wa^n)$.
(ii) *From one scale to an integral.* For $\rho\in[C_wa^n,C_wa^{n-1}]$: $\Gamma(\lambda,\rho)\ge\Gamma(\lambda,C_wa^n)$ and
$\rho^{-s}\ge a^s(C_wa^n)^{-s}$, so $g(\lambda,\rho)\ge a^sg(\lambda,C_wa^n)$ and
$g(\lambda,C_wa^n)\le\frac{a^{-s}}{\ell_a}\int_{C_wa^n}^{C_wa^{n-1}}g(\lambda,\rho)\frac{d\rho}\rho$. Summing over
$n_N\le n\le N-j$:
$\sum_n\mathcal R_j(n)\le\frac{2C_w^sa^{-s}}{\ell_a}\sum_k\lambda_{jk}^{d_b}\int_{C_wa^{N-j}}^{C_wa^{n_N-1}}g(\lambda_{jk},\rho)\frac{d\rho}\rho$.
(iii) *Energy.* $C_wa^{N-j}\ge a^{N-j}/2$, and $a^{n_N-1}\le a^{-2}/N$, so $C_wa^{n_N-1}\le\frac12$ for $N\ge2C_wa^{-2}$. By B's
Remark 2.2 (all terms of A's Lemma 6.1 are $\ge0$; the $(j,k)$ term is present for $t\in[a^N/2,a^j/2]$, i.e.
$\rho=t/a^j\in[a^{N-j}/2,\frac12]$),
$\int_{a^N/2}^{1/2}E\frac{dt}t\ge\frac18\sum_{j\le N}\sum_k\lambda_{jk}^{d_b}\int_{a^{N-j}/2}^{1/2}g(\lambda_{jk},\rho)\frac{d\rho}\rho$.
Combine (ii) and (iii). ∎

**Corollary C1.2'.** Let $\alpha$ be badly approximable. Then SNR holds if and only if
$$\textbf{(ML-E$_{\liminf}$)}\qquad\liminf_{N\to\infty}\frac1N\int_{a^N/2}^{1/2}E(t)\frac{dt}t<\infty .$$
*Proof.* "⇐": Prop. C1.2. "⇒": Lemma 5.5 and the upper bound in Prop. B4 (both rechecked in §1.1). ∎ [proved]

**Verdict on SNR.** The implication SNR ⟹ $P^s>0$ holds. SNR itself is, up to constants, *the same statement* as the
scale-averaged (logarithmic-energy, lower-limit) form of the target; it is not a reduction to an easier arithmetic lemma.
Its truth is exactly as open as ML-E$_{\liminf}$. (It holds for Lebesgue-a.e. dilation by B's Corollary B1'; for $\lambda=1$
nothing is known beyond the numerics.) The "arithmetic" reading of SNR (weighted lifetimes of sparse near-relations) is a
correct and useful *description* of the energy, but the weights $2^{-\#u-\#v}$ are exactly the probabilities that define
$\Gamma$, so nothing is gained or lost.

### 1.3 L10 against SNR: the two-term part of SNR is bounded [proved]

The main-corner part of SNR is the term $u=0^n$, $v=0^{n'}$ (weight $1$). Its condition reads
$|\lambda_*-\lambda_{jk}|\le\frac{2+\lambda_{jk}}{1-b}a^n$, and $n\ge n_N$ gives $a^n\le1/(aN)$.

**Proposition C1.3.** If $c_\alpha>0$, the main-corner part of the normalised SNR sum, $\frac1N\sum_{j\le N}\sum_{n=n_N}^{N-j}
\sum_k\lambda_{jk}^{d_b}\mathbf 1\{|\lambda_*-\lambda_{jk}|\le\frac{2+\lambda_{jk}}{1-b}a^n\}$, is at most $C(a,b,c_\alpha)$ for every $N$.

*Proof.* For relevant terms $\lambda_{jk}\le\Lambda_0$, so $|\lambda_*-\lambda_{jk}|\le C'/N$ and (as in A §6.4,
$|\log x-\log y|\le4|x-y|$ for $x,y\ge\frac14$, and for $N$ large both are $\ge\frac14$) $\|j\alpha-x_*\|\le C''/N$. The points
$j\alpha$, $j\le N$, are $c_\alpha/(N+1)$-separated, so at most $1+2C''(N+1)/(Nc_\alpha)\le C'''$ indices $j$ qualify, and
for each $j$ at most $O(1)$ values of $k$ (A §6.1). Each pair $(j,k)$ is counted for at most $N-j+1\le N+1$ values of $n$.
Hence the sum is $\le C'''\cdot O(1)\cdot\Lambda_0^{d_b}(N+1)$ and the normalised sum is $O(1)$. ∎

So L10 is consistent with SNR, and the two-term relations (exact corner coincidences included, cf. B Remark 4.3) cost
$O(1)$ in the normalised sum. The same argument shows that **every single** heavy point $\omega_{u,v}$ costs
$O(2^{-\#u-\#v})$ in the normalised SNR sum, uniformly in $N$ [proved, same proof with $\lambda_*$ replaced by
$w_{u,v}$]. The difficulty is purely the number of heavy points: there are $\asymp a^{-ms}$ (in weight) of depth $m$, and
depths up to $N-j$ matter.

### 1.4 The $\log^*n$ factor of L10 is not an obstacle [proved]

For $r=a^n$ let $N(a^n)$ be the corner count of A's Proposition 6.3 (verified; $E(a^n)\ge N(a^n)/1152$).

**Proposition C1.4.** If $c_\alpha>0$ there is $C=C(a,b,c_\alpha)$ such that $\frac1M\sum_{n=1}^MN(a^n)\le C$ for every
$M\ge1$. Consequently, for every $M$, at least half of the $n\le M$ satisfy $N(a^n)\le2C$.

*Proof.* Index $j$ is counted in $N(a^n)$ only if $\|j\alpha-x_*\|\le C_5a^{n-j}$ ($C_5$ as in A §6.4), i.e. only for
$n\le j+\ell_j$, $\ell_j:=\log_{1/a}^+(C_5/\|j\alpha-x_*\|)$, and $n>j$. So $\sum_{n\le M}N(a^n)\le\sum_{j<M}\min(M,\ell_j)$
(one $k$ per $j$ in the window, since $\lambda_{jk}$ for different $k$ differ by factors $b^{\pm1}$). Group the $j<M$ by
$\|j\alpha-x_*\|\in(a^{i+1}C_5,a^iC_5]$: separation gives at most $1+2C_5a^iM/c_\alpha$ of them, each with $\ell_j\le i+1$;
and all $j$ with $\|j\alpha-x_*\|<c_\alpha/(2M)$ are at most one index $j^\dagger$, with $\min(M,\ell_{j^\dagger})\le M$. So
$\sum_{n\le M}N(a^n)\le M+\sum_{i\le i_M}(i+1)(1+2C_5a^iM/c_\alpha)$ with $a^{i_M}\asymp1/M$, which is
$\le M+O((\log M)^2)+O(M)$. Markov's inequality gives the second statement. ∎

So along a set of scales of lower density $\ge\frac12$ the corner contribution is bounded; the $\log^*$ growth of L10 is a
statement about $\sup_n$, not about $\liminf_n$, and plays no role for the packing measure. Removing it does not help:
B's Theorem B3 already bounds all coarse-scale contributions (the corner included) at every starting point.

### 1.5 What the suggested route (L10 + second moment along a subsequence) cannot reach [failed]

The suggested route controls the visits of the orbit $j\alpha$ to the **main corner window** and, by three-distance
control, any fixed finite set of windows. But $E(a^n)$ is the sum of $g(\lambda_{jk},a^{n-j})$, and $g(\cdot,\rho)$ has
spikes at all heavy points $\omega_{u,v}$ (B Prop. 3.2: a dense subset of $\operatorname{supp}\kappa$), with weights
$2^{-\#u-\#v}$ summing to $\asymp a^{-ms}$ at depth $m$. Three-distance control (separation $c_\alpha/N$) bounds how many
orbit points can be near **one** target at a given precision; it says nothing about how many of the
$\asymp a^{-ms}$ targets of depth $m$ sit within $a^{m+L}$ of *some* orbit point. B's Example 5.4 is a measure with the
same cusp structure and the same orbit for which this count is $\asymp N^2$; so no argument using only (i) the separation
of the orbit, (ii) the Frostman/cusp structure of $\kappa$, and (iii) a second moment, can prove ML. A second moment
(Paley–Zygmund) gives lower bounds for $\eta\{M_n\ge\cdot\}$; the packing argument needs upper bounds for
$\eta\{M_n>L\}$, which by Markov again come from the first moment $E(a^n)$. [failed, reason above]

