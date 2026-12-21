# Constructor C — packing-cantor-sums (N191), fixed pair / badly approximable ratio

Version 2 (2026-12-20 22:11 PST): fixes R1–R4 and N1–N5 of audit_hostile_C.md applied

Task: positivity of $P^s(C_a+C_b)$, $s=d_a+d_b<1$, for explicit pairs, in particular when $\alpha=\log a/\log b$ is badly
approximable (e.g. $a=1/8$, $b=a^{\phi}$, so $\alpha=1/\phi$). Notation as in `NOTE.md`, `constructor_A.md` §6 and
`constructor_B.md` (B). Tags: [proved], [conditional on X], [numerical], [failed], [to prove].
Started 2026-12-20 19:41 PT. This file is written incrementally; §0 is updated last.

## 0. Summary (final update 2026-12-21 ~05:25 UTC)

**Not proved: positivity for any explicit pair** (golden pair $a=\frac18$, $b=8^{-\phi}$ included) [to prove]. What was
done:

- **SNR audit (first hour).** B's chain SNR ⟹ LL ⟹ ML ⟹ $P^s>0$ is valid [proved, rechecked §1.1]. But SNR is **not a
  reduction**: for every pair the SNR sum is at most a constant times $\int_{a^N/2}^{1/2}E(t)\,dt/t$ (Prop. C1.2
  [proved]), so for badly approximable $\alpha$, **SNR ⟺ $\liminf_N\frac1N\sum_{n\le N}E(a^n)<\infty$** (Cor. C1.2'
  [proved]) — SNR is the scale-averaged form of the target itself. L10 is consistent with SNR and settles only its two-term
  (main corner) part, which is $O(1)$ (Prop. C1.3 [proved]). The $\log^*n$ of L10 is harmless: the corner count has bounded
  Cesàro means (Prop. C1.4 [proved]). The obstruction is the deep spikes (heavy points of all depths).
