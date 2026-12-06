# Hostile audit (with literature duty) — turan-constant (P004-Q5)

**Role.** Hostile auditor and literature check. **Date:** 2026-12-06.

**Audited version.**
- `constructor_A.md`: 26 986 bytes, modified 2026-12-06 17:42.
- The claims ledger in `NOTE.md` §7: 8 215 bytes, modified 17:41.

**Notation.** As in NOTE §2. With $J=[-1,1]$ and $I=[-1,x_0]$, the far end is $x_0=2r-1$. $V(\lambda;x_0)$ is the exact extremal value of constructor_A §4. So EC (S3) holds iff $V(\lambda;x_0)\le T_{n-1}(x_0)$ for all $\lambda$ and all $x_0>1$.

**Scratch code.** Kept in `/tmp/audit_tc/`, not in the repository; §8 lists the scripts.
- Floating-point optimisation (a second-order cone program) was used only to *find* candidates.
- Every number called **certified** below comes from a solver-free evaluation of an explicit exponential sum in 30–40-digit arithmetic. The sampling error is bounded by a Lipschitz bound.

## 0. Verdicts and novelty

| Claim (constructor_A.md) | Verdict | Novelty |
|---|---|---|
| TC1: $M_2(r)=2r-1$, $A_2=2$ (§1) | VALID | NEW AS FAR AS WE CAN TELL (elementary, plausibly folklore) |
| Theorem A and Corollary A1, $\lim_{\kappa\to0}A_\infty(\kappa)=4$ (§2) | VALID | NEW AS FAR AS WE CAN TELL |
| Theorem A′, sharp growth rate $\rho(r)$ for fixed $r$ (§3) | VALID | NEW AS FAR AS WE CAN TELL |
| Theorem B, local exactness near the polynomial limit (§4) | VALID WITH FIXES (minor; §4 below) | NEW AS FAR AS WE CAN TELL |
| Proposition 6.1, far outlier (§6.1) | VALID | NEW AS FAR AS WE CAN TELL (elementary) |
| TC4 / §5 observations (i)–(iii), used as support for EC; NOTE §7 "S3 (EC): open, supported by TC3 and TC4" | **INVALID: EC is false for every $n\ge3$** | the disproof is NEW AS FAR AS WE CAN TELL |

**Main finding.** The exact conjecture $M_n(r)=T_{n-1}(2r-1)$ (S3) is false for every $n\ge3$. It is true for $n=2$ by TC1. The evidence:
- a certified three-frequency counterexample at $r=1.025$ (§6.1);
- certified counterexamples for $n=4$ and $n=5$ (§6.2);
- a short analytic proof for all $n\ge3$ (Proposition H, §6.3).

Numerically, the failure is confined to $r$ close to 1. No family tested shows a violation at any tested ratio $r\ge1.075$ (the tested values are $r\in\{1.075,1.1,1.25,2,5,17\}$). It does not touch S1, S2, Theorems A, A′, B, Proposition 6.1, Lemma O or Lemma Z (§6.5).

## 1. TC1 (§1) — VALID
All steps re-derived.
- **Reduction.** Take $q=\mathrm{Re}(\xi p)$ with $\xi p(x_0)=|p(x_0)|$. Then $|q|\le|p|$ and $q(x_0)=|p(x_0)|$, so the ratio can only increase.
- **Lemma 1.1.**
  - $\{d<h/2\}$ is a disjoint union of open intervals of length $h$, since $h<\pi$. A closed interval of length $h$ cannot lie inside one of them, so $w\ge h/2$.
  - $d$ is 1-Lipschitz, which gives $d\le(2r-1)w$ on $V_I$.
  - $\sin x/x$ decreases on $(0,\pi]$, and Jordan's inequality handles the case $sw>\pi/2$.
- **Lower bound.** The functions $p_\varepsilon\to 2t/\ell-1$ uniformly on $I$.
- **Consequence.** $M_2(r)=T_1(2r-1)$, so EC holds for $n=2$.

The $n=2$ check of Theorem B (§4 below) reproduces the exact extremal $\sin(\omega x/2)/\sin(\omega/2)$ to second order.

## 2. Theorem A and Corollary A1 (§2) — VALID