- **New positive result (§2).** Theorem C1 [proved]: the paper's transversality bound holds for every Ahlfors-regular
  parameter measure of dimension $>\sigma_+$ (the Ahlfors-regular analogue, for this family, of the exceptional-parameter
  bounds of Kaufman, Falconer, Peres–Simon–Solomyak Prop. 1.3 and Peres–Schlag Thm 5.12; references in §2.1).
  Consequences: for $\mathcal H^{\delta_K}$-a.e. $\alpha$ with partial
  quotients $\le K$ and $\alpha<\delta_K/d_a-1$, $P^s(C_a+C_{a^{1/\alpha}})>0$ (C1'; for $a=\frac18$: a.e. $\alpha\in E_3$);
  the $b$ with badly approximable ratio and $P^s>0$ have Hausdorff dimension 1 (C1''); and there is a **computable**
  badly approximable $\alpha$ (partial quotients $\le3$ when $a=\frac18$) with $P^s>0$ (C1‴, via a localised bound).
  As far as we can tell these are the first pairs with badly approximable ratio known to have $P^s>0$ (Theorem A cannot
  give any: the badly approximable numbers form a Lebesgue-null set). [C1'–C1‴ use the standard Ahlfors regularity of $E_K$, cited.]
  Theorem C1-box (§2.4) [proved]: Ahlfors regularity can be replaced by a Frostman bound plus a box-counting bound at one
  parameter scale $\asymp1/\log(1/r)$ along a sequence of $r$. Hence the bound "exceptional set of dimension $\le s(b)$" is
  [conditional on (Reg$_\beta$)], a regularisation statement for compact sets that we prove only for uniform Cantor sets.
- **Numerics (§3)** [numerical]: for the golden pair, $E(8^{-n})\in[0.58,1.10]$ for all $n\le150$ ($r\approx10^{-136}$),
  no trend; same for $\alpha=\sqrt2-1$ and for $a=\frac1{20}$. But rational controls show that growth at rate
  $\frac1q\log(1+2^{1-p-q})$ per level (zero packing measure) is invisible at this depth already for $\alpha=5/8$. So the
  numerics rule out only fast growth.
- **Reformulation (§4)**: $E(r)$ is comparable, at every scale, to $r^{1-s}\int_{|\xi|\le1/r}$ of the product of the two
  Riesz products $\prod\cos^2(\pi(1-a)a^j\xi)\prod\cos^2(\pi(1-b)b^k\xi)$ (Lemma C4.1 [proved, standard]). Smallest
  missing lemma: $\liminf_N\frac1N\sum_{n\le N}E(8^{-n})<\infty$ for the golden pair [to prove]. Explicit pairs either have
  a transcendental parameter (no control of multi-term relations) or algebraic parameters with a ratio not known to be
  badly approximable (§4.3).
- **Zero side**: no irrational pair with $P^s=0$ found. Heuristically, both known growth mechanisms for Liouville ratios
  act only in windows of depth: rational imitation (whose coincidences have weight $\le2^{-(p+q)}$, proved when $a^{1/p}$
  is transcendental) and A's corner pile-ups. So they give $\limsup E=\infty$ but never $E\to\infty$, and no Orponen-type
  mechanism is visible for $C_a+C_b$ (§3 item 3, §5.7) [heuristic].

Code and data: `code_C/golden_fixed.py` (exact fixed-point brackets), `code_C/golden_E.py`, outputs `code_C/out_*.txt`
(80 KB total).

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
$O(2^{-\#u-\#v})$ in the normalised SNR sum, uniformly in $N$ and in $(u,v)$ [proved, same proof with $\lambda_*$ replaced by
$w_{u,v}$]. The constant depends only on $a,b,c_\alpha$: whatever $(u,v)$ is, every relevant $\lambda$ lies in
$[1-2a-\rho,\Lambda_0]$ ($\rho\le C_wa^n$), by the support statement of A's Lemma 6.1 used in Prop. C1.2. The difficulty
is purely the number of heavy points: there are $\asymp a^{-ms}$ (in weight) of depth $m$, and depths up to $N-j$ matter.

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

---

## 2. Badly approximable ratios: positivity for almost every ratio with bounded partial quotients

Theorem A of the paper gives Lebesgue-a.e. $b$; the set of $b$ with $\alpha$ badly approximable is Lebesgue-null, so
Theorem A gives **no** pair with badly approximable ratio. The transversality proof, however, works for any parameter
measure that is Ahlfors regular of dimension $>\sigma_+$. This produces pairs with badly approximable $\alpha$ (indeed with
all partial quotients $\le3$ when $a=1/8$), though not explicit ones.

### 2.1 Theorem C1 (Ahlfors-regular parameter measures) [proved]

Notation of the paper §5 (`main.tex` lines 311–409): $0<a<\frac12$, $I=[b_1,b_2]\subset(0,\frac12)$, $\sigma_+=d_a+d_{b_2}<1$,
$c_1=1-2b_2$, integer $m\ge4/c_1$, $\nu_b=\mu_a*(\mu_b\circ S_{b^m}^{-1})$, $s(b)=d_a+d_b$, $d_+=d_{b_2}$, $C_2=3/(2c_1b_1^m)$,
$A,B_b$ the difference variables, $J,K$ their leading indices, $T_k(A)=\{b\in I:\frac12|A|\le b^{m+k}\le\frac{3|A|}{2c_1}\}$.

**Theorem C1.** Let $\beta\in(\sigma_+,1]$ and let $\pi,\bar\pi$ be finite Borel measures, $\pi$ carried by $I$, such that
for some $0<c_\pi\le C_\pi<\infty$:
- (U) $\pi(B(x,\rho))\le C_\pi\rho^\beta$ for all $x\in\mathbb R$, $\rho>0$;
- (L) $\bar\pi(B(x,\rho))\ge c_\pi\rho^\beta$ for all $x\in\operatorname{supp}\pi$ and $0<\rho\le b_1/2$.

Then for every $r\in(0,\frac12]$
$$\Phi_\pi(r):=\int_Ir^{-s(b)}\mathcal C_{\nu_b}(r)\,d\pi(b)\ \le\ \frac{6\,\pi(I)}{(1-2a)c_1b_1^m}
+\frac{C_\pi N_*\,\bar\pi(\mathbb R)\,C_2^{d_+}}{4\,c_\pi(1-2a)(1-a^{\beta-\sigma_+})}\Big(\frac{8}{c_1b_1}\Big)^{\beta},
\qquad N_*=1+\frac{\log(3e^2/c_1)}{\log(4/3)} .$$
Consequently $P^{s(b)}(C_a+C_b)>0$ for $\pi$-almost every $b\in I$.

(For $\pi=$ Lebesgue on $I$, $\bar\pi=$ Lebesgue on $[b_1/2,b_2+b_1/2]$, $\beta=1$, this is the paper's Theorem 5.1 up to
constants.)

*Proof.* Split $\Phi_\pi=\Phi_1+\Phi_2$ according to $|A|<2r$ or $|A|\ge2r$, as in the paper.

$\Phi_1$: the paper's pointwise bound $\mathbb P(|A|<2r,|A+b^mB_b|\le r)\le\frac{6}{(1-2a)c_1b_1^m}r^{s(b)}$ holds for each
$b\in I$; integrate against $\pi$.

$\Phi_2$: fix $\varepsilon$ with $|A|\ge2r$ and $k\ge0$; put $\ell_k=\frac{b_1}{2(m+k)}$ and
$$\tilde T_k(A)=\Big\{y\in[\tfrac{b_1}2,\,b_2+\tfrac{b_1}2]:\ \tfrac{|A|}{2e}\le y^{m+k}\le\tfrac{3e|A|}{2c_1}\Big\}.$$
*Claim 1: $x\in T_k(A)$, $|y-x|\le\ell_k$ ⟹ $y\in\tilde T_k(A)$.* Indeed $y\in[b_1/2,b_2+b_1/2]$, $\min(x,y)\ge b_1/2$, so
$|\log y-\log x|\le|y-x|/\min(x,y)\le\frac1{m+k}$ and $y^{m+k}\in[e^{-1}x^{m+k},e\,x^{m+k}]$.
*Claim 2: every $y$ lies in at most $N_*$ of the sets $\tilde T_k(A)$, $k\ge0$.* If $y\in\tilde T_k\cap\tilde T_{k'}$ with
$k<k'$ then $y^{k'-k}\ge c_1/(3e^2)$, and $y\le b_2+b_1/2<\frac34$.
*Claim 3: for every $\varepsilon'$ with $K=k$, the set $S=\{b\in I:|A+b^mB_b|\le r\}$ satisfies
$\pi(S)\le\frac{C_\pi}{c_\pi}\big(\frac{8r}{c_1b_1|A|}\big)^\beta\,\bar\pi(\tilde T_k(A))$.* If $\pi(S)>0$, pick
$x\in S\cap\operatorname{supp}\pi$. By the paper's Lemma 5.2, $S$ is an interval of length
$\le\frac{4r}{c_1(m+k)|A|}$ contained in $T_k(A)$, so by (U), $\pi(S)\le C_\pi|S|^\beta$; by (L) and Claim 1,
$\bar\pi(\tilde T_k(A))\ge\bar\pi(B(x,\ell_k))\ge c_\pi\ell_k^\beta$; and $|S|/\ell_k\le\frac{8r}{c_1b_1|A|}$.

For $b\in T_k(A)$ the paper's estimate $2^{-k}r^{-s(b)}\le r^{-d_a}(C_2|A|/r)^{d_+}$ holds. Hence, by Claims 3 and 2,
$$\mathbb E_{\varepsilon'}\!\int_I\mathbf 1\{|A+b^mB_b|\le r\}r^{-s(b)}d\pi(b)\le\sum_k\frac12r^{-d_a}\Big(\frac{C_2|A|}{r}\Big)^{d_+}\sup_{\varepsilon':K=k}\pi(S)
\le\frac{C_\pi N_*\bar\pi(\mathbb R)C_2^{d_+}}{2c_\pi}\Big(\frac{8}{c_1b_1}\Big)^\beta\Big(\frac r{|A|}\Big)^{\beta-d_+}r^{-d_a}.$$
Average over $\varepsilon$ exactly as in the paper, with exponent $\beta-d_+\in(0,1]$ in place of $1-d_+$:
$\mathbb E[(r/|A|)^{\beta-d_+};|A|\ge2r]\le\frac{r^{\beta-d_+}}{2(1-2a)}\sum_{j\le j_r}a^{-j(\beta-\sigma_+)}\le\frac{r^{d_a}}{2(1-2a)(1-a^{\beta-\sigma_+})}$,
using $\beta>\sigma_+$ and $a^{-j_r}\le1/(2r)$. This gives the bound for $\Phi_2$. The measurability and the passage
from (5.1) to $P^{s(b)}>0$ (u.s.c. in $b$, Fatou along $r_i=2^{-i}$, Lemma 4.1(i), $C_a+b^mC_b\subset C_a+C_b$) are word for
word the paper's §5.4 with $db$ replaced by $d\pi(b)$. ∎

Credit: routine (the paper's proof plus the localisation Claim 3); new for this problem as far as we can tell. It is the
Ahlfors-regular analogue, for the $b$-family, of the classical exceptional-parameter bounds obtained by integrating against
a fractal measure on the parameters: Kaufman, Mathematika 15 (1968) 153–155; Falconer, Mathematika 29 (1982) 109–115;
Peres–Simon–Solomyak, Israel J. Math. 117 (2000) 353–379, Prop. 1.3; Peres–Schlag, Duke Math. J. 102 (2000) 193–251,
Thm 5.12. An exceptional-set bound $\dim_H\{b\in I:P^{s(b)}=0\}\le\sigma_+$, in the style of Peres–Simon–Solomyak (Prop. 1.3),
would imply Theorem C1 for all Frostman measures; we did not prove it [to prove]: with merely Frostman (non-regular) $\pi$
the same argument loses a factor $\approx(\log1/r)^{1-\beta}$ in the sum over $k$, because the sets $T_k(A)$ have length $\asymp1/k$ while a
Frostman measure may put mass $\asymp k^{-\beta}$ on each of them. §2.4 shows that the loss disappears at every scale where
$\operatorname{supp}\pi$ has the right box count at one parameter scale, and reduces the exceptional-set bound to a
regularisation statement (Reg$_\beta$).

### 2.2 Corollary C1' (bounded partial quotients) [proved, using the standard fact (F)]

For $K\ge2$ let $E_K=\{[0;c_1,c_2,\dots]:1\le c_i\le K\}$, $F_K=\mathbb Z+E_K$ (the $\alpha$ whose partial quotients after
the integer part are all $\le K$; these are badly approximable, $q\|q\alpha\|\ge1/(K+2)$), and $\delta_K=\dim_HE_K$.

(F) [cited, standard] $E_K$ is the limit set of the conformal IFS $\{x\mapsto1/(c+x)\}_{c=1}^K$ on $[\frac1{K+1},1]$
(uniformly contracting there, bounded distortion, images pairwise disjoint: strong separation on $[\frac1{K+1},1]$), so
$\mathcal H^{\delta_K}|_{E_K}$ is Ahlfors $\delta_K$-regular: $c\rho^{\delta_K}\le\mathcal H^{\delta_K}(E_K\cap B(x,\rho))\le
C\rho^{\delta_K}$ for $x\in E_K$, $\rho\le1$. References: Mauldin–Urbański, Proc. London Math. Soc. (3) 73 (1996) 105–154,
Lemma 3.14 (for a finite system the $h$-conformal measure $m$ satisfies $C^{-1}\le m(B(x,r))/r^h\le C$ for $x\in J$,
$r\le\operatorname{diam}X$) and Corollary 4.18 (for a finite system $\mathcal H^h|_J$ is a constant multiple of $m$); this
numbering was reconstructed from the authors' preprint and agrees with the numbers cited in Mauldin–Urbański, Trans. Amer.
Math. Soc. 351 (1999) 4995–5025. Or Falconer, *Techniques in Fractal Geometry* (1997), Ch. 4 (cookie-cutters and bounded
distortion), Corollaries 4.3, 4.4 and 4.6, stated there for two branches; the proofs are the same for $K$ branches. Since
$E_K\subset[\frac1{K+1},1)$, the translates $n+E_K$, $n\in\mathbb Z$, are separated by gaps $\ge\frac1{K+1}$. Also
$\delta_K\to1$ (Jarník, Prace Mat.-Fiz. 36 (1928/29) 91–106), with $\delta_2\approx0.5313$, $\delta_3\approx0.7057$,
$\delta_4\approx0.7889$ (Hensley, J. Number Theory 40 (1992) 336–358; Jenkinson–Pollicott, Ergodic Theory Dynam. Systems 21
(2001) 1429–1445; Jenkinson, Stoch. Dyn. 4 (2004) 63–76; recomputed to 10 digits in `audit_hostile_C.md` §2.4) [cited].

**Corollary C1'.** Let $0<a<\frac12$ and $K\ge2$ with $\delta_K>d_a$. For $\mathcal H^{\delta_K}$-almost every
$\alpha\in F_K\cap(0,\frac{\delta_K}{d_a}-1)$, the pair $(a,b)=(a,a^{1/\alpha})$ (so $\log a/\log b=\alpha$) satisfies
$d_a+d_b<1$ and $P^{d_a+d_b}(C_a+C_b)>0$.

*Proof.* $d_b=\alpha d_a$, so $s=d_a(1+\alpha)$. Fix $[\alpha_1,\alpha_2]\subset(0,\delta_K/d_a-1)$ and let
$\Psi(\alpha)=a^{1/\alpha}=e^{-\ell_a/\alpha}$, a $C^\infty$ increasing map, bi-Lipschitz on compact subintervals of
$(0,\infty)$. Put $I=\Psi([\alpha_1,\alpha_2])=[b_1,b_2]$; then $\sigma_+=d_a(1+\alpha_2)<\delta_K\le1$, so
$b_2<b^*(a)<\frac12$. Let $\pi=\Psi_*(\mathcal H^{\delta_K}|_{F_K\cap[\alpha_1,\alpha_2]})$ and
$\bar\pi=\Psi_*(\mathcal H^{\delta_K}|_{F_K\cap J'})$ with $J'=\Psi^{-1}([b_1/2,b_2+b_1/2])$. (U) and (L) with $\beta=\delta_K$
follow from (F) (translates of $E_K$ are separated, so $\mathcal H^{\delta_K}|_{F_K}$ is Ahlfors regular too) and the
bi-Lipschitz property of $\Psi$ on $J'$: for $x=\Psi(\alpha)$, $\alpha\in F_K\cap[\alpha_1,\alpha_2]$, $\rho\le b_1/2$, the
interval $\Psi^{-1}(B(x,\rho))$ lies in $J'$ and contains $B(\alpha,\rho/\max_{J'}\Psi')$. Theorem C1 gives the claim
for $\pi$-a.e. $b$, i.e. for $\mathcal H^{\delta_K}$-a.e. $\alpha\in F_K\cap[\alpha_1,\alpha_2]$. Exhaust by countably many
$[\alpha_1,\alpha_2]$. ∎

**Corollary C1''.** For every $a\in(0,\frac12)$,
$$\dim_H\big\{b\in(0,b^*(a)):\ \log a/\log b\ \text{badly approximable and}\ P^{d_a+d_b}(C_a+C_b)>0\big\}=1 .$$
*Proof.* For large $K$, $\delta_K>d_a$ and $[0;K,K,\dots]\in E_K\cap(0,\delta_K/d_a-1)$ (since $\delta_K/d_a-1\to1/d_a-1>0$),
so the good set in $F_K$ has full $\mathcal H^{\delta_K}$-measure in a nonempty relatively open subset of $F_K$, which has
positive measure by (F). So it has dimension $\ge\delta_K$; $\Psi$ is locally bi-Lipschitz; let $K\to\infty$. ∎ [proved, using (F)]

**Instances.** $a=\frac18$ ($d_a=\frac13$): $\delta_3/d_a-1\approx1.117$, so the conclusion holds for
$\mathcal H^{\delta_3}$-a.e. $\alpha\in E_3$, i.e. for almost every (in the natural $\delta_3$-dimensional sense) ratio
whose partial quotients are all in $\{1,2,3\}$. With $K=2$: $\delta_2/d_a-1\approx0.594$, which covers
$\mathcal H^{\delta_2}$-a.e. $\alpha\in E_2\cap(0,0.594)$ (e.g. the part $[0;2,\ast]$ of $E_2$).

The same holds with $E_K$ replaced by $E_D=\{[0;c_1,c_2,\dots]:c_i\in D\}$ for any finite $D\subset\mathbb N$ with
$\#D\ge2$ and $\dim_HE_D>d_a(1+\alpha)$ on the relevant range (same proof; (F) holds for every such $D$).

**What this does not give.** The golden ratio $\alpha=1/\phi=[0;1,1,1,\dots]$ is the single point $E_1$; no Ahlfors-regular
measure of positive dimension charges it, and Theorem C1 is an almost-everywhere statement. The suggested fallback class
"quadratic irrationals" is countable, hence null for every such measure; nothing is proved for it. No explicit pair
follows [failed for explicit pairs]. The proof uses no arithmetic of $\alpha$ at all (any Ahlfors-regular parameter set of
dimension $>\sigma_+$ works), which is another way to see that transversality alone cannot single out explicit pairs.

### 2.3 A computable badly approximable ratio [proved]

The almost-everywhere statement can be made effective. This is the weakest sense of "explicit": an algorithm prints the
partial quotients of $\alpha$. It shows that what is missing for the golden pair is not existence inside the badly
approximable class but the recognition of a given closed-form number.

**Lemma C1-loc (localised bound).** Assume the hypotheses of Theorem C1 and in addition that $\pi$ is lower regular on
its support, $\pi(B(x,\rho))\ge c_\pi\rho^\beta$ for $x\in\operatorname{supp}\pi$, $0<\rho\le\rho_0\le b_1/2$, and that
$\bar\pi(B(x,\rho))\le C_\pi\rho^\beta$ for all $x,\rho$. Put $p=(1+\beta)/(\beta-\sigma_+)$ and
$C_8=\frac{b_1\ell_1}2+p+\log\frac3{2c_1}$ ($\ell_1=\log(1/b_1)$). There is $C_7<\infty$ such that for all
$x_0\in\operatorname{supp}\pi$, $0<\rho\le\rho_0/2$, $J=B(x_0,\rho)$ and $0<r\le r_\rho:=\min(\frac12,e^{-C_8/\rho})$,
$$\int_Jr^{-s(b)}\mathcal C_{\nu_b}(r)\,d\pi(b)\le C_7\,\pi(J).$$
*Proof.* $\Phi_1$: the pointwise bound gives $\le\frac{6}{(1-2a)c_1b_1^m}\pi(J)$. $\Phi_2$: fix $\varepsilon$ with
$|A|\ge2r$, $k\ge0$, $\varepsilon'$ with $K=k$, and $S$ as before; $\ell_k=\frac{b_1}{2(m+k)}$.
(a) $\ell_k\le\rho$. If $\pi(S\cap J)>0$ pick $x\in S\cap J\cap\operatorname{supp}\pi$; then
$B(x,\ell_k)\subset\tilde T_k(A)\cap B(x_0,2\rho)$ (Claim 1), so as in Claim 3,
$\pi(S\cap J)\le\frac{C_\pi}{c_\pi}\big(\frac{8r}{c_1b_1|A|}\big)^\beta\bar\pi(\tilde T_k(A)\cap B(x_0,2\rho))$; summing over
$k$ (Claim 2) gives $\le\frac{C_\pi}{c_\pi}(\cdot)^\beta N_*C_\pi(2\rho)^\beta\le C\big(\frac r{|A|}\big)^\beta\pi(J)$, and the
rest is the computation of Theorem C1. (b) $\ell_k>\rho$, i.e. $m+k<X:=\frac{b_1}{2\rho}$. If $T_k(A)\ne\emptyset$ then
$|A|\ge\frac{2c_1}3b_1^{m+k}>A_\rho:=\frac{2c_1}3b_1^{X}$. Use only (U): $\pi(S\cap J)\le C_\pi\big(\frac{4r}{c_1|A|}\big)^\beta$.
There are $<X$ such $k$, so this part is
$\le\frac{C_\pi}2C_2^{d_+}\big(\frac4{c_1}\big)^\beta X\,r^{-d_a}\,\mathbb E\big[(r/|A|)^{\beta-d_+};|A|>A_\rho\big]
\le C\rho^{-1}(r/A_\rho)^{\beta-\sigma_+}$ (the geometric sum over $j$ with $a^j\ge|A|>A_\rho$ is dominated by its last
term $\le A_\rho^{-(\beta-\sigma_+)}$). For $r\le A_\rho\rho^p$ this is $\le C\rho^\beta\le\frac C{c_\pi}\pi(J)$; and
$A_\rho\rho^p\ge e^{-C_8/\rho}$ for $\rho\le1$ because $\log(1/\rho)\le1/\rho$. ∎

**Corollary C1‴ (computable ratio).** Let $a\in(0,\frac12)$ be rational and $K\ge2$ with $\delta_K>d_a$ and
$E_K\cap(0,\delta_K/d_a-1)\ne\emptyset$ (for $a=\frac18$: $K=3$). There is a computable irrational $\alpha\in E_K$ (an
algorithm outputs its partial quotients, all $\le K$; in particular $\alpha$ is badly approximable) such that
$P^{d_a+d_b}(C_a+C_b)>0$ for $b=a^{1/\alpha}$.

*Proof.* Take a continued-fraction cylinder $Z_0$ of $E_K$ (the $\alpha\in E_K$ with prescribed first partial quotients)
with $\overline{Z_0}\subset(0,\delta_K/d_a-1)$, small enough that $\rho_{Z_0}\le\rho_0/2$ below; let $I$ be the convex hull of
$\Psi(Z_0)$, $\pi=\Psi_*(\mathcal H^{\delta_K}|_{Z_0})$, $\beta=\delta_K$, and $\bar\pi$ as in C1'. Here $\rho_0:=b_1/2$, so the
condition reads $\rho_{Z_0}\le b_1/4$. This is not circular: both sides depend only on $Z_0$, and the condition holds for
every deep enough cylinder inside a fixed one, since $\rho_{Z_0}\to0$ while $b_1$ stays bounded below. By (F) and bounded
distortion [standard], $\pi$ satisfies (U), $\bar\pi$ satisfies (L) and the upper bound, $\pi$ is lower regular on its
support for $\rho\le\rho_0$ (for $\rho\in[\rho_{Z_0},\rho_0]$ trivially, with constant $\pi(\mathbb R)/\rho_0^\beta$), and every
cylinder $Z\subset Z_0$ satisfies $\pi(\Psi(Z))\ge c\,\rho_Z^\beta$,
$\rho_Z:=\operatorname{diam}\Psi(Z)$. So Lemma C1-loc (with $J=B(x,\rho_Z)\supset\Psi(Z)$, $x\in\Psi(Z)\cap\operatorname{supp}\pi$) gives
$\int_{\Psi(Z)}F_r\,d\pi\le C_{10}\,\pi(\Psi(Z))$ for $r\le r_{\rho_Z}$, where $F_r(b)=r^{-s(b)}\mathcal C_{\nu_b}(r)$.
There are $\Lambda,\Lambda'$ with $|b^mB_b-b'^mB_{b'}|\le\Lambda|b-b'|$ (all digit sequences) and $|s(b)-s(b')|\le\Lambda'|b-b'|$
on $[b_1/2,b_2+b_1/2]$; hence $\mathcal C_{\nu_{b'}}(t)\le\mathcal C_{\nu_b}(t+\Lambda|b-b'|)$.

*Constants.* The algorithm uses the cylinder $Z_0$ (of level $\ell_0$), the integer $m$, a rational $L\ge8eC_{10}$, and rationals
$\hat\Lambda\ge\Lambda$, $\hat\Lambda'\ge\Lambda'$, $\hat C_8\ge C_8$. These are fixed constants hard-wired into the algorithm. Only
their existence is used, since computability of $\alpha$ only requires that some algorithm prints its partial quotients. So
the algorithm exists, but it is not exhibited: $C_{10}$, hence $L$, was never computed.

*Algorithm.* Put $r_0=\frac12$. The algorithm compares only rationals; the reals $\rho_Z$, $b_Z$ and $r_i^{s(b_Z)}$ enter only
through rational bounds computed to finite precision. Given $Z_{i-1}$ (of level $\ell_{i-1}$) and $r_{i-1}=2^{-n_{i-1}}$:
1. Compute a rational $\check\rho_{i-1}$ with $0<\check\rho_{i-1}\le\rho_{Z_{i-1}}$ (possible since $\rho_{Z_{i-1}}>0$), and put
   $q_i=2^{-\lceil2\hat C_8/\check\rho_{i-1}\rceil}$ and $r_i=\min(q_i/4,\,r_{i-1}/2)=2^{-n_i}$. Since $2^{-\lceil2x\rceil}\le e^{-x}$
   for $x>0$, $\hat C_8\ge C_8$, $\check\rho_{i-1}\le\rho_{Z_{i-1}}$ and $q_i\le\frac12$, we have $q_i\le r_{\rho_{Z_{i-1}}}$ ($r_\rho$
   increases with $\rho$). So $r_i\le\min(r_{\rho_{Z_{i-1}}}/4,\,r_{i-1}/2)$.
2. Put $\check\delta_i=\min\big(\frac{r_i}{4\hat\Lambda},\frac1{\hat\Lambda'n_i}\big)$. Then
   $\check\delta_i\le\delta_i:=\min\big(\frac{r_i}{4\Lambda},\frac1{\Lambda'\log(1/r_i)}\big)$, because $\log(1/r_i)=n_i\log2\le n_i$.
   For a cylinder $Z$ of level $\ell$ let $\hat\rho_Z$ be a rational with $\rho_Z\le\hat\rho_Z\le\rho_Z+2^{-\ell}$ (the endpoints
   of the convex hull of $Z$ are quadratic irrationals and $\Psi$ is computable). List, in a fixed order, the subcylinders
   $Z\subset Z_{i-1}$ of the least level $\ell\ge\ell_{i-1}$ at which all have $\hat\rho_Z\le\check\delta_i$. This level exists
   because $\hat\rho_Z\le\rho_Z+2^{-\ell}$ and the largest $\rho_Z$ at level $\ell$ tends to $0$ as $\ell\to\infty$. Every listed
   $Z$ has $\rho_Z\le\delta_i$.
3. For each listed $Z$ let $\alpha_Z=[0;c_1,\dots,c_\ell,\overline1]\in Z$ and $b_Z=\Psi(\alpha_Z)$. Compute a rational
   $\tilde b\in[\frac{b_Z}2,b_Z]$ with $b_Z-\tilde b\le\frac{r_i}{12\hat\Lambda}$ (by approximating $b_Z$ from below, which halts
   since $b_Z>0$; then $\tilde b\in[b_1/2,b_2]$, where $\Lambda$ applies), and the least integers $n,n'$ with $a^n\le\frac{r_i}{12}$
   and $\tilde b^{m+n'}\le\frac{r_i}{12}$. Let $\hat S$ be $A+\tilde b^mB_{\tilde b}$ with $A$ truncated after $n$ digits and
   $B_{\tilde b}$ after $n'$ digits. For every digit sequence,
   $|\hat S-(A+b_Z^mB_{b_Z})|\le a^n+\Lambda(b_Z-\tilde b)+\tilde b^{m+n'}\le\frac{r_i}4$. Let $U_Z=\mathbb P(|\hat S|\le\frac54r_i)$.
   This is an exact dyadic rational: a sum over the $3^{n+n'}$ strings of digit differences, each of probability a product
   of factors $\frac14,\frac12,\frac14$, with exact comparisons of rationals (the pruned enumeration of §3 computes the same
   number). Hence $\mathcal C_{\nu_{b_Z}}(r_i)\le U_Z\le\mathcal C_{\nu_{b_Z}}(\frac32r_i)\le\mathcal C_{\nu_{b_Z}}(2r_i)$.
4. *Soft test.* Let $y_Z=L\,r_i^{s(b_Z)}$ and compute a rational $\hat y_Z$ with $y_Z\le\hat y_Z\le\frac43y_Z$ (possible since
   $y_Z>0$). Accept as $Z_i$ the first listed $Z$ with $U_Z\le\frac32\hat y_Z$. Acceptance implies $U_Z\le2y_Z$, and $U_Z\le y_Z$
   implies acceptance.

Each of these computations halts: it consists of finitely many exact rational operations, evaluations of positive
computable reals to finite precision, and comparisons of rationals. So the test of step 4 halts for every listed $Z$, and
the scan cannot hang at an earlier $Z$.

*Accepted cylinders are good:* for $b\in\Psi(Z_i)$ we have $|b-b_Z|\le\rho_{Z_i}\le\delta_i$, so $\Lambda|b-b_Z|\le\frac{r_i}4$ and
$|s(b)-s(b_Z)|\le1/\log(1/r_i)$. Hence $\mathcal C_{\nu_b}(r_i/2)\le\mathcal C_{\nu_{b_Z}}(r_i)\le U_Z\le2Lr_i^{s(b_Z)}\le
2eLr_i^{s(b)}$, so $F_{r_i/2}(b)\le4e\,L$. *Some cylinder is accepted if $L\ge8eC_{10}$:* by Lemma C1-loc at radius
$4r_i\le r_{\rho_{Z_{i-1}}}$ and Markov's inequality, some $b^\star\in\Psi(Z_{i-1})\cap\operatorname{supp}\pi$ has
$F_{4r_i}(b^\star)\le2C_{10}$. The listed $Z$ partition $Z_{i-1}$; for the one containing $\Psi^{-1}(b^\star)$ we have
$\Lambda|b_Z-b^\star|\le\frac{r_i}4$ and $|s(b^\star)-s(b_Z)|\le1/\log(1/r_i)$, so $U_Z\le\mathcal C_{\nu_{b_Z}}(2r_i)\le
\mathcal C_{\nu_{b^\star}}(4r_i)\le2C_{10}(4r_i)^{s(b^\star)}\le8eC_{10}r_i^{s(b_Z)}\le y_Z\le\hat y_Z$. So this $Z$ passes the
test, unless an earlier one was accepted. Hence for such $L$ every step terminates and the algorithm runs forever. Since
$\rho_{Z_i}\le\delta_i\le\frac{r_i}{4\Lambda}\to0$, the nested cylinders shrink to a point $\alpha\in E_K$ whose partial quotients
it prints, and $F_{r_i/2}(\Psi(\alpha))\le4eL$ for all $i$. Lemma 4.1(i) of the paper and $C_a+b^mC_b\subset C_a+C_b$ give
$P^s>0$. ∎

(The algorithm is hopelessly slow: $r_i=e^{-C/\rho}$. Its existence is the point.)

### 2.4 Frostman measures: box counting at one scale suffices [proved]; exceptional set [conditional on (Reg)]

Write $N(E,\rho)$ for the least number of intervals of length $\rho$ covering $E$.

**Theorem C1-box.** Setting of Theorem C1 ($I=[b_1,b_2]$, $m$, $\beta\in(\sigma_+,1]$). Let $\pi$ be a finite Borel measure
carried by $I$ with (U) $\pi(B(x,\rho))\le C_\pi\rho^\beta$ for all $x,\rho$, and suppose that for some $\rho_i\downarrow0$
$$\text{(B)}\qquad N(\operatorname{supp}\pi,\rho_i)\le C_N\rho_i^{-\beta}.$$
Then, with $r_i=e^{-1/\rho_i}$, $\sup_i\Phi_\pi(r_i)<\infty$; hence $P^{s(b)}(C_a+C_b)>0$ for $\pi$-a.e. $b$.

*Proof.* $\Phi_1$ as in Theorem C1. For $\Phi_2$ fix $\varepsilon$ with $|A|\ge2r$ and $j=J(\varepsilon)$, so
$(1-2a)a^j\le|A|\le a^j$ and $j\le j_r$ ($a^{j_r}\ge2r>a^{j_r+1}$).
(i) If $T_k(A)\ne\emptyset$ then $b_1^{m+k}\le\frac{3a^j}{2c_1}$ and $b_2^{m+k}\ge\frac{(1-2a)a^j}2$, so $m+k\in[h_j,H_j]$ with
$h_j,H_j\asymp j+1$ (constants depending on $a,I,m$).
(ii) Cover $\operatorname{supp}\pi$ by $N(\operatorname{supp}\pi,\rho)$ intervals $Q$ of length $\rho:=b_1/(2H_j)\le\ell_k$. If
$T_k(A)$ and $T_{k'}(A)$ both meet $Q\cap\operatorname{supp}\pi$, at $x$ and $x'$, then $|x-x'|\le\ell_k$, so
$x'\in\tilde T_k(A)\cap\tilde T_{k'}(A)$ (Claim 1) and $|k-k'|\le N_*-1$ (proof of Claim 2), so at most $\lfloor N_*\rfloor$
indices per interval $Q$. Hence at most $\lfloor N_*\rfloor N(\operatorname{supp}\pi,\rho)$ indices $k$ have
$T_k(A)\cap\operatorname{supp}\pi\ne\emptyset$.
(iii) For those $k$ and every $\varepsilon'$ with $K=k$, Lemma 5.2 and (U) give $\pi(S)\le C_\pi(4r/(c_1h_j|A|))^\beta$. With the
paper's bound $2^{-k-1}r^{-s(b)}\le\frac12r^{-d_a}(C_2|A|/r)^{d_+}$ on $T_k(A)$,
$$\mathbb E_{\varepsilon'}\!\int_I\mathbf 1\{|A+b^mB_b|\le r\}r^{-s(b)}d\pi(b)\le C\,L_j\,r^{-d_a}\Big(\frac r{|A|}\Big)^{\beta-d_+},
\qquad L_j:=N\big(\operatorname{supp}\pi,\tfrac{b_1}{2H_j}\big)\,h_j^{-\beta}.$$
(iv) Average over $\varepsilon$: $2^{-j-1}r^{-d_a}(r/((1-2a)a^j))^{\beta-d_+}\le C(r/a^j)^{\beta-\sigma_+}\le Ca^{(j_r-j)(\beta-\sigma_+)}$, so
$\Phi_2(r)\le C\sum_{j\le j_r}L_j\,a^{(j_r-j)(\beta-\sigma_+)}$.
(v) Always $L_j\le C(j+1)^{1-\beta}$ (as $N(E,\rho)\le|I|/\rho+1$). For $r=r_i$ and $j\in[j_r/2,j_r]$ we have
$H_j\asymp j_r\asymp1/\rho_i$, so $\frac{b_1}{2H_j}\ge c_*\rho_i$ and $N(\operatorname{supp}\pi,\frac{b_1}{2H_j})\le(1+c_*^{-1})C_N\rho_i^{-\beta}$,
i.e. $L_j\le C$. Hence $\Phi_2(r_i)\le\frac{C}{1-a^{\beta-\sigma_+}}+Cj_r^{2-\beta}a^{j_r(\beta-\sigma_+)/2}$, bounded in $i$.
(vi) Fatou along $(r_i)$ and Lemma 4.1(i), as in Theorem C1. ∎

So the $(\log1/r)^{1-\beta}$ loss of a merely Frostman $\pi$ comes only from the $A$-levels $j$ close to $j_r$, and it
disappears at every scale $r$ at which $\operatorname{supp}\pi$ has the "right" box count at the single parameter scale
$\asymp1/\log(1/r)$. Theorem C1 is the case where (B) holds at all scales.

**(Reg$_\beta$)** [to prove in general]. *Every compact $K\subset\mathbb R$ with $\dim_HK>\beta$ contains a compact $G$ carrying a
nonzero measure $\pi$ with $\pi(B(x,\rho))\le C\rho^\beta$ and $N(G,\rho_i)\le C\rho_i^{-\beta}$ for some $\rho_i\downarrow0$.*

**Corollary C1-exc** [conditional on (Reg$_\beta$) for all $\beta<1$]. For every $I=[b_1,b_2]\subset(0,b^*(a))$,
$\dim_H\{b\in I:P^{s(b)}(C_a+C_b)=0\}\le d_a+d_{b_2}$; in particular the exceptional set near $b$ has dimension $\le s(b)$.

*Proof.* With $F_r(b)=r^{-s(b)}\mathcal C_{\nu_b}(r)$ as in §2.3: if $P^{s(b)}(C_a+C_b)=0$ then
$P^{s(b)}(\operatorname{supp}\nu_b)=0$, so by Lemma 4.1(ii) $b\in X'=\{b\in I:F_r(b)\to\infty\ (r\to0)\}$. $X'$ is Borel:
$b\mapsto F_{c^n}(b)$ is upper semicontinuous ($|A+b^mB_b|\le r$ is a closed condition and the variables depend continuously
on $b$), and (transfer) reduces $r\to0$ to $r=c^n$. If $\dim_HX'>\beta>\sigma_+$, then $X'$ contains a compact $K$ with
$\dim_HK>\beta$ [standard: a Borel set of positive $\mathcal H^t$-measure contains a compact set of positive
$\mathcal H^t$-measure]. (Reg$_\beta$) gives $G\subset K$ and $\pi$, and Theorem C1-box gives $\liminf_rF_r(b)<\infty$ for
$\pi$-a.e. $b\in G\subset X'$, a contradiction. ∎

**(Reg$_\beta$) for uniform Cantor sets [proved].** Let $K$ be given by a spherically symmetric subtree of the dyadic tree:
every vertex of level $n-1$ has $N_n\in\{1,2\}$ children. Put $F(n)=\sum_{j\le n}\log_2N_j$; then
$\dim_HK=\liminf F(n)/n>\beta$, so $F(n)-\beta n\to\infty$. Let $M_n=\max_{m\ge n}(\beta m-F(m))$ (finite, nonincreasing,
$M_0\ge0$) and $F'(n)=\lceil F(n)+M_n-M_0\rceil$, so $F'(0)=0$. Then $F'(n)\ge\beta n-M_0$ (take $m=n$), and the increments of
$F'$ lie in $\{0,\dots,F(n)-F(n-1)\}$ (those of $F+M$ lie in $[0,F(n)-F(n-1)]$, and $F(n)-F(n-1)\in\{0,1\}$), so $F'$ is the
profile of a spherically symmetric subtree $G$. At every "future-minimum time" $n$ of $F(n)-\beta n$ (i.e. $M_n=\beta n-F(n)$;
there are infinitely many, since $F(n)-\beta n\to\infty$) we get $F'(n)\le\lceil\beta n\rceil$. The uniform measure $\pi$ on $G$
gives each level-$n$ interval mass $2^{-F'(n)}\le2^{M_0}2^{-\beta n}$, hence $\pi(B(x,\rho))\le3\cdot2^{M_0+\beta}\rho^\beta$, and
$N(G,2^{-n})\le2^{F'(n)}\le2\cdot2^{\beta n}$ at the future-minimum times. ∎

For general compact sets we expect (Reg$_\beta$) to follow from a Bourgain-type uniformisation of the dyadic tree: a
spherically symmetric subtree (in some base $2^T$) of dimension $>\beta$ would reduce it to the case above. We did not prove
this; the difficulty is to make the block-wise uniformisations consistent across blocks without compounding losses. Note
that the same exponent $\beta$ must appear in the Frostman bound and in the box count, so one cannot simply restrict a
Frostman measure of a larger exponent to its heaviest intervals. With (Reg$_\beta$) the exceptional-set bound would be complete.

---

## 3. Numerics for the golden pair and for rational controls [numerical]

Code: `code_C/golden_fixed.py` (exact fixed-point integer arithmetic on the grid $2^{-600}$, pruned enumeration as in
A's `bb.py`, equal partial sums merged; the bracket $P(|S|\le r-T-\text{err})\le\mathcal C(r)\le P(|S|\le r+T+\text{err})$ is
rigorous for the pair $(a,\tilde b)$, $\tilde b$ a 160-digit rational approximation of $b$; at the depths used,
$|\tilde b^k-b^k|\ll a^n$). `code_C/golden_E.py` is the same with A's double-double `corr_bb` (reliable only for
$r\gtrsim10^{-27}$); it agrees with the fixed-point run to all printed digits wherever both were run ($n\le34$ for
golden8 and silver8, $n\le24$ for golden20). Outputs `code_C/out_fixed_*.txt` (and `out_*.txt` from `golden_E.py`).
Each run takes seconds: the number of surviving partial sums stays below $1.2\cdot10^4$ for the irrational pairs.

| pair ($r=a^n$) | $\alpha$ | $s$ | depth | $E(a^n)$ range (lower–upper brackets) | slope of $\log E$ per level (LS fit, $n\ge10$) |
|---|---|---|---|---|---|
| golden8: $a=\frac18$, $b=8^{-\phi}\approx0.034576$ | $1/\phi=[0;\bar1]$ | 0.5393 | $n\le150$ ($r\approx3\cdot10^{-136}$) | $[0.581,\,1.098]$ | $-0.00002\pm0.00029$ |
| silver8: $a=\frac18$, $b=8^{-(1+\sqrt2)}$ | $\sqrt2-1=[0;\bar2]$ | 0.4714 | $n\le150$ | $[0.545,\,1.036]$ | $0.00000\pm0.00028$ |
| golden20: $a=\frac1{20}$, $b=20^{-\phi}$ | $1/\phi$ | 0.3744 | $n\le100$ ($r\approx8\cdot10^{-131}$) | $[0.529,\,0.969]$ | $+0.00006\pm0.00051$ |
| control $\alpha=\frac12$: $a=\frac18$, $b=\frac1{64}$ | $1/2$ | 0.5 | $n\le150$ | $[0.92,\ 1.5\cdot10^7]$ | $+0.11157\pm0.00004$ |
| control $\alpha=\frac23$: $b=8^{-3/2}$ | $2/3$ | 0.5556 | $n\le43$ (stopped: $2\cdot10^7$ survivors, since $\tilde b$ is irrational the exact coincidences do not merge) | $[0.675,\,2.273]$ | $+0.0205\pm0.0028$ |
| control $\alpha=\frac35$: $b=\frac1{32}$ | $3/5$ | 0.5333 | $n\le150$ | $[0.67,\,1.32]$ | $+0.00209\pm0.00026$ |
| control $\alpha=\frac58$: $b=8^{-8/5}$ | $5/8$ | 0.5417 | $n\le150$ | $[0.62,\,0.95]$ | $+0.00006\pm0.00027$ |

Block means of the upper bracket for golden8 over $n\in[1,25],[26,50],\dots,[126,150]$: $0.734,0.721,0.729,0.767,0.717,0.722$.

**Reading.**
1. For the golden and silver pairs, $E(a^n)$ stays in $[0.53,1.10]$ down to $r\approx10^{-136}$, with no trend. This is
   consistent with $\sup_nE(a^n)<\infty$ (which would give $P^s>0$ by the paper's Lemma 4.1). [numerical]
2. **Caveat (important).** For rational $\alpha=p/q$ (where $P^s=0$: the paper's proposition on rational $\theta$, A §3.2) the growth rate predicted by the
   single exact coincidence $(1-a)\sum_{i<q}a^i=1-a^q=1-b^p=(1-b)\sum_{k<p}b^k$ (two of the $2^{p+q}$ maps of the
   self-similar IFS of ratio $a^q$ coincide, so $\sum_dp_d^2=2^{-(p+q)}(1+2^{1-p-q})$) is
   $\gamma(p/q)=\frac1q\log(1+2^{1-p-q})$ per $a$-level: $0.1116$, $0.0202$, $0.0016$, $0.00003$ for
   $\frac12,\frac23,\frac35,\frac58$. The fits match for $\frac12$ and $\frac23$, are of the right order for $\frac35$, and for
   $\frac58$ the predicted growth over 150 levels is a factor $1.005$, invisible. So **at the accessible depths the golden pair
   is numerically indistinguishable from the rational pair $\alpha=5/8$, whose packing measure is zero.** The numerics are
   evidence only against *fast* growth; they cannot separate "bounded" from "growth at rate $\le10^{-4}$ per level".
3. Heuristic consequence for the Liouville side [heuristic only]. Near a convergent $p_k/q_k$ the pair imitates the
   rational pair: the block coincidence above holds at depth $iq_k$ with relative error $\approx i\,\ell_b\|q_k\alpha\|$, so at
   scale $a^n$ it is usable in the last $\approx\log_{1/a}q_{k+1}$ levels above $a^n$, and only while $n\lesssim q_kq_{k+1}$
   (accumulated phase $<1$). The gain is $\approx\exp\big(\frac{2^{1-p_k-q_k}}{q_k}\min(n,\log_{1/a}q_{k+1})\big)$, large only if
   $\log q_{k+1}\gg q_k2^{p_k+q_k}$. **Even then the gain is confined to windows of depth**: for
   $n\in[q_kq_{k+1},\,q_{k+1}2^{p_{k+1}+q_{k+1}}]$ approximation $k$ has expired and approximation $k+1$ has not yet
   accumulated enough periods, so nothing is forced there. The corner mechanism of A's Prop. 6.4 (weight $O(1)$ per visit,
   needs only $\beta(\alpha)=\infty$) is also confined: for $\alpha\approx p_k/q_k$ the orbit $j\alpha$, $j$ in a fixed class
   mod $q_k$, drifts by $|\alpha-p_k/q_k|\approx1/(q_kq_{k+1})$ per step of $j$, and some class passes the corner $x_*$ at
   $j=J_k\approx\theta_kq_{k+1}$ ($\theta_k\in[0,1)$ fixed by $x_*$); then
   $N(a^n)\approx\frac1{q_k}\log_{1/a}\frac{q_kq_{k+1}}{n-J_k}$, so $N(a^n)>M$ only for $0\le n-J_k\lesssim q_kq_{k+1}e^{-cMq_k}$,
   and this approximation contributes $O(M)$ elsewhere. So both known mechanisms give $\limsup_nE(a^n)=\infty$ for suitable Liouville
   $\alpha$, but neither forces $E(r)\to\infty$, which a zero packing measure would require (paper Lemma 4.1(ii)). Note also that the rational-pair coincidences are exponentially light in the
   denominator: if $c=a^{1/p}$ is transcendental, an exact coincidence $(1-a)P(a)=(1-\hat b)Q(\hat b)$, $\hat b=a^{q/p}$,
   $P,Q$ with coefficients in $\{-1,0,1\}$, is the polynomial identity $(1-x^p)P(x^p)=(1-x^q)Q(x^q)$; both sides lie in
   $\mathbb Z[x^{pq}]$, which forces $P(y)=(1+y+\dots+y^{q-1})R_1(y^q)$ and similarly for $Q$, so $P$ has $\ge q$ and $Q$
   has $\ge p$ nonzero coefficients and the coincidence has weight $\le2^{-(p+q)}$ [proved, one line; algebraic $a$ not
   checked in general]. For a self-similar set with a
   Liouville translation parameter, Orponen's mechanism produces infinite lower densities; for $C_a+C_b$ we see no analogue.
   For badly approximable $\alpha$ both mechanisms produce only $O(1)$; the obstruction there is the deep spikes of §1.5.
   No irrational pair with $P^s=0$ was found or proved [failed to find; nothing to record with proof].

---

## 4. What is missing for an explicit pair

### 4.1 Fourier form of the target [proved; standard]

**Lemma C4.1.** For every finite Borel measure $\nu$ on $\mathbb R$ and $r>0$ (with $\hat\nu(\xi)=\int e^{-2\pi ix\xi}d\nu$),
$$\tfrac4{\pi^2}\,\mathcal C_\nu(r/2)\ \le\ r\int_{-1/r}^{1/r}|\hat\nu(\xi)|^2d\xi\ \le\ C_0\,\mathcal C_\nu(r),\qquad\text{and}\qquad\mathcal C_\nu(2r)\le8\,\mathcal C_\nu(r),$$
with an absolute constant $C_0$. Hence, with $\nu=\mu_a*\mu_b$ and $|\hat\mu_a(\xi)|=\prod_{j\ge0}|\cos(\pi(1-a)a^j\xi)|$,
$$E(r)\ \asymp\ r^{1-s}\int_{-1/r}^{1/r}\prod_{j\ge0}\cos^2\!\big(\pi(1-a)a^j\xi\big)\prod_{k\ge0}\cos^2\!\big(\pi(1-b)b^k\xi\big)\,d\xi$$
up to absolute constants, at every scale $r$.

*Proof.* Let $\rho=\nu*\tilde\nu$, so $\mathcal C_\nu(t)=\rho([-t,t])$ and $\hat\rho=|\hat\nu|^2\ge0$. (i) Doubling: with
$\Delta(x)=(1-|x|/r)_+$ ($\hat\Delta\ge0$), $\mathbf 1_{[t-r/2,t+r/2]}\le2\Delta(\cdot-t)$ and
$\int\Delta(x-t)d\rho\le\int\hat\Delta|\hat\nu|^2=\int\Delta\,d\rho\le\rho([-r,r])$; cover $[-2r,2r]$ by four intervals of
length $r$. (ii) Lower bound: $\phi(x)=(\frac{\sin\pi x}{\pi x})^2\ge\frac4{\pi^2}$ on $[-\frac12,\frac12]$,
$\hat\phi=(1-|\xi|)_+$, and $\iint\phi(\frac{x-y}r)d\nu d\nu=r\int|\hat\nu|^2\hat\phi(r\xi)d\xi$. (iii) Upper bound:
$\psi(x)=\phi(2x)^2$ has $\hat\psi\ge0$, $\hat\psi\ge c>0$ on $[-1,1]$, $0\le\psi(x)\le\min(1,(2\pi x)^{-4})$; so
$cr\int_{|\xi|\le1/r}|\hat\nu|^2\le\iint\psi(\frac{x-y}r)d\nu d\nu\le\mathcal C_\nu(r)+\sum_{l\ge1}(\pi2^l)^{-4}\mathcal C_\nu(2^lr)$,
and $\mathcal C_\nu(2^lr)\le8^l\mathcal C_\nu(r)$ by (i). Finally $E(r/2)\ge2^{s-3}E(r)$ by (i). ∎

So the target for a fixed pair is: **the multiplicative Riesz products of bases $1/a$ and $1/b$ are uncorrelated up to a
constant factor along some sequence of scales**,
$$\liminf_{R\to\infty}R^{s-1}\int_{-R}^R\prod_{j\ge0}\cos^2\!\big(\pi(1-a)a^j\xi\big)\prod_{k\ge0}\cos^2\!\big(\pi(1-b)b^k\xi\big)d\xi<\infty .$$
For the golden pair this is a statement about the joint behaviour of $\xi8^{-j}$ and $\xi8^{-k\phi}$ modulo $1$.
Nazarov–Peres–Shmerkin (Theorem 1.1, correlation dimension) give the exponent-level version
$\int_{-R}^R(\cdots)=R^{1-s+o(1)}$ for every irrational $\alpha$; nothing at the level of constants is known for any
fixed pair.

### 4.2 The smallest missing lemma

By Corollary C1.2' and Lemma C4.1 the following are equivalent for badly approximable $\alpha$ (up to constants and
scale shifts): B's SNR; ML-E$_{\liminf}$; $\liminf_N\frac1N\sum_{n\le N}E(a^n)<\infty$; the scale-averaged Fourier bound
$\liminf_N\frac1N\int_{1}^{a^{-N}}R^{s-1}\big(\int_{-R}^R(\cdots)\big)\frac{dR}R<\infty$. Each implies $P^s>0$ (B's chain, rechecked
in §1.1). The weakest single statement we can isolate that would settle the golden pair is therefore

> **(Missing lemma, golden pair)** $\liminf_{N\to\infty}\frac1N\sum_{n\le N}E(8^{-n})<\infty$ for $a=\frac18$, $b=8^{-\phi}$.
> [to prove]

(The pointwise version $\liminf_nE(8^{-n})<\infty$ also suffices and is formally weaker, but we see no route to it that
does not go through the averaged one.) By §1.3–1.4 the main-corner (two-term) part of this sum is bounded [proved]; what
remains is the contribution of the heavy points $\omega_{u,v}$ of all depths (§1.5).

### 4.3 Why explicit pairs are out of reach of the available arithmetic [assessment, with the facts used tagged]

- *Separation and second moments are not enough* (B's Example 5.4; §1.5) [proved by B, rechecked].
- *Golden-type pairs.* $a=\frac18$ is rational and $b=8^{-\phi}=2^{-3\phi}$ is transcendental (Gelfond–Schneider)
  [cited]. The heavy points are $\omega_{u,v}=\frac1{\ell_b}\log\frac{x_u}{y_v}$ with $x_u\in\mathbb Q$ and $y_v$ a
  signed-digit polynomial in $b$. Controlling how often $j/\phi$ mod 1 comes within $a^{m+L}$ of the $\asymp a^{-ms}$ (in
  weight) heavy points of depth $m$ is a question about the joint $8$-adic structure of the numbers $8^{-k\phi}$; linear
  forms in logarithms do not apply because $\log y_v(b)$ is not a logarithm of an algebraic number.
- *Algebraic pairs.* If $a,b$ are both algebraic, Baker–Wüstholz bounds each near-relation individually (B's Prop. 5.2),
  but not their number. Moreover $\alpha=\log a/\log b$ is then transcendental, and, to our knowledge, for no such
  $\alpha$ (e.g. $\log2/\log3$) is it known whether $\alpha$ is badly approximable [cited, to our knowledge]; so even L10
  cannot be invoked.

So every explicit pair currently available either has a badly approximable ratio and a transcendental parameter (no
arithmetic control of multi-term relations), or algebraic parameters and a ratio whose continued fraction is unknown.
This is a structural reason, not a proof of impossibility.

---

## 5. Failed or abandoned routes

1. L10 + three-distance + second moment (the suggested route): controls finitely many targets only; Paley–Zygmund points
   the wrong way (§1.5). [failed]
2. Removing $\log^*n$ from L10: unnecessary for lower limits (Prop. C1.4) and does not touch the deep spikes. [failed as a
   route; the factor is harmless, proved]
3. Using the tightness criterion (paper Lemma 4.2) instead of $E$: a near-relation of pattern $(u,v)$ at position
   $(j,k)$ adds $O(1)$ rectangles to $M_n(p)$ for the points $p$ that carry the pattern, a set of $\eta$-measure
   $\asymp2^{-\#u-\#v}$; patterns at disjoint positions are independent, so $M_n-1$ behaves like a sum of weakly dependent
   indicators with mean $\asymp E(a^n)$. Heuristically tightness and boundedness of $E$ fail together here. [heuristic;
   not proved]
4. Fixed $\alpha$, varying $a$ (transversality along the curve $\log a/\log b=\alpha$): the gain $1/(m+K)$ of the paper's
   Lemma 5.2 disappears, because $\frac{d}{d\log a}\log(b^{m+K}/a^J)=\frac{m+K}\alpha-J=O(1)$ on the relevant pairs
   ($a^J\asymp b^{m+K}$); the sum over $K$ then diverges logarithmically. [failed]
5. Exceptional-set dimension $\le\sigma_+$ via "every set of dimension $>t$ contains an Ahlfors $t$-regular subset": that
   statement is false (Cantor sets with rare gap levels). With Frostman measures the proof of Theorem C1 loses
   $(\log1/r)^{1-\beta}$ at a fixed scale, but by Theorem C1-box (§2.4) a box-counting bound at one parameter scale per $r$
   removes the loss; what remains is the regularisation statement (Reg$_\beta$), proved here only for uniform Cantor sets.
   [failed as stated; the dimension bound is [conditional on (Reg$_\beta$)]]
6. Self-similar subsets with the open set condition of dimension $s$ inside $C_a+C_b$: impossible, since they would have
   $\mathcal H^s>0$ while $\mathcal H^s(C_a+C_b)=0$ (Eroğlu). [failed, one line]
7. Proving $P^s=0$, or even $E(r)\to\infty$, for an explicit Liouville-type $\alpha$: both the rational-imitation
   mechanism and the corner mechanism of A's Prop. 6.4 act only in windows of depth, and between consecutive convergents
   there are depth ranges where neither forces growth (§3, item 3). So they give $\limsup E=\infty$ only, not
   $\Theta^s_*(\nu,\cdot)=\infty$ a.e., let alone at every point. [failed; heuristic analysis only]

---

## 6. Status

| claim | tag | where |
|---|---|---|
| B's chain SNR ⟹ LL ⟹ ML ⟹ $P^s>0$ (badly approximable $\alpha$) | [proved, rechecked] | §1.1 |
| SNR sum $\le C\int_{a^N/2}^{1/2}E\,dt/t$ (all pairs) | [proved] | Prop. C1.2 |
| SNR ⟺ ML-E$_{\liminf}$ (badly approximable $\alpha$): SNR is a reformulation, not a reduction | [proved] | Cor. C1.2' |
| L10 consistent with SNR; main-corner part of SNR is $O(1)$; each heavy point costs $O(2^{-\#u-\#v})$ | [proved] | Prop. C1.3 |
| Corner count has bounded Cesàro means; $\log^*n$ harmless for $\liminf$ | [proved] | Prop. C1.4 |
| Theorem C1: AR parameter measures of dimension $>\sigma_+$ ⟹ $P^s>0$ a.e. | [proved] | §2.1 |
| C1': $\mathcal H^{\delta_K}$-a.e. $\alpha\in F_K\cap(0,\delta_K/d_a-1)$ gives $P^s>0$ ($a=\frac18$: a.e. $\alpha\in E_3$) | [proved, using standard fact (F)] | §2.2 |
| C1'': good $b$ with badly approximable ratio have Hausdorff dimension $1$ | [proved, using (F)] | §2.2 |
| C1‴: a computable badly approximable $\alpha$ with $P^s>0$ | [proved, using (F)] | §2.3 |
| Theorem C1-box: Frostman exponent $>\sigma_+$ plus box count $\lesssim\rho_i^{-\beta}$ at scales $\rho_i\to0$ ⟹ $P^s>0$ a.e. | [proved] | §2.4 |
| (Reg$_\beta$) for uniform (spherically symmetric) Cantor sets | [proved] | §2.4 |
| Exceptional set has dimension $\le d_a+d_{b_2}$ on $[b_1,b_2]$ | [conditional on (Reg$_\beta$) for general compact sets] | Cor. C1-exc |
| $E\asymp$ Fourier integral of the two Riesz products | [proved; standard] | Lemma C4.1 |
| Golden pair: $E(8^{-n})\in[0.58,1.10]$, $n\le150$, no trend; indistinguishable from the rational pair $\alpha=5/8$ | [numerical] | §3 |
| Golden pair $P^s>0$ (missing lemma 4.2) | [to prove] | §4.2 |
| Any irrational pair with $P^s=0$ | [to prove]; heuristics say known mechanisms give only $\limsup E=\infty$ | §3, §5 |