### 2.1 Line-by-line checks
- **(H).** Order $\le1$ implies genus $\le1$ and $\sum|z_j|^{-2}<\infty$; the $E_1$ form holds, including the genus-0 rewriting.
- **(L).** This is Nazarov 1993, Lemma 1.3; statement and proof checked in the TeX of the paper (`data/pdf/arch_paper.tex`, lines 888–893 and 1046–1093). The constructor's extra hypothesis "all $c_k\ne0$" is harmless. The corollary $\#\{|\mathrm{Re}\,z_j-a|\le x\}\le n-1+\Lambda x/\pi$ is correct.
- **(L′).** The real exponential sum $q(s)=\sum_k\mathrm{Im}(\bar\xi c_ke^{i\lambda_kx_*})e^{-\lambda_ks}$ has at most $n-1$ real zeros, the zero at $s_1$ included (Pólya–Szegő V.75). So there are at most $n-1$ closed pieces, each turning the argument by at most $\pi$.
- **(C).** Apply the real Chebyshev inequality to $\mathrm{Re}(\xi P)$. Also $T_m(2r-1)\le\rho^m\le(4r-2)^m$.
- **(2.1).** Correct: $R\neq0$ on $I$, because the far zeros have $|\mathrm{Re}\,z_j|>W\ge L$.
- **Lemma 2.1.** Correct. The Stieltjes integration by parts drops $-W^{-2}\mathcal N(W)\le0$.
- **(2.2).** $\frac{d}{dz}\log E_1(z/z_j)=\frac{z}{z_j(z-z_j)}$, and $|z-z_j|\ge(1-W'/W)|\mathrm{Re}\,z_j|$.
- **(2.3).** $\mathrm{osc}_I\le\frac{\Sigma_W}{1-\theta}(L/2)^2=\frac{\theta^2W^2\Sigma_W}{1-\theta}$ and $2\theta^2W=\theta L$.
- **(2.4).**
  - The argument increment of $e^{\beta z}$ along the segment is $2\omega\,\mathrm{Re}\,\beta$.
  - $|\Delta\arg Q|\le\pi N$.
  - $|\Delta\arg R|\le\Sigma_W(2\eta\omega+\omega^2)/(1-\eta/W)$.
  - Letting $\eta\to0$ is legitimate because $\beta$ does not depend on $x_*$. Optimising over $\omega$ gives the bound.
  - AM–GM gives $\sqrt{(2u+v)(u+2v)}\le\frac32(u+v)$.
- **(2.5).**
  - By (L) centred at $a$, $d_{(i)}\ge\pi(i-n+1)/\Lambda$.
  - $\log(4r)/r\le\log4$ on $[1,\infty)$.
  - $\sum_{k\le M}\log(1+b/k)\le\int_0^M=M\log(1+b/M)+b\log(1+M/b)$, with $M/b=1/(4\theta)$.
- **Constants.** $3\sqrt\pi+1=6.3174<6.4$, and $\frac{\log4+3}{\pi}+\frac3{2\sqrt\pi}=1.3962+0.8463=2.2425<2.3$.
- **Corollary A1.** The exponent is correct for $\theta=\kappa\le\frac12$. The lower bound $4\cdot2^{-1/(n-1)}$ follows from $T_{n-1}(2r-1)\ge\rho(r)^{n-1}/2$ and $\rho(r)/r\to4$.
- **Uniformity in $r$.** Confirmed: the only $r$-dependence is $(4r)^{n-1}$ and $\log(4r)/r\le\log 4$.

### 2.2 Stress test (floating point, evidence only)
I ran 1500 random sums with commensurable frequencies $\lambda_k=\delta m_k$, whose zeros are explicit. All intermediate inequalities hold with margin:

| Quantity | Worst case over the trials |
|---|---|
| (zeros counted) − (Langer bound) | ≤ −0.03 |
| $\Sigma_W$ / (Lemma 2.1 bound) | ≤ 0.61 |
| $\lvert\mathrm{Re}\,\beta\rvert$ / its bound | ≤ 0.46 |
| $\mathrm{osc}_I\log\lvert R\rvert$ / (2.3) bound | ≤ 0.28 |
| slack in (2.5), in log | ≥ 1.44 |
| slack in the final bound, in log | ≥ 1.87 |

### 2.3 Optional remarks
- Remark (ii) is correct: $4e^{0.2467}=5.119<2e$.
- The optimal $\theta$ for given $\kappa$ solves $4\theta^2+\theta=\kappa/(3.2\pi)$, so $\theta\approx\kappa/10$. With this choice the bound beats Turán's $2e$ for $\Lambda|I|\lesssim0.057(n-1)$, instead of $0.03(n-1)$.

## 3. Theorem A′ (§3) — VALID
- For $j\in\mathcal N_2$, the bound $|y-z_j|\ge(s-\frac12)\ell$ gives the factor $1+r/(s-\frac12)\le\rho(r)$, by the choice of $s$. Also $|y-z_j|\ge d_j/2$, since $d_j\ge s\ell\ge\ell$.
- The rest repeats §2.6 with $\rho(r)$ in place of $4r$ (Chebyshev for $Q_1$).
- $\theta=\sqrt\kappa$ gives $6.4\sqrt\kappa+O(\kappa\log(1/\kappa))\to0$. The lower bound is $T_{n-1}(2r-1)\ge\rho^{n-1}/2$.
- Consistency with §6: the counterexamples below have $\Lambda|I|\gg n$, so they are outside every regime-restricted claim.

## 4. Theorem B (§4) — VALID WITH FIXES (minor)

### 4.1 Re-derivation
- **(1) Weights.** Correct.
- **(2) Second-order model.**
  - $a_1=0$ and $a_2=-e_2(\lambda)=\sigma^2/2$ when $\sum\lambda_k=0$.
  - $D^nR_P=-p_{n-2}(n-2)!-p_{n-1}(n-1)!\,t=-D^{n-2}P$.
  - $L_\lambda(P+\frac{\sigma^2}2R_P)=O(|\lambda|^3)$, and Grönwall applies.
- **(3) Expansion of the weights.** Correct; $\delta_j(x)$ is real, because $R_P$ is real for real $P$.
- **(4) Signs and the formula for $\gamma_n$.**
  - $\mathrm{sgn}\,\ell_j(x)=(-1)^{n-1-j}=T_{n-1}(y_j)$.
  - $t^{n+1}-L[t^{n+1}]=\omega(t)(t+\sum y_j)=t\,\omega(t)$.
  - $\omega=2^{2-n}(x^2-1)U_{n-2}$, because $T_{n-1}'=(n-1)U_{n-2}$.
  - These give $\gamma_n$ as stated. The $n=2$ case agrees with the exact extremal.
- **(b).** The covering argument (a compact piece plus a continuity piece near 1) and the mirror case are correct.

### 4.2 High-precision checks (60–80 digits)
**Upper bound.** Let $S=\sum_j|w_j|$. The ratio $(T-S)/(\gamma_n\sigma^2)$ was computed for $\sigma=10^{-1},\dots,10^{-4}$, two random frequency directions, $n=2,\dots,6$ and $x\in\{1.2,3,9\}$. It tends to 1 in every case. Examples:
- $n=3$, $x=3$: 0.998750, 0.9999875, 0.99999988, 1.0000000.
- $n=6$, $x=9$: 0.995793, 0.9999578, 0.99999958, 1.0000000.

**Lower bound.** Take the element of $E_\lambda$ that interpolates $T_{n-1}$ at the nodes $y_j$. At $\sigma=0.03$, $x=3$, the two bounds agree:

| $n$ | upper bound | lower bound |
|---|---|---|
| 3 | 0.99988751 | 0.99988751 |
| 4 | 0.99991999 | 0.99992024 |
| 5 | 0.99994619 | 0.99994641 |

So $V$ is pinned to $T-\gamma_n\sigma^2$ to second order. The deviation $1-\text{ratio}$ scales like $\sigma^2$, so the remainder is $O(\sigma^4)$.

### 4.3 Fixes (all minor and fully specified)
- **F1.** The sentence "To second order the deficit depends on the frequencies only through $\sigma^2$" needs a matching lower bound. Theorem B(a) as written gives only $V\le T-\gamma\sigma^2+O(\sigma^3)$. Insert the following argument.
  - Let $f_\lambda\in E_\lambda$ interpolate $T=T_{n-1}$ at the $y_j$. Steps (2)–(3) give $f_\lambda=T+\frac{\sigma^2}2(R_T-L[R_T])+e$ uniformly on $[-1,x]$, with $e=O(\sigma^3)$ and $e(y_j)=0$.
  - Here $R_T-L[R_T]=-c_n t\,\omega(t)$ with $c_n>0$ vanishes at the nodes. Also $\mathrm{Im}\,f_\lambda=\mathrm{Im}\,e=O(\sigma^3)$, and $(\mathrm{Re}\,e)'=O(\sigma^3)$ by Cauchy estimates.
  - Near an interior node, $\mathrm{Re}f_\lambda=\pm1\mp a(t-y_j)^2+O(\sigma^2|t-y_j|)$. At $t=\pm1$, $f_\lambda(\pm1)=T(\pm1)$ and $|T'(\pm1)|=(n-1)^2$. Hence $\sup_J|f_\lambda|\le1+O(\sigma^4)$.
  - Therefore $V\ge \mathrm{Re}f_\lambda(x)/\sup_J|f_\lambda|=T(x)-\gamma_n(x)\sigma^2+O(\sigma^3)$.
  - Alternatively, tag that sentence [numerical].
- **F2.** In (b), "$p\in\mathcal E_n$ with $\sigma(\lambda)|J|\le\epsilon_0$" is ambiguous when $p$ has $m<n$ active frequencies $\lambda'$. Either take $\epsilon_0:=\min_{2\le m\le n}\epsilon_0(m,r)$, or pad $\lambda'$ with $n-m$ distinct frequencies at distance $\le\eta$ from the mean of $\lambda'$; this changes $\sigma^2$ by $O(\eta^2)$.
- **F3 (optional).** $O(\sigma^3)$ can be improved to $O(\sigma^4)$.
  - Conjugation maps $E_\lambda$ onto $E_{-\lambda}$, so $w_j(-\lambda;x)=\overline{w_j(\lambda;x)}$.
  - Hence $S(\lambda;x)=\sum_j|w_j|$ is even in $\lambda$. It is real-analytic near $\lambda=0$ for $x>1$, since all $w_j\ne0$.

## 5. Proposition 6.1 (§6.1) — VALID
Re-derived.
- At the points $t_k=k\pi/\Omega\in J$, of which there are at least $\lfloor\omega\ell/\pi\rfloor$: $(-1)^ku(t_k)<0$.
- $u=\mathrm{Re}(\xi P)$ has at most $2n-2$ frequencies and spread $\le2\delta$. Langer's lemma on a strip of width $\ell+\epsilon$ gives at most $2n-3+\delta\ell/\pi$ zeros in $J$.
- This contradicts $\lfloor\omega\ell/\pi\rfloor-1>\omega\ell/\pi-2\ge2n-3+\delta\ell/\pi$.
- The corollary $3(A(\kappa)r)^{n-2}$ is correct: $P\in\mathcal E_{n-1}$ has spread $\le 2\delta$, and $2M+1\le3M$.

Numerical check (second-order cone program for $\mathrm{dist}_J(e^{i\Omega t},E_\mu)$, $n=2..5$, 25 random configurations each). At the threshold the distance is $\ge1.00000000$ in every case.

**Optional remark.** For tight clusters the distance is already $\ge1$ when $\omega\ell/\pi\ge n-1+0.07$. So the threshold $(2n-1)+\delta\ell/\pi$ is conservative by about a factor 2; the loss comes from passing to $\mathrm{Re}(\xi P)$, which doubles the order.

## 6. Main finding: EC (S3) is false for every $n\ge3$

### 6.1 An explicit three-term counterexample (certified)
$$q(t)=999.87\,i-1000\,i\,e^{0.001\,it}+0.29\,e^{i(22t+1.58)}=\frac{e^{i\varepsilon t}-1}{i\varepsilon}-0.13\,i+0.29\,e^{i(22t+1.58)}\quad(\varepsilon=10^{-3}).$$

**Setup.** Frequencies $0,\ 0.001,\ 22$. $J=[-1,1]$, $I=[-1,1.05]$, so $r=1.025$ and $T_2(2r-1)=T_2(1.05)=1.205$.

**The value at the far end.** $|q(1.05)|=1.33560589095\ldots$

**The sup on $J$.**
- Over 40 001 equispaced samples of $J$ (40 digits), the maximum of $|q|$ is $1.08923783482$, attained at $t=1$.
- The Lipschitz cushion is $7.38\cdot h/2$, since $|q'|\le1+0.29\cdot22=7.38$ and $h=5\cdot10^{-5}$.
- Hence $\sup_J|q|\le1.08942233482$.

**Conclusion.**
$$\frac{\sup_I|q|}{\sup_J|q|}\ \ge\ \frac{|q(1.05)|}{\sup_J|q|}\ \ge\ 1.017407\,T_2(2r-1),$$
so $M_3(1.025)>T_2(2r-1)$. An independent float64 check with $4\cdot10^6$ points gives the ratio $1.017580$. The limit case $\varepsilon\to0$ (linear function plus one outlier) gives $1.017308$.

Self-contained check (mpmath):
```python
import mpmath as mp; mp.mp.dps = 40
q = lambda t: mp.mpc(0,'999.87') - mp.mpc(0,1000)*mp.expj(mp.mpf('0.001')*t) + mp.mpf('0.29')*mp.expj(22*t+mp.mpf('1.58'))
N = 40001; h = mp.mpf(2)/(N-1)
s = max(abs(q(-1+i*h)) for i in range(N)) + mp.mpf('7.38')*h/2   # certified upper bound for sup_J|q|
print(abs(q(mp.mpf('1.05')))/s/(2*mp.mpf('1.05')**2-1))         # >= 1.0174
```

### 6.2 Further certified counterexamples
**Method.**
- Frequencies are $(0,\varepsilon,\dots,(n-2)\varepsilon,\Lambda)$ with $\varepsilon=10^{-5}$.
- $q=\sum_{k\le n-2}a_k\psi_k+b\,e^{i\Lambda t}$, where $\psi_k=\bigl((e^{i\varepsilon t}-1)/(i\varepsilon)\bigr)^k\in\mathrm{span}\{e^{ij\varepsilon t}\}_{j\le k}$.
- Coefficients come from the confluent optimisation and are then rounded.
- Verification: mpmath at 30 digits, 40 001 samples, plus the cushion $\mathrm{Lip}\cdot h/2$ with $\mathrm{Lip}=\sum_k k|a_k|+\Lambda|b|$ (valid because $|\psi_k'|\le k$ on $J$).
- The first row uses $\varepsilon=10^{-4}$, 40 digits and 20 001 samples.

| $n$ | $x_0$ | $r$ | $\Lambda$ | certified $\frac{\lvert q(x_0)\rvert}{T_{n-1}(x_0)\sup_J\lvert q\rvert}\ge$ | uncushioned |
|---|---|---|---|---|---|
| 3 | 1.03 | 1.015 | 22.26 | 1.04056 | 1.04104 |
| 3 | 1.05 | 1.025 | 22 (§6.1) | 1.01741 | 1.01758 |
| 3 | 1.10 | 1.05 | 9.12477 | 1.01389 | 1.01402 |
| 3 | 1.12 | 1.06 | 5.68503 | 1.00779 | 1.00790 |
| 4 | 1.03 | 1.015 | 35.91027 | 1.10006 | 1.10052 |
| 4 | 1.10 | 1.05 | 16.47835 | 1.00553 | 1.00582 |
| 5 | 1.01 | 1.005 | 106.74366 | 1.13375 | 1.13504 |
| 5 | 1.05 | 1.025 | 43.08968 | 1.05521 | 1.05595 |

### 6.3 Proposition H: EC fails for every $n\ge3$ [proved; audit]

**Proposition H.** Let $0<h\le10^{-2}$ and set
$$\Omega=5h^{-2/3},\qquad G=\tfrac34h^{2/3},\qquad s=\tfrac23-h,$$
$$p_h(t)=\bigl(\tfrac23+G\bigr)-s(1+h-t)+\tfrac13e^{i\Omega(t-1-h)}.$$
Then:
1. $\sup_{[-1,1]}|p_h|\le1$ and $p_h(1+h)=1+G$. Hence $M_3(1+\frac h2)\ge1+\frac34h^{2/3}$.
2. For every $n\ge3$ and every $r$ with $1<r<1+0.08\,(n-1)^{-6}$: $M_n(r)>T_{n-1}(2r-1)$.

*Proof.* For $t\in[-1,1]$ write $u=1+h-t\in[h,2+h]$, $\theta=\Omega u$, and $w=\frac23+G-su$ (real). Then $p_h=w+\frac13e^{-i\theta}$, and
$$|p_h|^2=(w+\tfrac13)^2-\tfrac23w(1-\cos\theta),\qquad w+\tfrac13=1+g,\quad g:=G-su.$$

**(a) $u\ge G/s$, so $g\le0$.**
- If $w\ge0$: $|p_h|\le w+\frac13=1+g\le1$.
- If $w<0$: $|p_h|\le -w+\frac13=su-\frac13-G\le s(2+h)-\frac13=1-\frac43h-h^2<1$.

**(b) $h\le u<G/s$, so $0<g\le G$ and $w>\frac23$.** $|p_h|\le1$ is equivalent to $g(2+g)\le\frac23w(1-\cos\theta)$. Since $\frac23w\ge\frac49$ and $\frac{4}{9(2+G)}\ge\frac15$ (as $G\le\frac29$), it suffices to show
$$g\le\tfrac15(1-\cos\theta).$$
- **(b1) $\theta\in[\Omega h,\pi]$.** Note $\Omega h=5h^{1/3}\le1.08<\pi$. Using $1-\cos\theta\ge2\theta^2/\pi^2$,
  $$\tfrac15(1-\cos\theta)\ge\tfrac{2}{5\pi^2}\Omega^2h^2=\tfrac{10}{\pi^2}h^{2/3}>\tfrac34h^{2/3}=G\ge g.$$
- **(b2) $\theta\in[\pi,\Omega G/s)$.** Put $\beta:=\frac{5\pi^2s}{8\Omega}$, so $\beta\le1.24\,h^{2/3}\le0.06$.
  - Since $s\ge0.656$: $\Omega G/s=3.75/s\le5.72\le2\pi-\beta$, so $G\le(2\pi-\beta)s/\Omega$.
  - With $v:=2\pi-\beta-\theta\in(0,\pi-\beta]$ this gives $g=G-s\theta/\Omega\le sv/\Omega$.
  - Also $1-\cos\theta=1-\cos(\beta+v)\ge2(\beta+v)^2/\pi^2\ge8\beta v/\pi^2$.
  - Hence $\frac15(1-\cos\theta)\ge\frac{8\beta v}{5\pi^2}=\frac{sv}{\Omega}\ge g$.

So $\sup_{[-1,1]}|p_h|\le1$, and $p_h(1+h)=\frac23+G+\frac13=1+G$.

**Approximation by genuine exponential sums.** Write $p_h=A+Bt+\frac13e^{i\Omega(t-1-h)}$ and set $q_\varepsilon=A+B\frac{e^{i\varepsilon t}-1}{i\varepsilon}+\frac13e^{i\Omega(t-1-h)}\in\mathcal E_3$, with frequencies $0,\varepsilon,\Omega$. On $[-1,1+h]$, $|q_\varepsilon-p_h|\le B\varepsilon t^2/2$. Take $J=[-1,1]$, $I=[-1,1+h]$, $r=1+\frac h2$; letting $\varepsilon\to0$ gives $M_3(1+\frac h2)\ge1+G$.

**Every $n\ge3$.** Allowing zero coefficients, $\mathcal E_3\subset\mathcal E_n$. Let $m=n-1$.
- $\cosh\sqrt{2h}\ge1+h$, so $\mathrm{arccosh}(1+h)\le\sqrt{2h}$.
- For $m\sqrt{h/2}\le1$: $T_m(1+h)-1=2\sinh^2(\frac m2\mathrm{arccosh}(1+h))\le2\sinh^2(m\sqrt{h/2})\le\sinh^2(1)\,m^2h<1.3812\,m^2h$.
- If $h<0.16\,m^{-6}$, then $\frac34h^{2/3}>1.3812\,m^2h$, so $M_n(1+\frac h2)\ge1+\frac34h^{2/3}>T_m(1+h)$. $\square$

Numerical sanity check of (a)–(b) (float64, up to $6\cdot10^6$ points, $h=10^{-2},\dots,10^{-6}$): the sample maximum of $|p_h|$ on $J$ is 0.99659, 0.99827, 0.99914, 0.99981, 0.99996 and 0.99999, always below 1.

### 6.4 Mechanism and numerical map
**Mechanism.** Let the slowly varying part $P$ be a polynomial limit of $n-1$ coalesced frequencies, and let one outlier $ce^{i\Omega t}$ be phased so that $x_0$ sits at a crest.
- Between crests, $|P|$ may exceed $1-|c|$ on $J$, because the outlier is in a trough there. This lets the envelope climb with slope of order 1 over one outlier period.
- Staying $\le1$ at $t=1$, at distance $h=x_0-1$ from the crest, needs $|c|\Omega^2h^2\gtrsim$ gain, while the gain is $\lesssim$ slope$/\Omega$.
- Balancing gives gain $\asymp h^{2/3}$ with $\Omega\asymp h^{-2/3}$. This beats $T_{n-1}(1+h)-1\sim(n-1)^2h$.
- So the modulus of a complex exponential sum with $n\ge3$ terms has no endpoint Markov-type bound uniform in the frequencies.

**Evidence that this is the extremal mechanism.** For the one-outlier optimum, $(V-1)/(x_0-1)$ grows as $x_0\downarrow1$, against the polynomial endpoint slope $(n-1)^2$:

| $n$ | $x_0-1=0.03$ | $x_0-1=0.01$ | $x_0-1=0.003$ | polynomial slope $(n-1)^2$ |
|---|---|---|---|---|
| 4 | 13.66 | 18.67 | 27.15 | 9 |
| 5 | 23.50 | 32.12 | 46.67 | 16 |

The optimal $\Lambda(x_0-1)$ scales like $(x_0-1)^{1/3}$: 1.08, 0.80, 0.54 for $n=4$. Both are the $h^{2/3}$ law of Proposition H.

**Map of violations [numerical].** Values are $\max V/T_{n-1}(x_0)$ over the family, with $V$ from the cone-program solver checked on a fine grid. "<1" means no violation found.

| Family | $x_0=1.003$ | 1.01 | 1.03 | 1.05 | 1.08 | 1.10 | 1.12 | 1.15 | 1.2 |
|---|---|---|---|---|---|---|---|---|---|
| $n=3$, 1 outlier | – | – | 1.0410 | 1.0357 | 1.0243 | 1.0140 | 1.0079 | <1 | <1 |
| $n=4$, 1 outlier | 1.0529 | 1.0875 | 1.1005 | 1.0763 | 1.0379 | 1.0058 | <1 | <1 | <1 |
| $n=5$, 1 outlier | 1.0874 | 1.1351 | 1.1240 | 1.0560 | <1 | <1 | <1 | <1 | <1 |
| $n=3$, constant + 2 outliers | | | | 1.0316 | | | 1.0079 | | <1 |
| $n=4$, linear + 2 outliers | | | | 1.0759 | | | <1 | | <1 (also <1 at 1.5) |
| $n=5$, quadratic + 2 outliers | | | | 1.0697 | | | <1 | | <1 |
| $n=5$, linear + 3 outliers | | | | 1.0629 | | | <1 | | <1 |

**General random search.** Random frequency vectors, Nelder–Mead, and the best shape at fixed spread:
- $n=3$, $x_0=1.1$: ratio 1.0130, found independently at spread 5.8.
- $n=3,4$ at $x_0\in\{1.5,3,9,33\}$, $n=5$ at $\{1.1,1.5\}$, $n=6$ at $\{1.5,9\}$: maximum <1, approached only as the spread tends to 0, consistent with Theorem B.
- For $n=4$ at $x_0=1.1$ the random search missed the violation that the targeted family found. Random search alone is not reliable here.

### 6.5 What is and is not affected
**Not affected.**
- Theorems A and A′, Theorem B and Proposition 6.1. The counterexamples violate their hypotheses: $\Lambda|I|\approx45$ for §6.1, and $\Lambda\to\infty$ as $r\to1$ in Proposition H.
- S1 and S2. Near $r=1$ the target $(4r)^{n-1}$ has huge slack (for $n=5$, $4^4=256$ against ratios $\le1.32$), and the violations do not change $A_n$.
- Lemma O and Lemma Z. They claim $((4+\epsilon)r)^m$-type bounds and are not contradicted.

**Affected.**
- S3, the TC4 support claim, and observations (ii) and (iii) of §5.
- Observation (ii) fails even below 1: for $n=3$, $x_0=1.1$, the best fixed-spread ratios are 0.970 at spread 2, 0.983 at spread 8, and above 1 at spread 5.8–9.
- Observation (iii) is false near $r=1$: an outlier at distance $\asymp(r-1)^{-2/3}/|J|$ is exactly what beats $T_{n-1}$.

### 6.6 Required corrections to NOTE.md and constructor_A.md
- **NOTE §2 (S3) and §7, last bullet.**
  - Replace "S3 (EC): open, supported by TC3 and TC4".
  - New text: "S3 (EC): FALSE for every $n\ge3$ (audit_hostile.md §6: certified counterexample $n=3$, $r=1.025$; Proposition H for all $n\ge3$ and $1<r<1+0.08(n-1)^{-6}$); true for $n=2$ (TC1)."
- **NOTE §7, TC4 bullet.**
  - Keep "EC holds in every run for $n=3..6$ and $r\in\{1.1,2,5\}$"; our searches agree at those $r$.
  - Delete "At fixed spread the best ratio decreases as the spread grows".
  - Add "EC fails for $r$ close to 1 (violations certified up to $r=1.06$ for $n=3$)".
- **constructor_A.md §0, TC4 bullet, and §5 (i)–(iii).**
  - (i) is true only for the $r$ tested.
  - (ii) is false in general.
  - In (iii), "an outlier is close to useless" is false near $r=1$.
  - TC3 (Theorem B) stays as a local statement.
- **Optional replacement question (open).** Is $M_n(r)=T_{n-1}(2r-1)$ for $r\ge r_*$, with $r_*$ absolute?
  - Data: no violation found for $r\ge1.075$ ($n=3$) or $r\ge1.06$ ($n=4$) in the families above. For $n=5$: none for $r\ge1.04$ in the one-outlier family, and none for $r\ge1.06$ in the multi-outlier families, which were tested only at $x_0\in\{1.05,1.12,1.2\}$.
  - None at $r\in\{1.25,2,5,17\}$ in random searches.
  - Proposition H forces only $r_*(n)\ge1+0.08(n-1)^{-6}$.
  - Multi-outlier families for $n\ge6$ were not explored.

## 7. Cited results (exact statements checked)
- **Turán (1.2), as quoted in Nazarov 1993.** `data/pdf/arch_paper.tex` lines 628–643 give $|S_0|\le n\{2e(m+n-1)/n\}^{n-1}\max_{m<k\le m+n}|S_k|$ for $|z_j|\ge1$. This matches NOTE §3, so $A_n\le4e$ and $A_\infty\le2e$.
- **Nazarov 1993, Lemma 1.3 (Langer).** Lines 888–893. Real frequencies $0=\lambda_1<\dots<\lambda_n=\Lambda$, $p\not\equiv0$; at most $(n-1)+\Lambda\Delta/(2\pi)$ zeros in an open vertical strip of width $\Delta$. The proof (lines 1046–1093) contains the vertical-argument bound used as (L′).
- **Nazarov 1993, Theorem 1.5.** Constant 316 (lines 1237–1245). Case 1 of its proof (lines 1257–1462) has $\lambda\le n-1$, constant 154, and uses Hadamard, Langer, the argument increment along $[-i\omega,i\omega]$ and Cartan's lemma.
  - Theorem A is a refinement of Case 1. It keeps the same bound on $\mathrm{Re}\,\beta$. It differs in two ways: the window $W=L/(2\theta)\to\infty$, and the near zeros are handled by Chebyshev's inequality instead of Cartan's lemma. The attribution in constructor_A is accurate.
- **Pólya–Szegő, Part V, Problem 75.** At most $n-1$ real zeros, with multiplicity, for a nonzero real exponential sum with $n$ distinct real exponents (generalised Descartes rule). Correct as used.
- **Chebyshev's inequality outside the interval, for complex polynomials.** Correct, via $\mathrm{Re}(\xi P)$.

## 8. Numerics: methods, precision, reproducibility
**Search (not certificates).** The exact extremal $V(\lambda;x_0)$ is computed as a second-order cone program in the divided-difference basis.
- The basis is evaluated by a batched matrix exponential of a bidiagonal matrix, which stays stable as frequencies coalesce.
- The grid has 8002 points, with exchange refinement until $\max_{\rm grid}|p|\le1+10^{-10}$.
- The reported value is $V_{\rm low}=|p^*(x_0)|/\max_{\rm fine\ grid}|p^*|$.

**Certificates.** §6.1–6.2: mpmath at 30–40 digits, with the explicit Lipschitz cushion. These are rigorous lower bounds, up to 30-digit rounding.

**Theorem B checks.** mpmath at 60–80 digits.

**Scripts in `/tmp/audit_tc/`:**

| Script | Purpose |
|---|---|
| `vext.py` | solver |
| `search_ec.py` | random search plus fixed spread |
| `outlier_family.py`, `multi_outlier.py`, `n3_near1.py` | outlier families |
| `verify_clean.py`, `verify_counterexample.py`, `certify_n.py` | certificates |
| `check_h23.py` | Proposition H sanity check |
| `check_thmA_steps2.py`, `check_thmB.py`, `check_thmB_twosided.py`, `check_prop61.py` | checks of the constructor's results |

**What the numerics do not show.**
- The map in §6.4 is a lower envelope over restricted families. It says nothing about global optimality.
- "No violation for $r\ge1.075$" is a statement about what was searched.

## 9. Literature (searches up to 2026-12-06)

| Work | Content relevant here | Relation to the claims |
|---|---|---|
| P. Turán, *Eine neue Methode in der Analysis und deren Anwendungen* (1953); lemma as quoted by Nazarov | interval lemma with $(4e|I|/|J|)^{n-1}$; first main theorem | gives $A_n\le4e$, $A_\infty\le2e$; no sharp constant |
| F. L. Nazarov, *Local estimates for exponential polynomials…*, Algebra i Analiz 5 (1993) | Langer's lemma; Theorem 1.5 (316); Case 1 (154) | source of the method of Theorem A; no sharp constant |
| F. L. Nazarov, Zap. Nauchn. Sem. POMI 201 (1992) (NOTE §1) | "the constant is unknown even for two intervals" | the question itself |
| P. Borwein, T. Erdélyi, *Pointwise Remez- and Nikolskii-type inequalities for exponential sums*, Math. Ann. (2000); Erdélyi's survey on Lorentz and inequalities | real exponents: Remez-type $\exp(c\min\{ns,(ns)^2\})$, up to absolute constants; the Descartes-system method needs real exponents | different class; no sharp interval constant for imaginary exponents |
| T. Erdélyi, *Inequalities for exponential sums*, Sb. Math. 208 (2017) | Nikolskii-, Bernstein- (sharp up to $2e$) and Markov-type inequalities for $\sum a_je^{i\lambda_jt}$ | no Turán/Remez sup-norm ratio; nothing on EC or on constant 4 |
| G. Kós, *Two Turán type inequalities*, Acta Math. Hungar. 119 (2008); G. Halász (1983) | $|f(0)|\le cn^2\|f\|_{L^1[0,1]}$ by power-sum methods | Nikolskii-type; unrelated to the interval constant |
| D. S. Lubinsky, *Dirichlet orthogonal polynomials with Laguerre weight* (2015), Thm 3.2 | $L^2$ Markov–Bernstein inequality with Laguerre weight, imaginary exponents | unrelated |
| O. Friedland, Y. Yomdin, arXiv:1107.0039 | Lebesgue measure replaced by a metric span; absolute constant | no sharp constant |
| O. Friedland, Y. Yomdin, arXiv:1102.2580 and 1503.00325, $(s,p)$-valent Remez | constants of the form $(6e/c)^s$ | not base 4 |
| O. Friedland, arXiv:2606.24823 (2026) | modular proof of the measurable inequality; "No sharpness is claimed for the absolute constant" | no sharp constant |
| arXiv:2607.17505 (2026), fractal Turán–Nazarov | fractal sets; bounds depending on $n$ and on the frequency difference | unrelated regime |

**Searches done.**
- arXiv API (sorted by date, to 2026-12-06). Each query is followed by its number of hits:
  - abs:"Turán" AND abs:"Nazarov": 7, namely 1107.0039, 1311.3468, 2406.19925, 2606.24823, 2606.25598, 2607.17505, 2608.30071.
  - abs:"Remez" AND abs:"exponential polynomials": 3, namely 1312.6050, 2606.24823, 2610.31876.
  - abs:"Nazarov" AND abs:"Remez": 4.
  - abs:"Turán" AND abs:"exponential": 30.
  - ti:"Turán" AND cat:math.CA: 49.
  - ti:"Turán" AND cat:math.CV: 6.
  - abs:"exponential sums" AND abs:"Remez-type": 0.
  - Accent-free variants of these.
  - None of these preprints addresses the sharp interval constant, the small-spread regime, the local exactness of $T_{n-1}$, or EC.
- Web searches on these topics:
  - the sharp constant in Turán's lemma for two intervals;
  - Remez inequalities for exponential sums with real or imaginary exponents and Chebyshev extremals;
  - endpoint/Markov growth of $|p|$;
  - Lubinsky, Kós, Borwein–Erdélyi.
- Not completed: queries for works citing Nazarov 1993 in a citation database were rate-limited (HTTP 429) and could not be run. This is the one gap in the literature check.

**Novelty conclusion.** We found no statement in the literature of:
- $\lim_{\kappa\to0}A_\infty(\kappa)=4$, nor any explicit bound with base $4+o(1)$ for small spread uniformly in $r$ (Theorem A);
- the sharp growth rate $\rho(r)$ in the polynomial-like regime (Theorem A′);
- the second-order local exactness of $T_{n-1}$ (Theorem B);
- the failure of EC near $r=1$, or the $h^{2/3}$ endpoint growth (§6).

All are NEW AS FAR AS WE CAN TELL. TC1 and Proposition 6.1 are elementary.

## 10. Consolidated list of required fixes
1. **Theorem B.** Add the lower-bound argument F1 (or tag the "only through $\sigma^2$" sentence [numerical]). Make F2 explicit. Optionally state F3.
2. **EC.** Change S3 to FALSE in `NOTE.md` §2 and §7. Correct the TC4 wording, and §0 and §5 (i)–(iii) of `constructor_A.md`, as in §6.6.
3. **Optional.** Use $\theta\approx\kappa/10$ in Remark (ii) of §2.7 (threshold $\approx0.057(n-1)$). Note the factor-2 slack in the Proposition 6.1 threshold.
